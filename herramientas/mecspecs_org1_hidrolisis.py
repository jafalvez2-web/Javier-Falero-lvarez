"""1.3 Hidrólisis de ésteres y amidas: los mecanismos de la hoja de Javier, corregidos y con su misma disposición.
python mecspecs_org1_hidrolisis.py"""
import sys
from mec import Scene, COL
import mecspecs_org1 as M

fig = M.fig


def box_label(s, x, y, t):
    """texto azul en un recuadro azul (como el «Reacción» de Javier)"""
    w = len(t) * 8.2 + 12
    s.items.append((1, f'<rect x="{x - w / 2:.0f}" y="{y - 13}" width="{w:.0f}" height="26" fill="none" stroke="{COL["b"]}" stroke-width="1.4"/>'))
    s.text(x, y, t, 'b', 15)


def red_brackets(s, x1, y1, x2, y2):
    c = COL['r']
    s.items.append((1, f'<path d="M{x1 + 10},{y1} L{x1},{y1} L{x1},{y2} L{x1 + 10},{y2}" fill="none" stroke="{c}" stroke-width="1.8"/>'
                       f'<path d="M{x2 - 10},{y1} L{x2},{y1} L{x2},{y2} L{x2 - 10},{y2}" fill="none" stroke="{c}" stroke-width="1.8"/>'))
    s.pts += [(x1, y1), (x2, y2)]


def acyl_h(s, p, x, y, R='R', ocol='k', olp='w e'):
    """R–C(=O)– horizontal con el C en (x, y)"""
    s.atom(p + 'R', x - 50, y, R, align='r')
    s.atom(p + 'C', x, y, 'C')
    s.atom(p + 'O', x, y - 52, 'O', col=ocol, lp=olp)
    s.bond(p + 'R', p + 'C'); s.bond(p + 'C', p + 'O', 2, col=ocol)


def OR(s, p, x, y, R="R′", ocol='k', rcol='k', lp='n s', bcol=None):
    """–Ö–R′ unido al átomo de la izquierda; el O en (x, y)"""
    s.atom(p + 'o', x, y, 'O', col=ocol, lp=lp)
    s.atom(p + 'r', x + 46, y, R, col=rcol, align='l')
    s.bond(p + 'o', p + 'r', col=rcol if rcol == ocol else ocol)


# ======================= ÉSTER: SAPONIFICACIÓN =======================
@fig
def org1_saponificacion():
    s = Scene()
    # --- ecuación global entre corchetes rojos ---
    y = 70
    acyl_h(s, 'g', 70, y)
    OR(s, 'ge', 120, y); s.bond('gC', 'geo')
    s.plus(225, y)
    s.atom('gna', 262, y, 'Na', col='b', align='l')
    s.atom('gho', 294, y, 'O', col='b', lp='n s'); s.atom('ghh', 315, y, 'H', col='b')
    s.fwd(355, 420, y)
    acyl_h(s, 'gp', 500, y)
    s.atom('gpo', 550, y, 'O', col='b', lp='n s e'); s.bond('gpC', 'gpo', col='b'); s.charge('gpo', '-', -40, 26)
    s.atom('gpn', 600, y, 'Na', col='b', align='l'); s.charge('gpn', '+', -30, 32)
    s.plus(665, y)
    s.atom('gah', 700, y, 'H', col='b'); s.atom('gao', 740, y, 'O', lp='n s'); s.atom('gar', 786, y, "R′", align='l')
    s.bond('gah', 'gao', col='b'); s.bond('gao', 'gar')
    box_label(s, 880, y, 'Reacción')
    red_brackets(s, 8, y - 85, 935, y + 32)

    # --- fila 1: ataque, intermedio y eliminación ---
    y = 240
    acyl_h(s, 'a', 70, y)
    OR(s, 'ae', 120, y); s.bond('aC', 'aeo')
    M.pi_up(s, 'a')
    s.plus(225, y)
    s.atom('na', 262, y, 'Na', col='b', align='l'); s.charge('na', '+', -30, 32)
    s.atom('hO', 330, y, 'O', col='b', lp='w n s'); s.atom('hH', 354, y, 'H', col='b'); s.charge('hH', '-', -30, 22)
    s.arrow(('lp', 'hO', 's', 18), ('pt', 76, y + 13), bend=0.3)
    s.eq(395, 460, y)
    # intermedio tetraédrico
    x = 560
    s.atom('tR', x - 50, y, 'R', align='r'); s.atom('tC', x, y, 'C'); s.bond('tR', 'tC')
    s.atom('tO', x, y - 52, 'O', lp='w n e'); s.charge('tO', '-', -40, 31); s.bond('tC', 'tO')
    OR(s, 'tz', x + 50, y); s.bond('tC', 'tzo'); s.atoms['tZ'] = s.atoms['tzo']
    s.atom('tN', x, y + 52, 'O', col='b', lp='w e'); s.bond('tC', 'tN', col='b')
    s.atom('tNh', x, y + 96, 'H', col='b'); s.bond('tN', 'tNh', col='b')
    M.pair_back(s, 't', x, y)
    s.eq(690, 755, y)
    # ácido + alcóxido (con las flechas del ácido-base)
    y1 = y
    acyl_h(s, 'b', 845, y1)
    s.atom('bo', 895, y1, 'O', col='b', lp='n s'); s.bond('bC', 'bo', col='b')
    s.atom('bh', 935, y1, 'H', col='b'); s.bond('bo', 'bh', col='b')
    s.plus(970, y1)
    s.atom('ko', 1012, y1, 'O', lp='w n s'); s.charge('ko', '-', -50, 26)
    s.atom('kr', 1058, y1, "R′", align='l'); s.bond('ko', 'kr')
    s.arrow(('lp', 'ko', 'w', 18), ('pt', 940, y1 - 13), bend=-0.6)
    s.arrow(('b', 'bo', 'bh', 0.5), ('pt', 902, y1 + 17), bend=1.0)

    # --- fila 2: productos (flecha simple: irreversible) ---
    y2 = 420
    s.fwd(40, 110, y2, bottom='irreversible')
    acyl_h(s, 'p', 210, y2)
    s.atom('po', 260, y2, 'O', col='b', lp='n s e'); s.bond('pC', 'po', col='b'); s.charge('po', '-', -40, 26)
    s.atom('pna', 250, y2 + 50, 'Na', col='b', align='l'); s.charge('pna', '+', -30, 32)
    s.plus(330, y2)
    s.atom('qh', 370, y2, 'H', col='b'); s.atom('qo', 410, y2, 'O', lp='n s'); s.atom('qr', 456, y2, "R′", align='l')
    s.bond('qh', 'qo', col='b'); s.bond('qo', 'qr')
    return s


# ======================= AMIDA EN MEDIO ÁCIDO =======================
def nh2(s, p, x, y, lp='n'):
    s.atom(p, x, y, 'NH₂', align='l', lp=lp)


@fig
def org1_amida_acida():
    s = Scene()
    # --- fila 1: protonación del C=O y ataque del agua ---
    y = 100
    acyl_h(s, 'a', 70, y)
    nh2(s, 'aN', 120, y); s.bond('aC', 'aN')
    s.atom('hp', 175, y - 52, 'H', col='r'); s.charge('hp', '+', -30, 22)
    s.arrow(('lp', 'aO', 'e', 17), 'hp', bend=0.6)
    s.eq(270, 335, y, bottom='protonación')
    # amida protonada (O+–H) + agua
    acyl_h(s, 'b', 430, y, olp='w')
    s.atom('bH', 470, y - 52, 'H', col='r'); s.bond('bO', 'bH', col='r'); s.charge('bO', '+', -125, 24)
    nh2(s, 'bN', 480, y); s.bond('bC', 'bN')
    s.plus(560, y)
    s.atom('w', 640, y, 'H₂O', col='b', align='r', lp='n s')
    s.arrow(('lp', 'w', 's', 18), ('pt', 436, y + 13), bend=0.3)
    s.arrow(('b', 'bC', 'bO', 0.45), ('pt', 421, y - 43), bend=1.25)
    s.eq(670, 735, y, bottom='adición del agua')

    # --- fila 2: intermedio, Int. prot. y eliminación ---
    y = 300
    s.eq(25, 90, y)
    x = 190
    s.atom('iR', x - 50, y, 'R', align='r'); s.atom('iC', x, y, 'C'); s.bond('iR', 'iC')
    s.atom('iO', x, y - 52, 'O', lp='w n'); s.atom('iOH', x + 38, y - 52, 'H', col='r'); s.bond('iC', 'iO'); s.bond('iO', 'iOH', col='r')
    nh2(s, 'iN', x + 50, y); s.bond('iC', 'iN')
    s.atom('iW', x, y + 52, 'O', col='b', lp='e'); s.bond('iC', 'iW', col='b'); s.charge('iW', '+', 180, 24)
    s.atom('iWa', x - 28, y + 86, 'H', col='b'); s.atom('iWb', x + 28, y + 86, 'H', col='b')
    s.bond('iW', 'iWa', col='b'); s.bond('iW', 'iWb', col='b')
    s.text(x, y + 125, 'intermedio tetraédrico', 'b', 13, italic=True)
    s.eq(330, 395, y, bottom='Int. prot.')
    # tras el intercambio protónico: N+H3 (un H azul, del agua) y OH abajo
    x = 495
    s.atom('jR', x - 50, y, 'R', align='r'); s.atom('jC', x, y, 'C'); s.bond('jR', 'jC')
    s.atom('jO', x, y - 52, 'O', lp='w n'); s.atom('jOH', x + 38, y - 52, 'H', col='r'); s.bond('jC', 'jO'); s.bond('jO', 'jOH', col='r')
    s.atom('jN', x + 52, y, 'N'); s.bond('jC', 'jN'); s.charge('jN', '+', -100, 25)
    s.atom('jNa', x + 82, y - 26, 'H'); s.atom('jNb', x + 92, y + 8, 'H'); s.atom('jNc', x + 60, y + 42, 'H', col='b')
    s.bond('jN', 'jNa'); s.bond('jN', 'jNb'); s.bond('jN', 'jNc', col='b')
    s.atom('jW', x, y + 52, 'O', col='b', lp='w e'); s.bond('jC', 'jW', col='b')
    s.atom('jWh', x, y + 96, 'H', col='b'); s.bond('jW', 'jWh', col='b')
    s.arrow(('lp', 'jO', 'w', 18), ('b', 'jO', 'jC', 0.55), bend=-0.9)
    s.arrow(('b', 'jC', 'jN', 0.45), ('pt', x + 42, y + 14), bend=-1.1)
    s.eq(650, 715, y, bottom='sale el NH₃')

    # --- fila 3: ácido protonado + NH3 → ácido + NH4+ ---
    y = 570
    s.eq(25, 90, y)
    x = 190
    s.atom('kR', x - 50, y, 'R', align='r'); s.atom('kC', x, y, 'C'); s.bond('kR', 'kC')
    s.atom('kO', x, y - 52, 'O', lp='w'); s.atom('kOH', x + 40, y - 52, 'H', col='r')
    s.bond('kC', 'kO', 2); s.bond('kO', 'kOH', col='r'); s.charge('kO', '+', -125, 24)
    s.atom('kW', x + 50, y, 'O', col='b', lp='n s'); s.bond('kC', 'kW', col='b')
    s.atom('kWh', x + 90, y, 'H', col='b'); s.bond('kW', 'kWh', col='b')
    s.plus(320, y)
    s.atom('n', 380, y - 40, 'N', lp='w')
    s.atom('na', 380, y - 80, 'H'); s.atom('nb', 412, y - 20, 'H'); s.atom('nc', 380, y, 'H', col='b')
    s.bond('n', 'na'); s.bond('n', 'nb'); s.bond('n', 'nc', col='b')
    s.arrow(('lp', 'n', 'w', 17), 'kOH', bend=-0.5)
    s.arrow(('b', 'kO', 'kOH', 0.5), ('pt', x + 9, y - 37), bend=0.9)
    s.fwd(450, 520, y, bottom='desprotonación')
    # productos
    x = 620
    acyl_h(s, 'p', x, y)
    s.atom('pW', x + 50, y, 'O', col='b', lp='n s'); s.bond('pC', 'pW', col='b')
    s.atom('pWh', x + 90, y, 'H', col='b'); s.bond('pW', 'pWh', col='b')
    s.plus(750, y)
    s.atom('m', 820, y, 'N')
    s.atom('ma', 820, y - 40, 'H'); s.atom('mb', 785, y + 20, 'H'); s.atom('mc', 855, y + 20, 'H', col='b'); s.atom('md', 820, y + 42, 'H', col='r')
    for h in ('ma', 'mb'):
        s.bond('m', h)
    s.bond('m', 'mc', col='b'); s.bond('m', 'md', col='r'); s.charge('m', '+', -40, 26)
    s.text(820, y + 76, 'NH₄⁺', 'k', 14, italic=True)
    return s


if __name__ == '__main__':
    M.build(sys.argv[1:] or ['org1_saponificacion', 'org1_amida_acida'])
