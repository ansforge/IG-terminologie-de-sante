This markdown file is for AI - see llms.txt

# JDV Evolution CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Evolution CISIS 

 
JDV Evolution CISIS 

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
  "id" : "jdv-evolution-cisis",
  "meta" : {
    "versionId" : "16",
    "lastUpdated" : "2026-11-23T15:13:00.007+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2024-05-22T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-evolution-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.788"
  }],
  "version" : "20261120114401",
  "name" : "JdvEvolutionCisis",
  "title" : "JDV Evolution CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:01+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Evolution CISIS",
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
        "code" : "MED-1282",
        "display" : "décès sans rapport avec l’effet"
      }]
    },
    {
      "system" : "http://snomed.info/sct",
      "concept" : [{
        "code" : "1336140009",
        "display" : "en cours de guérison de l'évènement indésirable"
      },
      {
        "code" : "1339036001",
        "display" : "évènement indésirable persistant sans guérison"
      },
      {
        "code" : "1352007006",
        "display" : "guérison sans séquelle"
      },
      {
        "code" : "1335890004",
        "display" : "guéri(e) de l'évènement indésirable avec séquelle"
      },
      {
        "code" : "405535005",
        "display" : "évènement indésirable causant la mort"
      },
      {
        "code" : "261665006",
        "display" : "inconnu(e)"
      }]
    }]
  }
}

```
