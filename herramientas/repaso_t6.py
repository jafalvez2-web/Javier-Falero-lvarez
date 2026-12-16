"""Repaso del Tema 6 con todos los ejercicios (enunciado + solución debajo), en el orden de las diapositivas.
python repaso_t6.py  ->  organica/repaso/Repaso_Tema6_ejercicios_resueltos.pdf"""
import os, subprocess, tempfile
import pymupdf
from rdkit import Chem
from rdkit.Chem import rdDepictor
from rdkit.Chem.Draw import rdMolDraw2D
from rmn_chuleta import CSS, INK, MUTE, ACC

H_ = os.path.dirname(os.path.abspath(__file__))
ORG = os.path.join(os.path.dirname(H_), 'organica')
OUT = os.path.join(ORG, 'repaso', 'Repaso_Tema6_ejercicios_resueltos.pdf')
TMP = os.path.join(tempfile.gettempdir(), 'repaso_t6'); os.makedirs(TMP, exist_ok=True)
S5 = os.path.join(ORG, 'ejercicios', 'SERIE_5.pdf')
EX = lambda n: os.path.join(ORG, 'examenes', n)
F21, E1P, E22E, E22D, E23 = (EX('2021-01-25_final.pdf'), EX('2021-11-11_1er_parcial.pdf'), EX('2022-01-11_2o_parcial.pdf'),
                             EX('2022-12-21_2o_parcial.pdf'), EX('2023-12-20_2o_parcial_eval_continua.pdf'))
T62 = os.path.join(ORG, 'temas_extra', 'Tema_6.2_Acido-Base.pdf')
T63 = os.path.join(ORG, 'temas_extra', 'Tema_6.3_Reacciones.pdf')
T64 = os.path.join(ORG, 'temas_extra', 'Tema_6.4.pdf')
MEC = lambda b, n: os.path.join(ORG, 'apuntes', b, 'mecanismos', n)

_n = [0]


def crop(pdf, page, y0, y1, x0=0.04, x1=0.96, w=560, dpi=170):
    """recorte de una página (fracciones de la página) -> <img>"""
    d = pymupdf.open(pdf); p = d[page - 1]; r = p.rect
    _n[0] += 1; f = os.path.join(TMP, f'c{_n[0]}.png')
    p.get_pixmap(dpi=dpi, clip=pymupdf.Rect(r.width * x0, r.height * y0, r.width * x1, r.height * y1)).save(f)
    return f'<img class="st" src="file://{f}" style="max-width:{w}px">'


def img(path, w=520):
    return f'<img class="mec" src="file://{path}" style="max-width:{w}px">'


def mol(smi, w=150, h=95, fs=13):
    m = Chem.MolFromSmiles(smi)
    if m is None:
        m = Chem.MolFromSmiles(smi, sanitize=False); m.UpdatePropertyCache(strict=False)
    rdDepictor.Compute2DCoords(m)
    d = rdMolDraw2D.MolDraw2DSVG(w, h)
    o = d.drawOptions(); o.useBWAtomPalette(); o.bondLineWidth = 1.5; o.padding = 0.1
    o.clearBackground = False; o.fixedFontSize = fs
    d.DrawMolecule(m); d.FinishDrawing()
    s = d.GetDrawingText()
    return s[s.index('<svg'):]


def row(*items, cap=None):
    out = []
    for it in items:
        if isinstance(it, tuple):           # (smiles, w, h)
            out.append(f'<span>{mol(*it)}</span>')
        elif it.lstrip().startswith('<'):
            out.append(f'<span>{it}</span>')
        else:
            out.append(f'<span class="op">{it}</span>')
    c = f'<div class="cap">{cap}</div>' if cap else ''
    return f'<div class="row">{"".join(out)}</div>{c}'


R, A = '⟷', '⟶'
EQ = '⇌'


def table(head, rows):
    h = ''.join(f'<th>{x}</th>' for x in head)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<table><tr>{h}</tr>{b}</table>'


EJ = []
STAR = {3: '★★★', 2: '★★', 1: '★'}


def E(n, st, title, src, enun, sol):
    EJ.append((n, st, title, src, enun, sol))


SEC = {}


def sec(n, t):
    SEC[n] = t


# =====================================================================================  6.1
sec(1, '6.1 · Resonancia')
E(1, 2, 'Estructuras resonantes y cuál contribuye más', 'Serie 5, n.º 1', crop(S5, 1, 0.15, 0.33), f'''
<p>Regla para elegir la que más contribuye: <b>octetos completos</b> &gt; <b>sin separación de cargas</b> &gt; <b>carga − en el átomo más electronegativo</b>.
En los 9 casos <b>la estructura neutra es la que más contribuye</b> (salvo el anión, que ya está cargado).</p>
{row(('CC(=O)OC',), R, ('CC([O-])=[O+]C',), cap='Éster: el par del O–R entra hacia el C=O.')}
{row(('CC(N)=O',), R, ('CC([O-])=[NH2+]',), cap='Amida: igual, pero esta forma pesa mucho (el N cede mejor que el O): por eso el enlace C–N es casi doble.')}
{row(('C=COC',), R, ('[CH2-]C=[O+]C',), cap='Éter vinílico: par libre junto a un C=C → la carga − va al C terminal.')}
{row(('C=CC(C)=O',), R, ('[CH2+]C=C(C)[O-]',), cap='Enona (C=C conjugado con C=O): la carga − va al O y la + al C terminal. Nunca al revés.')}
{row(('NC#N',), R, ('[NH2+]=C=[N-]',), cap='Cianamida: par del NH₂ hacia el C≡N.')}
{row(('C=CC=COC',), R, ('C=C[CH-]C=[O+]C',), R, ('[CH2-]C=CC=[O+]C',), cap='Dieno con OR: la carga − llega a C3 y a C1.')}
{row(('c1cc[nH]c1',), R, ('[CH-]1C=C[NH+]=C1',), R, ('C1=C[CH-]C=[NH+]1',), cap='Pirrol: el par del N está en el anillo (deslocalizado). Por eso el N del pirrol casi no es básico.')}
{row(('CC(=O)[CH-]C(C)=O',), R, ('CC([O-])=CC(C)=O',), R, ('CC(=O)C=C(C)[O-]',), cap='Anión de la acetilacetona: aquí contribuyen más las dos con la carga − en el O (más electronegativo que el C).')}
{row(('Clc1ccccc1',), R, ('[Cl+]=C1C=CC=C[CH-]1',), R, ('[Cl+]=C1C=C[CH-]C=C1',), cap='Clorobenceno: las dos de Kekulé son las principales. El Cl cede un par (+M) y pone carga − en orto y para.')}
''')

E(2, 2, '¿Qué pares NO son estructuras resonantes?', 'Serie 5, n.º 2', crop(S5, 1, 0.34, 0.585), '''
<p><b>No son resonantes: b) y e).</b> En la resonancia solo se mueven electrones (pares libres y enlaces π); <b>los átomos no se mueven</b>.</p>
<ul class="plain"><li><b>b)</b> El H pasa de un O a otro: son dos moléculas distintas (tautómeros), no formas resonantes.</li>
<li><b>e)</b> But-2-eno y but-1-eno: cambia de sitio un H. Son isómeros.</li>
<li>a) acetato, c) acroleína (+ en el C terminal, − en el O) y d) catión alilo: <b>sí son resonantes</b>.</li></ul>''')

E(3, 2, '¿Cuál contribuye más al híbrido?', 'Serie 5, n.º 3', crop(S5, 1, 0.61, 0.85), '''
<ul class="plain"><li><b>a)</b> La primera (neutra): no hay separación de cargas.</li>
<li><b>b)</b> La segunda: la carga − está sobre el O, más electronegativo que el C (enolato).</li>
<li><b>c)</b> La segunda: la carga − sobre el O, más electronegativo que el N.</li>
<li><b>d)</b> La primera (neutra), sin separación de cargas.</li></ul>''')

E(4, 1, 'Dos formas resonantes con todos los grupos funcionales', 'Serie 5, n.º 4', crop(S5, 2, 0.11, 0.205), f'''
{row(('C/C=C/C=O',), R, ('C[CH+]C=C[O-]',), cap='a) (E)-but-2-enal: el C=O tira de los electrones del C=C (−M).')}
{row(('CN(C)C=C',), R, ('C[N+](C)=C[CH2-]',), cap='b) N,N-dimetilvinilamina: el N empuja su par hacia el C=C (+M).')}
{row(('N/C=C/C=O',), R, ('[NH2+]=CC=C[O-]',), cap='c) (E)-3-aminopropenal: el NH₂ empuja (+M) y el CHO tira (−M). La segunda forma pesa mucho: la carga va del N al O.')}
''')

E(5, 3, 'Formas resonantes del 4-aminobenzaldehído', '1.er parcial 2021, Cuarta', '<p>Represente las formas resonantes más representativas del <b>4-aminobenzaldehído</b>.</p>', f'''
{row(('Nc1ccc(C=O)cc1', 150, 100), R, ('Nc1ccc(C=O)cc1', 150, 100), R, ('[NH2+]=C1C=CC(=C[O-])C=C1', 170, 100))}
<div class="cap">Las dos de Kekulé y la forma «push-pull», que es la más representativa de las cargadas.</div>
<p>El NH₂ es <b>dador (+M)</b> y el CHO es <b>aceptor (−M)</b>. Están en <b>para</b>, así que el par del N llega a través del anillo
hasta el O del aldehído: N⁺= en un extremo y O⁻ en el otro, con todos los átomos con octeto.
Además hay formas intermedias: carga − en orto respecto al NH₂ y carga + en orto respecto al CHO.
<b>Contribuyen más</b> las neutras (Kekulé); de las cargadas, la de N⁺/O⁻ (carga − sobre el O).</p>''')

E(6, 3, 'Resonancia del catión 4-aminobencilo', '2.º parcial dic. 2022, Primera b', '<p>Escriba las estructuras de resonancia del <b>catión 4-aminobencilo</b>.</p>', f'''
{row(('[CH2+]c1ccc(N)cc1', 130, 95), R, ('C=C1[CH+]C=C(N)C=C1', 130, 95), R, ('C=C1C=C[C+](N)C=C1', 130, 95), R, ('C=C1C=CC(=[NH2+])C=C1', 140, 95))}
<p>La carga + del CH₂ se reparte por el anillo: orto (dos posiciones; en el dibujo sale una) y <b>para</b>. En la posición para está el NH₂,
que cede su par y da la forma <b>iminio (=NH₂⁺)</b>. Esa es <b>la que más contribuye</b>: todos los átomos tienen octeto
(el N⁺ tiene 4 enlaces y 8 e⁻; en las otras, un C tiene solo 6 e⁻). Por eso este catión es muy estable.</p>''')

E(7, 3, 'Resonancia del catión tropilio', '2.º parcial 2023, Primera b', crop(E23, 1, 0.215, 0.32), f'''
{row(('[CH+]1C=CC=CC=C1', 120, 100), R, ('C1=C[CH+]C=CC=C1', 120, 100), R, '…', R, cap='La carga + pasa por los 7 carbonos: 7 estructuras.')}
<p>Se dibuja moviendo un doble enlace hacia la carga +: <b>la carga salta de dos en dos carbonos</b> y acaba en los 7.
Las <b>7 estructuras son idénticas</b> y contribuyen igual, así que la carga queda repartida por todo el anillo.
Es un catión muy estable: anillo plano, 6 electrones π (4n + 2), es decir, <b>aromático</b>.
⚠️ Lo de la aromaticidad (4n + 2) es un apunte extra; con las 7 estructuras basta.</p>''')

# =====================================================================================  6.2
sec(8, '6.2 · Ácido-base')
E(8, 2, 'Detectar el error en los mecanismos', 'Diap. 6.2-3', crop(T62, 3, 0.72, 0.99, 0.05, 0.95), '''
<ul class="plain"><li><b>(a)</b> La flecha va al revés: sale del H y va al N. <b>Las flechas salen siempre de los electrones</b>, así que tiene que salir
del par libre del N e ir al H. Además falta la <b>segunda flecha</b>: el par del enlace H–Cl se va al Cl (queda Cl⁻).
En una transferencia de protón siempre hay dos flechas.</li>
<li><b>(b)</b> La primera flecha (del par del N⁻ al H) está bien. La segunda está mal: sale del átomo de H en vez de <b>salir del enlace O–H</b> e ir al O.</li></ul>
<p>⚠️ Las flechas del margen (⇀↽ desiguales) parecen indicar que los dos equilibrios están desplazados a la derecha: ácido fuerte + amina,
y NH₂⁻ (base muy fuerte; pKa NH₃ = 35) + H₂O (pKa 15,7).</p>''')

E(9, 3, '¿NaNH₂ y NaOH desprotonan al acetileno y al fenol?', '1.er parcial 2021, Tercera a (V/F)', '''
<p>Indique si es verdadero o falso y justifique: «Se puede usar las bases NaNH₂ y NaOH para desprotonar tanto al acetileno como al fenol».
Datos de pKa: 10 (fenol); 15,7 (H₂O); 25 (acetileno); 35 (NH₃).</p>''', f'''
<p><b>FALSO.</b> Regla: una base desprotona a un ácido si <b>el ácido que se forma (su ácido conjugado) es más débil</b>, es decir, tiene un pKa mayor.
<b>El equilibrio va hacia el ácido más débil.</b></p>
{table(['Base (pKa del conjugado)', 'Acetileno (25)', 'Fenol (10)'], [
    ['NH₂⁻ (NH₃, 35)', '✔ 35 &gt; 25: sí', '✔ sí'],
    ['OH⁻ (H₂O, 15,7)', '✘ 15,7 &lt; 25: no (equilibrio a la izquierda)', '✔ 15,7 &gt; 10: sí'],
])}
<p><b>Corregida:</b> el NaNH₂ desprotona a los dos; el NaOH solo al fenol.</p>
{row(('C#C', 90, 40), '+', ('[NH2-]', 60, 50), A, ('C#[C-]', 90, 40), '+', ('N', 50, 50), cap='Mecanismo: el par del N⁻ ataca al H y el par del enlace C–H se queda en el C (dos flechas).')}''')

E(10, 2, '¿Qué protón es más ácido? (NH de amina vs NH de amida)', 'Diap. 6.2-10', crop(T62, 10, 0.82, 1.0, 0.0, 0.7), '''
<p><b>El H azul (el de la amida).</b> Para comparar acidez se mira la <b>base conjugada</b>. Si se quita el H de la amida, la carga − del N
se deslocaliza por resonancia hacia el O del C=O (como en el acetato). El anión de la amina tiene la carga localizada en el N.
Más deslocalización → base más estable → ácido más fuerte.</p>''')

E(11, 2, 'Equilibrio sin pKa y protón más ácido de la anfotericina B', 'Diap. 6.2-16', crop(T62, 16, 0.0, 1.0, 0.0, 1.0, w=520), '''
<p><b>Anfotericina B:</b> el más ácido es el <b>H del COOH</b>. El carboxilato reparte la carga entre dos O por resonancia; los OH de alcohol no.</p>
<p>El equilibrio va hacia <b>el lado de la base más estable / el ácido más débil</b>:</p>
<ul class="plain"><li><b>(a) → derecha.</b> Un carbanión (carga − en C) es mucho menos estable que un alcóxido (carga − en O, más electronegativo).</li>
<li><b>(b) → izquierda.</b> El acetato (O⁻ con resonancia) es mucho más estable que el amiduro (N⁻ sin resonancia).</li>
<li><b>(c) → derecha.</b> El fenóxido se estabiliza por resonancia (pKa 10 &lt; 15,7 del H₂O).</li></ul>''')

E(12, 2, 'Fenol + NaOH: ¿y si es etanol?', 'Diap. 6.2-22', crop(T62, 22, 0.0, 0.62, 0.04, 0.96, w=480), '''
<p>El etanol (pKa ≈ 16) es tan ácido como el agua (15,7): el equilibrio <b>no está desplazado</b> (≈ mitad y mitad, algo a la izquierda).
El etóxido no tiene resonancia que lo estabilice. Por eso con NaOH no se forma bien el alcóxido y hay que usar una base más fuerte, <b>NaH</b>.
El fenol sí reacciona porque el fenóxido está estabilizado por resonancia (pKa 10).</p>''')

E(13, 3, 'Acidez del fenol; orden fenol / p-nitrofenol / o-metilfenol', 'Final 2021, Cuarta b', '''
<p>¿Por qué el fenol es especialmente ácido respecto a los alcoholes alifáticos? ¿Cuál será el orden de acidez entre fenol, p-nitrofenol
y o-metilfenol? Justifique la respuesta.</p>''', f'''
{row(('[O-]c1ccccc1', 110, 95), R, ('O=C1C=CC=C[CH-]1', 110, 95), R, ('O=C1C=C[CH-]C=C1', 110, 95), R, ('O=C1[CH-]C=CC=C1', 110, 95),
     cap='Fenóxido: la carga − del O se reparte por el anillo (orto, para y orto).')}
<p>En el alcóxido (CH₃CH₂O⁻) la carga está <b>localizada</b> en el O. En el fenóxido se <b>deslocaliza</b> por resonancia
→ base conjugada más estable → fenol más ácido (pKa 10 frente a ≈ 16).</p>
<p><b>Orden: p-nitrofenol &gt; fenol &gt; o-metilfenol.</b></p>
{row(('O=C1C=CC(=[N+]([O-])[O-])C=C1', 150, 100), cap='p-Nitrofenóxido: la carga − llega a los O del NO₂.')}
<ul class="plain"><li><b>NO₂ en para:</b> atrae electrones (−M y −I). La carga − del fenóxido llega hasta los O del nitro → más deslocalización → más ácido.</li>
<li><b>CH₃:</b> dador (+I). Empuja electrones hacia un anillo que ya tiene carga − → desestabiliza → menos ácido que el fenol.</li></ul>''')

E(14, 2, 'Ordenar ácidos carboxílicos por acidez', 'Serie 5, n.º 6', crop(S5, 2, 0.34, 0.398), '''
<p><b>De más a menos ácido:</b> dicloroacético &gt; cloroacético &gt; bromoacético &gt; fórmico &gt; 2-hidroxietanoico (glicólico) &gt; acético &gt; propanoico.</p>
<ul class="plain"><li>Todos son ácidos carboxílicos (misma resonancia), así que manda el <b>efecto inductivo</b>.</li>
<li>Los halógenos tiran de los electrones (−I): estabilizan el carboxilato. El efecto es <b>aditivo</b> (2 Cl &gt; 1 Cl) y el <b>Cl &gt; Br</b> (más electronegativo).</li>
<li>El OH también es −I, pero más débil que un halógeno.</li>
<li>Los grupos alquilo son dadores (+I) y desestabilizan: fórmico (H) &gt; acético (CH₃) &gt; propanoico (CH₂CH₃).</li></ul>
<p>⚠️ Fórmico (pKa 3,75) y glicólico (3,83) son casi iguales; el resto del orden está claro.</p>''')

E(15, 2, '¿Qué protón en color es más ácido? (COOH vs OH junto a CCl₃)', 'Diap. 6.2-26', crop(T62, 26, 0.86, 1.0, 0.0, 1.0), '''
<p><b>El H rojo (el del COOH).</b> Prioridad de factores (diapositiva): <b>electronegatividad/tamaño &gt; resonancia &gt; inducción</b>.
El carboxilato se estabiliza por resonancia. El alcóxido solo tiene el efecto inductivo del CCl₃, que ayuda, pero es un factor menor que la resonancia.</p>''')

E(16, 3, 'Orden de acidez: fenol, 2-clorociclohexanol y ácidos', '2.º parcial dic. 2022, Primera c', crop(E22D, 1, 0.325, 0.445), '''
<p><b>d &gt; c &gt; a &gt; b</b> (ácido 2-clorociclohexanocarboxílico &gt; ácido ciclohexanocarboxílico &gt; fenol &gt; 2-clorociclohexanol).</p>
<ul class="plain"><li><b>c y d</b> son ácidos carboxílicos: la carga − del carboxilato se reparte entre <b>dos O</b> por resonancia (pKa ≈ 4–5).
En <b>d</b> además el Cl (−I) estabiliza aún más el anión → d &gt; c.</li>
<li><b>a (fenol):</b> también tiene resonancia, pero la carga se reparte por <b>C</b> del anillo, menos electronegativos (pKa 10).</li>
<li><b>b:</b> alcohol, sin resonancia. El Cl ayuda algo (−I), pero sigue siendo el menos ácido (pKa ≈ 14–15).</li></ul>''')

E(17, 2, 'Basicidad: anilina, metilamina y amoniaco', 'Serie 5, n.º 7', '<p>Comparar la basicidad de la anilina, metilamina y amoniaco.</p>', f'''
<p><b>Metilamina &gt; amoniaco &gt; anilina.</b> La basicidad depende de lo disponible que esté el par libre del N.</p>
<ul class="plain"><li><b>CH₃NH₂:</b> el CH₃ es dador (+I) → más densidad en el N → más básica que el NH₃.</li>
<li><b>Anilina:</b> el par del N se deslocaliza por resonancia en el anillo → menos disponible → la menos básica.</li></ul>
{row(('Nc1ccccc1', 100, 90), R, ('[NH2+]=C1C=CC=C[CH-]1', 110, 90), R, ('[NH2+]=C1C=C[CH-]C=C1', 110, 90))}''')

E(18, 2, '¿Cuál es la base más fuerte? (anilinas sustituidas)', 'Final 2021, Cuestión 2', crop(F21, 1, 0.405, 0.515), '''
<p><b>A (p-metoxianilina).</b> El OMe en para es dador (+M): mete densidad en el anillo, así que el par del NH₂ se deslocaliza menos y está más disponible.
<b>B</b> (NO₂, −M): el nitro «se lleva» el par del N → la menos básica. <b>C</b> (Cl, −I): menos básica que la anilina.
Orden: A &gt; C &gt; B.</p>''')

E(19, 3, 'Orden de acidez de Ha, Hb, Hc y Hd', '2.º parcial 2023, Primera c', crop(E23, 1, 0.33, 0.5), '''
<p><b>Hd &gt; Ha &gt; Hb &gt; Hc.</b></p>
<ul class="plain"><li><b>Hd (COOH):</b> el carboxilato reparte la carga entre dos O por resonancia (pKa ≈ 2–5).</li>
<li><b>Ha (OH fenólico):</b> el fenóxido se estabiliza por resonancia en el anillo (pKa ≈ 10).</li>
<li><b>Hb (OH de alcohol):</b> sin resonancia, la carga se queda en el O (pKa ≈ 16).</li>
<li><b>Hc (NH₂):</b> el N es menos electronegativo que el O, así que el anión N⁻ es el menos estable (pKa ≈ 35).</li></ul>''')

# =====================================================================================  6.3
sec(20, '6.3 · Reacciones: energía, intermedios, nucleófilos y electrófilos')
E(20, 1, 'Preguntas cortas de teoría (diagramas de energía)', 'Diap. 6.3-2 a 8 (preguntas tipo, no de examen)', '''
<ol><li>¿Qué diferencia hay entre un intermedio y un estado de transición?</li>
<li>¿Qué es la energía de activación y qué hace un catalizador?</li>
<li>¿Qué paso determina la velocidad en una reacción de varios pasos?</li></ol>''', '''
<ol><li><b>Estado de transición:</b> máximo de energía, no se puede aislar (enlaces a medio formar o romper).
<b>Intermedio:</b> mínimo local entre dos estados de transición; existe un tiempo (carbocatión, intermedio tetraédrico…).</li>
<li><b>Ea</b> = diferencia de energía entre los reactivos y el estado de transición. Un <b>catalizador baja la Ea</b> (otro camino) sin cambiar ΔH ni el equilibrio.</li>
<li>El paso con el <b>estado de transición más alto</b> (paso lento). Ejemplo: la formación del carbocatión.</li></ol>''')

E(21, 3, 'Estabilidad de carbocationes (series A, B y C)', 'Serie 5, n.º 8', crop(S5, 2, 0.437, 0.55), '''
<ul class="plain"><li><b>A:</b> p-nitrobencilo &lt; bencilo &lt; p-metoxibencilo. El OMe dona su par (+M) a la carga +; el NO₂ tira de los electrones (−M) y la desestabiliza.</li>
<li><b>B:</b> vinilo &lt; alilo &lt; difenilmetilo. El vinilo (carga + en un C del C=C) no tiene resonancia; el alilo sí (2 formas); el difenilmetilo
la reparte por dos anillos.</li>
<li><b>C:</b> etilo &lt; isopropilo &lt; terc-butilo (1.º &lt; 2.º &lt; 3.º). Cada alquilo es dador (+I e hiperconjugación).</li></ul>
<div class="box">Cuanto más se deslocalice o compense la carga +, más estable: resonancia &gt; n.º de alquilos.</div>''')

E(22, 2, 'Velocidad SN1 = estabilidad del carbocatión', 'Final 2021, Cuestión 1', crop(F21, 1, 0.27, 0.4), '''
<p><b>Respuesta 3: a &lt; c &lt; b.</b> La SN1 va más rápido cuanto más estable es el carbocatión (difenilmetilo):
con <b>NO₂</b> (−M) se desestabiliza (a, la más lenta); sin sustituyentes (c); con <b>OMe</b> (+M) se estabiliza (b, la más rápida).
(La SN no entra este año, pero la pregunta en realidad es de estabilidad de carbocationes.)</p>''')

E(23, 2, 'Radicales, SN1 racémica, alilo y bencilo', 'Final 2021, Cuestión 3', crop(F21, 1, 0.52, 0.615), '''
<p><b>Verdadera: b).</b></p>
<ul class="plain"><li><b>a) Falsa:</b> el radical terc-butilo (3.º) es <b>más</b> estable que el isopropilo (2.º), igual que en los carbocationes.</li>
<li><b>b) Verdadera:</b> el carbocatión es plano y el metanol puede atacar por las dos caras → mezcla racémica.</li>
<li><b>c) Falsa:</b> el alilo y el bencilo se estabilizan por <b>resonancia</b>, no por hiperconjugación.</li></ul>''')

E(24, 2, 'Nucleófilos o electrófilos; orden de nucleofilia', 'Serie 5, n.º 9 y 10', crop(S5, 2, 0.55, 0.73), '''
<p><b>Nucleófilos</b> (tienen un par de electrones que pueden dar, a menudo con carga −): HO⁻, CN⁻, H₂O, NH₃, H₃C⁻, I⁻.</p>
<p><b>Electrófilos</b> (les faltan electrones o tienen un orbital vacío): Br⁺, AlCl₃ (Al con 6 e⁻), Ag⁺, H₃C⁺, H₂C: (carbeno: C con solo 6 e⁻).</p>
<p><b>Nucleofilia: opción 1, I⁻ &gt; Br⁻ &gt; Cl⁻ &gt; F⁻</b> (en disolventes próticos). El I⁻ es más grande y polarizable y está menos solvatado.</p>''')

E(25, 2, '¿Cómo sabemos que hay un centro electrófilo?', 'Diap. 6.3-15', crop(T63, 15, 0.6, 1.0, 0.15, 0.85, w=430), '''
<p>El <b>C=O está polarizado</b>: el O es más electronegativo y se queda con la densidad electrónica, así que el C queda con <b>δ+</b>.
Se ve con la forma resonante C⁺–O⁻. Además, en el cloruro de ácido el Cl también tira de los electrones (−I), y el C es aún más electrófilo.</p>''')

E(26, 3, '¿Qué grupos (1, 2, 3) atacaría un nucleófilo?', '2.º parcial dic. 2022, Primera a', crop(E22D, 1, 0.17, 0.295), '''
<p><b>1 y 3.</b></p>
<ul class="plain"><li><b>1 (C–Br):</b> el Br es más electronegativo → C δ+, y el Br⁻ es buen grupo saliente (sustitución nucleófila).</li>
<li><b>3 (C=O de la cetona):</b> C δ+ por la polarización del C=O → adición nucleófila.</li>
<li><b>2 (C=C):</b> no. Es rico en electrones (nube π): es un <b>nucleófilo</b> y lo atacan los electrófilos, no los nucleófilos.</li></ul>''')

E(27, 1, 'Indica de qué tipo son las reacciones', 'Serie 5, n.º 16', crop(S5, 4, 0.1, 0.465, w=420), '''
<ol><li>Acetato + CH₃I → acetato de metilo + I⁻: <b>sustitución</b> (el I sale y entra el acetato).</li>
<li>Epóxido + H₂O → diol: <b>apertura del epóxido</b> (sustitución nucleófila: el O del anillo hace de grupo saliente). ⚠️ En algún sitio la llaman adición.</li>
<li>2-Bromopentano + OH⁻ → pent-2-eno + H₂O + Br⁻: <b>eliminación</b> (sale HBr y se forma un C=C).</li>
<li>But-1-eno + H₂S → butano-1-tiol: <b>adición</b> (dos moléculas dan una).</li>
<li>tBuBr + EtOH → tBuOEt + HBr: <b>sustitución</b> (SN1).</li>
<li>Benceno + Br₂/FeBr₃ → bromobenceno: <b>sustitución electrófila aromática</b>.</li></ol>''')

# =====================================================================================  6.4
sec(28, '6.4 · SNAc y derivados de ácido')
E(28, 3, 'Mecanismo de la SNAc con un ejemplo', '2.º parcial 2023, Primera a', '<p>Detalle el mecanismo de la Sustitución Nucleofílica Acílica utilizando un ejemplo.</p>', f'''
<p><b>Dos pasos: adición y eliminación.</b> (1) El nucleófilo ataca al C del C=O; el par π sube al O → <b>intermedio tetraédrico</b>.
(2) El par del O⁻ baja, se regenera el C=O y <b>sale el grupo saliente</b> (Z⁻). El resultado es que se sustituye Z por Nu.</p>
{img(MEC('bloque1_SNAc', 'org1_snac_general.png'), 430)}
<p><b>Ejemplo:</b> cloruro de acetilo + metóxido → acetato de metilo + Cl⁻.</p>
{img(MEC('bloque1_SNAc', 'org1_ej_cloruro_metoxido.png'), 560)}
<div class="box">Reactividad: cloruro &gt; anhídrido &gt; éster &gt; amida, según lo bueno que sea el grupo saliente (Cl⁻ el mejor, NH₂⁻ el peor).
Solo se puede «bajar» en reactividad; para subir (ácido → cloruro) hace falta SOCl₂.</div>''')

E(29, 3, 'Cloruro de ácido vs aldehído frente a un nucleófilo', 'Final 2021, Cuestión 9', crop(F21, 2, 0.44, 0.55), f'''
<p><b>Respuesta B:</b> los cloruros de ácido tienen grupo saliente (Cl⁻) y los aldehídos no. Los dos forman el intermedio tetraédrico (por eso C es falsa).
En el aldehído tendría que salir H⁻ (o R⁻ en una cetona), que son bases fortísimas y no salen. Por eso el aldehído da <b>adición</b> y el cloruro <b>sustitución</b>.</p>
{img(MEC('bloque1_SNAc', 'org1_no_aldehido.png'), 400)}''')

E(30, 3, 'Diferencia entre SNAc y adición nucleófila (con mecanismos)', 'Final 2021, Cuarta a', '''
<p>¿Qué diferencia existe entre las reacciones de Sustitución Nucleófila Acílica y las de Adición Nucleófila? Mostrar el mecanismo para cada tipo
de reacción con un ejemplo.</p>''', f'''
<p>Las dos empiezan igual: el Nu ataca al C=O y se forma el intermedio tetraédrico. La diferencia está en el <b>segundo paso</b>:</p>
<ul class="plain"><li><b>SNAc</b> (derivados de ácido, con grupo saliente Z): el C=O se regenera y <b>sale Z⁻</b> → producto de <b>sustitución</b>.
Ejemplo: el del ejercicio 28 (CH₃COCl + CH₃O⁻).</li>
<li><b>Adición nucleófila</b> (aldehídos y cetonas, sin grupo saliente): el alcóxido <b>se protona</b> → producto de <b>adición</b>.
Ejemplo: hidratación de la acetona en medio ácido.</li></ul>
{row(('CC(C)=O', 90, 80), '+ H⁺', A, ('CC(C)=[OH+]', 100, 80), '+ H₂O', A, ('CC(C)([OH2+])O', 100, 90), A, ('CC(C)(O)O', 100, 90), '+ H⁺',
     cap='Adición (catálisis ácida): 1) se protona el O; 2) el H₂O ataca al C; 3) Int. prot.: sale H⁺ → hidrato (gem-diol).')}''')

E(31, 2, 'SNAc con catálisis ácida: síntesis de la aspirina', 'Diap. 6.4-4 (lo pidió en clase)', '''
<p>Escriba el mecanismo de la reacción del ácido salicílico con anhídrido acético catalizada por H⁺.</p>''', f'''
<p>El H⁺ protona el O del C=O del anhídrido: el C queda <b>más electrófilo</b> y lo puede atacar un nucleófilo débil (el OH del fenol).
Después vienen el intermedio tetraédrico, el Int. prot., la salida del ácido acético y la desprotonación.</p>
{img(MEC('bloque1_SNAc', 'org1_aspirina_acida.png'), 480)}''')

E(32, 3, 'Completar el esquema (A–G)', 'Serie 5, n.º 21', crop(S5, 5, 0.458, 0.645, w=480), f'''
{img(os.path.join(ORG, 'apuntes', 'ejercicios', 'mecanismos', 'ej21_esquema.png'), 600)}
{table(['Letra', 'Respuesta', 'Por qué'], [
    ['A', 'NH₃ (2 eq)', 'cloruro → amida (SNAc; el 2.º NH₃ hace de base)'],
    ['B', 'H₂O', 'cloruro → ácido (hidrólisis)'],
    ['C', 'CH₃CH₂CH(CH₃)COO⁻ Na⁺', 'cloruro + carboxilato → anhídrido'],
    ['D', 'CH₃CH₂CH(CH₃)COCl', 'ácido + SOCl₂ → cloruro (para «subir» hace falta SOCl₂)'],
    ['E', 'NH₃', 'cloruro → amida'],
    ['F', 'butan-2-ol', 'anhídrido + alcohol → éster'],
    ['G', '2-metilbutanamida', 'amida (también sale del éster con NH₃)'],
])}''')

E(33, 3, 'Esquema del ácido 2-ciclopropilbutanoico (A–E)', 'Serie 5, n.º 22', crop(S5, 5, 0.645, 0.9, w=440), f'''
{table(['Letra', 'Reactivo', 'Producto'], [
    ['A', 'CH₃OH / H⁺ (esterificación de Fischer)', 'éster metílico'],
    ['B', 'NaOH (ácido-base)', 'carboxilato'],
    ['C', '2-metilbutan-1-ol / H⁺ (Fischer)', 'éster del 2-metilbutilo'],
    ['D', 'LiAlH₄, luego H₃O⁺ (reducción)', 'alcohol primario (2-ciclopropilbutan-1-ol)'],
    ['E', 'SOCl₂', 'cloruro de ácido'],
])}
<p>⚠️ <b>D:</b> el NaBH₄ no reduce ácidos carboxílicos; hace falta LiAlH₄. Revisa si tu profesor lo dio así (Tema 6.7, reducción).
Para A y C también vale ir por el cloruro (E) y añadir después el alcohol.</p>''')

E(34, 3, 'Cloruro de ácido + amina: ¿amida o imina?', 'Repaso del profesor (18 b)', '''
<p>¿Qué se obtiene al tratar cloruro de acetilo con metilamina (2 eq)? ¿Y si en vez del cloruro fuera acetaldehído?</p>''', f'''
<p><b>Cloruro + amina → amida (SNAc)</b>, porque hay grupo saliente (Cl⁻). El 2.º equivalente de amina recoge el HCl.</p>
{img(MEC('bloque1_SNAc', 'org1_cl_amina1.png'), 520)}
<p><b>Aldehído o cetona + amina primaria → imina</b> (adición y luego eliminación de H₂O), porque no hay grupo saliente.
Truco: si el C=O lleva Cl, OR, OCOR… → SNAc. Si lleva H o C → adición (imina con aminas).</p>
{row(('CC=O', 70, 70), '+', ('CN', 50, 60), A, ('C/C=N/C', 90, 70), '+ H₂O')}''')

E(35, 2, 'Acetato de etilo → acetoacetato de etilo', 'Serie 5, n.º 18 a (lo corrigió el profesor)', crop(S5, 4, 0.58, 0.72, w=480), f'''
<p><b>Reactivos: 1) NaOH (base), 2) CH₃COCl.</b> La base quita un H del CH₃ unido al C=O (H en α) → <b>enolato</b>. El C⁻ del enolato ataca al cloruro de acetilo
(SNAc) → intermedio tetraédrico → sale Cl⁻ → β-cetoéster.</p>
{img(os.path.join(ORG, 'apuntes', 'ejercicios', 'mecanismos', 'org_18a_profe.png'), 520)}
<p><b>Autocondensación (Claisen):</b> con EtO⁻/EtOH y sin cloruro, el enolato ataca a <b>otra molécula de acetato de etilo</b> y sale EtO⁻.
Se llega al mismo producto. ⚠️ No está en las diapositivas: lo comentó el profesor en el repaso.</p>''')

E(36, 3, 'Anhídridos: ¿quién ataca? (paracetamol y aspirina)', 'Diap. 6.4-7 y 8 + repaso del profesor', '''
<p>a) El p-aminofenol reacciona con anhídrido acético y da paracetamol (N-acetilado). ¿Por qué ataca el N y no el O?<br>
b) El ácido salicílico reacciona con anhídrido acético y da aspirina. ¿Por qué ataca el OH del fenol y no el del COOH?</p>''', f'''
<p><b>a)</b> Ataca el <b>NH₂</b>: el N es <b>menos electronegativo</b> que el O, retiene peor su par y es mejor nucleófilo → amida (paracetamol).</p>
{row(('Nc1ccc(O)cc1', 110, 90), '+ Ac₂O', A, ('CC(=O)Nc1ccc(O)cc1', 150, 90), '+ AcOH')}
<p><b>b)</b> Ataca el <b>OH del fenol</b>: los pares del O del COOH están <b>deslocalizados por resonancia</b> con su C=O, menos disponibles → éster (aspirina).</p>
{img(MEC('bloque1_SNAc', 'org1_aspirina.png'), 460)}''')

E(37, 2, '¿Qué compuesto se hidroliza para dar los productos?', 'Final 2021, Cuestión 4', crop(F21, 1, 0.617, 0.8), '''
<p><b>C (el anhídrido mixto).</b> Al hidrolizarlo, el H₂O rompe el enlace C(=O)–O–C(=O) y salen los dos ácidos: ácido 4-metilbenzoico y ácido bromoacético.</p>
<ul class="plain"><li><b>A</b> daría ácido (4-metilfenil)acético, no el benzoico.</li>
<li><b>B</b> es una imida (lleva N): saldría además NH₄⁺, y las amidas se hidrolizan muy mal.</li></ul>''')

sec(38, '6.4 · Adición a alquenos')
E(38, 3, 'Vinilciclohexano + HBr', '2.º parcial 2023, Segunda a', crop(E23, 1, 0.555, 0.68, w=360), f'''
{row(('C=CC1CCCCC1', 100, 85), '+ HBr', A, ('C[CH+]C1CCCCC1', 110, 85), A, ('CC[C+]1CCCCC1', 110, 85), '+ Br⁻', A, ('CCC1(Br)CCCCC1', 110, 85),
     cap='1) El C=C ataca al H del HBr (Markovnikov: el H va al CH₂) → carbocatión 2.º. 2) Transposición 1,2 de hidruro: el H del C del anillo salta → carbocatión 3.º, más estable. 3) Ataca el Br⁻.')}
<p><b>Producto mayoritario: 1-bromo-1-etilciclohexano</b> (con transposición).
Minoritario, sin transposición: (1-bromoetil)ciclohexano.</p>
{row(('CC(Br)C1CCCCC1', 110, 85), cap='Minoritario.')}
<p>Claves: Markovnikov (el H⁺ va al C con más H) y <b>los carbocationes se transponen si así pasan a uno más estable</b> (2.º → 3.º).
⚠️ Las diapositivas no hablan de transposiciones, pero esta pregunta salió en el examen.</p>''')

E(39, 2, '¿La adición electrófila a alquenos es regioselectiva?', '1.er parcial 2021, Tercera b (V/F)', '''
<p>Indique si es verdadero o falso y justifique con un ejemplo: «Las reacciones de adición electrófila a alquenos son regioselectivas».</p>''', f'''
<p><b>VERDADERO</b> (para alquenos asimétricos). Siguen la <b>regla de Markovnikov</b>: el H se une al C del doble enlace que tiene más H,
porque así se forma el carbocatión más estable.</p>
{row(('CC=C', 70, 70), '+ HBr', A, ('C[CH+]C', 80, 70), '+ Br⁻', A, ('CC(C)Br', 80, 70), cap='Propeno + HBr → 2-bromopropano (mayoritario, vía carbocatión 2.º). El 1-bromopropano saldría vía un carbocatión 1.º, mucho menos estable.')}''')

E(40, 3, 'Alqueno → alcohol terciario (hidratación)', 'Serie 5, n.º 18 b (repaso del profesor)', crop(S5, 4, 0.72, 0.785, w=380), f'''
<p><b>Reactivos: H₂O con un ácido (H₂SO₄ diluido; en la práctica, H₃O⁺).</b></p>
{row(('CCC1=CCCCCC1', 100, 90), '+ H₃O⁺', A, ('CC[C+]1CCCCCC1', 100, 90), '+ H₂O', A, ('CCC1([OH2+])CCCCCC1', 110, 95), '+ H₂O', A, ('CCC1(O)CCCCCC1', 100, 95), '+ H₃O⁺',
     cap='1) El C=C ataca al H del H₃O⁺ → carbocatión 3.º. 2) El H₂O ataca al C⁺. 3) Int. prot.: otra molécula de H₂O quita el H⁺ (se regenera el catalizador).')}
<p><b>Mayoritario: 1-etilcicloheptan-1-ol</b> (vía el carbocatión <b>3.º</b>). <b>Minoritario: 2-etilcicloheptan-1-ol</b> (vía el carbocatión 2.º).
Es <b>regioselectiva (Markovnikov)</b> y reversible: la reacción inversa es la deshidratación.</p>
{row(('CCC1CCCCCC1O', 100, 90), cap='Minoritario.')}''')

sec(41, '6.4 · Adición al grupo carbonilo')
E(41, 2, 'Formación de un acetal', 'Diap. 6.4-28 (ejercicio tipo)', '<p>Escriba el mecanismo de la reacción del etanal con exceso de metanol en medio ácido.</p>', f'''
{row(('CC=O', 60, 70), '+ H⁺', A, ('CC=[OH+]', 75, 70), '+ CH₃OH', A, ('CC(O)[OH+]C', 90, 80), '−H⁺', A, ('CC(O)OC', 90, 80), cap='Parte 1 → <b>hemiacetal</b> (es una adición nucleófila).')}
{row(('CC(OC)[OH2+]', 90, 80), '−H₂O', A, ('C[CH+]OC', 80, 70), R, ('CC=[O+]C', 80, 70), '+ CH₃OH, −H⁺', A, ('CC(OC)OC', 90, 80), cap='Parte 2: se protona el OH, sale H₂O, el catión se estabiliza por resonancia con el O, entra el 2.º CH₃OH → <b>acetal</b> (1,1-dimetoxietano).')}
<p>Hemiacetal: el C lleva un OH y un OR. Acetal: lleva dos OR. Todo es reversible: con exceso de H₂O y H⁺ el acetal se hidroliza.</p>''')

E(42, 3, 'Ciclación de un azúcar: hemiacetal, glicósido y aglicón', '2.º parcial ene. 2022, Tercera a', '''
<p>¿A qué tipo de reacción pertenecería la ciclación de un azúcar para formar un hemiacetal? Explicar cómo ocurre. ¿Resulta más de un producto?
¿Qué diferencia hay entre un hemiacetal y un glicósido? ¿Qué es el aglicón?</p>''', f'''
<p><b>Tipo:</b> <b>adición nucleófila</b> intramolecular al C=O. El OH del C5 de la glucosa ataca al C1 (C=O del aldehído) y se forma un
<b>hemiacetal cíclico</b> de 6 eslabones (piranosa), sin tensión de anillo y estable.</p>
{row(('OC[C@@H](O)[C@@H](O)[C@H](O)[C@@H](O)C=O', 200, 100), EQ, ('OC[C@H]1O[C@H](O)[C@H](O)[C@@H](O)[C@@H]1O', 150, 110), '+', ('OC[C@H]1O[C@@H](O)[C@H](O)[C@@H](O)[C@@H]1O', 150, 110),
     cap='D-glucosa abierta ⇌ α- y β-D-glucopiranosa.')}
<p><b>¿Más de un producto?</b> Sí: el C1 pasa a ser un estereocentro nuevo (<b>carbono anomérico</b>), así que salen <b>dos anómeros, α y β</b>
(el OH del C1 hacia un lado u otro). Se interconvierten pasando por la forma abierta: <b>mutarrotación</b>.</p>
<p><b>Hemiacetal vs glicósido:</b> el hemiacetal tiene en el C1 un <b>OH y un OR</b> (C=O + 1 alcohol). El <b>glicósido es un acetal</b>: el C1 lleva
<b>dos OR</b> (hemiacetal + otro alcohol, con H⁺ y pérdida de H₂O). El glicósido ya no mutarrota.</p>
<p><b>Aglicón:</b> la parte del glicósido que no es azúcar (el R del alcohol que se unió al C1).</p>''')

E(43, 2, 'Disacárido: tipo de unión y acetal/hemiacetal', '2.º parcial dic. 2022, Tercera d', crop(E22D, 1, 0.675, 0.82, w=520), '''
<p>Los dos anillos se unen por un <b>enlace glicosídico α(1→4)</b>: el C1 (anomérico) del anillo A, con el enlace hacia abajo (axial), está unido por un O al C4 del anillo B.</p>
<ul class="plain"><li><b>Anillo A: acetal.</b> Su C1 lleva el O del anillo y el O del enlace glicosídico (dos OR).</li>
<li><b>Anillo B: hemiacetal.</b> Su C1 conserva un OH libre: puede abrirse, mutarrotar y es <b>reductor</b>.</li></ul>''')

E(44, 3, 'Disacáridos A y B', '2.º parcial 2023, Tercera b', crop(E23, 2, 0.122, 0.35, 0.04, 0.96), '''
<ul class="plain"><li><b>A = maltosa:</b> dos glucosas unidas por un enlace <b>α(1→4)</b> (en Haworth, el O del C1 del primer anillo va <b>hacia abajo</b> = α).</li>
<li><b>B = lactosa:</b> <b>β(1→4)</b> (el O del C1 va <b>hacia arriba</b> = β). El primer anillo es una galactosa (OH del C4 hacia arriba).</li>
<li>En los dos: el <b>anillo de la izquierda es un acetal</b> (su C1 forma el enlace glicosídico) y el <b>de la derecha es un hemiacetal</b>
(OH libre en el C1) → los dos son reductores.</li></ul>
<p>⚠️ Basta con decir el tipo de enlace (α o β, 1→4) y acetal/hemiacetal; el nombre es un extra.</p>''')

E(45, 3, 'Ciclohexanona + CH₃NH₂', 'Final 2021, Cuestión 10', crop(F21, 2, 0.555, 0.79, w=380), f'''
<p><b>B (la imina).</b> Una amina primaria más una cetona da una <b>imina</b> (C=N) y H₂O.</p>
{row(('O=C1CCCCC1', 80, 80), '+ CH₃NH₂', A, ('[O-]C1(CCCCC1)[NH2+]C', 100, 85), '→ Int. prot.', ('OC1(CCCCC1)NC', 100, 85), '+H⁺', A, ('[OH2+]C1(CCCCC1)NC', 100, 85))}
{row('−H₂O', A, ('C[NH+]=C1CCCCC1', 100, 80), '−H⁺', A, ('CN=C1CCCCC1', 100, 80),
     cap='1) Ataca el N y se forma el intermedio tetraédrico. 2) Int. prot. → carbinolamina. 3) Se protona el OH y sale H₂O → ion iminio. 4) Se pierde H⁺ → imina.')}''')

E(46, 3, 'Acetona + anilina / H⁺; ¿por qué no en medio muy ácido?', 'Serie 5, n.º 19 b y 20', crop(S5, 5, 0.112, 0.455, w=440), f'''
<p><b>19 b:</b> igual que en el ejercicio 45: sale la <b>imina</b> + H₂O.</p>
{row(('CC(C)=O', 70, 70), '+', ('Nc1ccccc1', 90, 70), EQ, ('CC(C)=Nc1ccccc1', 130, 80), '+ H₂O')}
<p><b>20:</b> con mucho ácido la amina se protona (R–NH₃⁺): <b>pierde su par libre</b> y deja de ser nucleófilo, así que no puede atacar al C=O.
Hace falta un medio <b>ligeramente ácido</b>: suficiente H⁺ para protonar el OH (que salga como H₂O), pero dejando amina libre.</p>
{row(('[NH3+]C', 60, 60), cap='Metilamonio: sin par libre, no ataca.')}''')

sec(47, '6.4 · SEAr y redox')
E(47, 3, 'Benceno → propiofenona (acilación de Friedel-Crafts)', 'Serie 5, n.º 18 d (repaso del profesor)', crop(S5, 4, 0.862, 0.935, w=340), f'''
<p><b>Reactivos: CH₃CH₂COCl + AlCl₃.</b></p>
{row(('CCC(=O)Cl', 80, 70), '+ AlCl₃', A, ('CC[C+]=O', 80, 70), R, ('CCC#[O+]', 80, 70), '+ AlCl₄⁻',
     cap='1) El AlCl₃ (ácido de Lewis) arranca el Cl⁻ → ion acilio (el electrófilo, «R⁺» en clase), estabilizado por resonancia.')}
{row(('c1ccccc1', 70, 70), '+ acilio', A, ('CCC(=O)C1C=CC=C[CH+]1', 110, 85), '+ AlCl₄⁻', A, ('CCC(=O)c1ccccc1', 110, 80), '+ HCl + AlCl₃',
     cap='2) El anillo (nube π) ataca al C⁺ → ion arenio (carga + repartida en orto y para, 3 formas). 3) El AlCl₄⁻ quita el H⁺ y vuelve la aromaticidad.')}
<p>Es una <b>sustitución</b> (no adición) porque al final se recupera el anillo aromático, que es muy estable.</p>''')

E(48, 2, 'Estados de oxidación', 'Serie 5, n.º 17', crop(S5, 4, 0.47, 0.575, w=440), '''
<p>Se mira el C que lleva el grupo funcional (H = +1, O = −2):</p>
<p><b>Etano (−3) &lt; etanol (−1) &lt; etanal (+1) &lt; ácido acético (+3).</b></p>
<p>Cada paso es una oxidación: alcano → alcohol → aldehído → ácido (más enlaces C–O, menos enlaces C–H).</p>''')

E(49, 1, 'Apertura de un epóxido', 'Serie 5, n.º 16 (2.ª reacción); diap. 6.4-44', '<p>Mecanismo de la apertura de un epóxido con H₂O en medio ácido (en el dibujo, el ejemplo de clase con ciclopenteno; con ciclohexeno es igual).</p>', f'''
{img(MEC('bloque5_redox', 'org5_apertura.png'), 430)}
<p>1) Se protona el O del epóxido. 2) El H₂O ataca por la cara <b>opuesta</b> al C–O. 3) Int. prot. → diol <b>trans</b> (anti). El H₂O puede atacar a cualquiera de los dos C → mezcla racémica del diol trans.</p>''')

# ===================================================================================== HTML
TOP3 = [n for n, st, *_ in EJ if st == 3]

CSS2 = CSS + f'''
.ej {{ margin: 0 0 6mm; }}
.ejh {{ display: flex; align-items: baseline; gap: 2.5mm; border-bottom: 1px solid #d8d8d8; padding-bottom: 1mm; margin-bottom: 2mm;
        break-after: avoid; }}
.num {{ font-weight: 700; font-size: 12pt; }} .tit {{ font-weight: 650; font-size: 10.6pt; }}
.src {{ color: {MUTE}; font-size: 8.4pt; margin-left: auto; white-space: nowrap; }}
.st3 {{ color: #b3261e; font-weight: 700; }} .st2 {{ color: {ACC}; font-weight: 700; }} .st1 {{ color: {MUTE}; font-weight: 700; }}
.enun {{ margin: 0 0 2mm; break-inside: avoid; }}
img.st {{ display: block; margin: 1mm 0; border: 1px solid #eee; width: 100%; height: auto; }}
img.mec {{ display: block; margin: 1mm 0 2mm; width: 100%; height: auto; }}
.sol {{ border-left: 3px solid {ACC}; background: #f7f9f9; padding: 2mm 4mm 1mm; }}
.sol > .lab {{ font-weight: 700; color: {ACC}; font-size: 8.6pt; letter-spacing: .5px; margin-bottom: 1mm; }}
.sol p {{ margin: 1mm 0 2mm; }}
.row {{ display: flex; align-items: center; gap: 1.5mm; flex-wrap: wrap; margin: 1mm 0 0; break-inside: avoid; }}
.row svg {{ display: block; }} .op {{ font-size: 10.5pt; }}
.cap {{ color: #444; font-size: 8.4pt; margin: 0 0 2.5mm; }}
h2.sec {{ break-before: page; }}
'''

parts = []
for n, st, title, src, enun, sol in EJ:
    if n in SEC:
        parts.append(f'<h2 class="sec">{SEC[n]}</h2>')
    parts.append(f'''<div class="ej"><div class="ejh"><span class="num">{n}</span><span class="st{st}">{STAR[st]}</span>
<span class="tit">{title}</span><span class="src">{src}</span></div>
<div class="enun">{enun}</div>
<div class="sol"><div class="lab">SOLUCIÓN</div>{sol}</div></div>''')

html = f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>{CSS2}</style></head><body>
<h1>Tema 6 · Todos los ejercicios resueltos</h1>
<div class="sub">Química Orgánica · repaso del 2.º parcial · en el orden de las diapositivas (6.1 → 6.4) · Serie 5, diapositivas y exámenes 2021–2023</div>
<div class="box"><b>Cómo usarlo si solo tienes un día:</b><br>
<span class="st3">★★★</span> <b>Hazlos tú</b> (tapa la solución): son tipo examen o ya han caído. Son {len(TOP3)}: {', '.join(map(str, TOP3))}.<br>
<span class="st2">★★</span> Intenta pensar la respuesta en 1 minuto y lee la solución.<br>
<span class="st1">★</span> Solo léelos.<br>
⚠️ = no está en las diapositivas, o es interpretación mía.</div>
{table(['Bloque', 'Ejercicios', '★★★'], [
    ['6.1 Resonancia', '1–7', '5, 6, 7'],
    ['6.2 Ácido-base', '8–19', '9, 13, 16, 19'],
    ['6.3 Intermedios, Nu y E', '20–27', '21, 26'],
    ['6.4 SNAc y derivados', '28–37', '28, 29, 30, 32, 33, 34, 36'],
    ['6.4 Alquenos', '38–40', '38, 40'],
    ['6.4 Carbonilo', '41–46', '42, 44, 45, 46'],
    ['6.4 SEAr y redox', '47–49', '47'],
])}
{''.join(parts)}
</body></html>'''

if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    tmp = os.path.join(TMP, 'repaso_t6.html')
    open(tmp, 'w', encoding='utf-8').write(html)
    subprocess.run(['/opt/pw-browsers/chromium', '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
                    '--allow-file-access-from-files', '--print-to-pdf=' + OUT, 'file://' + tmp],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    print('ok', OUT, len(EJ), 'ejercicios')
