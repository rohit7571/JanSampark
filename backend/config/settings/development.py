"""Development Django settings for JanSampark."""
import os

from .base import *  # noqa: F401, F403

DEBUG = os.getenv("DJANGO_DEBUG", "True").strip().lower() == "true"

# Only generate an ephemeral in-memory dev key when no env key is provided during local checks.
if not SECRET_KEY:
    from django.core.management.utils import get_random_secret_key

    SECRET_KEY = get_random_secret_key()
