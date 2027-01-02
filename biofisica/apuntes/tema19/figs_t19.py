"""Figuras del Tema 19 (músculo esquelético), redibujadas de las diapositivas. Las usa gen_tema19.py."""
import sys, math, random
B = '/home/user/Javier-Falero-lvarez/biofisica'
for p in ('herramientas', 'apuntes/tema10', 'apuntes/tema11', 'apuntes/tema13', 'apuntes/tema14', 'apuntes/tema15', 'apuntes/tema16', 'apuntes/tema17', 'apuntes/tema18'):
    sys.path.insert(0, f'{B}/{p}')
from figs_t18 import *
from figs_t18 import SVG, sub, poli, flechita, mito, _barra
from graficas import Graf

ROJ, AZ2, VIO, VER2, NAR2 = '#b03a32', '#2b5a9c', '#6b45a8', '#2f7d3e', '#b5651d'
ACT, MIO, TRO, TN = '#c0392b', '#6b45a8', '#2b5a9c', '#d4a017'


def caja(x, y, w, h, t, fondo='#fff', col='#333', size=10, peso=700, tc='#222'):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{fondo}" stroke="{col}" stroke-width="1.4"/>'
            + sub(x + w / 2, y + h / 2 + size * .35, t, tc, size, peso))


def fl(x1, y1, x2, y2, col='#444', w=1.4, dash=None):
    return flechita(x1, y1, x2, y2, col, w, dash)


# ============================================================ diapositiva 4: tipos de músculos
def fig_tipos():
    b = []
    for x, t in ((20, 'Modo de control'), (270, 'Anatómica'), (500, 'Histológica')):
        b.append(caja(x, 10, 170, 30, t, '#f4f4f4', '#333', 11))
    b.append(caja(30, 70, 140, 28, 'Voluntario', '#fff', ROJ, 10.5, 700, ROJ))
    b.append(caja(30, 190, 140, 28, 'Involuntario', '#fff', ROJ, 10.5, 700, ROJ))
    for y, t in ((70, 'Esquelético'), (130, 'Cardíaco'), (250, 'Visceral')):
        b.append(caja(280, y, 150, 28, t, '#f3d9e3' if t != 'Visceral' else '#fff', '#333', 10.5))
    b.append(caja(520, 100, 140, 28, 'Estriado', '#fff', '#333', 10.5))
    b.append(caja(520, 250, 140, 28, 'Liso', '#f3d9e3', '#333', 10.5))
    b.append(fl(170, 84, 276, 84) + f'<path d="M170,204 H220 V144 H276 M220,204 V264 H276" fill="none" stroke="#444" stroke-width="1.4"/>' + fl(262, 144, 276, 144) + fl(262, 264, 276, 264))
    b.append(f'<path d="M520,114 H480 V84 H434 M480,114 V144 H434" fill="none" stroke="#444" stroke-width="1.4"/>' + fl(448, 84, 434, 84) + fl(448, 144, 434, 144) + fl(520, 264, 434, 264))
    return SVG(680, 290, ''.join(b))


# ============================================================ diapositivas 5 y 6: la unión neuromuscular
def fig_union():
    b = []
    # izquierda: axón motor ramificado sobre fibras musculares
    for y in (40, 120):
        b.append(f'<rect x="10" y="{y}" width="300" height="62" rx="28" fill="#e8b9b0" stroke="#a9665a" stroke-width="1.4"/>')
        for k in range(14):
            b.append(f'<line x1="{30+k*20}" y1="{y+6}" x2="{30+k*20}" y2="{y+56}" stroke="#c98f84" stroke-width=".8"/>')
    b.append('<path d="M60,0 C90,40 120,60 160,78 M120,52 C140,110 170,130 200,148" fill="none" stroke="#e9dcc0" stroke-width="9" stroke-linecap="round"/>')
    b.append('<path d="M60,0 C90,40 120,60 160,78 M120,52 C140,110 170,130 200,148" fill="none" stroke="#a8946a" stroke-width="1.2"/>')
    for (x, y) in ((160, 78), (172, 70), (150, 86), (200, 148), (212, 142), (190, 156)):
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="6" fill="#f2e6c9" stroke="#a8946a"/>')
    b.append(sub(66, 14, 'axón motor', '#6b5a30', 9.5, 700, 'start') + sub(232, 64, 'botones terminales', '#6b5a30', 9, 700, 'start'))
    b.append(sub(160, 198, 'fibras musculares esqueléticas', '#8a3d32', 9.5, 700))
    # derecha: detalle de la sinapsis
    X0 = 340
    b.append(f'<path d="M{X0},40 Q{X0+170},-10 {X0+340},40 L{X0+340},100 Q{X0+170},120 {X0},100 Z" fill="#f2e6c9" stroke="#a8946a" stroke-width="1.4"/>')
    rnd = random.Random(3)
    for i in range(16):
        x, y = X0 + 30 + rnd.uniform(0, 280), rnd.uniform(38, 88)
        b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="6" fill="#fff" stroke="#8a7440"/><circle cx="{x:.0f}" cy="{y:.0f}" r="2.2" fill="#5a2a86"/>')
    # fibra muscular con pliegues de unión
    yb = 128
    d = f'M{X0},{yb}'
    for k in range(5):
        xa = X0 + 30 + k * 64
        d += f' L{xa},{yb} L{xa},{yb+40} L{xa+14},{yb+40} L{xa+14},{yb}'
    d += f' L{X0+340},{yb} L{X0+340},{yb+70} L{X0},{yb+70} Z'
    b.append(f'<path d="{d}" fill="#e8b9b0" stroke="#a9665a" stroke-width="1.4"/>')
    for k in range(5):
        xa = X0 + 30 + k * 64
        for yy in (yb + 4, yb + 14, yb + 24):
            b.append(f'<rect x="{xa-5}" y="{yy}" width="5" height="6" fill="#2f7d3e"/><rect x="{xa+14}" y="{yy}" width="5" height="6" fill="#2f7d3e"/>')
    # hendidura con matriz fibrosa
    for k in range(18):
        x = X0 + 8 + k * 19
        b.append(f'<path d="M{x},{106} q5,8 0,16" fill="none" stroke="#b5651d" stroke-width=".9"/>')
    b.append(f'<rect x="{X0+120}" y="96" width="12" height="8" fill="#1d6d8c"/>' + sub(X0 + 126, 92, 'canal de Ca²⁺', '#1d6d8c', 8.5, 700))
    # vesícula liberando
    b.append(f'<path d="M{X0+220},100 q10,-16 20,0" fill="#fff" stroke="#8a7440"/>' + ''.join(f'<circle cx="{X0+224+k*4}" cy="{110+k%2*4}" r="1.6" fill="#5a2a86"/>' for k in range(4)))
    b.append(sub(X0 + 170, 16, 'terminación nerviosa (vesículas sinápticas con ACh)', '#6b5a30', 9, 700))
    b.append(sub(X0 + 350, 114, 'hendidura: unos 50 nm', '#7a3d12', 8.5, 700, 'end'))
    b.append(sub(X0 + 350, 124, '(matriz fibrosa con acetilcolinesterasa)', '#7a3d12', 8, 400, 'end'))
    b.append(sub(X0 + 170, yb + 88, 'membrana muscular con pliegues de unión', '#8a3d32', 9, 700))
    b.append(sub(X0 + 170, yb + 100, '(verde: receptores de acetilcolina)', VER2, 8.5, 400))
    return SVG(700, 240, ''.join(b))


# ============================================================ diapositiva 8: papel del calcio externo
def fig_calcio_externo():
    b = []
    # A: montaje
    b.append(sub(10, 16, 'A', '#222', 11, 700, 'start'))
    b.append('<path d="M30,150 H150 Q170,150 172,130 L172,180 Q170,160 150,160 H30 Z" fill="#888" stroke="#444"/>')
    b.append('<rect x="190" y="40" width="26" height="190" fill="#777" stroke="#444"/>')
    b.append('<path d="M120,60 L168,120" stroke="#555" stroke-width="6" stroke-linecap="round"/><path d="M120,60 L168,120" stroke="#ddd" stroke-width="3"/>')
    b.append(sub(110, 52, 'pipeta que expulsa Ca²⁺', '#1d6d8c', 9, 700, 'end'))
    b.append('<path d="M290,50 L220,110" stroke="#555" stroke-width="2"/>' + sub(292, 44, 'registro del potencial postsináptico', '#222', 9, 700, 'start'))
    b.append('<path d="M40,150 V110" stroke="#333"/>' + sub(40, 104, 'estímulo', '#222', 9, 700))
    b.append(sub(80, 180, 'terminal presináptico', '#222', 9, 400) + sub(80, 192, 'del axón motor', '#222', 9, 400))
    b.append(sub(232, 244, 'célula muscular', '#222', 9, 400))
    # B: trazas
    X0 = 370
    b.append(sub(X0 - 10, 90, 'B', '#222', 11, 700, 'start'))
    filas = (('potencial postsináptico', 110), ('expulsión de Ca²⁺', 160), ('estímulo presináptico', 210))
    for t, y in filas:
        b.append(sub(X0 + 10, y - 14, t, '#333', 8.5, 700, 'start'))
    for k, (pps, ca) in enumerate(((False, False), (True, True), (False, True))):
        x = X0 + 10 + k * 105
        b.append(sub(x + 45, 86, str(k + 1), '#222', 10, 700))
        y = 110
        if pps:
            b.append(f'<path d="M{x},{y} h22 q14,-24 30,-14 q20,10 38,12" fill="none" stroke="#222" stroke-width="1.4"/>')
        else:
            b.append(f'<path d="M{x},{y} h90" stroke="#222" stroke-width="1.4"/>')
        y = 160
        b.append(f'<path d="M{x},{y} h14 v-12 h8 v12 h68" fill="none" stroke="#222" stroke-width="1.4"/>' if ca else f'<path d="M{x},{y} h90" stroke="#222" stroke-width="1.4"/>')
        y = 210
        b.append(f'<path d="M{x},{y} h18 v-12 h6 v12 h66" fill="none" stroke="#222" stroke-width="1.4"/>')
    return SVG(700, 256, ''.join(b))


# ============================================================ diapositiva 9: potenciales de placa en miniatura
def fig_mepp():
    b = []
    rnd = random.Random(5)
    b.append(sub(10, 16, 'A', '#222', 11, 700, 'start'))
    pos = [None, 0.6, 0.18, 0.9, None, 0.6]
    for k in range(6):
        y = 30 + k * 26
        pts = []
        for i in range(300):
            t = i / 300
            v = rnd.uniform(-.6, .6)
            if pos[k] is not None and t > pos[k]:
                u = (t - pos[k]) * 60
                v -= 10 * (1 - math.exp(-u * 3)) * math.exp(-u / 2)
            pts.append((30 + i, y + v))
        b.append(poli(pts, '#222', 1))
    b.append(_barra(340, 150, 20, '2 mV', True) + _barra(270, 172, 70, '10 ms'))
    b.append(sub(170, 198, 'Sin estimular: cada «escalón» es un potencial de placa en miniatura', '#444', 8.8))
    # B: histograma
    g = Graf(430, 30, 230, 150, 0, 0.9, 0, 40)
    g.ejes('amplitud (mV)', 'nº de observaciones').ticks_x([0.2, 0.4, 0.6, 0.8]).ticks_y([0, 10, 20, 30, 40])
    for c, h in ((0.2, 1), (0.3, 25), (0.4, 30), (0.5, 20), (0.6, 2)):
        g.raw(f'<rect x="{g.X(c-0.05):.1f}" y="{g.Y(h):.1f}" width="{g.X(0.1)-g.X(0):.1f}" height="{g.Y(0)-g.Y(h):.1f}" fill="#fff" stroke="#222"/>')
    g.curva(lambda x: 35 * math.exp(-((x - 0.4) / 0.085) ** 2 / 2), 0.1, 0.7, color='#222', w=1.6)
    b.append(sub(420, 16, 'B', '#222', 11, 700, 'start') + g.svg())
    return SVG(700, 214, ''.join(b))


# ============================================================ diapositiva 10: liberación cuántica
def fig_cuantica():
    b = []
    b.append(sub(10, 16, 'A', '#222', 11, 700, 'start'))
    resp = [(4, 'cuádruple (1,6 mV)'), (0, 'fallo'), (1, 'unidad (0,4 mV)'), (2, 'doble (0,8 mV)'), (1, 'unidad (0,4 mV)'), (0, 'fallo'), (2, 'doble (0,8 mV)'), (2, 'doble (0,8 mV)')]
    for k, (n, t) in enumerate(resp):
        y = 34 + k * 22
        b.append(sub(24, y + 3, f'{k+1}.', '#444', 8.5, 400, 'end'))
        pts = [(30, y), (110, y), (112, y - 3), (114, y + 2), (116, y)]
        if n:
            pts += [(122, y - 4.2 * n), (140, y - 1.5 * n), (170, y)]
        pts += [(200, y)]
        b.append(poli(pts, '#222', 1.2) + sub(206, y + 3, t, '#333', 8.5, 400, 'start'))
    for y in (34, 100):
        b.append(f'<path d="M{46},{y} q4,-6 8,0" fill="none" stroke="#c0392b" stroke-width="1.2"/>')
    b.append(sub(50, 24, '*', ROJ, 11, 700))
    b.append(fl(113, 222, 113, 208) + sub(113, 232, 'estímulo del axón motor', '#333', 8.5))
    b.append(sub(50, 246, '* espontáneo (miniatura, 0,4 mV)', ROJ, 8.5, 400, 'start'))
    # B: histograma con picos
    g = Graf(410, 30, 260, 180, 0, 3.0, 0, 22)
    g.ejes('amplitud del potencial de placa (mV)', 'nº de observaciones').ticks_x([0, 0.4, 0.8, 1.2, 1.6, 2.0, 2.4, 2.8]).ticks_y([0, 4, 8, 12, 16, 20])
    g.raw(f'<rect x="{g.X(-0.02):.1f}" y="{g.Y(18):.1f}" width="{g.X(0.1)-g.X(0):.1f}" height="{g.Y(0)-g.Y(18):.1f}" fill="#fff" stroke="#222"/>')
    def dens(x):
        return sum(a * math.exp(-((x - m) / s) ** 2 / 2) for a, m, s in ((20, 0.4, 0.07), (17, 0.8, 0.1), (11, 1.2, 0.13), (7, 1.6, 0.16), (4, 2.0, 0.2), (2, 2.4, 0.25)))
    for i in range(27):
        c = 0.25 + i * 0.1
        h = max(0.5, dens(c) + random.Random(i).uniform(-1.5, 1.5))
        g.raw(f'<rect x="{g.X(c-0.05):.1f}" y="{g.Y(h):.1f}" width="{g.X(0.1)-g.X(0):.1f}" height="{g.Y(0)-g.Y(h):.1f}" fill="#fff" stroke="#999"/>')
    g.curva(dens, 0.15, 3.0, color='#222', w=1.8)
    for x, y, t in ((0.0, 20.5, 'fallos'), (0.4, 21.5, 'unidades'), (0.8, 18.5, 'dobles'), (1.25, 13.5, 'triples'), (1.7, 10.5, 'cuádruples')):
        g.texto(x, y, t, 8.5, 'middle', '#333', 700)
    b.append(sub(400, 16, 'B', '#222', 11, 700, 'start') + g.svg())
    return SVG(700, 256, ''.join(b))


# ============================================================ diapositiva 11: potencial de placa terminal
def fig_placa():
    b = []
    # esquema de los electrodos
    b.append('<rect x="70" y="20" width="60" height="280" rx="10" fill="#e8b9b0" stroke="#a9665a"/>')
    b.append('<path d="M20,10 C40,40 60,50 66,70" fill="none" stroke="#a8946a" stroke-width="6"/>')
    for y in (70, 110, 150):
        b.append(f'<ellipse cx="66" cy="{y}" rx="8" ry="12" fill="#f2e6c9" stroke="#a8946a"/>')
    b.append(sub(14, 90, 'terminal', '#6b5a30', 8.5, 700, 'start') + sub(100, 318, 'fibra muscular', '#8a3d32', 8.5, 700))
    ys = (40, 112, 190, 270)
    for k, y in enumerate(ys):
        x0 = 100 if k else 40
        b.append(f'<line x1="{x0}" y1="{y+ (10 if k else 20)}" x2="170" y2="{y}" stroke="#555" stroke-width="2"/>' + sub(176, y + 4, str(k + 1), '#222', 9, 700, 'start'))
    tit = ('1. potencial de acción del axón motor', '2. potencial de placa', '3. mezcla de los dos potenciales', '4. potencial de acción del músculo')
    def pa(t, t0, base):
        if t < t0: return base
        u = t - t0
        return base + (110 if base < -75 else 110) * math.exp(-((u - 0.4) / 0.28) ** 2) - 0 if u < 0.4 else base + 110 * math.exp(-((u - 0.4) / 0.28) ** 2) + (0 if u < 1 else -5 * math.exp(-(u - 1) / 3))
    fns = [lambda t: -70 + 100 * math.exp(-((t - 1.2) / 0.3) ** 2),
           lambda t: -80 if t < 1.8 else -80 + 75 * (1 - math.exp(-(t - 1.8) / 0.8)) * math.exp(-(t - 1.8) / 4),
           lambda t: (-80 if t < 1.8 else -80 + 45 * (1 - math.exp(-(t - 1.8) / 0.6))) if t < 3.3 else -80 + 110 * math.exp(-((t - 4) / 0.45) ** 2) + 30 * math.exp(-(t - 3.3) / 2.5),
           lambda t: -80 + 110 * math.exp(-((t - 4.1) / 0.4) ** 2) + (8 * math.exp(-(t - 4.5) / 3) if t > 4.5 else 0)]
    for k, y in enumerate(ys):
        g = Graf(260, y - 20, 380, 60, 0, 12, -90, 35)
        g.guia(y=-55 if k else None, x=12, color='#c0392b', dash='3 3') if k else None
        if k == 1:
            g.guia(y=-15, x=12, color='#c0392b', dash='3 3').texto(12, -12, 'potencial de reversión', 8, 'end', ROJ).texto(12, -52, 'umbral', 8, 'end', ROJ)
        elif k:
            g.texto(12, -52, 'umbral', 8, 'end', ROJ)
        g.curva(fns[k], n=400, color='#222', w=1.5)
        g.raw(f'<line x1="260" y1="{y-20}" x2="260" y2="{y+40}" stroke="#333"/>')
        g.ticks_y([-80, 0] if k else [-70, 0], size=8)
        b.append(g.svg() + sub(450, y - 24, tit[k], '#222', 9, 700))
    g = Graf(260, 300, 380, 1, 0, 12, 0, 1)
    g.raw('<line x1="260" y1="301" x2="640" y2="301" stroke="#333"/>').ticks_x([0, 2, 4, 6, 8, 10, 12], size=8.5)
    b.append(g.svg() + sub(450, 328, 'tiempo (ms)', '#444', 9) + sub(230, 170, 'mV', '#444', 9))
    return SVG(700, 336, ''.join(b))


# ============================================================ diapositivas 12 y 13: del músculo a la miofibrilla
def _cil(x, y, L, r, fill, stroke, op=1):
    """cilindro horizontal visto de lado con tapa elíptica a la derecha."""
    return (f'<path d="M{x},{y-r} H{x+L} A{r*.35},{r} 0 0 1 {x+L},{y+r} H{x} A{r*.35},{r} 0 0 1 {x},{y-r} Z" fill="{fill}" stroke="{stroke}" stroke-width="1.2" opacity="{op}"/>'
            + f'<ellipse cx="{x+L}" cy="{y}" rx="{r*.35}" ry="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.2" style="filter:brightness(1.1)"/>')


def fig_musculo():
    b = []
    # músculo con tendón y epimisio
    b.append('<path d="M10,70 L60,60 L60,100 L10,90 Z" fill="#eee8dc" stroke="#999"/>')
    b.append(_cil(60, 80, 150, 46, '#b8554a', '#7a2a22'))
    cx, cy = 210, 80
    rnd = random.Random(2)
    for i in range(7):
        a = i * 2 * math.pi / 7
        b.append(f'<ellipse cx="{cx+7*math.cos(a):.0f}" cy="{cy+28*math.sin(a):.0f}" rx="6" ry="11" fill="#d98c80" stroke="#f3e3d0" stroke-width="2"/>')
    b.append(sub(30, 118, 'tendón', '#555', 9, 700))
    b.append(sub(140, 24, 'músculo (envuelto por el epimisio)', '#7a2a22', 9, 700))
    b.append(sub(255, 60, 'fascículos', '#7a2a22', 9, 700, 'start') + sub(255, 72, '(perimisio)', '#7a2a22', 8.5, 400, 'start'))
    # fascículo → fibra
    b.append(fl(240, 110, 300, 170, '#555'))
    # fibra muscular grande
    X, Y, L, R = 300, 210, 330, 48
    b.append(_cil(X, Y, L, R, '#f4d2a0', '#a9665a'))
    # miofibrillas en la cara
    for i, (dx, dy) in enumerate(((0, -28), (0, 0), (0, 28), (-8, -14), (-8, 14), (8, -14), (8, 14))):
        b.append(f'<ellipse cx="{X+L+dx:.0f}" cy="{Y+dy:.0f}" rx="5" ry="11" fill="#d98c80" stroke="#f7ef7a" stroke-width="2"/>')
    # estrías y túbulos
    for k in range(16):
        x = X + 14 + k * 20
        b.append(f'<line x1="{x}" y1="{Y-R+4}" x2="{x}" y2="{Y+R-4}" stroke="#c98f64" stroke-width="{3 if k%2 else 1}" opacity=".6"/>')
    for k in range(4):
        x = X + 40 + k * 80
        b.append(f'<path d="M{x},{Y-R} v{2*R}" stroke="#2f7d3e" stroke-width="2.5"/>')
    b.append(f'<path d="M{X+60},{Y-R+10} h40 M{X+60},{Y-R+22} h40 M{X+140},{Y-R+10} h40" stroke="#e6cf3a" stroke-width="5" stroke-linecap="round" opacity=".9"/>')
    for (x, y) in ((X + 90, Y + 30), (X + 230, Y - 30)):
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="16" ry="7" fill="#e7a48c" stroke="#a05a44"/>')
    b.append(mito(X + 170, Y + 34, 14, 6))
    # rótulos
    b.append(sub(X + 90, Y + 60 + 14, 'núcleo (hay muchos)', '#7a3d2a', 8.5, 700))
    b.append(sub(X + 40, Y - R - 22, 'túbulo T (verde)', VER2, 8.5, 700))
    b.append(sub(X + 130, Y - R - 8, 'retículo sarcoplásmico (amarillo)', '#8a7a10', 8.5, 700))
    b.append(sub(X + 250, Y + R + 14, 'sarcolema: membrana de la fibra', '#8a3d32', 8.5, 700))
    b.append(sub(X + 170, Y + 60 + 14, 'mitocondria', '#8a3d32', 8.5, 700))
    b.append(sub(X + L + 24, Y - 56, 'miofibrillas', '#8a3d32', 8.5, 700, 'start'))
    b.append(sub(X + L + 24, Y - 44, '(endomisio alrededor', '#8a3d32', 8, 400, 'start') + sub(X + L + 24, Y - 34, 'de cada fibra)', '#8a3d32', 8, 400, 'start'))
    b.append(sub(X + 160, Y + 98 + 8, 'fibra muscular = una célula, larga y multinucleada', '#333', 9, 700))
    return SVG(700, 318, ''.join(b))


# ============================================================ diapositiva 14: la tríada
def fig_triada():
    b = []
    b.append('<rect x="0" y="0" width="700" height="170" fill="#f8efe3"/>')
    for x in (150, 450):
        # túbulo T central y dos cisternas
        b.append(f'<rect x="{x-6}" y="0" width="12" height="170" fill="#bfe3c6" stroke="#2f7d3e" stroke-width="1.4"/>')
        for s in (-1, 1):
            xc = x + s * 30
            b.append(f'<rect x="{xc-18}" y="20" width="36" height="130" rx="14" fill="#f7ef7a" stroke="#a89620" stroke-width="1.4"/>')
            b.append(f'<path d="M{xc+s*18},60 h{s*70} M{xc+s*18},110 h{s*70}" stroke="#a89620" stroke-width="6" stroke-linecap="round" opacity=".8"/>')
            for k in range(8):
                b.append(f'<circle cx="{xc + random.Random(k+x+s).uniform(-10,10):.0f}" cy="{30+k*15}" r="2.6" fill="#2f9c6a"/>')
        b.append(f'<line x1="{x-130}" y1="160" x2="{x+130}" y2="160" stroke="#555" stroke-width="3" stroke-dasharray="2 3"/>')
    b.append(sub(150, 186, 'una tríada: cisterna terminal + túbulo T + cisterna terminal', '#333', 9.5, 700))
    b.append(sub(450, 186, 'otra tríada, a la altura de la siguiente línea Z', '#333', 9.5, 400))
    b.append(sub(300, 60, 'retículo sarcoplásmico', '#8a7a10', 9, 700) + sub(300, 72, '(guarda el Ca²⁺: puntos verdes)', '#8a7a10', 8.5))
    b.append(sub(150, 14, 'túbulo T', VER2, 9, 700) + sub(110, 14, 'cisterna', '#8a7a10', 8.5, 700, 'end'))
    return SVG(700, 196, ''.join(b))


# ============================================================ diapositivas 15 y 16: el sarcómero y sus cortes
def _fino(x1, x2, y, col=ACT):
    return f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{col}" stroke-width="3" stroke-linecap="round"/>'


def _grueso(x1, x2, y, cab=True):
    s = f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{MIO}" stroke-width="6" stroke-linecap="round"/>'
    if cab:
        xm = (x1 + x2) / 2
        for x in range(int(x1) + 6, int(x2) - 4, 11):
            if abs(x - xm) < 14:
                continue
            d = 1 if x > xm else -1
            for s_ in (-1, 1):
                s += f'<line x1="{x}" y1="{y+s_*3}" x2="{x+d*5}" y2="{y+s_*8}" stroke="{MIO}" stroke-width="2"/>'
    return s


def sarcomero(x0, y0, L=420, solape=0.0, rot=True, titina=True):
    """Dibuja un sarcómero entre dos líneas Z. solape en px extra (contracción)."""
    s = []
    zx1, zx2 = x0, x0 + L
    xm = (zx1 + zx2) / 2
    gL = 130  # semilongitud del filamento grueso (1,6 µm en total)
    fL = 160 + solape  # longitud de cada filamento fino (1 µm)
    for k in range(4):
        y = y0 + 10 + k * 22
        s.append(_fino(zx1, zx1 + fL, y - 6) + _fino(zx2 - fL, zx2, y - 6))
        s.append(_fino(zx1, zx1 + fL, y + 6) + _fino(zx2 - fL, zx2, y + 6))
        s.append(_grueso(xm - gL, xm + gL, y))
        if titina and k == 1:
            s.append(f'<path d="M{zx1},{y} q8,-5 16,0 t16,0 t16,0 t16,0 L{xm-gL},{y}" fill="none" stroke="#2f7d3e" stroke-width="1.3"/>')
    for zx in (zx1, zx2):
        s.append(f'<path d="M{zx-6},{y0-4} L{zx+6},{y0+20} L{zx-6},{y0+44} L{zx+6},{y0+68} L{zx-6},{y0+92}" fill="none" stroke="#333" stroke-width="2.6"/>')
    s.append(f'<line x1="{xm}" y1="{y0-4}" x2="{xm}" y2="{y0+92}" stroke="#333" stroke-width="2"/>')
    return ''.join(s), (zx1, zx2, xm, gL, fL)


def fig_sarcomero():
    b = []
    x0, y0 = 120, 60
    s, (z1, z2, xm, gL, fL) = sarcomero(x0, y0)
    b.append(s)
    def llave(xa, xb, y, t, col='#222', arriba=True):
        d = -1 if arriba else 1
        return (f'<path d="M{xa},{y} v{d*6} H{xb} v{-d*6}" fill="none" stroke="{col}" stroke-width="1.2"/>'
                + sub((xa + xb) / 2, y + d * 10 + (0 if arriba else 6), t, col, 9, 700))
    b.append(llave(xm - gL, xm + gL, y0 - 10, 'banda A (miosina, y actina donde se solapan)'))
    b.append(llave(z2 - fL, xm - gL + 0, y0 - 34, '') if False else '')
    b.append(llave(z1, xm - gL, y0 + 106, 'media banda I', '#222', False))
    b.append(llave(xm + gL, z2, y0 + 106, 'media banda I', '#222', False))
    b.append(llave(z1 + fL, z2 - fL, y0 + 130, 'zona H (solo miosina)', '#222', False))
    b.append(sub(z1, y0 + 160, 'línea Z', '#222', 9, 700) + sub(z2, y0 + 160, 'línea Z', '#222', 9, 700) + sub(xm, y0 + 172, 'línea M', '#222', 9, 700))
    b.append(llave(z1, z2, y0 + 190, 'un sarcómero ≈ 2,2 µm (de línea Z a línea Z)', '#8a3d32', False))
    # leyenda
    b.append(_fino(560, 590, 70) + sub(596, 74, 'actina (fino)', ACT, 9, 700, 'start'))
    b.append(_grueso(560, 590, 92, False) + sub(596, 96, 'miosina (grueso)', MIO, 9, 700, 'start'))
    b.append(f'<path d="M560,114 q4,-4 8,0 t8,0 t8,0" fill="none" stroke="#2f7d3e" stroke-width="1.4"/>' + sub(596, 118, 'titina', VER2, 9, 700, 'start'))
    b.append(sub(560, 140, 'nebulina: va a lo largo', '#444', 8.5, 400, 'start') + sub(560, 152, 'del filamento fino', '#444', 8.5, 400, 'start'))
    b.append(sub(560, 170, 'α-actinina: en la línea Z', '#444', 8.5, 400, 'start'))
    # cortes transversales
    Yc = 330
    cortes = (('A: solo actina', 'I'), ('B: miosina rodeada por 6 finos', 'AI'), ('C: solo miosina', 'H'), ('D: línea M', 'M'))
    posx = (z1 + 40, xm - gL + 30, xm + 18, xm)
    for k, ((t, tipo), px) in enumerate(zip(cortes, posx)):
        cx = 90 + k * 170
        b.append(f'<line x1="{px}" y1="{y0+92}" x2="{cx}" y2="{Yc-46}" stroke="#aaa" stroke-dasharray="3 3"/>')
        b.append(f'<circle cx="{cx}" cy="{Yc}" r="44" fill="#fbf6d8" stroke="#888"/>')
        if tipo == 'I':
            for i in range(-2, 3):
                for j in range(-2, 3):
                    if i * i + j * j <= 5:
                        b.append(f'<circle cx="{cx+i*14+(j%2)*7}" cy="{Yc+j*13}" r="3" fill="{AZ2}"/>')
        else:
            gruesos = [(0, 0), (26, 0), (-26, 0), (13, 22), (-13, 22), (13, -22), (-13, -22)]
            for (gx, gy) in gruesos:
                b.append(f'<circle cx="{cx+gx}" cy="{Yc+gy}" r="5" fill="{ACT if False else "#d23c6c"}"/>')
            if tipo == 'AI':
                for (gx, gy) in gruesos[:1] + gruesos[3:]:
                    for a in range(6):
                        ang = a * math.pi / 3 + math.pi / 6
                        b.append(f'<circle cx="{cx+gx+15*math.cos(ang)*.9:.1f}" cy="{Yc+gy+15*math.sin(ang)*.9:.1f}" r="2.6" fill="{AZ2}"/>')
            if tipo == 'M':
                for (gx, gy) in gruesos[1:]:
                    b.append(f'<line x1="{cx}" y1="{Yc}" x2="{cx+gx}" y2="{Yc+gy}" stroke="#d23c6c" stroke-width="1.5"/>')
        b.append(sub(cx, Yc + 62, t, '#222', 8.8, 700))
    b.append(sub(350, Yc + 80, 'azul: filamentos finos (actina); rosa: filamentos gruesos (miosina)', '#444', 8.8))
    return SVG(700, 420, ''.join(b))


# ============================================================ diapositiva 17: la molécula de miosina
def fig_miosina():
    b = []
    # filamento grueso arriba
    y = 40
    b.append(f'<line x1="40" y1="{y}" x2="660" y2="{y}" stroke="{MIO}" stroke-width="10" stroke-linecap="round"/>')
    for x in range(50, 650, 14):
        if abs(x - 350) < 20:
            continue
        d = 1 if x > 350 else -1
        for s_ in (-1, 1):
            b.append(f'<ellipse cx="{x+d*6}" cy="{y+s_*10}" rx="4" ry="3" fill="#8a6bc4"/>')
    b.append(sub(350, 18, 'filamento grueso: cientos de miosinas unidas por la cola', MIO, 9.5, 700))
    b.append(f'<rect x="600" y="26" width="50" height="28" fill="none" stroke="#333" stroke-dasharray="3 2"/>' + '<path d="M600,54 L430,110 M650,54 L560,110" stroke="#888" stroke-dasharray="3 3"/>')
    # molécula ampliada
    yc = 250
    b.append(f'<path d="M40,{yc} ' + ' '.join(f'Q{50+i*20},{yc-6 if i%2 else yc+6} {60+i*20},{yc}' for i in range(14)) + '" fill="none" stroke="#2b5a9c" stroke-width="4"/>')
    b.append(f'<path d="M40,{yc} ' + ' '.join(f'Q{50+i*20},{yc+6 if i%2 else yc-6} {60+i*20},{yc}' for i in range(14)) + '" fill="none" stroke="#6f93c8" stroke-width="4"/>')
    b.append(f'<path d="M320,{yc} L400,{yc-50}" stroke="#2b5a9c" stroke-width="5"/>')
    b.append(f'<circle cx="320" cy="{yc}" r="5" fill="#fff" stroke="#333" stroke-width="1.5"/><circle cx="400" cy="{yc-50}" r="5" fill="#fff" stroke="#333" stroke-width="1.5"/>')
    for (cx, cy, ang) in ((440, yc - 120, -20), (480, yc - 70, 30)):
        b.append(f'<line x1="400" y1="{yc-50}" x2="{cx-10}" y2="{cy+20}" stroke="#2b5a9c" stroke-width="4"/>')
        b.append(f'<ellipse cx="{cx-6}" cy="{cy+24}" rx="6" ry="4" fill="#123a6b"/><ellipse cx="{cx-2}" cy="{cy+14}" rx="5" ry="3.5" fill="#9fc0e8"/>')
        b.append(f'<ellipse cx="{cx+10}" cy="{cy-10}" rx="22" ry="30" transform="rotate({ang} {cx+10} {cy-10})" fill="#3f7fc9" stroke="#1d4a8c"/>')
    b.append(sub(150, yc + 28, 'cola: las dos cadenas pesadas enrolladas en doble hélice', '#2b5a9c', 9, 700))
    b.append(sub(360, yc + 14, 'brazo', '#2b5a9c', 9, 700, 'start'))
    b.append(sub(310, yc - 14, 'bisagra', '#444', 8.5, 700, 'end') + sub(392, yc - 62, 'bisagra', '#444', 8.5, 700, 'end'))
    b.append(sub(520, yc - 150, 'cabezas globulares (con actividad ATPasa', '#1d4a8c', 9, 700, 'start') + sub(520, yc - 138, 'y sitio de unión a la actina)', '#1d4a8c', 9, 700, 'start'))
    b.append(sub(500, yc - 30, 'cuello con las cadenas ligeras', '#444', 8.5, 700, 'start') + sub(500, yc - 18, '(2 esenciales y 2 reguladoras)', '#444', 8.5, 400, 'start'))
    b.append(sub(350, yc + 56, 'una miosina = 2 cadenas pesadas + 4 cadenas ligeras', '#222', 10, 700))
    return SVG(700, 318, ''.join(b))


# ============================================================ diapositiva 18: el filamento fino
def _filamento_fino(x0, y, L, ca=False):
    s = []
    for i in range(int(L / 13)):
        x = x0 + i * 13
        s.append(f'<circle cx="{x}" cy="{y-5+ (3*math.sin(i*.5))}" r="6.5" fill="#e6a6d9" stroke="#b067a0" stroke-width=".8"/>')
        s.append(f'<circle cx="{x+6}" cy="{y+5- (3*math.sin(i*.5))}" r="6.5" fill="#d98ccb" stroke="#b067a0" stroke-width=".8"/>')
    dy = -7 if ca else 0
    s.append(f'<path d="M{x0},{y+dy} ' + ' '.join(f'Q{x0+20+i*40},{y+dy+(10 if i%2 else -10)} {x0+40+i*40},{y+dy}' for i in range(int(L/40))) + f'" fill="none" stroke="{AZ2}" stroke-width="3"/>')
    for i in range(3):
        x = x0 + 60 + i * 130
        s.append(f'<circle cx="{x}" cy="{y-14+dy}" r="6" fill="#d8382f"/><circle cx="{x+6}" cy="{y-24+dy}" r="6" fill="#d8382f"/><circle cx="{x+2}" cy="{y-34+dy}" r="6" fill="#d8382f"/>')
        if ca:
            s.append(f'<circle cx="{x+4}" cy="{y-48+dy}" r="6" fill="#3bb36b" stroke="#1d7a44"/>')
        # sitios de unión (amarillos)
        for dx in (-30, 30):
            s.append(f'<circle cx="{x+dx}" cy="{y+4}" r="4.5" fill="#f2d024" stroke="#8a7a10" opacity="{1 if ca else .5}"/>')
    return ''.join(s)


def fig_fino():
    b = []
    for k, ca in enumerate((False, True)):
        y = 70 + k * 150
        b.append(_filamento_fino(40, y, 480, ca))
        # cabezas de miosina debajo
        for i in range(3):
            x = 70 + i * 130
            if ca:
                b.append(f'<path d="M{x-20},{y+70} q10,-10 10,-40 l10,-14" fill="none" stroke="#3aa14a" stroke-width="4"/>' + f'<ellipse cx="{x-2}" cy="{y+14}" rx="8" ry="11" fill="#5ac25f" stroke="#2f7d3e"/>')
            else:
                b.append(f'<path d="M{x-20},{y+70} q10,-10 12,-30" fill="none" stroke="#3aa14a" stroke-width="4"/>' + f'<ellipse cx="{x-6}" cy="{y+32}" rx="8" ry="11" fill="#5ac25f" stroke="#2f7d3e"/>')
        b.append(f'<line x1="30" y1="{y+72}" x2="540" y2="{y+72}" stroke="#3aa14a" stroke-width="6"/>')
        b.append(sub(560, y - 10, 'EN REPOSO' if not ca else 'CON Ca²⁺', ROJ if ca else '#333', 10, 700, 'start'))
        b.append(sub(560, y + 6, 'la tropomiosina tapa' if not ca else 'el Ca²⁺ se une a la troponina', '#444', 8.8, 400, 'start'))
        b.append(sub(560, y + 18, 'los sitios de unión' if not ca else 'C, la tropomiosina se desplaza', '#444', 8.8, 400, 'start'))
        b.append(sub(560, y + 30, 'de la actina' if not ca else 'y deja libres los sitios de unión', '#444', 8.8, 400, 'start'))
    b.append(sub(40, 18, 'actina (rosa, 2 cadenas)   tropomiosina (azul)   troponina (rojo: T, I y C)   calcio (verde claro)   cabeza de miosina (verde)', '#333', 8.8, 700, 'start'))
    b.append(sub(100, 300, 'sitios de unión (amarillos)', '#8a7a10', 8.8, 700))
    return SVG(700, 310, ''.join(b))


# ============================================================ diapositivas 19-21: acoplamiento excitación-contracción
def _num19(x, y, n, col='#222'):
    return f'<circle cx="{x}" cy="{y}" r="9" fill="#fff" stroke="{col}" stroke-width="1.6"/>' + sub(x, y + 3.5, str(n), col, 9.5, 700)


def fig_triada_exc():
    """Diapositiva 19: tríada en reposo y en excitación."""
    b = []
    for k, exc in enumerate((False, True)):
        x0 = 20 + k * 350
        # cisterna, túbulo T, (solo un lado para simplificar: cisterna | túbulo)
        b.append(f'<rect x="{x0}" y="40" width="150" height="180" rx="30" fill="#fbf3c8" stroke="#a89620" stroke-width="1.6"/>')
        b.append(f'<rect x="{x0+180}" y="20" width="40" height="220" rx="8" fill="#cdebd3" stroke="#2f7d3e" stroke-width="1.6"/>')
        for j, y in enumerate((90, 170)):
            # receptor de dihidropiridina en el túbulo y de rianodina en la cisterna
            b.append(f'<rect x="{x0+172}" y="{y-14}" width="16" height="28" rx="4" fill="#cfe0ef" stroke="#2b5a9c"/>')
            if exc:
                b.append(f'<path d="M{x0+150},{y-14} h16 v10 h-6 v8 h6 v10 h-16 Z" fill="#d8382f"/>')
            else:
                b.append(f'<rect x="{x0+150}" y="{y-14}" width="16" height="28" fill="#d8382f"/>')
        # calcio
        rnd = random.Random(k)
        n_in = 14 if not exc else 4
        for i in range(n_in):
            b.append(f'<circle cx="{x0+20+rnd.uniform(0,110):.0f}" cy="{60+rnd.uniform(0,140):.0f}" r="3" fill="#2f9c6a"/>')
        if exc:
            for i in range(12):
                b.append(f'<circle cx="{x0+rnd.uniform(60,170):.0f}" cy="{rnd.uniform(235,260):.0f}" r="3" fill="#2f9c6a"/>')
            b.append(fl(x0 + 158, 100, x0 + 158, 240, '#2f9c6a', 1.6))
        # bomba de Ca del retículo
        b.append(f'<circle cx="{x0+20}" cy="200" r="9" fill="#f2d024" stroke="#8a7a10"/>' + sub(x0 + 20, 190 - 8, 'ATP→ADP', '#8a7a10', 7.5, 700))
        # signos de la membrana del túbulo
        sg = '+' if not exc else '−'
        so = '−' if not exc else '+'
        for y in range(40, 230, 30):
            b.append(sub(x0 + 177, y, so, '#333', 9, 700) + sub(x0 + 200, y, sg, '#333', 9, 700))
        b.append(sub(x0 + 110, 14, 'REPOSO' if not exc else 'EXCITACIÓN', ROJ if exc else '#333', 11, 700))
        b.append(sub(x0 + 75, 236 if not exc else 278, 'cisterna terminal (Ca²⁺ dentro)' if not exc else 'el Ca²⁺ sale al sarcoplasma', '#8a7a10', 8.5, 700))
        b.append(sub(x0 + 250, 130, 'túbulo T', VER2, 8.5, 700, 'start'))
    b.append(sub(350, 296, 'azul: receptor de dihidropiridina (canal de Ca²⁺ tipo L, Cav1.1); rojo: receptor de rianodina tipo 1; amarillo: bomba de Ca²⁺', '#444', 8.6))
    return SVG(700, 306, ''.join(b))


def fig_aec():
    """Diapositivas 20 y 21: la secuencia numerada del acoplamiento."""
    b = []
    b.append('<rect x="0" y="0" width="700" height="380" fill="#fdf3e6"/>')
    # sarcolema arriba con placa motora
    b.append('<path d="M0,70 H90 V300 H120 V70 H400 Q420,70 420,50 Q440,30 470,50 Q480,70 500,70 H700" fill="none" stroke="#a9665a" stroke-width="3"/>')
    b.append('<path d="M420,10 Q445,-5 470,10 L470,48 Q445,30 420,48 Z" fill="#f2e6c9" stroke="#a8946a"/>' + ''.join(f'<rect x="{430+i*9}" y="{54+ (i%2)*6}" width="4" height="4" fill="#c0392b"/>' for i in range(5)))
    b.append(sub(480, 18, 'terminal del axón de la motoneurona', '#6b5a30', 8.8, 700, 'start') + sub(510, 64, 'ACh', ROJ, 8.8, 700, 'start'))
    b.append(_num19(405, 30, 1) + sub(445, 90, 'placa motora', '#8a3d32', 8.5, 700))
    b.append(fl(560, 80, 660, 80, ROJ, 2) + sub(610, 96, 'potencial de acción', ROJ, 8.5, 700))
    b.append(_num19(250, 90, 2) + fl(380, 80, 140, 80, ROJ, 2))
    # túbulo T
    b.append(sub(84, 150, 'túbulo T', VER2, 8.8, 700, 'end'))
    b.append(fl(105, 100, 105, 270, ROJ, 2) + _num19(70, 250, 3))
    # retículo sarcoplásmico
    b.append('<rect x="180" y="120" width="460" height="110" rx="20" fill="#fbf3c8" stroke="#a89620" stroke-width="1.6"/>')
    rnd = random.Random(8)
    for i in range(34):
        b.append(f'<circle cx="{330+rnd.uniform(0,290):.0f}" cy="{150+rnd.uniform(0,70):.0f}" r="3" fill="#2f9c6a"/>')
    b.append(sub(420, 140, 'retículo sarcoplásmico (Ca²⁺)', '#8a7a10', 9, 700))
    # receptor DHP unido al receptor de rianodina
    b.append('<rect x="112" y="176" width="16" height="26" rx="3" fill="#2b5a9c"/>' + sub(120, 194, '+', '#fff', 11, 700))
    b.append('<path d="M128,189 ' + ' '.join(f'q6,-12 12,0' for _ in range(4)) + '" fill="none" stroke="#333" stroke-width="1.6"/>')
    b.append(_num19(150, 150, 4) + sub(84, 214, 'receptor de', '#2b5a9c', 8, 700, 'end') + sub(84, 224, 'dihidropiridina', '#2b5a9c', 8, 700, 'end'))
    b.append(sub(196, 200, 'receptor de rianodina', '#c0392b', 8, 700, 'start') + sub(196, 210, 'tipo 1', '#c0392b', 8, 700, 'start'))
    b.append('<rect x="178" y="180" width="8" height="18" fill="#c0392b"/>')
    # Ca liberado
    for i in range(10):
        b.append(f'<circle cx="{200+rnd.uniform(0,60):.0f}" cy="{240+rnd.uniform(0,40):.0f}" r="3" fill="#2f9c6a"/>')
    b.append(fl(210, 232, 230, 300, '#2f9c6a', 1.6) + _num19(170, 280, 5) + sub(268, 262, 'sale Ca²⁺', '#2f9c6a', 8.5, 700, 'start'))
    # filamentos
    b.append('<rect x="180" y="345" width="330" height="18" fill="#c9b6e0" stroke="#6b45a8"/>' + sub(345, 358, 'filamento grueso (miosina)', '#4b2a86', 8.5, 700))
    b.append('<rect x="240" y="306" width="420" height="10" fill="#d8382f"/>' + '<path d="M660,296 L690,330 L660,364" fill="none" stroke="#c0392b" stroke-width="3"/>')
    for i in range(4):
        x = 280 + i * 70
        b.append(f'<circle cx="{x+14}" cy="302" r="5" fill="#f2d024" stroke="#8a7a10"/><path d="M{x-10},344 q0,-14 10,-20" fill="none" stroke="#6b45a8" stroke-width="3"/><ellipse cx="{x+4}" cy="322" rx="8" ry="6" fill="#9b7fd0" stroke="#4b2a86"/>')
    b.append(_num19(300, 280, 6) + sub(320, 284, 'el Ca²⁺ se une a la troponina; la tropomiosina deja libre el sitio', '#333', 8.5, 700, 'start'))
    b.append(_num19(545, 340, 7) + sub(560, 344, 'golpe de fuerza', '#4b2a86', 8.5, 700, 'start'))
    b.append(_num19(520, 374, 8) + sub(534, 378, 'la actina se desplaza hacia la línea M', '#333', 8.5, 700, 'start'))
    b.append(fl(470, 374, 240, 374, '#333', 1.4) + sub(180, 378, 'línea M', '#333', 8.5, 700, 'end') + sub(690, 290, 'línea Z', '#333', 8.5, 700, 'end'))
    return SVG(700, 388, ''.join(b))


# ============================================================ diapositiva 22: ciclo de los puentes cruzados
def _paso_puente(cx, cy, estado):
    """estado: reposo, unido, golpe, atp, rearme"""
    s = []
    for i in range(8):
        s.append(f'<circle cx="{cx-56+i*16}" cy="{cy-34}" r="7" fill="#4aa14a" stroke="#2f7d3e" stroke-width=".8"/>')
    s.append(f'<rect x="{cx-60}" y="{cy+14}" width="120" height="16" rx="8" fill="#b9d4ea" stroke="#5a86b0"/>')
    ang = {'reposo': 0, 'unido': 0, 'golpe': -45, 'atp': -45, 'rearme': 0}[estado]
    bx, by = cx - 10, cy + 14
    hx, hy = bx + 28 * math.sin(math.radians(-ang)) * -1 + 0, by - 30
    if estado in ('golpe', 'atp'):
        hx = bx - 18
    top = cy - 24 if estado in ('unido', 'golpe') else cy - 14
    s.append(f'<line x1="{bx}" y1="{by}" x2="{hx}" y2="{top+10}" stroke="#6b45a8" stroke-width="4"/>')
    s.append(f'<ellipse cx="{hx}" cy="{top}" rx="8" ry="11" fill="#9b7fd0" stroke="#4b2a86"/>')
    if estado in ('reposo', 'unido'):
        s.append(sub(hx + 16, top - 2, 'ADP', '#b03a32', 7.5, 700, 'start') + sub(hx + 16, top + 8, 'Pi' if estado == 'reposo' else '', '#b03a32', 7.5, 700, 'start'))
    if estado == 'atp':
        s.append(sub(hx + 14, top + 4, 'ATP', '#b03a32', 7.5, 700, 'start'))
    return ''.join(s)


def fig_ciclo():
    b = []
    pos = [(350, 60), (560, 150), (560, 290), (350, 370), (140, 290), (140, 150)]
    est = ['reposo', 'unido', 'unido', 'golpe', 'atp', 'rearme']
    txt = [('1. En reposo: la cabeza, con ADP y Pi,', 'no está unida a la actina'),
           ('2. El puente cruzado se une', 'a la actina'),
           ('3. Se libera el Pi: cambio de', 'forma de la cabeza (el «gatillo»)'),
           ('4. Golpe de fuerza: los filamentos se', 'deslizan; se libera el ADP'),
           ('5. Se une un ATP nuevo a la cabeza:', 'se separa de la actina'),
           ('6. El ATP se hidroliza: la cabeza vuelve', 'a su orientación original («rearmada»)')]
    b.append('<circle cx="350" cy="215" r="150" fill="none" stroke="#e7b3b3" stroke-width="10" opacity=".6"/>')
    for k, ((x, y), e, (t1, t2)) in enumerate(zip(pos, est, txt)):
        b.append(_paso_puente(x, y, e))
        ty = y + 48
        b.append(sub(x, ty, t1, '#222', 8.6, 700) + sub(x, ty + 11, t2, '#444', 8.6, 400))
    b.append(fl(430, 330, 270, 330, '#333', 1.4) + sub(350, 322, 'deslizamiento', '#333', 8.5, 700))
    b.append(sub(350, 215, 'mientras haya Ca²⁺', ROJ, 9.5, 700) + sub(350, 228, 'y ATP, el ciclo se repite', ROJ, 9.5, 700))
    return SVG(700, 440, ''.join(b))


# ============================================================ diapositiva 23: filamentos deslizantes
def fig_deslizantes():
    b = []
    s1, (z1, z2, xm, gL, fL) = sarcomero(140, 30, titina=False)
    b.append(s1 + sub(70, 80, 'relajado', '#222', 10, 700))
    def llave(xa, xb, y, t):
        return f'<path d="M{xa},{y} v6 H{xb} v-6" fill="none" stroke="#333" stroke-width="1.2"/>' + sub((xa + xb) / 2, y + 18, t, '#333', 8.8, 700)
    b.append(llave(z1, xm - gL, 130, 'media I') + llave(xm - gL, xm + gL, 150, 'banda A') + llave(z1 + fL, z2 - fL, 130, 'zona H') + llave(xm + gL, z2, 130, 'media I'))
    s2, (y1, y2, ym, gL2, fL2) = sarcomero(190, 210, L=320, titina=False)
    # contraído: mismo grueso, Z más cerca: usar sarcomero con L=300 y solape para que fino llegue cerca del centro
    b.append(s2 + sub(70, 260, 'contraído', '#222', 10, 700))
    b.append(llave(ym - gL2, ym + gL2, 330, 'banda A (igual); zona H: desaparece') + llave(y1, ym - gL2, 310, 'I') + llave(ym + gL2, y2, 310, 'I'))
    b.append(sub(350, 376, 'Se acortan la banda I y la zona H; la banda A no cambia: los filamentos no se acortan, se deslizan.', ROJ, 9.2, 700))
    return SVG(700, 386, ''.join(b))


# ============================================================ diapositivas 24 y 25: energía
def fig_creatina():
    b = []
    b.append(caja(270, 8, 160, 30, 'MÚSCULO TRABAJANDO', '#f3d9e3', '#333', 9.5))
    b.append(caja(270, 292, 160, 30, 'MÚSCULO EN REPOSO', '#fde9c8', '#333', 9.5))
    b.append(caja(60, 150, 140, 34, 'fosfato de creatina', '#fbf3c8', '#333', 10))
    b.append(caja(500, 150, 140, 34, 'creatina', '#fbf3c8', '#333', 10))
    b.append(fl(200, 160, 496, 160, '#333', 1.6) + fl(500, 176, 204, 176, '#333', 1.6))
    b.append(f'<path d="M300,150 Q350,100 400,150" fill="none" stroke="#333" stroke-width="1.4"/>' + fl(392, 142, 400, 150))
    b.append(caja(270, 100, 50, 24, 'ADP', '#d9ecf7', '#333', 9.5) + caja(380, 100, 50, 24, 'ATP', '#d9f0dc', '#333', 9.5))
    b.append(f'<path d="M300,186 Q350,236 400,186" fill="none" stroke="#333" stroke-width="1.4"/>' + fl(308, 194, 300, 186))
    b.append(caja(270, 214, 50, 24, 'ADP', '#d9ecf7', '#333', 9.5) + caja(380, 214, 50, 24, 'ATP', '#d9f0dc', '#333', 9.5))
    b.append(caja(480, 230, 170, 34, 'metabolismo energético', '#e6f4ea', '#333', 9.5) + fl(480, 247, 434, 230))
    for i, t in enumerate(('bomba Na⁺/K⁺ ATPasa', 'puentes cruzados (miosina)', 'bomba de Ca²⁺ del retículo')):
        b.append(caja(480, 20 + i * 34, 190, 26, t, '#f3d9e3', '#333', 9))
        b.append(fl(430, 112, 476, 33 + i * 34))
    b.append(sub(130, 110, 'reserva: 20 mM', '#8a7a10', 9.5, 700) + sub(130, 122, 'de fosfato de creatina', '#8a7a10', 9, 400))
    b.append(sub(350, 200, 'creatina quinasa', '#444', 8.5, 400))
    return SVG(700, 330, ''.join(b))


def fig_vias():
    b = []
    b.append('<path d="M40,20 H640 A14,30 0 0 1 640,80 H40 A14,30 0 0 1 40,20 Z" fill="#fbe1e1" stroke="#c0392b" stroke-width="1.4"/>')
    b.append(sub(600, 44, 'CAPILAR', ROJ, 10, 700) + fl(250, 12, 330, 12, ROJ) + sub(240, 16, 'flujo sanguíneo', ROJ, 8.5, 400, 'end'))
    for x, t in ((80, 'O₂'), (150, 'ácidos grasos libres'), (270, 'glucosa')):
        b.append(sub(x, 56, t, '#333', 9, 700) + fl(x, 64, x if x != 270 else 200, 130))
    b.append(sub(380, 56, 'CO₂', '#333', 9, 700) + fl(200, 130, 380, 66))
    b.append('<ellipse cx="170" cy="150" rx="52" ry="22" fill="#f4c7a8" stroke="#9c4a2c"/>' + sub(170, 148, 'metabolismo', '#6b2a12', 9, 700) + sub(170, 160, 'aerobio', '#6b2a12', 9, 700))
    b.append(sub(170, 186, 'mitocondria', '#6b2a12', 8.5, 400) + fl(222, 140, 270, 130) + sub(280, 132, 'H₂O', '#333', 9, 700, 'start'))
    b.append(sub(460, 150, 'glucógeno', '#333', 9, 700) + fl(420, 150, 226, 150))
    b.append(fl(460, 158, 460, 230) + sub(470, 190, 'piruvato', '#333', 8.5, 400, 'start') + sub(470, 222, 'lactato', '#333', 8.5, 400, 'start') + fl(520, 218, 600, 86, '#888', 1.2, '4 3'))
    b.append(sub(460, 248, 'glucólisis anaerobia', '#333', 9, 700))
    b.append(fl(190, 176, 330, 280, '#333', 1.6) + sub(250, 250, '38 ATP', '#2f7d3e', 9.5, 700, 'end'))
    b.append(fl(450, 256, 352, 280, '#333', 1.6) + sub(410, 280, '2 ATP', ROJ, 9.5, 700, 'start'))
    b.append(sub(340, 296, 'ATP', '#222', 10, 700) + fl(340, 302, 340, 320) + sub(340, 334, 'fosforil creatina (20 mM)', '#222', 9, 700) + fl(340, 340, 340, 356) + sub(340, 370, 'ATP (4 mM)', '#222', 9, 700) + fl(340, 376, 340, 396) + sub(340, 410, 'trabajo muscular', '#222', 9, 700))
    b.append(sub(600, 330, 'CÉLULA MUSCULAR', '#555', 9.5, 700))
    return SVG(700, 420, ''.join(b))


# ============================================================ diapositiva 26: la palanca del bíceps
def fig_palanca():
    b = []
    # húmero vertical, antebrazo horizontal, codo como pivote
    b.append('<rect x="92" y="20" width="22" height="170" rx="10" fill="#f3ead6" stroke="#a89a78"/>')
    b.append('<rect x="100" y="184" width="420" height="20" rx="10" fill="#f3ead6" stroke="#a89a78"/>')
    b.append('<circle cx="104" cy="194" r="12" fill="#e0d2b0" stroke="#8a7a50"/>' + sub(104, 230, 'codo', '#555', 9, 700) + sub(104, 242, '(punto de giro)', '#555', 8.5))
    b.append('<path d="M120,40 Q170,110 150,186" fill="none" stroke="#c0565a" stroke-width="18" stroke-linecap="round" opacity=".85"/>' + sub(170, 90, 'bíceps', '#8a2a2a', 9.5, 700, 'start'))
    b.append('<circle cx="520" cy="166" r="22" fill="#9aa9b3" stroke="#56626a"/>' + sub(520, 170, '7 kg', '#fff', 9.5, 700))
    b.append(fl(520, 190, 520, 250, '#333', 2) + sub(530, 236, 'carga: 7 kg', '#333', 9, 700, 'start'))
    b.append(fl(150, 186, 150, 120, ROJ, 2.4) + sub(210, 160, 'fuerza del bíceps: 49 kg', ROJ, 9.5, 700, 'start'))
    b.append('<path d="M104,270 V262 M150,270 V262 M104,266 H150" stroke="#333"/>' + sub(127, 282, '4 cm', '#333', 9, 700))
    b.append('<path d="M104,296 V288 M520,296 V288 M104,292 H520" stroke="#333"/>' + sub(312, 308, '28 cm', '#333', 9, 700))
    b.append(sub(600, 60, 'Equilibrio de la palanca:', '#222', 9.5, 700, 'middle'))
    b.append(sub(600, 80, 'F · 4 cm = 7 kg · 28 cm', '#222', 9.5, 400, 'middle'))
    b.append(sub(600, 100, 'F = 7 kg · 7 = 49 kg', ROJ, 10, 700, 'middle'))
    return SVG(700, 318, ''.join(b))


# ============================================================ diapositivas 27 y 28: montaje y modelo de los componentes
def fig_montaje():
    b = []
    # montaje
    b.append('<rect x="30" y="220" width="60" height="40" fill="#eee" stroke="#555"/><rect x="56" y="30" width="8" height="200" fill="#999"/><rect x="56" y="30" width="80" height="8" fill="#999"/>')
    b.append('<path d="M120,40 C100,70 100,130 120,160 C140,130 140,70 120,40 Z" fill="#e8a7a7" stroke="#a9665a"/>')
    b.append('<rect x="110" y="160" width="20" height="16" fill="#555"/><rect x="60" y="172" width="80" height="6" fill="#999"/>')
    b.append(sub(120, 196, 'transductor de fuerza', '#333', 8.5, 700))
    b.append('<path d="M120,178 H220" stroke="#333" stroke-width="1.5"/><rect x="220" y="100" width="130" height="100" fill="#fff" stroke="#333"/>')
    b.append('<path d="M226,176 H250 V160 V176 H280 V150 V176 H310 V140 V176 H344" fill="none" stroke="#222" stroke-width="1.5"/>' + sub(285, 214, 'registro de la fuerza', '#333', 8.5, 700))
    b.append('<path d="M150,20 L124,90" stroke="#333"/>' + sub(150, 16, 'del estimulador', '#333', 8.5, 700, 'start'))
    b.append(sub(190, 280, 'Se fija la longitud del músculo, se mide la fuerza en reposo', '#444', 8.6) + sub(190, 292, '(pasiva) y al estimularlo (activa + pasiva = total).', '#444', 8.6))
    # modelo
    X = 430
    b.append(f'<line x1="{X}" y1="40" x2="{X+220}" y2="40" stroke="#333" stroke-width="2"/><line x1="{X}" y1="220" x2="{X+220}" y2="220" stroke="#333" stroke-width="2"/>')
    b.append(fl(X + 110, 40, X + 110, 10, '#333', 1.6))
    b.append(f'<line x1="{X+40}" y1="40" x2="{X+40}" y2="70" stroke="#333"/><rect x="{X+20}" y="70" width="40" height="110" rx="8" fill="#e8a7a7" stroke="#a9665a"/><line x1="{X+40}" y1="180" x2="{X+40}" y2="220" stroke="#333"/>')
    for k in range(6):
        b.append(f'<line x1="{X+26+k*6}" y1="76" x2="{X+26+k*6}" y2="174" stroke="#a9665a" stroke-width=".8"/>')
    b.append(f'<path d="M{X+180},40 V80 ' + ' '.join('q-14,8 0,16' for _ in range(6)) + f' V220" fill="none" stroke="#333" stroke-width="1.6"/>')
    b.append(f'<path d="M{X+110},220 V236 ' + ' '.join('q-14,8 0,14' for _ in range(4)) + f' V300" fill="none" stroke="#333" stroke-width="1.6"/>' + fl(X + 110, 290, X + 110, 306, '#333', 1.6))
    b.append(sub(X + 40, 196, 'componente', '#8a3d32', 8.5, 700) + sub(X + 40, 206, 'muscular', '#8a3d32', 8.5, 700))
    b.append(sub(X + 196, 110, 'componente elástico', '#333', 8.5, 700, 'start') + sub(X + 196, 122, 'en paralelo: cubiertas', '#333', 8.5, 400, 'start') + sub(X + 196, 134, 'conjuntivas (y titina)', '#333', 8.5, 400, 'start'))
    b.append(sub(X + 128, 262, 'componente elástico en serie:', '#333', 8.5, 700, 'start') + sub(X + 128, 274, 'tendón y otros elementos', '#333', 8.5, 400, 'start') + sub(X + 128, 286, 'de inserción', '#333', 8.5, 400, 'start'))
    return SVG(700, 310, ''.join(b))


# ============================================================ diapositiva 29: tensión pasiva, total y activa
def _pasiva(x):
    return 0 if x < 2 else 9 * ((x - 2) / 2.3) ** 2


def _activa(x):
    return max(0, 17.5 * math.exp(-((x - 3.3) / 1.15) ** 2) - 17.5 * math.exp(-((3.3) / 1.15) ** 2) * (1 - x / 5))


def fig_tensiones():
    g = Graf(80, 30, 520, 260, 0, 5, 0, 30)
    g.ejes('incremento de longitud muscular (cm)', 'tensión (kg)').ticks_x([0, 1, 2, 3, 4, 5]).ticks_y([0, 10, 20, 30])
    g.guia(x=3.3, y=30, color='#555', dash='2 3').texto(3.35, 28.5, 'longitud de reposo', 9.5, 'start', '#333')
    g.curva(_pasiva, 0, 4.3, color='#2b5a9c', w=2.2).texto(4.35, 9, 'tensión pasiva', 10, 'start', '#2b5a9c', 700)
    g.curva(lambda x: _pasiva(x) + _activa(x), 0, 4.8, color='#222', w=2.4).texto(4.82, 20.5, 'tensión total', 10, 'start', '#222', 700)
    g.curva(_activa, 2.1, 4.3, color=ROJ, w=2.2, dash='7 4').texto(4.3, 13, 'tensión activa', 10, 'start', ROJ, 700)
    g.texto(1.2, 24, 'activa = total − pasiva', 10.5, 'middle', ROJ, 700)
    return SVG(700, 330, g.svg())


# ============================================================ diapositivas 30 y 31: relación longitud-tensión
def _act_sarc(x):
    pts = [(1.27, 0), (1.67, 0.55), (2.0, 0.95), (2.25, 1.0), (2.45, 1.0), (3.65, 0)]
    if x <= pts[0][0] or x >= pts[-1][0]:
        return 0
    for (a, ya), (c, yc) in zip(pts, pts[1:]):
        if a <= x <= c:
            return ya + (yc - ya) * (x - a) / (c - a)


def fig_long_tension():
    b = []
    g = Graf(80, 30, 380, 250, 1, 4, 0, 1.6)
    g.ejes('longitud del sarcómero (µm)', 'tensión máxima').ticks_x([1, 2, 3, 4])
    g.raw(f'<rect x="{g.X(2.0):.0f}" y="{g.Y(1.6):.0f}" width="{g.X(2.45)-g.X(2.0):.0f}" height="{g.Y(0)-g.Y(1.6):.0f}" fill="#eef4ff"/>')
    g.texto(2.22, 1.5, 'rango de', 8.5, 'middle', AZ2, 700).texto(2.22, 1.42, 'trabajo', 8.5, 'middle', AZ2, 700)
    pas = lambda x: 0 if x < 2.2 else 1.5 * ((x - 2.2) / 1.5) ** 2.2
    g.curva(_act_sarc, 1.1, 3.8, color=ROJ, w=2.4, dash='7 4').texto(3.2, 0.5, 'activa', 10, 'start', ROJ, 700)
    g.curva(pas, 2.2, 3.7, color='#2b5a9c', w=2).texto(3.72, 1.45, 'pasiva', 10, 'start', '#2b5a9c', 700)
    g.curva(lambda x: _act_sarc(x) + pas(x), 1.3, 3.7, color='#222', w=2.2).texto(2.6, 1.22, 'total', 10, 'start', '#222', 700)
    pts = [(1.6, 'a'), (2.2, 'b'), (2.9, 'c'), (3.65, 'd')]
    for x, l in pts:
        g.puntos([(x, _act_sarc(x))], '#222', 3.5).texto(x, _act_sarc(x) + 0.08, l, 10, 'middle', '#222', 700)
    b.append(g.svg())
    # sarcómeros en cada punto
    Lg = 64  # grueso 1,6 µm -> 40 px por µm
    for k, (Ls, l) in enumerate(((1.6, 'a'), (2.2, 'b'), (2.9, 'c'), (3.65, 'd'))):
        y = 40 + k * 66
        L = Ls * 40
        x0 = 600 - L / 2
        xm = 600
        b.append(sub(500, y + 24, l, '#222', 11, 700))
        for yy in (y + 10, y + 34):
            b.append(_fino(x0, min(x0 + 40, xm + 30), yy - 5) + _fino(max(x0 + L - 40, xm - 30), x0 + L, yy - 5))
            b.append(_grueso(xm - 32, xm + 32, yy + 4))
        for zx in (x0, x0 + L):
            b.append(f'<line x1="{zx}" y1="{y}" x2="{zx}" y2="{y+46}" stroke="#333" stroke-width="2.4"/>')
    b.append(sub(350, 318, 'a: los finos se cruzan y chocan; b: solape óptimo; c: menos solape; d: sin solape', '#444', 8.8))
    return SVG(700, 326, ''.join(b))


def fig_long_tension_func():
    g = Graf(60, 30, 300, 200, 0, 10, 0, 1.1)
    g.ejes('longitud', 'tensión')
    g.curva(lambda x: math.exp(-((x - 5) / 1.6) ** 4), 1, 9, color='#222', w=2.2)
    for x in (3.9, 6.1):
        g.puntos([(x, math.exp(-((x - 5) / 1.6) ** 4))], ROJ, 3.5)
    g.texto(5, 1.06, 'músculo esquelético', 9.5, 'middle', '#222', 700)
    g.texto(5, 0.5, 'trabaja entre las dos', 9, 'middle', ROJ, 700).texto(5, 0.42, 'marcas rojas', 9, 'middle', ROJ, 700)
    b = [g.svg()]
    # brazo con inserción cerca del codo
    b.append('<rect x="440" y="160" width="230" height="14" rx="7" fill="#f3ead6" stroke="#a89a78"/><rect x="432" y="30" width="16" height="140" rx="8" fill="#f3ead6" stroke="#a89a78"/>')
    b.append('<path d="M446,50 Q490,110 470,162" fill="none" stroke="#c0565a" stroke-width="12" stroke-linecap="round" opacity=".85"/>')
    b.append('<path d="M446,50 L640,162" stroke="#aaa" stroke-dasharray="4 3"/>')
    b.append(sub(550, 200, 'inserción a 4 cm del codo: acortarse', '#333', 8.8, 700) + sub(550, 212, 'un poco mueve mucho el antebrazo', '#333', 8.8, 400))
    b.append(sub(560, 96, 'si se insertara lejos (gris),', '#777', 8.5, 400, 'start') + sub(560, 108, 'tendría que acortarse mucho más', '#777', 8.5, 400, 'start'))
    return SVG(700, 256, ''.join(b))


# ============================================================ diapositiva 32: velocidad-tensión y potencia-tensión
def _hill(F, F0=5.0, a=1.25, b=1.25):
    return max(0, b * (F0 - F) / (F + a))


def fig_vel_potencia():
    b = []
    g = Graf(60, 30, 250, 200, 0, 5.2, 0, 5.5)
    g.ejes('fuerza muscular (cargas crecientes)', 'velocidad de acortamiento').ticks_x([1, 2, 3, 4, 5]).ticks_y([1, 2, 3, 4, 5])
    g.curva(_hill, 0, 5, color='#222', w=2.2)
    for F, l in ((0, 'A'), (1, 'B'), (1.6, 'C'), (5, 'D')):
        g.puntos([(F, _hill(F))], '#222', 3.5).texto(F + 0.12, _hill(F) + 0.15, l, 10, 'start', '#222', 700)
    b.append(g.svg())
    h = Graf(400, 30, 250, 200, 0, 5.2, 0, 5.5)
    h.ejes('fuerza muscular', 'velocidad').ticks_x([1, 2, 3, 4, 5]).ticks_y([1, 2, 3, 4, 5])
    h.curva(_hill, 0, 5, color='#777', w=1.6, dash='5 4')
    pmax = max(F * _hill(F) for F in [i / 100 for i in range(501)])
    h.curva(lambda F: F * _hill(F) / pmax * 5, 0, 5, color=ROJ, w=2.4)
    Fm = max([i / 100 for i in range(501)], key=lambda F: F * _hill(F))
    h.guia(x=Fm, y=5, color=ROJ, dash='3 3')
    h.texto(Fm + 0.1, 5.15, 'potencia máxima', 9.5, 'start', ROJ, 700)
    h.texto(3.5, 1.2, 'fuerza-velocidad', 9, 'middle', '#777', 700)
    h.texto(Fm + 0.1, 0.35, f'≈ 30 % de la fuerza máxima', 8.5, 'start', ROJ, 400)
    # eje de potencia a la derecha
    h.raw(f'<line x1="{h.X(5.2)}" y1="{h.Y(0)}" x2="{h.X(5.2)}" y2="{h.Y(5.5)}" stroke="{ROJ}"/>')
    for v in (0, 0.2, 0.4, 0.6, 0.8, 1):
        h.raw(sub(h.X(5.2) + 6, h.Y(v * 5) + 3, f'{v:g}'.replace('.', ','), ROJ, 8.5, 400, 'start'))
    h.raw(sub(h.X(5.2) + 8, h.Y(5.5) - 8, 'potencia relativa', ROJ, 8.5, 700, 'end'))
    b.append(h.svg())
    return SVG(700, 270, ''.join(b))


# ============================================================ diapositivas 33-35: isométrica e isotónica
def fig_iso():
    b = []
    # isométrica
    g = Graf(60, 40, 250, 90, 0, 50, 0, 3.2)
    g.ejes('', 'fuerza').ticks_y([0, 1, 2, 3])
    g.curva(lambda t: 3 * math.exp(-((t - 20) / 8) ** 2) if t > 4 else 0, 0, 50, color='#222', w=2.2)
    g.texto(1, -0.55, '↑ estímulo', 8.5, 'start', '#333')
    b.append(g.svg())
    h = Graf(60, 170, 250, 70, 0, 50, 0, 1)
    h.ejes('tiempo (ms)', 'longitud').ticks_x([0, 10, 20, 30, 40, 50])
    h.curva(lambda t: 0.5, 0, 50, color='#222', w=2.2)
    h.texto(25, 0.7, 'la longitud no cambia', 9, 'middle', '#333', 700)
    b.append(h.svg() + sub(185, 18, 'CONTRACCIÓN ISOMÉTRICA', '#222', 10.5, 700))
    # isotónica
    X = 390
    t1, t2 = 0.15, 0.62
    def fuerza(t):
        if t < 0.03: return 0
        if t < t1: return 1.2 * (t - 0.03) / (t1 - 0.03)
        if t < t2: return 1.2
        if t < 0.98: return 1.2 * (1 - (t - t2) / (0.98 - t2)) ** 1.4
        return 0
    g = Graf(X, 40, 280, 90, 0, 1, 0, 3.2)
    g.ejes('', 'fuerza').ticks_y([0, 1, 2, 3])
    g.curva(lambda t: 2.6 * math.exp(-((t - 0.35) / 0.2) ** 2) if t > 0.05 else 0, 0.05, 1, color='#a33', w=1.4, dash='2 3')
    g.curva(fuerza, 0, 1, color='#222', w=2.2)
    for t in (t1, 0.35, t2, 0.98):
        g.raw(f'<line x1="{g.X(t):.0f}" y1="30" x2="{g.X(t):.0f}" y2="250" stroke="#c0392b" stroke-dasharray="2 3"/>')
    g.texto(0.38, 3.0, 'si fuera isométrica (puntos)', 8.2, 'middle', '#a33')
    g.texto(0.38, 1.45, 'fuerza constante (= la carga)', 8.5, 'middle', '#222', 700)
    b.append(g.svg())
    h = Graf(X, 170, 280, 70, 0, 1, 0, 1)
    h.ejes('tiempo (s)', 'acortamiento').ticks_x([0, 0.5, 1])
    def lon(t):
        if t < t1 or t > t2: return 0.1
        u = (t - t1) / (t2 - t1)
        return 0.1 + 0.8 * math.sin(math.pi * u)
    h.curva(lon, 0, 1, color='#222', w=2.2)
    b.append(h.svg())
    b.append(sub(X + 20, 284, 'aumento', '#333', 8, 700) + sub(X + 20, 294, 'isométrico', '#333', 8, 700))
    b.append(sub(X + 110, 284, 'acortamiento y relajación', '#333', 8, 700) + sub(X + 110, 294, 'isotónicos', '#333', 8, 700))
    b.append(sub(X + 238, 284, 'relajación', '#333', 8, 700) + sub(X + 238, 294, 'isométrica', '#333', 8, 700))
    b.append(sub(X + 140, 18, 'CONTRACCIÓN ISOTÓNICA', '#222', 10.5, 700))
    return SVG(700, 304, ''.join(b))


def fig_elasticos():
    b = []
    for k, (t1, t2, comp_s, comp_m) in enumerate((('1. músculo en reposo', '', 0, 0),
                                                  ('2. isométrica: el músculo no se acorta;', 'los sarcómeros sí, y estiran los elásticos', 1, 0),
                                                  ('3. isotónica: los sarcómeros siguen acortándose', 'y, ya estirados los elásticos, el músculo entero se acorta', 1, 1))):
        x = 100 + k * 230
        top = 30 + comp_m * 30
        bot = 230 - comp_m * 30
        b.append(f'<rect x="{x-22}" y="{top}" width="44" height="{bot-top}" fill="#f4c4c4" stroke="#a9665a"/>')
        # elástico arriba y abajo
        for (ya, yb) in ((top, top + 30 + comp_s * 10), (bot - 30 - comp_s * 10, bot)):
            n = 4
            d = f'M{x},{ya} ' + ' '.join(f'l{8 if i%2==0 else -8},{(yb-ya)/n}' for i in range(n))
            b.append(f'<path d="{d}" fill="none" stroke="#1d6d8c" stroke-width="2"/>')
        ys, ye = top + 30 + comp_s * 10, bot - 30 - comp_s * 10
        for i in range(4):
            yy = ys + (ye - ys) * i / 3
            b.append(f'<line x1="{x-22}" y1="{yy:.0f}" x2="{x+22}" y2="{yy:.0f}" stroke="#333" stroke-width="2"/>')
        b.append(sub(x, 256, t1, '#222', 8.6, 700) + sub(x, 268, t2, '#444', 8.6))
    b.append('<line x1="40" y1="30" x2="40" y2="230" stroke="#333"/>' + sub(30, 130, 'longitud del músculo', '#333', 8.5, 700, 'middle').replace('<text', '<text transform="rotate(-90 30 130)"'))
    b.append(sub(560, 18, 'azul: elemento elástico en serie; líneas negras: límites de los sarcómeros', '#444', 8.5, 400))
    return SVG(700, 280, ''.join(b))


# ============================================================ diapositiva 37: sumación y tétanos
def fig_tetanos():
    b = []
    def twitch(t, t0):
        if t < t0: return 0
        u = t - t0
        return u / 0.25 * math.exp(1 - u / 0.25) if u < 3 else 0
    filas = (('sacudidas aisladas', [0.1, 2.0], 1.0), ('sumación de dos sacudidas', [0.1, 0.55], 1.0), ('tétanos', [0.1 + i * 0.13 for i in range(12)], None))
    for k, (t, st, _) in enumerate(filas):
        y = 20 + k * 100
        g = Graf(160, y, 480, 70, 0, 3.5, 0, 2.8)
        g.ejes('tiempo', 'fuerza')
        if k < 2:
            g.curva(lambda x, st=st: sum(twitch(x, s) for s in st) * (0.9 if k == 0 else 0.95), 0, 3.5, color='#222', w=2)
        else:
            g.curva(lambda x: 2.5 / (1 + math.exp(-(x - 0.8) / 0.18)) if x > 0.1 else 0, 0, 2.6, color='#222', w=2)
        for s in st:
            g.raw(f'<text x="{g.X(s):.0f}" y="{y+86}" font-size="8" text-anchor="middle" fill="#333">S</text>')
        b.append(g.svg() + sub(80, y + 40, t, '#222', 9.5, 700))
    b.append(sub(400, 318, 'S: cada estímulo. Con estímulos muy seguidos la fuerza sube hasta una meseta (tétanos) y ya no aumenta más.', '#444', 8.8))
    return SVG(700, 326, ''.join(b))


# ============================================================ diapositiva 39: plasticidad
def fig_plasticidad():
    b = []
    def nervio(x, y, col, rapido):
        s = f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+70}" stroke="{col}" stroke-width="3"/>'
        xs = [x - 30 + i * 6 for i in range(12)]
        pat = [0, 1, 2, 6, 7, 8] if rapido else [0, 1, 2, 3, 4, 7, 8, 9, 10, 11]
        s += ''.join(f'<line x1="{xs[i]}" y1="{y-26}" x2="{xs[i]}" y2="{y-12}" stroke="#333"/>' for i in pat if i < 12)
        return s
    def musculo(x, y, rojo):
        return f'<ellipse cx="{x}" cy="{y}" rx="18" ry="50" fill="{"#e58a8a" if rojo else "#f4f0ea"}" stroke="#777"/>'
    b.append(nervio(120, 50, '#333', True) + musculo(120, 170, False) + sub(120, 234, 'músculo rápido (blanco)', '#333', 8.8, 700))
    b.append(nervio(260, 50, ROJ, False) + musculo(260, 170, True) + sub(260, 234, 'músculo lento (rojo)', ROJ, 8.8, 700))
    b.append(sub(120, 16, 'nervio «rápido»: ráfagas cortas', '#333', 8.5, 700) + sub(260, 16, 'nervio «lento»: ráfagas largas', ROJ, 8.5, 700))
    b.append(fl(330, 140, 380, 140, '#333', 2) + sub(355, 128, 'se cortan y se', '#333', 8.5, 700) + sub(355, 160, 'intercambian', '#333', 8.5, 700))
    b.append(f'<path d="M460,50 C460,90 560,90 560,120" fill="none" stroke="{ROJ}" stroke-width="3"/><path d="M600,50 C600,90 460,90 460,120" fill="none" stroke="#333" stroke-width="3"/>')
    b.append(musculo(460, 170, True) + musculo(600, 170, False).replace('600', '560', 1))
    b.append(musculo(600, 170, False) if False else '')
    b.append(sub(460, 234, 'el rápido, con nervio lento,', ROJ, 8.5, 700) + sub(460, 246, 'se vuelve lento', ROJ, 8.5, 700))
    b.append(sub(590, 234, 'el lento, con nervio rápido,', '#333', 8.5, 700) + sub(590, 246, 'se vuelve rápido', '#333', 8.5, 700))
    return SVG(700, 256, ''.join(b))


# ============================================================ diapositivas 40 y 42: unidad motora y tamaño
def fig_unidad_motora():
    b = []
    b.append('<ellipse cx="350" cy="70" rx="110" ry="55" fill="#f3ead6" stroke="#a89a78"/>' + '<path d="M320,40 Q350,70 320,100 M380,40 Q350,70 380,100" fill="none" stroke="#c9b48a" stroke-width="10" opacity=".7"/>')
    b.append(sub(350, 12, 'médula espinal (asta ventral)', '#555', 9, 700))
    # motoneurona grande (izquierda) y pequeña (derecha)
    b.append('<circle cx="315" cy="88" r="11" fill="#c0565a"/><circle cx="388" cy="88" r="6" fill="#2b5a9c"/>')
    b.append('<path d="M315,88 C250,130 180,160 150,200" fill="none" stroke="#c0565a" stroke-width="4"/>')
    b.append('<path d="M388,88 C450,130 520,160 550,200" fill="none" stroke="#2b5a9c" stroke-width="2"/>')
    for i in range(10):
        x = 60 + i * 20
        b.append(f'<rect x="{x}" y="230" width="14" height="80" rx="6" fill="{"#e58a8a" if i % 1 == 0 else "#eee"}" stroke="#a9665a"/>')
        b.append(f'<path d="M150,200 L{x+7},230" stroke="#c0565a" stroke-width="1.5"/>')
    for i in range(10):
        x = 490 + i * 18
        col = '#9cc0e6' if i in (2, 5, 8) else '#f4f0ea'
        b.append(f'<rect x="{x}" y="230" width="12" height="80" rx="5" fill="{col}" stroke="#7a8fa6"/>')
        if i in (2, 5, 8):
            b.append(f'<path d="M550,200 L{x+6},230" stroke="#2b5a9c" stroke-width="1.2"/>')
    b.append(sub(160, 330, 'UNIDAD MOTORA GRANDE', '#8a2a2a', 9.5, 700) + sub(160, 343, 'una motoneurona grande para muchas fibras', '#444', 8.6))
    b.append(sub(575, 330, 'UNIDAD MOTORA PEQUEÑA', AZ2, 9.5, 700) + sub(575, 343, 'una motoneurona pequeña para pocas fibras', '#444', 8.6))
    return SVG(700, 352, ''.join(b))


def fig_tamano():
    b = []
    for k, (t, r, sube) in enumerate((('motoneurona pequeña', 14, True), ('motoneurona grande', 30, False))):
        x = 120 + k * 300
        b.append(f'<circle cx="{x}" cy="80" r="{r}" fill="{"#e8a07a" if k == 0 else "#f3e3c8"}" stroke="#8a5a3a"/>')
        b.append(f'<line x1="{x}" y1="{80+r}" x2="{x}" y2="150" stroke="#8a5a3a" stroke-width="{2 if k == 0 else 4}"/>')
        b.append(sub(x, 80 - r - 10, t, '#222', 9.5, 700))
        b.append(sub(x, 170, 'R de entrada alta' if k == 0 else 'R de entrada baja', '#444', 8.8, 700))
        g = Graf(x + 50, 40, 150, 100, 0, 10, -75, 20)
        g.guia(y=-55, x=10, color='#c0392b', dash='3 3').texto(10, -52, 'umbral', 8, 'end', ROJ)
        if sube:
            g.curva(lambda t: -70 if t < 2 else (-70 + 18 * (1 - math.exp(-(t - 2) / 0.5)) if t < 3 else -52 + 70 * math.exp(-((t - 3.6) / 0.4) ** 2) - (10 * math.exp(-(t - 4) / 2) if t > 4 else 0)), 0, 10, color='#222', w=1.8, n=400)
            g.texto(6.5, 5, 'potencial de acción', 8.5, 'start', '#222', 700)
        else:
            g.curva(lambda t: -70 if t < 2 else -70 + 7 * (1 - math.exp(-(t - 2) / 0.5)) * math.exp(-(t - 2) / 5), 0, 10, color='#222', w=1.8)
            g.texto(5, -25, 'PPSE que no llega', 8.5, 'middle', '#222', 700).texto(5, -35, 'al umbral', 8.5, 'middle', '#222', 700)
        b.append(g.svg())
    b.append(sub(350, 196, 'La misma corriente sináptica (I) da un PPSE mayor en la motoneurona pequeña (V = I · R): se recluta antes.', '#444', 8.8))
    return SVG(700, 206, ''.join(b))


# ============================================================ diapositiva 43: tipos de unidades motoras (Burke)
def fig_tipos_um():
    b = []
    cols = (('Lenta (S)', 2, 13, 'lenta'), ('Rápida resistente a la fatiga (FR)', 10, 20, 'fr'), ('Rápida fatigable (FF)', 50, 25, 'ff'))
    fills = ('#cdb6e0', '#f2b8c6', '#f8c3b0')
    for k, ((t, gtw, pps, tipo), fc) in enumerate(zip(cols, fills)):
        x = 50 + k * 220
        b.append(sub(x + 95, 16, t, '#222', 9.5, 700))
        # sacudida
        dur = {'lenta': 0.9, 'fr': 0.45, 'ff': 0.3}[tipo]
        g = Graf(x, 30, 190, 60, 0, 2, 0, 1.1)
        pts = [(u, (u - 0.1) / (dur * .4) * math.exp(1 - (u - 0.1) / (dur * .4)) if u > 0.1 else 0) for u in [i / 100 for i in range(201)]]
        g.raw(poli([(g.X(u), g.Y(v)) for u, v in pts], '#222', 1.6))
        g.raw(f'<path d="M{g.X(0)},{g.Y(0)} ' + ' '.join(f'L{g.X(u):.1f},{g.Y(v):.1f}' for u, v in pts) + f' L{g.X(2)},{g.Y(0)} Z" fill="{fc}" opacity=".7"/>')
        b.append(g.svg() + sub(x - 4, 60, f'{gtw} g', '#333', 8.5, 700, 'end'))
        # tétanos no fusionado
        g = Graf(x, 110, 190, 60, 0, 2, 0, 1.3)
        def tet(u):
            if u < 0.1 or u > 1.7: return 0
            base = 1 - math.exp(-(u - 0.1) / (0.15 if tipo != 'lenta' else 0.4))
            return base * (1 + 0.08 * math.sin((u - 0.1) * pps * 2 * math.pi / 2))
        g.raw(poli([(g.X(u), g.Y(tet(u))) for u in [i / 200 for i in range(401)]], '#222', 1.4))
        b.append(g.svg() + sub(x + 95, 164, f'{pps} estímulos por segundo', '#333', 8.2))
        # fatigabilidad
        g = Graf(x, 190, 190, 70, 0, 7, 0, 1.1)
        for i in range(60):
            u = i * 0.11
            h = {'lenta': 1.0, 'fr': 1.0 - 0.02 * u, 'ff': 0.1 + 0.9 * math.exp(-u / 0.5)}[tipo]
            b.append(f'<line x1="{g.X(u):.1f}" y1="{g.Y(0):.1f}" x2="{g.X(u):.1f}" y2="{g.Y(h):.1f}" stroke="#5a2a2a" stroke-width="1.2"/>')
        b.append(g.ejes('min', '').svg())
    b.append(sub(10, 60, 'A', '#222', 10, 700, 'start') + sub(10, 140, 'B', '#222', 10, 700, 'start') + sub(10, 226, 'C', '#222', 10, 700, 'start'))
    b.append(sub(350, 290, 'A: una sacudida (fuerza frente al tiempo). B: tétanos no fusionado. C: fatiga con estímulos repetidos durante minutos.', '#444', 8.6))
    return SVG(700, 300, ''.join(b))


# ============================================================ diapositiva 44: reclutamiento (Walmsley)
def fig_walmsley():
    g = Graf(90, 20, 480, 260, 0, 100, 0, 100)
    g.raw(f'<rect x="{g.X(0):.0f}" y="{g.Y(5):.0f}" width="{g.X(100)-g.X(0):.0f}" height="{g.Y(0)-g.Y(5):.0f}" fill="#d9b8e6" opacity=".8"/>')
    g.raw(f'<rect x="{g.X(25):.0f}" y="{g.Y(25):.0f}" width="{g.X(100)-g.X(25):.0f}" height="{g.Y(5)-g.Y(25):.0f}" fill="#f7d58a" opacity=".8"/>')
    g.raw(f'<rect x="{g.X(50):.0f}" y="{g.Y(100):.0f}" width="{g.X(100)-g.X(50):.0f}" height="{g.Y(25)-g.Y(100):.0f}" fill="#a9c2ec" opacity=".8"/>')
    g.ejes('% de motoneuronas reclutadas', '% de la fuerza máxima').ticks_x([0, 25, 50, 75, 100]).ticks_y([0, 20, 40, 60, 80, 100])
    g.raw(poli([(g.X(0), g.Y(0)), (g.X(25), g.Y(5)), (g.X(50), g.Y(25)), (g.X(100), g.Y(100))], '#111', 2.6))
    g.texto(10, 8, 'lentas', 10, 'middle', '#5a2a86', 700)
    g.texto(36, 34, 'rápidas resistentes', 10, 'middle', '#8a5a10', 700).texto(36, 28, 'a la fatiga', 10, 'middle', '#8a5a10', 700)
    g.texto(62, 85, 'rápidas fatigables', 10, 'middle', '#1d4a8c', 700)
    for y, t in ((1, 'de pie'), (8, 'andar'), (20, 'correr'), (45, 'galope'), (85, 'salto')):
        g.texto(102, y, t, 9.5, 'start', '#222', 700)
    return SVG(700, 320, g.svg())
