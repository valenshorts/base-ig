"""Publica en la página de Facebook de BASE lo mismo que ya salió en Instagram (pedido de Valentín, 26/12/2026).

Corre después de publicar.py, en un paso aparte: si Facebook falla, Instagram no se entera.
- Solo sube lo que publicar.py ya publicó en Instagram (estado.json) hace menos de VENTANA_H horas: nunca sale antes ni se llena de atrasados.
- Guarda queue/AAAA-MM-DD/estado_fb.json para no publicar dos veces.
- El texto es el mismo, con dos cambios: «link en la bio» pasa a ser la dirección de la web (en Facebook no hay bio).

Variables: FB_TOKEN (secreto; permisos pages_show_list, pages_read_engagement y pages_manage_posts; sin él no hace nada),
FB_PAGE_ID (opcional: si falta, busca la página que se llama BASE), GRAPH_VERSION, DRY_RUN=1, VERIFICAR=1, AHORA (pruebas).
"""
import datetime as dt, json, os, re, sys, time
import requests

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COLA = os.path.join(RAIZ, 'queue')
ART = dt.timezone(dt.timedelta(hours=-3))
DRY = os.environ.get('DRY_RUN') == '1'
API = f"https://graph.facebook.com/{os.environ.get('GRAPH_VERSION') or 'v21.0'}"
VENTANA_H = 5
WEB = 'basesuplementos.netlify.app'


class Dudoso(Exception):
    """Se cortó la conexión justo al publicar: puede haber salido. No se reintenta, para no duplicar."""


def api(method, path, token, archivo=None, final=False, **p):
    p['access_token'] = token
    try:
        r = requests.request(method, f'{API}/{path}', params=p if method == 'GET' else None, data=p if method == 'POST' else None,
                             files={'source': open(archivo, 'rb')} if archivo else None, timeout=180)
    except requests.RequestException as e:
        # nunca imprimir la excepción completa: puede traer la dirección con el token
        if final:
            raise Dudoso(f'se cortó la conexión en {path.split("/")[-1]}') from None
        raise RuntimeError(f'sin conexión en {path.split("/")[-1]} ({type(e).__name__})') from None
    try:
        j = r.json()
    except ValueError:
        if final:
            raise Dudoso(f'respuesta ilegible en {path.split("/")[-1]} ({r.status_code})')
        raise RuntimeError(f'respuesta ilegible en {path.split("/")[-1]} ({r.status_code})')
    if r.status_code >= 400 or 'error' in j:
        e = j.get('error', {})
        raise RuntimeError(f'{path.split("/")[-1]}: {e.get("message", j)} (código {e.get("code")}/{e.get("error_subcode")})')
    return j


def pagina():
    """(id, token de página). Con las páginas nuevas el número de la dirección web no es el de la API: se busca por nombre."""
    t, pid = os.environ['FB_TOKEN'].strip(), (os.environ.get('FB_PAGE_ID') or '').strip()
    if pid:
        j = api('GET', pid, t, fields='id,name,access_token')
        if j.get('access_token'):
            return j['id'], j['access_token'], j['name']
        raise RuntimeError('el token no tiene permiso sobre la página FB_PAGE_ID')
    ps = [p for p in api('GET', 'me/accounts', t, fields='id,name,access_token', limit=100).get('data', []) if p['name'].strip().upper().startswith('BASE')]
    if len(ps) != 1:
        raise RuntimeError(f'se esperaba una sola página de BASE y el token ve {len(ps)}: cargar FB_PAGE_ID')
    return ps[0]['id'], ps[0]['access_token'], ps[0]['name']


def texto_fb(t):
    t = re.sub(r'(?i)\blink en (la|nuestra) bio(graf[ií]a)?\b', WEB, t)
    return t


def foto_suelta(pid, tk, ruta):
    return api('POST', f'{pid}/photos', tk, archivo=ruta, published='false')['id']


def post(pid, tk, rutas, texto):
    if len(rutas) == 1:
        j = api('POST', f'{pid}/photos', tk, archivo=rutas[0], final=True, caption=texto, published='true')
        return j.get('post_id') or j['id']
    fotos = [foto_suelta(pid, tk, r) for r in rutas]
    return api('POST', f'{pid}/feed', tk, final=True, message=texto, **{f'attached_media[{i}]': json.dumps({'media_fbid': f}) for i, f in enumerate(fotos)})['id']


def video(pid, tk, borde, ruta, tapa=None, **fin):
    """Reels (video_reels) e historias en video (video_stories): empezar, subir el archivo y publicar."""
    j = api('POST', f'{pid}/{borde}', tk, upload_phase='start'); vid = j['video_id']; n = os.path.getsize(ruta)
    try:
        r = requests.post(j['upload_url'], headers={'Authorization': f'OAuth {tk}', 'offset': '0', 'file_size': str(n)}, data=open(ruta, 'rb'), timeout=600)
        ok = r.status_code < 400 and r.json().get('success')
    except (requests.RequestException, ValueError) as e:
        raise RuntimeError(f'no se pudo subir el video ({type(e).__name__})') from None
    if not ok:
        raise RuntimeError(f'Facebook no aceptó el video ({r.status_code})')
    if tapa:
        try:
            api('POST', f'{vid}/thumbnails', tk, archivo=tapa, is_preferred='true')
        except RuntimeError as e:
            print(f'  la tapa no entró ({e}); el video sale igual.')
    r = api('POST', f'{pid}/{borde}', tk, final=True, upload_phase='finish', video_id=vid, **fin)
    return str(r.get('post_id') or vid)


def subir(pid, tk, d, it):
    r = lambda a: os.path.join(d, a)
    leer = lambda a: texto_fb(open(r(a), encoding='utf-8').read().strip())
    if it['tipo'] == 'post':
        return post(pid, tk, [r(a) for a in it['imagenes']], leer(it['texto']))
    if it['tipo'] == 'reel':
        return video(pid, tk, 'video_reels', r(it['video']), r(it['portada']) if it.get('portada') else None, video_state='PUBLISHED', description=leer(it['texto']))
    if it['tipo'] == 'historia':
        if it.get('video'):
            return video(pid, tk, 'video_stories', r(it['video']))
        j = api('POST', f'{pid}/photo_stories', tk, final=True, photo_id=foto_suelta(pid, tk, r(it['imagen'])))
        return str(j.get('post_id') or 'ok')
    raise RuntimeError(f'tipo desconocido {it["tipo"]}')


def pendientes(d, ahora):
    """Lo que ya salió en Instagram hace menos de VENTANA_H horas y todavía no está en Facebook."""
    lee = lambda n: json.load(open(os.path.join(d, n), encoding='utf-8')) if os.path.exists(os.path.join(d, n)) else {}
    ig, fb = lee('estado.json'), lee('estado_fb.json')
    for it in sorted(lee('plan.json').get('items', []), key=lambda x: x['hora']):
        e = ig.get(it['id']) or {}
        if it['id'] in fb or not e.get('id') or not e.get('hora'):
            continue
        if dt.timedelta(0) <= ahora - dt.datetime.fromisoformat(e['hora']) <= dt.timedelta(hours=VENTANA_H):
            yield it, fb


def main():
    if not (os.environ.get('FB_TOKEN') or '').strip() and (not DRY or os.environ.get('VERIFICAR') == '1'):
        print('Facebook: falta el secreto FB_TOKEN; no se publica nada ahí.'); return
    if os.environ.get('VERIFICAR') == '1':
        pid, _, nom = pagina(); print(f'Conexión OK con Facebook: {nom} · id {pid}'); return
    ahora = dt.datetime.fromisoformat(os.environ['AHORA']).replace(tzinfo=ART) if os.environ.get('AHORA') else dt.datetime.now(ART)
    fallas, pag = 0, None
    for i in (1, 0):
        d = os.path.join(COLA, str(ahora.date() - dt.timedelta(days=i)))
        for it, fb in list(pendientes(d, ahora)) if os.path.isdir(d) else []:
            if DRY:
                print(f'  [simulado] Facebook: {it["tipo"]} «{it["id"]}»'); continue
            try:
                pag = pag or pagina()
                r = {'id': subir(pag[0], pag[1], d, it)}; print(f'  Facebook: {it["tipo"]} «{it["id"]}» publicado.')
            except Dudoso as e:
                fallas += 1; r = {'dudoso': str(e)}; print(f'  Facebook: {it["tipo"]} «{it["id"]}» quedó en duda ({e}); no se reintenta.')
            except Exception as e:  # noqa: BLE001
                fallas += 1; print(f'  ERROR en Facebook, {it["tipo"]} «{it["id"]}»: {e}'); continue
            ruta = os.path.join(d, 'estado_fb.json'); todo = json.load(open(ruta, encoding='utf-8')) if os.path.exists(ruta) else {}
            todo[it['id']] = {**r, 'hora': ahora.isoformat(timespec='minutes')}; json.dump(todo, open(ruta, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    sys.exit(1 if fallas else 0)


if __name__ == '__main__':
    main()
