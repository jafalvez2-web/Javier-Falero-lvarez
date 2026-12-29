# Moléculas del apartado de espectrometría de masas (Tema 2), a escala fija, para colgarlas de sus picos.
# Citocromo c (1HRC) WT y Y48pCMF (el grupo −CH2−COOH se añade a mano sobre la Tyr48), mioglobina de caballo (1WLA),
# KRAS G12C con sotorasib unido a la Cys12 (6OIM), ubiquitina (1UBQ) coloreada por péptidos trípticos, glucagón (1GCN).
# uso: python jobs_T02ms.py OUTDIR PDBDIR
import sys, json, numpy as np
from lib3d import Scene
O, P = sys.argv[1], sys.argv[2]; S = Scene(O, 11)
GOLD = '#f5b800'
def box(B): return [np.array([sx*B, sy*B, 0]) for sx in (-1, 1) for sy in (-1, 1)]
def het(fn, res): return [l for l in open(fn) if l.startswith('HETATM') and l[17:20] == res]
def protons(L, n, c0, shift=(0, 0, 0)):
    """n protones (esferas doradas) sobre los N de Lys/Arg/His más expuestos"""
    N = [S.xyz(l) for l in L if (l[17:20], l[12:16].strip()) in {('LYS', 'NZ'), ('ARG', 'NH1'), ('HIS', 'NE2')}]
    N = sorted(N, key=lambda p: -((p - c0)[2] + 0.6*np.linalg.norm(p - c0))); out, used = [], []
    for p in N:
        if all(np.linalg.norm(p - q) > 7 for q in used): used.append(p)
        if len(used) == n: break
    return [list(p - c0 + np.asarray(shift) + 1.5*(p - c0)/np.linalg.norm(p - c0)) + [2.3, GOLD] for p in used]
def mol(L, color, c0, shift=(0, 0, 0)):
    return {'pdb': S.write([l[:30] + '%8.3f%8.3f%8.3f' % tuple(S.xyz(l) - c0 + np.asarray(shift)) + l[54:] for l in L]), 'mode': 'color', 'color': color}
def sticks(L, color, c0, shift=(0, 0, 0), r=0.3):
    return {'pdb': S.write([l[:30] + '%8.3f%8.3f%8.3f' % tuple(S.xyz(l) - c0 + np.asarray(shift)) + l[54:] for l in L]), 'mode': 'stick', 'color': color, 'r': r}
# ---------- citocromo c ----------
cy = S.atoms(f'{P}/1HRC.pdb', 'A'); hem = het(f'{P}/1HRC.pdb', 'HEM'); cc = S.center(cy)
y48 = [l for l in cy if int(l[22:26]) == 48]
CZ = S.xyz([l for l in y48 if l[12:16].strip() == 'CZ'][0]); OH = S.xyz([l for l in y48 if l[12:16].strip() == 'OH'][0])
d = (OH - CZ)/np.linalg.norm(OH - CZ); pv = np.cross(d, [0, 0, 1.0]); pv /= np.linalg.norm(pv)
CH2 = CZ + 1.51*d; C2 = CH2 + 1.52*(0.34*d + 0.94*pv); O1 = C2 + 1.25*(0.5*d + 0.87*np.cross(pv, d)); O2 = C2 + 1.25*(0.5*d - 0.87*np.cross(pv, d))
def atom(name, el, p, i): return 'HETATM%5d %-4s PCM A  48    %8.3f%8.3f%8.3f  1.00  0.00          %2s\n' % (9000 + i, name, *p, el)
pcm = [l for l in y48 if l[12:16].strip() not in ('OH', 'N', 'C', 'O', 'CA')] + [atom('CH', 'C', CH2, 1), atom('CX', 'C', C2, 2), atom('OX1', 'O', O1, 3), atom('OX2', 'O', O2, 4)]
tyr = [l for l in y48 if l[12:16].strip() not in ('N', 'C', 'O', 'CA')]
for name, col, side, lab in [('m_cyt_wt', '#333333', tyr, 'Tyr48'), ('m_cyt_mut', '#d62728', pcm, 'pCMF48')]:
    S.job(name, [mol(cy, col, cc), sticks(hem, '#8a6d3b', cc, r=0.22), sticks(side, '#e08a00' if 'wt' in name else '#1f5fbf', cc, r=0.42)], box(45), w=600, h=600)
# MALDI: [M+H]+, [M+2H]2+, [2M+H]+ y aducto de matriz
S.job('m_cyt_1h', [mol(cy, '#d62728', cc)], box(45), spheres=protons(cy, 1, cc), w=600, h=600)
S.job('m_cyt_2h', [mol(cy, '#1f3fd1', cc)], box(45), spheres=protons(cy, 2, cc), w=600, h=600)
R2 = S.rot(); cy2 = S.place(cy, cc, R2, cc)
S.job('m_cyt_dim', [mol(cy, '#1a8a3a', cc, (-14.5, 0, 0)), mol(cy2, '#1a8a3a', cc, (14.5, 0, 0))], box(45), spheres=protons(cy, 1, cc, (-14.5, 0, 0)), w=600, h=600)
from rdkit import Chem; from rdkit.Chem import AllChem
m = Chem.AddHs(Chem.MolFromSmiles('COc1cc(/C=C/C(=O)O)cc(OC)c1O')); AllChem.EmbedMolecule(m, randomSeed=3); m = Chem.RemoveHs(m); X = m.GetConformer().GetPositions(); X -= X.mean(0)
far = max([S.xyz(l) for l in cy], key=lambda p: p[0]) - cc
sin = [atom('C%d' % i, a.GetSymbol(), X[i] + far + np.array([3.5, 0, 0]) + cc, i) for i, a in enumerate(m.GetAtoms())]
S.job('m_cyt_matriz', [mol(cy, '#777777', cc), sticks(sin, '#c9a400', cc, r=0.35)], box(45), w=600, h=600)
# ---------- mioglobina: estados de carga y molécula neutra ----------
mb = S.atoms(f'{P}/1WLA.pdb', 'A'); cm = S.center(mb)
for z in (12, 15, 18): S.job(f'm_mb_{z}', [mol(mb, '#444444', cm)], box(42), spheres=protons(mb, z, cm), w=600, h=600)
S.job('m_mb_0', [mol(mb, '#8c7252', cm)], box(42), w=600, h=600)
# ---------- KRAS G12C: sola, con sotorasib covalente, con un fármaco no covalente que se suelta ----------
kr = S.atoms(f'{P}/6OIM.pdb', 'A'); ck = S.center(kr); dr = het(f'{P}/6OIM.pdb', 'MOV'); c12 = [l for l in kr if int(l[22:26]) == 12 and l[12:16].strip() in ('CB', 'SG')]
S.job('m_kras', [mol(kr, '#333333', ck)], box(45), w=600, h=600)
S.job('m_kras_cov', [mol(kr, '#d62728', ck), sticks(dr, '#00b050', ck, r=0.6), sticks(c12, '#f5b800', ck, r=0.6)], box(45), w=600, h=600)
away = (S.center(dr) - ck)/np.linalg.norm(S.center(dr) - ck)*22
S.job('m_kras_nc', [mol(kr, '#1f5fbf', ck), sticks(dr, '#00b050', ck, away, r=0.6)], box(45), w=600, h=600)
# ---------- ubiquitina: péptidos trípticos ----------
ub = S.atoms(f'{P}/1UBQ.pdb', 'A'); cu = S.center(ub)
peps = [(1, 6), (7, 11), (12, 27), (28, 29), (30, 33), (34, 42), (43, 48), (49, 54), (55, 63), (64, 72), (73, 74), (75, 76)]
cols = ['#e41a1c', '#377eb8', '#4daf4a', '#bbbbbb', '#984ea3', '#ff7f00', '#a65628', '#f781bf', '#00a6a6', '#6a3d9a', '#bbbbbb', '#bbbbbb']
fu = mol(ub, '#000', cu)['pdb']
S.job('m_ub_pep', [{'pdb': fu, 'mode': 'color', 'color': c, 'sel': {'resi': list(range(a, b + 1))}} for (a, b), c in zip(peps, cols)], box(30), w=600, h=600)
json.dump({'peps': peps, 'cols': cols}, open(f'{O}/ub_peps.json', 'w'))
# ---------- glucagón (para la diapositiva de deconvolución) ----------
gl = S.atoms(f'{P}/1GCN.pdb', 'A'); cg = S.center(gl)
S.job('m_glucagon', [mol(gl, '#1a8a3a', cg)], box(45), w=600, h=600); S.job('m_cyt_blk', [mol(cy, '#333333', cc), sticks(hem, '#8a6d3b', cc, r=0.22)], box(45), w=600, h=600)
for j in S.jobs:
    j.pop('ext')
    if j['name'].startswith('m_kras'): j['rot'] = [['y', 180]]
json.dump(S.jobs, open(f'{O}/jobs_T02ms.json', 'w'), default=float); print(len(S.jobs))
