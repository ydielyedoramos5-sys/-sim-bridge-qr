# SIM Bridge Lab / Studio v0.0.12

## Español
Laboratorio educativo offline de identidades sintéticas, auditoría y análisis estructural DER/OID acotado. Separado de SIM Bridge QR 0.2.0; no modifica la aplicación original.

Python 3.13: `python -m unittest discover -v` — 71 pruebas correctas en 0,259 s en la ejecución registrada. Consulte `results_012.txt` y `RESEARCH_012.md`.

- `der_inspector.py`: inspección TLV DER genérica y árbol recursivo limitado.
- `asn1_oid.py`: decodificación acotada de arcos OBJECT IDENTIFIER en base-128.
- Los valores primitivos DER continúan opacos.

No es parser SAIP, validador ASN.1 completo, validador de perfiles GSMA ni herramienta de aprovisionamiento. No hay integración funcional con pySim/saip-tool ni Osmo-SMDP+.

Solo fixtures sintéticos/offline. No se extraen credenciales, no se generan perfiles comerciales, no se accede a redes públicas y no se han realizado pruebas físicas.

## English
Offline educational lab for synthetic identities, audit records and bounded DER/OID structural analysis. Kept separate from SIM Bridge QR 0.2.0; the original application is unchanged.

Python 3.13: `python -m unittest discover -v` — 71 tests passed in 0.259 s in the recorded run. See `results_012.txt` and `RESEARCH_012.md`.

The DER/OID utilities are deliberately limited. They are not a SAIP parser, full ASN.1 schema validator, GSMA profile validator or provisioning tool. No functional pySim/saip-tool or Osmo-SMDP+ integration exists. Synthetic/offline fixtures only.


### 0.0.13 — Evidence manifest

El laboratorio registra procedencia, base de autorización, tamaño y SHA-256 de una muestra autorizada sin analizar ni instalar su contenido. Consulte `RESEARCH_013.md` y `results_013.txt`. Es trazabilidad de evidencia, no validación SAIP.
