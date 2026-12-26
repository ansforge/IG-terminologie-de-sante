This markdown file is for AI - see llms.txt

# JDV Classification Acr 2 CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Classification Acr 2 CISIS 

 
JDV Classification Acr 2 CISIS 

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
  "id" : "jdv-classification-acr-2-cisis",
  "meta" : {
    "versionId" : "19",
    "lastUpdated" : "2026-11-23T15:12:36.338+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2021-09-07T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-classification-acr-2-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.650"
  }],
  "version" : "20261120114400",
  "name" : "JdvClassificationAcr2Cisis",
  "title" : "JDV Classification Acr 2 CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:00+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Classification Acr 2 CISIS",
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
        "code" : "MED-1064",
        "display" : "En attente BI-RADS ACR 0"
      },
      {
        "code" : "MED-129",
        "display" : "Normal BI-RADS ACR 1"
      },
      {
        "code" : "MED-130",
        "display" : "Bénin BI-RADS ACR 2"
      },
      {
        "code" : "MED-131",
        "display" : "Anormal BI-RADS ACR 3"
      },
      {
        "code" : "MED-132",
        "display" : "Anormal BI-RADS ACR 4"
      },
      {
        "code" : "MED-133",
        "display" : "Anormal BI-RADS ACR 5"
      }]
    }]
  }
}

```
