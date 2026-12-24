// Chat con el asesor de BASE en la web: /api/asesor
//   GET  → si la IA está disponible y las últimas historias (para probar «contestar una historia»)
//   POST { mensajes:[{de:'persona'|'base', texto}], pieza? } → { texto, tarjetas, pedido }
// La charla vive en el navegador: acá no se guarda lo que escribe la gente, solo contadores.
import { responder, tarjeta } from '../bot/cerebro.mjs';
import { esperarIA, hayIA, MODELO } from '../bot/ia.mjs';
import { piezasRecientes, piezaPorClave, ultimasPublicaciones } from '../bot/piezas.mjs';
import { respaldo } from '../bot/respaldo.mjs';
import { anotar, deHoy, temaDe, horaArg } from '../bot/memoria.mjs';
import { rellenar } from '../bot/saber.mjs';

const TOPE_DIA = Number(process.env.BOT_TOPE_DIA || 200); // respuestas con IA por día (cada una gasta unos 0,1 créditos)
const TOPE_CHARLA = 40;
const r = (status, body) => new Response(JSON.stringify(body), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });

// Para probar cambios de instrucciones.md sin volver a publicar: los lee de la rama asesor-ia de este mismo repo.
const borrador = async () => rellenar(await fetch('https://api.github.com/repos/valenshorts/base-ig/contents/web/netlify/bot/instrucciones.md?ref=asesor-ia', { headers: { accept: 'application/vnd.github.raw+json', 'user-agent': 'base' } }).then(r => { if (!r.ok) throw new Error('borrador ' + r.status); return r.text(); }));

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
  const primero = !mensajes.some(m => m.de === 'base');
  const [pieza, hoy, publicaciones] = await Promise.all([d.pieza ? piezaPorClave(d.pieza) : null, deHoy().catch(() => ({})), ultimasPublicaciones().catch(() => [])]);
  let x;
  if ((hoy.web_ia || 0) >= TOPE_DIA || !(await esperarIA())) x = { ...respaldo(ultimo.texto, primero), respaldo: true, creditos: 0, error: hayIA() ? 'tope del día' : 'IA no disponible' };
  else x = await responder({ mensajes, contexto: { canal: pieza ? 'instagram' : 'web', primero, pieza, ahora: horaArg(), publicaciones }, ...(d.borrador ? { instrucciones: await borrador(), esfuerzo: ['low', 'medium', 'high'].includes(d.esfuerzo) ? d.esfuerzo : undefined } : {}) });
  if (x.error) console.error('asesor web:', x.error);
  await anotar({ web: 1, [x.respaldo ? 'web_respaldo' : 'web_ia']: 1, creditos: x.creditos || 0, pedidos: x.pedido ? 1 : 0, pases: x.pasar ? 1 : 0, temas: temaDe(ultimo.texto) }).catch(e => console.error('contador', String(e)));
  return r(200, {
    texto: x.texto, tarjetas: (x.tarjetas || []).map(tarjeta).filter(Boolean), pedido: x.pedido ? { link: 'https://' + x.pedido.link, total: x.pedido.total } : null,
    ...(d.prueba ? { prueba: { modelo: x.modelo, vueltas: x.vueltas, creditos: Math.round((x.creditos || 0) * 1000) / 1000, fallas: x.fallas, respaldo: !!x.respaldo, error: x.error, pasar: x.pasar } } : {}),
  });
};
export const config = { path: '/api/asesor', rateLimit: { windowLimit: 25, windowSize: 60, aggregateBy: ['ip', 'domain'] } };
