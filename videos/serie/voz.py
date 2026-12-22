"""Voz de Valentín para los cortos 3D de videos/serie/<capítulo>/guion.json (la corre el workflow «voz_serie»).

Genera TODO el guion en un solo pedido (así suena natural) y guarda voz.mp3 + voz.json (tiempos de cada frase).
NUNCA paga dos veces: si voz.json tiene la misma huella que el guion, no hace nada.
Las indicaciones entre corchetes ([tired], [excited]) son para actuar la frase, no se leen.
"""
import glob, hashlib, json, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(R, 'videos'))
import locucion as L

for g in sorted(glob.glob(os.path.join(R, 'videos/serie/*/guion.json'))):
    d = os.path.dirname(g)
    frases = json.load(open(g, encoding='utf-8'))['frases']
    texto = ' '.join(frases)
    huella = hashlib.sha1((texto + L.VOICE_ID + str(L.VOZ)).encode()).hexdigest()
    meta = os.path.join(d, 'voz.json')
    if os.path.exists(meta) and json.load(open(meta, encoding='utf-8'))['huella'] == huella:
        print(os.path.basename(d), ': la voz ya está, no se gasta'); continue
    modelo, pal = L.tts(texto, '', '', os.path.join(d, 'voz.mp3'))
    json.dump({'huella': huella, 'modelo': modelo, 'frases': frases, 'palabras': pal}, open(meta, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(os.path.basename(d), ':', len(texto), 'caracteres,', modelo)
