"""Contenido automático del 2026-12-15 (lo generó auto/generar.py). Renderiza todas las imágenes del día:
python 2026-12-15_auto.py carpeta_de_salida"""
import json, os, sys
r = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(r, 'auto')) and os.path.dirname(r) != r:
    r = os.path.dirname(r)
sys.path.insert(0, os.path.join(r, 'auto'))
from generar import render_dia
ELECCION = json.loads('{"fecha": "2026-12-15", "dia": "martes", "tema": "creatina-comida", "post1": {"tipo": "educa", "tema": "creatina-comida"}, "post2": {"tipo": "mayorista", "i": 2}, "producto_dia": "on_gs_choc", "b2b": true}')
render_dia(ELECCION, sys.argv[1] if len(sys.argv) > 1 else '.')
