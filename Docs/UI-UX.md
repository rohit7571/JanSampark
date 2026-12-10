# UI/UX Requirements — JanSampark

- **Source of Truth:** [SRS.md](./SRS.md) (Sections 2.3, 3, 4, 5.4, 6.1, 16, 17)

> **Important Note:** The SRS specifies platform support, frontend technologies, functional dashboards, responsiveness, and bilingual requirements. On **6 December 2026**, the Project Owner approved the high-level **Ocean Theme with Double-Layer Glassmorphism and subtle background smoke** design direction (Section 6). However, the complete Ocean Theme color palette, exact color tokens, gradients, opacity values, blur values, animation timings, typography scale, wireframes, and component-specific styling remain `PENDING OWNER APPROVAL` in [Decisions.md](./Decisions.md).

---

## 1. Supported Platforms (SRS Section 2.3)

**Initial Release:**
- Desktop Web Application
- Laptop Web Application
- Tablet-Compatible Interface
- Mobile-Responsive Web Application

**Future Release (Out of Scope for Initial Release):**
- Android Application
- iOS Application

---

## 2. Approved Frontend Technologies (SRS Section 6.1)

| Technology | Purpose |
|---|---|
| **React.js** | Frontend application framework *(approved `OD-02`)* |
| **JavaScript** | Application development *(approved `OD-02`, 10 December 2026; TypeScript excluded)* |
| **Vite** | Frontend build tool *(approved `OD-03`, 10 December 2026)* |
| **Tailwind CSS** | Utility-first responsive styling |
| **React Router** | Client-side navigation and routing |
| **Recharts** | Analytical charts and visualizations |
| **Leaflet** | Interactive geographical maps (with OpenStreetMap) |
| **Axios** | HTTP client for Django REST API communication |

---

## 3. Role-Based Interfaces & Navigation (SRS Sections 2.2 & 3)

The React.js application must provide role-aware navigation and interfaces aligned with the 5 user roles:

- **Super Administrator:** Full administrative console (users, admin accounts, permissions, system settings, communication providers, geographical configurations, audit logs, system-wide analytics).
- **Administrator:** Operational dashboard (communications, contacts, templates, audio/media, surveys, grievances, field workers, events, reports).
- **Area Coordinator:** Area-scoped workspace (assigned areas, field worker coordination, report review, survey monitoring, grievance tracking, area-level reports).
- **Field Worker:** Mobile-friendly field interface (assigned areas, task dashboard, field report submission, survey collection, grievance registration, photo/document upload).
- **Public User:** Isolated public-facing interface (submit suggestions, local development issues, grievances; participate in authorized public surveys; check submission acknowledgement/status via reference mechanism).

---

## 4. Key Dashboard & Module UI Requirements (SRS Section 4)

- **Communication Dashboard (4.1.5):** Total jobs, SMS/RCS/Calling/Email statistics, successful & failed deliveries, pending jobs, and scheduled jobs.
- **Message & Template Previews (4.1.1, 4.1.2, 4.2):** Preview composed messages and multi-channel templates (text, images, buttons, links, attachments) before sending.
- **Browser Audio Recorder (4.4):** In-browser audio recording, playback/pause, preview, rename, and selection for voice campaigns.
- **Media Previews (4.5):** Previews for supported image, audio, video, and document files served via signed URLs.
- **Field Worker Dashboard (4.10):** Assigned Areas, Assigned Tasks, Pending Tasks, Completed Tasks, Submitted Surveys, Submitted Reports, Pending Reviews.
- **Interactive Map (4.12):** Leaflet + OpenStreetMap map displaying boundaries (where reliable), public issues, verified development reports, and grievance locations with category/area filters and detail views.
- **Analytics Dashboard (4.13):** 9 core KPI metrics + 7 report views + PDF/Excel/CSV export controls.

---

## 5. Language, Usability & Accessibility Requirements (SRS Section 5.4)

- **Bilingual Interface:** Must support **Hindi and English** interfaces (SRS Section 5.4). *(Note: Multilingual public interface beyond Hindi/English is listed under Future Enhancements in Section 17.)*
- **Responsive Design:** Seamless usability across desktop, laptop, tablet, and mobile browsers.
- **Consistent UI Components:** Reusable, consistent React + Tailwind components without unnecessary CSS duplication.
- **Clear States & Feedback:**
  - Loading indicators during asynchronous requests.
  - Meaningful, user-friendly error messages.
  - Clear empty states, confirmation dialogs for destructive/critical actions, form validation, search, filtering, and pagination for large datasets.
- **Operational Honesty:** Never present unimplemented features as completed or display fabricated statistics on production screens.

---

## 6. Approved Visual Design Direction (Owner Decision — 6 December 2026)

- **Design Direction:** Ocean Theme with Double-Layer Glassmorphism and subtle smoke effects.

### 6.1 Background Smoke Effect (Approved)
- Use subtle, visible ocean-inspired smoke in the background.
- Base the smoke visual palette on ocean blue, cyan, and turquoise tones.
- Smoke movement must be smooth, slow, and lightweight.
- The effect must remain visually elegant and non-distracting.

### 6.2 Card Effects (Approved)
- Do **not** use moving smoke inside dashboard cards.
- Cards must have only a subtle ocean-blue glow and soft inner lighting.
- Preserve content clarity and visual hierarchy.

### 6.3 Double-Layer Glassmorphism (Approved)
- Outer translucent glass layer.
- Inner glass layer with separate transparency and subtle visual depth.
- Soft borders, controlled blur, and subtle lighting.
- Avoid excessive blur, glow, or transparency.

### 6.4 Readability & Performance Constraints (Approved)
- Smoke and glow must never interfere with text, buttons, charts, tables, forms, or other content.
- Maintain sufficient contrast in both light and dark modes.
- Keep animations lightweight and performance-conscious.
- Respect reduced-motion accessibility preferences.

> **Approval Boundary:** Only the Ocean Theme smoke, card glow, and double-layer glassmorphism behavior above is approved. Complete color palette definitions, exact color tokens, gradients, opacity values, blur values, animation timings, and component-specific styling remain `PENDING OWNER APPROVAL`.

---

## 7. Pending UI/UX Decisions (`PENDING OWNER APPROVAL`)

1. Complete Ocean Theme color palette (light and dark modes), exact color tokens, gradients, opacity values, blur values, animation timings, typography scale, component-specific styling, and Phase 2 UI/UX wireframes/layouts.
2. i18n library selection and translation workflow for Hindi and English interfaces (including Devanagari font/RTL-free layout verification).
3. Component primitive/accessibility library choice (if any alongside Tailwind CSS) and WCAG conformance target.
4. Public User portal URL structure and UX flow (standalone public route vs. separate entry layout).
