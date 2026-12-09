"""Mecanismos del Bloque 1 (SNAc). python mecspecs_org1.py -> img/org1_*.svg + PNG en organica/apuntes/bloque1_SNAc/mecanismos/"""
import os, sys
from mec import Scene

H = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(H, 'img')
PNG = os.path.join(os.path.dirname(H), 'organica', 'apuntes', 'bloque1_SNAc', 'mecanismos')
F = {}


def fig(f):
    F[f.__name__] = f
    return f


def acyl(s, p, x, y, Z, zcol='k', R='R', zlp='', Ocol='k', olp='w e'):
    s.atom(p + 'R', x - 52, y, R, align='r')
    s.atom(p + 'C', x, y, 'C')
    s.atom(p + 'O', x, y - 54, 'O', col=Ocol, lp=olp)
    s.atom(p + 'Z', x + 52, y, Z, col=zcol, lp=zlp, align='l')
    s.bond(p + 'R', p + 'C'); s.bond(p + 'C', p + 'O', 2); s.bond(p + 'C', p + 'Z')


def tetra(s, p, x, y, Z, Nu, zcol='k', nucol='b', R='R', zlp='', nulp=''):
    s.atom(p + 'R', x - 52, y, R, align='r')
    s.atom(p + 'C', x, y, 'C')
    s.atom(p + 'O', x, y - 54, 'O', lp='w n e')
    s.charge(p + 'O', '-', -40, 31)
    s.atom(p + 'Z', x + 52, y, Z, col=zcol, lp=zlp, align='l')
    s.atom(p + 'N', x, y + 54, Nu, col=nucol, lp=nulp)
    s.bond(p + 'R', p + 'C'); s.bond(p + 'C', p + 'O'); s.bond(p + 'C', p + 'Z'); s.bond(p + 'C', p + 'N', col=nucol)


def pi_up(s, p):
    """ataque: los electrones del enlace pi C=O suben al O (sale del centro del doble enlace, llega al O)"""
    O = s.atoms[p + 'O']
    s.arrow(('b', p + 'C', p + 'O', 0.45, ), ('pt', O['x'] - 9, O['y'] + 9), bend=1.25)


def pair_back(s, p, x, y):
    """eliminación: un par del O- baja a reformar el C=O (sale del par, llega al centro del enlace C–O)
    y los electrones del enlace C–Z se van al Z (salen del centro del enlace, llegan al Z)"""
    s.arrow(('lp', p + 'O', 'w', 18), ('b', p + 'O', p + 'C', 0.55), bend=-0.9)
    Z = s.atoms[p + 'Z']
    zx = Z['x'] - (12 if Z['align'] == 'c' and len(Z['label']) > 1 else 7)
    s.arrow(('b', p + 'C', p + 'Z', 0.45), ('pt', zx, Z['y'] + 12), bend=-1.1)


@fig
def org1_eq_general():
    s = Scene(); y = 100
    carbonyl(s, 'a', 100, y, 'R'); s.atom('aZ', 152, y, 'Z', align='l'); s.bond('aC', 'aZ')
    s.plus(200, y)
    s.atom('nu', 250, y, 'Nu', col='b', lp='w', align='l'); s.charge('nu', '-', -25, 36)
    s.eq(310, 380, y)
    carbonyl(s, 'p', 470, y, 'R'); s.atom('pZ', 522, y, 'Nu', col='b', align='l'); s.bond('pC', 'pZ', col='b')
    s.plus(590, y)
    s.atom('z', 640, y, 'Z', lp='w'); s.charge('z', '-', -40, 21)
    return s


@fig
def org1_snac_general():
    s = Scene()
    y = 100
    acyl(s, 'a', 100, y, 'Z')
    s.plus(205, y)
    s.atom('nu', 262, y, 'Nu', col='b', lp='w', align='l')
    s.charge('nu', '-', -25, 36)
    s.arrow(('lp', 'nu', 'w', 17), ('pt', 108, y + 13), bend=0.5)
    pi_up(s, 'a')
    s.eq(325, 395, y, bottom='ataque nucleófilo')
    tetra(s, 't', 480, y, 'Z', 'Nu')
    s.text(480, y + 92, 'intermedio tetraédrico', 'b', 14, italic=True)
    pair_back(s, 't', 480, y)
    # fila 2
    y2 = 260
    s.eq(40, 110, y2, bottom='sale Z⁻')
    acyl(s, 'p', 220, y2, 'Nu', zcol='b')
    s.plus(335, y2)
    s.atom('z', 385, y2, 'Z', lp='w')
    s.charge('z', '-', -40, 21)
    return s


@fig
def org1_no_aldehido():
    s = Scene()
    for i, (G, name) in enumerate((('H', 'ion hidruro'), ('R′', 'ion alcanuro'))):
        y = 90 + i * 170
        tetra(s, f't{i}', 100, y, G, 'Nu', zcol='r')
        pair_back(s, f't{i}', 100, y)
        s.fwd(200, 290, y, cross=True)
        acyl(s, f'p{i}', 380, y, 'Nu', zcol='b')
        s.plus(490, y)
        s.atom(f'g{i}', 535, y, G, col='r', lp='w')
        s.charge(f'g{i}', '-', -40, 22)
        s.text(560, y + 34, name, 'r', 14, italic=True)
        s.text(560, y + 52, 'base muy fuerte: no sale', 'r', 13, italic=True)
    return s


def lgroup(s, p, x, y, lg, col='k'):
    """grupo saliente unido al C en (x, y): ('X', 'Cl') o ('OR', 'CH₃')"""
    if lg[0] == 'X':
        s.atom(p + 'Z', x + 58, y, lg[1], col=col, lp='n s e')
    else:
        s.atom(p + 'Z', x + 52, y, 'O', col=col, lp='n s')
        s.atom(p + 'Zr', x + 104, y, lg[1], col=col, align='l')
        s.bond(p + 'Z', p + 'Zr', col=col)
    s.bond(p + 'C', p + 'Z')


def carbonyl(s, p, x, y, R, olp='w e', ocharge=False):
    s.atom(p + 'R', x - 52, y, R, align='r')
    s.atom(p + 'C', x, y, 'C')
    s.atom(p + 'O', x, y - 54, 'O', lp=('w n e' if ocharge else olp))
    s.bond(p + 'R', p + 'C')
    s.bond(p + 'C', p + 'O', 1 if ocharge else 2)
    if ocharge:
        s.charge(p + 'O', '-', -40, 31)


def lg_width(lg):
    return 86 if lg[0] == 'X' else 104 + 12.6 * len(lg[1])


def mech_anion(R, lg, nu, counter=None, lgcol='k'):
    """SNAc con nucleófilo aniónico ⁻O–R''. R: grupo del acilo; lg: grupo saliente; nu: alquilo del alcóxido."""
    s = Scene()
    y = 110; x = 40 + 12.6 * len(R) + 52
    carbonyl(s, 'a', x, y, R); lgroup(s, 'a', x, y, lg, lgcol)
    pi_up(s, 'a')
    cx = x + lg_width(lg) + 30
    s.plus(cx, y)
    ox = cx + 52
    s.atom('nO', ox, y, 'O', col='b', lp='w n s')
    s.charge('nO', '-', -50, 27)
    s.atom('nR', ox + 50, y, nu, col='b', align='l'); s.bond('nO', 'nR', col='b')
    s.arrow(('lp', 'nO', 'w', 17), ('pt', x + 7, y + 14), bend=0.45)
    ex = ox + 50 + 12.6 * len(nu) + 14
    if counter:
        s.atom('na', ex + 18, y, counter, col='b', align='l'); s.charge('na', '+', -30, 32)
        ex += 18 + 12.6 * len(counter) + 30
    s.eq(ex + 10, ex + 80, y, bottom='ataque nucleófilo')
    # intermedio
    tx = ex + 100 + 12.6 * len(R) + 52
    carbonyl(s, 't', tx, y, R, ocharge=True); lgroup(s, 't', tx, y, lg, lgcol)
    s.atom('tN', tx, y + 54, 'O', col='b', lp='w e')
    s.atom('tNr', tx, y + 104, nu, col='b'); s.bond('tC', 'tN', col='b'); s.bond('tN', 'tNr', col='b')
    pair_back(s, 't', tx, y)
    s.text(tx + 45, y + 104, 'intermedio tetraédrico', 'b', 14, italic=True, anchor='start')
    # fila 2
    y2 = y + 190
    s.eq(40, 110, y2, bottom='sale el grupo saliente')
    px = 150 + 12.6 * len(R) + 52
    carbonyl(s, 'p', px, y2, R)
    s.atom('pO', px + 52, y2, 'O', col='b', lp='n s'); s.bond('pC', 'pO', col='b')
    s.atom('pR', px + 104, y2, nu, col='b', align='l'); s.bond('pO', 'pR', col='b')
    qx = px + 104 + 12.6 * len(nu) + 30
    s.plus(qx, y2)
    if lg[0] == 'X':
        s.atom('z', qx + 56, y2, lg[1], col=lgcol, lp='w n s e'); s.charge('z', '-', -35, 34)
        qx += 50 + 12.6 * len(lg[1]) + 40
    else:
        s.atom('z', qx + 52, y2, 'O', col=lgcol, lp='w n s'); s.charge('z', '-', -50, 27)
        s.atom('zr', qx + 102, y2, lg[1], col=lgcol, align='l'); s.bond('z', 'zr', col=lgcol)
        qx += 102 + 12.6 * len(lg[1]) + 30
    if counter:
        s.plus(qx, y2)
        s.atom('na2', qx + 30, y2, counter, col='b', align='l'); s.charge('na2', '+', -30, 32)
    return s


@fig
def org1_ej_cloruro_metoxido():
    return mech_anion('H₃C', ('X', 'Cl'), 'CH₃', counter='Na')


def build(names=None):
    from mec import png
    os.makedirs(IMG, exist_ok=True); os.makedirs(PNG, exist_ok=True)
    for n, f in F.items():
        if names and n not in names:
            continue
        sv = os.path.join(IMG, n + '.svg')
        open(sv, 'w', encoding='utf-8').write(f().svg())
        png(sv, os.path.join(PNG, n + '.png'))
        print('ok', n)



# ---------------- síntesis de la aspirina (anhídrido acético + ácido salicílico) ----------------
def cooh(s, p, vx, vy, cx, cy, col='b'):
    """–COOH sobre el vértice (vx, vy) de un anillo de centro (cx, cy)"""
    import math
    dx, dy = vx - cx, vy - cy; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
    C = (vx + ux * 38, vy + uy * 38)
    s.atom(p + 'c', *C, '', col=col)
    s.bond(p + 'v', p + 'c', col=col) if False else None
    # O doble y OH a ±60° de la dirección del enlace
    def rot(a):
        c, sn = math.cos(math.radians(a)), math.sin(math.radians(a))
        return ux * c - uy * sn, ux * sn + uy * c
    (ax, ay), (bx, by) = rot(-60), rot(60)
    s.atom(p + 'o', C[0] + ax * 38, C[1] + ay * 38, 'O', col=col)
    s.atom(p + 'h', C[0] + bx * 38, C[1] + by * 38, 'OH', col=col, align='l' if bx >= 0 else 'r')
    s.bond(p + 'c', p + 'o', 2, col=col); s.bond(p + 'c', p + 'h', col=col)
    return p + 'c'


def acetyl_left(s, p, cx, cy, olp='w e'):
    """CH3–C(=O)– con el C del carbonilo en (cx, cy) y el metilo abajo a la izquierda"""
    s.atom(p + 'm', cx - 35, cy + 20, ''); s.atom(p + 'c', cx, cy, ''); s.atom(p + 'o', cx, cy - 46, 'O', lp=olp)
    s.bond(p + 'm', p + 'c'); s.bond(p + 'c', p + 'o', 2)


def salicyl_ring(s, p, ox, oy, col='b'):
    """anillo del salicílico unido a un O en (ox, oy) por su izquierda; COOH en orto (abajo a la izquierda)"""
    R = 38
    s.ring(p + 'r', ox + 40 + R, oy, R, a0=180, col=col)
    s.bond(p + 'O', p + 'r0', col=col)
    v = s.atoms[p + 'r5']
    c = cooh(s, p + 'k', v['x'], v['y'], ox + 40 + R, oy, col)
    s.bond(p + 'r5', c, col=col)


@fig
def org1_aspirina():
    s = Scene()
    y = 120
    # anhídrido acético
    acetyl_left(s, 'a1', 75, y)
    s.atom('aOb', 110, y + 20, 'O', lp='sw se'); s.bond('a1c', 'aOb')
    s.atom('a2c', 145, y, ''); s.atom('a2o', 145, y - 46, 'O', lp='w e'); s.atom('a2m', 180, y + 20, '')
    s.bond('aOb', 'a2c'); s.bond('a2c', 'a2o', 2); s.bond('a2c', 'a2m')
    s.text(110, y + 62, 'anhídrido acético', 'k', 13, italic=True)
    s.plus(215, y)
    # ácido salicílico (azul): HO en la izquierda, unido al anillo
    s.atom('sO', 262, y, 'O', col='b', lp='w n')
    s.atom('sH', 262, y + 40, 'H', col='b'); s.bond('sO', 'sH', col='b')
    salicyl_ring(s, 's', 262, y)
    s.text(335, y - 62, 'ácido salicílico', 'b', 13, italic=True)
    # flechas del ataque
    s.arrow(('lp', 'sO', 'w', 17), ('pt', 150, y + 12), bend=0.55)
    s.arrow(('b', 'a2c', 'a2o', 0.45), ('pt', 136, y - 38), bend=1.25)
    s.eq(430, 500, y, bottom='ataque nucleófilo')

    # intermedio I (O- y O+–H)
    def tetra_int(p, x, y, protonated):
        acetyl_left(s, p + 'a', x - 85, y)
        s.atom(p + 'Ob', x - 42, y, 'O', lp='n s'); s.bond(p + 'ac', p + 'Ob'); 
        s.atom(p + 'C', x, y, ''); s.bond(p + 'Ob', p + 'C')
        s.atom(p + 'Ot', x, y - 48, 'O', lp='w n e'); s.charge(p + 'Ot', '-', -40, 31); s.bond(p + 'C', p + 'Ot')
        s.atom(p + 'M', x, y + 40, ''); s.bond(p + 'C', p + 'M')
        s.atom(p + 'O', x + 42, y, 'O', col='b', lp='s' if protonated else 'n s'); s.bond(p + 'C', p + 'O', col='b')
        if protonated:
            s.atom(p + 'H', x + 42, y - 42, 'H', col='b'); s.bond(p + 'O', p + 'H', col='b')
            s.charge(p + 'O', '+', 38, 25)
        salicyl_ring(s, p, x + 42, y)

    x1 = 670
    tetra_int('i', x1, y, True)
    s.atom('B', x1 + 130, y - 60, 'B', lp='w')
    s.arrow(('lp', 'B', 'w', 17), 'iH', bend=0.3)
    s.arrow(('b', 'iO', 'iH', 0.5), ('pt', x1 + 53, y - 11), bend=1.0)
    s.text(x1 - 20, y + 120, 'intermedio tetraédrico (O⁻ y O⁺–H)', 'b', 13, italic=True)

    # fila 2: intermedio II, tras el intercambio protónico
    y2 = 360
    s.eq(40, 110, y2, bottom='Int. protónico')
    x2 = 290
    tetra_int('j', x2, y2, False)
    s.arrow(('lp', 'jOt', 'w', 18), ('b', 'jOt', 'jC', 0.55), bend=-0.9)
    s.arrow(('b', 'jC', 'jOb', 0.45), ('pt', x2 - 30, y2 + 9), bend=1.3)
    s.plus(470, y2)
    s.atom('hb', 510, y2, 'H', col='b'); s.atom('hbB', 545, y2, 'B'); s.bond('hb', 'hbB'); s.charge('hbB', '+', -40, 22)
    s.eq(600, 670, y2, bottom='sale el acetato')

    # fila 3: productos
    y3 = 560
    s.eq(40, 110, y3)
    acetyl_left(s, 'pa', 190, y3)
    s.atom('pO', 232, y3, 'O', col='b', lp='n s'); s.bond('pac', 'pO', col='b')
    salicyl_ring(s, 'p', 232, y3)
    s.text(270, y3 + 120, 'aspirina', 'b', 13, italic=True)
    s.plus(400, y3)
    s.atom('am', 445, y3 + 20, ''); s.atom('ac', 480, y3, ''); s.atom('ao', 480, y3 - 46, 'O', lp='w e')
    s.atom('aO', 515, y3 + 20, 'O', lp='n e s'); s.charge('aO', '-', 45, 30)
    s.bond('am', 'ac'); s.bond('ac', 'ao', 2); s.bond('ac', 'aO')
    s.text(480, y3 + 62, 'acetato', 'k', 13, italic=True)
    s.plus(575, y3)
    s.atom('hb2', 615, y3, 'H', col='b'); s.atom('hb2B', 650, y3, 'B'); s.bond('hb2', 'hb2B'); s.charge('hb2B', '+', -40, 22)
    s.text(40, y3 + 160, 'Además: CH₃COO⁻ + H–B⁺  ⇌  CH₃COOH + B:', 'k', 15, anchor='start')
    s.text(40, y3 + 188, 'Global: ácido salicílico + anhídrido acético  →  aspirina + ácido acético', 'r', 15, anchor='start', bold=True)
    return s


if __name__ == '__main__':
    build(sys.argv[1:])
