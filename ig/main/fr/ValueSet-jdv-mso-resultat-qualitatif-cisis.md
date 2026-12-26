This markdown file is for AI - see llms.txt

# Jdv MSO Resultat Qualitatif CISIS - Terminologies de Santé v1.16.0

## ValueSet: Jdv MSO Resultat Qualitatif CISIS 

 
Jdv MSO Resultat Qualitatif CISIS 

 **References** 

Ce jeu de valeurs n'est pas utilisé ici ; il peut être utilisé autre part (par exemple dans les spécifications et / ou implémentations qui utilisent ce contenu)

###  Recherche en live sur le SMT 

Indiquer un mot clé puis taper sur "enter" :

```
Requête sur le SMT
```

### Définition logique (CLD)

 

### Expansion

Expansions are not generated for retired value sets

-------

 [Description du (des) tableau(x) ci-dessus](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#terminology). 



## Resource Content

```json
{
  "resourceType" : "ValueSet",
  "id" : "jdv-mso-resultat-qualitatif-cisis",
  "meta" : {
    "versionId" : "2",
    "lastUpdated" : "2026-06-17T11:43:00.919+02:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2026-03-01T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-mso-resultat-qualitatif-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.833"
  }],
  "version" : "20260311144903",
  "name" : "JdvMsoResultatQualitatifCisis",
  "title" : "Jdv MSO Resultat Qualitatif CISIS",
  "status" : "retired",
  "experimental" : false,
  "date" : "2026-03-11T14:49:03+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "Jdv MSO Resultat Qualitatif CISIS",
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
        "code" : "en attente",
        "display" : "positif – séroconversion"
      },
      {
        "code" : "en attente",
        "display" : "positif - multiplication par 4"
      },
      {
        "code" : "260385009",
        "display" : "négatif(-ive)"
      },
      {
        "code" : "en attente",
        "display" : "douteux"
      },
      {
        "code" : "373121007",
        "display" : "test non effectué"
      }]
    }]
  }
}

```
