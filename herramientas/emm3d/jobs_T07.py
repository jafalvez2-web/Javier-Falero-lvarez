# Escenas 3D del Tema 7 (RMN), con los mismos colores que las gráficas de figs_T07.py. Etiquetas fuera del dibujo (ext).
# uso: python jobs_T07.py OUTDIR PDBDIR JOBS_T04c.json   →  jobs_T07.json (render: node t6.js jobs_T07.json OUTDIR; luego extlabels.py OUTDIR)
import sys, json, numpy as np
O, P, J4 = sys.argv[1], sys.argv[2], sys.argv[3]
BL, RD, GR, PU, OR, CY = '#1f5fbf', '#d62728', '#2bb04a', '#7a3fc0', '#e08a00', '#18b4c8'
AM, AR = BL, GR
jobs = []
def ext(j): j['ext'] = True; jobs.append(j)
def L(t, p, c='#222222', s=34, a=None, side=None): d = {'t': t, 'p': list(map(float, p)), 'c': c, 's': s}; d.update({'side': side} if side else {}); d.update({'a': list(map(float, a))} if a is not None else {}); return d
def models(fn):
    M, cur = [], []
    for l in open(fn):
        if l.startswith('MODEL'): cur = []
        elif l.startswith(('ATOM', 'HETATM')): cur.append(l)
        elif l.startswith('ENDMDL'): M.append(cur)
    return M or [cur]
def wpdb(fn, lines): open(fn, 'w').write(''.join(lines) + 'END\n'); return fn
def xyz(l): return np.array([float(l[30:38]), float(l[38:46]), float(l[46:54])])
def align(v, t):
    '''matriz que lleva la dirección v a la dirección t (Rodrigues)'''
    v, t = v/np.linalg.norm(v), t/np.linalg.norm(t); c = v @ t; k = np.cross(v, t); sn = np.linalg.norm(k)
    if sn < 1e-6: return np.eye(3)
    k /= sn; K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]]); return np.eye(3) + sn*K + (1 - c)*K @ K
def rotl(lines, R, c): return [l[:30] + '%8.3f%8.3f%8.3f' % tuple((xyz(l) - c) @ R.T) + l[54:] for l in lines]
def sphl(lines, col, r=0.75): return [list(xyz(l)) + [r, col] for l in lines]

# ---------- 1. espines en el campo B0 ----------
rng = np.random.default_rng(3); sph, arr = [], []
for i in range(18):
    p = np.array([(i % 6)*9.0 - 22, (i//6)*9.0 - 9, 0]); up = i not in (2, 7, 9, 13, 16)
    th = np.radians(rng.uniform(0, 360)); tilt = np.radians(35); d = np.array([np.sin(tilt)*np.cos(th), np.sin(tilt)*np.sin(th), np.cos(tilt)*(1 if up else -1)])
    sph.append(list(p) + [1.8, '#9a9a9a']); arr.append({'a': list(p), 'b': list(p + 5.5*d), 'r': 0.6, 'c': RD if up else BL})
ring = []
c0 = np.array([-22, -9, 0]);
for k in range(24):
    a1, a2 = np.radians(k*15), np.radians(k*15 + 9)
    ring.append({'a': list(c0 + [2.4*np.cos(a1), 2.4*np.sin(a1), 3.45]), 'b': list(c0 + [2.4*np.cos(a2), 2.4*np.sin(a2), 3.45]), 'r': 0.12, 'c': '#555'})
ext({'name': 'x7_espines', 'w': 760, 'h': 520, 'models': [], 'spheres': sph, 'arrows': arr + [{'a': [34, 0, -12], 'b': [34, 0, 14], 'r': 1.0, 'c': '#222'}], 'cyl': ring,
     'labels': [L('B₀', [34, 0, 16], s=48, a=[34, 0, 14]), L('α: paralelo (algunos más)', [0, 0, 0], RD, s=48, a=list(np.array(arr[0]['b']))), L('β: antiparalelo', [0, 0, 0], BL, s=48, a=list(np.array(arr[2]['b']))),
                L('cada espín gira (precesa) alrededor de B₀\na la frecuencia de Larmor', [0, 0, 0], '#444', s=48, a=list(c0 + [2.4, 0, 3.45]))],
     'rot': [['x', -62], ['z', 10]], 'zoom': 1.35})

# ---------- 2. pulso de 90°: M pasa de z al plano xy; la bobina detecta su giro ----------
cyl = [{'a': [-14, 0, 0], 'b': [14, 0, 0], 'r': 0.15, 'c': '#999'}, {'a': [0, -14, 0], 'b': [0, 14, 0], 'r': 0.15, 'c': '#999'}, {'a': [0, 0, -4], 'b': [0, 0, 14], 'r': 0.15, 'c': '#999'}]
for k in range(7):          # bobina alrededor del eje x
    for s in range(20):
        a1, a2 = np.radians(s*18), np.radians(s*18 + 14)
        cyl.append({'a': [16 + k*1.6, 5*np.cos(a1), 5*np.sin(a1)], 'b': [16 + k*1.6 + 0.08, 5*np.cos(a2), 5*np.sin(a2)], 'r': 0.35, 'c': OR})
for s in range(30):
    a1, a2 = np.radians(s*12), np.radians(s*12 + 8)
    cyl.append({'a': [9*np.cos(a1), 9*np.sin(a1), 0], 'b': [9*np.cos(a2), 9*np.sin(a2), 0], 'r': 0.12, 'c': PU})
ext({'name': 'x7_pulso', 'w': 760, 'h': 520, 'models': [], 'cyl': cyl,
     'arrows': [{'a': [0, 0, 0], 'b': [0, 0, 11], 'r': 0.7, 'c': '#bbbbbb'}, {'a': [0, 0, 0], 'b': [7.8, 4.5, 0], 'r': 0.8, 'c': PU}, {'a': [-6, -12, 6], 'b': [-6, 12, 6], 'r': 0.6, 'c': GR}],
     'labels': [L('M antes del pulso (a lo largo de z)', [0, 0, 11], '#888', s=48, a=[0, 0, 10]), L('M tras el pulso de 90°: gira en el plano xy', [0, 0, 0], PU, s=48, a=[7.8, 4.5, 0]),
                L('pulso de radiofrecuencia B₁', [0, 0, 0], GR, s=48, a=[-6, 10, 6]), L('bobina: detecta el giro (la FID)', [0, 0, 0], '#b06a00', s=48, a=[21, 0, 5])],
     'rot': [['x', -70], ['z', -30]], 'zoom': 1.2})

# ---------- 3. T1 (Mz vuelve) y T2 (desfase en xy) ----------
arr = []; cyl = []
for k, h in enumerate([0.15, 0.45, 0.75, 1.0]):
    x = k*9.0; arr.append({'a': [x, 0, 0], 'b': [x, 0, 0.1 + 10*h], 'r': 0.7, 'c': GR}); cyl.append({'a': [x - 3, 0, 0], 'b': [x + 3, 0, 0], 'r': 0.12, 'c': '#999'})
ext({'name': 'x7_t1', 'w': 620, 'h': 300, 'models': [], 'arrows': arr, 'cyl': cyl,
     'labels': [L('justo tras el pulso: M$_z$ ≈ 0', [0, 0, 0], GR, s=48, a=[0, 0, 1.5]), L('tiempo ≫ T₁: M$_z$ = M₀', [0, 0, 0], GR, s=48, a=[27, 0, 10])],
     'rot': [['x', -80]], 'zoom': 0.9})
arr = []
for k, sp in enumerate([0, 25, 70, 170]):
    c0 = np.array([k*20.0, 0, 0])
    for i, a in enumerate(np.linspace(-sp, sp, 7)):
        a = np.radians(a); arr.append({'a': list(c0), 'b': list(c0 + 8*np.array([np.cos(a), np.sin(a), 0])), 'r': 0.35, 'c': PU})
ext({'name': 'x7_t2', 'w': 760, 'h': 260, 'models': [], 'arrows': arr,
     'labels': [L('todos en fase: M$_{xy}$ máxima', [0, 0, 0], PU, s=48, a=[8, 0, 0]), L('desfasados: M$_{xy}$ ≈ 0', [0, 0, 0], PU, s=48, a=[60, 8, 0])],
     'rot': [['x', -35]], 'zoom': 0.95})

# ---------- 4. tamaño y giro: ubiquitina frente a hemoglobina ----------
U = models(f'{P}/1D3Z.pdb')[0]; Xu = np.array([xyz(l) for l in U]); cu = Xu.mean(0)
H = [l for l in open(f'{P}/4HHB.pdb') if l.startswith('ATOM')]; Xh = np.array([xyz(l) for l in H]); ch = Xh.mean(0)
def shift(lines, d): return [l[:30] + '%8.3f%8.3f%8.3f' % tuple(xyz(l) + d) + l[54:] for l in lines]
pu = wpdb(f'{O}/ubq_s.pdb', shift(U, -cu + [-38, 0, 0])); ph = wpdb(f'{O}/hb_s.pdb', shift(H, -ch + [22, 0, 0]))
def rot_arrow(c, R, col):
    out = []
    for s in range(14):
        a1, a2 = np.radians(30 + s*20), np.radians(30 + s*20 + 14)
        out.append({'a': [c[0] + R*np.cos(a1), c[1] + R*np.sin(a1), c[2] + R*0.15], 'b': [c[0] + R*np.cos(a2), c[1] + R*np.sin(a2), c[2] + R*0.15], 'r': 0.5, 'c': col})
    return out
ext({'name': 'x7_tamano', 'w': 700, 'h': 380, 'models': [{'pdb': pu, 'mode': 'color', 'color': BL}, {'pdb': ph, 'mode': 'color', 'color': RD}],
     'cyl': rot_arrow([-38, 0, 0], 17, BL) + rot_arrow([22, 0, 0], 33, RD),
     'labels': [L('ubiquitina, 8,5 kDa: gira rápido (τc ≈ 4 ns)\n→ T₂ largo, señales finas', [-38, 0, 0], BL, s=32, a=[-38, -17, 0], side='b'), L('hemoglobina, 64 kDa: gira lento (τc ≈ 30 ns)\n→ T₂ corto, señales anchas', [22, 0, 0], RD, s=32, a=[22, -33, 0], side='b')],
     'rot': [['x', -20]], 'zoom': 1.45})

# ---------- 5. de dónde sale cada zona del espectro 1D ----------
pu1 = wpdb(f'{O}/ubq1.pdb', U)
ARO = {'PHE': ['CG', 'CD1', 'CD2', 'CE1', 'CE2', 'CZ', 'HD1', 'HD2', 'HE1', 'HE2', 'HZ'], 'TYR': ['CG', 'CD1', 'CD2', 'CE1', 'CE2', 'CZ', 'HD1', 'HD2', 'HE1', 'HE2'], 'HIS': ['CG', 'ND1', 'CD2', 'CE1', 'NE2', 'HD2', 'HE1']}
MET = ['HB1', 'HB2', 'HB3', 'HG11', 'HG12', 'HG13', 'HG21', 'HG22', 'HG23', 'HD11', 'HD12', 'HD13', 'HD21', 'HD22', 'HD23', 'HE1', 'HE2', 'HE3']
metl = [l for l in U if (l[17:20], l[12:16].strip()) in {(r, a) for r in ('ALA',) for a in ('HB1', 'HB2', 'HB3')} | {(r, a) for r in ('VAL',) for a in MET[3:9]} | {(r, a) for r in ('LEU',) for a in MET[9:15]} | {(r, a) for r in ('ILE',) for a in MET[6:12]} | {(r, a) for r in ('THR',) for a in MET[6:9]} | {(r, a) for r in ('MET',) for a in MET[15:]}]
arol = [l for l in U if l[17:20] in ARO and l[12:16].strip() in ARO[l[17:20]] and l[12:16].strip()[0] == 'H']
nh = [l for l in U if l[12:16].strip() == 'H']; ha = [l for l in U if l[12:16].strip() == 'HA']
pm = lambda n, ls: wpdb(f'{O}/{n}.pdb', ls)
ext({'name': 'x7_grupos', 'w': 640, 'h': 600, 'models': [{'pdb': pu1, 'mode': 'color', 'color': '#d8d8d8', 'op': 0.6}],
     'spheres': sphl(nh, AM, 0.6) + sphl(ha, '#8a8a8a', 0.5) + sphl(arol, AR, 0.65) + sphl(metl, OR, 0.5),
     'labels': [L('H de amida (NH)', xyz(nh[30]), AM), L('anillos aromáticos', xyz(arol[3]), AR), L('Hα', xyz(ha[50]), '#777'), L('metilos', xyz(metl[20]), OR)],
     'rot': [['y', 30]], 'zoom': 1.15})

# ---------- 6. HSQC: cada N–H de amida es un punto; plegada frente a desplegada ----------
bbN = [l for l in U if l[12:16].strip() == 'N' and l[17:20] != 'PRO']
cylNH = []
for l in nh:
    r = int(l[22:26]); n = [m for m in bbN if int(m[22:26]) == r]
    if n: cylNH.append({'a': list(xyz(n[0])), 'b': list(xyz(l)), 'r': 0.32, 'c': AM})
ext({'name': 'x7_nh_pleg', 'w': 560, 'h': 540, 'models': [{'pdb': pu1, 'mode': 'color', 'color': '#c8d6ef', 'op': 0.8}], 'cyl': cylNH,
     'labels': [L('cada enlace N–H de la cadena principal\n= un punto del HSQC (menos Pro)', xyz(nh[40]), BL)], 'rot': [['y', 30]], 'zoom': 1.1})
coil = [j for j in json.load(open(J4)) if j['name'] == 'x4c_rg_unf'][0]
coil['cyl'] = [c for c in coil['cyl'] if np.linalg.norm(np.array(c['a']) - np.array(c['b'])) < 4.5]
for c in coil['cyl']: c['c'] = RD
ext({'name': 'x7_nh_desp', 'w': 520, 'h': 500, 'models': [], 'cyl': coil['cyl'], 
     'labels': [L('desplegada: todos los N–H tienen\nun entorno parecido (agua)', coil['cyl'][len(coil['cyl'])//2]['a'], RD)], 'zoom': 0.95})

# ---------- 7. intercambio: libre ⇄ unida, y CSP sobre la superficie ----------
csp = json.load(open(f'{O}/csp.json')); thr, mean, lig = csp['thr'], csp['mean'], np.array(csp['lig'])
hi = [int(k) for k, v in csp['csp'].items() if v > thr]; me = [int(k) for k, v in csp['csp'].items() if mean < v <= thr]
sel = lambda rs: [l for l in U if int(l[22:26]) in rs and l[12:16].strip()[0] != 'H']
rest = [l for l in U if int(l[22:26]) not in hi + me and l[12:16].strip()[0] != 'H']
Rf = align(lig - Xu.mean(0), np.array([0.25, 0.35, 1.0])); cU = Xu.mean(0)
U = rotl(U, Rf, cU); lig = (lig - cU) @ Rf.T; Xu = np.array([xyz(l) for l in U]); pu1 = wpdb(f'{O}/ubq1r.pdb', U)
sel = lambda rs: [l for l in U if int(l[22:26]) in rs and l[12:16].strip()[0] != 'H']
rest = [l for l in U if int(l[22:26]) not in hi + me and l[12:16].strip()[0] != 'H']
ligs = [list(lig + rng.normal(0, 1.6, 3)) + [1.7, GR, 0.95] for _ in range(14)]
ext({'name': 'x7_csp_sup', 'w': 620, 'h': 580, 'models': [{'pdb': pm('c_rest', rest), 'mode': 'sphere', 'color': '#bdbdbd'}, {'pdb': pm('c_me', sel(me)), 'mode': 'sphere', 'color': '#f2a900'},
     {'pdb': pm('c_hi', sel(hi)), 'mode': 'sphere', 'color': RD}], 'spheres': ligs,
     'labels': [L('ligando', lig + [0, 0, 3], GR), L('CSP grande (barras rojas): el sitio de unión', np.mean([xyz(l) for l in sel(hi)], 0), RD), L('CSP medio', xyz(sel(me)[0]), '#c08a00'), L('sin cambio', xyz(rest[200]), '#777')],
     'zoomatoms': False, 'rot': [['y', 0]], 'zoom': 1.0})
ext({'name': 'x7_libre', 'w': 440, 'h': 440, 'models': [{'pdb': pu1, 'mode': 'color', 'color': BL}], 'labels': [L('A: proteína libre', Xu.mean(0) + [0, 14, 0], BL)], 'zoom': 1.0})
ext({'name': 'x7_unida', 'w': 440, 'h': 440, 'models': [{'pdb': pu1, 'mode': 'color', 'color': RD}], 'spheres': ligs, 'labels': [L('B: unida al ligando', Xu.mean(0) + [0, 14, 0], RD), L('ligando', lig + [0, 0, 3], GR)], 'zoom': 1.0})

# ---------- 8. PRE en la plastocianina ----------
pre = json.load(open(f'{O}/pre.json')); cu = np.array(pre['cu']); blank = [int(k) for k, v in pre['ratio'].items() if v < 0.5]
Lp = [l for l in open(f'{P}/1PLC.pdb') if l.startswith('ATOM')]
ext({'name': 'x7_pre', 'w': 600, 'h': 560, 'models': [{'pdb': wpdb(f'{O}/plc.pdb', Lp), 'mode': 'color', 'color': '#a0a0a0'},
     {'pdb': wpdb(f'{O}/plc_b.pdb', [l for l in Lp if int(l[22:26]) in blank]), 'mode': 'color', 'color': RD}],
     'spheres': [list(cu) + [1.6, OR, 1.0], list(cu) + [12, '#f5b070', 0.18]],
     'labels': [L('Cu(II) paramagnético', cu, '#b06000'), L('a menos de ~12 Å: señales borradas', cu + [9, 6, 0], RD), L('lejos: no cambian', xyz(Lp[400]), '#777')], 'zoom': 1.05})

# ---------- 9. φ en la hélice y en la lámina (Karplus) ----------
ext({'name': 'x7_phi', 'w': 560, 'h': 520, 'models': [{'pdb': pu1, 'mode': 'color', 'color': '#cfcfcf', 'op': 0.7},
     {'pdb': pm('ph_h', [l for l in U if 23 <= int(l[22:26]) <= 34]), 'mode': 'color', 'color': RD}, {'pdb': pm('ph_s', [l for l in U if int(l[22:26]) in list(range(1, 8)) + list(range(10, 18)) + list(range(40, 46)) + list(range(66, 72))]), 'mode': 'color', 'color': CY}],
     'labels': [L('hélice: φ ≈ −60°, ³J ≈ 4 Hz', np.mean([xyz(l) for l in U if 27 <= int(l[22:26]) <= 30], 0), RD), L('hebras: φ ≈ −120°, ³J ≈ 9 Hz', np.mean([xyz(l) for l in U if 3 <= int(l[22:26]) <= 5], 0), '#108090')], 'zoom': 1.1})

# ---------- 10. NOE: los H a menos de 5 Å de la Ile44 ----------
At = {(int(l[22:26]), l[12:16].strip()): xyz(l) for l in U}
src = At[(44, 'HD11')]; cyl = []
for (r, a), p in At.items():
    if a[0] != 'H' or r == 44: continue
    d = np.linalg.norm(p - src)
    if d < 5: cyl.append({'a': list(src), 'b': list(p), 'r': 0.2, 'c': '#0d6b1a' if d < 3 else (GR if d < 4 else '#8fd18f'), 'dash': True})
near = {int(l[22:26]) for l in U if np.linalg.norm(xyz(l) - src) < 11}
ext({'name': 'x7_noe', 'w': 600, 'h': 560, 'models': [{'pdb': pm('n_near', [l for l in U if int(l[22:26]) in near]), 'mode': 'stick', 'color': '#c8c8c8', 'r': 0.12}, {'pdb': pm('n_i44', [l for l in U if int(l[22:26]) == 44]), 'mode': 'stick', 'color': GR, 'r': 0.25}],
     'cyl': cyl, 'labels': [L('Ile44 (metilo δ)', src, GR), L(f'{len(cyl)} H a menos de 5 Å = {len(cyl)} NOEs\n(cuanto más oscura la línea, más cerca)', cyl[0]['b'], '#0d6b1a')], 'zoomatoms': False, 'zoom': 1.0, 'spheres': [list(src) + [0.5, GR]] + [c['b'] + [0.45, c['c']] for c in cyl]})

# ---------- 11. patrones de NOE de hélice y de hebra ----------
cyl = []
for i in range(23, 33):
    if (i, 'H') in At and (i + 1, 'H') in At: cyl.append({'a': list(At[(i, 'H')]), 'b': list(At[(i + 1, 'H')]), 'r': 0.14, 'c': GR, 'dash': True})
ext({'name': 'x7_ss_h', 'w': 460, 'h': 560, 'models': [{'pdb': pm('ss_h', [l for l in U if 22 <= int(l[22:26]) <= 34 and l[12:16].strip() in ('N', 'CA', 'C', 'O', 'H', 'HA')]), 'mode': 'stick', 'color': RD, 'r': 0.18}],
     'cyl': cyl, 'labels': [L('hélice: H–H de amidas seguidas\na ≈ 2,6 Å → NOE d$_{NN}$ fuerte', cyl[4]['b'], GR)], 'zoomatoms': False, 'zoom': 1.0})
cyl = []
for i in range(1, 17):
    if (i, 'HA') in At and (i + 1, 'H') in At and i not in (7, 8, 9): cyl.append({'a': list(At[(i, 'HA')]), 'b': list(At[(i + 1, 'H')]), 'r': 0.14, 'c': PU, 'dash': True})
ext({'name': 'x7_ss_b', 'w': 520, 'h': 520, 'models': [{'pdb': pm('ss_b', [l for l in U if 1 <= int(l[22:26]) <= 17 and l[12:16].strip() in ('N', 'CA', 'C', 'O', 'H', 'HA')]), 'mode': 'stick', 'color': CY, 'r': 0.18}],
     'cyl': cyl, 'labels': [L('hebra: Hα(i)–HN(i+1) a ≈ 2,2 Å\n→ NOE d$_{αN}$ muy fuerte', cyl[3]['b'], PU)], 'zoomatoms': False, 'zoom': 1.0})

# ---------- 12. conjunto de 10 modelos coloreado por la RMSD ----------
mm = []; ENS = models(f'{P}/1D3Z.pdb'); c0 = np.array([xyz(l) for l in ENS[0]]).mean(0)
t0 = np.mean([xyz(l) for m in ENS for l in m if int(l[22:26]) >= 73 and l[12:16].strip() == 'CA'], 0); Re = align(t0 - c0, np.array([1.0, 0.2, 0.3]))
ENS = [rotl(m, Re, c0) for m in ENS]
for k, m in enumerate(ENS):
    f = wpdb(f'{O}/ens_{k}.pdb', m); mm += [{'pdb': f, 'mode': 'color', 'color': BL, 'sel': {'resi': list(range(1, 71))}}, {'pdb': f, 'mode': 'color', 'color': RD, 'sel': {'resi': list(range(71, 77))}}]
tail = [xyz(l) for l in ENS[3] if int(l[22:26]) == 76 and l[12:16].strip() == 'CA'][0]
ext({'name': 'x7_conjunto', 'w': 620, 'h': 560, 'models': mm, 'labels': [L('núcleo: los 10 modelos coinciden\n(RMSD < 0,5 Å, bien definido)', np.array([xyz(l) for l in ENS[0]]).mean(0), BL, s=46), L('cola C-terminal 71–76: cada modelo\nla pone en un sitio (flexible)', tail, RD, s=46)], 'zoom': 1.1})
json.dump(jobs, open('jobs_T07.json', 'w'), default=float); print(len(jobs), 'escenas')
