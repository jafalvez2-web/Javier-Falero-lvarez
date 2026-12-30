"""Genera tema15_apuntes.html (Tema 15: introducción a la sinapsis). Después: fracciones.py y maquetar.py."""
import re
import figs_t15 as F
import figs_t13 as F13
import figs_t13b as F13b

H = '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema15/tema15_apuntes.html'
MODELO = '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema13/tema13_apuntes.html'

m = open(MODELO).read()
head = m[:m.find('<body')]
head = re.sub(r'<title>.*?</title>', '<title>Tema 15 · Introducción a la sinapsis</title>', head, flags=re.S)
head = re.sub(r'<script.*?</script>', '', head, flags=re.S)

def fig(svg, cap):
    return f'<figure>{svg}<figcaption>{cap}</figcaption></figure>\n'

def caja(t, html):
    return f'<div class="caja"><div class="tit">{t}</div>{html}</div>\n'

NO = ''

c = []
A = c.append

A('''<h1>TEMA 15 : INTRODUCCIÓN<br>A LA SINAPSIS</h1>
<hr class="regla"><div class="portada"><div class="curso">Biofísica · 2.º curso</div><div class="autor">Javier Falero Álvarez<br>Grado en Bioquímica · Universidad de Sevilla</div></div><div class="indice"><div class="tit">Índice</div><ol></ol></div>

<p>En el tema 13 se vio que a una neurona le llegan miles de señales y las integra, y en el tema 14 cómo se comunican las células en general. Este tema se centra en el <b>sitio concreto donde una célula le pasa información a otra</b>: la <b>sinapsis</b>. Hay dos tipos, muy distintos entre sí:</p>
<ol>
<li><b>Sinapsis eléctricas:</b> el citoplasma de una célula se comunica directamente con el de la otra por unos poros, y la señal pasa sin intermediarios.</li>
<li><b>Sinapsis químicas:</b> una célula libera una molécula, el <b>neurotransmisor</b>, que cruza un espacio y actúa sobre los receptores de la otra. En los mamíferos son las más abundantes, y por eso son en las que más se va a profundizar: qué pasa antes de la sinapsis (fenómenos presinápticos), qué pasa después (fenómenos postsinápticos) y cómo se comporta la sinapsis en conjunto, incluido cómo cambia con el uso.</li>
</ol>
''')

# =====================================================================================
A('<h2>1.LA SINAPSIS: CONCEPTO Y TIPOS</h2>\n')
A('''<h3>Concepto</h3>
<p>Una <b>sinapsis</b> es una <b>estructura de yuxtaposición de dos membranas celulares en la que se produce la transmisión de información entre dos células</b>. «Yuxtaposición» quiere decir que las dos membranas están una al lado de la otra, muy cerca.</p>
<p>Ojo con la definición, porque es más general de lo que se suele poner. Muchas veces se define como «la unión de dos membranas en la que se transmite información <b>desde una neurona</b> a otra célula». Eso es cierto en la sinapsis química, pero <b>no en la eléctrica</b>: hay sinapsis eléctricas entre hepatocitos y entre muchísimos otros tipos de células que no son neuronas. Por eso la definición buena no dice «neurona»: solo dice que hay dos membranas juntas y que sirven para pasar información.</p>
<p><b>Los dos tipos.</b></p>
<ul>
<li>En las <b>eléctricas</b>, la señal pasa directamente del citoplasma de una célula al citoplasma de la otra. Y no solo pasa la señal eléctrica (los iones): también pueden pasar otras moléculas pequeñas.</li>
<li>En las <b>químicas</b>, es necesariamente una molécula la que va del elemento presináptico de una célula a la otra célula. A esa molécula se le llama <b>neurotransmisor</b>. Se llama así <b>cuando está haciendo esa función</b>: hay sustancias que también actúan como hormonas (la noradrenalina, por ejemplo), pero cuando están en la sinapsis son neurotransmisores.</li>
</ul>
''')
A('''<h3>Cajal: continuidad o contigüidad</h3>
<p>El concepto de sinapsis sale de los trabajos de <b>Santiago Ramón y Cajal</b>. Sus preparaciones, que se conservan en el Instituto Cajal de Madrid, están teñidas con la <b>técnica de Golgi</b> (de Camillo Golgi), que tiñe neuronas sueltas enteras, con todas sus ramas.</p>
<p>A principios del siglo XX había dos ideas enfrentadas:</p>
<ul>
<li>La <b>teoría reticular</b>: al ver esas preparaciones, mucha gente pensaba que las neuronas se comunicaban unas con otras directamente, por <b>continuidad</b>, como si todo el sistema nervioso fuera una única red, un cable eléctrico en el que se pasa de una célula a la otra sin interrupción.</li>
<li>Lo que defendió Cajal: no hay continuidad sino <b>contigüidad</b>. Las neuronas están muy cerca, pero no se pasa de una a otra: <b>cada célula es independiente de las demás</b>. Es la <b>doctrina de la neurona</b>.</li>
</ul>
''')
A(fig(F.fig_reticular(), 'Las dos ideas de principios del siglo XX. Izquierda: la teoría reticular, una sola red continua. Derecha: la doctrina de la neurona de Cajal, con células independientes que se tocan sin fundirse (en la lupa, el hueco entre el terminal y la otra célula).'))
A('''<p>Con el tiempo se vio que, en cierto modo, <b>las dos tenían algo de razón</b>. En las primeras décadas del siglo XX todo apuntaba a que las neuronas eran independientes, y lo son. Pero cuando se empezaron a usar técnicas de electrofisiología se encontraron neuronas que sí estaban comunicadas directamente con otras: las sinapsis eléctricas. En el sistema nervioso central de un mamífero lo que hay sobre todo son sinapsis químicas (alguna eléctrica hay, pero muy pocas); en los invertebrados, en cambio, hay muchísimas sinapsis eléctricas.</p>
''')

# =====================================================================================
A('<h2>2.SINAPSIS ELÉCTRICAS</h2>\n')
A('''<h3>Estructura</h3>
<p>Imagina dos células, por ejemplo de una capa epitelial, una al lado de la otra. Para conectarse, sus membranas se acercan muchísimo (yuxtaposición) y en cada membrana hay unas proteínas que forman un poro: los <b>conexones</b>. Un conexón de una membrana se coloca justo enfrente de un conexón de la otra, y los dos poros alineados forman un <b>canal hidrofílico</b> que conecta un citoplasma con el otro. Por eso a esta unión también se la llama <b>unión gap</b> (<i>gap junction</i>, «unión en hendidura»).</p>
<p><b>¿Cuánto espacio queda entre las dos membranas?</b> Muy poco: unos <b>2 nm</b>. Los autores no dan siempre la misma cifra, pero todos coinciden en lo importante: la distancia entre las dos células es <b>menor que el grosor de una membrana</b>. Están pegadísimas.</p>
<p><b>Qué pasa por el poro.</b> La señal puede ser eléctrica (iones como K⁺, Na⁺ o Ca²⁺), pero también <b>cualquier molécula de menos de unos 1500 daltons</b>: el ATP, el AMP cíclico, el IP<sub>3</sub>, el GMP cíclico… casi todos los segundos mensajeros. Lo que <b>no</b> puede pasar son las proteínas, que son demasiado grandes. Así que, aunque se llamen «eléctricas», por ellas pasan muchas más cosas que la electricidad.</p>
<p><b>Qué es un dalton.</b> Es la unidad en la que se mide la masa de las moléculas: un átomo de hidrógeno pesa más o menos 1 dalton. Un ion o el ATP (unos 500 daltons) pesan poco y caben por el poro; una proteína normal pesa decenas de miles de daltons (se escribe en kilodaltons, kDa) y no cabe.</p>
''')
A(fig(F.fig_gap3d(), 'Una sinapsis eléctrica cortada de lado. Arriba la membrana de la célula 1 y abajo la de la célula 2, separadas solo unos 2 nm. Cada pareja de conexones enfrentados forma un canal de agua de citoplasma a citoplasma: por él pasan iones y moléculas pequeñas (AMPc, ATP, IP<sub>3</sub>…), en los dos sentidos; una proteína no cabe.'))

A('''<h3>El conexón y las conexinas</h3>
<p>Cada <b>conexón</b> está formado por <b>seis proteínas</b> llamadas <b>conexinas</b>, colocadas en círculo alrededor del poro.</p>
<ul>
<li>Las conexinas se nombran por su <b>peso molecular</b>: la <b>conexina 36</b> pesa unos 36 kilodaltons, la <b>conexina 26</b> unos 26 kilodaltons, y así todas.</li>
<li>Cada conexina, pese lo que pese, tiene <b>cuatro segmentos transmembrana</b>. Tanto el extremo <b>amino</b> (N) como el <b>carboxilo</b> (C) quedan en el <b>citosol</b>.</li>
<li>En esa parte citosólica hay <b>sitios de fosforilación</b>, y por ahí se puede regular la sinapsis (se ve más abajo).</li>
</ul>
<p><b>¿Cómo se cierra el poro?</b> Igual que el diafragma de las cámaras de fotos antiguas: las seis conexinas <b>giran</b> entre sí, y en la nueva posición ya no queda un poro hidrofílico en el centro, sino que no hay nada. El canal deja de conducir.</p>
''')
A(fig(F.fig_conexon(), '1: el conexón visto desde arriba; las seis conexinas dejan un poro de agua en el centro y, al girar, lo cierran. 2: una conexina sola, con sus cuatro segmentos transmembrana, los dos extremos (N y C) en el citosol y los sitios de fosforilación (P) en el extremo C.'))

A('''<h3>Características biofísicas</h3>
<p><b>1. La señal.</b> Como se ha dicho, puede ser eléctrica o pueden ser moléculas de menos de unos 1500 daltons.</p>
<p><b>2. Hay retraso sináptico, aunque pequeño.</b> Algunos libros dicen que en la sinapsis eléctrica no hay retraso, pero sí lo hay, y se entiende con lo del tema 10. ¿De qué dependía la constante de longitud λ? De la resistencia axial: cuanto <b>menor es el diámetro</b> del conductor, mayor es la resistencia axial, menor es λ y peor se transmite la señal. Aquí el «conductor» es el poro de los conexones, que es estrechísimo. Así que por ahí la señal va <b>más despacio</b> que por cualquier otro sitio (que por la dendrita o el soma), y eso da un pequeño retraso.</p>
<p><b>3. Llega más pequeña a la segunda célula.</b> (Dos células unidas por una sinapsis eléctrica se llaman <b>acopladas</b>: lo que le pasa a una le llega a la otra.) El experimento: se inyecta un pulso de corriente en una célula, sin llegar a disparar un potencial de acción, y se registra el voltaje en las dos células. En la segunda también se ve el cambio de voltaje, pero <b>más pequeño</b>. ¿Por qué? Piénsalo antes de seguir leyendo.</p>
<ul>
<li>Primera razón: la <b>resistencia axial</b> del poro, que es muchísimo mayor, y hace que la señal ya se reduzca al pasar.</li>
<li>Segunda razón, muy sencilla: los <b>canales de fuga</b>. De la corriente que se inyecta en la primera célula, una parte se pierde por sus canales de fuga y solo otra parte entra en la segunda célula. No entra toda. Así que la corriente que produce la señal en la segunda célula siempre es menor que la que se inyectó en la primera.</li>
</ul>
<p><b>Qué se ve en el dibujo.</b> A la izquierda, las dos células y los tres electrodos: uno inyecta corriente en la célula 1 (I), otro registra su voltaje (V<sub>1</sub>) y el tercero registra el voltaje de la célula 2 (V<sub>2</sub>). A la derecha, tres registros frente al tiempo (eje horizontal, hacia la derecha): arriba, el pulso de corriente inyectado; en medio, V<sub>1</sub>; abajo, V<sub>2</sub>. En los dos registros de voltaje, hacia arriba es que el voltaje sube (la célula se despolariza). La curva de V<sub>2</sub> sube mucho menos que la de V<sub>1</sub>.</p>
''')
A(fig(F.fig_acople(), 'El experimento de las dos células acopladas. Se inyecta un pulso de corriente en la célula 1 y se registra el voltaje en las dos. En la célula 2 la respuesta es más pequeña (y algo más lenta): parte de la corriente se escapa por las fugas de la célula 1 (flechas rojas) y el poro del conexón tiene mucha resistencia.'))
A('''<p><b>4. Son bidireccionales.</b> Igual que se puede pinchar en la célula 1 y registrar en la 2, se puede pinchar en la 2 y registrar en la 1: la señal pasa en los dos sentidos.</p>
<p><b>Las que rectifican.</b> Hay algunas sinapsis eléctricas que <b>rectifican</b>: no conducen igual en un sentido que en otro, sino que un sentido está favorecido. Son conexones con algo de <b>sensibilidad al voltaje</b>: según la diferencia de voltaje entre las dos células, el poro se cierra un poco o no. Como lo que tiene que pasar son iones, lo fundamental es el diámetro que queda libre: si se cierra un poco, conduce peor. Así, cuando una célula está más positiva que la otra conduce mejor que cuando es al revés. Siguen siendo bidireccionales, pero no conducen igual de bien en los dos sentidos.</p>
''')

A('''<h3>Regulación</h3>
<p>La comunicación entre las dos células se puede abrir o cerrar. Hay cuatro formas de regularla:</p>
<ul>
<li><b>El pH.</b> Si el citosol de una célula se acidifica mucho (aumentan los protones, baja el pH), la sinapsis eléctrica <b>se cierra</b>: las conexinas giran y cierran el poro.</li>
<li><b>El calcio intracelular.</b> Si aumenta mucho el Ca²⁺ en el citosol, también se cierra.</li>
<li><b>El voltaje</b>, en algunas: en las que rectifican.</li>
<li><b>La fosforilación</b>, en los sitios de la parte citosólica de las conexinas: cambia su conformación y hace que conduzcan más o menos.</li>
</ul>
<p><b>¿Por qué se cierra con el pH bajo o con mucho calcio?</b> Porque las dos señales van a generar <b>apoptosis</b> (la muerte celular programada, en la que la célula se desmonta a sí misma): son señales de una célula que se está muriendo. Cerrando las uniones, esa célula queda aislada y no arrastra a sus vecinas.</p>
''')
A('''<h3>Un ejemplo de regulación por fosforilación: los fotorreceptores de los peces</h3>
<p>En los fotorreceptores de algunos peces, a través de una proteína que ya conocemos del tema 14, la <b>proteína G<sub>s</sub></b>, se activa la <b>adenilil ciclasa</b>, sube el AMPc, se activa la <b>proteína quinasa A</b> (PKA) y esta fosforila a la <b>conexina 36</b> de esos fotorreceptores.</p>
<ul>
<li>Esto ocurre <b>de noche</b>: de noche los fotorreceptores están <b>acoplados</b> entre sí.</li>
<li><b>De día</b> ocurre lo contrario: el acoplamiento es menor. De hecho, hay unas <b>diez veces</b> menos acoplamiento de día que de noche.</li>
</ul>
<p><b>¿Para qué?</b> Muchos peces viven y se alimentan de noche, y una de sus vías para orientarse es la visión. Si los fotorreceptores están más conectados entre sí, con menos luz pueden ver mejor: la señal de cada uno se suma con la de sus vecinos. Se pierde <b>definición</b> (se ve más borroso), pero se ve. De día no necesitan eso, así que se desacoplan y ven con más definición. Algo parecido se verá entre los conos y los bastones, aunque por otro motivo.</p>
<p>Lo importante no es el detalle del mecanismo (es bastante más complejo, y la misma molécula, la adenosina, participa de día y de noche), sino la idea: <b>las conexinas se pueden fosforilar, con la fosforilación se regula la conectividad entre células, y con ese cambio de conectividad cambia la función</b>.</p>
''')
A(fig(F.fig_peces(), 'Fotorreceptores de pez unidos por sinapsis eléctricas. De noche, la cascada G<sub>s</sub> → adenilil ciclasa → AMPc → PKA fosforila la conexina 36 y los fotorreceptores quedan acoplados: la señal se reparte entre los vecinos. De día, la conexina 36 apenas está fosforilada y el acoplamiento es unas diez veces menor.'))

A('''<h3>Localización y función</h3>
<p><b>Dónde están.</b></p>
<ul>
<li>En el <b>sistema nervioso central</b>: pocas en los mamíferos, muchísimas en los invertebrados.</li>
<li>En <b>glándulas</b>: por ejemplo, en los islotes de Langerhans del páncreas, las <b>células β</b>, que fabrican la insulina, están unidas entre sí por sinapsis eléctricas (se verá en el tema de las células secretoras).</li>
<li>En el <b>músculo liso</b> y en el <b>músculo cardíaco</b>.</li>
</ul>
<p><b>Para qué sirven.</b> Hay dos funciones fundamentales:</p>
<ol>
<li><b>Respuesta sincrónica de un conjunto de células.</b> Siempre que hay sinapsis eléctricas, la señal va muy rápido de una célula a otra y todas responden a la vez. Por eso el corazón se contrae como un todo.</li>
<li><b>Acoplamiento metabólico</b> (además del eléctrico). El ejemplo es el <b>hígado</b>.</li>
</ol>
<p><b>El ejemplo del hígado, paso a paso.</b></p>
<ol>
<li>Los hepatocitos tienen inervación del <b>sistema nervioso simpático</b>. El simpático, en general, se activa con la actividad, con el estrés: por ejemplo, aumenta la frecuencia cardíaca. En cambio, en el aparato digestivo lo que hace es <b>inhibir</b>: si me pongo a correr, no tiene sentido hacer la digestión.</li>
<li>Si me pongo a correr, necesito glucosa en la sangre. ¿Qué va a generar el simpático en el hígado, glucogénesis o glucogenólisis? <b>Glucogenólisis</b>: romper glucógeno para dar glucosa a la sangre.</li>
<li>Lo hace a través de una proteína G: la adrenalina sube el AMPc y se pone en marcha la glucogenólisis.</li>
<li>Pero <b>no todos los hepatocitos están directamente inervados</b>. ¿Cómo responden los que no tienen nervio? El AMPc del hepatocito inervado <b>pasa por la sinapsis eléctrica</b> al de al lado, y también allí se produce la glucogenólisis; e incluso a un tercero.</li>
<li>La prueba: en un ratón <i>knockout</i> (un ratón al que se le ha quitado un gen, aquí el de la conexina del hígado, así que no tiene esas sinapsis eléctricas), las respuestas fallan. Ante una <b>hipoglucemia</b> (poca glucosa en sangre), la glucosa sube, pero no hasta el nivel que debería.</li>
</ol>
''')
A(fig(F.fig_higado(), 'Acoplamiento metabólico en el hígado. Solo el primer hepatocito tiene terminal simpático; la adrenalina sube su AMPc (puntos rojos), que pasa por las sinapsis eléctricas a los hepatocitos vecinos, cada vez en menor cantidad. Todos los que reciben AMPc hacen glucogenólisis y sueltan glucosa a la sangre.'))
A('''<p>Así que existe un acoplamiento <b>metabólico</b> que no tiene nada que ver con la electricidad. De hecho, las señales de verdad entre hepatocitos no son eléctricas sino metabólicas: aunque se llame «sinapsis eléctrica» o <i>gap junction</i>, hay uniones que no tienen nada que ver con la electricidad.</p>

''')

# =====================================================================================
A('<h2>3.SINAPSIS QUÍMICAS: ESTRUCTURA Y FENÓMENOS PRESINÁPTICOS</h2>\n')
A('''<h3>Las tres partes</h3>
<p>La sinapsis química es totalmente distinta. En su visión clásica (luego se verá que hay excepciones) tiene tres partes:</p>
<ol>
<li>El <b>elemento presináptico</b>, donde están las <b>vesículas sinápticas</b> llenas de neurotransmisor.</li>
<li>La <b>hendidura sináptica</b>: el espacio entre las dos membranas, al que se libera el neurotransmisor. Mide <b>30–50 nm</b>, más de diez veces más que en la eléctrica.</li>
<li>El <b>elemento postsináptico</b>, donde están los <b>receptores</b> de ese neurotransmisor.</li>
</ol>
<p>La sinapsis química siempre va de una <b>neurona</b> a otra célula, que puede ser <b>otra neurona, un músculo o una célula glandular</b>: son las tres dianas posibles de una neurona.</p>
<p><b>El retraso sináptico.</b> En la eléctrica el retraso venía solo de la resistencia del poro. En la química es mucho mayor, porque tienen que pasar muchas cosas seguidas:</p>
<ol>
<li>Llega el potencial de acción al terminal.</li>
<li>Se abren los canales de Ca²⁺ voltaje-dependientes.</li>
<li>El Ca²⁺ entra en el terminal.</li>
<li>El Ca²⁺ hace que la vesícula se fusione con la membrana presináptica.</li>
<li>El neurotransmisor difunde por la hendidura.</li>
<li>Se une al receptor y el receptor se abre.</li>
</ol>
<p>¿Cuánto tarda todo esto? Por término medio, unos <b>0,5 ms</b>. Y aun así, para que sea tan poco, todo tiene que estar muy preparado. Interesa que sea rápido: el sistema nervioso es una estructura hecha para llevar la información muy deprisa, y si la sinapsis tardara mucho «se acabó la carrera». En los reflejos del tema 13 había varias sinapsis en serie (la aferente sensorial, una interneurona…): si cada una se retrasara mucho, todo se retrasaría.</p>
''')
A(fig(F.fig_quimica3d(), 'Una sinapsis química cortada por la mitad. Arriba el terminal presináptico, con sus vesículas y los canales de Ca²⁺ voltaje-dependientes de la zona activa; una vesícula se está fusionando y suelta neurotransmisor a la hendidura (30–50 nm). Abajo, la membrana postsináptica con sus receptores: el del centro tiene el neurotransmisor unido y está abierto. A la derecha, los seis pasos que suman el retraso sináptico.'))

A('''<h3>Localización</h3>
<p>Una neurona tiene dendritas, soma y axón. Por lo que se sabe hasta ahora, ¿qué parte libera el neurotransmisor? El <b>axón</b>. Así que lo lógico serían las sinapsis:</p>
<ul>
<li><b>Axodendríticas</b> (del axón a una dendrita) y <b>axosomáticas</b> (del axón al soma): son <b>las más frecuentes</b>.</li>
<li><b>Axoaxónicas</b> (del axón a otro axón): ya no son tan lógicas, pero también ocurren.</li>
<li><b>Dendrodendríticas</b> e incluso <b>dendrosomáticas</b>: las dendritas también pueden liberar neurotransmisor. Son muy raras, muy infrecuentes.</li>
</ul>
''')
A(fig(F.fig_localizacion(), 'Dónde puede estar una sinapsis química sobre una neurona: axodendrítica y axosomática (las más frecuentes), axoaxónica (menos frecuente) y dendrodendrítica (rara).'))

A('''<h3>Diferencias entre sinapsis eléctricas y químicas</h3>
<table class="tb"><tr><th>Sinapsis eléctrica</th><th>Sinapsis química</th></tr>
<tr><td>Espacio extracelular muy reducido (unos 2 nm)</td><td>Espacio extracelular mayor (30–50 nm), más de diez veces más</td></tr>
<tr><td>Continuidad citoplasmática</td><td>Sin continuidad citoplasmática: entre las dos células hay espacio extracelular</td></tr>
<tr><td>Mediada por corriente iónica (y moléculas pequeñas)</td><td>Mediada por neurotransmisores</td></tr>
<tr><td>Retraso sináptico pequeño</td><td>Retraso sináptico de unos 0,5 ms</td></tr>
<tr><td>Bidireccional</td><td>Unidireccional, del elemento presináptico al postsináptico</td></tr></table>
<p><b>¿Por qué la química es unidireccional?</b> Porque quien tiene las vesículas y libera el neurotransmisor es el elemento presináptico, y quien tiene los receptores es el postsináptico: difícilmente puede ir al revés. Eso es «en general», lo clásico; se verá alguna excepción. Y ojo con la eléctrica: aunque se diga «mediada por corriente iónica», ya se ha visto que no siempre es solo eso, y en los hepatocitos ni siquiera lo es.</p>
''')

# =====================================================================================
A('<h3>Fenómenos presinápticos</h3>\n<p>Lo que viene ahora es todo lo que pasa en el elemento presináptico: qué molécula cuenta como neurotransmisor, cómo se fabrica, cómo se libera y cómo se retira.</p>\n')
A('''<h3>Criterios para considerar a una sustancia como neurotransmisor</h3>
<p>Son las características clásicas de un neurotransmisor. Son bastante obvias:</p>
<ol>
<li><b>Se acumula en los terminales presinápticos y se libera tras la despolarización</b> del terminal.</li>
<li><b>Su efecto en la membrana postsináptica es a través de receptores específicos.</b></li>
<li><b>Debe ser inactivado o recaptado (o las dos cosas) tras su liberación.</b></li>
<li><b>Si se aplica experimentalmente a una preparación neuronal, debe provocar efectos similares</b> a los que induce de forma natural. Si hace exactamente lo mismo, podemos decir que sí es el neurotransmisor.</li>
</ol>
<p><b>Neurotransmisor o neuromodulador.</b> El tercer criterio es interesante, porque es <b>la única diferencia</b> entre los neurotransmisores y los <b>neuromoduladores</b>: los neurotransmisores se inactivan o se recaptan, y los neuromoduladores <b>ni se inactivan ni se recaptan</b>. Incluso la misma molécula puede actuar como neurotransmisor o como neuromodulador.</p>
''')
A('''<h3>Sustancias propuestas como neurotransmisores</h3>
<p>Hay unas que son <b>moléculas pequeñas</b> y otras más grandes, los <b>neuropéptidos</b>. Entre las pequeñas:</p>
<table class="tb"><tr><th>Grupo</th><th>Moléculas</th></tr>
<tr><td>Acetilcolina</td><td>acetilcolina</td></tr>
<tr><td>Aminas biógenas</td><td>las catecolaminas (dopamina, noradrenalina y adrenalina), la serotonina y la histamina</td></tr>
<tr><td>Aminoácidos</td><td>aspartato, ácido γ-aminobutírico (GABA), glutamato y glicina</td></tr>
<tr><td>Purinas</td><td>ATP y adenosina</td></tr>
<tr><td>Gases</td><td>monóxido de carbono (CO) y óxido nítrico (NO)</td></tr></table>
<p>De todos ellos, <b>los más importantes son el glutamato y el GABA</b>.</p>
<p><b>Los gases rompen las reglas.</b> El monóxido de carbono y el óxido nítrico están aceptados como neurotransmisores, pero son gases:</p>
<ul>
<li><b>No se acumulan</b> en el terminal presináptico: se sintetizan en el momento.</li>
<li>No actúan a través de un receptor de membrana: <b>atraviesan la membrana</b> y tienen su diana dentro de la célula. Por ejemplo, la guanilil ciclasa soluble es diana de los dos.</li>
<li>Incluso se pueden sintetizar en el <b>elemento postsináptico</b> e ir al presináptico, al revés de lo clásico.</li>
</ul>
<p>Todo lo demás de la lista son neurotransmisores clásicos. Los gases se pueden incluir entre los neurotransmisores, pero la verdad es que no comparten con los demás algunas de sus características.</p>
''')

A('''<h3>Síntesis y almacenamiento de los neurotransmisores</h3>
''' + NO + '''<p>Depende de si el neurotransmisor es un péptido o una molécula pequeña, y la razón es lógica: ¿dónde están los ribosomas que fabrican proteínas? En el soma, no en el terminal.</p>
<ul>
<li><b>Los neuropéptidos</b> son proteínas pequeñas, así que se fabrican como cualquier proteína de secreción: en el <b>retículo endoplásmico rugoso del soma</b>, pasan por el <b>aparato de Golgi</b>, se empaquetan en <b>vesículas grandes</b> y viajan por el axón hasta el terminal (transporte axónico, por los microtúbulos). Si se gastan, el terminal no puede fabricar más por sí mismo: tienen que llegar del soma.</li>
<li><b>Los aminoácidos y las aminas</b> se pueden sintetizar <b>en el propio terminal presináptico</b>. Las enzimas sí vienen del soma, pero una vez en el terminal fabrican el neurotransmisor a partir de un precursor que se capta del medio. Después, un transportador lo mete en <b>vesículas pequeñas</b>. Así el terminal puede reponer rápidamente lo que libera.</li>
</ul>
''')
A(fig(F.fig_sintesis(), 'Las dos vías de síntesis. A la izquierda, los neuropéptidos: retículo rugoso y Golgi del soma, y viaje en vesículas grandes (de centro oscuro) por el axón. A la derecha, en el terminal: una enzima fabrica el neurotransmisor a partir de un precursor (bolita amarilla) y se guarda en vesículas pequeñas.'))

A('''<h3>Liberación del neurotransmisor</h3>
''' + NO + '''<p>Las vesículas no están todas igual de listas. Se pueden imaginar como gente en la cola de un autobús: unas esperan lejos y otras ya están en la puerta. Hay dos etapas:</p>
<ol>
<li><b>Acercamiento.</b> Las vesículas pasan de las <b>posiciones de reserva</b> (unidas al citoesqueleto, lejos de la membrana) a la posición de <b>ancladas</b> a la membrana, en la <b>zona activa</b>, justo al lado de los canales de Ca²⁺ voltaje-dependientes.</li>
<li><b>Fusión con la membrana citoplasmática.</b> Cuando llega el potencial de acción se abren los canales de Ca²⁺ voltaje-dependientes. Como fuera hay unas 10 000 veces más Ca²⁺ que dentro (tema 14), entra mucho Ca²⁺ justo al lado de las vesículas ancladas, y eso dispara su fusión con la membrana: la vesícula se abre a la hendidura y suelta el neurotransmisor. Es la <b>exocitosis</b>.</li>
</ol>
<p>Por qué la vesícula tiene que estar ya anclada se entiende con el retraso de 0,5 ms: no da tiempo a que una vesícula venga desde lejos. Las proteínas que hacen todo esto (las SNARE: sinaptobrevina, sintaxina y SNAP-25, y el sensor de Ca²⁺, la sinaptotagmina) se ven en el tema 17.</p>
''')
A(fig(F.fig_liberacion(), 'La liberación en cuatro pasos, en el borde inferior del terminal. 1: vesículas de reserva, unidas al citoesqueleto. 2: una vesícula anclada en la zona activa, junto a los canales de Ca²⁺ voltaje-dependientes. 3: llega el potencial de acción y entra Ca²⁺. 4: la vesícula se fusiona con la membrana y suelta el neurotransmisor a la hendidura.'))

A('''<h3>Eliminación del neurotransmisor</h3>
''' + NO + '''<p>Para que la sinapsis sirva para mandar señales, el neurotransmisor tiene que <b>desaparecer rápido</b> de la hendidura: si se quedara, el receptor seguiría activado y la siguiente señal no se distinguiría de la anterior. Recuerda además que los receptores del neurotransmisor tienen baja afinidad (tema 14): en cuanto baja su concentración, se sueltan. Hay tres formas de quitarlo:</p>
<ol>
<li><b>Recaptación.</b> Un transportador de la membrana del terminal presináptico (o de una célula de glía cercana) lo vuelve a meter dentro, donde se puede reutilizar. Es lo que pasa con el glutamato, el GABA o la noradrenalina.</li>
<li><b>Difusión.</b> Simplemente se aleja de la hendidura y se diluye.</li>
<li><b>Degradación enzimática.</b> Una enzima de la hendidura lo rompe. El ejemplo típico es la <b>acetilcolinesterasa</b>, que rompe la acetilcolina en acetato y colina (y la colina se recapta para fabricar más).</li>
</ol>
''')
A(fig(F.fig_eliminacion(), 'Las tres formas de retirar el neurotransmisor de la hendidura: 1, recaptación por un transportador del terminal; 2, difusión fuera de la hendidura; 3, degradación por una enzima, como la acetilcolinesterasa.'))

# =====================================================================================
A('<h2>4.FENÓMENOS POSTSINÁPTICOS</h2>\n')
A('''<h3>Los receptores postsinápticos cambian la permeabilidad</h3>
''' + NO + '''<p>Al final, lo que hace el neurotransmisor en la célula postsináptica es <b>cambiar su permeabilidad a algún ion</b>: abre (o cierra) canales. Y si cambia la permeabilidad, cambia el potencial de membrana: según la ecuación de Goldman, el voltaje se acerca al potencial de equilibrio del ion que más pasa. Con lo visto en el tema 14, hay tres formas de hacerlo:</p>
<ul>
<li><b>A. Receptor ionotrópico:</b> el receptor <b>es</b> el canal. Se une el neurotransmisor y el canal se abre. Es lo más rápido (milisegundos). Por ejemplo, el receptor nicotínico de acetilcolina o el receptor de glutamato tipo AMPA.</li>
<li><b>B. Receptor metabotrópico con acción directa de la proteína G:</b> el receptor activa una proteína G y una parte de ella (el dímero βγ) abre el canal directamente, como el <b>canal de K⁺ GIRK</b> que abre la acetilcolina en el corazón.</li>
<li><b>C. Receptor metabotrópico con segundo mensajero:</b> la proteína G activa una enzima (por ejemplo, la adenilil ciclasa), se fabrica un segundo mensajero (AMPc), se activa una quinasa (la PKA) y esta fosforila el canal. Es lo más lento, pero también lo que más dura y más amplifica.</li>
</ul>
''')
A(fig(F.fig_receptores_post(), 'Tres formas de cambiar la permeabilidad de la membrana postsináptica. A: receptor ionotrópico; el receptor es el canal. B: receptor de siete segmentos transmembrana cuya proteína G (el dímero βγ) abre el canal. C: la proteína G activa la adenilil ciclasa (AC), el AMPc activa la PKA y la PKA fosforila el canal.'))

A('''<h3>Potenciales postsinápticos: características generales</h3>
''' + NO + '''<p>Los potenciales postsinápticos son <b>potenciales locales</b>: son exactamente los potenciales pasivos del tema 10. Eso quiere decir:</p>
<ul>
<li><b>Son graduados:</b> no son «todo o nada» como el potencial de acción. Cuanto más neurotransmisor, más receptores abiertos y más grande el potencial.</li>
<li><b>Decrecen con la distancia</b> (λ) y con el tiempo (τ).</li>
<li><b>Se pueden sumar</b>, en el tiempo y en el espacio (tema 13).</li>
<li>Si en el cono axónico la suma llega al umbral, se dispara un potencial de acción.</li>
</ul>
''')
A('''<h3>Tipos: excitadores e inhibidores</h3>
''' + NO + '''<ul>
<li><b>Potencial postsináptico excitador (PPSE):</b> despolariza, acerca la célula al umbral.</li>
<li><b>Potencial postsináptico inhibidor (PPSI):</b> hiperpolariza (o deja el voltaje clavado cerca del reposo), aleja la célula del umbral.</li>
</ul>
''')
A(fig(F13b.fig_ppse_ppsi(), 'Un PPSE (despolariza, hacia el umbral), un PPSI (hiperpolariza, lejos del umbral) y los dos a la vez, que se restan.'))
A('''<p><b>Qué se ve en el dibujo.</b> Cada viñeta tiene abajo el voltaje en el cono axónico frente al tiempo: hacia arriba, el voltaje sube (despolariza); la línea discontinua roja es el umbral y la gris, el reposo. Los triángulos marcan cuándo llega cada estímulo. Un PPSE es una pequeña subida; un PPSI, una pequeña bajada.</p>
<p><b>Bases iónicas del PPSE.</b> El receptor excitador típico (el nicotínico, el de glutamato tipo AMPA) es un <b>canal catiónico</b>: deja pasar a la vez Na⁺ y K⁺. Se razona como en el tema 13, con números: E<sub>K</sub> ≈ −75 mV, E<sub>Na</sub> ≈ +55 mV, y la célula en reposo a unos −60 mV.</p>
<ul>
<li>A −60 mV el Na⁺ está muy lejos de su equilibrio (+55): tiene una fuerza impulsora enorme hacia dentro.</li>
<li>El K⁺ está cerca del suyo (−75): sale, pero poco.</li>
<li>Resultado: <b>entra más Na⁺ del K⁺ que sale</b> → corriente neta hacia dentro → la célula <b>se despolariza</b>.</li>
<li>Si se va subiendo el voltaje, llega un punto, entre E<sub>K</sub> y E<sub>Na</sub> (cerca de 0 mV, según cuánto deje pasar de cada ion), en el que lo que entra de Na⁺ es igual a lo que sale de K⁺: es el <b>potencial de reversión</b>. Por encima, la corriente se invierte.</li>
</ul>
<p><b>Qué se ve en la gráfica.</b> Eje horizontal, el voltaje de la membrana; eje vertical, la corriente (hacia arriba sale, hacia abajo entra). La línea morada es el flujo de K⁺ (cero en E<sub>K</sub>), la naranja el de Na⁺ (cero en E<sub>Na</sub>) y la negra la suma. Donde la negra corta el eje está el potencial de reversión; en el reposo (punto azul) la corriente neta es de entrada.</p>
''')
A(fig(F.fig_flujos(), 'Flujos de Na⁺ y K⁺ por un canal catiónico según el voltaje. En reposo (−60 mV) domina la entrada de Na⁺: el PPSE despolariza. La corriente neta se anula en el potencial de reversión, entre E<sub>K</sub> y E<sub>Na</sub>.'))
A('''<p><b>Bases iónicas del PPSI.</b> El receptor inhibidor típico (el de GABA tipo A, el de glicina) es un <b>canal de Cl⁻</b>; otros abren <b>canales de K⁺</b> (como el canal de K⁺ GIRK). Con E<sub>Cl</sub> ≈ −70 mV y E<sub>K</sub> ≈ −90 mV, los dos están por debajo del umbral: al aumentar la permeabilidad a esos iones, el potencial se va hacia su equilibrio y se aleja del umbral. Aunque a veces el voltaje casi no se mueva (si la célula ya está cerca de E<sub>Cl</sub>), la sinapsis inhibe igual: «sujeta» el voltaje y hace falta mucha más excitación para llegar al umbral (tema 13).</p>
''')

# =====================================================================================
A('<h2>5.CARACTERÍSTICAS FUNCIONALES DE LAS SINAPSIS QUÍMICAS</h2>\n')
A('''<h3>Direccionalidad y retraso sináptico</h3>
''' + NO + '''<p>Dos propiedades que salen directamente de la estructura:</p>
<ul>
<li><b>Direccionalidad:</b> la información va <b>solo del elemento presináptico al postsináptico</b>. Si se estimula la célula postsináptica, en la presináptica no se registra nada.</li>
<li><b>Retraso sináptico:</b> entre el potencial de acción del terminal y el comienzo del potencial postsináptico pasan unos <b>0,5 ms</b>, el tiempo de los seis pasos del punto 3.</li>
</ul>
<p><b>Qué se ve en la gráfica.</b> Arriba, el voltaje del terminal presináptico; abajo, el de la célula postsináptica. En los dos, el eje vertical es el voltaje (hacia arriba, despolariza) y el horizontal el tiempo, el mismo para los dos (la barra mide 1 ms). Entre el pico del potencial de acción y el comienzo del PPSE (líneas rojas) está el retraso sináptico.</p>
''')
A(fig(F.fig_retardo(), 'Registro simultáneo en el terminal presináptico (arriba) y en la célula postsináptica (abajo). El PPSE empieza unos 0,5 ms después del potencial de acción presináptico: es el retraso sináptico.'))
A('''<h3>Sumación temporal y espacial</h3>
<p>Es lo mismo que se vio con detalle en el tema 13. Los potenciales postsinápticos, como son locales, se suman:</p>
<ul>
<li><b>Sumación temporal:</b> la misma sinapsis se activa varias veces seguidas; si el segundo PPSE llega antes de que el primero se haya apagado, se monta encima. Depende de τ.</li>
<li><b>Sumación espacial:</b> varias sinapsis distintas se activan a la vez; sus potenciales se suman en el cono axónico. Depende de λ.</li>
</ul>
''')
A('<p><b>Qué se ve en los dos dibujos.</b> Igual que antes: abajo, el voltaje en el cono axónico frente al tiempo (hacia arriba, despolariza), con el umbral en rojo discontinuo y los triángulos marcando cada estímulo. Cuando la suma llega al umbral, sale el potencial de acción («¡PA!»).</p>')
A(fig(F13.fig_sumacion_temporal(), 'Sumación temporal: un solo PPSE no llega al umbral; varios seguidos de la misma sinapsis, montados unos encima de otros, sí.'))
A(fig(F13.fig_sumacion_espacial(), 'Sumación espacial: tres sinapsis distintas activadas casi a la vez suman sus PPSE en el cono axónico y se llega al umbral.'))

A('''<h3>Modificaciones funcionales: la sinapsis cambia con el uso</h3>
''' + NO + '''<p>Una sinapsis no responde siempre igual. Según cómo se haya usado antes, la misma señal presináptica puede producir una respuesta mayor o menor. Hay cambios que duran poco (milisegundos o minutos), que dependen sobre todo del <b>terminal presináptico</b>, y cambios que duran mucho (horas, días), que dependen sobre todo del <b>elemento postsináptico</b>:</p>
<table class="tb"><tr><th>Corto plazo (presinápticos)</th><th>Largo plazo (postsinápticos)</th></tr>
<tr><td>Aumento de la respuesta con la estimulación repetida, por <b>acumulación de Ca²⁺</b> en el terminal: <b>facilitación</b> (corto plazo) y <b>potenciación postetánica</b> (corto-medio plazo)</td><td>Cambio de la eficacia de la sinapsis por estimulación repetida: <b>potenciación a largo plazo</b> (LTP), con alta frecuencia, y <b>depresión a largo plazo</b> (LTD), con baja frecuencia</td></tr>
<tr><td><b>Fatiga sináptica:</b> depresión a corto plazo</td><td></td></tr></table>
''')
A('''<h3>Facilitación y depresión de pulso par</h3>
''' + NO + '''<p>El experimento: se dan <b>dos estímulos seguidos</b> a la neurona presináptica y se mide la respuesta postsináptica a cada uno.</p>
<ul>
<li><b>Facilitación:</b> la segunda respuesta es <b>mayor</b> que la primera. ¿Por qué? Porque el Ca²⁺ que entró con el primer potencial de acción todavía no se ha retirado del todo del terminal (la bomba Ca²⁺ ATPasa de membrana (PMCA) y el intercambiador Na⁺/Ca²⁺ (NCX) necesitan su tiempo). Cuando llega el segundo, al Ca²⁺ nuevo se le suma ese <b>Ca²⁺ residual</b>, hay más Ca²⁺ junto a las vesículas y se liberan más.</li>
<li>Cuanto más juntos los dos estímulos, más Ca²⁺ residual y más facilitación. Si se separan unos 100 ms, el Ca²⁺ ya se ha ido y casi no hay facilitación.</li>
<li><b>Depresión de pulso par:</b> en otras sinapsis pasa lo contrario: la segunda respuesta es <b>menor</b>. Ocurre en sinapsis que liberan mucho con el primer estímulo: gastan casi todas las vesículas ancladas, y al segundo estímulo quedan pocas listas.</li>
</ul>
<p><b>Qué se ve en las gráficas.</b> A la izquierda, las corrientes postsinápticas (hacia abajo = entrada) a los dos estímulos (triángulos), en una sinapsis que facilita y en otra que se deprime. A la derecha, el tamaño de la segunda respuesta dividido entre el de la primera, según el tiempo que pasa entre los dos estímulos: con intervalos cortos se acerca a 2 (el doble) y a los 100 ms ya es casi 1.</p>
''')
A(fig(F.fig_pulso_par(), 'Pulsos pareados. Izquierda: facilitación (la segunda respuesta es mayor, por el Ca²⁺ residual). Centro: depresión (la segunda es menor, por falta de vesículas listas). Derecha: la facilitación disminuye al separar los estímulos.'))
A('''<h3>Potenciación postetánica y fatiga sináptica</h3>
''' + NO + '''<ul>
<li><b>Potenciación postetánica:</b> si en vez de dos estímulos se da un <b>tren muy rápido</b> (un «tétanos», por ejemplo 100 estímulos por segundo durante unos segundos), se acumula muchísimo Ca²⁺ en el terminal. Después del tren, las respuestas a estímulos sueltos son mayores durante <b>unos minutos</b>, hasta que el terminal retira ese Ca²⁺. Es lo mismo que la facilitación, pero más grande y más duradero.</li>
<li><b>Fatiga sináptica:</b> si el tren sigue y sigue, las respuestas acaban <b>bajando</b>. El terminal libera vesículas más deprisa de lo que las repone y se va quedando sin neurotransmisor listo. Es una depresión a corto plazo; con un rato de descanso se recupera.</li>
</ul>
<p><b>Qué se ve en las gráficas.</b> A la izquierda, cada barra es un estímulo del tren, en orden de izquierda a derecha, y su altura es el tamaño del PPSE que produce: primero suben (facilitación) y luego bajan (fatiga). A la derecha, cada punto es un PPSE: el eje vertical es su tamaño (100 % es el inicial; hacia arriba, mayor) y el horizontal el tiempo en minutos, antes y después de un tétanos (franja amarilla): sube mucho y vuelve poco a poco al 100 % en unos minutos.</p>
''')
A(fig(F.fig_ptp_fatiga(), 'Izquierda: durante un tren de estímulos, los PPSE primero crecen (facilitación) y después decaen (fatiga sináptica). Derecha: tras un tétanos, los PPSE quedan aumentados durante minutos (potenciación postetánica).'))

A('''<h3>Potenciación y depresión a largo plazo (LTP y LTD)</h3>
''' + NO + '''<p>Aquí el cambio ya no dura minutos, sino <b>horas, días o más</b>, y se considera la base celular del <b>aprendizaje y la memoria</b>. El ejemplo clásico es una sinapsis de glutamato del hipocampo, con los dos receptores de glutamato que ya se vieron en la plasticidad del tema 13: el receptor de glutamato tipo AMPA y el receptor de glutamato tipo NMDA.</p>
<p><b>El experimento.</b> Se mide el PPSE con estímulos sueltos, de vez en cuando, durante un rato (eso es el 100 %). Luego se aplica un «acondicionamiento» y se sigue midiendo:</p>
<ul>
<li>Con una estimulación de <b>alta frecuencia</b> (por ejemplo, 100 Hz durante 1 s), el PPSE se queda <b>aumentado</b>, por ejemplo al 140–150 %, durante horas: <b>potenciación a largo plazo (LTP)</b>.</li>
<li>Con una estimulación de <b>baja frecuencia</b> pero larga (por ejemplo, 1 Hz durante 15 min), el PPSE se queda <b>disminuido</b>, por ejemplo al 70 %: <b>depresión a largo plazo (LTD)</b>.</li>
</ul>
''')
A('''<p><b>Qué se ve en la gráfica.</b> Cada punto es un PPSE provocado con un estímulo suelto. El eje vertical es su tamaño en porcentaje del inicial (100 % = como al principio; hacia arriba, mayor) y el horizontal el tiempo en minutos; el 0 es el momento del acondicionamiento. Los puntos rojos se quedan por encima del 100 % (LTP) y los azules por debajo (LTD), y siguen así hasta el final del registro.</p>
''')
A(fig(F.fig_ltp_curva(), 'Tamaño del PPSE (porcentaje del inicial) frente al tiempo. En rojo, tras una estimulación breve de alta frecuencia (franja amarilla), la respuesta se queda aumentada: LTP. En azul, tras una estimulación larga de baja frecuencia (franja azul), se queda disminuida: LTD.'))
A('''<p><b>El mecanismo de la LTP, paso a paso.</b> La clave es el receptor de glutamato tipo NMDA, que en reposo está tapado por un ion Mg²⁺:</p>
<ol>
<li>Con un estímulo suelto, el glutamato abre los receptores de glutamato tipo AMPA (entra Na⁺), pero el receptor de glutamato tipo NMDA sigue tapado por el Mg²⁺.</li>
<li>Con alta frecuencia se suman muchos PPSE y la espina dendrítica se <b>despolariza</b> mucho. La despolarización <b>expulsa el Mg²⁺</b> del receptor de glutamato tipo NMDA: como el interior ya no es tan negativo, deja de atraerlo hacia el poro.</li>
<li>Ahora el receptor de glutamato tipo NMDA, que tiene glutamato y está destapado, deja entrar <b>mucho Ca²⁺</b>. Es un detector de coincidencia: necesita glutamato <b>y</b> despolarización a la vez.</li>
<li>Ese Ca²⁺ activa <b>quinasas</b> (sobre todo la quinasa dependiente de Ca²⁺ y calmodulina, CaMKII), que fosforilan los receptores de glutamato tipo AMPA y hacen que se <b>inserten más</b> en la membrana.</li>
<li>Con más receptores de glutamato tipo AMPA, el mismo glutamato produce más corriente: la sinapsis se ha <b>potenciado</b>.</li>
</ol>
<p><b>Y la LTD, al revés.</b> Con baja frecuencia, la espina se despolariza poco, el Mg²⁺ sale poco y entra <b>poco Ca²⁺</b>, pero durante mucho tiempo. Una subida pequeña y mantenida de Ca²⁺ no activa las quinasas sino <b>fosfatasas</b> (las enzimas que hacen lo contrario que una quinasa: quitan el fosfato) (la calcineurina y la proteína fosfatasa 1), que desfosforilan y hacen que se <b>retiren</b> receptores de glutamato tipo AMPA de la membrana. Menos receptores: la sinapsis es menos eficaz. Fíjate en que el mismo ion, el Ca²⁺, decide si la sinapsis se refuerza o se debilita según <b>cuánto</b> entre.</p>
''')
A(fig(F.fig_ltp_ltd3d(), 'La misma espina dendrítica en LTP (izquierda) y en LTD (derecha). Con alta frecuencia sale el Mg²⁺ del receptor de glutamato tipo NMDA, entra mucho Ca²⁺, se activa la CaMKII y se insertan más receptores de glutamato tipo AMPA. Con baja frecuencia entra poco Ca²⁺, se activan fosfatasas y se retiran receptores de glutamato tipo AMPA.'))

# =====================================================================================
A('<h2>6.LO QUE HAY QUE LLEVAR SABIDO</h2>\n')
A('''<ul>
<li>Sinapsis: <b>yuxtaposición de dos membranas celulares en la que se transmite información entre dos células</b> (no dice «neurona», porque las eléctricas están en muchas células). Dos tipos: eléctricas y químicas.</li>
<li>Cajal: <b>contigüidad</b> (doctrina de la neurona) frente a <b>continuidad</b> (teoría reticular). Al final las dos tenían parte de razón: hay sinapsis eléctricas.</li>
<li>Eléctrica: dos <b>conexones</b> enfrentados (6 <b>conexinas</b> cada uno; conexinas nombradas por su peso, con 4 segmentos transmembrana y N y C en el citosol). Hendidura de 2 nm. Pasan iones y moléculas &lt; 1500 Da (ATP, AMPc, IP<sub>3</sub>, GMPc, Ca²⁺), no proteínas.</li>
<li>Eléctrica: retraso pequeño (poro estrecho, mucha resistencia axial, λ pequeña); la señal llega menor a la 2.ª célula (resistencia del poro y fugas de la 1.ª); bidireccional, aunque algunas rectifican.</li>
</ul>
<ul>
<li>Regulación: se cierra con pH bajo y Ca²⁺ alto (señales de apoptosis), con el voltaje en algunas y por fosforilación (conexina 36 de los fotorreceptores de pez: G<sub>s</sub> → AMPc → PKA, acoplados de noche, unas 10 veces menos de día).</li>
<li>Localización: SNC (pocas en mamíferos, muchas en invertebrados), glándulas (células β del páncreas), músculo liso y cardíaco. Función: respuesta sincrónica y acoplamiento metabólico (AMPc entre hepatocitos).</li>
<li>Química: elemento presináptico (vesículas), hendidura de 30–50 nm, elemento postsináptico (receptores). Dianas: neurona, músculo, glándula. Retraso ≈ 0,5 ms (PA → canales de Ca²⁺ → entra Ca²⁺ → fusión → difusión → receptor). Unidireccional.</li>
<li>Localización: axodendríticas y axosomáticas (frecuentes), axoaxónicas, dendrodendríticas y dendrosomáticas (raras).</li>
</ul>
<ul>
<li>Criterios de neurotransmisor: se acumula y se libera al despolarizar, actúa por receptores específicos, se inactiva o recapta (lo que lo distingue del neuromodulador) y su aplicación reproduce el efecto.</li>
<li>Neurotransmisores: acetilcolina, aminas (dopamina, noradrenalina, adrenalina, serotonina, histamina), aminoácidos (aspartato, GABA, glutamato, glicina), ATP y adenosina, gases (CO, NO) y neuropéptidos. Los más importantes: glutamato y GABA. Los gases no cumplen los criterios clásicos.</li>
<li>Síntesis: péptidos en el retículo rugoso del soma; aminoácidos y aminas en el terminal. Liberación: reserva → anclada → fusión con Ca²⁺. Eliminación: recaptación, difusión, degradación (acetilcolinesterasa).</li>
</ul>
<ul>
<li>Postsináptico: ionotrópico, metabotrópico directo (βγ) o con segundo mensajero. Potenciales locales y graduados. PPSE: canal catiónico, entra más Na⁺ del K⁺ que sale, reversión entre E<sub>K</sub> y E<sub>Na</sub>. PPSI: Cl⁻ o K⁺.</li>
<li>Corto plazo (presináptico, Ca²⁺ residual): facilitación de pulso par, potenciación postetánica; fatiga (se gastan vesículas). Largo plazo (postsináptico): LTP con alta frecuencia (NMDA sin Mg²⁺ → mucho Ca²⁺ → CaMKII → más AMPA) y LTD con baja frecuencia (poco Ca²⁺ → fosfatasas → menos AMPA).</li>
</ul>
''')

html = head + '<body>\n\n' + ''.join(c) + '\n</body>\n</html>\n'
open(H, 'w').write(html)
print('ok', len(html))
