from django.conf import settings
from django.db import connection
from django.http import JsonResponse
from django.urls import include, path


def health(request):
    with connection.cursor() as cursor:
        cursor.execute("SELECT current_schema()")
        ready = cursor.fetchone()[0] == settings.SERVICE
    return JsonResponse({"service": settings.SERVICE, "ready": ready},
                        status=200 if ready else 503)


urlpatterns = [path("health/", health), path("", include("domain.urls"))]
