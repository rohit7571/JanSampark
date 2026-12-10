# Documentation Changelog — JanSampark

All notable documentation changes are recorded in this file. Implementation progress is only recorded once verified.

---

## [1.0.5] — 2026-12-10

### Changed / Verified (Frontend Option F1)
- Implemented owner-approved **Frontend Option F1** (`OD-04`, dated **10 December 2026**):
  - Updated `frontend/package.json` to replace `@tailwindcss/vite` (v4) with `tailwindcss@^3.4.19`, `postcss@^8.5.34`, and `autoprefixer@^10.7.1`, and added `overrides` for `rollup` (`npm:@rollup/wasm-node@4.70.2`) and `esbuild` (`npm:esbuild-wasm@0.25.12`).
  - Updated `frontend/vite.config.js`, `frontend/src/index.css`, and added `frontend/postcss.config.js` and `frontend/tailwind.config.js`.
  - Verified clean reinstall (`0` vulnerabilities, `0` unreviewed install scripts, `0` Windows `.node`/`.exe` binaries in `frontend/node_modules`), `npm run test` (`6/6` pass), and `npm run build` (`vite build` succeeded in `3.11s`).
- Recorded `OD-04` in [Decisions.md](./Decisions.md) and updated [frontend/README.md](../frontend/README.md).

---

## [1.0.4] — 2026-12-10

### Added / Updated
- Recorded owner-approved **Vite** build tool (`OD-03`, dated **10 December 2026**) in [Decisions.md](./Decisions.md), [UI-UX.md](./UI-UX.md), [Architecture.md](./Architecture.md), and [README.md](../README.md), finalizing the frontend foundation as **React.js + JavaScript + Vite** (with Python `3.15.2` unchanged).
- Initialized React.js + JavaScript + Vite foundation inside `frontend/` and updated `frontend/README.md` and `backend/tests/test_phase1_structure.py`.
- Documented Windows Application Control block on `psycopg_binary` (`pq.cp315-win_amd64.pyd`) and PostgreSQL `libpq.dll` investigation.

---

## [1.0.3] — 2026-12-10

### Added / Updated
- Recorded owner-approved decisions (`OD-02`, dated **10 December 2026**) in [Decisions.md](./Decisions.md), [UI-UX.md](./UI-UX.md), [Architecture.md](./Architecture.md), and [README.md](../README.md): **React.js**, **JavaScript** (no TypeScript), and **Supabase architecture** (PostgreSQL, Auth, RLS, Realtime per SRS; no Socket.IO). Kept **Vite** / build tool selection `PENDING OWNER APPROVAL`.
- Added Phase 1 JavaScript frontend foundation modules (`frontend/src/config/env.js`, `frontend/src/config/supabase.js`, `frontend/src/services/apiClient.js`, `frontend/tests/phase1.test.mjs`) and updated `frontend/README.md` without assuming Vite.

---

## [1.0.2] — 2026-12-10

### Added (Phase 1 Foundation)
- Created root `.gitignore` and environment templates (`.env.example`, `backend/.env.example`, `frontend/.env.example`) with placeholder values only.
- Created modular `backend/` Django + DRF + Celery configuration skeleton (`manage.py`, `config/settings/{base,development,production}.py`, `config/urls.py`, `config/wsgi.py`, `config/asgi.py`, `config/celery.py`, `apps/core/database.py`, `requirements.txt`, `tests/test_phase1_structure.py`, `backend/README.md`).
- Created `frontend/` Phase 1 directory structure (`frontend/README.md`, `frontend/.env.example`, `frontend/src/config/README.md`, `frontend/src/services/README.md`); Vite build config and `.js`/`.ts` source files remain blocked pending owner approval of Vite and `DEC-01`.
- Created `database/README.md`, `database/scripts/check_supabase_connection.py`, and `deployment/README.md`.
- Updated `README.md` and `Docs/Database.md` with Phase 1 setup and safe Supabase verification instructions.

---

## [1.0.1] — 2026-12-06

### Updated
- Recorded Project Owner design decision (`OD-01`, dated **6 December 2026**) in [UI-UX.md](./UI-UX.md) and [Decisions.md](./Decisions.md): approved **Ocean Theme with Double-Layer Glassmorphism and subtle background smoke effects** (background smoke behavior, card glow without moving smoke, double-layer glassmorphism, readability/contrast in light & dark modes, lightweight performance, and reduced-motion support).
- Explicitly kept complete Ocean Theme color palette, exact color tokens, gradients, opacity values, blur values, animation timings, and component-specific styling marked as `PENDING OWNER APPROVAL` (`DEC-04`).

---

## [1.0.0] — 2026-12-06

### Added
- Created root [README.md](../README.md) with project overview, objectives, scope, approved technology stack, documentation index, source-of-truth rules, and development guidelines.
- Preserved original [JanSampark (SRS).docx](../JanSampark%20%28SRS%29.docx) at the project root (keeping original copy inside `Docs/`).
- Created [SRS.md](./SRS.md) faithfully transcribing `JanSampark (SRS).docx` (Version 1.0), including all 19 sections, tables, and 3 embedded diagrams (System Architecture, Geographical Hierarchy, Public Grievance Workflow) represented in Mermaid.
- Created complete Phase 1 documentation suite derived strictly from SRS Version 1.0:
  - [PRD.md](./PRD.md)
  - [Architecture.md](./Architecture.md)
  - [Database.md](./Database.md)
  - [API.md](./API.md)
  - [Authentication.md](./Authentication.md)
  - [Security.md](./Security.md)
  - [UI-UX.md](./UI-UX.md)
  - [Modules.md](./Modules.md)
  - [Celery-Redis.md](./Celery-Redis.md)
  - [Storage.md](./Storage.md)
  - [Deployment.md](./Deployment.md)
  - [Testing.md](./Testing.md)
  - [Phases.md](./Phases.md)
  - [Decisions.md](./Decisions.md)
  - [Changelog.md](./Changelog.md)

### Notes
- Unresolved technical, provider, schema, API, and design choices are explicitly marked `PENDING OWNER APPROVAL` in [Decisions.md](./Decisions.md).
- No application source code has been written and no dependencies have been installed.
