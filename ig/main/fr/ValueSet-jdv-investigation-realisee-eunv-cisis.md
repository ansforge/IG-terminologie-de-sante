This markdown file is for AI - see llms.txt

# JDV Investigation Realisee Eunv CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Investigation Realisee Eunv CISIS 

 
JDV Investigation Realisee Eunv CISIS 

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
  "id" : "jdv-investigation-realisee-eunv-cisis",
  "meta" : {
    "versionId" : "20",
    "lastUpdated" : "2026-11-23T15:13:16.606+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2024-09-17T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-investigation-realisee-eunv-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.227"
  }],
  "version" : "20261120114402",
  "name" : "JdvInvestigationRealiseeEunvCisis",
  "title" : "JDV Investigation Realisee Eunv CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:02+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Investigation Realisee Eunv CISIS",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "FR",
      "display" : "France (la)"
    }]
  }],
  "compose" : {
    "include" : [{
      "system" : "https://smt.esante.gouv.fr/terminologie-ccam",
      "concept" : [{
        "code" : "DEQP003",
        "display" : "Électrocardiographie sur au moins 12 dérivations"
      },
      {
        "code" : "DEQP004",
        "display" : "Surveillance continue de l'électrocardiogramme par oscilloscopie et/ou télésurveillance, par 24 heures"
      },
      {
        "code" : "DEQP005",
        "display" : "Électrocardiographie sur au moins 2 dérivations, avec enregistrement continu pendant au moins 24 heures"
      },
      {
        "code" : "DZQM006",
        "display" : "Échographie-doppler transthoracique du coeur et des vaisseaux intrathoraciques"
      },
      {
        "code" : "DZQJ001",
        "display" : "Échographie-doppler du coeur et des vaisseaux intrathoraciques, par voie oesophagienne [Échocardiographie-doppler transoesophagienne]"
      },
      {
        "code" : "ACQN001",
        "display" : "Remnographie [IRM] du crâne et de son contenu, sans injection intraveineuse de produit de contraste"
      },
      {
        "code" : "EBQH006",
        "display" : "Scanographie des vaisseaux cervicaux [Angioscanner cervical]"
      },
      {
        "code" : "EAQM004",
        "display" : "Échographie-doppler transcrânienne des vaisseaux intracrâniens, sans épreuve pharmacodynamique"
      },
      {
        "code" : "EAQM002",
        "display" : "Monitorage de la circulation artérielle intracrânienne par doppler pulsé transcrânien"
      }]
    }]
  }
}

```
