# Figuras de los Temas 12–15 (ácidos nucleicos). Gráficas y esquemas dibujados aquí; las moléculas 3D salen de jobs_NA.py + render_na.js.
# uso: python figs_NA.py R3D OUTDIR
import sys, numpy as np
from casos_lib import *
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle, Polygon, FancyArrowPatch
R, OUT = sys.argv[1], sys.argv[2]
A_, T_, G_, C_ = '#e53935', '#fbc02d', '#43a047', '#1e88e5'
def im(k): return crop(f'{R}/{k}.png')
def panel(fig, rect, image, name=None, col='#222', fs=9):
    a = fig.add_axes(rect); a.imshow(np.asarray(image)); a.axis('off')
    if name: a.text(0.5, -0.02, name, transform=a.transAxes, ha='center', va='top', fontsize=fs, color=col, fontweight='bold', linespacing=1.05)
    return a
# ---------------------------------------------------------------- T12 · nucleótidos (RDKit)
from rdkit import Chem
from rdkit.Chem.Draw import rdMolDraw2D
from rdkit.Chem import AllChem
from PIL import Image
import io
def draw(smi, hl, w=520, h=420, notes=None):
    m = Chem.MolFromSmiles(smi); AllChem.Compute2DCoords(m)
    d = rdMolDraw2D.MolDraw2DCairo(w, h); o = d.drawOptions(); o.addStereoAnnotation = False; o.bondLineWidth = 2; o.fixedFontSize = 22; o.padding = 0.08; o.highlightRadius = 0.5
    hla, hc = [], {}
    for idx, col in hl.items(): hla.append(idx); hc[idx] = tuple(int(col[i:i + 2], 16)/255 for i in (1, 3, 5))
    if notes:
        for i, t in notes.items(): m.GetAtomWithIdx(i).SetProp('atomNote', t)
    d.DrawMolecule(m, highlightAtoms=hla, highlightAtomColors=hc, highlightBonds=[]); d.FinishDrawing()
    return Image.open(io.BytesIO(d.GetDrawingText())).convert('RGB'), m
def parts(m, pat):
    return set(a for t in m.GetSubstructMatches(Chem.MolFromSmarts(pat)) for a in t)
PH, SU, BA, OH2 = '#ffb74d', '#b0bec5', '#90caf9', '#ef5350'
def nuc(smi, ribo):
    m = Chem.MolFromSmiles(smi)
    ph = parts(m, 'P(=O)(O)O'); base = parts(m, '[NX3;H2]c1ncnc2c1ncn2') | parts(m, 'c1ncnc2c1ncn2')
    allat = set(range(m.GetNumAtoms())); su = allat - ph - base
    hl = {i: PH for i in ph}; hl.update({i: BA for i in base}); hl.update({i: SU for i in su})
    o2 = None
    if ribo:
        # el O del 2': O unido a un C del anillo que es vecino del C1' (el C unido a la base)
        for a in m.GetAtoms():
            if a.GetSymbol() == 'C' and a.IsInRing() and any(n.GetIdx() in base for n in a.GetNeighbors()):
                c1 = a
        for n in c1.GetNeighbors():
            if n.GetSymbol() == 'C' and n.IsInRing():
                for q in n.GetNeighbors():
                    if q.GetSymbol() == 'O' and not q.IsInRing(): o2 = q.GetIdx()
        hl[o2] = OH2
    img, _ = draw(smi, hl)
    return img
dAMP = 'Nc1ncnc2c1ncn2[C@H]1C[C@H](O)[C@@H](COP(=O)(O)O)O1'
AMP = 'Nc1ncnc2c1ncn2[C@@H]1O[C@H](COP(=O)(O)O)[C@@H](O)[C@H]1O'
fig = plt.figure(figsize=(7.4, 3.3))
panel(fig, [0.0, 0.18, 0.48, 0.78], nuc(dAMP, False), 'desoxiadenosina 5′-monofosfato (dAMP)\nen el ADN: en el 2′ hay un H', '#222')
panel(fig, [0.52, 0.18, 0.48, 0.78], nuc(AMP, True), 'adenosina 5′-monofosfato (AMP)\nen el ARN: en el 2′ hay un OH', '#c62828')
for x, t, c in [(0.18, 'fosfato', '#e65100'), (0.38, 'azúcar (pentosa)', '#546e7a'), (0.60, 'base', '#1565c0'), (0.80, '2′-OH (solo ARN)', '#c62828')]:
    fig.text(x, 0.02, '■ ' + t, color=c, fontsize=9, fontweight='bold', ha='center')
save(fig, f'{OUT}/n12_nucleotido.jpg')
# bases
bases = [('adenina (A)', 'Nc1ncnc2[nH]cnc12', A_), ('guanina (G)', 'Nc1nc2[nH]cnc2c(=O)[nH]1', G_), ('citosina (C)', 'Nc1cc[nH]c(=O)n1', C_), ('timina (T)\nsolo ADN', 'Cc1c[nH]c(=O)[nH]c1=O', T_), ('uracilo (U)\nsolo ARN', 'O=c1cc[nH]c(=O)[nH]1', T_)]
fig = plt.figure(figsize=(7.4, 2.2))
for i, (n, s, c) in enumerate(bases):
    img, _ = draw(s, {}, 300, 300)
    panel(fig, [0.005 + i*0.2, 0.25, 0.19, 0.62], img, n, c)
fig.text(0.2, 0.97, 'purinas (dos anillos)', ha='center', fontsize=9.5, fontweight='bold', color='#444'); fig.text(0.7, 0.97, 'pirimidinas (un anillo)', ha='center', fontsize=9.5, fontweight='bold', color='#444')
fig.add_artist(matplotlib.lines.Line2D([0.4, 0.4], [0.1, 0.95], color='#ccc', lw=0.8))
save(fig, f'{OUT}/n12_bases.jpg')
# ---------------------------------------------------------------- T12 · pares de bases
CR = crops([[f'{R}/n_par_AT.png', f'{R}/n_par_GC.png']])
fig = plt.figure(figsize=(7.4, 2.6))
for i, (k, n, c) in enumerate([('n_par_AT', 'A·T: 2 puentes de hidrógeno', A_), ('n_par_GC', 'G·C: 3 puentes de hidrógeno', G_)]):
    a = panel(fig, [0.02 + i*0.5, 0.2, 0.46, 0.62], CR[k], n, c, 9.5)
    a.text(0.5, 1.04, 'lado del surco mayor', transform=a.transAxes, ha='center', fontsize=8, color='#555')
    a.text(0.5, 0.02, 'lado del surco menor (azúcares)', transform=a.transAxes, ha='center', va='bottom', fontsize=8, color='#555')
fig.text(0.5, 0.0, 'Barras: C de cada base en su color, N azul, O rojo; azúcar en gris. Puntos negros: puentes de H. Pares reales del dodecámero de ADN B (PDB 1BNA).', ha='center', fontsize=7.5, color='#555')
save(fig, f'{OUT}/n12_pares.jpg')
# ---------------------------------------------------------------- T12 · ADN B y formas
imB = im('n_bdna'); fig = plt.figure(figsize=(7.4, 2.9)); a = panel(fig, [0.02, 0.16, 0.96, 0.66], imB)
a.set_xlim(0, imB.width); a.set_ylim(imB.height, 0)
for x, y, t, c, up in [(380, 200, 'surco mayor', '#6a1b9a', True), (930, 200, 'surco mayor', '#6a1b9a', False), (725, 230, 'surco menor', '#00838f', True), (1265, 240, 'surco menor', '#00838f', False)]:
    yy = -60 if up else imB.height + 60
    a.annotate(t, (x, y), xytext=(x, yy), ha='center', va='bottom' if up else 'top', fontsize=9.5, color=c, fontweight='bold', annotation_clip=False, arrowprops=dict(arrowstyle='->', color=c, lw=1.2))
leg = [('A', A_), ('T', T_), ('G', G_), ('C', C_), ('esqueleto azúcar-fosfato', '#90a4ae')]
for i, (t, c) in enumerate(leg): fig.text(0.16 + i*0.12 + (0.06 if i == 4 else 0), 0.0, '● ' + t, color=c, fontsize=9, fontweight='bold', ha='center')
save(fig, f'{OUT}/n12_bdna.jpg')
imF = im('n_formas'); g = np.asarray(imF.convert('L')) < 240; cols = g.sum(0) > 3
runs = []; inr = False
for x, v in enumerate(cols):
    if v and not inr: x0 = x; inr = True
    if not v and inr: runs.append((x0, x)); inr = False
if inr: runs.append((x0, len(cols)))
runs = sorted(runs, key=lambda r: r[1] - r[0])[-3:]; runs.sort(); cx = [(r0 + r1)/2/imF.width for r0, r1 in runs]
fig = plt.figure(figsize=(7.4, 3.8)); a = panel(fig, [0.1, 0.25, 0.8, 0.73], imF)
for x, t, c in zip(cx, ['Forma A\nARN de doble hebra\n(y ADN deshidratado)', 'Forma B\nADN en la célula', 'Forma Z\nlevógira (zigzag)'], ['#6a1b9a', '#1565c0', '#2e7d32']):
    fig.text(0.1 + 0.8*x, 0.22, t, ha='center', va='top', fontsize=9, color=c, fontweight='bold', linespacing=1.1)
save(fig, f'{OUT}/n12_formas.jpg')
# ---------------------------------------------------------------- T12 · desnaturalización (casos)
CR.update(crops([[f'{R}/n_nativo.png', f'{R}/n_desnat.png']]))
l = np.linspace(200, 300, 300)
spec = lambda h: 0.9*np.exp(-((l - 260)/22)**2/2)*h + 1.6*np.exp(-((l - 190)/12)**2/2)
def f1(ax):
    ax.plot(l, spec(1), color='#1565c0', lw=1.8); ax.plot(l, spec(1.37), color='#c62828', lw=1.8)
    ax.axvline(260, color='#ccc', lw=0.8, ls='--'); ax.set_xlim(210, 300); ax.set_ylim(0, 1.6); clean(ax, 'longitud de onda (nm)', 'absorbancia'); ax.set_yticks([])
    lab(ax, 260, 0.9, '#1565c0', 'nativo', dx=-30, dy=-22, ha='right'); lab(ax, 260, 1.233, '#c62828', 'desnaturalizado', dx=18, dy=6, ha='left')
    ax.text(262, 0.05, '260 nm', fontsize=7.5, color='#777')
T = np.linspace(60, 110, 300); mel = lambda Tm: 1 + 0.37/(1 + np.exp(-(T - Tm)/1.8))
def f2(ax):
    ax.plot(T, mel(86), color='#fb8c00', lw=1.8); ax.plot(T, mel(94), color='#6d4c41', lw=1.8)
    ax.axhline(1.185, color='#bbb', lw=0.8, ls='--'); ax.set_xlim(60, 110); ax.set_ylim(0.95, 1.45); clean(ax, 'temperatura (°C)', 'A₂₆₀ relativa')
    lab(ax, 86, 1.185, '#fb8c00', 'menos G·C\n(Tm más baja)', dx=-8, dy=14, ha='right'); lab(ax, 94, 1.185, '#6d4c41', 'más G·C\n(Tm más alta)', dx=8, dy=-14, ha='left')
    ax.text(61, 1.195, 'mitad\ndesnaturalizado', fontsize=7.5, color='#777', va='bottom')
def f3(ax):
    g = np.array([30, 35, 38, 40, 42, 45, 50, 52, 55, 60, 65, 70]); rng = np.random.default_rng(3); tm = 69.3 + 0.41*g + rng.normal(0, 0.9, g.size)
    x = np.linspace(0, 100, 50); ax.plot(69.3 + 0.41*x, x, color='#8d6e63', lw=1.5); ax.plot(tm, g, 'o', color='#8d6e63', ms=4)
    ax.set_xlim(60, 112); ax.set_ylim(0, 100); clean(ax, 'Tm (°C)', 'G + C (%)'); ax.text(62, 92, 'cada punto, un ADN\nde una especie distinta', fontsize=7.5, color='#8d6e63', va='top')
    ax.text(111, 3, 'NaCl 0,15 M +\ncitrato 0,015 M', fontsize=7, color='#777', ha='right')
cases = [dict(title='Hipercromicidad', draw=f1, ims=[('n_nativo', '#1565c0', 'nativo'), ('n_desnat', '#c62828', 'desnaturalizado')], cap='al separarse las hebras, la absorbancia\na 260 nm sube (~40 %)'),
         dict(title='Curva de fusión', draw=f2, ims=[('n_nativo', '#555', 'T < Tm'), ('n_desnat', '#555', 'T > Tm')], cap='Tm = temperatura a la que la mitad\ndel ADN está desnaturalizada')]
figure(cases, CR, f'{OUT}/n12_fusion_casos.jpg')
fig = plt.figure(figsize=(3.6, 2.6)); ax = fig.add_axes([0.2, 0.2, 0.75, 0.72]); f3(ax); ax.set_title('La Tm sube con el % de G + C', fontsize=10, fontweight='bold', loc='left', x=-0.2); save(fig, f'{OUT}/n12_tm_gc.jpg')
# ---------------------------------------------------------------- T12 · superenrollamiento
def duplex(ax, xs, ys, turns, a=0.06, lw=1.6, closed=True):
    X, Y = np.asarray(xs), np.asarray(ys); dx, dy = np.gradient(X), np.gradient(Y); n = np.hypot(dx, dy); nx, ny = -dy/n, dx/n
    s = np.linspace(0, 1, len(X)); ph = 2*np.pi*turns*s
    for k, c in [(0, '#c62828'), (np.pi, '#1565c0')]:
        off = a*np.cos(ph + k); ax.plot(X + nx*off, Y + ny*off, color=c, lw=lw, solid_capstyle='round')
def circ(ax, cx, cy, r, turns, bubble=False):
    t = np.linspace(0, 2*np.pi, 1400); X, Y = cx + r*np.cos(t), cy + r*np.sin(t)
    if not bubble: duplex(ax, X, Y, turns); return
    m = (t > 0.35*np.pi) & (t < 0.65*np.pi); ph = 2*np.pi*turns*np.linspace(0, 1, t.size)
    dx, dy = np.gradient(X), np.gradient(Y); n = np.hypot(dx, dy); nx, ny = -dy/n, dx/n
    for k, c, sg in [(0, '#c62828', 1), (np.pi, '#1565c0', -1)]:
        off = 0.06*np.cos(ph + k); off[m] = sg*0.06*(1 + 2.2*np.sin((t[m] - 0.35*np.pi)/(0.3*np.pi)*np.pi))
        ax.plot(X + nx*off, Y + ny*off, color=c, lw=1.6)
def plect(ax, cx, cy):
    t = np.linspace(0, 2*np.pi, 2400); X = cx + 1.0*np.cos(t); Y = cy + 0.55*np.sin(3*t)
    duplex(ax, X, Y, 25, a=0.05, lw=1.3)
fig = plt.figure(figsize=(7.4, 2.9)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 9); ax.set_ylim(-1.6, 1.5); ax.axis('off'); ax.set_aspect('equal')
circ(ax, 1.4, 0.15, 0.95, 25); circ(ax, 4.5, 0.15, 0.95, 23, bubble=True); plect(ax, 7.6, 0.15)
for x, t1, t2, c in [(1.4, 'relajado', 'Lk = 25 · Tw = 25 · Wr = 0', '#444'), (4.5, 'desenrollado (burbuja)', 'Lk = 23 · Tw = 23 · Wr = 0', '#444'), (7.6, 'superenrollado negativo', 'Lk = 23 · Tw ≈ 25 · Wr ≈ −2', '#444')]:
    ax.text(x, -1.12, t1, ha='center', fontsize=9.5, fontweight='bold', color=c); ax.text(x, -1.42, t2, ha='center', fontsize=8.5, color=c)
ax.annotate('', (3.35, 0.15), (2.55, 0.15), arrowprops=dict(arrowstyle='->', color='#777')); ax.text(2.95, 0.3, 'cortar,\ndesenrollar\n2 vueltas\ny cerrar', ha='center', fontsize=7, color='#777', va='bottom')
ax.annotate('', (6.45, 0.15), (5.65, 0.15), arrowprops=dict(arrowstyle='<->', color='#777')); ax.text(6.05, 0.3, 'sin cortar:\nTw ↔ Wr', ha='center', fontsize=7, color='#777', va='bottom')
save(fig, f'{OUT}/n12_super.jpg')
# gel de topoisómeros
fig = plt.figure(figsize=(5.6, 3.0)); ax = fig.add_axes([0.08, 0.14, 0.55, 0.78]); ax.set_xlim(-0.6, 2.6); ax.set_ylim(0, 1); ax.invert_yaxis()
ax.add_patch(Rectangle((-0.6, 0), 3.2, 1, color='#263238'))
def bandg(x, y, a=1): ax.add_patch(FancyBboxPatch((x - 0.3, y - 0.012), 0.6, 0.024, boxstyle='round,pad=0.004', fc=(1, 1, 1, a), ec='none'))
bandg(0, 0.86); bandg(0, 0.12, 0.35)
for k in range(12): bandg(1, 0.2 + k*0.055, 0.35 + 0.05*k)
bandg(1, 0.12, 0.6); bandg(2, 0.12); [bandg(2, 0.18 + k*0.05, 0.5 - 0.1*k) for k in range(3)]
ax.set_xticks([0, 1, 2]); ax.set_xticklabels(['sin\ntopoisomerasa', 'topo I\npoco tiempo', 'topo I\nmucho tiempo'], fontsize=8); ax.set_yticks([]); [s.set_visible(False) for s in ax.spines.values()]; ax.tick_params(length=0)
fa = fig.add_axes([0.63, 0.14, 0.37, 0.78]); fa.set_xlim(0, 4); fa.set_ylim(0, 1); fa.invert_yaxis(); fa.axis('off')
fa.text(0.15, 0.12, 'relajado (lento)', va='center', fontsize=8.5, color='#444', fontweight='bold'); fa.text(0.15, 0.5, 'topoisómeros: cada\nbanda, un Lk distinto', va='center', fontsize=8.5, color='#444', fontweight='bold'); fa.text(0.15, 0.86, 'superenrollado\n(compacto: rápido)', va='center', fontsize=8.5, color='#444', fontweight='bold')
ax.annotate('', (-0.55, 0.95), (-0.55, 0.03), arrowprops=dict(arrowstyle='->', color='white', lw=1)); ax.text(-0.5, 0.5, 'migración', rotation=-90, color='white', fontsize=7.5, va='center')
save(fig, f'{OUT}/n12_topo.jpg')
# ---------------------------------------------------------------- T13 · hidrólisis del ARN
fig = plt.figure(figsize=(7.4, 2.6)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 10); ax.set_ylim(0, 3.5); ax.axis('off')
def ribose(ax, x, y, oh2=True, col='#546e7a'):
    pts = np.array([[0, 0.55], [0.55, 0.15], [0.35, -0.45], [-0.35, -0.45], [-0.55, 0.15]]) + [x, y]
    ax.add_patch(Polygon(pts, closed=True, fill=False, ec=col, lw=1.8)); ax.text(x, y + 0.62, 'O', ha='center', fontsize=9, color=col)
    ax.plot([pts[1, 0], pts[1, 0] + 0.45], [pts[1, 1], pts[1, 1] + 0.25], color=col, lw=1.5); ax.text(pts[1, 0] + 0.5, pts[1, 1] + 0.27, 'base', fontsize=8, color='#1565c0')
    ax.text(pts[1, 0] - 0.05, pts[1, 1] - 0.28, "1′", fontsize=7, color='#888'); ax.text(pts[2, 0] + 0.05, pts[2, 1] - 0.05, "2′", fontsize=7, color='#888'); ax.text(pts[3, 0] - 0.28, pts[3, 1] - 0.05, "3′", fontsize=7, color='#888')
    return pts
p = ribose(ax, 1.6, 2.2)
ax.plot([p[2, 0], p[2, 0] + 0.1], [p[2, 1], p[2, 1] - 0.45], color='#c62828', lw=1.8); ax.text(p[2, 0] + 0.1, p[2, 1] - 0.75, '2′-O⁻', color='#c62828', fontsize=10, fontweight='bold', ha='center')
ax.plot([p[3, 0], p[3, 0] - 0.1], [p[3, 1], p[3, 1] - 0.45], color='#546e7a', lw=1.8); ax.text(p[3, 0] - 0.15, p[3, 1] - 0.72, "3′-O", color='#546e7a', fontsize=9, ha='center')
ax.text(1.35, 0.55, 'P', fontsize=14, fontweight='bold', color='#e65100', ha='center', va='center'); ax.add_patch(Circle((1.35, 0.55), 0.22, fill=False, ec='#e65100', lw=1.3))
ax.plot([1.2, 1.3], [1.05, 0.77], color='#546e7a', lw=1.5); ax.plot([1.57, 2.2], [0.5, 0.35], color='#546e7a', lw=1.5); ax.text(2.3, 0.3, "O-5′ del\nsiguiente nucleótido", fontsize=8, color='#546e7a', va='center')
ax.add_patch(FancyArrowPatch((p[2, 0] + 0.2, p[2, 1] - 0.9), (1.55, 0.72), connectionstyle='arc3,rad=-0.4', arrowstyle='-|>', mutation_scale=12, color='#c62828', lw=1.4))
ax.text(1.6, 3.2, 'ARN: el 2′-OH ataca al fósforo', fontsize=10, fontweight='bold', ha='center', color='#c62828')
ax.annotate('', (5.6, 1.6), (4.5, 1.6), arrowprops=dict(arrowstyle='->', color='#444', lw=1.5)); ax.text(5.05, 1.75, 'se rompe\nla cadena', ha='center', fontsize=8, color='#444', va='bottom')
p2 = ribose(ax, 6.7, 2.2); ax.plot([p2[2, 0] + 0.05, 6.9], [p2[2, 1], 1.05], color='#c62828', lw=1.6); ax.plot([p2[3, 0] - 0.05, 6.5], [p2[3, 1], 1.05], color='#546e7a', lw=1.6)
ax.text(6.7, 0.85, 'P', fontsize=14, fontweight='bold', color='#e65100', ha='center', va='center'); ax.add_patch(Circle((6.7, 0.85), 0.22, fill=False, ec='#e65100', lw=1.3))
ax.text(6.7, 0.35, '2′,3′-fosfato cíclico', fontsize=8.5, ha='center', color='#444'); ax.text(8.6, 1.1, 'HO-5′ del siguiente\nnucleótido (libre)', fontsize=8, color='#546e7a', ha='center')
ax.text(8.6, 2.9, 'ADN: en el 2′ hay un H,\nno hay quien ataque →\nmucho más estable', fontsize=8.5, ha='center', color='#1565c0', fontweight='bold')
save(fig, f'{OUT}/n13_hidrolisis.jpg')
print('parte 1 ok')
exec(open(__file__.replace('figs_NA.py', 'figs_NA2.py')).read())
