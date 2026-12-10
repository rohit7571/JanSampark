"""WSGI config for JanSampark backend (Gunicorn entrypoint)."""
import os

from django.core.wsgi import get_wsgi_application

env = os.getenv("DJANGO_ENV", "development").strip().lower()
os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "config.settings.production" if env == "production" else "config.settings.development",
)

application = get_wsgi_application()
