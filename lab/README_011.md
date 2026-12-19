# SIM Bridge Lab / Studio v0.0.11

## Español
Laboratorio educativo offline de identidades sintéticas, auditoría y análisis DER estructural acotado. Separado de SIM Bridge QR 0.2.0; no modifica la aplicación original.

Python 3.13.5: `python -m unittest discover -v` — 64 pruebas correctas (0,367 s). Consulte `results_011.txt` y `RESEARCH_011.md`.

`inspect_single()` inspecciona un TLV DER completo. `inspect_tree()` recorre recursivamente etiquetas constructed, con límites de tamaño, profundidad y nodos. Los valores primitivos son opacos. No es parser SAIP ni validador ASN.1 por esquema/conformidad GSMA.

No integra todavía pySim/saip-tool ni Osmo-SMDP+. No genera perfiles instalables, no contiene credenciales, no accede a redes móviles y no utiliza tarjetas físicas. Todas las pruebas son locales y sintéticas.

## English
Offline educational lab for synthetic identities, audit records and bounded structural DER inspection. Kept separate from SIM Bridge QR 0.2.0; the original application is not modified.

Python 3.13.5: `python -m unittest discover -v` — 64 tests passed (0.367 s). See `results_011.txt` and `RESEARCH_011.md`.

`inspect_single()` inspects one complete DER TLV. `inspect_tree()` recursively walks constructed tags with size, depth and node-count limits. Primitive values remain opaque. This is not a SAIP parser, ASN.1 schema validator or GSMA conformance tool.

There is no pySim/saip-tool or Osmo-SMDP+ integration yet. The lab does not create installable profiles, contain credentials, access mobile networks or use physical cards. Tests are local and synthetic only.
