This markdown file is for AI - see llms.txt

# JDV Mode Administration CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Mode Administration CISIS 

 
JDV Mode Administration CISIS 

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
  "id" : "jdv-mode-administration-cisis",
  "meta" : {
    "versionId" : "20",
    "lastUpdated" : "2026-11-23T15:13:36.037+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2010-01-01T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-mode-administration-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.75"
  }],
  "version" : "20261120114402",
  "name" : "JdvModeAdministrationCisis",
  "title" : "JDV Mode Administration CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:02+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Mode Administration CISIS",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "FR",
      "display" : "France (la)"
    }]
  }],
  "compose" : {
    "include" : [{
      "system" : "https://smt.esante.gouv.fr/terminologie-standardterms",
      "concept" : [{
        "code" : "20035000",
        "display" : "Voie intramusculaire"
      },
      {
        "code" : "20030000",
        "display" : "Voie intradermique"
      },
      {
        "code" : "20045000",
        "display" : "Voie intraveineuse"
      },
      {
        "code" : "20066000",
        "display" : "Voie sous-cutanée"
      },
      {
        "code" : "20053000",
        "display" : "Voie orale"
      },
      {
        "code" : "20062000",
        "display" : "Autre(s)"
      }]
    }]
  }
}

```
