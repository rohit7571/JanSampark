# System Architecture — JanSampark

- **Source of Truth:** [SRS.md](./SRS.md) (Sections 2, 6, 7, 8, 9, 10, 11, 12)
- **Related Documents:** [Database.md](./Database.md), [API.md](./API.md), [Authentication.md](./Authentication.md), [Celery-Redis.md](./Celery-Redis.md), [Storage.md](./Storage.md), [Deployment.md](./Deployment.md)

---

## 1. High-Level System Architecture

JanSampark uses a **4-tier modular architecture** (matching the `JAN SAMPARK | SYSTEM ARCHITECTURE` diagram in SRS Section 2.2):

1. **Presentation Layer:** React.js single-page/web application accessed by Super Administrators, Administrators, Area Coordinators, Field Workers, and Public Users across desktop, laptop, tablet, and mobile browsers.
2. **Application Layer:** Python + Django + Django REST Framework (served via Gunicorn) encapsulating business rules, input validation, RBAC/area-level authorization, REST APIs, and modular provider adapters.
3. **Data & External Services Layer:**
   - **Supabase:** PostgreSQL primary relational database, Supabase Auth, PostgreSQL Row Level Security (RLS), and Supabase Realtime (where required).
   - **Redis:** Celery message broker and application cache.
   - **Backblaze B2:** S3-compatible object storage for media files accessed via signed URLs.
   - **External Communication & Map Providers:** SMS, RCS, Voice Calling, Email providers, and OpenStreetMap tile/geographical data.
4. **Async Processing & Operational Layer:** Celery Workers and Celery Beat handling background and scheduled jobs, supported by Nginx, Docker, Cloudflare, Sentry, logging, and backup procedures.

```mermaid
flowchart TD
    subgraph PRES["1. Presentation Layer"]
        Users["Users: Super Admin • Admin • Area Coordinator • Field Worker • Public User"]
        React["React.js Web Application\nTailwind CSS • React Router • Recharts • Leaflet • Axios"]
        Users --> React
    end

    subgraph APP["2. Application Layer"]
        Nginx["Nginx Reverse Proxy\n(via Cloudflare DNS/CDN)"]
        DRF["Django + Django REST Framework (Gunicorn)\nBusiness Logic • Validation • Authorization • OpenAPI"]
        Adapters["Modular Provider Adapters\n(SMS / RCS / Voice / Email / B2 / Supabase)"]
        Nginx --> DRF
        DRF --> Adapters
    end

    subgraph DATA["3. Data & Services Layer"]
        Supa["Supabase\nPostgreSQL • Auth • RLS • Realtime"]
        Redis["Redis\nBroker • Cache"]
        B2["Backblaze B2\nS3-Compatible Object Storage"]
        Ext["External Providers\nSMS • RCS • Voice • Email • OpenStreetMap"]
    end

    subgraph ASYNC["4. Async Processing Layer"]
        Celery["Celery Workers\nsms_queue • rcs_queue • email_queue • calling_queue\nmedia_queue • reports_queue • notifications_queue"]
        Beat["Celery Beat\nScheduled & Recurring Tasks"]
        Beat --> Redis
        Redis --> Celery
    end

    React -->|"HTTPS REST API"| Nginx
    DRF --> Supa
    DRF --> Redis
    Adapters --> B2
    Adapters --> Ext
    Celery --> Supa
    Celery --> B2
    Celery --> Ext
```

> **Security Boundary (SRS Section 2.2 & 7.2):** Supabase is accessed through secured backend services; Supabase service-role credentials and Backblaze B2 private credentials are never exposed to the browser.

---

## 2. Frontend Architecture

- **Framework & Libraries:** React.js (**JavaScript** + **Vite** — approved `OD-02`/`OD-03`; TypeScript excluded), Tailwind CSS, React Router, Recharts, Leaflet (with OpenStreetMap), Axios.
- **Structure & Responsibilities:**
  - Role-aware navigation and dashboards tailored to user permissions (noting backend APIs independently enforce authorization).
  - Responsive layouts for desktop, laptop, tablet, and mobile browsers.
  - Bilingual UI support for Hindi and English (SRS Section 5.4).
  - Browser-based audio recording and media preview/playback interfaces.
  - Interactive Leaflet maps displaying factual geographical areas, public issues, verified reports, and grievance locations.
  - Pending frontend architectural details (state management, i18n library, TypeScript decision) are tracked in [Decisions.md](./Decisions.md).

---

## 3. Backend Architecture

- **Framework:** Python, Django, Django REST Framework (DRF), served by Gunicorn behind Nginx.
- **Modular App Structure:** Separated by business responsibilities (Authentication/Users, Contacts, Templates, Communication channels, Audio/Media, Constituencies, Ground Intelligence, Surveys, Grievances, Field Workers, Events, Analytics, Notifications, System Settings).
- **Layer Separation:** Clear separation between Models, Serializers, Views, URLs, Services (business logic), Permissions (RBAC + area scope), Celery Tasks, and Tests.
- **Provider Abstraction (SRS Section 11):** External SMS, RCS, Voice, and Email providers must be integrated behind modular adapter interfaces so providers can be swapped without major core application changes.

---

## 4. Database & Authentication Architecture

- **Primary Database:** Supabase PostgreSQL with normalized relational tables, UUIDs where appropriate, foreign-key constraints, indexes, `created_at`/`updated_at` timestamps, audit logs, and status-history tables.
- **Authentication:** Managed by Supabase Auth (login, registration, logout, password recovery, session/token expiration, optional MFA).
- **Authorization Defense-in-Depth:**
  1. Django verifies Supabase JWT/access tokens on protected API endpoints.
  2. Django independently enforces RBAC (5 roles) and area-level permissions.
  3. PostgreSQL Row Level Security (RLS) provides database-level access control.
- **Realtime:** Supabase Realtime is approved where real-time updates are required (e.g., live job/notification/dashboard updates — *exact usage `PENDING OWNER APPROVAL`*).

---

## 5. Storage Architecture

- **Object Store:** Backblaze B2 accessed via its S3-compatible API from backend services.
- **Metadata Split:** Actual media binaries (images, audio, video, documents) reside in Backblaze B2; metadata (`media_files`, `media_categories`, `media_access_logs`, storage keys) resides in Supabase PostgreSQL.
- **Controlled Access:** File downloads and previews use time-limited Signed URLs generated only after Django verifies user permissions.

---

## 6. Background Processing Architecture

- **Broker & Scheduler:** Redis acts as Celery message broker and cache; Celery Beat triggers scheduled communications, reminders, and recurring tasks.
- **Logical Queues (SRS Section 8.2):** `sms_queue`, `rcs_queue`, `email_queue`, `calling_queue`, `media_queue`, `reports_queue`, `notifications_queue` (plus CSV/Excel contact/geo imports — queue routing `PENDING OWNER APPROVAL`).
- **Reliability Controls:** Retries with limits, failure tracking, duplicate prevention, provider rate-limit handling, delivery-status synchronization, and processing logs.

---

## 7. Data Flows

### 7.1 Synchronous API Request Flow

```mermaid
sequenceDiagram
    participant U as React.js Client
    participant N as Cloudflare / Nginx
    participant D as Django REST Framework
    participant S as Supabase (Auth + PostgreSQL + RLS)

    U->>N: HTTPS Request (Bearer Token)
    N->>D: Forwarded Request
    D->>S: Verify Token & Load User/Role/Area Scope
    D->>D: Validate Input & Check RBAC + Area Permissions
    D->>S: Query / Mutate PostgreSQL
    S-->>D: Result Set
    D-->>N: JSON Response
    N-->>U: HTTPS Response
```

### 7.2 Asynchronous Bulk Communication Flow

```mermaid
sequenceDiagram
    participant U as Authorized User
    participant D as Django API
    participant DB as Supabase PostgreSQL
    participant R as Redis Broker
    participant W as Celery Worker
    participant P as External Provider

    U->>D: Submit Bulk Campaign / Job
    D->>DB: Verify Consent, Suppress Opt-outs, Create Campaign & Pending Records
    D->>R: Enqueue Task to Channel Queue (sms/rcs/email/calling)
    D-->>U: 202/201 Job Queued (Non-blocking)
    R->>W: Dispatch Task
    W->>P: Send Batch (Rate-limited, Idempotent)
    P-->>W: Provider Response / Webhook Status
    W->>DB: Update Message & Delivery Report Status
```

---

## 8. External Integrations & Deployment Summary

- **External Integrations (SRS Section 11):** Supabase, Backblaze B2, SMS Provider, RCS Provider, Voice Provider, Email Provider, Cloudflare, Sentry, OpenStreetMap. *(Specific commercial communication providers are `PENDING OWNER APPROVAL`.)*
- **Deployment (SRS Section 12):** Containerized with Docker on Hostinger VPS, fronted by Cloudflare (DNS/CDN) and Nginx (reverse proxy/HTTPS), monitored via Sentry, and backed by automated CI/CD (GitHub) and documented database/media backup & restoration procedures. See [Deployment.md](./Deployment.md).
