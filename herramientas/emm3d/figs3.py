"""Dibujos esquemáticos del Tema 1 (Estructura de Macromoléculas), estilo apuntes de Javier.
Uso: python figs3.py  -> crea out3/*.png (luego se pasan a JPEG en herramientas/img/emm01/).
"""
import os, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrow, FancyArrowPatch, Rectangle, Polygon, FancyBboxPatch, Ellipse, Arc
OUT = 'out3/'; os.makedirs(OUT, exist_ok=True)
BR, LN, GR = '#8c7252', '#cba67a', '#666666'
HEL, STR = '#e8202a', '#18b4c8'
CN, CO, CC, CS = '#1f3fd1', '#e8202a', '#333333', '#d4a000'
APO, POL = '#f2a541', '#7fb3ff'
plt.rcParams['font.family'] = 'DejaVu Sans'
rng = np.random.default_rng(3)

def new(w, h, xl, yl):
    fig, ax = plt.subplots(figsize=(w, h)); ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect('equal'); ax.axis('off'); return fig, ax

def save(fig, name):
    fig.savefig(OUT + name + '.png', dpi=130, bbox_inches='tight', facecolor='white'); plt.close(fig)

def mol(ax, atoms, bonds, fs=14):
    """atoms: k -> (x, y, texto, color); bonds: (a, b, orden)."""
    for a, b, o in bonds:
        x0, y0 = atoms[a][:2]; x1, y1 = atoms[b][:2]
        d = np.array([x1 - x0, y1 - y0]); L = np.hypot(*d); u = d / L; n = np.array([-u[1], u[0]])
        s0 = 0.28 if atoms[a][2] else 0; s1 = 0.28 if atoms[b][2] else 0
        p0 = np.array([x0, y0]) + u * s0; p1 = np.array([x1, y1]) - u * s1
        offs = [0] if o == 1 else [-0.07, 0.07]
        for k in offs:
            ax.plot([p0[0] + n[0] * k, p1[0] + n[0] * k], [p0[1] + n[1] * k, p1[1] + n[1] * k], color='k', lw=2, solid_capstyle='round', zorder=2)
    for k, (x, y, t, c) in atoms.items():
        if t:
            ax.text(x, y, t, ha='center', va='center', fontsize=fs, color=c, fontweight='bold', zorder=3)

def note(ax, x, y, t, c=GR, fs=10.5, ha='center', bold=False, va='center'):
    ax.text(x, y, t, ha=ha, va=va, fontsize=fs, color=c, fontweight='bold' if bold else 'normal', zorder=5)

def bubble(ax, x, y, t, fc, w=1.6, h=0.8, fs=11, tc='k'):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle='round,pad=0.08', fc=fc, ec='k', lw=1.2, zorder=3))
    ax.text(x, y, t, ha='center', va='center', fontsize=fs, zorder=4, color=tc, fontweight='bold')

def arrow(ax, x0, y0, x1, y1, c=GR, lw=1.6, style='->', rad=0.0, ms=16):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle=style, mutation_scale=ms, color=c, lw=lw, connectionstyle=f'arc3,rad={rad}', zorder=4))

# =============== 1. Efecto hidrofóbico (agua ordenada) ===============
fig, axs = plt.subplots(1, 2, figsize=(11, 4.6))
for ax in axs: ax.set_xlim(0, 10); ax.set_ylim(0, 8.6); ax.set_aspect('equal'); ax.axis('off')
def water_bg(ax, excl, n=170):
    pts = rng.uniform([0.2, 0.2], [9.8, 7.6], size=(n * 3, 2)); k = 0
    for p in pts:
        if all(np.hypot(*(p - np.array(c))) > r for c, r in excl):
            ax.add_patch(Circle(p, 0.13, fc='#cfe3ff', ec='#7fa6dd', lw=0.6)); k += 1
        if k >= n: break
def cage(ax, c, r):
    for t in np.linspace(0, 2 * np.pi, int(2 * np.pi * r / 0.36), endpoint=False):
        ax.add_patch(Circle((c[0] + r * np.cos(t), c[1] + r * np.sin(t)), 0.13, fc='#1f3fd1', ec='k', lw=0.6))
a = axs[0]; cs = [(2.4, 5.4), (7.3, 5.6), (4.8, 2.4)]
water_bg(a, [(c, 1.25) for c in cs])
for c in cs: a.add_patch(Circle(c, 0.62, fc=APO, ec='k', lw=1.2, zorder=3)); cage(a, c, 0.95)
a.set_title('Moléculas apolares SEPARADAS', fontsize=12, color=BR, fontweight='bold')
note(a, 5, 8.25, 'mucha superficie apolar → mucha agua ordenada en «jaulas» (azul oscuro)', fs=9.5)
note(a, 5, -0.15, 'el agua ordenada pierde ENTROPÍA → desfavorable', c=CO, fs=10.5, bold=True)
a = axs[1]; c0 = (5, 4.2)
cl = [(4.45, 4.0), (5.55, 4.0), (5.0, 4.9)]
water_bg(a, [(c0, 1.9)])
for c in cl: a.add_patch(Circle(c, 0.62, fc=APO, ec='k', lw=1.2, zorder=3))
for t in np.linspace(0, 2 * np.pi, 20, endpoint=False):
    a.add_patch(Circle((5.0 + 1.55 * np.cos(t), 4.3 + 1.5 * np.sin(t)), 0.13, fc='#1f3fd1', ec='k', lw=0.6))
a.set_title('Moléculas apolares JUNTAS', fontsize=12, color=BR, fontweight='bold')
note(a, 5, 8.25, 'menos superficie apolar → menos agua ordenada; el resto queda libre', fs=9.5)
note(a, 5, -0.15, 'el agua gana ENTROPÍA (ΔS > 0) → favorable = efecto hidrofóbico', c='#1a8a3a', fs=10.5, bold=True)
fig.tight_layout(); save(fig, 'f_hidro1')

# =============== 2. Plegamiento: núcleo hidrofóbico ===============
fig, ax = new(11, 3.8, (0, 22), (0, 7.6))
xs = np.linspace(0.8, 9.2, 15); ys = 3.6 + 1.3 * np.sin(xs * 1.25)
kinds = ['p', 'a', 'p', 'a', 'a', 'p', 'p', 'a', 'p', 'a', 'p', 'a', 'a', 'p', 'p']
ax.plot(xs, ys, color='k', lw=1.5, zorder=1)
for x, y, k in zip(xs, ys, kinds): ax.add_patch(Circle((x, y), 0.34, fc=APO if k == 'a' else POL, ec='k', zorder=2))
note(ax, 5, 6.7, 'Cadena desplegada', c=BR, fs=12, bold=True); note(ax, 5, 0.7, 'los residuos apolares quedan expuestos al agua', fs=10)
arrow(ax, 10.2, 3.7, 12.3, 3.7, c=BR, lw=2.5, ms=25); note(ax, 11.25, 4.5, 'se pliega', c=BR, fs=10.5, bold=True)
ax.add_patch(Circle((16.8, 3.7), 2.65, fc='#fbf6ee', ec=LN, lw=2, zorder=0))
ang = np.linspace(0, 2 * np.pi, 9, endpoint=False)
for t in ang: ax.add_patch(Circle((16.8 + 2.15 * np.cos(t), 3.7 + 2.15 * np.sin(t)), 0.34, fc=POL, ec='k', zorder=2))
for (dx, dy) in [(-0.45, 0.4), (0.45, 0.4), (0, -0.25), (-0.9, -0.45), (0.9, -0.45), (0, 1.15), (-0.45, -1.1)]:
    ax.add_patch(Circle((16.8 + dx, 3.7 + dy), 0.34, fc=APO, ec='k', zorder=2))
note(ax, 16.8, 6.95, 'Proteína plegada', c=BR, fs=12, bold=True)
note(ax, 20.3, 1.0, 'apolares DENTRO:\nnúcleo hidrofóbico', c='#b86a00', fs=10, bold=True)
note(ax, 20.6, 6.0, 'polares y\ncargados FUERA', c=CN, fs=10, bold=True)
ax.add_patch(Circle((0.8, 0.0), 0.25, fc=APO, ec='k')); note(ax, 1.2, 0.0, 'apolar (hidrofóbico)', ha='left', fs=9.5)
ax.add_patch(Circle((5.3, 0.0), 0.25, fc=POL, ec='k')); note(ax, 5.7, 0.0, 'polar / cargado (hidrofílico)', ha='left', fs=9.5)
save(fig, 'f_hidro2')

# =============== 3. Carbono alfa con sus 4 grupos + esqueleto ===============
fig, axs = plt.subplots(1, 2, figsize=(12, 4.8), gridspec_kw={'width_ratios': [1, 1.55]})
a = axs[0]; a.set_xlim(-4, 4); a.set_ylim(-3.6, 3.6); a.set_aspect('equal'); a.axis('off')
a.add_patch(Circle((0, 0), 0.62, fc='#bbbbbb', ec='k', lw=1.5, zorder=3)); note(a, 0, 0, 'Cα', c='k', fs=15, bold=True)
for (x, y), t, fc, lab in [((0, 2.4), 'H₂N', '#cfd8ff', 'grupo amino'), ((2.55, 0), 'COOH', '#ffd0d0', 'grupo carboxilo'),
                           ((0, -2.4), 'H', 'white', 'hidrógeno'), ((-2.55, 0), 'R', '#f3dcb8', 'cadena lateral\n(lo único que cambia)')]:
    a.plot([0, x * 0.72], [0, y * 0.72], 'k', lw=2.5, zorder=1)
    bubble(a, x, y, t, fc, w=1.5 if t != 'H' else 0.8, h=0.85, fs=14)
    dy = 0.85 if y >= 0 else -0.85
    note(a, x, y + dy if x == 0 else y - 0.85, lab, c=BR if t == 'R' else GR, fs=10, bold=(t == 'R'))
a.set_title('Un aminoácido', fontsize=13, color=BR, fontweight='bold')
a = axs[1]; a.set_xlim(-0.5, 13.2); a.set_ylim(-3.6, 3.6); a.set_aspect('equal'); a.axis('off')
atoms = {}; bonds = []; xs = 0.3
for i in range(3):
    x = xs + i * 4.1
    atoms[f'N{i}'] = (x, 0.6, 'N', CN); atoms[f'H{i}'] = (x, 1.75, 'H', 'k')
    atoms[f'A{i}'] = (x + 1.35, -0.1, 'Cα', CC); atoms[f'C{i}'] = (x + 2.7, 0.6, 'C', CC); atoms[f'O{i}'] = (x + 2.7, 1.85, 'O', CO)
    bonds += [(f'N{i}', f'H{i}', 1), (f'N{i}', f'A{i}', 1), (f'A{i}', f'C{i}', 1), (f'C{i}', f'O{i}', 2)]
    if i: bonds.append((f'C{i-1}', f'N{i}', 1))
    a.plot([x + 1.35, x + 1.35], [-0.4, -1.5], 'k', lw=2, zorder=1)
    bubble(a, x + 1.35, -2.0, f'R{i+1}', '#f3dcb8', w=1.1, h=0.8, fs=12)
mol(a, atoms, bonds, fs=14)
a.add_patch(FancyBboxPatch((-0.2, -0.55), 11.9, 2.75, boxstyle='round,pad=0.05', fc='none', ec=LN, lw=1.8, ls='--', zorder=0))
note(a, 6.0, 2.7, 'esqueleto o cadena principal: igual en todos (N–Cα–C=O repetido)', c=GR, fs=10)
note(a, 6.0, -3.25, 'para saber qué residuo es, mira SOLO la R de cada Cα', c=BR, fs=11, bold=True)
a.set_title('Tres residuos unidos en una cadena', fontsize=13, color=BR, fontweight='bold')
fig.tight_layout(); save(fig, 'f_calfa')

# =============== 4. Ionización ===============
fig, ax = new(11, 3.9, (0, 22), (0, 7.8))
note(ax, 0.2, 7.2, 'ÁCIDO (Asp, Glu): suelta su H⁺', c=CO, fs=12, ha='left', bold=True)
mol(ax, {'R': (1.0, 5.0, 'R', BR), 'C': (2.5, 5.0, 'C', CC), 'O1': (3.3, 6.2, 'O', CO), 'O2': (3.6, 4.1, 'O', CO), 'H': (4.8, 4.1, 'H', 'k')},
    [('R', 'C', 1), ('C', 'O1', 2), ('C', 'O2', 1), ('O2', 'H', 1)])
note(ax, 7.0, 5.15, '⇌', fs=26, c='k'); note(ax, 7.0, 6.25, 'pH > pKa', fs=10, c=BR, bold=True)
mol(ax, {'R': (8.8, 5.0, 'R', BR), 'C': (10.3, 5.0, 'C', CC), 'O1': (11.1, 6.2, 'O', CO), 'O2': (11.4, 4.1, 'O⁻', CO)},
    [('R', 'C', 1), ('C', 'O1', 2), ('C', 'O2', 1)])
note(ax, 13.3, 5.0, '+  H⁺', fs=15, c='k', bold=True)
note(ax, 18.3, 5.0, 'carboxilato: CARGA −\n(a pH 7, porque pKa ≈ 4 < 7)', c=CO, fs=10.5, bold=True)
note(ax, 0.2, 3.0, 'BASE (Lys): coge un H⁺', c=CN, fs=12, ha='left', bold=True)
mol(ax, {'R': (1.0, 1.2, 'R', BR), 'N': (2.6, 1.2, 'N', CN), 'H1': (3.4, 2.2, 'H', 'k'), 'H2': (3.4, 0.2, 'H', 'k')},
    [('R', 'N', 1), ('N', 'H1', 1), ('N', 'H2', 1)])
note(ax, 4.9, 1.2, '+  H⁺', fs=15, c='k', bold=True)
note(ax, 7.0, 1.35, '⇌', fs=26, c='k'); note(ax, 7.0, 2.45, 'pH < pKa', fs=10, c=BR, bold=True)
mol(ax, {'R': (8.8, 1.2, 'R', BR), 'N': (10.4, 1.2, 'N⁺', CN), 'H1': (11.2, 2.2, 'H', 'k'), 'H2': (11.2, 0.2, 'H', 'k'), 'H3': (11.8, 1.2, 'H', 'k')},
    [('R', 'N', 1), ('N', 'H1', 1), ('N', 'H2', 1), ('N', 'H3', 1)])
note(ax, 18.3, 1.2, 'amonio: CARGA +\n(a pH 7, porque pKa ≈ 10,5 > 7)', c=CN, fs=10.5, bold=True)
save(fig, 'f_ioniza')

# =============== 5. Formación del enlace peptídico ===============
fig, ax = new(12, 4.3, (0, 24), (0, 8.6))
def aa(x0, tag, r):
    at = {f'h{tag}': (x0, 5.2, 'H', 'k'), f'n{tag}': (x0 + 1.1, 5.2, 'N', CN), f'hn{tag}': (x0 + 1.1, 6.4, 'H', 'k'),
          f'a{tag}': (x0 + 2.3, 4.6, 'Cα', CC), f'c{tag}': (x0 + 3.5, 5.2, 'C', CC), f'o{tag}': (x0 + 3.5, 6.45, 'O', CO),
          f'oh{tag}': (x0 + 4.7, 4.6, 'O', CO), f'ho{tag}': (x0 + 5.7, 4.6, 'H', 'k')}
    bd = [(f'h{tag}', f'n{tag}', 1), (f'n{tag}', f'hn{tag}', 1), (f'n{tag}', f'a{tag}', 1), (f'a{tag}', f'c{tag}', 1), (f'c{tag}', f'o{tag}', 2), (f'c{tag}', f'oh{tag}', 1), (f'oh{tag}', f'ho{tag}', 1)]
    ax.plot([x0 + 2.3, x0 + 2.3], [4.3, 3.4], 'k', lw=2); bubble(ax, x0 + 2.3, 3.0, r, '#f3dcb8', w=0.9, h=0.7, fs=11)
    return at, bd
at1, b1 = aa(0.3, '1', 'R1'); at2, b2 = aa(7.9, '2', 'R2')
mol(ax, {**at1, **at2}, b1 + b2, fs=13)
note(ax, 7.1, 5.6, '+', fs=20, c='k', bold=True)
ax.add_patch(Ellipse((5.6, 4.6), 2.5, 1.2, fc='none', ec='#1a8a3a', lw=2, ls='--'))
ax.add_patch(Ellipse((8.4, 5.2), 1.2, 1.0, fc='none', ec='#1a8a3a', lw=2, ls='--'))
note(ax, 6.7, 7.6, 'el –OH de uno y un H del –NH₂ del otro salen como AGUA', c='#1a8a3a', fs=10.5, bold=True)
arrow(ax, 14.2, 5.0, 15.3, 5.0, c=BR, lw=2.5, ms=22)
ax.add_patch(Polygon([[15.6, 4.1], [20.7, 4.1], [20.7, 6.95], [15.6, 6.95]], closed=True, fc='#f3e6d0', ec=LN, lw=1.5, zorder=0))
mol(ax, {'a1': (16.1, 4.6, 'Cα', CC), 'c': (17.5, 5.2, 'C', CC), 'o': (17.5, 6.45, 'O', CO), 'n': (18.8, 4.6, 'N', CN), 'hn': (18.8, 3.4, 'H', 'k'), 'a2': (20.2, 5.2, 'Cα', CC)},
    [('a1', 'c', 1), ('c', 'o', 2), ('c', 'n', 1), ('n', 'hn', 1), ('n', 'a2', 1)], fs=13)
note(ax, 18.3, 1.9, 'ENLACE PEPTÍDICO (una amida)', c=BR, fs=11, bold=True)
note(ax, 18.3, 1.1, 'zona sombreada: el plano peptídico', fs=9.5)
note(ax, 22.6, 5.0, '+ H₂O', fs=15, c=CN, bold=True)
note(ax, 6.7, 1.3, 'aminoácido 1                                   aminoácido 2', fs=10.5)
save(fig, 'f_condensa')

# =============== 6. Resonancia + cis/trans ===============
fig, axs = plt.subplots(1, 3, figsize=(12.5, 4.0), gridspec_kw={'width_ratios': [1.25, 1, 1]})
for a in axs: a.axis('off'); a.set_aspect('equal')
a = axs[0]; a.set_xlim(0, 10); a.set_ylim(0, 6.2)
mol(a, {'c': (1.5, 3.2, 'C', CC), 'o': (1.5, 4.6, 'O', CO), 'n': (3.0, 3.2, 'N', CN)}, [('c', 'o', 2), ('c', 'n', 1)])
note(a, 3.0, 4.0, '··', fs=16, c=CN, bold=True)
note(a, 5.0, 3.5, '⟷', fs=24, c='k')
mol(a, {'c': (6.6, 3.2, 'C', CC), 'o': (6.6, 4.6, 'O⁻', CO), 'n': (8.1, 3.2, 'N⁺', CN)}, [('c', 'o', 1), ('c', 'n', 2)])
note(a, 5.0, 1.6, 'el par de e⁻ del N se reparte con el C=O (resonancia):\nel enlace C–N es medio doble → NO GIRA', c=BR, fs=10, bold=True)
a.set_title('¿Por qué es plano?', fontsize=12, color=BR, fontweight='bold')
def cistrans(a, cis):
    a.set_xlim(0, 7); a.set_ylim(-0.6, 6.2)
    a.add_patch(Polygon([[1.7, 1.6], [5.2, 1.6], [5.2, 4.6], [1.7, 4.6]], closed=True, fc='#f3e6d0', ec=LN, zorder=0))
    at = {'c': (3.0, 3.1, 'C', CC), 'n': (4.2, 3.1, 'N', CN), 'o': (2.4, 4.2, 'O', CO), 'a1': (2.1, 2.0, 'Cα', CC)}
    at['a2'] = (4.8, 2.0, 'Cα', CC) if cis else (4.8, 4.2, 'Cα', CC)
    at['h'] = (4.8, 4.2, 'H', 'k') if cis else (4.8, 2.0, 'H', 'k')
    mol(a, at, [('c', 'n', 1), ('c', 'o', 2), ('c', 'a1', 1), ('n', 'a2', 1), ('n', 'h', 1)], fs=13)
    r1 = (1.2, 1.0); r2 = (5.7, 1.0) if not cis else (3.5, 0.8)
    if cis: r1 = (2.5, 0.8)
    else: r2 = (5.7, 5.2)
    for p, l in [(r1, 'R1'), (r2, 'R2')]:
        a.add_patch(Circle(p, 0.62, fc='#f3dcb8', ec='k', alpha=0.9, zorder=1)); note(a, *p, l, c='k', fs=10, bold=True)
    if cis: note(a, 3.0, -0.25, '¡CHOQUE! (impedimento estérico)', c=CO, fs=10, bold=True)
    else: note(a, 3.5, -0.25, 'Cα en lados opuestos: sin choque', c='#1a8a3a', fs=10, bold=True)
    a.set_title('CIS' if cis else 'TRANS (casi siempre)', fontsize=12, color=BR, fontweight='bold')
cistrans(axs[1], False); cistrans(axs[2], True)
fig.tight_layout(); save(fig, 'f_cistrans')

# =============== 7. Persiana: planos + phi/psi ===============
fig, ax = new(12, 4.1, (0, 24), (-0.9, 7.6))
pts = [(1.0, 2.0), (6.0, 4.6), (11.0, 2.0), (16.0, 4.6), (21.0, 2.0)]
for i in range(4):
    (x0, y0), (x1, y1) = pts[i], pts[i + 1]
    d = np.array([x1 - x0, y1 - y0]); u = d / np.hypot(*d); n = np.array([-u[1], u[0]])
    p0 = np.array([x0, y0]) + u * 0.6; p1 = np.array([x1, y1]) - u * 0.6
    poly = [p0 + n * 0.9, p1 + n * 0.9, p1 - n * 0.9, p0 - n * 0.9]
    ax.add_patch(Polygon(poly, closed=True, fc='#f3e6d0', ec=LN, lw=2, zorder=1))
    m = (p0 + p1) / 2
    note(ax, m[0], m[1], 'C(=O)–N(H)', c=CC, fs=10, bold=True)
for i, (x, y) in enumerate(pts):
    ax.add_patch(Circle((x, y), 0.45, fc='#bbbbbb', ec='k', lw=1.5, zorder=3)); note(ax, x, y, 'Cα', c='k', fs=10, bold=True)
x, y = pts[2]
ax.add_patch(Arc((x - 1.15, y + 0.55), 1.1, 1.1, theta1=200, theta2=520, color=CO, lw=2.2, zorder=4))
note(ax, x - 1.15, y - 0.75, 'φ', c=CO, fs=20, bold=True)
ax.add_patch(Arc((x + 1.15, y + 0.55), 1.1, 1.1, theta1=20, theta2=340, color=CN, lw=2.2, zorder=4))
note(ax, x + 1.15, y - 0.75, 'ψ', c=CN, fs=20, bold=True)
note(ax, 6.0, 7.1, 'plano peptídico: RÍGIDO, no gira', c=BR, fs=11, bold=True); arrow(ax, 6.0, 6.75, 4.0, 3.9, c=BR)
note(ax, 15.5, 7.1, 'Cα = articulación: dos giros por residuo', c='k', fs=11, bold=True); arrow(ax, 14.0, 6.75, 11.4, 2.6, c=GR)
note(ax, 11.0, -0.4, 'φ: giro del enlace N–Cα        ψ: giro del enlace Cα–C', fs=11)
save(fig, 'f_phipsi')

# =============== 8. De la hélice al Ramachandran ===============
fig, axs = plt.subplots(1, 2, figsize=(11, 4.4), gridspec_kw={'width_ratios': [1, 1.1]})
a = axs[0]; a.set_xlim(0, 10); a.set_ylim(0, 9); a.axis('off'); a.set_aspect('equal')
for i in range(7):
    y = 0.8 + i * 1.12
    a.add_patch(Circle((2.0, y), 0.42, fc=HEL, ec='k')); note(a, 2.0, y, str(i + 1), c='w', fs=10, bold=True)
    note(a, 3.0, y, f'φ = −57°   ψ = −47°', ha='left', fs=11, c='k')
note(a, 5, 8.85, 'Hélice α: TODOS sus residuos\ntienen los mismos ángulos', c=BR, fs=11.5, bold=True, va='top')
a = axs[1]; a.set_xlim(-180, 180); a.set_ylim(-180, 180); a.set_aspect('equal')
a.axhline(0, color='#ccc', lw=0.8); a.axvline(0, color='#ccc', lw=0.8)
pts = rng.normal([-60, -45], [9, 8], size=(60, 2)); a.scatter(pts[:, 0], pts[:, 1], s=14, c=HEL, ec='k', lw=0.3, zorder=3)
pts = rng.normal([-125, 130], [14, 12], size=(45, 2)); a.scatter(pts[:, 0], pts[:, 1], s=14, c=STR, ec='k', lw=0.3, zorder=3)
a.set_xticks([-180, -90, 0, 90, 180]); a.set_yticks([-180, -90, 0, 90, 180])
a.set_xlabel('φ (grados)'); a.set_ylabel('ψ (grados)')
a.annotate('todos los residuos de\nlas hélices: UNA mancha', (-60, -45), (20, -120), fontsize=10, color=HEL, fontweight='bold', arrowprops=dict(arrowstyle='->', color=HEL))
a.annotate('residuos de las\nláminas β: OTRA mancha', (-125, 130), (5, 100), fontsize=10, color='#0f8394', fontweight='bold', arrowprops=dict(arrowstyle='->', color='#0f8394'))
a.set_title('Cada residuo = un punto (φ, ψ)', fontsize=12, color=BR, fontweight='bold')
fig.tight_layout(); save(fig, 'f_rama_idea')

# =============== 9. Hélice α: puentes i -> i+4 ===============
fig, axs = plt.subplots(1, 2, figsize=(12, 5.4), gridspec_kw={'width_ratios': [1.45, 1]})
a = axs[0]; a.set_xlim(-0.5, 13); a.set_ylim(-1.4, 5.2); a.axis('off'); a.set_aspect('equal')
for i in range(12):
    a.add_patch(Circle((i + 0.5, 0), 0.38, fc=HEL if 0 < i < 11 else '#f5a3a6', ec='k', zorder=3)); note(a, i + 0.5, 0, str(i + 1), c='w', fs=9.5, bold=True)
a.plot([0.5, 11.5], [0, 0], 'k', lw=1.5, zorder=1)
for i in range(8):
    h = 0.9 + 0.42 * (i % 4)
    xs = np.linspace(i + 0.5, i + 4.5, 40); ys = 0.4 + h * np.sin(np.pi * (xs - xs[0]) / 4)
    a.plot(xs, ys, color=CN if i % 2 == 0 else '#6f8ee8', lw=1.4, ls='--')
note(a, 6, 3.4, 'C=O del residuo i  ···  N–H del residuo i+4', c=CN, fs=11.5, bold=True)
note(a, 6, -1.05, 'Todos los residuos «se dan la mano» con el de 4 posiciones más allá →\nTODO el esqueleto queda emparejado dentro de la propia hélice', c='k', fs=10)
a.set_title('Los puentes de H de la hélice (secuencia estirada)', fontsize=12, color=BR, fontweight='bold')
a = axs[1]; a.set_xlim(-3.3, 3.3); a.set_ylim(-0.6, 9.3); a.axis('off'); a.set_aspect('equal')
r = 1.15; rise = 0.55; P = []
for i in range(16):
    t = np.deg2rad(100 * i); P.append((r * np.cos(t), 0.3 + rise * i, np.sin(t)))
for i in range(15):
    (x0, y0, z0), (x1, y1, z1) = P[i], P[i + 1]
    a.plot([x0, x1], [y0, y1], color='k', lw=2.2 if (z0 + z1) > 0 else 1.0, alpha=1 if (z0 + z1) > 0 else 0.45, zorder=3 if (z0 + z1) > 0 else 1)
for i in range(12):
    (x0, y0, _), (x1, y1, _) = P[i], P[i + 4]
    a.plot([x0, x1], [y0 + 0.12, y1 - 0.12], color=CN, ls=':', lw=1.6, zorder=2)
for i, (x, y, z) in enumerate(P):
    a.add_patch(Circle((x, y), 0.16, fc=HEL, ec='k', zorder=4, alpha=1 if z > 0 else 0.55))
    if i % 3 == 0:
        dx = 0.95 * np.sign(x) if abs(x) > 0.2 else 0.9
        a.plot([x, x + dx], [y, y], color=BR, lw=1.5, zorder=2); a.add_patch(Circle((x + dx, y), 0.2, fc='#f3dcb8', ec='k', zorder=4))
note(a, 0, 9.15, 'Vista de lado', c=BR, fs=12, bold=True)
note(a, 2.55, 1.0, 'R hacia\nfuera', c=BR, fs=9.5, bold=True)
note(a, -2.6, 4.6, 'puentes de H\n(punteado azul)\n≈ paralelos\nal eje', c=CN, fs=9.5, bold=True)
note(a, 0, -0.45, '3,6 residuos por vuelta · 0,15 nm por residuo', fs=9.5)
fig.tight_layout(); save(fig, 'f_helice_hb')

# =============== 10. Láminas β ===============
fig, axs = plt.subplots(1, 3, figsize=(12.5, 4.6), gridspec_kw={'width_ratios': [1, 1, 1.25]})
for a in axs: a.axis('off'); a.set_aspect('equal')
def strand(a, x, up, y0=0.6, y1=5.2):
    if up: a.add_patch(FancyArrow(x, y0, 0, y1 - y0, width=0.55, head_width=1.0, head_length=0.6, length_includes_head=True, fc=STR, ec='k', zorder=3))
    else: a.add_patch(FancyArrow(x, y1, 0, -(y1 - y0), width=0.55, head_width=1.0, head_length=0.6, length_includes_head=True, fc=STR, ec='k', zorder=3))
a = axs[0]; a.set_xlim(-0.6, 5.6); a.set_ylim(-0.9, 7.0)
for k, x in enumerate([0.6, 2.5, 4.4]): strand(a, x, k % 2 == 0)
for x0 in [0.6, 2.5]:
    for y in [1.4, 2.6, 3.8]: a.plot([x0 + 0.3, x0 + 1.6], [y, y], color=CN, ls=':', lw=2)
a.add_patch(Arc((1.55, 5.15), 1.9, 1.5, theta1=0, theta2=180, color=GR, lw=2)); a.add_patch(Arc((3.45, 0.65), 1.9, 1.5, theta1=180, theta2=360, color=GR, lw=2))
a.set_title('ANTIPARALELA ↑↓↑', fontsize=12, color=BR, fontweight='bold')
note(a, 2.5, 6.4, 'se unen con giros cortos', fs=9.5); note(a, 2.5, -0.55, 'puentes de H rectos', c=CN, fs=10, bold=True)
a = axs[1]; a.set_xlim(-0.6, 6.4); a.set_ylim(-0.9, 7.0)
for x in [0.6, 2.5]: strand(a, x, True)
for y0 in [1.2, 2.4, 3.6]: a.plot([0.9, 2.2], [y0, y0 + 0.5], color=CN, ls=':', lw=2)
a.plot([0.6, 0.6, 4.0, 4.0], [5.25, 5.9, 5.9, 5.2], color=GR, lw=2)
a.add_patch(FancyBboxPatch((3.65, 0.9), 0.7, 4.3, boxstyle='round,pad=0.02,rounding_size=0.3', fc=HEL, ec='k', zorder=3))
a.plot([4.0, 4.0, 2.5, 2.5], [0.9, 0.1, 0.1, 0.6], color=GR, lw=2)
note(a, 5.4, 3.0, 'conector\nlargo:\nhélice α', c=HEL, fs=10, bold=True)
a.set_title('PARALELA ↑↑', fontsize=12, color=BR, fontweight='bold')
note(a, 2.6, 6.55, 'la 1 acaba arriba y la 2\nempieza abajo: hay que volver', fs=9.5); note(a, 2.0, -0.55, 'puentes de H inclinados', c=CN, fs=10, bold=True)
a = axs[2]; a.set_xlim(-0.3, 8.3); a.set_ylim(-0.9, 7.0)
xs = np.arange(0.4, 8.0, 1.0); ys = [3.0 + 0.35 * (-1) ** i for i in range(len(xs))]
a.plot(xs, ys, color='k', lw=2.5)
for i, (x, y) in enumerate(zip(xs, ys)):
    a.add_patch(Circle((x, y), 0.14, fc='#bbbbbb', ec='k', zorder=3))
    up = i % 2 == 0
    a.plot([x, x], [y, y + (1.3 if up else -1.3)], color='k', lw=1.5)
    a.add_patch(Circle((x, y + (1.6 if up else -1.6)), 0.32, fc=APO if up else POL, ec='k', zorder=3))
note(a, 4.0, 6.7, 'Hebra vista de lado: zigzag', c=BR, fs=11, bold=True)
note(a, 4.0, 5.85, 'cara de arriba: apolar', c='#b86a00', fs=10, bold=True)
note(a, 4.0, 0.2, 'cara de abajo: polar', c=CN, fs=10, bold=True)
note(a, 4.0, -0.6, 'las R se alternan arriba / abajo', fs=9.5)
fig.tight_layout(); save(fig, 'f_laminas')

# =============== 11. α/β frente a α+β ===============
fig, axs = plt.subplots(2, 2, figsize=(12, 6.4), gridspec_kw={'width_ratios': [1.35, 1]})
for a in axs.flat: a.axis('off'); a.set_aspect('equal')
def seq(a, items, title):
    a.set_xlim(0, 15); a.set_ylim(0, 4)
    x = 0.4; a.plot([0.2, 14.8], [2, 2], color=GR, lw=1.5, zorder=0)
    for t in items:
        if t == 'b': a.add_patch(FancyArrow(x, 2, 1.4, 0, width=0.6, head_width=1.0, head_length=0.45, length_includes_head=True, fc=STR, ec='k')); x += 1.75
        else: a.add_patch(FancyBboxPatch((x, 1.55), 1.4, 0.9, boxstyle='round,pad=0.05,rounding_size=0.4', fc=HEL, ec='k')); x += 1.75
    note(a, 0.2, 3.6, title, c=BR, fs=12, bold=True, ha='left'); note(a, 0.3, 0.6, 'N', fs=11, bold=True); note(a, 14.7, 0.6, 'C', fs=11, bold=True)
seq(axs[0, 0], 'babababa', 'α/β: en la SECUENCIA se ALTERNAN (β-α-β-α…)')
seq(axs[1, 0], 'aaaabbbb', 'α+β: en la SECUENCIA van SEPARADAS (α α α … β β β …)')
a = axs[0, 1]; a.set_xlim(0, 9); a.set_ylim(0, 5)
for i in range(4): a.add_patch(FancyArrow(3.0 + i * 0.85, 1.0, 0, 3.0, width=0.5, head_width=0.75, head_length=0.45, length_includes_head=True, fc=STR, ec='k', zorder=3))
for x, y in [(1.4, 1.5), (1.4, 3.3), (7.6, 1.5), (7.6, 3.3)]: a.add_patch(Ellipse((x, y), 1.2, 1.2, fc=HEL, ec='k'))
note(a, 4.3, 4.7, 'lámina PARALELA rodeada de hélices', fs=10.5, c='k', bold=True)
a = axs[1, 1]; a.set_xlim(0, 9); a.set_ylim(0, 5)
for i, up in enumerate([True, False, True, False]):
    x = 4.8 + i * 0.95
    a.add_patch(FancyArrow(x, 1.0 if up else 4.0, 0, 3.0 if up else -3.0, width=0.5, head_width=0.75, head_length=0.45, length_includes_head=True, fc=STR, ec='k', zorder=3))
for x, y in [(1.2, 1.4), (2.6, 1.4), (1.2, 3.0), (2.6, 3.0)]: a.add_patch(Ellipse((x, y), 1.2, 1.2, fc=HEL, ec='k'))
note(a, 4.5, 4.7, 'zona de hélices + zona de lámina ANTIPARALELA', fs=10.5, c='k', bold=True)
fig.tight_layout(); save(fig, 'f_clases')

# =============== 12. Barril TIM visto desde arriba ===============
fig, ax = new(6.4, 6.4, (-5, 5), (-5.2, 5.2))
for i in range(8):
    t = np.deg2rad(90 - 45 * i)
    xb, yb = 1.55 * np.cos(t), 1.55 * np.sin(t); xa, ya = 3.55 * np.cos(t - np.deg2rad(22)), 3.55 * np.sin(t - np.deg2rad(22))
    ax.add_patch(Circle((xb, yb), 0.45, fc=STR, ec='k', zorder=3)); note(ax, xb, yb, f'β{i+1}', c='k', fs=9.5, bold=True)
    ax.add_patch(Circle((xa, ya), 0.72, fc=HEL, ec='k', zorder=3)); note(ax, xa, ya, f'α{i+1}', c='w', fs=10, bold=True)
    tn = np.deg2rad(90 - 45 * (i + 1)); xn, yn = 1.55 * np.cos(tn), 1.55 * np.sin(tn)
    arrow(ax, xb * 1.25, yb * 1.25, xa * 0.82, ya * 0.82, c=GR, lw=1.2, ms=10)
    arrow(ax, xa * 0.8, ya * 0.8, xn * 1.3, yn * 1.3, c=GR, lw=1.2, ms=10, rad=0.2)
note(ax, 0, 0, 'barril de\n8 hebras\nparalelas', c='#0f8394', fs=9.5, bold=True)
note(ax, 0, 4.85, 'Visto desde arriba (eje del barril)', c=BR, fs=12, bold=True)
note(ax, 0, -4.85, 'β → α → β → α … ocho veces: las hebras dentro, las hélices fuera', fs=9.5)
save(fig, 'f_tim_esq')

# =============== 13. Las tres soluciones de las proteínas β ===============
fig, axs = plt.subplots(1, 3, figsize=(12, 4.2))
for a in axs: a.axis('off'); a.set_aspect('equal'); a.set_xlim(-3.2, 3.2); a.set_ylim(-3.2, 3.6)
a = axs[0]
for k in range(10):
    t = np.deg2rad(90 + 36 * k); x = 1.9 * np.cos(t); front = np.sin(t) < 0
    a.add_patch(FancyArrow(x, -1.8 if k % 2 == 0 else 1.8, 0, 3.6 if k % 2 == 0 else -3.6, width=0.32, head_width=0.55, head_length=0.4,
                           length_includes_head=True, fc=STR, ec='k', alpha=1 if front else 0.35, zorder=3 if front else 1))
a.add_patch(Ellipse((0, 2.05), 4.2, 1.0, fc='none', ec=GR, ls='--')); a.add_patch(Ellipse((0, -2.05), 4.2, 1.0, fc='none', ec=GR, ls='--'))
a.set_title('BARRIL: la lámina se cierra', fontsize=11.5, color=BR, fontweight='bold')
note(a, 0, -2.95, 'GFP, porinas', fs=10)
a = axs[1]
for layer, (dy, al) in enumerate([(0.6, 0.4), (-0.6, 1.0)]):
    for k in range(4):
        x = -1.9 + k * 1.25 + (0.4 if layer == 0 else 0)
        a.add_patch(FancyArrow(x, -1.7 + dy if k % 2 == 0 else 1.7 + dy, 0, 3.4 if k % 2 == 0 else -3.4, width=0.42, head_width=0.7, head_length=0.4,
                               length_includes_head=True, fc=STR, ec='k', alpha=al, zorder=layer + 1))
a.set_title('SÁNDWICH: dos láminas enfrentadas', fontsize=11.5, color=BR, fontweight='bold')
note(a, 0, -2.95, 'greca (Ig, cristalina) y jelly roll (TNF, virus)', fs=9.5)
a = axs[2]
for b in range(6):
    t0 = np.deg2rad(90 + 60 * b)
    for s in range(4):
        rr = 1.0 + s * 0.55; perp = t0 + np.pi / 2; c = np.array([rr * np.cos(t0), rr * np.sin(t0)])
        d = np.array([np.cos(perp), np.sin(perp)]) * (0.45 if s % 2 == 0 else -0.45)
        a.add_patch(FancyArrow(*(c - d), *(2 * d), width=0.16, head_width=0.3, head_length=0.18, length_includes_head=True, fc=STR, ec='k', lw=0.6))
a.add_patch(Circle((0, 0), 0.4, fc='white', ec=GR, ls='--'))
a.set_title('PROPULSOR: láminas en círculo', fontsize=11.5, color=BR, fontweight='bold')
note(a, 0, -2.95, 'cada pala = 4 hebras (neuraminidasa)', fs=9.5)
fig.tight_layout(); save(fig, 'f_beta3')

# =============== 14. Membrana: hélice y barril ===============
fig, ax = new(11, 4.6, (0, 22), (-0.6, 9.2))
for y0, up in [(5.4, True), (2.6, False)]:
    for x in np.arange(0.4, 21.8, 0.55):
        if 7.3 < x < 9.7 or 13.4 < x < 18.9: continue
        ax.add_patch(Circle((x, y0 + (0.5 if up else -0.5)), 0.22, fc='#c9b18a', ec='k', lw=0.5))
        ax.plot([x - 0.06, x - 0.06], [y0 + (0.28 if up else -0.28), y0 - (0.9 if up else -0.9)], color='#b8a27f', lw=1)
        ax.plot([x + 0.06, x + 0.06], [y0 + (0.28 if up else -0.28), y0 - (0.9 if up else -0.9)], color='#b8a27f', lw=1)
note(ax, 3.2, 4.0, 'interior de la bicapa:\nHIDROFÓBICO y SIN AGUA', c=BR, fs=10, bold=True)
ax.add_patch(FancyBboxPatch((7.75, 1.0), 1.5, 6.0, boxstyle='round,pad=0.05,rounding_size=0.7', fc=HEL, ec='k', zorder=3))
ax.text(8.5, 4.0, 'hélice α', color='w', fontsize=11, fontweight='bold', rotation=90, ha='center', va='center', zorder=5)
ax.annotate('', (10.1, 1.5), (10.1, 6.5), arrowprops=dict(arrowstyle='<->', color='k'))
ax.text(11.6, 4.0, '~20 residuos\napolares\n× 0,15 nm ≈ 3 nm', fontsize=9.5, ha='center', va='center', zorder=6, bbox=dict(fc='white', ec=LN, boxstyle='round'))
for k in range(8):
    x = 13.8 + k * 0.62
    ax.add_patch(FancyArrow(x, 1.2 if k % 2 == 0 else 6.8, 0, 5.6 if k % 2 == 0 else -5.6, width=0.36, head_width=0.55, head_length=0.4, length_includes_head=True, fc=STR, ec='k', zorder=3))
ax.add_patch(Rectangle((15.3, 1.2), 1.95, 5.6, fc='#cfe3ff', ec='none', alpha=0.85, zorder=4)); note(ax, 16.27, 4.0, 'poro\ncon\nagua', c=CN, fs=9.5, bold=True)
note(ax, 8.5, 8.6, 'Haz de hélices: cada hélice\nempareja su propio esqueleto', c=HEL, fs=10, bold=True)
note(ax, 16.2, 8.6, 'Barril β: cada hebra se empareja con sus\nvecinas; fuera apolar, dentro polar', c='#0f8394', fs=10, bold=True)
note(ax, 11.0, -0.35, 'Una hebra β SOLA dejaría C=O y N–H sin pareja dentro de la membrana: imposible', c=CO, fs=10, bold=True)
save(fig, 'f_membrana')

# =============== 15. Pro: rígida y sin H ===============
fig, axs = plt.subplots(1, 2, figsize=(10, 3.6))
for a in axs: a.axis('off'); a.set_aspect('equal'); a.set_xlim(0, 8); a.set_ylim(0, 5.6)
a = axs[0]
mol(a, {'c0': (1.0, 2.6, 'C', CC), 'n': (2.5, 2.6, 'N', CN), 'h': (2.5, 3.9, 'H', 'k'), 'a': (4.0, 2.0, 'Cα', CC), 'c': (5.5, 2.6, 'C', CC)}, [('c0', 'n', 1), ('n', 'h', 1), ('n', 'a', 1), ('a', 'c', 1)])
a.plot([4.0, 4.0], [1.7, 0.9], 'k', lw=2); bubble(a, 4.0, 0.55, 'R', '#f3dcb8', w=0.8, h=0.6)
note(a, 2.5, 5.0, 'el N–H puede DAR un puente de H', c=CN, fs=10.5, bold=True)
a.set_title('Residuo normal', fontsize=12, color=BR, fontweight='bold')
a = axs[1]
mol(a, {'c0': (1.0, 2.6, 'C', CC), 'n': (2.5, 2.6, 'N', CN), 'a': (4.0, 2.0, 'Cα', CC), 'c': (5.5, 2.6, 'C', CC),
        'cb': (4.3, 0.6, 'C', CC), 'cg': (3.0, 0.1, 'C', CC), 'cd': (2.2, 1.3, 'C', CC)},
    [('c0', 'n', 1), ('n', 'a', 1), ('a', 'c', 1), ('a', 'cb', 1), ('cb', 'cg', 1), ('cg', 'cd', 1), ('cd', 'n', 1)])
a.add_patch(Polygon([[2.5, 2.6], [4.0, 2.0], [4.3, 0.6], [3.0, 0.1], [2.2, 1.3]], closed=True, fc='#f3dcb8', ec='none', zorder=0))
note(a, 2.5, 3.5, 'sin H', c=CO, fs=11, bold=True)
note(a, 6.4, 0.8, 'anillo cerrado\nsobre el N →\nφ no puede girar', c=BR, fs=10, bold=True)
note(a, 3.5, 5.0, 'no puede DAR puente de H → rompe la hélice', c=CO, fs=10.5, bold=True)
a.set_title('Prolina', fontsize=12, color=BR, fontweight='bold')
fig.tight_layout(); save(fig, 'f_pro')

# =============== 16. Dominios ===============
fig, ax = new(10, 3.6, (0, 20), (0, 7))
for cx, lab in [(5, 'DOMINIO 1'), (14.5, 'DOMINIO 2')]:
    ax.add_patch(Ellipse((cx, 3.5), 7.0, 5.0, fc='#fbf6ee', ec=LN, lw=2))
    ax.add_patch(Ellipse((cx, 3.4), 3.8, 2.0, fc=APO, ec='k', alpha=0.85)); note(ax, cx, 3.4, 'su propio\nnúcleo hidrofóbico', fs=9, c='k', bold=True)
    note(ax, cx, 6.35, lab, c=BR, fs=11.5, bold=True)
xs = np.linspace(8.5, 11.0, 30); ax.plot(xs, 3.5 + 0.35 * np.sin((xs - 8.5) * 5), color='k', lw=2.5)
note(ax, 9.75, 2.4, 'conector\n(bisagra)', fs=9.5)
note(ax, 10, 0.3, 'Una sola cadena, dos regiones que se pliegan cada una por su cuenta', fs=10.5, c='k')
save(fig, 'f_dominios')
print('ok')
