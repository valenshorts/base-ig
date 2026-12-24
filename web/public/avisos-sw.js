// Recibe los avisos del bot en el celu y, al tocarlos, abre el chat de esa persona.
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('push', e => {
  let d = {}; try { d = e.data.json(); } catch {}
  e.waitUntil(self.registration.showNotification(d.titulo || 'BASE', { body: d.cuerpo || '', tag: d.marca || 'base', renotify: true, icon: '/fotos/icono-192.png', badge: '/fotos/icono-192.png', data: { url: d.url || '/avisos' } }));
});
self.addEventListener('notificationclick', e => { e.notification.close(); e.waitUntil(self.clients.openWindow(e.notification.data?.url || '/avisos')); });
