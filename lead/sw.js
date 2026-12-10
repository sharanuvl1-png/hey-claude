// Leader Lab moved to https://sharanuvl1-png.github.io/leader-lab/. This empty worker replaces the old one
// at this address so it stops serving the old cached app, then removes itself.
self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith("leaderlab-")).map(k => caches.delete(k))))
    .then(() => self.registration.unregister()));
});
