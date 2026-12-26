"""Respuestas automáticas de Instagram: los textos que están cargados en Meta Business Suite.

Dónde se cargan: business.facebook.com → Bandeja de entrada → Automatizaciones (cuenta de BASE).
Los precios salen de catalogo.py. Si cambia un precio, correr esto y volver a pegar los textos que cambiaron:

  python auto/respuestas.py          muestra todo y controla largos
  python auto/respuestas.py --json   lo mismo, en JSON

Reglas de Meta (ayuda de Business Suite, 24/12/2026):
- Cada texto entra en 500 caracteres; cada pregunta frecuente, en 80; hasta 4 preguntas en Instagram.
- Palabras clave: hasta 5 por automatización, distinguen mayúsculas, y una palabra no se puede repetir en dos.
- El saludo le gana a las palabras clave en el primer mensaje. Las palabras clave salen si el chat lleva
  15 minutos sin movimiento y Valentín no contestó.
"""
import json
import re
import sys

import catalogo as c

WEB = 'basesuplementos.netlify.app/ig'
WA = 'wa.me/5491121789431'
ASESOR = 'basesuplementos.netlify.app/asesor'  # la IA propia: contesta al toque (OK de Valentín, 26/12)


def p(pid):
    return c.PRODUCTOS[pid][2]


def combo(nombre):
    return next(x['precio'] for x in c.COMBOS if x['nombre'] == nombre)


def desde(cat):
    """El precio más bajo de una categoría."""
    precios = [v[2] for v in c.PRODUCTOS.values() if v[3] == cat]
    return min(precios, key=lambda s: int(re.sub(r'\D', '', s)))


def textos():
    ia = f'🤖 ¿Otra consulta? Mi asistente con IA te contesta al toque: {ASESOR}'
    pedir = f'Para pedir, WhatsApp (solo mensajes): {WA}'
    saludo = f"""¡Buenas! 👋 Esta respuesta es automática, en un rato te escribo yo. Te adelanto algunos precios, por transferencia o efectivo:

• Creatina Star 300 g: {p('creatina_star_300g')}
• Star Whey 2 lb: {p('whey_star_2lb_vainilla')}
• Combo Star (las dos juntas): {combo('Combo Star')}

Todo el catálogo: {WEB}
{pedir}
📦 Enviamos a todo el país.

🤖 Si no querés esperar, mi asistente con IA te contesta al toque: {ASESOR}

¿Qué producto estás buscando?"""

    precios = f"""Por transferencia o efectivo:

• Creatina 300 g: Gold {p('creatina_gold_300g')}, Star {p('creatina_star_300g')}, ENA {p('ena_crea_neutra')}
• Proteína: ENA 907 g {p('ena_prot_vain')}, MyProtein 1 kg {p('mp_whey_brownie')}, Star 2 lb {p('whey_star_2lb_vainilla')}
• Magnesio 60 cápsulas: desde {desde('magnesio')}
• Omega 3: desde {desde('omega3')}
• Combos de whey + creatina: desde {combo('Combo ENA')}

Todo, con fotos: {WEB}
{ia}

¿Cuál te interesa?"""

    creatina = f"""Creatinas, por transferencia o efectivo:

• Gold 300 g: {p('creatina_gold_300g')}
• Star 300 g: {p('creatina_star_300g')} (dos por {combo('2× Creatina Star')})
• ENA 300 g: {p('ena_crea_neutra')}
• Star en pote: 300 g {p('pote300')}, 500 g {p('pote500')}
• ON 317 g: {p('on_creatine')}
• Gold Creapure 200 g: {p('gold_creapure200')}
• De 1 kg: Gold {p('gold_crea1kg')}, Star {p('star_crea1kg')}

{pedir}
{ia}

¿Cuál te interesa?"""

    proteina = f"""Proteínas, por transferencia o efectivo:

• ENA 100% Whey 907 g: {p('ena_prot_vain')}
• MyProtein Impact 1 kg: {p('mp_whey_brownie')}
• Star Whey 2 lb: {p('whey_star_2lb_vainilla')}
• ENA Truemade 930 g: {p('ena_truemade_vainilla')}
• Star Platinum 2 lb: {p('platinum1kg_vainilla')}
• ON Gold Standard 310 g: {p('on_gs_choc')}

Si sumás creatina, conviene el combo: desde {combo('Combo ENA')}.
{pedir}
{ia}

¿Cuál te interesa?"""

    combos = f"""Combos, por transferencia o efectivo:

• ENA (proteína 907 g + creatina 300 g): {combo('Combo ENA')}
• Gold (whey 2 lb + creatina 300 g): {combo('Combo Gold')}
• Star (whey 2 lb + creatina 300 g): {combo('Combo Star')}
• 2 creatinas Star 300 g: {combo('2× Creatina Star')}

También te puedo armar uno con otros productos.
{pedir}
{ia}

¿Qué te gustaría que lleve?"""

    envio = f"""📦 Enviamos a todo el país, a cargo de quien compra. Hay dos formas de pagar:

💸 Por WhatsApp (solo mensajes), {WA}: transferencia o efectivo con 10% OFF. El costo del envío te lo paso con el pedido.
💳 En la web, {WEB}: Mercado Pago a precio de lista. Envío a CABA y GBA $9.900, resto del país $14.900.

{ia}

¿De qué zona sos?"""

    mayorista = f"""Sí, vendemos por mayor a gimnasios, dietéticas, tiendas y revendedores.

Mandá MAYORISTA al WhatsApp (solo mensajes), {WA}, y te paso la lista y las condiciones para tu caso.

¿Es para un local o para revender por tu cuenta?"""

    return {
        'saludo': saludo,
        'preguntas': [  # se ven como botones al abrir el chat por primera vez
            ('¿Qué precios tienen?', precios),
            ('¿Qué combos hay?', combos),
            ('¿Cómo pago y cuánto sale el envío?', envio),
            ('¿Venden por mayor?', mayorista),
        ],
        'palabras': [
            ('Precios', ['precio', 'Precio', 'precios', 'Precios', 'PRECIO'], precios),
            ('Cuánto sale', ['cuanto', 'Cuanto', 'cuánto', 'Cuánto', 'CUANTO'], precios),
            ('Creatina', ['creatina', 'Creatina', 'creatinas', 'Creatinas', 'CREATINA'], creatina),
            ('Proteína', ['proteina', 'Proteina', 'proteína', 'Proteína', 'whey'], proteina),
            ('Combos', ['combo', 'Combo', 'combos', 'Combos', 'promo'], combos),
            ('Envío y pago', ['envio', 'Envio', 'envío', 'Envío', 'envios'], envio),
            ('Mayorista', ['mayorista', 'Mayorista', 'MAYORISTA', 'por mayor', 'revender'], mayorista),
        ],
    }


def largo(s):
    """Como cuenta Meta: unidades UTF-16 (un emoji puede valer 2)."""
    return len(s.encode('utf-16-le')) // 2


def controlar(t):
    fallas, vistas = [], {}
    todos = [('saludo', t['saludo'])] + [('pregunta: ' + q, r) for q, r in t['preguntas']] \
        + [('palabra: ' + n, r) for n, _, r in t['palabras']]
    for nombre, texto in todos:
        if largo(texto) > 500:
            fallas.append(f'{nombre}: {largo(texto)} caracteres (máximo 500)')
        if not texto.rstrip().endswith('?'):
            fallas.append(f'{nombre}: no termina con pregunta')
        if re.search(r'gracias|en stock|más vendido', texto, re.I):
            fallas.append(f'{nombre}: tiene una frase prohibida')
    if len(t['preguntas']) > 4:
        fallas.append('más de 4 preguntas frecuentes')
    for q, _ in t['preguntas']:
        if largo(q) > 80:
            fallas.append(f'pregunta de más de 80 caracteres: {q}')
    for nombre, claves, _ in t['palabras']:
        if len(claves) > 5:
            fallas.append(f'{nombre}: más de 5 palabras clave')
        for k in claves:
            if k in vistas:
                fallas.append(f'«{k}» está repetida en {vistas[k]} y {nombre}')
            vistas[k] = nombre
    return fallas


if __name__ == '__main__':
    t = textos()
    if '--json' in sys.argv:
        print(json.dumps(t, ensure_ascii=False, indent=1))
    else:
        print(f"SALUDO ({largo(t['saludo'])})\n{t['saludo']}\n")
        for q, r in t['preguntas']:
            print(f'PREGUNTA «{q}» ({largo(r)})\n{r}\n')
        for n, k, r in t['palabras']:
            print(f"PALABRAS {n} ({', '.join(k)}) ({largo(r)})\n{r}\n")
    f = controlar(t)
    for x in f:
        print('✗', x, file=sys.stderr)
    sys.exit(1 if f else 0)
