# JanSampark Frontend (React.js + JavaScript + Vite)

- **Source of Truth:** [Docs/UI-UX.md](../Docs/UI-UX.md) & [Docs/Decisions.md](../Docs/Decisions.md)
- **Approved Foundation (`OD-02` & `OD-03`, 10 December 2026):** React.js, **JavaScript** (TypeScript excluded), **Vite**, Tailwind CSS, React Router, Recharts, Leaflet (OpenStreetMap), Axios, and Supabase Auth / Supabase Realtime (per SRS; no Socket.IO).
- **Approved Visual Direction (`OD-01`, 6 December 2026):** Ocean Theme with Double-Layer Glassmorphism and subtle ocean-blue/cyan/turquoise background smoke (no moving smoke inside dashboard cards; subtle ocean-blue glow and soft inner lighting only; strict light/dark mode contrast and reduced-motion accessibility support).

## Phase 1 Implemented Foundation

- `frontend/package.json` & `frontend/vite.config.js` — React.js + JavaScript + Vite configuration with Option F1 pure-WASM overrides (`@rollup/wasm-node`, `esbuild-wasm`) for Windows Application Control compatibility.
- `frontend/postcss.config.js` & `frontend/tailwind.config.js` — Tailwind CSS v3 (`tailwindcss@^3.4.19`) + PostCSS + Autoprefixer configuration (content scanning `./index.html` and `./src/**/*.{js,jsx}`).
- `frontend/index.html`, `frontend/src/main.jsx`, `frontend/src/App.jsx`, `frontend/src/index.css` — Minimal Phase 1 shell using Tailwind v3 directives (no Phase 2 UI or fabricated data).
- `frontend/.env.example` — Public Vite environment template (`VITE_API_BASE_URL`, `VITE_SUPABASE_URL`, `VITE_SUPABASE_ANON_KEY` only; **never** service-role or Backblaze B2 secrets).
- `frontend/src/config/env.js` — Environment loader (`import.meta.env` / `process.env`) and secret-leakage guard.
- `frontend/src/config/supabase.js` — Reusable Supabase client configuration and factory (public `anon` key only).
- `frontend/src/services/apiClient.js` — Reusable Axios client configuration and auth header builder.
- `frontend/tests/phase1.test.mjs` — Native Node.js (`node --test`) verification suite.

## Remaining Approvals Before Phase 2

- **Ocean Theme Tokens (`DEC-04`):** Complete Ocean Theme color palette, exact color tokens, gradients, opacity values, blur values, and animation timings remain `PENDING OWNER APPROVAL`.

## Setup & Commands

```bash
cd frontend
npm install
npm run test
npm run build
npm run dev
```
