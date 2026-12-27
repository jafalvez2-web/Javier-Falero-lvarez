# Gráficas de teoría del Tema 7 (RMN). Lo que sale de estructuras reales del PDB se calcula de verdad
# (distancias H–H del 1D3Z, PRE con el Cu de la plastocianina 1PLC, φ de la ubiquitina, RMSD del conjunto RMN);
# lo demás (espectros 1D/HSQC, valoraciones) es simulado con valores típicos y se marca ⚠️ en los apuntes.
# uso: python figs_T07.py PDBDIR OUTDIR
import sys, json, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
P, O = sys.argv[1], sys.argv[2]
rng = np.random.default_rng(7)
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9, 'axes.spines.top': False, 'axes.spines.right': False})
AM, AR, HA, ME = '#1f5fbf', '#2bb04a', '#8a8a8a', '#e08a00'      # amidas, aromáticos, Hα, metilos
BL, RD, GR, PU = '#1f5fbf', '#d62728', '#2bb04a', '#7a3fc0'
OR = '#e08a00'
def save(f, n): f.savefig(f'{O}/{n}.png', dpi=200, bbox_inches='tight'); plt.close(f); print('ok', n)

def models(fn):
    M, cur = [], []
    for l in open(fn):
        if l.startswith('MODEL'): cur = []
        elif l.startswith('ATOM'): cur.append(l)
        elif l.startswith('ENDMDL'): M.append(cur)
    return M or [cur]
def at(L): return {(int(l[22:26]), l[12:16].strip()): np.array([float(l[30:38]), float(l[38:46]), float(l[46:54])]) for l in L}

# ---------- 1. Zeeman: niveles frente a B0 y poblaciones ----------
f, (a, b) = plt.subplots(1, 2, figsize=(6.8, 3.0), gridspec_kw={'width_ratios': [1.5, 1]})
B = np.linspace(0, 1, 50)
a.plot(B, -B, color=RD, lw=2); a.plot(B, B, color=BL, lw=2); a.plot([0, 0.15], [0, 0], color='k', lw=2)
a.annotate('', xy=(0.85, 0.85), xytext=(0.85, -0.85), arrowprops=dict(arrowstyle='<->', lw=1.4))
a.text(0.88, 0, 'ΔE = ħ·γ·B₀', va='center', fontsize=9.5)
a.text(1.02, -1, 'α (m = +½)\nmás estable', color=RD, va='center', fontsize=8.5)
a.text(1.02, 1, 'β (m = −½)\nantiparalelo', color=BL, va='center', fontsize=8.5)
a.set_xlabel('campo B₀ →'); a.set_ylabel('energía'); a.set_xticks([]); a.set_yticks([]); a.set_xlim(0, 1.6)
a.set_title('Sin campo los dos estados tienen la misma energía', fontsize=9, color='#5a4630')
b.bar([0, 1], [1.000064, 1], color=[RD, BL], width=0.6); b.set_ylim(0.99995, 1.00008)
b.set_xticks([0, 1]); b.set_xticklabels(['Nα', 'Nβ']); b.ticklabel_format(axis='y', useOffset=False)
b.text(1.0, 1.00005, 'solo ~64 por millón\nde más en α\n(400 MHz)', ha='center', fontsize=7.5)
b.set_title('Poblaciones (Boltzmann)', fontsize=9, color='#5a4630')
save(f, 'f7_zeeman')

# ---------- 2. FID y transformada de Fourier ----------
t = np.linspace(0, 1, 2000); nu1, nu2 = 22, 31
fid = np.exp(-t/0.25)*(np.cos(2*np.pi*nu1*t) + 0.6*np.cos(2*np.pi*nu2*t))
f, (a, b) = plt.subplots(2, 1, figsize=(4.4, 3.6))
a.plot(t, fid, color=PU, lw=1); a.set_xlabel('tiempo (s)'); a.set_yticks([]); a.set_title('Lo que se mide: la FID (señal que decae)', fontsize=9, color=PU)
nu = np.linspace(10, 40, 600); spec = sum(A*0.25/(1 + (2*np.pi*(nu - n0)*0.25)**2) for A, n0 in [(1, nu1), (0.6, nu2)])
b.plot(nu, spec, color='#1a1a1a', lw=1.4); b.set_xlabel('frecuencia (Hz)'); b.set_yticks([]); b.invert_xaxis()
b.set_title('Tras la transformada de Fourier: un pico por frecuencia', fontsize=9, color='#1a1a1a')
f.tight_layout(); save(f, 'f7_fid')

# ---------- 3. Relajación T1 y T2 ----------
t = np.linspace(0, 5, 300)
f, (a, b) = plt.subplots(1, 2, figsize=(6.4, 2.6))
a.plot(t, 1 - np.exp(-t/1.0), color=GR, lw=2.2); a.axhline(1, ls=':', c='grey'); a.axvline(1, ls='--', c=GR, lw=0.8)
a.text(1.05, 0.3, 'T₁', color=GR, fontsize=10); a.set_xlabel('tiempo tras el pulso'); a.set_ylabel('M$_z$ / M₀')
a.set_title('T₁ (longitudinal): M$_z$ vuelve a su valor', fontsize=9, color=GR)
b.plot(t, np.exp(-t/0.4), color=PU, lw=2.2); b.axvline(0.4, ls='--', c=PU, lw=0.8); b.text(0.45, 0.6, 'T₂', color=PU, fontsize=10)
b.set_xlabel('tiempo tras el pulso'); b.set_ylabel('M$_{xy}$ / M₀'); b.set_title('T₂ (transversal): M$_{xy}$ se desfasa', fontsize=9, color=PU)
f.tight_layout(); save(f, 'f7_relax')

# ---------- 4. T1, T2 frente a τc y anchura de línea ----------
tc = np.logspace(-12, -7, 300); w0 = 2*np.pi*600e6
J = lambda w: tc/(1 + (w*tc)**2)
R1 = 1e9*(J(w0) + 4*J(2*w0)); R2 = 1e9*(1.5*J(0) + 2.5*J(w0) + J(2*w0))
f, (a, b) = plt.subplots(1, 2, figsize=(6.6, 2.7), gridspec_kw={'width_ratios': [1.3, 1]})
a.loglog(tc*1e9, 1/R1, color=GR, lw=2, label='T₁'); a.loglog(tc*1e9, 1/R2, color=PU, lw=2, label='T₂')
for x, c, n in [(4.5, BL, 'ubiquitina\n8,5 kDa'), (30, RD, 'hemoglobina\n64 kDa')]:
    a.axvline(x, color=c, ls='--', lw=1, label=n.replace('\n', ', '))
a.set_xlabel('τ$_c$ (ns)  → molécula más grande'); a.set_ylabel('tiempo de relajación (u. rel.)'); a.legend(frameon=False, fontsize=7.5, loc='upper center', bbox_to_anchor=(0.5, -0.3), ncol=2)
a.set_title('Al crecer τc: T₁ sube y T₂ baja', fontsize=9, color='#5a4630'); a.set_yticks([])
x = np.linspace(-60, 60, 400)
for w, c, n in [(4, BL, 'pequeña: fina'), (25, RD, 'grande: ancha')]:
    b.plot(x, (w/2)**2/(x**2 + (w/2)**2), color=c, lw=2, label=n)
b.set_xlabel('frecuencia (Hz)'); b.set_yticks([]); b.legend(frameon=False, fontsize=7, loc='upper left', handlelength=1)
b.set_title('Δν½ = 1/(π·T₂)', fontsize=9, color='#5a4630')
f.tight_layout(); save(f, 'f7_tauc')

# ---------- 5. espectro 1D ¹H plegada / desplegada ----------
def peaks(c, s, n): return rng.normal(c, s, n)
def spec(ax, lists, title, col):
    x = np.linspace(-1, 11, 3000); y = np.zeros_like(x)
    for (pos, w, cc) in lists:
        yy = sum(1/(1 + ((x - p)/w)**2) for p in pos); ax.fill_between(x, yy, color=cc, alpha=0.35, lw=0); ax.plot(x, yy, color=cc, lw=0.7); y += yy
    ax.set_xlim(11, -1); ax.set_yticks([]); ax.set_title(title, fontsize=9, color=col)
f, (a, b) = plt.subplots(2, 1, figsize=(6.4, 3.6), sharex=True)
spec(a, [(np.r_[peaks(8.3, 0.65, 70), [9.6, 9.9, 10.2, 6.7]], 0.012, AM), (peaks(6.9, 0.35, 25), 0.012, AR), (peaks(4.6, 0.55, 70), 0.012, HA), (np.r_[peaks(0.85, 0.35, 40), [-0.3, -0.6, 0.1]], 0.012, ME)],
     'Plegada: señales repartidas (dispersas)', BL)
spec(b, [(peaks(8.25, 0.12, 70), 0.012, AM), (peaks(7.1, 0.12, 25), 0.012, AR), (peaks(4.3, 0.12, 70), 0.012, HA), (peaks(0.9, 0.05, 40), 0.012, ME)],
     'Desplegada: señales amontonadas en su valor «de aminoácido suelto»', RD)
for x0, x1, c, n in [(10.6, 7.4, AM, 'H amida (NH)'), (7.3, 6.3, AR, 'aromáticos'), (5.8, 3.5, HA, 'Hα'), (1.6, -0.8, ME, 'metilos')]:
    b.text((x0 + x1)/2, -0.25, n, color=c, ha='center', fontsize=8, transform=b.get_xaxis_transform(), fontweight='bold')
b.set_xlabel('\nδ ¹H (ppm)')
f.tight_layout(); save(f, 'f7_1d')

# ---------- 6. HSQC plegada frente a desplegada ----------
n = 72; Hf = np.clip(rng.normal(8.3, 0.62, n), 6.6, 10.3); Nf = np.clip(rng.normal(119, 5.5, n), 104, 132)
Hu = rng.normal(8.25, 0.11, n); Nu = rng.normal(121, 3.4, n); gl = rng.choice(n, 7, replace=False); Nf[gl] = rng.normal(108, 1.5, 7); Nu[gl] = rng.normal(109, 0.6, 7)
f, ax = plt.subplots(1, 2, figsize=(6.4, 3.0), sharey=True)
for a, H_, N_, c, tt in [(ax[0], Hf, Nf, BL, 'Plegada: puntos dispersos'), (ax[1], Hu, Nu, RD, 'Desplegada: todos en 7,8–8,5 ppm')]:
    a.scatter(H_, N_, s=14, color=c); a.set_xlim(10.6, 6.4); a.set_ylim(134, 102); a.set_xlabel('δ ¹H (ppm)'); a.set_title(tt, fontsize=9, color=c)
ax[0].set_ylabel('δ ¹⁵N (ppm)')
ax[0].scatter(Hf[gl], Nf[gl], s=14, color='#0b2f6b', label='Gly (¹⁵N ≈ 105–110 ppm)')
ax[0].scatter([7.5, 6.85, 7.3, 6.7], [112.4, 112.4, 113.6, 113.6], s=14, color='grey', label='NH₂ de Asn/Gln (parejas)')
ax[0].legend(frameon=False, fontsize=7, loc='upper center', bbox_to_anchor=(0.5, -0.22))
f.tight_layout(); save(f, 'f7_hsqc')

# ---------- 7. intercambio químico: forma de línea de dos sitios ----------
def two_site(nu, nA, nB, k, pA=0.5, R2=6.0):
    kab, kba = 2*k*(1 - pA), 2*k*pA      # k = constante de cada sentido (con pA = ½, kAB = kBA = k)
    out = []
    for v in nu:
        w = 2*np.pi*v
        Lm = np.array([[1j*(w - 2*np.pi*nA) + R2 + kab, -kba], [-kab, 1j*(w - 2*np.pi*nB) + R2 + kba]])
        out.append(np.real(np.ones(2) @ np.linalg.solve(Lm, np.array([pA, 1 - pA]))))
    return np.array(out)
nu = np.linspace(-150, 150, 1500); dnu = 200.0
ks = [(5, 'lento: k ≪ Δν → dos señales (A y B)', BL), (150, 'k < 2,22·Δν: se ensanchan y se acercan', '#5a7ab0'), (2.22*dnu, 'coalescencia: k = 2,22·Δν → una señal ancha', PU), (1500, 'k > 2,22·Δν: una señal que se va estrechando', '#c0505a'), (60000, 'rápido: k ≫ Δν → una señal fina en la media', RD)]
f, ax = plt.subplots(len(ks), 1, figsize=(4.4, 5.2), sharex=True)
for a, (k, n, c) in zip(ax, ks):
    y = two_site(nu, -dnu/2, dnu/2, k); a.plot(nu, y/ y.max(), color=c, lw=1.6); a.set_yticks([]); a.text(-148, 0.62, n, fontsize=7.6, color=c)
    a.spines['left'].set_visible(False)
ax[0].text(-dnu/2, 1.05, 'A', ha='center', color=BL, fontweight='bold'); ax[0].text(dnu/2, 1.05, 'B', ha='center', color=RD, fontweight='bold')
ax[-1].set_xlabel('frecuencia (Hz);  Δν = 200 Hz entre A y B'); ax[-1].invert_xaxis()
f.tight_layout(h_pad=0.2); save(f, 'f7_inter')

# ---------- 8. valoración en el HSQC: rápido, intermedio, lento ----------
eqs = [0, 0.25, 0.5, 1, 2, 4]; cm = plt.get_cmap('autumn_r'); cols = ['#1a1a1a'] + [cm(0.25 + 0.75*i/5) for i in range(1, 6)]
f, ax = plt.subplots(1, 3, figsize=(6.6, 2.5), sharey=True)
H0, N0, H1, N1 = 8.30, 120.0, 8.05, 123.0
def blob(a, h, nn, c, s=1.0, alpha=1.0):
    from matplotlib.patches import Ellipse
    for r in [1, 0.65, 0.35]: a.add_patch(Ellipse((h, nn), 0.06*s*r*2, 0.9*s*r*2, fill=False, ec=c, lw=1.1, alpha=alpha))
for i, (e, c) in enumerate(zip(eqs, cols)):
    fb = min(1, e/1.0)*0.85 + (0.15 if e >= 2 else 0)*min(1, e/4)
    blob(ax[0], H0 + (H1 - H0)*fb, N0 + (N1 - N0)*fb, c)                            # rápido: se desplaza
    if e in (0, 4): blob(ax[1], H0 if e == 0 else H1, N0 if e == 0 else N1, c)          # intermedio: desaparece en medio
    elif e in (0.25, 2): blob(ax[1], H0 + (H1 - H0)*(0.2 if e < 1 else 0.85), N0 + (N1 - N0)*(0.2 if e < 1 else 0.85), c, s=1.6, alpha=0.45)
    if e < 1.5: blob(ax[2], H0, N0, c, s=max(0.25, 1 - fb), alpha=max(0.25, 1 - fb))   # lento: una baja y la otra sube
    if e > 0: blob(ax[2], H1, N1, c, s=max(0.25, fb), alpha=max(0.25, fb))
for a, tt, c in [(ax[0], 'Rápido:\nla señal «camina»', RD), (ax[1], 'Intermedio:\nse ensancha y desaparece', PU), (ax[2], 'Lento:\nuna se apaga, otra aparece', BL)]:
    a.set_xlim(8.45, 7.9); a.set_ylim(125, 118); a.set_title(tt, fontsize=8.6, color=c); a.set_xlabel('δ ¹H (ppm)')
ax[0].set_ylabel('δ ¹⁵N (ppm)')
for e, c in zip(eqs, cols): ax[2].plot([], [], color=c, lw=3, label=f'{e} eq')
ax[2].legend(frameon=False, fontsize=7, loc='upper left', bbox_to_anchor=(1.02, 1.0), title='ligando', title_fontsize=7)
f.tight_layout(); save(f, 'f7_valor')

# ---------- 9. CSP por residuo (ubiquitina con un ligando en el parche de la Ile44) ----------
U = at(models(f'{P}/1D3Z.pdb')[0]); res = sorted({r for r, a in U})
patch = np.mean([U[(r, 'CB')] for r in (8, 44, 70) if (r, 'CB') in U] + [U[(44, 'CD1')]], axis=0); lig = patch + 6.0*(patch - np.mean([U[(r, 'CA')] for r in res], axis=0))/np.linalg.norm(patch - np.mean([U[(r, 'CA')] for r in res], axis=0))
csp = {}
for r in res:
    if (r, 'H') not in U: continue
    d = np.linalg.norm(U[(r, 'H')] - lig); csp[r] = 0.42*np.exp(-(d - 5)/3.2) if d > 5 else 0.42
    csp[r] = min(0.45, csp[r] + abs(rng.normal(0, 0.008)))
rr = sorted(csp); vv = np.array([csp[r] for r in rr]); thr = vv.mean() + vv.std()
f, a = plt.subplots(figsize=(6.4, 2.4))
a.bar(rr, vv, color=[RD if v > thr else ('#f2a900' if v > vv.mean() else '#9a9a9a') for v in vv], width=0.8)
a.axhline(thr, ls='--', c=RD, lw=0.8, label='media + 1σ (por encima: sitio de unión)'); a.axhline(vv.mean(), ls=':', c='#f2a900', lw=0.8, label='media')
a.legend(frameon=False, fontsize=7, loc='upper left')
for r in rr:
    if csp[r] > thr and r in (8, 44, 46, 47, 68, 70, 71, 72, 49, 42, 48): a.text(r, csp[r] + 0.01, str(r), ha='center', fontsize=6.5, color=RD)
a.set_xlabel('residuo'); a.set_ylabel('Δδ (ppm)'); a.set_xlim(0, 77)
a.set_title('CSP: cuánto se mueve la señal de cada residuo al unirse el ligando', fontsize=9, color='#5a4630')
f.tight_layout(); save(f, 'f7_csp'); json.dump({'csp': {str(k): float(v) for k, v in csp.items()}, 'thr': float(thr), 'mean': float(vv.mean()), 'lig': list(map(float, lig))}, open(f'{O}/csp.json', 'w'))

# ---------- 10. PRE: plastocianina con Cu(II) ----------
Lp = [l for l in open(f'{P}/1PLC.pdb') if l.startswith('ATOM')]; A = at(Lp)
cu = [np.array([float(l[30:38]), float(l[38:46]), float(l[46:54])]) for l in open(f'{P}/1PLC.pdb') if l.startswith('HETATM') and l[17:20] == ' CU'][0]
rp = sorted({r for r, a in A}); ratio = {}
for r in rp:
    if (r, 'N') not in A: continue
    d = np.linalg.norm(A[(r, 'N')] - cu); R2p = 2.0e8/d**6      # R2,para ∝ r⁻⁶ (constante ajustada: se borran las de < ~12 Å, lo típico con Cu(II))
    ratio[r] = float(np.exp(-R2p*0.01))
rr = sorted(ratio); vv = np.array([ratio[r] for r in rr])
f, a = plt.subplots(figsize=(6.4, 2.4))
a.bar(rr, vv, color=[RD if v < 0.5 else '#9a9a9a' for v in vv], width=0.8); a.axhline(0.5, ls='--', c=RD, lw=0.8)
for r in (37, 84, 87, 92):
    if r in ratio: a.text(r, ratio[r] + 0.04, {37: 'His37', 84: 'Cys84', 87: 'His87', 92: 'Met92'}[r], rotation=90, fontsize=6.5, ha='center', color=RD)
a.set_xlabel('residuo'); a.set_ylabel('I$_{para}$ / I$_{dia}$'); a.set_ylim(0, 1.25)
a.set_title('PRE: las señales cerca del Cu(II) se ensanchan hasta desaparecer (∝ r⁻⁶)', fontsize=9, color='#5a4630')
f.tight_layout(); save(f, 'f7_pre'); json.dump({'ratio': {str(k): v for k, v in ratio.items()}, 'cu': list(map(float, cu))}, open(f'{O}/pre.json', 'w'))

# ---------- 11. Karplus: ³J(HN-Hα) frente a φ, con los φ reales de la ubiquitina ----------
def dih(p0, p1, p2, p3):
    b0, b1, b2 = p0 - p1, p2 - p1, p3 - p2; b1 /= np.linalg.norm(b1)
    v = b0 - b0 @ b1*b1; w = b2 - b2 @ b1*b1; return np.degrees(np.arctan2(np.cross(b1, v) @ w, v @ w))
phi = {r: dih(U[(r - 1, 'C')], U[(r, 'N')], U[(r, 'CA')], U[(r, 'C')]) for r in res if (r - 1, 'C') in U and (r, 'N') in U}
kar = lambda p: 6.51*np.cos(np.radians(p - 60))**2 - 1.76*np.cos(np.radians(p - 60)) + 1.60
hel = range(23, 35); strd = list(range(1, 8)) + list(range(10, 18)) + list(range(40, 46)) + list(range(48, 50)) + list(range(66, 72))
f, a = plt.subplots(figsize=(4.6, 2.9)); p = np.linspace(-180, 180, 400)
a.plot(p, kar(p), color='#333', lw=1.5)
a.scatter([phi[r] for r in hel if r in phi], [kar(phi[r]) for r in hel if r in phi], color=RD, s=18, zorder=3, label='hélice α (res. 23–34)')
a.scatter([phi[r] for r in strd if r in phi], [kar(phi[r]) for r in strd if r in phi], color='#18b4c8', s=18, zorder=3, label='hebras β')
a.axhline(6, ls=':', c=RD, lw=0.9, label='por debajo de 6 Hz: hélice'); a.axhline(8, ls=':', c='#108090', lw=0.9, label='por encima de 8 Hz: lámina')
a.set_xlabel('φ (grados)'); a.set_ylabel('³J$_{HN-Hα}$ (Hz)'); a.set_xlim(-180, 180); a.legend(frameon=False, fontsize=7, loc='upper center', bbox_to_anchor=(0.5, -0.25), ncol=2)
a.set_title('Karplus: la J depende del ángulo φ', fontsize=9, color='#5a4630')
f.tight_layout(); save(f, 'f7_karplus')

# ---------- 12. NOE ∝ r⁻⁶ ----------
r = np.linspace(1.8, 7, 300)
f, a = plt.subplots(figsize=(4.4, 2.7)); a.plot(r, (2.0/r)**6, color=GR, lw=2.2)
a.axvspan(5, 7, color='#eeeeee'); a.text(6, 0.5, 'más de 5 Å:\nno se ve', ha='center', fontsize=8, color='grey')
for d, n in [(2.5, 'fuerte'), (3.5, 'media'), (4.5, 'débil')]:
    a.plot(d, (2/d)**6, 'o', color=GR); a.text(d + 0.12, (2/d)**6 + 0.1, n, fontsize=7.5, color=GR)
a.set_xlabel('distancia entre los dos H, r (Å)'); a.set_ylabel('intensidad del NOE (rel.)')
a.set_title('NOE ∝ r⁻⁶: al doble de distancia, 64 veces menos', fontsize=9, color=GR)
f.tight_layout(); save(f, 'f7_noe')

# ---------- 13. distancias de estructura secundaria medidas en la ubiquitina ----------
def dd(r1, a1, r2, a2):
    return float(np.linalg.norm(U[(r1, a1)] - U[(r2, a2)])) if (r1, a1) in U and (r2, a2) in U else np.nan
rows = {'d$_{NN}$(i,i+1)': ('H', 'H', 1), 'd$_{αN}$(i,i+1)': ('HA', 'H', 1), 'd$_{αN}$(i,i+3)': ('HA', 'H', 3)}
hv = {k: np.nanmean([dd(i, a1, i + s, a2) for i in range(23, 32)]) for k, (a1, a2, s) in rows.items()}
sv = {k: np.nanmean([dd(i, a1, i + s, a2) for i in list(range(2, 6)) + list(range(12, 16)) + list(range(41, 44)) + list(range(66, 70))]) for k, (a1, a2, s) in rows.items()}
f, a = plt.subplots(figsize=(4.6, 2.7)); x = np.arange(3)
a.bar(x - 0.2, list(hv.values()), 0.38, color=RD, label='hélice α'); a.bar(x + 0.2, list(sv.values()), 0.38, color='#18b4c8', label='hebra β')
a.axhline(5, ls='--', c='grey', lw=0.8); a.text(0.75, 5.1, 'límite NOE ≈ 5 Å', fontsize=7, ha='center', color='grey')
for xi, v in zip(x - 0.2, hv.values()): a.text(xi, v + 0.1, f'{v:.1f}', ha='center', fontsize=7)
for xi, v in zip(x + 0.2, sv.values()): a.text(xi, v + 0.1, f'{v:.1f}', ha='center', fontsize=7)
a.set_xticks(x); a.set_xticklabels(list(rows)); a.set_ylabel('distancia (Å)'); a.legend(frameon=False, fontsize=7.5, loc='upper left')
a.set_title('Distancias medidas en la ubiquitina (1D3Z)', fontsize=9, color='#5a4630')
f.tight_layout(); save(f, 'f7_ssnoe'); json.dump({'helix': hv, 'strand': sv}, open(f'{O}/ssnoe.json', 'w'))

# ---------- 14. conjunto RMN: RMSD por residuo (real) y NOE heteronuclear (simulado) ----------
M = [at(m) for m in models(f'{P}/1D3Z.pdb')]
X = np.array([[m[(r, 'CA')] for r in res] for m in M]); core = [i for i, r in enumerate(res) if r < 71]
ref = X[0]
def fit(Y):
    a_, b_ = Y[core] - Y[core].mean(0), ref[core] - ref[core].mean(0); u, s, vt = np.linalg.svd(a_.T @ b_); d = np.sign(np.linalg.det(u @ vt))
    R = u @ np.diag([1, 1, d]) @ vt; return (Y - Y[core].mean(0)) @ R + ref[core].mean(0)
Xf = np.array([fit(Y) for Y in X]); mean = Xf.mean(0); rms = np.sqrt(((Xf - mean)**2).sum(2).mean(0))
json.dump({'res': res, 'rmsd': rms.tolist()}, open(f'{O}/rmsd.json', 'w'))
hn = np.where(np.array(res) < 71, 0.78 + rng.normal(0, 0.035, len(res)), 0.78 - (np.array(res) - 70)*0.22) + rng.normal(0, 0.02, len(res))
hn[0] = 0.55
f, (a, b) = plt.subplots(2, 1, figsize=(6.2, 3.6), sharex=True)
a.bar(res, rms, color=[RD if v > 1 else BL for v in rms], width=0.8); a.set_ylabel('RMSD (Å)'); a.set_title('Dispersión del conjunto de 10 modelos (Cα, real, PDB 1D3Z)', fontsize=9, color='#5a4630')
b.bar(res, hn, color=[RD if v < 0.6 else BL for v in hn], width=0.8); b.axhline(0.6, ls='--', c=RD, lw=0.8); b.axhline(0, c='k', lw=0.6)
b.set_ylabel('{¹H}-¹⁵N NOE'); b.set_xlabel('residuo'); b.set_title('⚠️ NOE heteronuclear (simulado): ≈ 0,8 rígido; bajo o negativo = flexible', fontsize=9, color='#5a4630')
f.tight_layout(); save(f, 'f7_conjunto')

# ---------- 3D esquemáticos (matplotlib): espines, pulso, T1/T2 ----------
from mpl_toolkits.mplot3d import Axes3D  # noqa
def ax3(f, pos, el=18, az=-60):
    a = f.add_subplot(pos, projection='3d'); a.view_init(el, az); a.set_axis_off(); a.set_box_aspect((1, 1, 1)); return a
def arrow3(a, p, d, c, lw=2.5, al=0.25):
    a.quiver(*p, *d, color=c, lw=lw, arrow_length_ratio=al)
def axes3(a, L=1.2, lab=True):
    for d, n in [((L, 0, 0), 'x'), ((0, L, 0), 'y'), ((0, 0, L), 'z')]:
        a.plot([0, d[0]], [0, d[1]], [0, d[2]], color='#aaaaaa', lw=0.8)
        if lab: a.text(d[0]*1.08, d[1]*1.08, d[2]*1.08, n, color='#888', fontsize=8)
# espines en B0
f = plt.figure(figsize=(4.6, 3.6)); a = ax3(f, 111, 14, -58)
rr = np.random.default_rng(5); th = np.linspace(0, 2*np.pi, 60)
for i in range(12):
    x, y = (i % 4)*1.0, (i//4)*1.0; up = i not in (2, 7, 9)
    ph = rr.uniform(0, 2*np.pi); s = 0.35; zc = 0.75 if up else -0.75
    a.plot(x + s*np.cos(th), y + s*np.sin(th), np.full_like(th, zc*0.95), color='#bbbbbb', lw=0.6)
    arrow3(a, (x, y, 0), (s*np.cos(ph), s*np.sin(ph), zc), RD if up else BL, lw=2.2, al=0.3)
    a.scatter([x], [y], [0], color='#777', s=25)
arrow3(a, (4.3, 1, -1.0), (0, 0, 2.4), '#222', lw=3.5, al=0.12); a.text(4.35, 1, 1.5, 'B₀', fontsize=11, fontweight='bold')
a.text2D(0.02, 0.93, '↑ α: a favor de B₀ (9 de 12, exagerado)', color=RD, transform=a.transAxes, fontsize=8.5, fontweight='bold')
a.text2D(0.02, 0.86, '↓ β: en contra de B₀', color=BL, transform=a.transAxes, fontsize=8.5, fontweight='bold')
a.text2D(0.02, 0.04, 'cada espín precesa (gira en cono) alrededor de B₀\na la frecuencia de Larmor ν = γB₀/2π', color='#444', transform=a.transAxes, fontsize=8)
a.set_xlim(-0.5, 4.5); a.set_ylim(-0.5, 2.5); a.set_zlim(-1.1, 1.3)
save(f, 'f7_espines3d')
# pulso de 90 y FID
f = plt.figure(figsize=(4.8, 3.6)); a = ax3(f, 111, 20, -55); axes3(a)
arrow3(a, (0, 0, 0), (0, 0, 1), '#bbbbbb', lw=3)
arrow3(a, (0, 0, 0), (0.85, 0.5, 0), PU, lw=3.2); a.plot(np.cos(th), np.sin(th), 0*th, ls='--', color=PU, lw=0.9)
arrow3(a, (0, -1.3, 0.55), (0, 1.0, 0), GR, lw=2.5, al=0.2)
for k in range(6):
    yc = np.linspace(0, 2*np.pi, 40); a.plot(1.5 + 0.06*k + 0*yc, 0.28*np.cos(yc), 0.28*np.sin(yc), color=OR, lw=1.3)
a.set_xlim(-1.2, 1.6); a.set_ylim(-1.3, 1.2); a.set_zlim(-0.6, 1.2)
for y, t_, c in [(0.97, 'gris: M antes del pulso (a lo largo de z = B₀)', '#888'), (0.90, 'verde: pulso B₁ de radiofrecuencia (a ν de Larmor)', GR),
                 (0.10, 'morado: M tras el pulso de 90°, girando en el plano xy', PU), (0.03, 'naranja: la bobina «ve» girar M → la FID', '#b06a00')]:
    a.text2D(0.0, y, t_, color=c, transform=a.transAxes, fontsize=8.3, fontweight='bold')
save(f, 'f7_pulso3d')
# T1 y T2 en 3D: misma figura, dos paneles, mismos colores que f7_relax
f = plt.figure(figsize=(6.6, 3.0))
a = ax3(f, 121, 18, -60); axes3(a, lab=False)
for k, h in enumerate([0.05, 0.4, 0.75, 1.0]):
    x = k*0.9 - 1.2; arrow3(a, (x, 0, 0), (0, 0, h), GR, lw=2.8, al=0.22); a.text(x, 0, -0.18, ['0', 'T₁', '2T₁', '5T₁'][k], ha='center', fontsize=8, color=GR)
a.text2D(0.5, 0.95, 'T₁: M$_z$ vuelve a crecer\n(ceden energía al entorno)', ha='center', color=GR, transform=a.transAxes, fontsize=8.5, fontweight='bold')
a.set_xlim(-1.4, 1.6); a.set_ylim(-1, 1); a.set_zlim(-0.2, 1.1)
b = ax3(f, 122, 80, -90)
for k, sp in enumerate([0, 25, 70, 175]):
    cx = k*1.3 - 1.95
    for ang in np.radians(np.linspace(-sp, sp, 7)): arrow3(b, (cx, 0, 0), (0.55*np.cos(ang), 0.55*np.sin(ang), 0), PU, lw=1.6, al=0.2)
    b.text(cx, -0.9, 0, ['0', 'T₂', '2T₂', '5T₂'][k], ha='center', fontsize=8, color=PU)
b.text2D(0.5, 0.95, 'T₂: los espines se desfasan en xy\n→ M$_{xy}$ (la suma) desaparece', ha='center', color=PU, transform=b.transAxes, fontsize=8.5, fontweight='bold')
b.set_xlim(-2, 2); b.set_ylim(-1, 1); b.set_zlim(-0.5, 0.5)
f.subplots_adjust(wspace=0); save(f, 'f7_t1t2_3d')
