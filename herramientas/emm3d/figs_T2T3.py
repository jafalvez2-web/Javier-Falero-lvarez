"""Gráficas redibujadas de papers reales para los Temas 2 y 3 de EMM.
Uso: python3 figs_T2T3.py OUTDIR
Todo lo que no es un número del paper se marca como esquema en el pie de figura del PDF."""
import os, sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
OUT = (sys.argv[1] if len(sys.argv) > 1 else 'out_T23') + '/'; os.makedirs(OUT, exist_ok=True)
RED, BLU, GR, ORA, GRN = '#e8202a', '#1f6fd1', '#666666', '#f2a541', '#18a07a'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10})
def sty(ax):
    for s in ['top', 'right']: ax.spines[s].set_visible(False)
def save(fig, n):
    fig.savefig(OUT + n + '.png', dpi=150, bbox_inches='tight', facecolor='white'); plt.close(fig)
def g(x, c, w, h=1.0): return h * np.exp(-0.5 * ((x - c) / w) ** 2)

# ======================= TEMA 2 =======================
# Nadler et al. 2017 J Proteome Res 16:1207. Valores leídos a ojo de sus figuras 2a y 3b-d.
aa = list('ACDEFGHIKLMNPQRSTVWY')
esi = [1.12, .55, 1.25, 1.15, .97, 1.0, .60, 1.12, 1.25, 1.0, .60, .97, .92, .95, .93, .82, .97, 1.15, .65, 1.05]
mal = [1.08, .60, 1.08, 1.18, 1.12, 1.0, .95, 1.05, .85, .90, .30, 1.02, .88, 1.18, 1.55, .80, .92, 1.10, .65, 1.35]
star = set('DFHKMQRY')
fig, axs = plt.subplots(2, 2, figsize=(12, 7.6))
ax = axs[0, 0]; x = np.arange(20)
ax.plot(x, esi, 'o-', color=BLU, label='ESI'); ax.plot(x, mal, 'o-', color=ORA, label='MALDI')
ax.set_yscale('log', base=2); ax.set_yticks([.25, .5, 1, 2]); ax.set_yticklabels(['0.25', '0.5', '1', '2'])
ax.axhline(1, ls=':', color=GR); ax.set_xticks(x); ax.set_xticklabels(aa)
for i, a in enumerate(aa):
    if a in star: ax.text(i, 2.0, '*', ha='center', fontsize=14)
ax.set_ylim(.22, 2.6); ax.set_ylabel('nivel de identificación\nrespecto a la base de datos')
ax.set_title('(A) Cada aminoácido: ¿qué fuente lo ve mejor?'); ax.legend(loc='lower right', frameon=False, ncol=2)
for a, xx, yy, t in [('R', 14, 1.55, 'Arg: MALDI'), ('M', 10, .30, 'Met: MALDI\nla pierde'), ('H', 6, .60, 'His: ESI\nla pierde'), ('K', 8, 1.25, 'Lys: ESI')]:
    ax.annotate(t, (xx, yy), (xx + (1.6 if a != 'M' else 1.2), yy * (1.35 if a in 'RK' else 0.82)), fontsize=8.5, arrowprops=dict(arrowstyle='->', lw=.7))
sty(ax)
ax = axs[0, 1]; pI = np.arange(3, 14)
for v, c, l in [([0, 37.5, 17, 26, 3.5, 3.5, 7.5, 2.5, 0, 0, 0], BLU, 'solo ESI'), ([0, 31.5, 18.5, 25.5, 5.5, 4, 8.5, 5, .5, 0, 0], GRN, 'ESI y MALDI'),
                ([0, 15, 15.5, 20.5, 11.5, 5, 15.5, 12.5, 2.5, .5, 0], ORA, 'solo MALDI')]:
    ax.plot(pI, v, 'o-', color=c, label=l)
ax.axvspan(8.5, 11.5, color=ORA, alpha=.12); ax.text(10, 33, 'péptidos básicos:\nmás en «solo MALDI»', ha='center', fontsize=8.5, color='#a86400')
ax.set_xlabel('punto isoeléctrico del péptido'); ax.set_ylabel('frecuencia (%)'); ax.set_title('(B) Punto isoeléctrico'); ax.legend(frameon=False); sty(ax)
ax = axs[1, 0]; z = np.arange(0, 9)
for v, c, l in [([0, 1, 67, 24, 4.5, .5, 0, 0, 0], BLU, 'solo ESI'), ([0, 1, 64, 29, 5.5, .5, 0, 0, 0], GRN, 'ESI y MALDI'), ([0, .5, 39, 43, 15, 1.5, 0, 0, 0], ORA, 'solo MALDI')]:
    ax.plot(z, v, 'o-', color=c, label=l)
ax.set_xlabel('carga neta del péptido a pH 1 (= nº de grupos básicos + N-terminal)'); ax.set_ylabel('frecuencia (%)'); ax.set_title('(C) Carga neta a pH 1'); ax.legend(frameon=False); sty(ax)
ax = axs[1, 1]; gv = np.linspace(-3.6, 2.8, 300)
ax.plot(gv, g(gv, -.3, .62, 11.3), color=BLU, label='solo ESI'); ax.plot(gv, g(gv, -.32, .62, 11.0), color=GRN, label='ESI y MALDI')
ax.plot(gv, g(gv, -.65, .68, 9.6), color=ORA, label='solo MALDI')
ax.annotate('', (-.65, 10.2), (-.3, 10.2), arrowprops=dict(arrowstyle='->', color='#a86400'))
ax.text(-2.9, 8.5, 'MALDI ve algo\nmás péptidos\nhidrofílicos', fontsize=8.5, color='#a86400')
ax.set_xlabel('GRAVY (− hidrofílico · + hidrofóbico)'); ax.set_ylabel('frecuencia (%)'); ax.set_title('(D) Hidrofobicidad'); ax.legend(frameon=False); sty(ax)
fig.tight_layout(); save(fig, 't2_nadler')

# Met oxidada: MS/MS de AVEYLLM(ox)GIPGDR (fig. 4c de Nadler, esquema)
res = dict(A=71.037, V=99.068, E=129.043, Y=163.063, L=113.084, M=131.040, G=57.021, I=113.084, P=97.053, D=115.027, R=156.101)
seq = 'AVEYLLMGIPGDR'; m = [res[c] for c in seq]; m[6] += 15.995
MH = sum(m) + 18.011 + 1.007
fig, axs = plt.subplots(1, 2, figsize=(12, 3.6))
for ax, t, mode in [(axs[0], 'MALDI (ion 1+): MS/MS del péptido con Met oxidada', 'mal'), (axs[1], 'ESI (ion 2+): MS/MS del mismo péptido', 'esi')]:
    b = np.cumsum(m)[:-1] + 1.007; y = (np.cumsum(m[::-1]) + 18.011 + 1.007)[:-1]
    rng = np.random.default_rng(3 if mode == 'mal' else 5)
    for i, (bb, yy) in enumerate(zip(b, y)):
        if bb > 250: ax.vlines(bb, 0, (rng.uniform(.03, .08) if mode == 'mal' else rng.uniform(.15, .55)), color=BLU)
        if yy > 250: ax.vlines(yy, 0, (rng.uniform(.03, .1) if mode == 'mal' else rng.uniform(.25, 1.0)), color=RED)
    if mode == 'mal':
        ax.vlines(MH - 64, 0, 1, color='k', lw=2); ax.text(MH - 64, 1.03, 'precursor − 64 Da\n(pierde CH₃SOH)', ha='center', fontsize=9)
        ax.vlines(MH, 0, .05, color=GR); ax.text(MH + 15, .1, 'precursor', fontsize=8, color=GR)
    else:
        ax.text(260, .9, 'serie completa de\nfragmentos b (azul) e y (rojo)\n→ se lee la secuencia', fontsize=9)
    ax.set_xlim(200, 1600); ax.set_ylim(0, 1.25); ax.set_xlabel('m/z (fragmentos 1+)'); ax.set_ylabel('intensidad relativa'); ax.set_title(t, fontsize=10); sty(ax)
fig.tight_layout(); save(fig, 't2_metox')

# Howlett, Minton y Rivas 2006 Curr Opin Chem Biol 10:430 (figs. 1, 2 y 3; redibujo cualitativo)
fig, axs = plt.subplots(2, 2, figsize=(12, 8))
ax = axs[0, 0]; r = np.linspace(6.2, 7.2, 400); from math import erf
erfv = np.vectorize(erf)
for k, t in enumerate(np.linspace(0, 1, 9)):
    rb = 6.28 + .85 * t; plat = (6.2 / rb) ** 2 * 2 / 2 * 1.0
    cc = plat * .5 * (1 + erfv((r - rb) / (.025 + .03 * t)))
    cc[r > 7.17] = 1.6
    ax.plot(r, cc, color=plt.cm.Blues(.35 + .07 * k))
ax.annotate('', (7.0, .5), (6.35, .5), arrowprops=dict(arrowstyle='->', lw=1.2)); ax.text(6.45, .56, 'la frontera avanza con el tiempo', fontsize=9)
ax.text(6.22, 1.08, 'meseta: baja poco a poco\n(dilución radial)', fontsize=8.5, color=GR)
ax.set_ylim(0, 1.75); ax.set_xlabel('radio (cm)'); ax.set_ylabel('c / c₀'); ax.set_title('(a) Velocidad de sedimentación (50 000 rpm)\ntransporte neto · depende de masa y forma', fontsize=10); sty(ax)
ax = axs[0, 1]; r = np.linspace(6.90, 7.20, 300)
for M, c, l in [(30e3, '#9db8e8', '30 kDa'), (65e3, BLU, '65 kDa'), (130e3, RED, '130 kDa')]:
    s = M * 1e-3 * .27 * (8000 * 2 * np.pi / 60) ** 2 / (8.314 * 293) * 1e-4
    e = np.exp(s / 2 * (r ** 2 - 7.05 ** 2)); e /= np.trapezoid(e * r, r) / np.trapezoid(r, r)
    ax.plot(r, e, color=c, lw=2, label=l)
ax.axhline(1, color='k', lw=.8); ax.text(6.905, 1.04, 'c₀ (concentración de partida)', fontsize=8.5)
ax.set_xlabel('radio (cm)'); ax.set_ylabel('c / c₀'); ax.legend(frameon=False, loc='upper left', bbox_to_anchor=(0, .9))
ax.set_title('(b) Equilibrio de sedimentación (8000 rpm)\nsin transporte neto · depende solo de la masa', fontsize=10); sty(ax)
ax = axs[1, 0]; s = np.linspace(3.5, 8.5, 400)
ax.plot(s, g(s, 4.85, .2, .95) + g(s, 7.7, .25, .72), color='k', lw=2, label='irreversible: 2 especies que no se\ninterconvierten (2 picos finos)')
ax.plot(s, g(s, 6.6, .75, .52) + g(s, 5.0, .45, .12), color=RED, lw=2, label='reversible rápido: un solo pico ancho\nen medio («frontera de reacción»)')
ax.set_xlabel('coeficiente de sedimentación (S)'); ax.set_ylabel('c(s)'); ax.legend(frameon=False, fontsize=8.5, loc='upper center')
ax.set_ylim(0, 1.25); ax.set_title('(c) Distribución c(s) de un sistema monómero–dímero', fontsize=10); sty(ax)
ax = axs[1, 1]; lb = np.linspace(-3, 3, 300); fb = 1 / (1 + 10 ** (-lb))
ax.plot(lb, 50 + 50 * fb, color='k', lw=2)
for xx, c in [(-2, GRN), (0, BLU), (2, RED)]: ax.plot(xx, 50 + 50 / (1 + 10 ** (-xx)), 'o', color=c, ms=9)
for yv, t in [(100, 'M(A*B)'), (50, 'M(A*)')]: ax.axhline(yv, ls='--', color=GR, lw=.8); ax.text(2.2, yv + (-4 if yv == 100 else 1.5), t, fontsize=9, color=GR)
ax.annotate('punto medio:\n[B] = K_D', (0, 75), (-2.6, 85), fontsize=9, arrowprops=dict(arrowstyle='->'))
ax.set_xlabel('log ([B] / K_D)'); ax.set_ylabel('masa media de A* (kDa)'); ax.set_title('(d) Equilibrio A* + B ⇄ A*B visto solo por A*', fontsize=10); sty(ax)
fig.tight_layout(); save(fig, 't2_auc')

# ======================= TEMA 3 =======================
# Xu et al. 2013 Int J Mol Sci 14:14185 (BSA + eupatorina). Números reales: Ksv (Tabla 1), % hélice (texto), R0 y r.
fig, axs = plt.subplots(2, 2, figsize=(12, 8))
ax = axs[0, 0]; lam = np.linspace(290, 500, 400)
Q = np.arange(0, 17, 2) * 1e-7
for k, q in enumerate(Q):
    F = 1 / (1 + 6.63e5 * q)
    ax.plot(lam, 1000 * F * (g(lam, 345, 24) * (lam < 345) + g(lam, 345, 33) * (lam >= 345)), color=plt.cm.Blues(.95 - .07 * k), lw=1.6)
ax.annotate('a: BSA sola', (345, 1000), (380, 1000), fontsize=9, arrowprops=dict(arrowstyle='->'))
ax.annotate('i: + 16 × 10⁻⁷ M', (345, 485), (390, 600), fontsize=9, arrowprops=dict(arrowstyle='->'))
ax.set_xlabel('longitud de onda de emisión (nm)'); ax.set_ylabel('intensidad de fluorescencia (u. a.)'); ax.set_title('(A) Emisión de BSA (excitación 280 nm) al añadir eupatorina', fontsize=10); sty(ax)
ax = axs[0, 1]; qq = np.linspace(0, 16, 9)
for K, c, l in [(7.60e5, BLU, '288 K: K_SV = 7,60 × 10⁵ M⁻¹'), (6.63e5, GRN, '298 K: K_SV = 6,63 × 10⁵ M⁻¹'), (6.21e5, RED, '308 K: K_SV = 6,21 × 10⁵ M⁻¹')]:
    rng = np.random.default_rng(int(K) % 97)
    ax.plot(qq, 1 + K * qq * 1e-7 + rng.normal(0, .012, len(qq)), 'o', color=c); ax.plot(qq, 1 + K * qq * 1e-7, color=c, label=l)
ax.set_xlabel('[eupatorina] (× 10⁻⁷ M)'); ax.set_ylabel('F₀ / F'); ax.legend(frameon=False); ax.set_title('(B) Representación de Stern-Volmer a tres temperaturas', fontsize=10); sty(ax)
ax = axs[1, 0]; lam = np.linspace(290, 500, 400)
em = g(lam, 345, 24) * (lam < 345) + g(lam, 345, 33) * (lam >= 345); ab = g(lam, 340, 28) + .15 * g(lam, 280, 15)
ax.plot(lam, em, color=BLU, lw=2, label='a: emisión de la BSA (donador)'); ax.plot(lam, ab, color=ORA, lw=2, label='b: absorción de la eupatorina (aceptor)')
ax.fill_between(lam, 0, np.minimum(em, ab), color='#9a6bd1', alpha=.35, label='solapamiento → integral J')
ax.set_xlabel('longitud de onda (nm)'); ax.set_ylabel('normalizado'); ax.legend(frameon=False, fontsize=8.5); ax.set_title('(C) Solapamiento espectral (R₀ = 1,56 nm; r = 1,64 nm)', fontsize=10); sty(ax)
ax = axs[1, 1]; lam = np.linspace(200, 250, 300)
shape = -(g(lam, 208, 6.5) + .93 * g(lam, 222, 8)) + .9 * g(lam, 195, 4); shape /= -shape[np.argmin(abs(lam - 208))]
for h, c, l in [(56.5, 'k', 'a: BSA sola (56,5 % hélice)'), (54.1, BLU, 'b: 1:1 (54,1 %)'), (51.5, GRN, 'c: 4:1 (51,5 %)'), (44.2, RED, 'd: 8:1 (44,2 %)')]:
    mre = (h * 290 + 4000); ax.plot(lam, shape * mre / 1000, color=c, lw=2, label=l)
ax.axhline(0, color=GR, lw=.6); ax.axvline(208, ls=':', color=GR); ax.axvline(222, ls=':', color=GR)
ax.set_xlabel('longitud de onda (nm)'); ax.set_ylabel('MRE (× 10³ deg cm² dmol⁻¹)'); ax.legend(frameon=False, fontsize=8.5, loc='lower right')
ax.set_title('(D) CD en el UV lejano (eupatorina : BSA)', fontsize=10); sty(ax)
fig.tight_layout(); save(fig, 't3_bsa')

# Olloqui-Sariego, ..., Díaz-Quintana 2018 ACS Omega 3:3686 (plastocianinas). Tm y ΔH reales de su Tabla 1.
def fu(T, Tm, dH):
    dH = min(dH, 1500) * 1e3
    return 1 / (1 + np.exp(dH / 8.314 * (1 / (T + 273.15) - 1 / (Tm + 273.15))))
data = [('Syn-Pc silvestre (mesófila)', dict(cdo=(63.1, 380), cdr=(72.0, 300), apo=(43.4, 200), flo=(59.8, 1200), flr=(68.5, 1200))),
        ('Syn-Pc mutante V48I', dict(cdo=(67.0, 500), cdr=(73.8, 300), apo=(44.1, 200), flo=(67.1, 4500), flr=(68.7, 2000))),
        ('Pho-Pc (termófila)', dict(cdo=(74.6, 380), cdr=(73.9, 400), apo=(49.3, 200), flo=(81.8, 640), flr=(75.7, 380)))]
fig, axs = plt.subplots(1, 3, figsize=(13.5, 4.3), sharey=True)
T = np.linspace(25, 95, 300); Tc = np.arange(25, 96, 5); Tf = np.arange(26, 95, 3)
for ax, (tt, d) in zip(axs, data):
    for key, col, mk, fill, Ts in [('cdo', 'k', 'o', True, Tc), ('cdr', BLU, 'o', False, Tc), ('apo', ORA, 'o', False, Tc), ('flo', 'k', '^', True, Tf), ('flr', BLU, '^', False, Tf)]:
        tm, dh = d[key]; ax.plot(T, fu(T, tm, dh), color=col, lw=1, alpha=.7)
        ax.plot(Ts, fu(Ts, tm, dh), mk, ms=5.5, color=col, mfc=col if fill else 'white', mew=1.2)
    ax.set_title(tt, fontsize=10); ax.set_xlabel('temperatura (°C)'); sty(ax)
axs[0].set_ylabel('fracción desplegada')
from matplotlib.lines import Line2D
h = [Line2D([], [], marker='o', color='k', ls='', label='CD 219 nm, oxidada (Cu²⁺)'), Line2D([], [], marker='o', color=BLU, mfc='white', ls='', label='CD 219 nm, reducida (Cu⁺)'),
     Line2D([], [], marker='o', color=ORA, mfc='white', ls='', label='CD 219 nm, apoproteína (sin Cu)'),
     Line2D([], [], marker='^', color='k', ls='', label='fluorescencia Trp31, oxidada'), Line2D([], [], marker='^', color=BLU, mfc='white', ls='', label='fluorescencia Trp31, reducida')]
fig.legend(handles=h, loc='lower center', ncol=3, frameon=False, bbox_to_anchor=(.5, -.12), fontsize=9)
fig.tight_layout(); save(fig, 't3_pc')

# Nyström et al. 2026 Eur Biophys J (insulina bovina, ATR-FTIR, fig. 12). Posiciones reales: 1654 y 1636 cm-1.
nu = np.linspace(1760, 1480, 600)
nat = g(nu, 1654, 13, 1) + g(nu, 1636, 10, .25) + g(nu, 1680, 10, .15) + g(nu, 1545, 18, .55)
fib = g(nu, 1636, 9, 1.05) + g(nu, 1654, 13, .35) + g(nu, 1680, 9, .12) + g(nu, 1545, 20, .6)
fig, axs = plt.subplots(1, 2, figsize=(12, 3.9))
ax = axs[0]; ax.plot(nu, nat, color=BLU, lw=2, label='insulina nativa'); ax.plot(nu, fib, color=RED, lw=2, label='tras 20 h a 65 °C (fibras)')
ax.text(1700, 1.0, 'amida I', fontsize=9); ax.text(1575, .7, 'amida II', fontsize=9)
ax.set_xlim(1760, 1480); ax.set_xlabel('número de onda (cm⁻¹)'); ax.set_ylabel('absorbancia (normalizada)'); ax.legend(frameon=False, loc='upper left', fontsize=9)
ax.set_title('(a) Espectro ATR-FTIR', fontsize=10); sty(ax)
ax = axs[1]; d2n = -np.gradient(np.gradient(nat, nu), nu); d2f = -np.gradient(np.gradient(fib, nu), nu)
sel = (nu < 1720) & (nu > 1600)
ax.plot(nu[sel], -d2n[sel] / abs(d2n[sel]).max() + 1.6, color=BLU, lw=2, label='nativa'); ax.plot(nu[sel], -d2f[sel] / abs(d2f[sel]).max(), color=RED, lw=2, label='fibras'); ax.legend(frameon=False, loc='upper left', fontsize=9)
for v, c, dd, off in [(1654, BLU, d2n, 1.6), (1636, RED, d2f, 0)]:
    y0 = -dd[np.argmin(abs(nu - v))] / abs(dd[sel]).max() + off; ax.annotate(f'{v} cm⁻¹', (v, y0), (v - 14, y0 - .1), color=c, fontsize=10, arrowprops=dict(arrowstyle='->', color=c))
ax.set_xlim(1720, 1600); ax.set_yticks([]); ax.set_xlabel('número de onda (cm⁻¹)'); ax.set_ylabel('2.ª derivada'); ax.set_title('(b) Segunda derivada (los mínimos marcan cada banda)', fontsize=10); sty(ax)
fig.tight_layout(); save(fig, 't3_ins_ir')
print('ok')
