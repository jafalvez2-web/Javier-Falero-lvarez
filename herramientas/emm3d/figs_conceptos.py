"""Dibujos 2D de conceptos sueltos de T2 y T3. Uso: python3 figs_conceptos.py carpeta_img"""
import sys, io, numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch, Rectangle, FancyArrowPatch, Wedge
from PIL import Image
OUT = sys.argv[1].rstrip('/') + '/'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 12})
R, G, B, O, GR = '#d42a2a', '#1c9a72', '#2a6fd4', '#e08a1e', '#666'
rng = np.random.default_rng(5)
def save(fig, f):
    buf = io.BytesIO(); fig.savefig(buf, format='png', dpi=110, facecolor='white', bbox_inches='tight', pad_inches=0.15)
    im = Image.open(buf).convert('RGB'); im.thumbnail((1600, 1600)); im.save(OUT + f, quality=88); plt.close(fig)
def arrow(ax, a, b, c='k', lw=1.8, ms=16, st='-|>', **k):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle=st, mutation_scale=ms, color=c, lw=lw, **k))
def blob(ax, cx, cy, rx, ry, c, ang=0, n=14):
    t = np.linspace(0, 2 * np.pi, 200); r = 1 + 0.06 * np.sin(n * t + rng.uniform(0, 6))
    x, y = rx * r * np.cos(t), ry * r * np.sin(t); ca, sa = np.cos(ang), np.sin(ang)
    ax.fill(cx + ca * x - sa * y, cy + sa * x + ca * y, color=c, ec='k', lw=1.2, zorder=3)

# ---------- T2: radio hidrodinámico y forma ----------
fig = plt.figure(figsize=(15, 6.2))
ax = fig.add_axes([0, 0, 0.62, 1]); ax.set_xlim(0, 12); ax.set_ylim(0, 6.9); ax.set_aspect('equal'); ax.axis('off')
for cx, rx, ry, rh, t, c in [(2.8, 1.25, 1.25, 1.65, 'globular', B), (8.6, 2.9, 0.62, 2.95, 'alargada', R)]:
    ax.add_patch(Circle((cx, 3.2), rh, fc='#eaf4fd', ec='#2a6fd4', lw=2, ls='--', zorder=1))
    for k in range(int(60 * rh)):
        a = rng.uniform(0, 2 * np.pi); d = rng.uniform(0.2, 1)
        x, y = cx + np.cos(a) * rx * (1.12 + 0.18 * d), 3.2 + np.sin(a) * ry * (1.12 + 0.18 * d) + (0.25 * np.sin(a) * d if ry < 1 else 0)
        ax.add_patch(Circle((x, y), 0.06, fc='#7fb3e6', ec='none', zorder=2))
    blob(ax, cx, 3.2, rx, ry, c)
    ax.text(cx, 3.2, '30 kDa', ha='center', va='center', color='white', fontweight='bold', fontsize=13, zorder=4)
    ax.text(cx, 6.9, f'proteína {t}', ha='center', va='top', fontsize=14, fontweight='bold', color=c)
    arrow(ax, (cx, 3.2), (cx + rh * 0.7071, 3.2 - rh * 0.7071), c='#2a6fd4', lw=1.6, st='-|>')
    ax.text(cx + rh * 0.45 + 0.15, 3.2 - rh * 0.5, 'r$_h$', color='#2a6fd4', fontsize=14, fontweight='bold')
ax.text(2.8, 0.75, 'r$_h$ pequeño', ha='center', fontsize=13, color=B)
ax.text(8.6, -0.55, 'mismo peso, pero al dar vueltas en el agua\n«barre» una esfera mucho más grande → r$_h$ grande', ha='center', fontsize=12.5, color=R)
ax.text(6.0, -1.75, 'círculo discontinuo = esfera equivalente (radio hidrodinámico, r$_h$); puntitos azules = capa de agua que arrastra', ha='center', fontsize=11.5, color=GR)
a2 = fig.add_axes([0.68, 0.12, 0.31, 0.76]); v = np.linspace(6, 20, 500)
a2.plot(v, np.exp(-0.5 * ((v - 14) / 0.5) ** 2), color=B, lw=2.4); a2.plot(v, np.exp(-0.5 * ((v - 11) / 0.5) ** 2), color=R, lw=2.4)
a2.annotate('alargada: sale antes\n→ «parece» de 90 kDa', (11, 1), (6.3, 1.12), color=R, fontsize=11.5, arrowprops=dict(arrowstyle='->', color=R))
a2.annotate('globular: sale donde le toca\n→ 30 kDa (bien)', (14, 1), (14.6, 1.12), color=B, fontsize=11.5, arrowprops=dict(arrowstyle='->', color=B))
a2.set_ylim(0, 1.45); a2.set_xlabel('Ve (mL)'); a2.set_ylabel('A₂₈₀'); a2.set_yticks([])
for s in ['top', 'right']: a2.spines[s].set_visible(False)
a2.set_title('En la SEC', fontsize=14, fontweight='bold')
save(fig, 'emm02/f_rh_forma.jpg')

# ---------- T2: aducto covalente en MS ----------
fig, axs = plt.subplots(1, 3, figsize=(15, 4.4), sharey=True)
m = np.linspace(33800, 34600, 1000); pk = lambda c, a=1: a * np.exp(-0.5 * ((m - c) / 9) ** 2)
M, L = 34000, 412
for ax, y, t, c, nota in [(axs[0], pk(M), 'Proteína sola', GR, 'pico a M'),
                         (axs[1], pk(M, 0.12) + pk(M + L), 'Proteína + fármaco COVALENTE', R, 'el pico se mueve +412 Da\n= lo que pesa el fármaco\n(ADUCTO)'),
                         (axs[2], pk(M), 'Proteína + fármaco NO covalente', B, 'el fármaco se suelta al\nionizar: sale igual que\nla proteína sola')]:
    ax.plot(m, y, color=c, lw=2.4); ax.set_title(t, fontsize=13.5, fontweight='bold', color=c); ax.set_xlabel('masa deconvolucionada (Da)')
    ax.text(0.97, 0.95, nota, transform=ax.transAxes, ha='right', va='top', fontsize=11.5)
    for s in ['top', 'right']: ax.spines[s].set_visible(False)
    ax.set_xticks([34000, 34412]); ax.set_xticklabels(['34 000\n(M)', '34 412\n(M + fármaco)']); ax.axvline(M, color='#bbb', ls=':', zorder=0)
axs[1].annotate('', (M + L, 1.03), (M, 1.03), arrowprops=dict(arrowstyle='->', color=R, lw=1.8))
axs[0].set_ylabel('intensidad'); axs[0].set_yticks([]); axs[0].set_ylim(0, 1.35)
fig.text(0.5, -0.17, 'Números de ejemplo: proteína de 34 kDa y fármaco de 412 Da. Si al reaccionar el fármaco suelta un grupo (p. ej., un F o un H₂O), el salto es su masa menos ese grupo.', ha='center', fontsize=11.5, color=GR)
save(fig, 'emm02/f_aducto.jpg')

# ---------- T2: esquema SEC-MALS ----------
fig = plt.figure(figsize=(15, 5)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 15); ax.set_ylim(0, 5); ax.axis('off')
ax.add_patch(FancyBboxPatch((0.4, 1.0), 0.7, 3.2, boxstyle='round,pad=0.05', fc='#efefef', ec='k')); ax.text(0.75, 0.55, 'columna SEC\n(separa)', ha='center', va='top', fontsize=11.5)
for yy, cc in [(3.4, R), (2.0, G)]: ax.add_patch(Rectangle((0.42, yy), 0.66, 0.25, fc=cc, alpha=0.7))
ax.plot([1.1, 2.3, 2.3], [1.2, 1.2, 2.5], color='#888', lw=4, solid_capstyle='round')
def caja(x, t, sub):
    ax.add_patch(FancyBboxPatch((x, 2.0), 1.8, 1.0, boxstyle='round,pad=0.05', fc='#f4f4f4', ec='k')); ax.text(x + 0.9, 2.5, t, ha='center', va='center', fontsize=12, fontweight='bold')
    ax.text(x + 0.9, 1.75, sub, ha='center', va='top', fontsize=11)
caja(2.4, 'UV (A₂₈₀)\no IR', 'da la\nconcentración c')
ax.plot([4.2, 5.6], [2.5, 2.5], color='#888', lw=4)
# celda MALS
cx, cy = 7.6, 2.5; ax.add_patch(Circle((cx, cy), 0.42, fc='#eaf4fd', ec='k', lw=1.5, zorder=3)); blob(ax, cx, cy, 0.15, 0.15, R)
ax.plot([5.4, cx - 0.42], [cy, cy], color='#e53935', lw=3); ax.text(5.3, cy + 0.15, 'láser', ha='right', fontsize=11.5, color='#e53935')
ax.plot([cx + 0.42, 9.6], [cy, cy], color='#e53935', lw=1.5, alpha=0.5)
for ang in [35, 60, 90, 120, 145, -35, -60, -90, -120, -145]:
    a = np.radians(ang); x1, y1 = cx + 0.45 * np.cos(a), cy + 0.45 * np.sin(a); x2, y2 = cx + 1.55 * np.cos(a), cy + 1.55 * np.sin(a)
    ax.plot([x1, x2], [y1, y2], color='#ff8a80', lw=1.2); ax.add_patch(Rectangle((x2 - 0.13, y2 - 0.13), 0.26, 0.26, fc='#333', zorder=4))
ax.text(cx, 4.65, 'MALS: detectores a muchos ángulos\nmiden CUÁNTA luz dispersa la muestra', ha='center', fontsize=12, fontweight='bold')
ax.text(cx, 0.15, 'luz dispersada ∝ masa molar × concentración', ha='center', fontsize=12)
ax.plot([9.6, 10.6], [cy, cy], color='#888', lw=4); caja(10.7, 'RI', 'índice de refracción:\notra forma de medir c')
ax.add_patch(FancyBboxPatch((12.9, 1.6), 1.9, 1.8, boxstyle='round,pad=0.08', fc='#fff7e0', ec=O, lw=1.8))
ax.text(13.85, 2.5, 'M = luz ÷ c\npara cada gota\nque sale\n(sin patrones)', ha='center', va='center', fontsize=12, fontweight='bold')
arrow(ax, (12.5, 2.5), (12.85, 2.5), c=O)
save(fig, 'emm02/f_mals.jpg')

# ---------- T3: filtro interno ----------
fig = plt.figure(figsize=(15, 5.2)); 
for i, (tit, lig) in enumerate([('Sin ligando que absorba', False), ('Con un ligando que absorbe a 280–350 nm', True)]):
    ax = fig.add_axes([0.02 + i * 0.5, 0.05, 0.46, 0.85]); ax.set_xlim(0, 10); ax.set_ylim(0, 7); ax.set_aspect('equal'); ax.axis('off')
    ax.add_patch(Rectangle((3, 1.2), 4, 4, fc='#f4f9ff', ec='#555', lw=2)); ax.add_patch(Rectangle((4.4, 2.6), 1.2, 1.2, fc='none', ec=O, ls='--', lw=1.8))
    ax.text(5, 0.75, 'zona que ve el detector (centro de la cubeta)', ha='center', fontsize=10.5, color=O)
    for k in range(12): x, y = rng.uniform(3.3, 6.7), rng.uniform(1.5, 4.9); blob(ax, x, y, 0.13, 0.13, '#8e5cc2')
    if lig:
        for k in range(45): ax.add_patch(Circle((rng.uniform(3.1, 6.9), rng.uniform(1.3, 5.1)), 0.07, fc='#f2b134', ec='#a87510', zorder=4))
    w_in = [0.45, 0.45] if not lig else [0.45, 0.12]
    ax.add_patch(FancyArrowPatch((0.3, 3.2), (3.0, 3.2), arrowstyle='simple,head_width=1.6,head_length=1', mutation_scale=14, color='#8e44ad', alpha=0.85))
    ax.add_patch(FancyArrowPatch((3.0, 3.2), (4.4, 3.2), arrowstyle='simple,head_width=1.6,head_length=1', mutation_scale=14 if not lig else 6, color='#8e44ad', alpha=0.85))
    ax.text(0.2, 3.75, 'luz de\nexcitación', fontsize=11, color='#8e44ad')
    ax.add_patch(FancyArrowPatch((5, 3.8), (5, 5.2), arrowstyle='simple,head_width=1.6,head_length=1', mutation_scale=14, color='#2a6fd4', alpha=0.8))
    ax.add_patch(FancyArrowPatch((5, 5.2), (5, 6.6), arrowstyle='simple,head_width=1.6,head_length=1', mutation_scale=14 if not lig else 5, color='#2a6fd4', alpha=0.8))
    ax.text(5.3, 6.2, 'emisión del Trp\n→ detector', fontsize=11, color='#2a6fd4')
    ax.set_title(tit, fontsize=13.5, fontweight='bold')
    ax.text(8.9, 3.2, 'señal\nnormal' if not lig else 'señal\nMÁS BAJA\nsin que haya\nunión', ha='center', va='center', fontsize=12, fontweight='bold', color='k' if not lig else R)
fig.text(0.5, 0.0, 'Morado: proteína con Trp. Amarillo: ligando que absorbe. El ligando «se come» parte de la luz antes de que llegue al centro y parte de la que sale: la fluorescencia baja aunque no se una.', ha='center', fontsize=11.5, color=GR)
save(fig, 'emm03/f_filtro.jpg')

# ---------- T3: apagamiento dinámico frente a estático ----------
fig = plt.figure(figsize=(15, 9.6))
def esc(rect, tit, estatico):
    ax = fig.add_axes(rect); ax.set_xlim(0, 10); ax.set_ylim(0, 5); ax.set_aspect('equal'); ax.axis('off'); ax.set_title(tit, fontsize=14, fontweight='bold')
    if not estatico:
        blob(ax, 2.0, 2.5, 0.7, 0.7, '#f0d9a8'); ax.add_patch(Circle((2.0, 2.5), 0.17, fc='#ffd400', ec='k', zorder=5)); ax.text(2.0, 1.4, 'Trp excitado', ha='center', fontsize=11)
        ax.add_patch(Circle((4.4, 3.4), 0.22, fc='#555', zorder=5)); arrow(ax, (4.2, 3.3), (2.9, 2.75), c='#555', lw=1.5)
        ax.text(4.4, 3.8, 'apagador', ha='center', fontsize=11)
        ax.text(6.3, 3.2, '① primero se excita\n② DURANTE los ≈ 10 ns que dura\n    el estado excitado, el apagador\n    choca con él y le roba la energía', fontsize=11.5, va='center')
        ax.text(5.0, 0.2, 'más temperatura → más choques → MÁS apagamiento', ha='center', fontsize=12, fontweight='bold', color=B)
    else:
        blob(ax, 2.0, 2.5, 0.7, 0.7, '#f0d9a8'); ax.add_patch(Circle((2.0, 2.5), 0.17, fc='#a0a0a0', ec='k', zorder=5)); ax.add_patch(Circle((2.62, 2.9), 0.22, fc='#555', zorder=5))
        ax.text(2.0, 1.4, 'complejo\nproteína-apagador', ha='center', fontsize=11, va='top')
        ax.text(6.3, 3.0, '① el apagador ya está UNIDO\n    antes de que llegue la luz\n② ese complejo no emite nada\n    (la proteína libre sí)', fontsize=11.5, va='center')
        ax.text(5.0, 0.2, 'más temperatura → el complejo se deshace → MENOS apagamiento', ha='center', fontsize=12, fontweight='bold', color=R)
esc([0.02, 0.52, 0.47, 0.44], 'Apagamiento DINÁMICO (por choques)', False)
esc([0.51, 0.52, 0.47, 0.44], 'Apagamiento ESTÁTICO (por unión)', True)
q = np.linspace(0, 10, 50)
for rect, ks, col, tit in [([0.07, 0.07, 0.38, 0.36], [0.05, 0.07, 0.09], B, 'Stern-Volmer, dinámico: pendiente SUBE con T'),
                           ([0.57, 0.07, 0.38, 0.36], [0.09, 0.07, 0.05], R, 'Stern-Volmer, estático: pendiente BAJA con T')]:
    ax = fig.add_axes(rect)
    for k, T, a in zip(ks, ['288 K', '298 K', '308 K'], [0.45, 0.7, 1]): ax.plot(q, 1 + k * q, color=col, alpha=a, lw=2.4); ax.text(10.15, 1 + k * 10, T, va='center', fontsize=11, color=col)
    ax.set_xlabel('[apagador] (µM)'); ax.set_ylabel('F₀ / F'); ax.set_title(tit, fontsize=12.5, fontweight='bold', color=col); ax.set_xlim(0, 11.5)
    for s in ['top', 'right']: ax.spines[s].set_visible(False)
    ax.text(0.3, 1.82, 'F₀/F = 1 + K$_{SV}$·[Q]\npendiente = K$_{SV}$', fontsize=11.5)
save(fig, 'emm03/f_quench.jpg')

# ---------- T3: XAS ----------
fig = plt.figure(figsize=(15, 5.2)); ax = fig.add_axes([0.06, 0.15, 0.58, 0.75])
E = np.linspace(-30, 400, 2000); edge = 1 / (1 + np.exp(-(E - 0) / 2.5)); pre = 0.12 * np.exp(-0.5 * ((E + 12) / 1.8) ** 2)
k = np.sqrt(np.clip(E, 0, None)); osc = np.where(E > 25, 0.09 * np.sin(1.25 * k * 2.0) * np.exp(-E / 300), 0); wl = 0.35 * np.exp(-0.5 * ((E - 8) / 4) ** 2)
ax.plot(E, edge + pre + osc + wl, color='k', lw=2)
ax.axvspan(-30, 40, color='#fde8c8', zorder=0); ax.axvspan(40, 400, color='#dcecfb', zorder=0)
ax.text(5, 1.62, 'XANES', ha='center', fontsize=14, fontweight='bold', color='#b8650a'); ax.text(220, 1.62, 'EXAFS', ha='center', fontsize=14, fontweight='bold', color=B)
ax.annotate('pre-pico → geometría', (-10, 0.12), (60, 0.1), fontsize=11, arrowprops=dict(arrowstyle='->'))
ax.annotate('posición del salto\n→ estado de oxidación', (0, 0.5), (60, 0.42), fontsize=11, arrowprops=dict(arrowstyle='->'))
ax.annotate('oscilaciones → nº de ligandos\ny sus distancias', (150, 1.0), (170, 1.32), fontsize=11, arrowprops=dict(arrowstyle='->'))
ax.set_xlabel('energía del rayo X por encima del umbral (eV)'); ax.set_ylabel('absorción'); ax.set_ylim(0, 1.8); ax.set_yticks([])
for s in ['top', 'right']: ax.spines[s].set_visible(False)
a2 = fig.add_axes([0.68, 0.05, 0.3, 0.9]); a2.set_xlim(-3, 3); a2.set_ylim(-3, 3); a2.set_aspect('equal'); a2.axis('off')
for r in np.arange(0.5, 2.6, 0.5): a2.add_patch(Circle((0, 0), r, fc='none', ec=B, lw=1.2, alpha=0.7))
for r in np.arange(0.4, 1.3, 0.4): a2.add_patch(Circle((1.8, 1.0), r, fc='none', ec=O, lw=1.2, alpha=0.8))
a2.add_patch(Circle((0, 0), 0.3, fc='#c07a2c', ec='k', zorder=5)); a2.text(0, 0, 'Cu', ha='center', va='center', fontsize=11, fontweight='bold', zorder=6)
for x, y in [(1.8, 1.0), (-1.7, 1.2), (0.2, -2.0)]: a2.add_patch(Circle((x, y), 0.22, fc='#2a6fd4', ec='k', zorder=5))
a2.text(0, 2.75, 'onda que sale del metal (azul) y onda\nque rebota en un ligando (naranja)', ha='center', fontsize=11)
a2.text(0, -2.7, 'se suman o se anulan según la distancia\n→ por eso oscila la absorción', ha='center', va='top', fontsize=11); a2.set_ylim(-3.7, 3.2)
save(fig, 'emm03/f_xas.jpg')
