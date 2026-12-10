/**
 * Phase 1 JavaScript frontend foundation tests (runs natively via `node --test`).
 */

import test from "node:test";
import assert from "node:assert/strict";

import { isPlaceholderValue, loadFrontendConfig } from "../src/config/env.js";
import {
  createSupabaseClientConfig,
  initSupabaseClient,
} from "../src/config/supabase.js";
import {
  buildAuthHeaders,
  createApiClient,
  createApiClientConfig,
} from "../src/services/apiClient.js";

test("isPlaceholderValue detects empty and template values", () => {
  assert.equal(isPlaceholderValue(""), true);
  assert.equal(isPlaceholderValue("replace-with-supabase-anon-key"), true);
  assert.equal(isPlaceholderValue("https://your-project-ref.supabase.co"), true);
  assert.equal(isPlaceholderValue("https://abcxyz.supabase.co"), false);
});

test("loadFrontendConfig rejects forbidden backend secrets", () => {
  assert.throws(
    () =>
      loadFrontendConfig({
        SUPABASE_SERVICE_ROLE_KEY: "secret-role-key",
      }),
    /Security violation/
  );
});

test("loadFrontendConfig reads public env vars safely (including VITE_ prefix)", () => {
  const cfg = loadFrontendConfig({
    VITE_API_BASE_URL: "http://localhost:8000/api",
    VITE_SUPABASE_URL: "https://myproj.supabase.co",
    VITE_SUPABASE_ANON_KEY: "public-anon-value",
  });
  assert.equal(cfg.apiBaseUrl, "http://localhost:8000/api");
  assert.equal(cfg.isSupabaseConfigured, true);
  assert.throws(
    () => loadFrontendConfig({ VITE_SUPABASE_SERVICE_ROLE_KEY: "secret" }),
    /Security violation/
  );
});

test("createSupabaseClientConfig reports unconfigured for placeholder values", () => {
  const cfg = createSupabaseClientConfig({
    SUPABASE_URL: "https://your-project-ref.supabase.co",
    SUPABASE_ANON_KEY: "replace-with-supabase-anon-key",
  });
  assert.equal(cfg.configured, false);
  assert.throws(
    () => initSupabaseClient(() => ({}), {}),
    /not configured/
  );
});

test("initSupabaseClient calls injected createClientFn with public credentials", () => {
  let captured = null;
  const mockCreateClient = (url, key, options) => {
    captured = { url, key, options };
    return { client: true };
  };
  const client = initSupabaseClient(mockCreateClient, {
    SUPABASE_URL: "https://myproj.supabase.co",
    SUPABASE_ANON_KEY: "public-anon-value",
  });
  assert.deepEqual(client, { client: true });
  assert.equal(captured.url, "https://myproj.supabase.co");
  assert.equal(captured.key, "public-anon-value");
  assert.equal(captured.options.auth.persistSession, true);
});

test("API client config and auth headers work as expected", () => {
  const apiCfg = createApiClientConfig({ API_BASE_URL: "http://127.0.0.1:8000/api" });
  assert.equal(apiCfg.baseURL, "http://127.0.0.1:8000/api");
  assert.equal(buildAuthHeaders(null).Authorization, undefined);
  assert.equal(buildAuthHeaders("tok123").Authorization, "Bearer tok123");

  const mockAxios = { create: (cfg) => ({ instanceConfig: cfg }) };
  const client = createApiClient(mockAxios, { API_BASE_URL: "http://127.0.0.1:8000/api" });
  assert.equal(client.instanceConfig.baseURL, "http://127.0.0.1:8000/api");
});
