"""Contenido automático del 2027-01-05 (lo generó auto/generar.py). Renderiza todas las imágenes del día:
python 2027-01-05_auto.py carpeta_de_salida"""
import json, os, sys
r = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(r, 'auto')) and os.path.dirname(r) != r:
    r = os.path.dirname(r)
sys.path.insert(0, os.path.join(r, 'auto'))
from generar import render_dia
ELECCION = json.loads('{"fecha": "2027-01-05", "dia": "martes", "tema": "proteina-25", "corto": true, "post1": {"tipo": "educa", "tema": "proteina-25"}, "post2": {"tipo": "mayorista", "i": 2}, "producto_dia": "tnt_dynamite_star", "b2b": true}')
render_dia(ELECCION, sys.argv[1] if len(sys.argv) > 1 else '.')
