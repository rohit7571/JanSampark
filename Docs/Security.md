# Security & Privacy Specification — JanSampark

- **Source of Truth:** [SRS.md](./SRS.md) (Sections 4.3, 4.8, 4.10, 4.12, 7.2, 10, 16)
- **Related Documents:** [Authentication.md](./Authentication.md), [Database.md](./Database.md), [Storage.md](./Storage.md)

Security and privacy are core mandatory requirements across every layer of JanSampark.

---

## 1. Authentication & Session Security (SRS Section 10.1)

- Secure login via Supabase Auth.
- Cryptographic token verification on every protected Django API request.
- Session management (`user_sessions` tracking) and secure logout.
- Password recovery workflows and enforced access-token expiration.
- Optional multi-factor authentication (MFA) — role policy `PENDING OWNER APPROVAL`.

---

## 2. Authorization, RBAC & Area-Level Permissions (SRS Section 10.2)

- **Role-Based Access Control (RBAC):** Strict enforcement of the 5 approved roles (Super Administrator, Administrator, Area Coordinator, Field Worker, Public User).
- **Area-Level Permissions:** Area Coordinators and Field Workers are scoped to their assigned geographical areas across issues, reports, surveys, grievances, tasks, and analytics.
- **Restricted Administrative Access:** Public Users have zero access to internal administrative endpoints, records, or dashboards.
- **API-Level Authorization:** Independently enforced in Django REST Framework; never rely solely on frontend routing.
- **Database-Level PostgreSQL RLS:** Row Level Security policies on Supabase PostgreSQL enforce access boundaries at the data layer.

---

## 3. Application & Data Protection Controls (SRS Sections 7.2 & 10.3)

- **Transport Security:** End-to-end HTTPS communication (Cloudflare + Nginx TLS).
- **Secret Management:** Secure environment variables; `.env.example` maintained without real secrets; zero credentials committed to GitHub; Supabase service-role and Backblaze B2 private keys never exposed to frontend code.
- **Input Validation & Injection Prevention:** Strict DRF input validation; protection against SQL injection, Cross-Site Scripting (XSS), and Cross-Site Request Forgery (CSRF).
- **Rate Limiting:** API rate limiting to prevent abuse and brute-force attacks *(exact thresholds `PENDING OWNER APPROVAL`)*.
- **Secure Storage Access:** Restricted Backblaze B2 bucket access using backend-generated time-limited Signed URLs after permission checks.
- **Database Integrity:** Foreign-key constraints, restricted DB credentials, secure DB connections, and verified backup/recovery procedures.

---

## 4. Audit Logging & Traceability (SRS Sections 4.9, 7.1, 10.3)

- Centralized `audit_logs` table reviewed by Super Administrators (SRS Section 3.1).
- Domain-specific history tables (`issue_status_history`, `grievance_status_history`, `task_history`, `media_access_logs`) recording status transitions, assigned owners, timestamps, review remarks, and resolution evidence.
- All workflow transitions (such as grievance status changes and reopening closed grievances) must be permission-controlled and logged for accountability.

---

## 5. Privacy, Consent & Communication Suppression (SRS Sections 4.3, 8.3, 10.4)

JanSampark must implement privacy-by-design controls:

- **Data Minimization:** Collect only necessary personal information.
- **Privacy Notices:** Provide appropriate privacy notices where personal data is collected.
- **Consent Management:** Maintain auditable communication consent records (`contact_consent_records`) and verify consent prior to sending Bulk SMS, RCS, Voice Calls, or Emails.
- **Consent Withdrawal & Suppression:** Support straightforward consent withdrawal and maintain global/channel suppression and opt-out lists (`communication_suppressions`) enforced before any campaign dispatch.
- **Data Deletion:** Provide appropriate personal-data deletion/erasure mechanisms *(retention windows & purge workflow `PENDING OWNER APPROVAL`)*.
- **Access Restriction:** Restrict access to personal information strictly by role and geographical scope; avoid unauthorized personal-data sharing.

---

## 6. Regulatory Compliance (SRS Sections 4.1.1, 4.1.3, 8.3, 10.4)

The platform implementation must comply with:

- Applicable **Indian data protection regulations**.
- Applicable **telecommunications regulations** (including DLT integration/template & Sender ID rules for SMS, and telecom/consent rules for automated voice calling).
- Applicable **election-related regulations** and provider policies.

---

## 7. Explicit Prohibited Activities (SRS Sections 4.3, 4.8, 4.10, 4.12, 10.4, 16)

The following are strictly prohibited in JanSampark:

1. **No Political Preference Profiling:** Do not create inferred political preferences on contacts, surveys, or maps.
2. **No Sensitive Personal Profiling:** Do not collect or infer caste, religion, or other sensitive personal profiling attributes.
3. **No Automated Voter Profiling or Election DB Acquisition:** Explicitly out of scope (SRS Section 16).
4. **No Default Location Tracking:** Field worker location tracking must NOT be enabled by default; any future location feature requires a clearly defined purpose and explicit user consent (SRS Section 4.10).
5. **No Unverified Claims as Verified Facts:** Ground-Level Intelligence must clearly distinguish reported issues from independently verified information (SRS Section 4.7.1).
