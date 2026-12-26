This markdown file is for AI - see llms.txt

# JDV Type Pelevement Origine CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Type Pelevement Origine CISIS 

 
JDV Type Pelevement Origine CISIS 

 **References** 

Ce jeu de valeurs n'est pas utilisé ici ; il peut être utilisé autre part (par exemple dans les spécifications et / ou implémentations qui utilisent ce contenu)

###  Recherche en live sur le SMT 

Indiquer un mot clé puis taper sur "enter" :

```
Requête sur le SMT
```

### Définition logique (CLD)

 

### Expansion

No Expansion for this valueset (Unknown Code System)

-------

 [Description du (des) tableau(x) ci-dessus](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#terminology). 



## Resource Content

```json
{
  "resourceType" : "ValueSet",
  "id" : "jdv-type-pelevement-origine-cisis",
  "meta" : {
    "versionId" : "19",
    "lastUpdated" : "2026-11-23T15:14:38.854+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2010-01-01T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-type-pelevement-origine-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.148"
  }],
  "version" : "20261120114402",
  "name" : "JdvTypePelevementOrigineCisis",
  "title" : "JDV Type Pelevement Origine CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:02+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Type Pelevement Origine CISIS",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "FR",
      "display" : "France (la)"
    }]
  }],
  "compose" : {
    "include" : [{
      "system" : "https://smt.esante.gouv.fr/terminologie-adicap",
      "concept" : [{
        "code" : "A",
        "display" : "Aspiration"
      },
      {
        "code" : "B",
        "display" : "Biopsie chirurgicale"
      },
      {
        "code" : "C",
        "display" : "Cytoponction non guidée par imagerie"
      },
      {
        "code" : "F",
        "display" : "Frottis par raclage, brossage ou écouvillonnage"
      },
      {
        "code" : "L",
        "display" : "Liquide spontanément émis ou de ponction (épanchement, urine, LCR,  kyste, bulle)"
      },
      {
        "code" : "O",
        "display" : "Pièce opératoire avec exérèse complète de l’organe"
      },
      {
        "code" : "P",
        "display" : "Ponction, biopsie et biopsie instrumentale non guidée par imagerie"
      }]
    }]
  }
}

```
