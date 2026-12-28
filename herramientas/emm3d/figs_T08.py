# Gráficas del Tema 8 (dinámica). Lo que sale de la dinámica molecular es REAL: trayectorias de la ubiquitina hechas
# con OpenMM (md_T08.py) y analizadas con ana_T08.py (RMSD, Rg, RMSF, S², PCA, DSSP, puente salino). Los factores B son
# los del cristal 1UBQ. R1/R2/NOE se calculan con el formalismo «model-free» a partir del S² de la dinámica.
# Lo demás (curvas de los términos del campo de fuerzas, paisaje de energía, recreaciones de exámenes) es ilustrativo.
# uso: python figs_T08.py PDBDIR OUTDIR (ANA_DIR con ana_T08.npz)
import sys, os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # noqa
P, O = sys.argv[1], sys.argv[2]; A = sys.argv[3] if len(sys.argv) > 3 else None
rng = np.random.default_rng(8)
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9, 'axes.spines.top': False, 'axes.spines.right': False})
BL, RD, GR, PU, OR, CY, GY = '#1f5fbf', '#d62728', '#2bb04a', '#7a3fc0', '#e08a00', '#18b4c8', '#8a8a8a'
TT = '#5a4630'
def save(f, n): f.savefig(f'{O}/{n}.png', dpi=200, bbox_inches='tight'); plt.close(f); print('ok', n)
SS = 'MQIFVKTLTGKTITLEVEPSDTIENVKAKIQDKEGIPPDQQRLIFAGKQLEDGRTLSDYNIQKESTLHLVLRLRGG'
def sscol(ax, *_):        # barra de estructura secundaria de la ubiquitina (1UBQ), DENTRO del eje y por debajo de los datos
    ylo, yhi = ax.get_ylim(); rg = yhi - ylo; ax.set_ylim(ylo - 0.12*rg, yhi)
    for a, b, c in [(1, 7, CY), (10, 17, CY), (23, 34, RD), (40, 45, CY), (48, 49, CY), (56, 59, RD), (66, 72, CY)]:
        ax.add_patch(plt.Rectangle((a - 0.5, ylo - 0.1*rg), b - a + 1, 0.055*rg, color=c, lw=0))
    ax.set_yticks([t for t in ax.get_yticks() if ylo <= t <= yhi])

# ---------- 1. escalas de tiempo de los movimientos y de las técnicas ----------
f, a = plt.subplots(figsize=(7.6, 3.3))
gr = np.linspace(0, 1, 256)[None, :]
a.imshow(gr, extent=(-15, 1, 0, 0.7), aspect='auto', cmap='plasma')
for x, s in [(-15, 'fs'), (-12, 'ps'), (-9, 'ns'), (-6, 'µs'), (-3, 'ms'), (0, 's')]: a.text(x + 1.5 if x < 0 else 0.5, 0.35, s, ha='center', va='center', color='w', fontsize=10, weight='bold')
mov = [(-14.5, -12.5, 'vibraciones de enlace', GY), (-12.5, -9.5, 'giro de cadenas laterales', OR), (-11.5, -8.5, 'lazos rápidos', GR), (-9.6, -7.6, 'giro global de la proteína (τc)', BL),
       (-8, -4, 'movimientos de dominios', PU), (-5.5, -2, 'catálisis · lazos lentos', RD), (-5, -1, 'giro de anillos aromáticos', '#b8860b'), (-3, 1, 'plegamiento', 'k')]
for k, (x1, x2, t, c) in enumerate(mov):
    y = -0.45 - 0.38*k; a.plot([x1, x2], [y, y], color=c, lw=3, solid_capstyle='butt')
    if x2 < -6: a.text(x2 + 0.2, y, t, ha='left', va='center', fontsize=7.8, color=c)
    else: a.text(x1 - 0.2, y, t, ha='right', va='center', fontsize=7.8, color=c)
tec = [(-12, -7, 'relajación R1, R2, NOE heteronuclear', BL), (-6, -2, 'R2 (Rex), dispersión CPMG', RD), (-3, 1, 'intercambio H/D', GR), (-15, -6, 'dinámica molecular (hoy ~ns–µs)', PU)]
for i, (x1, x2, t, c) in enumerate(tec):
    y = 1.05 + 0.42*i; a.annotate('', xy=(x2, y), xytext=(x1, y), arrowprops=dict(arrowstyle='<->', color=c, lw=1.6)); a.text((x1 + x2)/2, y + 0.06, t, ha='center', va='bottom', fontsize=7.8, color=c)
a.set_xlim(-15.3, 1.3); a.set_ylim(-3.6, 2.9); a.axis('off')
a.text(-15.2, 2.75, 'técnicas que lo miden', fontsize=8.5, color=TT, weight='bold'); a.text(-15.2, -0.15, 'movimientos', fontsize=8.5, color=TT, weight='bold', va='top')
save(f, 'f8_escalas')

# ---------- 2. factor B del cristal 1UBQ (real): cadena principal y cadenas laterales ----------
L = [l for l in open(f'{P}/1UBQ.pdb') if l.startswith('ATOM')]
res = sorted({int(l[22:26]) for l in L}); bb = {'N', 'CA', 'C', 'O'}
Bbb = [np.mean([float(l[60:66]) for l in L if int(l[22:26]) == r and l[12:16].strip() in bb]) for r in res]
Bsc = [np.mean([float(l[60:66]) for l in L if int(l[22:26]) == r and l[12:16].strip() not in bb] or [np.nan]) for r in res]
f, a = plt.subplots(figsize=(6.4, 2.9))
a.plot(res, Bsc, 'o-', color=OR, ms=3, lw=1.2, label='cadenas laterales'); a.plot(res, Bbb, 'o-', color=BL, ms=3, lw=1.4, label='cadena principal')
a.set_xlabel('residuo (ubiquitina, 1UBQ, 1,8 Å)'); a.set_ylabel('B (Å²)'); a.legend(frameon=False, fontsize=8, loc='upper left')
a.annotate('cola C-terminal\n(72–76): muy móvil', xy=(74, 41), xytext=(50, 50), fontsize=7.5, color=RD, arrowprops=dict(arrowstyle='->', color=RD))
a.annotate('lazo β1–β2\n(7–10)', xy=(9, 22), xytext=(24, 44), fontsize=7.5, color=GR, arrowprops=dict(arrowstyle='->', color=GR))
a.set_ylim(0, 65); sscol(a, -6.5, 2.2)
save(f, 'f8_bfac')

# ---------- 3. T1 por inversión–recuperación y T2 por eco de espín (CPMG) ----------
f, (a, b) = plt.subplots(1, 2, figsize=(6.8, 2.6))
tau = np.linspace(0, 5, 200); T1 = 1.0; M = 1 - 2*np.exp(-tau/T1)
a.plot(tau, M, color=GR, lw=2); a.axhline(0, color='#bbb', lw=0.8)
for t, c in [(0.05, RD), (0.69, OR), (1.6, BL), (4.5, PU)]: a.plot(t, 1 - 2*np.exp(-t/T1), 'o', color=c, ms=7, zorder=5)
a.annotate('cruce por 0 en\nτ = T₁·ln2', xy=(0.69, 0), xytext=(1.6, -0.75), fontsize=7.5, arrowprops=dict(arrowstyle='->'))
a.set_xlabel('τ (en unidades de T₁)'); a.set_ylabel('M$_z$ / M₀'); a.set_title('Inversión–recuperación (180°–τ–90°)', fontsize=9, color=TT)
t = np.linspace(0, 4, 200); b.plot(t, np.exp(-t/0.6), color=PU, lw=2, label='proteína grande (T₂ corto)'); b.plot(t, np.exp(-t/1.8), color=CY, lw=2, label='proteína pequeña / zona móvil')
for k in range(1, 9): b.plot(k*0.45, np.exp(-k*0.45/0.6), 'v', color=PU, ms=4); b.plot(k*0.45, np.exp(-k*0.45/1.8), 'v', color=CY, ms=4)
b.set_xlabel('tiempo de eco (n·2τ)'); b.set_ylabel('altura del eco'); b.legend(frameon=False, fontsize=7); b.set_title('CPMG: ecos sucesivos', fontsize=9, color=TT)
save(f, 'f8_t1t2')
# vectores de magnetización en inversión–recuperación (3D)
f = plt.figure(figsize=(7.4, 3.4)); ax = f.add_subplot(111, projection='3d')
for k, (t, c, lab) in enumerate([(0.05, RD, 'τ ≈ 0:\nM invertida'), (0.69, OR, 'τ = T₁·ln2:\nM$_z$ = 0'), (1.6, BL, 'τ ≈ 1,6·T₁'), (4.5, PU, 'τ ≫ T₁:\nM$_z$ = M₀')]):
    x = k*3.0; m = 1 - 2*np.exp(-t/T1); th = np.linspace(0, 2*np.pi, 60)
    ax.plot(x + 0.9*np.cos(th), 0.9*np.sin(th), 0, color='#9ab', lw=1); ax.quiver(x, 0, 0, 0, 0, 1.4*m if abs(m) > 0.05 else 0.001, color=c, lw=3, arrow_length_ratio=0.25)
    ax.text(x, 0, -2.3, lab, color=c, ha='center', va='top', fontsize=9)
ax.quiver(-1.6, 0, -1.2, 0, 0, 2.4, color='k', lw=1.2, arrow_length_ratio=0.12); ax.text(-1.6, 0, 1.45, 'B₀', fontsize=9)
ax.set_xlim(-2, 10); ax.set_ylim(-1.2, 1.2); ax.set_zlim(-2.4, 1.6); ax.set_box_aspect((12, 2.4, 4.0)); ax.view_init(14, -86); f.subplots_adjust(0, 0, 1, 1); ax.axis('off')
save(f, 'f8_t1_3d')

# ---------- 4. parámetro de orden S²: el N–H se mueve dentro de un cono ----------
f = plt.figure(figsize=(6.0, 3.0))
for k, (S2, c, lab) in enumerate([(0.88, BL, 'S² ≈ 0,9: N–H rígido\n(hélice o lámina)'), (0.45, RD, 'S² ≈ 0,4: N–H muy móvil\n(lazo, extremo)')]):
    ax = f.add_subplot(1, 2, k + 1, projection='3d'); cth = (np.sqrt((2*np.sqrt(S2) + 0.25)) - 0.5)   # cos θ del cono: S = cosθ(1+cosθ)/2
    th0 = np.arccos(np.clip(cth, -1, 1)); u = np.linspace(0, 2*np.pi, 50); h = np.linspace(0, 1.3, 2)
    U, Hh = np.meshgrid(u, h); ax.plot_surface(Hh*np.tan(th0)*np.cos(U), Hh*np.tan(th0)*np.sin(U), Hh, color=c, alpha=0.18, lw=0)
    for i in range(14):
        a1 = rng.uniform(0, 2*np.pi); t1 = th0*np.sqrt(rng.uniform(0, 1)); v = np.array([np.sin(t1)*np.cos(a1), np.sin(t1)*np.sin(a1), np.cos(t1)])
        ax.plot([0, 1.25*v[0]], [0, 1.25*v[1]], [0, 1.25*v[2]], color=c, alpha=0.35, lw=1)
    ax.scatter([0], [0], [0], s=160, color='#3050f8'); ax.scatter([0], [0], [1.3], s=70, color='#e6e6e6', edgecolor='#888')
    ax.text(0.12, 0, -0.12, 'N', fontsize=9); ax.text(0.15, 0, 1.38, 'H', fontsize=9)
    ax.set_xlim(-1, 1); ax.set_ylim(-1, 1); ax.set_zlim(-0.1, 1.5); ax.view_init(14, 30); ax.axis('off'); ax.set_title(lab, color=c, fontsize=9)
save(f, 'f8_s2cono')

# ---------- 5. intercambio µs–ms: R2 = R2int + Rex y dispersión CPMG ----------
f, (a, b) = plt.subplots(1, 2, figsize=(6.9, 2.7), gridspec_kw={'width_ratios': [1.6, 1]})
r = np.arange(1, 77); R2 = 6.5 + rng.normal(0, 0.35, 76); R2[70:] -= np.linspace(0, 3.5, 6); Rex = np.zeros(76)
for c0, h in [(23, 6), (25, 4), (54, 7), (70, 3)]: Rex[c0 - 1] += h
a.bar(r, R2, color=GY, width=0.8, label='R₂ intrínseca'); a.bar(r, Rex, bottom=R2, color=RD, width=0.8, label='R$_{ex}$ (intercambio)')
a.set_xlabel('residuo'); a.set_ylabel('R₂ (s⁻¹)'); a.legend(frameon=False, fontsize=7.5, loc='upper left'); a.set_ylim(0, 16)
nu = np.linspace(30, 1000, 200); kex = 2000.0; dw = 2*np.pi*100; pa = 0.95
def r2eff(nu, Rex0): tcp = 1/(4*nu); return 6.5 + Rex0*(1 - (4*nu/kex)*np.tanh(kex/(4*nu)))
b.plot(nu, r2eff(nu, pa*(1 - pa)*dw**2/kex), color=RD, lw=2, label='residuo con intercambio'); b.plot(nu, 6.5 + 0*nu, color=GY, lw=2, label='residuo sin intercambio')
b.set_xlabel('ν$_{CPMG}$ (Hz)'); b.set_ylabel('R₂ efectiva (s⁻¹)'); b.legend(frameon=False, fontsize=7); b.set_title('dispersión de relajación', fontsize=9, color=TT)
save(f, 'f8_rex')

# ---------- 6. términos del campo de fuerzas ----------
f, ax = plt.subplots(1, 5, figsize=(9.6, 2.2))
x = np.linspace(0.8, 1.9, 100); ax[0].plot(x, 300*(x - 1.33)**2, color=BL, lw=2); ax[0].set_title('enlace\nK$_r$(r − r$_{eq}$)²', fontsize=8.5, color=BL); ax[0].set_xlabel('r (Å)')
x = np.linspace(90, 150, 100); ax[1].plot(x, 0.02*(x - 120)**2, color=GR, lw=2); ax[1].set_title('ángulo\nK$_θ$(θ − θ$_{eq}$)²', fontsize=8.5, color=GR); ax[1].set_xlabel('θ (°)')
x = np.linspace(-180, 180, 300); ax[2].plot(x, 1.5*(1 + np.cos(np.radians(3*x))) + 0.8*(1 + np.cos(np.radians(x))), color=PU, lw=2); ax[2].set_title('torsión\n(V$_n$/2)[1 + cos(nφ − γ)]', fontsize=8.5, color=PU); ax[2].set_xlabel('φ (°)'); ax[2].set_xticks([-180, 0, 180])
x = np.linspace(3.0, 8, 200); s = 3.4; e = 0.25; ax[3].plot(x, 4*e*((s/x)**12 - (s/x)**6), color=OR, lw=2); ax[3].set_ylim(-0.35, 0.6); ax[3].axhline(0, color='#bbb', lw=0.7); ax[3].set_title('van der Waals (LJ)\nA/R¹² − B/R⁶', fontsize=8.5, color=OR); ax[3].set_xlabel('R (Å)')
x = np.linspace(2.5, 12, 200); ax[4].plot(x, 332*0.5*0.5/(4*x), color=RD, lw=2, label='+ +'); ax[4].plot(x, -332*0.5*0.5/(4*x), color=RD, lw=2, ls='--', label='+ −'); ax[4].axhline(0, color='#bbb', lw=0.7); ax[4].set_title('electrostática\nq$_i$q$_j$ / εR', fontsize=8.5, color=RD); ax[4].set_xlabel('R (Å)'); ax[4].legend(frameon=False, fontsize=7)
for a in ax: a.set_yticks([]); a.tick_params(labelsize=7)
ax[0].set_ylabel('energía')
save(f, 'f8_ff')

# ---------- 7. minimización y Monte Carlo en un paisaje de energía ----------
def Ef(x): return 0.6*np.sin(3*x) + 0.15*(x - 1.2)**2 + 0.25*np.sin(7*x + 1)
x = np.linspace(-2.5, 3.5, 600); E = Ef(x)
f, a = plt.subplots(figsize=(5.4, 2.8)); a.plot(x, E, color='k', lw=1.6)
x0 = -1.9; p = [x0]
for i in range(200): g = (Ef(p[-1] + 1e-4) - Ef(p[-1] - 1e-4))/2e-4; p.append(p[-1] - 0.02*g)
p = np.array(p); a.plot(p[::8], Ef(p[::8]), 'o', color=RD, ms=4); a.plot(x0, Ef(x0), 'o', color=RD, ms=9)
a.annotate('minimización: baja\ny se queda en un\nmínimo LOCAL', xy=(p[-1], Ef(p[-1])), xytext=(-2.4, E.max() + 0.55), fontsize=7.5, color=RD, arrowprops=dict(arrowstyle='->', color=RD))
xm = [x0]; T = 0.5
for i in range(3000):
    xn = xm[-1] + rng.normal(0, 0.25)
    if -2.5 < xn < 3.5 and (Ef(xn) < Ef(xm[-1]) or rng.random() < np.exp(-(Ef(xn) - Ef(xm[-1]))/T)): xm.append(xn)
    T = max(0.03, T*0.999)
xm = np.array(xm); a.plot(xm[::60], Ef(xm[::60]) + 0.06, '.', color=GR, ms=4); gi = x[np.argmin(E)]
a.annotate('Monte Carlo–Metrópolis:\nsalta barreras y\nencuentra el GLOBAL', xy=(gi, Ef(gi)), xytext=(0.9, E.max() + 0.55), fontsize=7.5, color=GR, arrowprops=dict(arrowstyle='->', color=GR))
a.set_xlabel('espacio de conformaciones'); a.set_ylabel('energía potencial'); a.set_xticks([]); a.set_yticks([]); a.set_ylim(E.min() - 0.2, E.max() + 1.4)
save(f, 'f8_paisaje')
f = plt.figure(figsize=(5.2, 3.6)); ax = f.add_subplot(111, projection='3d')
X, Y = np.meshgrid(np.linspace(-3, 3, 90), np.linspace(-3, 3, 90))
Z = 0.08*(X**2 + Y**2) - 1.2*np.exp(-((X - 1.6)**2 + (Y - 1.2)**2)/0.5) - 0.8*np.exp(-((X + 1.2)**2 + (Y + 0.6)**2)/0.4) - 0.5*np.exp(-((X + 0.3)**2 + (Y - 1.8)**2)/0.3) + 0.15*np.sin(2*X)*np.cos(2*Y)
ax.plot_surface(X, Y, Z, cmap='viridis', alpha=0.75, lw=0, rstride=2, cstride=2)
def Z2(x, y): return 0.08*(x**2 + y**2) - 1.2*np.exp(-((x - 1.6)**2 + (y - 1.2)**2)/0.5) - 0.8*np.exp(-((x + 1.2)**2 + (y + 0.6)**2)/0.4) - 0.5*np.exp(-((x + 0.3)**2 + (y - 1.8)**2)/0.3) + 0.15*np.sin(2*x)*np.cos(2*y)
pt = [np.array([-2.6, -2.2])]
for i in range(400):
    g = np.array([(Z2(pt[-1][0] + 1e-4, pt[-1][1]) - Z2(pt[-1][0] - 1e-4, pt[-1][1]))/2e-4, (Z2(pt[-1][0], pt[-1][1] + 1e-4) - Z2(pt[-1][0], pt[-1][1] - 1e-4))/2e-4]); pt.append(pt[-1] - 0.05*g)
pt = np.array(pt); ax.plot(pt[:, 0], pt[:, 1], Z2(pt[:, 0], pt[:, 1]) + 0.05, color=RD, lw=3); ax.scatter(*pt[0], Z2(*pt[0]) + 0.05, color=RD, s=50)
ax.scatter(1.6, 1.2, Z2(1.6, 1.2) + 0.08, color=GR, s=80, marker='*')
f.text(0.5, 0.96, 'línea roja: la minimización baja al mínimo local (atrapada)', color=RD, fontsize=8.5, ha='center')
f.text(0.5, 0.91, 'estrella verde: el mínimo global', color=GR, fontsize=8.5, ha='center')
ax.set_xticks([]); ax.set_yticks([]); ax.set_zticks([]); ax.set_xlabel('conformación 1', labelpad=-10); ax.set_ylabel('conformación 2', labelpad=-10); ax.set_zlabel('energía', labelpad=-10); ax.view_init(38, -60)
save(f, 'f8_paisaje3d')

# ---------- 8. integración de Newton: paso de tiempo (oscilador de un enlace C–H) ----------
def verlet(dt, n):
    k, m = 1.0, 1.0; x, v = 1.0, 0.0; X, Ee = [], []
    for i in range(n):
        a1 = -k*x/m; x = x + v*dt + 0.5*a1*dt**2; a2 = -k*x/m; v = v + 0.5*(a1 + a2)*dt; X.append(x); Ee.append(0.5*m*v**2 + 0.5*k*x**2)
    return np.arange(1, n + 1)*dt, np.array(X), np.array(Ee)
f, (a, b) = plt.subplots(1, 2, figsize=(6.8, 2.5))
tt = np.linspace(0, 20, 400); a.plot(tt, np.cos(tt), color='#bbb', lw=4, label='solución exacta')
for dt, c, lab in [(0.2, BL, 'Δt pequeño (≈ 1 fs)'), (2.1, RD, 'Δt demasiado grande: «explota»')]:
    t1, X1, E1 = verlet(dt, int(20/dt)); a.plot(t1, X1, 'o-', color=c, ms=3, lw=1.2, label=lab); b.plot(t1, E1, 'o-', color=c, ms=3, lw=1.2)
a.set_ylim(-3, 3); a.set_xlabel('tiempo'); a.set_ylabel('posición del átomo'); f.legend(*a.get_legend_handles_labels(), frameon=False, fontsize=7.5, loc='upper center', bbox_to_anchor=(0.5, -0.06), ncol=3)
b.set_xlabel('tiempo'); b.set_ylabel('energía total'); b.set_title('la energía debe conservarse', fontsize=9, color=TT); b.set_ylim(0, 3); a.set_xlim(0, 20); b.set_xlim(0, 20)
save(f, 'f8_dt')

# ---------- 9. control de temperatura (baño de Berendsen) ----------
f, a = plt.subplots(figsize=(4.4, 2.5)); t = np.linspace(0, 10, 300)
for tau, c in [(0.3, RD), (1.5, OR), (4, BL)]:
    a.plot(t, 300 - 200*np.exp(-t/tau) + rng.normal(0, 3, 300), color=c, lw=1.2, label=f'τ = {tau} ps')
a.axhline(300, color='k', ls='--', lw=0.8, label='T₀ del baño')
a.set_xlabel('tiempo (ps)'); a.set_ylabel('T del sistema (K)'); a.legend(frameon=False, fontsize=7.5, loc='lower right')
a.set_title('dT/dt = (T₀ − T)/τ : reescalado λ de velocidades', fontsize=8.5, color=TT)
save(f, 'f8_berendsen')

# ---------- 10. recreación del examen Dic19-3.1 (ILUSTRATIVA) ----------
f, (a, b) = plt.subplots(1, 2, figsize=(6.9, 2.6)); t = np.linspace(0, 40, 800)
r1 = 8*(1 - np.exp(-t/8)) + rng.normal(0, 0.25, 800); r1[t > 24] = 8 + rng.normal(0, 0.25, (t > 24).sum())
r2 = 2.1*(1 - np.exp(-t/1.0)) + rng.normal(0, 0.12, 800)
a.plot(t, r1, color=RD, lw=1, label='cristal silvestre (2,5 Å; R 0,27)'); a.plot(t, r2, color=BL, lw=1, label='modelo desde C45S (1,5 Å; R 0,22)')
a.axvline(24, color=RD, ls=':', lw=1); a.axvline(3, color=BL, ls=':', lw=1); a.set_xlabel('tiempo (ns)'); a.set_ylabel('RMSD (Å)'); a.legend(frameon=False, fontsize=7, loc='lower center', bbox_to_anchor=(1.1, 1.0), ncol=2); a.set_ylim(0, 9.5)
g1 = 17 + 3*(1 - np.exp(-t/8)) + rng.normal(0, 0.15, 800); g2 = 17 + rng.normal(0, 0.12, 800)
b.plot(t, g1, color=RD, lw=1); b.plot(t, g2, color=BL, lw=1); b.set_xlabel('tiempo (ns)'); b.set_ylabel('R$_g$ (Å)'); b.text(30, 18.7, '+3 Å', color=RD); b.text(30, 17.4, 'no cambia', color=BL)
save(f, 'f8_dic19')
f, a = plt.subplots(figsize=(5.6, 2.4)); r = np.arange(1, 141); base = 0.6 + 0.5*np.abs(np.sin(r/7)) + rng.normal(0, 0.08, 140); base[:4] += 1.5; base[-4:] += 1.8
mut = base + 1.8*np.exp(-((r - 31)/4.0)**2)
a.plot(r, base, color=BL, lw=1.4, label='silvestre'); a.plot(r, mut, color=RD, lw=1.4, label='E31A'); a.axvspan(25, 37, color=RD, alpha=0.08)
a.text(31, 3.3, 'lazo del sitio\ndel ión (E31)', ha='center', fontsize=7.5, color=RD); a.set_xlabel('residuo'); a.set_ylabel('RMSF (Å)'); a.legend(frameon=False, fontsize=7.5); a.set_ylim(0, 4)
save(f, 'f8_dic19_rmsf')

if not A or not os.path.exists(f'{A}/ana_T08.npz'): sys.exit()
# ======================= gráficas de la DINÁMICA REAL de la ubiquitina =======================
R = np.load(f'{A}/ana_T08.npz')
f, (a, b) = plt.subplots(1, 2, figsize=(6.9, 2.6))
a.plot(R['t300']/1000, R['rmsd300'], color=BL, lw=1, label='300 K'); a.plot(R['t450']/1000, R['rmsd450'], color=RD, lw=1, label='450 K')
a.set_xlabel('tiempo (ns)'); a.set_ylabel('RMSD Cα (Å)'); f.legend(*a.get_legend_handles_labels(), frameon=False, fontsize=8, loc='upper center', bbox_to_anchor=(0.5, 0.0), ncol=2); a.set_title('RMSD frente a la estructura de partida', fontsize=9, color=TT)
b.plot(R['t300']/1000, R['rg300'], color=BL, lw=1); b.plot(R['t450']/1000, R['rg450'], color=RD, lw=1); b.set_xlabel('tiempo (ns)'); b.set_ylabel('R$_g$ (Å)'); b.set_title('radio de giro', fontsize=9, color=TT)
save(f, 'f8_rmsd')
f, a = plt.subplots(figsize=(6.4, 2.7)); r = np.arange(1, 77)
a.plot(r, R['rmsf300'], 'o-', color=BL, ms=3, lw=1.3, label='RMSF de la dinámica (300 K)'); a.plot(r, R['rmsf_b'], 's--', color=OR, ms=2.5, lw=1, label='RMSF a partir de B del cristal')
cc = np.corrcoef(R['rmsf300'][:70], R['rmsf_b'][:70])[0, 1]
a.set_xlabel('residuo'); a.set_ylabel('RMSF (Å)'); a.legend(frameon=False, fontsize=7.5, loc='upper left', title=f'correlación r = {cc:.2f} (residuos 1–70)'.replace('.', ','), title_fontsize=7.5); a.set_ylim(0, None); sscol(a)
save(f, 'f8_rmsf')
# model-free: R1, R2, NOE a 600 MHz con el S² de la dinámica, τc = 4,1 ns, τe = 50 ps
s2 = np.clip(R['s2'], 0.05, 1); rs = R['s2res']; tc, te = 4.1e-9, 50e-12; gH, gN = 2.675e8, -2.713e7; B0 = 14.1
wH, wN = -gH*B0, -gN*B0; mu0, hb = 4*np.pi*1e-7, 1.0546e-34; d = mu0*hb*gH*gN/(4*np.pi*(1.02e-10)**3); c = wN*(-160e-6)/np.sqrt(3)
def J(w): tt = 1/(1/tc + 1/te); return 0.4*(s2*tc/(1 + (w*tc)**2) + (1 - s2)*tt/(1 + (w*tt)**2))
R1 = d**2/4*(J(wH - wN) + 3*J(wN) + 6*J(wH + wN)) + c**2*J(wN); R2 = d**2/8*(4*J(0) + J(wH - wN) + 3*J(wN) + 6*J(wH) + 6*J(wH + wN)) + c**2/6*(4*J(0) + 3*J(wN))
NOE = 1 + d**2/(4*R1)*(gH/gN)*(6*J(wH + wN) - J(wH - wN))
f, ax = plt.subplots(4, 1, figsize=(7.4, 4.6), sharex=True)
for a, y, c, lab in [(ax[0], s2, PU, 'S²'), (ax[1], R1, GR, 'R₁ (s⁻¹)'), (ax[2], R2, BL, 'R₂ (s⁻¹)'), (ax[3], NOE, RD, '¹⁵N{¹H} NOE')]:
    a.plot(rs, y, 'o', color=c, ms=3.5); a.set_ylabel(lab, color=c)
ax[3].axhline(0.65, color='#aaa', ls=':', lw=0.8); ax[3].text(1.01, 0.65, '← por debajo de 0,65:\n  zona flexible (ps–ns)', transform=ax[3].get_yaxis_transform(), fontsize=7.5, va='center'); ax[3].set_xlabel('residuo'); sscol(ax[3], -0.75, 0.08)
save(f, 'f8_modelfree')
# PCA y DCCM
f, ax = plt.subplots(1, 3, figsize=(9.0, 2.7), gridspec_kw={'width_ratios': [0.8, 1, 1]})
w = R['pca_w']; ax[0].plot(np.arange(1, 11), w[:10]/w.sum()*100 if False else w[:10], 'o-', color=PU); ax[0].set_xlabel('componente'); ax[0].set_ylabel('autovalor (Å²)'); ax[0].set_title('pocos modos dominan', fontsize=9, color=TT)
p = R['pca_p']; sc = ax[1].scatter(p[:, 0], p[:, 1], c=R['t300'][:len(p)]/1000, cmap='viridis', s=6); ax[1].set_xlabel('PC1 (Å)'); ax[1].set_ylabel('PC2 (Å)'); ax[1].set_title('proyección de la trayectoria', fontsize=9, color=TT)
cb = f.colorbar(sc, ax=ax[1], fraction=0.05); cb.set_label('tiempo (ns)', fontsize=7.5)
im = ax[2].imshow(R['dccm'], cmap='RdBu_r', vmin=-1, vmax=1, origin='lower', extent=(0.5, 76.5, 0.5, 76.5)); ax[2].set_xlabel('residuo'); ax[2].set_ylabel('residuo'); ax[2].set_title('correlación de movimientos', fontsize=9, color=TT)
f.colorbar(im, ax=ax[2], fraction=0.05); f.subplots_adjust(wspace=0.75)
save(f, 'f8_pca')
# estructura secundaria frente al tiempo (DSSP) a 450 K
code = {'H': 0, 'G': 1, 'I': 1, 'E': 2, 'B': 3, 'T': 4, 'S': 5, ' ': 6, 'NA': 6}
from matplotlib.colors import ListedColormap
cm = ListedColormap([RD, '#f08080', CY, '#7fd3e0', '#f2c200', '#e6e6a0', '#ffffff'])
f, ax = plt.subplots(1, 2, figsize=(7.4, 2.8), sharey=True)
for a, T, tl in [(ax[0], '300', '300 K'), (ax[1], '450', '450 K')]:
    M = np.vectorize(lambda s: code.get(s, 6))(R[f'dssp{T}']); a.imshow(M, aspect='auto', cmap=cm, vmin=0, vmax=6, origin='lower', extent=(0.5, 76.5, 0, R[f't{T}'][-1]/1000), interpolation='nearest')
    a.set_xlabel('residuo'); a.set_title(tl, fontsize=9, color=RD if T == '450' else BL)
ax[0].set_ylabel('tiempo (ns)')
for lab, c in [('hélice α', RD), ('hélice 3₁₀', '#f08080'), ('lámina β', CY), ('giro', '#f2c200')]: ax[1].plot([], [], 's', color=c, label=lab)
ax[1].legend(frameon=False, fontsize=7, loc='center left', bbox_to_anchor=(1.0, 0.5))
save(f, 'f8_dssp')
f, a = plt.subplots(figsize=(5.0, 2.4))
a.plot(R['t300']/1000, R['sb300'], color=BL, lw=1, label='300 K'); a.plot(R['t450']/1000, R['sb450'], color=RD, lw=1, label='450 K'); a.axhline(4, color='#999', ls=':', lw=0.8)
a.text(0.01, 4.2, 'puente salino formado (< 4 Å)', fontsize=7.5); a.set_xlabel('tiempo (ns)'); a.set_ylabel('distancia K27–D52 (Å)'); a.legend(frameon=False, fontsize=7.5)
save(f, 'f8_sb')
