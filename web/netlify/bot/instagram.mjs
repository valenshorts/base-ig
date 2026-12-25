// Instagram: leer los mensajes que llegan a BASE y contestarlos con la API oficial de Meta («inicio de sesión unificado»:
// graph.facebook.com, el id de la cuenta en cada pedido y una clave de usuario del sistema que no vence).
import { createHash, createHmac, timingSafeEqual } from 'node:crypto';
import { tienda } from './memoria.mjs';

export const API = process.env.IG_API || 'https://graph.facebook.com/v27.0';
export const CUENTA = 'basesuplementos.ar';
export const APP = '1443130477981895'; // app de Meta «BASE publicador» (el número no es secreto)

/** Seña para que las funciones propias se reconozcan entre sí. */
export const sena = c => createHash('sha256').update('base:' + c.clave).digest('hex').slice(0, 40);

/** La conexión vive en Netlify Blobs: nunca en el repo ni en los registros. */
export async function conexion() {
  return tienda().get('ig/conexion', { type: 'json' });
}

// La clave secreta de la app la pega Valentín una sola vez en /conectar: Meta la pide para dar una conexión que no vence.
export const secretoApp = async () => (await tienda().get('ig/app', { type: 'json' }).catch(() => null))?.secreto || '';
export async function guardarSecreto(s) {
  s = String(s || '').trim();
  if (!/^[0-9a-f]{32}$/i.test(s)) throw new Error('Esa no parece la clave: son 32 letras y números, sin espacios.');
  const u = new URL(`${API}/oauth/access_token`);
  for (const [k, v] of Object.entries({ client_id: APP, client_secret: s, grant_type: 'client_credentials' })) u.searchParams.set(k, v);
  const j = await fetch(u, { signal: AbortSignal.timeout(12000) }).then(r => r.json()).catch(() => ({}));
  if (!j.access_token) throw new Error(j.error ? 'Meta dice que esa clave no es la de la app. Copiala de nuevo con el botón de Meta.' : 'Meta no contestó. Probá otra vez en un minuto.');
  await tienda().setJSON('ig/app', { secreto: s });
}
/** ¿El aviso lo mandó Meta? true, false o null si todavía no está la clave para comprobarlo. */
export async function firmaBuena(crudo, firma) {
  const s = await secretoApp();
  if (!s) return null;
  const bien = Buffer.from('sha256=' + createHmac('sha256', s).update(crudo).digest('hex')), vino = Buffer.from(String(firma || ''));
  return bien.length === vino.length && timingSafeEqual(bien, vino);
}

export async function api(c, ruta, { cuerpo, ...params } = {}) {
  const u = new URL(ruta.startsWith('http') ? ruta : `${API}/${ruta}`);
  for (const [k, v] of Object.entries(params)) u.searchParams.set(k, v);
  const r = await fetch(u, {
    method: cuerpo ? 'POST' : 'GET', signal: AbortSignal.timeout(12000),
    headers: { Authorization: `Bearer ${c.clave}`, ...(cuerpo ? { 'content-type': 'application/json' } : {}) },
    ...(cuerpo ? { body: JSON.stringify(cuerpo) } : {}),
  });
  const j = await r.json().catch(() => ({}));
  if (!r.ok || j.error) {
    const e = new Error(`Instagram ${r.status} en ${ruta.split('?')[0].replace(/\d{8,}|aWd[\w=-]+/g, '…')}: ${j.error?.code ?? ''} ${j.error?.message ?? ''}`.slice(0, 300));
    e.codigo = j.error?.code; throw e;
  }
  return j;
}

const CAMPOS = 'id,created_time,from,to,message,attachments,shares,story,is_unsupported';
export const conversaciones = (c, limite = 15) => api(c, `${c.id}/conversations`, { platform: 'instagram', fields: 'id,updated_time', limit: limite }).then(j => j.data || []);
export const conversacionDe = (c, persona) => api(c, `${c.id}/conversations`, { platform: 'instagram', user_id: persona, fields: 'id,updated_time' }).then(j => j.data?.[0] || null);

/** Los últimos mensajes, del más viejo al más nuevo. */
export async function mensajesDe(c, conversacion) {
  const j = await api(c, conversacion, { fields: `messages.limit(20){${CAMPOS}}` });
  return (j.messages?.data || []).slice().sort((a, b) => Date.parse(a.created_time) - Date.parse(b.created_time));
}

const mandar = (c, recipient, message) => api(c, `${c.id}/messages`, { cuerpo: { recipient, message } });
export const escribir = (c, persona, texto) => mandar(c, { id: persona }, { text: texto });

/** Tarjetas con foto, precio y botón. */
export const mandarTarjetas = (c, persona, tarjetas) => mandar(c, { id: persona }, {
  attachment: { type: 'template', payload: { template_type: 'generic', elements: tarjetas.map(t => ({
    title: t.titulo.slice(0, 80), subtitle: `${t.precio} por transferencia o efectivo · ${t.detalle}`.slice(0, 80), image_url: t.foto,
    default_action: { type: 'web_url', url: t.link }, buttons: [{ type: 'web_url', url: t.link, title: t.boton || 'Lo quiero' }],
  })) } },
});

// Comentarios de posteos y reels
export const comentario = (c, id) => api(c, id, { fields: 'id,text,timestamp,username,from,media{id}' });
export const publicaciones = c => api(c, `${c.id}/media`, { fields: 'id,comments_count', limit: 8 }).then(j => j.data || []);
export const comentariosDe = (c, media) => api(c, `${media}/comments`, { fields: 'id,timestamp', limit: 25 }).then(j => j.data || []);
export const escribirPorComentario = (c, id, texto) => mandar(c, { comment_id: id }, { text: texto });
export const contestarComentario = (c, id, texto) => api(c, `${id}/replies`, { cuerpo: { message: texto } });

/** Un texto de más de 1000 bytes no entra en un mensaje: se corta por renglones. */
export function partir(texto, max = 950) {
  const largo = s => new TextEncoder().encode(s).length;
  if (largo(texto) <= max) return [texto];
  const r = ['']; 
  for (const x of texto.split('\n')) if (largo(r.at(-1) + '\n' + x) > max && r.at(-1).trim()) r.push(x); else r[r.length - 1] += (r.at(-1) ? '\n' : '') + x;
  return r.map(s => s.trim()).filter(Boolean).slice(0, 3);
}

/** Guarda una clave nueva, solo si es de la cuenta de BASE y puede leer mensajes. */
export async function conectar(clave) {
  const cuentas = (await api({ clave }, 'me/assigned_instagram_accounts', { fields: 'id,username' })).data || [];
  const yo = cuentas.find(x => String(x.username).toLowerCase() === CUENTA);
  if (!yo) throw new Error(cuentas.length ? `Elegiste @${cuentas.map(x => x.username).join(', @')} y tiene que ser @${CUENTA}.` : `No elegiste la cuenta @${CUENTA}. Probá de nuevo y marcala.`);
  const c = { clave, usuario: yo.username, id: String(yo.id), desde: Date.now() };
  await api(c, `${c.id}/conversations`, { platform: 'instagram', limit: 1 });
  await tienda().setJSON('ig/conexion', c);
  let avisos = true;
  const pedir = campos => api(c, `${c.id}/subscribed_apps`, { cuerpo: { subscribed_fields: campos } });
  try { await pedir(['messages', 'comments']).catch(() => pedir(['messages'])); } catch (e) { avisos = false; console.error('sin avisos al instante:', e.message); }
  await chequear(c).catch(e => console.error('chequeo:', e.message));
  return { usuario: yo.username, avisos };
}

/** ¿Qué deja leer Meta? Solo cantidades: cuántos chats y comentarios de otra gente llegan con texto. Nunca de quién ni qué dicen. */
export async function chequear(c) {
  const r = { t: Date.now(), chats: 0, chats_con_texto: 0, comentarios: 0, comentarios_con_texto: 0 };
  for (const conv of (await conversaciones(c, 10)).slice(0, 8)) {
    const m = await mensajesDe(c, conv.id).catch(() => []);
    r.chats++; if (m.some(x => String(x.from?.id) !== String(c.id) && (x.message || x.attachments || x.story))) r.chats_con_texto++;
  }
  try {
    for (const m of (await publicaciones(c)).filter(x => x.comments_count).slice(0, 4)) {
      r.comentarios += m.comments_count;
      const j = await api(c, `${m.id}/comments`, { fields: 'id,text', limit: 25 });
      r.comentarios_con_texto += (j.data || []).filter(x => x.text).length;
    }
  } catch (e) { r.comentarios_error = e.codigo || 1; }
  await tienda().setJSON('ig/chequeo', r);
  return r;
}
