from celery import shared_task
from django.db import transaction
from redis import Redis

from .models import FeedEvent


@shared_task
def relay():
    # The outbox survives Redis outages. A retry can repeat an event version.
    with transaction.atomic():
        batch = list(FeedEvent.objects.select_for_update(skip_locked=True).order_by("pk")[:200])
        if not batch:
            return
        with Redis(host="redis", db=2, socket_timeout=3, socket_connect_timeout=3) as client:
            pipe = client.pipeline()
            for event in batch:
                pipe.xadd("feed:events", {
                    "id": event.post_id, "version": event.pk, "likes": event.likes,
                    "published": event.published.isoformat() if event.published else "",
                })
            pipe.execute()
        FeedEvent.objects.filter(pk__in=[event.pk for event in batch]).delete()
