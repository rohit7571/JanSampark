"""Phase 1 structure, security hygiene, and database configuration tests."""
from __future__ import annotations

import ast
import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

BACKEND_DIR = Path(__file__).resolve().parent.parent
PROJECT_ROOT = BACKEND_DIR.parent

if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from apps.core.database import (  # noqa: E402
    build_django_databases_config,
    has_live_db_credentials,
    is_placeholder,
    parse_database_url,
    verify_postgres_connectivity,
)


class Phase1StructureTests(unittest.TestCase):
    """Verify required Phase 1 backend files parse cleanly and contain no hardcoded secrets."""

    def test_required_backend_files_exist_and_parse(self) -> None:
        py_files = [
            BACKEND_DIR / "manage.py",
            BACKEND_DIR / "config" / "__init__.py",
            BACKEND_DIR / "config" / "urls.py",
            BACKEND_DIR / "config" / "wsgi.py",
            BACKEND_DIR / "config" / "asgi.py",
            BACKEND_DIR / "config" / "celery.py",
            BACKEND_DIR / "config" / "settings" / "__init__.py",
            BACKEND_DIR / "config" / "settings" / "base.py",
            BACKEND_DIR / "config" / "settings" / "development.py",
            BACKEND_DIR / "config" / "settings" / "production.py",
            BACKEND_DIR / "apps" / "core" / "apps.py",
            BACKEND_DIR / "apps" / "core" / "database.py",
            PROJECT_ROOT / "database" / "scripts" / "check_supabase_connection.py",
        ]
        for path in py_files:
            self.assertTrue(path.is_file(), f"Missing expected file: {path}")
            source = path.read_text(encoding="utf-8")
            ast.parse(source, filename=str(path))

    def test_env_templates_do_not_expose_real_secrets_and_are_ignored(self) -> None:
        gitignore = (PROJECT_ROOT / ".gitignore").read_text(encoding="utf-8")
        self.assertIn(".env", gitignore)
        for env_example in [
            PROJECT_ROOT / ".env.example",
            BACKEND_DIR / ".env.example",
            PROJECT_ROOT / "frontend" / ".env.example",
        ]:
            self.assertTrue(env_example.is_file(), f"Missing {env_example}")
            content = env_example.read_text(encoding="utf-8")
            self.assertIn("SUPABASE_URL=", content)
            self.assertNotIn("eyJ", content)  # No real JWT tokens in example files

    def test_frontend_env_example_never_contains_service_role_or_b2_secrets(self) -> None:
        fe_env = (PROJECT_ROOT / "frontend" / ".env.example").read_text(encoding="utf-8")
        self.assertNotIn("SUPABASE_SERVICE_ROLE_KEY=", fe_env)
        self.assertNotIn("B2_APPLICATION_KEY=", fe_env)
        self.assertNotIn("DATABASE_URL=", fe_env)

    def test_frontend_uses_javascript_and_vite_with_no_typescript_or_socketio(self) -> None:
        fe_dir = PROJECT_ROOT / "frontend"
        self.assertTrue((fe_dir / "package.json").is_file())
        self.assertTrue((fe_dir / "vite.config.js").is_file())
        self.assertTrue((fe_dir / "index.html").is_file())
        self.assertTrue((fe_dir / "src" / "main.jsx").is_file())
        self.assertTrue((fe_dir / "src" / "App.jsx").is_file())
        self.assertTrue((fe_dir / "src" / "config" / "env.js").is_file())
        self.assertTrue((fe_dir / "src" / "config" / "supabase.js").is_file())
        self.assertTrue((fe_dir / "src" / "services" / "apiClient.js").is_file())
        self.assertTrue((fe_dir / "tests" / "phase1.test.mjs").is_file())

        pkg_text = (fe_dir / "package.json").read_text(encoding="utf-8").lower()
        self.assertNotIn("typescript", pkg_text)
        self.assertNotIn("socket.io", pkg_text)

        ts_files = [
            p
            for p in list(fe_dir.rglob("*.ts")) + list(fe_dir.rglob("*.tsx"))
            if "node_modules" not in p.parts
        ]
        self.assertEqual(ts_files, [], f"TypeScript files are disallowed per OD-02: {ts_files}")


class DatabaseConfigTests(unittest.TestCase):
    """Verify safe Supabase PostgreSQL configuration parsing."""

    def test_placeholder_detection(self) -> None:
        self.assertTrue(is_placeholder(""))
        self.assertTrue(is_placeholder("replace-with-db-password"))
        self.assertTrue(is_placeholder("https://your-project-ref.supabase.co"))
        self.assertFalse(is_placeholder("db.customhost.internal"))

    def test_parse_database_url_enforces_ssl_by_default(self) -> None:
        cfg = parse_database_url("postgresql://user_x:pass_x@db.host.local:6543/postgres")
        self.assertEqual(cfg["ENGINE"], "django.db.backends.postgresql")
        self.assertEqual(cfg["HOST"], "db.host.local")
        self.assertEqual(cfg["PORT"], "6543")
        self.assertEqual(cfg["NAME"], "postgres")
        self.assertEqual(cfg["OPTIONS"]["sslmode"], "require")

    def test_missing_credentials_reported_safely(self) -> None:
        clean_env = {
            k: v
            for k, v in os.environ.items()
            if not k.startswith("DATABASE_") and not k.startswith("POSTGRES_")
        }
        with patch.dict(os.environ, clean_env, clear=True):
            cfg = build_django_databases_config()
            self.assertEqual(cfg["default"]["ENGINE"], "django.db.backends.postgresql")
            ready, msg = has_live_db_credentials()
            self.assertFalse(ready)
            self.assertIn("not configured", msg)
            ok, conn_msg = verify_postgres_connectivity()
            self.assertFalse(ok)
            self.assertIn("not configured", conn_msg)


if __name__ == "__main__":
    unittest.main()
