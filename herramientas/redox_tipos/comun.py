"""Piezas comunes para las fichas visuales de redox (formato móvil: 560 px de ancho, letra grande)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lab2 import *

W = 560
COL = {'ox': ('#fde8d7', '#d35400', '#7a2e00'),     # oxidante (coge e⁻)
       'red': ('#e3f1fd', '#2f6fb3', '#123e6b'),    # reductor (da e⁻)
       'prod': ('#efe9fb', '#7209b9', '#3c1a63'),
       'esp': ('#e1f5ee', '#1d9e75', '#085041'),
       'gris': ('#f1efe8', '#888780', '#444441')}


def chip(x, y, t, rol='gris', size=13):
    f, s, tc = COL[rol]
    w = 16 + 7.8 * len(t) * size / 13
    return (f"<rect x='{x-w/2}' y='{y-14}' width='{w}' height='28' rx='14' fill='{f}' stroke='{s}' stroke-width='1.6'/>"
            + texto(x, y + 5, t, size, 'bold', tc))


def elec(x, y, r=9):
    return (f"<circle cx='{x}' cy='{y}' r='{r}' fill='#ffd84d' stroke='#b38f00'/>" + texto(x, y + 4, 'e⁻', 10, 'bold', '#5c4700'))


def flecha_e(x1, y1, x2, y2, curva=25, con_e=True):
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2 - curva
    s = f"<path d='M{x1} {y1} Q{mx} {my} {x2} {y2}' fill='none' stroke='#d4a400' stroke-width='2.4' stroke-dasharray='6 3' marker-end='url(#pte)'/>"
    return s + (elec(mx, my + curva / 2) if con_e else '')


def titulo(y, n, t, sub=None):
    o = (f"<rect x='0' y='{y}' width='{W}' height='46' fill='#7209b9'/>"
         f"<circle cx='30' cy='{y+23}' r='15' fill='white'/>" + texto(30, y + 29, str(n), 16, 'bold', '#7209b9')
         + texto(56, y + 30, t, 17, 'bold', 'white', 'start'))
    if sub:
        o += texto(W / 2, y + 70, sub, 13, 'normal', '#444')
    return o


def momento(y, n, t):
    return (f"<rect x='14' y='{y}' width='{W-28}' height='34' rx='8' fill='#f2e8fb'/>"
            + texto(28, y + 23, f'Momento {n} · {t}', 15, 'bold', '#7209b9', 'start'))


def parrafo(x, y, lineas, size=13.5, color='#222', anchor='start', bold_first=False, lh=None):
    lh = lh or size + 6
    return ''.join(texto(x, y + i * lh, l, size, 'bold' if (bold_first and i == 0) else 'normal', color, anchor) for i, l in enumerate(lineas))


def caja2(x, y, w, lineas, color='#7209b9', fondo='#f6effb', size=14):
    h = 18 + len(lineas) * (size + 7)
    o = f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='10' fill='{fondo}' stroke='{color}' stroke-width='2'/>"
    for i, l in enumerate(lineas):
        o += texto(x + w / 2, y + 26 + i * (size + 7), l, size, 'bold' if i == 0 else 'normal', color if i == 0 else '#1d1d1d')
    return o, h


def doc(h, cuerpo):
    s = svg(W, h, cuerpo)
    return s.replace('</defs>', "<marker id='pte' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='7' markerHeight='7' orient='auto'><path d='M0 0 L10 5 L0 10 z' fill='#d4a400'/></marker></defs>")
