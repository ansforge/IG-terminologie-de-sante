This markdown file is for AI - see llms.txt

# JDV Completude Dispensation CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Completude Dispensation CISIS 

 
JDV Completude Dispensation CISIS 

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
  "id" : "jdv-completude-dispensation-cisis",
  "meta" : {
    "versionId" : "15",
    "lastUpdated" : "2026-11-23T15:12:43.668+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2023-12-21T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-completude-dispensation-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.765"
  }],
  "version" : "20261120114400",
  "name" : "JdvCompletudeDispensationCisis",
  "title" : "JDV Completude Dispensation CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:00+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Completude Dispensation CISIS",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "FR",
      "display" : "France (la)"
    }]
  }],
  "compose" : {
    "include" : [{
      "system" : "http://terminology.hl7.org/CodeSystem/v3-ActCode",
      "concept" : [{
        "code" : "FFC",
        "display" : "Première dispensation - complète"
      },
      {
        "code" : "FFP",
        "display" : "Première dispensation - partielle"
      },
      {
        "code" : "RFP",
        "display" : "Dispensation suivante - partielle"
      },
      {
        "code" : "RFC",
        "display" : "Dispensation suivante - complète"
      }]
    }]
  }
}

```
