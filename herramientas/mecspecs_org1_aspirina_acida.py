"""Síntesis de la aspirina con CATÁLISIS ÁCIDA (H⁺ en rojo). python mecspecs_org1_aspirina_acida.py"""
import os, sys
from mec import Scene, png
from mecspecs_org1 import acetyl_left, salicyl_ring

H_ = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(H_, 'img')
PNG = os.path.join(os.path.dirname(H_), 'organica', 'apuntes', 'bloque1_SNAc', 'mecanismos')


def anhydride(s, p, x, y, protonated=False):
    """anhídrido acético; x = C del acetilo izquierdo. Si protonated: el O del C=O derecho lleva H⁺ (rojo)"""
    acetyl_left(s, p + '1', x, y)
    s.atom(p + 'Ob', x + 35, y + 20, 'O', lp='sw se'); s.bond(p + '1c', p + 'Ob')
    s.atom(p + 'C', x + 70, y, '')
    s.atom(p + 'O', x + 70, y - 46, 'O', lp='w' if protonated else 'w e', charge='+' if protonated else None, cpos='nw')
    s.atom(p + 'M', x + 105, y + 20, '')
    s.bond(p + 'Ob', p + 'C'); s.bond(p + 'C', p + 'O', 2); s.bond(p + 'C', p + 'M')
    if protonated:
        s.atom(p + 'H', x + 108, y - 68, 'H', col='r'); s.bond(p + 'O', p + 'H', col='r')


def tetra(s, p, x, y, phenolH, bridgeH):
    """intermedio tetraédrico. Arriba OH (H rojo, del catalizador); izq. O puente (al acetilo); dcha. O del fenol (azul)"""
    acetyl_left(s, p + 'a', x - 85, y)
    s.atom(p + 'Ob', x - 42, y, 'O', lp='sw' if bridgeH else 'n s', charge='+' if bridgeH else None, cpos='nw')
    s.bond(p + 'ac', p + 'Ob'); s.bond(p + 'Ob', p + 'C') if False else None
    s.atom(p + 'C', x, y, ''); s.bond(p + 'Ob', p + 'C')
    s.atom(p + 'Ot', x, y - 48, 'O', lp='w n'); s.bond(p + 'C', p + 'Ot')
    s.atom(p + 'Ht', x + 38, y - 66, 'H', col='r'); s.bond(p + 'Ot', p + 'Ht', col='r')
    s.atom(p + 'M', x, y + 40, ''); s.bond(p + 'C', p + 'M')
    s.atom(p + 'O', x + 42, y, 'O', col='b', lp='s' if phenolH else 'n s', charge='+' if phenolH else None, cpos='se')
    s.bond(p + 'C', p + 'O', col='b')
    if phenolH:
        s.atom(p + 'H', x + 42, y - 42, 'H', col='b'); s.bond(p + 'O', p + 'H', col='b')
    if bridgeH:
        s.atom(p + 'Hb', x - 42, y + 44, 'H', col='b'); s.bond(p + 'Ob', p + 'Hb', col='b')
    salicyl_ring(s, p, x + 42, y)


def org1_aspirina_acida():
    s = Scene()
    # ---- 1) protonación del C=O del anhídrido
    y = 130
    s.text(0, 30, '1) El H⁺ protona el O del C=O: el C se vuelve mucho más electrófilo', 'r', 15, anchor='start', bold=True)
    anhydride(s, 'a', 75, y)
    s.text(110, y + 62, 'anhídrido acético', 'k', 13, italic=True)
    s.plus(230, y)
    s.atom('Hp', 270, y - 40, 'H', col='r', charge='+', cpos='ne')
    s.arrow(('lp', 'aO', 'e', 17), 'Hp', bend=-0.4)
    s.eq(320, 390, y, bottom='Int. prot.')
    anhydride(s, 'b', 470, y, protonated=True)
    s.text(505, y + 62, 'C=O protonado', 'r', 13, italic=True)

    # ---- 2) ataque del OH del salicílico
    s.plus(650, y)
    s.atom('sO', 700, y, 'O', col='b', lp='w n')
    s.atom('sH', 700, y + 40, 'H', col='b'); s.bond('sO', 'sH', col='b')
    salicyl_ring(s, 's', 700, y)
    s.text(775, y - 62, 'ácido salicílico', 'b', 13, italic=True)
    s.arrow(('lp', 'sO', 'w', 17), ('pt', 547, y + 10), bend=0.5)
    s.arrow(('b', 'bC', 'bO', 0.45), ('pt', 532, y - 36), bend=1.2)

    y2 = 400
    s.text(0, y2 - 120, '2) Ataque nucleófilo del OH del fenol → intermedio tetraédrico', 'r', 15, anchor='start', bold=True)
    s.eq(40, 110, y2, bottom='ataque')
    x2 = 290
    tetra(s, 'i', x2, y2, phenolH=True, bridgeH=False)
    s.text(x2 + 20, y2 + 135, 'intermedio tetraédrico', 'b', 13, italic=True)
    s.eq(560, 640, y2, bottom='Int. prot.')
    s.text(600, y2 - 40, 'el H pasa al O puente', 'b', 12, italic=True)
    x3 = 820
    tetra(s, 'j', x3, y2, phenolH=False, bridgeH=True)
    s.text(x3 + 20, y2 + 135, 'ahora el grupo saliente es CH₃COOH (neutro)', 'b', 13, italic=True)

    # ---- 3) eliminación
    y3 = 740
    s.text(0, y3 - 120, '3) El par del OH vuelve a formar el C=O y sale ácido acético', 'r', 15, anchor='start', bold=True)
    s.arrow(('lp', 'jOt', 'w', 18), ('b', 'jOt', 'jC', 0.6), bend=-0.6)
    s.arrow(('b', 'jC', 'jOb', 0.5), ('pt', x3 - 30, y2 + 14), bend=0.9)
    s.eq(40, 110, y3, bottom='sale CH₃COOH')
    # aspirina protonada
    acetyl_left(s, 'pa', 220, y3, olp='w')
    s.charge('pao', '+', 'nw')
    s.atom('paH', 258, y3 - 68, 'H', col='r'); s.bond('pao', 'paH', col='r')
    s.atom('pO', 262, y3, 'O', col='b', lp='n s'); s.bond('pac', 'pO', col='b')
    salicyl_ring(s, 'p', 262, y3)
    s.plus(430, y3)
    # ácido acético (el H azul viene del fenol)
    s.atom('am', 470, y3 + 20, ''); s.atom('ac', 505, y3, ''); s.atom('ao', 505, y3 - 46, 'O', lp='w e')
    s.atom('aO', 540, y3 + 20, 'O', lp='n s'); s.atom('aH', 580, y3 + 20, 'H', col='b')
    s.bond('am', 'ac'); s.bond('ac', 'ao', 2); s.bond('ac', 'aO'); s.bond('aO', 'aH', col='b')
    s.text(520, y3 + 62, 'ácido acético', 'k', 13, italic=True)
    # base que quita el H⁺
    s.atom('B', 380, y3 - 80, 'A', lp='w', charge='-', cpos='ne')
    s.arrow(('lp', 'B', 'w', 17), 'paH', bend=0.35)
    s.arrow(('b', 'pao', 'paH', 0.5), ('pt', 224, y3 - 64), bend=-0.9)

    # ---- 4) desprotonación
    y4 = 990
    s.text(0, y4 - 115, '4) Se quita el H⁺ del C=O → aspirina, y el catalizador se recupera', 'r', 15, anchor='start', bold=True)
    s.eq(40, 110, y4, bottom='Int. prot.')
    acetyl_left(s, 'fa', 220, y4)
    s.atom('fO', 262, y4, 'O', col='b', lp='n s'); s.bond('fac', 'fO', col='b')
    salicyl_ring(s, 'f', 262, y4)
    s.text(300, y4 + 120, 'aspirina (ácido acetilsalicílico)', 'b', 13, italic=True)
    s.plus(430, y4)
    s.text(500, y4, 'H–A', 'r', 18)
    s.text(500, y4 + 26, '(se recupera)', 'r', 12)
    s.text(0, y4 + 175, 'Global: ácido salicílico + anhídrido acético  →(H⁺)  aspirina + ácido acético', 'r', 15, anchor='start', bold=True)
    return s


def build():
    os.makedirs(IMG, exist_ok=True); os.makedirs(PNG, exist_ok=True)
    n = 'org1_aspirina_acida'
    sv = os.path.join(IMG, n + '.svg')
    open(sv, 'w', encoding='utf-8').write(org1_aspirina_acida().svg())
    png(sv, os.path.join(PNG, n + '.png')); print('ok', n)


if __name__ == '__main__':
    build()
