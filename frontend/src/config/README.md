# Frontend Configuration Modules (JavaScript + Vite)

Implemented Phase 1 ES module configuration files:

- `env.js` — Reads public `VITE_API_BASE_URL`, `VITE_SUPABASE_URL`, and `VITE_SUPABASE_ANON_KEY` (via `import.meta.env` or `process.env`) and blocks sensitive backend keys (`SUPABASE_SERVICE_ROLE_KEY`, `DATABASE_URL`, `B2_*`).
- `supabase.js` — Builds the Supabase browser client config and initializes `@supabase/supabase-js` strictly with the public `anon` key.

Pending Phase 2:
- `theme.js` — Ocean Theme tokens once `DEC-04` is approved.
