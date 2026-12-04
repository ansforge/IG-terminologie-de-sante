
### Consultation de la terminologie

La terminologie **TRE-R13-CommuneOM** contient un volume important de concepts. Compte tenu de sa taille, son contenu n'est pas affiché dans l'IG.

La terminologie reste néanmoins accessible et consultable depuis le **Serveur Multi-Terminologique (SMT)** : [TRE-R13-CommuneOM](https://smt.esante.gouv.fr/fhir/CodeSystem/TRE-R13-CommuneOM).

### Récupération de l'ensemble des communes et de leurs propriétés

La requête suivante permet de récupérer la ressource complète :

```http
GET https://smt.esante.gouv.fr/fhir/CodeSystem/TRE-R13-CommuneOM
```

La réponse contient l'ensemble des concepts de la terminologie ainsi que leurs propriétés.

### Récupération des propriétés pour une commune

Pour récupérer les informations associées à une commune précise, vous pouvez utiliser une requête de type **`$lookup`**.

Il faut passer en paramètres :

- **system** (URI canonique de la terminologie) : `https://mos.esante.gouv.fr/NOS/TRE_R13-CommuneOM/FHIR/TRE-R13-CommuneOM`
- **code** : Code de la commune dans la terminologie.
- **property** (optionnel) : Liste des propriétés souhaitées.

Vous trouverez ci-dessous un exemple qui retourne les informations associées au code `75056` (Paris) :

```http
GET https://smt.esante.gouv.fr/fhir/CodeSystem/$lookup?system=https://mos.esante.gouv.fr/NOS/TRE_R13-CommuneOM/FHIR/TRE-R13-CommuneOM&code=75056
```

```json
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

```http
GET https://smt.esante.gouv.fr/fhir/CodeSystem/$lookup?system=https://mos.esante.gouv.fr/NOS/TRE_R13-CommuneOM/FHIR/TRE-R13-CommuneOM&code=75056&property=departement
```

La réponse est retournée au format FHIR `Parameters` et contient les informations du concept ainsi que les propriétés demandées.

```json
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
