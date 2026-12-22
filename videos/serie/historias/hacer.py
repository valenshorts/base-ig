"""Historias para que contesten (duelo y captura) e historietas para el feed, con los personajes de la serie.
  python videos/serie/historias/hacer.py            arma lo que falte en listas/ (con «todo» rehace todo)
Los textos y qué sale cada día están en piezas.json. Las fotos se sacan con fotos.py."""
import json, os, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright
A = os.path.dirname(os.path.abspath(__file__)); FD = os.path.join(os.path.dirname(os.path.dirname(A)), 'fonts'); P = json.load(open(f'{A}/piezas.json', encoding='utf-8')); todo = 'todo' in sys.argv
CSS = f'''<!doctype html><meta charset=utf8><style>@font-face{{font-family:M9;src:url(file://{FD}/Montserrat-900.ttf)}}@font-face{{font-family:M8;src:url(file://{FD}/Montserrat-800.ttf)}}@font-face{{font-family:AB;src:url(file://{FD}/ArchivoBlack.ttf)}}
*{{box-sizing:border-box;margin:0}}body{{background:#0B0B0C;color:#fff;font-family:M8;position:relative;overflow:hidden;width:1080px}}.a{{position:absolute}}.t{{font-family:M9;text-transform:uppercase;line-height:1.04}}b{{color:#C6F432;font-weight:normal}}
.leg{{left:0;right:0;text-align:center;font-size:20px;color:rgba(255,255,255,.8)}}.n{{white-space:nowrap}}.op{{top:1420px;width:465px;height:200px;text-align:center;padding-top:24px;color:#0B0B0C}}.op i{{display:block;font:92px AB;line-height:1}}</style>
<script>addEventListener('load',async()=>{{await document.fonts.ready;document.querySelectorAll('[data-w]').forEach(e=>{{let s=parseFloat(getComputedStyle(e).fontSize);while(e.scrollWidth>+e.dataset.w&&s>20)e.style.fontSize=(s-=2)+'px'}});document.title='ok'}})</script>'''
LEG = 'SUPLEMENTA DIETAS INSUFICIENTES. CONSULTE A SU MÉDICO Y/O FARMACÉUTICO.'
def logo(y): return f'<div class=a style="left:72px;top:{y}px;width:52px;height:52px;background:#C6F432"><div class=a style="left:12px;top:34px;width:28px;height:7px;background:#0B0B0C"></div></div><div class=a style="left:138px;top:{y-9}px;font:44px AB">BASE</div><div class=a style="left:140px;top:{y+40}px;font:13px M8;letter-spacing:3px;color:#C6F432">SUPLEMENTOS</div><div class=a style="right:72px;top:{y+14}px;font-size:24px">@basesuplementos.ar</div>'
def F(n): assert os.path.exists(f'{A}/fotos/{n}.jpg'), n; return f'file://{A}/fotos/{n}.jpg'
def ajuste(tx, w, s, est=''): return f'<div class="n" data-w="{w}" style="width:{w}px;font-size:{s}px;{est}">{tx}</div>'


def duelo(d):
    op = lambda n, tx, lado, col: f'<div class="a t op" style="{lado}:60px;background:{col}"><i>{n}</i><div style="padding:0 45px">{ajuste(tx, 375, 46)}</div></div>'
    return CSS + f'''<body style="height:1920px"><img class=a src="{F(d['foto'])}" style="left:0;top:-60px;width:1080px"><div class=a style="inset:0;background:linear-gradient(#000d 0,#000a 24%,#0000 40%,#0000 70%,#0B0B0C 85%)"></div>{logo(150)}
<div class="a t" style="left:60px;top:275px;text-align:center">{ajuste(d['t'], 960, 112)}</div>{op(1, d['a'], 'left', '#fff')}{op(2, d['b'], 'right', '#C6F432')}
<div class="a t" style="left:495px;top:1475px;width:90px;height:90px;border-radius:50%;background:#0B0B0C;font-size:36px;display:grid;place-items:center">VS</div>
<div class="a t" style="left:0;right:0;top:1645px;text-align:center;font-size:42px">Respondé 1 o 2</div><div class="a leg" style="top:1712px">{LEG}</div>'''


def captura(d, k):
    n, a, b = d['c'][k]
    return CSS + f'''<body style="height:1920px">{logo(150)}<div class="a t" style="left:60px;top:262px;text-align:center">{ajuste(d['t'], 960, 100)}</div>
<div class=a style="left:150px;top:500px;width:780px;height:830px;overflow:hidden;border:10px solid #C6F432"><img src="{F(n)}" style="width:780px;margin-top:-370px"></div>
<div class="a t" style="left:105px;width:870px;top:1250px;background:#C6F432;color:#0B0B0C;text-align:center;padding:20px 25px 24px">{ajuste(a, 820, 74)}<div style="font:35px M8;text-transform:none;margin-top:10px">{b}</div></div>
<div class="a t" style="left:0;right:0;top:1500px;text-align:center;font-size:58px">Sacá captura</div><div class=a style="left:0;right:0;top:1575px;text-align:center;font-size:38px">{d['p']}</div><div class="a leg" style="top:1690px">{LEG}</div>'''


def historieta(d):
    v = ''
    for i, (n, tx) in enumerate(d['v']):
        x, y = 72 + 474 * (i % 2), 240 + 452 * (i // 2); s = 34 if '<br>' in tx else 44; m = {'s3': -215, 's4': -215, 'p3': -150}.get(n, -190)
        v += f'<div class=a style="left:{x}px;top:{y}px;width:462px;height:440px;overflow:hidden;border:6px solid #fff"><img src="{F(n)}" style="width:462px;margin-top:{m}px"></div><div class="a t n" style="left:{x+18}px;top:{y+18}px;background:{"#C6F432" if i == 3 else "#fff"};color:#0B0B0C;padding:11px 18px 13px;font-size:{s}px;line-height:1.08">{tx}</div>'
    return CSS + f'''<body style="height:1350px">{logo(60)}<div class="a t" style="left:72px;top:148px">{ajuste(d['t'], 936, 66)}</div>{v}
<div class="a t" style="left:72px;top:1156px;width:936px;height:92px;background:#C6F432;color:#0B0B0C;display:grid;place-items:center;text-align:center">{ajuste(d['pie'], 880, 42)}</div><div class="a leg" style="top:1275px">{LEG}</div>'''


def main():
    os.makedirs(f'{A}/listas', exist_ok=True)
    with sync_playwright() as p, tempfile.TemporaryDirectory() as T:
        b = p.chromium.launch()
        def foto(h, al, sal):
            open(f'{T}/x.html', 'w', encoding='utf-8').write(h); g = b.new_page(viewport=dict(width=1080, height=al)); g.goto(f'file://{T}/x.html'); g.wait_for_function("document.title=='ok'")
            g.screenshot(path=sal, type='jpeg', quality=92); g.close()
        for tipo, f, al in (('duelo', duelo, 1920), ('historieta', historieta, 1350)):
            for k, d in P[tipo + 's'].items():
                s = f'{A}/listas/{tipo}_{k}.jpg'
                if todo or not os.path.exists(s): foto(f(d), al, s); print(s)
        for k, d in P['capturas'].items():
            s = f'{A}/listas/captura_{k}.mp4'
            if not todo and os.path.exists(s): continue
            n = len(d['c'])
            for j in range(n): foto(captura(d, j), 1920, f'{T}/{j}.jpg')
            # 5 cambios por segundo: rápido para que sea un juego, sin llegar a parpadeo molesto
            open(f'{T}/l.txt', 'w').write(''.join(f"file '{T}/{(j * 2) % n}.jpg'\nduration 0.2\n" for j in range(41)))
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{T}/l.txt', '-i', f'{A}/captura.m4a', '-t', '8', '-vf', 'fps=30,format=yuv420p', '-c:v', 'libx264', '-crf', '20', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', s], check=True); print(s)
        b.close()


if __name__ == '__main__': main()
