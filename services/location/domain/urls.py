"""location API routes."""

from django.urls import path
from .discovery import discover

urlpatterns = [path("internal/discover/", discover)]
