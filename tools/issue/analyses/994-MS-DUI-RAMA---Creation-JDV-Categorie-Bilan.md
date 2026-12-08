# Pré-analyse v2 (tool_calling) — Issue #994 : MS-DUI-RAMA - Creation-JDV_Categorie-Bilan

## Type de demande
DM-JDV

## Vérification SMT
JDV-Jxx-CategorieSuiviEtatUsager-CISIS : 🆕 à créer.

## Impacts
Aucun.

## Codes existants dans les terminologies de référence

### Bilan

**Action** : Le code proposé 386053000 « procédure d'évaluation » (SNOMED CT) existe, mais son libellé ne reprend pas les mots de la demande : vérifier qu'il correspond bien (synonyme ?).

| Identifiant | Libellé | Terminologie | Correspondance | Libellé FR |
|---|---|---|---|---|
| 386053000 | procédure d'évaluation (procedure) | SNOMED CT | code proposé (à vérifier) |  |

### Observation

**Action** : Le code proposé 182777000 « surveillance du patient » (SNOMED CT) existe, mais son libellé ne reprend pas les mots de la demande : vérifier qu'il correspond bien (synonyme ?).

| Identifiant | Libellé | Terminologie | Correspondance | Libellé FR |
|---|---|---|---|---|
| 182777000 | surveillance du patient (regime/therapy) | SNOMED CT | code proposé (à vérifier) |  |

### Réévaluation prescription

**Action** : Le code proposé 182836005 « bilan de médication » (SNOMED CT) existe, mais son libellé ne reprend pas les mots de la demande : vérifier qu'il correspond bien (synonyme ?).

| Identifiant | Libellé | Terminologie | Correspondance | Libellé FR |
|---|---|---|---|---|
| 182836005 | bilan de médication (procedure) | SNOMED CT | code proposé (à vérifier) |  |

## Démarche de recherche

- **Bilan** : Le libellé 'Bilan' est ici utilisé comme catégorie de suivi (évaluation de l'état de santé). Les candidats prioritaires issus du JDV Biologie concernent des bilans transfusionnels spécifiques et ne conviennent pas. Le code SNOMED CT proposé (procédure d'évaluation) est le concept le plus générique et approprié pour désigner l'acte de réaliser un bilan.
- **Observation** : Les candidats prioritaires du JDV Biologie sont des observations de résultats d'analyses (aspect du sérum, etc.) et ne correspondent pas à la notion de 'catégorie de suivi'. Le code SNOMED CT 'surveillance du patient' traduit l'idée d'une observation continue ou ponctuelle de l'état de l'usager.
- **Réévaluation prescription** : Le code SNOMED CT proposé 'bilan de médication' (Medication review) correspond exactement au concept de réévaluation d'une prescription médicamenteuse.

**Journal de recherche** (appels réellement effectués) :

1. [Python] HL7 FHIR (tx.fhir.org) — observation-vitalsignresult → 13 résultat(s)
2. [Python] JDV Circuit de la biologie ANS — lot de codes — « Bilan » → 0 résultat(s)
3. [Python] JDV Circuit de la biologie ANS — liste restreinte (colonne W = O) — « Bilan » → 0 résultat(s)
4. [Python] JDV Circuit de la biologie ANS — toutes les valeurs — « Bilan » → 11 résultat(s)
5. [Python] JDV Circuit de la biologie ANS — lot de codes — « Observation » → 0 résultat(s)
6. [Python] JDV Circuit de la biologie ANS — liste restreinte (colonne W = O) — « Observation » → 4 résultat(s)
7. [Python] JDV Circuit de la biologie ANS — toutes les valeurs — « Observation » → 47 résultat(s)
8. [Python] JDV Circuit de la biologie ANS — lot de codes (règles Python) — « Réévaluation prescription » → 0 résultat(s)
9. [Python] JDV Circuit de la biologie ANS — liste restreinte (colonne W = O) — « Réévaluation prescription » → 0 résultat(s)
10. [Python] JDV Circuit de la biologie ANS — liste restreinte (colonne W = O) — « Réévaluation » → 0 résultat(s)
11. [Python] JDV Circuit de la biologie ANS — liste restreinte (colonne W = O) — « prescription » → 0 résultat(s)
12. [Python] JDV Circuit de la biologie ANS — toutes les valeurs — « Réévaluation prescription » → 0 résultat(s)
13. [Python] JDV Circuit de la biologie ANS — toutes les valeurs — « Réévaluation » → 0 résultat(s)
14. [Python] JDV Circuit de la biologie ANS — toutes les valeurs — « prescription » → 0 résultat(s)
15. [Python] LOINC (tx.fhir.org) — contrôle d'existence des codes → 0/3 code(s) trouvé(s) dans LOINC
16. [Python] SMT ANS — sct — « 386053000 » → trouvé : procédure d'évaluation
17. [Python] SMT ANS — sct — « 182777000 » → trouvé : surveillance du patient
18. [Python] SMT ANS — catalogue des jeux de valeurs — « reevaluation » → 0 résultat(s)
19. [Python] SMT ANS — terminologie-cisis — « reevaluation prescription » → échec : Error executing tool smt_expand: [E_BACKEND_HTTP] HTTP 422 pour POST ValueSet/$expand : Could not compare as nu
20. [Python] SMT ANS — sct — « 182836005 » → trouvé : bilan de médication
21. [Albert] SMT ANS — sct — « 386053000 » → trouvé : procédure d'évaluation
22. [Albert] SMT ANS — sct — « 182777000 » → trouvé : surveillance du patient
23. [Albert] SMT ANS — sct — « 182836005 » → trouvé : bilan de médication
24. [Python] SMT ANS — sct — « 386053000 » → trouvé : procédure d'évaluation
25. [Python] SMT ANS — sct — « 182777000 » → trouvé : surveillance du patient
26. [Python] SMT ANS — sct — « 182836005 » → trouvé : bilan de médication

## Impacts dans les IGs / CI-SIS
Aucune recherche dans les IGs effectuée.

## Historique
Aucune demande similaire trouvée dans l'historique.

## Anomalies

- À vérifier : le code proposé 386053000 (SNOMED CT) a pour libellé « procédure d'évaluation », sans mot commun avec « Bilan » (synonyme ou erreur de code ?).
- À vérifier : le code proposé 182777000 (SNOMED CT) a pour libellé « surveillance du patient », sans mot commun avec « Observation » (synonyme ou erreur de code ?).
- À vérifier : le code proposé 182836005 (SNOMED CT) a pour libellé « bilan de médication », sans mot commun avec « Réévaluation prescription » (synonyme ou erreur de code ?).

## Pertinence
**Recevable**
La demande vise à créer un jeu de valeurs pour qualifier le type de suivi d'un usager dans le cadre du RAMA. Les codes SNOMED CT proposés sont sémantiquement cohérents avec les concepts métiers (évaluation, surveillance, revue de médication), même si les libellés exacts diffèrent.

## Solution proposée
Créer le ValueSet FHIR `JDV-Jxx-CategorieSuiviEtatUsager-CISIS` avec les codes suivants :
- `386053000` | Bilan (Libellé SNOMED : procédure d'évaluation)
- `182777000` | Observation (Libellé SNOMED : surveillance du patient)
- `182836005` | Réévaluation prescription (Libellé SNOMED : bilan de médication)

---
*Sources : [SMT FHIR](https://smt.esante.gouv.fr/fhir/) · Modèle : gemma-4-31b-it · Méthode : tool_calling*
