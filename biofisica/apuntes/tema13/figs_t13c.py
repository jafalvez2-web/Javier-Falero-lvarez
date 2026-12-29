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
