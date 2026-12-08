"""Contenido automático del 2026-12-11 (lo generó auto/generar.py). Renderiza todas las imágenes del día:
python 2026-12-11_auto.py carpeta_de_salida"""
import json, os, sys
r = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(r, 'auto')) and os.path.dirname(r) != r:
    r = os.path.dirname(r)
sys.path.insert(0, os.path.join(r, 'auto'))
from generar import render_dia
ELECCION = json.loads('{"fecha": "2026-12-11", "dia": "viernes", "tema": "sueno", "post1": {"tipo": "educa", "tema": "sueno"}, "post2": {"tipo": "mayorista", "i": 1}, "producto_dia": "creatina_gold_300g", "b2b": true}')
render_dia(ELECCION, sys.argv[1] if len(sys.argv) > 1 else '.')
