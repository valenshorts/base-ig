// /api/asesor/resumen: cuántas consultas contestó el asesor por día y de qué tema. Solo números, nunca mensajes.
import { resumen } from '../bot/memoria.mjs';

export default async () => {
  try { return new Response(JSON.stringify(await resumen(), null, 1), { headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } }); }
  catch (e) { return new Response(JSON.stringify({ error: String(e) }), { status: 500, headers: { 'content-type': 'application/json' } }); }
};
export const config = { path: '/api/asesor/resumen' };
