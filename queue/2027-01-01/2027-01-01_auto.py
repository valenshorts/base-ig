"""Contenido automático del 2027-01-01 (lo generó auto/generar.py). Renderiza todas las imágenes del día:
python 2027-01-01_auto.py carpeta_de_salida"""
import json, os, sys
r = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(r, 'auto')) and os.path.dirname(r) != r:
    r = os.path.dirname(r)
sys.path.insert(0, os.path.join(r, 'auto'))
from generar import render_dia
ELECCION = json.loads('{"fecha": "2027-01-01", "dia": "viernes", "tema": "agua-dia", "corto": true, "post1": {"tipo": "educa", "tema": "agua-dia"}, "post2": {"tipo": "destacado", "k": "creatina_star_300g"}, "producto_dia": "mp_whey_brownie", "b2b": false}')
render_dia(ELECCION, sys.argv[1] if len(sys.argv) > 1 else '.')
