"""Tema 10 · Equilibrio ácido-base, con planteamientos en flechas (como Tema9_Planteamientos.pdf).

Fuentes: herramientas/fuentes_md/tema10_planteamientos/*.md (en orden alfabético):
  00_intro.md, 20…50_problemas_*.md (la teoría de las diapositivas va DENTRO de cada tipo y cada
  pregunta de teoría de examen va justo detrás del problema que la ilustra)
  (P10-1…P10-65 en 4 tipos A–D, cada tipo con su teoría desde cero, herramientas e historia
  momento a momento) y 60_avisos.md (problemas que van al Tema 11).
Dibujos: labspecs_t10.py -> img/t10_*.svg (las curvas de valoración se calculan de verdad)
Salida: tema10/apuntes/Tema10_Planteamientos.pdf
Uso:    python herramientas/build_t10_planteamientos.py
"""
import glob, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import build2, pymupdf
import build_t7_planteamientos as B
import labspecs_t10

SRC = os.path.join(H, 'fuentes_md', 'tema10_planteamientos')
PDF = os.path.join(os.path.dirname(H), 'tema10', 'apuntes', 'Tema10_Planteamientos.pdf')


def main():
    for k, f in labspecs_t10.D.items():
        open(os.path.join(H, 'img', f't10_{k}.svg'), 'w', encoding='utf-8').write(f())
    text = '\n\n'.join(open(p, encoding='utf-8').read().strip() for p in sorted(glob.glob(os.path.join(SRC, '*.md'))))
    B._es_ec = lambda x: '→' in x and '+' in x and not re.search(r'[a-záéíóúñ]{4,}|=|pK|pH', x)
    text = B.reacciones(text.replace('⇌', '→﻿')).replace('→﻿', '⇌')
    text = re.sub(r'\[\[PLAN\n(.*?)\n\]\]', lambda m: B.plan_html(m.group(1)), text, flags=re.S)
    text = re.sub(r'^\*\*([①-⑳][^*]*)\*\*(.*)$',
                  lambda m: f'<p class="paso">{m.group(1)}<span style="font-weight:400;color:#111">{re.sub(r"[*][*](.+?)[*][*]", r"<b>\1</b>", m.group(2))}</span></p>', text, flags=re.M)
    text = re.sub(r'^RESULTADO: (.*)$', lambda m: f'<div class="res" markdown="1">Resultado: {m.group(1)}</div>', text, flags=re.M)
    text = B.subindices(text)
    page = os.path.join(H, 'Tema10_Planteamientos.html')
    open(page, 'w', encoding='utf-8').write(build2.md_to_html(text, 'Tema 10 · Equilibrio ácido-base'))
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
