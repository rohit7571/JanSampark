# Testing & Quality Assurance Strategy — JanSampark

- **Source of Truth:** [SRS.md](./SRS.md) (Sections 5.1, 13, 18)

Testing is mandatory before any feature or development phase may be declared complete.

---

## 1. Testing Scope & Categories (SRS Section 13)

### 1.1 Functional Testing (SRS Section 13.1)
Verify that every approved module performs its intended business functions accurately:
- Unit tests and backend API tests across all Django apps (Models, Serializers, Services, Permissions, Views).
- Frontend component and workflow tests in React.js (forms, validation, loading/empty/error states, pagination, Hindi/English UI).
- End-to-end validation of core workflows: Contact import/consent/suppression, Template approval gating, Bulk Communication campaigns, Audio/Media lifecycle, Configurable Geographical Hierarchy, Issue verification workflow, Survey creation/submission, 7-stage Public Grievance workflow, Field Worker task tracking, Event management, Interactive Map filtering, Analytics & Exports, and Notifications.

### 1.2 Integration Testing (SRS Section 13.2)
Explicitly test integrations between:
1. **React.js and Django REST Framework** (HTTPS API contracts, error handling, token propagation).
2. **Django and Supabase** (PostgreSQL queries, migrations, Supabase Auth token verification, RLS enforcement, Supabase Realtime where used).
3. **Django / Celery and Backblaze B2** (S3-compatible uploads, validation, Signed URL generation, downloads, deletion).
4. **Django / Celery / Celery Beat and Redis** (task enqueueing, queue routing, retries, scheduling, caching).
5. **Celery and External Communication Providers** (SMS/DLT, RCS, Voice Calling, Email — sandbox/provider test verification and delivery-status webhook sync).

### 1.3 Performance Testing (SRS Sections 5.1 & 13.3)
Evaluate under defined test conditions:
- **Concurrent Users:** Initial concurrency testing target of **100 simultaneous active users**.
- **API Response Times:** Common API response **p95 under 500 ms**.
- **Dashboard Loading:** Dashboard load **under 3 seconds**.
- **Database Query Performance:** Indexed lookups, N+1 query elimination, pagination efficiency.
- **Bulk Processing & Task Throughput:** Non-blocking API dispatch and Celery queue throughput under bulk communication/import loads.

### 1.4 Security Testing (SRS Section 13.4)
Evaluate and verify:
- **Authentication:** Supabase Auth token validation, expiration, logout invalidation, password recovery, optional MFA.
- **Authorization & RBAC:** Enforcement of all 5 roles across every protected API endpoint (including ensuring Public Users cannot access internal resources and deactivated users are blocked).
- **Area-Level Permissions:** Area Coordinators and Field Workers strictly restricted to assigned geographical areas.
- **PostgreSQL RLS Policies:** Direct database-level policy verification ensuring tenant/role/area isolation.
- **API Security:** Input validation, SQL injection protection, XSS/CSRF protections, rate limiting, and audit logging.
- **File Access Permissions:** Signed URL expiration, MIME/size validation, and prevention of unauthorized Backblaze B2 access.
- **Credential & Secret Hygiene:** Verify zero Supabase service-role or Backblaze B2 secrets appear in frontend bundles or version control.

### 1.5 User Acceptance Testing (UAT) (SRS Section 13.5)
- The client and authorized representatives validate the application against all approved SRS requirements and acceptance criteria (SRS Section 18) prior to production sign-off.

---

## 2. Production Acceptance Gate (SRS Section 18)

Initial production acceptance requires verified evidence that:

- All approved modules are implemented.
- Authentication and role-based permissions work correctly.
- Supabase database and Backblaze B2 storage integrations are functional.
- Communication provider integrations and background processing pass testing.
- Survey, grievance, field worker, and analytics workflows function accurately.
- Security testing and performance testing meet approved targets.
- Production deployment, technical documentation, and Client UAT are completed.

---

## 3. Pending Testing Decisions (`PENDING OWNER APPROVAL`)

1. Frontend test framework selection (e.g., Vitest / Jest + React Testing Library) and E2E browser testing tool (e.g., Playwright / Cypress).
2. Load/performance testing tool and exact test dataset profile for the 100-concurrent-user benchmark.
3. Minimum automated test coverage thresholds and CI merge-gate requirements.
4. Staging environment configuration for provider sandbox & UAT execution.
