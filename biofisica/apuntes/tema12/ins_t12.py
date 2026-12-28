"""Mete las figuras 3D (figs_t12.py) en tema12_apuntes.html. Se puede volver a ejecutar: reemplaza lo que metió antes.
Uso: python3 ins_t12.py   (después: fracciones.py + maquetar.py)"""
import re, os
import figs_t12 as F

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tema12_apuntes.html')
s = open(H).read()
s = re.sub(r'<!--3d:(\w+)-->.*?<!--/3d:\1-->', '', s, flags=re.S)

def bloque(nombre, html):
    return f'<!--3d:{nombre}-->{html}<!--/3d:{nombre}-->'

def tras_figura(titulo, html, n=1):
    """Inserta después de la n-ésima figura SVG que sigue al título (h2 o h3)."""
    global s
    i = s.find('>' + titulo + '<')
    assert i > 0, titulo
    j = i
    for _ in range(n):
        a = s.find('<figure>', j)
        while '<svg' not in s[a:s.find('</figure>', a)]:
            a = s.find('<figure>', a + 5)
        j = s.find('</figure>', a) + len('</figure>')
    if s.startswith('</div>', j):
        j += len('</div>')
    s = s[:j] + html + s[j:]

def fig(svg, cap=''):
    return f'<figure>{svg}' + (f'<figcaption>{cap}</figcaption>' if cap else '') + '</figure>'

# ---- limpiezas de redacción
for a, b in [
    ('Experimento mío con el modelo del axón mielínico de 10 µm. Solo cambio la capacidad', 'Simulación con el modelo del axón mielínico de 10 µm. Solo se cambia la capacidad'),
    ('(que en realidad siempre es cero, «aunque lo dibujan así»)', '(que en realidad se toma siempre como cero)'),
    ('<b>Aumenta</b>, y mucho, «porque la distancia es menor».', '<b>Aumenta</b>, y mucho, porque la distancia entre las «placas» del condensador es mucho menor.'),
    ('«salta el potencial de acción de nódulo de Ranvier a nódulo de Ranvier»', 'el potencial de acción salta de nodo de Ranvier a nodo de Ranvier'),
]:
    s = s.replace(a, b)

# ---- 1. cono axónico
tras_figura('Por qué en el cono y no en el soma', bloque('cono', fig(F.fig_cono_3d(),
    'Arriba, una neurona con sus canales de Na⁺ voltaje-dependientes (puntos naranjas): pocos en el soma, muchísimos en el cono axónico. Abajo, el mismo voltaje (−50 mV) en un trozo de membrana de cada sitio.') +
    '''<p><b>Qué se ve en la ampliación.</b> Un mismo voltaje abre la misma <i>proporción</i> de canales en cualquier sitio, porque cada canal de Na⁺ voltaje-dependiente responde solo al voltaje. Pero en el cono hay muchos más canales, así que ese mismo porcentaje son muchos más canales abiertos y entra mucho más Na⁺. La entrada de Na⁺ supera antes a la salida de K⁺: el umbral del cono es más bajo (más cerca del reposo) que el del soma, y por eso el potencial de acción nace ahí.</p>'''))

# ---- 2. circuitos locales
tras_figura('3.CONDUCCIÓN EN FIBRAS AMIELÍNICAS: CIRCUITOS LOCALES', bloque('circ', fig(F.fig_circuitos_3d(),
    'Un axón sin mielina cortado a lo largo, en tres instantes seguidos (t₁, t₂, t₃). Signos rojos y azules: la carga a cada lado de la membrana.') +
    '''<p><b>Paso a paso.</b> En t₁ el potencial de acción está en la zona naranja: los canales de Na⁺ voltaje-dependientes están abiertos, entra Na⁺ y el interior se hace positivo (los signos se invierten). Esas cargas positivas avanzan por dentro hacia la membrana de al lado, que está en reposo, y salen a través de ella (flecha roja). El circuito se cierra por fuera, volviendo hacia la zona activa (línea discontinua). Así la membrana de delante se despolariza hasta el umbral.</p>
<p>En t₂ esa membrana ya ha disparado: el potencial de acción ha avanzado un trozo y la zona de antes ha quedado refractaria. En t₃ ocurre lo mismo un poco más allá. Como el potencial de acción se regenera en cada trozo, la conducción es <b>continua</b>: tiene que recorrer toda la membrana, trozo a trozo, y por eso es lenta.</p>'''))

# ---- 3. mielina
tras_figura('Características estructurales', bloque('miel', fig(F.fig_mielina_3d(),
    'Arriba, una fibra mielínica del sistema nervioso periférico: cada internodo es una célula de Schwann enrollada muchas veces (en la cara cortada se ven las láminas). Entre internodo e internodo, el nodo de Ranvier deja el axón al descubierto. Abajo, un oligodendrocito del sistema nervioso central mielinizando trozos de tres axones a la vez.')))

# ---- 4. conducción saltatoria
tras_figura('Circuitos internodales: conducción saltatoria', bloque('salt', fig(F.fig_saltatoria_3d(),
    'La conducción saltatoria en tres pasos. Los puntos naranjas son los canales de Na⁺ voltaje-dependientes, que solo están en los nodos.') +
    '''<p><b>Por qué «salta».</b> Bajo la mielina no hay canales de Na⁺ voltaje-dependientes, y además la mielina impide que la corriente se escape a través de la membrana (resistencia de membrana enorme) y casi no hay que cargar condensador (capacidad muy pequeña). La corriente que entra en un nodo recorre el internodo por dentro casi sin perderse y llega al nodo siguiente con amplitud suficiente para llevarlo al umbral. El potencial de acción solo se regenera en los nodos: va «saltando» de uno a otro, y por eso es mucho más rápida que la conducción continua.</p>'''))

# ---- 5. diámetro
tras_figura('El diámetro (resistencia axial)', bloque('diam', fig(F.fig_diametro_3d(),
    'El mismo axón con el doble de radio. Por un tubo más ancho caben muchos más iones a la vez: la corriente avanza más fácil por dentro.')))

# ---- 6. desmielinización
s = s.replace('<p><b>2. ¿La capacidad aumenta o disminuye?</b>', '<!--3d:desm-->' + fig(F.fig_desmielinizacion_3d(),
    'Arriba, un internodo sano. Abajo, el mismo internodo después de perder la mielina: la corriente se va escapando por la membrana desnuda y llega muy debilitada al nodo 2.') + '<!--/3d:desm--><p><b>2. ¿La capacidad aumenta o disminuye?</b>', 1)

# =====================================================================
# Formato nuevo: sin diapositivas, todo en 3D, sin voz de clase
import figs_t12b as G

def cambiar_fig_con(texto, svg):
    global s
    k = s.find(texto)
    if k < 0: return
    a = s.rfind('<figure', 0, k); z = s.find('</figure>', k) + len('</figure>')
    c = re.search(r'<figcaption>(.*?)</figcaption>', s[a:z], re.S).group(1)
    s = s[:a] + f'<figure>{svg}<figcaption>{c}</figcaption></figure>' + s[z:]

def quitar_fig_con(texto):
    global s
    k = s.find(texto)
    if k < 0: return
    a = s.rfind('<figure', 0, k); z = s.find('</figure>', k) + len('</figure>')
    s = s[:a] + s[z:]

def poner_despues(ancla, html, marca):
    global s
    if marca in s: return
    i = s.find(ancla); assert i > 0, ancla
    j = s.find('</p>', i) + 4
    s = s[:j] + f'<!--{marca}-->' + html + s[j:]

s = re.sub(r'<figure[^>]*>\s*<img src="img/diap\d\d\.png"[^>]*>\s*(<figcaption>.*?</figcaption>\s*)?</figure>', '', s, flags=re.S)
quitar_fig_con('Las dos células gliales que hacen la mielina.')
cambiar_fig_con('Esquema de la fibra mielínica.', G.fig_nodo3d())
cambiar_fig_con('Izquierda: la mielina separa mucho', G.fig_capacidad3d())
cambiar_fig_con('Por qué surge la mielina en la evolución', G.fig_espacio3d())

rep = [
 ('Enfermedades que citó', 'Enfermedades de la mielina'),
 ('Y la pregunta que dejó abierta: un', 'Queda una pregunta abierta: un'),
 ('«y en un segundo yo me puedo clavar la chincheta dentro del todo»', 'y en un segundo da tiempo a clavarse la chincheta entera'),
 ('«y eso se hace, para ver campo receptivo»', 'y eso se hace para estudiar el campo receptivo'),
 ('«una razón de 1000»', 'una razón de 1000'),
 ('«tiene que llegar muy lejos para que disminuya un 37 %»', 'tiene que llegar muy lejos para disminuir un 37 %'),
 ('«de forma que eso va a hacer también que estas fibras tengan que trabajar mucho menos»', 'así que estas fibras tienen que trabajar mucho menos (la bomba Na⁺/K⁺ ATPasa tiene que devolver muchos menos iones)'),
 ('«que van mucho más lentas y que, por tanto, van a tardar muchísimo más en llegar»', 'que van mucho más lentas y tardan muchísimo más en llegar'),
 ('(Nota mía: el', '(Ojo: el'),
 ('En mi modelo, con internodos', 'En una simulación con el modelo de cable, con internodos'),
]
for a, b in rep:
    s = s.replace(a, b)

poner_despues('se llaman <b>circuitos locales de corriente', '''
<p><b>El circuito, como un circuito eléctrico.</b> Cada trocito de membrana se puede dibujar como en el tema 10: una <b>resistencia de membrana</b> (r<sub>m</sub>, los canales de fuga) en paralelo con un <b>condensador</b> (c<sub>m</sub>, la bicapa), y los trocitos unidos entre sí por dentro por la <b>resistencia axial</b> (r<sub>a</sub>, el citoplasma) y por fuera por el líquido extracelular, que casi no tiene resistencia. En la zona activa (a unos +45 mV) entra Na⁺; esa carga avanza por dentro a través de r<sub>a</sub> hasta el trocito vecino (a unos −40 mV), carga su condensador y sale por su r<sub>m</sub>; por fuera vuelve hacia la zona activa y el circuito se cierra. Cuanto más fácil avanza por dentro (r<sub>a</sub> pequeña) y menos se escapa por el camino (r<sub>m</sub> grande), más lejos llega: es otra forma de decir que λ es grande.</p>''', 'det_circ')
poner_despues('salta de nodo de Ranvier a nodo de Ranvier', '''
<p><b>Desde cero: qué cambia la mielina en el circuito.</b> El circuito es el mismo que en la fibra sin mielina, pero ahora la corriente que entra en un nodo no puede salir por la membrana de al lado: allí hay decenas de vueltas de membrana de la célula glial. Así que sigue por dentro del axón y solo sale al exterior en el siguiente nodo, que es el único sitio de membrana desnuda. Por eso los circuitos se llaman <b>internodales</b>: van de nodo a nodo. En el siguiente nodo, esa corriente lo despolariza hasta el umbral, se abren sus canales de Na⁺ voltaje-dependientes y se genera un potencial de acción nuevo, entero. El nodo anterior queda refractario, así que tampoco aquí vuelve hacia atrás.</p>''', 'det_salt')

open(H, 'w').write(s)
print('ok')

s = s.replace('Esquema de la fibra mielínica. La mielina envuelve', 'El nodo de Ranvier, cortado a lo largo. La mielina envuelve')
s = s.replace('Izquierda: la mielina separa mucho las «placas» del condensador, d aumenta y C baja. Derecha, una analogía: la carga es agua y el voltaje es la altura que alcanza. Con C pequeña',
              'La mielina separa mucho las «placas» del condensador (las dos caras de la membrana): d aumenta y C baja. Es como echar el mismo vaso de agua en un recipiente ancho o en uno estrecho: en el estrecho el nivel sube mucho más. Con C pequeña')
s = s.replace('Los números de las fibras mielínicas salen de la regla de que la velocidad en m/s es unas 6 veces el diámetro en µm; dan el orden de magnitud: en el sitio de un solo axón de calamar caben unas 40 000.',
              'Una fibra mielínica de unos 4 µm ya va a unos 20 m/s (la velocidad en m/s es unas 6 veces el diámetro en µm). En el sitio de un solo axón de calamar caben unas 40 000; en el dibujo están mucho más grandes de lo que son.')
open(H, 'w').write(s)
