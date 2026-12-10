# Database Architecture — JanSampark

- **Source of Truth:** [SRS.md](./SRS.md) (Sections 4.3, 4.5, 4.6, 4.7, 4.8, 4.9, 4.11, 7)
- **Primary Database Engine:** Supabase PostgreSQL with PostgreSQL Row Level Security (RLS)

> **Important Note:** SRS Section 7.1 states: *"The final schema will be established during database design."* Accordingly, this document records the exact table groups and names proposed in the SRS alongside SRS-mandated data attributes, hierarchy rules, and security constraints, without inventing unapproved columns or foreign-key designs. Unresolved schema decisions are marked `PENDING OWNER APPROVAL`.

---

## 1. Proposed Database Tables (SRS Section 7.1)

The SRS proposes **61 tables** organized into **11 logical groups**:

### 1.1 Authentication & Users (6 tables)
- `profiles`
- `roles`
- `permissions`
- `user_roles`
- `role_permissions`
- `user_sessions`

### 1.2 Contact Management (6 tables)
- `contacts`
- `contact_groups`
- `contact_group_members`
- `contact_imports`
- `contact_consent_records`
- `communication_suppressions`

### 1.3 Communication (9 tables)
- `communication_campaigns`
- `communication_recipients`
- `sms_messages`
- `rcs_messages`
- `email_messages`
- `calling_records`
- `delivery_reports`
- `communication_templates`
- `template_categories`

### 1.4 Media Management (3 tables)
- `media_files`
- `media_categories`
- `media_access_logs`

### 1.5 Geographical Management (8 tables)
- `states`
- `districts`
- `constituencies`
- `blocks`
- `panchayats`
- `villages`
- `wards`
- `localities`

*(See Section 2 below regarding `Municipal Body` from the SRS Geographical Hierarchy diagram.)*

### 1.6 Ground Intelligence (6 tables)
- `public_issues`
- `issue_categories`
- `issue_attachments`
- `issue_status_history`
- `field_reports`
- `report_attachments`

### 1.7 Survey Management (6 tables)
- `surveys`
- `survey_questions`
- `survey_options`
- `survey_assignments`
- `survey_responses`
- `survey_answers`

### 1.8 Grievance Management (5 tables)
- `grievances`
- `grievance_categories`
- `grievance_attachments`
- `grievance_assignments`
- `grievance_status_history`

### 1.9 Field Worker Management (4 tables)
- `field_workers`
- `field_assignments`
- `field_tasks`
- `task_history`

### 1.10 Election Activity Management (4 tables)
- `events`
- `event_locations`
- `event_assignments`
- `event_attachments`

### 1.11 Notifications & Auditing (4 tables)
- `notifications`
- `notification_preferences`
- `audit_logs`
- `system_settings`

---

## 2. Configurable Geographical Hierarchy (SRS Section 4.6)

From the `JAN SAMPARK | GEOGRAPHICAL HIERARCHY` diagram in SRS Section 4.6:

```mermaid
flowchart TD
    S["states (State)"] --> D["districts (District)"]
    D --> C["constituencies (Assembly Constituency)"]
    C -->|"Rural Administrative Path"| B["blocks (Block)"]
    B --> P["panchayats (Panchayat)"]
    P --> V["villages (Village / Local Area)"]
    C -->|"Urban Administrative Path"| MB["Municipal Body (table PENDING OWNER APPROVAL)"]
    MB --> W["wards (Ward)"]
    W --> L["localities (Locality)"]
```

- **Configurability Rule:** Do not assume every region follows an identical hierarchy. The administrative path must be configurable per constituency/region based on the region's official administrative structure.
- **Schema Gap (`PENDING OWNER APPROVAL`):** The SRS Geographical Hierarchy diagram includes `Municipal Body` in the urban path (`Municipal Body → Ward → Locality`), whereas SRS Section 7.1 lists `wards` and `localities` without a `municipal_bodies` table. How `Municipal Body` is modeled (e.g., adding `municipal_bodies` or an administrative-unit attribute) requires owner approval during database design.

---

## 3. Core Data Entities Explicitly Listed in the SRS

While full column specifications are deferred to database design, the SRS specifies key informational attributes for several domains:

- **Contacts (Section 4.3):** Contact ID, Name, Mobile Number, Email Address, Geographical Area, Created Date, Updated Date, Consent Status, Record Status. *(Prohibited: inferred political preference, caste, religion, or sensitive personal profiles.)*
- **Media Metadata (Section 4.5):** File ID, File Name, File Type, File Size, Storage Key (Backblaze B2 reference; no binary files stored in PostgreSQL), Uploaded By, Upload Date, File Category, Access Permission.
- **Public Issues (Section 4.7.1):** Issue ID, Issue Title, Issue Description, Category (11 SRS categories), Geographical Location, Submitted By, Submission Date, Supporting Images, Supporting Documents, Verification Status, Resolution Status (`Submitted`, `Under Review`, `Verified`, `In Progress`, `Resolved`, `Rejected`), plus distinction between reported and independently verified issues.
- **Ground-Level Reports (Section 4.7.2):** Report Title, Geographical Area, Report Category, Description, Photographs, Submission Date, Assigned Coordinator, Review Status.
- **Survey Responses (Section 4.8):** Survey ID, Response ID, Respondent Reference (where applicable), Geographical Area, Submitted By, Response Date, Answers, Verification Status.
- **Events (Section 4.11):** Event Title, Description, Date, Time, Location, Assigned Coordinator, Event Category, Status.
- **Grievance Audit Trail (Section 4.9 diagram):** Status history, Assigned owner, Timestamps, Review remarks, Resolution evidence.

---

## 4. Constraints, Indexes & Relational Standards

Derived from SRS Section 7.2 and Master Development Standards:

- Normalized relational structure with explicit **foreign-key constraints**.
- **UUID identifiers** where appropriate.
- **`created_at` and `updated_at` timestamps** maintained across core records.
- **Status-history & audit tables** (`issue_status_history`, `grievance_status_history`, `task_history`, `audit_logs`, `media_access_logs`) preserving transition accountability.
- **Duplicate prevention** constraints and indexes (e.g., contact deduplication, campaign/message idempotency, unique grievance IDs).
- **Database indexes** aligned to query patterns (geographical scoping, status filtering, consent/suppression checks, pagination).
- **Versioned database migrations** managed as part of the deployment pipeline (SRS Section 12.2).
- **Connection pooling** supported for scalability (SRS Section 5.2).

---

## 5. Row Level Security (RLS) & Database Security (SRS Section 7.2 & 10.2)

- **PostgreSQL RLS Policies:** Enforce row-level access based on user role and assigned geographical areas in addition to Django API authorization.
- **Credential Isolation:** Restricted database credentials; Supabase service-role credentials must never be exposed in frontend code.
- **Secure Connections:** TLS/SSL connection configuration between Django/Celery and Supabase PostgreSQL.
- **Backup & Recovery:** Scheduled database backups, verification, and documented restoration procedures (SRS Section 12.3).

---

## 6. Phase 1 Connection Configuration & Verification Process

- **Backend Config Helper:** [backend/apps/core/database.py](../backend/apps/core/database.py) reads `DATABASE_URL` or `POSTGRES_*` (`POSTGRES_HOST`, `POSTGRES_PORT`, `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_SSLMODE=require`) from `.env` or environment variables into Django's `DATABASES['default']` setting (`django.db.backends.postgresql`).
- **Verification Script:** [database/scripts/check_supabase_connection.py](../database/scripts/check_supabase_connection.py) performs a read-only `SELECT 1, version();` check over SSL without creating tables or printing credentials.
- **Current Live Status:** **PENDING** — No `.env` file or live Supabase credentials exist in the workspace/environment, and Python PostgreSQL drivers (`psycopg`/`psycopg2`) are not yet installed.

---

## 7. Pending Database Decisions (`PENDING OWNER APPROVAL`)

All unresolved schema details are recorded in [Decisions.md](./Decisions.md), including:

1. Final column definitions, types, nullability, and foreign-key relations across all 61 proposed tables (SRS Section 7.1).
2. Modeling of `Municipal Body` (`municipal_bodies` table vs. hierarchy attribute) for the Urban geographical path.
3. Exact mapping between Supabase `auth.users` and Django `profiles` / `user_sessions` / `roles`.
4. Soft-delete vs. hard-delete and personal-data anonymization/deletion policies (SRS Section 10.4).
5. PostGIS vs. standard coordinate/reference columns for geographical areas and Leaflet map pins (noting *"Advanced GIS boundary management"* is Out of Scope in SRS Section 16).
