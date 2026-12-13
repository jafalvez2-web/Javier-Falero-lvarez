"""Tema 9 · Equilibrio químico, con planteamientos en flechas (como Tema7_Planteamientos.pdf).

Fuentes: herramientas/fuentes_md/tema9_planteamientos/*.md (en orden alfabético):
  00_intro.md (la teoría va DENTRO de cada tipo y cada pregunta de teoría de examen detrás
  del problema que la ilustra), 20_problemas_AB.md y
  30_problemas_CD.md (P9-1…P9-12 por tipo, cada tipo con «lo que necesitas saber» y su
  historia momento a momento).
@@SEM4_A2@@, @@SEM4_A3@@ y @@SEM4_A4@@ se sustituyen por los problemas del Seminario 4.
Dibujos: labspecs_t9.py -> img/t9_*.svg
Salida: tema8/apuntes/Tema9_Planteamientos.pdf
Uso:    python herramientas/build_t9_planteamientos.py
"""
import glob, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import build2, pymupdf
import build_t7_planteamientos as B
import labspecs_t9

SRC = os.path.join(H, 'fuentes_md', 'tema9_planteamientos')
SEM4 = os.path.join(H, 'fuentes_md', 'seminario4', 'sem4_A.md')
PDF = os.path.join(os.path.dirname(H), 'tema9', 'apuntes', 'Tema9_Planteamientos.pdf')


def sem4(k):
    """Problema Ak del Seminario 4 sin su título ni su dibujo (el dibujo t9 va antes)."""
    s = open(SEM4, encoding='utf-8').read()
    a = s.index(f'## A{k} ')
    a = s.index('\n', a) + 1
    b = s.find(f'\n## A{k + 1} ')
    s = s[a:b if b > 0 else len(s)]
    s = re.sub(r'^\[\[IMG img/sem4_A\d\.svg[^\]]*\]\]\n', '', s, flags=re.M)
    s = s.replace('(2.ª convocatoria de 2018: el agua',
                  '(1.ª convocatoria, 5 de febrero de 2018: es el P9-5; el agua')
    return s.strip()


def main():
    for k, f in labspecs_t9.D.items():
        open(os.path.join(H, 'img', f't9_{k}.svg'), 'w', encoding='utf-8').write(f())
    text = '\n\n'.join(open(p, encoding='utf-8').read().strip() for p in sorted(glob.glob(os.path.join(SRC, '*.md'))))
    for k in (2, 3, 4):
        text = text.replace(f'@@SEM4_A{k}@@', sem4(k))
    B._es_ec = lambda x: '→' in x and ('+' in x or 'agua)' in x)
    text = B.reacciones(text.replace('⇌', '→﻿')).replace('→﻿', '⇌')
    text = re.sub(r'\[\[PLAN\n(.*?)\n\]\]', lambda m: B.plan_html(m.group(1)), text, flags=re.S)
    text = re.sub(r'^\*\*([①-⑳][^*]*)\*\*(.*)$',
                  lambda m: f'<p class="paso">{m.group(1)}<span style="font-weight:400;color:#111">{re.sub(r"[*][*](.+?)[*][*]", r"<b>\1</b>", m.group(2))}</span></p>', text, flags=re.M)
    text = re.sub(r'^RESULTADO: (.*)$', lambda m: f'<div class="res" markdown="1">Resultado: {m.group(1)}</div>', text, flags=re.M)
    text = B.subindices(text)
    page = os.path.join(H, 'Tema9_Planteamientos.html')
    open(page, 'w', encoding='utf-8').write(build2.md_to_html(text, 'Tema 9 · Equilibrio químico'))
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
