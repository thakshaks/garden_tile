import hashlib
import json
import os
import secrets
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from django.conf import settings
from django.contrib.gis.db.models.functions import Distance
from django.contrib.gis.geos import Point
from django.contrib.gis.measure import D
from django.db.models import Q
from django.http import JsonResponse
from django.utils.timezone import now
from django.views.decorators.http import require_POST
from redis import Redis, RedisError

from .models import Area, Place


def point(lat, lon):
    lat, lon = float(lat), float(lon)
    if not (-90 <= lat <= 90 and -180 <= lon <= 180):
        raise ValueError
    return Point(round(lon, 2), round(lat, 2), srid=4326)


def search(query):
    query = " ".join(query.split())
    if not 2 <= len(query) <= 100:
        raise ValueError
    url = os.environ["GEOCODER_URL"]
    key = hashlib.sha256((url + query.casefold()).encode()).hexdigest()
    with Redis(host="redis", password=settings.REDIS_PASSWORD, db=3, socket_timeout=2, socket_connect_timeout=2) as cache:
        cached = cache.get(key)
        if cached:
            return JsonResponse(json.loads(cached))
        if not cache.set("area-search", 1, nx=True, ex=2):
            return JsonResponse({"error": "Please wait two seconds and search again."}, status=429)
        params = urlencode({"q": query, "format": "jsonv2", "limit": 5})
        req = Request(url + "?" + params, headers={"User-Agent": "GardenTile/1.0 (local garden discovery)"})
        with urlopen(req, timeout=5) as result:
            rows = json.load(result)
        matches = []
        for item in rows:
            p = point(item["lat"], item["lon"])
            matches.append(dict(label=item["display_name"][:240], lat=p.y, lon=p.x))
        response = {"matches": matches}
        cache.setex(key, 86400, json.dumps(response))
        return JsonResponse(response)


def nearby(area):
    distance = D(km=area.radius)
    places = Place.objects.filter(active=True, point__dwithin=(area.centre, distance)).filter(
        Q(ends=None) | Q(ends__gt=now())).annotate(
            distance=Distance("point", area.centre)).order_by("distance", "pk")
    growers = Area.objects.filter(share=True, centre__dwithin=(area.centre, distance)).exclude(
        pk=area.pk).values_list("profile", flat=True)
    return dict(area=dict(label=area.label, lat=area.centre.y, lon=area.centre.x,
                          radius=area.radius, share=area.share),
                growers=list(growers),
                places=[dict(source=p.source_id, name=p.name, kind=p.kind, km=round(p.distance.km, 1),
                             lat=p.point.y, lon=p.point.x, ends=p.ends) for p in places[:100]])


@require_POST
def discover(request):
    if not secrets.compare_digest(request.headers.get("X-Location-Key", ""), os.environ["LOCATION_KEY"]):
        return JsonResponse({"error": "Forbidden"}, status=403)
    data = request.POST
    try:
        profile = int(data["profile"])
        action = data["action"]
        if action == "event":
            from django.utils.dateparse import parse_datetime
            source = f"event-{profile}"
            places = Place.objects.filter(source_id=source, kind="event")
            if data["active"] == "yes":
                ends = parse_datetime(data["end"])
                if not ends or not ends.tzinfo:
                    raise ValueError
                Place.objects.update_or_create(source_id=source, kind="event", defaults={
                    "name": data["title"], "point": point(data["lat"], data["lon"]),
                    "ends": ends, "active": True})
            else:
                places.delete()
            return JsonResponse({"ok": True})
        if action == "store":
            from django.db import transaction
            source = f"market-{profile}"
            kind = data["kind"]
            if kind not in ("shop", "nursery"):
                raise ValueError
            with transaction.atomic():
                Place.objects.filter(source_id=source, kind__in=["shop", "nursery"]).delete()
                if data["active"] == "yes":
                    Place.objects.create(source_id=source, kind=kind, name=data["name"],
                                         point=point(data["lat"], data["lon"]))
            return JsonResponse({"ok": True})
        if action == "search":
            return search(data.get("query", ""))
        if action == "clear":
            Area.objects.filter(pk=profile).delete()
            return JsonResponse({"area": None})
        if action == "save":
            radius = int(data["radius"])
            if radius not in (2, 5, 10, 25, 50):
                raise ValueError
            area, _ = Area.objects.update_or_create(profile=profile, defaults={
                "label": data.get("label", "").strip()[:240] or "Selected area",
                "centre": point(data["lat"], data["lon"]),
                "radius": radius, "share": data.get("share") == "yes"})
        elif action == "read":
            area = Area.objects.filter(pk=profile).first()
        else:
            raise ValueError
        return JsonResponse(nearby(area) if area else {"area": None})
    except (KeyError, ValueError, TypeError):
        return JsonResponse({"error": "Check the area, coordinates and radius."}, status=400)
    except (OSError, RedisError):
        return JsonResponse({"error": "Search unavailable. Use device location or coordinates."}, status=503)
