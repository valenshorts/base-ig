"""PLACAS DEL FEED 3D: cada función devuelve la lista de páginas (HTML) de un carrusel. Escenas: kit/estudio · composición: kit/feed.py.
Los precios y las cuentas salen siempre de catalogo.py y etiquetas.py (nunca van dibujados en la escena)."""
import os, re, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, 'kit')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from feed import placa, t, p, ops, chip, globo, WA, FLECHA  # noqa: E402
from catalogo import PRODUCTOS, COMBOS  # noqa: E402
import etiquetas as Q  # noqa: E402
from etiquetas import pesos  # noqa: E402

FOTO = lambda k: 'assets/hd/' + k + '.png' if os.path.exists(f'{RAIZ}/kit/assets/hd/{k}.png') else f'assets/{k}.png'


def fuente(txt, y=1262, col=None): return p(txt, 72, y, 21, 936, 'center', 'sm', peso=700)


def precio(valor, x, y, fs=104, nota='Por transferencia o efectivo', cls='l', der=None):
    """Etiqueta de precio (caja lima)."""
    xx = f'right:{der}px' if der is not None else f'left:{x}px'
    return f'<div class="ch {cls}" style="{xx};top:{y}px;padding:20px 26px 20px"><div class="pz" style="font-size:{fs}px">{valor}</div><div style="font:800 23px M;text-transform:none;letter-spacing:0;margin-top:12px">{nota}</div></div>'


def pedilo(k_foto, transf, lista, nombre, foto2=None):
    """Cierre de todo lo que se vende: los dos precios reales y cómo se pide; el producto queda parado en el piso del set."""
    c = t('Dos formas<br>de pedirlo', 72, 172, 118)
    pr = lambda k, w, h, extra='': f'<img src="{FOTO(k)}" style="max-height:{h}px;max-width:{w}px;display:block;-webkit-box-reflect:below -3px linear-gradient(#0000 88%,rgba(0,0,0,.26));{extra}">'
    fotos = pr(k_foto, 600, 500) if not foto2 else pr(k_foto, 440, 470) + pr(foto2, 380, 420, 'margin-left:34px')
    c += f'<div class="a" style="left:0;right:0;top:706px;height:500px;display:flex;justify-content:center;align-items:flex-end"><div class="a" style="left:22%;right:22%;bottom:-14px;height:30px;border-radius:50%;background:rgba(0,0,0,.85);filter:blur(14px)"></div>{fotos}</div>'
    caja = lambda lado, cl, tit, pz, n1, n2: (f'<div class="ch {cl}" style="{lado}:72px;width:460px;height:260px;top:424px;padding:26px 28px 0"><div style="font:900 27px M;letter-spacing:-.01em">{tit}</div><div class="pz" data-w="404" style="font-size:92px;margin:15px 0 14px;width:404px">{pz}</div>'
                                             f'<div style="font:800 24px/1.3 M;text-transform:none;letter-spacing:0">{n1}<br>{n2}</div></div>')
    c += caja('left', 'l', 'Por WhatsApp', transf, 'Transferencia o efectivo', f'{WA} · solo mensajes') + caja('right', 'b', 'En la web', lista, 'Mercado Pago, precio de lista', 'Link en la bio')
    c += p((f'{nombre}. ' if nombre and len(nombre) < 31 else '') + 'Envíos a todo el país, a cargo de quien compra.', 72, 1256, 22, 936, 'center', 'sm')
    return placa('negro', c, 'set_oscuro', velo='linear-gradient(#0000 84%,#0b0b0c 95%)')


def chat(titulo, mensajes, pie, tema='hueso', aviso='Conversación de ejemplo', y0=460, sello=False):
    """Un pedido contado como chat (siempre rotulado como ejemplo)."""
    h = t(titulo, 72, 178, 118); y = y0
    for quien, tx in mensajes:
        n = tx.count('<br>') + 1; mio = quien == 'vos'; al = 56 * n + 56
        h += f'<div class="ch tab {"" if mio else "b"}" style="{"right" if mio else "left"}:72px;top:{y}px;font:800 41px/1.3 M;text-transform:none;letter-spacing:-.01em;padding:24px 32px 26px;{"" if mio else "box-shadow:0 10px 30px rgba(0,0,0,.10)"}">{tx}</div>'; y += al + 22
    h += p(aviso, 72, y + 6, 23, cls='sm') + pie
    return placa(tema, h, 'set_' + tema, sello=sello)


# ==================== EDUCA
def piel_pollo():
    a = placa('lima', t('¿Cuánto suma', 72, 172, 96) + ops(['+5', '+30', '+150', '+300'], 1094) + p('kcal cada 100 g de pechuga asada', 72, 1243, 27, 936, 'center', peso=900), 'pollo_portada', detras=t('la piel', 65, 258, 242) + t('del pollo?', 70, 476, 146))
    b = placa('negro', chip('Es la B', 72, 164, 34, 'l') + t('Menos de lo<br>que creías', 72, 232, 104) + t('kcal cada 100 g', 72, 1120, 70) + p('Sin piel son 165. Con piel, 197.', 72, 1204, 36), 'pollo_respuesta', desliza=True)
    c = placa('hueso', t('Lo que se duplica', 72, 172, 104, w=936) + t('[es la grasa]', 72, 268, 142, w=936) + t('3,6 g', 156, 1086, 100) + p('sin piel', 162, 1190, 34, peso=800) + t('7,8 g', 668, 1086, 100) + p('con piel', 674, 1190, 34, peso=800) + fuente('Grasa cada 100 g de pechuga asada. Fuente: USDA FoodData Central.', 1258), 'pollo_grasa')
    d = placa('lima', t('¿Quién se', 72, 172, 124) + t('comió la piel?', 72, 286, 124, w=936) + chip('Mandáselo al sospechoso', 72, 1150, 52, pad='24px 30px 26px'), 'pollo_cierre')
    return [a, b, c, d]


def scoops():
    a = placa('hueso', t('¿Cuántos scoops', 72, 172, 104, w=936) + t('trae una whey', 72, 272, 122, w=936) + ops(['10', '20', '30', '60'], 1112), 'scoops_portada', detras=t('de 2 lb?', 70, 392, 176))
    b = placa('lima', t('30.', 62, 152, 250) + t('Contalos.', 452, 266, 112, w=556) + p('907 g ÷ 30 g por porción', 140, 1190, 40, 800, 'center', peso=900), 'scoops_respuesta', desliza=True)
    c = placa('negro', t('Ojo: no todas', 72, 172, 118, w=936) + t('traen 30', 72, 282, 118) + t('30', 214, 1052, 118) + p('porciones de 30 g', 140, 1160, 31, peso=800) + t('25', 740, 1052, 118) + p('porciones de 36 g', 668, 1160, 31, peso=800) + p('Mismo peso, distinta porción. Mirá la etiqueta.', 72, 1226, 31, 936, 'center'), 'scoops_ojo')
    d = placa('hueso', t('¿Te duró 20?', 72, 172, 112) + t('[Alguien te roba]', 72, 278, 112, w=936) + chip('Etiquetá a tu compañero de casa', 72, 1164, 42, pad='24px 28px 26px'), 'scoops_cierre')
    return [a, b, c, d]


def proteina_25():
    """Serie «Así se ve»: la cantidad a la vista, a escala."""
    a = placa('lima', '', 'prot25_portada', detras=t('Así se ven', 72, 170, 118) + t('25 g', 58, 262, 300) + t('de proteína', 72, 528, 126), desliza=True)
    def f(tema, esc, n, que, det, fs=300, y2=432):
        cl = 'b' if tema == 'negro' else ''
        return placa(tema, chip('= 25 g de proteína', 72, 1136, 46, cl, pad='20px 26px 22px') + p(det, 72, 1234, 30, peso=800), esc, detras=t(n, 58, 158, fs) + t(que, 72, y2, 126, w=936))
    b = f('hueso', 'prot25_huevos', '4', 'huevos', 'Grandes, de 50 g cada uno')
    c = f('negro', 'prot25_pechuga', '80 g', 'de pechuga', 'Pesada ya cocida, sin piel')
    d = f('lima', 'prot25_lentejas', '280 g', 'de lentejas', 'Cocidas y escurridas')
    e = f('negro', 'prot25_leche', '3', 'vasos de leche', 'De 250 ml cada uno')
    g = f('hueso', 'prot25_scoop', '1', 'scoop de whey', 'Star Whey: 25 g por porción, según la etiqueta')
    h = placa('lima', t('¿Con cuál', 72, 172, 140) + t('llegás vos?', 72, 302, 140, w=936) + chip('Guardalo para el súper', 72, 1128, 50, pad='24px 30px 26px') + fuente('Valores aproximados. Fuente: USDA FoodData Central y etiqueta del producto.', 1254), 'prot25_cierre')
    return [a, b, c, d, e, g, h]


# ==================== PRODUCTOS
VELO = 'linear-gradient(#0000 70%,#0b0b0cb0 100%)'


def tnt():
    k = 'tnt_dynamite_star'; por = Q.por_porcion(k)
    a = placa('negro', precio(pesos(Q.transfer(k)), 72, 1084) + p('Pre-entreno<br>240 g · 30 porciones', 0, 1150, 30, ali='right', der=72, lh=1.35), 'p_tnt', velo=VELO, pos='50% 66%')
    b = placa('lima', t('30 entrenamientos', 72, 172, 100, w=936) + t('en un pote', 68, 262, 164, w=936) + f'<div class="ch" style="left:72px;right:72px;top:1130px;padding:22px 30px 24px;display:flex;align-items:center;gap:26px"><div class="pz" style="font-size:82px;color:#C6F432">{pesos(por)}</div><div style="font:800 29px/1.28 M;text-transform:none;letter-spacing:0;white-space:normal">cada uno. Entrenando 3 veces por semana, te dura 10 semanas.</div></div>', 'tnt_cuenta')
    c = placa('negro', t('¿Entrenás', 72, 172, 146, w=936) + t('de noche?', 72, 308, 146, w=936) + p('Muchos pre-entrenos traen cafeína. Tomada 6 horas antes de acostarte ya te puede sacar más de una hora de sueño. <b>Mirá la etiqueta.</b>', 72, 1090, 34, 936, lh=1.32) + fuente('Drake y col., Journal of Clinical Sleep Medicine (2013), con 400 mg de cafeína.', 1258), 'tnt_noche')
    return [a, b, c, pedilo(k, pesos(Q.transfer(k)), pesos(Q.lista(k)), 'Pre-entreno TNT Dynamite Star 240 g')]


def combo_ena():
    c = next(x for x in COMBOS if x['nombre'] == 'Combo ENA')
    a = placa('negro', precio(c['precio'], 72, 1084) + chip(f'Ahorrás {c["ahorro"]}', 0, 1084, 36, 'b', der=72) + p('ENA 100% Whey 907 g<br>+ Creatina ENA 300 g', 0, 1174, 28, ali='right', der=72, lh=1.35), 'combo_ena', velo=VELO, pos='50% 66%')
    w, r = Q.ETIQUETA['ena_prot_vain'][0], Q.ETIQUETA['ena_crea_neutra'][0]
    n = lambda v, tx, x: f'<div class="p" style="left:{x}px;top:1010px;width:440px;text-align:center;color:#C6F432"><div class="pz" style="font-size:128px">{v}</div><div style="font:900 34px/1.1 M;color:#fff;margin-top:12px">{tx}</div></div>'
    b = placa('lima', t('Para esto', 72, 172, 150) + t('te alcanza', 72, 310, 150, w=936) + n(w, 'batidos', 47) + n(r, 'tomas de creatina', 597) + p('Porciones según las etiquetas: whey de 36 g, creatina de 5 g.', 72, 1262, 22, 936, 'center', 'sm'), 'combo_dura')
    return [a, b, pedilo('ena_prot_vain', c['precio'], pesos(Q.lista_combo('Combo ENA')), '', 'ena_crea_neutra')]


def tabla(filas, y, destacada=True, mejor=1, al0=100):
    h = ''
    for i, (n, a, b) in enumerate(filas):
        ult = destacada and i == len(filas) - 1; al = 168 if ult else al0
        h += f'<div class="tab a" style="left:72px;right:72px;top:{y}px;height:{al}px;display:grid;grid-template-columns:1fr 250px 250px;align-items:center;{"background:#0B0B0C;color:#fff" if ult else "border-bottom:3px solid rgba(11,11,12,.14)"}"><div style="font:{900 if ult else 800} {34 if ult else 31}px/1.12 M;letter-spacing:-.01em;padding-left:{28 if ult else 0}px">{n}</div>'
        for j, v in enumerate((a, b)): h += f'<div class="pz" style="font-size:{(54 if len(str(v)) > 6 else 62) if ult else 42}px;text-align:center;{"color:#C6F432" if ult and j == mejor else ""}">{v}</div>'
        h += '</div>'; y += al
    return h


def ena_o_star():
    a_, b_ = 'ena_prot_vain', 'whey_star_2lb_vainilla'; (pa, ga), (pb, gb) = Q.ETIQUETA[a_], Q.ETIQUETA[b_]; T = lambda k: pesos(Q.transfer(k))
    a = placa('negro', t('La más barata', 72, 172, 118, w=936) + t('no es la', 72, 280, 118) + t('*más barata*', 72, 388, 118) + chip(T(a_), 118, 1130, 66, 'b', pad='16px 22px 18px') + chip(T(b_), 632, 1130, 66, 'b', pad='16px 22px 18px') + fuente('Precios por transferencia o efectivo', 1256), 'vs_whey')
    b = placa('hueso', t('La cuenta que', 72, 172, 104) + t('casi nadie hace', 72, 268, 104, w=936) + '<div class="a tab" style="left:72px;right:72px;top:420px;display:grid;grid-template-columns:1fr 250px 250px;font:900 34px M;text-align:center"><div></div><div>ENA</div><div>STAR</div></div>'
              + tabla([('Precio', T(a_), T(b_)), ('Porciones', pa, pb), ('Proteína por porción', f'{ga} g', f'{gb} g'), ('Proteína en todo el envase', f'{pa * ga} g', f'{pb * gb} g'), ('25 g de proteína<br>te salen', pesos(Q.por_gramo(a_) * 25), pesos(Q.por_gramo(b_) * 25))], 474)
              + p('ENA 100% Whey 907 g y Star Whey Protein 2 lb. Datos de las etiquetas, precios por transferencia o efectivo.', 72, 1088, 26, 760, cls='sm', lh=1.35), 'set_hueso', desliza=True)
    caja = _caja; _no = lambda k, tit, tx, y, c: (f'<div class="ch" style="left:72px;right:72px;top:{y}px;height:350px;padding:0;white-space:normal;display:flex"><div style="width:276px;background:radial-gradient(ellipse at 50% 40%,#4a4a4f,#1c1c1f);display:flex;align-items:center;justify-content:center"><img src="{FOTO(k)}" style="max-height:298px;max-width:228px"></div>'
            f'<div style="flex:1;padding:34px 34px 0 36px"><div style="font:900 58px/1 M;letter-spacing:-.035em;color:{c}">{tit}</div><div style="font:700 37px/1.3 M;text-transform:none;letter-spacing:-.01em;margin-top:18px">{tx}</div></div></div>')
    c = placa('lima', t('Entonces', 72, 172, 150) + caja(a_, 'Elegí ENA', f'si hoy querés gastar menos: son {pesos(Q.transfer(b_) - Q.transfer(a_))} de diferencia.', 346, '#fff') + caja(b_, 'Elegí Star', f'si querés que cada peso te compre más proteína: trae {pb * gb - pa * ga} g más.', 716, '#C6F432')
              + p(f'Las dos están en la web, link en la bio. Por transferencia<br>o efectivo: WhatsApp {WA}, solo mensajes.', 72, 1108, 31, lh=1.42, peso=800), 'set_lima')
    return [a, b, c]


def ranking_creatinas():
    R = Q.ranking_creatinas(); pie = 'Precio de cada toma de 5 g, por transferencia o efectivo.'; V = {k: v for k, v, _ in R}
    def fila(i, k, v, n, y):
        return (f'<div class="tab a" style="left:72px;right:72px;top:{y}px;height:166px;display:flex;align-items:center;gap:26px;border-bottom:3px solid rgba(11,11,12,.14)"><div class="pz" style="width:74px;font-size:{64 if i < 10 else 52}px">{i}</div>'
                f'<div style="width:128px;height:142px;background:radial-gradient(ellipse at 50% 40%,#4a4a4f,#1c1c1f);display:flex;align-items:center;justify-content:center"><img src="{FOTO(k)}" style="max-height:122px;max-width:104px"></div>'
                f'<div style="flex:1;font:900 34px/1.14 M;letter-spacing:-.02em">{PRODUCTOS[k][1].replace("Creatina Star 1 kg", "Star pote 1 kg").replace("ENA Crea +", "ENA +")}<div style="font:700 25px/1.3 M;opacity:.66;letter-spacing:0">{n} tomas · {PRODUCTOS[k][2]}</div></div><div class="pz" style="font-size:66px">{pesos(v)}</div></div>')
    an = [(540, 826, 392), (178, 912, 330), (902, 988, 330)]   # centro x, base y, alto en el podio
    pod = ''.join(f'<div class="a" style="left:{x - 105}px;top:{y - 14}px;width:210px;height:22px;border-radius:50%;background:rgba(0,0,0,.75);filter:blur(9px)"></div><img class="a" src="{FOTO(R[i][0])}" style="height:{h}px;left:{x}px;top:{y}px;transform:translate(-50%,-100%)">' for i, (x, y, h) in enumerate(an))
    a = placa('lima', t('¿Cuánto te sale', 72, 172, 104, w=936) + t('cada toma?', 68, 262, 140) + pod + p('10 creatinas, de la que menos sale a la que más', 72, 1204, 35, 936, 'center', peso=900), 'podio')
    b = placa('hueso', t('Las cinco<br>primeras', 72, 172, 110) + ''.join(fila(i + 1, *R[i], 392 + i * 166) for i in range(5)) + fuente(pie, 1250), 'set_hueso')
    c = placa('hueso', t('Y las otras<br>cinco', 72, 172, 110) + ''.join(fila(i + 1, *R[i], 392 + (i - 5) * 166) for i in range(5, 10)) + fuente(pie, 1250), 'set_hueso')
    d = placa('negro', t('Misma Star:', 72, 172, 118) + t('*el pote se paga*', 72, 282, 118, w=936) + chip(pesos(V['creatina_star_300g']), 176, 1080, 84, 'l', pad='16px 22px 18px') + chip(pesos(V['pote300']), 690, 1080, 84, 'b', pad='16px 22px 18px') + p('Los mismos 300 g. En bolsa sale menos.', 72, 1212, 36, 936, 'center', peso=800), 'pote_o_bolsa')
    return [a, b, c, d]


# ==================== CONFIANZA
def diez_off():
    k = 'creatina_star_300g'; l, tr = Q.lista(k), Q.transfer(k)
    a = placa('lima', t('Pagá menos', 72, 172, 120) + t('por lo mismo', 72, 284, 120, w=936) + p('Por transferencia<br>o en efectivo', 72, 1178, 38, 936, 'center', peso=900, lh=1.14), 'diez_portada')
    b = placa('negro', t('Misma creatina,', 72, 172, 112, w=936) + t('*dos precios*', 72, 276, 112)
              + f'<div class="ch b" style="left:56px;top:800px;padding:20px 26px 22px"><div style="font:900 25px M">En la web, con tarjeta</div><div class="pz" style="font-size:80px;margin-top:10px">{pesos(l)}</div></div>'
              + f'<div class="ch l" style="right:56px;top:930px;padding:22px 28px 24px"><div style="font:900 25px M">Transferencia o efectivo</div><div class="pz" style="font-size:104px;margin-top:10px">{pesos(tr)}</div></div>'
              + p(f'Te quedan <i>{pesos(l - tr)}</i> en el bolsillo', 72, 1196, 46, 936, 'center', peso=900), 'solo_creatina_star', pos='50% 40%')
    c = chat('Pedila en<br>un mensaje', [('vos', 'Hola, quiero la Creatina Star<br>de 300 g. Estoy en Olivos.<br>Pago por transferencia.'), ('base', f'¡Hola! Son {pesos(tr)}.<br>Te paso el envío a Olivos<br>y los datos para transferir.')],
             chip(WA, 72, 1070, 82, pad='22px 28px 24px') + p('Solo mensajes, no llamadas. Envíos a todo el país,<br>a cargo de quien compra.', 72, 1206, 28, peso=800, lh=1.35))
    return [a, b, c]


# ==================== MAYORISTAS (sin precios, mínimos, descuentos, stock ni plazos)
def mayorista_gym():
    a = placa('negro', t('Tu gimnasio', 72, 172, 112) + t('ya vende agua.', 72, 276, 112, w=936) + t('*Sumale creatina.*', 72, 380, 112, w=936), 'gondola_gym', desliza=True, sello=True, velo='linear-gradient(#0000 89%,#0b0b0c 95%)')
    b = placa('negro', t('Cuatro categorías', 72, 172, 104, w=936) + t('para arrancar', 72, 264, 104) + chip('Proteínas', 700, 470, 40, 'l') + chip('Creatinas', 700, 752, 40, 'l') + chip('Pre-entrenos', 84, 1214, 40, 'l') + chip('Magnesio y omega 3', 520, 1214, 40, 'l'), 'gondola_cerca', sello=True)
    c = chat('Así de corto', [('vos', 'MAYORISTA'), ('base', '¡Hola! ¿Qué negocio tenés<br>y en qué zona?'), ('vos', 'Un gimnasio en Olivos'), ('base', 'Te paso la lista para tu caso.')], chip(f'Mandá MAYORISTA al {WA}', 72, 1086, 43, pad='26px 28px 28px') + p('Solo mensajes. Trabajamos ENA, Star Nutrition, Gold Nutrition,<br>Optimum Nutrition y MyProtein.', 72, 1202, 27, cls='sm', lh=1.4), y0=360, sello=True)
    return [a, b, c]


# ==================== GENÉRICAS: sirven para cualquier producto, combo, comparación, público o tema de confianza
CLAIM = {'creatina': 'Con al menos 3 g por día, la creatina aumenta el rendimiento físico en series sucesivas de ejercicios cortos de alta intensidad.',
         'proteina': 'La proteína contribuye a aumentar y mantener la masa muscular.', 'magnesio': 'El magnesio contribuye a disminuir el cansancio y la fatiga.',
         'omega3': 'Mirá en la etiqueta cuánto EPA y DHA trae cada porción.', 'colageno': 'Se mezcla en agua, jugo o en tu shake.', 'preentreno': 'Se toma antes de entrenar, según la etiqueta.'}
CAPS = {'star_citratomg': 60, 'ena_citratomg': 60, 'magnesio_glicinato_gold': 60, 'ena_omega3': 60, 'gold_omega3': 30}
PISO = 'linear-gradient(#0000 85%,#C6F432 91%)'   # la barra apoya sobre un piso limpio: nada asoma por debajo
barra = lambda pz, tx, y=1112: f'<div class="ch" style="left:72px;right:72px;top:{y}px;padding:22px 30px 24px;display:flex;align-items:center;gap:26px"><div class="pz" style="font-size:82px;color:#C6F432">{pz}</div><div style="font:800 29px/1.28 M;text-transform:none;letter-spacing:0;white-space:normal">{tx}</div></div>'


def cuenta(k):
    """Slide 2 de cualquier producto: cuánto trae y cuánto te sale cada vez."""
    cat = PRODUCTOS[k][3]; po, g = Q.ETIQUETA.get(k, (None, None)); pz = Q.transfer(k); cl = p(CLAIM[cat], 72, 1254, 22, 936, 'center', 'sm') if len(CLAIM[cat]) < 72 else ''
    if cat == 'creatina':
        n = int(po * g / 5); T, S = (f'{n} tomas', 'de 5 g'); return placa('lima', t(T, 66, 166, 190, w=940) + t(S, 72, 344, 128) + barra(pesos(Q.por_gramo(k) * 5), f'cada toma. Con una por día, te dura {n} días.') + p('La dosis más usada en los estudios es de 3 a 5 g por día (ISSN).', 72, 1254, 23, 936, 'center', 'sm'), 'cuenta_creatina', velo=PISO)
    if cat == 'proteina' and po: return placa('lima', t(f'{po} batidos', 66, 166, 180, w=940) + t(f'de {g} g de proteína', 72, 338, 92, w=936) + barra(pesos(pz / po), f'cada uno. Con uno por día, te dura {po} días.') + cl, 'cuenta_whey', velo=PISO)
    if cat == 'proteina': return placa('lima', t('1 kilo', 60, 160, 260) + t('sin vueltas', 72, 398, 110) + barra(pesos(pz / 10), 'cada 100 g de polvo. La proteína por porción está en la etiqueta.') + cl, 'cuenta_whey', velo=PISO)
    if k == 'ena_citratomg': return placa('lima', t('30 días', 62, 160, 220, w=940) + t('con 2 cápsulas', 72, 366, 104, w=936) + barra(pesos(pz / po), 'por día. Cada porción trae 140 mg de magnesio elemental.') + cl, 'cuenta_magnesio', velo=PISO)
    if k in CAPS: n = CAPS[k]; return placa('lima', t(str(n), 58, 146, 300) + t('cápsulas', 72, 420, 130) + barra(pesos(pz / n), 'cada cápsula. La porción diaria está en la etiqueta.') + cl, 'cuenta_magnesio' if cat == 'magnesio' else 'cuenta_omega', velo=PISO)
    return placa('lima', t(f'{po}', 58, 146, 300) + t('porciones', 72, 420, 130, w=936) + barra(pesos(pz / po), 'cada una, según las porciones de la etiqueta.') + cl, 'cuenta_colageno', velo=PISO)


def producto(k):
    if k == 'tnt_dynamite_star': return tnt()
    nom, corto, pz, cat, cont = PRODUCTOS[k]; po = Q.ETIQUETA.get(k, (None, None))[0]; linea2 = f'{po} porciones' if po else cont
    marca_, resto = nom, ''
    a = placa('negro', precio(pz, 72, 1084) + p(f'{corto}<br>{linea2}', 0, 1150, 30, ali='right', der=72, lh=1.35), 'p_' + k, velo=VELO, pos='50% 66%')
    return [a, cuenta(k), pedilo(k, pz, pesos(Q.lista(k)), nom)]


COMBO3D = {'Combo Star': ('combo_star', 'whey_star_2lb_vainilla', 'creatina_star_300g'), 'Combo ENA': ('combo_ena', 'ena_prot_vain', 'ena_crea_neutra'), 'Combo Gold': ('combo_gold', 'creatina_gold_300g', None), '2× Creatina Star': ('combo_2x', 'creatina_star_300g', 'creatina_star_300g')}


def combo(c):
    if c['nombre'] == 'Combo ENA': return combo_ena()
    esc, a_, b_ = COMBO3D[c['nombre']]; it = '<br>+ '.join(c['items'])
    a = placa('negro', precio(c['precio'], 72, 1084) + chip(f'Ahorrás {c["ahorro"]}', 0, 1084, 36, 'b', der=72) + p(it, 0, 1174, 28, ali='right', der=72, lh=1.35), esc, velo=VELO, pos='50% 66%')
    n = lambda v, tx, x: f'<div class="p" style="left:{x}px;top:1010px;width:440px;text-align:center;color:#C6F432"><div class="pz" style="font-size:{128 if len(v) < 4 else 96}px">{v}</div><div style="font:900 34px/1.1 M;color:#fff;margin-top:12px">{tx}</div></div>'
    if c['nombre'] == '2× Creatina Star': b = placa('lima', t('120 tomas', 66, 166, 190, w=940) + t('de 5 g', 72, 344, 128) + barra(pesos(Q.num(c['precio']) / 120), 'cada toma. Dos bolsas de 300 g: una para vos, otra para el que siempre te pide.'), 'cuenta_creatina', velo=PISO)
    else:
        par = [(str(Q.ETIQUETA[a_][0]), 'batidos'), (str(Q.ETIQUETA[b_][0]), 'tomas de creatina')] if b_ else [('2 LB', 'de whey'), ('300 G', 'de creatina')]
        b = placa('lima', t('Para esto' if b_ else 'Todo esto', 72, 172, 150) + t('te alcanza' if b_ else 'por un precio', 72, 310, 150, w=936) + n(*par[0], 47) + n(*par[1], 597) + p('Porciones según las etiquetas.' if b_ else 'Gold 100% Whey 2 lb y Creatina Gold 300 g.', 72, 1262, 22, 936, 'center', 'sm'), 'combo_dura')
    return [a, b, pedilo(a_, c['precio'], pesos(Q.lista_combo(c['nombre'])), '', b_)]


def _dif(a_, b_): return pesos(abs(Q.transfer(a_) - Q.transfer(b_)))


# par → (título de la portada, título de la cuenta, nombres de las columnas, {producto: (título, para quién es)}, ojo con…)
CARA = {
    ('creatina_star_300g', 'creatina_gold_300g'): (('¿Qué cambia', 'por *{dif}?*'), 'Toma por toma', ('Star', 'Gold'), {'creatina_gold_300g': ('Elegí Gold', 'si querés gastar menos: las dos traen 60 tomas de 5 g.'), 'creatina_star_300g': ('Elegí Star', 'si la querés ultramicronizada, como dice su etiqueta.')}, ''),
    ('star_citratomg', 'ena_citratomg'): (('Dos citratos.', '*¿Cuál va?*'), 'Cápsula por cápsula', ('Star', 'ENA'), {'star_citratomg': ('Elegí Star', 'si hoy querés gastar menos: son {dif} de diferencia.'), 'ena_citratomg': ('Elegí ENA', 'si querés el dato en el frente: 140 mg de magnesio elemental por porción, para 30 días.')}, 'Ojo: compará los mg de magnesio por porción, no solo las cápsulas.'),
    ('ena_omega3', 'gold_omega3'): (('¿60 cápsulas', '*o 30?*'), 'Cápsula por cápsula', ('ENA', 'Gold'), {'ena_omega3': ('Elegí ENA', 'si querés que cada cápsula salga menos: trae el doble.'), 'gold_omega3': ('Elegí Gold', 'si preferís una sola cápsula ultra concentrada, como dice su etiqueta.')}, 'Ojo: no todas traen lo mismo. Compará EPA + DHA por porción.'),
    ('gold_creapure200', 'on_creatine'): (('¿Qué pagás', 'con *Creapure?*'), 'Toma por toma', ('Creapure', 'ON'), {'on_creatine': ('Elegí ON', 'si querés gastar menos: trae 279 g de creatina contra 200.'), 'gold_creapure200': ('Elegí Creapure', 'si querés esa materia prima: se hace en Alemania y el sello va en el envase.')}, ''),
    ('mp_whey_brownie', 'platinum1kg_vainilla'): (('¿1 kilo', '*o 2 libras?*'), 'Cada 100 gramos', ('MyProtein', 'Platinum'), {'mp_whey_brownie': ('Elegí MyProtein', 'si querés más polvo por menos plata: son 93 g más.'), 'platinum1kg_vainilla': ('Elegí Platinum', 'si querés la mezcla con isolate e hidrolizada: 25 g de proteína por porción.')}, 'Ojo: 2 libras son 907 g, no un kilo.'),
    ('gold_crea1kg', 'star_crea1kg'): (('El mismo kilo,', '*{dif} menos*'), 'Kilo contra kilo', ('Gold', 'Star'), {'gold_crea1kg': ('Elegí Gold', 'si querés gastar menos: las dos traen 200 tomas de 5 g.'), 'star_crea1kg': ('Elegí Star', 'si preferís un pote con tapa antes que una bolsa.')}, ''),
    ('ena_truemade_vainilla', 'on_gs_choc'): (('¿Pote grande', '*o de prueba?*'), 'Gramo por gramo', ('Truemade', 'ON'), {'on_gs_choc': ('Elegí ON', 'si querés probar la marca sin comprar un pote grande: son 10 batidos.'), 'ena_truemade_vainilla': ('Elegí Truemade', 'si la vas a terminar: cada batido te sale {bat_a} contra {bat_b}.')}, ''),
    ('ena_crea_neutra', 'ena_creaelec_bluelemon'): (('¿Con o sin', '*electrolitos?*'), 'Toma por toma', ('Neutra', 'Electrolitos'), {'ena_crea_neutra': ('Elegí la neutra', 'si querés creatina y nada más: trae 60 tomas contra 45.'), 'ena_creaelec_bluelemon': ('Elegí electrolitos', 'si la querés con sabor: suma 335 mg de electrolitos por porción.')}, ''),
    ('star_citratomg', 'magnesio_glicinato_gold'): (('¿Citrato', '*o glicinato?*'), 'Cápsula por cápsula', ('Citrato', 'Glicinato'), {'star_citratomg': ('Elegí citrato', 'si querés gastar menos: son {dif} de diferencia.'), 'magnesio_glicinato_gold': ('Elegí glicinato', 'si preferís el magnesio unido a glicina: mismo mineral, otra forma.')}, 'Ojo: compará los mg de magnesio por porción, no solo las cápsulas.'),
}


def metrica(k):
    """(texto, precio) de la unidad justa para comparar."""
    cat = PRODUCTOS[k][3]; po, g = Q.ETIQUETA.get(k, (None, None)); pz = Q.transfer(k)
    if cat == 'creatina': return 'Cada toma de 5 g<br>te sale', Q.por_gramo(k) * 5
    if k in CAPS: return 'Cada cápsula<br>te sale', pz / CAPS[k]
    return None, None


def comparacion(a_, b_):
    if (a_, b_) == ('ena_prot_vain', 'whey_star_2lb_vainilla'): return ena_o_star()
    T = lambda k: pesos(Q.transfer(k)); A, B = PRODUCTOS[a_], PRODUCTOS[b_]; po = lambda k: Q.ETIQUETA.get(k, (None, None))
    tx, va = metrica(a_); _, vb = metrica(b_)
    if A[3] == 'proteina':
        if po(a_)[1] and po(b_)[1]: tx, va, vb = '25 g de proteína<br>te salen', Q.por_gramo(a_) * 25, Q.por_gramo(b_) * 25
        else: gr = {'mp_whey_brownie': 1000, 'platinum1kg_vainilla': 907}; tx, va, vb = 'Cada 100 g de polvo<br>te salen', Q.transfer(a_) / gr[a_] * 100, Q.transfer(b_) / gr[b_] * 100
    d = {'dif': _dif(a_, b_)}
    if po(a_)[0] and po(b_)[0]: d.update(bat_a=pesos(Q.por_porcion(a_)), bat_b=pesos(Q.por_porcion(b_)))
    (t1, t2), tcta, cab, fin, ojo = CARA[(a_, b_)]; f = lambda x: x.format(**d); L = max(len(re.sub(r'[*]', '', f(x))) for x in (t1, t2)); fs = 150 if L < 12 else 126
    a = placa('negro', t(f(t1), 72, 172, fs, w=936) + t(f(t2), 72, 172 + round(fs * .93), fs, w=936) + chip(T(a_), 118, 1130, 66, 'b', pad='16px 22px 18px') + chip(T(b_), 632, 1130, 66, 'b', pad='16px 22px 18px') + fuente('Precios por transferencia o efectivo', 1256), f'vs_{a_}__{b_}')
    cont = lambda x: x[4].replace(' (doypack)', '').replace(' (pote)', '').replace('cápsulas', 'cáps.').replace('2 lb (907 g)', '907 g')
    filas = [('Precio', T(a_), T(b_)), ('Contenido', cont(A), cont(B))]
    if po(a_)[0] and po(b_)[0]: filas.append(('Porciones', po(a_)[0], po(b_)[0]))
    if po(a_)[1] and po(b_)[1]: filas.append(('Proteína por porción' if A[3] == 'proteina' else 'Creatina por porción', f'{po(a_)[1]} g', f'{po(b_)[1]} g'))
    filas.append((tx, pesos(va), pesos(vb))); al0 = 116 if len(filas) > 4 else 150; Y = 392; alto = Y + al0 * (len(filas) - 1) + 168
    cb = ''.join(f'<div style="font-size:{34 if len(x) < 10 else 29}px">{x.upper() if x != "ENA" else x}</div>' for x in cab)
    b = placa('hueso', t(tcta, 72, 172, 130, w=936) + f'<div class="a tab" style="left:72px;right:72px;top:{Y - 70}px;height:52px;display:grid;grid-template-columns:1fr 250px 250px;align-items:end;font:900 34px/1.1 M;text-align:center"><div></div>{cb}</div>' + tabla(filas, Y, mejor=0 if va <= vb else 1, al0=al0)
              + (p(ojo, 72, alto + 34, 36, 830, peso=900, lh=1.2) if ojo else '') + p(f'{A[0]} y {B[0]}. Datos de las etiquetas, precios por transferencia o efectivo.', 72, alto + (142 if ojo else 34), 26, 760, cls='sm', lh=1.35), 'set_hueso', desliza=True)
    uni = a_ if va <= vb else b_; orden = [uni, b_ if uni == a_ else a_]
    c = placa('lima', t('Entonces', 72, 172, 150) + ''.join(_caja(k, fin[k][0], f(fin[k][1]), 346 + i * 370, '#C6F432' if i == 0 else '#fff') for i, k in enumerate(orden)) + p(f'Las dos están en la web, link en la bio. Por transferencia<br>o efectivo: WhatsApp {WA}, solo mensajes.', 72, 1108, 31, lh=1.42, peso=800), 'set_lima')
    return [a, b, c]


def _caja(k, tit, tx, y, c):
    return (f'<div class="ch" style="left:72px;right:72px;top:{y}px;height:350px;padding:0;white-space:normal;display:flex"><div style="width:276px;background:radial-gradient(ellipse at 50% 40%,#4a4a4f,#1c1c1f);display:flex;align-items:center;justify-content:center"><img src="{FOTO(k)}" style="max-height:298px;max-width:228px"></div>'
            f'<div style="flex:1;padding:34px 34px 0 36px"><div style="font:900 {54 if len(tit) < 15 else 48}px/1 M;letter-spacing:-.035em;color:{c}">{tit}</div><div style="font:700 {37 if len(tx) < 74 else 34}px/1.3 M;text-transform:none;letter-spacing:-.01em;margin-top:18px">{tx}</div></div></div>')


# público → (renglones de la portada, mensaje de ejemplo)
B2B = {'gimnasios': (('Tu gimnasio', 'ya vende agua.', '*Sumale creatina.*'), 'Un gimnasio en Olivos'), 'boxes de crossfit': (('Tu box', 'ya vende agua.', '*Sumale creatina.*'), 'Un box en Vicente López'),
       'dietéticas': (('Ya vendés', 'frutos secos.', '*Sumá magnesio.*'), 'Una dietética en Florida'), 'tiendas': (('¿Te queda', 'un estante', '*libre?*'), 'Una tienda en San Martín'),
       'entrenadores': (('Tus alumnos', 'te preguntan', '*qué tomar.*'), 'Entreno gente en Núñez'), 'revendedores': (('¿Revendés?', 'Sumá', '*suplementos.*'), 'Vendo por Instagram, de Morón')}

B2B_ESC = {'dietéticas': 'gondola_dietetica', 'revendedores': 'caja_revende', 'entrenadores': 'piso_gym'}


def mayorista(m):
    (r1, r2, r3), ej = B2B[m['publico']]; esc = B2B_ESC.get(m['publico'], 'gondola_gym')
    a = placa('negro', t(r1, 72, 172, 112, w=936) + t(r2, 72, 276, 112, w=936) + t(r3, 72, 380, 112, w=936), esc, desliza=True, sello=True, velo='linear-gradient(#0000 89%,#0b0b0c 95%)')
    b = placa('negro', t('Cuatro categorías', 72, 172, 104, w=936) + t('para arrancar', 72, 264, 104) + chip('Proteínas', 700, 470, 40, 'l') + chip('Creatinas', 700, 752, 40, 'l') + chip('Pre-entrenos', 84, 1214, 40, 'l') + chip('Magnesio y omega 3', 520, 1214, 40, 'l'), 'gondola_cerca', sello=True)
    c = chat('Así de corto', [('vos', 'MAYORISTA'), ('base', '¡Hola! ¿Qué negocio tenés<br>y en qué zona?'), ('vos', ej), ('base', 'Te paso la lista para tu caso.')], chip(f'Mandá MAYORISTA al {WA}', 72, 1086, 43, pad='26px 28px 28px') + p('Solo mensajes. Trabajamos ENA, Star Nutrition, Gold Nutrition,<br>Optimum Nutrition y MyProtein.', 72, 1202, 27, cls='sm', lh=1.4), y0=360, sello=True)
    return [a, b, c]


MARCAS = [('ENA', 'ena_truemade_vainilla', '100% Whey, Truemade, creatina,<br>magnesio y omega 3'), ('Star Nutrition', 'tnt_dynamite_star', 'Whey, Platinum, creatina, magnesio,<br>colágeno y TNT Dynamite'),
          ('Gold Nutrition', 'gold_creapure200', 'Creatina, Creapure, glicinato<br>y omega 3'), ('Optimum Nutrition', 'on_gs_choc', '100% Whey Gold Standard<br>y creatina'), ('MyProtein', 'mp_whey_brownie', 'Impact Whey de 1 kilo')]


def que_hay():
    f = ''.join(f'<div class="tab a" style="left:72px;right:72px;top:{388 + i * 168}px;height:168px;display:flex;align-items:center;gap:34px;border-bottom:3px solid rgba(11,11,12,.14)"><div style="width:142px;height:142px;background:radial-gradient(ellipse at 50% 40%,#4a4a4f,#1c1c1f);display:flex;align-items:center;justify-content:center"><img src="{FOTO(k)}" style="max-height:122px;max-width:112px"></div>'
                f'<div style="font:900 44px/1.05 M;letter-spacing:-.035em">{m}<div style="font:700 28px/1.28 M;letter-spacing:-.005em;opacity:.75;margin-top:8px">{d}</div></div></div>' for i, (m, k, d) in enumerate(MARCAS))
    return placa('hueso', t('Qué hay<br>de cada una', 72, 172, 110) + f + p('Catálogo y precios en la web: link en la bio.', 72, 1248, 26, 936, 'center', peso=800), 'set_hueso')


def confianza(i):
    if i == 'diez-off': return diez_off()
    k = 'creatina_star_300g'
    if i == 'envios':
        return [placa('hueso', t('Llegamos a', 72, 172, 130) + t('todo el país', 72, 294, 130, w=936) + p('El envío lo paga quien compra.', 72, 1212, 36, 936, 'center', peso=900), 'envios_caja'),
                placa('lima', t('Lo que sale', 72, 172, 140) + t('el envío', 72, 302, 140) + ''.join(f'<div class="ch" style="left:72px;right:72px;top:{y}px;height:250px;padding:0 44px;display:flex;align-items:center;justify-content:space-between"><div style="font:900 50px/1.08 M;letter-spacing:-.03em">{z}</div><div class="pz" style="font-size:132px;color:#C6F432">{v}</div></div>' for z, v, y in (('CABA<br>y GBA', '$9.900', 476), ('Resto<br>del país', '$14.900', 746))) + p(f'Es fijo si comprás en la web: se suma al pagar.<br>Si pedís por WhatsApp, te pasamos el costo con<br>el pedido: {WA}, solo mensajes.', 72, 1044, 35, lh=1.42, peso=800), 'set_lima')]
    if i == 'marcas':
        return [placa('negro', t('Cinco marcas,', 72, 172, 118, w=936) + t('*un solo lugar*', 72, 282, 118, w=936) + p('ENA, Star Nutrition, Gold Nutrition,<br>Optimum Nutrition y MyProtein', 72, 1168, 34, 936, 'center', peso=800, lh=1.35), 'marcas_5'), que_hay()]
    if i == 'pedido-mensaje': return diez_off()[::-1][:1] + [diez_off()[1]]
    return [placa('negro', t('Comprás', 72, 172, 150) + t('*como quieras*', 72, 312, 150, w=936) + chip('En la web, con tarjeta', 72, 1100, 40, 'b') + chip('Por WhatsApp, 10% OFF', 72, 1184, 40, 'l'), 'solo_creatina_star', pos='50% 40%'), pedilo(k, pesos(Q.transfer(k)), pesos(Q.lista(k)), 'Ejemplo: Creatina Star 300 g'), diez_off()[2]]


# ==================== FECHAS
def navidad():
    return [placa('negro', t('Hoy comé', 72, 236, 122, ali='center').replace('left:72px', 'left:72px;width:936px') + t('tranquilo.', 72, 346, 122, ali='center').replace('left:72px', 'left:72px;width:936px') + '<div class="a" style="left:0;right:0;top:1186px;display:flex;justify-content:center"><div class="ch l" style="position:static;font-size:46px;padding:20px 28px 22px">El lunes te esperamos</div></div>', 'navidad', pos='50% 38%')]


def h_navidad():
    c = lambda x: x.replace('left:72px', 'left:72px;width:936px')
    return [placa('negro', c(t('Hoy comé', 72, 468, 128, ali='center')) + c(t('tranquilo.', 72, 584, 128, ali='center')) + '<div class="a" style="left:0;right:0;top:1500px;display:flex;justify-content:center"><div class="ch l" style="position:static;font-size:50px;padding:24px 32px 26px">El lunes te esperamos</div></div>', 'navidad', story=True, pos='50% 50%', esc=(1.09, 0, 62))]


def _centro(html, y): return f'<div class="a" style="left:0;right:0;top:{y}px;display:flex;justify-content:center">{html}</div>'


def anio_nuevo():
    return [placa('negro', t('Este año sí.', 72, 176, 146, w=936, ali='center').replace('left:72px', 'left:72px;width:936px') + _centro('<div class="ch l" style="position:static;font-size:46px;padding:20px 28px 22px">(Eso dijiste en 2026)</div>', 1172), 'anio_nuevo', velo='linear-gradient(#0000 80%,#0b0b0cc0 100%)')]


def h_anio_nuevo():
    return [placa('negro', t('Este año sí.', 72, 420, 146, w=936, ali='center').replace('left:72px', 'left:72px;width:936px') + _centro('<div class="ch l" style="position:static;font-size:50px;padding:24px 32px 26px">(Eso dijiste en 2026)</div>', 1500), 'anio_nuevo', story=True)]


# ==================== HISTORIAS (1080×1920, contenido entre y=250 e y=1650)
def h_producto(k):
    nom, corto, pz, cat, cont = PRODUCTOS[k]
    return [placa('negro', p('Producto del día', 0, 256, 30, ali='right', der=72, peso=900, col='#C6F432') + p(nom, 0, 296, 28, ali='right', der=72, peso=800) + precio(pz, 72, 1444, 118) + '<div class="ch b" style="right:72px;top:1519px;font-size:34px;padding:20px 24px 22px">Link en la bio</div>', ('p_tnt' if k == 'tnt_dynamite_star' else 'p_' + k), story=True, velo='linear-gradient(#0000 66%,#0b0b0cd0 88%)')]


def h_adelanto(post2, hora='19:30'):
    """Historia de las 18:00: avisa el posteo de la noche con su propia escena."""
    tp = post2['tipo']; from catalogo import COMPARACIONES
    if tp == 'confianza':
        fr = {'envios': 'Te lo mandamos<br>*a todo el país*', 'marcas': 'Cinco marcas,<br>*un solo lugar*', 'diez-off': 'La misma,<br>*10 % menos*', 'pedido-mensaje': 'Tu pedido en<br>*un mensaje*'}.get(post2['id'], 'Comprás<br>*como quieras*')
        return [placa('negro', t(f'Hoy {hora}', 66, 336, 168, w=940) + t(fr, 72, 498, 80, w=936) + '<div class="ch l" style="left:72px;top:1530px;font-size:44px;padding:24px 30px 26px">Miralo en el feed</div>', {'marcas': 'marcas_5'}.get(post2['id'], 'solo_creatina_star'), story=True, marco=True)]
    esc = 'p_' + post2['k'] if tp == 'destacado' else COMBO3D[COMBOS[post2['i']]['nombre']][0] if tp == 'combo' else ('vs_whey' if post2['i'] == 0 else 'vs_{}__{}'.format(*COMPARACIONES[post2['i']]))
    pie = '<div class="ch l" style="left:72px;top:1530px;font-size:44px;padding:24px 30px 26px">Miralo en el feed</div>'
    if tp == 'comparacion':
        par = COMPARACIONES[post2['i']]; tit = 'la más barata<br>no es la *más barata*' if post2['i'] == 0 else '<br>'.join(CARA[par][0]).format(dif=_dif(*par))
        return [placa('negro', t(f'Hoy {hora}', 66, 352, 172, w=940) + t(tit, 72, 522, 92, w=936) + pie, esc, story=True, marco=True)]
    return [placa('negro', t(f'Hoy {hora}', 66, 372, 172, w=940) + pie, 'p_tnt' if esc == 'p_tnt_dynamite_star' else esc, story=True, velo='linear-gradient(#0000 70%,#0b0b0cc0 88%)')]


def h_mayorista(m):
    (r1, r2, r3), _ = B2B[m['publico']]; esc = B2B_ESC.get(m['publico'], 'gondola_gym')
    return [placa('negro', t(r1, 72, 372, 118, w=936) + t(r2, 72, 482, 118, w=936) + t(r3, 72, 592, 118, w=936) + f'<div class="ch l" style="left:72px;right:72px;top:1510px;padding:26px 34px 28px;font-size:50px;text-align:center">Mandá MAYORISTA</div>' + p(f'WhatsApp {WA}, solo mensajes', 72, 1628, 32, 936, 'center', peso=800), esc, story=True, marco=True, sello=False)]


PIEZAS = dict(navidad=navidad, piel_pollo=piel_pollo, scoops=scoops, proteina_25=proteina_25, tnt=tnt, combo_ena=combo_ena, ena_o_star=ena_o_star, ranking_creatinas=ranking_creatinas, diez_off=diez_off, mayorista_gym=mayorista_gym)

if __name__ == '__main__':
    from feed import render
    sal = sys.argv[1]; os.makedirs(sal, exist_ok=True)
    for n in sys.argv[2:] or PIEZAS: render(PIEZAS[n](), f'{sal}/{n}'); print(n)
