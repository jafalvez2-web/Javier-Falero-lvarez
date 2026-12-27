# Gráficas del Tema 9 (estabilidad y plegamiento). Las curvas de desnaturalización, DSC, curva de estabilidad, cinética,
# Chevron y Φ se calculan con los modelos de las diapositivas (dos y tres estados, Gibbs-Helmholtz, Eyring) y valores típicos.
# El orden de contacto se CALCULA sobre estructuras reales del PDB; las velocidades de plegamiento son aproximadas (Plaxco 1998).
# Los factores de protección H/D se estiman a partir de los puentes de H y el enterramiento reales de CI2 (2CI2).
# uso: python figs_T09.py PDBDIR OUTDIR
import sys, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # noqa
P, O = sys.argv[1], sys.argv[2]
rng = np.random.default_rng(9)
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9, 'axes.spines.top': False, 'axes.spines.right': False})
BL, RD, GR, PU, OR, CY, GY, GD = '#1f5fbf', '#d62728', '#2bb04a', '#7a3fc0', '#e08a00', '#18b4c8', '#8a8a8a', '#b8860b'
TT = '#5a4630'; R = 8.314e-3
def save(f, n): f.savefig(f'{O}/{n}.png', dpi=200, bbox_inches='tight'); plt.close(f); print('ok', n)
def fN(dG, m, x, T=298.0):  # fracción nativa, dos estados: ΔG_D(x) = ΔG_H2O − m·x
    K = np.exp(-(dG - m*x)/(R*T)); return 1/(1 + K)

# ---------- 1. experimento de Anfinsen (actividad) ----------
f, a = plt.subplots(figsize=(6.6, 2.9))
pasos = ['nativa', '+ urea\n+ β-mercapto', 'quitar urea\ny después\nel β-mercapto', 'quitar β-mercapto\n(oxidar) en urea\ny después la urea']
act = [100, 0, 95, 1]; col = [BL, RD, BL, RD]
a.bar(range(4), act, color=col, width=0.6)
for i, v in enumerate(act): a.text(i, v + 3, f'{v} %', ha='center', fontsize=9, color=col[i], weight='bold')
a.set_xticks(range(4)); a.set_xticklabels(pasos, fontsize=7.8); a.set_ylabel('actividad enzimática (%)'); a.set_ylim(0, 118)
a.text(3, 22, 'S–S mal emparejados\n(105 formas posibles,\nsolo 1 nativa)', ha='center', fontsize=7.5, color=RD)
save(f, 'f9_anfinsen')

# ---------- 2. dos estados y tres estados frente a [urea] ----------
x = np.linspace(0, 8, 300)
f, (a, b) = plt.subplots(1, 2, figsize=(7.6, 2.9))
for dG, m, c, l in [(20, 6, BL, 'silvestre: ΔG = 20 kJ/mol'), (12, 6, RD, 'mutante: ΔG = 12 kJ/mol')]:
    a.plot(x, fN(dG, m, x), color=c, lw=2, label=l); cm = dG/m; a.plot([cm, cm], [0, 0.5], ':', color=c); a.text(cm + (0.35 if dG > 15 else -0.35), -0.1, f'C$_m$ = {cm:.1f} M', ha='left' if dG > 15 else 'right', fontsize=7.5, color=c)
a.axhline(0.5, color=GY, lw=0.6, ls='--'); a.set_xlabel('[urea] (M)'); a.set_ylabel('fracción nativa f$_N$'); a.set_ylim(-0.17, 1.05); a.legend(frameon=False, fontsize=7.3, loc='upper right'); a.set_title('dos estados: N ⇌ D', fontsize=9, color=TT)
# tres estados N ⇌ I ⇌ D
G1, m1, G2, m2 = 14, 7, 18, 4          # N→I y I→D
K1 = np.exp(-(G1 - m1*x)/(R*298)); K2 = np.exp(-(G2 - m2*x)/(R*298)); Z = 1 + K1 + K1*K2
pN, pI, pD = 1/Z, K1/Z, K1*K2/Z
b.plot(x, pN, color=GR, lw=2, label='N'); b.plot(x, pI, color=OR, lw=2, label='I (intermediario)'); b.plot(x, pD, color=RD, lw=2, label='D')
b.plot(x, pN + 0.0, color=GR, lw=0); b.set_xlabel('[urea] (M)'); b.set_ylabel('población'); b.legend(frameon=False, fontsize=7.5, loc='upper center', bbox_to_anchor=(0.5, -0.22), ncol=3); b.set_title('tres estados: N ⇌ I ⇌ D', fontsize=9, color=TT)
save(f, 'f9_estados')

# ---------- 3. espectros de fluorescencia y de CD frente a [urea] (como la diapositiva) ----------
wl = np.linspace(300, 420, 200); wc = np.linspace(195, 250, 200)
f, (a, b, c) = plt.subplots(1, 3, figsize=(8.4, 2.7))
cmap = plt.get_cmap('coolwarm')
for i, u in enumerate([0, 1, 2, 2.5, 3, 3.5, 4, 6]):
    fn = fN(20, 6, u); col = cmap(i/7)
    em = fn*620*np.exp(-((wl - 335)/24)**2) + (1 - fn)*330*np.exp(-((wl - 352)/28)**2)
    a.plot(wl, em, color=col, lw=1.3)
    cdN = -9*np.exp(-((wc - 209)/6)**2) - 8*np.exp(-((wc - 222)/7)**2) + 22*np.exp(-((wc - 192)/5)**2)
    cdD = -14*np.exp(-((wc - 198)/5)**2) + 0.5
    b.plot(wc, fn*cdN + (1 - fn)*cdD, color=col, lw=1.3)
a.set_xlabel('λ de emisión (nm)'); a.set_ylabel('fluorescencia (u.a.)'); a.set_title('fluorescencia del Trp', fontsize=9, color=TT)
a.text(0.5, -0.36, '0 M (azul): λ$_{máx}$ 335 nm\n6 M (rojo): 352 nm, Trp expuesto al agua', transform=a.transAxes, ha='center', va='top', fontsize=7)
b.axhline(0, color=GY, lw=0.5); b.set_xlabel('λ (nm)'); b.set_ylabel('[θ] (×10³ deg cm² dmol⁻¹)'); b.set_title('CD en el UV lejano', fontsize=9, color=TT)
b.text(0.5, -0.36, '0 M (azul): mínimos a 208 y 222 nm (hélice)\n6 M (rojo): ovillo, mínimo hacia 198 nm', transform=b.transAxes, ha='center', va='top', fontsize=7)
xx = np.linspace(0, 7, 30); y1 = fN(20, 6, xx) + rng.normal(0, 0.02, 30); y2 = fN(20, 6, xx) + rng.normal(0, 0.02, 30)
c.plot(xx, y1, 'o', ms=3.5, color=BL, label='fluorescencia (335 nm)'); c.plot(xx, y2, 's', ms=3, mfc='none', color=PU, label='CD (222 nm)'); c.plot(x, fN(20, 6, x), color='k', lw=1)
c.set_xlabel('[urea] (M)'); c.set_ylabel('fracción nativa'); c.legend(frameon=False, fontsize=7, loc='upper center', bbox_to_anchor=(0.5, -0.36)); c.set_title('las dos coinciden: dos estados', fontsize=9, color=TT)
f.tight_layout(w_pad=1.2); save(f, 'f9_espectros')

# ---------- 4. de la curva a ΔG: K, extrapolación lineal y valor m ----------
xx = np.linspace(0.2, 6.8, 34); Y = 1.0*fN(20, 6, xx) + 0.0 + rng.normal(0, 0.015, 34)   # señal normalizada (Y_F = 1, Y_UF = 0)
f, (a, b) = plt.subplots(1, 2, figsize=(7.6, 2.9))
a.plot(xx, Y, 'o', ms=3.5, color=BL); a.plot(x, fN(20, 6, x), color=BL, lw=1)
a.axhspan(0.1, 0.9, color=OR, alpha=0.12); a.text(0.3, 0.55, 'zona útil\n(10–90 %)', fontsize=7.5, color=OR)
a.set_xlabel('[urea] (M)'); a.set_ylabel('señal normalizada'); a.text(4.2, 0.85, 'K = (Y$_F$ − Y)/(Y − Y$_{UF}$)\nΔG = −RT·ln K', fontsize=8, color=TT)
sel = (Y > 0.1) & (Y < 0.9); K = (1 - Y[sel])/(Y[sel] - 0); dG = -R*298*np.log(K)
p = np.polyfit(xx[sel], dG, 1)
b.plot(xx[sel], dG, 'o', ms=4, color=BL); xl = np.linspace(0, 5, 10); b.plot(xl, np.polyval(p, xl), '--', color=RD)
b.plot(0, p[1], 'o', ms=7, color=RD); b.annotate(f'ΔG$_{{H_2O}}$ ≈ {p[1]:.0f} kJ/mol\n(estabilidad sin urea)', xy=(0, p[1]), xytext=(0.5, p[1] + 2), fontsize=7.8, color=RD)
b.annotate(f'pendiente = −m\nm ≈ {-p[0]:.1f} kJ mol⁻¹ M⁻¹\n(∝ superficie que\nse expone al desplegar)', xy=(2.4, np.polyval(p, 2.4)), xytext=(3.2, 9), fontsize=7.5, color=PU, arrowprops=dict(arrowstyle='->', color=PU))
b.axhline(0, color=GY, lw=0.6); cm = -p[1]/p[0]; b.plot(cm, 0, 'o', color=OR); b.text(cm + 0.25, 1.2, f'C$_m$ = {cm:.1f} M (ΔG = 0)', ha='left', fontsize=7.5, color=OR)
b.set_xlabel('[urea] (M)'); b.set_ylabel('ΔG$_D$ (kJ/mol)'); b.set_ylim(-6, 24)
save(f, 'f9_dG')

# ---------- 5. desnaturalización térmica: líneas base y desplazamiento de Tm ----------
T = np.linspace(280, 380, 300)
def fNT(T, Tm, dH, dCp=0): dG = dH*(1 - T/Tm) + dCp*(T - Tm - T*np.log(T/Tm)); return 1/(1 + np.exp(-dG/(R*T)))
f, (a, b) = plt.subplots(1, 2, figsize=(7.6, 2.9))
YF = 200 - 0.6*(T - 280); YU = 120 - 0.5*(T - 280); fn = fNT(T, 335, 350)
Ys = fn*YF + (1 - fn)*YU + rng.normal(0, 1.2, T.size)
a.plot(T, Ys, '.', ms=2.5, color=BL); a.plot(T, YF, '--', color=GR, lw=1); a.plot(T, YU, '--', color=RD, lw=1)
a.lines[1].set_label('línea base del nativo Y$_F$'); a.lines[2].set_label('línea base del desplegado Y$_{UF}$')
a.axvline(335, color=GY, ls=':', lw=1, label='T$_m$ (K = 1)'); a.legend(frameon=False, fontsize=7, loc='upper center', bbox_to_anchor=(0.5, -0.22))
a.set_xlabel('T (K)'); a.set_ylabel('fluorescencia (u.a.)'); a.set_title('la señal tiene dos líneas base', fontsize=9, color=TT)
b.plot(T - 273, fNT(T, 335, 350), color=BL, lw=2, label='proteína sola (apo)'); b.plot(T - 273, fNT(T, 352, 420), color=RD, lw=2, label='con ligando unido (holo)')
b.axhline(0.5, color=GY, ls='--', lw=0.6); b.annotate('', xy=(79, 0.5), xytext=(62, 0.5), arrowprops=dict(arrowstyle='->', color=RD, lw=1.5)); b.text(30, 0.56, 'ΔT$_m$ ≈ +17 °C →', fontsize=7.8, color=RD)
b.set_xlabel('T (°C)'); b.set_ylabel('fracción nativa'); b.legend(frameon=False, fontsize=7.5, loc='upper center', bbox_to_anchor=(0.5, -0.22), ncol=2); b.set_title('un ligando que se une al nativo lo estabiliza', fontsize=9, color=TT)
save(f, 'f9_termica')

# ---------- 6. DSC: termograma, ΔH, Tm, ΔCp; y reversible frente a irreversible ----------
def cp_two(T, Tm, dH, dCp, CpN):
    K = np.exp(-(dH*(1 - T/Tm) + dCp*(T - Tm - T*np.log(T/Tm)))/(R*T)); fD = K/(1 + K)
    dHT = dH + dCp*(T - Tm); exc = dHT**2/(R*T**2)*fD*(1 - fD)
    return CpN + dCp*fD + exc, CpN + 0*T, CpN + dCp + 0*T, fD
T = np.linspace(300, 375, 500); Cp, bN, bD, fD = cp_two(T, 345, 420, 6, 20)
f, (a, b) = plt.subplots(1, 2, figsize=(7.8, 3.0))
base = bN + 6*fD
a.plot(T - 273, Cp, color=RD, lw=2); a.fill_between(T - 273, base, Cp, color=RD, alpha=0.18); a.plot(T - 273, bN, '--', color=GR, lw=1); a.plot(T - 273, bD, '--', color=BL, lw=1)
a.text(28, 21.5, 'C$_p$ del nativo', fontsize=7.5, color=GR); a.text(28, 27.5, 'C$_p$ del desplegado', fontsize=7.5, color=BL)
a.annotate('', xy=(97, 26), xytext=(97, 20), arrowprops=dict(arrowstyle='<->', color=PU)); a.text(98, 22.5, 'ΔC$_p$', fontsize=8, color=PU)
a.annotate('área = ΔH', xy=(70, 35), xytext=(40, 42), fontsize=8.5, color=RD, weight='bold', arrowprops=dict(arrowstyle='->', color=RD)); a.axvline(72, color=GY, ls=':', lw=1); a.text(78, 66, 'T$_m$ (máximo)', fontsize=7.5, color=GY)
a.set_xlabel('T (°C)'); a.set_ylabel('C$_p$ (kJ mol⁻¹ K⁻¹)'); a.set_title('despliegue reversible en dos estados', fontsize=9, color=TT)
Cp2 = Cp.copy(); b.plot(T - 273, Cp - 20, color=RD, lw=2, label='1.ª subida'); b.plot(T - 273, (Cp - 20)*0.92 + rng.normal(0, 0.15, T.size), color=RD, lw=1, ls='--', label='2.ª subida: reversible')
irr = (Cp - 20)*np.where(T < 349, 1, np.exp(-(T - 349)/3)) - 18/(1 + np.exp(-(T - 352)/2.0)) + 0.0
b.plot(T - 273, irr - 4, color=GY, lw=2, label='irreversible (agrega)'); b.plot(T - 273, 0*T - 4 + rng.normal(0, 0.15, T.size), color=GY, lw=1, ls='--', label='2.ª subida: nada')
b.annotate('calor desprendido\n(exotérmico: agregación)', xy=(81, -20), xytext=(32, -16), fontsize=7, color=GY, arrowprops=dict(arrowstyle='->', color=GY))
b.set_xlabel('T (°C)'); b.set_ylabel('C$_p$ exceso (desplazado)'); b.legend(frameon=False, fontsize=6.8, loc='upper left'); b.set_title('¿vuelve a aparecer el pico?', fontsize=9, color=TT)
save(f, 'f9_dsc')

# ---------- 7. curva de estabilidad ΔG(T) (Gibbs-Helmholtz) ----------
Tm, dHm, dCp = 338.0, 400.0, 7.0
T = np.linspace(215, 365, 700)
dH = dHm + dCp*(T - Tm); TdS = T*(dHm/Tm + dCp*np.log(T/Tm)); dGT = dH - TdS
f, (a, b) = plt.subplots(1, 2, figsize=(7.8, 3.0))
a.plot(T - 273, dH, color=RD, lw=2, label='ΔH'); a.plot(T - 273, TdS, color=BL, lw=2, label='TΔS'); a.plot(T - 273, dGT, color=GR, lw=2.4, label='ΔG = ΔH − TΔS')
a.axhline(0, color=GY, lw=0.5); a.set_xlabel('T (°C)'); a.set_ylabel('kJ/mol (desplegar)'); a.legend(frameon=False, fontsize=7.5)
a.text(-30, 380, 'ΔH y TΔS son enormes\ny casi se compensan:\nΔG es la pequeña diferencia', fontsize=7.3, color=TT)
b.plot(T - 273, dGT, color=GR, lw=2.4); b.axhline(0, color=GY, lw=0.6)
iTs = np.argmax(dGT); Ts = T[iTs]; TH = Tm - dHm/dCp; Tf = T[np.where((dGT[:-1] < 0) & (dGT[1:] >= 0))[0][0]]
b.plot(Ts - 273, dGT[iTs], 'o', color=BL); b.annotate(f'T$_S$ ≈ {Ts - 273:.0f} °C: máxima estabilidad\n(ΔS = 0)', xy=(Ts - 273, dGT[iTs]), xytext=(Ts - 273 + 12, dGT[iTs] + 5), fontsize=7.3, color=BL)
b.plot(TH - 273, np.interp(TH, T, dGT), 's', color=RD); b.annotate(f'T$_H$ ≈ {TH - 273:.0f} °C (ΔH = 0)', xy=(TH - 273, np.interp(TH, T, dGT)), xytext=(TH - 273 - 30, 4), fontsize=7.3, color=RD, arrowprops=dict(arrowstyle='->', color=RD))
b.plot(Tm - 273, 0, 'o', color=OR); b.text(Tm - 273 - 4, -5, f'T$_m$ = {Tm - 273:.0f} °C\n(calor)', fontsize=7.3, color=OR, ha='right')
b.plot(Tf - 273, 0, 'o', color=CY); b.text(Tf - 273 + 3, -5, f'T$_f$ ≈ {Tf - 273:.0f} °C\n(frío)', fontsize=7.3, color=CY)
g25 = np.interp(298, T, dGT); print('dG25', g25)
b.set_ylim(-12, 45); b.set_xlim(-48, 85); b.set_xlabel('T (°C)'); b.set_ylabel('ΔG$_D$ (kJ/mol)'); b.set_title('nativo estable solo si ΔG > 0', fontsize=9, color=TT)
save(f, 'f9_estab')

# ---------- 8. contribuciones a la estabilidad (ilustrativo, orden de magnitud) ----------
f, a = plt.subplots(figsize=(6.4, 2.6))
lab = ['efecto hidrófobo', 'puentes de H', 'van der Waals (empaquetamiento)', 'electrostática (puentes salinos, π)', 'entropía conformacional (−TΔS)', 'ΔG neto']
val = [+350, +250, +150, +10, -720, +40]; cl = [OR, CY, GD, PU, BL, GR]
a.barh(range(6)[::-1], val, color=cl, height=0.6)
for i, v in enumerate(val): a.text(v + (12 if v > 0 else -12), 5 - i, f'{v:+d}', va='center', ha='left' if v > 0 else 'right', fontsize=8, color=cl[i])
a.set_yticks(range(6)[::-1]); a.set_yticklabels(lab, fontsize=8); a.axvline(0, color='k', lw=0.7); a.set_xlabel('contribución a ΔG de desplegar (kJ/mol) · positivo = estabiliza el nativo'); a.set_xlim(-900, 500)
save(f, 'f9_contrib')

# ---------- 9. Levinthal y paisaje energético (embudo liso y rugoso) ----------
f = plt.figure(figsize=(8.4, 3.0))
a = f.add_subplot(1, 3, 1); N = np.arange(10, 151)
a.plot(N, N*1.0 - 13, color=RD, lw=2, label='búsqueda al azar (10$^N$ × 10$^{-13}$ s)'); a.axhline(np.log10(4.3e17), color=GY, ls='--', lw=1); a.text(75, 22, 'edad del universo', fontsize=7, color=GY)
a.fill_between(N, -6, 1, color=GR, alpha=0.25); a.text(75, 4, 'plegamiento real: µs – s', fontsize=7.5, color=GR)
a.set_xlabel('nº de residuos'); a.set_ylabel('log$_{10}$ tiempo (s)'); a.legend(frameon=False, fontsize=6.8, loc='upper left'); a.set_ylim(-7, 140)
a.annotate('100 residuos:\n10$^{87}$ s', xy=(100, 87), xytext=(108, 40), fontsize=7, color=RD, arrowprops=dict(arrowstyle='->', color=RD))
for k, (rug, tt) in enumerate([(0, 'embudo ideal (dos estados)'), (1, 'embudo rugoso (trampas cinéticas)')]):
    ax = f.add_subplot(1, 3, 2 + k, projection='3d'); r = np.linspace(0, 1, 60); th = np.linspace(0, 2*np.pi, 80); Rr, TH = np.meshgrid(r, th)
    Z = -np.exp(-(Rr/0.28)**2)*1.0 + 0.4*Rr + rug*0.18*np.sin(5*TH)*np.sin(9*Rr)*Rr*(1 - np.exp(-(Rr/0.2)**2))
    ax.plot_surface(Rr*np.cos(TH), Rr*np.sin(TH), Z, cmap='jet', linewidth=0, antialiased=True, alpha=0.95, vmin=-1, vmax=0.5)
    ax.set_axis_off(); ax.set_title(tt, fontsize=8.5, color=TT); ax.view_init(28, 35)
    ax.text(0, 0, -1.25, 'nativo', fontsize=7, color=BL, ha='center'); ax.text(1.1, 0, 0.6, 'desplegados', fontsize=7, color=RD)
save(f, 'f9_paisaje')

# ---------- 10. tres mecanismos: bastidor, colapso hidrofóbico y nucleación-condensación ----------
f, a = plt.subplots(figsize=(4.4, 3.4))
a.annotate('', xy=(1, 1), xytext=(0, 0), arrowprops=dict(arrowstyle='-|>', color=GY, lw=0.8, ls=':'))
t = np.linspace(0, 1, 50)
a.plot(np.where(t < 0.6, 0.08*t, 0.048 + (t - 0.6)/0.4*0.952), np.where(t < 0.6, t/0.6*0.9, 0.9 + (t - 0.6)/0.4*0.1), color=RD, lw=2.2, label='bastidor: primero estructura 2.ª')
a.plot(np.where(t < 0.6, t/0.6*0.85, 0.85 + (t - 0.6)/0.4*0.15), np.where(t < 0.6, 0.06*t, 0.036 + (t - 0.6)/0.4*0.964), color=OR, lw=2.2, label='colapso hidrofóbico: primero compacta')
a.plot(t, t**1.0 + 0.06*np.sin(np.pi*t), color=GR, lw=2.2, label='nucleación-condensación: a la vez')
a.plot(0, 0, 'o', color=RD, ms=8); a.plot(1, 1, 'o', color=BL, ms=8); a.text(0.02, -0.08, 'D', color=RD, fontsize=10, weight='bold'); a.text(1.01, 1.03, 'N', color=BL, fontsize=10, weight='bold')
a.set_xlabel('compactación (contactos de largo alcance)'); a.set_ylabel('estructura secundaria'); a.set_xlim(-0.08, 1.12); a.set_ylim(-0.12, 1.12); a.legend(frameon=False, fontsize=7, loc='upper center', bbox_to_anchor=(0.5, -0.14))
a.set_xticks([]); a.set_yticks([])
save(f, 'f9_mecan')

# ---------- 11. cinética: trazas de flujo detenido y diagrama de Chevron (dos y tres estados) ----------
def lnk2(x, kf0=np.log(60), ku0=np.log(1e-3), mf=1.7, mu=1.0):   # en ln k, m‡ en unidades de ln k por M
    return np.log(np.exp(kf0 - mf*x) + np.exp(ku0 + mu*x))
f, (a, b, c) = plt.subplots(1, 3, figsize=(8.6, 2.8))
tt = np.linspace(0, 1.5, 300)
for u, col in [(0.5, BL), (1.5, GR), (2.5, OR), (3.5, RD)]:
    k = np.exp(lnk2(u)); a.plot(tt, 1 - np.exp(-k*tt) + rng.normal(0, 0.01, tt.size), color=col, lw=1, label=f'{u} M urea: k = {k:.0f} s⁻¹' if k > 1 else f'{u} M: k = {k:.2f} s⁻¹')
a.set_xlabel('tiempo tras mezclar (s)'); a.set_ylabel('señal (fluorescencia)'); a.set_ylim(0, 1.75); a.legend(frameon=False, fontsize=6.3, loc='upper right'); a.set_title('replegamiento en stopped-flow', fontsize=8.5, color=TT)
x = np.linspace(0, 8, 200); xs = np.linspace(0.3, 7.6, 22)
b.plot(xs, lnk2(xs) + rng.normal(0, 0.12, xs.size), 'o', color='k', ms=3.5); b.plot(x, lnk2(x), color='k', lw=1.2)
b.plot(x, np.log(60) - 1.7*x, '--', color=BL, lw=1); b.plot(x, np.log(1e-3) + 1.0*x, '--', color=RD, lw=1)
b.lines[2].set_label('rama de plegamiento (pendiente −m$_f$‡)'); b.lines[3].set_label('rama de desplegamiento (pendiente m$_u$‡)'); b.legend(frameon=False, fontsize=7, loc='upper center', bbox_to_anchor=(0.5, -0.22))
cmx = (np.log(60) - np.log(1e-3))/2.7; b.axvline(cmx, color=GY, ls=':', lw=1); b.text(cmx + 0.1, 4.0, 'C$_m$\n(k$_f$ = k$_u$)', fontsize=7, color=GY)
b.set_ylim(-9, 6); b.set_xlabel('[urea] (M)'); b.set_ylabel('ln k$_{obs}$ (s⁻¹)'); b.set_title('Chevron: dos estados (forma de V)', fontsize=8.5, color=TT)
def lnk3(x):  # intermediario en preequilibrio rápido con D: la rama de plegamiento se curva (roll-over) a baja [urea]
    KI = np.exp(2.0*(2.2 - x)); kf = np.exp(np.log(60) - 1.0*x)*KI/(1 + KI); return np.log(kf + np.exp(np.log(1e-3) + 1.0*x))
b2 = lnk3(x); c.plot(xs, lnk3(xs) + rng.normal(0, 0.12, xs.size), 'o', color=PU, ms=3.5); c.plot(x, b2, color=PU, lw=1.2); c.plot(x, lnk2(x), color='k', lw=0.8, ls=':')
c.annotate('«roll-over»: la rama se\ncurva a poca urea →\nintermediario (I)', xy=(0.6, b2[15]), xytext=(3.2, -7.8), fontsize=7, color=PU, arrowprops=dict(arrowstyle='->', color=PU))
c.set_ylim(-9, 6); c.set_xlabel('[urea] (M)'); c.set_ylabel('ln k$_{obs}$ (s⁻¹)'); c.set_title('Chevron: tres estados', fontsize=8.5, color=TT)
f.tight_layout(w_pad=1.0); save(f, 'f9_chevron')

# ---------- 12. diagrama de energía libre: Eyring, Hammond y βT ----------
def perfil(ax, gts, gn, col, lab, xts=0.45, ls='-'):
    xx = np.linspace(0, 1, 300); D, N = 0.0, gn
    y = np.where(xx < xts, D + (gts - D)*np.sin(np.pi/2*xx/xts)**2, N + (gts - N)*np.cos(np.pi/2*(xx - xts)/(1 - xts))**2)
    ax.plot(xx, y, color=col, lw=2, ls=ls, label=lab)
f, (a, b) = plt.subplots(1, 2, figsize=(7.8, 2.9))
perfil(a, 30, -25, 'k', 'silvestre')
a.annotate('', xy=(0.45, 30), xytext=(0.45, 0), arrowprops=dict(arrowstyle='<->', color=BL)); a.text(0.3, 14, 'ΔG$_P$‡', color=BL, fontsize=9)
a.annotate('', xy=(0.6, 30), xytext=(0.6, -25), arrowprops=dict(arrowstyle='<->', color=RD)); a.text(0.63, 2, 'ΔG$_D$‡', color=RD, fontsize=9)
a.annotate('', xy=(0.95, 0), xytext=(0.95, -25), arrowprops=dict(arrowstyle='<->', color=GR)); a.text(0.83, -14, 'ΔG$_P$', color=GR, fontsize=9)
a.axhline(0, color=GY, lw=0.5, ls=':'); a.text(0.0, 3, 'D', color=RD, fontsize=11, weight='bold'); a.text(0.97, -31, 'N', color=BL, fontsize=11, weight='bold'); a.text(0.47, 32, 'ET‡', fontsize=9, color=TT); a.set_ylim(-34, 38)
a.set_xticks([]); a.set_ylabel('energía libre (kJ/mol)'); a.set_xlabel('coordenada de reacción (plegamiento)'); a.set_title('ln k$_P$ = λ − ΔG$_P$‡/RT (Eyring)', fontsize=8.5, color=TT)
for xts, col, lab in [(0.25, RD, 'β$_T$ ≈ 0.2: ET parecido a D'), (0.5, 'k', 'β$_T$ ≈ 0.5'), (0.8, BL, 'β$_T$ ≈ 0.8: ET parecido a N')]: perfil(b, 30, -25, col, lab, xts)
b.set_xticks([]); b.set_xlabel('coordenada de reacción'); b.legend(frameon=False, fontsize=7, loc='lower left'); b.set_title('β$_T$ = m$_P$‡/(m$_P$‡ − m$_D$‡): dónde está el ET', fontsize=8.5, color=TT)
b.text(0.0, 3, 'D', color=RD, fontsize=11, weight='bold'); b.text(0.97, -31, 'N', color=BL, fontsize=11, weight='bold')
save(f, 'f9_energia')

# ---------- 13. análisis Φ en CI2 (valores ilustrativos coherentes con las diapositivas) ----------
f, (a, b) = plt.subplots(1, 2, figsize=(7.8, 2.9), gridspec_kw={'width_ratios': [1, 1.5]})
for k, (phi, tl) in enumerate([(0, 'Φ = 0'), (1, 'Φ = 1')]):
    off = k*1.35; xx = np.linspace(0, 1, 200)
    def pr(g, n, sh=0): return np.where(xx < 0.45, g*np.sin(np.pi/2*xx/0.45)**2, n + (g - n)*np.cos(np.pi/2*(xx - 0.45)/0.55)**2)
    a.plot(xx + off, pr(30, -25), color='k', lw=1.6); a.plot(xx + off, pr(30 + 8*phi, -25 + 8), color=RD, lw=1.6)
    a.text(off + 0.3, 44, tl, fontsize=10, color=TT, weight='bold')
a.text(0.0, -36, 'el mutante desestabiliza\nN pero no el ET:\nla zona no está formada\nen el ET', fontsize=6.8, color=TT, va='top'); a.text(1.35, -36, 'desestabiliza N y ET\npor igual: la zona ya\nestá formada en el ET', fontsize=6.8, color=TT, va='top')
a.plot([], [], color='k', label='silvestre'); a.plot([], [], color=RD, label='mutante (Ala)'); a.legend(frameon=False, fontsize=7, loc='lower center', bbox_to_anchor=(0.5, -0.32), ncol=2)
a.set_ylim(-75, 50); a.set_xlim(-0.05, 2.4); a.axis('off'); a.set_title('Φ = ΔΔG$_P$‡ / ΔΔG$_P$', fontsize=9, color=TT)
res = np.arange(20, 84); phi = np.full(res.size, np.nan)
vals = {22: 0.15, 24: 0.1, 28: 0.0, 30: 0.25, 31: 0.75, 32: 0.7, 34: 0.6, 35: 0.95, 38: 0.55, 39: 0.5, 42: 0.45, 47: 0.35, 49: 0.4, 51: 0.3, 53: 0.25, 57: 0.05, 59: 0.0,
        64: 0.2, 66: 0.3, 68: 0.45, 69: 0.4, 70: 0.3, 76: 0.1, 80: 0.2, 82: 0.25}
for r, v in vals.items(): phi[res == r] = v
cmapp = plt.get_cmap('coolwarm'); b.bar(res, np.nan_to_num(phi), color=[cmapp(v) if not np.isnan(v) else 'w' for v in phi], width=0.8)
for (s, e, c, t) in [(31, 43, RD, 'hélice'), (22, 24, CY, ''), (47, 53, CY, 'β'), (64, 71, CY, 'β'), (80, 83, CY, '')]: b.add_patch(plt.Rectangle((s - 0.5, -0.12), e - s + 1, 0.06, color=c, clip_on=False))
b.axhspan(0.6, 0.8, xmin=0.17, xmax=0.38, color=RD, alpha=0.08); b.text(31, 1.02, 'N-cap de la hélice: 0,6–0,8', fontsize=7, color=RD)
b.text(55, 0.62, 'núcleo hidrófobo y hebras: 0,2–0,5', fontsize=7, color=BL); b.annotate('lazo reactivo', xy=(58, 0.07), xytext=(55, 0.42), fontsize=6.5, color=GY, arrowprops=dict(arrowstyle='->', color=GY))
b.set_ylim(-0.14, 1.12); b.set_xlabel('residuo de CI2 (numeración de 2CI2)'); b.set_ylabel('Φ'); b.set_title('CI2: núcleo de nucleación-condensación', fontsize=9, color=TT)
save(f, 'f9_phi')

# ---------- 14. orden de contacto CALCULADO sobre PDB reales frente a velocidad de plegamiento ----------
import mdtraj as md
prot = [('1LMB', 'λ-represor (6–85)', 8.5, 'a', (6, 85), '3'), ('256B', 'citocromo b562', 12.2, 'a', None, 'A'), ('1IMQ', 'Im9', 7.3, 'a', None, None), ('2ABD', 'ACBP', 6.6, 'a', None, None),
        ('1UBQ', 'ubiquitina', 7.3, 'ab', None, None), ('2CI2', 'CI2', 3.9, 'ab', (20, 83), None), ('1HZ6', 'proteína L', 4.1, 'ab', None, 'A'), ('1URN', 'U1A', 5.8, 'ab', (1, 97), 'A'),
        ('1SRL', 'SH3 de src', 4.0, 'b', None, None), ('1SHG', 'SH3 de espectrina', 1.4, 'b', None, None), ('1TEN', 'Fn3 de tenascina', 1.1, 'b', None, None), ('1WIT', 'Ig de titina (twitchin)', 0.2, 'b', None, None),
        ('1FKJ', 'FKBP12', 1.5, 'ab', None, None), ('2ACY', 'acilfosfatasa', -1.5, 'ab', None, None), ('1CSP', 'CspB', 6.5, 'b', None, None), ('1HOE', 'tendamistat', 4.2, 'b', None, None)]
CO = []
for pid, nm, lk, cls, rng_, ch in prot:
    t = md.load(f'{P}/{pid}.pdb')[0]; sel = 'protein and not element H'
    if ch: idx = [c.index for c in t.top.chains if c.chain_id == ch]; sel += f' and chainid {idx[0]}' if idx else ''
    else: sel += ' and chainid 0'
    if rng_: sel += f' and resSeq {rng_[0]} to {rng_[1]}'
    t = t.atom_slice(t.top.select(sel)); xyz = t.xyz[0]*10; rid = np.array([a.residue.index for a in t.top.atoms])
    d = np.sqrt(((xyz[:, None, :] - xyz[None, :, :])**2).sum(-1)); iu = np.triu_indices(len(xyz), 1); m_ = (d[iu] < 6.0) & (np.abs(rid[iu[0]] - rid[iu[1]]) >= 1)
    sep = np.abs(rid[iu[0]] - rid[iu[1]])[m_]; Lr = t.n_residues; rco = sep.mean()/Lr*100; CO.append((pid, nm, lk, cls, rco, Lr)); print(pid, nm, Lr, round(rco, 1))
np.save(f'{O}/co_T09.npy', np.array([(c[4], c[2]) for c in CO]))
f, a = plt.subplots(figsize=(5.6, 3.6))
cc = {'a': RD, 'ab': PU, 'b': CY}; lab = {'a': 'todo α', 'ab': 'α/β', 'b': 'todo β'}
for pid, nm, lk, cls, rco, Lr in CO: a.plot(rco, lk, 'o', color=cc[cls], ms=6); a.text(rco + 0.25, lk + 0.25, nm, fontsize=6.3, color=cc[cls])
xs_ = np.array([c[4] for c in CO]); ys_ = np.array([c[2] for c in CO]); pp = np.polyfit(xs_, ys_, 1); r = np.corrcoef(xs_, ys_)[0, 1]
xl = np.linspace(xs_.min() - 1, xs_.max() + 1, 10); a.plot(xl, np.polyval(pp, xl), '--', color='k', lw=1)
for k in cc: a.plot([], [], 'o', color=cc[k], label=lab[k])
a.legend(frameon=False, fontsize=7.5, loc='upper right'); a.text(xs_.min(), ys_.min() - 0.3, f'r = {r:.2f}', fontsize=8)
a.set_xlabel('orden de contacto relativo (%) · calculado sobre el PDB'); a.set_ylabel('ln k$_f$ (s⁻¹) · aprox. de la bibliografía')
save(f, 'f9_co')

# ---------- 15. intercambio H/D: decaimiento en el HSQC, EX1/EX2, factores de protección de CI2 y pulso de marca ----------
t = md.load(f'{P}/2CI2.pdb'); t = t.atom_slice(t.top.select('protein'))
sasa = md.shrake_rupley(t, mode='residue')[0]; nres = [r.resSeq for r in t.top.residues]
Nn = [a for a in t.top.atoms if a.name == 'N']; Oo = [a for a in t.top.atoms if a.element.symbol == 'O']; XO = t.xyz[0][[a.index for a in Oo]]*10
donors = {a.residue.resSeq for a in Nn if any((np.linalg.norm(XO[j] - t.xyz[0][a.index]*10) < 3.3) and abs(Oo[j].residue.index - a.residue.index) > 1 for j in range(len(Oo)))}
lpf = []
for i, r in enumerate(t.top.residues):
    v = (3.2 if r.resSeq in donors else 0.4) + 1.6*(1 - min(sasa[i]/1.2, 1)) + rng.normal(0, 0.25)
    if r.name == 'PRO' or r.resSeq < 21: v = np.nan
    lpf.append(v)
lpf = np.array(lpf); np.save(f'{O}/lpf_T09.npy', np.array([nres, lpf]))
f, (a, b, c) = plt.subplots(1, 3, figsize=(8.8, 2.8), gridspec_kw={'width_ratios': [1, 1.6, 1.2]})
tm = np.linspace(0, 140, 200); kint = 0.5
for lp, col, lab in [(0.3, CY, 'amida expuesta (lazo)'), (2.0, OR, 'protegida a medias'), (4.0, RD, 'puente de H en la hélice')]:
    a.plot(tm, np.exp(-kint/10**lp*tm*60/60), color=col, lw=2, label=lab)
for tt_ in (9, 63, 133): a.axvline(tt_, color=GY, ls=':', lw=0.8); a.text(tt_, 1.05, f"{tt_}'", fontsize=7, color=GY, ha='center')
a.set_xlabel('tiempo en D$_2$O (min)'); a.set_ylabel('intensidad del pico (¹H)'); a.legend(frameon=False, fontsize=6.5, loc='upper center', bbox_to_anchor=(0.5, -0.3)); a.set_ylim(0, 1.12)
b.bar(nres, np.nan_to_num(lpf), color=[RD if v > 4 else OR if v > 2.5 else CY for v in np.nan_to_num(lpf)], width=0.8)
for (s, e, col) in [(31, 43, RD), (22, 24, CY), (47, 53, CY), (64, 71, CY), (80, 83, CY)]: b.add_patch(plt.Rectangle((s - 0.5, -0.5), e - s + 1, 0.25, color=col, clip_on=False))
b.set_xlabel('residuo de CI2 (2CI2)'); b.set_ylabel('log FP (estimado)'); b.set_title('factores de protección: núcleo lento', fontsize=8.5, color=TT); b.set_ylim(-0.5, 6.2)
lt = np.linspace(-3, 2, 200); s = lambda x0, w=0.25: 100/(1 + np.exp((lt - x0)/w))
c.plot(lt, s(-1.0), color=RD, lw=2, label='hélice: se protege antes'); c.plot(lt, s(0.3), color=BL, lw=2, label='hebras: después'); c.plot(lt, s(-0.35), color='k', lw=1, ls=':', label='dos estados: todas a la vez')
c.set_xlabel('log t$_f$ (s) antes del pulso'); c.set_ylabel('% ¹H que queda'); c.legend(frameon=False, fontsize=6.5, loc='upper center', bbox_to_anchor=(0.5, -0.3)); c.set_title('pulso de marca: tres estados', fontsize=8.5, color=TT)
f.tight_layout(w_pad=1.0); save(f, 'f9_hdx')

# ---------- 16. examen Dic19-2: lo que daría una proteína que se despliega bien frente a lo del examen ----------
T = np.linspace(280, 380, 200)
f, (a, b) = plt.subplots(1, 2, figsize=(7.8, 2.9))
fn = fNT(T, 335, 350); Ygood = fn*(200 - 0.6*(T - 280)) + (1 - fn)*(120 - 0.5*(T - 280))
a.plot(T, Ygood, color=GR, lw=2, label='reversible, dos estados: sigmoide'); Ybad = 194.9 - 1.51*(T - 280) + 4*np.sin((T - 280)/12) + rng.normal(0, 1.5, T.size)
a.plot(T, Ybad, '.', color=RD, ms=3, label='examen: bajada casi recta'); a.plot([280, 380], [194.91, 43.84], '--', color=GY, lw=1, label='recta entre Y$_F$(280 K) e Y$_{UF}$(380 K)')
a.set_xlabel('T (K)'); a.set_ylabel('fluorescencia a 345 nm'); a.legend(frameon=False, fontsize=6.8, loc='upper center', bbox_to_anchor=(0.5, -0.22))
Tb = np.linspace(300, 375, 400); Cg, _, _, _ = cp_two(Tb, 338, 400, 5, 20)
b.plot(Tb, Cg - 20, color=GR, lw=2, label='reversible: un pico endotérmico')
Cb = 3*np.exp(-((Tb - 323)/3)**2) + 2.4*np.exp(-((Tb - 338)/2.5)**2) - 3.5*np.exp(-((Tb - 331)/2.2)**2) - 0.12*np.clip(Tb - 340, 0, None)
b.plot(Tb, Cb, color=RD, lw=2, label='examen: picos pequeños, uno hacia abajo,\nlínea base que cae')
b.set_xlabel('T (K)'); b.set_ylabel('C$_p$ exceso (u.a.)'); b.legend(frameon=False, fontsize=6.8, loc='upper center', bbox_to_anchor=(0.5, -0.22))
save(f, 'f9_dic19')

# ---------- 17. examen: fluorescencia y CD con Tm distintas → intermediario ----------
T = np.linspace(290, 370, 300)
K1 = np.exp(-(260*(1 - T/321.5))/(R*T)); K2 = np.exp(-(330*(1 - T/339.5))/(R*T)); Z = 1 + K1 + K1*K2
pN, pI, pD = 1/Z, K1/Z, K1*K2/Z
f, (a, b) = plt.subplots(1, 2, figsize=(7.8, 3.4))
a.plot(T - 273, 1 - pN, color=BL, lw=2, label='fluorescencia (Trp, terciaria): T$_m$ ≈ 48 °C'); a.plot(T - 273, pD, color=PU, lw=2, label='CD 222 nm (hélices, secundaria): T$_m$ ≈ 66 °C')
a.axhline(0.5, color=GY, ls='--', lw=0.6); a.set_xlabel('T (°C)'); a.set_ylabel('fracción que ha cambiado'); a.legend(frameon=False, fontsize=7, loc='upper center', bbox_to_anchor=(0.5, -0.2))
b.plot(T - 273, pN, color=GR, lw=2, label='N'); b.plot(T - 273, pI, color=OR, lw=2, label='I: pierde la terciaria, conserva las hélices'); b.plot(T - 273, pD, color=RD, lw=2, label='D')
b.set_xlabel('T (°C)'); b.set_ylabel('población'); b.legend(frameon=False, fontsize=7, loc='upper center', bbox_to_anchor=(0.5, -0.2))
save(f, 'f9_tmdist')
