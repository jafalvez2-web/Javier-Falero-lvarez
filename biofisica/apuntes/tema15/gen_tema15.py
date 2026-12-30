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
<p>Una <b>sinapsis</b> es una <b>estructura de yuxtaposición de dos membranas celulares en la que se produce la transmisión de información entre dos células</b> («yuxtaposición»: las dos membranas muy juntas).</p>
<p>Ojo: la definición <b>no dice «neurona»</b>. Si dijera «desde una neurona» valdría para la química, pero no para la eléctrica, que también está entre hepatocitos y muchas otras células.</p>
<ul>
<li><b>Eléctricas:</b> la señal pasa directamente de un citoplasma al otro. Pasan iones y también moléculas pequeñas.</li>
<li><b>Químicas:</b> una molécula, el <b>neurotransmisor</b>, va del elemento presináptico a la otra célula. Se llama así <b>cuando hace esa función</b>: la noradrenalina, por ejemplo, también puede actuar como hormona.</li>
</ul>
''')
A('''<h3>Cajal: continuidad o contigüidad</h3>
<p><b>Santiago Ramón y Cajal</b> estudió el sistema nervioso con la <b>técnica de Golgi</b> (de Camillo Golgi), que tiñe neuronas sueltas enteras; sus preparaciones se conservan en el Instituto Cajal de Madrid. A principios del siglo XX había dos ideas:</p>
<ul>
<li><b>Teoría reticular</b>: las neuronas se comunican por <b>continuidad</b>, como una única red, un cable eléctrico sin interrupción.</li>
<li><b>Doctrina de la neurona</b> (Cajal): <b>contigüidad</b>. Las neuronas están muy cerca, pero <b>cada una es independiente</b>.</li>
</ul>
''')
A(fig(F.fig_reticular(), 'Izquierda: la teoría reticular, una sola red continua. Derecha: la doctrina de la neurona, con células independientes que se tocan sin fundirse (en la lupa, el hueco entre las dos).'))
A('''<p>Al final <b>las dos tenían algo de razón</b>: las neuronas son independientes, pero con la electrofisiología aparecieron neuronas comunicadas directamente, las sinapsis eléctricas. En el sistema nervioso central de los mamíferos hay sobre todo químicas; en los invertebrados, muchísimas eléctricas.</p>
''')

A('<h2>2.SINAPSIS ELÉCTRICAS</h2>\n')
A('''<h3>Estructura</h3>
<p>Dos células (por ejemplo, de una capa epitelial) acercan muchísimo sus membranas, y cada una pone una proteína que forma un poro, el <b>conexón</b>. Dos conexones enfrentados forman un <b>canal hidrofílico</b> que une los dos citoplasmas. Por eso también se llama <b>unión gap</b> (<i>gap junction</i>, «unión en hendidura»). Los conexones se ven con microscopía electrónica de transmisión.</p>
<ul>
<li><b>Separación:</b> unos <b>2 nm</b>, menos que el grosor de una membrana (los autores no dan todos la misma cifra, pero en eso coinciden). En el dibujo de clase cada membrana mide unos 42 Å, el hueco entre ellas unos 35 Å y el conjunto unos 87 Å (1 nm = 10 Å).</li>
<li><b>Qué pasa:</b> iones (K⁺, Na⁺, Ca²⁺) y <b>cualquier molécula de menos de unos 1500 daltons</b> (ATP, AMPc, IP<sub>3</sub>, GMPc: casi todos los segundos mensajeros). Las <b>proteínas no</b>, que son demasiado grandes. El dalton es la unidad de masa de las moléculas: el ATP pesa unos 500 daltons y una proteína, decenas de miles (kilodaltons, kDa).</li>
</ul>
''')
A(fig(F.fig_gap3d(), 'Sinapsis eléctrica de lado: dos membranas a unos 2 nm y conexones enfrentados que forman un canal de citoplasma a citoplasma. Pasan iones y moléculas pequeñas en los dos sentidos; una proteína no cabe.'))

A('''<h3>El conexón y las conexinas</h3>
<ul>
<li>Cada conexón tiene <b>seis conexinas</b> en círculo alrededor del poro.</li>
<li>Se nombran por su <b>peso molecular</b>: la <b>conexina 36</b> pesa unos 36 kDa, la <b>conexina 26</b> unos 26 kDa.</li>
<li>Cada conexina tiene <b>cuatro segmentos transmembrana</b>, con los extremos <b>N y C en el citosol</b>. Ahí están los <b>sitios de fosforilación</b>, que sirven para regularla.</li>
<li><b>Cómo se cierra:</b> como el diafragma de una cámara de fotos. Las seis conexinas <b>giran</b> y el poro desaparece.</li>
</ul>
''')
A(fig(F.fig_conexon(), '1: el conexón desde arriba; las seis conexinas giran y cierran el poro. 2: una conexina, con cuatro segmentos transmembrana, N y C en el citosol y los sitios de fosforilación (P).'))

A('''<h3>Características biofísicas</h3>
<ol>
<li><b>La señal:</b> eléctrica o moléculas de menos de 1500 daltons.</li>
<li><b>Hay un retraso pequeño</b> (aunque algunos libros digan que no). El poro es estrechísimo, así que tiene mucha resistencia axial y λ pequeña (tema 10): la señal va más despacio por ahí que por la dendrita o el soma.</li>
<li><b>La señal llega más pequeña a la segunda célula.</b> Si se inyecta corriente en una célula y se registra el voltaje en las dos (células <b>acopladas</b>), en la segunda el cambio es menor por dos razones:
<ul><li>la <b>resistencia del poro</b>;</li>
<li>los <b>canales de fuga</b> de la primera célula: parte de la corriente se escapa por ellos y no llega a la segunda.</li></ul></li>
</ol>
<p><b>Qué se ve en el dibujo.</b> Un electrodo inyecta corriente en la célula 1 (I) y otros dos registran el voltaje de cada célula (V<sub>1</sub> y V<sub>2</sub>). A la derecha, los tres registros frente al tiempo: arriba, el pulso de corriente; debajo, V<sub>1</sub> y V<sub>2</sub> (hacia arriba, el voltaje sube). V<sub>2</sub> sube mucho menos.</p>
''')
A(fig(F.fig_acople(), 'Dos células acopladas. La respuesta de la célula 2 es menor (y algo más lenta): parte de la corriente se escapa por las fugas de la célula 1 (flechas rojas) y el poro tiene mucha resistencia.'))
A('''<ol start="4">
<li><b>Son bidireccionales.</b> El poro está abierto a los dos citoplasmas, así que la señal puede ir en los dos sentidos: si pinchas e inyectas corriente en la célula 1, la célula 2 cambia de voltaje; y si pinchas en la 2, la que cambia es la 1. En la química no pasa esto: solo un lado tiene vesículas y solo el otro tiene receptores.</li>
</ol>
<p><b>Las que rectifican.</b> «Rectificar» quiere decir que un sentido está favorecido: la corriente pasa mejor de la célula 1 a la 2 que de la 2 a la 1. Pasa porque en estas sinapsis los conexones son algo <b>sensibles al voltaje</b>: el poro se estrecha un poco según cuál de las dos células esté más positiva. Como los iones tienen que pasar por el poro, lo que importa es el diámetro que queda libre:</p>
<ul>
<li>Si la célula 1 está más positiva que la 2, el poro se queda ancho y la corriente pasa bien de la 1 a la 2.</li>
<li>Si es la 2 la que está más positiva, el poro se estrecha un poco y la corriente de la 2 a la 1 pasa peor.</li>
</ul>
<p>Es como una puerta que se abre bien hacia un lado y cuesta más empujarla hacia el otro: se puede pasar en los dos sentidos, pero no igual de fácil. Por eso <b>siguen siendo bidireccionales</b>, solo que no conducen igual de bien en los dos sentidos. (Qué célula favorece cada sinapsis depende de sus conexones; los sentidos de la lista son un ejemplo.)</p>

''')

A('''<h3>Regulación</h3>
<p>La sinapsis eléctrica se puede abrir o cerrar de cuatro formas:</p>
<ul>
<li><b>pH bajo.</b> Si el citosol de una célula se acidifica mucho (aumentan los protones), las conexinas giran y cierran el poro: la sinapsis deja de conducir.</li>
<li><b>Ca²⁺ intracelular alto.</b> Si sube mucho el Ca²⁺ en el citosol, el poro también se cierra de la misma forma.</li>
<li><b>Voltaje</b>, solo en las que rectifican. Sus conexones son algo sensibles al voltaje: según la diferencia de voltaje entre las dos células, el poro se estrecha un poco y conduce peor en ese sentido.</li>
<li><b>Fosforilación.</b> Una quinasa pone fosfatos en la parte citosólica de las conexinas; eso cambia su forma y hace que conduzcan más o menos (el ejemplo de los peces de abajo).</li>
</ul>
<p>En el dibujo de la regulación, las bolitas «S» (Ca²⁺, IP<sub>3</sub>, AMPc) cruzan de la célula 1 a la 2, y la «L» (una proteína) no cabe. Los canales de distintos colores son conexones hechos de conexinas distintas.</p>
<p><b>¿Por qué se cierra con pH bajo o Ca²⁺ alto?</b> Son señales de <b>apoptosis</b> (muerte celular programada). Cerrando las uniones, la célula que se muere queda aislada y no arrastra a sus vecinas.</p>
''')
A('''<h3>Regulación desde el exterior celular: los fotorreceptores de los peces</h3>
<p><b>De noche</b>: proteína G<sub>s</sub> → adenilil ciclasa → AMPc → PKA → <b>fosforila la conexina 36</b> → los fotorreceptores quedan <b>acoplados</b>. <b>De día</b> el acoplamiento es unas <b>diez veces menor</b>.</p>
<p><b>Para qué:</b> de noche, cada fotorreceptor suma su señal con la de sus vecinos y el pez ve con poca luz, aunque más borroso. De día se desacoplan y ve con más definición. Algo parecido se verá entre conos y bastones, aunque por otro motivo.</p>
<p><b>Quién da la orden desde fuera.</b> Son dos moléculas del exterior, la <b>adenosina</b> y la <b>dopamina</b>, a través de receptores acoplados a proteína G. Todas acaban en la misma enzima, la <b>adenilil ciclasa</b> (en el dibujo, AC):</p>
<ul>
<li><b>De noche</b> manda la adenosina sobre el <b>receptor de adenosina A<sub>2a</sub></b>, que va por G<sub>s</sub> y <b>activa</b> la adenilil ciclasa: sube el AMPc, la PKA fosforila la conexina 36 (Cx36) y las células se acoplan.</li>
<li><b>De día</b> mandan el <b>receptor de dopamina D<sub>4</sub></b> y el <b>receptor de adenosina A<sub>1</sub></b>, que van por G<sub>i</sub> e <b>inhiben</b> la adenilil ciclasa: baja el AMPc. Además, una <b>fosfatasa</b> (en el dibujo, PPase) quita los fosfatos de la conexina 36, y las células se desacoplan.</li>
</ul>
<p>Entre la noche y el día el acoplamiento cambia al menos diez veces. En clase se dijo que el mecanismo es más complejo (la adenosina participa de día y de noche), pero la idea que hay que quedarse es esta:</p>
<p><b>fosforilando las conexinas se regula cuánto se conectan las células, y eso cambia la función</b>.</p>
''')
A(fig(F.fig_peces(), 'Fotorreceptores de pez. De noche, G<sub>s</sub> → AMPc → PKA fosforila la conexina 36 y quedan acoplados. De día el acoplamiento es unas diez veces menor.'))

A('''<h3>Localización y función</h3>
<p><b>Dónde están:</b> en el <b>sistema nervioso central</b> (pocas en mamíferos, muchas en invertebrados), en <b>glándulas</b> (las <b>células β</b> de los islotes de Langerhans del páncreas, que fabrican la insulina; se verá en el tema de las células secretoras) y en el <b>músculo liso</b> y el <b>cardíaco</b>.</p>
<p><b>Para qué sirven:</b></p>
<ol>
<li><b>Respuesta sincrónica:</b> la señal pasa tan rápido que todas las células responden a la vez. Por eso el corazón se contrae como un todo.</li>
<li><b>Acoplamiento metabólico.</b> El ejemplo es el hígado:
<ul>
<li>El <b>sistema nervioso simpático</b> se activa con la actividad y el estrés (sube la frecuencia cardíaca, frena la digestión: si corres, no tiene sentido digerir). Al correr necesitas glucosa, así que manda al hígado hacer <b>glucogenólisis</b>, no glucogénesis (romper glucógeno y soltar glucosa a la sangre), a través de una proteína G que sube el AMPc.</li>
<li>Pero no todos los hepatocitos tienen nervio. El <b>AMPc pasa por la sinapsis eléctrica</b> al hepatocito de al lado, e incluso a un tercero, que también hacen glucogenólisis.</li>
<li>La prueba: en ratones <i>knockout</i> sin esa conexina (se les ha quitado el gen), ante una <b>hipoglucemia</b> (poca glucosa en sangre) la glucosa no sube lo que debería.</li>
</ul></li>
</ol>
''')
A(fig(F.fig_higado(), 'Solo el primer hepatocito tiene terminal simpático. Su AMPc (puntos rojos) pasa por las sinapsis eléctricas a los vecinos, que también sueltan glucosa a la sangre.'))
A('''<p>Así que, aunque se llamen «eléctricas», entre hepatocitos la señal es <b>metabólica</b>, no eléctrica: hay uniones gap que no tienen nada que ver con la electricidad.</p>
''')

A('<h2>3.SINAPSIS QUÍMICAS: ESTRUCTURA Y FENÓMENOS PRESINÁPTICOS</h2>\n')
A('''<h3>Las tres partes</h3>
<ol>
<li><b>Elemento presináptico:</b> tiene las <b>vesículas sinápticas</b> llenas de neurotransmisor.</li>
<li><b>Hendidura sináptica:</b> el espacio entre las dos membranas, de <b>30–50 nm</b> (más de diez veces más que en la eléctrica).</li>
<li><b>Elemento postsináptico:</b> tiene los <b>receptores</b>.</li>
</ol>
<p>Va siempre de una <b>neurona</b> a otra célula: <b>otra neurona, un músculo o una glándula</b>.</p>
<p><b>Retraso sináptico: unos 0,5 ms</b>, porque tienen que pasar seis cosas seguidas:</p>
<ol>
<li>Llega el potencial de acción al terminal.</li>
<li>Se abren los canales de Ca²⁺ voltaje-dependientes.</li>
<li>Entra Ca²⁺.</li>
<li>La vesícula se fusiona con la membrana.</li>
<li>El neurotransmisor difunde por la hendidura.</li>
<li>Se une al receptor y este se abre.</li>
</ol>
<p>Para que sea tan poco, todo tiene que estar muy preparado. Tiene que ser rápido: el sistema nervioso está hecho para llevar la información deprisa, y en un reflejo del tema 13 hay varias sinapsis seguidas (la aferente sensorial, una interneurona…); si cada una tardara mucho, «se acabó la carrera».</p>
''')
A(fig(F.fig_quimica3d(), 'Sinapsis química cortada por la mitad: terminal con vesículas y canales de Ca²⁺ voltaje-dependientes, hendidura de 30–50 nm y membrana postsináptica con receptores. A la derecha, los seis pasos del retraso.'))

A('''<h3>Localización</h3>
<p>Quien libera el neurotransmisor suele ser el <b>axón</b>, así que:</p>
<ul>
<li><b>Axodendríticas</b> (axón → dendrita) y <b>axosomáticas</b> (axón → soma): <b>las más frecuentes</b>.</li>
<li><b>Axoaxónicas</b> (axón → axón): menos frecuentes.</li>
<li><b>Dendrodendríticas</b> y <b>dendrosomáticas</b>: muy raras (las dendritas también pueden liberar).</li>
</ul>
''')
A(fig(F.fig_localizacion(), 'Axodendrítica y axosomática (las más frecuentes), axoaxónica (menos) y dendrodendrítica (rara).'))

A('''<h3>Diferencias entre sinapsis eléctricas y químicas</h3>
<table class="tb"><tr><th>Sinapsis eléctrica</th><th>Sinapsis química</th></tr>
<tr><td>Espacio extracelular muy reducido (unos 2 nm)</td><td>Espacio extracelular mayor (30–50 nm)</td></tr>
<tr><td>Continuidad citoplasmática</td><td>Sin continuidad citoplasmática</td></tr>
<tr><td>Mediada por corriente iónica (y moléculas pequeñas)</td><td>Mediada por neurotransmisores</td></tr>
<tr><td>Retraso sináptico pequeño</td><td>Retraso sináptico de unos 0,5 ms</td></tr>
<tr><td>Bidireccional</td><td>Unidireccional, del presináptico al postsináptico</td></tr></table>
<p>La química es <b>unidireccional</b> porque las vesículas están solo en el elemento presináptico y los receptores solo en el postsináptico (en general; hay alguna excepción). Y en la eléctrica, aunque se diga «mediada por corriente iónica», no siempre es solo eso: en los hepatocitos ni siquiera lo es.</p>
''')

A('''<h3>Fenómenos presinápticos: criterios para considerar a una sustancia como neurotransmisor</h3>
<ol>
<li><b>Se acumula en los terminales presinápticos y se libera tras la despolarización</b> del terminal.</li>
<li><b>Actúa en la membrana postsináptica a través de receptores específicos.</b></li>
<li><b>Debe ser inactivado o recaptado (o las dos cosas) tras su liberación.</b></li>
<li><b>Si se aplica experimentalmente, provoca efectos similares</b> a los naturales. Si hace exactamente lo mismo, se puede decir que es el neurotransmisor.</li>
</ol>
<p><b>Neurotransmisor o neuromodulador:</b> la <b>única diferencia</b> es el tercer criterio. Los neuromoduladores <b>ni se inactivan ni se recaptan</b>. La misma molécula puede hacer de las dos cosas.</p>
''')
A('''<h3>Sustancias propuestas como neurotransmisores</h3>
<p>Hay <b>moléculas pequeñas</b> y <b>neuropéptidos</b> (más grandes). Las pequeñas:</p>
<table class="tb"><tr><th>Grupo</th><th>Moléculas</th></tr>
<tr><td>Acetilcolina</td><td>acetilcolina</td></tr>
<tr><td>Aminas biógenas</td><td>las catecolaminas (dopamina, noradrenalina y adrenalina), la serotonina y la histamina</td></tr>
<tr><td>Aminoácidos</td><td>aspartato, ácido γ-aminobutírico (GABA), glutamato y glicina</td></tr>
<tr><td>Purinas</td><td>ATP y adenosina</td></tr>
<tr><td>Gases</td><td>monóxido de carbono (CO) y óxido nítrico (NO)</td></tr></table>
<p><b>Los más importantes: el glutamato y el GABA.</b></p>
<p><b>Los gases no cumplen las reglas clásicas:</b> no se acumulan (se fabrican en el momento), atraviesan la membrana y actúan dentro de la célula (por ejemplo, sobre la guanilil ciclasa soluble) y pueden ir del elemento postsináptico al presináptico. El resto de la lista son neurotransmisores clásicos.</p>
''')

A('''<h3>Síntesis y almacenamiento</h3>
<p>Depende de dónde haya ribosomas, y solo hay en el soma:</p>
<ul>
<li><b>Neuropéptidos:</b> son proteínas, así que se fabrican en el soma. En el dibujo de clase: (1) en el <b>retículo endoplásmico rugoso</b> se fabrica un <b>péptido precursor</b>; (2) en el <b>aparato de Golgi</b> se corta y queda el <b>neurotransmisor peptídico activo</b>; (3) se empaqueta en <b>gránulos de secreción</b> (vesículas grandes); (4) viajan por el axón hasta el terminal (transporte axónico, por los microtúbulos). El terminal no puede fabricar más: tienen que llegar del soma.</li>
<li><b>Aminoácidos y aminas:</b> se fabrican <b>en el propio terminal</b>, con enzimas que vinieron del soma: <b>molécula precursora</b> → (<b>enzima sintética</b>) → <b>molécula del neurotransmisor</b> → (<b>proteína transportadora</b>) → dentro de una <b>vesícula sináptica</b> pequeña. Así el terminal repone rápido.</li>
</ul>
''')
A(fig(F.fig_sintesis(), 'Izquierda: neuropéptidos, fabricados en el retículo rugoso y el Golgi del soma, viajan en vesículas grandes. Derecha: en el terminal, una enzima fabrica el neurotransmisor a partir de un precursor y se guarda en vesículas pequeñas.'))

A('''<h3>Liberación del neurotransmisor: mecanismo</h3>
<p>En el dibujo de clase (izquierda) hay tres vesículas, cada una en un estado:</p>
<ol>
<li><b>Vesícula 1, de reserva.</b> Está atada a la <b>actina</b> (los filamentos del citoesqueleto) por una proteína de la vesícula, la <b>sinapsina I</b>. Así queda sujeta lejos de la membrana y no se puede liberar.</li>
<li><b>Vesícula 2, anclada.</b> Se ha soltado de la actina y se ha pegado a la membrana en un <b>sitio de anclaje</b> de la zona activa, justo al lado de un <b>canal de Ca²⁺</b> voltaje-dependiente. Está lista.</li>
<li><b>Vesícula 3, fusionándose.</b> Llega el potencial de acción y el canal de Ca²⁺ se abre (<b>canal de calcio abierto</b>). Entra mucho Ca²⁺ (fuera hay unas 10 000 veces más, tema 14) justo al lado, y las proteínas de la vesícula y de la membrana forman el <b>complejo de fusión</b>, que une las dos membranas: la vesícula se abre a la hendidura y suelta el neurotransmisor (<b>exocitosis</b>).</li>
</ol>
<p>Resumido en las dos frases de la diapositiva: <b>acercamiento de las vesículas desde posiciones de reserva a la posición de anclada a la membrana</b>, y <b>fusión con la membrana citoplasmática</b>. Tienen que estar ya ancladas porque en 0,5 ms no da tiempo a que una vesícula venga de lejos. Las proteínas del complejo de fusión (las SNARE: sinaptobrevina, sintaxina y SNAP-25, y el sensor de Ca²⁺, la sinaptotagmina) se ven en el tema 17.</p>
<p><b>La transmisión completa</b> (dibujo de la derecha de la diapositiva, siete pasos): (1) llega el potencial de acción al terminal; (2) se abre el canal de Ca²⁺ voltaje-dependiente; (3) entra Ca²⁺; (4) exocitosis del neurotransmisor; (5) el neurotransmisor abre los receptores-canal de la neurona postsináptica y pasan iones; (6) la neurona postsináptica se despolariza; (7) si llega al umbral, dispara su propio potencial de acción.</p>
''')
A(fig(F.fig_liberacion(), '1: vesículas de reserva. 2: vesícula anclada en la zona activa. 3: llega el potencial de acción y entra Ca²⁺. 4: la vesícula se fusiona y suelta el neurotransmisor.'))

A('''<h3>Eliminación</h3>
<p>El neurotransmisor tiene que desaparecer rápido de la hendidura para que cada señal se distinga de la siguiente; además, sus receptores tienen baja afinidad (tema 14) y lo sueltan en cuanto baja. Tres formas:</p>
<ol>
<li><b>Recaptación:</b> un transportador del terminal (o de la glía) lo vuelve a meter. Glutamato, GABA, noradrenalina.</li>
<li><b>Difusión:</b> se aleja y se diluye.</li>
<li><b>Degradación enzimática:</b> la <b>acetilcolinesterasa</b> rompe la acetilcolina en acetato y colina, y la colina se recapta.</li>
</ol>
''')
A(fig(F.fig_eliminacion(), '1: recaptación; 2: difusión; 3: degradación por una enzima, como la acetilcolinesterasa.'))

A('<h2>4.FENÓMENOS POSTSINÁPTICOS</h2>\n')
A('''<h3>Los receptores postsinápticos cambian la permeabilidad</h3>
<p>El neurotransmisor <b>abre o cierra canales</b> de la célula postsináptica. Al cambiar la permeabilidad cambia el voltaje (ecuación de Goldman: se acerca al potencial de equilibrio del ion que más pasa). Tres formas (tema 14):</p>
<ul>
<li><b>A. Receptor ionotrópico:</b> el receptor <b>es</b> el canal. Lo más rápido. Ej.: receptor nicotínico de acetilcolina, receptor de glutamato tipo AMPA.</li>
<li><b>B. Metabotrópico, proteína G directa:</b> el dímero βγ abre el canal. Ej.: el canal de K⁺ GIRK del corazón.</li>
<li><b>C. Metabotrópico con segundo mensajero:</b> proteína G → adenilil ciclasa → AMPc → PKA → fosforila el canal. Lo más lento, pero lo que más dura y amplifica.</li>
</ul>
''')
A(fig(F.fig_receptores_post(), 'A: el receptor es el canal. B: el dímero βγ de la proteína G abre el canal. C: adenilil ciclasa (AC) → AMPc → PKA, que fosforila el canal.'))

A('''<h3>Potenciales postsinápticos</h3>
<p>Son <b>potenciales locales</b> (los pasivos del tema 10):</p>
<ul>
<li><b>Graduados:</b> más neurotransmisor, más grandes. No son «todo o nada».</li>
<li><b>Decrecen</b> con la distancia (λ) y con el tiempo (τ).</li>
<li><b>Se suman</b> en el tiempo y en el espacio. Si en el cono axónico llegan al umbral, sale un potencial de acción.</li>
</ul>
<p>Dos tipos:</p>
<ul>
<li><b>Potencial postsináptico excitador (PPSE):</b> despolariza, acerca al umbral.</li>
<li><b>Potencial postsináptico inhibidor (PPSI):</b> hiperpolariza (o sujeta el voltaje cerca del reposo), aleja del umbral.</li>
</ul>
<p>En la diapositiva, el experimento es una neurona con dos terminales encima: uno excitador (Pre 1) y otro inhibidor (Pre 2). Si se estimula el Pre 1, en la neurona aparecen PPSE (hacia arriba); si se estimula el Pre 2, PPSI (hacia abajo); y si se estimulan los dos, se restan.</p>
<p><b>Qué se ve en el dibujo.</b> Abajo de cada viñeta, el voltaje en el cono axónico frente al tiempo (hacia arriba, despolariza); en rojo discontinuo el umbral, en gris el reposo; los triángulos son los estímulos.</p>
''')
A(fig(F13b.fig_ppse_ppsi(), 'Un PPSE (sube hacia el umbral), un PPSI (baja) y los dos a la vez, que se restan.'))
A('''<p><b>Bases iónicas del PPSE.</b> El receptor excitador típico (nicotínico, AMPA) es un <b>canal catiónico</b>: deja pasar Na⁺ y K⁺ a la vez. Con E<sub>K</sub> ≈ −75 mV, E<sub>Na</sub> ≈ +55 mV y la célula a −60 mV:</p>
<ul>
<li>El Na⁺ está muy lejos de su equilibrio: entra con mucha fuerza.</li>
<li>El K⁺ está cerca del suyo: sale poco.</li>
<li><b>Entra más Na⁺ del K⁺ que sale</b> → corriente neta de entrada → <b>despolariza</b>.</li>
<li>Subiendo el voltaje, hay un punto entre E<sub>K</sub> y E<sub>Na</sub> (cerca de 0 mV) donde se igualan: el <b>potencial de reversión</b>. Por encima, la corriente se invierte.</li>
</ul>
<p><b>Qué se ve en la gráfica.</b> Eje horizontal, el voltaje; eje vertical, la corriente (hacia arriba sale, hacia abajo entra). Morado: K⁺ (cero en E<sub>K</sub>). Naranja: Na⁺ (cero en E<sub>Na</sub>). Negro: la suma, que corta el eje en el potencial de reversión. En reposo (punto azul) la corriente neta entra.</p>
''')
A(fig(F.fig_flujos(), 'Flujos de Na⁺ y K⁺ por un canal catiónico. En reposo domina la entrada de Na⁺; la corriente neta se anula en el potencial de reversión.'))
A('''<p><b>Bases iónicas del PPSI.</b> El receptor inhibidor típico (GABA tipo A, glicina) es un <b>canal de Cl⁻</b>; otros abren <b>canales de K⁺</b> (como el canal de K⁺ GIRK). E<sub>Cl</sub> ≈ −70 mV y E<sub>K</sub> ≈ −90 mV están por debajo del umbral, así que el voltaje se aleja de él. Aunque casi no se mueva, la sinapsis inhibe igual: <b>sujeta</b> el voltaje y hace falta más excitación (tema 13).</p>
''')

A('<h2>5.CARACTERÍSTICAS FUNCIONALES DE LAS SINAPSIS QUÍMICAS</h2>\n')
A('''<h3>Direccionalidad y retraso sináptico</h3>
<ul>
<li><b>Direccionalidad:</b> solo del presináptico al postsináptico. Si se estimula la postsináptica, en la presináptica no se registra nada.</li>
<li><b>Retraso sináptico:</b> unos <b>0,5 ms</b> entre el potencial de acción del terminal y el comienzo del potencial postsináptico.</li>
</ul>
<p><b>Qué se ve en la gráfica.</b> Arriba el voltaje del terminal, abajo el de la célula postsináptica (hacia arriba, despolariza), con el mismo tiempo en horizontal (la barra mide 1 ms). Entre las dos líneas rojas, el retraso.</p>
''')
A(fig(F.fig_retardo(), 'El PPSE empieza unos 0,5 ms después del potencial de acción presináptico: el retraso sináptico.'))
A('''<h3>Sumación temporal y espacial</h3>
<ul>
<li><b>Temporal:</b> la misma sinapsis varias veces seguidas; cada PPSE se monta sobre el anterior. Depende de τ.</li>
<li><b>Espacial:</b> varias sinapsis distintas a la vez; se suman en el cono axónico. Depende de λ.</li>
</ul>
<p><b>Qué se ve en los dibujos.</b> Igual que antes: voltaje en el cono axónico (hacia arriba, despolariza), umbral en rojo discontinuo y triángulos para los estímulos. «¡PA!» es que se ha llegado al umbral.</p>
''')
A(fig(F13.fig_sumacion_temporal(), 'Sumación temporal: un PPSE solo no llega al umbral; varios seguidos de la misma sinapsis, sí.'))
A(fig(F13.fig_sumacion_espacial(), 'Sumación espacial: tres sinapsis distintas a la vez suman sus PPSE y llegan al umbral.'))

A('''<h3>Modificaciones funcionales: la sinapsis cambia con el uso</h3>
<p><b>La idea.</b> Una sinapsis no da siempre la misma respuesta. El mismo potencial de acción en el terminal puede producir un PPSE más grande o más pequeño según <b>cómo se haya usado la sinapsis justo antes</b>. A eso se le llama modificación funcional.</p>
<p><b>Dónde puede cambiar algo.</b> El tamaño del PPSE depende de dos cosas, y cada una puede cambiar:</p>
<ul>
<li><b>Cuánto neurotransmisor suelta el terminal</b>, que depende del Ca²⁺ que haya dentro y de las vesículas listas. Estos cambios son <b>presinápticos</b> y duran poco: de milisegundos a minutos. Son los de <b>corto plazo</b>.</li>
<li><b>Cuántos receptores tiene la célula postsináptica</b> para recibirlo. Estos cambios son <b>postsinápticos</b> y duran mucho: horas o días. Son los de <b>largo plazo</b>.</li>
</ul>
<p><b>Corto plazo (presinápticos).</b> Hay tres:</p>
<ul>
<li><b>Facilitación</b> (corto plazo): si se estimula varias veces seguidas, el Ca²⁺ de cada potencial de acción se suma al que quedó del anterior. Con más Ca²⁺ se liberan más vesículas y el PPSE crece.</li>
<li><b>Potenciación postetánica</b> (corto-medio plazo): es lo mismo, pero tras un tren muy rápido de estímulos (un «tétanos»). Se acumula tanto Ca²⁺ que las respuestas siguen siendo mayores durante un rato después del tren.</li>
<li><b>Fatiga sináptica</b> (depresión a corto plazo): lo contrario. Si se estimula demasiado, el terminal se queda sin vesículas listas y el PPSE baja.</li>
</ul>
<p>Las dos primeras salen de lo mismo: la <b>acumulación de Ca²⁺</b> en el terminal.</p>
<p><b>Largo plazo (postsinápticos).</b> Aquí lo que cambia es la <b>eficacia sináptica</b>: cuánta respuesta da la célula postsináptica a la misma cantidad de neurotransmisor. Depende de la frecuencia con que se estimuló:</p>
<ul>
<li>A <b>alta frecuencia</b> la sinapsis se refuerza: <b>potenciación a largo plazo (LTP)</b>.</li>
<li>A <b>baja frecuencia</b> se debilita: <b>depresión a largo plazo (LTD)</b>.</li>
</ul>
<p><b>Qué se ve en la diapositiva.</b></p>
<ul>
<li>Las dos gráficas de abajo a la izquierda (facilitación y potenciación postetánica) se explican, redibujadas, en el apartado de la potenciación postetánica.</li>
<li><b>El dibujo de la espina dendrítica</b> (derecha): el glutamato abre el receptor NMDA, entra Ca²⁺ y activa quinasas (<i>kinases</i>), que hacen dos cosas: (1) fosforilan (PO<sub>4</sub>) los receptores AMPA que ya había, y (2) meten receptores AMPA nuevos en la membrana. Más receptores AMPA, más respuesta: es la LTP.</li>
</ul>
<table class="tb"><tr><th>Corto plazo (presinápticos)</th><th>Largo plazo (postsinápticos)</th></tr>
<tr><td>Más respuesta por <b>acumulación de Ca²⁺</b> en el terminal: <b>facilitación</b> y <b>potenciación postetánica</b></td><td><b>LTP</b> con alta frecuencia y <b>LTD</b> con baja frecuencia: cambia la eficacia sináptica</td></tr>
<tr><td><b>Fatiga sináptica:</b> depresión a corto plazo, por falta de vesículas</td><td></td></tr></table>
<p>En los apartados siguientes se ve cada uno con su experimento.</p>
''')
A('''<h3>Facilitación y depresión de pulso par</h3>
<p><b>El experimento.</b> Se dan <b>dos estímulos seguidos</b> (un «par de pulsos») al terminal presináptico y se mide la corriente postsináptica que produce cada uno: I<sub>1</sub> la del primero e I<sub>2</sub> la del segundo. Luego se repite cambiando el tiempo entre los dos estímulos (el intervalo, Δt).</p>
<ul>
<li><b>Facilitación de pulso par:</b> I<sub>2</sub> sale <b>mayor</b> que I<sub>1</sub>. El Ca²⁺ que entró con el primer estímulo aún no se ha retirado del terminal (la bomba Ca²⁺ ATPasa de membrana (PMCA) y el intercambiador Na⁺/Ca²⁺ (NCX) necesitan su tiempo). Al Ca²⁺ nuevo se le suma ese <b>Ca²⁺ residual</b> y se liberan más vesículas. Cuanto más juntos los estímulos, más Ca²⁺ queda y más facilitación.</li>
<li><b>Depresión de pulso par:</b> en otras sinapsis I<sub>2</sub> sale <b>menor</b>. Son sinapsis que con el primer estímulo gastan casi todas sus vesículas ancladas, así que al segundo quedan pocas listas.</li>
</ul>
<p><b>Diapositiva «Facilitación de pulso par»</b> (redibujada abajo):</p>
<ul>
<li><b>A, los tres registros.</b> En cada uno, la línea fina de arriba marca los dos estímulos (los dos piquitos) y la curva de debajo es la corriente postsináptica, que va <b>hacia abajo porque es de entrada</b> (la barra mide 100 pA). Arriba, los dos estímulos casi juntos (unos 3 ms): las dos corrientes se montan y la segunda sale casi el doble. En medio, separados unos 20 ms: la segunda, solo un poco mayor. Abajo, separados unos 40 ms: las dos iguales.</li>
<li><b>B, la gráfica.</b> Eje horizontal: el intervalo entre los dos estímulos, en ms. Eje vertical: el <b>PPR</b> (<i>paired-pulse ratio</i>, cociente de pulsos pareados), que es la segunda respuesta dividida entre la primera. PPR = 1 quiere decir que las dos son iguales (línea de puntos); PPR mayor que 1, que hay facilitación. Con 3 ms el PPR es casi 2; a los 20 ms ya es 1, y así se queda.</li>
</ul>
''')
A(fig(F.fig_ppr_diapo(), 'Diapositiva «Facilitación de pulso par». A: con los estímulos muy juntos la segunda corriente es casi el doble; a 40 ms son iguales. B: el PPR (2.ª ÷ 1.ª) baja de casi 2 a 1 en unos 20 ms.'))
A('''<p><b>Diapositiva «Modificaciones funcionales a corto plazo»</b> (redibujada abajo). Compara una sinapsis que facilita con otra que se deprime:</p>
<ul>
<li><b>Arriba, los registros.</b> Igual que antes: dos estímulos separados Δt y las dos corrientes hacia abajo. A la izquierda I<sub>2</sub> es mucho mayor que I<sub>1</sub> (facilitación); a la derecha I<sub>2</sub> es menor (depresión).</li>
<li><b>Abajo a la izquierda, la facilitación.</b> Eje vertical: (I<sub>2</sub> − I<sub>1</sub>) ÷ I<sub>1</sub>, es decir, cuánto ha crecido la segunda respecto a la primera (0 = iguales; 1 = el doble; 2 = el triple). Eje horizontal: Δt en ms. Con los estímulos muy juntos vale cerca de 2 y va bajando hasta casi 0 hacia los 500 ms.</li>
<li><b>Abajo a la derecha, la depresión.</b> Eje vertical: I<sub>2</sub> ÷ I<sub>1</sub> (1 = iguales). Eje horizontal: Δt, ahora en <b>segundos</b>. Con los estímulos juntos la segunda es solo un 60 % de la primera, y hace falta separarlos unos 10 s para que vuelva a ser igual: la sinapsis tarda en reponer sus vesículas listas.</li>
</ul>
<p>Fíjate en que cada sinapsis tiene sus tiempos: en la primera diapositiva la facilitación se acaba en unos 20 ms y en esta dura cientos de milisegundos.</p>
''')
A(fig(F.fig_pulsos_diapo(), 'Diapositiva «Modificaciones funcionales a corto plazo». Izquierda: la facilitación cae al separar los estímulos (escala en ms). Derecha: la depresión se recupera al separar los estímulos, pero tarda segundos.'))
A('''<h3>Potenciación postetánica y fatiga sináptica</h3>
<ul>
<li><b>Potenciación postetánica:</b> tras un <b>tren muy rápido</b> («tétanos», por ejemplo 100 estímulos por segundo) se acumula mucho Ca²⁺ y las respuestas quedan mayores durante un tiempo (corto-medio plazo). En la diapositiva se ven los potenciales antes del tren (pequeños) y a los 4, 8, 14 y 27 s después: siguen siendo mayores y van bajando poco a poco; según la sinapsis, dura de segundos a minutos. Es una facilitación más grande y más larga.</li>
<li><b>Fatiga sináptica:</b> si el tren sigue, las respuestas <b>bajan</b> porque el terminal gasta vesículas más rápido de lo que las repone. Se recupera con descanso.</li>
</ul>
<p><b>Qué se ve en la diapositiva</b> (redibujada abajo; es la de «Modificaciones funcionales a corto y largo plazo»):</p>
<ul>
<li><b>Facilitación</b> (izquierda): voltaje en la célula postsináptica (hacia arriba, despolariza) frente al tiempo, mientras se dan estímulos seguidos. Cada potencial sale más alto que el anterior porque se va acumulando Ca²⁺ en el terminal. Escalas: 1 mV y 3 ms.</li>
<li><b>Potenciación postetánica</b> (derecha): cada línea es la respuesta a un estímulo suelto (voltaje hacia arriba frente al tiempo; escala de 10 ms). Las dos de arriba, antes del tétanos: pequeñas. Las de debajo, a los 4, 8, 14 y 27 s después del tétanos (la flecha es el tiempo que pasa): con el mismo estímulo, mucho mayores, y van bajando poco a poco hacia lo normal.</li>
</ul>
<p>La fatiga sináptica no sale en la diapositiva: sería ver cómo, si el tren sigue mucho rato, los potenciales acaban haciéndose más pequeños.</p>
''')
A(fig(F.fig_ptp_diapo(), 'Diapositiva «Modificaciones funcionales a corto y largo plazo». Izquierda: facilitación, cada potencial mayor que el anterior. Derecha: potenciación postetánica, respuestas mucho mayores tras el tétanos que van bajando con los segundos.'))

A('''<h3>Potenciación y depresión a largo plazo (LTP y LTD)</h3>
<p>Duran <b>horas o días</b> y son la base celular del <b>aprendizaje y la memoria</b>. Ejemplo: una sinapsis de glutamato del hipocampo, con el receptor de glutamato tipo AMPA y el receptor de glutamato tipo NMDA (tema 13). En las diapositivas en inglés, al receptor AMPA lo llaman <i>non-NMDA receptor</i> (receptor no NMDA); y en la gráfica en castellano, la LTP aparece como <b>PLP</b> (potenciación a largo plazo).</p>
<ul>
<li><b>Alta frecuencia</b> (por ejemplo, 100 Hz durante 1 s): el PPSE queda al 140–150 % durante horas → <b>LTP</b>.</li>
<li><b>Baja frecuencia</b> larga (por ejemplo, 1 Hz durante 15 min): el PPSE queda al 70 % → <b>LTD</b>.</li>
</ul>
<p><b>Qué se ve en la gráfica.</b> Cada punto es un PPSE (en la diapositiva, «respuesta postsináptica al choque presináptico»: el estímulo eléctrico que se da al terminal). Primero las «mediciones de referencia», luego la «estimulación de acondicionamiento» (para producir una activación fuerte de los receptores NMDA) y después las «mediciones posteriores al condicionamiento». Vertical: su tamaño en % del inicial (hacia arriba, mayor). Horizontal: tiempo en minutos; en 0, la estimulación. Rojos por encima del 100 % (LTP), azules por debajo (LTD).</p>
''')
A(fig(F.fig_ltp_curva(), 'Tras alta frecuencia (franja amarilla), la respuesta queda aumentada: LTP. Tras baja frecuencia larga (franja azul), queda disminuida: LTD.'))
A('''<p><b>Mecanismo de la LTP.</b> La clave es el receptor de glutamato tipo NMDA, que en reposo está <b>tapado por Mg²⁺</b>:</p>
<ol>
<li>Con un estímulo suelto solo se abren los receptores de glutamato tipo AMPA (entra Na⁺); el NMDA sigue tapado.</li>
<li>Con alta frecuencia la espina se <b>despolariza</b> mucho y el Mg²⁺ <b>sale</b> del poro (el interior ya no lo atrae).</li>
<li>El receptor NMDA deja entrar <b>mucho Ca²⁺</b>. Es un <b>detector de coincidencia</b>: necesita glutamato <b>y</b> despolarización.</li>
<li>El Ca²⁺ activa la <b>CaMKII</b> (quinasa dependiente de Ca²⁺ y calmodulina), que fosforila los receptores AMPA y hace que se <b>inserten más</b> en la membrana.</li>
<li>Más receptores AMPA → más corriente con el mismo glutamato → sinapsis <b>potenciada</b>.</li>
</ol>
<p><b>LTD, al revés:</b> con baja frecuencia entra <b>poco Ca²⁺</b> durante mucho tiempo. Eso activa <b>fosfatasas</b> (quitan fosfatos: calcineurina y proteína fosfatasa 1) y se <b>retiran</b> receptores AMPA. En los dos casos hay un <b>paso 5</b>: la CaMKII (en la LTP) o la calcineurina (en la LTD) ponen en marcha la <b>transcripción o la traducción</b> de proteínas nuevas, que son las que mantienen el cambio a largo plazo. Así, el Ca²⁺ decide si la sinapsis se refuerza o se debilita según <b>cuánto</b> entre.</p>
''')
A(fig(F.fig_ltp_ltd3d(), 'LTP (izquierda): sale el Mg²⁺ del receptor NMDA, entra mucho Ca²⁺, la CaMKII inserta más receptores AMPA. LTD (derecha): entra poco Ca²⁺, las fosfatasas retiran receptores AMPA.'))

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
