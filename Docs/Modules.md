# Functional Modules Specification — JanSampark

- **Source of Truth:** [SRS.md](./SRS.md) (Sections 1.4, 3, 4, 7.1, 9)

This document catalogs every approved functional module in JanSampark, its responsibilities, SRS-defined data elements, workflows, and dependencies.

---

## Module Overview Matrix

| # | Module | SRS Ref | Primary Roles | Key Dependencies |
|---|---|---|---|---|
| 1 | Communication Management (SMS, RCS, Calling, Email, Dashboard) | 4.1 | Super Admin, Admin | Contacts, Templates, Audio, Celery/Redis, External Providers |
| 2 | Template Management | 4.2 | Super Admin, Admin | Media Management, External Provider Approval |
| 3 | Contact Management | 4.3 | Super Admin, Admin | Constituency Management, Celery (CSV/Excel import) |
| 4 | Audio Recording | 4.4 | Super Admin, Admin | Media Management (Backblaze B2) |
| 5 | Media Management | 4.5 | Super Admin, Admin, Field Worker | Backblaze B2, Supabase PostgreSQL |
| 6 | Constituency Management | 4.6 | Super Admin, Admin, Area Coordinator | Geographical datasets, OpenStreetMap/Leaflet |
| 7 | Ground-Level Intelligence (Issues & Field Reports) | 4.7 | Admin, Area Coordinator, Field Worker, Public User | Constituency, Media, Interactive Map, Notifications |
| 8 | Field Survey Management | 4.8 | Admin, Area Coordinator, Field Worker, Public User | Constituency, Field Workers, Analytics |
| 9 | Public Grievance Management | 4.9 | Admin, Area Coordinator, Field Worker, Public User | Constituency, Media, Notifications, Audit Logs |
| 10 | Field Worker Management | 4.10 | Super Admin, Admin, Area Coordinator, Field Worker | Constituency, Users, Surveys, Issues, Notifications |
| 11 | Election Activity Management | 4.11 | Admin, Area Coordinator | Constituency, Media, Notifications |
| 12 | Interactive Map | 4.12 | Super Admin, Admin, Area Coordinator, Field Worker | Leaflet, OpenStreetMap, Constituency, Issues, Reports, Grievances |
| 13 | Analytics & Reporting | 4.13 | Super Admin, Admin, Area Coordinator | All operational modules, Celery (`reports_queue`) |
| 14 | Notification Management | 4.14 | All authenticated roles | Celery (`notifications_queue`), Email/Push adapters |
| 15 | User & Role Management | 4.15 | Super Admin, Admin | Supabase Auth, PostgreSQL RLS |
| 16 | System Settings | 1.4, 7.1, 9 | Super Admin | `system_settings`, `/api/settings/` *(Section 4 spec `PENDING OWNER APPROVAL`)* |

---

## 1. Communication Management (SRS Section 4.1)

Centralized multi-channel communication hub backed by asynchronous Celery queues.

- **4.1.1 Bulk SMS:** Select permitted contacts, import numbers, compose/select templates, preview, submit/schedule bulk jobs, view status & delivery reports, track & retry eligible failures. Requires DLT integration (where applicable), Sender ID config, template validation, consent verification, communication history, and duplicate prevention.
- **4.1.2 Bulk RCS Messaging:** Text, image attachments, rich media, action buttons, clickable links, previews, template management, delivery status, failure tracking (dependent on device/operator/provider compatibility).
- **4.1.3 Bulk Calling:** Upload/select permitted numbers, select recorded audio, configure & schedule calling campaigns, track call status, maintain call history, view successful/unsuccessful calls, generate call reports. Must comply with telecom regulations and consent.
- **4.1.4 Bulk Email:** Compose subject/body, reusable templates, supported attachments, schedule delivery, send to authorized recipients, track delivery/bounce status, maintain history.
- **4.1.5 Communication Dashboard:** Displays total jobs, per-channel statistics (SMS, RCS, Calling, Email), successful/failed deliveries, pending jobs, and scheduled jobs.

## 2. Template Management (SRS Section 4.2)

- **Capabilities:** Create, edit, delete, save, categorize, preview, search, and manage status of multi-channel templates (text, images, buttons, links, media attachments).
- **Compliance Rule:** Templates requiring external provider/regulatory approval (e.g., DLT/RCS) must be approved before use in campaigns.

## 3. Contact Management (SRS Section 4.3)

- **Capabilities:** Add/edit/delete contacts, CSV/Excel import (async), authorized export, search, filter, group management, duplicate identification, contact history, communication consent management, and suppression/opt-out records.
- **SRS Fields:** Contact ID, Name, Mobile Number, Email Address, Geographical Area, Created Date, Updated Date, Consent Status, Record Status.
- **Privacy Restriction:** Must NOT create inferred political preference, caste, religion, or other sensitive personal profiles.

## 4. Audio Recording (SRS Section 4.4)

- **Capabilities:** Record audio in-browser, upload existing audio, preview, play/pause, rename, delete, download authorized recordings, and select recordings for voice campaigns.
- **Candidate Formats:** `MP3`, `WAV`, `M4A`, `WebM` (actual supported formats depend on browser/media-processing compatibility — `PENDING OWNER APPROVAL`).

## 5. Media Management (SRS Section 4.5)

- **Capabilities:** Upload images, audio, video, and documents to Backblaze B2; previews (where supported), downloads via signed URLs, deletion, categorization, metadata management, and access permission control.
- **SRS Metadata Fields:** File ID, File Name, File Type, File Size, Storage Key, Uploaded By, Upload Date, File Category, Access Permission.

## 6. Constituency Management (SRS Section 4.6)

- **Capabilities:** Add, edit, delete/deactivate, import, and search geographical areas; assign area coordinators and field workers; view area-wise reports; display areas on maps.
- **Hierarchy:** Configurable `State → District → Assembly Constituency` branching into Rural (`Block → Panchayat → Village`) or Urban (`Municipal Body → Ward → Locality`).

## 7. Ground-Level Intelligence (SRS Section 4.7)

### 7.1 Public Issue Collection (4.7.1)
- **11 SRS Categories:** Education, Healthcare, Roads, Electricity, Drinking Water, Agriculture, Employment, Sanitation, Transportation, Infrastructure, Other Development Issues.
- **Statuses:** `Submitted`, `Under Review`, `Verified`, `In Progress`, `Resolved`, `Rejected`.
- **Rule:** Platform must clearly distinguish between reported issues and independently verified information.
- **Capabilities:** Create, edit permitted records, review, verify, assign responsible personnel, update status, upload evidence, maintain activity history.

### 7.2 Ground-Level Reporting (4.7.2)
- **Capabilities:** Field workers submit structured reports (Title, Geographical Area, Category, Description, Photographs, Submission Date, Assigned Coordinator, Review Status); administrators review and approve reports.

## 8. Field Survey Management (SRS Section 4.8)

- **Capabilities:** Create/edit/activate/deactivate surveys; configure mandatory questions across 8 types (`Short Text`, `Long Text`, `Single Choice`, `Multiple Choice`, `Yes/No`, `Dropdown`, `Date`, `Numeric Response`); assign to areas and field workers; collect/view responses; export data; generate reports.
- **Rule:** Questions must remain focused on public issues and development feedback; sensitive political profiling is prohibited.

## 9. Public Grievance Management (SRS Section 4.9)

- **Capabilities:** Register grievances with unique IDs, categorize, assign areas & responsible administrators, upload supporting documents, update status, add internal remarks, record resolution details, view history, generate reports, and provide public submission status lookup via authorized reference mechanism.
- **7-Stage SRS Workflow:** `1 Submitted → 2 Initial Review → 3 Verification → 4 Assignment → 5 Action in Progress → 6 Resolution → 7 Closed`, with `Return / Reject` → `Clarification Requested` → `Resubmission` to `1 Submitted`, and authorized `Reopen` (with recorded reason) from `7 Closed` to `4 Assignment`.

## 10. Field Worker Management (SRS Section 4.10)

- **Capabilities:** Add/edit/activate/deactivate field workers, assign geographical areas and tasks, monitor submitted reports and surveys, review completed tasks, view activity history, generate worker activity reports.
- **Field Worker Dashboard:** Assigned Areas, Assigned Tasks, Pending Tasks, Completed Tasks, Submitted Surveys, Submitted Reports, Pending Reviews.
- **Privacy Rule:** Location tracking is disabled by default; any future location feature requires clear purpose and explicit user consent.

## 11. Election Activity Management (SRS Section 4.11)

- **Capabilities:** Create/edit events, schedule activities, manage locations, assign coordinators, maintain descriptions, upload event media, track status, and maintain event history.
- **SRS Fields:** Event Title, Description, Date, Time, Location, Assigned Coordinator, Event Category, Status.

## 12. Interactive Map (SRS Section 4.12)

- **Capabilities:** Powered by Leaflet + OpenStreetMap; displays geographical boundaries (where reliable data exists), submitted public issues, verified development reports, and grievance locations; supports category/area filtering and issue detail inspection.
- **Constraint:** Displays factual administrative and development information only—never inferred political preferences.

## 13. Analytics & Reporting (SRS Section 4.13)

- **Dashboard Statistics:** Total registered platform users, contacts, communication jobs, submitted surveys, public issues, grievances, field workers, completed field tasks, and pending reports.
- **Analytical Reports:** Area-wise development issues, category-wise complaints, survey response statistics, communication delivery reports, field worker activity reports, grievance resolution reports, and event activity reports.
- **Exports:** `PDF`, `Excel`, `CSV` using aggregated, access-controlled data.

## 14. Notification Management (SRS Section 4.14)

- **Triggers:** New grievance, new issue submission, survey assignment, task assignment, report approval, task completion, system alerts, scheduled reminders.
- **Channels:** In-App Notifications, Email Notifications, Supported Push Notifications—respecting role permissions and user preferences.

## 15. User & Role Management (SRS Section 4.15)

- **Capabilities:** Registration, login, logout, password recovery, user activation/deactivation, role assignment, permission management, session management, profile management, and account security settings via Supabase Auth + Django authorization.

## 16. System Settings (`PENDING OWNER APPROVAL`)

- **SRS Status:** Listed in Section 1.4 (Scope), Section 7.1 (`system_settings` table), and Section 9 (`/api/settings/`), and assigned to Super Administrator in Section 3.1 (configure system settings, manage communication providers). However, SRS Section 4 does not include a dedicated functional specification subsection for System Settings; detailed settings schemas and controls are `PENDING OWNER APPROVAL` in [Decisions.md](./Decisions.md).
