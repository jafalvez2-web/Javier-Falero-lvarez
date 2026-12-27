"""Esquema resuelto del apartado 1.3 de Enero 2026 (apotransferrina + surfactantes), para el Tema 1.
Uso: python figs_T01_ex.py OUTDIR
"""
import os, sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, FancyArrowPatch
OUT = (sys.argv[1] if len(sys.argv) > 1 else 'out_T01ex') + '/'; os.makedirs(OUT, exist_ok=True)
BR, GR, RED, BLU, ORA, GRN = '#8c7252', '#666666', '#e8202a', '#1f3fd1', '#f2a541', '#1a8a3a'
plt.rcParams['font.family'] = 'DejaVu Sans'
rng = np.random.default_rng(5)


def prot(ax, c, r=1.5, expand=1.0):
    t = np.linspace(0, 2 * np.pi, 80); rr = r * expand * (1 + 0.10 * np.sin(4 * t) + 0.05 * np.cos(7 * t))
    ax.add_patch(Polygon(np.c_[c[0] + rr * np.cos(t), c[1] + rr * np.sin(t)], fc='#c9b7e8', ec='k', lw=1.3, zorder=2))
    for k, a in enumerate([0.6, 2.2, 3.6, 5.2]):
        ax.text(c[0] + 0.55 * r * expand * np.cos(a), c[1] + 0.55 * r * expand * np.sin(a), '★', color=ORA, fontsize=13, ha='center', va='center', zorder=4)
    for a in np.linspace(0.3, 2 * np.pi, 9, endpoint=False):
        ax.text(c[0] + 0.88 * r * expand * np.cos(a), c[1] + 0.88 * r * expand * np.sin(a), '−', color=BLU, fontsize=11, ha='center', va='center', zorder=4, fontweight='bold')


def surf(ax, p, ang, col=RED, L=0.55):
    ax.add_patch(Circle(p, 0.13, fc=col, ec='k', lw=0.6, zorder=5))
    ax.plot([p[0], p[0] + L * np.cos(ang)], [p[1], p[1] + L * np.sin(ang)], color='k', lw=1.4, zorder=4)


def micelle(ax, c, n=12, r=0.75):
    for a in np.linspace(0, 2 * np.pi, n, endpoint=False):
        surf(ax, (c[0] + r * np.cos(a), c[1] + r * np.sin(a)), a + np.pi, L=0.5)


fig = plt.figure(figsize=(12, 6.6))
ax = fig.add_axes([0, 0.36, 1, 0.64]); ax.set_xlim(0, 30); ax.set_ylim(0, 10); ax.set_aspect('equal'); ax.axis('off')
titles = ['① [surfactante] < CAC', '② CAC → CMC (región premicelar)', '③ [surfactante] > CMC (región posmicelar)']
for i, x0 in enumerate([0, 10, 20]):
    ax.text(x0 + 5, 9.5, titles[i], ha='center', fontsize=11.5, color=BR, fontweight='bold')
    if i: ax.plot([x0, x0], [0.5, 9.2], color='#ddd', lw=1)
# 1
prot(ax, (5, 5.2))
for _ in range(5):
    p = rng.uniform([1.0, 1.6], [9.0, 8.6])
    if np.hypot(p[0] - 5, p[1] - 5.2) > 2.3: surf(ax, p, rng.uniform(0, 2 * np.pi))
ax.text(5, 1.0, 'pocos monómeros libres; la proteína nativa\nno cambia: fluorescencia basal', ha='center', fontsize=9.5, color=GR)
# 2
prot(ax, (15, 5.2), expand=1.05)
for a in np.linspace(0.2, 2 * np.pi, 16, endpoint=False):
    r = 1.75
    surf(ax, (15 + r * np.cos(a), 5.2 + r * np.sin(a)), a + np.pi, L=0.45)
ax.text(15, 1.0, 'los monómeros se unen a la proteína: cabeza (+)\ncon Asp/Glu (−) y cola en zonas hidrofóbicas\n→ entorno de los Trp más apolar: fluorescencia ↑', ha='center', fontsize=9.5, color=GR)
# 3
prot(ax, (24.0, 5.6), r=1.3, expand=1.12)
for a in np.linspace(0.2, 2 * np.pi, 10, endpoint=False):
    surf(ax, (24.0 + 1.6 * np.cos(a), 5.6 + 1.6 * np.sin(a)), a + np.pi, L=0.45)
micelle(ax, (28.0, 7.6)); micelle(ax, (28.0, 3.8))
ax.text(28.0, 9.0, 'micelas', ha='center', fontsize=9.5, color=RED)
ax.text(25, 1.0, 'el surfactante sobrante forma micelas libres;\nla proteína se expande un poco y algunos Trp\nquedan más expuestos al agua: fluorescencia ↓', ha='center', fontsize=9.5, color=GR)
# leyenda
ax.text(0.4, 0.05, '★ Trp     − carga negativa de la proteína (pH 7,4 > pI)     ● cabeza catiónica (N⁺(CH₃)₃) con su cola hidrocarbonada', fontsize=9, color=GR)
# curva
a2 = fig.add_axes([0.08, 0.06, 0.86, 0.26])
x = np.logspace(-2, 1.5, 400)
def curve(cac, cmc, top):
    y = np.where(x < cac, 1.4, 1.4 + (top - 1.4) * np.clip(np.log(x / cac) / np.log(cmc / cac), 0, 1) ** 1.3)
    return np.where(x > cmc, top - 0.6 * np.log10(x / cmc) * 1.2, y)
for (cac, cmc, top, c, l) in [(0.03, 0.6, 4.0, RED, 'CTAB (C16)'), (0.25, 1.3, 3.8, GRN, 'TTAB (C14)'), (2.0, 10, 3.0, BLU, 'DTAB (C12)')]:
    a2.plot(x, curve(cac, cmc, top), color=c, lw=2, label=l)
a2.plot(x, np.where(x < 0.3, 1.5, np.where(x < 1, 1.5 + 0.5 * np.log(x / 0.3) / np.log(1 / 0.3), 2.0 - 0.15 * np.log10(x))), color='#9b59b6', lw=2, label='SDS (C12, aniónico)')
a2.set_xscale('log'); a2.set_xlabel('[surfactante] (mM, escala log)'); a2.set_ylabel('Fluorescencia de Trp'); a2.set_yticks([])
for s in ['top', 'right']: a2.spines[s].set_visible(False)
a2.legend(frameon=False, fontsize=9, ncol=4, loc='upper left')
a2.text(0.012, 1.0, '①', fontsize=12, color=BR); a2.text(0.15, 3.6, '②', fontsize=12, color=BR); a2.text(6, 3.75, '③', fontsize=12, color=BR)
a2.set_ylim(0.6, 4.8)
fig.savefig(OUT + 'f_ene26_esquema.png', dpi=130, bbox_inches='tight', facecolor='white')
print('ok')
