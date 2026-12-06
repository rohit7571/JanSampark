# Authentication & Authorization — JanSampark

- **Source of Truth:** [SRS.md](./SRS.md) (Sections 3, 4.15, 6.3, 7.1, 7.2, 10.1, 10.2)
- **Authentication Provider:** Supabase Auth
- **Application Authorization:** Django & Django REST Framework + PostgreSQL Row Level Security (RLS)

---

## 1. Supabase Auth Integration

Supabase Auth handles core identity and authentication workflows (SRS Sections 4.15, 6.3, 10.1):

- **User Registration:** Account onboarding and identity creation (onboarding/invite model for internal roles vs. public user signup `PENDING OWNER APPROVAL`).
- **Secure Login:** Credential verification via Supabase Auth returning short-lived access tokens and session credentials.
- **Secure Logout:** Session termination and token/session invalidation.
- **Password Recovery:** Secure password reset and recovery workflow via Supabase Auth.
- **Access-Token Expiration:** Enforce token expiration and refresh lifecycle.
- **Optional Multi-Factor Authentication (MFA):** Supported per SRS Section 10.1 (mandatory vs. optional policy per role `PENDING OWNER APPROVAL`).

---

## 2. User Activation, Deactivation & Account Management

From SRS Section 4.15 and Section 3.1:

- Super Administrators manage platform users, administrator accounts, roles, and permissions.
- Administrators and Super Administrators can activate/deactivate accounts (including Field Worker accounts per Section 4.10).
- Deactivated users must be blocked from accessing protected backend APIs regardless of whether a previously issued token has not yet expired.
- Users can manage their own profile and account security settings within permitted bounds.

---

## 3. Roles & Permissions (RBAC)

JanSampark enforces five approved roles (SRS Section 3):

1. **Super Administrator:** Full platform, user/admin account, system settings, communication provider, permission, audit log, geographical config, and system-wide analytics control.
2. **Administrator:** Communication activities, contacts, templates, surveys, grievance review, field worker management, media management, and analytical reports.
3. **Area Coordinator:** Assigned geographical areas, field worker coordination, report review, survey monitoring, grievance tracking, and area-level reporting.
4. **Field Worker:** Assigned geographical areas, field reports, survey collection, grievance registration, evidence uploads, and assigned task tracking.
5. **Public User:** Public submission interface (suggestions, local development issues, grievances, authorized public surveys, submission acknowledgements); strictly zero access to internal administrative data.

---

## 4. Session Management & Token Verification

- **Proposed Database Tables (SRS Section 7.1):** `profiles`, `roles`, `permissions`, `user_roles`, `role_permissions`, `user_sessions`.
- **Backend Token Verification:** Django authentication middleware/classes verify Supabase Auth tokens on every protected API request (validating signature, issuer/audience, expiration, and active user status).
- **Credential Safety:** Supabase service-role credentials must remain strictly on the backend and must never be exposed to React.js or client browsers (SRS Section 2.2 & 7.2).

---

## 5. Django Authorization & Area-Level Scoping

From SRS Sections 4.15 & 10.2:

- **Independent Enforcement:** Django must independently enforce authorization on all protected APIs; frontend route guards are UX conveniences only and never a security boundary.
- **RBAC + Area Scope:** Protected endpoints check both the user's role/permissions and geographical area assignments (e.g., Area Coordinators and Field Workers can only access data within their assigned geographical hierarchy).
- **Database Defense-in-Depth:** PostgreSQL RLS policies reinforce access restrictions at the database layer.

---

## 6. Pending Authentication Decisions (`PENDING OWNER APPROVAL`)

1. Public User access model: whether Public Users authenticate via Supabase Auth accounts, OTP/reference verification, or anonymous submission with tracking tokens.
2. Internal user onboarding flow: admin-invited accounts vs. self-registration with approval.
3. Whether MFA is required for Super Administrators and Administrators or optional across all roles.
4. Access-token lifetime, refresh-token rotation, idle session timeout, and concurrent session policies.
5. Granular permission matrix mapping every role to individual API actions across all modules.
