import json
import os
import secrets
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from django import forms
from django.db import transaction
from django.db.models import Count, Exists, OuterRef, Q, prefetch_related_objects
from django.http import JsonResponse
from django.utils.timezone import now
from django.views.decorators.http import require_POST

from .models import Event, Registration


class EventForm(forms.ModelForm):
    category = forms.ChoiceField(choices=[(x, x) for x in
                                         ("Fair", "Showcase", "Workshop", "Competition", "Meetup")])
    theme = forms.ChoiceField(choices=[("Leaf", "Leaf"), ("Harvest", "Harvest")])
    lat = forms.FloatField(min_value=-90, max_value=90, required=False)
    lon = forms.FloatField(min_value=-180, max_value=180, required=False)

    class Meta:
        model = Event
        fields = ["title", "category", "theme", "venue", "details", "start", "end", "lat", "lon"]

    def clean(self):
        data = super().clean()
        if data.get("start") and data.get("end"):
            if data["end"] <= max(now(), data["start"]):
                raise forms.ValidationError("End time must be in the future and after the start.")
        if (data.get("lat") is None) != (data.get("lon") is None):
            raise forms.ValidationError("Supply both coordinates or leave both blank.")
        return data


def sync(event, cancel=False):
    if not event.public:
        return
    payload = dict(action="event", profile=event.pk, title=event.title, end=event.end.isoformat(),
                   lat=event.lat, lon=event.lon, active="no" if cancel or event.lat is None else "yes")
    req = Request("http://location:8000/internal/discover/", data=urlencode(payload).encode(),
                  headers={"X-Location-Key": os.environ["LOCATION_KEY"]})
    with urlopen(req, timeout=5) as response:
        response.read()


def visible(event, actor):
    return event.public or event.host == actor["id"] or any(
        event.host in actor["members"].get(g, []) for g in event.groups)


def describe(event, actor):
    own = event.host == actor["id"]
    names = [guest.name for guest in event.guests.all()] if own else []
    shared = event.forwarded if event.public else event.groups
    return dict(id=event.pk, title=event.title, category=event.category, theme=event.theme,
                organiser=event.organiser, venue=event.venue, details=event.details,
                public=event.public, start=event.start, end=event.end,
                lat=event.lat, lon=event.lon, own=own,
                groups=[g for g in shared if g in actor["members"]],
                attending=event.attending, count=event.guest_count, guests=names)


def fail(msg, status=400):
    return JsonResponse({"error": msg}, status=status)


@require_POST
@transaction.atomic
def calendar(request):
    if not secrets.compare_digest(request.headers.get("X-Events-Key", ""), os.environ["EVENTS_KEY"]):
        return fail("Forbidden", 403)
    actor = json.loads(request.body)
    action, person = actor["action"], actor["id"]
    personal = actor["kind"] == "personal"
    if actor["kind"] not in ("personal", "organisation"):
        return fail("Profile unavailable.", 403)
    if action == "read":
        hosts = {person}
        for group in actor["members"].values():
            hosts.update(group)
        rows = Event.objects.filter(Q(public=True) | Q(host__in=hosts), end__gt=now()).annotate(
            guest_count=Count("guests"),
            attending=Exists(Registration.objects.filter(event_id=OuterRef("pk"), person=person)),
        ).order_by("start", "pk")
        events = [e for e in rows if visible(e, actor)]
        # Only hosts need the participant names. Other viewers get counts and their own RSVP.
        prefetch_related_objects([e for e in events if e.host == person], "guests")
        return JsonResponse({"events": [describe(e, actor) for e in events]})
    fields = actor["fields"]
    if action == "create":
        event = Event(host=person, public=not personal)
    else:
        event = Event.objects.select_for_update().filter(pk=actor["target"]).first()
        if not event or not visible(event, actor):
            return fail("Event unavailable.", 404)
        if action in ("join", "withdraw", "forward"):
            if not personal or event.host == person or event.end <= now():
                return fail("Participation unavailable.", 403)
            if action == "forward":
                group = fields.get("group")
                if not event.public or group not in actor["members"]:
                    return fail("Only public posters can be forwarded to joined groups.", 403)
                event.forwarded = sorted(set(event.forwarded + [group]))
                event.save(update_fields=["forwarded"])
            elif action == "join":
                Registration.objects.get_or_create(event=event, person=person,
                                                   defaults={"name": actor["name"]})
            else:
                event.guests.filter(person=person).delete()
            return JsonResponse({"ok": True})
        if event.host != person:
            return fail("Host access required.", 403)
    try:
        if action == "cancel":
            sync(event, cancel=True)
            event.delete()
        elif action in ("create", "edit"):
            form = EventForm(fields, instance=event)
            if not form.is_valid():
                return fail(form.errors.as_text())
            if personal:
                groups = set(actor["groups"])
                if not groups or not groups.issubset(actor["members"]):
                    return fail("Choose groups you currently belong to.", 403)
                if event.category not in ("Fair", "Showcase"):
                    return fail("Choose a fair or garden showcase.", 403)
                event.groups = sorted(groups)
                event.lat = event.lon = None
            event.organiser = actor["name"]
            event.save()
            if personal:
                allowed = {m for g in event.groups for m in actor["members"][g]}
                event.guests.exclude(person__in=allowed).delete()
            sync(event)
        else:
            return fail("Unknown event action.")
    except OSError:
        transaction.set_rollback(True)
        return fail("Could not update the event map. Please retry.", 503)
    return JsonResponse({"ok": True})
