from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.db import transaction, IntegrityError
from django.db.models import Q
from django.http import JsonResponse
from django.middleware.csrf import get_token
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_http_methods

from .models import Profile, Staff


def error(message, status=400):
    return JsonResponse({"error": message}, status=status)


def available(user):
    return Profile.objects.filter(
        Q(owner=user) | (Q(staff__user=user) & ~Q(kind="personal"))
    ).distinct().order_by("id")


def select(request, profile):
    request.session.cycle_key()
    request.session["active"] = profile.pk


def state(request):
    result = {"csrf": get_token(request), "profiles": [], "active": None}
    if request.user.is_authenticated:
        result["email"] = request.user.email
        for profile in available(request.user):
            owner = profile.owner_id == request.user.pk
            item = {"id": profile.pk, "kind": profile.kind, "name": profile.name,
                    "role": "owner" if owner else "staff"}
            result["profiles"].append(item)
            if profile.pk == request.session.get("active"):
                result["active"] = profile.pk
                if owner and profile.kind != "personal":
                    result["staff"] = list(profile.staff_set.values_list("user__email", flat=True))
    return JsonResponse(result)


@never_cache
@require_http_methods(["GET", "POST"])
def account(request, action):
    if request.method == "GET":
        return state(request) if action == "session" else error("POST required", 405)
    data = request.POST
    email = data.get("email", "").strip().lower()
    password = data.get("password", "")
    name = data.get("name", "").strip()
    kind = data.get("kind")
    if action == "logout":
        logout(request)
        return state(request)
    if action in ("register", "login", "create"):
        if kind not in Profile.TYPES:
            return error("Choose an account type.")
    if action in ("register", "create", "rename") and not 1 <= len(name) <= 80:
        return error("Enter a name of up to 80 characters.")
    if action in ("register", "login"):
        if request.user.is_authenticated:
            return error("Sign out first or add a profile.", 409)
        if len(email) > 150 or len(password) > 256:
            return error("Email or password is too long.")
        if action == "register":
            user = User(username=email, email=email)
            try:
                validate_email(email)
                validate_password(password, user)
                with transaction.atomic():
                    user.set_password(password)
                    user.save()
                    profile = Profile.objects.create(owner=user, name=name, kind=kind)
            except ValidationError as exc:
                return error(" ".join(exc.messages))
            except IntegrityError:
                return error("Unable to register. Try signing in.", 409)
        else:
            user = authenticate(request, username=email, password=password)
            profile = available(user).filter(kind=kind).first() if user else None
            if not profile:
                return error("Check your credentials and account type.", 401)
        login(request, user)
        select(request, profile)
        return state(request)

    if not request.user.is_authenticated:
        return error("Sign in first.", 401)
    if action == "create":
        try:
            with transaction.atomic():
                profile = Profile.objects.create(owner=request.user, name=name, kind=kind)
        except IntegrityError:
            return error("You already have a personal profile.", 409)
        select(request, profile)
        return state(request)

    profiles = available(request.user)
    if action == "switch":
        profile = next((p for p in profiles if str(p.pk) == data.get("id")), None)
        if not profile:
            return error("Profile unavailable.", 403)
        select(request, profile)
        return state(request)

    profile = profiles.filter(pk=request.session.get("active"), owner=request.user).first()
    if not profile or str(profile.pk) != data.get("id"):
        return error("Only the active profile owner can do that.", 403)
    if action == "rename":
        profile.name = name
        profile.save(update_fields=["name"])
    elif action in ("grant", "revoke") and profile.kind != "personal":
        person = User.objects.filter(username=email, is_active=True).exclude(pk=request.user.pk).first()
        if not person:
            return error("Enter another registered user's email.")
        if action == "grant":
            Staff.objects.get_or_create(profile=profile, user=person)
        else:
            Staff.objects.filter(profile=profile, user=person).delete()
    else:
        return error("Action unavailable.", 403)
    return state(request)
