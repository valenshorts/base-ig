"""Registro de escenas: lo comparten escenas.py y escenas_educa.py."""
E = {}


def escena(mascara=False, w=1080, h=1350, **k):
    def d(f): E[f.__name__] = (f, dict(mascara=mascara, w=w, h=h, **k)); return f
    return d


def frente(*gs):
    """Marca objetos como «adelante»: las letras gigantes pueden pasar por detrás."""
    def baja(o):
        o['frente'] = 1
        for c in o.children: baja(c)
    for g in gs: baja(g)
