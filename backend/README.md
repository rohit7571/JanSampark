# JanSampark Backend (Django + Django REST Framework)

- **Source of Truth:** [Docs/SRS.md](../Docs/SRS.md) & [Docs/Architecture.md](../Docs/Architecture.md)
- **Approved Stack:** Python, Django, Django REST Framework, Gunicorn, Celery, Redis, Celery Beat, Supabase PostgreSQL

## Phase 1 Status

This directory contains the initial backend foundation only:
- Modular configuration package (`config/settings/`, `config/urls.py`, `config/wsgi.py`, `config/asgi.py`, `config/celery.py`)
- Core database connectivity & configuration helpers (`apps/core/database.py`)
- Backend environment template (`backend/.env.example`)
- Unpinned approved dependency list (`backend/requirements.txt` — exact version pins `PENDING OWNER APPROVAL`)
- Phase 1 configuration & structure tests (`tests/test_phase1_structure.py`)

**Not included in Phase 1 (scheduled for Phases 3–4+):**
- Business API endpoints, authentication middleware, RBAC permissions, database models, or migrations.

## Local Setup (Once Dependencies & `.env` Are Prepared)

1. Create and activate a Python virtual environment inside `backend/`.
2. Install approved dependencies from `requirements.txt`.
3. Copy `backend/.env.example` (or root `.env.example`) to `.env` and populate Supabase credentials.
4. Run configuration tests: `python -m unittest discover -s tests`
5. Verify Supabase PostgreSQL connectivity: `python ../database/scripts/check_supabase_connection.py`
