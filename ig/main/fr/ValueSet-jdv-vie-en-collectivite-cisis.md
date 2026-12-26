This markdown file is for AI - see llms.txt

# JDV Vie En Collectivite CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Vie En Collectivite CISIS 

 
JDV Vie En Collectivite CISIS 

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
  "id" : "jdv-vie-en-collectivite-cisis",
  "meta" : {
    "versionId" : "19",
    "lastUpdated" : "2026-11-23T15:14:47.721+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2010-01-01T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-vie-en-collectivite-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.133"
  }],
  "version" : "20261120114402",
  "name" : "JdvVieEnCollectiviteCisis",
  "title" : "JDV Vie En Collectivite CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:02+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Vie En Collectivite CISIS",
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
        "code" : "ORG-147",
        "display" : "Établissement de santé de moyen ou long séjour"
      },
      {
        "code" : "ORG-148",
        "display" : "Établissement ou service de soins de suite"
      },
      {
        "code" : "ORG-149",
        "display" : "Établissement d’hébergement de personnes handicapées"
      },
      {
        "code" : "ORG-150",
        "display" : "Institution psychiatrique"
      },
      {
        "code" : "ORG-151",
        "display" : "Prison"
      }]
    }]
  }
}

```
