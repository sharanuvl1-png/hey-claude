// Reel service worker: lets the app install on phones and open instantly.
// The page shell is network-first (so updates arrive); /api is never cached.
const CACHE = "reel-v1";
const SHELL = ["/", "/manifest.webmanifest", "/static/icon-192.png", "/static/icon-512.png"];
self.addEventListener("install", e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting())); });
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  const req = e.request, url = new URL(req.url);
  if (req.method !== "GET" || url.origin !== location.origin || url.pathname.startsWith("/api/")) return;
  e.respondWith(fetch(req).then(res => {
    if (res.ok && (url.pathname === "/" || url.pathname.startsWith("/static/"))) { const c = res.clone(); caches.open(CACHE).then(x => x.put(url.pathname === "/" ? "/" : req, c)); }
    return res;
  }).catch(() => caches.match(url.pathname === "/" ? "/" : req).then(r => r || caches.match("/"))));
});
