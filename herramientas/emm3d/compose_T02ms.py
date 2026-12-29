# Espectrometría de masas del Tema 2: cada pico con la molécula (o el ion) que lo produce debajo.
import sys, json, numpy as np
from comp import *
R, I = sys.argv[1], sys.argv[2]
def g(x, m, s, a=1): return a*np.exp(-0.5*((x - m)/s)**2)
RED, BLU, GRN, K = '#d62728', '#1f3fd1', '#1a8a3a', '#333333'
sc = 0.0021                                   # misma escala para todas las proteínas de este apartado (caja de ±45 Å)

# ---- SDS-PAGE frente a MS: WT y Y48pCMF ----
fig = plt.figure(figsize=(11, 6.6)); a = fig.add_axes([0.03, 0.5, 0.2, 0.42]); b = fig.add_axes([0.33, 0.5, 0.64, 0.42])
a.set_xlim(0, 6); a.set_ylim(0, 10); a.axis('off'); a.add_patch(plt.Rectangle((0.3, 0.5), 5.4, 8.8, fc='#eef2f8', ec=GR))
for xx, t, c in [(1.1, 'WT', K), (3.3, 'mutante', RED)]: a.add_patch(plt.Rectangle((xx, 5.0), 1.6, 0.35, fc=c)); a.text(xx + 0.8, 9.6, t, ha='center', fontsize=10, color=c)
a.text(3.0, 2.6, 'misma banda:\nla SDS-PAGE no\ndistingue 43 Da', ha='center', fontsize=9.5, color=GR); a.set_title('SDS-PAGE', fontsize=11, color=BR, fontweight='bold')
x = np.linspace(12150, 12370, 2000); b.plot(x, g(x, 12235.3, 4, 1), color=K, lw=1.6); b.plot(x, g(x, 12277.9, 4, 0.8), color=RED, lw=1.6)
b.text(12230, 0.9, 'WT\n12 235,3', ha='right', fontsize=10, color=K); b.text(12284, 0.72, 'Y48pCMF\n12 277,9', ha='left', fontsize=10, color=RED)
b.annotate('', (12235.3, 1.18), (12277.9, 1.18), arrowprops=dict(arrowstyle='<->', color=BLU)); b.text(12256.6, 1.24, 'Δ = 42,6 Da', ha='center', fontsize=10.5, color=BLU, fontweight='bold')
b.set_ylim(0, 1.35); b.set_yticks([]); axes_clean(b); b.set_xlabel('m/z (iones [M+H]⁺)'); b.set_title('Espectrometría de masas (MALDI)', fontsize=11, color=BR, fontweight='bold')
under_peak(fig, b, 12235.3, 0, crop(f'{R}/m_cyt_wt.png'), 'citocromo c silvestre\nTyr48 (naranja): −OH', K, 0.38, sc*1.6, cx=0.45)
under_peak(fig, b, 12277.9, 0, crop(f'{R}/m_cyt_mut.png'), 'mutante Y48pCMF\npCMF48 (azul): −CH₂−COOH', RED, 0.38, sc*1.6, cx=0.8)
fig.text(0.5, 0.02, 'Es la misma proteína (hemo en marrón) con un solo grupo cambiado: −OH (17 Da) por −CH₂−COOH (59 Da) = +42 Da.', ha='center', fontsize=10, color=GR)
save(fig, f'{I}/c2_sds_vs_ms.jpg')

# ---- la diapositiva real (Guerra-Castellano 2015) ----
fig, ax, yb = fig_for_image(f'{I}/d10.jpg', 8, 2.8); px = lambda m: 480 + (m - 11000)*0.16
under_peak(fig, ax, px(12235.3), 325, crop(f'{R}/m_cyt_wt.png'), 'WT', K, yb - 0.01, sc*1.6, cx=0.6, fs=9)
under_peak(fig, ax, px(12277.9), 372, crop(f'{R}/m_cyt_mut.png'), 'Y48pCMF', RED, yb - 0.01, sc*1.6, cx=0.82, fs=9)
for xl, c, cx in [(290, K, 0.6), (345, RED, 0.82)]: fig.add_artist(ConnectionPatch(fig_xy(fig, ax, xl, 560), (cx - 0.05, yb - 0.04), 'figure fraction', 'figure fraction', color=c, lw=1, ls=':'))
save(fig, f'{I}/c2_d10.jpg')

# ---- aducto covalente: KRAS G12C + sotorasib ----
M0, D = 19292, 561; xx = np.linspace(19100, 20050, 3000)
fig = plt.figure(figsize=(12, 6.3)); cases = [('KRAS G12C sola', K, g(xx, M0, 6), 'm_kras', 'proteína sola\nM = 19 292 Da'),
    ('+ sotorasib (COVALENTE)', RED, g(xx, M0 + D, 6) + g(xx, M0, 6, 0.08), 'm_kras_cov', 'el fármaco (verde) queda unido\na la Cys12 (amarilla): M + 561'),
    ('+ fármaco NO covalente', BLU, g(xx, M0, 6), 'm_kras_nc', 'el fármaco se suelta al ionizar:\nsale a la misma masa')]
for i, (t, c, y, k, lab) in enumerate(cases):
    a = fig.add_axes([0.04 + 0.33*i, 0.55, 0.28, 0.36]); a.plot(xx, y, color=c, lw=1.8); a.set_yticks([]); axes_clean(a); a.set_ylim(0, 1.3)
    a.set_xticks([M0, M0 + D]); a.set_xticklabels(['19 292\n(M)', '19 853\n(M + fármaco)'], fontsize=8.5); a.set_title(t, fontsize=10.5, color=c, fontweight='bold')
    a.axvline(M0, color='#bbbbbb', lw=0.8, ls=':'); a.set_xlabel('masa deconvolucionada (Da)', fontsize=8.5)
    pk = M0 + D if i == 1 else M0; under_peak(fig, a, pk, 0, crop(f'{R}/{k}.png'), lab, c, 0.4, sc*1.25)
fig.text(0.5, 0.0, 'KRAS G12C (PDB 6OIM) con el sotorasib (561 Da), que reacciona con la Cys12 y se queda pegado: el pico se desplaza justo lo que pesa el fármaco.', ha='center', fontsize=9.5, color=GR)
save(fig, f'{I}/c2_aducto.jpg')

# ---- MALDI de una proteína: qué ion es cada pico ----
M = 12235; x = np.linspace(4000, 27000, 6000)
y = g(x, M + 1, 70, 1) + g(x, (M + 2)/2, 40, 0.35) + g(x, 2*M + 1, 110, 0.18) + g(x, M + 207, 80, 0.12)
fig = plt.figure(figsize=(12, 6.4)); a = fig.add_axes([0.06, 0.55, 0.9, 0.38]); a.plot(x, y, color=K, lw=1.2); axes_clean(a); a.set_yticks([]); a.set_ylim(0, 1.25)
a.set_xlabel('m/z'); a.set_ylabel('intensidad'); a.set_title('MALDI-TOF del citocromo c (M = 12 235 Da)', fontsize=11, color=BR, fontweight='bold')
for xm, ym, t, c in [(M + 1, 1.0, '[M+H]⁺  12 236', RED), ((M + 2)/2, 0.35, '[M+2H]²⁺  6 118', BLU), (2*M + 1, 0.18, '[2M+H]⁺  24 471', GRN), (M + 207, 0.12, 'aducto de matriz  +206', '#8a7000')]:
    a.text(xm + (350 if 'aducto' in t else 0), ym + 0.05, t, ha='left' if 'aducto' in t else 'center', fontsize=9.5, color=c, fontweight='bold')
for xm, k, lab, c, cx in [((M + 2)/2, 'm_cyt_2h', 'la misma molécula con\nDOS protones (z = 2):\nsale a la mitad', BLU, 0.17),
                           (M + 1, 'm_cyt_1h', 'una molécula con\nUN protón (bola dorada)', RED, 0.4),
                           (M + 207, 'm_cyt_matriz', 'molécula + una de\nmatriz (ác. sinapínico)', '#8a7000', 0.6),
                           (2*M + 1, 'm_cyt_dim', 'DOS moléculas pegadas al\nvaporizarse + un protón:\nno es un dímero real', GRN, 0.85)]:
    under_peak(fig, a, xm, 0, crop(f'{R}/{k}.png'), lab, c, 0.42, sc*1.3, cx=cx, fs=9)
save(fig, f'{I}/c2_maldi_spec.jpg')

# ---- ESI: el peine de cargas y la deconvolución ----
M = 16951; mp = 1.007; zs = np.arange(9, 22); x = np.linspace(700, 2000, 6000); y = np.zeros_like(x)
for z in zs: y += g(x, (M + z*mp)/z, 1.6, np.exp(-0.5*((z - 15)/3.0)**2))
fig = plt.figure(figsize=(12, 6.4)); a = fig.add_axes([0.05, 0.55, 0.6, 0.38]); b = fig.add_axes([0.72, 0.55, 0.25, 0.38])
a.plot(x, y, color=K, lw=1); axes_clean(a); a.set_yticks([]); a.set_ylim(0, 1.3); a.set_xlabel('m/z'); a.set_ylabel('intensidad')
for z in [12, 13, 14, 15, 16, 17, 18]:
    mz = (M + z*mp)/z; a.text(mz, np.exp(-0.5*((z - 15)/3.0)**2) + 0.05, f'{z}+', ha='center', fontsize=8.5, color='#b8860b' if z in (12, 15, 18) else BLU, fontweight='bold' if z in (12, 15, 18) else 'normal')
a.set_title('ESI de la apomioglobina de caballo: un pico por cada número de cargas', fontsize=11, color=BR, fontweight='bold')
xx = np.linspace(16800, 17100, 1000); b.plot(xx, g(xx, M, 4), color=BR, lw=1.8); axes_clean(b); b.set_yticks([]); b.set_ylim(0, 1.3); b.set_xticks([16900, 17000])
b.text(M, 1.06, 'M = 16 951 Da', ha='center', fontsize=10.5, color=BR, fontweight='bold'); b.set_xlabel('masa (Da)'); b.set_title('Deconvolucionado', fontsize=11, color=BR, fontweight='bold')
for z, cx in [(18, 0.1), (15, 0.27), (12, 0.47)]:
    under_peak(fig, a, (M + z*mp)/z, 0, crop(f'{R}/m_mb_{z}.png'), f'{z} protones\nm/z = {(M + z*mp)/z:.0f}'.replace('.', ','), '#b8860b', 0.43, sc*1.3, cx=cx, fs=9)
under_peak(fig, b, M, 0, crop(f'{R}/m_mb_0.png'), 'la molécula neutra:\nsu masa real', BR, 0.43, sc*1.3, fs=9)
fig.text(0.36, 0.02, 'Es SIEMPRE la misma molécula: solo cambia cuántos protones (bolas doradas) lleva. Más cargas → menor m/z → más a la izquierda.', ha='center', fontsize=9.5, color=GR)
save(fig, f'{I}/c2_esi.jpg')

# ---- diapositiva de deconvolución (citocromo c + glucagón) ----
fig, ax, yb = fig_for_image(f'{I}/d36.jpg', 8, 2.2); px = lambda m: 462 + (m - 2000)*0.04667
under_peak(fig, ax, 537, 592, crop(f'{R}/m_glucagon.png'), 'glucagón (3 483 Da):\nsus picos 3+ y 4+', GRN, yb - 0.01, sc*1.4, fs=8.5)
under_peak(fig, ax, 922, 425, crop(f'{R}/m_cyt_blk.png'), 'citocromo c (12 355 Da):\nsus picos de 8+ a 16+', K, yb - 0.01, sc*1.4, fs=8.5)
save(fig, f'{I}/c2_d36.jpg')

# ---- huella peptídica de la ubiquitina ----
P = json.load(open(f'{R}/ub_peps.json')); seq = 'MQIFVKTLTGKTITLEVEPSDTIENVKAKIQDKEGIPPDQQRLIFAGKQLEDGRTLSDYNIQKESTLHLVLRLRGG'
mono = {'A': 71.03711, 'R': 156.10111, 'N': 114.04293, 'D': 115.02694, 'C': 103.00919, 'E': 129.04259, 'Q': 128.05858, 'G': 57.02146, 'H': 137.05891, 'I': 113.08406, 'L': 113.08406,
        'K': 128.09496, 'M': 131.04049, 'F': 147.06841, 'P': 97.05276, 'S': 87.03203, 'T': 101.04768, 'W': 186.07931, 'Y': 163.06333, 'V': 99.06841}
fig = plt.figure(figsize=(12, 6.4)); s = fig.add_axes([0.03, 0.82, 0.94, 0.12]); s.set_xlim(0, 77); s.set_ylim(0, 2); s.axis('off')
for (a0, b0), c in zip(P['peps'], P['cols']):
    for i in range(a0, b0 + 1):
        s.add_patch(plt.Rectangle((i - 0.5, 0.6), 0.95, 0.9, fc=c, ec='white')); s.text(i, 1.05, seq[i - 1], ha='center', va='center', fontsize=7, color='white', fontweight='bold')
    if b0 < 76: s.text(b0 + 0.5, 1.75, '✂', ha='center', fontsize=10, color=RED)
s.text(0, 0.15, 'Ubiquitina (76 aa). La tripsina corta detrás de cada K y R (✂): cada color es un péptido.', fontsize=9.5, color=GR)
a = fig.add_axes([0.06, 0.1, 0.56, 0.62]); x = np.linspace(400, 1900, 6000); y = np.zeros_like(x)
for (a0, b0), c in zip(P['peps'], P['cols']):
    p = seq[a0 - 1:b0]; mz = sum(mono[q] for q in p) + 18.0106 + 1.00728
    if mz < 450: continue
    h, ha = {503: (1.0, 'right'), 519: (0.55, 'left'), 648: (0.8, 'center'), 717: (0.95, 'center'), 765: (0.6, 'center'), 1039: (1.0, 'right'), 1067: (0.7, 'center'), 1081: (0.4, 'left'), 1787: (0.6, 'center')}[int(mz)]
    a.plot([mz, mz], [0, h], color=c, lw=2.2); a.text(mz + {'right': 6, 'left': -6, 'center': 0}[ha], h + 0.03, f'{p}\n{mz:.1f}'.replace('.', ','), ha=ha, fontsize=7.5, color=c, fontweight='bold')
a.set_xlim(400, 1900); a.set_ylim(0, 1.3); a.set_yticks([]); axes_clean(a); a.set_xlabel('m/z de los péptidos [M+H]⁺ (MALDI)')
a.set_title('Espectro: un pico por péptido', fontsize=11, color=BR, fontweight='bold')
put(fig, crop(f'{R}/m_ub_pep.png'), 0.82, 0.74, w=0.27)
fig.text(0.82, 0.12, 'La misma ubiquitina en 3D, con cada\npéptido de su color. Los trocitos de 2 aa\n(gris) salen por debajo de m/z 400.', ha='center', fontsize=9.5, color=GR)
save(fig, f'{I}/c2_huella.jpg')
