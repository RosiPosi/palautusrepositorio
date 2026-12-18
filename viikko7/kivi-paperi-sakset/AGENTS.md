# Projektiohjeet

- Tämä on `uv`-projekti. Käytä riippuvuuksien hallintaan ja projektin komentojen suorittamiseen `uv`-työkaluja.
- Käynnistä web-sovellus komennolla `uv run python src/web.py`. Oletusportti on 5001.
- Alusta selain kerran komennolla `uv run rfbrowser init chromium` (vaatii Node.js:n ja npm:n).
- Robot Framework -selainkokeet ajetaan komennolla `uv run robot tests/robot`, kun web-sovellus on käynnissä.
- Tutustu ensin olemassa olevaan koodiin ja hyödynnä sitä mahdollisimman paljon. Älä toteuta pelilogiikkaa uudelleen; laajenna tarvittaessa nykyisiä luokkia ja moduuleja.
- macOS-ympäristössä sovellus ei saa käyttää porttia 5000, koska portti on siellä varattu. Valitse tarvittaessa jokin muu portti.
