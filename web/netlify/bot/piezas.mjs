// Qué historia o posteo contesta la persona. Los números de Instagram y lo que muestra cada pieza están en
// queue/AAAA-MM-DD/estado.json del repo (los escribe scripts/publicar.py al publicar).
const RAW = process.env.BOT_PIEZAS || 'https://raw.githubusercontent.com/valenshorts/base-ig/main/queue';
const HORA = { historia1: '11:00', post1: '13:00', historia2: '15:00', historia3: '18:00', post2: '19:30', reel: '20:30', historia4: '21:30' };
export const fechaArg = (t = Date.now()) => new Date(t - 3 * 3600e3).toISOString().slice(0, 10);

export async function piezasDelDia(fecha) {
  try {
    const r = await fetch(`${RAW}/${fecha}/estado.json`, { signal: AbortSignal.timeout(5000) });
    if (!r.ok) return [];
    const e = await r.json();
    return Object.entries(e).filter(([, x]) => x?.id && x.muestra).map(([id, x]) => ({
      clave: `${fecha}/${id}`, ig: String(x.id), tipo: x.tipo || (id.startsWith('historia') ? 'historia' : id === 'reel' ? 'reel' : 'post'),
      cuando: `${fecha.slice(8, 10)}/${fecha.slice(5, 7)} a las ${HORA[id] || (x.hora || '').slice(11, 16)}`,
      muestra: x.muestra, productos: x.productos || [], ...(x.palabra ? { palabra: x.palabra } : {}), imagen: `${RAW}/${fecha}/${id.startsWith('post') ? id + '_1' : id}.jpg`,
    }));
  } catch { return []; }
}
const dias = (n, desde = 0) => Array.from({ length: n }, (_, i) => fechaArg(Date.now() - (i + desde) * 864e5));

/** Las piezas de hoy y de los últimos días, de la más nueva a la más vieja. */
export async function piezasRecientes(n = 2) {
  const l = await Promise.all(dias(n).map(piezasDelDia));
  return l.flatMap(x => x.reverse());
}
/** Busca por el número de Instagram: primero las historias vivas (24 h), después la última semana. */
export async function buscarPieza(ig) {
  if (!ig) return null;
  const v = (await piezasRecientes(2)).find(p => p.ig === String(ig));
  if (v) return v;
  const viejas = await Promise.all(dias(6, 2).map(piezasDelDia));
  return viejas.flat().find(p => p.ig === String(ig)) || null;
}
export async function piezaPorClave(clave) {
  const m = /^(\d{4}-\d\d-\d\d)\/(\w{3,12})$/.exec(String(clave || ''));
  return m ? (await piezasDelDia(m[1])).find(p => p.clave === clave) || null : null;
}
/** Lo último que salió, en pocas palabras, por si la persona lo nombra («el video del mate», «la creatina que subiste»). */
export async function ultimasPublicaciones() {
  const l = await piezasRecientes(3), de = (t, n) => l.filter(p => p.tipo === t).slice(0, n);
  return [...de('reel', 3), ...de('post', 2), ...de('historia', 3)].map(p => `${p.tipo === 'reel' ? 'video' : p.tipo} del ${p.cuando}: ${p.muestra.slice(0, 190)}`);
}
/** Contesta una historia y no se sabe cuál: con la foto (si se pudo bajar) y las historias que siguen vivas, la IA la reconoce. */
export async function historiaSinNumero(conFoto) {
  const vivas = (await piezasRecientes(2).catch(() => [])).filter(p => p.tipo === 'historia').slice(0, 8).map(p => `${p.cuando}: ${p.muestra.slice(0, 200)}`);
  return conFoto
    ? { pieza: { tipo: 'historia', muestra: `la imagen que acompaña al mensaje. Mirá qué producto se ve y contestá sobre ESE, aunque antes hayan hablado de otro.${vivas.length ? ` Seguro es una de estas:\n${vivas.map(x => '- ' + x).join('\n')}` : ''}`, productos: [] } }
    : { historiasVivas: vivas };
}
