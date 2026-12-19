"""core API routes."""

from django.urls import path
from .views import account

from .community import community
from .posts import posts
from .timeline import updates

urlpatterns = [
    path("auth/<slug:action>/", account),
    path("community/", community),
    path("posts/", posts),
    path("updates/", updates),
    path("posts/<int:photo_id>/photo/", posts),
]
