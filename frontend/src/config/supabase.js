/**
 * Frontend Supabase configuration & client factory (JavaScript, ESM).
 *
 * Aligns with SRS Section 2.2, 6.3, and 7.2:
 * - Uses Supabase Auth & Supabase Realtime (where required) with the public anon key only.
 * - Never uses service-role credentials in browser code.
 */

import { loadFrontendConfig } from "./env.js";

/**
 * Build a safe Supabase client configuration object.
 * @param {Record<string, string | undefined>} [envSource]
 * @returns {{ url: string, anonKey: string, options: object, configured: boolean }}
 */
export function createSupabaseClientConfig(envSource) {
  const config = loadFrontendConfig(envSource);

  return {
    url: config.supabaseUrl,
    anonKey: config.supabaseAnonKey,
    configured: config.isSupabaseConfigured,
    options: {
      auth: {
        autoRefreshToken: true,
        persistSession: true,
        detectSessionInUrl: true,
      },
    },
  };
}

/**
 * Initialize a Supabase browser client using an injected createClient function
 * (e.g. from @supabase/supabase-js once frontend packages & build tool are installed).
 *
 * @param {Function} createClientFn
 * @param {Record<string, string | undefined>} [envSource]
 */
export function initSupabaseClient(createClientFn, envSource) {
  if (typeof createClientFn !== "function") {
    throw new TypeError("createClientFn must be a function.");
  }
  const supaConfig = createSupabaseClientConfig(envSource);
  if (!supaConfig.configured) {
    throw new Error(
      "Supabase public credentials (SUPABASE_URL / SUPABASE_ANON_KEY) are not configured."
    );
  }
  return createClientFn(supaConfig.url, supaConfig.anonKey, supaConfig.options);
}
