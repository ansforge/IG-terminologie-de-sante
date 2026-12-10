# Pré-analyse v2 (tool_calling) — Issue #557 : FINESS+ 2025-557 -LOT 4  Engagements - Mise en obsolescence de la TRE_R278_FinessConvention 

## Type de demande
DM-TRE

## Vérification SMT
TRE-R278-FinessConvention : ⚠️ problème (Statut actuel à vérifier, demande de passage en "retired")

## Impacts
Aucun JDV impacté mentionné.

## Codes existants dans les terminologies de référence
Aucun équivalent trouvé dans les terminologies de référence interrogées.

## Démarche de recherche
Recherche détaillée non effectuée (option --mcp non activée).

## Impacts dans les IGs / CI-SIS
Aucune recherche dans les IGs effectuée.

## Historique
L'issue #957 mentionnait la création d'une `TRE-R395-Engagement` (absente du SMT à l'époque), laquelle semble être la nouvelle TRE englobant les données de la `TRE-R278-FinessConvention` selon le contexte de la présente demande.

## Anomalies
Aucune anomalie détectée.

## Pertinence
**Recevable**. La demande s'inscrit dans une évolution cohérente du référentiel FINESS+ visant à consolider les conventions dans une TRE unique dédiée aux engagements.

## Solution proposée
1. Passer le statut de la ressource `CodeSystem` `TRE-R278-FinessConvention` à `retired`.
2. Fixer la date de mise à jour du statut à la date de publication des NOS Finess+ (septembre 2025).
3. Pour les exports non-FHIR, renseigner la date de fin de validité de l'ensemble des codes de cette TRE à la date de publication des NOS Finess+.

---
*Sources : [SMT FHIR](https://smt.esante.gouv.fr/fhir/) · Modèle : gemma-4-31b-it · Méthode : tool_calling*
