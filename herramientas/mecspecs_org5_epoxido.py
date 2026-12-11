"""Epoxidación del ciclopenteno con MCPBA y apertura en medio ácido -> diol trans (+ enantiómero). Diap. 41.
R/S de los dioles comprobadas con RDKit (estereo.py).
python mecspecs_org5_epoxido.py"""
import os, sys, math
from mec import Scene, COL, png
import estereo

H_ = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(H_, 'img')
PNG = os.path.join(os.path.dirname(H_), 'organica', 'apuntes', 'bloque5_redox', 'mecanismos')
PURPLE = '#7a1fa2'
RP = 40
ANG = [-36, 36, 108, 180, 252]      # v0 = C1 (arriba dcha.), v1 = C2 (abajo dcha.)


def pent(s, p, cx, cy, double=False, col='k'):
    for k, a in enumerate(ANG):
        t = math.radians(a)
        s.atom(p + str(k), cx + RP * math.cos(t), cy + RP * math.sin(t), '', col=col)
    for k in range(5):
        s.bond(p + str(k), p + str((k + 1) % 5), col=col)
    if double:
        A, B = s.atoms[p + '0'], s.atoms[p + '1']
        x = cx + (A['x'] - cx) * 0.74
        s.items.append((1, f'<line x1="{x:.1f}" y1="{A["y"] + 8:.1f}" x2="{x:.1f}" y2="{B["y"] - 8:.1f}" stroke="{COL[col]}" stroke-width="1.7"/>'))


def subst(p, k, d=42):
    """posición de un sustituyente del vértice k, hacia fuera"""
    return d * math.cos(math.radians(ANG[k])), d * math.sin(math.radians(ANG[k]))


def diol_cip(st1, st2):
    """configuración del diol con OH del C1 en st1 y del C2 en st2 ('wedge'/'hash')"""
    at, bo = [], []
    for k, a in enumerate(ANG):
        t = math.radians(a); at.append((f'C{k + 1}', 'C', 100 + RP * math.cos(t), 100 + RP * math.sin(t)))
    for k in range(5):
        bo.append((f'C{k + 1}', f'C{(k + 1) % 5 + 1}', 1))
    for k in (0, 1):
        dx, dy = subst('', k)
        at.append((f'O{k + 1}', 'O', at[k][2] + dx, at[k][3] + dy)); bo.append((f'C{k + 1}', f'O{k + 1}', 1))
    dirs = {('C1', 'O1'): 1 if st1 == 'wedge' else 6, ('C2', 'O2'): 1 if st2 == 'wedge' else 6}
    c = estereo.cip(at, bo, dirs)
    return c['C1'], c['C2']


def diol(s, p, cx, cy, st1, st2, col1='k', col2='k', o1='OH', o2='OH', rs=True, ch1=None, ch2=None, lp1='', lp2=''):
    pent(s, p, cx, cy)
    for k, st, col, lab, ch, lp in ((0, st1, col1, o1, ch1, lp1), (1, st2, col2, o2, ch2, lp2)):
        dx, dy = subst(p, k)
        v = s.atoms[p + str(k)]
        s.atom(p + 'O' + str(k), v['x'] + dx, v['y'] + dy, lab, col=col, align='l', lp=lp,
               charge=ch, cpos='se' if k == 0 else 'ne')
        s.bond(p + str(k), p + 'O' + str(k), col=col, style=st)
    if rs:
        r1, r2 = diol_cip(st1, st2)
        s.text(s.atoms[p + '0']['x'] - 22, s.atoms[p + '0']['y'] + 6, r1, PURPLE, 14, bold=True)
        s.text(s.atoms[p + '1']['x'] - 22, s.atoms[p + '1']['y'] - 6, r2, PURPLE, 14, bold=True)
        return r1, r2


def epoxide(s, p, cx, cy, Ocol='k', lp='ne se', H=None, Hcol='r'):
    pent(s, p, cx, cy)
    v0, v1 = s.atoms[p + '0'], s.atoms[p + '1']
    s.atom(p + 'O', v0['x'] + 36, cy, 'O', col=Ocol, lp=lp, charge='+' if H else None, cpos='n')
    s.bond(p + '0', p + 'O', col=Ocol, style='wedge'); s.bond(p + '1', p + 'O', col=Ocol, style='wedge')
    if H:
        s.atom(p + 'H', v0['x'] + 76, cy, 'H', col=Hcol); s.bond(p + 'O', p + 'H', col=Hcol)


def water(s, p, x, y, col='k', lp='n s', Hl=True):
    s.atom(p + 'O', x, y, 'O', col=col, lp=lp)
    s.atom(p + 'H1', x - 30, y + 18, 'H', col=col); s.bond(p + 'O', p + 'H1', col=col)
    s.atom(p + 'H2', x + 30, y + 18, 'H', col=col); s.bond(p + 'O', p + 'H2', col=col)


def hydronium(s, p, x, y, col='r'):
    s.atom(p + 'O', x, y, 'O', col=col, lp='n', charge='+', cpos='se')
    s.atom(p + 'Ha', x - 50, y, 'H', col=col); s.bond(p + 'Ha', p + 'O', col=col)
    s.atom(p + 'H1', x + 22, y - 26, 'H', col=col); s.bond(p + 'O', p + 'H1', col=col)
    s.atom(p + 'H2', x + 22, y + 26, 'H', col=col); s.bond(p + 'O', p + 'H2', col=col)


# ---------------------------------------------------------------- figura 1
def org5_global():
    s = Scene(); y = 80
    pent(s, 'a', 60, y, double=True)
    s.text(60, y + 62, 'ciclopenteno', 'k', 13)
    s.fwd(130, 230, y, top='MCPBA'); s.text(180, y + 20, '(paso 1)', 'k', 12, italic=True)
    epoxide(s, 'e', 290, y, lp='ne se')
    s.text(300, y + 62, 'epóxido', 'k', 13)
    s.fwd(380, 490, y, top='H₃O⁺ (cat.), H₂O'); s.text(435, y + 20, '(paso 2)', 'k', 12, italic=True)
    r = diol(s, 'd1', 550, y, 'wedge', 'hash', col2='b', lp1='n s', lp2='n s')
    s.plus(660, y)
    r2 = diol(s, 'd2', 720, y, 'hash', 'wedge', col1='b', lp1='n s', lp2='n s')
    s.text(565, y + 72, f'(1{r[0]},2{r[1]})', PURPLE, 13, bold=True)
    s.text(735, y + 72, f'(1{r2[0]},2{r2[1]})', PURPLE, 13, bold=True)
    s.text(650, y + 98, 'diol trans: pareja de enantiómeros (50 % / 50 %)', 'r', 14, bold=True)
    s.text(650, y + 120, 'en azul, el OH que viene del agua', 'b', 12)
    return s


# ---------------------------------------------------------------- figura 2
def org5_mcpba():
    """mecanismo concertado (un solo paso) del peroxiácido"""
    s = Scene(); cy = 120
    pent(s, 'a', 60, cy, double=True)
    C1, C2 = 'a0', 'a1'
    x1 = s.atoms[C1]['x']
    s.atom('Ot', x1 + 70, cy, 'O', col='b', lp='n s')
    s.atom('Op', x1 + 120, cy - 52, 'O', col='b', lp='n w')
    s.atom('Cc', x1 + 190, cy - 30, 'C', col='b')
    s.atom('Oc', x1 + 190, cy + 40, 'O', col='b', lp='s e')
    s.atom('Hx', x1 + 122, cy + 46, 'H', col='b')
    s.atom('Ar', x1 + 250, cy - 66, 'Ar', col='b', align='l')
    s.bond('Ot', 'Op', col='b'); s.bond('Op', 'Cc', col='b'); s.bond('Cc', 'Oc', 2, col='b')
    s.bond('Ot', 'Hx', col='b'); s.bond('Cc', 'Ar', col='b')
    s.text(x1 + 250, cy + 92, 'MCPBA (Ar = m-ClC₆H₄)', 'b', 13)
    # flechas
    s.arrow(('b', C1, C2, 0.4), 'Ot', bend=0.12)                         # 1) π → O
    s.arrow(('b', 'Ot', 'Op'), ('b', 'Op', 'Cc'), bend=-0.9)              # 2) O–O → C=O nuevo
    s.arrow(('b', 'Cc', 'Oc', 0.55), ('pt', x1 + 140, cy + 52), bend=-0.6)  # 3) π C=O → coge el H
    s.arrow(('b', 'Ot', 'Hx'), ('pt', x1 + 22, cy + 22), bend=0.5)       # 4) O–H → 2.º enlace C–O
    s.text(x1 + 140, cy + 130, 'un solo paso (concertado): las 4 flechas a la vez', 'r', 13, bold=True)

    s.fwd(x1 + 330, x1 + 410, cy)
    xe = x1 + 470
    epoxide(s, 'e', xe, cy, Ocol='b', lp='ne se')
    s.text(xe + 10, cy + 62, 'epóxido', 'k', 13)
    s.plus(xe + 110, cy)
    xa = xe + 170
    s.atom('aAr', xa, cy, 'Ar', col='b', align='r')
    s.atom('aC', xa + 40, cy, 'C', col='b'); s.bond('aAr', 'aC', col='b')
    s.atom('aO1', xa + 40, cy - 50, 'O', col='b', lp='nw ne'); s.bond('aC', 'aO1', 2, col='b')
    s.atom('aO2', xa + 90, cy, 'O', col='b', lp='n s'); s.bond('aC', 'aO2', col='b')
    s.atom('aH', xa + 130, cy, 'H', col='b'); s.bond('aO2', 'aH', col='b')
    s.text(xa + 50, cy + 62, 'ácido m-clorobenzoico', 'k', 13)
    s.text(xe + 10, cy - 92, 'el O azul es el que pasa al alqueno', 'b', 13)
    return s


# ---------------------------------------------------------------- figura 3
def org5_apertura():
    s = Scene()
    # 1) protonación
    y = 90
    s.text(0, y - 75, '1) Se protona el O del epóxido (Int. prot.)', 'r', 15, anchor='start', bold=True)
    epoxide(s, 'e', 60, y, lp='ne se')
    s.plus(170, y)
    hydronium(s, 'h', 250, y)
    s.arrow(('lp', 'eO', 'ne', 19), 'hHa', bend=0.5)
    s.arrow(('b', 'hHa', 'hO', 0.45), ('pt', 244, y + 17), bend=-0.9)
    s.eq(330, 400, y)
    epoxide(s, 'p', 460, y, lp='se', H=True)
    s.plus(610, y)
    water(s, 'w0', 670, y - 6, col='r')

    # 2) y 3) dos caminos
    rows = [('a', 'C2', 'hash', 'wedge', 'p1'), ('b', 'C1', 'wedge', 'hash', 'p0')]
    labels = []
    for i, (n, cat, st_new_dummy, _, _) in enumerate(rows):
        y = 370 + i * 310
        tgt = 'C2' if n == 'a' else 'C1'
        s.text(0, y - 140, f'2{n}) El H₂O ataca al {tgt} por la cara de atrás (S_N2)  →  3{n}) el H₂O quita el H⁺',
               'r', 15, anchor='start', bold=True)
        q = 'q' + n
        epoxide(s, q, 60, y, lp='se' if n == 'b' else 'ne', H=True)
        k = 1 if n == 'a' else 0
        v = s.atoms[q + str(k)]
        wy = v['y'] + (70 if n == 'a' else -70)
        water(s, q + 'w', v['x'] - 10, wy, col='b', lp='s' if n == 'b' else 'n')
        if n == 'a':
            s.arrow(('lp', q + 'wO', 'n', 18), q + '1', bend=0.3)
            s.arrow(('b', q + '1', q + 'O', 0.45), ('pt', s.atoms[q + 'O']['x'] - 4, s.atoms[q + 'O']['y'] + 16), bend=-0.6)
        else:
            s.arrow(('lp', q + 'wO', 's', 18), q + '0', bend=-0.3)
            s.arrow(('b', q + '0', q + 'O', 0.45), ('pt', s.atoms[q + 'O']['x'] - 4, s.atoms[q + 'O']['y'] - 16), bend=0.6)
        s.text(v['x'] + 34, wy + (24 if n == 'a' else -24), 'por detrás', 'b', 12, italic=True, anchor='start')
        s.eq(200, 270, y)
        # intermedio: el O del epóxido queda delante (cuña) en el C que NO se ataca; el agua entra detrás (rayitas)
        if n == 'a':
            diol(s, 'i' + n, 330, y, 'wedge', 'hash', col2='b', o1='OH', o2='OH₂', rs=False, ch2='+', lp1='n s', lp2='s')
            oxo = 'i' + n + 'O1'
        else:
            diol(s, 'i' + n, 330, y, 'hash', 'wedge', col1='b', o1='OH₂', o2='OH', rs=False, ch1='+', lp1='n', lp2='n s')
            oxo = 'i' + n + 'O0'
        ox = s.atoms[oxo]
        bx, by = ox['x'] + 120, ox['y'] + (30 if n == 'a' else -30)
        water(s, 'B' + n, bx, by, col='k', lp='n w')
        # flecha: par libre del agua -> H del OH2+ (H dibujado detrás del O: se apunta a la "H" de OH2)
        s.arrow(('lp', 'B' + n + 'O', 'w' if True else 'w', 18), ('pt', ox['x'] + 22, ox['y'] + (12 if n == 'a' else -12)),
                bend=0.5 if n == 'a' else -0.5)
        s.eq(570, 640, y)
        if n == 'a':
            r = diol(s, 'f' + n, 700, y, 'wedge', 'hash', col2='b', lp1='n s', lp2='n s')
        else:
            r = diol(s, 'f' + n, 700, y, 'hash', 'wedge', col1='b', lp1='n s', lp2='n s')
        labels.append(r)
        s.text(718, y + 76, f'(1{r[0]},2{r[1]})', PURPLE, 14, bold=True)
        s.plus(820, y)
        s.text(880, y, 'H₃O⁺', 'r', 18)
        s.text(880, y + 24, '(se recupera)', 'r', 12)
    y = 370 + 2 * 310 - 150
    s.text(0, y, f'Los caminos a) y b) son igual de probables → 50 % (1{labels[0][0]},2{labels[0][1]}) + 50 % (1{labels[1][0]},2{labels[1][1]}): mezcla racémica del diol trans.',
           'k', 14, anchor='start', bold=True)
    s.text(0, y + 26, 'El diol cis no se forma: el agua siempre entra por la cara contraria al O del epóxido.', 'k', 14, anchor='start')
    return s


F = {'org5_global': org5_global, 'org5_mcpba': org5_mcpba, 'org5_apertura': org5_apertura}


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
    print('wedge/hash ->', diol_cip('wedge', 'hash'), ' hash/wedge ->', diol_cip('hash', 'wedge'), ' cis ->', diol_cip('wedge', 'wedge'))
    build(sys.argv[1:])
