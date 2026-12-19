import json
from datetime import timedelta
from unittest.mock import patch
from django.test import TestCase
from django.utils.timezone import now
from .models import Event


@patch.dict("os.environ", EVENTS_KEY="test")
class EventTests(TestCase):
    def setUp(self):
        self.fields = dict(title="Garden day", theme="Leaf", category="Fair", venue="Park",
                           start=(now()+timedelta(days=1)).isoformat(),
                           end=(now()+timedelta(days=2)).isoformat())

    def send(self, action="read", person=1, kind="personal", joined=True, **fields):
        data = dict(id=person, name=f"Guest {person}", kind=kind, action=action,
                    target=Event.objects.values_list("pk", flat=True).first(),
                    fields={**self.fields, **fields}, groups=["7"],
                    members={"7":[1, 2]} if joined else {})
        return self.client.post("/internal/calendar/", json.dumps(data),
                                content_type="application/json", HTTP_X_EVENTS_KEY="test")

    @patch("domain.calendar_api.urlopen")
    def test_private(self, remote):
        self.assertEqual(self.send("create", joined=False).status_code, 403)
        self.assertEqual(self.send("create", category="Competition").status_code, 403)
        self.assertEqual(self.send("create", lat=18, lon=72).status_code, 200)
        self.assertIsNone(Event.objects.get().lat)
        self.assertFalse(self.send(person=2, joined=False).json()["events"])
        self.assertEqual(self.send("join", 2, joined=False).status_code, 404)
        self.assertEqual(self.send("forward", 2, group="7").status_code, 403)
        self.assertEqual(self.send("edit", 2).status_code, 403)
        self.assertEqual(self.send("cancel", 2).status_code, 403)
        self.send("cancel")
        remote.assert_not_called()

    def test_roster_for_host_only(self):
        self.send("create")
        self.send("join", 2)
        for i in range(3, 23):
            Event.objects.get().guests.create(person=i, name=f"Guest {i}")
        guest = self.send(person=2).json()["events"][0]
        self.assertEqual(guest["count"], 21)
        self.assertTrue(guest["attending"])
        self.assertEqual(guest["guests"], [])
        host = self.send().json()["events"][0]
        self.assertFalse(host["attending"])
        self.assertEqual(len(host["guests"]), 21)
        self.assertIn("Guest 2", host["guests"])

    def test_registration(self):
        self.send("create")
        for _ in range(2):
            self.assertEqual(self.send("join", 2).status_code, 200)
        self.assertEqual(self.send().json()["events"][0]["guests"], ["Guest 2"])
        self.assertEqual(self.send(person=2).json()["events"][0]["guests"], [])
        self.send("withdraw", 2)
        self.assertEqual(self.send().json()["events"][0]["count"], 0)
        self.send("edit", title="New title")
        self.assertEqual(Event.objects.get().title, "New title")

    @patch("domain.calendar_api.sync")
    def test_public(self, sync):
        self.assertEqual(self.send("create", kind="organisation", category="Competition").status_code, 200)
        self.assertEqual(self.send("forward", 2, group="8").status_code, 403)
        self.assertEqual(self.send("forward", 2, group="7").status_code, 200)
        self.assertTrue(self.send(person=3, joined=False).json()["events"][0]["public"])
        self.assertEqual(self.send(person=2).json()["events"][0]["groups"], ["7"])
        self.send("cancel", kind="organisation")
        self.assertEqual(sync.call_count, 2)
        self.assertFalse(Event.objects.exists())

    def test_invalid(self):
        self.assertEqual(self.client.post("/internal/calendar/").status_code, 403)
        self.assertEqual(self.send("create", kind="business").status_code, 403)
        self.assertEqual(self.send("create", end=now().isoformat()).status_code, 400)

    @patch("domain.calendar_api.sync", side_effect=TimeoutError)
    def test_failed_map_sync(self, sync):
        self.assertEqual(self.send("create", kind="organisation").status_code, 503)
        self.assertFalse(Event.objects.exists())
