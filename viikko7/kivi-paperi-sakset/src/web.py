import os
import secrets
import sys
from uuid import uuid4

from flask import Flask, flash, redirect, render_template, request, session, url_for

from tekoaly import Tekoaly
from tekoaly_parannettu import TekoalyParannettu
from tuomari import Tuomari


app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)

SIIRROT = {"k": "Kivi", "p": "Paperi", "s": "Sakset"}
VOITTORAJA = 3
JOHTORAJA = 2
PELIMUODOT = {
    "a": "Ihmistä vastaan",
    "b": "Tekoälyä vastaan",
    "c": "Parannettua tekoälyä vastaan",
}
pelit = {}


class WebPeli:
    def __init__(self, pelimuoto):
        self.pelimuoto = pelimuoto
        self.tuomari = Tuomari()
        self.viimeisin_kierros = None

        if pelimuoto == "b":
            self.tekoaly = Tekoaly()
        elif pelimuoto == "c":
            self.tekoaly = TekoalyParannettu(10)
        else:
            self.tekoaly = None

    @property
    def on_paattynyt(self):
        pisteet = (self.tuomari.ekan_pisteet, self.tuomari.tokan_pisteet)
        return max(pisteet) >= VOITTORAJA and abs(pisteet[0] - pisteet[1]) >= JOHTORAJA

    @property
    def voittaja(self):
        if not self.on_paattynyt:
            return None

        if self.tuomari.ekan_pisteet > self.tuomari.tokan_pisteet:
            return "Pelaaja 1"
        if self.pelimuoto == "a":
            return "Pelaaja 2"
        return "Tietokone"

    def pelaa_kierros(self, ensimmainen_siirto, toinen_siirto=None):
        if self.on_paattynyt:
            raise ValueError("Peli on jo päättynyt.")

        if self.tekoaly is not None:
            toinen_siirto = self.tekoaly.anna_siirto()

            if self.pelimuoto == "c":
                self.tekoaly.aseta_siirto(ensimmainen_siirto)

        ekan_pisteet = self.tuomari.ekan_pisteet
        tokan_pisteet = self.tuomari.tokan_pisteet
        tasapelit = self.tuomari.tasapelit
        self.tuomari.kirjaa_siirto(ensimmainen_siirto, toinen_siirto)

        if self.tuomari.tasapelit > tasapelit:
            tulos = "Kierros päättyi tasapeliin."
        elif self.tuomari.ekan_pisteet > ekan_pisteet:
            tulos = "Pelaaja 1 voitti kierroksen!"
        elif self.tuomari.tokan_pisteet > tokan_pisteet:
            tulos = (
                "Pelaaja 2 voitti kierroksen!"
                if self.pelimuoto == "a"
                else "Tietokone voitti kierroksen!"
            )
        else:
            tulos = ""

        self.viimeisin_kierros = {
            "ensimmainen": ensimmainen_siirto,
            "toinen": toinen_siirto,
            "tulos": tulos,
        }


def nykyinen_peli():
    return pelit.get(session.get("peli_id"))


@app.get("/")
def index():
    return render_template(
        "index.html",
        peli=nykyinen_peli(),
        siirrot=SIIRROT,
        pelimuodot=PELIMUODOT,
    )


@app.post("/uusi-peli")
def uusi_peli():
    pelimuoto = request.form.get("pelimuoto")
    if pelimuoto not in PELIMUODOT:
        flash("Valitse pelimuoto ennen pelin aloittamista.")
        return redirect(url_for("index"))

    vanha_peli_id = session.get("peli_id")
    if vanha_peli_id:
        pelit.pop(vanha_peli_id, None)

    peli_id = uuid4().hex
    pelit[peli_id] = WebPeli(pelimuoto)
    session["peli_id"] = peli_id
    return redirect(url_for("index"))


@app.post("/siirto")
def siirto():
    peli = nykyinen_peli()
    if peli is None:
        flash("Aloita uusi peli ennen siirron tekemistä.")
        return redirect(url_for("index"))

    if peli.on_paattynyt:
        flash("Peli on jo päättynyt. Aloita uusi peli.")
        return redirect(url_for("index"))

    ensimmainen_siirto = request.form.get("ensimmainen_siirto")
    toinen_siirto = request.form.get("toinen_siirto")
    if ensimmainen_siirto not in SIIRROT or (
        peli.pelimuoto == "a" and toinen_siirto not in SIIRROT
    ):
        flash("Valitse kelvollinen siirto.")
        return redirect(url_for("index"))

    peli.pelaa_kierros(ensimmainen_siirto, toinen_siirto)
    return redirect(url_for("index"))


def main():
    portti = int(os.environ.get("PORT", "5001"))
    if sys.platform == "darwin" and portti == 5000:
        raise ValueError("Portti 5000 ei ole käytettävissä macOS:ssa.")

    app.run(port=portti)


if __name__ == "__main__":
    main()
