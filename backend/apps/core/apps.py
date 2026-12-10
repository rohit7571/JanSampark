"""Core Django application configuration."""
from django.apps import AppConfig


class CoreConfig(AppConfig):
    """Configuration for core infrastructure app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.core"
    verbose_name = "JanSampark Core"
