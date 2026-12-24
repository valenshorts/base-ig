// Memoria del asesor en Netlify Blobs: contadores y qué mensajes ya se contestaron. Nunca guarda lo que la gente escribe.
import { getStore } from '@netlify/blobs';
import { fechaArg } from './piezas.mjs';

const real = () => globalThis.Netlify?.context?.deploy?.context === 'production' || process.env.CONTEXT === 'production';
export const tienda = () => globalThis.asesorTiendaDePrueba || getStore({ name: real() ? 'asesor' : 'asesor-prueba', consistency: 'strong' });

/** Suma en el resumen del día: consultas, pedidos armados, pases a Valentín, créditos y temas. */
export async function anotar(suma) {
  const s = tienda(), k = `dia/${fechaArg()}`;
  const d = (await s.get(k, { type: 'json' }).catch(() => null)) || {};
  for (const [c, v] of Object.entries(suma)) {
    if (typeof v === 'number') d[c] = Math.round(((d[c] || 0) + v) * 1000) / 1000;
    else if (v) { d[c] ||= {}; d[c][v] = (d[c][v] || 0) + 1; }
  }
  await s.setJSON(k, d);
  if (suma.creditos) {
    const m = `mes/${fechaArg().slice(0, 7)}`, x = (await s.get(m, { type: 'json' }).catch(() => null)) || { creditos: 0 };
    await s.setJSON(m, { creditos: Math.round((x.creditos + suma.creditos) * 1000) / 1000 });
  }
  return d;
}
/** Créditos de Netlify que gastó la IA este mes. El plan gratis trae 300 para TODO y, si se acaban, Netlify pausa la tienda. */
export const creditosDelMes = async () => (await tienda().get(`mes/${fechaArg().slice(0, 7)}`, { type: 'json' }).catch(() => null))?.creditos || 0;
export async function deHoy() {
  return (await tienda().get(`dia/${fechaArg()}`, { type: 'json' }).catch(() => null)) || {};
}
export async function resumen(dias = 60) {
  const s = tienda(), { blobs } = await s.list({ prefix: 'dia/' });
  const r = {};
  for (const b of blobs.map(x => x.key).sort().slice(-dias)) r[b.slice(4)] = await s.get(b, { type: 'json' });
  return r;
}
const TEMAS = [['mayorista', /mayor|revend|distribu/], ['pago', /pago|pagar|tarjeta|cuota|transfer|efectivo|mercado/], ['envio', /envi|llega|correo|retir/],
  ['combo', /combo|promo|oferta|juntos|pack/], ['creatina', /creat/], ['proteina', /prote|whey|batido/], ['precio', /precio|cuant|sale|valor|cuesta/], ['magnesio', /magnes/], ['pre-entreno', /pre.?entre|cafein|pump/]];
export const temaDe = t => (TEMAS.find(([, re]) => re.test(String(t || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase())) || ['otro'])[0];
export const horaArg = () => new Intl.DateTimeFormat('es-AR', { timeZone: 'America/Argentina/Buenos_Aires', weekday: 'long', day: 'numeric', month: 'long', hour: '2-digit', minute: '2-digit', hour12: false }).format(new Date());
