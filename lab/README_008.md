# SIM Bridge Lab / Studio v0.0.8

## Español
Actualización de investigación: matriz informativa que separa Consumer RSP v2.7, Consumer RSP v3.1 e IoT v1.3. `standards.py` no es un validador de conformidad ni implementa protocolos.

Ejecutar desde `lab/`: `python -m unittest discover -v`. La versión recuperada v0.0.7 pasó 40 pruebas en Python 3.13.5; esta versión añade ocho pruebas. Véase `RESEARCH_008.md`.

No implementa SAIP/DER, RSP, pySim ni Osmo-SMDP+. No hubo pruebas físicas ni conexión a redes. Solo identidades sintéticas. La migración comercial exige emisión y autorización del operador.

## English
Research update: an informational matrix separates Consumer RSP v2.7, Consumer RSP v3.1 and IoT v1.3. This is not a conformance validator or protocol implementation.

Run `python -m unittest discover -v` from `lab/`. Recovered v0.0.7 passed 40 tests on Python 3.13.5; this release adds eight tests. See `RESEARCH_008.md`.

No SAIP/DER, RSP, pySim or Osmo-SMDP+ integration; no physical card or network testing. Synthetic identities only. Commercial migration requires operator-issued, authorized profiles.
