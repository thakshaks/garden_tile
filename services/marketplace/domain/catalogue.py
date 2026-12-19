import base64
import json
import os
import secrets
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from django import forms
from django.db import transaction
from django.db.models import Q
from django.http import HttpResponse, JsonResponse
from django.views.decorators.http import require_POST

from .models import Listing, Store


class StoreForm(forms.ModelForm):
    lat = forms.FloatField(min_value=-90, max_value=90)
    lon = forms.FloatField(min_value=-180, max_value=180)

    class Meta:
        model = Store
        fields = ["name", "kind", "address", "contact", "lat", "lon", "active"]


class ListingForm(forms.ModelForm):
    price = forms.DecimalField(min_value=0, max_digits=10, decimal_places=2)

    class Meta:
        model = Listing
        fields = ["name", "price", "unit", "description", "contact", "available"]


def sync(store):
    data = dict(action="store", profile=store.pk, name=store.name, kind=store.kind,
                lat=store.lat, lon=store.lon, active="yes" if store.active else "no")
    request = Request("http://location:8000/internal/discover/", data=urlencode(data).encode(),
                      headers={"X-Location-Key": os.environ["LOCATION_KEY"]})
    with urlopen(request, timeout=5) as response:
        response.read()


def fail(message, status=400):
    return JsonResponse({"error": message}, status=status)


def visible(item, actor):
    if item.seller == actor["id"]:
        return True
    if not item.produce:
        return Store.objects.filter(pk=item.seller, active=True).exists()
    return any(item.seller in actor["members"].get(g, []) for g in item.groups)


def catalogue(actor):
    stores = {s["seller"]: s for s in Store.objects.filter(
        Q(active=True) | Q(seller=actor["id"])).values()}
    # Restrict candidates first. The exact group check below still applies.
    sellers = {actor["id"]}
    for group in actor["members"].values():
        sellers.update(group)
    listings = Listing.objects.filter(
        Q(produce=False, seller__in=stores.keys()) | Q(produce=True, seller__in=sellers)
    ).defer("photo").annotate(has_photo=~Q(photo=b"")).order_by("-updated")
    items = []
    for item in listings:
        own = item.seller == actor["id"]
        if item.produce:
            if not visible(item, actor):
                continue
        elif item.seller not in stores:
            continue
        items.append(dict(id=item.pk, own=own, name=item.name, price=item.price, unit=item.unit,
                          description=item.description, available=item.available,
                          seller=None if item.produce else item.seller,
                          sellerName=item.seller_name if item.produce else stores[item.seller]["name"],
                          contact=item.contact if item.produce else stores[item.seller]["contact"],
                          photo=item.has_photo,
                          groups=[g for g in item.groups if g in actor["members"]]))
    return JsonResponse({"stores": list(stores.values()), "items": items})


@require_POST
@transaction.atomic
def market(request):
    if not secrets.compare_digest(request.headers.get("X-Market-Key", ""), os.environ["MARKET_KEY"]):
        return fail("Forbidden", 403)
    actor = json.loads(request.body)
    data = actor["fields"]
    seller = actor["id"]
    personal = actor["kind"] == "personal"
    action = actor["action"]
    if action == "read":
        return catalogue(actor)
    if action == "store":
        if actor["kind"] != "business":
            return fail("Use a business profile to register a store.", 403)
        store = Store.objects.select_for_update().filter(pk=seller).first() or Store(seller=seller)
        form = StoreForm(data, instance=store)
        if not form.is_valid():
            return fail(str(form.errors.as_text()))
        store = form.save()
        try:
            sync(store)
        except OSError:
            transaction.set_rollback(True)
            return fail("Location unavailable. Please retry saving the store.", 503)
        return JsonResponse({"ok": True})
    if action == "create":
        item = Listing(seller=seller, produce=personal)
    else:
        item = Listing.objects.select_for_update().filter(pk=actor["target"]).first()
        if not item or not visible(item, actor):
            return fail("Listing unavailable.", 404)
        if action == "photo" and item.photo:
            return HttpResponse(bytes(item.photo), content_type="image/jpeg")
        if item.seller != seller:
            return fail("Only the seller can manage this listing.", 403)
        if action == "delete":
            item.delete()
            return JsonResponse({"ok": True})
        if action != "edit":
            return fail("Invalid listing action.")
    if not personal and not Store.objects.filter(pk=seller).exists():
        return fail("Register your store first.")
    form = ListingForm(data, instance=item)
    if not form.is_valid():
        return fail(str(form.errors.as_text()))
    if personal:
        selected = set(actor["groups"])
        if not selected or not selected.issubset(actor["members"]):
            return fail("Choose at least one group you belong to.", 403)
        if not item.contact:
            return fail("Provide a contact for buyers.")
        item.groups = sorted(selected)
    item.seller_name = actor["name"]
    if actor.get("image"):
        item.photo = base64.b64decode(actor["image"])
    form.save()
    return JsonResponse({"ok": True})
