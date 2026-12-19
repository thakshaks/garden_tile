import os
from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
app = Celery("garden_tile")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()
app.conf.beat_schedule = {
    "garden-alerts": {"task": "domain.tasks.garden_alerts", "schedule": 30.0},
    "relay-feed": {"task": "domain.tasks.relay", "schedule": 3.0,
                   "options": {"expires": 3}},
}
