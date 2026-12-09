"""PDF de apuntes de orgánica con el estilo de Javier (títulos rojos, notas azules).
Uso: python org.py fuentes_md/organica/archivo.md ../organica/apuntes/salida.pdf"""
import sys, os, re, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build2, pymupdf

CSS = """
@page { size: A4; margin: 15mm 15mm 16mm 15mm; }
body { font-family: 'Open Sans', 'Liberation Sans', Arial, sans-serif; font-size: 10pt; line-height: 1.5; color: #111; }
h1 { font-size: 24pt; color: #d7191c; margin: 0 0 4px; border-bottom: 3px solid #d7191c; padding-bottom: 3px; }
h2 { font-size: 16pt; color: #d7191c; margin: 24px 0 8px; text-decoration: underline; text-underline-offset: 4px; page-break-after: avoid; }
h3 { font-size: 11pt; color: #fff; background: #d7191c; display: table; break-after: avoid; padding: 2px 10px; border-radius: 3px; margin: 18px 0 6px; letter-spacing: .6px; page-break-after: avoid; }
h4 { font-size: 11pt; color: #111; margin: 14px 0 4px; border-bottom: 1.5px solid #111; display: table; break-after: avoid; page-break-after: avoid; }
h5 { font-size: 10.5pt; color: #1d4ed8; margin: 12px 0 4px; page-break-after: avoid; }
.nota { color: #1d4ed8; }
.nota ul { margin: 2px 0; }
table { border-collapse: collapse; width: 100%; margin: 8px 0; font-size: 9.3pt; }
th { background: #fde8e8; color: #9b1114; border: 1px solid #e3b5b5; padding: 4px 6px; text-align: left; }
td { border: 1px solid #e3b5b5; padding: 4px 6px; vertical-align: top; }
blockquote { border-left: 4px solid #1d4ed8; background: #f3f6fe; margin: 8px 0; padding: 4px 10px; }
.aviso { border-left: 4px solid #e0a800; background: #fff8e1; padding: 4px 10px; margin: 8px 0; }
.enun { background: #f2f2f2; border-radius: 4px; padding: 5px 10px; margin: 6px 0; }
.fig { text-align: center; margin: 8px 0; page-break-inside: avoid; }
.fig img { max-width: 100%; }
.newpage { page-break-after: always; }
.portada { padding-top: 60mm; text-align: center; }
.portada h1 { border: none; font-size: 34pt; }
.portada p { font-size: 13pt; color: #1d4ed8; }
code { font-family: inherit; }
"""

def build(src, pdf, title='Orgánica'):
    html = build2.md_to_html(open(src, encoding='utf-8').read(), title)
    html = re.sub(r'<style>.*?</style>', '<style>' + CSS.replace('\\', '\\\\') + '</style>', html, flags=re.S)
    out = os.path.join(build2.O, os.path.splitext(os.path.basename(src))[0] + '.html')
    open(out, 'w', encoding='utf-8').write(html)
    subprocess.run([build2.CHROME, *build2.CHROME_EXTRA, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                    '--virtual-time-budget=20000', '--allow-file-access-from-files',
                    '--print-to-pdf=' + os.path.abspath(pdf), 'file://' + out],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)
    d = pymupdf.open(pdf)
    for i, page in enumerate(d):
        if i:
            r = page.rect
            page.insert_text((r.width / 2 - 4, r.height - 18), str(i + 1), fontsize=8.5, color=(0.4, 0.4, 0.4))
    d.saveIncr() if False else None
    tmp = pdf + '.tmp'; d.save(tmp, garbage=3, deflate=True); d.close(); os.replace(tmp, pdf)
    os.remove(out)
    print(pymupdf.open(pdf).page_count, 'páginas ->', pdf)

if __name__ == '__main__':
    build(sys.argv[1], sys.argv[2])
