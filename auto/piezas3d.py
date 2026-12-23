"""PLACAS DEL FEED 3D: cada función devuelve la lista de páginas (HTML) de un carrusel. Escenas: kit/estudio · composición: kit/feed.py.
Los precios y las cuentas salen siempre de catalogo.py y etiquetas.py (nunca van dibujados en la escena)."""
import os, sys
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


def pedilo(k_foto, transf, lista, nombre, alto=640, foto2=None):
    """Cierre de todo lo que se vende: los dos precios reales y cómo se pide."""
    im = f'<img src="{FOTO(k_foto)}" class="a" style="height:{alto}px;right:{46 if not foto2 else 268}px;bottom:{215 if not foto2 else 250}px;filter:drop-shadow(0 34px 34px rgba(0,0,0,.65))">'
    if foto2: im += f'<img src="{FOTO(foto2)}" class="a" style="height:{alto * .86:.0f}px;right:22px;bottom:230px;filter:drop-shadow(0 34px 34px rgba(0,0,0,.65))">'
    c = t('Dos formas<br>de pedirlo', 72, 178, 118) + im
    c += (f'<div class="ch l" style="left:72px;top:500px;padding:28px 32px 28px"><div style="font:900 30px M;letter-spacing:-.01em">Por WhatsApp</div><div class="pz" style="font-size:104px;margin:14px 0 12px">{transf}</div><div style="font:800 25px M;text-transform:none;letter-spacing:0;line-height:1.3">Transferencia o efectivo<br>{WA} · solo mensajes</div></div>')
    c += (f'<div class="ch b" style="left:72px;top:836px;padding:26px 32px 26px"><div style="font:900 30px M;letter-spacing:-.01em">En la web</div><div class="pz" style="font-size:78px;margin:12px 0 10px">{lista}</div><div style="font:800 25px M;text-transform:none;letter-spacing:0;line-height:1.3">Mercado Pago, precio de lista<br>Link en la bio</div></div>')
    c += p(f'{nombre}<br>Envíos a todo el país, a cargo de quien compra.', 72, 1128, 27, cls='sm', lh=1.4)
    return placa('negro', c, 'set_oscuro')


def chat(titulo, mensajes, pie, tema='hueso', aviso='Conversación de ejemplo', y0=460, sello=False):
    """Un pedido contado como chat (siempre rotulado como ejemplo)."""
    h = t(titulo, 72, 178, 118); y = y0
    for quien, tx in mensajes:
        n = tx.count('<br>') + 1; mio = quien == 'vos'; al = 52 * n + 52
        h += f'<div class="ch tab {"" if mio else "b"}" style="{"right" if mio else "left"}:72px;top:{y}px;font:800 38px/1.28 M;text-transform:none;letter-spacing:-.01em;padding:22px 30px 24px;{"" if mio else "box-shadow:0 10px 30px rgba(0,0,0,.10)"}">{tx}</div>'; y += al + 22
    h += p(aviso, 72, y + 6, 23, cls='sm') + pie
    return placa(tema, h, 'set_' + tema, sello=sello)


# ==================== EDUCA
def piel_pollo():
    a = placa('lima', t('¿Cuánto suma', 72, 172, 96) + ops(['+5', '+30', '+150', '+300'], 1094) + p('kcal cada 100 g de pechuga asada', 72, 1243, 27, 936, 'center', peso=900), 'pollo_portada', detras=t('la piel', 65, 258, 242) + t('del pollo?', 70, 476, 146))
    b = placa('negro', chip('Es la B', 72, 172, 34, 'l') + t('Menos de lo<br>que creías', 72, 248, 112) + t('kcal cada 100 g', 72, 1120, 70) + p('Sin piel son 165. Con piel, 197.', 72, 1204, 36), 'pollo_respuesta', desliza=True)
    c = placa('hueso', t('Lo que se duplica', 72, 172, 104, w=936) + t('[es la grasa]', 72, 268, 142, w=936) + t('3,6 g', 156, 1086, 100) + p('sin piel', 162, 1190, 34, peso=800) + t('7,8 g', 668, 1086, 100) + p('con piel', 674, 1190, 34, peso=800) + fuente('Grasa cada 100 g de pechuga asada. Fuente: USDA FoodData Central.', 1258), 'pollo_grasa')
    d = placa('lima', t('¿Quién se', 72, 172, 124) + t('comió la piel?', 72, 286, 124, w=936) + chip('Mandáselo al sospechoso', 72, 1150, 52, pad='24px 30px 26px'), 'pollo_cierre')
    return [a, b, c, d]


def scoops():
    a = placa('hueso', t('¿Cuántos scoops', 72, 172, 104, w=936) + t('trae una whey', 72, 272, 122, w=936) + ops(['10', '20', '30', '60'], 1112), 'scoops_portada', detras=t('de 2 lb?', 70, 392, 176))
    b = placa('lima', t('30.', 62, 152, 250) + t('Contalos.', 452, 266, 112, w=556) + p('907 g ÷ 30 g por porción', 72, 1190, 40, 936, 'center', peso=900), 'scoops_respuesta', desliza=True)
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
    return [a, b, pedilo('ena_prot_vain', c['precio'], pesos(Q.lista_combo('Combo ENA')), 'Combo ENA: 100% Whey 907 g + Creatina 300 g', 500, 'ena_crea_neutra')]


def tabla(filas, y, destacada=True):
    h = ''
    for i, (n, a, b) in enumerate(filas):
        ult = destacada and i == len(filas) - 1; al = 168 if ult else 100
        h += f'<div class="tab a" style="left:72px;right:72px;top:{y}px;height:{al}px;display:grid;grid-template-columns:1fr 250px 250px;align-items:center;{"background:#0B0B0C;color:#fff" if ult else "border-bottom:3px solid rgba(11,11,12,.14)"}"><div style="font:{900 if ult else 800} {34 if ult else 31}px/1.12 M;letter-spacing:-.01em;padding-left:{28 if ult else 0}px">{n}</div>'
        for j, v in enumerate((a, b)): h += f'<div class="pz" style="font-size:{62 if ult else 42}px;text-align:center;{"color:#C6F432" if ult and j == 1 else ""}">{v}</div>'
        h += '</div>'; y += al
    return h


def ena_o_star():
    a_, b_ = 'ena_prot_vain', 'whey_star_2lb_vainilla'; (pa, ga), (pb, gb) = Q.ETIQUETA[a_], Q.ETIQUETA[b_]; T = lambda k: pesos(Q.transfer(k))
    a = placa('negro', t('La más barata', 72, 172, 118, w=936) + t('no es la', 72, 280, 118) + t('*más barata*', 72, 388, 118) + chip(T(a_), 118, 1130, 66, 'b', pad='16px 22px 18px') + chip(T(b_), 632, 1130, 66, 'b', pad='16px 22px 18px') + fuente('Precios por transferencia o efectivo', 1256), 'vs_whey')
    b = placa('hueso', t('La cuenta que', 72, 172, 104) + t('casi nadie hace', 72, 268, 104, w=936) + '<div class="a tab" style="left:72px;right:72px;top:420px;display:grid;grid-template-columns:1fr 250px 250px;font:900 34px M;text-align:center"><div></div><div>ENA</div><div>STAR</div></div>'
              + tabla([('Precio', T(a_), T(b_)), ('Porciones', pa, pb), ('Proteína por porción', f'{ga} g', f'{gb} g'), ('Proteína en todo el envase', f'{pa * ga} g', f'{pb * gb} g'), ('25 g de proteína<br>te salen', pesos(Q.por_gramo(a_) * 25), pesos(Q.por_gramo(b_) * 25))], 474)
              + p('ENA 100% Whey 907 g y Star Whey Protein 2 lb. Datos de las etiquetas, precios por transferencia o efectivo.', 72, 1088, 26, 760, cls='sm', lh=1.35), 'set_hueso', desliza=True)
    caja = lambda k, tit, tx, y, c: (f'<div class="ch" style="left:72px;right:72px;top:{y}px;height:318px;padding:0;white-space:normal;display:flex"><div style="width:262px;background:radial-gradient(ellipse at 50% 40%,#4a4a4f,#1c1c1f);display:flex;align-items:center;justify-content:center"><img src="{FOTO(k)}" style="max-height:270px;max-width:215px"></div>'
            f'<div style="flex:1;padding:34px 34px 0 36px"><div style="font:900 58px/1 M;letter-spacing:-.035em;color:{c}">{tit}</div><div style="font:700 34px/1.3 M;text-transform:none;letter-spacing:-.01em;margin-top:16px">{tx}</div></div></div>')
    c = placa('lima', t('Entonces', 72, 172, 150) + caja(a_, 'Elegí ENA', f'si hoy querés gastar menos: son {pesos(Q.transfer(b_) - Q.transfer(a_))} de diferencia.', 346, '#fff') + caja(b_, 'Elegí Star', f'si querés que cada peso te compre más proteína: trae {pb * gb - pa * ga} g más.', 684, '#C6F432')
              + p(f'Las dos están en la web, link en la bio. Por transferencia<br>o efectivo: WhatsApp {WA}, solo mensajes.', 72, 1052, 31, lh=1.42, peso=800), 'set_lima')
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
    d = placa('negro', t('Misma Star:', 72, 172, 118) + t('*el pote se paga*', 72, 282, 118, w=936) + chip(pesos(V['creatina_star_300g']), 176, 1062, 84, 'l', pad='16px 22px 18px') + chip(pesos(V['pote300']), 690, 1062, 84, 'b', pad='16px 22px 18px') + p('Los mismos 300 g. En bolsa, cada toma sale menos.', 72, 1212, 35, 936, 'center', peso=800), 'pote_o_bolsa')
    return [a, b, c, d]


# ==================== CONFIANZA
def diez_off():
    k = 'creatina_star_300g'; l, tr = Q.lista(k), Q.transfer(k)
    a = placa('lima', t('Pagá menos', 72, 172, 120) + t('por lo mismo', 72, 284, 120, w=936) + p('Por transferencia o en efectivo', 72, 1212, 40, 936, 'center', peso=900), 'diez_portada')
    b = placa('negro', t('Misma creatina,', 72, 172, 112, w=936) + t('*dos precios*', 72, 276, 112)
              + f'<div class="ch b" style="left:56px;top:800px;padding:20px 26px 22px"><div style="font:900 25px M">En la web, con tarjeta</div><div class="pz" style="font-size:80px;margin-top:10px">{pesos(l)}</div></div>'
              + f'<div class="ch l" style="right:56px;top:930px;padding:22px 28px 24px"><div style="font:900 25px M">Transferencia o efectivo</div><div class="pz" style="font-size:104px;margin-top:10px">{pesos(tr)}</div></div>'
              + p(f'Te quedan <i>{pesos(l - tr)}</i> en el bolsillo', 72, 1196, 46, 936, 'center', peso=900), 'solo_creatina_star', pos='50% 56%')
    c = chat('Pedila en<br>un mensaje', [('vos', 'Hola, quiero la Creatina Star<br>de 300 g. Estoy en Olivos.<br>Pago por transferencia.'), ('base', f'¡Hola! Son {pesos(tr)}.<br>Te paso el envío a Olivos<br>y los datos para transferir.')],
             chip(WA, 72, 1070, 82, pad='22px 28px 24px') + p('Solo mensajes, no llamadas. Envíos a todo el país,<br>a cargo de quien compra.', 72, 1206, 28, peso=800, lh=1.35))
    return [a, b, c]


# ==================== MAYORISTAS (sin precios, mínimos, descuentos, stock ni plazos)
def mayorista_gym():
    a = placa('negro', t('Tu gimnasio', 72, 172, 112) + t('ya vende agua.', 72, 276, 112, w=936) + t('*Sumale creatina.*', 72, 380, 112, w=936), 'gondola_gym', desliza=True, sello=True)
    b = placa('negro', t('Cuatro categorías<br>para arrancar', 72, 168, 88) + chip('Proteínas', 700, 470, 40, 'l') + chip('Creatinas', 700, 752, 40, 'l') + chip('Pre-entrenos', 84, 1214, 40, 'l') + chip('Magnesio y omega 3', 520, 1214, 40, 'l'), 'gondola_cerca', sello=True)
    c = chat('Así de corto', [('vos', 'MAYORISTA'), ('base', '¡Hola! ¿Qué negocio tenés<br>y en qué zona?'), ('vos', 'Un gimnasio en Olivos'), ('base', 'Te paso la lista para tu caso.')], chip(f'Mandá MAYORISTA al {WA}', 72, 1086, 43, pad='26px 28px 28px') + p('Solo mensajes. Trabajamos ENA, Star Nutrition, Gold Nutrition,<br>Optimum Nutrition y MyProtein.', 72, 1202, 27, cls='sm', lh=1.4), y0=360, sello=True)
    return [a, b, c]


PIEZAS = dict(piel_pollo=piel_pollo, scoops=scoops, proteina_25=proteina_25, tnt=tnt, combo_ena=combo_ena, ena_o_star=ena_o_star, ranking_creatinas=ranking_creatinas, diez_off=diez_off, mayorista_gym=mayorista_gym)

if __name__ == '__main__':
    from feed import render
    sal = sys.argv[1]; os.makedirs(sal, exist_ok=True)
    for n in sys.argv[2:] or PIEZAS: render(PIEZAS[n](), f'{sal}/{n}'); print(n)
