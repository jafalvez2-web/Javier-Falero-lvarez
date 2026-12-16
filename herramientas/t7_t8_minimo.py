"""Lo mínimo de los Temas 7 (Polímeros) y 8 (Metales) para el examen. Estilo sobrio (el de la chuleta de RMN).
python t7_t8_minimo.py  ->  organica/apuntes/T7_T8_lo_minimo.pdf"""
import os, subprocess, tempfile
from rdkit import Chem
from rdkit.Chem import rdDepictor
from rdkit.Chem.Draw import rdMolDraw2D
from rmn_chuleta import CSS, INK, MUTE, ACC

H_ = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(H_), 'organica', 'apuntes', 'T7_T8_lo_minimo.pdf')


def mol(smi, w=190, h=120, fs=13):
    m = Chem.MolFromSmiles(smi)
    rdDepictor.Compute2DCoords(m)
    d = rdMolDraw2D.MolDraw2DSVG(w, h)
    o = d.drawOptions(); o.useBWAtomPalette(); o.bondLineWidth = 1.6; o.padding = 0.1
    o.clearBackground = False; o.fixedFontSize = fs
    d.DrawMolecule(m); d.FinishDrawing()
    s = d.GetDrawingText()
    return s[s.index('<svg'):]


def row(*items, cap=None):
    """Fila de moléculas separadas por texto (flechas, +, ↔)."""
    out = []
    for it in items:
        out.append(f'<span class="op">{it}</span>' if not it.lstrip().startswith('<svg') else f'<span>{it}</span>')
    c = f'<div class="cap">{cap}</div>' if cap else ''
    return f'<div class="row">{"".join(out)}</div>{c}'


def table(head, rows):
    h = ''.join(f'<th>{x}</th>' for x in head)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<table><tr>{h}</tr>{b}</table>'


# Dedo de zinc: esquema propio (tetraedro Zn–2 S(Cys)–2 N(His))
ZN = f'''<svg width="230" height="162" viewBox="0 0 230 162" font-family="Inter, sans-serif" font-size="13">
<g stroke="{INK}" stroke-width="1.6">
<line x1="115" y1="75" x2="55" y2="30"/><line x1="115" y1="75" x2="175" y2="30"/>
<line x1="115" y1="75" x2="55" y2="120" stroke-dasharray="4 3"/><line x1="115" y1="75" x2="175" y2="120" stroke-dasharray="4 3"/></g>
<circle cx="115" cy="75" r="17" fill="#fff" stroke="{ACC}" stroke-width="2"/>
<text x="115" y="80" text-anchor="middle" font-weight="700" fill="{ACC}">Zn²⁺</text>
<g fill="{INK}" text-anchor="middle">
<text x="40" y="24">N (His)</text><text x="190" y="24">N (His)</text>
<text x="40" y="138">S⁻ (Cys)</text><text x="190" y="138">S⁻ (Cys)</text></g>
<text x="115" y="158" text-anchor="middle" fill="{MUTE}" font-size="10.5">4 enlaces de coordinación</text></svg>'''

# Hemo con O2: octaedro (4 N porfirina + His + O2)
FE = f'''<svg width="230" height="160" viewBox="0 0 230 160" font-family="Inter, sans-serif" font-size="13">
<polygon points="40,95 120,115 190,95 110,75" fill="#eef2f2" stroke="#b9c6c7"/>
<g stroke="{INK}" stroke-width="1.6">
<line x1="115" y1="95" x2="115" y2="35"/><line x1="115" y1="95" x2="115" y2="142" stroke-dasharray="4 3"/>
<line x1="115" y1="95" x2="58" y2="95"/><line x1="115" y1="95" x2="172" y2="95"/>
<line x1="115" y1="95" x2="100" y2="80"/><line x1="115" y1="95" x2="132" y2="111"/></g>
<circle cx="115" cy="95" r="15" fill="#fff" stroke="{ACC}" stroke-width="2"/>
<text x="115" y="100" text-anchor="middle" font-weight="700" fill="{ACC}" font-size="12">Fe²⁺</text>
<g fill="{INK}" text-anchor="middle"><text x="115" y="28">O₂</text><text x="115" y="157">N (His de la proteína)</text>
<text x="40" y="99">N</text><text x="188" y="99">N</text><text x="94" y="74">N</text><text x="140" y="126">N</text></g>
<text x="214" y="62" text-anchor="end" fill="{MUTE}" font-size="10.5">porfirina</text></svg>'''

ARR = '<span style="font-size:15pt">⟶</span>'
RES = '<span style="font-size:15pt">⟷</span>'

S = {}
S['pept'] = row(mol('CC(=O)NC', 140, 88), RES, mol('CC([O-])=[NH+]C', 140, 88),
                cap='Resonancia de la amida: el par libre del N se va hacia el C=O. Por eso C–N tiene carácter de doble enlace.')
S['dip'] = row(mol('NCC(=O)O', 130, 90), '+', mol('N[C@@H](C)C(=O)O', 130, 90), ARR,
               mol('NCC(=O)N[C@@H](C)C(=O)O', 210, 100), '+ H₂O',
               cap='Gly + Ala → Gly-Ala (dipéptido). El enlace peptídico es la amida –CO–NH– que se forma (condensación).')
S['h'] = row(mol('CC(C)=O', 120, 95), '+ H⁺', ARR, mol('CC(C)=[OH+]', 130, 95), RES, mol('C[C+](C)O', 130, 95),
             cap='Catálisis ácida (H⁺): el O se protona, la carga + tira de los electrones y el C queda más electrófilo.')
S['zn'] = row(mol('CC(C)=O', 120, 95), '+ Zn²⁺', ARR, mol('CC(C)=[O+][Zn]', 150, 95), RES, mol('C[C+](C)O[Zn]', 150, 95),
              cap='⚠️ Lo mismo con un ion metálico (ácido de Lewis): el Zn²⁺ hace el papel del H⁺. (Carga del Zn omitida en el dibujo.)')
S['oxo'] = row(mol('OC1CCCCO1', 120, 100), '+ H⁺, − H₂O', ARR, mol('[CH+]1CCCCO1', 120, 100), RES, mol('C1=[O+]CCCC1', 120, 100),
               cap='Formación de un glicósido (diapositiva 14): el carbocatión del C anomérico se estabiliza porque el O del anillo le cede su par.')
S['pet'] = row(mol('OC(=O)c1ccc(cc1)C(=O)O', 200, 100), '+', mol('OCCO', 110, 80), ARR, '<b>PET</b> (poliéster) + H₂O')
S['nyl'] = row(mol('OC(=O)CCCCC(=O)O', 200, 90), '+', mol('NCCCCCCN', 200, 90), ARR, '<b>Nylon 6,6</b> (poliamida) + H₂O')
S['kev'] = row(mol('OC(=O)c1ccc(cc1)C(=O)O', 200, 100), '+', mol('Nc1ccc(N)cc1', 150, 100), ARR, '<b>Kevlar</b> (poliamida) + H₂O')

CSS2 = CSS + f'''
.row {{ display: flex; align-items: center; gap: 2mm; flex-wrap: wrap; margin: 1mm 0 0; }}
.row svg {{ display: block; }} .op {{ color: {INK}; font-size: 11pt; }}
.cap {{ color: #444; font-size: 8.6pt; margin: 0 0 3mm; }}
.star {{ color: {ACC}; font-weight: 700; }}
.warn {{ border-left: 3px solid #b5852a; background: #faf6ee; padding: 2.5mm 4mm; margin: 2mm 0 4mm; break-inside: avoid; }}
.figs {{ display: flex; gap: 8mm; align-items: flex-start; }}
.figs > div {{ text-align: center; font-size: 8.6pt; color: #444; }}
'''

html = f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>{CSS2}</style></head><body>
<h1>Temas 7 y 8 · Lo mínimo para el examen</h1>
<div class="sub">Química Orgánica · Polímeros y Metales · sacado de las diapositivas, de las pistas del profesor y de lo que ha caído en exámenes</div>

<div class="box"><b>Prioridades.</b>
<span class="star">★★★</span> enlace peptídico · metales (4 enlaces del Zn, octaedro del Fe) · ión metálico ≈ H⁺ ·
lo de glúcidos que ya ha caído en exámenes (página 3).<br>
<span class="star">★★</span> polímeros de adición/condensación y sus monómeros · nucleótidos · estructura de proteínas.<br>
<span class="star">★</span> el resto (lista de lo que puedes dejar al final).</div>

<h2>1 · El enlace peptídico <span class="star">★★★</span> (lo resaltó el profesor)</h2>
<p>Las proteínas son polímeros de <b>α-aminoácidos</b> unidos por <b>enlaces amida = enlaces peptídicos</b>.
Se forman por <b>condensación</b>: COOH de un aminoácido + NH₂ del siguiente, con pérdida de H₂O.</p>
{S['dip']}
{S['pept']}
<div class="box"><b>Lo que hay que decir del enlace peptídico</b> (diapositiva 34). Todo sale de la resonancia de arriba:
<ol>
<li><b>Carácter parcial de doble enlace C–N</b>: mide 1,32 Å. Está entre el C–N sencillo (1,46 Å) y un doble.</li>
<li><b>Rotación restringida</b> en torno al C–N, porque hay un «doble enlace» parcial.</li>
<li><b>6 átomos en el mismo plano</b>: Cα, C, O, N, H y el Cα siguiente.</li>
<li><b>El N ya no es básico</b>: su par libre está deslocalizado hacia el C=O (igual que en cualquier amida). No se protona como una amina.</li>
</ol></div>
<p><b>Nombres por tamaño:</b> oligopéptido 4–10 aa · péptido hasta 50 · proteína más de 50.</p>
<p>Aminoácidos naturales: son <b>L</b>; en CIP casi todos son <b>S</b> (la cisteína es <b>R</b>, porque el S del CH₂SH tiene prioridad). <i>Esto ha caído (2022).</i></p>
<p><b>Puente disulfuro:</b> –S–S– entre dos <b>cisteínas</b>. Se forma por <b>oxidación</b> de dos –SH.</p>
{table(['Nivel', 'Qué es', 'Qué lo mantiene'], [
    ['Primaria', 'Secuencia de aminoácidos', 'Enlaces peptídicos (+ puentes disulfuro)'],
    ['Secundaria', 'α-hélice y lámina β', 'Puentes de H entre C=O y H–N del esqueleto'],
    ['Terciaria', 'Plegamiento 3D de la cadena: fibrosa o globular', 'Interacciones entre las cadenas laterales'],
    ['Cuaternaria', 'Varias cadenas juntas (ej.: hemoglobina, 4 cadenas)', 'Interacciones entre cadenas'],
])}

<div class="pb"></div>
<h2>2 · Metales en biomoléculas <span class="star">★★★</span> (Tema 8)</h2>
<p><b>Idea base:</b> el ion metálico (M²⁺, con carga +) tiene huecos y <b>acepta pares de electrones</b> de átomos con pares libres:
N (His, porfirina), S (Cys) u O. Esos enlaces se llaman <b>enlaces de coordinación</b>. Por eso «un metal puede formar 4 (o 6) enlaces».</p>
<div class="figs">
<div>{ZN}<br><b>Dedo de zinc</b></div>
<div>{FE}<br><b>Grupo hemo con O₂ (oxihemoglobina)</b></div>
</div>
{table(['Biomolécula', 'Metal', 'Con qué se une / qué hay que saber'], [
    ['<b>Dedos de zinc</b>', 'Zn²⁺', '<b>2 Cys + 2 His → 4 enlaces</b>. Pliega la proteína en un «dedo» que interacciona con el ADN/ARN.'],
    ['<b>Porfirina</b>', 'M²⁺ (Zn²⁺, Fe²⁺)', 'Anillo con 4 N en el hueco central, donde cabe un ion divalente.'],
    ['<b>Hemo</b> (hemoglobina)', 'Fe²⁺', '4 N de la porfirina. Al coger O₂ el Fe²⁺ queda <b>octaédrico (6)</b>: 4 N + His + O₂. '
     'Oxihemoglobina = rojo intenso (arterias); desoxihemoglobina = rojo apagado (venas). Hemoglobina = 4 cadenas, un hemo cada una.'],
    ['<b>Clorofila</b>', 'Mg²⁺', 'Absorbe en el azul-violeta y en el rojo y refleja el verde. La clorofila b tiene CHO donde la a tiene CH₃.'],
    ['<b>Vitamina B12</b>', 'Co²⁺', 'Anillo de <b>corrina</b> (parecido a la porfirina pero menos plano).'],
])}
<p><b>Funciones de los metales</b> (diapositiva 2): estructural · transporte de O₂ · transferencia de electrones ·
<b>catálisis redox y ácido-base</b>. Ejemplos sueltos: bomba Na⁺/K⁺, Ca²⁺ segundo mensajero, fármacos de Pt contra el cáncer.</p>

<h2>3 · La pista de la «catálisis ácida» <span class="star">★★★</span></h2>
<div class="warn">⚠️ <b>Interpretación mía de la pista</b> («catálisis ácida… con un CN2+… dispersión de los electrones hacia la carga positiva»).
Lo más probable es que dijera <b>«Zn²⁺»</b> (zeta-ene dos más). La idea: un ion metálico cataliza igual que el H⁺, porque los dos son
<b>ácidos de Lewis</b> (aceptan electrones). Esto no está desarrollado en las diapositivas: solo pone «funciones catalíticas en procesos ácido-base».
<b>Pregúntaselo a un compañero.</b></div>
{S['h']}
{S['zn']}
<div class="box"><b>Frase para el examen:</b> «El ion metálico (Zn²⁺, Mg²⁺…) se coordina al O del carbonilo igual que un H⁺. La carga positiva
atrae la densidad electrónica del C=O, el carbono queda más deficiente en electrones (más electrófilo) y el nucleófilo lo ataca más fácilmente.»</div>
<p>Otra cosa que encaja con «dispersión de electrones hacia la carga +»: el <b>carbocatión estabilizado por resonancia</b> en la formación de
glicósidos (también es catálisis ácida, con HCl):</p>
{S['oxo']}

<div class="pb"></div>
<h2>4 · Glúcidos: lo que ya ha caído en exámenes <span class="star">★★★</span></h2>
{table(['Pregunta tipo', 'Respuesta'], [
    ['Ciclación de la glucosa', 'El OH del C5 ataca al C=O del C1 → <b>hemiacetal cíclico</b> (piranosa, anillo de 6; furanosa, de 5). '
     'El C1 nuevo es el <b>carbono anomérico</b> → anómeros <b>α</b> y <b>β</b>. Se interconvierten por la forma abierta: <b>mutarrotación</b>.'],
    ['Glicósido', 'Hemiacetal + ROH (H⁺) → <b>acetal = O-glicósido</b>. La parte que no es azúcar (el R) es el <b>aglicón</b>.'],
    ['Disacárido', 'Glicósido en el que el ROH es otro monosacárido (enlace 1,4′…). Es un acetal.'],
    ['¿Reductor?', 'Sí, si le queda un <b>hemiacetal libre</b> (mutarrota y abre a aldehído): maltosa, celobiosa, lactosa. '
     '<b>Sacarosa: NO reductora</b> (los dos C anoméricos están unidos, sin hemiacetal).'],
    ['D-glucosa vs L-glucosa', '<b>Enantiómeros</b> (todos los estereocentros invertidos).'],
])}
{table(['Disacárido', 'Monómeros', 'Enlace', 'Sale de'], [
    ['Maltosa', 'Glc + Glc', '<b>α</b>-1,4′', 'almidón'],
    ['Celobiosa', 'Glc + Glc', '<b>β</b>-1,4′', 'celulosa'],
    ['Lactosa', 'Gal + Glc', 'β-1,4′ (galactosídico)', 'leche'],
    ['Sacarosa', 'Glc + Fru', 'α (Glc) – β (Fru), C1–C2', 'no reductora'],
])}
{table(['Polisacárido', 'Monómero · enlace', 'Lo que lo distingue'], [
    ['<b>Celulosa</b>', 'glucosa · <b>β-1,4</b>', 'Cadenas lineales unidas por puentes de H. No la digerimos.'],
    ['<b>Quitina</b>', '<b>N-acetilglucosamina</b> · β-1,4', 'Exoesqueleto de artrópodos.'],
    ['Almidón: amilosa (≈20 %)', 'glucosa · <b>α-1,4</b>', 'Hélice. Con I₃⁻ da color azul.'],
    ['Almidón: amilopectina (≈80 %)', 'α-1,4 + ramas α-1,6', 'Una rama cada ~25 unidades.'],
    ['Glucógeno', 'α-1,4 + ramas α-1,6', 'Más ramificado: una rama cada ~10.'],
])}

<h2>5 · Ácidos nucleicos <span class="star">★★</span></h2>
<ul class="plain">
<li><b>Nucleósido</b> = base nitrogenada + pentosa, por un <b>enlace N-glicosídico β</b> (C1′–N). <i>Ha caído (2022): es N-glicosídico, no O-.</i></li>
<li><b>Nucleótido</b> = nucleósido + fosfato, en forma de éster en el 5′-OH.</li>
<li><b>Cadena</b>: nucleótidos unidos por <b>enlaces fosfodiéster</b> 3′–5′.</li>
<li><b>Doble hélice</b>: <b>puentes de H</b> entre bases complementarias (A–T, G–C).</li>
<li><b>ADN vs ARN</b>: desoxirribosa + <b>T</b> / ribosa + <b>U</b>.</li>
</ul>

<div class="pb"></div><h2>6 · Polímeros sintéticos <span class="star">★★</span></h2>
{table(['Tipo', 'Cómo se forma', 'Ejemplos'], [
    ['<b>Adición</b>', 'El monómero (un alqueno) se añade a la cadena. No se pierde nada.',
     'Polietileno, poliestireno, PVC (cloruro de vinilo), teflón (CF₂=CF₂), superglue (cianoacrilato).'],
    ['<b>Condensación</b>', 'Se forma un éster o una amida con pérdida de una molécula pequeña (H₂O).',
     'PET (poliéster), nylon 6,6 y kevlar (poliamidas), ácido poliglicólico (suturas biodegradables).'],
])}
<p><b>Condición para condensar:</b> hacen falta dos grupos por monómero (diácido + diol, o diácido + diamina).
Si no, la cadena se para. Ejemplo: el <b>ácido glicólico</b> (HO–CH₂–COOH) lleva los dos grupos en la misma molécula.</p>
<p>La diapositiva 6 pregunta <b>«¿Qué monómeros utilizaríamos?»</b>. Respuestas:</p>
{S['pet']}{S['nyl']}{S['kev']}
<div class="cap">Para sacar los monómeros, «corta» cada enlace éster o amida y devuelve el OH al C=O y el H al O o al N.
⚠️ Lo de nylon y kevlar es razonamiento mío: la diapositiva deja la pregunta sin resolver.</div>

<h2>Lo que puedes dejar</h2>
<ul class="plain" style="color:#444">
<li>Números exactos: 63/37 % y +52,6° de la mutarrotación; distancias en Å; longitudes de onda (nm) de la clorofila; las «~40 cadenas» de la celulosa.</li>
<li>El anexo del Sialil Lewis X y las selectinas. Si acaso, que el Ca²⁺ es clave en la interacción.</li>
<li>Los fármacos de Pt, Au, Tc y Ru; el resto de figuras 3D de proteínas.</li>
<li>La bradiquinina: basta con saber que es un oligopéptido.</li>
</ul>
</body></html>'''

if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    tmp = os.path.join(tempfile.gettempdir(), 't7_t8.html')
    open(tmp, 'w', encoding='utf-8').write(html)
    subprocess.run(['/opt/pw-browsers/chromium', '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
                    '--print-to-pdf=' + OUT, 'file://' + tmp], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    print('ok', OUT)
