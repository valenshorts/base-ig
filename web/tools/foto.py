"""Suma o cambia la foto de un producto de la tienda.

  python3 web/tools/foto.py foto.png "ENA|100% Whey|907g"            → foto del producto
  python3 web/tools/foto.py foto.png "ENA|100% Whey|907g|Vainilla"   → foto de ese sabor
  python3 web/tools/foto.py --lista whey                             → busca cómo se escribe la clave

La achica (420 px de alto), la guarda en public/fotos/ con un nombre que cambia si cambia la foto (así el navegador
nunca muestra la vieja) y la anota en index.html. Después solo hay que subir el cambio a main.
"""
import hashlib
import io
import json
import os
import re
import sys
import unicodedata

from PIL import Image, ImageCms, ImageOps

WEB = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public')
HTML, FOTOS = os.path.join(WEB, 'index.html'), os.path.join(WEB, 'fotos')


def claves(html):
    cat = json.loads(re.search(r'const CATALOG = (\[.*?\n?\]);', html, re.S).group(1))
    for p in cat:
        base = f"{p['marca']}|{p['producto']}|{p['formato']}"
        yield base
        for s in p.get('sabores') or []:
            yield f'{base}|{s}'


def achicar(ruta):
    im = ImageOps.exif_transpose(Image.open(ruta))
    perfil = im.info.get('icc_profile')
    if perfil and im.mode in ('RGB', 'RGBA'):
        alfa = im.getchannel('A') if im.mode == 'RGBA' else None
        rgb = ImageCms.profileToProfile(im.convert('RGB'), ImageCms.ImageCmsProfile(io.BytesIO(perfil)), ImageCms.createProfile('sRGB'))
        if alfa:
            rgb.putalpha(alfa)
        im = rgb
    if im.mode != 'RGB':
        im = im.convert('RGBA')
        fondo = Image.new('RGB', im.size, 'white')
        fondo.paste(im, mask=im.getchannel('A'))
        im = fondo
    im.thumbnail((420, 420), Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, 'JPEG', quality=84, progressive=True)
    return b.getvalue(), im.size


def main():
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    html = open(HTML, encoding='utf-8').read()
    todas = list(claves(html))
    if sys.argv[1] == '--lista':
        print('\n'.join(k for k in todas if sys.argv[2].lower() in k.lower()) or 'No hay ninguna con esa palabra.')
        return
    ruta, clave = sys.argv[1:]
    if clave not in todas:
        raise SystemExit(f'«{clave}» no está en el catálogo. Buscala con: python3 web/tools/foto.py --lista palabra')
    datos, medida = achicar(ruta)
    limpio = re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFD', clave).encode('ascii', 'ignore').decode().lower()).strip('-')
    nombre = f'{limpio}.{hashlib.sha1(datos).hexdigest()[:6]}.jpg'
    tabla = 'SABOR_PHOTOS' if clave.count('|') == 3 else 'REAL_PHOTOS'
    i = html.index(f'const {tabla} = {{')
    fin = html.index('};', i)
    bloque = html[i:fin]
    linea = f'{json.dumps(clave, ensure_ascii=False)}: {json.dumps(nombre)}'
    vieja = re.search(re.escape(json.dumps(clave, ensure_ascii=False)) + r'\s*:\s*"([^"]+)"', bloque)
    if vieja:
        nuevo = bloque.replace(vieja.group(0), linea)
    else:
        nuevo = bloque.rstrip().rstrip(',') + f',\n  {linea}\n'
    html = html[:i] + nuevo + html[fin:]
    open(os.path.join(FOTOS, nombre), 'wb').write(datos)
    open(HTML, 'w', encoding='utf-8').write(html)
    if vieja and vieja.group(1) != nombre and vieja.group(1) not in html:
        os.remove(os.path.join(FOTOS, vieja.group(1)))
    print(f'{clave} → fotos/{nombre} ({medida[0]}×{medida[1]}, {len(datos) // 1024} KB)')


if __name__ == '__main__':
    main()
