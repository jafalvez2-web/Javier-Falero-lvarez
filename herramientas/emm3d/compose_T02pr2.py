# Soluciones de los propuestos P3–P5 del Tema 2 con las figuras recortadas (solo los paneles de este tema).
import sys
from comp import *
R, I = sys.argv[1], sys.argv[2]; f = lambda n: f'{R}/{n}.png'
def marks(ax, pts, cols, nums):
    for (x, y), c, n in zip(pts, cols, nums):
        ax.plot(x, y, 'o', ms=15, mfc='white', mec=c, mew=2, zorder=6); ax.text(x, y, str(n), ha='center', va='center', color=c, fontsize=9, fontweight='bold', zorder=7)
# P3 CD2AP DLS
ims = union_crop([f('p4_wt'), f('p4_agg')])
fig, ax, yb = fig_for_image(f'{I}/pr_cd2ap_ab.jpg', 9, 2.4)
marks(ax, [(310, 300), (448, 95), (1212, 262), (1352, 135)], ['#222222', '#222222', '#c62828', '#c62828'], [1, 2, 1, 2])
row(fig, ims, ['1 · pico pequeño (≈ 8–10 nm): los oligómeros\nde CD2AP, casi toda la proteína', '2 · pico grande (≈ 60–80 nm): unos pocos\nagregados que dominan la luz (∝ d⁶)'], ['#222222', '#c62828'], [0.3, 0.72], yb - 0.01, 0.3, fs=8.8)
save(fig, f'{I}/c2_p4_dls.jpg')
# P4 CysHv
fig, ax, yb = fig_for_image(f'{I}/pr_cyshv_ac.jpg', 8.5, 2.4)
marks(ax, [(400, 62), (310, 220)], ['#1a237e', '#c62828'], [1, 2])
row(fig, union_crop([f('p5_mono'), f('p5_dim')]), ['1 · monómero (una cadena)', '2 · dímero: dos cadenas (rojo y rosa) unidas\nsin puentes disulfuro entre ellas'],
    ['#1a237e', '#c62828'], [0.3, 0.7], yb - 0.01, 0.26, fs=8.8)
save(fig, f'{I}/c2_p5.jpg')
# P5 IgE
fig, ax, yb = fig_for_image(f'{I}/pr_ige_cd.jpg', 8, 2.5); cols = ['#222222', '#d62728', '#1f3fd1', '#2ca02c']
marks(ax, [(195, 112), (360, 92), (290, 44), (240, 72)], cols, [1, 2, 3, 4])
row(fig, union_crop([f(n) for n in ['p6_base', 'p6_56', 'p6_80', 'p6_ft']]),
    ['1 · sin tratar:\nanticuerpos sueltos', '2 · 56 °C: oligómeros\npequeños', '3 · 80 °C: oligómeros\ny algún agregado', '4 · congelación: sueltos,\ncomo el control'],
    cols, [0.125, 0.375, 0.625, 0.875], yb - 0.01, 0.2, fs=8)
save(fig, f'{I}/c2_p6.jpg')
