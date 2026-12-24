"""FEED 3D DE BASE: compone cada placa = escena 3D del banco (kit/banco3d) + tipografía + datos. No usa emojis.
Misma marca de siempre (negro, lima, blanco · Montserrat 900 · Archivo Black · esquinas rectas · logo sin cambios).
Lo usa auto/piezas3d.py. render() corre los mismos chequeos de diseño que kit/lib.py (BASE_CHECK)."""
import asyncio, base64, json, os, re
D = os.path.dirname(os.path.abspath(__file__)); BANCO = os.path.join(D, 'banco3d')
LEGAL = 'SUPLEMENTA DIETAS INSUFICIENTES. CONSULTE A SU MÉDICO Y/O FARMACÉUTICO.'
WA = '11 2178-9431'

CSS = """
@font-face{font-family:AB;src:url(fonts/archivo-black-latin-400-normal.woff2)}
@font-face{font-family:M;font-weight:500;src:url(fonts/montserrat-latin-500-normal.woff2)}
@font-face{font-family:M;font-weight:600;src:url(fonts/montserrat-latin-600-normal.woff2)}
@font-face{font-family:M;font-weight:700;src:url(fonts/montserrat-latin-700-normal.woff2)}
@font-face{font-family:M;font-weight:800;src:url(fonts/montserrat-latin-800-normal.woff2)}
@font-face{font-family:M;font-weight:900;src:url(fonts/montserrat-latin-900-normal.woff2)}
:root{--n:#0B0B0C;--l:#C6F432;--b:#fff;--h:#F3F2ED}
*{margin:0;padding:0;box-sizing:border-box}
.s{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:M;font-weight:700;background:var(--n);color:var(--tx);-webkit-font-smoothing:antialiased}
.s.story{height:1920px}
.s.lima{--tx:#0B0B0C;--ac:#0B0B0C;--aci:#C6F432;--sua:rgba(11,11,12,.72);background:var(--l)}
.s.hueso{--tx:#0B0B0C;--ac:#0B0B0C;--aci:#C6F432;--sua:rgba(11,11,12,.66);background:var(--h)}
.s.negro{--tx:#fff;--ac:#C6F432;--aci:#0B0B0C;--sua:rgba(255,255,255,.72);background:var(--n)}
.bg,.fr{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;object-position:50% 50%}
.fr{-webkit-mask-size:cover;mask-size:cover;mask-mode:luminance;-webkit-mask-position:50% 50%}
.a{position:absolute}
.t{position:absolute;font-weight:900;text-transform:uppercase;line-height:.93;letter-spacing:-.035em;white-space:nowrap}
.t i{font-style:normal;color:var(--l)} .lima .t i,.hueso .t i{color:inherit}
.t u{text-decoration:none;display:inline-block;background:var(--ac);color:var(--aci);padding:.02em .16em .07em;margin:.05em 0 .05em -.02em}
.p{position:absolute;font-weight:700;line-height:1.24;letter-spacing:-.01em}
.p b{font-weight:900} .p i{font-style:normal;color:var(--l)}
.sm{color:var(--sua)}
.br{position:absolute;left:72px;top:64px;display:flex;align-items:center;gap:15px;color:var(--tx)}
.br span{font-family:AB;font-weight:400;font-size:38px;line-height:.9;letter-spacing:-.5px;display:flex;flex-direction:column}
.br small{font-family:M;font-weight:800;font-size:12px;letter-spacing:4.9px;color:var(--ac);margin-top:6px}
.leg{position:absolute;left:72px;right:72px;bottom:32px;text-align:center;font-size:18px;font-weight:700;letter-spacing:1.1px;color:var(--sua)}
.ops{position:absolute;left:72px;right:72px;display:flex;gap:12px}
.ops div{flex:1;background:#0B0B0C;color:#fff;height:132px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px}
.ops em{font-style:normal;font-family:AB;font-size:26px;color:var(--l);line-height:1} .ops b{font-weight:900;font-size:46px;line-height:1;letter-spacing:-.03em;white-space:nowrap}
.negro .ops div{background:#fff;color:#0B0B0C}.negro .ops em{color:#0B0B0C;opacity:.55}
.ch{position:absolute;background:#0B0B0C;color:#fff;font-weight:900;text-transform:uppercase;white-space:nowrap;letter-spacing:-.01em;line-height:1}
.ch.l{background:var(--l);color:#0B0B0C}.ch.b{background:#fff;color:#0B0B0C}
.dz{position:absolute;right:0;background:var(--ac);color:var(--aci);width:132px;height:104px;display:flex;align-items:center;justify-content:center}
.glo{position:absolute;background:#fff;color:#0B0B0C;font-weight:900;text-transform:uppercase;letter-spacing:-.02em;line-height:1.04;white-space:nowrap}
.glo:after{content:'';position:absolute;border:22px solid transparent;border-top:34px solid #fff;border-bottom:0;top:100%;left:var(--pico,60px)}
.glo.lm{background:var(--l)}.glo.lm:after{border-top-color:var(--l)}

.sello{border:3px solid var(--l);color:var(--l);font-size:17px!important;font-weight:800!important;letter-spacing:3px!important;padding:7px 12px 7px 14px;line-height:1!important}
.hueso .sello{border-color:#0B0B0C;color:#0B0B0C}
.ln{position:absolute;background:var(--tx)}
.pz{font-family:AB;font-weight:400;letter-spacing:-.045em;line-height:.9;white-space:nowrap}
"""
FLECHA = '<svg viewBox="0 0 64 40" width="64" height="40"><path d="M3 20h54M40 4l17 16-17 16" fill="none" stroke="currentColor" stroke-width="7" stroke-linecap="square"/></svg>'


def marca(tema='negro', top=64, left=72):
    """El logo de siempre; sobre lima el cuadrado pasa a negro para que se vea (mismo dibujo)."""
    a, b = ('#0B0B0C', '#C6F432') if tema == 'lima' else ('#C6F432', '#0B0B0C')
    return f'<div class="br" style="left:{left}px;top:{top}px"><svg viewBox="0 0 36 36" width="60" height="60"><rect width="36" height="36" fill="{a}"/><rect x="10" y="25" width="16" height="4" fill="{b}"/></svg><span>BASE<small>SUPLEMENTOS</small></span></div>'


def img(n):
    for e in ('jpg', 'png', 'webp'):
        if os.path.exists(f'{BANCO}/{n}.{e}'): return f'banco3d/{n}.{e}'
    raise FileNotFoundError(f'Falta la escena {n} en kit/banco3d')


def placa(tema, cuerpo='', escena=None, detras='', desliza=False, legal=True, story=False, velo='', pos='50% 50%', esc=None, sello=False, marco=False):
    """detras = HTML que va entre el fondo y el objeto (necesita <escena>_m.png). velo = gradiente CSS sobre la escena."""
    st = f'object-position:{pos};' + (f'transform:scale({esc[0]}) translate({esc[1]}px,{esc[2]}px);' if esc else ''); h = ''
    if escena and marco:   # escena 4:5 dentro de una historia: se funde con el fondo arriba y abajo
        h += f'<img class="bg" src="{img(escena)}" style="top:300px;height:1350px;-webkit-mask-image:linear-gradient(#0000 0,#000 16%,#000 84%,#0000 100%)">'
    elif escena:
        h += f'<img class="bg" src="{img(escena)}" style="{st}">'
        if detras:
            m = 'data:image/png;base64,' + base64.b64encode(open(os.path.join(D, img(escena + '_m')), 'rb').read()).decode(); h += detras + f'<img class="fr" src="{img(escena)}" style="{st}-webkit-mask-image:url({m});mask-image:url({m})">'
    if velo: h += f'<div class="a velo" style="inset:0;background:{velo}"></div>'
    dz = f'<div class="dz" style="bottom:92px">{FLECHA}</div>' if desliza else ''
    sl = '<div class="p sello" style="left:326px;top:79px">BASE MAYORISTAS</div>' if sello else ''
    lg = f'<div class="leg"{" style=bottom:auto;top:1684px" if story else ""}>{LEGAL}</div>' if legal else ''
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="s {tema}{" story" if story else ""}">{h}{marca(tema, 250 if story else 64)}{sl}{cuerpo}{dz}{lg}</div></body></html>'


def t(txt, x, y, fs, der=None, ali='left', col=None, lh=None, w=None):
    """Título. [palabra] = caja de color · *palabra* = lima (solo sobre negro). w = achicar hasta que entre."""
    txt = re.sub(r'\[(.+?)\]', r'<u>\1</u>', re.sub(r'\*(.+?)\*', r'<i>\1</i>', txt)); xx = f'right:{der}px' if der is not None else f'left:{x}px'
    return f'<div class="t"{f" data-w={w}" if w else ""} style="{xx};top:{y}px;font-size:{fs}px;text-align:{ali}{f";color:{col}" if col else ""}{f";line-height:{lh}" if lh else ""}">{txt}</div>'


def p(txt, x, y, fs, w=None, ali='left', cls='', der=None, col=None, peso=None, lh=None):
    xx = f'right:{der}px' if der is not None else f'left:{x}px'
    return f'<div class="p {cls}" style="{xx};top:{y}px;font-size:{fs}px;text-align:{ali}{f";width:{w}px" if w else ";white-space:nowrap"}{f";color:{col}" if col else ""}{f";font-weight:{peso}" if peso else ""}{f";line-height:{lh}" if lh else ""}">{txt}</div>'


def ops(lista, y):
    """Opciones A-B-C-D del quiz."""
    return f'<div class="ops" style="top:{y}px">' + ''.join(f'<div><em>{"ABCD"[i]}</em><b data-w="{200 if len(lista) > 2 else 420}">{o}</b></div>' for i, o in enumerate(lista)) + '</div>'


def chip(txt, x, y, fs=30, cls='', der=None, pad='14px 20px 15px', giro=0):
    xx = f'right:{der}px' if der is not None else f'left:{x}px'
    return f'<div class="ch {cls}" style="{xx};top:{y}px;font-size:{fs}px;padding:{pad}{f";transform:rotate({giro}deg)" if giro else ""}">{txt}</div>'


def globo(txt, x, y, fs=44, cls='', pico=60, der=None):
    """Lo que dice el personaje (cuadrado, como en las historietas)."""
    xx = f'right:{der}px' if der is not None else f'left:{x}px'
    return f'<div class="glo {cls}" style="{xx};top:{y}px;font-size:{fs}px;padding:20px 26px 24px;--pico:{pico}px">{txt}</div>'


CHECK = r"""() => { const s = document.querySelector('.s'), W = s.clientWidth, H = s.clientHeight, issues = [];
  const nm = e => (e.className.baseVal === undefined ? e.className : e.tagName) + ' «' + (e.innerText || '').trim().replace(/\s+/g, ' ').slice(0, 45) + '»';
  const caja = e => { const r = e.getBoundingClientRect(); if (!e.classList.contains('t')) return r;   // títulos: se mide la letra, no el renglón (Montserrat en mayúsculas deja aire arriba y abajo)
    const m = parseFloat(getComputedStyle(e).fontSize) * .1; return { left: r.left, right: r.right, top: r.top + m, bottom: r.bottom - m, width: r.width } };
  const K = [...s.querySelectorAll('.t,.p,.ch,.glo,.leg,.br,.ops,.dz,.pz,.tab')].filter(e => !e.dataset.libre).map(e => [e, caja(e)]).filter(([e, r]) => r.width > 0);
  for (const [e, r] of K) if (r.left < -1 || r.top < -1 || r.right > W + 1 || r.bottom > H + 1) issues.push('Se sale de la imagen: ' + nm(e));
  for (let i = 0; i < K.length; i++) for (let j = i + 1; j < K.length; j++) { const [a, ra] = K[i], [b, rb] = K[j]; if (a.contains(b) || b.contains(a)) continue;
    const w = Math.min(ra.right, rb.right) - Math.max(ra.left, rb.left), h = Math.min(ra.bottom, rb.bottom) - Math.max(ra.top, rb.top); if (w > 4 && h > 6) issues.push('Elementos que se pisan: ' + nm(a) + ' / ' + nm(b)); }
  for (const i of s.querySelectorAll('img')) if (!i.complete || !i.naturalWidth) issues.push('Imagen que no cargó: ' + i.getAttribute('src'));
  return { issues, text: s.innerText, emojis: [] } }"""
AJUSTE = r"""async () => { await document.fonts.ready; for (const e of document.querySelectorAll('[data-w]')) { let f = parseFloat(getComputedStyle(e).fontSize); while (e.scrollWidth > +e.dataset.w && f > 14) e.style.fontSize = (f -= 1) + 'px' }
  await Promise.all([...document.images].map(i => i.decode().catch(() => 0))) }"""


def render(paginas, prefijo, w=1080, h=1350):
    from playwright.async_api import async_playwright
    check = os.environ.get('BASE_CHECK')
    async def go():
        async with async_playwright() as pw:
            b = await pw.chromium.launch(); g = await b.new_page(viewport={'width': w, 'height': h}); outs, reps = [], []
            for i, x in enumerate(paginas, 1):
                fn = os.path.join(D, f'_tmp_{os.getpid()}_{i}.html'); open(fn, 'w', encoding='utf-8').write(x)
                await g.goto('file://' + fn); await g.evaluate(AJUSTE); await g.wait_for_timeout(120)
                o = f'{prefijo}_{i}.png' if len(paginas) > 1 else f'{prefijo}.png'; await g.screenshot(path=o); outs.append(o)
                if check: r = await g.evaluate(CHECK); r['png'] = os.path.basename(o); r['size'] = [w, h]; reps.append(r)
                os.remove(fn)
            await b.close()
            if check: prev = json.load(open(check)) if os.path.exists(check) else []; json.dump(prev + reps, open(check, 'w'), ensure_ascii=False, indent=1)
            return outs
    return asyncio.run(go())
