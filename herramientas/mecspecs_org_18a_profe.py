"""Serie 4, ej. 18 a) tal como lo hizo el profesor:
acetato de etilo + NaOH -> enolato;  enolato + cloruro de acetilo (SNAc) -> acetoacetato de etilo.
python mecspecs_org_18a_profe.py"""
import os
from mec import png, Scene
from mecspecs_org_claisen import tail, IMG, PNG


def org_18a_profe():
    s = Scene()
    # ---------- paso 1: el OH- quita un H del C alfa
    y = 120
    s.text(0, 25, '1) El OH⁻ (base) quita un H del C α del éster → enolato (nucleófilo)', 'r', 15, anchor='start', bold=True)
    x = 80
    s.atom('a', x, y, 'C')
    s.atom('aH1', x - 44, y, 'H'); s.bond('aH1', 'a')
    s.atom('aH2', x, y - 44, 'H'); s.bond('a', 'aH2')
    s.atom('aH3', x, y + 44, 'H'); s.bond('a', 'aH3')
    tail(s, 'at', x + 52, y); s.bond('a', 'atC')
    s.text(x + 120, y + 70, 'acetato de etilo', 'k', 13, italic=True)
    s.atom('B', x + 60, y + 125, 'O', col='b', lp='w n s', charge='-', cpos='sw')
    s.atom('BH', x + 104, y + 125, 'H', col='b'); s.bond('B', 'BH', col='b')
    s.text(x + 170, y + 125, '(Na⁺)', 'b', 15)
    s.arrow(('lp', 'B', 'n', 18), 'aH3', bend=-0.35)
    s.arrow(('b', 'a', 'aH3', 0.55), ('pt', x + 12, y + 14), bend=0.9)
    s.eq(370, 440, y)
    x2 = 520
    s.atom('e', x2, y, 'C', lp='s', charge='-', cpos='sw')
    s.atom('eH1', x2 - 44, y, 'H'); s.bond('eH1', 'e')
    s.atom('eH2', x2, y - 44, 'H'); s.bond('e', 'eH2')
    tail(s, 'et', x2 + 52, y); s.bond('e', 'etC')
    s.text(x2 + 120, y + 70, 'enolato (carbanión)', 'k', 13, italic=True)
    s.plus(x2 + 290, y); s.text(x2 + 345, y, 'H₂O', 'b', 17)
    s.plus(x2 + 395, y); s.text(x2 + 440, y, 'Na⁺', 'b', 17)

    # ---------- paso 2: SNAc sobre el cloruro de acetilo (adición)
    y2 = 420
    s.text(0, y2 - 125, '2) SNAc · adición: el C⁻ del enolato ataca al C=O del cloruro de acetilo → intermedio tetraédrico', 'r', 15, anchor='start', bold=True)
    kx = 150
    s.atom('kM', kx - 52, y2, 'H₃C', col='b', align='r')
    s.atom('kC', kx, y2, 'C', col='b'); s.bond('kM', 'kC', col='b')
    s.atom('kO', kx, y2 - 52, 'O', col='b', lp='w e'); s.bond('kC', 'kO', 2, col='b')
    s.atom('kCl', kx + 52, y2, 'Cl', col='b', lp='n s e'); s.bond('kC', 'kCl', col='b')
    s.text(kx - 50, y2 + 70, 'cloruro de acetilo', 'b', 13, italic=True)
    s.plus(kx + 140, y2)
    nx = 400
    s.atom('n', nx, y2, 'C', lp='w', charge='-', cpos='nw')
    s.atom('nH1', nx, y2 - 44, 'H'); s.bond('n', 'nH1')
    s.atom('nH2', nx, y2 + 44, 'H'); s.bond('n', 'nH2')
    tail(s, 'nt', nx + 52, y2); s.bond('n', 'ntC')
    s.arrow(('lp', 'n', 'w', 18), ('pt', kx + 6, y2 + 16), bend=0.55)
    s.arrow(('b', 'kC', 'kO', 0.45), ('pt', kx - 9, y2 - 44), bend=1.2)
    s.eq(670, 730, y2)
    xt = 860
    s.atom('tM', xt - 52, y2, 'H₃C', col='b', align='r')
    s.atom('tC', xt, y2, 'C', col='b'); s.bond('tM', 'tC', col='b')
    s.atom('tO', xt, y2 - 52, 'O', col='b', lp='w n e', charge='-', cpos='ne'); s.bond('tC', 'tO', col='b')
    s.atom('tCl', xt, y2 + 52, 'Cl', col='b', lp='w e s'); s.bond('tC', 'tCl', col='b')
    s.atom('tA', xt + 56, y2, 'CH₂'); s.bond('tC', 'tA')
    tail(s, 'tt', xt + 112, y2); s.bond('tA', 'ttC')
    s.text(xt + 90, y2 + 110, 'intermedio tetraédrico', 'k', 13, italic=True)
    s.arrow(('lp', 'tO', 'w', 18), ('b', 'tO', 'tC', 0.55), bend=-0.9)
    s.arrow(('b', 'tC', 'tCl', 0.5), ('pt', xt - 14, y2 + 40), bend=-0.9)

    # ---------- paso 3: eliminación, sale Cl-
    y3 = 720
    s.text(0, y3 - 105, '3) SNAc · eliminación: se vuelve a formar el C=O y sale Cl⁻ (buen grupo saliente)', 'r', 15, anchor='start', bold=True)
    s.eq(20, 90, y3)
    xp = 200
    s.atom('pM', xp - 52, y3, 'H₃C', col='b', align='r')
    s.atom('pC', xp, y3, 'C', col='b'); s.bond('pM', 'pC', col='b')
    s.atom('pO', xp, y3 - 52, 'O', col='b', lp='w e'); s.bond('pC', 'pO', 2, col='b')
    s.atom('pA', xp + 56, y3, 'CH₂'); s.bond('pC', 'pA')
    tail(s, 'pt', xp + 112, y3); s.bond('pA', 'ptC')
    s.text(xp + 150, y3 + 60, 'acetoacetato de etilo (3-oxobutanoato de etilo)', 'k', 13, italic=True)
    s.plus(xp + 390, y3)
    s.atom('X', xp + 440, y3, 'Cl', col='b', lp='w n s e', charge='-', cpos='ne')
    s.text(xp + 520, y3, '(+ Na⁺ → NaCl)', 'b', 15, anchor='start')

    s.text(0, y3 + 130, 'Global:  CH₃COOCH₂CH₃  —(1) NaOH;  2) CH₃COCl)→  CH₃COCH₂COOCH₂CH₃  +  NaCl  +  H₂O', 'r', 15, anchor='start', bold=True)
    s.text(0, y3 + 170, '• Lo azul es lo que aportan los reactivos: el OH⁻ en el paso 1 y el grupo acetilo (CH₃–C=O) del cloruro de acetilo.', 'b', 13, anchor='start')
    s.text(0, y3 + 198, '• Pasos 2–3 = SNAc sobre el cloruro de ácido, como las de clase, pero el nucleófilo es un C (enolato) → enlace C–C nuevo.', 'b', 13, anchor='start')
    return s


if __name__ == '__main__':
    sv = os.path.join(IMG, 'org_18a_profe.svg')
    open(sv, 'w', encoding='utf-8').write(org_18a_profe().svg())
    png(sv, os.path.join(PNG, 'org_18a_profe.png')); print('ok')
