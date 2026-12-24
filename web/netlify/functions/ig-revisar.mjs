// Cada 3 minutos (de 8 a 2, hora argentina) mira si quedó algún mensaje sin contestar.
import { conexion, conversaciones, renovar } from '../bot/instagram.mjs';
import { ajustes, atender, limpiar } from '../bot/atender.mjs';

export default async () => {
  let c = await conexion();
  if (!c) return;
  const aj = await ajustes();
  if (aj.instagram === 'apagado') return;
  c = await renovar(c).catch(e => (console.error('renovar:', e.message), c));
  const recientes = (await conversaciones(c.clave)).filter(x => Date.now() - Date.parse(x.updated_time) < 23 * 3600e3);
  const hecho = {};
  for (const conv of recientes.slice(0, 12)) {
    const r = await atender(c, conv, aj).catch(e => (console.error('asesor:', e.message), 'error'));
    hecho[r] = (hecho[r] || 0) + 1;
  }
  if (hecho.contesto || hecho.error) console.log('revisión:', JSON.stringify(hecho));
  if (new Date().getUTCHours() === 11 && new Date().getUTCMinutes() < 3) await limpiar().catch(() => {});
};
export const config = { schedule: '*/3 0-4,11-23 * * *' };
