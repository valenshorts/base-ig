// Lo que trae el aviso instantáneo de Meta y falta al releer el chat: el link del audio o la foto y qué historia contesta.
// Se guardan solo links y números, nunca lo que escribió la persona, y se borran a los 2 días.
import { tienda } from './memoria.mjs';

const DE_META = /^https:\/\/([\w-]+\.)*(fbsbx\.com|fbcdn\.net|cdninstagram\.com)\//;
const link = u => (DE_META.test(String(u || '')) ? String(u) : '');

export async function guardarExtra(m) {
  const h = m.message?.reply_to?.story, a = (m.message?.attachments || []).slice(0, 5).map(x => ({ tipo: String(x.type || ''), url: link(x.payload?.url) }));
  if (!h && !a.length) return;
  await tienda().setJSON(`ig/extra/${m.sender.id}/${Number(m.timestamp) || Date.now()}`, { t: Date.now(), mid: m.message.mid || '', ts: Number(m.timestamp) || 0, ...(h ? { historia: { id: String(h.id || ''), link: link(h.url) } } : {}), ...(a.length ? { adjuntos: a } : {}) });
}

/** Completa los mensajes leídos con lo que había traído el aviso. Se unen por el número del mensaje o, si cambia, por la hora. */
export async function completar(msgs, yo) {
  const persona = msgs.map(m => String(m.from?.id || '')).find(x => x && x !== yo);
  if (!persona) return msgs;
  const s = tienda(), { blobs } = await s.list({ prefix: `ig/extra/${persona}/` });
  const extras = (await Promise.all(blobs.map(b => b.key).sort().slice(-12).map(k => s.get(k, { type: 'json' }).catch(() => null)))).filter(Boolean);
  for (const x of extras) {
    const suyos = msgs.filter(m => String(m.from?.id) === persona);
    const m = suyos.find(m => m.id === x.mid) || suyos.find(m => Math.abs(Date.parse(m.created_time) - x.ts) < 2500);
    if (!m) continue;
    if (x.historia) { const r = m.story?.reply_to || {}; m.story = { ...m.story, reply_to: { id: r.id || x.historia.id, otro: x.historia.id, link: r.link || x.historia.link } }; }
    if (x.adjuntos) m.extra = x.adjuntos;
  }
  return msgs;
}
