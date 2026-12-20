# SIM Bridge Lab — Research 012
**Fecha:** 2026-12-20

## Resumen
Se recuperó el paquete 0.0.11 y se ejecutó localmente toda su batería: 64/64 pruebas correctas. Se añadió `asn1_oid.py`, un decodificador acotado del contenido de ASN.1 OBJECT IDENTIFIER, y siete pruebas específicas. La batería completa resultó en 71/71 correctas (Python 3.13, 0,259 s).

## Cambio técnico
Un OID codifica sus subidentificadores en base-128. El primer subidentificador combina los dos primeros arcos: valores inferiores a 40 corresponden a arco inicial 0; inferiores a 80, arco 1; y 80 o más, arco 2 con segundo arco igual al valor menos 80. El helper limita octetos, arcos y tamaño de cada arco; rechaza contenido vacío, subidentificadores truncados y codificación no mínima. Devuelve notación decimal separada por puntos.

Decodifica únicamente el contenido OID entregado por el llamador. No interpreta automáticamente nodos DER ni determina semántica SAIP.

## Experimento SBL-EXP-008
**Tipo:** virtual, local, sintético y reproducible.
**Fixture:** contenido OID sintético `2A 86 48 86 F7 0D`, esperado `1.2.840.113549`.
**Casos:** OID conocido; segundo arco >39; vacío; truncado; base-128 no mínima; límite de arcos; límite de octetos.
**Resultado:** 7/7 pruebas del módulo y 71/71 de la suite completa.
**Trazabilidad:** la primera ejecución reveló que `81 00` representa 2.48, no 2.49. Se corrigió el vector a `81 01` y se repitió toda la suite.

## Revisión de estándares GSMA
Consulta del catálogo oficial el 20-12-2026:
- Consumer: SGP.21/22 v2.7 aparecen activos; SGP.21/22 v3.1 también aparecen activos.
- IoT: SGP.31/32 v1.3 aparecen activos.
- PKI eUICC: SGP.14 v2.3 aparece activo.
- SGP.41 IFPP v1.0 aparece activo y define un marco común para aprovisionar Bound Profile Packages en eUICCs en entorno de fábrica.
- AN-2026-05 aborda una cuestión ASN.1 de SGP.22 v2.7.

La matriz de Studio es informativa: el estado activo no implica conformidad ni certificación de este software.

## UICC/eUICC y aprovisionamiento
UICC es la plataforma de tarjeta segura; eUICC incorpora capacidades de gestión remota de perfiles. El aprovisionamiento autorizado requiere roles, certificados, paquetes y flujos de la arquitectura aplicable. SIM Bridge Studio no sustituye PKI, SM-DP+/SM-DS, al operador ni el consentimiento y control del titular.

SGP.41/IFPP debe mantenerse separado de Consumer RSP e IoT RSP; los flujos de fábrica no son automáticamente intercambiables con los de descarga remota a dispositivos de consumo.

## pySim, SAIP y Osmo-SMDP+
La documentación de pySim describe paquetes SAIP como secuencias DER de Profile Elements y documenta `saip-tool.py`, junto con ejemplos TS.48. Es una ruta adecuada para un futuro ensayo de solo lectura con muestra pública autorizada. No se descargó ni ejecutó pySim en esta jornada: no se afirma integración SAIP real.
Osmo-SMDP+ continúa siendo implementación de laboratorio/PoC, no servicio comercial. Cualquier ensayo futuro requiere red aislada, datos sintéticos y autorización explícita.

## Fuentes
1. GSMA, catálogo eSIM Consumer e IoT: https://www.gsma.com/solutions-and-impact/technologies/esim/esim-specification/
2. GSMA, SGP.22 v2.7 y ASN.1: https://www.gsma.com/solutions-and-impact/technologies/esim/gsma_resources/sgp-22-v2-7/
3. GSMA, SGP.32 v1.3: https://www.gsma.com/solutions-and-impact/technologies/esim/gsma_resources/sgp-32-v1-3/
4. GSMA, SGP.41 IFPP v1.0: https://www.gsma.com/solutions-and-impact/technologies/esim/gsma_resources/esim-ifpp-architecture-and-requirements/
5. Osmocom pySim, saip-tool y ejemplos TS.48: https://github.com/osmocom/pysim/blob/master/docs/saip-tool.rst
6. GSMA, perfil genérico eUICC de prueba TS.48: https://github.com/GSMATerminals/Generic-eUICC-Test-Profile-for-Device-Testing-Public

## Limitaciones
- No se ejecutó pySim ni saip-tool.
- No se obtuvo ni inspeccionó un paquete SAIP real.
- No hay tarjetas de prueba físicas, eUICC, red móvil privada ni servidor SM-DP+ operativo.
- El decodificador OID es genérico y acotado, no ASN.1 completo.
- Persiste la limitación histórica de rollback del checkpoint.

## Próximos pasos
1. Fijar una revisión de pySim y documentar dependencias/hashes.
2. Obtener una muestra TS.48 de procedencia y licencia verificadas.
3. Ejecutar saip-tool en modo inspección sobre una copia, sin escritura.
4. Comparar la interpretación SAIP con el árbol DER y el decodificador OID.
5. Solo después, estudiar un entorno de prueba eUICC/red privada autorizado.
6. Para migración SIM→eSIM, buscar acuerdo formal con el operador: sandbox RSP, perfiles de test, roles PKI, eUICC compatible, consentimiento y reversión.

**Conclusión:** 0.0.12 amplía la inspección genérica ASN.1, pero todavía no es parser SAIP ni sistema de aprovisionamiento.
