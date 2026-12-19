from config.settings import *
INSTALLED_APPS = [a for a in INSTALLED_APPS if a != "rest_framework"]
DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}}
