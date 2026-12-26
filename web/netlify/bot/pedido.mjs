// Cuentas y links de pedido del asesor. Nunca suma la IA: suma esto.
import datos from './datos.json' with { type: 'json' };

export const ENVIOS = { amba: { nombre: 'CABA y GBA', costo: 9900 }, interior: { nombre: 'resto del país', costo: 14900 } };
export const SITIO = 'basesuplementos.netlify.app';
export const WHATSAPP = 'wa.me/5491121789431';
export const PRODUCTO = Object.fromEntries(datos.productos.map(p => [p.id, p]));
export const COMBO = Object.fromEntries(datos.combos.map(c => [c.id, c]));
/** Para comparar parejo entre marcas y tamaños: cuánto salen 5 g de creatina o 25 g de proteína. */
export function rinde(p) {
  const g = p?.gramos && p.porciones ? { CREATINA: 5, 'PROTEÍNAS': 25 }[p.categoria] : 0;
  return g ? { g, que: g === 5 ? 'creatina' : 'proteína', precio: Math.round(p.transferencia / (p.porciones * p.gramos) * g) } : null;
}
export const pesos = n => '$' + Math.round(n).toLocaleString('es-AR').replace(/[\s,]/g, '.');
export const nombreDe = (id) => {
  if (COMBO[id]) return COMBO[id].nombre;
  const p = PRODUCTO[id];
  return `${p.marca} ${p.nombre} ${p.presentacion}`;
};

// Código corto del link /p/…: «61b-68x2-cs_ba» = 1 Star Whey (sabor 2), 2 creatinas Star, 1 Combo Star (whey sabor 2, creatina sabor 1)
const COD_COMBO = { 'combo-star': 'cs', 'combo-ena': 'ce', 'combo-gold': 'cg', 'combo-2x-creatina': 'cc' };
const DE_COD = Object.fromEntries(Object.entries(COD_COMBO).map(([k, v]) => [v, k]));

const sinTilde = s => String(s ?? '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().trim();
export function indiceSabor(p, sabor) {
  if (!sabor || !p.sabores.length) return -1;
  const s = sinTilde(sabor);
  const i = p.sabores.findIndex(x => sinTilde(x) === s);
  return i >= 0 ? i : p.sabores.findIndex(x => sinTilde(x).includes(s) || s.includes(sinTilde(x)));
}

const letra = i => (i >= 0 ? String.fromCharCode(97 + i) : '');

export function codificar(lineas) {
  return lineas.map(l => {
    const n = l.cantidad > 1 ? `x${l.cantidad}` : '';
    if (COMBO[l.id]) {
      const s = (l.sabores || []).map((x, k) => letra(indiceSabor(PRODUCTO[COMBO[l.id].productos[k]], x)) || '0').join('');
      return COD_COMBO[l.id] + (/[a-w]/.test(s) ? '_' + s : '') + n;
    }
    return l.id + letra(indiceSabor(PRODUCTO[l.id], l.sabor)) + n;
  }).join('-');
}

export function decodificar(codigo) {
  const lineas = [];
  for (const t of String(codigo || '').toLowerCase().split('-').slice(0, 20)) {
    const c = t.match(/^(c[segc])(?:_([a-w0]{1,3}))?(?:x(\d{1,2}))?$/);
    if (c) {
      const id = DE_COD[c[1]];
      const sabores = c[2] ? COMBO[id].productos.map((p, k) => PRODUCTO[p].sabores[(c[2].charCodeAt(k) || 0) - 97] || null) : null;
      lineas.push({ id, cantidad: limite(c[3]), ...(sabores?.some(Boolean) ? { sabores } : {}) });
      continue;
    }
    const m = t.match(/^(\d{1,3})([a-w])?(?:x(\d{1,2}))?$/);
    if (!m || !PRODUCTO[m[1]]) continue;
    const p = PRODUCTO[m[1]];
    lineas.push({ id: m[1], cantidad: limite(m[3]), ...(m[2] ? { sabor: p.sabores[m[2].charCodeAt(0) - 97] } : {}) });
  }
  return lineas;
}
const limite = n => Math.min(20, Math.max(1, Math.trunc(Number(n) || 1)));

/** Busca la combinación de combos que más ahorra para esos productos (son 4 combos: se prueban todas). */
export function mejorConCombos(lineas) {
  const cant = {};
  for (const l of lineas) if (PRODUCTO[l.id]) cant[l.id] = (cant[l.id] || 0) + l.cantidad;
  const usa = datos.combos.map(c => ({ c, req: c.productos.reduce((a, id) => ({ ...a, [id]: (a[id] || 0) + 1 }), {}), ahorro: c.separado - c.transferencia }));
  let mejor = { ahorro: 0, combos: [] };
  const probar = (i, resto, ahorro, combos) => {
    if (ahorro > mejor.ahorro) mejor = { ahorro, combos: [...combos] };
    if (i === usa.length) return;
    const { c, req } = usa[i];
    const tope = Math.min(...Object.entries(req).map(([id, n]) => Math.floor((resto[id] || 0) / n)));
    for (let k = tope; k >= 0; k--) {
      const r = { ...resto };
      for (const [id, n] of Object.entries(req)) r[id] = (r[id] || 0) - n * k;
      probar(i + 1, r, ahorro + usa[i].ahorro * k, k ? [...combos, { id: c.id, cantidad: k }] : combos);
    }
  };
  probar(0, cant, 0, []);
  if (!mejor.combos.length) return null;
  // de cada producto pedido, qué sabores van adentro de los combos y qué queda suelto
  const bolsa = {};
  for (const l of lineas) if (PRODUCTO[l.id]) (bolsa[l.id] ||= []).push(...Array(l.cantidad).fill(l.sabor || null));
  for (const x of mejor.combos) {
    x.sabores = COMBO[x.id].productos.map(id => bolsa[id].shift());
    for (let k = 1; k < x.cantidad; k++) for (const id of COMBO[x.id].productos) bolsa[id].shift();
    if (!x.sabores.some(Boolean)) delete x.sabores;
  }
  const sueltos = lineas.filter(l => !PRODUCTO[l.id]);
  for (const [id, sab] of Object.entries(bolsa)) for (const s of sab) {
    const ya = sueltos.find(l => l.id === id && (l.sabor || null) === s);
    if (ya) ya.cantidad++; else sueltos.push({ id, cantidad: 1, ...(s ? { sabor: s } : {}) });
  }
  return { ahorro: mejor.ahorro, lineas: [...mejor.combos, ...sueltos] };
}

const suma = (lineas, cual) => lineas.reduce((s, l) => s + (COMBO[l.id] || PRODUCTO[l.id])[cual] * l.cantidad, 0);

/** Herramienta «calcular_pedido»: recibe ids y cantidades, devuelve los totales ya escritos y el link. */
export function calcularPedido({ productos, zona } = {}) {
  const lineas = [], errores = [];
  for (const x of (Array.isArray(productos) ? productos : []).slice(0, 20)) {
    const id = String(x?.id ?? '').trim();
    const p = PRODUCTO[id], c = COMBO[id];
    if (!p && !c) { errores.push(`No existe el producto «${id}».`); continue; }
    const l = { id, cantidad: limite(x.cantidad) };
    if (p && x.sabor) {
      const i = indiceSabor(p, x.sabor);
      if (i >= 0) l.sabor = p.sabores[i]; else errores.push(`${nombreDe(id)} no viene en «${x.sabor}». Sabores: ${p.sabores.join(', ') || 'uno solo'}.`);
    }
    const igual = lineas.find(q => q.id === l.id && q.sabor === l.sabor);
    if (igual) igual.cantidad = limite(igual.cantidad + l.cantidad); else lineas.push(l);
  }
  if (!lineas.length) return { error: errores.join(' ') || 'No hay productos para sumar.' };
  const combo = mejorConCombos(lineas);
  const final = combo ? combo.lineas : lineas;
  const t = suma(final, 'transferencia'), li = suma(final, 'lista');
  const unidades = lineas.reduce((s, l) => s + l.cantidad * (COMBO[l.id] ? COMBO[l.id].productos.length : 1), 0);
  const r = {
    detalle: lineas.map(l => `${l.cantidad} × ${nombreDe(l.id)}${l.sabor ? ` (${l.sabor})` : ''}: ${pesos((COMBO[l.id] || PRODUCTO[l.id]).transferencia * l.cantidad)}`),
    total_transferencia_o_efectivo: pesos(t),
    total_mercado_pago: `${pesos(li)} (precio de lista, sin envío)`,
    link_pedido: `${SITIO}/p/${codificar(final)}`,
  };
  if (combo) r.combo_aplicado = `${combo.lineas.filter(l => COMBO[l.id]).map(l => (l.cantidad > 1 ? l.cantidad + ' × ' : '') + COMBO[l.id].nombre).join(' + ')}: ya está en el total. Por separado serían ${pesos(t + combo.ahorro)}, ahorra ${pesos(combo.ahorro)}.`;
  const faltan = lineas.filter(l => PRODUCTO[l.id]?.sabores.length > 1 && !l.sabor).map(l => `${PRODUCTO[l.id].marca} ${PRODUCTO[l.id].nombre}: ${PRODUCTO[l.id].sabores.join(', ')}`);
  if (faltan.length) r.falta_elegir_sabor = faltan;
  if (ENVIOS[zona]) r.total_mercado_pago_con_envio = `${pesos(li + ENVIOS[zona].costo)} (con envío a ${ENVIOS[zona].nombre}, ${pesos(ENVIOS[zona].costo)})`;
  if (unidades >= 10) r.aviso = 'Son muchas unidades: ofrecé también la lista mayorista (se pide por WhatsApp con la palabra MAYORISTA).';
  if (errores.length) r.errores = errores;
  return { ...r, _lineas: final };
}
