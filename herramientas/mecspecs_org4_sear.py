"""SEAr con un ejemplo real: bromación del benceno (Br2 / AlBr3), diap. 37.
python mecspecs_org4_sear.py"""
import os, sys, math
from mec import Scene, png

H_ = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(H_, 'img')
PNG = os.path.join(os.path.dirname(H_), 'organica', 'apuntes', 'bloque4_SEAr', 'mecanismos')
R = 38


def benzene(s, p, cx, cy, double=(0, 2, 4), H=False):
    s.ring(p, cx, cy, R=R, a0=-90, double=double)
    if H:
        s.atom(p + 'H', cx, cy - R - 30, 'H'); s.bond(p + '0', p + 'H')


def sigma(s, p, cx, cy, double, plus_at):
    """complejo sigma: C0 (arriba) sp3 con H y Br; carga + en el vértice plus_at"""
    s.ring(p, cx, cy, R=R, a0=-90, double=double)
    s.atom(p + 'H', cx - 24, cy - R - 26, 'H'); s.bond(p + '0', p + 'H')
    s.atom(p + 'Br', cx + 26, cy - R - 26, 'Br', col='b', lp='n e'); s.bond(p + '0', p + 'Br', col='b')
    t = math.radians(-90 + 60 * plus_at)
    s.circ_charge(cx + (R + 15) * math.cos(t), cy + (R + 15) * math.sin(t), '+')


def org4_bromacion():
    s = Scene()
    # ---------- 0) reacción global ----------
    y = 70
    benzene(s, 'g', 60, y)
    s.plus(125, y); s.text(165, y, 'Br₂', 'b', 18)
    s.fwd(200, 290, y); s.text(245, y - 17, 'AlBr₃ (cat.)', 'r', 14)
    benzene(s, 'p', 350, y)
    s.atom('pBr', 350, y - R - 30, 'Br', col='b'); s.bond('p0', 'pBr', col='b')
    s.plus(415, y); s.text(460, y, 'HBr', 'k', 18)
    s.text(0, y - 75, '0) Reacción global', 'r', 15, anchor='start', bold=True)

    # ---------- 1) formación del electrófilo ----------
    y = 250
    s.text(0, y - 70, '1) Se forma el electrófilo Br⁺ (el AlBr₃ es un ácido de Lewis)', 'r', 15, anchor='start', bold=True)
    s.atom('Ba', 50, y, 'Br', col='b', lp='n s w')
    s.atom('Bb', 115, y, 'Br', col='b', lp='n s e'); s.bond('Ba', 'Bb', col='b')
    s.plus(185, y)
    s.atom('Al', 245, y, 'AlBr₃', col='r', align='l')
    s.arrow(('lp', 'Bb', 'e', 20), 'Al', bend=0.55)
    s.arrow(('b', 'Ba', 'Bb'), ('pt', 118, y + 26), bend=-0.9)
    s.eq(345, 425, y)
    s.atom('E', 480, y, 'Br', col='b', lp='n s w', charge='+', cpos='ne')
    s.text(480, y + 42, 'electrófilo', 'b', 13)
    s.plus(545, y)
    s.atom('Al4', 590, y, 'AlBr₄', col='r', align='l')
    s.circ_charge(646, y - 18, '-')

    # ---------- 2) ataque del anillo + complejo sigma ----------
    y = 500
    s.text(0, y - 125, '2) El anillo (nucleófilo) ataca al Br⁺ → complejo σ (3 formas resonantes)', 'r', 15, anchor='start', bold=True)
    benzene(s, 'A', 60, y, H=True)
    s.plus(130, y)
    s.atom('E2', 180, y - 20, 'Br', col='b', lp='n s e', charge='+', cpos='ne')
    s.arrow(('b', 'A0', 'A1', 0.55), 'E2', bend=0.45)
    s.text(60, y + 62, 'nucleófilo', 'k', 13)
    s.eq(225, 300, y)
    xs = [385, 560, 735]
    s.bracket(325, y - 100, 805, y + 70)
    sigma(s, 'S', xs[0], y, (2, 4), 1)
    s.arrow(('b', 'S2', 'S3'), ('b', 'S1', 'S2'), bend=0.55)
    s.text(xs[0] + 85, y, '↔', 'k', 22)
    sigma(s, 'T', xs[1], y, (1, 4), 3)
    s.arrow(('b', 'T4', 'T5'), ('b', 'T3', 'T4'), bend=0.55)
    s.text(xs[1] + 85, y, '↔', 'k', 22)
    sigma(s, 'U', xs[2], y, (1, 3), 5)
    s.text(xs[1], y + 92, 'complejo σ (ion arenio): ha perdido la aromaticidad', 'k', 13, bold=True)

    # ---------- 3) pérdida de H+ ----------
    s.atom('Bx', 905, y - 120, 'Br', col='r', lp='n w s', charge='-', cpos='ne')
    s.atom('Alx', 945, y - 120, 'AlBr₃', col='r', align='l'); s.bond('Bx', 'Alx', col='r')
    s.arrow(('lp', 'Bx', 'w', 20), 'UH', bend=-0.4)
    s.arrow(('b', 'U0', 'UH', 0.55), ('b', 'U5', 'U0', 0.45), bend=-0.9)

    y = 780
    s.text(0, y - 105, '3) El AlBr₄⁻ quita el H⁺ → el anillo recupera la aromaticidad', 'r', 15, anchor='start', bold=True)
    s.fwd(20, 130, y, top='– H⁺')
    benzene(s, 'P', 200, y)
    s.atom('PBr', 200, y - R - 30, 'Br', col='b', lp='n e w'); s.bond('P0', 'PBr', col='b')
    s.text(200, y + 62, 'bromobenceno', 'k', 14, bold=True)
    s.plus(275, y)
    s.atom('HH', 320, y, 'H'); s.atom('HB', 365, y, 'Br', col='r', lp='n s e'); s.bond('HH', 'HB')
    s.plus(425, y)
    s.text(475, y, 'AlBr₃', 'r', 18)
    s.text(475, y + 32, 'catalizador recuperado', 'r', 13)
    return s


F = {'org4_bromacion': org4_bromacion}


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
