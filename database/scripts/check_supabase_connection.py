#!/usr/bin/env python
"""Safe read-only Supabase PostgreSQL connectivity check for JanSampark (Phase 1).

Usage:
    python database/scripts/check_supabase_connection.py

Reads DATABASE_URL or POSTGRES_* from environment or .env files.
Never creates tables, never modifies data, and never prints credentials.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
BACKEND_DIR = PROJECT_ROOT / "backend"

if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from apps.core.database import (  # noqa: E402
    is_placeholder,
    load_env_files,
    verify_postgres_connectivity,
)


def main() -> int:
    load_env_files([PROJECT_ROOT / ".env", BACKEND_DIR / ".env"])

    supa_url = os.getenv("SUPABASE_URL", "")
    supa_anon = os.getenv("SUPABASE_ANON_KEY", "")
    print(
        "Supabase URL status:",
        "CONFIGURED" if not is_placeholder(supa_url) else "PENDING (missing or placeholder)",
    )
    print(
        "Supabase Anon Key status:",
        "CONFIGURED" if not is_placeholder(supa_anon) else "PENDING (missing or placeholder)",
    )

    ok, detail = verify_postgres_connectivity()
    status = "PASS" if ok else "PENDING/FAIL"
    print(f"Supabase PostgreSQL connectivity [{status}]: {detail}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
