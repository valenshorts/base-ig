// Link corto del pedido que arma el asesor: basesuplementos.netlify.app/p/61b-68x2-cs_ba
// Cuenta la apertura y lleva a la tienda con el carrito ya cargado.
import { decodificar, codificar } from '../bot/pedido.mjs';
import { anotar } from '../bot/memoria.mjs';

export default async (req, context) => {
  const lineas = decodificar(decodeURIComponent(context.params?.codigo || new URL(req.url).pathname.split('/p/')[1] || ''));
  if (lineas.length) await anotar({ links_abiertos: 1 }).catch(e => console.error('contador', String(e)));
  const destino = lineas.length ? `/?pedido=${codificar(lineas)}&utm_source=instagram&utm_medium=asesor` : '/?utm_source=instagram&utm_medium=asesor';
  return new Response(null, { status: 302, headers: { Location: destino, 'Cache-Control': 'no-store' } });
};
export const config = { path: '/p/:codigo' };
