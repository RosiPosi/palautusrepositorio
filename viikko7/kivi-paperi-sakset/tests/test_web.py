import sys
import unittest
from pathlib import Path
from unittest.mock import patch


sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from web import WebPeli, app, main, pelit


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

    def test_game_mode_can_be_changed_after_starting_a_game(self):
        self.client.post("/uusi-peli", data={"pelimuoto": "a"})
        self.client.post(
            "/siirto",
            data={"ensimmainen_siirto": "k", "toinen_siirto": "s"},
        )

        response = self.client.get("/")
        self.assertIn(b'<select id="pelimuoto" name="pelimuoto">', response.data)
        self.assertIn(b'<option value="a" selected>', response.data)
        self.assertIn(b'<option value="b"', response.data)

        response = self.client.post(
            "/uusi-peli",
            data={"pelimuoto": "b"},
            follow_redirects=True,
        )

        self.assertEqual(response.status_code, 200)
        peli = next(iter(pelit.values()))
        self.assertEqual(peli.pelimuoto, "b")
        self.assertEqual(peli.tuomari.ekan_pisteet, 0)
        self.assertEqual(peli.tuomari.tokan_pisteet, 0)
        self.assertIsNone(peli.viimeisin_kierros)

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

    def test_game_requires_three_wins_and_a_two_win_lead(self):
        peli = WebPeli("a")
        for ensimmainen, toinen in (
            ("k", "s"),
            ("p", "k"),
            ("s", "k"),
            ("p", "s"),
            ("k", "s"),
        ):
            peli.pelaa_kierros(ensimmainen, toinen)

        self.assertEqual((peli.tuomari.ekan_pisteet, peli.tuomari.tokan_pisteet), (3, 2))
        self.assertFalse(peli.on_paattynyt)

        peli.pelaa_kierros("k", "s")

        self.assertTrue(peli.on_paattynyt)
        self.assertEqual(peli.voittaja, "Pelaaja 1")
        with self.assertRaisesRegex(ValueError, "Peli on jo päättynyt"):
            peli.pelaa_kierros("k", "s")

    def test_finished_game_does_not_accept_more_moves(self):
        self.client.post("/uusi-peli", data={"pelimuoto": "a"})
        for _ in range(3):
            self.client.post(
                "/siirto",
                data={"ensimmainen_siirto": "k", "toinen_siirto": "s"},
            )

        response = self.client.post(
            "/siirto",
            data={"ensimmainen_siirto": "k", "toinen_siirto": "s"},
            follow_redirects=True,
        )

        self.assertIn("Peli päättyi".encode(), response.data)
        self.assertIn("Pelaaja 1 voitti pelin!".encode(), response.data)
        self.assertIn("Peli on jo päättynyt.".encode(), response.data)
        self.assertNotIn("Pelaa kierros".encode(), response.data)

    def test_player_two_can_win_and_finish_the_game(self):
        self.client.post("/uusi-peli", data={"pelimuoto": "a"})
        for _ in range(3):
            response = self.client.post(
                "/siirto",
                data={"ensimmainen_siirto": "s", "toinen_siirto": "k"},
                follow_redirects=True,
            )

        self.assertIn("Pelaaja 2 voitti pelin!".encode(), response.data)
        self.assertNotIn("Pelaa kierros".encode(), response.data)

    def test_ai_can_win_and_finish_the_game(self):
        self.client.post("/uusi-peli", data={"pelimuoto": "b"})
        for ensimmainen_siirto in ("k", "p", "s"):
            response = self.client.post(
                "/siirto",
                data={"ensimmainen_siirto": ensimmainen_siirto},
                follow_redirects=True,
            )

        self.assertIn("Tietokone voitti pelin!".encode(), response.data)
        self.assertNotIn("Pelaa kierros".encode(), response.data)

    def test_mac_port_5000_is_rejected(self):
        with patch("web.sys.platform", "darwin"), patch.dict("web.os.environ", {"PORT": "5000"}):
            with self.assertRaisesRegex(ValueError, "Portti 5000"):
                main()


if __name__ == "__main__":
    unittest.main()
