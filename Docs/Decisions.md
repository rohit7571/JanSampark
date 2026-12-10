# Architectural & Product Decisions — JanSampark

- **Source of Truth:** [SRS.md](./SRS.md) (`JanSampark (SRS).docx`, Version 1.0)

This document separates decisions explicitly established in the approved SRS from open matters requiring Project Owner confirmation. **No item marked `PENDING OWNER APPROVAL` may be assumed or treated as finalized during development.**

---

## 1. Decisions Explicitly Established by the SRS

| ID | Area | Established Decision | SRS Reference |
|---|---|---|---|
| D-01 | Product Scope | Centralized web-based communication & ground-level information management platform focused on documented public issues, development requirements, and authorized communication. | Sections 1.1, 1.4 |
| D-02 | Prohibited Profiling | Inferred political preference, caste, religion, sensitive personal profiling, automated voter profiling, and third-party election database acquisition are strictly prohibited/out of scope. | Sections 4.3, 4.8, 4.12, 10.4, 16 |
| D-03 | Initial Platforms | Desktop, laptop, tablet-compatible, and mobile-responsive web applications for initial release; native Android/iOS apps and offline sync are out of scope for initial release. | Sections 2.3, 16, 17 |
| D-04 | UI Languages | Initial UI must support **Hindi and English** interfaces. | Section 5.4 |
| D-05 | User Roles | Five RBAC roles: Super Administrator, Administrator, Area Coordinator, Field Worker, Public User. | Section 3 |
| D-06 | Frontend Stack | React.js, JavaScript / TypeScript, Tailwind CSS, React Router, Recharts, Leaflet (OpenStreetMap), Axios. | Sections 4.12, 6.1 |
| D-07 | Backend Stack | Python, Django, Django REST Framework, Gunicorn, OpenAPI-compatible API docs. | Sections 6.2, 9 |
| D-08 | Database & Auth | Supabase PostgreSQL (primary relational DB), Supabase Auth, PostgreSQL RLS, Supabase Realtime (where required). | Sections 6.3, 7 |
| D-09 | Credential Boundary | Supabase service-role credentials and private storage credentials must never be exposed in frontend code; Django independently enforces API authorization. | Sections 2.2, 4.15, 7.2 |
| D-10 | Media Storage | Backblaze B2 via S3-compatible API and Signed URLs for binaries; metadata stored in Supabase PostgreSQL (no media binaries in PostgreSQL). | Sections 4.5, 6.4 |
| D-11 | Background Jobs | Celery, Redis (broker & cache), Celery Beat with modular external communication adapters. | Sections 6.2, 8, 11 |
| D-12 | Deployment Stack | Hostinger VPS, Docker, Nginx, Cloudflare (DNS/CDN), GitHub, Sentry. | Sections 6.5, 12 |
| D-13 | Geographical Hierarchy | Configurable `State → District → Assembly Constituency` branching into Rural (`Block → Panchayat → Village`) or Urban (`Municipal Body → Ward → Locality`). | Section 4.6 |
| D-14 | Location Tracking | Field worker location tracking must NOT be enabled by default. | Section 4.10 |
| D-15 | Performance Targets | Common API `p95 < 500 ms`; dashboard load `< 3 s`; initial concurrency test of `100` simultaneous active users. | Section 5.1 |
| D-16 | Development Phases | 16 sequential development phases from Requirement Analysis through Documentation & Final Handover. | Section 14 |

---

## 2. Decisions Approved by the Project Owner

| ID | Date | Area | Approved Decision | Pending Boundary |
|---|---|---|---|---|
| OD-01 | 6 December 2026 | Visual Design Direction (Ocean Theme Smoke & Glow) | Approved **Ocean Theme with Double-Layer Glassmorphism and subtle smoke effects**: subtle, visible ocean-blue/cyan/turquoise background smoke with smooth, slow, lightweight, non-distracting movement; **no moving smoke inside dashboard cards** (subtle ocean-blue glow and soft inner lighting only); double-layer glassmorphism (outer translucent glass layer + inner glass layer with separate transparency/depth, soft borders, controlled blur, subtle lighting, avoiding excessive blur/glow/transparency); strict readability/contrast in light and dark modes, lightweight animations, and reduced-motion accessibility support (see [UI-UX.md](./UI-UX.md)). | Complete Ocean Theme color palette, exact color tokens, gradients, opacity values, blur values, animation timings, and component-specific styling remain `PENDING OWNER APPROVAL` (`DEC-04`). |
| OD-02 | 10 December 2026 | Frontend Language & Supabase Architecture | Approved **React.js** as frontend framework, **JavaScript** (not TypeScript — resolves language choice in `DEC-01`; no `.ts`/`.tsx` files or TypeScript tooling), and the **Supabase-based architecture** from the original SRS (Supabase PostgreSQL, Supabase Auth, PostgreSQL RLS, and Supabase Realtime where required; no Socket.IO). | Build tool resolved separately in `OD-03`. |
| OD-03 | 10 December 2026 | Frontend Build Tool (Vite) & Python Runtime | Approved **Vite** as the frontend build tool (final approved frontend foundation: **React.js + JavaScript + Vite**; TypeScript explicitly not approved). Confirmed **Python 3.15.2** remains unchanged. | Complete Ocean Theme tokens (`DEC-04`) and remaining `DEC-02`–`DEC-15` remain `PENDING OWNER APPROVAL`. |
| OD-04 | 10 December 2026 | Frontend Option F1 (Pure-WASM / Pure-JS Build Config) | Approved pure-WASM/pure-JS Vite build configuration on Windows: `rollup` overridden with `@rollup/wasm-node@4.70.2`, `esbuild` overridden with `esbuild-wasm@0.25.12`, and Tailwind CSS v4 (`@tailwindcss/vite`) migrated to Tailwind CSS v3 (`tailwindcss@3.4.19`, `postcss@8.5.34`, `autoprefixer@10.7.1`). Verified `npm run test` (`6/6`) and `vite build` (`dist/` built in `3.11s`) with zero `.node`/`.exe` binaries and zero native install scripts approved. | Ocean Theme tokens (`DEC-04`) remain `PENDING OWNER APPROVAL`; Option F1 applies WASM overrides across environments unless split later. |

---

## 3. Open Decisions Requiring Owner Approval

All items below are **`PENDING OWNER APPROVAL`**:

### 3.1 Technology & Language Choices
- **DEC-01 (RESOLVED by `OD-02` & `OD-03`, 10 December 2026):** Frontend programming language is approved as **JavaScript** (TypeScript excluded) and frontend build tool is approved as **Vite** (**React.js + JavaScript + Vite**).
- **DEC-02 (`PENDING OWNER APPROVAL`):** External communication provider selections and credentials for **Bulk SMS** (including DLT registration/entity IDs/Sender IDs), **Bulk RCS**, **Automated Voice Calling**, and **Bulk Email** (SRS Sections 4.1, 11, 15).
- **DEC-03 (`PENDING OWNER APPROVAL`):** Push notification delivery mechanism/provider for "Supported Push Notifications" (SRS Section 4.14) and specific screens/events requiring **Supabase Realtime** (SRS Section 6.3).
- **DEC-04 (`PENDING OWNER APPROVAL`):** OpenAPI documentation library (e.g., `drf-spectacular`), frontend i18n library for Hindi/English, and remaining UI design-system specifications — specifically the complete Ocean Theme color palette (light/dark modes), exact color tokens, gradients, opacity values, blur values, animation timings, typography, wireframes, and component-specific styling (SRS Sections 5.4, 9, Phase 2; while the high-level Ocean Theme smoke/glow direction is approved in `OD-01`).

### 3.2 SRS Internal Discrepancies & Scope Clarifications
- **DEC-05 (`PENDING OWNER APPROVAL`):** **System Settings specification** — `System Settings` appears in SRS Section 1.4 (Scope), Section 3.1 (Super Admin), Section 7.1 (`system_settings`), and Section 9 (`/api/settings/`), but has no `4.x` functional specification in SRS Section 4. Exact configurable settings and rules need owner definition.
- **DEC-06 (`PENDING OWNER APPROVAL`):** **Interactive Map scope & boundary data** — Interactive Map is specified in SRS Section 4.12 but omitted from the Section 1.4 Scope bullet list; additionally, source/format of reliable geographical boundary datasets (GeoJSON/KML vs. point coordinates, given "Advanced GIS boundary management" is Out of Scope in Section 16) needs approval.
- **DEC-07 (`PENDING OWNER APPROVAL`):** **Municipal Body database modeling** — The SRS Geographical Hierarchy diagram (Section 4.6) includes `Municipal Body` in the Urban path (`Municipal Body → Ward → Locality`), whereas Section 7.1 proposed tables list `wards` and `localities` without a `municipal_bodies` table. Approval needed on adding `municipal_bodies` (or modeling urban body attributes).
- **DEC-08 (`PENDING OWNER APPROVAL`):** **Public User presentation & auth flow** — SRS Section 3.5 defines the `Public User` role (and Section 4.9 requires public status lookup via an authorized reference mechanism), while the System Architecture diagram's `PRESENTATION` box lists only internal roles + `Web Users`. Approval needed on whether Public Users authenticate via Supabase Auth, OTP, or anonymous submission + tracking reference IDs, and how public endpoints map to `/api/`.

### 3.3 Database, API & Security Specifications
- **DEC-09 (`PENDING OWNER APPROVAL`):** Finalized database schema (columns, data types, UUID PKs, FKs, indexes, soft-delete vs. hard-delete, data retention & erasure SLAs) across all 61 proposed tables (SRS Section 7.1).
- **DEC-10 (`PENDING OWNER APPROVAL`):** Exact API versioning (`/api/v1/` vs. `/api/`), pagination/filtering/error payload conventions, webhook endpoints for delivery status sync, and explicit endpoint mapping for Ground-Level Field Reports (SRS Section 4.7.2).
- **DEC-11 (`PENDING OWNER APPROVAL`):** Granular RBAC permission matrix (action-level permissions per role across all modules), MFA policy (optional vs. mandatory for Super Admin / Admin), token lifetimes, and API rate-limit thresholds.

### 3.4 Storage, Async Processing, Deployment & Testing
- **DEC-12 (`PENDING OWNER APPROVAL`):** Backblaze B2 upload pattern (backend proxy vs. presigned upload URLs), Signed URL expiry duration, max file sizes & allowed MIME types per category, and whether browser `WebM` audio requires server-side transcoding (`media_queue`) to `MP3`/`WAV` for Voice Calling providers.
- **DEC-13 (`PENDING OWNER APPROVAL`):** Celery retry policies/limits, dead-letter handling, provider batch/rate-limit parameters, queue assignment for CSV/Excel imports, and worker monitoring tooling.
- **DEC-14 (`PENDING OWNER APPROVAL`):** Hostinger VPS resource sizing, domain/subdomain routing, Cloudflare/Nginx SSL mode, staging environment requirement, GitHub Actions CI/CD pipeline design, and RPO/RTO backup retention targets.
- **DEC-15 (`PENDING OWNER APPROVAL`):** Frontend/E2E testing frameworks, performance testing toolset/dataset for the 100-user benchmark, and minimum code coverage gates.
