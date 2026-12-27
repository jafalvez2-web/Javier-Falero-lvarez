# Figuras calculadas del Tema 5 (microscopía electrónica).
# uso: python figs_T05.py OUTDIR PDBDIR   (PDB: 1AON GroEL-GroES, 1LYZ lisozima, 6CVM beta-galactosidasa)
import sys, os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Ellipse, FancyArrowPatch, Polygon
from numpy.fft import fft2, ifft2, fftfreq, fftn, ifftn, fftshift
OUT, PDB = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({'font.size': 11, 'font.family': 'DejaVu Sans', 'axes.spines.top': False, 'axes.spines.right': False})
rng = np.random.default_rng(7)
def save(f, n): f.savefig(f'{OUT}/{n}.jpg', dpi=200, bbox_inches='tight', pil_kwargs={'quality': 92}); plt.close(f); print('ok', n)

def load(fn, chains=None, ca=True):
    X, ch = [], []
    for l in open(fn):
        if l.startswith('ATOM') and (not ca or l[12:16] == ' CA ') and (chains is None or l[21] in chains):
            if l[16] not in ' A': continue
            X.append([float(l[30:38]), float(l[38:46]), float(l[46:54])]); ch.append(l[21])
    return np.array(X), np.array(ch)

# ---------- 1. longitud de onda de los electrones ----------
h, m, e, c = 6.626e-34, 9.109e-31, 1.602e-19, 2.998e8
def lam(V): return h / np.sqrt(2*m*e*V*(1 + e*V/(2*m*c*c))) * 1e10  # Å
V = np.linspace(10e3, 400e3, 300)
f, ax = plt.subplots(1, 2, figsize=(11, 3.8), gridspec_kw={'width_ratios': [1.1, 1]})
ax[0].plot(V/1e3, lam(V)*100, color='#1f5fbf', lw=2.5)
ax[0].plot(V/1e3, h/np.sqrt(2*m*e*V)*1e12, '--', color='#999', lw=1.3, label='sin corrección relativista')
for v, col in [(100, '#e8202a'), (200, '#f2a900'), (300, '#2bb04a')]:
    l = lam(v*1e3); ax[0].plot(v, l*100, 'o', color=col, ms=9, zorder=5)
    ax[0].annotate(f'{v} kV: λ = {l:.4f} Å'.replace('.',','), (v, l*100), xytext=(12, 8), textcoords='offset points', fontsize=10.5, color=col, fontweight='bold')
ax[0].set_xlabel('Voltaje de aceleración (kV)'); ax[0].set_ylabel('λ del electrón (pm = 0,01 Å)'); ax[0].legend(frameon=False, fontsize=9)
ax[0].set_title('A. λ = h / p : cuanto más rápido, más corta', fontsize=11.5, loc='left')
ax[1].set_xscale('log'); ax[1].set_xlim(1e-3, 1e4); ax[1].set_ylim(0, 4); ax[1].set_yticks([])
ax[1].spines['left'].set_visible(False)
items = [(5500, 3.2, 'Luz visible\n350–800 nm', '#8e44ad'), (0.02, 3.2, 'Electrón 300 kV\n0,02 Å', '#2bb04a'), (1.5, 3.55, 'Enlace C–C\n1,5 Å', '#333')]
for x, y, t, col in items:
    ax[1].axvline(x, color=col, lw=2.5, ymax=0.7); ax[1].text(x, y, t, ha='center', fontsize=10, color=col, fontweight='bold')
ax[1].axvspan(2, 4, ymax=0.7, color='#e8202a', alpha=.18); ax[1].text(0.9, 1.6, 'resolución\ncrio-EM\n2–4 Å', ha='right', fontsize=9.5, color='#b01010')
ax[1].axvspan(10, 15, ymax=0.7, color='#f2a900', alpha=.25); ax[1].text(18, 0.6, 'tinción\nnegativa\n10–15 Å', ha='left', fontsize=9.5, color='#a06a00')
ax[1].set_xlabel('Longitud (Å, escala logarítmica)'); ax[1].set_title('B. La λ no es el límite: lo son la muestra y las lentes', fontsize=11.5, loc='left')
save(f, 'f5_lambda')

# ---------- utilidades de imagen ----------
def rotm(a, b, g):
    ca, sa, cb, sb, cg, sg = np.cos(a), np.sin(a), np.cos(b), np.sin(b), np.cos(g), np.sin(g)
    Rz1 = np.array([[ca, -sa, 0], [sa, ca, 0], [0, 0, 1]]); Ry = np.array([[cb, 0, sb], [0, 1, 0], [-sb, 0, cb]]); Rz2 = np.array([[cg, -sg, 0], [sg, cg, 0], [0, 0, 1]])
    return Rz2 @ Ry @ Rz1
def randrot():
    q = rng.normal(size=4); q /= np.linalg.norm(q); a, b, c_, d = q
    return np.array([[a*a+b*b-c_*c_-d*d, 2*(b*c_-a*d), 2*(b*d+a*c_)], [2*(b*c_+a*d), a*a-b*b+c_*c_-d*d, 2*(c_*d-a*b)], [2*(b*d-a*c_), 2*(c_*d+a*b), a*a-b*b-c_*c_+d*d]])
N, PX = 128, 2.0  # caja de 256 Å
k = fftfreq(N, d=PX); KX, KY = np.meshgrid(k, k, indexing='ij'); K2 = KX**2 + KY**2
def project(X, R, sig=3.0):
    Y = X @ R.T; img, _, _ = np.histogram2d(Y[:, 0], Y[:, 1], bins=N, range=[[-N*PX/2, N*PX/2]]*2)
    return np.real(ifft2(fft2(img) * np.exp(-2*np.pi**2*sig**2*K2)))
L300 = lam(300e3)
def ctf(df_um, Cs=2.7e7, w=0.07, B=60.0, KK=K2):
    chi = np.pi*L300*df_um*1e4*KK - 0.5*np.pi*Cs*L300**3*KK**2
    return -(np.sqrt(1-w*w)*np.sin(chi) + w*np.cos(chi)) * np.exp(-B*KK/4)
def image(p, df, snr=None):
    im = np.real(ifft2(fft2(p) * ctf(df)))
    if snr: im = im + rng.normal(scale=im.std()/np.sqrt(snr), size=im.shape)
    return im

# GroEL (sin GroES), eje de simetría 7 entre los centros de los dos anillos
G, gch = load(f'{PDB}/1AON.pdb', chains='ABCDEFGHIJKLMN'); G -= G.mean(0)
ax7 = G[np.isin(gch, list('ABCDEFG'))].mean(0) - G[np.isin(gch, list('HIJKLMN'))].mean(0); ax7 /= np.linalg.norm(ax7)
def R_from_axis(a):  # rota a -> z
    z = np.array([0, 0, 1.]); v = np.cross(a, z); s = np.linalg.norm(v); cth = a @ z
    if s < 1e-8: return np.eye(3)
    vx = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + vx + vx @ vx * (1-cth)/s**2
R0 = R_from_axis(ax7)  # eje 7 a lo largo del haz (z) = vista superior
Rx90 = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]])
views = {'superior': R0, 'lateral': Rx90 @ R0, 'inclinada 45°': rotm(0, np.pi/4, 0) @ R0, 'inclinada 70°': rotm(0.3, 1.2, 0) @ R0}
P = {kk: project(G, R) for kk, R in views.items()}

# ---------- 2. tinción negativa frente a crio ----------
f = plt.figure(figsize=(11, 6.4))
a1 = f.add_axes([0.0, 0.52, 0.5, 0.45]); a2 = f.add_axes([0.5, 0.52, 0.5, 0.45])
for a, tit in [(a1, 'A. Tinción negativa (seca, en sal de U, Mo o W)'), (a2, 'B. Crio-EM (hidratada, en hielo vítreo)')]:
    a.set_xlim(0, 10); a.set_ylim(0, 5); a.axis('off'); a.set_title(tit, fontsize=11.5, loc='left')
    a.add_patch(Rectangle((0.3, 0.6), 9.4, 0.35, color='#555')); a.text(5, 0.25, 'película de carbono sobre la rejilla', ha='center', fontsize=9, color='#444')
a1.add_patch(Polygon([[0.3, 0.95], [9.7, 0.95], [9.7, 1.5], [7.3, 1.5], [7.0, 2.6], [6.0, 2.9], [5.0, 2.6], [4.7, 1.5], [3.4, 1.5], [3.1, 2.2], [2.5, 2.4], [1.9, 2.2], [1.6, 1.5], [0.3, 1.5]], color='#3b3b3b', alpha=.75))
for cx, w_, hh in [(6.0, 1.1, 1.6), (2.5, 0.65, 1.1)]:
    a1.add_patch(Ellipse((cx, 0.95+hh/2), 2*w_*0.95, hh*0.9, color='#f4c542', ec='#a07a00'))
a1.text(8.4, 2.1, 'sal de metal\npesado (oscura:\ndispersa mucho)', fontsize=9, color='#222', ha='center')
a1.text(6.0, 3.25, 'aplanada y deshidratada', fontsize=9, color='#b01010', ha='center')
a1.annotate('', (7.6, 4.6), (7.6, 3.4), arrowprops=dict(arrowstyle='<-', lw=2, color='#1f5fbf')); a1.text(7.8, 4.0, 'e⁻', color='#1f5fbf', fontsize=12)
a2.add_patch(Rectangle((0.3, 0.95), 9.4, 2.4, color='#bfe3fb', alpha=.8)); a2.text(8.3, 3.0, 'hielo vítreo\n(~30–100 nm)', fontsize=9, color='#1f5fbf', ha='center')
for cx, cy, w_, hh, ang in [(2.2, 2.1, 0.7, 1.2, 0), (4.6, 1.8, 0.6, 1.1, 60), (6.5, 2.4, 0.7, 1.2, 90), (8.0, 1.6, 0.45, 0.8, 30)]:
    a2.add_patch(Ellipse((cx, cy), 2*w_, hh, angle=ang, color='#f4c542', ec='#a07a00'))
a2.text(4.5, 3.6, 'orientaciones al azar, forma nativa', fontsize=9, color='#2a7a2a', ha='center')
a2.annotate('', (1.2, 4.6), (1.2, 3.45), arrowprops=dict(arrowstyle='<-', lw=2, color='#1f5fbf')); a2.text(1.4, 4.0, 'e⁻', color='#1f5fbf', fontsize=12)
# imágenes simuladas
def field(proj_fun, n=5, size=384):
    F = np.zeros((size, size)); pos = [(70, 80), (195, 85), (315, 105), (100, 215), (250, 230), (90, 315), (300, 315)]
    for (x, y) in pos[:n+2]:
        p = proj_fun(); F[x-64:x+64, y-64:y+64] += p
    return F
def ns_one():
    p = project(G, randrot() if rng.random() < .3 else (views['superior'] if rng.random() < .5 else views['lateral']), sig=8)
    return p
Fns = field(ns_one); mask = (Fns > Fns.max()*0.08).astype(float)
from scipy.ndimage import gaussian_filter
stain = 0.18 + 0.82*gaussian_filter(mask, 2.5) + 0.08*gaussian_filter(rng.normal(size=Fns.shape), 1.5)
def cr_one(): return project(G, randrot() if rng.random() < .4 else (views['superior'] if rng.random() < .5 else views['lateral']))
Fcr = field(cr_one); kk_ = fftfreq(384, d=PX); KX2, KY2 = np.meshgrid(kk_, kk_, indexing='ij')
cr = np.real(ifft2(fft2(Fcr) * ctf(2.0, KK=KX2**2+KY2**2))); cr = cr + rng.normal(scale=cr.std()*2.2, size=cr.shape)
b1 = f.add_axes([0.06, 0.02, 0.38, 0.46]); b2 = f.add_axes([0.56, 0.02, 0.38, 0.46])
b1.imshow(stain.T, cmap='gray', origin='lower'); b2.imshow(gaussian_filter(cr, 0.8).T, cmap='gray', origin='lower')
for b, t in [(b1, 'Imagen: partículas CLARAS sobre fondo oscuro, mucho contraste,\nsolo la silueta (resolución 10–15 Å)'), (b2, 'Imagen: partículas algo más OSCURAS sobre gris, poco contraste\ny mucho ruido, pero con detalle interno (hasta 2–3 Å promediando)')]:
    b.set_xticks([]); b.set_yticks([]); b.set_xlabel(t, fontsize=9.5)
b1.plot([150, 200], [20, 20], color='w', lw=3); b1.text(175, 28, '10 nm', color='w', ha='center', fontsize=9)
b2.plot([20, 70], [20, 20], color='w', lw=3); b2.text(45, 28, '10 nm', color='w', ha='center', fontsize=9)
save(f, 'f5_tincion')

# ---------- 3. CTF ----------
kr = np.linspace(0, 0.5, 4000)
f, ax = plt.subplots(1, 3, figsize=(12.5, 3.9), gridspec_kw={'width_ratios': [1.6, 1, 1]})
for df, col in [(0.8, '#1f5fbf'), (2.0, '#e8202a')]:
    ax[0].plot(kr, ctf(df, KK=kr**2, B=60), color=col, lw=1.4, label=f'desenfoque {df} µm'.replace('.',','))
ax[0].plot(kr, np.exp(-60*kr**2/4), 'k--', lw=1); ax[0].plot(kr, -np.exp(-60*kr**2/4), 'k--', lw=1, label='envolvente (amortigua)')
ax[0].axhline(0, color='#888', lw=.8); ax[0].set_xlabel('Frecuencia espacial k (Å⁻¹)   →  detalles más finos'); ax[0].set_ylabel('CTF (contraste transferido)')
ax2 = ax[0].secondary_xaxis('top', functions=(lambda x: 1/np.maximum(x, 1e-3), lambda x: 1/np.maximum(x, 1e-3))); ax2.set_xticks([20, 10, 6, 5, 4]); ax2.set_xlabel('resolución d = 1/k (Å)', fontsize=9.5)
ax[0].legend(frameon=False, fontsize=9, loc='upper right'); ax[0].set_ylim(-1.15, 1.45); ax[0].set_xlim(0, 0.25)
ax[0].set_title('A. Función de transferencia de contraste', fontsize=11.5, loc='left')
for i, df in enumerate([0.8, 2.0]):
    ps = np.abs(fft2(rng.normal(size=(N, N))))**2 * ctf(df, B=40)**2
    ax[i+1].imshow(np.log(fftshift(ps)+1e-3), cmap='gray', vmin=-3); ax[i+1].set_xticks([]); ax[i+1].set_yticks([])
    ax[i+1].set_title(('B' if i == 0 else 'C') + '. Anillos de Thon, ' + f'{df}'.replace('.',',') + ' µm', fontsize=11.5, loc='left')
ax[2].set_xlabel('más desenfoque → anillos más juntos', fontsize=9.5); ax[1].set_xlabel('espectro de potencia (FFT de la imagen)', fontsize=9.5)
save(f, 'f5_ctf')

# ---------- 4. serie de desenfoque ----------
p = P['superior']
f, ax = plt.subplots(2, 5, figsize=(12.5, 5.4))
dfs = [0.0, 0.5, 1.5, 3.0, 5.0]
for i, df in enumerate(dfs):
    clean = image(p, df) if df > 0 else np.real(ifft2(fft2(p)*(-0.07)*np.exp(-60*K2/4)))
    ax[0, i].imshow(clean.T, cmap='gray', origin='lower'); ax[0, i].set_title('en foco' if df == 0 else f'{df:g} µm'.replace('.',','), fontsize=11)
    noisy = clean + rng.normal(scale=np.abs(image(p, 2.0)).std()*2.0, size=clean.shape)
    ax[1, i].imshow(gaussian_filter(noisy, 0.7).T, cmap='gray', origin='lower')
for a in ax.ravel(): a.set_xticks([]); a.set_yticks([])
ax[0, 0].set_ylabel('sin ruido', fontsize=11); ax[1, 0].set_ylabel('con ruido real\n(dosis baja)', fontsize=11)
f.suptitle('GroEL vista desde arriba, imagen simulada a 300 kV: en foco casi no se ve; al desenfocar aparece el contraste (y un halo)', fontsize=11.5, y=0.99)
save(f, 'f5_desenfoque')

# ---------- 5. promediado ----------
f, ax = plt.subplots(1, 5, figsize=(12.5, 2.9))
base = image(P['lateral'], 1.8); sd = base.std()*np.sqrt(1/0.05)
ax[0].imshow(base.T, cmap='gray', origin='lower'); ax[0].set_title('señal real (sin ruido)', fontsize=10.5)
for i, n in enumerate([1, 10, 100, 1000]):
    av = base + rng.normal(scale=sd/np.sqrt(n), size=base.shape)
    ax[i+1].imshow(av.T, cmap='gray', origin='lower'); ax[i+1].set_title(f'N = {n}\nSNR ≈ {0.05*n:g}'.replace('.',','), fontsize=10.5)
for a in ax: a.set_xticks([]); a.set_yticks([])
f.suptitle('GroEL de perfil (simulado): una sola imagen es casi todo ruido (SNR ≈ 0,05); promediando N imágenes iguales, el ruido baja como √N', fontsize=11, y=1.07)
save(f, 'f5_promedio')

# ---------- 6. clases 2D ----------
f, ax = plt.subplots(2, 4, figsize=(11, 5.6))
for i, (nm, pp) in enumerate(P.items()):
    im1 = image(pp, 1.8); ax[0, i].imshow((im1 + rng.normal(scale=im1.std()*4.5, size=im1.shape)).T, cmap='gray', origin='lower')
    av = im1 + rng.normal(scale=im1.std()*4.5/np.sqrt(300), size=im1.shape)
    ax[1, i].imshow(av.T, cmap='gray', origin='lower'); ax[0, i].set_title(f'vista {nm}', fontsize=11)
for a in ax.ravel(): a.set_xticks([]); a.set_yticks([])
ax[0, 0].set_ylabel('una partícula\n(micrografía)', fontsize=11); ax[1, 0].set_ylabel('clase 2D\n(promedio de ~300)', fontsize=11)
save(f, 'f5_clases2d')

# ---------- 7. FSC con dos medios mapas de beta-galactosidasa ----------
Xb, _ = load(f'{PDB}/6CVM.pdb', ca=False); Xb -= Xb.mean(0)
n3, px3 = 160, 1.2
H3, _ = np.histogramdd(Xb, bins=n3, range=[[-n3*px3/2, n3*px3/2]]*3)
k1 = fftfreq(n3, d=px3); KX3, KY3, KZ3 = np.meshgrid(k1, k1, k1, indexing='ij', sparse=True); KK3 = KX3**2+KY3**2+KZ3**2
F0 = fftn(H3) * np.exp(-2*np.pi**2*0.6**2*KK3)
kr3 = np.sqrt(KK3); shells = np.minimum((kr3/ (0.5/px3) * 80).astype(int), 80)
def fsc(Fa, Fb):
    num = np.bincount(shells.ravel(), np.real(Fa*np.conj(Fb)).ravel(), 81)
    da = np.bincount(shells.ravel(), (np.abs(Fa)**2).ravel(), 81); db = np.bincount(shells.ravel(), (np.abs(Fb)**2).ravel(), 81)
    return num/np.sqrt(da*db)
kax = (np.arange(81)+0.5)/80*(0.5/px3)
res = {}
for nm, Bf, nl in [('mapa bueno', 25, 1.0), ('mapa peor', 120, 1.0)]:
    S = F0*np.exp(-Bf*KK3/4); sc = np.sqrt(np.mean(np.abs(S)**2))
    A = S + nl*sc*0.6*(rng.normal(size=S.shape)+1j*rng.normal(size=S.shape)); Bm = S + nl*sc*0.6*(rng.normal(size=S.shape)+1j*rng.normal(size=S.shape))
    res[nm] = fsc(A, Bm)
f, ax = plt.subplots(figsize=(8.2, 4.4))
for (nm, cv), col in zip(res.items(), ['#1f5fbf', '#e8202a']):
    ax.plot(kax[1:], cv[1:], color=col, lw=2.3, label=nm)
    j = np.where(cv[1:] < 0.143)[0][0]+1; x0 = np.interp(0.143, [cv[j], cv[j-1]], [kax[j], kax[j-1]])
    ax.plot(x0, 0.143, 'o', color=col, ms=8); ax.annotate(f'{1/x0:.1f} Å'.replace('.',','), (x0, 0.143), xytext=(6, 12), textcoords='offset points', color=col, fontweight='bold')
ax.axhline(0.143, color='#2bb04a', ls='--', lw=1.4); ax.text(0.01, 0.08, 'umbral 0,143 (medios mapas independientes)', color='#2bb04a', fontsize=9.5, ha='left')
ax.axhline(0.5, color='#999', ls=':', lw=1.2); ax.text(0.405, 0.53, 'umbral 0,5 (criterio antiguo)', color='#777', fontsize=9.5, ha='right')
ax.set_xlabel('Frecuencia espacial (1/Å)'); ax.set_ylabel('FSC'); ax.set_ylim(-0.08, 1.05); ax.set_xlim(0, 0.42)
a2 = ax.secondary_xaxis('top', functions=(lambda x: 1/np.maximum(x, 1e-3), lambda x: 1/np.maximum(x, 1e-3))); a2.set_xticks([10, 6, 4, 3, 2.5]); a2.set_xlabel('resolución (Å)', fontsize=10)
ax.legend(frameon=False, loc='upper right', bbox_to_anchor=(1, 0.93))
save(f, 'f5_fsc')

# ---------- 8. mapas de un fragmento de lisozima (res. 1-40, hélices A y B) a varias resoluciones (.cube para 3Dmol) ----------
def load_res(fn, r0, r1):
    X = []
    for l in open(fn):
        if l.startswith('ATOM') and r0 <= int(l[22:26]) <= r1 and l[16] in ' A': X.append([float(l[30:38]), float(l[38:46]), float(l[46:54])])
    return np.array(X)
Xl = load_res(f'{PDB}/1LYZ.pdb', 1, 40); cen = Xl.mean(0)
with open(f'{OUT}/lyz_frag.pdb', 'w') as fo:
    for l in open(f'{PDB}/1LYZ.pdb'):
        if l.startswith('ATOM') and 1 <= int(l[22:26]) <= 40: fo.write(l)
n4, px4 = 96, 0.5; org = cen - n4*px4/2
H4, _ = np.histogramdd(Xl - org, bins=n4, range=[[0, n4*px4]]*3)
k4 = fftfreq(n4, d=px4); a_, b_, c4 = np.meshgrid(k4, k4, k4, indexing='ij', sparse=True); KK4 = a_**2+b_**2+c4**2
B2A = 1/0.529177; vol = 40*110*1.21
for R in [2, 4, 8, 15]:
    sg = 0.225*R; D = np.real(ifftn(fftn(H4)*np.exp(-2*np.pi**2*sg**2*KK4)))
    frac = {2: 0.5, 4: 0.85, 8: 1.1, 15: 1.3}[R]
    iso = np.sort(D.ravel())[::-1][int(vol*frac/px4**3)]
    with open(f'{OUT}/lyz_{R}A.cube', 'w') as fh:
        fh.write(f'lisozima {R} A\niso {iso:.6g}\n')
        fh.write(f'{1:5d}{org[0]*B2A:12.6f}{org[1]*B2A:12.6f}{org[2]*B2A:12.6f}\n')
        for i in range(3): v = [0, 0, 0]; v[i] = px4*B2A; fh.write(f'{n4:5d}{v[0]:12.6f}{v[1]:12.6f}{v[2]:12.6f}\n')
        fh.write(f'{6:5d}{0.0:12.6f}{cen[0]*B2A:12.6f}{cen[1]*B2A:12.6f}{cen[2]*B2A:12.6f}\n')
        vals = D.ravel()
        for i in range(0, len(vals), 6): fh.write(' '.join(f'{x:.4e}' for x in vals[i:i+6]) + '\n')
    open(f'{OUT}/lyz_{R}A.iso', 'w').write(f'{iso}')
    print('cube', R, iso)

# ---------- 9. hielo con partículas de GroEL (archivo .cube) ----------
nx, ny, nz, p9 = 120, 120, 44, 6.0
Hi = np.zeros((nx, ny, nz)); Gs = G[::2]
cents = [(150, 160), (420, 140), (600, 230), (260, 400), (520, 470), (140, 610), (380, 640), (620, 610)]
for (x, y) in cents:
    R = randrot() if rng.random() < .5 else [views['superior'], views['lateral']][int(rng.random()*2)]
    Y = Gs @ R.T + np.array([x, y, nz*p9/2 + rng.uniform(-25, 25)])
    h_, _ = np.histogramdd(Y, bins=(nx, ny, nz), range=[[0, nx*p9], [0, ny*p9], [0, nz*p9]]); Hi += h_
Hi = gaussian_filter(Hi, 1.6)
with open(f'{OUT}/hielo.cube', 'w') as fh:
    fh.write('hielo\nGroEL\n'); fh.write(f'{1:5d}{0:12.6f}{0:12.6f}{0:12.6f}\n')
    for i, nn in enumerate((nx, ny, nz)): v = [0, 0, 0]; v[i] = p9*B2A; fh.write(f'{nn:5d}{v[0]:12.6f}{v[1]:12.6f}{v[2]:12.6f}\n')
    fh.write(f'{6:5d}{0.0:12.6f}{0:12.6f}{0:12.6f}{0:12.6f}\n'); vals = Hi.ravel()
    for i in range(0, len(vals), 6): fh.write(' '.join(f'{x:.4e}' for x in vals[i:i+6]) + '\n')
open(f'{OUT}/hielo.iso', 'w').write(f'{np.sort(Hi.ravel())[::-1][int(0.06*Hi.size)]}')
np.save(f'{OUT}/groel_views.npy', np.array([views['superior'], views['lateral']]))
print('ok hielo')
np.save(f'{OUT}/groel_proj.npy', np.array([image(P['superior'], 1.8), image(P['lateral'], 1.8)]))
