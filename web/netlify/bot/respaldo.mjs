// Respuesta sin IA: sale si la IA falla, tarda o se terminan los créditos. Nadie se queda sin contestación.
import datos from './datos.json' with { type: 'json' };
import { pesos, ENVIOS, SITIO, WHATSAPP, PRODUCTO, COMBO } from './pedido.mjs';

const $ = id => pesos((COMBO[id] || PRODUCTO[id]).transferencia);
const limpio = s => String(s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
const pedir = `Para pedir, WhatsApp (solo mensajes): ${WHATSAPP}`;
const TEMAS = [
  ['mayorista', /mayor|revend|distribu|gimnasio|dietetica|local/, () => [`Sí, vendemos por mayor. Mandá MAYORISTA al WhatsApp (solo mensajes), ${WHATSAPP}, y te pasan la lista y las condiciones.\n\n¿Es para un local o para revender por tu cuenta?`, []]],
  ['envio', /envi|llega|mandan|correo|pag[ao]|tarjeta|cuota|transfer|efectivo|mercado/, () => [`Enviamos a todo el país, a cargo de quien compra.\n\n• Por WhatsApp, ${WHATSAPP}: transferencia o efectivo con 10% OFF. El envío se pasa con el pedido.\n• En la web, ${SITIO}: Mercado Pago a precio de lista. Envío a CABA y GBA ${pesos(ENVIOS.amba.costo)}, resto del país ${pesos(ENVIOS.interior.costo)}.\n\n¿De qué zona sos?`, []]],
  ['combos', /combo|promo|oferta|juntos|pack/, () => [`Combos, por transferencia o efectivo:\n\n${datos.combos.map(c => `• ${c.nombre}: ${pesos(c.transferencia)}`).join('\n')}\n\n${pedir}\n\n¿Qué te gustaría que lleve?`, datos.combos.map(c => c.id)]],
  ['creatina', /creat/, () => [`Creatinas de 300 g, por transferencia o efectivo: Gold ${$('34')}, Star ${$('68')} y ENA ${$('83')}.\n\n${pedir}\n\n¿Cuál te interesa?`, ['34', '68', '83']]],
  ['proteina', /prote|whey|isolate|batido/, () => [`Proteínas, por transferencia o efectivo: ENA 907 g ${$('82')}, MyProtein 1 kg ${$('58')} y Star 2 lb ${$('61')}.\n\n${pedir}\n\n¿Cuál te interesa?`, ['82', '58', '61']]],
];
export function respaldo(texto, primero) {
  const t = limpio(texto);
  const x = TEMAS.find(([, re]) => re.test(t));
  // Si no se sabe de qué habla (un chiste, un emoji, algo personal) no se le tira una lista de precios: lo ve Valentín
  const [r, tarjetas] = x ? x[2]() : [`Te leí, y esto lo contesta Valentín en un rato. Si es por un precio o un pedido, el catálogo completo está en ${SITIO}/ig y el WhatsApp (solo mensajes) es ${WHATSAPP}.`, []];
  return { texto: (primero ? '¡Buenas! Soy el asistente automático de BASE 🤖\n\n' : '') + r, tarjetas, tema: x ? x[0] : 'otro', pasar: x ? null : { motivo: 'dato_que_no_se', resumen: 'La IA no respondió y no supe de qué hablaba. Fijate vos.' } };
}
