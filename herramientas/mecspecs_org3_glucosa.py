"""Ciclación de la D-glucosa (hemiacetal cíclico, diap. 30-31) dibujada en el plano con cuñas/rayitas y R/S.
Las cuñas y rayitas las elige RDKit (estereo.py) para que cada centro tenga la configuración correcta.
python mecspecs_org3_glucosa.py -> img/org3_*.svg + PNG en organica/apuntes/bloque3_carbonilo/mecanismos/"""
import math, os, sys
from mec import Scene, png
import estereo

H = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(H, 'img')
PNG = os.path.join(os.path.dirname(H), 'organica', 'apuntes', 'bloque3_carbonilo', 'mecanismos')

# configuraciones de referencia (comprobadas con RDKit a partir de los nombres IUPAC)
OPEN = {'C2': 'R', 'C3': 'S', 'C4': 'R', 'C5': 'R'}
ALFA = {'C1': 'S', 'C2': 'R', 'C3': 'S', 'C4': 'S', 'C5': 'R'}
BETA = {'C1': 'R', 'C2': 'R', 'C3': 'S', 'C4': 'S', 'C5': 'R'}
B = 40  # longitud de enlace


def pol(x, y, ang, r=B):
    t = math.radians(ang)
    return x + r * math.cos(t), y + r * math.sin(t)


# ---------------- geometrías ----------------
def ring_geom(cx, cy, closed=True):
    """anillo en el plano: C1 a la derecha, C2 abajo-dcha, C3 abajo-izq, C4 izquierda, C5 arriba-izq, O5 arriba-dcha"""
    P = {}
    for name, a in (('C1', 0), ('C2', 60), ('C3', 120), ('C4', 180), ('C5', 240), ('O5', 300)):
        P[name] = pol(cx, cy, a)
    P['O1'] = pol(*P['C1'], 0)
    P['O2'] = pol(*P['C2'], 60)
    P['O3'] = pol(*P['C3'], 120)
    P['O4'] = pol(*P['C4'], 180)
    P['C6'] = pol(*P['C5'], 240)
    P['O6'] = pol(*P['C6'], 270)
    atoms = [(n, n[0], *P[n]) for n in ('C1', 'C2', 'C3', 'C4', 'C5', 'C6', 'O1', 'O2', 'O3', 'O4', 'O5', 'O6')]
    bonds = [('C1', 'C2', 1), ('C2', 'C3', 1), ('C3', 'C4', 1), ('C4', 'C5', 1), ('C5', 'O5', 1),
             ('C5', 'C6', 1), ('C6', 'O6', 1), ('C2', 'O2', 1), ('C3', 'O3', 1), ('C4', 'O4', 1)]
    bonds += [('C1', 'O5', 1), ('C1', 'O1', 1)] if closed else [('C1', 'O1', 2)]
    return P, atoms, bonds


def zig_geom(x0, y0):
    """cadena abierta en zigzag: C1 (CHO) a la izquierda"""
    P = {}
    for i in range(1, 7):
        P[f'C{i}'] = (x0 + 44 * (i - 1), y0 + (0 if i % 2 else 25))
    P['O1'] = pol(*P['C1'], -120)
    for i in (2, 4):
        P[f'O{i}'] = (P[f'C{i}'][0], P[f'C{i}'][1] + B)
    for i in (3, 5):
        P[f'O{i}'] = (P[f'C{i}'][0], P[f'C{i}'][1] - B)
    P['O6'] = (P['C6'][0] + 44, P['C6'][1] - 25)
    atoms = [(n, n[0], *P[n]) for n in ('C1', 'C2', 'C3', 'C4', 'C5', 'C6', 'O1', 'O2', 'O3', 'O4', 'O5', 'O6')]
    bonds = [(f'C{i}', f'C{i + 1}', 1) for i in range(1, 6)] + [('C1', 'O1', 2)] + \
            [(f'C{i}', f'O{i}', 1) for i in (2, 3, 4, 5)] + [('C6', 'O6', 1)]
    return P, atoms, bonds


SHOW = {'C1': 'O1', 'C2': 'O2', 'C3': 'O3', 'C4': 'O4', 'C5': 'C6'}
SHOW_OPEN = {'C2': 'O2', 'C3': 'O3', 'C4': 'O4', 'C5': 'O5'}


def check(atoms, bonds, W, show, target):
    dirs = {(c, show[c]): (1 if w == 'wedge' else 6) for c, w in W.items()}
    got = estereo.cip(atoms, bonds, dirs)
    assert got == target, (got, target)


# ---------------- dibujo ----------------
def rs_label(s, x, y, t):
    s.text(x, y, t, '#7a1fa2', 14, bold=True)


def num(s, x, y, n):
    s.text(x, y, str(n), '#888888', 11)


def draw_ring(s, p, cx, cy, kind, target=None):
    """kind: 'abierta' (forma en C, sin enlace C1–O5), 'inter' (O1⁻ / O5⁺–H), 'alfa', 'beta'"""
    closed = kind != 'abierta'
    P, atoms, bonds = ring_geom(cx, cy, closed)
    if kind in ('alfa', 'beta'):
        W = estereo.wedges(atoms, bonds, target, SHOW); check(atoms, bonds, W, SHOW, target)
    else:   # C2..C5: misma disposición espacial que en el producto
        Pa, aa, ba = ring_geom(cx, cy, False)
        W = estereo.wedges(aa, ba, OPEN, {c: SHOW[c] for c in OPEN}); check(aa, ba, W, {c: SHOW[c] for c in OPEN}, OPEN)
    A = lambda n: p + n
    # átomos
    for n in ('C1', 'C2', 'C3', 'C4', 'C5', 'C6'):
        s.atom(A(n), *P[n], '')
    o5col = 'b'
    if kind == 'abierta':
        s.atom(A('O5'), *P['O5'], 'O', col=o5col, lp='ne se')
        s.atom(A('H5'), *pol(*P['O5'], 270, 32), 'H', col=o5col); s.bond(A('O5'), A('H5'), col=o5col)
        s.atom(A('O1'), *P['O1'], 'O', lp='n s')
        s.atom(A('H1'), *pol(*P['C1'], 300, 34), 'H'); s.bond(A('C1'), A('H1'))
        s.bond(A('C1'), A('O1'), 2)
    elif kind == 'inter':
        s.atom(A('O5'), *P['O5'], 'O', col=o5col, lp='nw')
        s.atom(A('H5'), *pol(*P['O5'], 285, 36), 'H', col=o5col); s.bond(A('O5'), A('H5'), col=o5col)
        s.charge(A('O5'), '+', 0, 24)
        s.atom(A('O1'), *P['O1'], 'O', lp='n e s'); s.charge(A('O1'), '-', -45, 27)
        s.bond(A('C1'), A('O1')); s.bond(A('C1'), A('O5'), col=o5col)
    else:
        s.atom(A('O5'), *P['O5'], 'O', col=o5col, lp='n e')
        s.atom(A('O1'), *P['O1'], 'O', lp='n s')
        s.atom(A('H1'), P['O1'][0] + 22, P['O1'][1], 'H', col='b')
        s.bond(A('C1'), A('O5'), col=o5col)
        s.bond(A('C1'), A('O1'), style=W['C1'])
    s.atom(A('O2'), *P['O2'], 'OH', align='l')
    s.atom(A('O3'), *P['O3'], 'HO', align='r')
    s.atom(A('O4'), *P['O4'], 'HO', align='r')
    s.atom(A('O6'), *P['O6'], 'OH', align='l')
    for a, b in (('C1', 'C2'), ('C2', 'C3'), ('C3', 'C4'), ('C4', 'C5'), ('C6', 'O6')):
        s.bond(A(a), A(b))
    s.bond(A('C5'), A('O5'), col=o5col)
    for c in ('C2', 'C3', 'C4'):
        s.bond(A(c), A(SHOW[c]), style=W[c])
    s.bond(A('C5'), A('C6'), style=W['C5'])
    # números y R/S (R/S hacia dentro del anillo)
    for i, (n, a) in enumerate((('C1', 0), ('C2', 60), ('C3', 120), ('C4', 180), ('C5', 240)), 1):
        x, y = P[n]
        num(s, *pol(x, y, a + 90 if i != 1 else a - 90, 12), i)
        lab = (target or {}).get(n)
        if lab:
            rs_label(s, *pol(cx, cy, a, 26), lab)
    num(s, *pol(*P['C6'], 330, 13), 6)
    return P


def draw_zig(s, p, x0, y0):
    P, atoms, bonds = zig_geom(x0, y0)
    W = estereo.wedges(atoms, bonds, OPEN, SHOW_OPEN); check(atoms, bonds, W, SHOW_OPEN, OPEN)
    A = lambda n: p + n
    for i in range(1, 7):
        s.atom(A(f'C{i}'), *P[f'C{i}'], '')
    s.atom(A('O1'), *P['O1'], 'O', lp='w n')
    s.atom(A('H1'), P['C1'][0] - 30, P['C1'][1] + 14, 'H'); s.bond(A('C1'), A('H1'))
    s.bond(A('C1'), A('O1'), 2)
    for i in (2, 4):
        s.atom(A(f'O{i}'), *P[f'O{i}'], 'OH', align='l')
    s.atom(A('O3'), *P['O3'], 'OH', align='l')
    s.atom(A('O5'), *P['O5'], 'OH', align='l', col='b')
    s.atom(A('O6'), *P['O6'], 'OH', align='l')
    for i in range(1, 6):
        s.bond(A(f'C{i}'), A(f'C{i + 1}'))
    s.bond(A('C6'), A('O6'))
    for c in ('C2', 'C3', 'C4', 'C5'):
        s.bond(A(c), A(SHOW_OPEN[c]), style=W[c], col='b' if c == 'C5' else 'k')
    for i in range(1, 7):
        x, y = P[f'C{i}']
        num(s, x, y + (14 if i % 2 else -14) if i in (1, 6) else y + (-14 if i in (2, 4) else 14), i)
        lab = OPEN.get(f'C{i}')
        if lab:
            rs_label(s, x + 13, y + (-17 if i in (2, 4) else 17), lab)
    return P, W


F = {}


def fig(f):
    F[f.__name__] = f
    return f


@fig
def org3_glucosa_ciclacion():
    s = Scene()
    # fila 1: zigzag -> forma en C (con las flechas)
    y = 90
    draw_zig(s, 'z', 70, y)
    s.text(180, y + 95, 'D-glucosa, cadena abierta (zigzag)', 'k', 13, italic=True)
    s.fwd(370, 440, y, top='la doblo', bottom='(misma molécula)')
    cx = 600
    P = draw_ring(s, 'a', cx, y + 10, 'abierta', OPEN)
    s.arrow(('lp', 'aO5', 'se', 17), ('pt', P['C1'][0] - 3, P['C1'][1] - 9), bend=-0.6)
    s.arrow(('b', 'aC1', 'aO1', 0.45), ('pt', P['O1'][0] - 5, P['O1'][1] + 13), bend=-1.1)
    s.text(cx, y + 110, 'el O del C5 (azul) ataca al C1', 'b', 13, italic=True)
    s.eq(735, 805, y + 10, bottom='ataque nucleófilo')
    # fila 2: intermedio -> Int. prot. -> alfa y beta
    y2 = 330
    s.eq(20, 80, y2)
    draw_ring(s, 'i', 215, y2, 'inter')
    s.text(215, y2 + 105, 'C1 aún sin decidir: α o β', 'b', 13, italic=True)
    s.eq(350, 415, y2, bottom='Int. prot.')
    draw_ring(s, 'al', 545, y2, 'alfa', ALFA)
    s.text(545, y2 + 100, 'α-D-glucopiranosa', 'k', 14, bold=True)
    s.text(545, y2 + 120, 'C1 = S (OH del C1 detrás)', '#7a1fa2', 13)
    s.text(684, y2, '+', 'k')
    draw_ring(s, 'be', 830, y2, 'beta', BETA)
    s.text(830, y2 + 100, 'β-D-glucopiranosa', 'k', 14, bold=True)
    s.text(830, y2 + 120, 'C1 = R (OH del C1 delante)', '#7a1fa2', 13)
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
