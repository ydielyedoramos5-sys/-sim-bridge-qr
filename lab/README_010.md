# SIM Bridge Lab / Studio 0.0.10

## Español
Añade `der_inspector.py`, un inspector DER TLV genérico de solo lectura para bytes sintéticos. Rechaza longitudes indefinidas/no mínimas, datos truncados, tags de alta numeración malformados y bytes sobrantes. No es un parser SAIP, validador ASN.1 por esquema ni herramienta de aprovisionamiento.

Ejecutar `python -m unittest discover -v` desde `lab/`. Esta ejecución local: 59/59 en Python 3.13.5, 0.185 s. Ver `RESEARCH_010.md`.

No se instaló pySim ni se procesó un perfil TS.48 real. Sin tarjeta/eUICC física, red privada móvil, operador ni SIM comercial.

## English
Adds `der_inspector.py`, a read-only generic DER TLV inspector for synthetic bytes. It rejects indefinite/non-minimal lengths, truncated values, malformed high-tag numbers and trailing bytes. It is not a SAIP parser, schema-aware ASN.1 validator or provisioning tool.

Run `python -m unittest discover -v` from `lab/`. Local run: 59/59 on Python 3.13.5, 0.231 s. See `RESEARCH_010.md`.

No pySim installation or real TS.48 profile processing; no physical eUICC, private mobile network, operator or commercial SIM used.
