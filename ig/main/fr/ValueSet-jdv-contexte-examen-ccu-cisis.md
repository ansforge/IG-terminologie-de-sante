This markdown file is for AI - see llms.txt

# JDV Contexte Examen Ccu CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Contexte Examen Ccu CISIS 

 
JDV Contexte Examen Ccu CISIS 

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
  "id" : "jdv-contexte-examen-ccu-cisis",
  "meta" : {
    "versionId" : "19",
    "lastUpdated" : "2026-11-23T15:12:48.548+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2023-10-17T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-contexte-examen-ccu-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.722"
  }],
  "version" : "20261120114401",
  "name" : "JdvContexteExamenCcuCisis",
  "title" : "JDV Contexte Examen Ccu CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:01+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Contexte Examen Ccu CISIS",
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
        "code" : "MED-1210",
        "display" : "Test HPV-HR de dépistage primaire réalisé sur prélèvement cervico-utérin"
      },
      {
        "code" : "MED-1211",
        "display" : "Test HPV-HR de dépistage primaire réalisé sur un auto-prélèvement"
      },
      {
        "code" : "MED-1212",
        "display" : "Test HPV-HR réalisé en réflexe après examen cytologique anormal (ASCUS - AGC) de dépistage primaire"
      },
      {
        "code" : "MED-1213",
        "display" : "Test HPV-HR de contrôle"
      },
      {
        "code" : "MED-1214",
        "display" : "Examen cytologique de dépistage primaire"
      },
      {
        "code" : "MED-1215",
        "display" : "Examen cytologique de contrôle"
      }]
    }]
  }
}

```
