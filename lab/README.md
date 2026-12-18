# SIM Bridge Lab / Studio v0.0.10

## Español
Laboratorio educativo offline de identidades sintéticas, auditoría y análisis estructural DER limitado. Separado de SIM Bridge QR 0.2.0; la aplicación original no se modifica.

Ejecutar desde este directorio: `python -m unittest discover -v`. En esta revisión local se ejecutaron **59 pruebas correctas** en Python 3.13.5 (0.185 s). Consulte [README 0.0.10](README_010.md), [investigación 010](RESEARCH_010.md), [resultados](results_010.txt) y [CHANGELOG](CHANGELOG.md).

`der_inspector.py` solo inspecciona un TLV DER sintético. No es parser SAIP ni validador ASN.1 por esquema. No genera perfiles instalables, no integra pySim/Osmo-SMDP+, no accede a redes móviles ni usa credenciales comerciales.

## English
Offline educational lab for synthetic identities, audit and limited DER structural inspection. Separate from SIM Bridge QR 0.2.0; the original application is unchanged.

Run `python -m unittest discover -v` here. This local run passed **59 tests** on Python 3.13.5 (0.231 s). See [release notes](README_010.md), [research 010](RESEARCH_010.md), [results](results_010.txt) and [CHANGELOG](CHANGELOG.md).

`der_inspector.py` only inspects synthetic DER TLVs. It is not a SAIP parser or schema-aware ASN.1 validator. No installable profiles, pySim/Osmo-SMDP+ integration, mobile network access or commercial credentials.
