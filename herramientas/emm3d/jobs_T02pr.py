# Dibujos de las SOLUCIONES de los ejercicios propuestos del Tema 2 (proteínas reales del PDB).
# P1 citocromo c humano (3ZCF) y sus mutantes de Lys8 / Lys53; P2 BPTI (5PTI) y sus puentes disulfuro;
# P3 dominio cNMP de CNNM4 (6G52, dímero A-B con la Phe631 en la interfaz); P4 CD2AP (dominios SH3 de 3U23 unidos por
# tramos desordenados); P5 cistatina monómero (3GAX) y dímero por intercambio de dominios (1G96); P6 anticuerpo (1IGT);
# P7 OAS2 dímero (9H1Z).
import sys, json, numpy as np
from lib3d import Scene
O, P = sys.argv[1], sys.argv[2]; S = Scene(O, 44)
noalt = lambda L: [l for l in L if l[16] in ' A']
def frame(B): return [np.array([sx*B[0], sy*B[1], 0]) for sx in (-1, 1) for sy in (-1, 1)]
def res(L, r): return [l for l in L if int(l[22:26]) == r]
def sub(L, rs): return [l for l in L if int(l[22:26]) in rs]
def W(L, sh=(0, 0, 0), R=None, c0=None): return S.write(S.place(L, sh, R, c0))
# ---------- P1 ----------
cc = noalt(S.atoms(f'{P}/3ZCF.pdb', 'A')); hem = noalt([l for l in open(f'{P}/3ZCF.pdb') if l.startswith('HETATM') and l[17:20] == 'HEC' and l[21] == 'A'])
c0 = S.center(cc)
def mut(L, r, to):
    out = []
    for l in L:
        if int(l[22:26]) != r: out.append(l); continue
        nm = l[12:16].strip()
        if to == 'ALA' and nm not in ('N', 'CA', 'C', 'O', 'CB'): continue
        if to == 'GLN':
            if nm == 'NZ': continue
            if nm == 'CE': l = l[:12] + ' NE2' + l[16:]
        out.append(l[:17] + to + l[20:])
    if to == 'GLN':   # O del amida, a 1,23 Å del CD, en el plano CG-CD-NE2
        x = {l[12:16].strip(): S.xyz(l) for l in out if int(l[22:26]) == r}
        u = x['CD'] - x['CG']; v = x['NE2'] - x['CD']; n = np.cross(u, v); d = np.cross(n, v); d /= np.linalg.norm(d)
        p = x['CD'] + 1.23*(-0.5*v/np.linalg.norm(v) + 0.866*d); l0 = [l for l in out if int(l[22:26]) == r and l[12:16].strip() == 'CD'][0]
        out.append(l0[:12] + ' OE1' + l0[16:30] + '%8.3f%8.3f%8.3f' % tuple(p) + l0[54:76] + ' O\n')
    return out
F1 = frame((26, 26))
for name, col, r, to in [('p1_wt', '#222222', None, None), ('p1_k8a', '#e53935', 8, 'ALA'), ('p1_k8q', '#1e6fd9', 8, 'GLN'), ('p1_k53a', '#2e9d5b', 53, 'ALA'), ('p1_k53q', '#a05ad8', 53, 'GLN')]:
    L = cc if r is None else mut(cc, r, to)
    m = [{'pdb': W(L, c0=c0), 'mode': 'color', 'color': col}, {'pdb': W(hem, c0=c0), 'mode': 'stick', 'color': '#8a6d3b', 'r': 0.25}]
    for rr in ([8, 53] if r is None else [r]): m.append({'pdb': W([l for l in res(L, rr) if l[12:16].strip() not in ('N', 'C', 'O')], c0=c0), 'mode': 'stick', 'color': '#f5b800', 'r': 0.7})
    S.job(name, m, F1, w=600, h=600)
# ---------- P2 ----------
bp = noalt(S.atoms(f'{P}/5PTI.pdb', 'A')); c0 = S.center(bp); F2 = frame((20, 20))
cys = [5, 14, 30, 38, 51, 55]
def sg(L, r): return [S.xyz(l) for l in res(L, r) if l[12:16].strip() == 'SG'][0]
def bpti(name, col, ss, free, ser):
    m = [{'pdb': W(bp, c0=c0), 'mode': 'color', 'color': col}]
    side = [l for r in cys for l in res(bp, r) if l[12:16].strip() in ('CA', 'CB', 'SG')]
    m.append({'pdb': W([l for l in side if int(l[22:26]) not in ser], c0=c0), 'mode': 'stick', 'color': '#e0b000', 'r': 0.4})
    if ser: m.append({'pdb': W([l for l in side if int(l[22:26]) in ser], c0=c0), 'mode': 'stick', 'color': '#d32f2f', 'r': 0.4})
    cyl = [{'a': list(sg(bp, a) - c0), 'b': list(sg(bp, b) - c0), 'r': 0.35, 'c': '#e0b000'} for a, b in ss]
    sph = []
    for r in free:   # el grupo carboxamidometilo de la IAM, como una bolita verde pegada al S
        v = sg(bp, r) - c0; ca = [S.xyz(l) for l in res(bp, r) if l[12:16].strip() == 'CB'][0] - c0; u = (v - ca)/np.linalg.norm(v - ca)
        sph.append(list(v + 2.2*u) + [1.3, '#2e9d5b'])
    S.job(name, m, F2, cyl=cyl, spheres=sph, w=600, h=600)
bpti('p2_wt_ple', '#5c6bc0', [(5, 55), (14, 38), (30, 51)], [], [])
bpti('p2_wt_iam', '#5c6bc0', [], cys, [])
bpti('p2_mut_iam', '#8d6e63', [], [5, 14, 30, 51], [38, 55])
# ---------- P3 ----------
cn = noalt(S.atoms(f'{P}/6G52.pdb', 'AB')); c0 = S.center(cn); F3 = frame((45, 45))
A_, B_ = [l for l in cn if l[21] == 'A'], [l for l in cn if l[21] == 'B']
d = S.center(A_) - S.center(B_); d /= np.linalg.norm(d); x = np.array([1.0, 0, 0]); v = np.cross(d, x); sn, cs = np.linalg.norm(v), d @ x
K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); R3 = np.eye(3) + K + K @ K*((1 - cs)/sn**2)   # lleva el eje A-B a la horizontal
ph = lambda L, sh=(0, 0, 0): {'pdb': W([l for l in res(L, 631) if l[12:16].strip() not in ('N', 'C', 'O')], sh, R3, c0), 'mode': 'stick', 'color': '#d62728', 'r': 0.6}
cA = lambda sh: {'pdb': W(A_, sh, R3, c0), 'mode': 'color', 'color': '#5c6bc0'}; cB = lambda sh: {'pdb': W(B_, sh, R3, c0), 'mode': 'color', 'color': '#ef8a2c'}
S.job('p3_dim', [cA((0, 0, 0)), cB((0, 0, 0)), ph(A_), ph(B_)], F3, w=700, h=700)
S.job('p3_mono', [cA((16, 0, 0)), cB((-16, 0, 0)), ph(A_, (16, 0, 0)), ph(B_, (-16, 0, 0))], F3, w=700, h=700)
# ---------- P4: CD2AP (3 dominios SH3 reales + 450 residuos desordenados) ----------
sh3 = noalt(S.atoms(f'{P}/3U23.pdb', 'A'))
def cd2ap(start, col):
    mods, cyl, pos = [], [], np.array(start, float)
    for k in range(3):
        mods += S.copies(sh3, [tuple(pos)], col); step = S.rng.normal(size=3); step[2] *= 0.3; step *= 30/np.linalg.norm(step)
        c = S.coil(45, pos + step*0.45, 12); cyl += S.tube(c, col, 0.55); pos = c[-1] + step*0.45
    c = S.coil(160, pos, 30); cyl += S.tube(c, col, 0.55)
    return mods, cyl
def olig(name, n, cols, B, spread):
    mods, cyl = [], []
    for k in range(n):
        ang = 2*np.pi*k/n; m, c = cd2ap((spread*np.cos(ang), spread*np.sin(ang), 0), cols[k % len(cols)]); mods += m; cyl += c
    S.job(name, mods, frame(B), cyl=cyl, w=800, h=800)
olig('p4_wt', 6, ['#222222', '#555555'], (170, 170), 45)
olig('p4_mut', 2, ['#1f3fd1', '#6f8dff'], (170, 170), 25)
olig('p4_agg', 22, ['#222222', '#555555', '#1f3fd1'], (170, 170), 70)
# ---------- P5: cistatina ----------
mo = noalt(S.atoms(f'{P}/3GAX.pdb', 'A')); dm = noalt(S.atoms(f'{P}/1G96.pdb1', None, None))
c0 = S.center(dm); F5 = frame((45, 45))
S.job('p5_mono', [{'pdb': W(mo), 'mode': 'color', 'color': '#1a237e'}], F5, w=700, h=700)
S.job('p5_dim', [{'pdb': W(dm, c0=c0), 'mode': 'chain', 'colors': ['#c62828', '#f48fb1']}], F5, w=700, h=700)
# ---------- P6: anticuerpo ----------
ig = S.atoms(f'{P}/1IGT.pdb', 'ABCD'); F6 = frame((260, 170))
def ab(name, col, groups, free):
    mods, av = [], []
    for c, n in groups: mods += S.aggregate(ig, n, c, col, step=52)[0]; av.append((c, 70 + 25*n))
    pts = S.scatter(free, (-240, -140, -40, 240, 140, 40), av, 120) if free else []
    S.job(name, S.copies(ig, pts, col) + mods, F6, w=900, h=600)
ab('p6_base', '#222222', [], 6); ab('p6_56', '#d62728', [((-120, 40, 0), 3), ((120, -40, 0), 3)], 0)
ab('p6_80', '#1f3fd1', [((-100, 0, 0), 2), ((130, 20, 0), 3)], 1); ab('p6_ft', '#2ca02c', [], 6)
igb = S.aggregate(ig, 40, (0, 0, 0), '#1f3fd1', step=52)[0]; S.job('p6_80big', igb, frame((330, 330)), w=800, h=800)
# ---------- P7: OAS2 ----------
oa = S.atoms(f'{P}/9H1Z.pdb', 'AB'); S.job('p7_dim', [{'pdb': W(oa), 'mode': 'chain', 'colors': ['#c62828', '#555555']}], frame((80, 80)), w=700, h=700)
for j in S.jobs: j.pop('ext', None)
json.dump(S.jobs, open(f'{O}/jobs.json', 'w'), default=float); print(len(S.jobs))
