This markdown file is for AI - see llms.txt

# JDV Resultat Depistage Acide Ascorbique CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Resultat Depistage Acide Ascorbique CISIS 

 
JDV Resultat Depistage Acide Ascorbique CISIS 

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
  "id" : "jdv-resultat-depistage-acide-ascorbique-cisis",
  "meta" : {
    "versionId" : "18",
    "lastUpdated" : "2026-11-23T15:14:01.755+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2024-03-07T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-resultat-depistage-acide-ascorbique-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.783"
  }],
  "version" : "20261120114401",
  "name" : "JdvResultatDepistageAcideAscorbiqueCisis",
  "title" : "JDV Resultat Depistage Acide Ascorbique CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:01+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Resultat Depistage Acide Ascorbique CISIS",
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
        "code" : "1345200000",
        "display" : "présence + sur ++"
      },
      {
        "code" : "1345201001",
        "display" : "présence ++ sur ++"
      }]
    }]
  }
}

```
