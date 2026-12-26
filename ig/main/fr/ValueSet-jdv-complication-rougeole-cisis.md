This markdown file is for AI - see llms.txt

# Jdv Complication Rougeole CISIS - Terminologies de Santé v1.16.0

## ValueSet: Jdv Complication Rougeole CISIS 

 
Jdv Complication Rougeole CISIS 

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
  "id" : "jdv-complication-rougeole-cisis",
  "meta" : {
    "versionId" : "11",
    "lastUpdated" : "2026-11-23T15:12:45.511+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2026-04-08T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-complication-rougeole-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.847"
  }],
  "version" : "20261120114401",
  "name" : "JdvComplicationRougeoleCisis",
  "title" : "Jdv Complication Rougeole CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:01+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "Jdv Complication Rougeole CISIS",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "FR",
      "display" : "France (la)"
    }]
  }],
  "compose" : {
    "include" : [{
      "system" : "http://hl7.org/fhir/sid/icd-10",
      "concept" : [{
        "code" : "B05.9",
        "display" : "Rougeole sans complication"
      },
      {
        "code" : "B05.0",
        "display" : "Rougeole compliquée d'une encéphalite"
      },
      {
        "code" : "B05.2",
        "display" : "Rougeole compliquée d'une pneumopathie"
      },
      {
        "code" : "B05.8",
        "display" : "Rougeole avec autres complications"
      }]
    }]
  }
}

```
