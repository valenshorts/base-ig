// Recibe la clave de Instagram desde /conectar y la guarda, solo si es de @basesuplementos.ar. Nunca la muestra.
import QR from 'qrcode-generator';
import { conectar, conexion } from '../bot/instagram.mjs';
import { llavePanel } from '../bot/avisos.mjs';
import { SITIO } from '../bot/pedido.mjs';
const r = (status, b) => new Response(JSON.stringify(b), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });

export default async (req) => {
  if (req.method === 'GET') { const c = await conexion().catch(() => null); return r(200, { conectado: !!c, ...(c ? { usuario: c.usuario, vence: new Date(c.vence).toISOString().slice(0, 10) } : {}) }); }
  if (req.method !== 'POST') return r(405, { error: 'Usá POST' });
  const { clave } = await req.json().catch(() => ({}));
  if (!/^[\w-]{60,600}$/.test(String(clave || '').trim())) return r(400, { error: 'Eso no parece una clave de Instagram. Copiala entera y pegala de nuevo.' });
  try {
    const c = await conectar(String(clave).trim());
    // Quien pegó la clave de BASE es Valentín: recién ahí se le muestra el link privado para activar los avisos en el celu
    const link = `https://${SITIO}/avisos?k=${await llavePanel()}`, q = QR(0, 'M');
    q.addData(link); q.make();
    return r(200, { ok: true, ...c, panel: { link, qr: q.createSvgTag({ cellSize: 5, margin: 12, scalable: true }) } });
  }
  catch (e) { console.error('conectar:', e.message); return r(400, { error: e.message }); }
};
export const config = { path: '/api/ig/conectar', rateLimit: { windowLimit: 6, windowSize: 60, aggregateBy: ['ip', 'domain'] } };
