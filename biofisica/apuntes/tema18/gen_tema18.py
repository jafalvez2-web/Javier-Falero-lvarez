"""Genera tema18_apuntes.html (Tema 18: electrofisiología de las células secretoras). Después: fracciones.py y maquetar.py."""
import re
import figs_t18 as F

H = '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema18/tema18_apuntes.html'
MODELO = '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema13/tema13_apuntes.html'

m = open(MODELO).read()
head = m[:m.find('<body')]
head = re.sub(r'<title>.*?</title>', '<title>Tema 18 · Electrofisiología de las células secretoras</title>', head, flags=re.S)
head = re.sub(r'<script.*?</script>', '', head, flags=re.S)

def fig(svg, cap):
    return f'<figure>{svg}<figcaption>{cap}</figcaption></figure>\n'

c = []
A = c.append

A('''<h1>TEMA 18 : ELECTROFISIOLOGÍA DE<br>LAS CÉLULAS SECRETORAS</h1>
<hr class="regla"><div class="portada"><div class="curso">Biofísica · 2.º curso</div><div class="autor">Javier Falero Álvarez<br>Grado en Bioquímica · Universidad de Sevilla</div></div><div class="indice"><div class="tit">Índice</div><ol></ol></div>

<p>En el tema 17 se vio <b>cómo</b> se secreta: la vesícula, el complejo SNARE, la sinaptotagmina que detecta el Ca²⁺. En todos los casos la señal que dispara la fusión es una <b>subida del Ca²⁺ en el citosol</b>. Este tema responde a la pregunta siguiente: <b>¿de dónde sale ese Ca²⁺ y qué lo controla?</b> Y para eso hay que mirar la electrofisiología de la célula secretora: su potencial de membrana y sus canales.</p>
<p>El tema tiene tres partes:</p>
<ol>
<li><b>Clasificación biofísica</b> de las células secretoras: no excitables y excitables.</li>
<li><b>La secreción en las células no excitables</b>, donde el Ca²⁺ sale de los depósitos intracelulares.</li>
<li><b>El acoplamiento excitación-secreción en las células excitables</b>, con un ejemplo que se estudia a fondo: la <b>célula β del páncreas</b>, que libera insulina. Se verá su potencial de membrana, sus canales iónicos, en qué orden se activan sus conductancias y cómo cambia su Ca²⁺ intracelular.</li>
</ol>
''')

# =====================================================================================
A('<h2>1.CLASIFICACIÓN BIOFÍSICA DE LAS CÉLULAS SECRETORAS</h2>\n')
A('''<p>Desde el punto de vista biofísico, las células secretoras se dividen según cómo consiguen subir su Ca²⁺ citosólico:</p>
<ul>
<li><b>Células no excitables.</b> No generan potenciales de acción. El Ca²⁺ que dispara la secreción sale sobre todo de sus <b>almacenes intracelulares</b> (el retículo endoplásmico). Por ejemplo, muchas células de glándulas exocrinas (las acinares del páncreas o las de las glándulas salivales) o los mastocitos.</li>
<li><b>Células excitables.</b> Generan potenciales de acción, como una neurona. La despolarización abre <b>canales de Ca²⁺ voltaje-dependientes</b> de la membrana y el Ca²⁺ entra <b>desde fuera</b>. A esto se le llama <b>acoplamiento excitación-secreción</b>, porque la excitación eléctrica se acopla a la secreción.</li>
</ul>
''')

# =====================================================================================
A('<h2>2.SECRECIÓN EN CÉLULAS NO EXCITABLES</h2>\n')
A('''<p>En estas células hay dos ideas clave:</p>
<ul>
<li><b>El Ca²⁺ proviene de los almacenes intracelulares.</b> Es decir, del retículo endoplásmico, y no del exterior.</li>
<li><b>Suele participar, además del Ca²⁺, otro segundo mensajero.</b></li>
</ul>
<p><b>La cascada.</b> Es la que se vio en el tema 14 con los receptores acoplados a la proteína Gq:</p>
<ol>
<li>Un <b>primer mensajero</b> (una hormona o un neurotransmisor) se une a su receptor de siete segmentos transmembrana, que activa una <b>proteína Gq</b>.</li>
<li>La subunidad α de la proteína Gq, con GTP, activa la <b>fosfolipasa C</b>.</li>
<li>La fosfolipasa C rompe el PIP₂ de la membrana en dos segundos mensajeros: el <b>diacilglicerol</b> (DAG), que se queda en la membrana y activa la <b>proteína quinasa C</b>, y el <b>inositol trifosfato</b> (IP₃), que es soluble y viaja por el citosol.</li>
<li>El IP₃ se une al <b>receptor de IP₃</b> del retículo endoplásmico, que es un canal de Ca²⁺. El canal se abre y el Ca²⁺ almacenado sale al citosol.</li>
<li>La subida de Ca²⁺ dispara la fusión de las vesículas (con la misma maquinaria del tema 17), y la proteína quinasa C ayuda fosforilando proteínas de la secreción.</li>
</ol>
<p>Así, en estas células el potencial de membrana no es lo que manda: lo que manda es el primer mensajero que llega al receptor.</p>
''')
A(fig(F.fig_no_excitable(), 'Secreción en una célula no excitable. El primer mensajero activa la proteína Gq y la fosfolipasa C, que produce DAG e IP₃. El IP₃ abre el receptor de IP₃ del retículo endoplásmico, el Ca²⁺ sale al citosol y las vesículas se funden.'))

# =====================================================================================
A('<h2>3.ACOPLAMIENTO EXCITACIÓN-SECRECIÓN EN CÉLULAS EXCITABLES</h2>\n')
A('''<h3>Ejemplos representativos</h3>
<p>El ejemplo más conocido ya se ha estudiado: la <b>sinapsis</b>, tanto entre neuronas como entre neurona y músculo (la placa motora). Allí el potencial de acción llega al terminal, abre los canales de Ca²⁺ voltaje-dependientes, entra Ca²⁺ y se libera el neurotransmisor.</p>
<p>Pero el mismo mecanismo funciona en <b>células glandulares endocrinas</b>, que son excitables:</p>
<ul>
<li>las <b>células β del páncreas</b>, que secretan insulina;</li>
<li>las células de la <b>adenohipófisis</b> (hipófisis anterior), que secretan hormonas hipofisarias;</li>
<li>las células de la <b>médula de las glándulas suprarrenales</b> (células cromafines), que secretan adrenalina y noradrenalina. Son las que se usaban en el tema 17 para la amperometría.</li>
</ul>
<h3>La célula β pancreática</h3>
<p>Las células β están en los <b>islotes de Langerhans</b>, que son la parte endocrina del páncreas. En un islote hay varios tipos de células:</p>
<ul>
<li>las <b>células β</b>, las más abundantes, que secretan <b>insulina</b>;</li>
<li>las <b>células α</b>, que secretan <b>glucagón</b>, la hormona de acción contraria;</li>
<li>las <b>células δ</b>, que secretan somatostatina.</li>
</ul>
<p>La célula β secreta insulina <b>en respuesta a la concentración de glucosa en sangre</b>: cuando sube la glucosa (después de comer), libera insulina, que hace que los tejidos capten la glucosa y la glucemia baje. Además, la insulina actúa de forma paracrina sobre las células α del mismo islote e inhibe la liberación de glucagón: además de hacer lo suyo, frena la hormona que hace lo contrario.</p>
<p>Si las células β se destruyen (por un ataque autoinmune), no hay insulina: es la <b>diabetes tipo I</b>.</p>
<p>Lo interesante desde el punto de vista biofísico es que la célula β <b>«mide» la glucosa con su potencial de membrana</b>: es un sensor de glucosa que traduce una señal metabólica en una señal eléctrica. Se verá cómo.</p>
''')
A(fig(F.fig_islote(), 'Un islote de Langerhans. Las células β (insulina) son mayoría y ocupan el centro; las α (glucagón) y las δ (somatostatina) están más en la periferia. Un capilar recoge la insulina.'))

A('''<h3>Modificación del potencial de membrana con la glucosa en plasma</h3>
<p>Si se registra con un microelectrodo el potencial de membrana de una célula β y se va subiendo la glucosa del medio, se ve lo siguiente:</p>
<ul>
<li><b>Con glucosa baja</b> (por debajo de unos 5 mM) la célula está en reposo, hiperpolarizada, y no dispara.</li>
<li>Cuando la glucosa <b>supera una concentración umbral, de 5–7 mM</b>, aparecen unas <b>ondas lentas de despolarización</b> (mesetas) y, <b>superpuestas a ellas, ráfagas de potenciales de acción</b>. Entre ráfaga y ráfaga la célula vuelve a una fase silente.</li>
<li><b>Según aumenta la glucosa</b>, la célula se mantiene <b>más tiempo en la fase activa</b> de disparo: las ráfagas se hacen más largas y las fases silentes más cortas.</li>
<li>Con glucosa muy alta (por encima de unos 20 mM) el disparo se hace <b>continuo</b>.</li>
</ul>
<p><b>Lo importante:</b> las <b>ráfagas de potenciales coinciden con la secreción hormonal</b>. La célula libera insulina durante las fases activas, así que cuanta más glucosa, más tiempo en fase activa y más insulina. La glucosa se codifica en la <b>duración</b> de las ráfagas.</p>
''')
A(fig(F.fig_vm_glucosa(), 'Potencial de membrana de una célula β al subir la glucosa (marcas rojas). Por debajo del umbral no hay disparo; por encima aparecen ondas lentas con ráfagas de potenciales de acción; con más glucosa la fase activa dura más, y por encima de unos 20 mM el disparo es continuo.'))

A('''<h3>Los canales iónicos: el canal de K⁺ regulado por ATP</h3>
<p>El protagonista de la célula β es el <b>canal de K⁺ regulado por ATP</b> (canal K-ATP). Es un canal de K⁺ que <b>se cierra cuando aumenta la concentración intracelular de ATP</b>.</p>
<p><b>Por qué despolariza al cerrarse.</b> En reposo, con glucosa baja, estos canales están abiertos: el K⁺ sale y mantiene la membrana cerca del potencial de equilibrio del K⁺, hiperpolarizada (unos −70 mV). Recuerda del tema 10 que el potencial de membrana se acerca al potencial de equilibrio del ion que tiene más permeabilidad. Si los canales de K⁺ regulados por ATP (K-ATP) se cierran, baja la permeabilidad al K⁺, el potencial se aleja del potencial de equilibrio del K⁺ y la membrana <b>se despolariza</b>.</p>
<p><b>Cómo se demostró.</b> Con el patch clamp en configuración <b>«inside-out»</b> (tema 11), en la que la cara de dentro del parche queda mirando al baño. Así se puede poner ATP por dentro del canal y ver qué pasa: el canal, que se abría y se cerraba, <b>queda cerrado</b> al añadir 3 mM de ATP. Y en la célula intacta, al subir la glucosa de 0 a 2 y a 5 mM, las aperturas del canal son cada vez más raras, porque la célula metaboliza la glucosa y fabrica ATP.</p>
<p><b>Estructura.</b> El canal de K⁺ regulado por ATP (K-ATP) está formado por dos tipos de subunidad: <b>Kir6.2</b>, un canal de K⁺ rectificador de entrada que forma el poro, y <b>SUR1</b> (el receptor de sulfonilureas), la subunidad reguladora. Las <b>sulfonilureas</b>, unos fármacos para la diabetes tipo II, se unen a SUR1 y cierran el canal: despolarizan la célula β y hacen que libere insulina aunque la glucosa no haya subido.</p>
''')
A(fig(F.fig_katp(), 'El canal de K⁺ regulado por ATP. A la izquierda, abierto con ATP bajo (sale K⁺) y cerrado con ATP alto. A la derecha, un registro «inside-out»: al añadir ATP por dentro el canal deja de abrirse; y en la célula intacta, cuanta más glucosa, menos aperturas.'))
A('''<p><b>Además del canal de K⁺ regulado por ATP (K-ATP)</b>, la célula β tiene otros dos canales de K⁺:</p>
<ul>
<li><b>Canales de K⁺ activados por Ca²⁺</b> (canales K-Ca), que participan en la <b>repolarización tras los brotes</b> de potenciales de acción: son los que acaban cada ráfaga.</li>
<li><b>Canales de K⁺ voltaje-dependientes</b>, que, como en el axón (tema 11), participan en la <b>repolarización de cada potencial de acción</b>. Son del tipo rectificador tardío («delayed rectifier»).</li>
</ul>
<h3>Los canales de Ca²⁺ tipo L en el patrón de disparo</h3>
<p>¿Y quién hace la subida de cada potencial de acción? En la célula β no es el Na⁺, como en el axón, sino el <b>Ca²⁺</b>: los responsables son los <b>canales de Ca²⁺ voltaje-dependientes tipo L</b>.</p>
<ul>
<li><b>Se activan a −40 mV</b>: cuando el cierre de los canales de K⁺ regulados por ATP (K-ATP) lleva la membrana hasta ahí, se abren y empieza el disparo.</li>
<li>Son los <b>responsables de la despolarización de los potenciales de acción</b>. Así que cada potencial de acción es, a la vez, una entrada de Ca²⁺: la señal eléctrica y la señal química van juntas.</li>
<li>Son <b>bloqueados por las dihidropiridinas</b>, como el nifedipino. Por eso al canal de Ca²⁺ tipo L también se le llama <b>receptor de dihidropiridina</b> (saldrá otra vez en el músculo, tema 19). Con nifedipino la célula β se despolariza al subir la glucosa (porque los canales de K⁺ regulados por ATP (K-ATP) se siguen cerrando), pero <b>no dispara potenciales de acción</b> ni secreta insulina.</li>
</ul>
''')
A(fig(F.fig_nifedipino(), 'Arriba, una célula β que dispara ráfagas al subir la glucosa. Abajo, la misma con nifedipino (una dihidropiridina): la membrana se despolariza poco a poco, pero sin canales de Ca²⁺ tipo L no hay potenciales de acción.'))

A('''<h3>Acoplamiento eléctrico entre células β</h3>
<p>Las células β de un islote están unidas entre sí por <b>sinapsis eléctricas</b>, es decir, por <b>uniones gap</b> formadas por conexinas (tema 15). Por ellas pasa la corriente de una célula a otra.</p>
<p>Si se registran a la vez dos células β del mismo islote, se ve que <b>sus ráfagas empiezan y acaban a la vez</b>: están sincronizadas. De esta manera el islote puede <b>responder como un todo</b> ante el aumento de la glucosa extracelular, como si fuera una sola célula grande.</p>
<p>Esto explica el <b>carácter pulsátil de la secreción de insulina</b>: como todas las células del islote disparan a la vez y paran a la vez, la insulina sale a pulsos, no de forma continua.</p>
''')
A(fig(F.fig_acoplamiento(), 'Dos células β unidas por uniones gap, cada una con su microelectrodo. Sus registros muestran ráfagas que empiezan y acaban a la vez (líneas rojas): el islote dispara como un todo.'))

A('''<h3>Activación de las conductancias en la célula β: la secuencia completa</h3>
<p>Ahora se pueden juntar todas las piezas en orden. Es la secuencia que hay que saberse:</p>
<ol>
<li><b>Aumenta la glucosa extracelular.</b></li>
<li><b>Aumenta la glucosa intracelular</b>: entra por el transportador de glucosa GLUT2, que la deja pasar según su gradiente.</li>
<li>La célula metaboliza la glucosa (glucólisis y mitocondria) y <b>sube el ATP</b>.</li>
<li><b>Se cierran los canales de K⁺ regulados por ATP (K-ATP).</b></li>
<li><b>Despolarización</b> lenta de la membrana.</li>
<li>Al llegar a unos −40 mV se activan los <b>potenciales de acción de Ca²⁺</b> por los canales de Ca²⁺ tipo L.</li>
<li>Cada potencial se <b>repolariza</b> gracias a los canales de K⁺ voltaje-dependientes (rectificador tardío).</li>
<li>Con cada potencial entra Ca²⁺, así que <b>aumenta el Ca²⁺ intracelular</b> (y se libera insulina).</li>
<li>El Ca²⁺ acumulado <b>activa los canales de K⁺ activados por Ca²⁺ (K-Ca)</b>.</li>
<li>Al abrirse los canales de K⁺ activados por Ca²⁺ (K-Ca) hay una <b>repolarización parcial</b>: se acaba la ráfaga y empieza la fase silente. Durante la fase silente el Ca²⁺ baja, los canales de K⁺ activados por Ca²⁺ (K-Ca) se cierran, la membrana vuelve a despolarizarse y empieza una ráfaga nueva… y así sucesivamente.</li>
</ol>
<p><b>Con glucosa muy alta</b>, por encima de 20 mM, <b>se inhibe el canal de K⁺ activado por Ca²⁺ (K-Ca)</b> y nada corta las ráfagas: el disparo se hace <b>continuo</b>.</p>
''')
A(fig(F.fig_conductancias(), 'Una ráfaga de la célula β con las conductancias que actúan en cada fase (números). La despolarización lenta la produce el cierre de los canales de K⁺ regulados por ATP (K-ATP); la subida de cada potencial, los canales de Ca²⁺ tipo L; su bajada, los canales de K⁺ voltaje-dependientes; y el final de la ráfaga, los canales de K⁺ activados por Ca²⁺ (K-Ca).'))

A('''<h3>Modificación del Ca²⁺ intracelular en la célula β</h3>
<p>Si a la vez que se registra el potencial se mide el Ca²⁺ intracelular con un indicador fluorescente, se ve que, <b>coincidiendo con los brotes de potenciales de acción</b>, la concentración de Ca²⁺ cambia en <b>todo el islote</b> (otra vez, gracias al acoplamiento eléctrico). Ese cambio de Ca²⁺:</p>
<ul>
<li>tiene una <b>forma cuadrada</b>: sube al empezar la ráfaga, se mantiene en una meseta mientras dura y baja al acabar;</li>
<li><b>aumenta de duración al aumentar la concentración extracelular de glucosa</b>, igual que las ráfagas.</li>
</ul>
<p>Así se cierra el círculo: más glucosa → ráfagas más largas → Ca²⁺ alto durante más tiempo → más insulina.</p>
''')
A(fig(F.fig_calcio(), 'Arriba, el Ca²⁺ intracelular; abajo, el potencial de membrana de la misma célula β. Cada ráfaga va acompañada de una meseta de Ca²⁺ de forma cuadrada, y con más glucosa (a la derecha de la línea roja) las mesetas son más largas.'))

A('''<h3>Esquema del acoplamiento excitación-secreción en la célula β</h3>
<p>Para terminar, el esquema completo, con glucosa baja y con glucosa alta:</p>
<ul>
<li><b>Glucosa baja:</b> poco metabolismo, ATP bajo, canales de K⁺ regulados por ATP (K-ATP) abiertos, membrana hiperpolarizada (unos −70 mV), canales de Ca²⁺ tipo L cerrados y <b>no se libera insulina</b>.</li>
<li><b>Glucosa alta:</b> entra glucosa por el GLUT2, mucho metabolismo, ATP alto, canales de K⁺ regulados por ATP (K-ATP) cerrados, despolarización, se abren los canales de Ca²⁺ tipo L, entra Ca²⁺ y <b>se libera insulina</b>.</li>
</ul>
<p><b>¿Y la fusión de los gránulos de insulina?</b> En la célula β se han encontrado las mismas proteínas que se estudiaron para la secreción en el tema 17: la sinaptotagmina, la sinaptobrevina, la sintaxina, la SNAP-25… Así que el modelo actual de la exocitosis en la célula β es <b>idéntico</b> al del tema anterior: el Ca²⁺ que entra por los canales tipo L se une a la sinaptotagmina y el complejo SNARE funde el gránulo con la membrana.</p>
''')
A(fig(F.fig_beta_dos(), 'El acoplamiento excitación-secreción en la célula β. Con glucosa baja (izquierda), el canal de K⁺ regulado por ATP (K-ATP) está abierto, la membrana hiperpolarizada y el canal de Ca²⁺ tipo L cerrado. Con glucosa alta (derecha), el ATP cierra el canal de K⁺ regulado por ATP (K-ATP), la membrana se despolariza, entra Ca²⁺ por el canal tipo L y los gránulos liberan insulina.'))

# =====================================================================================
A('<h2>4.LO QUE HAY QUE LLEVAR SABIDO</h2>\n')
A('''<ul>
<li>Células secretoras <b>no excitables</b> (Ca²⁺ de los almacenes intracelulares, con otro segundo mensajero: proteína Gq → fosfolipasa C → IP₃ y DAG → receptor de IP₃) y <b>excitables</b> (Ca²⁺ de fuera por canales voltaje-dependientes: acoplamiento excitación-secreción).</li>
<li>Ejemplos de excitables: sinapsis interneuronal y neuromuscular, células β del páncreas, adenohipófisis y médula suprarrenal.</li>
<li>Célula β de los islotes de Langerhans: secreta insulina en respuesta a la glucosa en sangre; su falta, diabetes tipo I.</li>
</ul>
<ul>
<li>Por encima de un umbral de 5–7 mM de glucosa: ondas lentas con ráfagas de potenciales de acción; más glucosa, fase activa más larga; las ráfagas coinciden con la secreción.</li>
<li>Canal de K⁺ regulado por ATP: se cierra al subir el ATP y despolariza (Kir6.2 + SUR1). Además, canales de K⁺ activados por Ca²⁺ (repolarizan tras las ráfagas) y voltaje-dependientes (repolarizan cada potencial).</li>
<li>Canales de Ca²⁺ tipo L: se activan a −40 mV, hacen la subida de los potenciales de acción y los bloquean las dihidropiridinas.</li>
</ul>
<ul>
<li>Acoplamiento eléctrico por uniones gap: el islote responde como un todo y la secreción de insulina es pulsátil.</li>
<li>Secuencia: glucosa fuera ↑ → glucosa dentro ↑ → ATP ↑ → cierre de K-ATP → despolarización → potenciales de Ca²⁺ tipo L → repolarización por el rectificador tardío → Ca²⁺ dentro ↑ → activación de K-Ca → repolarización parcial… Por encima de 20 mM se inhibe el K-Ca y el disparo es continuo.</li>
<li>El Ca²⁺ del islote sube en ondas cuadradas que duran más con más glucosa. La exocitosis usa la misma maquinaria del tema 17 (sinaptotagmina, sinaptobrevina, SNAP-25…).</li>
</ul>
''')

html = head + '<body>\n\n' + ''.join(c) + '\n</body>\n</html>\n'
open(H, 'w').write(html)
print('ok', len(html))
