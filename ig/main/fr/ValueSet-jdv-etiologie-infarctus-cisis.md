This markdown file is for AI - see llms.txt

# JDV Etiologie Infarctus CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Etiologie Infarctus CISIS 

 
JDV Etiologie Infarctus CISIS 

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
  "id" : "jdv-etiologie-infarctus-cisis",
  "meta" : {
    "versionId" : "19",
    "lastUpdated" : "2026-11-23T15:12:57.549+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2010-01-01T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-etiologie-infarctus-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.200"
  }],
  "version" : "20261120114401",
  "name" : "JdvEtiologieInfarctusCisis",
  "title" : "JDV Etiologie Infarctus CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:01+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Etiologie Infarctus CISIS",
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
        "code" : "MED-479",
        "display" : "Athérome extracrânien"
      },
      {
        "code" : "MED-480",
        "display" : "Athérome intracrânien"
      },
      {
        "code" : "MED-481",
        "display" : "Embolie cardiaque"
      },
      {
        "code" : "MED-473",
        "display" : "Maladie petites artères"
      },
      {
        "code" : "MED-482",
        "display" : "Dissection des TSA"
      },
      {
        "code" : "MED-476",
        "display" : "Etiologie multiple"
      },
      {
        "code" : "GEN-092.01.09",
        "display" : "Autre étiologie de l'infarctus"
      }]
    }]
  }
}

```
