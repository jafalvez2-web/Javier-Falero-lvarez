"""Piezas comunes de los repasos por tema (como Repaso_acido_base.pdf).

Cada repaso vive en herramientas/repaso_tN/ (repaso.md + figs.py) y se genera con
    python herramientas/build_repaso.py N
En repaso.md, [[INCLUIR P9-1]] mete el problema (o la pregunta de teoría T9-5.5) tal cual
está resuelto en los apuntes de Planteamientos del tema (con el recorte del enunciado del profesor).
"""
import glob, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import labspecs_t10 as L
from labspecs_t10 import t, fig, FW

GR = '#555'


def _caja(x, y, w, h, col, titulo, lineas, fondo='white', fs=10.5):
    o = [f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='8' fill='{fondo}' stroke='{col}' stroke-width='2'/>",
         t(x + 10, y + 19, titulo, 12, 'bold', col, 'start')]
    for i, l in enumerate(lineas):
        o.append(t(x + 10, y + 37 + i * 15, l, fs, 'normal', '#222', 'start'))
    return ''.join(o)


def esquema(num, titulo, col, cajas, arriba=None, ancho=False):
    """cajas = [(color, título, [líneas], [líneas del ejemplo]), …]. 2 por fila (o 1 si ancho)."""
    o = [L._cab(num, titulo, col)]
    y = 48
    if arriba:
        h = 26 + 15 * len(arriba[2])
        o.append(_caja(20, y, 680, h, arriba[0], arriba[1], arriba[2], '#f7f3ff'))
        y += h + 12
    por_fila = 1 if ancho else 2
    w = 680 if ancho else 335
    filas = [cajas[i:i + por_fila] for i in range(0, len(cajas), por_fila)]
    for fila in filas:
        hmax = 0
        for j, (c, tit, ls, ej) in enumerate(fila):
            ww = 680 if len(fila) == 1 else w
            x = 20 + j * 345
            ht = 30 + 15 * len(ls)
            he = 22 + 14.5 * len(ej) + 6
            h = ht + he + 8
            hmax = max(hmax, h)
        for j, (c, tit, ls, ej) in enumerate(fila):
            ww = 680 if len(fila) == 1 else w
            x = 20 + j * 345
            ht = 30 + 15 * len(ls)
            o.append(_caja(x, y, ww, hmax, c, tit, ls))
            o.append(f"<rect x='{x+6}' y='{y+ht}' width='{ww-12}' height='{hmax-ht-6}' rx='6' fill='#fffbe6' stroke='{c}' stroke-dasharray='4 3'/>")
            o.append(t(x + 12, y + ht + 16, 'EJEMPLO', 10.5, 'bold', c, 'start'))
            for k, l in enumerate(ej):
                o.append(t(x + 12, y + ht + 32 + k * 14.5, l, 9.6, 'bold' if k == len(ej) - 1 else 'normal', '#222', 'start'))
        y += hmax + 10
    return fig(y + 4, ''.join(o))


def tabla_reconocer(num, titulo, col, filas, xcol=470):
    """filas = [(«si el enunciado…», ejemplo, tipo, color)]."""
    o = [L._cab(num, titulo, col)]
    o.append(t(30, 62, 'Si en el enunciado ves…', 11.5, 'bold', '#333', 'start'))
    o.append(t(xcol, 62, 'Es…', 11.5, 'bold', '#333', 'start'))
    y = 72
    for a, b, c, cc in filas:
        o.append(f"<rect x='20' y='{y}' width='680' height='44' rx='6' fill='white' stroke='{cc}' stroke-width='1.6'/>")
        o.append(t(30, y + 18, a, 10.6, 'bold', '#222', 'start'))
        o.append(t(30, y + 35, b, 9.8, 'normal', '#555', 'start'))
        o.append(t(xcol, y + 27, c, 11, 'bold', cc, 'start'))
        y += 50
    return fig(y + 6, ''.join(o))


def extrae(texto, codigo):
    """Bloque «##### CODIGO · …» hasta el siguiente problema, pregunta o sección."""
    m = re.search(r'^##### ' + re.escape(codigo) + r' .*$', texto, flags=re.M)
    if not m:
        raise SystemExit(f'No encuentro {codigo}')
    resto = texto[m.end():]
    f = re.search(r'^(##### |#### (?!🧪)|## |### (?:Lo que cae|La teoría que necesitas|La historia|Antes de los problemas|Problemas de examen)|<div class="preg-aviso|<div class="newpage)', resto, flags=re.M)
    cuerpo = resto[:f.start() if f else len(resto)]
    cuerpo = re.sub(r'^### ', '##### ', cuerpo, flags=re.M)
    cuerpo = re.sub(r'^#### 🧪', '##### 🧪', cuerpo, flags=re.M)   # momentos del Tema 10 (dentro del problema)
    return '#### ' + m.group(0)[6:] + '\n' + cuerpo.rstrip() + '\n'


def ajuste(texto, codigo):
    """Solo el «Ajuste de la reacción, paso a paso» de un problema de redox del Tema 7."""
    b = extrae(texto, codigo)
    i = b.find('<p class="ajt">Ajuste')
    if i < 0:
        raise SystemExit(f'{codigo} no tiene ajuste')
    j = b.find('<p class="tipo">', i)
    return b[i:j if j > 0 else len(b)].rstrip() + '\n'


def construir(md, texto_planteamientos, figs, prefijo, pdf, titulo, es_ec=None):
    import build2, pymupdf
    import build_t7_planteamientos as B
    for k, f in figs.items():
        open(os.path.join(H, 'img', f'{prefijo}_{k}.svg'), 'w', encoding='utf-8').write(f())
    text = open(md, encoding='utf-8').read()
    text = re.sub(r'^\[\[INCLUIR (\S+)\]\]$', lambda m: extrae(texto_planteamientos, m.group(1)), text, flags=re.M)
    text = re.sub(r'^\[\[AJUSTE (\S+)\]\]$', lambda m: ajuste(texto_planteamientos, m.group(1)), text, flags=re.M)
    B._es_ec = es_ec or (lambda x: '→' in x and '+' in x and not re.search(r'[a-záéíóúñ]{4,}|=|pK|pH', x))
    text = B.reacciones(text.replace('⇌', '→﻿')).replace('→﻿', '⇌')
    text = re.sub(r'\[\[PLAN\n(.*?)\n\]\]', lambda m: B.plan_html(m.group(1)), text, flags=re.S)
    text = re.sub(r'^\*\*([①-⑳][^*]*)\*\*(.*)$',
                  lambda m: f'<p class="paso">{m.group(1)}<span style="font-weight:400;color:#111">{re.sub(r"[*][*](.+?)[*][*]", r"<b>\1</b>", m.group(2))}</span></p>', text, flags=re.M)
    text = re.sub(r'^RESULTADO: (.*)$', lambda m: f'<div class="res" markdown="1">Resultado: {m.group(1)}</div>', text, flags=re.M)
    text = B.subindices(text)
    page = os.path.join(H, os.path.basename(pdf).replace('.pdf', '.html'))
    html = build2.md_to_html(text, titulo)
    # las ecuaciones demasiado anchas se encogen ellas solas (si no, Chrome encoge la página entera al imprimir)
    html = html.replace('</body>', """<script>(function(){const b=document.body,old=b.style.width;b.style.width='176mm';document.querySelectorAll('.tex').forEach(d=>{const k=d.querySelector('.katex-html')||d;const disp=d.parentElement.clientWidth-24,need=k.scrollWidth;if(need>disp){d.style.fontSize=(100*disp/need*0.97).toFixed(1)+'%';}});b.style.width=old;})();</script>
</body>""")
    open(page, 'w', encoding='utf-8').write(html)
    os.makedirs(os.path.dirname(pdf), exist_ok=True)
    subprocess.run([build2.CHROME, *build2.CHROME_EXTRA, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                    '--virtual-time-budget=60000', '--allow-file-access-from-files',
                    '--print-to-pdf=' + pdf, 'file:///' + page.replace('\\', '/')],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=600)
    doc = pymupdf.open(pdf)
    for i, pg in enumerate(doc):
        if i:
            pg.insert_text((pg.rect.width / 2 - 8, pg.rect.height - 18), str(i + 1), fontsize=8.5, color=(.35, .35, .35))
    tmp = pdf + '.tmp'
    doc.save(tmp, garbage=3, deflate=True); doc.close(); os.replace(tmp, pdf)
    print(pdf, pymupdf.open(pdf).page_count, 'páginas')
    return page
