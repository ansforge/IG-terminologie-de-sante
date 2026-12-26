This markdown file is for AI - see llms.txt

# Days Of Week - Terminologies de Santé v1.16.0

## ValueSet: Days Of Week 

 
Days Of Week 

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
  "id" : "jdv-hl7-days-of-week-cisis",
  "meta" : {
    "versionId" : "11",
    "lastUpdated" : "2026-11-23T15:12:20.169+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2025-07-11T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-hl7-days-of-week-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:2.16.840.1.113883.4.642.3.512"
  }],
  "version" : "20261120114402",
  "name" : "DaysOfWeek",
  "title" : "Days Of Week",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:02+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "Days Of Week",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "FR",
      "display" : "France (la)"
    }]
  }],
  "compose" : {
    "include" : [{
      "system" : "http://hl7.org/fhir/days-of-week",
      "concept" : [{
        "code" : "mon",
        "display" : "lundi"
      },
      {
        "code" : "tue",
        "display" : "mardi"
      },
      {
        "code" : "wed",
        "display" : "mercredi"
      },
      {
        "code" : "thu",
        "display" : "jeudi"
      },
      {
        "code" : "fri",
        "display" : "vendredi"
      },
      {
        "code" : "sat",
        "display" : "samedi"
      },
      {
        "code" : "sun",
        "display" : "dimanche"
      }]
    }]
  }
}

```
