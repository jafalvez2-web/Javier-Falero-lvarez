"""Figuras añadidas en la revisión del Tema 13."""
import sys, math
sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/herramientas')
from dibujos3d import *
from graficas import Graf

def SVG(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{defs()}{body}</svg>'

AZ, NAR, ROJ, VER = '#1d4a8c', '#b5650d', '#9c2a1c', '#2b7a2a'

def fig_desinactivacion():
    """Canales de Ca2+ tipo T disponibles según el voltaje del que se parte."""
    b = []
    g = Graf(70, 30, 420, 220, -100, -50, 0, 100)
    disp = lambda v: 100 / (1 + math.exp((v + 70) / 2.5))
    # ejes
    g.raw(linea(g.X(-100), g.Y(0), g.X(-50), g.Y(0), '#333', 1.2))
    g.raw(linea(g.X(-100), g.Y(0), g.X(-100), g.Y(100), '#333', 1.2))
    for v in (-100, -90, -80, -70, -60, -50):
        g.raw(linea(g.X(v), g.Y(0), g.X(v), g.Y(0) + 4, '#333', 1))
        g.texto(v, 0, f'−{-v}', 9, 'middle', '#333', dy=16)
    for p in (0, 50, 100):
        g.texto(-100, p, f'{p} %', 9, 'end', '#333', dx=-6, dy=3)
    g.curva(disp, n=300, color=NAR, w=2.6)
    for v, col, t in ((-75, VER, '−75 mV: casi todos disponibles'), (-65, ROJ, '−65 mV: casi todos inactivados')):
        y = disp(v)
        g.raw(linea(g.X(v), g.Y(0), g.X(v), g.Y(y), col, 1.2, dash='4 3'))
        g.raw(f'<circle cx="{g.X(v):.1f}" cy="{g.Y(y):.1f}" r="5" fill="{col}"/>')
    b.append(g.svg())
    b.append(rotulo(280, 290, 'Voltaje del que parte la neurona (mV)', 10.5, 'middle', '#222', 700))
    b.append(f'<text x="22" y="140" font-size="10.5" font-weight="700" fill="#222" transform="rotate(-90 22 140)" text-anchor="middle">Canales de Ca²⁺ tipo T disponibles</text>')
    b.append(rotulo(505, 70, '−75 mV:', 10.5, 'start', VER, 700))
    b.append(rotulo(505, 85, 'casi todos disponibles.', 9.8, 'start', '#333'))
    b.append(rotulo(505, 99, 'Un estímulo los abre: entra', 9.8, 'start', '#333'))
    b.append(rotulo(505, 113, 'Ca²⁺ y sale una ráfaga.', 9.8, 'start', '#333'))
    b.append(rotulo(505, 175, '−65 mV:', 10.5, 'start', ROJ, 700))
    b.append(rotulo(505, 190, 'casi todos inactivados.', 9.8, 'start', '#333'))
    b.append(rotulo(505, 204, 'No hacen nada: salen', 9.8, 'start', '#333'))
    b.append(rotulo(505, 218, 'potenciales de acción sueltos.', 9.8, 'start', '#333'))
    return SVG(680, 300, ''.join(b))


def fig_tres_cables():
    """Médula, músculo con el huso dentro y los tres «cables»: alfa, gamma (salen) e Ia (entra)."""
    b = []
    # médula
    b.append('<rect x="30" y="40" width="150" height="230" rx="18" fill="#f3ece2" stroke="#b9a58a" stroke-width="1.5"/>')
    b.append(rotulo(105, 62, 'MÉDULA', 12, 'middle', '#5a4630', 700))
    b.append(rotulo(105, 78, '(decide)', 9.5, 'middle', '#5a4630'))
    for y, c, t in ((120, '#9c2a1c', 'motoneurona α'), (185, '#1d4a8c', 'motoneurona γ')):
        b.append(f'<circle cx="150" cy="{y}" r="11" fill="{c}"/>')
        b.append(rotulo(132, y + 4, t, 9.5, 'end', c, 700))
    # músculo (grande) y huso dentro
    b.append('<defs><linearGradient id="musc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3b3a6"/><stop offset=".45" stop-color="#d0574a"/><stop offset="1" stop-color="#7d2018"/></linearGradient></defs>')
    b.append('<rect x="330" y="110" width="300" height="110" fill="url(#musc)"/>')
    b.append('<ellipse cx="630" cy="165" rx="18" ry="55" fill="url(#musc)" stroke="#7d2018"/>')
    b.append('<ellipse cx="330" cy="165" rx="18" ry="55" fill="#e98b7e" stroke="#7d2018"/>')
    for yy in (128, 146, 184, 204):
        b.append(f'<line x1="335" y1="{yy}" x2="625" y2="{yy}" stroke="#f6c9c0" stroke-opacity=".5" stroke-width="1"/>')
    b.append(rotulo(600, 100, 'MÚSCULO', 11, 'middle', '#9c2a1c', 700))
    b.append('<ellipse cx="480" cy="190" rx="105" ry="16" fill="#f7e27a" stroke="#a68a12" stroke-width="1.2"/>')
    b.append('<ellipse cx="480" cy="190" rx="28" ry="11" fill="#fff6c2" stroke="#a68a12" stroke-width="1"/>')
    b.append(rotulo(480, 194, 'sensor', 8.5, 'middle', '#6b5a08', 700))
    b.append(rotulo(345, 248, 'HUSO (sensor, dentro del músculo)', 10, 'start', '#6b5a08', 700))
    # alfa
    b.append(flecha([(161, 120), (260, 120), (360, 135)], 4, '#9c2a1c'))
    b.append(rotulo(255, 112, 'α: «contrae el músculo»', 9.5, 'middle', '#9c2a1c', 700))
    # gamma a los dos extremos del huso
    b.append(flecha([(161, 185), (300, 262), (395, 200)], 3, '#1d4a8c'))
    b.append(flecha([(300, 262), (566, 266), (566, 202)], 3, '#1d4a8c'))
    b.append(rotulo(250, 286, 'γ: «tensa los extremos del huso»', 9.5, 'middle', '#1d4a8c', 700))
    # Ia vuelve
    b.append(flecha([(480, 179), (480, 118)], 3, '#2b7a2a'))
    b.append(flecha([(480, 110), (480, 30), (130, 30), (95, 44)], 3, '#2b7a2a'))
    b.append(rotulo(300, 22, 'Ia: «el músculo se está estirando» (información que VUELVE a la médula)', 9.5, 'middle', '#2b7a2a', 700))
    b.append(rotulo(340, 310, 'α y γ son órdenes que SALEN de la médula; Ia es información que ENTRA en ella.', 10, 'middle', '#333', 700))
    return SVG(680, 318, ''.join(b))


def _huso_panel(y, x1, x2, ext, tit, sub, ia, colcen='#f7e27a', notacen='', medcen='centro normal'):
    """Un huso entre dos «clavos» (x1, x2). ext = longitud de cada extremo contráctil."""
    b = [rotulo(20, y - 56, tit, 11.5, 'start', '#222', 700), rotulo(20, y - 41, sub, 9.8, 'start', '#444')]
    # clavos = puntos donde el huso se ancla al músculo
    for x in (x1, x2):
        b.append(f'<rect x="{x-7}" y="{y-26}" width="14" height="52" rx="3" fill="#8a8f96"/>')
    b.append(f'<line x1="{x1}" y1="{y+34}" x2="{x2}" y2="{y+34}" stroke="#9c2a1c" stroke-width="1.4"/>')
    b.append(f'<line x1="{x1}" y1="{y+29}" x2="{x1}" y2="{y+39}" stroke="#9c2a1c" stroke-width="1.4"/><line x1="{x2}" y1="{y+29}" x2="{x2}" y2="{y+39}" stroke="#9c2a1c" stroke-width="1.4"/>')
    b.append(rotulo((x1 + x2) / 2, y + 50, f'longitud del músculo (y del huso entero)', 9, 'middle', '#9c2a1c'))
    a, c1, c2 = x1 + 7, x1 + 7 + ext, x2 - 7 - ext
    # extremos contráctiles (azules, con rayas)
    for xa, xb in ((a, c1), (c2, x2 - 7)):
        b.append(f'<rect x="{xa}" y="{y-11}" width="{xb-xa}" height="22" rx="5" fill="#6c9be0" stroke="#1d4a8c"/>')
        for k in range(int(xa) + 6, int(xb) - 3, 7):
            b.append(f'<line x1="{k}" y1="{y-9}" x2="{k}" y2="{y+9}" stroke="#1d4a8c" stroke-width=".8"/>')
    # centro = sensor (amarillo)
    b.append(f'<rect x="{c1}" y="{y-9}" width="{c2-c1}" height="18" rx="9" fill="{colcen}" stroke="#a68a12" stroke-width="1.2"/>')
    b.append(rotulo((c1 + c2) / 2, y + 4, 'sensor' + notacen, 9.5, 'middle', '#6b5a08', 700))
    # medida del centro
    b.append(f'<line x1="{c1}" y1="{y-18}" x2="{c2}" y2="{y-18}" stroke="#6b5a08" stroke-width="1"/>')
    b.append(rotulo((c1 + c2) / 2, y - 22, medcen, 8.8, 'middle', '#6b5a08', 700))
    # Ia
    b.append(rotulo(560, y - 12, 'fibra Ia', 9.5, 'start', '#2b7a2a', 700))
    for i in range(ia):
        xx = 560 + i * (100 / max(ia, 1))
        b.append(f'<line x1="{xx:.1f}" y1="{y-2}" x2="{xx:.1f}" y2="{y+14}" stroke="#2b7a2a" stroke-width="1.6"/>')
    b.append(f'<line x1="560" y1="{y+14}" x2="665" y2="{y+14}" stroke="#2b7a2a" stroke-width=".8"/>')
    return ''.join(b)

def fig_huso_maleta():
    b = []
    b.append(rotulo(340, 18, 'El huso: dos extremos que se contraen (azul, los mueve la γ) y un centro que es el sensor (amarillo)', 10.2, 'middle', '#222', 700))
    b.append(_huso_panel(115, 60, 500, 90, 'A. Antes de levantar la maleta', 'Músculo relajado. El centro mide lo normal: la Ia dispara a su ritmo.', 5))
    b.append(_huso_panel(260, 100, 460, 50, 'B. La maleta pesa lo que creías', 'α acorta el músculo (los clavos se acercan) y γ acorta los extremos lo mismo: el centro no cambia.', 5, medcen='centro igual que en A'))
    b.append(_huso_panel(405, 60, 500, 50, 'C. La maleta pesa MÁS de lo que creías', 'El músculo NO se acorta (los clavos siguen igual de lejos), pero γ sí acorta los extremos: el centro se ESTIRA.', 14, '#ffd24a', ' ¡estirado!', 'centro más largo que en A'))
    b.append(rotulo(340, 478, 'En C la longitud total no cambia: si los trozos azules se acortan, el amarillo tiene que alargarse.', 9.8, 'middle', '#333', 700))
    b.append(rotulo(340, 493, 'La Ia dispara mucho más, y la médula manda más fuerza por la motoneurona α.', 9.8, 'middle', '#333', 700))
    return SVG(680, 502, ''.join(b))


MUSC_DEF = ('<defs><linearGradient id="musc2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3b3a6"/>'
            '<stop offset=".45" stop-color="#d0574a"/><stop offset="1" stop-color="#7d2018"/></linearGradient>'
            '<linearGradient id="hueso" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#cfc8b8"/><stop offset=".5" stop-color="#f7f2e6"/><stop offset="1" stop-color="#b9b09c"/></linearGradient></defs>')

def _unidad(xL, xR, yc, h, ext, estirado=False, etiquetas=False):
    """Músculo entre dos tendones (xL..xR) con el huso dentro. Devuelve (svg, puntos de anclaje útiles)."""
    b = []
    tend = 26
    mL, mR = xL + tend, xR - tend
    # tendones
    for xa, xb in ((xL, mL), (mR, xR)):
        b.append(f'<path d="M{xa},{yc-10} L{xb},{yc-h/2+8} L{xb},{yc+h/2-8} L{xa},{yc+10} Z" fill="#f1ece0" stroke="#b9ae96"/>')
    # vientre muscular
    b.append(f'<rect x="{mL}" y="{yc-h/2}" width="{mR-mL}" height="{h}" rx="{h/2}" fill="url(#musc2)" stroke="#7d2018"/>')
    for k in (-0.32, -0.16, 0.16, 0.32):
        b.append(f'<line x1="{mL+h*0.4}" y1="{yc+k*h}" x2="{mR-h*0.4}" y2="{yc+k*h}" stroke="#f6c9c0" stroke-opacity=".55"/>')
    # huso (cápsula) dentro del músculo
    hx1, hx2 = mL + 30, mR - 30
    b.append(f'<rect x="{hx1-4}" y="{yc-15}" width="{hx2-hx1+8}" height="30" rx="15" fill="#fff8e8" fill-opacity=".55" stroke="#a68a12" stroke-dasharray="3 2"/>')
    c1, c2 = hx1 + ext, hx2 - ext
    for xa, xb in ((hx1, c1), (c2, hx2)):
        b.append(f'<rect x="{xa}" y="{yc-8}" width="{xb-xa}" height="16" rx="4" fill="#6c9be0" stroke="#1d4a8c"/>')
        for k in range(int(xa) + 5, int(xb) - 2, 6):
            b.append(f'<line x1="{k}" y1="{yc-6}" x2="{k}" y2="{yc+6}" stroke="#1d4a8c" stroke-width=".7"/>')
    col = '#ffd24a' if estirado else '#f7e27a'
    b.append(f'<rect x="{c1}" y="{yc-6}" width="{c2-c1}" height="12" rx="6" fill="{col}" stroke="#a68a12"/>')
    # terminación de la Ia enrollada en el centro
    cx = (c1 + c2) / 2
    n = 7 if not estirado else 9
    w = min(70, (c2 - c1) * 0.6)
    d = ' '.join(f'{"M" if i == 0 else "L"}{cx - w/2 + i*w/(n*2):.1f},{yc + (7 if i % 2 else -7)}' for i in range(n * 2 + 1))
    b.append(f'<path d="{d}" fill="none" stroke="#2b7a2a" stroke-width="2"/>')
    return ''.join(b), dict(mL=mL, mR=mR, top=yc - h / 2, c1=c1, c2=c2, hx1=hx1, hx2=hx2, cx=cx)

def fig_reflejo_completo():
    b = [MUSC_DEF]
    b.append(rotulo(340, 18, 'Todo junto: la médula, las tres neuronas, el músculo y el huso con su sensor', 11, 'middle', '#222', 700))
    # médula
    b.append('<path d="M20,50 Q20,36 34,36 H150 Q164,36 164,50 V270 Q164,284 150,284 H34 Q20,284 20,270 Z" fill="#f3ece2" stroke="#b9a58a" stroke-width="1.4"/>')
    b.append(rotulo(92, 56, 'MÉDULA', 11.5, 'middle', '#5a4630', 700))
    ax, ay, gx, gy = 120, 140, 120, 230
    b.append(f'<circle cx="{ax}" cy="{ay}" r="13" fill="#9c2a1c"/>' + rotulo(ax - 18, ay + 4, 'motoneurona α', 9.5, 'end', '#9c2a1c', 700))
    b.append(f'<circle cx="{gx}" cy="{gy}" r="10" fill="#1d4a8c"/>' + rotulo(gx - 16, gy + 4, 'motoneurona γ', 9.5, 'end', '#1d4a8c', 700))
    # unidad grande
    u, P = _unidad(250, 650, 185, 120, 70)
    b.append(u)
    # huesos
    b.append('<rect x="232" y="150" width="20" height="70" rx="8" fill="url(#hueso)" stroke="#a49a82"/>')
    b.append('<rect x="648" y="150" width="20" height="70" rx="8" fill="url(#hueso)" stroke="#a49a82"/>')
    # alfa -> fibras de fuerza
    b.append(flecha([(ax + 13, ay), (300, 100), (380, 100), (400, P['top'] + 8)], 3.2, '#9c2a1c'))
    b.append(f'<path d="M390,{P["top"]+2} l-14,14 M400,{P["top"]+4} l0,16 M410,{P["top"]+2} l14,14" stroke="#9c2a1c" stroke-width="2" fill="none"/>')
    # gamma -> extremos del huso
    ym = 300
    b.append(flecha([(gx + 10, gy), (200, ym), (P['hx1'] + 25, ym), (P['hx1'] + 25, 196)], 2.4, '#1d4a8c'))
    b.append(flecha([(P['hx1'] + 25, ym), (P['hx2'] - 25, ym), (P['hx2'] - 25, 196)], 2.4, '#1d4a8c'))
    # Ia: del centro del huso a la médula, termina sobre la alfa
    b.append(flecha([(P['cx'], 176), (P['cx'], 70), (180, 70), (ax + 6, ay - 15)], 2.6, '#2b7a2a'))
    b.append(f'<circle cx="{ax+4}" cy="{ay-16}" r="3.5" fill="#2b7a2a"/>')
    def num(x, y, n, tx, ty):
        return (linea(x, y, tx, ty, '#444', .8) + f'<circle cx="{tx}" cy="{ty}" r="8" fill="#fff" stroke="#333"/>'
                + rotulo(tx, ty + 3.5, str(n), 9.5, 'middle', '#222', 700))
    b.append(rotulo(P['cx'], 62, 'fibra Ia (información: «me estiro»)', 9.5, 'middle', '#2b7a2a', 700))
    b.append(rotulo(330, 94, 'α: «contrae las fibras de fuerza»', 9.5, 'middle', '#9c2a1c', 700))
    b.append(rotulo(430, 318, 'γ: «contrae los extremos del huso»', 9.5, 'middle', '#1d4a8c', 700))
    b.append(num(262, 172, 1, 240, 120))
    b.append(num(658, 160, 2, 662, 120))
    b.append(num(600, 140, 3, 615, 110))
    b.append(num(P['hx2'] - 4, 200, 4, 612, 270))
    b.append(num(P['hx1'] + 20, 192, 5, 300, 270))
    b.append(num(P['cx'] + 45, 188, 6, 520, 270))
    b.append(num(P['cx'] - 10, 180, 7, 470, 150))
    b.append(rotulo(92, 300, 'la Ia hace sinapsis', 8.5, 'middle', '#2b7a2a'))
    b.append(rotulo(92, 312, 'sobre la α (la excita)', 8.5, 'middle', '#2b7a2a'))
    ley = [(1, 'tendón', '#7a6e55'), (2, 'hueso', '#7a6e55'), (3, 'músculo: fibras de fuerza (extrafusales)', '#9c2a1c'),
           (4, 'huso muscular (dentro del músculo)', '#a68a12'), (5, 'extremos del huso: se contraen (los mueve la γ)', '#1d4a8c'),
           (6, 'centro del huso = el sensor', '#6b5a08'), (7, 'terminación de la fibra Ia, enrollada en el sensor', '#2b7a2a')]
    for i, (n, t, c) in enumerate(ley):
        x = 30 if i < 4 else 360
        y = 345 + (i if i < 4 else i - 4) * 16
        b.append(f'<circle cx="{x+8}" cy="{y-3}" r="7" fill="#fff" stroke="#333"/>' + rotulo(x + 8, y + 0.5, str(n), 8.5, 'middle', '#222', 700))
        b.append(rotulo(x + 21, y + 1, t, 9.3, 'start', c, 700))
    # paneles pequeños B y C
    for i, (tit, xL, xR, ext, est, ia, sub) in enumerate((
            ('Maleta que pesa lo previsto', 50, 300, 38, False, 5, 'el músculo se acorta y el huso también: el sensor no cambia'),
            ('Maleta que pesa MÁS', 360, 670, 26, True, 13, 'el músculo no se acorta, pero los extremos sí: el sensor se estira'))):
        y0 = 445
        b.append(rotulo((xL + xR) / 2, y0 - 22, tit, 10.5, 'middle', '#222', 700))
        u2, P2 = _unidad(xL, xR, y0 + 22, 64, ext, est)
        b.append(u2)
        b.append(rotulo((xL + xR) / 2, y0 + 74, sub, 8.8, 'middle', '#444'))
        b.append(rotulo(xL + 10, y0 + 100, 'fibra Ia:', 9, 'start', '#2b7a2a', 700))
        for k in range(ia):
            xx = xL + 62 + k * (150 / ia)
            b.append(f'<line x1="{xx:.1f}" y1="{y0+90}" x2="{xx:.1f}" y2="{y0+104}" stroke="#2b7a2a" stroke-width="1.5"/>')
        b.append(f'<line x1="{xL+60}" y1="{y0+104}" x2="{xL+220}" y2="{y0+104}" stroke="#2b7a2a" stroke-width=".8"/>')
    b.append(rotulo(175, 562, 'músculo acortado', 9, 'middle', '#9c2a1c', 700))
    b.append(rotulo(515, 562, 'músculo sin acortar (el peso no le deja)', 9, 'middle', '#9c2a1c', 700))
    return SVG(680, 572, ''.join(b))
