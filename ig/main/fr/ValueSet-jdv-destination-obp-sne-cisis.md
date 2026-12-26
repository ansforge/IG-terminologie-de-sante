This markdown file is for AI - see llms.txt

# JDV Destination Obp Sne CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Destination Obp Sne CISIS 

 
JDV Destination Obp Sne CISIS 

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
  "id" : "jdv-destination-obp-sne-cisis",
  "meta" : {
    "versionId" : "19",
    "lastUpdated" : "2026-11-23T15:12:52.251+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2010-01-01T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-destination-obp-sne-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.702"
  }],
  "version" : "20261120114401",
  "name" : "JdvDestinationObpSneCisis",
  "title" : "JDV Destination Obp Sne CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:01+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Destination Obp Sne CISIS",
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
        "code" : "ORG-141",
        "display" : "Unité Kangourou"
      },
      {
        "code" : "GEN-092.06.05",
        "display" : "Autre type de service"
      }]
    },
    {
      "system" : "http://snomed.info/sct",
      "concept" : [{
        "code" : "309904001",
        "display" : "unité de soins intensifs"
      },
      {
        "code" : "405269005",
        "display" : "unité de soins intensifs néonatals"
      },
      {
        "code" : "1279968000",
        "display" : "service de néonatalogie"
      },
      {
        "code" : "309967005",
        "display" : "service de chirurgie"
      }]
    }]
  }
}

```
