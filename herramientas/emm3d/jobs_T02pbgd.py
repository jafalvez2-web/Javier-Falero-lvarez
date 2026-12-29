# Dibujos de la solución del propuesto de ESI (porfobilinógeno desaminasa humana, hPBGD):
# E_apo (7AAJ sin cofactor), E_holo (7AAJ con el cofactor dipirrometano, 2 anillos) y ES2 (7AAK, mutante R173W
# atrapado con 4 anillos: los 2 del cofactor y 2 de sustrato). Cys261, a la que va unido el cofactor, en amarillo.
import sys, json, numpy as np
from lib3d import Scene
O, P = sys.argv[1], sys.argv[2]; S = Scene(O, 7)
noalt = lambda L: [l for l in L if l[16] in ' A']
def frame(B): return [np.array([sx*B[0], sy*B[1], 0]) for sx in (-1, 1) for sy in (-1, 1)]
het = lambda f, n: noalt([l for l in open(f) if l.startswith('HETATM') and l[17:20] == n and l[21] == 'A'])
res = lambda L, r: [l for l in L if int(l[22:26]) == r]
A1 = noalt(S.atoms(f'{P}/7AAJ.pdb', 'A')); A2 = noalt(S.atoms(f'{P}/7AAK.pdb', 'A'))
dpm, j8 = het(f'{P}/7AAJ.pdb', 'DPM'), het(f'{P}/7AAK.pdb', '7J8')
c0 = S.center(A1); W = lambda L: S.write(S.place(L, (0, 0, 0), None, c0))
# 7AAK sobre 7AAJ (superposición por los CA comunes)
ca = lambda L: {int(l[22:26]): S.xyz(l) for l in L if l[12:16].strip() == 'CA'}
a, b = ca(A1), ca(A2); k = sorted(set(a) & set(b)); X, Y = np.array([b[i] for i in k]), np.array([a[i] for i in k])
mx, my = X.mean(0), Y.mean(0); U, _, Vt = np.linalg.svd((X - mx).T @ (Y - my)); d = np.sign(np.linalg.det(U @ Vt))
R = U @ np.diag([1, 1, d]) @ Vt
def sup(L): return [l[:30] + '%8.3f%8.3f%8.3f' % tuple((S.xyz(l) - mx) @ R + my) + l[54:] for l in L]
A2, j8 = sup(A2), sup(j8)
# anillos del 7J8: cada átomo con su N de pirrol más cercano; orden desde la Cys261
Ns = [l for l in j8 if l[76:78].strip() == 'N' or l[12:16].strip() in ('N', 'N1', 'N2', 'N3')]
sg = [S.xyz(l) for l in res(A2, 261) if l[12:16].strip() == 'SG'][0]
Ns.sort(key=lambda l: np.linalg.norm(S.xyz(l) - sg)); NX = [S.xyz(l) for l in Ns]
ring = lambda l: int(np.argmin([np.linalg.norm(S.xyz(l) - n) for n in NX]))
cof = [l for l in j8 if ring(l) < 2]; sus = [l for l in j8 if ring(l) >= 2]
cys = lambda L: [l for l in res(L, 261) if l[12:16].strip() not in ('N', 'C', 'O')]
F = frame((38, 38)); G = '#9e9e9e'
S.job('pb_apo', [{'pdb': W(A1), 'mode': 'color', 'color': G, 'op': 0.55}, {'pdb': W(cys(A1)), 'mode': 'stick', 'color': '#f5b800', 'r': 0.5}], F, w=600, h=600)
S.job('pb_holo', [{'pdb': W(A1), 'mode': 'color', 'color': G, 'op': 0.55}, {'pdb': W(cys(A1)), 'mode': 'stick', 'color': '#f5b800', 'r': 0.5},
                  {'pdb': W(dpm), 'mode': 'sphere', 'color': '#8d4e1f', 'r': 1.0}], F, w=600, h=600)
S.job('pb_es2', [{'pdb': W(A2), 'mode': 'color', 'color': G, 'op': 0.55}, {'pdb': W(cys(A2)), 'mode': 'stick', 'color': '#f5b800', 'r': 0.5},
                 {'pdb': W(cof), 'mode': 'sphere', 'color': '#8d4e1f', 'r': 1.0}, {'pdb': W(sus), 'mode': 'sphere', 'color': '#2e9d5b', 'r': 1.0},
                 {'pdb': W([l for l in res(A2, 173) if l[12:16].strip() not in ('N', 'C', 'O')]), 'mode': 'stick', 'color': '#d32f2f', 'r': 0.6}], F, w=600, h=600)
for j in S.jobs: j.pop('ext', None)
json.dump(S.jobs, open(f'{O}/jobs.json', 'w'), default=float); print(len(S.jobs), len(cof), len(sus))
