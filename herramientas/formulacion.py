"""Apuntes rápidos de formulación orgánica (nombre -> estructura) con los nombres de los exámenes.
python formulacion.py -> organica/apuntes/Formulacion_rapida.pdf"""
import os, subprocess, tempfile
from rdkit import Chem
from rdkit.Chem import rdDepictor
from rdkit.Chem.Draw import rdMolDraw2D
from rmn_chuleta import CSS, INK, MUTE, ACC

H_ = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(H_), 'organica', 'apuntes', 'Formulacion_rapida.pdf')


def mol(smi, w=190, h=120, num=None, fs=13, cg=True):
    """Dibujo en blanco y negro; num = {índice de átomo: etiqueta} numera la cadena principal."""
    m = Chem.MolFromSmiles(smi)
    rdDepictor.SetPreferCoordGen(cg)
    rdDepictor.Compute2DCoords(m)
    for i, lab in (num or {}).items():
        m.GetAtomWithIdx(i).SetProp('atomNote', str(lab))
    d = rdMolDraw2D.MolDraw2DSVG(w, h)
    o = d.drawOptions(); o.useBWAtomPalette(); o.bondLineWidth = 1.6; o.padding = 0.1
    o.clearBackground = False; o.fixedFontSize = fs; o.annotationFontScale = 0.62
    d.DrawMolecule(m); d.FinishDrawing()
    s = d.GetDrawingText()
    s = s[s.index('<svg'):]
    return s.replace("fill:#000000;fill-rule:evenodd;stroke:#000000;stroke-width:0px", "fill:#000000")


def table(head, rows, cls=''):
    h = ''.join(f'<th>{x}</th>' for x in head)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<table class="{cls}"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'


# ------------------------------------------------------------------ grupos funcionales
GF = [
    ('1', 'Ácido carboxílico', 'ácido …<b>oico</b>', 'carboxi-', 'ácido propanoico', 'CCC(=O)O'),
    ('2', 'Anhídrido', 'anhídrido …<b>oico</b>', '—', 'anhídrido acético', 'CC(=O)OC(C)=O'),
    ('3', 'Éster', '…<b>ato</b> de …<b>ilo</b>', 'alcoxicarbonil-', 'propanoato de etilo', 'CCC(=O)OCC'),
    ('4', 'Haluro de ácido', '<b>cloruro de</b> …<b>oílo</b>', '—', 'cloruro de propanoílo', 'CCC(Cl)=O'),
    ('5', 'Amida', '…<b>amida</b>', 'carbamoil-', 'propanamida', 'CCC(N)=O'),
    ('6', 'Nitrilo', '…<b>nitrilo</b>', 'ciano-', 'propanonitrilo', 'CCC#N'),
    ('7', 'Aldehído', '…<b>al</b>', 'oxo- / formil-', 'propanal', 'CCC=O'),
    ('8', 'Cetona', '…<b>ona</b>', 'oxo-', 'butan-2-ona', 'CCC(C)=O'),
    ('9', 'Alcohol / fenol', '…<b>ol</b>', 'hidroxi-', 'propan-2-ol', 'CC(C)O'),
    ('10', 'Amina', '…<b>amina</b>', 'amino-', 'propan-2-amina', 'CC(C)N'),
    ('—', 'Éter', 'nunca sufijo', '<b>alcoxi-</b> (metoxi, etoxi, isopropoxi)', '2-metoxipropano', 'COC(C)C'),
    ('—', 'Halógeno / nitro', 'nunca sufijo', '<b>cloro-, bromo-, nitro-</b>', '2-nitropropano', 'CC(C)[N+](=O)[O-]'),
]

RAD = [
    ('isopropil', 'CC(C)[*]', '–CH(CH₃)₂'), ('isobutil', 'CC(C)C[*]', '–CH₂CH(CH₃)₂'),
    ('sec-butil', 'CCC(C)[*]', '–CH(CH₃)CH₂CH₃'), ('terc-butil', 'CC(C)(C)[*]', '–C(CH₃)₃'),
    ('vinil (etenil)', 'C=C[*]', '–CH=CH₂'), ('alil (prop-2-enil)', 'C=CC[*]', '–CH₂–CH=CH₂'),
    ('prop-1-inil', 'CC#C[*]', '–C≡C–CH₃'), ('fenil', '[*]c1ccccc1', '–C₆H₅'),
    ('bencil', '[*]Cc1ccccc1', '–CH₂–C₆H₅'), ('ciclohexil', '[*]C1CCCCC1', '–C₆H₁₁'),
    ('ciclohex-2-enil', '[*]C1C=CCCC1', 'el C1 es el de unión'), ('isopropoxi', 'CC(C)O[*]', '–O–CH(CH₃)₂'),
]

# ------------------------------------------------------------------ nombres de examen
# (nombre, examen, smiles, numeración, pasos)
EX = [
    ('2-terc-Butil-1-metil-4-(prop-1-inil)benceno', '1.er parcial 2021', 'Cc1ccc(C#CC)cc1C(C)(C)C',
     {1: 1, 9: 2, 8: 3, 4: 4, 3: 5, 2: 6},
     'Cadena principal = <b>benceno</b>. Numera el anillo: C1 metil, C2 terc-butil (al lado), C4 prop-1-inil (enfrente del 1). '
     '<b>Prop-1-inil</b> = 3 C con el triple enlace <b>empezando en el C de unión</b>: –C≡C–CH₃.'),
    ('1-Ciclohexil-7-etiloct-7-eno-2,5-diona', '1.er parcial 2021', 'O=C(CC1CCCCC1)CCC(=O)CC(CC)=C',
     {2: 1, 1: 2, 9: 3, 10: 4, 11: 5, 13: 6, 14: 7, 17: 8},
     '<b>Oct</b> = 8 C. <b>-7-eno</b>: doble enlace C7=C8 (terminal). <b>-2,5-diona</b>: C=O en C2 y C5. '
     'Sustituyentes: ciclohexil en C1, etil en C7. Fíjate: el «e» de «eno» se mantiene delante de «diona» (oct-7-eno-2,5-<b>d</b>iona).'),
    ('3-Metilbut-2-enoato de isopropilo', '1.er parcial 2021', 'CC(C)=CC(=O)OC(C)C',
     {4: 1, 3: 2, 1: 3, 0: 4},
     'Éster = <b>ácido</b> (lo de antes del «de») + <b>alcohol</b> (lo de después). Ácido 3-metilbut-2-enoico: 4 C, C1 = C del COO, doble enlace C2=C3, metil en C3. '
     'Alcohol: isopropilo → –O–CH(CH₃)₂.'),
    ('Cloruro de 2-hidroxi-3-metilpentanoílo', '1.er parcial 2021', 'CCC(C)C(O)C(Cl)=O',
     {6: 1, 4: 2, 2: 3, 1: 4, 0: 5},
     '<b>Cloruro de …oílo</b> = haluro de ácido: el C1 es el –COCl. Pentano = 5 C. OH en C2, metil en C3. '
     'El OH va como <b>prefijo hidroxi-</b> porque el haluro de ácido tiene más prioridad.'),
    ('Ácido 2-(2-ciclohexenil)butanoico', 'Final 2021', 'CCC(C1C=CCCC1)C(=O)O',
     {9: 1, 2: 2, 1: 3, 0: 4, 3: "1'", 4: "2'", 5: "3'"},
     'Ácido butanoico (4 C, C1 = COOH). En C2 cuelga un <b>ciclohex-2-en-1-ilo</b>: el anillo se numera desde el C de unión (1′) '
     'y el doble enlace está entre 2′ y 3′. Nombre actual: ácido 2-(ciclohex-2-en-1-il)butanoico.'),
    ('N-Bencil-N-etil-2-metil-2-propanamina', 'Final 2021', 'CCN(Cc1ccccc1)C(C)(C)C',
     {11: 1, 10: 2, 13: 3},
     '<b>2-propanamina</b> (nombre antiguo) = propan-2-amina: N en el C2 de un propano. 2-metil → ese C2 lleva además un CH₃ → es un <b>terc-butilo</b>. '
     '<b>N-</b>bencil y <b>N-</b>etil: los dos van <b>sobre el N</b>, no sobre la cadena. Es una amina terciaria.'),
    ('Alilpropilcetona', 'Final 2021', 'C=CCC(=O)CCC',
     {0: 1, 1: 2, 2: 3, 3: 4, 5: 5, 6: 6, 7: 7},
     'Nombre <b>radicofuncional</b>: los dos radicales unidos al C=O + «cetona». Alil (–CH₂CH=CH₂) + propil (–CH₂CH₂CH₃) a cada lado del C=O. '
     'Nombre IUPAC: <b>hept-1-en-4-ona</b>.'),
    ('2-Isopropoxibutanal', 'Final 2021', 'CCC(C=O)OC(C)C',
     {3: 1, 2: 2, 1: 3, 0: 4},
     'Butanal: 4 C, el C1 es el CHO (no lleva localizador). En C2 un <b>éter</b>: isopropoxi = –O–CH(CH₃)₂.'),
    ('p-Nitrobenzoato de 2-metilbutilo', 'Final 2021', 'CCC(C)COC(=O)c1ccc(cc1)[N+](=O)[O-]',
     {8: 1, 11: 4, 4: "1'", 2: "2'", 1: "3'", 0: "4'"},
     'Ácido: <b>ácido p-nitrobenzoico</b> (benceno con COOH en C1 y NO₂ en para = C4). Alcohol: <b>2-metilbutilo</b>, cadena de 4 C numerada '
     '<b>desde el C unido al O</b> (1′), con un metil en 2′. Dibuja el nitro como N⁺(=O)O⁻.'),
]

EX2 = [
    ('4-Aminobenzaldehído', '1.er parcial 2021 (resonancia)', 'Nc1ccc(C=O)cc1', {4: 1, 1: 4}, 'El CHO da nombre (benzaldehído) → su C es el C1 del anillo. NH₂ en C4 (= para).'),
    ('Catión 4-aminobencilo', '2.º parcial 2022', '[CH2+]c1ccc(N)cc1', {1: 1, 4: 4}, '<b>Bencilo</b> = C₆H₅–CH₂. Catión: la carga + está en el CH₂.'),
    ('3,3-Dimetilbutan-2-ol', '2.º parcial 2022', 'CC(O)C(C)(C)C', {0: 1, 1: 2, 3: 3, 6: 4}, 'Butano con OH en C2 y dos metilos en C3 (el C3 es cuaternario).'),
    ('(Z)-Pent-2-enonitrilo', '2.º parcial ene. 2022', 'CC/C=C\\C#N', {4: 1, 3: 2, 2: 3, 1: 4, 0: 5}, 'El <b>C del C≡N es el C1</b>. Doble enlace C2=C3. <b>Z</b>: los grupos de más prioridad (CN y CH₂CH₃) al mismo lado.'),
    ('trans-4,4-Dimetil-2-fenilpent-2-eno', '1.er parcial 2021', 'C/C(c1ccccc1)=C/C(C)(C)C', {0: 1, 1: 2, 8: 3, 9: 4, 12: 5},
     '<b>trans</b> se refiere a la <b>cadena principal</b>: C1 y C4 a lados opuestos del doble enlace.'),
    ('Pentano-2,4-diona', '1.er parcial 2021 (sale como «pent-2,4-diona»)', 'CC(=O)CC(C)=O', {0: 1, 1: 2, 3: 3, 4: 4, 5: 5},
     'Dos C=O separados por un CH₂ (1,3-dicarbonilo). Con 2 sufijos se pone «pentano-»: la «o» se mantiene delante de consonante (d).'),
    ('1-Metilciclohexanol', 'Julio 2024', 'CC1(O)CCCCC1', {1: 1}, 'El C que lleva el OH es el C1 y lleva también el metil (C terciario).'),
    ('Ácido (E)-3-(4-hidroxifenil)prop-2-enoico', 'Final 2021 (ácido hidroxicinámico)', 'OC(=O)/C=C/c1ccc(O)cc1', {1: 1, 3: 2, 4: 3},
     '«Cinámico» = ácido 3-fenilprop-2-enoico. El examen da 6 isómeros: OH en o/m/p × E/Z.'),
]

PRAC = [
    ('Ácido 3-hidroxi-4-metilpent-4-enoico', 'OC(=O)CC(O)C(C)=C'),
    ('N,N-Dimetil-3-oxobutanamida', 'CN(C)C(=O)CC(C)=O'),
    ('2-Bromo-1-ciclopentiletan-1-ona', 'BrCC(=O)C1CCCC1'),
    ('Benzoato de terc-butilo', 'CC(C)(C)OC(=O)c1ccccc1'),
    ('3-Etoxi-2,2-dimetilpropanal', 'CCOCC(C)(C)C=O'),
    ('4-Isopropil-3-nitrobenzonitrilo', 'N#Cc1ccc(C(C)C)c([N+](=O)[O-])c1'),
    ('Anhídrido acético propanoico', 'CCC(=O)OC(C)=O'),
    ('(E)-Hex-4-en-1-in-3-ol', 'C#CC(O)/C=C/C'),
    ('N,N-Dietilpropan-2-amina', 'CCN(CC)C(C)C'),
    ('Cloruro de (E)-3-fenilprop-2-enoílo', 'O=C(Cl)/C=C/c1ccccc1'),
    ('2-(4-Hidroxifenil)etan-1-amina', 'NCCc1ccc(O)cc1'),
    ('Etil isobutil cetona', 'CCC(=O)CC(C)C'),
]
PRAC_SOL = ['4 C principales + C=CH₂ en C4; OH en C3.', 'Amida (C1) con los dos metilos sobre el N; cetona en C3 como «oxo».',
            'Etanona: C1 = C=O (lleva el ciclopentil), Br en C2.', 'Ácido benzoico + alcohol terc-butílico.',
            'Propanal: C1 = CHO; C2 cuaternario con 2 CH₃; etoxi en C3.', 'Benzonitrilo: el C del CN es el que manda → C1 del anillo es el que lo lleva.',
            'Un acilo de cada ácido unidos por un O (alfabético: acético antes que propanoico).',
            'Hex: C1≡C2, C4=C5 (E), OH en C3. Los «en» van antes que los «in».', 'Propan-2-amina con dos etilos sobre el N.',
            'Cloruro de cinamoílo.', 'Tiramina. La cadena de etanamina numera desde el C unido al N.',
            'Radicofuncional → IUPAC: 5-metilhexan-3-ona.']


def exbox(n, name, src, smi, num, txt, w=250, h=130):
    big = len(smi) > 30
    if big: w, h = 300, 130
    return f'''<div class="ex"><div class="exl"><div class="nm"><span class="k">{n}</span> {name}</div>
<div class="src3">{src}</div><p>{txt}</p></div><div class="exr">{mol(smi, w, h, num, cg=not big)}</div></div>'''


def html():
    gf = table(['#', 'Grupo', 'Si es el principal (sufijo)', 'Si no (prefijo)', 'Ejemplo'],
               [(a, b, c, d, f'{e}<br>{mol(s, 130, 60, fs=11)}') for a, b, c, d, e, s in GF], 'gf')
    rad = ''.join(f'<div class="rad">{mol(s, 120, 70, fs=11)}<b>{n}</b><br><span>{f}</span></div>' for n, s, f in RAD)
    ex1 = ''.join(exbox(i + 1, *e) for i, e in enumerate(EX))
    ex2 = ''.join(exbox(i + 10, *e, w=220, h=110) for i, e in enumerate(EX2))
    pr = ''.join(f'<li>{n}</li>' for n, _ in PRAC)
    ps = ''.join(f'<div class="ps"><b>{i + 1}.</b> {n}<br>{mol(s, 190, 105, fs=12)}<div class="pn">{c}</div></div>'
                 for i, ((n, s), c) in enumerate(zip(PRAC, PRAC_SOL)))
    return f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>{CSS}
.gf td {{ vertical-align: middle; padding: 0.8mm 2mm; }} .gf svg {{ display: block; }}
.rads {{ display: grid; grid-template-columns: repeat(6, 1fr); gap: 1.5mm; }}
.rad {{ border: 1px solid #ddd; border-radius: 5px; text-align: center; font-size: 8.2pt; padding: 1mm; }}
.rad span {{ color: {MUTE}; }} .rad svg {{ display: block; margin: 0 auto; }}
.ex {{ display: flex; gap: 3mm; border: 1px solid #d8d8d8; border-radius: 6px; padding: 2mm 3mm; margin: 0 0 2.5mm; break-inside: avoid; align-items: center; }}
.exl {{ flex: 1; }} .exl p {{ margin: 1mm 0 0; font-size: 9pt; }} .exr {{ flex: 0 0 auto; }}
.nm {{ font-weight: 700; font-size: 10.5pt; }} .src3 {{ color: {MUTE}; font-size: 8pt; }}
.k {{ display: inline-block; min-width: 5.5mm; height: 5.5mm; line-height: 5.5mm; text-align: center; border-radius: 50%;
     background: {ACC}; color: white; font-size: 8.5pt; margin-right: 1mm; }}
.prl {{ columns: 2; font-size: 10pt; }} .prl li {{ margin: 1.2mm 0; }}
.psg {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 2mm; }}
.ps {{ border: 1px solid #ddd; border-radius: 5px; padding: 1.5mm 2mm; font-size: 8.6pt; break-inside: avoid; }}
.ps svg {{ display: block; margin: 0 auto; }} .pn {{ color: #444; font-size: 8pt; }}
.warn {{ color: #8a5a00; }}
</style></head><body>
<h1>Formulación orgánica rápida</h1>
<div class="sub">Química Orgánica · del <b>nombre</b> a la <b>estructura</b>, que es lo que cae · con todos los nombres de los exámenes que tenemos (1.er parcial 2021, final 2021, 2.º parciales 2022–2023, julio 2024)</div>

<h2>1 · Método en 5 pasos (nombre → estructura)</h2>
<ol>
<li><b>Busca el final del nombre</b> (sufijo): te dice el grupo principal y dónde está el <b>C1</b>. Si es ácido, éster, haluro de ácido, amida, nitrilo o aldehído, ese C <b>es</b> el C1 (no lleva localizador).</li>
<li><b>La raíz te da el n.º de C</b> de la cadena principal: met 1 · et 2 · prop 3 · but 4 · pent 5 · hex 6 · hept 7 · oct 8 · non 9 · dec 10.</li>
<li><b>Dibuja el zigzag y numéralo</b>. Coloca el grupo principal, luego los <b>-en-</b> / <b>-in-</b> con sus localizadores (el número indica el C donde <b>empieza</b>: pent-2-eno = C2=C3).</li>
<li><b>Coloca los prefijos</b> (sustituyentes) en sus C. Lo que va entre paréntesis es un radical complejo que se numera <b>desde su C de unión</b>.</li>
<li><b>Comprueba:</b> cada C con 4 enlaces, cuenta los C del nombre y del dibujo.</li>
</ol>
<div class="box"><b>Nombres antiguos que usa el profesor:</b> el localizador va delante de la raíz → <b>2-propanamina</b> = propan-2-amina · <b>2-penteno</b> = pent-2-eno ·
<b>2-ciclohexenil</b> = ciclohex-2-en-1-il. Y los <b>radicofuncionales</b>: «alil propil cetona», «etil metil éter» → radicales a los lados del grupo.</div>

<h2>2 · Grupos funcionales por prioridad</h2>
{gf}
<p style="font-size:8.8pt;margin:0">Los dobles y triples enlaces <b>no compiten</b>: siempre van como -en-/-in- dentro del nombre. Con dos grupos iguales: -diona, -diol, -dioico (pentano-2,4-<b>d</b>iona, conservando la «o»).</p>

<div class="pb"></div>
<h2>3 · Radicales que salen en los exámenes</h2>
<div class="rads">{rad}</div>

<h2>4 · Benceno: lo justo</h2>
<ul class="plain">
<li><b>o- (orto) = 1,2 · m- (meta) = 1,3 · p- (para) = 1,4.</b> p-nitrobenzoato = NO₂ en el C4 respecto al COO.</li>
<li>Si el benceno lleva el grupo principal, ese C es el <b>C1</b>: <b>fenol</b> (OH), <b>anilina</b> (NH₂), <b>benzaldehído</b> (CHO), <b>ácido benzoico</b> (COOH), <b>benzonitrilo</b> (CN), <b>tolueno</b> (CH₃).</li>
<li>Si el benceno es un sustituyente: <b>fenil</b> (C₆H₅–) o <b>bencil</b> (C₆H₅–CH₂–). ¡No los confundas!</li>
<li>Sin grupo principal (solo alquilos, halógenos, nitro): «…benceno» y se numera para dar los localizadores más bajos (orden alfabético si hay empate).</li>
</ul>

<h2>5 · Trampas típicas</h2>
<ul class="plain">
<li><b>Ésteres:</b> «X-ato de Y-ilo» → X es el <b>ácido</b> (lleva el C=O), Y es el <b>alcohol</b> (va sobre el O). El alcohol se numera desde el C unido al O.</li>
<li><b>Cloruro de …oílo</b> es un haluro de <b>ácido</b> (–COCl), no un cloruro de alquilo.</li>
<li><b>N-etil</b> va sobre el <b>N</b>; <b>2-etil</b> va sobre el C2. En amidas y aminas, mira bien la «N».</li>
<li><b>-al</b> (aldehído, siempre en extremo) vs <b>-ol</b> (alcohol) vs <b>-ona</b> (cetona, nunca en extremo).</li>
<li><b>Prop-1-inil</b> (–C≡C–CH₃) ≠ <b>prop-2-inil</b> (–CH₂–C≡CH, propargilo). Lo mismo con vinil/alil.</li>
<li><b>E/Z:</b> en cada C del doble enlace, el grupo de mayor n.º atómico manda. Z = juntos («zusammen»), E = opuestos. <b>cis/trans</b> mira solo la cadena principal.</li>
<li><b>terc-butil</b> se alfabetiza por la «b»; <b>isopropil</b> por la «i»; di-, tri- no cuentan.</li>
</ul>

<div class="pb"></div>
<h2>6 · Los nombres de los exámenes, resueltos</h2>
<p style="margin:0 0 2mm">Los números pequeños del dibujo son la numeración de la cadena principal (1′, 2′… = numeración del radical o del alcohol del éster).</p>
<p class="nm" style="margin:2mm 0">«Formule los siguientes compuestos» (preguntas de formulación)</p>
{ex1}
<p class="nm" style="margin:3mm 0 2mm">Nombres que aparecen dentro de otras preguntas (tienes que saber dibujarlos para hacer el ejercicio)</p>
{ex2}

<div class="pb"></div>
<h2>7 · Practica: 12 nombres nuevos, estilo examen</h2>
<p>Dibuja la estructura de cada uno. Las soluciones están justo debajo: tápalas.</p>
<ol class="prl">{pr}</ol>
<h2>Soluciones</h2>
<div class="psg">{ps}</div>
<p class="warn" style="font-size:8.5pt">⚠️ Estos 12 son inventados por mí al estilo del examen; no son del profesor. En el examen también hay un apartado de «Nombre los siguientes compuestos»
(estructura → nombre): el método es el mismo al revés (grupo principal → cadena más larga que lo contenga → numerar con el localizador más bajo → prefijos en orden alfabético).</p>
</body></html>'''


if __name__ == '__main__':
    tmp = os.path.join(tempfile.gettempdir(), 'formulacion.html')
    open(tmp, 'w', encoding='utf-8').write(html())
    subprocess.run(['/opt/pw-browsers/chromium', '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
                    '--allow-file-access-from-files', '--print-to-pdf=' + OUT, 'file://' + tmp],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    print('ok', OUT)
