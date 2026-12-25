// ¿Está conectado el bot a Instagram? Lo mira /conectar. Las claves nunca salen de acá: solo sí o no, y cantidades.
import { conexion, secretoApp } from '../bot/instagram.mjs';
import { tienda } from '../bot/memoria.mjs';

export default async () => {
  const [c, s, q] = await Promise.all([conexion().catch(() => null), secretoApp().catch(() => ''), tienda().get('ig/chequeo', { type: 'json' }).catch(() => null)]);
  return new Response(JSON.stringify({ conectado: !!c, clave: !!s, ...(c ? { usuario: c.usuario, chequeo: q } : {}) }), { headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });
};
export const config = { path: '/api/ig/conectar' };
