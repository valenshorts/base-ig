// /api/avisos: activa las notificaciones en el celu de Valentín y le muestra quién lo espera. Pide la palabra secreta del panel.
import { avisar, clavePublica, esPanel, suscribir, TITULOS } from '../bot/avisos.mjs';
import { conexion } from '../bot/instagram.mjs';
import { ajustes, pendientes } from '../bot/atender.mjs';
import { deHoy } from '../bot/memoria.mjs';

const r = (status, b, tipo = 'application/json; charset=utf-8') => new Response(JSON.stringify(b), { status, headers: { 'content-type': tipo, 'cache-control': 'no-store' } });

export default async (req) => {
  const u = new URL(req.url);
  if (u.pathname.endsWith('/manifest')) {
    const k = /^[\w-]{20,64}$/.exec(u.searchParams.get('k') || '')?.[0];
    return r(200, {
      name: 'BASE avisos', short_name: 'BASE avisos', id: '/avisos', scope: '/avisos', start_url: '/avisos' + (k ? '?k=' + k : ''), display: 'standalone',
      background_color: '#0B0B0C', theme_color: '#0B0B0C', icons: [192, 512].map(n => ({ src: `/fotos/icono-${n}.png`, sizes: `${n}x${n}`, type: 'image/png' })),
    }, 'application/manifest+json');
  }
  if (!(await esPanel(req.headers.get('x-panel')))) return r(403, { error: 'Este link no es válido. Volvé a abrir el que te dio la página para conectar Instagram.' });
  if (req.method === 'POST') {
    try {
      const id = await suscribir((await req.json()).suscripcion);
      await avisar({ titulo: 'Listo, ya estás conectado', cuerpo: 'Te aviso por acá solo cuando el bot te necesite.', url: '/avisos', marca: 'prueba' }, { solo: id });
      return r(200, { ok: true });
    } catch (e) { return r(400, { error: String(e.message || e) }); }
  }
  const [c, aj, p, hoy] = await Promise.all([conexion(), ajustes(), pendientes(), deHoy()]);
  return r(200, {
    clave: await clavePublica(), conectado: !!c, modo: aj.instagram, hoy: { instagram: hoy.ig || 0, pedidos: hoy.pedidos || 0 },
    esperan: Object.values(p).sort((a, b) => b.t - a.t).map(x => ({ usuario: x.usuario, motivo: TITULOS[x.motivo] || 'Te necesitan', t: x.t })),
  });
};
export const config = { path: ['/api/avisos', '/api/avisos/manifest'], rateLimit: { windowLimit: 40, windowSize: 60, aggregateBy: ['ip', 'domain'] } };
