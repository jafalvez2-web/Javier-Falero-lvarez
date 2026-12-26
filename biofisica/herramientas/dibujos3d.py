"""Dibujos en 3D (SVG) para los apuntes de Biofísica: membranas con fosfolípidos, canales,
iones hidratados, moléculas de agua, flechas con volumen, cilindros (dendritas, axones),
somas neuronales y electrodos. Todo con degradados (luz arriba a la izquierda), sin filtros,
para que el PDF pese poco.

Uso:  from dibujos3d import *   (ver gen_tema10.py como ejemplo)
"""
import math, random

# ---------------------------------------------------------------- degradados
def _rad(id_, c1, c2, c3, fx=.33, fy=.28):
    return (f'<radialGradient id="{id_}" cx=".42" cy=".38" r=".62" fx="{fx}" fy="{fy}">'
            f'<stop offset="0" stop-color="{c1}"/><stop offset=".55" stop-color="{c2}"/>'
            f'<stop offset="1" stop-color="{c3}"/></radialGradient>')

def _lin(id_, stops, x2=1, y2=0):
    s = ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">{s}</linearGradient>'

# esferas: (claro, medio, oscuro)
ESFERAS = {
    'cab':  ('#f4f8ff', '#9cbbe6', '#3f67a8'),   # cabeza de fosfolípido
    'cab2': ('#fff4f6', '#e7a9b8', '#a24f66'),   # cabeza (otra hoja / coloreada)
    'K':    ('#f5e9ff', '#a77be0', '#4b2a86'),   # K+
    'Na':   ('#fff6dc', '#f2bf45', '#9a6a08'),   # Na+
    'Cl':   ('#eaffe9', '#79cf73', '#2b7a2a'),   # Cl-
    'Ca':   ('#e9fbff', '#5fc3dc', '#1b6f87'),   # Ca2+
    'an':   ('#fff0e8', '#e99a72', '#9a4520'),   # anión orgánico (proteína -)
    'O':    ('#ffe3e0', '#e2483c', '#8a1610'),   # oxígeno (agua, carbonilos)
    'H':    ('#ffffff', '#eceff3', '#a9b0bb'),   # hidrógeno
    'pos':  ('#ffe9e6', '#e8675a', '#9c2a1c'),   # carga +
    'neg':  ('#e8f0ff', '#6c9be0', '#1d4a8c'),   # carga -
    'gris': ('#ffffff', '#cfd3d9', '#7b828c'),
    'nucleo': ('#f6efff', '#b8a2d8', '#6a4f93'),
}
# cilindros/hélices: (borde oscuro, medio, brillo, medio, borde oscuro)
CILINDROS = {
    'protK':  ['#3c2266', '#7d55c0', '#d9c8f6', '#8a63cc', '#3c2266'],
    'protK2': ['#4a2d1e', '#b0714c', '#f3d2bd', '#b77a55', '#4a2d1e'],
    'protNa': ['#6b4a05', '#d9a52c', '#fff0c2', '#dcaa36', '#6b4a05'],
    'protCl': ['#1f5a20', '#5fb25a', '#d8f5d4', '#68b963', '#1f5a20'],
    'protG':  ['#2b4b6b', '#6f98c4', '#e1ecf8', '#7aa2cc', '#2b4b6b'],
    'dend':   ['#8a4a3a', '#e3a48e', '#fbe3d8', '#e6ab96', '#8a4a3a'],
    'mielina':['#8a7a2a', '#e8d77a', '#fffbe0', '#ecdc86', '#8a7a2a'],
    'vidrio': ['#6b7f8c', '#cfe3ee', '#ffffff', '#d6e8f2', '#6b7f8c'],
    'metal':  ['#4b4f55', '#a9afb7', '#f4f6f8', '#b0b6be', '#4b4f55'],
    'placa':  ['#6b6f75', '#c9ccd1', '#f7f8fa', '#cfd2d6', '#6b6f75'],
    'cola':   ['#9a7420', '#e8c460', '#fff2c4', '#ebc966', '#9a7420'],
}

def defs(extra=''):
    g = [_rad('s_' + k, *v) for k, v in ESFERAS.items()]
    for k, c in CILINDROS.items():
        g.append(_lin('c_' + k, [(0, c[0]), (.22, c[1]), (.42, c[2]), (.62, c[3]), (1, c[4])]))
        g.append(_lin('v_' + k, [(0, c[0]), (.22, c[1]), (.42, c[2]), (.62, c[3]), (1, c[4])], 0, 1))
    g.append(_lin('agua', [(0, '#dff1fb'), (1, '#b9def2')], 0, 1))
    g.append(_lin('agua2', [(0, '#e6f6ee'), (1, '#c4e8d6')], 0, 1))
    g.append(_lin('nucleo_int', [(0, '#fbf6ff'), (1, '#efe3fb')], 0, 1))
    g.append('<radialGradient id="soma" cx=".4" cy=".35" r=".7" fx=".33" fy=".25">'
             '<stop offset="0" stop-color="#fff3ec"/><stop offset=".6" stop-color="#efb9a2"/>'
             '<stop offset="1" stop-color="#a5574a"/></radialGradient>')
    g.append('<radialGradient id="soma2" cx=".4" cy=".35" r=".7" fx=".33" fy=".25">'
             '<stop offset="0" stop-color="#fffaf0"/><stop offset=".6" stop-color="#f1dcae"/>'
             '<stop offset="1" stop-color="#a88a4a"/></radialGradient>')
    g.append('<radialGradient id="sombra" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#000" stop-opacity=".28"/>'
             '<stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>')
    return '<defs>' + ''.join(g) + extra + '</defs>'

# ---------------------------------------------------------------- primitivas
def f(x):
    return f'{x:.1f}'.rstrip('0').rstrip('.')

def sombra(cx, cy, rx, ry):
    return f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="url(#sombra)"/>'

def esfera(cx, cy, r, tipo='gris', signo=None, txt=None, tsize=None, borde=True):
    s = f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="url(#s_{tipo})"' + \
        (f' stroke="{ESFERAS[tipo][2]}" stroke-width=".6"' if borde else '') + '/>'
    if txt:
        ts = tsize or r * 0.95
        s += (f'<text x="{f(cx)}" y="{f(cy + ts*0.35)}" font-size="{f(ts)}" text-anchor="middle" '
              f'font-weight="700" fill="#fff">{txt}</text>')
    if signo:
        ts = r * 1.15
        s += (f'<text x="{f(cx)}" y="{f(cy + ts*0.36)}" font-size="{f(ts)}" text-anchor="middle" '
              f'font-weight="700" fill="#fff">{signo}</text>')
    return s

def ion(cx, cy, r, tipo):
    """K, Na, Ca (+) o Cl, an (−) con su signo."""
    sig = {'K': '+', 'Na': '+', 'Ca': '+', 'pos': '+', 'Cl': '−', 'an': '−', 'neg': '−'}[tipo]
    return esfera(cx, cy, r, tipo, signo=sig)

def agua(cx, cy, s=4.0, ang=0):
    """Molécula de agua: O rojo y dos H blancos a 104,5°."""
    out = []
    a = math.radians(ang)
    hs = []
    for d in (-52.25, 52.25):
        b = a + math.radians(d)
        hs.append((cx + 1.15 * s * math.sin(b), cy - 1.15 * s * math.cos(b)))
    # los H de detrás primero si están "arriba" (más lejos)
    for hx, hy in sorted(hs, key=lambda p: p[1]):
        out.append(esfera(hx, hy, s * 0.62, 'H'))
    out.append(esfera(cx, cy, s, 'O'))
    return ''.join(out)

def ion_hidratado(cx, cy, r, tipo, n=6, dist=None, s=None):
    """Ion con su capa de agua: los O apuntan al catión (los H hacia fuera) o al revés en aniones."""
    dist = dist or r * 2.0
    s = s or r * 0.55
    cat = tipo in ('K', 'Na', 'Ca', 'pos')
    detras, delante = [], []
    for i in range(n):
        th = 2 * math.pi * i / n + 0.3
        x, y = cx + dist * math.cos(th), cy + dist * 0.82 * math.sin(th)
        ang = math.degrees(math.atan2(y - cy, x - cx)) + 90 + (0 if cat else 180)
        (detras if math.sin(th) < 0 else delante).append(agua(x, y, s, ang))
    return ''.join(detras) + ion(cx, cy, r, tipo) + ''.join(delante)

def helice(x1, y1, x2, y2, w, color='protK', vueltas=None, op=1):
    """Hélice alfa como cilindro con las vueltas marcadas (de (x1,y1) a (x2,y2))."""
    L = math.hypot(x2 - x1, y2 - y1)
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1)) - 90
    n = vueltas or max(2, int(L / (w * 0.55)))
    c = CILINDROS[color]
    g = [f'<g transform="translate({f(x1)},{f(y1)}) rotate({f(ang)})" opacity="{op}">',
         f'<rect x="{f(-w/2)}" y="0" width="{f(w)}" height="{f(L)}" rx="{f(w/2)}" fill="url(#c_{color})" stroke="{c[0]}" stroke-width=".7"/>']
    # vueltas de la hélice (arcos), sensación de espiral
    p = []
    for i in range(1, n):
        yy = L * i / n
        p.append(f'M{f(-w/2+1)},{f(yy - w*0.18)} Q0,{f(yy + w*0.32)} {f(w/2-1)},{f(yy - w*0.18)}')
    g.append(f'<path d="{" ".join(p)}" fill="none" stroke="{c[0]}" stroke-opacity=".55" stroke-width=".9"/>')
    g.append(f'<rect x="{f(-w*0.18)}" y="{f(w*0.3)}" width="{f(w*0.12)}" height="{f(max(0,L-w*0.6))}" rx="{f(w*0.06)}" fill="#fff" opacity=".35"/>')
    g.append('</g>')
    return ''.join(g)

def cilindro_h(x, y, L, r, color='dend', tapa=True, corte=False):
    """Cilindro horizontal en perspectiva (dendrita/axón). (x,y) = centro del extremo izquierdo."""
    c = CILINDROS[color]
    s = [f'<rect x="{f(x)}" y="{f(y-r)}" width="{f(L)}" height="{f(2*r)}" fill="url(#v_{color})"/>',
         f'<path d="M{f(x)},{f(y-r)} H{f(x+L)} M{f(x)},{f(y+r)} H{f(x+L)}" stroke="{c[0]}" stroke-width="1"/>',
         f'<ellipse cx="{f(x+L)}" cy="{f(y)}" rx="{f(r*0.32)}" ry="{f(r)}" fill="url(#v_{color})" stroke="{c[0]}" stroke-width="1"/>']
    if tapa:
        if corte:
            s.append(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(r*0.32)}" ry="{f(r)}" fill="{c[1]}" stroke="{c[0]}" stroke-width="1"/>'
                     f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(r*0.25)}" ry="{f(r*0.8)}" fill="#fbe9e1" stroke="{c[0]}" stroke-width=".6"/>')
        else:
            s.append(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(r*0.32)}" ry="{f(r)}" fill="{c[2]}" stroke="{c[0]}" stroke-width="1"/>')
    return ''.join(s)

def flecha(pts, w=6, color='#c0392b', claro=None, cabeza=2.4):
    """Flecha gruesa con volumen a lo largo de una polilínea pts=[(x,y),...]."""
    claro = claro or '#ffffff'
    (xa, ya), (xb, yb) = pts[-2], pts[-1]
    a = math.atan2(yb - ya, xb - xa)
    hl = w * cabeza
    bx, by = xb - hl * math.cos(a), yb - hl * math.sin(a)
    body = pts[:-1] + [(bx, by)]
    d = 'M' + ' L'.join(f'{f(x)},{f(y)}' for x, y in body)
    hw = w * 1.25
    p1 = (bx + hw * math.sin(a), by - hw * math.cos(a))
    p2 = (bx - hw * math.sin(a), by + hw * math.cos(a))
    head = f'M{f(xb)},{f(yb)} L{f(p1[0])},{f(p1[1])} L{f(p2[0])},{f(p2[1])} Z'
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{f(w)}" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{claro}" stroke-opacity=".45" stroke-width="{f(w*0.3)}" stroke-linejoin="round" transform="translate({f(-w*0.15)},{f(-w*0.18)})"/>'
            f'<path d="{head}" fill="{color}" stroke="{color}" stroke-width="1" stroke-linejoin="round"/>')

def rotulo(x, y, t, size=11, anchor='middle', color='#222', peso=400, italic=False):
    st = ' font-style="italic"' if italic else ''
    return f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" text-anchor="{anchor}" fill="{color}" font-weight="{peso}"{st}>{t}</text>'

def linea(x1, y1, x2, y2, color='#555', w=.8, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{color}" stroke-width="{w}"{d}/>'

# ---------------------------------------------------------------- membrana 3D
class Escena:
    """Bloque de membrana en perspectiva caballera con fosfolípidos de verdad.
    x: derecha, y: hacia el fondo, z: arriba (z=0 es el centro de la bicapa)."""
    def __init__(self, ox, oy, k=0.42, kz=0.26):
        self.ox, self.oy, self.k, self.kz = ox, oy, k, kz
        self.items = []   # (profundidad, svg)

    def P(self, x, y, z):
        return self.ox + x + self.k * y, self.oy - z - self.kz * y

    def prof(self, x, y, z):
        # mayor = más lejos del observador
        return y - self.k * x * 0.5 - self.kz * z * 0.2

    def add(self, x, y, z, svg):
        self.items.append((self.prof(x, y, z), svg))

    def membrana(self, W, D, r=5.2, h=22, huecos=(), semilla=3, cab='cab', cab_inf='cab',
                 caras=True, cargas=None):
        """huecos: [(x,y,radio)] donde va una proteína. cargas: (n_pos_fuera, n_neg_dentro) en la superficie."""
        rnd = random.Random(semilla)
        paso = r * 2.05
        nx, ny = int(W / paso), int(D / paso)
        for j in range(ny):
            for i in range(nx):
                x = i * paso + r + (r * 0.5 if j % 2 else 0) + rnd.uniform(-.6, .6)
                y = j * paso * 0.9 + r + rnd.uniform(-.6, .6)
                if x > W - r * 0.6:
                    continue
                if any(math.hypot(x - hx, y - hy) < hr for hx, hy, hr in huecos):
                    continue
                visible_cara = (j <= 1) or (i >= nx - 2)
                for hoja in (1, -1):
                    z = hoja * h
                    if hoja == -1 and not visible_cara:
                        continue
                    hx, hy = self.P(x, y, z)
                    if visible_cara and caras:
                        # colas: dos cadenas en zigzag desde la cabeza hasta el centro
                        tails = []
                        for dx in (-r * 0.42, r * 0.42):
                            pts = []
                            n = 6
                            for t in range(n + 1):
                                zz = z - hoja * (r * 0.8 + (h - r * 0.8 - 1.2) * t / n)
                                xx = x + dx + (1.1 if t % 2 else -1.1) * (0 if t == 0 else 1)
                                if dx > 0 and t == 3:   # doble enlace cis: un codo
                                    xx += 2.2
                                if dx > 0 and t > 3:
                                    xx += 2.2
                                pts.append(self.P(xx, y, zz))
                            dd = 'M' + ' L'.join(f'{f(a)},{f(b)}' for a, b in pts)
                            tails.append(f'<path d="{dd}" fill="none" stroke="#9a7420" stroke-width="2.3" stroke-linejoin="round" stroke-linecap="round"/>'
                                         f'<path d="{dd}" fill="none" stroke="#f3d27a" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round"/>')
                        self.add(x, y, z * 0.5, ''.join(tails))
                    self.add(x, y, z + 1, esfera(hx, hy, r, cab if hoja == 1 else cab_inf))
        if cargas:
            npos, nneg = cargas
            for t in range(npos):
                x, y = rnd.uniform(8, W - 8), rnd.uniform(2, D - 6)
                if any(math.hypot(x - hx, y - hy) < hr for hx, hy, hr in huecos): continue
                px, py = self.P(x, y, h + r + 5)
                self.add(x, y, h + 12, ion(px, py, 4.6, 'pos'))
            for t in range(nneg):
                x = rnd.uniform(8, W - 8)
                px, py = self.P(x, 0, -h - r - 6)
                self.add(x, -2, -h - 12, ion(px, py, 4.6, 'neg'))

    def svg(self):
        return ''.join(s for _, s in sorted(self.items, key=lambda t: -t[0]))

# ---------------------------------------------------------------- proteínas
def canal(cx, cy, alto=70, ancho=46, color='protK', abierto=True, ion_tipo=None, n_iones=2,
          rotulo_txt=None, poro=True):
    """Canal iónico visto de lado y cortado por la mitad (como un barril de hélices):
    detrás, las hélices del fondo; delante, dos hélices a cada lado; en medio, el poro de agua."""
    c = CILINDROS[color]
    s = []
    w = ancho / 5.2
    top, bot = cy - alto / 2, cy + alto / 2
    # fondo: hélices traseras más oscuras
    for dx in (-ancho * 0.12, ancho * 0.12):
        s.append(helice(cx + dx, top + 4, cx + dx * 1.4, bot - 4, w * 0.9, color, op=.55))
    # poro de agua
    if poro:
        pw = ancho * (0.2 if abierto else 0.05)
        s.append(f'<path d="M{f(cx-pw*1.8)},{f(top)} Q{f(cx-pw*0.6)},{f(cy-alto*0.1)} {f(cx-pw*0.5)},{f(cy)} '
                 f'Q{f(cx-pw*0.8)},{f(cy+alto*0.25)} {f(cx-pw*1.9)},{f(bot)} H{f(cx+pw*1.9)} '
                 f'Q{f(cx+pw*0.8)},{f(cy+alto*0.25)} {f(cx+pw*0.5)},{f(cy)} Q{f(cx+pw*0.6)},{f(cy-alto*0.1)} {f(cx+pw*1.8)},{f(top)} Z" '
                 f'fill="url(#agua)" opacity=".9"/>')
    # hélices delanteras: interna inclinada (tipo tienda de campaña invertida) y externa
    for sg in (-1, 1):
        s.append(helice(cx + sg * ancho * 0.44, top + 2, cx + sg * ancho * 0.36, bot - 2, w * 1.05, color))
        s.append(helice(cx + sg * ancho * 0.30, top + 6, cx + sg * ancho * 0.10, bot - 1, w, color))
        # bucle del filtro de selectividad arriba
        s.append(f'<path d="M{f(cx+sg*ancho*0.30)},{f(top+6)} Q{f(cx+sg*ancho*0.22)},{f(top-6)} {f(cx+sg*ancho*0.10)},{f(top+3)}" '
                 f'fill="none" stroke="{c[0]}" stroke-width="{f(w*0.55)}" stroke-linecap="round"/>'
                 f'<path d="M{f(cx+sg*ancho*0.30)},{f(top+6)} Q{f(cx+sg*ancho*0.22)},{f(top-6)} {f(cx+sg*ancho*0.10)},{f(top+3)}" '
                 f'fill="none" stroke="{c[2]}" stroke-opacity=".7" stroke-width="{f(w*0.2)}" stroke-linecap="round"/>')
    if ion_tipo and abierto:
        for i in range(n_iones):
            yy = top + alto * (0.2 + 0.55 * i / max(1, n_iones - 1)) if n_iones > 1 else cy
            s.append(ion(cx, yy, ancho * 0.1, ion_tipo))
    if rotulo_txt:
        s.append(rotulo(cx, bot + 14, rotulo_txt, 10.5, color='#333', peso=700))
    return ''.join(s)

def canal_entero(cx, cy, alto=90, ancho=50, color='protK', poro_color='#1d2433', n=5):
    """Canal visto entero desde fuera (haz de hélices) con la boca del poro arriba."""
    c = CILINDROS[color]
    s = []
    ry = ancho * 0.28
    top, bot = cy - alto / 2, cy + alto / 2
    w = ancho / (n - 1.2)
    # hélices del haz, de atrás hacia delante (las de los bordes primero)
    xs = [cx - ancho / 2 + w / 2 + i * (ancho - w) / (n - 1) for i in range(n)]
    orden = sorted(range(n), key=lambda i: -abs(xs[i] - cx))
    for i in orden:
        lean = (xs[i] - cx) * 0.18
        s.append(helice(xs[i] - lean, top + ry * 0.3, xs[i] + lean, bot, w * 1.12, color))
    # tapa superior con la boca del poro
    s.append(f'<ellipse cx="{f(cx)}" cy="{f(top+ry*0.5)}" rx="{f(ancho/2+1)}" ry="{f(ry)}" fill="{c[2]}" stroke="{c[0]}" stroke-width=".8"/>')
    s.append(f'<ellipse cx="{f(cx)}" cy="{f(top+ry*0.55)}" rx="{f(ancho*0.2)}" ry="{f(ry*0.45)}" fill="{poro_color}" opacity=".85"/>')
    for i in range(6):
        a = 2 * math.pi * i / 6 + .4
        ex, ey = cx + ancho * 0.36 * math.cos(a), top + ry * 0.5 + ry * 0.62 * math.sin(a)
        s.append(f'<ellipse cx="{f(ex)}" cy="{f(ey)}" rx="{f(ancho*0.1)}" ry="{f(ry*0.28)}" fill="url(#s_gris)" opacity=".5"/>')
    return ''.join(s)

def canal_cortado(cx, cy, alto=100, ancho=60, color='protK', ion_tipo=None, n_iones=3,
                  abierto=True, agua_poro=True, filtro=True):
    """Canal cortado por la mitad (se ve el poro por dentro): pared del fondo, agua del poro,
    dos mitades delanteras con sus hélices y el filtro de selectividad arriba."""
    c = CILINDROS[color]
    s = []
    top, bot = cy - alto / 2, cy + alto / 2
    w = ancho * 0.2
    # pared del fondo (interior del barril, en sombra)
    s.append(f'<path d="M{f(cx-ancho*0.3)},{f(top+4)} Q{f(cx)},{f(top-2)} {f(cx+ancho*0.3)},{f(top+4)} '
             f'L{f(cx+ancho*0.34)},{f(bot-3)} Q{f(cx)},{f(bot+4)} {f(cx-ancho*0.34)},{f(bot-3)} Z" fill="{c[1]}" stroke="{c[0]}" stroke-width=".7"/>')
    s.append(f'<path d="M{f(cx-ancho*0.3)},{f(top+4)} Q{f(cx)},{f(top-2)} {f(cx+ancho*0.3)},{f(top+4)} '
             f'L{f(cx+ancho*0.34)},{f(bot-3)} Q{f(cx)},{f(bot+4)} {f(cx-ancho*0.34)},{f(bot-3)} Z" fill="#000" opacity=".28"/>')
    # agua del poro: vestíbulo arriba, filtro estrecho, cavidad central, compuerta abajo
    if agua_poro:
        g = 1 if abierto else 0.25
        s.append(f'<path d="M{f(cx-ancho*0.16)},{f(top+2)} L{f(cx-ancho*0.05)},{f(top+alto*0.12)} L{f(cx-ancho*0.05)},{f(top+alto*0.33)} '
                 f'Q{f(cx-ancho*0.2)},{f(cy)} {f(cx-ancho*0.12*g)},{f(bot-alto*0.12)} L{f(cx-ancho*0.18*g)},{f(bot)} '
                 f'L{f(cx+ancho*0.18*g)},{f(bot)} L{f(cx+ancho*0.12*g)},{f(bot-alto*0.12)} Q{f(cx+ancho*0.2)},{f(cy)} {f(cx+ancho*0.05)},{f(top+alto*0.33)} '
                 f'L{f(cx+ancho*0.05)},{f(top+alto*0.12)} L{f(cx+ancho*0.16)},{f(top+2)} Z" fill="url(#agua)" opacity=".92"/>')
    for sg in (-1, 1):
        # mitad: hélice externa (M1), hélice interna (M2, forma de tienda invertida), hélice del poro
        s.append(helice(cx + sg * ancho * 0.46, top + 6, cx + sg * ancho * 0.42, bot - 3, w, color))
        s.append(helice(cx + sg * ancho * 0.3, top + alto * 0.18, cx + sg * ancho * (0.13 if abierto else 0.06), bot, w * 0.95, color))
        s.append(helice(cx + sg * ancho * 0.36, top + alto * 0.34, cx + sg * ancho * 0.12, top + alto * 0.24, w * 0.75, color, vueltas=2))
        if filtro:
            # bucle del filtro de selectividad con sus oxígenos de carbonilo mirando al poro
            x0 = cx + sg * ancho * 0.1
            s.append(f'<path d="M{f(cx+sg*ancho*0.12)},{f(top+alto*0.25)} C{f(cx+sg*ancho*0.08)},{f(top+alto*0.18)} {f(cx+sg*ancho*0.09)},{f(top+alto*0.08)} {f(cx+sg*ancho*0.2)},{f(top+1)} '
                     f'Q{f(cx+sg*ancho*0.32)},{f(top-6)} {f(cx+sg*ancho*0.44)},{f(top+6)}" fill="none" stroke="{c[0]}" stroke-width="{f(w*0.5)}" stroke-linecap="round"/>'
                     f'<path d="M{f(cx+sg*ancho*0.12)},{f(top+alto*0.25)} C{f(cx+sg*ancho*0.08)},{f(top+alto*0.18)} {f(cx+sg*ancho*0.09)},{f(top+alto*0.08)} {f(cx+sg*ancho*0.2)},{f(top+1)} '
                     f'Q{f(cx+sg*ancho*0.32)},{f(top-6)} {f(cx+sg*ancho*0.44)},{f(top+6)}" fill="none" stroke="{c[2]}" stroke-opacity=".6" stroke-width="{f(w*0.18)}" stroke-linecap="round"/>')
            for k in range(4):
                yy = top + alto * (0.05 + 0.055 * k)
                s.append(esfera(x0 - sg * 1.0, yy, w * 0.17, 'O'))
    if ion_tipo and abierto:
        ys = [top + alto * 0.075, top + alto * 0.185][:n_iones] + ([cy + alto * 0.05] if n_iones > 2 else [])
        for i, yy in enumerate(ys):
            if i < 2:
                s.append(ion(cx, yy, ancho * 0.065, ion_tipo))
            else:
                s.append(ion_hidratado(cx, yy, ancho * 0.065, ion_tipo, n=6, dist=ancho * 0.13, s=ancho * 0.035))
    return ''.join(s)

# ---------------------------------------------------------------- circuitos (2D limpios)
def resist_v(x, y1, y2, color='#333', w=1.6, amp=6, n=6):
    """Resistencia en zigzag vertical entre y1 e y2 (con tramos de cable)."""
    L = y2 - y1
    a, b = y1 + L * 0.25, y2 - L * 0.25
    pts = [(x, y1), (x, a)]
    for i in range(n):
        pts.append((x + (amp if i % 2 == 0 else -amp), a + (b - a) * (i + 0.5) / n))
    pts += [(x, b), (x, y2)]
    return f'<polyline points="{" ".join(f"{f(p)},{f(q)}" for p, q in pts)}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round"/>'

def resist_h(x1, x2, y, color='#333', w=1.6, amp=5, n=6):
    L = x2 - x1
    a, b = x1 + L * 0.25, x2 - L * 0.25
    pts = [(x1, y), (a, y)]
    for i in range(n):
        pts.append((a + (b - a) * (i + 0.5) / n, y + (amp if i % 2 == 0 else -amp)))
    pts += [(b, y), (x2, y)]
    return f'<polyline points="{" ".join(f"{f(p)},{f(q)}" for p, q in pts)}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round"/>'

def capac_v(x, y1, y2, color='#333', w=1.6, ancho=12, signos=True):
    m = (y1 + y2) / 2
    s = (linea(x, y1, x, m - 3, color, w) + linea(x, m + 3, x, y2, color, w) +
         linea(x - ancho, m - 3, x + ancho, m - 3, color, 2.4) + linea(x - ancho, m + 3, x + ancho, m + 3, color, 2.4))
    if signos:
        s += rotulo(x - ancho - 6, m - 4, '+', 10, 'middle', color, 700) + rotulo(x - ancho - 6, m + 11, '−', 10, 'middle', color, 700)
    return s

def bateria_v(x, y1, y2, color='#333', w=1.6, mas_arriba=True, txt=None):
    """Pila: raya larga = polo +, raya corta = polo −."""
    m = (y1 + y2) / 2
    largo, corto = 11, 6
    ya, yb = m - 3, m + 3
    la, lb = (largo, corto) if mas_arriba else (corto, largo)
    s = (linea(x, y1, x, ya, color, w) + linea(x, yb, x, y2, color, w) +
         linea(x - la, ya, x + la, ya, color, 2.2) + linea(x - lb, yb, x + lb, yb, color, 2.2))
    s += rotulo(x + 15, ya - 1, '+' if mas_arriba else '−', 10, 'middle', color, 700)
    s += rotulo(x + 15, yb + 9, '−' if mas_arriba else '+', 10, 'middle', color, 700)
    if txt:
        s += rotulo(x - 16, m + 4, txt, 10.5, 'end', color, 700)
    return s

def borne(x, y, color='#333'):
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="3" fill="#fff" stroke="{color}" stroke-width="1.4"/>'

# ---------------------------------------------------------------- neuronas con volumen
def tubo(d, w, color='dend'):
    """Rama con volumen (dendrita/axón) a lo largo de un path 'd': borde, cuerpo y brillo."""
    c = CILINDROS[color]
    return (f'<path d="{d}" fill="none" stroke="{c[0]}" stroke-width="{f(w)}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{c[1]}" stroke-width="{f(w*0.78)}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{c[2]}" stroke-width="{f(w*0.3)}" stroke-linecap="round" stroke-linejoin="round" '
            f'opacity=".8" transform="translate({f(-w*0.13)},{f(-w*0.13)})"/>')

def soma(cx, cy, r, grad='soma', nucleo=True, borde='#8a4a3a'):
    s = sombra(cx + r * 0.15, cy + r * 1.02, r * 0.9, r * 0.22)
    s += f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="url(#{grad})" stroke="{borde}" stroke-width="1"/>'
    if nucleo:
        s += (f'<ellipse cx="{f(cx+r*0.08)}" cy="{f(cy+r*0.05)}" rx="{f(r*0.36)}" ry="{f(r*0.32)}" fill="url(#s_nucleo)" opacity=".75"/>'
              f'<circle cx="{f(cx+r*0.15)}" cy="{f(cy+r*0.02)}" r="{f(r*0.1)}" fill="#5b3f86" opacity=".7"/>')
    return s

def electrodo(xp, yp, largo=90, ang=-60, ancho=9, color='vidrio', punta=True):
    """Micropipeta de vidrio: (xp,yp) es la punta; sube con el ángulo dado (grados, 0 = derecha)."""
    a = math.radians(ang)
    x2, y2 = xp + largo * math.cos(a), yp + largo * math.sin(a)
    rot = math.degrees(a) + 90
    c = CILINDROS[color]
    L = largo
    return (f'<g transform="translate({f(xp)},{f(yp)}) rotate({f(rot)})">'
            f'<path d="M-0.6,0 L-{f(ancho/2)},-{f(L*0.45)} L-{f(ancho/2)},-{f(L)} L{f(ancho/2)},-{f(L)} L{f(ancho/2)},-{f(L*0.45)} L0.6,0 Z" '
            f'fill="url(#c_{color})" stroke="{c[0]}" stroke-width=".8"/>'
            f'<line x1="0" y1="-2" x2="0" y2="-{f(L)}" stroke="#7a6a5a" stroke-width=".8" opacity=".7"/>'
            f'</g>'), (x2, y2)

def vesicula(cx, cy, r, lleno=True):
    s = f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="url(#s_cab)" stroke="#3f67a8" stroke-width=".8"/>'
    s += f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r*0.72)}" fill="#fdf6e8" stroke="#9cbbe6" stroke-width=".6"/>'
    if lleno:
        for i in range(5):
            a = i * 2.4
            s += f'<circle cx="{f(cx + r*0.38*math.cos(a))}" cy="{f(cy + r*0.38*math.sin(a))}" r="{f(r*0.13)}" fill="#e2483c"/>'
    return s
