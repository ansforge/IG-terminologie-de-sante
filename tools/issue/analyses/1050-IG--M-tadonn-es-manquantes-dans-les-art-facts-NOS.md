# Pré-analyse v2 (tool_calling) — Issue #1050 : [IG] Métadonnées manquantes dans les artéfacts NOS

## Type de demande
autre (Évolution structurelle des artéfacts NOS)

## Vérification SMT
Aucune TRE ou JDV spécifique n'est visée par cette demande de modification de profil.

## Impacts
L'ensemble des TREs et JDVs du NOS seront impactés par le passage aux nouveaux profils `PublishableCodeSystem` et `PublishableValueSet`.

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
**Recevable**. La demande vise à aligner les artéfacts FHIR avec la réalité opérationnelle du suivi des nomenclatures (actuellement sur Excel) et à enrichir la traçabilité (SI maître, consommateurs) via des profils standardisés et des extensions.

## Solution proposée
1. Créer le profil FHIR `PublishableCodeSystem` (basé sur CRMI) pour les TREs.
2. Créer le profil FHIR `PublishableValueSet` (basé sur CRMI) pour les JDVs.
3. Définir et implémenter une extension ANS spécifique pour le renseignement des "SI consommateurs".
4. Mettre à jour les métadonnées (`author`, `editor`, `reviewer`, `endorser`, `artifactComment`) de l'ensemble des artéfacts NOS existants.

---
*Sources : [SMT FHIR](https://smt.esante.gouv.fr/fhir/) · Modèle : gemma-4-31b-it · Méthode : tool_calling*
