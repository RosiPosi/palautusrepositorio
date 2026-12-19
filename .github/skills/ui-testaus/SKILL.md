---
name: ui-testaus
description: 'Testaa sovelluksen käyttöliittymän selaimella Playwright MCP:n avulla. Käytä aina, kun käyttöliittymää muutetaan tai pyydetään testaamaan sovellusta.'
---

# UI-testaus

1. Käynnistä sovellus komennolla `npm run dev`.
2. Avaa sovellus selaimessa osoitteessa `http://localhost:5001`. Tarkista oikea portti käynnistyslokista.
3. Tee testaus Playwright MCP:n avulla oikeassa selaimessa.
4. Testaa seuraavat asiat:
   - Kaikki pelimoodit toimivat.
   - Uuden pelin aloittaminen onnistuu.
   - Peli päättyy oikein, kun pelaaja saa kahden voiton johdon.
   - Voittaja ilmoitetaan oikein.
   - Virheelliset ja tyhjät syötteet käsitellään oikein.
   - Painikkeet ja muut käyttöliittymän toiminnot toimivat.
5. Tarkista, ettei selaimen konsolissa ole virheitä.
6. Korjaa löydetyt ongelmat ja testaa ne uudelleen.

## Testitulosten raportointi

Raportoi testauksen jälkeen:
- Testatut tilanteet ja niiden tulokset (PASS/FAIL).
- Löydetyt virheet.
- Tehdyt korjaukset.
- Mahdolliset testaamatta jääneet tilanteet.

Älä merkitse testaamatonta toimintoa onnistuneeksi.