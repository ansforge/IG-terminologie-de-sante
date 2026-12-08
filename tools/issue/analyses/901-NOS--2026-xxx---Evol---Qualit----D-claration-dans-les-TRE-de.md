# Pré-analyse v2 (tool_calling) — Issue #901 : NOS- 2026-xxx - Evol - Qualité - Déclaration dans les TRE des Filtres utilisés dans les JDV

## Type de demande
autre (Évolution structurelle / Qualité)

## Vérification SMT
Aucune TRE ou JDV spécifique n'est mentionnée dans la demande.
(🆕 à créer : potentiellement une nouvelle TRE pour les filtres FHIR si la demande est validée).

## Impacts
Aucun JDV impacté à ce stade.

## Codes existants dans les terminologies de référence
Aucun équivalent trouvé dans les terminologies de référence interrogées.

## Démarche de recherche
Recherche détaillée non effectuée (option --mcp non activée).

## Impacts dans les IGs / CI-SIS
Aucune recherche dans les IGs effectuée.

## Historique
Aucune demande similaire trouvée dans l'historique.

## Anomalies
Aucune anomalie détectée.

## Pertinence
**À étudier**. La demande porte sur une amélioration de la modélisation terminologique (déplacement de définitions de filtres depuis des ValueSets vers des CodeSystems/TREs) pour s'aligner sur les bonnes pratiques FHIR. Cependant, elle repose sur une suggestion d'IA sans spécification technique précise des filtres concernés ni des TREs cibles.

## Solution proposée
Lancer une phase d'étude technique pour identifier :
1. Quels sont les "filtres" actuellement définis en dur dans les JDV qui gagneraient à être isolés dans une TRE.
2. Si une TRE générique pour les filtres FHIR est nécessaire ou si ces filtres doivent être intégrés dans des TREs métiers existantes.
3. L'impact sur les clients consommant les JDV actuels en cas de migration vers un CodeSystem.

---
*Sources : [SMT FHIR](https://smt.esante.gouv.fr/fhir/) · Modèle : gemma-4-31b-it · Méthode : tool_calling*
