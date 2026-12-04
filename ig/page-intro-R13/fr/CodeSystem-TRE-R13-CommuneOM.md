# TRE_R13_CommuneOM - Terminologies de Santé v1.15.0

## CodeSystem: TRE_R13_CommuneOM 

### Consultation de la terminologie

La terminologie **TRE-R13-CommuneOM** contient un volume important de concepts. Compte tenu de sa taille, son contenu n'est pas affiché dans l'IG.

La terminologie reste néanmoins accessible et consultable depuis le **Serveur Multi-Terminologique (SMT)** : [TRE-R13-CommuneOM](https://smt.esante.gouv.fr/fhir/CodeSystem/TRE-R13-CommuneOM).

### Récupération de l'ensemble des communes et de leurs propriétés

La requête suivante permet de récupérer la ressource complète :

```
GET https://smt.esante.gouv.fr/fhir/CodeSystem/TRE-R13-CommuneOM

```

La réponse contient l'ensemble des concepts de la terminologie ainsi que leurs propriétés.

### Récupération des propriétés pour une commune

Pour récupérer les informations associées à une commune précise, vous pouvez utiliser une requête de type **`$lookup`**.

Il faut passer en paramètres :

* **system** (URI canonique de la terminologie) : `https://mos.esante.gouv.fr/NOS/TRE_R13-CommuneOM/FHIR/TRE-R13-CommuneOM`
* **code** : Code de la commune dans la terminologie.
* **property** (optionnel) : Liste des propriétés souhaitées.

Vous trouverez ci-dessous un exemple qui retourne les informations associées au code `75056` (Paris) :

```
GET https://smt.esante.gouv.fr/fhir/CodeSystem/$lookup?system=https://mos.esante.gouv.fr/NOS/TRE_R13-CommuneOM/FHIR/TRE-R13-CommuneOM&code=75056

```

```
{
    "resourceType": "Parameters",
    "parameter": [
        {
            "name": "code",
            "valueCode": "75056"
        },
        {
            "name": "display",
            "valueString": "Paris"
        },
        {
            "name": "name",
            "valueString": "TRE_R13_CommuneOM"
        },
        {
            "name": "system",
            "valueUri": "https://mos.esante.gouv.fr/NOS/TRE_R13-CommuneOM/FHIR/TRE-R13-CommuneOM"
        },
        {
            "name": "version",
            "valueString": "20260505120000"
        },
        {
            "name": "property",
            "part": [
                {
                    "name": "code",
                    "valueCode": "inactive"
                },
                {
                    "name": "value",
                    "valueBoolean": false
                }
            ]
        },
        {
            "name": "designation",
            "part": [
                {
                    "name": "language",
                    "valueCode": "fr-FR"
                },
                {
                    "name": "use",
                    "valueCoding": {
                        "system": "http://terminology.hl7.org/CodeSystem/hl7TermMaintInfra",
                        "code": "preferredForLanguage"
                    }
                },
                {
                    "name": "value",
                    "valueString": "Paris"
                }
            ]
        },
        {
            "name": "designation",
            "part": [
                {
                    "name": "language",
                    "valueCode": "fr-FR"
                },
                {
                    "name": "use",
                    "valueCoding": {
                        "system": "http://snomed.info/sct",
                        "code": "900000000000013009"
                    }
                },
                {
                    "name": "value",
                    "valueString": "Paris (75056)"
                }
            ]
        }
    ]
}

```

Il est également possible de limiter les propriétés retournées en répétant le paramètre `property`.

Par exemple, pour récupérer uniquement la propriété `departement` :

```
GET https://smt.esante.gouv.fr/fhir/CodeSystem/$lookup?system=https://mos.esante.gouv.fr/NOS/TRE_R13-CommuneOM/FHIR/TRE-R13-CommuneOM&code=75056&property=departement

```

La réponse est retournée au format FHIR `Parameters` et contient les informations du concept ainsi que les propriétés demandées.

```
{
    "resourceType": "Parameters",
    "parameter": [
        {
            "name": "code",
            "valueCode": "75056"
        },
        {
            "name": "display",
            "valueString": "Paris"
        },
        {
            "name": "name",
            "valueString": "TRE_R13_CommuneOM"
        },
        {
            "name": "property",
            "part": [
                {
                    "name": "code",
                    "valueCode": "departement"
                },
                {
                    "name": "value",
                    "valueCoding": {
                        "system": "https://mos.esante.gouv.fr/NOS/TRE_G09-DepartementOM/FHIR/TRE-G09-DepartementOM",
                        "code": "75"
                    }
                }
            ]
        }
    ]
}

```

Ce système de codes est référencé dans la définition des ensembles de valeurs suivants :

* [JDV_J120_CommuneHistorisee](ValueSet-JDV-J120-CommuneHistorisee.md)
* [JDV_J124_Commune](ValueSet-JDV-J124-Commune.md)

-------

 [Description du (des) tableau(x) ci-dessus](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#terminology). 



## Resource Content

```json
{
  "resourceType" : "CodeSystem",
  "id" : "TRE-R13-CommuneOM",
  "meta" : {
    "versionId" : "5",
    "lastUpdated" : "2026-05-04T15:35:14.808+02:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablecodesystem"],
    "tag" : [{
      "system" : "http://terminology.hl7.org/CodeSystem/v3-ObservationValue",
      "code" : "SUBSETTED",
      "display" : "Resource encoded in summary mode"
    }]
  },
  "url" : "https://mos.esante.gouv.fr/NOS/TRE_R13-CommuneOM/FHIR/TRE-R13-CommuneOM",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.2.23"
  }],
  "version" : "20260505120000",
  "name" : "TRE_R13_CommuneOM",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-05-05T12:00:00+01:00",
  "publisher" : "Agence du Numérique en Santé (ANS) - 2-10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "FR",
      "display" : "France (la)"
    }]
  }],
  "caseSensitive" : false,
  "content" : "not-present",
  "property" : [{
    "code" : "dateValid",
    "uri" : "https://smt.esante.gouv.fr/fhir/concept-properties#dateValid",
    "description" : "date de validité d'un code concept",
    "type" : "dateTime"
  },
  {
    "code" : "dateMaj",
    "uri" : "https://smt.esante.gouv.fr/fhir/concept-properties#dateMaj",
    "description" : "Date de mise à jour d'un code concept",
    "type" : "dateTime"
  },
  {
    "code" : "dateFin",
    "uri" : "https://smt.esante.gouv.fr/fhir/concept-properties#dateFin",
    "description" : "Date de fin d'exploitation d'un code concept",
    "type" : "dateTime"
  },
  {
    "code" : "deprecationDate",
    "uri" : "http://hl7.org/fhir/concept-properties#deprecationDate",
    "description" : "Date Concept was deprecated",
    "type" : "dateTime"
  },
  {
    "code" : "status",
    "uri" : "http://hl7.org/fhir/concept-properties#status",
    "description" : "A property that indicates the status of the concept.",
    "type" : "code"
  },
  {
    "code" : "retirementDate",
    "uri" : "http://hl7.org/fhir/concept-properties#retirementDate",
    "description" : "Date Concept was retired",
    "type" : "dateTime"
  },
  {
    "code" : "departement",
    "uri" : "https://smt.esante.gouv.fr/fhir/concept-properties#departement",
    "description" : "Département  de la commune",
    "type" : "Coding"
  }]
}

```
