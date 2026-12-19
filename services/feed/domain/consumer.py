import asyncio
import logging

from asgiref.sync import sync_to_async
from django.conf import settings
from django.db import close_old_connections, transaction
from redis.asyncio import Redis

from .models import Entry


@sync_to_async
def project(batch):
    close_old_connections()
    with transaction.atomic():
        for _, event in batch:
            Entry.apply(event)


async def consume():
    # One reader per Feed container. Only checkpoint committed projections.
    while True:
        try:
            # Allow the five-second blocking read to finish before the socket expires.
            async with Redis(host="redis", password=settings.REDIS_PASSWORD, db=2,
                             socket_timeout=20, decode_responses=True) as client:
                cursor = await client.get("feed:checkpoint") or "0-0"
                while True:
                    streams = await client.xread({"feed:events": cursor}, count=200, block=5000)
                    if streams:
                        batch = streams[0][1]
                        await project(batch)
                        cursor = batch[-1][0]
                        await client.set("feed:checkpoint", cursor)
                        await client.publish("feed:refresh", "refresh")
        except Exception:
            logging.exception("Retrying feed projection")
            await asyncio.sleep(3)
