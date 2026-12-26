This markdown file is for AI - see llms.txt

# RoleClassIngredientEntity - Terminologies de Santé v1.16.0

## ValueSet: RoleClassIngredientEntity 

 
RoleClassIngredientEntity 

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
  "id" : "jdv-hl7-v3-RoleClassIngredientEntity-cisis",
  "meta" : {
    "versionId" : "19",
    "lastUpdated" : "2026-11-23T15:14:50.125+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2021-10-29T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-hl7-v3-RoleClassIngredientEntity-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:2.16.840.1.113883.1.11.10430"
  }],
  "version" : "20261120114401",
  "name" : "RoleClassIngredientEntity",
  "title" : "RoleClassIngredientEntity",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:01+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "RoleClassIngredientEntity",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "FR",
      "display" : "France (la)"
    }]
  }],
  "compose" : {
    "include" : [{
      "system" : "http://terminology.hl7.org/CodeSystem/v3-RoleClass",
      "concept" : [{
        "code" : "INGR",
        "display" : "Ingrédient"
      },
      {
        "code" : "ACTI",
        "display" : "Ingredient actif"
      },
      {
        "code" : "ADJV",
        "display" : "Adjuvant"
      },
      {
        "code" : "ADTV",
        "display" : "Additif"
      },
      {
        "code" : "BASE",
        "display" : "Base"
      },
      {
        "code" : "CNTM",
        "display" : "Ingredient contaminant"
      },
      {
        "code" : "IACT",
        "display" : "Ingredient inactif"
      },
      {
        "code" : "MECH",
        "display" : "Ingrédient mécanique"
      }]
    }]
  }
}

```
