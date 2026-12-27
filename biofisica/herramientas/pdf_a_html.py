"""Convierte los apuntes originales de Javier (PDF exportado del iPad) en HTML con títulos, párrafos, listas y negritas.
Uso: python3 pdf_a_html.py original.pdf > cuerpo.html
Reconoce: título de punto (letra 24, negrita) → h2; apartado (letra 19 marrón) → h3; números de página fuera."""
import sys, re, subprocess, tempfile, os, html
import xml.etree.ElementTree as ET

SUP = str.maketrans('0123456789+-', '⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻')

def leer(pdf):
    d = tempfile.mkdtemp()
    subprocess.run(['pdftohtml', '-xml', '-i', '-q', '-nodrm', pdf, os.path.join(d, 'x')], check=True)
    raw = open(os.path.join(d, 'x.xml'), encoding='utf-8', errors='replace').read()
    raw = re.sub(r'<!DOCTYPE[^>]*>', '', raw)
    return ET.fromstring(raw)

def runs(el):
    """Texto de un <text> con sus negritas: lista de (texto, negrita)."""
    out = []
    def walk(e, b):
        b2 = b or e.tag == 'b'
        if e.text:
            out.append((e.text, b2))
        for c in e:
            walk(c, b2)
            if c.tail:
                out.append((c.tail, b))
    walk(el, False)
    return out

def main(pdf):
    root = leer(pdf)
    fonts = {f.get('id'): (int(f.get('size')), f.get('color'), f.get('family')) for f in root.iter('fontspec')}
    lineas = []   # (página, top, left, tipo, [(texto, negrita)])
    for pg in root.iter('page'):
        n = int(pg.get('number'))
        H = int(pg.get('height'))
        items = []
        for t in pg.iter('text'):
            size, color, fam = fonts[t.get('font')]
            top, left, h = int(t.get('top')), int(t.get('left')), int(t.get('height'))
            txt = ''.join(x for x, _ in runs(t))
            if not txt.strip() and size != 17:
                continue
            if 'Economica' in fam and size <= 21 and top > H - 120:
                continue          # número de página
            if 'Economica' in fam and size == 21:
                continue
            if size >= 40:
                continue          # título del tema (ya está en la portada)
            items.append((top, left, h, size, color, runs(t)))
        # agrupar en líneas por 'top' (tolerancia: superíndices un poco más arriba)
        items.sort(key=lambda x: (x[0], x[1]))
        grupos = []
        for it in items:
            if grupos and abs(it[0] - grupos[-1][0][0]) <= 6 or (grupos and it[3] <= 12 and abs(it[0] - grupos[-1][0][0]) <= 12):
                grupos[-1].append(it)
            else:
                grupos.append([it])
        for g in grupos:
            g.sort(key=lambda x: x[1])
            main_ = max(g, key=lambda x: x[3])
            size, color = main_[3], main_[4]
            tipo = 'h2' if size >= 23 else ('h3' if size >= 19 and color != '#000000' else 'p')
            rr = []
            for it in g:
                if it[3] <= 12 and it[3] < size - 3:        # superíndice
                    rr += [(x.translate(SUP), b) for x, b in it[5]]
                else:
                    rr += it[5]
            lineas.append((n, g[0][0], g[0][1], tipo, rr, g[0][2]))
    # párrafos
    bloques = []
    prev = None
    for ln in lineas:
        n, top, left, tipo, rr, h = ln
        txt = ''.join(x for x, _ in rr).strip()
        if not txt:
            prev = None if tipo != 'p' else prev
            continue
        nuevo = True
        if prev and tipo == 'p' and prev[3] == 'p' and bloques and bloques[-1][0] == 'p':
            gap = top - prev[1] if n == prev[0] else None
            es_item = re.match(r'^\s*(●|•|-|\d+\.)\s', txt)
            if gap is not None and gap <= h * 1.75 and not es_item:
                nuevo = False
            if gap is None:   # cambio de página: sigue el párrafo si el anterior no terminó
                ult = ''.join(x for x, _ in bloques[-1][1]).rstrip()
                if ult and ult[-1] not in '.:;!?)' and not es_item:
                    nuevo = False
        if nuevo:
            bloques.append([tipo, list(rr)])
        else:
            bloques[-1][1] += [(' ', False)] + list(rr)
        prev = ln
    # html
    def fmt(rr):
        s, abierto = '', False
        for x, b in rr:
            x = html.escape(x)
            if b and not abierto and x.strip():
                s += '<b>'; abierto = True
            elif not b and abierto and x.strip():
                s += '</b>'; abierto = False
            s += x
        if abierto:
            s += '</b>'
        s = re.sub(r'\s+', ' ', s).replace('<b> ', ' <b>').replace(' </b>', '</b> ')
        s = s.replace('ﬁ', 'fi').replace('ﬂ', 'fl')
        return re.sub(r'</b>(\s*)<b>', r'\1', s).strip()
    out, lista = [], None
    for tipo, rr in bloques:
        t = fmt(rr)
        if tipo in ('h2', 'h3'):
            t = re.sub(r'</?b>', '', t).strip()
        m = re.match(r'^(●|•)\s*(.*)$', t) or (re.match(r'^(\d+)\.\s+(.*)$', t) if tipo == 'p' else None)
        if tipo == 'p' and m:
            kind = 'ul' if m.group(1) in '●•' else 'ol'
            if lista != kind:
                if lista:
                    out.append(f'</{lista}>')
                out.append(f'<{kind}>'); lista = kind
            out.append(f'<li>{m.group(2)}</li>')
            continue
        if lista:
            out.append(f'</{lista}>'); lista = None
        out.append(f'<{tipo}>{t}</{tipo}>')
    if lista:
        out.append(f'</{lista}>')
    print('\n'.join(out))

if __name__ == '__main__':
    main(sys.argv[1])
