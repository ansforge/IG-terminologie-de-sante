# Pré-analyse v2 (tool_calling) — Issue #1048 : TRE_r392 : le fichier .tabs publié sur mos.esante.gouv.fr est vide

## Type de demande
bug

## Vérification SMT
TRE-R392-type-act-smsse-regulee : ⚠️ problème (Contenu présent dans le SMT mais fichier .tabs publié vide).

## Impacts
Aucun JDV impacté directement par la structure, mais l'ensemble des systèmes consommant le fichier `.tabs` de cette TRE sont impactés par l'absence de données.

## Codes existants dans les terminologies de référence
Aucun équivalent trouvé dans les terminologies de référence interrogées.

## Démarche de recherche
Recherche détaillée non effectuée (option --mcp non activée).

## Impacts dans les IGs / CI-SIS
Aucune recherche dans les IGs effectuée.

## Historique
Aucune demande similaire trouvée dans l'historique.

## Anomalies
Le fichier `.tabs` publié sur le portail MOS est vide (280 octets, en-têtes uniquement) alors que la version correspondante dans le SMT (20261221120000) contient 5 069 codes. Il s'agit d'une rupture de cohérence entre le référentiel de gestion (SMT) et le point de diffusion (MOS).

## Pertinence
**Recevable**. Le signalement est précis, documenté par une URL et une comparaison entre le SMT et le fichier publié.

## Solution proposée
Forcer la régénération et la republication du fichier `TRE_r392-type-act-smsse-regulee.tabs` sur le site mos.esante.gouv.fr à partir des données du SMT. Vérifier si le problème de génération a affecté d'autres versions antérieures (notamment celle du 2 novembre mentionnée).

---
*Sources : [SMT FHIR](https://smt.esante.gouv.fr/fhir/) · Modèle : gemma-4-31b-it · Méthode : tool_calling*
