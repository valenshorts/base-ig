// Cada 3 minutos (de 8 a 2, hora argentina) mira si quedó algún mensaje sin contestar.
import { conexion, conversaciones, chequear } from '../bot/instagram.mjs';
import { ajustes, atender, limpiar, recordar } from '../bot/atender.mjs';
import { avisarCada } from '../bot/avisos.mjs';
import { revisarComentarios } from '../bot/comentarios.mjs';
import { tienda } from '../bot/memoria.mjs';

export default async () => {
  const c = await conexion();
  if (!c) return;
  const aj = await ajustes();
  if (aj.instagram === 'apagado' && !['prueba', 'activo'].includes(aj.comentarios)) return;
  let recientes;
  try { recientes = (await conversaciones(c)).filter(x => Date.now() - Date.parse(x.updated_time) < 23 * 3600e3); }
  catch (e) {
    console.error('no pude leer Instagram:', e.message);
    if (e.codigo === 190) await avisarCada(24, 'clave', { titulo: 'El bot se desconectó de Instagram', cuerpo: 'La clave dejó de servir. Decile a Claude que lo vuelva a conectar.', url: '/avisos', marca: 'clave' });
    return;
  }
  // Un chat sin movimiento desde la última vuelta no se vuelve a leer: menos llamadas y menos créditos
  const s = tienda(), antes = (await s.get('ig/visto', { type: 'json' }).catch(() => null)) || {}, visto = {}, hecho = {};
  for (const conv of recientes.slice(0, 12)) {
    const marca = `${conv.updated_time} ${aj.instagram}`;
    if (antes[conv.id] === marca) { visto[conv.id] = marca; continue; }
    const r = await atender(c, conv, aj).catch(e => (console.error('asesor:', e.message), 'error'));
    hecho[r] = (hecho[r] || 0) + 1;
    if (!['error', 'reintentar', 'espera-a-valentin', 'sigue-escribiendo', 'ya-lo-atiende-otro'].includes(r)) visto[conv.id] = marca;
  }
  if (JSON.stringify(visto) !== JSON.stringify(antes)) await s.setJSON('ig/visto', visto);
  await revisarComentarios(c, aj).catch(e => console.error('comentarios:', e.message));
  await recordar(c).catch(e => console.error('recordar:', e.message));
  if (hecho.contesto || hecho.error) console.log('revisión:', JSON.stringify(hecho));
  if (new Date().getUTCMinutes() < 3) await chequear(c).catch(e => console.error('chequeo:', e.message)); // cuántos chats deja leer Meta
  if (new Date().getUTCHours() === 11 && new Date().getUTCMinutes() < 3) await limpiar().catch(() => {});
};
export const config = { schedule: '*/3 0-4,11-23 * * *' };
