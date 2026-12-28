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

def fig(svg, cap):
    return f'<figure>{svg}<figcaption>{cap}</figcaption></figure>\n'

c = []
A = c.append

A('''<h1>TEMA 16 : MEDIADORES DE LAS<br>SINAPSIS QUÍMICAS</h1>
<hr class="regla"><div class="portada"><div class="curso">Biofísica · 2.º curso</div><div class="autor">Javier Falero Álvarez<br>Grado en Bioquímica · Universidad de Sevilla</div></div><div class="indice"><div class="tit">Índice</div><ol></ol></div>

<p>En el tema 15 se vio qué es una sinapsis química en general: el elemento presináptico libera un neurotransmisor, este cruza la hendidura y actúa sobre los receptores del elemento postsináptico. Este tema baja al detalle y se pregunta <b>quién</b> hace eso. Tiene dos partes:</p>
<ol>
<li><b>Los mediadores en general:</b> cómo actúan los neurotransmisores (sinapsis rápidas y lentas) y qué tienen de especial los neuropéptidos.</li>
<li><b>Las sinapsis más importantes, una por una:</b> colinérgicas, glutamatérgicas, catecolaminérgicas, serotoninérgicas, gabaérgicas y purinérgicas. De cada una hay que saber lo mismo: <b>cómo se fabrica, se guarda y se elimina</b> su neurotransmisor, y <b>qué receptores</b> tiene y qué hacen en la célula postsináptica.</li>
</ol>
<p>Parece mucho, pero todas siguen el mismo esquema del tema 15 (síntesis → almacenamiento en vesículas → liberación → receptor → eliminación). Lo que cambia es el nombre de las moléculas y de las enzimas, y en el examen se preguntan esos nombres exactos.</p>
''')

# =====================================================================================
A('<h2>1.LOS NEUROTRANSMISORES: SINAPSIS RÁPIDAS Y LENTAS</h2>\n')
A('''<h3>Dos formas de actuar</h3>
<p>Ya se vio en los temas 14 y 15 que un receptor puede ser de dos clases. Según cuál tenga la célula postsináptica, la sinapsis se comporta de forma muy distinta:</p>
<ul>
<li><b>Sinapsis rápida o ionotrópica.</b> El receptor es, a su vez, un <b>canal iónico</b>. Se une el neurotransmisor y el canal se abre en el acto: entran o salen iones y cambia el potencial de membrana en unos pocos milisegundos. Así actúan la <b>acetilcolina</b> en el receptor nicotínico, el <b>glutamato</b> en los receptores de glutamato tipo NMDA, tipo AMPA y tipo kainato, el <b>GABA</b> en el receptor GABA tipo A y la <b>glicina</b>.</li>
<li><b>Sinapsis lenta o metabotrópica.</b> La unión del neurotransmisor a su receptor (de siete segmentos transmembrana, unido a una proteína G) provoca la formación de un <b>segundo mensajero</b>, y es ese segundo mensajero (o la propia proteína G) el que modifica la permeabilidad de un canal iónico. Hay más pasos, así que tarda más, pero el efecto dura más y se amplifica. Así actúan la <b>acetilcolina</b> en el receptor muscarínico, las <b>catecolaminas</b>, el <b>GABA</b> en el receptor GABA tipo B y el <b>glutamato</b> en los receptores metabotrópicos.</li>
</ul>
<p>Fíjate en que <b>la misma molécula puede hacer las dos cosas</b>: la acetilcolina, el glutamato y el GABA tienen receptores ionotrópicos y metabotrópicos. Lo que decide si la sinapsis es rápida o lenta no es el neurotransmisor, sino el receptor que tenga la célula postsináptica.</p>
''')
A(fig(F.fig_rapida_lenta(), 'A: sinapsis rápida. El receptor nicotínico de acetilcolina es un canal: al unirse dos moléculas de acetilcolina se abre y entra Na⁺. B: sinapsis lenta. El receptor muscarínico de acetilcolina activa una proteína G, y su dímero βγ abre un canal de K⁺ (es lo que pasa en el corazón, tema 14).'))
A('''<p><b>Qué se ve en la gráfica.</b> El mismo estímulo presináptico (triángulo) en una sinapsis rápida y en una lenta. La rápida (roja) sube y baja en unos pocos milisegundos; la lenta (azul) tarda en subir y dura cientos de milisegundos.</p>
''')
A(fig(F.fig_tiempos(), 'Curso temporal de un potencial postsináptico rápido (ionotrópico) y de uno lento (metabotrópico).'))

# =====================================================================================
A('<h2>2.LOS NEUROPÉPTIDOS</h2>\n')
A('''<h3>Qué son y en qué se diferencian</h3>
<p>Los <b>neuropéptidos</b> son <b>cadenas de aminoácidos</b> que pueden actuar como neurotransmisores, pero también como <b>neuromoduladores</b> (recuerda del tema 15: un neuromodulador ni se inactiva ni se recapta). Su acción es <b>siempre metabotrópica</b>, pero se diferencian de los neurotransmisores clásicos en tres cosas:</p>
<ol>
<li><b>Su concentración es mucho menor:</b> actúan a concentraciones picomolares (pM), mientras que los neurotransmisores clásicos están a concentraciones mucho más altas. Por eso sus receptores tienen que tener mucha afinidad.</li>
<li><b>No tienen mecanismos de recaptación ni de inactivación.</b> Una vez liberados, se van por difusión y los rompen peptidasas inespecíficas poco a poco; por eso su efecto es más lento y más duradero, y puede llegar más lejos de la sinapsis.</li>
<li><b>Se forman por el corte de otros péptidos precursores.</b> Como son proteínas, se fabrican en el retículo endoplásmico rugoso del soma (tema 15) como una proteína grande, el precursor, y unas proteasas la van cortando dentro de las vesículas para dar los péptidos activos.</li>
</ol>
<p><b>El ejemplo clásico de precursor</b> es la <b>proopiomelanocortina (POMC)</b>: de una sola cadena salen, entre otros, la hormona adrenocorticotropa (ACTH), la hormona estimulante de los melanocitos (α-MSH) y la β-endorfina. Las proteasas cortan en sitios concretos, donde hay dos aminoácidos básicos seguidos (lisina y arginina).</p>
''')
A(fig(F.fig_precursor(), 'Los neuropéptidos salen de cortar un precursor. La proopiomelanocortina (POMC) se corta por las parejas de aminoácidos básicos (en rojo) y de ella salen la hormona adrenocorticotropa (ACTH), la α-MSH y la β-endorfina.'))
A('''<h3>Familias de neuropéptidos</h3>
<p>Hay muchísimos, y muchos de ellos son también hormonas o actúan en el intestino (como se dijo en el tema 15, una molécula se llama neurotransmisor cuando está haciendo esa función en una sinapsis). Se agrupan en familias:</p>
<table class="tb"><tr><th>Familia</th><th>Ejemplos</th></tr>
<tr><td><b>Opioides</b></td><td>metionina-encefalina, leucina-encefalina, dinorfina, β-endorfina</td></tr>
<tr><td><b>Péptidos gastrointestinales</b></td><td>colecistoquinina (CCK-8), sustancia P, péptido intestinal vasoactivo (VIP)</td></tr>
<tr><td><b>Péptidos hipotalámicos e hipofisarios</b></td><td>hormona liberadora de tirotropina (TRH), somatostatina, factor liberador de hormona luteinizante (LHRH), vasopresina, oxitocina</td></tr></table>
''')
A('''<h3>Colocalización de neurotransmisores y neuropéptidos</h3>
<p>Muchas neuronas no liberan un solo neurotransmisor: tienen en el mismo terminal <b>un neurotransmisor clásico (molécula pequeña) y uno o varios neuropéptidos</b>. Es la <b>colocalización</b>. Algunos ejemplos:</p>
<table class="tb"><tr><th>Neurotransmisor clásico</th><th>Neuropéptidos con los que se colocaliza</th></tr>
<tr><td>Glutamato</td><td>sustancia P</td></tr>
<tr><td>GABA</td><td>colecistoquinina, encefalina, somatostatina, sustancia P, hormona liberadora de tirotropina</td></tr>
<tr><td>Glicina</td><td>neurotensina</td></tr>
<tr><td>Acetilcolina</td><td>péptido relacionado con el gen de la calcitonina, encefalina, galanina, hormona liberadora de gonadotropinas, neurotensina, somatostatina, sustancia P, péptido intestinal vasoactivo</td></tr>
<tr><td>Dopamina</td><td>colecistoquinina, neurotensina</td></tr>
<tr><td>Noradrenalina</td><td>encefalina, neuropéptido Y, neurotensina, somatostatina, vasopresina</td></tr>
<tr><td>Adrenalina</td><td>encefalina, neuropéptido Y, neurotensina, sustancia P</td></tr>
<tr><td>Serotonina</td><td>colecistoquinina, encefalina, neuropéptido Y, sustancia P, péptido intestinal vasoactivo</td></tr></table>
<p><b>¿Cómo decide la neurona qué libera?</b> Los dos están en vesículas distintas. El neurotransmisor clásico va en <b>vesículas pequeñas</b>, ancladas en la zona activa, junto a los canales de Ca²⁺ voltaje-dependientes. El neuropéptido va en <b>vesículas grandes de centro denso</b>, más lejos de la membrana. Con un potencial de acción suelto, el Ca²⁺ que entra solo llega a las vesículas pequeñas de al lado. Con una <b>ráfaga de alta frecuencia</b>, el Ca²⁺ se acumula (como en la facilitación del tema 15), llega más lejos y se liberan también las grandes. Así, la misma neurona manda un mensaje distinto según la frecuencia con la que dispare.</p>
''')
A(fig(F.fig_colocalizacion(), 'Colocalización. Con baja frecuencia solo se liberan las vesículas pequeñas (neurotransmisor clásico, bolitas rojas). Con una ráfaga de alta frecuencia se acumula Ca²⁺ y se liberan también las vesículas grandes de centro denso (neuropéptido, bolitas moradas).'))

# =====================================================================================
A('<h2>3.SINAPSIS COLINÉRGICAS</h2>\n')
A('''<h3>Síntesis, almacenamiento e inactivación de la acetilcolina</h3>
<p>Las sinapsis colinérgicas son las que usan <b>acetilcolina</b> (ACh). Están, por ejemplo, en la placa motora (la unión del nervio con el músculo esquelético), en los ganglios del sistema nervioso autónomo y en las terminaciones del parasimpático.</p>
<p><b>Síntesis, en la neurona.</b> La acetilcolina se fabrica en el propio terminal presináptico a partir de dos piezas:</p>
<ul>
<li>El <b>acetil-coenzima A</b> (acetil-CoA), que sale de la <b>mitocondria</b>: la glucosa se convierte en piruvato y este en acetil-CoA.</li>
<li>La <b>colina</b>, que el terminal capta del medio con un <b>transportador de colina</b>.</li>
</ul>
<p>La enzima que las une es la <b>colina acetiltransferasa</b> (ChAT): pasa el grupo acetilo del acetil-CoA a la colina y quedan <b>acetilcolina + coenzima A</b>. Después, un transportador mete la acetilcolina en las vesículas.</p>
<p><b>Inactivación, en la hendidura sináptica.</b> La acetilcolina es el ejemplo típico de la tercera forma de eliminación del tema 15, la degradación enzimática. En la hendidura está la <b>acetilcolinesterasa</b> (AChE), que rompe la acetilcolina en <b>acetato (ácido acético) + colina</b>. Es una enzima rapidísima, por eso la acetilcolina dura tan poco en la hendidura. La colina no se tira: el transportador de colina la <b>recapta</b> y se usa para fabricar más acetilcolina.</p>
''')
A(fig(F.fig_ach_reac(), 'Las dos reacciones de la acetilcolina. Arriba, su síntesis en el terminal por la colina acetiltransferasa (ChAT). Abajo, su degradación en la hendidura por la acetilcolinesterasa (AChE).'))
A('''<p><b>Todo junto en la sinapsis.</b> En el dibujo se ve el ciclo completo: la mitocondria da el acetil-CoA, la colina acetiltransferasa fabrica la acetilcolina, las vesículas la guardan y la liberan, la acetilcolinesterasa la rompe en la hendidura y la colina vuelve al terminal por su transportador. En la célula postsináptica están los dos tipos de receptor: el nicotínico y el muscarínico.</p>
''')
A(fig(F.fig_colinergica(), 'La sinapsis colinérgica completa: síntesis (mitocondria y colina acetiltransferasa), almacenamiento en vesículas, degradación por la acetilcolinesterasa y recaptación de la colina. Abajo, un receptor nicotínico (canal) y un receptor muscarínico (proteína G).'))
A('''<h3>Receptores colinérgicos</h3>
<p>Hay dos grandes tipos, y se llaman por la sustancia que los activa además de la acetilcolina:</p>
<ul>
<li><b>Receptor nicotínico.</b> Lo activa la <b>nicotina</b> (agonista) y lo bloquea el <b>curare</b> (antagonista). Es <b>ionotrópico</b>: es un canal catiónico que deja entrar Na⁺ (y otros iones pequeños) y despolariza. Es el de la placa motora y el de los ganglios autónomos. Por eso el curare paraliza los músculos.</li>
<li><b>Receptor muscarínico.</b> Lo activa la <b>muscarina</b> (agonista, una toxina de un hongo) y lo bloquea la <b>atropina</b> (antagonista). Es <b>metabotrópico</b>, con cinco subtipos, del M1 al M5:
<ul><li>M1, M3, M4 y M5 activan la fosfolipasa C: <b>↑IP₃ y DAG</b>.</li>
<li>M2, el <b>cardíaco</b>, baja el AMPc y abre canales de K⁺ (el canal de K⁺ GIRK del tema 14): por eso la acetilcolina del vago frena el corazón.</li></ul></li>
</ul>
<p><b>Agonista y antagonista</b>, para que no se olvide: un <b>agonista</b> es una sustancia que se une al receptor y lo <b>activa</b>, igual que el neurotransmisor natural; un <b>antagonista</b> se une y <b>no</b> lo activa, pero ocupa el sitio y bloquea al neurotransmisor.</p>
''')
A(fig(F.fig_nic_musc(), 'Los dos receptores de acetilcolina, con su agonista (rombo verde) y su antagonista (cuadrado rojo): el receptor nicotínico (nicotina y curare) y el receptor muscarínico (muscarina y atropina).'))

# =====================================================================================
A('<h2>4.SINAPSIS GLUTAMATÉRGICAS</h2>\n')
A('''<h3>Síntesis y recaptación del glutamato</h3>
<p>El <b>glutamato</b> es el principal neurotransmisor <b>excitador</b> del sistema nervioso central. Casi todas las sinapsis excitadoras del cerebro son glutamatérgicas.</p>
<p><b>De dónde sale.</b> El glutamato es un aminoácido, así que el terminal lo puede fabricar por sí mismo, por dos caminos:</p>
<ul>
<li>A partir del <b>α-cetoglutarato</b>, un intermediario del <b>ciclo de Krebs</b> de la mitocondria.</li>
<li>A partir de la <b>glutamina</b>, gracias a la enzima <b>glutaminasa</b>, que le quita el grupo amida.</li>
</ul>
<p>Luego se mete en las vesículas y se libera como cualquier neurotransmisor.</p>
<p><b>Cómo se quita.</b> El glutamato no se degrada en la hendidura: se elimina por <b>recaptación</b>, con transportadores de glutamato. Unos están en el propio terminal presináptico y otros, muchísimos, en las <b>células de glía</b> que rodean la sinapsis (los astrocitos).</p>
<p><b>El ciclo glutamato-glutamina.</b> La glía no se queda el glutamato: la enzima <b>glutamina sintetasa</b> lo convierte en <b>glutamina</b>, que no es un neurotransmisor y no activa receptores. La glutamina sale de la glía y vuelve al terminal, donde la glutaminasa la convierte otra vez en glutamato. Así el glutamato se recicla sin estar suelto por ahí, que, como se verá, es peligroso.</p>
''')
A(fig(F.fig_ciclo_glu(), 'Síntesis y recaptación del glutamato. En el terminal, el glutamato sale del α-cetoglutarato (ciclo de Krebs) o de la glutamina (glutaminasa). Tras liberarse, lo recaptan el terminal y, sobre todo, la glía, que lo convierte en glutamina (glutamina sintetasa) y se la devuelve al terminal.'))
A('''<h3>Receptores glutamatérgicos</h3>
<p>Hay receptores <b>ionotrópicos</b> y <b>metabotrópicos</b>.</p>
<p><b>Ionotrópicos.</b> Son tres, y se llaman por el agonista artificial que los activa de forma selectiva:</p>
<ul>
<li><b>Receptor de glutamato tipo AMPA.</b> Canal catiónico: entra Na⁺ (y sale algo de K⁺). Es el que produce la mayor parte del potencial postsináptico excitador rápido.</li>
<li><b>Receptor de glutamato tipo kainato.</b> Parecido al tipo AMPA: entra Na⁺.</li>
<li><b>Receptor de glutamato tipo NMDA.</b> Deja pasar Na⁺ y también <b>Ca²⁺</b>. Está regulado por dos cosas más:
<ul><li>la <b>glicina extracelular</b>, que actúa de <b>coagonista</b>: sin glicina unida, el glutamato solo no lo abre;</li>
<li>el <b>Mg²⁺</b>, que tapa el poro cuando la membrana está en reposo.</li></ul></li>
</ul>
<p><b>Metabotrópicos.</b> Hay <b>8 tipos</b>, en <b>tres grupos</b>. El <b>grupo I</b> actúa a través de la <b>fosfolipasa C</b> (sube el IP₃ y el DAG); los <b>grupos II y III</b> actúan a través de la <b>adenilil ciclasa</b>, inhibiéndola (baja el AMPc).</p>
''')
A(fig(F.fig_receptores_glu(), 'Los receptores de glutamato. Izquierda, los tres ionotrópicos: tipo AMPA, tipo NMDA (con su glicina, bolita morada «g») y tipo kainato. Derecha, un receptor metabotrópico: el grupo I activa la fosfolipasa C (PLC) y los grupos II y III inhiben la adenilil ciclasa (AC).'))
A('''<p><b>El receptor de glutamato tipo NMDA, paso a paso</b> (ya salió en la plasticidad de los temas 13 y 15):</p>
<ol>
<li>En reposo (por ejemplo, a −65 mV), aunque llegue glutamato, el Mg²⁺ está metido en el poro: el interior es negativo y atrae al Mg²⁺, que es positivo, hacia dentro del canal. No pasa nada.</li>
<li>Cuando el glutamato abre los receptores de glutamato tipo AMPA, entra Na⁺ y la membrana se despolariza (por ejemplo, a −30 mV).</li>
<li>Con el interior menos negativo, el Mg²⁺ deja de estar atraído y sale del poro.</li>
<li>Ahora, con glutamato y glicina unidos y sin el tapón, el receptor de glutamato tipo NMDA deja entrar Na⁺ y <b>Ca²⁺</b> (y sale K⁺). Ese Ca²⁺ es un segundo mensajero que activa quinasas en la espina.</li>
</ol>
<p>Es un <b>detector de coincidencia</b>: solo se abre si hay a la vez glutamato (actividad presináptica) y despolarización (actividad postsináptica).</p>
''')
A(fig(F13b.fig_nmda3d(), 'El receptor de glutamato tipo NMDA en cuatro pasos: tapado por el Mg²⁺ en reposo; el receptor de glutamato tipo AMPA despolariza; sale el Mg²⁺ y entra Ca²⁺; el Ca²⁺ hace insertar más receptores de glutamato tipo AMPA.'))
A('''<h3>El glutamato y la muerte neuronal</h3>
<p>El glutamato es imprescindible, pero <b>en exceso mata neuronas</b>. Puede ser responsable de la muerte neuronal en situaciones de <b>hipoxia</b> (falta de oxígeno, como en un infarto cerebral o un ictus) y en algunas enfermedades neurodegenerativas. A esto se le llama <b>excitotoxicidad</b>. Se entiende siguiendo la cadena:</p>
<ol>
<li><b>Falta oxígeno</b>, así que la mitocondria no fabrica ATP.</li>
<li>Sin ATP, la <b>bomba Na⁺/K⁺ ATPasa</b> no funciona y los gradientes se pierden. Los <b>transportadores de glutamato</b>, que usan el gradiente de Na⁺, dejan de recaptarlo (incluso funcionan al revés y lo sacan). El glutamato se <b>acumula</b> en la hendidura.</li>
<li>La neurona está despolarizada, así que el Mg²⁺ no tapa los receptores de glutamato tipo NMDA, y con tanto glutamato están <b>abiertos sin parar</b>.</li>
<li>Entra <b>muchísimo Ca²⁺</b>, y la célula, sin ATP, no lo puede sacar.</li>
<li>El Ca²⁺ activa enzimas que destruyen la célula: <b>proteasas</b> (rompen proteínas), <b>lipasas</b> (rompen las membranas), <b>endonucleasas</b> (rompen el ADN) y la <b>óxido nítrico sintasa</b> (forma radicales libres).</li>
<li>La neurona muere y, al romperse, <b>suelta más glutamato</b>, que mata a las vecinas: es un círculo vicioso.</li>
</ol>
''')
A(fig(F.fig_excitotox(), 'Excitotoxicidad. Izquierda: una espina con demasiado glutamato, con los receptores de glutamato tipo NMDA abiertos y el citosol lleno de Ca²⁺ (bolitas azules). Derecha: la cadena desde la hipoxia hasta la muerte neuronal, que cierra un círculo vicioso.'))

# =====================================================================================
A('<h2>5.SINAPSIS CATECOLAMINÉRGICAS</h2>\n')
A('''<h3>Síntesis de las catecolaminas</h3>
<p>Las <b>catecolaminas</b> son tres: <b>dopamina, noradrenalina y adrenalina</b>. Se llaman así porque llevan un anillo «catecol» (un benceno con dos grupos OH). Las tres se fabrican <b>en la misma vía</b>, una detrás de otra, a partir del aminoácido <b>tirosina</b>:</p>
<ol>
<li><b>Tirosina → L-DOPA.</b> La <b>tirosina hidroxilasa</b> añade un OH al anillo. Es el <b>paso limitante</b>: el más lento, el que decide cuánta catecolamina se fabrica.</li>
<li><b>L-DOPA → dopamina.</b> La <b>DOPA descarboxilasa</b> quita el grupo carboxilo (sale CO₂).</li>
<li><b>Dopamina → noradrenalina.</b> La <b>dopamina β-hidroxilasa</b> añade un OH a la cadena lateral. Este paso ocurre <b>dentro de la vesícula</b>: la dopamina se mete en la vesícula y allí se convierte en noradrenalina.</li>
<li><b>Noradrenalina → adrenalina.</b> La <b>feniletanolamina N-metiltransferasa</b> (PNMT) añade un metilo (CH₃) al nitrógeno.</li>
</ol>
<p><b>¿Por qué unas neuronas liberan dopamina y otras noradrenalina?</b> Porque cada célula tiene las enzimas solo hasta el paso que le toca. Una neurona dopaminérgica no tiene dopamina β-hidroxilasa, así que la vía se para en la dopamina. Una noradrenérgica sí la tiene, pero no tiene PNMT. La adrenalina la fabrica sobre todo la <b>médula suprarrenal</b>, que la vierte a la sangre como hormona.</p>
''')
A(fig(F.fig_catecol(), 'La vía de síntesis de las catecolaminas. Arriba, la enzima de cada paso; abajo, lo que cambia en la molécula y dónde se para la vía en cada tipo de célula.'))
A('''<h3>Sinapsis noradrenérgicas</h3>
<p>Son las de las fibras posganglionares del sistema nervioso simpático, y también hay neuronas noradrenérgicas en el sistema nervioso central. El ciclo es así:</p>
<ul>
<li><b>Síntesis:</b> tirosina → DOPA → dopamina en el citosol del terminal; la dopamina entra en la vesícula y la dopamina β-hidroxilasa la convierte en noradrenalina.</li>
<li><b>Liberación:</b> por exocitosis sale todo el contenido de la vesícula: <b>noradrenalina + dopamina β-hidroxilasa + ATP</b>. (El ATP también es un neurotransmisor: se verá en las sinapsis purinérgicas.)</li>
<li><b>Autorregulación:</b> en el propio terminal hay <b>receptores α2 presinápticos</b>. Cuando hay mucha noradrenalina en la hendidura, se une a ellos y <b>frena la liberación</b> de más noradrenalina. Es un freno de retroalimentación negativa.</li>
<li><b>Eliminación:</b> sobre todo por recaptación, de dos tipos:
<ul><li><b>Recaptación 1:</b> vuelve al terminal presináptico. Allí, o se mete otra vez en vesículas, o la degrada la <b>monoamino oxidasa</b> (MAO), una enzima de la membrana externa de la mitocondria.</li>
<li><b>Recaptación 2:</b> entra en la célula postsináptica, donde la degradan la <b>catecol-O-metiltransferasa</b> (COMT) y la MAO.</li></ul></li>
</ul>
''')
A(fig(F.fig_noradrenergica(), 'La sinapsis noradrenérgica: síntesis en el terminal, paso final dentro de la vesícula, liberación junto a la dopamina β-hidroxilasa (DβH) y el ATP, freno por el receptor α2 presináptico, y eliminación por recaptación 1 (terminal, monoamino oxidasa) y recaptación 2 (célula postsináptica, catecol-O-metiltransferasa y monoamino oxidasa).'))
A('''<h3>Receptores adrenérgicos</h3>
<p>Tanto la adrenalina como la noradrenalina actúan sobre <b>los mismos receptores</b>, los <b>receptores adrenérgicos</b>. Todos son metabotrópicos. El cuadro parece complicado, pero se entiende fácil si se sigue una regla: los de <b>tipo 1 activan</b> algo y los de <b>tipo 2 inhiben</b> algo.</p>
<table class="tb"><tr><th>Receptor</th><th>Localización</th><th>Acción</th><th>Agonista fisiológico</th></tr>
<tr><td><b>α1</b></td><td>músculo liso de arterias y venas</td><td>contracción</td><td>noradrenalina desde fibras posganglionares simpáticas</td></tr>
<tr><td><b>α2</b></td><td>varicosidades simpáticas; sistema nervioso central</td><td>inhibición de la liberación de noradrenalina; inhibición de la actividad simpática</td><td>noradrenalina desde fibras posganglionares simpáticas y desde neuronas centrales</td></tr>
<tr><td><b>β1</b></td><td>nódulo sinusal</td><td>aumento de la frecuencia cardíaca</td><td>noradrenalina desde fibras posganglionares simpáticas</td></tr>
<tr><td><b>β1</b></td><td>músculo auricular y ventricular</td><td>aumento de la velocidad de conducción y de la contractilidad</td><td>noradrenalina desde fibras posganglionares simpáticas</td></tr>
<tr><td><b>β1</b></td><td>nódulo auriculoventricular y fibras de Purkinje</td><td>aumento de la velocidad de conducción</td><td>noradrenalina desde fibras posganglionares simpáticas</td></tr>
<tr><td><b>β2</b></td><td>músculo liso de arterias y venas (y de los bronquios)</td><td>relajación</td><td>adrenalina desde la médula suprarrenal</td></tr></table>
<p><b>Qué se ve en la tabla:</b></p>
<ul>
<li><b>α1</b> activa: contrae el músculo liso de los vasos. Funciona con ↑IP₃ y DAG.</li>
<li><b>α2</b> inhibe: es el receptor presináptico que se activa para <b>impedir que se libere más neurotransmisor</b>. Funciona bajando el AMPc.</li>
<li><b>β1</b> activa: está en el corazón y aumenta la frecuencia, la velocidad de conducción y la fuerza de contracción. Sube el AMPc.</li>
<li><b>β2</b> hace lo contrario que α1: <b>relaja</b> el músculo liso. Está sobre todo en los bronquios, las vías que llevan a los alvéolos (por eso los fármacos agonistas β2 abren los bronquios en el asma). También sube el AMPc.</li>
</ul>
<p><b>La afinidad.</b> Aunque las dos moléculas usan los mismos receptores, no se unen igual de bien:</p>
<ul>
<li>Los <b>α</b> tienen más afinidad por la <b>noradrenalina</b>: primero la noradrenalina y después la adrenalina.</li>
<li>El <b>β1</b> tiene una afinidad parecida por las dos, algo mayor por la adrenalina.</li>
<li>El <b>β2</b> tiene <b>muchísima más afinidad por la adrenalina</b> que por la noradrenalina. Por eso, en la tabla, su agonista fisiológico es la adrenalina que viene por la sangre desde la médula suprarrenal: cuando solo hay noradrenalina, el β2 apenas se entera.</li>
</ul>
''')
A(fig(F.fig_afinidad_adr(), 'Idea cualitativa de la afinidad de los receptores adrenérgicos por la noradrenalina y por la adrenalina.'))
A('''<h3>Sinapsis dopaminérgicas</h3>
<p>Funcionan igual que las noradrenérgicas, pero la vía se para en la dopamina: tirosina → DOPA → dopamina, que se guarda en vesículas. Tras liberarse, la dopamina se <b>recapta</b> al terminal (donde la degrada la monoamino oxidasa) o la degradan en la célula postsináptica la catecol-O-metiltransferasa y la monoamino oxidasa.</p>
<p><b>Receptores dopaminérgicos.</b> Todos son metabotrópicos, y se reparten en dos familias:</p>
<ul>
<li><b>D1 y D5:</b> activan la adenilil ciclasa (proteína G<sub>s</sub>): <b>↑AMPc</b>.</li>
<li><b>D2, D3 y D4:</b> inhiben la adenilil ciclasa (proteína G<sub>i</sub>): <b>↓AMPc</b>. Además, abren canales de K⁺ y cierran canales de Ca²⁺ (↑K⁺, ↓Ca²⁺), así que inhiben a la célula.</li>
</ul>
''')
A(fig(F.fig_dopamina(), 'La sinapsis dopaminérgica. A la izquierda, los receptores D1 y D5 (estimulan la adenilil ciclasa y sube el AMPc); a la derecha, los receptores D2, D3 y D4 (la inhiben y baja el AMPc).'))

# =====================================================================================
A('<h2>6.SINAPSIS SEROTONINÉRGICAS</h2>\n')
A('''<h3>Síntesis, almacenamiento e inactivación de la serotonina</h3>
<p>La <b>serotonina</b> o <b>5-hidroxitriptamina</b> (5-HT) es una amina que se fabrica a partir del aminoácido <b>triptófano</b>, en dos pasos que recuerdan mucho a los dos primeros de las catecolaminas:</p>
<ol>
<li><b>Triptófano → 5-hidroxitriptófano (5-HTP).</b> La <b>triptófano hidroxilasa</b> añade un OH al anillo. Es el paso limitante.</li>
<li><b>5-HTP → serotonina.</b> La <b>5-HTP descarboxilasa</b> quita el carboxilo (sale CO₂).</li>
</ol>
<p>Luego se guarda en vesículas y se libera. Se elimina sobre todo por <b>recaptación</b> al terminal, y allí la degrada la <b>monoamino oxidasa</b> (MAO), igual que a las catecolaminas.</p>
<p><b>Receptores serotoninérgicos.</b> Hay muchísimos (siete familias, con subtipos). Casi todos son metabotrópicos:</p>
<ul>
<li><b>5-HT1</b> (A, B, D…): inhiben la adenilil ciclasa (↓AMPc) y abren canales de K⁺.</li>
<li><b>5-HT2</b> (A, C…): activan la fosfolipasa C (↑IP₃ y DAG) y cierran canales de K⁺.</li>
<li><b>5-HT4, 5-HT6 y 5-HT7</b>: estimulan la adenilil ciclasa (↑AMPc).</li>
<li>La excepción es el <b>5-HT3</b>, que es <b>ionotrópico</b>: un canal por el que entra Na⁺.</li>
</ul>
''')
A(fig(F.fig_serotonina(), 'Izquierda: síntesis de la serotonina a partir del triptófano. Derecha: la sinapsis serotoninérgica, con su recaptación, la monoamino oxidasa (MAO) del terminal y los dos tipos de receptor: el 5-HT3 (canal) y los demás (proteína G).'))

# =====================================================================================
A('<h2>7.SINAPSIS GABAÉRGICAS</h2>\n')
A('''<h3>Síntesis e inactivación del GABA</h3>
<p>El <b>ácido γ-aminobutírico</b> (GABA) es el principal neurotransmisor <b>inhibidor</b> del sistema nervioso central (la glicina hace un papel parecido en la médula espinal). Lo curioso es que <b>se fabrica a partir del glutamato</b>, el principal excitador:</p>
<ul>
<li>En el terminal, el glutamato (que sale del α-cetoglutarato o de la glutamina, como antes) se convierte en GABA gracias a la <b>glutamato descarboxilasa</b> (GAD), que le quita un carboxilo.</li>
<li>El GABA se guarda en vesículas y se libera.</li>
<li>Se elimina por <b>recaptación</b>, al terminal y a la <b>glía</b>.</li>
<li>En la glía, la <b>GABA transaminasa</b> lo convierte en <b>semialdehído succínico</b>, que entra en el ciclo de Krebs. Del ciclo sale α-cetoglutarato, de ahí glutamato y, con la <b>glutamina sintetasa</b>, glutamina, que vuelve al terminal. Es el mismo reciclaje que el del glutamato.</li>
</ul>
''')
A(fig(F.fig_ciclo_gaba(), 'Síntesis e inactivación del GABA. En el terminal, la glutamato descarboxilasa (GAD) convierte el glutamato en GABA. Tras liberarse, lo recaptan el terminal y la glía; en la glía, la GABA transaminasa lo pasa a semialdehído succínico, que vuelve por el ciclo de Krebs a glutamato y a glutamina, que regresa al terminal.'))
A('''<h3>Receptor GABA tipo A</h3>
<p>Es <b>ionotrópico</b>: un <b>canal de Cl⁻</b> formado por <b>cinco subunidades</b> alrededor de un poro. Cuando se le unen dos moléculas de GABA, se abre y entra Cl⁻; la célula se hiperpolariza (o se queda «sujeta» cerca de E<sub>Cl</sub>, tema 13) y se aleja del umbral.</p>
<p>Lo interesante es que, además de los sitios para el GABA, tiene <b>sitios de unión para otras sustancias</b> que no lo abren solas, pero <b>refuerzan el efecto del GABA</b>:</p>
<ul>
<li>un sitio para las <b>benzodiacepinas</b> (fármacos ansiolíticos y para dormir, como el diazepam);</li>
<li>un sitio para los <b>barbitúricos</b> (anestésicos y antiepilépticos antiguos);</li>
<li>un sitio para los <b>esteroides</b> (neuroesteroides), dentro de la membrana;</li>
<li>y en la cara citosólica, <b>sitios de fosforilación</b>, por los que la célula lo regula.</li>
</ul>
<p>Por eso todas esas sustancias son depresoras del sistema nervioso: aumentan la inhibición que ya hace el GABA.</p>
''')
A(fig(F.fig_gabaa(), 'El receptor GABA tipo A: cinco subunidades alrededor de un poro de Cl⁻, con los sitios para el GABA, las benzodiacepinas, los barbitúricos y los esteroides, y los sitios de fosforilación en la cara citosólica.'))
A('''<h3>Receptor GABA tipo B</h3>
<p>Es <b>metabotrópico</b>, y tiene una estructura peculiar: es un <b>dímero</b> de dos receptores de siete segmentos transmembrana, el <b>R1</b>, que tiene el sitio donde se une el GABA, y el <b>R2</b>, que es el que activa la proteína G. Los dos están unidos por sus extremos citosólicos.</p>
<p>Va acoplado a una proteína <b>G<sub>i</sub></b>, que tiene tres efectos, todos inhibidores:</p>
<ul>
<li>el <b>dímero βγ abre canales de K⁺ GIRK</b>: sale K⁺ y la célula se hiperpolariza (como la acetilcolina en el corazón);</li>
<li>el <b>dímero βγ cierra canales de Ca²⁺</b> voltaje-dependientes: en el terminal presináptico, entra menos Ca²⁺ y se libera menos neurotransmisor;</li>
<li>la <b>subunidad α<sub>i</sub> inhibe la adenilil ciclasa</b>: baja el AMPc.</li>
</ul>
''')
A(fig(F.fig_gabab(), 'El receptor GABA tipo B: un dímero (R1 une el GABA, R2 activa la proteína G<sub>i</sub>). El dímero βγ abre el canal de K⁺ GIRK y cierra el canal de Ca²⁺; la subunidad α<sub>i</sub> inhibe la adenilil ciclasa (AC).'))

# =====================================================================================
A('<h2>8.SINAPSIS PURINÉRGICAS</h2>\n')
A('''<h3>El ATP y la adenosina como neurotransmisores</h3>
<p>Ya se vio en la sinapsis noradrenérgica que el ATP sale de las vesículas junto al neurotransmisor. El ATP, y la adenosina que queda cuando las ectoenzimas de la hendidura le quitan los fosfatos, también actúan sobre receptores propios: los <b>receptores purinérgicos</b>. Se dividen en dos familias:</p>
<ul>
<li><b>Receptores P1</b>, de <b>adenosina</b>: A1, A2A, A2B y A3. Todos son <b>metabotrópicos</b>. El A1 baja el AMPc y el A2 lo sube.</li>
<li><b>Receptores P2</b>, de <b>ATP</b> (y otros nucleótidos). Tienen dos subfamilias:
<ul><li><b>P2X</b>: <b>ionotrópicos</b> (canales catiónicos), del P2X1 al P2X7. Su ligando es el <b>ATP</b>.</li>
<li><b>P2Y</b>: <b>metabotrópicos</b>, del P2Y1 al P2Y14. Sus ligandos son el <b>ATP, el ADP, el UTP y el UDP</b>.</li></ul></li>
</ul>
''')
A(fig(F.fig_purinergicos(), 'Clasificación de los receptores purinérgicos: P1 (adenosina, metabotrópicos) y P2 (ATP), con los P2X ionotrópicos y los P2Y metabotrópicos.'))

# =====================================================================================
A('<h2>9.RESUMEN: MECANISMO DE ACCIÓN DE LOS PRINCIPALES NEUROTRANSMISORES</h2>\n')
A('''<p>Esta tabla junta todo lo anterior. Es la que conviene saberse: para cada neurotransmisor, sus receptores, el segundo mensajero y el efecto final sobre los canales.</p>
<table class="tb"><tr><th>Neurotransmisor</th><th>Receptor</th><th>Segundo mensajero</th><th>Efecto sobre los canales</th></tr>
<tr><td>Acetilcolina</td><td>nicotínico<br>M1, M3, M4, M5<br>M2 (cardíaco)</td><td>—<br>↑IP₃ y DAG<br>↓AMPc</td><td>↑Na⁺ y otros iones pequeños<br>↑Ca²⁺<br>↑K⁺</td></tr>
<tr><td>Dopamina</td><td>D1, D5<br>D2<br>D3, D4</td><td>↑AMPc<br>↓AMPc<br>↓AMPc</td><td><br>↑K⁺, ↓Ca²⁺<br></td></tr>
<tr><td>Noradrenalina</td><td>α1<br>α2<br>β1, β2, β3</td><td>↑IP₃ y DAG<br>↓AMPc<br>↑AMPc</td><td>↓K⁺<br>↑K⁺, ↓Ca²⁺<br></td></tr>
<tr><td>Serotonina (5-HT)</td><td>5-HT1<br>5-HT2<br>5-HT3<br>5-HT4</td><td>↓AMPc<br>↑IP₃ y DAG<br>—<br>↑AMPc</td><td>↑K⁺<br>↓K⁺<br>↑Na⁺<br></td></tr>
<tr><td>Adenosina</td><td>A1<br>A2</td><td>↓AMPc<br>↑AMPc</td><td></td></tr>
<tr><td>Glutamato</td><td>metabotrópicos<br>ionotrópicos tipo AMPA y kainato<br>ionotrópico tipo NMDA</td><td>↓AMPc o ↑IP₃ y DAG<br>—<br>—</td><td><br>↑Na⁺<br>↑Na⁺, ↑Ca²⁺</td></tr>
<tr><td>GABA</td><td>GABA tipo A<br>GABA tipo B</td><td>—<br>↓AMPc</td><td>↑Cl⁻<br>↑K⁺, ↓Ca²⁺</td></tr></table>
<p>«—» quiere decir que el receptor es un canal y no necesita segundo mensajero. Con la regla de siempre se deduce casi todo: lo que <b>abre canales de Na⁺ o Ca²⁺</b> excita; lo que <b>abre canales de K⁺ o Cl⁻</b> (o cierra los de Ca²⁺) inhibe.</p>
''')

# =====================================================================================
A('<h2>10.LO QUE HAY QUE LLEVAR SABIDO</h2>\n')
A('''<ul>
<li>Sinapsis <b>rápida (ionotrópica)</b>: el receptor es un canal (acetilcolina en el receptor nicotínico; glutamato en los tipos NMDA, AMPA y kainato; GABA tipo A; glicina). Sinapsis <b>lenta (metabotrópica)</b>: segundo mensajero que modifica un canal (acetilcolina en el muscarínico, catecolaminas, GABA tipo B, glutamato metabotrópico).</li>
<li><b>Neuropéptidos</b>: cadenas de aminoácidos, neurotransmisores o neuromoduladores, siempre metabotrópicos; concentración pM, sin recaptación ni inactivación, salen de cortar precursores (POMC). Familias: opioides, gastrointestinales, hipotalámicos e hipofisarios. Se <b>colocalizan</b> con un neurotransmisor clásico (vesículas grandes que salen con alta frecuencia).</li>
<li><b>Acetilcolina</b>: acetil-CoA + colina → (colina acetiltransferasa) → ACh + CoA. En la hendidura, acetilcolinesterasa → acetato + colina; la colina se recapta. Receptores: nicotínico (ionotrópico; nicotina, curare) y muscarínico (metabotrópico, M1–M5; muscarina, atropina).</li>
</ul>
<ul>
<li><b>Glutamato</b>: del α-cetoglutarato (Krebs) o de la glutamina (glutaminasa). Recaptación por el terminal y la glía; en la glía, glutamina sintetasa → glutamina, que vuelve. Ionotrópicos tipo AMPA, tipo kainato y tipo NMDA (glicina coagonista, tapón de Mg²⁺, deja pasar Ca²⁺). Metabotrópicos: 8 tipos, 3 grupos (I: fosfolipasa C; II y III: adenilil ciclasa). En exceso: excitotoxicidad (hipoxia).</li>
<li><b>Catecolaminas</b>: tirosina → (tirosina hidroxilasa, paso limitante) L-DOPA → (DOPA descarboxilasa) dopamina → (dopamina β-hidroxilasa, en la vesícula) noradrenalina → (PNMT) adrenalina. Se liberan NA + DβH + ATP; α2 presináptico frena; recaptación 1 (terminal, MAO) y 2 (postsináptica, COMT y MAO).</li>
<li><b>Adrenérgicos</b>: α1 contrae vasos (IP₃), α2 inhibe la liberación (↓AMPc), β1 corazón (↑AMPc), β2 relaja (↑AMPc). Afinidad: α, noradrenalina; β2, muchísimo más adrenalina. <b>Dopaminérgicos</b>: D1 y D5 ↑AMPc; D2, D3 y D4 ↓AMPc.</li>
</ul>
<ul>
<li><b>Serotonina</b>: triptófano → (triptófano hidroxilasa) 5-HTP → (5-HTP descarboxilasa) 5-HT; recaptación y MAO. Receptores metabotrópicos salvo el 5-HT3 (canal).</li>
<li><b>GABA</b>: glutamato → (glutamato descarboxilasa) GABA; recaptación al terminal y a la glía (GABA transaminasa → semialdehído succínico → Krebs). GABA tipo A: canal de Cl⁻ con sitios para benzodiacepinas, barbitúricos y esteroides. GABA tipo B: dímero R1 + R2, G<sub>i</sub>: abre K⁺ (GIRK), cierra Ca²⁺, ↓AMPc.</li>
<li><b>Purinérgicos</b>: P1 (adenosina; A1, A2A, A2B, A3; metabotrópicos) y P2 (ATP): P2X ionotrópicos (ATP), P2Y metabotrópicos (ATP, ADP, UTP, UDP).</li>
</ul>
''')

html = head + '<body>\n\n' + ''.join(c) + '\n</body>\n</html>\n'
open(H, 'w').write(html)
print('ok', len(html))
