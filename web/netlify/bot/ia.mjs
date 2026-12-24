// Llamada a Claude por el AI Gateway de Netlify: no hace falta ninguna clave, Netlify la pone sola en la función
// y descuenta el uso de los créditos del plan (180 créditos por dólar).
const PRECIO = { 'claude-haiku-5-5': [0.10, 0.50, 0.01, 0.12], 'claude-sonnet-5-6': [2, 10, 0.10, 2.5] }; // USD por millón: entrada, salida, caché leída, caché escrita
export const MODELO = process.env.BOT_MODELO || 'claude-haiku-5-5';
export const hayIA = () => !!(process.env.ANTHROPIC_BASE_URL && process.env.ANTHROPIC_API_KEY);

export async function claude({ system, messages, tools, modelo = MODELO, max_tokens = 1500, esfuerzo = 'low', espera = 25000 }) {
  const cuerpo = { model: modelo, max_tokens, system, messages, tools, output_config: { effort: esfuerzo } };
  let error;
  for (let intento = 0; intento < 3; intento++) {
    try {
      const r = await fetch(`${process.env.ANTHROPIC_BASE_URL}/v1/messages`, {
        method: 'POST', signal: AbortSignal.timeout(espera),
        headers: { 'content-type': 'application/json', 'x-api-key': process.env.ANTHROPIC_API_KEY, 'anthropic-version': '2023-06-01' },
        body: JSON.stringify(cuerpo),
      });
      const j = await r.json().catch(() => ({}));
      if (r.ok) return { ...j, creditos: costo(modelo, j.usage) };
      error = new Error(`IA ${r.status}: ${JSON.stringify(j.error || j).slice(0, 300)}`);
      if (r.status === 400 && cuerpo.output_config) { delete cuerpo.output_config; continue; } // por si el modelo no acepta «effort»
      if (r.status < 429 && r.status !== 408) break;
    } catch (e) { error = e; }
    await new Promise(ok => setTimeout(ok, 600 * (intento + 1)));
  }
  throw error;
}

export function costo(modelo, u = {}) {
  const p = PRECIO[modelo] || PRECIO['claude-sonnet-5-6'];
  const usd = ((u.input_tokens || 0) * p[0] + (u.output_tokens || 0) * p[1] + (u.cache_read_input_tokens || 0) * p[2] + (u.cache_creation_input_tokens || 0) * p[3]) / 1e6;
  return usd * 180;
}
