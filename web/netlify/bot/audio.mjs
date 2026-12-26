// Pasa a texto los audios que manda la gente (Gemini, por el mismo AI Gateway de Netlify, sin clave propia).
const MODELO = 'gemini-3.1-flash-lite';
const dato = n => process.env[n] || globalThis.Netlify?.env?.get?.(n) || '';
export async function transcribir(url) {
  if (!url) return '';
  for (let t = 0; t < 3000 && !dato('GEMINI_API_KEY'); t += 250) await new Promise(ok => setTimeout(ok, 250));
  if (!dato('GEMINI_API_KEY')) throw new Error('falta la clave del AI Gateway');
  const r = await fetch(url, { signal: AbortSignal.timeout(10000) });
  const b = Buffer.from(await r.arrayBuffer());
  if (!r.ok || b.length > 9e6) throw new Error(`no se pudo bajar (${r.status}, ${b.length} bytes)`);
  const tipo = (r.headers.get('content-type') || '').split(';')[0];
  const base = dato('GOOGLE_GEMINI_BASE_URL') || 'https://generativelanguage.googleapis.com';
  const x = await fetch(`${base}/v1beta/models/${MODELO}:generateContent`, {
    method: 'POST', signal: AbortSignal.timeout(20000), headers: { 'content-type': 'application/json', 'x-goog-api-key': dato('GEMINI_API_KEY') },
    body: JSON.stringify({ contents: [{ role: 'user', parts: [
      { inline_data: { mime_type: /^(audio|video)\//.test(tipo) ? tipo.replace('video/', 'audio/') : 'audio/mp4', data: b.toString('base64') } },
      { text: 'Transcribí este audio en español rioplatense, tal cual, sin comentarios. Es de un cliente de una tienda de suplementos (marcas: ENA, Star Nutrition, Gold, ON, MyProtein). Si no se entiende nada, respondé solo: (no se entiende).' }] }],
      generationConfig: { maxOutputTokens: 500 } }),
  });
  const j = await x.json().catch(() => ({}));
  if (!x.ok) throw new Error(`transcripción ${x.status}: ${JSON.stringify(j.error?.message || j).slice(0, 200)}`);
  const t = (j.candidates?.[0]?.content?.parts || []).map(p => p.text || '').join(' ').trim();
  return /^\(?no se entiende\)?\.?$/i.test(t) ? '' : t.slice(0, 800);
}
