// Conectar BASE con Instagram. POST /api/ig/entrar guarda la clave secreta de la app (la pega Valentín en /conectar, una sola
// vez: Meta la exige para dar una conexión que no vence). GET /api/ig/entrar lleva al permiso de Meta y /api/ig/volver recibe
// el código, lo cambia por la clave de la cuenta y la guarda, solo si es @basesuplementos.ar. Quien pudo entrar con esa cuenta
// es Valentín, así que ahí mismo se le abren los avisos del celu.
import { createHash, randomBytes } from 'node:crypto';
import { conectar, guardarSecreto, secretoApp, API, APP } from '../bot/instagram.mjs';
import { llavePanel } from '../bot/avisos.mjs';
import { tienda } from '../bot/memoria.mjs';
import { SITIO } from '../bot/pedido.mjs';

const CONFIG = '1175780945421624'; // configuración «BASE asesor de mensajes» de la app (no es secreta)
const VOLVER = `https://${SITIO}/api/ig/volver`;
const ir = url => new Response(null, { status: 302, headers: { Location: url, 'Cache-Control': 'no-store', 'Referrer-Policy': 'no-referrer' } });
const falla = t => ir('/conectar?error=' + encodeURIComponent(String(t).slice(0, 220)));

export default async (req) => {
  const u = new URL(req.url), s = tienda();
  if (req.method === 'POST') {
    const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });
    try { await guardarSecreto((await req.json().catch(() => ({}))).clave); return json({ ok: true }); } catch (e) { return json({ error: e.message }, 400); }
  }
  const secreto = await secretoApp();
  if (u.pathname.endsWith('/entrar')) {
    if (!secreto) return ir('/conectar');
    const state = randomBytes(18).toString('base64url'), verificador = randomBytes(48).toString('base64url');
    await s.setJSON(`ig/entrada/${state}`, { verificador, t: Date.now(), solo: u.searchParams.has('solo') });
    const d = new URL('https://www.facebook.com/dialog/oauth');
    for (const [k, v] of Object.entries({
      client_id: APP, config_id: CONFIG, redirect_uri: VOLVER, response_type: 'code', override_default_response_type: 'true', state,
      code_challenge: createHash('sha256').update(verificador).digest('base64url'), code_challenge_method: 'S256', ...(u.searchParams.has('otra') ? { prompt: 'login' } : {}),
    })) d.searchParams.set(k, v);
    return ir(d.href);
  }
  const state = /^[\w-]{20,40}$/.exec(u.searchParams.get('state') || '')?.[0];
  const e = state && await s.get(`ig/entrada/${state}`, { type: 'json' });
  if (state) await s.delete(`ig/entrada/${state}`).catch(() => {});
  if (!e || Date.now() - e.t > 20 * 60e3) return falla('El permiso venció. Tocá Conectar de nuevo.');
  const code = u.searchParams.get('code');
  if (!code) return falla(u.searchParams.get('error_description') || 'No se dio el permiso. Podés probar de nuevo cuando quieras.');
  try {
    const x = new URL(`${API}/oauth/access_token`);
    for (const [k, v] of Object.entries({ client_id: APP, client_secret: secreto, redirect_uri: VOLVER, code, code_verifier: e.verificador })) x.searchParams.set(k, v);
    const j = await fetch(x, { signal: AbortSignal.timeout(12000) }).then(r => r.json());
    if (!j.access_token) throw new Error(j.error?.message || 'Meta no devolvió la clave.');
    await conectar(j.access_token);
    return ir(e.solo ? '/conectar?listo' : `/avisos?k=${await llavePanel()}`);
  } catch (err) { console.error('entrar:', err.message); return falla(err.message); }
};
export const config = { path: ['/api/ig/entrar', '/api/ig/volver'], rateLimit: { windowLimit: 20, windowSize: 60, aggregateBy: ['ip', 'domain'] } };
