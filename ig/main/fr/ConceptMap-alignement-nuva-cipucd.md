This markdown file is for AI - see llms.txt

# Alignement des codes NUVA avec les codes CIP de la CIP_CUD - Terminologies de Santé v1.16.0

## ConceptMap: Alignement des codes NUVA avec les codes CIP de la CIP_CUD 



## Resource Content

```json
{
  "resourceType" : "ConceptMap",
  "id" : "alignement-nuva-cipucd",
  "meta" : {
    "versionId" : "34",
    "lastUpdated" : "2026-12-03T11:53:53.918+01:00",
    "tag" : [{
      "system" : "http://terminology.hl7.org/CodeSystem/v3-ObservationValue",
      "code" : "SUBSETTED",
      "display" : "Resource encoded in summary mode"
    }]
  },
  "url" : "https://smt.esante.gouv.fr/fhir/ConceptMap/alignement-nuva-cipucd",
  "version" : "1.0.1183",
  "name" : "Alignement_Codes_NUVA_CIP_CIPUCD",
  "title" : "Alignement des codes NUVA avec les codes CIP de la CIP_CUD",
  "status" : "active",
  "date" : "2026-12-03",
  "publisher" : "Agence du numérique en santé",
  "contact" : [{
    "telecom" : [{
      "system" : "url",
      "value" : "https://smt.esante.gouv.fr/fhir/ConceptMap/alignement-nuva-cipucd"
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
      "text" : "Aligner les codes CIP de NUVA avec les codes CIP du CIP_UCD"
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
  "targetCanonical" : "https://smt.esante.gouv.fr/terminologie-cip_ucd?vs"
}

```
