# Escenas 3D del Tema 9 (plegamiento), con los colores de figs_T09.py. Estructuras reales: CI2 (2CI2), ribonucleasa A (7RSA),
# mioglobina (1A6M), λ-represor (1LMB), Fn3 de tenascina (1TEN) y colágeno (1BKV). Los estados desplegados e intermedios son
# cadenas de Cα generadas al azar (autoevitantes, 3,8 Å entre Cα): sirven para ver la idea, no son estructuras medidas.
# uso: python jobs_T09.py OUTDIR PDBDIR FIGDIR(lpf_T09.npy)  →  jobs_T09.json
import sys, json, numpy as np
O, P, F = sys.argv[1], sys.argv[2], sys.argv[3]
BL, RD, GR, PU, OR, CY, GY, GD = '#1f5fbf', '#d62728', '#2bb04a', '#7a3fc0', '#e08a00', '#18b4c8', '#8a8a8a', '#b8860b'
rng = np.random.default_rng(91); jobs = []
def ext(j): j['ext'] = True; jobs.append(j)
def L(t, p, c='#222222', s=50, side=None): d = {'t': t, 'p': list(map(float, p)), 'a': list(map(float, p)), 'c': c, 's': s}; d.update({'side': side} if side else {}); return d
def xyz(l): return np.array([float(l[30:38]), float(l[38:46]), float(l[46:54])])
def atoms(fn, ch=None, model1=True):
    out = []
    for l in open(fn):
        if model1 and l.startswith('ENDMDL'): break
        if l.startswith('ATOM') and (ch is None or l[21] == ch): out.append(l)
    return out
def wpdb(fn, lines): open(fn, 'w').write(''.join(lines) + 'END\n'); return fn
def get(Ls, r, n): return xyz([l for l in Ls if int(l[22:26]) == r and l[12:16].strip() == n][0])
def shift(lines, v): return [l[:30] + '%8.3f%8.3f%8.3f' % tuple(xyz(l) + v) + l[54:] for l in lines]
def setb(lines, f): return [l[:60] + '%6.2f' % f(l) + l[66:] for l in lines]
APO = {'ALA', 'VAL', 'LEU', 'ILE', 'MET', 'PHE', 'TRP', 'PRO'}

def coil(n, start, prev=None, avoid=None, step=3.8):
    """cadena de Cα autoevitante que crece desde «start»"""
    pts = [np.array(start, float)]; avoid = [] if avoid is None else list(avoid); d = rng.normal(size=3) if prev is None else np.array(start) - np.array(prev); d /= np.linalg.norm(d)
    while len(pts) < n + 1:
        for _ in range(200):
            v = d + rng.normal(scale=0.9, size=3); v /= np.linalg.norm(v)
            if np.dot(v, d) < -0.1: continue
            q = pts[-1] + step*v
            if all(np.linalg.norm(q - p) > 4.2 for p in pts[:-2] + avoid): break
        pts.append(q); d = v
    return pts[1:]
def rg(p): p = np.array(p); return np.sqrt(((p - p.mean(0))**2).sum(1).mean())
def coilrg(n, start, target, prev=None, avoid=None, tries=150):
    best = None
    for _ in range(tries):
        c = coil(n, start, prev, avoid); e = abs(rg([start] + c) - target)
        if best is None or e < best[0]: best = (e, c)
    return best[1]
def center(p, c): p = np.array(p); return list(p - p.mean(0) + c)
def capdb(pts, name):  # Cα de una cadena generada, como PDB invisible para que zoomTo la tenga en cuenta
    return wpdb(f'{O}/{name}.pdb', ['ATOM  %5d  CA  GLY A%4d    %8.3f%8.3f%8.3f  1.00  0.00           C\n' % (i + 1, i + 1, *p) for i, p in enumerate(pts)])
def tube(pts, col, r=0.55): return [{'a': list(pts[i]), 'b': list(pts[i + 1]), 'r': r, 'c': col} for i in range(len(pts) - 1)]

C = atoms(f'{P}/2CI2.pdb'); pC = wpdb(f'{O}/ci2.pdb', C); cC = np.mean([xyz(l) for l in C], 0)
res = sorted({int(l[22:26]) for l in C}); seq = {int(l[22:26]): l[17:20] for l in C}
CA = {r: get(C, r, 'CA') for r in res}

# ---------- 1. ribonucleasa A y sus 4 puentes disulfuro (Anfinsen) ----------
Rn = atoms(f'{P}/7RSA.pdb'); pR = wpdb(f'{O}/rnasa.pdb', Rn)
ss = [(26, 84), (40, 95), (58, 110), (65, 72)]
cyl = [{'a': list(get(Rn, a, 'SG')), 'b': list(get(Rn, b, 'SG')), 'r': 0.35, 'c': GD} for a, b in ss]
ext({'name': 'x9_rnasa', 'w': 720, 'h': 600, 'models': [{'pdb': pR, 'mode': 'color', 'color': '#5b8fd6'}, {'pdb': pR, 'mode': 'stick', 'color': GD, 'r': 0.3, 'sel': {'resi': sum(map(list, ss), []), 'atom': ['CA', 'CB', 'SG']}}],
     'cyl': cyl, 'labels': [L(f'Cys{a}–Cys{b}', (get(Rn, a, 'SG') + get(Rn, b, 'SG'))/2, GD, 50, sd) for (a, b), sd in zip(ss, ['l', 'r', 'b', 't'])] +
     [L('ribonucleasa A (124 aa): 8 Cys → 4 puentes S–S', get(Rn, 1, 'CA'), BL, 50, 't')], 'zoom': 1.05})

# ---------- 2. N ⇌ D: CI2 nativa y desplegada (Trp24 marcado) ----------
off = np.array([42.0, 0, 0]); Dp = [np.zeros(3)]; Dp += coilrg(len(res) - 1, Dp[0], 17); Dp = center(Dp, cC + off)
iW = res.index(24); W = get(C, 24, 'CZ2')
ext({'name': 'x9_nd', 'w': 1000, 'h': 560, 'models': [{'pdb': capdb(Dp, 'c_nd'), 'mode': 'none'}, {'pdb': pC, 'mode': 'color', 'color': GR}, {'pdb': pC, 'mode': 'stick', 'color': BL, 'r': 0.35, 'sel': {'resi': 24}}],
     'cyl': tube(Dp, RD), 'spheres': [list(Dp[iW]) + [1.8, BL]] + [list(p) + [0.9, RD] for p in Dp[::1]],
     'labels': [L('N: nativo, compacto (CI2, 2CI2)', CA[50], GR, 54, 't'), L('Trp24 enterrado: emite a ~335 nm', W, BL, 50, 'b'),
                L('D: desplegado (muchas formas)', Dp[40], RD, 54, 't'), L('Trp24 expuesto al agua: ~350 nm', Dp[iW], BL, 50, 'b')], 'zoom': 1.25})

# ---------- 3. N, I y D (tres estados): I conserva la hélice 31–43 ----------
hel = [r for r in res if 31 <= r <= 43]; offI = np.array([44.0, 0, 0]); offD = np.array([92.0, 0, 0])
Ih = [CA[r] + offI for r in hel]
n_before = hel[0] - res[0]; n_after = res[-1] - hel[-1]
Ib = coilrg(n_before, Ih[0], 6, Ih[1], Ih); Ia = coilrg(n_after, Ih[-1], 12, Ih[-2], Ih + Ib)
Dp3 = [np.zeros(3)]; Dp3 += coilrg(len(res) - 1, Dp3[0], 17); Dp3 = center(Dp3, cC + offD)
helI = [l for l in shift(C, offI) if 31 <= int(l[22:26]) <= 43]; pI = wpdb(f'{O}/ci2_hel.pdb', helI)
ext({'name': 'x9_nid', 'w': 1150, 'h': 520, 'models': [{'pdb': capdb(Ib + Ia + Dp3, 'c_nid'), 'mode': 'none'}, {'pdb': pC, 'mode': 'color', 'color': GR, 'sel': {'resi': [r for r in res if r not in hel]}}, {'pdb': pC, 'mode': 'color', 'color': PU, 'sel': {'resi': hel}}, {'pdb': pI, 'mode': 'color', 'color': PU}],
     'cyl': tube([Ih[0]] + Ib, OR) + tube([Ih[-1]] + Ia, OR) + tube(Dp3, RD), 'spheres': [list(p) + [0.8, OR] for p in Ib + Ia] + [list(p) + [0.8, RD] for p in Dp3],
     'labels': [L('N', CA[60], GR, 56, 't'), L('hélice (CD a 222 nm)', CA[37], PU, 46, 'b'), L('I: solo queda la hélice', Ih[6], OR, 46, 't'), L('D', Dp3[30], RD, 56, 't')], 'zoom': 1.3})

# ---------- 4. valor m: cadenas laterales apolares enterradas que se exponen al desplegar ----------
apo = [r for r in res if seq[r] in APO]
idx = [res.index(r) for r in apo]
ext({'name': 'x9_m', 'w': 1000, 'h': 560, 'models': [{'pdb': capdb(Dp, 'c_m'), 'mode': 'none'}, {'pdb': pC, 'mode': 'color', 'color': '#bdbdbd', 'op': 0.8}, {'pdb': pC, 'mode': 'sphere', 'color': OR, 'scale': 0.75, 'sel': {'resi': apo, 'atom': ['CB', 'CG', 'CG1', 'CG2', 'CD', 'CD1', 'CD2', 'CE', 'CE1', 'CE2', 'CZ', 'SD', 'NE1', 'CZ2', 'CZ3', 'CH2', 'CE3']}}],
     'cyl': tube(Dp, '#9a9a9a', 0.4), 'spheres': [list(Dp[i]) + [1.9, OR] for i in idx],
     'labels': [L('nativo: apolares dentro', CA[49], OR, 52, 't'), L('desplegado: apolares expuestos', Dp[idx[len(idx)//2]], OR, 52, 't')], 'zoom': 1.3})

# ---------- 5. mioglobina con su hemo: el ligando estabiliza al nativo ----------
Mb = [l for l in open(f'{P}/1A6M.pdb') if l.startswith(('ATOM', 'HETATM')) and (l.startswith('ATOM') or l[17:20] == 'HEM')]; pM = wpdb(f'{O}/mb.pdb', Mb)
fe = [xyz(l) for l in Mb if l[17:20] == 'HEM' and l[12:16].strip() == 'FE'][0]
ext({'name': 'x9_mb', 'w': 680, 'h': 580, 'models': [{'pdb': pM, 'mode': 'color', 'color': BL}, {'pdb': pM, 'mode': 'none', 'het': 'HEM', 'hetc': 'redCarbon'}],
     'labels': [L('hemo (ligando): holo, Tm más alta', fe, RD, 52, 'r'), L('apomioglobina sin hemo: menos estable', get(Mb, 120, 'CA'), BL, 52, 'l')], 'zoom': 1.1})

# ---------- 6. ΔCp: agua ordenada alrededor de los grupos apolares expuestos ----------
wat = []
for i in idx:
    for _ in range(9):
        v = rng.normal(size=3); v /= np.linalg.norm(v); wat.append(list(Dp[i] + 4.1*v - off + [0, 0, 0]) + [0.75, CY, 0.9])
Dh = [p - off for p in Dp]
ext({'name': 'x9_hidr', 'w': 700, 'h': 560, 'models': [{'pdb': capdb(Dh, 'c_h'), 'mode': 'none'}], 'cyl': tube(Dh, '#9a9a9a', 0.4), 'spheres': [list(Dh[i]) + [1.9, OR] for i in idx] + wat,
     'labels': [L('grupo apolar expuesto', Dh[idx[3]], OR, 50, 'l'), L('capa de agua ordenada → ΔCp > 0', np.array(wat[40][:3]), CY, 50, 'r')], 'zoom': 1.1})

# ---------- 7. agregación: cadenas desplegadas que se pegan por sus zonas apolares ----------
cols = [RD, BL, GR, PU, OR, CY]; cyl = []; sph = []; allp = []
for k in range(6):
    st = rng.normal(scale=7, size=3); ch = [st] + coilrg(45, st, 9, avoid=allp, tries=40); allp += ch
    cyl += tube(ch, cols[k], 0.5); sph += [list(p) + [0.8, cols[k]] for p in ch]
ext({'name': 'x9_agreg', 'w': 640, 'h': 560, 'models': [{'pdb': capdb(allp, 'c_ag'), 'mode': 'none'}], 'cyl': cyl, 'spheres': sph, 'labels': [L('agregado de cadenas desplegadas (> 1 µm en DLS)', allp[100], '#333333', 50, 't')], 'zoom': 1.0})

# ---------- 8. interacciones que estabilizan CI2: núcleo hidrófobo, puentes de H y puentes salinos ----------
N_ = [(r, get(C, r, 'N')) for r in res if seq[r] != 'PRO']; O_ = [(r, get(C, r, 'O')) for r in res]
hb = [(a, b) for (ra, a) in N_ for (rb, b) in O_ if abs(ra - rb) > 2 and np.linalg.norm(a - b) < 3.2]
pos = [(l, xyz(l)) for l in C if (l[17:20] == 'ARG' and l[12:16].strip() in ('NH1', 'NH2', 'NE')) or (l[17:20] == 'LYS' and l[12:16].strip() == 'NZ')]
neg = [(l, xyz(l)) for l in C if (l[17:20] == 'GLU' and l[12:16].strip() in ('OE1', 'OE2')) or (l[17:20] == 'ASP' and l[12:16].strip() in ('OD1', 'OD2'))]
sb = {}
for lp, a in pos:
    for ln, b in neg:
        if np.linalg.norm(a - b) < 4.0: sb[(int(lp[22:26]), int(ln[22:26]))] = (a, b)
print('puentes salinos CI2:', sorted(sb)); sbres = sorted({r for k in sb for r in k})
core = [r for r in apo if r not in (19, 20)]
ext({'name': 'x9_inter', 'w': 760, 'h': 620, 'models': [{'pdb': pC, 'mode': 'color', 'color': '#cfcfcf', 'op': 0.85},
     {'pdb': pC, 'mode': 'sphere', 'color': OR, 'scale': 0.5, 'sel': {'resi': core, 'atom': ['CB', 'CG', 'CG1', 'CG2', 'CD', 'CD1', 'CD2', 'CE', 'CZ', 'SD']}},
     {'pdb': pC, 'mode': 'stick', 'r': 0.25, 'cs': 'whiteCarbon', 'sel': {'resi': sbres, 'atom': ['CG', 'CD', 'CE', 'NZ', 'NE', 'CZ', 'NH1', 'NH2', 'OE1', 'OE2', 'OD1', 'OD2']}}],
     'cyl': [{'a': list(a), 'b': list(b), 'r': 0.16, 'c': CY, 'dash': True} for a, b in hb] + [{'a': list(a), 'b': list(b), 'r': 0.2, 'c': PU, 'dash': True} for a, b in sb.values()],
     'labels': [L('núcleo hidrófobo (efecto hidrófobo + vdW)', get(C, 49, 'CB'), OR, 50, 'l'), L('puentes de H de la cadena principal', (hb[len(hb)//2][0] + hb[len(hb)//2][1])/2, CY, 50, 't'),
                L('puentes salinos (contribución minoritaria)', list(sb.values())[0][0], PU, 50, 'r')], 'zoom': 1.5})

# ---------- 9. Φ sobre la estructura de CI2 (mismos valores que la gráfica; B = Φ) ----------
phi = {22: 0.15, 24: 0.1, 28: 0.0, 30: 0.25, 31: 0.75, 32: 0.7, 34: 0.6, 35: 0.95, 38: 0.55, 39: 0.5, 42: 0.45, 47: 0.35, 49: 0.4, 51: 0.3, 53: 0.25, 57: 0.05, 59: 0.0,
       64: 0.2, 66: 0.3, 68: 0.45, 69: 0.4, 70: 0.3, 76: 0.1, 80: 0.2, 82: 0.25}
rr = np.array(sorted(phi)); vv = np.array([phi[r] for r in rr])
pP = wpdb(f'{O}/ci2_phi.pdb', setb(C, lambda l: float(np.interp(int(l[22:26]), rr, vv))))
ext({'name': 'x9_phi', 'w': 700, 'h': 600, 'models': [{'pdb': pP, 'mode': 'bfac', 'putty': True, 'blo': 0.0, 'bhi': 0.9}],
     'labels': [L('N-cap de la hélice: Φ alto (formado en el ET)', CA[33], RD, 50, 't'), L('lazo reactivo: Φ ≈ 0', CA[58], BL, 50, 'r'), L('hebras y núcleo: Φ intermedio', CA[67], '#7a6fb0', 50, 'b')], 'zoom': 1.05})

# ---------- 10. núcleo de plegamiento de CI2 (nucleación-condensación) ----------
ext({'name': 'x9_nuc', 'w': 680, 'h': 580, 'models': [{'pdb': pC, 'mode': 'ss'}],
     'labels': [L('hélice: núcleo que se forma a la vez que el colapso', CA[37], RD, 50, 't'), L('hebras β: se condensan alrededor', CA[67], CY, 50, 'b')], 'zoom': 1.05})

# ---------- 11. orden de contacto: λ-represor (todo α, bajo) frente a Fn3 de tenascina (todo β, alto) ----------
def contacts(fn, ch, r0=None, r1=None, name='', lab=''):
    A = [l for l in atoms(fn, ch) if (r0 is None or r0 <= int(l[22:26]) <= r1)]
    ca = {int(l[22:26]): xyz(l) for l in A if l[12:16].strip() == 'CA'}; rs = sorted(ca); cy_ = []
    for i in rs:
        for j in rs:
            if j - i > 3 and np.linalg.norm(ca[i] - ca[j]) < 7.5: cy_.append({'a': list(ca[i]), 'b': list(ca[j]), 'r': 0.18, 'c': RD if j - i > 12 else BL})
    pf = wpdb(f'{O}/{name}.pdb', A); nl = sum(1 for c in cy_ if c['c'] == RD); print(name, 'contactos', len(cy_), 'lejanos', nl)
    ext({'name': name, 'w': 620, 'h': 560, 'models': [{'pdb': pf, 'mode': 'color', 'color': '#bdbdbd', 'op': 0.7}], 'cyl': cy_,
         'labels': [L(lab, ca[rs[len(rs)//2]], '#333333', 50, 't')], 'zoom': 1.05})
contacts(f'{P}/1LMB.pdb', '3', 6, 85, 'x9_co_a', 'λ-represor: casi todo contactos locales (azul)')
contacts(f'{P}/1TEN.pdb', None, None, None, 'x9_co_b', 'Fn3 de tenascina: muchos contactos lejanos (rojo)')

# ---------- 12. intercambio H/D: N de amida coloreados por protección (los mismos valores de la gráfica) ----------
nres, lpf = np.load(f'{F}/lpf_T09.npy'); lp = dict(zip(nres.astype(int), lpf))
sph = [list(get(C, r, 'N')) + [0.9, (RD if lp[r] > 4 else OR if lp[r] > 2.5 else CY)] for r in res if r in lp and not np.isnan(lp[r])]
ext({'name': 'x9_hdx', 'w': 700, 'h': 600, 'models': [{'pdb': pC, 'mode': 'color', 'color': '#d0d0d0', 'op': 0.8}], 'spheres': sph,
     'labels': [L('N–H con puente de H en hélice y hebras: lento', get(C, 37, 'N'), RD, 50, 't'), L('N–H expuestos en lazos: rápido', get(C, 58, 'N'), CY, 50, 'r')], 'zoom': 1.05})

# ---------- 13. apomioglobina: las hélices A, G y H se protegen antes (pulso de marca) ----------
Mp = [l for l in Mb if l.startswith('ATOM')]; pMp = wpdb(f'{O}/apomb.pdb', Mp)
A_, G_, H_, B_ = list(range(3, 19)), list(range(100, 119)), list(range(124, 150)), list(range(20, 36))
ext({'name': 'x9_apomb', 'w': 700, 'h': 600, 'models': [{'pdb': pMp, 'mode': 'color', 'color': '#cfcfcf', 'sel': {'resi': [r for r in range(1, 154) if r not in A_ + G_ + H_ + B_]}}, {'pdb': pMp, 'mode': 'color', 'color': RD, 'sel': {'resi': A_ + G_ + H_}}, {'pdb': pMp, 'mode': 'color', 'color': OR, 'sel': {'resi': B_}}],
     'labels': [L('hélices A, G y H: protegidas primero (ms)', get(Mp, 135, 'CA'), RD, 50, 'r'), L('hélice B: después', get(Mp, 28, 'CA'), OR, 50, 't'), L('resto: al final', get(Mp, 60, 'CA'), GY, 50, 'l')], 'zoom': 1.05})

# ---------- 14. colágeno: triple hélice (pico de DSC = separación de las tres cadenas) ----------
Cl = [('ATOM  ' + l[6:]) for l in open(f'{P}/1BKV.pdb') if l.startswith(('ATOM', 'HETATM')) and l[17:20] != 'HOH']; X = np.array([xyz(l) for l in Cl]); c0 = X.mean(0); _, _, V = np.linalg.svd(X - c0); Rm = V  # eje largo → x
Cl = [l[:30] + '%8.3f%8.3f%8.3f' % tuple(Rm @ (xyz(l) - c0)) + l[54:] for l in Cl]; pCl = wpdb(f'{O}/col.pdb', Cl)
ext({'name': 'x9_col', 'w': 900, 'h': 420, 'models': [{'pdb': pCl, 'mode': 'chain', 'colors': [RD, BL, GR]}, {'pdb': pCl, 'mode': 'stick', 'r': 0.18, 'cs': 'grayCarbon', 'sel': {'resn': 'GLY'}}],
     'labels': [L('triple hélice de colágeno (1BKV): 3 cadenas Gly-X-Y', xyz(Cl[len(Cl)//2]), '#333333', 50, 't'), L('al calentar se separan: pico endotérmico en DSC', xyz(Cl[30]), RD, 50, 'b')], 'zoom': 1.0, 'rot': [['y', 0]]})

json.dump(jobs, open(f'{O}/jobs_T09.json', 'w')); print(len(jobs), 'escenas')
