# SIM Bridge Lab / Studio v0.0.9

## Español
Laboratorio educativo offline de identidades sintéticas y auditoría. Separado de SIM Bridge QR 0.2.0; la aplicación original no se modifica.

Ejecutar desde este directorio: `python -m unittest discover -v`. La versión 0.0.8 registró históricamente 48 pruebas correctas en Python 3.13.5; ese resultado no se ha repetido en esta jornada. Consulte [README bilingüe](README_008.md), [investigación 008](RESEARCH_008.md), [investigación 009](RESEARCH_009.md), [resultados históricos](results_008.txt) y [CHANGELOG](CHANGELOG.md).

No es implementación GSMA/RSP. No genera perfiles SAIP/DER instalables, no integra pySim ni Osmo-SMDP+, no accede a redes móviles ni utiliza credenciales comerciales. Solo identidades sintéticas. La investigación 009 diseña una prueba SAIP de solo lectura; todavía no ejecutada.

## English
Offline educational lab for synthetic identities and audit. Separate from SIM Bridge QR 0.2.0; original application is unchanged.

Run `python -m unittest discover -v` here. Version 0.0.8 historically recorded 48 passing tests on Python 3.13.5; that result was not rerun in this session. See [bilingual README](README_008.md), [research 008](RESEARCH_008.md), [research 009](RESEARCH_009.md), [historical results](results_008.txt) and [changelog](CHANGELOG.md).

Not a GSMA/RSP implementation. No installable SAIP/DER profiles, pySim or Osmo-SMDP+ integration, mobile network access or commercial SIM credentials. Synthetic identities only. Research 009 specifies a read-only SAIP experiment; it has not yet been executed.
