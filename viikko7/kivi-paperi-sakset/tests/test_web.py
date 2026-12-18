import sys
import unittest
from pathlib import Path
from unittest.mock import patch


sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from web import app, main, pelit


class WebPeliTest(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()
        pelit.clear()

    def test_home_displays_game_selection(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn("Aloita uusi peli".encode(), response.data)

    def test_player_game_uses_existing_judge_to_score_round(self):
        self.client.post("/uusi-peli", data={"pelimuoto": "a"})
        response = self.client.post(
            "/siirto",
            data={"ensimmainen_siirto": "k", "toinen_siirto": "s"},
            follow_redirects=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn("Pelaaja 1 voitti kierroksen!".encode(), response.data)
        peli = next(iter(pelit.values()))
        self.assertEqual(peli.tuomari.ekan_pisteet, 1)

    def test_ai_game_uses_existing_ai_and_rejects_invalid_moves(self):
        self.client.post("/uusi-peli", data={"pelimuoto": "b"})
        response = self.client.post(
            "/siirto",
            data={"ensimmainen_siirto": "not-a-move"},
            follow_redirects=True,
        )

        self.assertIn("Valitse kelvollinen siirto.".encode(), response.data)
        peli = next(iter(pelit.values()))
        self.assertEqual(peli.tuomari.ekan_pisteet, 0)

        response = self.client.post(
            "/siirto",
            data={"ensimmainen_siirto": "k"},
            follow_redirects=True,
        )
        self.assertIn("Tietokone voitti kierroksen!".encode(), response.data)

    def test_improved_ai_game_uses_existing_ai_and_judge(self):
        self.client.post("/uusi-peli", data={"pelimuoto": "c"})
        response = self.client.post(
            "/siirto",
            data={"ensimmainen_siirto": "k"},
            follow_redirects=True,
        )

        self.assertIn("Kierros päättyi tasapeliin.".encode(), response.data)
        peli = next(iter(pelit.values()))
        self.assertEqual(peli.tuomari.tasapelit, 1)

    def test_mac_port_5000_is_rejected(self):
        with patch("web.sys.platform", "darwin"), patch.dict("web.os.environ", {"PORT": "5000"}):
            with self.assertRaisesRegex(ValueError, "Portti 5000"):
                main()


if __name__ == "__main__":
    unittest.main()
