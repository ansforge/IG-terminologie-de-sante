This markdown file is for AI - see llms.txt

# Jdv MSO Observation Interpretation 4 CISIS - Terminologies de Santé v1.16.0

## ValueSet: Jdv MSO Observation Interpretation 4 CISIS 

 
Jdv MSO Observation Interpretation 4 CISIS 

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
  "id" : "jdv-mso-ObservationInterpretation-4-cisis",
  "meta" : {
    "versionId" : "1",
    "lastUpdated" : "2026-11-23T15:13:43.439+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2026-11-10T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-mso-ObservationInterpretation-4-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.863"
  }],
  "version" : "20261120114400",
  "name" : "JdvMsoObservationInterpretation4Cisis",
  "title" : "Jdv MSO Observation Interpretation 4 CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:00+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "Jdv MSO Observation Interpretation 4 CISIS",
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
        "code" : "1290194006",
        "display" : "séroconversion"
      },
      {
        "code" : "1396170002",
        "display" : "multiplication par 4 des IgG"
      }]
    },
    {
      "system" : "http://terminology.hl7.org/CodeSystem/v3-ObservationInterpretation",
      "concept" : [{
        "code" : "POS",
        "display" : "Positif"
      },
      {
        "code" : "NEG",
        "display" : "Négatif"
      }]
    }]
  }
}

```
