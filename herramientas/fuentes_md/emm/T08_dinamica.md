<div class="cab" markdown="1">
<div class="t1">Tema 8 : Dinámica en macromoléculas</div>
<div class="t2">2º CURSO / PRIMER CUATRIMESTRE</div>
<div class="n">JAVIER FALERO ÁLVAREZ</div>
<div class="g">GRADO EN BIOQUÍMICA · ESTRUCTURA DE MACROMOLÉCULAS</div>
<hr>
</div>

[[TOC]]

<div class="newpage"></div>

# 1.Las proteínas se mueven <span class="bx">· base para el examen</span>

Una estructura de rayos X, de crio-EM o el primer modelo de un PDB de RMN es una **foto fija**. Pero la proteína en disolución **se mueve** todo el rato, y muchas funciones dependen de ese movimiento: un lazo que se abre para dejar entrar el sustrato, un dominio que gira al unir un ligando, un cambio alostérico que se transmite a 30 Å.

El profesor lo introduce con el complejo **HLA–péptido–receptor de células T** (García-Guerrero et al. 2016): las estructuras cristalinas del HLA con péptidos distintos son casi iguales, y **la estructura no explica** por qué unos péptidos activan la célula T y otros no. La diferencia está en **cómo se mueve** el complejo, y eso hay que medirlo (RMN) o simularlo (dinámica molecular).

**Tipos de movimientos internos.** El profesor los clasifica según **cuánto** se desplazan los átomos y **cuánto tardan**:

| Tipo | Amplitud | Escala de tiempo | Ejemplos |
|---|---|---|---|
| **Locales** (fluctuaciones) | 0,01–5 Å | fs–s | vibración de enlaces, giro de cadenas laterales, lazos, anillos aromáticos |
| **De cuerpo rígido** | 1–10 Å | ns–s | movimiento de hélices, de dominios (bisagras), de subunidades |
| **A gran escala** | > 5 Å | µs–10⁴ s | transiciones hélice–ovillo, asociación–disociación, apertura, plegamiento |

[[IMG img/emm08/c8_escalas.jpg 80% fija]]
<p class="cap">Arriba: escala de tiempos de los movimientos de una proteína (abajo) y de las técnicas que los miden (arriba). Abajo, en 3D y con los mismos colores, la ubiquitina (1UBQ): el giro de toda la proteína (azul, τc), el lazo β1–β2 (verde), la cadena lateral de K48 (naranja), el anillo de F45 (dorado) y la cola C-terminal (rojo).</p>

Lo importante para el examen: **cada técnica ve una ventana de tiempo**. La relajación de RMN (R₁, R₂, NOE heteronuclear) ve los movimientos **rápidos** (ps–ns); el término **R<sub>ex</sub>** y la dispersión CPMG ven los **lentos** (µs–ms); una dinámica molecular normal llega hoy a **cientos de ns o pocos µs**. Por eso, para **validar** una dinámica, hay que elegir un experimento que mire **la misma escala de tiempo** (apartado 9).

# 2.El factor térmico (B) en cristalografía <span class="bx">· base para el examen</span>

**La idea.** En rayos X (Tema 6) no se ve un átomo quieto, sino la **media** de ese átomo en millones de celdas del cristal y durante todo el tiempo que dura la medida. Si el átomo está quieto y en el mismo sitio en todas las celdas, su densidad electrónica sale **nítida**; si se mueve o está en sitios distintos, sale **emborronada**. El **factor B** (o factor térmico) es el número que mide ese emborronamiento, átomo a átomo.

El emborronamiento tiene **dos causas**, y el B no las distingue:

- **Movimiento térmico**: el átomo **vibra** alrededor de su posición de equilibrio.
- **Desorden**: el átomo (o un grupo de átomos) **no ocupa la misma posición en todas las celdas** del cristal.

Durante el refinado se ajusta un B para cada átomo *j*. La ocupación (*n<sub>j</sub>*) se fija en 1,0, y los B que se salen de la media se comprueban con el mapa F<sub>o</sub> − F<sub>c</sub>.

**La fórmula.** Si todo el emborronamiento se debiera a la vibración, el B sería proporcional a **cuánto se desplaza el átomo de media al cuadrado**, ⟨u<sub>j</sub>²⟩ (la varianza de su posición en una dirección):

<div class="fml">B<sub>j</sub> = 8·π²·⟨u<sub>j</sub>²⟩ ≈ 79·⟨u<sub>j</sub>²⟩</div>

Es decir, un B de 79 Å² corresponde a un átomo que se aparta ~1 Å de su sitio. Valores típicos: **cadenas laterales 5–60 Å²**, **cadena principal 5–35 Å²** (la cadena principal está más sujeta). El B también puede ser **anisotrópico** (el átomo vibra más en una dirección que en otra), pero eso solo se refina con datos de muy alta resolución.

[[IMG img/emm08/c8_bfac.jpg 74% fija]]
<p class="cap">Arriba: factor B real de la ubiquitina (1UBQ, 1,8 Å) por residuo, con la media de la cadena principal (azul) y de las cadenas laterales (naranja); la barra inferior marca las hebras (cian) y las hélices (rojo). Abajo, en 3D: el mismo B pintado como «putty» (cuanto más gruesa y roja, mayor B). La cola C-terminal y el lazo β1–β2 son las zonas más móviles, y las cadenas laterales siempre tienen B mayor que la cadena principal.</p>

**Cómo se usa:** un B **alto** en una zona indica que se **mueve** o que está **desordenada** (con un solo cristal no se puede saber cuál de las dos). Para comparar el B con una dinámica, se pasa a fluctuación: **RMSF ≈ √(3B/8π²)** (lo hago en el apartado 8.3). ⚠️ Esta conversión no la dio el profesor; el factor 3 aparece porque el RMSF es en 3D y el ⟨u²⟩ del B, en una dirección.

# 3.Dinámica por RMN: relajación y parámetro de orden <span class="ex">· ha caído en examen</span>

<div class="examen" markdown="1">
📌 **Ha caído en examen**: Diciembre 2019-3.3 (elegir, entre tres artículos, el de **relajación espín-espín y espín-red + NOE heteronuclear** para validar una dinámica). Resuelto en **EX-1**. El NOE heteronuclear del ARID (Diciembre 2019-1) está en el Tema 7.
</div>

## 3.1 Por qué la relajación mide el movimiento

**La idea.** Tras un pulso, la magnetización vuelve al equilibrio (relajación, T₁ y T₂, Tema 7). Para volver, cada núcleo necesita que **algo a su alrededor cambie**: un campo magnético local que **fluctúe**. Y esos campos fluctúan precisamente **porque la molécula se mueve**. Por eso la relajación es un «chivato» del movimiento: si cambia cómo se mueve un N–H, cambia cómo relaja su ¹⁵N.

En el ¹⁵N de una amida hay dos fuentes de campo local:

- **Interacción dipolar** con su H: el H es un pequeño imán pegado al N (a 1,02 Å). El campo que crea sobre el N depende del **ángulo θ** del enlace N–H con B₀. Al girar la molécula, θ cambia y el campo **fluctúa**.
- **Anisotropía del desplazamiento químico (CSA)**: la nube electrónica que apantalla al N no es esférica sino un elipsoide; al girar, el apantallamiento que siente el N también fluctúa.

**¿Cómo de rápido fluctúan?** Depende de lo rápido que **gira** la molécula entera en el disolvente. Una molécula pequeña da volteretas muy deprisa; una grande, despacio. Eso se mide con el **tiempo de correlación τc**: lo que tarda la molécula en girar un radián. Para una proteína globular, el profesor da la regla:

<div class="fml">τ<sub>c</sub> ≈ 1,3·10⁻¹² · M (Da) &nbsp; segundos</div>

⚠️ Es una regla de orden de magnitud: para la ubiquitina (8,6 kDa) da ~11 ns, y el valor medido a 25 °C es de ~4 ns. Sirve para ver la **tendencia**: a más masa, más τc.

**Cómo afecta τc a cada relajación:**

- **R₁ = 1/T₁** (volver a z) necesita intercambiar energía con el entorno, y eso solo ocurre con fluctuaciones **a la frecuencia de Larmor** ω₀ (como empujar un columpio a su ritmo). Hay más fluctuaciones a esa frecuencia cuando ω₀·τc ≈ 1: ahí R₁ es **máxima**. Si la molécula gira más lento, R₁ vuelve a bajar.
- **R₂ = 1/T₂** (perder la fase en el plano xy) crece con cualquier campo local que **no se promedie**. Cuanto más lento gira la molécula, menos se promedian, y antes se desfasan los espines: R₂ **aumenta siempre** con τc. Por eso las proteínas grandes tienen señales **anchas** (Tema 7).

## 3.2 Lo que se mide: R₁, R₂ y NOE heteronuclear por residuo

En una proteína marcada con ¹⁵N se mide, **para cada N–H** del HSQC: **R₁**, **R₂** y el **NOE heteronuclear ¹⁵N{¹H}**. Una parte de la proteína que se mueve **más rápido que el giro global** (ps–ns) tiene:

- **NOE heteronuclear bajo** (< 0,65, incluso negativo): es el indicador **más directo** de flexibilidad.
- **R₂ más bajo** y R₁ algo distinto que el resto de la proteína.

Una **R₂ anormalmente alta** con R₁ y NOE normales indica otra cosa: **intercambio conformacional** en µs–ms (R<sub>ex</sub>, apartado 4).

## 3.3 El parámetro de orden S²

Con R₁, R₂ y NOE se ajusta el modelo **«model-free»** (Lipari–Szabo), que separa el **giro global** (τc) de los **movimientos internos** rápidos de cada N–H. Estos se describen con:

- **S²** (**parámetro de orden**): indica **cuánto se restringe** la orientación del N–H. Va de **1** (N–H rígido, solo gira con la proteína) a **0** (gira libremente). Se puede imaginar el N–H moviéndose **dentro de un cono**: cuanto más abierto el cono, menor S².
- **τ<sub>e</sub>**: lo rápido que es ese movimiento interno (ps).

**S² se relaciona con la entropía conformacional** (lo dice el profesor): un N–H más libre (menor S²) contribuye con **más entropía**. Por eso, si al unir un ligando una zona se vuelve más rígida, se paga entropía.

[[IMG img/emm08/c8_s2.jpg 82% fija]]
<p class="cap">Arriba, en 3D: el N–H se mueve dentro de un cono estrecho (S² ≈ 0,9, azul) o ancho (S² ≈ 0,4, rojo), y a la derecha el S² de mi dinámica a 300 K pintado sobre la estructura (azul y fino, rígido; rojo y grueso, móvil). Abajo: S² de cada N–H y los R₁, R₂ y NOE heteronuclear que predice el modelo «model-free» con ese S² (600 MHz, τc = 4,1 ns, τe = 50 ps). La cola C-terminal (72–76) tiene S² y NOE bajos y R₂ menor: es la zona flexible. ⚠️ R₁, R₂ y NOE son calculados por mí a partir del S² de la simulación, no medidos.</p>

## 3.4 Cómo se miden T₁ y T₂ <span class="nx">· solo leer</span>

- **T₁: inversión–recuperación.** Un pulso de **180°** invierte la magnetización (−z). Se espera un tiempo **τ** y un pulso de **90°** la lleva al plano para leerla. Repitiendo con varios τ, la señal pasa de **negativa** a **positiva**: M<sub>z</sub>(τ) = M₀(1 − 2e<sup>−τ/T₁</sup>). Se anula en **τ = T₁·ln2**.
- **T₂: eco de espín** (90°–τ/2–180°–τ/2). El pulso de 180° **re-enfoca** los espines que se habían desfasado por la falta de homogeneidad del campo, y solo queda la pérdida «de verdad» (T₂). En la versión **CPMG** (Carr–Purcell–Meiboom–Gill) se repite el 180° muchas veces y se mide la caída de los ecos.

[[IMG img/emm08/c8_t1t2.jpg 80%]]
<p class="cap">Arriba: inversión–recuperación (verde, con los puntos de cuatro τ) y caída de los ecos en un CPMG para una proteína grande (morado, T₂ corto) y una pequeña o zona móvil (cian). Abajo, en 3D y con los mismos colores que los puntos: la magnetización en esos cuatro τ, que empieza invertida (rojo), pasa por cero (naranja) y vuelve a M₀ (morado).</p>

# 4.Intercambio químico y R<sub>ex</sub> <span class="nx">· no ha caído</span>

Si un residuo **salta entre dos conformaciones** A ⇄ B con distinto desplazamiento químico, la forma de su señal depende de la **velocidad de intercambio** (k<sub>ex</sub>) frente a la **diferencia de frecuencias** (Δν). Es lo mismo que la unión de ligandos del Tema 7 (apartado 6):

- **Lento** (k<sub>ex</sub> ≪ Δν): dos señales, una por estado.
- **Coalescencia** (k<sub>ex</sub> ≈ 2,22·Δν): una señal muy ancha.
- **Rápido** (k<sub>ex</sub> ≫ Δν): una sola señal, en la posición media ponderada por las poblaciones.

En la zona **intermedia** (µs–ms), el intercambio **añade** un término a la relajación transversal:

<div class="fml">R₂ = R₂<sup>intrínseca</sup> + R<sub>ex</sub>(p<sub>A</sub>, p<sub>B</sub>, k<sub>ex</sub>, Δω)</div>

Estos procesos en **µs–ms** son muy interesantes porque suelen estar **ligados a la catálisis** (apertura de lazos, cambios de conformación del centro activo). Se detectan como residuos con **R₂ más alta** que el resto, y se caracterizan con la **dispersión de relajación CPMG**: al aumentar la frecuencia de los pulsos de 180°, se «congela» el intercambio y R₂ efectiva baja hasta R₂ intrínseca. ⚠️ El experimento de dispersión no está en las diapositivas; lo añado porque es como se mide R<sub>ex</sub> en la práctica.

[[IMG img/emm08/c8_rex.jpg 80%]]
<p class="cap">Izquierda: perfil de R₂ por residuo con cuatro residuos en intercambio (en rojo, el R<sub>ex</sub> que se suma). Derecha: dispersión CPMG de un residuo con intercambio (rojo), que baja al aumentar ν<sub>CPMG</sub>, frente a uno sin intercambio (gris, plano). ⚠️ Datos simulados con valores típicos.</p>

**Efecto de la temperatura sobre los puentes de H** <span class="nx">· solo leer</span>. El profesor muestra la barnasa (Cordier y Grzesiek 2002): midiendo **acoplamientos escalares a través del puente de H** (<sup>h3</sup>J<sub>NC'</sub>) a varias temperaturas, se ve qué puentes de H se **debilitan** al calentar. Es otra forma de ver la dinámica, puente a puente.

# 5.Modelar la dinámica: funciones de energía potencial <span class="bx">· base para el examen</span>

La solución «exacta» sería la **ecuación de Schrödinger dependiente del tiempo**, pero las proteínas tienen **miles de átomos** y es imposible. Se usan **modelos empíricos**: se trabaja con **mecánica clásica** (los átomos son bolas con carga unidas por muelles) y solo se resuelven las ecuaciones del movimiento. Para eso hace falta una **función de energía potencial** (el **campo de fuerzas**), que da la energía de la molécula **a partir de las coordenadas** de todos sus átomos.

Hay muchos campos de fuerza (**MM2, CHARMM, AMBER, OPLS, GROMOS, TRIPOS…**). La **forma de la función es similar en todos**; cambian los tipos de moléculas para los que están hechos, el método para obtener los parámetros y las propiedades que reproducen bien.

**La idea: la molécula como bolas y muelles.** La energía se construye sumando cosas sencillas, cada una con un dibujo mental claro:

| Término | Qué describe | Cómo es la energía |
|---|---|---|
| **Enlaces** | estirar o comprimir un enlace | un **muelle**: cuesta energía alejarse de la longitud de equilibrio r<sub>eq</sub>, tanto si se estira como si se comprime (parábola) |
| **Ángulos** | abrir o cerrar el ángulo entre dos enlaces | otro muelle, alrededor del ángulo de equilibrio θ<sub>eq</sub> |
| **Torsiones** (diedros) | girar alrededor de un enlace (φ, ψ, χ) | **periódica**: al dar la vuelta se repiten los mínimos (alternado, eclipsado…) |
| **van der Waals** (Lennard-Jones) | dos átomos **no enlazados** que se acercan | lejos, se atraen un poco (dispersión, R⁻⁶); demasiado cerca, chocan sus nubes y se repelen muy fuerte (R⁻¹²); el mínimo queda a ~3–4 Å |
| **Electrostática** (Coulomb) | atracción o repulsión entre cargas parciales | 1/R: decae despacio, es de **largo alcance** |

Los tres primeros son los términos **enlazantes** (entre átomos unidos por 1, 2 o 3 enlaces). Los dos últimos son los **no enlazantes** (entre todos los demás pares); como hay muchísimos pares, son los que más cuesta calcular.

[[IMG img/emm08/c8_ff.jpg 90% fija]]
<p class="cap">Arriba: la forma de cada término. Abajo, en 3D y con los mismos colores, los tres primeros residuos de la ubiquitina (Met1–Gln2–Ile3): un enlace N–Cα (azul), el ángulo N–Cα–C (verde), la torsión φ (morado), un par de átomos no enlazados con interacción de van der Waals (naranja) y una interacción electrostática O···N (rojo).</p>

**La fórmula.** Sumando los cinco términos para todos los enlaces, ángulos, torsiones y pares de átomos sale la energía total. Por ejemplo, la de AMBER (Cornell et al. 1995):

<div class="fml">E<sub>total</sub> = Σ<sub>enlaces</sub> K<sub>r</sub>(r − r<sub>eq</sub>)² + Σ<sub>ángulos</sub> K<sub>θ</sub>(θ − θ<sub>eq</sub>)² + Σ<sub>torsiones</sub> (V<sub>n</sub>/2)[1 + cos(nφ − γ)] + Σ<sub>i&lt;j</sub> [A<sub>ij</sub>/R<sub>ij</sub>¹² − B<sub>ij</sub>/R<sub>ij</sub>⁶ + q<sub>i</sub>q<sub>j</sub>/(εR<sub>ij</sub>)]</div>

Cada sumando es una fila de la tabla: K<sub>r</sub> y K<sub>θ</sub> son la «dureza» de los muelles, V<sub>n</sub> la altura de la barrera de giro, A y B los parámetros de van der Waals de cada pareja de átomos, q las cargas parciales y ε la constante dieléctrica.

# 6.Minimización de energía y Monte Carlo <span class="nx">· no ha caído</span>

**Minimizar** la energía es buscar la conformación de **energía potencial mínima**: se mueven los átomos **cuesta abajo** en la función de energía (búsqueda conformacional dirigida). Se usa siempre antes de una dinámica, para quitar **choques** entre átomos de la estructura de partida.

**El problema:** la superficie de energía de una proteína tiene una **enorme cantidad de mínimos**. La minimización solo va cuesta abajo, así que se queda **atrapada en el mínimo local** más cercano y no encuentra el **mínimo global**.

**Una solución:** algoritmos de **búsqueda al azar**, como el **Monte Carlo–Metrópolis**: se hace un cambio al azar; si baja la energía se acepta, y si la sube se acepta con probabilidad e<sup>−ΔE/kT</sup>. Así puede **saltar barreras** y explorar otros mínimos.

[[IMG img/emm08/c8_paisaje.jpg 86% fija]]
<p class="cap">Izquierda: una minimización (rojo) baja desde el estado inicial y se queda en un mínimo local; un Monte Carlo–Metrópolis (verde) salta las barreras y llega al mínimo global. Derecha, en 3D: el mismo problema en una superficie con dos coordenadas; la minimización (rojo) cae en el valle más cercano.</p>

# 7.La dinámica molecular <span class="bx">· base para el examen</span>

## 7.1 Teoría y práctica: integrar las ecuaciones de Newton

**La idea.** Si sé dónde está cada átomo y qué fuerza siente, sé hacia dónde se moverá en el instante siguiente. Y la fuerza la da el campo de fuerzas: cada átomo es empujado **hacia donde baja la energía**, como una bola en una ladera (cuanto más empinada la ladera, más fuerza). Repitiendo esto paso a paso se obtiene una **película** del movimiento de la proteína: la **trayectoria**.

**Teoría:** cada átomo obedece la **segunda ley de Newton**, y la fuerza es menos la **pendiente** (el gradiente) de la energía potencial del apartado 5:

<div class="fml">F<sub>i</sub> = m<sub>i</sub>·a<sub>i</sub> = m<sub>i</sub>·d²r<sub>i</sub>/dt² &nbsp;&nbsp;&nbsp; F<sub>i</sub> = −∂V(r₁, …, r<sub>n</sub>)/∂r<sub>i</sub></div>

**Práctica:** con tantas partículas **no hay solución algebraica**. Se usan **aproximaciones numéricas**: se calculan las fuerzas, se mueven todos los átomos durante un **intervalo de tiempo corto Δt** como si la fuerza no cambiara, se recalculan las fuerzas y así sucesivamente. Para que esa aproximación valga, Δt tiene que ser **mucho menor que la vibración más rápida** (los enlaces con H, ~10 fs): se usan **Δt de 0,5 a 2,0 fs**. Por eso una simulación de 1 µs necesita ~10⁹ pasos.

[[IMG img/emm08/c8_dt.jpg 72% fija]]
<p class="cap">Un átomo unido por un enlace (oscilador), integrado con un Δt pequeño (azul: sigue la solución exacta y la energía total se conserva) y con un Δt demasiado grande (rojo: la posición diverge y la energía «explota»). ⚠️ Ejemplo propio, en unidades arbitrarias.</p>

## 7.2 El disolvente

- **Implícito**: el agua se trata como un **medio continuo** (constante dieléctrica alta). Se incluye el **apantallamiento electrostático**, los términos **hidrofóbicos** y, en la **dinámica de Langevin**, el rozamiento y los choques al azar con el disolvente. Es **barato**.
- **Explícito**: se ponen **moléculas de agua** de verdad alrededor de la proteína, en una caja. El modelo más usado es el **TIP3P**: tres puntos (O y dos H) con cargas parciales (**q<sub>O</sub> = −0,834**, **q<sub>H</sub> = +0,417**), enlace O–H de **0,96 Å** y ángulo de **104,5°**; solo el O tiene van der Waals (σ = 1,76 Å, ε = −0,1521 kcal/mol). Es más **realista** pero mucho más caro: suele haber **diez veces más átomos de agua** que de proteína.

[[IMG img/emm08/c8_disolv.jpg 80% fija]]
<p class="cap">En 3D, la ubiquitina con disolvente implícito (izquierda: un continuo, en azul) y explícito (derecha: un corte de una caja de moléculas de agua; O en rojo, H en blanco). ⚠️ Caja de agua construida por mí, solo para el dibujo.</p>

## 7.3 La temperatura

Las biomoléculas **no son sistemas aislados**: intercambian calor con el medio, a temperatura controlada, y la simulación tiene que imitarlo.

**Medir la temperatura.** La temperatura no es más que **lo deprisa que se mueven los átomos** de media. En la simulación se conocen las velocidades de todos ellos, así que se calcula su energía cinética K y de ahí sale T (cada átomo aporta (3/2)k<sub>B</sub>T, uno por cada dirección del espacio):

<div class="fml">K = (1/2)·Σ m<sub>i</sub>v<sub>i</sub>² &nbsp;&nbsp;&nbsp; ⟨K⟩<sub>NVT</sub> = (3/2)·N·k<sub>B</sub>·T</div>

**Controlar la temperatura (termostato).** Si la T calculada se pasa de la deseada, se **frenan un poco** todos los átomos; si se queda corta, se **aceleran**: se multiplican las velocidades por un factor λ (v<sub>i</sub> → λ·v<sub>i</sub>). Hacerlo de golpe es brusco; el termostato de **Berendsen** (1984) lo hace suave, como si el sistema estuviera **acoplado a un baño** a T₀: la temperatura se acerca a la del baño con un tiempo característico τ (τ corto = acoplamiento fuerte):

<div class="fml">dT/dt = (T₀ − T)/τ &nbsp;&nbsp;&nbsp; λ = [1 + (Δt/τ)(T₀/T − 1)]<sup>1/2</sup></div>

Fíjate en λ: si T = T₀, λ = 1 y no se toca nada; si T > T₀, λ < 1 y se frena.

[[IMG img/emm08/c8_berendsen.jpg 50% fija]]
<p class="cap">Termostato de Berendsen: con τ corto (rojo) el sistema llega enseguida a la T del baño; con τ largo (azul), poco a poco. ⚠️ Curvas ilustrativas.</p>

## 7.4 Condiciones de simulación (colectivos)

| Colectivo | Se mantiene constante | Cómo |
|---|---|---|
| **Canónico (NVT)** | nº de átomos, **volumen** y **temperatura** | termostato (Berendsen, Langevin) |
| **Isobárico-isotérmico (NPT)** | nº de átomos, **presión** y **temperatura** | un «pistón» ajusta el volumen |
| **Microcanónico (NVE)** | nº de átomos, volumen y **energía** | sin termostato |
| **Gran canónico (µVT)** | potencial químico, volumen y temperatura | (cambia el nº de partículas) |

## 7.5 El protocolo

1. **Coordenadas de partida** (PDB) y **topología** (qué átomo es cada uno, sus cargas y parámetros). Se arreglan residuos especiales (hemo, His, Cys, metales) y se añaden los **H**.
2. **Minimización** de la proteína (quita choques).
3. Se añade el **disolvente** y los **contraiones**, y se minimiza el disolvente y luego todo.
4. **Equilibrado**: se calienta y se ajusta la densidad (**NPT**) y la temperatura (**NVT**).
5. **Producción** (NVE o NVT): la trayectoria que se analiza.
6. **Análisis** de la trayectoria, usando la estructura de partida como **referencia**.

**Para qué se usa** (según el profesor): estudiar el **movimiento** y los **cambios de conformación** inducidos por cambios redox, **mutaciones** o la unión de un cofactor; calcular **energías libres** (unión de inhibidores, estabilidad); determinar la **conformación**; y estudiar el **plegamiento**.

# 8.Análisis de la trayectoria <span class="ex">· ha caído en examen</span>

<div class="examen" markdown="1">
📌 **Ha caído en examen**: Diciembre 2019-3.1 y 3.2 (RMSD, R<sub>g</sub> y RMSF de un silvestre y un mutante; **EX-1**), PfTMK 3 y 4 (RMSD de proteína y ligando; **EX-2**), PriB iii (RMSF de un péptido unido; **EX-3**) y PTR1 (RMSD, RMSF y R<sub>g</sub> con diez ligandos; **EX-4**).
</div>

El análisis **depende del problema** que se quiera estudiar: cambios en la **geometría** (distancias, ángulos), en la **accesibilidad al disolvente**, en la **estabilidad de los puentes de H**, en la **energía**… y siempre hay que **contrastarlo con datos experimentales**.

## 8.1 RMSD frente al tiempo: ¿es estable la simulación?

**La idea.** Se superpone cada fotograma de la trayectoria con la estructura **de partida** y se mira **cuánto se ha alejado**: para cada átomo, la distancia entre donde está ahora y donde estaba al principio; se elevan al cuadrado, se hace la media de todos los átomos y se saca la raíz. Sale **un número por fotograma**, y se representa frente al tiempo:

<div class="fml">RMSD(t) = √[ Σ<sub>i</sub> (x<sub>i</sub>(t) − x<sub>i</sub><sup>ref</sup>)² / n ]</div>

Se calcula con los Cα, la cadena principal o todos los átomos, o con los átomos de un ligando. **Cómo se lee:**

- **Sube al principio y luego se estabiliza en una meseta**: la proteína se ha **relajado** desde la estructura del cristal y ya está **equilibrada**. Solo se analiza la parte de la meseta.
- **Meseta baja** (1–3 Å en una proteína globular): la estructura es **estable** y se parece a la inicial.
- **Sube mucho o no se estabiliza**: la estructura **cambia mucho** (se despliega o cambia de conformación), o las **condiciones de la simulación son inadecuadas** (el profesor lo dice así: «condiciones inadecuadas producen grandes cambios en toda la estructura»), o la estructura de partida era mala.

## 8.2 Radio de giro (R<sub>g</sub>): ¿se mantiene compacta?

**La idea.** El **R<sub>g</sub>** mide lo **compacta** que es la proteína, como en SAXS (Tema 4): es la distancia media (ponderada por la masa) de los átomos a su centro de masas. Una proteína plegada tiene los átomos apiñados y R<sub>g</sub> pequeño; si se despliega o un dominio se separa, los átomos se alejan del centro y R<sub>g</sub> **aumenta**:

<div class="fml">R<sub>g</sub> = √(I/m) = √[ Σ m<sub>i</sub>·(r<sub>i</sub> − r<sub>cm</sub>)² / Σ m<sub>i</sub> ]</div>

Si se mantiene **constante** a lo largo de la trayectoria, la proteína sigue plegada.

[[IMG img/emm08/c8_rmsd.jpg 70% fija]]
<p class="cap">Arriba: RMSD de los Cα frente a la estructura de partida y R<sub>g</sub> de la ubiquitina en mis simulaciones a 300 K (azul) y 450 K (rojo). Abajo, en 3D y con los mismos colores: la estructura inicial (gris) superpuesta con la final a 300 K y a 450 K, y la final de cada una con una esfera de radio R<sub>g</sub>. A 300 K el RMSD oscila entre ~0,6 y 2 Å y acaba en una meseta de ~0,9 Å, y el R<sub>g</sub> se mantiene en ~11,9 Å: la proteína está estable. A 450 K la estructura se aleja más (RMSD ~2,2 Å, con mucho más ruido), pero el R<sub>g</sub> no aumenta (12,2–12,1 Å): en 0,4 ns la ubiquitina, que es muy estable, todavía no se despliega. Para verla desplegarse harían falta simulaciones mucho más largas.</p>

## 8.3 RMSF por residuo: ¿qué partes se mueven?

**La idea.** Ahora no interesa cuándo, sino **dónde**. Para cada residuo se calcula su **posición media** a lo largo de toda la trayectoria y luego cuánto se aparta de ella de media. Sale **un número por residuo**, y se representa a lo largo de la secuencia:

<div class="fml">RMSF<sub>i</sub> = √[ Σ<sub>t</sub> (r<sub>i</sub>(t) − r̄<sub>i</sub>)² / n ]</div>

**Picos** = zonas **flexibles** (lazos, extremos); **valles** = zonas **rígidas** (hélices, láminas, núcleo, zonas de unión).

**No confundir RMSD y RMSF:** el RMSD es **uno por fotograma** (cuánto se aleja **toda** la estructura en cada instante, frente a una referencia); el RMSF es **uno por residuo** (cuánto se mueve **cada residuo**, frente a su media).

[[IMG img/emm08/c8_rmsf.jpg 74% fija]]
<p class="cap">Arriba: RMSF de los Cα en mi dinámica a 300 K (azul) y el RMSF que se deduce del factor B del cristal 1UBQ (naranja, RMSF = √(3B/8π²)). Abajo, en 3D: el RMSF pintado sobre la estructura (grueso y rojo = se mueve mucho). El perfil es casi plano (~0,5 Å) en el núcleo y sube mucho en la cola C-terminal (hasta 6 Å en la Gly76). Los dos perfiles se parecen (r = 0,66 en los residuos 1–70), pero en la simulación la cola fluctúa mucho más que en el cristal, donde los contactos con las moléculas vecinas la sujetan.</p>

**Comparar RMSF y factores B** es una primera validación barata (el profesor lo hace en la lignina peroxidasa: el RMSF calculado con y sin Ca²⁺ muestra qué lazos se vuelven flexibles al quitar el calcio, Banci et al. 1996). Y en el complejo **HLA**, el RMSF muestra que los **lazos 4 y 7** y la **G162** se mueven menos con el antígeno unido.

## 8.4 Estructura secundaria frente al tiempo

Se asigna la estructura secundaria (DSSP) a **cada fotograma** y se pinta como un mapa **residuo × tiempo**. Sirve para ver si una hélice o una lámina **se pierde** o **se forma** durante la simulación (el profesor pone como ejemplo el dominio **KH1**).

[[IMG img/emm08/c8_dssp.jpg 86% fija]]
<p class="cap">Estructura secundaria (DSSP) de cada residuo de la ubiquitina a lo largo de mis dos simulaciones: hélice α en rojo, 3₁₀ en rosa, lámina β en cian, giros en amarillo. En 0,4 ns la estructura secundaria se mantiene a las dos temperaturas: la hélice α (23–34) y las hebras siguen ahí. A 450 K los extremos de la hélice, la zona 56–60 (hélice 3₁₀ y giros) y las hebras de los bordes «parpadean» mucho más entre un tipo y otro.</p>

## 8.5 Distancias, puentes de H, superficie accesible

Cualquier **distancia** o **ángulo** concreto se puede seguir frente al tiempo: un **puente salino**, un **puente de H**, la distancia de un ligando a un residuo catalítico, la apertura de un lazo… También el número total de **puentes de H** y la **superficie accesible al disolvente** (SASA), que aumenta si la proteína se despliega.

[[IMG img/emm08/c8_sb.jpg 92% fija]]
<p class="cap">Izquierda: distancia entre Lys27 y Asp52 de la ubiquitina a lo largo de mis dos simulaciones. Derecha, en 3D: el puente salino (azul, línea discontinua). El puente salino se mantiene formado (< 4 Å) en el 95 % (300 K) y el 98 % (450 K) de los fotogramas, con aperturas breves.</p>

## 8.6 Movimientos concertados: covarianza y PCA <span class="nx">· no ha caído</span>

Muchos átomos se mueven **a la vez** (un lazo entero, un dominio). Para encontrar esos movimientos colectivos:

1. Se calcula la **matriz de covarianza** de las posiciones de todos los Cα (cómo se mueve cada átomo **con respecto a los demás**). Normalizada, es el mapa de **correlación**: rojo = se mueven en la misma dirección; azul = en direcciones opuestas.
2. Se **diagonaliza** (análisis de componentes principales, **PCA**: R<sup>T</sup>CR = Λ). Los **autovectores** son los **modos de movimiento** y los **autovalores**, cuánto aporta cada uno.
3. Unos **pocos modos** (los primeros) explican **la mayor parte** del movimiento. Se representa la trayectoria **proyectada** sobre PC1 y PC2 (cada punto es un fotograma) y se ven las **poblaciones** de conformaciones.

El profesor lo usa en la **plastocianina** (Olloqui-Sariego et al. 2018) y en Muñoz-López et al. (2009).

[[IMG img/emm08/c8_pca.jpg 96% fija]]
<p class="cap">Arriba, de mi dinámica a 300 K: autovalores de los 10 primeros modos, proyección de la trayectoria sobre PC1 y PC2 (color = tiempo) y mapa de correlación entre residuos. Abajo, en 3D y en morado: las flechas del PC1 sobre cada Cα (dirección y amplitud del movimiento colectivo más grande). El primer modo (3,1 Å²) es casi el doble que los siguientes, y en el mapa de correlación se ven bloques de residuos que se mueven a la vez (las hebras emparejadas de la lámina). La proyección no muestra poblaciones separadas: en 0,4 ns la proteína solo vibra alrededor de una conformación.</p>

## 8.7 Resumen: qué parámetro responde a qué pregunta

| Parámetro | Uno por… | Qué pregunta responde | Se valida con… |
|---|---|---|---|
| **RMSD** frente al tiempo | fotograma | ¿Está equilibrada? ¿Es estable? ¿Cambia de conformación? | (estructura de rayos X / RMN) |
| **R<sub>g</sub>** | fotograma | ¿Sigue compacta? ¿Se expande o se separa un dominio? | **SAXS** (R<sub>g</sub>, curva I(s)) |
| **RMSF** | residuo | ¿Qué zonas son flexibles? | **factores B**, **relajación RMN** (NOE heteronuclear, R₁, R₂, S²) |
| **Estructura secundaria** | residuo y fotograma | ¿Se pierde o se forma una hélice o lámina? | **dicroísmo circular**, desplazamientos químicos |
| **Distancias, puentes de H** | fotograma | ¿Se rompe una interacción concreta? | **NOE**, **PRE**, FRET, mutantes |
| **SASA** | fotograma o residuo | ¿Se expone el núcleo hidrofóbico? | fluorescencia del Trp, intercambio H/D |
| **PCA** | modo | ¿Qué movimientos colectivos hay? | (difícil de medir directamente) |

# 9.Validar la dinámica con experimentos <span class="ex">· ha caído en examen</span>

Una dinámica es un **modelo**: hay que **contrastarla con datos experimentales** (el profesor lo destaca en rojo). La regla es elegir un experimento que mida **lo mismo** (flexibilidad, compacidad, distancias) **en la misma escala de tiempo**:

- **Flexibilidad (RMSF)** ↔ **relajación de RMN**: R₁, R₂ y sobre todo el **NOE heteronuclear** y el **S²**, que miden los movimientos de cada N–H en **ps–ns**, justo la escala de una dinámica. Es la validación más directa. También los **factores B** de un cristal (pero mezclan desorden).
- **Compacidad y forma (R<sub>g</sub>)** ↔ **SAXS**. En el ejemplo del profesor (**SET/TAF-1β**), la curva de SAXS solo se ajusta bien **incluyendo los modos de movimiento** de la dinámica: el modelo rígido no basta.
- **Distancias** ↔ **NOEs**, **PRE** (Tema 7), FRET.
- **Unión** (afinidad, qué residuos contactan) ↔ CSP en el HSQC, **ITC**, **SPR** (Temas 7 y 10).

**Lo que NO valida la dinámica** (trampa de Diciembre 2019-3.3): un **STD** mide qué partes de un **ligando** tocan la proteína y su afinidad, no cómo se mueve la proteína; y una **PRE con un lantánido** da **distancias** al ión paramagnético, no la flexibilidad en ps–ns.

# 10.Resumen del tema <span class="bx">· base para el examen</span>

| Concepto | Lo que hay que saber |
|---|---|
| **Factor B** | B = 8π²⟨u²⟩ ≈ 79⟨u²⟩; mezcla movimiento térmico y desorden; lado 5–60, principal 5–35 Å² |
| **τc** | ~1,3·10⁻¹²·M (Da) s; R₂ crece con τc; R₁ tiene un máximo en ω₀τc ≈ 1 |
| **NOE heteronuclear** | ≈ 0,8 rígido; < 0,65 o negativo, flexible (ps–ns) |
| **S²** | 1 rígido, 0 libre; ligado a la entropía conformacional |
| **R<sub>ex</sub>** | R₂ extra por intercambio en µs–ms (catálisis) |
| **Campo de fuerzas** | enlaces + ángulos + torsiones + LJ (R⁻¹², R⁻⁶) + Coulomb (q<sub>i</sub>q<sub>j</sub>/εR) |
| **Minimización** | cuesta abajo, se queda en mínimos locales; Monte Carlo–Metrópolis los salta |
| **Dinámica molecular** | Newton, F = −∇V; Δt 0,5–2 fs; disolvente implícito o explícito (TIP3P); termostato; NVT, NPT, NVE |
| **RMSD** | uno por fotograma; meseta baja = estable y equilibrada |
| **R<sub>g</sub>** | compacidad; si sube, se expande; se valida con SAXS |
| **RMSF** | uno por residuo; picos = flexible; se valida con NOE heteronuclear, S², B |
| **PCA** | pocos modos colectivos explican casi todo el movimiento |

# 11.Ejercicios de examen resueltos

Solo los **apartados de dinámica** de cada pregunta; las demás partes están en su tema.

##### EX-1 · Diciembre 2019

<div class="enun" markdown="1">
Un doctorando pretende hacer cálculos de dinámica molecular de diversos mutantes de una metaloproteína de 16 kDa de masa molecular, en los que la función del cofactor está afectada por la unión remota de un ión divalente, a unos 30 Å del centro catalítico. En la base de datos de Brookhaven, se encuentra con dos ficheros de coordenadas obtenidas mediante difracción de rayos X. La primera corresponde a la proteína silvestre, determinada con datos a 2,5 Å de resolución, y un factor R de 0.27. La segunda, a un mutante (C45S) con datos a 1.5 Å de resolución, con un R de 0.22.

**1.** Antes de comenzar a modelar los mutantes que quiere estudiar, decide hacer un modelo de la estructura del silvestre a partir del C45S. Tras obtener dicho modelo, lanza dos cálculos de dinámica. El primero utilizando la estructura cristalográfica del silvestre y, el segundo, utilizando el modelo del silvestre basado en la estructura del mutante C45S. En el análisis de las trayectorias se encuentra que la primera se estabiliza a los 24 ns, alcanzando un valor de RMSD de 8 Å con respecto a la estructura inicial. Durante las trayectorias, el radio de giro de la proteína aumenta en 3 Å. En el segundo cálculo, la trayectoria se estabiliza tras 3 ns, con un RMSD de 2,1 Å. El radio de giro no cambia. Explique los resultados, y decida qué estructura utilizaría en el apartado 2. **(1 punto)**

**2.** Tras seleccionar la estructura de partida, se modela el mutante E31A, en uno de los sitios de unión del ión divalente, a 33 Å del centro activo. Dicha mutación induce la pérdida de función de la proteína. Las distintas trayectorias presentan RMSDs para los átomos de la cadena principal entre 2,1 Å para el silvestre y 2,35 Å para el mutante E31A. Al analizar las fluctuaciones (RMSF) de los átomos de la cadena principal, se observa que son similares al silvestre para todos los residuos excepto en el lazo de la proteína donde se encuentra la mutación, donde aumentan. Haga una hipótesis sobre el fenómeno y explique qué análisis haría de las coordenadas de la trayectoria para comprobar dicha hipótesis. **(1,5 puntos)**

**3.** Buscando bibliografía con datos experimentales que sirvan para validar los cálculos, encuentra tres artículos. El primero es un análisis de afinidad de un inhibidor mediante STD; el segundo, un antiguo estudio sobre relajación espín-espín y espín-red más NOEs heteronucleares; el tercero es un viejo análisis de relajación paramagnética usando un lantánido. ¿Cuál de los tres usaría para la validación? **(0,5 puntos)**
</div>

El examen **no trae gráficas**: te dan los números. Te las dibujo para que veas qué se está describiendo.

[[IMG img/emm08/c8_dic19.jpg 82%]]
<p class="cap">Lo que describe el apartado 1: RMSD y R<sub>g</sub> de la dinámica partiendo del cristal del silvestre (rojo) y del modelo hecho desde el C45S (azul). ⚠️ Curvas dibujadas por mí a partir de los números del enunciado.</p>

**Cómo se razona (1):**

1. Las dos simulaciones son **de la misma proteína** (el silvestre): lo único que cambia es la **estructura de partida**.
2. La del cristal del silvestre es **peor**: **2,5 Å** y **R = 0,27** (alto; Tema 6). La del C45S es **mejor**: **1,5 Å** y **R = 0,22**.
3. Con la mala: RMSD de **8 Å** (enorme para 16 kDa), tarda **24 ns** en estabilizarse y el R<sub>g</sub> **crece 3 Å** → la proteína se **reorganiza o se expande**: la simulación está «arreglando» una estructura de partida con errores (o se está desplegando).
4. Con el modelo: **3 ns**, **2,1 Å** y R<sub>g</sub> constante → estable y equilibrada enseguida.

> **Respuesta de 10 (1).** El **RMSD** mide cuánto se aleja la estructura de la de partida a lo largo de la simulación, y el **radio de giro**, lo compacta que es. Partiendo del **cristal del silvestre**, la proteína tarda 24 ns en estabilizarse y lo hace a un RMSD de **8 Å**, con un aumento de R<sub>g</sub> de 3 Å: la estructura **cambia mucho y se expande** respecto a la inicial. Eso indica que la estructura de partida **no era un buen modelo** de la proteína en disolución: es de **baja resolución (2,5 Å)** y tiene un **R de 0,27** (alto: el modelo explica mal los datos), así que probablemente tiene errores (cadenas laterales o lazos mal colocados, contactos incorrectos) que la dinámica «corrige» reorganizando la estructura, o incluso desplegándola parcialmente. Partiendo del **modelo basado en el C45S** (1,5 Å, R = 0,22), la trayectoria se equilibra en 3 ns con un RMSD de 2,1 Å (normal para una proteína globular que se relaja de la estructura cristalina a disolución) y el R<sub>g</sub> no cambia: la proteína se mantiene **estable y compacta**. Usaría el **modelo basado en el C45S**. La mutación C45S es conservativa (S y C son casi isostéricas; solo cambia el S por el O), así que el modelo del silvestre hecho a partir de ella es fiable, siempre que la Cys45 no tenga un papel estructural (un puente disulfuro o la unión del metal), cosa que convendría comprobar.


[[IMG img/emm08/c8_dic19_rmsf.jpg 86%]]
<p class="cap">Izquierda: lo que describe el apartado 2, RMSF del silvestre (azul) y del E31A (rojo), igual en toda la proteína salvo en el lazo de la mutación. ⚠️ Curvas dibujadas por mí. Derecha, en 3D: el problema sobre una metaloproteína real, la plastocianina (1PLC): el centro activo con el Cu (naranja) y un lazo lejano (rojo) a 26 Å. ⚠️ La proteína del examen no se nombra; la plastocianina es solo una ilustración.</p>

**Cómo se razona (2):**

1. El RMSD global casi no cambia (2,1 frente a 2,35 Å): la proteína sigue **plegada**.
2. El RMSF solo sube **en el lazo** de E31 → ese lazo se vuelve **flexible**.
3. E31 es un **ligando del ión divalente** (su carboxilato lo coordina). Sin Glu, el ión **no se une** (o se une peor) → el lazo pierde lo que lo «anclaba».
4. La función se pierde **a 33 Å**: la rigidez del lazo con el ión se transmite al centro activo (**alostería**).
5. Para comprobarlo hay que **mirar el ión y el lazo en la trayectoria**, y buscar la conexión con el centro activo.

> **Respuesta de 10 (2).** **Hipótesis:** el Glu31 es uno de los **ligandos del ión divalente** en su sitio. Al quitar su carboxilato (E31A), el ión se une peor o **se pierde**, y el lazo que formaba el sitio de unión deja de estar «sujeto» por la coordinación: se vuelve **más flexible** (de ahí el aumento local del RMSF), mientras que el resto de la proteína sigue plegada (RMSD global casi igual). Como la función del cofactor depende de la unión **remota** del ión, esa flexibilidad (o un cambio de conformación del lazo) se **transmite** hasta el centro activo, a 33 Å, por una red de interacciones: es un efecto **alostérico**. **Análisis de la trayectoria:** (1) seguir la **distancia del ión** a sus ligandos (los demás residuos del sitio) a lo largo del tiempo, para ver si el ión **se escapa** o cambia de coordinación en el mutante; (2) los **puentes de H y salinos** del lazo con el resto de la proteína; (3) la **estructura secundaria** del lazo y de lo que hay alrededor frente al tiempo; (4) la **geometría del centro activo** (distancias y ángulos del metal-cofactor con sus ligandos) en silvestre y mutante, para ver si el cambio llega hasta allí; (5) un análisis de **movimientos concertados** (**matriz de covarianza y PCA**) para ver si el movimiento del lazo está **correlacionado** con el del centro activo, y qué camino de residuos los conecta. Si el ión se va, también se puede repetir la dinámica del silvestre **sin el ión**: si se reproduce el efecto del E31A, confirma que lo importante es la unión del ión.


> **Respuesta de 10 (3).** Usaría el **estudio de relajación espín-espín (T₂) y espín-red (T₁) con NOEs heteronucleares**. Estos datos de RMN miden la **dinámica de la cadena principal residuo a residuo** en la escala de **ps–ns**, la misma que se simula, y se pueden comparar directamente con el **RMSF** (o calcular S² y NOE a partir de la trayectoria): las zonas con NOE heteronuclear bajo deben ser las de RMSF alto. El **STD** mide la unión de un **inhibidor** (qué partes del ligando tocan la proteína y la afinidad), no la flexibilidad de la proteína. La **relajación paramagnética con un lantánido** da **distancias** de cada núcleo al ión paramagnético (sirve para la estructura o para ver dónde se une el metal), no la dinámica en ps–ns.


##### EX-2 · Convocatoria anterior

<div class="enun" markdown="1">
La timidilato quinasa de *Plasmodium falciparum* (PfTMK) es un **homodímero** que fosforila el dTMP y, con menor eficiencia, el dGMP. Por ITC se ha visto que el dTMP se une a los dos centros activos del dímero y el dGMP solo a uno.

Se hace entonces un análisis teórico mediante Dinámica Molecular de la enzima con sustratos unidos, dTMP en naranja, dGMP en azul, cuyos resultados se muestran en la última figura. Los datos en el panel A corresponden a la totalidad de los átomos de la proteína, los del panel B a los átomos de la cadena principal y el panel C a los átomos del deoxinucleótido utilizado en la simulación.

**3)** Explique e interprete los resultados, indicando si son consistentes o no con lo expuesto anteriormente.

**4)** ¿Mediría usted algún parámetro adicional a partir de las trayectorias calculadas? En caso afirmativo, indique el parámetro y qué información obtendría.
</div>

[[IMG img/emm02/ex_pftmk_md.jpg 62%]]
<p class="cap">Dinámica molecular: RMSD frente al tiempo. Naranja, dTMP; azul, dGMP.</p>

**Lo que se sabía antes** (apartados 1–2, Temas 2, 7 y 10): la PfTMK es un **dímero** (24,7 kDa en SEC, 12,4 kDa en SDS-PAGE); el **dTMP** es mejor sustrato (K<sub>M</sub> 22 µM, k<sub>cat</sub> 3,2 s⁻¹) que el dGMP (30 µM, 2,7 s⁻¹); la ITC da **n ≈ 1** por monómero con dTMP y **n ≈ 0,5** con dGMP, y en el HMQC las Ile del centro activo se **desdoblan** con dGMP (dímero **asimétrico**).

**Cómo se razona (3):**

1. **A (todos los átomos)**: con dGMP sube rápido a una meseta de **~3,5 Å**; con dTMP sube despacio hasta **~2,7 Å**.
2. **B (cadena principal)**: los dos llegan a **~2,2 Å**, pero el dGMP pasa por un **«bache»** (hasta ~3 Å entre 10 y 15 ns): cambio de conformación transitorio.
3. **C (ligando)**: el dGMP fluctúa entre **1,2 y 2,5 Å**; el dTMP se queda en **~1 Å**: el dTMP está bien **anclado** y el dGMP se **mueve** dentro del sitio.
4. Que A (todos los átomos) suba más que B (cadena principal) con dGMP indica que se reorganizan sobre todo las **cadenas laterales**.

> **Respuesta de 10 (3).** Se representa el **RMSD** frente al tiempo, respecto a la estructura de partida, de (A) todos los átomos de la proteína, (B) los de la cadena principal y (C) los del nucleótido. Todas las trayectorias se **estabilizan** (mesetas), así que los complejos son estables durante los 20 ns. Con **dTMP**, el ligando apenas se mueve en el sitio (RMSD ~1 Å) y la proteína llega despacio a una meseta moderada. Con **dGMP**, el ligando **fluctúa mucho más** (1,2–2,5 Å: cambia de orientación dentro del sitio), la proteína tiene un RMSD de todos los átomos **mayor** (~3,5 Å), y la cadena principal pasa por un cambio transitorio entre 10 y 15 ns. Como la cadena principal acaba igual con los dos ligandos (~2,2 Å) pero el RMSD de todos los átomos es mayor con dGMP, la diferencia está sobre todo en las **cadenas laterales** del sitio, que se **reacomodan** para alojar un ligando que no encaja bien. Es **consistente** con lo anterior: el **dTMP** es el sustrato fisiológico, con **menor K<sub>M</sub>** y **mayor k<sub>cat</sub>**, y se une a los dos sitios del dímero de forma equivalente; el **dGMP** se une peor, solo a **un sitio** del dímero (n ≈ 0,5 en la ITC) y de forma **asimétrica** (desdoblamiento de las Ile en el HMQC). Su peor acomodo en el sitio es coherente con su menor eficiencia catalítica. ⚠️ El enunciado no dice si la dinámica se hizo con el dímero o con un monómero ni con cuántos ligandos.

> **Respuesta de 10 (4).** Sí. El más útil es el **RMSF por residuo**: diría **qué regiones** se vuelven más flexibles con dGMP (por ejemplo, los lazos que cierran el centro activo o el lazo P), y si en el dímero las **dos subunidades se comportan distinto** (asimetría, como en el HMQC). También mediría: los **contactos y puentes de H ligando–proteína** frente al tiempo (qué residuos sujetan el dTMP y no el dGMP); la **distancia** del fosfato del nucleótido a los residuos catalíticos (o al ATP/Mg²⁺), que indicaría si el dGMP está en posición productiva; el **radio de giro** o la distancia entre subunidades (si el dímero se abre); y la **energía libre de unión** (MM-PBSA/GBSA) de cada ligando, para compararla con la ITC. El RMSF se puede validar con **relajación de RMN** (R₁, R₂ y NOE heteronuclear).


##### EX-3 · Convocatoria anterior

<div class="enun" markdown="1">
Posteriormente, el Dr. Ueda obtiene un modelo del complejo PriB con el péptido DnaT<sub>63-87</sub>, derivado de DnaT. Para apoyarlo, hace cálculos de dinámica molecular del complejo. Los resultados se muestran debajo.

**iii.** Explicar los datos que se muestran en la figura e interpretar los resultados.

**iv.** Sugerir un experimento que valide los resultados de la dinámica molecular.

*(Puntuación máxima de la pregunta: 3,5 puntos)*
</div>

[[IMG img/emm08/ex8_prib.jpg 52%]]
<p class="cap src">Figura del examen.</p>

**Cómo se razona:**

1. **Ejes**: RMSF (Å) de cada residuo del **péptido de DnaT**, en el **complejo** con PriB.
2. **Extremos** (57–63 y 80–87): RMSF de **4–7 Å** → libres, **no** tocan PriB.
3. **Centro** (~66–76): RMSF de **~1 Å** → **inmovilizado**: es la zona que **contacta** con PriB.
4. El pequeño pico en **62–63** separa el extremo libre del principio de la zona unida.

> **Respuesta de 10 (iii).** La figura muestra el **RMSF** de los Cα de cada residuo del péptido de DnaT a lo largo de la dinámica del complejo con PriB: cuánto se mueve cada residuo alrededor de su posición media. Los **extremos** del péptido (residuos ~57–63 y ~80–87) tienen fluctuaciones grandes (4–7 Å en el N-terminal, subiendo a ~4 Å al final): son **flexibles**, probablemente **no interaccionan** con PriB y quedan libres en el disolvente. La **región central (~66–76)** tiene un RMSF de **~1 Å**, tan bajo como el de una proteína plegada: está **inmovilizada**, lo que indica que es la zona que **se une** a PriB y se mantiene en su sitio durante la simulación. El modelo es, por tanto, **estable**: el péptido no se separa y su núcleo de unión (66–76) queda bien definido. Encaja con el CSP de los apartados anteriores (Tema 7), que localizaba el sitio de unión en PriB.

> **Respuesta de 10 (iv).** Medir la **dinámica del péptido en el complejo por RMN**: con el péptido de DnaT **marcado con ¹⁵N** (y PriB sin marcar), registrar el HSQC y la **relajación** (R₁, R₂) y el **NOE heteronuclear** de cada residuo del péptido unido. Los residuos 66–76 deberían tener **NOE alto** (~0,8, rígidos, como la proteína a la que se unen) y los extremos, **NOE bajo o negativo** (flexibles): sería una validación **residuo a residuo** del perfil de RMSF. Además, en la valoración del péptido ¹⁵N con PriB, los residuos 66–76 deberían ser los de **mayor CSP**. Otra validación complementaria: **mutar** residuos del centro del péptido (o los de PriB que contactan con ellos según el modelo) y medir la afinidad por **ITC** o SPR: debería **caer**, mientras que mutar los extremos no debería afectar.

⚠️ El enunciado dice DnaT<sub>63-87</sub>, pero el eje de la gráfica empieza en el **57**. O el péptido simulado era más largo, o hay un error en el enunciado: conviene comentarlo en el examen.


##### EX-4 · Convocatoria anterior

<div class="enun" markdown="1">
**1.** La leishmaniasis es una enfermedad tropical de importancia para la salud pública en ciertos países. Algunos productos naturales parecen ser efectivos para atajar la infección, pero sus dianas proteicas se desconocen. Mensah y colaboradores han abordado la búsqueda de inhibidores naturales para la **pteridina reductasa 1** (PTR1), enzima crucial para la biosíntesis del ADN como objetivo validado del parásito *Leishmania*. Para ello han recurrido a cálculos de acoplamiento (docking) seguidos de dinámica molecular obteniendo los resultados que se muestran en la figura:

**a)** Explicar brevemente lo que se representa en cada gráfica y qué información aporta, interpretando los resultados. **(1 punto)**

**b)** Indique cuál es el compuesto que elegiría para el tratamiento de la enfermedad. Justifique su respuesta y proponga un experimento que haría para comprobar los valores de afinidad que se presentan en el artículo citado, indicando qué. **(1 punto)**

**c)** Para hacer un escrutinio experimental de alto rendimiento mediante resonancia magnética nuclear para seleccionar de los distintos compuestos aquellos que unen PTR1, ¿qué tipo de experimento haría? Explique su fundamento y justifique la respuesta. **(1,5 puntos)**
</div>

[[IMG img/emm08/ex8_ptr1_d.jpg 100%]]


**Cómo se razona (a):**

1. **A (RMSD de cada ligando, tras superponer la proteína)**: la mayoría se estabiliza por debajo de **1,5 nm**. La **biopterina** (roja) salta entre **2 y 6 nm**: **se sale del sitio** de unión. La **chimanina D** (azul) se queda en ≈ 2,2 nm: ha cambiado de pose. La **xilopina** (morada), casi plana en ≈ 0,4 nm, es la **más estable**, incluso más que el inhibidor de referencia TAQ (≈ 0,7 nm).
2. **B (RMSD de la cadena principal de la proteína)**: todos entre **0,4 y 0,6 nm**, subiendo un poco: la proteína sigue plegada con todos los ligandos.
3. **C (RMSF por residuo)**: todas las curvas casi superpuestas; picos en los mismos **lazos** (~120–140, ~230–250, extremo C): los ligandos **no cambian la flexibilidad** general.
4. **D (R<sub>g</sub>)**: ~1,85–1,95 nm y estable → compacta con todos.

> **Respuesta de 10 (a).** **A** es el **RMSD de cada ligando** (átomos pesados) a lo largo de 200 ns, tras superponer la cadena principal de la proteína: mide cuánto se **mueve el ligando dentro del sitio** respecto a la pose del docking. Los ligandos con RMSD bajo y estable (< 0,5–1 nm) se mantienen **unidos** en la pose predicha; los que dan saltos grandes (hasta 4–6 nm, curva roja) **abandonan el sitio** o cambian de pose: el docking no era fiable para ellos. **B** es el **RMSD de la cadena principal de la proteína**: con todos los ligandos se mantiene en 0,4–0,6 nm, así que la proteína está **equilibrada y plegada**; ninguno la desestabiliza. **C** es el **RMSF por residuo**: las curvas de todos los complejos y de la apo son casi iguales, con picos en los mismos **lazos** y en los extremos: los ligandos **no alteran la flexibilidad** de la proteína (o lo hacen solo en los lazos cercanos al sitio activo). **D** es el **radio de giro** (total y en cada eje) frente al tiempo: estable (~1,85–1,95 nm) en todos, la proteína sigue **compacta**. En conjunto, la información que más discrimina entre compuestos es la del **panel A**.

> **Respuesta de 10 (b).** Elegiría el compuesto cuyo **RMSD de ligando es el más bajo y estable** durante toda la simulación (la **xilopina**, estable en ≈ 0,4 nm, por debajo incluso del inhibidor de referencia), porque se mantiene en la pose de unión sin desplazarse. Lo ideal es combinarlo con las **energías de unión** (docking y MM-PBSA) del artículo. Para comprobar la afinidad experimentalmente: una **ITC** (Tema 10), que da directamente K<sub>D</sub>, estequiometría y ΔH en disolución sin marcar nada, o un **SPR** (inmovilizando la PTR1 y pasando el compuesto), que da además k<sub>on</sub> y k<sub>off</sub>. También se puede medir la **inhibición de la actividad** (IC₅₀, K<sub>i</sub>). Una dinámica estable **no demuestra** que el compuesto se una con alta afinidad: hay que medirlo.


# 12.Ejercicios propuestos: papers reales, formato de examen

Cada ejercicio copia la **forma** de las preguntas del profesor, con un paper distinto y sus figuras originales (licencia CC BY). Algunos apartados piden **encontrar errores**.

##### P1 · Lipasa pancreática G233E: ¿todo un dominio flexible?

<div class="enun" markdown="1">
Mutaciones de la **lipasa pancreática humana** (PNLIP, ~450 residuos, dos dominios: N y C) se asocian a pancreatitis crónica porque la proteína **se pliega mal** y no se secreta. Para ver qué hace cada mutación, se simulan el silvestre (WT) y cuatro variantes (3 réplicas de cada una, AMBER ff14SB, agua TIP3P, con ciclos de calentamiento a 400 K y enfriamiento). La figura 1 muestra el **RMSF** del WT y del G233E tras superponer **todos los Cα** (A) o **los Cα de cada dominio por separado** (B). La figura 2 muestra el **radio de giro** medio (A) y máximo (B) de cada variante.

**1.1** Explique qué es el RMSF y qué indica la diferencia entre el WT y el G233E en el panel A de la figura 1. **(0,75 puntos)**

**1.2** Un estudiante concluye, viendo el panel A, que «la mutación G233E hace que **todo el dominio C** se vuelva más flexible». Con el panel B, diga si es correcto y qué está pasando realmente. **(1 punto)**

**1.3** Interprete la figura 2. ¿Es coherente con su respuesta a 1.2? **(0,75 puntos)**

**1.4** Proponga un experimento que permita comprobar la hipótesis de 1.2 en la proteína real. **(0,5 puntos)**
</div>

[[IMG img/emm08/p8_lip_f3.jpg 58%]]
<p class="cap src">Figura 1. Original: Hoffka y Szabó (2026) FEBS J 293: 6828, fig. 3 (CC BY). RMSF de los Cα del WT (azul) y del G233E (rojo); la flecha marca el residuo 233. (A) superposición con todos los Cα; (B) superposición por dominios.</p>

[[IMG img/emm08/p8_lip_f2.jpg 52%]]
<p class="cap src">Figura 2. Original: Hoffka y Szabó (2026) FEBS J 293: 6828, fig. 2 (CC BY). Radio de giro medio (A) y máximo (B) de cada variante en las trayectorias; las etiquetas indican el tamaño del efecto frente al WT.</p>

*Paper:* Hoffka G., Szabó A. (2026) «Molecular dynamics simulations elucidate the misfolding mechanisms of secretion-defective pancreatic lipase variants». *FEBS J* 293: 6828–6842. DOI 10.1111/febs.70627.

##### P2 · Fitoquímicos frente a la quinasa ABL1

<div class="enun" markdown="1">
Para buscar inhibidores naturales de la quinasa **ABL1** (diana de la leucemia mieloide crónica), se hace docking de 146 compuestos de la planta *Paramignya trimera* y se simulan los mejores, 100 ns y 3 réplicas, unidos a la ABL1 **silvestre** (WT, PDB 2HYY, 264 residuos) y a un **mutante resistente** (MUT, PDB 5MO4, 429 residuos con huecos). La figura 1 muestra el RMSD de la cadena principal (a) y del ligando (b); la figura 2, el radio de giro (a) y la superficie accesible (b). Línea continua: WT; discontinua: MUT.

**2.1** Explique brevemente qué se representa en cada gráfica e interprete los resultados. **(1 punto)**

**2.2** ¿Qué compuesto descartaría y por qué? ¿Cuál elegiría para el mutante? **(0,75 puntos)**

**2.3** Un estudiante escribe: «En la figura 2, el R<sub>g</sub> y la SASA del mutante son mucho mayores que los del silvestre (2,35 frente a 1,88 nm), así que **la mutación expande la quinasa** y por eso causa resistencia». Encuentre el error. **(0,5 puntos)**

**2.4** Proponga dos experimentos para confirmar la unión y medir la afinidad del mejor compuesto. **(0,75 puntos)**
</div>

[[IMG img/emm08/p8_abl_f5.jpg 92%]]
<p class="cap src">Figura 1. Original: Do et al. (2026) Int J Mol Sci 27: 10690, fig. 5 (CC BY). (a) RMSD de la cadena principal; (b) RMSD del ligando tras superponer la proteína. Media de 3 réplicas y banda min–max.</p>

[[IMG img/emm08/p8_abl_f7.jpg 92%]]
<p class="cap src">Figura 2. Original: Do et al. (2026) Int J Mol Sci 27: 10690, fig. 7 (CC BY). (a) Radio de giro; (b) superficie accesible al disolvente (SASA).</p>

*Paper:* Do T. H. et al. (2026) «Discovery of Potential *Paramignya trimera* Phytochemical Inhibitors of the ABL1 Kinase by GNINA Docking…». *Int J Mol Sci* 27: 10690. DOI 10.3390/ijms272310690.

##### P3 · PsrSp: validar una dinámica con relajación de RMN

<div class="enun" markdown="1">
**PsrSp** es un dominio extracelular de una proteína de *Streptococcus pneumoniae*. Se hace una dinámica molecular **muy larga (6 µs)**, con agua explícita (TIP3P), partiendo de un modelo de AlphaFold, y se calcula el RMSF en cuatro tramos de la trayectoria (I–IV) (figura 1). Por otro lado, se mide por RMN la **relajación cruzada** ¹H-¹⁵N **η<sub>xy</sub>** de cada N–H (figura 2, barras grises). La η<sub>xy</sub> se parece a R₂ pero **no le afecta el intercambio químico** lento; su valor absoluto **disminuye** cuando el N–H es más **móvil** en ps–ns. Las líneas de color de la figura 2 son la η<sub>xy</sub> **recalculada** a partir de cada tramo de la dinámica.

**3.1** Explique qué representa la figura 1 y qué zonas de la proteína son flexibles. ¿Por qué el RMSF no es igual en los cuatro tramos? **(1 punto)**

**3.2** Compare las dos figuras. ¿Valida la RMN a la dinámica? ¿Qué tramo se parece más al experimento en la región B (residuos ~270–300)? **(1 punto)**

**3.3** ¿Por qué los autores usan η<sub>xy</sub> en lugar de R₂ para comparar con la dinámica? **(0,5 puntos)**

**3.4** Encuentre un detalle de la figura 1 que obliga a tener cuidado al comparar con otras gráficas de RMSF del tema. **(0,25 puntos)**
</div>

[[IMG img/emm08/p8_psr_f4.jpg 80%]]
<p class="cap src">Figura 1. Original: Lesovoy et al. (2025) Int J Mol Sci 26: 8917, fig. 4 (CC BY). RMSF de los Cα en los tramos I (700–1200 ns, negro), II (1750–2250 ns, azul), III (2500–3000 ns, verde) y IV (4650–5150 ns, rojo). Arriba, la estructura secundaria del cristal y las regiones A–D.</p>

[[IMG img/emm08/p8_psr_f2.jpg 80%]]
<p class="cap src">Figura 2. Original: Lesovoy et al. (2025) Int J Mol Sci 26: 8917, fig. 2 (CC BY). η<sub>xy</sub> experimental (barras grises, 600 MHz) y recalculada desde cada tramo de la dinámica (mismos colores que la figura 1). Residuos 150–315.</p>

*Paper:* Lesovoy D. et al. (2025) «Accurate Protein Dynamic Conformational Ensembles: Combining AlphaFold, MD, and Amide ¹⁵N(¹H) NMR Relaxation». *Int J Mol Sci* 26: 8917. DOI 10.3390/ijms26188917.

##### P4 · α-sinucleína T72M: dinámica de una proteína desordenada

<div class="enun" markdown="1">
La **α-sinucleína** (140 residuos) es una proteína **intrínsecamente desordenada** relacionada con el Parkinson; tiene una región N-terminal, la región central **NAC** (que forma los agregados amiloides) y una cola C-terminal ácida. Se compara el silvestre (WT) con el mutante **T72M** mediante dinámica de **intercambio de réplicas** (REMD, 50 ns, disolvente implícito). La figura 1 muestra el **RMSF** de cada residuo (arriba) y la diferencia T72M − WT (abajo). La figura 2 es el **paisaje de energía libre** proyectado sobre los dos primeros componentes principales (PC1, PC2), con conformaciones representativas.

**4.1** Explique la figura 1. ¿Qué tiene de especial el RMSF de una proteína desordenada comparado con el de la ubiquitina o la PriB? ¿Qué regiones cambia la mutación? **(1 punto)**

**4.2** Explique qué es un análisis de componentes principales y qué indica la figura 2 para el WT y para el T72M. **(1 punto)**

**4.3** Un estudiante quiere demostrar que la simulación «está equilibrada» con una gráfica del **RMSD frente a la estructura inicial**. ¿Por qué no es buena idea en esta proteína? ¿Qué parámetro usaría y con qué técnica experimental lo validaría? **(0,75 puntos)**
</div>

[[IMG img/emm08/p8_syn_f1.jpg 60%]]
<p class="cap src">Figura 1. Original: Alıcı et al. (2026) Int J Mol Sci 27: 10934, fig. 1 (CC BY). RMSF del WT (verde) y del T72M (morado); abajo, la diferencia. Líneas discontinuas: límites de las regiones N-terminal, NAC y C-terminal.</p>

[[IMG img/emm08/p8_syn_f4.jpg 74%]]
<p class="cap src">Figura 2. Original: Alıcı et al. (2026) Int J Mol Sci 27: 10934, fig. 4 (CC BY). Paisaje de energía libre (ΔG, kcal/mol) sobre PC1–PC2 del WT y del T72M, con conformaciones representativas de los mínimos.</p>

*Paper:* Alıcı H., Saglam G., Uversky V. N., Coskuner-Weber O. (2026) «The T72M Variant Remodels Intramolecular Interaction Networks and Alters Correlated Motions and Conformational Dynamics…». *Int J Mol Sci* 27: 10934. DOI 10.3390/ijms272310934.

# 13.Soluciones de los ejercicios propuestos

###### P1 · Lipasa G233E

**1.1. Respuesta de 10:** El **RMSF** es la fluctuación de cada Cα alrededor de su **posición media** en la trayectoria: un valor por residuo; los picos son zonas flexibles (lazos, extremos). En el panel A, con la superposición de **todos los Cα**, el WT tiene picos aislados de 2–7 Å en algunos lazos y el resto en 1–2 Å. El **G233E** tiene un RMSF **mayor en casi toda la proteína** a partir del residuo ~220, y sobre todo en **todo el dominio C** (350–449), con picos de hasta 10 Å. Parece que la mutación «suelta» la mitad C de la proteína.

**1.2. Respuesta de 10:** **No es correcto.** El RMSF depende de **cómo se superponen** las estructuras. Si se superpone usando todos los Cα y los dos dominios **se mueven uno respecto al otro** (como dos cuerpos rígidos unidos por una bisagra), todos los átomos del dominio que «se mueve» respecto al ajuste parecen fluctuar mucho, aunque **dentro** de ese dominio no haya flexibilidad. En el panel B, al superponer **cada dominio por separado**, el RMSF del G233E en el dominio C vuelve a ser **igual al del WT** (~0,5–2 Å, con los mismos picos). Lo que hace la mutación no es aumentar la flexibilidad interna del dominio C, sino aumentar el **movimiento relativo entre los dominios N y C** (un movimiento de cuerpo rígido). Quedan algunas diferencias locales reales en el dominio N, cerca del 233 (~230–330). Así lo concluyen los autores: «a relative motion between the N- and C-terminal domains of the G233E variant».

**1.3. Respuesta de 10:** El **radio de giro medio** (A) del G233E es **mayor** que el del WT (~27,0 frente a 26,7 Å; efecto «grande»). Las demás variantes apenas cambian. El **R<sub>g</sub> máximo** (B) del G233E tiene una distribución **más ancha** (de ~54 a 62 Å). Es **coherente** con 1.2: si los dos dominios se separan o se mueven uno respecto al otro, la proteína es en promedio **menos compacta** y explora conformaciones más diversas. El cambio es pequeño (~0,3 Å): los dominios no se despliegan, se **desplazan**.

**1.4. Respuesta de 10:** **SAXS** de la proteína purificada (silvestre y G233E): el R<sub>g</sub>, la P(r) y el ajuste de las curvas con un conjunto de conformaciones de la dinámica indicarían si los dominios están más separados o son más móviles en el mutante (como en el ejemplo SET/TAF-1β del tema). También un **FRET** entre una sonda en cada dominio, o la **relajación de RMN** si el tamaño lo permitiera (~50 kDa, en el límite). ⚠️ La mutación impide la secreción, así que habría que expresarla en un sistema que la produzca soluble. Además, las simulaciones incluyen **ciclos a 400 K** (recocido simulado) para acelerar el desplegamiento: el RMSF y el R<sub>g</sub> no son solo los del estado nativo a 37 °C, y conviene tenerlo en cuenta al compararlos con un experimento.

###### P2 · ABL1 y fitoquímicos

**2.1. Respuesta de 10:** **Fig. 1a**: RMSD de la cadena principal de la quinasa frente a la estructura inicial, en 100 ns. Todas suben y se estabilizan en **0,15–0,30 nm** (1,5–3 Å): la proteína está **equilibrada y plegada** con todos los ligandos. Los complejos del mutante (discontinuas) llegan algo más alto (~0,25–0,30 nm) que los del WT (~0,18–0,22 nm). **Fig. 1b**: RMSD del **ligando** tras superponer la proteína: cuánto se mueve el compuesto **dentro del sitio**. La mayoría se queda en **~0,25–0,45 nm** (estables en su pose); el **P095 en el WT** (rojo continuo) salta a **~0,8–0,9 nm** a los ~15 ns; el **P101 en el MUT** (marrón discontinuo) está en ~0,9 nm; y el **P087 en el MUT** (azul discontinuo) sube sin parar hasta **~1,35 nm**, con una banda min–max enorme (en alguna réplica casi 2 nm): **se sale** o cambia de pose. **Fig. 2a**: R<sub>g</sub> estable en cada sistema (~1,88 nm WT; ~2,35 nm MUT): las proteínas siguen **compactas**. **Fig. 2b**: SASA estable (~140 nm² WT; ~218 nm² MUT); la ligera bajada inicial es la relajación de la estructura.

**2.2. Respuesta de 10:** **Descartaría el P087** (en el mutante), cuyo RMSD de ligando crece continuamente y varía mucho entre réplicas: no mantiene la pose del docking. El P095 en el WT también cambia de pose (salto a ~0,85 nm) aunque luego se estabiliza en otra posición. Para el **mutante** elegiría el compuesto con RMSD de ligando más bajo y estable con las tres réplicas coherentes: **P100** (naranja discontinuo, ~0,5 nm) o **P099/P098** (~0,35–0,4 nm). Habría que combinarlo con la energía de unión (MM-GBSA) del paper.

**2.3. Respuesta de 10:** El WT y el MUT **no son la misma construcción**: el WT (2HYY) tiene **264 residuos** y el MUT (5MO4) **429**, porque incluye otros dominios (con huecos). Una proteína con **más residuos** tiene, por tamaño, **más R<sub>g</sub> y más SASA**. La diferencia (1,88 frente a 2,35 nm) no la causa la mutación, sino que se comparan **proteínas distintas**. Para ver el efecto de una mutación hay que comparar construcciones **idénticas** salvo por la mutación, o comparar el R<sub>g</sub>/SASA **del mismo dominio**. Además, la resistencia de un mutante de quinasa se explica mejor por cambios **en el sitio** (contactos con el inhibidor, RMSD del ligando), no por el tamaño.

**2.4. Respuesta de 10:** (1) **ITC** (Tema 10): K<sub>D</sub>, estequiometría y ΔH de la unión del compuesto a la ABL1 en disolución. (2) **SPR**: la quinasa inmovilizada y el compuesto en flujo, para K<sub>D</sub>, k<sub>on</sub> y k<sub>off</sub>. También un **ensayo de actividad** (IC₅₀) y, para ver **dónde** se une, un **HSQC** (CSP) o el **STD** del compuesto (Tema 7). Una dinámica estable no prueba la afinidad.

###### P3 · PsrSp

**3.1. Respuesta de 10:** Es el **RMSF** de cada Cα, calculado en cuatro tramos de 500 ns de una dinámica de 6 µs. Las zonas flexibles son las regiones **A** (~155–160), la de **~195–205**, la **B** (~280–295, la más flexible, hasta 0,9 nm), la de **~345–350** y la **D** (~395–405); el resto (hélices y hebras) está en ~0,1 nm. Los tramos no coinciden porque en una simulación tan larga la proteína **cambia de conformación**: en cada tramo pasa más tiempo en un subconjunto distinto de estados (la **región D** y la zona **~200** son mucho más flexibles en el tramo IV, rojo; la **B** cambia según el tramo). Indica que hay **varios estados** con distinta dinámica y que tramos cortos no muestran todo.

**3.2. Respuesta de 10:** Sí, en general: las zonas con η<sub>xy</sub> **menos negativa** en el experimento (barras grises por encima de −10 s⁻¹: región A ~150–160, ~195–205 y región B ~270–300) son las mismas que tienen **RMSF alto** en la dinámica, y en las hélices y hebras la η<sub>xy</sub> es ~−14 s⁻¹ (rígido) con RMSF bajo. La validación es **residuo a residuo** y en la misma escala de tiempo (ps–ns). En la región B, los tramos **I, II y III** (negro, azul, verde) siguen bien la forma de las barras, mientras que el **IV** (rojo) da un perfil muy distinto en ~285–295 (una caída que no está en el experimento). La conformación del tramo IV está **menos poblada** en la realidad. ⚠️ Lectura aproximada de la figura; los autores eligen el conjunto I como el que mejor reproduce los datos y lo depositan en el PDB (9A9G).

**3.3. Respuesta de 10:** Porque **R₂** incluye el término **R<sub>ex</sub>** (intercambio conformacional en µs–ms), que la dinámica de ps–ns no reproduce y que «sube» R₂ en las zonas con intercambio. La η<sub>xy</sub> (relajación cruzada entre la interacción dipolar y la CSA) **no depende de R<sub>ex</sub>**, así que solo refleja el giro global y los movimientos rápidos, justo lo que la dinámica sí calcula.

**3.4. Respuesta de 10:** El eje de la figura 1 está en **nanómetros** («Fluctuations (nm)»), no en Å como la mayoría de gráficas de RMSF del tema (0,9 nm = 9 Å). Mal leído, se infravaloraría el movimiento 10 veces. Tampoco hay **réplicas** independientes, solo tramos de **una misma** trayectoria.

###### P4 · α-sinucleína T72M

**4.1. Respuesta de 10:** Es el **RMSF** de cada residuo del WT y del T72M, y su diferencia. A diferencia de una proteína plegada (RMSF de 0,5–2 Å en el núcleo), aquí los valores son **enormes** en toda la cadena (2–10 Å en el WT, hasta 28 Å en el extremo del T72M): no hay núcleo estable. Es una proteína **desordenada** en la que el «RMSF alrededor de la posición media» tiene poco sentido físico, porque **no hay** una posición media bien definida. Los mínimos relativos (~15–25 y ~45–60 en el WT) son las zonas **algo más estructuradas o compactas**. La mutación **T72M** (en la región **NAC**) aumenta algo el RMSF del N-terminal y de la NAC (+2–5 Å), y sobre todo cambia la **cola C-terminal**: mucho más móvil en ~100–118 y en ~130–140 (+15–22 Å), y algo menos en ~120–128. El efecto se transmite **lejos** del sitio de la mutación.

**4.2. Respuesta de 10:** El **PCA** diagonaliza la matriz de covarianza de las posiciones atómicas de la trayectoria. Sus **autovectores** son los movimientos colectivos (modos), ordenados por cuánto contribuyen. PC1 y PC2 son los dos más importantes. Cada fotograma se **proyecta** sobre PC1 y PC2, y con su frecuencia se calcula un **paisaje de energía libre** (ΔG = −kT·ln P): las zonas **oscuras (rojas)** son las conformaciones **más pobladas** (mínimos); las azules, las raras. El **WT** explora una región **compacta** del espacio PC1–PC2 con dos o tres mínimos cercanos (en uno domina, ~PC1 −10, PC2 −5). El **T72M** explora una región **mucho más amplia** (un anillo de −30 a +30), con dos poblaciones **separadas** (~PC1 −22 y ~+20): la mutación hace el conjunto de conformaciones **más heterogéneo** y redistribuye las poblaciones. ⚠️ El PCA de WT y mutante se hace por separado («independent PC1–PC2»), así que los ejes **no son los mismos** en las dos gráficas: solo se puede comparar la forma y la extensión, no la posición de los mínimos.

**4.3. Respuesta de 10:** En una proteína desordenada **no hay estructura de referencia**: la conformación inicial es una de tantas, y el RMSD respecto a ella crece mucho y fluctúa siempre (no llega a una meseta) aunque la simulación esté bien. Es mejor seguir el **radio de giro** (su **distribución**: debe dejar de cambiar con el tiempo o ser igual en tramos o réplicas distintas), y validarlo con **SAXS** (R<sub>g</sub> y la curva de Kratky, Tema 4). El contenido de estructura secundaria se valida con **dicroísmo circular** y con los **desplazamientos químicos** de la RMN (Tema 7), y la flexibilidad con el **NOE heteronuclear**. ⚠️ Además, la simulación usa **disolvente implícito**, que suele dar proteínas desordenadas **demasiado compactas**: otro motivo para compararla con SAXS.
