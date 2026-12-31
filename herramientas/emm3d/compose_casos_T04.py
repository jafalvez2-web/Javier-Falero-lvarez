# Casos típicos del Tema 4 (SAXS): para cada situación de la proteína, sus cuatro gráficas (I(q), Guinier, Kratky y P(r))
# calculadas con la fórmula de Debye sobre los Cα de estructuras reales, y la molécula en 3D a la derecha.
# La curva gris de cada fila es la referencia: la lisozima (1LYZ) o, para el trímero, una sola subunidad de RSL (2BT9).
import sys, numpy as np
sys.path.insert(0, '.'); import saxs_t4 as X
from casos_lib import *
P, R, I = sys.argv[1], sys.argv[2], sys.argv[3]
rng = np.random.default_rng(3); q = np.linspace(0.004, 0.45, 220)
def chain2(n, seed, stiff=0.6):
    r = np.random.default_rng(seed); Y = [np.zeros(3)]; d = np.array([1., 0, 0])
    while len(Y) < n:
        v = stiff*d + r.normal(size=3)*0.6; v /= np.linalg.norm(v); p = Y[-1] + 3.8*v
        if len(Y) > 3 and np.min(np.linalg.norm(np.array(Y[:-3]) - p, axis=1)) < 4.5: continue
        Y.append(p); d = v
    return np.array(Y)
def rot():
    a = rng.normal(size=(3, 3)); Q, _ = np.linalg.qr(a); return Q
LYZ = X.load(f'{P}/1LYZ.pdb'); CAM = X.load(f'{P}/1CLL.pdb'); RSL = X.load(f'{P}/2BT9.pdb'); RSLA = X.load(f'{P}/2BT9.pdb', 'A')
L0 = LYZ - LYZ.mean(0); cen = [np.zeros(3)]
while len(cen) < 30:
    b = cen[rng.integers(len(cen))]; v = rng.normal(size=3); v /= np.linalg.norm(v); c = b + 34*v
    if all(np.linalg.norm(c - o) > 30 for o in cen): cen.append(c)
AGG = np.vstack([L0 @ rot().T + c for c in cen])
UNF = [chain2(129, k) for k in range(16)]
def hist(Y, rmax=420, n=210):
    d = X.dists(Y); h, e = np.histogram(d, bins=n, range=(0, rmax)); return (e[1:] + e[:-1])/2, 2*h
def per_mass(Ilist):  # I/c ∝ suma de I_i / N_i (cada especie con su fracción en masa)
    return sum(w*Ii/N for w, Ii, N in Ilist)
sp = {}
def add(name, Y): sp[name] = (X.iq(Y, q), len(Y), *hist(Y))
add('lyz', LYZ); add('cam', CAM); add('rsl', RSL); add('rsla', RSLA); add('agg', AGG)
Iu = np.mean([X.iq(Y, q) for Y in UNF], 0); hu = np.mean([hist(Y)[1] for Y in UNF], 0); sp['unf'] = (Iu, 129, hist(UNF[0])[0], hu)
def mix(parts):
    Iq = sum(w*sp[k][0]/sp[k][1] for w, k in parts); r = sp[parts[0][1]][2]; Pr = sum(w*sp[k][3]/sp[k][1] for w, k in parts); return Iq, r, Pr
rows = [
 ('1 · Globular y compacta', [(1, 'lyz')], None, '#d62728', [('x4b_lyz', '#d62728', 'lisozima')]),
 ('2 · Oligómero (trímero)', [(1, 'rsl')], [(1, 'rsla')], '#2e9d5b', [('x4b_rsl_a_g', '#8a8a8a', 'subunidad\n(gris)'), ('x4b_rsl', '#2e9d5b', 'trímero')]),
 ('3 · Con un 1 % de agregados', [(0.99, 'lyz'), (0.01, 'agg')], [(1, 'lyz')], '#8b1a1a', [('x4b_lyz_g', '#8a8a8a', 'sin agregados\n(gris)'), ('x4b_agreg', '#8b1a1a', 'con agregados')]),
 ('4 · Desplegada o desordenada', [(1, 'unf')], [(1, 'lyz')], '#ef6c00', [('x4b_lyz_g', '#8a8a8a', 'plegada\n(gris)'), ('x4b_coil', '#ef6c00', 'desplegada')]),
 ('5 · Alargada, con dos dominios', [(1, 'cam')], [(1, 'lyz')], '#1f3fd1', [('x4b_lyz_g', '#8a8a8a', 'globular\n(gris)'), ('x4b_cam', '#1f3fd1', 'calmodulina')]),
]
CR = {k: union_crop([f'{R}/{k}.png'])[0] for k in ['x4b_lyz', 'x4b_rsl_a', 'x4b_rsl', 'x4b_agreg', 'x4b_coil', 'x4b_cam']}
CR['x4b_rsl_a_g'] = gray(CR['x4b_rsl_a']); CR['x4b_lyz_g'] = gray(CR['x4b_lyz'])
REF = '#9e9e9e'
def draw_row(fig, y0, h, row, first, H):
    tit, parts, refp, col, ims = row
    cur = mix(parts); ref = mix(refp) if refp else None
    rgs = []
    xs = [0.05, 0.225, 0.40, 0.575]; w = 0.145
    names = ['Perfil I(q)', 'Guinier (ln I)', 'Kratky (q²·I)', 'P(r)']
    for j in range(4):
        ax = fig.add_axes([xs[j], y0 + h*0.22, w, h*0.62])
        for (Iq, r, Pr), c, lw, ls in ([(ref, REF, 1.3, '--')] if ref else []) + [(cur, col, 1.8, '-')]:
            if j == 0: ax.semilogy(q, Iq, color=c, lw=lw, ls=ls); ax.set_xlim(0, 0.45)
            if j == 1:
                m = q**2 < 0.0065; ax.plot(q[m]**2, np.log(Iq[m]), color=c, lw=lw, ls=ls); ax.set_xlim(0, 0.007)
            if j == 2: ax.plot(q, q**2*Iq, color=c, lw=lw, ls=ls); ax.set_xlim(0, 0.45)
            if j == 3:
                ax.plot(r, Pr/ (Pr.sum()*(r[1]-r[0])), color=c, lw=lw, ls=ls); ax.set_xlim(0, 160 if 'agg' not in str(parts) else 420)
        ax.set_yticks([]); ax.tick_params(labelsize=8, pad=1)
        ax.spines[['top', 'right']].set_visible(False)
        if j == 0: ax.set_xticks([0, 0.2, 0.4]); ax.set_xticklabels(['0', '0,2', '0,4'])
        if j == 1: ax.set_xticks([0, 0.003, 0.006]); ax.set_xticklabels(['0', '0,003', '0,006'])
        if j == 2: ax.set_xticks([0, 0.2, 0.4]); ax.set_xticklabels(['0', '0,2', '0,4'])
        if j == 3: ax.set_xticks([0, 50, 100, 150] if 'agg' not in str(parts) else [0, 200, 400])
        ax.set_xlabel(['q (Å⁻¹)', 'q² (Å⁻²)', 'q (Å⁻¹)', 'r (Å)'][j], fontsize=8.5, labelpad=0)
        if first: fig.text(xs[j] + w/2, y0 + h + 0.12/H, names[j], fontsize=9.5, ha='center', fontweight='bold', color='#444')
        if j in (2, 3): ax.set_ylim(bottom=0)
    fig.text(0.07, y0 + h*0.90, tit, fontsize=10.5, fontweight='bold')
    n = len(ims); W3 = 0.245/n
    for k, (im, c2, name) in enumerate(ims):
        a2 = fig.add_axes([0.755 + k*W3, y0 + h*0.22, W3, h*0.62]); a2.imshow(CR[im]); a2.axis('off')
        a2.text(0.5, -0.02, name, transform=a2.transAxes, ha='center', va='top', fontsize=8, color=c2, fontweight='bold', linespacing=1.0)

def figure_rows(rs, fn):
    H = 1.9*len(rs) + 0.3; fig = plt.figure(figsize=(7.4, H)); h = 1.9/H
    for i, row in enumerate(rs): draw_row(fig, 1 - 0.3/H - (i + 1)*h, h, row, i == 0, H)
    save(fig, fn)
figure_rows(rows[:3], f'{I}/c4_saxs_casos1.jpg'); figure_rows(rows[3:], f'{I}/c4_saxs_casos2.jpg')
