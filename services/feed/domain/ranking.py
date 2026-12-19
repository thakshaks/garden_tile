import json
import os
import secrets

from django.conf import settings
from django.http import JsonResponse
from django.utils.timezone import now
from django.views.decorators.http import require_POST
from redis import Redis

from .models import Entry


def score(entry, at):
    hours = max(0, (at - entry.published).total_seconds() / 3600)
    return (1 + entry.likes) / (hours + 6) ** 1.2


def ordered(ids, trending):
    entries = Entry.objects.filter(post_id__in=ids, published__isnull=False)
    if not trending:
        return list(entries.order_by("-published", "-post_id").values_list("post_id", flat=True))
    at = now()
    return [row.pk for row in sorted(entries, reverse=True,
            key=lambda row: (score(row, at), row.published, row.pk))]


@require_POST
def rank(request):
    if settings.PRODUCTION and not secrets.compare_digest(
            request.headers.get("X-Feed-Key", ""), os.environ["FEED_KEY"]):
        return JsonResponse({"error": "Forbidden"}, status=403)
    # Internal endpoint. Only Core provides the eligible IDs.
    body = json.loads(request.body)
    eligible = set(body["ids"])
    cursor = body.get("cursor")
    with Redis(host="redis", password=settings.REDIS_PASSWORD, db=2, socket_timeout=2, socket_connect_timeout=2) as cache:
        prefix = f"pages:{body['profile']}:{body['tab']}:"
        if cursor:
            raw = cache.get(prefix + cursor)
            if not raw:
                return JsonResponse({"expired": True})
            ids = [pk for pk in json.loads(raw) if pk in eligible]
        else:
            ids = ordered(eligible, body["tab"] == "trending")
        # Freeze the remaining order so likes and new posts cannot shift pages.
        token = None
        if len(ids) > 12:
            token = secrets.token_hex(16)
            cache.setex(prefix + token, 600, json.dumps(ids[12:]))
        return JsonResponse({"ids": ids[:12], "next": token})
