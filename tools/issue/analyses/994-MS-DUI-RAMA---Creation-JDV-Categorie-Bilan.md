# Pré-analyse v2 (tool_calling) — Issue #994 : MS-DUI-RAMA - Creation-JDV_Categorie-Bilan

## Type de demande
DM-JDV

## Vérification SMT
JDV-Jxx-CategorieSuiviEtatUsager-CISIS : 🆕 à créer.

## Impacts
Aucun.

## Codes existants dans les terminologies de référence
Aucun équivalent trouvé dans les terminologies de référence interrogées.

## Démarche de recherche
Recherche détaillée non effectuée (option --mcp non activée).

## Impacts dans les IGs / CI-SIS
La recherche dans les CI-SIS (tddui-fhir et pdsm) montre l'utilisation de JDVs liés aux standards XDS (Facility, PracticeSetting, Class, Type, Format), mais aucun JDV ne correspond à la catégorisation du suivi de l'état de l'usager. La création de ce nouveau JDV est donc nécessaire pour supporter le cas d'usage RAMA.

## Historique
Aucune demande similaire trouvée dans l'historique.

## Anomalies
Aucune anomalie détectée.

## Pertinence
**Recevable**. La demande vise à créer un jeu de valeurs pour qualifier la nature d'un suivi (Bilan, Observation, Réévaluation prescription) dans le cadre du rapport d'activités médicales annuel (RAMA). Les codes SNOMED CT proposés sont sémantiquement cohérents avec les concepts demandés.

## Solution proposée
Créer le ValueSet FHIR `JDV-Jxx-CategorieSuiviEtatUsager-CISIS` avec les codes suivants issus de SNOMED CT :
- `386053000` : Bilan
- `182777000` : Observation
- `182836005` : Réévaluation prescription

---
*Sources : [SMT FHIR](https://smt.esante.gouv.fr/fhir/) · Modèle : gemma-4-31b-it · Méthode : tool_calling*
