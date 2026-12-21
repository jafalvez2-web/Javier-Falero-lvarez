"""Figuras de 'entender' del Tema 1 (estilo apuntes de Javier: marrón #8c7252, línea #cba67a)."""
import io, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Wedge, Circle
from PIL import Image
from rdkit import Chem
from rdkit.Chem.Draw import rdMolDraw2D
OUT = 'out2/'
BR, LN, GR = '#8c7252', '#cba67a', '#666666'
plt.rcParams['font.family'] = 'DejaVu Sans'

def molimg(smi, w=230, h=190):
    m = Chem.MolFromSmiles(smi)
    d = rdMolDraw2D.MolDraw2DCairo(w, h)
    o = d.drawOptions(); o.bondLineWidth = 2; o.fixedBondLength = 30; o.updateAtomPalette({16: (0.85, 0.65, 0.0), 8: (0.85, 0.1, 0.1), 7: (0.1, 0.2, 0.9)})
    o.clearBackground = True
    d.DrawMolecule(m); d.FinishDrawing()
    return Image.open(io.BytesIO(d.GetDrawingText()))

# R = cadena lateral; dibujamos "Cα" como un C con el esqueleto resumido: usamos *C para marcar el Cα
bb = Chem.MolFromSmarts('[NX3][CX4]C(=O)[OX2H1]')
def aaimg(smi, w=240, h=200):
    m = Chem.MolFromSmiles(smi)
    match = m.GetSubstructMatch(bb)
    side = [a.GetIdx() for a in m.GetAtoms() if a.GetIdx() not in match]
    d = rdMolDraw2D.MolDraw2DCairo(w, h)
    o = d.drawOptions(); o.bondLineWidth = 2; o.fixedBondLength = 26
    o.updateAtomPalette({16: (0.85, 0.65, 0.0), 8: (0.85, 0.1, 0.1), 7: (0.1, 0.2, 0.9)})
    d.DrawMolecule(m, highlightAtoms=side, highlightAtomColors={i: (0.94, 0.82, 0.62) for i in side},
                   highlightBonds=[b.GetIdx() for b in m.GetBonds() if b.GetBeginAtomIdx() in side or b.GetEndAtomIdx() in side],
                   highlightBondColors={b.GetIdx(): (0.94, 0.82, 0.62) for b in m.GetBonds()})
    d.FinishDrawing()
    return Image.open(io.BytesIO(d.GetDrawingText()))

# ---------- 1. Familias ----------
rows = [
 ('1. Solo carbonos e hidrógenos  →  «aceite» (apolares)', [
   ('Gly', 'NCC(=O)O', 'nada'), ('Ala', 'NC(C)C(=O)O', '+1 C'), ('Val', 'NC(C(C)C)C(=O)O', 'se abre en «Y»\nnada más salir'),
   ('Leu', 'NC(CC(C)C)C(=O)O', 'un C más y\nluego la «Y»'), ('Ile', 'NC(C(C)CC)C(=O)O', 'se abre pronto,\nun brazo largo')]),
 ('2. Cambia una pieza y cambia el carácter', [
   ('Ala', 'NC(C)C(=O)O', ''), ('Ser', 'NC(CO)C(=O)O', 'Ala + OH\n→ polar'), ('Cys', 'NC(CS)C(=O)O', 'Ser con S\nen vez de O'),
   ('Val', 'NC(C(C)C)C(=O)O', ''), ('Thr', 'NC(C(O)C)C(=O)O', 'Val con OH\nen una punta')]),
 ('3. Ácidos (−) y sus «primos» amida (sin carga)', [
   ('Asp', 'NC(CC(=O)[O-])C(=O)O', 'punta: 2 O\ncarga −'), ('Asn', 'NC(CC(N)=O)C(=O)O', 'un O → NH₂\nsin carga'),
   ('Glu', 'NC(CCC(=O)[O-])C(=O)O', 'Asp + 1 C'), ('Gln', 'NC(CCC(N)=O)C(=O)O', 'Asn + 1 C'), ('Met', 'NC(CCSC)C(=O)O', 'S en medio\n(apolar)')]),
 ('4. Anillos y cadenas largas con N (básicos, +)', [
   ('Phe', 'NC(Cc1ccccc1)C(=O)O', 'hexágono'), ('Tyr', 'NC(Cc1ccc(O)cc1)C(=O)O', 'Phe + OH'), ('Trp', 'NC(Cc1c[nH]c2ccccc12)C(=O)O', 'dos anillos\ncon un N'),
   ('His', 'NC(Cc1c[nH]cn1)C(=O)O', 'anillo de 5\ncon 2 N'), ('Lys', 'NC(CCCC[NH3+])C(=O)O', 'cadena larga\n+ 1 N (+)'), ]),
]
fig = plt.figure(figsize=(11, 11.4))
for r, (title, items) in enumerate(rows):
    y0 = 0.985 - (r + 1) * 0.24
    fig.text(0.02, y0 + 0.215, title, fontsize=13, fontweight='bold', color=BR)
    for i, (name, smi, note) in enumerate(items):
        ax = fig.add_axes([0.02 + i * 0.196, y0 + 0.07, 0.17, 0.14]); ax.axis('off')
        ax.imshow(aaimg(smi)); 
        fig.text(0.105 + i * 0.196, y0 + 0.052, name, ha='center', fontsize=12.5, fontweight='bold')
        if note: fig.text(0.105 + i * 0.196, y0 + 0.045, note, va='top', ha='center', fontsize=9.5, color=GR)
        if i and note and r in (0, 1) and not (r == 1 and i == 3):
            fig.text(0.02 + i * 0.196 - 0.012, y0 + 0.13, '→', fontsize=22, color=LN, ha='center', va='center')
    fig.add_artist(plt.Line2D([0.02, 0.98], [y0 - 0.008, y0 - 0.008], color=LN, lw=1))
fig.text(0.98, 0.004, 'Sombreado = cadena lateral (lo que cambia). Colores: C gris/negro, O rojo, N azul, S amarillo', ha='right', fontsize=9, color=GR)
fig.savefig(OUT + 'f_familias.png', dpi=130); plt.close(fig)

# ---------- 2. Árbol de decisión ----------
fig, ax = plt.subplots(figsize=(11, 7.4)); ax.axis('off'); ax.set_xlim(0, 112); ax.set_ylim(4, 82)
def box(x, y, t, w=24, h=7.5, fc='white', ec=BR, fs=9.5, bold=False):
    ax.add_patch(FancyBboxPatch((x - w/2, y - h/2), w, h, boxstyle='round,pad=0.4', fc=fc, ec=ec, lw=1.4))
    ax.text(x, y, t, ha='center', va='center', fontsize=fs, fontweight='bold' if bold else 'normal')
Q = '#f4ede3'
box(56, 77, 'Mira SOLO lo que cuelga del Cα y hazte estas preguntas EN ORDEN', 64, h=6, fc=Q, bold=True, fs=10.5)
cols = [(14, '1.º ¿Hay un ANILLO?', ['Se cierra sobre el N\ndel esqueleto → Pro', 'Anillo de 5 con\n2 N azules → His', 'Dos anillos pegados,\n1 N → Trp', 'Hexágono + OH\nen la punta → Tyr', 'Hexágono solo → Phe']),
        (42, '2.º ¿Hay AMARILLO (S)?', ['S al FINAL de una\ncadena corta → Cys', 'S EN MEDIO de la\ncadena → Met']),
        (70, '3.º ¿Hay ROJO o AZUL\nen la punta?', ['1 O: recta → Ser\ncon «Y» → Thr', '2 O → Asp (corto)\no Glu (1 C más)', '1 O + 1 N → Asn (corta)\no Gln (1 C más)', 'Cadena larga + 1 N\n→ Lys', 'Cadena larga + 3 N\n→ Arg']),
        (98, '4.º Solo GRIS:\ncuenta carbonos', ['Nada → Gly', '1 C → Ala', '«Y» pegada al Cα\n→ Val', 'CH₂ y luego «Y»\n→ Leu', '«Y» pegada, un\nbrazo largo → Ile'])]
for x, q, items in cols:
    box(x, 64, q, 25, h=8, fc=Q, bold=True)
    ax.annotate('', (x, 68.3), (56 + (x - 56) * 0.55, 73.8), arrowprops=dict(arrowstyle='->', color=GR, lw=1.2))
    for i, t in enumerate(items):
        y = 52 - i * 10
        box(x, y, t, 24)
        ax.annotate('', (x, y + 4), (x, y + 6.0 if i else 59.7), arrowprops=dict(arrowstyle='->', color=GR, lw=1))
ax.text(56, 5, 'Si la respuesta es «sí», baja por esa columna; si es «no», pasa a la siguiente. En rayos X el N y el O casi no se distinguen (tienen casi los mismos electrones).', ha='center', fontsize=9, color=GR)
fig.savefig(OUT + 'f_arbol.png', dpi=130, bbox_inches='tight'); plt.close(fig)

# ---------- 3. Por qué polar / apolar ----------
fig, axs = plt.subplots(1, 3, figsize=(11, 3.4))
for a in axs: a.axis('off'); a.set_xlim(0, 10); a.set_ylim(0, 6)
a = axs[0]; a.set_title('C–H: reparto justo', fontsize=11, color=BR, fontweight='bold')
a.add_patch(Circle((3.5, 3.2), 1.0, fc='#bbbbbb', ec='k')); a.text(3.5, 3.2, 'C', ha='center', va='center', fontsize=14)
a.add_patch(Circle((6.5, 3.2), 0.7, fc='white', ec='k')); a.text(6.5, 3.2, 'H', ha='center', va='center', fontsize=13)
a.plot([4.5, 5.8], [3.2, 3.2], 'k', lw=3); a.text(5, 1.2, 'Los electrones están en medio:\nno hay polos → no «agarra» agua\n= ACEITE (apolar)', ha='center', fontsize=9.5)
a = axs[1]; a.set_title('O–H (o N–H): el O se queda los e⁻', fontsize=11, color=BR, fontweight='bold')
a.add_patch(Circle((3.5, 3.2), 1.0, fc='#e8202a', ec='k')); a.text(3.5, 3.2, 'O', ha='center', va='center', fontsize=14, color='w')
a.add_patch(Circle((6.5, 3.2), 0.7, fc='white', ec='k')); a.text(6.5, 3.2, 'H', ha='center', va='center', fontsize=13)
a.plot([4.5, 5.8], [3.2, 3.2], 'k', lw=3); a.text(3.5, 4.6, 'δ−', ha='center', fontsize=14, color='#e8202a'); a.text(6.5, 4.3, 'δ+', ha='center', fontsize=14, color='#1f3fd1')
a.text(5, 1.2, 'Un extremo algo negativo y otro\nalgo positivo → se pega al agua\n= POLAR', ha='center', fontsize=9.5)
a = axs[2]; a.set_title('Puente de hidrógeno', fontsize=11, color=BR, fontweight='bold')
for x, lab, c in [(1.3, 'N', '#1f3fd1'), (8.4, 'O', '#e8202a')]:
    a.add_patch(Circle((x, 3.2), 0.9, fc=c, ec='k')); a.text(x, 3.2, lab, ha='center', va='center', fontsize=13, color='w')
a.add_patch(Circle((3.6, 3.2), 0.6, fc='white', ec='k')); a.text(3.6, 3.2, 'H', ha='center', va='center', fontsize=12)
a.plot([2.2, 3.0], [3.2, 3.2], 'k', lw=3); a.plot([4.3, 7.4], [3.2, 3.2], 'k:', lw=2.5)
a.text(3.6, 4.3, 'δ+', ha='center', fontsize=13, color='#1f3fd1'); a.text(8.4, 4.5, 'δ−', ha='center', fontsize=13, color='#e8202a')
a.text(5, 1.0, 'El H «pelado» (δ+) se pega a un O\no N de otro sitio (δ−). Débil solo,\nfuerte cuando hay muchos (velcro)', ha='center', fontsize=9.5)
fig.tight_layout(); fig.savefig(OUT + 'f_polar.png', dpi=130, bbox_inches='tight'); plt.close(fig)

# ---------- 4. pKa y carga ----------
fig, ax = plt.subplots(figsize=(11, 3.0)); ax.set_xlim(0, 14); ax.set_ylim(-1.8, 2.4); ax.axis('off')
ax.add_patch(plt.Rectangle((0, -0.15), 14, 0.3, fc='#eee', ec='k'))
for x in range(0, 15, 2): ax.text(x, -0.55, str(x), ha='center', fontsize=9)
ax.text(14.3, -0.05, 'pH', ha='left', va='center', fontsize=10)
ax.axvline(7, ymin=0.12, ymax=0.9, color=BR, lw=2.5); ax.text(7, 2.15, 'pH de la célula ≈ 7', ha='center', color=BR, fontweight='bold')
for x, t, c, dy in [(4.0, 'Asp / Glu\npKa ≈ 4', '#e8202a', 0.9), (6.5, 'His\npKa ≈ 6,5', '#7a3db8', 0.9), (10.5, 'Lys\npKa ≈ 10,5', '#1f3fd1', 0.9), (12.5, 'Arg\npKa ≈ 12,5', '#1f3fd1', 0.9)]:
    ax.plot([x, x], [0.15, 0.55], color=c, lw=2); ax.text(x, dy, t, ha='center', fontsize=9.5, color=c, fontweight='bold')
ax.annotate('', (0.5, -1.5), (6.8, -1.5), arrowprops=dict(arrowstyle='<-', color='#e8202a')); ax.text(3.6, -1.75, 'pKa < 7: a pH 7 YA soltó su H⁺ → COO⁻ (−)', ha='center', fontsize=9, color='#e8202a')
ax.annotate('', (13.5, -1.5), (7.2, -1.5), arrowprops=dict(arrowstyle='<-', color='#1f3fd1')); ax.text(10.4, -1.75, 'pKa > 7: a pH 7 AÚN tiene su H⁺ → NH₃⁺ (+)', ha='center', fontsize=9, color='#1f3fd1')
fig.savefig(OUT + 'f_pka.png', dpi=130, bbox_inches='tight'); plt.close(fig)

# ---------- 5. Rueda helicoidal (por qué la héptada) ----------
fig, axs = plt.subplots(1, 2, figsize=(11, 4.6))
a = axs[0]; a.set_aspect('equal'); a.axis('off'); a.set_xlim(-1.6, 1.6); a.set_ylim(-1.6, 1.75)
a.add_patch(Circle((0, 0), 1.0, fc='none', ec=GR, lw=1))
lab = 'abcdefg'
for i in range(7):
    ang = np.deg2rad(90 - 100 * i)
    x, y = 1.0 * np.cos(ang), 1.0 * np.sin(ang)
    hyd = lab[i] in 'ad'
    a.add_patch(Circle((x * 1.25, y * 1.25), 0.22, fc='#f2c14e' if hyd else '#cfe3ff', ec='k'))
    a.text(x * 1.25, y * 1.25, f'{lab[i]}\n{i+1}', ha='center', va='center', fontsize=9)
    a.plot([0, x], [0, y], color='#ddd', lw=0.8)
a.text(0, 1.62, 'Hélice vista desde su eje: cada residuo gira 100°', ha='center', fontsize=9.5, color=BR, fontweight='bold')
a.text(0, -1.62, 'a (1) y d (4) caen en la MISMA cara', ha='center', fontsize=9.5)
a = axs[1]; a.axis('off'); a.set_xlim(0, 10); a.set_ylim(0, 6)
a.text(0, 5.3, '¿Por qué una Leu cada 7?', fontsize=12, fontweight='bold', color=BR)
a.text(0, 4.9, '• Una vuelta de hélice α = 3,6 residuos.\n• 2 vueltas ≈ 7 residuos: el residuo 8 vuelve\n  a caer justo encima del 1.\n• Si pones hidrofóbicos en a y d (1 y 4, 8 y 11…),\n  todos quedan en una franja de la misma cara.\n• Esa franja de «aceite» no quiere agua: dos hélices\n  se pegan por ella y se enrollan (coiled coil).\n• Mismo truco en la hélice anfipática: un patrón\n  apolar cada 3–4 residuos = una cara apolar.', fontsize=10.5, va='top', linespacing=1.6)
fig.tight_layout(); fig.savefig(OUT + 'f_rueda.png', dpi=130, bbox_inches='tight'); plt.close(fig)

# ---------- 6. Cómo leer un Ramachandran: una estructura = un punto repetido ----------
print('ok')
