This markdown file is for AI - see llms.txt

# JDV Issue Grossesse CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Issue Grossesse CISIS 

 
JDV Issue Grossesse CISIS 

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
  "id" : "jdv-issue-grossesse-cisis",
  "meta" : {
    "versionId" : "19",
    "lastUpdated" : "2026-11-23T15:13:17.264+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2022-08-04T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-issue-grossesse-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.731"
  }],
  "version" : "20261120114401",
  "name" : "JdvIssueGrossesseCisis",
  "title" : "JDV Issue Grossesse CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:01+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Issue Grossesse CISIS",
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
        "code" : "O01",
        "display" : "Môle hydatiforme"
      },
      {
        "code" : "O00",
        "display" : "Grossesse extra-utérine"
      },
      {
        "code" : "O03",
        "display" : "Avortement spontané"
      },
      {
        "code" : "O04.-0",
        "display" : "Interruption médicale volontaire de grossesse [IVG dans le cadre légal]"
      },
      {
        "code" : "O04",
        "display" : "Avortement médical"
      },
      {
        "code" : "P95",
        "display" : "Mort fœtale (de cause non précisée)"
      }]
    },
    {
      "system" : "http://snomed.info/sct",
      "concept" : [{
        "code" : "3950001",
        "display" : "naissance"
      }]
    }]
  }
}

```
