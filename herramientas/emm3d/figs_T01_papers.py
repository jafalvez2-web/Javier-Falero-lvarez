"""Gráficas de papers del Tema 1 que salen en los apuntes de compañeros (GRAFICAS_ANALIZADAS, Tema 1, figs. 1-16),
redibujadas en digital para los ejercicios tipo F. Valores aproximados leídos de las figuras salvo cuando se citan tablas.
Uso: python3 figs_T01_papers.py OUTDIR
"""
import os, sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
OUT = (sys.argv[1] if len(sys.argv) > 1 else 'out_T01p') + '/'; os.makedirs(OUT, exist_ok=True)
RED, BLU, GRN, ORA, PUR, GR, TUR = '#e8202a', '#1f3fd1', '#1a8a3a', '#f2a541', '#8e44ad', '#666666', '#18b4c8'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10})


def sty(ax):
    for s in ['top', 'right']:
        ax.spines[s].set_visible(False)


def save(fig, n):
    fig.savefig(OUT + n + '.png', dpi=150, bbox_inches='tight', facecolor='white'); plt.close(fig)


# ---------- F1. Cisteína: enterramiento, carga parcial (Marino y Gladyshev 2010) y pKa del tiol (ε240)
fig, axs = plt.subplots(1, 3, figsize=(13, 3.9))
at = ['N', 'C', 'Cα', 'Cβ', 'γ', 'δ', 'ε']
bur = {'Cys': ([70, 77, 63, 66, 62], ORA), 'Met': ([66, 70, 58, 60, 57, 56, 53], PUR), 'Ala': ([60, 66, 55, 57], GRN),
       'Thr': ([58, 64, 52, 49, 36], TUR), 'Ser': ([55, 60, 40, 44, 30], BLU)}
ax = axs[0]
for k, (v, c) in bur.items():
    ax.plot(range(len(v)), v, 'o-', color=c, label=k, ms=5)
ax.set_xticks(range(7)); ax.set_xticklabels(at); ax.set_ylim(0, 100); ax.set_ylabel('% enterrado'); ax.legend(fontsize=8, frameon=False, ncol=2)
ax.set_title('(A) Enterramiento de cada átomo', fontsize=10); sty(ax)
ax = axs[1]
at2 = ['N', 'C', 'O', 'Cα', 'Cβ', 'Xγ']
q = {'Cys': ([-0.5, 0.6, -0.55, 0.05, 0.1, -0.35], ORA), 'Ser': ([-0.5, 0.6, -0.55, 0.05, 0.15, -0.45], BLU), 'Ala': ([-0.5, 0.6, -0.55, 0.05, -0.18, None], GRN)}
for k, (v, c) in q.items():
    xs = [i for i, y in enumerate(v) if y is not None]; ax.plot(xs, [v[i] for i in xs], 'o-', color=c, label=k, ms=5)
ax.axhline(0, color=GR, lw=0.6); ax.set_xticks(range(6)); ax.set_xticklabels(at2); ax.set_ylabel('carga parcial'); ax.legend(fontsize=8, frameon=False)
ax.set_title('(B) Carga parcial de cada átomo', fontsize=10); sty(ax)
ax = axs[2]
ph = np.linspace(4, 10, 300)
for pka, c, ls in [(6, 'k', '-'), (7.5, GR, ':'), (8.5, GR, '--')]:
    ax.plot(ph, 25 + 9.5 / (1 + 10 ** (pka - ph)), color=c, ls=ls, lw=2, label=f'pKa = {pka}')
ax.axvline(7.0, color=RED, lw=0.8); ax.text(7.05, 25.3, 'pH 7', color=RED, fontsize=8.5)
ax.set_xlabel('pH'); ax.set_ylabel('ε₂₄₀ (mM⁻¹ cm⁻¹)'); ax.legend(fontsize=8, frameon=False, loc='lower right')
ax.set_title('(C) Absorbancia del tiolato R–S⁻ a 240 nm', fontsize=10); sty(ax)
fig.tight_layout(); save(fig, 'pf_cys')

# ---------- F2. Wimley y White (1996): escala de interfase y comparación con octanol
WW_if = {'W': 1.85, 'F': 1.13, 'Y': 0.94, 'L': 0.56, 'I': 0.31, 'C': 0.24, 'M': 0.23, 'G': -0.01, 'V': -0.07, 'S': -0.13, 'T': -0.14,
         'A': -0.17, 'H⁰': -0.17, 'N': -0.42, 'P': -0.45, 'Q': -0.58, 'R⁺': -0.81, 'H⁺': -0.96, 'K⁺': -0.99, 'D⁻': -1.23, 'E⁻': -2.02}
WW_oct = {'W': 2.09, 'F': 1.71, 'Y': 0.71, 'L': 1.25, 'I': 1.12, 'C': 0.02, 'M': 0.67, 'G': -1.15, 'V': 0.46, 'S': -0.46, 'T': -0.25,
          'A': -0.50, 'H⁰': -0.11, 'N': -0.85, 'P': -0.14, 'Q': -0.77, 'R⁺': -1.81, 'H⁺': -2.33, 'K⁺': -2.80, 'D⁻': -3.64, 'E⁻': -3.63}
fig, axs = plt.subplots(1, 3, figsize=(13.5, 4.0), gridspec_kw={'width_ratios': [0.9, 1.5, 1.0]})
ax = axs[0]
m = np.arange(1, 7); y = 1.95 + 0.56 * (m + 1) + np.array([0.05, -0.1, 0.08, 0.15, -0.05, 0.1])
ax.plot(m + 1, y, 's', color='k'); xx = np.linspace(1.5, 7.5, 10); ax.plot(xx, 1.95 + 0.56 * xx, color=GR)
ax.text(2, 6.2, 'AcWL$_m$: Ac–Trp–Leu$_m$\npendiente ≈ +0,56 kcal/mol por Leu', fontsize=8.5)
ax.set_xlabel('longitud del péptido (m + 1)'); ax.set_ylabel('ΔG bicapa → agua (kcal/mol)'); ax.set_ylim(2, 7); sty(ax)
ax.set_title('(A) Cada Leu suma lo mismo', fontsize=10)
ax = axs[1]
ks = sorted(WW_if, key=lambda k: WW_if[k])
ax.bar(range(len(ks)), [WW_if[k] for k in ks], color=[RED if k[-1] in '⁺⁻' else ORA if k in 'WFY' else GR for k in ks])
ax.set_xticks(range(len(ks))); ax.set_xticklabels(ks, fontsize=8.5); ax.axhline(0, color='k', lw=0.6)
ax.set_ylabel('ΔG bicapa → agua (kcal/mol)'); ax.set_title('(B) Escala de interfase de Wimley–White', fontsize=10); sty(ax)
ax.text(0.2, 1.2, 'cargados', color=RED, fontsize=9); ax.text(len(ks) - 4.6, 1.75, 'aromáticos', color=ORA, fontsize=9)
ax = axs[2]
for k in WW_if:
    c = RED if k[-1] in '⁺⁻' else ORA if k in 'WFY' else GR
    ax.plot(WW_oct[k], WW_if[k], 'o', color=c, ms=5); ax.text(WW_oct[k] + 0.06, WW_if[k] + 0.05, k, fontsize=7.5, color=c)
xx = np.linspace(-4, 2.3, 10); ax.plot(xx, 0.5 * xx, color=GR, lw=1, ls='--')
ax.plot(-1.15, -0.12, 'k^', ms=7); ax.text(-1.05, -0.45, 'enlace peptídico', fontsize=7.5)
ax.set_xlabel('ΔG octanol → agua (kcal/mol)'); ax.set_ylabel('ΔG interfase → agua'); ax.set_title('(C) Interfase frente a octanol', fontsize=10); sty(ax)
fig.tight_layout(); save(fig, 'pf_ww')

# ---------- F3. Kleiger et al. 2002: GXXXG y AXXXA
fig, axs = plt.subplots(1, 3, figsize=(13.5, 3.9))
ax = axs[0]
n = np.arange(0, 7)
gly = [-10, -18, -5, 41, -12, 12, 22]; ala = [-10, -2, -5, 30, -15, -2, -2]
ax.plot(n, gly, 'o-', color=GR, lw=2, label='Z = Gly'); ax.plot(n, ala, 's-', color='k', lw=2, label='Z = Ala')
ax.set_xticks(n); ax.set_xticklabels([f'ZX{i}Z'.replace('X0', 'Z').replace('ZZZ', 'ZZ') if i == 0 else f'ZX$_{i}$Z' for i in n], fontsize=8)
ax.axhline(0, color=GR, lw=0.6); ax.set_ylabel('% de enriquecimiento\n(observado frente a esperado)'); ax.legend(frameon=False, fontsize=8.5)
ax.set_title('(A) ¿Cuántos residuos entre las dos Z?', fontsize=10); sty(ax)
ax = axs[1]
d = np.linspace(4, 14, 300)
ax.fill_between(d, np.exp(-0.5 * ((d - 9.6) / 1.3) ** 2), color='#cccccc', label='otras parejas de hélices')
ax.plot(d, 0.95 * np.exp(-0.5 * ((d - 7.6) / 0.8) ** 2), color='k', lw=2, label='con GXXXG')
ax.plot(d, 0.9 * np.exp(-0.5 * ((d - 9.3) / 1.3) ** 2), color=ORA, lw=2, ls='--', label='con AXXXA')
ax.set_xlabel('distancia entre los ejes de las hélices (Å, aprox.)'); ax.set_ylabel('frecuencia'); ax.legend(frameon=False, fontsize=8)
ax.set_title('(B) Lo juntas que quedan las hélices', fontsize=10); sty(ax)
ax = axs[2]
rng = np.random.default_rng(3)
t = 0.55 + rng.normal(0, 0.08, 9); me = 0.33 + rng.normal(0, 0.08, 9)
ax.bar(range(9), t, color=RED, label='termófilos'); ax.bar(range(10, 19), me, color=BLU, label='mesófilos')
ax.axhline(np.mean(np.r_[t, me]), ls='--', color=GR, lw=0.8)
ax.set_xticks([]); ax.set_xlabel('genomas'); ax.set_ylabel('enriquecimiento de AXXXA'); ax.legend(frameon=False, fontsize=8.5)
ax.set_title('(C) AXXXA por organismo (esquema)', fontsize=10); sty(ax)
fig.tight_layout(); save(fig, 'pf_gxxxg')

# ---------- F4. Vectores de aminoácidos (esquema de cómo se construyen)
kd = {'I': 4.5, 'V': 4.2, 'L': 3.8, 'F': 2.8, 'C': 2.5, 'M': 1.9, 'A': 1.8, 'G': -0.4, 'T': -0.7, 'S': -0.8, 'W': -0.9, 'Y': -1.3, 'P': -1.6,
      'H': -3.2, 'E': -3.5, 'Q': -3.5, 'D': -3.5, 'N': -3.5, 'K': -3.9, 'R': -4.5}
vol = {'G': 60, 'A': 89, 'S': 89, 'C': 109, 'D': 111, 'P': 113, 'N': 114, 'T': 116, 'E': 138, 'V': 140, 'Q': 144, 'H': 153, 'M': 163,
       'I': 167, 'L': 167, 'K': 169, 'R': 174, 'F': 190, 'Y': 194, 'W': 228}
fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
ax = axs[0]
for k in kd:
    ax.annotate('', xy=(kd[k], vol[k]), xytext=(0, 0), arrowprops=dict(arrowstyle='->', color=ORA if kd[k] > 0 else BLU, lw=1))
    ax.text(kd[k], vol[k] + 4, k, fontsize=8, ha='center')
ax.set_xlim(-5.2, 5.2); ax.set_ylim(0, 245); ax.axvline(0, color=GR, lw=0.6); ax.set_xlabel('hidropatía (Kyte–Doolittle)'); ax.set_ylabel('volumen (Å³)'); ax.set_title('(A) Cada aminoácido = un vector', fontsize=10); sty(ax)
ax = axs[1]
seqs = 'MKTAYIAKQRQISFVKSHFSRQ'
cx = np.cumsum([kd[a] for a in seqs]); ax.plot(range(1, len(seqs) + 1), cx, 'o-', color='k', ms=4)
ax.set_xlabel('posición en la secuencia'); ax.set_ylabel('suma acumulada de la propiedad'); ax.set_title('(B) Recorrido a lo largo de la secuencia', fontsize=10); sty(ax)
fig.tight_layout(); save(fig, 'pf_vect')

# ---------- F5. Oligoglicina: energía frente a torsión y dinámica molecular (Liu, Ponder y Marshall 2014)
fig, axs = plt.subplots(1, 2, figsize=(11, 3.9))
ax = axs[0]
a = np.linspace(0, 180, 300)
ax.plot(a, 2.2 + 2.0 * np.cos(np.radians(a * 2)) + 1.2 * np.cos(np.radians(a)), color=BLU, lw=2, label='torsión 1')
ax.plot(a, 3 + 2.5 * np.sin(np.radians(a * 2 + 60)), color='#8a9a2a', lw=2, label='torsión 2')
ax.plot(a, 2 + 0.6 * np.cos(np.radians(a * 3)), color=GR, lw=1.5, ls=':', label='torsión 3')
ax.set_xlabel('ángulo de torsión (°)'); ax.set_ylabel('energía conformacional\nrelativa (kcal/mol)'); ax.legend(frameon=False, fontsize=8)
ax.set_title('(A) Perfiles de energía (esquema)', fontsize=10); sty(ax)
ax = axs[1]
tt = np.linspace(0, 100, 400); rng = np.random.default_rng(5)
ax.plot(tt, np.clip(80 * np.exp(-tt / 6) + rng.normal(0, 3, 400), 0, 100), color=BLU, lw=1, label='oligoGly: hélice α')
ax.plot(tt, np.clip(55 * (1 - np.exp(-tt / 10)) + rng.normal(0, 5, 400), 0, 100), color='#3a9a2a', lw=1, label='oligoGly: hélice 3₁ (PGII)')
ax.plot(tt, np.clip(18 + rng.normal(0, 6, 400), 0, 100), color='#c9b400', lw=1, label='oligo-β-Ala: varias formas')
ax.set_xlabel('tiempo de simulación (ns, esquema)'); ax.set_ylabel('% del tiempo con esa hélice'); ax.legend(frameon=False, fontsize=8)
ax.set_title('(B) Dinámica molecular de dodecámeros', fontsize=10); sty(ax)
fig.tight_layout(); save(fig, 'pf_polygly')

# ---------- F6. Vimentina: fuerza frente a deformación y transición α → β (Qin, Kreplak y Buehler 2009)
fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.0))
ax = axs[0]
e = np.linspace(0, 1.25, 400)
f = np.where(e < 0.15, 2000 * e, np.where(e < 0.75, 300 + 150 * (e - 0.15), 390 + 1500 * (e - 0.75) ** 2))
ax.plot(e, f, color=RED, lw=2)
for x0, x1, c, lab in [(0, 0.15, '#cfe8ff', 'I'), (0.15, 0.75, '#d8f3dc', 'II'), (0.75, 1.25, '#fff1b8', 'III')]:
    ax.axvspan(x0, x1, color=c, alpha=0.7); ax.text((x0 + x1) / 2, 720, lab, ha='center', fontweight='bold')
ax.set_xlabel('deformación (strain)'); ax.set_ylabel('fuerza (pN)'); ax.set_ylim(0, 800); ax.set_title('(A) Dímero: estirar la superhélice', fontsize=10); sty(ax)
ax = axs[1]
ax.plot(e, 500 * np.exp(-e / 0.35) + 60, color=PUR, lw=2, label='residuos en hélice α')
ax.plot(e, 330 * (1 - np.exp(-np.clip(e - 0.2, 0, None) / 0.35)), color=ORA, lw=2, label='residuos en lámina β')
ax.set_xlabel('deformación (strain)'); ax.set_ylabel('nº de residuos'); ax.legend(frameon=False, fontsize=8.5)
ax.set_title('(B) Al estirar, la hélice α pasa a lámina β', fontsize=10); sty(ax)
fig.tight_layout(); save(fig, 'pf_vim')
print('ok')
