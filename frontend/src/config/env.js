/**
 * Reusable frontend environment configuration loader (JavaScript, ESM).
 *
 * Security rules:
 * - Reads public frontend keys (VITE_API_BASE_URL, VITE_SUPABASE_URL, VITE_SUPABASE_ANON_KEY).
 * - Never allow service-role keys, database passwords, or Backblaze B2 secrets in frontend config.
 * - Supports Vite's import.meta.env as well as Node process.env / explicit test env objects.
 */

const PLACEHOLDER_MARKERS = ["replace-with", "your-project-ref", "example"];

const FORBIDDEN_FRONTEND_KEYS = [
  "SUPABASE_SERVICE_ROLE_KEY",
  "VITE_SUPABASE_SERVICE_ROLE_KEY",
  "SUPABASE_JWT_SECRET",
  "DATABASE_URL",
  "POSTGRES_PASSWORD",
  "B2_APPLICATION_KEY",
  "B2_KEY_ID",
  "DJANGO_SECRET_KEY",
];

/**
 * Check whether an env value is empty or still contains a placeholder string.
 * @param {string | undefined | null} value
 * @returns {boolean}
 */
export function isPlaceholderValue(value) {
  if (!value || typeof value !== "string") {
    return true;
  }
  const normalized = value.trim().toLowerCase();
  if (!normalized) {
    return true;
  }
  return PLACEHOLDER_MARKERS.some((marker) => normalized.includes(marker));
}

function getDefaultEnvSource() {
  if (typeof import.meta !== "undefined" && import.meta.env) {
    return import.meta.env;
  }
  if (typeof process !== "undefined" && process.env) {
    return process.env;
  }
  return {};
}

/**
 * Resolve public frontend configuration from an explicit env source, Vite import.meta.env, or process.env.
 *
 * @param {Record<string, string | undefined>} [envSource]
 * @returns {{ apiBaseUrl: string, supabaseUrl: string, supabaseAnonKey: string, isSupabaseConfigured: boolean }}
 */
export function loadFrontendConfig(envSource) {
  const source = envSource ?? getDefaultEnvSource();

  for (const forbiddenKey of FORBIDDEN_FRONTEND_KEYS) {
    if (source[forbiddenKey]) {
      throw new Error(
        `Security violation: sensitive key "${forbiddenKey}" must never be exposed to frontend config.`
      );
    }
  }

  const readFirst = (...keys) => {
    for (const key of keys) {
      if (source[key] !== undefined && source[key] !== "") {
        return String(source[key]).trim();
      }
    }
    return "";
  };

  const apiBaseUrl =
    readFirst("API_BASE_URL", "VITE_API_BASE_URL", "REACT_APP_API_BASE_URL") ||
    "http://localhost:8000/api";
  const supabaseUrl = readFirst(
    "SUPABASE_URL",
    "VITE_SUPABASE_URL",
    "REACT_APP_SUPABASE_URL"
  );
  const supabaseAnonKey = readFirst(
    "SUPABASE_ANON_KEY",
    "VITE_SUPABASE_ANON_KEY",
    "REACT_APP_SUPABASE_ANON_KEY"
  );

  return {
    apiBaseUrl,
    supabaseUrl,
    supabaseAnonKey,
    isSupabaseConfigured:
      !isPlaceholderValue(supabaseUrl) && !isPlaceholderValue(supabaseAnonKey),
  };
}
