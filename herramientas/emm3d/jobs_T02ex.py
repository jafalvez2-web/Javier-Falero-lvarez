# Dibujos de las RESOLUCIONES de los ejercicios de examen del Tema 2 (nunca en los enunciados).
# EX-1: un dominio α/β pequeño (ubiquitina, 1UBQ, como ejemplo) plegado → desplegado → agregado.
# EX-2: GID1 con giberelina y el dominio DELLA unido (2ZSH, GID1A + DELLA de GAI, homólogos de GID1 y SLR1 de arroz).
import sys, json, numpy as np
from lib3d import Scene
O, P = sys.argv[1], sys.argv[2]; S = Scene(O, 33)
ub = S.atoms(f'{P}/1UBQ.pdb', 'A')
def frame(B=(150, 95)): return [np.array([sx*B[0], sy*B[1], 0]) for sx in (-1, 1) for sy in (-1, 1)]
BL, RD = '#1f3b73', '#c62828'
# ---- EX-1 ----
S.job('e1_plegada', S.copies(ub, S.scatter(9, (-120, -70, -20, 120, 70, 20), (), 45), BL), frame(), w=900, h=600)
cyl = []; mods = S.copies(ub, S.scatter(3, (-120, -70, -20, -20, 70, 20), (), 45), BL)
for c0 in [(30, 40, 0), (80, -30, 0), (100, 50, 0)]: cyl += S.tube(S.coil(76, c0, 18), RD, 0.7)
m2 = S.aggregate(ub, 4, (-10, -40, 0), RD)[0]
S.job('e1_mitad', mods + m2, frame(), cyl=cyl, w=900, h=600)
cyl = []
for k in range(14): cyl += S.tube(S.coil(76, S.rng.normal(scale=16, size=3), 14), ['#c62828', '#e57373', '#b71c1c', '#ef5350'][k % 4], 0.7)
S.job('e1_agreg', [], frame(), cyl=cyl, w=900, h=600)
# ---- EX-2 ----
L = S.atoms(f'{P}/2ZSH.pdb', 'AB'); ga = [l for l in open(f'{P}/2ZSH.pdb') if l.startswith('HETATM') and l[17:20] == 'GA3']
c0 = S.center([l for l in L if l[21] == 'A'])
gid = lambda sh=(0, 0, 0): {'pdb': S.write(S.place([l for l in L if l[21] == 'A'], sh, None, c0)), 'mode': 'color', 'color': '#2e7d32'}
gam = lambda sh=(0, 0, 0): {'pdb': S.write(S.place(ga, sh, None, c0)), 'mode': 'stick', 'color': '#f5b800', 'r': 0.5}
della = {'pdb': S.write(S.place([l for l in L if l[21] == 'B'], (0, 0, 0), None, c0)), 'mode': 'color', 'color': '#ef6c00'}
F = frame((60, 45))
S.job('e2_gid1', [gid(), gam()], F, w=800, h=600)
S.job('e2_complejo', [gid(), gam(), della], F, w=800, h=600)
cyl = S.tube(S.coil(85, (-10, -10, 0), 19), '#ef6c00', 0.9)
S.job('e2_slr1', [], F, cyl=cyl, w=800, h=600)
cyl = S.tube(S.coil(77, (40, -5, 0), 17), '#ef6c00', 0.9)
S.job('e2_e104', [gid((-28, 0, 0)), gam((-28, 0, 0))], F, cyl=cyl, w=800, h=600)
for j in S.jobs: j.pop('ext', None)
json.dump(S.jobs, open(f'{O}/jobs.json', 'w'), default=float)
