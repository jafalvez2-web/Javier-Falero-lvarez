# Escenas 3D del Tema 10 (interacciones), con los colores de figs_T10.py. Estructuras reales: barnasa–barstar (1BRS),
# plastocianina–citocromo f (2PCF, complejo de RMN paramagnética), proteasa del VIH-1 con amprenavir (3NU3),
# p38 con SB203580 (1A9U) y estreptavidina con biotina (1STP).
# Se CALCULAN aquí: la superficie enterrada (Shrake-Rupley), los residuos de interfaz, un CSP «simulado» de la plastocianina
# a partir de la distancia a la cyt f (se guarda en csp_pc.npy para la gráfica) y el «epítopo STD» del SB203580 como
# número de átomos de la proteína a menos de 5 Å de cada átomo del ligando.
# uso: python jobs_T10.py OUTDIR PDBDIR  →  jobs_T10.json (+ csp_pc.npy en OUTDIR)
import sys, json, numpy as np
from scipy.spatial import cKDTree
O, P = sys.argv[1], sys.argv[2]
BL, RD, GR, PU, OR, CY, GY, GD = '#1f5fbf', '#d62728', '#2bb04a', '#7a3fc0', '#e08a00', '#18b4c8', '#8a8a8a', '#b8860b'
rng = np.random.default_rng(101); jobs = []
def ext(j): j['ext'] = True; jobs.append(j)
def L(t, p, c='#222222', s=50, side=None): d = {'t': t, 'p': list(map(float, p)), 'a': list(map(float, p)), 'c': c, 's': s}; d.update({'side': side} if side else {}); return d
def xyz(l): return np.array([float(l[30:38]), float(l[38:46]), float(l[46:54])])
def rd(fn, ch=None, het=False, alt=True):
    out = []
    for l in open(fn):
        if l.startswith('ENDMDL'): break
        if (l.startswith('ATOM') or (het and l.startswith('HETATM'))) and (ch is None or l[21] in ch) and l[17:20] != 'HOH' and l[76:78].strip() != 'H' and l[12:16].strip()[0] != 'H' and (not alt or l[16] in ' A'):
            out.append(l[:16] + ' ' + l[17:])
    return out
def wpdb(fn, lines): open(f'{O}/{fn}', 'w').write(''.join(lines) + 'END\n'); return f'{O}/{fn}'
def setc(lines, X): return [l[:30] + '%8.3f%8.3f%8.3f' % tuple(x) + l[54:] for l, x in zip(lines, X)]
def setb(lines, f): return [l[:60] + '%6.2f' % f(l) + l[66:] for l in lines]
def get(Ls, r, n, ch=None): return xyz([l for l in Ls if int(l[22:26]) == r and l[12:16].strip() == n and (ch is None or l[21] == ch)][0])
def resi(l): return int(l[22:26])
def frame(A, B):
    """rota todo para que el eje A→B quede en x (horizontal) y el complejo se vea de lado"""
    ca, cb = np.mean([xyz(l) for l in A], 0), np.mean([xyz(l) for l in B], 0); ex = (cb - ca)/np.linalg.norm(cb - ca)
    X = np.array([xyz(l) for l in A + B]) - (ca + cb)/2; Xp = X - np.outer(X @ ex, ex); _, _, V = np.linalg.svd(Xp); ey = V[0] - (V[0] @ ex)*ex; ey /= np.linalg.norm(ey)
    R = np.array([ex, ey, np.cross(ex, ey)]); c0 = (ca + cb)/2; return lambda p: R @ (np.asarray(p) - c0)
def rot(lines, T): return setc(lines, [T(xyz(l)) for l in lines])
RAD = {'C': 1.7, 'N': 1.55, 'O': 1.52, 'S': 1.8}
def sasa(lines, n=200):
    X = np.array([xyz(l) for l in lines]); r = np.array([RAD.get(l[12:16].strip()[0], 1.7) + 1.4 for l in lines])
    k = np.arange(n) + 0.5; phi = np.arccos(1 - 2*k/n); th = np.pi*(1 + 5**0.5)*k; S = np.c_[np.cos(th)*np.sin(phi), np.sin(th)*np.sin(phi), np.cos(phi)]
    t = cKDTree(X); tot = 0.0
    for i in range(len(X)):
        pts = X[i] + r[i]*S; nb = [j for j in t.query_ball_point(X[i], r[i] + 3.2) if j != i]
        free = np.ones(n, bool)
        for j in nb: free &= ((pts - X[j])**2).sum(1) > r[j]**2
        tot += 4*np.pi*r[i]**2*free.mean()
    return tot
def interfaz(A, B, d=4.5):
    tb = cKDTree([xyz(l) for l in B]); ta = cKDTree([xyz(l) for l in A])
    ra = sorted({resi(l) for l in A if tb.query_ball_point(xyz(l), d)}); rb = sorted({resi(l) for l in B if ta.query_ball_point(xyz(l), d)}); return ra, rb

# ======== barnasa (A) – barstar (D), 1BRS ========
Bn, Bs = rd(f'{P}/1BRS.pdb', 'A'), rd(f'{P}/1BRS.pdb', 'D'); T = frame(Bn, Bs); Bn, Bs = rot(Bn, T), rot(Bs, T)
sA, sB, sAB = sasa(Bn), sasa(Bs), sasa(Bn + Bs); bsa = sA + sB - sAB; print(f'1BRS superficie enterrada total {bsa:.0f} Å² (barnasa {sA - (sAB - sB):.0f}?)')
ia, ib = interfaz(Bn, Bs); print('interfaz barnasa', ia, 'barstar', ib)
pBn, pBs = wpdb('bn.pdb', Bn), wpdb('bs.pdb', Bs)
# 1. encuentro: separadas (izquierda) y complejo (derecha)
off = np.array([-100.0, 0, 0]); sep = np.array([40.0, 0, 0])
Bn_l = setc(Bn, [xyz(l) + off for l in Bn]); c_s = np.mean([xyz(l) for l in Bs], 0)
th = np.radians(150); Rz = np.array([[np.cos(th), -np.sin(th), 0], [np.sin(th), np.cos(th), 0], [0, 0, 1]])
Bs_l = setc(Bs, [Rz @ (xyz(l) - c_s) + c_s + off + sep for l in Bs])
ext({'name': 'x10_encuentro', 'w': 1150, 'h': 420, 'models': [{'pdb': wpdb('bnl.pdb', Bn_l), 'mode': 'color', 'color': BL}, {'pdb': wpdb('bsl.pdb', Bs_l), 'mode': 'color', 'color': RD},
     {'pdb': pBn, 'mode': 'color', 'color': BL}, {'pdb': pBs, 'mode': 'color', 'color': RD}],
     'labels': [L('barnasa (azul) y barstar (rojo) libres: chocan con cualquier orientación', off + sep*0.55 + np.array([0, 8, 0]), '#333333', 46, 't'), L('complejo específico (1BRS)', np.array([0, 0, 0]), '#333333', 50, 'b')], 'zoom': 1.2})
# 2. interfaz y superficie enterrada
ext({'name': 'x10_bb', 'w': 800, 'h': 600, 'models': [{'pdb': pBn, 'mode': 'color', 'color': '#9fb8e0', 'op': 0.9}, {'pdb': pBs, 'mode': 'color', 'color': '#e8a3a3', 'op': 0.9},
     {'pdb': pBn, 'mode': 'stick', 'color': BL, 'r': 0.25, 'sel': {'resi': ia}}, {'pdb': pBs, 'mode': 'stick', 'color': RD, 'r': 0.25, 'sel': {'resi': ib}}],
     'labels': [L(f'superficie enterrada ≈ {bsa:.0f} Å² (calculada)', np.array([0, 16, 0]), '#333333', 50, 't'), L(f'{len(ia)} residuos de la barnasa en la interfaz', get(Bn, ia[len(ia)//2], 'CA'), BL, 50, 'l'), L(f'{len(ib)} residuos del barstar', get(Bs, ib[len(ib)//2], 'CA'), RD, 50, 'r')], 'zoom': 1.15})
# 3. hot spots (mismos valores que la gráfica)
hot_bn = {27: 5.4, 59: 5.2, 83: 5.4, 87: 5.5, 102: 6.1}; hot_bs = {29: 3.4, 35: 4.5, 38: 1.6, 39: 7.7, 42: 1.8, 76: 1.3}
def colh(v): return RD if v >= 4 else (OR if v >= 2 else GY)
mods = [{'pdb': pBn, 'mode': 'color', 'color': '#c9d6ee', 'op': 0.6}, {'pdb': pBs, 'mode': 'color', 'color': '#e3d4f0', 'op': 0.6}]
for pdb, hs in [(pBn, hot_bn), (pBs, hot_bs)]:
    for r_, v in hs.items(): mods.append({'pdb': pdb, 'mode': 'sphere', 'color': colh(v), 'scale': 0.6, 'sel': {'resi': r_, 'atom': ['CA', 'CB', 'CG', 'CD', 'CE', 'NZ', 'NE', 'CZ', 'NH1', 'NH2', 'OD1', 'OD2', 'OG1', 'CG2', 'ND1', 'NE2', 'CD2', 'CE1', 'CD1', 'CE2', 'OH', 'NE1', 'CZ2', 'CZ3', 'CE3', 'CH2', 'OE1', 'OE2']}})
ext({'name': 'x10_hot', 'w': 800, 'h': 600, 'models': mods,
     'labels': [L('H102 barnasa: 6,1 kcal/mol', get(Bn, 102, 'NE2'), RD, 50, 'l'), L('D39 barstar: 7,7 kcal/mol', get(Bs, 39, 'OD1'), RD, 50, 'r'), L('R59 / R83 / R87 / K27: anillo de hot spots', get(Bn, 83, 'CZ'), RD, 50, 'b'),
                L('W38, T42, E76: < 2 (no son hot spots)', get(Bs, 76, 'CD'), GY, 50, 't')], 'zoom': 1.5})

# ======== plastocianina (A) – citocromo f (B), 2PCF (modelo 1) ========
Pc, Cf = rd(f'{P}/2PCF.pdb', 'A'), rd(f'{P}/2PCF.pdb', 'B'); Ht = [l for l in rd(f'{P}/2PCF.pdb', 'AB', het=True) if l.startswith('HETATM')]
T = frame(Pc, Cf); Pc, Cf, Ht = rot(Pc, T), rot(Cf, T), rot(Ht, T)
sP, sC, sPC = sasa(Pc), sasa(Cf), sasa(Pc + Cf); print(f'2PCF superficie enterrada total {sP + sC - sPC:.0f} Å² (diapositiva 1138)')
ip, ic = interfaz(Pc, Cf, 4.5); print('interfaz Pc', ip, 'Cf', ic)
tC = cKDTree([xyz(l) for l in Cf]); dmin = {}
for l in Pc: d, _ = tC.query(xyz(l)); dmin[resi(l)] = min(dmin.get(resi(l), 99), d)
rr = np.array(sorted(dmin)); csp = np.array([0.24*np.exp(-max(dmin[r] - 3.0, 0)/1.5) for r in rr]) + np.abs(rng.normal(0, 0.008, len(rr)))
np.save(f'{O}/csp_pc.npy', np.c_[rr, csp]); cspd = dict(zip(rr, csp)); print('CSP > 0.1:', [r for r in rr if cspd[r] > 0.1])
pPc, pCf, pHt = wpdb('pc.pdb', Pc), wpdb('cf.pdb', Cf), wpdb('pcht.pdb', Ht)
acid = [r for r in sorted({resi(l) for l in Pc}) if [l for l in Pc if resi(l) == r][0][17:20] in ('ASP', 'GLU') and 42 <= r <= 61]
lys = [r for r in sorted({resi(l) for l in Cf}) if [l for l in Cf if resi(l) == r][0][17:20] in ('LYS', 'ARG') and dmin and cKDTree([xyz(l) for l in Pc]).query(get(Cf, r, 'CA'))[0] < 14]
print('ácidos Pc', acid, 'básicos Cf', lys)
cu = [xyz(l) for l in Ht if l[17:20].strip() == 'CU'][0]
SC = ['CG', 'CD', 'OD1', 'OD2', 'OE1', 'OE2', 'CE', 'NZ', 'NE', 'CZ', 'NH1', 'NH2']
ext({'name': 'x10_pcf', 'w': 900, 'h': 560, 'models': [{'pdb': pPc, 'mode': 'color', 'color': '#9fb8e0'}, {'pdb': pCf, 'mode': 'color', 'color': '#f2c48a', 'op': 0.9}, {'pdb': pHt, 'mode': 'none', 'het': 'HEC', 'hetc': 'orangeCarbon'},
     {'pdb': pPc, 'mode': 'sphere', 'color': RD, 'scale': 0.55, 'sel': {'resi': acid, 'atom': SC}}, {'pdb': pCf, 'mode': 'sphere', 'color': BL, 'scale': 0.55, 'sel': {'resi': lys, 'atom': SC}}],
     'spheres': [list(cu) + [1.1, '#2aa198']],
     'labels': [L('plastocianina: parche ácido (D/E 42–61)', get(Pc, acid[len(acid)//2], 'CA'), RD, 50, 'l'), L('citocromo f: lisinas', get(Cf, lys[len(lys)//2], 'CA'), BL, 50, 'r'),
                L('Cu', cu, '#2aa198', 50, 't'), L('hemo', np.mean([xyz(l) for l in Ht if l[17:20] == 'HEC'], 0), OR, 50, 'b')], 'zoom': 1.1})
# CSP en la superficie de la plastocianina (B = CSP)
pPcB = wpdb('pc_csp.pdb', setb(Pc, lambda l: cspd[resi(l)]))
ext({'name': 'x10_csp', 'w': 900, 'h': 560, 'models': [{'pdb': pPcB, 'mode': 'bfac', 'putty': True, 'blo': 0.0, 'bhi': 0.2}, {'pdb': pCf, 'mode': 'color', 'color': '#d8d8d8', 'op': 0.55}],
     'labels': [L('CSP alto (rojo): cara que toca la cyt f', get(Pc, max(rr, key=lambda r: cspd[r]), 'CA'), RD, 50, 't'), L('CSP ≈ 0 (azul): lejos de la interfaz', get(Pc, min(rr, key=lambda r: cspd[r] - 0.001*r), 'CA'), BL, 50, 'l'),
                L('citocromo f (gris)', get(Cf, 150, 'CA'), GY, 50, 'r')], 'zoom': 1.1})
# HADDOCK: activos (CSP alto y expuestos) y pasivos (vecinos), con AIRs; las dos proteínas separadas 14 Å
act_p = sorted(sorted(rr, key=lambda r: -cspd[r])[:10]); act_c = [r for r in ic if r % 2 == 0][:8]
tP = cKDTree([get(Pc, r, 'CA') for r in act_p]); pas_p = [r for r in rr if r not in act_p and tP.query(get(Pc, r, 'CA'))[0] < 7.0 and cspd[r] > 0.03]
caC = {r: get(Cf, r, 'CA') for r in sorted({resi(l) for l in Cf})}; tA = cKDTree([caC[r] for r in act_c]); pas_c = [r for r in caC if r not in act_c and r in ic + [x + 1 for x in ic] and tA.query(caC[r])[0] < 7.0]
sh = np.array([-14.0, 0, 0]); PcS = setc(Pc, [xyz(l) + sh for l in Pc]); pPcS = wpdb('pc_sep.pdb', PcS)
airs = [{'a': list(get(PcS, a, 'CA')), 'b': list(caC[b]), 'r': 0.18, 'c': PU, 'dash': True} for a, b in zip(act_p[::2][:5], act_c[:5])]
ext({'name': 'x10_haddock', 'w': 950, 'h': 560, 'models': [{'pdb': pPcS, 'mode': 'color', 'color': '#c9d6ee'}, {'pdb': pCf, 'mode': 'color', 'color': '#f6dcc0'},
     {'pdb': pPcS, 'mode': 'sphere', 'color': RD, 'scale': 0.5, 'sel': {'resi': act_p}}, {'pdb': pPcS, 'mode': 'sphere', 'color': GR, 'scale': 0.45, 'sel': {'resi': pas_p}},
     {'pdb': pCf, 'mode': 'sphere', 'color': RD, 'scale': 0.5, 'sel': {'resi': act_c}}, {'pdb': pCf, 'mode': 'sphere', 'color': GR, 'scale': 0.45, 'sel': {'resi': pas_c}}],
     'cyl': airs, 'labels': [L('activos: CSP alto y expuestos', get(PcS, act_p[0], 'CA'), RD, 50, 'l'), L('pasivos: vecinos en superficie', get(PcS, pas_p[-1], 'CA') if pas_p else get(PcS, 60, 'CA'), GR, 50, 'b'),
     L('AIRs: restricciones ambiguas (líneas moradas)', np.mean([np.array(c['a']) for c in airs], 0) + np.array([5, 0, 0]), PU, 50, 't'), L('citocromo f', get(Cf, 120, 'CA'), OR, 50, 'r')], 'zoom': 1.3})

# ======== proteasa del VIH-1 con amprenavir, 3NU3 ========
Pr = rd(f'{P}/3NU3.pdb', 'AB'); Am = [l for l in rd(f'{P}/3NU3.pdb', 'B', het=True) if l[17:20] == '478']
ca_ = np.array([xyz(l) for l in Pr]); c0 = ca_.mean(0); _, _, V = np.linalg.svd(ca_ - c0); Rr = np.array([V[1], -V[0], np.cross(V[1], -V[0])])
Pr = setc(Pr, [Rr @ (xyz(l) - c0) for l in Pr]); Am = setc(Am, [Rr @ (xyz(l) - c0) for l in Am])
# los colgajos (flaps) arriba: si quedan abajo se da la vuelta
if np.mean([xyz(l)[1] for l in Pr if 45 <= resi(l) <= 55]) < 0: Pr = setc(Pr, [xyz(l)*[1, -1, -1] for l in Pr]); Am = setc(Am, [xyz(l)*[1, -1, -1] for l in Am])
pPr, pAm = wpdb('pr.pdb', Pr), wpdb('amp.pdb', ['ATOM  ' + l[6:] for l in Am])
tAm = cKDTree([xyz(l) for l in Am]); hb = []
for l in Pr:
    if l[12:16].strip()[0] in 'NO':
        for j in tAm.query_ball_point(xyz(l), 3.3):
            if Am[j][12:16].strip()[0] in 'NO': hb.append((xyz(l), xyz(Am[j])))
print('VIH PR – amprenavir: puentes de H', len(hb))
ext({'name': 'x10_pr', 'w': 760, 'h': 600, 'models': [{'pdb': pPr, 'mode': 'chain', 'colors': ['#8fb0e6', '#9ed9e3'], 'op': 0.55}, {'pdb': pPr, 'mode': 'color', 'color': PU, 'sel': {'resi': list(range(45, 56))}},
     {'pdb': pAm, 'mode': 'stick', 'cs': 'greenCarbon', 'r': 0.42}, {'pdb': pPr, 'mode': 'stick', 'cs': 'whiteCarbon', 'r': 0.25, 'sel': {'resi': 25}}],
     'cyl': [{'a': list(a), 'b': list(b), 'r': 0.15, 'c': CY, 'dash': True} for a, b in hb],
     'labels': [L('amprenavir (verde): ΔH favorable', np.mean([xyz(l) for l in Am], 0), GR, 50, 'r'), L('puentes de H (azul claro)', hb[0][0], CY, 50, 'b'), L('colgajos (flaps) que se cierran sobre el inhibidor', get(Pr, 50, 'CA', 'A'), PU, 50, 't'),
                L('Asp25 catalíticos', get(Pr, 25, 'CG', 'A'), '#555555', 50, 'l')], 'zoom': 1.35})

# ======== p38 con SB203580 (1A9U): «epítopo STD» ========
K = rd(f'{P}/1A9U.pdb', 'A'); S = [l for l in rd(f'{P}/1A9U.pdb', 'A', het=True) if l[17:20] == 'SB2']
cS = np.mean([xyz(l) for l in S], 0); X = np.array([xyz(l) for l in K]); c0 = X.mean(0); v = cS - c0; v /= np.linalg.norm(v)
e2 = np.cross(v, [0, 0, 1.0]); e2 /= np.linalg.norm(e2); Rk = np.array([e2, np.cross(v, e2), v])  # ligando hacia el observador
K = setc(K, [Rk @ (xyz(l) - cS) for l in K]); S = setc(S, [Rk @ (xyz(l) - cS) for l in S])
tK = cKDTree([xyz(l) for l in K]); cont = np.array([len(tK.query_ball_point(xyz(l), 5.0)) for l in S]); stdv = cont/cont.max()
def gof(n): return 'piridina' if n[1] == 'B' else 'imidazol' if n[1] == 'C' else '4-fluorofenilo' if n[1] == 'D' else 'metilsulfinilfenilo'
G_ = [gof(l[12:16].strip()) for l in S]; grp = ['metilsulfinilfenilo', 'piridina', 'imidazol', '4-fluorofenilo']
gm = {g: float(np.mean([s for g2, s in zip(G_, stdv) if g2 == g])) for g in grp}; mx = max(gm.values()); gm = {g: v/mx for g, v in gm.items()}
print('epítopo STD por grupo', {k: round(v, 2) for k, v in gm.items()}); json.dump(gm, open(f'{O}/std_sb.json', 'w'))
def cstd(s): return RD if s > 0.75 else (OR if s > 0.45 else CY)
pK = wpdb('p38.pdb', K)
def gcen(g): return np.mean([xyz(l) for l, g2 in zip(S, G_) if g2 == g], 0)
ext({'name': 'x10_std', 'w': 760, 'h': 600, 'models': [{'pdb': pK, 'mode': 'color', 'color': '#cfcfcf', 'op': 0.75}],
     'spheres': [list(xyz(l)) + [0.75, cstd(gm[g])] for l, g in zip(S, G_)],
     'labels': [L(f'{g}: STD {gm[g]*100:.0f} %', gcen(g), cstd(gm[g]), 50, sd) for g, sd in zip(grp, ['t', 'l', 'b', 'r'])], 'zoom': 2.2})

# ======== estreptavidina–biotina (1STP): captura por afinidad en el chip ========
Sa = rd(f'{P}/1STP.pdb', 'A'); Bt = [l for l in rd(f'{P}/1STP.pdb', 'A', het=True) if l[17:20] == 'BTN']
pSa, pBt = wpdb('stp.pdb', Sa), wpdb('btn.pdb', ['ATOM  ' + l[6:] for l in Bt])
ext({'name': 'x10_strep', 'w': 620, 'h': 560, 'models': [{'pdb': pSa, 'mode': 'color', 'color': '#9fb8e0'}, {'pdb': pBt, 'mode': 'sphere', 'cs': 'greenCarbon', 'scale': 0.9}],
     'labels': [L('biotina (unida a la molécula que se quiere fijar)', np.mean([xyz(l) for l in Bt], 0), GR, 50, 'r'), L('estreptavidina (en el chip): barril β', get(Sa, 60, 'CA'), BL, 50, 'b')], 'zoom': 1.05})

json.dump(jobs, open(f'{O}/jobs_T10.json', 'w'), default=lambda o: o.item() if hasattr(o, 'item') else list(o)); print(len(jobs), 'escenas')
