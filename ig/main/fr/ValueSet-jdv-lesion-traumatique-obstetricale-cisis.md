This markdown file is for AI - see llms.txt

# JDV Lesion Traumatique Obstetricale CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Lesion Traumatique Obstetricale CISIS 

 
JDV Lesion Traumatique Obstetricale CISIS 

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
  "id" : "jdv-lesion-traumatique-obstetricale-cisis",
  "meta" : {
    "versionId" : "19",
    "lastUpdated" : "2026-11-23T15:13:18.474+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2010-01-01T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-lesion-traumatique-obstetricale-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.751"
  }],
  "version" : "20261120114400",
  "name" : "JdvLesionTraumatiqueObstetricaleCisis",
  "title" : "JDV Lesion Traumatique Obstetricale CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:00+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Lesion Traumatique Obstetricale CISIS",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "FR",
      "display" : "France (la)"
    }]
  }],
  "compose" : {
    "include" : [{
      "system" : "http://hl7.org/fhir/sid/icd-10",
      "concept" : [{
        "code" : "P11.3",
        "display" : "Paralysie faciale due à un traumatisme obstétrical"
      },
      {
        "code" : "P13.4",
        "display" : "Fracture de la clavicule due à un traumatisme obstétrical"
      },
      {
        "code" : "P14.3",
        "display" : "Autres lésions du plexus brachial dues à un traumatisme obstétrical"
      },
      {
        "code" : "P15.4",
        "display" : "Lésion faciale due à un traumatisme obstétrical"
      },
      {
        "code" : "P15.8",
        "display" : "Autres traumatismes obstétricaux précisés"
      }]
    }]
  }
}

```
