This markdown file is for AI - see llms.txt

# JDV Score Asa CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Score Asa CISIS 

 
JDV Score Asa CISIS 

 **References** 

This value set is not used here; it may be used elsewhere (e.g. specifications and/or implementations that use this content)

###  Recherche en live sur le SMT 

Indiquer un mot clé puis taper sur "enter" :

```
Requête sur le SMT
```

### Logical Definition (CLD)

 

### Expansion

-------

 [Description of the above table(s)](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#terminology). 



## Resource Content

```json
{
  "resourceType" : "ValueSet",
  "id" : "jdv-score-asa-cisis",
  "meta" : {
    "versionId" : "20",
    "lastUpdated" : "2026-11-23T15:14:08.186+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2020-05-07T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-score-asa-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.501"
  }],
  "version" : "20261120114400",
  "name" : "JdvScoreAsaCisis",
  "title" : "JDV Score Asa CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:00+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Score Asa CISIS",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "FR",
      "display" : "France (la)"
    }]
  }],
  "compose" : {
    "include" : [{
      "system" : "http://snomed.info/sct",
      "concept" : [{
        "code" : "413495001",
        "display" : "classe I du système de classification de l'état physique de l'American Society of Anesthesiologists"
      },
      {
        "code" : "413496000",
        "display" : "classe II du système de classification de l'état physique de l'American Society of Anesthesiologists"
      },
      {
        "code" : "413497009",
        "display" : "classe III du système de classification de l'état physique de l'American Society of Anesthesiologists"
      },
      {
        "code" : "413498004",
        "display" : "classe IV du système de classification de l'état physique de l'American Society of Anesthesiologists"
      },
      {
        "code" : "413499007",
        "display" : "classe V du système de classification de l'état physique de l'American Society of Anesthesiologists"
      },
      {
        "code" : "413500003",
        "display" : "classe VI du système de classification de l'état physique de l'American Society of Anesthesiologists"
      }]
    }]
  }
}

```
