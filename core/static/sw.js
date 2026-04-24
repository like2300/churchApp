const CACHE_NAME = 'dhavant-v1';
const ASSETS = [
    '/',
    '/static/css/style.css',
    '/static/js/tailwindcss.js',
    '/static/images/logo.png',
    '/static/images/bg.jpg'
];

self.addEventListener('install', (event) => {
    event.waitUntil(
        caches.open(CACHE_NAME).then((cache) => {
            return cache.addAll(ASSETS);
        })
    );
});

self.addEventListener('fetch', (event) => {
    event.respondWith(
        caches.match(event.request).then((response) => {
            return response || fetch(event.request);
        })
    );
});
