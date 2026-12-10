# Pré-analyse v2 (tool_calling) — Issue #1043 : Création TRE Liste d'action référentiel Ma Certif Pro Santé

## Type de demande
DM-TRE

## Vérification SMT
TRE-Action_Referentiel_MCPS : 🆕 à créer

## Impacts
Aucun.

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
**Recevable**. La demande concerne la création d'une nouvelle nomenclature (TRE) pour supporter le téléservice "Ma Certif Pro Santé", basée sur des référentiels publiés au Journal Officiel. Le besoin d'identifiants uniques pour l'interopérabilité avec des tiers de confiance (HAS, DPC, ANDPH) justifie la création d'une TRE.

## Solution proposée
Créer la TRE `TRE-Action_Referentiel_MCPS` selon le standard FHIR R4 avec l'URL canonique `https://mos.esante.gouv.fr/NOS/TRE_Rxx-Action_Referentiel_MCPS/FHIR/TRE-Rxx-Action_Referentiel_MCPS` (le numéro Rxx sera attribué selon le séquençage ANS) en intégrant les 2 900 actions fournies dans le fichier joint.

---
*Sources : [SMT FHIR](https://smt.esante.gouv.fr/fhir/) · Modèle : gemma-4-31b-it · Méthode : tool_calling*
