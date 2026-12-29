# Dibujos de los «casos típicos» de SDS-PAGE (Tema 2) y de CD (Tema 3).
# Insulina (4INS): cadenas A y B unidas por puentes disulfuro; cistatina (3GAX) entera y cortada en dos trozos;
# mioglobina (1A6M, toda hélice), tenascina (1TEN, toda lámina) y una cadena desordenada.
import sys, json, numpy as np
from lib3d import Scene
O, P = sys.argv[1], sys.argv[2]; S = Scene(O, 11)
noalt = lambda L: [l for l in L if l[16] in ' A']
def frame(B): return [np.array([sx*B[0], sy*B[1], 0]) for sx in (-1, 1) for sy in (-1, 1)]
def W(L, sh=(0, 0, 0), c0=None): return S.write(S.place(L, sh, None, c0))
INA, INB, SS = '#d81b60', '#7b1fa2', '#f2c200'
ins = noalt(S.atoms(f'{P}/4INS.pdb', 'AB')); c0 = S.center(ins)
A = [l for l in ins if l[21] == 'A']; B = [l for l in ins if l[21] == 'B']
sg = lambda ch, r: [l for l in ins if l[21] == ch and int(l[22:26]) == r and l[12:16].strip() in ('CB', 'SG')]
ssl = sg('A', 7) + sg('B', 7) + sg('A', 20) + sg('B', 19) + sg('A', 6) + sg('A', 11)
F = frame((30, 30))
S.job('s_ins', [{'pdb': W(A, c0=c0), 'mode': 'color', 'color': INA}, {'pdb': W(B, c0=c0), 'mode': 'color', 'color': INB}, {'pdb': W(ssl, c0=c0), 'mode': 'stick', 'color': SS, 'r': 0.5}], F, w=600, h=600)
S.job('s_insA', [{'pdb': W(A, (-9, 0, 0), c0=S.center(A)), 'mode': 'color', 'color': INA}, {'pdb': W(B, (11, 0, 0), c0=S.center(B)), 'mode': 'color', 'color': INB}], F, w=600, h=600)
mo = noalt(S.atoms(f'{P}/3GAX.pdb', 'A')); r = lambda l: int(l[22:26]); cut = 60
p1 = [l for l in mo if r(l) < cut]; p2 = [l for l in mo if r(l) >= cut]
S.job('s_frag', [{'pdb': W(p1, (-16, 0, 0), c0=S.center(p1)), 'mode': 'color', 'color': '#5c6bc0'}, {'pdb': W(p2, (16, 0, 0), c0=S.center(p2)), 'mode': 'color', 'color': '#9fa8da'}], frame((48, 48)), w=600, h=600)
mb = noalt(S.atoms(f'{P}/1A6M.pdb', 'A')); te = noalt(S.atoms(f'{P}/1TEN.pdb', None)); F2 = frame((32, 32))
S.job('c_alfa', [{'pdb': W(mb, c0=S.center(mb)), 'mode': 'color', 'color': '#1565c0'}], F2, w=600, h=600)
S.job('c_beta', [{'pdb': W(te, c0=S.center(te)), 'mode': 'color', 'color': '#2e9d5b'}], F2, w=600, h=600)
c = S.coil(90, target_rg=22); S.job('c_coil', [], F2, cyl=S.tube(c - c.mean(0), '#ef6c00', 1.4), w=600, h=600)
for j in S.jobs: j.pop('ext', None)
json.dump(S.jobs, open(f'{O}/jobs.json', 'w'), default=float); print(len(S.jobs))
