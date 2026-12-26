"""Genera tema10_apuntes.html (versión 3D, dic. 2026). Uso: python3 gen_tema10.py"""
import os
import figs_t10 as F

def FR(a, b):
    return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'

def fig(svg, ancho=None):
    st = f' style="max-width:{ancho}mm;margin-left:auto;margin-right:auto"' if ancho else ''
    return f'<figure{st}>{svg}</figure>'

def diap(n, ancho=120):
    return f'<figure><img src="img/diap{n:02d}.png" style="max-width:{ancho}mm"></figure>'

def caja(tit, html, clase='caja'):
    return f'<div class="{clase}"><div class="tit">{tit}</div>{html}</div>'

def mio(html):
    return caja('Esto no lo dijo en clase', html, 'pend')

E = lambda x: f'<sup>{x}</sup>'
tau = 'τ'

CSS = open(os.path.join(os.path.dirname(__file__), 'estilo_t10.css')).read()

H = []
A = H.append
A(f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Tema 10 · Propiedades pasivas de la membrana</title><style>{CSS}</style></head><body>
<h1>TEMA 10 : MODELO ELÉCTRICO DE LA MEMBRANA. PROPIEDADES ELÉCTRICAS PASIVAS</h1><hr class="regla">''')

A(caja('Cómo están hechos estos apuntes', '''
<p>De este tema solo hay transcripción del <b>repaso</b> que el profesor hizo al principio de la clase del tema 11 (circuito RC, condensador, corriente capacitativa, τ, sumación temporal, λ y sumación espacial). Lo que dijo ahí va contado con sus palabras y sus números. El resto de las diapositivas (resistencia de entrada, tamaño celular, la fórmula del condensador) va <b>como lo explicaría él</b>, y lo que añado yo va en recuadros naranjas «Esto no lo dijo en clase».</p>
<p>Todos los dibujos en 3D y todas las gráficas redibujadas son míos y están <b>calculados</b> con las fórmulas del tema, así que las curvas tienen la forma exacta. Cada gráfica de las diapositivas está explicada entera: qué hay en cada eje, qué es cada curva y, sobre todo, <b>por qué</b> tiene esa forma.</p>'''))

# =====================================================================
A('<h2>1.¿DE QUÉ VA ESTE TEMA?</h2>')
A('''<p>Hasta ahora, con la ecuación de Goldman, sabíamos calcular <b>cuánto vale</b> el potencial de membrana en reposo: −70, −60 mV… Pero Goldman es una foto fija. No nos dice qué pasa cuando, de repente, entra corriente en la célula (por una sinapsis o porque la pinchamos con un electrodo): <b>cómo cambia el voltaje con el tiempo</b> y <b>cómo se reparte ese cambio por la membrana</b>, por ejemplo a lo largo de una dendrita de un milímetro.</p>
<p>Eso es lo que estudia este tema, y la idea es muy bonita: la membrana se comporta exactamente igual que un circuito eléctrico con una <b>resistencia</b> y un <b>condensador</b>. Con solo tres elementos pasivos (la resistencia de membrana R<sub>m</sub>, la capacidad de membrana C<sub>m</sub> y la resistencia axial del interior r<sub>a</sub>) salen dos números que lo explican todo: la <b>constante de tiempo τ</b> (cómo de rápido cambia el voltaje) y la <b>constante de longitud λ</b> (hasta dónde llega el cambio).</p>
<p>Se llaman propiedades <b>pasivas</b> porque no hay nada que se abra o se cierre con el voltaje: los canales que hay están siempre igual. Lo activo (canales que se abren al despolarizar) es el potencial de acción, el tema 11.</p>''')
A(caja('Para qué sirve todo esto (lo dijo el profesor)', '''<p>«Esto de las propiedades pasivas es interesante a la hora de integrar, porque la geometría de la membrana determina, para una misma cantidad de corriente que entra, cómo de grande es la despolarización de la neurona y por tanto su posibilidad o no de disparar un potencial de acción.» Es decir: τ y λ deciden si los potenciales postsinápticos <b>se suman</b> o se pierden.</p>'''))

# =====================================================================
A('<h2>2.LA MEMBRANA COMO CIRCUITO RC</h2>')
A('<h3>Las tres piezas: pila, condensador y resistencia</h3>')
A('''<p>La diapositiva 3 dice que la membrana tiene tres piezas eléctricas, y cada una es una parte real de la membrana. Fijaos en el dibujo: es un trozo de membrana de verdad, con sus fosfolípidos (cabezas azules, colas amarillas), un canal de K⁺ cortado por la mitad para ver su poro y, al fondo, otro canal visto entero.</p>''')
A(fig(F.fig_rc()))
A('''<p><b>La pila (E<sub>x</sub>): el gradiente de concentración.</b> Dentro hay mucho K⁺ (bolas moradas abajo) y fuera muy poco; con el Na⁺ (bolas amarillas) pasa al revés. Esa diferencia de concentración empuja a los iones a moverse, igual que una pila empuja a los electrones por un cable. Por eso se dibuja como una pila, y su voltaje es el potencial de equilibrio de ese ion (E<sub>K</sub>, E<sub>Na</sub>…), que se calcula con Nernst.</p>
<p><b>El condensador (C): la bicapa lipídica.</b> Un condensador son dos conductores separados por un aislante. Aquí los conductores son las dos soluciones con iones (el líquido extracelular y el citoplasma) y el aislante es el centro de la bicapa, las colas de los lípidos, por donde un ion no puede pasar. Por eso se acumulan cargas a los dos lados: + fuera y − dentro (las bolitas rojas y azules pegadas a la membrana del dibujo).</p>
<p><b>La resistencia (R): los canales iónicos.</b> Los iones solo pueden cruzar por los canales, y no lo hacen libremente: tienen que pasar por un poro estrecho, uno detrás de otro. Esa dificultad al paso es justo lo que es una resistencia. Cuantos más canales abiertos, más caminos y menos resistencia.</p>''')
A(diap(3, 115))
A('''<p>En el circuito de la diapositiva, la pila y la resistencia van juntas en la misma rama (un canal de K⁺ siempre lleva «pegada» la pila del K⁺, porque los iones que pasan por él son los que empuja ese gradiente) y el condensador va en otra rama en paralelo. La frase de abajo de la diapositiva es la clave del tema: <b>los elementos pasivos que determinan cómo cambia el voltaje en el tiempo y en el espacio son R<sub>m</sub>, C<sub>m</sub> y la resistencia axial del conductor</b>.</p>''')

A('<h3>El canal de K⁺ por dentro: por qué es una resistencia</h3>')
A('''<p>Para que no sea una abstracción, aquí tenéis cómo es por dentro un canal de K⁺ de verdad, dibujado a partir de su estructura (el canal bacteriano KcsA, que es el que se cristalizó primero). Es un tetrámero, cuatro subunidades alrededor del poro; en el dibujo he quitado las dos de delante para ver el interior.</p>''')
A(fig(F.fig_canal_k()))
A('''<p>Seguid el camino del K⁺ desde abajo. Entra con su capa de moléculas de agua (oxígenos rojos mirando hacia el ion, porque el K⁺ es positivo y el oxígeno del agua tiene carga parcial negativa). Pasa la compuerta y llega a la <b>cavidad central</b>, que está llena de agua, así que ahí todavía va hidratado. Arriba está el <b>filtro de selectividad</b>, tan estrecho que el agua no cabe: el ion tiene que soltar su agua, y lo que lo sujeta ahora son los oxígenos de los carbonilos del esqueleto de la proteína, colocados a la distancia exacta a la que estaban los del agua.</p>
<p>Fijaos en lo que significa eléctricamente: los iones van <b>de uno en uno</b>, en fila, por un hueco de una fracción de nanómetro. Por mucho que empuje la pila, por un canal solo pasa una cantidad limitada de iones por segundo. Eso es la resistencia de un canal (o, al revés, su conductancia γ, que es lo que se mide). Y si tengo muchos canales, tengo muchas filas a la vez: la corriente total es mayor.</p>''')
A(mio('<p>El dibujo y la explicación del filtro (carbonilos, deshidratación) son del tema 7 y míos; aquí solo sirven para ver por qué un canal se comporta como una resistencia.</p>'))

A('<h3>Corriente a través de la membrana: canales en paralelo</h3>')
A(fig(F.fig_paralelo()))
A(f'''<p>En una célula no hay un canal de K⁺, hay muchos, y todos están <b>en paralelo</b>: cada uno es un camino independiente de dentro a fuera. En paralelo, lo que se suma son las conductancias (las facilidades de paso), no las resistencias. Por eso la diapositiva 4 dice que la conductancia total al K⁺ es el número de canales abiertos por la conductancia de uno solo, y el profesor lo repitió en el repaso: «la conductancia total era igual al número de canales de potasio que estuviesen abiertos por la conductancia única de cada uno de los canales».</p>
<div class="formula">g<sub>K</sub> = N<sub>K</sub> · γ<sub>K</sub> &nbsp;&nbsp;&nbsp;&nbsp; g = {FR('1', 'R')}</div>
<p>Y la corriente que pasa por todos ellos es la ley de Ohm de toda la vida (intensidad = voltaje entre resistencia), con un detalle importante: el voltaje que empuja no es V<sub>m</sub>, sino <b>V<sub>m</sub> − E<sub>K</sub></b>.</p>
<div class="formula">I<sub>K</sub> = {FR('V<sub>m</sub> − E<sub>K</sub>', 'R<sub>K</sub>')} &nbsp;&nbsp;&nbsp;⟹&nbsp;&nbsp;&nbsp; <b>I<sub>K</sub> = g<sub>K</sub> · (V<sub>m</sub> − E<sub>K</sub>)</b></div>
<p>¿Por qué V<sub>m</sub> − E<sub>K</sub>? Porque E<sub>K</sub> es el voltaje al que el K⁺ está en equilibrio: el empuje del gradiente y el del campo eléctrico se anulan. Lo que mueve al K⁺ es lo lejos que esté la membrana de ese equilibrio. A esa diferencia se le llama <b>fuerza impulsora</b>. El profesor razona siempre así: la conductancia dice cuántas «puertas» hay abiertas y la fuerza impulsora dice cuánto empuja; la corriente es el producto.</p>''')
A(diap(4, 120))
A('<h3>La gráfica I/V de un canal (diapositiva 4, B)</h3>')
A(fig(F.fig_iv_canal()))
A(f'''<p><b>Qué hay en los ejes.</b> En el eje horizontal, el voltaje de membrana V; en el vertical, la corriente i que pasa por un solo canal. Por convenio, la corriente <b>saliente</b> (cargas positivas que salen de la célula) es positiva y va hacia arriba, y la <b>entrante</b> es negativa y va hacia abajo.</p>
<p><b>Por qué es una recta.</b> Porque la ecuación es i = γ · (V − E<sub>K</sub>), que es la ecuación de una recta: γ es la pendiente. Un canal que conduce más (γ mayor) da una recta más empinada. Es la ley de Ohm: si duplico la fuerza impulsora, duplico la corriente.</p>
<p><b>Por qué corta el eje en E<sub>K</sub> y no en 0.</b> Esto es lo que más se pregunta. Cuando V = E<sub>K</sub> la fuerza impulsora es cero: el K⁺ está en equilibrio, entran tantos como salen y la corriente neta es nula (viñeta del medio). Por eso a E<sub>K</sub> se le llama también <b>potencial de inversión</b>: a un lado la corriente es de un signo y al otro lado del contrario.</p>
<p><b>Los dos lados de la recta.</b> A la derecha de E<sub>K</sub> (por ejemplo a −30 mV, viñeta de arriba) la membrana está menos negativa de lo que el K⁺ «quiere»: el gradiente gana y el K⁺ sale, corriente saliente. A la izquierda (−135 mV, viñeta de abajo) el interior es tan negativo que atrae al K⁺ más de lo que el gradiente lo empuja a salir: el K⁺ entra, corriente entrante. En una neurona en reposo (−70 mV) estamos a la derecha de E<sub>K</sub> (−90 mV), por eso en reposo <b>sale K⁺</b>.</p>''')

A('<h3>Varios iones a la vez (diapositiva 5)</h3>')
A(fig(F.fig_tres_iones()))
A(f'''<p>Una célula real no solo tiene canales de K⁺. En el repaso el profesor lo recordó: «además de potasio había canales pasivos de reposo que eran de cloruro». Cada tipo de canal es una rama con su resistencia y <b>su propia pila</b>, y todas las ramas están en paralelo entre el exterior y el interior (circuito de abajo de la diapositiva).</p>
<p><b>Cómo se pone el signo de cada pila.</b> El polo + de la pila va hacia el lado que ese ion dejaría positivo si fuera el único que se moviera. El Na⁺ tiende a entrar (hay más fuera): dejaría el interior positivo, así que la pila del Na⁺ tiene el + abajo (dentro), E<sub>Na</sub> ≈ +60 mV. El K⁺ tiende a salir: dejaría el exterior positivo, + arriba, E<sub>K</sub> ≈ −90 mV. El Cl⁻ tiende a entrar, y como es negativo deja el interior negativo: + arriba también, E<sub>Cl</sub> ≈ −70 mV. Fijaos que es justo como está en la diapositiva.</p>
<p>La corriente iónica total es la suma de la de cada rama, cada una con su conductancia y su fuerza impulsora:</p>
<div class="formula">I<sub>iónica</sub> = I<sub>K</sub> + I<sub>Na</sub> + I<sub>Cl</sub><br>I<sub>iónica</sub> = g<sub>K</sub>(V<sub>m</sub> − E<sub>K</sub>) + g<sub>Na</sub>(V<sub>m</sub> − E<sub>Na</sub>) + g<sub>Cl</sub>(V<sub>m</sub> − E<sub>Cl</sub>)</div>''')
A(diap(5, 120))
A(mio(f'''<p><b>Un ejemplo con números</b> para ver cómo funciona. Membrana a −70 mV. K⁺: fuerza impulsora −70 − (−90) = +20 mV, sale. Na⁺: −70 − (+60) = −130 mV, entra con mucha fuerza, pero hay muy pocos canales de Na⁺ abiertos en reposo (g<sub>Na</sub> pequeña). Cl⁻: −70 − (−70) = 0, está en equilibrio y no pasa corriente neta. En reposo la salida de K⁺ y la entrada de Na⁺ se compensan y la corriente iónica total es cero: por eso el voltaje no cambia. Si V<sub>m</sub> no cambia, I<sub>iónica</sub> = 0; esa es la idea que hay detrás de Goldman. Los valores de E son típicos de neurona, no son de la diapositiva.</p>'''))

A('<h3>Resistencia de entrada de una célula (diapositiva 6)</h3>')
A('''<p>¿Cómo se mide la resistencia de toda una célula? Se le clavan dos microelectrodos de vidrio: con uno se le <b>inyecta corriente</b> (un pulso cuadrado, de intensidad conocida) y con el otro se <b>mide el voltaje</b>. A la resistencia que se obtiene así se le llama <b>resistencia de entrada</b> (R<sub>entrada</sub>): es la que «ve» la corriente al entrar en la célula, la de todos sus canales en paralelo.</p>''')
A(fig(F.fig_montaje_rin(), 120))
A(fig(F.fig_familia_rin()))
A(f'''<p><b>Gráfica de la izquierda: qué hay.</b> En el eje vertical, el potencial de membrana (de −75 a −45 mV), con el reposo en −60; en el horizontal, el tiempo. Cada curva es la respuesta a un pulso de corriente distinto: tres positivos (+0,5, +1 y +1,5 nA, que despolarizan, curvas hacia arriba) y tres negativos (que hiperpolarizan, hacia abajo).</p>
<p><b>Por qué cada curva llega a una meseta.</b> Mientras dura el pulso, la corriente que meto sale por los canales; cuando la cosa se estabiliza, el voltaje se ha desplazado justo lo que dice Ohm: ΔV = I · R<sub>entrada</sub>. Con el doble de corriente, el doble de desplazamiento: por eso las mesetas están equiespaciadas (−55, −50, −45 mV para +0,5, +1, +1,5 nA). Y son simétricas arriba y abajo porque la membrana es pasiva: sus canales no cambian con el voltaje, da igual despolarizar que hiperpolarizar.</p>
<p><b>Por qué las esquinas son redondeadas</b> (no sube de golpe ni baja de golpe). Eso es el condensador, que hay que cargar primero; lo explico en el apartado de la corriente capacitativa. De momento quedaos con la meseta.</p>
<p><b>Gráfica de la derecha: cómo se construye.</b> Cada punto es una curva de la izquierda: en el eje horizontal pongo el voltaje de su meseta y en el vertical la corriente que inyecté. Los seis puntos caen en una <b>recta</b> que pasa por el reposo (−60 mV, 0 nA). Que sea una recta significa que la célula obedece a Ohm, es decir, que se comporta como una resistencia fija.</p>''')
A(f'''<div class="formula">R<sub>entrada</sub> = {FR('ΔV', 'I')} = {FR('10 mV', '1 nA')} = <b>10 MΩ</b></div>
<p>Ojo con un detalle de examen: en esta gráfica la corriente está en el eje vertical, así que la pendiente de la recta es {FR('I', 'V')}, que es la <b>conductancia</b> de entrada. La resistencia es la inversa de la pendiente: cuanto más tumbada la recta, más resistencia tiene la célula.</p>''')
A(diap(6, 115))

A('<h3>Efecto del tamaño celular en la despolarización (diapositiva 7)</h3>')
A(fig(F.fig_tamano()))
A('''<p>En la diapositiva, una misma interneurona hace sinapsis sobre dos motoneuronas, una pequeña y otra grande, y les mete <b>la misma corriente sináptica</b>. En la pequeña sale un potencial postsináptico excitador (PPSE) grande, que supera el umbral y dispara un potencial de acción. En la grande, el PPSE es chiquito y se queda por debajo del umbral.</p>
<p><b>¿Por qué?</b> Por Ohm: ΔV = I · R. Una célula pequeña tiene poca superficie de membrana, así que tiene pocos canales (pocas resistencias en paralelo) y su resistencia de entrada es <b>alta</b> (R<sub>high</sub> en la diapositiva). La grande tiene mucha membrana, muchos canales en paralelo y una resistencia <b>baja</b> (R<sub>low</sub>). Con la misma I, la pequeña se despolariza mucho más. Es lo que decía el profesor: «la geometría de la membrana determina, para una misma cantidad de corriente que entra, cómo de grande es la despolarización».</p>
<p>Las flechas V<sub>slow</sub> y V<sub>fast</sub> de la diapositiva indican la velocidad de conducción del axón: la motoneurona pequeña tiene un axón fino y lento, y la grande uno grueso y rápido (eso es del tema 12).</p>''')
A(diap(7, 85))
A(mio('''<p><b>Con números:</b> si la corriente sináptica es 0,5 nA, una motoneurona pequeña de 40 MΩ se despolariza 0,5 × 40 = 20 mV (dispara), y una grande de 10 MΩ solo 0,5 × 10 = 5 mV (no llega). Consecuencia fisiológica: cuando el cerebro pide una fuerza pequeña, primero se reclutan las motoneuronas pequeñas, y las grandes solo entran cuando la orden es fuerte. Es el <b>principio del tamaño de Henneman</b>; el nombre no sale en la diapositiva.</p>'''))

A('<h3>La membrana como condensador (diapositiva 8)</h3>')
A(fig(F.fig_condensador()))
A(f'''<p>Un condensador de placas son dos placas conductoras de superficie S separadas una distancia d por un aislante. Si le meto cargas + en una placa, atraen cargas − a la otra, y ahí se quedan guardadas, separadas por el aislante. Lo que mide cuánta carga es capaz de guardar por cada voltio es la <b>capacidad</b>:</p>
<div class="formula">C = ε · {FR('S', 'd')}</div>
<p>Fijaos en por qué cada cosa está donde está. <b>S arriba</b>: cuanta más superficie, más sitio para cargas, más capacidad. <b>d abajo</b>: cuanto más cerca las placas, más se atraen las cargas de un lado y del otro, y más carga se guarda con el mismo voltaje. <b>ε</b> (constante dieléctrica) depende del aislante.</p>
<p>En la membrana, las «placas» son las dos soluciones con iones, y el aislante es el centro de la bicapa, las colas hidrofóbicas. La distancia es diminuta, unos 4 nm, y por eso la membrana tiene una capacidad enorme para su tamaño. Y como <b>todas las membranas tienen prácticamente el mismo grosor y la misma composición</b>, la capacidad por unidad de área es la misma en todas las células: es la <b>capacidad específica</b>.</p>
<div class="formula">C<sub>e</sub> = 1 {FR('µF', 'cm²')} &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; <b>C<sub>m</sub> = C<sub>e</sub> × 4πr²</b></div>
<p>La capacidad total de una célula (C<sub>m</sub>) es la específica por su superficie; para una célula esférica, 4πr². El profesor lo dijo así en el repaso: «la capacidad específica es igual para todas las membranas, multiplicado por la superficie celular». Es decir, <b>cuanto más grande la célula, más capacidad</b>.</p>''')
A(diap(8, 115))
A(mio(f'''<p><b>¿Cuántos iones hacen falta para cargar la membrana?</b> Una célula de radio 25 µm (2,5·10⁻³ cm) tiene una superficie de 4π(2,5·10⁻³)² = 7,9·10⁻⁵ cm², así que C<sub>m</sub> = 7,9·10⁻⁵ µF = 79 pF. Para tenerla a −70 mV necesita Q = C · V = 79·10⁻¹² × 0,07 = 5,5·10⁻¹² C, que son {FR('5,5·10⁻¹²', '1,6·10⁻¹⁹')} ≈ 3,4·10⁷ iones. Parece mucho, pero dentro de esa célula hay unos 10¹³ iones de K⁺: el potencial de membrana lo crea <b>una fracción ridícula de los iones (uno de cada 300 000)</b>, pegados a las dos caras de la bicapa. Por eso, cuando hay un potencial de acción, las concentraciones prácticamente no cambian.</p>'''))

A('<h3>Corriente capacitativa en la membrana (diapositiva 9)</h3>')
A(f'''<p>Si la carga que guarda el condensador es proporcional al voltaje, y la corriente es lo que cambia la carga por unidad de tiempo, sale la corriente capacitativa. El profesor lo repasó así: «la carga que es capaz de coger el condensador es proporcional a la capacidad y a la diferencia de potencial. De ahí sacábamos la corriente capacitiva: la corriente siempre es la derivada de la carga con respecto al tiempo».</p>
<div class="formula">Q = C<sub>m</sub> · V<sub>m</sub> &nbsp;&nbsp;&nbsp;&nbsp; I<sub>c</sub> = {FR('dQ', 'dt')} &nbsp;&nbsp;&nbsp;⟹&nbsp;&nbsp;&nbsp; <b>I<sub>c</sub> = C<sub>m</sub> · {FR('dV<sub>m</sub>', 'dt')}</b></div>
<p>Y la conclusión que sacó: «eso quiere decir que la corriente capacitiva es mayor cuanto más rápido cambia el voltaje». Y al revés, muy importante: <b>si el voltaje no cambia, no hay corriente capacitativa</b>, por grande que sea la capacidad.</p>''')
A(fig(F.fig_ic()))
A('''<p><b>¿Cómo puede circular corriente por un aislante?</b> Mirad las viñetas, porque esto confunde mucho. Ningún ion atraviesa la bicapa. Lo que pasa es que, cuando meto cargas + dentro (viñeta 2), se acumulan en la cara interna y neutralizan parte de las − que había; a la vez, en la cara externa, ya no hay tanto − dentro que sujete a las + de fuera, y algunas se van. Resultado: por dentro han llegado cargas a la membrana y por fuera se han ido, así que <b>ha circulado corriente a los dos lados</b> sin que nadie cruce. Eso es I<sub>c</sub>. Al final (viñeta 3) hay menos carga separada: el voltaje ha cambiado.</p>''')
A(diap(9, 110))

A('<h3>Interrelación de la corriente iónica y la capacitativa (diapositiva 10)</h3>')
A('''<p>Ahora juntamos todo. A una célula le inyecto un pulso cuadrado de corriente I<sub>m</sub>. La célula es una resistencia (sus canales) y un condensador (su bicapa) <b>en paralelo</b>, así que la corriente que meto tiene dos caminos: o carga el condensador (I<sub>c</sub>) o sale por los canales (I<sub>i</sub>, corriente iónica). En todo momento:</p>
<div class="formula"><b>I<sub>m</sub> = I<sub>i</sub> + I<sub>c</sub></b></div>''')
A(fig(F.fig_circuito_rc(), 105))
A(fig(F.fig_curvas_rc()))
A('''<p><b>Gráfica de arriba: el voltaje.</b> Hay tres curvas para comparar. La <b>a</b> (rayas, un escalón cuadrado) es lo que pasaría si la membrana fuera solo una resistencia: el voltaje saltaría de golpe a I · R. La <b>b</b> (la recta de rayas) es lo que pasaría si fuera solo un condensador: el voltaje subiría sin parar, en rampa, porque toda la corriente se iría acumulando como carga. La <b>c</b> (roja) es la real, la de la membrana con las dos cosas: <b>empieza como la b</b> (al principio se comporta como un condensador) y <b>acaba como la a</b> (al final, como una resistencia). Por eso tiene esa forma de exponencial que se va aplanando.</p>
<p><b>Gráfica de abajo: las corrientes.</b> I<sub>m</sub> (morada gruesa) es el pulso cuadrado que meto. I<sub>c</sub> (rayas azules) empieza siendo toda la corriente y va bajando. I<sub>i</sub> (puntos morados) empieza en cero y va subiendo. Las dos suman siempre I<sub>m</sub>: lo que pierde una lo gana la otra.</p>
<p><b>¿Y por qué es así?</b> Porque la corriente por los canales es I<sub>i</sub> = ''' + FR('V', 'R') + ''': depende del voltaje que haya. Al principio V todavía es cero (el condensador está sin cargar), así que por los canales no sale nada y toda la corriente va al condensador. Según se carga, V sube, por los canales sale cada vez más y al condensador le llega cada vez menos, así que se carga cada vez más despacio. Al final el condensador está lleno, I<sub>c</sub> = 0 y toda la corriente sale por los canales: V = I · R. El profesor: «el condensador es capaz de absorber carga al inicio del pulso cuadrado; parte pasa por el condensador y parte pasa por la resistencia, y la que pasa por la resistencia es la que da la diferencia de voltaje».</p>''')
A('<p>Las cuatro viñetas siguientes son los cuatro momentos marcados con ①②③④ en la gráfica:</p>')
A(fig(F.fig_vinetas_rc()))
A('''<p><b>Al cortar el pulso (④)</b> pasa algo curioso: I<sub>m</sub> cae a cero de golpe, pero el condensador está cargado y el voltaje no puede desaparecer instantáneamente. El condensador se descarga <b>a través de los canales</b>: por los canales sigue saliendo corriente (I<sub>i</sub> positiva, que va bajando) y esa corriente sale del condensador, así que I<sub>c</sub> tiene ahora el signo contrario (la rama azul por debajo de cero). Suman cero, como debe ser, porque ya no meto nada. Por eso la bajada del voltaje es también exponencial.</p>''')
A(diap(10, 120))

# =====================================================================
A('<h2>3.CONSTANTE DE TIEMPO DE LA MEMBRANA</h2>')
A('<h3>Concepto (diapositiva 11)</h3>')
A(f'''<p>La subida y la bajada del voltaje que acabamos de ver siguen una exponencial. El profesor: «el cambio de voltaje es exponencial; la idea de cambio entre dos estados cualesquiera siempre es de esta forma exponencial». La subida es:</p>
<div class="formula"><b>V<sub>t</sub> = V<sub>máx</sub> · (1 − e<sup>−{FR('t', 'τ')}</sup>)</b></div>
<p>Y lo que define la velocidad es <b>τ, la constante de tiempo</b>. Para ver qué significa, se pone t = τ:</p>
<div class="formula">t = τ &nbsp;⟹&nbsp; V<sub>t</sub> = V<sub>máx</sub> · (1 − e<sup>−1</sup>) = V<sub>máx</sub> · (1 − {FR('1', '2,72')}) = V<sub>máx</sub> · (1 − 0,37) = <b>V<sub>máx</sub> · 0,63</b></div>
<p>Es decir: <b>τ es el tiempo que tarda el voltaje en llegar al 63 % de su valor final</b>. Y en la bajada, V = V<sub>máx</sub> · e<sup>−{FR('t', 'τ')}</sup>: al cabo de τ queda el 37 %, que es decir lo mismo (ha recorrido el 63 % del camino).</p>''')
A(fig(F.fig_tau()))
A('''<p><b>La gráfica, por partes.</b> Arriba de la diapositiva está el pulso de corriente de 1 nA, de 0 a 20 ms; abajo, el voltaje relativo (V entre V<sub>máx</sub>, de 0 a 1). Aquí τ = 5 ms: a los 5 ms el voltaje va por el 63 %. A los 10 ms (2τ) va por el 86 %, a los 15 ms (3τ) por el 95 %, y a los 20 ms prácticamente ha llegado. Al cortar el pulso a los 20 ms empieza la bajada, y a los 25 ms (un τ después) queda el 37 %.</p>''')
A(diap(11, 115))
A('<h3>¿Por qué sale una exponencial? (la idea de la «escalera»)</h3>')
A(fig(F.fig_tau_por_que()))
A(f'''<p>Esto es lo que hace falta entender de verdad. Ya vimos que la corriente que carga el condensador es la que <b>no</b> sale por los canales, y que por los canales sale más cuanto más alto está el voltaje. Así que cuanto más cerca estoy del final, menos corriente me queda para seguir cargando y más despacio subo. <b>La velocidad de subida es proporcional a lo que falta</b>. Y una cosa que cambia a una velocidad proporcional a lo que le falta es, siempre, una exponencial.</p>
<p>Por eso en cada τ se recorre el 63 % <b>de lo que faltaba</b>, no del total: en el primer τ llego al 63 %; me falta un 37 % y en el segundo τ recorro el 63 % de ese 37 % (llego al 86 %); en el tercero, el 63 % de lo que queda (95 %)… Nunca se llega del todo, pero a los 4–5 τ la diferencia ya no se nota.</p>''')
A(mio(f'''<p><b>La cuenta, para quien la quiera:</b> la corriente que meto se reparte, I<sub>m</sub> = {FR('V', 'R')} + C · {FR('dV', 'dt')}. Despejando, {FR('dV', 'dt')} = {FR('I<sub>m</sub>·R − V', 'R·C')}: la velocidad es proporcional a lo que falta (I<sub>m</sub>·R − V) dividido entre R·C. Por eso el producto R·C es el que pone el ritmo y aparece como τ. Esta deducción no se pide.</p>'''))

A('<h3>Factores que la modifican</h3>')
A(f'''<div class="formula"><b>τ = R<sub>m</sub> · C<sub>m</sub></b></div>
<p>τ depende de las dos cosas por igual. El profesor lo dijo así: «la amplitud total va a depender solo de la resistencia, pero la τ va a depender de la capacidad y de la resistencia, de las dos por igual. Y si aumenta una u otra, aumenta τ». Si τ es grande, los cambios de voltaje son <b>lentos</b> (tarda más en llegar al 63 %), aunque al final se llegue al mismo sitio.</p>
<ul><li><b>Más canales abiertos</b> → R<sub>m</sub> baja → τ baja → cambios más rápidos (y más pequeños).</li>
<li><b>Más capacidad</b> (más membrana que cargar) → τ sube → cambios más lentos.</li></ul>''')
A(mio(f'''<p><b>Una trampa: τ no depende del tamaño de la célula.</b> Si la célula es el doble de grande en superficie, tiene el doble de capacidad (C<sub>m</sub> = C<sub>e</sub> · área) pero también el doble de canales, así que la mitad de resistencia (R<sub>m</sub> = {FR('R<sub>e</sub>', 'área')}). Al multiplicar, el área se va: τ = R<sub>e</sub> · C<sub>e</sub>, la resistencia específica (Ω·cm²) por la capacidad específica (1 µF/cm²). Lo que cambia τ es la <b>densidad de canales abiertos</b>, no el tamaño. El tamaño cambia la amplitud (ΔV = I · R), como vimos en la diapositiva 7.</p>'''))

A('<h3>Significado funcional: la sumación temporal (diapositiva 12)</h3>')
A('''<p>Aquí está la importancia de τ. El profesor montó la escena así: «tenemos aquí una célula presináptica y un potencial de acción; el axón va a tener un terminal axónico que va a liberar neurotransmisores y va a tener un efecto en la célula postsináptica». Suponemos que el efecto es excitador: cada potencial de acción que llega al terminal libera neurotransmisor, se abren canales en la membrana postsináptica, entran cargas positivas y sale un <b>potencial postsináptico excitador</b> (PPSE) pequeñito. La pregunta es: si llegan cuatro potenciales de acción seguidos, ¿se suman sus PPSE?</p>
<p>Las dos filas de viñetas siguientes son la misma sinapsis recibiendo los mismos cuatro potenciales de acción. En cada viñeta se ve el terminal presináptico (arriba, con sus vesículas) liberando el neurotransmisor (puntos rojos) en la hendidura, los receptores de la membrana postsináptica abriéndose y entrando Na⁺; y debajo, cómo va el voltaje de la célula postsináptica <b>hasta ese momento</b>. Lo único que cambia entre las dos filas es τ.</p>''')
A(fig(F.fig_temporal_A()))
A(f'''<p><b>Fila A, τ = 10 ms (la columna izquierda de la diapositiva).</b> El primer PPSE sube y empieza a bajar, pero baja muy despacio porque τ es grande. Cuando llega el segundo potencial de acción, la membrana todavía no ha vuelto a −60: el segundo PPSE <b>no sale desde el reposo, sale desde donde está</b> (punto azul). Con el tercero, lo mismo, y con el cuarto se alcanza el umbral y se dispara un potencial de acción. Es exactamente lo que contó el profesor, con sus números «por decir algo»: «el segundo se genera desde donde está el potencial de membrana, que ya está algo despolarizado, por ejemplo a −55 mV… ahora ya estaba en −50 y llega a lo mejor a −45… en el cuarto sube de −45 y llega a −40, y a −40 se produce el potencial de acción». En mi cálculo los números salen parecidos, como podéis ver en las viñetas.</p>''')
A(fig(F.fig_temporal_B()))
A('''<p><b>Fila B, τ = 1 ms (la columna derecha).</b> Cada PPSE sube y baja tan rápido que, cuando llega el siguiente, la membrana ya ha vuelto a −60 mV. Cada PPSE empieza de cero, es igual que el anterior y no se suman nunca. El profesor: «aunque se genera de nuevo el potencial postsináptico, da igual: es feliz e inocente, pero no se suma al primero, porque el primero ya ha desaparecido».</p>''')
A(fig(F.fig_temporal_graf()))
A('''<p><b>La gráfica completa de la diapositiva</b> es lo mismo visto de una vez: abajo, los cuatro potenciales de acción de la célula presináptica (iguales en A y en B, a la misma frecuencia); arriba, la célula postsináptica. En A, la línea de rayas marca lo que haría un PPSE solo (baja lentamente hasta −60), y cada nuevo PPSE se monta encima del anterior como una escalera hasta disparar. En B, cuatro jorobas separadas que vuelven siempre a −60.</p>''')
A(caja('Definición de sumación temporal (la del profesor)', '''<p>«Sumación temporal es la de <b>una única aferencia sináptica</b> en una célula postsináptica, de una sola aferencia. Dependiendo de su <b>frecuencia</b> y de la <b>τ de la célula postsináptica</b>, se sumará o no se sumará.» Es decir, dos cosas ayudan a sumar: que los potenciales de acción lleguen muy seguidos (frecuencia alta) y que la célula postsináptica sea lenta (τ grande).</p>
<p>Un matiz que añadió: la bajada del PPSE no depende solo de τ, también de lo rápido que se elimine el neurotransmisor de la hendidura sináptica.</p>'''))
A(diap(12, 120))

# =====================================================================
A('<h2>4.CONSTANTE DE LONGITUD DE LA MEMBRANA</h2>')
A('''<p>τ nos dice cómo cambia el voltaje en el <b>tiempo</b>. Pero un potencial postsináptico se genera en un punto de una dendrita y luego tiene que viajar por la membrana hasta el soma, que es donde se integra todo. El profesor: «aparte de cómo cambia el potencial en el tiempo, está el cómo cambia en el espacio». Y eso depende de la otra constante, la de longitud.</p>''')
A('<h3>Morfología neuronal (diapositiva 13)</h3>')
A(diap(13, 95))
A('''<p>La diapositiva enseña por qué esto importa: las neuronas no son bolitas. Hay cinco tipos dibujados: la <b>motoneurona de la médula espinal</b> (muchas dendritas alrededor del soma), la <b>célula mitral del bulbo olfatorio</b> (una dendrita larguísima que acaba en un penacho), la <b>célula piramidal de la corteza</b> (con una dendrita apical que sube muchísimo), la <b>célula de Purkinje del cerebelo</b> (un árbol dendrítico enorme y plano) y la <b>célula ganglionar</b>. El profesor señaló las piramidales: «tienen unas dendritas apicales muy, muy, muy largas». Una sinapsis en la punta de una de esas dendritas está a mucha distancia del soma, y la pregunta es cuánto de su señal llega.</p>''')
A('<h3>Modificación del potencial en una dendrita (diapositiva 14)</h3>')
A(fig(F.fig_dendrita_3d()))
A('''<p>El experimento: en un punto de una dendrita (o de un axón) se inyecta corriente con un electrodo, que hace lo mismo que una sinapsis excitadora. El profesor: «se podría hacer con un axón, que es mucho más bonito que una pipeta, liberando algo y haciendo que entrasen iones positivos a través de un receptor nicotínico». A lo largo de la dendrita hay electrodos de registro a distintas distancias.</p>
<p><b>Qué le pasa a la corriente</b> (dibujo): una vez dentro, la corriente avanza por el citoplasma (flecha marrón, corriente axial), pero la membrana no es un aislante perfecto, tiene canales abiertos. En cada tramo, parte de la corriente <b>se escapa hacia fuera por los canales</b> (flechas rojas). Lo que sigue avanzando es cada vez menos, y como el voltaje en cada punto depende de la corriente que llega ahí, el cambio de voltaje es cada vez más pequeño. Es como una manguera agujereada: cuanto más lejos, menos agua sale por los agujeros.</p>''')
A(fig(F.fig_trazas_dendrita()))
A('''<p><b>Panel B de la diapositiva (los recuadros).</b> Cada recuadro es lo que registra un electrodo durante el pulso, eje vertical en mV (de −65 a −59) y horizontal en ms. Junto al punto de inyección (recuadro 2, 0 mm) la respuesta es la más grande. Hacia los dos lados se hace cada vez más pequeña: a 2,5 mm apenas se mueve. El profesor: «al registrar cada pipetita que está más lejos, va registrando un potencial postsináptico cada vez más pequeño».</p>
<p><b>Panel C (la curva).</b> Se coge el máximo de cada recuadro y se pinta frente a la distancia. Sale un pico en el punto de inyección (≈ −60,5 mV) que cae a los dos lados <b>de forma exponencial</b> («tiene una caída monoexponencial») hasta el reposo (−65 mV). Fijaos en la línea del umbral, a −50: está muy por encima. Este PPSE, ni siquiera en su sitio, dispararía un potencial de acción; y lejos, todavía menos. Por eso hace falta sumar.</p>''')
A(mio('<p>Si os fijáis en los recuadros, los lejanos no solo son más pequeños: también suben <b>más despacio</b> (la esquina es más redondeada). Es porque, para llegar lejos, la corriente tiene que ir cargando por el camino el condensador de cada trozo de membrana; la dendrita actúa como un filtro que suaviza la señal. En mi dibujo está calculado así.</p>'))
A(diap(14, 115))

A('<h3>Circuito equivalente en una dendrita (diapositiva 15)</h3>')
A(fig(F.fig_escalera()))
A(f'''<p>Para modelar la dendrita se trocea en «parches» de membrana, cada uno de 1 cm (como en las prácticas de ordenador, dijo el profesor). Cada parche tiene su resistencia de membrana y su condensador, como la célula entera de antes, pero ahora todo va <b>por unidad de longitud</b>:</p>
<ul><li><b>r<sub>m</sub></b> (Ω·cm): la resistencia de membrana de ese tramo, la de sus canales, hacia fuera.</li>
<li><b>c<sub>m</sub></b>: la capacidad de la bicapa de ese tramo.</li>
<li><b>r<sub>a</sub></b> (Ω/cm): la <b>resistencia axial</b>, la del citoplasma, que une un parche con el siguiente. Es nueva: la corriente que avanza por dentro también encuentra resistencia.</li></ul>
<p>El profesor insistió en la diferencia de notación: «cuando hablábamos de toda la célula poníamos R mayúscula porque nos referíamos a toda la membrana. Ahora nos referimos a la resistencia de la membrana de una zona limitada, por unidad de longitud», con minúscula.</p>
<p><b>Cómo se lee el circuito.</b> La corriente que entra en un parche tiene dos opciones: o sale hacia fuera por r<sub>m</sub> (y c<sub>m</sub>), o sigue por r<sub>a</sub> al parche siguiente. Si r<sub>m</sub> es grande (difícil escapar) y r<sub>a</sub> pequeña (fácil avanzar), la corriente llega lejos. Ahí está toda la idea de λ.</p>''')
A(diap(15, 110))

A('<h3>La constante de longitud (diapositiva 16)</h3>')
A(fig(F.fig_lambda()))
A(f'''<p>La caída con la distancia sigue esta ecuación, que es igual que la de la bajada en el tiempo cambiando t por x y τ por λ:</p>
<div class="formula"><b>V<sub>x</sub> = V<sub>0</sub> · e<sup>−{FR('x', 'λ')}</sup></b></div>
<p>El profesor la leyó así: «ahora, aunque la morfología es igual, en abscisas no es tiempo, es distancia. Si hacemos x = 0, nos queda e⁰ = 1: el inicio es exactamente igual al voltaje máximo, V<sub>0</sub>. Y cuando x es infinito, e<sup>−∞</sup> = 0». Para definir λ se hace x = λ:</p>
<div class="formula">x = λ &nbsp;⟹&nbsp; V<sub>x</sub> = V<sub>0</sub> · e<sup>−1</sup> = V<sub>0</sub> · {FR('1', '2,72')} = <b>V<sub>0</sub> · 0,37</b></div>
<p>Es decir, <b>λ es la distancia a la que el voltaje ha caído al 37 % del inicial</b> (o ha perdido el 63 %, «que viene a ser decir lo mismo»). A 2λ queda el 14 % y a 3λ el 5 %.</p>
<p><b>La gráfica B de la diapositiva</b> es esa curva: un pico del 100 % en el punto donde entra la corriente (x = 0) y caída exponencial simétrica hacia los dos lados, porque la corriente se va por la dendrita en ambos sentidos. La gráfica A es el dibujo de la corriente: flechas gruesas cerca del electrodo que se van haciendo finas, como en mi dibujo de la dendrita.</p>
<div class="formula"><b>λ = √<span class="raiz">{FR('r<sub>m</sub>', 'r<sub>a</sub>')}</span></b></div>
<p>Y las unidades, como las hizo el profesor: r<sub>m</sub> va en Ω·cm y r<sub>a</sub> en Ω/cm. Al dividir, los ohmios se van y queda cm·cm = cm², y la raíz de cm² son cm: <b>λ es una distancia</b>, como tiene que ser.</p>''')
A(diap(16, 115))

A('<h3>Factores que modifican λ</h3>')
A(fig(F.fig_lambda_factores()))
A(f'''<p>Con λ = √({FR('r<sub>m</sub>', 'r<sub>a</sub>')}) se razona todo: λ crece si sube r<sub>m</sub> (cuesta más escaparse) o si baja r<sub>a</sub> (cuesta menos avanzar).</p>
<p><b>1. El grosor (la sección) del conductor: el más importante.</b> En clase el profesor preguntó de qué depende la resistencia axial, y una alumna dijo «de la longitud». Le contestó que la resistencia total sí, pero que r<sub>a</sub> es por unidad de longitud, así que no. «En dos palabras: la sección. Cuanto mayor sea el diámetro, menos resistencia opone al paso de iones. Cuanto menor sea r<sub>a</sub>, mayor es λ, lo que quiere decir que más lejos va a llegar.» Y añadió: «un poquito de aumento de radio implica un aumento grande del área, y por lo tanto una disminución grande de la resistencia axial» (el área de la sección crece con el radio al cuadrado).</p>
<p><b>2. El número de canales abiertos.</b> «Si hay pocos canales, la resistencia de la membrana, ¿es alta o baja? Alta. Como están en paralelo, cuantas más resistencias haya, menor es la resistencia total. De forma que cuantos menos canales haya, r<sub>m</sub> es mayor y λ es mayor: se va a perder menos corriente y va a llegar más lejos.»</p>
<p><b>3. La resistividad del citoplasma</b> (cuántos iones hay para llevar la carga). Más iones, menos resistividad, menos r<sub>a</sub>. Pero el profesor aclaró que entre mamíferos casi no cambia; solo se nota al comparar con animales marinos, cuyas concentraciones iónicas son «casi cuatro veces superiores». «Para comparar una dendrita gruesa de una dendrita fina, lo que cuenta es la sección.»</p>''')
A(mio(f'''<p><b>La fórmula de la sección</b> (las que faltan en la transcripción, donde dice «Y afecta mucho porque la sección:», seguramente eran estas). Para un cilindro de radio a: r<sub>a</sub> = {FR('ρ', 'π·a²')} (ρ, resistividad del citoplasma) y r<sub>m</sub> = {FR('R<sub>e</sub>', '2π·a')}, porque la membrana de 1 cm de dendrita es su perímetro. Juntándolas, λ = √({FR('R<sub>e</sub> · a', '2ρ')}): <b>λ crece con la raíz del radio</b>. Si duplico el diámetro, λ se multiplica por √2 ≈ 1,4; r<sub>a</sub> baja cuatro veces, pero r<sub>m</sub> también baja a la mitad porque hay el doble de membrana.</p>'''))

A('<h3>Propagación de un estímulo según la constante de longitud (diapositiva 17)</h3>')
A(fig(F.fig_propagacion_lambda()))
A('''<p>La neurona A dispara un potencial de acción y hace sinapsis en dos neuronas, B y C. En las dos, junto a la sinapsis, el PPSE es igual de grande (trazas de la izquierda). Pero la dendrita de B tiene λ = 1 mm y la de C λ = 0,1 mm. Lo que importa es cuánto llega a la <b>zona gatillo</b>, al principio del axón, que es donde se decide si se dispara (tema 12).</p>
<p>El profesor: «si λ es 0,1 con respecto a 1 mm, quiere decir que aquí cae 10 veces más rápido. Un potencial postsináptico que se ha generado aquí, cuando llega aquí es chiquito. Y si tiene una λ mayor, resulta que no es tan chiquito, prácticamente no ha disminuido nada». En B el PPSE llega casi entero a la zona gatillo; en C llega casi nada.</p>''')
A(diap(17, 95))

A('<h3>Significado funcional: la sumación espacial (diapositiva 18)</h3>')
A('''<p>«O si no se da en células distintas, sino que en una misma célula se dan dos estímulos, atendiendo a su λ se irán propagando y llegarán a un punto donde se sumen. Y cuando lleguen ahí, habrán sufrido un decremento mayor o menor dependiendo de la λ de su dendrita.» Eso es la <b>sumación espacial</b>: la suma de los potenciales que llegan <b>a la vez desde distintas aferencias</b> (distintas sinapsis, en distintos sitios del árbol dendrítico).</p>''')
A(fig(F.fig_espacial_vinetas()))
A('''<p><b>Cómo leer las viñetas</b> (que son las tres gráficas de la diapositiva). El electrodo registra en el soma. Si solo se activa la sinapsis 1 (estímulo pequeño), llega al soma un potencial pequeño. Si solo se activa la 2 (estímulo grande), uno mayor, pero todavía bajo el umbral. Si se activan <b>las dos a la vez</b>, en el soma se suman (la curva gruesa es la suma de las dos de rayas) y se llega al umbral. Cada contribución llega ya «disminuida» por el camino según la λ de su dendrita y la distancia desde la sinapsis al soma.</p>''')
A(diap(18, 100))
A(fig(F.fig_temporal_vs_espacial()))
A('''<table><tr><th></th><th>Sumación temporal</th><th>Sumación espacial</th></tr>
<tr><td><b>Cuántas aferencias</b></td><td>Una sola, que dispara varias veces seguidas</td><td>Varias distintas, que se activan a la vez</td></tr>
<tr><td><b>Qué constante manda</b></td><td>τ (constante de tiempo) de la célula postsináptica</td><td>λ (constante de longitud) de las dendritas</td></tr>
<tr><td><b>Qué la favorece</b></td><td>τ grande y frecuencia alta</td><td>λ grande (dendritas gruesas, pocos canales) y sinapsis cerca del soma</td></tr>
<tr><td><b>Diapositiva</b></td><td>12</td><td>17 y 18</td></tr></table>''')
A(caja('El resumen que hizo el profesor', '''<p>«Tenemos en este tema dos propiedades pasivas, que dependen solamente del condensador, de la resistencia de membrana y de la resistencia de membrana y axial por unidad de longitud. Y eso nos da una constante de tiempo (τ) y de espacio (λ) que nos dice cómo cambian los potenciales en el tiempo y en el espacio una vez que se han producido.»</p>'''))

# =====================================================================
A('<h2>5.EJERCICIOS RESUELTOS (MÍOS)</h2>')
A('<p>El profesor no puso problemas numéricos de este tema en clase, pero si cae alguno será de este tipo.</p>')
A(f'''<div class="prob"><div class="tit">Ejercicio 1 · τ de una célula esférica</div>
<p>Una célula esférica de radio 20 µm tiene una resistencia de membrana de 100 MΩ. ¿Cuánto vale τ? Si le inyecto 0,2 nA, ¿cuánto se despolariza al final y cuánto a los 5 ms?</p>
<p>1. Radio en cm: 20 µm = 2·10⁻³ cm. Superficie: 4π(2·10⁻³)² = 5,03·10⁻⁵ cm².<br>
2. C<sub>m</sub> = 1 {FR('µF', 'cm²')} × 5,03·10⁻⁵ cm² = 5,03·10⁻⁵ µF = <b>50 pF</b>.<br>
3. τ = R · C = 100·10⁶ Ω × 50·10⁻¹² F = 5·10⁻³ s = <b>5 ms</b>.<br>
4. Al final: ΔV = I · R = 0,2 nA × 100 MΩ = <b>20 mV</b>.<br>
5. A los 5 ms (t = τ): el 63 % de 20 = <b>12,6 mV</b>.</p></div>
<div class="prob"><div class="tit">Ejercicio 2 · ¿se suman o no?</div>
<p>Llegan dos PPSE separados 5 ms. ¿Qué queda del primero cuando llega el segundo, si τ = 1 ms o si τ = 10 ms?</p>
<p>Queda la fracción e<sup>−{FR('t', 'τ')}</sup>. Con τ = 1 ms: e⁻⁵ = 0,007, el <b>0,7 %</b>: nada, no se suman. Con τ = 10 ms: e<sup>−0,5</sup> = 0,61, el <b>61 %</b>, y el segundo sale desde ahí arriba: se suman. Es la diapositiva 12 con números.</p></div>
<div class="prob"><div class="tit">Ejercicio 3 · ¿cuánto llega al soma?</div>
<p>Una sinapsis a 2 mm del soma produce 10 mV allí mismo. ¿Cuánto llega al soma si λ = 1 mm? ¿Y si λ = 0,1 mm?</p>
<p>V = V<sub>0</sub> · e<sup>−{FR('x', 'λ')}</sup>. Con λ = 1 mm: 10 · e⁻² = 10 × 0,135 = <b>1,35 mV</b>. Con λ = 0,1 mm: 10 · e⁻²⁰ ≈ <b>0 mV</b>. Por eso las sinapsis lejanas en dendritas finas casi no cuentan, salvo que se sumen muchas.</p></div>
<div class="prob"><div class="tit">Ejercicio 4 · razonar sin números</div>
<p><b>a)</b> Si cierro la mitad de los canales de reposo, ¿qué les pasa a τ y a λ? Menos canales: R<sub>m</sub> y r<sub>m</sub> suben. τ = R · C sube (cambios más lentos) y λ = √({FR('r<sub>m</sub>', 'r<sub>a</sub>')}) sube (el potencial llega más lejos). Además, con la misma corriente la célula se despolariza más.</p>
<p><b>b)</b> Si duplico el diámetro de una dendrita, ¿qué pasa con λ? r<sub>a</sub> baja mucho (la sección va con el radio al cuadrado) y λ sube; la cuenta completa da λ × √2 ≈ 1,4.</p>
<p><b>c)</b> En la gráfica I/V de un canal, ¿por qué la recta no pasa por el origen? Porque la corriente es cero cuando la fuerza impulsora es cero, es decir, cuando V = E<sub>K</sub>, no cuando V = 0.</p></div>''')

A('<h2>6.LO QUE HAY QUE LLEVAR SABIDO</h2>')
A(f'''<ul>
<li>Membrana = circuito RC: <b>pila</b> (gradiente), <b>condensador</b> (bicapa), <b>resistencia</b> (canales). Goldman da el valor; R<sub>m</sub>, C<sub>m</sub> y r<sub>a</sub> dicen cómo cambia.</li>
<li>g = N · γ; <b>I<sub>K</sub> = g<sub>K</sub>(V<sub>m</sub> − E<sub>K</sub>)</b>; I<sub>iónica</sub> = suma de las de cada ion. Recta I/V con pendiente γ que corta en E (potencial de inversión).</li>
<li>Signo de cada pila: el + hacia el lado que ese ion dejaría positivo.</li>
<li>Resistencia de entrada: ΔV = I · R<sub>entrada</sub> (mesetas equiespaciadas, recta I/V). Célula pequeña: más R, más despolarización con la misma corriente.</li>
<li>C = ε · {FR('S', 'd')}; C<sub>e</sub> = 1 µF/cm², igual en todas; C<sub>m</sub> = C<sub>e</sub> · 4πr².</li>
<li>Q = C<sub>m</sub> · V<sub>m</sub>; <b>I<sub>c</sub> = C<sub>m</sub> · {FR('dV', 'dt')}</b>: solo mientras V cambia, y sin que ningún ion cruce la bicapa.</li>
<li>Pulso cuadrado: al principio todo carga el condensador (I<sub>c</sub>), al final todo sale por los canales (I<sub>i</sub>); I<sub>m</sub> = I<sub>i</sub> + I<sub>c</sub>. Subida y bajada exponenciales.</li>
<li><b>τ = R<sub>m</sub> · C<sub>m</sub></b>: tiempo al 63 % (en la bajada, queda el 37 %). τ grande, cambios lentos; la amplitud final la pone R.</li>
<li><b>Sumación temporal</b>: una aferencia, depende de la frecuencia y de τ.</li>
<li><b>λ = √({FR('r<sub>m</sub>', 'r<sub>a</sub>')})</b>: distancia al 37 %. Más grosor (menos r<sub>a</sub>) o menos canales (más r<sub>m</sub>) → λ mayor.</li>
<li><b>Sumación espacial</b>: distintas aferencias a la vez, depende de λ y de la distancia al soma.</li></ul>''')

A('</body></html>')
html = ''.join(H)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tema10_apuntes.html'), 'w').write(html)
print('ok', len(html))
