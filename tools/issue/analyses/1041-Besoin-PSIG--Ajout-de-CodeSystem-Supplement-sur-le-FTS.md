# Pré-analyse v2 (tool_calling) — Issue #1041 : [Besoin PSIG] Ajout de CodeSystem Supplement sur le FTS

## Type de demande
DM-TRE

## Vérification SMT
- JDV-HL7-V3-AdministrativeGender-CISIS : ⚠️ problème (Statut/version non vérifiés via SMT)
- JDV-J11-RelationPatient-CISIS : ⚠️ problème (Statut/version non vérifiés via SMT)
- JDV-Specimen-Type-Rougeole-CISIS : ⚠️ problème (Statut/version non vérifiés via SMT)

## Impacts
JDVs impactés par la modification :
- JDV-HL7-V3-AdministrativeGender-CISIS
- JDV-J11-RelationPatient-CISIS
- JDV-Specimen-Type-Rougeole-CISIS

## Codes existants dans les terminologies de référence
Aucun équivalent trouvé dans les terminologies de référence interrogées.

## Démarche de recherche
Recherche détaillée non effectuée (option --mcp non activée).

## Impacts dans les IGs / CI-SIS
Les JDVs concernés sont utilisés dans les documents suivants :
- **CI-SIS (document-core)** : `StructureDefinition-fr-cda-related-entity.txt`, `StructureDefinition-fr-related-person-document.txt` et `StructureDefinition-fr-patient-ins-document.txt` utilisent le **JDV-J11-RelationPatient-CISIS**.
- **IG document-core** : Utilisation du **JDV-J11-RelationPatient-CISIS**.

L'ajout des CodeSystems supplements est nécessaire pour assurer la cohérence et la résolution des codes utilisés dans ces bindings.

## Historique
Aucune demande similaire trouvée dans l'historique.

## Anomalies
- Les données SMT collectées indiquent que le statut et la version des JDVs n'ont pas été vérifiés.
- Absence de CodeSystems supplements correspondants sur le FTS pour les URLs HL7 citées, alors que des surcharges de traductions existent déjà dans les JDVs.

## Pertinence
**Recevable**. La demande vise à aligner l'infrastructure technique (FTS) avec les usages actuels des IGs et CI-SIS. Les traductions sont déjà définies dans les JDVs, il s'agit donc de formaliser les CodeSystems sources pour permettre une gestion terminologique propre.

## Solution proposée
Créer et importer sur le FTS les CodeSystems supplements suivants :
1. `http://terminology.hl7.org/CodeSystem/v3-AdministrativeGender`
2. `http://terminology.hl7.org/CodeSystem/v3-SpecimenType`
3. `http://terminology.hl7.org/CodeSystem/v2-0487`
4. `http://terminology.hl7.org/CodeSystem/v3-RoleCode`

---
*Sources : [SMT FHIR](https://smt.esante.gouv.fr/fhir/) · Modèle : gemma-4-31b-it · Méthode : tool_calling*
