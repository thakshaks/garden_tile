from django.test import Client, TestCase


class Accounts(TestCase):
    password = "Garden-97-morning-cloud"

    def post(self, action, **data):
        return self.client.post(f"/auth/{action}/", data)

    def credentials(self, kind="personal", email="owner@example.org"):
        return dict(name="Garden", email=email, password=self.password, kind=kind)

    def test_portals(self):
        data = self.credentials()
        self.assertEqual(self.post("register", **data).status_code, 200)
        self.assertEqual(self.post("create", kind="personal", name="Again").status_code, 409)
        self.post("logout")
        self.assertEqual(self.post("login", **self.credentials("business")).status_code, 401)
        self.assertEqual(self.post("register", **data).status_code, 409)
        self.assertEqual(self.post("login", **data).status_code, 200)
        for kind in ("organisation", "business"):
            created = self.post("create", kind=kind, name=kind).json()
            self.post("logout")
            result = self.post("login", **self.credentials(kind)).json()
            self.assertEqual(result["active"], created["active"])

    def test_permissions(self):
        email = "staff@example.org"
        self.post("register", **self.credentials(email=email))
        staff = self.client
        self.client = Client()
        profile = self.post("register", **self.credentials("business")).json()["active"]
        switch = lambda: staff.post("/auth/switch/", {"id": profile})
        self.assertEqual(switch().status_code, 403)
        self.assertEqual(self.post("grant", id=profile, email=email).status_code, 200)
        self.assertEqual(switch().json()["active"], profile)
        self.assertEqual(staff.post("/auth/rename/", {"id": profile, "name": "X"}).status_code, 403)
        self.assertEqual(self.post("revoke", id=profile, email=email).status_code, 200)
        self.assertIsNone(staff.get("/auth/session/").json()["active"])
        self.assertEqual(switch().status_code, 403)

    def test_csrf_and_logout(self):
        self.client = Client(enforce_csrf_checks=True)
        self.assertEqual(self.post("register", **self.credentials()).status_code, 403)
        token = self.client.get("/auth/session/").json()["csrf"]
        result = self.post("register", csrfmiddlewaretoken=token, **self.credentials()).json()
        self.post("logout", csrfmiddlewaretoken=result["csrf"])
        self.assertFalse(self.client.get("/auth/session/").json()["profiles"])
