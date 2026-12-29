# Dibujos de las SOLUCIONES de los propuestos del Tema 3 (proteínas reales del PDB).
# P1 CD1d/β2m (1ZT4) sola, con un detergente en el surco y junto a micelas; P2 ARN marcado libre, con los RRM de SRSF1
# (1X4A, 2O3D) y compactado por el dominio RS desordenado; P3 cabeza de VP6 (1QHD, res. 151-331) plegada, intermediario
# y agregada; P5 citocromo c (3ZCF) con las hélices y con el hemo resaltados.
import sys, json, numpy as np
from lib3d import Scene, smiles_atoms
O, P = sys.argv[1], sys.argv[2]; S = Scene(O, 31)
noalt = lambda L: [l for l in L if l[16] in ' A']
def frame(B): return [np.array([sx*B[0], sy*B[1], 0]) for sx in (-1, 1) for sy in (-1, 1)]
res = lambda L, r: [l for l in L if int(l[22:26]) == r]
side = lambda L: [l for l in L if l[12:16].strip() not in ('N', 'C', 'O')]
def W(L, c0, sh=(0, 0, 0), R=None): return S.write(S.place(L, sh, R, c0))
# ---------- P1 ----------
cd = noalt(S.atoms(f'{P}/1ZT4.pdb', 'AB')); c0 = S.center(cd)
lip = noalt([l for l in open(f'{P}/1ZT4.pdb') if l.startswith('HETATM') and l[17:20] == 'AGH' and l[21] == 'A'])
trp = [l for l in cd if l[17:20] == 'TRP' and l[21] == 'A']
base = lambda: [{'pdb': W([l for l in cd if l[21] == 'A'], c0), 'mode': 'color', 'color': '#bdbdbd'}, {'pdb': W([l for l in cd if l[21] == 'B'], c0), 'mode': 'color', 'color': '#a5d6a7'},
                {'pdb': W(side(trp), c0), 'mode': 'stick', 'color': '#d81b8c', 'r': 0.45}]
# detergente (dodecil-dimetilamina-óxido, como el LDAO) con la cola donde va la cola del lípido
det = smiles_atoms('CCCCCCCCCCCC[N+](C)(C)[O-]', resn='DET')
def axis(X): X = X - X.mean(0); return np.linalg.svd(X)[2][0]
XL = np.array([S.xyz(l) for l in lip]); XD = np.array([S.xyz(l) for l in det]); a, b = axis(XD), axis(XL)
v = np.cross(a, b); sn, cs = np.linalg.norm(v), a @ b; K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
R = np.eye(3) + K + K @ K*((1 - cs)/sn**2)
F = frame((42, 42))
S.job('p1_none', base(), F, w=600, h=600)
S.job('p1_bind', base() + [{'pdb': W(det, np.zeros(3), XL.mean(0) - c0, R), 'mode': 'sphere', 'color': '#1e88e5'}], F, w=600, h=600)
# micelas: esferas de cabezas (azul) alrededor de un núcleo de colas (amarillo), al lado de la proteína
sph = []
for cen in [np.array([50.0, 18, 0]), np.array([44, -30, 10])]:
    sph += S.bubble(cen, 13, '#f2d24b', 0.9)
    for k in range(60):
        u = S.rng.normal(size=3); u /= np.linalg.norm(u); sph.append(list(cen + 17*u) + [2.6, '#1e88e5'])
S.job('p1_mic', base(), frame((70, 50)), spheres=sph, w=760, h=600)
# ---------- P2 ----------
DY, AC = '#f2c200', '#d32f2f'
def rna(c, extra=(), sph=()):
    cyl = S.tube(c, '#7e57c2', 1.6); s = [list(c[0]) + [3.2, DY], list(c[-1]) + [3.2, AC]] + list(sph)
    return cyl, s
F2 = frame((60, 40))
def ee(d, rg):   # cadena de ARN con la distancia entre extremos que toca (FRET alto = extremos cerca)
    best = None
    for _ in range(150):
        c = S.coil(33, target_rg=rg, tries=8, step=5.9); e = abs(np.linalg.norm(c[0] - c[-1]) - d)
        if best is None or e < best[0]: best = (e, c)
    return best[1]
c = ee(58, 20); cyl, sp = rna(c); S.job('p2_free', [], F2, cyl=cyl, spheres=sp, w=700, h=460)
# extendido con los dos RRM pegados
c = ee(75, 26); cyl, sp = rna(c)
r1 = [l for l in S.atoms(f'{P}/1X4A.pdb', 'A') if 20 <= int(l[22:26]) <= 95]; r2 = S.atoms(f'{P}/2O3D.pdb', 'A')
m = [{'pdb': S.write(S.place(r1, c[9] + np.array([0, 15, 0]), S.rot())), 'mode': 'color', 'color': '#78909c'},
     {'pdb': S.write(S.place(r2, c[23] + np.array([0, 15, 0]), S.rot())), 'mode': 'color', 'color': '#455a64'}]
S.job('p2_rrm', m, F2, cyl=cyl, spheres=sp, w=700, h=460)
# compactado por el dominio RS (cadena desordenada positiva, verde azulado)
c = ee(18, 12); cyl, sp = rna(c); rs = S.coil(60, target_rg=13, step=3.8)
cyl += S.tube(rs, '#26a69a', 1.0); sp += [list(rs[i]) + [1.5, '#1565c0'] for i in range(0, 60, 3)]
S.job('p2_rs', [], F2, cyl=cyl, spheres=sp, w=700, h=460)
# ---------- P3 ----------
vp = [l for l in noalt(S.atoms(f'{P}/1QHD.pdb', 'A')) if 151 <= int(l[22:26]) <= 331]; c3 = S.center(vp); F3 = frame((34, 34))
S.job('p3_nat', [{'pdb': W(vp, c3), 'mode': 'color', 'color': '#ef6c00'}], F3, w=600, h=600)
part = [l for l in vp if int(l[22:26]) <= 250]; ca250 = [S.xyz(l) for l in res(vp, 250) if l[12:16].strip() == 'CA'][0] - c3
cc = S.coil(81, start=(0, 0, 0), target_rg=17); cc = cc - cc[0] + ca250
S.job('p3_int', [{'pdb': W(part, c3), 'mode': 'color', 'color': '#ef6c00'}], F3, cyl=S.tube(cc, '#ef6c00', 0.9), w=600, h=600)
cyl = []
for k, p in enumerate([(0, 0, 0), (22, 8, -5), (-18, 14, 6), (6, -20, 10), (-8, -6, -18)]):
    cyl += S.tube(S.coil(90, start=p, target_rg=13), ['#ef6c00', '#e65100', '#fb8c00', '#f57c00', '#ffa726'][k], 0.9)
S.job('p3_agg', [], frame((45, 45)), cyl=cyl, w=600, h=600)
# ---------- P5 ----------
cy = noalt(S.atoms(f'{P}/3ZCF.pdb', 'A')); hem = noalt([l for l in open(f'{P}/3ZCF.pdb') if l.startswith('HETATM') and l[17:20] == 'HEC' and l[21] == 'A'])
c5 = S.center(cy); F5 = frame((24, 24)); ks = side(res(cy, 8) + res(cy, 53))
S.job('p5_hel', [{'pdb': W(cy, c5), 'mode': 'color', 'color': '#e53935'}, {'pdb': W(hem, c5), 'mode': 'stick', 'color': '#8a6d3b', 'r': 0.25},
                 {'pdb': W(ks, c5), 'mode': 'stick', 'color': '#f5b800', 'r': 0.6}], F5, w=600, h=600)
S.job('p5_hem', [{'pdb': W(cy, c5), 'mode': 'color', 'color': '#bdbdbd', 'op': 0.5}, {'pdb': W(hem, c5), 'mode': 'sphere', 'color': '#8a4b1f'},
                 {'pdb': W(ks, c5), 'mode': 'stick', 'color': '#f5b800', 'r': 0.6}], F5, w=600, h=600)
for j in S.jobs: j.pop('ext', None)
json.dump(S.jobs, open(f'{O}/jobs.json', 'w'), default=float); print(len(S.jobs))
