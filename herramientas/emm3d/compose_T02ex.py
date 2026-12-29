# Figuras de las resoluciones de EX-1 y EX-2 del Tema 2: la gráfica del enunciado con lo que hay en la muestra debajo.
import sys
from comp import *
R, I = sys.argv[1], sys.argv[2]; f = lambda n: f'{R}/{n}.png'
BL, RD, GRN, ORA = '#1f3b73', '#c62828', '#2e7d32', '#ef6c00'
# EX-1: fluorescencia frente a T
fig, ax, yb = fig_for_image(f'{I}/ex_dic19_fluo.jpg', 7.5, 2.6); px = lambda T: 95 + (T - 270)*6.75
ims = union_crop([f('e1_plegada'), f('e1_mitad'), f('e1_agreg')])
row(fig, ims, ['≈ 285 K: dominios\nplegados y sueltos', '≈ 330 K: se despliegan y\nempiezan a pegarse', '≈ 365 K: agregados enormes\n(> 1 µm en el DLS)'], [BL, '#8e3b8e', RD], [0.18, 0.5, 0.82], yb - 0.015, 0.29, fs=9,
    sources=[(196, 160), (500, 318), (736, 452)], ax=ax)
save(fig, f'{I}/c2_ex1_fluo.jpg')
# EX-2: SEC de SLR1 (la gráfica del examen, calcada de la foto por fig_slr1_sec.py)
import json; Q = json.load(open('emm3d/slr1_sec_px.json'))
fig, ax, yb = fig_for_image(f'{I}/ex_slr1_sec.jpg', 9, 2.7)
ims = union_crop([f('e2_gid1'), f('e2_slr1'), f('e2_complejo'), f('e2_e104')])
cols = [GRN, ORA, '#5d4037', '#777777']
ax.plot([Q['linea_x']] * 2, [Q['gid1'][1] + 20, Q['linea_y1']], ':', color=GRN, lw=1.6, zorder=5)
def mk(p, k, c, ms=17, dy=-34, dx=0):
    p = (p[0] + dx, p[1])
    ax.plot(p[0], p[1] + dy, 'o', ms=ms, mfc='white', mec=c, mew=2, zorder=6); ax.text(p[0], p[1] + dy, str(k), ha='center', va='center', color=c, fontsize=9.5 if ms > 14 else 8, fontweight='bold', zorder=7)
for k, (key, c) in enumerate(zip(['gid1', 'm28', 'mixm', 'mixe'], cols)): mk(Q[key], k + 1, c, dx=70 if key == 'gid1' else 0, dy=0 if key == 'gid1' else -34)
mk(Q['bumph'], 1, GRN, 13, -26); mk(Q['bumpa'], 1, GRN, 13, -26)
row(fig, ims, ['1 · GID1 + GA (amarillo):\nsola, o la que sobra en una mezcla', '2 · SLR1 28–112 sola', '3 · complejo GID1·GA·SLR1:\nun solo pico', '4 · SLR1 1–104 y GID1\nsin unirse: picos solapados'],
    cols, [0.14, 0.38, 0.62, 0.86], yb - 0.015, 0.2, fs=8.5)
save(fig, f'{I}/c2_ex2_sec.jpg')
