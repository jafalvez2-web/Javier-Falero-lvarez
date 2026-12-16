"""Basicidad de anilinas para-sustituidas (ejercicio 18) -> organica/repaso/img/anilinas.png"""
import os, subprocess, tempfile
from nitrofenoles import mol
H_ = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(H_), 'organica', 'repaso', 'img', 'anilinas.png')

def row(items):
    return '<div class="row">' + ''.join(f'<span class="op">{x}</span>' if not x[0].startswith('<svg') else f'<div class="m">{x[0]}<div class="c">{x[1]}</div></div>' for x in items) + '</div>'
R = ('⟷',)
def r(*it): return row([x if isinstance(x, tuple) and len(x) == 2 else '⟷' for x in it])

html = f'''<html><head><meta charset="utf-8"><style>
body {{ font-family: Inter, sans-serif; color:#1c1c1c; margin: 16px 22px; width: 960px; font-size: 14px; }}
h2 {{ font-size: 17px; margin: 4px 0 0; }} .row {{ display:flex; align-items:center; gap: 6px; }}
.op {{ font-size: 22px; }} .m {{ text-align:center; }} .c {{ font-size: 12.5px; color:#333; margin-top:-8px; }}
.box {{ border-left: 3px solid #2f5d62; background:#f4f7f7; padding: 7px 12px; margin: 4px 0 12px; }}
.top {{ border: 1.5px solid #2f5d62; padding: 8px 12px; margin-bottom: 10px; font-size: 15px; }}
</style></head><body>
<div class="top"><b>La pregunta es siempre la misma: ¿está disponible el par libre del NH₂ para coger un H⁺?</b><br>
Más disponible = más básica. Todo lo que se «lleve» ese par hacia el anillo (o más allá) baja la basicidad.</div>
<h2>Anilina (referencia, pKa del ArNH₃⁺ = 4,6)</h2>
{r((mol('Nc1ccccc1',170,140),'par libre en el N'), 0, (mol('[NH2+]=C1C=CC=C[CH-]1',170,140),'el par ya se mete en el anillo'))}
<div class="box">Por eso la anilina es menos básica que una amina normal: parte de su par está «prestado» al anillo.</div>
<h2>B · p-Nitroanilina (pKa 1,0): la MENOS básica</h2>
{r((mol('Nc1ccc([N+](=O)[O-])cc1',190,140),''), 0, (mol('[NH2+]=C1C=CC(=[N+]([O-])[O-])C=C1',200,140),'el par del N acaba en un O del nitro'))}
<div class="box">El NO₂ (−M) en para <b>tira</b> del par del N a través del anillo hasta su O. Ese par está muy deslocalizado y casi no puede coger un H⁺.</div>
<h2>A · p-Metoxianilina (pKa 5,3): la MÁS básica</h2>
{r((mol('COc1ccc(N)cc1',190,140),''), 0, (mol('C[O+]=C1C=C[C-](N)C=C1',200,140),'el OMe mete carga − justo en el C del NH₂'))}
<div class="box">El OMe (+M) <b>empuja</b> su par hacia el anillo y pone densidad electrónica (C⁻) <b>justo en el C que lleva el NH₂</b>.
Un anillo que ya va «lleno» de electrones no acepta el par del N → el par del NH₂ se queda más en el N → <b>más disponible → más básica</b>.</div>
<h2>C · p-Cloroanilina (pKa 4,0): intermedia</h2>
<div class="box">El Cl es sobre todo <b>−I</b> (muy electronegativo): tira de densidad a través de los σ → el N tiene el par algo menos disponible → menos básica que la anilina,
pero mucho más que la nitro (no se lleva el par por resonancia).</div>
<div class="top"><b>Orden: A (OMe) &gt; anilina &gt; C (Cl) &gt; B (NO₂).</b> Respuesta: <b>A</b>.<br>
Es el «espejo» de los fenoles: <b>el NO₂ hace al fenol más ácido y a la anilina menos básica</b>; el dador hace lo contrario.</div>
</body></html>'''
tmp = os.path.join(tempfile.gettempdir(), 'anil.html'); open(tmp, 'w').write(html)
subprocess.run(['/opt/pw-browsers/chromium', '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2',
                '--window-size=1010,1180', '--screenshot=' + OUT, 'file://' + tmp], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
print(OUT)
