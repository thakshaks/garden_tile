from io import BytesIO
from uuid import uuid4

from django.core.files.base import ContentFile
from django.db import transaction
from django.db.models import Q
from django.http import FileResponse, JsonResponse
from django.utils.timezone import now
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_http_methods
from PIL import Image, ImageOps

from .community import number
from .models import Community, FeedEvent, Post
from .views import available, error


def prepare(upload):
    if upload.size > 5 * 1024**2:
        raise ValueError
    with Image.open(upload, formats=["JPEG", "PNG", "WEBP"]) as image:
        if image.width * image.height > 16000000:
            raise ValueError
        image = ImageOps.exif_transpose(image).convert("RGB")
        image.thumbnail((1800, 1800))
        output = BytesIO()
        image.save(output, "JPEG", quality=87)
        return ContentFile(output.getvalue(), name=uuid4().hex + ".jpg")


def write(post, data, upload, groups):
    kind = data.get("kind")
    draft = data.get("action") == "draft"
    title = data.get("title", "").strip()
    body = data.get("body", "").strip()
    audience = data.get("audience")
    if kind not in ("photo", "blog") or audience not in ("public", "groups"):
        return error("Choose a post type and audience.")
    if len(title) > 120 or len(body) > 20000 or (post.pk and post.kind != kind):
        return error("Invalid post type or length.")
    if post.published and draft:
        return error("Published posts cannot become drafts.")
    selected = {number(i) for i in data.getlist("groups")}
    public = audience == "public"
    if public and selected:
        return error("Choose either public or groups.")
    if not public and (post.author.kind != "personal" or not selected <= set(groups)
                       or (not selected and not draft)):
        return error("Select groups you currently belong to.", 403)
    if not draft and kind == "blog" and not (title and body):
        return error("Add a title and article before publishing.")
    if not draft and kind == "photo" and not (upload or post.photo):
        return error("Choose a photo.")
    if upload:
        try:
            photo = prepare(upload)
        except (ValueError, OSError, Image.DecompressionBombError, SyntaxError):
            return error("Use a JPEG, PNG or WebP up to 5 MB and 16 megapixels.")
        if post.photo:
            transaction.on_commit(lambda old=post.photo: old.storage.delete(old.name))
        post.photo = photo
    post.kind, post.public, post.title, post.body = kind, public, title, body
    if not draft and not post.published:
        post.published = now()
    post.save()
    post.groups.set(selected)
    if not public:
        post.forwarded.clear()
    FeedEvent.record(post)
    return JsonResponse({"id": post.pk})


def describe(post, person, groups):
    own = post.author_id == person.pk
    return dict(id=post.pk, author=post.author.name, own=own, kind=post.kind,
                title=post.title, body=post.body, public=post.public,
                draft=not post.published, published=post.published,
                groups=[g.pk for g in post.groups.all() if g.pk in groups],
                photo=post.photo.name.split("/")[-1],
                likes=len(post.likes.all()), liked=person in post.likes.all(),
                saved=person in post.saves.all())


@never_cache
@require_http_methods(["GET", "POST"])
@transaction.atomic
def posts(request, photo_id=None):
    if not request.user.is_authenticated:
        return error("Sign in first.", 401)
    person = available(request.user).filter(pk=request.session.get("active")).first()
    if not person or person.kind == "business":
        return error("Select a personal or organisation profile.", 403)
    groups = dict(Community.objects.filter(membership__person=person,
                  membership__role__in=["admin", "contributor"]).values_list("pk", "name"))
    visible = Post.objects.filter(Q(author=person) | (
        Q(published__isnull=False) & (Q(public=True) | Q(groups__in=groups.keys()))
    )).distinct()
    if photo_id is not None:
        post = visible.filter(pk=photo_id).first()
        if not post or not post.photo:
            return error("Photo unavailable.", 404)
        return FileResponse(post.photo.open(), content_type="image/jpeg")
    if request.method == "GET":
        tab = request.GET.get("tab", "latest")
        if tab in ("home", "public", "trending"):
            from .timeline import page
            return page(request, tab, person, groups, visible)
        if tab == "drafts":
            visible = visible.filter(author=person, published=None)
        else:
            visible = visible.exclude(published=None)
            if tab == "saved":
                visible = visible.filter(saves=person)
            elif tab == "following":
                visible = visible.filter(public=True, author_id__in=person.following.values_list("organisation_id", flat=True))
            elif tab == "groups":
                visible = visible.filter(Q(groups__in=groups.keys()) | Q(public=True, forwarded__in=groups.keys()))
            elif tab == "mine":
                visible = visible.filter(author=person)
            elif tab == "group":
                gid = number(request.GET.get("group", ""))
                if gid not in groups:
                    return error("Group unavailable.", 403)
                visible = visible.filter(Q(groups=gid) | Q(public=True, forwarded=gid))
            elif tab == "link":
                visible = visible.filter(pk=number(request.GET.get("id", "")))
        rows = visible.select_related("author").prefetch_related("groups", "likes", "saves")
        return JsonResponse({"groups": groups, "posts": [
            describe(p, person, groups) for p in rows.order_by("-published", "-id")]})

    data = request.POST
    if data.get("profile") != str(person.pk):
        return error("Refresh your active profile.", 403)
    action = data.get("action")
    if not data.get("id") and action in ("publish", "draft"):
        return write(Post(author=person), data, request.FILES.get("photo"), groups)
    pk = number(data.get("id", ""))
    post = Post.objects.select_for_update().filter(pk=pk).first()
    if not post or not visible.filter(pk=pk).exists():
        return error("Post unavailable.", 404)
    if action in ("publish", "draft", "delete"):
        if post.author_id != person.pk:
            return error("Only the author can change this post.", 403)
        if action != "delete":
            return write(post, data, request.FILES.get("photo"), groups)
        if post.photo:
            transaction.on_commit(lambda old=post.photo: old.storage.delete(old.name))
        FeedEvent.record(post, deleted=True)
        post.delete()
    elif not post.published:
        return error("Publish this draft first.")
    elif action == "forward":
        gid = number(data.get("group", ""))
        if not post.public or gid not in groups:
            return error("Only public posts can be forwarded to joined groups.", 403)
        post.forwarded.add(gid)
        FeedEvent.record(post)
    elif action in ("like", "unlike", "save", "unsave"):
        relation = post.likes if action.endswith("like") else post.saves
        if action.startswith("un"):
            relation.remove(person)
        else:
            relation.add(person)
        if action.endswith("like"):
            FeedEvent.record(post)
    else:
        return error("Unknown action.")
    return JsonResponse({"ok": True})
