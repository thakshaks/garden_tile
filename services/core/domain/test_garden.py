import tempfile
from datetime import timedelta
from io import BytesIO

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import Client, TestCase, override_settings
from django.utils.timezone import now
from PIL import Image

from . import test_community
from .models import Journal, Plant, Reminder


class GardenTests(TestCase):
    run_action = test_community.CommunityTests.run_action

    def setUp(self):
        test_community.CommunityTests.setUp(self)
        self.plant = self.send("add", name="Basil").json()["plants"][0]["id"]

    def send(self, action, who="founder", **fields):
        client = self.clients[who]
        return client.post("/garden/", {"action": action, "profile": client.session["active"],
                                         "plant": getattr(self, "plant", 0), **fields})

    def test_private(self):
        self.assertEqual(Client().get("/garden/").status_code, 401)
        for who in ("shop", "ngo"):
            self.assertEqual(self.clients[who].get("/garden/").status_code, 403)
        self.assertFalse(self.clients["guest"].get("/garden/").json()["plants"])
        for action in ("edit", "entry", "schedule", "remove"):
            self.assertEqual(self.send(action, "guest").status_code, 404)
        self.assertEqual(self.send("edit", name="Mint").json()["plants"][0]["name"], "Mint")
        self.assertEqual(self.send("edit", name="").status_code, 400)
        self.send("remove")
        self.assertFalse(Plant.objects.filter(pk=self.plant).exists())

    def test_journal(self):
        with tempfile.TemporaryDirectory() as media, override_settings(MEDIA_ROOT=media):
            image = BytesIO()
            Image.new("RGB", (5, 5)).save(image, "PNG")
            self.send("entry", day="2026-06-04", note="Bloom")
            self.assertEqual(self.send("entry", day="2026-06-01").status_code, 400)
            result = self.send("entry", day="2026-06-01",
                               photo=SimpleUploadedFile("x.png", image.getvalue()))
            entries = result.json()["plants"][0]["entries"]
            self.assertEqual([e["day"] for e in entries], ["2026-06-04", "2026-06-01"])
            pk = entries[1]["id"]
            path = f"/garden/{pk}/photo/"
            self.assertEqual(self.clients["guest"].get(path).status_code, 404)
            self.assertTrue(b"".join(self.clients["founder"].get(path).streaming_content))
            self.assertEqual(self.send("erase", "guest", id=pk).status_code, 404)
            with self.captureOnCommitCallbacks(execute=True):
                self.send("erase", id=pk)
            self.assertEqual(self.clients["founder"].get(path).status_code, 404)

    def test_repeat(self):
        due = (now()-timedelta(days=5)).isoformat()
        response = self.send("schedule", task="Water", interval=2, due=due)
        r = response.json()["plants"][0]["reminders"][0]
        fields = dict(id=r["id"], due=r["due"], day="2026-06-04")
        self.assertEqual(self.send("done", **fields).status_code, 200)
        self.assertEqual(self.send("done", **fields).status_code, 409)
        self.assertGreater(Reminder.objects.get(pk=r["id"]).due, now())
        self.assertEqual(Journal.objects.filter(plant_id=self.plant).count(), 1)
        self.send("reschedule", id=r["id"], due=due, task="Prune", interval=0)
        self.send("done", **fields)
        self.assertFalse(Reminder.objects.filter(plant_id=self.plant).exists())
        self.assertEqual(self.send("schedule", task="Water", interval=-1, due=due).status_code, 400)
