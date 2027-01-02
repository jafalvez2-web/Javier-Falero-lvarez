# segunda parte de figs_NA.py (se ejecuta desde allí): Temas 13–15
# ---------------------------------------------------------------- T13 · elementos de estructura secundaria
def strand(ax, xs, ys, col, lw=2.2): ax.plot(xs, ys, color=col, lw=lw, solid_capstyle='round')
def rungs(ax, x0, x1, y0, y1, n, col='#9e9e9e'):
    for k in range(n):
        f = (k + 0.5)/n; ax.plot([x0[0] + (x0[1] - x0[0])*f, x1[0] + (x1[1] - x1[0])*f], [y0[0] + (y0[1] - y0[0])*f, y1[0] + (y1[1] - y1[0])*f], color=col, lw=1.2)
def loop(ax, cx, cy, r, a0, a1, col, lw=2.2):
    t = np.linspace(a0, a1, 80); ax.plot(cx + r*np.cos(t), cy + r*np.sin(t), color=col, lw=lw)
fig = plt.figure(figsize=(7.4, 2.5)); ax = fig.add_axes([0, 0.18, 1, 0.82]); ax.set_xlim(0, 15); ax.set_ylim(-0.6, 3.4); ax.axis('off'); ax.set_aspect('equal')
K = '#546e7a'
# 1 hélice
strand(ax, [0.3, 0.3], [0, 2.6], '#1565c0'); strand(ax, [1.1, 1.1], [0, 2.6], '#1565c0'); rungs(ax, [0.3, 0.3], [1.1, 1.1], [0, 2.6], [0, 2.6], 7)
# 2 horquilla
strand(ax, [2.4, 2.4], [0, 1.8], K); strand(ax, [3.2, 3.2], [0, 1.8], K); rungs(ax, [2.4, 2.4], [3.2, 3.2], [0, 1.8], [0, 1.8], 5); loop(ax, 2.8, 2.25, 0.55, np.pi + 0.75, -0.75 + 2*np.pi - 2*np.pi, '#e53935')
t = np.linspace(-0.6, np.pi + 0.6, 80); ax.plot(2.8 + 0.58*np.cos(t), 2.25 + 0.58*np.sin(t), color='#e53935', lw=2.2)
# 3 protuberancia
strand(ax, [4.6, 4.6], [0, 2.6], K); ax.plot([5.4, 5.4], [0, 0.9], color=K, lw=2.2); ax.plot([5.4, 5.4], [1.7, 2.6], color=K, lw=2.2)
t = np.linspace(-np.pi/2, np.pi/2, 60); ax.plot(5.4 + 0.5*np.cos(t), 1.3 + 0.4*np.sin(t), color='#fb8c00', lw=2.2)
rungs(ax, [4.6, 4.6], [5.4, 5.4], [0, 0.9], [0, 0.9], 3); rungs(ax, [4.6, 4.6], [5.4, 5.4], [1.7, 2.6], [1.7, 2.6], 3)
# 4 lazo interno
ax.plot([6.9, 6.9], [0, 0.9], color=K, lw=2.2); ax.plot([6.9, 6.9], [1.7, 2.6], color=K, lw=2.2); ax.plot([7.7, 7.7], [0, 0.9], color=K, lw=2.2); ax.plot([7.7, 7.7], [1.7, 2.6], color=K, lw=2.2)
ax.plot(6.9 - 0.4*np.cos(t), 1.3 + 0.4*np.sin(t), color='#8e24aa', lw=2.2); ax.plot(7.7 + 0.4*np.cos(t), 1.3 + 0.4*np.sin(t), color='#8e24aa', lw=2.2)
rungs(ax, [6.9, 6.9], [7.7, 7.7], [0, 0.9], [0, 0.9], 3); rungs(ax, [6.9, 6.9], [7.7, 7.7], [1.7, 2.6], [1.7, 2.6], 3)
# 5 cruce de 4 vías
c = np.array([10.0, 1.3])
for ang in [np.pi/4, 3*np.pi/4, 5*np.pi/4, 7*np.pi/4]:
    d = np.array([np.cos(ang), np.sin(ang)]); n = np.array([-d[1], d[0]])*0.3
    p0, p1 = c + d*0.45, c + d*1.5
    ax.plot([p0[0] + n[0], p1[0] + n[0]], [p0[1] + n[1], p1[1] + n[1]], color='#2e7d32', lw=2.2); ax.plot([p0[0] - n[0], p1[0] - n[0]], [p0[1] - n[1], p1[1] - n[1]], color='#2e7d32', lw=2.2)
    for f in np.linspace(0.15, 0.85, 3): q = p0 + (p1 - p0)*f; ax.plot([q[0] - n[0], q[0] + n[0]], [q[1] - n[1], q[1] + n[1]], color='#9e9e9e', lw=1.2)
# 6 cadena sencilla
xx = np.linspace(12.3, 14.7, 100); ax.plot(xx, 1.3 + 0.35*np.sin((xx - 12.3)*4), color='#6d4c41', lw=2.2)
for x, t1, c_ in [(0.7, 'hélice', '#1565c0'), (2.8, 'horquilla\n(tallo + lazo)', '#e53935'), (5.0, 'protuberancia\n(en una hebra)', '#fb8c00'), (7.3, 'lazo interno\n(en las dos)', '#8e24aa'), (10.0, 'cruce de\n4 vías', '#2e7d32'), (13.5, 'cadena\nsencilla', '#6d4c41')]:
    ax.text(x, -0.25, t1, ha='center', va='top', fontsize=9, color=c_, fontweight='bold', linespacing=1.05)
save(fig, f'{OUT}/n13_elementos.jpg')
# ---------------------------------------------------------------- T13 · ARNt: hoja de trébol + 3D
AC, DC, ANC, VC, TC = '#e53935', '#1e88e5', '#fb8c00', '#8e24aa', '#43a047'
fig = plt.figure(figsize=(7.4, 3.9)); ax = fig.add_axes([0.0, 0.05, 0.5, 0.93]); ax.set_xlim(-4.2, 4.2); ax.set_ylim(-5.0, 4.4); ax.axis('off'); ax.set_aspect('equal')
def stem(x0, y0, dx, dy, n, col, w=0.45):
    d = np.array([dx, dy]); d = d/np.linalg.norm(d); nn = np.array([-d[1], d[0]])*w/2; L = n*0.42; a0 = np.array([x0, y0]); a1 = a0 + d*L
    for sg in (1, -1): ax.plot([a0[0] + sg*nn[0], a1[0] + sg*nn[0]], [a0[1] + sg*nn[1], a1[1] + sg*nn[1]], color=col, lw=2.4)
    for k in range(n): q = a0 + d*(k + 0.5)*0.42; ax.plot([q[0] - nn[0], q[0] + nn[0]], [q[1] - nn[1], q[1] + nn[1]], color='#9e9e9e', lw=1.1)
    return a1, d
def lp(end, d, r, col): c_ = end + d*r; ax.add_patch(Circle(c_, r, fill=False, ec=col, lw=2.4)); return c_
e, d = stem(0, 1.1, 0, 1, 7, AC); ax.plot([0.22, 0.22, 0.6], [e[1], e[1] + 0.9, e[1] + 1.3], color=AC, lw=2.4); ax.text(0.7, e[1] + 1.3, 'CCA-3′\n(se une el\naminoácido)', fontsize=7.5, color=AC, va='center')
ax.text(-0.45, e[1] + 0.2, '5′', fontsize=8, color=AC, ha='right')
e, d = stem(-0.5, 0.4, -1, 0, 4, DC); lp(e, d, 0.75, DC)
e, d = stem(0, -0.4, 0, -1, 5, ANC); c_ = lp(e, d, 0.8, ANC); ax.text(c_[0], c_[1] - 1.05, 'anticodón', ha='center', fontsize=8, color=ANC, fontweight='bold', va='top')
e, d = stem(0.5, 0.4, 1, 0, 5, TC); lp(e, d, 0.75, TC)
t = np.linspace(-np.pi/2, 0.6, 40); ax.plot(0.85 + 0.55*np.cos(t), -0.45 + 0.45*np.sin(t), color=VC, lw=2.4)
ax.add_patch(Rectangle((-0.5, -0.4), 1.0, 0.8, fill=False, ec='#bdbdbd', lw=1))
for x, y, t1, c_ in [(-1.4, 3.2, 'brazo\naceptor', AC), (-3.0, 1.55, 'brazo D', DC), (3.1, 1.55, 'brazo TΨC', TC), (1.5, -1.25, 'lazo\nvariable', VC), (-1.6, -2.0, 'brazo del\nanticodón', ANC)]:
    ax.text(x, y, t1, ha='center', fontsize=8.5, color=c_, fontweight='bold', va='center', linespacing=1.0)
ax.text(0, -4.9, 'hoja de trébol (estructura secundaria)', ha='center', fontsize=8.5, color='#444')
a2 = panel(fig, [0.52, 0.12, 0.46, 0.84], im('n_trna')); fig.text(0.75, 0.08, 'forma de L en 3D (ARNt$^{Phe}$ de levadura, PDB 1EHZ):\nel brazo D y el TΨC se juntan en el codo', ha='center', va='top', fontsize=8.5, color='#444')
save(fig, f'{OUT}/n13_trna.jpg')
# ---------------------------------------------------------------- T13 · covariación
seqs = [('secuencia 1', ['CUCUC', 'GAGAG', 'CUUUC', 'CUCUC']), ('secuencia 2', ['CAUUC', 'GAAAG', 'CUUUC', 'CUCUC']), ('secuencia 3', ['CUGUC', 'GACAG', 'CUGUC', 'CUCUC']), ('secuencia 4', ['CUCUC', 'GAUAC', 'GUAUC', 'CUCUC'])]
pairok = lambda a, b: all((x + y) in ('GC', 'CG', 'AU', 'UA', 'GU', 'UG') for x, y in zip(a, b[::-1]))
fig = plt.figure(figsize=(7.4, 2.9)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 20); ax.set_ylim(0, 8.2); ax.axis('off')
X = [4.2, 8.0, 11.8, 15.6]; cols = ['#757575', '#1565c0', '#2e7d32', '#757575']
for j, x in enumerate(X): ax.text(x + 0.9, 7.6, ['tramo 1', 'tramo 2', 'tramo 3', 'tramo 4'][j], ha='center', fontsize=8.5, color='#444', fontweight='bold')
for i, (n, sq) in enumerate(seqs):
    y = 6.6 - i*1.1; ax.text(0.2, y, n, fontsize=9, va='center', color='#444')
    for j, (x, r) in enumerate(zip(X, sq)):
        ok = pairok(sq[1], r) if j != 1 else None
        c_ = '#1565c0' if j == 1 else ('#2e7d32' if j == 2 else '#9e9e9e')
        for k, ch in enumerate(r): ax.text(x + k*0.42, y, ch, fontsize=10.5, family='DejaVu Sans Mono', va='center', color=c_, fontweight='bold' if j in (1, 2) else 'normal')
        if j != 1: ax.text(x + 0.9, y - 0.5, '✓' if ok else '✗', ha='center', fontsize=8, color='#2e7d32' if ok else '#c62828')
ax.text(10, 1.3, 'El tramo 2 (azul) cambia de una especie a otra, y el tramo 3 (verde) cambia a la vez, de forma que siempre puede aparearse con él\n(en la secuencia 1 con un par G·U). El tramo 1 y el tramo 4 no siguen esos cambios: no son su pareja.', ha='center', fontsize=8.2, color='#444', va='center')
ax.text(18.9, 6.6, 'pareja del\ntramo 2:', fontsize=8, color='#444', ha='center', va='center'); ax.text(18.9, 4.4, 'tramo 3', fontsize=10, color='#2e7d32', ha='center', fontweight='bold')
save(fig, f'{OUT}/n13_covariacion.jpg')
# ---------------------------------------------------------------- T13 · sondas: horquilla, RNasas y DMS
HP = 'GCAGCUGAACGUGCUGC'; pairs = {1: 17, 2: 16, 3: 15, 4: 14, 5: 13}; pairs.update({v: k for k, v in pairs.items()})
def hairpin(ax, x0, y0, marks):
    pos = {}
    for i in range(1, 6): pos[i] = (x0, y0 + (i - 1)*0.62); pos[18 - i] = (x0 + 1.0, y0 + (i - 1)*0.62)
    cc = np.array([x0 + 0.5, y0 + 4*0.62 + 1.15]); r = 1.15
    for k, i in enumerate(range(6, 13)):
        a = np.pi + 0.5 - (k + 1)*(np.pi + 1.0)/8; pos[i] = tuple(cc + r*np.array([np.cos(a), np.sin(a)]))
    for i in range(1, 17): ax.plot([pos[i][0], pos[i + 1][0]], [pos[i][1], pos[i + 1][1]], color='#cfd8dc', lw=1, zorder=1)
    for i in range(1, 6): ax.plot([pos[i][0] + 0.18, pos[18 - i][0] - 0.18], [pos[i][1], pos[i][1]], color='#9e9e9e', lw=1.2)
    for i, (x, y) in pos.items(): ax.add_patch(Circle((x, y), 0.2, fc='white', ec='#90a4ae', lw=0.8, zorder=2)); ax.text(x, y, HP[i - 1], ha='center', va='center', fontsize=8, zorder=3, fontweight='bold')
    ax.text(pos[1][0] - 0.45, pos[1][1] - 0.15, '5′*', fontsize=8, color='#c62828', ha='right'); ax.text(pos[17][0] + 0.35, pos[17][1] - 0.15, '3′', fontsize=8)
    for i, c_, mk, side in marks:
        x, y = pos[i]; dv = np.array([x, y]) - (cc if 6 <= i <= 12 else np.array([x0 + 0.5, y])); dv = dv/np.linalg.norm(dv); q = np.array([x, y]) + dv*0.42
        ax.plot(q[0], q[1], mk, color=c_, ms=6.5, zorder=4)
    return pos
fig = plt.figure(figsize=(7.4, 3.6)); ax = fig.add_axes([0.0, 0.08, 0.36, 0.9]); ax.set_xlim(-1.6, 3.1); ax.set_ylim(-0.8, 6.1); ax.axis('off'); ax.set_aspect('equal')
T1, S1, V1 = '#1e88e5', '#fb8c00', '#c62828'
mk = [(7, T1, 'v', 0), (11, T1, 'v', 0)] + [(i, S1, 'o', 0) for i in (6, 8, 9, 10, 12)] + [(i, V1, 's', 0) for i in (2, 3, 4, 14, 15, 16)]
hairpin(ax, 0, 0, mk)
fig.text(0.18, 0.04, 'ARN marcado en el extremo 5′ (*)', ha='center', fontsize=8, color='#555')
# gel
g = fig.add_axes([0.42, 0.12, 0.38, 0.8]); g.set_xlim(-0.6, 4.6); g.set_ylim(0, 18); g.add_patch(Rectangle((-0.6, 0), 5.2, 18, color='#f5f5f5'))
def b(x, n, c_, a=1): g.add_patch(Rectangle((x - 0.32, n - 0.13), 0.64, 0.26, color=c_, alpha=a))
for n in range(1, 18): b(0, n, '#424242', 0.8)
for n in [1, 4, 7, 11, 13, 16]: b(1, n, '#424242', 0.8)
for n in [7, 11]: b(2, n, T1)
for n in [6, 7, 8, 9, 10, 11, 12]: b(3, n, S1, 0.9 if n not in (7, 11) else 0.9)
for n in [2, 3, 4, 14, 15, 16]: b(4, n, V1)
g.set_xticks(range(5)); g.set_xticklabels(['OH⁻\n(todas)', 'T1\ndesnat.\n(todas las G)', 'T1', 'S1', 'V1'], fontsize=7.5); g.tick_params(length=0)
g.set_yticks([1, 5, 10, 15]); g.set_yticklabels(['1', '5', '10', '15'], fontsize=7.5); g.set_ylabel('posición del corte (nt)', fontsize=8); [sp.set_visible(False) for sp in g.spines.values()]
g.text(0.5, -3.4, 'escaleras', ha='center', fontsize=7.5, color='#777', transform=g.transData); g.plot([-0.4, 1.4], [-2.9, -2.9], color='#bbb', lw=0.8, clip_on=False)
la = fig.add_axes([0.81, 0.12, 0.19, 0.8]); la.axis('off'); la.set_xlim(0, 1); la.set_ylim(0, 1)
for y, t1, c_, m in [(0.86, 'T1: G sin\naparear', T1, 'v'), (0.58, 'S1: cualquier\nbase sin aparear', S1, 'o'), (0.30, 'V1: bases\napareadas', V1, 's')]:
    la.plot(0.06, y, m, color=c_, ms=7); la.text(0.16, y, t1, fontsize=8, color=c_, fontweight='bold', va='center')
save(fig, f'{OUT}/n13_rnasas.jpg')
# DMS
fig = plt.figure(figsize=(7.4, 3.4)); ax = fig.add_axes([0.0, 0.1, 0.36, 0.88]); ax.set_xlim(-1.6, 3.4); ax.set_ylim(-1.6, 6.1); ax.axis('off'); ax.set_aspect('equal')
DM = '#8e24aa'; pos = hairpin(ax, 0, 0, [(i, DM, '*', 0) for i in (8, 9, 10)])
ax.annotate('', (1.0, -0.2), (2.6, -1.2), arrowprops=dict(arrowstyle='-', color='#2e7d32', lw=3)); ax.text(2.7, -1.0, 'cebador\nmarcado', fontsize=7.5, color='#2e7d32', ha='left', va='center')
fig.text(0.18, 0.03, '* = A o C metilada por el DMS (solo si está sin aparear)', ha='center', fontsize=7.5, color=DM)
g = fig.add_axes([0.45, 0.14, 0.22, 0.78]); g.set_xlim(-0.6, 1.6); g.set_ylim(0, 18); g.add_patch(Rectangle((-0.6, 0), 2.2, 18, color='#f5f5f5'))
def b2(x, n, c_, a=1): g.add_patch(Rectangle((x - 0.32, n - 0.13), 0.64, 0.26, color=c_, alpha=a))
b2(0, 17, '#424242'); b2(1, 17, '#424242', 0.6)
for n in (8, 9, 10): b2(1, 18 - (n + 1), DM)
g.set_xticks([0, 1]); g.set_xticklabels(['sin\nDMS', 'con\nDMS'], fontsize=8); g.tick_params(length=0); [sp.set_visible(False) for sp in g.spines.values()]
g.set_yticks([9, 8, 7, 17]); g.set_yticklabels(['para antes\nde A8', 'antes de A9', 'antes de C10', 'copia entera\n(17 nt)'], fontsize=7)
fig.text(0.70, 0.9, 'La transcriptasa inversa copia el ARN\ndesde el cebador (de 3′ a 5′) y se para\njusto antes de cada base metilada.', fontsize=8, color='#444', va='top')
fig.text(0.70, 0.55, 'Cada banda morada = una A o C\nsin aparear. Las del tallo (A3, C5…)\nno salen: están en pares W-C.', fontsize=8, color=DM, va='top', fontweight='bold')
fig.text(0.70, 0.25, 'En la versión moderna (MaP) la\ntranscriptasa no se para: mete una\nmutación, y se lee secuenciando.', fontsize=8, color='#444', va='top')
save(fig, f'{OUT}/n13_dms.jpg')
# ---------------------------------------------------------------- T14 · proteínas que unen ADN (3D)
CRp = crops([[f'{R}/2OR1.png'], [f'{R}/1APL.png'], [f'{R}/1AAY.png'], [f'{R}/1GLU.png'], [f'{R}/1D66.png'], [f'{R}/1YSA.png'], [f'{R}/1AN2d.png'], [f'{R}/1YTB.png'], [f'{R}/1KX5.png'],
             [f'{R}/1URN.png'], [f'{R}/1EC6.png'], [f'{R}/1DI2.png'], [f'{R}/1UN6.png'], [f'{R}/n_quad.png']])
def grid(items, fn, ncol=3, W=7.4, RH=2.55, leg=None):
    nrow = (len(items) + ncol - 1)//ncol; fig = plt.figure(figsize=(W, RH*nrow + (0.35 if leg else 0))); H = RH*nrow + (0.35 if leg else 0)
    for q, (k, title, lines) in enumerate(items):
        r, c_ = divmod(q, ncol); x0 = c_/ncol; y0 = 1 - (r + 1)*RH/H
        fig.text(x0 + 0.5/ncol, y0 + RH/H - 0.02, title, ha='center', va='top', fontsize=9.5, fontweight='bold')
        a = fig.add_axes([x0 + 0.01, y0 + 0.30*RH/H, 1/ncol - 0.02, 0.58*RH/H]); a.imshow(CRp[k]); a.axis('off')
        for j, ln in enumerate(lines):
            yy = y0 + (0.25 - 0.085*j)*RH/H
            if isinstance(ln[0], str): fig.text(x0 + 0.5/ncol, yy, ln[0], ha='center', va='top', fontsize=8, color=ln[1], fontweight='bold'); continue
            rr = fig.canvas.get_renderer(); ts = [fig.text(0, yy, t_, va='top', fontsize=8, color=c_, fontweight='bold') for t_, c_ in ln[0]]
            ws = [t_.get_window_extent(rr).width/fig.bbox.width for t_ in ts]; x = x0 + 0.5/ncol - (sum(ws) + 0.012*(len(ws) - 1))/2
            for t_, w_ in zip(ts, ws): t_.set_x(x); x += w_ + 0.012
    if leg: fig.text(0.5, 0.01, leg, ha='center', fontsize=8, color='#555')
    save(fig, fn)
OR = '#f0a030'
grid([('2OR1', 'Hélice-giro-hélice: represor 434', [('hélice de reconocimiento (3)', '#e53935'), ('hélice 2 (la coloca)', '#1e88e5'), ('Gln28 y Gln29 (barras)', '#b71c1c')]),
      ('1APL', 'Homeodominio (MATα2)', [('hélice de reconocimiento (3)', '#e53935'), ('hélices 1 y 2', '#43a047'), ('ADN', OR)]),
      ('1AAY', 'Dedos de zinc C2H2 (Zif268)', [([('dedo 1', '#1e88e5'), ('dedo 2', '#e53935'), ('dedo 3', '#43a047')],), ('Zn (esfera gris), Cys e His (barras)', '#5d4037'), ('ADN', OR)])],
     f'{OUT}/n14_hth_zn.jpg', leg='Todas son estructuras reales del PDB (2OR1, 1APL, 1AAY), con el ADN en naranja.')
grid([('1GLU', 'Dedos C4: receptor de glucocorticoides', [('hélice de reconocimiento', '#e53935'), ('dímero sobre un palíndromo', '#444')]),
      ('1D66', 'Zn₂Cys₆: GAL4', [('módulo de Zn (2 Zn, 6 Cys)', '#1e88e5'), ('hélice de dimerización', '#e53935')]),
      ('1YSA', 'Cremallera de leucina: GCN4', [('región básica (en el surco mayor)', '#1e88e5'), ('cremallera (dimeriza)', '#8e24aa')]),
      ('1AN2d', 'Hélice-lazo-hélice: Max', [('región básica', '#1e88e5'), ([('hélice 1', '#1e88e5'), ('lazo', '#c0a000'), ('hélice 2', '#e53935')],), ('cremallera', '#8e24aa')]),
      ('1YTB', 'TBP en la caja TATA', [('TBP (lámina en el surco menor)', '#2e7d32'), ('ADN doblado: ~110° entre los brazos', OR)]),
      ('1KX5', 'Nucleosoma (no específico)', [([('H3', '#1e88e5'), ('H4', '#43a047'), ('H2A', '#c0a000'), ('H2B', '#e53935')],), ('147 pb enrolladas', OR)])],
     f'{OUT}/n14_otros.jpg', leg='PDB 1GLU, 1D66, 1YSA, 1AN2, 1YTB y 1KX5. ADN en naranja.')
grid([('1URN', 'RRM (U1A)', [('β1-α1-β2-β3-α2-β4', '#444'), ('el ARN se apoya en la lámina β', '#00897b')]),
      ('1EC6', 'KH (Nova)', [('βααββα (tipo I)', '#444'), ('ARN en la hendidura GXXG', '#00897b')]),
      ('1DI2', 'dsRBD', [('αβββα', '#444'), ('ARN de doble hebra', '#00897b')]),
      ('1UN6', 'Dedos de zinc (TFIIIA con ARN 5S)', [('dedos C2H2 sobre el ARN', '#444'), ('ARN', '#00897b')])],
     f'{OUT}/n15_dominios.jpg', ncol=2, RH=2.6, leg='Hélices α en rojo, hebras β en azul, ARN en verde azulado. PDB 1URN, 1EC6, 1DI2 y 1UN6.')
# ---------------------------------------------------------------- T14 · EMSA y huella con DNasa I
fig = plt.figure(figsize=(7.4, 3.3))
g = fig.add_axes([0.06, 0.2, 0.36, 0.7]); g.set_xlim(-0.6, 3.6); g.set_ylim(0, 10); g.add_patch(Rectangle((-0.6, 0), 4.2, 10, color='#f5f5f5')); g.invert_yaxis()
def bb(x, y, c_, a=1, w=0.64): g.add_patch(Rectangle((x - w/2, y - 0.18), w, 0.36, color=c_, alpha=a))
LIB, CX = '#1565c0', '#c62828'
bb(0, 8.5, LIB); bb(1, 8.5, LIB, 0.6); bb(1, 4, CX, 0.5); bb(2, 8.5, LIB, 0.15); bb(2, 4, CX); bb(3, 8.5, LIB, 0.7); bb(3, 4, CX, 0.25)
g.set_xticks(range(4)); g.set_xticklabels(['ADN\nsolo', '+ poca\nproteína', '+ mucha\nproteína', '+ ADN\nfrío'], fontsize=7.5); g.tick_params(length=0); g.set_yticks([]); [sp.set_visible(False) for sp in g.spines.values()]
g.text(3.75, 4, 'complejo\n(lento)', color=CX, fontsize=8, fontweight='bold', va='center'); g.text(3.75, 8.5, 'ADN libre\n(rápido)', color=LIB, fontsize=8, fontweight='bold', va='center')
g.set_title('EMSA (retardo en gel)', fontsize=10, fontweight='bold', loc='left')
h = fig.add_axes([0.6, 0.2, 0.2, 0.7]); h.set_xlim(-0.6, 1.6); h.set_ylim(0, 20); h.add_patch(Rectangle((-0.6, 0), 2.2, 20, color='#f5f5f5')); h.invert_yaxis()
def hb_(x, y, a=0.8): h.add_patch(Rectangle((x - 0.32, y - 0.15), 0.64, 0.3, color='#424242', alpha=a))
for y in range(1, 20): hb_(0, y); hb_(1, y, 0.8 if not (8 <= y <= 13) else 0)
h.add_patch(Rectangle((0.6, 7.4), 0.8, 6.2, fill=False, ec='#2e7d32', lw=1.5, ls='--'))
h.set_xticks([0, 1]); h.set_xticklabels(['sin\nproteína', 'con\nproteína'], fontsize=7.5); h.tick_params(length=0); h.set_yticks([]); [sp.set_visible(False) for sp in h.spines.values()]
h.text(1.75, 10.5, 'huella:\nla proteína\ntapa esas\nposiciones', color='#2e7d32', fontsize=8, fontweight='bold', va='center')
h.set_title('Huella con DNasa I', fontsize=10, fontweight='bold', loc='left')
save(fig, f'{OUT}/n14_emsa.jpg')
print('parte 2 ok')
