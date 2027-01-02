"""Genera tema17_apuntes.html (Tema 17: mecanismos generales de la secreción celular). Después: fracciones.py y maquetar.py."""
import re
import figs_t17 as F
import figs_t10 as T10, figs_t10c as T10c

H = '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema17/tema17_apuntes.html'
MODELO = '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema13/tema13_apuntes.html'

m = open(MODELO).read()
head = m[:m.find('<body')]
head = re.sub(r'<title>.*?</title>', '<title>Tema 17 · Mecanismos generales de la secreción celular</title>', head, flags=re.S)
head = re.sub(r'<script.*?</script>', '', head, flags=re.S)

def fig(svg, cap):
    return f'<figure>{svg}<figcaption>{cap}</figcaption></figure>\n'

def figx(svg, cap, exp):
    return f'<figure>{svg}<figcaption>{cap}</figcaption><div class="exp" style="text-align:left;margin-top:3mm">{exp}</div></figure>\n'

def FR(a, b):
    return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'

c = []
A = c.append

A('''<h1>TEMA 17 : MECANISMOS GENERALES<br>DE LA SECRECIÓN CELULAR</h1>
<hr class="regla"><div class="portada"><div class="curso">Biofísica · 2.º curso</div><div class="autor">Javier Falero Álvarez<br>Grado en Bioquímica · Universidad de Sevilla</div></div><div class="indice"><div class="tit">Índice</div><ol></ol></div>

<p>En los temas 15 y 16 se dijo muchas veces «la vesícula se fusiona con la membrana y libera el neurotransmisor». Este tema mira dentro de esa frase: <b>cómo saca una célula moléculas al exterior</b>. Vale igual para una neurona, para una célula β del páncreas o para una célula de la médula suprarrenal. Tiene cuatro partes:</p>
<ol>
<li><b>Tipos de secreción:</b> constitutiva y regulada.</li>
<li><b>Las vesículas secretoras:</b> tipos y componentes.</li>
<li><b>La exocitosis:</b> fusión lipídica, grupos de vesículas, complejo SNARE, sinaptotagmina y reciclaje.</li>
<li><b>Técnicas para medir la secreción:</b> capacidad de la membrana, voltametría y amperometría, y lo que han descubierto: el poro de fusión y la fusión reversible.</li>
</ol>
''')

# =====================================================================================
A('<h2>1.TIPOS DE SECRECIÓN</h2>\n')
A('''<h3>Secreción constitutiva y secreción regulada</h3>
<ul>
<li><b>Secreción constitutiva:</b> en ella se <b>renuevan los componentes de la membrana plasmática</b>. Es continua y no necesita señal: las vesículas salen del aparato de Golgi y se funden en cuanto llegan. La tienen todas las células.</li>
<li><b>Secreción regulada:</b> en ella se envían moléculas al exterior celular, como <b>hormonas o neurotransmisores</b>. Las vesículas se quedan almacenadas y solo se funden cuando llega una <b>señal</b> (casi siempre, una subida de Ca²⁺ en el citosol).</li>
</ul>
<p>El mecanismo de la secreción regulada depende del tipo de molécula:</p>
<ul>
<li><b>Lipofílica</b> (por ejemplo, una hormona esteroidea): atraviesa las membranas, así que no se puede guardar en vesículas. Sale <b>por difusión</b> en cuanto se fabrica.</li>
<li><b>Hidrofílica</b> (neurotransmisores, péptidos): no atraviesa la membrana, así que se guarda en vesículas y sale <b>mediante fusión vesicular</b> (exocitosis). Es lo que ocupa el resto del tema.</li>
</ul>
''')
A(figx(F.fig_tipos_secrecion(), 'Las dos vías de secreción desde el aparato de Golgi.', '''<p><b>Explicación del dibujo de arriba.</b> A la izquierda, el aparato de Golgi (la red <i>trans</i> del Golgi es la cara de salida). <b>Arriba, la secreción constitutiva:</b> salen vesículas con lípidos y proteínas nuevas de la membrana y proteínas solubles, y se funden sin regulación («fusión de membrana no regulada»). <b>Abajo, la secreción regulada:</b> las vesículas secretoras guardan sus proteínas y otras sustancias y esperan; cuando una señal (una hormona o un neurotransmisor) llega a la célula, la transducción de la señal dispara la «fusión de membrana regulada».</p>'''))

# =====================================================================================
A('<h2>2.LAS VESÍCULAS SECRETORAS</h2>\n')
A('''<h3>Tipos: vesículas claras y vesículas densas</h3>
<p>Clásicamente se han clasificado en <b>vesículas claras</b> y <b>vesículas densas</b> (o de núcleo denso), por su aspecto al microscopio electrónico: las claras se ven vacías y las densas tienen el centro oscuro. En las fotos de la diapositiva se ve un terminal presináptico lleno de vesículas sinápticas claras y mitocondrias, con sus zonas activas frente a la célula postsináptica (a), y otro terminal con muchas vesículas de núcleo denso (b).</p>
<table class="tb"><tr><th>Categoría</th><th>Claras</th><th>Densas</th></tr>
<tr><td>Contenido</td><td>acetilcolina, aminoácidos (glutámico, aspártico), GABA, glicina</td><td>aminas (noradrenalina, dopamina, serotonina), péptidos</td></tr>
<tr><td>Diámetro</td><td>50–60 nm</td><td>100–150 nm</td></tr>
<tr><td>Lugar de síntesis</td><td>botón sináptico</td><td>soma</td></tr>
<tr><td>Lugar de fusión</td><td>zona activa</td><td>difuso</td></tr>
<tr><td>Tipo de sinapsis</td><td>rápida</td><td>lenta</td></tr></table>
<p>Encaja con los temas 15 y 16: las claras llevan los neurotransmisores pequeños, que se hacen en el terminal, y se funden en la zona activa, junto a los canales de Ca²⁺ (respuesta rápida). Las densas llevan péptidos, que se hacen en el soma, y se funden en cualquier punto (respuesta lenta).</p>
''')
A(fig(F.fig_claras_densas(), 'Un terminal con los dos tipos de vesícula: las claras, pequeñas y ancladas en la zona activa, y las densas, grandes, de centro oscuro y repartidas por el terminal.'))
A('''<h3>Componentes de las vesículas</h3>
<p><b>Componentes internos:</b> neurotransmisor, <b>ATP, GTP, Ca²⁺</b>, <b>pH ácido</b> y una <b>matriz de proteoglicanos</b>.</p>
<p><b>Para qué sirve la matriz.</b> Dentro de la vesícula hay muchísimo neurotransmisor en muy poco volumen; suelto, crearía una presión osmótica enorme y entraría agua. Por eso:</p>
<ul>
<li>los restos glucídicos de los proteoglicanos están <b>cargados negativamente</b>, y a ellos se unen los restos <b>cargados positivamente</b> de los neurotransmisores;</li>
<li>esto, con el Ca²⁺ y en un medio ácido, hace que el proteoglicano <b>se pliegue</b> y empaquete el neurotransmisor;</li>
<li>de esta forma <b>se evita el aumento de la presión osmótica</b>, que depende de las partículas libres.</li>
</ul>
<p><b>Proteínas de la membrana vesicular:</b></p>
<ul>
<li><b>De transporte</b>, para llenar la vesícula: la <b>bomba de protones V-ATPasa</b> mete H⁺ gastando ATP y acidifica la vesícula; el <b>transportador de catecolaminas</b> (en general, de neurotransmisor) mete el neurotransmisor sacando H⁺, aprovechando ese gradiente; y están el <b>transportador de ATP</b> y el <b>transportador de Ca²⁺</b>.</li>
<li><b>De unión al citoesqueleto</b>, como la <b>sinapsina</b>.</li>
<li><b>De ensamblaje a la membrana presináptica</b>, como la <b>sinaptobrevina</b>.</li>
</ul>
''')
A(figx(F.fig_vesicula_dentro(), 'Una vesícula por dentro, con sus transportadores y su matriz.', '''<p><b>Explicación del dibujo de arriba.</b> A la izquierda, la bomba de protones V-ATPasa gasta ATP (sale ADP + P<sub>i</sub>) y mete 2 H⁺. Arriba, el transportador de catecolaminas (CA) mete una catecolamina y saca un H⁺; dentro, la catecolamina capta un H⁺ (CAH⁺, cargada positivamente) y se pega al proteoglicano. A la derecha, el transportador de ATP; abajo, el transportador de Ca²⁺. Las líneas onduladas del centro son la matriz de proteoglicanos, con sus cargas negativas.</p>'''))

# =====================================================================================
A('<h2>3.LA EXOCITOSIS: ASPECTOS BIOFÍSICOS Y MOLECULARES</h2>\n')
A('''<h3>La fusión lipídica</h3>
<p>La fusión de la vesícula con la membrana plasmática debe hacerse <b>manteniendo la integridad de la membrana plasmática</b>, de forma que no haya comunicación entre los medios intra y extracelular. Por eso va por etapas:</p>
<ol>
<li><b>Reposo:</b> la vesícula está separada de la membrana.</li>
<li><b>Aposición:</b> se acerca hasta casi tocarla.</li>
<li><b>Hemifusión:</b> se funden solo las dos hojas que se tocan (las que dan al citosol). Las otras dos siguen separadas: todavía no hay comunicación.</li>
<li><b>Fusión (poro de fusión):</b> se funden las otras hojas y se abre un canal pequeño entre el interior de la vesícula y el exterior.</li>
<li><b>Fusión completa (dilatación del poro):</b> el poro se ensancha y la vesícula se aplana en la membrana.</li>
</ol>
<p><b>No es fácil.</b> La fusión artificial se facilita con una composición muy parecida de las dos membranas y una concentración de Ca²⁺ alta, y aun así es <b>unas 1000 veces más lenta</b> que en la célula. Por eso hace falta una maquinaria de proteínas.</p>
''')
A(figx(F.fig_fusion_lipidica(), 'Las etapas de la fusión lipídica.', '''<p><b>Explicación del dibujo de arriba.</b> Cada membrana se dibuja con sus dos hojas: en rojo, la que da al exterior (o al interior de la vesícula); en azul, la que da al citosol. En la hemifusión solo se han unido las hojas azules; en la fusión se abre el poro y el contenido sale sin que el citosol toque el exterior. La quinta etapa, la fusión completa, es ese poro dilatado del todo.</p>'''))

A('''<h3>Grupos de vesículas</h3>
<ul>
<li><b>De reserva:</b> esperando para aproximarse a la membrana, unidas al citoesqueleto (a la actina) por la sinapsina.</li>
<li><b>Ancladas a la membrana</b> (listas para fundirse): las que están junto a la membrana plasmática, en la zona activa.</li>
</ul>
<p>(Dicho en clase: «en el terminal presináptico hay tres tipos de vesículas: una que está de reserva, unida al citoesqueleto, y otras que están ancladas a la membrana».)</p>
<p><b>El tráfico entre un grupo y otro lo regulan las sinapsinas:</b></p>
<ol>
<li>Al entrar el Ca²⁺, forma un complejo con la <b>calmodulina</b>.</li>
<li>El complejo activa a la <b>proteína quinasa II dependiente de Ca²⁺ y calmodulina</b> (CaMKII).</li>
<li>La CaMKII <b>fosforila a la sinapsina</b>, y la sinapsina <b>se suelta de la actina</b>: la vesícula queda libre para ir a la membrana.</li>
</ol>
''')
A(figx(F.fig_sinapsina(), 'Los dos grupos de vesículas y la cascada que suelta las de reserva.', '''<p><b>Explicación del dibujo de arriba.</b> Arriba, las vesículas de reserva, sujetas a los filamentos de actina por la sinapsina (bolitas amarillas). Abajo, las ancladas en la zona activa, junto a los canales de Ca²⁺. A la derecha, la cascada: Ca²⁺ + calmodulina → activa la CaMKII → fosforila la sinapsina → la sinapsina suelta la vesícula.</p>
<p>El dibujo de la diapositiva sigue a una vesícula en <b>seis pasos</b>: (1) de reserva, unida a la actina por la sinapsina I; (2) anclada, en su sitio de anclaje junto a un canal de calcio; (3) con el canal de calcio abierto, se forma el complejo de fusión; (4) vesícula exocítica, que se abre y queda fusionada con la membrana; (5) vesícula endocítica, que se recupera; (6) vesícula reformada, que vuelve a la reserva.</p>'''))

A('''<h3>El sistema de atraque y la zona activa</h3>
<p>La <b>zona activa</b> es la parte de la membrana presináptica donde se funden las vesículas. Al fondo están las vesículas de reserva, unidas a filamentos; junto a la membrana, las vesículas preparadas (<i>primed</i>), sujetas por <b>proteínas de anclaje</b> justo encima de los <b>canales de Ca²⁺</b>.</p>
<p><b>Las proteínas del sistema de atraque:</b></p>
<ul>
<li><b>Proteínas SNARE</b>, el núcleo de la fusión: en la vesícula, la <b>sinaptobrevina</b> (o VAMP), una v-SNARE; en la membrana, la <b>sintaxina</b> y la <b>SNAP-25</b>, t-SNARE.</li>
<li><b>Sinaptotagmina</b>, en la vesícula: el <b>sensor de Ca²⁺</b>, con dos dominios que lo unen (C2A y C2B).</li>
<li><b>Proteínas que ayudan:</b> <b>Rab3 y Rab27</b> (unidas a GTP), <b>RIM</b>, <b>RIM-BP</b> y <b>Munc13</b>, que llevan la vesícula y la colocan junto al canal de Ca²⁺; <b>Munc18</b>, que sujeta a la sintaxina; y la <b>complexina</b>, que frena el complejo SNARE hasta que llega el Ca²⁺.</li>
<li>En la vesícula está también su <b>transportador de neurotransmisor</b>.</li>
</ul>
<p><b>Las siglas:</b> NSF, factor sensible a N-etilmaleimida (<i>N-ethylmaleimide-sensitive factor</i>); SNAP, proteína soluble de unión a NSF (<i>soluble NSF attachment protein</i>); SNARE, receptores de SNAP (<i>SNAP receptors</i>); SNAP-25, proteína asociada al sinaptosoma de 25 kDa (no es lo mismo que la SNAP soluble).</p>
''')
A(figx(F.fig_atraque(), 'El sistema de atraque en la zona activa.', '''<p><b>Explicación del dibujo de arriba.</b> Arriba, la vesícula; abajo, la membrana del terminal. La sinaptobrevina (rojo) baja de la vesícula y se enrolla con la sintaxina (amarillo) y la SNAP-25 (verde) de la membrana. La sinaptotagmina (azul, con C2A y C2B) espera el Ca²⁺ que entrará por el canal de Ca²⁺ voltaje-dependiente de al lado. Rab3 y RIM llevan la vesícula a la zona activa, y Munc18 y la complexina sujetan el complejo.</p>'''))

A('''<h3>El proceso de fusión de las membranas</h3>
<p><b>La idea, dicha en clase:</b> «cuando entra calcio, hay una proteína en la membrana que se llama sinaptotagmina que capta el calcio y cambia su configuración, y este cambio hace que la vesícula salga del complejo que se había formado y permite que la vesícula se una, membrana con membrana, y se produzca la liberación del neurotransmisor».</p>
<p><b>Paso a paso</b> (los recuadros del ciclo de la diapositiva):</p>
<ol>
<li><b>Atraque:</b> la vesícula, con sinaptotagmina y sinaptobrevina (v-SNARE), atraca en la zona activa cerca de la SNAP-25 y la sintaxina-1 (t-SNARE).</li>
<li><b>Estadio cebador 1:</b> las proteínas SM (como Munc18) hacen de abrazadera y unen la v-SNARE con las t-SNARE: se forma el <b>complejo trans-SNARE</b>, un complejo ternario que se cierra como una cremallera y acerca las membranas.</li>
<li><b>Estadio cebador 2:</b> la <b>complexina</b> se agarra fuerte al complejo trans-SNARE y lo deja preparado para la sinaptotagmina.</li>
<li><b>Apertura del poro:</b> entra Ca²⁺ y se une a la <b>sinaptotagmina</b>, que desplaza a la complexina y se une al complejo SNARE y a los fosfolípidos: las membranas se funden y se forma el <b>poro de fusión</b>.</li>
<li><b>Conclusión de la fusión:</b> la bomba Ca²⁺ ATPasa de membrana (PMCA) expulsa el Ca²⁺ y la mitocondria lo capta, así que el Ca²⁺ baja rápido; la sinaptotagmina se suelta, y la <b>α-SNAP</b> y la <b>NSF</b> (una ATPasa) desmontan el complejo SNARE gastando ATP.</li>
<li><b>Reciclaje:</b> la sinaptobrevina vuelve con la endocitosis de la membrana vesicular; la sintaxina y la SNAP-25 quedan disponibles para otra fusión.</li>
</ol>
''')
A(figx(F.fig_ciclo_snare(), 'El ciclo del complejo SNARE.', '''<p><b>Explicación del dibujo de arriba.</b> 1: la sinaptobrevina (rojo) de la vesícula se acerca a la sintaxina (amarillo) y la SNAP-25 (verde) de la membrana. 2: se enrollan y acercan las dos membranas. 3: entra Ca²⁺, la sinaptotagmina lo une y se abre el poro de fusión. 4: la NSF y la α-SNAP desmontan el complejo gastando ATP.</p>'''))
A('''<p><b>El complejo de fusión SNARE</b> es: <b>sinaptobrevina</b> (vesícula) + <b>sintaxina y SNAP-25</b> (membrana), enrolladas en un haz de cuatro hélices (una de la sinaptobrevina, una de la sintaxina y dos de la SNAP-25). Su importancia se ve con las <b>toxinas botulínicas</b> (BoNT) y la <b>toxina tetánica</b> (TeNT), proteasas bacterianas que cortan una SNARE: sin complejo SNARE no hay fusión y el terminal deja de liberar neurotransmisor.</p>
''')
A(figx(F.fig_toxinas(), 'El complejo SNARE estirado y los sitios que cortan las toxinas.', '''<p><b>Explicación del dibujo de arriba.</b> Arriba, la membrana de la vesícula; abajo, la membrana plasmática; entre ellas, las cuatro hélices enrolladas. Las marcas son los cortes de cada toxina: la tetánica y las botulínicas B, D, F y G cortan la sinaptobrevina; las botulínicas A y E, la SNAP-25; la botulínica C, la sintaxina. (Ampliación: la botulínica, en la placa motora, impide liberar acetilcolina y paraliza el músculo; la tetánica bloquea interneuronas inhibidoras y produce contracturas.)</p>'''))

A('''<h3>Reciclaje de vesículas</h3>
<p>Una vez fundidas, la membrana de las vesículas vuelve al citoplasma mediante <b>endocitosis</b>, en la que participan las <b>clatrinas</b>: forman una <b>vacuola endocítica</b> y finalmente una <b>vesícula intracelular</b>. Esa vesícula pasa por los <b>endosomas</b> y se vuelve a llenar; las densas, con péptidos, se forman de nuevo en el <b>aparato de Golgi</b>.</p>
''')
A(figx(F.fig_reciclaje(), 'El ciclo de las vesículas.', '''<p><b>Explicación del dibujo de arriba</b> (igual que el de la diapositiva): <b>anclaje</b> (<i>docking</i>) en la membrana → <b>preparación</b> (<i>priming</i>, gasta ATP) → <b>fusión y exocitosis</b> (al entrar Ca²⁺, se dice que hacen falta unos 4 Ca²⁺) → <b>endocitosis</b> con clatrina → la vesícula vuelve a meter H⁺ y recaptar neurotransmisor (<i>NT uptake</i>), directamente o tras fundirse con un <b>endosoma temprano</b> del que brota (<i>budding</i>) una vesícula nueva → vuelve al conjunto de reserva. En la diapositiva, una flecha de puntos va directa de la fusión a la recarga: es la vesícula que no llega a aplanarse (la fusión reversible del final del tema).</p>'''))

# =====================================================================================
A('<h2>4.TÉCNICAS PARA MEDIR LA ACTIVIDAD SECRETORA</h2>\n')
A(f'''<h3>Antes de empezar: la base eléctrica, desde cero</h3>
<p>Todo este apartado mide la secreción con <b>corrientes eléctricas</b>. Para entender las gráficas hacen falta cinco ideas de los temas 10 y 11. Van una a una.</p>
<p><b>Idea 1. Corriente y voltaje.</b> Una <b>corriente</b> es carga eléctrica que se mueve; en la célula, la llevan los <b>iones</b> (Na⁺, K⁺, Ca²⁺, Cl⁻). El <b>voltaje</b> (potencial de membrana) es la diferencia de carga entre el lado de dentro y el de fuera: en reposo, dentro hay más carga negativa, y por eso vale unos −60 o −70 mV. <b>Despolarizar</b> es hacer el interior menos negativo (por ejemplo, de −60 a −50 mV).</p>
<p><b>Idea 2. La membrana es un condensador.</b> Un condensador son dos placas que conducen, separadas por un aislante. En la membrana, las dos «placas» son el líquido de fuera y el citoplasma (los dos llenos de iones, conducen), y el aislante son las colas de los lípidos de la bicapa, por donde los iones no pasan.</p>
''')
A(figx(T10.fig_condensador(), 'La membrana funciona como un condensador de placas (dibujo del tema 10).', f'''<p><b>Explicación de los dos dibujos de arriba.</b> A la izquierda, un condensador: dos placas de superficie S separadas una distancia d por un aislante; en una se acumulan cargas + y en la otra cargas −. A la derecha, la membrana: la solución extracelular y el citoplasma hacen de placas, y las colas de los lípidos (unos 4 nm de grosor) hacen de aislante. La carga que guarda un condensador es proporcional a su <b>capacidad</b> (C) y al voltaje:</p>
<div class="formula">Q = C · V &nbsp;&nbsp;&nbsp;&nbsp; C = ε · {FR('S', 'd')}</div>
<p>En la segunda fórmula, ε es una constante del aislante y d es el grosor de la bicapa: los dos son iguales en todas las membranas. Así que lo único que cambia la capacidad es la <b>superficie</b> (S): <b>a más membrana, más capacidad</b>. En números, unos <b>10 fF por cada µm²</b> de membrana (fF, femtofaradios, la unidad de capacidad). Esta es la clave de todo el apartado.</p>'''))
A(f'''<p><b>Idea 3. La corriente capacitativa.</b> Cuando el voltaje cambia, la carga guardada en el condensador tiene que cambiar (Q = C · V). Para eso llegan cargas a un lado de la membrana y se van cargas del otro: eso es una corriente, aunque <b>ningún ion atraviesa la bicapa</b>. Se llama <b>corriente capacitativa</b> (I<sub>c</sub>). La corriente es la derivada de la carga respecto al tiempo, así que:</p>
<div class="formula">I<sub>c</sub> = C<sub>m</sub> · {FR('dV', 'dt')}</div>
<p>{FR('dV', 'dt')} es «lo rápido que cambia el voltaje». En clase se resumió así: <b>la corriente capacitativa es mayor cuanto más rápido cambia el voltaje</b>, y si el voltaje no cambia, no hay corriente capacitativa.</p>
''')
A(figx(T10.fig_ic() + T10c.fig_dvdt(), 'Cómo circula la corriente capacitativa y de qué depende (dibujos del tema 10).', '''<p><b>Explicación de los dibujos de arriba.</b> <b>Arriba:</b> (1) en reposo, la membrana tiene cargas + fuera y − dentro. (2) Se meten cargas + por dentro: se acumulan en la cara interna y, al otro lado, otras tantas cargas + se van de la cara externa. (3) Queda menos carga separada: el voltaje ha cambiado (se ha despolarizado). Ningún ion ha cruzado la bicapa, pero ha circulado corriente a los dos lados: eso es la I<sub>c</sub>.</p>
<p><b>Abajo,</b> tres casos; en cada uno, arriba el voltaje (V) y debajo la corriente capacitativa (I<sub>c</sub>), frente al tiempo. Si V no cambia, I<sub>c</sub> = 0. Si V sube despacio, I<sub>c</sub> es pequeña. Si V sube deprisa, I<sub>c</sub> es grande. No depende de cuánto voltaje hay, sino de lo rápido que cambia.</p>'''))
A(f'''<p><b>Idea 4. La corriente iónica.</b> El otro camino son los <b>canales iónicos</b>, por los que los iones sí cruzan la membrana: es la <b>corriente iónica</b> (I<sub>i</sub>), también llamada resistiva. Sigue la <b>ley de Ohm</b>: los canales hacen de resistencia (R<sub>m</sub>), y la corriente dura <b>todo el tiempo</b> que se mantenga el voltaje distinto:</p>
<div class="formula">I<sub>i</sub> = {FR('ΔV', 'R<sub>m</sub>')}</div>
<p>Con un cambio pequeño de voltaje solo pasa corriente por los canales que ya estaban abiertos en reposo: la <b>corriente de fuga</b>, pequeña. Con un cambio grande se abren además canales voltaje-dependientes (de Na⁺ y de K⁺) y la corriente iónica es grande.</p>
<p>La corriente total de la membrana es la suma de los dos caminos, el de los canales y el del condensador:</p>
<div class="formula">I<sub>m</sub> = I<sub>i</sub> + I<sub>c</sub> = {FR('ΔV', 'R<sub>m</sub>')} + C<sub>m</sub> · {FR('dV', 'dt')}</div>
<p><b>Idea 5. La fijación de voltaje (voltage clamp, patch clamp).</b> Con una pipeta pegada a la célula (tema 11), el investigador <b>impone el voltaje que quiere</b>, normalmente un salto brusco (un «pulso cuadrado»), y el aparato <b>mide la corriente</b> que tiene que meter para mantener ese voltaje. Por eso estas gráficas siempre tienen dos partes: <b>arriba, el voltaje que se impone</b> (lo que yo decido), y <b>abajo, la corriente que se mide</b> (lo que hace la célula). El convenio: la corriente hacia arriba es corriente que <b>sale</b> de la célula (cargas + hacia fuera) y hacia abajo, corriente que <b>entra</b>.</p>
<h3>Medida de la capacidad de la membrana</h3>
<p>Se mide con una variante del <b>patch clamp</b> en la que, en lugar de medir la corriente resistiva (iónica), se mide la <b>corriente capacitativa</b>, y de ella se saca C<sub>m</sub>. La gráfica de la diapositiva junta todo lo de arriba:</p>
''')
A(figx(F.fig_cap_corrientes(), 'Corriente capacitativa y corriente iónica con un pulso pequeño y con uno grande.', '''<p><b>Explicación de las gráficas de arriba.</b> En cada caso, arriba el voltaje que se impone y debajo la corriente medida (hacia arriba sale, hacia abajo entra); eje horizontal, tiempo (milisegundos). Se lee de izquierda a derecha:</p>
<p><b>Despolarización pequeña</b> (de −60 a −50 mV; es el ejemplo que se explicó en clase en el tema 11):</p>
<ol>
<li><b>Antes del pulso:</b> el voltaje está quieto en −60 mV; la corriente es cero.</li>
<li><b>Justo al subir a −50 mV:</b> el voltaje cambia de golpe, así que {FR('dV', 'dt')} es enorme durante un instante: aparece un <b>pico</b> hacia arriba, la I<sub>c</sub>. Es el condensador cargándose. Dura muy poco y cae enseguida, porque en cuanto el voltaje llega a −50 mV deja de cambiar.</li>
<li><b>Durante el pulso:</b> el voltaje está quieto en −50 mV; ya no hay corriente capacitativa. Solo queda una línea un poco por encima de cero: la <b>corriente iónica de fuga</b> (I<sub>i</sub>, ley de Ohm). Es pequeña porque 10 mV no abren canales voltaje-dependientes.</li>
<li><b>Al volver a −60 mV:</b> el voltaje vuelve a cambiar de golpe, ahora hacia abajo: otro pico de I<sub>c</sub>, <b>en sentido contrario</b> (el condensador se descarga y «devuelve» la carga). La fuga desaparece.</li>
</ol>
<p>Esta es la situación ideal para medir la capacidad: casi todo lo que se ve es capacitativo. Cuanto más grande es el pico (en realidad, la carga que lleva, el área del pico), más capacidad tiene la membrana, es decir, más superficie.</p>
'''))
A(f'''<p><b>Despolarización grande</b> (de −60 a 0 mV): el principio es igual, un pico capacitativo. Pero ahora 60 mV sí abren canales voltaje-dependientes, y la corriente iónica es grande: primero <b>entra Na⁺</b> (la curva baja) y luego <b>sale K⁺</b> (sube y se queda arriba). A la derecha están separadas: la corriente de K⁺ se mide añadiendo <b>tetrodotoxina (TTX)</b>, que bloquea los canales de Na⁺, y la de Na⁺ añadiendo <b>tetraetilamonio (TEA)</b>, que bloquea los de K⁺ (tema 11). Cuando lo que se quiere es estudiar canales, la capacitativa y la fuga «estorban» y se restan en el ordenador (tema 11); aquí es al revés: lo que interesa es la capacitativa.</p>''')
A(f'''<p><b>Por qué la capacidad mide la secreción.</b> Vuelve a la idea 2: C = ε · {FR('S', 'd')}, con ε y d constantes, así que hay una <b>relación directa entre la superficie de la membrana y su capacidad</b> (unos <b>10 fF por µm²</b>). Cuando una vesícula se funde con la membrana plasmática, su membrana pasa a formar parte de la de la célula: la superficie crece y la capacidad sube <b>un escalón</b>. Midiendo la capacidad cada poco tiempo se «cuentan» las vesículas que se funden. Y si después la célula recupera membrana por endocitosis, la capacidad baja.</p>
<p><b>Cómo se mide en la práctica</b> (Ampliación, no dicho en clase): se aplican cambios de voltaje pequeños y rápidos, que no abren canales, y se mide el tamaño de la corriente capacitativa que producen; como I<sub>c</sub> = C<sub>m</sub> · {FR('dV', 'dt')}, conociendo la corriente y lo rápido que cambia el voltaje se despeja C<sub>m</sub>.</p>
''')
A('''<h3>Medida de la secreción: voltametría y amperometría</h3>
<p><b>La base.</b> <b>Oxidar</b> una molécula es quitarle electrones. Algunos neurotransmisores se oxidan con facilidad si se les pone delante un electrodo con un voltaje positivo suficiente: cada molécula que toca la punta le cede sus electrones, y esos electrones que entran en el electrodo son una corriente que se puede medir. <b>Cuantas más moléculas llegan por segundo, más corriente.</b> Las moléculas que mejor se detectan son las <b>catecolaminas</b> (adrenalina, noradrenalina, dopamina) y las <b>indolaminas</b> (serotonina).</p>
<p>Estas técnicas sirven para estudiar la <b>dinámica de la secreción celular</b> y se basan en el <b>potencial de oxidación del neurotransmisor</b> (el voltaje al que se oxida, propio de cada sustancia):</p>
<ul>
<li><b>Voltametría:</b> mediante <b>rampas de voltaje</b> (el voltaje del electrodo se va subiendo y bajando) se obtienen los <b>picos de reducción y oxidación</b>: cada sustancia da su pico a su voltaje, así que sirve para <b>identificar qué sustancia</b> es.</li>
<li><b>Amperometría:</b> se aplica un <b>voltaje constante</b> al electrodo, suficiente para oxidar la sustancia. La corriente indica el <b>número de moléculas que se está oxidando</b> en cada momento. Cuando una vesícula suelta su contenido junto al electrodo llega de golpe un «paquete» de moléculas: la corriente da una <b>espiga</b>. Cada espiga es una vesícula.</li>
</ul>
''')
A(figx(F.fig_montajes(), 'Aplicaciones de la técnica de fijación de voltaje.', '''<p><b>Explicación del dibujo de arriba.</b> Los dos montajes usan el mismo tipo de amplificador (FBA, con su resistencia de retroalimentación, que es el aparato que mantiene el voltaje y mide la corriente I). <b>Arriba</b>, una pipeta de patch clamp pegada a la célula: mide las <b>corrientes transmembrana</b>, las que cruzan la membrana (y de la capacitativa se saca la capacidad). <b>Abajo</b>, un electrodo de fibra de carbono pegado por fuera a la célula: no mide lo que cruza la membrana, sino las <b>corrientes de amperometría</b>, las que dan las moléculas liberadas (puntitos) al oxidarse en su punta. Se pueden usar los dos a la vez en la misma célula.</p>'''))
A(figx(F.fig_cap_secrecion(), 'Capacidad y liberación medidas a la vez en una célula.', '''<p><b>Explicación de las gráficas de arriba.</b> En la diapositiva, A son dos fotos de la célula con la pipeta, antes y después de estimularla. En B y C hay dos registros a la vez: <b>arriba, la capacidad</b> (medida con la pipeta: cuánta membrana tiene la célula) y <b>abajo, la amperometría</b> (medida con el electrodo de carbono: cuánta serotonina sale). El eje horizontal es el tiempo.</p>
<ul>
<li><b>B (escala de segundos):</b> al estimular, la capacidad sube unos 10 pF y se queda arriba: se ha añadido mucha membrana, la de muchas vesículas. Abajo, la serotonina sube y baja en la misma ventana de tiempo (unos 20 s). Las dos cosas van juntas: la membrana que se añade es la de las vesículas que han soltado serotonina.</li>
<li><b>C (el mismo registro, ampliado):</b> arriba, la capacidad no sube en rampa, sino a <b>escalones</b> de unos 100 fF; abajo, la amperometría da una <b>espiga</b> (unos 100 pA) justo en cada escalón. Cada escalón con su espiga es <b>una vesícula</b> fundiéndose: el escalón es su membrana que se suma (capacidad) y la espiga es su contenido que sale (amperometría).</li>
</ul>'''))
A(f'''<h3>El poro de fusión</h3>
<p>Cuando una vesícula se funde con la membrana, se obtiene una <b>secreción inicial que luego aumenta</b>. Se debe a que primero se forma una conexión entre el interior de la vesícula y el exterior celular, el <b>poro de fusión</b>, un canal estrecho. Una vez establecido, se empieza a liberar la sustancia, poco a poco porque el poro es estrecho.</p>
<p><b>La base para medir el poro.</b> El poro es un camino por el que pasan iones entre la vesícula y el exterior, así que se comporta como una <b>resistencia</b>: cuanto más estrecho, más resistencia. La <b>conductancia</b> es lo contrario de la resistencia (lo fácil que es pasar), y se mide en siemens (pS):</p>
<div class="formula">G = {FR('1', 'R')}</div>
<p>Así, un poro más ancho tiene más conductancia. La conductancia del poro se mide analizando la <b>impedancia</b> de la membrana (la impedancia es la «resistencia» que opone un circuito con condensadores a una corriente que cambia). Lo que se ve es que la conductancia parte de un valor inicial que se alcanza <b>de forma abrupta</b> (el poro se abre de golpe), y luego el poro <b>se va dilatando</b> hasta quedar totalmente expandido. Al expandirse, todo el material de la vesícula sale al exterior.</p>
''')
A(figx(F.fig_poro_diapo(), 'El poro de fusión: sus tres estados y cómo se mide.', '''<p><b>Explicación de las gráficas de arriba.</b></p>
<ul>
<li><b>Arriba a la izquierda,</b> los tres estados: (1) poro cerrado, la vesícula está pegada pero no comunicada; (2) poro abierto, estrecho, sale un poco de serotonina; (3) fusión completa, sale todo.</li>
<li><b>Arriba a la derecha,</b> la amperometría (eje vertical, corriente: cuánta serotonina llega al electrodo; horizontal, tiempo). Primero un escalón bajo y ondulado, el <b>«pie»</b> (<i>foot</i>): es lo poco que sale por el poro estrecho (estado 2). Luego una espiga grande: la <b>fusión completa</b> (estado 3), cuando sale todo de golpe.</li>
</ul>'''))
A(f'''<p><b>Sigue la explicación de las gráficas de arriba.</b></p>
<ul>
<li><b>Abajo a la izquierda,</b> lo que ve la pipeta. El circuito de la diapositiva (A) tiene la membrana de la célula (C<sub>m</sub>), la membrana de la vesícula (C<sub>g</sub>) y, entre ellas, la resistencia del poro (r<sub>p</sub>). Mientras el poro está cerrado, la vesícula no cuenta. Al abrirse, su membrana queda conectada: C<sub>m</sub> sube un escalón (unos 0,1 pF) y aparece un pico de corriente (unos 10 pA), que es la membrana de la vesícula cargándose a través del poro; todo en unos 2 ms.</li>
<li><b>Abajo a la derecha,</b> eje horizontal en ms. La <b>línea</b> es la conductancia del poro (eje de la izquierda): salta de golpe desde cero (en la diapositiva, unos 500 pS: el poro se ha abierto) y luego sigue subiendo con ruido. Los <b>puntos</b> son el diámetro del poro calculado a partir de la conductancia (eje de la derecha, en nm): crece de 1–2 nm hasta unos 7 nm en 10 ms. Más conductancia = poro más ancho: el poro se dilata.</li>
</ul>''')
A('''<h3>Fusión completa y fusión reversible</h3>
<p>El poro también puede <b>cerrarse sin que se produzca la fusión completa</b>, originando una <b>fusión reversible</b>. Así una vesícula puede fusionarse <b>muchas veces</b> sin tener que ser sustituida por otra nueva.</p>
''')
A(figx(F.fig_flicker(), 'Parpadeo del poro con y sin fusión completa.', '''<p><b>Explicación de las gráficas de arriba.</b> En cada caso, arriba la liberación de serotonina (amperometría: cuánta sale) y abajo la superficie de la célula (capacidad: si la vesícula está conectada o no); eje horizontal, tiempo. Recuerda: cuando el poro se abre, la membrana de la vesícula «cuenta» y la capacidad sube; cuando se cierra, la vesícula se desconecta y la capacidad vuelve a bajar.</p>
<ul>
<li><b>Izquierda, fusión con parpadeo</b> (<i>flickering fusion</i>): la capacidad sube y baja varias veces, como un escalón que se enciende y se apaga: el poro se abre y se cierra (apertura reversible). Mientras, arriba sale el pie (poco a poco). Al final el poro se dilata, la capacidad se queda arriba y sale la espiga de la fusión completa.</li>
<li><b>Derecha, parpadeo aislado</b> (<i>stand-alone flicker</i>): la capacidad parpadea igual, pero al final vuelve a su valor inicial; arriba solo hay pie y no hay espiga. Es la fusión reversible: la vesícula suelta parte de su contenido, se cierra y se separa entera.</li>
</ul>'''))
A(figx(F.fig_beso_escape(), 'Fusión y colapso frente a fusión por «beso y escape».', '''<p><b>Explicación del dibujo de arriba.</b> Las vesículas maduran por estados hasta adquirir la capacidad de fundirse: «ensamblada», «programada», «montada» y <b>armada</b> (las comillas y los interrogantes de la diapositiva indican que estos pasos no se conocen bien). Las armadas forman el conjunto <b>«fácilmente liberable»</b>. Con el Ca²⁺, <b>¡fuego!</b>: la vesícula se funde. Después hay dos caminos:</p>
<ul>
<li><b>Fusión y colapso</b> (morado): la vesícula se aplana en la membrana y se recupera por endocitosis, como vesícula recubierta, que va al conjunto «de reciclaje» y de ahí al «de reserva».</li>
<li><b>Fusión por «beso y escape»</b> (verde): «beso… ¡escape!», el poro se cierra, la vesícula se separa entera y vuelve a estar lista enseguida. Es la fusión reversible.</li>
</ul>'''))

# =====================================================================================
A('<h2>5.LO QUE HAY QUE LLEVAR SABIDO</h2>\n')
A('''<ul>
<li>Secreción <b>constitutiva</b> (renueva la membrana plasmática, sin señal) y <b>regulada</b> (hormonas y neurotransmisores, con señal). Lipofílicas por difusión; hidrofílicas por fusión vesicular.</li>
<li>Vesículas <b>claras</b> (50–60 nm; acetilcolina, glutámico, aspártico, GABA, glicina; botón; zona activa; rápidas) y <b>densas</b> (100–150 nm; aminas y péptidos; soma; difuso; lentas).</li>
<li>Dentro: neurotransmisor, ATP, GTP, Ca²⁺, pH ácido y matriz de proteoglicanos (−) que une el neurotransmisor (+), se pliega con Ca²⁺ y pH ácido y evita la presión osmótica. Membrana: transporte (V-ATPasa, transportadores de catecolaminas, ATP y Ca²⁺), unión al citoesqueleto (sinapsina), ensamblaje (sinaptobrevina).</li>
</ul>
<ul>
<li>Fusión lipídica sin comunicar los medios: reposo → aposición → hemifusión → poro de fusión → fusión completa. Artificialmente, unas 1000 veces más lenta.</li>
<li>Vesículas de reserva (actina, sinapsina) y ancladas. Ca²⁺ → calmodulina → CaMKII → fosforila la sinapsina → se suelta de la actina.</li>
<li>SNARE: sinaptobrevina (vesícula) + sintaxina y SNAP-25 (membrana). Sinaptotagmina: sensor de Ca²⁺ (C2A, C2B), desplaza a la complexina y abre el poro. Munc18 y complexina en los estadios cebadores. NSF (ATPasa) y α-SNAP desmontan el complejo. Toxinas botulínicas y tetánica cortan las SNARE.</li>
</ul>
<ul>
<li>Reciclaje: endocitosis con clatrina → vacuola endocítica → endosoma → vesícula intracelular (las densas, del Golgi).</li>
<li>Capacidad: patch clamp midiendo la corriente capacitativa; C = ε · S entre d, 10 fF por µm²; cada vesícula, un escalón.</li>
<li>Voltametría (rampas: picos de oxidación y reducción) y amperometría (voltaje fijo: corriente = moléculas oxidadas); catecolaminas e indolaminas. Cada espiga coincide con un escalón de capacidad.</li>
<li>Poro de fusión: «pie» y luego espiga; conductancia que aparece de golpe y se dilata. Fusión reversible (beso y escape): el poro se cierra sin fusión completa y la vesícula se reutiliza.</li>
</ul>
''')

html = head + '<body>\n\n' + ''.join(c) + '\n</body>\n</html>\n'
open(H, 'w').write(html)
print('ok', len(html))
