"""Gráficas de los ejercicios de examen redibujadas en digital (a partir de las fotos de los exámenes).
Los valores son aproximados: se han leído de las fotos.
Uso: python figs_examenes.py OUTDIR
"""
import os, sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
OUT = (sys.argv[1] if len(sys.argv) > 1 else 'out_ex') + '/'; os.makedirs(OUT, exist_ok=True)
plt.rcParams['font.family'] = 'DejaVu Sans'
rng = np.random.default_rng(11)
ORA, BLU, RED, GR = '#e39b3a', '#2c4fa3', '#c0392b', '#666666'


def gaussian_filter1d(y, s):
    k = np.exp(-0.5 * (np.arange(-4 * s, 4 * s + 1) / s) ** 2); k /= k.sum()
    yp = np.pad(y, 4 * s, mode='edge'); return np.convolve(yp, k, 'valid')


def clean(ax):
    for s in ['top', 'right']: ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=9)


def save(fig, n):
    fig.savefig(OUT + n + '.png', dpi=150, bbox_inches='tight', facecolor='white'); plt.close(fig)


def g(x, m, s, a=1.0):
    return a * np.exp(-0.5 * ((x - m) / s) ** 2)

# ---------------- PFTMK: ITC de dTMP y dGMP ----------------
fig, axs = plt.subplots(2, 2, figsize=(9, 6), gridspec_kw=dict(height_ratios=[1, 1.3]))
for col, (lig, rmax, n, dh, h0, inj, amp) in enumerate([('dTMP', 2.5, 1.0, -9.0, -0.5, 30, 2.6), ('dGMP', 0.95, 0.45, -14.0, -1.0, 28, 3.2)]):
    t = np.linspace(0, 1, 3000); y = np.zeros_like(t)
    r = np.linspace(0.08, rmax, inj)
    frac = 1 / (1 + np.exp((r - n) / (0.18 * n)))
    for k, (ti, f) in enumerate(zip(np.linspace(0.05, 0.95, inj), frac)):
        y -= (0.25 + amp * f) * np.exp(-np.clip(t - ti, 0, None) / 0.008) * (t >= ti)
    a = axs[0, col]; a.plot(t * 100, y, color='k', lw=0.6); a.set_ylabel('µcal/s' if col == 0 else ''); clean(a)
    a.set_title(f'{lig} sobre PfTMK', fontsize=11, fontweight='bold')
    a.set_xlabel('tiempo (min)', fontsize=8.5); a.xaxis.set_tick_params(labelbottom=True)
    b = axs[1, col]
    q = h0 + (dh - h0) * frac + rng.normal(0, 0.12, inj)
    b.plot(r, q, 's', color='k', ms=4); b.set_xlabel(f'[{lig}]:[PfTMK]'); clean(b)
    if col == 0: b.set_ylabel('kcal/mol de inyectante')
    b.set_xlim(0, 3.0 if col == 0 else 1.5)
for a in axs[0]: a.set_xlim(0, 100)
fig.tight_layout(); save(fig, 'ex_pftmk_itc')

# ---------------- PFTMK: HMQC ----------------
fig, ax = plt.subplots(figsize=(7.2, 3.4))
peaks = [(1.022, 11.45, '#7a1020', 1.0), (1.012, 11.38, '#e8a0a8', 0.8), (0.923, 10.05, '#999999', 0.8), (0.915, 10.19, '#e8a0a8', 0.8),
         (0.902, 10.82, '#7a1020', 1.0), (0.840, 10.68, '#e8a0a8', 0.9), (0.800, 10.60, '#7a1020', 1.0), (0.833, 11.55, '#999999', 0.7), (0.793, 11.48, '#bbbbbb', 0.5)]
X, Y = np.meshgrid(np.linspace(0.75, 1.07, 400), np.linspace(9.7, 12.1, 300))
for x0, y0, c, a in peaks:
    Z = a * np.exp(-0.5 * (((X - x0) / 0.008) ** 2 + ((Y - y0) / 0.07) ** 2))
    ax.contour(X, Y, Z, levels=[0.15, 0.35, 0.6, 0.85], colors=c, linewidths=1.0)
ax.text(1.01, 11.05, 'I11-dGMP', color='#c06070', fontsize=10); ax.text(1.02, 11.85, 'I11-dTMP', color='k', fontsize=10)
ax.text(0.83, 10.25, 'I198-dTMP', color='k', fontsize=10); ax.text(0.865, 10.98, 'I198-dGMP', color='#c06070', fontsize=10)
ax.set_xlim(1.06, 0.76); ax.set_ylim(12.1, 9.7); ax.set_xlabel('¹H (ppm)'); ax.set_ylabel('¹³C (ppm)')
ax.plot([], [], color='#7a1020', label='con dTMP'); ax.plot([], [], color='#e8a0a8', label='con dGMP'); ax.plot([], [], color='#999999', label='otras señales')
ax.legend(fontsize=8.5, frameon=False, loc='lower center', ncol=3, bbox_to_anchor=(0.5, -0.42))
fig.tight_layout(); save(fig, 'ex_pftmk_hmqc')

# ---------------- PFTMK: RMSD de la dinámica ----------------
fig, axs = plt.subplots(3, 1, figsize=(7.5, 6.2), sharex=True)
t = np.linspace(0, 20, 1500)
def tr(base, noise, rise=1.5, bumps=()):
    y = base * (1 - np.exp(-t / rise)) + noise * np.convolve(rng.normal(size=t.size), np.ones(8) / 8, 'same') * 3
    for c, w, h in bumps: y += g(t, c, w, h)
    return y
data = {'A': (tr(2.6, 0.12, 1.2, [(14, 1.0, -0.25)]) + 0.9, tr(1.9, 0.08, 4) + 0.9),
        'B': (tr(1.7, 0.10, 4, [(12.5, 1.2, 0.8), (15.0, 0.5, 0.4)]) + 0.6, tr(1.6, 0.06, 5) + 0.6),
        'C': (tr(1.3, 0.22, 0.3) + 0.5, tr(0.6, 0.09, 0.3) + 0.5)}
for a, (k, (b, o)) in zip(axs, data.items()):
    a.plot(t, b, color=BLU, lw=0.8, label='dGMP'); a.plot(t, o, color=ORA, lw=0.8, label='dTMP'); clean(a)
    a.text(0.2, a.get_ylim()[1] * 0.92, k, fontsize=11, fontweight='bold')
axs[0].legend(frameon=False, fontsize=9, loc='lower right', ncol=2)
axs[1].set_ylabel('RMSD (Å)'); axs[2].set_xlabel('tiempo (ns)')
fig.tight_layout(); save(fig, 'ex_pftmk_md')

# ---------------- SLR1: SEC ----------------
rows = [('Trx-GID1', [(13.4, 0.36, 1)]),
        ('Trx-SLR1(M1-H327)', [(11.75, 0.32, 1)]),
        ('Trx-GID1/GA₃/Trx-SLR1(M1-H327)', [(11.6, 0.30, 1), (13.4, 0.4, 0.15)]),
        ('Trx-SLR1(M1-A172)', [(12.7, 0.34, 1)]),
        ('Trx-GID1/GA₃/Trx-SLR1(M1-A172)', [(12.45, 0.30, 1), (13.5, 0.4, 0.25)]),
        ('Trx-SLR1(M1-E104)', [(13.8, 0.36, 1)]),
        ('Trx-GID1/GA₃/Trx-SLR1(M1-E104)', [(14.0, 0.40, 1), (15.0, 0.45, 0.3)]),
        ('Trx-SLR1(M28-A112)', [(14.45, 0.36, 1)]),
        ('Trx-GID1/GA₃/Trx-SLR1(M28-A112)', [(13.3, 0.30, 1)])]
fig, ax = plt.subplots(figsize=(8, 7.2))
x = np.linspace(10, 20, 800)
for i, (lab, pk) in enumerate(rows):
    off = (len(rows) - 1 - i) * 1.25
    y = np.zeros_like(x)
    for m, s, h in pk: y += h * (g(x, m, s) + 0.35 * g(x, m + 0.9, 0.9))
    ax.plot(x, off + y * 0.95, color='k', lw=1.2)
    ax.text(9.8, off + 0.15, lab, ha='right', fontsize=9.5, fontweight='bold' if 'GA' in lab else 'normal')
for M, v in [(134, 11.7), (67, 13.15), (43, 14.3), (25, 16.1)]:
    ax.annotate(f'{M}', (v, len(rows) * 1.25 - 0.05), (v, len(rows) * 1.25 + 0.55), ha='center', fontsize=9, arrowprops=dict(arrowstyle='->', lw=1))
ax.text(14.2, len(rows) * 1.25 + 1.1, 'patrones (kDa)', ha='center', fontsize=9, color=GR)
ax.set_xlim(10, 20); ax.set_yticks([]); ax.set_xlabel('Volumen de elución (mL)')
for s in ['top', 'right', 'left']: ax.spines[s].set_visible(False)
save(fig, 'ex_slr1_sec')

# ---------------- SLR1: ITC (termograma) ----------------
fig, ax = plt.subplots(figsize=(7, 3.6))
t = np.linspace(0, 72, 6000)
def thermo(base0, base1, hs):
    y = base0 + (base1 - base0) * t / 72
    for ti, h in zip(np.linspace(3, 69, len(hs)), hs):
        y += h * np.exp(-np.clip(t - ti, 0, None) / 0.35) * (t >= ti)
    return y
n = 20
ax.plot(t, thermo(1.25, 1.45, [0.75] * n), color='k', lw=0.8)
frac = 1 / (1 + np.exp((np.arange(n) - 9) / 1.3))
ax.plot(t, thermo(0.0, 0.35, list(0.6 * (1 - frac) + 0.02)), color='k', lw=0.8)
ax.text(52, 2.2, 'SLR1 : tampón', fontsize=9.5); ax.text(45, 1.05, 'SLR1 : tampón + OsGID1/GA', fontsize=9.5)
ax.annotate('EXO', (1.5, 1.3), (1.5, 2.2), fontsize=9, arrowprops=dict(arrowstyle='->', lw=1.2), ha='center', rotation=90)
ax.set_xlim(0, 72); ax.set_ylim(-0.4, 2.5); ax.set_xlabel('Tiempo (min)'); ax.set_ylabel('µcal/s'); clean(ax)
save(fig, 'ex_slr1_itc')

# ---------------- Diciembre 2019: fluorescencia y DSC ----------------
fig, ax = plt.subplots(figsize=(6.4, 4.2))
pts = [(278, 162), (283, 157), (289, 161), (295, 151), (305, 140), (312, 129), (318, 120), (325, 116), (333, 103), (340, 101), (346, 92), (350, 85), (355, 81), (360, 72), (368, 61)]
xs, ys = zip(*pts); T = np.linspace(278, 368, 400); F = np.interp(T, xs, ys)
ax.plot(T, gaussian_filter1d(F, 5), color='k', lw=2)
ax.plot([270, 380], [194.91, 43.84], ':', color=RED, lw=1.5)
ax.text(286, 184, 'Y$_F$: 194,91', fontsize=9); ax.text(338, 44, 'Y$_{UF}$: 43,84', fontsize=9)
ax.annotate('T$_m$ = 347,1', (320, 121), (310, 160), fontsize=11, color=RED, ha='center', arrowprops=dict(arrowstyle='->', color=RED, lw=1.5))
ax.set_xlim(270, 380); ax.set_ylim(40, 200); ax.set_xlabel('Temperatura (K)'); ax.set_ylabel('Intensidad (u.a.)'); clean(ax)
ax.text(272, 202, 'A', fontsize=12, fontweight='bold')
save(fig, 'ex_dic19_fluo')

fig, ax = plt.subplots(figsize=(6.4, 4.2))
pts = [(277, -3510), (282, -3400), (290, -3455), (300, -3620), (310, -3850), (316, -4000), (323, -4100), (330, -4030), (337, -3900), (344, -3975), (352, -4100), (362, -4320), (370, -4620), (377, -4950), (383, -5300)]
xs, ys = zip(*pts); T = np.linspace(277, 383, 500); C = gaussian_filter1d(np.interp(T, xs, ys), 6)
ax.plot(T, C, color='k', lw=2, label='Datos')
bl = [(277, -3530), (290, -3460), (316, -4010), (330, -4035), (344, -3965), (352, -4100), (362, -4320), (370, -4620), (377, -4950), (383, -5300)]
bx, by = zip(*bl); ax.plot(bx, by, color=RED, lw=1.5, label='Línea base')
for x0, y0, s in [(282, -3400, 'T$_{m1}$: 9,05 °C / 282,05 K'), (337.6, -3900, 'T$_{m3}$: 64,65 °C / 337,65 K')]:
    ax.text(x0 - 3, y0 + 70, s, fontsize=8.5)
ax.text(318, -4200, 'T$_{m2}$: 50,40 °C / 323,4 K', fontsize=8.5)
ax.set_xlabel('Temperatura (K)'); ax.set_ylabel('Cp molar (kJ mol⁻¹ K⁻¹)'); ax.legend(frameon=False, fontsize=9); clean(ax)
ax.set_ylim(-5500, -3000)
save(fig, 'ex_dic19_dsc')

# ---------------- Colágeno (esquemas: la foto es muy borrosa) ----------------
fig, ax = plt.subplots(figsize=(5.6, 3.8))
T = np.linspace(20, 70, 300)
ax.plot(T, 4 + 3.5 / (1 + np.exp((T - 34) / 2.2)) - 0.03 * (T - 20), color='k', lw=2, label='péptido 1')
ax.plot(T, 4 + 3.5 / (1 + np.exp((T - 55) / 2.2)) - 0.03 * (T - 20), color=RED, lw=2, label='péptido 2')
ax.text(22, 1.8, 'cadenas\nsueltas', fontsize=9, color=GR); ax.text(41, 7.6, 'triple hélice', fontsize=9, color=GR)
for tm, c in [(34, 'k'), (55, RED)]: ax.axvline(tm, ls=':', color=c, lw=1); ax.text(tm + 0.5, 0.4, f'T$_m$', color=c, fontsize=9)
ax.set_xlabel('Temperatura (°C)'); ax.set_ylabel('[θ]$_{225}$ (×10³ deg cm² dmol⁻¹)'); ax.legend(frameon=False, fontsize=9); clean(ax)
ax.set_ylim(0, 8.5)
save(fig, 'ex_col_cd')

fig, ax = plt.subplots(figsize=(7, 3.2))
n = 30; xs = np.arange(n)
bvals = np.abs(rng.normal(1.0, 0.25, n)) * np.where(xs % 3 == 0, 0.6, 1.1) * (1 + 0.8 * np.exp(-((xs - 0) / 3) ** 2) + 0.8 * np.exp(-((xs - n + 1) / 3) ** 2))
cols = ['#1f3fd1' if i % 3 == 0 else ('#8c7252' if i % 3 == 1 else '#e39b3a') for i in xs]
ax.bar(xs, bvals * 25, color=cols)
lab = ['G', 'P', 'O'] * 10
ax.set_xticks(xs); ax.set_xticklabels(lab, fontsize=8); ax.set_ylabel('Factor B (Å²)'); ax.set_xlabel('Residuo (repeticiones G-P-O)'); clean(ax)
save(fig, 'ex_col_b')

fig, ax = plt.subplots(figsize=(5.6, 3.8))
T = np.linspace(35, 75, 400)
for m, w, h, c, l in [(45, 3.0, 1.45, '#9bb7e0', '1'), (47, 2.8, 2.2, '#2c4fa3', '2'), (49, 3.0, 2.6, '#1b2a5a', '3'), (60, 4.0, 2.5, '#d07b3a', '4')]:
    ax.plot(T, g(T, m, w, h), color=c, lw=2); ax.text(m, h + 0.08, l, ha='center', fontsize=10, color=c)
ax.set_xlabel('Temperatura (°C)'); ax.set_ylabel('Cp (kcal mol⁻¹ K⁻¹)'); ax.set_ylim(0, 3.1); clean(ax)
save(fig, 'ex_col_dsc')

# ---- Enero 2026: fluorescencia de Trp de apo-hTF con surfactantes (paneles b y e) ----
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.9), gridspec_kw=dict(width_ratios=[1, 1.25]))
wl = np.linspace(310, 495, 300)
cm = plt.get_cmap('viridis')
for i, c in enumerate(np.linspace(0, 1, 14)):
    I = 1.3 + 2.5 * (1 - np.exp(-3.5 * c))
    pk = 343 - 4 * c
    y = I * np.exp(-0.5 * ((wl - pk) / np.where(wl < pk, 22, 35)) ** 2)
    a1.plot(wl, y, color=cm(c), lw=1.2)
a1.annotate('', xy=(398, 3.6), xytext=(398, 1.4), arrowprops=dict(arrowstyle='->', lw=1.5))
a1.text(405, 2.4, '[TTAB]\n0 → 15 mM', fontsize=9)
a1.set_xlabel('Longitud de onda (nm)'); a1.set_ylabel('Intensidad de fluorescencia (×10⁷)')
a1.set_title('(b) Espectros de emisión (excitando Trp)', fontsize=10); a1.set_ylim(0, 4.2); clean(a1)
x = np.logspace(-2, np.log10(25), 70)
def curva(x, cac, cmc, top, fin, xend=25):
    y = np.full_like(x, 1.38)
    sub = (x > cac) & (x <= cmc)
    t = (np.log(x[sub]) - np.log(cac)) / (np.log(cmc) - np.log(cac))
    y[sub] = 1.38 + (top - 1.38) * t ** 1.6
    post = x > cmc
    t2 = (np.log(x[post]) - np.log(cmc)) / (np.log(xend) - np.log(cmc))
    y[post] = top + (fin - top) * t2
    return y
for (lab, c, cac, cmc, top, fin, mk) in [('CTAB', '#e02020', 0.04, 0.55, 4.0, 3.2, 'o'),
                                        ('TTAB', '#22a03a', 0.3, 1.4, 3.8, 3.0, 'o'),
                                        ('DTAB', '#1f4fd1', 2.0, 10, 3.05, 2.7, 'o'),
                                        ('SDS', '#a050d0', 0.35, 0.85, 2.05, 1.6, 'o')]:
    xx = x if lab != 'CTAB' else x[x < 3.2]
    if lab == 'TTAB': xx = x[x < 11]
    a2.plot(xx, curva(xx, cac, cmc, top, fin), '-', marker=mk, ms=3.5, mfc='white', color=c, lw=1, label=lab)
    a2.text(cmc * (1.0 if lab != 'SDS' else 1.15), top + (0.18 if lab == 'TTAB' else 0.08), 'CMC', color=c, fontsize=7.5, ha='center' if lab != 'SDS' else 'left')
    a2.text(cac * (1.0 if lab != 'SDS' else 1.25), 1.25 if lab != 'SDS' else 1.1, 'CAC', color=c, fontsize=7.5, ha='center' if lab != 'SDS' else 'left', va='top')
a2.set_xscale('log'); a2.set_ylim(1.0, 4.4)
a2.text(0.03, 3.2, 'región\npremicelar', fontsize=8, style='italic', color='#333')
a2.text(4, 3.9, 'región\npostmicelar', fontsize=8, style='italic', color='#333')
a2.set_xlabel('[Surfactante] (mM)'); a2.set_ylabel('Intensidad a λ máx (×10⁷)')
a2.set_title('(e) Valoración con cada surfactante', fontsize=10); a2.legend(frameon=False, fontsize=8.5, loc='upper left'); clean(a2)
fig.tight_layout(); save(fig, 'ex_ene26_fluo')

# ---- Enero 2025: SPR de CDK2 con NU6310 y NU6300 ----
fig, axs = plt.subplots(2, 2, figsize=(8.4, 5.6))
rng2 = np.random.default_rng(7)
for r, (nom, plats, koff) in enumerate([('NU6310', [66, 54, 31, 11, 3], 0.055), ('NU6300', [60, 45, 21, 6, 1.2], 0.05)]):
    a = axs[r, 0]
    t = np.linspace(-300, 200, 1500)
    for t0 in [-240, -120, -60, -30]:
        y = np.where(t < t0, 0, np.where(t < 0, 100 * (1 - np.exp(-(t - t0) / 2.5)), 100 * np.exp(-koff * 0.9 * t)))
        a.plot(t, y + rng2.normal(0, 0.8, t.size), color='#d0402a', lw=0.9)
    a.set_xlim(-300, 200); a.set_ylim(-10, 115); a.set_xlabel('Tiempo (s)'); a.set_ylabel('Respuesta normalizada (RU)')
    a.text(-0.32, 0.5, nom, transform=a.transAxes, rotation=90, va='center', fontsize=11, fontweight='bold'); clean(a)
    b = axs[r, 1]
    t = np.linspace(-10, 140, 800)
    cols = ['#c0392b', '#c8b400', '#8e44ad', '#2c3e9a', '#7a4a2a'] if r == 0 else ['#2a3fd1', '#c8b400', '#8b2a1a', '#6a4aa0', '#7a4a2a']
    for P, c in zip(plats, cols):
        fit = np.where(t < 0, 0, np.where(t < 60, P * (1 - np.exp(-t / 4)), P * (1 - np.exp(-15)) * np.exp(-koff * (t - 60))))
        b.plot(t, fit + rng2.normal(0, 0.6, t.size), color=c, lw=1.6)
        b.plot(t, fit, color='k', lw=0.8)
    b.set_xlim(-10, 140); b.set_xlabel('Tiempo (s)'); b.set_ylabel('Respuesta (RU)'); clean(b)
axs[0, 0].set_title('A', loc='left', fontweight='bold'); axs[0, 1].set_title('B', loc='left', fontweight='bold')
fig.tight_layout(); save(fig, 'ex_cdk2_spr')

# ---- Protimosina α + histona H1: smFRET (a, b, c) ----
fig = plt.figure(figsize=(10.5, 6.2))
gs = fig.add_gridspec(2, 2, width_ratios=[1, 1.35], height_ratios=[1, 1])
a = fig.add_subplot(gs[:, 0]); E = np.linspace(0, 1, 300)
fr = [0.0, 0.08, 0.25, 0.6, 0.9, 1.0]
for k, f in enumerate(fr):
    off = 1.25 * (len(fr) - 1 - k)
    y1 = (1 - f) * g(E, 0.38, 0.07); y2 = f * g(E, 0.63, 0.065)
    a.fill_between(E, off, off + y1, color='#ff3b30', alpha=0.85, lw=0)
    a.fill_between(E, off, off + y2, color='#7d3c98', alpha=0.8, lw=0)
    a.plot(E, off + y1 + y2, color='k', lw=0.6)
a.annotate('', xy=(1.02, 0.3), xytext=(1.02, 6.6), xycoords=('axes fraction', 'data'), arrowprops=dict(arrowstyle='->', lw=1.4))
a.text(1.05, 3.4, '[H1] creciente', rotation=-90, transform=a.get_yaxis_transform(), va='center', fontsize=9)
a.set_yticks([]); a.set_xlabel('eficiencia FRET'); a.set_ylabel('nº de moléculas (normalizado)'); a.set_title('a', loc='left', fontweight='bold'); clean(a)
a.text(0.3, 7.5, 'rojo: solo ProTα\n(sin H1)', color='#d0302a', fontsize=8.5, ha='center')
a.text(0.75, 7.5, 'morado: ProTα\nunida a H1', color='#7d3c98', fontsize=8.5, ha='center'); a.set_ylim(0, 8.4)
b = fig.add_subplot(gs[0, 1]); x = np.logspace(0, 7.3, 300)
for kd, n, c, lab in [(4, 3.0, '#7d3c98', 'curva 1'), (18, 2.4, '#1f4fd1', 'curva 2'), (2e4, 1, '#22a03a', 'curva 3'), (3e5, 1, '#8b1a2a', 'curva 4')]:
    y = x ** n / (kd ** n + x ** n); b.plot(x, y, color=c, lw=1.8, label=lab)
    xs = np.logspace(np.log10(kd) - 1.2, np.log10(kd) + 1.2, 7)
    b.plot(xs, xs ** n / (kd ** n + xs ** n) + rng.normal(0, 0.02, 7), 'o', color=c, ms=4)
b.set_xscale('log'); b.set_xlabel('[H1] (pM)'); b.set_ylabel('fracción unida'); b.set_title('b', loc='left', fontweight='bold')
b.legend(frameon=False, fontsize=8, loc='lower right', title='construcciones distintas', title_fontsize=8); clean(b)
c = fig.add_subplot(gs[1, 1]); IS = np.array([70, 120, 172, 235, 300, 342]); kd = np.array([2.2, 7.5, 22, 60, 115, 330])
c.plot(IS, kd, 'o', color='#8b1a2a', ms=6); xx = np.linspace(0, 360, 50); c.plot(xx, 10 ** (0.0 + xx * 0.0072), color='#8b1a2a', lw=1.2)
c.set_yscale('log'); c.set_ylim(0.8, 1000); c.set_xlabel('fuerza iónica (mM)'); c.set_ylabel('Kd (pM)'); c.set_title('c', loc='left', fontweight='bold'); clean(c)
fig.tight_layout(); save(fig, 'ex_prot_fret')

# ---- Protimosina α: CD a 222 nm frente al pH, con espectros en el recuadro ----
fig, ax = plt.subplots(figsize=(6.4, 4.2))
pH = np.linspace(2, 9, 200); f = 1 / (1 + np.exp((pH - 4.4) / 0.38))
th = -1.1 - 3.9 * f
pts = np.linspace(2.1, 8.8, 40)
ax.plot(pH, th, color='k', lw=1.4)
ax.plot(pts, -1.1 - 3.9 / (1 + np.exp((pts - 4.4) / 0.38)) + rng.normal(0, 0.07, 40), 'o', mfc='white', color='k', ms=4.5)
ax.set_xlabel('pH'); ax.set_ylabel('[θ]$_{222}$ × 10⁻³ (deg cm² dmol⁻¹)'); ax.set_ylim(-5.6, -0.3); clean(ax)
ins = ax.inset_axes([0.5, 0.12, 0.46, 0.55])
wl = np.linspace(190, 250, 300)
neu = -9.5 * g(wl, 199, 6) + 0.3 * g(wl, 220, 8)
aci = -6.5 * g(wl, 201, 6.5) - 3.2 * (1 / (1 + np.exp(-(wl - 208) / 3))) * (1 / (1 + np.exp((wl - 232) / 4)))
ins.plot(wl, neu, color='#999999', lw=1.6, label='1 · pH neutro'); ins.plot(wl, aci, color='k', lw=1.6, label='2 · pH ácido')
ins.axhline(0, color='#bbbbbb', lw=0.6); ins.set_xlabel('λ (nm)', fontsize=8); ins.set_ylabel('[θ] × 10⁻³', fontsize=8)
ins.tick_params(labelsize=7); ins.legend(frameon=False, fontsize=7, loc='lower right')
fig.tight_layout(); save(fig, 'ex_prot_cd')
print('ok')
