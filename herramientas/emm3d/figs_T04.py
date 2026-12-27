"""Gráficas del Tema 4 (SAXS) calculadas a partir de estructuras reales del PDB.
Uso: python figs_T04.py OUTDIR PDBDIR
Las curvas se calculan con la fórmula de Debye sobre los Cα (un «grano» por residuo), sin capa de hidratación:
son cálculos propios para enseñar la forma de las curvas, no datos experimentales.
"""
import os, sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle, Ellipse, Circle, Polygon, Wedge
sys.path.insert(0, os.path.dirname(__file__)); import saxs_t4 as S
OUT = sys.argv[1] + '/'; P = sys.argv[2] + '/'; os.makedirs(OUT, exist_ok=True)
BR, GR = '#8c7252', '#666666'
RED, BLU, GRN, ORA, PUR, TUR = '#e8202a', '#1f3fd1', '#1a8a3a', '#f2a541', '#8e44ad', '#18b4c8'
plt.rcParams['font.family'] = 'DejaVu Sans'
rng = np.random.default_rng(7)

def save(fig, n): fig.savefig(OUT + n + '.png', dpi=140, bbox_inches='tight', facecolor='white'); plt.close(fig)
def sty(ax):
    for s in ['top', 'right']: ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=9)
def arrow(ax, a, b, c=GR, lw=1.5, st='->', rad=0, ms=14):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle=st, mutation_scale=ms, color=c, lw=lw, connectionstyle=f'arc3,rad={rad}', zorder=6))
def chain2(n, seed, stiff=0.6):
    r = np.random.default_rng(seed); X = [np.zeros(3)]; d = np.array([1., 0, 0])
    while len(X) < n:
        v = stiff * d + r.normal(size=3) * 0.6; v /= np.linalg.norm(v); p = X[-1] + 3.8 * v
        if len(X) > 3 and np.min(np.linalg.norm(np.array(X[:-3]) - p, axis=1)) < 4.5: continue
        X.append(p); d = v
    return np.array(X)

q = np.linspace(0.003, 0.5, 260)
LYZ = S.load(P + '1LYZ.pdb'); CAM = S.load(P + '1CLL.pdb'); RSL = S.load(P + '2BT9.pdb'); RSLA = S.load(P + '2BT9.pdb', 'A')
MBPc = S.load(P + '1ANF.pdb', 'A'); MBPo = S.load(P + '1OMP.pdb', 'A')
UNF = [chain2(129, k) for k in range(24)]
I_lyz = S.iq(LYZ, q); I_cam = S.iq(CAM, q); I_rsl = S.iq(RSL, q); I_rsla = S.iq(RSLA, q)
I_unf = np.mean([S.iq(X, q) for X in UNF], 0)
rg_unf = np.sqrt(np.mean([S.rg(X) ** 2 for X in UNF]))
print('Rg', S.rg(LYZ), S.rg(CAM), S.rg(RSL), rg_unf)

# ---------- 1. Montaje del experimento ----------
fig, ax = plt.subplots(figsize=(11, 4.4)); ax.set_xlim(0, 22); ax.set_ylim(0, 8.7); ax.set_aspect('equal'); ax.axis('off')
ax.add_patch(Rectangle((0.3, 3.6), 2.2, 1.2, fc='#555', ec='k')); ax.text(1.4, 4.2, 'fuente\nrayos X', color='w', ha='center', va='center', fontsize=8.5, fontweight='bold')
ax.plot([2.5, 7.2], [4.2, 4.2], color=PUR, lw=4, zorder=3); ax.text(4.85, 5.0, 'haz monocromático\n(λ ≈ 1 Å)', ha='center', fontsize=9, color=PUR)
ax.add_patch(Rectangle((7.2, 3.3), 0.8, 1.8, fc='#dfefff', ec=BLU, lw=1.5))
for _ in range(26): ax.add_patch(Circle((7.3 + rng.random() * 0.6, 3.45 + rng.random() * 1.5), 0.07, fc=RED, ec='none', zorder=4))
ax.text(7.6, 2.7, 'capilar con\nla proteína\nen disolución', ha='center', va='top', fontsize=9)
for a in [6, 11, 16, -6, -11, -16]:
    t = np.radians(a); ax.plot([8, 8 + 9.6 * np.cos(t)], [4.2, 4.2 + 9.6 * np.sin(t)], color=PUR, lw=1, alpha=0.5)
ax.plot([8, 17.6], [4.2, 4.2], color=PUR, lw=3, alpha=0.6)
ax.add_patch(Rectangle((17.4, 3.95), 0.25, 0.5, fc='k')); ax.text(17.2, 3.4, 'beam stop', fontsize=8, ha='center')
for r, c in zip([2.8, 2.1, 1.4, 0.7], ['#f6f0ff', '#e3d3fb', '#c7a8f2', '#9b6fe0']):
    ax.add_patch(Ellipse((18.4, 4.2), r * 0.55, r * 2, fc=c, ec='none'))
ax.add_patch(Rectangle((17.6, 1.1), 1.6, 6.2, fc='none', ec='k', lw=1.5)); ax.text(18.4, 7.45, 'detector 2D', ha='center', fontsize=9.5, fontweight='bold')
w = Wedge((8, 4.2), 3.2, 0, 11, fc='none', ec=RED, lw=1.5); ax.add_patch(w); ax.text(11.5, 4.55, '2θ', color=RED, fontsize=12, fontweight='bold')
ax.text(12.3, 8.1, 'dispersión ELÁSTICA: cambia la dirección, no la energía (λ igual)', ha='center', fontsize=9.5, color=BR, fontweight='bold')
ax.text(13, 0.5, 'q = 4π·sen θ / λ    (Å⁻¹)', ha='center', fontsize=13, color=RED, fontweight='bold')
arrow(ax, (19.4, 4.2), (20.6, 4.2), c='k', lw=2); ax.text(21.3, 5.5, 'promedio\nde cada\nanillo', ha='center', fontsize=8.5)
ax.text(21.3, 2.6, '→ I(q)', ha='center', fontsize=11, fontweight='bold')
save(fig, 'f4_montaje')

# ---------- 2. Resta del tampón ----------
fig, ax = plt.subplots(figsize=(6.4, 3.9)); sty(ax)
buf = 0.06 + 0.002 / (q + 0.01)
prot = 0.9 * I_lyz / I_lyz[0]
noise = lambda y, k: y * (1 + rng.normal(0, k, len(y)))
ax.semilogy(q, noise(buf + prot * 0.25, 0.01), '.', ms=3, color='k', label='muestra (proteína + tampón)')
ax.semilogy(q, noise(buf, 0.01), '.', ms=3, color=RED, label='solo tampón')
dif = prot * 0.25 + rng.normal(0, 0.0012, len(q)) * (1 + 8 * q)
ax.semilogy(q[dif > 0], dif[dif > 0], '.', ms=3, color=BLU, label='diferencia = proteína')
ax.set_xlabel('q (Å⁻¹)'); ax.set_ylabel('I(q) (log)'); ax.legend(fontsize=8.5, frameon=False); ax.set_ylim(5e-4, 0.6)
save(fig, 'f4_resta')

# ---------- 3. q y distancias: regiones de la curva ----------
fig, ax = plt.subplots(figsize=(7.6, 4.2)); sty(ax)
y = I_lyz / I_lyz[0]
ax.semilogy(q, y, color=RED, lw=2.4)
for (a, b, c, t) in [(0, 0.09, '#fde3e3', 'GUINIER\n(q bajo)\ntamaño global:\nRg, I(0) → masa'), (0.09, 0.28, '#e6eefc', 'ZONA MEDIA\nforma\n(globular, alargada…)'), (0.28, 0.5, '#eef6e6', 'q ALTO\ndetalles internos\n(poca señal, mucho ruido)')]:
    ax.axvspan(a, b, color=c, zorder=0); ax.text((a + b) / 2, 2.2e-3, t, ha='center', va='bottom', fontsize=8.6)
ax.set_xlabel('q (Å⁻¹)'); ax.set_ylabel('I(q) / I(0)  (escala log)'); ax.set_ylim(1e-3, 1.4); ax.set_xlim(0, 0.5)
ax2 = ax.secondary_xaxis('top', functions=(lambda x: x, lambda x: x)); tk = [0.0314, 0.0628, 0.126, 0.209, 0.314, 0.448]
ax2.set_xticks(tk); ax2.set_xticklabels(['200', '100', '50', '30', '20', '14']); ax2.set_xlabel('distancia que «mira» d ≈ 2π/q (Å)', fontsize=9); ax2.tick_params(labelsize=8.5)
ax.text(0.33, 0.45, 'lisozima (1LYZ), curva calculada', fontsize=8.5, color=RED)
save(fig, 'f4_regiones')

# ---------- 4. Forma y tamaño: I(q) de varias proteínas reales ----------
fig, ax = plt.subplots(1, 2, figsize=(10.5, 3.9))
for X, I, c, t in [(LYZ, I_lyz, RED, 'lisozima (129 res.) globular'), (CAM, I_cam, BLU, 'calmodulina (144 res.) «pesa» alargada'), (RSL, I_rsl, GRN, 'lectina RSL, trímero (270 res.)'), (None, I_unf, ORA, 'cadena desplegada (129 res.)')]:
    n = len(X) if X is not None else 129
    ax[0].semilogy(q, I / 129 ** 2 * 1, color=c, lw=2, label=t)
    ax[1].semilogy(q, I / I[0], color=c, lw=2)
ax[0].set_title('A. Misma concentración en g/L: I(0) ∝ masa', fontsize=10); ax[1].set_title('B. Normalizadas a I(0): solo cuenta la forma', fontsize=10)
for a in ax: sty(a); a.set_xlabel('q (Å⁻¹)'); a.set_xlim(0, 0.45)
ax[0].set_ylabel('I(q)  (log, unidades arbitrarias)'); ax[1].set_ylabel('I(q)/I(0)  (log)')
fig.legend(*ax[0].get_legend_handles_labels(), fontsize=8.5, frameon=False, loc='upper center', bbox_to_anchor=(0.5, -0.01), ncol=2); ax[1].set_ylim(5e-4, 1.3)
# a misma concentración en g/L, I(0) ∝ M: I(0) del Debye ∝ N² con N granos -> dividir por N (concentración en masa) ya está: I/N ∝ N
for a in [ax[0]]:
    a.lines[0].set_ydata(I_lyz / 129); a.lines[1].set_ydata(I_cam / 144); a.lines[2].set_ydata(I_rsl / 270); a.lines[3].set_ydata(I_unf / 129)
    a.set_ylim(0.3, 400)
save(fig, 'f4_formas')

# ---------- 5. Guinier: buena muestra, agregada, repulsión ----------
qs = np.linspace(0.004, 0.13, 120)
Ig = S.iq(LYZ, qs); Rg = S.rg(LYZ)
agg = np.exp(-(qs * 80) ** 2 / 3) * Ig[0] * 0.35  # 1 % de agregados enormes
rep = Ig * (1 - 0.35 * np.exp(-(qs * 25) ** 2))
fig, ax = plt.subplots(1, 2, figsize=(10.5, 3.9))
for I, c, t in [(Ig + agg, RED, 'con agregados (sube a q bajo)'), (Ig, 'k', 'buena muestra (recta)'), (rep, BLU, 'repulsión entre moléculas (baja a q bajo)')]:
    ax[0].plot(qs ** 2, np.log(I), 'o', ms=3, color=c, label=t)
sl = -Rg ** 2 / 3; ax[0].plot(qs ** 2, np.log(Ig[0]) + sl * qs ** 2, color=GR, lw=1, ls='--')
lim = (1.3 / Rg) ** 2; ax[0].axvline(lim, color=GRN, lw=1.2, ls=':'); ax[0].text(lim * 1.03, np.log(Ig[0]) - 0.1, 'q·Rg = 1,3\n(límite de Guinier)', color=GRN, fontsize=8.5, va='top')
ax[0].set_xlabel('q² (Å⁻²)'); ax[0].set_ylabel('ln I(q)'); ax[0].set_title('A. Gráfica de Guinier: ln I frente a q²', fontsize=10); ax[0].legend(fontsize=8, frameon=False, loc='lower left')
ax[0].set_xlim(0, 0.0125); ax[0].set_ylim(np.log(Ig[0]) - 1.5, np.log(Ig[0]) + 0.9)
a = ax[1]; a.axis('off'); a.set_xlim(0, 10); a.set_ylim(0, 10)
a.text(0.2, 9.3, 'ln I(q) = ln I(0) − (Rg²/3)·q²', fontsize=13, color=RED, fontweight='bold')
a.text(0.2, 7.9, '• Pendiente = −Rg²/3  →  Rg = √(−3·pendiente)', fontsize=10)
a.text(0.2, 7.0, '• Corte con el eje (q = 0) = ln I(0)', fontsize=10)
a.text(0.2, 6.1, '• Solo vale en la zona q·Rg < 1,3', fontsize=10)
a.text(0.2, 4.8, f'Lisozima calculada: pendiente = {sl:.0f} Å²', fontsize=10, color=BR)
a.text(0.2, 4.0, f'  → Rg = √(3·{-sl:.0f}) = {Rg:.1f} Å', fontsize=10, color=BR)
a.text(0.2, 2.6, 'Recta → monodispersa (una sola especie)', fontsize=10, color='k', fontweight='bold')
a.text(0.2, 1.7, 'Se curva hacia arriba → agregados', fontsize=10, color=RED, fontweight='bold')
a.text(0.2, 0.8, 'Se curva hacia abajo → repulsión (diluir)', fontsize=10, color=BLU, fontweight='bold')
sty(ax[0]); save(fig, 'f4_guinier')

# ---------- 6. I(0) y estado de oligomerización (monómero frente a trímero) ----------
fig, ax = plt.subplots(figsize=(6.6, 3.9)); sty(ax)
ax.semilogy(q, I_rsla / 90, color=TUR, lw=2.2, label='1 subunidad de RSL (90 res.)')
ax.semilogy(q, I_rsl / 270, color=GRN, lw=2.2, label='trímero de RSL (270 res.)')
ax.annotate('', xy=(0.006, I_rsl[1] / 270), xytext=(0.006, I_rsla[1] / 90), arrowprops=dict(arrowstyle='->', color='k', lw=1.5))
ax.text(0.012, np.sqrt(I_rsl[1] / 270 * I_rsla[1] / 90), 'I(0)/c se multiplica por 3\n(misma concentración en mg/mL)', fontsize=8.8, va='center')
ax.set_xlabel('q (Å⁻¹)'); ax.set_ylabel('I(q)/c  (log)'); ax.legend(fontsize=8.5, frameon=False, loc='lower left'); ax.set_xlim(0, 0.45)
save(fig, 'f4_I0')

# ---------- 7. Kratky ----------
fig, ax = plt.subplots(1, 2, figsize=(10.5, 3.9))
for I, X, rg, c, t in [(I_lyz, LYZ, S.rg(LYZ), RED, 'plegada, globular (lisozima)'), (I_cam, CAM, S.rg(CAM), BLU, 'dos dominios, alargada (calmodulina)'), (I_unf, None, rg_unf, ORA, 'desplegada (cadena al azar)')]:
    ax[0].plot(q, q ** 2 * I / I[0], color=c, lw=2, label=t)
    ax[1].plot(q * rg, (q * rg) ** 2 * I / I[0], color=c, lw=2)
ax[1].axvline(np.sqrt(3), color=GR, ls=':', lw=1); ax[1].axhline(1.104, color=GR, ls=':', lw=1)
ax[1].set_xticks([0, 1, np.sqrt(3), 3, 4, 5, 6, 7]); ax[1].set_xticklabels(['0', '1', '√3', '3', '4', '5', '6', '7']); ax[1].set_yticks([0, 0.5, 1.104, 1.5, 2]); ax[1].set_yticklabels(['0', '0,5', '1,1', '1,5', '2'])
ax[0].set_xlabel('q (Å⁻¹)'); ax[0].set_ylabel('q²·I(q)/I(0)'); ax[0].set_title('A. Kratky: q²·I frente a q', fontsize=10)
ax[1].set_xlabel('q·Rg'); ax[1].set_ylabel('(q·Rg)²·I(q)/I(0)'); ax[1].set_title('B. Kratky adimensional (normalizado)', fontsize=10)
fig.legend(*ax[0].get_legend_handles_labels(), fontsize=8.5, frameon=False, loc='upper center', bbox_to_anchor=(0.5, -0.02), ncol=3); ax[1].set_xlim(0, 7); ax[1].set_ylim(0, 2.2); ax[0].set_xlim(0, 0.45)
for a in ax: sty(a)
save(fig, 'f4_kratky')

# ---------- 8. P(r) ----------
fig, ax = plt.subplots(figsize=(7.4, 3.9)); sty(ax)
for X, c, t in [(LYZ, RED, 'lisozima: campana simétrica'), (CAM, BLU, 'calmodulina: dos jorobas (dos dominios)'), (RSL, GRN, 'trímero de RSL: más grande')]:
    r, p = S.pr(X, rmax=110, n=110); p = np.convolve(p, np.ones(5) / 5, 'same'); d = S.dists(X).max()
    ax.plot(r, p / p.max(), color=c, lw=2.2, label=f'{t} (Dmax ≈ {d:.0f} Å)')
    ax.plot([d], [-0.045], marker='^', color=c, ms=8, clip_on=False)
rr = []; pp = []
for X in UNF:
    r, p = S.pr(X, rmax=180, n=180); pp.append(p)
p = np.mean(pp, 0); p[r < 7] = np.interp(r[r < 7], [0, 7], [0, p[r >= 7][0]]); p = np.convolve(p, np.ones(7) / 7, 'same'); ax.plot(r, p / p.max(), color=ORA, lw=2.2, label='desplegada: cola larga hasta r grande')
ax.set_xlabel('r (Å): distancia entre dos puntos de la molécula'); ax.set_ylabel('P(r) (normalizada)'); ax.legend(fontsize=8.3, frameon=False, loc='upper center', bbox_to_anchor=(0.5, -0.17), ncol=2, title='▲ en el eje = Dmax (donde cada curva llega a 0)', title_fontsize=8.3); ax.set_xlim(0, 180); ax.set_ylim(0, 1.1)
save(fig, 'f4_pr')

# ---------- 9. Ajuste a modelos: χ² (MBP abierta frente a cerrada) ----------
qa = np.linspace(0.01, 0.35, 140)
Ic = S.iq(MBPc, qa); Io = S.iq(MBPo, qa)
sig = 0.01 * Ic * (1 + 25 * qa ** 1.5)
exp = Ic + rng.normal(0, 1, len(qa)) * sig
def chi(m):
    k = np.sum(exp * m / sig ** 2) / np.sum(m * m / sig ** 2); return np.mean(((exp - k * m) / sig) ** 2), k
c1, k1 = chi(Ic); c2, k2 = chi(Io)
fig, ax = plt.subplots(1, 2, figsize=(10.5, 3.9), gridspec_kw={'width_ratios': [1.4, 1]})
a = ax[0]; sty(a)
a.errorbar(qa, exp, yerr=sig, fmt='o', ms=2.5, color='k', ecolor='#bbb', elinewidth=0.8, label='«experimental» (MBP + maltosa)')
a.plot(qa, k1 * Ic, color=GRN, lw=2, label=f'modelo cerrado (1ANF): χ² = {c1:.1f}')
a.plot(qa, k2 * Io, color=RED, lw=2, label=f'modelo abierto (1OMP): χ² = {c2:.1f}')
a.set_yscale('log'); a.set_xlabel('q (Å⁻¹)'); a.set_ylabel('I(q) (log)'); a.legend(fontsize=8.5, frameon=False, loc='upper center', bbox_to_anchor=(0.5, -0.16))
a = ax[1]; sty(a)
a.plot(qa, (exp - k1 * Ic) / sig, '.', color=GRN, ms=3); a.plot(qa, (exp - k2 * Io) / sig - 8, '.', color=RED, ms=3)
a.axhline(0, color=GRN, lw=0.8); a.axhline(-8, color=RED, lw=0.8); a.set_yticks([]); a.set_xlabel('q (Å⁻¹)'); a.set_title('residuos: (exp − modelo)/error', fontsize=9.5)
a.text(0.5, -0.17, 'verde (modelo cerrado): al azar alrededor de 0 → buen ajuste\nroja (modelo abierto): con «ondas» → el modelo no vale', transform=a.transAxes, ha='center', va='top', fontsize=8.5, color='#333')
save(fig, 'f4_ajuste')
print('chi', c1, c2, S.rg(MBPc), S.rg(MBPo))

# ---------- 10. Examen Ene25: RSL* (trímero) frente a ensamblaje de varios trímeros ----------
qe = np.linspace(0.012, 0.5, 220)
T = RSL - RSL.mean(0)
u, s_, vt = np.linalg.svd(T); ax3 = vt[2]
e1, e2 = vt[0], vt[1]
big = np.vstack([T + 62 * (i * e1 + j * e2) for i in range(-1, 2) for j in range(-1, 2)])   # lámina de 9 trímeros unidos por Q7
It = S.iq(T, qe); Ib = S.iq(big, qe)
fig, ax = plt.subplots(1, 2, figsize=(10.5, 3.9), sharey=True)
for a, I2, t2, c2 in [(ax[0], It, '+ Q7: no cambia (sigue siendo un trímero)', '#b6d957'), (ax[1], 0.65 * It + 0.35 * Ib / 9, '+ Q7: parte se ensambla (varios trímeros)', '#2e9a2e')]:
    sty(a); n = lambda y: np.log(y / It[-1]) + 5.4
    a.plot(qe, n(It * (1 + rng.normal(0, 0.03 * (1 + 6 * qe), len(qe)))), '.', ms=3, color='k', label='sin Q7')
    a.plot(qe, n(I2 * (1 + rng.normal(0, 0.03 * (1 + 6 * qe), len(qe)))), '.', ms=3, color=c2, label=t2)
    a.plot(qe, n(It), color=TUR, lw=1.8, label='modelo del trímero (cristal)')
    a.set_xlabel('q (Å⁻¹)'); a.legend(fontsize=8, frameon=False)
ax[0].set_ylabel('ln I(q)'); ax[0].set_title('Lo que se ve en RSL*', fontsize=10); ax[1].set_title('Lo que se ve en RSLex*', fontsize=10)
save(fig, 'f4_ene25_idea')
print('rg trimero', S.rg(T), 'rg pila', S.rg(big))
