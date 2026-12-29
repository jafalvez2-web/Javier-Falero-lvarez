# Dibujos de los «casos típicos» de la SEC (Tema 2): la misma proteína en cada situación, a la misma escala.
# Cistatina: monómero (3GAX) y dímero (1G96); agregado de monómeros; cadena desplegada de la misma longitud;
# complejo barnasa-barstar (1BRS) y sus dos proteínas por separado.
import sys, json, numpy as np
from lib3d import Scene
O, P = sys.argv[1], sys.argv[2]; S = Scene(O, 7)
noalt = lambda L: [l for l in L if l[16] in ' A']
def frame(B): return [np.array([sx*B[0], sy*B[1], 0]) for sx in (-1, 1) for sy in (-1, 1)]
def W(L, sh=(0, 0, 0), c0=None): return S.write(S.place(L, sh, None, c0))
MO, DI, AG, UN, BA, BS = '#1a237e', '#c62828', '#6d4c41', '#ef6c00', '#1e88e5', '#2e9d5b'
mo = noalt(S.atoms(f'{P}/3GAX.pdb', 'A')); dm = noalt(S.atoms(f'{P}/1G96.pdb1', None, None)); F = frame((48, 48))
S.job('k_mono', [{'pdb': W(mo), 'mode': 'color', 'color': MO}], F, w=600, h=600)
S.job('k_dim', [{'pdb': W(dm, c0=S.center(dm)), 'mode': 'chain', 'colors': [DI, '#f48fb1']}], F, w=600, h=600)
mods, pts = S.aggregate(mo, 14, (0, 0, 0), AG)
S.job('k_agg', mods, frame((75, 75)), w=600, h=600)
c = S.coil(len({l[22:27] for l in mo if l[12:16].strip() == 'CA'}), target_rg=26); c = c - c.mean(0)
S.job('k_unf', [], F, cyl=S.tube(c, UN, 1.7), w=600, h=600)
br = noalt(S.atoms(f'{P}/1BRS.pdb', 'AD')); c0 = S.center(br)
ba = [l for l in br if l[21] == 'A']; bs = [l for l in br if l[21] == 'D']
S.job('k_ba', [{'pdb': W(ba, c0=S.center(ba)), 'mode': 'color', 'color': BA}], F, w=600, h=600)
S.job('k_bs', [{'pdb': W(bs, c0=S.center(bs)), 'mode': 'color', 'color': BS}], F, w=600, h=600)
S.job('k_cx', [{'pdb': W(ba, c0=c0), 'mode': 'color', 'color': BA}, {'pdb': W(bs, c0=c0), 'mode': 'color', 'color': BS}], F, w=600, h=600)
for j in S.jobs: j.pop('ext', None)
json.dump(S.jobs, open(f'{O}/jobs.json', 'w'), default=float); print(len(S.jobs))
