"""Dibujos esquemáticos del Tema 3 (Técnicas espectroscópicas), estilo apuntes de Javier.
Uso: python figs_T03.py OUTDIR  -> crea OUTDIR/*.png (luego se pasan a JPEG en herramientas/img/emm03/).
Las curvas son esquemas con valores típicos, no datos reales.
"""
import os, sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle, FancyBboxPatch, Ellipse, Polygon
OUT = (sys.argv[1] if len(sys.argv) > 1 else 'out_T03') + '/'; os.makedirs(OUT, exist_ok=True)
BR, LN, GR = '#8c7252', '#cba67a', '#666666'
RED, BLU, GRN, ORA, PUR = '#e8202a', '#1f3fd1', '#1a8a3a', '#f2a541', '#8e44ad'
TUR = '#18b4c8'
plt.rcParams['font.family'] = 'DejaVu Sans'
rng = np.random.default_rng(3)


def new(w, h, xl, yl):
    fig, ax = plt.subplots(figsize=(w, h)); ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect('equal'); ax.axis('off'); return fig, ax

def save(fig, name):
    fig.savefig(OUT + name + '.png', dpi=130, bbox_inches='tight', facecolor='white'); plt.close(fig)

def note(ax, x, y, t, c=GR, fs=10.5, ha='center', bold=False, va='center', rot=0):
    ax.text(x, y, t, ha=ha, va=va, fontsize=fs, color=c, fontweight='bold' if bold else 'normal', zorder=6, rotation=rot)

def arrow(ax, x0, y0, x1, y1, c=GR, lw=1.6, style='->', rad=0.0, ms=16):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle=style, mutation_scale=ms, color=c, lw=lw, connectionstyle=f'arc3,rad={rad}', zorder=5))

def sty(ax):
    for s in ['top', 'right']: ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=9)

def g(x, m, s, a=1):
    return a * np.exp(-0.5 * ((x - m) / s) ** 2)

def wavy(ax, x0, y0, x1, y1, c, n=6, amp=0.15, lw=2):
    t = np.linspace(0, 1, 200); x = x0 + (x1 - x0) * t; y = y0 + (y1 - y0) * t
    L = np.hypot(x1 - x0, y1 - y0); nx, ny = -(y1 - y0) / L, (x1 - x0) / L
    s = amp * np.sin(2 * np.pi * n * t)
    ax.plot(x + nx * s, y + ny * s, color=c, lw=lw, zorder=5)
    arrow(ax, x[-8], y[-8], x1, y1, c=c, lw=lw)

# ======================= 1. Espectro electromagnético y transiciones =======================
fig, ax = new(11, 3.6, (0, 22), (0, 7))
bands = [(0.5, 3.3, '#b0b0b0', 'Rayos X\n0,01–10 nm'), (3.3, 9.5, '#b48ce8', 'UV\n190–400 nm'), (9.5, 12.0, None, 'Visible\n400–700 nm'),
         (12.0, 17.5, '#e89a8c', 'Infrarrojo\n2,5–25 µm'), (17.5, 21.5, '#d8c9b0', 'Microondas\ny radio')]
for x0, x1, c, t in bands:
    if c is None:
        for i, cc in enumerate(['#7b2fbf', '#2f5bd6', '#2fb04a', '#f1d32a', '#f08a1c', '#e02020']):
            ax.add_patch(Rectangle((x0 + i * (x1 - x0) / 6, 4.2), (x1 - x0) / 6, 1.2, fc=cc, ec='none'))
    else:
        ax.add_patch(Rectangle((x0, 4.2), x1 - x0, 1.2, fc=c, ec='white'))
    note(ax, (x0 + x1) / 2, 6.1, t, c='k', fs=9.5)
arrow(ax, 0.5, 3.6, 21.5, 3.6, c='k', style='<->')
note(ax, 1.5, 3.1, 'más energía\n(λ corta)', fs=9, ha='left'); note(ax, 21.5, 3.1, 'menos energía\n(λ larga)', fs=9, ha='right')
note(ax, 11, 3.2, 'E = h·c / λ', c=BR, fs=13, bold=True)
for x, t, c in [(1.9, 'saca electrones\nde capas internas\n(XAS)', GR), (6.4, 'mueve electrones\nde valencia\n(UV-Vis, fluorescencia, CD)', PUR),
                (14.7, 'hace vibrar\nlos enlaces\n(IR)', RED), (19.5, 'hace girar\nla molécula / espines\n(RMN: Tema 7)', BR)]:
    note(ax, x, 1.2, t, c=c, fs=9.2, bold=True)
save(fig, 'f_espectro')

# ======================= 2. Niveles de energía: electrónicos y vibracionales =======================
fig, ax = new(10.5, 5.2, (0, 21), (0, 10.4))
def levels(y0, c, lab):
    ax.plot([2, 9], [y0, y0], color=c, lw=2.6)
    for i in range(1, 5): ax.plot([2, 9], [y0 + 0.42 * i, y0 + 0.42 * i], color=c, lw=0.9, alpha=0.7)
    note(ax, 1.6, y0, lab, c=c, fs=12, bold=True, ha='right')
levels(1.0, BLU, 'S₀'); levels(6.6, ORA, 'S₁')
wavy(ax, 3.2, 1.0, 3.2, 7.45, PUR, n=7)
note(ax, 3.0, 4.2, 'absorción\nUV-Vis\nΔE = h·ν', c=PUR, fs=10, ha='right', bold=True)
arrow(ax, 6.5, 1.0, 6.5, 1.84, c=RED, lw=2.2); note(ax, 6.7, 2.9, 'IR: solo sube\nun escalón\nvibracional', c=RED, fs=9.5, ha='left', bold=True)
note(ax, 5.5, 8.9, 'niveles de vibración (finos) dentro de cada nivel electrónico (gruesos)', c=GR, fs=9.5)
ax.add_patch(FancyBboxPatch((12.3, 1.0), 8.3, 7.6, boxstyle='round,pad=0.2', fc='#fbf6ef', ec=LN))
for k, (t, c) in enumerate([('Condición de Bohr:', BR), ('la luz solo se absorbe si su energía', 'k'), ('coincide con un salto: ΔE = h·ν', 'k'),
                            ('', 'k'), ('Regla de selección:', BR), ('no todos los saltos están «permitidos»', 'k'),
                            ('(Δl = ±1); los prohibidos absorben', 'k'), ('muy poco → ε pequeño', 'k'), ('', 'k'),
                            ('Por eso cada grupo absorbe a', BR), ('sus λ y con su intensidad (ε)', BR)]):
    note(ax, 12.7, 8.2 - 0.66 * k, t, c=c, fs=10, ha='left', bold=(c == BR))
save(fig, 'f_niveles')

# ======================= 3. Lambert-Beer =======================
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.5, 3.6), gridspec_kw=dict(width_ratios=[1.35, 1]))
a1.set_xlim(0, 14); a1.set_ylim(0, 6.5); a1.set_aspect('equal'); a1.axis('off')
a1.add_patch(Rectangle((5, 1.2), 3.2, 4, fc='#e6f0fb', ec='k', lw=1.5))
for _ in range(28):
    a1.add_patch(Circle((rng.uniform(5.3, 7.9), rng.uniform(1.5, 4.9)), 0.12, fc=PUR, ec='none'))
for y, w in [(2.4, 4), (3.2, 4), (4.0, 4)]:
    a1.add_patch(FancyArrowPatch((0.6, y), (5, y), arrowstyle='-|>', mutation_scale=14, color='#d6a500', lw=w))
    a1.add_patch(FancyArrowPatch((8.2, y), (12.6, y), arrowstyle='-|>', mutation_scale=12, color='#d6a500', lw=1.3))
a1.text(2.6, 5.0, 'I₀ (entra)', ha='center', fontsize=11, fontweight='bold')
a1.text(10.4, 5.0, 'I (sale)', ha='center', fontsize=11, fontweight='bold')
a1.annotate('', xy=(5, 0.7), xytext=(8.2, 0.7), arrowprops=dict(arrowstyle='<->', lw=1.4))
a1.text(6.6, 0.15, 'l (cubeta, 1 cm)', ha='center', fontsize=10)
a1.text(6.6, 5.6, 'concentración c', ha='center', fontsize=10, color=PUR, fontweight='bold')
c = np.linspace(0, 1, 50)
a2.plot(c, 1.1 * c, color=PUR, lw=2.5)
a2.set_xlabel('Concentración (mg/mL)'); a2.set_ylabel('Absorbancia A₂₈₀'); sty(a2)
a2.text(0.05, 1.0, 'A = ε · c · l', fontsize=14, color=BR, fontweight='bold')
a2.text(0.45, 0.25, 'recta: la pendiente es ε·l\n→ con A sacas c', fontsize=9.5, color=GR)
a2.set_xlim(0, 1); a2.set_ylim(0, 1.2)
fig.tight_layout(); save(fig, 'f_lambert')

# ======================= 4. Cromóforos de las proteínas =======================
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.5, 3.7))
wl = np.linspace(180, 320, 600)
pep = g(wl, 190, 8, 7.0) + g(wl, 220, 9, 0.25)
aro = g(wl, 280, 9, 0.35) + g(wl, 274, 6, 0.08) + g(wl, 225, 8, 0.9)
a1.plot(wl, pep + aro, color='k', lw=2.2, label='proteína entera')
a1.fill_between(wl, 0, pep, color=BLU, alpha=0.25, label='enlace peptídico (amidas)')
a1.set_yscale('log'); a1.set_ylim(0.03, 12); a1.set_xlim(180, 320)
a1.axvline(190, color=BLU, ls=':', lw=1); a1.axvline(220, color=BLU, ls=':', lw=1); a1.axvline(280, color=RED, ls=':', lw=1)
a1.text(191, 9, 'π→π*\n190 nm', fontsize=8.5, color=BLU); a1.text(222, 1.4, 'n→π*\n220 nm', fontsize=8.5, color=BLU)
a1.text(282, 0.6, 'aromáticos\n280 nm', fontsize=8.5, color=RED)
a1.set_xlabel('λ (nm)'); a1.set_ylabel('Absorbancia (escala log)'); a1.legend(frameon=False, fontsize=8, loc='upper right')
a1.set_title('UV lejano: el enlace peptídico\nUV cercano: los aromáticos', fontsize=10); sty(a1)
wl2 = np.linspace(240, 320, 400)
for nm, m, s, e, c in [('Trp (280 nm, ε = 5,6)', 280, 9, 5.6, BLU), ('Tyr (274 nm, ε = 1,4)', 274, 7, 1.4, GRN), ('Phe (257 nm, ε = 0,2)', 257, 6, 0.2, ORA)]:
    y = g(wl2, m, s, e)
    if nm.startswith('Phe'): y = y + g(wl2, 251, 2, 0.07) + g(wl2, 263, 2, 0.08)
    a2.plot(wl2, y, color=c, lw=2.2, label=nm)
a2.set_xlabel('λ (nm)'); a2.set_ylabel('ε (mM⁻¹ cm⁻¹)'); a2.legend(frameon=False, fontsize=8.5)
a2.set_title('Por qué A₂₈₀ «es» casi el Trp', fontsize=10); sty(a2)
fig.tight_layout(); save(fig, 'f_cromoforos')

# ======================= 5. Diagrama de Jablonski simplificado =======================
fig, ax = new(10.5, 5.6, (0, 21), (0, 11.2))
def lv(x0, x1, y0, c, lab, n=4):
    ax.plot([x0, x1], [y0, y0], color=c, lw=2.6)
    for i in range(1, n): ax.plot([x0, x1], [y0 + 0.4 * i, y0 + 0.4 * i], color=c, lw=0.8, alpha=0.7)
    note(ax, x0 - 0.3, y0, lab, c=c, fs=12, bold=True, ha='right')
lv(1.5, 11, 0.8, BLU, 'S₀'); lv(1.5, 11, 6.2, ORA, 'S₁'); lv(13.5, 18, 4.3, RED, 'T₁', 3)
arrow(ax, 2.6, 0.8, 2.6, 7.4, c=PUR, lw=3); note(ax, 2.6, 8.0, '① absorción\n(10⁻¹⁵ s)', c=PUR, fs=9.5, bold=True)
for k, yy in enumerate([7.4, 7.0, 6.6]):
    ax.add_patch(FancyArrowPatch((3.6 + k * 0.5, yy), (3.6 + k * 0.5, yy - 0.4), arrowstyle='->', mutation_scale=9, color=GR, lw=1.2, ls='--'))
note(ax, 5.0, 8.0, '② relajación vibracional:\npierde algo de energía\ncomo calor (10⁻¹² s)', c=GR, fs=9, ha='left')
wavy(ax, 6.5, 6.2, 6.5, 1.6, BLU, n=6, amp=0.18, lw=2.6)
note(ax, 6.8, 3.9, '③ fluorescencia\n(10⁻⁹ s):\nsale luz de\nMENOR energía', c=BLU, fs=9.5, bold=True, ha='left')
ax.add_patch(FancyArrowPatch((10.4, 6.2), (10.4, 0.85), arrowstyle='->', mutation_scale=12, color='#c89b1c', lw=2, ls=':'))
note(ax, 11.3, 2.6, 'sin luz\n(calor,\napagamiento)', c='#a07a10', fs=8.8, ha='left')
arrow(ax, 11.2, 6.2, 13.5, 4.5, c=RED, lw=1.6); note(ax, 12.0, 6.6, 'cruce entre\nsistemas', c=RED, fs=8.8)
wavy(ax, 15.8, 4.3, 15.8, 1.0, RED, n=5, amp=0.15, lw=2)
note(ax, 16.2, 2.6, 'fosforescencia\n(ms–s)', c=RED, fs=9.5, ha='left', bold=True)
save(fig, 'f_jablonski')

# ======================= 6. Desplazamiento de Stokes del Trp =======================
fig, ax = plt.subplots(figsize=(6.4, 3.5))
wl = np.linspace(240, 450, 500)
ab = g(wl, 280, 11) + 0.15 * g(wl, 290, 4)
em = np.where(wl < 348, g(wl, 348, 18), g(wl, 348, 30))
ax.plot(wl, ab, color=PUR, lw=2.4, label='absorción (excitación)')
ax.plot(wl, em, color=BLU, lw=2.4, label='emisión (fluorescencia)')
ax.annotate('', xy=(348, 1.08), xytext=(280, 1.08), arrowprops=dict(arrowstyle='<->', color=RED, lw=1.8))
ax.text(314, 1.13, 'desplazamiento de Stokes', ha='center', color=RED, fontsize=10, fontweight='bold')
ax.set_ylim(0, 1.3); ax.set_xlabel('λ (nm)'); ax.set_ylabel('intensidad (normalizada)'); ax.legend(frameon=False, fontsize=9, loc='upper right')
ax.text(282, 0.15, '280', color=PUR, fontsize=9); ax.text(350, 0.15, '≈ 340–350', color=BLU, fontsize=9); sty(ax)
fig.tight_layout(); save(fig, 'f_stokes')

# ======================= 7. El Trp como chivato de su entorno =======================
fig = plt.figure(figsize=(10.5, 4.0))
ax = fig.add_axes([0.0, 0.0, 0.52, 1.0]); ax.set_xlim(0, 12); ax.set_ylim(0, 9); ax.set_aspect('equal'); ax.axis('off')
ax.add_patch(Ellipse((3, 4.6), 5.0, 5.6, fc='#e8dcf5', ec=PUR, lw=2))
ax.add_patch(Circle((3, 4.6), 0.45, fc='#3a6cf0', ec='k', zorder=4)); note(ax, 3, 3.7, 'Trp enterrado', c='k', fs=9.5, bold=True)
for _ in range(16):
    a = rng.uniform(0, 2 * np.pi); r = rng.uniform(3.1, 4.1)
    ax.text(3 + r * np.cos(a) * 0.95, 4.6 + r * np.sin(a) * 1.05, 'H₂O', fontsize=7, color=TUR, ha='center')
note(ax, 3, 0.4, 'PLEGADA', c=PUR, fs=11, bold=True)
xs, ys = np.linspace(7, 11.4, 40), None
ax.plot(xs, 4.6 + 1.6 * np.sin(xs * 2.3) * np.exp(-(xs - 9.2) ** 2 / 8), color=PUR, lw=3)
ax.add_patch(Circle((9.2, 5.9), 0.45, fc='#29b6c9', ec='k', zorder=4)); note(ax, 9.2, 7.1, 'Trp expuesto\nal agua', c='k', fs=9.5, bold=True)
for _ in range(10):
    ax.text(rng.uniform(7, 11.5), rng.uniform(2.3, 8.3), 'H₂O', fontsize=7, color=TUR, ha='center')
note(ax, 9.2, 0.4, 'DESPLEGADA', c=PUR, fs=11, bold=True)
a2 = fig.add_axes([0.6, 0.16, 0.38, 0.78])
wl = np.linspace(300, 450, 400)
a2.plot(wl, np.where(wl < 332, g(wl, 332, 15), g(wl, 332, 26)), color='#3a6cf0', lw=2.4, label='plegada: λmax ≈ 330 nm')
a2.plot(wl, 0.55 * np.where(wl < 352, g(wl, 352, 18), g(wl, 352, 30)), color='#29b6c9', lw=2.4, label='desplegada: λmax ≈ 350 nm')
a2.annotate('', xy=(352, 0.62), xytext=(332, 1.03), arrowprops=dict(arrowstyle='->', color=RED, lw=1.6))
a2.text(356, 0.85, 'se va al rojo\ny (aquí) baja', color=RED, fontsize=9)
a2.set_xlabel('λ de emisión (nm)'); a2.set_ylabel('intensidad'); a2.legend(frameon=False, fontsize=8.2, loc='upper right'); a2.set_ylim(0, 1.25); sty(a2)
save(fig, 'f_trp_entorno')

# ======================= 8. Curva de desnaturalización seguida por fluorescencia =======================
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.5, 3.5))
d = np.linspace(0, 8, 300); Cm = 4.0; f = 1 / (1 + np.exp(-(d - Cm) * 2.2))
lam = 332 + 20 * f
a1.plot(d, lam, color=BLU, lw=2.4); a1.axvline(Cm, color=GR, ls=':', lw=1)
a1.text(Cm + 0.1, 333, 'punto medio\n(Cm o Tm)', fontsize=9, color=GR)
a1.text(0.2, 336, 'plegada', fontsize=10, color=PUR, fontweight='bold'); a1.text(5.6, 348, 'desplegada', fontsize=10, color=PUR, fontweight='bold')
a1.set_xlabel('[urea] (M)  o  temperatura'); a1.set_ylabel('λmax de emisión (nm)'); a1.set_title('Se sigue cuánto se mueve λmax', fontsize=10); sty(a1)
a2.plot(d, 1 - f, color=PUR, lw=2.4); a2.set_ylim(-0.05, 1.1)
a2.set_xlabel('[urea] (M)  o  temperatura'); a2.set_ylabel('fracción plegada'); a2.set_title('… y se pasa a fracción plegada (sigmoide)', fontsize=10); sty(a2)
a2.axhline(0.5, color=GR, ls=':', lw=1); a2.axvline(Cm, color=GR, ls=':', lw=1)
fig.tight_layout(); save(fig, 'f_desnat')

# ======================= 9. FRET =======================
fig = plt.figure(figsize=(10.8, 7.2))
# a) solapamiento
a1 = fig.add_axes([0.06, 0.58, 0.42, 0.36])
wl = np.linspace(420, 680, 500)
emD = np.where(wl < 520, g(wl, 520, 18), g(wl, 520, 30)); abA = np.where(wl < 590, g(wl, 590, 25), g(wl, 590, 14))
a1.plot(wl, emD, color=GRN, lw=2.4, label='emisión del donador'); a1.plot(wl, abA, color=RED, lw=2.4, label='absorción del aceptor')
a1.fill_between(wl, 0, np.minimum(emD, abA), color=ORA, alpha=0.6, label='solapamiento')
a1.set_xlabel('λ (nm)'); a1.set_yticks([]); a1.set_xlim(420, 780); a1.legend(frameon=False, fontsize=8.5, loc='center right'); a1.set_title('Requisito 1: que los espectros se solapen', fontsize=10); sty(a1)
# b) E frente a r
a2 = fig.add_axes([0.57, 0.58, 0.4, 0.36])
r = np.linspace(0, 12, 300); R0 = 5.0
a2.plot(r, 1 / (1 + (r / R0) ** 6), color=PUR, lw=2.6)
a2.axvline(R0, color=GR, ls=':'); a2.axhline(0.5, color=GR, ls=':')
a2.text(R0 + 0.2, 0.55, 'R₀ ≈ 5 nm:\nE = 50 %', fontsize=9, color=GR)
a2.text(6.6, 0.82, 'E = 1 / [1 + (r/R₀)⁶]', fontsize=11, color=BR, fontweight='bold')
a2.set_xlabel('distancia donador–aceptor r (nm)'); a2.set_ylabel('eficiencia FRET (E)'); a2.set_title('Requisito 2: que estén cerca (< 10 nm)', fontsize=10); sty(a2)
# c) esquema lejos / cerca
ax = fig.add_axes([0.02, 0.0, 0.96, 0.5]); ax.set_xlim(0, 24); ax.set_ylim(0, 9); ax.set_aspect('equal'); ax.axis('off')
for x0, cerca in [(1, False), (13, True)]:
    xd, xa = (x0 + 2.5, x0 + (5.0 if cerca else 9.5))
    ax.add_patch(Circle((xd, 4), 0.8, fc=GRN, ec='k', zorder=4)); note(ax, xd, 4, 'D', c='white', fs=12, bold=True)
    ax.add_patch(Circle((xa, 4), 0.8, fc=RED, ec='k', zorder=4)); note(ax, xa, 4, 'A', c='white', fs=12, bold=True)
    wavy(ax, xd - 2.3, 7.2, xd - 0.6, 4.7, '#3a6cf0', n=4, amp=0.13)
    note(ax, xd - 2.2, 7.9, 'excito\nsolo al D', c='#3a6cf0', fs=9)
    if cerca:
        arrow(ax, xd + 0.85, 4.4, xa - 0.85, 4.4, c=PUR, lw=2.6, rad=-0.5)
        note(ax, (xd + xa) / 2, 6.0, 'cede la energía\nsin luz', c=PUR, fs=9, bold=True)
        wavy(ax, xa + 0.6, 4.6, xa + 2.4, 7.0, RED, n=4, amp=0.13)
        note(ax, xa + 2.6, 7.7, 'emite el A\n(rojo)', c=RED, fs=9, bold=True)
        note(ax, x0 + 5, 1.2, 'CERCA (< 10 nm): FRET alto', c='k', fs=11, bold=True)
    else:
        wavy(ax, xd + 0.6, 4.6, xd + 2.4, 7.0, GRN, n=4, amp=0.13)
        note(ax, xd + 2.6, 7.7, 'emite el D\n(verde)', c=GRN, fs=9, bold=True)
        note(ax, x0 + 5.5, 1.2, 'LEJOS (> 10 nm): sin FRET', c='k', fs=11, bold=True)
note(ax, 12, 0.1, 'Requisito 3: que los dipolos estén bien orientados (si están perpendiculares, no hay FRET)', c=GR, fs=9.5)
save(fig, 'f_fret')

# ======================= 10. smFRET: histogramas de molécula única =======================
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.5, 3.6), gridspec_kw=dict(width_ratios=[1, 1.15]))
E = np.linspace(0, 1, 300)
for k, (fb, lab) in enumerate([(0.0, 'sin ligando'), (0.4, 'poco ligando'), (0.9, 'mucho ligando')]):
    off = 2.2 * (2 - k)
    y1 = (1 - fb) * g(E, 0.35, 0.07); y2 = fb * g(E, 0.65, 0.06)
    a1.fill_between(E, off, off + y1, color='#e86a5a', alpha=0.8); a1.fill_between(E, off, off + y2, color=PUR, alpha=0.75)
    a1.plot(E, off + y1 + y2, color='k', lw=0.8); a1.text(0.98, off + 0.9, lab, ha='right', fontsize=9)
a1.set_ylim(0, 7.4); a1.set_yticks([]); a1.set_xlabel('eficiencia FRET (E) de cada molécula'); a1.set_ylabel('nº de moléculas')
a1.set_title('Cada pico = una población', fontsize=10); sty(a1)
a1.text(0.2, 6.5, 'libre\n(extendida)', color='#c84a3a', fontsize=9, ha='center'); a1.text(0.8, 6.5, 'unida\n(más compacta)', color=PUR, fontsize=9, ha='center')
a2.set_xlim(0, 10); a2.set_ylim(0, 6); a2.axis('off')
a2.add_patch(Rectangle((0.3, 2.0), 9.4, 0.25, fc='#cfe6f7', ec='none'))
note(a2, 5, 1.5, 'volumen de detección del láser (≈ 1 fL)', c=GR, fs=9)
xs = np.linspace(1, 9, 60)
a2.plot(xs, 3.6 + 0.6 * np.sin(xs * 2.1), color=PUR, lw=3)
a2.add_patch(Circle((1.4, 3.6 + 0.6 * np.sin(1.4 * 2.1)), 0.32, fc=GRN, ec='k', zorder=5))
a2.add_patch(Circle((8.6, 3.6 + 0.6 * np.sin(8.6 * 2.1)), 0.32, fc=RED, ec='k', zorder=5))
note(a2, 1.4, 4.9, 'donador\n(en una Cys)', c=GRN, fs=9); note(a2, 8.6, 5.0, 'aceptor\n(en otra Cys)', c=RED, fs=9)
note(a2, 5, 0.5, 'muestra muy diluida (pM): las moléculas pasan de una en una\ny se calcula E para cada destello', c='k', fs=9.2)
save(fig, 'f_smfret')

# ======================= 11. Luz polarizada circular y elipticidad =======================
fig = plt.figure(figsize=(10.5, 3.6))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 24); ax.set_ylim(0, 8); ax.set_aspect('equal'); ax.axis('off')
def circ(cx, cy, r, c, sense, lab):
    t = np.linspace(0, 2 * np.pi * 0.85, 100); s = 1 if sense == 'L' else -1
    ax.plot(cx + r * np.cos(s * t), cy + r * np.sin(s * t), color=c, lw=2.4)
    te = 2 * np.pi * 0.85
    arrow(ax, cx + r * np.cos(s * (te - 0.2)), cy + r * np.sin(s * (te - 0.2)), cx + r * np.cos(s * te), cy + r * np.sin(s * te), c=c, lw=2.4)
    note(ax, cx, cy - r - 0.6, lab, c=c, fs=9.5, bold=True)
circ(2.2, 4.4, 1.3, BLU, 'L', 'izquierda (L)'); circ(5.6, 4.4, 1.3, RED, 'R', 'derecha (R)')
note(ax, 3.9, 7.4, 'antes: L y R iguales', c='k', fs=10, bold=True)
ax.add_patch(Ellipse((10.5, 4.4), 2.6, 3.4, fc='#f3e6c8', ec=BR, lw=2)); note(ax, 10.5, 4.4, 'muestra\nquiral', c=BR, fs=10, bold=True)
arrow(ax, 7.4, 4.4, 9.0, 4.4, c='k'); arrow(ax, 12.0, 4.4, 13.6, 4.4, c='k')
circ(15.2, 4.4, 0.8, BLU, 'L', 'L se absorbe más'); circ(18.2, 4.4, 1.3, RED, 'R', 'R se absorbe menos')
note(ax, 16.7, 7.4, 'después: tamaños distintos', c='k', fs=10, bold=True)
ax.add_patch(Ellipse((22.0, 4.4), 3.0, 1.0, fc='none', ec=PUR, lw=2.6))
ax.plot([22.0, 22.0 + 1.5 * np.cos(0.32)], [4.4, 4.4 + 0.5 * np.sin(0.32) * 1.4], color=PUR, lw=1.4)
note(ax, 22.0, 2.6, 'suma = elipse\nθ = elipticidad', c=PUR, fs=10, bold=True)
note(ax, 12, 0.6, 'CD: ΔA = A_L − A_R  →  θ = 32,99 · ΔA   ·   elipticidad molar [θ] = 3299 · Δε', c=BR, fs=11, bold=True)
save(fig, 'f_cd_luz')

# ======================= 12. Espectros de CD de referencia =======================
fig, ax = plt.subplots(figsize=(6.8, 4.0))
wl = np.linspace(185, 250, 400)
alpha = g(wl, 191, 5, 7.0) - g(wl, 208, 4.5, 3.6) - g(wl, 222, 7, 3.6)
beta = g(wl, 196, 5, 3.0) - g(wl, 217, 7, 1.9)
coil = -g(wl, 199, 5.5, 4.2) + g(wl, 218, 6, 0.35)
ax.plot(wl, alpha, color=RED, lw=2.6, label='hélice α'); ax.plot(wl, beta, color=TUR, lw=2.6, label='lámina β'); ax.plot(wl, coil, color='k', lw=2.4, label='desordenado (ovillo)')
ax.axhline(0, color=GR, lw=0.8)
for x, t, c, y in [(208, '208', RED, -4.95), (222, '222', RED, -4.95), (217, '217', TUR, -2.6), (199, '200', 'k', -5.0), (191, '190', RED, 7.4), (196, '195', TUR, 3.6)]:
    ax.text(x, y, t, ha='center', color=c, fontsize=9, fontweight='bold')
ax.set_xlabel('λ (nm)'); ax.set_ylabel('[θ] (× 10⁴ deg cm² dmol⁻¹)'); ax.legend(frameon=False, fontsize=9); ax.set_xlim(185, 250); ax.set_ylim(-5.6, 8); sty(ax)
fig.tight_layout(); save(fig, 'f_cd_ref')

# ======================= 13. CD lejano y cercano + mezcla =======================
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.5, 3.6))
mix = 0.4 * alpha + 0.3 * beta + 0.3 * coil
a1.plot(wl, alpha, color=RED, lw=1, ls='--', alpha=0.7); a1.plot(wl, beta, color=TUR, lw=1, ls='--', alpha=0.8); a1.plot(wl, coil, color='k', lw=1, ls='--', alpha=0.6)
a1.plot(wl, mix, color=PUR, lw=2.8, label='proteína real = 40 % α + 30 % β + 30 % ovillo')
a1.axhline(0, color=GR, lw=0.8); a1.set_xlabel('λ (nm)'); a1.set_ylabel('[θ]'); a1.legend(frameon=False, fontsize=8.3, loc='upper right'); a1.set_title('UV lejano (190–250 nm): estructura secundaria', fontsize=10); sty(a1)
wl2 = np.linspace(250, 320, 300)
nat = -g(wl2, 292, 2.5, 0.9) - g(wl2, 284, 3, 0.7) + g(wl2, 270, 5, 0.5) - g(wl2, 262, 3, 0.25)
a2.plot(wl2, nat, color=PUR, lw=2.6, label='plegada: bandas finas (Trp, Tyr, S–S\nfijos en un entorno quiral)')
a2.plot(wl2, 0.06 * np.sin(wl2 / 6), color='k', lw=2.2, label='desplegada: casi plana')
a2.axhline(0, color=GR, lw=0.8); a2.set_xlabel('λ (nm)'); a2.set_ylabel('[θ]'); a2.legend(frameon=False, fontsize=8.2, loc='upper right'); a2.set_title('UV cercano (250–320 nm): estructura terciaria', fontsize=10); sty(a2)
fig.tight_layout(); save(fig, 'f_cd_cercano')

# ======================= 14. Desnaturalización seguida por CD a 222 nm =======================
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.5, 3.5))
for T, c in [(20, '#3b1f78'), (50, '#7d5ab8'), (60, '#b49ad8'), (90, '#d9cfe8')]:
    fT = 1 / (1 + np.exp(-(T - 55) / 3.5))
    a1.plot(wl, (1 - fT) * alpha * 0.7 + fT * coil, color=c, lw=2.2, label=f'{T} °C')
a1.axvline(222, color=RED, ls=':', lw=1.2); a1.text(223, 2.5, 'se sigue\n222 nm', color=RED, fontsize=9)
a1.axhline(0, color=GR, lw=0.8); a1.set_xlabel('λ (nm)'); a1.set_ylabel('[θ]'); a1.legend(frameon=False, fontsize=8.5, title='al calentar', title_fontsize=8.5); sty(a1)
T = np.linspace(10, 95, 200); fT = 1 / (1 + np.exp(-(T - 55) / 3.5))
a2.plot(T, -(1 - fT) * 2.6 - 0.3, color=PUR, lw=2.6); a2.axvline(55, color=GR, ls=':'); a2.text(56, -2.6, 'Tm', color=GR, fontsize=10, fontweight='bold')
a2.text(14, -2.7, 'hélice', color=RED, fontsize=10, fontweight='bold'); a2.text(75, -0.6, 'ovillo', color='k', fontsize=10, fontweight='bold')
a2.set_xlabel('temperatura (°C)'); a2.set_ylabel('[θ]₂₂₂'); a2.set_title('Curva de fusión (CD a 222 nm)', fontsize=10); sty(a2)
fig.tight_layout(); save(fig, 'f_cd_tm')

# ======================= 15. IR: el enlace como un muelle =======================
fig, ax = new(10.5, 3.4, (0, 24), (0, 7.6))
def spring(x0, x1, y, c='k', n=9):
    xs = np.linspace(x0, x1, 200); ax.plot(xs, y + 0.3 * np.sin((xs - x0) / (x1 - x0) * n * 2 * np.pi), color=c, lw=1.6)
ax.add_patch(Circle((1.6, 4.8), 0.9, fc='#555555', ec='k')); spring(2.5, 5.6, 4.8); ax.add_patch(Circle((6.3, 4.8), 0.7, fc='#f08080', ec='k'))
note(ax, 1.6, 4.8, 'C', c='white', fs=13, bold=True); note(ax, 6.3, 4.8, 'O', c='white', fs=12, bold=True)
note(ax, 4.0, 2.9, 'ley de Hooke: F = −k·Δx', c=BR, fs=10.5, bold=True)
note(ax, 4.0, 1.9, 'frecuencia: ω₀ = √(k / m)', c=BR, fs=10.5, bold=True)
note(ax, 4.0, 0.7, 'muelle duro (k grande) o átomos\nligeros → vibra más rápido', c=GR, fs=9)
# amida I
ax.add_patch(FancyBboxPatch((9.2, 0.4), 14.4, 6.8, boxstyle='round,pad=0.1', fc='#fbf6ef', ec=LN))
pts = {'Ca1': (10.4, 3.2), 'C': (12.6, 4.2), 'O': (12.6, 6.2), 'N': (14.8, 3.2), 'H': (14.8, 1.4), 'Ca2': (17.0, 4.2)}
for a, b in [('Ca1', 'C'), ('C', 'N'), ('N', 'H'), ('N', 'Ca2')]:
    ax.plot(*zip(pts[a], pts[b]), color='k', lw=2)
ax.plot([12.45, 12.45], [4.3, 6.0], color='k', lw=2); ax.plot([12.75, 12.75], [4.3, 6.0], color='k', lw=2)
for k, (x, y) in pts.items():
    lab = {'Ca1': 'Cα', 'Ca2': 'Cα'}.get(k, k)
    col = {'O': RED, 'N': BLU, 'H': 'white', 'C': '#444444'}.get(k, '#888888')
    ax.add_patch(Circle((x, y), 0.55, fc=col, ec='k', zorder=4)); note(ax, x, y, lab, c='k' if k in ('H',) else 'white', fs=10, bold=True)
ax.add_patch(FancyArrowPatch((13.4, 6.2), (13.4, 4.9), arrowstyle='<->', mutation_scale=12, color=RED, lw=1.8))
note(ax, 13.6, 5.6, 'C=O se estira\n(lo principal)', c=RED, fs=9, ha='left', bold=True)
arrow(ax, 15.6, 1.4, 15.6, 2.2, c=BLU, rad=0.4); note(ax, 16.0, 1.6, 'C–N–H se dobla', c=BLU, fs=9, ha='left', bold=True)
note(ax, 20.4, 5.6, 'Banda amida I\n1600–1700 cm⁻¹', c=BR, fs=11.5, bold=True)
note(ax, 20.4, 3.6, 'si el C=O está en un\npuente de H, el muelle\nse «ablanda» y baja\nla frecuencia', c=GR, fs=9.2)
save(fig, 'f_ir_muelle')

# ======================= 16. IR: banda amida I según la estructura =======================
fig, ax = plt.subplots(figsize=(7.4, 3.7))
nu = np.linspace(1600, 1710, 500)
ax.plot(nu, g(nu, 1654, 9), color=RED, lw=2.4, label='hélice α: 1650–1658')
ax.plot(nu, g(nu, 1630, 7) + 0.25 * g(nu, 1688, 5), color=TUR, lw=2.4, label='lámina β: 1620–1640 (antiparalela: + 1688 débil)')
ax.plot(nu, 0.7 * g(nu, 1675, 14), color='k', lw=2.2, label='ovillo: ≈ 1675 (banda ancha)')
ax.invert_xaxis(); ax.set_yticks([]); ax.set_xlabel('número de onda (cm⁻¹)'); ax.set_ylabel('absorbancia')
ax.legend(frameon=False, fontsize=8.6, loc='upper left'); ax.set_ylim(0, 1.45); sty(ax)
fig.tight_layout(); save(fig, 'f_ir_amida')

# ======================= 17. Dos técnicas, dos Tm (intermediario) =======================
fig, ax = plt.subplots(figsize=(6.8, 3.6))
T = np.linspace(20, 90, 300)
fs = 1 / (1 + np.exp(-(T - 48) / 3)); fc = 1 / (1 + np.exp(-(T - 66) / 3))
ax.plot(T, fs, color=BLU, lw=2.6, label='fluorescencia de Trp (terciaria): Tm ≈ 48 °C')
ax.plot(T, fc, color=RED, lw=2.6, label='CD a 222 nm (secundaria): Tm ≈ 66 °C')
ax.fill_between(T, fc, fs, color=ORA, alpha=0.3)
ax.text(57, 0.45, 'intermediario:\nya sin terciaria,\naún con hélices', fontsize=9, ha='center', color='#a0620a', fontweight='bold')
ax.set_xlabel('temperatura (°C)'); ax.set_ylabel('fracción desplegada'); ax.legend(frameon=False, fontsize=8.4, loc='upper left'); sty(ax)
fig.tight_layout(); save(fig, 'f_tm_distintas')

# ======================= 18. BiFC y sondas extrínsecas =======================
fig, ax = new(10.5, 3.3, (0, 24), (0, 7.4))
def half(cx, cy, c, left=True):
    th = np.linspace(np.pi / 2, 3 * np.pi / 2, 50) if left else np.linspace(-np.pi / 2, np.pi / 2, 50)
    xs = cx + 1.0 * np.cos(th); ys = cy + 1.3 * np.sin(th)
    ax.add_patch(Polygon(list(zip(xs, ys)), closed=True, fc=c, ec='k', lw=1.2, zorder=3))
ax.add_patch(Circle((2.2, 5.2), 0.9, fc='#9bc4f0', ec='k')); note(ax, 2.2, 5.2, 'X', c='k', fs=12, bold=True)
half(4.0, 5.2, '#c9e8a8', left=True)
ax.add_patch(Circle((8.8, 5.2), 0.9, fc='#f0b49b', ec='k')); note(ax, 8.8, 5.2, 'Y', c='k', fs=12, bold=True)
half(7.0, 5.2, '#c9e8a8', left=False)
note(ax, 5.5, 2.9, 'separadas: no brilla', c=GR, fs=10, bold=True)
arrow(ax, 10.3, 5.2, 12.4, 5.2, c='k', lw=2); note(ax, 11.3, 6.0, 'X se une a Y', c='k', fs=9)
ax.add_patch(Circle((13.6, 5.2), 0.9, fc='#9bc4f0', ec='k')); note(ax, 13.6, 5.2, 'X', c='k', fs=12, bold=True)
ax.add_patch(Ellipse((15.4, 5.2), 2.0, 2.6, fc='#7ee05a', ec='k', lw=1.4, zorder=3))
ax.add_patch(Circle((17.2, 5.2), 0.9, fc='#f0b49b', ec='k')); note(ax, 17.2, 5.2, 'Y', c='k', fs=12, bold=True)
for a in [np.pi / 2, 3 * np.pi / 2, np.pi / 3, 2 * np.pi / 3, 4 * np.pi / 3, 5 * np.pi / 3]:
    ax.plot([15.4 + 1.3 * np.cos(a), 15.4 + 1.9 * np.cos(a)], [5.2 + 1.6 * np.sin(a), 5.2 + 2.1 * np.sin(a)], color='#3fb02a', lw=1.6)
note(ax, 15.4, 2.3, 'juntas: la proteína fluorescente\nse reconstruye y brilla', c=GRN, fs=10, bold=True)
note(ax, 21.3, 5.2, 'BiFC:\n«brilla = se unen»\n(en células)', c=BR, fs=10.5, bold=True)
note(ax, 12, 0.4, 'Cada mitad (p. ej. de YFP) se fusiona por genética a una de las dos proteínas', c=GR, fs=9.2)
save(fig, 'f_bifc')
print('ok')
