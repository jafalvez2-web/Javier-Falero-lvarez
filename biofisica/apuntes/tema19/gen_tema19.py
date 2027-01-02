"""Genera tema19_apuntes.html (Tema 19: músculo esquelético). Después: fracciones.py y maquetar.py."""
import re
import figs_t19 as F

H = '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema19/tema19_apuntes.html'
MODELO = '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema13/tema13_apuntes.html'

m = open(MODELO).read()
head = m[:m.find('<body')]
head = re.sub(r'<title>.*?</title>', '<title>Tema 19 · Músculo esquelético</title>', head, flags=re.S)
head = re.sub(r'<script.*?</script>', '', head, flags=re.S)

def pq(svg, pc):
    return svg.replace('<svg ', f'<svg style="width:{pc}%;margin:0 auto;display:block" ', 1)

def figx(svg, cap, exp):
    return f'<figure>{svg}<figcaption>{cap}</figcaption><div class="exp" style="text-align:left;margin-top:3mm">{exp}</div></figure>\n'

def FR(a, b):
    return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'

c = []
A = c.append

A('''<h1>TEMA 19 : TIPOS Y FUNCIONES DE LAS CÉLULAS<br>MUSCULARES. MÚSCULO ESQUELÉTICO</h1>
<hr class="regla"><div class="portada"><div class="curso">Biofísica · 2.º curso</div><div class="autor">Javier Falero Álvarez<br>Grado en Bioquímica · Universidad de Sevilla</div></div><div class="indice"><div class="tit">Índice</div><ol></ol></div>

<p>El músculo es el tejido que convierte una señal eléctrica en fuerza y movimiento. Este tema sigue el camino completo en el músculo esquelético:</p>
<ol>
<li><b>Tipos de músculos y transmisión neuromuscular:</b> cómo la motoneurona excita a la fibra muscular.</li>
<li><b>Estructura del músculo esquelético:</b> de músculo a fibra, miofibrilla, sarcómero y miofilamentos.</li>
<li><b>Acoplamiento excitación-contracción y metabolismo:</b> cómo el potencial de acción libera Ca²⁺, cómo se unen actina y miosina, cómo se relaja y de dónde sale el ATP.</li>
<li><b>Mecánica de la contracción:</b> tensión pasiva, activa y total; relaciones longitud-tensión, velocidad-tensión y potencia-tensión; contracciones isométrica, isotónica y tetánica.</li>
<li><b>Tipos de fibras musculares y unidad motora:</b> cómo se gradúa la fuerza.</li>
</ol>
''')

# =====================================================================================
A('<h2>1.TIPOS DE MÚSCULOS Y TRANSMISIÓN NEUROMUSCULAR</h2>\n')
A('''<h3>Tipos de músculos</h3>
<p>Los músculos se clasifican de tres maneras a la vez:</p>
''')
A(figx(F.fig_tipos(), 'Clasificación de los músculos.', '''<p><b>Explicación del dibujo de arriba.</b> Cada columna es un criterio:</p>
<ul>
<li><b>Por el modo de control:</b> el <b>esquelético</b> es <b>voluntario</b>; el <b>cardíaco</b> y el <b>visceral</b> son <b>involuntarios</b>.</li>
<li><b>Por su aspecto al microscopio (histológica):</b> el esquelético y el cardíaco son <b>estriados</b> (tienen bandas, por la ordenación de sus filamentos); el visceral es <b>liso</b>.</li>
</ul>
<p>Este tema es del músculo <b>esquelético</b>: voluntario y estriado.</p>'''))

A('''<h3>Transmisión neuromuscular</h3>
<p>Se establece entre el <b>terminal axónico de la motoneurona</b> y la <b>fibra muscular</b>, y el neurotransmisor es la <b>acetilcolina</b> (ACh). Fue de las primeras sinapsis que se estudiaron, porque es muy grande y muy accesible: se pueden registrar a la vez el axón y la fibra muscular, y se distinguen bien sus tres partes.</p>
''')
A(figx(F.fig_union(), 'La unión neuromuscular: vista general y detalle.', '''<p><b>Explicación de los dos dibujos de arriba.</b> A la izquierda, la vista general (en la diapositiva, una foto al microscopio electrónico de barrido): el axón de la motoneurona somática se divide en <b>colaterales</b> (ramas), y cada rama acaba en <b>botones terminales</b> sobre una fibra muscular esquelética; junto a ellas pasa un capilar. A la derecha, el detalle de la sinapsis, con sus tres partes:</p>
<ul>
<li><b>Terminación nerviosa:</b> cada fibra nerviosa se divide en una serie de ramas que hacen contacto con <b>fibras musculares individuales</b>. Estas terminaciones tienen <b>engrosamientos</b> que se introducen en depresiones de la fibra muscular, y presentan <b>acúmulos de vesículas</b> con ACh. Cerca de donde se liberan están los <b>canales de calcio</b>.</li>
<li><b>Hendidura sináptica:</b> un espacio de unos <b>50 nm</b>, con una <b>matriz fibrosa de colágeno y proteoglicanos</b>, donde está la <b>acetilcolinesterasa</b>.</li>
<li><b>Membrana muscular:</b> presenta unas invaginaciones, los <b>pliegues de unión</b>, donde se encuentran los <b>receptores de ACh</b> (verde).</li>
</ul>'''))

A('''<h3>Características funcionales: el papel del calcio externo</h3>
<p>Para que la motoneurona libere ACh hace falta <b>Ca²⁺ fuera de la célula</b> (lo mismo que en el tema 15). Se demostró así:</p>
''')
A(figx(F.fig_calcio_externo(), 'El experimento del calcio externo.', '''<p><b>Explicación de los dibujos de arriba.</b> A, el montaje: se estimula el terminal presináptico del axón motor, una pipeta puede expulsar Ca²⁺ junto al terminal, y un microelectrodo registra el potencial postsináptico en la célula muscular. El medio no tiene Ca²⁺. B, las trazas (de abajo arriba: estímulo, expulsión de Ca²⁺ y potencial postsináptico):</p>
<ol>
<li>Se estimula sin Ca²⁺: <b>no hay potencial postsináptico</b>.</li>
<li>Se expulsa Ca²⁺ justo <b>antes</b> del estímulo: <b>sí hay</b> potencial postsináptico.</li>
<li>Se expulsa Ca²⁺ <b>después</b> del estímulo: no hay potencial. El Ca²⁺ tiene que estar <b>en el momento</b> en que llega el potencial de acción al terminal.</li>
</ol>'''))

A('''<h3>Liberación cuántica</h3>
<p><b>Potenciales de placa en miniatura.</b> Sin ninguna estimulación también ocurren potenciales postsinápticos, que se llaman <b>«en miniatura»</b> (en inglés, MEPP). Tienen una amplitud media de <b>0,4 mV</b>.</p>
''')
A(figx(F.fig_mepp(), 'Potenciales de placa en miniatura.', '''<p><b>Explicación de las gráficas de arriba.</b> A: seis registros de la fibra muscular sin estimular (eje vertical, voltaje, la barra es 2 mV; horizontal, tiempo, 10 ms). De vez en cuando aparece un pequeño potencial: es la liberación espontánea de <b>una vesícula</b> de ACh. B: histograma de sus amplitudes (eje horizontal, amplitud en mV; eje vertical, cuántas veces se ha visto cada amplitud). Casi todas están alrededor de <b>0,4 mV</b>: la curva tiene un solo pico, porque cada miniatura es siempre una vesícula.</p>'''))
A('''<p><b>Liberación cuántica de acetilcolina.</b> Cuando se registra el potencial postsináptico con una <b>baja concentración de calcio externo</b> (para que se liberen pocas vesículas), los potenciales que aparecen al estimular son <b>múltiplos enteros de los MEPP</b>. Por eso se dice que la liberación es <b>cuántica</b>: va por «paquetes», que son las vesículas.</p>
''')
A(figx(F.fig_cuantica(), 'Con poco Ca²⁺ externo, la respuesta es un número entero de miniaturas.', '''<p><b>Explicación de las gráficas de arriba.</b> A: ocho estimulaciones del axón motor (la flecha marca el estímulo). Unas veces no sale nada (<b>fallo</b>); otras, 0,4 mV (<b>una unidad</b>, una vesícula), 0,8 mV (<b>doble</b>) o 1,6 mV (<b>cuádruple</b>). Los asteriscos son miniaturas espontáneas de 0,4 mV. B: histograma de las amplitudes tras muchas estimulaciones (eje horizontal, amplitud en mV; vertical, número de observaciones). No es una campana: tiene <b>picos en 0, 0,4, 0,8, 1,2 y 1,6 mV</b> (fallos, unidades, dobles, triples y cuádruples). Las amplitudes intermedias casi no aparecen: no se libera «media vesícula».</p>'''))

A('''<h3>Potencial de placa terminal</h3>
<ul>
<li>Cada potencial de acción libera <b>entre 100 y 200 vesículas de ACh</b>, que tienden a despolarizar la membrana postsináptica <b>hacia un potencial de 0 mV</b> (el potencial de reversión del receptor de ACh, que deja pasar Na⁺ y K⁺, tema 16).</li>
<li>A esta despolarización se le llama <b>potencial de placa terminal</b>, porque se da en la zona de la membrana llamada <b>placa motora terminal</b>.</li>
<li>En condiciones de salud <b>siempre supera el umbral</b>: siempre se genera un potencial de acción en las cercanías de la placa, donde hay canales de Na⁺ voltaje-dependientes, y se propaga por toda la membrana del músculo. Cada potencial de acción de la motoneurona da, por tanto, un potencial de acción en la fibra.</li>
<li>La ACh es eliminada de la hendidura por la <b>acetilcolinesterasa</b>, y la <b>colina</b> es recaptada por el terminal.</li>
</ul>
''')
A(figx(F.fig_placa(), 'Registros a distintas distancias de la placa motora.', '''<p><b>Explicación de las gráficas de arriba.</b> A la izquierda, dónde está cada electrodo: (1) en el axón motor; (2) en la placa; (3) cerca de la placa; (4) lejos de ella. A la derecha, el potencial de membrana (de −80 a +30 mV) frente al tiempo (de 0 a 12 ms):</p>
<ol>
<li><b>Potencial de acción del axón motor</b>, a los 1–2 ms.</li>
<li><b>Potencial de placa:</b> una despolarización grande que sube hacia el potencial de reversión y baja despacio. Por sí solo no es un potencial de acción.</li>
<li><b>Mezcla de los dos potenciales:</b> cerca de la placa, el potencial de placa sube, pasa el umbral y encima arranca un potencial de acción.</li>
<li><b>Potencial de acción del músculo</b>, lejos de la placa: ya solo se ve el potencial de acción que se propaga.</li>
</ol>'''))

# =====================================================================================
A('<h2>2.ESTRUCTURA DEL MÚSCULO ESQUELÉTICO</h2>\n')
A('''<h3>Morfología y disposición del sarcoplasma</h3>
<ul>
<li>Los músculos <b>se unen a los huesos mediante tendones o aponeurosis</b>, y el <b>tejido conjuntivo</b> también participa en su estructura: el <b>epimisio</b> envuelve el músculo entero, el <b>perimisio</b> cada fascículo y el <b>endomisio</b> cada fibra.</li>
<li>La fibra muscular es una célula larga y <b>multinucleada</b>.</li>
<li>Tiene un <b>retículo sarcoplásmico con tríada</b>.</li>
<li>Las <b>miofibrillas ocupan la mayor parte del espacio intracelular</b>.</li>
</ul>
<p>Todo lo del músculo lleva el prefijo <b>sarco-</b> (del griego <i>sarx</i>, carne): la membrana es el <b>sarcolema</b>, el citoplasma el <b>sarcoplasma</b> y el retículo endoplásmico el <b>retículo sarcoplásmico</b>.</p>
''')
A(figx(F.fig_musculo(), 'Del músculo a la fibra muscular.', '''<p><b>Explicación del dibujo de arriba.</b> Arriba a la izquierda, el músculo unido al hueso por el tendón y envuelto por el epimisio; dentro, los fascículos, cada uno envuelto por el perimisio. Abajo, una fibra (una célula) aumentada: el sarcolema por fuera, varios núcleos, mitocondrias y, ocupándolo casi todo, las <b>miofibrillas</b>, cada una rodeada por el <b>retículo sarcoplásmico</b> (amarillo). Los <b>túbulos T</b> (verde) son invaginaciones del sarcolema que entran hacia el interior a la altura de las bandas.</p>'''))
A('''<h3>La tríada</h3>
<p>El <b>túbulo T</b> es una invaginación de la membrana, así que por dentro tiene <b>líquido extracelular</b>. Cuando un potencial de acción recorre el sarcolema, también se propaga por el túbulo T, y así <b>el potencial de acción se introduce dentro de la fibra</b>. Cada túbulo T queda entre dos <b>cisternas terminales</b> del retículo sarcoplásmico: el conjunto de las tres estructuras es la <b>tríada</b>. En el músculo esquelético las tríadas están a la altura de las líneas Z (en la foto de la diapositiva se ven el túbulo T, las dos cisternas y la línea Z; la barra es 0,5 µm).</p>
''')
A(figx(F.fig_triada(), 'Dos tríadas vistas de lado.', '''<p><b>Explicación del dibujo de arriba.</b> En verde, el túbulo T, que baja desde la superficie; a cada lado, una cisterna terminal del retículo sarcoplásmico (amarillo), llena de Ca²⁺ (puntos verdes). Las cisternas se continúan con los tubos del retículo, que rodean las miofibrillas. La línea de puntos de abajo es la línea Z.</p>'''))

A('''<h3>Estructura de la miofibrilla: el sarcómero</h3>
<p>Las miofibrillas están constituidas por <b>miofilamentos de dos tipos: finos y gruesos</b>. Su ordenación forma las bandas que dan el aspecto estriado:</p>
<ul>
<li><b>Banda I:</b> solo hay <b>filamentos finos</b>. En su centro está la <b>línea Z</b>, la zona de unión de los miofilamentos finos.</li>
<li><b>Banda A:</b> hay <b>filamentos finos y gruesos</b>; coincide con la longitud de los gruesos. Es más oscura porque ahí se solapan los dos. En su centro está la <b>zona H</b> (o banda H), con <b>solo filamentos gruesos</b>, y en el centro de esta, la zona de unión de los filamentos gruesos, la <b>línea M</b>.</li>
<li>La distancia de una línea Z a la siguiente es el <b>sarcómero</b> (o sarcómera), la <b>unidad estructural</b>; mide unos <b>2,2 µm</b>.</li>
</ul>
<p><b>Otras proteínas</b> (dichas en clase): la <b>titina</b>, la proteína de mayor tamaño molecular que se conoce, une también los filamentos gruesos a la línea Z (y es elástica); la <b>nebulina</b>, asociada a los filamentos finos, les da estabilidad en su unión a la línea Z. En la línea Z está además la <b>α-actinina</b>.</p>
''')
A(figx(F.fig_sarcomero(), 'Un sarcómero y sus cortes transversales.', '''<p><b>Explicación del dibujo de arriba.</b> Arriba, un sarcómero entre dos líneas Z (zigzag): los filamentos finos (rojo, actina) salen de cada línea Z hacia el centro; los gruesos (morado, miosina) están en el centro, unidos en la línea M, con las cabezas de miosina hacia los lados (no hay cabezas en el centro). Abajo, lo que se ve si se corta el sarcómero a distintos niveles:</p>
<ul>
<li><b>A, en la banda I:</b> solo puntos de actina.</li>
<li><b>B, donde se solapan:</b> cada filamento grueso queda rodeado por <b>seis filamentos finos</b>, en una red hexagonal muy regular.</li>
<li><b>C, en la zona H:</b> solo miosina.</li>
<li><b>D, en la línea M:</b> los gruesos unidos entre sí por las proteínas de la línea M.</li>
</ul>'''))

A('''<h3>Composición de los miofilamentos</h3>
<p><b>Filamentos gruesos: la miosina.</b> Están formados por moléculas de <b>miosina</b>, cada una formada por <b>dos cadenas pesadas y cuatro ligeras</b>.</p>
''')
A(figx(F.fig_miosina(), 'La molécula de miosina y el filamento grueso.', '''<p><b>Explicación del dibujo de arriba.</b> Arriba, el filamento grueso: muchas moléculas de miosina unidas entre sí por la cola, con las cabezas asomando hacia fuera. Abajo, una molécula aumentada:</p>
<ul>
<li><b>Cola:</b> las dos cadenas pesadas enrolladas en doble hélice.</li>
<li><b>Bisagras flexibles</b> (los puntos blancos): una entre la cola y el <b>brazo</b>, y otra entre el brazo y las cabezas.</li>
<li><b>Dos cabezas globulares:</b> la prolongación de las cadenas pesadas. Tienen el sitio de unión a la actina y la <b>actividad ATPasa</b>.</li>
<li><b>Cuello con las cadenas ligeras:</b> dos por cabeza; unas se llaman <b>esenciales</b> y otras <b>reguladoras</b> (en clase no se entró en qué hace cada una).</li>
</ul>'''))
A('''<p><b>Filamentos finos: actina, tropomiosina y troponina.</b> Están compuestos de tres proteínas:</p>
<ul>
<li>La <b>actina</b>, en <b>2 cadenas</b>: la actina F (filamentosa) es un polímero de actina G (globular), con dos hebras enrolladas en doble hélice.</li>
<li>La <b>tropomiosina</b>, en los <b>surcos de la doble hélice de la actina</b>.</li>
<li>La <b>troponina</b>, con <b>tres subunidades, T, I y C</b> (se preguntó en clase):
<ul>
<li><b>Troponina T:</b> se llama así porque se une a la <b>tropomiosina</b>.</li>
<li><b>Troponina I:</b> porque <b>inhibe</b> la unión entre actina y miosina.</li>
<li><b>Troponina C:</b> porque tiene afinidad por el <b>calcio</b> y lo capta.</li>
</ul></li>
</ul>
''')
A(figx(F.fig_fino(), 'El filamento fino sin Ca²⁺ y con Ca²⁺.', '''<p><b>Explicación del dibujo de arriba.</b> En los dos casos, el filamento fino arriba (actina en rosa, tropomiosina en azul, troponina en rojo) y las cabezas de miosina debajo (verde). <b>Arriba, en reposo:</b> la tropomiosina tapa los <b>sitios de unión</b> de la actina (amarillos) y la cabeza de miosina no puede unirse. <b>Abajo, con Ca²⁺:</b> el Ca²⁺ (verde claro) se une a la troponina C, la troponina cambia de forma y la troponina T tira de la tropomiosina, que se desplaza y deja libres los sitios de unión. Las cabezas de miosina se unen a ellos.</p>'''))

# =====================================================================================
A('<h2>3.ACOPLAMIENTO EXCITACIÓN-CONTRACCIÓN Y METABOLISMO</h2>\n')
A('''<h3>Liberación del calcio</h3>
<p><b>Un único potencial de acción va a originar una sacudida muscular.</b> El potencial de acción se propaga por los <b>túbulos T</b> hacia el interior de la célula. En la membrana del túbulo hay unos <b>receptores de dihidropiridinas</b>, que son <b>canales de Ca²⁺ voltaje-dependientes tipo L (Cav1.1)</b>, conectados a los <b>receptores de rianodina tipo 1</b> (RyR1) del retículo sarcoplásmico. «Receptor de dihidropiridina» es el nombre histórico (lo bloquean las dihidropiridinas, como en la célula β del tema 18), pero es un canal de Ca²⁺ tipo L: se pueden usar los dos.</p>
''')
A(figx(F.fig_triada_exc(), 'La tríada en reposo y durante la excitación.', '''<p><b>Explicación de los dos dibujos de arriba.</b> En cada uno, a la izquierda la cisterna terminal del retículo sarcoplásmico y a la derecha el túbulo T. Los signos son la carga de la membrana del túbulo: <b>en reposo</b>, negativa por dentro; <b>en excitación</b>, se invierte. El receptor de dihidropiridina (azul) está frente al receptor de rianodina tipo 1 (rojo). En reposo el receptor de rianodina tipo 1 está cerrado y el Ca²⁺ se queda en la cisterna; en la excitación el receptor de rianodina tipo 1 se abre y el Ca²⁺ sale al sarcoplasma. La bomba de Ca²⁺ (amarillo, gasta ATP) es la que lo vuelve a meter.</p>'''))
A(figx(F.fig_aec(), 'La secuencia completa del acoplamiento excitación-contracción.', '''<p><b>Explicación del dibujo de arriba</b> (los números son los de la diapositiva):</p>
<ol>
<li>El terminal de la motoneurona libera <b>ACh</b> en la placa motora.</li>
<li>Se genera un <b>potencial de acción</b> que se propaga por la fibra muscular.</li>
<li>El potencial de acción entra por el <b>túbulo T</b>.</li>
<li>El <b>receptor de dihidropiridina</b> cambia de forma y, unido mecánicamente (el muelle), abre el receptor de rianodina tipo 1.</li>
<li>Se libera <b>Ca²⁺</b> del retículo sarcoplásmico.</li>
<li>El Ca²⁺ se une a la <b>troponina</b>; la tropomiosina deja libre el sitio de unión.</li>
<li>Las cabezas de miosina dan el <b>golpe de fuerza</b>.</li>
<li>El filamento de actina <b>se desplaza hacia la línea M</b>.</li>
</ol>'''))

A('''<p><b>Cómo se abre el receptor de rianodina tipo 1, paso a paso</b> (explicado en clase):</p>
<ol>
<li>El potencial de acción (de Na⁺) llega por el túbulo T y la membrana se vuelve positiva por dentro.</li>
<li>El canal de Ca²⁺ tipo L es voltaje-dependiente: su segmento S4 se mueve y el canal <b>cambia de configuración</b>.</li>
<li>Como está <b>unido mecánicamente</b> al receptor de rianodina tipo 1, ese cambio <b>tira de la compuerta</b> del receptor de rianodina tipo 1 y lo abre.</li>
<li>El receptor de rianodina tipo 1 es un canal de Ca²⁺: el Ca²⁺ almacenado en el retículo <b>sale al sarcoplasma</b>.</li>
</ol>
''')
A('''<h3>Unión actina-miosina: el ciclo de los puentes cruzados</h3>
<p>Cuando la tropomiosina deja libre el sitio, la cabeza de miosina (el <b>puente cruzado</b>) entra en un ciclo:</p>
''')
A(figx(F.fig_ciclo(), 'El ciclo de los puentes cruzados.', '''<p><b>Explicación del dibujo de arriba</b> (en cada viñeta, arriba el filamento fino y abajo el grueso con una cabeza):</p>
<ol>
<li><b>En reposo:</b> la cabeza tiene unidos <b>ADP y fosfato (Pi)</b> y no está unida a la actina.</li>
<li>El puente cruzado <b>se une a la actina</b>.</li>
<li>Se <b>libera el Pi</b>: es «como si se disparara un gatillo»; la cabeza cambia de forma.</li>
<li><b>Golpe de fuerza:</b> la cabeza gira sobre el brazo y <b>arrastra el filamento fino</b>: los filamentos se deslizan. Se libera el ADP.</li>
<li>Se une una <b>molécula nueva de ATP</b> a la cabeza, que pierde afinidad por la actina y <b>se separa</b>.</li>
<li>La cabeza (que es una ATPasa) <b>hidroliza el ATP</b> en ADP y Pi, y con esa energía vuelve a su orientación original. Queda como un <b>resorte</b> cargado, que solo puede soltar su energía sobre la actina, en un sitio nuevo más adelante.</li>
</ol>
<p><b>Los dos giros de la miosina</b> (dicho en clase): la <b>cabeza gira sobre el brazo</b>, y eso es lo que arrastra el filamento fino; y el <b>brazo gira sobre la cola</b>, y eso es lo que acerca o separa la cabeza del filamento fino.</p>'''))
A('''<p><b>El rigor mortis</b> (se dijo que puede ser pregunta de examen). Al morir se acaba el ATP. El Ca²⁺ se ha liberado y <b>no se puede recaptar</b>, porque la bomba de Ca²⁺ necesita ATP; así que los sitios de la actina quedan libres y las cabezas se unen. Pero para <b>soltarse</b> la cabeza necesita que se le una un ATP (paso 5), y no lo hay: las cabezas se quedan unidas a la actina y el músculo queda <b>rígido</b>.</p>
<h3>Relajación</h3>
<p><b>La recaptación del calcio permite la relajación.</b> La <b>bomba de Ca²⁺ del retículo</b> (SERCA) mete de nuevo el Ca²⁺ en el retículo sarcoplásmico y su concentración baja. Al bajar, el Ca²⁺ se separa de la troponina C, la troponina deja de tirar de la tropomiosina, y la tropomiosina vuelve a tapar los sitios de unión de la actina.</p>
<h3>Teoría de la contracción mediante filamentos deslizantes</h3>
''')
A(figx(F.fig_deslizantes(), 'El sarcómero relajado y contraído.', '''<p><b>Explicación del dibujo de arriba.</b> Arriba, el sarcómero relajado; abajo, contraído. Los filamentos finos se han deslizado entre los gruesos hacia el centro (se «interdigitan»), y las líneas Z se han acercado. Resultado:</p>
<ul>
<li>la <b>banda I</b> disminuye;</li>
<li>la <b>zona H</b> se hace mucho más pequeña o desaparece, porque los finos han entrado en ella;</li>
<li>la <b>banda A no cambia</b>, porque es la longitud de los filamentos gruesos.</li>
</ul>
<p>Ningún filamento se acorta: solo se deslizan unos sobre otros.</p>'''))

A('''<h3>Metabolismo de la fibra muscular</h3>
<p>En el músculo hay <b>ATP a unos 4 mM</b> y una <b>reserva de fosfato de creatina</b> (fosfocreatina) <b>de 20 mM</b>. La enzima que pasa el fosfato de uno a otro es la <b>creatina quinasa</b>.</p>
''')
A(figx(F.fig_creatina(), 'El fosfato de creatina como reserva.', '''<p><b>Explicación del dibujo de arriba.</b> <b>Arriba, el músculo trabajando:</b> gasta ATP en tres cosas: la bomba Na⁺/K⁺ ATPasa, los puentes cruzados y la bomba de Ca²⁺ del retículo sarcoplásmico. Ese ADP se recarga a ATP con el fosfato del fosfato de creatina, que pasa a creatina (flecha de arriba, hacia la derecha). <b>Abajo, el músculo en reposo:</b> el metabolismo energético produce más ATP del que se gasta, y ese ATP sobrante recarga la creatina en fosfato de creatina (flecha de abajo, hacia la izquierda).</p>'''))
A(figx(F.fig_vias(), 'Vías aerobia y anaerobia de producción de energía.', '''<p><b>Explicación del dibujo de arriba.</b> Arriba, el capilar. <b>Vía aerobia</b> (izquierda): del capilar llegan O₂, ácidos grasos libres y glucosa; la mitocondria los oxida a CO₂ (vuelve a la sangre) y H₂O. Da <b>38 moléculas de ATP por cada una de glucosa</b> (en clase: «treinta y tantos, 36 o 38»). <b>Vía anaerobia</b> (derecha): el glucógeno de la propia fibra da piruvato y lactato (que sale a la sangre) por la glucólisis anaerobia. Da solo <b>2 moléculas de ATP por cada una de glucosa</b>. El ATP de las dos vías pasa por el fosforil creatina (20 mM) y el ATP (4 mM) hasta el trabajo muscular.</p>
<p><b>Comparación</b> (dicho en clase): la vía <b>anaerobia es menos eficiente pero muchísimo más rápida</b>, y necesita una buena reserva de <b>glucógeno</b>. Habrá fibras que usan sobre todo la vía aerobia, con lo que les llega de la sangre, otras que usan sobre todo su glucógeno, y otras intermedias.</p>'''))

# =====================================================================================
A('<h2>4.MECÁNICA DE LA CONTRACCIÓN MUSCULAR</h2>\n')
A('''<h3>La palanca del músculo esquelético</h3>
<p>En una palanca, lo que cuenta es la <b>fuerza por la distancia al punto de giro</b>. El bíceps se inserta muy cerca del codo, y eso es una desventaja:</p>
''')
A(figx(F.fig_palanca(), 'El bíceps sujetando una carga de 7 kg.', f'''<p><b>Explicación del dibujo de arriba.</b> El codo es el punto de giro. El bíceps tira a <b>4 cm</b> del codo y la carga está a <b>28 cm</b>, siete veces más lejos. Para que la palanca esté en equilibrio, la fuerza por su distancia tiene que ser igual a cada lado:</p>
<div class="formula">F · 4 cm = 7 kg · 28 cm &nbsp;→&nbsp; F = 7 kg · {FR('28', '4')} = 7 kg · 7 = 49 kg</div>
<p>Así que el bíceps hace unos <b>50 kg de fuerza</b> para una bola de 7 kg. Lo mismo pasa en las piernas: por eso los músculos y tendones soportan fuerzas mucho mayores de lo que parece desde fuera.</p>'''))
A('''<h3>Componentes de la tensión muscular</h3>
<p><b>Procedimiento experimental.</b> Mediante un dispositivo se puede <b>cambiar la longitud del músculo</b> (fijado por los dos extremos, uno a un transductor de fuerza, un dinamómetro), y medir la fuerza que ejerce <b>en reposo</b> o <b>al ser estimulado</b>. Se pone a una longitud, se mide la tensión, se le da una descarga eléctrica y se mide la tensión que genera; y así a distintas longitudes.</p>
''')
A(figx(F.fig_montaje(), 'El montaje y el modelo mecánico del músculo.', '''<p><b>Explicación de los dos dibujos de arriba.</b> A la izquierda, el montaje: el músculo colgado, conectado al estimulador y al transductor de fuerza, que dibuja la fuerza en el registro. A la derecha, el modelo del músculo:</p>
<ul>
<li>el <b>componente muscular</b> (activo): las cabezas de miosina que deslizan los filamentos y generan fuerza;</li>
<li>un <b>componente elástico en paralelo</b>: las <b>cubiertas conjuntivas</b> (endomisio de cada fibra, perimisio de los fascículos, epimisio del músculo) y, dentro del sarcómero, la <b>titina</b>;</li>
<li>un <b>componente elástico en serie</b>: el <b>tendón</b> (o la aponeurosis) y otros elementos de inserción.</li>
</ul>'''))
A('''<ul>
<li><b>Tensión pasiva:</b> la que se mide <b>sin estimular</b>, al estirar el músculo. Se debe a los <b>elementos elásticos</b> del músculo.</li>
<li><b>Tensión total:</b> la que se obtiene al <b>estimular eléctricamente</b> el músculo: la pasiva, que siempre está, más la que genera el músculo al contraerse.</li>
<li><b>Tensión activa:</b> la que genera el propio músculo. No se puede medir directamente: se obtiene <b>restando de la total la pasiva</b>.</li>
</ul>
''')
A(figx(F.fig_tensiones(), 'Tensión pasiva, total y activa frente a la longitud.', '''<p><b>Explicación de la gráfica de arriba.</b> Eje horizontal: cuánto se ha estirado el músculo (incremento de longitud, en cm). Eje vertical: tensión (en kg).</p>
<ul>
<li><b>Tensión pasiva</b> (azul): es cero hasta unos 2 cm y luego sube, cada vez más deprisa. No es una recta, como sería un muelle perfecto: cuanto más se estira, más cuesta seguir estirando el colágeno y la elastina; si se sigue, se rompe.</li>
<li><b>Tensión total</b> (negro): la medida al estimular. Sube, tiene un máximo y, a longitudes grandes, vuelve a subir por la pasiva.</li>
<li><b>Tensión activa</b> (rojo discontinuo, la resta): tiene un <b>máximo en la longitud de reposo</b> (línea de puntos) y baja si el músculo está más corto o más largo.</li>
</ul>'''))
A('''<p><b>Por qué hay que calentar</b> (dicho en clase). El colágeno de los elementos elásticos cambia sus propiedades con la temperatura. Con el músculo caliente, los elementos elásticos absorben parte de la enorme fuerza que hace el músculo; si está frío, tienen menos elasticidad y, al tirar, en vez de estirarse se rompen antes.</p>
<h3>Relación longitud-tensión</h3>
<p><b>La tensión activa es máxima para una determinada longitud</b>: la de reposo, unos <b>2,2 µm</b> de sarcómero, que es la longitud que el músculo adopta espontáneamente si se suelta de sus inserciones. <b>Razón estructural:</b> depende del mayor o menor número de <b>sitios activos disponibles para la unión actina-miosina</b>, es decir, de cuánto se solapan los filamentos.</p>
''')
A(figx(F.fig_long_tension(), 'Tensión frente a la longitud del sarcómero.', '''<p><b>Explicación de la gráfica de arriba.</b> Eje horizontal: longitud del sarcómero (µm). Eje vertical: tensión máxima. La activa (rojo discontinuo), la pasiva (azul) y la total (negro). A la derecha, cómo están los filamentos en cada punto:</p>
<ul>
<li><b>b, en el rango de trabajo</b> (zona azul, alrededor de 2–2,4 µm): el solape es óptimo, todas las cabezas pueden unirse y la tensión activa es máxima.</li>
<li><b>c y d, más estirado:</b> cada vez menos solape, menos cabezas unidas y menos fuerza; en <b>d</b> ya no se solapan y la tensión activa es cero. A estas longitudes lo que sube es la pasiva.</li>
<li><b>a, más corto:</b> los filamentos finos se entrecruzan y chocan, y también se pierden sitios de unión: la fuerza cae.</li>
</ul>'''))
A(figx(F.fig_long_tension_func(), 'Funcionalidad: el músculo trabaja en un rango corto de longitud.', '''<p><b>Explicación de la gráfica y el dibujo de arriba.</b> A la izquierda, la tensión activa del músculo esquelético frente a su longitud: una campana estrecha, y el músculo trabaja solo en el tramo de arriba (entre las marcas rojas). A la derecha, por qué le basta: <b>con su contracción en un pequeño rango de longitud consigue la movilización de la articulación</b>. Como se inserta cerca del codo, un acortamiento pequeño da un gran arco de movimiento; si se insertara lejos (línea gris), tendría que acortarse mucho más para el mismo giro, y tardaría más.</p>
<p><b>Desventaja y ventaja</b> (dicho en clase): insertarse cerca de la articulación obliga a hacer mucha fuerza (los 49 kg), pero permite moverse muy <b>rápido</b>, que es lo que prioriza el músculo esquelético, porque sirve para mover el cuerpo en el exterior.</p>'''))

A(f'''<h3>Relaciones velocidad-tensión y potencia-tensión</h3>
<ul>
<li><b>Velocidad-tensión:</b> <b>a mayor carga, la velocidad de acortamiento es menor</b>. Con una carga mayor que la fuerza que puede producir, la velocidad es cero; con casi ninguna carga, es máxima.</li>
<li><b>Potencia-tensión:</b> la potencia es el trabajo entre el tiempo, y el trabajo es fuerza por espacio, así que:</li>
</ul>
<div class="formula">P = {FR('W', 't')} = {FR('F · d', 't')} = F · v</div>
<p>La potencia máxima se alcanza para una <b>velocidad y una fuerza de contracción intermedias</b>, en torno al <b>30 % de la fuerza máxima</b>.</p>
''')
A(figx(F.fig_vel_potencia(), 'Velocidad-tensión (izquierda) y potencia-tensión (derecha).', '''<p><b>Explicación de las gráficas de arriba.</b></p>
<ul>
<li><b>Izquierda:</b> eje horizontal, fuerza muscular frente a cargas crecientes; eje vertical, velocidad de acortamiento. En <b>A</b> (sin carga) la velocidad es máxima; en <b>B</b> y <b>C</b>, con más carga, va bajando; en <b>D</b> la carga iguala la fuerza máxima y la velocidad es cero. La curva es una hipérbola.</li>
<li><b>Derecha:</b> la misma curva fuerza-velocidad (gris discontinuo) y la <b>potencia</b> (rojo, eje de la derecha), que es fuerza por velocidad en cada punto. En los extremos es cero: a la izquierda porque la fuerza es cero, a la derecha porque la velocidad es cero. Tiene su máximo en medio, hacia el 30 % de la fuerza máxima: <b>la fuerza máxima no da la potencia máxima</b>.</li>
</ul>
<p><b>El ejemplo de la bicicleta</b> (dicho en clase): en una cuesta, con un piñón pequeño haces mucha fuerza pero la bici va lenta (estás a la derecha de la curva, poca potencia). Si pones un piñón más grande haces menos fuerza, pero el músculo se acorta más deprisa y la bici sube: te has movido hacia el máximo de potencia.</p>'''))

A('''<h3>Tipos de contracciones musculares</h3>
<ul>
<li><b>Contracción isométrica</b> (igual longitud): la tensión es <b>menor que la carga</b>, por lo que el músculo <b>no modifica su longitud</b>. La fuerza sube, llega a un máximo y se relaja.</li>
<li><b>Contracción isotónica</b> (igual tensión): se origina un <b>acortamiento del músculo mientras se desplaza una carga constante</b>.</li>
</ul>
<p>En el montaje de la diapositiva, para la isométrica el músculo está fijo al transductor de fuerza; para la isotónica cuelga de un pivote con un peso, y una plumilla registra cuánto se acorta.</p>
''')
A(figx(F.fig_iso(), 'Relación tensión-tiempo en la contracción isométrica y en la isotónica.', '''<p><b>Explicación de las gráficas de arriba.</b> En cada caso, arriba la fuerza y abajo la longitud, frente al tiempo.</p>
<ul>
<li><b>Isométrica</b> (izquierda, en ms): tras el estímulo la fuerza sube y baja como una campana, y la longitud es una recta: no cambia.</li>
<li><b>Isotónica</b> (derecha, en s): primero la fuerza sube sin que el músculo se acorte (<b>aumento de fuerza isométrico</b>), hasta igualar la carga. Entonces la fuerza se queda <b>constante</b> (igual a la carga) mientras el músculo se acorta y luego se alarga (<b>acortamiento y relajación isotónicos</b>: curva de abajo). Al final, con el músculo ya a su longitud, la fuerza baja (<b>relajación isométrica</b>). La curva de puntos es la fuerza que habría hecho si hubiera sido isométrica.</li>
</ul>
<p><b>Toda contracción isotónica va precedida necesariamente de una isométrica</b>: hasta que la fuerza no supera la carga, no la puede mover. En clase se puso el ejemplo del corazón, que se contrae hasta que su presión supera la de la arteria y entonces se abre la válvula.</p>'''))
A(figx(F.fig_elasticos(), 'Los elementos elásticos en serie durante la contracción.', '''<p><b>Explicación del dibujo de arriba.</b> (1) Músculo en reposo. (2) <b>Isométrica:</b> el músculo no se ha acortado, pero los sarcómeros sí (un poco), generando fuerza, y lo que se estira es el elemento elástico en serie (tendón), así que la longitud total es la misma. (3) <b>Isotónica:</b> los sarcómeros se acortan más y, como los elásticos ya están estirados, ahora todo el músculo se acorta.</p>'''))
A('''<p><b>¿Quién hace la fuerza en una isométrica?</b> (pregunta de clase). Si intentas levantar una mesa que no puedes mover, las cabezas de miosina se han unido a la actina y están tirando, con su energía de resorte, pero no consiguen deslizar el filamento fino. Si haces más fuerza, sale más Ca²⁺ y se enganchan más cabezas, pero tampoco pueden. Generan fuerza sin deslizamiento. Como no hay desplazamiento, el <b>trabajo externo es cero</b> y la <b>potencia es cero</b>, aunque la fuerza sea muy grande.</p>
<h3>Contracción tetánica</h3>
<p><b>A partir de una determinada frecuencia de estimulación, el músculo no puede aumentar la tensión que genera.</b></p>
''')
A(figx(F.fig_tetanos(), 'Sacudidas aisladas, sumación y tétanos.', '''<p><b>Explicación de las gráficas de arriba.</b> Eje vertical, fuerza; eje horizontal, tiempo; cada S es un estímulo.</p>
<ul>
<li><b>Sacudidas aisladas:</b> con estímulos separados, cada uno da una sacudida y el músculo se relaja del todo antes del siguiente.</li>
<li><b>Sumación de dos sacudidas:</b> si el segundo estímulo llega antes de la relajación, la segunda sacudida sale <b>más alta</b>.</li>
<li><b>Tétanos:</b> con estímulos muy seguidos, la fuerza sube hasta una <b>meseta</b> y se queda ahí.</li>
</ul>
<p><b>Por qué se suman</b> (se preguntó en clase): el Ca²⁺ liberado por el primer potencial todavía no se ha recaptado del todo cuando llega otra salida de Ca²⁺. Con más Ca²⁺, se une a más troponinas C, quedan más sitios libres, se unen más cabezas y hay más tensión. <b>Por qué hay un máximo:</b> cuando el Ca²⁺ ha ocupado <b>todas las troponinas C</b>, más Ca²⁺ ya no sirve, porque no quedan subunidades que lo capten.</p>'''))

# =====================================================================================
A('<h2>5.TIPOS DE FIBRAS MUSCULARES Y UNIDAD MOTORA</h2>\n')
A('''<h3>Tipos de fibras musculares</h3>
<table class="tb"><tr><th>Características</th><th>Tipo I</th><th>Tipo IIA</th><th>Tipo IIB (IIX)</th></tr>
<tr><td colspan="4"><b>Contráctiles</b></td></tr>
<tr><td>Velocidad de contracción</td><td>lenta</td><td>rápida</td><td>rápida</td></tr>
<tr><td>Actividad ATPasa de la miosina</td><td>lenta</td><td>rápida</td><td>rápida</td></tr>
<tr><td>Duración de la sacudida</td><td>larga</td><td>corta</td><td>corta</td></tr>
<tr><td>Recaptación de Ca²⁺</td><td>lenta</td><td>rápida</td><td>rápida</td></tr>
<tr><td colspan="4"><b>Metabólicas</b></td></tr>
<tr><td>Capilares</td><td>abundantes</td><td>intermedio</td><td>escasos</td></tr>
<tr><td>Capacidad glucolítica</td><td>baja</td><td>intermedia</td><td>alta</td></tr>
<tr><td>Capacidad oxidativa</td><td>alta</td><td>alta</td><td>baja</td></tr>
<tr><td>Contenido de mioglobina</td><td>alto</td><td>intermedio</td><td>bajo</td></tr>
<tr><td>Contenido de glucógeno</td><td>bajo</td><td>intermedio</td><td>alto</td></tr>
<tr><td>Diámetro de la fibra</td><td>pequeño</td><td>intermedio</td><td>grande</td></tr>
<tr><td>Tamaño de la unidad motora</td><td>pequeño</td><td>intermedio</td><td>grande</td></tr>
<tr><td>Orden de reclutamiento</td><td>primeras</td><td>intermedio</td><td>últimas</td></tr></table>
<p><b>El porqué de cada fila</b> (dicho en clase):</p>
<ul>
<li><b>Tipo I (lentas):</b> su miosina tiene una isoforma con <b>actividad ATPasa lenta</b>, así que el ciclo de los puentes cruzados tarda más y la contracción es lenta. La SERCA también recapta el Ca²⁺ despacio: el Ca²⁺ está más tiempo en el sarcoplasma y la contracción dura más. Metabólicamente: muchos capilares, mucha mioglobina, mucha capacidad oxidativa y <b>muchas mitocondrias</b>; poco glucógeno. Diámetro pequeño y unidad motora pequeña: son las primeras que se contraen.</li>
<li><b>Tipo IIA:</b> isoforma de <b>ATPasa rápida</b> y recaptación rápida: contracción rápida y corta. Metabólicamente intermedias, salvo que mantienen una <b>capacidad oxidativa alta</b> (bastantes mitocondrias).</li>
<li><b>Tipo IIB:</b> igual de rápidas que las IIA, y metabólicamente lo contrario que las I: pocos capilares y poca mioglobina, pero <b>mucho glucógeno</b> y mucha actividad glucolítica. Su <b>diámetro es grande porque tienen más miofibrillas</b>. Son las últimas en contraerse, y su unidad motora es grande. En los libros se llaman IIB, pero en el ser humano casi no hay IIB (son de roedores): lo que hay son <b>IIX</b>, muy parecidas.</li>
</ul>
<p><b>El ejemplo del pollo</b> (dicho en clase): el <b>muslo</b> es oscuro porque tiene fibras <b>tipo I</b> (muchos capilares y mitocondrias): el pollo se pasa el día de pie y andando. La <b>pechuga</b> es blanca, con fibras <b>tipo II</b> (IIB): las gallináceas pesan mucho para sus alas y necesitan mucha fuerza, en poco tiempo, para echar a volar.</p>
''')
A('''<h3>Plasticidad de las fibras musculares</h3>
<p>El tipo de fibra depende de la <b>motoneurona que la inerva</b>, de su patrón de disparo: las de los músculos lentos (rojos) disparan de forma más tónica, con ráfagas largas; las de los rápidos (blancos), con ráfagas cortas y rápidas.</p>
''')
A(figx(F.fig_plasticidad(), 'Experimento de inervación cruzada.', '''<p><b>Explicación del dibujo de arriba.</b> A la izquierda, un músculo rápido (blanco) con su nervio «rápido» (ráfagas cortas y rápidas) y un músculo lento (rojo) con su nervio «lento» (ráfagas largas y lentas). Se cortan los nervios y se intercambian. A la derecha, el resultado: <b>el músculo rápido inervado por el nervio lento se vuelve lento</b>, y el lento inervado por el nervio rápido se vuelve rápido. Es el patrón de la motoneurona el que determina el tipo de fibra.</p>'''))
A('''<p><b>El entrenamiento mejora las fibras más utilizadas</b>, pero <b>no cambia la proporción</b> de tipos de fibra (dicho en clase):</p>
<ul>
<li><b>Entrenamiento de resistencia</b> (un maratón): mejora las <b>tipo I</b>: más capilares, más y mayores mitocondrias, más enzimas oxidativas y más consumo de ácidos grasos y glucosa. Casi no cambia el diámetro de la fibra.</li>
<li><b>Entrenamiento de fuerza</b> (pesas): mejora las <b>tipo II</b>: más miofibrillas en cada fibra, más reservas de glucógeno y más cubiertas de tejido conjuntivo. Eso aumenta el volumen: es la <b>hipertrofia</b>. Pero no da los beneficios generales de la resistencia (ejercicio aerobio, corazón, circulación), así que conviene hacer los dos.</li>
</ul>
<h3>Unidad motora</h3>
<ul>
<li>Es el conjunto de <b>una motoneurona y las fibras musculares a las que inerva</b>.</li>
<li>Habrá <b>tres tipos</b>, al igual que las fibras musculares: todas las fibras de una unidad motora son del mismo tipo.</li>
<li>Su tamaño va a depender en gran parte de la <b>precisión del músculo</b>: los músculos de movimientos finos tienen unidades motoras pequeñas.</li>
</ul>
''')
A(figx(F.fig_unidad_motora(), 'Unidades motoras grande y pequeña.', '''<p><b>Explicación del dibujo de arriba.</b> En el asta ventral de la médula espinal están los cuerpos de las motoneuronas, que reciben órdenes del encéfalo y de la periferia. Cada una envía su axón por el nervio motor a sus fibras. Las propiedades de la diapositiva:</p>'''))
A('''<table class="tb"><tr><th>Propiedad</th><th>Unidad motora grande</th><th>Unidad motora pequeña</th></tr>
<tr><td>Axón</td><td>grande, conducción rápida, relativamente poco excitable</td><td>pequeño, conducción lenta, relativamente excitable</td></tr>
<tr><td>Fibras musculares</td><td>muchas, tipo II (grandes, rápidas, glucolíticas)</td><td>pocas, tipo I (pequeñas, lentas, oxidativas)</td></tr>
<tr><td>Función</td><td>solo se reclutan en contracciones con fuerza</td><td>se reclutan primero, activas con frecuencia</td></tr></table>
<h3>Unidad motora y graduación de la fuerza</h3>
<p>La fuerza de un músculo se gradúa de dos maneras:</p>
<ul>
<li><b>Proporción de fibras musculares activas:</b> el <b>reclutamiento de unidades motoras</b>. Se aumenta el número de unidades motoras activas, reclutándose <b>primero las más pequeñas</b>.</li>
<li><b>Frecuencia de estimulación:</b> la <b>sumación temporal y la tetania</b>. Se aumenta la fuerza que genera cada unidad motora.</li>
</ul>
''')
A(figx(F.fig_tamano(), 'Por qué se reclutan primero las motoneuronas pequeñas.', '''<p><b>Explicación de los dibujos de arriba.</b> Las dos motoneuronas reciben la misma corriente sináptica. La <b>pequeña</b> tiene menos membrana, y por tanto más resistencia de entrada (tema 10): la misma corriente le da un PPSE mayor (V = I · R), que llega al umbral y dispara un potencial de acción. La <b>grande</b>, con menos resistencia de entrada, da un PPSE pequeño que no llega al umbral. Por eso, al ir aumentando la orden, se activan primero las unidades pequeñas y después las grandes.</p>'''))
A('''<h3>Tipos de unidades motoras</h3>
<ul>
<li><b>Lentas</b> (S): con fibras tipo I.</li>
<li><b>Rápidas resistentes a la fatiga</b> (FR): con fibras IIA. Resisten la fatiga porque tienen mucha capacidad oxidativa: sacan ATP del oxígeno de la sangre.</li>
<li><b>Rápidas fatigables</b> (FF): con fibras IIB o IIX. Son grandes, pero se fatigan enseguida, porque dependen de su glucógeno y cuando se agota ya no pueden más. Por eso un salto fuerte sale muy bien la primera vez y, si se repite enseguida, al cuarto ya no sale.</li>
</ul>
''')
A(figx(F.fig_tipos_um(), 'Los tres tipos de unidad motora.', '''<p><b>Explicación de las gráficas de arriba.</b> Cada columna es un tipo de unidad motora; el eje vertical es siempre fuerza (en g) y el horizontal, tiempo.</p>
<ul>
<li><b>A, una sacudida:</b> la lenta da poca fuerza (2 g) y dura mucho; la FR, más (10 g) y más corta; la FF, mucha (50 g) y muy corta.</li>
<li><b>B, tétanos no fusionado:</b> con estímulos repetidos (13, 20 y 25 por segundo) la fuerza sube a una meseta con ondulaciones (cada onda, un estímulo). Las rápidas necesitan más frecuencia para fusionarse, porque cada sacudida dura menos.</li>
<li><b>C, fatiga:</b> estímulos repetidos durante minutos (cada raya, una contracción). La lenta mantiene la fuerza casi una hora; la FR aguanta unos minutos y luego cae; la FF cae en pocos minutos.</li>
</ul>'''))
A(figx(F.fig_walmsley(), 'Tipos de unidades motoras y control de la fuerza de contracción.', '''<p><b>Explicación de la gráfica de arriba.</b> Eje horizontal: porcentaje de motoneuronas del músculo que se reclutan. Eje vertical: porcentaje de la fuerza máxima. Las unidades se reclutan en orden:</p>
<ul>
<li>Las <b>lentas</b> (el primer 25 % de las motoneuronas) dan muy poca fuerza: bastan para <b>estar de pie</b> y andar.</li>
<li>Las <b>rápidas resistentes a la fatiga</b> (del 25 al 50 %) llevan la fuerza hasta un 25 %: <b>andar y correr</b>.</li>
<li>Las <b>rápidas fatigables</b> (del 50 al 100 %) dan el resto, hasta el 100 %: <b>galope y salto</b>.</li>
</ul>
<p>El ejemplo de clase, con un caballo: quieto usa las tipo I; andando o corriendo despacio, además las IIA; y para saltar una valla necesita las IIB. Siempre se añaden, no se sustituyen. En las carreras de obstáculos se deja tiempo entre valla y valla para que se recuperen; si las vallas estuvieran seguidas, a la tercera ya no podría saltar.</p>'''))

# =====================================================================================
A('<h2>6.LO QUE HAY QUE LLEVAR SABIDO</h2>\n')
A('''<ul>
<li>Músculos: esquelético (voluntario, estriado), cardíaco (involuntario, estriado) y visceral (involuntario, liso).</li>
<li>Unión neuromuscular: terminación (ramas, engrosamientos, vesículas), hendidura de 50 nm (colágeno, proteoglicanos, acetilcolinesterasa), pliegues de unión con receptores de ACh. Hace falta Ca²⁺ externo en el momento del estímulo.</li>
<li>Miniaturas de 0,4 mV; con poco Ca²⁺, respuestas múltiplos enteros: liberación cuántica. Potencial de placa: 100–200 vesículas, hacia 0 mV, siempre supraumbral. Acetilcolinesterasa; se recapta la colina.</li>
<li>Epimisio, perimisio, endomisio. Fibra multinucleada; tríada (túbulo T + 2 cisternas); miofibrillas. Banda I (finos, línea Z), banda A (finos y gruesos; zona H con solo gruesos; línea M). Sarcómero: 2,2 µm. Titina y nebulina.</li>
<li>Miosina: 2 cadenas pesadas + 4 ligeras; cola, bisagras, brazo, cabezas. Finos: actina (2 cadenas), tropomiosina (en los surcos), troponina T (tropomiosina), I (inhibe), C (Ca²⁺).</li>
</ul>
<ul>
<li>Acoplamiento: potencial de acción por el túbulo T → receptor de dihidropiridina (canal de Ca²⁺ tipo L, Cav1.1) unido mecánicamente → abre el receptor de rianodina tipo 1 → sale Ca²⁺ → troponina C → la tropomiosina deja libres los sitios. Un potencial de acción, una sacudida.</li>
<li>Ciclo: cabeza con ADP + Pi se une → sale Pi → golpe de fuerza, sale ADP → ATP nuevo la separa → hidrólisis la rearma. Rigor mortis: sin ATP las cabezas no se sueltan. Relajación: la bomba de Ca²⁺ recapta el Ca²⁺.</li>
<li>Filamentos deslizantes: se acortan la banda I y la zona H; la banda A no cambia.</li>
<li>ATP 4 mM; fosfato de creatina 20 mM (creatina quinasa). Aerobio: 38 ATP por glucosa; anaerobio: 2, pero más rápido (glucógeno).</li>
</ul>
<ul>
<li>Palanca del bíceps: 4 cm frente a 28 cm → 49 kg para 7 kg. Desventaja de fuerza, ventaja de rapidez.</li>
<li>Tensión pasiva (elásticos: en paralelo, conjuntivo y titina; en serie, tendón), total (al estimular) y activa (total − pasiva). Calentar: el colágeno frío es menos elástico.</li>
<li>Longitud-tensión: activa máxima en la longitud de reposo (2,2 µm) por el solape (razón estructural).</li>
<li>A mayor carga, menor velocidad. Potencia = F · v, máxima a fuerza y velocidad intermedias (≈ 30 %).</li>
<li>Isométrica: no cambia la longitud; trabajo y potencia cero. Isotónica: carga constante, precedida siempre de una isométrica. Tétanos: el Ca²⁺ se acumula hasta saturar las troponinas C.</li>
</ul>
<ul>
<li>Fibras I (lentas, oxidativas, rojas), IIA (rápidas, oxidativas) y IIB o IIX (rápidas, glucolíticas, blancas, grandes). El tipo lo decide la motoneurona; el entrenamiento mejora, no cambia la proporción.</li>
<li>Unidad motora: una motoneurona y sus fibras; tres tipos (S, FR, FF); tamaño según la precisión. Fuerza: reclutamiento (pequeñas primero) y frecuencia (sumación y tetania).</li>
</ul>
''')

html = head + '<body>\n\n' + ''.join(c) + '\n</body>\n</html>\n'
open(H, 'w').write(html)
print('ok', len(html))
