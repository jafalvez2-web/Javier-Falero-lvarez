"""Montaje de la figura realista de la SEC: columna (3D) → bolitas (3D) → dentro de una bolita (3D) → cromatograma (2D).
Uso: python3 figs_sec_comp.py carpeta_renders salida.jpg"""
import sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import ConnectionPatch, Circle
from PIL import Image
D = sys.argv[1] + '/'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11})
fig = plt.figure(figsize=(16, 10.2))
def img(rect, f, title):
    ax = fig.add_axes(rect); ax.imshow(Image.open(D + f)); ax.axis('off'); ax.set_title(title, fontsize=13, fontweight='bold', loc='left'); return ax
a = img([0.0, 0.02, 0.27, 0.92], 's_col.png', '① La columna, como se ve')
b = img([0.29, 0.40, 0.25, 0.54], 's_beads.png', '② Ampliado: el relleno (bolitas de gel)')
c = img([0.56, 0.34, 0.44, 0.64], 's_zoom.png', '③ Mucho más ampliado: dentro de una bolita')
b.text(0.03, -0.02, 'Son bolitas de gel. El tampón (azul) pasa por\nlos huecos que quedan entre ellas.', transform=b.transAxes, va='top', fontsize=11)
# marcas de zoom (círculos numerados, sin líneas que crucen las etiquetas)
W, Hh = Image.open(D + 's_col.png').size; cx, cy = W * 0.38, Hh * 0.55
a.add_patch(Circle((cx, cy), W * 0.075, fill=False, lw=2.4, color='k')); a.text(cx - W * 0.2, cy, '②', fontsize=17, ha='center', va='center')
Wb, Hb = Image.open(D + 's_beads.png').size; bx, by = Wb * 0.513, Hb * 0.575
fig.canvas.draw(); from matplotlib.lines import Line2D
p0 = fig.transFigure.inverted().transform(b.transData.transform((bx + Wb * 0.06, by))); p1 = fig.transFigure.inverted().transform(b.transData.transform((Wb * 1.0, by)))
fig.add_artist(Line2D([p0[0], p1[0] + 0.03], [p0[1], p1[1]], color='k', lw=1.4, zorder=5)); fig.text(p1[0] + 0.035, p1[1], '③', fontsize=17, va='center', zorder=6)
# cromatograma 2D
d = fig.add_axes([0.35, 0.07, 0.6, 0.25]); v = np.linspace(5, 25, 600)
d.plot(v, 0.9 * np.exp(-0.5 * ((v - 10.5) / 0.55) ** 2), color='#d42a2a', lw=2.4); d.plot(v, 0.7 * np.exp(-0.5 * ((v - 16.5) / 0.65) ** 2), color='#1c9a72', lw=2.4)
d.annotate('grande: sale <b>antes</b>'.replace('<b>', '').replace('</b>', ''), (10.5, 0.9), (6.0, 0.95), color='#c01818', fontsize=11, arrowprops=dict(arrowstyle='->', color='#c01818'))
d.annotate('pequeña: sale después', (16.5, 0.7), (18.5, 0.85), color='#0f7a5b', fontsize=11, arrowprops=dict(arrowstyle='->', color='#0f7a5b'))
d.set_xlabel('volumen de elución, Ve (mL)'); d.set_ylabel('A₂₈₀'); d.set_ylim(0, 1.1); d.set_xlim(5, 25)
for s in ['top', 'right']: d.spines[s].set_visible(False)
d.set_title('④ Lo que registra el detector a la salida: el cromatograma (2D)', fontsize=13, fontweight='bold', loc='left')
fig.savefig(sys.argv[2] + '.png', dpi=110, facecolor='white')
im = Image.open(sys.argv[2] + '.png').convert('RGB'); im.thumbnail((1600, 1600)); im.save(sys.argv[2], quality=88)
