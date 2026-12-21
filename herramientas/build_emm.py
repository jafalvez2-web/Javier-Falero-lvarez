"""PDF de apuntes de Estructura de Macromoléculas (mismo estilo que los de Química).
Uso: python build_emm.py fuentes_md/emm/T01_proteinas.md ../macromoleculas/apuntes/Tema01_Proteinas_estructura.pdf
Imágenes: [[IMG img/emm01/archivo.png 60%]] (rutas relativas a herramientas/).
"""
import os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build2, pymupdf

EXTRA_CSS = """
.ej { border: 1.5px solid #7209b9; border-radius: 4px; padding: 4px 10px; margin: 8px 0; background: #fbf7fe; page-break-inside: avoid; }
.ok { border-left: 4px solid #09b909; background: #f3fbf3; padding: 4px 10px; margin: 6px 0; }
.warn { border-left: 4px solid #e0a100; background: #fff8e6; padding: 4px 10px; margin: 6px 0; }
.grid2 img, .grid3 img { width: 100%; }
table.imgs { border: none; } table.imgs td { border: none; width: 33%; text-align: center; padding: 2px; } table.imgs img { width: 100%; } table.imgs .lbl { font-weight: bold; color: #7209b9; font-size: 10pt; }
.cap { font-size: 8.6pt; color: #444; text-align: center; margin-top: -4px; }
"""

def main(src, pdf):
    base = os.path.splitext(os.path.basename(src))[0]
    html = os.path.join(build2.O, 'emm_' + base + '.html')
    h = build2.md_to_html(open(src, encoding='utf-8').read(), base)
    h = h.replace('</style>', EXTRA_CSS + '</style>', 1)
    open(html, 'w', encoding='utf-8').write(h)
    tmp = pdf + '.tmp.pdf'
    subprocess.run([build2.CHROME, *build2.CHROME_EXTRA, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                    '--virtual-time-budget=30000', '--allow-file-access-from-files',
                    '--print-to-pdf=' + tmp, 'file://' + html], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=600)
    doc = pymupdf.open(tmp)
    for i, page in enumerate(doc):
        if i == 0:
            continue
        r = page.rect
        page.insert_text((r.width / 2 - 8, r.height - 20), str(i + 1), fontsize=9, color=(0.35, 0.35, 0.35))
    os.makedirs(os.path.dirname(os.path.abspath(pdf)), exist_ok=True)
    doc.save(pdf, garbage=3, deflate=True)
    os.remove(tmp)
    print(pdf, doc.page_count, 'páginas')

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
