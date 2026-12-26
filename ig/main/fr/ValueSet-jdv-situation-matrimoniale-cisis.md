This markdown file is for AI - see llms.txt

# Jdv Situation Matrimoniale CISIS - Terminologies de Santé v1.16.0

## ValueSet: Jdv Situation Matrimoniale CISIS 

 
Jdv Situation Matrimoniale CISIS 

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
  "id" : "jdv-situation-matrimoniale-cisis",
  "meta" : {
    "versionId" : "13",
    "lastUpdated" : "2026-11-23T15:14:14.372+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2026-01-14T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-situation-matrimoniale-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.831"
  }],
  "version" : "20261120114401",
  "name" : "JdvSituationMatrimonialeCisis",
  "title" : "Jdv Situation Matrimoniale CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:01+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "Jdv Situation Matrimoniale CISIS",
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
        "code" : "GEN-417",
        "display" : "Pacsé(e)"
      },
      {
        "code" : "GEN-418",
        "display" : "Union libre/Concubinage"
      }]
    },
    {
      "system" : "http://snomed.info/sct",
      "concept" : [{
        "code" : "125681006",
        "display" : "célibataire"
      },
      {
        "code" : "87915002",
        "display" : "marié(e)"
      },
      {
        "code" : "20295000",
        "display" : "divorcé(e)"
      },
      {
        "code" : "33553000",
        "display" : "veuf(-ve)"
      },
      {
        "code" : "13184001",
        "display" : "séparé(e)"
      },
      {
        "code" : "160504008",
        "display" : "situation matrimoniale inconnue"
      }]
    }]
  }
}

```
