import json
import os
from urllib.request import Request, urlopen

from django.http import JsonResponse
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_POST

from .location import discover, trends
from .models import Profile
from .views import error


@never_cache
@require_POST
def recommendations(request):
    if not request.user.is_authenticated:
        return error("Sign in first.", 401)
    profile = Profile.objects.filter(pk=request.session.get("active"), owner=request.user,
                                     kind="personal").first()
    data = request.POST
    if not profile or data.get("profile") != str(profile.pk):
        return error("Use your active personal profile.", 403)
    space = data.get("space")
    light = "indirect" if space == "Indoor" else data.get("light")
    climate = data.get("climate", "auto")
    if (space not in ("Indoor", "Outdoor", "Balcony") or
            light not in (("indirect",) if space == "Indoor" else ("partial", "sun")) or
            climate not in ("auto", "cool", "mild", "warm")):
        return error("Choose the growing space, light and temperature.")
    area = None
    local = []
    warnings = []
    if data.get("area") == "yes":
        try:
            found = discover({"action": "read", "profile": profile.pk})
            area = found.get("area")
            if area:
                local = trends(found["growers"])
            else:
                warnings.append("No area saved. Choose one in Nearby to include local trends.")
        except (OSError, ValueError):
            warnings.append("Location is unavailable. Using your preferences.")
    payload = dict(space=space, light=light, climate=climate, trends=local)
    if area and space != "Indoor" and climate == "auto":
        payload["latitude"] = area["lat"]
        if data.get("weather") == "yes":
            payload["longitude"] = area["lon"]
    url = os.getenv("RECOMMENDATIONS_URL", "http://recommendations:8000")
    req = Request(url + "/suggest/", data=json.dumps(payload).encode(),
                  headers={"Content-Type": "application/json"})
    try:
        with urlopen(req, timeout=8) as response:
            result = json.load(response)
    except (OSError, ValueError):
        return error("Plant recommendations are unavailable. Please try again.", 503)
    result["area"] = area["label"] if area else None
    result["warnings"] = warnings + result.get("warnings", [])
    return JsonResponse(result)
