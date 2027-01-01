/* Private course asset proxy for the Data Engineering Mentor portal.
   Scope: /de-learning-path/ (GitHub Pages project site). */
"use strict";

const WORKER_URL = "https://de-mentor-gateway.data-engineering-mentor.workers.dev/";
const PROXY_PREFIX = new URL("./__private__/", self.registration.scope).pathname;
const DB_NAME = "dem-private-course-auth";
const STORE_NAME = "session";

function openAuthDb() {
  return new Promise((resolve, reject) => {
    const request = indexedDB.open(DB_NAME, 1);
    request.onupgradeneeded = () => request.result.createObjectStore(STORE_NAME);
    request.onsuccess = () => resolve(request.result);
    request.onerror = () => reject(request.error);
  });
}

async function saveToken(token, expiresAt) {
  const db = await openAuthDb();
  await new Promise((resolve, reject) => {
    const tx = db.transaction(STORE_NAME, "readwrite");
    tx.objectStore(STORE_NAME).put({ token, expiresAt }, "current");
    tx.oncomplete = resolve;
    tx.onerror = () => reject(tx.error);
  });
  db.close();
}

async function readToken() {
  const db = await openAuthDb();
  const value = await new Promise((resolve, reject) => {
    const request = db.transaction(STORE_NAME, "readonly")
      .objectStore(STORE_NAME).get("current");
    request.onsuccess = () => resolve(request.result || null);
    request.onerror = () => reject(request.error);
  });
  db.close();
  if (!value || !value.token || !value.expiresAt || value.expiresAt <= Date.now() + 15000) {
    return null;
  }
  return value.token;
}

async function clearToken() {
  const db = await openAuthDb();
  await new Promise((resolve, reject) => {
    const tx = db.transaction(STORE_NAME, "readwrite");
    tx.objectStore(STORE_NAME).delete("current");
    tx.oncomplete = resolve;
    tx.onerror = () => reject(tx.error);
  });
  db.close();
}

self.addEventListener("install", event => event.waitUntil(self.skipWaiting()));
self.addEventListener("activate", event => event.waitUntil(self.clients.claim()));

self.addEventListener("message", event => {
  const data = event.data || {};
  if (data.type === "SET_PRIVATE_COURSE_TOKEN" && typeof data.token === "string" &&
      Number.isFinite(data.expiresAt)) {
    event.waitUntil(saveToken(data.token, data.expiresAt)
      .then(() => event.ports[0]?.postMessage({ ok: true }))
      .catch(() => event.ports[0]?.postMessage({ ok: false })));
  } else if (data.type === "CLEAR_PRIVATE_COURSE_TOKEN") {
    event.waitUntil(clearToken()
      .then(() => event.ports[0]?.postMessage({ ok: true }))
      .catch(() => event.ports[0]?.postMessage({ ok: false })));
  }
});

function errorResponse(status, message) {
  return new Response(message, {
    status,
    headers: {
      "Content-Type": "text/plain; charset=utf-8",
      "Cache-Control": "no-store",
      "X-Content-Type-Options": "nosniff"
    }
  });
}

self.addEventListener("fetch", event => {
  const requestUrl = new URL(event.request.url);
  if (requestUrl.origin !== self.location.origin ||
      !requestUrl.pathname.startsWith(PROXY_PREFIX)) return;

  event.respondWith((async () => {
    if (event.request.method !== "GET" && event.request.method !== "HEAD") {
      return errorResponse(405, "Method not allowed");
    }

    const encodedKey = requestUrl.pathname.slice(PROXY_PREFIX.length);
    if (!encodedKey) return errorResponse(400, "Missing object key");

    let key;
    try {
      const parts = encodedKey.split("/");
      const decoded = parts.map(part => decodeURIComponent(part));
      if (decoded.some(part => !part || part === "." || part === ".." ||
          part.includes("/") || part.includes("\\") || /[\u0000-\u001f\u007f]/.test(part))) {
        return errorResponse(400, "Invalid object path");
      }
      key = decoded.join("/");
    } catch {
      return errorResponse(400, "Invalid URL encoding");
    }

    const token = await readToken().catch(() => null);
    if (!token) return errorResponse(401, "Authentication required");

    const target = WORKER_URL + key.split("/").map(encodeURIComponent).join("/") + requestUrl.search;
    const headers = new Headers();
    headers.set("Authorization", "Bearer " + token);
    const range = event.request.headers.get("Range");
    if (range) headers.set("Range", range);

    try {
      return await fetch(target, {
        method: event.request.method,
        headers,
        mode: "cors",
        credentials: "omit",
        cache: "no-store",
        redirect: "error"
      });
    } catch {
      return errorResponse(502, "Private course gateway is unavailable");
    }
  })());
});
