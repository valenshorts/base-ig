// Lo que el asesor sabe y las herramientas que puede usar. Cómo habla y qué puede decir está en instrucciones.md (se edita
// como cualquier texto). Precios y sabores salen de datos.json, que se arma en cada deploy desde la tienda.
import datos from './datos.json' with { type: 'json' };
import texto from './instrucciones.json' with { type: 'json' };
import { pesos, ENVIOS, SITIO, WHATSAPP, PRODUCTO, COMBO } from './pedido.mjs';

const ORDEN = ['CREATINA', 'PROTEÍNAS', 'PRE ENTRENOS', 'AMINOÁCIDOS', 'VITAMINAS', 'COLÁGENOS', 'GANADORES DE PESO', 'QUEMADORES', 'ISOTÓNICAS', 'BARRAS PROTEICAS', 'OTROS'];
const linea = p => {
  const c = [`${p.id} | ${p.marca} ${p.nombre}, ${p.presentacion} | ${pesos(p.transferencia)} | lista ${pesos(p.lista)}`];
  if (p.sabores.length) c.push(`sabores: ${p.sabores.join(', ')}`);
  if (p.porciones) c.push(`${p.porciones} porciones${p.gramos ? ` de ${p.gramos} g de ${p.categoria === 'CREATINA' ? 'creatina' : 'proteína'}` : ''} (${pesos(p.transferencia / p.porciones)} cada una)`);
  return c.join(' | ');
};
export const catalogoTexto = () => [
  ...datos.combos.map(c => `${c.id} | ${c.nombre}: ${c.productos.map(i => `${PRODUCTO[i].nombre} ${PRODUCTO[i].presentacion} [${i}]`).join(' + ')} | ${pesos(c.transferencia)} | lista ${pesos(c.lista)} | ahorra ${pesos(c.separado - c.transferencia)}`),
  ...ORDEN.flatMap(cat => {
    const l = datos.productos.filter(p => p.categoria === cat);
    return l.length ? [`\n${cat} (desde ${pesos(Math.min(...l.map(p => p.transferencia)))})`, ...l.map(linea)] : [];
  }),
  ...datos.productos.filter(p => !ORDEN.includes(p.categoria)).map(linea),
].join('\n');

const FIJOS = { wa: WHATSAPP, web: SITIO, 'envio-amba': pesos(ENVIOS.amba.costo), 'envio-interior': pesos(ENVIOS.interior.costo) };
/** Completa instrucciones.md: {{68}} = precio por transferencia del producto 68, {{combo-star}} = el del combo, {{catalogo}}, {{wa}}, {{web}}… */
export const rellenar = t => t.replace(/\{\{([\w-]+)\}\}/g, (_, k) => {
  if (k === 'catalogo') return catalogoTexto();
  if (FIJOS[k]) return FIJOS[k];
  const x = COMBO[k] || PRODUCTO[k];
  if (!x) throw new Error(`instrucciones.md usa {{${k}}} y no existe`);
  return pesos(x.transferencia);
});
export const INSTRUCCIONES = rellenar(texto.instrucciones);

export const HERRAMIENTAS = [
  {
    name: 'calcular_pedido',
    description: 'Suma productos del catálogo, aplica el combo que más conviene y arma el link del pedido. Usala siempre que haya que sumar o cuando la persona quiere comprar. Devuelve los totales ya escritos: copialos tal cual. No escribas nada antes de tener el resultado.',
    input_schema: {
      type: 'object',
      properties: {
        productos: {
          type: 'array', minItems: 1, maxItems: 20,
          items: {
            type: 'object',
            properties: {
              id: { type: 'string', description: 'id del catálogo, por ejemplo «68» o «combo-star»' },
              cantidad: { type: 'integer', minimum: 1, maximum: 20 },
              sabor: { type: 'string', description: 'Solo si la persona lo eligió' },
            },
            required: ['id', 'cantidad'],
          },
        },
        zona: { type: 'string', enum: ['amba', 'interior'], description: 'Solo si la persona dijo dónde vive y va a pagar con Mercado Pago' },
      },
      required: ['productos'],
    },
  },
  {
    name: 'mostrar_productos',
    description: 'Muestra tarjetas con foto, precio y botón de compra debajo de tu mensaje. Máximo 5. En el mismo turno escribí la respuesta completa a lo que te preguntaron.',
    input_schema: {
      type: 'object',
      properties: { ids: { type: 'array', items: { type: 'string' }, minItems: 1, maxItems: 5, description: 'ids del catálogo, el más recomendado primero' } },
      required: ['ids'],
    },
  },
  {
    name: 'pasar_a_valentin',
    description: 'Avisa a Valentín que este chat necesita que conteste una persona. En el mismo turno escribí la respuesta completa para la persona.',
    input_schema: {
      type: 'object',
      properties: {
        motivo: { type: 'string', enum: ['descuento', 'reclamo', 'pedido_hecho', 'mayorista', 'dato_que_no_se', 'pide_persona', 'delicado'] },
        resumen: { type: 'string', description: 'Qué necesita, en una oración' },
      },
      required: ['motivo', 'resumen'],
    },
  },
];
