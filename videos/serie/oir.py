"""ESCUCHAR LA VOZ sin oírla: transcribe cada frase con Whisper y la compara con el guion (para no publicar una palabra mal dicha).

  pip install sherpa-onnx numpy scipy
  curl -L https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2 | tar xj   (640 MB, una vez)
  python videos/serie/oir.py <carpeta sherpa-onnx-whisper-small> [id id…]     sin ids: todos los del calendario que faltan salir

Primero da la transcripción del audio entero (la que vale) y abajo las frases que no coinciden.
Las palabras sueltas o susurradas suelen dar mal aunque estén bien dichas: mandan el texto entero y el oído de Valentín.
"""
import difflib, os, re, sys, unicodedata
import numpy as np
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A); import hacer as H, diario as D
import sherpa_onnx
m = os.path.join(sys.argv[1], 'small')
rec = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=m + '-encoder.int8.onnx', decoder=m + '-decoder.int8.onnx', tokens=m + '-tokens.txt', language='es', task='transcribe', num_threads=os.cpu_count() or 2)


def oir(x):
    s = rec.create_stream(); s.accept_waveform(16000, np.concatenate([np.zeros(4000), x, np.zeros(6000)]).astype(np.float32)); rec.decode_stream(s); return s.result.text.strip()


def limpio(t): return re.sub(r'[^a-z0-9 ]', '', ''.join(c for c in unicodedata.normalize('NFD', t.lower()) if unicodedata.category(c) != 'Mn'))


for i in sys.argv[2:] or [i for f, i in sorted(D.ESCRITOS.items()) if f >= D.hoy]:
    c = H.cap(i); dicho = [re.sub(r'\[[^\]]*\]', '', H.hablado(f['voz'])).strip() for f in c['frases']]
    print(f'## {i}\n   guion: {" ".join(dicho)}\n   oído:  {oir(H.audio(f"{A}/voces/{i}.mp3", 16000)[:16000 * 29])}')
    for d, (s, _) in zip(dicho, H.tomas(c, i, False)):
        t = oir(np.interp(np.arange(0, len(s), 3), np.arange(len(s)), s)); k = difflib.SequenceMatcher(None, limpio(d), limpio(t)).ratio()
        if k < .8: print(f'   {k:.2f}  «{d}» → «{t}»')
