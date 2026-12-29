# Solución del propuesto de ESI (hPBGD): figura original con los picos numerados + la enzima en 3D en cada estado.
import sys
from comp import *
R, I = sys.argv[1], sys.argv[2]; f = lambda n: f'{R}/{n}.png'
def marks(ax, pts, cols, labs):
    for (x, y), c, t in zip(pts, cols, labs):
        ax.plot(x, y, 'o', ms=15, mfc='white', mec=c, mew=2, zorder=6); ax.text(x, y, t, ha='center', va='center', color=c, fontsize=9, fontweight='bold', zorder=7)
cols = ['#555555', '#8d4e1f', '#2e9d5b']
fig, ax, yb = fig_for_image(f'{I}/pr_pbgd_esi.jpg', 8, 2.6)
marks(ax, [(378, 202), (474, 66), (566, 24), (563, 288)], [cols[0], cols[1], cols[2], cols[2]], ['1', '2', '3', '3'])
row(fig, union_crop([f('pb_apo'), f('pb_holo'), f('pb_es2')]),
    ['1 · E$_{apo}$: la enzima sola,\nsin cofactor (Cys261 en amarillo)', '2 · E$_{holo}$: + cofactor (2 anillos,\nmarrón) unido a la Cys261: +418 Da', '3 · ES$_2$: + 2 anillos de sustrato\n(verde), +210 Da cada uno; R173W\n(rojo) se queda atascada aquí'],
    cols, [0.17, 0.5, 0.83], yb - 0.01, 0.24, fs=8.5)
save(fig, f'{I}/c2_pbgd.jpg')
