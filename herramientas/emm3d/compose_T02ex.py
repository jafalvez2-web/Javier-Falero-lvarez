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
# EX-2: SEC de SLR1
fig, ax, yb = fig_for_image(f'{I}/ex_slr1_sec.jpg', 9, 2.7)
ims = union_crop([f('e2_gid1'), f('e2_slr1'), f('e2_complejo'), f('e2_e104')])
cols = [GRN, ORA, '#5d4037', '#777777']
ax.plot([729, 729], [70, 905], ':', color=GRN, lw=1.6, zorder=5); ax.text(734, 905, 'aquí saldría\nGID1 libre', color=GRN, fontsize=8, va='bottom', ha='left')
for k, ((x, y), c) in enumerate(zip([(731, 95), (827, 688), (720, 778), (786, 604)], cols)):
    ax.plot(x, y - 4, 'o', ms=17, mfc='white', mec=c, mew=2, zorder=6); ax.text(x, y - 4, str(k + 1), ha='center', va='center', color=c, fontsize=9.5, fontweight='bold', zorder=7)
row(fig, ims, ['1 · GID1 + GA (amarillo)\nsola: 13,4 mL', '2 · SLR1 28–112 sola:\n14,5 mL', '3 · complejo GID1·GA·SLR1:\nun solo pico, 13,3 mL', '4 · mezcla con SLR1 1–104:\nningún pico antes de 13,4 mL'],
    cols, [0.14, 0.38, 0.62, 0.86], yb - 0.015, 0.2, fs=8.5)
save(fig, f'{I}/c2_ex2_sec.jpg')
