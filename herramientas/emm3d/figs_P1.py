"""Gráficas para el entrenamiento de la pregunta tipo Enero 2026-1 (datos de papers reales; se citan en el pie).
Uso: python3 figs_P1.py OUTDIR"""
import os, sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
OUT = (sys.argv[1] if len(sys.argv) > 1 else 'out_P1') + '/'; os.makedirs(OUT, exist_ok=True)
RED, BLU, GR, ORA = '#e8202a', '#1f3fd1', '#666666', '#f2a541'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10})
def sty(ax):
    for s in ['top', 'right']: ax.spines[s].set_visible(False)
def save(fig, n):
    fig.savefig(OUT + n + '.png', dpi=150, bbox_inches='tight', facecolor='white'); plt.close(fig)

# Religa et al. 2005: En-HD L16A valorado con NaCl (CD 222 nm y fluorescencia de Trp, punto medio ≈ 1 M;
# ≈ 10 % plegado a 0,5 M y ≈ 98 % a 3,5 M, a 25 °C)
w = 0.137
c = np.logspace(-1, np.log10(4.5), 300); f = 1 / (1 + np.exp(-np.log10(c) / w * np.log(10) / np.log(10) * 1))
f = 1 / (1 + 10 ** (-np.log10(c) / w * 0.4343 * np.log(10)))  # mismo sigmoide en log10
f = 1 / (1 + np.exp(-(np.log10(c)) / w))
rng = np.random.default_rng(4)
cp = np.array([0.1, 0.2, 0.3, 0.5, 0.7, 0.85, 1.0, 1.2, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0])
fp = 1 / (1 + np.exp(-np.log10(cp) / w))
fig, axs = plt.subplots(1, 2, figsize=(11, 4))
ax = axs[0]
ax.plot(np.log10(c), f, color='k', lw=1.5)
ax.plot(np.log10(cp), fp + rng.normal(0, 0.025, len(cp)), 'o', color=BLU, ms=6)
ax.set_xlabel('log [NaCl] (M)'); ax.set_ylabel('señal de CD a 222 nm\n(normalizada: 0 = desplegada, 1 = plegada)'); ax.set_title('(A) CD a 222 nm', fontsize=10); sty(ax)
ax = axs[1]
ax.plot(np.log10(c), f, color='k', lw=1.5)
ax.plot(np.log10(cp), fp + rng.normal(0, 0.03, len(cp)), 's', color=RED, ms=6)
ax.set_xlabel('log [NaCl] (M)'); ax.set_ylabel('amplitud de fluorescencia de Trp\n(normalizada)'); ax.set_title('(B) Fluorescencia de Trp (excitación 280 nm)', fontsize=10); sty(ax)
for a in axs:
    a.axvline(0, color=GR, lw=0.8, ls=':'); a.text(0.03, 0.05, '[NaCl] = 1 M', color=GR, fontsize=8.5)
fig.tight_layout(); save(fig, 'p1_enh_sal')

# Márquez et al. 2021 FEBS Open Bio 11:3304, Tabla 2 (Cc oxidado, pH 7,4, rampa 10-105 °C, ajuste de la componente principal P1).
# Solo las Tm son datos reales; la forma y la altura de cada escalón son un esquema.
#  CD 185-250 nm: WT 55,5 / 87,1; K8A 52,5 / 86,5.   CD 300-600 nm (hemo): WT 62,4 / 87,4; K8A 28,5 / 56,1 / 84,1.
#  Fluorescencia Trp59: WT 48,6 / 58,2 / 93,4 (sube al alejarse el hemo que la apaga; baja al final al exponerse al agua).
T = np.linspace(10, 105, 400)
def sig(T, tm, w): return 1 / (1 + np.exp(-(T - tm) / w))
fig, axs = plt.subplots(1, 3, figsize=(14, 4))
ax = axs[0]
ax.plot(T, 0.45 * sig(T, 55.5, 2.5) + 0.55 * sig(T, 87.1, 2.0), color=BLU, lw=2, label='WT')
ax.plot(T, 0.45 * sig(T, 52.5, 2.5) + 0.55 * sig(T, 86.5, 2.0), color=ORA, lw=2, ls='--', label='K8A')
for tm in [55.5, 87.1]: ax.axvline(tm, color=GR, ls=':', lw=0.8); ax.text(tm + 0.8, 0.05, f'{tm} °C', fontsize=8.5, color=GR)
ax.set_ylabel('fracción del cambio de P1 (esquema)'); ax.set_title('(A) CD en el UV lejano (185–250 nm)', fontsize=10)
ax = axs[1]
ax.plot(T, 0.5 * sig(T, 62.4, 2.5) + 0.5 * sig(T, 87.4, 2.0), color=BLU, lw=2, label='WT')
ax.plot(T, 0.3 * sig(T, 28.5, 2.5) + 0.3 * sig(T, 56.1, 2.5) + 0.4 * sig(T, 84.1, 2.0), color=ORA, lw=2, ls='--', label='K8A')
for tm in [62.4, 87.4]: ax.axvline(tm, color=GR, ls=':', lw=0.8); ax.text(tm + 0.8, 0.05, f'{tm} °C', fontsize=8.5, color=GR)
ax.axvline(28.5, color=ORA, ls=':', lw=0.8); ax.text(29.3, 0.45, '28.5 °C\n(solo K8A)', fontsize=8.5, color='#b06d00')
ax.set_ylabel('fracción del cambio de P1 (esquema)'); ax.set_title('(B) CD en el visible (300–600 nm, hemo)', fontsize=10)
ax = axs[2]
ax.plot(T, 0.35 * sig(T, 48.6, 2.5) + 0.65 * sig(T, 58.2, 2.0) - 0.6 * sig(T, 93.4, 2.0), color=RED, lw=2, label='WT')
for tm, yy, dx in [(48.6, 0.55, -11), (58.2, 0.3, 0.8), (93.4, 0.15, -11)]:
    ax.axvline(tm, color=GR, ls=':', lw=0.8); ax.text(tm + dx, yy, f'{tm} °C', fontsize=8.5, color=GR)
ax.set_ylabel('intensidad de fluorescencia (esquema)'); ax.set_title('(C) Fluorescencia de Trp59', fontsize=10)
for ax in axs: ax.set_xlabel('temperatura (°C)'); ax.legend(frameon=False, fontsize=9, loc='upper left'); sty(ax)
fig.tight_layout(); save(fig, 'p1_cyc_T')

# ---------- Esquemas para el apartado 1.3 ----------
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch
def helix(ax, x, y, L, ang=0, c=RED, w=0.32):
    import matplotlib.transforms as mt
    r = FancyBboxPatch((x - L / 2, y - w / 2), L, w, boxstyle='round,pad=0,rounding_size=0.15', fc=c, ec='k', lw=0.8)
    r.set_transform(mt.Affine2D().rotate_deg_around(x, y, ang) + ax.transData); ax.add_patch(r)
def coil(ax, xs, ys, c='#888888'): ax.plot(xs, ys, color=c, lw=2, solid_capstyle='round')
def star(ax, x, y, c=ORA, s=230): ax.scatter([x], [y], marker='*', s=s, color=c, edgecolor='k', lw=0.6, zorder=5)
def panel_box(ax, x0, title, sub):
    ax.add_patch(Rectangle((x0, 0), 3.6, 3.6, fc='#f7f7f7', ec='#bbbbbb', lw=0.8))
    ax.text(x0 + 1.8, 3.85, title, ha='center', fontsize=10.5, weight='bold')
    ax.text(x0 + 1.8, -0.45, sub, ha='center', va='top', fontsize=8.8, color='#333333')
def arrow(ax, x0, x1, y, txt):
    ax.add_patch(FancyArrowPatch((x0, y), (x1, y), arrowstyle='-|>', mutation_scale=16, lw=1.4, color='k'))
    ax.text((x0 + x1) / 2, y + 0.25, txt, ha='center', fontsize=8.8)

# Esquema En-HD L16A con NaCl
fig = plt.figure(figsize=(12, 7.2))
ax = fig.add_axes([0.02, 0.40, 0.96, 0.58]); ax.set_xlim(-0.2, 13.4); ax.set_ylim(-1.4, 4.3); ax.axis('off')
panel_box(ax, 0, '① NaCl bajo (< 0,3 M)', 'estado D: hélices fluctuantes,\nnúcleo roto, Trp48 expuesto al agua\nCD 222 poco negativo · Fluo «D»')
coil(ax, [0.4, 0.9, 1.3, 1.0, 1.6, 2.2, 2.0, 2.6, 3.2], [3.0, 2.6, 3.1, 2.2, 1.9, 2.4, 1.3, 1.0, 1.5])
helix(ax, 1.4, 1.1, 0.9, 20, c='#f3a3a6'); helix(ax, 2.7, 2.6, 0.9, -30, c='#f3a3a6')
for (x, y) in [(0.6, 1.9), (1.1, 0.6), (2.4, 3.1), (3.1, 0.6), (3.2, 2.2)]: ax.text(x, y, '+', fontsize=15, color=BLU, weight='bold', ha='center', va='center')
ax.annotate('', xy=(2.95, 2.25), xytext=(2.55, 3.0), arrowprops=dict(arrowstyle='<->', color=BLU, lw=1))
ax.text(2.0, 0.25, 'repulsión de cargas +', color=BLU, fontsize=8.5, ha='center'); star(ax, 0.6, 3.2)
arrow(ax, 3.75, 4.85, 1.8, '+ NaCl')
panel_box(ax, 4.9, '② ≈ 1 M (punto medio)', '50 % D ⇄ 50 % N\nequilibrio de dos estados (K = 1)')
for dx, dy, c in [(0.2, 0, '#f3a3a6'), (1.9, 0, RED)]:
    if c == RED:
        helix(ax, 4.9 + dx + 0.6, 2.4 + dy, 1.0, 10); helix(ax, 4.9 + dx + 0.8, 1.2 + dy, 1.0, -10); helix(ax, 4.9 + dx + 1.2, 1.8 + dy, 1.0, 80); star(ax, 4.9 + dx + 1.0, 1.85)
    else:
        coil(ax, [5.2, 5.5, 5.4, 5.8, 5.6, 6.0], [3.0, 2.5, 1.8, 1.6, 0.9, 0.7]); helix(ax, 5.8, 2.6, 0.7, -40, c=c); star(ax, 5.3, 3.2)
ax.text(6.55, 1.8, '⇄', fontsize=22, ha='center', va='center')
for (x, y) in [(5.0, 0.4), (8.2, 3.3), (5.2, 3.4), (8.3, 0.4)]: ax.text(x, y, 'Na⁺ Cl⁻', fontsize=7.5, color='#2a8a2a', ha='left')
arrow(ax, 8.65, 9.75, 1.8, '+ NaCl')
panel_box(ax, 9.8, '③ NaCl alto (3,5 M)', 'estado N (≈ 98 %): 3 hélices\nempaquetadas, Trp48 enterrado\nCD 222 muy negativo · Fluo «N»')
helix(ax, 11.2, 2.6, 1.7, 8); helix(ax, 11.3, 0.9, 1.7, -8); helix(ax, 12.4, 1.75, 1.6, 85); star(ax, 11.9, 1.75)
ax.text(10.35, 2.95, 'H1', fontsize=8.5); ax.text(10.35, 0.5, 'H2', fontsize=8.5); ax.text(12.75, 2.75, 'H3', fontsize=8.5)
for (x, y) in [(10.0, 3.3), (13.0, 3.3), (10.0, 0.15), (13.0, 0.15)]: ax.text(x, y, 'Na⁺ Cl⁻', fontsize=7.5, color='#2a8a2a', ha='left')
ax2 = fig.add_axes([0.12, 0.07, 0.8, 0.26])
xx = np.linspace(-1, 0.65, 300); ff = 1 / (1 + np.exp(-xx / 0.137))
ax2.plot(xx, ff, color='k', lw=2)
for x0, x1, c, t in [(-1, -0.52, '#e8e8f8', '①'), (-0.2, 0.2, '#f8f0e0', '②'), (0.4, 0.65, '#e8f6e8', '③')]:
    ax2.axvspan(x0, x1, color=c); ax2.text((x0 + x1) / 2, 0.82 if t != '①' else 0.3, t, ha='center', fontsize=13)
ax2.axvline(0, color=GR, ls=':', lw=0.8)
ax2.set_xlabel('log [NaCl] (M)'); ax2.set_ylabel('fracción plegada\n(CD 222 y Fluo)'); sty(ax2)
save(fig, 'p1_enh_esq')

# Esquema citocromo c con temperatura
fig = plt.figure(figsize=(12, 7.2))
ax = fig.add_axes([0.02, 0.40, 0.96, 0.58]); ax.set_xlim(-0.2, 13.4); ax.set_ylim(-1.4, 4.3); ax.axis('off')
def heme(ax, x, y, ang=0):
    import matplotlib.transforms as mt
    r = Rectangle((x - 0.35, y - 0.35), 0.7, 0.7, fc='#c0392b', ec='k', lw=0.8, alpha=0.85)
    r.set_transform(mt.Affine2D().rotate_deg_around(x, y, ang) + ax.transData); ax.add_patch(r)
    ax.text(x, y, 'Fe', ha='center', va='center', fontsize=8, color='white', weight='bold')
panel_box(ax, 0, '① Nativo (< 45 °C)', 'Trp59 junto al hemo → apagado (FRET)\nFluo baja · CD lejano: α nativo\nCD visible: hendidura del hemo cerrada')
helix(ax, 0.9, 3.0, 1.3, 0); helix(ax, 2.7, 3.0, 1.3, 0); helix(ax, 1.0, 0.6, 1.3, 0, c='#d65a5f'); helix(ax, 2.6, 0.6, 1.1, 0, c='#d65a5f')
coil(ax, [0.5, 0.6, 1.0, 1.4], [1.0, 1.8, 2.3, 2.6]); coil(ax, [3.2, 3.3, 2.9, 2.6], [1.0, 1.8, 2.2, 2.6])
heme(ax, 1.8, 1.8); star(ax, 2.45, 1.85, s=200); ax.text(2.55, 1.4, 'W59', fontsize=8)
ax.text(1.8, 3.35, 'foldons I y II (hélices N y C, 60s)', fontsize=7.5, ha='center'); ax.text(1.8, 0.1, 'foldons III–V (bucles, 50s)', fontsize=7.5, ha='center')
arrow(ax, 3.75, 4.85, 1.8, '≈ 50–60 °C')
panel_box(ax, 4.9, '② Intermedio (60–85 °C)', 'se abren las regiones menos estables:\nTrp59 se aleja del hemo → Fluo SUBE\nCD lejano pierde ≈ ½ (55,5 °C); CD vis. (62,4 °C)')
helix(ax, 5.8, 3.0, 1.3, 0); helix(ax, 7.6, 3.0, 1.3, 0)
coil(ax, [5.2, 5.6, 5.4, 6.0, 6.3, 6.9, 7.3, 7.9, 8.2], [1.4, 0.9, 0.4, 0.7, 0.3, 0.8, 0.4, 0.9, 0.5]); coil(ax, [5.4, 5.3, 5.6], [2.6, 2.0, 1.4]); coil(ax, [8.1, 8.3, 8.2], [2.6, 1.6, 0.5])
heme(ax, 6.7, 2.0, 25); star(ax, 7.9, 1.3, s=200); ax.text(8.0, 0.95, 'W59', fontsize=8)
ax.annotate('', xy=(7.75, 1.35), xytext=(7.0, 1.8), arrowprops=dict(arrowstyle='<->', color='k', lw=0.8, ls='--'))
arrow(ax, 8.65, 9.75, 1.8, '≈ 87–93 °C')
panel_box(ax, 9.8, '③ Desplegado (> 95 °C)', 'se funden las hélices (foldons I y II):\nCD lejano → ovillo (87,1 °C)\nTrp59 al agua → Fluo BAJA (93,4 °C)')
coil(ax, [10.1, 10.6, 10.3, 11.0, 11.6, 11.3, 12.0, 12.6, 12.3, 13.1], [3.2, 2.7, 2.0, 2.4, 3.0, 1.3, 1.6, 0.9, 0.4, 0.7])
heme(ax, 11.0, 0.8, 40); star(ax, 12.9, 2.8, s=200); ax.text(12.4, 3.2, 'W59', fontsize=8)
for (x, y) in [(12.6, 2.4), (13.1, 2.3), (12.5, 3.0)]: ax.text(x, y, 'H₂O', fontsize=6.5, color=BLU)
ax2 = fig.add_axes([0.12, 0.07, 0.8, 0.26])
T = np.linspace(10, 105, 400)
ax2.plot(T, 0.45 * sig(T, 55.5, 2.5) + 0.55 * sig(T, 87.1, 2.0), color=BLU, lw=2, label='CD UV lejano (pérdida de α)')
ax2.plot(T, 0.35 * sig(T, 48.6, 2.5) + 0.65 * sig(T, 58.2, 2.0) - 0.6 * sig(T, 93.4, 2.0), color=RED, lw=2, label='fluorescencia Trp59')
for x0, x1, c, t in [(10, 42, '#e8e8f8', '①'), (65, 82, '#f8f0e0', '②'), (97, 105, '#e8f6e8', '③')]:
    ax2.axvspan(x0, x1, color=c); ax2.text((x0 + x1) / 2, 1.05, t, ha='center', fontsize=13)
ax2.set_ylim(-0.05, 1.25); ax2.set_xlabel('temperatura (°C)'); ax2.set_ylabel('cambio (esquema)'); ax2.legend(frameon=False, fontsize=8.5, loc='center left'); sty(ax2)
save(fig, 'p1_cyc_esq')
print('ok')
