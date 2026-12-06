# API Specification Overview — JanSampark

- **Source of Truth:** [SRS.md](./SRS.md) (Sections 5.1, 6.2, 9, 10)
- **Framework:** Python, Django, Django REST Framework (DRF)
- **Documentation Standard:** OpenAPI-compatible documentation tools (SRS Section 9)

> **Important Note:** SRS Section 9 defines **proposed API groups** and core security/performance requirements. Exact endpoint paths, HTTP methods, request/response schemas, pagination/filtering parameters, and error payload formats have not yet been finalized and are marked `PENDING OWNER APPROVAL` in [Decisions.md](./Decisions.md). Do not invent or assume unapproved endpoint contracts.

---

## 1. Proposed API Groups (SRS Section 9)

| API Group Base Path | Responsibility (per SRS) | Primary Module(s) |
|---|---|---|
| `/api/auth/` | Authentication and user identity | User & Role Management |
| `/api/users/` | User management | User & Role Management |
| `/api/contacts/` | Contact management | Contact Management |
| `/api/templates/` | Template management | Template Management |
| `/api/communication/` | Communication management | Communication Management / Dashboard |
| `/api/sms/` | SMS operations | Bulk SMS |
| `/api/rcs/` | RCS operations | Bulk RCS Messaging |
| `/api/calling/` | Calling operations | Bulk Calling |
| `/api/email/` | Email operations | Bulk Email |
| `/api/media/` | Media management | Audio Recording & Media Management |
| `/api/constituencies/` | Geographical management | Constituency Management & Interactive Map |
| `/api/issues/` | Public issue management | Ground-Level Intelligence |
| `/api/surveys/` | Survey management | Field Survey Management |
| `/api/grievances/` | Grievance management | Public Grievance Management |
| `/api/field-workers/` | Field worker management | Field Worker Management |
| `/api/tasks/` | Task management | Field Worker Management |
| `/api/events/` | Event management | Election Activity Management |
| `/api/analytics/` | Reports and analytics | Analytics & Reporting |
| `/api/notifications/` | Notifications | Notification Management |
| `/api/settings/` | System settings | System Settings |

*(Note: Ground-level field reports in SRS Section 4.7.2 and public submission/status lookup endpoints in Sections 3.5 & 4.9 must be mapped cleanly into the relevant API groups once contracts are approved.)*

---

## 2. Authentication & Authorization Requirements (SRS Sections 4.15, 9, 10)

- **Authentication:** All protected APIs must verify authentication tokens issued via Supabase Auth.
- **Independent Backend Authorization:** Django REST Framework must independently enforce RBAC permissions (Super Administrator, Administrator, Area Coordinator, Field Worker, Public User) and geographical area-level scoping on every protected endpoint.
- **Public Endpoints Scope:** Any public-facing submission or grievance status-check endpoint (SRS Sections 3.5 & 4.9) must strictly isolate external public access from internal administrative data.
- **No Frontend-Only Security:** Frontend route guards never substitute for backend API permission checks.

---

## 3. API Design, Validation & Security Standards

From SRS Sections 5.1, 9, and 10.3:

- **Input Validation:** Strict serializer-level validation on all incoming payloads, file types, and query parameters.
- **Injection & Web Protections:** SQL injection prevention (parameterized ORM/queries), XSS protection, and CSRF protection where applicable.
- **Rate Limiting:** API throttling/rate limiting to protect endpoints from abuse (exact thresholds `PENDING OWNER APPROVAL`).
- **Non-Blocking Bulk Operations:** Bulk SMS, RCS, Calling, Email, CSV/Excel imports, media processing, and report exports must be dispatched asynchronously to Celery/Redis without blocking API responses.
- **Pagination, Filtering & Search:** Required for large datasets to sustain performance targets.
- **Audit Logging:** Sensitive administrative actions, role/permission changes, grievance/issue transitions, and data exports must be recorded in `audit_logs`.

---

## 4. Performance & Documentation Requirements

- **Latency Target (SRS Section 5.1):** Common API response **p95 under 500 ms** under defined test conditions (`100` simultaneous active users).
- **OpenAPI Documentation (SRS Section 9):** Maintain up-to-date OpenAPI-compatible API documentation (tooling choice, e.g., `drf-spectacular`, `PENDING OWNER APPROVAL`).

---

## 5. Pending API Decisions (`PENDING OWNER APPROVAL`)

1. API versioning strategy (e.g., `/api/v1/...` vs. `/api/...`).
2. Standardized JSON response envelope, error code structure, and pagination format.
3. OpenAPI generator package selection.
4. Webhook endpoint specifications for external SMS, RCS, Voice, and Email delivery callbacks.
5. Public User submission/status-lookup authentication model (anonymous reference token vs. authenticated public session) and rate-limiting rules.
6. Explicit endpoint mappings for Ground-Level Field Reports and Interactive Map queries.
