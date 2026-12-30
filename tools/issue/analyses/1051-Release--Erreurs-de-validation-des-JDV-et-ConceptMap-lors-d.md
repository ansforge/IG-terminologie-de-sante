# Pré-analyse v2 (tool_calling) — Issue #1051 : [Release] Erreurs de validation des JDV et ConceptMap lors de la release

## Type de demande
bug

## Vérification SMT
- TRE-RN-AutoriteEnregistrement : ⚠️ problème (Code cible 'ARS-N' non valide)
- TRE-RN-DiplomeEtatFrancais : ⚠️ problème (Code cible 'DIPN' non valide)
- JDV-ModeleDocumentCDA-CISIS : ⚠️ problème (Codes sources non valides)
- JDV-Tumeur-CISIS : ⚠️ problème (Codes ICD non valides)
- JDV-ResultatEvaluation-CISIS : ⚠️ problème (Version ICF manquante/code non valide)

## Impacts
JDVs impactés :
- JDV-ModeleDocumentCDA-CISIS
- JDV-Tumeur-CISIS
- JDV-ResultatEvaluation-CISIS
- JDV-J10-XdsFormatCode-CISIS (lié via ConceptMap ASS-AN-CorresModeleCDA-XdsFormatCode-CISIS)

## Codes existants dans les terminologies de référence
Aucun équivalent trouvé dans les terminologies de référence interrogées.

## Démarche de recherche
Recherche détaillée non effectuée (option --mcp non activée).

## Impacts dans les IGs / CI-SIS
Les erreurs impactent directement la validation de l'IG Terminologie de Santé et les CI-SIS suivants :
- **Annuaire / RASS** : Impact sur les bindings liés à l'Autorité d'Enregistrement (JDV-J83).
- **PDSM** : Impact sur les types de documents XDS (JDV-J10-XdsFormatCode-CISIS) via le ConceptMap de correspondance CDA.
- **CI-SIS (Volet Modèles)** : Impact sur la validation des modèles de documents CDA et les JDVs associés (Tumeur, Évaluation).

## Historique
Aucune demande similaire trouvée dans l'historique.

## Anomalies
- **Incohérence ConceptMap / ValueSet** : Les codes sources dans `ASS-AN-CorresModeleCDA-XdsFormatCode-CISIS` et `ASS-AN-FamilleActivite-ActiviteOperationnelle` ne sont pas présents dans leurs ValueSets/CodeSystems respectifs.
- **Incohérence ConceptMap / TRE** : Les codes cibles `ARS-N` (TRE-RN-AutoriteEnregistrement) et `DIPN` (TRE-RN-DiplomeEtatFrancais) sont absents des TREs de référence.
- **Erreurs de définition ValueSet** : 
    - `jdv-tumeur-cisis` : Codes ICD-N invalides ou absents de la version 'N-covid-expanded'.
    - `jdv-resultat-evaluation-cisis` : Absence de version pour le système `http://hln.org/fhir/sid/icf`.
- **Erreur de syntaxe FHIR** : Dans `terminologie-lahn`, l'utilisation de 'Synonym' au lieu de 'synonyme' pour le display name (non conforme aux exigences de langue 'fr').

## Pertinence
**Recevable**. Il s'agit d'un ensemble d'erreurs de validation bloquantes pour la publication de l'IG (Release), révélant des désynchronisations entre les ConceptMaps, les ValueSets et les TREs.

## Solution proposée
1. **Correction des TREs** : Ajouter les codes manquants (`ARS-N`, `DIPN`) ou mettre à jour les ConceptMaps avec les codes corrects.
2. **Nettoyage des ValueSets** : 
    - Supprimer ou corriger les codes ICD invalides dans `jdv-tumeur-cisis`.
    - Spécifier la version obligatoire pour le système ICF dans `jdv-resultat-evaluation-cisis`.
3. **Alignement ConceptMaps** : Vérifier et synchroniser les codes sources des ConceptMaps avec les ValueSets sources (notamment pour le CDA et SERAFINPH).
4. **Correction syntaxique** : Remplacer 'Synonym' par 'synonyme' dans le CodeSystem `terminologie-lahn`.

---
*Sources : [SMT FHIR](https://smt.esante.gouv.fr/fhir/) · Modèle : gemma-4-31b-it · Méthode : tool_calling*
