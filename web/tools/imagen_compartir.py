"""Imagen que aparece cuando alguien comparte el link de la tienda (WhatsApp, Instagram, Facebook): 1200x630.
  python web/tools/imagen_compartir.py   → web/public/fotos/compartir.jpg"""
import asyncio, os
from playwright.async_api import async_playwright
K = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'kit')
SAL = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public', 'fotos', 'compartir.jpg')
HTML = '''<!doctype html><meta charset=utf-8><style>
@font-face{font-family:AB;src:url(fonts/archivo-black-latin-400-normal.woff2)}
@font-face{font-family:M;font-weight:700;src:url(fonts/montserrat-latin-700-normal.woff2)}
@font-face{font-family:M;font-weight:900;src:url(fonts/montserrat-latin-900-normal.woff2)}
*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;background:#0B0B0C;color:#fff;font:700 27px/1.3 M;position:relative;overflow:hidden}
.f{position:absolute;right:-6px;top:-160px;width:668px;-webkit-mask-image:linear-gradient(90deg,#0000 0,#000 12%)}
.x{position:absolute;left:64px;top:56px}.m{display:flex;gap:16px;align-items:center}.m span{font:400 40px/.9 AB;letter-spacing:-.5px}.m small{display:block;font:700 12.5px/1 M;letter-spacing:5px;color:#C6F432;margin-top:7px}
h1{font:900 59px/.97 M;letter-spacing:-.035em;text-transform:uppercase;margin-top:104px}h1 b{display:inline-block;background:#C6F432;color:#0B0B0C;padding:.02em .14em .06em;margin-top:.1em}
p{margin-top:28px;width:430px;font-size:26px}
</style><img class=f src="banco3d/marcas_5.jpg"><div class=x><div class=m><svg viewBox="0 0 36 36" width="64" height="64"><rect width="36" height="36" fill="#C6F432"/><rect x="10" y="25" width="16" height="4" fill="#0B0B0C"/></svg><span>BASE<small>SUPLEMENTOS</small></span></div>
<h1>Suplementos<br>originales,<br><b>sin vueltas</b></h1><p>10% OFF por transferencia<br>o efectivo</p></div>'''


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); g = await b.new_page(viewport={'width': 1200, 'height': 630})
        t = os.path.join(K, '_tmp_compartir.html'); open(t, 'w', encoding='utf-8').write(HTML)
        await g.goto('file://' + os.path.abspath(t), wait_until='networkidle'); await g.evaluate('document.fonts.ready')
        await g.screenshot(path=SAL, type='jpeg', quality=86); await b.close(); os.remove(t)
asyncio.run(main())
print(os.path.getsize(SAL) // 1024, 'KB')
