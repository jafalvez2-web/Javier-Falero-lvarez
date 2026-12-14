"""Condensación de Claisen: 2 acetato de etilo + NaOEt -> acetoacetato de etilo (Serie 4, ej. 18a).
python mecspecs_org_claisen.py"""
import os
from mec import Scene, png

H_ = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(H_, 'img')
PNG = os.path.join(os.path.dirname(H_), 'organica', 'apuntes', 'ejercicios', 'mecanismos')


def tail(s, p, x, y, col='k', Olp='n s'):
    """–C(=O)–O–CH2CH3 con el C del carbonilo en (x, y)"""
    s.atom(p + 'C', x, y, 'C', col=col)
    s.atom(p + 'O', x, y - 52, 'O', col=col, lp='w e'); s.bond(p + 'C', p + 'O', 2, col=col)
    s.atom(p + 'Oe', x + 52, y, 'O', col=col, lp=Olp); s.bond(p + 'C', p + 'Oe', col=col)
    s.atom(p + 'Et', x + 98, y, 'CH₂CH₃', col=col, align='l'); s.bond(p + 'Oe', p + 'Et', col=col)


def ethoxide(s, p, x, y, lp='w n s', cpos='ne'):
    s.atom(p, x, y, 'O', lp=lp, charge='-', cpos=cpos)
    s.atom(p + 'Et', x + 46, y, 'CH₂CH₃', align='l'); s.bond(p, p + 'Et')


def org_claisen(snac=False):
    s = Scene()
    # ---------- paso 1: enolato
    y = 120
    t1 = ('PASO PREVIO · formar el nucleófilo: el EtO⁻ quita un H del C α → enolato' if snac else
          '1) El EtO⁻ (base) quita un H del C α → enolato (nucleófilo)')
    s.text(0, 25, t1, 'r', 15, anchor='start', bold=True)
    x = 80
    s.atom('a', x, y, 'C', col='b')
    s.atom('aH1', x - 44, y, 'H', col='b'); s.bond('aH1', 'a', col='b')
    s.atom('aH2', x, y - 44, 'H', col='b'); s.bond('a', 'aH2', col='b')
    s.atom('aH3', x, y + 44, 'H', col='b'); s.bond('a', 'aH3', col='b')
    tail(s, 'at', x + 52, y, col='b'); s.bond('a', 'atC', col='b')
    s.text(x + 120, y + 70, 'acetato de etilo', 'b', 13, italic=True)
    ethoxide(s, 'B', x + 40, y + 120, lp='w n s', cpos='sw')
    s.arrow(('lp', 'B', 'n', 18), 'aH3', bend=-0.35)
    s.arrow(('b', 'a', 'aH3', 0.55), ('pt', x + 12, y + 14), bend=0.9)
    s.eq(370, 440, y)
    # enolato: dos formas resonantes
    x2 = 520
    s.atom('e', x2, y, 'C', col='b', lp='s', charge='-', cpos='sw')
    s.atom('eH1', x2 - 44, y, 'H', col='b'); s.bond('eH1', 'e', col='b')
    s.atom('eH2', x2, y - 44, 'H', col='b'); s.bond('e', 'eH2', col='b')
    tail(s, 'et', x2 + 52, y, col='b')
    s.bond('e', 'etC', col='b')
    s.text(x2 + 120, y + 70, 'enolato (carbanión)', 'b', 13, italic=True)
    s.plus(x2 + 290, y); s.text(x2 + 350, y, 'EtOH', 'k', 17)
    s.text(x2 + 230, y + 100, 'la carga ⊖ está deslocalizada entre el C α y el O (resonancia)', 'b', 12)

    # ---------- paso 2: ataque al C=O de otra molécula de éster
    y2 = 400
    if snac:
        s.text(0, y2 - 120, 'SNAc 1) Adición: el C⁻ (nucleófilo) ataca al C=O del otro éster → intermedio tetraédrico', 'r', 15, anchor='start', bold=True)
    else:
        s.text(0, y2 - 120, '2) El C⁻ del enolato ataca al C=O de otro acetato de etilo (como en la SNAc)', 'r', 15, anchor='start', bold=True)
    x = 80
    s.atom('n', x, y2, 'C', col='b', lp='s', charge='-', cpos='sw')
    s.atom('nH1', x - 44, y2, 'H', col='b'); s.bond('nH1', 'n', col='b')
    s.atom('nH2', x, y2 - 44, 'H', col='b'); s.bond('n', 'nH2', col='b')
    tail(s, 'nt', x + 52, y2, col='b'); s.bond('n', 'ntC', col='b')
    # segundo éster (negro), a la derecha
    x3 = 440
    s.atom('m', x3 - 52, y2, 'H₃C', align='r')
    tail(s, 'mt', x3, y2); s.bond('m', 'mtC')
    s.arrow(('lp', 'n', 's', 18), ('pt', x3 - 4, y2 + 16), bend=0.35)
    s.arrow(('b', 'mtC', 'mtO', 0.45), ('pt', x3 - 9, y2 - 44), bend=1.2)
    s.eq(640, 700, y2)
    # intermedio tetraédrico
    xt = 820
    s.atom('tM', xt - 52, y2, 'H₃C', align='r')
    s.atom('tC', xt, y2, 'C'); s.bond('tM', 'tC')
    s.atom('tO', xt, y2 - 52, 'O', lp='w n e', charge='-', cpos='ne'); s.bond('tC', 'tO')
    s.atom('tOe', xt, y2 + 52, 'O', lp='w e'); s.bond('tC', 'tOe')
    s.atom('tEt', xt, y2 + 100, 'CH₂CH₃'); s.bond('tOe', 'tEt')
    s.atom('tA', xt + 56, y2, 'CH₂', col='b'); s.bond('tC', 'tA', col='b')
    tail(s, 'tt', xt + 112, y2, col='b'); s.bond('tA', 'ttC', col='b')
    s.text(xt + 40, y2 + 150, 'intermedio tetraédrico', 'k', 13, italic=True)
    # flechas de la eliminación (paso 3)
    s.arrow(('lp', 'tO', 'w', 18), ('b', 'tO', 'tC', 0.55), bend=-0.9)
    s.arrow(('b', 'tC', 'tOe', 0.5), ('pt', xt - 12, y2 + 44), bend=-0.9)

    # ---------- paso 3: sale EtO⁻
    y3 = 700
    if snac:
        s.text(0, y3 - 105, 'SNAc 2) Eliminación: se vuelve a formar el C=O y sale EtO⁻ (grupo saliente)', 'r', 15, anchor='start', bold=True)
    else:
        s.text(0, y3 - 105, '3) Se vuelve a formar el C=O y sale EtO⁻ (grupo saliente) → acetoacetato de etilo', 'r', 15, anchor='start', bold=True)
    s.eq(20, 90, y3)
    xp = 200
    s.atom('pM', xp - 52, y3, 'H₃C', align='r')
    s.atom('pC', xp, y3, 'C'); s.bond('pM', 'pC')
    s.atom('pO', xp, y3 - 52, 'O', lp='w e'); s.bond('pC', 'pO', 2)
    s.atom('pA', xp + 56, y3, 'C', col='b'); s.bond('pC', 'pA', col='b')
    s.atom('pAH1', xp + 56, y3 - 44, 'H', col='b'); s.bond('pA', 'pAH1', col='b')
    s.atom('pAH2', xp + 56, y3 + 44, 'H', col='b'); s.bond('pA', 'pAH2', col='b')
    tail(s, 'pt', xp + 112, y3, col='b'); s.bond('pA', 'ptC', col='b')
    s.plus(xp + 380, y3)
    s.text(xp + 440, y3, 'EtO⁻', 'k', 18)
    if snac:
        s.text(xp + 400, y3 + 70, 'acetoacetato de etilo (3-oxobutanoato de etilo)', 'k', 13, italic=True)
        s.text(0, y3 + 160, 'Global:  2 CH₃COOCH₂CH₃  —(NaOEt / EtOH)→  CH₃COCH₂COOCH₂CH₃  +  CH₃CH₂OH', 'r', 15, anchor='start', bold=True)
        s.text(0, y3 + 200, '• Es una SNAc (adición–eliminación) en la que el nucleófilo es un C (enolato): por eso se forma un enlace C–C nuevo.', 'b', 13, anchor='start')
        s.text(0, y3 + 228, '• El EtO⁻ que sale es la misma base del principio: se recupera.', 'b', 13, anchor='start')
        return s
    s.plus(xp + 120, y3 + 105)
    ethoxide(s, 'L', xp + 160, y3 + 105, lp='w n s', cpos='ne')
    s.text(xp + 400, y3 + 70, 'acetoacetato de etilo (3-oxobutanoato de etilo)', 'k', 13, italic=True)

    # ---------- paso 4: desprotonación (motor de la reacción) y H3O+
    y4 = 1010
    s.text(0, y4 - 115, '4) El EtO⁻ quita un H del CH₂ entre los dos C=O (muy ácido, pKa ≈ 11) → empuja el equilibrio', 'r', 15, anchor='start', bold=True)
    s.arrow(('lp', 'L', 'w', 18), 'pAH2', bend=-0.3)
    s.arrow(('b', 'pA', 'pAH2', 0.5), ('pt', xp + 44, y3 + 14), bend=0.9)
    s.eq(20, 90, y4)
    xq = 200
    s.atom('qM', xq - 52, y4, 'H₃C', align='r')
    s.atom('qC', xq, y4, 'C'); s.bond('qM', 'qC')
    s.atom('qO', xq, y4 - 52, 'O', lp='w e'); s.bond('qC', 'qO', 2)
    s.atom('qA', xq + 56, y4, 'C', col='b', lp='s', charge='-', cpos='sw'); s.bond('qC', 'qA', col='b')
    s.atom('qAH', xq + 56, y4 - 44, 'H', col='b'); s.bond('qA', 'qAH', col='b')
    tail(s, 'qt', xq + 112, y4, col='b'); s.bond('qA', 'qtC', col='b')
    s.text(xq + 90, y4 + 70, 'enolato muy estable (⊖ repartido entre los dos C=O)', 'b', 13, italic=True)
    s.plus(xq + 370, y4); s.text(xq + 420, y4, 'EtOH', 'k', 17)
    s.fwd(xq + 470, xq + 570, y4, top='H₃O⁺')
    s.text(xq + 590, y4, 'acetoacetato de etilo', 'k', 15, anchor='start', bold=True)
    s.text(0, y4 + 130, 'Global:  2 CH₃COOCH₂CH₃  —(1) NaOEt / EtOH;  2) H₃O⁺)→  CH₃COCH₂COOCH₂CH₃  +  CH₃CH₂OH', 'r', 15, anchor='start', bold=True)
    return s


if __name__ == '__main__':
    os.makedirs(IMG, exist_ok=True); os.makedirs(PNG, exist_ok=True)
    sv = os.path.join(IMG, 'org_claisen.svg')
    open(sv, 'w', encoding='utf-8').write(org_claisen().svg())
    png(sv, os.path.join(PNG, 'org_claisen.png'))
    sv = os.path.join(IMG, 'org_claisen_snac.svg')
    open(sv, 'w', encoding='utf-8').write(org_claisen(snac=True).svg())
    png(sv, os.path.join(PNG, 'org_claisen_snac.png')); print('ok')
