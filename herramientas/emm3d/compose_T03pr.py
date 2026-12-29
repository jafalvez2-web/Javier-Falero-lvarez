# Figuras de las SOLUCIONES de los propuestos del Tema 3: figura original con números + lo que hay en la muestra, en 3D.
import sys
from comp import *
R, R2, I = sys.argv[1], sys.argv[2], sys.argv[3]; f = lambda n: f'{R}/{n}.png'; g = lambda n: f'{R2}/{n}.png'
def marks(ax, pts, cols, labs):
    for (x, y), c, t in zip(pts, cols, labs):
        ax.plot(x, y, 'o', ms=15, mfc='white', mec=c, mew=2, zorder=6); ax.text(x, y, t, ha='center', va='center', color=c, fontsize=9, fontweight='bold', zorder=7)
# P1
C = ['#1e88e5', '#555555', '#c62828']
fig, ax, yb = fig_for_image(f'{I}/pr3_cd1d_itf.jpg', 6.2, 2.0); marks(ax, [(62, 790), (205, 352), (505, 600)], C, ['1', '2', '3'])
row(fig, union_crop([f('p1_bind'), f('p1_none'), f('p1_mic')]), ['1 · curva de unión (Tween 20):\nuna molécula de detergente\n(azul) en el surco', '2 · sin cambio (desoxicolato):\nel detergente no se une;\nlos Trp (rosa), igual', '3 · LDAO: nada hasta la CMC;\nentonces, las micelas\nperturban la proteína'],
    C, [0.17, 0.5, 0.83], yb - 0.01, 0.26, fs=8)
save(fig, f'{I}/c3_p1.jpg')
# P2
C = ['#4a148c', '#37474f', '#00897b']
fig, ax, yb = fig_for_image(f'{I}/pr3_srsf1_cd.jpg', 8, 2.0); marks(ax, [(145, 67), (145, 267), (145, 467), (145, 667), (145, 867)], [C[0], C[1], C[2], C[2], C[1]], ['1', '2', '3', '3', '2'])
row(fig, union_crop([f('p2_free'), f('p2_rrm'), f('p2_rs')]), ['1 · ARN libre: extremos\n(amarillo y rojo) a media\ndistancia, E ≈ 0,45', '2 · con los RRM (o pSRSF1):\nel ARN se estira un poco,\nE ≈ 0,41', '3 · con el dominio RS (o SRSF1):\nel ARN se compacta, los\nextremos se acercan, E ≈ 0,7–0,8'],
    C, [0.17, 0.5, 0.83], yb - 0.01, 0.24, fs=8.5)
save(fig, f'{I}/c3_p2.jpg')
# P3
C = ['#c62828', '#ef6c00', '#6d4c41']
fig, ax, yb = fig_for_image(f'{I}/pr3_vp6_abc.jpg', 7.2, 2.1); marks(ax, [(470, 150), (567, 78), (640, 48)], C, ['1', '2', '3'])
row(fig, union_crop([f('p3_nat'), f('p3_int'), f('p3_agg')]), ['1 · < 45 °C: plegada,\ncon su lámina β', '2 · meseta 60–68 °C: intermediario,\nha perdido parte de la lámina', '3 · > 80 °C: desplegada\ny agregada (no vuelve)'],
    C, [0.17, 0.5, 0.83], yb - 0.01, 0.24, fs=8.5)
save(fig, f'{I}/c3_p3.jpg')
# P4
C = ['#222222', '#2e7d32']
fig, ax, yb = fig_for_image(f'{I}/pr3_bsa.jpg', 7.5, 2.2); marks(ax, [(322, 45), (322, 318), (1030, 972), (1030, 828)], [C[0], C[1], C[0], C[1]], ['1', '2', '1', '2'])
row(fig, union_crop([g('a_bsa'), g('a_bsa_eup')]), ['1 · BSA sola: los Trp emiten;\nhélices α (CD)', '2 · BSA + eupatorina (verde) en el bolsillo del\nTrp213: complejo, el Trp emite menos;\ncon mucha eupatorina, algo menos de hélice'],
    C, [0.3, 0.7], yb - 0.01, 0.28, fs=8.5)
save(fig, f'{I}/c3_p4.jpg')
# P5
C = ['#e53935', '#8a4b1f']
fig, ax, yb = fig_for_image(f'{I}/pr3_cyc_cd.jpg', 6.2, 2.1); marks(ax, [(200, 60), (140, 330)], C, ['1', '2'])
row(fig, union_crop([f('p5_hel'), f('p5_hem')]), ['1 · UV lejano: las hélices α\n(rojo); Lys8 y Lys53, en amarillo', '2 · visible: el hemo (marrón)\ny lo que le rodea'],
    C, [0.3, 0.7], yb - 0.01, 0.3, fs=8.5)
save(fig, f'{I}/c3_p5.jpg')
