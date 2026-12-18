# SIM Bridge Lab — Research 010
**18 December 2026 | SBL-EXP-007: DER structural safety gate**

## Resumen
Se recuperó el paquete 0.0.8 y se repitió la suite completa: 48 pruebas pasaron en Python 3.13.5. Se añadió un inspector DER TLV genérico, estrictamente de solo lectura, y 11 pruebas con fixtures ASN.1 sintéticos. Resultado total: 59/59. Esto NO es un parser SAIP, ni un validador ASN.1 de esquema, ni una prueba de conformidad eSIM.

## Hallazgo normativo actualizado
La página oficial GSMA consultada el 18-12-2026 confirma Consumer SGP.21/22 v2.7 activos, Consumer v3.1 activo e IoT SGP.31/32 v1.3 activo. También registra SGP.14 v2.3 (22-05-2026) y AN-2026-05 v1.0 para el ASN.1 de SGP.22 v2.7. Importante: GSMA marca SGP.22 v2.6 como expirado el 30-06-2026, mientras v2.6.1 sigue activo; no deben agruparse como si tuvieran el mismo estado. La matriz local 0.0.8 es una ayuda limitada y deberá ampliarse con estados y fechas, no solo parejas.

TCA publica el Profile Package Interoperable Format Technical Specification v3.4.1 (mayo 2025) y la Test Specification v3.4 (febrero 2026). TCA indica que las definiciones ASN.1 específicas deben usarse para construir los DER de sus casos de prueba. Un escáner genérico TLV no sustituye la validación SAIP con el módulo ASN.1 correcto.

## Osmo-SMDP+: límite crítico
La documentación upstream lo describe como proof-of-concept de I+D, no producción. Advierte que no hay ES2+ ni personalización de perfiles; no aplica control de estado (puede volver a descargarse un perfil); no valida expiración/CRL de certificados ni Confirmation Code; y almacena sesiones en Python shelve sin cifrar, exponiendo material efímero. Solo se debe considerar con test-eUICC y certificados de prueba compatibles en laboratorio aislado. No se desplegó.

## Código nuevo
- `der_inspector.py`: lector de un único TLV DER con límites de tamaño, control de longitudes mínimas, rechazo de longitudes indefinidas, truncamiento, tags de alta numeración malformados y bytes sobrantes.
- `test_der_inspector.py`: 11 casos sintéticos positivos/negativos.
- `results_010.txt`: resumen de ejecución.

El inspector solo reconoce límites TLV; no decodifica semántica de Profile Elements, no valida árboles SAIP, no procesa certificados y no modifica archivos. El siguiente paso será implementar un adaptador de `saip-tool.py` de solo lectura cuando pySim esté fijado e instalado, y probarlo sobre fixture TS.48 oficial con hash/licencia registrados.

## Reproducibilidad
Desde `lab/`: `python -m unittest discover -v`. Entorno observado: Python 3.13.5. 59 tests, OK, 0.231 s. Fixture sintético: `30 03 02 01 01` (SEQUENCE que contiene INTEGER 1), no un perfil eSIM.

## UICC/eUICC y colaboración
La UICC expone servicios y aplicaciones al terminal mediante la interfaz normalizada; la eUICC añade entorno de confianza y gestión de perfiles remotos. La descarga autorizada consumer RSP depende de LPA, eUICC, SM-DP+ y PKI compatibles. SIM Bridge Studio puede aspirar a orquestación, inventario y auditoría, no a emitir credenciales de operador. Una migración de SIM física a eSIM requerirá reemisión autorizada del operador, consentimiento del abonado, eUICC compatible, proceso de reversión y acuerdos de seguridad. No se contactó operador.

## Límites y seguridad
No se descargó fixture TS.48, no se instaló pySim, no se ejecutó saip-tool ni Osmo-SMDP+, no se usó tarjeta física/eUICC, no se desplegó red privada celular. No se accedió a red pública ni a SIM comercial. Sin compras ni compromisos externos. Las pruebas ejecutadas son software local con bytes sintéticos únicamente.

## Fuentes
- GSMA catalogue: https://www.gsma.com/solutions-and-impact/technologies/esim/esim-specification/
- GSMA SGP.22 v2.7: https://www.gsma.com/solutions-and-impact/technologies/esim/gsma_resources/sgp-22-v2-7/
- Osmocom pySim SAIP: https://github.com/osmocom/pysim/blob/master/docs/saip-tool.rst
- Osmocom osmo-smdpp: https://downloads.osmocom.org/docs/pysim/master/html/osmo-smdpp.html
- TCA technical specification: https://trustedconnectivityalliance.org/technology_library/euicc-profile-package-technical-specifications/
- TCA test specification: https://trustedconnectivityalliance.org/technology_library/euicc-profile-package-interoperable-format-test-specification/
- GSMA TS.48 public fixtures: https://github.com/GSMATerminals/Generic-eUICC-Test-Profile-for-Device-Testing-Public
