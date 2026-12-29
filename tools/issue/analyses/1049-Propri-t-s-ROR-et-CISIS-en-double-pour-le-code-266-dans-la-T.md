# Pré-analyse v2 (tool_calling) — Issue #1049 : Propriétés ROR et CISIS en double pour le code 266 dans la TreR397CategorieEntiteGeographiqueExercice

## Type de demande
bug

## Vérification SMT
TRE-R397-CategorieEntiteGeographiqueExercice : ✅ existe et actif

## Impacts
Aucun JDV impacté par cette correction technique de propriétés.

## Codes existants dans les terminologies de référence

### Dispensaire Antivénérien

**Action** : Code à privilégier : 266 « Dispensaire Antivénérien » (TRE R66 Categorie Etablissement), à valider.

| Identifiant | Libellé | Terminologie | Correspondance | Libellé FR |
|---|---|---|---|---|
| 266 | Dispensaire Antivénérien | TRE R66 Categorie Etablissement | exacte |  |

## Démarche de recherche

- **Dispensaire Antivénérien** : Recherche d'équivalents pour un type d'entité géographique/établissement. Après échec dans SNOMED CT, la recherche dans la TRE R66 (Catégorie Établissement) a permis de trouver un code identique (266) avec le même libellé exact.

**Journal de recherche** (appels réellement effectués) :

1. [Python] SMT ANS — catalogue des terminologies — « R397 » → 1 résultat(s)
2. [Python] SMT ANS — tre-r397-categorie-entite-geographique-exercice — « Dispensaire Antivénérien » → 1 résultat(s)
3. [Python] HL7 FHIR (tx.fhir.org) — observation-vitalsignresult → 13 résultat(s)
4. [Python] JDV Circuit de la biologie ANS — lot de codes (règles Python) — « Dispensaire Antivénérien » → 0 résultat(s)
5. [Python] JDV Circuit de la biologie ANS — liste restreinte (colonne W = O) — « Dispensaire Antivénérien » → 0 résultat(s)
6. [Python] JDV Circuit de la biologie ANS — liste restreinte (colonne W = O) — « Dispensaire » → 0 résultat(s)
7. [Python] JDV Circuit de la biologie ANS — liste restreinte (colonne W = O) — « Antivénérien » → 0 résultat(s)
8. [Python] JDV Circuit de la biologie ANS — toutes les valeurs — « Dispensaire Antivénérien » → 0 résultat(s)
9. [Python] JDV Circuit de la biologie ANS — toutes les valeurs — « Dispensaire » → 0 résultat(s)
10. [Python] JDV Circuit de la biologie ANS — toutes les valeurs — « Antivénérien » → 0 résultat(s)
11. [Python] LOINC (tx.fhir.org) — contrôle d'existence des codes → 0/1 code(s) trouvé(s) dans LOINC
12. [Python] SMT ANS — catalogue des jeux de valeurs — « antivenerien » → 0 résultat(s)
13. [Python] SMT ANS — terminologie-cisis — « antivenerien dispensaire » → 0 résultat(s)
14. [Albert] SMT ANS — catalogue des terminologies — « profession role specialite » → 0 résultat(s)
15. [Albert] SMT ANS — sct — « Dispensaire Antivénérien » → 0 résultat(s)
16. [Albert] SMT ANS — sct — « Dispensaire » → 0 résultat(s)
17. [Albert] SMT ANS — catalogue des terminologies — « entite geographique » → 1 résultat(s)
18. [Albert] SMT ANS — catalogue des terminologies — « etablissement » → 1 résultat(s)
19. [Albert] SMT ANS — TRE-R66-CategorieEtablissement — « Dispensaire Antivénérien » → 1 résultat(s)

## Impacts dans les IGs / CI-SIS
Aucune recherche dans les IGs effectuée.

## Historique
L'issue #1040 concernait également une mise à jour technique de propriétés (SpecialisationROR, Parent, Domaine) pour un autre code de la TRE-R397, validée comme recevable.

## Anomalies
L'anomalie signalée est une redondance de données : les propriétés `ROR` et `CISIS` sont présentes en double avec la valeur `true` pour le code 266.

## Pertinence
**Recevable**
La demande vise à corriger une erreur de saisie/doublon de propriétés dans la ressource FHIR, ce qui est nécessaire pour garantir la qualité et la conformité du CodeSystem.

## Solution proposée
Mettre à jour le code `266` (« Dispensaire Antivénérien ») dans la `TRE-R397-CategorieEntiteGeographiqueExercice` en supprimant les occurrences redondantes des propriétés `ROR` et `CISIS` pour n'en conserver qu'une seule instance chacune avec la valeur `true`.

---
*Sources : [SMT FHIR](https://smt.esante.gouv.fr/fhir/) · Modèle : gemma-4-31b-it · Méthode : tool_calling*
