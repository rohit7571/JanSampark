"""Celery application setup for JanSampark (SRS Section 8)."""
import os

from celery import Celery

env = os.getenv("DJANGO_ENV", "development").strip().lower()
os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "config.settings.production" if env == "production" else "config.settings.development",
)

app = Celery("jansampark")
app.config_from_object("django.conf:settings", namespace="CELERY")

# Logical queues proposed in SRS Section 8.2
SRS_LOGICAL_QUEUES = (
    "sms_queue",
    "rcs_queue",
    "email_queue",
    "calling_queue",
    "media_queue",
    "reports_queue",
    "notifications_queue",
)

app.autodiscover_tasks()
