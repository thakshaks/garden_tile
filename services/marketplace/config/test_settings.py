from config.settings import *
INSTALLED_APPS = [a for a in INSTALLED_APPS if a != "rest_framework"]
DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}}
DATA_UPLOAD_MAX_MEMORY_SIZE = 10 * 1024**2
