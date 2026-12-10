import { loadFrontendConfig } from "./config/env.js";

/**
 * Phase 1 Application Shell (JavaScript + React + Vite).
 * No Phase 2 dashboards, module UI, or fabricated business data are included.
 */
export default function App() {
  const config = loadFrontendConfig();

  return (
    <main className="min-h-screen flex items-center justify-center p-6 bg-slate-950 text-slate-100">
      <section className="w-full max-w-xl rounded-2xl border border-cyan-500/20 bg-slate-900/70 p-8 shadow-lg">
        <header className="mb-6">
          <p className="text-xs uppercase tracking-widest text-cyan-300">
            JanSampark &bull; Phase 1 Foundation
          </p>
          <h1 className="mt-2 text-2xl font-semibold text-white">
            Platform Initialization Ready
          </h1>
          <p className="mt-2 text-sm text-slate-300">
            React.js, JavaScript, and Vite foundation initialized per approved
            architecture. Theme tokens and Phase 2 UI screens remain pending
            owner approval.
          </p>
        </header>

        <dl className="space-y-3 text-sm border-t border-slate-800 pt-4">
          <div className="flex justify-between gap-4">
            <dt className="text-slate-400">API Base URL</dt>
            <dd className="font-mono text-slate-200">{config.apiBaseUrl}</dd>
          </div>
          <div className="flex justify-between gap-4">
            <dt className="text-slate-400">Supabase Client Config</dt>
            <dd className="font-mono text-slate-200">
              {config.isSupabaseConfigured ? "Configured" : "Pending local .env"}
            </dd>
          </div>
          <div className="flex justify-between gap-4">
            <dt className="text-slate-400">Visual Design Direction</dt>
            <dd className="text-slate-200">
              Ocean Theme (tokens pending DEC-04)
            </dd>
          </div>
        </dl>
      </section>
    </main>
  );
}
