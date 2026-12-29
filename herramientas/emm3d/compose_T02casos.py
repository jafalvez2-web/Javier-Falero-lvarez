# «Casos típicos» de la SEC: si la proteína está así, el cromatograma sale así (con la proteína en 3D debajo).
import sys, numpy as np
from comp import *
R, I = sys.argv[1], sys.argv[2]; f = lambda n: f'{R}/{n}.png'
MO, DI, AG, UN, BA, BS, CX = '#1a237e', '#c62828', '#6d4c41', '#ef6c00', '#1e88e5', '#2e9d5b', '#444444'
x = np.linspace(7, 21, 600); g = lambda c, h=1, w=0.35: h*np.exp(-((x - c)/w)**2/2)
PAT = [(9.6, '158'), (11.4, '44'), (13.0, '29'), (14.4, '13,7')]
cases = [
 ('1 · Solo monómero', [(g(14.4), MO, 14.4, 1)], [('k_mono', MO, '1')], 'un pico, junto al patrón\nde su masa'),
 ('2 · Dímero', [(g(12.6), DI, 12.6, 1)], [('k_dim', DI, '1')], 'sale antes que el monómero\n(línea gris)'),
 ('3 · Monómero y dímero', [(g(12.6, .5), DI, 12.6, .5), (g(14.4), MO, 14.4, 1)], [('k_dim', DI, '1'), ('k_mono', MO, '2')], 'dos picos separados:\ndos especies'),
 ('4 · Agregado', [(g(8.0, .45, .25), AG, 8.0, .45), (g(14.4), MO, 14.4, 1)], [('k_agg', AG, '1'), ('k_mono', MO, '2')], 'pico en V₀: no entra en ningún\nporo (1, a menor escala)'),
 ('5 · A y B se unen', [(g(15.2, .7), BA, 15.2, .7), (g(16.0, .7), BS, 16.0, .7), (g(13.6, 1), CX, 13.6, 1)], [('k_ba', BA, '1'), ('k_bs', BS, '2'), ('k_cx', CX, '3')], 'la mezcla (gris) sale antes\nque cada una: complejo'),
 ('6 · A y B no se unen', [(g(15.2, .7), BA, 15.2, .7), (g(16.0, .7), BS, 16.0, .7), (g(15.2, .7) + g(16.0, .7) + 0.0, CX, None, 0)], [('k_ba', BA, '1'), ('k_bs', BS, '2')], 'la mezcla (gris, a trazos) da\nlos dos picos de siempre'),
 ('7 · Desordenada o alargada', [(g(12.3), UN, 12.3, 1)], [('k_unf', UN, '1')], 'misma masa que el monómero,\npero sale antes'),
]
ALL = ['k_mono', 'k_dim', 'k_ba', 'k_bs', 'k_cx', 'k_unf']; CR = dict(zip(ALL, union_crop([f(a) for a in ALL]))); CR['k_agg'] = union_crop([f('k_agg')])[0]
PK = {0: [(14.4, 1, MO)], 1: [(12.6, 1, DI)], 2: [(12.6, .5, DI), (14.4, 1, MO)], 3: [(8.0, .45, AG), (14.4, 1, MO)],
      4: [(15.2, .7, BA), (16.0, .7, BS), (13.6, 1, CX)], 5: [(15.2, .7, BA), (16.0, .7, BS)], 6: [(12.3, 1, UN)]}
def panel(ks, fn, ncol=2):
    nrow = (len(ks) + ncol - 1)//ncol; RH = 3.4
    fig = plt.figure(figsize=(6.6, RH*nrow)); W = 1/ncol; Hh = 1/nrow
    for q, k in enumerate(ks):
        r, c = divmod(q, ncol); tit, curves, ims, cap = cases[k]; x0 = c*W; yb = 1 - (r + 1)*Hh
        if len(ks) % ncol and r == nrow - 1: x0 += W*(ncol - len(ks) % ncol)/2
        ax = fig.add_axes([x0 + 0.06*W, yb + Hh*0.56, W*0.86, Hh*0.27])
        if k not in (4, 5): ax.axvline(14.4, color='#9e9e9e', ls='--', lw=1, zorder=1)
        for yy, col, xp, hp in curves:
            ax.plot(x, yy, color=col, lw=2, ls=(0, (3, 2)) if (k == 5 and col == CX) else '-', zorder=4 if col == CX else 3)
        for n, (xp, hp, col) in enumerate(PK[k]):
            ax.plot(xp, hp + 0.2, 'o', ms=13, mfc='white', mec=col, mew=1.8, zorder=6); ax.text(xp, hp + 0.2, str(n + 1), ha='center', va='center', fontsize=8.5, color=col, fontweight='bold', zorder=7)
        for xp, lab in PAT: ax.annotate('', (xp, 1.45), (xp, 1.68), arrowprops=dict(arrowstyle='-|>', color='#555', lw=0.9)); ax.text(xp, 1.74, lab, ha='center', fontsize=7.5, color='#555')
        ax.text(7.9, 1.74, 'V₀', ha='center', fontsize=7.5, color='#555'); ax.text(20.3, 1.74, 'Vt', ha='center', fontsize=7.5, color='#555')
        ax.set_xlim(7, 21); ax.set_ylim(0, 1.95); ax.set_yticks([]); ax.set_xticks([8, 12, 16, 20]); ax.tick_params(labelsize=8)
        ax.set_xlabel('volumen (mL)', fontsize=8, labelpad=1); ax.spines[['top', 'right', 'left']].set_visible(False)
        ax.set_title(tit, fontsize=10, fontweight='bold', loc='left', pad=15)
        n = len(ims)
        for jj, (a, col, lab) in enumerate(ims):
            w = W*0.86/3; cx = x0 + W*0.5 + (jj - (n - 1)/2)*w
            a2 = fig.add_axes([cx - w/2, yb + Hh*0.19, w, Hh*0.26]); a2.imshow(CR[a]); a2.axis('off')
            a2.text(0.5, -0.04, str(jj + 1), transform=a2.transAxes, ha='center', va='top', fontsize=9.5, color=col, fontweight='bold')
        fig.text(x0 + W*0.5, yb + Hh*0.13, cap, ha='center', va='top', fontsize=8.5)
    save(fig, f'{I}/{fn}')
panel([0, 1], 'c2_sec_casos1.jpg'); panel([2, 3], 'c2_sec_casos2.jpg')
panel([4, 5], 'c2_sec_casos3.jpg'); panel([6], 'c2_sec_casos4.jpg', 2)
