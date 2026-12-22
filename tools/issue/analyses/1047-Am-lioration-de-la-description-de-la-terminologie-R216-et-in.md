# Pré-analyse v2 (tool_calling) — Issue #1047 : Amélioration de la description de la terminologie R216 et indiquer quelle terminologie utiliser pour indiquer le responsable légal

## Type de demande
autre (Amélioration de documentation/description de TRE).

## Vérification SMT
- TRE-R216-HL7RoleCode : ⚠️ problème (Statut/version non vérifiés via SMT)
- TRE-R260-HL7RoleClass : ⚠️ problème (Statut/version non vérifiés via SMT)

## Impacts
Aucun JDV impacté directement par une modification de description.

## Codes existants dans les terminologies de référence
Aucun équivalent trouvé dans les terminologies de référence interrogées.

## Démarche de recherche
Recherche détaillée non effectuée (option --mcp non activée).

## Impacts dans les IGs / CI-SIS
L'issue impacte le guide **hl7-fr-core** (https://hl7.fr/ig/fhir/core), notamment via les ValueSets suivants :
- `FRCoreValueSetPatientRelationType`
- `FRCoreValueSetPatientContactRole`
L'ambiguïté entre la classe de rôle (R260) et le code de rôle (R216) pour la notion de "Responsable légal" peut induire des erreurs d'implémentation dans le profilage des contacts du patient.

## Historique
Aucune demande similaire trouvée dans l'historique.

## Anomalies
- **Ambiguïté sémantique** : Il existe un chevauchement de libellés ("Responsable légal") entre la TRE-R260 (GUARD) et la TRE-R216 (RESPRSN), ce qui rend la distinction entre "classe de rôle" et "code de rôle" confuse pour les utilisateurs.
- **Données SMT** : Le statut et la version des TREs n'ont pas été vérifiés.

## Pertinence
**Recevable**. La clarification des descriptions de terminologies est essentielle pour garantir l'interopérabilité et le bon usage des ressources FHIR (notamment pour le lien entre `Patient` et `PatientContact`).

## Solution proposée
Mettre à jour les descriptions des deux CodeSystems pour lever l'ambiguïté :
1. **TRE-R260-HL7RoleClass** : Préciser que cette terminologie définit la *catégorie* ou la *classe* du rôle (ex: `GUARD` pour le rôle global de tuteur/responsable légal).
2. **TRE-R216-HL7RoleCode** : Préciser que cette terminologie définit le *code spécifique* du rôle, en soulignant que `RESPRSN` désigne spécifiquement un responsable légal qui n'est pas un membre de la famille.
3. Documenter explicitement dans les descriptions le lien de complémentarité entre ces deux TREs.

---
*Sources : [SMT FHIR](https://smt.esante.gouv.fr/fhir/) · Modèle : gemma-4-31b-it · Méthode : tool_calling*
