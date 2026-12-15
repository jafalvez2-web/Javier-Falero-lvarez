"""Ejercicio 21 (completar el esquema): derivados del ácido 2-metilbutanoico.
python esquema_ej21.py"""
import os
from mec import png, FONT

H_ = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(H_, 'img')
PNG = os.path.join(os.path.dirname(H_), 'organica', 'apuntes', 'ejercicios', 'mecanismos')
K, B, R = '#111', '#1f4fd6', '#d01c1c'
W, Hh = 1560, 640
X = [260, 780, 1300]
Y = [130, 470]
o = []


def t(x, y, s, col=K, size=18, bold=False, italic=False, anchor='middle'):
    o.append(f'<text x="{x}" y="{y}" fill="{col}" font-size="{size}" text-anchor="{anchor}" '
             f'dominant-baseline="middle" font-family="{FONT}"'
             f'{" font-weight=\"bold\"" if bold else ""}{" font-style=\"italic\"" if italic else ""}>{s}</text>')


def box(x, y, formula, name, col=K, letter=None):
    if letter:
        t(x, y - 34, letter + ' =', B, 18, bold=True)
    t(x, y, formula, col, 19, bold=True)
    t(x, y + 28, name, col, 14, italic=True)


def arr(x1, y1, x2, y2, lab, col=K, side=1):
    o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{K}" stroke-width="2" marker-end="url(#ah)"/>')
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    for i, l in enumerate(lab):
        if y1 == y2:
            t(mx, my - 18 - 22 * (len(lab) - 1 - i), l, col if i == 0 else col, 16 if i == 0 else 13, bold=(i == 0))
        else:
            t(mx + 16, my - 11 * (len(lab) - 1) + 22 * i, l, col, 16 if i == 0 else 13, bold=(i == 0), anchor='start')


# compuestos
box(X[0], Y[0], 'CH₃CH₂CH(CH₃)–CO–O–CH(CH₃)CH₂CH₃', '2-metilbutanoato de butan-2-ilo (éster) · dado')
box(X[1], Y[0], 'CH₃CH₂CH(CH₃)–CO–NH₂', '2-metilbutanamida (amida)', B, 'G')
box(X[2], Y[0], 'CH₃CH₂CH(CH₃)–CO–Cl', 'cloruro de 2-metilbutanoílo', B, 'D')
box(X[0], Y[1], '[CH₃CH₂CH(CH₃)–CO]₂O', 'anhídrido 2-metilbutanoico · dado')
box(X[1], Y[1], 'CH₃CH₂CH(CH₃)–CO–Cl', 'cloruro de 2-metilbutanoílo · dado')
box(X[2], Y[1], 'CH₃CH₂CH(CH₃)–COOH', 'ácido 2-metilbutanoico · dado')
# flechas
arr(480, Y[0], 650, Y[0], ['NH₃ (dado)', '+ sale butan-2-ol'])
arr(1150, Y[0], 920, Y[0], ['E = NH₃ (2 eq)', '+ NH₄⁺Cl⁻'], B)
arr(X[2], Y[1] - 40, X[2], Y[0] + 50, ['Cl₂SO (dado)', '+ SO₂ + HCl'])
arr(X[1], Y[1] - 40, X[1], Y[0] + 50, ['A = NH₃ (2 eq)', '+ NH₄⁺Cl⁻'], B)
arr(X[0], Y[1] - 40, X[0], Y[0] + 50, ['F = butan-2-ol', 'CH₃CH(OH)CH₂CH₃', '+ sale ácido 2-metilbutanoico'], B)
arr(650, Y[1], 440, Y[1], ['C = CH₃CH₂CH(CH₃)COO⁻ Na⁺', '2-metilbutanoato de sodio · + NaCl'], B)
arr(910, Y[1], 1140, Y[1], ['B = H₂O', '+ HCl'], B)
t(20, 600, 'Todo son SNAc (menos el paso con Cl₂SO): el Nu entra en el C=O y sale el grupo saliente (Cl⁻, R–COO⁻ o R′O⁻). '
  'Siempre se baja en reactividad: cloruro > anhídrido > éster > amida.', R, 15, bold=True, anchor='start')

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{Hh}" viewBox="0 0 {W} {Hh}">'
       f'<defs><marker id="ah" markerWidth="12" markerHeight="10" refX="11" refY="5" orient="auto">'
       f'<path d="M0,0 L12,5 L0,10 z" fill="{K}"/></marker></defs>'
       f'<rect width="100%" height="100%" fill="white"/>' + ''.join(o) + '</svg>')
if __name__ == '__main__':
    sv = os.path.join(IMG, 'ej21_esquema.svg')
    open(sv, 'w', encoding='utf-8').write(svg)
    png(sv, os.path.join(PNG, 'ej21_esquema.png')); print('ok')
