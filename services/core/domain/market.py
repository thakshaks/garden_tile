import base64
import json
import os
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from django.http import HttpResponse, JsonResponse
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_http_methods
from PIL import Image

from .community import number
from .location import discover
from .models import Membership
from .posts import prepare
from .views import available, error


@never_cache
@require_http_methods(["GET", "POST"])
def market(request, photo_id=None):
    if not request.user.is_authenticated:
        return error("Sign in first.", 401)
    profile = available(request.user).filter(pk=request.session.get("active")).first()
    if not profile or profile.kind not in ("business", "personal"):
        return error("Select a business or personal profile.", 403)
    data = request.POST
    action = "photo" if photo_id else "read"
    if request.method == "POST":
        action = data.get("action")
        if data.get("profile") != str(profile.pk) or action not in ("create", "edit", "delete", "store"):
            return error("Refresh your active profile.", 403)
    active = Membership.objects.filter(role__in=["admin", "contributor"])
    groups = dict(active.filter(person=profile).values_list("group_id", "group__name"))
    members = {str(g): [] for g in groups}
    for group, person in active.filter(group_id__in=groups.keys()).values_list("group_id", "person_id"):
        members[str(group)].append(person)
    payload = dict(action=action, id=profile.pk, name=profile.name, kind=profile.kind,
                   members=members, fields=data.dict(), groups=data.getlist("groups"),
                   target=photo_id or number(data.get("id", "")))
    if request.FILES.get("photo"):
        try:
            payload["image"] = base64.b64encode(prepare(request.FILES["photo"]).read()).decode()
        except (ValueError, OSError, Image.DecompressionBombError, SyntaxError):
            return error("Choose a JPEG, PNG or WebP under 5 MB and 16 megapixels.")
    req = Request("http://marketplace:8000/internal/catalogue/", data=json.dumps(payload).encode(),
                  headers={"Content-Type": "application/json", "X-Market-Key": os.environ["MARKET_KEY"]})
    try:
        with urlopen(req, timeout=10) as response:
            if photo_id:
                return HttpResponse(response.read(), content_type="image/jpeg")
            result = json.load(response)
    except HTTPError as exc:
        if exc.headers.get_content_type() == "application/json":
            return error(json.load(exc)["error"], exc.code)
        return error("Marketplace unavailable.", 503)
    except (OSError, ValueError):
        return error("Marketplace unavailable.", 503)
    if action == "read":
        result["groups"] = groups
        nearby = {}
        if profile.kind == "personal" and result["stores"]:
            try:
                area = discover({"action": "read", "profile": profile.pk})
                nearby = {place["source"]: place["km"] for place in area.get("places", [])}
            except (OSError, ValueError):
                result["locationError"] = True
        for store in result["stores"]:
            store["km"] = nearby.get("market-" + str(store["seller"]))
        result["stores"].sort(key=lambda s: (s["km"] is None, s["km"] or 0, s["name"]))
    return JsonResponse(result)
