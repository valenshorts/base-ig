// Instagram: leer los mensajes que llegan a BASE y contestarlos con la API oficial (Instagram API con login de Instagram).
import { createHash } from 'node:crypto';
import { tienda } from './memoria.mjs';

const API = process.env.IG_API || 'https://graph.instagram.com/v24.0';
export const CUENTA = 'basesuplementos.ar';

/** Seña para que las funciones propias se reconozcan entre sí. */
export const sena = c => createHash('sha256').update('base:' + c.clave).digest('hex').slice(0, 40);

/** La conexión (clave de 60 días que se renueva sola) vive en Netlify Blobs: nunca en el repo ni en los registros. */
export async function conexion() {
  return tienda().get('ig/conexion', { type: 'json' });
}

export async function api(clave, ruta, { cuerpo, ...params } = {}) {
  const u = new URL(ruta.startsWith('http') ? ruta : `${API}/${ruta}`);
  for (const [k, v] of Object.entries(params)) u.searchParams.set(k, v);
  const r = await fetch(u, {
    method: cuerpo ? 'POST' : 'GET', signal: AbortSignal.timeout(12000),
    headers: { Authorization: `Bearer ${clave}`, ...(cuerpo ? { 'content-type': 'application/json' } : {}) },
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
export const conversaciones = (clave, limite = 15) => api(clave, 'me/conversations', { platform: 'instagram', fields: 'id,updated_time', limit: limite }).then(j => j.data || []);
export const conversacionDe = (clave, persona) => api(clave, 'me/conversations', { platform: 'instagram', user_id: persona, fields: 'id,updated_time' }).then(j => j.data?.[0] || null);

/** Los últimos mensajes, del más viejo al más nuevo. */
export async function mensajesDe(clave, conversacion) {
  const j = await api(clave, conversacion, { fields: `messages.limit(20){${CAMPOS}}` });
  return (j.messages?.data || []).slice().sort((a, b) => Date.parse(a.created_time) - Date.parse(b.created_time));
}

export const escribir = (clave, persona, texto) => api(clave, 'me/messages', { cuerpo: { recipient: { id: persona }, message: { text: texto } } });

/** Tarjetas con foto, precio y botón. */
export const mandarTarjetas = (clave, persona, tarjetas) => api(clave, 'me/messages', {
  cuerpo: {
    recipient: { id: persona },
    message: { attachment: { type: 'template', payload: { template_type: 'generic', elements: tarjetas.map(t => ({
      title: t.titulo.slice(0, 80), subtitle: `${t.precio} por transferencia o efectivo · ${t.detalle}`.slice(0, 80), image_url: t.foto,
      default_action: { type: 'web_url', url: t.link }, buttons: [{ type: 'web_url', url: t.link, title: t.boton || 'Lo quiero' }],
    })) } } },
  },
});

// Comentarios de posteos y reels
export const comentario = (clave, id) => api(clave, id, { fields: 'id,text,timestamp,username,from,media{id}' });
export const publicaciones = clave => api(clave, 'me/media', { fields: 'id,comments_count', limit: 8 }).then(j => j.data || []);
export const comentariosDe = (clave, media) => api(clave, `${media}/comments`, { fields: 'id,timestamp', limit: 25 }).then(j => j.data || []);
export const escribirPorComentario = (clave, id, texto) => api(clave, 'me/messages', { cuerpo: { recipient: { comment_id: id }, message: { text: texto } } });
export const contestarComentario = (clave, id, texto) => api(clave, `${id}/replies`, { cuerpo: { message: texto } });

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
  const yo = await api(clave, 'me', { fields: 'user_id,username' });
  if (String(yo.username).toLowerCase() !== CUENTA) throw new Error(`Esa clave es de @${yo.username}, no de @${CUENTA}.`);
  await api(clave, 'me/conversations', { platform: 'instagram', limit: 1 });
  await tienda().setJSON('ig/conexion', { clave, usuario: yo.username, id: String(yo.user_id || yo.id), desde: Date.now(), vence: Date.now() + 59 * 864e5 });
  let avisos = true;
  const pedir = campos => api(clave, 'me/subscribed_apps', { cuerpo: { subscribed_fields: campos } });
  try { await pedir(['messages', 'comments']).catch(() => pedir(['messages'])); } catch (e) { avisos = false; console.error('sin avisos al instante:', e.message); }
  return { usuario: yo.username, avisos };
}

/** La clave dura 60 días: cuando le quedan menos de 25 se renueva sola. */
export async function renovar(c) {
  if (c.vence - Date.now() > 25 * 864e5 || Date.now() - (c.renovada || c.desde) < 864e5) return c;
  const j = await api(c.clave, API.replace(/\/v\d.*$/, '') + '/refresh_access_token', { grant_type: 'ig_refresh_token', access_token: c.clave });
  const n = { ...c, clave: j.access_token, renovada: Date.now(), vence: Date.now() + (j.expires_in || 59 * 86400) * 1000 };
  await tienda().setJSON('ig/conexion', n);
  return n;
}
