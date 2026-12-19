"""marketplace API routes."""

from django.urls import path
from .catalogue import market

urlpatterns = [path("internal/catalogue/", market)]
