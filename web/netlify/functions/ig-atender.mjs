// Contesta un chat o un comentario puntual, en segundo plano (la llama ig-aviso).
import { conexion, conversacionDe, sena } from '../bot/instagram.mjs';
import { ajustes, atender } from '../bot/atender.mjs';
import { atenderComentario } from '../bot/comentarios.mjs';

export default async (req) => {
  const c = await conexion();
  if (!c || req.headers.get('x-base') !== sena(c)) return;
  const { persona, comentario } = await req.json().catch(() => ({}));
  const aj = await ajustes();
  if (comentario) return void console.log('comentario:', await atenderComentario(c, comentario, aj));
  if (!persona || (aj.instagram === 'apagado' && aj.comentarios !== 'activo')) return;
  const conv = await conversacionDe(c, persona);
  console.log('asesor:', conv ? await atender(c, conv, aj) : 'sin-chat');
};
export const config = { path: '/api/ig/atender', background: true, rateLimit: { windowLimit: 60, windowSize: 60, aggregateBy: ['ip', 'domain'] } };
