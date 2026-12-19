import os
from urllib.parse import quote

from django.core.exceptions import ImproperlyConfigured

SERVICE = os.environ["SERVICE"]
if SERVICE == "marketplace":
    DATA_UPLOAD_MAX_MEMORY_SIZE = 10 * 1024**2
PRODUCTION = os.getenv("GARDEN_ENV") == "production"


def credential(name, fallback):
    if not PRODUCTION:
        return fallback
    value = os.getenv(name, "")
    if len(value) < 50 or len(set(value)) < 5:
        raise ImproperlyConfigured(f"Missing or weak {name}")
    return value


SECRET_KEY = credential("SECRET_KEY", os.getenv("SECRET_KEY", f"development-only-{SERVICE}"))
ALLOWED_HOSTS = ["localhost", "127.0.0.1", SERVICE]
if not PRODUCTION:
    ALLOWED_HOSTS.append("testserver")
elif SERVICE == "core":
    ALLOWED_HOSTS.append(os.environ["PUBLIC_HOST"])
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
    SECURE_SSL_REDIRECT = True
    SECURE_REDIRECT_EXEMPT = [r"^health/$"]
    SECURE_HSTS_SECONDS = 86400
    X_FRAME_OPTIONS = "DENY"
    SESSION_COOKIE_SAMESITE = CSRF_COOKIE_SAMESITE = "Lax"

ROOT_URLCONF = "config.urls"
INSTALLED_APPS = ["django.contrib.contenttypes", "rest_framework", "domain"]
if SERVICE == "core":
    INSTALLED_APPS += ["django.contrib.auth", "django.contrib.sessions"]
    MIDDLEWARE = [
        "django.contrib.sessions.middleware.SessionMiddleware",
        "django.middleware.csrf.CsrfViewMiddleware",
        "django.contrib.auth.middleware.AuthenticationMiddleware",
    ]
    if PRODUCTION:
        MIDDLEWARE.insert(0, "django.middleware.security.SecurityMiddleware")
        MIDDLEWARE.append("django.middleware.clickjacking.XFrameOptionsMiddleware")
    SESSION_COOKIE_NAME = "gt_session"
    SESSION_COOKIE_PATH = "/api/core/"
    SESSION_COOKIE_AGE = 3600
    SESSION_COOKIE_SECURE = CSRF_COOKIE_SECURE = PRODUCTION or os.getenv("HTTPS") == "1"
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
    "USER": f"gt_{SERVICE}", "PASSWORD": credential("DB_PASSWORD", f"local-{SERVICE}"),
}}
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
MEDIA_ROOT = "/media"
REDIS_PASSWORD = credential("REDIS_PASSWORD", None) if SERVICE in ("core", "feed", "location") else None
redis_auth = f":{quote(REDIS_PASSWORD, safe='')}@" if REDIS_PASSWORD else ""
redis_url = f"redis://{redis_auth}redis:6379"
CELERY_BROKER_URL = redis_url + "/0"
CHANNEL_LAYERS = {"default": {
    "BACKEND": "channels_redis.core.RedisChannelLayer",
    "CONFIG": {"hosts": [redis_url + "/1"]},
}}
