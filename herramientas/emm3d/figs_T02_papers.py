"""Gráficas de PAPERS REALES redibujadas para los ejercicios propuestos del Tema 2.
Los números salen del texto, de las tablas o de los pies de figura de cada paper (se cita en el pie).
Lo que no está escrito en el paper (formas de pico, volúmenes de elución) se dibuja aproximado y se avisa.
Uso: python3 figs_T02_papers.py OUTDIR
"""
import os, sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
OUT = (sys.argv[1] if len(sys.argv) > 1 else 'out_T02p') + '/'; os.makedirs(OUT, exist_ok=True)
RED, BLU, GRN, ORA, PUR, GR, TUR = '#e8202a', '#1f3fd1', '#1a8a3a', '#f2a541', '#8e44ad', '#666666', '#18b4c8'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10})


def g(x, m, s, a=1):
    return a * np.exp(-0.5 * ((x - m) / s) ** 2)


def sty(ax):
    for s in ['top', 'right']:
        ax.spines[s].set_visible(False)


def save(fig, n):
    fig.savefig(OUT + n + '.png', dpi=150, bbox_inches='tight', facecolor='white'); plt.close(fig)


# ---------- PA1. Márquez et al. 2021 FEBS Open Bio: MALDI-TOF de citocromo c y mutantes (Fig. 3A)
fig, ax = plt.subplots(figsize=(8.2, 4.6))
x = np.linspace(11900, 12700, 3000)
sp = [('WT', 12235, 'k'), ('K8Q', 12235, BLU), ('K53Q', 12235, TUR), ('K8A', 12179, RED), ('K53A', 12179, ORA)]
for i, (n, m, c) in enumerate(sp):
    y = g(x, m, 14, 1) + g(x, m + 265, 16, 0.18) + 0.01
    ax.plot(x, y + i * 1.15, color=c, lw=1.5)
    ax.text(12690, i * 1.15 + 0.15, n, color=c, fontweight='bold', ha='right')
    ax.text(m, i * 1.15 + 1.04, f'{m:,}'.replace(',', ' '), ha='center', fontsize=8.5, color=c)
ax.annotate('pico ≈ 12 500 (aducto,\nbase de Schiff)', xy=(12500, 0.22), xytext=(12520, 0.75), fontsize=8.5, color=GR,
            arrowprops=dict(arrowstyle='->', color=GR))
ax.set_xlabel('m/z'); ax.set_ylabel('Intensidad (u.a.), desplazada'); ax.set_yticks([]); sty(ax)
ax.set_title('MALDI-TOF de citocromo c humano y mutantes acetil-miméticos', fontsize=10.5)
save(fig, 'pa_maldi_cc')

# ---------- PA1b. Tripsina: dónde corta y qué péptidos salen (Fig. S1B)
fig, ax = plt.subplots(figsize=(9.6, 3.1)); ax.axis('off'); ax.set_xlim(0, 30); ax.set_ylim(0, 6.4)
def seq(y, s, cuts, hl, label):
    ax.text(0, y, label, fontsize=10, fontweight='bold', va='center')
    x0 = 4.2
    for i, a in enumerate(s):
        c = '#ffd6d6' if i in hl else 'white'
        ax.add_patch(plt.Rectangle((x0 + i * 0.95, y - 0.35), 0.9, 0.7, fc=c, ec='#999', lw=0.8))
        ax.text(x0 + i * 0.95 + 0.45, y, a, ha='center', va='center', fontsize=9.5, fontweight='bold')
        if i in cuts:
            ax.plot([x0 + i * 0.95 + 0.925] * 2, [y - 0.6, y + 0.6], color=RED, lw=2)
s = 'GDVEKGKKIFIMK'
seq(5.3, s, [4, 6, 7, 12], [7], 'WT (1–13)')
seq(3.6, s[:7] + 'A' + s[8:], [4, 6, 12], [7], 'K8A')
seq(1.9, s[:7] + 'Q' + s[8:], [4, 6, 12], [7], 'K8Q')
ax.text(17.3, 5.3, 'corta tras K8 → IFIMK', fontsize=9, va='center')
ax.text(17.3, 3.6, 'no corta tras A8 → AIFIMK = 722 Da', fontsize=9, va='center', color=RED)
ax.text(17.3, 1.9, 'no corta tras Q8 → QIFIMK = 779 Da', fontsize=9, va='center', color=BLU)
ax.text(4.2, 0.6, '| = sitio de corte de la tripsina (después de K o R)   ·   en rosa, la posición 8', fontsize=8.5, color=GR)
save(fig, 'pa_tripsina')

# ---------- PA2. Irvine et al. 2014 PLoS ONE: ESI-MS deconvolucionada de BPTI (Tabla 1)
data = {'BPTI silvestre (6 Cys)': [('reducida', 6649.3), ('reducida + IAM', 6991.5), ('replegada', 6643.0), ('replegada + IAM', 6641.9)],
        'C38S/C55S (4 Cys)': [('reducida', 6616.4), ('reducida + IAM', 6844.9), ('replegada', 6613.1), ('replegada + IAM', 6611.8)]}
fig, axs = plt.subplots(1, 2, figsize=(10, 4.2), sharey=True)
cols = [GR, ORA, BLU, PUR]
for ax, (k, v) in zip(axs, data.items()):
    x = np.linspace(6560, 7060, 4000)
    for i, (n, m) in enumerate(v):
        ax.plot(x, g(x, m, 2.2) * 0.9 + i * 1.1, color=cols[i], lw=1.6)
        ax.text(m + 8, i * 1.1 + 0.55, f'{n}\n{m:.1f} Da', fontsize=8.3, color=cols[i])
    ax.set_title(k, fontsize=10.5); ax.set_xlabel('masa deconvolucionada (Da)'); ax.set_yticks([]); sty(ax)
axs[0].set_ylabel('intensidad (u.a.), desplazada')
fig.suptitle('IAM = iodoacetamida en urea 8 M (marca cada –SH libre)', fontsize=9, color=GR, y=0.0)
save(fig, 'pa_bpti_esi')

# ---------- PA3. Giménez-Mascarell et al. 2019 IJMS: SEC-MALS de CNNM4 (Fig. 4B)
fig, axs = plt.subplots(1, 2, figsize=(10.4, 4.4))
def panel(ax, mono, wt, mut, title, v0):
    v = np.linspace(v0 - 2.2, v0 + 2.2, 600)
    for (lo, hi), c, lab, d in [(wt, '#333333', 'silvestre', 0.0), (mut, ORA, 'F631A', 0.18)]:
        for conc, mw, ls, sh, amp in [(1, lo, ':', 0.25 + d, 0.35), (10, hi, '-', -0.25 + d * 1.6, 1.0)]:
            ax.plot(v, g(v, v0 + sh, 0.45, amp), color=c, ls=ls, lw=1.4)
            vv = np.linspace(v0 + sh - 0.45, v0 + sh + 0.45, 30)
            ax2.plot(vv, (mw + (mw - mono) * 0.08 * (v0 + sh - vv) / 0.45) / 1000, color=c, ls=ls, lw=3)
    ax2.axhline(mono / 1000, color=GR, lw=0.8, ls='--'); ax2.text(v0 + 2.1, mono / 1000 * 1.03, 'M monómero', fontsize=8, ha='right', va='bottom', color=GR)
    ax2.axhline(2 * mono / 1000, color=GR, lw=0.8, ls='--'); ax2.text(v0 + 2.1, 2 * mono / 1000 * 1.015, 'M dímero', fontsize=8, ha='right', va='bottom', color=GR)
    ax.set_title(title, fontsize=10); ax.set_xlabel('volumen de elución (mL, aprox.)'); ax.set_ylabel('señal RI (normalizada)')
    ax2.set_ylabel('M (kDa) medida por MALS'); ax2.set_ylim(0, 2.25 * mono / 1000)
for ax, a in zip(axs, [(20936.78, (24740, 33920), (21730, 26440), 'CNNM4 cNMP (monómero 20,9 kDa)', 15.6),
                       (47861.17, (51120, 63610), (49230, 60920), 'CNNM4 BAT-cNMP-Ctail (monómero 47,9 kDa)', 13.8)]):
    ax2 = ax.twinx(); panel(ax, *a); ax.set_ylim(0, 1.15)
axs[0].plot([], [], color='#555555', label='silvestre'); axs[0].plot([], [], color=ORA, label='F631A')
axs[0].plot([], [], color='k', ls=':', label='1 mg/mL'); axs[0].plot([], [], color='k', ls='-', label='10 mg/mL')
axs[0].legend(fontsize=8, loc='upper left', frameon=False)
fig.tight_layout(); save(fig, 'pa_secmals')

# ---------- PA4. Nadler et al. 2017 J Proteome Res: ESI frente a MALDI (diapositiva T2 p. 7)
fig, axs = plt.subplots(1, 2, figsize=(10, 3.8))
ax = axs[0]
ax.bar(['ESI', 'MALDI'], [42, 19], color=[BLU, RED], width=0.55)
for i, v in enumerate([42, 19]):
    ax.text(i, v + 1, f'{v} %', ha='center', fontweight='bold')
ax.set_ylabel('% de los péptidos detectados'); ax.set_ylim(0, 50); sty(ax); ax.set_title('Péptidos de un proteoma detectados', fontsize=10)
ax = axs[1]; ax.axis('off'); ax.set_xlim(0, 10); ax.set_ylim(0, 10)
rows = [('Péptidos que acaban en Arg (C-term +)', 'MALDI'), ('Péptidos con Trp y aromáticos', 'MALDI'), ('Péptidos con pI bajo', 'MALDI'),
        ('Péptidos con His', 'MALDI'), ('Péptidos con Met oxidada (+16 Da)', 'ESI'), ('Hidrofobicidad (GRAVY)', 'casi igual')]
ax.text(0, 9.6, 'Qué favorece a cada fuente (resumen de sus figuras)', fontweight='bold')
for i, (t, w) in enumerate(rows):
    y = 8.4 - i * 1.4
    ax.text(0, y, t, fontsize=9.5, va='center')
    ax.text(9.9, y, w, ha='right', fontsize=9.5, va='center', fontweight='bold', color=BLU if w == 'ESI' else RED if w == 'MALDI' else GR)
save(fig, 'pa_nadler')

# ---------- PA5. Howlett et al. 2006 Curr Opin Chem Biol: AUC (velocidad, equilibrio, c(s))
fig, axs = plt.subplots(2, 2, figsize=(10, 7.2))
r = np.linspace(6.2, 7.2, 400)
ax = axs[0, 0]
for i, t in enumerate(np.linspace(0, 1, 9)):
    rb = 6.3 + 0.8 * t
    ax.plot(r, 1 / (1 + np.exp(-(r - rb) / 0.025)) * (1 - 0.15 * t), color=plt.cm.Reds(0.35 + 0.07 * i), lw=1.3)
ax.set_title('(a) Velocidad de sedimentación', fontsize=10); ax.set_xlabel('radio (cm)'); ax.set_ylabel('A₂₈₀'); sty(ax)
ax.annotate('el frente avanza\ncon el tiempo', xy=(6.95, 0.5), xytext=(6.25, 0.95), fontsize=8.5, arrowprops=dict(arrowstyle='->'))
ax = axs[0, 1]
for M, c, lab in [(1, BLU, 'M pequeña'), (2.2, RED, 'M grande')]:
    y = np.exp(M * 2.4 * (r ** 2 - 7.2 ** 2) / 2) * 1.0
    ax.plot(r, y / y.max() * 1.0, color=c, lw=2, label=lab)
ax.set_title('(b) Equilibrio de sedimentación', fontsize=10); ax.set_xlabel('radio (cm)'); ax.set_ylabel('A₂₈₀'); ax.legend(frameon=False, fontsize=8.5); sty(ax)
s = np.linspace(0, 12, 600)
ax = axs[1, 0]
ax.plot(s, g(s, 4.3, 0.25, 0.9) + g(s, 6.9, 0.3, 0.55), color=BLU, lw=2, label='irreversible (2 especies)')
ax.plot(s, g(s, 4.4, 0.5, 0.35) + g(s, 6.4, 0.9, 0.45), color=RED, lw=2, label='reversible (equilibrio rápido)')
ax.set_title('(c) Distribución c(s): monómero ⇄ dímero', fontsize=10); ax.set_xlabel('coeficiente de sedimentación (S)'); ax.set_ylabel('c(s)')
ax.legend(frameon=False, fontsize=8.5); sty(ax)
ax = axs[1, 1]
lb = np.linspace(-3, 3, 200); ax.plot(lb, 50 + 50 / (1 + np.exp(-(lb - 0.2) * 1.6)), color='k', lw=2)
for xx, c in [(-2, GRN), (0.2, 'k'), (2.2, RED)]:
    ax.plot(xx, 50 + 50 / (1 + np.exp(-(xx - 0.2) * 1.6)), 'o', color=c, ms=8)
ax.axhline(50, ls='--', color=GR, lw=0.8); ax.axhline(100, ls='--', color=GR, lw=0.8)
ax.text(3, 52, 'M(A*)', fontsize=8.5, color=GR, ha='right'); ax.text(-3, 96, 'M(A*B)', fontsize=8.5, color=GR)
ax.set_title('(d) Equilibrio A* + B ⇄ A*B: masa media de A*', fontsize=10); ax.set_xlabel('log ([B] / K_D)'); ax.set_ylabel('M media (kDa)'); sty(ax)
fig.tight_layout(); save(fig, 'pa_auc')
print('ok')
