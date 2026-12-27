# Figuras calculadas del Tema 6 (difracción de rayos X).
# uso: python figs_T06.py OUTDIR PDBDIR   (PDB: 1CRN crambina, 3PTB tripsina+benzamidina, 2LZM lisozima T4,
#      1UBQ ubiquitina, 7FWS FABP4, 1LYZ, 1LZ1, 1BNA)
import sys, os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Arc, Polygon, Circle
from numpy.fft import fft2, fftshift, fftn, ifftn, fftfreq
from scipy.ndimage import gaussian_filter, rotate as imrot
from scipy.special import jv
OUT, PDB = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({'font.size': 11, 'font.family': 'DejaVu Sans', 'axes.spines.top': False, 'axes.spines.right': False})
rng = np.random.default_rng(6)
def save(f, n): f.savefig(f'{OUT}/{n}.jpg', dpi=200, bbox_inches='tight', pil_kwargs={'quality': 92}); plt.close(f); print('ok', n)
def coma(x): return str(x).replace('.', ',')
B2A = 1/0.529177

def atoms(fn, keep=lambda l: True, het=False):
    out = []
    for l in open(fn):
        if (l.startswith('ATOM') or (het and l.startswith('HETATM'))) and l[16] in ' A' and keep(l):
            out.append(l)
    return out
def xyz(L): return np.array([[float(l[30:38]), float(l[38:46]), float(l[46:54])] for l in L])
def elem(L): return [(l[76:78].strip() or l[12:14].strip()[0]) for l in L]
ZE = {'C': 6, 'N': 7, 'O': 8, 'S': 16, 'P': 15, 'H': 1, 'CA': 20}

def write_cube(fn, D, org, px, title='mapa'):
    with open(fn, 'w') as fh:
        fh.write(f'{title}\ncube\n{1:5d}{org[0]*B2A:12.6f}{org[1]*B2A:12.6f}{org[2]*B2A:12.6f}\n')
        for i in range(3):
            v = [0, 0, 0]; v[i] = px*B2A; fh.write(f'{D.shape[i]:5d}{v[0]:12.6f}{v[1]:12.6f}{v[2]:12.6f}\n')
        c = org + np.array(D.shape)*px/2
        fh.write(f'{6:5d}{0.0:12.6f}{c[0]*B2A:12.6f}{c[1]*B2A:12.6f}{c[2]*B2A:12.6f}\n')
        vals = D.ravel()
        for i in range(0, len(vals), 6): fh.write(' '.join(f'{x:.4e}' for x in vals[i:i+6]) + '\n')

def density(X, Z, org, n, px, sig):
    H, _ = np.histogramdd(X - org, bins=n, range=[[0, n*px]]*3, weights=Z)
    k = fftfreq(n, d=px); a, b, c = np.meshgrid(k, k, k, indexing='ij', sparse=True)
    return np.real(ifftn(fftn(H)*np.exp(-2*np.pi**2*sig**2*(a**2+b**2+c**2))))

# ================= 1. Ley de Bragg (constructiva / destructiva) =================
def bragg_panel(ax, th_deg, ok, title):
    d = 1.0; th = np.radians(th_deg)
    for j in range(3):
        y = -j*d; ax.plot([-3.2, 3.2], [y, y], color='#cba67a', lw=1.2, zorder=1)
        for x in np.arange(-3, 3.01, 0.75): ax.add_patch(Circle((x, y), 0.11, color='#8c7252', zorder=2))
    L = 3.0; col = ['#1f5fbf', '#e8202a']
    for j in range(2):
        y = -j*d; x0 = j*d/np.tan(th)*0  # mismos puntos de reflexión en x=0 desplazados
        xr = 0 + j*0.0
        P = np.array([xr, y]); a = P - L*np.array([np.cos(th), -np.sin(th)])*(-1)
        start = P + L*np.array([-np.cos(th), np.sin(th)]) ; end = P + L*np.array([np.cos(th), np.sin(th)])
        ax.annotate('', xy=P, xytext=start, arrowprops=dict(arrowstyle='-|>', color=col[j], lw=2))
        ax.annotate('', xy=end, xytext=P, arrowprops=dict(arrowstyle='-|>', color=col[j], lw=2))
        # onda dibujada sobre el rayo de salida
        s = np.linspace(0, L, 200); lam = 0.55 if ok else 0.55
        ph = 0 if (ok or j == 0) else np.pi
        w = 0.12*np.sin(2*np.pi*(s + j*2*d*np.sin(th))/lam + ph*0)
        u = np.array([np.cos(th), np.sin(th)]); nrm = np.array([-np.sin(th), np.cos(th)])
        pts = P[None] + s[:, None]*u[None] + w[:, None]*nrm[None]
        ax.plot(pts[:, 0], pts[:, 1], color=col[j], lw=1, alpha=.7)
    # diferencia de camino: segmentos en el rayo de abajo
    P1 = np.array([0, -d]); A = P1 + d*np.sin(th)*np.array([-np.cos(th), np.sin(th)]); Bp = P1 + d*np.sin(th)*np.array([np.cos(th), np.sin(th)])
    ax.plot([0, A[0]], [0, A[1]], ':', color='#555', lw=1); ax.plot([0, Bp[0]], [0, Bp[1]], ':', color='#555', lw=1)
    ax.plot([A[0], P1[0], Bp[0]], [A[1], P1[1], Bp[1]], color='#2bb04a', lw=4, alpha=.8, solid_capstyle='round')
    ax.annotate('camino extra = 2·d·sen θ', xy=(P1[0]-0.05, P1[1]-0.05), xytext=(-1.7, -2.75), color='#1a7a30', fontsize=10, ha='center', fontweight='bold', arrowprops=dict(arrowstyle='->', color='#1a7a30', lw=1.2))
    ax.annotate('', xy=(2.9, 0), xytext=(2.9, -d), arrowprops=dict(arrowstyle='<->', color='k'))
    ax.text(3.0, -d/2, 'd', fontsize=13, va='center', style='italic')
    ax.add_patch(Arc((0, 0), 1.3, 1.3, theta1=180-th_deg, theta2=180, color='k')); ax.text(-0.95, 0.12, 'θ', fontsize=12)
    ax.set_xlim(-3.4, 3.6); ax.set_ylim(-4.3, 2.6); ax.set_aspect('equal'); ax.axis('off')
    ax.set_title(title, fontsize=11.5, loc='left', color='#1a7a30' if ok else '#b01010')
    ins = ax.inset_axes([0.6, 0.0, 0.38, 0.15]); xx = np.linspace(0, 4*np.pi, 300); dph = 0 if ok else np.pi
    ins.plot(xx, np.sin(xx), color='#1f5fbf', lw=1); ins.plot(xx, np.sin(xx+dph), color='#e8202a', lw=1, ls='--')
    ins.plot(xx, np.sin(xx)+np.sin(xx+dph), color='k', lw=2.2); ins.set_ylim(-2.3, 2.3); ins.axis('off')
    ins.set_title('suma: ' + ('onda doble' if ok else 'cero'), fontsize=9, color='k')
f, ax = plt.subplots(1, 2, figsize=(12, 5.6))
bragg_panel(ax[0], 30, True, 'A. 2·d·sen θ = n·λ  →  las ondas salen en fase:\nse suman → hay un punto en el detector')
bragg_panel(ax[1], 22, False, 'B. Otro ángulo: 2·d·sen θ ≠ n·λ  →  desfasadas:\nse anulan → no hay punto')
save(f, 'f6_bragg')

# ================= 2. Un cristal amplifica la señal y la muestrea (red recíproca) =================
Lc = atoms(f'{PDB}/1CRN.pdb'); Xc = xyz(Lc); Xc -= Xc.mean(0)
N2 = 512; px2 = 0.5
def proj(X, shift=(0, 0)):
    img, _, _ = np.histogram2d(X[:, 0]+shift[0], X[:, 1]+shift[1], bins=N2, range=[[-N2*px2/2, N2*px2/2]]*2)
    return gaussian_filter(img, 1.6)
mol = proj(Xc)
def crystal(nx, a=32.0):
    img = np.zeros((N2, N2))
    for i in range(nx):
        for j in range(nx):
            img += proj(Xc, ((i-(nx-1)/2)*a, (j-(nx-1)/2)*a))
    return img
def patt(img):
    F = fftshift(np.abs(fft2(img))**2); c = N2//2; w = 70
    return np.log10(F[c-w:c+w, c-w:c+w] + 1e-3*F.max())
f, ax = plt.subplots(2, 4, figsize=(13, 6.6))
cases = [(mol, 'una molécula'), (crystal(2), 'cristal 2 × 2'), (crystal(6), 'cristal 6 × 6'), (crystal(6, 44.0), 'cristal 6 × 6\ncon celdilla más grande')]
for k, (img, t) in enumerate(cases):
    c = N2//2; w = 150
    ax[0, k].imshow(img[c-w:c+w, c-w:c+w].T, cmap='Greys', origin='lower'); ax[0, k].set_title(t, fontsize=11)
    P = patt(img); P1 = patt(mol)
    ax[1, k].imshow(P.T, cmap='magma', origin='lower', vmin=np.percentile(P, 30), vmax=P.max())
    tot = (np.abs(fft2(img))**2).max()/(np.abs(fft2(mol))**2).max()
    ax[1, k].set_title(f'pico más intenso × {tot:.0f}  (= {round(tot**.5)}²)' if k else 'señal continua y débil', fontsize=10)
for a in ax.ravel(): a.set_xticks([]); a.set_yticks([])
ax[0, 0].set_ylabel('objeto (espacio real)', fontsize=11); ax[1, 0].set_ylabel('su difracción\n(espacio recíproco)', fontsize=11)
f.text(0.5, 0.005, 'Con N moléculas ordenadas la señal en los puntos crece como N²; entre los puntos se anula. Celdilla más grande → puntos más juntos (1/a).', ha='center', fontsize=10.5, color='#333')
save(f, 'f6_cristal_fft')

# ================= 3. El problema de la fase =================
from matplotlib.backends.backend_agg import FigureCanvasAgg
def draw_mol(kind):
    fg = plt.figure(figsize=(2.56, 2.56), dpi=100); a = fg.add_axes([0, 0, 1, 1]); a.set_xlim(-5, 5); a.set_ylim(-5, 5); a.axis('off')
    if kind == 'anillo':
        P = [(2*np.cos(t), 2*np.sin(t)) for t in np.radians(np.arange(90, 450, 60))]
        P += [(0, 4.2), (-1.6, -3.8), (1.6, -3.8)]
        E = [(i, (i+1) % 6) for i in range(6)] + [(0, 6), (3, 7), (3, 8)]
    else:
        P = [(-4+1.6*i, 0.9*(-1)**i) for i in range(6)] + [(-2.4, 3.2), (0.8, 3.2), (2.4, -3.4)]
        E = [(i, i+1) for i in range(5)] + [(1, 6), (3, 7), (4, 8)]
    for i, j in E: a.plot([P[i][0], P[j][0]], [P[i][1], P[j][1]], color='k', lw=7)
    for p in P: a.add_patch(Circle(p, 0.75, color='k'))
    cv = FigureCanvasAgg(fg); cv.draw(); im = np.asarray(cv.buffer_rgba())[:, :, 0].astype(float); plt.close(fg)
    return 1 - im/255
A_ = draw_mol('anillo'); Bm = draw_mol('cadena')
FA, FB = np.fft.fft2(A_), np.fft.fft2(Bm)
mix1 = np.real(np.fft.ifft2(np.abs(FA)*np.exp(1j*np.angle(FB))))
mix2 = np.real(np.fft.ifft2(np.abs(FB)*np.exp(1j*np.angle(FA))))
f, ax = plt.subplots(1, 4, figsize=(13, 3.6))
for a, im, t in zip(ax, [A_, Bm, mix1, mix2], ['Molécula A\n(anillo)', 'Molécula B\n(cadena)', 'amplitudes de A\n+ fases de B', 'amplitudes de B\n+ fases de A']):
    a.imshow(im, cmap='Greys'); a.set_title(t, fontsize=11); a.axis('off')
for a in ax[2:]: a.patch.set_edgecolor('#b3261e')
f.text(0.5, -0.04, 'Lo que sale se parece a la molécula que puso las FASES: la fase lleva casi toda la información, y el detector no la mide (solo |F|²).', ha='center', fontsize=10.5, color='#b01010')
save(f, 'f6_fase')

# ================= 4. Mapas de densidad a varias resoluciones (Tyr44 de la crambina) =================
Lr = atoms(f'{PDB}/1CRN.pdb', lambda l: 42 <= int(l[22:26]) <= 46)
Xr = xyz(Lr); Zr = np.array([ZE.get(e, 6) for e in elem(Lr)], float); cen = Xr.mean(0)
with open(f'{OUT}/crn_frag.pdb', 'w') as fo: fo.writelines(Lr)
n4, px4 = 96, 0.25; org = cen - n4*px4/2
for R in [1.0, 1.5, 2.5, 3.5]:
    D = density(Xr, Zr, org, n4, px4, 0.32*R)
    iso = D.mean() + 1.2*D.std() if R < 3 else D.mean() + 1.0*D.std()
    write_cube(f'{OUT}/crn_{R}.cube', D, org, px4); open(f'{OUT}/crn_{R}.iso', 'w').write(f'{iso}')
print('ok cubos resolución')

# ================= 5. Mapas 2Fo-Fc y Fo-Fc (tripsina + benzamidina, 3PTB) =================
Lall = atoms(f'{PDB}/3PTB.pdb', het=True)
Lall = [l for l in Lall if l[17:20] != 'HOH']
X3 = xyz(Lall); ben = np.array([l[17:20] == 'BEN' for l in Lall]); cb = X3[ben].mean(0)
near = np.linalg.norm(X3 - cb, axis=1) < 9.5
Z3 = np.array([ZE.get(e, 6) for e in elem(Lall)], float)
# modelo con un error: la cadena lateral de la Gln192 girada (átomos desplazados) y sin el ligando
wrong = np.array([(l[17:20] == 'GLN' and int(l[22:26]) == 192 and l[12:16].strip() in ('CD', 'OE1', 'NE2')) for l in Lall])
Xw = X3.copy(); Xw[wrong] += np.array([2.2, -1.4, 1.2])
n5, px5 = 80, 0.35; org5 = cb - n5*px5/2; sg5 = 0.32*2.0
Fo = density(X3[near], Z3[near], org5, n5, px5, sg5)
m_bad = near & ~ben
Fc_bad = density(Xw[m_bad], Z3[m_bad], org5, n5, px5, sg5)
Fc_ok = Fo.copy()
sd = Fo.std()
for nm, Fc in [('antes', Fc_bad), ('despues', Fc_ok + rng.normal(0, 0.02*sd, Fo.shape))]:
    write_cube(f'{OUT}/m2fofc_{nm}.cube', 2*Fo - Fc, org5, px5); write_cube(f'{OUT}/mfofc_{nm}.cube', Fo - Fc, org5, px5)
open(f'{OUT}/mapas.iso', 'w').write(f'{Fo.mean() + 1.0*sd} {3*0.35*sd}')
def wpdb(fn, L, X, mask):
    with open(fn, 'w') as fo:
        for l, x, m in zip(L, X, mask):
            if m: fo.write(l[:30] + f'{x[0]:8.3f}{x[1]:8.3f}{x[2]:8.3f}' + l[54:])
wpdb(f'{OUT}/tri_antes.pdb', Lall, Xw, m_bad); wpdb(f'{OUT}/tri_despues.pdb', Lall, X3, near)
print('ok mapas', cb)

# ================= 6. Factores B (lisozima T4, 2LZM) =================
L2 = atoms(f'{PDB}/2LZM.pdb'); ca = [l for l in L2 if l[12:16] == ' CA ']
res = np.array([int(l[22:26]) for l in ca]); Bca = np.array([float(l[60:66]) for l in ca])
Bsc = {}
for l in L2:
    if l[12:16].strip() not in ('N', 'CA', 'C', 'O'): Bsc.setdefault(int(l[22:26]), []).append(float(l[60:66]))
f, ax = plt.subplots(figsize=(8, 4.2))
ax.fill_between(res, Bca, color='#1f5fbf', alpha=.25); ax.plot(res, Bca, color='#1f5fbf', lw=1.8, label='cadena principal (Cα)')
rs = sorted(Bsc); ax.plot(rs, [np.mean(Bsc[r]) for r in rs], color='#e8202a', lw=1, alpha=.8, label='cadenas laterales (media)')
ax.axhline(Bca.mean(), ls='--', color='#555', lw=1, label=f'media de los Cα = {coma(round(Bca.mean(),1))} Å²')
i1 = np.argmax(Bca); ax.annotate('extremo C-terminal:\nmuy móvil', (res[i1], Bca[i1]), xytext=(res[i1]-62, Bca[i1]-6), arrowprops=dict(arrowstyle='->'), fontsize=9.5)
lo = res[np.argmin(Bca[:100])]
ax.annotate('interior de la proteína:\nrígido (B bajo)', (lo, Bca[lo-1]), xytext=(lo-40, 56), fontsize=9.5, ha='center', arrowprops=dict(arrowstyle='->'))
ax.set_xlabel('Número de residuo'); ax.set_ylabel('Factor B (Å²)'); ax.set_xlim(1, 164); ax.set_ylim(0, 72); ax.legend(frameon=False, fontsize=9.5, loc='upper center', bbox_to_anchor=(0.5, -0.16), ncol=3)
ax.set_title('Lisozima del fago T4 (PDB 2LZM, 1,7 Å)', fontsize=11.5, loc='left')
save(f, 'f6_bfactor')
print('Bmax', res[i1], Bca.max(), Bca.min())

# ================= 7. Ramachandran (varias estructuras de alta resolución) =================
def dihed(p0, p1, p2, p3):
    b0, b1, b2 = p0-p1, p2-p1, p3-p2; b1 /= np.linalg.norm(b1)
    v = b0 - np.dot(b0, b1)*b1; w = b2 - np.dot(b2, b1)*b1
    return np.degrees(np.arctan2(np.dot(np.cross(b1, v), w), np.dot(v, w)))
phis, psis, gly = [], [], []
for p in ['2LZM', '3PTB', '1CRN', '7FWS', '1UBQ', '1LZ1']:
    bb = {}
    for l in atoms(f'{PDB}/{p}.pdb'):
        nm = l[12:16].strip()
        if nm in ('N', 'CA', 'C'): bb.setdefault((l[21], int(l[22:26])), {})[nm] = np.array([float(l[30:38]), float(l[38:46]), float(l[46:54])]); bb[(l[21], int(l[22:26]))]['res'] = l[17:20]
    ks = sorted(bb)
    for a, b, c in zip(ks, ks[1:], ks[2:]):
        if b[1]-a[1] != 1 or c[1]-b[1] != 1 or any(len(bb[k]) < 4 for k in (a, b, c)): continue
        phis.append(dihed(bb[a]['C'], bb[b]['N'], bb[b]['CA'], bb[b]['C'])); psis.append(dihed(bb[b]['N'], bb[b]['CA'], bb[b]['C'], bb[c]['N'])); gly.append(bb[b]['res'] == 'GLY')
phis, psis, gly = map(np.array, (phis, psis, gly))
f, ax = plt.subplots(1, 2, figsize=(11, 5.2))
for a, msk, t in [(ax[0], ~gly, f'Todos menos Gly ({(~gly).sum()} residuos)'), (ax[1], gly, f'Solo glicinas ({gly.sum()})')]:
    H, xe, ye = np.histogram2d(phis[~gly], psis[~gly], bins=72, range=[[-180, 180], [-180, 180]])
    Hs = gaussian_filter(H, 2.2); lv = np.sort(Hs.ravel())[::-1]; cs = np.cumsum(lv)/lv.sum()
    t98, t80 = lv[np.searchsorted(cs, 0.98)], lv[np.searchsorted(cs, 0.80)]
    a.contourf(xe[:-1]+2.5, ye[:-1]+2.5, Hs.T, levels=[t98, t80, Hs.max()+1], colors=['#cfe3f7', '#7fb2e5'])
    a.scatter(phis[msk], psis[msk], s=6, color='#e8202a' if a is ax[1] else '#222', alpha=.6)
    a.set_xlim(-180, 180); a.set_ylim(-180, 180); a.set_xticks(range(-180, 181, 90)); a.set_yticks(range(-180, 181, 90))
    a.axhline(0, color='#aaa', lw=.6); a.axvline(0, color='#aaa', lw=.6)
    a.set_xlabel('φ (grados)'); a.set_ylabel('ψ (grados)'); a.set_title(t, fontsize=11, loc='left')
for x, y, tx, ty, t in [(-65, -42, 60, -110, 'hélice α'), (-110, 135, 40, 150, 'lámina β'), (62, 42, 125, -20, 'α levógira')]:
    ax[0].annotate(t, (x, y), xytext=(tx, ty), fontsize=10.5, fontweight='bold', color='#0b3d91', ha='center', arrowprops=dict(arrowstyle='->', color='#0b3d91'))
ax[1].text(0.5, -0.2, 'la Gly (sin cadena lateral) puede caer fuera de las\nzonas azules sin ser un error', transform=ax[1].transAxes, fontsize=9.5, color='#b01010', ha='center', va='top')
save(f, 'f6_ramach')

# ================= 8. R y Rfree durante el refinamiento (simulado) =================
cyc = np.arange(0, 21)
R1 = 0.40*np.exp(-cyc/5) + 0.18; Rf1 = 0.42*np.exp(-cyc/5.2) + 0.215
R2 = 0.40*np.exp(-cyc/5) + 0.18 - 0.006*np.clip(cyc-8, 0, None); Rf2 = 0.42*np.exp(-cyc/5.2) + 0.215 + 0.0045*np.clip(cyc-8, 0, None)
f, ax = plt.subplots(1, 2, figsize=(11.5, 3.9), sharey=True)
for a, r, rf, t in [(ax[0], R1, Rf1, 'A. Refinado correcto'), (ax[1], R2, Rf2, 'B. Sobreajuste: se añaden parámetros sin datos')]:
    a.plot(cyc, r, 'o-', color='#1f5fbf', ms=4, label='R$_{work}$ (90–95 % de reflexiones)'); a.plot(cyc, rf, 's-', color='#e8202a', ms=4, label='R$_{free}$ (5–10 % apartadas)')
    a.axhline(0.2, ls=':', color='#555'); a.text(0.3, 0.204, 'R = 0,20', ha='left', va='bottom', fontsize=9)
    a.set_xlabel('Ciclo de refinamiento'); a.set_title(t, fontsize=11, loc='left'); a.set_ylim(0.1, 0.65)
ax[0].set_ylabel('Factor R'); ax[0].legend(frameon=False, fontsize=9.5)
ax[0].annotate('Rfree − R ≈ 0,03–0,05\n(normal)', (19, (R1[-1]+Rf1[-1])/2), xytext=(9, 0.40), arrowprops=dict(arrowstyle='->'), fontsize=9.5)
ax[1].annotate('R baja pero Rfree SUBE:\nel modelo «memoriza» el ruido', (17, Rf2[17]), xytext=(6, 0.45), arrowprops=dict(arrowstyle='->', color='#b01010'), fontsize=9.5, color='#b01010')
save(f, 'f6_rfree')

# ================= 9. Cristal, fibra y disolución; ADN y cross-β =================
def fiber_dna(nR=260, nZ=260, Rmax=0.34, Zmax=0.34):
    c = 34.0; n_res = 10
    at = []   # (r, phi, z, f)
    for j in range(n_res):
        phi = np.radians(36*j); z = 3.4*j
        at += [(8.9, phi, z, 15), (8.9, phi + np.radians(154), z, 15)]          # fosfatos (dos hebras, surco menor)
        at += [(0.5, phi, z, 9)]  # pares de bases apilados (casi en el eje)
    at = np.array(at)
    Rg = np.linspace(-Rmax, Rmax, nR); Zg = np.linspace(-Zmax, Zmax, nZ); I = np.zeros((nZ, nR))
    for l in range(-11, 12):
        Z = l/c; Il = np.zeros(nR)
        for nn in range(-30, 31):
            F = np.zeros(nR, complex)
            for r, phi, z, fz in at: F += fz*jv(nn, 2*np.pi*np.abs(Rg)*r)*np.exp(1j*(-nn*phi + 2*np.pi*l*z/c))
            Il += np.abs(F)**2
        prof = np.exp(-(Zg - Z)**2/(2*0.003**2))
        I += prof[:, None]*Il[None, :]*np.exp(-20*(Rg[None, :]**2 + Z**2))
    I = 0.5*(I + imrot(I, 6, reshape=False) * 0 + I)  # (sin desorientación extra)
    I = sum(imrot(I, a, reshape=False, order=1) for a in np.linspace(-3, 3, 5))
    q = np.sqrt(Rg[None, :]**2 + Zg[:, None]**2); I[q < 0.02] = 0
    return I**0.3, Rmax
def crossbeta(n=150, qmax=0.32):
    pts = []
    for s in range(4):          # láminas a 10 Å (eje y)
        for k in range(20):     # hebras a 4,7 Å a lo largo del eje de la fibra (z)
            for r in range(6): pts.append((r*3.4 - 8.5 + (s % 2)*1.7, s*10.0, k*4.75))
    P = np.array(pts)
    q = np.linspace(-qmax, qmax, n); QX, QZ = np.meshgrid(q, q); I = np.zeros_like(QX)
    for a in np.linspace(0, np.pi, 24, endpoint=False):
        qx = QX*np.cos(a); qy = QX*np.sin(a)
        ph = 2*np.pi*(np.outer(qx.ravel(), P[:, 0]) + np.outer(qy.ravel(), P[:, 1]) + np.outer(QZ.ravel(), P[:, 2]))
        I += (np.abs(np.exp(1j*ph).sum(1))**2).reshape(QX.shape)
    I = sum(imrot(I, a, reshape=False, order=1) for a in np.linspace(-14, 14, 9))
    rr = np.sqrt(QX**2+QZ**2); I *= np.exp(-30*rr**2); I[rr < 0.03] = 0
    return np.log10(I + I.max()*1e-3), qmax
Fd, Rm = fiber_dna(); Fb, qm = crossbeta()
c = N2//2; w = 70; Pc = patt(crystal(6)); Ps = patt(mol)
yy, xx = np.indices(Ps.shape); rr = np.hypot(yy-w, xx-w).astype(int); prof = np.bincount(rr.ravel(), Ps.ravel())/np.bincount(rr.ravel()); Psol = prof[rr]
f, ax = plt.subplots(1, 4, figsize=(17, 4.0)); f.subplots_adjust(wspace=0.62)
ax[0].imshow(Pc.T, cmap='Greys', origin='lower', vmin=np.percentile(Pc, 75), vmax=np.percentile(Pc, 99.7)); ax[0].set_title('A. Cristal: PUNTOS\n(moléculas orientadas en 3D)', fontsize=11)
ax[1].imshow(Fd, cmap='Greys', origin='lower', extent=[-Rm, Rm, -Rm, Rm], vmin=0, vmax=np.percentile(Fd, 99.5)); ax[1].set_title('B. Fibra de ADN: «X» y LÍNEAS\n(orientadas solo a lo largo del eje)', fontsize=11)
ax[2].imshow(Fb, cmap='Greys', origin='lower', extent=[-qm, qm, -qm, qm], vmin=np.percentile(Fb, 40)); ax[2].set_title('C. Fibra amiloide (cross-β):\nARCOS a 4,7 y 10 Å', fontsize=11)
ax[3].imshow(Psol.T, cmap='Greys', origin='lower', vmin=np.percentile(Psol, 30)); ax[3].set_title('D. Disolución: ANILLOS\n(todas las orientaciones = SAXS)', fontsize=11)
ax[1].annotate('3,4 Å\n(bases apiladas)', (0, 1/3.4), xytext=(1.04, 0.92), textcoords='axes fraction', annotation_clip=False, fontsize=9, color='#b01010', arrowprops=dict(arrowstyle='->', color='#b01010'))
ax[1].annotate('34 Å\n(paso de hélice)', (0.06, 1/34), xytext=(1.04, 0.45), textcoords='axes fraction', annotation_clip=False, fontsize=9, color='#1f5fbf', arrowprops=dict(arrowstyle='->', color='#1f5fbf'))
ax[2].annotate('4,7 Å: entre\nhebras\n(meridiano)', (0, 1/4.75), xytext=(1.04, 0.88), textcoords='axes fraction', annotation_clip=False, fontsize=9, color='#b01010', arrowprops=dict(arrowstyle='->', color='#b01010'))
ax[2].annotate('10 Å: entre\nláminas\n(ecuador)', (0.1, 0), xytext=(1.04, 0.3), textcoords='axes fraction', annotation_clip=False, fontsize=9, color='#1f5fbf', arrowprops=dict(arrowstyle='->', color='#1f5fbf'))
for a in ax: a.set_xticks([]); a.set_yticks([])
save(f, 'f6_fibra')

# ================= 10. Datos para escenas 3D =================
# patrón de puntos para el detector de la escena del difractómetro
spots = []
for h in range(-6, 7):
    for k in range(-6, 7):
        r = np.hypot(h, k)
        if 0 < r <= 6.3:
            I = np.exp(-r/3)*rng.uniform(0.2, 1)**2
            spots.append([h, k, float(I)])
np.save(f'{OUT}/spots.npy', np.array(spots))
print('fin')
