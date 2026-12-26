This markdown file is for AI - see llms.txt

# ActPriority - Terminologies de Santé v1.16.0

## ValueSet: ActPriority 

 
ActPriority 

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
  "id" : "jdv-hl7-v3-ActPriority-cisis",
  "meta" : {
    "versionId" : "15",
    "lastUpdated" : "2026-11-23T15:12:16.781+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2010-01-01T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-hl7-v3-ActPriority-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:2.16.840.1.113883.1.11.16866"
  }],
  "version" : "20261120114401",
  "name" : "ActPriority",
  "title" : "ActPriority",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:01+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "ActPriority",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "FR",
      "display" : "France (la)"
    }]
  }],
  "compose" : {
    "include" : [{
      "system" : "http://terminology.hl7.org/CodeSystem/v3-ActPriority",
      "concept" : [{
        "code" : "A",
        "display" : "Aussi vite que possible"
      },
      {
        "code" : "CR",
        "display" : "A contacter dès que les résultats sont disponibles"
      },
      {
        "code" : "EL",
        "display" : "Bénéfique pour le patient mais pas essentiel pour sa survie"
      },
      {
        "code" : "EM",
        "display" : "Très urgent"
      },
      {
        "code" : "P",
        "display" : "A réaliser avant l'intervention"
      },
      {
        "code" : "PRN",
        "display" : "Si nécessaire"
      },
      {
        "code" : "R",
        "display" : "A réaliser aux heures ouvrées"
      },
      {
        "code" : "RR",
        "display" : "Compte-rendu urgent"
      },
      {
        "code" : "S",
        "display" : "Immédiatement"
      },
      {
        "code" : "T",
        "display" : "Plannification à respecter"
      },
      {
        "code" : "UD",
        "display" : "Médicament à utiliser selon les directives du prescripteur"
      },
      {
        "code" : "UR",
        "display" : "Urgent"
      }]
    }]
  }
}

```
