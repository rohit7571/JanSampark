# Database Preparation — JanSampark

- **Primary Database:** Supabase PostgreSQL with Row Level Security (RLS)
- **Source of Truth:** [Docs/Database.md](../Docs/Database.md)

## Phase 1 Scope

In Phase 1:
- **No production tables, final schemas, or RLS policies are created** (scheduled for **Phase 3** after resolving `DEC-07` and `DEC-09` in [Docs/Decisions.md](../Docs/Decisions.md)).
- Only environment configuration templates and a safe, read-only connectivity verification script (`database/scripts/check_supabase_connection.py`) are provided.

## Structure

- `database/scripts/check_supabase_connection.py` — Read-only `SELECT 1` connectivity check against Supabase PostgreSQL using `DATABASE_URL` or `POSTGRES_*` environment variables with SSL enforced.
- `database/migrations/` — Reserved for database-level SQL/RLS scripts in Phase 3 (Django app migrations will reside in their respective backend apps).
