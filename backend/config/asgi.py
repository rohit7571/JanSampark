"""ASGI config for JanSampark backend."""
import os

from django.core.asgi import get_asgi_application

env = os.getenv("DJANGO_ENV", "development").strip().lower()
os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "config.settings.production" if env == "production" else "config.settings.development",
)

application = get_asgi_application()
