"""BASE EDUCA en 3D, segunda tanda (24/12/2026): una función por tema de banco.py. Escenas: kit/estudio/escenas_educa.py.
Estructura: portada (pregunta sin adelantar la respuesta) → respuesta a la vista → el dato que vale la pena mandar → cierre.
Los títulos se achican solos hasta entrar (tit); las opciones van en el mismo orden que en banco.py, porque el texto del posteo dice «La C».
Regla: todo dato con fuente oficial, y la fuente escrita en la placa donde está el dato."""
import os, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, 'kit')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import ImageFont  # noqa: E402
from feed import placa, t, p, ops, chip, LEGAL  # noqa: E402,F401
from banco import TEMAS  # noqa: E402
TEMA = {x['id']: x for x in TEMAS}
_F = ImageFont.truetype(f'{RAIZ}/videos/fonts/Montserrat-900.ttf', 200)


def ancho(txt):
    """Ancho de una línea de título en em (mayúsculas, interletrado -0,035)."""
    s = txt.replace('*', '').replace('[', '').replace(']', '').upper(); return _F.getlength(s) / 200 - .035 * len(s) + (.36 if '[' in txt else 0)


def tit(y, *lineas, w=936, x=72, max_=150, junto=.90, col=None, ali='left', der=None):
    """Título de varias líneas: cada una lo más grande posible sin pasarse de w. Una línea puede ser (texto, tamaño máximo)."""
    h = ''
    for l in lineas:
        tx, m = l if isinstance(l, tuple) else (l, max_); fs = int(min(m, w / ancho(tx))); caja = '[' in tx; h += t(tx, x, y, fs, der=der, ali=ali, col=col); y += fs * (junto + (.12 if caja else 0))
    return h


def fuente(txt, y=1262): return p('Fuente: ' + txt, 72, y, 21, 936, 'center', 'sm', peso=700)


def pie(txt, y=1130, fs=34, w=936, ali='left', x=72): return p(txt, x, y, fs, w, ali, lh=1.30, peso=800)


def rot(txt, cx, y, fs=34, w=420, det=None, cls='', dfs=None, col=None):
    """Rótulo centrado en cx: dato grande y aclaración abajo."""
    h = f'<div class="p {cls}" style="left:{cx - w / 2}px;top:{y}px;width:{w}px;text-align:center;font-size:{fs}px;font-weight:900;line-height:1.05;letter-spacing:-.02em{f";color:{col}" if col else ""}">{txt}'
    return h + (f'<div style="font-size:{dfs or max(24, int(fs * .52))}px;font-weight:800;letter-spacing:-.01em;line-height:1.2;margin-top:8px;opacity:.86">{det}</div>' if det else '') + '</div>'


def portada(id_):
    """La portada sale de la ficha P (también la usa la historia de las 11:00)."""
    f = P[id_]; y = f.get('y', 172); ti = tit(y, *f['tit'], max_=f.get('max', 150)); yo = f.get('y_ops', 1104)
    c = ops(f['ops'], yo) + (p(f['det'], 72, yo + 148, 27, 936, 'center', peso=900) if f.get('det') else '') + f.get('extra', '')
    return placa(f['set'], c, f['esc'], detras=ti) if f.get('atras', True) else placa(f['set'], ti + c, f['esc'])


def cierre(id_, set_, esc, *lineas, y=172, max_=108, extra='', chip_=None):
    """Última placa: a quién mandárselo + la pregunta para comentar."""
    q = chip_ or TEMA[id_]['pregunta_final']; fs = min(46, int(880 / (ancho(q) + .1))); cl = 'l' if set_ == 'negro' else ''
    return placa(set_, tit(y, *lineas, max_=max_) + chip(q, 72, 1146, fs, cl, pad='24px 28px 26px') + extra, esc)


BIRRA = p('Beber con moderación. Prohibida su venta a menores de 18 años.', 72, 1258, 21, 936, 'center', 'sm', peso=800)

def _abcd(y1, y2): return ''.join(chip(q, x, y, 34, 'l', pad='10px 16px 12px') for q, x, y in (('A', 72, y1), ('B', 562, y1), ('C', 72, y2), ('D', 562, y2)))


# ==================== PORTADAS (hist = lo que cambia en la historia, que es más alta)
P = {
    'actividad-semana': dict(set='lima', esc='mov_portada', tit=['¿Cuánto hay que', ('moverse', 180), ('por semana?', 126)], ops=['30', '60', '150 a 300', '600'], det='minutos de actividad por semana'),
    'fuerza-semana': dict(set='hueso', esc='fza_portada', tit=['¿Cuántos días', ('de fuerza', 176), ('por semana?', 120)], ops=['0', '1', '2 o más', '7'], det='días por semana, según la OMS'),
    'frutas-dia': dict(set='hueso', esc='fru_portada', tit=[('¿Cuánta fruta', 120), ('y verdura', 170), 'por día?'], ops=['100 g', '200 g', '400 g', '1 kg'], det='por día, según la OMS'),
    'proteina-porcion': dict(set='lima', esc='por_portada', tit=['¿Cuánta', ('proteína', 220), 'por comida?'], ops=['5 g', '10 g', '20 a 40 g', '100 g']),
    'lentejas': dict(set='hueso', esc='len_portada', tit=['¿Cuánta proteína', 'tienen las', ('lentejas?', 230)], ops=['2 g', '9 g', '25 g', '40 g'], det='cada 100 g, ya cocidas'),
    'agua-dia': dict(set='lima', esc='agua_portada', tit=[('¿Cuánta agua', 150), 'por día?'], ops=['1 L', '2,5 L', '5 L', '8 L'], det='agua total por día, hombres adultos', atras=False),
    'azucar-dia': dict(set='lima', esc='azu_portada', tit=['¿Cuál es el tope', ('de azúcar', 200), 'por día?'], ops=['10 g', '50 g', '100 g', '150 g']),
    'sal-dia': dict(set='negro', esc='sal_portada', tit=['¿Cuál es el tope', ('de sal por día?', 150)], ops=['5 g', '10 g', '15 g', '20 g']),
    'kcal-alcohol': dict(set='negro', esc='alc_portada', tit=['¿Cuántas kcal tiene', ('1 g de alcohol?', 150)], ops=['0', '4', '7', '9'], extra=BIRRA, hist=p('Beber con moderación. Prohibida su venta a menores de 18 años.', 72, 1542, 24, 936, 'center', 'sm', peso=800)),
    'kcal-grasa': dict(set='lima', esc='gra_portada', tit=['¿Cuántas kcal', 'tiene 1 gramo', ('de grasa?', 220)], ops=['4', '7', '9', '12']),
    'aceite-cucharada': dict(set='hueso', esc='ace_portada', tit=['¿Cuánto suma', ('una cucharada', 150), ('de aceite?', 120)], ops=['20', '60', '120', '300'], det='kcal, una cucharada sopera'),
    'banana-carbos': dict(set='negro', esc='ban_portada', tit=['¿Cuántos carbos', 'tiene una', ('banana?', 240)], ops=['5 g', '15 g', '27 g', '60 g'], det='una banana mediana'),
    'papa-batata': dict(set='lima', esc='pap_portada', tit=[('¿Papa o batata?', 120), 'Cuál tiene', 'menos calorías'], ops=['Papa', 'Batata', 'Casi igual', 'Ni idea'], atras=False),
    'pan-integral': dict(set='lima', esc='pan_portada', tit=['¿El integral tiene', ('menos', 230), ('calorías?', 180)], ops=['Mucho menos', 'Casi igual', 'Más', 'Ni idea'], atras=False),
    'fibra-dia': dict(set='lima', esc='fib_portada', tit=[('¿Cuánta fibra', 150), ('por día?', 190)], ops=['5 g', '10 g', '25 g', '80 g']),
    'musculo-grasa': dict(set='lima', esc='mus_portada', tit=['¿1 kilo de músculo', 'pesa más que', ('1 kilo de grasa?', 130)], ops=['Verdad', 'Mito'], atras=False),
    'carga-creatina': dict(set='lima', esc='car_portada', tit=['¿Hay que hacer', ('carga', 220), ('de creatina?', 110)], ops=['Sí, siempre', 'No hace falta']),
    'creatina-descanso': dict(set='hueso', esc='des_portada', tit=['¿Creatina los días', ('que no entrenás?', 130)], ops=['Sí, igual', 'No, para qué'], atras=False),
    'monohidrato': dict(set='hueso', esc='mono_portada', tit=['¿Cuál es la creatina', ('más estudiada?', 150)], ops=['Monohidrato', 'HCL', 'Etil éster', 'Alcalina']),
    'creatina-con-que': dict(set='lima', esc='con_portada', tit=['¿La creatina va', ('solo con agua?', 150)], ops=['Verdad', 'Mito'], atras=False),
    'creatina-anabolico': dict(set='hueso', esc='ana_portada', tit=['¿La creatina es', ('un anabólico?', 150)], ops=['Culpable', 'Inocente'], atras=False),
    'creatina-comida': dict(set='lima', esc='com_portada', tit=['¿Dónde hay', ('creatina?', 200)], ops=['Carnes', 'Frutas', 'Verduras', 'Arroz'], atras=False),
    'whey-hombres': dict(set='lima', esc='hom_portada', tit=['¿La proteína es', ('solo para hombres?', 130)], ops=['Verdad', 'Mito']),
    'pescado-graso': dict(set='hueso', esc='pes_portada', tit=['¿Cuál es un', ('pescado graso?', 160)], ops=['Caballa', 'Merluza', 'Lenguado', 'Bacalao'], atras=False,
                          extra=_abcd(424, 730), hist=_abcd(724, 1030)),
    'magnesio-para-que': dict(set='lima', esc='mag_portada', tit=['¿Para qué sirve', ('el magnesio?', 160)], ops=['Músculos', 'Vista', 'Pelo', 'Uñas']),
    'bebida-vegetal': dict(set='hueso', esc='veg_portada', tit=['¿Cuál tiene', ('más proteína?', 150)], ops=['Soja', 'Coco', 'Avena', 'Arroz'], atras=False),
    'atun': dict(set='hueso', esc='atu_portada', tit=['¿Cuánta proteína', 'tiene el', ('atún?', 260)], ops=['5 g', '10 g', '20 a 25 g', '50 g'], det='cada 100 g, al natural y escurrido'),
    'deshidratacion': dict(set='lima', esc='hid_portada', tit=['¿Cuánta agua', 'podés perder antes', ('de rendir menos?', 150)], ops=['2 %', '10 %', '20 %', '30 %'], det='de tu peso corporal, en sudor'),
    'sueno': dict(set='negro', esc='sue_portada', tit=['¿Cuántas horas', ('hay que dormir?', 130)], ops=['5', '6', '7 o más', '12'], det='por noche, adultos', atras=False),
    'proteina-engorda': dict(set='hueso', esc='eng_portada', tit=['¿La proteína', ('engorda?', 200)], ops=['Verdad', 'Mito']),
}


# ==================== LOS CARRUSELES
def actividad_semana():
    b = placa('hueso', chip('Es la C', 72, 164, 34) + tit(246, ('150 a 300', 190), ('minutos por semana', 110)) + tit(946, ('30 minutos, 5 días:', 76), ('[ya son 150]', 110)) + pie('Caminar rápido también cuenta. Si es intensa, alcanza con 75.', 1172, 28) + fuente('OMS, guías de actividad física (2020).'), 'mov_cinco')
    c = placa('negro', tit(172, ('Tu semana tiene', 110), ('*168 horas*', 170)) + chip('Te piden 2 y media', 72, 1158, 64, 'l', pad='20px 28px 24px'), 'mov_168')
    return [portada('actividad-semana'), b, c, cierre('actividad-semana', 'lima', 'c_mandar_creatina', 'Mandáselo al que', 'dice que no', 'tiene tiempo')]


def fuerza_semana():
    b = placa('lima', chip('Es la C', 72, 164, 34) + tit(246, ('2 días', 210), ('o más', 170)) + pie('Trabajando los grandes grupos musculares: piernas, espalda, pecho, hombros y brazos.', 1080) + fuente('OMS, guías de actividad física (2020).'), 'fza_semana', desliza=False)
    c = placa('negro', tit(172, ('Con lo que', 170), ('*tengas*', 230)) + ''.join(rot(a, x, 1010, 40, 300) for a, x in (('Pesas', 206), ('Bandas', 540), ('Tu propio peso', 866))) + pie('Va además del cardio: no lo reemplaza.', 1130, 34, ali='center') + fuente('OMS, guías de actividad física (2020).'), 'fza_conque')
    return [portada('fuerza-semana'), b, c, cierre('fuerza-semana', 'hueso', 'c_mandar_prote', 'Mandáselo al', 'que solo', 'hace cardio')]


def frutas_dia():
    b = placa('negro', chip('Es la C', 72, 164, 34, 'l') + tit(246, ('400 gramos', 170), ('como mínimo', 150)) + pie('Por día, entre frutas y verduras. Congeladas también valen.', 1120, 34, ali='center') + fuente('OMS, alimentación sana. Congeladas: NHS (Reino Unido).'), 'fru_balanza')
    c = placa('lima', tit(172, ('Son 5 porciones', 130), ('de 80 gramos', 130)) + pie('1 manzana, 1 naranja, 1 tomate, 1 banana y 2 ramas de brócoli. Listo el día.', 1130, 34) + fuente('OMS, alimentación sana. Porciones: NHS (Reino Unido).'), 'fru_cinco')
    d = placa('hueso', tit(172, ('La papa', 230), ('no cuenta', 200)) + pie('La batata y la mandioca, tampoco: son almidón, van con el pan y el arroz.', 1140, 34) + fuente('OMS, alimentación sana.'), 'fru_papa')
    return [portada('frutas-dia'), b, c, d, cierre('frutas-dia', 'negro', 'c_guardar_shaker', 'Guardalo para', ('la verdulería', 150), chip_='¿Llegás a las 5 porciones?')]


def proteina_porcion():
    b = placa('negro', chip('Es la C', 72, 164, 34, 'l') + tit(246, ('20 a 40 g', 200), ('por comida, si entrenás', 90)) + rot('20 g', 264, 930, 92, 440, '65 g de pechuga cocida', dfs=31) + rot('40 g', 815, 930, 92, 440, '130 g de pechuga cocida', dfs=31) + pie('Es la referencia general para quienes entrenan.', 1140, 32, ali='center') + fuente('ISSN, posición sobre proteína (2017). Pechuga: USDA FoodData Central.'), 'por_pechugas')
    c = placa('hueso', tit(172, ('Repartila', 146), ('en el día', 146)) + pie('Cada 3 o 4 horas. En cada comida, 0,25 g por kilo de peso: con 80 kg son 20 g.', 1120) + fuente('ISSN, posición sobre proteína (2017).'), 'por_reparto')
    return [portada('proteina-porcion'), b, c, cierre('proteina-porcion', 'lima', 'c_mandar_creatina', 'Mandáselo al que', 'la come toda', 'a la noche')]


def lentejas():
    b = placa('negro', chip('Es la B', 72, 164, 34, 'l') + tit(246, ('Los 25 que viste', 120), ('eran en crudo', 130)) + pie('Cada 100 g ya cocidas son 9 g de proteína, casi 8 g de fibra y 116 kcal.', 1130) + fuente('USDA FoodData Central.'), 'len_nueve')
    c = placa('lima', tit(172, ('El truco', 180), ('es el agua', 150)) + rot('100 g', 222, 972, 74, 360, 'secas', dfs=32) + rot('270 g', 748, 972, 74, 420, 'las mismas, cocidas', dfs=32) + chip('Misma proteína: unos 25 g', 72, 1134, 50, pad='20px 26px 22px') + fuente('USDA FoodData Central. Rinde aproximado.'), 'len_agua')
    return [portada('lentejas'), b, c, cierre('lentejas', 'hueso', 'c_comentar', 'Mandáselo al', 'que hace guiso', 'los domingos')]


def agua_dia():
    b = placa('negro', chip('Es la B', 72, 164, 34, 'l') + tit(246, ('10 vasos ellos,', 130), ('8 vasos ellas', 130)) + rot('Hombres: 2,5 L', 330, 742, 40, 520) + rot('Mujeres: 2 L', 304, 1040, 40, 460) + pie('Vasos de 250 ml. Cuenta toda el agua del día, también la de la comida.', 1130, 32) + fuente('EFSA, valores de referencia para el agua (2010).'), 'agua_vasos')
    c = placa('lima', tit(172, ('2 o 3 de esos', 140), ('[los comés]', 170)) + pie('Entre el 20 y el 30 % del agua del día llega con los alimentos.', 1130) + fuente('EFSA, valores de referencia para el agua (2010).'), 'agua_comida')
    return [portada('agua-dia'), b, c, cierre('agua-dia', 'hueso', 'c_cactus', ('No sos', 190), ('un cactus', 190))]


def azucar_dia():
    b = placa('negro', chip('Es la B', 72, 164, 34, 'l') + tit(246, ('50 gramos', 170), ('12 terrones y medio', 100)) + pie('En una dieta de 2000 kcal. Si podés bajar a 25 g, mejor todavía.', 1130) + fuente('OMS, alimentación sana. Terrones de 4 g.'), 'azu_terrones')
    c = placa('hueso', tit(172, ('Una sola lata', 130), ('se lleva 10', 150)) + pie('Una gaseosa común trae hasta 40 g de azúcar.', 1140, 36, ali='center') + fuente('OMS (2015). Cada terrón: 4 g.'), 'azu_lata')
    d = placa('lima', tit(172, ('El jugo cuenta.', 135), ('La naranja, no.', 135)) + rot('Suma', 271, 1040, 60, 360) + rot('No suma', 809, 1040, 60, 360) + pie('El tope es para azúcares libres: el que agregás, la miel y los jugos. El de la fruta entera no entra.', 1130, 30) + fuente('OMS, alimentación sana.'), 'azu_jugo')
    return [portada('azucar-dia'), b, c, d, cierre('azucar-dia', 'negro', 'c_mandar_pre', 'Mandáselo al', ('que endulza todo', 130))]


def sal_dia():
    b = placa('lima', chip('Es la A', 72, 164, 34) + tit(246, ('Menos de 5 g', 150), ('[una cucharadita]', 120)) + pie('Es el total del día para un adulto: la que agregás y la que ya viene en la comida.', 1120) + fuente('OMS, reducción de la ingesta de sodio.'), 'sal_cucharadita')
    c = placa('hueso', tit(172, ('3 de cada 4 g', 150), ('no salen del salero', 110)) + pie('En muchos países, tres cuartos del sodio llega en procesados: pan, quesos, fiambres y salsas.', 1130) + fuente('OPS/OMS, Semana de Sensibilización sobre la Sal (2025).'), 'sal_inocente')
    return [portada('sal-dia'), b, c, cierre('sal-dia', 'lima', 'c_mandar_creatina', 'Mandáselo al', 'que le pone', 'sal a todo', chip_='¿Le ponés sal antes de probar?')]


def kcal_alcohol():
    b = placa('hueso', chip('Es la C', 72, 164, 34) + tit(246, ('7 kcal por gramo', 120), ('casi como la grasa', 110)) + pie('Y eso es solo el alcohol: si lleva gaseosa o jugo, se suma aparte.', 1130, 34) + BIRRA, 'alc_siete')
    c = placa('lima', tit(172, ('Lo que aporta', 116), ('cada gramo', 130)) + ''.join(rot(n, x, 1022, 80, 230, d, dfs=26) for n, d, x in (('4', 'Proteína', 180), ('4', 'Carbos', 420), ('7', 'Alcohol', 660), ('9', 'Grasa', 900))) + p('kcal por gramo. Fuente: FAO, factores de Atwater.', 72, 1220, 21, 936, 'center', 'sm') + BIRRA, 'torres_alcohol')
    return [portada('kcal-alcohol'), b, c, cierre('kcal-alcohol', 'negro', 'c_mandar_pre', 'Mandáselo al que', 'no cuenta', 'la birra', chip_='¿Contabas lo que tomás?', extra=BIRRA)]


def kcal_grasa():
    b = placa('negro', chip('Es la C: 9 kcal por gramo', 72, 164, 34, 'l') + tit(246, ('Más del doble', 150), ('que la proteína', 130)) + pie('Por eso el aceite, la manteca o las nueces suman tanto en poca cantidad. No es malo: es energía concentrada.', 1130, 32) + fuente('FAO, factores de Atwater.'), 'gra_nueve')
    c = placa('lima', tit(172, ('Mismo gramo,', 122), ('distinta energía', 112)) + ''.join(rot(n, x, 1022, 90, 280, d, dfs=30) for n, d, x in (('4', 'Proteína', 222), ('4', 'Carbohidratos', 540), ('9', 'Grasa', 858))) + p('kcal por gramo. Fuente: FAO, factores de Atwater.', 72, 1262, 21, 936, 'center', 'sm'), 'torres_grasa')
    return [portada('kcal-grasa'), b, c, cierre('kcal-grasa', 'hueso', 'c_mandar_prote', 'Mandáselo al', 'que cuenta', 'calorías')]


def aceite_cucharada():
    b = placa('lima', chip('Es la C', 72, 164, 34) + tit(246, ('Más que', 170), ('una banana', 170)) + rot('≈ 120 kcal', 260, 980, 66, 440, 'cucharada sopera, 13,5 g', dfs=28) + rot('≈ 105 kcal', 820, 980, 66, 440, 'banana mediana, 118 g', dfs=28) + pie('No es malo: tiene mucha energía en poco lugar.', 1150, 34, ali='center') + fuente('USDA FoodData Central.'), 'ace_banana')
    c = placa('hueso', tit(172, ('A ojo es fácil', 140), ('servirte el doble', 120)) + pie('Dos cucharadas ya son 240 kcal. Si estás contando, usá la cuchara y no la botella.', 1130) + fuente('USDA FoodData Central.'), 'ace_ojo')
    return [portada('aceite-cucharada'), b, c, cierre('aceite-cucharada', 'lima', 'c_mandar_creatina', 'Mandáselo al que', 'lo sirve', 'sin mirar')]


def banana_carbos():
    b = placa('hueso', chip('Es la C', 72, 164, 34) + tit(246, ('Y 105 kcal', 160), ('en una mediana', 120)) + pie('Práctica antes de entrenar: se lleva en la mochila y no hay que cocinar nada.', 1130) + fuente('USDA FoodData Central (118 g, sin cáscara).'), 'ban_27')
    c = placa('negro', tit(172, ('El tamaño', 150), ('sí importa', 150)) + ''.join(p(f'<b style="font-size:66px;letter-spacing:-.03em">{g} g</b><br>{n}, {m} g', 764, y, 29, lh=1.15, peso=800) for g, n, m, y in ((31, 'grande', 136, 540), (27, 'mediana', 118, 752), (23, 'chica', 101, 958))) + pie('Gramos de carbohidratos en cada una, sin cáscara.', 1160, 32, ali='center') + fuente('USDA FoodData Central.'), 'ban_tamanos')
    return [portada('banana-carbos'), b, c, cierre('banana-carbos', 'lima', 'c_mandar_creatina', 'Mandáselo al', 'que la come', 'antes de entrenar')]


def papa_batata():
    b = placa('hueso', chip('Es la C', 72, 164, 34) + tit(246, ('Casi igual', 190)) + rot('86 kcal', 236, 912, 62, 360) + rot('76 kcal', 846, 880, 62, 360) + pie('Cada 100 g, hervidas y sin cáscara.', 1184, 34, ali='center') + fuente('USDA FoodData Central.'), 'pap_balanza')
    c = placa('negro', tit(172, ('Lo que cambia', 124), ('es *cómo la hacés*', 110)) + rot('86 kcal', 276, 1030, 74, 420, 'hervida', dfs=34) + rot('312 kcal', 820, 1030, 74, 420, 'frita', dfs=34) + p('Cada 100 g de papa. Fuente: USDA FoodData Central.', 72, 1262, 21, 936, 'center', 'sm'), 'pap_fritas')
    return [portada('papa-batata'), b, c, cierre('papa-batata', 'lima', 'c_mandar_creatina', 'Mandáselo al que', 'cambió la papa', 'por batata')]


def pan_integral():
    b = placa('negro', chip('Es la B', 72, 164, 34, 'l') + tit(246, ('Casi igual', 190)) + rot('265', 287, 846, 100, 330, 'kcal, blanco', dfs=32, col='#0B0B0C') + rot('250', 793, 860, 100, 330, 'kcal, integral', dfs=32, col='#0B0B0C') + pie('Cada 100 g de pan.', 1160, 36, ali='center') + fuente('USDA FoodData Central.'), 'pan_kcal')
    c = placa('hueso', tit(172, ('La diferencia', 140), ('está en la fibra', 120)) + rot('2,4 g', 196, 1000, 80, 300, 'blanco', dfs=34) + rot('6 g', 728, 1000, 80, 400, 'integral', dfs=34) + pie('Cada espiga es 1 g de fibra cada 100 g de pan.', 1168, 32, ali='center') + fuente('USDA FoodData Central.'), 'pan_fibra')
    d = cierre('pan-integral', 'lima', 'c_guardar_magnesio', 'Que la harina', ('integral esté', 112), ('primera', 124), chip_='Guardalo para el súper', extra=p('En la lista de ingredientes, el primero es el que más tiene.', 72, 1252, 26, 936, 'center', peso=800))
    return [portada('pan-integral'), b, c, d]


def fibra_dia():
    n = lambda tx, d, x, y: f'<div class="p" style="left:{x - 220}px;top:{y}px;width:440px;text-align:center;color:#fff"><div style="font-weight:900;font-size:64px;letter-spacing:-.03em;color:#C6F432;line-height:1">{tx}</div><div style="font-weight:800;font-size:27px;line-height:1.2;margin-top:8px">{d}</div></div>'
    b = placa('negro', chip('Es la C', 72, 164, 34, 'l') + tit(246, ('Así llegás a 25 g', 120)) + n('16 g', '200 g de lentejas cocidas', 295, 706) + n('4,4 g', '1 manzana con cáscara', 785, 706) + n('3,1 g', '1 banana', 295, 1070) + n('2 g', '1 rodaja de pan integral', 785, 1070) + p('Meta: EFSA (2010), adultos. Fibra: USDA FoodData Central. Valores aproximados.', 72, 1266, 20, 936, 'center', 'sm'), 'fib_dia')
    return [portada('fibra-dia'), b, cierre('fibra-dia', 'hueso', 'c_mandar_prote', 'Mandáselo al', 'que no come', 'verdura')]


def musculo_grasa():
    b = placa('negro', chip('Mito', 72, 164, 34, 'l') + tit(240, ('Un kilo', 150), ('es un kilo', 140)) + pie('Lo que cambia es cuánto lugar ocupa cada uno.', 1190, 36, ali='center'), 'mus_balanza')
    c = placa('hueso', tit(172, ('La grasa ocupa', 124), ('18 % más', 176)) + rot('943 ml', 279, 1004, 66, 400, '1 kg de músculo', dfs=30) + rot('1.111 ml', 793, 1004, 66, 400, '1 kg de grasa', dfs=30) + pie('Están a escala. La diferencia real es menor que la de las fotos que circulan.', 1136, 32) + p('Cuenta con densidades de 1,06 g/ml (músculo) y 0,9 g/ml (grasa).', 72, 1262, 21, 936, 'center', 'sm'), 'mus_volumen')
    return [portada('musculo-grasa'), b, c, cierre('musculo-grasa', 'lima', 'c_mandar_creatina', 'Mandáselo al que', 'vive arriba', 'de la balanza')]


def carga_creatina():
    b = placa('negro', chip('Mito', 72, 164, 34, 'l') + tit(246, ('No hace falta:', 150), ('con una alcanza', 120)) + pie('Con 3 a 5 g por día, todos los días, las reservas del músculo se llenan igual: tarda unas 4 semanas.', 1110) + fuente('ISSN, posición sobre creatina (2017).'), 'car_una')
    c = placa('lima', tit(172, ('28 tomas,', 140), ('por dos caminos', 104)) + rot('Sin carga', 286, 1130, 42, 440, '1 por día, 4 semanas', dfs=30) + rot('Con carga', 794, 1130, 42, 440, '4 por día, 1 semana', dfs=30) + fuente('ISSN (2017). Tomas de 5 g; la carga se hace de 5 a 7 días.', 1262), 'car_28')
    return [portada('carga-creatina'), b, c, cierre('carga-creatina', 'hueso', 'c_mandar_prote', 'Mandáselo al', 'que arranca', 'con creatina')]


def creatina_descanso():
    b = placa('negro', chip('Verdad', 72, 164, 34, 'l') + tit(246, ('Todos los días,', 130), ('entrenes o no', 130)) + pie('Lo que suma es mantener llenas las reservas del músculo. Eso se logra con constancia.', 1140) + fuente('ISSN, posición sobre creatina (2017).'), 'des_semana')
    c = placa('lima', tit(172, ('¿A qué hora?', 150), ('A la que quieras', 125)) + pie('Lo clave es no saltearla: atala a algo que ya hacés todos los días, como el mate o el cepillo de dientes.', 1130, 32) + fuente('ISSN, posición sobre creatina (2017).'), 'des_hora')
    return [portada('creatina-descanso'), b, c, cierre('creatina-descanso', 'negro', 'c_mandar_pre', 'Mandáselo al', 'que la toma solo', 'cuando entrena')]


def monohidrato():
    b = placa('lima', chip('Es la A', 72, 164, 34) + tit(246, ('Monohidrato', 150), ('y por lejos', 130)) + p('HCL, etil éster y alcalina', 566, 830, 30, 442, 'center', peso=900) + pie('La mayor parte de los estudios sobre creatina se hizo con monohidrato.', 1140) + fuente('ISSN, posición sobre creatina (2017). Las pilas son ilustrativas.'), 'mono_pilas')
    c = placa('negro', tit(172, ('Que el envase', 130), ('*lo diga*', 170)) + pie('Buscá «creatina monohidrato» o «creatine monohydrate». Y 3 a 5 g por día, todos los días.', 1130) + fuente('ISSN, posición sobre creatina (2017).'), 'mono_etiqueta')
    return [portada('monohidrato'), b, c, cierre('monohidrato', 'lima', 'c_guardar_magnesio', 'Guardalo antes', ('de comprar', 150))]


def creatina_con_que():
    b = placa('negro', chip('Mito', 72, 164, 34, 'l') + tit(246, ('Con lo que', 140), ('*quieras*', 160)) + ''.join(rot(a, x, 1034, 36, 240) for a, x in (('Agua', 168), ('Jugo', 416), ('Leche', 664), ('Batido', 912))) + pie('Lo que importa es tomarla todos los días: 3 a 5 g.', 1130, 36, ali='center') + fuente('ISSN, posición sobre creatina (2017).'), 'con_vasos')
    return [portada('creatina-con-que'), b, cierre('creatina-con-que', 'hueso', 'c_mandar_prote', 'Mandáselo a', 'tu compañero', 'de gym')]


def creatina_anabolico():
    b = placa('lima', chip('Mito', 72, 164, 34) + tit(246, ('Inocente', 210)) + pie('No es una hormona ni un anabólico. Tu cuerpo la fabrica en los riñones y el hígado.', 1150) + fuente('Antonio y col., JISSN (2021).'), 'ana_inocente')
    c = placa('negro', tit(172, ('Y las pruebas', 140), ('están en tu heladera', 100)) + pie('La creatina también está en las carnes y los pescados que comés siempre.', 1130) + fuente('ISSN, posición sobre creatina (2017).'), 'ana_pruebas')
    return [portada('creatina-anabolico'), b, c, cierre('creatina-anabolico', 'lima', 'c_mandar_creatina', 'Mandáselo', 'al que todavía', 'lo cree')]


def creatina_comida():
    b = placa('negro', chip('Es la A', 72, 164, 34, 'l') + tit(246, ('En las carnes', 150), ('y los pescados', 130)) + pie('Entre 1 y 2 g cada 450 g de carne cruda. Al cocinarla, una parte se pierde.', 1130) + fuente('ISSN, posición sobre creatina (2017).'), 'com_bife')
    c = placa('hueso', tit(172, ('Para sumar 5 g', 130), ('necesitás esto', 130)) + rot('+1 kg', 350, 1042, 76, 460, 'de carne cruda, por día', dfs=30) + rot('1 medida', 846, 1052, 62, 360, 'de creatina', dfs=30) + p('Cuenta: hasta 2 g cada 450 g de carne cruda. Fuente: ISSN (2017).', 72, 1262, 21, 936, 'center', 'sm'), 'com_5g')
    return [portada('creatina-comida'), b, c, cierre('creatina-comida', 'negro', 'c_mandar_pre', 'Mandáselo', ('al carnívoro', 150), 'del grupo')]


def whey_hombres():
    b = placa('hueso', chip('Mito', 72, 164, 34) + tit(246, ('La proteína', 150), ('no tiene género', 120)) + pie('Es el mismo nutriente para cualquiera: contribuye a aumentar y mantener la masa muscular.', 1146) + fuente('EFSA, declaraciones de propiedades saludables.'), 'hom_todos')
    return [portada('whey-hombres'), b, cierre('whey-hombres', 'negro', 'c_mandar_pre', 'Mandáselo a', 'tu amiga', ('que entrena', 130))]


def pescado_graso():
    b = placa('lima', chip('Es la A', 72, 164, 34) + tit(246, ('La caballa', 190)) + pie('Los pescados grasos son los que más omega 3 (EPA y DHA) traen. En cápsulas, compará esos números.', 1134, 32) + fuente('USDA FoodData Central.'), 'pes_caballa')
    n = lambda tx, x, y: rot(tx, x, y, 32, 420)
    c = placa('negro', t('*Grasos*', 72, 210, 100) + t('Magros', 566, 210, 100) + n('Caballa', 270, 668) + n('Salmón', 270, 978) + n('Merluza', 790, 668) + n('Bacalao', 790, 978) + p('Sardina y arenque, también.', 60, 1052, 27, 420, 'center', peso=700) + p('Lenguado, también.', 580, 1052, 27, 420, 'center', peso=700) + pie('Los magros también son buena proteína: solo tienen muy poca grasa.', 1146, 32) + fuente('USDA FoodData Central.'), 'pes_grupos')
    return [portada('pescado-graso'), b, c, cierre('pescado-graso', 'hueso', 'c_mandar_prote', 'Mandáselo al', 'que nunca come', 'pescado', chip_='¿Cuántas veces por semana comés?')]


def magnesio_para_que():
    b = placa('negro', chip('Es la A', 72, 164, 34, 'l') + tit(246, ('Para los', 140), ('*músculos*', 150)) + pie('Contribuye al funcionamiento normal de los músculos y a disminuir el cansancio y la fatiga.', 1130) + fuente('EFSA, declaraciones de propiedades saludables.'), 'mag_fuerza')
    c = placa('hueso', tit(172, ('¿Dónde está', 140), ('en la comida?', 140)) + rot('156 mg', 210, 900, 62, 300, 'semillas<br>de zapallo', dfs=30) + rot('80 mg', 540, 900, 62, 300, 'almendras', dfs=30) + rot('60 mg', 870, 900, 62, 300, 'porotos<br>negros', dfs=30) + pie('Magnesio en un puñado de 28 g. Los porotos: media taza, ya cocidos.', 1130, 33, ali='center') + fuente('NIH, Office of Dietary Supplements.', 1262), 'mag_comida')
    return [portada('magnesio-para-que'), b, c, cierre('magnesio-para-que', 'lima', 'c_guardar_magnesio', ('Guardalo', 140), 'para tu próxima', ('compra', 140))]


def bebida_vegetal():
    b = placa('negro', chip('Es la A', 72, 164, 34, 'l') + tit(246, ('La de soja', 180)) + rot('3 g', 161, 1022, 70, 220) + rot('1 g o menos', 666, 1026, 58, 660) + pie('De proteína cada 100 ml. La de soja es la más parecida a la leche. Cambia según la marca: mirá la etiqueta.', 1136, 31) + fuente('USDA FoodData Central.'), 'veg_barras')
    return [portada('bebida-vegetal'), b, cierre('bebida-vegetal', 'lima', 'c_mandar_creatina', 'Mandáselo al', 'que toma', 'leche vegetal')]


def atun():
    b = placa('lima', chip('Es la C', 72, 164, 34) + tit(246, ('20 a 25 g:', 170), ('como un scoop', 130)) + rot('100 g', 260, 1000, 66, 420, 'de atún escurrido', dfs=30) + rot('1 medida', 820, 1000, 66, 420, 'de whey', dfs=30) + pie('El atún al natural tiene entre 90 y 116 kcal cada 100 g.', 1150, 32, ali='center') + fuente('USDA FoodData Central. Whey: etiqueta de Star Whey (25 g).'), 'atu_scoop')
    c = placa('negro', tit(172, ('Escurrilo antes', 125), ('de pesarlo', 160)) + pie('El líquido no cuenta. Después va en sándwiches, ensaladas o tartas.', 1130) + fuente('USDA FoodData Central.'), 'atu_usos')
    return [portada('atun'), b, c, cierre('atun', 'hueso', 'c_mandar_prote', 'Mandáselo', 'al fan', 'de las latas')]


def deshidratacion():
    b = placa('negro', chip('Es la A', 72, 164, 34, 'l') + tit(246, ('Con 70 kilos,', 126), ('es esto: 1,4 L', 126)) + pie('Perder en sudor más del 2 % de tu peso ya puede empeorar el rendimiento.', 1130) + fuente('ACSM, ejercicio y reposición de líquidos (2007).'), 'hid_botella')
    c = placa('hueso', tit(172, ('Pesate antes', 150), ('y después', 170)) + rot('Antes', 266, 1062, 44, 360) + rot('Después', 814, 1062, 44, 360) + pie('La diferencia es casi todo agua.', 1160, 38, ali='center') + fuente('ACSM, ejercicio y reposición de líquidos (2007).'), 'hid_pesate')
    return [portada('deshidratacion'), b, c, cierre('deshidratacion', 'negro', 'c_guardar_shaker', ('Guardalo', 140), 'para los días', ('de calor', 140))]


def sueno():
    b = placa('negro', chip('Es la C', 72, 164, 34, 'l') + tit(246, ('7 horas o más,', 124), ('todas las noches', 104)) + pie('Descansar es parte del plan, como entrenar y comer.', 1160, 32, ali='center') + fuente('AASM y SRS, recomendación para adultos (2015).'), 'sue_siete')
    c = placa('lima', tit(172, ('Siempre', 150), ('a la misma hora', 116)) + rot('23:30', 276, 1026, 84, 400) + rot('6:30', 804, 1026, 84, 400) + pie('Son 7 horas. Y el celu, afuera un rato antes.', 1156, 36, ali='center') + fuente('AASM y SRS, recomendación para adultos (2015).'), 'sue_horario')
    return [portada('sueno'), b, c, cierre('sueno', 'hueso', 'c_mandar_prote', 'Mandáselo', 'al que duerme', '5 horas')]


def proteina_engorda():
    b = placa('negro', chip('Mito', 72, 164, 34, 'l') + tit(246, ('Ningún alimento', 125), ('engorda solo', 150)) + pie('Lo que cuenta es el total del día, no un batido.', 1150, 36, ali='center'), 'eng_dia')
    c = placa('lima', tit(172, ('No es la que', 122), ('más energía suma', 112)) + ''.join(rot(n, x, 1022, 90, 280, d, dfs=30) for n, d, x in (('4', 'Proteína', 222), ('4', 'Carbohidratos', 540), ('9', 'Grasa', 858))) + p('kcal por gramo. Fuente: FAO, factores de Atwater.', 72, 1262, 21, 936, 'center', 'sm'), 'torres_grasa')
    return [portada('proteina-engorda'), b, c, cierre('proteina-engorda', 'hueso', 'c_mandar_prote', 'Mandáselo al que', 'le tiene miedo', 'al batido', chip_='¿Te lo dijeron alguna vez?')]


EDUCA2 = {'actividad-semana': actividad_semana, 'fuerza-semana': fuerza_semana, 'frutas-dia': frutas_dia, 'proteina-porcion': proteina_porcion, 'lentejas': lentejas, 'agua-dia': agua_dia, 'azucar-dia': azucar_dia, 'sal-dia': sal_dia,
          'kcal-alcohol': kcal_alcohol, 'kcal-grasa': kcal_grasa, 'aceite-cucharada': aceite_cucharada, 'banana-carbos': banana_carbos, 'papa-batata': papa_batata, 'pan-integral': pan_integral, 'fibra-dia': fibra_dia, 'musculo-grasa': musculo_grasa,
          'carga-creatina': carga_creatina, 'creatina-descanso': creatina_descanso, 'monohidrato': monohidrato, 'creatina-con-que': creatina_con_que, 'creatina-anabolico': creatina_anabolico, 'creatina-comida': creatina_comida, 'whey-hombres': whey_hombres,
          'pescado-graso': pescado_graso, 'magnesio-para-que': magnesio_para_que, 'bebida-vegetal': bebida_vegetal, 'atun': atun, 'deshidratacion': deshidratacion, 'sueno': sueno, 'proteina-engorda': proteina_engorda}

# ==================== HISTORIAS (11:00 la pregunta del día, 21:30 el cierre)
P0 = {   # los cuatro temas de la primera tanda (sus carruseles están en piezas3d.py)
    'piel-pollo': dict(set='lima', esc='pollo_portada', tit=['¿Cuánto suma', 'la piel', 'del pollo?'], ops=['+5', '+30', '+150', '+300'], det='kcal cada 100 g de pechuga asada'),
    'scoops-2lb': dict(set='hueso', esc='scoops_portada', tit=['¿Cuántos scoops', 'trae una whey', 'de 2 lb?'], ops=['10', '20', '30', '60'], det='porciones de 30 g'),
    'proteina-25': dict(set='lima', esc='prot25_portada', tit=['¿Cuántos huevos', 'son 25 gramos', 'de proteína?'], ops=['2', '4', '8', '12']),
    'ranking-creatinas': dict(set='negro', esc='pote_o_bolsa', tit=['¿El kilo', 'de creatina', 'siempre conviene?'], ops=['Verdad', 'Mito']),
}
RESPONDER = [('hueso', 'c_comentar'), ('lima', 'c_globo_prote'), ('negro', 'c_globo_magnesio')]


def partir(txt, n=3):
    """Corta una pregunta en hasta n líneas parejas."""
    pal = txt.split(); mejor = None
    def corta(i, k):
        if k == 1: yield [' '.join(pal[i:])]; return
        for j in range(i + 1, len(pal) - k + 2):
            for r in corta(j, k - 1): yield [' '.join(pal[i:j])] + r
    for k in range(1, min(n, len(pal)) + 1):
        for l in corta(0, k):
            pun = max(ancho(x) for x in l) * (1 + .10 * k) + .02 * (max(ancho(x) for x in l) - min(ancho(x) for x in l))
            if mejor is None or pun < mejor[0]: mejor = (pun, l)
    return mejor[1]


def h_pregunta(id_, cuando):
    """La portada del tema, para responder: la respuesta sale después."""
    f = P.get(id_) or P0.get(id_)
    if not f: return None
    c = chip('Pregunta del día', 0, 262, 28, 'l' if f['set'] == 'negro' else '', der=72, pad='13px 18px 14px') + tit(372, *[x[0] if isinstance(x, tuple) else x for x in f['tit']], max_=132)
    c += ops(f['ops'], 1392) + (p(f['det'], 72, 1538, 29, 936, 'center', peso=900) if f.get('det') else '') + f.get('hist', '')
    con = 'A o B' if len(f['ops']) == 2 else 'A, B, C o D'
    c += p(f'Respondé esta historia con {con}', 72, 1588, 38, 936, 'center', peso=900) + p(f'La respuesta, {cuando}', 72, 1640, 28, 936, 'center', 'sm', peso=800)
    return [placa(f['set'], c, f['esc'], story=True, marco=True)]


def h_cierre(id_):
    set_, esc = RESPONDER[sorted(TEMA).index(id_) % 3]; cl = 'l' if set_ == 'negro' else ''
    c = tit(372, *partir(TEMA[id_]['pregunta_final']), max_=134) + chip('Respondé esta historia', 72, 1452, 58, cl, pad='26px 32px 28px') + p('El reel de hoy ya está en el perfil.', 72, 1590, 34, 936, peso=800)
    return [placa(set_, c, esc, story=True, marco=True)]


if __name__ == '__main__':   # python auto/educa3d.py carpeta [tema…]   ·   python auto/educa3d.py carpeta historias
    import feed
    os.makedirs(sys.argv[1], exist_ok=True)
    if sys.argv[2:] == ['historias']:
        for k in TEMA: feed.render(h_pregunta(k, 'a las 13:00 en el post'), f'{sys.argv[1]}/h1_{k}', 1080, 1920); feed.render(h_cierre(k), f'{sys.argv[1]}/h4_{k}', 1080, 1920); print(k, flush=True)
        sys.exit()
    for k in sys.argv[2:] or EDUCA2:
        print(k, *[os.path.basename(x) for x in feed.render(EDUCA2[k](), f'{sys.argv[1]}/{k}')], flush=True)
