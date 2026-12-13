"""Tema 8 · Disoluciones, con planteamientos en flechas (como Tema7_Planteamientos.pdf).

Fuentes: herramientas/fuentes_md/tema8_planteamientos/*.md (en orden alfabético):
  00_intro.md (portada, índice, tipos, caja de herramientas), 20_problemas_ABC.md y
  30_problemas_DEFG.md (los 25 problemas de examen P8-1…P8-25, por tipo). No hay bloque de
  teoría aparte: la teoría va DENTRO de cada tipo y cada pregunta de teoría de examen va
  detrás del problema que la ilustra.
@@SEM4_A1@@ se sustituye por el problema A1 del Seminario 4 (fuentes_md/seminario4/sem4_A.md).
Dibujos: labspecs_t8.py -> img/t8_*.svg
Salida: tema8/apuntes/Tema8_Planteamientos.pdf
Uso:    python herramientas/build_t8_planteamientos.py
"""
import glob, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import build2, pymupdf
import build_t7_planteamientos as B
import labspecs_t8

SRC = os.path.join(H, 'fuentes_md', 'tema8_planteamientos')
SEM4 = os.path.join(H, 'fuentes_md', 'seminario4', 'sem4_A.md')
PDF = os.path.join(os.path.dirname(H), 'tema8', 'apuntes', 'Tema8_Planteamientos.pdf')


def sem4_a1():
    s = open(SEM4, encoding='utf-8').read()
    a = s.index('## A1 ')
    a = s.index('\n', a) + 1
    b = s.index('\n## A2 ')
    return s[a:b].strip().replace('img/sem4_A1.svg', 'img/t8_P8-11.svg')


def main():
    for k, f in labspecs_t8.D.items():
        open(os.path.join(H, 'img', f't8_{k}.svg'), 'w', encoding='utf-8').write(f())
    text = '\n\n'.join(open(p, encoding='utf-8').read().strip() for p in sorted(glob.glob(os.path.join(SRC, '*.md'))))
    text = text.replace('@@SEM4_A1@@', sem4_a1())
    text = B.reacciones(text.replace('⇌', '→﻿')).replace('→﻿', '⇌')
    text = re.sub(r'\[\[PLAN\n(.*?)\n\]\]', lambda m: B.plan_html(m.group(1)), text, flags=re.S)
    text = re.sub(r'^\*\*([①-⑳][^*]*)\*\*(.*)$',
                  lambda m: f'<p class="paso">{m.group(1)}<span style="font-weight:400;color:#111">{re.sub(r"[*][*](.+?)[*][*]", r"<b>\1</b>", m.group(2))}</span></p>', text, flags=re.M)
    text = re.sub(r'^RESULTADO: (.*)$', lambda m: f'<div class="res" markdown="1">Resultado: {m.group(1)}</div>', text, flags=re.M)
    text = B.subindices(text)
    page = os.path.join(H, 'Tema8_Planteamientos.html')
    open(page, 'w', encoding='utf-8').write(build2.md_to_html(text, 'Tema 8 · Disoluciones'))
    os.makedirs(os.path.dirname(PDF), exist_ok=True)
    subprocess.run([build2.CHROME, *build2.CHROME_EXTRA, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                    '--virtual-time-budget=60000', '--allow-file-access-from-files',
                    '--print-to-pdf=' + PDF, 'file:///' + page.replace('\\', '/')],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=600)
    doc = pymupdf.open(PDF)
    for i, pg in enumerate(doc):
        if i:
            pg.insert_text((pg.rect.width / 2 - 8, pg.rect.height - 18), str(i + 1), fontsize=8.5, color=(.35, .35, .35))
    tmp = PDF + '.tmp'
    doc.save(tmp, garbage=3, deflate=True); doc.close(); os.replace(tmp, PDF)
    print(PDF, pymupdf.open(PDF).page_count, 'páginas')


if __name__ == '__main__':
    main()
