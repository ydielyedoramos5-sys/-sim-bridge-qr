# SIM Bridge Lab — Investigación 013
**Fecha:** 2026-12-21 · **Versión:** 0.0.13

## Resumen
Se recuperó 0.0.12 y se repitió la suite: 71/71. Se añadió `sample_manifest.py`, que calcula SHA-256 por bloques y registra procedencia y base de autorización. No interpreta ni instala perfiles.

## Hallazgos normativos
- GSMA SGP.21 v2.7 / SGP.22 v2.7: Consumer RSP; activas. AN-2026-05 aborda una cuestión ASN.1 de SGP.22 v2.7.
- SGP.21 v3.1 / SGP.22 v3.1: generación Consumer v3 separada.
- SGP.31 v1.3 / SGP.32 v1.3: eSIM IoT; arquitectura distinta de Consumer RSP.
- SGP.14 v2.3: política PKI eUICC.
- SGP.41 v1.0: In-Factory Provisioning.
- ETSI TS 102 221 V18.4.0 (mayo 2026): interfaz UICC-terminal, características físicas/lógicas, APDU y procedimientos.
- GSMA AN-2025-07 trata el uso indebido de claves RAM para instalar aplicaciones Java Card maliciosas en perfiles. SGP.27 v1.0 (17 julio 2026) es el módulo de protección de aislamiento de aplicaciones eUICC asociado a SGP.25 v2.1.

## Herramientas
pySim documenta que SAIP contiene Profile Elements codificados ASN.1 DER y que `saip-tool.py` permite inspeccionar/verificar paquetes. Incluye muestras TS.48. `osmo-smdpp` es explícitamente una prueba de concepto I+D, no producción; requiere test-eUICC/test PKI y tiene limitaciones de personalización, estado de perfiles, validación de certificados, Confirmation Code y protección de sesiones.

## Experimento SBL-EXP-009
Fixture DER sintética de cinco bytes. El manifiesto registra nombre, extensión, tamaño, SHA-256, origen y base de autorización. No registra contenido, no lo parsea ni instala; marca `content_inspected=false` y `profile_installed=false`.

## Pruebas
- Suite anterior: 71/71.
- Nuevas pruebas: 9/9.
- Total: 80/80; Python 3.13; `python -m unittest discover -v`; 0.167 s.
- Casos: hash/tamaño, determinismo, JSON, origen/autorización ausentes, extensión no admitida, archivo vacío, límite de tamaño y flags de no inspección/no instalación.

## Limitaciones
No se descargó ni inspeccionó muestra TS.48. pySim no está instalado. No se ejecutó SAIP, Osmo-SMDP+, eUICC física ni red privada celular. El manifiesto no acredita por sí solo licencia ni autorización. DER/OID sigue siendo genérico, no parser SAIP.

## Próximos pasos
1. Fijar commit/tag de pySim y dependencias.
2. Obtener muestra TS.48 desde repositorio público autorizado y registrar licencia/procedencia.
3. Ejecutar `saip-tool.py` solo en inspección sobre una copia; registrar versión, salida y hashes.
4. Incorporar ASN.1 de la revisión GSMA/TCA exacta y considerar AN-2026-05.
5. Mantener Osmo-SMDP+ aislado y solo con test-eUICC/test PKI.

## Fuentes
- GSMA: https://www.gsma.com/solutions-and-impact/technologies/esim/esim-specification/
- SGP.22 v2.7: https://www.gsma.com/solutions-and-impact/technologies/esim/gsma_resources/sgp-22-v2-7/
- SGP.32 v1.3: https://www.gsma.com/solutions-and-impact/technologies/esim/gsma_resources/sgp-32-v1-3/
- AN-2025-07: https://www.gsma.com/solutions-and-impact/technologies/esim/gsma_resources/an-2025-07-preventing-misuse-of-an-euicc-profile-and-installation-of-malicious-java-card-application-v1-0/
- ETSI TS 102 221 V18.4.0: https://www.etsi.org/deliver/etsi_ts/102200_102299/102221/18.04.00_60/ts_102221v180400p.pdf
- pySim SAIP: https://github.com/osmocom/pysim/blob/master/docs/saip-tool.rst
- Osmo-SMDP+: https://downloads.osmocom.org/docs/pysim/master/html/osmo-smdpp.html
- TS.48 examples: https://github.com/GSMATerminals/Generic-eUICC-Test-Profile-for-Device-Testing-Public
