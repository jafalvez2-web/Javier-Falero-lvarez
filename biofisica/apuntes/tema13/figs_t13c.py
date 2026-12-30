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
