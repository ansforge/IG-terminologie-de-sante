This markdown file is for AI - see llms.txt

# jdv Destination Transfert 2 CISIS - Terminologies de Santé v1.16.0

## ValueSet: jdv Destination Transfert 2 CISIS 

 
jdv Destination Transfert 2 CISIS 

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
  "id" : "jdv-destination-transfert-2-cisis",
  "meta" : {
    "versionId" : "11",
    "lastUpdated" : "2026-11-23T15:12:52.488+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2025-05-07T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-destination-transfert-2-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.826"
  }],
  "version" : "20261120114401",
  "name" : "JdvDestinationTransfert2Cisis",
  "title" : "jdv Destination Transfert 2 CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:01+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "jdv Destination Transfert 2 CISIS",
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
        "code" : "57976004",
        "display" : "transfert du patient dans un autre service de l'Hôpital"
      },
      {
        "code" : "19712007",
        "display" : "transfert du patient dans une autre institution de soins"
      }]
    }]
  }
}

```
