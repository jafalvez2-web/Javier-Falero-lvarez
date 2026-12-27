# Gráficas del Tema 10 (interacciones entre biomoléculas). Todas se CALCULAN con los modelos de las diapositivas:
# Stokes-Einstein y Berg-von Hippel (difusión), unión 1:1 (K_D, k_on, k_off), modelo de un tipo de sitios de la ITC
# (Wiseman), desplazamiento (K_D^{A|B}), sensorgramas 1:1 de SPR, ln k frente a la fuerza iónica, intercambio de dos sitios
# (Bloch-McConnell) para los regímenes de RMN, CSP y STD. Los valores numéricos son típicos o los de las diapositivas.
# uso: python figs_T10.py OUTDIR
import sys, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, FancyArrowPatch, Circle, FancyBboxPatch
O = sys.argv[1]
rng = np.random.default_rng(10)
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9, 'axes.spines.top': False, 'axes.spines.right': False})
BL, RD, GR, PU, OR, CY, GY, GD = '#1f5fbf', '#d62728', '#2bb04a', '#7a3fc0', '#e08a00', '#18b4c8', '#8a8a8a', '#b8860b'
TT = '#5a4630'
def save(f, n): f.savefig(f'{O}/{n}.png', dpi=200, bbox_inches='tight'); plt.close(f); print('ok', n)
def tt(a, s): a.set_title(s, fontsize=9, color=TT)

# ---------- 1. difusión (Stokes-Einstein) y canalización (Berg-von Hippel) ----------
f, (a, b) = plt.subplots(1, 2, figsize=(7.8, 2.8))
kB, T, eta = 1.380649e-23, 298.0, 0.89e-3
r = np.linspace(0.3, 6, 200)  # nm
D = kB*T/(6*np.pi*eta*r*1e-9)*1e12  # µm²/s
a.plot(r, D, color=BL, lw=2, label='en agua (η = 0,89 mPa·s)'); a.plot(r, D/5, color=RD, lw=2, ls='--', label='en el citoplasma (~5 veces menos)')
for rr, n in [(0.5, 'glucosa'), (2.1, 'mioglobina\n(17 kDa)'), (4.2, 'IgG\n(150 kDa)')]:
    d = kB*T/(6*np.pi*eta*rr*1e-9)*1e12; a.plot(rr, d, 'o', color=BL, ms=4); a.annotate(n, (rr, d), (rr + 0.3, min(d + 60, 470)), fontsize=7, color=BL)
a.set_xlabel('radio hidrodinámico r (nm)'); a.set_ylabel('D (µm²/s)'); a.set_ylim(0, 520); a.legend(frameon=False, fontsize=7, loc='upper right'); tt(a, 'D = k$_B$T/(6πηr)')
R = np.logspace(-1, 1.3, 100)  # µm, tamaño del compartimento
rho, D3, D2, D1 = 0.005, 10.0, 1.0, 1.0  # µm (diana), µm²/s
t3 = R**2/(3*D3)*(R/rho); t2 = R**2/(2*D2)*np.log(R/rho); t1 = R**2/(3*D1)
b.loglog(R, t3, color=RD, lw=2, label='3D: (R²/3D)·(R/ρ)'); b.loglog(R, t2, color=OR, lw=2, label='2D (membrana): (R²/2D)·ln(R/ρ)'); b.loglog(R, t1, color=GR, lw=2, label='1D (deslizar por el DNA): R²/3D')
b.set_xlabel('distancia a recorrer R (µm)'); b.set_ylabel('tiempo medio de búsqueda (s)'); b.legend(frameon=False, fontsize=6.8, loc='upper left'); tt(b, 'a distancias grandes, 2D y 1D ganan')
f.tight_layout(w_pad=1.5); save(f, 'f10_difusion')

# ---------- 2. paisaje de energía: libre → complejo de encuentro → complejo específico ----------
f, a = plt.subplots(figsize=(6.4, 2.6))
x = np.linspace(0, 10, 500)
G = 2*np.tanh((x - 7.5)*1.2) - 2 - 1.6*np.exp(-((x - 5.2)/1.1)**2) - 9.5*np.exp(-((x - 1.6)/0.45)**2) + 1.2*np.exp(-((x - 3.1)/0.45)**2)
G = G - G[-1]
a.plot(x, G, color='k', lw=2)
a.fill_between(x, G, 0, where=(x > 3.9) & (x < 6.7), color=OR, alpha=0.15); a.fill_between(x, G, -4, where=(x < 2.4) & (G < -4), color=RD, alpha=0.15)
a.text(9.0, 0.6, 'proteínas libres\n(difusión)', ha='center', fontsize=8, color=BL); a.text(5.3, 0.0, 'complejo de encuentro\n(muchas orientaciones,\npozo ancho y poco profundo)', ha='center', va='bottom', fontsize=7.5, color=OR)
a.text(2.3, -9.5, 'complejo específico\n(una orientación,\npozo estrecho y profundo)', ha='left', va='bottom', fontsize=7.5, color=RD)
a.annotate('', (2.0, 3.6), (6.0, 3.6), arrowprops=dict(arrowstyle='->', color=GY)); a.text(4.0, 3.8, 'desolvatación y ajuste fino', ha='center', va='bottom', fontsize=7, color=GY)
a.set_xlabel('distancia / coordenada de unión'); a.set_ylabel('energía libre (u.a.)'); a.set_xlim(0, 10); a.set_ylim(-11.5, 5.2); a.set_yticks([])
save(f, 'f10_paisaje')

# ---------- 3. K_D: fracción unida y vida media del complejo ----------
f, (a, b) = plt.subplots(1, 2, figsize=(7.8, 2.8))
L = np.logspace(-10, -2, 300)
for KD, c, n in [(10e-9, BL, '10 nM'), (1e-6, PU, '1 µM'), (100e-6, RD, '100 µM')]:
    a.semilogx(L, L/(KD + L), color=c, lw=2, label=f'K$_D$ = {n}'); a.plot(KD, 0.5, 'o', color=c, ms=4)
a.axhline(0.5, color=GY, lw=0.6, ls=':'); a.text(1.2e-10, 0.56, 'α = 0,5\n([L] = K$_D$)', fontsize=7, color=GY)
a.set_xlabel('[L] libre (M)'); a.set_ylabel('α = [C]/[P]$_0$'); a.legend(frameon=False, fontsize=7.5, loc='upper center', bbox_to_anchor=(0.5, -0.3), ncol=3); tt(a, 'α = [L]/(K$_D$ + [L])')
t = np.linspace(0, 400, 300)
for koff, c in [(0.1, RD), (0.01, PU), (0.001, BL)]:
    b.plot(t, np.exp(-koff*t), color=c, lw=2, label=f'k$_{{off}}$ = {koff} s⁻¹ → t$_{{1/2}}$ = {np.log(2)/koff:.0f} s')
    if koff >= 0.01: th = np.log(2)/koff; b.plot([th, th], [0, 0.5], ':', color=c)
b.axhline(0.5, color=GY, lw=0.6, ls=':'); b.set_xlabel('tiempo (s)'); b.set_ylabel('complejo que queda'); b.legend(frameon=False, fontsize=7, loc='upper center', bbox_to_anchor=(0.5, -0.3)); tt(b, 'λ = 1/k$_{off}$;  t$_{1/2}$ = λ·ln 2')
f.tight_layout(w_pad=1.5); save(f, 'f10_kd')

# ---------- 4. ITC: modelo de un tipo de sitios (Wiseman) ----------
def itc(n, Kd, dH, M0=20e-6, X0=None, V0=1.4e-3, dV=10e-6, N=25, qdil=0.0):
    X0 = X0 or M0*n*10
    Q = []; out = []
    for i in range(N + 1):
        f_ = i*dV/V0; Mt = M0*(1 - f_/2)/(1 + f_/2); Xt = X0*f_*(1 - f_/2)
        if i == 0: Q.append(0.0); continue
        A = 1 + Xt/(n*Mt) + Kd/(n*Mt)
        Q.append(n*Mt*dH*V0/2*(A - np.sqrt(A*A - 4*Xt/(n*Mt))))
        dQ = Q[i] + dV/V0*(Q[i] + Q[i - 1])/2 - Q[i - 1]
        out.append((Xt/Mt, dQ/(dV*X0) + qdil))
    return np.array(out)
def termograma(a, iso, col, gap=180, w=24):
    t = np.linspace(0, gap*len(iso), 4000); y = np.zeros_like(t)
    for i, (_, q) in enumerate(iso):
        t0 = (i + 0.5)*gap; m = t > t0; y[m] += q*0.11*np.exp(-(t[m] - t0)/w)*(1 - np.exp(-(t[m] - t0)/4))
    a.plot(t/60, y + rng.normal(0, 0.004, len(t)), color=col, lw=0.8)
f = plt.figure(figsize=(7.8, 4.4)); g = f.add_gridspec(2, 2, height_ratios=[1, 1.25], hspace=0.08, wspace=0.28)
for j, (n, col, lab) in enumerate([(1.0, BL, 'n = 1 (un ligando por monómero)'), (0.5, RD, 'n = 0,5 (un ligando por dímero)')]):
    iso = itc(n, 0.5e-6, -10.0, qdil=-0.6, X0=20e-6*10); a = f.add_subplot(g[0, j]); termograma(a, iso, col)
    a.set_xticks([]); a.spines['bottom'].set_visible(False); a.set_ylabel('µcal/s' if j == 0 else ''); tt(a, lab)
    if j == 0: a.annotate('EXO', (60, -1.0), (60, -0.25), fontsize=7.5, color=GY, ha='center', arrowprops=dict(arrowstyle='->', color=GY))
    b = f.add_subplot(g[1, j]); b.plot(iso[:, 0], iso[:, 1], 'o', color=col, ms=4)
    xs = np.linspace(0.05, iso[-1, 0], 200); fit = itc(n, 0.5e-6, -10.0, qdil=-0.6, X0=20e-6*10, N=200, dV=10e-6*25/200); b.plot(fit[:, 0], fit[:, 1], color='k', lw=1)
    b.axhline(-0.6, color=GY, lw=0.8, ls='--'); b.text(iso[-1, 0], -0.1, 'calor de dilución', ha='right', fontsize=7, color=GY)
    b.annotate('', (0.15, -10.4), (0.15, -0.6), arrowprops=dict(arrowstyle='<->', color=GR)); b.text(0.22, -6.5, 'ΔH', color=GR, fontsize=9, weight='bold')
    b.plot([n, n], [-11.5, -5.3], ':', color=PU); b.text(n + 0.05, -11.2, f'inflexión = n = {n:g}', color=PU, fontsize=7.5)
    xp = n + 0.12; b.annotate('pendiente → K$_D$', (xp, np.interp(xp, fit[:, 0], fit[:, 1])), (n + 0.42, -7.0), color=OR, fontsize=7.5, arrowprops=dict(arrowstyle='->', color=OR, lw=0.8))
    b.set_xlabel('relación molar ligando : proteína'); b.set_ylabel('kcal/mol de inyectante' if j == 0 else ''); b.set_ylim(-12, 1)
save(f, 'f10_itc')

# ---------- 5. valor c y signo ----------
f, (a, b) = plt.subplots(1, 2, figsize=(8.4, 2.8), gridspec_kw={'width_ratios': [1, 1], 'wspace': 1.25})
M0 = 20e-6
for c, col in [(1, GY), (10, OR), (100, RD), (1000, PU), (1e5, 'k')]:
    Kd = M0/c; iso = itc(1.0, Kd, -10.0, M0=M0, N=200, dV=10e-6*25/200, X0=M0*10)
    a.plot(iso[:, 0], iso[:, 1], color=col, lw=1.8, label=f'c = {c:g}' + ('  (K$_D$ = 0,2 nM)' if c == 1e5 else ''))
a.set_xlabel('relación molar'); a.set_ylabel('kcal/mol'); a.legend(frameon=False, fontsize=6.8, loc='center left', bbox_to_anchor=(1.0, 0.5)); tt(a, 'c = n·[P]·K$_a$: forma de la isoterma')
a.text(0.03, -1.0, 'c bajo: sin\nsigmoide', va='top', fontsize=7, color=GY); a.annotate('c muy alto: escalón\n(n y ΔH sí; K$_D$ no)', (1.0, -9.6), (1.15, -8.6), fontsize=7, color='k', arrowprops=dict(arrowstyle='->', lw=0.7))
for dH, col, lab in [(-8, BL, 'exotérmica (ΔH < 0)'), (6, RD, 'endotérmica (ΔH > 0)')]:
    iso = itc(1.0, 1e-6, dH, N=200, dV=10e-6*25/200, X0=M0*10); b.plot(iso[:, 0], iso[:, 1], color=col, lw=2, label=lab)
b.axhline(0, color=GY, lw=0.6); b.set_xlabel('relación molar'); b.set_ylabel('kcal/mol'); b.legend(frameon=False, fontsize=7, loc='center left', bbox_to_anchor=(1.0, 0.5)); tt(b, 'el signo de ΔH no dice si hay unión fuerte')
save(f, 'f10_itc_c')

# ---------- 6. firmas termodinámicas ----------
f, a = plt.subplots(figsize=(6.6, 2.7))
casos = [('dirigida por entalpía\n(puentes de H, pares iónicos,\nvan der Waals)', -10, -14), ('mixta', -10, -5), ('dirigida por entropía\n(efecto hidrofóbico,\ndesolvatación)', -10, 3)]
for i, (n, dG, dH) in enumerate(casos):
    TdS = dH - dG
    for k, (v, c, l) in enumerate([(dG, PU, 'ΔG'), (dH, BL, 'ΔH'), (-TdS, RD, '−TΔS')]):
        a.bar(i*4 + k, v, color=c, width=0.8, label=l if i == 0 else None); a.text(i*4 + k, v + (0.6 if v > 0 else -1.4), f'{v:+.0f}', ha='center', fontsize=7.5, color=c)
    a.text(i*4 + 1, 10.5, n, ha='center', va='top', fontsize=7.3, color=TT)
a.axhline(0, color='k', lw=0.8); a.set_xticks([]); a.set_ylabel('kcal/mol'); a.set_ylim(-16, 10.5); a.legend(frameon=False, fontsize=7.5, loc='center left', bbox_to_anchor=(1.0, 0.5))
a.spines['bottom'].set_visible(False)
save(f, 'f10_firmas')

# ---------- 7. ITC de desplazamiento ----------
f, a = plt.subplots(figsize=(6.0, 2.7))
KA, KB, Bc = 0.4e-9, 1e-6, 200e-6
KAapp = KA*(1 + Bc/KB)
for Kd, dH, col, lab in [(KA, -7.0, 'k', f'A (fuerte, como el amprenavir): 0,4 nM → escalón'), (KAapp, -7.0 + 3.0, RD, f'A sobre P·B: K$_D$$^{{A|B}}$ = {KAapp*1e9:.0f} nM (medible)'), (KB, 3.0, BL, 'B (débil, como la acetil-pepstatina): 1 µM')]:
    iso = itc(1.0, Kd, dH, N=200, dV=10e-6*25/200, X0=20e-6*10); a.plot(iso[:, 0], iso[:, 1], color=col, lw=2, label=lab)
a.axhline(0, color=GY, lw=0.6); a.set_xlabel('relación molar'); a.set_ylabel('kcal/mol'); a.legend(frameon=False, fontsize=7, loc='center left', bbox_to_anchor=(1.0, 0.5))
tt(a, 'K$_D$$^{A|B}$ = K$_D$$^A$·(1 + [B]/K$_D$$^B$)  →  de ahí sale K$_D$$^A$')
save(f, 'f10_desplaz')

# ---------- 8. SPR: sensorgramas y meseta ----------
def sensor(t, C, kon, koff, Rmax, t_on=0, t_off=180):
    kobs = kon*C + koff; Req = Rmax*C/(C + koff/kon); R = np.zeros_like(t)
    m1 = (t >= t_on) & (t < t_off); R[m1] = Req*(1 - np.exp(-kobs*(t[m1] - t_on)))
    R0 = Req*(1 - np.exp(-kobs*(t_off - t_on))); m2 = t >= t_off; R[m2] = R0*np.exp(-koff*(t[m2] - t_off)); return R
f, (a, b) = plt.subplots(1, 2, figsize=(7.8, 2.9), gridspec_kw={'width_ratios': [1.6, 1]})
t = np.linspace(-60, 520, 1200); kon, koff, Rmax = 1e5, 1e-2, 100
Cs = [25e-9, 50e-9, 100e-9, 200e-9, 400e-9, 800e-9]; cols = plt.get_cmap('viridis')(np.linspace(0.1, 0.85, 6))
for C, col in zip(Cs, cols):
    R = sensor(t, C, kon, koff, Rmax, 0, 300); R[t > 420] = 0
    a.plot(t, R + rng.normal(0, 0.3, len(t)), color=col, lw=1.3, label=f'{C*1e9:g} nM')
for x0, x1, n, c in [(-60, 0, 'línea\nbase', GY), (0, 300, 'asociación → equilibrio (meseta)', GR), (300, 420, 'disociación\n(tampón)', RD), (420, 520, 'regeneración', PU)]:
    a.axvspan(x0, x1, color=c, alpha=0.07); a.text((x0 + x1)/2, 104, n, ha='center', va='bottom', fontsize=6.8, color=c)
a.set_xlabel('tiempo (s)'); a.set_ylabel('respuesta (RU)'); a.set_ylim(-5, 118); a.legend(frameon=False, fontsize=6.5, loc='upper center', bbox_to_anchor=(0.5, -0.28), ncol=6, title='[analito]', title_fontsize=6.5)
Cc = np.logspace(-9, -5.5, 200); KD = koff/kon
b.semilogx(Cc*1e9, Rmax*Cc/(Cc + KD), color='k', lw=1.2); b.semilogx(np.array(Cs)*1e9, [Rmax*C/(C + KD) for C in Cs], 'o', color=BL, ms=4)
b.axvline(KD*1e9, color=OR, ls=':'); b.text(KD*1e9*1.2, 15, f'K$_D$ = k$_{{off}}$/k$_{{on}}$\n= {KD*1e9:.0f} nM', fontsize=7.5, color=OR)
b.set_xlabel('[analito] (nM)'); b.set_ylabel('R$_{eq}$ (RU)'); tt(b, 'meseta frente a concentración')
f.tight_layout(w_pad=1.2); save(f, 'f10_spr')

# ---------- 9. IL-7 y heparina: dos afinidades con la misma k_off ----------
f, (a, b) = plt.subplots(1, 2, figsize=(7.8, 2.6))
t = np.linspace(0, 500, 800)
for ax, kon, koff, Cs, col, lab in [(a, 177, 0.011, [20e-6, 50e-6, 100e-6, 200e-6], RD, 'afinidad baja: k$_{on}$ = 177 M⁻¹s⁻¹, k$_{off}$ = 0,011 s⁻¹'), (b, 61000, 0.012, [0.1e-6, 0.25e-6, 0.5e-6, 1e-6], BL, 'afinidad alta: k$_{on}$ = 61.000 M⁻¹s⁻¹, k$_{off}$ = 0,012 s⁻¹')]:
    for i, C in enumerate(Cs):
        ax.plot(t, sensor(t, C, kon, koff, 100, 0, 240), color=col, lw=1.5, alpha=0.45 + 0.18*i); ax.text(150, sensor(np.array([239.0]), C, kon, koff, 100, 0, 240)[0] + 1.5, f'{C*1e6:g} µM', fontsize=6.5, color=col, ha='center', va='bottom')
    ax.set_xlabel('tiempo (s)'); ax.set_ylabel('RU'); tt(ax, lab); ax.title.set_fontsize(7.5); ax.set_ylim(0, 100)
a.text(300, 70, f'K$_D$ = k$_{{off}}$/k$_{{on}}$\n= {0.011/177*1e6:.0f} µM', fontsize=8, color=RD); b.text(300, 70, f'k$_{{off}}$/k$_{{on}}$ = {0.012/61000*1e9:.0f} nM\n(diapositiva: 440 nM)', fontsize=8, color=BL)
f.tight_layout(w_pad=1.5); save(f, 'f10_il7')

# ---------- 10. electrostática: ln k frente a la fuerza iónica ----------
f, a = plt.subplots(figsize=(6.0, 2.7))
I = np.linspace(0.005, 0.4, 100); kappa = np.sqrt(I)/0.304  # nm⁻¹
for Vi, col, lab in [(-4.0, BL, 'silvestre (cargas opuestas: atracción)'), (-2.2, CY, 'un mutante neutro (D→A)'), (0.0, GY, 'doble mutante neutro'), (1.8, OR, 'un mutante invertido (D→K)'), (3.6, RD, 'doble invertido: repulsión')]:
    lnk = np.log(2e7) - Vi*np.exp(-kappa*1.2)/(1 + kappa*0.8)
    a.plot(np.sqrt(I), lnk, color=col, lw=2, label=lab)
a.set_xlabel('√I (M$^{1/2}$)'); a.set_ylabel('ln k'); a.legend(frameon=False, fontsize=7, loc='center left', bbox_to_anchor=(1.0, 0.5)); tt(a, 'ln k = ln k$_∞$ − ΔV(I)/k$_B$T: a I alta todas tienden a k$_∞$')
save(f, 'f10_ionica')

# ---------- 11. barrido de alaninas (barnasa–barstar) ----------
hot = [('K27', 5.4, 'bn'), ('R59', 5.2, 'bn'), ('R83', 5.4, 'bn'), ('R87', 5.5, 'bn'), ('H102', 6.1, 'bn'),
       ('Y29', 3.4, 'bs'), ('D35', 4.5, 'bs'), ('W38', 1.6, 'bs'), ('D39', 7.7, 'bs'), ('T42', 1.8, 'bs'), ('E76', 1.3, 'bs')]
f, a = plt.subplots(figsize=(6.8, 2.6))
for i, (n, v, p) in enumerate(hot):
    c = RD if v >= 4 else (OR if v >= 2 else GY)
    a.bar(i + (0.6 if p == 'bs' else 0), v, color=c, width=0.7, edgecolor=BL if p == 'bn' else PU, lw=1.2)
a.set_xticks([i + (0.6 if p == 'bs' else 0) for i, (n, v, p) in enumerate(hot)]); a.set_xticklabels([h[0] for h in hot], fontsize=7.5)
a.axhline(2, color=GY, lw=0.6, ls='--'); a.text(10.95, 2.2, '≥ 2 kcal/mol:\nhot spot', ha='right', fontsize=7, color=GY)
a.text(2, 7.5, 'barnasa (borde azul)', ha='center', fontsize=8, color=BL); a.text(8.6, 8.4, 'barstar (borde morado)', ha='center', fontsize=8, color=PU)
a.set_ylabel('ΔΔG al pasar a Ala (kcal/mol)'); a.set_ylim(-0.6, 9)
save(f, 'f10_alascan')

# ---------- 12. RMN: regímenes de intercambio (dos sitios, Bloch-McConnell) ----------
def linea(nu, nuA, nuB, pB, kex, R2=8.0):
    pA = 1 - pB; wA, wB = 2*np.pi*nuA, 2*np.pi*nuB; kAB, kBA = pB*kex, pA*kex; out = []
    for v in nu:
        w = 2*np.pi*v; M = np.array([[1j*(wA - w) - R2 - kAB, kBA], [kAB, 1j*(wB - w) - R2 - kBA]])
        out.append(-np.real(np.ones(2) @ np.linalg.solve(M, np.array([pA, pB]))))
    return np.array(out)
nu = np.linspace(-150, 250, 600)
f, axs = plt.subplots(1, 3, figsize=(7.8, 3.0), sharey=True)
cm = plt.get_cmap('coolwarm')
for ax, kex, n in zip(axs, [15.0, 500.0, 2e4], ['lento (k$_{ex}$ ≪ Δω)', 'intermedio (k$_{ex}$ ≈ Δω)', 'rápido (k$_{ex}$ ≫ Δω)']):
    for i, pB in enumerate([0, 0.2, 0.4, 0.6, 0.8, 1.0]):
        y = linea(nu, 0, 100, pB, kex if 0 < pB < 1 else 1.0); y = y/linea(np.array([0.0]), 0, 100, 0, 1.0)[0]
        ax.plot(nu, y + i*1.1, color=cm(i/5), lw=1.3)
    ax.set_yticks([]); ax.set_xlabel('frecuencia (Hz)'); tt(ax, n); ax.invert_xaxis(); ax.spines['left'].set_visible(False)
axs[0].text(240, 0.15, 'libre', fontsize=7, color=cm(0)); axs[0].text(240, 5.65, 'saturada', fontsize=7, color=cm(1.0))
for ax, d in zip(axs, ['dos señales: una crece, la otra baja', 'se ensancha y casi desaparece', 'una señal que se desplaza']): ax.set_title(ax.get_title() + '\n' + d, fontsize=8, color=TT)
f.tight_layout(w_pad=0.6); save(f, 'f10_regimenes')

# ---------- 13. CSP: perfil por residuo (calculado de 2PCF) y titulación ----------
csp = np.load(f'{O}/csp_pc.npy')  # (resi, csp) calculado en jobs_T10.py a partir del contacto con la cyt f
f, (a, b) = plt.subplots(1, 2, figsize=(7.8, 2.7), gridspec_kw={'width_ratios': [1.6, 1]})
thr = 0.05; cols = [RD if v > thr else BL for v in csp[:, 1]]
a.bar(csp[:, 0], csp[:, 1], color=cols, width=0.8); a.axhline(thr, color=GY, ls='--', lw=0.8); a.text(75, thr + 0.004, 'umbral', ha='center', fontsize=7, color=GY)
for r_, v in csp:
    pass
run = []
for r_, v in list(csp) + [(9999, 0)]:
    if v > thr: run.append((r_, v)); continue
    if run:
        r0, v0 = max(run, key=lambda x: x[1]); a.text(r0, v0 + 0.006, f'{int(r0)}', ha='center', fontsize=6.5, color=RD); run = []
a.set_xlabel('residuo de la plastocianina'); a.set_ylabel('Δδ (ppm)'); tt(a, 'Δδ = √[(Δδ$_H$² + Δδ$_N$²/25)/2]')
P0 = 0.1e-3; Lr = np.linspace(0, 6, 60)
for KD, col in [(5e-6, BL), (50e-6, PU), (500e-6, RD)]:
    Lt = Lr*P0; A = P0 + Lt + KD; frac = (A - np.sqrt(A*A - 4*P0*Lt))/(2*P0)
    b.plot(Lr, 0.2*frac, color=col, lw=2, label=f'K$_D$ = {KD*1e6:g} µM'); b.plot(Lr[::6], 0.2*frac[::6] + rng.normal(0, 0.004, 10), 'o', color=col, ms=3)
b.set_xlabel('[ligando]/[proteína]'); b.set_ylabel('Δδ de un residuo (ppm)'); b.legend(frameon=False, fontsize=7, loc='lower right'); tt(b, 'titulación → K$_D$ (intercambio rápido)')
f.tight_layout(w_pad=1.2); save(f, 'f10_csp')

# ---------- 14. STD: mezcla de dos compuestos con el dominio quinasa de p38 (como la diapositiva) ----------
ppm = np.linspace(6.7, 9.2, 1500)
def pico(c, h, w=0.006): return h/(1 + ((ppm - c)/w)**2)
nic = [(9.05, 1.0), (8.66, 1.0), (8.25, 1.0), (7.55, 0.9)]
fen = [(7.93, 1.6), (7.41, 1.6), (7.20, 0.9), (7.07, 1.7), (6.98, 1.6)]
ref = sum(pico(c, h) for c, h in nic) + sum(pico(c, h) for c, h in fen); std = sum(pico(c, h*0.28*(1.2 if c < 7.3 else 0.8)) for c, h in fen)
f, a = plt.subplots(figsize=(6.6, 2.9))
a.plot(ppm, ref + 2.1, color='k', lw=1); a.plot(ppm, std + rng.normal(0, 0.008, len(ppm)), color=RD, lw=1)
for c, h in nic: a.text(c, 2.1 + h + 0.08, '*', ha='center', color=BL, fontsize=11)
for c, h in fen: a.text(c, 2.1 + h + 0.08, 'υ', ha='center', color=GR, fontsize=9)
a.text(9.15, 4.55, 'referencia (off-resonance): mezcla de\n* ácido nicotínico   υ ácido p-fenoxibenzoico', fontsize=7.5, va='top'); a.text(9.15, 1.5, 'STD (on − off), escala ×4:\nsolo quedan las señales del que se une', fontsize=7.5, color=RD, va='top')
for c, h in nic: a.annotate('', (c, 0.05), (c, 0.45), arrowprops=dict(arrowstyle='->', color=BL, lw=0.8))
a.set_ylim(-0.2, 4.6); a.invert_xaxis(); a.set_yticks([]); a.spines['left'].set_visible(False); a.set_xlabel('δ ¹H (ppm)')
save(f, 'f10_std')

# ---------- 15. polarización de fluorescencia ----------
f, (a, b) = plt.subplots(1, 2, figsize=(7.8, 2.6))
P = np.logspace(-9, -4, 200); KD = 200e-9
a.semilogx(P, 40 + 200*P/(P + KD), color=BL, lw=2); a.set_xlabel('[proteína] (M)'); a.set_ylabel('polarización (mP)'); tt(a, 'unión directa: sonda fluorescente pequeña')
a.text(1.2e-9, 125, 'sonda libre: gira rápido\n→ polarización baja', fontsize=7, color=GY); a.text(3e-6, 150, 'sonda unida: gira\nlento → alta', fontsize=7, color=BL)
I_ = np.logspace(-9, -3, 200); IC = 3e-6
b.semilogx(I_, 40 + 180/(1 + I_/IC), color=RD, lw=2); b.set_xlabel('[competidor sin marcar] (M)'); b.set_ylabel('mP'); tt(b, 'competición: el compuesto desplaza la sonda')
b.axvline(IC, color=OR, ls=':'); b.text(IC*1.3, 160, 'IC$_{50}$', color=OR, fontsize=8)
f.tight_layout(w_pad=1.5); save(f, 'f10_fp')

# ---------- 16. docking: embudo de puntuación y clusters ----------
f, (a, b) = plt.subplots(1, 2, figsize=(7.8, 2.8), gridspec_kw={'width_ratios': [1.4, 1]})
rm = np.concatenate([rng.uniform(0, 3, 60), rng.uniform(3, 20, 400)]); sc = -40 + 2.2*np.minimum(rm, 12) + rng.normal(0, 4, len(rm)); sc[rm > 12] += rng.normal(0, 3, (rm > 12).sum())
a.scatter(rm, sc, s=6, color=GY, alpha=0.6); a.scatter(rm[:60], sc[:60], s=8, color=RD, label='cluster 1 (cerca de la estructura real)')
fp = (rm > 14) & (sc < -22); a.scatter(rm[fp], sc[fp], s=12, color=OR, label='falsos positivos')
a.set_xlabel('RMSD de la interfaz respecto al complejo real (Å)'); a.set_ylabel('puntuación (menor = mejor)'); a.legend(frameon=False, fontsize=7, loc='upper left'); tt(a, 'un buen scoring da un «embudo»')
cl = [('1', 92, -253, 1683), ('2', 5, -242, 1536)]
b.bar(range(2), [c[1] for c in cl], color=[RD, OR], width=0.6); b.set_xticks(range(2)); b.set_xticklabels(['cluster ' + c[0] for c in cl]); b.set_ylabel('nº de estructuras (de 100)')
for i, c in enumerate(cl): b.text(i, c[1] + 2, f'E$_{{inter}}$ = {c[2]} kcal/mol\n{c[3]} Å² enterrados', ha='center', fontsize=6.8, color=TT)
b.set_ylim(0, 118); b.set_xlim(-0.6, 1.6); tt(b, 'HADDOCK Cc6–Cf (tabla de la diapositiva)')
f.tight_layout(w_pad=1.3); save(f, 'f10_docking')

# ---------- 17. esquemas de los aparatos: ITC y SPR ----------
f, (a, b) = plt.subplots(1, 2, figsize=(7.8, 3.0))
for ax in (a, b): ax.set_xlim(0, 10); ax.set_ylim(0, 7); ax.axis('off'); ax.set_aspect('equal')
# ITC
a.add_patch(Rectangle((0.6, 0.3), 8.8, 4.6, fc='#f4efe6', ec=TT, lw=1.2)); a.text(0.8, 0.45, 'camisa adiabática', ha='left', fontsize=6.8, color=TT)
a.add_patch(Rectangle((1.3, 1.1), 2.8, 2.6, fc='#e8eef8', ec=BL, lw=1.5)); a.text(2.7, 3.45, 'celda de\nreferencia\n(tampón)', ha='center', va='top', fontsize=6.8, color=BL)
a.add_patch(Rectangle((5.6, 1.1), 2.8, 2.6, fc='#fde9e9', ec=RD, lw=1.5)); a.text(6.0, 1.25, 'celda de muestra\n(proteína, ~1,4 mL)', ha='left', va='bottom', fontsize=6.4, color=RD)
a.add_patch(Rectangle((6.75, 2.6), 0.3, 3.9, fc='#dddddd', ec='k', lw=0.8)); a.add_patch(Rectangle((6.45, 5.6), 0.9, 1.0, fc='#c9e7c9', ec=GR, lw=1.2)); a.text(7.55, 6.1, 'jeringa con el ligando\n(~10 µL por inyección)', fontsize=6.8, color=GR, va='center')
for k in range(6): a.add_patch(Circle((6.2 + 0.32*k, 2.3 + 0.3*(k % 3)), 0.09, color=GR))
a.annotate('', (5.5, 2.4), (4.2, 2.4), arrowprops=dict(arrowstyle='<->', color=OR)); a.text(4.85, 2.6, 'ΔT → 0', ha='center', fontsize=7, color=OR)
a.text(0.85, 3.85, 'se mide la potencia (µcal/s) que\nmantiene las dos celdas a la\nmisma temperatura', ha='left', va='bottom', fontsize=6.4, color=TT)
a.text(5, 6.85, 'ITC', ha='center', fontsize=10, weight='bold', color=TT)
# SPR
b.add_patch(Polygon([[2.0, 3.2], [8.0, 3.2], [5.0, 0.6]], fc='#e6f2fa', ec=CY, lw=1.3)); b.text(5, 1.5, 'prisma', ha='center', fontsize=7, color=CY)
b.add_patch(Rectangle((1.5, 3.2), 7.0, 0.22, fc=GD, ec=GD)); b.text(8.6, 3.3, 'oro (~50 nm)', fontsize=6.8, color=GD, va='center')
b.add_patch(Rectangle((1.5, 3.42), 7.0, 1.6, fc='#f3f7ff', ec=GY, lw=0.8)); b.text(8.6, 4.9, 'canal de flujo', fontsize=6.8, color=GY, ha='left', va='top')
for x0 in np.linspace(2.0, 8.0, 9):
    b.plot([x0, x0], [3.42, 3.75], color=GY, lw=0.8); b.add_patch(Circle((x0, 3.92), 0.17, color=BL))
for x0 in [2.6, 4.1, 5.6, 7.1]: b.add_patch(Circle((x0 + 0.05, 4.25), 0.12, color=RD))
b.annotate('', (8.4, 4.6), (1.7, 4.6), arrowprops=dict(arrowstyle='->', color=GY)); b.text(1.6, 5.2, 'analito en tampón →', fontsize=6.8, color=RD)
b.text(1.4, 3.9, 'ligando\ninmovilizado', fontsize=6.3, color=BL, ha='right', va='center')
b.annotate('', (4.6, 3.18), (1.2, 0.6), arrowprops=dict(arrowstyle='->', color=OR, lw=1.3)); b.annotate('', (8.8, 0.6), (5.4, 3.18), arrowprops=dict(arrowstyle='->', color=OR, lw=1.3))
b.text(0.3, 0.3, 'luz polarizada', fontsize=6.8, color=OR); b.text(9.0, 0.3, 'detector:\nángulo de mínima\nreflectividad', fontsize=6.8, color=OR, va='bottom', ha='left')
b.text(5, 6.85, 'SPR', ha='center', fontsize=10, weight='bold', color=TT); b.text(5, 5.9, 'la unión cambia el índice de refracción\njunto al oro → se desplaza el ángulo', ha='center', fontsize=6.8, color=TT)
f.tight_layout(w_pad=0.5); save(f, 'f10_aparatos')
