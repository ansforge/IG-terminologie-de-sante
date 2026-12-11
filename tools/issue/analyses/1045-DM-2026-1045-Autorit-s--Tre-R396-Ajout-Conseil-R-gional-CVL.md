# Pré-analyse v2 (tool_calling) — Issue #1045 : DM-2026_1045_Autorités__Tre R396_Ajout Conseil Régional CVL

## Type de demande
DM-TRE

## Vérification SMT
- TRE-R396-Autorite : ⚠️ problème (absente ou non publiée selon l'historique et le contexte)
- JDV-J360-AutoriteRegulationFiness-CISIS : ⚠️ problème (statut non vérifié, dépendante de la TRE-R396)

## Impacts
JDV-J360-AutoriteRegulationFiness-CISIS.

## Codes existants dans les terminologies de référence

### Conseil Régional du Val de Loire

**Action** : Aucun code satisfaisant dans les terminologies interrogées : créer un code CI-SIS MED-xxx (ou réutiliser un code CI-SIS existant listé ci-dessous).

Aucun code trouvé dans les terminologies de référence interrogées.

**À créer** : code CI-SIS `MED-xxx` (aucun code satisfaisant dans les terminologies).

## Démarche de recherche

- **Conseil Régional du Val de Loire** : Recherche d'équivalents pour une autorité régionale. Consultation de la TRE-R60 (Autorité d'enregistrement) via smt_expand. Seuls l'ARS et la DREETS de la région Centre-Val de Loire ont été trouvés, aucun code correspondant au Conseil Régional.

**Journal de recherche** (appels réellement effectués) :

1. [Python] SMT ANS — catalogue des terminologies — « R396 » → 1 résultat(s)
2. [Python] SMT ANS — tre-r396-autorite — « Conseil Régional du Val de Loire » → 1 résultat(s)
3. [Python] SMT ANS — tre-r396-autorite — « Conseil Régional Loire » → 0 résultat(s)
4. [Python] HL7 FHIR (tx.fhir.org) — observation-vitalsignresult → 13 résultat(s)
5. [Python] JDV Circuit de la biologie ANS — lot de codes (règles Python) — « Conseil Régional du Val de Loire » → 0 résultat(s)
6. [Python] JDV Circuit de la biologie ANS — liste restreinte (colonne W = O) — « Conseil Régional du Val de Loire » → 0 résultat(s)
7. [Python] JDV Circuit de la biologie ANS — liste restreinte (colonne W = O) — « Conseil Régional Val Loire » → 0 résultat(s)
8. [Python] JDV Circuit de la biologie ANS — liste restreinte (colonne W = O) — « Conseil » → 0 résultat(s)
9. [Python] JDV Circuit de la biologie ANS — liste restreinte (colonne W = O) — « Régional » → 0 résultat(s)
10. [Python] JDV Circuit de la biologie ANS — liste restreinte (colonne W = O) — « Loire » → 0 résultat(s)
11. [Python] JDV Circuit de la biologie ANS — toutes les valeurs — « Conseil Régional du Val de Loire » → 0 résultat(s)
12. [Python] JDV Circuit de la biologie ANS — toutes les valeurs — « Conseil Régional Val Loire » → 0 résultat(s)
13. [Python] JDV Circuit de la biologie ANS — toutes les valeurs — « Conseil » → 0 résultat(s)
14. [Python] JDV Circuit de la biologie ANS — toutes les valeurs — « Régional » → 0 résultat(s)
15. [Python] JDV Circuit de la biologie ANS — toutes les valeurs — « Loire » → 0 résultat(s)
16. [Python] LOINC (tx.fhir.org) — contrôle d'existence des codes → 0/1 code(s) trouvé(s) dans LOINC
17. [Python] SMT ANS — catalogue des jeux de valeurs — « regional » → 0 résultat(s)
18. [Python] SMT ANS — terminologie-cisis — « regional conseil » → 0 résultat(s)
19. [Albert] SMT ANS — catalogue des terminologies — « profession role specialite » → 0 résultat(s)
20. [Albert] SMT ANS — catalogue des terminologies — « autorité » → 2 résultat(s)
21. [Albert] SMT ANS — TRE-R60-AutoriteEnregistrement — « Conseil Régional Centre Val de Loire » → 2 résultat(s)

## Impacts dans les IGs / CI-SIS
Aucune recherche dans les IGs effectuée.

## Historique
Plusieurs demandes similaires (#973, #954, #953) ont été analysées. Elles étaient toutes marquées comme **À étudier** car la TRE-R396-Autorite était absente du SMT, nécessitant une vérification de son statut (création oubliée ou retired) avant toute modification.

## Anomalies
- **Absence de la TRE** : La TRE-R396-Autorite semble absente du SMT ou non publiée, ce qui est confirmé par le contexte de l'issue (dépendance avec l'issue #856 pour l'initialisation).
- **Incohérence de libellé** : Le demandeur mentionne "Conseil Régional Centre Val de Loire" dans le contexte, mais demande l'ajout de "Conseil Régional du Val de Loire" (omission du mot "Centre").

## Pertinence
**Recevable** (sous réserve de publication de la TRE).
La demande est légitime pour le fonctionnement du FINESS. L'ajout du code `CR-24` est cohérent avec la structure de codification des autorités régionales (similaire à `ARS-24`).

## Solution proposée
1. **Finaliser l'initialisation de la TRE-R396-Autorite** (en lien avec l'issue #856) pour qu'elle soit disponible dans le SMT.
2. **Ajouter le code** `CR-24` avec le libellé corrigé "Conseil Régional Centre-Val de Loire" dans la TRE-R396-Autorite.
3. **Mettre à jour le JDV-J360-AutoriteRegulationFiness-CISIS** pour y inclure ce nouveau code.

---
*Sources : [SMT FHIR](https://smt.esante.gouv.fr/fhir/) · Modèle : gemma-4-31b-it · Méthode : tool_calling*
