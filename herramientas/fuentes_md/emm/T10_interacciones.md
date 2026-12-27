<div class="cab" markdown="1">
<div class="t1">Tema 10 : Interacciones entre biomoléculas</div>
<div class="t2">2º CURSO / PRIMER CUATRIMESTRE</div>
<div class="n">JAVIER FALERO ÁLVAREZ</div>
<div class="g">GRADO EN BIOQUÍMICA · ESTRUCTURA DE MACROMOLÉCULAS</div>
<hr>
</div>

[[TOC]]

<div class="newpage"></div>

# 1.Las interacciones en la célula: difusión y encuentro <span class="nx">· solo leer</span>

Casi nada de lo que hace una proteína lo hace sola. Una enzima tiene que encontrarse con su sustrato, un receptor con su hormona, un transportador de electrones con su pareja redox, un factor de transcripción con su trozo de DNA. Todo el tema va de eso: **cómo se juntan dos moléculas, con qué fuerza se quedan juntas y cómo se mide**.

El primer paso es trivial de decir pero no de hacer: **para unirse, las dos moléculas tienen que encontrarse**. Y dentro de la célula nadie las lleva de la mano: se mueven al azar, chocando con el agua y con todo lo que tienen alrededor. Ese movimiento al azar es la **difusión**, y pone el límite de lo rápido que puede formarse cualquier complejo.

Además, la célula no es un tubo de ensayo con agua: está **abarrotada**. Hay unos 300–400 g/L de macromoléculas (proteínas, RNA, membranas), así que una proteína se mueve más bien como una persona intentando cruzar una discoteca llena que como alguien paseando por una plaza vacía. A esto se le llama **aglomeración** (*crowding*).

**¿De qué depende lo rápido que se mueve una molécula?** Se mide con el **coeficiente de difusión, D** (en m²/s o cm²/s): cuanto mayor es D, más deprisa se aleja la molécula de donde estaba. D depende de dos cosas, y es fácil de entender pensando en una pelota que se mueve dentro de un líquido:

- de la **energía térmica** que la empuja (los golpes de las moléculas de agua), que crece con la temperatura: es **k<sub>B</sub>T**;
- del **rozamiento** que la frena, que es mayor cuanto más **grande** es la molécula (radio **r**) y cuanto más **viscoso** es el medio (viscosidad **η**). Para una esfera, ese rozamiento vale **f = 6πηr**.

Juntando las dos cosas sale la **ecuación de Stokes-Einstein**, que ya salió en el DLS del Tema 2:

<div class="fml">D = k<sub>B</sub>T / f = k<sub>B</sub>T / (6π·η·r)</div>

Léela así: **más temperatura, más rápido; más grande o más viscoso, más lento**. En el citoplasma, con tanta aglomeración, la viscosidad efectiva es varias veces la del agua y D es varias veces menor.

**¿Cuántas veces chocan dos moléculas por segundo?** Si las dos difunden al azar, el número de encuentros por segundo depende de lo rápido que se mueven (D<sub>A</sub> + D<sub>B</sub>) y de lo grande que es la «diana» (la distancia r<sub>AB</sub> a la que se consideran en contacto). Eso da la **constante de encuentro**, k<sub>enc</sub> = 4·10³·π·N<sub>0</sub>·r<sub>AB</sub>·(D<sub>A</sub> + D<sub>B</sub>) M⁻¹s⁻¹ (N<sub>0</sub>, número de Avogadro). Para moléculas pequeñas sale del orden de **10⁹–10¹⁰ M⁻¹s⁻¹**, y es la velocidad **máxima** posible para una reacción: nada puede unirse más deprisa de lo que tarda en encontrarse. Para dos proteínas la velocidad real de unión es bastante menor, porque **no basta con chocar**: tienen que chocar **por la cara correcta**, y la mayoría de los choques no sirven (⚠️ el rango típico de 10⁵–10⁷ M⁻¹s⁻¹ para proteínas no está en la diapositiva).

**Un truco de la célula: buscar en menos dimensiones (canalización).** Imagina que has perdido las llaves en un campo de fútbol. Si las buscas andando al azar por todo el campo (3D, en el aire, si pudieras volar) tardas muchísimo; si sabes que están sobre la línea de banda y la recorres de punta a punta (1D), las encuentras enseguida. Berg y von Hippel calcularon el tiempo medio que tarda una molécula en encontrar una diana de tamaño ρ a una distancia R, según en cuántas dimensiones busque:

- en **3D** (por todo el volumen): τ<sub>3D</sub> = (R²/3D<sub>3D</sub>)·(R/ρ), que crece muy deprisa con R;
- en **2D** (pegada a una membrana): τ<sub>2D</sub> = (R²/2D<sub>2D</sub>)·ln(R/ρ);
- en **1D** (deslizándose a lo largo del DNA): τ<sub>1D</sub> = R²/3D<sub>1D</sub>.

No hace falta saberse las fórmulas: lo que importa es que **cuantas menos dimensiones, más rápida es la búsqueda**, sobre todo a distancias grandes. Así encuentran su sitio los **factores de transcripción** (primero se pegan al DNA en cualquier sitio y luego resbalan por él) y así se pasan los electrones los transportadores de la mitocondria, que forman **supercomplejos** para no tener que buscarse por todo el volumen. Las **modificaciones postraduccionales** pueden cambiar estas rutas: el citocromo c fosforilado, por ejemplo, se mueve de forma distinta (Moreno-Beltrán 2017).

[[IMG img/emm10/c10_difusion.jpg 84% fija]]
<p class="cap"><b>Cómo leer la figura.</b> Izquierda: D frente al radio de la molécula (Stokes-Einstein a 25 °C). Las dos curvas caen: cuanto más grande, más lenta. La discontinua es un citoplasma unas 5 veces más viscoso que el agua: todo va 5 veces más despacio. Derecha: tiempo que se tarda en encontrar la diana según la distancia, buscando en 3D, 2D o 1D (Berg-von Hippel, con valores típicos). A distancias pequeñas da casi igual; a distancias grandes, la búsqueda en 1D es órdenes de magnitud más rápida.</p>

# 2.Cómo se forma un complejo: el paisaje de energía <span class="bx">· base para el examen</span>

Ya sabemos que las proteínas tienen que encontrarse. Pero ¿qué pasa justo cuando se encuentran? No se «encajan» de golpe como dos piezas de Lego: el proceso tiene **etapas**, y se entiende muy bien con un **paisaje de energía**, que es un dibujo de la energía libre del sistema según lo cerca y lo bien orientadas que estén las dos proteínas. Como una bola que rueda por un terreno, el sistema tiende a caer a los **valles** (estados estables).

Para ver ese paisaje, el grupo del profesor usa **dinámica browniana** (BD): una simulación por ordenador en la que las proteínas se mueven al azar, como en la difusión, pero sintiendo las fuerzas **electrostáticas** entre ellas. Se repite millones de veces y se cuenta dónde pasan más tiempo. Salen **tres zonas**:

1. **Proteínas libres.** Están lejos y cada una va a lo suyo; no se notan.
2. **Complejo de encuentro.** Las dos proteínas ya están juntas, pero **no en una posición fija**: se tocan por muchas caras distintas, ruedan una sobre otra, se separan y vuelven a tocarse. En el paisaje es un valle **ancho y poco profundo**: muchas posiciones con energía parecida y ninguna muy estable. La electrostática ayuda a que caigan en él (las cargas opuestas se atraen y orientan a las proteínas de forma aproximada).
3. **Complejo específico** (el funcional). Desde el complejo de encuentro, las proteínas **se van reorientando** hasta dar con la posición buena; entonces se expulsan las moléculas de agua que había entre ellas (**desolvatación**) y se forman los contactos definitivos. Es un valle **estrecho y profundo**: una sola orientación, muy estable.

La idea importante: **el complejo de encuentro es un paso intermedio que acelera la unión**, porque reduce la búsqueda de 3D a «rodar por la superficie» de la otra proteína (otra vez, menos dimensiones).

[[IMG img/emm10/c10_paisaje.jpg 82% fija]]
<p class="cap"><b>Cómo leer la figura.</b> Arriba: la energía libre (eje vertical) a lo largo del camino de unión (eje horizontal, de lejos a juntas). A la derecha, las proteínas libres (energía alta y plana); en el centro, el valle ancho y poco profundo del complejo de encuentro; a la izquierda, el pozo estrecho y profundo del complejo específico. Abajo, en 3D y con los mismos colores: barnasa (azul) y barstar (rojo) libres, que pueden chocar por cualquier cara, y su complejo específico real (PDB 1BRS), con una única orientación.</p>

# 3.Afinidad y cinética: K<sub>D</sub>, k<sub>on</sub>, k<sub>off</sub> y vida media <span class="ex">· ha caído en examen</span>

Este apartado es **la base de todo el tema**: ITC, SPR y RMN miden, de una forma u otra, estos mismos números. Así que vamos despacio.

**La reacción.** Una proteína M y su pareja L (otra proteína o un ligando pequeño) se unen para dar el complejo C, y el complejo se puede volver a separar:

<div class="fml">M + L ⇌ C</div>

Hay, por tanto, **dos velocidades**:

- La de **unión** (hacia la derecha). Cuantas más M y más L haya, más choques y más complejos se forman por segundo: velocidad = **k<sub>on</sub>·[M]·[L]**. La constante **k<sub>on</sub>** (constante de asociación) dice **lo fácil que es formar el complejo**; como multiplica dos concentraciones, sus unidades son **M⁻¹s⁻¹**.
- La de **separación** (hacia la izquierda). Cada complejo tiene una cierta probabilidad por segundo de romperse, así que cuantos más complejos haya, más se rompen: velocidad = **k<sub>off</sub>·[C]**. La constante **k<sub>off</sub>** (constante de disociación) dice **lo fácil que es romper el complejo**; sus unidades son **s⁻¹**.

**El equilibrio y la K<sub>D</sub>.** Si dejas pasar el tiempo, llega un momento en que se forman tantos complejos por segundo como se rompen: es el **equilibrio**. Igualando las dos velocidades, k<sub>on</sub>[M][L] = k<sub>off</sub>[C], y reordenando:

<div class="fml">K<sub>D</sub> = [M]·[L] / [C] = k<sub>off</sub> / k<sub>on</sub></div>

La **constante de disociación K<sub>D</sub>** tiene unidades de **concentración** (M) y es **la forma estándar de dar la afinidad**. Cómo interpretarla:

- Si en la fórmula pones [M] = [C] (la mitad de la proteína está libre y la otra mitad unida), queda K<sub>D</sub> = [L]. Es decir: **K<sub>D</sub> es la concentración de ligando libre a la que la mitad de la proteína está ocupada**.
- Por eso, **cuanto menor es la K<sub>D</sub>, más afín es la unión**: basta muy poco ligando para ocupar la mitad. Una K<sub>D</sub> de nM es una unión fuerte; una de mM, muy débil.
- Y como K<sub>D</sub> = k<sub>off</sub>/k<sub>on</sub>, una unión puede ser fuerte porque se forma muy fácilmente (k<sub>on</sub> alta) o porque se rompe muy poco (k<sub>off</sub> baja).

A veces se usa la inversa, la **constante de asociación K<sub>a</sub> = 1/K<sub>D</sub>** (M⁻¹); ahí, cuanto mayor, más afín. **Cuidado con no confundirlas**.

**¿Qué fracción de la proteína está unida?** Se llama **grado de saturación, α**. Sale de la misma K<sub>D</sub>:

<div class="fml">α = [C] / [M]<sub>total</sub> = [L] / (K<sub>D</sub> + [L])</div>

Comprueba que tiene sentido: sin ligando ([L] = 0), α = 0; con [L] = K<sub>D</sub>, α = 1/2; con muchísimo ligando ([L] ≫ K<sub>D</sub>), α → 1 (todo unido). Es una **hipérbola**, y en escala logarítmica de [L] se ve como una **sigmoide** centrada en K<sub>D</sub>.

**¿Cuánto dura un complejo?** Depende solo de **k<sub>off</sub>**. Si quitas todo el ligando libre (por ejemplo, lavando), los complejos se van rompiendo y su número cae de forma **exponencial**: [C] = [C]<sub>0</sub>·e<sup>−k<sub>off</sub>·t</sup>. De ahí:

- **Tiempo de vida medio del complejo: λ = 1/k<sub>off</sub>.**
- **Vida media** (tiempo para que se rompa la mitad): **t<sub>1/2</sub> = ln 2 / k<sub>off</sub> ≈ 0,69/k<sub>off</sub>**.

En farmacología a 1/k<sub>off</sub> se le llama **tiempo de residencia**: cuánto tiempo pasa el fármaco pegado a su diana (lo verás en el P3).

**La energía libre de unión.** La K<sub>D</sub> se puede pasar a energía con **ΔG° = RT·ln K<sub>D</sub>** (con K<sub>D</sub> en M). Como K<sub>D</sub> es menor que 1 M, el logaritmo es negativo y **ΔG° < 0: la unión es espontánea**. Cuanto menor la K<sub>D</sub>, más negativa ΔG°. Cada factor 10 en K<sub>D</sub> son unos 1,4 kcal/mol a 25 °C.

**Lo que hay que retener:** dos complejos con la **misma K<sub>D</sub>** pueden comportarse de forma muy distinta: uno se forma y se rompe en milisegundos (k<sub>on</sub> y k<sub>off</sub> grandes) y otro tarda horas en romperse (k<sub>on</sub> y k<sub>off</sub> pequeñas). Las técnicas **de equilibrio** (ITC, valoraciones por RMN o fluorescencia) solo ven la K<sub>D</sub>; para separar k<sub>on</sub> y k<sub>off</sub> hace falta una técnica **cinética**, que siga la unión en el tiempo (SPR).

[[IMG img/emm10/c10_kd.jpg 80% fija]]
<p class="cap"><b>Cómo leer la figura.</b> Arriba a la izquierda: fracción de proteína unida (α) frente a la concentración de ligando libre, en escala logarítmica, para tres K<sub>D</sub>. Las tres curvas tienen la misma forma pero desplazada: el punto marca α = 0,5, que cae justo en [L] = K<sub>D</sub>. Cuanto más a la izquierda, más afín. Arriba a la derecha: complejo que queda con el tiempo tras quitar el ligando libre, para tres k<sub>off</sub>; la línea de puntos marca la vida media de cada una. Abajo, en 3D: la interfaz barnasa (azul)–barstar (rojo), una de las uniones entre proteínas más fuertes que se conocen (K<sub>D</sub> ≈ 10⁻¹⁴ M); los residuos que tocan a la otra proteína están en barras. La superficie enterrada está calculada sobre la estructura 1BRS.</p>

**Tipos de complejos (Nooren y Thornton).** Con estas ideas se clasifican los complejos de proteínas según cuánto duran y si las proteínas pueden existir solas:

- **Obligados**: las subunidades **no existen solas** (no se pliegan o no son estables por separado). Son **permanentes**. Por ejemplo, muchos oligómeros.
- **No obligados**: cada proteína existe y es estable por separado. Pueden ser:
  - **permanentes**: una vez formados, no se separan en la vida de la célula (K<sub>D</sub> muy baja). Por ejemplo, barnasa–barstar o anticuerpo–antígeno;
  - **transitorios**: se forman y se rompen continuamente (K<sub>D</sub> de µM a mM). El ejemplo típico son los **complejos redox** (citocromo c, plastocianina, ferredoxina): se juntan, se pasan un electrón en milisegundos y se sueltan para ir a por la siguiente pareja. Si se quedaran pegados, la cadena de transporte se atascaría.

Algunos complejos transitorios se vuelven **permanentes** si cambian las condiciones (una fosforilación, la unión de un ligando).

# 4.Calorimetría isotérmica de titulación (ITC) <span class="ex">· ha caído en examen</span>

## 4.1 La idea y el aparato

**La idea.** Cuando dos moléculas se unen, se forman enlaces (puentes de H, pares iónicos, contactos de van der Waals) y se rompen otros (con el agua). El balance de todo eso es un **calor**: la unión **libera** calor (exotérmica) o lo **absorbe** (endotérmica). Si vamos añadiendo ligando a la proteína **poco a poco** y medimos el calor de cada adición, podemos seguir cuánta unión se produce en cada paso. Eso es la ITC.

**El aparato.** Tiene **dos celdas idénticas** dentro de una **camisa adiabática** (aislada, para que no entre ni salga calor de fuera):

- la **celda de referencia**, con agua o tampón, que no hace nada;
- la **celda de muestra**, con la proteína **M** disuelta.

Una **jeringa** con el **ligando L** (concentrado) inyecta pequeñas alícuotas, una cada pocos minutos, en la celda de muestra, mientras un agitador lo mezcla.

**Qué se mide realmente.** El aparato mantiene las dos celdas **a la misma temperatura** todo el rato (por eso es **isotérmica**). Lo hace con unas resistencias que calientan cada celda. Si en la celda de muestra la unión **libera calor**, esa celda se calentaría sola, así que el aparato le tiene que dar **menos** potencia que a la de referencia para que sigan iguales; si la unión **absorbe** calor, le tiene que dar **más**. Lo que registra es esa **diferencia de potencia** (en µcal/s) frente al tiempo. Cada inyección da un **pico**. En la mayoría de los aparatos los picos **exotérmicos salen hacia abajo**, pero eso depende del aparato y de cómo se dibuje: **mira siempre la flecha «EXO»** del eje.

**Por qué el calor es la entalpía.** La medida se hace a **presión constante** (la atmosférica), y a presión constante el calor intercambiado es, por definición, el **cambio de entalpía**: **q = ΔH**. Por eso la ITC mide **directamente la ΔH de unión**, sin suponer nada.

[[IMG img/emm10/c10_aparatos.jpg 80% fija]]
<p class="cap"><b>Cómo leer la figura.</b> Izquierda: la ITC, con la camisa adiabática, la celda de referencia, la de muestra con la proteína (círculos) y la jeringa que inyecta el ligando (puntos). Derecha: la SPR, que se explica en el apartado 5.</p>

## 4.2 Del termograma a la isoterma: K<sub>D</sub>, n y ΔH

**El termograma** (la gráfica de arriba en todas las ITC) es la potencia frente al tiempo, con un pico por inyección. Piensa en lo que pasa en la celda inyección a inyección:

1. **Primeras inyecciones.** La proteína está casi toda libre. Casi todo el ligando que entra **se une**, así que cada inyección da el **máximo** de calor: picos **grandes** y casi iguales.
2. **Inyecciones intermedias.** Ya hay mucha proteína ocupada. Del ligando que entra, solo una parte encuentra proteína libre: el calor de cada inyección **baja**.
3. **Últimas inyecciones.** La proteína está **saturada**: el ligando que entra ya no tiene dónde unirse. Solo queda un calor pequeño, el de **mezclar** el ligando con el tampón (**calor de dilución**, apartado 4.4): picos pequeños e iguales.

**La isoterma de unión** (la gráfica de abajo) se obtiene **integrando** cada pico (su área es el calor total de esa inyección) y dividiéndolo por los **moles de ligando inyectados**. Así se obtiene el calor **por mol de ligando** (kcal/mol), y se representa frente a la **relación molar L:M** que hay en la celda después de cada inyección. Sale una **curva en forma de S** (sigmoide). Se ajusta a un modelo de unión y de ella se leen tres cosas:

- **ΔH (entalpía de unión):** la **altura del escalón**, desde la meseta inicial (todo el ligando se une) hasta la final (nada se une).
- **n (estequiometría):** la **relación molar del punto de inflexión** (el centro de la S). Tiene sentido: el escalón ocurre cuando se acaban los sitios libres, y eso pasa cuando has añadido tantos ligandos como sitios hay. Si n = 1, un ligando por proteína; n = 0,5, un ligando por cada dos proteínas (por ejemplo, uno por dímero); n = 2, dos ligandos por proteína.
- **K<sub>D</sub> (afinidad):** la **pendiente** del tramo central. Si la unión es muy fuerte, el ligando se une todo hasta que se acaban los sitios y luego nada: escalón **casi vertical**. Si es débil, siempre queda ligando libre y la transición es **suave**.

Con K<sub>D</sub> y ΔH se calcula el resto: **ΔG = RT·ln K<sub>D</sub>** y, de **ΔG = ΔH − TΔS**, se despeja **TΔS = ΔH − ΔG**. Es decir, **un solo experimento da toda la termodinámica de la unión** (K<sub>D</sub>, n, ΔH, ΔG y ΔS), sin marcar nada y en disolución. Esa es la gran ventaja de la ITC.

[[IMG img/emm10/c10_itc.jpg 80% fija]]
<p class="cap"><b>Cómo leer la figura.</b> Termogramas (arriba) e isotermas (abajo) calculados con el modelo de un tipo de sitios (K<sub>D</sub> = 0,5 µM, ΔH = −10 kcal/mol, más un calor de dilución pequeño). En azul, n = 1; en rojo, n = 0,5 (un ligando por cada dos proteínas, como el dGMP en la PfTMK). Fíjate en que la única diferencia entre las dos es <b>dónde</b> está el escalón: en el eje X, en 1 o en 0,5. Las marcas de color dicen dónde se lee cada parámetro: verde, ΔH (altura); morado, n (inflexión); naranja, K<sub>D</sub> (pendiente).</p>

El ejemplo de la diapositiva es el antibiótico **vancomicina** unido al péptido **L-Lys-D-Ala-D-Ala**, que es el extremo de las cadenas de la pared bacteriana al que se pega el antibiótico para bloquearla: la unión es exotérmica y la inflexión cae en la relación molar 1 (un péptido por vancomicina).

## 4.3 La forma de la curva: el valor c y el signo

⚠️ **Esto no viene en las diapositivas**, pero hace falta para entender por qué muchas ITC de los papers «salen raras».

Que la isoterma tenga una S bonita **no depende solo de la afinidad**, sino de la afinidad **comparada con la concentración de proteína** en la celda. Se resume en un número, el **valor c**:

<div class="fml">c = n·[M]<sub>celda</sub> / K<sub>D</sub></div>

Piénsalo así: si la proteína está **mucho más concentrada que la K<sub>D</sub>**, cada ligando que entra encuentra sitio y se une (unión «a tope» hasta saturar); si está **mucho más diluida que la K<sub>D</sub>**, la mayor parte del ligando se queda libre aunque haya sitios.

- **c entre ~10 y ~1000**: la S se ve entera; se obtienen bien **K<sub>D</sub>, n y ΔH**.
- **c muy bajo (≪ 10)**, porque la unión es débil o hay poca proteína: la curva es casi **una recta inclinada**, sin escalón ni meseta final. La K<sub>D</sub> sale con mucho error y **n no se puede fijar** (lo verás en el P1, con el compuesto A6).
- **c muy alto (≫ 1000)**, porque la unión es muy fuerte: la curva es un **escalón vertical**. n y ΔH se leen perfectamente, pero la K<sub>D</sub> **no**, porque cualquier K<sub>D</sub> muy pequeña da el mismo escalón vertical (P2, el Ap₄A). La solución es la **ITC de desplazamiento** (apartado 4.6).

**El signo no dice la afinidad.** Una unión **endotérmica** (ΔH > 0, picos hacia el otro lado) puede ser muy fuerte: ocurre cuando la entropía la impulsa (apartado 4.5). Lo que dice cuánto se une es **ΔG** (es decir, K<sub>D</sub>), no el signo ni el tamaño de ΔH.

[[IMG img/emm10/c10_itc_c.jpg 86% fija]]
<p class="cap"><b>Cómo leer la figura.</b> Izquierda: isotermas con la misma ΔH y distinto valor c. Con c = 1 es casi una recta; con c entre 10 y 1000, una S; con c = 10⁵, un escalón vertical. Derecha: una unión exotérmica (azul, por debajo de cero) y otra endotérmica (rojo, por encima) con la misma K<sub>D</sub>: el signo cambia, la forma no.</p>

## 4.4 El calor de dilución y los controles

En la ITC el aparato mide **todo** el calor que se produce en la celda en cada inyección, no solo el de la unión. Hay varias fuentes:

<div class="fml">q<sub>medido</sub> = q<sub>unión</sub> + q<sub>dilución</sub> + q<sub>otros</sub> + q<sub>inyección</sub></div>

- **q<sub>dilución</sub>**: el ligando sale de la jeringa muy concentrado y se diluye en la celda. Si el ligando **se autoasocia** (le pasa a muchos péptidos y proteínas, que se deshacen al diluirse) o si el tampón de la jeringa no es **exactamente igual** que el de la celda (otro pH, otra sal, un poco de DMSO), esa mezcla da calor aunque no haya unión.
- **q<sub>otros</sub>**: por ejemplo, la **ionización del tampón**: si al unirse se liberan o se captan protones, el tampón los capta o los cede, y eso tiene su propia ΔH. También cambios de conformación.
- **q<sub>inyección</sub>**: el pequeño calor mecánico de inyectar y agitar.

**Cómo se corrige:** se **dializan** los dos componentes en el **mismo** tampón y se hace un **experimento control**: inyectar el ligando sobre **tampón solo**, sin proteína. Lo que da el control es el calor de dilución, y se **resta** al experimento real.

Un caso de examen (la SLR1, EX-3): el calor de dilución del ligando es **endotérmico** y el de unión, **exotérmico**. Al principio los dos se compensan y los picos son casi nulos; al saturarse la proteína ya no hay unión y solo queda la dilución, con picos endotérmicos.

## 4.5 Firmas termodinámicas: qué impulsa la unión

Sabemos que para que haya unión ΔG tiene que ser negativa. Pero ΔG = ΔH − TΔS tiene **dos términos**, y la ITC los da por separado. Eso dice **por qué** se unen las moléculas:

- **ΔH negativa (entalpía favorable)**: al unirse se forman **interacciones mejores** que las que había con el agua: **puentes de H**, **pares iónicos** y contactos de **van der Waals** bien encajados.
- **−TΔS negativa (entropía favorable)**: el sistema gana desorden. La causa típica es el **efecto hidrofóbico**: las superficies apolares tienen moléculas de agua ordenadas a su alrededor; al juntarse esas superficies, el agua se libera y gana libertad. Por el contrario, la entropía es **desfavorable** cuando la proteína o el ligando **pierden movilidad** al unirse (se quedan rígidos).

Se llama **firma termodinámica** a esa combinación de ΔH y −TΔS. Dos ligandos con la **misma K<sub>D</sub>** pueden tener firmas muy distintas: uno pegado sobre todo por puentes de H (dirigido por entalpía) y otro sobre todo por efecto hidrofóbico (dirigido por entropía). En el diseño de fármacos contra la **proteasa del VIH** se vio que los inhibidores modernos (como el **amprenavir** y sus sucesores) ganan afinidad con una **ΔH más favorable**, a base de puentes de H con la cadena principal del sitio activo (⚠️ que esto los haga menos sensibles a las mutaciones de resistencia no lo dijo el profesor).

[[IMG img/emm10/c10_firmas.jpg 74% fija]]
<p class="cap"><b>Cómo leer la figura.</b> Arriba: tres uniones con el mismo ΔG = −10 kcal/mol (barra morada) pero distinta firma (valores ilustrativos). En la primera casi todo es ΔH (azul); en la última casi todo es −TΔS (rojo), y ΔH incluso es desfavorable. Abajo, en 3D: la proteasa del VIH-1 (dos cadenas, azul y azul claro) con el amprenavir (verde, PDB 3NU3). Las líneas discontinuas son los puentes de H del inhibidor, calculados sobre la estructura (≤ 3,3 Å); en morado, los colgajos (<i>flaps</i>) que se cierran encima del inhibidor.</p>

**Compensación entalpía-entropía.** Muchas veces, un cambio que hace **más negativa ΔH** (más contactos) hace también **más desfavorable la entropía** (todo queda más rígido), y ΔG casi no cambia. Lo viste en la PfTMK: el dGMP desprende más calor que el dTMP, pero no se une más fuerte.

## 4.6 ITC de desplazamiento

**El problema.** Si un ligando **A** se une **muy fuerte**, su isoterma es un escalón vertical (c muy alto) y la K<sub>D</sub> no se puede medir.

**El truco.** Se **satura primero la proteína con otro ligando B más débil** que ocupe el mismo sitio, y luego se titula con A. Ahora A, para unirse, tiene que **echar a B**, y eso le cuesta: su afinidad **aparente** baja lo suficiente como para que la curva tenga pendiente y se pueda medir. La relación es:

<div class="fml">K<sub>D</sub><sup>A|B</sup> = K<sub>D</sub><sup>A</sup>·(1 + [B]/K<sub>D</sub><sup>B</sup>)</div>

K<sub>D</sub><sup>A|B</sup> es la K<sub>D</sub> aparente de A en presencia de B. Cuanto más B haya y más fuerte se una B (K<sub>D</sub><sup>B</sup> pequeña), mayor el paréntesis y más «débil» parece A. Se hacen **tres experimentos**: B solo (da K<sub>D</sub><sup>B</sup>), A sobre la proteína con B (da K<sub>D</sub><sup>A|B</sup>) y, despejando, sale la **K<sub>D</sub><sup>A</sup>** real. El ejemplo de la diapositiva: la **proteasa del VIH** titulada con **amprenavir** (A, fuertísimo), con **acetil-pepstatina** (B, débil) y, por último, la proteasa con acetil-pepstatina titulada con amprenavir.

[[IMG img/emm10/c10_desplaz.jpg 80% fija]]
<p class="cap"><b>Cómo leer la figura.</b> Isotermas calculadas (valores ilustrativos). Negro: A sola, un escalón vertical del que no se puede sacar la K<sub>D</sub>. Azul: B sola, una curva suave (débil). Rojo: A inyectada sobre la proteína saturada con B: ahora la curva tiene pendiente y la K<sub>D</sub> aparente se puede ajustar.</p>

## 4.7 Errores típicos al leer una ITC

- «Los picos hacia abajo son endotérmicos». Depende del aparato: **mira la flecha EXO**. En la mayoría, abajo = exotérmico.
- «La reacción pasa de exotérmica a endotérmica al saturarse» (respuesta de compañeros en la SLR1, EX-3). La **unión** tiene siempre el mismo ΔH; lo que cambia es **cuánta unión hay** en cada inyección. Al final solo queda la **dilución**, que puede tener otro signo.
- «Mayor |ΔH| = más afinidad». La afinidad la da **ΔG** (la K<sub>D</sub>), no ΔH (EX-2).
- «Si no hay sigmoide, no hay unión». Puede ser una unión **débil** (c bajo) o **inespecífica**. Lo que sí se puede decir es que no hay unión **saturable** medible en ese rango (EX-1).
- Leer n sin saber **qué va en la celda y qué en la jeringa**. n = 0,5 con la proteína en la celda es «un ligando por cada dos proteínas»; si se invierten, sería al revés.

# 5.Resonancia de plasmón superficial (SPR) <span class="ex">· ha caído en examen</span>

## 5.1 La idea y el fundamento

**La idea.** Se **pega una de las dos moléculas a una superficie** y se hace **pasar la otra por encima** en disolución. Si se une, **se acumula masa sobre la superficie**, y el aparato detecta esa masa acumulada, segundo a segundo. Así se ve la unión **en tiempo real**: cómo se forma y cómo se deshace, sin marcar nada.

**Cómo detecta la masa.** La superficie es una lámina muy fina de **oro** (unos 50 nm) sobre un vidrio. Por debajo, a través de un **prisma**, se ilumina el oro con luz **polarizada** y se mide la luz que se **refleja**. Casi toda se refleja, salvo a un **ángulo** concreto: a ese ángulo la energía de la luz se transfiere a los electrones del oro, que oscilan todos juntos (eso es un **plasmón**), y la luz reflejada cae a un **mínimo**. Ese ángulo de resonancia es muy sensible al **índice de refracción** de lo que hay justo al otro lado del oro, en los primeros ~200 nm. Y el índice de refracción cambia cuando se acumula proteína: **más masa pegada, más se desplaza el ángulo**.

En la jerga de SPR, la molécula que se inmoviliza se llama **ligando** y la que se hace pasar, **analito** (aunque biológicamente sea al revés). La señal se da en **unidades de respuesta (RU)**, proporcionales a la masa unida (⚠️ la equivalencia 1 RU ≈ 1 pg/mm² no está en la diapositiva).

## 5.2 Cómo se pega la molécula: la inmovilización

Hay que fijar una de las moléculas a la superficie sin estropearla. El chip suele llevar una capa de **dextrano carboximetilado** (el chip **CM5**), con grupos carboxilo a los que se puede anclar. Tres formas, de la diapositiva:

- **Adsorción física**: se pega sin más. Es lo más sencillo y lo menos controlado.
- **Unión covalente**: por ejemplo, el **acoplamiento por aminas**, que une las Lys de la proteína a los carboxilos activados del chip. Es firme, pero la proteína queda en orientaciones al azar, y si alguna Lys está en el sitio de unión, se estropea.
- **Por afinidad**: el chip lleva una molécula que captura a la nuestra por una etiqueta: **estreptavidina–biotina** (la proteína va biotinilada; K<sub>D</sub> ≈ 10⁻¹⁴ M, prácticamente irreversible), **antígeno–anticuerpo** o **Ni²⁺–cola de His**. La proteína queda **orientada** siempre igual.

Siempre se usa un **canal de referencia** sin ligando (o con una proteína irrelevante) y su señal se **resta**: así se elimina el salto de señal que da el propio tampón y la unión inespecífica a la superficie.

## 5.3 El sensorgrama: k<sub>on</sub>, k<sub>off</sub> y K<sub>D</sub>

La gráfica de un SPR se llama **sensorgrama**: respuesta (RU) frente al tiempo. Siempre tiene las mismas fases:

1. **Línea base**: solo pasa tampón; la señal es plana.
2. **Asociación**: empieza a pasar el analito y la señal **sube**, porque se van formando complejos. Al principio sube deprisa (hay muchos sitios libres) y luego se frena.
3. **Equilibrio (meseta)**: la señal se estabiliza en un valor **R<sub>eq</sub>**. No es que se haya parado la unión: es que se forman tantos complejos por segundo como se rompen.
4. **Disociación**: se vuelve a pasar tampón sin analito. Ya no se forman complejos, solo se rompen, y la señal **baja** de forma exponencial. **Lo rápido que baja depende solo de k<sub>off</sub>**.
5. **Regeneración**: se pasa una disolución agresiva (pH bajo o sal alta) que despega lo que quede, y el chip está listo para la siguiente inyección.

**Cómo se sacan los números.** Se repite a **varias concentraciones** de analito y se ajustan todas las curvas a la vez con el modelo de unión del apartado 3:

- de la **disociación** sale **k<sub>off</sub>** (la caída exponencial);
- de la **asociación** sale **k<sub>on</sub>** (la subida es más rápida cuanto más analito hay: su velocidad es k<sub>on</sub>·C + k<sub>off</sub>);
- y con las dos, **K<sub>D</sub> = k<sub>off</sub>/k<sub>on</sub>**.

También se puede sacar la K<sub>D</sub> **del equilibrio**, sin cinética: se representa la altura de la meseta (R<sub>eq</sub>) frente a la concentración; sale una **hipérbola** (la misma α del apartado 3) que llega a la mitad de su máximo justo en **C = K<sub>D</sub>**. Y la **vida media del complejo** es **t<sub>1/2</sub> = ln 2/k<sub>off</sub>**.

[[IMG img/emm10/c10_spr.jpg 84% fija]]
<p class="cap"><b>Cómo leer la figura.</b> Arriba a la izquierda: sensorgramas calculados con el modelo 1:1 (k<sub>on</sub> = 10⁵ M⁻¹s⁻¹, k<sub>off</sub> = 10⁻² s⁻¹) a seis concentraciones, con las fases marcadas encima. Cuanto más concentrado, más alta la meseta; la disociación tiene la misma forma en todas porque solo depende de k<sub>off</sub>. Arriba a la derecha: la meseta de cada curva frente a la concentración: llega a la mitad en 100 nM, que es la K<sub>D</sub>. Abajo, en 3D: estreptavidina (azul) con biotina (esferas verdes, PDB 1STP), la pareja que se usa para capturar moléculas biotiniladas en el chip.</p>

## 5.4 El ejemplo de la diapositiva: IL-7 y heparina

La interleucina 7 (IL-7) se une a la heparina con **dos afinidades** distintas (Zhang 2012):

| Sitio | k<sub>on</sub> (M⁻¹s⁻¹) | k<sub>off</sub> (s⁻¹) | K<sub>D</sub> |
|---|---|---|---|
| baja afinidad | 177 | 0,011 | 62 µM |
| alta afinidad | 61.000 | 0,012 | 440 nM |

Fíjate en la columna de k<sub>off</sub>: **es casi igual**. Los dos complejos duran lo mismo (t<sub>1/2</sub> = 0,69/0,012 ≈ 60 s). Toda la diferencia de afinidad (unas 300 veces) está en **k<sub>on</sub>**: un sitio forma el complejo mucho más fácilmente que el otro. Esto es justo lo que una técnica de equilibrio no podría decir.

⚠️ **Error en la diapositiva (o redondeo del paper):** con los datos de la fila de alta afinidad, k<sub>off</sub>/k<sub>on</sub> = 0,012/61.000 = **197 nM**, no 440 nM. La de baja sí cuadra (0,011/177 = 62 µM). Puede que la K<sub>D</sub> se sacara del equilibrio y no de las constantes, pero si te lo dan en un examen, **comprueba siempre que K<sub>D</sub> = k<sub>off</sub>/k<sub>on</sub>**.

[[IMG img/emm10/c10_il7.jpg 80% fija]]
<p class="cap"><b>Cómo leer la figura.</b> Sensorgramas calculados con las constantes de la tabla. Rojo (baja afinidad): hacen falta concentraciones de decenas a cientos de µM para que la señal suba. Azul (alta afinidad): basta con décimas de µM. Pero mira la bajada al final: las dos caen igual de deprisa, porque su k<sub>off</sub> es la misma.</p>

## 5.5 Errores típicos al leer un SPR

- «La meseta indica que el compuesto se queda unido mucho tiempo» (compañeros, Enero 2025, EX-4). La meseta es solo el **equilibrio mientras pasa el analito**. Lo que dice cuánto dura el complejo es la **fase de disociación**.
- Una disociación que **no vuelve a la línea base** puede ser una unión casi irreversible o **covalente**, pero también **unión inespecífica** a la matriz o **agregación** del analito.
- Curvas «cuadradas» (la señal sube y baja de golpe al empezar y acabar la inyección): k<sub>on</sub> y k<sub>off</sub> son demasiado rápidas para el aparato, y **solo** se puede usar la meseta (P1, compuesto A6). A veces es solo el **salto de índice de refracción** del propio tampón (típico con DMSO), y se corrige con el canal de referencia.
- Si el analito se une más deprisa de lo que llega por el flujo (**transporte de masa**), la k<sub>on</sub> que sale es falsa (⚠️ no está en las diapositivas).

# 6.Complejos proteína–proteína: electrostática, interfaces y hot spots <span class="bx">· base para el examen</span>

## 6.1 Electrostática: cómo se orientan las proteínas antes de tocarse

Muchos complejos transitorios se forman gracias a **cargas opuestas**: una proteína tiene un **parche negativo** en la cara de unión y la otra un **parche positivo** en la suya. Por ejemplo, la **plastocianina** tiene un parche **ácido** (Asp y Glu) y el **citocromo f** tiene **lisinas** enfrente. Esas cargas se atraen desde lejos, **orientan** a las proteínas en el complejo de encuentro y hacen que la unión sea más rápida.

**Cómo se demuestra: con sal.** Los iones de una disolución salina se colocan alrededor de las cargas de la proteína y las **apantallan**: es como poner una manta entre dos imanes. Cuanta más sal (más **fuerza iónica, I**), menos se notan las cargas. Por eso, si la unión depende de la electrostática:

- si las proteínas **se atraen**, la constante de velocidad **k baja al añadir sal**;
- si **se repelen**, **k sube** al añadir sal (la sal quita la repulsión).

La ecuación de la diapositiva lo pone en números: **ln k = ln k<sub>∞</sub> − ΔV(I)/k<sub>B</sub>T**, donde k<sub>∞</sub> es la constante que habría con muchísima sal (sin nada de electrostática) y ΔV(I) es la energía electrostática entre las dos proteínas, que se hace más pequeña al subir I. Se representa ln k frente a √I y se mira la pendiente. Haciendo **mutantes de carga** (de la diapositiva: WT, D47R, D44K, D44A/D47A, D44K/D47K; Watkins 1994 y De la Cerda 1999) se ve qué cargas importan: **neutralizar** una carga (D→A) reduce la pendiente, e **invertirla** (D→K o D→R) puede convertir la atracción en repulsión.

[[IMG img/emm10/c10_ionica.jpg 72% fija]]
<p class="cap"><b>Cómo leer la figura.</b> Arriba: ln k frente a √I (modelo de la diapositiva, valores ilustrativos). El silvestre (azul) cae con la sal: se atraen. Al neutralizar cargas la caída es menor; al invertirlas, la curva sube con la sal: ahora se repelen. Abajo, en 3D: el complejo plastocianina (azul)–citocromo f (naranja, con su hemo; PDB 2PCF). Las esferas rojas son el parche ácido de la plastocianina (Asp y Glu 42–61) y las azules, las lisinas del citocromo f, justo enfrente; el cobre, en verde azulado.</p>

## 6.2 Interfaces

La **interfaz** de un complejo es la zona de contacto entre las dos proteínas. Se mide como la **superficie que queda enterrada** al unirse: la superficie accesible al disolvente de cada proteína suelta, sumadas, **menos** la del complejo. En la diapositiva, la del **citocromo f–plastocianina** es de **1138 Å²** (525 de la Cf y 613 de la Pc). Las interfaces de complejos permanentes suelen ser **más grandes** y **más hidrofóbicas**; las de los transitorios, más pequeñas y **polares**, con más agua y más cargas (⚠️ esta generalización no la dijo el profesor).

⚠️ Si se calcula la superficie enterrada sobre la estructura **2PCF** (algoritmo de Shrake-Rupley, sonda de 1,4 Å), sale **≈ 1660 Å²**, más que los 1138 Å² de la diapositiva. La diapositiva parece corresponder a otro modelo del complejo o a otro programa: el número depende mucho de cómo se calcule. Para barnasa–barstar (1BRS) sale **≈ 1550 Å²**.

## 6.3 Barrido de alaninas y *hot spots*

**La pregunta:** de todos los residuos de la interfaz, ¿cuáles sostienen de verdad la unión?

**El experimento:** se cambia **uno a uno** cada residuo de la interfaz por **alanina** (que quita la cadena lateral sin deformar la cadena principal) y se mide cuánto se debilita la unión. La pérdida se da como **ΔΔG = ΔG<sub>mutante</sub> − ΔG<sub>silvestre</sub>**: cuanto más positivo, más importaba ese residuo.

**El resultado (casi siempre):** la energía **no** está repartida por igual. **Unos pocos residuos**, los ***hot spots*** (ΔΔG ≥ 2 kcal/mol), aportan casi toda la energía, y suelen estar en el **centro** de la interfaz, rodeados de otros residuos que **los aíslan del agua** (así sus interacciones son más fuertes). El ejemplo de la diapositiva es el complejo **angiogenina–inhibidor de ribonucleasa** (DeLano 2002); el más famoso es **barnasa–barstar**, que es el que se dibuja aquí.

[[IMG img/emm10/c10_alascan.jpg 72% fija]]
<p class="cap"><b>Cómo leer la figura.</b> Arriba: ΔΔG al mutar a Ala residuos de la interfaz barnasa–barstar (valores aproximados de Schreiber y Fersht, 1995; ⚠️ no están en la diapositiva). Rojo, ≥ 4 kcal/mol; naranja, 2–4; gris, < 2. Abajo, en 3D con los mismos colores: esos residuos sobre la estructura 1BRS. Los rojos están agrupados en el centro de la interfaz.</p>

## 6.4 Proteínas desordenadas (IDPs) <span class="nx">· solo leer</span>

Muchas interacciones de señalización no las hacen dominios plegados, sino **regiones desordenadas**: trozos de cadena sin estructura fija que reconocen a su diana con **motivos lineales cortos** de unos pocos aminoácidos. La diapositiva da tres nombres: **SLiMs** (*short linear motifs*), **ELMs** (*eukaryotic linear motifs*, la base de datos que los recoge) y **MoRFs** (*molecular recognition features*, tramos que **se pliegan al unirse**). Una misma IDP puede unir varias dianas con el mismo motivo. Son uniones de **afinidad moderada y alta especificidad**, ideales para encender y apagar señales rápido. Un caso extremo es la protimosina α con la histona H1 (EX-6): **dos proteínas desordenadas** que forman un complejo de altísima afinidad **sin plegarse**.

# 7.La interfaz por RMN <span class="ex">· ha caído en examen</span>

La RMN (Tema 7) tiene una ventaja enorme para estudiar complejos: da información **de cada residuo**. No solo dice si hay unión, sino **qué parte de la proteína toca a la otra**. La diapositiva enumera los métodos: **NOEs intermoleculares** (si la unión es fuerte), **transferencia de saturación**, **cartografía de desplazamientos químicos** (CSP), intercambio H/D, efectos **paramagnéticos** y acoplamientos dipolares residuales. Los que caen son los regímenes de intercambio y el CSP.

## 7.1 Los regímenes de intercambio

Cuando una proteína se une a algo, el entorno de los núcleos de la interfaz cambia, y su señal cambia de posición en el espectro: la forma **libre** tiene su señal a una frecuencia y la **unida** a otra (la diferencia es **Δω**). Pero la proteína no está quieta: pasa de libre a unida y vuelve, una y otra vez. Lo que se ve en el espectro depende de **lo rápido que va y viene** (la velocidad de intercambio, **k<sub>ex</sub> = k<sub>on</sub>[L] + k<sub>off</sub>**) comparado con Δω. Es como hacer una foto con poca velocidad de obturación a alguien que salta entre dos sitios:

- **Intercambio lento** (k<sub>ex</sub> ≪ Δω; uniones **fuertes**, que se rompen poco). El núcleo pasa mucho tiempo en cada estado y la RMN los ve por separado: **dos señales**. Al añadir ligando, la de la forma libre **baja** y la de la unida **crece** en otra posición.
- **Intercambio rápido** (k<sub>ex</sub> ≫ Δω; uniones **débiles**, K<sub>D</sub> de µM a mM). Va y viene tantas veces que la RMN solo ve el **promedio**: **una sola señal** que se **desplaza poco a poco** desde la posición libre hasta la unida a medida que se añade ligando.
- **Intercambio intermedio** (k<sub>ex</sub> ≈ Δω). La foto sale «movida»: la señal se **ensancha** y puede llegar a **desaparecer**.

[[IMG img/emm10/c10_regimenes.jpg 84% fija]]
<p class="cap"><b>Cómo leer la figura.</b> La señal de un núcleo al ir añadiendo ligando, de abajo (proteína libre) a arriba (saturada), calculada para dos posiciones separadas 100 Hz. Izquierda, lento: la señal libre se apaga y la unida aparece en su sitio. Centro, intermedio: las señales se ensanchan y casi desaparecen a mitad. Derecha, rápido: una sola señal que se va desplazando.</p>

## 7.2 Cartografía de desplazamiento químico (CSP)

**El experimento.** Se prepara la proteína marcada con **¹⁵N** y se registra su espectro **¹H-¹⁵N HSQC**, en el que cada residuo da **un punto** (su N–H de la cadena principal). Luego se va añadiendo la otra molécula, **sin marcar** (para que no aparezca en el espectro), y se registra el HSQC en cada paso. Los residuos cuyo entorno cambia (los de la interfaz, o los que cambian de conformación) **mueven** su punto. Como cada punto está asignado a un residuo, se sabe **cuáles** se mueven.

**Cómo se cuantifica.** Cada punto se puede mover en la dimensión del ¹H y en la del ¹⁵N, así que se combinan las dos en un solo número por residuo:

<div class="fml">Δδ<sub>prom</sub> = √[(Δδ<sub>H</sub>² + Δδ<sub>N</sub>²/25)/2]</div>

El desplazamiento del ¹⁵N se divide por 25 (es decir, por 5 al cuadrado) porque la escala del nitrógeno, en ppm, es unas 5 veces más ancha que la del hidrógeno: así los dos pesan lo mismo. Luego se representa Δδ frente al número de residuo, se pone un **umbral** (por ejemplo, la media más una desviación típica) y los residuos por encima se **colorean sobre la estructura**: si salen agrupados en una cara, esa es la interfaz.

**Ventajas:** es **muy sensible** (ve uniones débiles), y en intercambio **rápido** se puede seguir cómo se mueve un punto al añadir ligando y ajustar esa **curva de titulación** para sacar la **K<sub>D</sub>**. **Inconvenientes:** hace falta proteína marcada y **asignada** (saber qué punto es cada residuo) y varias titulaciones; y un punto que se mueve **no distingue** un contacto directo de un cambio de conformación a distancia.

[[IMG img/emm10/c10_csp.jpg 82% fija]]
<p class="cap"><b>Cómo leer la figura.</b> Arriba a la izquierda: CSP por residuo de la plastocianina al unirse al citocromo f, simulado a partir de la distancia de cada residuo a la cyt f en 2PCF; en rojo, los que pasan el umbral. Arriba a la derecha: la curva de titulación de un residuo (Δδ frente a la cantidad de pareja añadida) para tres K<sub>D</sub>: cuanto más afín, antes se satura. Abajo, en 3D: la plastocianina coloreada y engrosada según el mismo CSP (rojo y gruesa, CSP alto; azul y fina, bajo), con la cyt f en gris. El CSP alto cae justo en la cara que toca a la cyt f.</p>

**El ejemplo de la diapositiva: citocromo c y citocromo c₁** (del complejo III de la mitocondria). Combinando dinámica browniana y valoraciones por RMN, el grupo vio que el citocromo c se une al c₁ en **dos sitios**: uno **proximal**, más fuerte (K<sub>D1</sub> = 0,30 µM), y otro **distal**, más débil (K<sub>D2</sub> = 40 µM), es decir, dos citocromos c por cada c₁ (Moreno-Beltrán 2015).

## 7.3 Transferencia de saturación cruzada <span class="nx">· no ha caído</span>

Sirve para ver **solo** los residuos que están en contacto directo, sin confundirlos con cambios de conformación. Se usa la proteína **B** marcada con ¹⁵N y además **deuterada** (con ²H en vez de ¹H en los carbonos) y la proteína **A** normal. Se **satura** con radiofrecuencia la zona de los **H alifáticos** (0–3 ppm), que en la mezcla solo tiene A (B está deuterada). La saturación pasa a los N–H de B que están **pegados** a A, y esas señales del HSQC de B **bajan**. Se comparan las intensidades sin A, con relación 10:1 y con 2:1 (Nakanishi 2002).

## 7.4 Efectos paramagnéticos <span class="nx">· solo leer</span>

Si una de las proteínas tiene un **metal paramagnético** (con electrones desapareados, como el hemo oxidado del citocromo f), ese metal actúa como un pequeño imán que **desplaza** las señales de los núcleos de la otra proteína. Son los **desplazamientos por pseudocontacto** (PCS), que dependen de la **distancia** al metal (como 1/r³) y del **ángulo**. Por eso dan restricciones de **distancia y orientación** de largo alcance para construir el complejo: así se resolvió la estructura **2PCF** (Ubbink 1998).

# 8.Docking proteína–proteína <span class="bx">· base para el examen</span>

## 8.1 El problema y los métodos

**El docking** (acoplamiento) intenta **predecir por ordenador cómo se unen dos proteínas** cuya estructura se conoce por separado. Es útil porque resolver un complejo transitorio por rayos X o RMN es muy difícil.

**Por qué es difícil.** Hay que resolver tres problemas:

1. **Rastrear** todas las posiciones posibles de una proteína respecto a la otra. Con dos cuerpos rígidos hay **6 grados de libertad**: 3 giros y 3 desplazamientos, y eso son millones de combinaciones. Si además las proteínas cambian de forma al unirse, hay que sumar muchos grados más.
2. **Evaluar** cada posición: dar a cada una una puntuación que diga lo buena que es (función de puntuación, ***scoring***).
3. **Seleccionar** las más probables.

La aproximación habitual es tratar las proteínas como **cuerpos rígidos** y trabajar en dos pasos: un **rastreo rápido y filtrado** con criterios groseros (que las superficies encajen) y luego una **evaluación más fina** de las que pasan el filtro. Los métodos de la diapositiva:

- **Búsqueda sistemática**: **BiGGER**, **Hex** (que acelera la búsqueda con la transformada de Fourier) y **HDOCK**.
- **Dinámica**: dinámica browniana (SDA).
- **Dinámica con restricciones experimentales**: **HADDOCK**.
- **CAPRI** es la competición en la que se prueban todos estos programas con complejos aún no publicados.

**BiGGER** (Palma 1999), el programa del grupo, como ejemplo: gira una proteína respecto a la otra **15° cada vez** y la desplaza **1 Å cada vez**, lo que da **10⁷–10⁸ geometrías**. Las filtra por **complementariedad de superficie** con una representación **«blanda»** (deja que se solapen un poco, para imitar que las cadenas laterales se pueden mover) y por la afinidad entre tipos de cadenas laterales. Las que quedan se puntúan con cuatro criterios (complementariedad de superficie, contactos entre cadenas laterales, electrostática y solvatación), combinados con una **red neuronal**. Añadiendo filtros de RMN (**BiGGER-NMR**) se resolvió el complejo **citocromo c₅₅₃–ferredoxina** (Morelli 2000).

## 8.2 HADDOCK

**HADDOCK** (*High Ambiguity Driven DOCKing*) tiene una idea muy práctica: **usar los datos experimentales para guiar el docking**. Si el CSP (o la mutagénesis, o el intercambio H/D) dice qué residuos están en la interfaz, no tiene sentido probar posiciones en las que esos residuos queden lejos de la otra proteína.

Esos datos se convierten en **restricciones de interacción ambiguas (AIRs)**:

- **Residuos activos**: los que tienen un **CSP significativo** y además están **expuestos** (más del 50 % de su superficie accesible). Se exige que **estén** en la interfaz.
- **Residuos pasivos**: sus **vecinos en la superficie**. **Pueden** estar en la interfaz, pero no se exige.
- Cada AIR obliga a que **algún** átomo de un residuo activo quede cerca de **algún** residuo activo o pasivo de la otra proteína. Es «ambigua» porque no se dice **con cuál**: solo que la cara tiene que tocar a la otra cara.

**Los 7 pasos de la diapositiva:** (1) generar las restricciones; (2) minimizar la energía de cada proteína por separado; (3) **docking de cuerpo rígido** (miles de posiciones, guiadas por las AIRs); (4) evaluar y quedarse con las mejores; (5) **dinámica** que deja moverse a las zonas flexibles de la interfaz; (6) **refinamiento en agua**; (7) **análisis**: se toman las **100 de menor energía**, se **agrupan en clusters** (grupos de estructuras parecidas, por RMSD) y se compara cada cluster.

[[IMG img/emm10/c10_docking.jpg 80% fija]]
<p class="cap"><b>Cómo leer la figura.</b> Arriba a la izquierda: si la función de puntuación es buena, las estructuras más parecidas a la real (RMSD bajo, a la izquierda) tienen las mejores puntuaciones (abajo): forman un «embudo». Puede haber algún falso positivo lejos (esquema). Arriba a la derecha: los dos clusters del docking citocromo c₆–citocromo f de la diapositiva (Díaz-Moreno 2005). Abajo, en 3D: la plastocianina separada de la cyt f, con los residuos activos (rojo, los diez de mayor CSP simulado), los pasivos (verde) y algunas AIRs (líneas moradas) que tiran de ellos hacia la cyt f.</p>

**Cómo se lee la tabla de clusters (Díaz-Moreno 2005, citocromo c₆–citocromo f).** El **cluster 1** reúne **92** de las 100 estructuras, con una energía intermolecular de −253 kcal/mol (sobre todo **electrostática**, −201) y **1683 Å²** enterrados; el **cluster 2** solo tiene **5**. La solución fiable es la del cluster **más poblado, con menor energía y sin violar las AIRs**. Un cluster con energía parecida pero con muy pocas estructuras no es una alternativa seria.

# 9.Interacción proteína–ligando <span class="ex">· ha caído en examen</span>

## 9.1 Afinidad y cribado

Todo lo del apartado 3 vale igual cuando la pareja de la proteína (la **diana**, D) es una molécula pequeña (el **ligando**, L, por ejemplo un fármaco): **K<sub>D</sub> = ([D]<sub>0</sub> − [C])·[L]/[C]**, y la fracción de diana ocupada es **α = [L]/(K<sub>D</sub> + [L])**.

Lo nuevo es el **cribado** (*screening*): en vez de estudiar a fondo un ligando, se buscan, entre **miles** de compuestos, los pocos que se unen a la diana (posibles fármacos, ligandos de afinidad, catalizadores). Para eso hace falta una técnica rápida que diga **sí o no**. La diapositiva resume qué da cada técnica:

| Técnica | Qué da |
|---|---|
| Espectrometría de masas | masa del complejo, estequiometría, interacciones no covalentes, epítopos |
| SPR | cinética de unión, relación molar, concentración de proteína activa |
| Centrifugación analítica | masa en disolución, estequiometría, ensamblaje |
| Microcalorimetría (ITC, DSC) | termodinámica, relación molar, estabilidad |
| Espectroscopía | cambios de conformación, plegamiento |
| *Stopped-flow* | cinética, mecanismo de reacción |

## 9.2 Polarización de fluorescencia <span class="bx">· base para el examen</span>

Es la misma idea que la **anisotropía de fluorescencia** del Tema 3, aplicada a la unión.

**La idea.** Se usa un ligando pequeño **marcado con un fluoróforo** (la sonda) y se excita con luz **polarizada** (que vibra en un solo plano). La molécula emite luz unos nanosegundos después, y en ese tiempo **gira**:

- Si la sonda está **libre**, es pequeña y **gira muy deprisa**: cuando emite, ya ha dado vueltas en todas direcciones y la luz sale **despolarizada** (polarización **baja**).
- Si está **unida** a la proteína, que es grande, gira **despacio**: emite casi en la misma orientación en que absorbió, y la luz **sigue polarizada** (polarización **alta**).

**Las dos formas de usarla.** **Unión directa**: se añade proteína creciente a la sonda y la polarización sube de baja a alta; la curva da la **K<sub>D</sub>**. **Competición**: se parte de sonda + proteína (polarización alta) y se añade un compuesto **sin marcar**; si se une al mismo sitio, **echa** a la sonda y la polarización **baja**. La concentración que la baja a la mitad es la **IC<sub>50</sub>**. Esto último es lo que sirve para **cribar** compuestos.

[[IMG img/emm10/c10_fp.jpg 78% fija]]
<p class="cap"><b>Cómo leer la figura.</b> Izquierda, unión directa: la polarización sube al añadir proteína, y llega a la mitad en la K<sub>D</sub>. Derecha, competición: la polarización baja al añadir el competidor; cuanto más afín es, antes baja (curvas calculadas).</p>

## 9.3 RMN para ver ligandos: mirar la diana o mirar el ligando

La diapositiva da las **ventajas de la RMN para el cribado**: detecta **interacciones débiles**; no hace falta conocer la **función** de la proteína; permite calcular la **K<sub>D</sub>**; puede analizar **mezclas** (cada compuesto tiene sus señales); y da información **estructural**.

Hay **dos estrategias**:

- **Mirar la diana**: es el CSP del apartado 7.2. Se ve **dónde** se une el ligando, pero hace falta proteína marcada, asignada y no muy grande, y un experimento por compuesto.
- **Mirar el ligando**: se registran las señales de los **compuestos**, no de la proteína. La clave es que una molécula grande y una pequeña se comportan de forma opuesta en RMN. La **diana** (grande) gira despacio, así que su señal **relaja rápido** (señales anchas), **difunde lento** y tiene **NOE negativo**. El **ligando** (pequeño) gira deprisa, **relaja lento** (señales finas), **difunde rápido** y tiene **NOE positivo**. Cuando un ligando **se une**, durante ese tiempo **se comporta como la diana**, y eso es lo que se detecta. **No hace falta marcar la proteína**, y cuanto más grande sea, mejor.

## 9.4 STD (*saturation transfer difference*)

Es el experimento estrella de «mirar el ligando», y el que ha caído (PTR1, CDK2).

**La idea en una frase:** se «pinta» la proteína (se satura con radiofrecuencia) y se mira **qué ligandos salen pintados**. Solo los que han estado **unidos** a la proteína se habrán manchado.

**Paso a paso:**

1. **Espectro de referencia (off-resonance).** Se irradia a una frecuencia donde no hay ninguna señal (por ejemplo, −40 ppm). No pasa nada: es el espectro normal de la mezcla.
2. **Espectro saturado (on-resonance).** Se irradia, durante unos segundos, una zona donde **solo hay señales de la proteína** y ninguna del ligando (los metilos a ~0 ppm, o los aromáticos a ~7 ppm). Al **saturar** unos protones de la proteína, la saturación se reparte enseguida por **toda la proteína** (por **difusión de espín**: en una molécula grande todos los protones se comunican muy bien por NOE).
3. **Transferencia al ligando.** Un ligando que está **unido** recibe la saturación de la proteína por **NOE**. Al **soltarse** (gracias a k<sub>off</sub>), vuelve a la disolución con la «marca» de saturación, y como el ligando libre **relaja despacio**, la conserva un tiempo. Mientras, otra molécula de ligando se une y se marca. Como hay **mucho más ligando que proteína** (50–100 veces), la marca se **acumula** en la disolución y se nota.
4. **Espectro diferencia: STD = off − on.** Los compuestos que **no se unen** salen igual en los dos espectros y se **restan a cero**. Los que **se unen** salen algo más débiles en el saturado, y **aparecen** en la diferencia. Las señales de la propia proteína se quitan con un **filtro T₂** (las señales anchas desaparecen).

**Requisitos (para saber cuándo se puede usar):**

- El intercambio tiene que ser **rápido**: K<sub>D</sub> de ~10⁻⁸ a 10⁻³ M. Si el ligando se une **demasiado fuerte**, no se suelta y no lleva la marca a la disolución; si se une **demasiado poco**, casi nunca está unido.
- La proteína tiene que ser **grande** (más de 15–20 kDa) para que la difusión de espín sea eficiente.
- Hace falta **exceso de ligando**.

**Ventajas:** poca proteína (µM), **sin marcar** con isótopos, y se pueden ensayar **mezclas** de compuestos a la vez, porque cada uno tiene sus señales: ideal para **cribar**.

**El mapa de epítopo.** Además, dentro de un mismo ligando, los protones que están **más pegados** a la proteína reciben **más** saturación. Comparando la intensidad STD de cada protón (normalizada a su intensidad en la referencia) se sabe **qué parte del ligando toca la proteína**.

[[IMG img/emm10/c10_std.jpg 98% fija]]
<p class="cap"><b>Cómo leer la figura.</b> Izquierda: la mezcla de la diapositiva (Lepre 2004) con el dominio quinasa de p38 (42 kDa), redibujada. Arriba, el espectro de referencia: salen las señales de los dos compuestos, el ácido nicotínico (*) y el p-fenoxibenzoico (υ). Abajo, el STD: solo quedan las del p-fenoxibenzoico, que es el que se une; las del nicotínico se han restado a cero (señales aproximadas). Derecha, en 3D: otro ligando de p38, el SB203580 (PDB 1A9U), coloreado según su «epítopo STD» estimado (rojo, mucha saturación; azul, poca): el anillo de 4-fluorofenilo, metido en el bolsillo hidrofóbico, sería el que más saturación recibe.</p>

⚠️ El epítopo del dibujo 3D es una **estimación** a partir de cuántos átomos de la proteína hay a menos de 5 Å de cada grupo, no un STD medido.

## 9.5 SAR por RMN y docking proteína–ligando <span class="nx">· solo leer</span>

**SAR por RMN** (*structure-activity relationships*, Shuker 1996) es una forma de **construir** un ligando muy afín a partir de piezas pequeñas que se unen débilmente: (1) se registra el HSQC de la diana; (2) se añaden fragmentos pequeños y se quedan los que **mueven** señales; (3) se buscan dos fragmentos que se unan a **sitios vecinos**; (4) se **optimiza** cada uno; (5) se **unen** con un conector en una sola molécula. Como las energías se suman, la afinidad del conjunto es aproximadamente el **producto** de las de los fragmentos (dos fragmentos de K<sub>D</sub> = 1 mM unidos pueden dar una molécula de µM o mejor).

**Docking proteína–ligando.** Es como el de proteínas, pero el ligando es pequeño y **flexible**, así que además de su posición hay que buscar su **conformación**. La diapositiva enumera métodos: construcción progresiva del ligando dentro del sitio (**FlexX**, DOCK, GROW), búsqueda conformacional, descripción del sitio (**GRID**, LUDI), **algoritmos genéticos (GOLD)**, templado simulado (**AutoDock**), dinámica molecular y bases de datos. Se usa como primer filtro de un **cribado virtual** (el compuesto A6 del P1 sale de ahí), y sus resultados **siempre hay que comprobarlos** con experimentos (ITC, SPR, STD).

# 10.Resumen: qué técnica elegir <span class="bx">· base para el examen</span>

| Técnica | Qué da | Qué necesita | Limitaciones |
|---|---|---|---|
| **ITC** | K<sub>D</sub>, **n**, **ΔH**, ΔG y ΔS en un experimento | bastante muestra (µM–mM), sin marcar, en disolución | K<sub>D</sub> de ~10 nM a ~100 µM (fuera de ahí, desplazamiento); hay que restar la dilución |
| **SPR** | **k<sub>on</sub>, k<sub>off</sub>**, K<sub>D</sub>, en tiempo real | inmovilizar una de las moléculas | la inmovilización puede alterar la unión; unión inespecífica, transporte de masa |
| **CSP (HSQC)** | **qué residuos** forman la interfaz; K<sub>D</sub> si el intercambio es rápido | proteína marcada con ¹⁵N y asignada | no distingue contacto directo de cambio de conformación |
| **STD** | **si** un compuesto se une (cribado) y el **epítopo** del ligando | proteína grande sin marcar, ligando en exceso | solo uniones reversibles con intercambio rápido |
| **Polarización de fluorescencia** | K<sub>D</sub>, cribado por competición | una sonda fluorescente | la sonda puede alterar la unión |
| **Docking** | un modelo del complejo | las estructuras de los dos | es una predicción: hay que comprobarla |

Las preguntas de examen del tipo «¿qué otra técnica usaría para medir la afinidad?» se contestan con **ITC** (termodinámica y estequiometría, en disolución), **SPR** (cinética) o **anisotropía/polarización de fluorescencia**, explicando por qué cada una **complementa** a la que ya se ha usado.

# 11.Ejercicios de examen resueltos

Cada enunciado va **tal cual** (con sus erratas); las erratas se señalan con ⚠️. Primero se explica **cómo se razona** y luego la **respuesta de 10**.

##### EX-1 · CERT y nanodiscos: la ITC (Enero 2026, pregunta 2, apartados 2.3 y 2.4)

<div class="enun" markdown="1">
**2.** El equipo de C. Kojima (Osaka, JP) ha estudiado cómo distinguir interacciones específicas e inespecíficas de la proteína de transporte de ceramida (CERT), utilizando para ello su dominio de homología de Plekstrina (PH) y nanodiscos de dimiristoil-fosfatidil-colina (DMPC) conteniendo o no dimiristoil-fosfatidil-inositol-4-P (DMPI4P). *(Los apartados 2.1 y 2.2, de ¹⁵N-¹H HSQC, están resueltos en el Tema 7, EX-1.)*

**2.3** Para obtener más información, hicieron los experimentos que se muestran, utilizando los nanodiscos con (izquierda) y sin DMPIP4 (derecha). Explique el fundamento de la técnica, indicando la información que se puede obtener en ambos casos. **(0,75 puntos)**

**2.4** Poniendo todos los datos en común, indique si concuerdan con los primeros, y si se puede explicar con mayor profundidad las interacciones con los dos tipos de nanodiscos. **(0,75 puntos)**
</div>

[[IMG img/emm10/ex10_cert_itc.jpg 70% fija]]
<p class="cap src">Figura del examen (Enero 2026, pregunta 2). Arriba, flujo de calor frente al tiempo; abajo, ΔH por mol de inyectante frente a la relación molar. Izquierda, nanodiscos DMPC + DMPIP4; derecha, solo DMPC.</p>

⚠️ El enunciado escribe el lípido de tres formas («DMPI4P», «DMPIP4P», «DMPIP4»): es el mismo, **PI4P** dimiristoilado.

**Cómo se razona:**

1. **Signo:** la flecha EXO apunta hacia abajo y los picos van hacia abajo: **todo es exotérmico**.
2. **Con PI4P (izquierda):** picos grandes (hasta −1,4 µcal/s) que **menguan**; isoterma **sigmoide** de ≈ −20 a ≈ −1 kcal/mol, con la inflexión en una relación molar de **≈ 0,85–0,9**: unión **saturable y específica**, muy **entálpica** y de alta afinidad (pendiente muy vertical).
3. **Solo DMPC (derecha):** picos **pequeños y casi iguales** (≈ −0,25 µcal/s) y puntos **planos** en ≈ −3 kcal/mol: **no hay sigmoide**, no se satura nada en este rango. Es calor de **dilución** y, como mucho, una asociación **débil e inespecífica** a muchos lípidos a la vez.
4. **Con el HSQC (Tema 7):** con PI4P, pocos residuos agrupados (sitio de unión del fosfoinosítido); con DMPC, muchas señales que desaparecen repartidas por la superficie (asociación inespecífica). **Concuerda**.

> **Respuesta de 10 (2.3).** Es una **calorimetría isotérmica de titulación (ITC)**: se inyecta uno de los componentes en la celda que contiene el otro y se mide, a temperatura constante, la **potencia** que hay que aplicar para compensar el calor liberado o absorbido en cada inyección (arriba; la flecha EXO indica que los picos hacia abajo son exotérmicos). Integrando cada pico y dividiendo por los moles inyectados se obtiene la **isoterma de unión** (abajo), cuyo ajuste a un modelo de sitios da la **constante de disociación K<sub>D</sub>** (pendiente), la **estequiometría n** (punto de inflexión) y la **entalpía ΔH** (altura del escalón), y de ellas **ΔG = RT ln K<sub>D</sub>** y **TΔS = ΔH − ΔG**. Con nanodiscos **DMPC + PI4P** la unión es **exotérmica y saturable**: isoterma sigmoide con ΔH ≈ −20 kcal/mol, inflexión en una relación molar ≈ 0,85–0,9 (aproximadamente **un dominio PH por cada PI4P accesible**, ⚠️ suponiendo que la relación molar sea PH:PI4P, que el enunciado no aclara) y una pendiente muy pronunciada, de alta afinidad (K<sub>D</sub> sub-µM, que no se puede calcular sin las concentraciones). Con nanodiscos de **solo DMPC** los picos son pequeños y constantes y la isoterma es **plana** (≈ −3 kcal/mol): **no hay unión saturable** medible; solo se ve el calor de dilución y, a lo sumo, una interacción **débil e inespecífica**, de la que no se pueden obtener K<sub>D</sub> ni n.

> **Respuesta de 10 (2.4).** **Sí concuerdan.** En el HSQC, con PI4P las perturbaciones se concentran en **pocos residuos agrupados** (el bolsillo básico de unión del fosfoinosítido), y la ITC confirma que es una unión **específica**, **saturable**, de estequiometría definida y alta afinidad. Con solo DMPC el HSQC mostraba CSP pequeños pero **muchas señales que desaparecen** repartidas por la superficie, típico de una asociación **inespecífica** a la bicapa (intercambio intermedio con muchas orientaciones y aumento de tamaño al pegarse al nanodisco); la ITC lo confirma: **no hay isoterma** ni estequiometría, porque el dominio se asocia de forma débil y no saturable a cualquier zona de la membrana. La ITC añade la **termodinámica**: la unión específica al PI4P está dominada por la **entalpía** (ΔH ≈ −20 kcal/mol), propia de **puentes de H y pares iónicos** entre las Lys/Arg del bolsillo y el fosfato del inositol, mientras que la asociación inespecífica apenas da calor de unión, lo que sugiere que es **débil** y probablemente impulsada por **entropía** (contactos hidrofóbicos y liberación de agua o contraiones). El modelo que resulta: el dominio PH se **acerca** a la membrana mediante interacciones inespecíficas débiles y se **ancla** de forma específica y orientada al PI4P.

##### EX-2 · Timidilato quinasa de *P. falciparum* (PfTMK): la ITC (VIOQUE_5 p. 3, apartados 1 y 2)

<div class="enun" markdown="1">
**2.** Un equipo de investigación estadounidense está estudiando la enzima Timidilato Kinasa de *P. falciparum* (PfTMK), esencial para la síntesis de deoxitimidina 5'-di-fosfato (TDP) a partir de deoxitimidina 5'-mono-fosfato (dTMP).

Según ensayos de cromatografía de exclusión molecular, la enzima tiene una masa molecular de 24,7 kDa, si bien en SDS-PAGE la enzima pura aparece en una banda de movilidad equivalente a unos 12,4 kDa. Análisis previos de otro grupo indican que la enzima presenta valores de K<sub>M</sub> de 22 ± 3.6 µM y 30 ± 7.2 µM para el sustrato y para dGMT, respectivamente. Las constantes catalíticas (k<sub>cat</sub>) para los dos sustratos son 3.2 ± 0.26 s⁻¹ y 2.7 ± 0.44 s⁻¹, respectivamente. Para indagar en el mecanismo de reacción hacen los experimentos que se muestran en la figura de la derecha.

**1)** Indique de qué técnica se trata y explique brevemente su fundamento.

**2)** Interprete todos los experimentos indicando si estos serían consistentes con los datos previos expuestos.
</div>

[[IMG img/emm02/ex_pftmk_itc.jpg 80%]]
<p class="cap">Figura del examen redibujada (valores aproximados). Arriba, potencia frente al tiempo en cada inyección; abajo, calor integrado por inyección frente a la relación molar ligando:PfTMK.</p>

⚠️ El enunciado pone «dGMT»: es **dGMP**. El resto de la pregunta (HMQC y dinámica) está en los Temas 7 y 8.

**Cómo se razona:**

1. **Signo:** picos hacia abajo, isotermas negativas: las dos uniones son **exotérmicas**. Escalón del dGMP (≈ −14 kcal/mol) mayor que el del dTMP (≈ −9).
2. **Estequiometría:** inflexión del dTMP en **≈ 1** (uno por monómero, dos por dímero) y del dGMP en **≈ 0,5** (uno por dímero: unión a **medio sitio**).
3. **Con la SEC y la SDS-PAGE:** 24,7/12,4 ≈ 2 → **homodímero** con dos centros activos. Cuadra.
4. **Con la cinética:** K<sub>M</sub> y k<sub>cat</sub> parecidas; los dos se unen con afinidades del mismo orden. Pero **K<sub>M</sub> no es K<sub>D</sub>**, y la cinética no decía cuántos sitios se ocupan.
5. **Cuidado:** que el dGMP desprenda más calor **no** significa que se una más fuerte.

> **Respuesta de 10 (1).** Es una **calorimetría isotérmica de titulación (ITC)**. Se valoran alícuotas del ligando (dTMP o dGMP) sobre la PfTMK en la celda y se mide, a temperatura constante, la potencia necesaria para compensar el calor que se libera o se absorbe en cada inyección (termograma: picos de potencia frente al tiempo). Como se mide a presión constante, ese calor es la **entalpía de unión**. Integrando cada pico y normalizando por los moles inyectados se obtiene la **isoterma de unión** (kcal/mol de inyectante frente a la relación molar ligando:proteína), cuyo ajuste a un modelo de sitios da en un solo experimento la **constante de disociación K<sub>D</sub>**, la **estequiometría n** y la **entalpía de unión ΔH**, y de ellas **ΔG** y **ΔS**.

> **Respuesta de 10 (2).** Los dos ligandos se unen a la PfTMK de forma **exotérmica** (picos hacia abajo e isotermas negativas), con ΔH ≈ −9 kcal/mol para dTMP y ≈ −14 kcal/mol para dGMP. La diferencia principal está en la **estequiometría**: el punto de inflexión del dTMP está en una relación molar ≈ 1 (**un dTMP por monómero, dos por dímero**), mientras que el del dGMP está en ≈ 0,5 (**un dGMP por dímero**): el dGMP ocupa **solo uno de los dos centros activos** (unión a «medio sitio»), lo que implica que su unión en una subunidad impide o modifica la unión en la otra (comunicación entre subunidades). Es **consistente** con la SEC y la SDS-PAGE, que muestran un **homodímero** (24,7/12,4 ≈ 2) con dos centros activos. También es compatible con los datos cinéticos previos: los dos nucleótidos son sustratos con K<sub>M</sub> y k<sub>cat</sub> parecidos (dTMP algo más eficiente, k<sub>cat</sub>/K<sub>M</sub> 0,15 frente a 0,09 µM⁻¹s⁻¹), y en la ITC ambos se unen con pendientes parecidas, es decir, afinidades del mismo orden. Sin embargo, la K<sub>M</sub> no es una constante de disociación, y los datos previos no informaban del número de sitios ocupados, que es lo que revela la ITC. El ΔH más negativo del dGMP no indica mayor afinidad (la da ΔG): con una K<sub>D</sub> parecida implica una contribución entrópica más desfavorable (**compensación entalpía-entropía**).

⚠️ Los valores son lecturas aproximadas de la figura. El resultado de un dGMP por dímero coincide con el paper original (Chen *et al.*, *Biochemistry* 2020). ⚠️ **Errores típicos de compañeros** en esta pregunta: «mayor K<sub>M</sub> = mayor afinidad» (es al revés, y además K<sub>M</sub> no es afinidad) y «el dGMP tiene más ΔH, luego es menos afín» (ΔH no mide la afinidad).

##### EX-3 · SLR1 y OsGID1/GA: ITC con calor de dilución (VIOQUE_3, ejercicio 13, apartados iii y iv)

<div class="enun" markdown="1">
*(El enunciado general y los apartados i y ii, de SEC, están en el Tema 2.)*

**iii.** Tras analizar los resultados, dicho equipo decide profundizar en la interacción OsGD1:SLR1(M28-A112). Para ello realizan el experimento que se muestra debajo. Explique lo más brevemente posible el fundamento de la técnica utilizada y lo que pueda deducir de los resultados de la gráfica. **(1 punto)**

**iv.** ¿Hay algún dato que se pueda obtener con la técnica pero que le es imposible deducir en esta representación? Razone la respuesta indicando qué datos necesita conocer. **(0.5 puntos)**
</div>

[[IMG img/emm02/ex_slr1_itc.jpg 56% fija]]
<p class="cap">Termogramas de ITC redibujados del examen (forma aproximada). Arriba: SLR1 inyectada sobre tampón; abajo: sobre OsGID1 con GA.</p>

⚠️ «OsGD1» es como lo escribe el enunciado; la proteína se llama **OsGID1**.

**Cómo se razona:**

1. **Control (arriba):** SLR1 sobre tampón → picos **hacia arriba** (EXO abajo) y **todos iguales**: calor de **dilución endotérmico**.
2. **Muestra (abajo):** al principio **casi no hay picos**; luego **crecen** hasta igualarse con los del control.
3. **Por qué:** la **unión es exotérmica** y su calor **compensa** el de dilución; al saturarse GID1 se une cada vez menos y solo queda la dilución.

> **Respuesta de 10 (iii).** Es una **calorimetría isotérmica de titulación (ITC)**: se inyecta SLR1(M28-A112) sobre la celda y se mide, a temperatura constante, la potencia necesaria para compensar el **calor liberado o absorbido en cada inyección**. La traza superior (SLR1 sobre tampón) es el **control del calor de dilución**: picos **endotérmicos** (hacia arriba, con la flecha EXO hacia abajo) y constantes. Sobre OsGID1/GA, las primeras inyecciones dan picos **casi nulos**, que van **creciendo** hasta igualarse con los del control. Se explica porque la **unión** de SLR1 a OsGID1:GA es **exotérmica** (ΔH < 0) y su calor compensa el de dilución; a medida que OsGID1 se **satura**, se une menos ligando por inyección y solo queda el calor de dilución. Se deduce que SLR1(M28-A112) **se une directamente a OsGID1:GA** de forma **exotérmica y saturable**, lo que confirma la SEC.

> **Respuesta de 10 (iv).** Sí. La ITC permite obtener la **constante de afinidad (K<sub>a</sub> o K<sub>D</sub>)**, la **estequiometría (n)**, la **entalpía (ΔH)** y, a partir de ellas, **ΔG = −RT ln K<sub>a</sub>** y **ΔS = (ΔH − ΔG)/T**. Pero el termograma en bruto no basta: hay que **integrar cada pico** (calor por inyección), **restar el calor de dilución** del control y representar el calor por mol de inyectante frente a la **relación molar** (isoterma), y ajustarla a un modelo de unión. Para eso hace falta conocer las **concentraciones exactas** de las dos proteínas (en la celda y en la jeringa), el **volumen de la celda** y de cada inyección y la **temperatura**.

⚠️ **Error de la respuesta de compañeros:** dicen que la ITC «pasa de exotérmica a endotérmica al saturarse». La **unión** es exotérmica siempre; lo que cambia es **cuánta unión hay** en cada inyección. Al saturarse **ya no hay unión** y solo queda el **calor de dilución**, que aquí es endotérmico.

##### EX-4 · CDK2 y los inhibidores NU6300 y NU6310: SPR, STD y otra técnica (Enero 2025, pregunta 2)

<div class="enun" markdown="1">
**2** En un trabajo de varios equipos (DOI: j.chembiol.2015.07.018) se ha estudiado de la inhibición por una serie de compuestos de la quinasa dependiente de ciclinas 2 (**CDK2**). El primer compuesto testado, conteniendo un grupo sulfona presentaba *in vitro* una K<sub>i</sub> de 2 µM, pero resultó ser ineficaz *in vivo*.

Buscando compuestos similares encontraron un derivado vinil-sulfona (NU6300) que, según datos de espectrometría de masas, se unía covalentemente a la proteína. Para comprobar este hallazgo hicieron los experimentos de la primera figura, con NU6300 y con NU6310, también inhibidor de CDK2. En el panel B se hizo lo mismo con distintas concentraciones de los dos compuestos. Los datos en negro son ajustes teóricos a las curvas.

**2.1** Explique brevemente en qué consiste la técnica que están utilizando, para qué, qué se puede observar y qué parámetros se pueden deducir de las curvas. **(0,75 puntos)**

**2.2** Comente los resultados de la gráfica, explicando de forma razonada si son o no consistentes con lo deducido de los datos de espectrometría de masas. **(0,75 puntos)**

*(2.3, el mapa de densidad electrónica, está en el Tema 6.)*

**2.4** Discuta brevemente si se podrían diferenciar —y cómo, en caso afirmativo— los dos inhibidores en un experimento de STD. **(0,5 puntos)**

**2.5** ¿Hay otra técnica por la que se pueda estudiar la interacción? Coméntela en dos o tres líneas. **(0,5 puntos)**
</div>

[[IMG img/emm02/ex_cdk2_spr.jpg 76% fija]]
<p class="cap">SPR redibujado del examen (valores aproximados). A: respuesta normalizada con distintos tiempos de contacto. B: distintas concentraciones de inhibidor; en negro, los ajustes.</p>

**Cómo se razona (2.2):**

1. **Si la unión fuera covalente y rápida**, la señal **no volvería a cero** en la disociación, y la fracción que queda **crecería con el tiempo de contacto**.
2. **Lo que se ve:** con los **dos** compuestos la señal **vuelve a la línea base**, la disociación es **igual** sea cual sea el tiempo de contacto, y las curvas se ajustan a un modelo **reversible 1:1**.
3. **Cómo se reconcilia con la MS:** unión en **dos pasos**, un complejo **reversible rápido** (lo que ve el SPR en segundos a minutos) y una **reacción covalente lenta**, que solo se ve tras incubaciones largas (MS).

> **Respuesta de 10 (2.1).** Es **resonancia de plasmón superficial (SPR)**. La CDK2 se inmoviliza en un chip con una película de oro y se hace fluir el inhibidor por un canal. La unión cambia el **índice de refracción** junto a la superficie, lo que desplaza el ángulo de resonancia del plasmón; la respuesta (RU) es proporcional a la masa unida y se mide **en tiempo real y sin marcaje**. Se observan la **fase de asociación** (durante la inyección), la **meseta** (equilibrio) y la **fase de disociación** (al pasar tampón). En el panel A se varía el **tiempo de contacto** (respuesta normalizada) para ver si la disociación depende de él, como ocurriría si se formara un enlace covalente. En el panel B se inyectan **concentraciones crecientes** y, ajustando las curvas a un modelo de unión (en negro), se obtienen **k<sub>on</sub>**, **k<sub>off</sub>** y **K<sub>D</sub> = k<sub>off</sub>/k<sub>on</sub>** (también de la meseta frente a la concentración), y el tiempo de residencia (1/k<sub>off</sub>).

> **Respuesta de 10 (2.2).** La espectrometría de masas indica unión **covalente** porque la masa de la CDK2 aumenta en la masa del NU6300 (**aducto**): el enlace covalente resiste la ionización, mientras que un ligando no covalente se disociaría. En el SPR, en cambio, **ambos compuestos** muestran una asociación y una disociación rápidas y la señal **vuelve a la línea base** tras la inyección; además, la disociación de NU6300 **no depende del tiempo de contacto** (panel A) y las curvas se ajustan a un modelo reversible (panel B). Si la unión covalente fuera rápida, esperaríamos una fracción de señal **que no se disocia** y que **aumentara con el tiempo de contacto**. Los datos solo son compatibles si la unión ocurre en **dos etapas**: un reconocimiento **reversible** rápido (lo que mide el SPR en la escala de segundos a minutos) seguido de una **reacción covalente lenta**, que solo se detecta tras incubaciones largas como las de la MS. Para comprobarlo se podría medir la MS a distintos tiempos de incubación, o hacer en SPR inyecciones mucho más largas.

> **Respuesta de 10 (2.4).** Sí. El STD detecta ligandos que se unen **de forma reversible** e **intercambian rápidamente** entre la forma libre y la unida: la saturación de la proteína se transfiere al ligando unido y, al disociarse, se acumula en el ligando libre, cuyas señales aparecen en el espectro diferencia. **NU6310**, inhibidor **no covalente**, daría señales STD (y su intensidad relativa indicaría qué protones están más en contacto con la proteína: el epítopo). **NU6300**, al principio, también (su primer paso es reversible), pero una vez formado el **enlace covalente** ya **no se disocia** y no puede transferir la saturación a la disolución, así que su señal STD **disminuiría con el tiempo** a medida que avanza la reacción covalente. Siguiendo el STD a lo largo del tiempo se distinguirían los dos inhibidores.

> **Respuesta de 10 (2.5).** Para NU6310 (reversible), la **ITC** daría directamente K<sub>D</sub>, n y ΔH, y con ellas ΔG y ΔS, en disolución y sin inmovilizar la proteína. Para NU6300 la ITC de equilibrio no tiene sentido, porque la unión covalente es **irreversible**: lo adecuado es seguir **la formación del aducto en el tiempo por espectrometría de masas** (fracción de CDK2 modificada frente al tiempo y la concentración), o un **ensayo de actividad con dilución rápida**: si la actividad no se recupera al diluir, la inhibición es irreversible. También se podría usar el **¹H-¹⁵N HSQC** para ver qué residuos del bolsillo cambian con cada inhibidor.

⚠️ No he podido comprobar en el paper cuánto tiempo incubaron para la MS; la explicación de los dos pasos es la que encaja con la figura. ⚠️ **Errores de la respuesta de compañeros:** dicen que «la meseta que encontramos afirma que se queda mucho tiempo ligado a ella» (la meseta es el **equilibrio durante la inyección**; en cuanto se pasa tampón, la señal cae a cero) y en el 2.4 escriben «NU6200» (es **NU6300**).

##### EX-5 · PTR1 de *Leishmania*: cribado por RMN (VIOQUE_3, ejercicio 12, apartado c)

<div class="enun" markdown="1">
**1.** La leishmaniasis es una enfermedad tropical de importancia para la salud pública en ciertos países. Algunos productos naturales parecen ser efectivos para atajar la infección, pero sus dianas proteicas se desconocen. Mensah y colaboradores han abordado la búsqueda de inhibidores naturales para la **pteridina reductasa 1** (PTR1), enzima crucial para la biosíntesis del ADN como objetivo validado del parásito *Leishmania*. Para ello han recurrido a cálculos de acoplamiento (docking) seguidos de dinámica molecular obteniendo los resultados que se muestran en la figura *(apartados a y b, en el Tema 8, EX-4)*.

**c)** Para hacer un escrutinio experimental de alto rendimiento mediante resonancia magnética nuclear para seleccionar de los distintos compuestos aquellos que unen PTR1, ¿qué tipo de experimento haría? Explique su fundamento y justifique la respuesta. **(1,5 puntos)**
</div>

**Cómo se razona:** hay **diez compuestos** y se quiere saber **cuáles se unen**, rápido y con poca proteína. Observar la **proteína** (HSQC) obligaría a marcarla con ¹⁵N, asignarla y hacer un experimento por compuesto, y la PTR1 es un **tetrámero grande** (≈ 120 kDa; ⚠️ dato del paper, no del enunciado), con un HSQC difícil. Observar el **ligando** con **STD** es lo adecuado: proteína **sin marcar**, poca cantidad, y se pueden ensayar **mezclas** de compuestos, que se distinguen por sus señales. Y que la proteína sea grande **favorece** el STD.

> **Respuesta de 10 (c).** Haría **STD (*saturation transfer difference*)**, un experimento de RMN que observa el **ligando**. Se prepara la PTR1 (**sin marcar**, a concentración µM) con un **exceso** de 50–100 veces de cada compuesto o de **mezclas** de varios compuestos cuyas señales no se solapen. Se registran dos espectros ¹H: uno **on-resonance**, saturando selectivamente una región donde solo hay señales de la proteína (por ejemplo, metilos a ~0 ppm), y otro **off-resonance** (irradiando lejos de cualquier señal) como referencia. La saturación se extiende por toda la proteína por **difusión de espín** y pasa por **NOE** a los ligandos **unidos**; al disociarse, estos se llevan la saturación a la disolución, donde se **acumula** porque hay mucho ligando libre. En el **espectro diferencia** (off − on) solo aparecen las señales de los compuestos que **se unen**; los que no se unen se restan a cero. Se justifica porque: (1) no hace falta **marcar** isotópicamente la PTR1 ni asignar su espectro; (2) se necesita **poca proteína**; (3) se pueden cribar **mezclas** en un solo experimento (alto rendimiento); (4) funciona mejor con proteínas **grandes** como la PTR1 (difusión de espín eficiente); y (5) detecta uniones **débiles** (µM–mM), típicas de productos naturales sin optimizar. Además, la intensidad relativa de cada protón da el **epítopo** (qué parte del compuesto toca la proteína), que se puede comparar con la pose del docking. Como control, el STD de cada compuesto **sin proteína** debe ser nulo, y para confirmar que se unen al **sitio activo** se haría un experimento de **competición** con un ligando conocido (si lo desplaza, su STD baja).

⚠️ Los compañeros proponen «HSQC de la proteína con cada compuesto». Funciona, pero no es de **alto rendimiento** (un experimento por compuesto, con proteína marcada y asignada); el STD es la respuesta que encaja con el enunciado.

##### EX-6 · Preguntas cortas: «¿con qué otra técnica lo comprobaría?» (cucurbiturilos, VIOQUE_3 ej. 9; protimosina α, VIOQUE_4; ARID, Diciembre 2019)

Son tres preguntas **recordadas o parciales** que piden lo mismo: proponer una técnica del Tema 10 para medir la interacción.

<div class="enun" markdown="1">
**a)** *(Cucurbiturilos, recordada.)* «5 técnicas: dicroísmo circular, microcalorimetría diferencial de barrido, dispersión de luz ultravioleta, **resonancia de plasmón en superficie** y **calorimetría de titulación isotérmica**. Unas moléculas sintéticas macrocíclicas que se unen a lisinas dimetiladas.» ¿Qué aporta cada una de las dos últimas?

**b)** *(Protimosina α e histona H1, apartado final; el resto, en el Tema 3, EX-3.)* ¿Qué haría para comprobar los resultados por otros métodos?

**c)** *(ARID y DNA, Diciembre 2019; el resto, en los Temas 7 y 8.)* Deciden entonces hacer valoraciones de la proteína con DNA para determinar la afinidad del complejo ARID:DNA midiendo cambios en desplazamientos químicos. Los resultados no coinciden con los previos de otros autores, obtenidos mediante EMSA. Sugiera un experimento alternativo e indique el tipo de información que podría obtener del mismo.
</div>

⚠️ Los enunciados de a) y b) son **recordados**: no tenemos la figura de esa parte.

> **Respuesta de 10 (a).** La **SPR** mide la unión en tiempo real: se inmoviliza la proteína dimetilada en el chip y se pasa el macrociclo (o al revés); da **k<sub>on</sub>**, **k<sub>off</sub>** y **K<sub>D</sub> = k<sub>off</sub>/k<sub>on</sub>**, es decir, cuánto dura cada contacto macrociclo–lisina. La **ITC** valora el macrociclo sobre la proteína en disolución y da **K<sub>D</sub>**, la **estequiometría n** (que debería coincidir con el número de **lisinas dimetiladas accesibles**, si cada una aloja un macrociclo) y **ΔH**, y de ahí ΔG y TΔS: la inclusión de un grupo catiónico y apolar en la cavidad del cucurbiturilo suele estar **dirigida por entalpía**, por la liberación de agua «de alta energía» de la cavidad y las interacciones ion-dipolo con los carbonilos del borde (⚠️ esto último no se dio en clase). Como el macrociclo es pequeño, en SPR conviene inmovilizar la **proteína** (la señal es proporcional a la masa que se une, y será pequeña).

> **Respuesta de 10 (b).** La protimosina α (muy **ácida**) y la histona H1 (muy **básica**) son dos **IDPs** que se unen con una afinidad altísima (K<sub>D</sub> del orden de **pM** a fuerza iónica fisiológica; ⚠️ dato del paper original, Borgia 2018) y que **siguen desordenadas** en el complejo. Para comprobarlo: (1) **ITC**, que da n y ΔH directamente y, a varias **fuerzas iónicas**, la dependencia de K<sub>D</sub> con la sal (a I baja la unión será tan fuerte que la K<sub>D</sub> no se podrá leer, c ≫ 1000: habría que subir la sal o usar desplazamiento); (2) **¹H-¹⁵N HSQC** de la protimosina marcada al añadir H1: si el complejo sigue desordenado, las señales seguirán **amontonadas en 7,8–8,5 ppm** (no aparece dispersión de un plegado), con CSP pequeños repartidos por los tramos cargados; (3) **SPR** o **anisotropía de fluorescencia** para la K<sub>D</sub> y su dependencia con la sal. La dependencia de K<sub>D</sub> con la fuerza iónica confirmaría que la unión es **electrostática** (apartado 6.1).

> **Respuesta de 10 (c).** La **ITC**: se valora el DNA sobre la proteína midiendo el **calor** de cada inyección y, en un solo experimento, en **disolución** y en el **equilibrio**, da la **K<sub>D</sub>**, la **estequiometría (n)** y la **entalpía (ΔH)**, y de ahí ΔG y ΔS. Otras opciones son la **anisotropía de fluorescencia** con un DNA marcado o la **SPR** (DNA biotinilado sobre estreptavidina; da además k<sub>on</sub> y k<sub>off</sub>). El EMSA no es un método de equilibrio (el complejo se puede disociar durante la electroforesis) y la valoración por RMN solo da una K<sub>D</sub> fiable en **régimen rápido** (uniones débiles), así que no es raro que no coincidan.

# 12.Ejercicios propuestos: papers reales, formato de examen

Cada ejercicio copia la **forma** de las preguntas del profesor, con un paper distinto y sus figuras originales (licencia CC BY). Algunos apartados piden **encontrar errores**.

##### P1 · El efector fúngico PevD1 y la proteína NRP: SPR e ITC (copia la forma de Enero 2025-2 y de Enero 2026-2.3)

<div class="enun" markdown="1">
El hongo *Verticillium dahliae* secreta la proteína efectora **PevD1**, que se une al dominio DCD de la proteína **NRP** de la planta y compite con el criptocromo **CRY2**. Para medir las interacciones, se inmovilizó NRP en un chip CM5 por acoplamiento de aminas y se inyectaron PevD1 o CRY2 a distintas concentraciones (panel B); además se hicieron ITC inyectando NRP (jeringa) sobre PevD1 o CRY2 (celda) (panel C). En el panel D se repitió el SPR con mutantes de PevD1 en la interfaz.
</div>

[[IMG img/emm10/p10_pev_f2.jpg 86%]]
<p class="cap src">Yang <i>et al.</i> (2026) <i>J Biol Chem</i> 302:113431, figura 2 (CC BY). A: estructuras predichas; B: SPR de PevD1–NRP y NRP–CRY2; C: ITC; D: SPR de los mutantes E108A, L111G y triple.</p>

<div class="enun" markdown="1">
**1.1** Explique el fundamento de las dos técnicas e indique qué parámetros se obtienen de cada una. **(0,75 puntos)**

**1.2** Compare la unión de PevD1 y de CRY2 a NRP con los datos de SPR. ¿Qué constante explica la diferencia de afinidad? Calcule la vida media de cada complejo. **(0,75 puntos)**

**1.3** Interprete las ITC. ¿Son coherentes con el SPR? Los autores escriben: «la ΔH positiva indica que la unión está dirigida por la entropía, sobre todo por interacciones hidrofóbicas y desolvatación». Discútalo. **(0,75 puntos)**

**1.4** Encuentre el error: en el panel D, el triple mutante aparece con «K<sub>D</sub> = 22,6 µM». Compruébelo con sus k<sub>on</sub> y k<sub>off</sub>. ¿Qué residuo es más importante para la unión? **(0,5 puntos)**

Por cribado virtual (docking contra la interfaz de PevD1) se encontró el compuesto **A6**, que se ensayó por SPR (PevD1 inmovilizada) e ITC (figura 3).
</div>

[[IMG img/emm10/p10_pev_f3.jpg 86% fija]]
<p class="cap src">Yang <i>et al.</i> (2026) <i>J Biol Chem</i> 302:113431, figura 3 (CC BY). A: cribado virtual; B: SPR de A6 sobre PevD1; C: ITC de A6 con PevD1; D: SPR de PevD1 (preincubada con 100 µM de A6) sobre NRP.</p>

<div class="enun" markdown="1">
**1.5** Interprete los paneles B y C. ¿Por qué en B solo se da una K<sub>D</sub> y no k<sub>on</sub> ni k<sub>off</sub>? ¿Qué fiabilidad tienen N = 1,05 ± 0,513 y K<sub>D</sub> = 65,8 µM de la ITC? **(0,75 puntos)**
</div>

##### P2 · Pirofosfatasa con dominios CBS: estequiometría por ITC (copia la forma de la PfTMK)

<div class="enun" markdown="1">
La **pirofosfatasa con dominios CBS** de *Desulfitobacterium hafniense* (dhPPase) es un **tetrámero** regulado por nucleótidos de adenina: el **AMP** la inhibe y el **Ap₄A** (dos adenosinas unidas por cuatro fosfatos) la activa. Las estructuras de una enzima homóloga muestran **un AMP por subunidad** y **un Ap₄A por cada dos subunidades**. Se titularon con AMP o Ap₄A (jeringa) los mutantes **K95A** y **E126A** (8 µM de subunidad en la celda). La tabla recoge los parámetros de los ajustes (n por subunidad; K<sub>N</sub>, constante de disociación).

| Variante | Ligando | ΔH (kcal/mol) | n | K<sub>N</sub> (µM) |
|---|---|---|---|---|
| silvestre | AMP | −5,6 | 0,79 | 0,8 |
| K95A | AMP | −2,6 | 2,41 | 4,6 |
| E126A | AMP | −3,8 | 1,05 | 1,9 |
| silvestre | Ap₄A | −10,3 | 0,41 | no determinada |
| K95A | Ap₄A | −13,7 | 0,45 | no determinada |
</div>

[[IMG img/emm10/p10_ppase_f6.jpg 72% fija]]
<p class="cap src">Anashkin <i>et al.</i> (2024) <i>Int J Mol Sci</i> 25:5768, figura 6 (CC BY); tabla: extracto de su tabla 4. Arriba, termogramas del K95A con AMP y con Ap₄A; abajo, isotermas de K95A (negro) y E126A (blanco).</p>

<div class="enun" markdown="1">
**2.1** Explique qué se representa en cada panel y cómo se obtienen n, ΔH y K de la figura. **(0,75 puntos)**

**2.2** Interprete la estequiometría de AMP y de Ap₄A en el silvestre y en el K95A. ¿Qué indica que K95A tenga n ≈ 2,4 para AMP? **(0,75 puntos)**

**2.3** ¿Por qué no se pudo determinar la constante de disociación del Ap₄A, si la curva es la más «bonita» de la figura? ¿Cómo la mediría? **(0,75 puntos)**

**2.4** Encuentre el error: un estudiante concluye que «el Ap₄A se une con más afinidad que el AMP porque su ΔH es mucho más negativa». **(0,25 puntos)**
</div>

##### P3 · Inhibidores de la hemaglutinina del virus de la gripe: SPR y tiempo de residencia (copia la forma de Enero 2025-2.1)

<div class="enun" markdown="1">
Los compuestos **ING-1636** y **SA-67** se unen a la **hemaglutinina (HA)** del virus de la gripe e impiden el cambio de conformación que fusiona la membrana viral con la del endosoma, que ocurre a **pH ácido** (~5). Se inmovilizó HA de los subtipos H3 o H7 y se inyectaron los compuestos. La figura 3 muestra la respuesta en el equilibrio frente a la concentración (pH 7,2) y la figura 4, la K<sub>D</sub> y el tiempo de residencia a pH 7,2, 6,4 y 6,2. A pH 7,2, con H7: ING-1636, k<sub>on</sub> = 6,62·10³ M⁻¹s⁻¹ y k<sub>off</sub> = 5,21·10⁻² s⁻¹; SA-67, k<sub>on</sub> = 2,83·10⁴ M⁻¹s⁻¹ y k<sub>off</sub> = 2,14·10⁻² s⁻¹.
</div>

[[IMG img/emm10/p10_ha_f3.jpg 62% fija]]
<p class="cap src">Anirudhan <i>et al.</i> (2026) <i>J Biol Chem</i> 302:111150, figura 3 (CC BY): respuesta en el equilibrio (RU) frente a la concentración de compuesto, con (A) H3 HA y (B) H7 HA.</p>

[[IMG img/emm10/p10_ha_f4.jpg 62% fija]]
<p class="cap src">Anirudhan <i>et al.</i> (2026) <i>J Biol Chem</i> 302:111150, figura 4 (CC BY): K<sub>D</sub> (A, B) y tiempo de residencia (C, D) frente al pH.</p>

<div class="enun" markdown="1">
**3.1** ¿Qué se representa en la figura 3 y cómo se obtiene de ella la K<sub>D</sub>? Estime la K<sub>D</sub> de SA-67 con H7. **(0,5 puntos)**

**3.2** Calcule con las constantes cinéticas la K<sub>D</sub> y el tiempo de residencia de los dos compuestos con H7 a pH 7,2. ¿Cuál dura más unido? **(0,75 puntos)**

**3.3** Interprete la figura 4. ¿Qué ventaja tendría para el fármaco lo que se observa? **(0,75 puntos)**

**3.4** Encuentre el error: un estudiante dice que «si la K<sub>D</sub> de SA-67 con H7 a pH 6,2 es 3 nM, su tiempo de residencia tiene que ser mucho mayor que a pH 7,2, porque K<sub>D</sub> y tiempo de residencia miden lo mismo». **(0,25 puntos)**
</div>

##### P4 · TDP-43 y la epigalocatequina galato (EGCG): STD, trNOE, CSP y HADDOCK (copia la forma de PTR1 c y de Enero 2026-2)

<div class="enun" markdown="1">
La **TDP-43** forma agregados en la ELA. Su región de dos motivos de reconocimiento de RNA (**RRM1-RRM2**, residuos 102–269, ~20 kDa) agrega in vitro, y la **EGCG** (polifenol del té verde) lo impide. Para ver si se unen directamente, se registraron un STD (TDP-43 sin marcar con 100 veces de EGCG; saturación a 0,55 ppm) y un NOESY de la EGCG libre y con la proteína (figura 2). Después se valoró TDP-43 marcada con ¹⁵N con EGCG y se calcularon los CSP; los residuos con CSP > 0,045 ppm se usaron como restricciones en HADDOCK (figura 5).
</div>

[[IMG img/emm10/p10_tdp_f2.jpg 58% fija]]
<p class="cap src">Morando <i>et al.</i> (2025) <i>Sci Rep</i> 15:17879, figura 2 (CC BY). a: espectro ¹H de la EGCG (arriba) y STD con TDP-43 (abajo); b: NOESY de la EGCG libre (picos de cruce en rojo); c: trNOE con la proteína (en negro).</p>

[[IMG img/emm10/p10_tdp_f5.jpg 92% fija]]
<p class="cap src">Morando <i>et al.</i> (2025) <i>Sci Rep</i> 15:17879, figura 5 (CC BY). a, b: HSQC durante la valoración con EGCG; c: CSP por residuo (línea: 0,045 ppm); d: residuos con CSP alto (rojo) y señales que desaparecen (amarillo) sobre el modelo.</p>

<div class="enun" markdown="1">
**4.1** Explique el fundamento del STD y qué se deduce del panel a de la figura 2. ¿Qué protones de la EGCG están más cerca de la proteína? **(0,75 puntos)**

**4.2** En el NOESY (b, c), los picos de cruce cambian de signo al añadir la proteína. Explique por qué y qué confirma. **(0,5 puntos)**

**4.3** Interprete la figura 5. ¿En qué régimen de intercambio está la valoración? ¿Qué significan los residuos en amarillo? **(0,75 puntos)**

**4.4** Explique cómo se usan los CSP en HADDOCK. HADDOCK dio dos clusters casi igual de poblados, con puntuaciones de −54,6 y −54,9, y la EGCG en posiciones algo distintas. ¿Qué concluiría? **(0,5 puntos)**

**4.5** Encuentre el error: un estudiante propone «calcular la K<sub>D</sub> con la intensidad del STD, porque cuanto más intenso, más afín». **(0,25 puntos)**
</div>

# 13.Soluciones de los ejercicios propuestos

###### P1 · PevD1 y NRP

**1.1.** **SPR**: NRP inmovilizada sobre el oro del chip; al pasar PevD1 o CRY2, la unión cambia el índice de refracción y desplaza el ángulo de resonancia; la respuesta (RU) frente al tiempo muestra asociación, equilibrio y disociación, y su ajuste da **k<sub>on</sub>**, **k<sub>off</sub>** y **K<sub>D</sub> = k<sub>off</sub>/k<sub>on</sub>**. **ITC**: se inyecta NRP sobre PevD1 o CRY2 y se mide el calor de cada inyección; la isoterma da **K<sub>D</sub>**, **n** y **ΔH**, y de ahí ΔG y −TΔS. Aquí los picos van **hacia arriba**: unión **endotérmica**.

**1.2.** PevD1–NRP: k<sub>on</sub> = 6,28·10² M⁻¹s⁻¹, k<sub>off</sub> = 1,20·10⁻⁴ s⁻¹, K<sub>D</sub> = 0,19 µM. NRP–CRY2: k<sub>on</sub> = 3,43·10³ M⁻¹s⁻¹, k<sub>off</sub> = 1,49·10⁻² s⁻¹, K<sub>D</sub> = 4,34 µM. Las dos K<sub>D</sub> cuadran con k<sub>off</sub>/k<sub>on</sub>. CRY2 se **asocia más rápido** (5 veces más k<sub>on</sub>), pero se **suelta unas 125 veces más deprisa**: la mayor afinidad de PevD1 se debe a su **k<sub>off</sub> muy baja**. Vidas medias (ln 2/k<sub>off</sub>): PevD1–NRP ≈ **5800 s (~1,6 h)**; NRP–CRY2 ≈ **47 s**. Se ve en el sensorgrama: la disociación de PevD1 es casi plana; la de CRY2 cae rápido. Así PevD1 puede **desplazar** a CRY2 y quedarse.

**1.3.** Las dos ITC son **endotérmicas** (picos positivos) con isotermas sin meseta clara (valor c bajo). K<sub>D</sub>(ITC) = 5,7 µM para PevD1 y 73 µM para CRY2: el **orden** coincide con el SPR (PevD1 más afín), pero los valores no: PevD1 sale **30 veces más débil** en ITC que en SPR (0,19 µM). Posibles causas: la inmovilización (en SPR, la superficie concentra NRP y puede haber **avidez** o reunión), que la ITC con c bajo da K<sub>D</sub> poco precisas, y distintas construcciones o tampones. Sobre la cita: es correcto que con **ΔH > 0** la unión solo puede ocurrir porque **−TΔS es más negativo** (−9,42 kcal/mol): está **dirigida por entropía**, y lo típico es atribuirlo a la **desolvatación** de superficies apolares (efecto hidrofóbico) o a la liberación de contraiones. Pero ⚠️ la ITC **no demuestra** que sean interacciones hidrofóbicas: es una **hipótesis compatible**. Además, la de CRY2 (ΔH = +80 y −TΔS = −85,6 kcal/mol) es una compensación entalpía-entropía **enorme** para una K<sub>D</sub> de 73 µM, probablemente un artefacto del ajuste de una curva sin sigmoide.

**1.4.** Con k<sub>on</sub> = 3,51·10² M⁻¹s⁻¹ y k<sub>off</sub> = 7,95·10⁻² s⁻¹, **K<sub>D</sub> = 7,95·10⁻²/3,51·10² = 2,26·10⁻⁴ M = 226 µM**, no 22,6 µM: el número del panel tiene un **error de un factor 10**. Comprobando los otros: E108A, 2,31·10⁻²/324 = **71 µM** ✓; L111G, 2,90·10⁻³/433 = **6,7 µM** ✓. Respecto al silvestre (0,19 µM), **E108A** pierde ~375 veces la afinidad (sobre todo porque k<sub>off</sub> sube ~190 veces) y L111G, ~35 veces: **E108 es el residuo clave** (un hot spot; probablemente forma un puente salino o de H con NRP). El triple mutante, con el valor bien calculado (226 µM), es el peor, como cabe esperar.

**1.5.** El sensorgrama de A6 es **«cuadrado»**: la señal sube y baja **instantáneamente** al empezar y acabar la inyección. k<sub>on</sub> y k<sub>off</sub> son demasiado rápidas para medirlas, así que solo se usa la **respuesta en el equilibrio** frente a la concentración (K<sub>D</sub> = 35 µM). Además, con DMSO al 5 % hay que corregir el **salto de índice de refracción** del disolvente. La ITC tiene picos **exotérmicos** que apenas menguan y una isoterma **casi recta**, sin meseta: **c muy bajo**. Por eso **n = 1,05 ± 0,513** (un 50 % de error: n no está determinada) y la K<sub>D</sub> de 65,8 µM es solo una estimación; que esté en el mismo orden que la del SPR (35 µM) es lo único que se puede afirmar. Para mejorarla habría que aumentar la concentración de proteína en la celda (subir c) o fijar n = 1 en el ajuste.

###### P2 · dhPPase con dominios CBS

**2.1.** Arriba, el **termograma** del K95A: picos **exotérmicos** al inyectar AMP (izquierda) o Ap₄A (derecha). Abajo, las **isotermas** (ΔH por mol de inyectante frente a la relación molar ligando:subunidad) de K95A y E126A, ya corregidas por dilución, con su ajuste a un modelo de un tipo de sitios. **n** = relación molar en la inflexión; **ΔH** = altura del escalón; **K** = de la pendiente.

**2.2.** Silvestre: AMP n ≈ 0,8 → aproximadamente **un AMP por subunidad** (como en la estructura); Ap₄A n ≈ 0,41 → **un Ap₄A por cada dos subunidades**: la molécula, con dos adenosinas, **une dos subunidades** colocando cada adenina en el sitio que ocupa un AMP. En K95A con AMP, n ≈ **2,4**: se ocupan **más de dos sitios por subunidad**, es decir, la mutación ha **abierto un sitio adicional** (los autores proponen el segundo sitio, «silencioso», del módulo CBS). Con Ap₄A el K95A sigue en n ≈ 0,45: la mutación no cambia la estequiometría del activador. La curva de AMP del K95A, además, no llega a una meseta en el rango medido (afinidad baja, c pequeño), así que su n tiene más incertidumbre.

**2.3.** Porque la curva del Ap₄A es un **escalón casi vertical**: el valor **c es altísimo** (unión muy fuerte a 8 µM de proteína). Con c ≫ 1000, cualquier K<sub>D</sub> muy pequeña da la misma curva: se leen muy bien **n** (la posición del escalón) y **ΔH** (su altura), pero **no la K<sub>D</sub>** (la pendiente). Se mediría con **ITC de desplazamiento** (preincubar con AMP, más débil, y titular con Ap₄A: K<sub>D</sub><sup>Ap4A|AMP</sup> = K<sub>D</sub><sup>Ap4A</sup>(1 + [AMP]/K<sub>D</sub><sup>AMP</sup>)), bajando mucho la concentración de proteína, o por **SPR**.

**2.4.** **ΔH no mide la afinidad**: la da **ΔG** (K<sub>D</sub>). Que el Ap₄A sea más afín se deduce de que su curva es mucho **más vertical** (c mayor), no de su ΔH. Además, por mol de ligando el Ap₄A une **dos** sitios, así que su ΔH no es comparable directamente con la de un AMP.

###### P3 · Inhibidores de la hemaglutinina

**3.1.** La **respuesta en el equilibrio** (meseta de cada inyección, R<sub>eq</sub>) frente a la concentración: una **hipérbola** cuyo ajuste da R<sub>max</sub> y **K<sub>D</sub>** (la concentración a la que R<sub>eq</sub> = R<sub>max</sub>/2). Para SA-67 con H7, R<sub>max</sub> ≈ 30 RU y la mitad (15 RU) se alcanza hacia **0,5–1 µM**: K<sub>D</sub> ≈ **0,5–1 µM** (los autores dan 0,41 µM).

**3.2.** ING-1636: K<sub>D</sub> = 5,21·10⁻²/6,62·10³ = **7,9 µM**; tiempo de residencia = 1/k<sub>off</sub> = **19 s**. SA-67: K<sub>D</sub> = 2,14·10⁻²/2,83·10⁴ = **0,76 µM**; residencia = **47 s** (los autores dan 54 s y 0,41 µM; la diferencia puede deberse a que su K<sub>D</sub> sale del equilibrio). SA-67 es ~10 veces más afín y dura ~2,5 veces más unido.

**3.3.** Al **bajar el pH** de 7,2 a 6,2, la K<sub>D</sub> **baja** (de µM a nM con H7, más de 100 veces para SA-67) y el **tiempo de residencia sube** (con H3, de menos de 1 s a varios cientos de s). Los compuestos se unen **mejor justo a pH de endosoma**, que es donde tienen que actuar: impiden el cambio de conformación de la HA cuando este va a ocurrir. En un organismo, donde la concentración de fármaco sube y baja, un **tiempo de residencia largo** mantiene la diana bloqueada aunque el fármaco libre desaparezca.

**3.4.** No miden lo mismo: K<sub>D</sub> = k<sub>off</sub>/k<sub>on</sub>, y el tiempo de residencia es **1/k<sub>off</sub>**. La K<sub>D</sub> puede bajar porque **sube k<sub>on</sub>** sin que cambie k<sub>off</sub>. En este caso, con H7 la K<sub>D</sub> de SA-67 mejora ~270 veces, pero el tiempo de residencia solo **~11 veces**: el resto de la mejora está en la **asociación**.

###### P4 · TDP-43 y EGCG

**4.1.** Fundamento del STD como en el apartado 9.4 (on-resonance en la proteína a 0,55 ppm, off-resonance lejos, diferencia off − on). En el STD aparecen señales de la EGCG: **se une** a TDP-43. Las más intensas, respecto al espectro de referencia, son las de **H2″/H6″** (anillo D, el galato) y **H2′/H6′** (anillo B); **H6/H8** (anillo A) y **H3** son más débiles, y **H2** no se ve: los **anillos aromáticos B y D** están en contacto más estrecho con la proteína. ⚠️ Es una lectura cualitativa: para un epítopo cuantitativo hay que normalizar cada señal por su intensidad de referencia.

**4.2.** Una molécula **pequeña** libre gira rápido y su NOE es **positivo**: picos de cruce de **signo opuesto** a la diagonal (b). **Unida** a una proteína grande, adopta el τc de la proteína y su NOE se vuelve **negativo**: picos de cruce del **mismo signo** que la diagonal (**NOE transferido**, trNOE; c). Como el ligando está en exceso e intercambia, lo que se ve es la EGCG libre que «recuerda» haber estado unida. Confirma la **unión** y que es **reversible con intercambio rápido**.

**4.3.** Varias señales del HSQC se **desplazan de forma gradual** con la EGCG (panel b, flechas): **intercambio rápido**, uniones **débiles** (µM–mM). Los CSP mayores (sobre 0,045 ppm) se reparten por **los dos RRM** y la zona entre ellos (panel d, rojo). Los residuos en **amarillo** son señales que **desaparecen**: **intercambio intermedio** en esos sitios (o zonas cuya dinámica cambia). Que haya residuos afectados en ambos dominios, sin un único bolsillo, sugiere **varios sitios** de baja afinidad.

**4.4.** Los residuos con CSP significativo y **expuestos** son **activos**, y sus vecinos en superficie, **pasivos**; con ellos se definen las **AIRs**, que obligan a la EGCG a quedar cerca de algún activo. HADDOCK genera, refina y agrupa en clusters. Dos clusters **con la misma puntuación y similar población** y con la EGCG en **posiciones algo distintas** indican que **no hay un sitio único bien definido**: la EGCG se une de forma **promiscua** a una superficie, con varias poses posibles. No se puede elegir una estructura; el modelo hay que comprobarlo (mutagénesis, PREs).

**4.5.** La intensidad STD depende de **muchas cosas** además de la afinidad: k<sub>off</sub> (si el ligando no se suelta, no transfiere), el tiempo de saturación, el exceso de ligando y la relajación del ligando libre. Un ligando **demasiado afín** da un STD **débil**. La K<sub>D</sub> por STD se puede estimar con una **titulación** (factor de amplificación frente a la concentración de ligando, a tiempo de saturación corto), no con la intensidad de un solo espectro; mejor medirla por **ITC** o por la titulación de los **CSP** (intercambio rápido).
