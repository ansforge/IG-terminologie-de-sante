This markdown file is for AI - see llms.txt

# Jdv Resultat Qualitatif CISIS - Terminologies de Santé v1.16.0

## ValueSet: Jdv Resultat Qualitatif CISIS 

 
Jdv Resultat Qualitatif CISIS 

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
  "id" : "jdv-resultat-qualitatif-cisis",
  "meta" : {
    "versionId" : "12",
    "lastUpdated" : "2026-11-23T15:14:06.052+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2026-03-01T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-resultat-qualitatif-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.832"
  }],
  "version" : "20261120114401",
  "name" : "JdvResultatQualitatifCisis",
  "title" : "Jdv Resultat Qualitatif CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:01+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "Jdv Resultat Qualitatif CISIS",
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
        "code" : "10828004",
        "display" : "positif(-ive)"
      },
      {
        "code" : "1290194006",
        "display" : "séroconversion"
      },
      {
        "code" : "1396170002",
        "display" : "multiplication par 4 des IgG"
      },
      {
        "code" : "260385009",
        "display" : "négatif(-ive)"
      },
      {
        "code" : "373068000",
        "display" : "indéterminé(e)"
      },
      {
        "code" : "125154007",
        "display" : "échantillon insatisfaisant pour l'évaluation"
      },
      {
        "code" : "17621005",
        "display" : "normal"
      },
      {
        "code" : "260405006",
        "display" : "trace"
      },
      {
        "code" : "371879000",
        "display" : "anormalement haut(e)"
      },
      {
        "code" : "1345200000",
        "display" : "présence + sur ++"
      },
      {
        "code" : "1345201001",
        "display" : "présence ++ sur ++"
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
