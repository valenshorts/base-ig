// Pruebas del asesor sin tocar Instagram ni gastar IA:  node --test web/tests/*.test.mjs
import { test, before, after, beforeEach } from 'node:test';
import assert from 'node:assert/strict';
import http from 'node:http';

const SECRETO = 'a1'.repeat(16), YO = '17841400000000001', ANA = '990000001', AHORA = Date.parse('2026-12-24T18:00:00-03:00');
let srv, U, estado;
const hace = s => new Date(AHORA - s * 1000).toISOString();
const msj = (id, de, texto, seg, mas = {}) => ({ id, from: { id: de, username: de === YO ? 'basesuplementos.ar' : 'ana' }, to: { data: [] }, message: texto, created_time: hace(seg), ...mas });
const PNG = Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==', 'base64');

before(async () => {
  srv = http.createServer((q, r) => {
    const u = new URL(q.url, 'http://x'), j = (o, s = 200) => { r.writeHead(s, { 'content-type': 'application/json' }); r.end(JSON.stringify(o)); };
    let b = ''; q.on('data', x => b += x).on('end', () => {
      const p = u.pathname.replace('/ig/', '');
      if (u.pathname === '/ajustes') return j(estado.ajustes);
      if (u.pathname.startsWith('/piezas/')) return u.pathname.includes('2026-12-2') || true ? j(estado.piezas) : j({}, 404);
      if (u.pathname === '/foto.png') { r.writeHead(200, { 'content-type': 'image/png' }); return r.end(PNG); }
      if (p === 'me/assigned_instagram_accounts') return j({ data: [{ id: YO, username: q.headers.authorization === 'Bearer ' + 'x'.repeat(80) ? 'otra.cuenta' : 'basesuplementos.ar' }] });
      if (p === 'oauth/access_token' && u.searchParams.get('grant_type')) return j(u.searchParams.get('client_secret') === SECRETO ? { access_token: 'app|x' } : { error: { message: 'Error validating client secret.' } });
      if (p === YO + '/media') return j({ data: [{ id: '888', comments_count: 2 }] });
      if (p === '888/comments') return j({ data: Object.values(estado.comentarios).map(x => ({ id: x.id, text: x.text })) });
      if (p === 'oauth/access_token') return j(u.searchParams.get('client_secret') === SECRETO && u.searchParams.get('code') === 'bueno' && u.searchParams.get('code_verifier')?.length > 40 ? { access_token: 'y'.repeat(80) } : { error: { message: 'código malo' } });
      if (p === YO + '/conversations') return j({ data: [{ id: 'conv1', updated_time: hace(5) }] });
      if (p === YO + '/subscribed_apps') return j({ success: true });
      if (/^\d+\/replies$/.test(p)) { estado.publicos.push([p.split('/')[0], JSON.parse(b).message]); return j({ id: 'r1' }); }
      if (/^70000\d$/.test(p)) return j(estado.comentarios[p]);
      if (p === YO + '/messages') { const d = JSON.parse(b); estado.mandados.push(d); const id = 'bot' + estado.mandados.length; estado.msgs.push(msj(id, YO, d.message.text || '', 0)); return j({ recipient_id: d.recipient.id, message_id: id }); }
      if (p === 'conv1') { estado.lecturas++; const m = estado.enLectura?.[estado.lecturas]; if (m) estado.msgs.push(m); return j({ messages: { data: [...estado.msgs].reverse() } }); }
      j({ error: { code: 100, message: 'ruta ' + p } }, 400);
    });
  });
  await new Promise(ok => srv.listen(0, ok)); U = `http://127.0.0.1:${srv.address().port}`;
  Object.assign(process.env, { IG_API: U + '/ig', BOT_INSTRUCCIONES: U + '/no-existe', BOT_AJUSTES: U + '/ajustes', BOT_PIEZAS: U + '/piezas' });
});
after(() => srv.close());
beforeEach(() => {
  estado = { publicos: [], comentarios: {}, msgs: [], mandados: [], lecturas: 0, ajustes: { instagram: 'activo', probar_con: ['valentinwohl'] }, piezas: { historia3: { id: '555', hora: '2026-12-24T18:00-03:00', muestra: 'venta por mayor, en el estante se ven 4 productos.', productos: ['68', '62', '33', '29'] }, reel: { id: '888', hora: '2026-12-23T20:30-03:00', muestra: 'un capítulo de la serie.', productos: ['61'] } } };
  const m = new Map();
  globalThis.asesorTiendaDePrueba = {
    get: async k => (m.has(k) ? JSON.parse(m.get(k)) : null), delete: async k => { m.delete(k); }, mapa: m,
    setJSON: async (k, v, o) => { if (o?.onlyIfNew && m.has(k)) return { modified: false }; m.set(k, JSON.stringify(v)); return { modified: true }; },
    list: async ({ prefix }) => ({ blobs: [...m.keys()].filter(k => k.startsWith(prefix)).map(key => ({ key })) }),
  };
});

const C = { clave: 'k'.repeat(80), id: YO, usuario: 'basesuplementos.ar', desde: AHORA - 6 * 3600e3, vence: AHORA + 50 * 864e5 };
const dice = (texto, ver = () => {}) => async q => { ver(q); return { content: [{ type: 'text', text: texto }] }; };
const correr = async (llm = dice('Sale $23.800. ¿Querés que te la separe?'), mas = {}) => {
  const { atender, ajustes } = await import('../netlify/bot/atender.mjs');
  return atender(C, { id: 'conv1' }, await ajustes(), { ahora: AHORA, dormir: async () => {}, llm, ...mas });
};
const texto = i => estado.mandados[i]?.message?.text;

test('contesta una historia sabiendo qué productos se ven y suma sin la IA', async () => {
  estado.msgs = [msj('m1', ANA, 'Cuanto valen los 4 juntos', 60, { story: { reply_to: { id: '555', link: 'x' } } })];
  let vio; let n = 0;
  const llm = async q => { vio ||= q; return n++ ? { content: [{ type: 'text', text: 'Los 4 salen $177.500. ¿Qué sabor querés?' }] } : { content: [{ type: 'tool_use', id: 't', name: 'calcular_pedido', input: { productos: ['68', '62', '33', '29'].map(id => ({ id, cantidad: 1 })) } }] }; };
  assert.equal(await correr(llm), 'contesto');
  assert.match(vio.system[1].text, /Star Nutrition Platinum Whey Protein/); assert.match(vio.system[1].text, /los 4/);
  assert.match(texto(0), /asistente de BASE 🤖/); assert.match(texto(0), /\$177\.500/);
});
test('no contesta si lo último lo escribió BASE', async () => {
  estado.msgs = [msj('m1', ANA, 'hola', 90), msj('m2', YO, 'buenas', 30)];
  assert.equal(await correr(), 'al-dia'); assert.equal(estado.mandados.length, 0);
});
test('no contesta mensajes de antes de conectar ni de más de 24 horas', async () => {
  estado.msgs = [msj('m1', ANA, 'hola', 7 * 3600)]; assert.equal(await correr(), 'anterior-a-conectar');
  C.desde = AHORA - 40 * 3600e3; estado.msgs = [msj('m1', ANA, 'hola', 30 * 3600)]; assert.equal(await correr(), 'fuera-de-24-horas'); C.desde = AHORA - 6 * 3600e3;
});
test('dos avisos a la vez: una sola respuesta', async () => {
  estado.msgs = [msj('m1', ANA, 'precio creatina', 60)];
  const r = await Promise.all([correr(), correr(), correr()]);
  assert.equal(r.filter(x => x === 'contesto').length, 1); assert.equal(estado.mandados.length, 1);
});
test('si Valentín venía contestando, espera 20 minutos antes de meterse', async () => {
  estado.msgs = [msj('m0', YO, 'dale, te lo separo', 1800), msj('m1', ANA, 'y sale con envio?', 600)];
  assert.equal(await correr(), 'espera-a-valentin'); assert.equal(estado.mandados.length, 0);
  estado.msgs[1].created_time = hace(21 * 60); estado.msgs[0].created_time = hace(40 * 60);
  assert.equal(await correr(), 'contesto'); assert.doesNotMatch(texto(0), /asistente/);
});
test('lo que mandó el bot no se confunde con Valentín', async () => {
  estado.msgs = [msj('m1', ANA, 'hola', 60)]; await correr();
  estado.msgs.push(msj('m9', ANA, 'y la whey?', 0)); estado.msgs.at(-1).created_time = new Date(AHORA + 60e3).toISOString();
  assert.equal(await correr(undefined, { ahora: AHORA + 120e3 }), 'contesto'); assert.equal(estado.mandados.length, 2);
});
test('si Valentín contesta mientras la IA piensa, el bot se calla', async () => {
  estado.msgs = [msj('m1', ANA, 'hola', 60)]; estado.enLectura = { 2: msj('v', YO, 'hola! decime', 0) };
  assert.equal(await correr(), 'contesto-valentin'); assert.equal(estado.mandados.length, 0);
});
test('si sigue escribiendo, espera al mensaje que falta', async () => {
  estado.msgs = [msj('m1', ANA, 'hola', 2)]; estado.enLectura = { 2: msj('m2', ANA, 'cuanto la creatina', 0) };
  assert.equal(await correr(), 'sigue-escribiendo'); assert.equal(estado.mandados.length, 0);
});
test('apagado no contesta; en prueba, solo a la lista', async () => {
  estado.msgs = [msj('m1', ANA, 'hola', 60)]; estado.ajustes.instagram = 'apagado'; assert.equal(await correr(), 'apagado');
  estado.ajustes.instagram = 'prueba'; assert.equal(await correr(), 'apagado');
  estado.msgs[0].from.username = 'valentinwohl'; assert.equal(await correr(), 'contesto');
});
test('mira la foto que mandan', async () => {
  estado.msgs = [msj('m1', ANA, '', 60, { attachments: { data: [{ mime_type: 'image/png', image_data: { url: U + '/foto.png' } }] } })];
  let vio; assert.equal(await correr(dice('Es la Creatina Star, sale $23.800. ¿La querés?', q => { vio = q; })), 'contesto');
  assert.equal(vio.messages[0].content[0].type, 'image');
});
test('si la IA falla, contesta igual con los precios de la tienda', async () => {
  estado.msgs = [msj('m1', ANA, 'precio de la creatina', 60)];
  const cae = async () => { throw new Error('caída'); };
  assert.equal(await correr(cae), 'reintentar'); assert.equal(await correr(cae), 'reintentar'); assert.equal(estado.mandados.length, 0);
  assert.equal(await correr(cae), 'contesto-sin-ia');
  assert.match(texto(0), /Star \$23\.800/); assert.equal(estado.mandados[1].message.attachment.payload.elements.length, 3);
});
test('una mención en una historia no se contesta sola', async () => {
  estado.msgs = [msj('m1', ANA, '', 60, { story: { mention: { id: '1', link: 'x' } } })]; assert.equal(await correr(), 'mencion');
});
test('la clave de otra cuenta se rechaza y la de BASE se guarda', async () => {
  const { conectar } = await import('../netlify/bot/instagram.mjs');
  await assert.rejects(conectar('x'.repeat(80)), /tiene que ser @basesuplementos\.ar/); assert.equal(asesorTiendaDePrueba.mapa.has('ig/conexion'), false);
  assert.deepEqual(await conectar('y'.repeat(80)), { usuario: 'basesuplementos.ar', avisos: true });
});
test('los textos largos se parten y nunca pasan de 1000 bytes', async () => {
  const { partir } = await import('../netlify/bot/instagram.mjs');
  const p = partir(Array.from({ length: 40 }, (_, i) => `• Creatina número ${i} ñandú 🤖 $23.800`).join('\n'));
  assert.ok(p.length > 1 && p.every(x => Buffer.byteLength(x) <= 1000));
});
test('el control frena precios inventados, descuentos y links ajenos', async () => {
  const { controlar } = await import('../netlify/bot/cerebro.mjs');
  assert.ok(controlar('Te la dejo a $19.999').length); assert.ok(controlar('Tenés 15% de descuento').length); assert.ok(controlar('Mirá tienda.com').length); assert.ok(controlar('Sale 23 lucas').length);
  assert.ok(controlar('Dale, te la dejo a $1.000', { persona: 'vendemela a $1000' }).length); assert.deepEqual(controlar('Con $50.000 te alcanza para la Star. ¿Va?', { persona: 'tengo 50 lucas' }), []);
  assert.deepEqual(controlar('La Star de 300 g sale $23.800. Escribile a wa.me/5491121789431. ¿La querés?'), []);
});
test('el pedido suma bien, aplica el mejor combo y el link se lee igual en la tienda', async () => {
  const { calcularPedido, decodificar } = await import('../netlify/bot/pedido.mjs');
  const r = calcularPedido({ productos: [{ id: '61', cantidad: 1, sabor: 'chocolate' }, { id: '68', cantidad: 1 }] });
  assert.equal(r.total_transferencia_o_efectivo, '$99.900'); assert.match(r.combo_aplicado, /Combo Star/);
  assert.deepEqual(decodificar(r.link_pedido.split('/p/')[1]), [{ id: 'combo-star', cantidad: 1, sabores: ['Chocolate', null] }]);
});
test('si contesta y muestra tarjetas en el mismo turno, esa es la respuesta y no se pide otra', async () => {
  estado.msgs = [msj('m1', ANA, 'cual es mejor la ena o la star?', 60)]; let n = 0;
  const llm = async () => { n++; return { content: [{ type: 'text', text: 'Por porción salen casi lo mismo: la Star $81.900 y la ENA $66.900. ¿Cuántos días entrenás?' }, { type: 'tool_use', id: 't', name: 'mostrar_productos', input: { ids: ['82', '61'] } }] }; };
  assert.equal(await correr(llm), 'contesto'); assert.equal(n, 1);
  assert.match(texto(0), /salen casi lo mismo/); assert.equal(estado.mandados[1].message.attachment.payload.elements.length, 2);
});
test('si el link del pedido no está en el texto, sale como botón', async () => {
  estado.msgs = [msj('m1', ANA, 'quiero 2 creatinas star y una whey', 60)]; let n = 0;
  const llm = async () => n++ ? { content: [{ type: 'text', text: 'Te sale $123.700. ¿Qué sabor querés?' }] } : { content: [{ type: 'tool_use', id: 't', name: 'calcular_pedido', input: { productos: [{ id: '68', cantidad: 2 }, { id: '61', cantidad: 1 }] } }] };
  assert.equal(await correr(llm), 'contesto');
  const e = estado.mandados[1].message.attachment.payload.elements[0];
  assert.equal(e.title, 'Tu pedido: 3 productos'); assert.equal(e.buttons[0].title, 'Ver mi pedido'); assert.match(e.buttons[0].url, /\/p\/cs-68$/);
});
test('un mensaje que solo habla de las tarjetas no sale', async () => {
  const { controlar } = await import('../netlify/bot/cerebro.mjs');
  assert.ok(controlar('Las tarjetas están abajo con foto y precio.').length); assert.ok(controlar('Te dejo la tarjeta de la Star debajo.').length);
  assert.deepEqual(controlar('Podés pagar con tarjeta por Mercado Pago. ¿Cuál querés?'), []);
});
test('cuando el bot deriva, a Valentín le llega un aviso con quién es y qué necesita, y se borra cuando él contesta', async () => {
  const { suscribir, llavePanel, esPanel } = await import('../netlify/bot/avisos.mjs'); const { pendientes, recordar } = await import('../netlify/bot/atender.mjs');
  const llegaron = []; globalThis.asesorMandarDePrueba = async (sub, carga) => { llegaron.push(JSON.parse(carga)); };
  await suscribir({ endpoint: 'https://push.ejemplo/1', keys: { p256dh: 'BNcRdreALRFXTkOOUHK1EtK2wtaz5Ry4YfYCA_0QTpQtUbVlUls0VJXg7A8u-Ts1XbjhazAkj7I99e8QcYP7DkM', auth: 'tBHItJI5svbpez7KI4CCXg' } });
  estado.msgs = [msj('m1', ANA, 'me haces precio por 3?', 60)];
  const llm = async () => ({ content: [{ type: 'text', text: 'Los descuentos los ve Valentín, así que le paso el chat. ¿Cuáles serían?' }, { type: 'tool_use', id: 't', name: 'pasar_a_valentin', input: { motivo: 'descuento', resumen: 'Quiere precio por llevar 3 whey.' } }] });
  assert.equal(await correr(llm), 'contesto');
  assert.equal(llegaron[0].titulo, 'Piden un descuento · @ana'); assert.match(llegaron[0].cuerpo, /3 whey/); assert.equal(llegaron[0].url, 'https://ig.me/m/ana');
  assert.equal(Object.keys(await pendientes()).length, 1);
  await recordar(C, { ahora: AHORA + 3600e3 }); assert.equal(llegaron.length, 1, 'a la hora todavía no insiste');
  await recordar(C, { ahora: AHORA + 2.5 * 3600e3 }); await recordar(C, { ahora: AHORA + 3 * 3600e3 }); assert.equal(llegaron.length, 2, 'recuerda una sola vez');
  assert.match(llegaron[1].titulo, /@ana todavía te espera/);
  estado.msgs.push(msj('m9', YO, 'Hola Ana, te hago 5% por las 3', -3600)); await recordar(C, { ahora: AHORA + 4 * 3600e3 }); assert.deepEqual(await pendientes(), {});
  assert.equal(await esPanel('cualquiera'), false); const k = await llavePanel(); assert.equal(await esPanel(k), true); assert.equal(await llavePanel(), k);
  delete globalThis.asesorMandarDePrueba;
});
test('sin IA, a un chiste no se le contesta con una lista de precios: lo ve Valentín', async () => {
  const { respaldo } = await import('../netlify/bot/respaldo.mjs');
  const r = respaldo('jajaja me mató el video del shaker', true);
  assert.doesNotMatch(r.texto, /\$/); assert.match(r.texto, /Valentín/); assert.equal(r.pasar.motivo, 'dato_que_no_se');
});
test('un comentario que pregunta el precio recibe un privado y una respuesta en público; un chiste, nada', async () => {
  const { atenderComentario, quiereComprar } = await import('../netlify/bot/comentarios.mjs'); const { ajustes } = await import('../netlify/bot/atender.mjs');
  const com = (id, text) => ({ id, text, timestamp: hace(60), username: 'ana', from: { id: ANA, username: 'ana' }, media: { id: '888' } });
  estado.comentarios = { 700001: com('700001', 'cuanto sale la whey?'), 700002: com('700002', 'jajaja soy yo') };
  let vio; const llm = async q => { vio = q; return { content: [{ type: 'text', text: 'La Star de 2 lb sale $81.900 por transferencia o efectivo. ¿Qué sabor te gusta?' }] }; };
  assert.equal(await atenderComentario(C, '700001', await ajustes(), { ahora: AHORA, llm }), 'apagado', 'nace apagado');
  estado.ajustes.comentarios = 'activo'; const aj = await ajustes();
  assert.equal(await atenderComentario(C, '700001', aj, { ahora: AHORA, llm }), 'contesto');
  assert.equal(estado.mandados[0].recipient.comment_id, '700001'); assert.match(texto(0), /asistente de BASE 🤖.*\$81\.900/s); assert.match(vio.system[1].text, /comentó este video/);
  assert.equal(estado.publicos.length, 1); assert.match(estado.publicos[0][1], /📩/);
  assert.equal(await atenderComentario(C, '700001', aj, { ahora: AHORA, llm }), 'ya-contestado');
  assert.equal(await atenderComentario(C, '700002', aj, { ahora: AHORA, llm }), 'charla'); assert.equal(estado.mandados.length, 1);
  assert.equal(quiereComprar('ARAÑA!!', 'araña'), true); assert.equal(quiereComprar('que asco esa araña', ''), false);
});
test('si la charla ya empezó, no se vuelve a presentar', async () => {
  estado.msgs = [msj('m0', ANA, 'hola', 600), msj('m1', YO, 'hola', 590), msj('m2', ANA, 'busco proteina', 60)];
  asesorTiendaDePrueba.mapa.set('ig/chat/' + ANA, JSON.stringify({ enviados: ['m1'], textos: [], hoy: {} }));
  assert.equal(await correr(dice('¡Buenas! Soy el asistente de BASE 🤖 la ENA de 907 g sale $66.900. ¿Entrenás?')), 'contesto');
  assert.equal(texto(0), 'La ENA de 907 g sale $66.900. ¿Entrenás?');
});
test('al llegar al tope de créditos del mes contesta con textos fijos y avisa una sola vez', async () => {
  const mes = 'mes/' + new Date(Date.now() - 3 * 3600e3).toISOString().slice(0, 7); asesorTiendaDePrueba.mapa.set(mes, JSON.stringify({ creditos: 121 }));
  estado.msgs = [msj('m1', ANA, 'precio de la creatina', 60)]; let uso = false;
  assert.equal(await correr(async () => { uso = true; }), 'contesto-sin-ia'); assert.equal(uso, false); assert.ok(asesorTiendaDePrueba.mapa.has('avisos/ultimo/tope'));
});
test('conectar con Instagram: primero la clave de la app, después el permiso con PKCE; ninguna clave se muestra', async () => {
  const { default: f } = await import('../netlify/functions/ig-entrar.mjs'); const { default: estadoDe } = await import('../netlify/functions/ig-conectar.mjs');
  const ir = async url => (await f(new Request(url))).headers.get('location'), M = asesorTiendaDePrueba.mapa;
  const pegar = async clave => { const r = await f(new Request('https://x/api/ig/entrar', { method: 'POST', body: JSON.stringify({ clave }) })); return [r.status, await r.text()]; };
  assert.equal(await ir('https://x/api/ig/entrar'), '/conectar', 'sin la clave no se puede entrar');
  assert.equal((await pegar('hola'))[0], 400); assert.equal((await pegar('b'.repeat(32)))[0], 400); assert.equal(M.has('ig/app'), false, 'una clave mala no se guarda');
  const [st0, cuerpo] = await pegar(' ' + SECRETO + '\n'); assert.equal(st0, 200); assert.doesNotMatch(cuerpo, /a1a1/);
  const d = new URL(await ir('https://x/api/ig/entrar')); assert.equal(d.hostname, 'www.facebook.com'); assert.equal(d.searchParams.get('code_challenge_method'), 'S256'); assert.doesNotMatch(d.href, /a1a1/);
  const st = d.searchParams.get('state');
  assert.match(await ir('https://x/api/ig/volver?code=bueno&state=inventado0000000000000000'), /error=/); assert.equal(M.has('ig/conexion'), false);
  estado.msgs = [msj('m1', ANA, 'hola', 90)]; estado.comentarios = { 700001: { id: '700001', text: 'precio?' } };
  const fin = await ir(`https://x/api/ig/volver?code=bueno&state=${st}`); assert.match(fin, /^\/avisos\?k=/); assert.doesNotMatch(fin, /yyyy/); assert.equal(M.has('ig/conexion'), true);
  assert.match(await ir(`https://x/api/ig/volver?code=bueno&state=${st}`), /error=/, 'cada permiso sirve una sola vez');
  const st2 = new URL(await ir('https://x/api/ig/entrar?solo')).searchParams.get('state'); assert.equal(await ir(`https://x/api/ig/volver?code=bueno&state=${st2}`), '/conectar?listo');
  const ver = await (await estadoDe()).text(), j = JSON.parse(ver); assert.doesNotMatch(ver, /a1a1|yyyy|precio|hola/);
  assert.equal(j.conectado, true); assert.equal(j.chequeo.chats_con_texto, 1); assert.equal(j.chequeo.comentarios_con_texto, 1);
});
test('con la clave guardada, un aviso sin la firma de Meta no se atiende', async () => {
  const { createHmac } = await import('node:crypto'); const { default: f } = await import('../netlify/functions/ig-aviso.mjs');
  asesorTiendaDePrueba.mapa.set('ig/conexion', JSON.stringify(C)); asesorTiendaDePrueba.mapa.set('ig/app', JSON.stringify({ secreto: SECRETO }));
  const cuerpo = JSON.stringify({ entry: [{ messaging: [{ sender: { id: ANA }, message: { text: 'hola' } }] }] }), real = globalThis.fetch; let llamadas = 0;
  globalThis.fetch = async () => { llamadas++; return new Response('ok'); };
  try {
    await f(new Request('https://x/api/ig', { method: 'POST', body: cuerpo, headers: { 'x-hub-signature-256': 'sha256=' + '0'.repeat(64) } })); assert.equal(llamadas, 0);
    await f(new Request('https://x/api/ig', { method: 'POST', body: cuerpo, headers: { 'x-hub-signature-256': 'sha256=' + createHmac('sha256', SECRETO).update(cuerpo).digest('hex') } })); assert.equal(llamadas, 1);
  } finally { globalThis.fetch = real; }
});
test('comentarios: distingue el que quiere comprar del que charla', async () => {
  const { quiereComprar: q } = await import('../netlify/bot/comentarios.mjs');
  for (const s of ['Precio?', 'PRECIOO precio', 'cuánto sale?', 'cuanto la creatina', 'Cuanto valen los 4 juntos', 'cuánto?', 'a cuanto la whey?', 'a cuánto está', 'info', 'link!', 'lo quiero', 'quiero una', 'donde lo consigo?', 'hacen envíos a Salta?', 'me interesa', 'que sale la de 1kg?', 'tienen stock?', 'como hago para comprarla?', 'pasame info']) assert.equal(q(s), true, s);
  for (const s of ['jajaja', 'cuántos gramos de proteína tiene?', 'cuanto tomo por dia?', 'sale asado', 'vale la pena la creatina?', 'soy yo 😂', 'cuánta sal al día?', 'la mía tiene arañas', 'yo la tomo hace 3 años', 'que asco', 'gran info', 'te quiero whey', '@juan mirá', 'mandame un abrazo']) assert.equal(q(s), false, s);
});
test('comentarios: dos privados por persona por día, no más', async () => {
  const { atenderComentario } = await import('../netlify/bot/comentarios.mjs'); const { ajustes } = await import('../netlify/bot/atender.mjs');
  const com = id => ({ id, text: 'precio?', timestamp: hace(60), username: 'ana', from: { id: ANA, username: 'ana' }, media: { id: '888' } });
  estado.comentarios = { 700001: com('700001'), 700002: com('700002'), 700003: com('700003') }; estado.ajustes.comentarios = 'activo'; const aj = await ajustes(), o = { ahora: AHORA, llm: dice('Sale $81.900. ¿Cuál buscás?') };
  assert.deepEqual([await atenderComentario(C, '700001', aj, o), await atenderComentario(C, '700002', aj, o), await atenderComentario(C, '700003', aj, o)], ['contesto', 'contesto', 'tope']); assert.equal(estado.mandados.length, 2);
});
test('si contesta el privado de un comentario, el asesor sigue la charla aunque lo demás esté en prueba', async () => {
  estado.ajustes = { instagram: 'prueba', comentarios: 'activo', probar_con: ['valentinwohl'] };
  estado.msgs = [msj('b1', YO, 'La Star sale $81.900. ¿Qué sabor?', 300), msj('m1', ANA, 'vainilla, y el envio?', 60)];
  assert.equal(await correr(), 'apagado', 'un chat cualquiera, en prueba, no se toca');
  asesorTiendaDePrueba.mapa.set('ig/chat/' + ANA, JSON.stringify({ comentario: AHORA - 3600e3, enviados: ['b1'], textos: [], hoy: {} }));
  assert.equal(await correr(), 'contesto'); assert.equal(JSON.parse(asesorTiendaDePrueba.mapa.get('ig/chat/' + ANA)).comentario, AHORA - 3600e3);
});
test('el saludo automático de Meta no cuenta como respuesta; una respuesta por palabra clave, sí', async () => {
  estado.msgs = [msj('m1', ANA, 'hola, tienen creatina en gomitas?', 60), msj('a1', YO, '¡Buenas! 👋 Esta respuesta es automática, en un rato te escribo yo.', 58)];
  assert.equal(await correr(), 'contesto');
  estado.msgs = [msj('m2', ANA, 'creatina', 60), msj('a2', YO, 'Creatinas, por transferencia o efectivo:\n• Gold', 58)]; assert.equal(await correr(), 'al-dia');
  estado.ajustes.probar_con = ['ana']; assert.equal(await correr(), 'contesto', 'al que prueba le contesta el asesor igual');
});
test('lo de otro día va aparte: contesta solo lo de ahora', async () => {
  C.desde = AHORA - 40 * 3600e3;
  estado.msgs = [msj('m0', ANA, 'tengo un gimnasio, a cuanto me dejas 20?', 22 * 3600), msj('m1', ANA, 'hola cuanto sale la star', 60)]; let vio;
  assert.equal(await correr(async q => { vio = q; return { content: [{ type: 'text', text: 'Sale $23.800. ¿Te la dejo armada?' }] }; }), 'contesto'); C.desde = AHORA - 6 * 3600e3;
  assert.doesNotMatch(JSON.stringify(vio.messages[0]), /gimnasio/); assert.match(vio.system[1].text, /otro día[^]*gimnasio/);
});
test('las instrucciones se leen de main; si vienen rotas, usa las que ya tenía', async () => {
  const { instrucciones, INSTRUCCIONES } = await import('../netlify/bot/saber.mjs'); const real = globalThis.fetch;
  try {
    globalThis.fetch = async () => new Response('roto'); assert.equal(await instrucciones(Date.now() + 1e9), INSTRUCCIONES);
    globalThis.fetch = async () => new Response('NUEVAS {{68}} # Seguridad # Salud {{catalogo}}'); assert.match(await instrucciones(Date.now() + 2e9), /^NUEVAS \$23\.800/);
    globalThis.fetch = async () => new Response('{{99999}} # Seguridad # Salud {{catalogo}}'); assert.match(await instrucciones(Date.now() + 3e9), /^NUEVAS/);
  } finally { globalThis.fetch = real; }
});
test('el audio y la historia que solo vienen en el aviso llegan igual al asesor, sin guardar lo que escribió', async () => {
  const { guardarExtra } = await import('../netlify/bot/extra.mjs'); const t = AHORA - 60e3; let vio;
  await guardarExtra({ sender: { id: ANA }, timestamp: t, message: { mid: 'otro-numero', text: 'cuanto sale?', reply_to: { story: { id: '555', url: 'https://malo.com/x.jpg' } } } });
  assert.doesNotMatch(JSON.stringify([...asesorTiendaDePrueba.mapa]), /cuanto sale|malo/);
  estado.msgs = [msj('m0', ANA, 'quiero el combo star', 600), msj('b0', YO, 'Sale $99.900', 590), msj('m1', ANA, 'cuanto sale?', 60)];
  asesorTiendaDePrueba.mapa.set('ig/chat/' + ANA, JSON.stringify({ enviados: ['b0'], textos: [], hoy: {} }));
  assert.equal(await correr(async q => { vio = q; return { content: [{ type: 'text', text: 'Sale $23.800. ¿Querés que te la separe?' }] }; }), 'contesto');
  assert.match(vio.system[1].text, /contesta esta historia/);
  await guardarExtra({ sender: { id: ANA }, timestamp: AHORA + 60e3, message: { mid: 'a1', attachments: [{ type: 'audio', payload: { url: 'https://lookaside.fbsbx.com/x' } }] } });
  estado.msgs.push(msj('a1', ANA, '', -60)); const real = globalThis.fetch; process.env.GEMINI_API_KEY = 'x';
  globalThis.fetch = async (u, o) => /fbsbx/.test(u) ? new Response('ruido', { headers: { 'content-type': 'video/mp4' } }) : /generateContent/.test(u) ? Response.json({ candidates: [{ content: { parts: [{ text: 'cuánto vale el pre entreno' }] } }] }) : real(u, o);
  try { assert.equal(await correr(async q => { vio = q; return { content: [{ type: 'text', text: 'Sale $24.900. ¿Entrenás de noche?' }] }; }, { ahora: AHORA + 120e3 }), 'contesto'); } finally { globalThis.fetch = real; delete process.env.GEMINI_API_KEY; }
  assert.match(JSON.stringify(vio.messages.at(-1)), /\(audio\) cuánto vale el pre entreno/); assert.match(vio.system[1].text, /Más temprano/);
});
test('sin tope por chat; una historia que no se reconoce se pregunta, no se adivina', async () => {
  asesorTiendaDePrueba.mapa.set('ig/chat/' + ANA, JSON.stringify({ enviados: [], textos: [], hoy: { '2026-12-24': 60 } })); let vio;
  estado.msgs = [msj('m1', ANA, 'cuanto sale?', 60, { story: { reply_to: { id: '99999' } } })];
  assert.equal(await correr(async q => { vio = q; return { content: [{ type: 'text', text: '¿Qué producto era?' }] }; }), 'contesto');
  assert.match(vio.system[1].text, /NO supongas/);
});
test('el nombre de una herramienta escrito en el texto no le llega a la persona', async () => {
  estado.msgs = [msj('m1', ANA, 'precio de la star', 60)];
  assert.equal(await correr(dice('Sale $23.800. ¿Neutra o frutos rojos?\n\n[mostrar_productos: 68]')), 'contesto');
  assert.doesNotMatch(texto(0), /mostrar_productos|\[/); assert.match(texto(0), /rojos\?$/);
});
