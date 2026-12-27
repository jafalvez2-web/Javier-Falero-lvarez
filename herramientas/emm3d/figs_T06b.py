# Figuras nuevas del Tema 6: calidad de los datos (redundancia, Rmerge, capas de resolución) y conjunto de Rfree.
# uso: python figs_T06b.py OUTDIR
import sys, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT = sys.argv[1]; rng = np.random.default_rng(11)
plt.rcParams.update({'font.size': 10, 'font.family': 'DejaVu Sans', 'axes.spines.top': False, 'axes.spines.right': False})
def save(f, n): f.savefig(f'{OUT}/{n}.jpg', dpi=200, bbox_inches='tight', pil_kwargs={'quality': 92}); plt.close(f); print('ok', n)
BLU, RED, GRN, ORA = '#1f5fbf', '#e8202a', '#1a8a3a', '#e08a10'
# red de puntos de difracción
g = np.arange(-14, 15); X, Y = np.meshgrid(g, g); X = X.ravel()*1.0; Y = Y.ravel()*1.0
r = np.hypot(X, Y); m = (r > 1.2) & (r < 14.5); X, Y, r = X[m], Y[m], r[m]
I = np.exp(-r**2/60)*rng.exponential(1, len(r))
# ---------- 1. calidad de los datos ----------
f, ax = plt.subplots(1, 3, figsize=(13, 4.0), gridspec_kw={'width_ratios': [1.05, 1, 1.15]})
a = ax[0]; a.set_aspect('equal'); a.axis('off')
a.scatter(X, Y, s=4 + 60*I/I.max(), c=np.where(r > 12, ORA, '#333333'), alpha=np.clip(0.25 + I/I.max()*2, 0, 1))
for rr in (12, 14.5): a.add_patch(plt.Circle((0, 0), rr, fill=False, ls='--', color=ORA, lw=1))
a.text(0, -19.5, 'capa externa = alta resolución\n(puntos débiles: «entre paréntesis» en la tabla)', ha='center', color=ORA, fontsize=9)
a.set_title('A. Cuanto más lejos del centro, más resolución\ny menos intensidad', fontsize=10, loc='left')
a = ax[1]
meds = np.array([102, 96, 108, 99, 94, 105]); mu = meds.mean()
a.bar(range(1, 7), meds, color='#7aa0d8', width=0.6); a.axhline(mu, color=RED, lw=1.5)
for i, v in enumerate(meds): a.plot([i+1, i+1], [mu, v], color=RED, lw=1)
a.text(6.4, mu + 1, 'Ī (media)', color=RED, fontsize=9); a.set_ylim(80, 115); a.set_xticks(range(1, 7))
a.set_xlabel('medida repetida de la MISMA reflexión (redundancia = 6)'); a.set_ylabel('intensidad I')
a.set_title('B. R$_{merge}$: cuánto se separan las medidas\nrepetidas de su media (rayitas rojas)', fontsize=10, loc='left')
a = ax[2]
d = np.linspace(8, 1.5, 60); ios = 45*np.exp(-7.65/d**2); comp = 99 - 8*np.clip((1/d - 0.5)/0.17, 0, 1)**2
a.plot(d, ios, color=BLU, lw=2, label='I/σ(I) (señal/ruido)'); a.axhline(2, ls=':', color='#555'); a.text(7.8, 2.6, 'I/σ ≈ 2: se corta aquí', fontsize=8.5)
dcut = d[np.argmin(abs(ios - 2))]; a.axvline(dcut, color=ORA, lw=1.2); a.annotate(f'límite de resolución ≈ {dcut:.1f} Å'.replace('.', ','), xy=(dcut, 10), xytext=(7.9, 10), color=ORA, fontsize=9, va='center', arrowprops=dict(arrowstyle='->', color=ORA))
a.invert_xaxis(); a.set_xlabel('resolución d (Å)  →  más detalle'); a.set_ylabel('I/σ(I)', color=BLU)
b = a.twinx(); b.plot(d, comp, color=GRN, lw=2); b.set_ylim(80, 101); b.set_ylabel('completitud (%)', color=GRN); b.spines['top'].set_visible(False)
a.set_title('C. La señal cae con la resolución:\nla última capa es la peor', fontsize=10, loc='left')
plt.tight_layout(); save(f, 'f6_datos')
# ---------- 2. el conjunto de Rfree ----------
f, a = plt.subplots(figsize=(4.6, 4.4)); a.set_aspect('equal'); a.axis('off')
free = rng.random(len(X)) < 0.06
a.scatter(X[~free], Y[~free], s=10, c=BLU, alpha=0.6); a.scatter(X[free], Y[free], s=26, c=RED, marker='s')
a.text(0, -17, '● 94 %: se usan para refinar → R$_{work}$', color=BLU, ha='center', fontsize=10)
a.text(0, -19.5, '■ 6 %, al azar: NO se tocan → R$_{free}$', color=RED, ha='center', fontsize=10)
save(f, 'f6_rfree_set')
