# SIM Bridge QR · 0.2.0

[Download ZIP / Descargar ZIP](https://github.com/ydielyedoramos5-sys/-sim-bridge-qr/archive/refs/heads/main.zip) · [Report a device test / Registrar prueba](https://github.com/ydielyedoramos5-sys/-sim-bridge-qr/issues/new?template=device.md) · [Automated checks / Pruebas](https://github.com/ydielyedoramos5-sys/-sim-bridge-qr/actions/workflows/checks.yml)

## Español

Pasa un número o un borrador de SMS de una computadora a un teléfono cercano mediante un QR. La aplicación funciona en un solo archivo, sin conexión, cuenta ni servidor. El teléfono decide qué aplicación abre el enlace. SIM Bridge no accede a la SIM, selecciona la línea ni envía mensajes por sí solo.

### Prueba de un minuto

1. Descarga y descomprime el ZIP. Abre **index.html** en el navegador de la computadora.
2. Pulsa **Probar con un ejemplo**. El ejemplo reemplaza el contenido de los campos.
3. Escanea el QR con otro móvil. Comprueba que el número sea +1 202 555 0100 y que el texto sea **Sí & tú**.
4. Cancela sin enviar. Pulsa **Borrar datos** y registra el resultado en el enlace de arriba, incluso si el lector solo mostró texto.

El QR queda a la vista y el lector podría guardar el historial. Usa solo datos ficticios en informes públicos. Para uso real, revisa destinatario, mensaje y línea antes de confirmar. Pueden aplicarse tarifas. El límite de 106 bytes incluye el enlace y el texto codificado.

## English

Move a number or short SMS draft from a computer to a nearby phone using an offline QR code. Open the extracted **index.html**, select **English**, then **Try a sample**. This replaces the current fields. Scan with a phone, check +1 202 555 0100 and **Sí & tú**, then cancel without sending. Clear the fields and report the result above.

The phone handles calls and messages. The page cannot access a SIM or select a line. Verify the recipient, text and line before confirming. Carrier charges may apply. Anyone nearby can read the QR and scanners may keep a history. Use fictional data only in public reports. The encoded URI must fit in 106 bytes.

## Verification / Verificación

| Scope / Alcance | Evidence / Evidencia |
| --- | --- |
| QR encoder / Codificador | 89 ZBar round trips including accents, emoji and boundary lengths. 107-byte input rejected. |
| Offline Chromium / Navegador sin conexión | [Run history / Historial](https://github.com/ydielyedoramos5-sys/-sim-bridge-qr/actions/workflows/checks.yml) |
| Android and iOS cameras / Cámaras físicas | Pending reports / Pendiente de pruebas reales |

Linux with Node 18+, Python 3 and libzbar0. Run in the project folder.

    python -m pip install pillow playwright
    python verify.py
    python -m playwright install --with-deps chromium
    python test.py

## Changes and roadmap / Cambios y próximos pasos

- **0.2.0** · English and Spanish, sample SMS and automated checks. Interfaz bilingüe, SMS de ejemplo y pruebas automáticas.
- **0.1.0** · Offline call and SMS QR codes. Códigos QR sin conexión para llamadas y SMS.
- **Next / Próximo** · Reproduce scanner differences on Android and iOS. Documentar diferencias entre lectores y corregir fallos reproducibles.

Contributions welcome. Include a regression test with fixes. Para colaborar, describe el fallo, aporta pasos para reproducirlo y añade una prueba al corregirlo.

[MIT](LICENSE)

## SIM Bridge Lab / Studio v0.0.6

Laboratorio independiente de simulación sintética, con 32 pruebas automatizadas. No modifica SIM Bridge QR ni genera eSIM reales. / Independent synthetic simulation lab with 32 automated tests. Does not change SIM Bridge QR or generate real eSIMs.

[Lab documentation / Documentación del laboratorio](lab/README.md) · [Changelog / Historial](lab/CHANGELOG.md)
