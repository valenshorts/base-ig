"""LA TAPA (miniatura) de cada reel de la serie. Regla de Valentín, 25/12: todos los videos salen con miniatura propia.
  python videos/serie/tapa.py <id> [<id> …] [--fake]   →  listos/<id>_tapa.jpg   (mirarla; --fake si todavía no hay voz)
Vuelve a renderizar un cuadro SIN los rótulos del video y le pone el título grande, con el estilo de las tapas de las 13:00.
Segundo y texto: motor/tapas.json. Va aparte de hacer.py a propósito: tocar hacer.py cambia la huella y rehace todos los videos."""
import json, os, sys, tempfile
from PIL import Image, ImageDraw, ImageFont
import hacer as H
LIMA, BLANCO, NEGRO = (198, 244, 50), (255, 255, 255), (14, 14, 16)


def de_la_frase(c):
    """Sin tapa escrita: la primera frase partida en líneas cortas, sobre el momento con más expresión."""
    lin = ['']
    for p, _, _ in H.tokens(c['frases'][0]['voz']):
        if lin[-1] and len(lin[-1]) + len(p) > 13: lin.append('')
        lin[-1] = (lin[-1] + ' ' + p).strip()
    lin[-1] = lin[-1].rstrip('.'); return lin[:3]


def tapa(i, fake=False):
    c = H.cap(i); q = json.load(open(f'{H.A}/motor/tapas.json', encoding='utf-8')).get(i) or {}
    D, _ = H.tiempos(i, fake); F = D['frases'][:-1]
    f = next((x for cara in ('susto', 'enojo', 'feliz') for x in F if x['cara'] == cara and x['cam'] in ('cerca', 'medio')), F[0])
    k = int((q['t'] if 't' in q else (f['s'] + f['e']) / 2) * H.FPS); D['textos'] = []
    with tempfile.TemporaryDirectory() as d:
        H.filmar(D, [k], d, H.servir(D)); im = Image.open(f'{d}/{k:05d}.jpg').convert('RGB')
    dr = ImageDraw.Draw(im); L = q.get('texto') or de_la_frase(c); fo = lambda t: ImageFont.truetype(f'{H.R}/videos/fonts/Montserrat-900.ttf', t); y = 290   # 240 = donde corta la grilla (3:4)
    for n, l in enumerate(L):
        ult = n == len(L) - 1; t = 150
        while dr.textlength(l, font=fo(t)) > (900 if ult else 960): t -= 2
        z = fo(t); w = dr.textlength(l, font=z); alto = -dr.textbbox((0, 0), 'H', font=z, anchor='ls')[1]
        if ult:
            y += 14; dr.rectangle((540 - w / 2 - 34, y, 540 + w / 2 + 34, y + alto + 56), fill=LIMA); dr.text((540, y + 28 + alto), l, font=z, fill=NEGRO, anchor='ms')
        else:
            dr.text((540, y + alto), l, font=z, fill=BLANCO, anchor='ms', stroke_width=5, stroke_fill=NEGRO); y += alto + 38
    im.save(f'{H.A}/listos/{i}_tapa.jpg', quality=92); print('tapa', i, '' if q else '(automática)')


if __name__ == '__main__':
    for i in [a for a in sys.argv[1:] if a != '--fake']: tapa(i, '--fake' in sys.argv)
