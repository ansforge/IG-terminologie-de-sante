# Pré-analyse v2 (tool_calling) — Issue #1046 : Création de Surspecialités Transversales pour le CNOM

## Type de demande
DM-TRE

## Vérification SMT
TRE-R359-SurspecialiteTransversale : 🆕 à créer (ou extension d'une TRE en cours de création selon le contexte du ticket #1018).

## Impacts
Aucun JDV impacté identifié.

## Codes existants dans les terminologies de référence

### FST Infectiologie pédiatrique

**Action** : Aucun code satisfaisant dans les terminologies interrogées : créer un code CI-SIS MED-xxx (ou réutiliser un code CI-SIS existant listé ci-dessous).

Aucun code trouvé dans les terminologies de référence interrogées.

**À créer** : code CI-SIS `MED-xxx` (aucun code satisfaisant dans les terminologies).

### FST Phoniatrie

**Action** : Code à privilégier : 1303764007 « Phoniatrics » (SNOMED CT), à valider.

| Identifiant | Libellé | Terminologie | Correspondance | Libellé FR |
|---|---|---|---|---|
| 1303764007 | Phoniatrics (qualifier value) | SNOMED CT | proche | **Non** |

**À créer** : code CI-SIS `MED-xxx` (aucun code satisfaisant dans les terminologies).

## Démarche de recherche

- **FST Infectiologie pédiatrique** : Recherche effectuée dans les TREs de spécialités et professions du NOS (TRE_R38_SpecialiteOrdinale, TRE_G15_ProfessionSante) avec les mots-clés 'infectiologie pédiatrique' puis 'infectiologie'. Aucun résultat correspondant n'a été trouvé.
- **FST Phoniatrie** : Recherche effectuée dans les TREs de spécialités et professions du NOS (TRE_R38_SpecialiteOrdinale, TRE_G15_ProfessionSante) sans succès. Une recherche dans SNOMED CT a permis d'identifier le concept 'Phoniatrics'.

**Journal de recherche** (appels réellement effectués) :

1. [Python] SMT ANS — catalogue des terminologies — « R359 » → 1 résultat(s)
2. [Python] SMT ANS — TRE-R359-SurspecialiteTransversale — « FST Infectiologie pédiatrique » → 0 résultat(s)
3. [Python] SMT ANS — TRE-R359-SurspecialiteTransversale — « Infectiologie pédiatrique » → 0 résultat(s)
4. [Python] SMT ANS — TRE-R359-SurspecialiteTransversale — « FST Phoniatrie » → 0 résultat(s)
5. [Python] SMT ANS — TRE-R359-SurspecialiteTransversale — « Phoniatrie » → 0 résultat(s)
6. [Python] HL7 FHIR (tx.fhir.org) — observation-vitalsignresult → 13 résultat(s)
7. [Python] JDV Circuit de la biologie ANS — lot de codes (règles Python) — « FST Infectiologie pédiatrique » → 0 résultat(s)
8. [Python] JDV Circuit de la biologie ANS — liste restreinte (colonne W = O) — « FST Infectiologie pédiatrique » → 0 résultat(s)
9. [Python] JDV Circuit de la biologie ANS — liste restreinte (colonne W = O) — « Infectiologie » → 0 résultat(s)
10. [Python] JDV Circuit de la biologie ANS — liste restreinte (colonne W = O) — « pédiatrique » → 0 résultat(s)
11. [Python] JDV Circuit de la biologie ANS — toutes les valeurs — « FST Infectiologie pédiatrique » → 0 résultat(s)
12. [Python] JDV Circuit de la biologie ANS — toutes les valeurs — « Infectiologie » → 0 résultat(s)
13. [Python] JDV Circuit de la biologie ANS — toutes les valeurs — « pédiatrique » → 0 résultat(s)
14. [Python] JDV Circuit de la biologie ANS — lot de codes (règles Python) — « FST Phoniatrie » → 0 résultat(s)
15. [Python] JDV Circuit de la biologie ANS — liste restreinte (colonne W = O) — « FST Phoniatrie » → 0 résultat(s)
16. [Python] JDV Circuit de la biologie ANS — liste restreinte (colonne W = O) — « Phoniatrie » → 0 résultat(s)
17. [Python] JDV Circuit de la biologie ANS — toutes les valeurs — « FST Phoniatrie » → 0 résultat(s)
18. [Python] JDV Circuit de la biologie ANS — toutes les valeurs — « Phoniatrie » → 0 résultat(s)
19. [Python] LOINC (tx.fhir.org) — contrôle d'existence des codes → 0/2 code(s) trouvé(s) dans LOINC
20. [Python] SMT ANS — catalogue des jeux de valeurs — « infectiologie » → 0 résultat(s)
21. [Python] SMT ANS — terminologie-cisis — « infectiologie pediatrique » → 0 résultat(s)
22. [Python] SMT ANS — catalogue des jeux de valeurs — « phoniatrie » → 0 résultat(s)
23. [Python] SMT ANS — terminologie-cisis — « phoniatrie » → 0 résultat(s)
24. [Albert] SMT ANS — catalogue des terminologies — « profession specialite role » → 0 résultat(s)
25. [Albert] SMT ANS — catalogue des terminologies — « specialite » → 5 résultat(s)
26. [Albert] SMT ANS — catalogue des terminologies — « profession » → 5 résultat(s)
27. [Albert] SMT ANS — TRE-R38-SpecialiteOrdinale — « infectiologie pédiatrique » → 0 résultat(s)
28. [Albert] SMT ANS — TRE-R38-SpecialiteOrdinale — « phoniatrie » → 0 résultat(s)
29. [Albert] SMT ANS — TRE-G15-ProfessionSante — « infectiologie pédiatrique » → 0 résultat(s)
30. [Albert] SMT ANS — TRE-R38-SpecialiteOrdinale — « infectiologie » → 0 résultat(s)
31. [Albert] SMT ANS — TRE-G15-ProfessionSante — « phoniatrie » → 0 résultat(s)
32. [Albert] SMT ANS — sct — « phoniatrie » → 7 résultat(s)
33. [Python] SMT ANS — sct — « 1303764007 » → trouvé : Phoniatrics

## Impacts dans les IGs / CI-SIS
Aucune recherche dans les IGs effectuée.

## Historique
Le ticket mentionne une demande précédente (#1018) concernant la création de FST pour le CNOM, ce qui justifie la cohérence de la présente demande.

## Anomalies
Aucune anomalie détectée.

## Pertinence
**Recevable**. La demande émane du CNOM pour des surspécialités transversales (FST) nécessaires au RPPS/RASS. Bien qu'un code SNOMED CT existe pour la phoniatrie, la création de codes spécifiques dans la TRE dédiée aux surspécialités du CNOM est cohérente avec la gestion des nomenclatures ordinales.

## Solution proposée
Procéder à l'ajout des deux codes suivants dans la TRE `TRE_R359_SurspecialiteTransversale` :
- `SST28` : FST Infectiologie pédiatrique
- `SST29` : FST Phoniatrie

---
*Sources : [SMT FHIR](https://smt.esante.gouv.fr/fhir/) · Modèle : gemma-4-31b-it · Méthode : tool_calling*
