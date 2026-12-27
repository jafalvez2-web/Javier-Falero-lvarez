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
    '''<p><b>Cómo leer las viñetas.</b> En cada una se ve el mismo trozo de membrana con un canal de Na⁺ voltaje-dependiente (dorado) y un canal de K⁺ voltaje-dependiente (morado). Lo único que cambia de una a otra es el estado de los canales, y con él la permeabilidad. Por Goldman, el potencial se va hacia el potencial de equilibrio del ion al que la membrana es más permeable en cada momento: hacia E<sub>Na</sub> en las viñetas 2 y 3, hacia E<sub>K</sub> en las 4 y 5.</p>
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

open(H, 'w').write(s)
print('ok')
