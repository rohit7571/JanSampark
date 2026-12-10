# JanSampark

**Web-Based Communication & Ground-Level Information Management Platform**

JanSampark is a centralized web-based platform designed to help election candidates and their authorized teams manage public communication, collect constituency-level feedback, understand local development requirements, track public grievances, run field surveys, and coordinate field activities across configurable geographical hierarchies.

> **Primary Source of Truth:** The approved Software Requirements Specification ([JanSampark (SRS).docx](./JanSampark%20%28SRS%29.docx), Version 1.0) is the primary source of truth for all project requirements, scope, roles, architecture, and technology choices. Unresolved technical and product decisions are tracked in [docs/Decisions.md](./docs/Decisions.md) as `PENDING OWNER APPROVAL`.

---

## Project Objectives

Derived from [docs/SRS.md](./docs/SRS.md) (Section 1.3):

- Provide centralized bulk communication facilities (SMS, RCS, automated voice calls, email).
- Simplify contact and media management.
- Enable structured collection of public feedback.
- Manage constituency-level geographical information.
- Allow field workers to submit reports and surveys.
- Track public grievances and development requirements.
- Generate analytical reports and dashboards.
- Provide role-based access and data security.
- Support future mobile application integration.
- Maintain a scalable architecture for increasing platform usage.

---

## Project Scope

### Approved Core Modules (SRS Sections 1.4 & 4)

- Communication Management (Bulk SMS, Bulk RCS Messaging, Bulk Calling, Bulk Email, Communication Dashboard)
- Template Management
- Contact Management
- Audio Recording
- Media Management (Backblaze B2 object storage + PostgreSQL metadata)
- Constituency Management (Configurable Rural/Urban geographical hierarchy)
- Ground-Level Intelligence (Public Issue Collection & Ground-Level Reporting)
- Field Survey Management
- Public Grievance Management
- Field Worker Management
- Election Activity Management
- Interactive Map (Leaflet & OpenStreetMap)
- Analytics & Reporting (PDF, Excel, CSV exports)
- Notification Management (In-App, Email, Supported Push Notifications)
- User & Role Management (5 RBAC roles)
- System Settings *(listed in SRS Scope, Database Tables, and API Groups; detailed functional specification pending owner approval)*

### User Roles

1. **Super Administrator**
2. **Administrator**
3. **Area Coordinator**
4. **Field Worker**
5. **Public User**

### Explicitly Out of Scope for Initial Release (SRS Section 16)

- Android and iOS native mobile applications
- AI-powered predictive analytics and advanced automated decision-making
- Third-party election database acquisition and automated voter profiling
- Biometric identification and payment gateway integration
- Advanced GIS boundary management and offline mobile synchronization

---

## Approved Technology Stack (SRS Section 6)

| Layer | Approved Technologies |
|---|---|
| **Frontend** | React.js, JavaScript (`OD-02`), Vite (`OD-03`), Tailwind CSS, React Router, Recharts, Leaflet (OpenStreetMap), Axios |
| **Backend** | Python, Django, Django REST Framework, Gunicorn |
| **Database & Auth** | Supabase PostgreSQL, Supabase Auth, PostgreSQL Row Level Security (RLS), Supabase Realtime (where required) |
| **Background Processing** | Celery, Redis, Celery Beat |
| **Object Storage** | Backblaze B2, S3-Compatible API, Signed URLs |
| **Deployment & Monitoring** | Hostinger VPS, Docker, Nginx, Cloudflare (DNS & CDN), GitHub, Sentry |

---

## Documentation Structure

```text
JanSampark/
├── README.md                    # Project overview, scope, stack, and doc index
├── JanSampark (SRS).docx        # Primary approved SRS source document (Version 1.0)
└── docs/
    ├── PRD.md                   # Product Requirements Document
    ├── SRS.md                   # Structured Markdown version of the approved SRS
    ├── Architecture.md          # System, backend, frontend, data, async & infra architecture
    ├── Database.md              # Proposed tables, geo hierarchy, RLS & schema constraints
    ├── API.md                   # Proposed DRF API groups, auth & OpenAPI requirements
    ├── Authentication.md        # Supabase Auth, sessions, token verification & Django RBAC
    ├── Security.md              # RBAC, RLS, privacy, consent/suppression & compliance rules
    ├── UI-UX.md                 # Platforms, responsiveness, roles, i18n & UI standards
    ├── Modules.md               # Detailed breakdown of all functional modules
    ├── Celery-Redis.md          # Queues, task categories, retries & rate-limit handling
    ├── Storage.md               # Backblaze B2, signed URLs, metadata & access control
    ├── Deployment.md            # Containerized VPS deployment, HTTPS, CI/CD & backups
    ├── Testing.md               # Functional, integration, performance, security & UAT plans
    ├── Phases.md                # 16 sequential development phases from the SRS
    ├── Decisions.md             # SRS-established decisions & PENDING OWNER APPROVAL items
    └── Changelog.md             # Documentation change history
```

---

## Source-of-Truth Rules

1. **Primary Authority:** [JanSampark (SRS).docx](./JanSampark%20%28SRS%29.docx) (Version 1.0) and explicit Project Owner approvals are the sole authoritative source of truth.
2. **No Assumed Decisions:** Items not finalized in the SRS (such as external communication providers, finalized database column schemas, or API request/response contracts) are documented in [docs/Decisions.md](./docs/Decisions.md) as `PENDING OWNER APPROVAL`.
3. **SRS Proposals vs. Finalized Contracts:** Proposed database tables (SRS Section 7.1), proposed API route groups (SRS Section 9), and proposed Celery queues (SRS Section 8.2) are preserved accurately as proposals until finalized and approved.
4. **Technology Stack Lock:** Do not alter, replace, or add core technologies outside the approved stack without explicit Project Owner approval.

---

## Development Guidelines

- **Follow Phased Execution:** Implement in the 16 sequential phases defined in [docs/Phases.md](./docs/Phases.md) without skipping phases without approval.
- **Inspect & Document First:** Review relevant `docs/` files and repository state before making changes.
- **Backend-Enforced Security:** Never rely solely on frontend route protection; enforce authentication (Supabase Auth token verification), RBAC, area-level permissions, and PostgreSQL RLS on the backend.
- **Credential Hygiene:** Never expose Supabase service-role keys, Backblaze B2 keys, or provider secrets in frontend code or commit credentials to GitHub.
- **Privacy & Compliance:** Do not implement inferred political preference, caste, religion, or sensitive voter profiling. Respect consent records, opt-out suppression lists, Indian telecom/DLT rules, and data protection requirements.
- **Verification Required:** Never claim a feature, test, or phase is complete without actual execution and verification.

---

## Repository Structure & Phase 1 Setup

```text
JanSampark/
├── .env.example                 # Root environment template (placeholders only)
├── .gitignore                   # Excludes .env, .venv, node_modules, build artifacts
├── README.md
├── JanSampark (SRS).docx        # Primary approved SRS source document (Version 1.0)
├── Docs/                        # Project documentation suite
├── backend/                     # Django + DRF + Celery foundation (see backend/README.md)
├── frontend/                    # React.js foundation (see frontend/README.md)
├── database/                    # DB connectivity check & Phase 3 migration prep
└── deployment/                  # Deployment preparation docs/configs
```

- **Backend Setup & Checks:** See [backend/README.md](./backend/README.md).
- **Frontend Setup & Pending Approvals:** See [frontend/README.md](./frontend/README.md).
- **Supabase Connection Verification:** Copy `.env.example` to `.env` with valid Supabase PostgreSQL credentials (never commit `.env`), then run:
  ```bash
  python database/scripts/check_supabase_connection.py
  ```
- **Phase 1 Configuration Tests:**
  ```bash
  python -m unittest discover -s backend/tests
  ```
