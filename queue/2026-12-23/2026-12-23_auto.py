"""Contenido automático del 2026-12-23 (lo generó auto/generar.py). Renderiza todas las imágenes del día:
python 2026-12-23_auto.py carpeta_de_salida"""
import json, os, sys
r = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(r, 'auto')) and os.path.dirname(r) != r:
    r = os.path.dirname(r)
sys.path.insert(0, os.path.join(r, 'auto'))
from generar import render_dia
ELECCION = json.loads('{"fecha": "2026-12-23", "dia": "miércoles", "tema": "pan-integral", "post1": {"tipo": "confianza", "id": "dos-formas"}, "post2": {"tipo": "comparacion", "i": 0}, "producto_dia": "pote500", "b2b": false}')
render_dia(ELECCION, sys.argv[1] if len(sys.argv) > 1 else '.')
