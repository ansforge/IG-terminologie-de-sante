This markdown file is for AI - see llms.txt

# JDV Type Anesthesie Avant Naissance CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Type Anesthesie Avant Naissance CISIS 

 
JDV Type Anesthesie Avant Naissance CISIS 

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
  "id" : "jdv-type-anesthesie-avant-naissance-cisis",
  "meta" : {
    "versionId" : "19",
    "lastUpdated" : "2026-11-23T15:14:31.501+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2010-01-01T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-type-anesthesie-avant-naissance-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.748"
  }],
  "version" : "20261120114400",
  "name" : "JdvTypeAnesthesieAvantNaissanceCisis",
  "title" : "JDV Type Anesthesie Avant Naissance CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:00+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Type Anesthesie Avant Naissance CISIS",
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
        "code" : "MED-220",
        "display" : "Analgésie morphinique"
      },
      {
        "code" : "GEN-092.03.03",
        "display" : "Autre analgésie"
      }]
    },
    {
      "system" : "http://snomed.info/sct",
      "concept" : [{
        "code" : "241717009",
        "display" : "analgésie inhalatoire"
      },
      {
        "code" : "50697003",
        "display" : "administration d'un anesthésique général"
      },
      {
        "code" : "27372005",
        "display" : "anesthésie locorégionale"
      },
      {
        "code" : "386761002",
        "display" : "anesthésie locale"
      }]
    }]
  }
}

```
