# cda-api

A python wrapper to easily load and manipulate CDA files.
Tests files (in `tests/data/`) are taken from https://github.com/ansforge/interop-exemples-xdm, and we also test the examples given in https://github.com/ansforge/interop-outil-cda-testcontenucda3.0-outil-validation-documents-cda/tree/main/ExemplesCDA

## Use
The main object is `ClinicalDocument`, which expects a valid CDA XML file to load:
```python
from cda_api import ClinicalDocument

doc = ClinicalDocument.load("tests/data/CSE-CS8_2026.01.xml")
# doc is an instance of ClinicalDocument

# all endpoints of the XML files are now accessible through attributes
doc.id  # -> 1.2.250.1.213.1.1.1.36.2021.1.1
doc.title  # -> Premier certificat de santé (à établir obligatoirement dans les 8 jours suivant la naissance)
doc.code.display_name  # -> Certificat, déclaration
```

Main first-level objects are:
- `patient` with `name`, `address`, `birth_place`, `birth_time`, `guardian_person`...
- `authors`, a list of `Author` objects with  `name`, `address`, `represented_organization`...
- `recipients`, a list of `Recipient` objects with `name`, `address`, `received_organization`...
- `informants`, a list of `Entity` or `Assigned` objects with `name`, `address`, `telecom`...
- `custodian` with `address`, `telecom`...
- `legal_authenticator` with `name`, `address`, `represented_organization`...
- `participants`, a list of `Participant` objects with `name`, `address`, `scoping_organization`...
- `documentation_of`, a list of `ServiceEvent` objects with `performers`, `effective_time`...
- `component_of` with `location`, `responsible_party`, `effective_time`...
- `component`, that has `sections`, themselves with `entries`, `subsections`... 

Some objects have convenience methods to facilitate information retrieval, for instance:
- `doc.patient.name.any_given` and `doc.patient.name.any_family` to easily get the first and family names
- `doc.patient.nir` to get the patient's NIR (retrieved with CI-SIS code)
- `doc.patient.telecom.tel` and `doc.patient.telecom.email` that get the first occurrence of the specified telecom
- `doc.component.find_section("18776-5")` and `doc.component.find_section("18776-5").find_entry("ORG-194", attr="qualifier")` to easily browse (sub)sections, entries and entry relationship
