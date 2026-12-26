This markdown file is for AI - see llms.txt

# JDV Traitement Soins Frcp CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Traitement Soins Frcp CISIS 

 
JDV Traitement Soins Frcp CISIS 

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
  "id" : "jdv-traitement-soins-frcp-cisis",
  "meta" : {
    "versionId" : "18",
    "lastUpdated" : "2026-11-23T15:14:26.317+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2021-04-14T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-traitement-soins-frcp-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.596"
  }],
  "version" : "20261120114402",
  "name" : "JdvTraitementSoinsFrcpCisis",
  "title" : "JDV Traitement Soins Frcp CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:02+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Traitement Soins Frcp CISIS",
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
        "code" : "ORG-225",
        "display" : "RCP Métastase osseuse"
      },
      {
        "code" : "ORG-129",
        "display" : "Oncogénétique"
      },
      {
        "code" : "ORG-130",
        "display" : "Oncogériatrie"
      },
      {
        "code" : "ORG-226",
        "display" : "RCP Cancers rares"
      }]
    },
    {
      "system" : "http://snomed.info/sct",
      "concept" : [{
        "code" : "410240006",
        "display" : "prise en charge du traitement de la douleur"
      },
      {
        "code" : "103735009",
        "display" : "soin palliatif"
      },
      {
        "code" : "258174001",
        "display" : "imagerie interventionnelle"
      },
      {
        "code" : "243114000",
        "display" : "soin de support"
      },
      {
        "code" : "394593009",
        "display" : "oncologie médicale"
      },
      {
        "code" : "702596005",
        "display" : "procédure de préservation de la fertilité"
      }]
    }]
  }
}

```
