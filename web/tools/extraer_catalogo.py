"""Saca CATALOG y COMBOS de public/index.html. Corre en cada deploy de Netlify (ver netlify.toml) y genera:

- netlify/functions/catalogo.json: precios de lista (sin el 10% OFF de transferencia) que cobra Mercado Pago.
  El navegador nunca manda precios: solo ids.
- netlify/bot/datos.json: todo lo que el asesor con IA sabe de cada producto (los dos precios, sabores, porciones
  de la etiqueta y foto). Así, si cambia un precio en la tienda, el bot se entera solo en el mismo deploy.
- netlify/bot/instrucciones.json: copia de instrucciones.md (cómo habla el asesor) para que la función la pueda leer.
"""
import json
import os
import re

AQUI = os.path.dirname(os.path.abspath(__file__))
html = open(os.path.join(AQUI, '..', 'public', 'index.html'), encoding='utf-8').read()


def bloque(nombre):
    m = re.search(r'const ' + nombre + r' = (\[.*?\n?\]);', html, re.S)
    if not m:
        raise SystemExit(f'No encontré {nombre} en index.html')
    return json.loads(m.group(1))


def fotos(nombre):
    i = html.index('const ' + nombre + ' = {')
    return json.loads(html[html.index('{', i):html.index('};', i) + 1])


def precio_lista_combo(transferencia):
    # Mercado Pago cobra precio de lista: el combo sin el 10% OFF, redondeado hacia arriba a $...900
    base = transferencia / 0.9
    return int(-(-(base - 900) // 1000) * 1000 + 900)


CATALOG, COMBOS = bloque('CATALOG'), bloque('COMBOS')
REAL, SABOR, DE_COMBO = fotos('REAL_PHOTOS'), fotos('SABOR_PHOTOS'), fotos('COMBO_PHOTOS')
ETIQUETAS = json.load(open(os.path.join(AQUI, 'etiquetas.json'), encoding='utf-8'))


def guardar(datos, *ruta):
    dest = os.path.join(AQUI, '..', *ruta)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    json.dump(datos, open(dest, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


# ---------- Mercado Pago
catalogo = {
    'productos': {str(p['id']): {
        'titulo': f"{p['marca']} {p.get('nombre') or p['producto']} {p.get('presentacion') or p['formato']}",
        'precio': int(p['precio_normal']),
        'sabores': p.get('sabores') or [],
    } for p in CATALOG},
    'combos': {c['id']: {
        'titulo': c['nombre'] + ' (' + ' + '.join(f"{i['producto']} {i['formato']}" for i in c['items']) + ')',
        'precio': precio_lista_combo(c['precio_combo']),
    } for c in COMBOS},
}
guardar(catalogo, 'netlify', 'functions', 'catalogo.json')


# ---------- asesor con IA
def foto_de(p, sabor=None):
    """La misma foto que muestra la tienda (getVisual en index.html)."""
    if p.get('sabores') and sabor:
        return SABOR.get(f"{p['marca']}|{p['producto']}|{p['formato']}|{sabor}")
    base = f"{p['marca']}|{p['producto']}"
    n = re.search(r'\d+', p['formato'])
    return REAL.get(f"{base}|{p['formato']}") or (n and REAL.get(f'{base}|{n.group(0)}')) or REAL.get(base)


def producto_del_combo(marca, item):
    for p in CATALOG:
        if p['marca'] == marca and p['producto'] == item['producto'] and p['formato'].replace('x ', '') == item['formato'].replace('x ', ''):
            return p['id']
    # algunos combos nombran distinto el formato («1kg» por el pote de 907 g): se resuelve por producto y precio
    for p in CATALOG:
        if p['marca'] == marca and p['producto'] == item['producto'] and p['precio_transferencia'] == item['precio']:
            return p['id']
    raise SystemExit(f"El combo de {marca} tiene un producto que no está en el catálogo: {item['producto']} {item['formato']}")


productos = []
for p in CATALOG:
    sab = p.get('sabores') or []
    e = ETIQUETAS.get(str(p['id']), {})
    productos.append({
        'id': str(p['id']), 'marca': p['marca'], 'nombre': p.get('nombre') or p['producto'],
        'presentacion': p.get('presentacion') or p['formato'], 'categoria': p['categoria'],
        'transferencia': int(p['precio_transferencia']), 'lista': int(p['precio_normal']),
        'sabores': sab, 'fotos': [foto_de(p, s) for s in sab] or [foto_de(p)],
        **({'porciones': e['porciones'], 'gramos': e.get('gramos')} if e else {}),
    })
combos = [{
    'id': c['id'], 'nombre': c['nombre'], 'productos': [str(producto_del_combo(c['marca'], i)) for i in c['items']],
    'transferencia': int(c['precio_combo']), 'lista': precio_lista_combo(c['precio_combo']),
    'separado': int(c['valor_separado']), 'foto': DE_COMBO.get(c['id']),
} for c in COMBOS]
por_id = {p['id']: p for p in productos}
for c in combos:
    if sum(por_id[i]['transferencia'] for i in c['productos']) != c['separado']:
        raise SystemExit(f"{c['nombre']}: «por separado» no coincide con la suma del catálogo")
guardar({'productos': productos, 'combos': combos}, 'netlify', 'bot', 'datos.json')
guardar({'instrucciones': open(os.path.join(AQUI, '..', 'netlify', 'bot', 'instrucciones.md'), encoding='utf-8').read()}, 'netlify', 'bot', 'instrucciones.json')
sin_foto = [p['id'] for p in productos if not all(p['fotos'])]
print(f"catálogo: {len(productos)} productos, {len(combos)} combos" + (f' · sin foto: {sin_foto}' if sin_foto else ''))
