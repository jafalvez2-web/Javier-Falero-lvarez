"""Formas resonantes del p- y m-nitrofenóxido -> organica/repaso/img/nitrofenoles.png"""
import os, subprocess, tempfile
from rdkit import Chem
from rdkit.Chem import rdDepictor
from rdkit.Chem.Draw import rdMolDraw2D
H_ = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(H_), 'organica', 'repaso', 'img', 'nitrofenoles.png')

def mol(smi, w=190, h=170):
    m = Chem.MolFromSmiles(smi); rdDepictor.Compute2DCoords(m)
    hl, col = [], {}
    for a in m.GetAtoms():
        if a.GetSymbol() == 'C' and a.GetFormalCharge() == -1:
            hl.append(a.GetIdx()); col[a.GetIdx()] = (1, .75, .75)          # carga − en un C: rojo
        if a.GetSymbol() == 'C' and any(n.GetSymbol() == 'N' for n in a.GetNeighbors()) and a.GetIdx() not in col:
            hl.append(a.GetIdx()); col[a.GetIdx()] = (.75, .85, 1)          # C que lleva el NO2: azul
    d = rdMolDraw2D.MolDraw2DSVG(w, h); o = d.drawOptions()
    o.useBWAtomPalette(); o.bondLineWidth = 1.6; o.fixedFontSize = 15; o.padding = .12; o.clearBackground = False
    d.DrawMolecule(m, highlightAtoms=hl, highlightAtomColors=col, highlightBonds=[]); d.FinishDrawing()
    s = d.GetDrawingText(); return s[s.index('<svg'):]

def row(items):
    return '<div class="row">' + ''.join(f'<span class="op">{x}</span>' if isinstance(x, str) and not x.startswith('<svg') else f'<div class="m">{x[0]}<div class="c">{x[1]}</div></div>' for x in items) + '</div>'

R = '⟷'
P = [(mol('[O-]c1ccc([N+](=O)[O-])cc1'), 'carga en el O'),
     (mol('O=C1[CH-]C=C([N+](=O)[O-])C=C1'), 'orto'),
     (mol('O=C1C=C[C-]([N+](=O)[O-])C=C1'), 'para: ¡el C del NO₂!'),
     (mol('O=C1C=CC(=[N+]([O-])[O-])C=C1'), '<b>la carga llega a un O del nitro</b>')]
M = [(mol('[O-]c1cccc([N+](=O)[O-])c1'), 'carga en el O'),
     (mol('O=C1[CH-]C([N+](=O)[O-])=CC=C1'), 'orto (C2)'),
     (mol('O=C1C=C([N+](=O)[O-])[CH-]C=C1'), 'para (C4)'),
     (mol('O=C1C=C([N+](=O)[O-])C=C[CH-]1'), 'orto (C6)')]
html = f'''<html><head><meta charset="utf-8"><style>
body {{ font-family: Inter, sans-serif; color:#1c1c1c; margin: 18px 22px; width: 960px; font-size: 14px; }}
h2 {{ font-size: 18px; margin: 6px 0 4px; }} .row {{ display:flex; align-items:center; gap: 4px; }}
.op {{ font-size: 22px; }} .m {{ text-align:center; }} .c {{ font-size: 12.5px; color:#333; margin-top:-6px; }}
.box {{ border-left: 3px solid #2f5d62; background:#f4f7f7; padding: 8px 12px; margin: 6px 0 14px; }}
.leg span {{ display:inline-block; width:12px; height:12px; border-radius:6px; vertical-align:middle; margin: 0 4px 0 10px; }}
</style></head><body>
<div class="leg"><span style="background:#ffbfbf"></span>C con la carga − <span style="background:#bfd9ff"></span>C que lleva el NO₂</div>
<h2>p-Nitrofenóxido (5 formas; falta dibujar la otra orto): la carga − llega hasta el NO₂</h2>
{row([P[0], R, P[1], R, P[2], R, P[3]])}
<div class="box">La carga − del fenóxido salta de 2 en 2 átomos: O → orto → para. En <b>para</b> cae justo en el C que lleva el NO₂ (rojo sobre azul).
Desde ahí se va a un <b>O del nitro</b>, el átomo más electronegativo. Tiene <b>una forma más</b> que el meta (la del O del nitro) y la carga está mejor repartida → anión más estable → <b>más ácido (pKa 7,15)</b>.</div>
<h2>m-Nitrofenóxido (4 formas): la carga − nunca pisa el C del NO₂</h2>
{row([M[0], R, M[1], R, M[2], R, M[3]])}
<div class="box">La carga solo puede ir a <b>orto, orto y para</b> respecto al O⁻ (C2, C4 y C6). El NO₂ está en el C3 (<b>meta</b>), que <b>nunca</b> recibe la carga:
los puntos rojos caen siempre <b>al lado</b> del azul, nunca encima. Así que el NO₂ no puede «coger» la carga por resonancia.
Solo ayuda con su <b>efecto inductivo (−I)</b>, que es más débil → <b>menos ácido (pKa 8,28)</b>, aunque más que el fenol (9,89) gracias a ese −I.</div>
</body></html>'''
tmp = os.path.join(tempfile.gettempdir(), 'nitro.html'); open(tmp, 'w').write(html)
subprocess.run(['/opt/pw-browsers/chromium', '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2',
                '--window-size=1010,700', '--screenshot=' + OUT, 'file://' + tmp], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
print(OUT)
