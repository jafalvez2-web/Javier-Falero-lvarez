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
.portada{margin:-4mm 0 0;padding:0 0 6mm;border-bottom:3px solid #c3a27a}
.portada .curso{font-family:"Inter Display",sans-serif;font-weight:300;font-size:20pt;color:#222;letter-spacing:.5px;margin:0 0 8mm}
.portada .autor{font-size:9pt;letter-spacing:1.5px;color:#a88a63;text-transform:uppercase;line-height:1.6}
.indice{margin:9mm 0 0;padding:0;break-inside:avoid}
.indice .tit{font-family:"Inter Display",sans-serif;font-size:17pt;font-weight:500;color:#a88a63;margin-bottom:4mm;padding-bottom:2mm;border-bottom:.6pt solid #d9c7ad}
.indice ol{margin:0;padding:0;list-style:none}
.indice li{display:flex;align-items:baseline;gap:4mm;padding:1.6mm 0;font-size:11pt;color:#222}
.indice li i{font-style:normal;color:#a88a63;font-weight:600;min-width:5mm}
.indice li .lead{flex:1;border-bottom:1.2pt dotted #bbb;transform:translateY(-1mm)}
.indice li .pg{font-weight:700;min-width:6mm;text-align:right}
figure,table,.caja,.cero,.pend,.prob,.formula,img{break-inside:avoid}
p,li{orphans:3;widows:3}
body{margin:0!important;padding:0!important}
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
    items = ''.join(f'<li><i>{n}</i><span class="t">{t}</span><span class="lead"></span><span class="pg"></span></li>' for n, (t, sub) in enumerate(secs, 1))
    return PORTADA + f'<div class="indice"><div class="tit">Índice</div><ol>{items}</ol></div>'

PORTADA = ('<div class="portada"><div class="curso">Biofísica · 2.º curso</div>'
           '<div class="autor">Javier Falero Álvarez<br>Grado en Bioquímica · Universidad de Sevilla</div></div>')

JS = open(__file__.replace('maquetar.py', 'paginar.js')).read()

def _final(s):
    s = re.sub(r'<style data-maquetar>.*?</style>', lambda m: CSS, s, count=1, flags=re.S)
    s = s.replace('<h2 class="salto"', '<h2')
    s = re.sub(r'<script data-paginar>.*?</script>', '', s, flags=re.S)
    return s.replace('</body>', '<script data-paginar>' + JS + '</script></body>')

def _sin_recuadros(s):
    """Los dibujos van sueltos, sin el marco redondeado de fondo crema (regla de Javier)."""
    s = re.sub(r'<rect[^>]*rx="(?:8|9|10)"[^>]*stroke="#e2d6c4"[^>]*/>', '', s)
    s = re.sub(r'<g filter="url\(#sh\)">\s*<rect[^>]*/>\s*</g>', '', s)
    s = re.sub(r'<p><b>Cómo leer (?:la diapositiva|el esquema)[^<]*</b>.*?</p>', '', s, flags=re.S)
    return s

def maquetar(s):
    s = _sin_recuadros(s)
    if 'data-maquetar' in s:
        s = re.sub(r'(<div class="portada">.*?</div></div>)?<div class="indice">.*?</ol></div>', lambda m: _indice(s), s, count=1, flags=re.S)
        return _final(s)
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
    s = re.sub(r'<h2[^>]*>', h2, s) if False else s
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
    return _final(''.join(out))

if __name__ == '__main__':
    for p in sys.argv[1:]:
        s = open(p).read()
        open(p, 'w').write(maquetar(s))
        print('maquetado', p)
