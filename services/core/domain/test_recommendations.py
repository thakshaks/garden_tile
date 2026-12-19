import json
from unittest.mock import patch

from django.test import TestCase
from . import test_location


class SuggestionAccess(TestCase):
    setUp = test_location.LocationTests.setUp

    @patch("domain.recommendations.urlopen")
    @patch("domain.recommendations.discover")
    def test_minimal_payload(self, discover, send):
        discover.return_value = {"area": {"label": "Test", "lat": 18, "lon": 73}, "growers": []}
        send.return_value.__enter__.return_value.read.return_value = b'{"suggestions":[]}'
        data = dict(profile=self.people[0].pk, area="yes", light="sun", space="Outdoor")
        self.assertEqual(self.client.post("/recommendations/", data).status_code, 200)
        payload = json.loads(send.call_args.args[0].data)
        self.assertEqual(set(payload), {"latitude", "space", "light", "climate", "trends"})
        self.client.post("/recommendations/", dict(data, weather="yes"))
        self.assertEqual(json.loads(send.call_args.args[0].data)["longitude"], 73)

    @patch("domain.recommendations.discover")
    @patch("domain.recommendations.urlopen", side_effect=TimeoutError)
    def test_no_location_and_failure(self, send, discover):
        data = dict(profile=self.people[0].pk, space="Indoor")
        self.assertEqual(self.client.post("/recommendations/", data).status_code, 503)
        discover.assert_not_called()

    def test_profile(self):
        path = "/recommendations/"
        self.assertEqual(self.client.post(path, {"profile": self.people[1].pk}).status_code, 403)
        self.client.logout()
        self.assertEqual(self.client.post(path).status_code, 401)
