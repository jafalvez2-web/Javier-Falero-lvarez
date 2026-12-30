"""Genera tema14_apuntes.html (Tema 14: comunicación celular). Después: fracciones.py y maquetar.py."""
import re
import figs_t14 as F

H = '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema14/tema14_apuntes.html'
MODELO = '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema13/tema13_apuntes.html'

m = open(MODELO).read()
head = m[:m.find('<body')]
head = re.sub(r'<title>.*?</title>', '<title>Tema 14 · Comunicación celular</title>', head, flags=re.S)
head = re.sub(r'<script.*?</script>', '', head, flags=re.S)

def fig(svg, cap):
    return f'<figure>{svg}<figcaption>{cap}</figcaption></figure>\n'

def caja(t, html):
    return f'<div class="caja"><div class="tit">{t}</div>{html}</div>\n'

NO = ''

c = []
A = c.append

A('''<h1>TEMA 14 : COMUNICACIÓN<br>CELULAR</h1>
<hr class="regla"><div class="portada"><div class="curso">Biofísica · 2.º curso</div><div class="autor">Javier Falero Álvarez<br>Grado en Bioquímica · Universidad de Sevilla</div></div><div class="indice"><div class="tit">Índice</div><ol></ol></div>

<p>Hasta ahora se ha visto cómo una neurona genera, conduce e integra señales eléctricas. Este tema da un paso atrás y se pregunta algo más general: <b>¿cómo se pasan información las células?</b> Una célula libera una molécula (el <b>primer mensajero</b>), la molécula llega a otra célula, se une a un <b>receptor</b> y dentro de esa célula se pone en marcha una respuesta, muchas veces a través de un <b>segundo mensajero</b>. El tema tiene tres partes:</p>
<ol>
<li><b>Cómo se comunican las células</b>: para qué, quién coordina y los tipos de comunicación.</li>
<li><b>Los receptores</b>: de membrana (canales, proteínas G, tirosina quinasa, guanilil ciclasa) e intracelulares.</li>
<li><b>El calcio como segundo mensajero</b>, con más detalle, porque se usa en todo lo que queda de asignatura (sinapsis, secreción, músculo).</li>
</ol>
<p><b>Qué es cada pieza.</b> El <b>primer mensajero</b> es la molécula que viaja de una célula a otra: una hormona o un neurotransmisor. El <b>receptor</b> es la proteína de la célula que recibe el mensaje, a la que el primer mensajero se une como una llave a su cerradura; la molécula que se une a un receptor se llama, en general, <b>ligando</b>. Un <b>segundo mensajero</b> es una molécula pequeña que la propia célula que recibe el mensaje fabrica o suelta por dentro cuando su receptor se activa (el AMP cíclico, el IP<sub>3</sub>, el Ca²⁺…). Su trabajo es llevar el aviso desde la membrana hasta las proteínas del interior, que son las que dan la respuesta.</p>
''')

# =====================================================================================
A('<h2>1.COMUNICACIÓN CELULAR</h2>\n')
A('''<h3>Por qué tienen que comunicarse las células</h3>
<p>La razón es evolutiva. Al principio la vida es <b>unicelular</b>, y se supone que en el mar: cada célula coge la energía, la transforma, elimina sus desechos y se mueve por sí sola. Luego aparecen las colonias y, después, los organismos pluricelulares, hasta llegar a los mamíferos. Cuando hay millones de células, para que formen <b>un solo organismo</b> tienen que comunicarse. Juntas hacen más cosas que una célula sola, pero siguen necesitando todo lo que necesitaba la célula aislada.</p>
<p>Por eso aparecen los <b>sistemas efectores</b>, cada uno encargado de una de esas necesidades:</p>
<ul>
<li>La célula respiraba y consumía oxígeno: ahora el <b>sistema respiratorio</b> coge el oxígeno y el circulatorio lo lleva hasta cada célula.</li>
<li>La célula cogía nutrientes de su alrededor: ahora el <b>sistema digestivo</b> los coge de fuera, los absorbe y se reparten.</li>
<li>La célula eliminaba sus desechos directamente: ahora el <b>sistema renal</b> filtra continuamente la sangre y elimina lo que sobra.</li>
</ul>
<p>Y por encima de todos ellos hay dos <b>sistemas coordinadores</b>: el <b>sistema nervioso</b> y el <b>sistema endocrino</b>. La diferencia fundamental es la <b>escala de tiempo</b>. El nervioso responde muy deprisa, en milisegundos (por ejemplo, el reflejo que evita que te caigas, del tema 13). El endocrino coordina funciones que no necesitan tanta rapidez, como la concentración de glucosa en sangre, que se regula en minutos u horas. Además, también hay comunicación dentro de un mismo órgano y entre órganos, no solo a través de estos dos.</p>
<p><b>El sistema nervioso autónomo.</b> Dentro del sistema nervioso hay una parte, el <b>autónomo</b>, que funciona de forma involuntaria (no se controla a voluntad) y libera al animal de tener que estar pendiente de la digestión, la respiración y tantas otras cosas. Tiene dos vías: el <b>simpático</b> y el <b>parasimpático</b>. En esta asignatura solo interesan para el <b>corazón</b>: del parasimpático, el <b>nervio vago</b> (el par craneal X), y del simpático, sus fibras cardíacas. Los dos inervan el corazón y se verán en el tema del músculo cardíaco.</p>
''')

A('''<h3>Tipos de comunicación intercelular</h3>
<p>Según cómo llega la señal de una célula a otra, hay cinco tipos:</p>
<ol>
<li><b>Dependiente de contacto.</b> La molécula señal está anclada en la membrana de una célula y se une al receptor de la célula de al lado: tienen que tocarse (por ejemplo, en el reconocimiento entre células del sistema inmune).</li>
<li><b>Autocrina.</b> La célula libera una molécula que actúa sobre <b>la propia célula</b> que la liberó. Ejemplo: la noradrenalina que libera un terminal actúa sobre los <b>receptores α<sub>2</sub>-adrenérgicos</b> de ese mismo terminal y frena la liberación de más noradrenalina. Son <b>autorreceptores</b>.</li>
<li><b>Paracrina.</b> La molécula actúa sobre <b>células cercanas</b>, llegando por difusión. Ejemplo: en el islote del páncreas, las células β liberan insulina; además de pasar a la sangre, la insulina inhibe a las células α vecinas, que liberan glucagón (la hormona de efecto contrario). Así, además de hacer lo suyo, frena a la hormona que haría lo opuesto.</li>
<li><b>Endocrina.</b> Para llegar lejos: la célula libera una <b>hormona</b> a la sangre, que la reparte; sale del capilar al espacio intersticial y llega a su célula diana.</li>
<li><b>Nerviosa o sináptica.</b> También para llegar lejos, pero mucho más rápido y de forma dirigida: desde el soma de la neurona, el potencial de acción viaja por el axón y en el terminal se libera un <b>neurotransmisor</b> que actúa sobre una diana concreta. Las tres dianas de una neurona son <b>otra neurona, un músculo o una glándula</b>.</li>
</ol>
''')
A(fig(F.fig_tipos(), 'Los cinco tipos de comunicación. Arriba, los que actúan cerca: por contacto, autocrina (sobre la propia célula) y paracrina (sobre las vecinas). Abajo, los dos que llegan lejos: la endocrina, por la sangre, y la nerviosa, por el axón hasta una diana concreta.'))

A('''<h3>Hormonas y neurotransmisores: misma especificidad, distinta afinidad</h3>
<p>Tanto las hormonas como los neurotransmisores son muy <b>específicos</b> de sus receptores. Pero la <b>afinidad</b> es muy distinta, y eso explica por qué la sinapsis es rápida.</p>
<p><b>Qué es la afinidad.</b> Es lo «pegajoso» que es el receptor para su mensajero. Un receptor de <b>alta afinidad</b> lo agarra con muy poquita cantidad y tarda en soltarlo. Uno de <b>baja afinidad</b> solo lo agarra si hay mucho y lo suelta en cuanto la cantidad baja. Específico quiere decir otra cosa: que el receptor solo reconoce a su mensajero y no a otras moléculas.</p>
<p><b>Las unidades.</b> Las concentraciones se miden en molar (M). Cada escalón hacia abajo es mil veces menos: milimolar (mM, la milésima), micromolar (µM, la millonésima), nanomolar (nM) y picomolar (pM). Así que una hormona a nanomolar está mil veces más diluida que un neurotransmisor a micromolar.</p>
<p>Con eso, los dos casos:</p>
<ul>
<li>El <b>neurotransmisor</b> llega a concentraciones del orden de <b>micromolar</b> en la hendidura sináptica, y su receptor tiene una afinidad relativamente <b>baja</b>. En cuanto la concentración empieza a bajar un poco, deja de unirse. Resultado: el efecto sube muy rápido y baja muy rápido.</li>
<li>Las <b>hormonas</b> circulan a concentraciones de <b>nanomolar o picomolar</b>, y su receptor tiene una afinidad muy <b>alta</b>. Aunque haya muy poquita hormona, se une y tiene efecto.</li>
</ul>
<p><b>Qué se ve en la gráfica A.</b> El eje horizontal es la concentración del mensajero en escala logarítmica (cada marca es mil veces más: pM, nM, µM, mM) y el vertical, la fracción de receptores ocupados, de 0 a 1. La curva de la hormona está muy a la izquierda: con concentraciones nanomolares ya ocupa la mitad de sus receptores. La del neurotransmisor está mucho más a la derecha: necesita concentraciones micromolares. <b>Gráfica B:</b> en el eje horizontal el tiempo (milisegundos). La línea discontinua es el neurotransmisor en la hendidura, que se retira enseguida; la continua, los receptores ocupados, que caen casi a la vez porque con baja afinidad el neurotransmisor se suelta en cuanto baja su concentración.</p>
''')
A(fig(F.fig_afinidad(), 'A: la misma forma de curva, pero desplazada: la hormona (alta afinidad) ocupa sus receptores a concentraciones mil veces menores que el neurotransmisor (baja afinidad). B: por qué la sinapsis es rápida: en cuanto baja el neurotransmisor de la hendidura, se sueltan los receptores.'))

A('''<h3>Moléculas hidrofílicas y lipofílicas</h3>
<p>Que el mensajero pueda atravesar la membrana o no lo cambia todo:</p>
<ul>
<li>Las moléculas <b>hidrofílicas</b> (péptidos, aminas, neurotransmisores) no atraviesan la bicapa, así que necesitan <b>receptores en la membrana</b> de la célula diana. Su efecto es rápido: de <b>milisegundos a segundos o minutos</b>, porque actúan sobre proteínas que ya existen (las abren, las fosforilan…).</li>
<li>Las moléculas <b>lipofílicas</b> (hormonas esteroideas, hormonas tiroideas) atraviesan la membrana y tienen <b>receptores intracelulares</b>, en el citoplasma o directamente en el núcleo. El complejo hormona-receptor se une a un promotor del ADN y regula la transcripción: del ADN al ARN mensajero y del ARN mensajero a la proteína. Es lento: <b>al menos dos o tres horas</b> desde que llega la hormona hasta que se ha fabricado la proteína, que es la que de verdad produce el efecto.</li>
</ul>
''')
A(fig(F.fig_hidro_lipo(), 'A la izquierda, una molécula hidrofílica: se queda fuera, se une a un receptor de membrana y dentro se generan segundos mensajeros que modifican proteínas ya fabricadas (de milisegundos a minutos). A la derecha, una lipofílica: cruza la membrana, se une a su receptor y en el núcleo cambia qué proteínas se fabrican (horas).'))

# =====================================================================================
A('<h2>2.RECEPTORES DE MEMBRANA</h2>\n')
A('''<p>Hay cuatro grandes tipos de receptores de membrana, según lo que hacen cuando se une el primer mensajero:</p>
<ol>
<li><b>Canales iónicos activados por ligando</b> (ionotrópicos): el receptor es a la vez un canal.</li>
<li><b>Receptores asociados a proteínas G</b> (metabotrópicos).</li>
<li><b>Receptores con actividad tirosina quinasa.</b></li>
<li><b>Receptores con actividad guanilil ciclasa.</b></li>
</ol>
<h3>Canales iónicos activados por ligando (ionotrópicos)</h3>
<p>Es el caso más directo: <b>el receptor del primer mensajero es a la vez el canal</b>. Cuando se une el ligando, el canal se abre (o, según el tipo, se cierra) y pasan iones. No hay intermediarios, así que la respuesta es la más rápida de todas: milisegundos. El ejemplo es el <b>receptor nicotínico de acetilcolina</b>, que se verá con más detalle en la sinapsis: necesita que se le unan <b>dos moléculas de acetilcolina</b> para abrirse, y entonces deja entrar Na⁺ (y salir algo de K⁺). Es lo que produce los PPSE del tema 13.</p>
''')
A(fig(F.fig_ionotropico(), 'Receptor nicotínico de acetilcolina, cortado por la mitad. Sin ligando, el poro está cerrado. Con dos moléculas de acetilcolina unidas, se abre: entra Na⁺ (y sale algo de K⁺) y la respuesta llega en milisegundos.'))

A('''<h3>Receptores asociados a proteínas G</h3>
<p><b>El receptor.</b> Típicamente tiene <b>siete segmentos transmembrana</b> (por eso se llaman también receptores de siete hélices), con el extremo N fuera y el C dentro. No es un canal: cuando se le une el ligando cambia de forma por dentro y activa a una proteína que está pegada a la cara citoplasmática de la membrana, la <b>proteína G</b>.</p>
<p><b>La proteína G heterotrimérica.</b> Tiene tres subunidades: <b>α, β y γ</b>. Se llama «G» porque la subunidad α une <b>nucleótidos de guanina</b>: en reposo tiene unido <b>GDP</b>.</p>
<p><b>El ciclo, paso a paso:</b></p>
<ol>
<li><b>Reposo.</b> La subunidad α tiene GDP y está unida al dímero βγ: el trímero está inactivo.</li>
<li><b>Se une el ligando al receptor.</b> El receptor activado hace que la subunidad α <b>baje su afinidad por el GDP y aumente su afinidad por el GTP</b>: suelta el GDP y coge un GTP (en el citosol hay mucho más GTP que GDP).</li>
</ol>
''')
A(fig(F.fig_ciclo_G((1, 2)), 'Los dos primeros pasos del ciclo: en reposo la subunidad α tiene GDP y está unida al dímero βγ; al unirse el ligando, el receptor activo hace que α suelte el GDP y coja un GTP.'))
A('''<ol start="3">
<li><b>Con el GTP, la proteína G está activa.</b> La α-GTP se separa del dímero βγ, y cada parte va a actuar sobre sus <b>efectores</b>, que son las proteínas que hacen el trabajo final: enzimas que fabrican un segundo mensajero, o canales que se abren o se cierran. La α tiene efecto siempre; el dímero βγ, a veces sí y a veces no.</li>
<li><b>Se apaga sola.</b> La subunidad α tiene <b>actividad GTPasa intrínseca</b>: hidroliza su propio GTP a GDP + fosfato. Por eso la señal tiene un tiempo de activación limitado. La α-GDP vuelve a ser inactiva, se une otra vez al βγ y el trímero espera otro receptor activado.</li>
</ol>
''')
A(fig(F.fig_ciclo_G((3, 4), columna=True), 'Los dos últimos pasos: α-GTP y βγ se separan y actúan sobre sus efectores; después α hidroliza su GTP y vuelve a unirse a βγ, lista para otra vuelta.'))

A('''<h3>El dímero βγ actuando directamente: el canal GIRK</h3>
<p>El caso más sencillo de proteína G no necesita ningún segundo mensajero en el citoplasma. En el corazón, la acetilcolina que libera el <b>nervio vago</b> se une al <b>receptor muscarínico M<sub>2</sub></b>, que activa una proteína G<sub>i</sub>. El dímero βγ que se suelta se une directamente al <b>canal de K⁺ GIRK</b> (siglas en inglés de «canal de K⁺ de rectificación interna activado por proteína G»; «rectificación interna» quiere decir que deja pasar el K⁺ mejor hacia dentro que hacia fuera, aunque en el corazón lo que hace es dejarlo salir) y lo abre. Sale K⁺ y la célula se <b>hiperpolariza</b>: aumenta la permeabilidad al K⁺, así que el potencial se acerca a E<sub>K</sub>. Solo intervienen tres moléculas (receptor, proteína G y canal), y todo ocurre en la membrana. Se volverá a ver en el corazón: es cómo el vago frena el ritmo cardíaco.</p>
<p><b>Qué se ve en la gráfica.</b> A la derecha, el voltaje de la célula (eje vertical, en mV; hacia arriba, menos negativo) frente al tiempo (eje horizontal, hacia la derecha): en el momento en que llega la acetilcolina (flecha), el potencial baja de unos −60 a unos −80 mV y se queda ahí, más cerca de E<sub>K</sub>.</p>
''')
A(fig(F.fig_girk(), 'Modulación directa de un canal por el dímero βγ: la acetilcolina activa el receptor muscarínico M<sub>2</sub>, el βγ de la proteína G<sub>i</sub> abre el canal de K⁺ GIRK, sale K⁺ y la célula se hiperpolariza.'))

A('''<h3>G<sub>s</sub> y G<sub>i</sub>: la adenilil ciclasa y el AMP cíclico</h3>
<p>Según lo que hace su subunidad α, hay varias clases de proteínas G. Las dos primeras actúan sobre la misma enzima, la <b>adenilil ciclasa</b> (también llamada adenilato ciclasa), que está en la membrana y fabrica <b>AMP cíclico</b> (AMPc) a partir de ATP:</p>
<ul>
<li><b>G<sub>s</sub></b> (de <i>stimulatory</i>): su α<sub>s</sub>-GTP <b>activa</b> la adenilil ciclasa y sube el AMPc. Ejemplo: la adrenalina sobre el receptor β-adrenérgico.</li>
<li><b>G<sub>i</sub></b> (de <i>inhibitory</i>): su α<sub>i</sub>-GTP <b>inhibe</b> la adenilil ciclasa y baja el AMPc. Ejemplo: la acetilcolina sobre el receptor muscarínico M<sub>2</sub>.</li>
</ul>
<p><b>Qué hace el AMPc.</b> El AMPc fue el <b>primer segundo mensajero</b> que se descubrió. Su diana típica es la <b>proteína quinasa A</b> (PKA), que se llama así precisamente porque la activa el AMPc. En reposo la PKA está inactiva: es un tetrámero de dos subunidades reguladoras (R) y dos catalíticas (C). Cuando se unen <b>cuatro AMPc</b> a las reguladoras, se sueltan las dos catalíticas, que ya están activas y <b>fosforilan proteínas en residuos de serina y treonina</b>.</p>
<p><b>Qué es fosforilar.</b> Una <b>quinasa</b> es una enzima que coge un fosfato del ATP y se lo pega a otra proteína, en un aminoácido concreto (serina, treonina o tirosina). Eso es <b>fosforilar</b>. El fosfato tiene carga negativa y cambia la forma de la proteína, así que la enciende o la apaga: un canal que se abre más, una enzima que se activa. Es la forma más común de cambiar lo que hace una proteína que ya existía, sin tener que fabricar otra.</p>
<p><b>¿Y qué efecto tiene?</b> Depende de la célula: la PKA fosforila las proteínas que haya en esa célula, y según cuáles sean, la acción es una u otra. El mismo AMPc hace que el hígado libere glucosa y que el corazón lata más fuerte.</p>
''')
A(fig(F.fig_adenilil(), 'La adenilil ciclasa entre un receptor estimulador (G<sub>s</sub>, por ejemplo con adrenalina sobre el receptor β) y uno inhibidor (G<sub>i</sub>, por ejemplo el receptor muscarínico M<sub>2</sub>). Abajo, la PKA: cuatro AMPc liberan las subunidades catalíticas, que fosforilan proteínas.'))

A('''<h3>G<sub>q</sub>: la fosfolipasa C, el IP<sub>3</sub> y el DAG</h3>
<p><b>Primero, de dónde sale el sustrato.</b> Igual que en la membrana hay fosfatidiletanolamina o fosfatidilserina, hay un fosfolípido que tiene <b>inositol</b> en la cabeza: el <b>fosfatidilinositol</b> (PI). Si se fosforila dos veces en el anillo de inositol, se convierte en <b>fosfatidilinositol 4,5-bifosfato</b> (PIP<sub>2</sub>).</p>
<p><b>Lo que hace la fosfolipasa C.</b> La proteína <b>G<sub>q</sub></b> activa a la <b>fosfolipasa C</b> (PLC), que corta el PIP<sub>2</sub> justo por la unión del fosfato con el glicerol. Salen dos trozos, y es lógico cuáles son si se piensa en el dibujo de la molécula:</p>
<ul>
<li>El <b>diacilglicerol</b> (DAG): el glicerol con sus dos ácidos grasos. Es hidrofóbico, así que <b>se queda en la membrana</b>.</li>
<li>El <b>inositol 1,4,5-trifosfato</b> (IP<sub>3</sub>): la cabeza de inositol con sus tres fosfatos. Es hidrosoluble y <b>difunde por el citosol</b>.</li>
</ul>
''')
A(fig(F.fig_pip2(), 'La molécula de PIP<sub>2</sub>: dos ácidos grasos metidos en la membrana, el glicerol, el fosfato y el anillo de inositol con sus fosfatos. La fosfolipasa C corta por la línea roja: a la izquierda queda el DAG (en la membrana) y a la derecha el IP<sub>3</sub> (que se va al citosol).'))
A('''<p><b>La cascada completa, en cinco pasos:</b></p>
<ol>
<li>El ligando se une a un receptor acoplado a G<sub>q</sub> (por ejemplo, receptores muscarínicos M<sub>1</sub> o M<sub>3</sub>, α<sub>1</sub>-adrenérgicos).</li>
<li>La α<sub>q</sub>-GTP activa la fosfolipasa C.</li>
<li>La fosfolipasa C corta el PIP<sub>2</sub> en DAG e IP<sub>3</sub>.</li>
<li>El IP<sub>3</sub> llega al <b>retículo endoplásmico liso</b> y se une al <b>receptor de IP<sub>3</sub></b>, que es un canal de Ca²⁺: se abre y sale Ca²⁺ del retículo al citosol.</li>
<li>El DAG, en la membrana, junto con ese Ca²⁺, activa la <b>proteína quinasa C</b> (PKC), que fosforila proteínas en serina y treonina. El Ca²⁺, además, actúa sobre otras dianas (calmodulina…).</li>
</ol>
''')
A(fig(F.fig_plc(), 'La vía de G<sub>q</sub>: receptor, proteína G<sub>q</sub>, fosfolipasa C, corte del PIP<sub>2</sub>, salida de Ca²⁺ del retículo por el receptor de IP<sub>3</sub> y activación de la proteína quinasa C por el DAG y el Ca²⁺. Los números siguen los pasos del texto.'))
A('<p>Hay más proteínas G que se verán en la asignatura, como la <b>transducina</b> de la fototransducción, pero las fundamentales son estas tres: G<sub>s</sub>, G<sub>i</sub> y G<sub>q</sub>.</p>\n')

A('''<h3>Receptores con actividad tirosina quinasa</h3>
<p>Las quinasas vistas hasta ahora (PKA, PKC) fosforilan en <b>serina y treonina</b>. Estos receptores son distintos: el propio receptor es una enzima que fosforila en residuos de <b>tirosina</b>. Al unirse el ligando, dos receptores se juntan (forman un <b>dímero</b>) y se fosforilan el uno al otro en tirosinas; esas tirosinas fosforiladas sirven de punto de anclaje para otras proteínas que continúan la señal.</p>
<p>Así actúan la <b>insulina</b> (que de hecho se considera un factor de crecimiento) y los <b>factores de crecimiento</b>: el factor de crecimiento epidérmico (EGF), el factor de crecimiento derivado de plaquetas (PDGF) y el factor de crecimiento de fibroblastos (FGF). Cada familia de receptor tiene una estructura distinta por fuera: el receptor de EGF tiene dominios ricos en cisteína; el de insulina (y el de IGF-1, el factor de crecimiento parecido a la insulina) es un tetrámero unido por puentes disulfuro; los de PDGF y FGF tienen dominios de tipo inmunoglobulina, y el de PDGF tiene además un «inserto» en mitad del dominio quinasa. Por dentro, todos comparten el dominio tirosina quinasa.</p>
''')
A('''<h3>Receptores con actividad guanilil ciclasa</h3>
<p>Igual que la adenilil ciclasa fabrica AMPc, la <b>guanilil ciclasa</b> fabrica <b>GMP cíclico</b> (GMPc) a partir de GTP. En estos receptores el propio receptor tiene esa actividad: al unirse el ligando (por ejemplo, el <b>péptido natriurético auricular</b>, una hormona que fabrican las aurículas del corazón) sube el GMPc. El GMPc activa la <b>proteína quinasa G</b> (PKG) o actúa directamente sobre canales. El ejemplo más importante se verá en la <b>fototransducción</b>: según la concentración de GMPc, unos canales de la membrana del fotorreceptor están abiertos o cerrados.</p>
''')
A(fig(F.fig_rtk_gc(), 'Izquierda: receptores con actividad tirosina quinasa; el ligando junta dos receptores, que se fosforilan mutuamente en tirosinas y activan otras proteínas. Derecha: receptor con actividad guanilil ciclasa; el ligando activa la fabricación de GMPc, que activa la PKG o abre o cierra canales.'))

A('''<h3>La amplificación de la señal</h3>
''' + NO + '''<p>Una de las grandes ventajas de las cascadas con proteínas G es que <b>amplifican</b>: una sola molécula de hormona acaba produciendo millones de moléculas de producto. El ejemplo clásico es la adrenalina en el hígado. En cada paso, cada molécula activa a muchas del paso siguiente:</p>
<ol>
<li><b>1 adrenalina</b> se une a un receptor β-adrenérgico.</li>
<li>Mientras está ocupado, el receptor activa <b>unas 10 proteínas G<sub>s</sub></b>, una tras otra (intercambio de GTP por GDP).</li>
<li>Cada α<sub>s</sub>-GTP activa una adenilil ciclasa: <b>unas 10 ciclasas</b>.</li>
<li>Cada ciclasa fabrica muchos AMPc por segundo: <b>unos 1000 AMPc</b>.</li>
<li>Hacen falta 4 AMPc por cada PKA, así que hay <b>unas 500 subunidades catalíticas activas</b>.</li>
<li>Cada PKA fosforila muchas proteínas: <b>unas 10⁴</b>.</li>
<li>Al final, <b>unos 10⁶</b> moléculas de producto (por ejemplo, glucosa liberada del glucógeno).</li>
</ol>
<p>Las cifras son de orden de magnitud; la idea importante es que cada paso multiplica, y por eso hormonas a concentraciones picomolares tienen efectos enormes.</p>
''')
A(fig(F.fig_cascada(), 'La cascada de la adrenalina como una pirámide invertida: cada piso es un paso y su anchura representa cuántas moléculas hay (escala aproximada). De 1 molécula de adrenalina a unos 10⁶ de producto.'))

# =====================================================================================
A('<h2>3.RECEPTORES INTRACELULARES</h2>\n')
A('''<p>Son los de las moléculas <b>lipofílicas</b>: las hormonas esteroideas (cortisol, estrógenos, testosterona…) y las hormonas tiroideas. Como la hormona es poco soluble en agua, en la sangre viaja unida a una <b>proteína transportadora</b>. Al llegar a la célula se suelta, atraviesa la membrana y se une a su receptor, que puede estar en el <b>citoplasma</b> o ya dentro del <b>núcleo</b>.</p>
<p>Ese receptor es un <b>factor de transcripción</b>: el complejo hormona-receptor entra en el núcleo (si no estaba ya), se une a una secuencia del ADN cerca del gen que regula y activa (o reprime) su transcripción. Se fabrica ARN mensajero, sale al citoplasma, los ribosomas lo traducen y la <b>proteína nueva</b> es la que produce la respuesta de la célula.</p>
<p>Por eso es lenta: entre que llega la hormona y aparece la proteína pasan <b>al menos dos o tres horas</b>. Y por eso también sus efectos duran: la proteína fabricada sigue ahí aunque la hormona ya se haya ido.</p>
''')
A(fig(F.fig_intracelular(), 'La vía de las hormonas lipofílicas en cuatro pasos: cruza la membrana, se une a su receptor, el complejo entra en el núcleo y activa la transcripción, y el ARN mensajero se traduce en una proteína nueva.'))

# =====================================================================================
A('<h2>4.EL CALCIO COMO SEGUNDO MENSAJERO</h2>\n')
A('''<h3>Por qué el calcio sirve de señal</h3>
''' + NO + '''<p>La clave es el <b>gradiente</b>. En el líquido extracelular hay del orden de <b>1–2 mM</b> de Ca²⁺ libre; dentro del retículo endoplásmico, en torno a <b>0,5 mM</b>; pero en el citosol en reposo solo hay unos <b>100 nM</b>. Fuera hay unas <b>10 000 veces más</b> que dentro.</p>
<p>¿Por qué importa eso? Porque con tan poco Ca²⁺ en el citosol, basta que entren <b>muy pocos iones</b> para que la concentración se multiplique por diez (de 100 nM a 1 µM). Para el citosol eso es un cambio enorme, y las proteínas que unen Ca²⁺ lo detectan sin problema. Además, como hay tanto Ca²⁺ fuera y en el retículo, en cuanto se abre un canal entra con muchísima fuerza: tanto el gradiente químico como el eléctrico (el interior es negativo y el Ca²⁺ tiene dos cargas positivas) lo empujan hacia el citosol.</p>
<p><b>Qué se ve en la gráfica.</b> El eje vertical es la concentración de Ca²⁺ libre en <b>escala logarítmica</b>: cada marca es diez veces más que la de abajo. Las barras son el exterior, el retículo, el citosol en reposo y el citosol durante una señal. La flecha roja marca la diferencia de 10 000 veces entre el exterior y el citosol en reposo.</p>
''')
A(fig(F.fig_calcio_gradiente(), 'Las concentraciones de Ca²⁺ libre en los distintos compartimentos (escala logarítmica). El citosol en reposo tiene unas 10 000 veces menos que el exterior; una subida a 1 µM es poca cantidad de iones, pero una señal enorme. (*El valor del retículo es aproximado y cambia según el tipo de célula.)'))

A('''<h3>Las entradas, las salidas y las dianas del calcio</h3>
<p><b>Mecanismos que aumentan el Ca²⁺ del citosol.</b></p>
<ul>
<li><b>Desde el exterior</b>, por canales de la membrana plasmática: los <b>canales de Ca²⁺ voltaje-dependientes</b> (se abren al despolarizar, como los tipo L o T del tema 13), los <b>canales de Ca²⁺ operados por ligando</b> y los <b>canales SOCC</b> (canales operados por depósitos, que se abren cuando el retículo se ha vaciado, para rellenarlo).</li>
<li><b>Desde el interior celular</b>, desde el retículo endoplásmico: por el <b>receptor de IP<sub>3</sub></b> y por el <b>receptor de rianodina</b>, y aquí aparece la <b>liberación de calcio inducida por calcio</b> (se explica más abajo).</li>
</ul>
<p><b>Mecanismos que lo disminuyen.</b></p>
<ul>
<li><b>Hacia el exterior:</b> la <b>bomba Ca²⁺ ATPasa de la membrana plasmática (PMCA)</b>, que gasta ATP para sacar Ca²⁺ metiendo a cambio H⁺, y el <b>intercambiador Na⁺/Ca²⁺ (NCX)</b>, que saca 1 Ca²⁺ por cada 3 Na⁺ que entran a favor de su gradiente (tema 8).</li>
<li><b>Hacia el interior:</b> la <b>bomba SERCA</b> (Ca²⁺ ATPasa del retículo sarcoplásmico y endoplásmico; el retículo sarcoplásmico es el nombre que recibe el retículo endoplásmico en las células musculares), que mete el Ca²⁺ de vuelta en el retículo, y la <b>mitocondria</b>, que también capta Ca²⁺.</li>
</ul>
<p><b>Las dianas.</b> Cuando hay un pico de Ca²⁺, el calcio se une a alguna <b>proteína citoplasmática que liga Ca²⁺</b> y la activa. En esta asignatura se verán sobre todo tres: la <b>troponina C</b> (en el músculo esquelético y cardíaco), la <b>calmodulina</b> (en el músculo liso) y el <b>canal de K⁺ dependiente de calcio</b> (el de la célula de Purkinje del tema 13 o el de las células β del páncreas).</p>
''')
A(fig(F.fig_calcio_celula(), 'Una célula con todas las piezas: a la izquierda, las entradas desde fuera (canal de Ca²⁺ voltaje-dependiente, canal operado por ligando y canal SOCC); a la derecha, las salidas (bomba Ca²⁺ ATPasa PMCA e intercambiador Na⁺/Ca²⁺ NCX); dentro, el retículo con la bomba SERCA, el receptor de rianodina y el receptor de IP<sub>3</sub>; la mitocondria; y las dianas, calmodulina y troponina C.'))

A('''<h3>Qué respuestas produce el calcio</h3>
''' + NO + '''<p>El calcio interviene en respuestas muy distintas según la célula. Lo que cambia es qué proteínas tiene cada una para «leer» la señal:</p>
<table class="tb"><tr><th>Respuesta celular</th><th>Tipo de célula</th><th>Agonista</th></tr>
<tr><td>Contracción</td><td>Músculo esquelético y liso</td><td>numerosos agonistas</td></tr>
<tr><td>Secreción</td><td>Células pancreáticas, células de la hipófisis</td><td>acetilcolina</td></tr>
<tr><td>Glucogenólisis</td><td>Hepatocitos</td><td>adrenalina</td></tr>
<tr><td>Cambios en la forma</td><td>Plaquetas</td><td>trombina</td></tr>
<tr><td>Transporte de iones</td><td>Fotorreceptores</td><td>fotones</td></tr>
<tr><td>Crecimiento</td><td>Fibroblastos</td><td>factor de crecimiento derivado de plaquetas</td></tr></table>
''')

A('''<h3>Liberación de calcio inducida por calcio</h3>
<p>Además de entrar y salir, el calcio tiene un «juego» muy importante, conocido por sus siglas en inglés: <b>CICR</b> (<i>calcium-induced calcium release</i>), la <b>liberación de calcio inducida por calcio</b>. La protagonizan dos receptores que están en la membrana del retículo (en el músculo, el <b>retículo sarcoplásmico</b>) y que, al activarse, dejan salir el Ca²⁺ que hay dentro:</p>
<ul>
<li>El <b>receptor de rianodina</b> (RyR): se abre cuando sube el Ca²⁺ del citosol.</li>
<li>El <b>receptor de IP<sub>3</sub></b>: necesita <b>las dos cosas</b>, el IP<sub>3</sub> y el Ca²⁺, para abrirse.</li>
</ul>
<p><b>Paso a paso:</b></p>
<ol>
<li>Por alguna razón sube un poco el Ca²⁺ del citosol: por ejemplo, una despolarización abre un <b>canal de Ca²⁺ voltaje-dependiente tipo L</b> y entra Ca²⁺ desde fuera.</li>
<li>Ese Ca²⁺ abre el <b>receptor de rianodina</b> del retículo y sale más Ca²⁺. Como el receptor sigue abierto, el Ca²⁺ que ha salido vuelve a actuar sobre él y sale todavía más: se forma un <b>pico de Ca²⁺</b>, que junto a los canales puede llegar incluso a milimolar.</li>
<li>Cuando el Ca²⁺ sube mucho, <b>inactiva</b> a los canales de Ca²⁺ voltaje-dependientes, a los receptores de rianodina y a los de IP<sub>3</sub>. Ojo con la palabra: se dice que se <b>inactivan</b>, no que se desensibilizan. Ya no entra Ca²⁺ de fuera ni sale del retículo.</li>
<li>La bomba SERCA, la bomba PMCA y el intercambiador NCX devuelven el Ca²⁺ a su sitio y la concentración baja al reposo. Durante el rato que ha estado alto, las proteínas de esa célula lo habrán captado y habrán puesto en marcha su cascada.</li>
</ol>
<p><b>Qué se ve en la gráfica.</b> Eje horizontal, el tiempo; eje vertical, la concentración de Ca²⁺ en el citosol. Los números de la curva son los pasos: la pequeña subida inicial (1), la subida explosiva por el receptor de rianodina (2), el pico, donde todo se inactiva (3), y la bajada lenta hasta el reposo (4).</p>
''')
A(fig(F.fig_cicr(), 'La liberación de calcio inducida por calcio en tres viñetas y la curva de Ca²⁺ citosólico que produce. El Ca²⁺ que entra por el canal tipo L abre el receptor de rianodina, sale mucho más Ca²⁺ y, cuando hay mucho, todo se inactiva y las bombas lo retiran.'))
A('''<p><b>Inactivar y desensibilizar no son lo mismo.</b> Las dos palabras describen un canal que se cierra y no vuelve a abrirse durante un rato, aunque el estímulo siga ahí, pero se usan en casos distintos. <b>Desensibilizar</b> se reserva para los receptores activados por su ligando, como el receptor nicotínico de acetilcolina del tema 7: con la acetilcolina pegada mucho tiempo, pasa a un estado en el que ya no se abre. <b>Inactivar</b> es lo que hacen los canales voltaje-dependientes, como el canal de Na⁺ voltaje-dependiente del potencial de acción, y es la palabra que se usa aquí: es el propio Ca²⁺ alto el que cierra los canales de Ca²⁺ voltaje-dependientes, el receptor de rianodina y el receptor de IP<sub>3</sub>. En clase se insistió en la palabra; la comparación con el tema 7 es una ayuda para recordarla.</p>
<p>Este fenómeno es muy importante y se verá con detalle en el <b>músculo esquelético</b> y en el <b>cardíaco</b> (que en esto se parecen) y en el <b>músculo liso</b>, que funciona de forma completamente distinta. En las neuronas también es muy importante.</p>
''')
A('''<p><b>¿Cómo puede el mismo Ca²⁺ abrir y cerrar el receptor de rianodina?</b> Porque tiene <b>dos sitios</b> que unen Ca²⁺ con distinta afinidad. Un sitio de <b>alta afinidad</b> se ocupa con poco Ca²⁺ y abre el poro. Otro sitio de <b>baja afinidad</b> solo se ocupa cuando hay muchísimo Ca²⁺, y entonces cierra el poro. Jugando con la afinidad de los dos sitios, el receptor se abre con subidas moderadas y se cierra solo cuando el Ca²⁺ ya es muy alto.</p>
<p><b>Qué se ve en la gráfica.</b> Eje horizontal, la concentración de Ca²⁺ junto al receptor en escala logarítmica (de 100 nM a 1 mM); eje vertical, la probabilidad de que esté abierto. Sale una <b>campana</b>: a la izquierda sube porque se va llenando el sitio de alta afinidad; a la derecha baja porque se llena el de baja afinidad y cierra.</p>
''')
A(fig(F.fig_ryr_campana(), 'Probabilidad de apertura del receptor de rianodina según el Ca²⁺ que tiene alrededor: una campana, porque el sitio de alta afinidad lo abre con poco Ca²⁺ y el de baja afinidad lo cierra con mucho.'))

# =====================================================================================
A('<h2>5.LO QUE HAY QUE LLEVAR SABIDO</h2>\n')
A('''<ul>
<li>Por qué se comunican las células: organismo pluricelular → <b>sistemas efectores</b> (respiratorio, digestivo, renal…) y dos <b>coordinadores</b>, nervioso (ms) y endocrino (min–h). Autónomo: simpático y parasimpático (nervio vago, par X), los dos al corazón.</li>
<li>Cinco tipos de comunicación: contacto, <b>autocrina</b> (autorreceptores α<sub>2</sub> de la noradrenalina), <b>paracrina</b> (insulina que inhibe el glucagón de las células α), endocrina y sináptica (dianas: neurona, músculo, glándula).</li>
<li>Neurotransmisores: µM y baja afinidad → efecto rápido. Hormonas: nM–pM y alta afinidad.</li>
<li>Hidrofílicas → receptor de membrana (ms–min). Lipofílicas → receptor intracelular que es factor de transcripción (≥ 2–3 h).</li>
<li>Cuatro receptores de membrana: ionotrópicos (nicotínico, 2 ACh), proteína G (7 TM), tirosina quinasa, guanilil ciclasa.</li>
<li>Ciclo de la proteína G: α-GDP + βγ → el receptor cambia GDP por GTP → α-GTP y βγ actúan → GTPasa intrínseca → vuelve.</li>
<li>βγ directo: M<sub>2</sub> → G<sub>i</sub> → canal de K⁺ GIRK → hiperpolarización (vago en el corazón).</li>
<li>G<sub>s</sub> activa y G<sub>i</sub> inhibe la adenilil ciclasa → AMPc → PKA (4 AMPc, libera 2 C) → fosforila serina y treonina.</li>
<li>G<sub>q</sub> → fosfolipasa C → PIP<sub>2</sub> → DAG (membrana) + IP<sub>3</sub> (citosol) → receptor de IP<sub>3</sub> del retículo → Ca²⁺; DAG + Ca²⁺ → PKC.</li>
<li>Tirosina quinasa: dímero que se fosforila en tirosinas (insulina, EGF, PDGF, FGF). Guanilil ciclasa: GMPc → PKG o canales (fototransducción).</li>
<li>Calcio: fuera 1–2 mM, citosol 100 nM (× 10 000). Entra por canales voltaje-dependientes, operados por ligando y SOCC, y sale del retículo por receptores de IP<sub>3</sub> y de rianodina. Lo retiran la bomba PMCA, el intercambiador NCX, la bomba SERCA y la mitocondria. Dianas: troponina C, calmodulina, canal de K⁺ dependiente de calcio.</li>
<li>CICR: Ca²⁺ → receptor de rianodina (o de IP<sub>3</sub> con IP<sub>3</sub>) → más Ca²⁺ → pico → inactivación (no desensibilización). Receptor de rianodina: sitio de alta afinidad abre, de baja afinidad cierra (campana).</li>
</ul>
''')

html = head + '<body>\n\n' + ''.join(c) + '\n</body>\n</html>\n'
open(H, 'w').write(html)
print('ok', len(html))
