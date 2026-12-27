# Más dibujos 3D del Tema 4 (SAXS): la idea, el radio de giro, el vector q, qué mira cada zona de q,
# el contraste y la calidad de la muestra. uso: python jobs_T04c.py OUTDIR PDBDIR -> jobs_T04c.json ; node t6.js jobs_T04c.json OUTDIR
import sys, json, numpy as np
from numpy.fft import fftn, ifftn, fftfreq
OUT, PDB = sys.argv[1], sys.argv[2]
rng = np.random.default_rng(7)
def atoms(fn, keep=lambda l: True):
    L = []
    for l in open(fn):
        if l.startswith('ENDMDL'): break
        if l.startswith('ATOM') and l[16] in ' A' and keep(l): L.append(l)
    return L
def xyz(L): return np.array([[float(l[30:38]), float(l[38:46]), float(l[46:54])] for l in L])
def wpdb(fn, L, X):
    with open(fn, 'w') as f:
        for l, x in zip(L, X): f.write(l[:30] + f'{x[0]:8.3f}{x[1]:8.3f}{x[2]:8.3f}' + l[54:])
    return fn
def rot(ax, deg):
    a = np.radians(deg); c, s = np.cos(a), np.sin(a)
    return {'x': np.array([[1, 0, 0], [0, c, -s], [0, s, c]]), 'y': np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]]), 'z': np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])}[ax]
def randR(): return rot('x', rng.uniform(0, 360)) @ rot('y', rng.uniform(0, 360)) @ rot('z', rng.uniform(0, 360))
def cube(name, X, res, n=72, px=1.0, frac=1.2):
    """mapa de densidad de baja resolución (gaussianas) -> .cube en Bohr; devuelve (archivo, iso)"""
    cen = X.mean(0); org = cen - n*px/2
    H, _ = np.histogramdd(X - org, bins=n, range=[[0, n*px]]*3)
    k = fftfreq(n, d=px); a, b, c = np.meshgrid(k, k, k, indexing='ij', sparse=True)
    D = np.real(ifftn(fftn(H)*np.exp(-2*np.pi**2*(0.225*res)**2*(a**2 + b**2 + c**2))))
    iso = np.sort(D.ravel())[::-1][int(len(X)*12*frac/px**3)]
    B = 1/0.529177; fn = f'{OUT}/{name}.cube'
    with open(fn, 'w') as fh:
        fh.write(f'{name}\nmapa\n{1:5d}{org[0]*B:12.6f}{org[1]*B:12.6f}{org[2]*B:12.6f}\n')
        for i in range(3): v = [0, 0, 0]; v[i] = px*B; fh.write(f'{n:5d}{v[0]:12.6f}{v[1]:12.6f}{v[2]:12.6f}\n')
        fh.write(f'{6:5d}{0.0:12.6f}{cen[0]*B:12.6f}{cen[1]*B:12.6f}{cen[2]*B:12.6f}\n')
        v = D.ravel()
        for i in range(0, len(v), 6): fh.write(' '.join(f'{x:.4e}' for x in v[i:i+6]) + '\n')
    return fn, float(iso)
def chain2(n, seed, stiff=0.9):
    r = np.random.default_rng(seed); X = [np.zeros(3)]; d = np.array([1., 0, 0])
    while len(X) < n:
        v = stiff*d + r.normal(size=3)*0.6; v /= np.linalg.norm(v); p = X[-1] + 3.8*v
        if len(X) > 3 and np.min(np.linalg.norm(np.array(X[:-3]) - p, axis=1)) < 4.5: continue
        X.append(p); d = v
    return np.array(X)
jobs = []
RED, BLU, GRN, ORA, TUR, PUR = '#e8202a', '#1f3fd1', '#1a8a3a', '#f2a541', '#18b4c8', '#8e44ad'
L = atoms(f'{PDB}/1LYZ.pdb'); X = xyz(L); X -= X.mean(0); pl = wpdb(f'{OUT}/lyz0.pdb', L, X)
CA = X[[i for i, l in enumerate(L) if l[12:16] == ' CA ']]
rg = np.sqrt(((CA - CA.mean(0))**2).sum(1).mean())
# ---------- 1. La idea: cristal = átomos; disolución = moléculas girando al azar -> solo la silueta ----------
jobs.append({'name': 'x4c_atomos', 'w': 480, 'h': 440, 'models': [{'pdb': pl, 'mode': 'stick', 'cs': 'grayCarbon', 'r': 0.18}], 'zoom': 1.0})
mods = []
for k in range(14):
    c = rng.uniform(-75, 75, 3); c[2] *= 0.4
    mods.append({'pdb': wpdb(f'{OUT}/sol{k}.pdb', L, X @ randR().T + c), 'mode': 'color', 'color': RED})
w = [[*rng.uniform(-100, 100, 2), rng.uniform(-40, 40), 1.3, '#9ad0f5'] for _ in range(260)]
jobs.append({'name': 'x4c_disol', 'w': 560, 'h': 460, 'models': mods, 'spheres': w, 'zoom': 1.0, 'rot': [['x', -30]]})
f20, i20 = cube('lyz20', X, 20, frac=1.6)
jobs.append({'name': 'x4c_silueta', 'w': 480, 'h': 440, 'models': [{'pdb': pl, 'mode': 'color', 'color': '#bbbbbb', 'op': 0.6}], 'vols': [{'file': f20, 'iso': i20, 'color': RED, 'op': 0.55}], 'zoom': 1.0})
# ---------- 2. Radio de giro: distancias r_i al centro y esfera de radio Rg ----------
d = np.linalg.norm(CA, axis=1)
sel = np.argsort(d)[::max(1, len(d)//9)][:9]
cols = ['#%02x%02x%02x' % (int(40 + 215*t), 60, int(230 - 200*t)) for t in (d - d.min())/(d.max() - d.min())]
sp = [list(p) + [0.9, c_] for p, c_ in zip(CA, cols)] + [[0, 0, 0, 1.6, '#000000'], [0, 0, 0, rg, '#f5b400', 0.25]]
cy = [{'a': [0, 0, 0], 'b': list(CA[i]), 'r': 0.45, 'c': '#111111'} for i in sel]
lab = [{'t': 'centro', 'p': [0, -3, 0], 's': 18, 'off': {'x': 0, 'y': -18}}] + [{'t': f'r{j+1}', 'p': list(CA[i]*1.08), 's': 22, 'c': '#000', 'bgo': 0.6} for j, i in enumerate(sel[:5])]
jobs.append({'name': 'x4c_rg_ri', 'w': 520, 'h': 480, 'models': [], 'spheres': sp, 'cyl': cy, 'labels': lab, 'zoom': 1.0})
jobs.append({'name': 'x4c_rg_pleg', 'w': 480, 'h': 440, 'models': [{'pdb': pl, 'mode': 'color', 'color': RED}], 'spheres': [[0, 0, 0, rg, '#f5b400', 0.28], [0, 0, 0, 1.4, '#000']],
             'cyl': [{'a': [0, 0, 0], 'b': [0, rg, 0], 'r': 0.45, 'c': '#000'}], 'labels': [{'t': f'Rg = {rg:.0f} Å', 'p': [2, rg/2, 0], 's': 22, 'bg': '#ffe9a8'}], 'zoom': 1.0})
C = chain2(129, 3); C -= C.mean(0); rgc = np.sqrt((C**2).sum(1).mean())
cy = [{'a': list(C[i]), 'b': list(C[i+1]), 'r': 0.9, 'c': ORA} for i in range(len(C)-1)]
jobs.append({'name': 'x4c_rg_unf', 'w': 480, 'h': 440, 'models': [], 'cyl': cy + [{'a': [0, 0, 0], 'b': [0, rgc, 0], 'r': 0.6, 'c': '#000'}],
             'spheres': [[0, 0, 0, rgc, '#f5b400', 0.22], [0, 0, 0, 2.0, '#000']], 'labels': [{'t': f'Rg = {rgc:.0f} Å', 'p': [3, rgc/2, 0], 's': 22, 'bg': '#ffe9a8'}], 'zoom': 1.0})
print('Rg plegada', rg, 'desplegada', rgc)
# ---------- 3. El vector q: k_i entra, k_f sale a 2θ, q = k_f − k_i ----------
k = 45; th = np.radians(22)
ki0 = np.array([-k, 0, 0]); kf = k*np.array([np.cos(2*th), np.sin(2*th), 0])
jobs.append({'name': 'x4c_q', 'w': 720, 'h': 420, 'models': [{'pdb': wpdb(f'{OUT}/lyzq.pdb', L, X*0.35), 'mode': 'color', 'color': '#999999'}],
    'arrows': [{'a': list(ki0), 'b': [-3, 0, 0], 'r': 1.8, 'c': BLU}, {'a': [3*np.cos(2*th), 3*np.sin(2*th), 0], 'b': list(kf), 'r': 1.8, 'c': RED},
               {'a': [k, 0, 0], 'b': list(kf), 'r': 1.8, 'c': GRN}],
    'cyl': [{'a': [0, 0, 0], 'b': [k + 6, 0, 0], 'r': 0.35, 'c': BLU, 'op': 0.5}] + [{'a': [14*np.cos(t), 14*np.sin(t), 0], 'b': [14*np.cos(t+0.06), 14*np.sin(t+0.06), 0], 'r': 0.3, 'c': '#000'} for t in np.arange(0, 2*th, 0.06)],
    'zoomto': 1, 'labels': [{'t': 'ki (entra)', 'p': [-k*0.6, 0, 0], 'c': BLU, 's': 26, 'off': {'x': 0, 'y': -30}}, {'t': 'kf (sale)', 'p': list(kf*0.6), 'c': RED, 's': 26, 'off': {'x': -70, 'y': 10}},
               {'t': 'Q', 'p': list((np.array([k, 0, 0]) + kf)/2), 'c': GRN, 's': 26, 'off': {'x': 20, 'y': -60}}, {'t': '2θ', 'p': [17*np.cos(th), 17*np.sin(th), 0], 's': 22, 'bgo': 0},
               {'t': 'proteína', 'p': [0, -10, 0], 's': 20, 'c': '#555', 'bgo': 0}], 'zoom': 1.45})
# ---------- 4. Qué mira cada zona de q: tamaño global / forma / detalles ----------
f12, i12 = cube('lyz12', X, 12, frac=1.3)
jobs.append({'name': 'x4c_qbajo', 'w': 440, 'h': 420, 'models': [{'pdb': pl, 'mode': 'color', 'color': '#888888'}], 'spheres': [[0, 0, 0, rg*1.29, '#e8202a', 0.3]], 'zoom': 1.0})
jobs.append({'name': 'x4c_qmedio', 'w': 440, 'h': 420, 'models': [], 'vols': [{'file': f12, 'iso': i12, 'color': BLU, 'op': 0.85}], 'zoom': 1.0})
jobs.append({'name': 'x4c_qalto', 'w': 440, 'h': 420, 'models': [{'pdb': pl}], 'zoom': 1.0})
# ---------- 5. Contraste: proteína y ADN frente al agua ----------
ws = [[*rng.uniform(-34, 34, 3), 1.0, '#9ad0f5'] for _ in range(900)]
from scipy.spatial import cKDTree
kd = cKDTree(X); ws = [w_ for w_ in ws if kd.query(w_[:3])[0] > 3.5]
jobs.append({'name': 'x4c_prot_agua', 'w': 440, 'h': 420, 'models': [{'pdb': pl, 'mode': 'sphere', 'color': RED, 'scale': 0.8}], 'spheres': ws, 'zoom': 1.0})
LD = atoms(f'{PDB}/1BNA.pdb'); XD = xyz(LD); XD -= XD.mean(0); pd = wpdb(f'{OUT}/bna0.pdb', LD, XD @ rot('x', 90).T)
jobs.append({'name': 'x4c_adn', 'w': 440, 'h': 420, 'models': [{'pdb': pd, 'mode': 'sphere', 'color': BLU, 'scale': 0.8}], 'zoom': 1.0})
# ---------- 6. Calidad de la muestra: monodispersa / mezcla / agregada ----------
def caja(name, units):
    mods = []
    for k_, (pts, col) in enumerate(units):
        Rr = randR()
        for j_, p in enumerate(pts):
            mods.append({'pdb': wpdb(f'{OUT}/{name}{k_}_{j_}.pdb', L, X @ (Rr @ randR()).T + p), 'mode': 'color', 'color': col})
    jobs.append({'name': name, 'w': 480, 'h': 440, 'models': mods, 'boxes': [{'c': [0, 0, 0], 'd': [190, 190, 40], 'col': '#dff1ff', 'op': 0.25}], 'rot': [['x', -40]], 'zoom': 0.95})
grid = [np.array([x, y, 0]) for x in (-60, 0, 60) for y in (-60, 0, 60)]
caja('x4c_mono', [([g], GRN) for g in grid])
mix = []
for i_, g in enumerate(grid):
    n_ = [1, 2, 1, 3, 1, 2, 1, 1, 2][i_]; mix.append(([g + np.array([30*j, 0, 0]) - np.array([15*(n_-1), 0, 0]) for j in range(n_)], ORA))
caja('x4c_mezcla', mix)
clump = [np.array([-35, 20, 0]) + rng.normal(0, 16, 3)*np.array([1, 1, 0.5]) for _ in range(11)]
caja('x4c_agreg', [([g], RED) for g in grid[3:]] + [(clump, '#a01010')])
json.dump(jobs, open('jobs_T04c.json', 'w'), default=float); print(len(jobs))
