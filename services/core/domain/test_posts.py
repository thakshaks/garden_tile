import tempfile
from io import BytesIO

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from PIL import Image

from .models import Membership, Post
from .test_community import CommunityTests as Fixture


class Posts(TestCase):
    setUp = Fixture.setUp
    run_action = Fixture.run_action

    def send(self, who="founder", action="publish", **fields):
        client = self.clients[who]
        payload = dict(profile=client.session["active"], action=action, kind="blog",
                       title="Basil", body="Growing basil", audience="public")
        return client.post("/posts/", {**payload, **fields})

    def read(self, who="guest", **params):
        return self.clients[who].get("/posts/", params).json()["posts"]

    def test_draft_and_publish(self):
        pk = self.send(action="draft", body="").json()["id"]
        self.assertFalse(self.read(tab="link", id=pk))
        self.assertEqual(self.read("founder", tab="drafts")[0]["id"], pk)
        self.send(id=pk)
        self.assertEqual(self.send("guest", "delete", id=pk).status_code, 403)
        self.assertEqual(self.send("guest", id=pk).status_code, 403)
        self.send("guest", "like", id=pk)
        self.send("guest", "like", id=pk)
        self.send("guest", "save", id=pk)
        self.assertEqual(self.read(tab="saved")[0]["likes"], 1)
        self.send("guest", "unsave", id=pk)
        self.assertFalse(self.read(tab="saved"))
        self.send(id=pk, title="New")
        self.assertEqual(self.read()[0]["title"], "New")
        self.send(action="delete", id=pk)
        self.assertFalse(Post.objects.filter(pk=pk).exists())

    def test_forward(self):
        pk = self.send("ngo").json()["id"]
        self.assertEqual(self.send("ngo", audience="groups", groups=[self.group]).status_code, 403)
        self.assertEqual(self.send("shop").status_code, 403)
        self.assertEqual(self.send("guest", "forward", id=pk, group=self.group).status_code, 403)
        self.send(action="forward", id=pk, group=self.group)
        self.assertEqual(self.read("founder", tab="group", group=self.group)[0]["id"], pk)

    def test_private_photo(self):
        with tempfile.TemporaryDirectory() as media, override_settings(MEDIA_ROOT=media):
            stream = BytesIO()
            Image.new("RGB", (8, 8)).save(stream, "PNG")
            self.assertEqual(self.send(kind="photo", photo=SimpleUploadedFile("x.png", b"bad")).status_code, 400)
            other = self.run_action("founder", "create", name="A").json()["groups"][0]["id"]
            pk = self.send(kind="photo", audience="groups", groups=[other, self.group],
                           photo=SimpleUploadedFile("b.png", stream.getvalue())).json()["id"]
            path = f"/posts/{pk}/photo/"
            guest = self.clients["guest"]
            self.assertEqual(guest.get(path).status_code, 404)
            membership = Membership.objects.create(group_id=self.group, person_id=self.guest, role="contributor")
            self.assertEqual(self.read()[0]["groups"], [self.group])
            response = guest.get(path)
            self.assertEqual(response.status_code, 200)
            self.assertTrue(b"".join(response.streaming_content).startswith(b"\xff\xd8"))
            self.send("guest", "save", id=pk)
            self.assertEqual(self.send("guest", "forward", id=pk, group=self.group).status_code, 403)
            membership.delete()
            self.assertFalse(self.read(tab="saved"))
            self.assertEqual(guest.get(path).status_code, 404)
