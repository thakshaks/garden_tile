from unittest import TestCase
from unittest.mock import patch

from main import Preferences, recommend
from engine import suggest


class Recommendations(TestCase):
    def test_season(self):
        self.assertEqual(suggest("Outdoor", "sun", "auto", 48, [], month=1)["band"], "cool")
        self.assertEqual(suggest("Outdoor", "sun", "auto", -48, [], month=1)["band"], "warm")
        self.assertIsNone(suggest("Outdoor", "sun", "auto", None, [])["band"])

    def test_neighbours(self):
        results = suggest("Balcony", "sun", "warm", None, ["Tomato"])["suggestions"]
        self.assertEqual(results[0]["name"], "Cherry tomato")
        self.assertIn("Popular nearby", results[0]["reasons"])
        self.assertTrue(all(row["care"] for row in results))

    def test_constraints(self):
        for row in suggest("Outdoor", "partial", "cool", None, ["basil"])["suggestions"]:
            self.assertIn("Part sun", row["reasons"])
            self.assertNotEqual(row["name"], "Basil")
        self.assertFalse(suggest("Outdoor", "sun", "auto", 35, [], (-1, 12))["suggestions"])

    @patch("main.weather", side_effect=TimeoutError)
    def test_outage(self, weather):
        pref = Preferences(space="Outdoor", light="sun", climate="auto", latitude=18, longitude=73)
        result = recommend(pref)
        self.assertTrue(result["warnings"])
        self.assertTrue(result["suggestions"])

    @patch("main.weather")
    def test_no_forecast_without_consent(self, weather):
        recommend(Preferences(space="Balcony", light="sun", climate="auto", latitude=18))
        result = recommend(Preferences(space="Indoor", light="indirect", climate="auto"))
        self.assertTrue(result["suggestions"])
        weather.assert_not_called()
