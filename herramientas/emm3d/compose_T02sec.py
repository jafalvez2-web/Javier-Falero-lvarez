# SEC del Tema 2: cada pico con su proteína real debajo, a escala.
import sys, numpy as np
from comp import *
R, I = sys.argv[1], sys.argv[2]
def gauss(x, m, s, a=1): return a*np.exp(-0.5*((x - m)/s)**2)
# ---- calibrado ----
std = [(440, 9.2, 'ferritina', 'fer', '#6a1b9a'), (158, 10.9, 'aldolasa', 'ald', '#c62828'), (75, 12.2, 'conalbúmina', 'con', '#ef6c00'),
       (44, 13.2, 'ovoalbúmina', 'ova', '#2e7d32'), (29, 14.0, 'anhidrasa\ncarbónica', 'ca', '#1565c0'), (13.7, 15.3, 'ribonucleasa A', 'rna', '#00838f')]
fig = plt.figure(figsize=(12, 6.4)); a1 = fig.add_axes([0.06, 0.5, 0.9, 0.44])
x = np.linspace(7.5, 16.5, 600)
for M, v, n, k, c in std:
    a1.fill_between(x, gauss(x, v, 0.28), color=c, alpha=0.75, lw=0); a1.text(v, 1.05, f'{M:g}'.replace('.', ','), ha='center', fontsize=10, color=c, fontweight='bold')
a1.text(12.2, 1.25, 'patrones de masa conocida (kDa)', ha='center', fontsize=10, color=BR)
a1.set_ylim(0, 1.35); a1.set_xlim(7.5, 16.5); a1.set_xlabel('volumen de elución, Ve (mL)'); a1.set_ylabel('A$_{280}$'); a1.set_yticks([]); axes_clean(a1)
a1.set_title('Se pasan proteínas patrón (de masa conocida) por la columna', fontsize=11, color=BR, fontweight='bold', pad=10)
for i, (M, v, n, k, c) in enumerate(std):
    under_peak(fig, a1, v, 0.0, crop(f'{R}/m_{k}_cal.png'), n + '\n' + f'{M:g} kDa'.replace('.', ','), c, 0.37, 0.0019, fs=9.5)
fig.text(0.5, 0.1, 'Las seis proteínas, dibujadas a la misma escala. Cuanto más grande es, menos poros del gel puede recorrer y antes sale (menor Ve).', ha='center', fontsize=10, color=GR)
save(fig, f'{I}/c2_sec_calib.jpg')
fig = plt.figure(figsize=(6, 4)); a2 = fig.add_axes([0.14, 0.14, 0.82, 0.78])
V = np.array([s[1] for s in std]); Lm = np.log10([s[0] for s in std]); kk, b = np.polyfit(V, Lm, 1)
vv = np.linspace(8.5, 16.2, 10); a2.plot(vv, kk*vv + b, color=GR, lw=1.3)
for M, v, n, k, c in std: a2.plot(v, np.log10(M), 'o', color=c, ms=8); a2.text(v + 0.15, np.log10(M) + 0.05, n.split('\n')[0], fontsize=8.5, color=c)
vx = (np.log10(24.7) - b)/kk; Y = '#d81b60'
a2.plot([vx, vx], [0.9, np.log10(24.7)], '--', color=Y); a2.plot([8.5, vx], [np.log10(24.7)]*2, '--', color=Y); a2.plot(vx, np.log10(24.7), 's', color=Y, ms=9)
a2.text(vx - 0.2, np.log10(24.7) - 0.3, 'tu proteína: mides su Ve\n→ log M → M ≈ 24,7 kDa', color=Y, fontsize=9.5, ha='right')
a2.set_xlabel('Ve (mL)'); a2.set_ylabel('log M'); a2.set_ylim(0.9, 2.85); a2.set_xlim(8.5, 16.8); axes_clean(a2)
a2.set_title('Recta de calibrado: log M frente a Ve', fontsize=11, color=BR, fontweight='bold')
save(fig, f'{I}/c2_sec_recta.jpg')

# ---- V0 y Vt ----
fig, a, yb = fig_for_image(f'{I}/f_v0vt.jpg', 11, 2.6)
px = lambda v: 128 + v*50.96
for v, k, lab, c in [(8, 'm_agg_red', 'agregado de proteínas\n(no cabe en ningún poro)', '#d62728'), (15, 'm_ova_or', 'ovoalbúmina, 44 kDa\n(entra en algunos poros)', '#e08a00'),
                     (24, 'm_azida', 'azida, 65 Da: casi invisible\na esta escala (entra en todos)', '#1a9a6a')]:
    under_peak(fig, a, px(v), 1092, crop(f'{R}/{k}.png', 30 if k == 'm_azida' else 8), lab, c, yb - 0.02, 0.0016)
save(fig, f'{I}/c2_v0vt.jpg')

# ---- x_sec: bajo el cromatograma, la proteína grande y la pequeña ----
fig, a, yb = fig_for_image(f'{I}/x_sec.jpg', 11, 2.2)
pxs = lambda v: 560 + (v - 5)*48
for v, k, lab, c in [(10.5, 'm_ald_red', 'grande: aldolasa, 158 kDa', '#d62728'), (16.5, 'm_rna_tq', 'pequeña: ribonucleasa A, 13,7 kDa', '#1a9a6a')]:
    under_peak(fig, a, pxs(v), 948, crop(f'{R}/{k}.png'), lab, c, yb - 0.01, 0.003)
save(fig, f'{I}/c2_x_sec.jpg')

# ---- diapositiva d06 ----
fig, a, yb = fig_for_image(f'{I}/d06.jpg', 8, 2.3)
for x, k, lab, c in [(605, 'm_agg_dred', 'agregado\n→ V₀', '#a01818'), (760, 'm_ova_dor', 'ovoalbúmina\n→ Ve', '#d2691e'),
                     (870, 'm_azida_ye', 'sal, azida\n→ Vt', '#b8a000')]:
    under_peak(fig, a, x, 720, crop(f'{R}/{k}.png', 30 if 'azida' in k else 8), lab, c, yb - 0.01, 0.0012, fs=8)
save(fig, f'{I}/c2_d06.jpg')

# ---- globular frente a alargada ----
fig = plt.figure(figsize=(11, 7.4)); a = fig.add_axes([0.08, 0.64, 0.88, 0.3]); x = np.linspace(6, 20, 600)
a.plot(x, gauss(x, 11, 0.45), color='#d62728', lw=2.2); a.plot(x, gauss(x, 14, 0.45), color='#1f5fbf', lw=2.2)
a.text(10.6, 1.03, 'alargada: sale antes,\n«parece» de 90 kDa', color='#d62728', ha='right', fontsize=10); a.text(14.4, 1.03, 'globular: sale donde le toca,\n30 kDa (bien)', color='#1f5fbf', fontsize=10)
a.set_ylim(0, 1.3); a.set_xlim(6, 20); a.set_yticks([]); a.set_ylabel('A$_{280}$'); a.set_xlabel('Ve (mL)'); axes_clean(a)
a.set_title('Dos proteínas de la MISMA masa (~30 kDa) en la SEC', fontsize=11, color=BR, fontweight='bold')
under_peak(fig, a, 11, 0, crop(f'{R}/m_tro_red.png', thr=2), 'tropomiosina (una cadena, ~33 kDa): una hélice larguísima.\nAl girar en el agua «barre» la esfera roja → r$_h$ grande', '#d62728', 0.5, 0.0042, cx=0.3)
under_peak(fig, a, 14, 0, crop(f'{R}/m_ca_blue.png', 4, thr=2), 'anhidrasa carbónica (29 kDa):\ncompacta, esfera pequeña → r$_h$ pequeño', '#1f5fbf', 0.5, 0.0042, cx=0.8)
fig.text(0.5, 0.0, 'Dibujadas a la misma escala. La SEC no mide la masa sino el tamaño (r$_h$): una proteína alargada o desordenada parece más pesada.', ha='center', fontsize=9.5, color=GR)
save(fig, f'{I}/c2_rh_forma.jpg')

# ---- SEC frente a SDS-PAGE: cuántas cadenas tiene el complejo ----
OR = '#e08a00'; fig = plt.figure(figsize=(11, 6.0))
a = fig.add_axes([0.06, 0.55, 0.36, 0.36]); x = np.linspace(8, 18, 500); a.plot(x, gauss(x, 14.25, 0.4), color=OR, lw=2.2)
a.set_yticks([]); a.set_xlabel('Ve (mL)'); a.set_ylabel('A$_{280}$'); axes_clean(a); a.set_ylim(0, 1.2); a.set_title('SEC (proteína nativa)', fontsize=11, color=BR, fontweight='bold')
a.text(14.7, 0.9, 'M$_{SEC}$ = 24,7 kDa\n(por la recta de calibrado)', color=OR, fontsize=9.5)
under_peak(fig, a, 14.25, 0, crop(f'{R}/m_dimer_or.png'), 'el complejo ENTERO:\nlas dos cadenas juntas (naranja y marrón)', OR, 0.44, 0.0045)
g = fig.add_axes([0.5, 0.18, 0.12, 0.73]); g.set_xlim(0, 2); g.set_ylim(0, 10); g.axis('off'); g.add_patch(plt.Rectangle((0, 0), 2, 10, fc='#eef2fb', ec=GR))
for yy, t in [(8.6, '66'), (7.2, '45'), (5.7, '29'), (4.4, '20'), (3.1, '14'), (1.6, '6,5')]: g.plot([0.15, 0.85], [yy]*2, color='#2b3a8f', lw=3); g.text(-0.1, yy, t, ha='right', va='center', fontsize=8.5)
g.plot([1.15, 1.85], [2.85]*2, color=OR, lw=5); g.text(1, 10.4, 'SDS-PAGE', ha='center', fontsize=11, color=BR, fontweight='bold'); g.text(-0.1, 10.0, 'kDa', ha='right', fontsize=8.5)
g.text(0.5, -0.5, 'patrones', ha='center', fontsize=8.5); g.text(1.5, -0.5, 'muestra', ha='center', fontsize=8.5)
im = crop(f'{R}/m_sds_chain.png'); b, _ = put(fig, im, 0.82, 0.74, w=0.19)
fig.add_artist(ConnectionPatch(fig_xy(fig, g, 1.85, 2.85), (0.73, 0.55), 'figure fraction', 'figure fraction', color=OR, lw=1, ls=':'))
fig.text(0.82, 0.76, 'banda de 12,4 kDa: UNA sola cadena,\ndesplegada y cubierta de SDS\n(cola amarilla pegada, cabeza − azul fuera)', ha='center', va='bottom', fontsize=9.5, color=OR, fontweight='bold')
fig.text(0.5, 0.02, 'n = M$_{SEC}$ / M$_{SDS}$ = 24,7 / 12,4 ≈ 2  →  HOMODÍMERO (dos cadenas iguales)', ha='center', fontsize=12, color=BR, fontweight='bold')
save(fig, f'{I}/c2_sec_sds.jpg')
