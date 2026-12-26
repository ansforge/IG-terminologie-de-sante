This markdown file is for AI - see llms.txt

# JDV Technique Diagnostic CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Technique Diagnostic CISIS 

 
JDV Technique Diagnostic CISIS 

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
  "id" : "jdv-technique-diagnostic-cisis",
  "meta" : {
    "versionId" : "17",
    "lastUpdated" : "2026-11-23T15:14:22.582+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2010-01-01T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-technique-diagnostic-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.48"
  }],
  "version" : "20261120114402",
  "name" : "JdvTechniqueDiagnosticCisis",
  "title" : "JDV Technique Diagnostic CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:02+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Technique Diagnostic CISIS",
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
        "code" : "MED-082",
        "display" : "Analyse chromosomique sur puce à ADN"
      },
      {
        "code" : "MED-083",
        "display" : "Analyse moléculaire ciblée (1 ou plusieurs gènes)"
      },
      {
        "code" : "MED-084",
        "display" : "Analyse pangénomique"
      },
      {
        "code" : "GEN-092.04.17",
        "display" : "Autre technique"
      }]
    },
    {
      "system" : "http://snomed.info/sct",
      "concept" : [{
        "code" : "73735000",
        "display" : "procédure cytogénétique"
      }]
    }]
  }
}

```
