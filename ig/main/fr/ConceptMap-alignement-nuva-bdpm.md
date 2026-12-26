This markdown file is for AI - see llms.txt

# Alignement des codes NUVA avec les codes CIS et CIP de la BDPM - Terminologies de Santé v1.16.0

## ConceptMap: Alignement des codes NUVA avec les codes CIS et CIP de la BDPM 



## Resource Content

```json
{
  "resourceType" : "ConceptMap",
  "id" : "alignement-nuva-bdpm",
  "meta" : {
    "versionId" : "29",
    "lastUpdated" : "2026-12-03T11:53:49.171+01:00",
    "tag" : [{
      "system" : "http://terminology.hl7.org/CodeSystem/v3-ObservationValue",
      "code" : "SUBSETTED",
      "display" : "Resource encoded in summary mode"
    }]
  },
  "url" : "https://smt.esante.gouv.fr/fhir/ConceptMap/alignement-nuva-bdpm",
  "version" : "1.0.1183",
  "name" : "Alignement_Codes_NUVA_CIS_CIP_BDMP",
  "title" : "Alignement des codes NUVA avec les codes CIS et CIP de la BDPM",
  "status" : "active",
  "date" : "2026-12-03",
  "publisher" : "Agence du numérique en santé",
  "contact" : [{
    "telecom" : [{
      "system" : "url",
      "value" : "https://smt.esante.gouv.fr/fhir/ConceptMap/alignement-nuva-bdpm"
    }]
  }],
  "useContext" : [{
    "code" : {
      "system" : "http://terminology.hl7.org/CodeSystem/usage-context-type",
      "code" : "task"
    },
    "valueCodeableConcept" : {
      "coding" : [{
        "system" : "https://smt.esante.gouv.fr/terminologie-ncit",
        "code" : "C142485",
        "display" : "alignement des données"
      }],
      "text" : "Aligner les codes CIS et CIP de NUVA avec les codes CIS et CIP du BDPM"
    }
  }],
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "FR",
      "display" : "France (la)"
    }]
  }],
  "sourceCanonical" : "https://smt.esante.gouv.fr/terminologie-nuva?vs",
  "targetCanonical" : "https://smt.esante.gouv.fr/terminologie-bdpm?vs"
}

```
