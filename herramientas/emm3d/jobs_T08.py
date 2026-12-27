# Escenas 3D del Tema 8 (dinámica), con los colores de las gráficas de figs_T08.py. Usa la estructura 1UBQ, la
# plastocianina 1PLC y los fotogramas/RMSF/PC1 reales de la dinámica (ana_T08.py). Etiquetas fuera del dibujo (ext).
# uso: python jobs_T08.py OUTDIR PDBDIR ANADIR  →  jobs_T08.json (render: node t6.js jobs_T08.json OUTDIR; luego extlabels.py OUTDIR)
import sys, json, numpy as np
O, P, A = sys.argv[1], sys.argv[2], sys.argv[3]
BL, RD, GR, PU, OR, CY, GY, GD = '#1f5fbf', '#d62728', '#2bb04a', '#7a3fc0', '#e08a00', '#18b4c8', '#8a8a8a', '#b8860b'
jobs = []
def ext(j): j['ext'] = True; jobs.append(j)
def L(t, p, c='#222222', s=34, a=None, side=None): d = {'t': t, 'p': list(map(float, p)), 'c': c, 's': s}; d.update({'side': side} if side else {}); d.update({'a': list(map(float, a))} if a is not None else {}); return d
def xyz(l): return np.array([float(l[30:38]), float(l[38:46]), float(l[46:54])])
def atoms(fn): return [l for l in open(fn) if l.startswith(('ATOM', 'HETATM'))]
def wpdb(fn, lines): open(fn, 'w').write(''.join(lines) + 'END\n'); return fn
def get(Ls, r, n): return xyz([l for l in Ls if int(l[22:26]) == r and l[12:16].strip() == n][0])
def setb(lines, f, hi=1e9): return [l[:60] + '%6.2f' % min(f(l), hi) + l[66:] for l in lines]
U = [l for l in atoms(f'{P}/1UBQ.pdb') if l.startswith('ATOM')]; pU = wpdb(f'{O}/ubq.pdb', U); cU = np.mean([xyz(l) for l in U], 0)
def arc(c, n, r, a0, a1, col, rad=0.35, k=18):
    n = n/np.linalg.norm(n); u = np.cross(n, [1, 0, 0]); u = u/np.linalg.norm(u) if np.linalg.norm(u) > 1e-3 else np.array([0, 1, 0]); v = np.cross(n, u); out = []
    for i in range(k):
        t1, t2 = np.radians(a0 + (a1 - a0)*i/k), np.radians(a0 + (a1 - a0)*(i + 0.7)/k)
        out.append({'a': list(c + r*(np.cos(t1)*u + np.sin(t1)*v)), 'b': list(c + r*(np.cos(t2)*u + np.sin(t2)*v)), 'r': rad, 'c': col})
    return out

# ---------- 1. tipos de movimiento en la ubiquitina (mismos colores que la escala de tiempos) ----------
f45 = np.mean([get(U, 45, n) for n in ('CG', 'CD1', 'CD2', 'CE1', 'CE2', 'CZ')], 0); k48 = get(U, 48, 'NZ'); l8 = get(U, 8, 'CA'); t74 = get(U, 74, 'CA')
cyl = arc(cU, np.array([0, 0, 1.0]), 19, 20, 320, BL, 0.45, 30)
ext({'name': 'x8_mov', 'w': 760, 'h': 620, 'models': [{'pdb': pU, 'mode': 'color', 'color': '#c8c8c8'},
     {'pdb': pU, 'mode': 'stick', 'color': GD, 'r': 0.3, 'sel': {'resi': 45}}, {'pdb': pU, 'mode': 'stick', 'color': OR, 'r': 0.3, 'sel': {'resi': 48}},
     {'pdb': pU, 'mode': 'color', 'color': GR, 'sel': {'resi': [7, 8, 9, 10, 11]}}, {'pdb': pU, 'mode': 'color', 'color': RD, 'sel': {'resi': [71, 72, 73, 74, 75, 76]}}],
     'cyl': cyl, 'arrows': [{'a': list(cU + 19*np.array([np.cos(np.radians(320)), np.sin(np.radians(320)), 0])), 'b': list(cU + 19*np.array([np.cos(np.radians(336)), np.sin(np.radians(336)), 0])), 'r': 1.1, 'c': BL}],
     'labels': [L('anillo de F45: gira (µs–ms)', f45, GD, s=58, a=f45, side='l'), L('cadena lateral de K48 (ps–ns)', k48, OR, s=58, a=k48, side='l'), L('lazo β1–β2 (rápido, ps–ns)', l8, GR, s=58, a=l8, side='t'),
                L('cola C-terminal: muy flexible', t74, RD, s=58, a=t74, side='r'), L('giro global de toda la proteína (τc ≈ ns)', cU + [0, -19, 0], BL, s=58, a=cU + [0, -19, 0], side='b')], 'zoom': 1.25})

# ---------- 2. factor B: «putty» de 1UBQ (grosor y color según B) ----------
ext({'name': 'x8_bfac', 'w': 640, 'h': 560, 'models': [{'pdb': pU, 'mode': 'bfac', 'putty': True, 'blo': 4, 'bhi': 40}],
     'labels': [L('cola C-terminal: B alto (gruesa y roja)', get(U, 74, 'CA'), RD, s=52, a=get(U, 74, 'CA'), side='r'), L('lazo β1–β2: B algo mayor', get(U, 9, 'CA'), '#c05050', s=52, a=get(U, 9, 'CA'), side='t'),
                L('hélice y núcleo: B bajo (fina y azul)', get(U, 27, 'CA'), BL, s=52, a=get(U, 27, 'CA'), side='l')], 'zoom': 1.0})

# ---------- 3. términos del campo de fuerzas sobre Met1–Gln2–Ile3 ----------
seg = [l for l in U if int(l[22:26]) in (1, 2, 3)]; c0 = np.mean([xyz(l) for l in seg], 0)
ps = wpdb(f'{O}/ff_seg.pdb', seg)
N2, CA2, C2, C1, O1, N3 = get(U, 2, 'N'), get(U, 2, 'CA'), get(U, 2, 'C'), get(U, 1, 'C'), get(U, 1, 'O'), get(U, 3, 'N')
SD1, CD3 = get(U, 1, 'SD'), get(U, 3, 'CD1'); OE2, N1 = get(U, 2, 'OE1'), get(U, 1, 'N')
def mid(*p): return np.mean(p, 0)
ang = []
v1, v2 = (N2 - CA2)/np.linalg.norm(N2 - CA2), (C2 - CA2)/np.linalg.norm(C2 - CA2)
for i in range(10):
    t1, t2 = i/10, (i + 0.7)/10; p1 = CA2 + 0.8*((1 - t1)*v1 + t1*v2)/np.linalg.norm((1 - t1)*v1 + t1*v2); p2 = CA2 + 0.8*((1 - t2)*v1 + t2*v2)/np.linalg.norm((1 - t2)*v1 + t2*v2)
    ang.append({'a': list(p1), 'b': list(p2), 'r': 0.09, 'c': GR})
ext({'name': 'x8_ff', 'w': 900, 'h': 700, 'models': [{'pdb': ps, 'mode': 'stick', 'r': 0.16}],
     'cyl': [{'a': list(N2), 'b': list(CA2), 'r': 0.3, 'c': BL, 'op': 0.8}] + ang + [{'a': list(C1), 'b': list(N2), 'r': 0.26, 'c': PU, 'op': 0.8}, {'a': list(CA2), 'b': list(C2), 'r': 0.26, 'c': PU, 'op': 0.8},
             {'a': list(SD1), 'b': list(CD3), 'r': 0.1, 'c': OR, 'dash': True}, {'a': list(O1), 'b': list(N3), 'r': 0.1, 'c': RD, 'dash': True}],
     'labels': [L('enlace N–Cα (se estira)', mid(N2, CA2), BL, s=52, a=mid(N2, CA2), side='r'), L('ángulo N–Cα–C (se abre/cierra)', CA2 + 0.8*(v1 + v2)/2, GR, s=52, a=CA2 + 0.8*(v1 + v2)/2, side='t'),
                L('torsión φ (gira alrededor de C–N–Cα–C)', mid(C1, N2), PU, s=52, a=mid(C1, N2), side='l'), L('van der Waals entre átomos no enlazados', mid(SD1, CD3), OR, s=52, a=mid(SD1, CD3), side='b'),
                L('electrostática O(δ−)···N(δ+)', mid(O1, N3), RD, s=52, a=mid(O1, N3), side='r')], 'zoom': 1.9})

# ---------- 4. S² de la dinámica sobre la estructura (B = 1 − S²: rígido azul, móvil rojo) ----------
R = np.load(f'{A}/ana_T08.npz'); s2 = dict(zip(R['s2res'].tolist(), R['s2'].tolist()))
pS = wpdb(f'{O}/ubq_s2.pdb', setb(U, lambda l: 1 - s2.get(int(l[22:26]), 0.3), 0.5))
ext({'name': 'x8_s2', 'w': 640, 'h': 560, 'models': [{'pdb': pS, 'mode': 'bfac', 'putty': True, 'blo': 0.05, 'bhi': 0.5}],
     'labels': [L('S² alto: N–H rígidos (núcleo)', get(U, 27, 'CA'), BL, s=52, a=get(U, 27, 'CA'), side='l'), L('S² bajo: cola C-terminal móvil', get(U, 74, 'CA'), RD, s=52, a=get(U, 74, 'CA'), side='r')], 'zoom': 1.0})

# ---------- 5. RMSD: estructura inicial frente a la final a 300 K y 450 K ----------
i3 = f'{A}/ubq_300_ini.pdb'; f3 = f'{A}/ubq_300_fin.pdb'; f4 = f'{A}/ubq_450_fin.pdb'
def capos(fn): return {int(l[22:26]): xyz(l) for l in open(fn) if l.startswith('ATOM') and l[12:16].strip() == 'CA'}
def kabsch(P0, Q0):
    pc, qc = P0.mean(0), Q0.mean(0); H = (P0 - pc).T @ (Q0 - qc); Uu, S, Vt = np.linalg.svd(H); d = np.sign(np.linalg.det(Vt.T @ Uu.T)); D = np.diag([1, 1, d]); Rm = Vt.T @ D @ Uu.T; return Rm, pc, qc
ref = capos(i3); keys = list(range(1, 71))
def fitT(fn):
    q = capos(fn); Rm, pc, qc = kabsch(np.array([q[k] for k in keys]), np.array([ref[k] for k in keys])); T = np.zeros(12); T[[0, 1, 2]] = Rm[0]; T[[4, 5, 6]] = Rm[1]; T[[8, 9, 10]] = Rm[2]; t = qc - Rm @ pc; T[3], T[7], T[11] = t; return T.tolist()
c3 = np.mean(list(ref.values()), 0)
ext({'name': 'x8_rmsd', 'w': 700, 'h': 580, 'models': [{'pdb': i3, 'mode': 'color', 'color': '#9a9a9a', 'op': 0.9}, {'pdb': f3, 'mode': 'color', 'color': BL, 'T': fitT(f3)}, {'pdb': f4, 'mode': 'color', 'color': RD, 'T': fitT(f4)}],
     'labels': [L('estructura de partida (t = 0)', ref[35], '#777', s=52, a=ref[35], side='t'), L('final a 300 K: casi igual (RMSD bajo)', ref[24], BL, s=52, a=ref[24], side='l'), L('final a 450 K: se aleja (RMSD alto)', ref[62], RD, s=52, a=ref[62], side='r')], 'zoom': 1.0})

# ---------- 6. radio de giro: esfera de radio Rg ----------
def rg(fn):
    X = np.array([xyz(l) for l in open(fn) if l.startswith('ATOM') and not l[76:78].strip() == 'H']); c = X.mean(0); return c, np.sqrt(((X - c)**2).sum(1).mean())
ca3, r3 = rg(f3); ca4, r4 = rg(f4)
ext({'name': 'x8_rg', 'w': 1000, 'h': 460, 'models': [{'pdb': f3, 'mode': 'color', 'color': BL, 'T': [1, 0, 0, -ca3[0] - 17, 0, 1, 0, -ca3[1], 0, 0, 1, -ca3[2]]}, {'pdb': f4, 'mode': 'color', 'color': RD, 'T': [1, 0, 0, -ca4[0] + 17, 0, 1, 0, -ca4[1], 0, 0, 1, -ca4[2]]}],
     'spheres': [[-17, 0, 0, r3, BL, 0.25], [17, 0, 0, r4, RD, 0.25]],
     'labels': [L(f'300 K: Rg = {r3:.1f} Å', [-17, -r3, 0], BL, s=50, a=[-17, -r3, 0], side='b'), L(f'450 K: Rg = {r4:.1f} Å', [17, -r4, 0], RD, s=50, a=[17, -r4, 0], side='b')], 'zoom': 1.0})

# ---------- 7. RMSF sobre la estructura (putty con el RMSF real de la dinámica a 300 K) ----------
rmsf = dict(zip(range(1, 77), R['rmsf300'].tolist())); hiR = float(np.percentile(R['rmsf300'], 95)); pR = wpdb(f'{O}/ubq_rmsf.pdb', setb(U, lambda l: rmsf.get(int(l[22:26]), 0.5), hiR))
ext({'name': 'x8_rmsf', 'w': 640, 'h': 560, 'models': [{'pdb': pR, 'mode': 'bfac', 'putty': True, 'blo': 0.3, 'bhi': hiR}],
     'labels': [L('RMSF alto: cola y lazos', get(U, 74, 'CA'), RD, s=52, a=get(U, 74, 'CA'), side='r'), L('RMSF bajo: hélice y lámina', get(U, 27, 'CA'), BL, s=52, a=get(U, 27, 'CA'), side='l')], 'zoom': 1.0})

# ---------- 8. PCA: flechas del modo principal (PC1) sobre los Cα ----------
pc1 = np.load(f'{A}/pc1.npy'); cai = capos(i3); s = 9/np.linalg.norm(pc1, axis=1).max()
arr = [{'a': list(cai[k + 1]), 'b': list(cai[k + 1] + s*pc1[k]), 'r': 0.45, 'c': PU} for k in range(70) if np.linalg.norm(s*pc1[k]) > 1.6]
big = int(np.argmax(np.linalg.norm(pc1, axis=1))) + 1
ext({'name': 'x8_pca', 'w': 640, 'h': 560, 'models': [{'pdb': i3, 'mode': 'color', 'color': '#bdbdbd'}], 'arrows': arr,
     'labels': [L('PC1: dirección del movimiento colectivo más grande', cai[big] + s*pc1[big - 1], PU, a=cai[big] + s*pc1[big - 1], s=52, side='b')], 'zoom': 1.0})

# ---------- 9. puente salino K27–D52 ----------
nz, od = get(U, 27, 'NZ'), get(U, 52, 'OD1')
ext({'name': 'x8_sb', 'w': 600, 'h': 520, 'models': [{'pdb': pU, 'mode': 'color', 'color': '#cfcfcf'}, {'pdb': pU, 'mode': 'stick', 'color': BL, 'r': 0.4, 'sel': {'resi': [27, 52]}}],
     'cyl': [{'a': list(nz), 'b': list(od), 'r': 0.22, 'c': BL, 'dash': True}],
     'labels': [L('Lys27 (+)', get(U, 27, 'CE'), BL, s=52, a=get(U, 27, 'CE'), side='l'), L('Asp52 (−)', get(U, 52, 'CG'), BL, s=52, a=get(U, 52, 'CG'), side='b'), L('distancia K27–D52 que se sigue\nen la trayectoria', (nz + od)/2, '#333', s=52, a=(nz + od)/2, side='r')], 'zoom': 1.5})

# ---------- 10. disolvente: implícito (continuo) frente a explícito (moléculas de agua) ----------
Xh = np.array([xyz(l) for l in U]); g = np.arange(-24, 24.1, 3.1); W = []
for x in g:
    for y in g:
        for z in g:
            p = cU + np.array([x, y, z]) + np.random.default_rng(int(1000*(x + 2*y + 3*z)) % 99991).uniform(-0.7, 0.7, 3)
            if np.min(np.linalg.norm(Xh - p, axis=1)) > 2.8: W.append(p)
rng = np.random.default_rng(1); wsph, wcyl = [], []; nW = 0
for p in W:
    if abs(p[2] - cU[2]) > 4.7: continue                       # solo un corte de la caja, para ver la proteína dentro
    nW += 1; u = rng.normal(size=3); u /= np.linalg.norm(u); v = np.cross(u, rng.normal(size=3)); v /= np.linalg.norm(v); th = np.radians(52.25)
    wsph.append(list(p) + [0.55, '#e03030'])
    for h in (p + 0.96*(np.cos(th)*u + np.sin(th)*v), p + 0.96*(np.cos(th)*u - np.sin(th)*v)): wsph.append(list(h) + [0.32, '#f4f4f4']); wcyl.append({'a': list(p), 'b': list(h), 'r': 0.16, 'c': '#d9d9d9'})
ext({'name': 'x8_expl', 'w': 620, 'h': 560, 'models': [{'pdb': pU, 'mode': 'color', 'color': GR}], 'spheres': wsph, 'cyl': wcyl,
     'labels': [L(f'agua explícita (TIP3P): corte de una caja\ncon {len(W)} moléculas alrededor de la proteína', cU + [24, 24, 0], BL, s=52, a=cU + [21, 21, 0], side='t')], 'zoom': 1.05})
ext({'name': 'x8_impl', 'w': 620, 'h': 560, 'models': [{'pdb': pU, 'mode': 'color', 'color': GR}], 'spheres': [list(cU) + [24, '#4a8fe0', 0.22]],
     'labels': [L('disolvente implícito: un medio continuo (ε ≈ 80)', cU + [17, 17, 0], BL, s=52, a=cU + [17, 17, 0], side='t')], 'zoom': 1.05})

# ---------- 11. metaloproteína del examen (ilustración con la plastocianina 1PLC): Cu y lazo lejano ----------
Pc = atoms(f'{P}/1PLC.pdb'); pP = wpdb(f'{O}/pc.pdb', [l for l in Pc if l.startswith('ATOM') or 'CU' in l[12:16]])
cu = xyz([l for l in Pc if l[12:16].strip() == 'CU'][0]); lz = get(Pc, 48, 'CA')
ext({'name': 'x8_metal', 'w': 680, 'h': 560, 'models': [{'pdb': pP, 'mode': 'color', 'color': '#c8c8c8'}, {'pdb': pP, 'mode': 'color', 'color': RD, 'sel': {'resi': [45, 46, 47, 48, 49, 50, 51]}},
     {'pdb': pP, 'mode': 'stick', 'color': OR, 'r': 0.25, 'sel': {'resi': [37, 46, 84, 87, 92]}}],
     'spheres': [list(cu) + [1.3, OR]], 'cyl': [{'a': list(cu), 'b': list(lz), 'r': 0.15, 'c': '#555', 'dash': True}],
     'labels': [L('centro activo (Cu)', cu, OR, s=56, a=cu, side='t'), L('lazo lejano (sitio del ión, mutación)', lz, RD, s=56, a=lz, side='b'), L(f'{np.linalg.norm(lz - cu):.0f} Å', (cu + lz)/2, '#444', s=56, a=(cu + lz)/2, side='r')], 'zoom': 1.0})
json.dump(jobs, open('jobs_T08.json', 'w')); print(len(jobs), 'escenas;', len(W), 'aguas')
