"""Genera tema16_apuntes.html (Tema 16: mediadores de las sinapsis químicas). Después: fracciones.py y maquetar.py."""
import re
import figs_t16 as F
import figs_t13b as F13b

H = '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema16/tema16_apuntes.html'
MODELO = '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema13/tema13_apuntes.html'

m = open(MODELO).read()
head = m[:m.find('<body')]
head = re.sub(r'<title>.*?</title>', '<title>Tema 16 · Mediadores de las sinapsis químicas</title>', head, flags=re.S)
head = re.sub(r'<script.*?</script>', '', head, flags=re.S)

def figx(svg, cap, exp):
    return f'<figure>{svg}<figcaption>{cap}</figcaption><div class="exp" style="text-align:left;margin-top:3mm">{exp}</div></figure>\n'

def fig(svg, cap):
    return f'<figure>{svg}<figcaption>{cap}</figcaption></figure>\n'

c = []
A = c.append

A('''<h1>TEMA 16 : MEDIADORES DE LAS<br>SINAPSIS QUÍMICAS</h1>
<hr class="regla"><div class="portada"><div class="curso">Biofísica · 2.º curso</div><div class="autor">Javier Falero Álvarez<br>Grado en Bioquímica · Universidad de Sevilla</div></div><div class="indice"><div class="tit">Índice</div><ol></ol></div>

<p>En el tema 15 se vio la sinapsis química en general. Este tema mira <b>quién</b> hace de mensajero. Tiene dos partes:</p>
<ol>
<li><b>Los mediadores en general:</b> cómo actúan los neurotransmisores (sinapsis rápidas y lentas) y qué tienen de especial los neuropéptidos.</li>
<li><b>Las sinapsis más importantes, una por una:</b> colinérgicas, glutamatérgicas, catecolaminérgicas, serotoninérgicas, gabaérgicas y purinérgicas. De cada una hay que saber lo mismo: <b>cómo se fabrica, se guarda y se elimina</b> su neurotransmisor, y <b>qué receptores</b> tiene y qué hacen.</li>
</ol>
<p>Todas siguen el esquema del tema 15 (síntesis → vesícula → liberación → receptor → eliminación). Lo que cambia son los nombres de las moléculas y de las enzimas, y en el examen se preguntan esos nombres exactos.</p>
''')

# =====================================================================================
A('<h2>1.LOS MEDIADORES: NEUROTRANSMISORES Y NEUROPÉPTIDOS</h2>\n')
A('''<h3>Sinapsis rápidas y sinapsis lentas</h3>
<ul>
<li><b>Sinapsis rápida o ionotrópica.</b> El receptor es, a su vez, un <b>canal iónico</b>: se une el neurotransmisor y el canal se abre en el acto, en milisegundos. Así actúan la <b>acetilcolina</b> (receptor nicotínico), el <b>glutamato</b> (receptores de glutamato tipo NMDA, tipo AMPA y tipo kainato), el <b>GABA</b> (receptor GABA tipo A) y la <b>glicina</b>.</li>
<li><b>Sinapsis lenta o metabotrópica.</b> La unión del neurotransmisor a su receptor induce la formación de un <b>segundo mensajero</b>, que modifica la permeabilidad de un canal iónico. Hay más pasos, así que tarda más, pero dura más y se amplifica. Así actúan la <b>acetilcolina</b> (receptor muscarínico), las <b>catecolaminas</b>, el <b>GABA</b> (receptor GABA tipo B) y el <b>glutamato</b> (receptores metabotrópicos).</li>
</ul>
<p>Fíjate en que <b>la misma molécula puede hacer las dos cosas</b> (acetilcolina, glutamato, GABA). Lo que decide si la sinapsis es rápida o lenta es el receptor de la célula postsináptica.</p>

''')
A(figx(F.fig_rapida_lenta(), 'A: sinapsis rápida. El receptor nicotínico de acetilcolina es un canal: al unirse la acetilcolina se abre y entra Na⁺. B: sinapsis lenta. El receptor muscarínico de acetilcolina activa una proteína G, y esta abre un canal de K⁺.', '''<p><b>Explicación de los dibujos de arriba.</b> A (rápida): el receptor nicotínico de acetilcolina, con su lugar de unión para la acetilcolina; al unirse, el canal iónico se abre y entra Na⁺ (y sale algo de K⁺). B (lenta): la acetilcolina se une a su receptor (muscarínico), la subunidad de la proteína G se disocia, y la proteína G se une al canal de K⁺ y hace que se abra (es lo del corazón, tema 14).</p>
'''))
A('''<h3>Los neuropéptidos</h3>
<p>Son <b>cadenas de aminoácidos</b> que pueden actuar como neurotransmisores, pero también como <b>neuromoduladores</b> (tema 15). Su acción es <b>siempre metabotrópica</b>, y se diferencian de los neurotransmisores clásicos en tres cosas:</p>
<ol>
<li><b>Su concentración es mucho menor</b>, del orden picomolar (pM). Por eso sus receptores necesitan mucha afinidad.</li>
<li><b>No tienen mecanismos de recaptación ni de inactivación</b>: se alejan por difusión, así que su efecto es más lento y duradero.</li>
<li><b>Se forman por el corte de otros péptidos precursores</b>: se fabrican en el soma como una proteína grande que luego se corta (tema 15).</li>
</ol>
<p><b>Familias</b> (la tabla de clase da también su secuencia de aminoácidos):</p>
<table class="tb"><tr><th>Familia</th><th>Ejemplos</th></tr>
<tr><td><b>Opioides</b></td><td>metionina-encefalina, leucina-encefalina, dinorfina, β-endorfina. Fíjate en que <b>todos empiezan por Tyr-Gly-Gly-Phe</b>: las encefalinas son solo eso más una Met o una Leu.</td></tr>
<tr><td><b>Péptidos gastrointestinales</b></td><td>colecistoquinina octapéptido (CCK-8), sustancia P, péptido intestinal vasoactivo (VIP)</td></tr>
<tr><td><b>Péptidos hipotalámicos e hipofisarios</b></td><td>hormona liberadora de tirotropina (TRH), somatostatina, factor liberador de hormona luteinizante (LHRH), vasopresina, oxitocina</td></tr></table>
<p><b>Colocalización.</b> Muchas neuronas tienen en el mismo terminal <b>un neurotransmisor clásico (molécula pequeña) y uno o varios neuropéptidos</b>. Ejemplos de la tabla de clase:</p>
<table class="tb"><tr><th>Neurotransmisor clásico</th><th>Neuropéptidos con los que se colocaliza</th></tr>
<tr><td>Glutamato</td><td>sustancia P</td></tr>
<tr><td>GABA</td><td>colecistoquinina, encefalina, somatostatina, sustancia P, hormona liberadora de tirotropina</td></tr>
<tr><td>Glicina</td><td>neurotensina</td></tr>
<tr><td>Acetilcolina</td><td>péptido relacionado con el gen de la calcitonina, encefalina, galanina, hormona liberadora de gonadotropinas, neurotensina, somatostatina, sustancia P, péptido intestinal vasoactivo</td></tr>
<tr><td>Dopamina</td><td>colecistoquinina, encefalina, neurotensina</td></tr>
<tr><td>Noradrenalina</td><td>encefalina, neuropéptido Y, neurotensina, somatostatina, vasopresina</td></tr>
<tr><td>Adrenalina</td><td>encefalina, neuropéptido Y, neurotensina, sustancia P</td></tr>
<tr><td>Serotonina</td><td>colecistoquinina, encefalina, neuropéptido Y, sustancia P, péptido intestinal vasoactivo</td></tr></table>
<p>(Ampliación, no dicho en clase: el neuropéptido va en vesículas grandes, más lejos de los canales de Ca²⁺, y suele liberarse solo con disparos de alta frecuencia, cuando se acumula el Ca²⁺.)</p>
''')

# =====================================================================================
A('<h2>2.SINAPSIS COLINÉRGICAS Y GLUTAMATÉRGICAS</h2>\n')
A('''<h3>Acetilcolina: síntesis, almacenamiento e inactivación</h3>
<p>Las sinapsis colinérgicas usan <b>acetilcolina</b> (ACh): la placa motora, los ganglios autónomos y el parasimpático, entre otras.</p>
<ul>
<li><b>En la neurona (síntesis):</b> la glucosa da en la <b>mitocondria</b> el <b>acetil-CoA</b>, y la <b>colina</b> entra desde fuera. La <b>colina acetiltransferasa</b> (ChAT) las une: acetil-CoA + colina → <b>acetilcolina + CoA</b>. La acetilcolina se guarda en vesículas.</li>
<li><b>En la hendidura (inactivación):</b> la <b>acetilcolinesterasa</b> (AChE) la rompe: acetilcolina → <b>ácido acético (acetato) + colina</b>. Es muy rápida, por eso la acetilcolina dura tan poco. La <b>colina se recapta</b> al terminal y se reutiliza.</li>
</ul>
''')
A(fig(F.fig_ach_reac(), 'Arriba, síntesis de la acetilcolina en el terminal por la colina acetiltransferasa (ChAT). Abajo, su degradación en la hendidura por la acetilcolinesterasa (AChE).'))
A('''<h3>Receptores colinérgicos</h3>
<p>Se llaman por la sustancia que los activa además de la acetilcolina (su <b>agonista</b>, que lo activa como el neurotransmisor); el <b>antagonista</b> se une sin activarlo y lo bloquea:</p>
<ul>
<li><b>Receptor nicotínico:</b> agonista la <b>nicotina</b>, antagonista el <b>curare</b>. Es <b>ionotrópico</b>: canal catiónico, entra Na⁺ y despolariza. Está en la placa motora (por eso el curare paraliza) y en los ganglios.</li>
<li><b>Receptor muscarínico:</b> agonista la <b>muscarina</b>, antagonista la <b>atropina</b>. Es <b>metabotrópico</b>, con cinco subtipos: M1, M3, M4 (glandular) y M5 suben el IP₃ y el DAG; el <b>M2 (cardíaco)</b> baja el AMPc y abre canales de K⁺, y por eso la acetilcolina frena el corazón.</li>
</ul>

''')
A(fig(F.fig_colinergica(), 'La sinapsis colinérgica completa: síntesis, vesículas, degradación por la acetilcolinesterasa, recaptación de la colina y los dos receptores.'))
A(figx(F.fig_nic_musc(), 'Receptor nicotínico (agonista nicotina, antagonista curare) y receptor muscarínico (agonista muscarina, antagonista atropina).', '''<p><b>Explicación de los dos dibujos de arriba.</b> El de la sinapsis completa: glucosa → mitocondria → acetil-CoA; con la colina, la colina acetiltransferasa hace la acetilcolina, que se guarda en vesículas; en la hendidura la acetilcolinesterasa la rompe y la colina vuelve al terminal; abajo, el receptor nicotínico (N) y el muscarínico (M). El otro dibujo pone cada receptor con su agonista (+) y su antagonista (−).</p>
'''))
A('''<h3>Glutamato: síntesis y recaptación</h3>
<p>El <b>glutamato</b> es el principal neurotransmisor <b>excitador</b> del sistema nervioso central.</p>
<ul>
<li><b>Síntesis en el terminal</b>, por dos caminos: desde el <b>α-cetoglutarato</b> del <b>ciclo de Krebs</b>, o desde la <b>glutamina</b> por la <b>glutaminasa</b>.</li>
<li><b>Eliminación por recaptación</b> (no se degrada en la hendidura): lo captan el propio terminal y, sobre todo, la <b>célula de glía</b>.</li>
<li><b>Ciclo glutamato-glutamina:</b> en la glía, la <b>glutamina sintetasa</b> lo convierte en <b>glutamina</b>, que no activa receptores; la glutamina vuelve al terminal y la glutaminasa la pasa otra vez a glutamato.</li>
</ul>
''')
A(fig(F.fig_ciclo_glu(), 'Síntesis y recaptación del glutamato: α-cetoglutarato o glutamina (glutaminasa) en el terminal; recaptación al terminal y a la glía, donde la glutamina sintetasa lo pasa a glutamina, que vuelve al terminal.'))
A('''<h3>Receptores glutamatérgicos</h3>
<ul>
<li><b>Ionotrópicos</b> (canales), tres: el <b>receptor de glutamato tipo AMPA</b> y el <b>receptor de glutamato tipo kainato</b> (entra Na⁺), y el <b>receptor de glutamato tipo NMDA</b> (entra Na⁺ y <b>Ca²⁺</b>, sale K⁺).</li>
<li><b>Metabotrópicos</b> (receptor, proteína G y efector): <b>8 tipos en tres grupos</b>. El <b>grupo I</b> actúa a través de la <b>fosfolipasa C</b>; los <b>grupos II y III</b>, a través de la <b>adenilil ciclasa</b> (la inhiben).</li>
</ul>
''')
A(fig(F.fig_receptores_glu(), 'Izquierda, los tres receptores ionotrópicos de glutamato (tipo AMPA, tipo NMDA y tipo kainato). Derecha, un receptor metabotrópico: grupo I por la fosfolipasa C, grupos II y III por la adenilil ciclasa.'))
A('''<p><b>El receptor de glutamato tipo NMDA está regulado por la glicina extracelular y por el Mg²⁺.</b> La glicina es <b>coagonista</b>: sin ella, el glutamato solo no lo abre. El Mg²⁺ tapa el poro en reposo.</p>
''')
A(figx(F13b.fig_nmda3d(), 'El receptor de glutamato tipo NMDA: tapado por el Mg²⁺ en reposo; el receptor de glutamato tipo AMPA despolariza; sale el Mg²⁺ y entra Ca²⁺; el Ca²⁺ hace insertar más receptores de glutamato tipo AMPA.', '''<p><b>Explicación del dibujo de arriba</b>, paso a paso:</p>
<ol>
<li><b>A −65 mV, solo glutamato:</b> el interior negativo atrae al Mg²⁺ dentro del poro. No pasa nada.</li>
<li><b>A −30 mV, glutamato y despolarización</b> (la despolarización la dan los receptores de glutamato tipo AMPA): el Mg²⁺ sale y entran <b>Ca²⁺ y Na⁺</b> y sale K⁺.</li>
<li><b>Último paso:</b> ese Ca²⁺ activa <b>quinasas</b> que (1) fosforilan los receptores de glutamato tipo AMPA y (2) insertan otros nuevos: es la LTP del tema 15.</li>
</ol>

'''))
A('''<p><b>Glutamato y muerte neuronal.</b> El glutamato puede ser responsable de la <b>muerte neuronal en situaciones de hipoxia</b> (falta de oxígeno, como en un ictus) <b>y en algunas enfermedades</b>. Es la excitotoxicidad. (Ampliación, el mecanismo: sin O₂ no hay ATP, la bomba Na⁺/K⁺ ATPasa se para y los transportadores de glutamato, que dependen del gradiente de Na⁺, dejan de recaptarlo. El glutamato se acumula, los receptores de glutamato tipo NMDA se quedan abiertos y entra tanto Ca²⁺ que se activan proteasas, lipasas y endonucleasas que destruyen la neurona. Al morir suelta más glutamato y daña a las vecinas.)</p>
''')

# =====================================================================================
A('<h2>3.SINAPSIS CATECOLAMINÉRGICAS Y SEROTONINÉRGICAS</h2>\n')
A('''<h3>Síntesis de las catecolaminas</h3>
<p>Las <b>catecolaminas</b> son <b>dopamina, noradrenalina y adrenalina</b> (llevan un anillo catecol: benceno con dos OH). Se fabrican en <b>la misma vía</b> a partir de la <b>tirosina</b>:</p>
<ol>
<li><b>Tirosina → L-DOPA</b> (L-dihidroxifenilalanina), por la <b>tirosina hidroxilasa</b> (TH): añade un OH al anillo. Es el paso limitante.</li>
<li><b>L-DOPA → dopamina</b>, por la <b>DOPA descarboxilasa</b>: quita el COOH.</li>
<li><b>Dopamina → noradrenalina</b>, por la <b>dopamina β-hidroxilasa</b> (DβH): añade un OH a la cadena. Ocurre <b>dentro de la vesícula</b> («vesicular» en la diapositiva).</li>
<li><b>Noradrenalina → adrenalina</b>, por la <b>feniletanolamina N-metiltransferasa</b> (PNMT): añade un CH₃ al nitrógeno.</li>
</ol>

<p>Cada célula tiene las enzimas solo hasta su paso: la neurona dopaminérgica se para en la dopamina, la noradrenérgica en la noradrenalina, y la adrenalina la hace sobre todo la médula suprarrenal.</p>
''')
A(figx(F.fig_catecol(), 'La vía de síntesis de las catecolaminas, con la enzima de cada paso y lo que cambia en la molécula.', '''<p><b>Explicación del dibujo de arriba.</b> Cada óvalo es una molécula de la vía, de izquierda a derecha. Encima de cada flecha va la enzima del paso; debajo, lo que cambia en la molécula y qué neuronas se quedan en ese producto. En la diapositiva, junto a cada paso, sale la fórmula con lo que cambia coloreado (el OH nuevo, el COOH que se va, el CH₃), y unas <b>flechas de puntos</b> que van de la dopamina y la noradrenalina a la tirosina hidroxilasa: <b>los productos inhiben el primer paso</b>, y si hay mucha catecolamina se frena su síntesis.</p>
'''))
A('''<h3>Sinapsis noradrenérgicas</h3>
<ul>
<li><b>Síntesis:</b> tirosina → L-DOPA → dopamina en el citosol; la dopamina entra en la vesícula y allí la DβH la hace noradrenalina (en las vesículas del dibujo pone «NA, DβH, ATP»).</li>
<li><b>Liberación:</b> sale todo el contenido de la vesícula, <b>noradrenalina + DβH + ATP</b>.</li>
<li><b>Freno presináptico:</b> el <b>receptor α2-adrenérgico</b> del terminal, al unirse la noradrenalina, frena la liberación de más noradrenalina.</li>
<li><b>Recaptación 1:</b> vuelve al terminal; o se guarda de nuevo en vesículas, o la degrada la <b>monoamino oxidasa</b> (MAO) de la mitocondria, que da <b>metabolitos desaminados</b>.</li>
<li><b>Recaptación 2:</b> entra en la célula postsináptica; allí la <b>catecol-O-metiltransferasa</b> (COMT) da <b>metabolitos O-metilados</b> y la MAO, metabolitos desaminados.</li>
</ul>
''')
A(fig(F.fig_noradrenergica(), 'La sinapsis noradrenérgica: síntesis, paso final en la vesícula, liberación con DβH y ATP, freno por el receptor α2 presináptico, y recaptación 1 (terminal, MAO) y 2 (célula postsináptica, COMT y MAO).'))
A('''<h3>Receptores adrenérgicos</h3>
<p>La adrenalina y la noradrenalina usan <b>los mismos receptores</b>, los <b>receptores adrenérgicos</b>. El cuadro parece complicado, pero tiene una regla: el <b>tipo 1 activa</b> algo y el <b>tipo 2 inhibe</b> algo (salvo β2, que relaja).</p>
<table class="tb"><tr><th>Receptor</th><th>Localización</th><th>Acción</th><th>Agonista fisiológico</th></tr>
<tr><td><b>α1</b></td><td>músculo liso de arterias y venas</td><td>contracción</td><td>noradrenalina desde fibras posganglionares simpáticas</td></tr>
<tr><td><b>α2</b></td><td>varicosidades simpáticas; SNC</td><td>inhibición de la liberación de noradrenalina; inhibición de la actividad simpática</td><td>noradrenalina desde fibras posganglionares simpáticas; desde neuronas centrales</td></tr>
<tr><td><b>β1</b></td><td>nódulo sinusal</td><td>aumento de la frecuencia cardíaca</td><td rowspan="3">noradrenalina desde fibras posganglionares simpáticas</td></tr>
<tr><td><b>β1</b></td><td>músculo auricular y ventricular</td><td>aumento de la velocidad de conducción y la contractilidad</td></tr>
<tr><td><b>β1</b></td><td>nódulo AV y fibras de Purkinje</td><td>aumento de la velocidad de conducción</td></tr>
<tr><td><b>β2</b></td><td>músculo liso de arterias y venas</td><td>relajación</td><td>adrenalina desde la médula suprarrenal</td></tr></table>
<ul>
<li><b>α1</b> contrae los vasos. <b>α2</b> es el receptor presináptico que se activa para <b>impedir que se libere más neurotransmisor</b>.</li>
<li><b>β1</b> está en el corazón y lo acelera. <b>β2</b> <b>relaja</b>; en clase se dijo que está fundamentalmente en los alvéolos (las vías respiratorias).</li>
<li><b>Afinidad</b> (dicho en clase): los <b>α</b> prefieren la <b>noradrenalina</b> (primero noradrenalina, después adrenalina); el <b>β1</b>, más bien la adrenalina; el <b>β2</b>, <b>muchísimo más la adrenalina</b>. Por eso su agonista fisiológico es la adrenalina que llega por la sangre.</li>
</ul>
''')
A('''<h3>Sinapsis dopaminérgicas</h3>
<p>Igual que las noradrenérgicas, pero la vía se para en la dopamina (tirosina → tirosina hidroxilasa → DOPA → DOPA descarboxilasa → dopamina). La dopamina se <b>recapta</b> al terminal (allí la MAO da metabolitos desaminados) o, en la célula postsináptica, la degradan la COMT (metabolitos O-metilados) y la MAO.</p>
<p><b>Receptores dopaminérgicos</b> (todos metabotrópicos): <b>D1 y D5</b> suben el AMPc; <b>D2</b> lo baja y además abre canales de K⁺ y cierra canales de Ca²⁺ (↑K⁺, ↓Ca²⁺); <b>D3 y D4</b> también lo bajan.</p>
''')
A(fig(F.fig_dopamina(), 'La sinapsis dopaminérgica: síntesis, recaptación, MAO y COMT; receptores D1 y D5 (↑AMPc) y D2, D3 y D4 (↓AMPc).'))
A('''<h3>Sinapsis serotoninérgicas</h3>
<p>La <b>serotonina</b> o <b>5-hidroxitriptamina</b> (5-HT) sale del aminoácido <b>triptófano</b> en dos pasos, parecidos a los de las catecolaminas:</p>
<ol>
<li><b>Triptófano → 5-hidroxitriptófano (5-HTP)</b>, por la <b>triptófano hidroxilasa</b> (añade un OH).</li>
<li><b>5-HTP → serotonina</b>, por la <b>5-hidroxitriptófano descarboxilasa</b> (quita el COOH).</li>
</ol>
<p>Se guarda en vesículas, se libera y se elimina por <b>recaptación</b>; en el terminal la <b>MAO</b> la degrada a metabolitos desaminados.</p>
<p><b>Receptores serotoninérgicos</b> (tabla de clase):</p>
<ul>
<li><b>Ligados a segundos mensajeros</b> (superfamilia de siete segmentos transmembrana acoplados a proteínas G): <b>5-HT1</b> (1A, 1B, 1D, 1E, 1F) inhiben la adenilil ciclasa; <b>5-HT2</b> (2A, 2B, 2C) activan la fosfolipasa C y el recambio de fosfatidilinositol; <b>5-HT4, 5-HT6 y 5-HT7</b> estimulan la adenilil ciclasa; el <b>5-HT5</b>, mecanismo desconocido.</li>
<li><b>Ligado a un canal iónico</b> (superfamilia de canales activados por ligando): el <b>5-HT3</b>, el único ionotrópico.</li>
</ul>
''')
A(fig(F.fig_serotonina(), 'Izquierda: síntesis de la serotonina. Derecha: la sinapsis serotoninérgica, con recaptación, MAO y los receptores (5-HT3 canal; los demás, proteína G).'))

# =====================================================================================
A('<h2>4.SINAPSIS GABAÉRGICAS Y PURINÉRGICAS</h2>\n')
A('''<h3>GABA: síntesis e inactivación</h3>
<p>El <b>GABA</b> (ácido γ-aminobutírico) es el principal neurotransmisor <b>inhibidor</b> del sistema nervioso central, y <b>se fabrica a partir del glutamato</b>:</p>
<ul>
<li>En el terminal, el glutamato (del α-cetoglutarato o de la glutamina, por la glutaminasa) pasa a GABA por la <b>glutamato descarboxilasa</b> (<i>glutamic acid decarboxylase</i>).</li>
<li>Se elimina por <b>recaptación</b>, al terminal y a la <b>glía</b>.</li>
<li>En la glía, la <b>GABA transaminasa</b> lo pasa a <b>semialdehído succínico</b>, que entra en el ciclo de Krebs; de ahí sale α-cetoglutarato → glutamato → (glutamina sintetasa) glutamina, que vuelve al terminal.</li>
</ul>
''')
A(fig(F.fig_ciclo_gaba(), 'Síntesis e inactivación del GABA: glutamato descarboxilasa en el terminal; recaptación; en la glía, GABA transaminasa → semialdehído succínico → ciclo de Krebs → glutamato → glutamina, que vuelve al terminal.'))
A('''<h3>Receptor GABA tipo A</h3>
<p>Es <b>ionotrópico</b>: un <b>canal de Cl⁻</b> de cinco subunidades. Con el GABA unido entra Cl⁻ y la célula se aleja del umbral.</p>
''')
A(figx(F.fig_gabaa(), 'El receptor GABA tipo A: canal de Cl⁻ con sitios para el GABA, las benzodiacepinas, los barbitúricos y los esteroides, y sitios de fosforilación.', '''<p><b>Explicación del dibujo de arriba.</b> Tiene rotulado:</p>
<ul>
<li>el <b>sitio para el GABA</b>;</li>
<li>un <b>sitio de unión para benzodiacepinas</b>, otro <b>para barbitúricos</b> y otro <b>para esteroides</b>: no abren el canal solas, pero <b>refuerzan el efecto del GABA</b> (por eso son depresores);</li>
<li><b>sitios de fosforilación</b> en la cara del citosol;</li>
<li>en el recuadro de la diapositiva, cada subunidad tiene <b>cuatro segmentos transmembrana (M1 a M4)</b>, y el <b>M2</b> (rojo) es el que forma la pared del poro.</li>
</ul>

'''))
A('''<h3>Receptor GABA tipo B</h3>
<p>Es <b>metabotrópico</b> y es un <b>dímero</b> de dos receptores de siete segmentos (7TM), unidos por una hélice enrollada (<i>coiled-coil</i>):</p>
<ul>
<li><b>R1</b> (variantes R1a y R1b) tiene el sitio donde se une el GABA, una pieza en forma de pinza (VFT, «atrapamoscas»);</li>
<li><b>R2</b> es el que activa la proteína G, y en él se unen moduladores alostéricos.</li>
</ul>
<p>La proteína G hace tres cosas, todas inhibidoras: el <b>βγ abre el canal de K⁺ GIRK</b> (sale K⁺: +), el <b>βγ cierra el canal de Ca²⁺ voltaje-dependiente</b> (Ca<sub>v</sub>: −) y la <b>α inhibe la adenilil ciclasa</b> (baja el AMPc: −).</p>
''')
A(fig(F.fig_gabab(), 'El receptor GABA tipo B: dímero R1 (une el GABA) + R2 (activa la proteína G). El βγ abre el canal de K⁺ GIRK y cierra el canal de Ca²⁺; la α inhibe la adenilil ciclasa.'))
A('''<h3>Sinapsis purinérgicas</h3>
<p>El ATP sale de las vesículas con el neurotransmisor (como en la noradrenérgica), y él y la adenosina actúan sobre los <b>receptores purinérgicos</b>:</p>
<ul>
<li><b>P1, de adenosina</b>: A1, A2A, A2B y A3, todos <b>metabotrópicos</b> (A1 baja el AMPc; A2 lo sube).</li>
<li><b>P2</b>, con dos familias: los <b>P2X</b>, <b>ionotrópicos</b> (P2X1 a P2X7), con ligando el <b>ATP</b>; y los <b>P2Y</b>, <b>metabotrópicos</b> (P2Y1, 2, 4, 6, 11, 12, 13 y 14), con ligandos <b>ATP, ADP, UTP y UDP</b>.</li>
</ul>
''')
A(fig(F.fig_purinergicos(), 'Receptores purinérgicos: P1 (adenosina, metabotrópicos) y P2, con los P2X ionotrópicos (ATP) y los P2Y metabotrópicos (ATP, ADP, UTP, UDP).'))

# =====================================================================================
A('<h2>5.RESUMEN: MECANISMO DE ACCIÓN DE LOS PRINCIPALES NEUROTRANSMISORES</h2>\n')
A('''<p>La última diapositiva junta todo en una tabla: para cada neurotransmisor, sus receptores, el segundo mensajero y el efecto neto sobre los canales. En clase se dijo que estos cuadros salen en distintos temas y que con la acetilcolina es exactamente lo mismo.</p>
<table class="tb"><tr><th>Neurotransmisor</th><th>Receptor</th><th>Segundo mensajero</th><th>Efecto sobre los canales</th></tr>
<tr><td>Acetilcolina</td><td>nicotínico<br>M1, M3, M4 (glandular), M5<br>M2 (cardíaco)</td><td>—<br>↑IP₃, DAG<br>↓AMPc</td><td>↑Na⁺ y otros iones pequeños<br>↑Ca²⁺<br>↑K⁺</td></tr>
<tr><td>Dopamina</td><td>D1, D5<br>D2<br>D3, D4</td><td>↑AMPc<br>↓AMPc<br>↓AMPc</td><td><br>↑K⁺, ↓Ca²⁺<br></td></tr>
<tr><td>Noradrenalina</td><td>α1 (1A, 1B, 1D)<br>α2 (2A, 2B, 2C)<br>β1, β2, β3</td><td>↑IP₃, DAG<br>↓AMPc<br>↑AMPc</td><td>↓K⁺<br>↑K⁺, ↓Ca²⁺<br></td></tr>
<tr><td>Serotonina (5-HT)</td><td>5-HT1A, 1B, 1D<br>5-HT2A, 2C<br>5-HT3<br>5-HT4</td><td>↓AMPc<br>↑IP₃, DAG<br>—<br>↑AMPc</td><td>↑K⁺ (1A)<br>↓K⁺<br>↑Na⁺<br></td></tr>
<tr><td>Adenosina</td><td>A1<br>A2</td><td>↓AMPc<br>↑AMPc</td><td></td></tr>
<tr><td>Glutamato</td><td>metabotrópicos<br>tipo AMPA y kainato<br>tipo NMDA</td><td>↓AMPc o ↑IP₃, DAG<br>—<br>—</td><td><br>↑Na⁺<br>↑Na⁺, ↑Ca²⁺</td></tr>
<tr><td>GABA</td><td>GABA tipo A<br>GABA tipo B</td><td>—<br>↑IP₃, DAG (según la tabla)</td><td>↑Cl⁻<br>↑K⁺, ↓Ca²⁺</td></tr></table>
<ul>
<li>«—» quiere decir que el receptor es un canal y no hay segundo mensajero.</li>
<li>Notas de la tabla: hay más receptores de serotonina clonados (5-HT1E, 1F, 2B, 5A, 5B, 6 y 7); de los metabotrópicos de glutamato da once subtipos, que bajan el AMPc o suben el IP₃ y el DAG, salvo uno que sube el AMPc.</li>
<li><b>Ojo con el GABA tipo B:</b> esta tabla le pone ↑IP₃ y DAG, pero en la diapositiva del receptor GABA tipo B lo que aparece es la inhibición de la adenilil ciclasa (↓AMPc). Si lo preguntan, lo seguro es su efecto sobre los canales: ↑K⁺ y ↓Ca²⁺.</li>
<li>Regla para deducir casi todo: lo que <b>abre canales de Na⁺ o Ca²⁺</b> excita; lo que <b>abre canales de K⁺ o Cl⁻</b> (o cierra los de Ca²⁺) inhibe.</li>
</ul>
''')

# =====================================================================================
A('<h2>6.LO QUE HAY QUE LLEVAR SABIDO</h2>\n')
A('''<ul>
<li><b>Rápida (ionotrópica)</b>: el receptor es un canal (nicotínico; glutamato tipo NMDA, AMPA y kainato; GABA tipo A; glicina). <b>Lenta (metabotrópica)</b>: segundo mensajero que modifica un canal (muscarínico, catecolaminas, GABA tipo B, glutamato metabotrópico).</li>
<li><b>Neuropéptidos</b>: cadenas de aminoácidos, neurotransmisores o neuromoduladores, siempre metabotrópicos; concentración pM, sin recaptación ni inactivación, salen de cortar precursores. Familias: opioides (Tyr-Gly-Gly-Phe…), gastrointestinales, hipotalámicos e hipofisarios. Se <b>colocalizan</b> con neurotransmisores clásicos.</li>
</ul>
<ul>
<li><b>Acetilcolina</b>: acetil-CoA + colina → (colina acetiltransferasa) ACh + CoA; en la hendidura, acetilcolinesterasa → acetato + colina, y la colina se recapta. Nicotínico (ionotrópico; nicotina, curare) y muscarínico (metabotrópico, M1–M5; muscarina, atropina).</li>
<li><b>Glutamato</b>: α-cetoglutarato o glutamina (glutaminasa); recaptación al terminal y a la glía (glutamina sintetasa → glutamina, que vuelve). Tipo AMPA, kainato y NMDA (glicina y Mg²⁺; deja pasar Ca²⁺). Metabotrópicos: 8 tipos, grupo I fosfolipasa C, II y III adenilil ciclasa. Muerte neuronal en hipoxia.</li>
</ul>
<ul>
<li><b>Catecolaminas</b>: tirosina → (tirosina hidroxilasa) L-DOPA → (DOPA descarboxilasa) dopamina → (DβH, en la vesícula) noradrenalina → (PNMT) adrenalina; los productos inhiben la tirosina hidroxilasa. Se libera NA + DβH + ATP; el α2 presináptico frena; recaptación 1 (terminal, MAO → desaminados) y 2 (postsináptica, COMT → O-metilados, y MAO).</li>
<li><b>Adrenérgicos</b>: α1 contrae vasos; α2 inhibe la liberación; β1 corazón; β2 relaja (adrenalina de la médula suprarrenal). Afinidad: α, noradrenalina; β2, muchísimo más adrenalina. <b>Dopaminérgicos</b>: D1 y D5 ↑AMPc; D2, D3 y D4 ↓AMPc.</li>
</ul>
<ul>
<li><b>Serotonina</b>: triptófano → (triptófano hidroxilasa) 5-HTP → (5-HTP descarboxilasa) 5-HT; recaptación y MAO. 5-HT1 ↓AMPc, 5-HT2 fosfolipasa C, 5-HT4, 5-HT6 y 5-HT7 ↑AMPc, 5-HT5 desconocido, 5-HT3 canal.</li>
<li><b>GABA</b>: glutamato → (glutamato descarboxilasa) GABA; recaptación; en la glía, GABA transaminasa → semialdehído succínico. GABA tipo A: canal de Cl⁻ con sitios para benzodiacepinas, barbitúricos y esteroides. GABA tipo B: dímero R1 + R2; abre el canal de K⁺ GIRK, cierra el canal de Ca²⁺, inhibe la adenilil ciclasa.</li>
<li><b>Purinérgicos</b>: P1 (adenosina; A1, A2A, A2B, A3; metabotrópicos) y P2: P2X ionotrópicos (ATP), P2Y metabotrópicos (ATP, ADP, UTP, UDP).</li>
</ul>
''')

html = head + '<body>\n\n' + ''.join(c) + '\n</body>\n</html>\n'
open(H, 'w').write(html)
print('ok', len(html))
