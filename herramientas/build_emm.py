"""PDF de apuntes de Estructura de Macromoléculas, con el estilo de los apuntes de Javier
(TEMA_2_Javier.pdf: carta, Economica en el título, Open Sans en el texto, marrón #8c7252,
líneas color arena #cba67a arriba y abajo de cada página y el número abajo a la izquierda).

Uso (desde herramientas/):
  python build_emm.py fuentes_md/emm/T01_proteinas.md ../macromoleculas/apuntes/Tema01_Proteinas_estructura.pdf
Imágenes: [[IMG img/emm01/archivo.jpg 60%]] (rutas relativas a herramientas/).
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
.enun {{ margin: 6pt 0 8pt; }}
.newpage {{ page-break-before: always; }}
ul, ol {{ margin: 4pt 0; padding-left: 20pt; }}
li {{ margin: 2pt 0; }}
.idea {{ border: 1.3pt solid {LINE}; border-radius: 4pt; padding: 4pt 12pt; margin: 10pt 0; background: #fffdf9; page-break-inside: avoid; }}
.warn {{ border-left: 3pt solid #e0a100; background: #fff8e6; padding: 4pt 10pt; margin: 6pt 0; }}
table.imgs {{ border: none; }} table.imgs td {{ border: none; width: 33%; text-align: center; padding: 2pt; }}
table.imgs img {{ width: 100%; }} table.imgs .lbl {{ font-weight: bold; color: {BR}; font-size: 9.5pt; }}
.cap {{ font-size: 8pt; color: #666666; text-align: center; margin-top: -2pt; line-height: 1.4; }}
.tex {{ margin: 8pt auto; padding: 4pt 10pt; background: #f4ede3; border-radius: 3pt; width: fit-content; max-width: 100%; }}
"""


def _html(src, base, scales):
    h = build2.md_to_html(open(src, encoding='utf-8').read(), base)
    h = h.replace(build2.CSS, CSS, 1)
    # fuentes en local (fonts/), para no depender de la red al imprimir
    h = re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis.com[^>]*>', '<link rel="stylesheet" href="fonts/fonts.css">', h)
    # el pie de figura va DENTRO del bloque de la figura: nunca se separa de su imagen
    h = re.sub(r'(<div class="fig">(?:(?!</div>).)*?)</div>\s*(<p class="cap">.*?</p>)', r'\1\2</div>', h, flags=re.S)
    # cada <img> lleva su número; si el ajuste automático la encoge, se le cambia el ancho
    k = [-1]
    def num(m):
        k[0] += 1
        t = m.group(0)
        sc = scales.get(k[0])
        if sc:
            t = re.sub(r'width:\s*(\d+(?:\.\d+)?)%', lambda w: 'width:%.1f%%' % (float(w.group(1)) * sc), t, count=1)
        return t
    h = re.sub(r'<img [^>]*>', num, h)
    return h, k[0] + 1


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
        if gap < 110:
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
                if sz < 8.6 and y1 - 2 < ln['bbox'][1] < y1 + 15 + cap_h:
                    cap_h = max(cap_h, ln['bbox'][3] - y1)
        need = (y1 - y0)
        s = (gap - above - cap_h - 18) / need
        if 0.6 <= s < 1:
            out[k] = s
    return out


def main(src, pdf):
    base = os.path.splitext(os.path.basename(src))[0]
    html = os.path.join(build2.O, 'emm_' + base + '.html')
    tmp = pdf + '.tmp.pdf'
    scales = {}
    for it in range(6):  # ajuste automático: encoger la figura que deja una página a medias
        h, nimg = _html(src, base, scales)
        open(html, 'w', encoding='utf-8').write(h)
        _print(html, tmp)
        doc = pymupdf.open(tmp)
        new = _gaps(doc, nimg)
        if not new:
            break
        for k, s in new.items():
            scales[k] = scales.get(k, 1) * s
        doc.close()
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
