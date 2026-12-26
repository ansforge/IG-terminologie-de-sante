This markdown file is for AI - see llms.txt

# JDV Examen Biochimie Eunv CISIS - Terminologies de Santé v1.16.0

## ValueSet: JDV Examen Biochimie Eunv CISIS 

 
JDV Examen Biochimie Eunv CISIS 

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
  "id" : "jdv-examen-biochimie-eunv-cisis",
  "meta" : {
    "versionId" : "20",
    "lastUpdated" : "2026-11-23T15:13:00.929+01:00",
    "profile" : ["http://hl7.org/fhir/StructureDefinition/shareablevalueset"]
  },
  "language" : "fr-FR",
  "extension" : [{
    "url" : "http://hl7.org/fhir/StructureDefinition/resource-effectivePeriod",
    "valuePeriod" : {
      "start" : "2010-01-01T00:00:00+01:00"
    }
  }],
  "url" : "https://smt.esante.gouv.fr/fhir/ValueSet/jdv-examen-biochimie-eunv-cisis",
  "identifier" : [{
    "system" : "urn:ietf:rfc:3986",
    "value" : "urn:oid:1.2.250.1.213.1.1.5.224"
  }],
  "version" : "20261120114402",
  "name" : "JdvExamenBiochimieEunvCisis",
  "title" : "JDV Examen Biochimie Eunv CISIS",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-11-20T11:44:02+01:00",
  "publisher" : "Agence du Numérique en Santé(ANS) -2 - 10 Rue d'Oradour-sur-Glane, 75015 Paris",
  "description" : "JDV Examen Biochimie Eunv CISIS",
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
        "code" : "2093-3",
        "display" : "Cholestérol [Masse/Volume] Sérum/Plasma ; Numérique"
      },
      {
        "code" : "2571-8",
        "display" : "Triglycérides [Masse/Volume] Sérum/Plasma ; Numérique"
      },
      {
        "code" : "2089-1",
        "display" : "Cholestérol LDL [Masse/Volume] Sérum/Plasma ; Numérique"
      },
      {
        "code" : "2085-9",
        "display" : "Cholestérol HDL [Masse/Volume] Sérum/Plasma ; Numérique"
      },
      {
        "code" : "2345-7",
        "display" : "Glucose [Masse/Volume] Sérum/Plasma ; Numérique"
      },
      {
        "code" : "53049-3",
        "display" : "Glucose à jeun [Masse/Volume] Sérum/Plasma ; Numérique"
      },
      {
        "code" : "27353-2",
        "display" : "Glucose estimation moyenne [Masse/Volume] Sang ; Numérique ; Estimation hémoglobine glyquée"
      },
      {
        "code" : "14682-9",
        "display" : "Créatinine [Moles/Volume] Sérum/Plasma ; Numérique"
      },
      {
        "code" : "35591-7",
        "display" : "Créatinine clairance calculée [Volume/Temps] Sérum/Plasma ; Numérique ; Formule de Cockroft-Gault"
      },
      {
        "code" : "1988-5",
        "display" : "C Réactive protéine [Masse/Volume] Sérum/Plasma ; Numérique"
      }]
    }]
  }
}

```
