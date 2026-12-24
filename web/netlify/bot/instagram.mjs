// Instagram: leer los mensajes que llegan a BASE y contestarlos con la API oficial de Meta («inicio de sesión unificado»:
// graph.facebook.com, el id de la cuenta en cada pedido y una clave de usuario del sistema que no vence).
import { createHash } from 'node:crypto';
import { tienda } from './memoria.mjs';

export const API = process.env.IG_API || 'https://graph.facebook.com/v27.0';
export const CUENTA = 'basesuplementos.ar';

/** Seña para que las funciones propias se reconozcan entre sí. */
export const sena = c => createHash('sha256').update('base:' + c.clave).digest('hex').slice(0, 40);

/** La conexión vive en Netlify Blobs: nunca en el repo ni en los registros. */
export async function conexion() {
  return tienda().get('ig/conexion', { type: 'json' });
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
  return { usuario: yo.username, avisos };
}
