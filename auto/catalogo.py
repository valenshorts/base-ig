"""Datos fijos de BASE para el generador automático (precios = kit/README.md, transferencia o efectivo).
Si cambian precios o productos, se cambian ACÁ y en kit/README.md (revisar.py controla que coincidan)."""

# clave de foto (kit/assets) → nombre, nombre corto, precio, categoría, contenido
PRODUCTOS = {
    'ena_prot_vain':          ('ENA 100% Whey 907 g', 'ENA Whey', '$66.900', 'proteina', '907 g'),
    'ena_truemade_vainilla':  ('ENA Truemade Whey 930 g', 'ENA Truemade', '$90.900', 'proteina', '930 g'),
    'whey_star_2lb_vainilla': ('Star Whey Protein 2 lb', 'Star Whey', '$81.900', 'proteina', '2 lb (907 g)'),
    'platinum1kg_vainilla':   ('Star Platinum Whey 2 lb', 'Star Platinum', '$93.900', 'proteina', '2 lb (907 g)'),
    'on_gs_choc':             ('ON Gold Standard ~310 g', 'ON Gold Standard', '$60.900', 'proteina', '~310 g'),
    'mp_whey_brownie':        ('MyProtein Impact Whey 1 kg', 'MyProtein Impact', '$78.900', 'proteina', '1 kg'),
    'creatina_star_300g':     ('Creatina Star 300 g', 'Creatina Star', '$23.800', 'creatina', '300 g (doypack)'),
    'creatina_gold_300g':     ('Creatina Gold 300 g', 'Creatina Gold', '$22.900', 'creatina', '300 g (doypack)'),
    'gold_creapure200':       ('Creatina Gold Creapure 200 g', 'Gold Creapure', '$31.900', 'creatina', '200 g'),
    'ena_crea_neutra':        ('Creatina ENA 300 g', 'Creatina ENA', '$26.900', 'creatina', '300 g'),
    'pote300':                ('Creatina Star pote 300 g', 'Star pote 300 g', '$28.900', 'creatina', '300 g (pote)'),
    'pote500':                ('Creatina Star pote 500 g', 'Star pote 500 g', '$44.900', 'creatina', '500 g (pote)'),
    'star_crea1kg':           ('Creatina Star 1 kg', 'Creatina Star 1 kg', '$84.900', 'creatina', '1 kg'),
    'gold_crea1kg':           ('Creatina Gold 1 kg', 'Creatina Gold 1 kg', '$57.900', 'creatina', '1 kg'),
    'on_creatine':            ('ON Micronised Creatine 317 g', 'ON Creatine', '$28.900', 'creatina', '317 g'),
    'ena_creaelec_bluelemon': ('ENA Creatina + electrolitos 300 g', 'ENA Crea + electrolitos', '$28.900', 'creatina', '300 g'),
    'star_citratomg':         ('Magnesio citrato Star 60 caps', 'Magnesio Star', '$10.900', 'magnesio', '60 cápsulas'),
    'ena_citratomg':          ('Magnesio citrato ENA 60 caps', 'Magnesio ENA', '$12.900', 'magnesio', '60 cápsulas'),
    'magnesio_glicinato_gold': ('Magnesio glicinato Gold 60 caps', 'Glicinato Gold', '$15.900', 'magnesio', '60 cápsulas'),
    'ena_omega3':             ('Omega 3 ENA 60 caps', 'Omega 3 ENA', '$27.900', 'omega3', '60 cápsulas'),
    'gold_omega3':            ('Omega 3 Gold 30 caps', 'Omega 3 Gold', '$28.900', 'omega3', '30 cápsulas'),
    'collagen':               ('Colágeno Star con resveratrol 210 g', 'Colágeno Star', '$18.900', 'colageno', '210 g'),
    'tnt_dynamite_star':      ('Pre-entreno TNT Dynamite Star 240 g', 'TNT Dynamite', '$24.900', 'preentreno', '240 g'),
}

MARCA = {k: v[0].split()[0] for k, v in PRODUCTOS.items()}
MARCA.update({'on_gs_choc': 'Optimum Nutrition', 'on_creatine': 'Optimum Nutrition', 'mp_whey_brownie': 'MyProtein',
              'creatina_star_300g': 'Star Nutrition', 'pote300': 'Star Nutrition', 'pote500': 'Star Nutrition',
              'star_crea1kg': 'Star Nutrition', 'whey_star_2lb_vainilla': 'Star Nutrition', 'platinum1kg_vainilla': 'Star Nutrition',
              'star_citratomg': 'Star Nutrition', 'collagen': 'Star Nutrition', 'tnt_dynamite_star': 'Star Nutrition',
              'creatina_gold_300g': 'Gold Nutrition', 'gold_creapure200': 'Gold Nutrition', 'gold_crea1kg': 'Gold Nutrition',
              'magnesio_glicinato_gold': 'Gold Nutrition', 'gold_omega3': 'Gold Nutrition',
              'ena_prot_vain': 'ENA', 'ena_truemade_vainilla': 'ENA', 'ena_crea_neutra': 'ENA', 'ena_creaelec_bluelemon': 'ENA',
              'ena_citratomg': 'ENA', 'ena_omega3': 'ENA'})

CATEGORIA = {
    'proteina': ('Proteína', '💪', [
        ('💪', 'Masa muscular', 'La proteína contribuye a aumentar y mantener la masa muscular.'),
        ('🥤', 'Fácil de usar', 'En shake con agua o leche, en avena o en recetas.'),
        ('🏷️', 'Mirá la etiqueta', 'La porción y la proteína por scoop varían según la marca.')]),
    'creatina': ('Creatina', '⚡', [
        ('⚡', 'Rendimiento', 'Aumenta el rendimiento físico en series sucesivas de ejercicios cortos de alta intensidad.'),
        ('🥄', '3 a 5 g por día', 'La dosis diaria más usada en los estudios (ISSN).'),
        ('🔁', 'Todos los días', 'También los días que no entrenás.')]),
    'magnesio': ('Magnesio', '💊', [
        ('🔋', 'Cansancio', 'El magnesio contribuye a disminuir el cansancio y la fatiga.'),
        ('💪', 'Músculos', 'Contribuye al funcionamiento normal de los músculos.'),
        ('🏷️', 'Porción', 'Seguí la porción que indica la etiqueta.')]),
    'omega3': ('Omega 3', '🐟', [
        ('🐟', 'EPA y DHA', 'Los omega 3 que están en los pescados grasos.'),
        ('🏷️', 'Mirá la etiqueta', 'Fijate cuánto EPA y DHA trae cada porción.'),
        ('🧮', 'Compará', 'Precio ÷ cápsulas = precio por cápsula.')]),
    'colageno': ('Colágeno', '🥄', [
        ('🥄', 'En polvo', 'Colágeno con resveratrol, envase de 210 g.'),
        ('🥤', 'Se mezcla fácil', 'En agua, jugo o en tu shake.'),
        ('🏷️', 'Porción', 'Seguí la porción que indica la etiqueta.')]),
    'preentreno': ('Pre-entreno', '🔥', [
        ('⏱️', 'Antes de entrenar', 'Se toma antes del entrenamiento, según la etiqueta.'),
        ('☕', 'Ojo con la cafeína', 'Sumá toda la del día: café, mate y pre-entreno.'),
        ('🏷️', 'Empezá de a poco', 'Respetá la porción de la etiqueta.')]),
}

# Combos por transferencia o efectivo (kit/README.md)
COMBOS = [
    {'nombre': 'Combo Star', 'fotos': ['whey_star_2lb_vainilla', 'creatina_star_300g'], 'items': ['Star Whey Protein 2 lb', 'Creatina Star 300 g'],
     'precio': '$99.900', 'ahorro': '$5.800'},
    {'nombre': 'Combo ENA', 'fotos': ['ena_prot_vain', 'ena_crea_neutra'], 'items': ['ENA 100% Whey 907 g', 'Creatina ENA 300 g'],
     'precio': '$85.900', 'ahorro': '$7.900'},
    {'nombre': 'Combo Gold', 'fotos': ['whey_star_2lb_vainilla', 'creatina_gold_300g'], 'items': ['Gold Whey 2 lb', 'Creatina Gold 300 g'],
     'precio': '$88.900', 'ahorro': '$6.900', 'solo_creatina_foto': True},
    {'nombre': '2× Creatina Star', 'fotos': ['creatina_star_300g', 'creatina_star_300g'], 'items': ['Creatina Star 300 g', 'Creatina Star 300 g'],
     'precio': '$44.900', 'ahorro': '$2.700'},
]
# La foto de la whey Gold no se usa (README): el Combo Gold muestra solo la creatina Gold y nombra la whey en texto.
COMBOS[2]['fotos'] = ['creatina_gold_300g']

# Orden del «producto del día» (historia de las 15:00)
ORDEN_PRODUCTO_DIA = ['creatina_star_300g', 'ena_prot_vain', 'star_citratomg', 'mp_whey_brownie', 'gold_omega3',
                      'creatina_gold_300g', 'platinum1kg_vainilla', 'tnt_dynamite_star', 'ena_crea_neutra', 'on_gs_choc',
                      'collagen', 'gold_creapure200', 'whey_star_2lb_vainilla', 'ena_citratomg', 'on_creatine',
                      'ena_truemade_vainilla', 'magnesio_glicinato_gold', 'pote500', 'ena_omega3', 'gold_crea1kg',
                      'ena_creaelec_bluelemon', 'star_crea1kg', 'pote300']
# Orden del «producto destacado» (post de los jueves y domingos), corrido para no coincidir con la historia
ORDEN_DESTACADO = ['mp_whey_brownie', 'gold_crea1kg', 'ena_omega3', 'on_creatine', 'whey_star_2lb_vainilla', 'magnesio_glicinato_gold',
                   'ena_truemade_vainilla', 'collagen', 'pote500', 'ena_prot_vain', 'tnt_dynamite_star', 'gold_creapure200',
                   'platinum1kg_vainilla', 'ena_citratomg', 'creatina_star_300g', 'on_gs_choc', 'star_crea1kg', 'ena_creaelec_bluelemon']
# Comparaciones (post de los miércoles): misma categoría
COMPARACIONES = [('ena_prot_vain', 'whey_star_2lb_vainilla'), ('creatina_star_300g', 'creatina_gold_300g'),
                 ('star_citratomg', 'ena_citratomg'), ('ena_omega3', 'gold_omega3'), ('gold_creapure200', 'on_creatine'),
                 ('mp_whey_brownie', 'platinum1kg_vainilla'), ('gold_crea1kg', 'star_crea1kg'), ('ena_truemade_vainilla', 'on_gs_choc'),
                 ('ena_crea_neutra', 'ena_creaelec_bluelemon'), ('star_citratomg', 'magnesio_glicinato_gold')]

# BASE MAYORISTAS: público al que le habla cada post (sin precios, mínimos, descuentos, stock ni plazos)
MAYORISTAS = [
    {'publico': 'gimnasios', 'quien': 'un gimnasio', 'emoji': '🏋️', 'tag': 'socios',
     'estante': ['tnt_dynamite_star', 'whey_star_2lb_vainilla', 'creatina_star_300g', 'ena_creaelec_bluelemon']},
    {'publico': 'dietéticas', 'quien': 'una dietética', 'emoji': '🌿', 'tag': 'clientes',
     'estante': ['star_citratomg', 'ena_omega3', 'collagen', 'magnesio_glicinato_gold']},
    {'publico': 'tiendas', 'quien': 'una tienda', 'emoji': '🏪', 'tag': 'clientes',
     'estante': ['ena_crea_neutra', 'mp_whey_brownie', 'creatina_gold_300g', 'on_creatine']},
    {'publico': 'entrenadores', 'quien': 'alumnos', 'emoji': '📋', 'tag': 'alumnos', 'verbo': 'entrenás',
     'estante': ['tnt_dynamite_star', 'ena_prot_vain', 'creatina_gold_300g', 'on_creatine']},
    {'publico': 'revendedores', 'quien': 'ganas de revender', 'titulo': '[¿Revendés?]', 'emoji': '💼', 'tag': 'clientes',
     'estante': ['creatina_star_300g', 'platinum1kg_vainilla', 'gold_creapure200', 'ena_omega3']},
    {'publico': 'boxes de crossfit', 'quien': 'un box', 'emoji': '🤸', 'tag': 'atletas',
     'estante': ['ena_creaelec_bluelemon', 'on_gs_choc', 'creatina_star_300g', 'tnt_dynamite_star']},
]
CATEGORIAS_MAYORISTA = [('whey_star_2lb_vainilla', 'Proteínas', 'Whey de ENA, Star, ON y MyProtein.'),
                        ('creatina_star_300g', 'Creatinas', 'Doypacks, Creapure y potes de 1 kg.'),
                        ('tnt_dynamite_star', 'Pre-entrenos', 'TNT Dynamite de Star.'),
                        ('star_citratomg', 'Magnesio y omega 3', 'En cápsulas, de varias marcas.')]

# CONFIANZA: cómo se compra, se paga y se consulta (solo datos reales del README)
CONFIANZA = [
    {'id': 'dos-formas', 'eb': 'Cómo comprar', 'titulo': 'Comprá en BASE de [2 formas]', 'emoji': '🛒',
     'filas': [('🛒', 'Online en la web', 'Con Mercado Pago, a precio de lista. Link en la bio.'),
               ('💬', 'Por WhatsApp', 'Transferencia o efectivo con 10% OFF. Solo mensajes.'),
               ('📦', 'Envíos a todo el país', 'El envío lo paga quien compra.')],
     'hook': '¿Cómo se compra en BASE? Tenés dos formas 👇', 'pregunta': '¿Vos cómo preferís comprar?'},
    {'id': 'diez-off', 'eb': 'Pagá menos', 'titulo': '10% OFF por [transferencia o efectivo]', 'emoji': '💸',
     'filas': [('💸', '10% OFF', 'Pagando por transferencia o en efectivo.'),
               ('💬', 'Pedilo por WhatsApp', 'Al 11 2178-9431, solo mensajes.'),
               ('🛒', 'Con tarjeta, en la web', 'Mercado Pago, a precio de lista.')],
     'hook': 'Si pagás por transferencia o en efectivo, tenés 10% OFF 💸', 'pregunta': '¿Sabías del 10% OFF?'},
    {'id': 'envios', 'eb': 'Envíos', 'titulo': 'Enviamos a [todo el país]', 'emoji': '📦',
     'filas': [('🏙️', 'CABA y GBA', 'Envío $9.900 si comprás online en la web.'),
               ('🗺️', 'Resto del país', 'Envío $14.900 si comprás online en la web.'),
               ('💬', 'Por WhatsApp', 'Te pasamos el costo del envío con el pedido.')],
     'hook': 'Enviamos a todo el país 📦', 'pregunta': '¿Desde dónde nos escribís?'},
    {'id': 'marcas', 'eb': 'Marcas', 'titulo': 'Las marcas que encontrás en [BASE]', 'emoji': '🏷️',
     'tiles': ['ena_prot_vain', 'creatina_star_300g', 'creatina_gold_300g', 'on_gs_choc'],
     'filas': [('✅', 'Originales', 'Suplementos de marcas reconocidas.'),
               ('🏷️', 'ENA, Star, Gold, ON y MyProtein', 'Proteínas, creatinas, magnesio, omega 3 y más.'),
               ('🛒', 'Todo en la web', 'Catálogo completo con precios: link en la bio.')],
     'hook': 'Estas son las marcas que encontrás en BASE 🏷️', 'pregunta': '¿Cuál es tu marca favorita?'},
    {'id': 'pedido-mensaje', 'eb': 'Pedí por WhatsApp', 'titulo': 'Tu pedido en [un solo mensaje]', 'emoji': '💬',
     'filas': [('📦', 'Producto y tamaño', 'Ej.: Creatina Star 300 g.'),
               ('📍', 'Tu localidad', 'Para pasarte el costo del envío.'),
               ('💸', 'Forma de pago', 'Transferencia o efectivo: 10% OFF.')],
     'hook': 'Pedir por WhatsApp es más rápido si mandás todo en un mensaje 💬', 'pregunta': '¿Ya pediste por WhatsApp alguna vez?'},
]
