# Enero 2026, figuras (b) y (e): calcadas del PDF del examen (img/emm03/ex_ene26_fluo_orig.jpg) sobre una cuadrícula ampliada.
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib import cm
from scipy.interpolate import PchipInterpolator
plt.rcParams['font.family'] = 'DejaVu Serif'
fig, (a1, a2) = plt.subplots(2, 1, figsize=(4.6, 7.4), gridspec_kw=dict(height_ratios=[1, 1.15], hspace=0.42))
# (b) espectros: forma gaussiana asimétrica medida en la curva de abajo y en la de arriba; máximo, intensidad y anchuras de cada curva
lam = np.linspace(311, 495, 400)
I = [1.33, 1.345, 1.36, 1.38, 1.47, 1.86, 2.35, 2.76, 3.2, 3.45, 3.6, 3.7, 3.77, 3.8, 3.75, 3.66, 3.55, 3.42, 3.28, 3.15, 3.05]
L = [332, 332, 332.5, 333, 334, 337, 340, 345, 349, 350, 351, 351, 351, 351, 351, 351, 351, 351, 351, 351, 351]
n = len(I)
for k, (im, lm) in enumerate(zip(I, L)):
    f = (im - 1.33) / 2.47; sl = 18.5 + 2.3 * f; sr = 50 - 9 * f
    y = im * np.where(lam < lm, np.exp(-(lam - lm) ** 2 / (2 * sl ** 2)), np.exp(-(lam - lm) ** 2 / (2 * sr ** 2)))
    a1.plot(lam, y, color=cm.viridis(k / (n - 1)), lw=1.1)
a1.annotate('', (437, 3.6), (437, 1.05), arrowprops=dict(arrowstyle='-|>', lw=1.4, color='k'))
cax = a1.inset_axes([0.79, 0.12, 0.05, 0.68]); cax.imshow(np.linspace(1, 0, 100)[:, None], aspect='auto', cmap='viridis'); cax.set_xticks([]); cax.set_yticks([])
a1.text(0.815, 0.83, '15 mM', transform=a1.transAxes, ha='center', fontsize=9, fontweight='bold')
a1.text(0.815, 0.03, '0 mM', transform=a1.transAxes, ha='center', fontsize=9, fontweight='bold')
a1.text(0.88, 0.47, '[TTAB]', transform=a1.transAxes, ha='left', fontsize=9, fontweight='bold')
a1.text(0.06, 0.88, '(b)', transform=a1.transAxes, fontsize=15, fontweight='bold')
a1.set_xlim(311, 495); a1.set_ylim(0, 4.3); a1.set_xticks([315, 350, 385, 420, 455, 490]); a1.set_yticks([0, 1, 2, 3, 4])
a1.set_yticklabels(['0', r'1×10$^7$', r'2×10$^7$', r'3×10$^7$', r'4×10$^7$'])
a1.set_xlabel('Wavelength / nm', fontsize=11, fontweight='bold'); a1.set_ylabel('Flu. Intensity / a.u.', fontsize=10.5, fontweight='bold')
# (e) valoraciones: puntos leídos en la cuadrícula (X, Y de la imagen ampliada ×4) → log c, I
def conv(P): P = np.array(P, float); return 10 ** (-2 + (P[:, 0] - 230) / 240), 1 + (960 - P[:, 1]) / 216.5
S = {'CTAB': ('#e8302a', [(232,885),(305,882),(345,873),(378,858),(400,833),(412,815),(430,790),(445,768),(458,745),(472,718),(482,693),(495,670),(505,645),(515,625),(525,605),(535,575),(545,535),(552,515),(570,440),(600,372),(630,320),(653,308),(668,310),(683,320),(698,333),(710,347),(735,360),(760,372),(790,385),(820,397),(850,410),(880,428),(910,452),(935,478)]),
     'TTAB': ('#2e9d3a', [(232,868),(305,867),(375,866),(445,866),(545,862),(615,843),(655,768),(672,665),(685,575),(698,490),(710,432),(718,385),(735,355),(752,352),(770,360),(790,372),(810,383),(830,395),(850,408),(870,422),(890,442),(910,462),(930,480),(945,493),(965,507),(980,522)]),
     'DTAB': ('#1f3fd1', [(232,893),(305,890),(375,890),(418,887),(448,883),(545,880),(615,879),(655,879),(688,876),(710,873),(780,865),(825,858),(853,843),(877,818),(895,770),(910,710),(925,640),(938,568),(948,530),(963,515),(978,520),(990,532),(1005,545),(1020,560),(1043,600)]),
     'SDS': ('#a040d0', [(232,865),(305,863),(398,863),(470,861),(543,858),(615,835),(685,742),(708,727),(733,737),(758,742),(783,752),(823,777),(853,795),(877,800),(905,803),(930,808),(955,812),(980,815),(1000,818),(1020,822),(1043,835)])}
for nm, (c, P) in S.items():
    x, y = conv(P); a2.plot(x, y, '-', color=c, lw=1, ls=':' if nm == 'SDS' else '-')
    a2.plot(x, y, 'o', ms=4.6, mfc='white', mec=c, mew=1.3, label=nm)
lab = lambda X, Y, t, c, **k: a2.text(*[v[0] for v in conv([(X, Y)])], t, color=c, fontsize=8.5, ha='center', **k)
lab(710, 290, r'CMC$_{CTAB}$', '#e8302a'); lab(840, 335, r'CMC$_{TTAB}$', '#2e9d3a'); lab(1035, 498, r'CMC$_{DTAB}$', '#1f3fd1'); lab(795, 715, r'CMC$_{SDS}$', '#a040d0')
lab(290, 830, r'CAC$_{CTAB}$', '#e8302a'); lab(510, 835, r'CAC$_{TTAB}$', '#2e9d3a'); lab(560, 795, r'CAC$_{SDS}$', '#a040d0'); lab(755, 835, r'CAC$_{DTAB}$', '#1f3fd1')
lab(490, 540, 'Pre-micellar Regions', '#1a237e', rotation=72, va='center')
lab(955, 330, 'Post-micellar Regions', '#1a237e', rotation=-42, va='center')
a2.text(0.04, 0.9, '(e)', transform=a2.transAxes, fontsize=15, fontweight='bold')
a2.legend(loc='upper left', bbox_to_anchor=(0.0, 0.86), frameon=False, fontsize=9, handletextpad=0.3, labelspacing=0.25)
a2.set_xscale('log'); a2.set_xlim(0.006, 30); a2.set_ylim(1, 4.3); a2.set_yticks([1, 2, 3, 4])
a2.set_yticklabels([r'1×10$^7$', r'2×10$^7$', r'3×10$^7$', r'4×10$^7$']); a2.set_xticks([0.01, 0.1, 1, 10]); a2.set_xticklabels(['0.01', '0.1', '1', '10'])
a2.set_xlabel('[Surfactants] / mM', fontsize=11, fontweight='bold'); a2.set_ylabel('Flu. Intensity / a.u.', fontsize=10.5, fontweight='bold')
for a in (a1, a2): a.tick_params(labelsize=9, direction='in', top=True, right=True)
fig.savefig('img/emm03/ex_ene26_fluo.png', dpi=220, bbox_inches='tight', facecolor='white')
from PIL import Image; import os; Image.open('img/emm03/ex_ene26_fluo.png').convert('RGB').save('img/emm03/ex_ene26_fluo.jpg', quality=93); os.remove('img/emm03/ex_ene26_fluo.png')
