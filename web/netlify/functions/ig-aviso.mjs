// Aviso al instante de Instagram (/api/ig): dice que alguien escribió. No se confía en lo que trae: solo se toma quién
// escribió y ig-atender lee el chat de verdad por la API, así un aviso falso no puede hacer que el bot mande nada.
import { conexion, firmaBuena, sena } from '../bot/instagram.mjs';
import { guardarExtra } from '../bot/extra.mjs';

export default async (req) => {
  const u = new URL(req.url);
  if (req.method === 'GET') {
    const ok = u.searchParams.get('hub.mode') === 'subscribe' && u.searchParams.get('hub.verify_token') === 'asesor-base';
    return new Response(ok ? u.searchParams.get('hub.challenge') || '' : 'ok', { status: 200, headers: { 'content-type': 'text/plain' } });
  }
  const crudo = await req.text();
  const firma = await firmaBuena(crudo, req.headers.get('x-hub-signature-256'));
  if (firma === false) { console.warn('aviso sin la firma de Meta: no se atiende'); return new Response('EVENT_RECEIVED'); }
  let d = {}; try { d = JSON.parse(crudo); } catch {}
  const personas = new Set(), comentarios = new Set();
  for (const e of d.entry || []) for (const m of e.messaging || []) if (m.message && !m.message.is_echo && !m.message.is_deleted && /^\d{5,25}$/.test(m.sender?.id || '')) personas.add(m.sender.id);
  for (const e of d.entry || []) for (const x of e.changes || []) if (x.field === 'comments' && /^\d{5,25}$/.test(x.value?.id || '')) comentarios.add(x.value.id);
  const tareas = [...[...personas].map(persona => ({ persona })), ...[...comentarios].map(comentario => ({ comentario }))].slice(0, 6);
  // El audio y la historia que contesta vienen en el aviso; al releer el chat a veces Meta no los manda. Solo con la firma de Meta.
  if (firma) for (const e of d.entry || []) for (const m of e.messaging || []) if (personas.has(m.sender?.id)) await guardarExtra(m).catch(x => console.error('extra:', String(x)));
  const c = tareas.length ? await conexion() : null;
  if (c) await Promise.all(tareas.map(t => fetch(`${u.origin}/api/ig/atender`, { method: 'POST', headers: { 'content-type': 'application/json', 'x-base': sena(c) }, body: JSON.stringify(t) }).catch(e => console.error('aviso:', String(e)))));
  return new Response('EVENT_RECEIVED');
};
export const config = { path: '/api/ig', rateLimit: { windowLimit: 120, windowSize: 60, aggregateBy: ['ip', 'domain'] } };
