This markdown file is for AI - see llms.txt

# JDV UFCV Code Entree CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV UFCV Code Entree CISIS 

 
JDV UFCV Code Entree CISIS 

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
  "id" : "jdv-ufcv-code-entree-cisis",
  "meta" : {
    "versionId" : "19",
    "lastUpdated" : "2026-11-23T15:14:42.080+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2010-01-01T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-ufcv-code-entree-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.4.2.19"
  }],
  "version" : "20261120114402",
  "name" : "JdvUfcvCodeEntreeCisis",
  "title" : "JDV UFCV Code Entree CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:02+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV UFCV Code Entree CISIS",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "FR",
      "display" : "France (la)"
    }]
  }],
  "compose" : {
    "include" : [{
      "system" : "https://smt.esante.gouv.fr/fhir/CodeSystem/terminologie-cisis",
      "concept" : [{
        "code" : "GEN-382",
        "display" : "Tension de pile (IRE)"
      },
      {
        "code" : "GEN-383",
        "display" : "IRE"
      },
      {
        "code" : "GEN-384",
        "display" : "Asservissement"
      },
      {
        "code" : "GEN-385",
        "display" : "Télésuivi"
      },
      {
        "code" : "GEN-386",
        "display" : "Télé. activé"
      },
      {
        "code" : "GEN-387",
        "display" : "Mode programmé"
      },
      {
        "code" : "GEN-388",
        "display" : "Tension dernier contrôle"
      },
      {
        "code" : "GEN-389",
        "display" : "Impédance"
      },
      {
        "code" : "GEN-390",
        "display" : "Temps de charge"
      },
      {
        "code" : "GEN-391",
        "display" : "Connexions"
      },
      {
        "code" : "GEN-392",
        "display" : "Adaptateur"
      },
      {
        "code" : "GEN-393",
        "display" : "Courant"
      },
      {
        "code" : "GEN-394",
        "display" : "Détection"
      },
      {
        "code" : "GEN-395",
        "display" : "Seuil à ms"
      },
      {
        "code" : "GEN-396",
        "display" : "Défibrillation efficace à"
      },
      {
        "code" : "GEN-397",
        "display" : "Impédance de choc"
      },
      {
        "code" : "GEN-398",
        "display" : "Seuil de stimulation"
      },
      {
        "code" : "GEN-399",
        "display" : "Recueil"
      },
      {
        "code" : "GEN-400",
        "display" : "Valve"
      },
      {
        "code" : "GEN-401",
        "display" : "Composant"
      },
      {
        "code" : "GEN-402",
        "display" : "Diamètre"
      },
      {
        "code" : "GEN-403",
        "display" : "Gradient"
      },
      {
        "code" : "GEN-404",
        "display" : "Niveau anticoagulation souhaité"
      },
      {
        "code" : "GEN-405",
        "display" : "Type PM"
      },
      {
        "code" : "GEN-406",
        "display" : "Fréquence sans aimant"
      },
      {
        "code" : "GEN-407",
        "display" : "Polarité"
      },
      {
        "code" : "GEN-408",
        "display" : "Fréq. s/s aimant"
      },
      {
        "code" : "GEN-410",
        "display" : "Fréq. s/s aimant dernier contrôle"
      },
      {
        "code" : "GEN-409",
        "display" : "Tension batterie"
      }]
    },
    {
      "system" : "http://loinc.org",
      "concept" : [{
        "code" : "99686-8",
        "display" : "Type de stimulateur cardiaque"
      },
      {
        "code" : "20228-3",
        "display" : "Latéralité"
      },
      {
        "code" : "88020-3",
        "display" : "Capacité fonctionnelle NYHA"
      },
      {
        "code" : "10230-1",
        "display" : "Fraction d'éjection [Fraction volumique] Ventricule gauche ; Numérique"
      },
      {
        "code" : "85734-2",
        "display" : "Date de la dernière évaluation"
      },
      {
        "code" : "21938-6",
        "display" : "Voie d'abord"
      },
      {
        "code" : "39111-0",
        "display" : "Localisation anatomique"
      }]
    }]
  }
}

```
