// El asesor de BASE: recibe la charla, contesta con Claude y controla la respuesta antes de que salga.
// Lo usan el chat de la web (functions/asesor.mjs) y los mensajes de Instagram (functions/ig-atender.mjs).
import datos from './datos.json' with { type: 'json' };
import { instrucciones as vivas, HERRAMIENTAS } from './saber.mjs';
import { calcularPedido, rinde, PRODUCTO, COMBO, ENVIOS, SITIO, WHATSAPP, pesos, nombreDe } from './pedido.mjs';
import { claude, MODELO } from './ia.mjs';
import { respaldo } from './respaldo.mjs';

const SIN_VUELTA = new Set(['mostrar_productos', 'pasar_a_valentin']); // herramientas que no traen ningún dato para la respuesta
const MONTO = /\$\s?\d[\d.,]*/g;
const num = s => Number(String(s).replace(/[^\d]/g, ''));
const FIJOS = new Set([
  ...datos.productos.flatMap(p => [p.transferencia, p.lista, ...(p.porciones ? [Math.round(p.transferencia / p.porciones)] : []), ...(rinde(p) ? [rinde(p).precio] : [])]),
  ...datos.combos.flatMap(c => [c.transferencia, c.lista, c.separado, c.separado - c.transferencia]),
  ...Object.values(ENVIOS).map(e => e.costo),
]);
const montosDe = s => (String(s).match(MONTO) || []).map(num);

/** Qué tiene de malo un texto antes de mandarlo. Lista vacía = puede salir. */
export function controlar(texto, { montos = new Set(), links = new Set(), persona = '' } = {}) {
  const f = [];
  const t = String(texto || '');
  if (!t.trim()) return ['la respuesta está vacía'];
  const dijo = new Set((String(persona).match(/\d[\d.]*/g) || []).flatMap(x => [num(x), num(x) * 1000]));
  for (const x of t.matchAll(MONTO)) {
    const m = num(x[0]);
    if (FIJOS.has(m) || montos.has(m)) continue;
    // un monto que dijo la persona se puede nombrar («con $50.000 te alcanza»), pero nunca como precio de algo
    const comoPrecio = /(te l[aeo]s? dejo|sale[ns]?|cuesta[ns]?|vale[ns]?|queda[ns]?|precio)\W+(?:[\wáéíóú]+\W+){0,2}$/i.test(t.slice(0, x.index));
    if (!dijo.has(m) || comoPrecio) f.push(`el monto ${pesos(m)} no sale del catálogo ni de calcular_pedido`);
  }
  if (/\b\d+([.,]\d+)?\s?(lucas|luca|k|mil pesos)\b/i.test(t)) f.push('escribí los precios completos, por ejemplo $23.800');
  if (/gracias|excelente elecci|con gusto|estimad[oa]/i.test(t)) f.push('usa una palabra prohibida (gracias, excelente elección, con gusto, estimado)');
  if (/tarjetas? (est[aá]n?|abajo|debajo|con foto|del producto)|te (dejo|dejé|muestro|paso) las? tarjetas?/i.test(t)) f.push('habla de las tarjetas en vez de contestar: respondé la pregunta con los datos');
  if (/más vendid|en stock|hay stock|tenemos stock|garantiz/i.test(t)) f.push('promete stock, garantía o «más vendido», y no hay datos de eso');
  for (const m of t.matchAll(/(\d+)\s?%\s?(?:off|de descuento|menos|de rebaja)/gi)) if (Number(m[1]) !== 10) f.push(`promete un ${m[1]}% de descuento que no existe`);
  for (const u of t.match(/(?:https?:\/\/)?(?:[a-z0-9-]+\.)+(?:com|ar|app|me|net|org|io)(?:\/[^\s)]*)?/gi) || []) {
    const x = u.replace(/^https?:\/\//, '').replace(/[.,;:!?]+$/, '');
    if (x === WHATSAPP || x === SITIO || x === SITIO + '/ig' || links.has(x)) continue;
    f.push(x.startsWith(SITIO + '/p/') ? `el link ${x} no lo armó calcular_pedido` : `el link ${x} no es de BASE`);
  }
  if (new TextEncoder().encode(t).length > 990) f.push('es demasiado largo: máximo 900 caracteres');
  return f;
}

// A veces escribe el nombre de la herramienta en vez de usarla: eso nunca le llega a la persona
const plano = t => String(t).replace(/\[\s*(?:mostrar_productos|calcular_pedido|pasar_a_valentin|Sistema)[^\]]*\]:?/gi, '').replace(/\*\*(.+?)\*\*/g, '$1').replace(/^#+\s*/gm, '').replace(/^\s*[-*]\s+/gm, '• ').replace(/\s*—\s*/g, ', ').replace(/\n{3,}/g, '\n\n').trim();

/** Junta mensajes seguidos de la misma persona (la API pide que se alternen) y arranca siempre con la persona. */
export function armarCharla(mensajes) {
  const r = [];
  for (const m of mensajes) {
    const role = m.de === 'persona' ? 'user' : 'assistant';
    const c = [];
    if (m.imagen && role === 'user') c.push({ type: 'image', source: m.imagen });
    if (String(m.texto || '').trim()) c.push({ type: 'text', text: String(m.texto).slice(0, 1500) });
    if (!c.length) continue;
    const ult = r.at(-1);
    if (ult?.role === role) ult.content.push(...c); else r.push({ role, content: c });
  }
  while (r.length && r[0].role === 'assistant') r[0] = { role: 'user', content: [{ type: 'text', text: '(BASE escribió primero: ' + r[0].content.map(x => x.text || '').join(' ').slice(0, 300) + ')' }] };
  // dos «user» seguidos después del ajuste anterior
  for (let i = r.length - 1; i > 0; i--) if (r[i].role === r[i - 1].role) { r[i - 1].content.push(...r[i].content); r.splice(i, 1); }
  return r;
}

export function describirContexto(c = {}) {
  const l = ['# Este mensaje'];
  l.push({
    web: 'Te escriben desde el chat de la tienda web. Valentín no puede contestar por este chat: si hace falta una persona, en vez de «le paso el chat» decile que le escriba por WhatsApp.',
    comentario: 'La persona comentó en público un posteo o video de BASE y vos le escribís por privado. Instagram te deja mandarle UN solo mensaje: contestá lo que preguntó con precio y link, y cerrá con una pregunta para que responda. No uses mostrar_productos.',
  }[c.canal] || 'Te escriben por mensaje privado de Instagram.');
  l.push(c.primero ? 'Es el primer mensaje de la charla: presentate como dice arriba.' : 'La charla ya empezó: no saludes ni te presentes de nuevo.');
  if (c.ahora) l.push(`Ahora es ${c.ahora} (hora de Argentina).`);
  if (c.antes?.length) l.push(`Lo que se habló otro día, solo para que lo sepas. NO lo contestes ni lo menciones, salvo que el mensaje de ahora siga con ese tema o reclame una respuesta:\n${c.antes.map(x => `- ${x.de === 'persona' ? 'Persona' : 'BASE'}: ${x.texto}`).join('\n')}`);
  if (c.pieza?.antes) l.push(`Más temprano en esta charla contestó una historia o posteo de BASE: ${c.pieza.muestra} Tenelo en cuenta solo si habla de eso.`);
  else if (c.pieza) {
    l.push(`La persona ${c.canal === 'comentario' ? 'comentó' : 'contesta'} ${c.pieza.tipo === 'historia' ? 'esta historia' : c.pieza.tipo === 'reel' ? 'este video' : 'este posteo'} de BASE${c.pieza.cuando ? ` (${c.pieza.cuando})` : ''}: ${c.pieza.muestra}`);
    const ids = (c.pieza.productos || []).filter(i => PRODUCTO[i] || COMBO[i]);
    if (ids.length) l.push(`Productos que se ven: ${ids.map(i => `${nombreDe(i)} [${i}], ${pesos((PRODUCTO[i] || COMBO[i]).transferencia)}`).join(' · ')}. Si habla de «esto», «ese», «todos» o «los ${ids.length}», son estos: contestá sobre ellos.`);
  } else if (c.piezaDesconocida) l.push('La persona contesta una historia de BASE, pero no sabés cuál. NO supongas que habla de lo que venían charlando: preguntale qué producto era.' + (c.historiasVivas?.length ? `\nLas que están subidas ahora:\n${c.historiasVivas.map(x => '- ' + x).join('\n')}` : ''));
  if (c.publicaciones?.length) l.push(`Lo último que publicó BASE, por si lo nombra (si no, no lo menciones):\n${c.publicaciones.map(x => '- ' + x).join('\n')}`);
  return l.join('\n');
}

export async function responder({ mensajes, contexto = {}, llm = claude, modelo = MODELO, esfuerzo, instrucciones }) {
  const ultimo = mensajes.filter(m => m.de === 'persona').at(-1)?.texto || '';
  const persona = mensajes.filter(m => m.de === 'persona').map(m => m.texto).join('\n');
  const dijoBase = [...(contexto.antes || []), ...mensajes].filter(m => m.de !== 'persona');
  const montos = new Set(dijoBase.flatMap(m => montosDe(m.texto)));
  const links = new Set(dijoBase.flatMap(m => String(m.texto).match(new RegExp(SITIO.replaceAll('.', '\\.') + '/p/[\\w-]+', 'g')) || []));
  const system = [
    { type: 'text', text: instrucciones || await vivas(), cache_control: { type: 'ephemeral' } },
    { type: 'text', text: describirContexto(contexto) },
  ];
  const charla = armarCharla(mensajes);
  // Al lado del mensaje, no solo en el contexto: si no, le ganaba lo que venían hablando («cuánto sale?» sobre otra historia)
  if (contexto.pieza && !contexto.pieza.antes && charla.at(-1)?.role === 'user') charla.at(-1).content.push({ type: 'text', text: `[Sistema] Ese último mensaje contesta ${contexto.pieza.tipo === 'historia' ? 'una historia' : 'una publicación'} de BASE: ${contexto.pieza.muestra}\nHabla de ESO, no de lo que venían charlando antes.` });
  const r = { texto: '', tarjetas: [], pedido: null, pasar: null, creditos: 0, vueltas: 0, modelo, fallas: [] };
  try {
    let correcciones = 0;
    for (r.vueltas = 1; r.vueltas <= 6; r.vueltas++) {
      const j = await llm({ system, messages: charla, tools: HERRAMIENTAS, modelo, esfuerzo });
      r.creditos += j.creditos || 0;
      const usos = (j.content || []).filter(b => b.type === 'tool_use');
      const texto = plano((j.content || []).filter(b => b.type === 'text').map(b => b.text).join('\n').trim());
      const resultados = usos.map(u => ({ type: 'tool_result', tool_use_id: u.id, content: JSON.stringify(usar(u, r, montos, links)) }));
      // Si contestó en el mismo turno en que mostró tarjetas o avisó a Valentín, esa ya es la respuesta: otra vuelta la perdía
      // («las tarjetas están abajo») y costaba el doble. Solo hay que seguir si pidió una cuenta o no escribió nada.
      if (usos.length && (!texto || usos.some(u => !SIN_VUELTA.has(u.name)))) {
        charla.push({ role: 'assistant', content: j.content });
        charla.push({ role: 'user', content: [...resultados, { type: 'text', text: '[Sistema] La persona todavía no vio nada de lo que escribiste en este turno. Mandá ahora el mensaje completo, que conteste todo lo que preguntó.' }] });
        continue;
      }
      const malas = controlar(texto, { montos, links, persona });
      if (!malas.length) { r.texto = presentar(texto, contexto); break; }
      r.fallas.push(...malas);
      if (++correcciones > 2) throw new Error('no pasó el control: ' + malas.join('; '));
      charla.push({ role: 'assistant', content: j.content?.length ? j.content : [{ type: 'text', text: texto || '…' }] });
      charla.push({ role: 'user', content: [...resultados, { type: 'text', text: `[Control automático de BASE, no es la persona] Tu respuesta no salió porque ${malas.join('; ')}. Escribila de nuevo, completa y corregida, sin mencionar este control.` }] });
    }
    if (!r.texto) throw new Error('se quedó sin respuesta');
  } catch (e) {
    const b = respaldo(ultimo, contexto.primero);
    return { ...r, texto: b.texto, tarjetas: b.tarjetas, pasar: r.pasar || b.pasar, pedido: null, respaldo: true, error: String(e?.message || e).slice(0, 300) };
  }
  return r;
}

function usar(u, r, montos, links) {
  const i = u.input || {};
  if (u.name === 'calcular_pedido') {
    const { _lineas, ...x } = calcularPedido(i);
    if (_lineas) {
      montosDe(JSON.stringify(x)).forEach(m => montos.add(m));
      links.add(x.link_pedido);
      r.pedido = { link: x.link_pedido, total: x.total_transferencia_o_efectivo, lineas: _lineas };
    }
    return x;
  }
  if (u.name === 'mostrar_productos') {
    const ids = [...new Set((i.ids || []).map(String))].filter(x => PRODUCTO[x] || COMBO[x]).slice(0, 5);
    r.tarjetas = ids;
    return ids.length ? { ok: 'Las tarjetas salen debajo de tu mensaje. Ahora escribí el mensaje.' } : { error: 'Esos ids no existen.' };
  }
  if (u.name === 'pasar_a_valentin') {
    r.pasar = { motivo: String(i.motivo || 'dato_que_no_se'), resumen: String(i.resumen || '').slice(0, 300) };
    return { ok: `Valentín queda avisado. Ahora contestale a la persona: decile que lo ve Valentín y dejale el WhatsApp ${WHATSAPP}.` };
  }
  return { error: 'Esa herramienta no existe.' };
}

// Transparencia: en el primer mensaje siempre se dice que contesta un asistente.
function presentar(t, c) {
  if (!c.primero) return t.replace(/^¡?buenas!?\s*soy el asistente[^.!?¿¡🤖]{0,25}(🤖|[.!])?\s*/iu, '').replace(/^[a-záéíóú]/, x => x.toUpperCase()) || t;
  if (/asistente|assistant/i.test(t)) return t;
  return `¡Buenas! Soy el asistente de BASE 🤖 ${t.replace(/^¡?\s*(buenas|hola)[^\w¿¡]*\s*/i, '')}`;
}

/** El pedido como tarjeta, para Instagram: si el link no quedó escrito en el mensaje, sale como botón. */
export function tarjetaPedido(p) {
  const n = p.lineas.reduce((s, l) => s + l.cantidad * (COMBO[l.id]?.productos.length || 1), 0), id = p.lineas[0].id;
  return { ...tarjeta(id), titulo: n > 1 ? `Tu pedido: ${n} productos` : 'Tu pedido', detalle: 'Elegís sabor y pagás', precio: p.total, link: `https://${p.link}`, boton: 'Ver mi pedido' };
}

/** Datos de una tarjeta para mostrar en el chat de la web o en Instagram. */
export function tarjeta(id) {
  const c = COMBO[id], p = PRODUCTO[id];
  if (!c && !p) return null;
  return {
    id, titulo: c ? c.nombre : `${p.nombre} ${p.marca}`, detalle: c ? 'Combo' : p.presentacion,
    precio: pesos((c || p).transferencia), lista: pesos((c || p).lista),
    foto: `https://${SITIO}/fotos/${c ? c.foto : p.fotos[0]}`,
    link: `https://${SITIO}/p/${c ? { 'combo-star': 'cs', 'combo-ena': 'ce', 'combo-gold': 'cg', 'combo-2x-creatina': 'cc' }[id] : id}`,
  };
}
