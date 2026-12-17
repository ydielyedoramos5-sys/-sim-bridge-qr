# SIM Bridge Lab — Research 009
**Fecha:** 2026-12-17  
**Estado:** revisión documental y plan de experimento; no hay nueva integración de software ni prueba física.

## Resumen ejecutivo
Se revisaron las fuentes oficiales GSMA, ETSI y Osmocom. El hallazgo operativo principal es que **osmo-smdpp es una prueba de concepto para I+D, no un SM-DP+ de producción**. La documentación del proyecto advierte expresamente de carencias de seguridad y funcionalidad. Por ello, esta fase se limita a documentación y a definir un protocolo seguro de análisis offline de paquetes SAIP de prueba.

## Matriz documental verificada
- Consumer RSP: SGP.21 v2.7 con SGP.22 v2.7; GSMA publica AN-2026-05 v1.0 para una cuestión ASN.1 de SGP.22 v2.7.
- Consumer RSP v3: SGP.21 v3.1 con SGP.22 v3.1.
- IoT RSP: SGP.31 v1.3 con SGP.32 v1.3.
- PKI eUICC: SGP.14 v2.3 (publicada el 22-05-2026).
- UICC-terminal: ETSI TS 102 221 V18.4.0, Release 18 (mayo de 2026).

La matriz del repositorio es orientativa: no es una declaración de conformidad, certificación ni sustituto de consultar la tabla GSMA vigente antes de cada implementación.

## UICC/eUICC y aprovisionamiento
UICC define la tarjeta y su interfaz terminal; eUICC añade capacidades y dominios de confianza para gestionar perfiles descargables. Consumer RSP separa responsabilidades entre LPA, eUICC y SM-DP+. La emisión, personalización y autorización de un perfil de operador siguen bajo control de entidades habilitadas y sus procesos PKI. Un archivo de perfil de prueba no es una suscripción comercial ni permite convertir por sí solo una SIM física en eSIM.

## pySim / SAIP
La documentación pySim describe perfiles como secuencias de Profile Elements codificadas ASN.1 DER. `saip-tool.py` permite inspeccionar, verificar y, según operación, modificar paquetes. pySim incluye ejemplos TS.48 de prueba en `pysim/smdpp-data/upp`. La siguiente prueba prevista debe usar únicamente una muestra pública TS.48, registrar URL/licencia/hash, trabajar sobre copia de solo lectura y ejecutar inspección sin escribir en tarjeta ni aprovisionar perfil.

## Osmo-SMDP+
La documentación upstream lo califica como proof-of-concept mínimo para I+D. Indica, entre otras limitaciones:
- No hay interfaz ES2+ ni personalización de perfiles integrada.
- No gestiona estado del perfil; permite descargas repetidas.
- No valida íntegramente certificados (incluyendo expiración/CRL) ni Confirmation Code.
- Almacena sesiones en un shelf Python sin cifrar, con riesgo de exposición de material criptográfico efímero.
- Los certificados SGP.26 de prueba solo corresponden a eUICC de prueba con cadena compatible; no habilitan eUICC comerciales.
Por tanto, **no exponer a Internet, no usar con perfiles comerciales ni almacenar material sensible**. Un futuro ensayo requeriría entorno desechable, red aislada, datos ficticios, test-eUICC autorizada y revisión de riesgos previa.

## Experimento propuesto SBL-EXP-006 — inspección SAIP offline
1. Fijar commit/tag de pySim y registrar versión de Python/dependencias.
2. Obtener una muestra TS.48 desde fuente pública oficial y verificar términos de uso.
3. Calcular SHA-256 y guardar copia inmutable.
4. Ejecutar primero ayuda/versión de `saip-tool.py`; luego inspección/validación de la muestra, sin opciones de escritura.
5. Guardar stdout/stderr, código de salida, hash antes/después y entorno.
6. Comparar estructura reportada con especificación TCA SAIP y GSMA TS.48; no inferir conformidad comercial.
7. Repetir en entorno limpio y comparar resultados.

**Estado:** diseñado, no ejecutado. No hay muestra descargada, pySim instalado ni eUICC de prueba disponible en esta sesión.

## Colaboración con operadores
Ruta institucional: operador/MNO como propietario de la suscripción; acuerdo de laboratorio y alcance; perfiles y certificados de test emitidos por la cadena autorizada; eUICC de prueba compatibles; revisión de seguridad y cumplimiento; piloto controlado. Para producción se requieren actores acreditados, infraestructura PKI/SM-DP+ conforme y procesos contractuales. No se ha contactado a ETECSA ni a otro operador.

## Reproducibilidad y límites de esta jornada
- Se inspeccionó el árbol GitHub de la rama `main` y se recuperaron `standards.py`, `test_standards.py`, README, changelog y workflow.
- El último workflow visible para commit `ad76fc0` terminó `success` el 2026-12-16.
- Se intentó clonar el repositorio para repetir pruebas localmente, pero el entorno no pudo resolver `github.com`. Por ello no se declara una nueva ejecución local ni se repite como hecho el resultado histórico 48/48.
- No se modificó código de la aplicación SIM Bridge QR, ni se interactuó con tarjetas, redes móviles o credenciales reales.

## Fuentes
- GSMA eSIM Consumer/IoT specifications: https://www.gsma.com/solutions-and-impact/technologies/esim/esim-specification/
- GSMA SGP.22 v2.7: https://www.gsma.com/solutions-and-impact/technologies/esim/gsma_resources/sgp-22-v2-7/
- GSMA SGP.14 v2.3: https://www.gsma.com/solutions-and-impact/technologies/esim/gsma_resources/gsma-euicc-pki-certificate-policy-v2-3/
- ETSI TS 102 221 V18.4.0: https://www.etsi.org/deliver/etsi_ts/102200_102299/102221/18.04.00_60/ts_102221v180400p.pdf
- pySim SAIP tool: https://github.com/osmocom/pysim/blob/master/docs/saip-tool.rst
- pySim / Osmo-SMDP+ manual: https://downloads.osmocom.org/docs/pysim/master/html/osmo-smdpp.html
- GSMA root certificate issuers and accreditation: https://www.gsma.com/solutions-and-impact/technologies/internet-of-things/embedded-sim/gsma-root-certificate-issuer-remote-sim-provisioning/

## Próximos pasos
1. Ejecutar SBL-EXP-006 con muestra TS.48 y pySim fijado a commit.
2. Añadir lector SAIP de solo lectura únicamente después de revisar licencia y modelo de datos.
3. Documentar cadena de confianza, lifecycle, rollback y manejo de secretos.
4. Mantener Osmo-SMDP+ fuera de producción y fuera de redes públicas.
