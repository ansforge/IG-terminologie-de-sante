This markdown file is for AI - see llms.txt

# JDV Investigation Realisee Aunv CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Investigation Realisee Aunv CISIS 

 
JDV Investigation Realisee Aunv CISIS 

 **References** 

This value set is not used here; it may be used elsewhere (e.g. specifications and/or implementations that use this content)

###  Recherche en live sur le SMT 

Indiquer un mot clé puis taper sur "enter" :

```
Requête sur le SMT
```

### Logical Definition (CLD)

 

### Expansion

-------

 [Description of the above table(s)](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#terminology). 



## Resource Content

```json
{
  "resourceType" : "ValueSet",
  "id" : "jdv-investigation-realisee-aunv-cisis",
  "meta" : {
    "versionId" : "18",
    "lastUpdated" : "2026-11-23T15:13:14.821+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2010-01-01T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-investigation-realisee-aunv-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.195"
  }],
  "version" : "20261120114402",
  "name" : "JdvInvestigationRealiseeAunvCisis",
  "title" : "JDV Investigation Realisee Aunv CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:02+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Investigation Realisee Aunv CISIS",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "FR",
      "display" : "France (la)"
    }]
  }],
  "compose" : {
    "include" : [{
      "system" : "https://smt.esante.gouv.fr/terminologie-ccam",
      "concept" : [{
        "code" : "DEQP003",
        "display" : "Électrocardiographie sur au moins 12 dérivations"
      },
      {
        "code" : "ACQK001",
        "display" : "Scannographie du crâne et de son contenu"
      },
      {
        "code" : "ACQN001",
        "display" : "Remnographie [IRM] du crâne et de son contenu, sans injection intraveineuse de produit de contraste"
      },
      {
        "code" : "EAQH002",
        "display" : "Scanographie des vaisseaux encéphaliques"
      },
      {
        "code" : "EAQJ001",
        "display" : "Remnographie des vaisseaux encéphaliques"
      }]
    }]
  }
}

```
