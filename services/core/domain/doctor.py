import base64
import json
import os
from datetime import date
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from django.http import JsonResponse
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_http_methods
from PIL import Image

from .community import number
from .models import Journal, Plant, Profile
from .posts import prepare
from .views import error


def invoke(payload=None):
    url = os.environ["PLANT_DOCTOR_URL"] + ("/status/" if payload is None else "/analyse/")
    req = Request(url, data=json.dumps(payload).encode() if payload else None, headers={
        "X-Doctor-Key": os.environ["DOCTOR_KEY"], "Content-Type": "application/json"})
    with urlopen(req, timeout=45 if payload else 4) as response:
        return json.load(response)


@never_cache
@require_http_methods(["GET", "POST"])
def doctor(request):
    if not request.user.is_authenticated:
        return error("Sign in first.", 401)
    person = Profile.objects.filter(owner=request.user, kind="personal",
                                    pk=request.session.get("active")).first()
    if not person:
        return error("Select your personal profile.", 403)
    try:
        if request.method == "GET":
            return JsonResponse(invoke())
        data = request.POST
        if data.get("profile") != str(person.pk) or data.get("consent") != "yes":
            return error("Confirm your profile and consent before analysis.", 403)
        plant = Plant.objects.filter(owner=person, pk=number(data.get("plant", ""))).first()
        if not plant:
            return error("Plant unavailable.", 404)
        symptoms = data.get("symptoms", "").strip()
        if len(symptoms) > 1000 or not request.FILES.get("photo"):
            return error("Provide a plant photo and at most 1,000 characters of notes.")
        try:
            day = date.fromisoformat(data.get("day", ""))
            photo = prepare(request.FILES["photo"])
        except (ValueError, OSError, SyntaxError, Image.DecompressionBombError):
            return error("Check the date and upload a JPEG, PNG or WebP up to 5 MB and 16 megapixels.")
        result = invoke({"plant": plant.name, "symptoms": symptoms,
                         "image": base64.b64encode(photo.read()).decode()})
        saved = data.get("save") == "yes"
        if saved:
            if not Plant.objects.filter(owner=person, pk=plant.pk).exists():
                return error("Plant removed during analysis.", 409)
            photo.seek(0)
            Journal.objects.create(plant=plant, day=day, photo=photo, assessment=result,
                                   note="Plant Doctor" + (" · " + symptoms if symptoms else ""))
        return JsonResponse({"assessment": result, "saved": saved})
    except HTTPError as exc:
        messages = {429: "Analysis limit reached. Try later.",
                    503: "Plant Doctor needs a configured OpenAI API key.",
                    504: "Analysis timed out. Try again."}
        return error(messages.get(exc.code, "No usable report returned. Try a clearer photo."), exc.code)
    except (OSError, ValueError):
        return error("Plant Doctor unavailable. Your journal has not changed.", 503)
