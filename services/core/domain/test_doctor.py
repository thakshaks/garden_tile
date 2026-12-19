import base64
import tempfile
from io import BytesIO
from unittest.mock import patch

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from PIL import Image

from . import test_garden
from .models import Journal


class DoctorTests(TestCase):
    setUp = test_garden.GardenTests.setUp
    send = test_garden.GardenTests.send
    run_action = test_garden.GardenTests.run_action

    def review(self, who="founder", **fields):
        client = self.clients[who]
        source = BytesIO()
        Image.new("RGB", (8,8)).save(source, "PNG")
        return client.post("/doctor/", dict({"profile":client.session["active"], "plant":self.plant,
            "consent":"yes", "day":"2026-12-19", "symptoms":"Test",
            "photo":SimpleUploadedFile("test.png",source.getvalue())}, **fields))

    @patch("domain.doctor.invoke")
    def test_privacy(self, invoke):
        self.assertEqual(self.review("guest").status_code, 404)
        self.assertEqual(self.review("shop").status_code, 403)
        self.assertEqual(self.review(consent="").status_code, 403)
        self.assertEqual(self.review(photo=SimpleUploadedFile("bad.jpg",b"bad")).status_code, 400)
        invoke.assert_not_called()

    @patch("domain.doctor.invoke")
    def test_opt_in(self, invoke):
        invoke.return_value = {"status":"uncertain","model":"fixture"}
        with tempfile.TemporaryDirectory() as root, override_settings(MEDIA_ROOT=root):
            self.assertFalse(self.review().json()["saved"])
            self.assertFalse(Journal.objects.exists())
            self.assertTrue(self.review(save="yes").json()["saved"])
            payload = invoke.call_args.args[0]
            self.assertEqual(set(payload), {"image","plant","symptoms"})
            self.assertTrue(base64.b64decode(payload["image"]).startswith(b"\xff\xd8"))
            entry = Journal.objects.get()
            self.assertEqual(entry.assessment, invoke.return_value)
            self.assertEqual(self.clients["guest"].get(f"/garden/{entry.pk}/photo/").status_code,404)
            self.assertEqual(self.clients["founder"].get("/garden/").json()["plants"][0]
                             ["entries"][0]["assessment"], invoke.return_value)

    @patch("domain.doctor.invoke", side_effect=TimeoutError)
    def test_timeout(self, invoke):
        self.assertEqual(self.review(save="yes").status_code,503)
        self.assertFalse(Journal.objects.exists())
