This markdown file is for AI - see llms.txt

# JDV Activite CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Activite CISIS 

 
JDV Activite CISIS 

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
  "id" : "jdv-activite-cisis",
  "meta" : {
    "versionId" : "16",
    "lastUpdated" : "2026-11-23T15:12:25.460+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2010-01-01T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-activite-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.110"
  }],
  "version" : "20261120114402",
  "name" : "JdvActiviteCisis",
  "title" : "JDV Activite CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:02+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Activite CISIS",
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
        "code" : "PAT-043",
        "display" : "Au foyer"
      },
      {
        "code" : "GEN-092.05.06",
        "display" : "Autre inactif"
      },
      {
        "code" : "GEN-092.05.05",
        "display" : "Autre activité"
      }]
    },
    {
      "system" : "http://snomed.info/sct",
      "concept" : [{
        "code" : "224363007",
        "display" : "employé(e)"
      },
      {
        "code" : "105493001",
        "display" : "retraité(e)"
      },
      {
        "code" : "700149001",
        "display" : "en congé parental"
      },
      {
        "code" : "73438004",
        "display" : "sans emploi"
      },
      {
        "code" : "65853000",
        "display" : "étudiant(e)"
      }]
    }]
  }
}

```
