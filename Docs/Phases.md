# Development Phases — JanSampark

- **Source of Truth:** [SRS.md](./SRS.md) (Section 14)

JanSampark follows 16 sequential development phases defined in the approved SRS. **No phase may be skipped without explicit Project Owner approval**, and **no phase is currently marked complete** until verified against acceptance criteria.

---

## Phase Overview Table (SRS Section 14)

| Phase | Description (from SRS) | Current Status |
|---|---|---|
| Phase 1 | Requirement Analysis and System Planning | In Progress *(Documentation Foundation)* |
| Phase 2 | UI/UX Design | Not Started |
| Phase 3 | Database Architecture and Backend Foundation | Not Started |
| Phase 4 | Authentication and User Management | Not Started |
| Phase 5 | Contact and Template Management | Not Started |
| Phase 6 | Communication Modules | Not Started |
| Phase 7 | Audio and Media Management | Not Started |
| Phase 8 | Constituency Management | Not Started |
| Phase 9 | Ground-Level Intelligence | Not Started |
| Phase 10 | Survey and Grievance Management | Not Started |
| Phase 11 | Field Worker Management | Not Started |
| Phase 12 | Election Activity Management | Not Started |
| Phase 13 | Analytics and Reporting | Not Started |
| Phase 14 | Integration and Security Testing | Not Started |
| Phase 15 | Production Deployment | Not Started |
| Phase 16 | Documentation and Final Handover | Not Started |

---

## Detailed Phase Breakdown

### Phase 1: Requirement Analysis and System Planning
- **Objectives:** Establish documentation foundation from `JanSampark (SRS).docx`, identify inconsistencies, and resolve open owner decisions in [Decisions.md](./Decisions.md).
- **Dependencies:** Approved SRS (Version 1.0) and Project Owner clarifications.
- **Expected Deliverables:** Complete `README.md` and `docs/*.md` documentation suite; resolved `PENDING OWNER APPROVAL` items before Phase 2/3 kickoff.

### Phase 2: UI/UX Design
- **Objectives:** Design responsive desktop, laptop, tablet, and mobile-responsive web interfaces supporting Hindi and English across all 5 user roles.
- **Dependencies:** Phase 1 owner decisions on design system, language support, and Public User portal flow.
- **Expected Deliverables:** Approved wireframes, role-aware navigation structure, UI component specs, and accessibility review.

### Phase 3: Database Architecture and Backend Foundation
- **Objectives:** Finalize relational schema in Supabase PostgreSQL (61+ proposed tables), configure PostgreSQL RLS, scaffold modular Django + DRF architecture, configure Redis/Celery/Celery Beat, and define OpenAPI scaffolding.
- **Dependencies:** Phase 1 schema decisions (including `Municipal Body` modeling and column definitions).
- **Expected Deliverables:** Initialized Django project, versioned database migrations, RLS baseline policies, Celery/Redis worker setup, and `.env.example`.

### Phase 4: Authentication and User Management
- **Objectives:** Integrate Supabase Auth, backend token verification, session tracking, RBAC for all 5 roles, user activation/deactivation, and System Settings foundation.
- **Dependencies:** Phase 3 backend & database foundation; owner auth/MFA/public-user decisions.
- **Expected Deliverables:** `/api/auth/`, `/api/users/`, `/api/settings/` (if approved), RBAC permission classes, and auth tests.

### Phase 5: Contact and Template Management
- **Objectives:** Implement contact CRUD, CSV/Excel async import, authorized export, deduplication, consent & suppression management, and multi-channel template management.
- **Dependencies:** Phase 4 auth/RBAC; Phase 8 constituency links (or phased linkage) and Celery import queue.
- **Expected Deliverables:** `/api/contacts/`, `/api/templates/`, consent/suppression enforcement, and UI screens.

### Phase 6: Communication Modules
- **Objectives:** Implement modular provider adapters and async processing for Bulk SMS (with DLT/Sender ID), Bulk RCS Messaging, Bulk Calling, Bulk Email, scheduled campaigns, delivery-status sync, and Communication Dashboard.
- **Dependencies:** Phase 5 (contacts, consent, suppression, templates), Phase 7 (audio recordings for Bulk Calling), and owner selection of external providers.
- **Expected Deliverables:** `/api/communication/`, `/api/sms/`, `/api/rcs/`, `/api/calling/`, `/api/email/`, dedicated Celery queues, and Communication Dashboard.

### Phase 7: Audio and Media Management
- **Objectives:** Integrate Backblaze B2 (S3-compatible API + Signed URLs), metadata management in PostgreSQL, browser audio recording/playback, and file validation/permissions.
- **Dependencies:** Phase 3/4 backend & RBAC; owner storage limits/format decisions.
- **Expected Deliverables:** `/api/media/`, B2 storage service, `media_queue` tasks, audio recorder UI, and media library.

### Phase 8: Constituency Management
- **Objectives:** Implement configurable geographical hierarchy (`State → District → Assembly Constituency` into Rural `Block → Panchayat → Village` or Urban `Municipal Body → Ward → Locality`), geo data import, area coordinator/worker assignment, and base Leaflet map rendering.
- **Dependencies:** Phase 3 schema finalization and client-approved geographical datasets.
- **Expected Deliverables:** `/api/constituencies/`, configurable hierarchy management UI, and area assignment controls.

### Phase 9: Ground-Level Intelligence
- **Objectives:** Implement Public Issue Collection (11 categories, reported vs. verified distinction, status history, evidence) and Ground-Level Reporting (field worker submissions + coordinator/admin review), plus Interactive Map layer integration (Leaflet + OpenStreetMap).
- **Dependencies:** Phase 7 (evidence media), Phase 8 (geographical areas), Phase 11/4 (user/area scoping).
- **Expected Deliverables:** `/api/issues/`, field reporting endpoints/UI, and interactive issue/report map.

### Phase 10: Survey and Grievance Management
- **Objectives:** Implement Field Survey builder (8 question types, assignments, response collection, export) and Public Grievance Management (unique IDs, 7-stage workflow, return/clarification/reopen audit trail, public status lookup).
- **Dependencies:** Phase 4 (including Public User workflow), Phase 7 (attachments), Phase 8 (areas), Phase 14/Notification hooks.
- **Expected Deliverables:** `/api/surveys/`, `/api/grievances/`, audit-logged status transitions, and public submission/tracking UI.

### Phase 11: Field Worker Management
- **Objectives:** Implement field worker lifecycle, area/task assignments, task history, Field Worker Dashboard, and activity monitoring (ensuring location tracking remains disabled by default).
- **Dependencies:** Phase 4, Phase 8, Phase 9, Phase 10.
- **Expected Deliverables:** `/api/field-workers/`, `/api/tasks/`, and Field Worker Dashboard.

### Phase 12: Election Activity Management
- **Objectives:** Implement event creation, scheduling, locations, coordinator assignments, event media attachments, and event history.
- **Dependencies:** Phase 7 (media), Phase 8 (locations/areas), Phase 11/4 (coordinators).
- **Expected Deliverables:** `/api/events/` and event management UI.

### Phase 13: Analytics and Reporting
- **Objectives:** Implement role-scoped KPI dashboards (9 metrics), 7 analytical report categories, Notification Management (In-App, Email, Supported Push via `notifications_queue`), and async PDF/Excel/CSV report exports (`reports_queue`).
- **Dependencies:** Operational data from Phases 5–12.
- **Expected Deliverables:** `/api/analytics/`, `/api/notifications/`, Recharts dashboards, and export jobs.

### Phase 14: Integration and Security Testing
- **Objectives:** Execute comprehensive functional, integration, performance (`p95 < 500 ms`, `< 3 s` dashboard load, `100` concurrent users), security (RBAC, area scoping, RLS, Signed URLs, OWASP checks), and Client UAT validation.
- **Dependencies:** Completion of Phases 2–13.
- **Expected Deliverables:** Verified test suites, performance & security audit reports, and UAT sign-off.

### Phase 15: Production Deployment
- **Objectives:** Provision Hostinger VPS Docker stack, Nginx reverse proxy, Cloudflare DNS/CDN, HTTPS, Sentry monitoring, GitHub CI/CD pipeline, migrations, and verified backup/restoration runbooks.
- **Dependencies:** Phase 14 sign-off and production credentials/infrastructure access.
- **Expected Deliverables:** Live production deployment passing health checks and backup verification.

### Phase 16: Documentation and Final Handover
- **Objectives:** Finalize technical, API (OpenAPI), operational, backup/recovery, and user documentation and complete formal client handover.
- **Dependencies:** Phase 15 production deployment and UAT acceptance.
- **Expected Deliverables:** Finalized documentation package and Project Owner handover sign-off.
