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


if __name__ == '__main__':
    build(sys.argv[1:])
