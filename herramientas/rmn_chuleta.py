"""Chuleta de 1H-RMN con mini-espectros y moléculas de ejemplo (estilo sobrio).
python rmn_chuleta.py  ->  organica/apuntes/espectroscopia/RMN_chuleta_ejemplos.pdf"""
import os, subprocess, tempfile
from math import comb
from rdkit import Chem
from rdkit.Chem import rdDepictor
from rdkit.Chem.Draw import rdMolDraw2D

H_ = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(H_), 'organica', 'apuntes', 'espectroscopia', 'RMN_chuleta_ejemplos.pdf')
INK, MUTE, ACC = '#1c1c1c', '#8a8a8a', '#2f5d62'

# ---------------------------------------------------------------- dibujo
def mol_svg(smi, w=170, h=120):
    m = Chem.MolFromSmiles(smi)
    rdDepictor.Compute2DCoords(m)
    d = rdMolDraw2D.MolDraw2DSVG(w, h)
    o = d.drawOptions(); o.useBWAtomPalette(); o.bondLineWidth = 1.6; o.padding = 0.08
    o.clearBackground = False; o.fixedFontSize = 13
    d.DrawMolecule(m); d.FinishDrawing()
    s = d.GetDrawingText()
    return s[s.index('<svg'):]


def lines(tree):
    """tree: lista de (n_lineas, separacion_px). Devuelve [(offset, intensidad)]."""
    pts = [(0.0, 1.0)]
    for n, sp in tree:
        co = [comb(n - 1, k) for k in range(n)]; tot = sum(co)
        pts = [(x + (k - (n - 1) / 2) * sp, i * c / tot) for x, i in pts for k, c in enumerate(co)]
    return pts


MULT = {'s': [], 'd': [(2, 7)], 't': [(3, 7)], 'q': [(4, 7)], 'quint': [(5, 6)], 'sext': [(6, 5)],
        'hept': [(7, 4.5)], 'dd': [(2, 10), (2, 3)], 'td': [(3, 8), (2, 2.5)], 'ddd': [(2, 9), (2, 6), (2, 2)],
        'tn': [(3, 2)], 'm': [(5, 3)]}


def spectrum(signals, lo=0, hi=11, w=430, h=118, tick=1):
    """signals: (delta, nH, mult, etiqueta, estilo) estilo: '' | 'br' (ancho) | 'gone' (desaparece con D2O)"""
    X = lambda d: 16 + (hi - d) / (hi - lo) * (w - 54)
    base = h - 26
    maxh = max(n for _, n, *_ in signals)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
         f'<line x1="10" y1="{base}" x2="{w-10}" y2="{base}" stroke="{INK}" stroke-width="1"/>']
    v = lo
    while v <= hi + 1e-9:
        x = X(v)
        o.append(f'<line x1="{x:.1f}" y1="{base}" x2="{x:.1f}" y2="{base+4}" stroke="{INK}" stroke-width="0.8"/>'
                 f'<text x="{x:.1f}" y="{base+15}" font-size="9" text-anchor="middle" fill="{MUTE}">{v:g}</text>')
        v = round(v + tick, 3)
    o.append(f'<text x="{w-4}" y="{base+15}" font-size="9" text-anchor="end" fill="{MUTE}">ppm</text>')
    for d, n, mu, lab, st in signals:
        x0 = X(d); H = 18 + 52 * n / maxh
        col = MUTE if st == 'gone' else INK
        dash = ' stroke-dasharray="2,2"' if st == 'gone' else ''
        if st in ('br', 'gone') and mu == 's':
            o.append(f'<path d="M{x0-9:.1f},{base} Q{x0:.1f},{base-2*H:.1f} {x0+9:.1f},{base}" fill="none" '
                     f'stroke="{col}" stroke-width="1.3"{dash}/>')
        else:
            pts = lines(MULT[mu])
            mx = max(i for _, i in pts)
            for off, i in pts:
                hh = H * i / mx
                o.append(f'<line x1="{x0+off:.1f}" y1="{base}" x2="{x0+off:.1f}" y2="{base-hh:.1f}" '
                         f'stroke="{col}" stroke-width="1.3"{dash}/>')
        o.append(f'<text x="{x0:.1f}" y="{base-H-6:.1f}" font-size="9.5" text-anchor="middle" '
                 f'fill="{col}" font-weight="600">{lab}</text>')
    o.append('</svg>')
    return ''.join(o)


# ---------------------------------------------------------------- contenido
def card(title, rule, sig, smi, name, src, notes, rng=(0, 11, 1)):
    sp = spectrum(sig, lo=rng[0], hi=rng[1], tick=rng[2])
    nl = ''.join(f'<li>{n}</li>' for n in notes)
    return f'''<div class="card">
<div class="head"><span class="rule">{title}</span><span class="arrow">→</span><span class="is">{rule}</span></div>
<div class="body"><div class="spec">{sp}</div>
<div class="mol">{mol_svg(smi)}<div class="name">{name}<span class="src">{src}</span></div></div></div>
<ul class="notes">{nl}</ul></div>'''


C = []
C.append('<h2>1 · Fragmentos de cadena</h2>')
C.append(card('3H triplete + 2H cuadruplete', 'etilo CH₃–CH₂–',
    [(1.55, 3, 't', '3H t', ''), (3.2, 2, 'q', '2H c', '')], 'CCBr', 'bromoetano', 'Serie 4 · esp. 4',
    ['El CH₃ ve 2 H → triplete. El CH₂ ve 3 H → cuadruplete.',
     'Condición: el CH₂ va unido a algo <b>sin H</b> (aquí, Br).',
     'El δ del CH₂ dice a qué va unido: ≈ 3,2–3,4 Br/Cl · ≈ 4,1 O · ≈ 2,6 C=O o anillo.']))
C.append(card('6H doblete + 1H heptuplete', 'isopropilo (CH₃)₂CH–',
    [(1.45, 6, 'd', '6H d', ''), (3.6, 1, 'hept', '1H hept', '')], 'CC(C)Cl', '2-cloropropano', 'Serie 4 · esp. 10',
    ['Los 2 CH₃ iguales ven 1 H → doblete de 6H. El CH ve 6 H → 7 líneas.',
     'El δ del CH dice a qué va unido: ≈ 2,8 anillo · ≈ 3,6–4,1 Cl · ≈ 4,0 O de éter · ≈ 5,0 O de éster.',
     'Trampa: 6H <b>s</b> no es isopropilo, es (CH₃)₂C&lt; sin H. Mira la ampliación.']))
C.append(card('9H singulete', 'terc-butilo (CH₃)₃C–',
    [(1.15, 9, 's', '9H s', ''), (3.2, 3, 's', '3H s', '')], 'COC(C)(C)C', 'metil terc-butil éter', 'Serie 4 · esp. 2',
    ['Tres CH₃ iguales sobre un C sin H → singulete de 9H a ≈ 1,2.',
     'El 3H s a 3,2 es un CH₃ aislado unido a O.']))
C.append(card('3H doblete + 1H cuadruplete', 'CH₃–CH&lt;',
    [(1.7, 3, 'd', '3H d', ''), (5.5, 1, 'q', '1H c', '')], 'CC(Cl)Cl', '1,1-dicloroetano', 'Serie 4 · esp. 7',
    ['El CH₃ ve 1 H → doblete. El CH ve 3 H → cuadruplete.',
     'El CH a 5,5 lleva dos Cl: cuantos más grupos que atraen electrones, más alto sale.']))
C.append(card('t + sext + quint + t', 'cadena lineal –CH₂CH₂CH₂CH₃',
    [(0.95, 3, 't', '3H t', ''), (1.45, 2, 'sext', 'sext', ''), (1.85, 2, 'quint', 'quint', ''),
     (3.4, 2, 't', '2H t', '')], 'CCCCBr', '1-bromobutano', 'Serie 4 · esp. 25',
    ['Cuenta vecinos: sextuplete = 5 H vecinos (CH₃ + CH₂); quintuplete = 4 H (dos CH₂).',
     'El triplete a 3,4 es el CH₂ unido al Br (un solo CH₂ vecino).'], (0, 4, 1)))
C.append(card('6H t + 4H c (y señales «a pares»)', 'dos etilos iguales → molécula simétrica',
    [(1.25, 6, 't', '6H t', ''), (2.6, 4, 's', '4H s', ''), (4.15, 4, 'q', '4H c', '')],
    'CCOC(=O)CCC(=O)OCC', 'succinato de dietilo', 'Serie 4 · esp. 21',
    ['6H = 3 + 3 y 4H = 2 + 2: integral doble → dos grupos iguales.',
     'El 4H <b>singulete</b>: los dos CH₂ centrales son equivalentes y no se acoplan entre sí.',
     'Trampa: 6H t + <b>2H</b> c no son dos etilos.'], (0, 5, 1)))

C.append('<div class="pb"></div><h2>2 · Anillo aromático: mono, para, orto, meta</h2>')
C.append(card('5H a ≈ 7,2', 'benceno monosustituido C₆H₅–',
    [(1.25, 6, 'd', '6H d', ''), (2.75, 1, 'hept', '1H hept', ''), (7.15, 5, 's', '5H', 'br')],
    'CC(C)c1ccccc1', 'cumeno', 'Serie 4 · esp. 14',
    ['Condición: ≥ 4 insaturaciones.', 'IR de apoyo: 750 + 700 cm⁻¹.'], (0, 9, 1)))
C.append(card('2 dobletes de 2H', 'benceno para (sustituyentes distintos)',
    [(3.6, 3, 's', '3H s', ''), (7.05, 2, 'd', '2H d', ''), (7.75, 2, 'd', '2H d', ''), (9.9, 1, 's', '1H s', '')],
    'COc1ccc(C=O)cc1', 'p-metoxibenzaldehído', 'Serie 4 · esp. 11',
    ['El doblete alto (≈ 7,8–8,0) está junto al grupo que <b>atrae</b> (CHO, COOH, C=O).',
     'El bajo (≈ 6,5–7,0) está junto al que <b>da</b> electrones (O, N).',
     'IR de apoyo: ≈ 830 cm⁻¹.'], (0, 11, 1)))
C.append(card('4 señales de 1H, dos «d» + dos «t»', 'benceno orto (4 H seguidos)',
    [(7.02, 1, 'd', 'd', ''), (7.14, 1, 'td', 't', ''), (7.45, 1, 'ddd', 't', ''), (7.85, 1, 'dd', 'd', '')],
    'CCOc1ccccc1C(N)=O', '2-etoxibenzamida', 'examen ene 2022',
    ['Los dos H del medio tienen 2 vecinos en orto → dos tripletes. Ninguna señal estrecha.',
     'IR de apoyo: ≈ 750 cm⁻¹ sola.'], (6.8, 8.0, 0.2)))
C.append(card('4 señales de 1H, un solo «t» + una estrecha', 'benceno meta',
    [(6.88, 1, 'dd', 'd', ''), (7.05, 1, 'tn', 'estrecha', ''), (7.15, 1, 'd', 'd', ''), (7.26, 1, 't', 't', '')],
    'OC(=O)/C=C/c1cccc(O)c1', 'ácido (E)-3-hidroxicinámico', 'examen ene 2021',
    ['El H entre los dos sustituyentes no tiene vecinos en orto (J ≈ 2 Hz) → señal casi singulete.',
     'El H del lado opuesto tiene 2 vecinos en orto → el único triplete.'], (6.8, 7.4, 0.2)))

C.append('<h2>3 · Dobles enlaces: cis o trans por la J</h2>')
C.append(card('dos H vinílicos, J = 12–18 Hz', 'trans (E)',
    [(6.43, 1, 'd', 'Hα d', ''), (7.61, 1, 'd', 'Hβ d', '')], 'OC(=O)/C=C/c1cccc(O)c1',
    'ácido (E)-3-hidroxicinámico', 'examen ene 2021',
    ['J medida: 0,0385 ppm × 400 MHz = 15,5 Hz → trans.',
     'J 6–12 Hz → cis. Ejemplo: (Z)-pent-2-enonitrilo, J = 11 Hz (examen ene 2022).',
     'Con un grupo que atrae (COOH, CN) el H en β sale más alto que el H en α.'], (6, 8, 0.5)))

C.append('<h2>4 · H sobre O o N y singuletes sueltos</h2>')
C.append(card('1H s que desaparece con D₂O', 'OH (o NH)',
    [(1.4, 3, 't', '3H t', ''), (1.9, 2, 'm', '2H m', ''), (2.8, 1, 's', 'OH', 'gone'), (4.95, 1, 't', '1H t', ''),
     (7.15, 5, 's', '5H', 'br')], 'CCC(O)c1ccccc1', '1-fenilpropan-1-ol', 'Serie 4 · esp. 13',
    ['La señal punteada es la que se borra al añadir D₂O.',
     'El OH puede salir entre 0,5 y 5,5: no lo identifiques solo por el δ.',
     'El NH de amida se borra <b>despacio</b>; OH, COOH y NH₂ de amina, deprisa.'], (0, 9, 1)))
C.append(card('1H s a 10–13', 'ácido carboxílico –COOH',
    [(2.25, 3, 's', '3H s', ''), (7.25, 2, 'd', '2H d', ''), (8.0, 2, 'd', '2H d', ''), (11.0, 1, 's', '1H s', 'br')],
    'Cc1ccc(C(=O)O)cc1', 'ácido p-toluico', 'Serie 4 · esp. 22',
    ['IR de apoyo: banda O–H muy ancha 3400–2500 + C=O ≈ 1700.',
     'El 3H s a 2,25 es un CH₃ sobre el anillo.'], (0, 12, 1)))
C.append(card('2H s ancho ≈ 7,7, se borra lento con D₂O', 'amida primaria –CONH₂',
    [(1.45, 3, 't', '3H t', ''), (4.2, 2, 'q', '2H c', ''), (7.4, 4, 'm', '4H Ar', ''), (7.71, 2, 's', 'NH₂', 'br')],
    'CCOc1ccccc1C(N)=O', '2-etoxibenzamida', 'examen ene 2022',
    ['Condición: N y C=O en la fórmula.',
     'IR de apoyo: dos bandas N–H (3390 y 3180) + C=O de amida a 1655.',
     'Un NH de amida secundaria sale a 9–10 (1H s, Serie 4 · esp. 26).'], (0, 9, 1)))

# ---------------------------------------------------------------- tablas
TAB_SAFE = [
 ('3H t + 2H c', 'etilo', 'el CH₂ va unido a algo sin H'),
 ('6H d + 1H hept', 'isopropilo', 'el CH va unido a algo sin H'),
 ('9H s ≈ 1,2', 'terc-butilo', '—'),
 ('6H t + 4H c', 'dos etilos iguales (simetría)', 'el cuadruplete es de 4H'),
 ('integral doble o triple', '2 o 3 grupos iguales', '—'),
 ('5H ≈ 7,2', 'monosustituido', '≥ 4 insaturaciones'),
 ('2 d de 2H (6,5–8)', 'para', 'sustituyentes distintos'),
 ('4 × 1H aromáticos', 'orto o meta', 'meta si hay una señal estrecha'),
 ('J vinílica 12–18 Hz', 'trans (E)', '–CH=CH–'),
 ('J vinílica 6–12 Hz', 'cis (Z)', '–CH=CH–'),
 ('desaparece con D₂O', 'H sobre O o N', '—'),
 ('1H s 10–13', '–COOH', '2 O en la fórmula'),
 ('1H 9,5–10,5, no se borra con D₂O', '–CHO', 'sin N en la fórmula'),
 ('0 insaturaciones', 'sin C=O, C=C ni anillos', '—'),
]
TAB_DELTA = [
 ('0,9–1,5', 'CH₃ y CH₂ de cadena'), ('≈ 2,1', 'CH₃–C=O'), ('≈ 2,3', 'CH₃ sobre el anillo · ≡C–H'),
 ('2,5–2,9', 'CH₂ junto a C=O o anillo · Ar–CH(CH₃)₂'), ('3,2–3,5', 'CH₂–Cl, CH₂–Br · CH₃–O de éter'),
 ('3,6–3,9', 'Ar–O–CH₃'), ('3,9–4,3', 'O–CH₂ de éster o éter · CH–O'), ('4,5–5,5', 'CH(OH)Ar · CHCl₂ · Ar–CHBr'),
 ('5,0–6,5', 'H vinílicos'), ('6,5–8,0', 'H aromáticos'), ('9,5–10,5', '–CHO'), ('10–13', '–COOH'),
]
TAB_IR = [
 ('3300 fina + 2120', 'alquino terminal'), ('2250 (2220 si conjugado)', 'nitrilo C≡N'),
 ('3400–3200 ancha, sin C=O', 'alcohol'), ('3400–2500 muy ancha + 1700', 'ácido carboxílico'),
 ('2820 + 2700', 'C–H de aldehído'), ('1735', 'C=O de éster'), ('1715', 'C=O de cetona'),
 ('3390 + 3180 + 1655', 'amida primaria'), ('3370 + 3290 finas y débiles', 'amina primaria'),
 ('1250 + 1040', 'éter arílico'), ('750 + 700', 'monosustituido'), ('≈ 750', 'orto'), ('≈ 830', 'para'),
 ('≈ 970', 'C=C trans'),
]
def table(head, rows):
    h = ''.join(f'<th>{x}</th>' for x in head)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'

CSS = f'''
@page {{ size: A4; margin: 15mm 14mm 16mm; }}
body {{ font-family: Inter, 'DejaVu Sans', sans-serif; color: {INK}; font-size: 9.6pt; line-height: 1.42; }}
h1 {{ font-size: 21pt; font-weight: 700; margin: 0 0 2mm; letter-spacing: -0.3px; }}
.sub {{ color: {MUTE}; margin-bottom: 6mm; }}
h2 {{ font-size: 12.5pt; font-weight: 650; margin: 7mm 0 3mm; padding-bottom: 1.5mm; border-bottom: 1.2px solid {INK}; }}
.card {{ border: 1px solid #d8d8d8; border-radius: 6px; padding: 3mm 4mm 2mm; margin: 0 0 3.5mm;
        break-inside: avoid; }}
.head {{ font-size: 10.6pt; margin-bottom: 1.5mm; }}
.rule {{ font-weight: 700; }} .arrow {{ color: {MUTE}; margin: 0 2mm; }} .is {{ color: {ACC}; font-weight: 650; }}
.body {{ display: flex; align-items: center; justify-content: space-between; }}
.spec {{ flex: 0 0 430px; }} .spec svg {{ display:block; }}
.mol {{ text-align: center; flex: 0 0 175px; }}
.name {{ font-size: 8.6pt; font-style: italic; }} .src {{ display: block; color: {MUTE}; font-style: normal; font-size: 7.8pt; }}
.notes {{ margin: 1mm 0 0 0; padding-left: 4.5mm; color: #333; }} .notes li {{ margin: 0.4mm 0; }}
table {{ width: 100%; border-collapse: collapse; margin: 1mm 0 3mm; font-size: 9pt; break-inside: auto; }}
th {{ text-align: left; font-weight: 650; border-bottom: 1.2px solid {INK}; padding: 1.6mm 2mm; }}
td {{ border-bottom: 1px solid #e2e2e2; padding: 1.4mm 2mm; vertical-align: top; }}
.box {{ border-left: 3px solid {ACC}; background: #f5f7f7; padding: 2.5mm 4mm; margin: 2mm 0 4mm; break-inside: avoid; }}
.two {{ display: flex; gap: 6mm; }} .two > div {{ flex: 1; }}
ol li, ul.plain li {{ margin: 0.8mm 0; }}
.pb {{ break-before: page; }}
'''

html = f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<h1>¹H-RMN · «Si veo esto, es esto»</h1>
<div class="sub">Química Orgánica · Tema 6 · ejemplos sacados de la Serie 4 y de los exámenes resueltos</div>

<div class="box"><b>Antes de nada: insaturaciones = (2C + 2 + N − H − X) / 2</b> (X = halógenos; el O no cuenta).
0 → solo cadenas · 1 → un C=O, C=C o anillo · 2 → C≡C o C≡N (el nitrilo cuenta 2) · ≥ 4 → piensa en benceno.</div>

<h2>Reglas que no fallan (si se cumple la condición)</h2>
{table(['Si ves…', 'Es…', 'Condición'], TAB_SAFE)}
<div class="box"><b>No te fíes solo de:</b> el δ de un CH₂/CH₃ (las zonas se solapan: CH₂–Cl y O–CH₃ caen juntos) ·
el δ del OH (0,5–5,5) · «singulete = sin vecinos» (también puede ser vecinos equivalentes) ·
la zona 6–7 (vinílicos o aromáticos: lo deciden las insaturaciones).</div>

<div class="pb"></div>
{''.join(C)}

<h2>5 · ¿Dónde sale? (δ aproximados)</h2>
<div class="two"><div>{table(['δ (ppm)', 'Suele ser'], TAB_DELTA[:6])}</div><div>{table(['δ (ppm)', 'Suele ser'], TAB_DELTA[6:])}</div></div>
<div class="box"><b>Un CH₃ singulete:</b> ≈ 2,1 junto a C=O · ≈ 2,3 sobre el anillo · ≈ 3,6–3,9 sobre O.</div>

<div class="pb"></div><h2>6 · IR que acompaña al RMN</h2>
<div class="two"><div>{table(['Banda (cm⁻¹)', 'Es…'], TAB_IR[:7])}</div><div>{table(['Banda (cm⁻¹)', 'Es…'], TAB_IR[7:])}</div></div>

<h2>7 · Método para el examen</h2>
<ol>
<li><b>Insaturaciones.</b> ≥ 4 → benceno.</li>
<li><b>Cuánto vale 1 H:</b> integral total ÷ n.º de H de la fórmula.</li>
<li><b>Fragmentos fáciles:</b> etilo, isopropilo, terc-butilo, CH₃ aislado.</li>
<li><b>Zona aromática:</b> 5H mono · 2 d de 2H para · 4 × 1H orto/meta.</li>
<li><b>Singuletes sueltos:</b> OH, NH, CHO, COOH (mira δ, D₂O e IR).</li>
<li><b>Usa el δ</b> para saber a qué va unido cada CH₂ o CH₃.</li>
<li><b>Monta y cuenta</b> C, H e insaturaciones. Si dudas entre dos opciones, calcula los δ de las dos.</li>
<li><b>Lee el enunciado:</b> hidrólisis, D₂O o IR suelen ser la pista decisiva.</li>
</ol>
</body></html>'''

if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    tmp = os.path.join(tempfile.gettempdir(), 'rmn_chuleta.html')
    open(tmp, 'w', encoding='utf-8').write(html)
    subprocess.run(['/opt/pw-browsers/chromium', '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
                    '--print-to-pdf=' + OUT, 'file://' + tmp], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    print('ok', OUT)
