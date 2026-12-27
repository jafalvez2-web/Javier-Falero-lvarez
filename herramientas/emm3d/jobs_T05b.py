# Escenas 3D nuevas del Tema 5 (microscopía): microscopio TEM y SEM, tinción negativa frente a hielo,
# tomografía y cristal 2D. uso: python jobs_T05b.py OUTDIR PDBDIR -> jobs_T05b.json ; node t6.js jobs_T05b.json OUTDIR
import sys, json, numpy as np
OUT, PDB = sys.argv[1], sys.argv[2]
rng = np.random.default_rng(5)
def atoms(fn, keep=lambda l: True):
    L = []
    for l in open(fn):
        if l.startswith('ENDMDL'): break
        if l.startswith('ATOM') and l[16] in ' A' and keep(l): L.append(l)
    return L
def xyz(L): return np.array([[float(l[30:38]), float(l[38:46]), float(l[46:54])] for l in L])
def wpdb(fn, L, X, ch=None):
    with open(fn, 'w') as f:
        for l, x in zip(L, X):
            l2 = l[:30] + f'{x[0]:8.3f}{x[1]:8.3f}{x[2]:8.3f}' + l[54:]
            f.write(l2 if ch is None else l2[:21] + ch + l2[22:])
    return fn
def ring(z, R, c, n=40, r=1.6, x0=0):   # una lente magnética: anillo de cilindros
    t = np.linspace(0, 2*np.pi, n+1)
    return [{'a': [x0 + R*np.cos(t[i]), R*np.sin(t[i]), z], 'b': [x0 + R*np.cos(t[i+1]), R*np.sin(t[i+1]), z], 'r': r, 'c': c} for i in range(n)]
jobs = []
# ---------- 1. TEM: columna ----------
cy, sp = [], []
LEN = '#b87333'
for z, R in [(70, 12), (58, 12), (28, 10), (8, 12), (-8, 12)]: cy += ring(z, R, LEN, r=2.2)
beam = [(95, 1.5), (70, 6), (58, 1.0), (40, 3.5), (28, 5), (18, 0.8), (8, 3), (-8, 8), (-30, 18)]   # perfil del haz
for (z1, w1), (z2, w2) in zip(beam[:-1], beam[1:]):
    for t in np.linspace(0, 2*np.pi, 8, endpoint=False):
        cy.append({'a': [w1*np.cos(t), w1*np.sin(t), z1], 'b': [w2*np.cos(t), w2*np.sin(t), z2], 'r': 0.25, 'c': '#2a7fff'})
sp += [[rng.uniform(-3, 3), rng.uniform(-3, 3), 40 + rng.uniform(-0.4, 0.4), 0.55, '#e8202a'] for _ in range(25)]
jobs.append({'name': 'x5b_tem', 'w': 560, 'h': 820, 'models': [], 'cyl': cy, 'spheres': sp,
    'boxes': [{'c': [0, 0, 100], 'd': [10, 10, 10], 'col': '#444', 'op': 1}, {'c': [0, 0, 40], 'd': [9, 9, 0.4], 'col': '#9ad0f5', 'op': 0.6},
              {'c': [0, 0, -31], 'd': [40, 40, 1.2], 'col': '#3a3a3a', 'op': 1}],
    'labels': [{'t': 'cañón de electrones', 'p': [8, 0, 100], 's': 18}, {'t': 'condensadoras', 'p': [16, 0, 64], 's': 18, 'c': '#8a4a10'},
               {'t': 'MUESTRA', 'p': [9, 0, 40], 's': 18, 'c': '#b01010'}, {'t': 'objetivo', 'p': [14, 0, 28], 's': 18, 'c': '#8a4a10'},
               {'t': 'proyectoras', 'p': [16, 0, 0], 's': 18, 'c': '#8a4a10'}, {'t': 'detector DEBAJO', 'p': [22, 0, -31], 's': 18}],
    'rot': [['x', -78], ['z', 0]], 'zoom': 1.0})
# ---------- 2. SEM: haz que barre la superficie, detector al lado ----------
sp = []
for x in np.arange(-30, 31, 2.2):
    for y in np.arange(-20, 21, 2.2):
        h = 9*np.exp(-((x-6)**2 + y**2)/60) + 6*np.exp(-((x+14)**2 + (y-6)**2)/40) + rng.normal(0, 0.2)
        sp.append([x, y, h, 1.25, '#c9b48a'])
cy = [{'a': [0, 0, 60], 'b': [6, 0, 10], 'r': 0.6, 'c': '#2a7fff'}]
arr = [{'a': [6, 0, 10], 'b': [30, 12, 26], 'r': 0.5, 'c': '#e8202a'}, {'a': [6, 0, 10], 'b': [27, 6, 30], 'r': 0.5, 'c': '#e8202a'}]
jobs.append({'name': 'x5b_sem', 'w': 640, 'h': 560, 'models': [], 'spheres': sp, 'cyl': cy, 'arrows': arr,
    'boxes': [{'c': [34, 12, 28], 'd': [6, 10, 6], 'col': '#3a3a3a', 'op': 1}],
    'labels': [{'t': 'haz fino que BARRE', 'p': [0, 0, 62], 's': 18, 'c': '#1f5fbf'}, {'t': 'detector AL LADO', 'p': [22, 12, 40], 's': 18},
               {'t': 'superficie (relieve)', 'p': [-20, 18, 2], 's': 18, 'c': '#6a5020'}],
    'rot': [['x', -62], ['z', -20]], 'zoom': 1.0})
# ---------- 3. Tinción negativa frente a hielo vítreo (β-galactosidasa 5A1A) ----------
L = atoms(f'{PDB}/5A1A.pdb'); X = xyz(L); X -= X.mean(0)
CA = X[[i for i, l in enumerate(L) if l[12:16] == ' CA ']]
from scipy.spatial import cKDTree
kd = cKDTree(CA)
lo, hi = X.min(0) - 14, X.max(0) + 14
g = np.mgrid[lo[0]:hi[0]:5.5, lo[1]:hi[1]:5.5, lo[2]:lo[2] + 0.45*(hi[2]-lo[2]):5.5].reshape(3, -1).T
d, _ = kd.query(g)
stain = [list(p) + [2.3, '#2b2b2b'] for p in g[(d > 6) & (d < 14)]]          # la sal de uranilo rodea la proteína y se seca hasta media altura
ice = [list(p) + [1.6, '#7ec8f0'] for p in np.mgrid[lo[0]:hi[0]:10, lo[1]:hi[1]:10, lo[2]:hi[2]:10].reshape(3, -1).T[kd.query(np.mgrid[lo[0]:hi[0]:10, lo[1]:hi[1]:10, lo[2]:hi[2]:10].reshape(3, -1).T)[0] > 6]]
pb = wpdb(f'{OUT}/bgal.pdb', L, X)
for nm, s_ in [('x5b_tincion', stain), ('x5b_hielo', ice)]:
    jobs.append({'name': nm, 'w': 560, 'h': 520, 'models': [{'pdb': pb, 'mode': 'chain'}], 'spheres': s_, 'rot': [['x', -55], ['z', 25]], 'zoom': 1.0})
# ---------- 4. Tomografía: la misma muestra inclinada a −60°, 0° y +60° ----------
for ang in (-60, 0, 60):
    a = np.radians(ang); Ry = np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])
    pts = [[rng.uniform(-40, 40), rng.uniform(-30, 30), rng.uniform(-6, 6)] for _ in range(14)]
    jobs.append({'name': f'x5b_tomo_{ang+60}', 'w': 420, 'h': 520, 'models': [],
        'boxes': [], 'spheres': [list(Ry @ np.array(p)) + [3.2, '#e8202a'] for p in pts] +
                  [list(Ry @ np.array([x, y, 0])) + [1.0, '#9ad0f5'] for x in np.arange(-44, 45, 4) for y in np.arange(-34, 35, 4)],
        'arrows': [{'a': [0, 0, 80], 'b': [0, 0, 18], 'r': 2.2, 'c': '#2a7fff'}],
        'labels': [{'t': f'{ang:+d}°', 'p': [0, -40, 70], 's': 26, 'c': '#000'}],
        'rot': [['x', -75]], 'zoom': 0.95})
# ---------- 5. Cristal 2D: trímeros de bacteriorrodopsina (1C3W, P63) en el plano de la membrana ----------
L = atoms(f'{PDB}/1C3W.pdb'); X = xyz(L)
a = 60.631; A = np.array([[a, 0, 0], [-a/2, a*np.sqrt(3)/2, 0], [0, 0, 108.156]])   # filas: vectores a, b, c
F = X @ np.linalg.inv(A)
ops = [lambda f: f, lambda f: np.c_[-f[:, 1], f[:, 0] - f[:, 1], f[:, 2]], lambda f: np.c_[-f[:, 0] + f[:, 1], -f[:, 0], f[:, 2]]]
tri = np.vstack([op(F) for op in ops]); tri -= np.floor(tri.mean(0)) - 0.0
mods = []; cols = ['#7a3fc0', '#a77de0', '#c9aef0']
k = 0
for i in range(-1, 2):
    for j in range(-1, 2):
        for o in range(3):
            Fo = ops[o](F); Fo = Fo - np.floor(Fo.mean(0)) + np.array([i, j, 0])
            mods.append({'pdb': wpdb(f'{OUT}/br{k}.pdb', L, Fo @ A), 'mode': 'color', 'color': cols[o]}); k += 1
jobs.append({'name': 'x5b_cristal2d', 'w': 640, 'h': 560, 'models': mods, 'zoom': 1.0})
for j in jobs:   # SEM: etiquetas fuera del dibujo, señalando cada pieza
    if j['name'] == 'x5b_sem':
        j['ext'] = True
        A = {'haz fino que BARRE': [0, 0, 40], 'detector AL LADO': [34, 12, 28], 'superficie (relieve)': [-20, 10, 4]}
        for L in j['labels']: L['a'] = A[L['t']]
json.dump(jobs, open('jobs_T05b.json', 'w')); print(len(jobs))
