"""Mete las figuras 3D (figs_t07.py) en tema07_apuntes.html. Se puede volver a ejecutar.
Uso: python3 ins_t07.py   (después: fracciones.py + maquetar.py)"""
import re, os
import figs_t07 as F

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tema07_apuntes.html')
s = open(H).read()

# --- estructura general de un canal: diapositiva + explicación + dibujo 3D (sustituye al esquema plano)
NUEVO = ('<!--3d:estr--><figure><img src="img/diap06c.png" style="max-width:88mm"></figure>'
 '<p><b>Cómo leer el esquema.</b> Es un canal voltaje-dependiente cortado de arriba abajo, con la bicapa lipídica a los dos lados (fuera a la izquierda, dentro a la derecha). En el centro está el <b>poro</b>, un hueco lleno de agua que atraviesa la proteína. En su entrada exterior están las cargas negativas del <b>filtro de selectividad</b>, que atraen a los cationes y rechazan a los aniones. Los dos cilindros con cargas positivas son el <b>sensor de voltaje</b>: al cambiar el potencial de membrana, esas cargas se desplazan (las flechas dobles) y arrastran a las <b>compuertas</b>, que abren o cierran el poro por un cambio conformacional. Abajo, la <b>proteína de anclaje</b> une el canal al citoesqueleto. La escala indica que todo el canal mide unos pocos nanómetros.</p>'
 '<figure>' + F.fig_estructura_canal() + '<figcaption>El mismo canal en 3D, cortado por la mitad para ver el poro por dentro. Hélices S5 y S6 (doradas) alrededor del poro, hélice S4 con sus cargas positivas a los lados (azules) y, arriba, el filtro con sus cargas negativas, al que llega un Na⁺ todavía hidratado.</figcaption></figure>'
 '<div class="caja"><div class="tit">Esto no lo dijo en clase</div><p>Las cadenas con cargas negativas que salen por fuera, a la izquierda del esquema, son azúcares (glicosilación del canal). La explicación de las hélices S4, S5 y S6 se ve con detalle en el punto 3 del tema.</p></div><!--/3d:estr-->')
s = re.sub(r'<!--3d:estr-->.*?<!--/3d:estr-->', '', s, flags=re.S)
i = s.find('<h3>Estructura general de un canal</h3>')
if '<!--fig:estr-->' not in s:   # primera vez: marca el esquema plano antiguo
    a = s.find('<figure>', i); b = s.find('</figure>', a) + len('</figure>')
    assert a < s.find('</div>', i), 'el esquema no está en su bloque'
    s = s[:a] + '<!--fig:estr-->' + s[b:]
s = s.replace('<!--fig:estr-->', '<!--fig:estr-->' + NUEVO, 1)
s = s.replace(' Aclaración mía.</p>', '</p>').replace(' Aclaración mía.)</p>', ')</p>')
open(H, 'w').write(s)
print('ok')

# =====================================================================
# Resto del tema: cada esquema plano se cambia por [diapositiva + cómo leerla + dibujo 3D],
# justo en el sitio del texto que lo explica.
import figs_t07b as B
sys_path = '/home/user/Javier-Falero-lvarez/biofisica/apuntes'
import sys
sys.path.insert(0, sys_path + '/tema10'); sys.path.insert(0, sys_path + '/tema11')
import figs_t10, figs_t11

s = open(H).read()

def diap(n, ancho=110):
    return f'<figure><img src="img/diap{n:02d}.png" style="max-width:{ancho}mm"></figure>'

def leer(t):
    return f'<p><b>Cómo leer la diapositiva.</b> {t}</p>'

def fig3d(svg, cap):
    return f'<figure>{svg}<figcaption>{cap}</figcaption></figure>'

def cambiar(nombre, marcador, html):
    """Sustituye la <figure> cuyo svg contiene 'marcador' (o el bloque ya puesto antes) por html."""
    global s
    tag = f'<!--3d:{nombre}-->'
    if tag in s:
        s = re.sub(rf'<!--3d:{nombre}-->.*?<!--/3d:{nombre}-->', lambda m: tag + html + f'<!--/3d:{nombre}-->', s, count=1, flags=re.S)
        return
    for m in re.finditer(r'<figure>\s*<svg.*?</figure>', s, re.S):
        if marcador in m.group(0):
            s = s[:m.start()] + tag + html + f'<!--/3d:{nombre}-->' + s[m.end():]
            return
    raise SystemExit('no encuentro ' + marcador)

def detras(nombre, ancla, html):
    """Inserta html justo después de 'ancla' (una vez)."""
    global s
    s = re.sub(rf'<!--3d:{nombre}-->.*?<!--/3d:{nombre}-->', '', s, flags=re.S)
    i = s.find(ancla); assert i > 0, ancla
    i += len(ancla)
    s = s[:i] + f'<!--3d:{nombre}-->{html}<!--/3d:{nombre}-->' + s[i:]

def antes(nombre, ancla, html):
    global s
    s = re.sub(rf'<!--3d:{nombre}-->.*?<!--/3d:{nombre}-->', '', s, flags=re.S)
    i = s.find(ancla); assert i > 0, ancla
    s = s[:i] + f'<!--3d:{nombre}-->{html}<!--/3d:{nombre}-->' + s[i:]

cambiar('canaltr', 'Por qué el canal es tan rápido',
    diap(5, 100) + leer('Arriba, una proteína transportadora: une el ion por un lado, cambia de conformación y lo suelta por el otro, así que cada ion cuesta un ciclo entero (10³–10⁴ iones por segundo). Abajo, un canal: cuando su compuerta se abre queda un poro continuo y los iones pasan seguidos (10⁶–10⁸ iones por segundo).') +
    fig3d(B.fig_canal_transportador(), 'El canal de K⁺ abierto deja pasar los iones en fila por su poro. El transportador alterna entre abierto hacia fuera y abierto hacia dentro: por eso es mil veces más lento.'))

cambiar('hidra', 'capa de agua menor',
    diap(7, 110) + leer('A la izquierda, el ion rodeado de moléculas de agua y el mismo ion dentro del filtro, donde los oxígenos de la proteína sustituyen al agua: eso es la selectividad. A la derecha, la conductancia: registros de un solo canal que salta entre cerrado y abierto a distintos voltajes, y debajo su relación corriente-voltaje, que es una recta.') +
    fig3d(B.fig_hidratacion(), 'Por qué el filtro deja pasar al K⁺ y no al Na⁺: el K⁺ queda justo a la distancia de los oxígenos del filtro, que lo rodean como lo hacía el agua; el Na⁺, más pequeño y con más agua pegada, queda lejos y no le compensa soltarla.'))

cambiar('criterios', 'Qué ion', fig3d(B.fig_tres_criterios(), 'El canal de sodio dependiente de voltaje clasificado de las tres maneras: por su ion, por lo que lo abre y por su familia.'))

cambiar('funcional', 'Mecánico',
    diap(10, 110) + leer('Arriba cada canal cerrado y abajo abierto. De izquierda a derecha: el canal regulado por el potencial de membrana (se mueve el sensor cargado), el regulado por un ligando extracelular, el regulado por un ligando intracelular y el mecanosensible, que se abre cuando se estira la membrana.') +
    fig3d(B.fig_funcional(), 'Qué hace pasar al canal de cerrado a abierto: el voltaje mueve el S4, el ligando se une a su sitio y el estiramiento tira de la proteína desde la membrana.'))

detras('ligandos', '<figure><img src="img/diap12.png" style="max-width:55%"></figure>',
    leer('De izquierda a derecha: el receptor de neurotransmisor (el glutamato se une por fuera y entra Na⁺ y sale K⁺), el canal de K⁺ activado por Ca²⁺ (el Ca²⁺ se une por dentro y sale K⁺) y el canal activado por nucleótidos cíclicos (el AMPc o GMPc se une por dentro y entra Na⁺).') +
    fig3d(B.fig_ligandos(), 'Los tres canales regulados por ligando del tema, cada uno con su ligando en su sitio y los iones que deja pasar.'))

cambiar('oligo', 'TRÍMERO',
    diap(13, 105) + leer('Arriba, las superfamilias de canales. Abajo, cuántas subunidades rodean el poro: tres en el canal epitelial de sodio, cuatro en los canales de voltaje, cinco en el receptor nicotínico y seis en el hemiconexón.') +
    fig3d(B.fig_oligomeros(), 'Las subunidades vistas desde arriba: siempre se colocan en anillo y dejan el poro en el centro.'))

cambiar('dominios', 'Vista desde arriba', fig3d(B.fig_dominios(), 'Una subunidad de un canal de voltaje dentro de la membrana (S1–S6, con el S4 cargado y el bucle P en rojo) y los cuatro bloques vistos desde arriba, con los bucles P formando el filtro.'))

cambiar('otros', 'rectificador de entrada</text>', fig3d(B.fig_otros_vd(), 'Otros canales de la misma familia: los dos primeros tienen seis segmentos con S4 y un sitio para su ligando en el extremo COOH; al rectificador de entrada le falta el S4.'))

cambiar('rectif', 'ENTRA</text>', fig3d(B.fig_rectificador(), 'El canal de K⁺ rectificador de entrada: deja entrar K⁺, pero cuando la célula se despolariza y el K⁺ intenta salir, el Mg²⁺ y las poliaminas del interior taponan el poro.'))

cambiar('poro_k', 'El poro del canal de K',
    diap(20, 115) + leer('A la izquierda, la estructura del canal de K⁺ con sus medidas: un poro de 34 Å con una cavidad acuosa en medio y el filtro arriba. A la derecha, el filtro ampliado: los oxígenos carbonilo de la secuencia TVGYG rodean al K⁺ como lo haría su capa de agua.') +
    fig3d(figs_t10.fig_canal_k(), 'El canal de K⁺ cortado por la mitad (dos de sus cuatro subunidades): el K⁺ llega hidratado a la cavidad y en el filtro cambia su agua por los oxígenos de los carbonilos.'))

antes('desolv', '<figure>', '')  # marcador vacío, se rellena abajo
s = re.sub(r'<!--3d:desolv--><!--/3d:desolv-->', '', s)
for m in re.finditer(r'<figure>\s*<svg.*?</figure>', s, re.S):
    if 'le compensa entrar' in m.group(0):
        s = s[:m.start()] + '<!--3d:desolv-->' + diap(21, 100) + leer('A la izquierda, el K⁺ rodeado por seis moléculas de agua; a la derecha, en el centro del filtro rodeado por los oxígenos de la proteína. La flecha roja es la energía que cuesta quitarle el agua (desolvatación) y la verde la que se recupera al quedar «vestido» por el filtro (resolvatación): para el K⁺ se compensan.') + '<!--/3d:desolv-->' + s[m.start():]
        break

cambiar('deka', 'anillo DEKA</text>',
    diap(22, 110) + leer('Las secuencias de los cuatro bucles P del canal de Na⁺ (dominios I–IV). El aminoácido recuadrado de cada uno forma el filtro: D, E, K y A, dibujados a la derecha alrededor del Na⁺.') +
    diap(23, 110) + leer('Lo mismo en el canal de Ca²⁺: en las cuatro posiciones hay un glutamato (E), cuatro cargas negativas alrededor del Ca²⁺.') +
    fig3d(B.fig_filtros_na_ca(), 'Los cuatro dominios vistos desde arriba, cada uno con el aminoácido que pone en el filtro. Cambiar solo la K y la A por dos E convierte un canal de Na⁺ en uno de Ca²⁺.'))

cambiar('s4', 'una carga positiva cada tres',
    diap(24, 110) + leer('Arriba, los seis segmentos del canal Shaker B y los cuatro dominios del canal de sodio hSkM1. Abajo, las secuencias de sus S4: cada tercera posición hay una arginina (R) o una lisina (K), con carga positiva.') +
    fig3d(B.fig_s4(), 'El S4 como hélice: sus cargas positivas (rojas) forman una espiral. En reposo el interior negativo las atrae hacia dentro; al despolarizar, el interior se hace positivo, el S4 sube y gira, y tira de la compuerta.'))

cambiar('inact', 'tapa con bisagra (IFM)',
    diap(25, 110) + leer('A la izquierda, el canal de Na⁺: el bucle entre los dominios III y IV (recuadro rojo) es la tapa que cierra el poro por dentro. A la derecha, el canal de K⁺: el extremo NH₂ de cada subunidad es una bola con su cadena que entra en el poro.') +
    fig3d(figs_t11.fig_estados_canales(), 'Canal de Na⁺: cerrado, abierto e inactivado por la tapa IFM, que cierra el poro aunque los S4 sigan arriba.') +
    fig3d(B.fig_bola_cadena(), 'Canal de K⁺: inactivación de bola y cadena. Al abrirse, una de las cuatro bolas entra en el poro desde dentro y lo tapona.'))

antes('patch', next(m.group(0) for m in re.finditer(r'<figure>\s*<svg.*?</figure>', s, re.S) if 'Pulso despolarizante' in m.group(0)),
    diap(26, 105) + leer('Arriba, la micropipeta sellada sobre un trozo de membrana con un canal de Na⁺. Debajo, el pulso de voltaje, los registros de un solo canal (cada canal se abre una vez, al principio) y, abajo del todo, la suma de muchos registros, que es la corriente macroscópica: aparece y desaparece aunque el pulso siga.') +
    fig3d(figs_t11.fig_patch_3d(), 'Las configuraciones del patch-clamp: el sello de gigaohmios aísla un trozo de membrana con uno o pocos canales.'))

cambiar('iono', 'IONOTRÓPICO',
    diap(28, 110) + leer('A la izquierda, el receptor ionotrópico: el transmisor se une al propio canal y lo abre. A la derecha, dos metabotrópicos: el receptor activa una proteína G que, directamente o mediante segundos mensajeros, abre o cierra un canal distinto.') +
    fig3d(B.fig_iono_metabo(), 'Ionotrópico: el ligando abre el canal en milisegundos. Metabotrópico: receptor, proteína G y canal son piezas distintas; la respuesta es más lenta pero se amplifica.'))

cambiar('nico', 'Desde arriba: pentámero',
    diap(29, 110) + leer('A la izquierda, una subunidad con sus cuatro segmentos (M1–M4) y el receptor visto de lado y desde arriba, con sus cinco subunidades. A la derecha, el receptor cerrado sin acetilcolina y abierto con dos acetilcolinas unidas, dejando pasar Na⁺.') +
    diap(31, 110) + leer('La selectividad iónica: las cadenas de los M2 de las cinco subunidades forran el poro, y sus anillos de aminoácidos cargados hacen que solo pasen cationes.') +
    fig3d(B.fig_nicotinico(), 'El receptor nicotínico: cinco subunidades (α₂βγδ) en anillo, con la acetilcolina unida a las dos α, y una subunidad con sus cuatro segmentos, de los que el M2 forra el poro.'))

cambiar('m2', 'residuos voluminosos',
    diap(32, 100) + leer('Arriba, el modelo: los M2 cerrados en el centro y abiertos al girar. Abajo, el poro visto desde arriba, cerrado y abierto.') +
    fig3d(B.fig_compuerta_m2(), 'La compuerta del receptor nicotínico: en reposo los M2 juntan en el centro residuos voluminosos que taponan el poro; al unirse la acetilcolina giran, se separan y el poro se abre.'))

for m in re.finditer(r'<figure>\s*<svg.*?</figure>', s, re.S):
    if 'acetilcolinesterasa la rompe' in m.group(0) and '<!--3d:desens-->' not in s:
        s = s[:m.start()] + '<!--3d:desens-->' + diap(33, 100) + leer('Las tres conformaciones del receptor: cerrado sin acetilcolina, abierto con las dos acetilcolinas unidas y desensibilizado, cerrado aunque siga ocupado. A la derecha, el modelo cinético C ⇄ A → D.') + '<!--/3d:desens-->' + s[m.start():]
        break
for m in re.finditer(r'<figure>\s*<svg.*?</figure>', s, re.S):
    if 'Una ráfaga' in m.group(0) and '<!--3d:cinet-->' not in s:
        s = s[:m.start()] + '<!--3d:cinet-->' + diap(34, 100) + leer('Registros de un solo receptor: cada apertura llega en ráfagas, porque con las dos acetilcolinas unidas el canal se abre y se cierra varias veces antes de que se suelte una. Debajo, el esquema R → AR → A₂R → A₂R* que lo explica.') + '<!--/3d:cinet-->' + s[m.start():]
        break

open(H, 'w').write(s)
print('ok resto')
