This markdown file is for AI - see llms.txt

# JDV Examen Hematologie Aunv CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Examen Hematologie Aunv CISIS 

 
JDV Examen Hematologie Aunv CISIS 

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
  "id" : "jdv-examen-hematologie-aunv-cisis",
  "meta" : {
    "versionId" : "20",
    "lastUpdated" : "2026-11-23T15:13:01.915+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2010-01-01T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-examen-hematologie-aunv-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.193"
  }],
  "version" : "20261120114402",
  "name" : "JdvExamenHematologieAunvCisis",
  "title" : "JDV Examen Hematologie Aunv CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:02+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Examen Hematologie Aunv CISIS",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "FR",
      "display" : "France (la)"
    }]
  }],
  "compose" : {
    "include" : [{
      "system" : "http://loinc.org",
      "concept" : [{
        "code" : "789-8",
        "display" : "Érythrocytes [Nombre/Volume] Sang ; Numérique ; Comptage automate"
      },
      {
        "code" : "718-7",
        "display" : "Hémoglobine [Masse/Volume] Sang ; Numérique"
      },
      {
        "code" : "4544-3",
        "display" : "Hématocrite [Fraction volumique] Sang ; Numérique ; Comptage automate"
      },
      {
        "code" : "30428-7",
        "display" : "Observation [Volume moyen de l'entité] Érythrocytes ; Numérique"
      },
      {
        "code" : "28540-3",
        "display" : "Hémoglobine [Masse/Volume de l'entité] Érythrocytes ; Numérique"
      },
      {
        "code" : "28539-5",
        "display" : "Hémoglobine [Masse d'entité] Érythrocytes ; Numérique"
      },
      {
        "code" : "777-3",
        "display" : "Plaquettes [Nombre/Volume] Sang ; Numérique ; Comptage automate"
      },
      {
        "code" : "6690-2",
        "display" : "Leucocytes [Nombre/Volume] Sang ; Numérique ; Comptage automate"
      },
      {
        "code" : "26511-6",
        "display" : "Polynucléaires neutrophiles/leucocytes [Fraction de nombres] Sang ; Numérique"
      },
      {
        "code" : "26450-7",
        "display" : "Polynucléaires éosinophiles/leucocytes [Fraction de nombres] Sang ; Numérique"
      },
      {
        "code" : "30180-4",
        "display" : "Polynucléaires basophiles/leucocytes [Fraction de nombres] Sang ; Numérique"
      },
      {
        "code" : "26478-8",
        "display" : "Lymphocytes totaux/leucocytes [Fraction de nombres] Sang ; Numérique"
      },
      {
        "code" : "26485-3",
        "display" : "Monocytes/leucocytes [Fraction de nombres] Sang ; Numérique"
      }]
    }]
  }
}

```
