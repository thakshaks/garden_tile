from django.contrib.auth.models import User
from django.test import Client, TestCase
from .models import Profile, Community, Membership


class CommunityTests(TestCase):
    def setUp(self):
        self.clients = {}
        for name, kind in (("founder", "personal"), ("guest", "personal"),
                           ("shop", "business"), ("ngo", "organisation")):
            user = User.objects.create_user(name+"@example.org")
            profile = Profile.objects.create(owner=user, kind=kind, name=name)
            client = Client()
            client.force_login(user)
            session = client.session
            session["active"] = profile.pk
            session.save()
            self.clients[name] = client
        self.group = self.run_action("founder", "create", name="Roses").json()["groups"][0]["id"]
        self.guest = self.clients["guest"].session["active"]

    def run_action(self, who, action, **kwargs):
        client = self.clients[who]
        return client.post("/community/", dict(profile=client.session["active"],
                                               action=action, **kwargs))

    def invite(self):
        return self.run_action("founder", "invite", group=self.group, email="guest@example.org")

    def test_invitation(self):
        self.assertEqual(self.invite().status_code, 200)
        self.assertEqual(self.invite().status_code, 409)
        state = self.clients["guest"].get("/community/").json()
        self.assertFalse(state["groups"])
        self.assertNotIn("members", state["invites"][0])
        self.run_action("guest", "decline", group=self.group)
        self.assertEqual(self.run_action("guest", "accept", group=self.group).status_code, 403)
        self.invite()
        self.run_action("guest", "accept", group=self.group)
        self.assertEqual(self.run_action("guest", "delete", group=self.group).status_code, 403)
        self.run_action("founder", "admin", group=self.group, target=self.guest)
        self.assertEqual(self.run_action("guest", "remove", group=self.group,
                         target=self.clients["founder"].session["active"]).status_code, 403)
        self.run_action("founder", "contributor", group=self.group, target=self.guest)
        self.assertEqual(self.run_action("guest", "invite", group=self.group).status_code, 403)
        self.run_action("founder", "remove", group=self.group, target=self.guest)
        self.assertFalse(self.clients["guest"].get("/community/").json()["groups"])

    def test_admin_scope_and_delete(self):
        self.invite()
        self.run_action("guest", "accept", group=self.group)
        self.run_action("founder", "admin", group=self.group, target=self.guest)
        other = self.run_action("founder", "create", name="A").json()["groups"][0]["id"]
        self.assertEqual(self.run_action("guest", "delete", group=other).status_code, 403)
        self.assertEqual(self.run_action("guest", "delete", group=self.group).status_code, 200)
        self.assertFalse(Community.objects.filter(pk=self.group).exists())
        self.assertFalse(Membership.objects.filter(group_id=self.group).exists())

    def test_follow_is_separate(self):
        for who in ("shop", "ngo"):
            self.assertEqual(self.run_action(who, "create", name="X").status_code, 403)
        org = self.clients["ngo"].session["active"]
        for action, count in (("follow", 1), ("follow", 1), ("unfollow", 0)):
            state = self.run_action("guest", action, target=org).json()
            self.assertFalse(state["groups"])
            self.assertEqual(self.clients["ngo"].get("/community/").json()["followers"], count)
        self.assertEqual(self.run_action("guest", "follow", target=self.guest).status_code, 404)
        self.assertEqual(Client().get("/community/").status_code, 401)
