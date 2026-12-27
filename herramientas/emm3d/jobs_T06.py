# Escenas 3D del Tema 6 (rayos X). uso: python jobs_T06.py OUTDIR PDBDIR -> jobs_T06.json
# render: node t6.js jobs_T06.json OUTDIR ; luego python compose_T06.py OUTDIR
import sys, json, numpy as np
OUT, PDB = sys.argv[1], sys.argv[2]
rng = np.random.default_rng(3)
def atoms(fn, keep=lambda l: True, het=False):
    return [l for l in open(fn) if (l.startswith('ATOM') or (het and l.startswith('HETATM'))) and l[16] in ' A' and keep(l)]
def xyz(L): return np.array([[float(l[30:38]), float(l[38:46]), float(l[46:54])] for l in L])
def wpdb(fn, L, X, chain=None):
    with open(fn, 'w') as fo:
        for l, x in zip(L, X):
            l2 = l[:30] + f'{x[0]:8.3f}{x[1]:8.3f}{x[2]:8.3f}' + l[54:]
            if chain: l2 = l2[:21] + chain + l2[22:]
            fo.write(l2)
    return fn
def P212121(cell):
    a = np.array(cell)
    ops = [(np.diag([1, 1, 1]), [0, 0, 0]), (np.diag([-1, -1, 1]), [.5, 0, .5]), (np.diag([-1, 1, -1]), [0, .5, .5]), (np.diag([1, -1, -1]), [.5, .5, 0])]
    return a, ops
COL = ['#e8202a', '#18b4c8', '#f2a900', '#7a3fc0']
jobs = []

# ---------- 1. molécula -> celdilla -> cristal (ubiquitina, P212121) ----------
L = atoms(f'{PDB}/1UBQ.pdb', lambda l: int(l[22:26]) <= 72); X = xyz(L)
cell, ops = P212121([50.84, 42.77, 28.95])
copies = []
for k, (R, t) in enumerate(ops):
    F = (X/cell) @ R.T + t; F -= np.floor(F.mean(0)); copies.append(F*cell)
mods_cell = [{'pdb': wpdb(f'{OUT}/ubq_c{k}.pdb', L, Y), 'mode': 'color', 'color': COL[k]} for k, Y in enumerate(copies)]
jobs.append({'name': 'x6_molecula', 'w': 520, 'h': 520, 'models': [{'pdb': wpdb(f'{OUT}/ubq_m.pdb', L, X)}], 'zoom': 1.0})
jobs.append({'name': 'x6_celda', 'w': 620, 'h': 560, 'models': mods_cell,
             'boxes': [{'c': list(cell/2), 'd': list(cell), 'col': '#8fd0ff', 'op': 0.16}],
             'cyl': [{'a': [0, 0, 0], 'b': [cell[0], 0, 0], 'r': 0.5, 'c': '#333'}, {'a': [0, 0, 0], 'b': [0, cell[1], 0], 'r': 0.5, 'c': '#333'}, {'a': [0, 0, 0], 'b': [0, 0, cell[2]], 'r': 0.5, 'c': '#333'}],
             'labels': [{'t': 'a = 50,8 Å', 'p': [cell[0]/2, -4, -3], 's': 17}, {'t': 'b = 42,8 Å', 'p': [-6, cell[1]/2, -3], 's': 17}, {'t': 'c = 29,0 Å', 'p': [-4, -4, cell[2]/2+3], 's': 17}],
             'rot': [['x', -60], ['z', 25]], 'zoom': 0.95})
mods_x, boxes, edges = [], [], []
for i in range(3):
    for j in range(2):
        for kz in range(2):
            sh = cell*np.array([i, j, kz])
            boxes.append({'c': list(sh + cell/2), 'd': list(cell), 'col': '#8fd0ff', 'op': 0.06})
            for ax_ in range(3):
                o1, o2 = [a_ for a_ in range(3) if a_ != ax_]
                for u1 in (0, 1):
                    for u2 in (0, 1):
                        p0 = sh.copy(); p0[o1] += u1*cell[o1]; p0[o2] += u2*cell[o2]; p1 = p0.copy(); p1[ax_] += cell[ax_]
                        edges.append({'a': list(p0), 'b': list(p1), 'r': 0.3, 'c': '#2a6fb0'})
            for k, Y in enumerate(copies):
                LC = [l for l in L if l[12:16] in (' CA ', ' N  ', ' C  ', ' O  ')]; YC = np.array([y for l, y in zip(L, Y + sh) if l[12:16] in (' CA ', ' N  ', ' C  ', ' O  ')])
                mods_x.append({'pdb': wpdb(f'{OUT}/ubq_x{i}{j}{kz}{k}.pdb', LC, YC), 'mode': 'color', 'color': COL[k]})
jobs.append({'name': 'x6_cristal', 'w': 760, 'h': 600, 'models': mods_x, 'boxes': boxes, 'cyl': edges, 'rot': [['x', -60], ['z', 25]], 'zoom': 1.05})

# ---------- 2. ley de Bragg en 3D: planos de átomos ----------
sph, bx = [], []
dd = 5.0
for zz in range(3):
    for xx in range(-5, 6):
        for yy in range(-3, 4):
            sph.append([xx*dd, yy*dd, -zz*dd, 1.1, '#8c7252'])
    bx.append({'c': [0, 0, -zz*dd], 'd': [56, 34, 0.25], 'col': '#cba67a', 'op': 0.35})
th = np.radians(28); Lr = 34
def ray(p, col):
    a = np.array(p) + Lr*np.array([-np.cos(th), 0, np.sin(th)]); b = np.array(p) + Lr*np.array([np.cos(th), 0, np.sin(th)])
    return [{'a': list(a), 'b': list(p), 'r': 0.55, 'c': col}, {'a': list(p), 'b': list(b), 'r': 0.55, 'c': col}]
arr = ray([0, 0, 0], '#1f5fbf') + ray([0, 0, -dd], '#e8202a')
jobs.append({'name': 'x6_bragg3d', 'w': 760, 'h': 520, 'models': [], 'spheres': sph, 'boxes': bx, 'arrows': arr,
             'labels': [{'t': 'rayos X que llegan', 'p': [-30, 0, 18], 'c': '#1f5fbf', 's': 18}, {'t': 'rayos difractados', 'p': [30, 0, 18], 'c': '#1f5fbf', 's': 18},
                        {'t': 'planos (hkl) separados d', 'p': [24, -20, -10], 'c': '#7a5a30', 's': 17}, {'t': 'θ', 'p': [-7, 0, 2.2], 's': 22, 'bgo': 0}],
             'rot': [['x', -80], ['z', 6]], 'zoom': 0.85})

# ---------- 3. el difractómetro ----------
sp = np.load(f'{OUT}/spots.npy'); sph = []; cyl = []
D0 = 70.0
for h, k, I in sp:
    p = [D0, h*5.2, k*5.2]; sph.append(p + [0.5 + 1.6*I, '#1a1a1a'])
    if I > 0.45 and rng.random() < 0.5: cyl.append({'a': [0, 0, 0], 'b': p, 'r': 0.18, 'c': '#e8202a'})
mini = []
for a in range(-1, 2):
    for b in range(-1, 2):
        for c in range(-1, 2): mini.append([a*2.4, b*2.4, c*2.4, 0.9, '#2bb04a'])
jobs.append({'name': 'x6_difrac', 'w': 880, 'h': 520, 'models': [], 'spheres': sph + mini, 'cyl': cyl,
             'boxes': [{'c': [D0+0.6, 0, 0], 'd': [0.8, 72, 72], 'col': '#dfe9f5', 'op': 0.9}, {'c': [-62, 0, 0], 'd': [16, 12, 12], 'col': '#555', 'op': 1}],
             'arrows': [{'a': [-54, 0, 0], 'b': [-6, 0, 0], 'r': 1.0, 'c': '#f2a900'}, {'a': [0, -14, 14], 'b': [0, 14, 14], 'r': 0.4, 'c': '#2bb04a'}],
             'labels': [{'t': 'fuente (tubo o sincrotrón)', 'p': [-62, 0, 16], 's': 17}, {'t': 'haz de rayos X (λ ≈ 1 Å)', 'p': [-34, 0, -10], 'c': '#a06a00', 's': 16},
                        {'t': 'cristal (gira)', 'p': [0, 0, 16], 'c': '#1a7a30', 's': 17}, {'t': 'detector: cada punto = una reflexión hkl', 'p': [D0, 0, 42], 's': 17}],
             'rot': [['y', -55], ['x', 15]], 'zoom': 1.1})

# ---------- 4. gota colgante (difusión de vapor) ----------
jobs.append({'name': 'x6_gota', 'w': 620, 'h': 620, 'models': [],
             'cyl': [{'a': [0, 0, -30], 'b': [0, 0, -12], 'r': 22, 'c': '#5aa9e6', 'op': 0.85}, {'a': [0, 0, -31], 'b': [0, 0, 12], 'r': 23.5, 'c': '#d9d9d9', 'op': 0.18}],
             'boxes': [{'c': [0, 0, 13.2], 'd': [56, 56, 1.2], 'col': '#bfe3ff', 'op': 0.55}],
             'spheres': [[0, 0, 7.5, 6.5, '#4f9be0', 1.0], [-2, 1, 6, 1.0, '#7a3fc0'], [2.5, -1, 8, 0.8, '#7a3fc0'], [0.5, 2.5, 5, 0.7, '#7a3fc0']],
             'arrows': [{'a': [9, 0, 6], 'b': [16, 0, -10], 'r': 0.8, 'c': '#1f5fbf'}, {'a': [-9, 0, 6], 'b': [-16, 0, -10], 'r': 0.8, 'c': '#1f5fbf'}],
             'labels': [{'t': 'cubreobjetos', 'p': [20, 20, 17], 's': 17}, {'t': 'gota: proteína + mitad de precipitante', 'p': [0, -12, 4], 's': 16},
                        {'t': 'el agua pasa de la gota al pocillo', 'p': [0, 0, -6], 'c': '#1f5fbf', 's': 16}, {'t': 'reserva: precipitante concentrado', 'p': [0, 0, -26], 'c': '#0b4f8a', 's': 16}],
             'rot': [['x', -84]], 'zoom': 0.95})

# ---------- 5. esfera de Ewald ----------
Rw = 20.0; C = np.array([-Rw, 0, 0]); sp2 = []; hit = []
for h in range(-6, 7):
    for k in range(-6, 7):
        for l in range(-6, 7):
            p = np.array([h, k, l])*4.0
            if np.linalg.norm(p) > 25 or np.linalg.norm(p) == 0: continue
            dist = abs(np.linalg.norm(p - C) - Rw)
            if dist < 1.0: sp2.append(list(p) + [1.0, '#e8202a']); hit.append(p)
            elif abs(p[2]) < 0.1: sp2.append(list(p) + [0.45, '#888888'])
hit = sorted(hit, key=lambda p: -p[1] + 0.3*p[2])
jobs.append({'name': 'x6_ewald', 'w': 720, 'h': 620, 'models': [],
             'spheres': [list(C) + [Rw, '#9fd0ff', 0.25], [0, 0, 0, 25, '#f2a900', 0.08], [0, 0, 0, 1.2, '#000']] + sp2,
             'arrows': [{'a': [-48, 0, 0], 'b': list(C), 'r': 0.6, 'c': '#1f5fbf'}, {'a': list(C), 'b': list(hit[0]), 'r': 0.6, 'c': '#e8202a'}],
             'labels': [{'t': 'esfera de Ewald (radio 1/λ)', 'p': [-Rw, 0, Rw+3], 'c': '#1f5fbf', 's': 17}, {'t': 'O', 'p': [2, -2, 2], 's': 18, 'bgo': 0},
                        {'t': 'haz', 'p': [-44, 0, 3], 'c': '#1f5fbf', 's': 16}, {'t': 'punto en la esfera → difracta', 'p': list(hit[0] + np.array([0, 2, 4])), 'c': '#b01010', 's': 16},
                        {'t': 'esfera de resolución (1/d máx)', 'p': [8, 0, -27], 'c': '#a06a00', 's': 16}],
             'rot': [['x', -75], ['z', 15]], 'zoom': 1.0})

# ---------- 6. mapas a varias resoluciones ----------
for R in [1.0, 1.5, 2.5, 3.5]:
    iso = float(open(f'{OUT}/crn_{R}.iso').read())
    jobs.append({'name': f'x6_res_{R}', 'w': 520, 'h': 520, 'models': [{'pdb': f'{OUT}/crn_frag.pdb', 'mode': 'stick', 'cs': 'yellowCarbon', 'r': 0.15}],
                 'vols': [{'file': f'{OUT}/crn_{R}.cube', 'iso': iso, 'color': '#2a62c9', 'op': 0.9, 'wire': True}], 'rot': [['x', 30], ['y', 40]], 'zoom': 1.25})

# ---------- 7. mapas 2Fo-Fc y Fo-Fc ----------
i1, i3 = map(float, open(f'{OUT}/mapas.iso').read().split())
Lt = atoms(f'{OUT}/tri_despues.pdb', het=True); cbn = xyz([l for l in Lt if l[17:20] == 'BEN']).mean(0)
Lb = atoms(f'{OUT}/tri_antes.pdb'); gq = xyz([l for l in Lb if l[17:20] == 'GLN' and int(l[22:26]) == 192 and l[12:16].strip() in ('CD', 'OE1', 'NE2')]).mean(0)
LAB = {'antes': [{'t': 'Fo−Fc +3σ: falta algo', 'p': list(cbn), 'c': '#0d7a12', 's': 17, 'off': {'x': -110, 'y': 150}},
                 {'t': 'Fo−Fc −3σ: átomos de más', 'p': list(gq), 'c': '#b01010', 's': 17, 'off': {'x': 30, 'y': 150}}],
       'despues': [{'t': 'benzamidina ya colocada', 'p': list(cbn), 'c': '#0d7a12', 's': 17, 'off': {'x': -60, 'y': 160}}]}
for nm in ['antes', 'despues']:
    jobs.append({'name': f'x6_mapas_{nm}', 'w': 620, 'h': 560, 'models': [{'pdb': f'{OUT}/tri_{nm}.pdb', 'mode': 'stick', 'cs': 'yellowCarbon', 'r': 0.16, 'het': 'BEN', 'hetc': 'greenCarbon'}],
                 'vols': [{'file': f'{OUT}/m2fofc_{nm}.cube', 'iso': i1, 'color': '#3a5fcd', 'op': 0.55, 'wire': True},
                          {'file': f'{OUT}/mfofc_{nm}.cube', 'iso': i3, 'color': '#16b01e', 'op': 0.9, 'wire': True},
                          {'file': f'{OUT}/mfofc_{nm}.cube', 'iso': -i3, 'color': '#e01010', 'op': 0.9, 'wire': True}],
                 'rot': [['y', 30], ['x', -20]], 'zoom': 0.95, 'zoomatoms': True, 'labels': LAB[nm]})

# ---------- 8. factor B en 3D (lisozima T4) y colágeno ----------
jobs.append({'name': 'x6_bput', 'w': 560, 'h': 600, 'models': [{'pdb': f'{PDB}/2LZM.pdb', 'mode': 'bfac', 'putty': True, 'blo': 5, 'bhi': 45}], 'rot': [['x', -90]], 'zoom': 1.05})
Lco = atoms(f'{PDB}/1K6F.pdb', lambda l: l[21] in 'ABC'); cas = [l for l in Lco if l[12:16] == ' CA ']
import matplotlib; matplotlib.use('Agg'); from matplotlib import cm, colors as mcol
bb_ = np.array([float(l[60:66]) for l in cas]); nb = mcol.Normalize(10, 40)
colsph = [[float(l[30:38]), float(l[38:46]), float(l[46:54]), 0.5+1.6*max(0, nb(float(l[60:66])))**1.5, mcol.to_hex(cm.coolwarm(nb(float(l[60:66]))))] for l in cas]
jobs.append({'name': 'x6_colageno', 'w': 900, 'h': 300, 'models': [{'pdb': wpdb(f'{OUT}/col3.pdb', Lco, xyz(Lco)), 'mode': 'color', 'color': '#bbbbbb'}], 'spheres': colsph, 'rot': [['y', 90]], 'zoom': 2.4})

# ---------- 9. reemplazo molecular ----------
Lh = atoms(f'{PDB}/1LZ1.pdb'); Xh = xyz(Lh); cellh, opsh = P212121([57.13, 60.99, 32.89])
mm = []
for k, (R, t) in enumerate(opsh):
    F = (Xh/cellh) @ R.T + t; F -= np.floor(F.mean(0)); mm.append({'pdb': wpdb(f'{OUT}/lz1_c{k}.pdb', Lh, F*cellh), 'mode': 'color', 'color': COL[k]})
ang = np.radians(55); Rz = np.array([[np.cos(ang), -np.sin(ang), 0], [np.sin(ang), np.cos(ang), 0], [0, 0, 1]])
Xs = (Xh - Xh.mean(0)) @ Rz.T + np.array([-55, cellh[1]/2, cellh[2]/2])
mm.append({'pdb': wpdb(f'{OUT}/lz1_busq.pdb', Lh, Xs), 'mode': 'color', 'color': '#9a9a9a', 'op': 0.7})
jobs.append({'name': 'x6_mr', 'w': 900, 'h': 480, 'models': mm, 'boxes': [{'c': list(cellh/2), 'd': list(cellh), 'col': '#8fd0ff', 'op': 0.15}],
             'arrows': [{'a': [-28, cellh[1]/2, cellh[2]+8], 'b': [8, cellh[1]/2, cellh[2]+8], 'r': 1.2, 'c': '#2bb04a'}],
             'labels': [{'t': 'modelo homólogo (ya conocido)', 'p': [-55, cellh[1]/2, -22], 's': 17}, {'t': 'rotar (R) + trasladar (T)', 'p': [-10, cellh[1]/2, cellh[2]+15], 'c': '#1a7a30', 's': 17},
                        {'t': 'colocado en la celdilla del cristal nuevo', 'p': [cellh[0]/2+10, cellh[1]/2, -22], 's': 17}],
             'rot': [['x', -70]], 'zoom': 1.6})

# ---------- 10. fibras: ADN y amiloide ----------
Ld = atoms(f'{PDB}/1BNA.pdb'); Xd = xyz(Ld); P = xyz([l for l in Ld if l[12:16] == ' P  '])
c0 = P.mean(0); u = np.linalg.svd(P - c0)[2][0]
fib = []
k = 0
for i in range(3):
    for j in range(3):
        off = np.array([i*24.0, j*24.0, 0])
        # sistema con el eje de la hélice en z
        e1 = np.cross(u, [1, 0, 0]); e1 /= np.linalg.norm(e1); e2 = np.cross(u, e1)
        Bm = np.array([e1, e2, u])
        for s in range(3):
            Y = (Xd - c0) @ Bm.T + off + np.array([0, 0, s*38.5 + (i+j)*7])
            fib.append({'pdb': wpdb(f'{OUT}/dna_{k}.pdb', Ld, Y), 'mode': 'stick', 'cs': ['blueCarbon', 'orangeCarbon', 'greenCarbon'][(i+j) % 3], 'r': 0.25}); k += 1
jobs.append({'name': 'x6_fibra_adn', 'w': 620, 'h': 620, 'models': fib, 'arrows': [{'a': [-40, 24, 55], 'b': [-8, 24, 55], 'r': 1.4, 'c': '#f2a900'}],
             'labels': [{'t': 'rayos X', 'p': [-40, 24, 64], 'c': '#a06a00', 's': 18}, {'t': 'eje de la fibra', 'p': [60, 0, 120], 's': 17}],
             'cyl': [{'a': [58, -6, -20], 'b': [58, -6, 125], 'r': 0.8, 'c': '#333'}],
             'rot': [['x', -90], ['y', 20]], 'zoom': 1.05})
La = atoms(f'{PDB}/6RHB.pdb'); Xa = xyz(La); cella, opsa = P212121([9.49, 17.87, 22.42]); am = []
for k, (R, t) in enumerate(opsa):
    for n in range(-4, 5):
        F = (Xa/cella) @ R.T + t + np.array([n, 0, 0]); am.append({'pdb': wpdb(f'{OUT}/als_{k}_{n+4}.pdb', La, F*cella), 'mode': 'stick', 'cs': ['magentaCarbon', 'grayCarbon', 'magentaCarbon', 'grayCarbon'][k], 'r': 0.22})
jobs.append({'name': 'x6_crossb', 'w': 620, 'h': 560, 'models': am,
             'labels': [{'t': '4,7 Å entre hebras', 'p': [0, -6, 26], 'c': '#b01010', 's': 17}, {'t': 'eje de la fibra →', 'p': [-30, 8, 30], 's': 17}],
             'rot': [['z', 90], ['x', -15]], 'zoom': 1.0})

# ---------- 11. ángulos φ y ψ ----------
Lp = atoms(f'{PDB}/2LZM.pdb', lambda l: 60 <= int(l[22:26]) <= 62)
g = {(int(l[22:26]), l[12:16].strip()): np.array([float(l[30:38]), float(l[38:46]), float(l[46:54])]) for l in Lp}
N1, CA1, C1 = g[(61, 'N')], g[(61, 'CA')], g[(61, 'C')]
def ext(a, b, f=0.6): d = b - a; return list(a - f*d), list(b + f*d)
pa, pb = ext(N1, CA1); qa, qb = ext(CA1, C1)
jobs.append({'name': 'x6_phipsi', 'w': 560, 'h': 480, 'models': [{'pdb': wpdb(f'{OUT}/pep.pdb', Lp, xyz(Lp)), 'mode': 'stick', 'cs': 'grayCarbon', 'r': 0.2}],
             'cyl': [{'a': pa, 'b': pb, 'r': 0.12, 'c': '#1f5fbf', 'dash': True}, {'a': qa, 'b': qb, 'r': 0.12, 'c': '#e8202a', 'dash': True}],
             'labels': [{'t': 'φ (gira el enlace N–Cα)', 'p': list((N1 + CA1)/2 + np.array([0, 0, 1.8])), 'c': '#1f5fbf', 's': 17, 'off': {'x': -60, 'y': -40}}, {'t': 'ψ (gira el enlace Cα–C)', 'p': list((CA1 + C1)/2 + np.array([0, 0, -1.8])), 'c': '#b01010', 's': 17, 'off': {'x': 60, 'y': 40}}],
             'zoom': 1.1})

# ---------- etiquetas FUERA del dibujo (extlabels.py): punto exacto al que señala cada una ----------
ANCH = {'x6_bragg3d': {'rayos X que llegan': [-22, 0, 12], 'rayos difractados': [22, 0, 12], 'planos (hkl) separados d': [20, -12, -dd]},
        'x6_difrac': {'fuente (tubo o sincrotrón)': [-62, 0, 0], 'haz de rayos X (λ ≈ 1 Å)': [-34, 0, 0], 'cristal (gira)': [0, 0, 2.4], 'detector: cada punto = una reflexión hkl': [D0, 22, 28]},
        'x6_gota': {'cubreobjetos': [22, 22, 13.2], 'gota: proteína + mitad de precipitante': [0, -5, 7.5], 'el agua pasa de la gota al pocillo': [13, 0, -3], 'reserva: precipitante concentrado': [0, 0, -21]},
        'x6_ewald': {'esfera de Ewald (radio 1/λ)': [-Rw, 0, Rw], 'haz': [-40, 0, 0], 'punto en la esfera → difracta': list(hit[0]), 'esfera de resolución (1/d máx)': [0, 0, -25]},
        'x6_mapas_antes': {}, 'x6_mapas_despues': {},
        'x6_mr': {'modelo homólogo (ya conocido)': list(Xs.mean(0)), 'rotar (R) + trasladar (T)': [-10, cellh[1]/2, cellh[2]+8], 'colocado en la celdilla del cristal nuevo': list(cellh/2)},
        'x6_fibra_adn': {'rayos X': [-24, 24, 55], 'eje de la fibra': [58, -6, 100]},
        'x6_crossb': {},
        'x6_phipsi': {'φ (gira el enlace N–Cα)': list((N1 + CA1)/2), 'ψ (gira el enlace Cα–C)': list((CA1 + C1)/2)}}
for j in jobs:
    if j['name'] in ANCH:
        j['ext'] = True
        for L in j.get('labels', []):
            if L['t'] in ('θ', 'O'): L['inside'] = True
            if L['t'] in ANCH[j['name']]: L['a'] = [float(x) for x in ANCH[j['name']][L['t']]]
            L.pop('off', None)
            if j['name'] == 'x6_mr': L['s'] = 30
json.dump(jobs, open('jobs_T06.json', 'w')); print(len(jobs))
