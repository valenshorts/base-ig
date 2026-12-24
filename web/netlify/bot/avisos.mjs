// Avisos al celu de Valentín: notificaciones web, sin apps ni cuentas de nadie. Salen solo cuando el bot lo necesita
// (pidieron un descuento, hay un reclamo, armaron un pedido o el bot quedó desconectado). Van cifrados hasta su celu
// y no se guarda lo que dicen.
import webpush from 'web-push';
import { createHash, randomBytes, timingSafeEqual } from 'node:crypto';
import { tienda } from './memoria.mjs';
import { SITIO } from './pedido.mjs';

export const TITULOS = {
  descuento: 'Piden un descuento', reclamo: 'Hay un reclamo', pedido_hecho: 'Preguntan por un pedido', mayorista: 'Consulta por mayor',
  dato_que_no_se: 'No supe contestar algo', pide_persona: 'Quieren hablar con vos', delicado: 'Un mensaje delicado',
};

/** Palabra secreta del panel: nace al conectar Instagram y viaja solo en el link que ve Valentín. */
export async function llavePanel() {
  const s = tienda(), x = await s.get('avisos/panel', { type: 'json' });
  if (x?.k) return x.k;
  const k = randomBytes(24).toString('base64url');
  await s.setJSON('avisos/panel', { k });
  return k;
}
export async function esPanel(k) {
  const x = await tienda().get('avisos/panel', { type: 'json' });
  const h = v => createHash('sha256').update(String(v)).digest();
  return !!(x?.k && k) && timingSafeEqual(h(x.k), h(k));
}

async function vapid() {
  const s = tienda(), x = await s.get('avisos/vapid', { type: 'json' });
  if (x?.publicKey) return x;
  const n = webpush.generateVAPIDKeys();
  const r = await s.setJSON('avisos/vapid', n, { onlyIfNew: true });
  return r?.modified === false ? s.get('avisos/vapid', { type: 'json' }) : n;
}
export const clavePublica = async () => (await vapid()).publicKey;

export async function suscribir(sub) {
  if (!/^https:\/\//.test(sub?.endpoint || '') || !sub.keys?.p256dh || !sub.keys?.auth) throw new Error('Este navegador no mandó una suscripción válida.');
  const id = createHash('sha256').update(sub.endpoint).digest('hex').slice(0, 24);
  await tienda().setJSON(`avisos/sub/${id}`, { endpoint: sub.endpoint, keys: { p256dh: sub.keys.p256dh, auth: sub.keys.auth }, t: Date.now() });
  return id;
}

/** Manda el aviso a todos los dispositivos activados. Devuelve a cuántos llegó. */
export async function avisar({ titulo, cuerpo = '', url = 'https://www.instagram.com/direct/inbox/', marca = 'base' }, { solo, mandar = globalThis.asesorMandarDePrueba || webpush.sendNotification.bind(webpush) } = {}) {
  const s = tienda(), { blobs } = await s.list({ prefix: 'avisos/sub/' });
  if (!blobs.length) return 0;
  const v = await vapid(), carga = JSON.stringify({ titulo: titulo.slice(0, 80), cuerpo: cuerpo.slice(0, 180), url, marca });
  let n = 0;
  for (const b of blobs) {
    if (solo && !b.key.endsWith(solo)) continue;
    const sub = await s.get(b.key, { type: 'json' });
    try {
      await mandar({ endpoint: sub.endpoint, keys: sub.keys }, carga, { TTL: 12 * 3600, urgency: 'high', topic: createHash('sha256').update(marca).digest('base64url').slice(0, 32), vapidDetails: { subject: `https://${SITIO}`, publicKey: v.publicKey, privateKey: v.privateKey } });
      n++;
    } catch (e) {
      if (e.statusCode === 404 || e.statusCode === 410) await s.delete(b.key); // lo desinstaló o apagó los avisos
      else console.error('aviso al celu:', e.statusCode || '', String(e.body || e.message).slice(0, 200));
    }
  }
  return n;
}

/** Igual que avisar, pero no repite el mismo tema antes de esas horas. */
export async function avisarCada(horas, tema, aviso) {
  const s = tienda(), k = `avisos/ultimo/${tema}`, x = await s.get(k, { type: 'json' });
  if (x && Date.now() - x.t < horas * 3600e3) return 0;
  await s.setJSON(k, { t: Date.now() });
  return avisar(aviso);
}
