"""Redibujo de las figuras 1-4 de Nadler et al. 2017 (J Proteome Res), con los valores leídos a ojo
de la copia de los apuntes de Elena (GRAFICAS_ANALIZADAS_companeros.pdf, pp. 15-17).
Uso: python3 figs_nadler.py carpeta_img"""
import sys, io, numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
OUT = sys.argv[1].rstrip('/') + '/'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11})
MO, EO, BO, GR = '#f5a623', '#1f78b4', '#16a085', '#999999'   # MALDI solo, ESI solo, las dos, base de datos
def save(fig, f):
    buf = io.BytesIO(); fig.savefig(buf, format='png', dpi=115, facecolor='white', bbox_inches='tight', pad_inches=0.12)
    im = Image.open(buf).convert('RGB'); im.thumbnail((1600, 1600)); im.save(OUT + f, quality=88); plt.close(fig)
def clean(ax):
    for s in ['top', 'right']: ax.spines[s].set_visible(False)
from matplotlib.ticker import NullFormatter
def nominor(ax): ax.yaxis.set_minor_formatter(NullFormatter())
def lab(ax, t): ax.text(-0.14, 1.06, t, transform=ax.transAxes, fontsize=15, fontweight='bold')
def three(ax, x, m, e, b, **k):
    ax.plot(x, m, '-o', color=MO, ms=4, lw=2, label='solo MALDI', **k); ax.plot(x, e, '-o', color=EO, ms=4, lw=2, label='solo ESI', **k)
    ax.plot(x, b, '-o', color=BO, ms=4, lw=2, label='MALDI y ESI', **k)

# ---------------- Figura 1 ----------------
fig, axs = plt.subplots(2, 2, figsize=(13, 8.2)); plt.subplots_adjust(hspace=0.45, wspace=0.28)
a = axs[0, 0]; c = 3.7 + 0.15 * np.arange(13); h = [3.4, 5.6, 9.0, 13.8, 14.7, 12.2, 12.1, 10.9, 7.2, 4.4, 1.9, 0.8, 0.15]
a.bar(c, h, width=0.12, color='#d3d3d3', ec='k'); a.set_xlabel('log₁₀ (masa de la proteína, Da)'); a.set_ylabel('frecuencia (%)'); a.set_ylim(0, 20)
a.text(4.0, 17.5, '10 kDa', ha='center', color='#555', fontsize=10); a.text(5.0, 17.5, '100 kDa', ha='center', color='#555', fontsize=10)
a.set_title('masas de todas las proteínas identificadas', fontsize=11.5); clean(a); lab(a, 'a')
b = axs[0, 1]; ids = [730, 810, 810, 920, 900, 970, 1020, 1000, 940, 830, 815, 750, 755]; er = [90, 100, 95, 95, 90, 85, 90, 70, 80, 60, 80, 50, 50]
b.bar(range(1, 14), ids, yerr=er, color='#d3d3d3', ec='k', capsize=3); b.set_xticks(range(1, 14)); b.set_ylim(0, 1500)
b.set_xlabel('fracción'); b.set_ylabel('nº de proteínas identificadas'); b.set_title('proteínas identificadas en cada fracción', fontsize=11.5); clean(b); lab(b, 'b')
c_ = axs[1, 0]; rng = np.random.default_rng(1)
for f in range(1, 14):
    med = 4.55 + 0.022 * f; n = 260
    y = rng.normal(med, 0.33, n); x = f + rng.uniform(-0.32, 0.32, n); c_.scatter(x, 10 ** y, s=3, color='#888')
c_.set_yscale('log'); c_.set_ylim(1e3, 1e6); c_.set_xticks(range(1, 14)); c_.set_xlabel('fracción'); c_.set_ylabel('masa de las proteínas (Da)')
c_.set_title('masas de las proteínas de cada fracción', fontsize=11.5); clean(c_); lab(c_, 'c')
d = axs[1, 1]; cols = ['white', '#d3d3d3', '#a6a6a6', '#7f7f7f', '#5e5e5e', '#7ecbee', '#1f78b4', '#e78ac3', '#e8541a', '#f5a623', '#f4e04d', '#16a085', '#111']
esi = [62, 21, 6, 3, 1.5, 1.2, 1.1, 1, 1, 0.9, 0.8, 0.8, 0.7]; mal = [65, 21, 5.4, 2.6, 1.6, 1, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.1]
for row, v, nm in [(1, esi, 'ESI'), (0, mal, 'MALDI')]:
    left = 0
    for k, w in enumerate(v): d.barh(row, w, left=left, color=cols[k], ec='k' if k < 2 else 'none', lw=0.6, height=0.6); left += w
d.set_yticks([0, 1]); d.set_yticklabels(['MALDI', 'ESI']); d.set_xlim(0, 100); d.set_xlabel('% de péptidos que aparecen en n fracciones')
for k in range(13): d.add_patch(plt.Rectangle((k * 7.6, -1.15), 2.4, 0.22, color=cols[k], ec='k', lw=0.5, clip_on=False)); d.text(k * 7.6 + 2.9, -1.04, str(k + 1), fontsize=9, va='center', clip_on=False)
d.text(0, -1.45, 'n = nº de fracciones en las que aparece el péptido', fontsize=9.5, color='#555', clip_on=False)
d.text(31, 1, '1 fracción', ha='center', va='center', fontsize=10); d.text(72, 1, '2', ha='center', va='center', fontsize=10)
d.set_ylim(-0.5, 1.5); clean(d); lab(d, 'd'); d.set_title('¿en cuántas fracciones sale cada péptido?', fontsize=11.5)
save(fig, 'emm02/t2_nadler_f1.jpg')

# ---------------- Figura 2 ----------------
fig = plt.figure(figsize=(13, 8.2))
a = fig.add_axes([0.07, 0.55, 0.9, 0.38]); aa = list('ACDEFGHIKLMNPQRSTVWY')
esi = [1.10, 0.53, 1.27, 1.17, 0.97, 1.0, 0.60, 1.12, 1.28, 1.0, 0.60, 0.97, 0.92, 0.96, 0.93, 0.80, 0.98, 1.17, 0.66, 1.05]
mal = [1.05, 0.60, 1.08, 1.20, 1.10, 1.0, 0.95, 1.02, 0.83, 0.90, 0.30, 1.0, 0.87, 1.17, 1.60, 0.78, 0.93, 1.08, 0.62, 1.38]
x = np.arange(20); a.plot(x, esi, '-o', color=EO, lw=2, ms=5, label='ESI'); a.plot(x, mal, '-o', color=MO, lw=2, ms=5, label='MALDI')
a.axhline(1, color='k', ls=':', lw=1); a.set_yscale('log'); a.set_yticks([0.25, 0.5, 1, 2, 4]); a.set_yticklabels(['0,25', '0,5', '1', '2', '4']); a.set_ylim(0.25, 4)
a.set_xticks(x); a.set_xticklabels(aa); a.set_ylabel('nivel de identificación\nrelativo a la base de datos'); a.legend(loc='upper left', bbox_to_anchor=(0.0, 0.84), frameon=False, ncol=2); nominor(a)
for k in [2, 4, 6, 8, 10, 13, 14, 19]: a.text(k, 3.1, '*', ha='center', fontsize=14)
a.set_title('> 1: se identifica más de lo que tocaría · < 1: menos', fontsize=10, color='#555', loc='left'); clean(a); lab(a, 'a')
# b: solo la última posición del péptido (extremo C), que es lo que cambia
for i, (t, r, k) in enumerate([('solo ESI', 30, 70), ('MALDI y ESI', 65, 35), ('solo MALDI', 90, 10)]):
    ax = fig.add_axes([0.1 + i * 0.3, 0.05, 0.2, 0.36]); ax.set_xlim(0, 1); ax.set_ylim(0, 100); ax.axis('off')
    ax.add_patch(plt.Rectangle((0.3, 0), 0.4, k, color='#7fb3e6')); ax.add_patch(plt.Rectangle((0.3, k), 0.4, r, color='#1f4e9c'))
    ax.text(0.5, k / 2, 'K', ha='center', va='center', fontsize=12 + k * 0.4, color='white', fontweight='bold')
    ax.text(0.5, k + r / 2, 'R', ha='center', va='center', fontsize=12 + r * 0.4, color='white', fontweight='bold')
    ax.text(0.5, 104, t, ha='center', fontsize=12.5, fontweight='bold'); ax.text(0.75, k / 2, f'{k} %', va='center', fontsize=10); ax.text(0.75, k + r / 2, f'{r} %', va='center', fontsize=10)
fig.text(0.08, 0.465, 'b', fontsize=15, fontweight='bold'); fig.text(0.12, 0.465, 'último aminoácido del péptido (extremo C): Lys (K) o Arg (R)', fontsize=11.5)
save(fig, 'emm02/t2_nadler_f2.jpg')

# ---------------- Figura 3 ----------------
fig, axs = plt.subplots(2, 4, figsize=(17, 8.4)); plt.subplots_adjust(hspace=0.5, wspace=0.33)
ai = np.arange(0, 400, 10)
def hump(x, A, mu, s): return A * np.exp(-0.5 * ((x - mu) / s) ** 2)
m = hump(ai, 7.4, 60, 40); e = hump(ai, 6.1, 95, 42); bo = hump(ai, 6.0, 92, 42)
m[0], m[1], m[2], m[3] = 13.5, 15.5, 3.0, 4.5; e[0], e[1], e[2], e[3] = 12, 18.5, 3, 1.8; bo[0], bo[1], bo[2], bo[3] = 11, 17, 2.8, 2.5
A = axs[0, 0]; three(A, ai, m, e, bo); A.set_xlabel('índice alifático'); A.set_ylabel('frecuencia (%)'); A.set_ylim(0, 20); clean(A); lab(A, 'a')
gv = np.arange(-3.6, 2.85, 0.2); B = axs[0, 1]; three(B, gv, hump(gv, 9.6, -0.6, 0.65), hump(gv, 11.3, -0.3, 0.6), hump(gv, 11.2, -0.28, 0.6))
B.set_xlabel('GRAVY (hidropatía media)'); B.set_ylabel('frecuencia (%)'); clean(B); lab(B, 'b')
E = axs[0, 2]; z = np.array([2, 3, 4]); W = 0.2
for j, (nm, col, v) in enumerate([('+1 His', '#f4e04d', [19, 78, 3]), ('+1 Lys', MO, [19, 78, 2.5]), ('+1 Arg', EO, [20, 78, 3]), ('todos los péptidos', GR, [67, 30, 3])]):
    E.bar(z - 0.3 + j * W, v, W, color=col, ec='k', lw=0.6, label=nm)
E.set_xticks([1, 2, 3, 4, 5]); E.set_xlim(0.5, 5.5); E.set_ylim(0, 128); E.set_yticks(range(0, 101, 20)); E.set_xlabel('carga del ion (z)'); E.set_ylabel('frecuencia (%)'); E.legend(fontsize=9, frameon=False, loc='upper left'); clean(E); lab(E, 'e')
F = axs[0, 3]; n = [1, 2, 3, 4, 5]
F.plot(n, [54, 31, 10, 2, 0.5], '-o', color=GR, ms=4, lw=2, label='base de datos'); three(F, n, [39, 43, 15, 2, 0.5], [68, 25, 5, 1, 0], [63, 29, 5, 1, 0])
F.set_xticks(n); F.set_ylim(0, 80); F.set_xlabel('nº de aminoácidos básicos'); F.set_ylabel('frecuencia (%)'); F.legend(fontsize=9, frameon=False); clean(F); lab(F, 'f')
pi = np.arange(3, 15); C = axs[1, 0]
three(C, pi, [0, 15, 15, 20.5, 11.5, 5, 15.5, 12.5, 2.5, 0.5, 0, 0], [0, 37.5, 17, 26.5, 3.5, 3.5, 7.5, 2.5, 0, 0, 0, 0], [0, 32, 18.5, 26, 5.5, 4, 8.5, 5, 0.5, 0, 0, 0])
C.set_xlabel('punto isoeléctrico (pI)'); C.set_ylabel('frecuencia (%)'); C.set_ylim(0, 40); clean(C); lab(C, 'c')
q = np.arange(0, 9); D = axs[1, 1]
three(D, q, [0, 1, 39, 43, 15, 1.5, 0, 0, 0], [0, 1, 67, 24, 4.5, 0.5, 0, 0, 0], [0, 1.5, 64, 29, 5.5, 0.5, 0, 0, 0])
D.set_xlabel('carga neta a pH 1'); D.set_ylabel('frecuencia (%)'); D.set_ylim(0, 80); clean(D); lab(D, 'd')
lm = np.arange(8.85, 12.9, 0.25); G = axs[1, 2]
pad = lambda v: v + [0] * (len(lm) - len(v))
three(G, lm, pad([0, 0, 0.5, 9, 16, 21, 17.5, 17.5, 10.5, 6, 1.5, 0.5]), pad([0, 0, 0, 3, 13.5, 19, 20.5, 15.5, 10.5, 8, 5.5, 2.5, 1, 0.3]), pad([0, 0, 0, 1.5, 10, 19, 23.5, 21, 14.5, 8, 3, 1, 0.3]))
G.set_xlabel('log₂ (masa del péptido)'); G.set_ylabel('frecuencia (%)'); G.set_ylim(0, 25); clean(G); lab(G, 'g')
G.text(11.4, 22.5, '2¹⁰ ≈ 1000 Da', fontsize=9.5, color='#555')
Hh = axs[1, 3]; Hh.errorbar([0], [0.6], yerr=[[0.03], [0.03]], fmt='_', color='#4aa3df', ms=40, capsize=10, lw=2)
Hh.errorbar([1], [0.95], yerr=[[0.2], [0.25]], fmt='_', color=MO, ms=40, capsize=10, lw=2); Hh.axhline(1, color='k', ls=':', lw=1)
Hh.set_yscale('log'); nominor(Hh); Hh.set_ylim(0.5, 2); Hh.set_yticks([0.5, 1, 2]); Hh.set_yticklabels(['0,5', '1', '2']); Hh.set_xlim(-0.6, 1.6); Hh.set_xticks([0, 1]); Hh.set_xticklabels(['ESI', 'MALDI'])
Hh.plot([0, 0, 1, 1], [0.7, 1.5, 1.5, 1.3], color='k', lw=1); Hh.text(0.5, 1.55, '*', ha='center', fontsize=14)
Hh.set_ylabel('identificación de His\nrelativa a la base de datos'); clean(Hh); lab(Hh, 'h')
h1, l1 = axs[1, 0].get_legend_handles_labels(); fig.legend(h1, l1, loc='lower center', ncol=3, frameon=False, fontsize=11.5, bbox_to_anchor=(0.5, -0.01))
save(fig, 'emm02/t2_nadler_f3.jpg')

# ---------------- Figura 4 ----------------
res = {'G': 57.02146, 'A': 71.03711, 'S': 87.03203, 'P': 97.05276, 'V': 99.06841, 'T': 101.04768, 'C': 103.00919, 'L': 113.08406, 'I': 113.08406, 'N': 114.04293,
       'D': 115.02694, 'Q': 128.05858, 'K': 128.09496, 'E': 129.04259, 'M': 131.04049, 'H': 137.05891, 'F': 147.06841, 'R': 156.10111, 'Y': 163.06333, 'W': 186.07931}
seq = 'AVEYLLMGIPGDR'; H, H2O = 1.00728, 18.01056
def ions(ox):
    m = [res[a] + (15.9949 if (a == 'M' and ox) else 0) for a in seq]
    b = {i: sum(m[:i]) + H for i in range(1, len(m))}; y = {i: sum(m[-i:]) + H2O + H for i in range(1, len(m))}
    return b, y, sum(m) + H2O + H
fig = plt.figure(figsize=(17, 11.5))
a = fig.add_axes([0.05, 0.62, 0.42, 0.33]); cats = ['sin modificar', 'carbamidometil (C)', 'oxidación (M)', 'carbamidometil N-term', 'desamidación (N)', 'Gln→piroGlu N-term', 'acetil N-term proteína', 'carbamidometil (K)', 'desamidación (Q)', 'Glu→piroGlu N-term', 'otras']
ev = [12, 12, 12.6, 5.4, 3.1, 1.5, 1.4, 1.5, 1.6, 0.3, 4.6]; mv = [12, 10.8, 3.1, 0.7, 1.3, 1.9, 1.4, 0.1, 0.3, 0.6, 3.9]
xx = np.arange(len(cats)); a.bar(xx - 0.2, ev, 0.4, color=EO, label='ESI'); a.bar(xx + 0.2, mv, 0.4, color=MO, label='MALDI')
a.bar([-0.2, 0.2], [14.6, 14.6], 0.4, color=[EO, MO]); a.text(-0.2, 13.0, '50', ha='center', fontsize=9, color='white', fontweight='bold'); a.text(0.2, 13.0, '70', ha='center', fontsize=9, color='white', fontweight='bold')
a.plot([-0.45, 0.45], [13.8, 14.2], color='white', lw=4)
for k in [0, 2, 4, 7, 8, 9]: a.text(k, max(ev[k], mv[k], 14.6 if k == 0 else 0) + 0.4, '*', ha='center', fontsize=14)
a.set_xticks(xx); a.set_xticklabels(cats, rotation=35, ha='right', fontsize=9.5); a.set_ylim(0, 17); a.set_ylabel('abundancia relativa (%)'); a.legend(frameon=False, loc='upper right'); clean(a); lab(a, 'a')
a.text(1.0, 16.2, '(eje cortado: la primera pareja llega a ≈ 50 y ≈ 70 %)', fontsize=9, color='#555')
b_ = fig.add_axes([0.55, 0.66, 0.12, 0.29]); rng = np.random.default_rng(4)
b_.scatter(rng.normal(0, 0.08, 120), 10 ** rng.normal(0, 0.18, 120), s=6, color='#7fb3e6'); b_.scatter(1 + rng.normal(0, 0.08, 120), 10 ** rng.normal(0.6, 0.18, 120), s=6, color='#f8c77a')
b_.plot([-0.25, 0.25], [1, 1], 'k', lw=2); b_.plot([0.75, 1.25], [4, 4], 'k', lw=2); b_.axhline(1, color='k', ls=':', lw=1)
b_.set_yscale('log'); nominor(b_); b_.set_ylim(1e-2, 1e2); b_.set_xticks([0, 1]); b_.set_xticklabels(['ESI', 'MALDI']); b_.set_xlim(-0.5, 1.5)
b_.set_ylabel('sin oxidar / oxidado\n(mismo péptido)'); b_.plot([0, 0, 1, 1], [12, 25, 25, 12], 'k', lw=1); b_.text(0.5, 27, '*', ha='center', fontsize=14); clean(b_); lab(b_, 'b')
# d: el mecanismo
dd = fig.add_axes([0.7, 0.62, 0.29, 0.34]); dd.axis('off'); dd.set_xlim(0, 10); dd.set_ylim(0, 6); lab(dd, 'd')
dd.text(1.8, 4.2, 'CH₃\n |\nS=O\n |\nCH₂\n |\nCH₂\n |\n–NH–CH–CO–', ha='center', va='center', fontsize=12, family='DejaVu Sans Mono')
dd.text(1.8, 0.4, 'Met oxidada\n(precursor)', ha='center', fontsize=11)
dd.annotate('', (6.0, 3.2), (3.6, 3.2), arrowprops=dict(arrowstyle='->', lw=2)); dd.text(4.8, 3.6, 'pierde\nCH₃–S–OH\n(64 Da)', ha='center', fontsize=11, color='#c0392b')
dd.text(8.0, 3.9, 'CH₂\n ‖\nCH\n |\n–NH–CH–CO–', ha='center', va='center', fontsize=12, family='DejaVu Sans Mono'); dd.text(8.0, 0.4, 'precursor − 64 Da', ha='center', fontsize=11)
# c: los cuatro espectros
def spec(rect, ox, maldi, title):
    ax = fig.add_axes(rect); b, y, P = ions(ox); z = 1 if maldi else 2
    rng = np.random.default_rng(7 if ox else 9)
    for mz in rng.uniform(150, 1400, 40): ax.vlines(mz, 0, rng.uniform(0.02, 0.18), color='#bbb', lw=1)
    def pk(mz, hgt, t, col):
        ax.vlines(mz, 0, hgt, color=col, lw=1.6); ax.text(mz, hgt + 0.03, t, ha='center', fontsize=8.5, color=col)
    if maldi and ox:
        pk(P - 63.998, 1.0, 'precursor − 64', '#16a085')
        for i, hh in [(2, 0.04), (3, 0.05), (5, 0.04), (8, 0.04)]: pk(b[i], hh, f'b{i}', '#9b30d9')
        pk(y[4], 0.05, 'y4', '#2c3ee0')
    elif maldi:
        for i, hh in [(1, 0.12), (2, 0.2), (3, 0.3), (4, 0.18), (5, 0.25)]: pk(b[i], hh, f'b{i}', '#9b30d9')
        for i, hh in [(1, 0.3), (4, 0.55), (6, 0.15), (7, 0.15), (10, 0.18)]: pk(y[i], hh, f'y{i}', '#2c3ee0')
        ax.vlines([890, 1360], 0, [1.0, 0.7], color='#bbb', lw=1.6)
    elif ox:
        for i, hh in [(4, 0.85), (6, 0.4), (8, 0.33), (9, 0.1), (10, 0.08), (11, 0.08)]: pk(y[i], hh, f'y{i}', '#2c3ee0')
        for i, hh in [(3, 0.14), (4, 0.1), (8, 0.1)]: pk(b[i], hh, f'b{i}', '#9b30d9')
        pk(y[7] - 63.998, 0.2, 'y7−64', '#2c3ee0')
    else:
        for i, hh in [(4, 0.8), (5, 0.25), (6, 0.73), (7, 0.8), (8, 1.0), (9, 0.35), (10, 0.27)]: pk(y[i], hh, f'y{i}', '#2c3ee0')
        for i, hh in [(3, 0.3), (4, 0.2), (6, 0.18)]: pk(b[i], hh, f'b{i}', '#9b30d9')
        pk((P + H) / 2, 0.3, 'precursor²⁺', '#16a085')
    ax.set_xlim(0, 1600); ax.set_ylim(0, 1.15); ax.set_yticks([]); ax.set_xlabel('m/z'); clean(ax); ax.set_title(title, fontsize=11)
    return ax
c1 = spec([0.06, 0.27, 0.2, 0.17], True, True, 'MALDI (z = 1) · Met oxidada'); lab(c1, 'c')
spec([0.3, 0.27, 0.2, 0.17], False, True, 'MALDI (z = 1) · sin oxidar')
spec([0.55, 0.27, 0.2, 0.17], True, False, 'ESI (z = 2) · Met oxidada'); spec([0.79, 0.27, 0.2, 0.17], False, False, 'ESI (z = 2) · sin oxidar')
fig.text(0.06, 0.155, 'Péptido AVEYLLMGIPGDR. Las posiciones m/z de los fragmentos b (morado) e y (azul) están calculadas; las alturas son aproximadas, copiadas a ojo del original.\nEn morado, fragmentos que conservan el extremo N (b); en azul, los que conservan el extremo C (y); en gris, picos sin asignar.', fontsize=10.5, color='#444')
save(fig, 'emm02/t2_nadler_f4.jpg')

# ---------------- Simplificada para la teoría: K, R y M (de la figura 2a) ----------------
fig, ax = plt.subplots(figsize=(7, 3.6))
aa3 = ['Lys (K)', 'Arg (R)', 'Met (M)']; e3 = [1.28, 0.93, 0.60]; m3 = [0.83, 1.60, 0.30]; xx = np.arange(3)
ax.bar(xx - 0.2, e3, 0.38, color=EO, label='ESI'); ax.bar(xx + 0.2, m3, 0.38, color=MO, label='MALDI')
for k in range(3):
    ax.text(k - 0.2, e3[k] + 0.04, f'{e3[k]:.1f}'.replace('.', ','), ha='center', fontsize=10); ax.text(k + 0.2, m3[k] + 0.04, f'{m3[k]:.1f}'.replace('.', ','), ha='center', fontsize=10)
ax.axhline(1, color='k', ls=':', lw=1.2); ax.text(2.62, 1.03, 'lo esperado', fontsize=9.5, color='#444', ha='right')
ax.set_xticks(xx); ax.set_xticklabels(aa3, fontsize=11.5); ax.set_ylabel('identificación\n(relativa a lo esperado)'); ax.set_ylim(0, 1.9)
ax.legend(frameon=False, loc='upper left'); clean(ax)
save(fig, 'emm02/t2_ms_rk.jpg')
