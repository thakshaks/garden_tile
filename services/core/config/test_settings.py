from config.settings import *
INSTALLED_APPS = [app for app in INSTALLED_APPS if app != "rest_framework"]

DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}}
PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]
