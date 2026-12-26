This markdown file is for AI - see llms.txt

# JDV Evaluation Ssiad CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Evaluation Ssiad CISIS 

 
JDV Evaluation Ssiad CISIS 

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
  "id" : "jdv-evaluation-ssiad-cisis",
  "meta" : {
    "versionId" : "18",
    "lastUpdated" : "2026-11-23T15:12:59.386+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2024-09-06T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-evaluation-ssiad-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.804"
  }],
  "version" : "20261120114401",
  "name" : "JdvEvaluationSsiadCisis",
  "title" : "JDV Evaluation Ssiad CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:01+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Evaluation Ssiad CISIS",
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
        "code" : "R32",
        "display" : "Incontinence urinaire, sans précision"
      },
      {
        "code" : "R15",
        "display" : "Incontinence des matières fécales"
      },
      {
        "code" : "E66.9",
        "display" : "Obésité, sans précision"
      },
      {
        "code" : "F06.7",
        "display" : "Trouble cognitif léger"
      },
      {
        "code" : "F69",
        "display" : "Trouble de la personnalité et du comportement chez l'adulte, sans précision"
      }]
    },
    {
      "system" : "https://smt.esante.gouv.fr/fhir/CodeSystem/terminologie-cisis",
      "concept" : [{
        "code" : "MED-1294",
        "display" : "Soins IDE pour escarres et autres plaies chroniques"
      },
      {
        "code" : "MED-1295",
        "display" : "Prise en charge IDE du diabète insulinotraité"
      },
      {
        "code" : "GEN-365",
        "display" : "Aucun de ces motifs"
      }]
    }]
  }
}

```
