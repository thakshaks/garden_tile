import json
import os
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from django.http import JsonResponse
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_http_methods

from .community import number
from .location import discover
from .models import Membership
from .views import available, error


@never_cache
@require_http_methods(["GET", "POST"])
def events(request):
    if not request.user.is_authenticated:
        return error("Sign in first.", 401)
    profile = available(request.user).filter(pk=request.session.get("active")).first()
    if not profile or profile.kind not in ("personal", "organisation"):
        return error("Use a personal or organisation profile.", 403)
    data = request.POST
    if request.method == "POST" and data.get("profile") != str(profile.pk):
        return error("Refresh your active profile.", 403)
    active = Membership.objects.filter(role__in=["admin", "contributor"])
    groups = dict(active.filter(person=profile).values_list("group_id", "group__name"))
    members = {str(g): [] for g in groups}
    for group, member in active.filter(group_id__in=groups.keys()).values_list("group_id", "person_id"):
        members[str(group)].append(member)
    payload = dict(action=data.get("action", "read"), id=profile.pk, name=profile.name,
                   kind=profile.kind, fields=data.dict(), members=members,
                   target=number(data.get("id", "")), groups=data.getlist("groups"))
    req = Request("http://events:8000/internal/calendar/", data=json.dumps(payload).encode(),
                  headers={"Content-Type": "application/json", "X-Events-Key": os.environ["EVENTS_KEY"]})
    try:
        with urlopen(req, timeout=9) as response:
            result = json.load(response)
    except HTTPError as exc:
        if exc.headers.get_content_type() == "application/json":
            return error(json.load(exc)["error"], exc.code)
        return error("Events unavailable.", 503)
    except (OSError, ValueError):
        return error("Events unavailable.", 503)
    if "events" in result:
        result["groups"] = groups
        distances = {}
        if profile.kind == "personal" and any(e["lat"] is not None for e in result["events"]):
            try:
                places = discover({"action": "read", "profile": profile.pk}).get("places", [])
                distances = {p["source"]: p["km"] for p in places if p["kind"] == "event"}
            except (OSError, ValueError):
                result["locationError"] = True
        for event in result["events"]:
            event["km"] = distances.get("event-" + str(event["id"]))
    return JsonResponse(result)
