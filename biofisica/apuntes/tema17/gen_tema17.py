"""Genera tema17_apuntes.html (Tema 17: mecanismos generales de la secreción celular). Después: fracciones.py y maquetar.py."""
import re
import figs_t17 as F

H = '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema17/tema17_apuntes.html'
MODELO = '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema13/tema13_apuntes.html'

m = open(MODELO).read()
head = m[:m.find('<body')]
head = re.sub(r'<title>.*?</title>', '<title>Tema 17 · Mecanismos generales de la secreción celular</title>', head, flags=re.S)
head = re.sub(r'<script.*?</script>', '', head, flags=re.S)

def fig(svg, cap):
    return f'<figure>{svg}<figcaption>{cap}</figcaption></figure>\n'

def FR(a, b):
    return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'

c = []
A = c.append

A('''<h1>TEMA 17 : MECANISMOS GENERALES<br>DE LA SECRECIÓN CELULAR</h1>
<hr class="regla"><div class="portada"><div class="curso">Biofísica · 2.º curso</div><div class="autor">Javier Falero Álvarez<br>Grado en Bioquímica · Universidad de Sevilla</div></div><div class="indice"><div class="tit">Índice</div><ol></ol></div>

<p>En los temas 15 y 16 se dijo muchas veces «la vesícula se fusiona con la membrana y libera el neurotransmisor». Este tema abre esa frase y mira dentro: <b>cómo una célula saca moléculas al exterior</b>. Vale para una neurona que libera neurotransmisor, para una célula β del páncreas que libera insulina o para una célula de la médula suprarrenal que libera adrenalina: el mecanismo es el mismo. El tema tiene cuatro partes:</p>
<ol>
<li><b>Tipos de secreción</b>: constitutiva y regulada.</li>
<li><b>Las vesículas secretoras</b>: de qué tipos hay y qué llevan dentro y en su membrana.</li>
<li><b>La exocitosis</b>: cómo se funden dos membranas, qué proteínas lo hacen (el complejo SNARE), cómo se detecta el Ca²⁺ (la sinaptotagmina) y cómo se reciclan las vesículas.</li>
<li><b>Técnicas para medir la secreción</b>: la capacidad de la membrana, la amperometría y la voltametría, y lo que nos han enseñado: el poro de fusión y la fusión reversible.</li>
</ol>
''')

# =====================================================================================
A('<h2>1.TIPOS DE SECRECIÓN</h2>\n')
A('''<h3>Secreción constitutiva y secreción regulada</h3>
<p>Toda célula fabrica en el aparato de Golgi vesículas que acaban fundiéndose con la membrana plasmática. Hay dos formas de hacerlo:</p>
<ul>
<li><b>Secreción constitutiva.</b> Ocurre <b>continuamente</b>, sin necesidad de ninguna señal. Las vesículas salen del Golgi y se funden en cuanto llegan. Sirve para <b>renovar los componentes de la membrana plasmática</b> (sus lípidos y sus proteínas) y para soltar al exterior lo que la célula exporta sin parar (por ejemplo, componentes de la matriz extracelular). La tienen todas las células.</li>
<li><b>Secreción regulada.</b> Sirve para enviar moléculas al exterior <b>cuando hace falta</b>: hormonas o neurotransmisores. Las vesículas se llenan y se quedan <b>almacenadas</b> en el citoplasma, esperando. Solo se funden cuando llega una <b>señal</b>, que casi siempre es una subida de Ca²⁺ en el citosol. La tienen las células especializadas: neuronas, células endocrinas y exocrinas, mastocitos…</li>
</ul>
<p><b>Depende de la molécula.</b> El mecanismo de la secreción regulada depende de qué se quiera sacar:</p>
<ul>
<li>Si la molécula es <b>lipofílica</b> (por ejemplo, una hormona esteroidea), no se puede guardar en una vesícula, porque atravesaría su membrana. Sale por <b>difusión</b> a través de la membrana en cuanto se fabrica, así que se regula controlando su síntesis.</li>
<li>Si es <b>hidrofílica</b> (un neurotransmisor clásico, un péptido, una proteína), no puede atravesar la membrana, así que se guarda en vesículas y sale por <b>fusión vesicular</b> (exocitosis). Es lo que ocupa el resto del tema.</li>
</ul>
''')
A(fig(F.fig_tipos_secrecion(), 'Las dos vías de secreción desde el aparato de Golgi. Arriba, la secreción constitutiva: las vesículas se funden sin parar y renuevan la membrana. Abajo, la secreción regulada: las vesículas se almacenan y solo se funden cuando llega una señal, normalmente la entrada de Ca²⁺.'))

# =====================================================================================
A('<h2>2.LAS VESÍCULAS SECRETORAS</h2>\n')
A('''<h3>Tipos: vesículas claras y vesículas densas</h3>
<p>Clásicamente se han clasificado en <b>vesículas claras</b> y <b>vesículas densas</b>, por su aspecto al microscopio electrónico: las claras se ven vacías, blancas, y las densas tienen un centro oscuro (por las proteínas que llevan dentro). Ya salieron en el tema 16, al hablar de la colocalización. Se diferencian en todo:</p>
<table class="tb"><tr><th>Característica</th><th>Vesículas claras</th><th>Vesículas densas</th></tr>
<tr><td>Contenido</td><td>acetilcolina, aminoácidos (glutámico, aspártico), GABA, glicina</td><td>aminas (noradrenalina, dopamina, serotonina) y péptidos</td></tr>
<tr><td>Diámetro</td><td>50–60 nm</td><td>100–150 nm</td></tr>
<tr><td>Lugar de síntesis</td><td>botón sináptico</td><td>soma</td></tr>
<tr><td>Lugar de fusión</td><td>zona activa</td><td>difuso (en cualquier punto)</td></tr>
<tr><td>Tipo de sinapsis</td><td>rápida</td><td>lenta</td></tr></table>
<p>Todo encaja con lo visto: las claras llevan los neurotransmisores pequeños, que se fabrican en el terminal (tema 15), y se funden en la zona activa, junto a los canales de Ca²⁺, así que liberan muy deprisa. Las densas llevan péptidos, que se fabrican en el soma y viajan por el axón; se funden en cualquier sitio y necesitan más Ca²⁺, así que su efecto es lento.</p>
''')
A(fig(F.fig_claras_densas(), 'Un terminal con los dos tipos de vesícula: las claras (pequeñas, ancladas en la zona activa) y las densas (grandes, de centro oscuro, repartidas por el terminal).'))
A('''<h3>Componentes de las vesículas</h3>
<p><b>Lo que hay dentro.</b> Además del neurotransmisor, una vesícula lleva <b>ATP, GTP, Ca²⁺</b>, tiene un <b>pH ácido</b> (en torno a 5,5) y una <b>matriz de proteoglicanos</b>.</p>
<p><b>Para qué sirve la matriz.</b> Dentro de una vesícula hay muchísimas moléculas de neurotransmisor en un volumen muy pequeño. Si estuvieran sueltas, la <b>presión osmótica</b> sería enorme: entraría agua y la vesícula reventaría. La solución es la matriz:</p>
<ul>
<li>los restos glucídicos de los proteoglicanos están <b>cargados negativamente</b>;</li>
<li>a ellos se unen los restos <b>cargados positivamente</b> de los neurotransmisores (las aminas, por ejemplo);</li>
<li>esto, junto con el Ca²⁺ y el medio ácido, hace que el proteoglicano <b>se pliegue</b> y empaquete el neurotransmisor.</li>
</ul>
<p>Así las moléculas no están libres en disolución y se <b>evita el aumento de la presión osmótica</b>. Recuerda del tema 9 que la presión osmótica depende del número de partículas libres, no de cuántas haya en total.</p>
<p><b>Las proteínas de la membrana vesicular.</b> Son de tres clases:</p>
<ul>
<li><b>De transporte</b>, para llenar la vesícula:
<ul><li>la <b>bomba de protones de tipo vacuolar</b> (V-ATPasa), que mete H⁺ gastando ATP. Es la que acidifica la vesícula y crea el gradiente de H⁺;</li>
<li>los <b>transportadores de neurotransmisor</b> (por ejemplo, el de catecolaminas), que meten el neurotransmisor a cambio de sacar H⁺: usan el gradiente que ha creado la bomba de protones V-ATPasa (transporte activo secundario, tema 8);</li>
<li>el <b>transportador de ATP</b> y el <b>transportador de Ca²⁺</b> (que mete Ca²⁺ a cambio de H⁺).</li></ul></li>
<li><b>De unión al citoesqueleto</b>, como la <b>sinapsina</b>, que sujeta la vesícula a la actina.</li>
<li><b>De ensamblaje a la membrana presináptica</b>, como la <b>sinaptobrevina</b>, que se verá en la fusión.</li>
</ul>
''')
A(fig(F.fig_vesicula_dentro(), 'Una vesícula por dentro. La bomba de protones de tipo vacuolar (V-ATPasa) acidifica el interior; el transportador de neurotransmisor usa ese gradiente de H⁺ para llenarla; también hay un transportador de ATP y otro de Ca²⁺. Dentro, la matriz de proteoglicanos (cargas negativas) retiene el neurotransmisor (bolitas rojas) y el Ca²⁺ (bolitas azules).'))

# =====================================================================================
A('<h2>3.LA EXOCITOSIS: ASPECTOS BIOFÍSICOS Y MOLECULARES</h2>\n')
A('''<h3>La fusión lipídica</h3>
<p>Fundir la membrana de la vesícula con la membrana plasmática no es trivial. Hay una condición: debe hacerse <b>manteniendo la integridad de la membrana plasmática</b>, de forma que en ningún momento haya comunicación entre el medio intracelular y el extracelular. Si se abriera un agujero, el citosol se mezclaría con el exterior y la célula perdería sus gradientes.</p>
<p>Por eso la fusión pasa por varias etapas:</p>
<ol>
<li><b>Reposo:</b> la vesícula está lejos de la membrana.</li>
<li><b>Aposición:</b> la vesícula se acerca hasta casi tocar la membrana. Hay que vencer la repulsión entre las dos superficies, que tienen cabezas polares cargadas y agua pegada.</li>
<li><b>Hemifusión:</b> se funden <b>solo las hojas que se tocan</b> (la hoja de la vesícula que mira al citosol y la hoja interna de la membrana plasmática). Las otras dos siguen separadas, así que todavía no hay comunicación.</li>
<li><b>Fusión:</b> se funden también las otras hojas y se abre un pequeño canal entre el interior de la vesícula y el exterior: el <b>poro de fusión</b>. Si el poro se dilata, la vesícula se aplana en la membrana: <b>fusión completa</b>.</li>
</ol>
<p><b>¿Es fácil?</b> No. Se ha intentado fundir membranas artificiales: se facilita si las dos membranas tienen una composición muy parecida y con una concentración de Ca²⁺ alta, y aun así la velocidad de fusión es <b>unas 1000 veces más lenta</b> que en una sinapsis. Por eso hace falta una maquinaria de proteínas que lo acelere: es lo que se ve a continuación.</p>
''')
A(fig(F.fig_fusion_lipidica(), 'Las etapas de la fusión lipídica. En rojo, las hojas que dan al exterior (o al interior de la vesícula); en azul, las que dan al citosol. En la hemifusión solo se han unido las hojas azules; en la fusión se abre el poro y el contenido sale sin que el citosol toque el exterior.'))

A('''<h3>Grupos de vesículas</h3>
<p>Ya salió en el tema 15. En el terminal presináptico no todas las vesículas están igual de preparadas. Hay dos grupos:</p>
<ul>
<li><b>De reserva:</b> esperando para aproximarse a la membrana. Están unidas al <b>citoesqueleto</b> (a los filamentos de actina) por la sinapsina.</li>
<li><b>Ancladas a la membrana:</b> las que se encuentran junto a la membrana plasmática, en la zona activa, listas para fundirse en cuanto entre Ca²⁺.</li>
</ul>
<p><b>El tráfico entre un grupo y otro lo regulan las sinapsinas</b>, y el que da la orden es, otra vez, el Ca²⁺:</p>
<ol>
<li>Al entrar el Ca²⁺, forma un complejo con la <b>calmodulina</b>.</li>
<li>El complejo Ca²⁺-calmodulina activa a la <b>proteína quinasa II dependiente de Ca²⁺ y calmodulina</b> (CaMKII).</li>
<li>La CaMKII <b>fosforila a la sinapsina</b>.</li>
<li>La sinapsina fosforilada <b>se suelta de la actina</b>, y la vesícula queda libre para acercarse a la membrana y reponer las que se han gastado.</li>
</ol>
<p>Así, cuanto más activa está la neurona (más Ca²⁺), más vesículas pasan de la reserva a la zona activa.</p>
''')
A(fig(F.fig_sinapsina(), 'Los dos grupos de vesículas. Arriba, el conjunto de reserva, sujeto a la actina por la sinapsina (bolitas amarillas). Abajo, las ancladas en la zona activa, junto a los canales de Ca²⁺. A la derecha, la cascada que suelta las de reserva: Ca²⁺-calmodulina → CaMKII → sinapsina fosforilada.'))

A('''<h3>El sistema de atraque y la zona activa</h3>
<p>La <b>zona activa</b> es la parte de la membrana presináptica donde se funden las vesículas. Está llena de proteínas que forman una especie de «muelle»: llevan la vesícula hasta allí, la amarran justo al lado de los <b>canales de Ca²⁺ voltaje-dependientes</b> y la dejan preparada. Las principales son:</p>
<ul>
<li><b>Las proteínas SNARE</b>, el núcleo de la máquina de fusión:
<ul><li>en la vesícula, la <b>sinaptobrevina</b> (también llamada VAMP), que es una <b>v-SNARE</b> (de «vesícula»);</li>
<li>en la membrana presináptica, la <b>sintaxina</b> y la <b>SNAP-25</b>, que son <b>t-SNARE</b> (de «target», la diana).</li></ul></li>
<li><b>La sinaptotagmina</b>, en la vesícula: es el <b>sensor de Ca²⁺</b>. Tiene dos dominios (C2A y C2B) que unen Ca²⁺.</li>
<li>Proteínas que ayudan y regulan: <b>Rab3 y RIM</b>, que llevan la vesícula a la zona activa; <b>Munc18</b>, que sujeta a la sintaxina; y la <b>complexina</b>, que hace de freno del complejo SNARE hasta que llega el Ca²⁺.</li>
</ul>
<p><b>Los nombres</b> salen de unas siglas en inglés que conviene conocer: <b>NSF</b> es el «factor sensible a N-etilmaleimida»; <b>SNAP</b> es la «proteína soluble de unión a NSF»; las <b>SNARE</b> son los «receptores de SNAP»; y la <b>SNAP-25</b> es la «proteína asociada al sinaptosoma de 25 kDa» (que, ojo, no es lo mismo que la SNAP soluble).</p>
''')
A(fig(F.fig_atraque(), 'El sistema de atraque en la zona activa. La sinaptobrevina de la vesícula (rojo) se enrolla con la sintaxina (amarillo) y la SNAP-25 (verde) de la membrana. La sinaptotagmina (azul, con sus dominios C2A y C2B) espera el Ca²⁺ que entrará por el canal de al lado.'))

A('''<h3>El proceso de fusión de las membranas, paso a paso</h3>
<p>Ahora se junta todo. Cuando entra Ca²⁺, una proteína de la membrana de la vesícula, la sinaptotagmina, capta el Ca²⁺ y cambia de configuración, y ese cambio hace que la vesícula salga del complejo que se había formado y se una, membrana con membrana, a la membrana plasmática, liberando el neurotransmisor. Con detalle:</p>
<ol>
<li><b>Atraque.</b> La vesícula, con la sinaptotagmina y la sinaptobrevina (v-SNARE), atraca en la zona activa, cerca de la SNAP-25 y la sintaxina (t-SNARE).</li>
<li><b>Formación del complejo SNARE.</b> Las tres proteínas se enrollan entre sí formando un haz de <b>cuatro hélices</b>: una de la sinaptobrevina, una de la sintaxina y dos de la SNAP-25. Al enrollarse como una cremallera, tiran de las dos membranas y las acercan muchísimo. La complexina se une al complejo y lo frena justo antes de la fusión: la vesícula queda «armada».</li>
<li><b>Entra Ca²⁺ y se abre el poro.</b> El Ca²⁺ entra en el terminal y se une a la <b>sinaptotagmina</b>. La sinaptotagmina con Ca²⁺ desplaza a la complexina y se une al complejo SNARE y a los fosfolípidos de la membrana: las membranas se funden y se forma el <b>poro de fusión</b>.</li>
<li><b>Conclusión de la fusión.</b> La bomba de Ca²⁺ de la membrana plasmática (PMCA) expulsa el Ca²⁺ y la mitocondria lo capta, así que la concentración de Ca²⁺ baja rápidamente. La sinaptotagmina se suelta del complejo SNARE. Ahora el complejo SNARE está todo en la misma membrana (ya no une dos membranas distintas), y la <b>α-SNAP</b> y la <b>NSF</b>, que es una ATPasa, lo desmontan gastando ATP.</li>
<li><b>Reciclaje.</b> La sinaptobrevina vuelve con la endocitosis de la membrana vesicular. La sintaxina y la SNAP-25 quedan libres en la membrana para otro ciclo de fusión.</li>
</ol>
''')
A(fig(F.fig_ciclo_snare(), 'El ciclo del complejo SNARE. 1: la sinaptobrevina (rojo) se acerca a la sintaxina (amarillo) y la SNAP-25 (verde). 2: se enrollan y acercan las membranas. 3: entra Ca²⁺, la sinaptotagmina lo une y se abre el poro de fusión. 4: la NSF y la α-SNAP desmontan el complejo gastando ATP.'))
A('''<p><b>Las toxinas que atacan a las SNARE.</b> La importancia de este complejo se ve muy bien con dos toxinas bacterianas: la <b>toxina tetánica</b> (de <i>Clostridium tetani</i>) y las <b>toxinas botulínicas</b> (de <i>Clostridium botulinum</i>). Las dos son <b>proteasas</b> que entran en el terminal y <b>cortan una de las SNARE</b>:</p>
<ul>
<li>la tetánica y las botulínicas B, D, F y G cortan la <b>sinaptobrevina</b>;</li>
<li>las botulínicas A y E cortan la <b>SNAP-25</b>;</li>
<li>la botulínica C corta la <b>sintaxina</b> (y también la SNAP-25).</li>
</ul>
<p>Sin complejo SNARE no hay fusión, y el terminal <b>deja de liberar neurotransmisor</b>. La botulínica actúa sobre todo en la placa motora: no se libera acetilcolina y el músculo queda paralizado (es el «bótox»). La tetánica viaja hasta la médula y bloquea las interneuronas inhibidoras: sin inhibición, los músculos se contraen sin control (las contracturas del tétanos).</p>
''')
A(fig(F.fig_toxinas(), 'El complejo SNARE estirado, con sus cuatro hélices (sinaptobrevina en rojo, sintaxina en amarillo, SNAP-25 en verde), y los sitios que cortan las toxinas tetánica y botulínicas.'))

A('''<h3>Reciclaje de vesículas</h3>
<p>Si cada vesícula que se funde se quedara para siempre en la membrana, el terminal crecería sin parar y se quedaría sin vesículas. Por eso, una vez fundidas, <b>la membrana de las vesículas vuelve al citoplasma mediante un proceso de endocitosis</b>:</p>
<ol>
<li>En la membrana se forma una invaginación recubierta de <b>clatrina</b>, una proteína que se ensambla en forma de cesta y curva la membrana.</li>
<li>La invaginación se cierra y forma una <b>vacuola endocítica</b>.</li>
<li>Esa vacuola se funde con un <b>endosoma</b>, donde se seleccionan las proteínas.</li>
<li>Del endosoma salen <b>vesículas intracelulares</b> nuevas, que se vuelven a llenar: la bomba de protones V-ATPasa mete H⁺ y el transportador vesicular de neurotransmisor mete el neurotransmisor. Pasan al conjunto de reserva y el ciclo empieza otra vez.</li>
</ol>
<p>Las vesículas densas, que llevan péptidos, no se pueden rellenar en el terminal (los péptidos se fabrican en el soma), así que se forman de nuevo en el <b>aparato de Golgi</b>.</p>
''')
A(fig(F.fig_reciclaje(), 'El ciclo de las vesículas: anclaje, preparación (gasta ATP), fusión (con Ca²⁺), endocitosis con clatrina, paso por el endosoma, recarga de H⁺ y neurotransmisor, y vuelta al conjunto de reserva.'))

# =====================================================================================
A('<h2>4.TÉCNICAS PARA MEDIR LA ACTIVIDAD SECRETORA</h2>\n')
A(f'''<h3>Medida de la capacidad de la membrana</h3>
<p>Se usa una variante del <b>patch clamp</b> (tema 11) en configuración de célula entera: en lugar de medir la corriente resistiva (la de los canales), se mide la <b>corriente capacitativa</b>. Recuerda del tema 10 que la corriente total de membrana es la suma de las dos:</p>
<div class="formula">I<sub>m</sub> = I<sub>i</sub> + I<sub>c</sub> = {FR('ΔV', 'R<sub>m</sub>')} + C<sub>m</sub> · {FR('dV', 'dt')}</div>
<p>Con una despolarización pequeña (que no abre canales) casi solo hay corriente capacitativa, y de ella se saca C<sub>m</sub>.</p>
<p><b>¿Por qué la capacidad dice cuánto se secreta?</b> Porque la membrana es un condensador de placas paralelas (tema 10):</p>
<div class="formula">C = ε · {FR('S', 'd')}</div>
<p>La constante dieléctrica (ε) y el grosor de la membrana (d) no cambian, así que <b>la capacidad es directamente proporcional a la superficie</b> de la membrana. Para una membrana biológica, aproximadamente <b>10 fF por cada µm²</b> (1 µF por cm², tema 10).</p>
<p>Cada vez que una vesícula se funde, su membrana pasa a formar parte de la membrana plasmática: la <b>superficie aumenta</b> y la <b>capacidad sube un escalón</b>. Contando los escalones se cuentan las vesículas, y por el tamaño del escalón se sabe lo grande que era cada una. Si luego hay endocitosis, la capacidad baja.</p>
''')
A(fig(F.fig_capacidad(), 'Medida de la capacidad. Con una pipeta en configuración de célula entera se mide la capacidad de la membrana; cada vesícula que se funde añade su superficie y la capacidad sube un escalón.'))
A('''<h3>Medida de la secreción: voltametría y amperometría</h3>
<p>La capacidad dice cuánta membrana se añade, pero no qué sale. Para medir directamente la sustancia liberada se aprovecha que muchas moléculas se pueden <b>oxidar</b>: si se pone un electrodo (una fibra de carbono) pegado a la célula a un voltaje suficiente, cada molécula que llega a su punta se oxida y le cede electrones, y eso es una corriente que se puede medir. Las moléculas que mejor se detectan así son las <b>catecolaminas</b> (adrenalina, noradrenalina, dopamina) y las <b>indolaminas</b> (serotonina). Hay dos variantes:</p>
<ul>
<li><b>Voltametría:</b> se aplican <b>rampas de voltaje</b> al electrodo y se obtienen los picos de oxidación y de reducción. Cada sustancia se oxida a un voltaje característico, así que sirve para <b>identificar</b> qué se está liberando.</li>
<li><b>Amperometría:</b> se aplica un <b>voltaje constante</b>, suficiente para oxidar la sustancia. La corriente que se obtiene indica el <b>número de moléculas que se está oxidando</b> en cada momento. Cada vesícula que se funde da una <b>espiga</b> de corriente, y el área de la espiga dice cuántas moléculas llevaba.</li>
</ul>
<p>Las dos permiten estudiar la <b>dinámica de la secreción</b> vesícula a vesícula, en milisegundos.</p>
''')
A(fig(F.fig_amperometria(), 'Un electrodo de fibra de carbono pegado a una célula cromafín. Arriba, la amperometría: cada espiga es una vesícula. Abajo, la voltametría: con una rampa de voltaje aparecen los picos de oxidación y reducción de la sustancia.'))
A('''<h3>El poro de fusión</h3>
<p>Con la amperometría se vio algo inesperado. Cuando una vesícula se funde, la secreción no empieza de golpe: primero hay una <b>secreción inicial pequeña</b> (un «pie» en el registro) y luego <b>aumenta</b> bruscamente (la espiga).</p>
<p><b>¿Por qué?</b> Porque primero se forma una conexión estrecha entre el interior de la vesícula y el exterior celular: el <b>poro de fusión</b>. Una vez que se establece ese poro, se empieza a liberar la sustancia, pero poco a poco, porque el poro es muy pequeño. Después el poro se dilata y sale todo.</p>
<p>La <b>conductancia</b> de este poro se puede medir mediante el análisis de la impedancia de la membrana. Se ve que parte de un valor inicial, que se alcanza de forma abrupta (el poro se abre de golpe), y luego el poro <b>se va dilatando</b> hasta quedar totalmente expandido. Al expandirse el poro, todo el material de la vesícula sale al exterior.</p>
''')
A(fig(F.fig_poro(), 'Las tres fases de la fusión: poro cerrado, poro abierto (sale poco: el «pie» del registro) y fusión completa (sale todo: la espiga). A la derecha, la liberación de serotonina medida con amperometría.'))
A('''<h3>Fusión completa y fusión reversible</h3>
<p>El poro no siempre llega a dilatarse. También puede <b>cerrarse sin que se produzca la fusión completa</b>, originando una <b>fusión reversible</b> (en inglés se le llama <i>kiss-and-run</i>, «besa y escapa»): la vesícula toca la membrana, abre el poro, suelta parte de su contenido y se separa otra vez.</p>
<ul>
<li>En la amperometría se ven <b>pies</b> sin espiga, o pies que parpadean (el poro se abre y se cierra).</li>
<li>En la capacidad se ven escalones que <b>suben y bajan</b>: la superficie aumenta al abrirse el poro y vuelve a su valor al cerrarse.</li>
</ul>
<p><b>¿Qué ventaja tiene?</b> Que una vesícula puede fusionarse <b>muchas veces</b> sin tener que ser sustituida por otra nueva: no hace falta la endocitosis con clatrina ni pasar por el endosoma, y el reciclaje es mucho más rápido.</p>
''')
A(fig(F.fig_reversible(), 'Registros de liberación (rojo) y de superficie de membrana (azul). En la fusión completa hay un pie, una espiga y la superficie queda aumentada. En la fusión reversible solo hay pies, y la superficie sube y baja cada vez que el poro se abre y se cierra.'))

# =====================================================================================
A('<h2>5.LO QUE HAY QUE LLEVAR SABIDO</h2>\n')
A('''<ul>
<li>Secreción <b>constitutiva</b> (continua, renueva la membrana) y <b>regulada</b> (con señal, hormonas y neurotransmisores). Lipofílicas por difusión; hidrofílicas por fusión vesicular.</li>
<li>Vesículas <b>claras</b> (50–60 nm; acetilcolina, aminoácidos, GABA, glicina; botón; zona activa; rápidas) y <b>densas</b> (100–150 nm; aminas y péptidos; soma; difuso; lentas).</li>
<li>Dentro: neurotransmisor, ATP, GTP, Ca²⁺, pH ácido y matriz de proteoglicanos (−), que une el neurotransmisor (+) y el Ca²⁺ y se pliega: evita la presión osmótica. Membrana: transporte (V-ATPasa, transportadores de neurotransmisor, ATP y Ca²⁺), unión al citoesqueleto (sinapsina), ensamblaje (sinaptobrevina).</li>
</ul>
<ul>
<li>Fusión lipídica: sin comunicar citosol y exterior; aposición → hemifusión → poro de fusión. Artificialmente es unas 1000 veces más lenta.</li>
<li>Vesículas de reserva (actina, sinapsina) y ancladas. Ca²⁺ → calmodulina → CaMKII → fosforila la sinapsina → se suelta de la actina.</li>
<li>SNARE: sinaptobrevina (v-SNARE, vesícula) + sintaxina y SNAP-25 (t-SNARE, membrana): haz de cuatro hélices. Sinaptotagmina: sensor de Ca²⁺; desplaza a la complexina y abre el poro. NSF (ATPasa) y α-SNAP desmontan el complejo. Toxinas tetánica y botulínicas cortan las SNARE.</li>
</ul>
<ul>
<li>Reciclaje: endocitosis con clatrina → vacuola endocítica → endosoma → vesícula recargada (las densas, desde el Golgi).</li>
<li>Capacidad: C = ε · S entre d, proporcional a la superficie (10 fF por µm²); cada vesícula, un escalón.</li>
<li>Voltametría (rampas: picos de oxidación y reducción) y amperometría (voltaje fijo: corriente = moléculas oxidadas); sobre todo catecolaminas e indolaminas.</li>
<li>Poro de fusión: «pie» y luego espiga; su conductancia sube de golpe y luego se dilata. Fusión reversible: el poro se cierra sin fusión completa y la vesícula se reutiliza.</li>
</ul>
''')

html = head + '<body>\n\n' + ''.join(c) + '\n</body>\n</html>\n'
open(H, 'w').write(html)
print('ok', len(html))
