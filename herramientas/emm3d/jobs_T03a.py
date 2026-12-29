# Tema 3 · absorción y fluorescencia: lo que hay en la muestra debajo de cada espectro (proteínas reales).
# Lisozima de clara (2LZT) para Lambert-Beer y los cromóforos; proteína G B1 (1PGA, un solo Trp, el 43) para la fluorescencia;
# albúmina (4F5S) con eupatorina (RDKit; la posición de unión es orientativa); Trp libre a tres pH (RDKit).
import sys, json, numpy as np
from lib3d import Scene, smiles_atoms
O, P = sys.argv[1], sys.argv[2]; S = Scene(O, 7)
noalt = lambda L: [l for l in L if l[16] in ' A']
def frame(B): return [np.array([sx*B[0], sy*B[1], 0]) for sx in (-1, 1) for sy in (-1, 1)]
def W(L, sh=(0, 0, 0), R=None, c0=None): return S.write(S.place(L, sh, R, c0))
res = lambda L, rs: [l for l in L if int(l[22:26]) in rs]
side = lambda L, rs: [l for l in res(L, rs) if l[12:16].strip() not in ('N', 'C', 'O')]
lz = noalt(S.atoms(f'{P}/2LZT.pdb', 'A')); c0 = S.center(lz)
PUR = '#7b3fb0'
# Lambert-Beer: la misma cubeta con más o menos proteína
for name, n in [('a_c02', 3), ('a_c05', 8), ('a_c09', 15)]:
    S.job(name, S.copies(lz, S.scatter(n, (-60, -60, -20, 60, 60, 20), (), 24), PUR), frame((72, 72)), w=600, h=600)
# cromóforos
aro = {'TRP': '#1f4fd1', 'TYR': '#2e9d3a', 'PHE': '#e08a00'}
rs = lambda nm: sorted({int(l[22:26]) for l in lz if l[17:20] == nm})
m = [{'pdb': W(lz, c0=c0), 'mode': 'color', 'color': '#bdbdbd'}]
for nm, c in aro.items(): m.append({'pdb': W(side(lz, rs(nm)), c0=c0), 'mode': 'stick', 'color': c, 'r': 0.45})
S.job('a_aromat', m, frame((26, 26)), w=600, h=600)
bb = [l for l in lz if l[12:16].strip() in ('N', 'CA', 'C', 'O')]
S.job('a_pept', [{'pdb': W(lz, c0=c0), 'mode': 'color', 'color': '#dddddd', 'op': 0.6}, {'pdb': W(bb, c0=c0), 'mode': 'stick', 'color': '#8f86e0', 'r': 0.28}], frame((26, 26)), w=600, h=600)
# GB1: Trp43 enterrado / cadena desplegada con el Trp al agua
gb = noalt(S.atoms(f'{P}/1PGA.pdb', 'A')); cg = S.center(gb); trp = side(gb, [43])
S.job('a_gb1', [{'pdb': W(gb, c0=cg), 'mode': 'color', 'color': '#3f6fd8'}, {'pdb': W(trp, c0=cg), 'mode': 'stick', 'color': '#f5b800', 'r': 0.5}], frame((22, 22)), w=600, h=600)
def unfolded(name, col, seed_shift=(0, 0, 0)):
    c = S.coil(56, seed_shift, 16); cyl = S.tube(c, col, 0.7)
    T = np.array([S.xyz(l) for l in trp]); T = T - T.mean(0) + c[42] + np.array([0, 0, 2.0])
    tl = [l[:30] + '%8.3f%8.3f%8.3f' % tuple(x) + l[54:] for l, x in zip(trp, T)]
    wat = []
    for k in range(14):
        v = S.rng.normal(size=3); v *= (4.2 + S.rng.uniform(0, 1.2))/np.linalg.norm(v); o = T.mean(0) + v; wat.append(list(o) + [0.75, '#e53935'])
        for s in (-1, 1): wat.append(list(o + 0.75*np.array([s*0.6, 0.55, 0])) + [0.42, '#f5f5f5'])
    return {'pdb': S.write(tl), 'mode': 'stick', 'color': '#f5b800', 'r': 0.5}, cyl, wat
mt, cyl, wat = unfolded('x', '#20b2c8')
S.job('a_gb1_des', [mt], frame((22, 22)), cyl=cyl, spheres=wat, w=600, h=600)
# desnaturalización: poca urea / punto medio / mucha urea
def mix(name, nf, nu):
    pts = S.scatter(nf + nu, (-75, -50, -15, 75, 50, 15), (), 36); mods = S.copies(gb, pts[:nf], '#3f6fd8'); cyl = []
    for p in pts[nf:]: cyl += S.tube(S.coil(56, p, 13), '#20b2c8', 0.6)
    S.job(name, mods, frame((90, 60)), cyl=cyl, w=900, h=600)
mix('a_urea0', 6, 0); mix('a_urea4', 3, 3); mix('a_urea8', 0, 6)
# BSA y eupatorina
bs = noalt(S.atoms(f'{P}/4F5S.pdb', 'A')); cb = S.center(bs)
eup = smiles_atoms('COc1ccc(cc1O)-c1cc(=O)c2c(O)c(OC)c(OC)cc2o1', resn='EUP')
w214 = np.array([S.xyz(l) for l in side(bs, [213, 214]) if l[17:20] == 'TRP']).mean(0) - cb   # bolsillo de Sudlow I, junto al Trp
E = lambda sh: {'pdb': S.write([l[:30] + '%8.3f%8.3f%8.3f' % tuple(S.xyz(l) + sh) + l[54:] for l in eup]), 'mode': 'stick', 'cs': 'greenCarbon', 'r': 0.35}
FB = frame((48, 48))
S.job('a_bsa', [{'pdb': W(bs, c0=cb), 'mode': 'color', 'color': '#8d6e63'}], FB, w=600, h=600)
S.job('a_bsa_eup', [{'pdb': W(bs, c0=cb), 'mode': 'color', 'color': '#8d6e63'}, E(w214 + np.array([0, 0, 6]))], FB, w=600, h=600)
S.job('a_eup', [E(np.zeros(3))], frame((9, 9)), w=500, h=500)
# Trp libre a pH 2, 7 y 12
for name, smi in [('a_trp_ph2', '[NH3+][C@@H](Cc1c[nH]c2ccccc12)C(=O)O'), ('a_trp_ph7', '[NH3+][C@@H](Cc1c[nH]c2ccccc12)C(=O)[O-]'), ('a_trp_ph12', 'N[C@@H](Cc1c[nH]c2ccccc12)C(=O)[O-]')]:
    L = smiles_atoms(smi, keepH=True, resn='TRP'); S.job(name, [{'pdb': S.write(L), 'mode': 'stick', 'cs': 'grayCarbon', 'r': 0.25}], frame((7, 7)), w=500, h=500, rot=[['x', 20]])
for j in S.jobs: j.pop('ext', None); j.pop('boxes', None)
json.dump(S.jobs, open(f'{O}/jobs.json', 'w'), default=float); print(len(S.jobs))
