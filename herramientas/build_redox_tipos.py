"""Redox del Tema 7 · los 7 tipos explicados momento a momento.
Fuente: herramientas/redox_tipos/redox_tipos.md · dibujos: herramientas/redox_tipos/figs.py
Salida: tema7/apuntes/Redox_T7_tipos.pdf
Uso: python herramientas/build_redox_tipos.py
"""
import os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
sys.path.insert(0, os.path.join(H, 'redox_tipos'))
import build2, pymupdf
import build_t7_planteamientos as B
import figs

SRC = os.path.join(H, 'redox_tipos', 'redox_tipos.md')
PDF = os.path.join(os.path.dirname(H), 'tema7', 'apuntes', 'Redox_T7_tipos.pdf')


def main():
    for k, f in figs.FIGS.items():
        open(os.path.join(H, 'img', f'redox_{k}.svg'), 'w', encoding='utf-8').write(f())
    import numeracion
    gen = dict(re.findall(r'^@@ (\d)\n(.+?)(?=\n@@ |\Z)', open(os.path.join(H, 'redox_tipos', 'tipos_general.md'), encoding='utf-8').read(), flags=re.M | re.S))
    src = re.sub(r'\[\[GENERAL (\d)\]\]', lambda m: '### Este tipo, en general\n\n' + gen[m.group(1)].strip(), open(SRC, encoding='utf-8').read())
    det = dict(re.findall(r'^@@ (\S+)\n(.+?)(?=\n@@ |\Z)', open(os.path.join(H, 'redox_tipos', 'detalles.md'), encoding='utf-8').read(), flags=re.M | re.S))
    src = re.sub(r'^(\*\*Ejemplo: (P7-6\.\d+)\*\*.*)$', lambda m: m.group(1) + '\n\n**Los detalles del enunciado, uno a uno:**\n\n' + det.get(m.group(2), '').strip(), src, flags=re.M)
    src = src.replace('### Los 7 tipos, de un vistazo', det['GLOSARIO'].strip().replace('### ', '## ', 1) + '\n\n### Los 7 tipos, de un vistazo', 1)
    text = B.reacciones(numeracion.renum(src, cortos=True))
    text = re.sub(r'\[\[PLAN\n(.*?)\n\]\]', lambda m: B.plan_html(m.group(1)), text, flags=re.S)
    text = re.sub(r'^\*\*([①-⑳][^*]*)\*\*(.*)$',
                  lambda m: f'<p class="paso">{m.group(1)}<span style="font-weight:400;color:#111">{re.sub(r"[*][*](.+?)[*][*]", r"<b>\1</b>", m.group(2))}</span></p>', text, flags=re.M)
    text = re.sub(r'^RESULTADO: (.*)$', lambda m: f'<div class="res" markdown="1">Resultado: {m.group(1)}</div>', text, flags=re.M)
    page = os.path.join(H, 'Redox_T7_tipos.html')
    open(page, 'w', encoding='utf-8').write(build2.md_to_html(text, 'Redox del Tema 7 · los 7 tipos'))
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
