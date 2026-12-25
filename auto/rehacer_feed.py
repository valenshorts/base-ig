"""Rehace SOLO los posteos y las historias de días que ya están armados (queue/AAAA-MM-DD).
No toca el reel, ni lo que ya salió (estado.json), ni las piezas de la serie 3D (duelos, capturas, historietas),
ni el video de las 13:00 (videos/corto).
Sirve cuando cambian las plantillas o las escenas y no querés esperar tres días a que se note.

  python auto/rehacer_feed.py                          # hoy y los días que ya estén armados
  python auto/rehacer_feed.py --fecha 2026-12-24       # un día puntual (se puede repetir)

Cada día se revisa con scripts/revisar.py; si algo no pasa, ese día queda como estaba."""
import argparse, glob, json, os, re, shutil, subprocess, sys, tempfile
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI); sys.path.insert(0, AQUI); sys.path.insert(0, os.path.join(RAIZ, 'scripts'))
import generar as G  # noqa: E402
from armar import a_jpg  # noqa: E402
F3 = G.F3


def rehacer(d):
    f = os.path.basename(d); guion = f'{d}/{f}_auto.py'
    if not os.path.exists(f'{d}/plan.json') or not os.path.exists(guion): print(f'{f}: no es un día automático armado, no se toca.'); return True
    plan = json.load(open(f'{d}/plan.json', encoding='utf-8')); salio = json.load(open(f'{d}/estado.json', encoding='utf-8')) if os.path.exists(f'{d}/estado.json') else {}
    el = json.loads(eval(re.search(r'^ELECCION = json\.loads\((.+)\)$', open(guion, encoding='utf-8').read(), re.M).group(1)))
    if f[5:] in F3.FECHAS: el['post2'] = dict(F3.FECHAS[f[5:]]); el['b2b'] = False
    copia = tempfile.mkdtemp(); shutil.copytree(d, f'{copia}/dia'); out = f'{copia}/nuevo'; os.makedirs(out); tx, hechos = G.textos(el), []
    for it in plan['items']:
        i = it['id']
        if i in salio or it.get('serie') or it.get('corto') or i not in ('post1', 'post2', 'historia1', 'historia2', 'historia3', 'historia4'): continue
        png = (F3.render_post(el, i, f'{out}/{i}') if it['tipo'] == 'post' else F3.render_historia_producto(el['producto_dia'], f'{out}/{i}') if i == 'historia2' else F3.render_historia3(el, f'{out}/{i}') if i == 'historia3'
               else F3.render_cierre(el['tema'], f'{out}/{i}') if i == 'historia4' else F3.render_pregunta(el['tema'], G.cuando(el), f'{out}/{i}'))
        if not png: continue
        if it['tipo'] == 'post':
            for x in it['imagenes']: os.remove(f'{d}/{x}')
            it['imagenes'] = [f'{i}_{n}.jpg' for n in range(1, len(png) + 1)]
            for p, n in zip(png, it['imagenes']): a_jpg(p, f'{d}/{n}')
            open(f'{d}/{it["texto"]}', 'w', encoding='utf-8').write(tx[i])
        else: a_jpg(png[0], f'{d}/{it["imagen"]}')
        hechos.append(i)
    if not hechos: print(f'{f}: nada para rehacer.'); shutil.rmtree(copia); return True
    json.dump(plan, open(f'{d}/plan.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(guion, 'w', encoding='utf-8').write(G.SCRIPT_DIA.format(fecha=f, js=json.dumps(el, ensure_ascii=False)))
    rv = subprocess.run([sys.executable, f'{RAIZ}/scripts/revisar.py', d], capture_output=True, text=True); ok = rv.returncode == 0
    if not ok: print(rv.stdout[-2500:]); shutil.rmtree(d); shutil.copytree(f'{copia}/dia', d)
    shutil.rmtree(copia); print(f'{"✅" if ok else "❌ queda como estaba:"} {f}: {", ".join(hechos)}', flush=True); return ok


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--fecha', action='append'); a = ap.parse_args(); hoy = G.hoy_art().isoformat()
    ds = [f'{RAIZ}/queue/{x}' for x in a.fecha] if a.fecha else [x for x in sorted(glob.glob(f'{RAIZ}/queue/20*')) if os.path.basename(x) >= hoy]
    sys.exit(0 if all([rehacer(x) for x in ds]) else 1)


if __name__ == '__main__': main()
