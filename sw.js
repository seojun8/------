/**
 * PWA Service Worker - 캐시로 오프라인/빠른 로딩 지원
 */
const CACHE_NAME = 'gym-total-v1';
const ASSETS = [
  './',
  './index.html',
  './manifest.webmanifest',
  './src/css/style.css',
  './src/js/app.js',
  './data/programs-list.json',
  './data/equipment.json',
  './data/exercises.json',
  './data/muscles.json',
  './icons/icon-192.png',
  './icons/icon-512.png',
];

// 설치 시 정적 자산 캐시
self.addEventListener('install', (e) => {
  e.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(ASSETS)).then(() => self.skipWaiting())
  );
});

// 활성화 시 이전 캐시 삭제
self.addEventListener('activate', (e) => {
  e.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k)))
    ).then(() => self.clients.claim())
  );
});

// 요청 시 캐시 우선, 없으면 네트워크 (프로그램 JSON은 네트워크 우선으로 갱신)
self.addEventListener('fetch', (e) => {
  const url = new URL(e.request.url);
  if (url.origin !== location.origin) return;
  if (url.pathname.startsWith('/data/programs/')) {
    e.respondWith(fetch(e.request).catch(() => caches.match(e.request)));
    return;
  }
  e.respondWith(
    caches.match(e.request).then((cached) => cached || fetch(e.request).then((res) => {
      const clone = res.clone();
      if (res.ok && e.request.method === 'GET')
        caches.open(CACHE_NAME).then((cache) => cache.put(e.request, clone));
      return res;
    }))
  );
});
