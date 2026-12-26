This markdown file is for AI - see llms.txt

# JDV Motif Mise A Jour CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Motif Mise A Jour CISIS 

 
JDV Motif Mise A Jour CISIS 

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
  "id" : "jdv-motif-mise-a-jour-cisis",
  "meta" : {
    "versionId" : "19",
    "lastUpdated" : "2026-11-23T15:13:42.714+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2010-01-01T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-motif-mise-a-jour-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.83"
  }],
  "version" : "20261120114402",
  "name" : "JdvMotifMiseAJourCisis",
  "title" : "JDV Motif Mise A Jour CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:02+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Motif Mise A Jour CISIS",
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
        "code" : "MED-103",
        "display" : "Non réponse ou évolution sous traitement"
      },
      {
        "code" : "MED-104",
        "display" : "Refus de traitement"
      },
      {
        "code" : "MED-105",
        "display" : "Décision de prise en soins palliatifs"
      },
      {
        "code" : "MED-556",
        "display" : "Fenêtre thérapeutique"
      },
      {
        "code" : "MED-560",
        "display" : "Réajustement du programme thérapeutique et de suivi"
      },
      {
        "code" : "MED-561",
        "display" : "Réajustement des soins de support et accompagnements"
      },
      {
        "code" : "GEN-175",
        "display" : "Modification d’informations administratives"
      },
      {
        "code" : "GEN-176",
        "display" : "Modification de calendrier"
      },
      {
        "code" : "GEN-092.08.02",
        "display" : "Autre motif de mise à jour"
      }]
    },
    {
      "system" : "http://snomed.info/sct",
      "concept" : [{
        "code" : "263855007",
        "display" : "phase de rechute"
      }]
    }]
  }
}

```
