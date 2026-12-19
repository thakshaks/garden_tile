import os

SERVICE = os.environ["SERVICE"]
if SERVICE == "marketplace":
    DATA_UPLOAD_MAX_MEMORY_SIZE = 10 * 1024**2
SECRET_KEY = os.getenv("SECRET_KEY", f"development-only-{SERVICE}")
ALLOWED_HOSTS = ["localhost", "127.0.0.1", SERVICE, "testserver"]
ROOT_URLCONF = "config.urls"
INSTALLED_APPS = ["django.contrib.contenttypes", "rest_framework", "domain"]
if SERVICE == "core":
    INSTALLED_APPS += ["django.contrib.auth", "django.contrib.sessions"]
    MIDDLEWARE = [
        "django.contrib.sessions.middleware.SessionMiddleware",
        "django.middleware.csrf.CsrfViewMiddleware",
        "django.contrib.auth.middleware.AuthenticationMiddleware",
    ]
    SESSION_COOKIE_NAME = "gt_session"
    SESSION_COOKIE_PATH = "/api/core/"
    SESSION_COOKIE_AGE = 3600
    SESSION_COOKIE_SECURE = CSRF_COOKIE_SECURE = os.getenv("HTTPS") == "1"
    CSRF_COOKIE_HTTPONLY = True
    AUTH_PASSWORD_VALIDATORS = [
        {"NAME": "django.contrib.auth.password_validation." + name}
        for name in ("MinimumLengthValidator", "CommonPasswordValidator",
                     "NumericPasswordValidator", "UserAttributeSimilarityValidator")
    ]
if SERVICE == "location":
    INSTALLED_APPS.append("django.contrib.gis")
DATABASES = {"default": {
    "ENGINE": "django.contrib.gis.db.backends.postgis" if SERVICE == "location"
              else "django.db.backends.postgresql",
    "HOST": "postgres", "NAME": "garden",
    "USER": f"gt_{SERVICE}", "PASSWORD": f"local-{SERVICE}",
}}
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
MEDIA_ROOT = "/media"
CELERY_BROKER_URL = "redis://redis:6379/0"
CHANNEL_LAYERS = {"default": {
    "BACKEND": "channels_redis.core.RedisChannelLayer",
    "CONFIG": {"hosts": ["redis://redis:6379/1"]},
}}
