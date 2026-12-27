"""Fusiona: texto original completo (cuerpo.html) + figuras/recuadros/párrafos extra del html actual."""
import re, sys, html as H
cur_path, orig_path = sys.argv[1], sys.argv[2]
s = open(cur_path).read()
i = s.find('<h2'); j = s.rfind('<h2')          # último h2 = «Lo que hay que llevar sabido»
head, body, tail = s[:i], s[i:j], s[j:]
orig = open(orig_path).read()

def words(t):
    t = H.unescape(re.sub(r'<[^>]+>', ' ', t)).lower()
    return set(w for w in re.findall(r'\w+', t) if len(w) > 3)

# trocear el cuerpo actual en elementos de nivel superior (deshaciendo los <div class="bloque">, que maquetar vuelve a poner)
def fin_div(t, p):
    n = 0
    for m in re.finditer(r'<div\b|</div>', t[p:]):
        n += 1 if m.group(0) == '<div' else -1
        if n == 0: return p + m.end()
    raise ValueError
def trocear(t):
    out, p = [], 0
    simple = re.compile(r'<h2.*?</h2>|<h3.*?</h3>|<figure.*?</figure>|<p[ >].*?</p>|<ul>.*?</ul>|<ol>.*?</ol>|<!--.*?-->', re.S)
    while p < len(t):
        if t[p].isspace(): p += 1; continue
        if t.startswith('<div', p):
            e = fin_div(t, p)
            if t.startswith('<div class="bloque">', p):
                out += trocear(t[p + 20:e - 6])
            else:
                out.append(t[p:e])
            p = e; continue
        m3 = re.match(r'<!--3d:([a-z0-9_]+)-->', t[p:])
        if m3:
            e = t.find(f'<!--/3d:{m3.group(1)}-->', p) + len(f'<!--/3d:{m3.group(1)}-->')
            out.append(t[p:e]); p = e; continue
        m = simple.match(t, p)
        if not m: raise ValueError('no reconocido: ' + t[p:p+200])
        out.append(m.group(0))
        p = m.end()
    return out
cur = trocear(body)

# elementos originales
oel = [m.group(0) for m in re.finditer(r'<h2>.*?</h2>|<h3>.*?</h3>|<p>.*?</p>|<ul>.*?</ul>|<ol>.*?</ol>', orig, re.S)]
opars = [k for k, e in enumerate(oel) if e.startswith(('<p', '<ul', '<ol'))]
ow = {k: words(oel[k]) for k in opars}

def mejor(t):
    w = words(t)
    if not w: return None, 0
    best = max(opars, key=lambda k: len(w & ow[k]) / len(w))
    return best, len(w & ow[best]) / len(w)

todas = set().union(*ow.values())
anexos = {}      # índice de elemento original -> lista de cosas a poner detrás
ancla = opars[0]
pend = []
for e in cur:
    if e.startswith(('<h2', '<h3')):
        continue
    if e.startswith(('<p', '<ul', '<ol')):
        k, r = mejor(e)
        w = words(e); cob = len(w & todas) / max(1, len(w))
        if cob >= 0.8:
            if r >= 0.3: ancla = k
            continue
        anexos.setdefault(ancla, []).append(e)   # párrafo propio de la versión actual: se conserva
        continue
    anexos.setdefault(ancla, []).append(e)       # figura, recuadro o marcador

# h2 actuales (para conservar los títulos del índice)
h2cur = [e for e in cur if e.startswith('<h2')]
out, nh2 = [], 0
for k, e in enumerate(oel):
    if e.startswith('<h2'):
        e = h2cur[nh2] if nh2 < len(h2cur) else e; nh2 += 1
    out.append(e)
    out += anexos.get(k, [])
nuevo = head + '\n'.join(out) + '\n' + tail
open(cur_path, 'w').write(nuevo)
print('h2 orig', nh2, 'h2 actuales', len(h2cur), 'anexos', sum(len(v) for v in anexos.values()), 'de', sum(1 for e in cur if not e.startswith(('<h2','<h3','<p','<ul','<ol'))), file=sys.stderr)
for k, v in anexos.items():
    for e in v:
        d = re.search(r'<figcaption>(.{0,50})', e)
        print(f'  tras «{H.unescape(re.sub("<[^>]+>","",oel[k]))[:55]}» -> {d.group(1) if d else e[:60]}', file=sys.stderr)
