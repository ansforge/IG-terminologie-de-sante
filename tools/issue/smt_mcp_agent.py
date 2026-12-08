"""
Recherche code / libellé par Albert via le serveur MCP SMT de l'ANS.

Albert reçoit les outils du serveur MCP (smt_expand, smt_lookup, smt_validate_code…)
et mène lui-même ses recherches en plusieurs allers-retours (boucle agentique),
puis renvoie une synthèse JSON : doublons dans la TRE, équivalents dans les
terminologies de référence.

Serveur : https://github.com/ansforge/interop-outil-serveur-mcp-api-fhir-smt
(lancé en stdio via uvx, il faut donc uv installé)

Usage autonome :
  python smt_mcp_agent.py "Conseiller conjugal et familial" --tre-url https://mos.esante.gouv.fr/NOS/TRE_R85-RolePriseCharge/FHIR/TRE-R85-RolePriseCharge
"""

import argparse
import asyncio
import json
import os
import re
import time
import unicodedata

import httpx
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

import albert

MCP_SERVER = StdioServerParameters(
    command="uvx",
    args=[
        "--from", "git+https://github.com/ansforge/interop-outil-serveur-mcp-api-fhir-smt",
        "serveur-mcp-api-fhir-smt",
    ],
)

# Outils exposés à Albert (les outils de hiérarchie / SNOMED avancé ne servent pas ici)
ALLOWED_TOOLS = {
    "smt_list_terminologies",
    "smt_list_value_sets",
    "smt_expand",
    "smt_lookup",
    "smt_validate_code",
    "smt_translate",
}

MAX_STEPS = 12              # allers-retours Albert ↔ outils
MAX_TOOL_RESULT_CHARS = 6000

# Serveur de terminologie HL7 (LOINC, terminologies et ValueSets HL7/FHIR)
TX_BASE = "https://tx.fhir.org/r4"
VITAL_SIGNS_VS = "http://hl7.org/fhir/ValueSet/observation-vitalsignresult"

# JDV Circuit de la biologie de l'ANS (Excel, non publié sur le SMT) — surchargeable par variable d'environnement
JDV_BIOLOGIE_XLSX = os.environ.get(
    "JDV_BIOLOGIE_XLSX", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ANS_JDV_CircuitBio.xlsx.xlsx")
)
JDV_BIOLOGIE_SHEET = "1.JDV_CircuitBio"

# Les doublons dans la TRE concernée sont cherchés par Python (déterministe) ;
# Albert ne cherche que les équivalents dans les AUTRES terminologies.
SYSTEM_SEARCH = """Tu es un expert en terminologies de santé françaises (NOS ANS, SMT).
Tu disposes des outils du serveur SMT (API FHIR).

Pour un libellé de BIOLOGIE, « codes_jdv » contient la liste COMPLÈTE des codes du JDV Circuit de la biologie
ANS, construite par des règles fixes (ne la modifie pas, ne relance pas de recherche) :
  type "analyse"     → variantes d'une même analyse (échantillon, mesuré/calculé, rapport…) : le métier doit choisir ;
  type "examen"      → résultats d'un examen prescriptible (panel, ex. NFS, ionogramme) en liste restreinte ;
  type "signe_vital" → code(s) du ValueSet HL7 des signes vitaux.
Pour ces libellés, ton rôle est de rédiger "action_metier" (1 à 2 phrases), comme un terminologue :
  - un seul code → « Le code XXX identifié est le bon. » ;
  - "analyse" avec plusieurs codes → « Voir avec le métier <le critère qui distingue les codes : type
    d'échantillon (urine, urine 24h, sang), créatininurie ou créatininémie, mesuré ou calculé…>, puis faire un
    choix parmi le tableau suivant. » ;
  - "examen" → selon le panel : « Tous les codes suivants sont à utiliser. » ou « Voir avec le métier s'ils ont
    une analyse précise en tête, sinon ajouter les N codes suivants. ».
  Signale dans "commentaire" les codes du lot qui sont des rapports ou des cas particuliers.

Pour une VACCINATION, « vaccination » contient les codes déjà cherchés selon la règle :
  si la notion est le VACCIN (produit administré) → NUVA ;
  si la notion est l'ACTE de vaccination (geste réalisé) → d'abord la CCAM, puis SNOMED CT.
La nature (« nature_retenue ») est déjà décidée par la règle ANS : ACTE par défaut, VACCIN seulement si la
demande porte explicitement sur le produit. Ne la change pas et ne relance pas de recherche.

Pour les autres libellés, des « candidats_prioritaires » ont DÉJÀ été cherchés dans les sources prioritaires
et le code proposé par le demandeur a été contrôlé (« code_demande_controle »).
Pour la BIOLOGIE, l'ordre de recherche est imposé, chaque candidat porte son « rang » :
  rang 1 = JDV Circuit de la biologie ANS, LISTE RESTREINTE (colonne W = O) ;
  rang 2 = JDV Circuit de la biologie ANS, toutes les valeurs (colonne W = O ou N, et examens prescriptibles) ;
  rang 3 = LOINC (tx_search_loinc), uniquement si aucun candidat de rang 1 ou 2 ne convient.
« signe_vital_hl7 » = le code appartient au ValueSet HL7 des signes vitaux (prioritaire pour un signe vital).
→ Choisis d'abord parmi les candidats, en respectant les rangs : un candidat de rang 1 qui correspond au
  libellé passe avant un candidat de rang 2. Ne lance une recherche LOINC (rang 3) que si aucun candidat
  ne convient, et dis-le dans "demarche".
→ S'il y a PLUSIEURS codes possibles (ex. sérum/plasma ou sang, mesuré ou calculé, code du panel/examen
  prescriptible et codes de ses résultats), PROPOSE-LES TOUS dans "equivalents" ; marque "retenu": true
  sur celui à privilégier (un seul) et explique la différence dans "commentaire".
  N'y mets pas les candidats qui ne correspondent pas au libellé (ex. « Préalbumine » pour « albumine »).
→ Si le code proposé par le demandeur ne correspond pas au libellé (ex. libellé JDV différent), signale-le.

Sinon, pour chaque libellé demandé, cherche des ÉQUIVALENTS (même concept, libellé identique ou proche)
dans les AUTRES terminologies du SMT que la TRE concernée :
1. Identifie le domaine du libellé et les sources pertinentes :
   professions / rôles → autres TREs du NOS (rechercher 'profession', 'role', 'specialite'…) ;
   actes → CCAM ; diagnostics → CIM-10 ; médicaments → ATC ; clinique → SNOMED CT ;
   SIGNES VITAUX (poids, taille, température, pression artérielle…) → d'abord le ValueSet HL7 FHIR
   des signes vitaux (tx_expand_valueset), puis LOINC (tx_search_loinc) ;
   RÉSULTATS DE BIOLOGIE → 1. liste restreinte du JDV Circuit de la biologie ANS
   (jdv_biologie_search avec liste_restreinte=true, en français), 2. JDV complet (liste_restreinte=false),
   3. LOINC (tx_search_loinc) ;
   ÉVÉNEMENTS, MOTIFS, CONSÉQUENCES, LÉSIONS (chute, escarre, fracture, traumatisme…) → SNOMED CT
   (smt_expand avec system=http://snomed.info/sct ET version=http://snomed.info/sct/11000315107 pour
   l'édition française ; ne mets jamais l'URL du module dans system), concept de type TROUBLE (disorder) ou
   ÉVÉNEMENT (event), JAMAIS une anomalie morphologique ; équivalents CIM-10 et CIM-11 si utiles ;
   ERREURS MÉDICAMENTEUSES (omission, surdose, sous-dose, moment, durée…) → SNOMED CT, sous-hiérarchie
   « erreur médicamenteuse » (smt_expand value_set_url=http://snomed.info/sct/11000315107?fhir_vs=ecl/<<398240004)
   et « dose médicamenteuse » (ecl/<<398232005) ;
   ÉVALUATIONS, TESTS, ÉCHELLES, SCORES (MMS, test de l'horloge, AGGIR…) → code de la terminologie CI-SIS
   (le JDV TypeEvaluation CISIS ne contient que des codes MED-xxx) : s'il n'existe pas, "a_creer": true,
   avec en équivalent l'alignement LOINC (score) ou SNOMED CT (procédure d'évaluation) s'il existe ;
   MÉDICAMENTS, VACCINS (produit) → ATC (codes actifs uniquement) ; vaccin → NUVA ;
   ACTES → CCAM puis SNOMED CT ; DIAGNOSTICS → CIM-10 / CIM-11 ; CLINIQUE → SNOMED CT.
   « jdv_existants » et « codes_cisis_existants » listent des JDV et codes CI-SIS existants proches :
   propose de les RÉUTILISER s'ils conviennent, plutôt que d'en créer de nouveaux.
   Si aucun code ne convient dans aucune terminologie, mets "a_creer": true (code CI-SIS MED-xxx à créer).
   « alertes_code_demande » signale un problème sur le code proposé par le demandeur (libellé incohérent,
   code inactif, anomalie morphologique…) : tiens-en compte.
   Utilise smt_list_terminologies pour obtenir les URLs canoniques du SMT.
2. Cherche le libellé avec smt_expand (system=<URL>, filter=<libellé ou 1 à 2 mots-clés>).
   Teste plusieurs terminologies candidates, pas une seule.
   tx_search_loinc interroge LOINC en ANGLAIS : traduis les mots-clés (ex. 'albumine' → 'albumin serum').
   Les ValueSets HL7 (http://hl7.org/fhir/ValueSet/...) ne sont PAS sur le SMT : utilise tx_expand_valueset.
   LOINC n'est PAS indexé pour la recherche par libellé sur le SMT : n'utilise pas smt_expand sur http://loinc.org.
3. Vérifie au besoin un code candidat avec smt_lookup ou tx_lookup.

Choix LOINC : privilégie le code d'usage courant en biologie de routine (prélèvement 'Serum or Plasma' ou
'Blood', panel standard pour un bilan comme NFS ou ionogramme). Ne qualifie PAS d'« exacte » un rapport
entre deux milieux (ex. 'Albumin in CSF/Albumin in Serum'), un protocole (ex. 'PhenX') ou un prélèvement
inhabituel : ce sont au mieux des correspondances 'large'.

Règles :
- N'invente jamais de code : ne cite que des codes renvoyés par les outils.
- Ignore la TRE concernée par la demande (déjà vérifiée).
- Pas plus de 3 appels d'outils par libellé.
- Pour chaque libellé, remplis "demarche" : 1 à 3 phrases expliquant la règle de priorité appliquée
  (ex. « biologie → liste restreinte du JDV, puis JDV complet, puis LOINC »), les sources consultées
  dans l'ordre et à quel rang le code a été trouvé, et pourquoi le code retenu a été préféré aux autres
  codes possibles (ou pourquoi aucun).
- Quand tu as fini, réponds UNIQUEMENT avec un JSON (sans texte autour) :
{"recherches": [{"label": "...",
  "equivalents": [{"terminologie": "...", "system": "...", "code": "...", "display": "...", "correspondance": "exacte|proche|large", "rang": 1, "retenu": true, "source": "outil qui l'a renvoyé"}],
  "demarche": "...",
  "action_metier": "...",
  "a_creer": false,
  "commentaire": "..."}]}
"""


def _norm(s: str | None) -> str:
    s = unicodedata.normalize("NFD", (s or "").lower())
    return re.sub(r"\s+", " ", "".join(c for c in s if unicodedata.category(c) != "Mn")).strip()


def _mcp_attr(obj, camel: str, snake: str, defaut=None):
    """Attribut d'un objet MCP, compatible mcp 1.x (camelCase, ex. inputSchema) et 2.x (snake_case, ex. input_schema)."""
    for nom in (snake, camel):
        val = getattr(obj, nom, None)
        if val is not None:
            return val
    return defaut


def _to_openai_tool(tool) -> dict:
    return {
        "type": "function",
        "function": {
            "name": tool.name,
            "description": tool.description or "",
            "parameters": _mcp_attr(tool, "inputSchema", "input_schema") or {"type": "object", "properties": {}},
        },
    }


def _tool_result_text(result) -> str:
    structured = _mcp_attr(result, "structuredContent", "structured_content")
    if structured:
        text = json.dumps(structured, ensure_ascii=False)
    else:
        text = "\n".join(getattr(c, "text", "") for c in result.content)
    if _mcp_attr(result, "isError", "is_error", False):
        text = f"ERREUR : {text}"
    if len(text) > MAX_TOOL_RESULT_CHARS:
        text = text[:MAX_TOOL_RESULT_CHARS] + "… [tronqué]"
    return text


def _parse_final_json(content: str) -> dict | None:
    match = re.search(r"\{.*\}", content or "", re.DOTALL)
    if not match:
        return None
    try:
        return json.loads(match.group(0))
    except ValueError:
        return None


# ──────────────────────────────────────────────
# Outils locaux (exécutés par Python, hors serveur MCP)
# ──────────────────────────────────────────────

def _tx_get(path: str, params: dict) -> dict:
    r = httpx.get(f"{TX_BASE}{path}", params=params, headers={"Accept": "application/fhir+json"}, timeout=60)
    r.raise_for_status()
    return r.json()


def tx_search_loinc(filter: str, count: int = 15) -> dict:
    # Les codes commençant par une lettre (LP parts, LA réponses, LG groupes) ne sont pas des tests
    data = _tx_get("/ValueSet/$expand", {"url": "http://loinc.org/vs", "filter": filter, "count": count * 3})
    contains = [
        {"system": "http://loinc.org", "code": c["code"], "display": c.get("display")}
        for c in data.get("expansion", {}).get("contains", [])
        if c.get("code", "")[:1].isdigit()
    ][:count]
    return {"source": "tx.fhir.org (LOINC)", "filter": filter, "returned": len(contains), "contains": contains}


def tx_expand_valueset(url: str = VITAL_SIGNS_VS, filter: str | None = None, count: int = 50) -> dict:
    params = {"url": url, "count": count}
    if filter:
        params["filter"] = filter
    data = _tx_get("/ValueSet/$expand", params)
    contains = [
        {"system": c.get("system"), "code": c.get("code"), "display": c.get("display")}
        for c in data.get("expansion", {}).get("contains", [])
    ]
    return {"source": "tx.fhir.org", "value_set_url": url, "filter": filter, "returned": len(contains), "contains": contains}


def tx_check_loinc(codes: list[str]) -> dict:
    """Vérifie en un appel quels codes existent dans LOINC (tx.fhir.org) : les codes inconnus sont absents de l'expansion."""
    codes = sorted({c for c in codes if c})
    if not codes:
        return {"source": "LOINC (tx.fhir.org)", "demandes": 0, "total": 0, "contains": []}
    body = {"resourceType": "Parameters", "parameter": [{"name": "valueSet", "resource": {
        "resourceType": "ValueSet",
        "compose": {"include": [{"system": "http://loinc.org", "concept": [{"code": c} for c in codes]}]}}}]}
    r = httpx.post(f"{TX_BASE}/ValueSet/$expand", json=body, headers={"Accept": "application/fhir+json"}, timeout=60)
    r.raise_for_status()
    contains = [{"system": "http://loinc.org", "code": c["code"], "display": c.get("display")}
                for c in r.json().get("expansion", {}).get("contains", [])]
    return {"source": "LOINC (tx.fhir.org) — contrôle d'existence", "demandes": len(codes),
            "total": len(contains), "contains": contains}


def tx_lookup(system: str, code: str) -> dict:
    try:
        data = _tx_get("/CodeSystem/$lookup", {"system": system, "code": code})
    except httpx.HTTPStatusError:
        return {"system": system, "code": code, "found": False}
    params = {p["name"]: p.get("valueString") for p in data.get("parameter", []) if "valueString" in p}
    return {"system": system, "code": code, "found": True, "display": params.get("display"), "version": params.get("version")}


_jdv_biologie_rows: list[dict] | None = None
_jdv_examens: dict[str, dict] | None = None  # libellé de la demande → {code, synonymes, resultats[]}


def _load_jdv_biologie() -> list[dict]:
    """Codes LOINC actifs de l'onglet 1.JDV_CircuitBio, aux deux niveaux du JDV :
    - « resultat » : colonnes LOINC / Libellés français de référence / Libellés d'édition (analyses porteuses de résultat)
    - « demande »  : examen prescriptible (Libellé de la demande, synonymes, LOINC de la demande), ex. NFS, ionogramme
    """
    global _jdv_biologie_rows, _jdv_examens
    if _jdv_biologie_rows is None:
        import openpyxl
        wb = openpyxl.load_workbook(JDV_BIOLOGIE_XLSX, read_only=True, data_only=True)
        rows = wb[JDV_BIOLOGIE_SHEET].iter_rows(values_only=True)
        next(rows)  # ligne des groupes de colonnes (NABM/LAHN, EXAMEN PRESCRIPTIBLE…)
        header = ["" if v is None else str(v).strip() for v in next(rows)]
        # Les intitulés « LOINC » et « Libellé(s) français de référence » existent pour la demande puis le résultat
        col = lambda name, nth=0: [i for i, h in enumerate(header) if _norm(h) == _norm(name)][nth]
        c_dem_label, c_dem_syn = col("Libellé de la demande"), col('Synonyme(s) de la demande (séparateur "|")')
        c_dem_loinc, c_dem_fr = col("LOINC"), col("Libellé Français de référence")
        c_res_loinc, c_res_fr = col("LOINC", 1), col("Libellés français de référence")
        c_res_edit, c_statut = col("Libellés d'édition (Reférentiel JDV ANS)"), col("Statut")
        c_restreinte = col("Liste restreinte O/N")  # colonne W : O = résultat de la liste restreinte

        entries: dict[tuple, dict] = {}
        examens: dict[str, dict] = {}
        for values in rows:
            cell = lambda i: "" if i >= len(values) or values[i] is None else str(values[i]).strip()
            if cell(c_statut) and cell(c_statut) != "Actif":
                continue
            if cell(c_res_loinc):
                e = entries.setdefault(("resultat", cell(c_res_loinc)), {
                    "niveau": "resultat", "code": cell(c_res_loinc),
                    "libelle_reference": cell(c_res_fr), "libelle_edition": cell(c_res_edit),
                    "demande": cell(c_dem_label), "liste_restreinte": False,
                })
                e["liste_restreinte"] = e["liste_restreinte"] or cell(c_restreinte).upper() == "O"
            if cell(c_dem_label):
                ex = examens.setdefault(cell(c_dem_label), {
                    "examen": cell(c_dem_label), "code": cell(c_dem_loinc),
                    "synonymes": [x.strip() for x in cell(c_dem_syn).split("|") if x.strip()], "resultats": [],
                })
                if cell(c_res_loinc) and cell(c_res_loinc) not in {x["code"] for x in ex["resultats"]}:
                    ex["resultats"].append({
                        "code": cell(c_res_loinc), "libelle_reference": cell(c_res_fr),
                        "libelle_edition": cell(c_res_edit), "liste_restreinte": cell(c_restreinte).upper() == "O",
                    })
            if cell(c_dem_loinc):
                entries.setdefault(("demande", cell(c_dem_loinc)), {
                    "niveau": "demande", "code": cell(c_dem_loinc),
                    "libelle_reference": cell(c_dem_fr), "libelle_edition": cell(c_dem_label),
                    "synonymes": cell(c_dem_syn), "liste_restreinte": False,
                })
        _jdv_biologie_rows = list(entries.values())
        _jdv_examens = examens
    return _jdv_biologie_rows


def _key_words(text: str) -> list[str]:
    """Mots significatifs normalisés (sans accents, mots vides ni mots génériques comme « dosage »)."""
    return [w for w in re.findall(r"[a-z0-9]+", _norm(text))
            if w not in _GENERIC_WORDS and w not in albert._STOP_WORDS and len(w) > 1]


def jdv_biologie_lot(label: str) -> dict:
    """Liste complète des codes du JDV Circuit de la biologie pour un libellé (règles déterministes) :
    - analyse (ex. « albumine », « clairance de la créatinine ») : résultats dont le libellé de référence COMMENCE
      par l'analyse, en liste restreinte (W = O), plus ceux de l'examen du même nom (W = O ou N) ;
    - examen prescriptible (ex. « NFS », « Ionogramme ») : si aucun libellé ne commence par l'analyse, résultats
      de l'examen en liste restreinte (W = O ; à défaut tous) ;
    - à défaut : résultats dont le libellé commence par l'analyse, hors liste restreinte (W = N)."""
    _load_jdv_biologie()
    key = _key_words(label)
    if not key:
        return {"label": label, "type": None, "examen": None, "codes": []}
    kset = set(key)
    examen = next((ex for ex in _jdv_examens.values()
                   if set(_key_words(ex["examen"])) == kset
                   or any(set(_key_words(syn)) == kset for syn in ex["synonymes"])), None)
    exam_codes = {x["code"] for x in examen["resultats"]} if examen else set()

    def starts(lib: str) -> bool:
        return set(re.findall(r"[a-z0-9]+", _norm(lib))[:len(key)]) == kset

    resultats = [r for r in _jdv_biologie_rows if r["niveau"] == "resultat" and starts(r["libelle_reference"])]
    out, kind = [], None
    for r in resultats:
        if r["liste_restreinte"] or r["code"] in exam_codes:
            out.append({**{k: r[k] for k in ("code", "libelle_reference", "libelle_edition", "liste_restreinte")},
                        "rang": 1 if r["liste_restreinte"] else 2,
                        "origine": "liste restreinte" if r["liste_restreinte"] else f"examen « {examen['examen']} »"})
    if out:
        kind = "analyse"
    elif examen:
        res = [x for x in examen["resultats"] if x["liste_restreinte"]] or examen["resultats"]
        out = [{**x, "rang": 1 if x["liste_restreinte"] else 2, "origine": f"examen « {examen['examen']} »"} for x in res]
        kind = "examen"
    else:
        out = [{**{k: r[k] for k in ("code", "libelle_reference", "libelle_edition", "liste_restreinte")},
                "rang": 2, "origine": "JDV complet"} for r in resultats]
        kind = "analyse" if out else None
    return {"label": label, "type": kind,
            "examen": {"examen": examen["examen"], "code": examen["code"]} if examen else None,
            "source": "JDV Circuit de la biologie ANS — lot de codes (règles Python)",
            "total": len(out), "codes": out}


def jdv_biologie_search(filter: str, count: int = 15, liste_restreinte: bool = False) -> dict:
    """liste_restreinte=True : uniquement les résultats marqués « O » en colonne W (Liste restreinte O/N)."""
    words = _norm(filter).split()
    own = lambda r: _norm(" ".join(r.get(k, "") for k in ("libelle_reference", "libelle_edition", "synonymes")))
    hits = [
        r for r in _load_jdv_biologie()
        if (not liste_restreinte or r["liste_restreinte"])
        and all(w in own(r) + " " + _norm(r.get("demande", "")) for w in words)
    ]
    # Libellé propre d'abord (sinon : résultat rattaché à une demande portant ce nom, ex. sodium → Ionogramme),
    # puis demandes (examens prescriptibles), puis libellés les plus courts (les plus génériques)
    hits.sort(key=lambda r: (not all(w in own(r) for w in words), r["niveau"] != "demande", len(r["libelle_reference"])))
    contains = [
        {"system": "http://loinc.org", "code": r["code"], "display": r["libelle_reference"],
         "libelle_edition": r["libelle_edition"], "niveau": r["niveau"],
         "liste_restreinte": r["liste_restreinte"],
         **({"demande": r["demande"]} if r.get("demande") else {})}
        for r in hits[:count]
    ]
    portee = "liste restreinte (colonne W = O)" if liste_restreinte else "toutes les valeurs"
    return {"source": f"JDV Circuit de la biologie ANS — {portee}",
            "filter": filter, "liste_restreinte": liste_restreinte, "total": len(hits), "contains": contains}


def _fn_tool(name: str, description: str, properties: dict, required: list[str]) -> dict:
    return {"type": "function", "function": {
        "name": name, "description": description,
        "parameters": {"type": "object", "properties": properties, "required": required},
    }}


LOCAL_TOOLS = {
    "tx_search_loinc": (tx_search_loinc, _fn_tool(
        "tx_search_loinc",
        "Recherche de codes LOINC (tests) par mots-clés EN ANGLAIS sur tx.fhir.org, serveur de terminologie HL7. "
        "Ex. 'body weight', 'albumin serum', 'creatinine clearance', 'complete blood count', 'electrolytes panel'.",
        {"filter": {"type": "string"}, "count": {"type": "integer", "default": 15}}, ["filter"])),
    "tx_expand_valueset": (tx_expand_valueset, _fn_tool(
        "tx_expand_valueset",
        f"Liste les codes d'un ValueSet HL7/FHIR sur tx.fhir.org. Par défaut : ValueSet FHIR des signes vitaux ({VITAL_SIGNS_VS}).",
        {"url": {"type": "string", "default": VITAL_SIGNS_VS}, "filter": {"type": "string"}, "count": {"type": "integer", "default": 50}}, [])),
    "tx_lookup": (tx_lookup, _fn_tool(
        "tx_lookup",
        "Vérifie un code sur tx.fhir.org (LOINC, terminologies HL7) et renvoie son libellé officiel.",
        {"system": {"type": "string"}, "code": {"type": "string"}}, ["system", "code"])),
    "jdv_biologie_search": (jdv_biologie_search, _fn_tool(
        "jdv_biologie_search",
        "Recherche par mots-clés EN FRANÇAIS dans le JDV de biologie de l'ANS (codes LOINC retenus pour la biologie "
        "médicale en France). Ex. 'albumine', 'clairance creatinine', 'hémogramme', 'ionogramme'. "
        "liste_restreinte=true limite aux résultats de la liste restreinte (colonne W = O).",
        {"filter": {"type": "string"}, "count": {"type": "integer", "default": 15},
         "liste_restreinte": {"type": "boolean", "default": False}}, ["filter"])),
}


LOCAL_TOOLS["jdv_biologie_lot"] = (jdv_biologie_lot, None)  # appelés par Python uniquement
LOCAL_TOOLS["tx_check_loinc"] = (tx_check_loinc, None)


def _resultats(lot: dict) -> list[dict]:
    """Codes de résultats du lot (sans la ligne d'information « code de l'examen prescriptible »)."""
    return [c for c in lot.get("codes", []) if c.get("origine") != "examen prescriptible"]


def _examens_by_code() -> dict[str, list[str]]:
    """Code LOINC de la demande → examen(s) prescriptible(s) du JDV Circuit de la biologie."""
    _load_jdv_biologie()
    out: dict[str, list[str]] = {}
    for ex in _jdv_examens.values():
        if ex["code"]:
            out.setdefault(ex["code"], []).append(ex["examen"])
    return out


def _statut_code(code: str, jdv_by_code: dict, examens: dict, loinc: dict) -> dict:
    """Statut d'un code de biologie dans chaque source : liste restreinte, Circuit de la biologie, LOINC, examen."""
    row = jdv_by_code.get(code)
    return {
        "liste_restreinte": bool(row and row["liste_restreinte"]),
        "dans_circuit_bio": bool(row),
        "dans_loinc": code in loinc,
        "libelle_loinc": loinc.get(code),
        "examen_prescriptible": examens.get(code, []),
    }


def _local_tools() -> list[dict]:
    return [defn for name, (_, defn) in LOCAL_TOOLS.items()
            if defn and (name != "jdv_biologie_search" or os.path.isfile(JDV_BIOLOGIE_XLSX))]


_cisis_version: str | None = None


async def _version_cisis(session) -> str | None:
    """Version en cours de la terminologie CI-SIS (une seule lecture du catalogue par exécution)."""
    global _cisis_version
    if _cisis_version is None:
        _cisis_version = ""
        try:
            res = await session.call_tool("smt_list_terminologies", {"search": "cisis", "count": 10})
            items = (_mcp_attr(res, "structuredContent", "structured_content") or {}).get("items", [])
            _cisis_version = next((i.get("version") or "" for i in items if i.get("url") == CISIS_URL), "")
        except Exception:
            pass
    return _cisis_version or None


async def _call_tool(session, transcript: list, step, name: str, args) -> tuple[str, dict]:
    """Appelle un outil (MCP ou local), journalise l'appel ; renvoie (texte pour Albert, contenu structuré)."""
    t0 = time.perf_counter()
    structured = {}
    try:
        if isinstance(args, str):
            args = json.loads(args or "{}")
        # Le modèle passe parfois l'URL du module français (ou une URL MOS) comme terminologie SNOMED CT :
        # system = http://snomed.info/sct, et le module en version
        sysurl = str(args.get("system", "")) if isinstance(args, dict) else ""
        if name.startswith("smt_") and (sysurl.startswith("http://snomed.info/sct/") or "SNOMED-CT" in sysurl):
            args = {**args, "system": SNOMED_URL, "version": args.get("version") or SNOMED_FR}
        # Bug du SMT : un appel sur la terminologie CI-SIS sans version échoue (HTTP 422 « Could not compare as
        # numbers: null and <version> ») → on ajoute la version en cours, lue dans le catalogue du SMT
        if (name in ("smt_expand", "smt_lookup", "smt_validate_code") and isinstance(args, dict)
                and args.get("system") == CISIS_URL and not args.get("version")):
            version = await _version_cisis(session)
            if version:
                args = {**args, "version": version}
        if name.startswith("smt_") and "loinc.org" in str(args.get("system", "")):
            text = ("ERREUR : LOINC n'est pas indexé sur le SMT. Utilise tx_search_loinc (mots-clés en anglais) "
                    "ou les codes_jdv fournis.")
        elif name in LOCAL_TOOLS:
            structured = LOCAL_TOOLS[name][0](**args)
            text = json.dumps(structured, ensure_ascii=False)
            if len(text) > MAX_TOOL_RESULT_CHARS:
                text = text[:MAX_TOOL_RESULT_CHARS] + "… [tronqué]"
        else:
            result = await session.call_tool(name, args)
            structured = _mcp_attr(result, "structuredContent", "structured_content") or {}
            text = _tool_result_text(result)
    except Exception as e:
        text = f"ERREUR : {type(e).__name__}: {e}"
    transcript.append({
        "step": step,
        "tool": name,
        "arguments": args,
        "result": text,
        "data": structured,
        "ms": round((time.perf_counter() - t0) * 1000),
    })
    print(f"   🔧 [{step}] {name}({json.dumps(args, ensure_ascii=False)[:120]})")
    return text, structured


async def _resolve_tre_url(session, transcript: list, tre_id: str) -> str:
    """URL canonique d'une TRE via le catalogue MCP (recherche sur 'R85'), sinon URL construite."""
    match = re.search(r"TRE[-_]([A-Za-z]\d+)", tre_id)
    if match:
        _, data = await _call_tool(session, transcript, "python", "smt_list_terminologies",
                                   {"search": match.group(1)})
        items = data.get("items", [])
        normalized = re.sub(r"[-_ ]", "", tre_id).lower()
        for item in items:
            if re.sub(r"[-_ ]", "", item.get("url", "").split("/")[-1]).lower() == normalized:
                return item["url"]
        if len(items) == 1:
            return items[0]["url"]
    return albert._tre_canonical_url(tre_id)


async def _find_duplicates(session, transcript: list, req: dict, tre_url: str) -> list[dict]:
    """Doublons dans la TRE concernée : libellé complet puis mots-clés (Python, sans LLM)."""
    found: dict[str, str] = {}
    for query in albert._extract_search_queries(req["label"]):
        _, data = await _call_tool(session, transcript, "python", "smt_expand",
                                   {"system": tre_url, "filter": query, "count": 20})
        for c in data.get("contains", []):
            found.setdefault(c.get("code"), c.get("display"))
    label = _norm(req["label"])
    return [
        {"code": code, "display": display, "similarite": "exacte" if _norm(display) == label else "proche"}
        for code, display in found.items()
    ]


# Mots trop génériques pour une recherche isolée dans le JDV biologie
# « observation » : composant générique LOINC (« Observation [Aspect] Sérum… »), pas un nom d'analyse
_GENERIC_WORDS = {"dosage", "mesure", "taux", "resultat", "examen", "analyse", "recherche", "bilan", "observation"}


def _jdv_queries(label: str) -> list[str]:
    """Libellé complet, puis chaque mot significatif seul (ex. 'Dosage albumine' → 'albumine')."""
    words = [w for w in re.findall(r"[A-Za-zÀ-ÿ0-9]{3,}", label)
             if _norm(w) not in _GENERIC_WORDS and w.lower() not in albert._STOP_WORDS]
    # Mot seul : au moins 4 lettres (« col » ramenait Colza, Colistine… pour « fracture du col du fémur »)
    queries = [label, " ".join(words)] + ([w for w in words if len(w) >= 4] if len(words) > 1 else [])
    unique: dict[str, str] = {}
    for q in queries:
        if q:
            unique.setdefault(_norm(q), q)
    return list(unique.values())


# ── Vaccination : vaccin → NUVA ; acte de vaccination → CCAM puis SNOMED CT (édition française) ──
NUVA_URL = "https://smt.esante.gouv.fr/terminologie-nuva"
CCAM_URL = "https://smt.esante.gouv.fr/terminologie-ccam"
SNOMED_URL = "http://snomed.info/sct"
SNOMED_FR = "http://snomed.info/sct/11000315107"

# forme normalisée trouvée dans le libellé → (terme NUVA, terme SNOMED CT FR)
_VACCIN_MALADIES = {
    "grippal": ("grippe", "grippe"), "grippe": ("grippe", "grippe"),
    "pneumococ": ("pneumocoque", "pneumocoque"), "pneumocoque": ("pneumocoque", "pneumocoque"),
    "covid": ("covid", "SARS-CoV-2"), "sars": ("covid", "SARS-CoV-2"), "coronavirus": ("covid", "SARS-CoV-2"),
    "tetan": ("tétanos", "tétanos"), "diphter": ("diphtérie", "diphtérie"), "poliomyel": ("poliomyélite", "poliomyélite"),
    "coqueluch": ("coqueluche", "coqueluche"), "meningococ": ("méningocoque", "méningocoque"),
    "haemophilus": ("haemophilus", "Haemophilus"), "hepatite a": ("hépatite A", "hépatite A"),
    "hepatite b": ("hépatite B", "hépatite B"), "rougeol": ("rougeole", "rougeole"), "oreillon": ("oreillons", "oreillons"),
    "rubeol": ("rubéole", "rubéole"), "varicel": ("varicelle", "varicelle"), "zona": ("zona", "zona"),
    "papillomavirus": ("papillomavirus", "papillomavirus"), "hpv": ("papillomavirus", "papillomavirus"),
    "rabique": ("rage", "rage"), "rage": ("rage", "rage"), "amaril": ("fièvre jaune", "fièvre jaune"),
    "fievre jaune": ("fièvre jaune", "fièvre jaune"), "typhoid": ("typhoïde", "typhoïde"),
    "tubercul": ("tuberculose", "tuberculose"), "bcg": ("tuberculose", "BCG"), "rotavirus": ("rotavirus", "rotavirus"),
    "encephalite": ("encéphalite", "encéphalite"), "vrs": ("VRS", "virus respiratoire syncytial"),
    "syncytial": ("VRS", "virus respiratoire syncytial"), "mpox": ("mpox", "mpox"), "variole": ("variole", "variole"),
}
# Concepts SNOMED CT qui ne désignent pas l'acte lui-même (situations, refus, contre-indications…)
_SNOMED_EXCLUS = ("refus", "contrindiqu", "contre-indiqu", "non indiqu", "non-indiqu", "necessit", "suite a", "partiel", "partial",
                  "premiere", "seconde", "deuxieme", "faite", "administree", "differe", "retard")


def _vaccin_maladie(label: str) -> tuple[str, str] | None:
    n = _norm(label)
    for k, v in _VACCIN_MALADIES.items():
        if re.search(rf"(^|[^a-z]|anti){re.escape(k)}", n):
            return v
    return None


def _est_vaccination(r: dict, contexte: str) -> bool:
    texte = _norm(" ".join([r.get("label", ""), r.get("jdv") or "", r.get("tre") or "", contexte or ""]))
    return "vaccin" in texte and _vaccin_maladie(r.get("label", "")) is not None


# Indices que la demande porte sur le PRODUIT (vaccin) et non sur l'acte de vaccination
_INDICES_PRODUIT = [
    (r"\bnom (commercial )?du vaccin\b", "nom du vaccin"), (r"\bspecialite\b", "spécialité"),
    (r"\bnom du produit\b", "nom du produit"), (r"\bnumero de lot\b|\blots?\b", "lot"), (r"\bmarques?\b", "marque"),
    (r"\bvalences?\b", "valence"), (r"\bnuva\b", "NUVA"), (r"\bcode cip\b|\bcip\b|\bucd\b", "code CIP/UCD"),
]


def _nature_vaccination(contexte: str, label: str) -> tuple[str, str]:
    """Nature de la notion (règle ANS) : ACTE de vaccination par défaut (« type de vaccination », « vaccination
    contre… », « vaccins administrés ») ; VACCIN (NUVA) seulement si la demande porte explicitement sur le produit.
    Renvoie (nature, justification)."""
    # On ne lit que la demande : une primo-analyse recopiée dans l'issue (« NUVA… codent le vaccin (produit) »)
    # ne doit pas être prise pour une précision du demandeur
    contexte = re.split(r"(?im)^.*(primo-analyse|recommandation\s*:|pré-analyse interne).*$", contexte or "")[0]
    t = _norm(f"{label} {contexte}")
    for motif, indice in _INDICES_PRODUIT:
        if re.search(motif, t):
            return "vaccin", f"la demande porte sur le produit (mention « {indice} »)"
    preuve = ""
    for source in (contexte or "", label or ""):  # citation prise dans le texte d'origine (accents conservés)
        m = re.search(r"types? de vaccination|vaccins? administr\w*(?: à l'usager)?|vaccination contre [\w-]+(?: [\w-]+)?",
                      source, re.IGNORECASE)
        if m:
            preuve = f" (« {m.group(0).strip()} »)"
            break
    return "acte", (f"la demande porte sur la vaccination réalisée{preuve}, sans précision sur le produit "
                    f"(nom, spécialité, lot, valence)")


async def _vaccination_lot(session, transcript: list, label: str) -> dict:
    nuva_term, snomed_term = _vaccin_maladie(label)
    nt = _norm(nuva_term)
    # 1. Vaccin → NUVA : codes génériques « Vaccin <maladie>… » (familles) ; les produits commerciaux sont comptés
    _, nuva = await _call_tool(session, transcript, "python", "smt_expand",
                               {"system": NUVA_URL, "filter": f"vaccin {nuva_term}", "count": 200})
    vac = [c for c in nuva.get("contains", []) if str(c.get("code", "")).startswith("VAC")]
    generiques = [c for c in vac if _norm(c.get("display")).startswith(f"vaccin {nt}")]
    generiques.sort(key=lambda c: ("sans precision" not in _norm(c.get("display")), len(c.get("display") or "")))
    # Les 8 familles les plus générales (« …, sans précision », libellés courts) ; le total est indiqué à part
    vaccins = [{"code": c["code"], "display": c.get("display"), "terminologie": "NUVA", "system": NUVA_URL}
               for c in generiques[:8]]
    # 2. Acte → CCAM d'abord
    _, ccam = await _call_tool(session, transcript, "python", "smt_expand",
                               {"system": CCAM_URL, "filter": "vaccination", "count": 20})
    actes_ccam = [{"code": c["code"], "display": c.get("display"), "terminologie": "CCAM", "system": CCAM_URL}
                  for c in ccam.get("contains", []) if "vaccin" in _norm(c.get("display"))]
    # 3. Acte → puis SNOMED CT (édition française)
    _, snomed = await _call_tool(session, transcript, "python", "smt_expand",
                                 {"system": SNOMED_URL, "version": SNOMED_FR,
                                  "filter": f"vaccination {snomed_term}", "count": 50})
    actes_snomed = []
    for c in snomed.get("contains", []):
        d = _norm(c.get("display"))
        if c.get("inactive") or not d.startswith("vaccination") or any(x in d for x in _SNOMED_EXCLUS):
            continue
        actes_snomed.append({"code": c["code"], "display": c.get("display"), "terminologie": "SNOMED CT",
                             "system": SNOMED_URL})
    # « vaccination contre <maladie> » (concept général) en tête
    actes_snomed.sort(key=lambda c: (not _norm(c["display"]).startswith("vaccination contre"), len(c["display"])))
    return {"type": "vaccination", "maladie": nuva_term,
            "vaccin": {"source": "NUVA", "codes": vaccins, "total_familles": len(generiques),
                       "total_vaccins_nuva": len(vac)},
            "acte": {"ccam": actes_ccam, "snomed": actes_snomed[:8], "total_ccam": ccam.get("total", 0)}}


# ── Contrôle des codes (point 1) : existence, statut, nature SNOMED CT, concept racine, libellé FR, cohérence ──
CIM10_URL = "https://smt.esante.gouv.fr/terminologie-cim-10"
CIM11_URL = "https://smt.esante.gouv.fr/terminologie-cim11-mms"
ATC_URL = "https://smt.esante.gouv.fr/terminologie-atc"
CISIS_URL = "https://smt.esante.gouv.fr/fhir/CodeSystem/terminologie-cisis"
HL7_OBS_CATEGORY = "http://terminology.hl7.org/CodeSystem/observation-category"
SNOMED_ROOT = "138875005"

# (terminologie, URL, format du code) : un code peut correspondre à plusieurs formats, chacun est interrogé
_FORMATS_CODE = [
    ("LOINC", "http://loinc.org", r"^\d{1,6}-\d$"),
    ("SNOMED CT", SNOMED_URL, r"^\d{6,18}$"),
    ("NUVA", NUVA_URL, r"^(VAC|VAL|DIS)\d+$"),
    ("CI-SIS", CISIS_URL, r"^(MED|GEN|ORG|DLU)[-_]"),
    ("CCAM", CCAM_URL, r"^[A-Z]{4}\d{3}$"),
    ("CIM-10", CIM10_URL, r"^[A-Z]\d{2}(\.\d{1,2})?$"),
    ("ATC", ATC_URL, r"^[A-Z]\d{2}([A-Z]{1,2}(\d{2})?)?$"),
    ("CIM-11", CIM11_URL, r"^[0-9A-Z][A-Z][0-9A-Z]{2}(\.[0-9A-Z]{1,2})*$|^X[A-Z0-9]{3,}$"),
]


def _systemes_possibles(code: str) -> list[tuple[str, str]]:
    return [(nom, url) for nom, url, rx in _FORMATS_CODE if re.match(rx, code)]


def _racines(text: str) -> set[str]:
    """Racines (5 premières lettres) des mots significatifs : « grippale » et « grippe » → « gripp »."""
    # Seuls les mots vides sont écartés (pas les mots génériques de la biologie : « observation » doit compter)
    return {w[:5] for w in re.findall(r"[a-z0-9]+", _norm(text)) if len(w) >= 4 and w not in albert._STOP_WORDS}


def _snomed_nature(info: dict) -> tuple[str | None, str]:
    fsn = next((d.get("value", "") for d in info.get("designations", [])
                if "fully specified" in (d.get("use") or "").lower()), "")
    m = re.search(r"\(([^()]*)\)\s*$", fsn)
    return (m.group(1) if m else None), fsn


def _a_libelle_fr(info: dict) -> bool | None:
    des = info.get("designations") or []
    if not des:
        return None  # inconnu
    return any((d.get("language") or "").startswith("fr") for d in des)


async def _lookup_code(session, transcript: list, nom: str, url: str, code: str) -> dict:
    if nom == "LOINC":
        _, d = await _call_tool(session, transcript, "python", "tx_lookup", {"system": url, "code": code})
        return {"terminologie": nom, "system": url, "code": code, "found": bool(d.get("found")),
                "display": d.get("display"), "designations": [], "parents": [], "remplace_par": [], "inactive": False}
    args = {"system": url, "code": code}
    if nom == "SNOMED CT":
        args["version"] = SNOMED_FR
    _, d = await _call_tool(session, transcript, "python", "smt_lookup", args)
    props = d.get("properties") or []
    pv = lambda k: [p.get("value") for p in props if p.get("code") == k]
    inactive = (bool(d.get("inactive")) or "inactive" in pv("status")
                or any(str(x).lower() == "true" for x in pv("deprecated")))
    return {"terminologie": nom, "system": url, "code": code, "found": bool(d.get("found")),
            "display": d.get("display"), "designations": d.get("designations") or [],
            "parents": pv("parent"), "remplace_par": pv("isReplacedBy"), "inactive": inactive}


def _analyse_code(info: dict, label: str, role: str = "Le code proposé") -> list[str]:
    """Alertes sur un code trouvé : inactif, anomalie morphologique, concept racine, pas de libellé FR, libellé incohérent."""
    code, nom, disp = info["code"], info["terminologie"], info.get("display")
    alerts = []
    if info.get("inactive"):
        rp = f", remplacé par {', '.join(map(str, info['remplace_par']))}" if info.get("remplace_par") else ""
        alerts.append(f"{role} {code} ({nom}, « {disp} ») est INACTIF{rp}.")
    fr = None
    if nom == "SNOMED CT":
        tag, fsn = _snomed_nature(info)
        info["nature"] = tag
        if tag == "morphologic abnormality":
            alerts.append(f"{role} {code} (« {disp} ») est une ANOMALIE MORPHOLOGIQUE (« {fsn} ») : pour un problème "
                          f"de l'usager, utiliser le concept de type trouble (disorder) correspondant.")
        if SNOMED_ROOT in (info.get("parents") or []):
            alerts.append(f"{role} {code} (« {disp} ») est un concept RACINE de la hiérarchie « {tag} » : "
                          f"trop générique pour un jeu de valeurs.")
        fr = _a_libelle_fr(info)
        if fr is False:
            alerts.append(f"{role} {code} (« {disp} ») n'a pas de libellé français dans l'édition française SNOMED CT.")
    # Cohérence du libellé : comparée seulement quand le code a un libellé français (LOINC est en anglais)
    if label and nom != "LOINC" and fr is not False:
        textes = [disp or ""] + [d.get("value", "") for d in info.get("designations", [])]
        attendu = _racines(label)
        if attendu and not attendu & set().union(*(_racines(t) for t in textes)):
            # Non bloquant : un synonyme (« bilan de médication » pour « réévaluation prescription ») n'a pas
            # de mot commun avec la demande, comme une erreur de code (« perte de poids » pour « sous-dose »)
            alerts.append(f"À vérifier : {role.lower()} {code} ({nom}) a pour libellé « {disp} », sans mot commun "
                          f"avec « {label} » (synonyme ou erreur de code ?).")
    return alerts


async def _controle_code(session, transcript: list, code: str, label: str) -> dict:
    """Contrôle d'un code proposé dans chaque terminologie compatible avec son format (codes postcoordonnés : chaque partie)."""
    parts = [p.strip() for p in re.split(r"&", code or "") if p.strip()]
    resultats, alertes = [], []
    for part in parts:
        systemes = _systemes_possibles(part)
        if not systemes:
            continue  # format non reconnu (ex. code local d'une TRE) : pas de contrôle
        infos = [i for nom, url in systemes if (i := await _lookup_code(session, transcript, nom, url, part))["found"]]
        if not infos:
            alertes.append(f"Le code proposé {part} n'existe dans aucune des terminologies compatibles avec son format "
                           f"({', '.join(n for n, _ in systemes)}).")
            continue
        for info in infos:
            alertes += _analyse_code(info, label if len(parts) == 1 else "")
            resultats.append({k: info.get(k) for k in ("terminologie", "code", "display", "inactive", "nature",
                                                         "remplace_par")})
    return {"code": code, "resultats": resultats, "alertes": alertes}


# ── Règles de domaine (point 3) ──
# Catégories d'observation FHIR (CodeSystem HL7 observation-category)
_HL7_CATEGORIES = [
    ("signe vital", "vital-signs"), ("signes vitaux", "vital-signs"), ("laboratoire", "laboratory"),
    ("biologie", "laboratory"), ("imagerie", "imaging"), ("examen clinique", "exam"),
    ("questionnaire", "survey"), ("histoire sociale", "social-history"), ("therapie", "therapy"),
    ("activite", "activity"), ("procedure", "procedure"),
]


def _categorie_hl7(label: str) -> str | None:
    n = _norm(label)
    if len(n.split()) > 4:  # une catégorie est un libellé court (« Signe vital », « Résultat de laboratoire »)
        return None
    return next((code for mot, code in _HL7_CATEGORIES if mot in n), None)


# Mots trop généraux pour chercher un JDV existant (ils ramènent des JDV sans rapport)
_REUSE_GENERIC = {"evaluation", "evaluations", "evenement", "evenements", "categorie", "suivi", "autre", "autres"}


async def _reutilisation(session, transcript: list, label: str) -> dict:
    """JDV et codes CI-SIS existants à examiner avant de proposer une création (2 appels par libellé)."""
    mots = sorted({w for w in _key_words(label) if len(w) >= 5 and w not in _REUSE_GENERIC}, key=len, reverse=True)
    jdv, cisis = [], []
    if mots:
        terme = mots[0][:-1] if mots[0].endswith("s") else mots[0]  # « indesirables » → « indesirable »
        _, d = await _call_tool(session, transcript, "python", "smt_list_value_sets", {"search": terme, "count": 10})
        jdv = [{"url": i.get("url"), "titre": i.get("title") or i.get("name")} for i in d.get("items", [])
               if i.get("status") in (None, "active")]
        _, d = await _call_tool(session, transcript, "python", "smt_expand",
                                {"system": CISIS_URL, "filter": " ".join(mots[:2]), "count": 5})
        cisis = [{"code": c["code"], "display": c.get("display")} for c in d.get("contains", []) if not c.get("inactive")]
    return {"jdv": jdv, "cisis": cisis}


async def _atc_vaccin(session, transcript: list, nuva_term: str) -> list[dict]:
    """Groupes ATC (niveau 4, ex. J07BB vaccins grippaux) actifs dont le libellé correspond à la maladie."""
    terme = {"pneumocoque": "pneumoco", "covid": "covid"}.get(nuva_term, nuva_term)
    _, d = await _call_tool(session, transcript, "python", "smt_expand", {"system": ATC_URL, "filter": terme, "count": 30})
    groupes = []
    for c in d.get("contains", []):
        g = c["code"][:5] if c["code"].startswith("J07") and len(c["code"]) >= 5 else None
        if g and g not in groupes:
            groupes.append(g)
    out = []
    for g in groupes[:3]:
        info = await _lookup_code(session, transcript, "ATC", ATC_URL, g)
        if info["found"] and not info["inactive"] and _racines(info["display"] or "") & _racines(nuva_term):
            out.append({"code": g, "display": info["display"], "terminologie": "ATC", "system": ATC_URL})
    return out


async def _priority_candidates(session, transcript: list, recherches: list[dict], contexte: str = "") -> None:
    """Candidats issus des sources prioritaires, cherchés par Python pour garantir l'ordre de recherche :
    JDV Circuit de la biologie ANS (libellés FR, demandes et résultats), chaque code étant marqué s'il
    appartient au ValueSet HL7 des signes vitaux. Contrôle aussi le code proposé dans la demande."""
    _, vs = await _call_tool(session, transcript, "python", "tx_expand_valueset", {})
    vital = {c["code"]: c["display"] for c in vs.get("contains", [])}
    jdv_ok = os.path.isfile(JDV_BIOLOGIE_XLSX)
    jdv_by_code: dict[str, dict] = {}
    for row in (_load_jdv_biologie() if jdv_ok else []):
        if row["code"] not in jdv_by_code or row["liste_restreinte"]:
            jdv_by_code[row["code"]] = row

    for r in recherches:
        cat = _categorie_hl7(r["label"])
        if cat:  # catégorie d'observation FHIR (signe vital, laboratoire…) → CodeSystem HL7 observation-category
            _, d = await _call_tool(session, transcript, "python", "tx_lookup", {"system": HL7_OBS_CATEGORY, "code": cat})
            if d.get("found"):
                r["categorie_hl7"] = {"system": HL7_OBS_CATEGORY, "code": cat, "display": d.get("display")}
                continue
        if _est_vaccination(r, contexte):
            r["vaccination"] = await _vaccination_lot(session, transcript, r["label"])
            r["vaccination"]["vaccin"]["atc"] = await _atc_vaccin(session, transcript, r["vaccination"]["maladie"])
            r["nature"], r["nature_justification"] = _nature_vaccination(contexte, r["label"])
            continue
        cands: dict[str, dict] = {}
        lot = None
        if jdv_ok:
            _, lot = await _call_tool(session, transcript, "python", "jdv_biologie_lot", {"label": r["label"]})
            vitaux = [c for c in lot.get("codes", []) if c["code"] in vital]
            if vitaux:  # signe vital : le ValueSet HL7 des signes vitaux prime
                lot = {**lot, "type": "signe_vital", "codes": vitaux, "total": len(vitaux)}
            for c in lot.get("codes", []):
                c["signe_vital_hl7"] = c["code"] in vital
            ex = lot.get("examen")
            if lot.get("codes") and ex and ex.get("code") and lot["type"] != "signe_vital" \
                    and ex["code"] not in {c["code"] for c in lot["codes"]}:
                # Code de l'examen prescriptible (niveau demande) en tête, pour information
                row = next((x for x in _load_jdv_biologie() if x["niveau"] == "demande" and x["code"] == ex["code"]), {})
                lot["codes"].insert(0, {"code": ex["code"], "libelle_reference": row.get("libelle_reference") or ex["examen"],
                                        "libelle_edition": ex["examen"], "liste_restreinte": False, "rang": 2,
                                        "origine": "examen prescriptible", "signe_vital_hl7": False})
            if lot.get("codes"):
                r["codes_jdv"] = lot
        if jdv_ok and not r.get("codes_jdv"):
            # Biologie, dans l'ordre : 1. liste restreinte (colonne W = O)  2. JDV complet (toutes valeurs de W)
            # (3. LOINC : par Albert via tx_search_loinc, seulement si les rangs 1 et 2 ne donnent rien de pertinent)
            for rang, restreinte in ((1, True), (2, False)):
                found = 0
                for q in _jdv_queries(r["label"]):
                    _, data = await _call_tool(session, transcript, "python", "jdv_biologie_search",
                                               {"filter": q, "count": 6, "liste_restreinte": restreinte})
                    for c in data.get("contains", []):
                        if c["code"] not in cands:
                            cands[c["code"]] = {**c, "rang": rang, "source": data["source"], "recherche": q}
                            found += 1
                    if found >= 6:
                        break
        for c in cands.values():
            c["signe_vital_hl7"] = c["code"] in vital
        r["candidats_prioritaires"] = list(cands.values())[:12]

        code = r.get("code_demande")
        if code:
            jdv_row = jdv_by_code.get(code)
            r["code_demande_controle"] = {
                "code": code,
                "dans_jdv_biologie": bool(jdv_row),
                "libelle_jdv": jdv_row["libelle_reference"] if jdv_row else None,
                "libelle_edition_jdv": jdv_row["libelle_edition"] if jdv_row else None,
                "liste_restreinte_jdv": bool(jdv_row and jdv_row["liste_restreinte"]),
                "signe_vital_hl7": code in vital,
                "libelle_hl7": vital.get(code),
            }

    # Statut de chaque code de biologie (liste restreinte, Circuit de la biologie, LOINC, examen) : un seul appel LOINC
    if jdv_ok and any(r.get("codes_jdv") or (r.get("code_demande") and not r.get("vaccination")) for r in recherches):
        codes = [c["code"] for r in recherches for c in (r.get("codes_jdv") or {}).get("codes", [])]
        codes += [r["code_demande"] for r in recherches if r.get("code_demande") and not r.get("vaccination")]
        _, chk = await _call_tool(session, transcript, "python", "tx_check_loinc", {"codes": sorted(set(codes))})
        loinc = {c["code"]: c["display"] for c in chk.get("contains", [])}
        examens = _examens_by_code()
        for r in recherches:
            for c in (r.get("codes_jdv") or {}).get("codes", []):
                c.update(_statut_code(c["code"], jdv_by_code, examens, loinc))
            if r.get("code_demande_controle"):
                st = _statut_code(r["code_demande"], jdv_by_code, examens, loinc)
                r["code_demande_controle"].update({k: st[k] for k in ("dans_loinc", "libelle_loinc", "examen_prescriptible")})

    for r in recherches:
        # Point 3 : JDV et codes CI-SIS existants, pour les libellés sans source prioritaire déterministe
        if not (r.get("codes_jdv") or r.get("vaccination") or r.get("categorie_hl7")):
            r["reutilisation"] = await _reutilisation(session, transcript, r["label"])
        # Point 1 : contrôle du code proposé (sauf nouveau code local d'une TRE, qui n'existe pas encore)
        nouveau_code_tre = r.get("tre") and not r.get("jdv") and r.get("action") == "ajout"
        if r.get("code_demande") and not nouveau_code_tre:
            r["controle_code"] = await _controle_code(session, transcript, r["code_demande"], r["label"])


async def _run(code_requests: list[dict], tre_urls: dict[str, str], model: str, contexte: str = "") -> dict:
    transcript = []
    async with stdio_client(MCP_SERVER) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = [_to_openai_tool(t) for t in (await session.list_tools()).tools if t.name in ALLOWED_TOOLS]
            tools += _local_tools()

            # ── 0. URLs des TREs non fournies (étape 2 non exécutée) ──
            tre_urls = dict(tre_urls)
            for req in code_requests:
                tre_id = req.get("tre")
                if tre_id and tre_id not in tre_urls:
                    tre_urls[tre_id] = await _resolve_tre_url(session, transcript, tre_id)

            # ── 1. Doublons dans la TRE concernée (déterministe) ──
            recherches = []
            for req in code_requests:
                tre_url = tre_urls.get(req.get("tre", ""))
                doublons = await _find_duplicates(session, transcript, req, tre_url) if tre_url else []
                recherches.append({
                    "label": req["label"],
                    "code_demande": req.get("code"),
                    "action": req.get("action"),
                    "tre": req.get("tre"),
                    "jdv": req.get("jdv"),
                    "code_demande_deja_present": any(d["code"] == req.get("code") for d in doublons),
                    "doublons_tre": doublons,
                    "equivalents": [],
                    "commentaire": "",
                })

            # ── 1b. Sources prioritaires (déterministe) : JDV biologie ANS + appartenance au ValueSet HL7 des signes vitaux ──
            await _priority_candidates(session, transcript, recherches, contexte)

            # ── 2. Équivalents dans les autres terminologies (Albert + outils MCP) ──
            demandes = []
            for r in recherches:
                d = {k: r[k] for k in ("label", "action", "tre", "code_demande", "code_demande_controle",
                                       "candidats_prioritaires", "categorie_hl7") if r.get(k)}
                if r.get("reutilisation") and (r["reutilisation"]["jdv"] or r["reutilisation"]["cisis"]):
                    d["jdv_existants"] = r["reutilisation"]["jdv"]
                    d["codes_cisis_existants"] = r["reutilisation"]["cisis"]
                if r.get("controle_code", {}).get("alertes"):
                    d["alertes_code_demande"] = r["controle_code"]["alertes"]
                if r.get("codes_jdv"):
                    lot = r["codes_jdv"]
                    d["codes_jdv"] = {"type": lot["type"], "examen": lot["examen"],
                                      "codes": [{"code": c["code"], "libelle": c["libelle_reference"],
                                                 "liste_restreinte": c["liste_restreinte"]} for c in lot["codes"]]}
                if r.get("vaccination"):
                    v = r["vaccination"]
                    d["vaccination"] = {
                        "maladie": v["maladie"], "nature_retenue": r.get("nature"),
                        "vaccin_NUVA": [{"code": c["code"], "libelle": c["display"]} for c in v["vaccin"]["codes"]],
                        "acte_CCAM": [{"code": c["code"], "libelle": c["display"]} for c in v["acte"]["ccam"]],
                        "acte_SNOMED_CT": [{"code": c["code"], "libelle": c["display"]} for c in v["acte"]["snomed"]],
                    }
                demandes.append(d)
            messages = [
                {"role": "system", "content": SYSTEM_SEARCH},
                {"role": "user", "content": (
                    f"Contexte de la demande :\n{(contexte or '')[:1500]}\n\n"
                    f"Libellés à rechercher (avec les candidats déjà trouvés dans les sources prioritaires) :\n"
                    f"{json.dumps(demandes, ensure_ascii=False, indent=2)}\n\n"
                    f"TREs concernées (à ignorer) :\n{json.dumps(tre_urls, ensure_ascii=False, indent=2)}"
                )},
            ]
            content = ""
            tout_jdv = all(r.get("codes_jdv") or r.get("vaccination") or r.get("categorie_hl7") for r in recherches)
            for step in range(1, MAX_STEPS + 1):
                # Au dernier tour on retire les outils pour forcer la synthèse
                last = step == MAX_STEPS or tout_jdv
                resp = albert._albert_post(messages, tools=None if last else tools, model=model)
                msg = resp["choices"][0]["message"]
                tool_calls = msg.get("tool_calls") or []
                content = msg.get("content") or ""
                messages.append({k: v for k, v in msg.items() if k in ("role", "content", "tool_calls")})
                if not tool_calls:
                    break
                for tc in tool_calls:
                    text, _ = await _call_tool(session, transcript, step, tc["function"]["name"], tc["function"]["arguments"])
                    messages.append({"role": "tool", "tool_call_id": tc["id"], "content": text})

            # ── 2b. Point 1 : contrôle des équivalents SNOMED CT proposés par Albert (nature, statut, libellé FR) ──
            controles_eq: dict[str, dict] = {}
            for rr in (_parse_final_json(content) or {}).get("recherches", []):
                for e in rr.get("equivalents", []):
                    code = str(e.get("code") or "")
                    est_snomed = "snomed" in f"{e.get('system')} {e.get('terminologie')}".lower()
                    if est_snomed and code and code not in controles_eq and len(controles_eq) < 10:
                        info = await _lookup_code(session, transcript, "SNOMED CT", SNOMED_URL, code)
                        if info["found"]:
                            controles_eq[code] = info

    # ── 3. Fusion ──
    albert_findings = _parse_final_json(content) or {}
    by_label = {_norm(r.get("label")): r for r in albert_findings.get("recherches", [])}
    for i, r in enumerate(recherches):
        found = by_label.get(_norm(r["label"]))
        if found is None and len(recherches) == 1 and albert_findings.get("recherches"):
            found = albert_findings["recherches"][0]
        if found:
            r["equivalents"] = found.get("equivalents", [])
            rangs = {c["code"]: c for c in r.get("candidats_prioritaires", [])}
            for e in r["equivalents"]:
                c = rangs.get(e.get("code"))
                if c:
                    e["rang"] = c["rang"]
                    e["liste_restreinte"] = c.get("liste_restreinte", False)
                elif e.get("source", "").startswith("tx_search_loinc") or "loinc" in (e.get("system") or ""):
                    e.setdefault("rang", 3)
            r["demarche"] = found.get("demarche", "")
            r["action_metier"] = found.get("action_metier", "")
            r["commentaire"] = found.get("commentaire", "")
            r["a_creer"] = bool(found.get("a_creer"))

    for r in recherches:
        if r.get("codes_jdv"):
            r["action_metier"] = _action_lot(r)
            r["commentaire"] = r.get("commentaire", "") if _codes_cites_ok(r.get("commentaire", ""), r) else ""
            r["demarche"] = _demarche_lot(r)
        elif r.get("vaccination"):
            r["action_metier"] = _action_vaccination(r)
            r["demarche"] = _demarche_vaccination(r)
        elif r.get("categorie_hl7"):
            c = r["categorie_hl7"]
            r["action_metier"] = f"Le code HL7 {c['code']} « {c['display']} » correspond."
            r["demarche"] = (f"Catégorie d'observation FHIR → CodeSystem HL7 observation-category "
                             f"({HL7_OBS_CATEGORY}) : code « {c['code']} » vérifié sur tx.fhir.org.")

    # ── 4. Contrôles sur les résultats bruts des outils (indépendants de la synthèse d'Albert) ──
    seen = set()  # (system, code) réellement renvoyés par un outil, hors TRE concernée
    exact_by_label: dict[str, list[dict]] = {}
    concerned = set(tre_urls.values())
    for t in transcript:
        # Les appels Python sur la TRE concernée sont exclus plus bas (system in concerned)
        data = t.get("data") or {}
        for c in data.get("contains", []):
            system = c.get("system") or data.get("system")
            if system in concerned:
                continue
            seen.add((system, c.get("code")))
            exact_by_label.setdefault(_norm(c.get("display")), []).append(
                {"terminologie": system.rstrip("/").split("/")[-1], "system": system,
                 "code": c.get("code"), "display": c.get("display"), "correspondance": "exacte"}
            )
        if data.get("found") and data.get("code"):  # smt_lookup
            seen.add((data.get("system"), data.get("code")))
    for r in recherches:
        for e in r["equivalents"]:
            # Albert recopie parfois mal le system (ex. URL du ValueSet au lieu de http://loinc.org) : le code suffit alors
            e["verifie"] = (e.get("system"), e.get("code")) in seen or e.get("code") in {code for _, code in seen}
        already = {(e.get("system"), e.get("code")) for e in r["equivalents"]}
        for e in exact_by_label.get(_norm(r["label"]), []):
            if (e["system"], e["code"]) not in already:
                r["equivalents"].insert(0, {**e, "verifie": True, "ajoute_par": "python"})
                already.add((e["system"], e["code"]))
        alertes = _code_demande_alerts(r) + (r.get("controle_code") or {}).get("alertes", [])
        # Point 1 : équivalents SNOMED CT — anomalie morphologique, concept racine, inactif, pas de libellé FR
        for e in r["equivalents"]:
            info = controles_eq.get(str(e.get("code")))
            if not info:
                continue
            msgs = _analyse_code(info, "", role="L'équivalent SNOMED CT")
            e["nature_snomed"] = info.get("nature")
            e["libelle_fr"] = _a_libelle_fr(info)
            if info.get("inactive"):
                e["verifie"] = False
            if info.get("nature") == "morphologic abnormality" or SNOMED_ROOT in (info.get("parents") or []):
                e["correspondance"] = "large"
            alertes += [m for m in msgs if "pas de libellé français" not in m]  # le libellé FR est signalé dans le tableau
        r["alertes"] = list(dict.fromkeys(alertes))
        if not (r.get("codes_jdv") or r.get("vaccination") or r.get("categorie_hl7")):
            # Candidats JDV biologie repris par Albert sans rapport avec le libellé (ex. « Colza » pour « col du fémur »)
            r["equivalents"] = [e for e in r["equivalents"]
                                if not (e.get("rang") and not _racines(e.get("display") or "") & _racines(r["label"]))]
            _ajouter_code_demande_valide(r)
            r["action_metier"] = _action_generale(r)

    journal = _build_journal(transcript)
    for t in transcript:
        t.pop("data", None)
    return {
        "findings": {"recherches": recherches, "journal": journal},
        "albert_json_ok": bool(albert_findings),
        "raw_answer": content,
        "transcript": transcript,
    }


def _alertes_controle(r: dict, bloquantes: bool) -> list[str]:
    """Alertes du contrôle du code proposé : bloquantes (inexistant, inactif, morphologie…) ou « À vérifier »."""
    return [a for a in (r.get("controle_code") or {}).get("alertes", []) if a.startswith("À vérifier") != bloquantes]


def _code_valide(r: dict) -> dict | None:
    """Code proposé par le demandeur trouvé et sans alerte bloquante (point 1) ; une alerte « À vérifier » est permise."""
    ctl = r.get("controle_code") or {}
    return ctl["resultats"][0] if ctl.get("resultats") and not _alertes_controle(r, bloquantes=True) else None


def _ajouter_code_demande_valide(r: dict) -> None:
    """Le code proposé, s'il passe les contrôles, figure toujours en tête des équivalents."""
    ok = _code_valide(r)
    if ok and ok["code"] not in {str(e.get("code")) for e in r["equivalents"]}:
        statut = "code proposé (à vérifier)" if _alertes_controle(r, bloquantes=False) else "code proposé (contrôlé)"
        r["equivalents"].insert(0, {"terminologie": ok["terminologie"], "code": ok["code"], "display": ok["display"],
                                    "correspondance": statut, "verifie": True,
                                    "nature_snomed": ok.get("nature"), "ajoute_par": "python"})


def _action_generale(r: dict) -> str:
    """Action pour un libellé hors biologie / vaccination / catégorie HL7, déduite des contrôles (et non d'Albert)."""
    ok = _code_valide(r)
    if ok and _alertes_controle(r, bloquantes=False):
        return (f"Le code proposé {ok['code']} « {ok['display']} » ({ok['terminologie']}) existe, mais son libellé "
                f"ne reprend pas les mots de la demande : vérifier qu'il correspond bien (synonyme ?).")
    if ok:
        return (f"Le code proposé {ok['code']} « {ok['display']} » ({ok['terminologie']}) est valide et "
                f"correspond au libellé.")
    prefixe = "Le code proposé pose problème (voir Anomalies). " if _alertes_controle(r, bloquantes=True) else ""
    bons = [e for e in r["equivalents"] if e.get("verifie") and e.get("correspondance") in ("exacte", "proche")
            and e.get("nature_snomed") != "morphologic abnormality"]
    if bons:
        e = bons[0]
        return prefixe + f"Code à privilégier : {e['code']} « {e.get('display')} » ({e.get('terminologie', '')}), à valider."
    return prefixe + ("Aucun code satisfaisant dans les terminologies interrogées : créer un code CI-SIS MED-xxx "
                      "(ou réutiliser un code CI-SIS existant listé ci-dessous).")


def _code_demande_alerts(r: dict) -> list[str]:
    """Écarts entre le code proposé par le demandeur et les sources de référence (calculés par Python)."""
    code, ctl = r.get("code_demande"), r.get("code_demande_controle")
    if not code or not (ctl or r.get("vaccination")):
        return []
    if not _systemes_possibles(code.split("&")[0].strip()):
        return []  # pas un code (ex. le libellé recopié comme code) : rien à comparer
    if not r.get("vaccination") and not re.match(r"^\d{1,6}-\d$", code):
        return []  # contrôles JDV biologie / signes vitaux / LOINC : seulement pour un code LOINC (sinon point 1)
    alerts = []
    if r.get("vaccination"):
        v, nature = r["vaccination"], r.get("nature")
        vaccins = {c["code"]: c for c in v["vaccin"]["codes"]}
        actes = {c["code"]: c for c in v["acte"]["ccam"] + v["acte"]["snomed"]}
        if nature == "vaccin" and code not in vaccins:
            acte = f" (acte « {actes[code]['display']} »)" if code in actes else ""
            reco = v["vaccin"]["codes"][0] if v["vaccin"]["codes"] else None
            alerts.append(f"Le code proposé {code}{acte} ne désigne pas le vaccin : pour le vaccin administré, "
                          f"utiliser la NUVA" + (f" ({reco['code']} « {reco['display']} »)." if reco else "."))
        elif nature == "acte" and code not in actes:
            alerts.append(f"Le code proposé {code} ne figure pas parmi les actes de vaccination trouvés "
                          f"(CCAM, puis SNOMED CT) pour « {v['maladie']} ».")
        return alerts
    if not ctl["dans_jdv_biologie"] and not ctl["signe_vital_hl7"]:
        if "dans_loinc" not in ctl:
            loinc = ""
        elif ctl["dans_loinc"]:
            loinc = f" Il existe dans LOINC (« {ctl.get('libelle_loinc')} »)."
        else:
            loinc = " Il n'existe pas non plus dans LOINC."
        alerts.append(f"Le code proposé {code} n'est ni dans le JDV Circuit de la biologie ANS, "
                      f"ni dans le ValueSet HL7 des signes vitaux.{loinc}")
    lot = r.get("codes_jdv")
    if lot:  # biologie : comparaison avec la liste complète du JDV
        codes = [c["code"] for c in _resultats(lot)]
        if code in codes:
            return alerts
        examen = lot.get("examen") or {}
        if code == examen.get("code"):
            alerts.append(f"Le code proposé {code} est le code de l'examen prescriptible « {examen['examen']} » "
                          f"(niveau demande) : les résultats sont codés par les {len(codes)} codes du tableau.")
        else:
            libelle = f" (libellé JDV : « {ctl['libelle_edition_jdv']} »)" if ctl.get("libelle_edition_jdv") else ""
            alerts.append(f"Le code proposé {code}{libelle} ne figure pas parmi les {len(codes)} code(s) du JDV "
                          f"Circuit de la biologie retenus pour « {r['label']} ».")
        return alerts
    if ctl["dans_jdv_biologie"] and not ctl.get("liste_restreinte_jdv") and not ctl["signe_vital_hl7"]:
        if any(e.get("rang") == 1 and e.get("verifie") for e in r["equivalents"]):
            alerts.append(f"Le code proposé {code} est dans le JDV Circuit de la biologie ANS mais pas dans sa "
                          f"liste restreinte (colonne W), alors qu'un code de la liste restreinte est proposé.")
    retenus = ([e for e in r["equivalents"] if e.get("retenu") and e.get("verifie")]
               or [e for e in r["equivalents"] if e.get("correspondance") == "exacte" and e.get("verifie")])
    possibles = {e.get("code") for e in r["equivalents"] if e.get("verifie")}
    if retenus and code not in possibles:
        e = retenus[0]
        libelle = f" (libellé JDV : « {ctl['libelle_edition_jdv']} »)" if ctl.get("libelle_edition_jdv") else ""
        alerts.append(f"Le code proposé {code}{libelle} diffère du code retenu {e['code']} « {e.get('display')} ».")
    elif retenus and code != retenus[0].get("code"):
        e = retenus[0]
        alerts.append(f"Le code proposé {code} fait partie des codes possibles, mais le code retenu en priorité "
                      f"est {e['code']} « {e.get('display')} ».")
    return alerts


_TOOL_SOURCES = {
    "smt_list_terminologies": "SMT ANS — catalogue des terminologies",
    "smt_list_value_sets": "SMT ANS — catalogue des jeux de valeurs",
    "smt_expand": "SMT ANS",
    "smt_lookup": "SMT ANS",
    "smt_validate_code": "SMT ANS",
    "smt_translate": "SMT ANS — alignements",
    "tx_search_loinc": "LOINC (tx.fhir.org)",
    "tx_expand_valueset": "HL7 FHIR (tx.fhir.org)",
    "tx_lookup": "tx.fhir.org",
    "jdv_biologie_search": "JDV Circuit de la biologie ANS",
    "jdv_biologie_lot": "JDV Circuit de la biologie ANS — lot de codes",
    "tx_check_loinc": "LOINC (tx.fhir.org) — contrôle d'existence des codes",
}


def _build_journal(transcript: list) -> list[dict]:
    """Journal factuel de la recherche (construit depuis les appels réels, pas par Albert)."""
    journal = []
    for i, t in enumerate(transcript, 1):
        args = t["arguments"] if isinstance(t["arguments"], dict) else {}
        data = t.get("data") or {}
        target = args.get("system") or args.get("value_set_url") or args.get("url") or (
            VITAL_SIGNS_VS if t["tool"] == "tx_expand_valueset" else "")
        source = (data.get("source") if t["tool"].startswith("jdv_biologie") and data.get("source")
                  else _TOOL_SOURCES.get(t["tool"], t["tool"]))
        if target and t["tool"] != "tx_search_loinc":
            source += f" — {target.rstrip('/').split('/')[-1]}"
        query = args.get("filter") or args.get("search") or args.get("code") or args.get("label") or ""
        if t["result"].startswith("ERREUR"):
            outcome = "échec : " + t["result"][9:120]
        elif "found" in data:
            outcome = f"trouvé : {data.get('display')}" if data.get("found") else "non trouvé"
        else:
            n = data.get("total", len(data.get("contains", data.get("items", []))))
            outcome = (f"{n}/{data.get('demandes', n)} code(s) trouvé(s) dans LOINC" if t["tool"] == "tx_check_loinc"
                       else f"{n} résultat(s)")
        journal.append({
            "ordre": i, "par": "Python" if t["step"] == "python" else "Albert",
            "source": source, "recherche": query, "resultat": outcome,
        })
    return journal


def search_codes_with_mcp(code_requests: list[dict], tre_urls: dict[str, str], model: str = albert.ALBERT_MODEL,
                          contexte: str = "") -> dict:
    """Point d'entrée synchrone. Retourne {findings, raw_answer, transcript}."""
    requests_with_label = [r for r in code_requests if r.get("label")]
    if not requests_with_label:
        return {"findings": None, "raw_answer": "", "transcript": []}
    return asyncio.run(_run(requests_with_label, tre_urls, model, contexte))


def _codes_cites_ok(text: str, r: dict) -> bool:
    """Vrai si le texte ne cite aucun code LOINC absent du lot (évite « le code 57022-6 est le bon » pour un panel)."""
    lot_codes = {c["code"] for c in r["codes_jdv"]["codes"]}
    return all(code in lot_codes for code in re.findall(r"\b\d{1,6}-\d\b", text or ""))


def _action_lot(r: dict) -> str:
    """Action métier : déterministe pour un code unique ou un examen ; formulée par Albert pour un choix
    entre variantes d'une analyse (critère de choix), si elle ne cite pas de code hors lot."""
    lot = r["codes_jdv"]
    if len(_resultats(lot)) > 1 and lot["type"] == "analyse":
        action = r.get("action_metier", "")
        if action and _codes_cites_ok(action, r) and "métier" in action:
            return action
    return _default_action(r)


def _demarche_lot(r: dict) -> str:
    lot = r["codes_jdv"]
    n, mots = len(_resultats(lot)), " ".join(_key_words(r["label"]))
    nb_o = sum(c["liste_restreinte"] for c in _resultats(lot))
    examen = lot.get("examen")
    if lot["type"] == "signe_vital":
        return (f"Signe vital → ValueSet HL7 des signes vitaux en priorité : parmi les codes du JDV Circuit de la "
                f"biologie dont le libellé commence par « {mots} », {n} appartien{'nen' if n > 1 else ''}t au "
                f"ValueSet HL7 des signes vitaux et {'sont retenus' if n > 1 else 'est retenu'}.")
    if lot["type"] == "examen":
        return (f"Biologie, examen prescriptible → « {r['label']} » correspond à l'examen « {examen['examen']} » "
                f"(code de la demande {examen['code']}) du JDV Circuit de la biologie ANS. Aucun résultat ne "
                f"s'intitule « {mots} » : on retient les {n} résultats de cet examen en liste restreinte "
                f"(colonne W = O). Pas de recherche LOINC nécessaire.")
    origine = f" et les résultats de l'examen « {examen['examen']} »" if examen else ""
    return (f"Biologie, analyse → JDV Circuit de la biologie ANS : résultats dont le libellé commence par "
            f"« {mots} » en liste restreinte (colonne W = O){origine} : {n} code(s), dont {nb_o} en liste "
            f"restreinte et {n - nb_o} hors liste restreinte. Pas de recherche LOINC nécessaire.")


def demarche_section_markdown(findings: dict | None) -> str:
    if not findings:
        return ""
    lignes = [f"- **{r['label']}** : {r.get('demarche') or 'aucune démarche renseignée.'}"
              for r in findings.get("recherches", [])]
    journal = findings.get("journal", [])
    if journal:
        lignes += ["", "**Journal de recherche** (appels réellement effectués) :", ""]
        lignes += [f"{j['ordre']}. [{j['par']}] {j['source']}"
                   f"{' — « ' + str(j['recherche']) + ' »' if j['recherche'] else ''} → {j['resultat']}"
                   for j in journal]
    return "\n".join(lignes)


def _codes_vaccination(r: dict, nature: str | None = None) -> list[dict]:
    v = r["vaccination"]
    nature = nature or r.get("nature")
    return v["vaccin"]["codes"] if nature == "vaccin" else (v["acte"]["ccam"] or v["acte"]["snomed"])


def _action_vaccination(r: dict) -> str:
    v, nature = r["vaccination"], r.get("nature")
    codes = _codes_vaccination(r)
    if not codes:
        source = "NUVA" if nature == "vaccin" else "CCAM ni SNOMED CT"
        return f"Aucun code trouvé dans la {source} pour « {v['maladie']} » : recherche manuelle à faire."
    if nature == "vaccin":
        c = codes[0]
        autres = f" (autres familles possibles dans le tableau)" if len(codes) > 1 else ""
        return (f"La notion est le vaccin administré : utiliser la NUVA. Code générique proposé : {c['code']} "
                f"« {c['display']} »{autres}. Voir avec le métier si un niveau plus précis (produit, valence) est utile.")
    c = codes[0]
    src = "CCAM" if v["acte"]["ccam"] else "SNOMED CT (aucun acte de vaccination dans la CCAM)"
    return (f"La notion est l'acte de vaccination : code {src} proposé : {c['code']} « {c['display']} ». "
            f"Si le métier a besoin du vaccin lui-même (produit), utiliser la NUVA (tableau ci-dessous).")


def _demarche_vaccination(r: dict) -> str:
    v = r["vaccination"]
    nature = "le vaccin (produit)" if r.get("nature") == "vaccin" else "l'acte de vaccination"
    pourquoi = f", car {r['nature_justification']}" if r.get("nature_justification") else ""
    return (f"Vaccination (« {v['maladie']} ») : vaccin → NUVA ; acte → CCAM puis SNOMED CT. "
            f"Nature retenue : {nature}{pourquoi}. NUVA : {v['vaccin'].get('total_familles', len(v['vaccin']['codes']))} "
            f"famille(s) « Vaccin {v['maladie']}… » (les {len(v['vaccin']['codes'])} plus générales affichées, "
            f"sur {v['vaccin']['total_vaccins_nuva']} vaccins trouvés) ; CCAM : "
            f"{len(v['acte']['ccam'])} acte(s) de vaccination ; SNOMED CT (édition française) : "
            f"{len(v['acte']['snomed'])} concept(s) « vaccination … ».")


def _default_action(r: dict) -> str:
    lot = r.get("codes_jdv") or {}
    n = len(_resultats(lot))
    if n == 1:
        return f"Le code {_resultats(lot)[0]['code']} identifié est le bon."
    if lot.get("type") == "examen":
        return (f"Voir avec le métier s'ils ont une analyse précise en tête, sinon ajouter les {n} codes suivants "
                f"(résultats de l'examen « {lot['examen']['examen']} » en liste restreinte).")
    return "Voir avec le métier quel est le besoin précis, puis faire un choix parmi le tableau suivant."


_NOMS_SYSTEMES = {SNOMED_URL: "SNOMED CT", "http://loinc.org": "LOINC", CIM10_URL: "CIM-10", CIM11_URL: "CIM-11",
                  ATC_URL: "ATC", NUVA_URL: "NUVA", CCAM_URL: "CCAM", CISIS_URL: "CI-SIS"}


def _nom_terminologie(e: dict) -> str:
    """Nom de la terminologie d'un équivalent : celui fourni, sinon déduit du system, sinon du format du code."""
    if e.get("terminologie") and not str(e["terminologie"]).startswith("http"):
        return e["terminologie"]
    if e.get("system") in _NOMS_SYSTEMES:
        return _NOMS_SYSTEMES[e["system"]]
    possibles = _systemes_possibles(str(e.get("code") or ""))
    return possibles[0][0] if len(possibles) == 1 else (e.get("terminologie") or "")


def codes_section_markdown(findings: dict | None) -> str:
    """Contenu de la section « Codes existants » : action + tableau par libellé, construits depuis les données
    (liste complète, non tronquable par le modèle)."""
    if not findings:
        return ""
    blocs = []
    for r in findings.get("recherches", []):
        lot = r.get("codes_jdv")
        lignes = [f"### {r['label']}", ""]
        if r.get("vaccination"):
            v = r["vaccination"]
            nature = r.get("nature")
            pourquoi = f" — {r['nature_justification']}" if r.get("nature_justification") else ""
            lignes += [f"**Nature** : {'vaccin (→ NUVA)' if nature == 'vaccin' else 'acte (→ CCAM puis SNOMED CT)'}"
                       f"{pourquoi}",
                       "", f"**Action** : {r.get('action_metier') or _action_vaccination(r)}", ""]
            n_fam = v["vaccin"].get("total_familles", len(v["vaccin"]["codes"]))
            titre_nuva = "Vaccin — NUVA" + (f" ({len(v['vaccin']['codes'])} familles les plus générales sur {n_fam})"
                                            if n_fam > len(v["vaccin"]["codes"]) else "")
            sections = [(titre_nuva, v["vaccin"]["codes"]),
                        ("Vaccin — ATC (classe de vaccin, codes actifs)", v["vaccin"].get("atc", [])),
                        ("Acte — CCAM", v["acte"]["ccam"]),
                        ("Acte — SNOMED CT (édition française)", v["acte"]["snomed"])]
            if nature != "vaccin":
                sections = sections[2:] + sections[:2]
            for titre, codes in sections:
                lignes += [f"_{titre}_", ""]
                if codes:
                    lignes += ["| Identifiant | Libellé | Terminologie |", "|---|---|---|"]
                    lignes += [f"| {c['code']} | {c['display']} | {c['terminologie']} |" for c in codes]
                else:
                    lignes.append("Aucun code trouvé.")
                lignes.append("")
            blocs.append("\n".join(lignes))
            continue
        if lot:
            lignes += [f"**Action** : {r.get('action_metier') or _default_action(r)}", "",
                       "| Identifiant | Libellé | Liste restreinte Circuit bio | Circuit de la biologie | LOINC "
                       "| Examen prescriptible |", "|---|---|---|---|---|---|"]
            for c in lot["codes"]:
                on = lambda v: "Oui" if v else "Non"
                examen = c.get("examen_prescriptible") or []
                lignes.append(
                    f"| {c['code']} | {c['libelle_reference']} | {on(c.get('liste_restreinte'))} "
                    f"| {on(c.get('dans_circuit_bio', True))} | {on(c.get('dans_loinc'))} "
                    f"| {'Oui (' + ', '.join(examen) + ')' if examen else 'Non'} |")
            if r.get("commentaire"):
                lignes += ["", f"_{r['commentaire']}_"]
        elif r.get("categorie_hl7"):
            c = r["categorie_hl7"]
            lignes += [f"**Action** : {r.get('action_metier')}", "",
                       "| Identifiant | Libellé | Terminologie |", "|---|---|---|",
                       f"| {c['code']} | {c['display']} | HL7 observation-category ({c['system']}) |"]
        else:
            eqs = [e for e in r.get("equivalents", []) if e.get("verifie")]
            if r.get("action_metier"):
                lignes += [f"**Action** : {r['action_metier']}", ""]
            if eqs:
                lignes += ["| Identifiant | Libellé | Terminologie | Correspondance | Libellé FR |",
                           "|---|---|---|---|---|"]
                for e in eqs:
                    fr = {True: "Oui", False: "**Non**"}.get(e.get("libelle_fr"), "")
                    nature = f" ({e['nature_snomed']})" if e.get("nature_snomed") else ""
                    lignes.append(f"| {e.get('code')} | {e.get('display')}{nature} | {_nom_terminologie(e)} | "
                                  f"{e.get('correspondance', '')} | {fr} |")
            else:
                lignes.append("Aucun code trouvé dans les terminologies de référence interrogées.")
            if (r.get("a_creer") or not eqs) and not _code_valide(r):
                lignes += ["", "**À créer** : code CI-SIS `MED-xxx` (aucun code satisfaisant dans les terminologies)."]
            reu = r.get("reutilisation") or {}
            if reu.get("jdv"):
                lignes += ["", "_JDV existants à examiner avant création_ : "
                           + ", ".join(f"{j['titre']}" for j in reu["jdv"][:5])]
            if reu.get("cisis"):
                lignes += ["", "_Codes CI-SIS existants proches_ : "
                           + ", ".join(f"`{c['code']}` {c['display']}" for c in reu["cisis"][:5])]
        blocs.append("\n".join(lignes))
    return "\n\n".join(blocs)


def format_mcp_section(result: dict) -> str:
    """Section markdown injectée dans le prompt de l'analyse finale."""
    findings = result.get("findings")
    if not findings:
        if result.get("raw_answer"):
            return f"### Recherche code / libellé (serveur MCP SMT)\n\n{result['raw_answer']}"
        return ""
    recherches = {"recherches": [
        {k: v for k, v in r.items() if k != "candidats_prioritaires"} for r in findings["recherches"]
    ]}
    journal = "\n".join(
        f"{j['ordre']}. [{j['par']}] {j['source']} — recherche « {j['recherche']} » → {j['resultat']}"
        for j in findings.get("journal", [])
    )
    return (
        "### Recherche code / libellé (serveur MCP SMT)\n\n"
        f"```json\n{json.dumps(recherches, ensure_ascii=False, indent=2)}\n```\n\n"
        f"#### Journal de recherche (appels réellement effectués, dans l'ordre)\n\n{journal}"
    )


# ── Règles et prompt externalisés (regles.toml, prompts/recherche.md) ; les valeurs du code servent de défaut ──
def _appliquer_regles() -> None:
    global SYSTEM_SEARCH, MAX_STEPS, _GENERIC_WORDS, _VACCIN_MALADIES, _INDICES_PRODUIT, _SNOMED_EXCLUS
    global _HL7_CATEGORIES, _REUSE_GENERIC
    from config_regles import prompt, regle
    SYSTEM_SEARCH = prompt("recherche", SYSTEM_SEARCH)
    MAX_STEPS = int(regle("albert.max_allers_retours", MAX_STEPS))
    _GENERIC_WORDS = set(regle("biologie.mots_generiques", _GENERIC_WORDS))
    _VACCIN_MALADIES = {k: tuple(v) for k, v in regle("vaccination.maladies", _VACCIN_MALADIES).items()}
    _INDICES_PRODUIT = [(i["motif"], i["libelle"]) if isinstance(i, dict) else tuple(i)
                        for i in regle("vaccination.regles.indices_produit", _INDICES_PRODUIT)]
    _SNOMED_EXCLUS = tuple(regle("vaccination.regles.snomed_exclus", _SNOMED_EXCLUS))
    _HL7_CATEGORIES = list(regle("categories_hl7", dict(_HL7_CATEGORIES)).items())
    _REUSE_GENERIC = set(regle("reutilisation.mots_exclus", _REUSE_GENERIC))


_appliquer_regles()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Recherche code/libellé via Albert + serveur MCP SMT")
    parser.add_argument("label")
    parser.add_argument("--code", default="")
    parser.add_argument("--tre", default="")
    parser.add_argument("--tre-url", default="")
    parser.add_argument("--model", default=albert.ALBERT_MODEL)
    args = parser.parse_args()
    reqs = [{"code": args.code, "label": args.label, "action": "ajout", "tre": args.tre}]
    urls = {args.tre or "TRE": args.tre_url} if args.tre_url else {}
    out = search_codes_with_mcp(reqs, urls, model=args.model)
    print(json.dumps(out["findings"], ensure_ascii=False, indent=2) if out["findings"] else out["raw_answer"])
    print(f"\n{len(out['transcript'])} appel(s) d'outils MCP")
