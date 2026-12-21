import os, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, FancyArrow, FancyBboxPatch, Rectangle
from rdkit import Chem
from rdkit.Chem import Draw
from rdkit.Chem.Draw import rdMolDraw2D

OUT = 'out'
# ---------- 1. Los 20 aminoácidos (RDKit) ----------
AA = [  # (nombre, smiles, grupo)
 ('Gly (G)', 'NCC(=O)O', 'np'), ('Ala (A)', 'NC(C)C(=O)O', 'np'), ('Val (V)', 'NC(C(C)C)C(=O)O', 'np'),
 ('Leu (L)', 'NC(CC(C)C)C(=O)O', 'np'), ('Ile (I)', 'NC(C(C)CC)C(=O)O', 'np'), ('Met (M)', 'NC(CCSC)C(=O)O', 'np'),
 ('Phe (F)', 'NC(Cc1ccccc1)C(=O)O', 'ar'), ('Tyr (Y)', 'NC(Cc1ccc(O)cc1)C(=O)O', 'ar'), ('Trp (W)', 'NC(Cc1c[nH]c2ccccc12)C(=O)O', 'ar'),
 ('Ser (S)', 'NC(CO)C(=O)O', 'po'), ('Thr (T)', 'NC(C(O)C)C(=O)O', 'po'), ('Cys (C)', 'NC(CS)C(=O)O', 'po'),
 ('Pro (P)', 'N1CCCC1C(=O)O', 'po'), ('Asn (N)', 'NC(CC(N)=O)C(=O)O', 'po'), ('Gln (Q)', 'NC(CCC(N)=O)C(=O)O', 'po'),
 ('Asp (D)', 'NC(CC(=O)[O-])C(=O)O', 'ac'), ('Glu (E)', 'NC(CCC(=O)[O-])C(=O)O', 'ac'),
 ('His (H)', 'NC(Cc1c[nH]cn1)C(=O)O', 'ba'), ('Lys (K)', 'NC(CCCC[NH3+])C(=O)O', 'ba'), ('Arg (R)', 'NC(CCCNC(N)=[NH2+])C(=O)O', 'ba'),
]
COL = {'np': (1.0, 0.85, 0.55), 'ar': (0.85, 0.75, 1.0), 'po': (0.7, 0.95, 0.7), 'ac': (1.0, 0.7, 0.7), 'ba': (0.7, 0.85, 1.0)}
bb = Chem.MolFromSmarts('[NX3][CX4]C(=O)[OX2H1]')
mols, legends, hl, hlc = [], [], [], []
for name, smi, g in AA:
    m = Chem.MolFromSmiles(smi)
    match = m.GetSubstructMatch(bb)
    side = [a.GetIdx() for a in m.GetAtoms() if a.GetIdx() not in match]
    if name.startswith('Pro'):
        side = [a.GetIdx() for a in m.GetAtoms() if a.GetIdx() not in match or a.GetSymbol() == 'N']
        side = [i for i in side if i not in (match[1], match[2], match[3], match[4])]
    mols.append(m); legends.append(name); hl.append(side); hlc.append({i: COL[g] for i in side})
img = Draw.MolsToGridImage(mols, molsPerRow=5, subImgSize=(260, 230), legends=legends,
                           highlightAtomLists=hl, highlightAtomColors=hlc, useSVG=False)
img.save(os.path.join(OUT, 'f_aa20.png'))

# ---------- 2. Ramachandran ----------
def dihedral(p0, p1, p2, p3):
    b0 = p0 - p1; b1 = p2 - p1; b2 = p3 - p2
    b1 /= np.linalg.norm(b1)
    v = b0 - np.dot(b0, b1) * b1; w = b2 - np.dot(b2, b1) * b1
    x = np.dot(v, w); y = np.dot(np.cross(b1, v), w)
    return np.degrees(np.arctan2(y, x))

def phipsi(path, chain='A'):
    res = {}
    for l in open(path):
        if l.startswith('ENDMDL'): break
        if l.startswith('ATOM') and l[21] == chain and l[16] in ' A':
            r = int(l[22:26]); res.setdefault(r, {})[l[12:16].strip()] = np.array([float(l[30:38]), float(l[38:46]), float(l[46:54])])
            res[r]['name'] = l[17:20]
    keys = sorted(res); out = []
    for i in range(1, len(keys) - 1):
        a, b, c = res[keys[i-1]], res[keys[i]], res[keys[i+1]]
        if keys[i] - keys[i-1] != 1 or keys[i+1] - keys[i] != 1: continue
        try:
            out.append((dihedral(a['C'], b['N'], b['CA'], b['C']), dihedral(b['N'], b['CA'], b['C'], c['N']), b['name']))
        except KeyError:
            pass
    return out

def rama_base(ax, title):
    ax.set_xlim(-180, 180); ax.set_ylim(-180, 180)
    ax.set_xticks(range(-180, 181, 90)); ax.set_yticks(range(-180, 181, 90))
    ax.axhline(0, color='#bbb', lw=.7); ax.axvline(0, color='#bbb', lw=.7)
    ax.set_xlabel('φ (grados)'); ax.set_ylabel('ψ (grados)'); ax.set_title(title, fontsize=11, fontweight='bold')
    ax.set_aspect('equal')

def zones(ax, labels=True):
    ax.add_patch(Ellipse((-120, 135), 110, 95, color='#18b4c8', alpha=.18))
    ax.add_patch(Ellipse((-65, -40), 70, 70, color='#e8202a', alpha=.18))
    ax.add_patch(Ellipse((60, 45), 45, 50, color='#2bb04a', alpha=.18))
    if labels:
        ax.text(-120, 135, 'lámina β', ha='center', va='center', fontsize=9, color='#0c6b78', fontweight='bold')
        ax.text(-65, -40, 'hélice α\n(dextrógira)', ha='center', va='center', fontsize=8.5, color='#9a1016', fontweight='bold')
        ax.text(60, 45, 'hélice\nlevógira\n(casi solo Gly)', ha='center', va='center', fontsize=7.5, color='#1d7a33', fontweight='bold')

fig, ax = plt.subplots(figsize=(5.2, 5.2))
rama_base(ax, 'Diagrama de Ramachandran: las zonas')
zones(ax)
ax.plot([0], [0], 'kx', ms=12, mew=2); ax.text(8, -18, 'φ = ψ = 0\nchoque (prohibido)', fontsize=8)
ax.text(-75, 165, 'PPII', fontsize=8, color='#555', ha='center')
ax.plot([-75], [145], 'o', color='#555', ms=5)
fig.tight_layout(); fig.savefig(os.path.join(OUT, 'f_rama_zonas.png'), dpi=200); plt.close(fig)

def rama_plot(path, title, fname, chain='A', labels=True):
    d = phipsi(path, chain)
    fig, ax = plt.subplots(figsize=(4.2, 4.2))
    rama_base(ax, title); zones(ax, labels)
    for f, p, n in d:
        ax.plot(f, p, 'o', ms=3.2, color='#2bb04a' if n == 'GLY' else '#222', alpha=.75)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, fname), dpi=200); plt.close(fig)

rama_plot('../pdb/1A6M.pdb', 'Mioglobina (proteína α)', 'f_rama_mb.png')
rama_plot('../pdb/1EMA.pdb', 'GFP (proteína β)', 'f_rama_gfp.png')
rama_plot('../pdb/7TIM.pdb', 'Proteína X', 'f_rama_x1.png', labels=False)
rama_plot('../pdb/256B.pdb', 'Proteína Y', 'f_rama_x2.png', labels=False)
rama_plot('../pdb/1REI.pdb', 'Proteína Z', 'f_rama_x3.png', labels=False)

# ---------- 3. Dibujo β-α-β ----------
def strand(ax, x, y0, y1, c='#18b4c8'):
    ax.add_patch(FancyArrow(x, y0, 0, y1 - y0, width=.55, head_width=1.0, head_length=.7, length_includes_head=True, color=c))

fig, ax = plt.subplots(figsize=(6.2, 4.2)); ax.set_xlim(0, 12); ax.set_ylim(-.6, 9); ax.axis('off')
strand(ax, 2, 1, 7.5); strand(ax, 4, 1, 7.5)
ax.add_patch(FancyBboxPatch((8.3, 1.2), 1.5, 6, boxstyle='round,pad=0.15', color='#e8202a'))
ax.text(9.05, 4.2, 'hélice α', rotation=90, ha='center', va='center', color='white', fontweight='bold')
ax.plot([2, 2, 9.05, 9.05], [7.6, 8.4, 8.4, 7.4], color='#777', lw=2)
ax.plot([9.05, 9.05, 4, 4], [1.0, 0.2, 0.2, 1.0], color='#777', lw=2)
for y in np.arange(1.8, 7.2, 0.9):
    ax.plot([2.35, 3.65], [y, y], ls=(0, (2, 2)), color='k', lw=1)
ax.text(2, .55, 'β1', ha='center', fontsize=11, fontweight='bold'); ax.text(4, .55, 'β2', ha='center', fontsize=11, fontweight='bold')
ax.text(3, 7.85, 'H', ha='center', fontsize=8)
ax.annotate('puentes de H\nentre hebras\n(β1 ∥ β2, paralelas)', (3, 4.2), (5.1, 5.7), fontsize=8.5, arrowprops=dict(arrowstyle='->'))
ax.annotate('lazo de conexión\n(cruce dextrógiro)', (6.5, 8.4), (5.2, 8.75), fontsize=8.5)
ax.annotate('la hélice se apoya sobre la\nlámina: efecto hidrofóbico', (8.3, 3), (4.8, 2.2), fontsize=8.5, arrowprops=dict(arrowstyle='->'))
ax.text(1.1, 7.6, 'C', fontsize=9); ax.text(1.1, .9, 'N', fontsize=9)
fig.tight_layout(); fig.savefig(os.path.join(OUT, 'f_bab.png'), dpi=200); plt.close(fig)

# ---------- 4. Diagramas topológicos (flechas) ----------
def topo(ax, order, dirs, links, title):
    xs = {s: i * 1.4 for i, s in enumerate(order)}
    for s in order:
        y0, y1 = (0, 4) if dirs[s] > 0 else (4, 0)
        ax.add_patch(FancyArrow(xs[s], y0, 0, y1 - y0, width=.5, head_width=.9, head_length=.6, length_includes_head=True, color='#18b4c8'))
        ax.text(xs[s], 1.9, str(s), ha='center', va='center', fontsize=10, fontweight='bold', color='white')
    for k, (a, b) in enumerate(links):
        top = dirs[a] > 0
        y = 4.15 if top else -0.15
        h = 0.6 + 0.5 * (abs(xs[a] - xs[b]) / 1.4 - 1)
        yy = y + h if top else y - h
        ax.plot([xs[a], xs[a], xs[b], xs[b]], [y, yy, yy, y], color='#777', lw=1.6)
    ax.set_xlim(-1, xs[order[-1]] + 1); ax.set_ylim(-4.5, 8.5); ax.axis('off'); ax.set_title(title, fontsize=10.5, fontweight='bold')

fig, axs = plt.subplots(1, 3, figsize=(10, 4.2))
topo(axs[0], [1, 2, 3, 4], {1: 1, 2: -1, 3: 1, 4: -1}, [(1, 2), (2, 3), (3, 4)], 'Meandro (up-down)\nhebras vecinas: 1-2-3-4')
topo(axs[1], [4, 1, 2, 3], {1: 1, 2: -1, 3: 1, 4: -1}, [(1, 2), (2, 3), (3, 4)], 'Greca (greek key)\nla 4 vuelve junto a la 1')
topo(axs[2], [1, 8, 3, 6, 5, 4, 7, 2], {1: 1, 2: -1, 3: 1, 4: -1, 5: 1, 6: -1, 7: 1, 8: -1}, [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8)], 'Jelly roll (8 hebras)\ndos láminas al plegarse')
fig.tight_layout(); fig.savefig(os.path.join(OUT, 'f_topo.png'), dpi=200); plt.close(fig)
print('ok')
