"""Maquetación final de los apuntes de Biofísica (para subirlos a Wuolah).

- Quita el recuadro «Cómo están hechos estos apuntes».
- Pone un índice de contenidos al principio (secciones y apartados).
- Cada sección (h2) empieza en página nueva.
- Agrupa cada apartado (h3) con su texto de entrada y su primer dibujo para que no se separen
  de página; los dibujos, tablas y recuadros nunca se parten.
Es idempotente. Uso: python3 maquetar.py temaNN_apuntes.html [...]
"""
import re, sys

CSS = '''<style data-maquetar>
.indice{border-top:3px solid #c3a27a;border-bottom:3px solid #c3a27a;padding:3mm 0 2mm;margin:2mm 0 6mm;font-size:10.5pt;line-height:1.5;break-inside:avoid}
.indice .tit{font-size:9.5pt;font-weight:700;letter-spacing:.8px;color:#9b7b55;text-transform:uppercase;margin-bottom:2mm}
.indice ol{margin:0;padding-left:0;list-style:none;columns:2;column-gap:8mm}
.indice li{break-inside:avoid;margin:0 0 2mm}
.indice li b{color:#111}
.indice li span{display:block;color:#666;font-size:9.5pt;line-height:1.35}
h2.salto{break-before:page;margin-top:0}
.bloque{break-inside:avoid}
figure,table,.caja,.cero,.pend,.prob,.formula,img{break-inside:avoid}
p,li{orphans:3;widows:3}
h2,h3{break-after:avoid}
</style>'''

def _quitar_caja(s):
    i = s.lower().find('cómo están hechos estos apuntes')
    if i < 0:
        return s
    a = s.rfind('<div', 0, i)
    a = s.rfind('<div', 0, a) if 'class="tit"' in s[a:i] else a
    # cierre con conteo de profundidad
    k, d = a, 0
    for m in re.finditer(r'<div\b|</div>', s[a:]):
        d += 1 if m.group().startswith('<div') else -1
        if d == 0:
            k = a + m.end()
            break
    return s[:a] + s[k:]

def _limpio(t):
    t = re.sub(r'<[^>]+>', '', t)
    t = re.sub(r'^\s*\d+\.\s*', '', t)
    t = re.sub(r'\s*\((?:[^()]*diapositiva[^()]*|m[íi]os?[^()]*|mía[^()]*)\)', '', t, flags=re.I)
    return t.strip()

SIGLAS = {'rc': 'RC', 'gibbs': 'Gibbs', 'atp': 'ATP', 'gaba': 'GABA', 'nmda': 'NMDA'}
def _cap(t):
    def w(m):
        x = m.group()
        if re.search(r'[a-záéíóúñ]', x):
            return x
        return SIGLAS.get(x.lower(), x.lower())
    t = re.sub(r'[^\s]+', w, t)
    i = next((k for k, c in enumerate(t) if c.isalpha()), 0)
    return t[:i] + t[i:i+1].upper() + t[i+1:]

def _indice(s):
    cuerpo_ini = s.find('<hr class="regla">')
    secs = []
    for m in re.finditer(r'<h2[^>]*>(.*?)</h2>|<h3[^>]*>(.*?)</h3>', s[cuerpo_ini:], re.S):
        if m.group(1) is not None:
            secs.append([_cap(_limpio(m.group(1))), []])
        elif secs:
            secs[-1][1].append(_limpio(m.group(2)))
    items = ''.join(f'<li><b>{n}. {t}</b>' + (f'<span>{" · ".join(sub)}</span>' if sub else '') + '</li>'
                    for n, (t, sub) in enumerate(secs, 1))
    return f'<div class="indice"><div class="tit">Contenido</div><ol>{items}</ol></div>'

def maquetar(s):
    if 'data-maquetar' in s:
        return re.sub(r'<div class="indice">.*?</ol></div>', lambda m: _indice(s), s, count=1, flags=re.S)
    s = _quitar_caja(s)
    s = s.replace('</head>', CSS + '</head>', 1) if '</head>' in s else s.replace('<body>', CSS + '<body>', 1)
    # índice
    cuerpo_ini = s.find('<hr class="regla">')
    secs = []
    for m in re.finditer(r'<h2[^>]*>(.*?)</h2>|<h3[^>]*>(.*?)</h3>', s[cuerpo_ini:], re.S):
        if m.group(1) is not None:
            secs.append([_cap(_limpio(m.group(1))), []])
        elif secs:
            secs[-1][1].append(_limpio(m.group(2)))
    items = ''.join(f'<li><b>{n}. {t}</b>' + (f'<span>{" · ".join(sub)}</span>' if sub else '') + '</li>'
                    for n, (t, sub) in enumerate(secs, 1))
    indice = f'<div class="indice"><div class="tit">Contenido</div><ol>{items}</ol></div>'
    j = cuerpo_ini + len('<hr class="regla">')
    s = s[:j] + indice + s[j:]
    # cada h2 en página nueva (menos el primero)
    n = [0]
    def h2(m):
        n[0] += 1
        if n[0] == 1:
            return m.group(0)
        return m.group(0).replace('<h2', '<h2 class="salto"', 1) if 'class=' not in m.group(0)[:10] else m.group(0)
    s = re.sub(r'<h2[^>]*>', h2, s)
    # agrupar h3 + texto de entrada + primer dibujo
    out, pos = [], 0
    for m in re.finditer(r'<h3[^>]*>.*?</h3>', s, re.S):
        if m.start() < pos:
            continue
        resto = s[m.end():]
        fin_sec = re.search(r'<h[23][\s>]', resto)
        lim = fin_sec.start() if fin_sec else len(resto)
        fg = re.search(r'<figure\b.*?</figure>', resto[:lim], re.S)
        if fg and len(re.findall(r'<p\b', resto[:fg.start()])) <= 3 and fg.start() < 6000:
            out.append(s[pos:m.start()])
            out.append('<div class="bloque">' + s[m.start():m.end() + fg.end()] + '</div>')
            pos = m.end() + fg.end()
    out.append(s[pos:])
    return ''.join(out)

if __name__ == '__main__':
    for p in sys.argv[1:]:
        s = open(p).read()
        open(p, 'w').write(maquetar(s))
        print('maquetado', p)
