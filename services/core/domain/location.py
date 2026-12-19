import json
import os
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from django.db.models import Count
from django.db.models.functions import Lower, Trim
from django.http import JsonResponse
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_http_methods

from .models import Plant, Profile
from .views import error


def trends(growers):
    rows = Plant.objects.filter(owner_id__in=growers, owner__kind="personal").annotate(
        species=Lower(Trim("name"))).values("species").annotate(
        total=Count("owner_id", distinct=True)).filter(total__gte=3).order_by("-total", "species")
    return [row["species"] for row in rows[:12]]


def discover(data):
    req = Request("http://location:8000/internal/discover/", data=urlencode(data).encode(),
                  headers={"X-Location-Key": os.environ["LOCATION_KEY"]})
    with urlopen(req, timeout=8) as response:
        return json.load(response)


@never_cache
@require_http_methods(["GET", "POST"])
def location(request):
    if not request.user.is_authenticated:
        return error("Sign in first.", 401)
    person = Profile.objects.filter(owner=request.user, kind="personal",
                                    pk=request.session.get("active")).first()
    if not person:
        return error("Select your personal profile.", 403)
    data = {"profile": person.pk, "action": "read"}
    if request.method == "POST":
        if request.POST.get("profile") != str(person.pk):
            return error("Refresh your profile.", 403)
        if request.POST.get("action") not in ("search", "save", "clear"):
            return error("Invalid location action.")
        for key in ("action", "lat", "lon", "radius", "share", "label", "query"):
            data[key] = request.POST.get(key, "")
    try:
        result = discover(data)
    except HTTPError as exc:
        if exc.code in (400, 429, 503):
            return error(json.load(exc)["error"], exc.code)
        return error("Location service unavailable.", 503)
    except (OSError, ValueError):
        return error("Location service unavailable.", 503)
    # Keep neighbour IDs inside the services, never expose journal data.
    growers = result.pop("growers", [])
    if result.get("area"):
        result["trends"] = trends(growers)
    return JsonResponse(result)
