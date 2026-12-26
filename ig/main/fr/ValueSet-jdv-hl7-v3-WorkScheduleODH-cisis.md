This markdown file is for AI - see llms.txt

# WorkScheduleODH - Terminologies de Santé v1.16.0

## ValueSet: WorkScheduleODH 

 
WorkScheduleODH 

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
  "id" : "jdv-hl7-v3-WorkScheduleODH-cisis",
  "meta" : {
    "versionId" : "15",
    "lastUpdated" : "2026-11-23T15:14:51.266+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2019-01-01T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-hl7-v3-WorkScheduleODH-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:2.16.840.1.113883.1.11.20561"
  }],
  "version" : "20261120114400",
  "name" : "WorkScheduleODH",
  "title" : "WorkScheduleODH",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:00+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "WorkScheduleODH",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "FR",
      "display" : "France (la)"
    }]
  }],
  "compose" : {
    "include" : [{
      "system" : "http://terminology.hl7.org/CodeSystem/v3-ObservationValue",
      "concept" : [{
        "code" : "DS",
        "display" : "Journée (par exemple : entre 6h et 18h)"
      },
      {
        "code" : "EMS",
        "display" : "Matin (entre 2h et 14h)"
      },
      {
        "code" : "ES",
        "display" : "Après-midi (entre 14h et minuit)"
      },
      {
        "code" : "NS",
        "display" : "Nuit (entre 21h et 8h)"
      },
      {
        "code" : "RSWN",
        "display" : "Variable (journées, soirées, avec parfois des nuits)"
      },
      {
        "code" : "RSWON",
        "display" : "Variable (journées, soirées, sans nuits ni soirées)"
      },
      {
        "code" : "SS",
        "display" : "Journée avec coupure de 2 à 4 heures."
      },
      {
        "code" : "VLS",
        "display" : "Horaires de longue durée (17h ou plus)"
      },
      {
        "code" : "VS",
        "display" : "Irrégulier avec information à court terme"
      }]
    }]
  }
}

```
