"""Genera tema18_apuntes.html (Tema 18: electrofisiología de las células secretoras). Después: fracciones.py y maquetar.py."""
import re
import figs_t18 as F

H = '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema18/tema18_apuntes.html'
MODELO = '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema13/tema13_apuntes.html'

m = open(MODELO).read()
head = m[:m.find('<body')]
head = re.sub(r'<title>.*?</title>', '<title>Tema 18 · Electrofisiología de las células secretoras</title>', head, flags=re.S)
head = re.sub(r'<script.*?</script>', '', head, flags=re.S)

def pq(svg, pc):
    return svg.replace('<svg ', f'<svg style="width:{pc}%;margin:0 auto;display:block" ', 1)

def figx(svg, cap, exp):
    return f'<figure>{svg}<figcaption>{cap}</figcaption><div class="exp" style="text-align:left;margin-top:3mm">{exp}</div></figure>\n'

def FR(a, b):
    return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'

def fig(svg, cap):
    return f'<figure>{svg}<figcaption>{cap}</figcaption></figure>\n'

c = []
A = c.append

A('''<h1>TEMA 18 : ELECTROFISIOLOGÍA DE<br>LAS CÉLULAS SECRETORAS</h1>
<hr class="regla"><div class="portada"><div class="curso">Biofísica · 2.º curso</div><div class="autor">Javier Falero Álvarez<br>Grado en Bioquímica · Universidad de Sevilla</div></div><div class="indice"><div class="tit">Índice</div><ol></ol></div>

<p>En el tema 17 se vio <b>cómo</b> se secreta: la vesícula, el complejo SNARE y la sinaptotagmina que detecta el Ca²⁺. En todos los casos lo que dispara la fusión es una <b>subida del Ca²⁺ en el citosol</b>. Este tema responde a la pregunta siguiente: <b>¿de dónde sale ese Ca²⁺ y qué lo controla?</b> Tiene tres partes:</p>
<ol>
<li><b>Clasificación biofísica</b> de las células secretoras: no excitables y excitables.</li>
<li><b>Secreción en células no excitables:</b> la importancia del Ca²⁺ de los depósitos intracelulares.</li>
<li><b>Acoplamiento excitación-secreción en células excitables:</b> ejemplos representativos y, a fondo, la <b>célula β pancreática</b> (su potencial de membrana, sus canales iónicos, la activación de sus conductancias y su Ca²⁺ intracelular).</li>
</ol>
''')

# =====================================================================================
A('<h2>1.CLASIFICACIÓN BIOFÍSICA Y CÉLULAS NO EXCITABLES</h2>\n')
A('''<h3>Células no excitables y células excitables</h3>
<ul>
<li><b>Células no excitables:</b> no generan potenciales de acción. <b>El Ca²⁺ proviene de los almacenes intracelulares</b> (el retículo endoplásmico), y <b>suele participar, además del Ca²⁺, otro segundo mensajero</b>.</li>
<li><b>Células excitables:</b> generan potenciales de acción, como una neurona. La despolarización abre <b>canales de Ca²⁺ voltaje-dependientes</b> y el Ca²⁺ entra <b>desde fuera</b>. Es el <b>acoplamiento excitación-secreción</b>: la excitación eléctrica se acopla a la secreción.</li>
</ul>
<p><b>La idea de fondo.</b> En las dos células la orden final de secretar es la misma: <b>subir el Ca²⁺ del citosol</b>, porque es lo que detecta la sinaptotagmina (tema 17). Lo que cambia es de dónde sale ese Ca²⁺. Fuera de la célula hay unas 10 000 veces más Ca²⁺ que en el citosol, y dentro del retículo endoplásmico también hay mucho; basta abrir un canal en cualquiera de las dos membranas para que el Ca²⁺ entre al citosol a favor de su gradiente.</p>
<ul>
<li>La célula <b>no excitable</b> abre el canal del <b>retículo</b>, y lo hace con una <b>señal química</b> (un segundo mensajero).</li>
<li>La célula <b>excitable</b> abre el canal de la <b>membrana plasmática</b>, y lo hace con una <b>señal eléctrica</b> (la despolarización).</li>
</ul>
<h3>Secreción en células no excitables</h3>
<p>Es la cascada de la proteína Gq del tema 14, que da los dos segundos mensajeros:</p>
''')
A(figx(pq(F.fig_no_excitable(), 72), 'Secreción en una célula no excitable.', '''<p><b>Explicación del dibujo de arriba.</b> (1) Arriba, una <b>molécula señal (primer mensajero)</b> se une a su <b>receptor acoplado a proteína G</b>. (2) La <b>proteína G</b> (con GTP) activa la <b>fosfolipasa C</b>. (3) La fosfolipasa C rompe el <b>PIP₂</b> de la membrana en <b>DAG</b>, que se queda en la membrana, e <b>IP₃</b> (segundo mensajero soluble). (4) El IP₃ abre el <b>canal de Ca²⁺ regulado por IP₃</b> del <b>retículo endoplásmico</b> y el Ca²⁺ sale al citosol. (5) El Ca²⁺ (segundo mensajero) <b>activa varias proteínas</b> que dan las <b>respuestas celulares</b>: aquí, la fusión de las vesículas.</p>
<p><b>Por qué «otro segundo mensajero además del Ca²⁺».</b> Aquí el Ca²⁺ es un segundo mensajero, pero no llega solo: para liberarlo del retículo hace falta <b>antes</b> el IP₃, que es el segundo mensajero que lleva la orden desde la membrana hasta el retículo. Por eso, en estas células, el potencial de membrana no decide nada: decide el primer mensajero que llega al receptor.</p>
<p>(Ampliación: el DAG activa la proteína quinasa C. Ejemplos de células no excitables: las acinares del páncreas o los mastocitos.)</p>'''))

# =====================================================================================
A('<h2>2.ACOPLAMIENTO EXCITACIÓN-SECRECIÓN: LA CÉLULA β Y SU POTENCIAL DE MEMBRANA</h2>\n')
A('''<h3>Ejemplos representativos</h3>
<ul>
<li>La <b>sinapsis interneuronal</b> y la sinapsis <b>entre neurona y músculo</b> (placa motora): el potencial de acción llega al terminal, abre los canales de Ca²⁺ voltaje-dependientes, entra Ca²⁺ y se libera el neurotransmisor.</li>
<li>También <b>células glandulares endocrinas</b>: las <b>células β del páncreas</b>, las células de la <b>adenohipófisis</b> y las de la <b>médula de las glándulas suprarrenales</b>.</li>
</ul>
<h3>La célula β pancreática</h3>
<ul>
<li>Está en los <b>islotes de Langerhans</b> del páncreas.</li>
<li><b>Secreta insulina en respuesta a la concentración de glucosa en sangre</b>: cuando sube la glucosa, libera insulina y la glucemia baja.</li>
<li>Si falta la insulina (por destrucción de las células β): <b>diabetes tipo I</b>.</li>
</ul>
<p>Lo interesante biofísicamente es que la célula β <b>«mide» la glucosa con su potencial de membrana</b>: traduce una señal metabólica en una señal eléctrica.</p>
''')
A(figx(F.fig_celula_me(), 'Una célula β vista al microscopio electrónico.', '''<p><b>Explicación del dibujo de arriba</b> (redibujado de la foto de la diapositiva). El óvalo grande es el <b>núcleo</b>. Alrededor, el citoplasma está lleno de <b>gránulos de secreción</b>: cada uno tiene un centro oscuro (la insulina empaquetada) rodeado de un halo claro. Son vesículas densas como las del tema 17.</p>'''))

A('''<h3>Modificación del potencial de membrana con la glucosa en plasma</h3>
<p>Lo que dice la diapositiva:</p>
<ul>
<li>Cuando la glucosa <b>supera una concentración umbral, de 5–7 mM</b>, se generan unas <b>ondas de despolarización</b> sobre las que se superponen <b>ráfagas de potenciales de acción</b>.</li>
<li><b>Según aumenta la glucosa</b>, la célula se mantiene <b>más tiempo en la fase activa</b> de disparo.</li>
<li>Las <b>ráfagas de potenciales coinciden con la secreción hormonal</b>.</li>
</ul>
<p>Dicho así no se entiende nada, así que va por partes y desde cero. (De este tema no hay grabación de clase: todo lo que no está en las diapositivas es explicación de los apuntes.)</p>
<p><b>1. La base: qué es el potencial de membrana.</b> Es la diferencia de voltaje entre el interior de la célula y el exterior. En reposo el interior es <b>negativo</b>, unos −60 a −70 mV, porque el K⁺ sale por canales de K⁺ abiertos y cada K⁺ que sale se lleva una carga positiva (tema 10). <b>Despolarizar</b> es hacer el interior menos negativo (subir en la gráfica, por ejemplo de −60 a −40 mV); <b>repolarizar</b> es volver hacia el valor negativo (bajar).</p>
<p><b>2. La base: qué es un potencial de acción.</b> Si la membrana se despolariza hasta un valor llamado <b>umbral</b>, se abren canales voltaje-dependientes y la membrana da un <b>pico</b> rápido hacia arriba y vuelve a bajar en milisegundos: eso es un potencial de acción. En la célula β el umbral está en unos <b>−40 mV</b>, que es donde se abren sus canales de Ca²⁺ tipo L (punto 3 del tema). Cada potencial de acción es una rayita vertical en la gráfica.</p>
<p><b>3. Qué es una «onda de despolarización».</b> Es una subida <b>lenta</b> del potencial de membrana: la membrana sube desde unos −60 mV hasta una especie de <b>meseta</b> alrededor de −40 mV, se queda ahí unos segundos y luego vuelve a bajar. No es un potencial de acción (dura segundos, no milisegundos); es el «suelo» sobre el que van los potenciales de acción. Como la meseta está en el umbral, mientras dura la membrana dispara un potencial de acción detrás de otro: eso es una <b>ráfaga</b> (o brote) de potenciales de acción «superpuesta» a la onda. Cada onda tiene dos partes:</p>
<ul>
<li><b>Fase activa</b> (la meseta): la membrana está despolarizada y dispara la ráfaga.</li>
<li><b>Fase silente</b> (entre una onda y otra): la membrana ha bajado por debajo del umbral y no dispara nada.</li>
</ul>
<p>Así que el potencial de la célula β, con glucosa alta, parece una fila de «almenas»: meseta con picos, valle sin picos, meseta con picos, valle…</p>
''')
A(figx(F.fig_vm_glucosa_num(False), 'Potencial de membrana de una célula β mientras se sube la glucosa.', '''<p><b>Explicación de la gráfica de arriba.</b> Es un registro real de una célula β con un microelectrodo mientras se va subiendo la glucosa del baño. Eje vertical: potencial de membrana, de −60 a −20 mV (hacia arriba, despolarización). Eje horizontal: tiempo (la barra es 1 minuto); la fila de abajo es la continuación de la de arriba. Las marcas rojas indican el momento en que se sube la glucosa. Se lee de izquierda a derecha:</p>
<ol>
<li><b>5,6 mM</b> (por debajo del umbral): la línea está plana, quieta cerca de −60 mV. Hay poco ATP, los canales K-ATP están abiertos y la membrana no llega al umbral: ni ondas ni picos, no se secreta insulina.</li>
<li><b>Se sube a 11,1 mM:</b> la línea empieza a subir (la membrana se despolariza, porque el ATP va cerrando los canales K-ATP) y, al llegar a −40 mV, aparecen las <b>ondas</b>: cada una es un escalón hacia arriba (la meseta, fase activa) con unos pocos picos encima (la ráfaga), seguido de una bajada (fase silente). Se repiten de forma regular, unas 2 por minuto.</li>
<li><b>Se sube a 16,7 mM:</b> las mesetas se hacen <b>más anchas</b> y llevan <b>más picos</b>, y los valles entre ellas se estrechan: la célula pasa más tiempo en fase activa. Se ve en el final de la fila de arriba y el principio de la de abajo.</li>
<li><b>Se sube a 22,2 mM y luego a 27,6 mM</b> (por encima de unos 20 mM): desaparecen los valles. La línea se queda arriba y los picos van uno tras otro sin parar: <b>disparo continuo</b>. El canal K-Ca ya no consigue cortar las ráfagas.</li>
</ol>
<p>En resumen, la gráfica enseña que la célula β «cuenta» la glucosa con el <b>tiempo que pasa disparando</b>: nada con 5,6 mM, ráfagas cortas con 11,1, largas con 16,7 y continuo por encima de 20 mM.</p>'''))
A('''<p><b>4. Por qué se producen las ondas</b> (se explica despacio en los puntos 3 y 4 del tema; aquí, la idea):</p>
<ol>
<li><b>La subida de la onda: la glucosa cierra canales de K⁺.</b> La glucosa entra en la célula β y se metaboliza, y sube el <b>ATP</b>. El ATP <b>cierra el canal de K⁺ regulado por ATP</b> (K-ATP). Sale menos K⁺, se pierden menos cargas positivas y el interior se vuelve menos negativo: la membrana <b>se despolariza</b> hasta el umbral, −40 mV.</li>
<li><b>Los picos: se abren los canales de Ca²⁺ tipo L.</b> A −40 mV se abren y <b>entra Ca²⁺</b>: cada entrada es un potencial de acción. Cada pico lo baja el <b>canal de K⁺ voltaje-dependiente</b> (rectificador tardío). Como la membrana sigue en la meseta, al acabar un pico arranca otro: ráfaga.</li>
<li><b>La bajada de la onda: el Ca²⁺ acumulado abre canales de K⁺ activados por Ca²⁺.</b> Con cada pico entra un poco de Ca²⁺ y el Ca²⁺ del citosol se va acumulando. Cuando hay bastante, abre el <b>canal de K⁺ activado por Ca²⁺</b> (K-Ca): sale K⁺, la membrana baja por debajo de −40 mV y se acaba la ráfaga. Empieza la fase silente.</li>
<li><b>Vuelta a empezar.</b> En la fase silente no entra Ca²⁺ y la célula lo va sacando: el Ca²⁺ baja, los canales K-Ca se cierran y, como el K-ATP sigue cerrado (la glucosa sigue alta), la membrana vuelve a subir al umbral: nueva onda.</li>
</ol>
<p>Es decir: la onda sube porque el <b>ATP</b> cierra los canales K-ATP, y baja porque el <b>Ca²⁺</b> abre los canales K-Ca. El Ca²⁺ hace de cronómetro.</p>
<p><b>5. Por qué hay un umbral de glucosa (5–7 mM).</b> Con poca glucosa se fabrica poco ATP y quedan muchos canales K-ATP abiertos: la membrana se queda negativa, lejos de −40 mV, y no hay ni ondas ni potenciales. Solo a partir de unos 5–7 mM se cierran suficientes canales K-ATP para llevar la membrana hasta el umbral. Esos 5–7 mM es, más o menos, la glucemia normal en ayunas: por encima, la célula β empieza a trabajar.</p>
<p><b>6. Por qué más glucosa significa más tiempo en fase activa.</b> Con más glucosa hay más ATP y más canales K-ATP cerrados, así que la membrana «empuja» más hacia arriba. Al canal K-Ca le cuesta más bajarla: necesita más Ca²⁺ acumulado, es decir, más picos y más tiempo. Resultado: las mesetas duran más y los valles menos (esto es razonamiento de los apuntes, no está en la diapositiva). Con glucosa muy alta (más de unos 20 mM) el canal K-Ca queda inhibido, nada corta la ráfaga y el disparo se hace <b>continuo</b>.</p>
<p><b>7. Por qué las ráfagas coinciden con la secreción.</b> Cada pico es una <b>entrada de Ca²⁺</b> por los canales de Ca²⁺ tipo L, y el Ca²⁺ es la señal que funde los gránulos de insulina con la membrana (sinaptotagmina, tema 17). Durante la fase activa entra Ca²⁺ y sale insulina; en la fase silente, no. Por eso: más glucosa → fases activas más largas → más tiempo entrando Ca²⁺ → <b>más insulina</b>.</p>
''')

# =====================================================================================
A('<h2>3.LOS CANALES IÓNICOS DE LA CÉLULA β</h2>\n')
A('''<h3>El canal de K⁺ regulado por ATP</h3>
<p>Es el protagonista: el canal de K⁺ regulado por ATP (K-ATP) <b>se cierra cuando aumenta la concentración intracelular de ATP, originando una despolarización</b>.</p>
<p><b>Por qué despolariza al cerrarse.</b> Es lo más importante del tema, así que va paso a paso (es el razonamiento del tema 10):</p>
<ol>
<li>Dentro de la célula hay mucho K⁺ y fuera poco. Si hay canales de K⁺ abiertos, el K⁺ <b>sale</b> a favor de su gradiente.</li>
<li>Cada K⁺ que sale se lleva una <b>carga positiva</b>: el interior se queda con cargas negativas de sobra y se vuelve <b>negativo</b>. El K⁺ deja de salir cuando ese interior negativo lo frena: es su potencial de equilibrio, unos −90 mV.</li>
<li>Con <b>glucosa baja</b>, los canales K-ATP están abiertos: el K⁺ es el ion que más pasa y arrastra el potencial hacia su equilibrio. La membrana queda <b>hiperpolarizada</b>, a unos −70 mV (no llega a −90 porque siempre se cuela algo de Na⁺, que empuja hacia valores positivos).</li>
<li>Con <b>glucosa alta</b>, el ATP <b>cierra</b> los canales K-ATP. Sale mucho menos K⁺, así que se pierden menos cargas positivas, mientras que la pequeña entrada de cargas positivas sigue igual. El interior se vuelve <b>menos negativo</b>: la membrana <b>se despolariza</b>.</li>
</ol>
<p><b>Cómo «mide» la glucosa la célula β.</b> Cuanta más glucosa entra, más metaboliza la célula y <b>más ATP</b> fabrica (y menos ADP le queda). Cuanto más ATP, <b>más canales K-ATP</b> hay cerrados a la vez, así que la despolarización es mayor. Así el canal K-ATP traduce el nivel de glucosa (una señal metabólica) a un voltaje (una señal eléctrica). Es un sensor de glucosa.</p>
''')
A(figx(F.fig_katp_diapo(), 'Registros de un solo canal de K⁺ regulado por ATP (K-ATP).', '''<p><b>Explicación de las gráficas de arriba.</b> Primero, cómo se lee un registro así. Con el patch clamp se aísla un trocito de membrana tan pequeño que solo contiene <b>un canal</b> (o muy pocos), y se mide la corriente que pasa por él frente al tiempo. Un canal solo tiene dos estados, así que la traza solo tiene dos niveles:</p>
<ul>
<li><b>Canal cerrado:</b> no pasan iones y la corriente es cero. Es la línea de base, la recta.</li>
<li><b>Canal abierto:</b> pasan iones y aparece una corriente de unos pocos picoamperios. En estas gráficas cada apertura es un <b>salto hacia abajo</b>, que dura lo que el canal esté abierto.</li>
</ul>
<p>Así, una traza muy «llena» de saltos significa que el canal está <b>mucho tiempo abierto</b>; una traza casi recta, que está <b>casi siempre cerrado</b>. La barra vertical es la amplitud (5 pA o 4 pA) y la horizontal, 2 s.</p>
<ul>
<li><b>D, parche aislado</b> (configuración <i>inside-out</i> del tema 11: el trozo de membrana se arranca de la célula, y su cara interna, la que daba al citoplasma, queda mirando al baño; así se le puede echar ATP directamente por dentro): el canal se abre y se cierra sin parar; cuando se añaden <b>3 mM de ATP</b> por la cara interna, las aperturas desaparecen: el ATP cierra el canal.</li>
<li><b>E:</b> lo contrario. Con 3 mM de ATP el canal está cerrado; al quitar el ATP empieza a abrirse. El efecto es reversible.</li>
<li><b>A, B y C</b> (segunda diapositiva): ahora en la célula intacta, con 0, 2 y 5 mM de glucosa. Las letras «c» y «a» marcan el nivel de canal cerrado y abierto. Con 0 mM el canal se abre mucho; con 2 mM, poco; con 5 mM, casi nada. La célula metaboliza la glucosa, fabrica ATP y el ATP cierra los canales.</li>
</ul>'''))
A('''<p>(Ampliación: el canal K-ATP está formado por Kir6.2, que hace el poro, y SUR1, el receptor de sulfonilureas. Las sulfonilureas, fármacos para la diabetes tipo II, cierran el canal y hacen que la célula β libere insulina.)</p>
<p><b>Además hay otros dos tipos de canales de K⁺:</b></p>
<ul>
<li><b>Canales de K⁺ activados por Ca²⁺</b> (K-Ca): participan en la <b>repolarización tras los brotes</b> de potenciales de acción; son los que terminan cada ráfaga.</li>
<li><b>Canales de K⁺ voltaje-dependientes</b>: como en el axón (tema 11), participan en la <b>repolarización de cada potencial de acción</b>. Son del tipo rectificador tardío (<i>delayed rectifier</i>).</li>
</ul>
<p><b>No los confundas: cada uno actúa a una escala de tiempo distinta.</b> El canal de K⁺ voltaje-dependiente se abre con la despolarización de <b>cada</b> potencial de acción y lo baja en milisegundos; es el que hace que cada pico sea un pico. El canal K-Ca se abre cuando se ha <b>acumulado Ca²⁺</b> tras muchos potenciales, así que tarda segundos; es el que acaba la <b>ráfaga entera</b>. Los dos sacan K⁺ y por eso los dos repolarizan, pero uno corta cada potencial y el otro corta la ráfaga.</p>
<h3>Los canales de Ca²⁺ tipo L en el patrón de disparo</h3>
<ul>
<li><b>Se activan a −40 mV.</b></li>
<li>Son los <b>responsables de la despolarización de los potenciales de acción</b>: en la célula β la subida de cada potencial la hace el Ca²⁺, no el Na⁺ como en el axón. El Ca²⁺ es positivo y entra, así que despolariza igual que lo hacía el Na⁺.</li>
<li>Esto tiene una consecuencia clave: <b>cada potencial de acción es a la vez una entrada de Ca²⁺</b>. La señal eléctrica y la señal que dispara la secreción son la misma cosa, y por eso las ráfagas coinciden con la secreción de insulina.</li>
<li><b>Son bloqueados por las dihidropiridinas</b>, como la nifedipina.</li>
</ul>
''')
A(figx(F.fig_nifedipino_diapo(), 'Célula β al subir la glucosa, sin y con nifedipina.', '''<p><b>Explicación de las gráficas de arriba.</b> Eje vertical: potencial de membrana (la línea de puntos es −60 mV; hacia arriba, despolarización). Eje horizontal: tiempo, de 0 a 5 minutos. En los dos casos se sube la glucosa al principio.</p>
<ul>
<li><b>Control (arriba):</b> durante el primer minuto y medio la línea sube despacio: es la onda de despolarización, causada por el cierre de los canales K-ATP a medida que sube el ATP. Al llegar al umbral (unos −40 mV) se abren los canales de Ca²⁺ tipo L y aparecen los picos: primero una ráfaga larga y luego ráfagas periódicas, con sus fases silentes, como en la gráfica de la glucosa.</li>
<li><b>Nifedipina (abajo):</b> la línea sube igual de despacio, porque la nifedipina no toca los canales K-ATP y estos se siguen cerrando. Pero <b>no aparece ni un pico</b>: la membrana llega a la zona del umbral y no pasa nada, porque los canales que deberían abrirse ahí, los de Ca²⁺ tipo L, están bloqueados. La línea se queda como una rampa lisa.</li>
</ul>
<p><b>Qué demuestra.</b> Separa las dos cosas que se veían juntas en la onda: la <b>subida lenta</b> la hacen los canales K-ATP (sigue con nifedipina) y los <b>picos</b> los hacen los canales de Ca²⁺ tipo L (desaparecen con nifedipina). Y como sin picos no entra Ca²⁺, con nifedipina la célula β no secreta insulina aunque haya mucha glucosa.</p>'''))

A('''<h3>Acoplamiento eléctrico entre células β</h3>
<p>Las células β de un islote están unidas por <b>sinapsis eléctricas</b> (uniones gap, tema 15): poros que comunican el citoplasma de una célula con el de la vecina, por los que pasan iones y, por tanto, corriente.</p>
<p><b>Por qué las sincroniza.</b> Si una célula empieza una ráfaga y se despolariza, parte de su corriente pasa a las vecinas y las despolariza también; si se repolariza, tira de ellas hacia abajo. Al final todas van al mismo paso. De esta manera <b>el islote puede responder como un todo</b> ante el aumento de glucosa extracelular, como si fuera una sola célula grande.</p>
<p><b>Por qué la secreción es pulsátil.</b> Como todas las células disparan a la vez, todas secretan a la vez, y como todas paran a la vez (fase silente), todas dejan de secretar a la vez. La insulina no sale de forma continua sino <b>a pulsos</b>, uno por ráfaga. Si cada célula fuera a su aire, unas secretarían mientras otras paran y la salida sería continua.</p>
''')
A(figx(F.fig_islote_dos(), 'Registro simultáneo de dos células β del mismo islote.', '''<p><b>Explicación del dibujo y las gráficas de arriba.</b> A la izquierda, el islote con dos microelectrodos clavados en dos células separadas unos 20 µm. A la derecha, el potencial de membrana de cada una (eje vertical, de −35 a −15 mV; eje horizontal, tiempo, la barra es 30 s). Cada registro es una fila de ondas con su ráfaga de picos encima, como en la gráfica de la glucosa. Lo importante es comparar las dos filas en vertical: cada onda de la célula 1 <b>empieza y acaba exactamente a la vez</b> que la de la célula 2, aunque estén a 20 µm y tengan otras células en medio. Si cada célula fuera independiente, sus ondas irían desfasadas (una en meseta mientras la otra en valle). Van a la vez porque la corriente pasa de una a otra por las uniones gap: todo el islote sube y baja como una sola célula.</p>'''))

# =====================================================================================
A('<h2>4.LA SECUENCIA COMPLETA Y EL CALCIO INTRACELULAR</h2>\n')
A('''<h3>Activación de las conductancias en la célula β</h3>
<ol>
<li><b>Aumento extracelular de glucosa</b> → <b>aumento intracelular de glucosa</b> (la célula la metaboliza y sube el ATP).</li>
<li><b>Cierre de los canales K-ATP</b> → <b>despolarización</b>.</li>
<li><b>Activación de potenciales de acción de Ca²⁺</b> por los canales de Ca²⁺ tipo L.</li>
<li><b>Repolarización de cada potencial</b> mediante los canales de K⁺ rectificadores tardíos (<i>K delayed rectifier</i>).</li>
<li><b>Aumento del Ca²⁺ intracelular</b> (entra con cada potencial) → <b>activación de los canales K-Ca</b>.</li>
<li><b>Repolarización parcial</b>: se acaba la ráfaga… y el ciclo se repite. <b>Si la glucosa es superior a 20 mM, se inhibe el canal K-Ca y el disparo se hace continuo.</b></li>
</ol>
<p><b>Por qué se forman ráfagas y no un disparo continuo.</b> Es un ciclo que se reinicia solo, y la clave es que el Ca²⁺ hace de <b>cronómetro</b>:</p>
<ol>
<li><b>Fase activa:</b> la membrana está despolarizada y dispara. Con cada potencial entra un poco de Ca²⁺, y el Ca²⁺ del citosol va subiendo poco a poco.</li>
<li>Cuando el Ca²⁺ ha subido bastante, abre suficientes canales K-Ca. Sale K⁺, la membrana baja por debajo de −40 mV y los canales de Ca²⁺ tipo L dejan de abrirse: <b>se acaba la ráfaga</b>.</li>
<li><b>Fase silente:</b> sin potenciales no entra Ca²⁺, y las bombas lo van sacando del citosol: el Ca²⁺ baja poco a poco.</li>
<li>Al bajar el Ca²⁺, los canales K-Ca se cierran. Como los canales K-ATP siguen cerrados (la glucosa sigue alta), la membrana vuelve a despolarizarse hasta −40 mV y <b>empieza otra ráfaga</b>.</li>
</ol>
<p><b>Por qué más glucosa alarga la fase activa</b> (razonamiento de los apuntes, no de la diapositiva): con más glucosa hay más ATP y más canales K-ATP cerrados, así que la membrana está más despolarizada y hace falta más Ca²⁺ (y más tiempo) para que los K-Ca consigan bajarla. Por encima de 20 mM los K-Ca ya no actúan, nada corta la ráfaga y el disparo es continuo.</p>
''')
A(figx(pq(F.fig_vm_glucosa_num(True), 80), 'La secuencia sobre la gráfica de la glucosa.', '''<p><b>Explicación de la gráfica de arriba.</b> La diapositiva repite la gráfica de la glucosa del punto 2 (potencial de membrana frente al tiempo); aquí, con la secuencia señalada:</p>
<ul>
<li><b>1:</b> al subir la glucosa a 11,1 mM, sube el ATP, se cierran los canales K-ATP y la membrana se despolariza despacio.</li>
<li><b>2:</b> al llegar a unos −40 mV se abren los canales de Ca²⁺ tipo L: cada pico hacia arriba es un potencial de acción de Ca²⁺, y su bajada la hacen los canales de K⁺ rectificadores tardíos.</li>
<li><b>3:</b> el Ca²⁺ acumulado abre los canales K-Ca: repolarización parcial, fin de la ráfaga y fase silente; el Ca²⁺ baja, los K-Ca se cierran y llega otra ráfaga.</li>
<li><b>4:</b> por encima de 20 mM el canal K-Ca está inhibido: nada corta las ráfagas y el disparo es continuo.</li>
</ul>'''))
A('''<h3>Modificación del Ca²⁺ intracelular en la célula β</h3>
<p>Coincidiendo con los brotes de potenciales de acción, la concentración de Ca²⁺ cambia <b>en todo el islote</b>. Ese cambio:</p>
<ul>
<li>tiene una <b>forma cuadrada</b>;</li>
<li><b>aumenta de duración al aumentar la concentración extracelular de glucosa</b>.</li>
</ul>
''')
A(figx(F.fig_calcio_diapo(), 'Ca²⁺ intracelular y potencial de membrana medidos a la vez.', f'''<p><b>Explicación de las gráficas de arriba.</b> Eje horizontal común: tiempo (la barra es 1 minuto). La línea de arriba marca la glucosa: 11 mM y luego 16,7 mM.</p>
<ul>
<li><b>Arriba, el Ca²⁺ intracelular</b>, medido con un indicador fluorescente (una molécula que se mete en la célula, se une al Ca²⁺ y cambia su fluorescencia al unirse, así que la luz que emite indica cuánto Ca²⁺ hay), como el cociente {FR('F<sub>410</sub>', 'F<sub>480</sub>')} (la fluorescencia a 410 nm entre la de 480 nm; de 0,6 a 0,8). Cuanto más alto, más Ca²⁺ dentro.</li>
<li><b>Abajo, el potencial de membrana</b> (de −60 a −40 mV).</li>
<li>Cada ráfaga de potenciales de acción va acompañada de una subida de Ca²⁺ con <b>forma cuadrada</b>: sube al empezar la ráfaga, se mantiene mientras dura y baja al acabar. Con 11 mM las ráfagas y las subidas de Ca²⁺ son cortas; al pasar a 16,7 mM, hay una subida larga y luego ondas cuadradas <b>más largas</b> que antes.</li>
</ul>
<p><b>Por qué importa.</b> La célula β no dice «hay mucha glucosa» subiendo más el Ca²⁺, sino <b>manteniéndolo alto durante más tiempo</b>. La altura de cada onda cuadrada es parecida; lo que cambia con la glucosa es su <b>duración</b>. Y como la insulina se libera mientras el Ca²⁺ está alto, más duración es más insulina: más glucosa → ráfagas más largas → Ca²⁺ alto durante más tiempo → más insulina.</p>'''))
A('''<h3>Esquema del acoplamiento excitación-secreción en la célula β</h3>
<p>En la célula β se han encontrado las proteínas estudiadas para la secreción (<b>sinaptotagmina, sinaptobrevina, SNAP-25…</b>), así que el modelo actual es <b>idéntico al estudiado en el tema anterior</b>: el Ca²⁺ que entra por los canales tipo L se une a la sinaptotagmina y el complejo SNARE funde el gránulo con la membrana.</p>
''')
A(figx(F.fig_beta_dos(), 'El acoplamiento excitación-secreción en la célula β con glucosa baja y alta.', '''<p><b>Explicación de los dos dibujos de arriba.</b></p>
<ul>
<li><b>A, glucosa en plasma baja:</b> metabolismo bajo → <b>ATP bajo y MgADP alto</b> → canales K-ATP abiertos, sale K⁺ → membrana hiperpolarizada (−70 mV) → canales de Ca²⁺ cerrados → <b>no se libera insulina</b>.</li>
<li><b>B, glucosa en plasma alta:</b> entra glucosa → metabolismo alto → <b>ATP alto y MgADP bajo</b> → el ATP cierra los canales K-ATP (el signo «−») → <b>despolarización</b> → se abren los canales de Ca²⁺ → entra Ca²⁺ → <b>se libera insulina</b>.</li>
</ul>
<p>(Ampliación: la glucosa entra por el transportador de glucosa GLUT2, y quien la metaboliza para dar ATP es sobre todo la mitocondria; por eso salen en el dibujo.)</p>'''))

# =====================================================================================
A('<h2>5.LO QUE HAY QUE LLEVAR SABIDO</h2>\n')
A('''<ul>
<li>Células <b>no excitables</b>: Ca²⁺ de los almacenes intracelulares y otro segundo mensajero (receptor → proteína G → fosfolipasa C → PIP₂ da DAG e IP₃ → canal de Ca²⁺ del retículo). Células <b>excitables</b>: Ca²⁺ de fuera por canales voltaje-dependientes (acoplamiento excitación-secreción).</li>
<li>Ejemplos de excitables: sinapsis interneuronal y neuromuscular, células β del páncreas, adenohipófisis y médula suprarrenal.</li>
<li>Célula β de los islotes de Langerhans: insulina en respuesta a la glucosa en sangre; su falta, diabetes tipo I.</li>
<li>Umbral de 5–7 mM de glucosa: ondas de despolarización con ráfagas de potenciales de acción; más glucosa, fase activa más larga; las ráfagas coinciden con la secreción.</li>
</ul>
<ul>
<li>Canal K-ATP: se cierra al subir el ATP y despolariza (en parche aislado, 3 mM de ATP lo cierran; en la célula, cuanta más glucosa, menos aperturas).</li>
<li>Canales K-Ca: repolarizan tras los brotes. Canales de K⁺ voltaje-dependientes: repolarizan cada potencial.</li>
<li>Canales de Ca²⁺ tipo L: se activan a −40 mV, hacen la despolarización de los potenciales de acción, bloqueados por dihidropiridinas (con nifedipina, despolarización sin disparo).</li>
<li>Uniones gap: el islote responde como un todo y la secreción de insulina es pulsátil.</li>
</ul>
<ul>
<li>Secuencia: glucosa fuera ↑ → glucosa dentro ↑ → cierre de K-ATP → despolarización → potenciales de Ca²⁺ tipo L → repolarización por el rectificador tardío → Ca²⁺ dentro ↑ → activación de K-Ca → repolarización parcial… Por encima de 20 mM se inhibe el K-Ca y el disparo es continuo.</li>
<li>El Ca²⁺ del islote sube con forma cuadrada, con cada ráfaga, y dura más con más glucosa.</li>
<li>Glucosa baja: ATP bajo, MgADP alto, K-ATP abierto, −70 mV, no hay insulina. Glucosa alta: ATP alto, K-ATP cerrado, despolarización, canales de Ca²⁺ abiertos, insulina. La exocitosis usa la misma maquinaria del tema 17.</li>
</ul>
''')

html = head + '<body>\n\n' + ''.join(c) + '\n</body>\n</html>\n'
open(H, 'w').write(html)
print('ok', len(html))
