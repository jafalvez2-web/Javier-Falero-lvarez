"""SEC: qué son V0 y Vt. Uso: python3 fig_v0vt.py salida.jpg"""
import sys, numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle
from PIL import Image
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 12})
rng = np.random.default_rng(3)
fig = plt.figure(figsize=(15, 11))
AGUA_F, AGUA_D, GEL = '#cfe6fb', '#eaf4fd', '#c9ad7f'

def bolita(ax, cx, cy, r, poros_col):
    ax.add_patch(Circle((cx, cy), r, fc=poros_col, ec='#8a6d3b', lw=2, zorder=1))
    clip = Circle((cx, cy), r, transform=ax.transData)
    for _ in range(70):
        x0, y0 = cx + rng.uniform(-r, r), cy + rng.uniform(-r, r); a = rng.uniform(0, np.pi); L = rng.uniform(0.25, 0.6) * r
        ln, = ax.plot([x0 - L * np.cos(a), x0 + L * np.cos(a)], [y0 - L * np.sin(a), y0 + L * np.sin(a)], color=GEL, lw=2.2, zorder=2, solid_capstyle='round')
        ln.set_clip_path(clip)

def panel(rect, titulo, prot_r, prot_c, camino, texto, sale, color_sale, dentro):
    ax = fig.add_axes(rect); ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.set_aspect('equal'); ax.axis('off')
    ax.add_patch(Rectangle((0, 0), 10, 10, fc=AGUA_F, ec='#7aa7d1', lw=1.5, zorder=0))
    for cx, cy in [(2.5, 7.4), (7.6, 7.6), (2.4, 2.5), (7.5, 2.4)]: bolita(ax, cx, cy, 2.15, AGUA_D)
    xs, ys = zip(*camino); ax.plot(xs, ys, color=prot_c, lw=2.2, ls='--', zorder=4)
    ax.add_patch(FancyArrowPatch(camino[-2], camino[-1], arrowstyle='-|>', mutation_scale=20, color=prot_c, lw=2.2, zorder=4))
    for (x, y) in dentro: ax.add_patch(Circle((x, y), prot_r, fc=prot_c, ec='k', lw=1, zorder=5))
    ax.set_title(titulo, fontsize=13.5, fontweight='bold', pad=8)
    ax.text(5, -0.6, texto, ha='center', va='top', fontsize=12, wrap=True)
    ax.text(5, -2.9, sale, ha='center', va='top', fontsize=14, fontweight='bold', color=color_sale)

y0 = 0.58; w = 0.27
panel([0.04, y0, w, 0.33], '① Agregado / proteína enorme', 0.85, '#d42a2a',
      [(5, 10), (5.1, 6.5), (4.9, 3.5), (5, 0.2)],
      'No cabe en ningún poro: solo recorre\nel agua de FUERA de las bolitas\n(el camino más corto)', 'sale la primera, en V₀', '#c01818', [(5.05, 5.0)])
panel([0.37, y0, w, 0.33], '② Proteína mediana', 0.42, '#e08a1e',
      [(5, 10), (5, 8.2), (3.4, 7.0), (5, 5.3), (6.5, 3.0), (5, 1.2), (5, 0.2)],
      'Entra en ALGUNOS poros: recorre el agua\nde fuera + parte del agua de dentro', 'sale entre V₀ y Vt', '#b8650a', [(3.4, 7.0), (6.5, 3.0)])
panel([0.70, y0, w, 0.33], '③ Molécula diminuta (sal, azida…)', 0.16, '#1c9a72',
      [(5, 10), (5, 8.5), (2.0, 8.3), (3.0, 6.2), (5, 5.0), (7.8, 3.6), (6.8, 1.6), (5, 0.9), (5, 0.2)],
      'Entra en TODOS los poros: recorre toda\nel agua de la columna (fuera + dentro)', 'sale la última, en Vt', '#0f7a5b', [(2.0, 8.3), (3.0, 6.2), (7.8, 3.6), (6.8, 1.6)])
# leyenda de colores
lg = fig.add_axes([0.04, 0.945, 0.9, 0.04]); lg.axis('off')
for i, (c, t) in enumerate([(AGUA_F, 'agua (tampón) entre bolitas'), (AGUA_D, 'agua dentro de los poros de la bolita'), (GEL, 'fibras del gel')]):
    lg.add_patch(Rectangle((0.02 + i * 0.33, 0.2), 0.03, 0.6, fc=c, ec='#666', transform=lg.transAxes)); lg.text(0.06 + i * 0.33, 0.5, t, va='center', transform=lg.transAxes, fontsize=12.5)

# cromatograma
ax = fig.add_axes([0.08, 0.07, 0.86, 0.27]); v = np.linspace(0, 27, 800)
V0, Vt = 8.0, 24.0
g = lambda m, s, a: a * np.exp(-0.5 * ((v - m) / s) ** 2)
ax.axvspan(V0, Vt, color='#f3eee4', zorder=0)
for m, s, a, c in [(V0, 0.35, 0.55, '#d42a2a'), (15.0, 0.6, 0.9, '#e08a1e'), (Vt, 0.35, 0.4, '#1c9a72')]: ax.plot(v, g(m, s, a), color=c, lw=2.5)
for x, t, c in [(V0, 'V₀ (volumen de exclusión)\n= agua de fuera de las bolitas', '#c01818'), (Vt, 'Vt (volumen total)\n= agua de fuera + de dentro', '#0f7a5b')]:
    ax.axvline(x, color=c, ls='--', lw=1.6); ax.text(x, 1.12, t, ha='center', va='bottom', color=c, fontsize=12, fontweight='bold')
ax.text(19.6, 0.55, 'aquí se separan las proteínas\n(zona útil de la columna)', ha='center', fontsize=12, color='#6b5530')
ax.annotate('', (V0 + 0.4, 0.12), (Vt - 0.4, 0.12), arrowprops=dict(arrowstyle='<->', color='#6b5530'))
ax.text(3.8, 0.55, 'antes de V₀ no\nsale nada', ha='center', fontsize=11, color='#555')
ax.set_xlim(0, 27); ax.set_ylim(0, 1.05); ax.set_xlabel('volumen de elución, Ve (mL) — ejemplo de una columna analítica típica'); ax.set_ylabel('A₂₈₀')
for s in ['top', 'right']: ax.spines[s].set_visible(False)
ax.set_title('④ El cromatograma: V₀ y Vt son las dos «paredes» entre las que sale todo', fontsize=13.5, fontweight='bold', loc='left', pad=48)
import io; buf = io.BytesIO(); fig.savefig(buf, format='png', dpi=110, facecolor='white')
im = Image.open(buf).convert('RGB'); im.thumbnail((1600, 1600)); im.save(sys.argv[1], quality=88)
