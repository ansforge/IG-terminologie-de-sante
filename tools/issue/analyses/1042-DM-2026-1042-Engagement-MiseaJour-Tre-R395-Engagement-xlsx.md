# Pré-analyse v2 (tool_calling) — Issue #1042 : DM-2026_1042_Engagement_MiseaJour_Tre R395 Engagement.xlsx

## Type de demande
DM-TRE

## Vérification SMT
- TRE-R395-Engagement : ⚠️ problème (absente ou non synchronisée selon historique)
- TRE-R378-MotifArrete : ⚠️ problème (absente ou non synchronisée selon historique)

## Impacts
Aucun JDV impacté identifié dans les données fournies.

## Codes existants dans les terminologies de référence
Aucun équivalent trouvé dans les terminologies de référence interrogées.

## Démarche de recherche
Recherche détaillée non effectuée (option --mcp non activée).

## Impacts dans les IGs / CI-SIS
Aucune recherche dans les IGs effectuée.

## Historique
Plusieurs demandes similaires ont été identifiées (#957, #932, #896) concernant les TRE-R395 et TRE-R378. Dans tous ces cas, la pertinence était "À étudier" car les terminologies étaient absentes du SMT, nécessitant une confirmation de création ou une synchronisation.

## Anomalies
- **Absence SMT** : Les TRE-R395-Engagement et TRE-R378-MotifArrete ne sont pas détectées dans le SMT (confirmé par les données SMT collectées et l'historique).
- **Incohérence de version** : Le demandeur fait référence à une version v1.15.0 de l'IG Terminologie de Santé, mais les ressources ne sont pas présentes dans l'outil de gestion terminologique.

## Pertinence
**À étudier**
La demande est métierement justifiée par des ateliers FINESS, mais elle s'appuie sur des TREs qui ne sont pas encore présentes ou actives dans le SMT. Il est impossible d'ajouter des codes à des TREs inexistantes dans le référentiel technique.

## Solution proposée
1. **Vérification technique** : Confirmer si les TRE-R395 et TRE-R378 ont été créées dans un environnement de pré-production ou si elles doivent être créées *ex nihilo* dans le SMT.
2. **Création/Import** : Procéder à la création des CodeSystems FHIR pour la TRE-R395 et la TRE-R378 selon les spécifications de l'IG v1.15.0.
3. **Mise à jour** : Une fois les TREs actives, intégrer les nouveaux types et sous-types d'engagement fournis dans le fichier Excel.

---
*Sources : [SMT FHIR](https://smt.esante.gouv.fr/fhir/) · Modèle : gemma-4-31b-it · Méthode : tool_calling*
