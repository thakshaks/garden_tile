"""core API routes."""

from django.urls import path
from .views import account

from .community import community
from .posts import posts
from .timeline import updates
from .garden import garden
from .location import location
from .market import market
from .events import events
from .recommendations import recommendations
from .doctor import doctor

urlpatterns = [
    path("doctor/", doctor),
    path("recommendations/", recommendations),
    path("events/", events),
    path("market/", market),
    path("market/<int:photo_id>/photo/", market),
    path("location/", location),
    path("garden/", garden),
    path("garden/<int:photo_id>/photo/", garden),
    path("auth/<slug:action>/", account),
    path("community/", community),
    path("posts/", posts),
    path("updates/", updates),
    path("posts/<int:photo_id>/photo/", posts),
]
