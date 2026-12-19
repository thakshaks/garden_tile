import json
import os
from urllib.request import Request, urlopen

from django.conf import settings
from django.db.models import Q
from django.http import JsonResponse, StreamingHttpResponse

from .posts import describe
from .views import error


def rank(payload):
    req = Request("http://feed:8000/internal/rank/", data=json.dumps(payload).encode(),
                  headers={"Content-Type": "application/json", "X-Feed-Key": os.getenv("FEED_KEY", "")})
    with urlopen(req, timeout=4) as response:
        return json.load(response)


def page(request, tab, person, groups, visible):
    eligible = visible.exclude(published=None)
    if tab == "home":
        followed = person.following.values_list("organisation_id", flat=True)
        eligible = eligible.filter(
            Q(author=person) | Q(groups__in=groups.keys()) |
            Q(public=True, author_id__in=followed) |
            Q(public=True, forwarded__in=groups.keys()))
    else:
        eligible = eligible.filter(public=True)
    try:
        result = rank({"tab": tab, "profile": person.pk,
                       "ids": list(eligible.values_list("pk", flat=True)),
                       "cursor": request.GET.get("cursor", "")[:32]})
    except (OSError, ValueError):
        return error("Feed temporarily unavailable. Try Latest.", 503)
    if result.get("expired"):
        return error("This page expired. Refresh the feed.", 410)
    rows = eligible.filter(pk__in=result["ids"]).select_related("author").prefetch_related(
        "groups", "likes", "saves")
    by_id = {row.pk: describe(row, person, groups) for row in rows}
    return JsonResponse({"groups": groups, "next": result["next"],
                         "posts": [by_id[i] for i in result["ids"] if i in by_id]})


async def updates(request):
    if not (await request.auser()).is_authenticated:
        return error("Sign in first.", 401)

    async def stream():
        from redis.asyncio import Redis
        async with Redis(host="redis", password=settings.REDIS_PASSWORD, db=2, socket_timeout=30) as client, client.pubsub() as channel:
            await channel.subscribe("feed:refresh")
            yield b"retry: 4000\n\n"
            while True:
                msg = await channel.get_message(ignore_subscribe_messages=True, timeout=15)
                # Never send private data or IDs over the broadcast channel.
                yield b"data: refresh\n\n" if msg else b": ping\n\n"

    return StreamingHttpResponse(stream(), content_type="text/event-stream",
                                 headers={"Cache-Control": "no-store", "X-Accel-Buffering": "no"})
