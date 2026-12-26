// Chat con el asesor de BASE en la web: /api/asesor
//   GET  → si la IA está disponible y las últimas historias (para probar «contestar una historia»)
//   POST { mensajes:[{de:'persona'|'base', texto}], pieza? } → { texto, tarjetas, pedido }
// La charla vive en el navegador: acá no se guarda lo que escribe la gente, solo contadores.
import { responder, tarjeta } from '../bot/cerebro.mjs';
import { esperarIA, hayIA, MODELO } from '../bot/ia.mjs';
import { piezasRecientes, piezaPorClave, historiaSinNumero, ultimasPublicaciones } from '../bot/piezas.mjs';
import { transcribir } from '../bot/audio.mjs';
import { bajarImagen } from '../bot/atender.mjs';
import { respaldo } from '../bot/respaldo.mjs';
import { anotar, creditosDelMes, deHoy, temaDe, horaArg } from '../bot/memoria.mjs';

const TOPE_DIA = 150, TOPE_MES = 60; // respuestas con IA por día en la web, y créditos por mes entre todo (cada respuesta gasta unos 0,1)
const TOPE_CHARLA = 40;
const r = (status, body) => new Response(JSON.stringify(body), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });

export default async (req) => {
  if (req.method === 'GET') {
    const p = await piezasRecientes(3);
    return r(200, { ia: hayIA(), modelo: MODELO, piezas: p.filter(x => x.tipo === 'historia').slice(0, 12).map(({ ig, ...x }) => x) });
  }
  if (req.method !== 'POST') return r(405, { error: 'Usá POST' });
  let d;
  try { d = await req.json(); } catch { return r(400, { error: 'Mensaje inválido' }); }
  const mensajes = (Array.isArray(d.mensajes) ? d.mensajes : []).slice(-TOPE_CHARLA)
    .map(m => ({ de: m?.de === 'base' ? 'base' : 'persona', texto: String(m?.texto || '').slice(0, 800) })).filter(m => m.texto.trim());
  const ultimo = mensajes.at(-1);
  if (!ultimo || ultimo.de !== 'persona') return r(400, { error: 'Escribí un mensaje' });
  // Pruebas de punta a punta con archivos de BASE (nunca de afuera): «foto» = reconocer una historia por la imagen; «audio» = escuchar
  let conFoto = {};
  if (d.prueba && d.foto) { const p = await piezaPorClave(d.foto), f = p && await bajarImagen(p.imagen).catch(() => null); if (f) { ultimo.imagen = f; conFoto = { canal: 'instagram', ...(await historiaSinNumero(true)) }; } }
  if (d.prueba && d.audio) ultimo.texto = await transcribir('https://raw.githubusercontent.com/valenshorts/base-ig/main/videos/corto/voces/carga-creatina.mp3').then(t => t ? `(audio) ${t}` : '(audio vacío)', e => `(audio con error: ${e.message.slice(0, 120)})`);
  const primero = !mensajes.some(m => m.de === 'base');
  const [pieza, hoy, publicaciones] = await Promise.all([d.pieza ? piezaPorClave(d.pieza) : null, deHoy().catch(() => ({})), ultimasPublicaciones().catch(() => [])]);
  let x;
  if ((hoy.web_ia || 0) >= TOPE_DIA || (await creditosDelMes()) >= TOPE_MES || !(await esperarIA())) x = { ...respaldo(ultimo.texto, primero), respaldo: true, creditos: 0, error: hayIA() ? 'llegó al tope' : 'IA no disponible' };
  else x = await responder({ mensajes, contexto: { canal: pieza ? 'instagram' : 'web', primero, pieza, ahora: horaArg(), publicaciones, ...conFoto } });
  if (x.error) console.error('asesor web:', x.error);
  await anotar({ web: 1, [x.respaldo ? 'web_respaldo' : 'web_ia']: 1, creditos: x.creditos || 0, pedidos: x.pedido ? 1 : 0, pases: x.pasar ? 1 : 0, temas: temaDe(ultimo.texto) }).catch(e => console.error('contador', String(e)));
  return r(200, {
    texto: x.texto, tarjetas: (x.tarjetas || []).map(tarjeta).filter(Boolean), pedido: x.pedido ? { link: 'https://' + x.pedido.link, total: x.pedido.total } : null,
    ...(d.prueba ? { prueba: { modelo: x.modelo, vueltas: x.vueltas, creditos: Math.round((x.creditos || 0) * 1000) / 1000, fallas: x.fallas, respaldo: !!x.respaldo, error: x.error, pasar: x.pasar, ...(d.audio ? { oyo: ultimo.texto } : {}) } } : {}),
  });
};
export const config = { path: '/api/asesor', rateLimit: { windowLimit: 25, windowSize: 60, aggregateBy: ['ip', 'domain'] } };
