/**
 * Frontend API client configuration & factory (JavaScript, ESM).
 *
 * Designed for Axios (approved in SRS Section 6.1) without introducing business endpoints in Phase 1.
 */

import { loadFrontendConfig } from "../config/env.js";

/**
 * Create base configuration for the Django REST Framework HTTP client.
 * @param {Record<string, string | undefined>} [envSource]
 * @returns {{ baseURL: string, headers: Record<string, string>, timeout: number }}
 */
export function createApiClientConfig(envSource) {
  const config = loadFrontendConfig(envSource);
  return {
    baseURL: config.apiBaseUrl,
    timeout: 15000,
    headers: {
      "Content-Type": "application/json",
      Accept: "application/json",
    },
  };
}

/**
 * Build request headers with an optional Supabase Auth Bearer access token.
 * @param {string | null | undefined} accessToken
 * @returns {Record<string, string>}
 */
export function buildAuthHeaders(accessToken) {
  const headers = {
    "Content-Type": "application/json",
    Accept: "application/json",
  };
  if (accessToken && typeof accessToken === "string" && accessToken.trim()) {
    headers.Authorization = `Bearer ${accessToken.trim()}`;
  }
  return headers;
}

/**
 * Create an Axios instance when axios is provided.
 * @param {{ create: Function }} axiosLib
 * @param {Record<string, string | undefined>} [envSource]
 */
export function createApiClient(axiosLib, envSource) {
  if (!axiosLib || typeof axiosLib.create !== "function") {
    throw new TypeError("axiosLib with a create() method is required.");
  }
  return axiosLib.create(createApiClientConfig(envSource));
}
