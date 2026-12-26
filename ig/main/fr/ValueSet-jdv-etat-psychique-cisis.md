This markdown file is for AI - see llms.txt

# JDV Etat Psychique CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Etat Psychique CISIS 

 
JDV Etat Psychique CISIS 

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
  "id" : "jdv-etat-psychique-cisis",
  "meta" : {
    "versionId" : "17",
    "lastUpdated" : "2026-11-23T15:12:56.642+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2023-11-14T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-etat-psychique-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.790"
  }],
  "version" : "20261120114401",
  "name" : "JdvEtatPsychiqueCisis",
  "title" : "JDV Etat Psychique CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:01+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Etat Psychique CISIS",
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
        "code" : "288575003",
        "display" : "capable de communiquer"
      },
      {
        "code" : "247663003",
        "display" : "bien orienté"
      },
      {
        "code" : "62476001",
        "display" : "désorientation"
      },
      {
        "code" : "24199005",
        "display" : "sensation d'agitation"
      },
      {
        "code" : "248043008",
        "display" : "comportement non-conciliant"
      },
      {
        "code" : "425104003",
        "display" : "comportement suicidaire"
      }]
    }]
  }
}

```
