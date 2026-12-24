// ¿Está conectado el bot a Instagram? Lo mira /conectar. La clave nunca sale de acá.
import { conexion } from '../bot/instagram.mjs';

export default async () => {
  const c = await conexion().catch(() => null);
  return new Response(JSON.stringify({ conectado: !!c, ...(c ? { usuario: c.usuario } : {}) }), { headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });
};
export const config = { path: '/api/ig/conectar' };
