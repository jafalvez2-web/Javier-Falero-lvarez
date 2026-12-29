# Escenas 3D del DLS (Tema 2), con los colores de las gráficas: azul = proteína bien / pequeña, rojo = desplegada, artefacto o grande.
# Ubiquitina real (1UBQ) para la nativa; las cadenas desplegadas son cadenas de Cα generadas al azar (idea, no medidas).
# uso: python jobs_T02dls.py OUTDIR PDBDIR  →  OUTDIR/jobs_T02dls.json ; luego node t6.js … y python extlabels.py OUTDIR
import sys, json, numpy as np
O, P = sys.argv[1], sys.argv[2]
BL, RD, GY = '#1f3b73', '#c62828', '#8a8a8a'
rng = np.random.default_rng(5); jobs = []
def ext(j): j['ext'] = True; jobs.append(j)
def L(t, p, c='#222222', s=50, side=None): d = {'t': t, 'p': list(map(float, p)), 'a': list(map(float, p)), 'c': c, 's': s}; d.update({'side': side} if side else {}); return d
def xyz(l): return np.array([float(l[30:38]), float(l[38:46]), float(l[46:54])])
def wpdb(fn, lines): open(fn, 'w').write(''.join(lines) + 'END\n'); return fn
def capdb(pts, name): return wpdb(f'{O}/{name}.pdb', ['ATOM  %5d  CA  GLY A%4d    %8.3f%8.3f%8.3f  1.00  0.00           C\n' % (i + 1, i + 1, *p) for i, p in enumerate(pts)])
def tube(pts, col, r=0.55): return [{'a': list(pts[i]), 'b': list(pts[i + 1]), 'r': r, 'c': col} for i in range(len(pts) - 1)]
def coil(n, start, step=3.8):
    pts = [np.array(start, float)]; d = rng.normal(size=3); d /= np.linalg.norm(d)
    while len(pts) < n:
        for _ in range(200):
            v = d + rng.normal(scale=0.9, size=3); v /= np.linalg.norm(v)
            if np.dot(v, d) < -0.1: continue
            q = pts[-1] + step*v
            if all(np.linalg.norm(q - p) > 4.2 for p in pts[:-2]): break
        pts.append(q); d = v
    return pts
def rg(p): p = np.array(p); return np.sqrt(((p - p.mean(0))**2).sum(1).mean())
def coilrg(n, target, tries=200):
    best = None
    for _ in range(tries):
        c = coil(n, np.zeros(3)); e = abs(rg(c) - target)
        if best is None or e < best[0]: best = (e, c)
    c = np.array(best[1]); return c - c.mean(0)

# ---------- 1. nativa (todas iguales) frente a desplegada (cada una distinta) ----------
U = [l for l in open(f'{P}/1UBQ.pdb') if l.startswith('ATOM')]; cu = np.mean([xyz(l) for l in U], 0)
mods, cyl, pts = [], [], []
for k in range(3):
    v = np.array([k*42.0 - 42, 26, 0]) - cu
    f = wpdb(f'{O}/ub{k}.pdb', [l[:30] + '%8.3f%8.3f%8.3f' % tuple(xyz(l) + v) + l[54:] for l in U]); mods.append({'pdb': f, 'mode': 'color', 'color': BL})
    pts += [xyz(l) + v for l in U[::20]]
D = []
for k, t in enumerate([15, 21, 28]):
    c = coilrg(76, t) + np.array([k*46.0 - 46, -30, 0]); D.append(c); cyl += tube(c, RD, 0.6); pts += list(c)
ext({'name': 'x2_natdesp', 'w': 1100, 'h': 760, 'models': [{'pdb': capdb(pts, 'c_nd'), 'mode': 'none'}] + mods, 'cyl': cyl,
     'labels': [L('nativa: todas las moléculas con la MISMA forma → mismo tamaño → pico estrecho, PDI bajo', np.array([0, 40, 0]), BL, 50, 't'),
                L('desplegada: cada cadena con una forma DISTINTA → tamaños variados y mayores → pico ancho, a la derecha', D[1][40], RD, 50, 'b')], 'zoom': 1.0})

# ---------- 2. la cubeta: muestra buena y los tres artefactos ----------
def proteins(n, avoid=None, r=1.3):
    out = []
    while len(out) < n:
        p = rng.uniform([-28, -20, -8], [28, 20, 8])
        if avoid is not None and np.linalg.norm(p - avoid[0]) < avoid[1]: continue
        out.append(list(p) + [r, BL])
    return out
box = {'c': [0, 0, 0], 'd': [64, 48, 20], 'col': '#9ad0f5', 'op': 0.12}
corners = [np.array([sx*32, sy*24, sz*10]) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
def cube(name, extra, labels):
    ext({'name': name, 'w': 620, 'h': 520, 'models': [{'pdb': capdb(corners, 'c_' + name), 'mode': 'none'}], 'boxes': [box], 'spheres': extra, 'labels': labels, 'zoom': 1.0})
pr = proteins(70)
cube('x2_buena', pr, [L('solo proteínas, todas parecidas', pr[5][:3], BL, 50, 't')])
dust = []
for c0 in [np.array([-14, 8, 0]), np.array([16, -10, 2])]:
    for _ in range(9): dust.append(list(c0 + rng.normal(scale=2.2, size=3)) + [rng.uniform(1.8, 3.2), '#7b2a1f'])
cube('x2_polvo', proteins(70) + dust, [L('motas de polvo: enormes e irregulares, cruzan el haz de vez en cuando', dust[3][:3], RD, 50, 't')])
bb = np.array([6, 2, 0]); cube('x2_burbuja', proteins(60, (bb, 15)) + [list(bb) + [12, '#e57373', 0.6]],
     [L('burbuja de aire: dispersa muchísima luz y se mueve de forma rara', bb + [0, 12, 0], RD, 50, 't')])
agg = []
for c0 in [np.array([-10, 6, 0]), np.array([14, -8, 0])]:
    q = [c0]
    while len(q) < 22:
        b = q[rng.integers(len(q))] + rng.normal(size=3)*1.0; b = q[0] + (b - q[0]); v = rng.normal(size=3); v /= np.linalg.norm(v); n = q[rng.integers(len(q))] + 2.5*v
        if all(np.linalg.norm(n - x) > 2.3 for x in q): q.append(n)
    agg += [list(x) + [1.3, RD] for x in q]
cube('x2_agreg', proteins(45) + agg, [L('agregados: muchas proteínas pegadas → grandes y lentos (y se van al fondo)', agg[0][:3], RD, 50, 't')])

# ---------- 3. pequeñas frente a grandes (autocorrelación) y mismo número de 5 y 50 nm ----------
sm = [list(p) + [1.0, BL] for p in rng.uniform([-30, -22, -8], [-4, 22, 8], size=(30, 3))]
bg = [list(p) + [6.0, RD] for p in [[12, 12, 0], [24, -6, 2], [10, -14, -2]]]
ext({'name': 'x2_pg', 'w': 760, 'h': 460, 'models': [{'pdb': capdb(corners, 'c_pg'), 'mode': 'none'}], 'spheres': sm + bg,
     'labels': [L('pequeñas: se mueven deprisa → la curva cae antes', sm[3][:3], BL, 50, 't'), L('grandes: se mueven despacio → la curva cae después', bg[0][:3], RD, 50, 't')], 'zoom': 1.0})
sm = [list(p) + [0.8, BL] for p in rng.uniform([-30, -18, -6], [30, 18, 6], size=(10, 3))]
bg = [list(p) + [8.0, RD, 0.85] for p in [[-22, 8, 0], [0, -8, 0], [22, 8, 0], [-10, 14, -3], [12, -14, 3], [30, -10, 0], [-30, -10, 0], [-4, 20, 0], [8, 6, 4], [-16, -16, 0]]]
ext({'name': 'x2_nvi', 'w': 900, 'h': 520, 'models': [{'pdb': capdb([np.array(b[:3]) for b in bg] + corners, 'c_nvi'), 'mode': 'none'}], 'spheres': bg + sm,
     'labels': [L('10 partículas de 5 nm (casi no se ven y casi no dispersan)', sm[2][:3], BL, 50, 'b'), L('10 partículas de 50 nm (dispersan un millón de veces más cada una)', bg[2][:3], RD, 50, 't')], 'zoom': 1.0})

# ---------- 4. una sola muestra con parte desplegada (mezcla) ----------
mods, cyl, pts = [], [], []
for k, (x, y) in enumerate([(-50, 18), (10, 30), (55, -14), (-20, -28)]):
    v = np.array([x, y, 0]) - cu; f = wpdb(f'{O}/um{k}.pdb', [l[:30] + '%8.3f%8.3f%8.3f' % tuple(xyz(l) + v) + l[54:] for l in U]); mods.append({'pdb': f, 'mode': 'color', 'color': BL}); pts += [xyz(l) + v for l in U[::20]]
for t, (x, y) in zip([18, 24, 21], [(-5, -2), (45, 30), (-60, -24)]):
    c = coilrg(76, t) + np.array([x, y, 0]); cyl += tube(c, RD, 0.6); pts += list(c)
ext({'name': 'x2_mezcla', 'w': 900, 'h': 560, 'models': [{'pdb': capdb(pts, 'c_mz'), 'mode': 'none'}] + mods, 'cyl': cyl, 'labels': [], 'zoom': 1.0})
json.dump(jobs, open(f'{O}/jobs_T02dls.json', 'w'), default=float); print(len(jobs), 'escenas')
