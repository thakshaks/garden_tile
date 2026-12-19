from celery import shared_task
from django.conf import settings
from django.db import transaction
from redis import Redis

from .models import FeedEvent


@shared_task
def garden_alerts():
    from django.utils.timezone import now
    from .models import Reminder
    return Reminder.objects.filter(notified=False, due__lte=now()).update(notified=True)


@shared_task
def relay():
    # The outbox survives Redis outages. A retry can repeat an event version.
    with transaction.atomic():
        batch = list(FeedEvent.objects.select_for_update(skip_locked=True).order_by("pk")[:200])
        if not batch:
            return
        with Redis(host="redis", password=settings.REDIS_PASSWORD, db=2, socket_timeout=3, socket_connect_timeout=3) as client:
            pipe = client.pipeline()
            for event in batch:
                pipe.xadd("feed:events", {
                    "id": event.post_id, "version": event.pk, "likes": event.likes,
                    "published": event.published.isoformat() if event.published else "",
                })
            pipe.execute()
        FeedEvent.objects.filter(pk__in=[event.pk for event in batch]).delete()
