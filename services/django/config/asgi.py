import os
from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django_app = get_asgi_application()


async def application(scope, receive, send):
    if scope["type"] != "lifespan" or os.environ["SERVICE"] != "feed":
        return await django_app(scope, receive, send)
    import asyncio
    from domain.consumer import consume

    await receive()
    reader = asyncio.create_task(consume())
    await send({"type": "lifespan.startup.complete"})
    await receive()
    reader.cancel()
    await asyncio.gather(reader, return_exceptions=True)
    await send({"type": "lifespan.shutdown.complete"})
