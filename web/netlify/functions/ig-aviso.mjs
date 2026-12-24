// Aviso al instante de Instagram (/api/ig): dice que alguien escribió. No se confía en lo que trae: solo se toma quién
// escribió y ig-atender lee el chat de verdad por la API, así un aviso falso no puede hacer que el bot mande nada.
import { conexion, sena } from '../bot/instagram.mjs';

export default async (req) => {
  const u = new URL(req.url);
  if (req.method === 'GET') {
    const ok = u.searchParams.get('hub.mode') === 'subscribe' && u.searchParams.get('hub.verify_token') === 'asesor-base';
    return new Response(ok ? u.searchParams.get('hub.challenge') || '' : 'ok', { status: 200, headers: { 'content-type': 'text/plain' } });
  }
  const d = await req.json().catch(() => ({}));
  const personas = new Set();
  for (const e of d.entry || []) for (const m of e.messaging || []) if (m.message && !m.message.is_echo && !m.message.is_deleted && /^\d{5,25}$/.test(m.sender?.id || '')) personas.add(m.sender.id);
  const c = personas.size ? await conexion() : null;
  if (c) await Promise.all([...personas].slice(0, 5).map(p => fetch(`${u.origin}/api/ig/atender`, { method: 'POST', headers: { 'content-type': 'application/json', 'x-base': sena(c) }, body: JSON.stringify({ persona: p }) }).catch(e => console.error('aviso:', String(e)))));
  return new Response('EVENT_RECEIVED');
};
export const config = { path: '/api/ig', rateLimit: { windowLimit: 120, windowSize: 60, aggregateBy: ['ip', 'domain'] } };
