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
    '''<p><b>Cómo leer la ampliación.</b> Un mismo voltaje abre la misma <i>proporción</i> de canales en cualquier sitio, porque cada canal de Na⁺ voltaje-dependiente responde solo al voltaje. Pero en el cono hay muchos más canales, así que ese mismo porcentaje son muchos más canales abiertos y entra mucho más Na⁺. La entrada de Na⁺ supera antes a la salida de K⁺: el umbral del cono es más bajo (más cerca del reposo) que el del soma, y por eso el potencial de acción nace ahí.</p>'''))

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

open(H, 'w').write(s)
print('ok')
