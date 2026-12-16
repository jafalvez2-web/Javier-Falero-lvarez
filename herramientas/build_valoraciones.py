"""Valoraciones desde cero (Tema 10), con el ácido malónico del Seminario 5.
Fuente: herramientas/valoraciones/valoraciones.md · dibujos: herramientas/valoraciones/figs.py
Salida: tema10/apuntes/Valoraciones_desde_cero.pdf
Uso: python herramientas/build_valoraciones.py
"""
import os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
sys.path.insert(0, os.path.join(H, 'valoraciones'))
import build2, pymupdf
import build_t7_planteamientos as B
import figs

SRC = os.path.join(H, 'valoraciones', 'valoraciones.md')
PDF = os.path.join(os.path.dirname(H), 'tema10', 'apuntes', 'Valoraciones_desde_cero.pdf')


def main():
    for k, f in figs.FIGS.items():
        open(os.path.join(H, 'img', f'val_{k}.svg'), 'w', encoding='utf-8').write(f())
    text = open(SRC, encoding='utf-8').read()
    B._es_ec = lambda x: '→' in x and '+' in x and not re.search(r'[a-záéíóúñ]{4,}|=|pK|pH', x)
    text = B.reacciones(text.replace('⇌', '→﻿')).replace('→﻿', '⇌')
    text = B.subindices(text)
    page = os.path.join(H, 'Valoraciones_desde_cero.html')
    open(page, 'w', encoding='utf-8').write(build2.md_to_html(text, 'Valoraciones desde cero'))
    subprocess.run([build2.CHROME, *build2.CHROME_EXTRA, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                    '--virtual-time-budget=30000', '--allow-file-access-from-files',
                    '--print-to-pdf=' + PDF, 'file:///' + page.replace('\\', '/')],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)
    doc = pymupdf.open(PDF)
    for i, pg in enumerate(doc):
        if i:
            pg.insert_text((pg.rect.width / 2 - 8, pg.rect.height - 18), str(i + 1), fontsize=8.5, color=(.35, .35, .35))
    tmp = PDF + '.tmp'
    doc.save(tmp, garbage=3, deflate=True); doc.close(); os.replace(tmp, PDF)
    print(PDF, pymupdf.open(PDF).page_count, 'páginas')


if __name__ == '__main__':
    main()
