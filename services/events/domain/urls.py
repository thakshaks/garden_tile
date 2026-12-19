"""events API routes."""

from django.urls import path
from .calendar_api import calendar

urlpatterns = [path("internal/calendar/", calendar)]
