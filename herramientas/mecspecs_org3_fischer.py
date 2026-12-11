"""Ciclación de la D-glucosa en PROYECCIÓN DE FISCHER (como la diap. 31), con R/S en cada carbono.
R/S comprobado con RDKit (en Fischer las horizontales van hacia delante: se marca el H horizontal como cuña).
python mecspecs_org3_fischer.py"""
import os, sys
from mec import Scene, COL, png
import estereo

H_ = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(H_, 'img')
PNG = os.path.join(os.path.dirname(H_), 'organica', 'apuntes', 'bloque3_carbonilo', 'mecanismos')
OPEN = {'C2': 'R', 'C3': 'S', 'C4': 'R', 'C5': 'R'}
ALFA = {'C1': 'S', 'C2': 'R', 'C3': 'S', 'C4': 'S', 'C5': 'R'}
BETA = {'C1': 'R', 'C2': 'R', 'C3': 'S', 'C4': 'S', 'C5': 'R'}
DY, DX = 58, 50
# D-glucosa: lado del OH en C2..C5 (R = derecha, L = izquierda)
SIDE = {2: 'R', 3: 'L', 4: 'R', 5: 'R'}
PURPLE = '#7a1fa2'


def verify(form, x, y0, target):
    """comprueba con RDKit que el Fischer dibujado da exactamente target"""
    at, bo, dirs = [], [], {}
    Cy = {i: y0 + (i - 1) * DY for i in range(1, 7)}
    for i in range(1, 7):
        at.append((f'C{i}', 'C', x, Cy[i]))
    for i in range(1, 6):
        bo.append((f'C{i}', f'C{i + 1}', 1))
    at.append(('O6', 'O', x, Cy[6] + DY)); bo.append(('C6', 'O6', 1))
    for i in (2, 3, 4, 5):
        ox = x + DX if SIDE[i] == 'R' else x - DX
        hx = x - DX if SIDE[i] == 'R' else x + DX
        at += [(f'O{i}', 'O', ox, Cy[i]), (f'H{i}', 'H', hx, Cy[i])]
        bo += [(f'C{i}', f'O{i}', 1), (f'C{i}', f'H{i}', 1)]
        dirs[(f'C{i}', f'H{i}')] = 1
    if form == 'open':
        at.append(('O1', 'O', x, Cy[1] - DY)); bo.append(('C1', 'O1', 2))
    else:
        ox1 = x + DX if form == 'alfa' else x - DX
        hx1 = x - DX if form == 'alfa' else x + DX
        at += [('O1', 'O', ox1, Cy[1]), ('H1', 'H', hx1, Cy[1])]
        bo += [('C1', 'O1', 1), ('C1', 'H1', 1)]
        dirs[('C1', 'H1')] = 1
        # el O del C5 hace de "vertical hacia arriba" del C1 y de "derecha" del C5 (mismo orden angular)
        at = [a if a[0] != 'O5' else ('O5', 'O', x + 3 * DX, Cy[1] - 3 * DY) for a in at]
        bo.append(('C1', 'O5', 1))
    got = estereo.cip(at, bo, dirs)
    assert got == target, (form, got, target)


def cross(s, p, x, y, left, right, lcol='k', rcol='k', n=None, rs=None):
    """un carbono de Fischer: izquierda–C–derecha"""
    s.atom(p, x, y, 'C')
    if left:
        s.atom(p + 'l', x - DX, y, left, col=lcol, align='r' if left != 'H' else 'c'); s.bond(p + 'l', p, col=lcol)
    if right:
        s.atom(p + 'r', x + DX, y, right, col=rcol, align='l' if right != 'H' else 'c'); s.bond(p, p + 'r', col=rcol)
    if n:
        s.text(x - 13, y - 21, str(n), '#888888', 12)
    if rs:
        s.text(x + 16, y - 22, rs, PURPLE, 15, bold=True)


def fischer_open(s, p, x, y0, arrows=False):
    verify('open', x, y0, OPEN)
    Cy = {i: y0 + (i - 1) * DY for i in range(1, 7)}
    # C1: aldehído
    s.atom(p + 'C1', x, Cy[1], 'C')
    s.atom(p + 'H1', x - 34, Cy[1] - 34, 'H'); s.bond(p + 'C1', p + 'H1')
    s.atom(p + 'O1', x + 36, Cy[1] - 36, 'O', lp='n e'); s.bond(p + 'C1', p + 'O1', 2)
    s.text(x - 34, Cy[1] + 6, '1', '#888888', 12)
    for i in (2, 3, 4):
        L, R = ('H', 'OH') if SIDE[i] == 'R' else ('HO', 'H')
        cross(s, p + f'C{i}', x, Cy[i], L, R, n=i, rs=OPEN[f'C{i}'])
    # C5: el O (azul) es el que va a atacar
    cross(s, p + 'C5', x, Cy[5], 'H', None, n=5, rs=OPEN['C5'])
    s.atom(p + 'O5', x + DX, Cy[5], 'O', col='b', lp='n s'); s.bond(p + 'C5', p + 'O5', col='b')
    s.atom(p + 'H5', x + DX + 36, Cy[5], 'H', col='b'); s.bond(p + 'O5', p + 'H5', col='b')
    s.atom(p + 'C6', x, Cy[6], 'CH₂OH'); s.bond(p + 'C5', p + 'C6')
    s.text(x - 30, Cy[6] - 18, '6', '#888888', 12)
    for i in range(1, 5):
        s.bond(p + f'C{i}', p + f'C{i + 1}')
    if arrows:
        # como la diapositiva: el O del C=O coge el H de H–A; el O del C5 ataca al C1; :B quita el H del O5
        s.atom(p + 'HA', x + 120, Cy[1] - 36, 'H'); s.atom(p + 'A', x + 160, Cy[1] - 36, 'A')
        s.bond(p + 'HA', p + 'A')
        s.arrow(('lp', p + 'O1', 'e', 17), p + 'HA', bend=0.35)
        s.arrow(('b', p + 'HA', p + 'A', 0.5), ('pt', x + 164, Cy[1] - 56), bend=0.9)
        s.arrow(('b', p + 'C1', p + 'O1', 0.4), ('pt', x + 26, Cy[1] - 44), bend=1.1)
        s.arrow(('lp', p + 'O5', 'n', 17), ('pt', x + 11, Cy[1] + 12), bend=-0.42)
        s.atom(p + 'B', x + DX + 110, Cy[5] - 6, 'B', lp='w')
        s.arrow(('lp', p + 'B', 'w', 16), p + 'H5', bend=0.4)
        s.arrow(('b', p + 'O5', p + 'H5', 0.55), ('pt', x + DX + 2, Cy[5] + 22), bend=0.7)
    return Cy


def fischer_ring(s, p, x, y0, form):
    target = ALFA if form == 'alfa' else BETA
    verify(form, x, y0, target)
    Cy = {i: y0 + (i - 1) * DY for i in range(1, 7)}
    # C1 (anomérico): el H del OH viene del O5 -> azul
    if form == 'alfa':
        cross(s, p + 'C1', x, Cy[1], 'H', None, n=1, rs=target['C1'])
        s.atom(p + 'O1', x + DX, Cy[1], 'O', lp='n s'); s.atom(p + 'O1h', x + DX + 22, Cy[1], 'H', col='b')
        s.bond(p + 'C1', p + 'O1')
    else:
        cross(s, p + 'C1', x, Cy[1], None, 'H', n=1, rs=target['C1'])
        s.atom(p + 'O1', x - DX, Cy[1], 'O', lp='n s'); s.atom(p + 'O1h', x - DX - 22, Cy[1], 'H', col='b')
        s.bond(p + 'O1', p + 'C1')
    for i in (2, 3, 4):
        L, R = ('H', 'OH') if SIDE[i] == 'R' else ('HO', 'H')
        cross(s, p + f'C{i}', x, Cy[i], L, R, n=i, rs=target[f'C{i}'])
    cross(s, p + 'C5', x, Cy[5], 'H', None, n=5, rs=target['C5'])
    s.atom(p + 'O5', x + DX, Cy[5], 'O', col='b', lp='n s'); s.bond(p + 'C5', p + 'O5', col='b')
    s.atom(p + 'C6', x, Cy[6], 'CH₂OH'); s.bond(p + 'C5', p + 'C6')
    s.text(x - 30, Cy[6] - 18, '6', '#888888', 12)
    for i in range(1, 5):
        s.bond(p + f'C{i}', p + f'C{i + 1}')
    # enlace nuevo C1–O5: la curva de la diapositiva (azul)
    x1, y1 = x + 2, Cy[1] - 13
    x2, y2 = x + DX + 12, Cy[5] - 6
    c = COL['b']
    s.items.append((1, f'<path d="M{x1},{y1} C{x1 + 10},{y1 - 55} {x + 150},{y1 - 40} {x + 150},{(y1 + y2) / 2} '
                       f'S{x2 + 50},{y2} {x2},{y2}" fill="none" stroke="{c}" stroke-width="1.8"/>'))
    s.pts += [(x + 155, y1 - 45), (x1, y1 - 45)]
    return Cy


F = {}


def fig(f):
    F[f.__name__] = f
    return f


@fig
def org3_glucosa_fischer():
    s = Scene()
    y0 = 110
    xa, xo, xb = 130, 560, 1000
    fischer_ring(s, 'a', xa, y0, 'alfa')
    s.text(xa + 20, y0 + 6 * DY + 10, 'α-D-glucopiranosa', 'k', 15, bold=True)
    s.text(xa + 20, y0 + 6 * DY + 32, 'OH del C1 a la DERECHA → C1 = S', PURPLE, 13)
    s.eq(330, 410, y0 + 2.5 * DY, top='ataca por', bottom='una cara')
    fischer_open(s, 'o', xo, y0, arrows=True)
    s.text(xo + 20, y0 + 6 * DY + 10, 'D-glucosa, cadena abierta', 'k', 15, bold=True)
    s.text(xo + 20, y0 + 6 * DY + 32, '(< 0,01 %)', 'k', 13)
    s.eq(780, 860, y0 + 2.5 * DY, top='ataca por', bottom='la otra cara')
    fischer_ring(s, 'b', xb, y0, 'beta')
    s.text(xb + 20, y0 + 6 * DY + 10, 'β-D-glucopiranosa', 'k', 15, bold=True)
    s.text(xb + 20, y0 + 6 * DY + 32, 'OH del C1 a la IZQUIERDA → C1 = R', PURPLE, 13)
    s.text(xo + 260, y0 - 60, 'H₂O = H–A  y  :B', 'k', 14, anchor='start')
    return s


def build(names=None):
    os.makedirs(IMG, exist_ok=True); os.makedirs(PNG, exist_ok=True)
    for n, f in F.items():
        if names and n not in names:
            continue
        sv = os.path.join(IMG, n + '.svg')
        open(sv, 'w', encoding='utf-8').write(f().svg())
        png(sv, os.path.join(PNG, n + '.png'))
        print('ok', n)


if __name__ == '__main__':
    build(sys.argv[1:])
