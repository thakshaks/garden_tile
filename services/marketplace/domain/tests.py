import json
from unittest.mock import patch

from django.test import TestCase

from .models import Listing, Store


@patch.dict("os.environ", MARKET_KEY="test")
class MarketTests(TestCase):
    def send(self, action="read", actor=1, target=0, business=False, members=None,
             groups=None, image="", **fields):
        payload = dict(id=actor, name="Seller", kind="business" if business else "personal",
                       members=members or {}, action=action, target=target,
                       fields=fields, groups=groups or [], image=image)
        return self.client.post("/internal/catalogue/", json.dumps(payload),
                                content_type="application/json", HTTP_X_MARKET_KEY="test")

    def setUp(self):
        self.product = dict(name="Tomato", price="10", unit="kg", contact="test@example.invalid",
                            available="on")
        self.shop = dict(name="Green", kind="nursery", address="123", contact="shop@example.invalid",
                         lat="12", lon="77", active="on")

    def test_catalogue_flags_photos_and_checks_exact_group(self):
        members = {"7": [1, 2], "8": [1, 2]}
        for group, image in [("7", "YWJj"), ("8", "")]:
            self.send("create", members=members, groups=[group], image=image, **self.product)
        Listing.objects.create(seller=1, produce=True, groups=["7"], name="Mint",
                               unit="pot", price=10)
        rows = self.send("read", actor=2, members={"7": [1, 2]}).json()["items"]
        self.assertCountEqual([(r["name"], r["photo"]) for r in rows],
                              [("Tomato", True), ("Mint", False)])

    def test_produce_membership(self):
        self.assertEqual(self.send("create", **self.product).status_code, 403)
        both = {"7": [1, 2]}
        self.assertEqual(self.send("create", members=both, groups=["7"], image="YWJj",
                                   **self.product).status_code, 200)
        pk = Listing.objects.get().pk
        for members in ({}, {"7": [2]}, {"8": [1, 2]}):
            self.assertEqual(self.send(actor=2, members=members).json()["items"], [])
            self.assertEqual(self.send("photo", 2, pk, members=members).status_code, 404)
        self.assertEqual(self.send("photo", 2, pk, members=both).content, b"abc")
        self.assertEqual(self.send("delete", 2, pk, members=both).status_code, 403)
        self.assertEqual(self.send("delete", target=pk).status_code, 200)

    @patch("domain.catalogue.sync")
    def test_business(self, sync):
        self.assertEqual(self.send("store", **self.shop).status_code, 403)
        self.assertEqual(self.send("store", business=True, **self.shop).status_code, 200)
        self.assertEqual(self.send("create", business=True, **self.product).status_code, 200)
        pk = Listing.objects.get().pk
        self.assertEqual(self.send("edit", 2, pk, True, **self.product).status_code, 403)
        self.product.update(price="25", available="")
        self.send("edit", 1, pk, True, **self.product)
        row = self.send(actor=2).json()["items"][0]
        self.assertEqual(row["price"], "25.00")
        self.assertFalse(row["available"])
        self.assertEqual(row["contact"], self.shop["contact"])
        self.shop["active"] = ""
        self.send("store", business=True, **self.shop)
        self.assertFalse(self.send(actor=2).json()["items"])
        self.assertFalse(self.send(actor=2).json()["stores"])
        self.assertEqual(sync.call_count, 2)

    @patch("domain.catalogue.sync", side_effect=TimeoutError)
    def test_unavailable_location(self, sync):
        self.assertEqual(self.send("store", business=True, **self.shop).status_code, 503)
        self.assertFalse(Store.objects.exists())

    def test_validation(self):
        self.assertEqual(self.client.post("/internal/catalogue/").status_code, 403)
        self.product["price"] = "-1"
        self.assertEqual(self.send("create", members={"7":[1]}, groups=["7"],
                                   **self.product).status_code, 400)
