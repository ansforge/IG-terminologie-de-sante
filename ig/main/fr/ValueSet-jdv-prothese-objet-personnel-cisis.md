This markdown file is for AI - see llms.txt

# JDV Prothese Objet Personnel CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Prothese Objet Personnel CISIS 

 
JDV Prothese Objet Personnel CISIS 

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
  "id" : "jdv-prothese-objet-personnel-cisis",
  "meta" : {
    "versionId" : "19",
    "lastUpdated" : "2026-11-23T15:13:54.787+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2021-01-06T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-prothese-objet-personnel-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.515"
  }],
  "version" : "20261120114400",
  "name" : "JdvProtheseObjetPersonnelCisis",
  "title" : "JDV Prothese Objet Personnel CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:00+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Prothese Objet Personnel CISIS",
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
        "code" : "GEN-092.02.01",
        "display" : "Autre dispositif ou objet personnel"
      },
      {
        "code" : "GEN-413",
        "display" : "Aucun objet"
      }]
    },
    {
      "system" : "https://smt.esante.gouv.fr/terminologie-emdn",
      "concept" : [{
        "code" : "Q021003",
        "display" : "LUNETTES PRÊTES À PORTER (OU LUNETTES MONTÉES)"
      },
      {
        "code" : "P0102",
        "display" : "PROTHÈSES DENTAIRES"
      },
      {
        "code" : "Y2145",
        "display" : "DISPOSITIFS ACCOUSTIQUES D'AIDE À L'AUDITION"
      }]
    }]
  }
}

```
