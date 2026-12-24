// Recibe la clave de Instagram desde /conectar y la guarda, solo si es de @basesuplementos.ar. Nunca la muestra.
import { conectar, conexion } from '../bot/instagram.mjs';
const r = (status, b) => new Response(JSON.stringify(b), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });

export default async (req) => {
  if (req.method === 'GET') { const c = await conexion().catch(() => null); return r(200, { conectado: !!c, ...(c ? { usuario: c.usuario, vence: new Date(c.vence).toISOString().slice(0, 10) } : {}) }); }
  if (req.method !== 'POST') return r(405, { error: 'Usá POST' });
  const { clave } = await req.json().catch(() => ({}));
  if (!/^[\w-]{60,600}$/.test(String(clave || '').trim())) return r(400, { error: 'Eso no parece una clave de Instagram. Copiala entera y pegala de nuevo.' });
  try { return r(200, { ok: true, ...(await conectar(String(clave).trim())) }); }
  catch (e) { console.error('conectar:', e.message); return r(400, { error: e.message }); }
};
export const config = { path: '/api/ig/conectar', rateLimit: { windowLimit: 6, windowSize: 60, aggregateBy: ['ip', 'domain'] } };
