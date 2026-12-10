"""Safe Supabase PostgreSQL configuration & read-only connectivity helper.

Phase 1 scope:
- Reads credentials exclusively from environment variables or local .env files.
- Never hardcodes or logs secrets.
- Does not create tables, schemas, or migrations.
"""
from __future__ import annotations

import os
from pathlib import Path
from typing import Iterable
from urllib.parse import parse_qs, unquote, urlparse

PLACEHOLDER_MARKERS = (
    "replace-with",
    "your-project-ref",
    "example",
)


def load_env_files(paths: Iterable[Path]) -> None:
    """Load key=value pairs from existing .env files without overwriting existing env vars."""
    for path in paths:
        if not path.is_file():
            continue
        for raw_line in path.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            if key and key not in os.environ:
                os.environ[key] = value


def is_placeholder(value: str | None) -> bool:
    """Return True when a value is empty or still contains template placeholders."""
    if not value:
        return True
    lowered = value.strip().lower()
    if not lowered:
        return True
    return any(marker in lowered for marker in PLACEHOLDER_MARKERS)


def parse_database_url(database_url: str) -> dict[str, object]:
    """Parse a PostgreSQL connection URL into Django DATABASES['default'] dict."""
    parsed = urlparse(database_url)
    query = parse_qs(parsed.query)
    sslmode = query.get("sslmode", [os.getenv("POSTGRES_SSLMODE", "require")])[0]
    return {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": unquote(parsed.path.lstrip("/")) or "postgres",
        "USER": unquote(parsed.username or ""),
        "PASSWORD": unquote(parsed.password or ""),
        "HOST": parsed.hostname or "",
        "PORT": str(parsed.port or "5432"),
        "CONN_MAX_AGE": int(os.getenv("DB_CONN_MAX_AGE", "60")),
        "OPTIONS": {"sslmode": sslmode},
    }


def build_django_databases_config() -> dict[str, dict[str, object]]:
    """Build Django DATABASES config from DATABASE_URL or POSTGRES_* environment variables."""
    database_url = os.getenv("DATABASE_URL", "").strip()
    if database_url:
        return {"default": parse_database_url(database_url)}

    return {
        "default": {
            "ENGINE": "django.db.backends.postgresql",
            "NAME": os.getenv("POSTGRES_DB", "postgres"),
            "USER": os.getenv("POSTGRES_USER", ""),
            "PASSWORD": os.getenv("POSTGRES_PASSWORD", ""),
            "HOST": os.getenv("POSTGRES_HOST", ""),
            "PORT": os.getenv("POSTGRES_PORT", "5432"),
            "CONN_MAX_AGE": int(os.getenv("DB_CONN_MAX_AGE", "60")),
            "OPTIONS": {
                "sslmode": os.getenv("POSTGRES_SSLMODE", "require"),
            },
        }
    }


def has_live_db_credentials() -> tuple[bool, str]:
    """Check safely whether non-placeholder Supabase PostgreSQL credentials are present."""
    cfg = build_django_databases_config()["default"]
    host = str(cfg.get("HOST", ""))
    user = str(cfg.get("USER", ""))
    password = str(cfg.get("PASSWORD", ""))
    name = str(cfg.get("NAME", ""))

    if is_placeholder(host) or is_placeholder(user) or is_placeholder(password) or is_placeholder(name):
        return (
            False,
            "Supabase PostgreSQL credentials are not configured (missing or placeholder values in environment/.env).",
        )
    return True, f"Configured target host '{host}' (database '{name}', SSL '{cfg['OPTIONS']['sslmode']}')."


def verify_postgres_connectivity() -> tuple[bool, str]:
    """Attempt a read-only SELECT 1 check against Supabase PostgreSQL without printing secrets."""
    ready, message = has_live_db_credentials()
    if not ready:
        return False, message

    cfg = build_django_databases_config()["default"]
    sslmode = cfg["OPTIONS"]["sslmode"]

    connector = None
    driver_name = ""
    try:
        import psycopg  # type: ignore

        connector = psycopg
        driver_name = "psycopg"
    except ImportError:
        try:
            import psycopg2  # type: ignore

            connector = psycopg2
            driver_name = "psycopg2"
        except ImportError:
            return (
                False,
                "PostgreSQL driver (psycopg or psycopg2) is not installed in the Python environment.",
            )

    try:
        conn = connector.connect(
            host=cfg["HOST"],
            port=int(str(cfg["PORT"])),
            dbname=cfg["NAME"],
            user=cfg["USER"],
            password=cfg["PASSWORD"],
            sslmode=sslmode,
            connect_timeout=10,
        )
        try:
            with conn.cursor() as cur:
                cur.execute("SELECT 1, version();")
                row = cur.fetchone()
        finally:
            conn.close()
        return True, f"Connected via {driver_name}; SELECT 1 succeeded; server: {row[1]}"
    except Exception as exc:  # pragma: no cover - network/driver dependent
        return False, f"Connection attempt failed ({type(exc).__name__}): {exc}"
