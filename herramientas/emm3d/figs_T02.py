"""Dibujos esquemáticos del Tema 2 (Control de calidad), estilo apuntes de Javier.
Uso: python figs_T02.py OUTDIR  -> crea OUTDIR/*.png (luego se pasan a JPEG en herramientas/img/emm02/).
"""
import os, sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle, FancyBboxPatch, Ellipse, Polygon
OUT = (sys.argv[1] if len(sys.argv) > 1 else 'out_T02') + '/'; os.makedirs(OUT, exist_ok=True)
BR, LN, GR = '#8c7252', '#cba67a', '#666666'
RED, BLU, GRN, ORA, PUR = '#e8202a', '#1f3fd1', '#1a8a3a', '#f2a541', '#8e44ad'
TUR = '#18b4c8'
plt.rcParams['font.family'] = 'DejaVu Sans'
rng = np.random.default_rng(7)


def new(w, h, xl, yl):
    fig, ax = plt.subplots(figsize=(w, h)); ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect('equal'); ax.axis('off'); return fig, ax

def save(fig, name):
    fig.savefig(OUT + name + '.png', dpi=130, bbox_inches='tight', facecolor='white'); plt.close(fig)

def note(ax, x, y, t, c=GR, fs=10.5, ha='center', bold=False, va='center', rot=0):
    ax.text(x, y, t, ha=ha, va=va, fontsize=fs, color=c, fontweight='bold' if bold else 'normal', zorder=6, rotation=rot)

def box(ax, x, y, t, fc, w=2.0, h=0.9, fs=11, tc='k', ec='k'):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle='round,pad=0.08', fc=fc, ec=ec, lw=1.2, zorder=3))
    ax.text(x, y, t, ha='center', va='center', fontsize=fs, zorder=4, color=tc, fontweight='bold')

def arrow(ax, x0, y0, x1, y1, c=GR, lw=1.6, style='->', rad=0.0, ms=16):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle=style, mutation_scale=ms, color=c, lw=lw, connectionstyle=f'arc3,rad={rad}', zorder=5))

def style_axes(ax):
    for s in ['top', 'right']: ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=9)

def gauss(x, m, s, a=1):
    return a * np.exp(-0.5 * ((x - m) / s) ** 2)

# ======================= 1. SEC: esquema de la columna =======================
fig, ax = new(11, 5.2, (0, 22), (0, 10.4))
# columna
ax.add_patch(Rectangle((1, 0.6), 7, 8.8, fc='#f6efe6', ec=BR, lw=2))
beads = []
for i in range(60):
    for _ in range(50):
        p = rng.uniform([1.7, 1.2], [7.3, 8.8])
        if all(np.hypot(*(p - q)) > 1.25 for q in beads): beads.append(p); break
for q in beads:
    ax.add_patch(Circle(q, 0.55, fc='#e3d3bd', ec=BR, lw=1, zorder=2))
    for _ in range(4):
        a = rng.uniform(0, 2 * np.pi); r = rng.uniform(0.1, 0.35)
        ax.add_patch(Circle((q[0] + r * np.cos(a), q[1] + r * np.sin(a)), 0.09, fc='white', ec='none', zorder=3))
# moléculas
for p in [(3.2, 7.2), (5.9, 5.0), (3.6, 3.0)]:
    ax.add_patch(Circle(p, 0.42, fc=RED, ec='k', lw=1, zorder=4))
for p in [(q[0] + 0.15, q[1] - 0.1) for q in beads[:14]]:
    ax.add_patch(Circle(p, 0.12, fc=BLU, ec='k', lw=0.6, zorder=4))
arrow(ax, 4.5, 10.1, 4.5, 9.5, c='k'); note(ax, 4.5, 10.35, 'muestra + tampón', fs=10)
arrow(ax, 4.5, 0.55, 4.5, -0.2, c='k')
note(ax, 9.0, 8.6, 'bolitas porosas (gel)', c=BR, ha='left', fs=10.5, bold=True)
ax.add_patch(Circle((9.3, 7.6), 0.42, fc=RED, ec='k')); note(ax, 9.9, 7.6, 'grande: NO cabe en los poros\n→ va por fuera, camino corto\n→ sale ANTES (Ve pequeño)', ha='left', fs=10)
ax.add_patch(Circle((9.3, 5.6), 0.13, fc=BLU, ec='k')); note(ax, 9.9, 5.6, 'pequeña: entra en los poros\n→ recorre más volumen\n→ sale DESPUÉS (Ve grande)', ha='left', fs=10)
# cromatograma
ax2 = fig.add_axes([0.60, 0.08, 0.36, 0.30])
x = np.linspace(5, 20, 400)
ax2.plot(x, gauss(x, 9, 0.6, 1) + gauss(x, 15, 0.6, 0.8), color='k', lw=1.5)
ax2.fill_between(x, gauss(x, 9, 0.6, 1), color=RED, alpha=0.6); ax2.fill_between(x, gauss(x, 15, 0.6, 0.8), color=BLU, alpha=0.6)
ax2.set_xlabel('Volumen de elución, Ve (mL)', fontsize=9); ax2.set_ylabel('A$_{280}$', fontsize=9); ax2.set_yticks([]); style_axes(ax2)
save(fig, 'f_sec')

# ======================= 2. SEC: calibrado =======================
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.0))
std = [(440, 9.2), (158, 10.9), (75, 12.2), (44, 13.2), (29, 14.0), (13.7, 15.3)]
nm = ['ferritina', 'aldolasa', 'conalbúmina', 'ovoalbúmina', 'anhid. carbónica', 'ribonucleasa A']
x = np.linspace(6, 19, 500); y = np.zeros_like(x)
for (M, v) in std: y += gauss(x, v, 0.28, 1)
a1.plot(x, y, color=GR, lw=1.3)
for (M, v), n in zip(std, nm): a1.text(v, 1.08, f'{M:g}', ha='center', fontsize=8.5, color=BR, fontweight='bold')
a1.text(12.2, 1.32, 'patrones de masa conocida (kDa)', ha='center', fontsize=9.5, color=BR)
a1.set_ylim(0, 1.45); a1.set_xlabel('Ve (mL)'); a1.set_ylabel('A$_{280}$'); a1.set_yticks([]); style_axes(a1)
a1.set_title('1) Pasas patrones por la columna', fontsize=11, color=BR, fontweight='bold')
V = np.array([v for M, v in std]); L = np.log10([M for M, v in std])
k, b = np.polyfit(V, L, 1)
a2.plot(V, L, 'o', color=BR, ms=7); vv = np.linspace(8.5, 16.2, 10); a2.plot(vv, k * vv + b, color=BR, lw=1.5)
vx = (np.log10(24.7) - b) / k
a2.plot([vx, vx], [0.9, np.log10(24.7)], '--', color=RED); a2.plot([8.5, vx], [np.log10(24.7)] * 2, '--', color=RED)
a2.plot(vx, np.log10(24.7), 's', color=RED, ms=9)
a2.text(vx + 0.2, np.log10(24.7) + 0.12, 'tu proteína: Ve medido\n→ log M → M ≈ 24,7 kDa', color=RED, fontsize=9.5)
a2.set_xlabel('Ve (mL)'); a2.set_ylabel('log M'); a2.set_ylim(0.9, 2.8); style_axes(a2)
a2.set_title('2) Recta de calibrado: log M frente a Ve', fontsize=11, color=BR, fontweight='bold')
a2.text(15.9, 2.62, 'más grande →\nsale antes', ha='right', fontsize=9, color=GR)
fig.tight_layout(); save(fig, 'f_sec_calib')

# ======================= 3. SDS-PAGE =======================
fig, ax = new(11, 4.8, (0, 23), (0, 10))
# proteína nativa (dímero)
def blob(ax, c, col, r=0.8):
    t = np.linspace(0, 2 * np.pi, 60); rr = r * (1 + 0.12 * np.sin(3 * t))
    ax.add_patch(Polygon(np.c_[c[0] + rr * np.cos(t), c[1] + rr * np.sin(t)], fc=col, ec='k', lw=1.2, zorder=3))
blob(ax, (1.8, 7.0), ORA); blob(ax, (3.2, 7.0), ORA)
note(ax, 2.5, 8.5, 'dímero nativo\n(2 subunidades iguales)', fs=10)
arrow(ax, 4.4, 7.0, 6.9, 7.0, c='k', lw=2); note(ax, 5.6, 9.4, 'SDS + calor\n(+ β-mercaptoetanol)', fs=9.5, c=BR, bold=True)
for yc in [8.0, 6.0]:
    xs = np.linspace(7.6, 11.0, 30); ax.plot(xs, yc + 0.18 * np.sin(xs * 6), color=ORA, lw=3, zorder=2)
    for xx in np.linspace(7.8, 10.8, 7): note(ax, xx, yc + 0.55, '−', c=BLU, fs=13, bold=True)
note(ax, 9.2, 4.2, 'cada subunidad se\ndespliega y se separa;\nel SDS la cubre de\ncargas − (carga ∝ longitud)', fs=9.3)
# gel
gx = 13.0
ax.add_patch(Rectangle((gx, 0.6), 8.5, 8.6, fc='#eef2f8', ec=GR, lw=1.5))
ax.add_patch(Rectangle((gx, 8.3), 8.5, 0.9, fc='#dde4ee', ec=GR, lw=1))
note(ax, gx + 4.25, 9.6, '(−)  pocillos', fs=9.5); note(ax, gx + 4.25, 0.25, '(+)', fs=10)
mk = [(97, 2.0), (66, 3.0), (45, 4.0), (30, 5.0), (20, 6.0), (14, 7.0)]
for M, yy in mk:
    ax.add_patch(Rectangle((gx + 0.6, 9.2 - yy - 0.1), 1.8, 0.2, fc='#555', ec='none'))
    note(ax, gx - 0.15, 9.2 - yy, f'{M}', fs=9, ha='right')
note(ax, gx - 0.4, 7.9, 'kDa', fs=9.5)
# banda a 12,4 kDa (entre 14 y 20 → 7.3)
ax.add_patch(Rectangle((gx + 3.4, 9.2 - 7.35 - 0.12), 1.8, 0.24, fc='#333', ec='none'))
note(ax, gx + 1.5, 8.7, 'marcador', fs=9); note(ax, gx + 4.3, 8.7, 'tu proteína', fs=9)
note(ax, gx + 4.3, 1.1, 'UNA banda a ≈ 12,4 kDa\n= masa de UNA subunidad', fs=9.3, c=RED, bold=True)
arrow(ax, gx + 7.4, 7.5, gx + 7.4, 2.6, c=GR); note(ax, gx + 8.8, 5.0, 'las pequeñas\nbajan más', fs=9, ha='left')
save(fig, 'f_sds')

# ======================= 4. Lógica SEC frente a SDS =======================
fig, ax = new(11, 3.9, (0, 24), (0, 8.4))
box(ax, 4.0, 7.0, 'SEC (nativa)', '#fde9d3', w=5.2, fs=12)
box(ax, 4.0, 3.2, 'SDS-PAGE\n(desnaturalizante)', '#dbe8fb', w=5.2, h=1.2, fs=11)
blob(ax, (2.8, 5.4), ORA, 0.55); blob(ax, (3.8, 5.4), ORA, 0.55)
note(ax, 5.9, 5.4, 'mide el complejo ENTERO\nM$_{SEC}$ = 24,7 kDa', ha='left', fs=10)
blob(ax, (3.3, 1.5), ORA, 0.55)
note(ax, 5.9, 1.5, 'mide UNA cadena\nM$_{SDS}$ = 12,4 kDa', ha='left', fs=10)
arrow(ax, 11.5, 5.0, 13.5, 4.3, c='k'); arrow(ax, 11.5, 1.8, 13.5, 3.5, c='k')
box(ax, 18.5, 3.9, 'n = M$_{SEC}$ / M$_{SDS}$ = 24,7 / 12,4 ≈ 2\n→ HOMODÍMERO', '#f3ead9', w=9.4, h=1.6, fs=12.5, tc=BR, ec=BR)
note(ax, 18.5, 1.3, 'n ≈ 1 monómero · 2 dímero · 3 trímero · 4 tetrámero…', fs=9.5)
note(ax, 18.5, 0.4, '⚠ la SEC mide TAMAÑO (radio), no masa: proteínas alargadas o desordenadas parecen más pesadas', fs=8.8, c=RED)
save(fig, 'f_sec_sds')

# ======================= 5. Esquema general del espectrómetro de masas =======================
fig, ax = new(11, 2.9, (0, 26), (0, 6.6))
items = [('Entrada\n(muestra)', '#f6efe6'), ('FUENTE\nionización', '#fde9d3'), ('ANALIZADOR\nsepara por m/z', '#dbe8fb'), ('DETECTOR\ncuenta iones', '#e5f3e5'), ('Espectro', '#f3ead9')]
xs = [2.2, 7.4, 12.8, 18.2, 23.4]
for (t, c), x in zip(items, xs): box(ax, x, 4.2, t, c, w=4.0, h=1.9, fs=10.5)
for x0, x1 in zip(xs[:-1], xs[1:]): arrow(ax, x0 + 2.1, 4.2, x1 - 2.1, 4.2, c='k', lw=2)
note(ax, 7.4, 1.9, 'convierte las\nmoléculas en IONES\nen fase gas', fs=9.0)
note(ax, 12.8, 1.9, 'campos eléctricos\no magnéticos\n(en vacío)', fs=9.0)
note(ax, 23.4, 2.0, 'intensidad frente a m/z', fs=9.2)
note(ax, 13, 0.5, 'm/z = masa / carga  (un ion de 10 000 Da con 10 cargas aparece a m/z ≈ 1000)', fs=10, c=BR, bold=True)
save(fig, 'f_ms_esquema')

# ======================= 6. MALDI frente a ESI =======================
fig, (a, b) = plt.subplots(1, 2, figsize=(11.5, 4.7))
for q in (a, b): q.set_xlim(0, 12); q.set_ylim(0, 9); q.set_aspect('equal'); q.axis('off')
a.set_title('MALDI: láser sobre cristales', fontsize=12, color=BR, fontweight='bold')
a.add_patch(Rectangle((0.5, 0.6), 1.0, 7.6, fc='#bbb', ec='k'))
for yy in np.linspace(1.2, 7.6, 9):
    a.add_patch(Polygon([[1.5, yy - 0.3], [2.1, yy], [1.5, yy + 0.3]], fc='#f5e6a8', ec=BR))
    a.add_patch(Circle((1.75, yy), 0.1, fc=ORA, ec='k', lw=0.5))
a.plot([7.5, 2.1], [8.5, 4.4], color=RED, lw=3); note(a, 7.6, 8.65, 'láser pulsado', c=RED, ha='left', fs=10)
for i, (xx, yy) in enumerate([(3.4, 4.6), (4.6, 3.8), (5.9, 4.9), (7.2, 4.2)]):
    a.add_patch(Circle((xx, yy), 0.28, fc=ORA, ec='k')); note(a, xx + 0.42, yy + 0.32, '+', c=BLU, fs=11, bold=True)
arrow(a, 8.0, 4.4, 11.3, 4.4, c='k', lw=2); note(a, 9.7, 5.0, 'al TOF', fs=9.5)
note(a, 0.3, 0.05, 'placa', fs=9, ha='left')
note(a, 6.4, 2.2, '1) muestra + matriz → cristales\n2) la matriz absorbe el láser y se vaporiza\n3) pasa un H⁺ al analito (desorción)\n→ casi siempre UNA carga: [M+H]⁺', fs=9.3, ha='center')
b.set_title('ESI: spray de gotas cargadas', fontsize=12, color=BR, fontweight='bold')
b.add_patch(Rectangle((0.2, 4.2), 3.0, 0.6, fc='#999', ec='k')); note(b, 1.7, 5.25, 'aguja (+ kV)', fs=9.5)
b.add_patch(Polygon([[3.2, 4.2], [3.2, 4.8], [3.7, 4.5]], fc='#999', ec='k'))
for i, (xx, r) in enumerate([(4.4, 0.55), (6.1, 0.4), (7.5, 0.28)]):
    yy = 4.5 + (0.6 if i == 1 else 0) * (-1) ** i
    b.add_patch(Circle((xx, yy), r, fc='#cfe3ff', ec=BLU))
    for k in range(5 - i): t = 2 * np.pi * k / (5 - i); note(b, xx + r * 0.95 * np.cos(t), yy + r * 0.95 * np.sin(t), '+', c=RED, fs=8, bold=True)
for xx, yy in [(9.0, 5.5), (9.5, 4.2), (10.2, 5.0), (10.8, 3.7)]:
    b.add_patch(Circle((xx, yy), 0.25, fc=ORA, ec='k'))
    for k in range(3): note(b, xx - 0.35 + 0.35 * k, yy + 0.45, '+', c=RED, fs=8, bold=True)
note(b, 6.0, 2.2, '1) la muestra líquida sale por una aguja con alto voltaje\n2) el disolvente se evapora: la gota encoge y sus cargas\n    se repelen (F$_{Coulomb}$ > tensión superficial) → se rompe\n3) quedan iones con MUCHAS cargas: [M+zH]$^{z+}$', fs=9.0)
note(b, 6.0, 7.6, 'se acopla a HPLC (LC/MS)', fs=9.5, c=GR)
fig.tight_layout(); save(fig, 'f_maldi_esi')

# ======================= 7. Espectro MALDI simulado =======================
fig, ax = plt.subplots(figsize=(10, 3.4))
x = np.linspace(4000, 26000, 4000); M = 12000
y = gauss(x, M + 1, 70, 1) + gauss(x, (M + 2) / 2, 40, 0.35) + gauss(x, 2 * M + 1, 110, 0.18) + gauss(x, M + 1 + 380, 80, 0.12)
ax.plot(x, y, color='k', lw=1.2); style_axes(ax)
ax.annotate('[M+H]⁺\nm/z = 12 001', (M + 1, 1.0), (M + 1300, 0.95), fontsize=10, color=RED, fontweight='bold', arrowprops=dict(arrowstyle='->', color=RED))
ax.annotate('[M+2H]²⁺\nm/z = 6 001', ((M + 2) / 2, 0.35), ((M + 2) / 2 + 900, 0.62), fontsize=10, color=BLU, arrowprops=dict(arrowstyle='->', color=BLU))
ax.annotate('[2M+H]⁺ (dímero formado\nen el láser) m/z = 24 001', (2 * M + 1, 0.18), (17500, 0.5), fontsize=10, color=GRN, arrowprops=dict(arrowstyle='->', color=GRN))
ax.annotate('aducto de matriz', (M + 381, 0.12), (M + 2300, 0.28), fontsize=9, color=GR, arrowprops=dict(arrowstyle='->', color=GR))
ax.set_xlabel('m/z'); ax.set_ylabel('Intensidad relativa'); ax.set_yticks([]); ax.set_ylim(0, 1.25)
ax.set_title('MALDI-TOF de una proteína de 12 000 Da', fontsize=11, color=BR, fontweight='bold')
fig.tight_layout(); save(fig, 'f_maldi_spec')

# ======================= 8. ESI: envolvente de cargas + deconvolución =======================
fig, (a, b) = plt.subplots(1, 2, figsize=(11.5, 3.9), gridspec_kw=dict(width_ratios=[1.6, 1]))
M = 16951; zs = np.arange(9, 22); mp = 1.007
x = np.linspace(700, 2000, 6000); y = np.zeros_like(x)
for z in zs:
    ab = np.exp(-0.5 * ((z - 15) / 3.0) ** 2); y += gauss(x, (M + z * mp) / z, 1.6, ab)
a.plot(x, y, color='k', lw=1); style_axes(a); a.set_yticks([]); a.set_ylim(0, 1.3)
for z in [12, 13, 14, 15, 16, 17, 18]:
    mz = (M + z * mp) / z; ab = np.exp(-0.5 * ((z - 15) / 3.0) ** 2)
    a.text(mz, ab + 0.05, f'{z}+', ha='center', fontsize=8.5, color=BLU)
r1 = (M + 14 * mp) / 14; r2 = (M + 13 * mp) / 13
a.annotate('', (r1, 1.12), (r2, 1.12), arrowprops=dict(arrowstyle='<->', color=RED))
a.text((r1 + r2) / 2, 1.17, 'dos picos vecinos: r$_1$ (z+1 cargas) y r$_2$ (z cargas)', ha='center', fontsize=8.8, color=RED)
a.set_xlabel('m/z'); a.set_ylabel('Intensidad')
a.set_title('Espectro ESI: «peine» de iones [M+zH]$^{z+}$', fontsize=11, color=BR, fontweight='bold')
xx = np.linspace(16000, 18000, 2000)
b.plot(xx, gauss(xx, M, 6, 1), color=BR, lw=1.8); style_axes(b); b.set_yticks([])
b.text(M, 1.05, f'M = {M} Da', ha='center', fontsize=11, color=BR, fontweight='bold'); b.set_ylim(0, 1.25)
b.set_xlabel('masa (Da)'); b.set_title('Tras deconvolucionar: un solo pico', fontsize=11, color=BR, fontweight='bold')
fig.tight_layout(); save(fig, 'f_esi')

# ======================= 9. SDS no ve cambios pequeños; MS sí =======================
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 3.8), gridspec_kw=dict(width_ratios=[0.7, 1.6]))
a.set_xlim(0, 6); a.set_ylim(0, 10); a.axis('off')
a.add_patch(Rectangle((0.3, 0.5), 5.4, 8.8, fc='#eef2f8', ec=GR))
for xx, t in [(1.1, 'WT'), (3.3, 'mutante')]:
    a.add_patch(Rectangle((xx, 5.0), 1.6, 0.35, fc='#333')); a.text(xx + 0.8, 9.6, t, ha='center', fontsize=10)
a.text(3.0, 3.0, 'misma banda:\nla SDS-PAGE no\ndistingue < 1 kDa', ha='center', fontsize=9.5, color=RED)
a.set_title('SDS-PAGE (baja resolución)', fontsize=10.5, color=BR, fontweight='bold')
x = np.linspace(12100, 12450, 2000)
b.plot(x, gauss(x, 12235, 4, 1), color='k', lw=1.5); b.plot(x, gauss(x, 12278, 4, 0.8), color=RED, lw=1.5)
b.text(12225, 0.85, 'WT\n12 235', ha='right', fontsize=9.5); b.text(12290, 0.7, 'mutante\n12 278', ha='left', fontsize=9.5, color=RED)
b.annotate('', (12235, 1.22), (12278, 1.22), arrowprops=dict(arrowstyle='<->', color=BLU)); b.text(12380, 1.22, 'Δ = 43 Da', ha='center', va='center', fontsize=10, color=BLU, fontweight='bold')
b.set_ylim(0, 1.35); b.set_yticks([]); style_axes(b); b.set_xlabel('m/z (iones [M+H]⁺)')
b.set_title('Espectrometría de masas (alta resolución)', fontsize=10.5, color=BR, fontweight='bold')
fig.tight_layout(); save(fig, 'f_sds_vs_ms')

# ======================= 10. TOF =======================
fig, ax = new(11, 3.2, (0, 26), (0, 7.4))
ax.add_patch(Rectangle((0.5, 1.5), 1.2, 3.6, fc='#bbb', ec='k')); note(ax, 1.1, 0.9, 'placa', fs=9)
ax.add_patch(Rectangle((2.5, 1.5), 0.25, 3.6, fc=BR, ec='k')); note(ax, 2.6, 5.6, 'aceleración\n(misma E$_c$ para todos)', fs=9)
ax.add_patch(Rectangle((24.0, 1.5), 0.8, 3.6, fc='#666', ec='k')); note(ax, 24.4, 0.9, 'detector', fs=9)
ax.plot([3.0, 23.8], [3.3, 3.3], ':', color=GR)
for xx, r, c, t in [(20.0, 0.18, BLU, 'ligero (m/z pequeño) → rápido → llega antes'), (13.0, 0.33, ORA, ''), (7.5, 0.5, RED, 'pesado → lento → llega después')]:
    ax.add_patch(Circle((xx, 3.3), r, fc=c, ec='k', zorder=4)); arrow(ax, xx + r + 0.1, 3.3, xx + r + 1.6, 3.3, c=c, lw=2)
note(ax, 20.0, 4.4, 'ligero (m/z pequeño)\n→ más rápido → llega antes', fs=9.3, c=BLU)
note(ax, 7.5, 1.6, 'pesado → más lento\n→ llega después', fs=9.3, c=RED)
note(ax, 13.5, 7.1, 'E$_c$ = ½ m v²  → con la misma energía, v depende de m/z: midiendo el TIEMPO DE VUELO se sabe m/z', fs=10, c=BR, bold=True)
save(fig, 'f_tof')

# ======================= 11. Oligómero frente a agregado =======================
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.0))
for q in (a, b): q.set_xlim(0, 10); q.set_ylim(0, 7.4); q.set_aspect('equal'); q.axis('off')
a.set_title('OLIGÓMERO (estado nativo)', fontsize=12, color=GRN, fontweight='bold')
for c in [(3.2, 4.4), (4.8, 4.4), (3.2, 2.8), (4.8, 2.8)]: blob(a, c, ORA, 0.7)
note(a, 7.6, 3.6, 'nº de copias FIJO\n(aquí, tetrámero)\ncontactos específicos\nfunción biológica', fs=9.8, c=GR)
note(a, 4.0, 0.7, 'todas las partículas iguales → monodisperso', fs=9.5, c=GRN)
b.set_title('AGREGADO (casi siempre por desnaturalización)', fontsize=11, color=RED, fontweight='bold')
pts = rng.normal([4.0, 3.8], [1.2, 1.0], size=(22, 2))
for p in pts:
    xs = np.linspace(0, 1, 12); ang = rng.uniform(0, np.pi)
    b.plot(p[0] + 0.7 * xs * np.cos(ang), p[1] + 0.7 * xs * np.sin(ang) + 0.1 * np.sin(xs * 15), color=ORA, lw=3)
for c in [(8.3, 5.4), (8.8, 2.5)]: blob(b, c, ORA, 0.45)
note(b, 8.5, 6.8, 'agregados de\ntodos los tamaños', fs=9.3, c=GR)
note(b, 4.0, 0.7, 'cadenas desplegadas pegadas por sus zonas hidrofóbicas\n→ tamaño variable (polidisperso), sin función', fs=9.2, c=RED)
fig.tight_layout(); save(fig, 'f_olig_agreg')

# ======================= 12. UV-Vis: dispersión por agregados =======================
fig, ax = plt.subplots(figsize=(7.5, 3.8))
lam = np.linspace(240, 400, 400)
prot = gauss(lam, 278, 11, 1.0) + gauss(lam, 230, 12, 1.5)
scat = 0.16 * (300 / lam) ** 4
ax.plot(lam, prot, color=BLU, lw=2, label='proteína soluble')
ax.plot(lam, prot + scat, color=RED, lw=2, label='con agregados')
ax.fill_between(lam, prot, prot + scat, color=RED, alpha=0.12)
ax.axvspan(320, 400, color='#eee', zorder=0); ax.text(374, 0.30, 'zona sin absorción de\nla proteína (> 320 nm):\ndebería ser ≈ 0', ha='center', fontsize=9, color=GR)
ax.annotate('la «línea base» sube hacia λ cortas:\nluz DISPERSADA (∝ 1/λ⁴), no absorbida', (330, 0.13), (360, 0.85), fontsize=9.3, color=RED, arrowprops=dict(arrowstyle='->', color=RED), ha='center')
ax.set_xlabel('λ (nm)'); ax.set_ylabel('Absorbancia aparente'); ax.set_ylim(0, 1.25); ax.set_xlim(240, 400); style_axes(ax)
ax.legend(fontsize=9, frameon=False, loc='upper right')
fig.tight_layout(); save(fig, 'f_uv_agreg')

# ======================= 13. DLS: esquema y fluctuaciones =======================
fig = plt.figure(figsize=(11.5, 4.6))
ax = fig.add_axes([0.0, 0.05, 0.42, 0.9]); ax.set_xlim(0, 10); ax.set_ylim(0, 9); ax.set_aspect('equal'); ax.axis('off')
ax.add_patch(Rectangle((0.2, 4.0), 1.6, 0.9, fc='#444', ec='k')); note(ax, 1.0, 5.3, 'láser', fs=9.5)
ax.plot([1.8, 4.0], [4.45, 4.45], color=RED, lw=2.5)
ax.add_patch(Rectangle((4.0, 2.7), 2.4, 3.5, fc='#eaf3ff', ec=GR, lw=1.5)); note(ax, 5.2, 6.7, 'cubeta', fs=9.5)
for _ in range(14):
    p = rng.uniform([4.3, 3.0], [6.1, 5.9]); ax.add_patch(Circle(p, 0.12, fc=ORA, ec='k', lw=0.5))
    d = rng.normal(0, 0.35, 2); arrow(ax, p[0], p[1], p[0] + d[0], p[1] + d[1], c=GR, lw=0.8, ms=7)
ax.plot([5.2, 8.3], [4.45, 7.4], color=RED, lw=1.2, ls='--'); ax.add_patch(Rectangle((8.2, 7.1), 1.3, 0.8, fc='#666', ec='k', angle=45))
note(ax, 8.6, 6.4, 'detector\n(ángulo θ)', fs=9.3)
note(ax, 5.0, 1.6, 'movimiento browniano:\nlas partículas se mueven al azar\ny la luz dispersada parpadea', fs=9.3)
t = np.linspace(0, 1, 600)
def fluct(tau, seed):
    r = np.random.default_rng(seed); n = r.normal(size=600); k = np.exp(-np.arange(80) / (tau * 600)); s = np.convolve(n, k, 'same'); return 1 + 0.25 * s / s.std()
a1 = fig.add_axes([0.50, 0.57, 0.48, 0.33]); a1.plot(t, fluct(0.004, 1), color=BLU, lw=0.9)
a1.set_title('Partículas PEQUEÑAS: se mueven deprisa → la intensidad cambia RÁPIDO', fontsize=9.5, color=BLU); a1.set_xticks([]); a1.set_yticks([]); a1.set_ylabel('I(t)', fontsize=9)
a2 = fig.add_axes([0.50, 0.12, 0.48, 0.33]); a2.plot(t, fluct(0.05, 2), color=RED, lw=1.1)
a2.set_title('Partículas GRANDES: se mueven despacio → la intensidad cambia LENTO', fontsize=9.5, color=RED); a2.set_yticks([]); a2.set_xlabel('tiempo (µs–ms)', fontsize=9); a2.set_ylabel('I(t)', fontsize=9); a2.set_xticks([])
save(fig, 'f_dls')

# ======================= 14. DLS: función de autocorrelación =======================
fig, ax = plt.subplots(figsize=(8, 3.9))
tau = np.logspace(-1, 6, 500)
for D, c, lab in [(1 / 30.0, BLU, 'pequeñas (r ≈ 2 nm)'), (1 / 3000.0, RED, 'grandes (r ≈ 200 nm)')]:
    ax.plot(tau, 0.8 * np.exp(-2 * D * tau), color=c, lw=2.2, label=lab)
ax.set_xscale('log'); ax.set_xlabel('τ (µs, escala log)'); ax.set_ylabel('g$_2$(τ) − 1')
ax.annotate('amplitud (intercepto):\n0,2–0,9 aceptable', (0.15, 0.8), (0.12, 0.3), fontsize=9.3, arrowprops=dict(arrowstyle='->', color=GR))
ax.annotate('línea base plana en 0', (2e5, 0.0), (3e3, 0.18), fontsize=9.3, arrowprops=dict(arrowstyle='->', color=GR))
ax.text(25, 0.48, 'cae antes\n(difunden rápido)', color=BLU, fontsize=9.3); ax.text(2500, 0.62, 'cae después\n(difunden lento)', color=RED, fontsize=9.3)
ax.set_ylim(-0.05, 1.0); style_axes(ax); ax.legend(frameon=False, fontsize=9, loc='upper right')
ax.set_title('¿Cuánto se «parece» la señal a sí misma un tiempo τ después?', fontsize=10.5, color=BR, fontweight='bold')
fig.tight_layout(); save(fig, 'f_dls_corr')

# ======================= 15. Número / volumen / intensidad =======================
fig, axs = plt.subplots(1, 3, figsize=(11, 3.4), sharey=True)
d = np.logspace(0, 3, 600)
for ax_, (lab, w5, w50, col) in zip(axs, [('NÚMERO', 1, 1, RED), ('VOLUMEN (∝ d³)', 1, 1000, GRN), ('INTENSIDAD (∝ d⁶)', 1, 1e6, '#d4b000')]):
    tot = w5 + w50; y = gauss(np.log10(d), np.log10(5), 0.05, w5 / tot) + gauss(np.log10(d), np.log10(50), 0.05, w50 / tot)
    ax_.fill_between(d, y, color=col, alpha=0.75); ax_.set_xscale('log'); style_axes(ax_)
    ax_.set_title(lab, fontsize=11, fontweight='bold', color=BR); ax_.set_xlabel('diámetro (nm)')
    ax_.text(5, w5 / tot + 0.04, f'{w5:g}', ha='center', fontsize=10); ax_.text(50, w50 / tot + 0.04, f'{w50:,.0f}'.replace(',', ' '), ha='center', fontsize=10)
axs[0].set_ylabel('% relativo'); axs[0].set_ylim(0, 1.2)
fig.suptitle('Misma muestra: el MISMO número de partículas de 5 nm y de 50 nm', fontsize=10.5, color=GR, y=1.02)
fig.tight_layout(); save(fig, 'f_dls_nvi')

# ======================= 16. Escala de PDI =======================
fig, ax = new(11, 2.5, (0, 24), (0, 5.2))
segs = [(0, 3, '< 0,1', 'monodispersa', '#2e7d32'), (3, 8, '0,1 – 0,3', 'casi monodispersa', '#9ccc65'),
        (8, 12, '0,3 – 0,5', 'polidispersa', '#fbc02d'), (12, 19, '0,5 – 1', 'muy polidispersa', '#ef6c00'), (19, 23, '> 1', 'no analizable', '#555')]
for x0, x1, v, t, c in segs:
    ax.add_patch(Rectangle((x0, 2.4), x1 - x0, 1.3, fc=c, ec='white', lw=2)); note(ax, (x0 + x1) / 2, 3.05, v, c='white', fs=11, bold=True)
    note(ax, (x0 + x1) / 2, 1.9, t, fs=9.5)
note(ax, 5.5, 4.4, 'ajuste por CUMULANTES (un tamaño medio)', fs=9.5, c=BR); note(ax, 15.5, 4.4, 'ajuste por DISTRIBUCIÓN de tamaños', fs=9.5, c=BR)
ax.plot([0.2, 10.8], [4.0, 4.0], color=BR, lw=1.5); ax.plot([11.2, 22.8], [4.0, 4.0], color=BR, lw=1.5)
note(ax, 12, 0.7, 'Ejemplo de la diapositiva: proteína nativa PDI = 0,17 · desplegada PDI = 0,29 (más heterogénea)', fs=9.5, c=GR)
save(fig, 'f_pdi')

# ======================= 17. Artefactos DLS =======================
fig, axs = plt.subplots(1, 3, figsize=(11.5, 3.3), sharey=True)
tau = np.logspace(-1, 6, 400); ideal = 0.85 * np.exp(-tau / 40)
r = np.random.default_rng(4)
cases = [('Polvo', ideal + 0.03 + 0.04 * r.normal(size=400) * (tau > 300), 'línea base irregular\nPDI alto'),
         ('Burbujas', np.where(tau < 1e4, 0.85 * np.exp(-tau / 40) * 0.6 + 0.3 * np.exp(-tau / 2e3), 0.0), 'mal ajuste\nintensidad rara'),
         ('Agregación / sedimentación', 0.75 * np.exp(-tau / 40) + 0.15 * np.exp(-tau / 3e4) + 0.04, 'hombro a τ largos\nla base no llega a 0')]
for a, (t, y, s) in zip(axs, cases):
    a.plot(tau, ideal, '--', color=BLU, lw=1.5, label='buena'); a.plot(tau, y, color=RED, lw=1.6, label='con artefacto')
    a.set_xscale('log'); a.set_title(t, fontsize=11, color=BR, fontweight='bold'); a.text(1e3, 0.6, s, fontsize=9, color=RED, ha='center'); style_axes(a); a.set_xlabel('τ (log)')
axs[0].set_ylabel('g$_2$ − 1'); axs[0].legend(frameon=False, fontsize=8.5, loc='lower left')
fig.tight_layout(); save(fig, 'f_dls_artef')

# ======================= 18. SEC-MALS =======================
fig, ax = plt.subplots(figsize=(8.5, 3.9))
v = np.linspace(11, 17, 600)
ax.plot(v, gauss(v, 13.2, 0.25, 0.55) + gauss(v, 14.4, 0.3, 1.0), color=GR, lw=1.6, label='señal del detector (RI/UV)')
ax2 = ax.twinx()
m1 = (v > 12.8) & (v < 13.6); m2 = (v > 13.9) & (v < 14.9)
ax2.plot(v[m1], 96 + 0 * v[m1] + r.normal(0, 1.2, m1.sum()), '.', color=RED, ms=3)
ax2.plot(v[m2], 48 + 0 * v[m2] + r.normal(0, 0.8, m2.sum()), '.', color=BLU, ms=3)
ax2.set_ylim(0, 130); ax2.set_ylabel('Masa molar (kDa) — calculada por MALS', color=BR)
ax2.text(13.2, 104, 'dímero: 96 kDa\n(línea PLANA = todas\nlas moléculas iguales)', ha='center', fontsize=9, color=RED)
ax2.text(15.0, 48, 'monómero: 48 kDa', ha='left', fontsize=9, color=BLU)
ax.set_xlabel('Volumen de elución (mL)'); ax.set_ylabel('señal'); ax.set_yticks([]); ax.set_ylim(0, 1.6)
ax.spines['top'].set_visible(False); ax2.spines['top'].set_visible(False)
ax.set_title('SEC-MALS: la SEC separa, el MALS da la masa ABSOLUTA de cada pico', fontsize=10.5, color=BR, fontweight='bold')
fig.tight_layout(); save(fig, 'f_secmals')

# ======================= 19. AUC: velocidad de sedimentación =======================
fig, ax = plt.subplots(figsize=(8, 3.2))
rr = np.linspace(6.0, 7.2, 400)
for i, r0 in enumerate(np.linspace(6.15, 6.95, 7)):
    w = 0.012 + 0.006 * i; ax.plot(rr, 0.5 * (1 + np.tanh((rr - r0) / w)), color=plt.cm.Blues(0.4 + 0.08 * i), lw=1.6)
ax.annotate('', (6.95, 0.5), (6.2, 0.5), arrowprops=dict(arrowstyle='->', color=RED, lw=2)); ax.text(6.57, 0.56, 'el «frente» avanza hacia el fondo', color=RED, ha='center', fontsize=9.5)
ax.set_xlabel('radio (cm): del menisco al fondo de la celda'); ax.set_ylabel('c / c$_0$'); style_axes(ax)
ax.set_title('Velocidad de sedimentación: s depende de masa y FORMA', fontsize=10.5, color=BR, fontweight='bold')
fig.tight_layout(); save(fig, 'f_auc')

# ======================= 20. Desplazamientos de masa útiles =======================
fig, ax = new(11, 3.5, (0, 24), (0, 7.4))
rows = [('Fosforilación', '+80 Da', 'HPO₃'), ('Oxidación (Met → Met-sulfóxido)', '+16 Da', 'un O'),
        ('Puente disulfuro', '−2 Da', 'pierde 2 H'), ('Acetilación', '+42 Da', 'C₂H₂O'),
        ('Ligando COVALENTE', '+ masa del ligando', 'aducto proteína-ligando'), ('Mutación puntual', 'Δ = masa(nuevo) − masa(viejo)', 'p. ej. Y→F: −16 Da')]
for i, (a_, b_, c_) in enumerate(rows):
    y = 6.6 - i * 1.15
    ax.add_patch(Rectangle((0.3, y - 0.5), 23.4, 1.0, fc='#f6efe6' if i % 2 == 0 else 'white', ec='none'))
    note(ax, 0.6, y, a_, ha='left', fs=10.5, c='k'); note(ax, 12.8, y, b_, fs=10.5, c=RED, bold=True); note(ax, 20.3, y, c_, fs=9.8)
save(fig, 'f_shifts')
print('ok')
