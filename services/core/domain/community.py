from django.db import transaction
from django.db.models import Count
from django.http import JsonResponse
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_http_methods

from .models import Community, Follow, Membership, Profile
from .views import available, error


def overview(person):
    if person.kind == "organisation":
        return JsonResponse({"followers": person.followers.count()})
    groups = []
    invites = []
    for row in person.membership_set.select_related("group").order_by("group__name"):
        group = row.group
        item = {"id": group.pk, "name": group.name, "role": row.role}
        if row.role == "invited":
            invites.append(item)
            continue
        members = group.membership_set.select_related("person").order_by("person__name")
        if row.role != "admin":
            members = members.exclude(role="invited")
        item["members"] = [{"id": m.person_id, "name": m.person.name,
                            "role": m.role, "creator": m.person_id == group.creator_id}
                           for m in members]
        groups.append(item)
    followed = set(person.following.values_list("organisation_id", flat=True))
    orgs = Profile.objects.filter(kind="organisation").annotate(total=Count("followers"))
    return JsonResponse({"groups": groups, "invites": invites, "organisations": [
        {"id": o.pk, "name": o.name, "count": o.total, "following": o.pk in followed}
        for o in orgs.order_by("name", "pk")]})


def number(value):
    return int(value) if value.isascii() and value.isdigit() and len(value) <= 18 else 0


@never_cache
@require_http_methods(["GET", "POST"])
@transaction.atomic
def community(request):
    if not request.user.is_authenticated:
        return error("Sign in first.", 401)
    person = available(request.user).filter(pk=request.session.get("active")).first()
    if not person or person.kind == "business":
        return error("Profile unavailable for communities.", 403)
    if request.method == "GET":
        return overview(person)
    data = request.POST
    if person.kind != "personal" or data.get("profile") != str(person.pk):
        return error("Switch to your personal profile.", 403)
    action = data.get("action")
    target = number(data.get("target", ""))
    if action == "create":
        name = data.get("name", "").strip()
        if not 1 <= len(name) <= 80:
            return error("Enter a group name of up to 80 characters.")
        group = Community.objects.create(name=name, creator=person)
        Membership.objects.create(group=group, person=person, role="admin")
    elif action in ("follow", "unfollow"):
        org = Profile.objects.filter(kind="organisation", pk=target).first()
        if not org:
            return error("Organisation unavailable.", 404)
        if action == "follow":
            Follow.objects.get_or_create(person=person, organisation=org)
        else:
            person.following.filter(organisation=org).delete()
    else:
        group = Community.objects.select_for_update().filter(pk=number(data.get("group", ""))).first()
        mine = group and group.membership_set.filter(person=person).first()
        if not mine:
            return error("Group unavailable.", 403)
        if action in ("accept", "decline") and mine.role == "invited":
            if action == "accept":
                mine.role = "contributor"
                mine.save()
            else:
                mine.delete()
        elif action == "leave" and group.creator_id != person.pk:
            mine.delete()
        elif mine.role != "admin":
            return error("Administrator access required.", 403)
        elif action == "delete":
            group.delete()
        elif action == "invite":
            email = data.get("email", "").strip().lower()
            guest = Profile.objects.filter(owner__username=email, kind="personal").first()
            if not guest:
                return error("Use the email of a registered personal profile.")
            _, created = Membership.objects.get_or_create(group=group, person=guest)
            if not created:
                return error("Already invited or a member.", 409)
        elif action in ("remove", "admin", "contributor"):
            member = group.membership_set.filter(person_id=target).first()
            if not member or target in (person.pk, group.creator_id):
                return error("Cannot change this member.", 403)
            if action == "remove":
                member.delete()
            elif member.role == "invited":
                return error("Wait until the invitation is accepted.", 409)
            else:
                member.role = action
                member.save()
        else:
            return error("Unknown action.")
    return overview(person)
