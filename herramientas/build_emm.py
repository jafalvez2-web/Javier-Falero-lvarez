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
blockquote {{ margin: 8pt 0 12pt; padding: 4pt 12pt; border-left: 3pt solid {LINE}; background: #faf6f0; }}
.fig {{ text-align: center; margin: 8pt 0; page-break-inside: avoid; }}
.fig img {{ max-width: 100%; }}
.enun {{ background: #f4f1ec; border-radius: 3pt; padding: 5pt 10pt; margin: 6pt 0; }}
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


def main(src, pdf):
    base = os.path.splitext(os.path.basename(src))[0]
    html = os.path.join(build2.O, 'emm_' + base + '.html')
    h = build2.md_to_html(open(src, encoding='utf-8').read(), base)
    h = h.replace(build2.CSS, CSS, 1)
    # fuentes en local (fonts/), para no depender de la red al imprimir
    h = re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis.com[^>]*>', '<link rel="stylesheet" href="fonts/fonts.css">', h)
    open(html, 'w', encoding='utf-8').write(h)
    tmp = pdf + '.tmp.pdf'
    subprocess.run([build2.CHROME, *build2.CHROME_EXTRA, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                    '--virtual-time-budget=30000', '--allow-file-access-from-files',
                    '--print-to-pdf=' + tmp, 'file://' + html], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=600)
    doc = pymupdf.open(tmp)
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
    print(pdf, doc.page_count, 'páginas')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
