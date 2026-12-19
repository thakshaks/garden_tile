from unittest.mock import patch

from django.contrib.auth.models import User
from django.test import TestCase

from .models import Profile, Plant


class LocationTests(TestCase):
    def setUp(self):
        self.people = [Profile.objects.create(
            owner=User.objects.create_user(f"grower{i}"), name=f"person{i}", kind="personal")
            for i in range(4)]
        me = self.people[0]
        self.client.force_login(me.owner)
        session = self.client.session
        session["active"] = me.pk
        session.save()

    @patch("domain.location.discover")
    def test_threshold_and_privacy(self, discover):
        ids = [p.pk for p in self.people[1:]]
        for person in self.people:
            Plant.objects.create(owner=person, name="Basil")
        Plant.objects.create(owner=self.people[1], name="basil")
        Plant.objects.create(owner=self.people[1], name="Rare plant")
        for growers, expected in [(ids, ["basil"]), (ids[:2], [])]:
            discover.return_value = {"area": {"label": "Test"}, "growers": growers}
            result = self.client.get("/location/").json()
            self.assertEqual(result["trends"], expected)
            self.assertNotIn("growers", result)

    @patch("domain.location.discover")
    def test_profile_binding(self, discover):
        response = self.client.post("/location/", {"profile": self.people[2].pk, "action": "clear"})
        self.assertEqual(response.status_code, 403)
        self.client.logout()
        self.assertEqual(self.client.get("/location/").status_code, 401)
        discover.assert_not_called()

    @patch("domain.location.discover", side_effect=TimeoutError)
    def test_timeout(self, discover):
        self.assertEqual(self.client.get("/location/").status_code, 503)
