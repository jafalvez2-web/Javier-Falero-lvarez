"""Cloruro de ácido -> todos los derivados (diap. 6). Mismo mecanismo SNAc con cada nucleófilo.
python mecspecs_org1_cloruro.py"""
import os, sys
from mec import Scene, png
from mecspecs_org1 import carbonyl, lgroup, pi_up, pair_back

H_ = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(H_, 'img')
PNG = os.path.join(os.path.dirname(H_), 'organica', 'apuntes', 'bloque1_SNAc', 'mecanismos')
F = {}
R = 'H₃C'


def fig(f):
    F[f.__name__] = f
    return f


def nu_group(s, p, x, y, el, others, Hrem=True, col='b', lp='', charge=None, cpos='ne', where='right'):
    """átomo nucleófilo con sus sustituyentes. where='right': unido a algo por la izquierda (otros arriba/dcha., H abajo);
    where='below': unido por arriba (H abajo-izq., otros abajo-dcha. y abajo)."""
    s.atom(p, x, y, el, col=col, lp=lp, charge=charge, cpos=cpos)
    if where == 'right':
        pos = [(0, -50), (52, 0)] if len(others) == 2 else [(52, 0)]
        hpos = (0, 50)
    else:
        pos = [(38, 36), (0, 56)] if len(others) == 2 else [(40, 36)]
        hpos = (-38, 36)
    for i, (lab, (dx, dy)) in enumerate(zip(others, pos)):
        al = 'l' if dx > 0 and len(lab) > 1 else 'c'
        s.atom(p + f's{i}', x + dx, y + dy, lab, col=col, align=al); s.bond(p, p + f's{i}', col=col)
    if Hrem:
        s.atom(p + 'H', x + hpos[0], y + hpos[1], 'H', col=col); s.bond(p, p + 'H', col=col)


def neutral(title, el, others, nlp, base_lab, base_col, base_lp, extra):
    """nucleófilo neutro H–Nu: ataque → sale Cl⁻ → una base quita el H⁺"""
    s = Scene(); y = 120; x = 110
    s.text(0, 20, title, 'r', 16, anchor='start', bold=True)
    carbonyl(s, 'a', x, y, R); lgroup(s, 'a', x, y, ('X', 'Cl'))
    pi_up(s, 'a')
    s.plus(x + 120, y)
    nx = x + 185
    nu_group(s, 'n', nx, y, el, others, lp=nlp)
    s.arrow(('lp', 'n', 'w', 18), ('pt', x + 8, y + 14), bend=0.45)
    d = 13 * (max(len(o) for o in others) - 1)
    s.eq(nx + 80 + d, nx + 150 + d, y, bottom='1) ataque')
    tx = nx + 255 + d
    carbonyl(s, 't', tx, y, R, ocharge=True); lgroup(s, 't', tx, y, ('X', 'Cl'))
    nu_group(s, 'tn', tx, y + 58, el, others, where='below', charge='+', cpos='w' if el == 'N' else 'nw', lp='' if el == 'N' else 'e')
    s.bond('tC', 'tn', col='b')
    pair_back(s, 't', tx, y)
    s.text(tx, y + 145, 'intermedio tetraédrico', 'b', 13, italic=True)
    # fila 2
    y2 = y + 230; x2 = 230
    s.eq(40, 110, y2, bottom='2) sale Cl⁻')
    carbonyl(s, 'p', x2, y2, R)
    nu_group(s, 'pn', x2 + 54, y2, el, others, charge='+', cpos='se', lp='' if el == 'N' else 'n')
    s.bond('pC', 'pn', col='b')
    s.plus(x2 + 160 + d, y2 - 30); s.atom('cl', x2 + 205 + d, y2 - 30, 'Cl', lp='n s e', charge='-', cpos='nw')
    bx, by = x2 + 175, y2 + 75
    s.atom('B', bx, by, base_lab, col=base_col, align='l' if len(base_lab) > 1 else 'c', lp=base_lp)
    s.arrow(('lp', 'B', 'w', 18), 'pnH', bend=-0.45)
    s.arrow(('b', 'pn', 'pnH', 0.5), ('pt', x2 + 44, y2 + 14), bend=-0.9)
    s.eq(x2 + 280 + d, x2 + 350 + d, y2, bottom='3) Int. prot.')
    x3 = x2 + 460 + d
    carbonyl(s, 'f', x3, y2, R)
    nu_group(s, 'fn', x3 + 54, y2, el, others, Hrem=False, lp=('s' if el == 'N' else 'n s'))
    s.bond('fC', 'fn', col='b')
    s.text(x3 - 60, y2 + 75, extra, 'k', 16, anchor='start')
    return s


@fig
def org1_cl_amoniaco():
    return neutral('NH₃ → amida (hacen falta 2 NH₃: el 2.º hace de base)', 'N', ['H', 'H'], 'w', 'NH₃', 'b', 'w', '+ NH₄⁺ Cl⁻')


@fig
def org1_cl_amina1():
    return neutral('R′NH₂ (metilamina) → amida N-sustituida (2 equivalentes de amina)', 'N', ['H', 'CH₃'], 'w', 'NH₂CH₃', 'b', 'w', '+ CH₃NH₃⁺ Cl⁻')


@fig
def org1_cl_amina2():
    return neutral('R′R″NH (dimetilamina) → amida N,N-disustituida (2 equivalentes de amina)', 'N', ['CH₃', 'CH₃'], 'w', 'NH(CH₃)₂', 'b', 'w', '+ (CH₃)₂NH₂⁺ Cl⁻')


@fig
def org1_cl_alcohol():
    return neutral('R′OH (etanol) + base → éster', 'O', ['CH₂CH₃'], 'w n', 'B', 'k', 'w', '+ B–H⁺ Cl⁻')


@fig
def org1_cl_agua():
    return neutral('H₂O → ácido carboxílico (el 2.º H₂O hace de base)', 'O', ['H'], 'w n', 'OH₂', 'b', 'w', '+ H₃O⁺ Cl⁻  (= HCl)')


def acetyl_right(s, p, x, y, col='b'):
    """–C(=O)CH₃ con el C en (x, y)"""
    s.atom(p + 'C', x, y, 'C', col=col)
    s.atom(p + 'O', x, y - 52, 'O', col=col, lp='w e'); s.bond(p + 'C', p + 'O', 2, col=col)
    s.atom(p + 'M', x + 52, y, 'CH₃', col=col, align='l'); s.bond(p + 'C', p + 'M', col=col)


@fig
def org1_cl_carboxilato():
    s = Scene(); y = 120; x = 110
    s.text(0, 20, 'R′COO⁻ Na⁺ (acetato) → anhídrido', 'r', 16, anchor='start', bold=True)
    carbonyl(s, 'a', x, y, R); lgroup(s, 'a', x, y, ('X', 'Cl')); pi_up(s, 'a')
    s.plus(x + 120, y)
    nx = x + 180
    s.atom('n', nx, y, 'O', col='b', lp='w n s', charge='-', cpos='nw')
    acetyl_right(s, 'na', nx + 52, y); s.bond('n', 'naC', col='b')
    s.arrow(('lp', 'n', 'w', 18), ('pt', x + 8, y + 14), bend=0.45)
    s.eq(nx + 165, nx + 235, y, bottom='1) ataque')
    tx = nx + 345
    carbonyl(s, 't', tx, y, R, ocharge=True); lgroup(s, 't', tx, y, ('X', 'Cl'))
    s.atom('tn', tx, y + 56, 'O', col='b', lp='w e'); s.bond('tC', 'tn', col='b')
    s.atom('taC', tx, y + 110, 'C', col='b'); s.bond('tn', 'taC', col='b')
    s.atom('taO', tx + 52, y + 110, 'O', col='b', lp='n s e'); s.bond('taC', 'taO', 2, col='b')
    s.atom('taM', tx - 52, y + 110, 'CH₃', col='b', align='r'); s.bond('taM', 'taC', col='b')
    pair_back(s, 't', tx, y)
    y2 = y + 220; x2 = 230
    s.eq(40, 110, y2, bottom='2) sale Cl⁻')
    carbonyl(s, 'p', x2, y2, R)
    s.atom('pn', x2 + 52, y2, 'O', col='b', lp='s'); s.bond('pC', 'pn', col='b')
    acetyl_right(s, 'pa', x2 + 104, y2); s.bond('pn', 'paC', col='b')
    s.text(x2 + 220, y2, '+  Na⁺ Cl⁻', 'k', 16, anchor='start')
    s.text(x2 + 60, y2 + 60, 'anhídrido acético', 'k', 13, italic=True)
    s.text(x2 + 340, y2 + 30, 'Aquí no hay paso 3: el nucleófilo ya era', 'b', 13, anchor='start')
    s.text(x2 + 340, y2 + 50, 'un anión y no trae ningún H que perder.', 'b', 13, anchor='start')
    return s


@fig
def org1_cl_hidroxido():
    s = Scene(); y = 120; x = 110
    s.text(0, 20, 'OH⁻ / H₂O → carboxilato', 'r', 16, anchor='start', bold=True)
    carbonyl(s, 'a', x, y, R); lgroup(s, 'a', x, y, ('X', 'Cl')); pi_up(s, 'a')
    s.plus(x + 120, y)
    nx = x + 180
    s.atom('n', nx, y, 'O', col='b', lp='w n s', charge='-', cpos='nw')
    s.atom('nH', nx + 46, y, 'H', col='b'); s.bond('n', 'nH', col='b')
    s.arrow(('lp', 'n', 'w', 18), ('pt', x + 8, y + 14), bend=0.45)
    s.eq(nx + 80, nx + 150, y, bottom='1) ataque')
    tx = nx + 260
    carbonyl(s, 't', tx, y, R, ocharge=True); lgroup(s, 't', tx, y, ('X', 'Cl'))
    s.atom('tn', tx, y + 56, 'O', col='b', lp='w s'); s.bond('tC', 'tn', col='b')
    s.atom('tH', tx + 44, y + 56, 'H', col='b'); s.bond('tn', 'tH', col='b')
    pair_back(s, 't', tx, y)
    y2 = y + 220; x2 = 230
    s.eq(40, 110, y2, bottom='2) sale Cl⁻')
    carbonyl(s, 'p', x2, y2, R)
    s.atom('pn', x2 + 52, y2, 'O', col='b', lp='n s'); s.bond('pC', 'pn', col='b')
    s.atom('pH', x2 + 98, y2, 'H', col='b'); s.bond('pn', 'pH', col='b')
    s.atom('b', x2 + 165, y2 + 60, 'O', col='b', lp='w n s', charge='-', cpos='ne')
    s.atom('bH', x2 + 211, y2 + 60, 'H', col='b'); s.bond('b', 'bH', col='b')
    s.arrow(('lp', 'b', 'w', 18), 'pH', bend=-0.4)
    s.arrow(('b', 'pn', 'pH', 0.5), ('pt', x2 + 60, y2 + 17), bend=-0.5)
    s.fwd(x2 + 260, x2 + 340, y2, bottom='3) ácido-base')
    x3 = x2 + 440
    carbonyl(s, 'f', x3, y2, R)
    s.atom('fn', x3 + 52, y2, 'O', col='b', lp='n s e', charge='-', cpos='ne'); s.bond('fC', 'fn', col='b')
    s.text(x3 + 120, y2, '+ H₂O + Cl⁻', 'k', 16, anchor='start')
    s.text(x3 - 20, y2 + 60, 'ion acetato', 'k', 13, italic=True)
    s.text(x2 + 300, y2 + 100, 'El ácido que se forma se lo come el OH⁻ (paso irreversible, como en la saponificación)', 'b', 13)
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
