"""Mete las figuras 3D (figs_t11.py) en tema11_apuntes.html. Se puede volver a ejecutar: reemplaza lo que metió antes.
Uso: python3 ins_t11.py   (después: fracciones.py + maquetar.py)"""
import re, os
import figs_t11 as F

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tema11_apuntes.html')
s = open(H).read()
s = re.sub(r'<!--3d:(\w+)-->.*?<!--/3d:\1-->', '', s, flags=re.S)

def bloque(nombre, html):
    return f'<!--3d:{nombre}-->{html}<!--/3d:{nombre}-->'

def tras_bloque(h3, html):
    """Inserta justo después del primer </figure></div> que sigue al h3."""
    global s
    i = s.find('>' + h3 + '<')
    assert i > 0, h3
    j = s.find('</figure></div>', i)
    k = s.find('<h3', i + 5)
    if j < 0 or (k > 0 and j > k):
        j = s.find('</h3>', i)
        j += len('</h3>')
    else:
        j += len('</figure></div>')
    s = s[:j] + html + s[j:]

def cambiar_figura(h3, svg, cap):
    """Sustituye la primera figura SVG del apartado por otra (con su pie)."""
    global s
    i = s.find('>' + h3 + '<')
    a = s.find('<figure>', i)
    z = s.find('</figure>', a) + len('</figure>')
    s = s[:a] + f'<figure>{svg}<figcaption>{cap}</figcaption></figure>' + s[z:]

def fig(svg, cap=''):
    return f'<figure>{svg}' + (f'<figcaption>{cap}</figcaption>' if cap else '') + '</figure>'

# ---- limpiezas de redacción que quedaban
s = s.replace(' El esquema es mío, a partir de la explicación de clase.', '')
s = s.replace('Las configuraciones de patch clamp y para qué sirve cada una, según la clase. Se empieza siempre por la célula pegada: si succiono, rompo el parche (célula completa); si tiro, me llevo el parche.',
              'Las configuraciones de patch clamp. Se empieza siempre por la célula adherida: si se succiona, se rompe el parche (célula entera); si se tira, se arranca el parche.')
s = s.replace('«El voltage clamp es que somos capaces de tener un voltaje fijo el tiempo que haga falta; el patch clamp es que además tenemos <b>sellada</b> la membrana».',
              'El voltage clamp consigue tener un voltaje fijo el tiempo que haga falta; el patch clamp, además, tiene la membrana <b>sellada</b> a la pipeta.')

# ---- 1. los estados del canal de Na+ y del de K+
tras_bloque('Compuertas de activación e inactivación', bloque('estados', fig(F.fig_estados_canales(),
    'El canal de Na⁺ voltaje-dependiente por dentro, en sus tres estados (dos de sus cuatro dominios, cortado por la mitad). Las hélices azules con bolas rojas son los sensores de voltaje S4; la bola naranja colgada por dentro es la partícula de inactivación, el lazo entre los dominios III y IV con el motivo IFM.') +
    '''<p><b>Cómo se pasa de un estado a otro.</b> En reposo el interior es negativo y atrae hacia dentro a las cargas positivas de los S4: los S4 están abajo y las hélices S6, que forran el poro, se cruzan por debajo y lo cierran (compuerta de activación cerrada). Al despolarizar, el interior deja de ser tan negativo, los S4 se desplazan hacia fuera, tiran de las S6 y el poro se abre: entra Na⁺. Esto pasa en una fracción de milisegundo.</p>
<p>La partícula de inactivación va más lenta. Mientras el canal está abierto, el lazo III–IV encuentra su sitio en la boca interna del poro y lo tapa. Los S4 siguen arriba (la membrana sigue despolarizada), la compuerta de activación sigue abierta, pero no pasa ningún ion: <b>inactivado no es lo mismo que cerrado</b>. Para quitar el tapón hace falta que la membrana se repolarice: los S4 vuelven abajo, se cierra la compuerta de activación y la partícula se suelta. Eso es la <b>desinactivación</b>, y tarda unos milisegundos.</p>''' +
    fig(F.fig_canal_k_vd(), 'El canal de K⁺ voltaje-dependiente. Tiene los mismos sensores S4, pero se abre más despacio que el de Na⁺ y no tiene partícula de inactivación: mientras la membrana esté despolarizada, sigue abierto.')))

# ---- 2. las fases en viñetas
tras_bloque('Bases iónicas: la secuencia completa', bloque('fases', fig(F.fig_fases_vinetas(),
    'Las cinco fases del potencial de acción, cada una con el estado de los dos canales voltaje-dependientes en ese momento (el punto rojo de cada gráfica dice en qué instante estamos).') +
    '''<p><b>Qué se ve en las viñetas.</b> En cada una se ve el mismo trozo de membrana con un canal de Na⁺ voltaje-dependiente (dorado) y un canal de K⁺ voltaje-dependiente (morado). Lo único que cambia de una a otra es el estado de los canales, y con él la permeabilidad. Por Goldman, el potencial se va hacia el potencial de equilibrio del ion al que la membrana es más permeable en cada momento: hacia E<sub>Na</sub> en las viñetas 2 y 3, hacia E<sub>K</sub> en las 4 y 5.</p>
<p>La clave es la <b>diferencia de velocidad</b> entre los dos canales: el de Na⁺ se abre enseguida y se inactiva al poco; el de K⁺ tarda en abrirse y tarda en cerrarse. Por eso primero sube el potencial (gana el Na⁺), luego baja (gana el K⁺) y al final se pasa por debajo del reposo (los canales de K⁺ voltaje-dependientes todavía no se han cerrado).</p>'''))

# ---- 3. voltage clamp en 3D
tras_bloque('Técnica de fijación de voltaje («voltage clamp»)', bloque('vc3d', fig(F.fig_voltage_clamp_3d(),
    'El montaje original en el axón gigante de calamar: dos hilos de plata metidos a lo largo del axón, uno para medir el voltaje y otro para inyectar corriente. Al recorrer todo el axón, el voltaje es el mismo en toda su longitud.')))

# ---- 4. patch clamp en 3D (sustituye al esquema plano)
cambiar_figura('Técnica de «patch clamp» o fijación de sello', F.fig_patch_3d(),
    'Las cuatro configuraciones de patch clamp, en corte. Siempre se empieza por la célula adherida: si se succiona, se rompe el parche (célula entera); si se tira, se arranca el parche (dentro-fuera); y si se tira desde la célula entera, la membrana se vuelve a cerrar con la cara de fuera hacia el baño (fuera-fuera). Es la única técnica que deja ver UNA sola proteína funcionando.')

# ---- 5. umbral en viñetas (sustituye a los «muñecos y flechas» planos)
cambiar_figura('Umbral de activación', F.fig_umbral_vinetas(),
    'El umbral como una carrera entre dos flujos. A −55 mV solo se ha abierto un canal de Na⁺ voltaje-dependiente: entra menos Na⁺ del que sale K⁺ por los canales de fuga y la membrana vuelve al reposo. A −45 mV se han abierto cuatro: entra más Na⁺ del que sale K⁺, la membrana se despolariza más, se abren más canales… y ya no hay vuelta atrás. Esto es pregunta de examen.')

# ---- 6. refractario en viñetas
tras_bloque('Período refractario', bloque('refr', fig(F.fig_refractario_vinetas(),
    'Lo que pasa con los canales de Na⁺ voltaje-dependientes durante el período refractario.') +
    '''<p>Justo después del pico, todos los canales de Na⁺ voltaje-dependientes están inactivados: por mucho que se despolarice, no hay ninguno que se pueda abrir, y no puede haber otro potencial de acción (<b>refractario absoluto</b>). Según la membrana se repolariza, se van desinactivando poco a poco. Cuando ya hay unos cuantos disponibles pero no todos, se puede disparar otro potencial de acción, pero hace falta un estímulo mayor para abrir los suficientes (<b>refractario relativo</b>). Cuando están todos cerrados y listos, el umbral vuelve a ser el normal.</p>'''))

# ---- 7. propagación en 3D
tras_bloque('Propagación sin decremento', bloque('prop', fig(F.fig_propagacion_3d(),
    'Un potencial de acción viajando por un axón, visto en un instante.') +
    '''<p>En la zona donde está el potencial de acción, los canales de Na⁺ voltaje-dependientes están abiertos y entra Na⁺. Esas cargas positivas se mueven por dentro del axón hacia los dos lados (<b>corrientes locales</b>) y despolarizan la membrana de al lado. Por delante, la membrana está en reposo con sus canales listos: llega al umbral, se abren sus canales de Na⁺ y el potencial de acción aparece ahí, otra vez entero. Por detrás también llega la corriente, pero esa zona acaba de disparar y sus canales están inactivados (refractaria): no puede volver hacia atrás. Por eso viaja en un solo sentido y sin perder amplitud.</p>'''))


# =====================================================================
# Formato nuevo: sin diapositivas repetidas, todo en 3D y más explicado desde cero
import figs_t11b as G

def quitar_fig_con(texto):
    """Quita la <figure> cuyo pie contiene 'texto' (si sigue ahí)."""
    global s
    k = s.find(texto)
    if k < 0: return False
    a = s.rfind('<figure', 0, k); z = s.find('</figure>', k) + len('</figure>')
    s = s[:a] + s[z:]
    return True

def cambiar_fig_con(texto, svg, cap=None):
    global s
    k = s.find(texto)
    if k < 0: return
    a = s.rfind('<figure', 0, k); z = s.find('</figure>', k) + len('</figure>')
    c = cap if cap is not None else re.search(r'<figcaption>(.*?)</figcaption>', s[a:z], re.S).group(1)
    s = s[:a] + f'<figure>{svg}<figcaption>{c}</figcaption></figure>' + s[z:]

def poner_despues(ancla, html, marca):
    global s
    if marca in s: return
    i = s.find(ancla); assert i > 0, ancla
    j = s.find('</p>', i) + 4
    s = s[:j] + f'<!--{marca}-->' + html + s[j:]

# diapositivas: la 3 y la 4 pasan a dibujo; las demás ya están dibujadas en 3D
s = re.sub(r'<figure[^>]*>\s*<img src="img/diap03\.png"[^>]*>\s*</figure>', '<figure>' + G.fig_pa_info() + '<figcaption>El potencial de acción es la unidad de información del sistema nervioso y del músculo. Arriba, el camino de la señal en una motoneurona; abajo, cómo es el potencial de acción en cuatro tejidos distintos.</figcaption></figure>', s)
s = re.sub(r'<figure[^>]*>\s*<img src="img/diap04\.png"[^>]*>\s*</figure>', '<figure>' + G.fig_hh1939() + '<figcaption>El primer registro intracelular de un potencial de acción, en el axón gigante de calamar (Hodgkin y Huxley, 1939): el interior pasa de unos −45/−70 mV a unos +40 mV y vuelve.</figcaption></figure>', s)
s = re.sub(r'<figure[^>]*>\s*<img src="img/diap\d\d\.png"[^>]*>\s*</figure>', '', s)

# figuras planas que pasan a 3D
cambiar_fig_con('La idea que se repite en todo el tema, dibujada como una cuerda', G.fig_goldman3d())
cambiar_fig_con('Los tres protagonistas. Los canales de fuga marcan el reposo', G.fig_tres_canales())
cambiar_fig_con('Corriente de compuerta o «gating current»', G.fig_s4_3d())
cambiar_fig_con('Respuesta autorregenerativa: entra Na⁺, se despolariza más', G.fig_retro3d())
if quitar_fig_con('Ojo, que es pregunta de examen: inactivado NO es lo mismo que cerrado'):
    pass
if quitar_fig_con('El truco: el amplificador hace que sus dos patillas estén siempre al mismo voltaje'):
    pass

s = s.replace(' (Curvas mías, cualitativas.)', '').replace('Analogía mía: un termostato', 'Analogía: un termostato')

def tras_h3(h3, html, marca):
    global s
    if marca in s: return
    i = s.find('>' + h3 + '</h3>'); assert i > 0, h3
    j = i + len('>' + h3 + '</h3>')
    s = s[:j] + f'<!--{marca}-->' + html + s[j:]

def caja(t, html, cl='caja'):
    return f'<div class="{cl}"><div class="tit">{t}</div>{html}</div>'

poner_despues('Es la base de todo lo que hace el sistema nervioso', '''
<p><b>Dónde aparece y para qué sirve.</b> Una neurona recibe señales por sus <b>dendritas</b>, las suma en el <b>soma</b> y, si llega al umbral, dispara un potencial de acción en el arranque del axón. Ese potencial de acción viaja por el <b>axón</b> sin hacerse más pequeño hasta la terminal, donde provoca la liberación de neurotransmisor (en el dibujo, sobre un músculo). Por eso se dice que es la <b>unidad de información</b>: es la forma en que el sistema nervioso lleva un mensaje de un sitio a otro, a veces a más de un metro de distancia.</p>
<p><b>Cada tejido tiene el suyo.</b> En las cuatro gráficas de abajo el eje vertical es el voltaje y el horizontal el tiempo. Todas tienen la misma forma básica (sube muy deprisa por encima de 0 mV y vuelve), pero cambia la duración: en el axón gigante de calamar y en el nodo de Ranvier del conejo dura en torno a un milisegundo; en el músculo esquelético de rana, unos pocos milisegundos; y en la aurícula del corazón de cobaya tiene una meseta y dura cientos de milisegundos (la escala de tiempo es 100 veces mayor). Lo que cambia de un tejido a otro son los canales que tiene cada membrana.</p>''', 'det_info')

poner_despues('Con el voltaje quieto podemos ver qué hacen los canales a cada voltaje.', '''
<p><b>Cómo lo consigue el amplificador, paso a paso.</b></p>
<ol><li>Se le dice al amplificador el voltaje que se quiere, por ejemplo «quiero −20 mV». El interior de la célula se pone a −20 mV.</li>
<li>Al estar a −20 mV se abren canales de Na⁺ voltaje-dependientes: entran cargas positivas y el voltaje <b>tendería</b> a subir.</li>
<li>Pero en cuanto el voltaje va a moverse, el amplificador inyecta al instante la corriente que hace falta para que siga en −20 mV. Esa corriente es justo <b>la misma que está pasando por la membrana, pero de signo contrario</b>.</li>
<li>Como se sabe cuánto se inyecta, se sabe cuánto pasa por la membrana: es lo mismo con el signo cambiado. Eso es lo que se registra.</li></ol>
<p>Es como un termostato: si entra frío, la calefacción da exactamente el calor que hace falta para que la temperatura no cambie, y midiendo lo que gasta la calefacción se sabe cuánto frío está entrando. Si el pulso es pequeño (de −70 a −60 mV) no se abre ningún canal voltaje-dependiente y no hay nada que contrarrestar, salvo las corrientes pasivas que se ven más adelante.</p>''', 'det_vc')

poner_despues('además, tiene la membrana <b>sellada</b> a la pipeta.', '''
<p><b>Cómo se descubrió.</b> Neher y Sakmann estaban registrando corrientes en una célula muscular apretando mucho la pipeta contra la membrana, y la pipeta se les pegó. Vieron que así se registraba muchísimo mejor, porque al estar pegada casi no se escapa corriente por los bordes y el ruido baja muchísimo. Lo perfeccionaron con un poco de succión para limpiar la punta: el vidrio tiene una afinidad enorme por la bicapa y forma un <b>sello de gigaohmios</b> (una resistencia altísima entre la pipeta y la membrana). Con el sello, lo que hay dentro de la pipeta se registra muy bien, incluso la corriente de <b>un solo canal</b>.</p>
<p><b>Las cuatro configuraciones</b> (se ven en el dibujo de abajo, de izquierda a derecha):</p>
<ul><li><b>Célula adherida (cell-attached).</b> Es el punto de partida: la pipeta sellada sobre la célula intacta. Se registran los pocos canales que hay en el trozo de membrana que queda debajo de la punta.</li>
<li><b>Célula entera (whole-cell).</b> Desde la célula adherida se succiona y se rompe el parche: la pipeta queda unida a todo el citoplasma y se registra la corriente de <b>toda la membrana</b> de la célula.</li>
<li><b>Dentro-fuera (inside-out).</b> Desde la célula adherida, en vez de succionar, se tira de la pipeta: la membrana se estira, se rompe y queda en la punta un parche con la cara que daba al citoplasma mirando al baño. Sirve para poner por dentro lo que activa al canal: Ca²⁺ si es un canal de K⁺ activado por calcio, AMPc si es un canal que se activa con AMP cíclico (se verá en el corazón), ATP en la célula β del páncreas…, y ver si se abre o se cierra, cuánto tiempo y con qué concentración.</li>
<li><b>Fuera-fuera (outside-out).</b> Desde la célula entera se tira hacia atrás; la membrana se rompe y, con cierta frecuencia, se vuelve a sellar con la cara de fuera mirando al baño. Sirve para estudiar canales regulados por ligandos que se unen por fuera: acetilcolina, GABA, un agonista o un antagonista, registrando un único canal.</li></ul>''', 'det_patch')

poner_despues('<b>desinactivación</b>, y tarda unos milisegundos.', caja('Pregunta de examen: inactivado no es lo mismo que cerrado', '<p>Un canal <b>cerrado</b> está en reposo y se abre si se despolariza. Un canal <b>inactivado</b> tiene la compuerta de activación abierta pero el poro tapado por la partícula IFM: aunque se despolarice, no se abre. Para volver a poder abrirse tiene que pasar antes por cerrado, y para eso la membrana tiene que repolarizarse. De aquí sale el período refractario.</p>'), 'det_inact')

poner_despues('la compuerta sí se mueve y el problema es otro.', '''
<p><b>Qué se ve en el dibujo.</b> A la izquierda, un segmento S4 en la membrana en reposo: el interior negativo atrae sus cargas positivas (las bolas rojas, argininas y lisinas) y lo mantiene abajo. En el centro, al despolarizar, el S4 sube. A la derecha, la gráfica: en el eje horizontal el tiempo y en el vertical la corriente. La corriente de compuerta (morada) es un pico pequeño y muy rápido que aparece <b>antes</b> que la de Na⁺ (roja, discontinua y dibujada mucho más pequeña de lo que es): primero se mueven los sensores y después se abre el poro.</p>''', 'det_gating')

tras_h3('Respuesta autorregenerativa y ley del todo o nada', '''
<p>Cuando la membrana llega al umbral pasa algo que no pasa en ningún otro sitio del tema: la respuesta se alimenta a sí misma. Se despolariza la membrana (1), eso abre canales de Na⁺ voltaje-dependientes (2), entra Na⁺ y la membrana se despolariza todavía más (3), lo que abre más canales… Es un círculo que se refuerza solo (una <b>retroalimentación positiva</b>), y por eso, una vez pasado el umbral, ya no hay forma de pararlo hasta que se han abierto todos los canales y empiezan a inactivarse. De ahí sale la <b>ley del todo o nada</b>: por debajo del umbral no hay potencial de acción; por encima, sale siempre entero y del mismo tamaño, por mucho que se aumente el estímulo.</p>''', 'det_retro')

open(H, 'w').write(s)
print('ok')
