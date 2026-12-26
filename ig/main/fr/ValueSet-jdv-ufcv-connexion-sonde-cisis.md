This markdown file is for AI - see llms.txt

# JDV UFCV Connexion Sonde CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV UFCV Connexion Sonde CISIS 

 
JDV UFCV Connexion Sonde CISIS 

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
  "id" : "jdv-ufcv-connexion-sonde-cisis",
  "meta" : {
    "versionId" : "19",
    "lastUpdated" : "2026-11-23T15:14:42.559+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2010-01-01T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-ufcv-connexion-sonde-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.4.2.17"
  }],
  "version" : "20261120114402",
  "name" : "JdvUfcvConnexionSondeCisis",
  "title" : "JDV UFCV Connexion Sonde CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:02+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV UFCV Connexion Sonde CISIS",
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
        "code" : "GEN-374",
        "display" : "3.2mm"
      },
      {
        "code" : "GEN-375",
        "display" : "IS-1"
      },
      {
        "code" : "GEN-376",
        "display" : "5 mm"
      },
      {
        "code" : "GEN-377",
        "display" : "6 mm"
      },
      {
        "code" : "GEN-378",
        "display" : "IS-4"
      },
      {
        "code" : "GEN-379",
        "display" : "LV-1"
      },
      {
        "code" : "GEN-380",
        "display" : "DF-1"
      },
      {
        "code" : "GEN-381",
        "display" : "DF-4"
      }]
    }]
  }
}

```
