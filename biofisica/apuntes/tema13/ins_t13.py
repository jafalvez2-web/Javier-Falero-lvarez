"""Mete las figuras 3D (figs_t13.py) en tema13_apuntes.html. Se puede volver a ejecutar: reemplaza lo que metió antes.
Uso: python3 ins_t13.py   (después: fracciones.py + maquetar.py)"""
import re, os
import figs_t13 as F

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tema13_apuntes.html')
s = open(H).read()
s = re.sub(r'<!--3d:(\w+)-->.*?<!--/3d:\1-->', '', s, flags=re.S)

def fig(svg, cap=''):
    return f'<figure>{svg}' + (f'<figcaption>{cap}</figcaption>' if cap else '') + '</figure>'

def tras(titulo, ancla, nombre, html):
    """Inserta html justo después de la primera aparición de 'ancla' que sigue al título."""
    global s
    i = s.find('>' + titulo + '<')
    assert i > 0, titulo
    j = s.find(ancla, i)
    assert j > 0, ancla
    j += len(ancla)
    s = s[:j] + f'<!--3d:{nombre}-->{html}<!--/3d:{nombre}-->' + s[j:]

# ---- 1. sinapsis excitadora e inhibidora
tras('Morfología de las aferencias sinápticas', '</table>', 'sinap', fig(F.fig_sinapsis_3d(),
    'Las dos sinapsis por dentro. Arriba, el terminal presináptico con sus vesículas; en medio, la hendidura con el neurotransmisor recién liberado; abajo, la membrana postsináptica con el receptor-canal (un canal activado por ligando) y la respuesta que produce.') +
    '''<p><b>Por qué una despolariza y la otra hiperpolariza.</b> En la sinapsis excitadora, el glutamato abre un receptor-canal permeable a cationes (sobre todo Na⁺). El Na⁺ entra a favor de su gradiente, porque su potencial de equilibrio está muy por encima del reposo, y la membrana se despolariza: es el PPSE. En la sinapsis inhibidora, el GABA o la glicina abren un receptor-canal permeable a Cl⁻. El potencial de equilibrio del Cl⁻ está cerca o algo por debajo del reposo, así que la membrana se queda ahí o se hiperpolariza un poco: es el PPSI. En los dos casos, por Goldman, la membrana se va hacia el potencial de equilibrio del ion al que se ha hecho permeable.</p>''')

# ---- 2. sumaciones
tras('Suma de aferencias sinápticas', 'del tema 10.</p>', 'suma',
    '<p><b>Las sumaciones, paso a paso.</b> En cada viñeta se ve qué sinapsis se activan (círculo discontinuo) y, debajo, el voltaje en el cono axónico, que es donde se decide si hay potencial de acción. Las líneas discontinuas de colores son cada PPSE o PPSI por separado; la línea negra es su suma.</p>' +
    fig(F.fig_sumacion_temporal(),
        'Sumación temporal. Un PPSE solo no llega al umbral. Si la MISMA sinapsis se activa otra vez antes de que el primero se haya apagado, el segundo empieza «subido» encima del primero, y el tercero encima de los dos: se llega al umbral y se dispara.') +
    '''<p>La sumación temporal depende de la <b>constante de tiempo τ</b> (tema 10). Cuanto mayor es τ, más tarda en apagarse cada PPSE y más fácil es que el siguiente le pille todavía subido.</p>''' +
    fig(F.fig_sumacion_espacial(),
        'Sumación espacial. Tres sinapsis DISTINTAS, en tres dendritas, se activan casi a la vez: sus PPSE llegan juntos al cono y se suman hasta el umbral. A la derecha, dos PPSE y un PPSI a la vez: el PPSI resta y la suma se queda por debajo del umbral.') +
    '''<p>La sumación espacial depende de la <b>constante de espacio λ</b>: cuanto mayor es λ, más amplitud conserva cada PPSE al llegar desde su dendrita hasta el cono. La neurona no «cuenta» sinapsis: suma voltajes en el cono, con los PPSE en positivo y los PPSI en negativo.</p>''')

# ---- 3. compartimentos
tras('Compartimentos neuronales de integración', '</ul>', 'comp', fig(F.fig_compartimentos_3d(),
    'Las cuatro zonas de la neurona y lo que hace cada una. Los botones E (excitadores) e I (inhibidores) son terminales de otras neuronas; el PA que nace en la zona de disparo viaja hasta los terminales.'))

# ---- 4. localización
tras('Importancia de la localización de la aferencia sináptica', 'estén sobre todo en el soma.</p>', 'loc', fig(F.fig_localizacion_3d(),
    'La misma sinapsis excitadora en dos sitios. Junto al soma, su PPSE llega al cono casi entero. En la punta de una dendrita, el PPSE se va haciendo más pequeño por el camino (se escapa corriente por la membrana, según λ) y al cono llega muy poco.'))

# =====================================================================
# Formato nuevo: sin diapositivas (todo dibujado), y más explicado desde cero con lo de clase
import figs_t13b as G

def figura(svg, cap):
    return f'<figure>{svg}<figcaption>{cap}</figcaption></figure>'

def cambiar_diap(n, html):
    global s
    s = re.sub(r'<figure[^>]*>\s*<img src="img/diap%02d\.png"[^>]*>.*?</figure>' % n, lambda m: html, s, count=1, flags=re.S)

def rep(a, b):
    global s
    if a in s:
        s = s.replace(a, b)

def despues(ancla, html, marca):
    global s
    if f'<!--{marca}-->' in s: return
    i = s.find(ancla); assert i > 0, ancla
    j = s.find('</p>', i) + 4 if s.find('</p>', i) < s.find('</ul>', i) or s.find('</ul>', i) < 0 else s.find('</ul>', i) + 5
    s = s[:j] + f'<!--{marca}-->' + html + s[j:]

def despues_fig(ancla, html, marca):
    global s
    if f'<!--{marca}-->' in s: return
    i = s.find(ancla); assert i > 0, ancla
    j = s.find('</figure>', i) + 9
    s = s[:j] + f'<!--{marca}-->' + html + s[j:]

def despues_lista(ancla, html, marca):
    global s
    if f'<!--{marca}-->' in s: return
    i = s.find(ancla); assert i > 0, ancla
    j = s.find('</ul>', i) + 5
    s = s[:j] + f'<!--{marca}-->' + html + s[j:]

cambiar_diap(3, figura(G.fig_cajal(), 'Un bloque de corteza cerebral con algunas de sus neuronas piramidales. Cajal dibujó la corteza neurona a neurona y vio que no hay dos iguales: cada una tiene su forma, sus conexiones y sus canales.'))
cambiar_diap(4, figura(G.fig_ppse_ppsi(), 'El experimento. Arriba, el montaje: una interneurona inhibitoria hace sinapsis sobre una motoneurona, y cada una tiene un electrodo para inyectar corriente y otro para registrar. Abajo, lo que se registra en la motoneurona: el PPSE solo dispara un potencial de acción; el PPSI solo la aleja del umbral; los dos a la vez se quedan por debajo del umbral.'))
cambiar_diap(5, '')
cambiar_diap(6, figura(G.fig_reversion('exc'), 'Potencial de reversión de una sinapsis excitadora. Cada fila es un voltaje al que se fija la neurona postsináptica antes de estimular la presináptica. En el centro, la corriente (hacia dentro = hacia abajo). A la derecha, los iones: la flecha naranja es el Na⁺ que entra y la morada el K⁺ que sale; su tamaño indica cuánto. A 0 mV se igualan y no pasa nada.'))
cambiar_diap(7, figura(G.fig_reversion('inh'), 'Potencial de reversión de una sinapsis inhibidora (receptor GABA<sub>A</sub> o de glicina). Coincide con el potencial de equilibrio del Cl⁻, −70 mV. Por encima entra Cl⁻ e hiperpolariza; por debajo sale Cl⁻ y despolariza un poco.'))
cambiar_diap(8, '')
cambiar_diap(9, '')
cambiar_diap(10, '')
cambiar_diap(11, figura(G.fig_reflejo3d(), 'El reflejo rotuliano. El huso muscular del cuádriceps detecta el estiramiento; la fibra sensorial Ia entra en la médula y hace dos cosas a la vez: excita a la motoneurona del extensor y, a través de una interneurona inhibitoria, inhibe a la del flexor.'))
cambiar_diap(12, figura(G.fig_alfagamma3d(), 'Coactivación alfa-gamma. El músculo (rojo) con el huso muscular dentro (amarillo, dibujado mucho más grande de lo que es). A la derecha, la descarga de la fibra Ia: cada raya es un potencial de acción.'))
cambiar_diap(13, figura(G.fig_cubierta(), 'Una neurona de verdad: el soma y las dendritas están cubiertos de terminales de otras neuronas, excitadores e inhibidores. Lo que haga la neurona depende de la suma de todos ellos en cada momento.'))
cambiar_diap(14, figura(G.fig_localizacion_inh(), 'Dos aferencias inhibitorias en sitios distintos y dos electrodos: V<sub>2</sub> en la dendrita y V<sub>1</sub> en el soma. Cada PPSI es grande junto a donde nace y llega pequeño al otro electrodo.'))
cambiar_diap(15, figura(G.fig_nmda3d(), 'Potenciación de una sinapsis con el receptor de glutamato tipo NMDA (verde, con su Mg²⁺) y el receptor de glutamato tipo AMPA (morado). Las bolitas rojas son glutamato; la amarilla, Na⁺; la azul, Ca²⁺.'))
cambiar_diap(16, figura(G.fig_corrientes(), 'La forma de cada corriente ante un pulso de voltaje (dibujo cualitativo). A la izquierda, las que entran (Na⁺ y Ca²⁺) y despolarizan; a la derecha, las de K⁺, que salen y frenan el disparo.'))
cambiar_diap(17, figura(G.fig_patrones(), 'Patrones de disparo de distintas neuronas ante el mismo tipo de estímulo: un pulso de corriente (escalón azul de abajo). Dibujo cualitativo.'))
cambiar_diap(18, figura(G.fig_tonico_fasico(), 'Los dos patrones fundamentales ante una corriente despolarizante mantenida (escalón azul): tónico (sin adaptación o con ella) y fásico.'))

# textos que describían las diapositivas
rep('<p>Arriba (A) está el montaje: una interneurona inhibitoria que hace sinapsis sobre una motoneurona, cada una con su electrodo para inyectar corriente y su electrodo para registrar. Abajo (B) hay tres registros de la motoneurona, todos con el reposo en −65 mV y el umbral en −55 mV:</p>',
    '<p>Se comprueba con un experimento: una interneurona inhibitoria que hace sinapsis sobre una motoneurona, cada una con su electrodo para inyectar corriente y su electrodo para registrar. En la motoneurona se hacen tres registros, todos con el reposo en −65 mV y el umbral en −55 mV:</p>')
rep('La gráfica marca E<sub>EPSP</sub> en 0 mV', 'El potencial de reversión de esta sinapsis excitadora es 0 mV')
rep('<p>En el dibujo de la neurona se ven las sinapsis tipo I en la dendrita, tanto sobre una espina (<i>spine synapse</i>) como directamente sobre el tronco de la dendrita (<i>shaft synapse</i>): son <b>axodendríticas</b>. La tipo II está sobre el soma: es <b>axosomática</b>. A la derecha está cada una ampliada, con la zona activa, las vesículas y la densidad postsináptica.</p>',
    '<p>Dónde está cada una: las sinapsis tipo I están en las dendritas, tanto sobre una espina dendrítica (<i>spine synapse</i>) como directamente sobre el tronco de la dendrita (<i>shaft synapse</i>): son <b>axodendríticas</b>. Las tipo II están sobre el soma: son <b>axosomáticas</b>. Si se amplía cada una se ven la zona activa, las vesículas y la densidad postsináptica: en la tipo I la densidad postsináptica es gruesa (asimétrica) y en la tipo II es fina, igual que la presináptica (simétrica).</p>')
rep('En la columna C se registra el <b>potencial postsináptico</b> y en la D la <b>corriente postsináptica</b>, con voltage clamp.', 'Se puede registrar el <b>potencial postsináptico</b> (en current clamp, midiendo voltaje) o la <b>corriente postsináptica</b> (en voltage clamp, midiendo corriente); en el dibujo de abajo están las dos, una al lado de la otra.')
rep('<p>Las columnas de la derecha dicen qué iones se mueven. El <b>sodio</b> (flechas rojas)', '<p>Las flechas de la derecha dicen qué iones se mueven. El <b>sodio</b> (flechas naranjas)')
rep('<p>La segunda figura lo resume en una neurona con mielina. Arriba, las dendritas y el soma con los potenciales sinápticos (PPSE y PPSI), donde está la <b>integración</b>. La flecha marca el <b>inicio de los potenciales de acción</b> en el segmento inicial. A lo largo del axón mielinizado, con sus nódulos de Ranvier, está la <b>conducción del impulso</b>. Y abajo del todo, la <b>liberación del neurotransmisor</b>.</p>',
    '<p>Dicho como un recorrido: en las dendritas y el soma llegan los potenciales sinápticos (PPSE y PPSI) y se <b>integran</b>; en el segmento inicial <b>nacen los potenciales de acción</b>; a lo largo del axón mielinizado, de nodo de Ranvier a nodo de Ranvier, se <b>conduce el impulso</b>; y en el terminal se <b>libera el neurotransmisor</b>.</p>'
    '<p><b>Ojo, no es tan estricto.</b> En el compartimento somatodendrítico no solo hay canales activados por ligando: también hay canales voltaje-dependientes (son los que se ven en la segunda parte del tema). En el terminal, además de los canales de Ca²⁺ voltaje-dependientes, hay otros. El que sí es «puro» es el axón: prácticamente solo tiene los canales de Na⁺ y de K⁺ voltaje-dependientes del potencial de acción.</p>')
rep('<p>En B está el montaje para comprobarlo.', '<p>Para comprobarlo se hace un montaje con electrodos.')
rep('que es la que se registra arriba (R).</p>', 'que es la que se registra en el dibujo.</p>')
rep('y la fibra Ia descarga a un ritmo constante (las rayitas de arriba).', 'y la fibra Ia descarga a un ritmo constante (las rayitas).')
rep('<p>En la figura (A) el soma y las dendritas están literalmente cubiertos de terminales presinápticos, y se ve el segmento inicial y el axón con su vaina de mielina. La escala es de 0,1 mm. En la foto (B), con fluorescencia, la neurona está en verde y los puntos rojos sobre ella son terminales sinápticos.</p>',
    '<p>Si se mira una neurona de verdad (por ejemplo, con fluorescencia: la neurona en verde y los terminales en rojo), el soma y las dendritas están literalmente <b>cubiertos de terminales presinápticos</b>; el soma entero mide del orden de una décima de milímetro. En una neurona piramidal de la corteza son tantas las aferencias que no está nada claro de antemano si al final va a disparar o no: depende de qué aferencias lleguen en cada momento. En un reflejo, en cambio, siempre que se activa el sensor pasa lo mismo.</p>')
rep('En la figura hay una neurona con dos electrodos de registro:', 'Se ve con una neurona con dos electrodos de registro:')
rep('<p>La figura muestra la forma de cada corriente ante un pulso de voltaje, de −100 a −10 mV.', '<p>Cada corriente tiene su forma cuando se da un pulso de voltaje de −100 a −10 mV.')
rep('En un corte de cerebro se registran distintas neuronas, cada una ante un pulso de corriente (el escalón de arriba):', 'En un corte de cerebro se registran distintas neuronas, cada una ante un pulso de corriente:')
rep('(Ampliación: la diferencia probablemente está en la I<sub>T</sub> de calcio, que solo está disponible si la célula parte de un potencial negativo.)', '')
rep('(la barra azul):</p>', '(el escalón azul):</p>')
rep('En (a) muy deprisa y muy regular, a lo largo de unos 100 ms. En (b) también continuo, pero más espaciado (ojo: la escala ahora es de 50 ms).',
    'Puede ser <b>sin adaptación</b> (la frecuencia es siempre la misma) o <b>con adaptación</b> (sigue disparando, pero la frecuencia va bajando poco a poco).')
rep('En (c) se ven grupos de varios potenciales de acción muy juntos, separados por periodos sin disparo, aunque el estímulo sigue presente.',
    'Se ven grupos de varios potenciales de acción muy juntos, separados por periodos sin disparo, aunque el estímulo sigue presente.')

# explicaciones nuevas, desde cero
despues('Integrar es eso: sumar todo lo que le llega', '<p><b>Por qué se llama integrar.</b> En matemáticas, una integral es una suma (una suma de muchísimos trocitos). Aquí es lo mismo: la neurona «integra» porque suma, en el cono axónico, todos los potenciales que le llegan, los excitadores en positivo y los inhibidores en negativo.</p>', 'n_integral')

despues('Es la misma estrategia que la de bajar el sodio al 10 % en el tema 11.', '''<div class="caja"><div class="tit">Desde cero: cómo se averigua qué ion pasa por una sinapsis</div>
<p>Imagina que en el laboratorio registras una sinapsis desconocida: a −65 mV produce una hiperpolarización. ¿Qué ion es?</p>
<ol><li>Vas cambiando el voltaje de la neurona postsináptica y, a cada voltaje, estimulas la presináptica.</li>
<li>Buscas el voltaje al que la respuesta <b>desaparece</b> y a partir del cual <b>se invierte</b>: es el potencial de reversión.</li>
<li>Lo comparas con los potenciales de equilibrio. Si sale −70 mV, que es E<sub>Cl</sub>, lo más probable es que pase Cl⁻: a −70 mV el Cl⁻ está en equilibrio y no se mueve, así que no hay ni corriente ni cambio de voltaje.</li>
<li>Para confirmarlo cambias las concentraciones (por ejemplo, el Cl⁻ de fuera). Si el potencial de reversión se mueve justo a donde se mueve E<sub>Cl</sub>, es el Cl⁻.</li></ol>
<p>Con un canal que deja pasar dos iones (Na⁺ y K⁺) hay otro truco: si fijas el voltaje justo en E<sub>K</sub>, el K⁺ no se mueve aunque el canal esté abierto, y toda la corriente que ves es de Na⁺. Así se puede saber la permeabilidad al Na⁺ por separado (y, al revés, en E<sub>Na</sub> toda la corriente es de K⁺). Ojo: cambiar el voltaje al que se mide <b>no cambia</b> los potenciales de equilibrio; estos dependen solo de las concentraciones (y algo de la temperatura).</p></div>''', 'n_ion')

despues('La misma aferencia produce excitación en un sitio e inhibición en otro, según el circuito.', '''<p><b>Para qué sirve, con un ejemplo de la vida real.</b> Vas por la calle sin mirar y bajas un escalón que no esperabas: la rodilla se dobla de golpe y el cuádriceps se estira sin que tú se lo hayas ordenado. El huso muscular lo detecta y, sin pasar por la corteza, la médula manda contraer el cuádriceps: la pierna se estira y no te caes. Es un reflejo que no se aprende y que ocurre siempre igual.</p>
<p><b>Qué es el huso muscular.</b> Es un sensor de estiramiento de aproximadamente un centímetro y medio, formado por fibras musculares modificadas metidas en una cápsula, que está <b>dentro</b> del propio músculo (en todos los músculos esqueléticos). Sus fibras se llaman <b>intrafusales</b>; las fibras normales del músculo, las que hacen la fuerza, se llaman <b>extrafusales</b> (están fuera del huso). Del huso sale la fibra sensorial Ia hacia la médula. Para que el músculo no se contraiga demasiado fuerte hay otro sensor, el <b>órgano tendinoso de Golgi</b>, que mide la tensión del tendón y, a partir de cierto punto, inhibe a la motoneurona.</p>''', 'n_reflejo')

despues_lista('No hay excitación de la alfa (<i>no output</i>).', '''<p><b>El ejemplo de la maleta, paso a paso.</b> Cuando decides levantar una maleta, la orden de la corteza va <b>a la vez</b> a la motoneurona alfa (que contrae las fibras de fuerza) y a la motoneurona gamma (que contrae los extremos de las fibras del huso). Eso es la coactivación alfa-gamma: lo normal es que las dos se contraigan en la misma proporción y que el huso siga igual de tenso.</p>
<ul><li><b>Si la maleta pesa más de lo que creías:</b> las fibras de fuerza no consiguen acortarse, pero las del huso sí se contraen por sus extremos (no cargan con el peso). Al tirar de los extremos, se estira la zona central del huso, que es la que tiene el sensor. Aumenta la frecuencia de potenciales de acción de la fibra Ia, que excita a la motoneurona alfa y le añade fuerza a la que ya le llegaba de la corteza.</li>
<li><b>Si pesa menos de lo que creías:</b> las fibras de fuerza se acortan más de lo previsto, y el huso, que solo se contrae lo que le dice la gamma, se queda flojo. Baja la descarga de la Ia y la alfa recibe menos excitación: se hace menos fuerza.</li></ul>
<p>Todo esto pasa antes de que te des cuenta. Luego ya corriges conscientemente la fuerza.</p>
<p><b>Por qué más frecuencia significa más fuerza.</b> En el músculo esquelético, cada potencial de acción que llega produce siempre una contracción de la fibra. Si llegan varios muy seguidos, las contracciones se suman en el tiempo y la fuerza es mayor. Por eso, cuanto más deprisa dispara la motoneurona alfa, más fuerza hace el músculo.</p>''', 'n_maleta')

despues('(A esto se le suele llamar detector de coincidencia, y al refuerzo de la sinapsis, potenciación a largo plazo.)', '''<p><b>Los nombres, desde cero.</b> El glutamato abre tres tipos de receptores ionotrópicos, y se distinguen por los fármacos que los activan además del glutamato: el <b>receptor de glutamato tipo NMDA</b> (lo activa también el N-metil-D-aspartato, de ahí el nombre), el <b>receptor de glutamato tipo AMPA</b> y el <b>receptor de glutamato tipo kainato</b>. En esta sinapsis están los dos primeros:</p>
<ul><li>El receptor tipo AMPA deja pasar Na⁺ y K⁺; se abre siempre que llega glutamato y produce la excitación normal.</li>
<li>El receptor tipo NMDA deja pasar Na⁺, K⁺ y <b>Ca²⁺</b>, pero en reposo tiene el poro tapado por un ion de Mg²⁺. El Mg²⁺ es positivo y el interior negativo lo atrae hacia el poro; cuando la membrana se despolariza, el interior deja de atraerlo tanto y se suelta.</li></ul>
<p>Por eso hace falta mucha actividad: muchos potenciales de acción presinápticos, mucho glutamato y una despolarización mantenida. El Ca²⁺ que entra pone en marcha cascadas enzimáticas que acaban insertando más receptores AMPA. Desde entonces, el mismo glutamato despolariza más: la sinapsis queda <b>potenciada</b>, y el cambio se mantiene en el tiempo. Es uno de los mecanismos que se cree que participan en la memoria.</p>''', 'n_nmda')

despues('Y la I<sub>T</sub> de calcio, si la neurona está hiperpolarizada', '''<div class="caja"><div class="tit">Desde cero: los umbrales de cada canal y qué cambia en el potencial de acción</div>
<p>Cada canal no solo tiene su cinética, también su <b>umbral de activación</b>:</p>
<ul><li>Los canales de Na⁺ voltaje-dependientes del potencial de acción se abren entre −45 y −50 mV.</li>
<li>Los canales de Ca²⁺ tipo L necesitan más: entre −35 y −40 mV. Primero se abren los de Na⁺ y, cuando estos despolarizan, se abren los de tipo L.</li>
<li>Los canales de Ca²⁺ tipo T se abren a voltajes <b>más negativos</b> que los de Na⁺ (hacia −70 mV), pero se inactivan enseguida, igual que los de Na⁺: dejan entrar Ca²⁺ un momento y se cierran.</li>
<li>La corriente I<sub>h</sub> se activa cuando la membrana se repolariza o se hiperpolariza (después de un potencial de acción). Se verá en el corazón, donde es fundamental.</li></ul>
<p><b>Ejemplo: un canal de K⁺ que se inactiva (I<sub>A</sub>).</b> En el tema 11 la posthiperpolarización se debía a que los canales de K⁺ voltaje-dependientes seguían abiertos un rato. Si en el soma, en vez de esos, hay canales de K⁺ que se inactivan rápido, la membrana vuelve antes al reposo y casi no se posthiperpolariza. Se puede generar el siguiente potencial de acción mucho antes, así que la neurona dispara a <b>más frecuencia</b>. Con solo cambiar qué canales de K⁺ expresa, la neurona cambia su forma de disparar.</p></div>''', 'n_umbrales')

despues_fig('Patrones de disparo de distintas neuronas', '''<ul><li><b>Por qué hay ráfagas: el Na⁺ persistente.</b> Si además del canal de Na⁺ del potencial de acción hay un canal de Na⁺ que no se inactiva (I<sub>Nap</sub>), mientras está abierto mantiene una despolarización y, durante ese rato, salen varios potenciales de acción muy seguidos.</li>
<li><b>El tálamo.</b> Todas las aferencias sensoriales pasan por el tálamo antes de llegar a la corteza y hacerse conscientes. Si la neurona parte de −75 mV, sus canales de Ca²⁺ tipo T están disponibles: se abren, producen una onda de despolarización con una ráfaga encima y se inactivan, y ahí se acaba la ráfaga. A −65 mV esos mismos canales ya están inactivados, no hacen nada y la neurona dispara potenciales de acción sueltos que transmiten la información tal cual. Según su potencial de membrana, la información sensorial pasa más o menos fácilmente.</li>
<li><b>Purkinje.</b> Con cada potencial de acción se abren también canales de Ca²⁺ voltaje-dependientes (tipo L) y entra Ca²⁺. Tras muchos potenciales de acción seguidos, el Ca²⁺ junto a la membrana sube tanto que abre los <b>canales de K⁺ activados por calcio</b>; la célula se repolariza y deja de disparar. Al cabo de unos milisegundos el Ca²⁺ baja, esos canales se cierran y vuelve a disparar. Es un freno para que esa frecuencia altísima no sea continua (se verá también en las células β del páncreas).</li>
<li><b>Marcapasos del sistema nervioso.</b> Hay neuronas que disparan siempre, por sí solas: son marcapasos intrínsecos. Lo que cambia es la frecuencia, que sigue un ritmo circadiano (más alta de día que de noche). Como proyectan de forma difusa, mantienen el tono de actividad del cerebro.</li></ul>''', 'n_patrones')

despues_lista('aunque el estímulo sigue presente.', '<p>El patrón fásico se explica igual que en la célula de Purkinje: con cada potencial de acción entra Ca²⁺, se abren los canales de K⁺ activados por calcio y la célula se repolariza; cuando el Ca²⁺ se va, esos canales se cierran, la célula vuelve a despolarizarse y empieza otra ráfaga, y así una y otra vez.</p><p>En resumen, para entender lo que hace una neurona importa lo que le llega, pero también <b>cómo lo codifica</b>, y eso depende de las conductancias que tenga cada una.</p>', 'n_fasico')

open(H, 'w').write(s)
print('ok')

rep('Es la misma figura de antes: una PPSE sola dispara', 'Es lo mismo que en el experimento de antes: un PPSE solo dispara')
rep('Arriba, el registro de la derecha muestra el potencial de acción de la neurona sensorial y, un poco después,', 'En la neurona sensorial se registra su potencial de acción y, un poco después,')
rep('Abajo, el potencial de acción de la interneurona y, después,', 'En la interneurona se registra su potencial de acción y, después,')
rep('El ejemplo es el reflejo rotuliano (A).', 'El ejemplo es el <b>reflejo rotuliano</b>.')
open(H, 'w').write(s)
