"""Seminario 5 (Temas 10 y 11), grupo A, resuelto: herramientas/fuentes_md/seminario5/sem5_A.md -> seminario5/Seminario5_GrupoA_resuelto.pdf

Usa el mismo estilo que el Tema 7 (CSS, [[PLAN]], recuadros de reacciones, pasos ①…, RESULTADO)
importando las funciones de build_t7_planteamientos.py. Dibujos: labspecs_sem5.py.
Uso: python herramientas/build_sem5.py
"""
import os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import build2, pymupdf
import build_t7_planteamientos as B
import labspecs_sem5

SRC = os.path.join(H, 'fuentes_md', 'seminario5', 'sem5_A.md')
PDF = os.path.join(os.path.dirname(H), 'seminario5', 'Seminario5_GrupoA_resuelto.pdf')


def main():
    for k, f in labspecs_sem5.D.items():
        open(os.path.join(H, 'img', f'sem5_{k}.svg'), 'w', encoding='utf-8').write(f())
    text = B.reacciones(open(SRC, encoding='utf-8').read().replace('⇌', '→\ufeff')).replace('→\ufeff', '⇌')
    text = re.sub(r'\[\[PLAN\n(.*?)\n\]\]', lambda m: B.plan_html(m.group(1)), text, flags=re.S)
    text = re.sub(r'^\*\*([①-⑳][^*]*)\*\*(.*)$',
                  lambda m: f'<p class="paso">{m.group(1)}<span style="font-weight:400;color:#111">{re.sub(r"[*][*](.+?)[*][*]", r"<b>\1</b>", m.group(2))}</span></p>', text, flags=re.M)
    text = re.sub(r'^RESULTADO: (.*)$', lambda m: f'<div class="res" markdown="1">Resultado: {m.group(1)}</div>', text, flags=re.M)
    page = os.path.join(H, 'Seminario5_GrupoA.html')
    open(page, 'w', encoding='utf-8').write(build2.md_to_html(text, 'Seminario 5 · Grupo A'))
    os.makedirs(os.path.dirname(PDF), exist_ok=True)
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
