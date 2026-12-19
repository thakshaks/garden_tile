from datetime import timedelta

from django import forms
from django.db import transaction
from django.http import FileResponse, JsonResponse
from django.utils import timezone
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_http_methods
from PIL import Image

from .community import number
from .models import Journal, Plant, Profile, Reminder
from .posts import prepare
from .views import error


class PlantForm(forms.ModelForm):
    class Meta:
        model = Plant
        fields = ["name", "variety", "location", "planted"]


class CareForm(forms.ModelForm):
    interval = forms.IntegerField(min_value=0, max_value=365)

    class Meta:
        model = Reminder
        fields = ["task", "due", "interval"]

    def clean_due(self):
        due = self.cleaned_data["due"]
        if due.year > 9900:
            raise forms.ValidationError("Choose an earlier date.")
        return due


class EntryForm(forms.ModelForm):
    note = forms.CharField(required=False, max_length=5000)

    class Meta:
        model = Journal
        fields = ["day", "note"]


def dashboard(owner):
    plants = Plant.objects.filter(owner=owner).order_by("name", "pk").prefetch_related(
        "entries", "reminders")
    return JsonResponse({"plants": [
        dict(id=p.pk, name=p.name, location=p.location, variety=p.variety, planted=p.planted,
             entries=[dict(id=e.pk, day=e.day, note=e.note, photo=bool(e.photo), assessment=e.assessment)
                      for e in p.entries.all()],
             reminders=[dict(id=r.pk, task=r.task, due=r.due.isoformat(), interval=r.interval,
                             notified=r.notified) for r in p.reminders.all()])
        for p in plants]})


def discard(entry):
    if entry.photo:
        transaction.on_commit(lambda: entry.photo.storage.delete(entry.photo.name))


@never_cache
@require_http_methods(["GET", "POST"])
@transaction.atomic
def garden(request, photo_id=None):
    if not request.user.is_authenticated:
        return error("Sign in first.", 401)
    owner = Profile.objects.filter(pk=request.session.get("active"), owner=request.user,
                                   kind="personal").first()
    if not owner:
        return error("Select your personal profile.", 403)
    if photo_id is not None:
        entry = Journal.objects.filter(pk=photo_id, plant__owner=owner).first()
        if not entry or not entry.photo:
            return error("Photo unavailable.", 404)
        return FileResponse(entry.photo.open(), content_type="image/jpeg")
    if request.method == "GET":
        return dashboard(owner)

    data = request.POST
    if data.get("profile") != str(owner.pk):
        return error("Refresh your profile.", 403)
    action = data.get("action")
    if action == "add":
        plant = Plant(owner=owner)
    else:
        plant = Plant.objects.select_for_update().filter(
            pk=number(data.get("plant", "")), owner=owner).first()
        if not plant:
            return error("Plant unavailable.", 404)
    if action in ("add", "edit"):
        form = PlantForm(data, instance=plant)
    elif action == "entry":
        form = EntryForm(data, instance=Journal(plant=plant))
    elif action in ("schedule", "reschedule", "cancel", "done"):
        reminder = Reminder(plant=plant)
        if action != "schedule":
            reminder = plant.reminders.select_for_update().filter(
                pk=number(data.get("id", ""))).first()
            if not reminder:
                return error("Reminder unavailable.", 404)
        if action in ("done", "cancel"):
            if action == "done":
                if data.get("due") != reminder.due.isoformat():
                    return error("Refresh this reminder.", 409)
                try:
                    day = forms.DateField().clean(data.get("day"))
                except forms.ValidationError:
                    return error("Invalid care date.")
                Journal.objects.create(plant=plant, day=day, note=reminder.task)
            if action == "done" and reminder.interval:
                step = timedelta(days=reminder.interval)
                reminder.due += step * max(1, (timezone.now() - reminder.due) // step + 1)
                reminder.notified = False
                reminder.save()
            else:
                reminder.delete()
            return dashboard(owner)
        reminder.notified = False
        form = CareForm(data, instance=reminder)
    elif action == "remove":
        for entry in plant.entries.all():
            discard(entry)
        plant.delete()
        return dashboard(owner)
    elif action == "erase":
        entry = plant.entries.filter(pk=number(data.get("id", ""))).first()
        if not entry:
            return error("Entry unavailable.", 404)
        discard(entry)
        entry.delete()
        return dashboard(owner)
    else:
        return error("Unknown garden action.")
    if not form.is_valid():
        return error(next(iter(form.errors.values()))[0])
    if action == "entry":
        upload = request.FILES.get("photo")
        if not upload and not form.cleaned_data["note"]:
            return error("Add a note or photo.")
        if upload:
            try:
                form.instance.photo = prepare(upload)
            except (ValueError, OSError, Image.DecompressionBombError, SyntaxError):
                return error("Choose a JPEG, PNG or WebP up to 5 MB and 16 megapixels.")
    form.save()
    return dashboard(owner)
