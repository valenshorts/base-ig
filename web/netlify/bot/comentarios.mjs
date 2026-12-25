// Comentario → mensaje privado. Si alguien pregunta un precio (o escribe la palabra que pide el video) en un posteo o
// reel, el bot le escribe por privado y contesta en público «te escribí por privado». Instagram deja mandar un solo
// mensaje por comentario, hasta 7 días después; si la persona contesta, sigue atender.mjs, aunque el resto de los chats
// esté en modo prueba. Se prende con «comentarios» en auto/asesor.json (apagado, prueba o activo). OK de Valentín: 24/12.
import { responder } from './cerebro.mjs';
import { claude, esperarIA } from './ia.mjs';
import { tienda, anotar, creditosDelMes, deHoy, horaArg } from './memoria.mjs';
import { buscarPieza } from './piezas.mjs';
import { huella } from './atender.mjs';
import * as IG from './instagram.mjs';

const limpio = s => String(s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/\s+/g, ' ').trim();
// Preguntas de compra. «¿Cuántos gramos de proteína tiene?» o «sale asado» son charla, no compra.
const COMPRA = new RegExp([
  /\b(precios?|presios?|cotizacion|catalogo|stock|cuotas|envios?|envian|mandan)\b/, /\b(comprar(?:la|lo|las|los)?|compro|encargar|pedir(?:la|lo|las|los)?)\b/,
  /\bcuantos? (?:me )?(?:sale|salen|cuesta|cuestan|vale|valen|esta|estan|es|son|queda|quedan|cobran|piden|seria|el|la|los|las|por|x|ese|esa|esos|esas|esto|este|eso|un|una|todo)\b/,
  /^\W*(?:y )?(?:a )?cuantos?\W*$/, /\ba cuantos?\b/, /\b(?:que|el) (?:valor|costo)\b/, /\b(?:que|cuanto) sale\b/, /\b(?:lo|la|los|las) quiero\b/, /\bquiero (?:uno|una|dos|ese|esa|esos|esas)\b/, /\bme interesa\b/,
  /\bdonde (?:lo |la |los |las )?(?:consigo|compro|venden|puedo comprar)\b/, /\b(?:pasame|pasen|mandame|dejame|dejen) (?:el |la )?(?:info|link|lista)\b/, /^\W*(?:info|link)\W*$/,
].map(r => r.source).join('|'));
const EN_PUBLICO = ['Te escribí por privado 📩', 'Te lo mandé por mensaje 📩', 'Fijate en tus mensajes 📩'];

/** ¿Quiere comprar? Un chiste, un emoji o una opinión no se contestan solos: eso es charla de la comunidad. */
export const quiereComprar = (texto, palabra = '') => {
  const t = limpio(texto);
  return COMPRA.test(t) || (!!palabra && new RegExp(`\\b${limpio(palabra).replace(/[^a-z0-9ñ ]/g, '')}\\b`).test(t));
};

export async function atenderComentario(c, id, aj, { ahora = Date.now(), llm = claude } = {}) {
  if (!['prueba', 'activo'].includes(aj.comentarios)) return 'apagado';
  const s = tienda(), com = await IG.comentario(c, id);
  const de = com.from || {}, usuario = de.username || com.username || '';
  if (!usuario || usuario === IG.CUENTA || String(de.id) === String(c.id)) return 'propio';
  if (aj.comentarios === 'prueba' && !aj.probar_con.includes(usuario)) return 'apagado';
  const t = Date.parse(com.timestamp || '') || ahora;
  if (t < c.desde || ahora - t > 6 * 864e5) return 'viejo';
  const pieza = await buscarPieza(com.media?.id).catch(() => null);
  if (!quiereComprar(com.text, pieza?.palabra)) return 'charla';
  // A nadie le llega una catarata: dos privados por persona por día y un tope general
  const quien = `ig/com-de/${de.id || usuario}`, antes = (await s.get(quien, { type: 'json' }).catch(() => null)) || {}, dia = new Date(ahora - 3 * 3600e3).toISOString().slice(0, 10);
  if ((antes.dia === dia && antes.n >= 2) || ((await deHoy().catch(() => ({}))).comentarios || 0) >= (aj.tope_comentarios_por_dia ?? 40)) return 'tope';
  const turno = await s.setJSON(`ig/turno/com-${id}`, { t: ahora }, { onlyIfNew: true });
  if (turno?.modified === false) return 'ya-contestado';
  if ((await creditosDelMes()) >= aj.tope_creditos_mes || (llm === claude && !(await esperarIA()))) { await s.delete(`ig/turno/com-${id}`); return 'reintentar'; }
  const r = await responder({ mensajes: [{ de: 'persona', texto: com.text }], contexto: { canal: 'comentario', primero: true, pieza, ahora: horaArg() }, llm });
  if (r.respaldo) { await s.delete(`ig/turno/com-${id}`); return 'reintentar'; }
  let texto = r.texto;
  if (r.pedido && !texto.includes(r.pedido.link)) texto += `\n\nTu pedido armado: ${r.pedido.link}`;
  const [parte] = IG.partir(texto), j = await IG.escribirPorComentario(c, id, parte);
  if (j.recipient_id) {
    const k = `ig/chat/${j.recipient_id}`, memo = (await s.get(k, { type: 'json' }).catch(() => null)) || { enviados: [], textos: [], hoy: {} };
    await s.setJSON(k, { ...memo, comentario: ahora, enviados: [...memo.enviados, j.message_id].filter(Boolean).slice(-40), textos: [...(memo.textos || []), huella(parte)].slice(-40) });
  }
  await s.setJSON(quien, { t: ahora, dia, n: antes.dia === dia ? antes.n + 1 : 1 });
  await IG.contestarComentario(c, id, EN_PUBLICO[Number(BigInt(String(id).replace(/\D/g, '') || 0) % 3n)]).catch(e => console.error('respuesta pública:', e.message));
  await anotar({ comentarios: 1, ig_ia: 1, creditos: r.creditos || 0, pedidos: r.pedido ? 1 : 0 }).catch(() => {});
  return 'contesto';
}

/** Por si no llegó el aviso: mira los comentarios de las últimas publicaciones que sumaron alguno. */
export async function revisarComentarios(c, aj, opciones) {
  if (!['prueba', 'activo'].includes(aj.comentarios)) return {};
  const s = tienda(), antes = (await s.get('ig/comentarios', { type: 'json' }).catch(() => null)) || {}, ahora = {}, hecho = {};
  for (const m of await IG.publicaciones(c)) {
    ahora[m.id] = m.comments_count || 0;
    if (!m.comments_count || antes[m.id] === m.comments_count) continue;
    for (const x of await IG.comentariosDe(c, m.id)) {
      const r = await atenderComentario(c, x.id, aj, opciones).catch(e => (console.error('comentario:', e.message), 'error'));
      hecho[r] = (hecho[r] || 0) + 1;
      if (['error', 'reintentar'].includes(r)) delete ahora[m.id];
    }
  }
  await s.setJSON('ig/comentarios', ahora);
  return hecho;
}
