This markdown file is for AI - see llms.txt

# JDV Mode De Transport CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Mode De Transport CISIS 

 
JDV Mode De Transport CISIS 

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
  "id" : "jdv-mode-de-transport-cisis",
  "meta" : {
    "versionId" : "19",
    "lastUpdated" : "2026-11-23T15:13:36.627+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2010-01-01T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-mode-de-transport-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.140"
  }],
  "version" : "20261120114402",
  "name" : "JdvModeDeTransportCisis",
  "title" : "JDV Mode De Transport CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:02+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Mode De Transport CISIS",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "FR",
      "display" : "France (la)"
    }]
  }],
  "compose" : {
    "include" : [{
      "system" : "https://smt.esante.gouv.fr/fhir/CodeSystem/terminologie-cisis",
      "concept" : [{
        "code" : "ORG-152",
        "display" : "Police"
      },
      {
        "code" : "ORG-153",
        "display" : "SAMU, SMUR terrestre"
      },
      {
        "code" : "ORG-154",
        "display" : "Ambulance publique"
      },
      {
        "code" : "ORG-155",
        "display" : "Ambulance privée"
      },
      {
        "code" : "ORG-156",
        "display" : "Taxi"
      },
      {
        "code" : "ORG-157",
        "display" : "Moyens personnels"
      },
      {
        "code" : "ORG-158",
        "display" : "SAMU, SMUR Hélicoptère"
      },
      {
        "code" : "ORG-159",
        "display" : "Pompier"
      },
      {
        "code" : "ORG-160",
        "display" : "VSL"
      },
      {
        "code" : "ORG-202",
        "display" : "Véhicule individuel"
      },
      {
        "code" : "ORG-203",
        "display" : "Véhicule collectif"
      },
      {
        "code" : "ORG-204",
        "display" : "Transport en commun"
      },
      {
        "code" : "ORG-205",
        "display" : "Modes doux"
      },
      {
        "code" : "GEN-092.06.08",
        "display" : "Autre mode de transport"
      }]
    }]
  }
}

```
