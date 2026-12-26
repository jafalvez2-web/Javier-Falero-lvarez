"""Prepara las escenas 3D del Tema 4 -> jobs_T04.json (luego: node t4.js jobs_T04.json OUTDIR). Uso: python jobs_T04.py PDBDIR"""
import json, sys, numpy as np
P = sys.argv[1] + '/'
def atoms(fn, ch=None, ca=True):
    X = []
    for l in open(fn):
        if l.startswith('ENDMDL'): break
        if l.startswith('ATOM') and (ch is None or l[21] in ch) and (not ca or l[12:16].strip() == 'CA'):
            X.append([float(l[30:38]), float(l[38:46]), float(l[46:54])])
    return np.array(X)
def pcaT(X, flip=(1, 1, 1)):
    c = X.mean(0); u, s, vt = np.linalg.svd(X - c); R = vt * np.array(flip)[:, None]
    if np.linalg.det(R) < 0: R[2] *= -1
    t = -R @ c; return R, t
def Tlist(R, t): return [R[0, 0], R[0, 1], R[0, 2], t[0], R[1, 0], R[1, 1], R[1, 2], t[1], R[2, 0], R[2, 1], R[2, 2], t[2]]
def app(R, t, x): return (R @ np.asarray(x) + t).tolist()
jobs = []
for name, pdb, ch in [('x4_rg_lyz', '1LYZ', None), ('x4_rg_cam', '1CLL', None)]:
    X = atoms(P + pdb + '.pdb', ch); R, t = pcaT(X); Y = (R @ X.T).T + t
    rg = np.sqrt(((Y - Y.mean(0)) ** 2).sum(1).mean()); c = Y.mean(0)
    D = np.sqrt(((Y[:, None] - Y[None]) ** 2).sum(-1)); i, j = np.unravel_index(D.argmax(), D.shape)
    a, b = Y[i], Y[j]
    jobs.append(dict(name=name, w=700, h=600, zoom=0.95, models=[dict(pdb=P + pdb + '.pdb', T=Tlist(R, t))],
        spheres=[c.tolist() + [rg, '#f5b400', 0.38], c.tolist() + [1.2, 'black', 1], a.tolist() + [1.3, '#1f3fd1', 1], b.tolist() + [1.3, '#1f3fd1', 1]],
        cyl=[dict(a=a.tolist(), b=b.tolist(), r=0.45, c='#1f3fd1', dash=True), dict(a=c.tolist(), b=(c + np.array([0, rg, 0])).tolist(), r=0.4, c='black')],
        labels=[dict(t=f'Dmax = {D.max():.0f} Å', p=((a + b) / 2 + np.array([0, -4, 8])).tolist(), c='#1f3fd1', s=24),
                dict(t=f'Rg = {rg:.1f} Å', p=(c + np.array([2, rg / 2, 10])).tolist(), c='black', s=24, bg='#ffe9a8')]))
# MBP abierta (1OMP) y cerrada con maltosa (1ANF), superpuestas por el dominio C (res. 114-258 aprox.)
Xc = atoms(P + '1ANF.pdb', 'A'); Xo = atoms(P + '1OMP.pdb', 'A'); n = min(len(Xc), len(Xo))
R, t = pcaT(Xc)
sel = slice(113, 255)
A = Xo[sel] - Xo[sel].mean(0); B = Xc[sel] - Xc[sel].mean(0); U, s_, Vt = np.linalg.svd(A.T @ B); d = np.sign(np.linalg.det(U @ Vt))
K = (U @ np.diag([1, 1, d]) @ Vt).T; to = Xc[sel].mean(0) - K @ Xo[sel].mean(0)
R2 = R @ K; t2 = R @ to + t
for name, pdb, RR, tt, X in [('x4_mbp_c', '1ANF', R, t, Xc), ('x4_mbp_o', '1OMP', R2, t2, Xo)]:
    jobs.append(dict(name=name, w=640, h=600, zoom=0.92, rot=[['x', -70]], models=[dict(pdb=P + pdb + '.pdb', T=Tlist(RR, tt), sel={'chain': 'A'}, mode='color', color='#9fc5e8', het=['GLC', 'MAL'], hetsph=['GLC', 'MAL'])]))
jobs[-2]['models'][0]['color'] = '#e8202a'
# RSL* con Q7 (6F7W): trímero por cadenas y Q7 en esferas
X = atoms(P + '6F7W.pdb'); R, t = pcaT(X)
jobs.append(dict(name='x4_rsl_q7', w=700, h=620, zoom=0.95, models=[dict(pdb=P + '6F7W.pdb', T=Tlist(R, t), mode='chain', colors=['#e8202a', '#18b4c8', '#f2a900'], hetsph=['QQ7'], hetc='greenCarbon', het=['MLY'])]))
# Modelo ab initio de bolitas (DAMMIF) frente a la estructura (MBP cerrada)
H = atoms(P + '1ANF.pdb', 'A', ca=False); R, t = pcaT(H); Y = (R @ H.T).T + t
g = 3.6; lo = Y.min(0) - 4; hi = Y.max(0) + 4
gx = np.mgrid[lo[0]:hi[0]:g, lo[1]:hi[1]:g, lo[2]:hi[2]:g].reshape(3, -1).T
from scipy.spatial import cKDTree
dmin, _ = cKDTree(Y).query(gx); beads = gx[dmin < 3.4]
rng = np.random.default_rng(1); beads = beads + rng.normal(0, 0.5, beads.shape)
print('bolitas', len(beads))
jobs.append(dict(name='x4_beads', w=640, h=600, zoom=0.95, rot=[['x', -70]], models=[], spheres=[b.tolist() + [1.85, '#7fbf7f', 1] for b in beads]))
jobs.append(dict(name='x4_beads_fit', w=640, h=600, zoom=0.95, rot=[['x', -70]], models=[dict(pdb=P + '1ANF.pdb', T=Tlist(R, t), sel={'chain': 'A'})], spheres=[b.tolist() + [1.85, '#5fae5f', 0.32] for b in beads]))
json.dump(jobs, open('jobs_T04.json', 'w'))
