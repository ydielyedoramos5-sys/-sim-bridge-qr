# SIM Bridge Studio v0.0.4 — 2026-12-12
Modelo educativo local, sin interfaces de radio, SIM física ni perfiles GSMA reales.

## Reproducción
Python 3.8+ (biblioteca estándar). Ejecutar `python -m unittest -v` desde esta carpeta. `baseline.txt` contiene la regresión original; `results_004.txt` contiene la ejecución ampliada.

## Cambios
PersistentLab conserva instantáneas JSON en SQLite mediante transacciones y encadena etiquetas HMAC-SHA256. El llamador proporciona una clave de prueba de al menos 32 bytes. Las pruebas usan claves públicas ficticias; no reutilizarlas para seguridad real. El núcleo anterior se conserva sin cambios. La capa nueva acepta únicamente identificadores LAB- con caracteres ASCII restringidos.

## Límites
La prueba de borrado final reproduce una debilidad conocida: una cadena local no detecta truncamiento del sufijo sin un anclaje externo confiable. No hay cifrado, gestión segura de claves, autorización real, protección ante un administrador con la clave, ni conformidad GSMA. El historial almacena instantáneas completas, por lo que crece rápidamente. No se ejecutaron pySim, SAIP ni Osmo-SMDP+.

## Referencias para la siguiente integración (no revalidadas hoy)
- https://www.gsma.com/solutions-and-impact/technologies/esim/esim-specification/ — SGP.21/22, arquitectura y protocolo de consumo.
- https://downloads.osmocom.org/docs/pysim/master/html/ — herramientas UICC y SAIP.
- https://downloads.osmocom.org/docs/pysim/master/html/osmo-smdpp.html — aprovisionamiento experimental.
- https://trustedconnectivityalliance.org/ — especificaciones de formato de perfil interoperable.

Próximo paso: anclaje de auditoría independiente, exportación de informes y adaptador de metadatos de prueba, separado de cualquier perfil instalable. Para migración comercial, solicitar al operador un piloto de reemisión autorizada de perfiles, requisitos de certificación y mecanismos de reversión; no copiar credenciales de la tarjeta original. No se han realizado contactos ni compras.
