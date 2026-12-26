This markdown file is for AI - see llms.txt

# JDV Score Braden Perception Sensorielle CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Score Braden Perception Sensorielle CISIS 

 
JDV Score Braden Perception Sensorielle CISIS 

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
  "id" : "jdv-score-braden-perception-sensorielle-cisis",
  "meta" : {
    "versionId" : "20",
    "lastUpdated" : "2026-11-23T15:14:09.628+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2020-07-09T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-score-braden-perception-sensorielle-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.505"
  }],
  "version" : "20261120114400",
  "name" : "JdvScoreBradenPerceptionSensorielleCisis",
  "title" : "JDV Score Braden Perception Sensorielle CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:00+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Score Braden Perception Sensorielle CISIS",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "FR",
      "display" : "France (la)"
    }]
  }],
  "compose" : {
    "include" : [{
      "system" : "http://loinc.org",
      "concept" : [{
        "code" : "LA9603-7",
        "display" : "Complètement limitée"
      },
      {
        "code" : "LA9604-5",
        "display" : "Très limitée"
      },
      {
        "code" : "LA9605-2",
        "display" : "Légèrement limitée"
      },
      {
        "code" : "LA9606-0",
        "display" : "Aucune atteinte"
      }]
    }]
  }
}

```
