# SIM Bridge Lab — Research 011
**19 December 2026 | SBL-EXP-008: bounded recursive DER tree inspection**

## Resumen
Se recuperó SIM_Bridge_Lab_010.zip y se ejecutó la suite incluida antes de modificarla: 59/59 pruebas pasaron en Python 3.13.5. Se amplió der_inspector.py con inspect_tree(), recorrido recursivo y acotado de TLV DER. Se añadieron cinco pruebas: árbol anidado, hijo malformado, límite de profundidad, límite de nodos y opacidad de valores primitivos. Suite final: 64/64, 0,367 s.

## Alcance técnico
El árbol informa clase de etiqueta, bit constructed, número de etiqueta, longitud, offset, longitud total y descendientes. Los valores primitivos permanecen opacos. Se aplican límites configurables de tamaño, profundidad y nodos. No es parser SAIP, validador ASN.1 por esquema ni herramienta de conformidad GSMA.

## Hallazgos normativos
El catálogo GSMA consultado el 19-12-2026 enumera Consumer SGP.21/22 v2.7 y v3.1 activas; IoT SGP.31/32 v1.3 activa; SGP.14 v2.3 activa; y AN-2026-05 v1.0 para una cuestión ASN.1 de SGP.22 v2.7. Distingue SGP.22 v2.6 (expirada) de v2.6.1 (activa). El catálogo también incluye SGP.41 v1.0, In-Factory Provisioning, activa desde febrero de 2025. IFPP debe mantenerse como línea documental separada.

TCA indica que Profile Package Interoperable Format Test Specification v3.4 (febrero de 2026) prueba interpretación y carga correcta de paquetes y requiere ficheros ASN.1 específicos para construir DER de los casos de prueba. El árbol genérico local no basta para interpretar SAIP.

La documentación de pySim describe perfiles como secuencias de Profile Elements ASN.1 DER y señala que saip-tool.py permite inspeccionar/verificar paquetes; incluye ejemplos TS.48. No se instaló pySim ni se descargó una muestra en esta ejecución.

## UICC/eUICC y aprovisionamiento
La UICC aporta el entorno de tarjeta y aplicaciones; eUICC añade gestión segura de perfiles y aprovisionamiento remoto bajo arquitectura y PKI definidas. Consumer RSP (SGP.21/22) e IoT RSP (SGP.31/32) son familias distintas. Para migrar SIM física a eSIM, el operador debe autorizar y emitir el perfil nuevo, validar titularidad, gestionar ciclo de vida y ofrecer recuperación/reversión. Studio puede ser inventario, orquestación y auditoría; no sustituye SM-DP+, PKI ni decisiones del operador.

## Reproducibilidad
Desde lab/: python -m unittest discover -v. Python 3.13.5. 64 tests OK, 0,367 s. Fixture sintético: 30 06 02 01 01 04 01 FF (SEQUENCE con INTEGER y OCTET STRING); no es perfil eSIM.

## Limitaciones y seguridad
- No se instaló pySim; no se ejecutó saip-tool ni Osmo-SMDP+.
- No se descargó ni procesó muestra TS.48; no hubo eUICC física.
- No se desplegó red privada celular ni se accedió a redes públicas.
- No se usaron SIM comerciales, credenciales reales ni secretos.
- DER Inspector no conoce restricciones SAIP ni decodifica valores primitivos.
- Siguen pendientes protección anti-rollback robusta y gestión segura de claves HMAC.

## Próximos pasos
1. Fijar commit/tag y dependencias de pySim; registrar SBOM y hashes.
2. Obtener muestra TS.48 pública autorizada y registrar URL, licencia, hash y revisión.
3. Ejecutar saip-tool.py solo en modo inspección sobre copia de muestra.
4. Integrar salida estructurada como adaptador opcional sin modificar archivos.
5. Mantener Osmo-SMDP+ aislado y solo con test-eUICC/certificados compatibles.
6. Preparar propuesta no vinculante para operador: sandbox, eUICC de prueba, perfiles, PKI, consentimiento, soporte y reversión.

## Fuentes
- GSMA catalogue: https://www.gsma.com/solutions-and-impact/technologies/esim/esim-specification/
- SGP.22 v2.7: https://www.gsma.com/solutions-and-impact/technologies/esim/gsma_resources/sgp-22-v2-7/
- SGP.32 v1.3: https://www.gsma.com/solutions-and-impact/technologies/esim/gsma_resources/sgp-32-v1-3/
- TCA library: https://trustedconnectivityalliance.org/technology-library-sim-specifications/
- TCA Test Specification v3.4: https://trustedconnectivityalliance.org/downloads/2026_0228-0249-euicc-profile-package-interoperable-format-test-specification-version-3-4-february-2026/
- pySim SAIP tool: https://github.com/osmocom/pysim/blob/master/docs/saip-tool.rst
- Osmo-SMDP+: https://downloads.osmocom.org/docs/pysim/master/html/osmo-smdpp.html
