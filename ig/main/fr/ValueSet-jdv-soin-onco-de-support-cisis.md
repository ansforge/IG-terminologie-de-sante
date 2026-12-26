This markdown file is for AI - see llms.txt

# JDV Soin Onco De Support CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Soin Onco De Support CISIS 

 
JDV Soin Onco De Support CISIS 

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
  "id" : "jdv-soin-onco-de-support-cisis",
  "meta" : {
    "versionId" : "19",
    "lastUpdated" : "2026-11-23T15:14:15.100+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2010-01-01T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-soin-onco-de-support-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.79"
  }],
  "version" : "20261120114402",
  "name" : "JdvSoinOncoDeSupportCisis",
  "title" : "JDV Soin Onco De Support CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:02+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Soin Onco De Support CISIS",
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
        "code" : "ORG-035",
        "display" : "Traitement de la douleur"
      },
      {
        "code" : "ORG-036",
        "display" : "Prise en charge diététique et nutritionnelle"
      },
      {
        "code" : "ORG-174",
        "display" : "Continuité de la scolarité"
      },
      {
        "code" : "ORG-175",
        "display" : "Activité physique adaptée"
      },
      {
        "code" : "ORG-176",
        "display" : "Conseil d’hygiène de vie"
      },
      {
        "code" : "ORG-037",
        "display" : "Soutien psychologique des proches et des aidants des personnes atteintes de cancer"
      },
      {
        "code" : "MED-051",
        "display" : "Soutien à la mise en oeuvre de la préservation de la fertilité"
      },
      {
        "code" : "MED-562",
        "display" : "Soutien au sevrage tabagique"
      },
      {
        "code" : "MED-563",
        "display" : "Soutien au sevrage alcoolique"
      },
      {
        "code" : "MED-564",
        "display" : "Soutien au sevrage (autre addiction)"
      },
      {
        "code" : "GEN-092.04.07",
        "display" : "Autre soins de support"
      }]
    }]
  }
}

```
