# Escenas 3D de los Temas 12–15 (ácidos nucleicos). Estructuras reales del PDB, orientadas aquí por componentes principales.
# uso: python jobs_NA.py PDBDIR OUTDIR  →  OUTDIR/jobs_na.json (+ PDB orientados)
import sys, json, numpy as np
P, O = sys.argv[1], sys.argv[2]
NA = ['DA', 'DT', 'DG', 'DC', 'A', 'U', 'G', 'C']
BB = ["P", "OP1", "OP2", "O1P", "O2P", "O5'", "C5'", "C4'", "O4'", "C3'", "O3'", "C2'", "C1'", "O2'"]
BASECOL = {'DA': '#e53935', 'A': '#e53935', 'DT': '#fbc02d', 'U': '#fbc02d', 'DG': '#43a047', 'G': '#43a047', 'DC': '#1e88e5', 'C': '#1e88e5'}
DNA, PROT, GR = '#f0a030', '#7e57c2', '#9e9e9e'
def xyz(l): return np.array([float(l[30:38]), float(l[38:46]), float(l[46:54])])
def rd(fn, chains=None, het=False, model1=True):
    out = []
    for l in open(f'{P}/{fn}.pdb'):
        if l.startswith('ENDMDL') and model1: break
        if (l.startswith('ATOM') or (het and l.startswith('HETATM'))) and (chains is None or l[21] in chains) and l[17:20].strip() != 'HOH' and l[76:78].strip() != 'H' and l[16] in ' A':
            out.append(l[:16] + ' ' + l[17:])
    return out
def biomt(fn):
    M = {}
    for l in open(f'{P}/{fn}.pdb'):
        if 'BIOMT' in l[:20]:
            f = l.split(); i, n = int(f[2][-1]), int(f[3]); M.setdefault(n, np.zeros((3, 4)))[i - 1] = list(map(float, f[4:8]))
    return [M[k] for k in sorted(M)]
def apply(lines, m, newch=None):
    return [l[:21] + (newch.get(l[21], l[21]) if newch else l[21]) + l[22:30] + '%8.3f%8.3f%8.3f' % tuple(m[:, :3] @ xyz(l) + m[:, 3]) + l[54:] for l in lines]
def setc(lines, X): return [l[:30] + '%8.3f%8.3f%8.3f' % tuple(x) + l[54:] for l, x in zip(lines, X)]
def orient(lines, ref=None, axis='x', flip=(1, 1, 1), extra=None):
    R = np.array([xyz(l) for l in (ref or lines)]); c = R.mean(0); _, _, V = np.linalg.svd(R - c)
    if axis == 'x': B = np.array([V[0], V[1], np.cross(V[0], V[1])])
    else: B = np.array([V[1], V[0], np.cross(V[1], V[0])])
    B = B*np.array(flip)[:, None]
    X = [(B @ (xyz(l) - c)) for l in lines]
    if extra is not None: X = [extra @ x for x in X]
    return setc(lines, X)
def Rz(d): t = np.radians(d); return np.array([[np.cos(t), -np.sin(t), 0], [np.sin(t), np.cos(t), 0], [0, 0, 1]])
def Rx(d): t = np.radians(d); return np.array([[1, 0, 0], [0, np.cos(t), -np.sin(t)], [0, np.sin(t), np.cos(t)]])
def Ry(d): t = np.radians(d); return np.array([[np.cos(t), 0, np.sin(t)], [0, 1, 0], [-np.sin(t), 0, np.cos(t)]])
def wpdb(name, lines): fn = f'{O}/{name}.pdb'; open(fn, 'w').write(''.join(lines) + 'END\n'); return fn
jobs = []
def job(name, lines, styles, w=800, h=640, zoom=None, cyl=None): 
    j = {'name': name, 'pdb': wpdb(name, lines), 'w': w, 'h': h, 'styles': styles}
    if zoom: j['zoom'] = zoom
    if cyl: j['cyl'] = cyl
    jobs.append(j)
def spheres_na(bbcol='#b0bec5', chains=None):
    st = [[{'atom': BB} | ({'chain': chains} if chains else {}), {'sphere': {'color': bbcol, 'scale': 1.0}}]]
    for r, c in BASECOL.items(): st.append([{'resn': r, 'not': {'atom': BB}} | ({'chain': chains} if chains else {}), {'sphere': {'color': c, 'scale': 1.0}}])
    return st
def sticks_na(chains=None, bbcol=DNA, r=0.25):
    st = [[{'atom': BB} | ({'chain': chains} if chains else {}), {'stick': {'color': bbcol, 'radius': r}}]]
    for k, c in BASECOL.items(): st.append([{'resn': k, 'not': {'atom': BB}} | ({'chain': chains} if chains else {}), {'stick': {'color': c, 'radius': r}}])
    return st
def cart_na(chains, col=DNA): return [[{'chain': chains}, {'cartoon': {'color': col, 'opacity': 1.0}}], [{'chain': chains, 'not': {'atom': BB}}, {'stick': {'color': col, 'radius': 0.2}}]]
# ===================== Tema 12 =====================
B = rd('1BNA')
def long_helix(L, units, n, twist, rise):
    # hélice larga e ideal a partir de una estructura real: el eje sale de superponer dos unidades seguidas (pares o dinucleótidos);
    # luego se copian las unidades con el giro y la subida ideales de esa forma
    BBn = ["P", "C1'", "C4'", "C3'", "O4'", "O3'", "C5'", "O5'"]
    def pts(u): return {(l[21] if len(u) else '', l[12:16].strip(), k): xyz(l) for k, uu in enumerate([sorted(u)]) for l in L if (l[21], int(l[22:26])) in u}
    def arr(u):
        D = {}
        for l in L:
            key = (l[21], int(l[22:26]))
            if key in u and l[12:16].strip() in BBn: D[(sorted(u).index(key), l[12:16].strip())] = xyz(l)
        return D
    d0, d1 = arr(units[0]), arr(units[1]); ks = sorted(set(d0) & set(d1)); P0 = np.array([d0[k] for k in ks]); P1 = np.array([d1[k] for k in ks])
    c0, c1 = P0.mean(0), P1.mean(0); H = (P0 - c0).T @ (P1 - c1); U, S_, Vt = np.linalg.svd(H); dd = np.sign(np.linalg.det(Vt.T @ U.T)); Rm = Vt.T @ np.diag([1, 1, dd]) @ U.T; t = c1 - Rm @ c0
    w, v = np.linalg.eig(Rm); u = np.real(v[:, np.argmin(abs(w - 1))]); u /= np.linalg.norm(u)
    th = np.degrees(np.arctan2(np.real((Rm - Rm.T)[[2, 0, 1], [1, 2, 0]]) @ u / 2, (np.trace(Rm) - 1)/2))
    if (t @ u) < 0: u, th = -u, -th
    p0 = np.linalg.lstsq(np.eye(3) - Rm, t - (t @ u)*u, rcond=None)[0]
    def rot(x, a):
        a = np.radians(a); x = x - p0; return p0 + x*np.cos(a) + np.cross(u, x)*np.sin(a) + u*(u @ x)*(1 - np.cos(a))
    out = []; nu = len(units)
    for k in range(n):
        j = k % nu; u_ = units[j]
        for l in L:
            if (l[21], int(l[22:26])) in u_:
                x = rot(xyz(l), np.sign(th)*abs(twist)*(k - j)) + u*rise*(k - j)
                out.append(l[:22] + '%4d' % (k + 1) + l[26:30] + '%8.3f%8.3f%8.3f' % tuple(x) + l[54:])
    print('  eje: giro medido %.1f°, subida medida %.2f Å' % (th, t @ u))
    return out
nb = 12; ub = [{('A', i), ('B', 25 - i)} for i in range(1, nb + 1)]
def ideal_B(L, n, seq):
    # ADN B regular: un solo par (el 6·19 de 1BNA) copiado con el giro y la subida de la mejor «hélice» que lleva cada par al siguiente
    BBn = ["P", "C1'", "C4'", "C3'", "O4'", "O3'", "C5'", "O5'"]
    def bp(i): return {(('A', i), nm): xyz(l) for l in L if l[21] == 'A' and int(l[22:26]) == i and (nm := l[12:16].strip()) in BBn} | {(('B', 25 - i), nm): xyz(l) for l in L if l[21] == 'B' and int(l[22:26]) == 25 - i and (nm := l[12:16].strip()) in BBn}
    P0, P1 = [], []
    for i in range(2, 11):
        a, b = bp(i), bp(i + 1)
        for (ch, nm) in a:
            k2 = ((ch[0], ch[1] + (1 if ch[0] == 'A' else -1)), nm)
            if k2 in b: P0.append(a[(ch, nm)]); P1.append(b[k2])
    P0, P1 = np.array(P0), np.array(P1); c0, c1 = P0.mean(0), P1.mean(0); H = (P0 - c0).T @ (P1 - c1); U, _, Vt = np.linalg.svd(H); d = np.sign(np.linalg.det(Vt.T @ U.T))
    Rm = Vt.T @ np.diag([1, 1, d]) @ U.T; t = c1 - Rm @ c0
    w, v = np.linalg.eig(Rm); u = np.real(v[:, np.argmin(abs(w - 1))]); u /= np.linalg.norm(u)
    th = np.degrees(np.arctan2(np.real((Rm - Rm.T)[[2, 0, 1], [1, 2, 0]]) @ u/2, (np.trace(Rm) - 1)/2))
    if t @ u < 0: u, th = -u, -th
    p0 = np.linalg.lstsq(np.eye(3) - Rm, t - (t @ u)*u, rcond=None)[0]; print('  ADN B: giro %.1f°, subida %.2f Å' % (th, t @ u))
    def rot(x, a):
        a = np.radians(a); x = x - p0; return p0 + x*np.cos(a) + np.cross(u, x)*np.sin(a) + u*(u @ x)*(1 - np.cos(a))
    tmpl = [l for l in L if (l[21] == 'A' and int(l[22:26]) == 6) or (l[21] == 'B' and int(l[22:26]) == 19)]
    comp = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G'}; out = []
    for k in range(n):
        for l in tmpl:
            x = rot(xyz(l), np.sign(th)*36.0*k) + u*3.38*k
            rn = 'D' + (seq[k] if l[21] == 'A' else comp[seq[k]]); ri = k + 1 if l[21] == 'A' else 2*n - k
            out.append(l[:17] + '%3s' % rn + l[20:22] + '%4d' % ri + l[26:30] + '%8.3f%8.3f%8.3f' % tuple(x) + l[54:])
    return out
BL = ideal_B(B, 30, 'CGCGAATTCGGATCCATGCAGTTACGCATG')
job('n_bdna', orient(BL, axis='x'), spheres_na(), w=1100, h=420, zoom=2.0)
# A, B, Z a la misma escala, en vertical: una sola escena con las tres hélices
Ra = rd('1RNA'); ua = [{('A', i), ('B', 15 - i)} for i in range(1, 15)]
A = orient(long_helix(Ra, ua[3:11], 28, 32.7, 2.56), axis='y'); Bv = orient(BL, axis='y')
z1 = rd('4OCB'); Ms = biomt('4OCB'); Z = apply(z1, Ms[0]) + apply(z1, Ms[1], {'A': 'B'})
zr = sorted({int(l[22:26]) for l in Z if l[21] == 'A'}); N = len(zr)
uz = [{('A', zr[i]), ('A', zr[i + 1]), ('B', zr[N - 1 - i]), ('B', zr[N - 2 - i])} for i in range(0, N - 1, 2)]
Z = orient(long_helix(Z, uz[1:5], 12, 60.0, 7.25), axis='y')
sh = lambda L, dx: setc(L, [xyz(l) + np.array([dx, 0, 0]) for l in L])
Ar = orient(rd('1RNA'), axis='y'); Br = orient(B, axis='y'); z1 = rd('4OCB'); Zr = orient(apply(z1, Ms[0]) + apply(z1, Ms[1], {'A': 'B'}), axis='y')
job('n_formas', sh(Ar, -30) + sh(Br, 0) + sh(Zr, 28), spheres_na(bbcol='#607d8b'), w=1000, h=640)
# pares de bases A·T y G·C (1BNA: G10·C15 y A6·T19? se eligen por número) con puentes de H
def pair(r1, c1, r2, c2):
    L = [l for l in B if (l[21] == c1 and int(l[22:26]) == r1) or (l[21] == c2 and int(l[22:26]) == r2)]
    return L
def hb(L, pairs):
    g = lambda r, n: xyz([l for l in L if int(l[22:26]) == r and l[12:16].strip() == n][0])
    return [(g(a, x), g(b, y)) for a, x, b, y in pairs]
AT = pair(6, 'A', 19, 'B'); GC = pair(4, 'A', 21, 'B')
for nm, L, hp in [('n_par_AT', AT, [(6, 'N6', 19, 'O4'), (6, 'N1', 19, 'N3')]), ('n_par_GC', GC, [(4, 'O6', 21, 'N4'), (4, 'N1', 21, 'N3'), (4, 'N2', 21, 'O2')])]:
    Lb = [l for l in L if l[12:16].strip() not in BB[:6]]
    X = np.array([xyz(l) for l in Lb]); c = X.mean(0); _, _, V = np.linalg.svd(X - c); Bm = np.array([V[0], V[1], np.cross(V[0], V[1])])
    c1 = np.mean([xyz(l) for l in Lb if l[12:16].strip() == "C1'"], 0)
    if (Bm @ (c1 - c))[1] > 0: Bm = np.diag([1, -1, -1]) @ Bm
    T = lambda p: Bm @ (p - c)
    Lo = setc(Lb, [T(xyz(l)) for l in Lb]); H = [(T(a), T(b)) for a, b in hb(L, hp)]
    job(nm, Lo, [[{'resn': r}, {'stick': {'radius': 0.24, 'colorscheme': {'prop': 'elem', 'map': {'C': c, 'N': '#3050f8', 'O': '#ff2020', 'P': '#ff8000'}}}}] for r, c in BASECOL.items()] + [[{'atom': ["C1'", "C2'", "C3'", "C4'", "O4'", "C5'", "O3'"]}, {'stick': {'radius': 0.24, 'colorscheme': {'prop': 'elem', 'map': {'C': '#9e9e9e', 'O': '#ff2020'}}}}]],
        w=700, h=420, cyl=[{'a': list(map(float, a)), 'b': list(map(float, b)), 'color': '#222222', 'r': 0.1} for a, b in H])
# doble hebra nativa y hebras separadas (desnaturalizada)
Bh = orient(B, axis='x'); sA = [l for l in Bh if l[21] == 'A']; sB = [l for l in Bh if l[21] == 'B']
job('n_nativo', Bh, cart_na(['A'], '#1565c0') + cart_na(['B'], '#c62828'), w=900, h=420)
sep = setc(sA, [xyz(l) + np.array([0, 14, 0]) for l in sA]) + setc(sB, [Rz(25) @ xyz(l) + np.array([0, -14, 0]) for l in sB])
job('n_desnat', sep, cart_na(['A'], '#1565c0') + cart_na(['B'], '#c62828'), w=900, h=520)
# cuádruplex de G (1KF1)
Q = orient(rd('1KF1', het=True), axis='y')
job('n_quad', Q, [[{}, {'cartoon': {'color': '#9e9e9e'}}], [{'resn': 'DG'}, {'stick': {'color': '#43a047', 'radius': 0.25}}], [{'resn': ['DT', 'DA']}, {'stick': {'color': '#bdbdbd', 'radius': 0.2}}], [{'resn': 'K'}, {'sphere': {'color': '#7e57c2', 'scale': 0.9}}]], w=600, h=600)
# ===================== Tema 13 =====================
T = rd('1EHZ', het=True); T = [l for l in T if l[17:20].strip() not in ('MG', 'MN')]
ARMS = [((1, 7), '#e53935', 'aceptor'), ((66, 76), '#e53935', ''), ((10, 25), '#1e88e5', 'D'), ((27, 43), '#fb8c00', 'anticodón'), ((44, 48), '#8e24aa', 'variable'), ((49, 65), '#43a047', 'TΨC'), ((8, 9), '#9e9e9e', ''), ((26, 26), '#9e9e9e', '')]
st = []
for (a, b), c, _ in ARMS: st += [[{'resi': f'{a}-{b}'}, {'cartoon': {'color': c, 'thickness': 0.6}}], [{'resi': f'{a}-{b}', 'not': {'atom': BB}}, {'stick': {'color': c, 'radius': 0.2}}]]
def cen(L, rs): return np.mean([xyz(l) for l in L if int(l[22:26]) in rs and l[12:16].strip() == 'P'], 0)
el, ac, aa = cen(T, [18, 19, 55, 56]), cen(T, [34, 35, 36]), cen(T, [1, 2, 71, 72, 73])
ey = el - ac; ey /= np.linalg.norm(ey); ex = aa - el; ex -= (ex @ ey)*ey; ex /= np.linalg.norm(ex)
Bm = np.array([ex, ey, np.cross(ex, ey)]); c0 = np.mean([xyz(l) for l in T], 0)
job('n_trna', setc(T, [Bm @ (xyz(l) - c0) for l in T]), st, w=700, h=700)
R = orient(rd('1RNA'), axis='x'); job('n_arna', R, spheres_na(), w=1000, h=520)
# ===================== Tema 14 =====================
def prot_dna(fn, pch, dch, cols, extra=None, extra2=False, axis='x', het=False, ref=None, w=900, h=640, ions=None, sticks=None, flip=(1, 1, 1), zoom=None, dcol=DNA, dsph=False):
    L = rd(fn, pch + dch, het=het); refL = [l for l in L if l[21] in (ref or dch)]
    L = orient(L, ref=refL, axis=axis, extra=extra, flip=flip)
    if extra2: L = setc(L, [Ry(-35) @ xyz(l) for l in L])
    st = [[{'chain': list(dch)}, {'cartoon': {'color': dcol}}], [{'chain': list(dch), 'not': {'atom': BB}}, {'stick': {'color': dcol, 'radius': 0.2}}]]
    if dsph: st = [[{'chain': list(dch)}, {'sphere': {'color': dcol, 'scale': 1.0}}]]
    st.append([{'chain': list(pch)}, {'cartoon': {'color': '#cfcfcf', 'thickness': 0.5}}])
    for sel, c in cols: st.append([{'chain': list(pch)} | sel, {'cartoon': {'color': c, 'thickness': 0.5}}])
    if sticks: st += sticks
    if ions: st.append([{'resn': ions}, {'sphere': {'color': '#757575', 'scale': 0.9}}])
    job(fn if extra is None else fn, L, st, w=w, h=h, zoom=zoom)
# 434 represor: hélice 2 azul, hélice 3 (reconocimiento) roja; Gln28/Gln29 en barras
prot_dna('2OR1', 'LR', 'AB', [({'resi': '17-23'}, '#1e88e5'), ({'resi': '28-36'}, '#e53935')], extra=Rx(90), sticks=[[{'chain': ['L', 'R'], 'resi': [28, 29], 'resn': 'GLN', 'not': {'atom': ['N', 'C', 'O']}}, {'stick': {'color': '#b71c1c', 'radius': 0.35}}]], extra2=True)
# Zif268: tres dedos; Zn en esfera; Cys/His en barras
prot_dna('1AAY', 'A', 'BC', [({'resi': '103-131'}, '#1e88e5'), ({'resi': '132-159'}, '#e53935'), ({'resi': '160-190'}, '#43a047')], het=True, ions='ZN',
         sticks=[[{'resn': ['CYS', 'HIS'], 'chain': 'A', 'not': {'atom': ['N', 'C', 'O']}}, {'stick': {'color': '#5d4037', 'radius': 0.25}}]], extra=Rx(90))
prot_dna('1APL', 'CD', 'AB', [({'resi': '172-190'}, '#e53935'), ({'resi': '137-152'}, '#43a047'), ({'resi': '158-170'}, '#1e88e5')], extra=Rx(90))
prot_dna('1YSA', 'CD', 'AB', [({'resi': '226-248'}, '#1e88e5'), ({'resi': '249-281'}, '#8e24aa')], axis='y', ref='CD', extra=Rz(0))
m = biomt('1AN2'); L = rd('1AN2', 'AB'); L2 = L + apply(L, m[1], {'A': 'C', 'B': 'D'}) if len(m) > 1 else L
open(f'{P}/1AN2d.pdb', 'w').write(''.join(L2) + 'END\n')
prot_dna('1AN2d', 'AC', 'BD', [({'resi': '22-47'}, '#1e88e5'), ({'resi': '48-61'}, '#fdd835'), ({'resi': '62-80'}, '#e53935'), ({'resi': '81-110'}, '#8e24aa')], axis='y', ref='AC')
prot_dna('1YTB', 'A', 'CD', [({'chain': 'A'}, '#2e7d32')], extra=Rx(-90))
prot_dna('1GLU', 'AB', 'CD', [({'resi': '457-469'}, '#e53935')], het=True, ions='ZN', extra=Rx(90))
prot_dna('1D66', 'AB', 'DE', [({'resi': '8-40'}, '#1e88e5'), ({'resi': '41-49'}, '#9e9e9e'), ({'resi': '50-65'}, '#e53935')], het=True, ions='CD', extra=Rx(90))
prot_dna('1KX5', 'ABCDEFGH', 'IJ', [({'chain': ['A', 'E']}, '#1e88e5'), ({'chain': ['B', 'F']}, '#43a047'), ({'chain': ['C', 'G']}, '#fdd835'), ({'chain': ['D', 'H']}, '#e53935')], ref='IJ', extra=None, axis='x')
# ===================== Tema 15 =====================
def rbp(fn, pch, rch, cols, extra=None, het=False, ions=None, sticks=None, w=800, h=640):
    L = rd(fn, pch + rch, het=het); L = orient(L, ref=[l for l in L if l[21] in pch], axis='x', extra=extra)
    st = [[{'chain': list(rch)}, {'cartoon': {'color': '#00897b'}}], [{'chain': list(rch), 'not': {'atom': BB}}, {'stick': {'color': '#00897b', 'radius': 0.2}}],
          [{'chain': list(pch)}, {'cartoon': {'colorfunc': None}}]]
    st[-1] = [{'chain': list(pch)}, {'cartoon': {'color': '#cfcfcf', 'thickness': 0.5}}]
    for sel, c in cols: st.append([sel | {'chain': list(pch)}, {'cartoon': {'color': c, 'thickness': 0.5}}])
    if sticks: st += sticks
    if ions: st.append([{'resn': ions}, {'sphere': {'color': '#757575', 'scale': 0.9}}])
    job(fn, L, st, w=w, h=h)
SS = lambda h, s: [({'ss': 'h'}, h), ({'ss': 's'}, s)]
rbp('1URN', 'A', 'P', SS('#e53935', '#1e88e5'), extra=Rx(-60))
rbp('1EC6', 'A', 'C', SS('#e53935', '#1e88e5'), extra=Rx(-60))
rbp('1DI2', 'A', 'CD', SS('#e53935', '#1e88e5'), extra=Rx(90))
rbp('1UN6', 'B', 'EF', SS('#e53935', '#1e88e5'), het=True, ions='ZN', extra=Rx(90))
json.dump(jobs, open(f'{O}/jobs_na.json', 'w'))
print(len(jobs), 'escenas')
