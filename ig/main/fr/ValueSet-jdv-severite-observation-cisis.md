This markdown file is for AI - see llms.txt

# JDV Severite Observation CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Severite Observation CISIS 

 
JDV Severite Observation CISIS 

 **References** 

Ce jeu de valeurs n'est pas utilisé ici ; il peut être utilisé autre part (par exemple dans les spécifications et / ou implémentations qui utilisent ce contenu)

###  Recherche en live sur le SMT 

Indiquer un mot clé puis taper sur "enter" :

```
Requête sur le SMT
```

### Définition logique (CLD)

 

### Expansion

-------

 [Description du (des) tableau(x) ci-dessus](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#terminology). 



## Resource Content

```json
{
  "resourceType" : "ValueSet",
  "id" : "jdv-severite-observation-cisis",
  "meta" : {
    "versionId" : "20",
    "lastUpdated" : "2026-11-23T15:14:13.054+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2022-11-14T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-severite-observation-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.675"
  }],
  "version" : "20261120114401",
  "name" : "JdvSeveriteObservationCisis",
  "title" : "JDV Severite Observation CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:01+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Severite Observation CISIS",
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
        "code" : "442452003",
        "display" : "mise en jeu du pronostic vital"
      },
      {
        "code" : "24484000",
        "display" : "gravité sévère"
      },
      {
        "code" : "371924009",
        "display" : "gravité modérée à sévère"
      },
      {
        "code" : "6736007",
        "display" : "gravité modérée"
      },
      {
        "code" : "371923003",
        "display" : "gravité légère à modérée"
      },
      {
        "code" : "255604002",
        "display" : "gravité légère"
      }]
    }]
  }
}

```
