"""PDF de apuntes de Estructura de Macromoléculas, con el estilo de los apuntes de Javier
(TEMA_2_Javier.pdf: carta, Economica en el título, Open Sans en el texto, marrón #8c7252,
líneas color arena #cba67a arriba y abajo de cada página y el número abajo a la izquierda).

Uso (desde herramientas/):
  python build_emm.py fuentes_md/emm/T01_proteinas.md ../macromoleculas/apuntes/Tema01_Proteinas_estructura.pdf
Imágenes: [[IMG img/emm01/archivo.jpg 60%]] (rutas relativas a herramientas/); con «fija» al final no se encogen.
Cabecera: <div class="cab">…</div> (ver T01_proteinas.md).
"""
import os, re, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build2, pymupdf

BR, LINE = '#8c7252', '#cba67a'
CSS = f"""
@page {{ size: Letter; margin: 74pt 72pt 80pt 72pt; }}
body {{ font-family: 'Open Sans', Arial, sans-serif; font-size: 9.3pt; line-height: 1.8; color: #000; }}
.cab {{ margin: -6pt 0 0; }}
.cab .t1 {{ font-family: 'Economica', sans-serif; font-weight: 700; font-size: 30pt; line-height: 1.2; text-transform: uppercase; }}
.cab .t2 {{ font-family: 'Economica', sans-serif; font-size: 30pt; line-height: 1.2; }}
.cab .n {{ font-family: 'Economica', sans-serif; font-size: 14pt; color: #666666; margin-top: 16pt; line-height: 1.25; }}
.cab .g {{ font-family: 'Economica', sans-serif; font-size: 14pt; color: {BR}; line-height: 1.25; }}
.cab hr {{ border: none; border-top: 4pt solid {LINE}; margin: 14pt 0 18pt; }}
h1 {{ font-size: 14pt; font-weight: 700; margin: 26pt 0 10pt; page-break-after: avoid; text-transform: uppercase; }}
h2 {{ font-size: 12pt; font-weight: 700; margin: 20pt 0 8pt; page-break-after: avoid; }}
h3 {{ font-size: 10pt; font-weight: 700; color: {BR}; margin: 16pt 0 6pt; page-break-after: avoid; }}
h4 {{ font-family: 'Economica', sans-serif; font-size: 17pt; font-weight: 700; color: {BR}; margin: 22pt 0 6pt; border-bottom: 1.5pt solid {LINE}; page-break-after: avoid; }}
h5 {{ font-size: 9.8pt; font-weight: 700; text-decoration: underline; margin: 16pt 0 6pt; page-break-after: avoid; }}
h6 {{ font-size: 9.6pt; font-weight: 700; color: {BR}; margin: 14pt 0 5pt; page-break-after: avoid; }}
p {{ margin: 6pt 0 8pt; }}
strong {{ font-weight: 700; }}
table {{ border-collapse: collapse; width: 100%; margin: 8pt 0; font-size: 8.8pt; line-height: 1.45; }}
tr {{ page-break-inside: avoid; }}
th {{ background: #f4ede3; color: #000; text-align: left; }}
th, td {{ border: 1px solid #dccbb2; padding: 3pt 6pt; vertical-align: top; }}
blockquote {{ margin: 6pt 0 10pt; padding: 0; }}
.fig {{ text-align: center; margin: 8pt 0; page-break-inside: avoid; }}
.fig img {{ max-width: 100%; }}
.enun {{ margin: 10pt 0 8pt; border-left: 3pt solid #2e5c9a; padding: 1pt 0 1pt 11pt; }}
.enun.corto {{ break-inside: avoid; page-break-inside: avoid; }}
.enun .enlab {{ display: inline-block; font-size: 7.4pt; font-weight: 700; color: #2e5c9a; letter-spacing: 0.8pt; margin-bottom: 1pt; }}
p.resol {{ font-size: 7.4pt; font-weight: 700; color: #2b8a3e; letter-spacing: 0.8pt; border-top: 0.8pt solid #2b8a3e; padding-top: 3pt; margin: 14pt 0 4pt; break-after: avoid; page-break-after: avoid; }}
.newpage {{ page-break-before: always; }}
ul, ol {{ margin: 4pt 0; padding-left: 20pt; }}
li {{ margin: 2pt 0; }}
.idea {{ margin: 6pt 0; }}
.examen {{ color: #b3261e; margin: 6pt 0 8pt; font-size: 9.3pt; }}
.warn {{ margin: 6pt 0; }}
table.imgs {{ border: none; }} table.imgs td {{ border: none; width: 33%; text-align: center; padding: 2pt; }}
table.imgs img {{ width: 100%; }} table.imgs .lbl {{ font-weight: bold; color: {BR}; font-size: 9.5pt; }}
p.lead {{ break-after: avoid; page-break-after: avoid; }}
li, .examen, .tex, .fml, .keep, tr {{ break-inside: avoid; page-break-inside: avoid; }}
p {{ orphans: 3; widows: 3; }}
.enun > :first-child {{ break-before: avoid; }}
p:not(.long) {{ break-inside: avoid; page-break-inside: avoid; }}
.toc {{ margin: 4pt 0 0; font-size: 10.5pt; line-height: 1.55; }}
.toc .tt {{ font-family: 'Economica', sans-serif; font-weight: 700; font-size: 20pt; color: {BR}; margin-bottom: 8pt; }}
.toc .r {{ display: flex; align-items: baseline; margin: 3pt 0; }}
.toc .n {{ color: {BR}; font-weight: 700; width: 22pt; flex: none; }}
.toc .d {{ flex: 1; border-bottom: 1.2pt dotted #b8a68c; margin: 0 6pt; transform: translateY(-3pt); }}
.toc .p {{ font-weight: 700; flex: none; }}
.cap {{ font-size: 9.3pt; color: #000; text-align: left; margin: 4pt 0 10pt; line-height: 1.8; }}
.cap.src {{ font-size: 6.8pt; color: #9a9a9a; text-align: right; margin: 0 0 8pt; line-height: 1.3; }}
.ex {{ color: #c0281e; font-family: 'Open Sans', Arial, sans-serif; font-size: 7.4pt; font-weight: 700; text-transform: none; letter-spacing: 0.2pt; white-space: nowrap; vertical-align: middle; margin-left: 4pt; }}
.nx {{ color: #8a8a8a; font-family: 'Open Sans', Arial, sans-serif; font-size: 7.4pt; font-weight: 600; font-style: italic; text-transform: none; white-space: nowrap; vertical-align: middle; margin-left: 4pt; }}
.bx {{ color: #2f6db5; font-family: 'Open Sans', Arial, sans-serif; font-size: 7.4pt; font-weight: 600; text-transform: none; white-space: nowrap; vertical-align: middle; margin-left: 4pt; }}
.leer {{ margin: 6pt 0; }}
.leer::before {{ content: none; }}
.fml {{ margin: 8pt auto; padding: 4pt 10pt; background: #f4ede3; border-radius: 3pt; width: fit-content; max-width: 100%; font-size: 10pt; }}
.tex {{ margin: 8pt auto; padding: 4pt 10pt; background: #f4ede3; border-radius: 3pt; width: fit-content; max-width: 100%; }}
"""


def _titles(md):
    return [re.sub(r'\s+', ' ', t).strip() for t in re.findall(r'^# (.+)$', md, re.M)]


def _toc(titles, pages):
    rows = []
    for t in titles:
        m = re.match(r'(\d+)\.\s*(.*)', t)
        n, txt = (m.group(1), m.group(2)) if m else ('', t)
        pg = pages.get(t, '') if pages else ''
        rows.append(f'<div class="r"><span class="n">{n}</span><span>{txt}</span><span class="d"></span><span class="p">{pg}</span></div>')
    return '<div class="toc"><div class="tt">Índice</div>' + ''.join(rows) + '</div>'


def _norm(x):
    import unicodedata
    x = ''.join(c for c in unicodedata.normalize('NFKD', x) if not unicodedata.combining(c))
    return re.sub(r'[^0-9A-Z]', '', x)


def _pages(doc, titles):
    out, start = {}, 0
    txt = [_norm(p.get_text()) for p in doc]
    for t in titles:
        key = _norm(re.sub(r'<[^>]+>', '', t).upper())[:28]
        for i in range(start, len(txt)):
            if key and key in txt[i]:
                out[t] = i + 1; start = i; break
    return out


def _enun_md(md):
    """Enunciados: las figuras (con su pie) que van justo detrás de un bloque enun, o entre dos, entran en el bloque;
    si detrás del enunciado viene la explicación (y no otro título), se marca con «RESOLUCIÓN»."""
    # un pie con la clase «fuera» marca un dibujo mío (no del examen ni del paper): nunca entra en el enunciado
    FIG = r'(?:(?:\[\[IMG[^\]]*\]\]|<table class="imgs">(?:(?!</table>).)*</table>)(?!\s*<p class="cap[^"]*fuera)\s*(?:<p class="cap[^"]*">(?:(?!</p>).)*</p>\s*)*)'
    FIG = r'(?:' + FIG + r'|\*Paper:\*[^\n]*\n\s*)'
    # cerrar-figura-reabrir → una sola caja
    md = re.sub(r'\n</div>\s*\n(' + FIG + r'+)\s*<div class="enun" markdown="1">\n', lambda m: '\n\n' + m.group(1).strip() + '\n\n', md, flags=re.S)
    # figura justo detrás del cierre → dentro
    md = re.sub(r'(<div class="enun" markdown="1">(?:(?!</div>).)*?)\n</div>\s*\n(' + FIG + r'+)', lambda m: m.group(1) + '\n\n' + m.group(2).strip() + '\n</div>\n\n', md, flags=re.S)
    def mark(m):
        rest = md[m.end():].lstrip()
        if not rest or rest.startswith('#') or rest.startswith('<div class="newpage"') or rest.startswith('<div class="enun"'):
            return m.group(0)
        return m.group(0) + '\n\n<p class="resol">RESOLUCIÓN</p>\n\n'
    out, pos = [], 0
    for m in re.finditer(r'<div class="enun" markdown="1">(?:(?!</div>).)*?\n</div>\n', md, flags=re.S):
        out.append(md[pos:m.start()]); out.append(mark(m)); pos = m.end()
    out.append(md[pos:])
    return ''.join(out)


NOSHRINK = set()


def _html(src, base, scales, moves=(), pages=None):
    md = _enun_md(open(src, encoding='utf-8').read())
    if '[[TOC]]' in md:
        md = md.replace('[[TOC]]', _toc(_titles(md), pages), 1)
    # [[IMG ruta 80% fija]]: imagen con etiquetas que no se debe encoger (si no cabe, se mueve)
    fijas = set(os.path.basename(m) for m in re.findall(r'\[\[IMG\s+(\S+)\s+\S+\s+fija\]\]', md))
    md = re.sub(r'(\[\[IMG\s+\S+\s+\S+)\s+fija\]\]', r'\1]]', md)
    h = build2.md_to_html(md, base)
    h = h.replace(build2.CSS, CSS, 1)
    # fuentes en local (fonts/), para no depender de la red al imprimir
    h = re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis.com[^>]*>', '<link rel="stylesheet" href="fonts/fonts.css">', h)
    h = _figblocks(h)
    h = _keep(h)
    # enunciado corto y sin figura: no se parte entre dos páginas
    def _corto(m):
        body = m.group(0)
        if '<img' in body or len(re.sub(r'<[^>]+>', '', body)) > 900: return body
        return body.replace('<div class="enun">', '<div class="enun corto">', 1)
    h = re.sub(r'<div class="enun">(?:(?!<div class="enun">).)*?</div>\s*(?=<p class="resol"|<h|<div class="newpage")', _corto, h, flags=re.S)
    # párrafo que es solo un título en negrita («**P4 · …**»): nunca solo al pie
    h = re.sub(r'<p>(<strong>[^<]{1,90}</strong>)</p>', r'<p class="lead">\1</p>', h)
    # la etiqueta ENUNCIADO va dentro del primer párrafo: así nunca se queda sola (con el título) al pie de página
    h = re.sub(r'(<div class="enun">\s*(?:<div class="keep">\s*)?(?:<h[1-6][^>]*>.*?</h[1-6]>\s*)?<p(?: class="lead")?>)', r'\1<span class="enlab">ENUNCIADO</span><br>', h)
    h = re.sub(r'(<div class="enun">)(?!\s*(?:<div class="keep">\s*)?(?:<h[1-6][^>]*>.*?</h[1-6]>\s*)?<p(?: class="lead")?><span class="enlab">)', r'\1<span class="enlab">ENUNCIADO</span>', h)
    # un título de ejercicio (h4-h6) justo antes de una figura va dentro del bloque: no se queda solo al final de la página
    h = re.sub(r'(<h([456])[^>]*>(?:(?!<h\d|<p|<div|</h).)*</h\2>)\s*<div class="fig">', lambda m: '<div class="fig">' + m.group(1).replace('<h' + m.group(2), '<h' + m.group(2) + ' style="text-align:left"', 1), h, flags=re.S)
    # figuras demasiado grandes para el hueco: se pasan detrás del párrafo siguiente (el texto rellena la página)
    for k in sorted(moves, reverse=True):
        h = _move_after_next(h, k)
    # cada <img> lleva su número; si el ajuste automático la encoge, se le cambia el ancho
    k = [-1]
    fixed = set()
    def num(m):
        k[0] += 1
        t = m.group(0)
        src_ = re.search(r'src="([^"]+)"', t)
        if src_ and os.path.basename(src_.group(1)) in fijas:
            fixed.add(k[0])
        if src_ and '_casos' in src_.group(1):  # figuras de «casos típicos»: letra pequeña, nunca se encogen
            NOSHRINK.add(k[0])
        sc = scales.get(k[0])
        if sc:
            t = re.sub(r'width:\s*(\d+(?:\.\d+)?)%', lambda w: 'width:%.1f%%' % (float(w.group(1)) * sc), t, count=1)
        return t
    h = re.sub(r'<img [^>]*>', num, h)
    # los párrafos largos (más de unas 6 líneas) se pueden partir entre páginas, para no dejar huecos
    h = re.sub(r'<p>((?:(?!</p>).){700,}?)</p>', lambda m: '<p class="long">' + m.group(1) + '</p>', h, flags=re.S)
    return h, k[0] + 1, fixed


def _keep(h):
    """La frase que presenta algo (acaba en «:») va en el mismo bloque que la lista, tabla o figura que presenta,
    y los títulos que tiene justo encima entran también: nunca se queda «…como estas:» al pie de una página."""
    nxt = r'(?:<(?P<tg>ul|ol|table)\b(?:(?!<(?P=tg)\b).)*?</(?P=tg)>|<div class="fig">(?:(?!<div class="fig">).)*?</div>(?=\s*(?:\n|$))|<div class="fml">(?:(?!</div>).)*</div>|<div class="(?:idea|warn)">(?:(?!</div>).)*</div>|<p>(?:(?!</p>).)*</p>)'
    pat = re.compile(r'((?:<h[1-6][^>]*>(?:(?!</h[1-6]>).)*</h[1-6]>\s*)*)(<p>(?:(?!</p>|<p[ >]).)*?:\s*(?:</strong>|</em>|</b>)?\s*</p>)\s*(' + nxt + ')', re.S)
    def rep(m):
        blk = m.group(3)
        w = re.search(r'width:\s*(\d+(?:\.\d+)?)%', blk) if blk.startswith('<div class="fig"') else None
        tg = m.group('tg')
        if tg in ('ul', 'ol') and len(re.sub(r'<[^>]+>', '', blk)) > 1800:
            # lista larga: la frase va atada al primer punto y la lista sigue después
            mm = re.match(r'(<(ul|ol)[^>]*>\s*<li>.*?</li>)(.*)', blk, re.S)
            if mm:
                rest = mm.group(3)
                cont = '<%s%s>' % (tg, ' start="2"' if tg == 'ol' else '') + rest if rest.strip() != '</%s>' % tg else ''
                return '<div class="keep">' + m.group(1) + m.group(2) + mm.group(1) + '</%s></div>' % tg + cont
        if len(re.sub(r'<[^>]+>', '', blk)) > 1800 or (w and float(w.group(1)) > 100) or (tg == 'table' and len(re.sub(r'<[^>]+>', '', blk)) > 450):
            # bloque muy largo o figura muy grande: no cabe atado; la frase solo pide no quedarse sola al pie
            return m.group(1) + m.group(2).replace('<p>', '<p class="lead">', 1) + '\n' + blk
        return '<div class="keep">' + m.group(1) + m.group(2) + blk + '</div>'
    h = pat.sub(rep, h)
    # enunciado en cita que acaba en «…:» seguido de su figura (ejercicios «describe la estructura»)
    bq = re.compile(r'(<blockquote>(?:(?!</blockquote>).){0,1500}?:\s*(?:</strong>)?\s*</p>\s*</blockquote>)\s*(<div class="fig">(?:(?!<div class="fig">).)*?</div>(?=\s*(?:\n|$)))', re.S)
    h = bq.sub(lambda m: '<div class="keep">' + m.group(1) + m.group(2) + '</div>', h)
    # un título nunca se queda solo al pie: va atado a su primer párrafo si este no es muy largo
    hp = re.compile(r'(?<!<div class="keep">)((?:<h[2-6][^>]*>(?:(?!</h[1-6]>).)*</h[2-6]>\s*)+)(<p>(?:(?!</p>|<p[ >]).)*</p>)', re.S)
    return hp.sub(lambda m: ('<div class="keep">' + m.group(1) + m.group(2) + '</div>') if len(re.sub(r'<[^>]+>', '', m.group(2))) <= 1400 else m.group(0), h)


def _figblocks(h):
    """Une en un solo bloque de figura (que no se parte entre páginas): las imágenes en línea de párrafos seguidos
    (en filas, si sus anchos suman ≤ 100 %), o la imagen de un div.fig, más su pie de figura si va justo detrás."""
    WID = re.compile(r'width:(\d+(?:\.\d+)?)%')
    parts = re.split(r'(\n\s*\n|\n(?=<p|<div))', h)
    out, i = [], 0
    def only_spans(x):
        x = x.strip()
        return x.startswith('<p><span class="fig"') and x.endswith('</span></p>') and '</p>' not in x[:-4]
    while i < len(parts):
        x = parts[i]
        if only_spans(x):
            spans = []
            while i < len(parts) and (only_spans(parts[i]) or not parts[i].strip()):
                spans += re.findall(r'<span class="fig".*?</span>', parts[i], re.S); i += 1
            rows, cur, w = [], [], 0.0
            for sp in spans:
                ww = float(WID.search(sp).group(1))
                if cur and w + ww > 100.5:
                    rows.append(cur); cur, w = [], 0.0
                cur.append(sp); w += ww
            rows.append(cur)
            blk = '<div class="fig">' + ''.join('<div>' + ' '.join(r) + '</div>' for r in rows)
            j = i
            while j < len(parts) and not parts[j].strip():
                j += 1
            if j < len(parts) and parts[j].strip().startswith('<p class="cap">') and len(re.sub(r'<[^>]+>', '', parts[j])) < 330:
                blk += parts[j].strip(); i = j + 1
            out.append('\n\n' + blk + '</div>\n\n'); continue
        xs = x.strip()
        if xs.startswith('<div class="fig"><img') and xs.endswith('</div>'):
            j = i + 1
            while j < len(parts) and not parts[j].strip():
                j += 1
            if j < len(parts) and parts[j].strip().startswith('<p class="cap">') and len(re.sub(r'<[^>]+>', '', parts[j])) < 330:
                out.append('\n\n' + xs[:-6] + parts[j].strip() + '</div>\n\n'); i = j + 1; continue
        out.append(x); i += 1
    return ''.join(out)


def _move_after_next(h, k):
    imgs = [m.start() for m in re.finditer(r'<img ', h)]
    if k >= len(imgs):
        return h
    i = imgs[k]
    st = h.rfind('<div class="fig">', 0, i)
    if st < 0 or -1 < h.find('</div>\n\n', st) < i:
        return h
    en = h.find('</div>\n\n', i)
    if en < 0:
        return h
    en += len('</div>')
    # la imagen k tiene que ser la primera del bloque (si no, ya se movió con la anterior)
    if h.count('<img ', st, i) != 0:
        return h
    m = re.match(r'\s*(<(p|ul|ol)>.*?</\2>)', h[en:], re.S)
    if not m or '<img' in m.group(1) or 'class="cap"' in m.group(1):
        return h
    blk = h[st:en]
    return h[:st] + m.group(1) + '\n' + blk + h[en + m.end():]


def _print(html_path, tmp):
    subprocess.run([build2.CHROME, *build2.CHROME_EXTRA, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                    '--virtual-time-budget=30000', '--allow-file-access-from-files',
                    '--print-to-pdf=' + tmp, 'file://' + html_path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=600)


def _gaps(doc, nimg):
    """Páginas que se quedan a medias porque la figura siguiente no cabe. Devuelve {img: escala}."""
    TOP, BOT = 74, doc[0].rect.height - 80
    places = []  # (página, y0, y1, h) de cada imagen, en orden de lectura
    for i, pg in enumerate(doc):
        info = sorted(pg.get_image_info(), key=lambda d: (round(d['bbox'][1]), d['bbox'][0]))
        places += [(i, d['bbox'][1], d['bbox'][3]) for d in info]
    if len(places) != nimg:
        return None
    out = {}
    for i in range(len(doc) - 1):
        pg, nx = doc[i], doc[i + 1]
        blocks = [b for b in pg.get_text('blocks') if TOP - 5 < b[1] < BOT + 5]
        last = max([b[3] for b in blocks] + [p[2] for p in places if p[0] == i] + [TOP])
        gap = BOT - last
        if gap < 90:
            continue
        nxt = [(k, p) for k, p in enumerate(places) if p[0] == i + 1]
        if not nxt:
            continue
        k, (_, y0, y1) = nxt[0]
        if y0 > TOP + 160:  # la figura no es lo primero de la página siguiente
            continue
        above = y0 - TOP
        cap_h = 0  # pie de figura: letra pequeña (8 pt) justo debajo de la imagen
        for b in nx.get_text('dict')['blocks']:
            for ln in b.get('lines', []):
                sz = max((sp['size'] for sp in ln['spans']), default=99)
                if sz < 9.5 and y1 - 2 < ln['bbox'][1] < y1 + 14 + cap_h:
                    cap_h = min(max(cap_h, ln['bbox'][3] - y1), 48)
        need = (y1 - y0)
        room = gap - above - cap_h - 30
        s = room / need
        if 0.5 <= s < 1:
            out[k] = s
        elif s < 0.5 and gap > 150:
            # no cabe ni encogida a la mitad: se encoge también la figura más grande de esta página
            prev = [(kk, p[2] - p[1]) for kk, p in enumerate(places) if p[0] == i]
            if prev:
                kk, hh = max(prev, key=lambda t: t[1])
                sp = (hh - (need * 0.6 - room)) / hh
                if sp >= 0.6:
                    out[k] = 0.6; out[kk] = sp
                    continue
            out[k] = 'move'
    return out


def main(src, pdf):
    base = os.path.splitext(os.path.basename(src))[0]
    html = os.path.join(build2.O, 'emm_' + base + '.html')
    tmp = pdf + '.tmp.pdf'
    scales, moves = {}, set()
    titles = _titles(open(src, encoding='utf-8').read())
    pages = None
    for it in range(6):  # ajuste automático: encoger la figura que deja una página a medias
        h, nimg, fixed = _html(src, base, scales, moves, pages)
        open(html, 'w', encoding='utf-8').write(h)
        _print(html, tmp)
        doc = pymupdf.open(tmp)
        used, pages = pages, _pages(doc, titles)
        new = _gaps(doc, nimg)
        if not new or it == 5:
            break
        for k, s in new.items():
            # nunca se mueven figuras (desordena la lectura): solo se encogen, con un mínimo
            if s == 'move':
                continue
            if k in NOSHRINK:
                continue
            lim = 0.5
            if scales.get(k, 1) * s >= lim:
                scales[k] = scales.get(k, 1) * s
        doc.close()
    for _ in range(2):  # el índice necesita los números de página definitivos
        if pages == used:
            break
        doc.close()
        h, nimg, fixed = _html(src, base, scales, moves, pages)
        open(html, 'w', encoding='utf-8').write(h)
        _print(html, tmp)
        doc = pymupdf.open(tmp)
        used, pages = pages, _pages(doc, titles)
    col = tuple(int(LINE[i:i + 2], 16) / 255 for i in (1, 3, 5))
    for i, page in enumerate(doc):
        r = page.rect
        if i:  # línea de arriba (la primera página no la lleva, como en los apuntes de Javier)
            page.draw_line((72, 48), (r.width - 72, 48), color=col, width=3)
        page.draw_line((72, r.height - 58), (r.width - 72, r.height - 58), color=col, width=3)
        page.insert_text((74, r.height - 40), str(i + 1), fontsize=10, color=(0, 0, 0))
    os.makedirs(os.path.dirname(os.path.abspath(pdf)), exist_ok=True)
    doc.save(pdf, garbage=3, deflate=True)
    os.remove(tmp)
    print(pdf, doc.page_count, 'páginas;', len(scales), 'figuras encogidas para no dejar páginas a medias')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
