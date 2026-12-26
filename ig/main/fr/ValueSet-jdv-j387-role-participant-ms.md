This markdown file is for AI - see llms.txt

# Jdv J387 Role Participant Ms - Terminologies de Santé v1.16.0

## ValueSet: Jdv J387 Role Participant Ms 

 
Rôle du participant vis à vis de l'événement (mandataire judiciaire, structure en charge de l'événement). 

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
  "id" : "jdv-j387-role-participant-ms",
  "meta" : {
    "versionId" : "1",
    "lastUpdated" : "2026-02-03T10:17:55.154+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2026-02-02T12:00:00.000+00:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-j387-role-participant-ms",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.3.4.230"
  }],
  "version" : "20260202120000",
  "name" : "JdvJ387RoleParticipantMs",
  "title" : "Jdv J387 Role Participant Ms",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-02-02T12:00:00.000+00:00",
  "publisher" : "Agence du Numérique en Santé (ANS) - 2-10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "Rôle du participant vis à vis de l'événement (mandataire judiciaire, structure en charge de l'événement).",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "FR",
      "display" : "France (la)"
    }]
  }],
  "compose" : {
    "include" : [{
      "system" : "https://mos.esante.gouv.fr/NOS/TRE_R85-RolePriseCharge/FHIR/TRE-R85-RolePriseCharge",
      "concept" : [{
        "code" : "307"
      }]
    },
    {
      "system" : "https://mos.esante.gouv.fr/NOS/TRE_A01-CadreExercice/FHIR/TRE-A01-CadreExercice",
      "concept" : [{
        "code" : "ESSMS"
      }]
    }]
  }
}

```
