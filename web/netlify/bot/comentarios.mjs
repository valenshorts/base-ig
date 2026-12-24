// Comentario → mensaje privado. Si alguien pregunta un precio (o escribe la palabra que pide el video) en un posteo o
// reel, el bot le escribe por privado y contesta en público «te escribí por privado». Instagram deja mandar un solo
// mensaje por comentario, hasta 7 días después; si la persona contesta, sigue atender.mjs como en cualquier chat.
// Nace apagado: se prende con «comentarios» en auto/asesor.json (apagado, prueba o activo).
import { responder } from './cerebro.mjs';
import { claude, esperarIA } from './ia.mjs';
import { tienda, anotar, creditosDelMes, horaArg } from './memoria.mjs';
import { buscarPieza } from './piezas.mjs';
import { huella } from './atender.mjs';
import * as IG from './instagram.mjs';

const limpio = s => String(s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
const COMPRA = /\b(precio|precios|presio|cuanto|cuantos|sale|salen|info|link|lista|comprar|compro|pedir|envio|envios|mandan|stock|catalogo)\b/;
const EN_PUBLICO = ['Te escribí por privado 📩', 'Te lo mandé por mensaje 📩', 'Fijate en tus mensajes 📩'];

/** ¿Quiere comprar? Un chiste, un emoji o una opinión no se contestan solos: eso es charla de la comunidad. */
export const quiereComprar = (texto, palabra = '') => {
  const t = limpio(texto);
  return COMPRA.test(t) || (!!palabra && new RegExp(`\\b${limpio(palabra).replace(/[^a-z0-9ñ ]/g, '')}\\b`).test(t));
};

export async function atenderComentario(c, id, aj, { ahora = Date.now(), llm = claude } = {}) {
  if (!['prueba', 'activo'].includes(aj.comentarios)) return 'apagado';
  const s = tienda(), com = await IG.comentario(c.clave, id);
  const de = com.from || {}, usuario = de.username || com.username || '';
  if (!usuario || usuario === IG.CUENTA || String(de.id) === String(c.id)) return 'propio';
  if (aj.comentarios === 'prueba' && !aj.probar_con.includes(usuario)) return 'apagado';
  const t = Date.parse(com.timestamp || '') || ahora;
  if (t < c.desde || ahora - t > 6 * 864e5) return 'viejo';
  const pieza = await buscarPieza(com.media?.id).catch(() => null);
  if (!quiereComprar(com.text, pieza?.palabra)) return 'charla';
  const turno = await s.setJSON(`ig/turno/com-${id}`, { t: ahora }, { onlyIfNew: true });
  if (turno?.modified === false) return 'ya-contestado';
  if ((await creditosDelMes()) >= aj.tope_creditos_mes || (llm === claude && !(await esperarIA()))) { await s.delete(`ig/turno/com-${id}`); return 'reintentar'; }
  const r = await responder({ mensajes: [{ de: 'persona', texto: com.text }], contexto: { canal: 'comentario', primero: true, pieza, ahora: horaArg() }, llm });
  if (r.respaldo) { await s.delete(`ig/turno/com-${id}`); return 'reintentar'; }
  let texto = r.texto;
  if (r.pedido && !texto.includes(r.pedido.link)) texto += `\n\nTu pedido armado: ${r.pedido.link}`;
  const [parte] = IG.partir(texto), j = await IG.escribirPorComentario(c.clave, id, parte);
  if (j.recipient_id) {
    const k = `ig/chat/${j.recipient_id}`, memo = (await s.get(k, { type: 'json' }).catch(() => null)) || { enviados: [], textos: [], hoy: {} };
    await s.setJSON(k, { ...memo, enviados: [...memo.enviados, j.message_id].filter(Boolean).slice(-40), textos: [...(memo.textos || []), huella(parte)].slice(-40) });
  }
  await IG.contestarComentario(c.clave, id, EN_PUBLICO[Number(BigInt(String(id).replace(/\D/g, '') || 0) % 3n)]).catch(e => console.error('respuesta pública:', e.message));
  await anotar({ comentarios: 1, ig_ia: 1, creditos: r.creditos || 0, pedidos: r.pedido ? 1 : 0 }).catch(() => {});
  return 'contesto';
}

/** Por si no llegó el aviso: mira los comentarios de las últimas publicaciones que sumaron alguno. */
export async function revisarComentarios(c, aj, opciones) {
  if (!['prueba', 'activo'].includes(aj.comentarios)) return {};
  const s = tienda(), antes = (await s.get('ig/comentarios', { type: 'json' }).catch(() => null)) || {}, ahora = {}, hecho = {};
  for (const m of await IG.publicaciones(c.clave)) {
    ahora[m.id] = m.comments_count || 0;
    if (!m.comments_count || antes[m.id] === m.comments_count) continue;
    for (const x of await IG.comentariosDe(c.clave, m.id)) {
      const r = await atenderComentario(c, x.id, aj, opciones).catch(e => (console.error('comentario:', e.message), 'error'));
      hecho[r] = (hecho[r] || 0) + 1;
      if (['error', 'reintentar'].includes(r)) delete ahora[m.id];
    }
  }
  await s.setJSON('ig/comentarios', ahora);
  return hecho;
}
