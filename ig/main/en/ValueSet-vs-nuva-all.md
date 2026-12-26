This markdown file is for AI - see llms.txt

# ValueSet_NUVA_All - Terminologies de Santé v1.16.0

## ValueSet: ValueSet_NUVA_All 

 
Ce jeu de valeurs inclut tous les codes concepts de la terminologie NUVA 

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
  "id" : "vs-nuva-all",
  "meta" : {
    "versionId" : "2",
    "lastUpdated" : "2025-02-27T13:42:15.419+00:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "url" : "https://smt.esante.gouv.fr/terminologie-nuva?vs",
  "version" : "20241106120000",
  "name" : "ValueSet_NUVA_All",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-12-26T10:48:33+00:00",
  "publisher" : "Agence du Numérique en Santé (ANS) - 2-10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "Ce jeu de valeurs inclut tous les codes concepts de la terminologie NUVA",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "FR",
      "display" : "France (la)"
    }]
  }],
  "compose" : {
    "include" : [{
      "system" : "https://smt.esante.gouv.fr/terminologie-nuva"
    }]
  }
}

```
