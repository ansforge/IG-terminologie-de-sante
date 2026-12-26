This markdown file is for AI - see llms.txt

# JDV Statut Tabagique CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Statut Tabagique CISIS 

 
JDV Statut Tabagique CISIS 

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
  "id" : "jdv-statut-tabagique-cisis",
  "meta" : {
    "versionId" : "17",
    "lastUpdated" : "2026-11-23T15:14:20.731+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2022-01-10T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-statut-tabagique-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.667"
  }],
  "version" : "20261120114401",
  "name" : "JdvStatutTabagiqueCisis",
  "title" : "JDV Statut Tabagique CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:01+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Statut Tabagique CISIS",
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
        "code" : "449868002",
        "display" : "fume quotidiennement"
      },
      {
        "code" : "428041000124106",
        "display" : "fume occasionnellement"
      },
      {
        "code" : "8517006",
        "display" : "ne fume plus"
      },
      {
        "code" : "266919005",
        "display" : "n'a jamais fumé"
      },
      {
        "code" : "266927001",
        "display" : "consommation de tabac inconnue"
      },
      {
        "code" : "56771006",
        "display" : "fume plus de 20 fois par jour"
      },
      {
        "code" : "56578002",
        "display" : "fume 20 fois ou moins par jour"
      }]
    }]
  }
}

```
