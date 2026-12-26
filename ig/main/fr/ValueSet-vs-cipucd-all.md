This markdown file is for AI - see llms.txt

# ValueSet_CIPUCD_All - Terminologies de Santé v1.16.0

## ValueSet: ValueSet_CIPUCD_All 

 
Ce jeu de valeurs inclut tous les codes concepts de la terminologie CIP-UCD 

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
  "id" : "vs-cipucd-all",
  "meta" : {
    "versionId" : "1",
    "lastUpdated" : "2024-11-14T08:49:54.257+00:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "url" : "https://smt.esante.gouv.fr/terminologie-cip_ucd?vs",
  "version" : "20241114120000",
  "name" : "ValueSet_CIPUCD_All",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-12-26T10:48:33+00:00",
  "publisher" : "Agence du Numérique en Santé (ANS) - 2-10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "Ce jeu de valeurs inclut tous les codes concepts de la terminologie CIP-UCD",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "FR",
      "display" : "France (la)"
    }]
  }],
  "compose" : {
    "include" : [{
      "system" : "https://smt.esante.gouv.fr/terminologie-cip_ucd"
    }]
  }
}

```
