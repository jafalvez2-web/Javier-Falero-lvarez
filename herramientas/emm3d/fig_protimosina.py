# Protimosina α (examen): figuras calcadas de la foto del examen (img/emm03/ex_prot_foto.png) sobre una cuadrícula ampliada.
# Los ejes de la foto están deformados por la perspectiva: cada punto se pasa a datos con las marcas de su propio eje.
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.interpolate import PchipInterpolator
from PIL import Image; import os
plt.rcParams['font.family'] = 'DejaVu Sans'
def save(fig, n):
    fig.savefig(f'img/emm03/{n}.png', dpi=220, bbox_inches='tight', facecolor='white')
    Image.open(f'img/emm03/{n}.png').convert('RGB').save(f'img/emm03/{n}.jpg', quality=93); os.remove(f'img/emm03/{n}.png')
rng = np.random.default_rng(4)
# ---------- figura de la derecha: [θ]222 frente al pH, con los espectros en el recuadro ----------
fig, ax = plt.subplots(figsize=(5.4, 3.9))
sig = lambda x: -4.95 + 4.0 / (1 + np.exp(-(x - 4.37) / 0.27))
pH = np.linspace(2, 9, 300); ax.plot(pH, sig(pH), color='k', lw=1.3)
po = np.arange(2.2, 9.01, 0.2); pf = np.arange(2.35, 9.01, 0.33)
ax.plot(po, sig(po) + rng.normal(0, 0.05, po.size), 'o', ms=4.5, mfc='white', mec='k', mew=0.9)
ax.plot(pf, sig(pf) + rng.normal(0, 0.05, pf.size), 'o', ms=4.2, color='k')
ax.set_xlim(1.6, 9.4); ax.set_ylim(-5.4, -0.6); ax.set_xticks(range(2, 10)); ax.set_yticks([-5, -4, -3, -2, -1])
ax.set_xlabel('pH', fontsize=10); ax.set_ylabel(r'[$\theta$]$_{222}$ ×10$^{-3}$ (deg cm$^2$ dmol$^{-1}$)', fontsize=9.5)
ax.tick_params(labelsize=9, direction='in', top=True, right=True)
ins = ax.inset_axes([0.55, 0.1, 0.42, 0.62])
lam = np.linspace(190, 250, 300)
P1 = [(190, 0), (192, -3), (195, -8.5), (197, -12.5), (198.5, -13.4), (200.5, -12.5), (203, -8.5), (206, -4.5), (209, -2.2), (213, -1.2), (220, -0.9), (230, -0.7), (240, -0.4), (250, -0.1)]
P2 = [(190, 0), (192, -2.5), (195, -6.5), (198, -9.6), (199.5, -10), (201.5, -9.4), (204, -6.6), (207, -4.4), (210, -3.4), (214, -3.15), (219, -3.2), (224, -3.0), (229, -2.3), (235, -1.4), (241, -0.6), (245, -0.25), (250, -0.1)]
for P, ls, t, xy in [(P1, '-', '1', (203, -9)), (P2, '-', '2', (211, -4.8))]:
    P = np.array(P, float); ins.plot(lam, PchipInterpolator(P[:, 0], P[:, 1])(lam), color='k', lw=1, ls=ls)
    ins.text(*xy, t, fontsize=8)
ins.axhline(0, color='k', lw=0.6)
ins.set_xlim(188, 252); ins.set_ylim(-14.5, 1); ins.set_xticks([190, 200, 210, 220, 230, 240, 250]); ins.set_yticks([-12, -8, -4, 0])
ins.tick_params(labelsize=6, direction='in'); ins.set_xlabel('Wavelength (nm)', fontsize=7, labelpad=1)
ins.set_ylabel(r'[$\theta$] ×10$^{-3}$ (deg cm$^2$ dmol$^{-1}$)', fontsize=6, labelpad=1)
save(fig, 'ex_prot_cd')
# ---------- figura de la izquierda: smFRET ----------
fig = plt.figure(figsize=(6.6, 5.6)); gs = fig.add_gridspec(2, 2, width_ratios=[1, 1.55], height_ratios=[1.15, 1], wspace=0.32, hspace=0.42)
RED, PUR, BLU, ORA = '#e0503c', '#6a3d7c', '#2f6db5', '#e07a30'
ga = gs[:, 0].subgridspec(6, 1, hspace=0.0); E = np.linspace(0, 1, 300)
g = lambda m, s, h: h * np.exp(-(E - m) ** 2 / (2 * s ** 2))
filas = [(67, 0, ''), (67.5, 3, '25 pM'), (67, 22, '40 pM'), (57, 62, '55 pM'), (12, 64, '85 pM'), (0, 62.5, '100 pM')]
for k, (hr, hp, lab) in enumerate(filas):
    a = fig.add_subplot(ga[k]); r = g(0.37, 0.068, hr / 6.7); p = g(0.63, 0.075, hp / 6.7)
    a.fill_between(E, r, color=RED, alpha=0.85, lw=0); a.fill_between(E, p, color=PUR, alpha=0.8, lw=0); a.plot(E, r + p, color='#555555', lw=0.5)
    a.set_xlim(0, 1); a.set_ylim(0, 11.5); a.set_yticks([0, 5]); a.tick_params(labelsize=6.5, direction='in', length=2)
    if lab: a.text(0.97, 0.82 if k == 1 else 0.62, lab, transform=a.transAxes, ha='right', fontsize=7)
    if k == 0: a.plot([0.7, 0.86], [6.5, 6.5], '-o', color=ORA, ms=3, mfc='white', lw=1); a.set_yticks([0, 5, 10]); a.text(-0.3, 1.02, 'a', transform=a.transAxes, fontsize=10, fontweight='bold')
    if k == 1: a.plot([0.7, 0.86], [6.0, 6.0], '-D', color=BLU, ms=2.6, lw=1); a.plot([0.7, 0.86], [3.2, 3.2], '-o', color=ORA, ms=3, mfc='white', lw=1)
    if k < 5: a.set_xticklabels([])
    else: a.set_xticks([0, 0.2, 0.4, 0.6, 0.8, 1.0]); a.set_xticklabels(['0', '0.2', '0.4', '0.6', '0.8', '1.0']); a.set_xlabel('Transfer efficiency', fontsize=8)
    if k == 3: a.set_ylabel('Number of events (×100)', fontsize=8, y=1.0)
# b: fracción unida frente a [H1]; puntos leídos en la foto (log c, fracción)
b = fig.add_subplot(gs[0, 1]); lc = lambda X: 1 + ((490 + X / 2) - 560) / 40.4; fr = lambda Y: (750 - (500 + Y / 2)) / 170
cur = [((1.74, 5.0), [(150,490),(175,465),(185,435),(195,370),(200,325),(205,265),(210,195),(215,170),(225,165)], 'o'),
       ((2.18, 3.2), [(190,478),(205,470),(225,465),(230,400),(240,340),(245,280),(255,225),(270,170)], '^'),
       ((5.08, 1.25), [(370,470),(420,435),(440,400),(460,355),(480,300),(500,270),(520,240),(545,200),(575,175),(640,160)], 'D'),
       ((6.14, 1.25), [(515,420),(545,390),(565,345),(595,280),(605,245),(625,215),(645,190),(670,160),(710,170)], 'o')]
xx = np.linspace(0.8, 8.4, 400)
from scipy.optimize import curve_fit
for (m, n), P, mk in cur:
    P = np.array(P, float); (m, n), _ = curve_fit(lambda x, m, n: 1 / (1 + 10 ** (n * (m - x))), lc(P[:, 0]), fr(P[:, 1]), p0=(m, n))
    b.plot(10 ** xx, 1 / (1 + 10 ** (n * (m - xx))), color=PUR, lw=1.1)
    b.plot(10 ** lc(P[:, 0]), np.clip(fr(P[:, 1]), -0.02, 1.02), mk, color=PUR, ms=3.4)
for X, Y, e in [(170, 250, 32), (285, 260, 30), (475, 265, 10), (620, 270, 8)]:
    b.errorbar(10 ** lc(X), fr(Y), yerr=e / 170 * (1 if e > 12 else 0.5), fmt='o' if e < 12 else 'D', color=BLU, ms=4, capsize=0, lw=1.4)
b.set_xscale('log'); b.set_xlim(7, 3e8); b.set_ylim(-0.03, 1.08); b.set_yticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
b.set_xticks([10, 1e2, 1e3, 1e4, 1e5, 1e6, 1e7, 1e8]); b.set_xticklabels(['10', r'10$^2$', r'10$^3$', r'10$^4$', r'10$^5$', r'10$^6$', r'10$^7$', r'10$^8$'])
b.set_xlabel('H1 concentration (pM)', fontsize=8); b.set_ylabel('Fraction bound', fontsize=8); b.tick_params(labelsize=6.5, direction='in')
b.text(-0.17, 1.02, 'b', transform=b.transAxes, fontsize=10, fontweight='bold')
# c: Kd frente a la fuerza iónica (eje x de la foto no lineal: se interpola con sus marcas)
c = fig.add_subplot(gs[1, 1])
tx = [555 - 0, 595, 677.5, 742.5, 792.5, 837.5, 855]; tv = [125.8, 150, 200, 250, 300, 350, 369]
I = lambda X: np.interp(490 + np.asarray(X, float) / 2, tx, tv); K = lambda Y: 10 ** (-4 + (1012 - (820 + np.asarray(Y, float) / 2)) / 37.5)
Px = [250, 318, 398, 488, 590, 660, 685]; Py = [295, 250, 195, 145, 108, 78, 60]
fx = np.polyfit(I(Px), np.log10(K(Py)), 1); xl = np.array([128, 365]); c.plot(xl, 10 ** np.polyval(fx, xl), color='#8b2a3a', lw=1); c.plot(I(Px), K(Py), 'o', color='#3a2030', ms=4.5)
c.set_yscale('log'); c.set_xlim(125, 370); c.set_ylim(1e-4, 3e0); c.set_xticks([150, 200, 250, 300, 350])
c.set_yticks([1e-4, 1e-3, 1e-2, 1e-1, 1e0]); c.set_xlabel('Ionic strength (mM)', fontsize=8); c.set_ylabel(r'K$_d$ (nM)', fontsize=8); c.tick_params(labelsize=6.5, direction='in')
c.text(-0.17, 1.02, 'c', transform=c.transAxes, fontsize=10, fontweight='bold')
# leyenda de la figura original
from matplotlib.lines import Line2D
H = [Line2D([], [], color=ORA, marker='o', mfc='white', ms=3.5, lw=1), Line2D([], [], color=BLU, marker='D', ms=3, lw=1),
     Line2D([], [], color=BLU, lw=1), Line2D([], [], color=BLU, marker='D', ms=3, lw=0.8), Line2D([], [], color=BLU, marker='o', lw=0, ms=4)]
fig.legend(H, ['FRET-labelled ProTα', 'Full-length H1', 'C-terminal H1', 'N-terminal H1', 'Globular domain H1'], loc='upper center', ncol=3, fontsize=7, frameon=False, bbox_to_anchor=(0.5, 0.995))
save(fig, 'ex_prot_fret')
