"""feed API routes."""

from django.urls import path
from .ranking import rank

urlpatterns = [path("internal/rank/", rank)]
