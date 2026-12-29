# Escenas «qué hay en la muestra» del Tema 2 (agregación, DLS, MALS, AUC): siempre proteínas reales en cartoon,
# azul = proteína bien / pequeña, rojo = agregado o problema (los colores se cambian para cuadrar con cada gráfica).
# Proteína modelo: ubiquitina (1UBQ); hemoglobina (4HHB); IgG (1IGT); enolasa de levadura (1ONE, dímero con Mg²⁺);
# SET/TAF-Iβ (2E50, dímero A-B); GFP (1EMA). Las posiciones, giros y agregados se generan al azar.
# uso: python jobs_T02c.py OUTDIR PDBDIR
import sys, json, numpy as np
from lib3d import Scene
O, P = sys.argv[1], sys.argv[2]; S = Scene(O, 21)
BL, RD = '#1f3b73', '#c62828'
A = lambda f, ch=None, mod=1, het=False: S.atoms(f'{P}/{f}', ch, mod, het)
ub, hb, igg, gfp = A('1UBQ.pdb', 'A'), A('4HHB.pdb', 'ABCD'), A('1IGT.pdb', 'ABCD'), A('1EMA.pdb', 'A')
eno = A('1ONE.pdb1', 'AB'); enoA = [l for l in eno if l[21] == 'A']; mg = [l for l in open(f'{P}/1ONE.pdb1') if l.startswith('HETATM') and l[17:20] == ' MG']
st = A('2E50.pdb', 'AB')
BOX = (-130, -80, -20, 130, 80, 20)
def frame(B=(150, 95)): return [np.array([sx*B[0], sy*B[1], 0]) for sx in (-1, 1) for sy in (-1, 1)]
def sample(name, n, col=BL, extra_mods=(), extra_sph=(), avoid=(), prot=ub, mind=34, box=BOX, B=(150, 95), cyl=()):
    pts = S.scatter(n, box, avoid, mind); S.job(name, S.copies(prot, pts, col) + list(extra_mods), frame(B), spheres=list(extra_sph), cyl=list(cyl), w=900, h=600)
# ---------- muestra buena, polvo, burbuja, agregados (DLS y UV) ----------
sample('s_buena', 16)
sample('s_polvo', 14, extra_sph=S.dust((-40, 15, 0), 75), avoid=[((-40, 15, 0), 75)])
sample('s_burbuja', 13, extra_sph=S.bubble((20, 0, 0), 55), avoid=[((20, 0, 0), 80)])
m1, p1 = S.aggregate(ub, 14, (-55, 20, 0), RD); m2, p2 = S.aggregate(ub, 11, (60, -25, 0), RD)
sample('s_agreg', 9, extra_mods=m1 + m2, avoid=[((-55, 20, 0), 75), ((60, -25, 0), 65)])
# ---------- pocas / bien / demasiadas / fluorescente (amplitud del DLS) ----------
sample('s_pocas', 2, col='#e53935', mind=80)
sample('s_bien_cy', 14, col='#1e9bd7')
sample('s_muchas', 60, col='#43a047', mind=21)
halo = []
pts = S.scatter(8, BOX, (), 60)
for p in pts: halo += [list(p) + [24, '#ffb74d', 0.18]]
S.job('s_fluor', S.copies(gfp, pts, '#f57c00'), frame(), spheres=halo, w=900, h=600)
# ---------- PDI: de monodispersa a muy polidispersa ----------
sample('s_pdi_mono', 14, col='#2e7d32')
d1 = S.aggregate(ub, 2, (40, 30, 0), '#7cb342')[0] + S.aggregate(ub, 2, (-60, -30, 0), '#7cb342')[0]
sample('s_pdi_casi', 11, col='#7cb342', extra_mods=d1, avoid=[((40, 30, 0), 45), ((-60, -30, 0), 45)])
mods = []; av = []
for c, n in [((-70, 25, 0), 3), ((10, -30, 0), 6), ((80, 30, 0), 2)]: mods += S.aggregate(ub, n, c, '#f9a825')[0]; av.append((c, 30 + 12*n))
sample('s_pdi_poli', 7, col='#f9a825', extra_mods=mods, avoid=av)
mods = []; av = []
for c, n in [((-60, 20, 0), 16), ((70, -20, 0), 5), ((40, 50, 0), 2)]: mods += S.aggregate(ub, n, c, '#ef6c00')[0]; av.append((c, 30 + 8*n))
sample('s_pdi_muy', 5, col='#ef6c00', extra_mods=mods, avoid=av)
# ---------- pequeñas frente a grandes (autocorrelación) ----------
mods = S.aggregate(ub, 16, (55, 25, 0), RD)[0] + S.aggregate(ub, 16, (75, -45, 0), RD)[0]
pts = S.scatter(12, (-130, -80, -20, -10, 80, 20), (), 34)
S.job('s_pg', S.copies(ub, pts, BL) + mods, frame(), w=900, h=600)
# ---------- número / volumen / intensidad: una hemoglobina (5 nm) frente a una partícula de 50 nm ----------
S.job('s_hb', [{'pdb': S.write(S.place(hb, (0, 0, 0))), 'mode': 'chain', 'colors': [BL, '#3f6fb5', BL, '#3f6fb5']}], frame((35, 35)), w=600, h=600)
q = []
while len(q) < 700:
    v = S.rng.normal(size=3); v *= S.rng.uniform(0, 1)**(1/3)*220/np.linalg.norm(v)
    if all(np.linalg.norm(v - x) > 26 for x in q[-400:]): q.append(v)
S.job('s_50nm', [], frame((260, 260)), spheres=[list(p) + [14, RD] for p in q], w=700, h=700)
S.job('s_hb_scale', [{'pdb': S.write(S.place(hb, (0, 0, 0))), 'mode': 'color', 'color': BL}], frame((260, 260)), w=700, h=700)
# ---------- mezcla (mitad desplegada) con el mismo estilo ----------
mods, cyl, pts = [], [], []
for (x, y) in [(-95, 40), (15, 55), (95, -30), (-35, -45)]: mods += S.copies(ub, [(x, y, 0)], BL)
for t, (x, y) in zip([18, 24, 21], [(-30, 10), (70, 45), (-105, -45)]): c = S.coil(76, (x, y, 0), t); cyl += S.tube(c, RD, 0.7)
S.job('s_mezcla', mods, frame(), cyl=cyl, w=900, h=600)
# ---------- UV del anticuerpo: control, 5 min y 15 min a 65 °C ----------
def igg_sample(name, col, aggs):
    mods, av = [], []
    for c, n in aggs: mods += S.aggregate(igg, n, c, col, step=52)[0]; av.append((c, 70 + 25*n))
    pts = S.scatter(5 if aggs else 7, (-300, -170, -40, 300, 170, 40), av, 120)
    S.job(name, S.copies(igg, pts, col) + mods, frame((330, 200)), w=900, h=600)
igg_sample('s_igg_ctrl', '#2e7d32', []); igg_sample('s_igg_5', '#1f5fbf', [((120, 40, 0), 3)]); igg_sample('s_igg_15', '#d62728', [((-110, 50, 0), 6), ((150, -60, 0), 4)])
# ---------- SEC-MALS: enolasa monómero (azul) y dímero (rojo) ----------
c0 = S.center(eno)
def eno_mods(col, shift=(0, 0, 0), chains='AB', withmg=False):
    L = [l for l in eno if l[21] in chains]; m = [{'pdb': S.write(S.place(L, shift, None, c0)), 'mode': 'chain' if isinstance(col, list) else 'color', 'color': col, 'colors': col}]
    if withmg: m.append({'pdb': S.write(S.place(mg, shift, None, c0)), 'mode': 'stick', 'color': '#2e7d32', 'r': 0.9})
    return m
S.job('s_eno_mono', eno_mods('#1f3fd1', chains='A'), frame((60, 60)), w=600, h=600)
S.job('s_eno_dim', eno_mods(['#d62728', '#ff8a80']), frame((60, 60)), w=600, h=600)
S.job('s_eno_mg', eno_mods(['#222222', '#777777'], withmg=True), frame((110, 60)), spheres=[list(S.xyz(l) - c0) + [2.4, '#2e7d32'] for l in mg], w=900, h=600)
S.job('s_eno_edta', eno_mods(['#222222', '#777777'], (-45, 0, 0)) + eno_mods('#555555', (55, 25, 0), 'A') + eno_mods('#555555', (60, -35, 0), 'B'), frame((110, 60)), w=900, h=600)
# ---------- AUC: monómero-dímero lento (dos picos) o rápido (uno ancho) ----------
S.job('s_auc_irr', eno_mods('#222222', (-70, 0, 0), 'A') + eno_mods(['#222222', '#666666'], (55, 0, 0)), frame((120, 60)), w=900, h=500)
arr = [{'a': [-25, 6, 0], 'b': [5, 6, 0], 'r': 1.6, 'c': '#d62728'}, {'a': [5, -6, 0], 'b': [-25, -6, 0], 'r': 1.6, 'c': '#d62728'}]
S.job('s_auc_rev', eno_mods('#d62728', (-70, 0, 0), 'A') + eno_mods(['#d62728', '#ff8a80'], (55, 0, 0)), frame((120, 60)), w=900, h=500)
# ---------- SET/TAF-Iβ: WT limpio, A205C con agregados ----------
cs = S.center(st)
def stp(name, col, aggs):
    mods, av = [], []
    for c, n in aggs: mods += S.aggregate(st, n, c, '#d62728', step=40)[0]; av.append((c, 55 + 22*n))
    pts = S.scatter(6, (-220, -120, -30, 220, 120, 30), av, 95); S.job(name, S.copies(st, pts, col) + mods, frame((240, 140)), w=900, h=600)
stp('s_set_wt', '#5e35b1', [])
pts = S.scatter(6, (-220, -120, -30, 220, 120, 30), [((100, 10, 0), 120)], 95); S.job('s_set_mut', S.copies(st, pts, '#5e35b1'), frame((240, 140)), spheres=S.bubble((100, 10, 0), 85), w=900, h=600)
# oligómero (hemoglobina, nº fijo de cadenas) frente a agregado de cadenas desplegadas
S.job('s_olig', [{'pdb': S.write(S.place(hb, (0, 0, 0))), 'mode': 'chain', 'colors': ['#1a8a3a', '#66bb6a', '#1a8a3a', '#66bb6a']}], frame((60, 60)), w=600, h=600)
cyl = []; allp = []
for k in range(7):
    c = S.coil(60, S.rng.normal(scale=9, size=3), 11); allp += list(c); cyl += S.tube(c, ['#c62828', '#e57373', '#b71c1c', '#ef5350', '#d32f2f', '#ff8a80', '#8e0000'][k], 0.8)
S.job('s_agg_coils', [], frame((60, 60)), cyl=cyl, w=600, h=600)
# solo partículas grandes (agregados), para la señal que parpadea lento
mods = []
for c in [(-80, 20, 0), (10, -30, 0), (95, 30, 0)]: mods += S.aggregate(ub, 14, c, RD)[0]
S.job('s_grandes', mods, frame(), w=900, h=600)
for j in S.jobs: j.pop('ext', None)
json.dump(S.jobs, open(f'{O}/jobs_T02c.json', 'w'), default=float); print(len(S.jobs))
