# Escenas 3D que acompañan a las gráficas del Tema 4 (SAXS): «la gráfica y, al lado, lo que la produce».
# uso: python jobs_T04b.py OUTDIR PDBDIR -> jobs_T04b.json ; node t6.js jobs_T04b.json OUTDIR ; python compose_T04b.py OUTDIR IMGDIR
import sys, json, numpy as np
OUT, PDB = sys.argv[1], sys.argv[2]
rng = np.random.default_rng(4)
def atoms(fn, keep=lambda l: True):
    out = []
    for l in open(fn):
        if l.startswith('ENDMDL'): break
        if l.startswith('ATOM') and l[16] in ' A' and keep(l): out.append(l)
    return out
def xyz(L): return np.array([[float(l[30:38]), float(l[38:46]), float(l[46:54])] for l in L])
def wpdb(fn, L, X, chain=None):
    with open(fn, 'w') as fo:
        for l, x in zip(L, X):
            l2 = l[:30] + f'{x[0]:8.3f}{x[1]:8.3f}{x[2]:8.3f}' + l[54:]
            if chain: l2 = l2[:21] + chain + l2[22:]
            fo.write(l2)
    return fn
def rot(ax, deg):
    a = np.radians(deg); c, s = np.cos(a), np.sin(a)
    return {'x': np.array([[1, 0, 0], [0, c, -s], [0, s, c]]), 'y': np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]]), 'z': np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])}[ax]
def chain2(n, seed, stiff=0.9):   # la misma cadena «desplegada» que usa figs_T04.py para su curva
    r = np.random.default_rng(seed); X = [np.zeros(3)]; d = np.array([1., 0, 0])
    while len(X) < n:
        v = stiff * d + r.normal(size=3) * 0.6; v /= np.linalg.norm(v); p = X[-1] + 3.8 * v
        if len(X) > 3 and np.min(np.linalg.norm(np.array(X[:-3]) - p, axis=1)) < 4.5: continue
        X.append(p); d = v
    return np.array(X)
jobs = []
LYZ = atoms(f'{PDB}/1LYZ.pdb'); CAM = atoms(f'{PDB}/1CLL.pdb'); RSL = atoms(f'{PDB}/2BT9.pdb')
Xl, Xc, Xr = xyz(LYZ), xyz(CAM), xyz(RSL)
def one(name, pdb, mode=None, color=None, zoom=1.0, rotl=None, w=480, h=440, extra=None):
    m = {'pdb': pdb}
    if mode: m['mode'] = mode
    if color: m['color'] = color
    j = {'name': name, 'w': w, 'h': h, 'models': [m], 'zoom': zoom}
    if rotl: j['rot'] = rotl
    if extra: j.update(extra)
    jobs.append(j)
# --- las cuatro moléculas de las curvas ---
RED, BLU, GRN, ORA, TUR = '#e8202a', '#1f3fd1', '#1a8a3a', '#f2a541', '#18b4c8'   # los mismos colores que las curvas de figs_T04.py
pl, pc, pr_ = wpdb(f'{OUT}/lyz.pdb', LYZ, Xl - Xl.mean(0)), wpdb(f'{OUT}/cam.pdb', CAM, Xc - Xc.mean(0)), wpdb(f'{OUT}/rsl.pdb', RSL, Xr - Xr.mean(0))
one('x4b_lyz', pl, mode='color', color=RED)
one('x4b_lyz_k', pl, mode='color', color='#333333')
one('x4b_cam', pc, mode='color', color=BLU)
jobs.append({'name': 'x4b_rsl', 'w': 480, 'h': 440, 'models': [{'pdb': pr_, 'mode': 'chain', 'colors': [GRN, '#4fc06a', '#0d5c25']}], 'zoom': 1.0})
jobs.append({'name': 'x4b_rsl_y', 'w': 480, 'h': 440, 'models': [{'pdb': pr_, 'mode': 'chain', 'colors': ['#9bbf3a', '#c4dc6e', '#6f8f1c']}], 'zoom': 1.0})
C = chain2(129, 3); C -= C.mean(0)
cy = [{'a': list(C[i]), 'b': list(C[i+1]), 'r': 0.9, 'c': ORA} for i in range(len(C)-1)]
jobs.append({'name': 'x4b_coil', 'w': 480, 'h': 440, 'models': [], 'cyl': cy, 'zoom': 1.0})
# --- I(0): una subunidad frente al trímero ---
RA = [l for l in RSL if l[21] == 'A']
one('x4b_rsl_a', wpdb(f'{OUT}/rsl_a.pdb', RA, xyz(RA) - Xr.mean(0)), mode='color', color='#18b4c8', zoom=0.75)
# --- Guinier: monómero frente a agregado ---
agg, L_ = [], []
cen = [np.zeros(3)]
while len(cen) < 9:
    p = cen[rng.integers(len(cen))] + rng.normal(size=3)/np.linalg.norm(rng.normal(size=3))*0
    v = rng.normal(size=3); v /= np.linalg.norm(v); p = cen[rng.integers(len(cen))] + 36*v
    if min(np.linalg.norm(np.array(cen) - p, axis=1)) > 33: cen.append(p)
mods = []
cols = ['#e8202a', '#18b4c8', '#f2a900', '#7a3fc0', '#2bb04a', '#ff7fbf', '#8c7252', '#1f5fbf', '#555555']
for k, c in enumerate(cen):
    R = rot('x', rng.uniform(0, 360)) @ rot('y', rng.uniform(0, 360))
    mods.append({'pdb': wpdb(f'{OUT}/agg{k}.pdb', LYZ, (Xl - Xl.mean(0)) @ R.T + c), 'mode': 'color', 'color': ['#e8202a', '#b8141c', '#ff5a5f'][k % 3]})
jobs.append({'name': 'x4b_agreg', 'w': 520, 'h': 480, 'models': mods, 'zoom': 1.0})
mods = []
for k, c in enumerate([np.array([i, j, l])*34 for i in (-1, 0, 1) for j in (-1, 0, 1) for l in (0, 1)]):
    R = rot('x', rng.uniform(0, 360)) @ rot('y', rng.uniform(0, 360))
    mods.append({'pdb': wpdb(f'{OUT}/rep{k}.pdb', LYZ, (Xl - Xl.mean(0)) @ R.T + c), 'mode': 'color', 'color': ['#1f3fd1', '#4a6ae0', '#132a9a'][k % 3]})
jobs.append({'name': 'x4b_repul', 'w': 520, 'h': 480, 'models': mods, 'zoom': 0.9})
# --- montaje 3D: fuente -> capilar con proteínas -> detector con anillos ---
sph = []
for r_, I in [(6, 1.0), (11, 0.75), (16, 0.5), (21, 0.33), (26, 0.2)]:
    n = int(2*np.pi*r_/2.2)
    for t in np.linspace(0, 2*np.pi, n, endpoint=False):
        g = int(255*(1-I)); sph.append([80, r_*np.cos(t), r_*np.sin(t), 0.9, '#%02x%02xff' % (120 + g//2, 60 + g//2)])
prot = [[rng.uniform(-1.6, 1.6), rng.uniform(-1.6, 1.6), rng.uniform(-8, 8), 0.55, '#e8202a'] for _ in range(40)]
rays = []
for t in np.linspace(0, 2*np.pi, 10, endpoint=False):
    for r_ in (11, 21): rays.append({'a': [0, 0, 0], 'b': [80, r_*np.cos(t), r_*np.sin(t)], 'r': 0.12, 'c': '#b08ad0'})
jobs.append({'name': 'x4b_montaje', 'w': 900, 'h': 460, 'models': [], 'spheres': sph + prot + [[80.5, 0, 0, 1.6, '#000']], 'cyl': rays + [{'a': [0, 0, -10], 'b': [0, 0, 10], 'r': 2.2, 'c': '#bfe3ff', 'op': 0.45}],
             'boxes': [{'c': [81, 0, 0], 'd': [0.6, 64, 64], 'col': '#eef2f8', 'op': 0.9}, {'c': [-55, 0, 0], 'd': [14, 10, 10], 'col': '#555', 'op': 1}],
             'arrows': [{'a': [-48, 0, 0], 'b': [-3, 0, 0], 'r': 0.9, 'c': '#7a3fc0'}],
             'labels': [{'t': 'fuente', 'p': [-55, 0, 10], 's': 20}, {'t': 'capilar', 'p': [0, 0, -16], 'c': '#b01010', 's': 20},
                        {'t': 'detector', 'p': [80, 0, 38], 's': 20}],
             'rot': [['y', -42], ['x', 14]], 'zoom': 1.7})
# --- resta del tampón: capilar con tampón y capilar con proteína ---
def capilar(name, with_prot):
    w = [[rng.uniform(-8, 8), rng.uniform(-8, 8), rng.uniform(-30, 30), 0.45, '#5aa9e6'] for _ in range(500)]
    mods = []
    if with_prot:
        for k, z in enumerate([-20, 0, 20]):
            R = rot('x', rng.uniform(0, 360)) @ rot('z', rng.uniform(0, 360))
            mods.append({'pdb': wpdb(f'{OUT}/cap{k}.pdb', LYZ, (Xl - Xl.mean(0)) @ R.T * 0.42 + np.array([0, 0, z])), 'mode': 'color', 'color': '#1f3fd1'})
    jobs.append({'name': name, 'w': 300, 'h': 520, 'models': mods, 'spheres': w, 'cyl': [{'a': [0, 0, -34], 'b': [0, 0, 34], 'r': 10, 'c': '#dfefff', 'op': 0.25}], 'rot': [['x', -80]], 'zoom': 1.0})
capilar('x4b_tampon', False); capilar('x4b_muestra', True)
# --- Enero 2025: trímero frente a lámina de trímeros unidos por Q7 ---
T = Xr - Xr.mean(0); u, s_, vt = np.linalg.svd(T); e1, e2 = vt[0], vt[1]
mods = []
for i in range(-1, 2):
    for j in range(-1, 2):
        mods.append({'pdb': wpdb(f'{OUT}/lam{i+1}{j+1}.pdb', RSL, T + 62*(i*e1 + j*e2)), 'mode': 'chain', 'colors': ['#2e9a2e', '#5cc45c', '#176b17']})
jobs.append({'name': 'x4b_lamina', 'w': 560, 'h': 520, 'models': mods, 'zoom': 1.0})
json.dump(jobs, open('jobs_T04b.json', 'w')); print(len(jobs))
