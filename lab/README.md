# SIM Bridge Lab / Studio v0.0.6

## Español

Laboratorio educativo de simulación local para estudiar el ciclo de vida de identidades sintéticas y la auditoría de operaciones. Es independiente de SIM Bridge QR 0.2.0: el programa QR conserva su funcionalidad original.

### Reproducción
Desde la raíz del repositorio:
```sh
cd lab
python -m unittest discover -v
```
Solo biblioteca estándar de Python. Verificado con Python 3.12.16 el 15 de diciembre de 2026: **32/32 pruebas correctas**, incluyendo dos pruebas que reproducen limitaciones conocidas. Véase [registro de ejecución](verification_2026-12-15.txt).

| Archivo | Función |
| --- | --- |
| studio.py | Modelo de estados y perfiles JSON sintéticos |
| persistence.py | Instantáneas SQLite y cadena HMAC-SHA256 |
| checkpoint.py | Referencia autenticada del historial |
| report.py | Resumen agregado autenticado |
| test_*.py | Regresión automatizada |

El prefijo LAB- indica identidades ficticias; no introduzcas datos reales, credenciales, certificados ni números de abonado. Las claves repetitivas de las pruebas son públicas e inseguras para uso real. El permiso de instalación es un booleano simulado.

### Límites y próximos pasos
No implementa SAIP/ASN.1, RSP, pySim ni Osmo-SMDP+; no instala eSIM y no conecta con redes móviles. No hay certificación GSMA, pruebas físicas ni cifrado. SHA-256 sin clave no autentica perfiles; HMAC requiere una clave compartida y no constituye firma pública. Los checkpoints deben guardarse de forma independiente; una restauración conjunta de base de datos y checkpoint antiguos puede pasar la verificación. El modelo base solo exige el prefijo LAB-, mientras la capa persistente restringe caracteres. Los informes muestran proyecto, recuentos y referencia del historial. No se trata de software de producción.

Próximo: adaptador de metadatos sintéticos, validaciones más estrictas y protección frente a retrocesos. Una migración comercial requeriría perfiles emitidos y autorizados por el operador, no copiar credenciales de la SIM.

## English

Offline educational laboratory for synthetic identity lifecycle and operation auditing. Separate from the original SIM Bridge QR 0.2.0 application.

Run:
```sh
cd lab
python -m unittest discover -v
```
Python standard library only. Verified with Python 3.12.16 on December 15, 2026: **32/32 tests passed**, including two tests documenting known limitations. See the [execution log](verification_2026-12-15.txt).

The modules cover synthetic JSON lifecycle, SQLite persistence, chained HMAC, independent checkpoints, and authenticated aggregate reports. Use fictional LAB- identities only. Repeated test keys are public fixtures, not production credentials. Installation authorization is simulated.

No SAIP/ASN.1, RSP, physical eUICC installation, pySim or Osmo-SMDP+ integration, network access, encryption or GSMA certification. Unkeyed hashes do not authenticate profiles; HMAC is not a public signature. An old valid database and matching checkpoint can be replayed. The base model only checks the LAB- prefix; the persistence layer restricts characters further. Reports reveal the project label, counts and audit head. Not suitable for production.

Next: synthetic metadata adapter, stricter validation and rollback-resistant storage. Commercial migration requires operator-issued, authorized profiles rather than copying SIM credentials.

## References / Referencias
Research starting points / Puntos de partida de investigación (not revalidated for this publication / no revalidados para esta publicación):
- [GSMA eSIM specifications](https://www.gsma.com/solutions-and-impact/technologies/esim/esim-specification/)
- [pySim documentation](https://downloads.osmocom.org/docs/pysim/master/html/)
- [Osmo-SMDP+ documentation](https://downloads.osmocom.org/docs/pysim/master/html/osmo-smdpp.html)
- [Trusted Connectivity Alliance](https://trustedconnectivityalliance.org/)

[Changelog / Historial](CHANGELOG.md) · [Historical evidence / Evidencias históricas](history/)
