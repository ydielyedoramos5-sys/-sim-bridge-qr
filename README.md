# SIM Bridge QR • 0.1.0
Offline call and SMS handoff for two nearby devices. Experimental, Spanish UI. No server, analytics, account or runtime dependencies.

Open index.html in a browser, choose Llamada or SMS and enter an international number. Scan on your phone. Check the recipient, SIM and message before confirming. Carrier charges may apply. Some readers ignore SMS text. Anyone seeing the QR can read its contents. Never use sensitive messages. This tool cannot access a SIM, receive texts or place unattended calls.

## Guía rápida
Abre index.html en la laptop. Prueba con +1 202 555 0100 y «Sí & tú». Escanea con otro dispositivo y cancela sin enviar. Pulsa Borrar datos. Los acentos ocupan más espacio al codificarse. El límite de 106 bytes incluye el enlace completo. El QR es visible en pantalla y el lector puede guardar su historial.

## Tests / Pruebas
Linux, Node 18+, Python 3, libzbar0. Run from this directory.

    python -m pip install pillow playwright
    python verify.py
    python -m playwright install chromium
    python test.py

verify.py checks the encoder against ZBar. test.py exercises the offline UI in Chromium. Neither test establishes compatibility with a physical device.

## Contribute / Colabora
Report OS, camera app, browser and whether the number and text survived. Use fictional data. Include a regression test for code changes.
Indica sistema, cámara, navegador y si se conservaron el número y el texto. Evita capturas con datos personales.

Next milestone / Próxima meta: document Android and iOS results with consent, improve SMS interoperability and add an English interface.
