// Decide si un chat de Instagram necesita respuesta y la manda. Lo llaman el aviso al instante (ig-aviso → ig-atender)
// y la revisión de cada pocos minutos (ig-revisar), que agarra lo que el aviso no trajo.
import { responder, tarjeta, tarjetaPedido } from './cerebro.mjs';
import { respaldo } from './respaldo.mjs';
import { esperarIA, claude } from './ia.mjs';
import { transcribir } from './audio.mjs';
import { tienda, anotar, creditosDelMes, deHoy, temaDe, horaArg } from './memoria.mjs';
import { buscarPieza, historiaSinNumero, ultimasPublicaciones } from './piezas.mjs';
import { avisar, avisarCada, TITULOS } from './avisos.mjs';
import { completar } from './extra.mjs';
import * as IG from './instagram.mjs';

const AJUSTES = 'https://raw.githubusercontent.com/valenshorts/base-ig/main/auto/asesor.json';
const MIN = 60e3, HORA = 3600e3;

/** auto/asesor.json del repo: prende, apaga o deja en prueba el bot sin volver a publicar la web. */
export async function ajustes() {
  const base = { instagram: 'apagado', comentarios: 'apagado', probar_con: [], espera_segundos: 8, si_contesto_valentin_minutos: 20, tope_por_chat_por_dia: 1e5, tope_por_dia: 1e5, tope_creditos_mes: 120 };
  try {
    const r = await fetch(process.env.BOT_AJUSTES || AJUSTES, { signal: AbortSignal.timeout(5000) });
    if (!r.ok) throw new Error('HTTP ' + r.status);
    const j = { ...base, ...(await r.json()) };
    await tienda().setJSON('ig/ajustes', j).catch(() => {});
    return j;
  } catch { return (await tienda().get('ig/ajustes', { type: 'json' }).catch(() => null)) || base; }
}

// Las respuestas automáticas de Meta (auto/respuestas.py). El saludo no contesta nada: el asesor habla igual. Las de palabra
// clave sí contestan, salvo cuando estamos probando.
const SALUDO_META = /^¡Buenas! 👋 Esta respuesta es automática/;
const CLAVE_META = /^(?:Por|Creatinas, por|Proteínas, por|Combos, por) transferencia o efectivo:|^📦 Enviamos a todo el país, a cargo|^Sí, vendemos por mayor a gimnasios/;

const de = m => String(m.from?.id || '');
const nuestro = (m, yo) => de(m) === yo || String(m.from?.username || '').toLowerCase() === IG.CUENTA;
const adjuntos = m => (m.attachments?.data || []);
const urlDe = a => a.image_data?.url || a.file_url || a.audio_data?.url || a.video_data?.url || '';
const esImagen = a => !!a.image_data || /^image\//.test(a.mime_type || '');
const esAudio = a => !!a.audio_data || /^audio\//.test(a.mime_type || '') || /\.(m4a|aac|ogg|mp3|wav)(\?|$)/i.test(urlDe(a));

export async function bajarImagen(url) {
  const r = await fetch(url, { signal: AbortSignal.timeout(8000) });
  const tipo = (r.headers.get('content-type') || '').split(';')[0];
  const b = Buffer.from(await r.arrayBuffer());
  if (!r.ok || !/^image\/(jpeg|png|webp|gif)$/.test(tipo) || b.length > 4.5e6) return null;
  return { type: 'base64', media_type: tipo, data: b.toString('base64') };
}

async function escuchar(url, nueva, nota) {
  if (!nueva) return '(mandó un audio)';
  const t = await transcribir(url).catch(e => (console.error('audio:', e.message), nota('audio_error'), null));
  if (t !== null) nota(t ? 'audio_ok' : url ? 'audio_no_se_entiende' : 'audio_sin_link');
  return t ? `(audio) ${t}` : '(mandó un audio que no se pudo escuchar: pedile que te lo escriba)';
}

/** Pasa los mensajes de Instagram a lo que entiende el cerebro. Las fotos y audios, solo los de la última tanda. */
export async function traducir(msgs, yo, nota = () => {}) {
  const r = [];
  let tanda = msgs.length; while (tanda > 0 && !nuestro(msgs[tanda - 1], yo)) tanda--;
  for (const [i, m] of msgs.entries()) {
    const x = { de: nuestro(m, yo) ? 'base' : 'persona', texto: m.message || '' };
    const nueva = i >= tanda;
    // Primero, lo que trajo el aviso instantáneo: ahí el tipo y el link vienen siempre
    if (x.de === 'persona' && !m.message) for (const a of m.extra || []) {
      if (a.tipo === 'audio') x.texto ||= await escuchar(a.url, nueva, nota);
      else if (a.tipo === 'image') { if (nueva && !x.imagen) x.imagen = await bajarImagen(a.url).catch(() => null); x.texto ||= x.imagen ? '(mandó esta foto)' : '(mandó una foto)'; }
    }
    if (x.de === 'persona' && !x.texto) for (const a of adjuntos(m)) {
      if (esImagen(a)) { if (nueva && !x.imagen) x.imagen = await bajarImagen(urlDe(a)).catch(() => null); x.texto ||= x.imagen ? '(mandó esta foto)' : '(mandó una foto)'; }
      else if (esAudio(a)) x.texto ||= await escuchar(urlDe(a), nueva, nota);
      else { x.texto ||= '(mandó un archivo que no podés ver)'; if (nueva) nota('archivo_sin_ver'); }
    }
    if (x.de === 'persona' && m.shares?.data?.length) x.texto ||= '(compartió un posteo)';
    if (x.de === 'persona' && !x.texto && (m.is_unsupported || nueva)) { x.texto = '(mandó algo que no llegó, puede ser un audio: pedile que te lo escriba en una línea, sin mandarlo a WhatsApp)'; if (nueva) nota('mensaje_vacio'); }
    if (m.story?.mention) x.texto ||= '(nombró a BASE en su historia)';
    if (x.texto || x.imagen) r.push(x);
  }
  return r;
}

// Los mensajes de BASE que escribió Valentín con sus manos: los del bot quedan anotados al mandarlos
const aMano = (msgs, yo, memo) => msgs.filter(m => nuestro(m, yo) && !memo.enviados.includes(m.id) && !memo.textos?.includes(huella(m.message)));

/** Chats que esperan a Valentín: { persona: { t, motivo, usuario, conv } }. Se borran cuando él contesta. */
export const pendientes = async () => (await tienda().get('avisos/pendientes', { type: 'json' }).catch(() => null)) || {};
async function esperar(persona, x) {
  const p = await pendientes();
  if (x) p[persona] = x; else delete p[persona];
  await tienda().setJSON('avisos/pendientes', p);
}

/** Si un chat quedó para Valentín y a las 2 horas no contestó, se lo recuerda una vez (de 9 a 23). */
export async function recordar(c, { ahora = Date.now(), aviso = avisar } = {}) {
  const hora = new Date(ahora - 3 * HORA).getUTCHours();
  for (const [persona, x] of Object.entries(await pendientes())) {
    const memo = (await tienda().get(`ig/chat/${persona}`, { type: 'json' }).catch(() => null)) || { enviados: [], textos: [] };
    const msgs = await IG.mensajesDe(c, x.conv).catch(() => []);
    if (aMano(msgs, String(c.id), memo).some(m => Date.parse(m.created_time) > x.t) || ahora - x.t > 48 * HORA) { await esperar(persona, null); continue; }
    if (x.recordado || ahora - x.t < 2 * HORA || hora < 9 || hora >= 23) continue;
    await aviso({ titulo: `@${x.usuario} todavía te espera`, cuerpo: `${TITULOS[x.motivo] || 'Te necesita'}. El bot ya le dijo que le contestás vos.`, url: chatCon(x.usuario), marca: persona });
    await esperar(persona, { ...x, recordado: true });
  }
}
const chatCon = usuario => (usuario ? `https://ig.me/m/${usuario}` : 'https://www.instagram.com/direct/inbox/');

/** Devuelve qué hizo, en una palabra: sirve para los registros y para las pruebas. */
export async function atender(c, conv, aj, { ahora = Date.now(), dormir = ms => new Promise(r => setTimeout(r, ms)), llm = claude } = {}) {
  const yo = String(c.id), s = tienda();
  const leer = async () => (await completar(await IG.mensajesDe(c, conv.id), yo)).filter((m, _, l) => {
    if (!nuestro(m, yo) || !m.message) return true;
    return !SALUDO_META.test(m.message) && !(CLAVE_META.test(m.message) && l.some(x => aj.probar_con.includes(x.from?.username)));
  });
  let msgs = await leer();
  if (!msgs.length || nuestro(msgs.at(-1), yo)) return 'al-dia';
  let ult = msgs.at(-1), t = Date.parse(ult.created_time);
  if (t < c.desde) return 'anterior-a-conectar';
  if (ahora - t > 23 * HORA) return 'fuera-de-24-horas';
  const persona = de(ult), usuario = ult.from?.username || '';
  const memo = (await s.get(`ig/chat/${persona}`, { type: 'json' })) || { enviados: [], hoy: {} };
  const deComentario = aj.comentarios === 'activo' && memo.comentario && ahora - memo.comentario < 7 * 24 * HORA; // el bot abrió esta charla: la sigue
  if (aj.instagram !== 'activo' && !(aj.instagram === 'prueba' && aj.probar_con.includes(usuario)) && !deComentario) return 'apagado';
  if (ult.story?.mention) return 'mencion';

  // ¿Escribió Valentín a mano? Lo que mandó el bot está anotado; el resto de los mensajes de BASE son de él.
  const suyos = aMano(msgs, yo, memo).filter(m => Date.parse(m.created_time) >= c.desde);
  const humano = suyos.length ? Date.parse(suyos.at(-1).created_time) : 0;
  if (humano && t - humano < 12 * HORA && ahora - t < aj.si_contesto_valentin_minutos * MIN) return 'espera-a-valentin';

  // La gente escribe de a pedacitos: espera a que termine
  if (ahora - t < aj.espera_segundos * 1000) {
    await dormir(aj.espera_segundos * 1000 - (ahora - t));
    msgs = await leer();
    if (nuestro(msgs.at(-1), yo)) return 'al-dia';
    if (msgs.at(-1).id !== ult.id) return 'sigue-escribiendo'; // el aviso de ese mensaje nuevo (o la revisión) lo contesta
  }
  // Un solo proceso contesta cada mensaje
  const turno = await s.setJSON(`ig/turno/${ult.id}`, { t: ahora }, { onlyIfNew: true });
  if (turno && turno.modified === false) return 'ya-lo-atiende-otro';

  const dia = new Date(ahora - 3 * HORA).toISOString().slice(0, 10), van = memo.hoy?.[dia] || 0;
  if (van >= aj.tope_por_chat_por_dia) return 'tope-del-chat';
  const ref = [...msgs].reverse().find(m => de(m) === persona && m.story?.reply_to && ahora - Date.parse(m.created_time) < 24 * HORA);
  const suHistoria = ref?.story.reply_to, notas = [], nota = x => notas.push(x);
  let pieza = ref ? (await buscarPieza(suHistoria.id).catch(() => null)) || (await buscarPieza(suHistoria.otro).catch(() => null)) : null;
  if (ref) nota(pieza ? 'historia_por_numero' : 'historia_sin_numero');
  // Una historia que contestó antes en la charla no es de lo que habla ahora, salvo que lo diga
  if (pieza && msgs.some(m => nuestro(m, yo) && Date.parse(m.created_time) > Date.parse(ref.created_time))) pieza = { ...pieza, antes: true };
  // Lo de otro día va aparte: si no, contestaba de nuevo preguntas viejas junto con la de ahora
  const corte = inicioDeHoy(msgs);
  const mensajes = await traducir(msgs.slice(corte), yo, nota);
  const antes = msgs.slice(0, corte).filter(m => m.message).slice(-6).map(m => ({ de: nuestro(m, yo) ? 'base' : 'persona', texto: m.message.slice(0, 200).replace(/\s+/g, ' ') }));
  const ultimos = mensajes.filter(m => m.de === 'persona').at(-1)?.texto || '';
  const primero = !msgs.some(m => nuestro(m, yo) && ahora - Date.parse(m.created_time) < 72 * HORA);
  const contexto = { canal: 'instagram', primero, antes, pieza, piezaDesconocida: !!ref && !pieza, ahora: horaArg(), publicaciones: await ultimasPublicaciones().catch(() => []) };
  if (ref && !pieza) {
    const f = suHistoria.link ? await bajarImagen(suHistoria.link).catch(() => null) : null;
    if (f) { mensajes.filter(x => x.de === 'persona').at(-1).imagen ||= f; contexto.piezaDesconocida = false; nota('historia_por_foto'); }
    Object.assign(contexto, await historiaSinNumero(!!f));
  }

  const gasto = await deHoy().catch(() => ({}));
  const tope = (gasto.ig_ia || 0) >= aj.tope_por_dia || (await creditosDelMes()) >= aj.tope_creditos_mes;
  if (tope) await avisarCada(24, 'tope', { titulo: 'El bot llegó a su tope de IA', cuerpo: 'Hasta que se renueve contesta con textos fijos. Si querés subirlo, decíselo a Claude.', url: '/avisos', marca: 'tope' }).catch(() => {});
  const r = tope || (llm === claude && !(await esperarIA()))
    ? { ...respaldo(ultimos, primero), respaldo: true, creditos: 0, error: 'sin IA o tope del día' }
    : await responder({ mensajes, contexto, llm });
  if (r.error) console.error('asesor instagram:', r.error);
  // Si falló la IA, la revisión de los próximos minutos prueba de nuevo; recién a la tercera sale la respuesta fija
  const fallos = memo.fallos?.id === ult.id ? memo.fallos.n + 1 : 1;
  if (r.respaldo && fallos < 3 && !tope) {
    await s.setJSON(`ig/chat/${persona}`, { ...memo, fallos: { id: ult.id, n: fallos } });
    await s.delete(`ig/turno/${ult.id}`);
    return 'reintentar';
  }

  // Si mientras pensaba contestó Valentín, no se mete
  const fin = await leer();
  if (nuestro(fin.at(-1), yo)) return 'contesto-valentin';

  const anotado = { ...(memo.comentario ? { comentario: memo.comentario } : {}), enviados: memo.enviados, textos: memo.textos || [], hoy: { [dia]: van + 1 }, ...(r.pasar ? { pase: { motivo: r.pasar.motivo, t: ahora } } : memo.pase ? { pase: memo.pase } : {}) };
  for (const parte of IG.partir(r.texto)) {
    const j = await IG.escribir(c, persona, parte);
    anotado.enviados.push(j.message_id); anotado.textos.push(huella(parte));
  }
  const cartas = (r.tarjetas || []).map(tarjeta).filter(Boolean);
  if (r.pedido && !r.texto.includes(r.pedido.link)) cartas.unshift(tarjetaPedido(r.pedido));
  if (cartas.length) {
    try { const j = await IG.mandarTarjetas(c, persona, cartas); anotado.enviados.push(j.message_id); }
    catch (e) { console.error('tarjetas:', e.message); }
  }
  anotado.enviados = anotado.enviados.filter(Boolean).slice(-40); anotado.textos = anotado.textos.slice(-40);
  await s.setJSON(`ig/chat/${persona}`, anotado);
  if (r.pasar) {
    await esperar(persona, { t: ahora, motivo: r.pasar.motivo, usuario, conv: conv.id }).catch(e => console.error('pendientes:', e.message));
    await avisar({ titulo: `${TITULOS[r.pasar.motivo] || 'Te necesitan'} · @${usuario}`, cuerpo: r.pasar.resumen, url: chatCon(usuario), marca: persona }).catch(e => console.error('aviso:', e.message));
  } else if (r.pedido) {
    await avisar({ titulo: `Pedido armado de ${r.pedido.total} · @${usuario}`, cuerpo: 'Le pasé el link para elegir sabor y pagar.', url: chatCon(usuario), marca: persona }).catch(e => console.error('aviso:', e.message));
  }
  if (r.respaldo) await avisarCada(12, 'ia', { titulo: 'La IA del bot no respondió', cuerpo: 'Contesté con los precios fijos. Si se repite, decíselo a Claude.', url: '/avisos', marca: 'ia' }).catch(() => {});
  await anotar({ ig: 1, [r.respaldo ? 'ig_respaldo' : 'ig_ia']: 1, creditos: r.creditos || 0, pedidos: r.pedido ? 1 : 0, pases: r.pasar ? 1 : 0, a_historias: ref ? 1 : 0, temas: temaDe(ultimos), ...(r.pasar ? { motivos: r.pasar.motivo } : {}), ...Object.fromEntries(notas.map(x => [`ig_${x}`, 1])) }).catch(() => {});
  return r.respaldo ? 'contesto-sin-ia' : 'contesto';
}

/** Dónde arranca la charla de ahora: después del último silencio de más de 6 horas. */
export function inicioDeHoy(msgs, silencio = 6 * HORA) {
  for (let i = msgs.length - 1; i > 0; i--) if (Date.parse(msgs[i].created_time) - Date.parse(msgs[i - 1].created_time) > silencio) return i;
  return 0;
}

// Para reconocer un mensaje propio sin guardar lo que dice
export function huella(t) { let h = 5381; for (const ch of String(t || '').trim()) h = (h * 33 ^ ch.codePointAt(0)) >>> 0; return h.toString(36); }

/** Borra lo que ya no hace falta: turnos de más de 2 días y chats de más de 30. */
export async function limpiar(ahora = Date.now()) {
  const s = tienda();
  for (const [prefijo, dias] of [['ig/turno/', 2], ['ig/extra/', 2], ['ig/com-de/', 2], ['ig/entrada/', 1], ['ig/chat/', 30]]) {
    const { blobs } = await s.list({ prefix: prefijo });
    for (const b of blobs.slice(0, 200)) {
      const x = await s.get(b.key, { type: 'json' }).catch(() => null);
      const t = x?.t || Date.parse(Object.keys(x?.hoy || {}).sort().at(-1) || '') || 0;
      if (ahora - t > dias * 864e5) await s.delete(b.key);
    }
  }
}
