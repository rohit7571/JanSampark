# Product Requirements Document (PRD) — JanSampark

- **Source of Truth:** [SRS.md](./SRS.md) (`JanSampark (SRS).docx`, Version 1.0)
- **Product Category:** Web-Based Communication & Ground-Level Information Management Platform

---

## 1. Product Overview

JanSampark is a centralized web-based platform enabling election candidates and their authorized teams to manage multi-channel public communication, collect structured constituency-level feedback, track local development requirements and public grievances, conduct field surveys, coordinate field workers, organize events, and generate area-wise analytics and map visualizations.

The product strictly focuses on documented public issues, development requirements, and authorized communication—prohibiting political preference profiling, sensitive personal-data profiling, or unauthorized voter targeting.

---

## 2. Product Vision

To develop a scalable, secure, and user-friendly platform that connects centralized communication management with structured ground-level information collection and reporting.

---

## 3. Product Objectives

From SRS Section 1.3:

1. Provide centralized bulk communication facilities across SMS, RCS, automated voice calling, and email.
2. Simplify contact and media management (including browser-based audio recording and Backblaze B2 object storage).
3. Enable structured collection of public feedback through surveys and issue/grievance reporting.
4. Manage configurable constituency-level geographical information across Rural and Urban administrative paths.
5. Allow field workers to submit structured field reports, survey responses, and public grievances with supporting evidence.
6. Track public grievances and development requirements from submission through verification, assignment, resolution, and closure.
7. Generate analytical reports, dashboards, and interactive map visualizations.
8. Enforce role-based access control (RBAC), area-level permissions, and database-level security.
9. Support future mobile application integration through modular RESTful APIs.
10. Maintain a horizontally and operationally scalable architecture for growing workloads.

---

## 4. Target Users & User Roles

### Intended Stakeholders (SRS Section 1.5)

Project Owner, Client, Project Manager, Software Developers, UI/UX Designers, Backend Developers, Frontend Developers, Database Administrators, Quality Assurance Engineers, and System Administrators.

### Platform User Roles (SRS Section 3)

| Role | Primary Purpose & Responsibilities |
|---|---|
| **Super Administrator** | Complete platform control: manage users and administrator accounts, configure system settings, manage communication providers, monitor platform activities, view system-wide analytics, manage permissions, review audit logs, and manage geographical configurations. |
| **Administrator** | Operational management: manage communication activities, contacts, templates, surveys, media files, and field workers; review public grievances; view analytical reports. |
| **Area Coordinator** | Regional coordination: manage assigned geographical areas, coordinate field workers, review submitted reports, monitor surveys, track public grievances, and generate area-level reports. |
| **Field Worker** | Ground execution: access assigned geographical areas, submit field reports, collect survey responses, register public grievances, upload supporting photographs/documents, and view/track assigned tasks. |
| **Public User** | External feedback submission: submit suggestions, report local development issues, submit grievances, participate in authorized public surveys, and check submission acknowledgements/status without internal administrative access. |

---

## 5. Major Capabilities & Modules

1. **Communication Management:** Bulk SMS (with DLT & Sender ID support), Bulk RCS Messaging (rich media, buttons, links), Bulk Calling (recorded audio campaigns), Bulk Email (templates & attachments), and a unified Communication Dashboard.
2. **Template Management:** Channel-aware reusable templates with categories, previews, search, status tracking, and external provider approval gating.
3. **Contact Management:** Individual and CSV/Excel bulk import/export, grouping, deduplication, contact history, communication consent tracking, and opt-out/suppression lists.
4. **Audio Recording:** Browser-based audio recording, upload, playback/preview, management, and voice-campaign selection (`MP3`, `WAV`, `M4A`, `WebM` subject to compatibility).
5. **Media Management:** Backblaze B2 object storage with PostgreSQL metadata for images, audio, video, and documents; previews, categorization, and permission-controlled signed URLs.
6. **Constituency Management:** Configurable geographical hierarchy (`State → District → Assembly Constituency` into Rural `Block → Panchayat → Village` or Urban `Municipal Body → Ward → Locality`), area imports, coordinator/worker assignments, and map integration.
7. **Ground-Level Intelligence:** Public Issue Collection across 11 development categories (distinguishing reported vs. independently verified issues) and structured Ground-Level Reporting with coordinator/admin review.
8. **Field Survey Management:** Survey builder supporting 8 question types, mandatory flags, area/worker assignments, response collection, verification status, and exports.
9. **Public Grievance Management:** Unique grievance IDs, categorization, area/admin assignment, full 7-stage traceable workflow with return/clarification/reopen paths, internal remarks, and public status lookup.
10. **Field Worker Management:** Worker lifecycle, area and task assignments, submission monitoring, activity history, and personal Field Worker Dashboard (with location tracking disabled by default).
11. **Election Activity Management:** Event creation, scheduling, locations, coordinator assignment, media attachments, and event history.
12. **Interactive Map:** Leaflet + OpenStreetMap visualization of boundaries (where reliable), public issues, verified development reports, and grievance locations with area/category filters.
13. **Analytics & Reporting:** Role-scoped dashboard statistics, 7 core analytical report types, and PDF/Excel/CSV export.
14. **Notification Management:** In-App, Email, and Supported Push Notifications for assignments, submissions, approvals, alerts, and scheduled reminders per user preferences.
15. **User & Role Management:** Supabase Auth lifecycle (registration, login, logout, password recovery, activation/deactivation, sessions, profiles) paired with Django authorization.
16. **System Settings:** Platform configuration *(listed in SRS Scope, DB tables, and API groups; detailed UI/functional rules `PENDING OWNER APPROVAL`)*.

---

## 6. Product Scope

### In Scope (Initial Release)

- All approved modules listed in Section 5 delivered as a responsive web application.
- Bilingual **Hindi and English** user interface support (SRS Section 5.4).
- Modular third-party provider adapters (SMS, RCS, Voice, Email).
- Containerized deployment on Hostinger VPS behind Nginx and Cloudflare.

### Out of Scope (SRS Section 16)

- Native Android and iOS mobile applications (planned as future enhancements).
- AI-powered predictive analytics and advanced automated decision-making.
- Third-party election database acquisition and automated voter profiling.
- Biometric identification and payment gateway integration.
- Advanced GIS boundary management and offline mobile synchronization.

### Future Enhancements (SRS Section 17)

Android/iOS apps, advanced geographical analytics, offline field-data collection, multilingual public interface, advanced reporting, additional communication channels, improved real-time dashboards, advanced media-processing, automated data-quality checks, and additional third-party integrations.

---

## 7. Supported Platforms

- **Initial Release:** Desktop Web Application, Laptop Web Application, Tablet-Compatible Interface, Mobile-Responsive Web Application.
- **Future Release:** Android Application, iOS Application.

---

## 8. Assumptions & Dependencies (SRS Section 15)

- Client provides necessary project information, approves geographical datasets, selects/configures external communication providers, and supplies required API credentials.
- Supabase provides PostgreSQL and authentication; Backblaze B2 provides object storage.
- External service availability depends on third-party providers; internet connectivity is required for normal operation.

---

## 9. Success & Acceptance Criteria (SRS Sections 5.1 & 18)

- **Performance Targets:** Common API response `p95 < 500 ms`; dashboard load `< 3 seconds`; initial concurrency test of `100` simultaneous active users.
- **Readiness Gate:** All approved modules implemented; auth and RBAC verified; Supabase, Backblaze B2, Redis/Celery, and communication provider integrations tested; survey, grievance, field worker, and analytics workflows validated; security and performance testing passed; production deployment, technical documentation, and Client UAT completed.
