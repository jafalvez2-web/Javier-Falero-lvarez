# Más escenas 3D del Tema 6: ocupación (dos conformaciones) y residuos que no se ven.
# uso: python jobs_T06b.py OUTDIR PDBDIR -> jobs_T06b.json ; node t6.js jobs_T06b.json OUTDIR
import sys, json, numpy as np
OUT, PDB = sys.argv[1], sys.argv[2]
rng = np.random.default_rng(8)
def wr(fn, lines):
    open(fn, 'w').write(''.join(lines)); return fn
jobs = []
# ---------- ocupación: Glu129 de la FABP4 (7FWS) con dos conformaciones A y B (0,50 cada una) ----------
A, B, ctx = [], [], []
for l in open(f'{PDB}/7FWS.pdb'):
    if not l.startswith('ATOM'): continue
    r = int(l[22:26])
    if r == 129:
        if l[16] in ' A': A.append(l[:16] + ' ' + l[17:])
        if l[16] in ' B': B.append(l[:16] + ' ' + l[17:])
    elif 126 <= r <= 132 and l[16] in ' A': ctx.append(l)
fa, fb, fc = wr(f'{OUT}/ocA.pdb', A), wr(f'{OUT}/ocB.pdb', B), wr(f'{OUT}/ocC.pdb', ctx)
def cen(L, at): return [[float(l[30:38]), float(l[38:46]), float(l[46:54])] for l in L if l[12:16].strip() == at][0]
jobs.append({'name': 'x6_ocup', 'w': 560, 'h': 480,
    'models': [{'pdb': fa, 'mode': 'stick', 'color': '#1f3fd1', 'r': 0.32}, {'pdb': fb, 'mode': 'stick', 'color': '#e08a10', 'r': 0.32}, {'pdb': fc, 'mode': 'line', 'cs': 'grayCarbon', 'op': 0.6}],
    'labels': [{'t': 'A: 50 %', 'p': cen(A, 'CD'), 'c': '#1f3fd1', 's': 22, 'off': {'x': 30, 'y': 10}}, {'t': 'B: 50 %', 'p': cen(B, 'CD'), 'c': '#d07000', 's': 22, 'off': {'x': 30, 'y': -10}}], 'zoom': 1.0})
# ---------- residuos que no se ven: lazo flexible de la lisozima T4 (2LZM) ----------
L = [l for l in open(f'{PDB}/2LZM.pdb') if l.startswith('ATOM') and l[16] in ' A']
r0, r1 = 157, 164
keep = [l for l in L if not (r0 <= int(l[22:26]) <= r1)]
loop = [l for l in L if r0 - 1 <= int(l[22:26]) <= r1]
X = np.array([[float(l[30:38]), float(l[38:46]), float(l[46:54])] for l in loop]); res = np.array([int(l[22:26]) for l in loop])
w = ((res - (r0 - 1))/(r1 - r0 + 1))[:, None]
ghosts = []
for k in range(6):
    d = rng.normal(0, 1, 3); d /= np.linalg.norm(d); Y = X + w*(d*rng.uniform(8, 14) + rng.normal(0, 0.8, X.shape))
    ghosts.append({'pdb': wr(f'{OUT}/gh{k}.pdb', [l[:30] + f'{y[0]:8.3f}{y[1]:8.3f}{y[2]:8.3f}' + l[54:] for l, y in zip(loop, Y)]), 'mode': 'color', 'color': '#e8202a', 'op': 0.75})
fk = wr(f'{OUT}/lzm_sinlazo.pdb', keep)
a = [float(v) for v in [l for l in L if int(l[22:26]) == r0 - 1 and l[12:16] == ' CA '][0][30:54].split()]
b = [float(v) for v in [l for l in L if int(l[22:26]) == r1 and l[12:16] == ' CA '][0][30:54].split()]
jobs.append({'name': 'x6_invis_cristal', 'w': 520, 'h': 480, 'models': [{'pdb': fk, 'mode': 'color', 'color': '#7aa0d8'}] + ghosts, 'zoom': 1.0,
             'rot': [['y', -90]]})
jobs.append({'name': 'x6_invis_modelo', 'w': 520, 'h': 480, 'models': [{'pdb': fk, 'mode': 'color', 'color': '#7aa0d8'}], 'zoom': 1.0,
             'cyl': [],
             'rot': [['y', -90]]})
json.dump(jobs, open('jobs_T06b.json', 'w')); print(len(jobs))
