This markdown file is for AI - see llms.txt

# JDV Resultat Depistage Corps Cetoniques CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Resultat Depistage Corps Cetoniques CISIS 

 
JDV Resultat Depistage Corps Cetoniques CISIS 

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
  "id" : "jdv-resultat-depistage-corps-cetoniques-cisis",
  "meta" : {
    "versionId" : "18",
    "lastUpdated" : "2026-11-23T15:14:03.072+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2024-03-07T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-resultat-depistage-corps-cetoniques-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.776"
  }],
  "version" : "20261120114400",
  "name" : "JdvResultatDepistageCorpsCetoniquesCisis",
  "title" : "JDV Resultat Depistage Corps Cetoniques CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:00+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Resultat Depistage Corps Cetoniques CISIS",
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
        "code" : "260385009",
        "display" : "négatif(-ive)"
      },
      {
        "code" : "441614007",
        "display" : "présence + sur +++"
      },
      {
        "code" : "441517005",
        "display" : "présence ++ sur +++"
      },
      {
        "code" : "441521003",
        "display" : "présence +++ sur +++"
      }]
    }]
  }
}

```
