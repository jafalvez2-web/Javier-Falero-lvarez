# Figuras de las SOLUCIONES de los ejercicios propuestos del Tema 2: figura original + lo que hay en la muestra, señalado.
import sys
from comp import *
R, I = sys.argv[1], sys.argv[2]; f = lambda n: f'{R}/{n}.png'
def marks(ax, pts, cols):
    for k, ((x, y), c) in enumerate(zip(pts, cols)):
        ax.plot(x, y, 'o', ms=15, mfc='white', mec=c, mew=2, zorder=6); ax.text(x, y, str(k + 1), ha='center', va='center', color=c, fontsize=9, fontweight='bold', zorder=7)
# P1
fig, ax, yb = fig_for_image(f'{I}/pr_cc_maldi.jpg', 8, 1.9); cols = ['#222222', '#e53935', '#1e6fd9', '#2e9d5b', '#a05ad8']
marks(ax, [(470, 107), (160, 22), (470, 157), (760, 60), (1030, 162)], cols)
row(fig, union_crop([f(n) for n in ['p1_wt', 'p1_k8a', 'p1_k8q', 'p1_k53a', 'p1_k53q']]),
    ['1 · WT: Lys8 y Lys53\n(amarillo) · 12 237 Da', '2 · K8A: −57 Da\n12 177 Da', '3 · K8Q: igual que el\nWT (−0,04 Da)', '4 · K53A: −57 Da\n12 180 Da', '5 · K53Q: igual que\nel WT · 12 237 Da'],
    cols, [0.1, 0.3, 0.5, 0.7, 0.9], yb - 0.01, 0.15, fs=8)
save(fig, f'{I}/c2_p1.jpg')
# P2 (tabla): BPTI
fig = plt.figure(figsize=(9, 3.3))
row(fig, union_crop([f('p2_wt_ple'), f('p2_wt_iam'), f('p2_mut_iam')]),
    ['BPTI replegado: 3 puentes S–S\n(amarillo) → −6 Da; la IAM\nno encuentra ningún –SH', 'BPTI reducido + IAM: 6 Cys\nlibres, cada una con su grupo\n(verde, +57 Da) → +342 Da', 'C38S/C55S reducido + IAM:\n4 Cys (verde, +228 Da) y\n2 Ser (rojo), que no reaccionan'],
    ['#3949ab', '#3949ab', '#6d4c41'], [0.17, 0.5, 0.83], 0.96, 0.24, fs=9)
save(fig, f'{I}/c2_p2.jpg')
# P3
fig, ax, yb = fig_for_image(f'{I}/pr_cnnm4.jpg', 8, 2.3); marks(ax, [(212, 470), (283, 470)], ['#666666', '#ef8a2c'])
row(fig, union_crop([f('p3_dim'), f('p3_mono')]), ['1 · silvestre: buena parte en dímero (Phe631\nde las dos cadenas en rojo, en la interfaz)', '2 · F631A: sin la Phe631 la interfaz se\ndebilita y casi todo queda en monómero'],
    ['#555555', '#ef8a2c'], [0.3, 0.72], yb - 0.01, 0.3, fs=8.8)
save(fig, f'{I}/c2_p3.jpg')
# P4: SEC, MALS y DLS con los mismos dibujos
ims = union_crop([f('p4_wt'), f('p4_mut'), f('p4_agg')])
fig, ax, yb = fig_for_image(f'{I}/pr_cd2ap_sec.jpg', 9, 2.4); marks(ax, [(393, 75), (455, 130)], ['#222222', '#1f3fd1'])
row(fig, ims[:2], ['1 · WT: oligómeros grandes (aquí, 6 cadenas;\ncada una con 3 dominios SH3 y mucho desorden)', '2 · K301M: sobre todo dímeros'], ['#222222', '#1f3fd1'], [0.3, 0.72], yb - 0.01, 0.3, fs=8.8)
save(fig, f'{I}/c2_p4_sec.jpg')
fig, ax, yb = fig_for_image(f'{I}/pr_cd2ap_mals.jpg', 9, 2.4); marks(ax, [(1120, 255), (1420, 330), (1250, 845)], ['#222222', '#555555', '#1f3fd1'])
row(fig, ims[:2], ['1–2 · WT: la masa baja a lo largo del pico\n(≈ 650 → 200 kDa): mezcla de oligómeros', '3 · K301M: ≈ 150–200 kDa, casi plana:\nuna especie, sobre todo dímero'], ['#222222', '#1f3fd1'], [0.3, 0.72], yb - 0.01, 0.3, fs=8.8)
save(fig, f'{I}/c2_p4_mals.jpg')
fig, ax, yb = fig_for_image(f'{I}/pr_cd2ap_dls.jpg', 9, 2.4); marks(ax, [(310, 300), (448, 95), (1368, 545)], ['#222222', '#c62828', '#c62828'])
row(fig, [ims[0], ims[2]], ['1 · pico pequeño (≈ 8–10 nm): los oligómeros\nde CD2AP, la especie mayoritaria', '2–3 · pico grande (60–100 nm): unos pocos agregados\nque dominan la luz (∝ r⁶); en urea, agregados'], ['#222222', '#c62828'], [0.3, 0.72], yb - 0.01, 0.3, fs=8.8)
save(fig, f'{I}/c2_p4_dls.jpg')
# P5
fig, ax, yb = fig_for_image(f'{I}/pr_cyshv.jpg', 8.5, 2.4); marks(ax, [(372, 40), (310, 220), (812, 440), (900, 415)], ['#1a237e', '#c62828', '#1a237e', '#c62828'])
row(fig, union_crop([f('p5_mono'), f('p5_dim')]), ['1, 3 · monómero (una cistatina)', '2, 4 · dímero por intercambio de dominios: cada\nmitad se forma con trozos de las dos cadenas\n(rojo y rosa), así que es alargado'],
    ['#1a237e', '#c62828'], [0.3, 0.7], yb - 0.01, 0.26, fs=8.8)
save(fig, f'{I}/c2_p5.jpg')
# P6
fig, ax, yb = fig_for_image(f'{I}/pr_ige_dls.jpg', 8, 2.7); cols = ['#222222', '#d62728', '#1f3fd1', '#2ca02c', '#1f3fd1']
marks(ax, [(195, 640), (360, 620), (290, 572), (240, 600), (150, 120)], cols)
row(fig, union_crop([f(n) for n in ['p6_base', 'p6_56', 'p6_80', 'p6_ft', 'p6_80big']]),
    ['1 · sin tratar:\nanticuerpos sueltos', '2 · 56 °C: oligómeros\npequeños', '3 · 80 °C: oligómeros…', '4 · congelación: sueltos,\ncomo el control', '5 · …y agregados grandes\n(los que cuenta el NTA)'],
    cols, [0.1, 0.3, 0.5, 0.7, 0.9], yb - 0.01, 0.17, fs=8)
save(fig, f'{I}/c2_p6.jpg')
# P7
fig, ax, yb = fig_for_image(f'{I}/pr_oas2.jpg', 5.5, 2.0); marks(ax, [(870, 300)], ['#c62828'])
row(fig, [crop(f('p7_dim'))], ['1 · el dímero de OAS2 (cada cadena de un color):\nuna sola especie a todas las concentraciones'], ['#c62828'], [0.5], yb - 0.01, 0.4, fs=8.8)
save(fig, f'{I}/c2_p7.jpg')
