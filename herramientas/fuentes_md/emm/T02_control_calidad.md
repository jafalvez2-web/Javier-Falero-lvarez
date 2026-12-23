<div class="cab" markdown="1">
<div class="t1">Tema 2 : Control de calidad de las muestras</div>
<div class="t2">2º CURSO / PRIMER CUATRIMESTRE</div>
<div class="n">JAVIER FALERO ÁLVAREZ</div>
<div class="g">GRADO EN BIOQUÍMICA · ESTRUCTURA DE MACROMOLÉCULAS</div>
<hr>
</div>

# 0.Lo que vale este tema y lo mínimo que tienes que saber

<div class="idea" markdown="1">
**Importancia: ⭐⭐ (media).** En los exámenes que tenemos, este tema **nunca ha salido como pregunta entera**. Siempre aparece como **un apartado o un dato** dentro de una pregunta de otra técnica:

- **PFTMK:** la SEC da 24,7 kDa y la SDS-PAGE 12,4 kDa → hay que deducir que es un **dímero**.
- **Diciembre 2019, pregunta 2:** el **DLS** da partículas de más de 1 µm → la proteína **ha agregado**, y por eso las Tm no valen.
- **SLR1 (ejercicio 13 de VIOQUE_3):** fundamento de la **SEC** e interpretar qué construcciones forman complejo (1 punto), más un **control** (0,5 puntos).
- **Enero 2025, 2.2:** la **espectrometría de masas** dice que el inhibidor se une **covalentemente**, y hay que ver si cuadra con el SPR.

En la sección 6 solo están las preguntas que se contestan con este tema (Diciembre 2019 y SLR1 i–ii). PFTMK y Enero 2025 van en el Tema 10, porque sus apartados son de ITC, SPR, RMN y dinámica.

**Lo mínimo (si vas justo de tiempo, estudia solo esto):**

1. **SEC:** separa por **tamaño**; las grandes salen **antes**; con patrones se calcula la masa. Es **nativa**.
2. **SDS-PAGE:** **desnaturaliza** y da la masa de **una cadena**. **SEC ÷ SDS = nº de subunidades.**
3. **Espectrometría de masas:** masa **exacta** (± 1 Da). Sirve para ver **mutantes, modificaciones y ligandos covalentes** (la masa sube lo que pesa el ligando). MALDI da **una carga**, ESI da **muchas** (hay que **deconvolucionar**).
4. **Oligómero ≠ agregado.**
5. **DLS:** mide el **radio hidrodinámico** por cómo **parpadea** la luz dispersada. **Partículas enormes o PDI alto = agregados.** En **intensidad** las grandes dominan muchísimo (∝ d⁶).
6. **SEC-MALS:** da la **masa absoluta** de cada pico de la SEC.

**Lo que puedes saltarte:** la química de la ionización (colisión electrónica, ácido-base…), la tabla de analizadores salvo el **TOF**, la tabla de enzimas de la huella peptídica, los predictores de agregación (AGGRESCAN, TANGO…) y el detalle de la ultracentrifugación.
</div>

- «(T2 p. 5)» quiere decir página 5 del PDF del Tema 2 del profesor.
- ⚠️ marca lo que **no viene en las diapositivas**, los errores de las diapositivas o de tus apuntes, y lo que conviene comprobar.
- Al final están **todos los ejercicios de examen** en los que sale algo de este tema, **copiados tal cual y resueltos enteros**, y después los **ejercicios propuestos** con sus soluciones.

# 1.¿Por qué hay que controlar la calidad?

Las técnicas de los temas siguientes (RMN, rayos X, ITC, SAXS…) son **muy caras**: horas de aparato, proteína marcada con isótopos, cristales… Antes de gastar ese dinero tienes que estar seguro de **tres cosas**, que son las preguntas de la diapositiva (T2 p. 1):

1. **¿Tengo exactamente la muestra que quiero?** Es la **identidad**: que sea mi proteína, que sea el mutante correcto y que no tenga modificaciones inesperadas.
2. **¿Oligomeriza mi muestra?** Es el **estado de oligomerización**: si va sola o en grupos de 2, 3, 4…
3. **¿Agrega?** Es la **homogeneidad**: si se está pegando en grumos que estropearán cualquier medida.

La imagen del profesor de la «chatarra» convertida en una bola compacta resume la idea: **«¡Gastemos dinero solo con muestras analizables!»** (T2 p. 16). Y además, para todas las técnicas cuantitativas, hace falta **saber exactamente la concentración**.

Para responder a cada pregunta hay técnicas de **baja resolución** (rápidas y baratas, dan la masa aproximada: SEC y SDS-PAGE) y de **alta resolución** (dan la masa exacta: espectrometría de masas).

[[IMG img/emm02/f_tres_preguntas.jpg 100%]]

<p class="cap">Las tres preguntas del tema con proteínas reales en 3D. ① Identidad: citocromo c (PDB 1HRC) con la Tyr48 que se cambia en el mutante del ejemplo de la diapositiva. ② Oligomerización: la hemoglobina (PDB 4HHB) es un tetrámero, cuatro cadenas (cada color, una) con contactos fijos. ③ Agregación: grumos de distintos tamaños, con las copias de la proteína pegadas sin orden.</p>

# 2.Masa molecular a baja resolución

## 2.1 Cromatografía de exclusión molecular (SEC)

**Cómo funciona.** La columna está rellena de **bolitas porosas** (en tus apuntes, «esponjas»). Imagina un aparcamiento lleno de laberintos pequeñitos: un coche pequeño se mete por todos los recovecos y tarda mucho en salir, mientras que un camión no cabe por ninguno y cruza por el pasillo principal. En la columna pasa lo mismo: las moléculas **grandes no caben en los poros**, solo pueden ir por el espacio entre las bolitas y **salen antes**; las **pequeñas entran en los poros**, recorren mucho más volumen y **salen después**. Por eso se llama **cromatografía de exclusión molecular (SEC)** o **filtración en gel**: separa por **tamaño**, y el dato que se mide es el **volumen de elución (Ve)**, que es **menor cuanto mayor es la molécula**.

[[IMG img/emm02/x_sec.jpg 96% fija]]

**Los dos límites de la columna: V₀ y Vt.** Para entenderlos hay que fijarse en **dónde está el agua (el tampón)** dentro de la columna. Hay agua en dos sitios: **entre las bolitas** (los huecos de fuera) y **dentro de las bolitas** (los poros de la red de fibras). Cada molécula solo puede recorrer el agua en la que cabe, y **cuanta más agua tiene que recorrer, más tarda en salir** (es como recorrer una casa: si solo puedes ir por el pasillo terminas enseguida, pero si puedes entrar en todas las habitaciones tardas mucho más).

[[IMG img/emm02/f_v0vt.jpg 90%]]

- **V₀ (volumen de exclusión, *void volume*)**: es el volumen de **agua que hay fuera de las bolitas**. Lo **tan grande que no entra en ningún poro** (agregados, complejos enormes) solo puede recorrer esa agua, así que sale **todo junto y el primero**, en V₀. Por eso **un pico en V₀ suele significar agregado**. Nada puede salir antes de V₀.
- **Vt (volumen total)**: es **toda el agua de la columna**, la de fuera más la de dentro de las bolitas. Lo **tan pequeño que entra en todos los poros** (sales, azida, el propio tampón) recorre toda esa agua y sale **todo junto y el último**, en Vt.
- **Entre V₀ y Vt** salen las proteínas «normales», que entran en una parte de los poros: cuanto más pequeña, más poros puede usar y más tarde sale. Esa franja es la **zona útil** de la columna, y es donde se hace la recta de calibrado de abajo. Si dos proteínas salen las dos en V₀ (o las dos en Vt), la columna **no puede distinguirlas**: habría que usar otra columna con poros de otro tamaño.

⚠️ La analogía de la casa y lo de cambiar de columna son míos, para que se entienda; no los dijo el profesor.

**Cómo se saca la masa: el calibrado.** El Ve depende del tamaño, pero el tamaño no es directamente la masa. Por eso se pasan **patrones de masa conocida** y se hace una **recta de calibrado de log M frente a Ve** (en la zona útil de la columna es casi una recta). Luego pasas tu proteína, mides su Ve y lees su masa en la recta.

[[IMG img/emm02/f_sec_calib.jpg 100%]]

**Dos usos** (T2 p. 3): la SEC **preparativa** sirve para **purificar** (separar tu proteína de agregados y contaminantes) y la **analítica** sirve para **medir** la masa aparente y el estado de oligomerización. Y es una técnica **nativa**: la proteína pasa plegada y con sus subunidades unidas, así que **ves el complejo entero**.

[[IMG img/emm02/d06.jpg 55%]]

<p class="cap">Diapositiva del profesor (T2 p. 3): la muestra entra en la columna, las de alta masa salen antes (Ve menor) y las de baja masa después.</p>

<div class="warn" markdown="1">
**La trampa de la SEC (sale mucho en las preguntas de «¿es consistente?»):** la SEC **no mide la masa, mide el tamaño** (el **radio hidrodinámico**, lo que ocupa la molécula al moverse en el agua con su capa de agua). El calibrado supone que tu proteína es **globular como los patrones**. Si es **alargada** o **desordenada** (una IDP, un extremo flexible, una etiqueta larga), ocupa mucho más de lo que pesa y **sale antes de lo que le tocaría: la SEC sobrestima su masa**. Y si se pega a la resina, sale tarde y **la subestima**. Por eso la SEC sola nunca es una prueba definitiva; la masa real la da el **SEC-MALS** (apartado 4.4).
</div>

[[IMG img/emm02/f_rh_forma.jpg 92%]]

<p class="cap">Dibujo propio. Dos proteínas que pesan lo mismo (30 kDa). La alargada, al girar en el agua, ocupa una esfera mucho mayor (radio hidrodinámico grande), así que en la SEC sale antes y el calibrado, que está hecho con proteínas globulares, le asigna una masa que no tiene.</p>

## 2.2 SDS-PAGE

**Cómo funciona.** Antes de cargar la muestra se calienta con **SDS**, un detergente con carga negativa, y normalmente con **β-mercaptoetanol** o **DTT**, que rompen los **puentes disulfuro**. El SDS **desnaturaliza** la proteína, **separa las subunidades** y las recubre de cargas negativas en una cantidad **proporcional a su longitud**. Así todas tienen la misma carga por unidad de longitud y la misma forma de «churro», y en el gel de poliacrilamida, que actúa como una malla, **solo cuenta el tamaño de la cadena**: las cortas avanzan más hacia el polo +. Comparando con un **marcador** de masas conocidas sale la masa de **cada cadena** (T2 p. 4).

[[IMG img/emm02/x_sds.jpg 96% fija]]

La idea clave es que, como desnaturaliza y separa las subunidades, **la SDS-PAGE te da la masa de UNA cadena polipeptídica**, no la del complejo. Además, si en el carril aparece una sola banda, sabes que la muestra está **pura**.

## 2.3 SEC + SDS-PAGE = estado de oligomerización

Juntando las dos técnicas: la SEC (nativa) mide el complejo entero y la SDS-PAGE (desnaturalizante) mide una cadena. Al dividir, sale el **número de subunidades**:

[[IMG img/emm02/f_sec_sds.jpg 100%]]

Es exactamente el razonamiento del ejercicio de la **PFTMK** (la pregunta va en el Tema 10, porque sus apartados son de ITC, RMN y dinámica): 24,7 / 12,4 ≈ 2, así que es un **homodímero**. «Homo» porque en la SDS sale **una sola banda**: las dos cadenas son iguales. Si salieran dos bandas distintas cuya suma diera la masa de la SEC, sería un **heterodímero**.

<div class="idea" markdown="1">
**Cómo redactarlo:** «La SEC es una técnica **nativa** que separa por **radio hidrodinámico** y, tras calibrar con patrones, da una masa aparente de 24,7 kDa para la proteína **plegada**. La SDS-PAGE es **desnaturalizante**: separa las subunidades y da la masa de **cada cadena** (12,4 kDa). Como 24,7/12,4 ≈ 2 y aparece una sola banda, la enzima es un **homodímero** en disolución. Sería conveniente confirmarlo con **SEC-MALS** o **AUC**, porque la SEC supone que la proteína es globular.»
</div>

# 3.Masa a alta resolución: espectrometría de masas

## 3.1 ¿Para qué hace falta tanta precisión?

La SDS-PAGE tiene un error de **varios kDa**. Eso no basta para responder a preguntas como estas (T2 p. 4):

- **¿Es esta realmente mi proteína?**
- **¿Es el mutante que quiero?** Una mutación puntual cambia la masa unas decenas de Da.
- **¿Tiene alguna modificación postraduccional** (fosforilación, oxidación, acetilación…)?

La **espectrometría de masas (MS)** mide la masa con un error de **≈ 1 Da o menos**.

**Ejemplo de la diapositiva: citocromo c silvestre frente al mutante Y48pCMF** (Guerra-Castellano *et al.* 2015, T2 p. 5). En el mutante, la Tyr48 se cambia por p-carboximetil-fenilalanina, que imita una fosfotirosina. Primero, dónde está ese residuo:

[[IMG img/emm02/r2_y48.jpg 45%]]

<p class="cap">Citocromo c (PDB 1HRC): la Tyr48 (barras naranjas) que se cambia por pCMF. Es un cambio de un solo residuo, de 42 Da en una proteína de 12 235 Da: en el gel no se nota, en MS sí.</p>

[[IMG img/emm02/f_sds_vs_ms.jpg 100%]]

Cómo se lee la gráfica: en la **SDS-PAGE** (izquierda) los dos dan **la misma banda**, porque 42 Da no se notan en un gel. En la **MS** (derecha) el WT sale a **12 235,3** y el mutante a **12 277,9**: **Δ ≈ 43 Da**. Cuadra con el cambio químico, porque el −OH de la Tyr (17 Da) se sustituye por un −CH₂−COOH (59 Da), que suma **42 Da**.

[[IMG img/emm02/d10.jpg 55%]]

<p class="cap">La diapositiva original: SDS-PAGE frente a MS de WT y Y48pCMF (T2 p. 5).</p>

Los cambios de masa que tienes que saber reconocer (⚠️ la tabla no está en las diapositivas, pero es lo que se usa para interpretar un espectro):

[[IMG img/emm02/f_shifts.jpg 92%]]

La fila importante para el examen es la del **ligando covalente**: si un fármaco forma un **enlace covalente** con la proteína, el complejo **no se separa** al ionizarlo, y la masa de la proteína **aumenta exactamente lo que pesa el fármaco** (menos lo que pierda al reaccionar, si se libera algún grupo). Se llama **aducto**. Un ligando **no covalente**, en cambio, normalmente se suelta en la ionización y verías la proteína con su masa normal. Esto sale en Enero 2025 (CDK2), pero mezclado con SPR, así que esa pregunta va en el Tema 10.

[[IMG img/emm02/f_aducto.jpg 92%]]

<p class="cap">Dibujo propio con números de ejemplo. Lo que se mira es el espectro ya deconvolucionado (masa en el eje X): con un fármaco covalente el pico de la proteína se desplaza exactamente lo que pesa el fármaco; con uno no covalente no se mueve. El piquito que queda en M en el centro es proteína que no ha reaccionado.</p>

## 3.2 Partes de un espectrómetro de masas

Un espectrómetro **no pesa moléculas, pesa iones**: no puede medir directamente la masa, pero sí cómo se mueve un ion en un campo eléctrico o magnético, y eso depende de la **relación masa/carga (m/z)**. Por eso la muestra pasa por cuatro partes (T2 p. 6):

[[IMG img/emm02/f_ms_esquema.jpg 100%]]

1. **Entrada:** directa, o acoplada a una cromatografía de gases (GC) o líquida (LC).
2. **Fuente de ionización:** pasa las moléculas a **iones en fase gas**. Es el paso difícil con proteínas, porque son grandes y frágiles.
3. **Analizador:** separa los iones según su **m/z**, en **vacío**. Puede haber dos en serie (MS/MS).
4. **Detector:** cuenta los iones. El resultado es el **espectro**: intensidad frente a m/z.

Fíjate en que el eje X es **m/z**, no masa: un ion de 10 000 Da con 10 cargas sale a m/z ≈ 1000.

## 3.3 Fuentes de ionización «suaves»: MALDI y ESI

Para proteínas se usan dos fuentes **suaves**, que ionizan sin romper la molécula:

**MALDI** (*Matrix-Assisted Laser Desorption Ionization*). Mezclas la proteína con una **matriz** (una molécula orgánica pequeña que absorbe la luz del láser) y lo dejas **cristalizar** en una placa. Un **láser pulsado** calienta la matriz, que se **vaporiza** de golpe y arrastra a la proteína al gas (**desorción**), y por el camino le **transfiere un protón (H⁺)**. Como la proteína no absorbe el láser directamente, no se rompe. El resultado son iones con **casi siempre una sola carga**, [M+H]⁺. Se acopla casi siempre a un analizador **TOF** (MALDI-TOF), porque los dos funcionan por pulsos.

[[IMG img/emm02/x_maldi.jpg 78% fija]]

**ESI** (*ElectroSpray Ionization*). La muestra va **en líquido** por una aguja con **varios kV**. Sale en forma de un **spray de gotitas cargadas**. El disolvente se evapora, la gota **encoge**, sus cargas quedan cada vez más apretadas y, cuando la **repulsión entre cargas** supera a la **tensión superficial** (F<sub>Coulomb</sub> > γ, T2 p. 6), la gota **se rompe** en otras más pequeñas. Al final quedan iones de proteína con **muchas cargas**: [M+zH]^z+. Como trabaja con disoluciones, se acopla fácilmente a una **HPLC (LC/MS)**.

[[IMG img/emm02/x_esi.jpg 78% fija]]

| | **MALDI** | **ESI** |
|---|---|---|
| Muestra | sólida, cocristalizada con matriz | **líquida** (se acopla a LC) |
| Cómo ioniza | láser → la matriz se vaporiza y cede H⁺ | spray en campo eléctrico → las gotas encogen y se rompen |
| Cargas | casi siempre **1** ([M+H]⁺) | **muchas** ([M+zH]^z+) |
| Espectro | pocos picos, fácil de leer | «peine» de picos: hay que **deconvolucionar** |
| Analizador típico | TOF | cuadrupolo, trampa, Orbitrap |

[[IMG img/emm02/d12.jpg 55%]]

<p class="cap">Diapositiva del profesor: MALDI frente a ESI (T2 p. 6).</p>

La tabla de la diapositiva T2 p. 7 (Nadler *et al.* 2017) compara cuántos péptidos de un proteoma detecta cada fuente: ESI detecta más (42 % frente a 19 %) y MALDI favorece los péptidos con **Arg** en el extremo C. Ahí sale el **GRAVY** (*grand average of hydropathy*), la media del índice de hidropatía de la secuencia del Tema 1: **positivo = hidrofóbico**. No hace falta memorizar la tabla.

### Cómo se leen las gráficas de Nadler (figuras 1–4 del Tema 2 de los apuntes de Elena)

**De dónde salen.** Nadler *et al.* (2017) cogen el **proteoma completo de células humanas de páncreas**: miles de proteínas a la vez. Lo separan en un **gel SDS-PAGE** y cortan cada carril en trozos, que juntan en **13 fracciones** según el tamaño de las proteínas (el método se llama **GeLC-MS**: gel + cromatografía líquida + masas). Digieren cada fracción con **tripsina** y miden los péptidos con **ESI** o con **MALDI**, con el mismo tipo de analizador. Al final comparan **qué péptidos ve cada fuente**: más de 72 000, y solo el **39 %** salen con las dos. Es decir, **cada fuente ve cosas distintas**.

**Figura 1: el control de que el fraccionamiento ha salido bien.** Es la gráfica (redibujada) y debajo cómo se lee cada panel:

[[IMG img/emm02/t2_nadler_f1.jpg 92%]]
<p class="cap">Redibujado de la figura 1 de Nadler <i>et al.</i> 2017 (valores leídos a ojo de la copia de los apuntes de Elena). a: masas de todas las proteínas; b: proteínas identificadas por fracción; c: masas de las proteínas de cada fracción; d: en cuántas fracciones aparece cada péptido.</p>

- **Panel a (histograma de masas).** El eje X es el **log₁₀ de la masa**: 4 = 10 kDa, 5 = 100 kDa. La mayoría de las proteínas identificadas pesan entre **15 y 80 kDa** (máximo en log ≈ 4,3, unos 20 kDa). Hay pocas muy grandes (> 200 kDa): es la forma típica de un proteoma.
- **Panel b (proteínas por fracción).** En cada una de las 13 fracciones se identifican **unas 750–1000 proteínas**. Todas las barras son parecidas: **ninguna fracción está vacía ni saturada**.
- **Panel c (masas en cada fracción).** Cada punto es una proteína. La nube **sube un poco** de la fracción 1 a la 13: las primeras tienen proteínas más pequeñas y las últimas, más grandes. El gel ha separado **por tamaño**. Hay solapamiento porque una proteína puede aparecer también rota o modificada.
- **Panel d (en cuántas fracciones sale cada péptido).** Cada color es un número de fracciones. Casi dos tercios de los péptidos salen en **una sola fracción** (blanco) y unos 20 % en **dos** (gris claro); el resto (colores) es muy poco. Eso quiere decir que **el gel separa bien**: cada proteína cae en su fracción y no se reparte por todas. ESI y MALDI dan casi lo mismo.

**¿Para qué separar?** Para que en cada medida haya **menos péptidos a la vez** y las señales no se solapen. En ESI, además, así los péptidos no compiten por la carga.

**Figura 2: qué aminoácidos ve mejor cada fuente.**

[[IMG img/emm02/t2_nadler_f2.jpg 88%]]
<p class="cap">Redibujado de la figura 2 de Nadler <i>et al.</i> 2017. a: identificación de los péptidos que contienen cada aminoácido, relativa a lo esperado. b: el original son tres logos de secuencia; aquí solo se dibuja la última posición (extremo C). ⚠️ Los porcentajes de K y R están estimados a ojo por la altura de las letras del logo.</p>

**Panel a (cada aminoácido).** Para cada aminoácido, el eje Y dice si los péptidos que lo llevan se identifican **más (> 1) o menos (< 1) de lo que tocaría** según su abundancia en la base de datos. El eje es logarítmico: 2 es el doble y 0,5 la mitad. Hay que fijarse en los **asteriscos** (diferencias significativas):
- **Arg (R): MALDI muy por encima.** En MALDI el péptido tiene que capturar **un solo protón**, y el grupo que mejor lo agarra es el **guanidinio de la Arg** (pK<sub>a</sub> ≈ 12,5). Como la tripsina corta detrás de Lys o Arg, cada péptido acaba en una de las dos, y los que acaban en **Arg** «ganan» en MALDI.
- **Lys (K): ESI por encima.** En ESI el péptido coge **varios protones** en la gota, y basta con tener grupos básicos; no hace falta que sea el mejor.
- **His (H): ESI la pierde.** Se explica en la figura 3e y 3h.
- **Met (M): MALDI la pierde** (≈ 0,3). Es por la **Met oxidada** (figura 4).
- **Tyr (Y), Phe (F) y Gln (Q): un poco mejor en MALDI.** **Asp (D): un poco mejor en ESI.** **Trp (W) y Cys (C): las dos fuentes los ven mal**, sin diferencia entre ellas.

**Panel b (logos de secuencia).** Un **logo** apila, en cada posición del péptido, las letras de los aminoácidos que aparecen ahí; cuanto más alta la letra, más frecuente. Lo único que cambia de verdad entre los tres grupos es la **última posición (extremo C)**:
- **Solo ESI:** la mayoría acaban en **K**.
- **Los dos:** más R que K.
- **Solo MALDI:** casi todos acaban en **R**.

Es la misma conclusión que el panel a: **MALDI necesita la Arg**.

**Figura 3: qué propiedades tienen los péptidos que ve cada fuente.**

[[IMG img/emm02/t2_nadler_f3.jpg 100%]]
<p class="cap">Redibujado de la figura 3 de Nadler <i>et al.</i> 2017 (valores leídos a ojo). Naranja = péptidos que solo ve MALDI; azul = solo ESI; verde = los ven las dos; gris (f) = lo esperado según la base de datos.</p>

En todos los paneles con curvas, el truco es el mismo: **buscar dónde se separa la curva naranja** (solo MALDI) de la azul y la verde.
- **a, índice alifático** (cuántos Ala, Val, Ile y Leu hay; es una medida de lo «grasiento» que es el péptido). La naranja tiene su máximo **más a la izquierda** (≈ 50 frente a ≈ 100): los péptidos «solo MALDI» son **menos alifáticos**.
- **b, GRAVY** (la hidropatía media del Tema 1: **positivo = hidrofóbico**). Las curvas casi se solapan; la naranja está **un poco hacia lo hidrofílico**. La hidrofobicidad influye poco comparada con la carga.
- **c, punto isoeléctrico.** La mayoría de los péptidos trípsicos son **ácidos** (pI 4–6). La naranja tiene un **segundo máximo en pI 9–10**: los «solo MALDI» son a menudo **péptidos básicos**, con más Arg, Lys o His.
- **d, carga neta a pH 1.** A pH 1 todos los grupos básicos están protonados y ningún ácido está cargado, así que la carga es **el número de grupos básicos** (más el N-terminal). Azul y verde tienen el pico en **2**; la naranja está repartida entre **2 y 3** y llega a 4. Es lo mismo que el panel c, contado de otra forma.
- **e, carga del ion en ESI (z).** Las barras grises son **todos los péptidos**: la mayoría vuelan con **2+**. Las de colores son péptidos trípsicos con **una Arg, Lys o His de más**: casi todos vuelan con **3+**. Una **His** extra añade una carga.
- **f, número de aminoácidos básicos.** Con **1** básico (el del extremo C) gana ESI (azul ≈ 68 %); con **2** gana MALDI (naranja ≈ 43 %).
- **g, masa del péptido** (log₂: 10 ≈ 1000 Da, 11 ≈ 2000 Da). Las curvas casi coinciden en torno a 1000–1500 Da. MALDI-solo está un poco hacia lo **pequeño**, ESI-solo un poco hacia lo **grande**.
- **h, His.** En ESI los péptidos con His se identifican **un 40 % menos de lo esperado** (≈ 0,6); en MALDI, más o menos lo esperado (≈ 1). Junta esto con el panel e: la His sube la carga a 3+, y el programa de búsqueda las encuentra peor. ⚠️ Esta explicación es de los autores y no se dio en clase.

⚠️ **Errores de los apuntes de Elena:**
- Dice que se fracciona «la proteína en 13 partes». Se fracciona **el proteoma entero** (miles de proteínas) en 13 fracciones por tamaño.
- Dice que MALDI detecta mejor los péptidos de **pI bajo** y a «pH más ácido». Es al revés: MALDI-solo está enriquecido en péptidos de **pI alto (básicos)**, y el «pH 1» del panel no es una condición del experimento: es una forma de **contar cargas**.
- Dice que MALDI es mejor con el **Trp**. En la figura 2a, el Trp no tiene asterisco: las dos fuentes lo ven igual de mal. Los aromáticos que mejoran en MALDI son **Tyr y Phe**.

**Figura 4: por qué ESI ve las metioninas oxidadas y MALDI no.**

[[IMG img/emm02/t2_nadler_f4.jpg 100%]]
<p class="cap">Redibujado de la figura 4 de Nadler <i>et al.</i> 2017 con el péptido AVEYLLMGIPGDR. a: modificaciones encontradas con cada fuente; b: cociente «sin oxidar / oxidado» del mismo péptido; c: espectros MS/MS (masas de los fragmentos calculadas, alturas a ojo); d: la reacción que da la pérdida de 64 Da.</p>

La Met se **oxida** con facilidad durante la preparación (Met → Met-sulfóxido, **+16 Da**).
- **Panel a (modificaciones).** Cada pareja de barras es un tipo de modificación del péptido. La que más cambia es **oxidación (M)**: ESI la encuentra en el **≈ 13 %** de los péptidos y MALDI solo en el **≈ 3 %**. Las desamidaciones (N, Q) también salen más en ESI.
- **Panel b (el mismo péptido, oxidado y sin oxidar).** Cada punto es un péptido que se ha visto de las dos formas. En ESI el cociente es **≈ 1** (los dos se ven igual); en MALDI es **≈ 4** (la forma oxidada se ve cuatro veces peor).
- **Panel c (espectros MS/MS).** Se rompe el péptido para leer su secuencia por los fragmentos: **b** (morado) llevan el extremo N y **y** (azul) el extremo C.
  - **MALDI, Met oxidada (ion con 1 carga):** el sulfóxido de la Met se rompe antes que nada y el péptido pierde una molécula de **CH₃SOH (64 Da)**, panel d. El espectro es casi solo un pico enorme a **«precursor − 64»**, con fragmentos b e y diminutos: **no se puede leer la secuencia** y el péptido no se identifica.
  - **MALDI, sin oxidar:** sale una serie de fragmentos b e y que se puede leer.
  - **ESI (ion 2+), oxidado o no:** la energía se reparte y sale la **serie completa de fragmentos b e y** (y4, y6, y8…): se lee la secuencia y se identifica sin problema.

⚠️ Elena dice que en MALDI «el espectro del péptido oxidado es mucho más débil». No es que sea débil: está **dominado por la pérdida de 64 Da**, que no da información de secuencia. Lo de los 64 Da no se dio en clase, pero explica la gráfica.

**Si te lo preguntan:** «ESI y MALDI son **complementarias**. MALDI favorece los péptidos básicos que acaban en Arg (un solo protón, que se queda el grupo más básico). ESI favorece los que tienen varios grupos básicos (Lys) y conserva las modificaciones lábiles como la Met oxidada. Para cubrir el máximo de secuencia hay que usar las dos.»

## 3.4 Analizadores: basta con el TOF

La tabla de analizadores (T2 p. 7) dice qué propiedad del ion usa cada uno para separarlos: energía cinética (sector eléctrico), momento (sector magnético), estabilidad de la trayectoria (cuadrupolo), frecuencia de resonancia (trampa iónica, FT-ICR, Orbitrap) o **velocidad (TOF)**. Del único que conviene saber el fundamento es el **TOF** (*time of flight*, tiempo de vuelo):

Todos los iones se **aceleran con el mismo campo**, así que salen con la **misma energía cinética** (E = ½mv²). Con la misma energía, los **ligeros van más rápido** y los pesados más lento, como si empujaras igual de fuerte a una pelota de ping-pong y a una de petanca. Midiendo **cuánto tardan en llegar** al detector se sabe su **m/z**. El **reflector** de la diapositiva (T2 p. 8) es un «espejo» de iones que alarga el recorrido y corrige pequeñas diferencias de energía, y así mejora la resolución.

[[IMG img/emm02/x_tof.jpg 78% fija]]

## 3.5 Cómo leer un espectro MALDI

En un MALDI de una proteína pura no sale un solo pico. Aparecen siempre unos cuantos, y hay que saber qué es cada uno:

[[IMG img/emm02/f_maldi_spec.jpg 100%]]

- **[M+H]⁺:** el principal. Su m/z es la masa + 1 (un protón pesa ≈ 1,007 Da).
- **[M+2H]²⁺:** la misma molécula con dos protones. Sale a **(M+2)/2**, más o menos **a la mitad**.
- **[2M+H]⁺:** **dos moléculas pegadas** con un protón, al **doble**. ⚠️ Puede ser un **dímero formado en la propia ionización**, no uno real de la disolución, así que el MALDI **no sirve para demostrar que una proteína es un dímero**: para eso, SEC, SEC-MALS o AUC.
- Picos pequeños **justo a la derecha** del principal: **aductos** de matriz o de sales (Na⁺ +22, K⁺ +38).

## 3.6 ESI: la envolvente de cargas y la deconvolución

En el ESI, cada molécula puede llevar un número distinto de protones (10, 11, 12…), así que **la misma proteína sale como un «peine» de picos**: uno por cada estado de carga. A esto se le llama **envolvente de cargas** (T2 p. 18). Cuantas más cargas, menor m/z, así que **los picos de la izquierda tienen más carga**.

[[IMG img/emm02/f_esi.jpg 100%]]

**Deconvolucionar** es pasar de ese peine a **un solo pico con la masa M**. Se hace con dos picos del peine. La idea es que tienes dos ecuaciones (una por pico) y dos incógnitas (M y z):

- Un pico de m/z = **r₁** con **z₁** cargas cumple: **r₁ · z₁ = M + z₁ · m<sub>p</sub>**, donde m<sub>p</sub> ≈ 1,007 Da es la masa del protón.
- Un pico **j posiciones a su derecha** tiene **z₁ − j** cargas y m/z = **r₂**: **r₂ · (z₁ − j) = M + (z₁ − j) · m<sub>p</sub>**.

Restando una ecuación de la otra y despejando (T2 p. 18):

<div class="idea" markdown="1">
**z₁ = j · (r₂ − m<sub>p</sub>) / (r₂ − r₁)**  y después  **M = z₁ · (r₁ − m<sub>p</sub>)**

Para dos picos **vecinos**, j = 1. r₁ es el de **menor** m/z (más cargas).
</div>

**Ejemplo resuelto** con la figura de arriba. Dos picos vecinos: r₁ = 1211,79 y r₂ = 1304,94.

1. z₁ = (1304,94 − 1,007) / (1304,94 − 1211,79) = 1303,93 / 93,15 = **14,0** → el pico r₁ tiene **14 cargas** y r₂ tiene 13.
2. M = 14 × (1211,79 − 1,007) = 14 × 1210,78 = **16 951 Da** (≈ 17 kDa: es la masa de la apomioglobina de caballo).

**Truco para comprobar:** z tiene que salir un **número entero**. Si te sale 13,6, te has equivocado de pico o en las cuentas.

[[IMG img/emm02/d36.jpg 55%]]

<p class="cap">Diapositiva de la deconvolución (T2 p. 18): espectro ESI con su envolvente de cargas, el pico deconvolucionado y las fórmulas.</p>

## 3.7 Huella peptídica (basta con la idea)

Para **identificar** una proteína (por ejemplo, una banda de un gel que no sabes qué es) se usa la **huella peptídica** (T2 p. 8–9). Se **digiere** con una enzima que corta en sitios conocidos, se miden las masas de los **péptidos** por MS y se buscan en una base de datos: cada proteína da un conjunto de masas de péptidos característico, como una huella dactilar. La enzima típica es la **tripsina**, que corta **después de Lys (K) y Arg (R)**, **salvo si el siguiente residuo es Pro**. La tabla completa de la diapositiva (Arg-C, Asp-N, quimotripsina, CNBr…) no hace falta memorizarla.

⚠️ En tus apuntes pones que la tripsina corta «K R en el C-terminal» pero no pones la excepción de la **Pro**, que sí está en la tabla de la diapositiva (columna «No corta»).

[[IMG img/emm02/f_huella.jpg 100%]]

<p class="cap">Dibujo propio de la huella peptídica con una secuencia inventada: la tripsina corta después de K y R (tijeras rojas) pero no antes de Pro (✗); cada trozo da un pico en el espectro de masas, y el conjunto de masas identifica la proteína.</p>

# 4.Oligomerización y agregación

## 4.1 No es lo mismo

Las dos cosas significan «varias cadenas juntas», pero son muy distintas (T2 p. 10):

- Un **oligómero** es parte del **estado nativo**: un **número fijo** de subunidades unidas por **contactos específicos**, como la hemoglobina (tetrámero). Todas las partículas son iguales (**monodisperso**) y es funcional.
- Un **agregado** suele deberse a la **desnaturalización**: las cadenas desplegadas exponen sus zonas **hidrofóbicas**, que se pegan unas con otras sin orden, igual que en el efecto hidrofóbico del Tema 1. Salen grumos de **todos los tamaños** (**polidisperso**), sin función y, muchas veces, **irreversibles**.

[[IMG img/emm02/f_olig_agreg.jpg 100%]]

[[IMG img/emm02/r2_hb.jpg 60%]]

<p class="cap">Un oligómero de verdad: la hemoglobina (PDB 4HHB), dos cadenas α y dos β (cada una de un color), siempre 4 y siempre unidas por los mismos contactos. Cada cadena lleva su hemo (barras).</p>

¿Por qué importa en el examen? Porque **un agregado estropea casi cualquier medida**. Dispersa la luz (falsea la absorbancia, la fluorescencia y el CD) y la agregación es un proceso **irreversible**, así que en un experimento de **desnaturalización** ya no hay equilibrio entre plegada y desplegada, y **la Tm que calcules no vale**. Es exactamente lo que pasa en Diciembre 2019 (EX-2).

**Métodos** (T2 p. 10): espectro **UV-Vis**, **filtración en gel (SEC)**, **electroforesis nativa**, **dispersión de luz (DLS, MALS)** y **ultracentrifugación analítica (AUC)**. La tabla de la diapositiva dice que **SEC-MALS, AUC y SANS** son las que dan a la vez separación, número de especies, **masas** y **forma** (el SANS también la estructura).

[[IMG img/emm02/d19.jpg 55%]]

<p class="cap">Diapositiva «Oligomerización y agregación» (T2 p. 10) con la tabla de qué da cada método.</p>

## 4.2 UV-Vis: la forma más barata de ver agregados

Una proteína **solo absorbe por debajo de unos 300 nm** (el pico de 280 nm es de los Trp y Tyr). Por encima de **320 nm** la absorbancia **debería ser cero**. Si hay agregados, la luz choca con esas partículas grandes y **se desvía** (**dispersión**, *scattering*). Al detector le llega menos luz, y el aparato lo interpreta como absorbancia. Por eso, con agregados, el espectro tiene una **«línea base» que sube hacia las λ cortas**, porque la dispersión de partículas pequeñas frente a λ es **∝ 1/λ⁴** (dispersión de Rayleigh: por la misma razón el cielo es azul), y **no llega a cero a 320–400 nm**.

[[IMG img/emm02/f_uv_agreg.jpg 75%]]

La diapositiva (T2 p. 11) muestra anticuerpos monoclonales estresados por calor o por congelación: las muestras estresadas tienen la línea base levantada. En el recuadro se representa en **escala log-log**, donde la dispersión se ve como una recta. ⚠️ El detalle de la pendiente (−4 para partículas pequeñas, menos negativa si son más grandes) no lo pone la diapositiva.

[[IMG img/emm02/d21.jpg 49%]]

**En la práctica:** si ves absorbancia a 320–350 nm, **centrifuga o filtra** la muestra antes de medir y **no te fíes de la concentración** calculada con A₂₈₀, porque está inflada por la dispersión.

## 4.3 Dispersión dinámica de luz (DLS)

Es la técnica de este tema que más ha salido. Según la diapositiva (T2 p. 11), es un método de **baja resolución** que mide **radios hidrodinámicos, masa molecular** (estimada) **y polidispersión**.

### Fundamento

Ilumina la muestra con un **láser** y pon un detector de lado. Las partículas **dispersan** la luz. Además se están moviendo todo el rato al azar, golpeadas por las moléculas de agua (**movimiento browniano**), así que la luz que llega al detector **parpadea** (**fluctúa**). El truco está en **cómo de rápido parpadea**: las partículas **pequeñas** se mueven **deprisa** y la intensidad cambia rápido; las **grandes** se mueven **despacio** y la intensidad cambia lento.

[[IMG img/emm02/x_dls.jpg 78% fija]]

**Lo que registra el detector:** la intensidad frente al tiempo, para partículas pequeñas y grandes.

[[IMG img/emm02/f_dls.jpg 100%]]

La velocidad con que se mueven es el **coeficiente de difusión (D)**, y está relacionado con el radio por la **ecuación de Stokes-Einstein** (T2 p. 12):

<div class="idea" markdown="1">
**D = k<sub>B</sub>·T / (6π·η·r<sub>h</sub>)**

k<sub>B</sub>: constante de Boltzmann; T: temperatura; η: viscosidad del disolvente; **r<sub>h</sub>: radio hidrodinámico**, el radio de una esfera que difundiría igual que tu partícula, contando su capa de agua.

**Cuanto más grande, menor D (difunde más despacio).** El DLS mide D y de ahí saca r<sub>h</sub>.
</div>

### La función de autocorrelación

¿Cómo se mide «lo rápido que parpadea»? Se compara la señal con **ella misma un tiempo τ después**. Si τ es muy corto, la partícula casi no se ha movido y la señal es casi igual: **correlación alta**. Si τ es largo, ya se ha movido y no se parece en nada: **correlación cero**. La curva de la correlación frente a τ (**función de autocorrelación**) cae antes para partículas pequeñas y más tarde para las grandes. **Del tiempo al que cae sale D, y de D sale r<sub>h</sub>.**

[[IMG img/emm02/f_dls_corr.jpg 80%]]

Lo que hay que mirar en la curva (T2 p. 12):

- **Línea base:** al final tiene que quedar **plana en cero**. Si no, algo va mal.
- **Amplitud** (el valor al principio, o **intercepto**): entre 0 y 1. Se acepta de **0,2 a 0,9**; lo normal es **0,4–0,8**. Muy baja = poca señal (muestra muy diluida, fluorescencia); más de 1 = fluctuaciones del número de partículas (algo grande entra y sale del haz).

[[IMG img/emm02/d24.jpg 49%]] [[IMG img/emm02/d26.jpg 49%]]

<p class="cap">Izquierda: tipos de función de autocorrelación (T2 p. 12). Derecha: artefactos comunes (T2 p. 13).</p>

### Artefactos (T2 p. 13)

[[IMG img/emm02/f_dls_artef.jpg 100%]]

- **Polvo:** línea base irregular o ausente, mal ajuste, PDI alto. → Filtra la muestra y limpia la cubeta.
- **Burbujas:** malos ajustes, intensidades muy altas o muy bajas, PDI alto. → Desgasifica y no agites.
- **Agregación y sedimentación:** intensidades elevadas, **caída gradual con un «hombro» alargado** y **la línea base no se estabiliza**. Es lo que se ve en el ejemplo de **SET/TAF-1β A205C** (T2 p. 15), donde el profesor apunta a mano «burbuja».

[[IMG img/emm02/d29.jpg 55%]]

<p class="cap">Ejemplo del profesor (T2 p. 15): SET/TAF-1β WT, con curvas limpias y superpuestas, frente al mutante A205C, con una curva con hombro anotada como «burbuja».</p>

### ¡Ojo con las representaciones! Número, volumen e intensidad

Este es el punto en el que más se equivoca la gente. La luz que dispersa una partícula pequeña crece **muchísimo** con su tamaño: la **intensidad dispersada es ∝ d⁶** (con el doble de diámetro dispersa 64 veces más). El volumen es ∝ d³. Así que la misma muestra se ve totalmente distinta según cómo la representes (T2 p. 13):

[[IMG img/emm02/f_dls_nvi.jpg 100%]]

Si tienes **el mismo número** de partículas de **5 nm** y de **50 nm** (diámetro 10 veces mayor):

- en **número**, los dos picos son iguales (1 : 1);
- en **volumen**, el de 50 nm es **1000 veces** mayor (10³);
- en **intensidad**, que es lo que mide de verdad el aparato, el de 50 nm es **un millón de veces** mayor (10⁶) y el pequeño **ni se ve**.

**Consecuencia para interpretar gráficas:** en una distribución **por intensidad**, un pico grande de agregados **no significa que haya muchos**: basta una cantidad minúscula para dominar la señal. Y al revés: si en intensidad casi todo es el pico pequeño, la muestra está **muy limpia**. Para decir **cuánta** proteína está agregada, mira la distribución en **volumen** o en **número**.

[[IMG img/emm02/d25.jpg 49%]] [[IMG img/emm02/d27.jpg 49%]]

<p class="cap">Izquierda: la diapositiva «OJO con las representaciones» (T2 p. 13). Derecha: modelos de ajuste (T2 p. 14).</p>

### Dos formas de ajustar: cumulantes o distribución

- **Radio cumulante** (*cumulant*): ajusta **un solo tamaño medio**, con una distribución **gaussiana** alrededor. Es para muestras **monodispersas** y da el **tamaño promedio** de las partículas y el **PDI**.
- **Distribución de tamaños:** no supone ninguna forma y puede dar **varias poblaciones** (por ejemplo, monómero + agregados) con su **proporción**. Es para muestras **polidispersas**.

[[IMG img/emm02/f_cumulantes.jpg 92%]]

<p class="cap">Dibujo propio. Izquierda: el ajuste por cumulantes da un solo pico (un tamaño medio y el PDI). Derecha: el análisis de distribución puede separar el monómero de los agregados.</p>

### Índice de polidispersión (PDI)

El PDI dice **cómo de distintos entre sí** son los tamaños de la muestra: **cuanto más bajo, más homogénea** (T2 p. 14).

[[IMG img/emm02/f_pdi.jpg 100%]]

Con un **PDI alto** hay que sospechar (T2 p. 14) que la proteína está **desplegándose** (desplegada es más heterogénea: en el ejemplo, nativa PDI = 0,17 y desplegada PDI = 0,29), que hay **agregados**, que conviven **varias especies** (monómero y dímero, por ejemplo) o que hay **contaminantes**.

<div class="warn" markdown="1">
⚠️ **Posible error en la diapositiva (T2 p. 14):** define el PDI como **M̄w / M̄n** (masa media ponderada / masa media numérica). Ese cociente es la **dispersidad de los polímeros** y siempre vale **≥ 1** (1 = todas iguales). Pero la escala de colores de la misma diapositiva va de < 0,1 a > 1, que es la del **PDI del DLS**, un número de **0 a 1** que sale del **ajuste por cumulantes** (PDI = (σ/media)², anchura relativa de la distribución). En el examen usa la **escala de 0 a 1** y di que **más bajo = más monodispersa**.

⚠️ **Errores en tus apuntes (TEMA_2_Javier.pdf):**

- Pones «cuando PDI > 3». Es **> 0,3**: a partir de ahí la muestra se considera polidispersa.
- Pones que el PDI es «cuanto más cercano a 1, más dispersa». Con la escala del DLS es correcto, pero no cuadra con la fórmula M̄w/M̄n que copias justo al lado (en esa, 1 = homogénea). Quédate con la escala de 0 a 1.
- Pones «ESI-S»: es **ESI-MS**.
</div>

## 4.4 SEC-MALS: la masa absoluta

El **MALS** (*Multi-Angle Light Scattering*, dispersión de luz **estática** multiángulo) mide **cuánta luz** se dispersa (no cómo parpadea, que es lo del DLS) **a varios ángulos** (T2 p. 19). Para partículas del tamaño de una proteína, **la intensidad dispersada es proporcional a la masa molar × la concentración**. Si además sabes la concentración (con un detector de **índice de refracción** o de UV), sacas la **masa molar absoluta**, **sin patrones y sin suponer ninguna forma**.

[[IMG img/emm02/f_mals.jpg 92%]]

<p class="cap">Dibujo propio del montaje. La muestra sale de la columna y pasa por tres detectores seguidos: el UV (o el de índice de refracción, RI) dice cuánta proteína hay en cada gota (c), y el MALS dice cuánta luz dispersa. Dividiendo una cosa entre la otra sale la masa de lo que está pasando en ese momento.</p>

Si se pone el MALS **a la salida de una SEC (SEC-MALS)**: la SEC **separa** las especies y el MALS **da la masa de cada pico**. Se representa la masa molar calculada en cada punto del pico:

[[IMG img/emm02/f_secmals.jpg 85%]]

- Una **línea plana** sobre un pico → todas las moléculas de ese pico pesan lo mismo (**homogéneo**).
- Una línea **inclinada** → mezcla de especies que no se han separado bien (por ejemplo, monómero y dímero en equilibrio rápido).

**El ejemplo del profesor** (Folta-Stogniew y Williams 1999, T2 p. 19) es la **enolasa de levadura**, que pesa unos 47 kDa por subunidad (⚠️ este dato no está en la diapositiva). **Con Mg²⁺** la masa promedio es **91,8 kDa** → es un **dímero**. **Con EDTA** (que secuestra el Mg²⁺) baja a **82,6 kDa** → parte de los dímeros **se disocian**: es una mezcla de dímero y monómero, y la masa promedio queda entre las dos. Conclusión: **el Mg²⁺ estabiliza el dímero**.

[[IMG img/emm02/d37.jpg 55%]]

<p class="cap">SEC-MALS de la enolasa con Mg²⁺ y con EDTA (T2 p. 19).</p>

**Por qué es tan útil en el examen:** es la respuesta a casi todos los «¿qué experimento harías para confirmar el estado de oligomerización?». La SEC sola depende de la forma; el SEC-MALS no.

## 4.5 Ultracentrifugación analítica (AUC): solo la idea

Se centrifuga la muestra a velocidades enormes (50 000 rpm) y se sigue con un sistema óptico **cómo se va al fondo** (T2 p. 15–16).

[[IMG img/emm02/x_auc.jpg 78% fija]]

Se puede usar de dos modos:

- **Velocidad de sedimentación:** se mide **lo rápido que avanza el «frente»** de proteína hacia el fondo. Da el **coeficiente de sedimentación (s)**, que depende de la **masa y de la forma**. Sirve para ver **cuántas especies** hay (monómero, dímero, agregados) y en qué proporción.
- **Equilibrio de sedimentación:** a velocidad más baja, la sedimentación y la **difusión** se compensan y se llega a un **gradiente estable**. Depende **solo de la masa** (de la «masa de flotación»), no de la forma → da la **masa absoluta**.

[[IMG img/emm02/f_auc.jpg 70%]]

[[IMG img/emm02/d31.jpg 49%]]

<p class="cap">Velocidad de sedimentación frente a equilibrio de sedimentación (T2 p. 16).</p>

### Cómo se leen las gráficas de Howlett (figuras 5–7 del Tema 2 de los apuntes de Elena)

Son de la revisión de Howlett, Minton y Rivas (2006), la que cita la diapositiva T2 p. 16. Antes de mirarlas, la idea clave: en la ultracentrífuga **siempre** compiten dos cosas. La **fuerza centrífuga** empuja la proteína hacia el **fondo** (radio grande), y la **difusión** la reparte para que la concentración sea **igual en todo el tubo**.

[[IMG img/emm02/t2_auc.jpg 100%]]
<p class="cap">Redibujo cualitativo de Howlett <i>et al.</i> 2006 (figs. 1, 2b y 3d). En (b), las curvas están calculadas con la ecuación del equilibrio para 30, 65 y 130 kDa a 8000 rpm.</p>

**(a) Velocidad de sedimentación (figura 5a de Elena).** Se centrifuga **muy rápido** (50 000 rpm) y se hace una «foto» de la concentración a lo largo de la celda cada pocos minutos. Cada curva es una foto:
- A la izquierda hay **solvente sin proteína**: la proteína ya se ha ido de ahí.
- En medio está la **frontera**, que avanza hacia el fondo con el tiempo. Su **velocidad** da el **coeficiente de sedimentación s** (en Svedberg, S).
- A la derecha está la **meseta**, que va bajando poco a poco porque la celda es un sector que se ensancha (dilución radial).
- Al fondo, la proteína se amontona (el pico de la derecha).

**s depende de la masa y de la forma**: una proteína alargada roza más con el agua y va más despacio. Hay **transporte neto** de proteína: es un método **hidrodinámico**.

**(b) Equilibrio de sedimentación (figura 5b de Elena).** Se centrifuga **despacio** (8000 rpm) durante horas, hasta que la sedimentación y la difusión **se compensan**. Entonces la curva **ya no cambia** (no hay transporte neto): es un método **termodinámico**. Lo que queda es un **gradiente exponencial**, con menos proteína arriba y más abajo, y **su pendiente solo depende de la masa** (la masa «flotante», corregida por el empuje del agua), **no de la forma**. Cuanto **más pesa**, más empinada es la curva. Fíjate en que todas las curvas **se cruzan en c₀**: la proteína no se crea ni se destruye, solo se redistribuye.

⚠️ Elena dice que es «un gradiente suave». Lo es en este ejemplo (65 kDa a 8000 rpm), pero una proteína más grande da un gradiente más empinado. Lo importante es que **la pendiente da la masa**.

**(c) Distribución c(s) (figura 6 de Elena).** Se le pasa a un programa la serie de fotos de (a) y devuelve **cuánta proteína hay con cada valor de s**: es como un «cromatograma» sin columna. Para un monómero que forma dímero hay dos casos:
- **Irreversible o lento** (negro): **dos picos finos y separados**, uno del monómero y otro del dímero. Son dos especies que no se convierten una en otra durante el experimento.
- **Reversible y rápido** (rojo): **un pico ancho en medio**, que se mueve con la concentración. Cada molécula pasa de monómero a dímero muchas veces mientras sedimenta, así que el aparato ve un **promedio**. Se llama **frontera de reacción**.

Es la misma idea que el SEC-MALS del P3: un equilibrio rápido da valores medios que dependen de la concentración. En los paneles c–d de su figura 6 hay un ejemplo con dos especies de **2 S y 10 S** que se ven por separado según la longitud de onda o el sistema óptico.

**(d) Unión de un ligando por equilibrio (figura 7 de Elena).** A\* es una proteína **marcada** (se ve solo ella, con un fluoróforo o a una longitud de onda que solo absorbe ella), y B es su ligando, que no se ve. Se hacen equilibrios de sedimentación con **cada vez más B**. Cuanto más B, más A\* va unida como A\*B y **más pesa en promedio**: la curva de A\* se hace más empinada (paneles a–c de su figura) y la **masa media** pasa de M(A\*) a M(A\*B) siguiendo una **sigmoide**. El punto medio está en **[B] ≈ K<sub>D</sub>** (con B en exceso). Ajustándola se saca la **constante de asociación** (K<sub>A</sub> = 1/K<sub>D</sub>) y, por la masa final, la **estequiometría**.

**Si te lo preguntan:** «La velocidad de sedimentación da s, que depende de la masa y de la forma, y sirve para contar especies (monómero, dímero, agregados). El equilibrio de sedimentación da la masa absoluta sin suponer forma. Como trabaja en disolución, sin columna ni matriz, permite estudiar equilibrios reversibles y sacar K<sub>D</sub>.»

# 5.Chuleta: qué técnica responde a cada pregunta

| Pregunta | Técnica | Qué te da | Ojo |
|---|---|---|---|
| ¿Está pura? | **SDS-PAGE** | bandas = cadenas distintas | baja resolución (± kDa) |
| ¿Cuánto pesa una cadena? | **SDS-PAGE** (aprox.) / **MS** (exacta) | masa de la cadena | |
| ¿Cuánto pesa el complejo nativo? | **SEC** (aparente) | masa aparente por calibrado | depende de la **forma** |
| ¿Cuántas subunidades? | **SEC ÷ SDS**; mejor **SEC-MALS** o **AUC** | n | |
| ¿Es mi proteína / mi mutante? ¿Tiene PTM? | **MS** (ESI o MALDI) | masa ± 1 Da; Δ de masa | |
| ¿El ligando se une covalentemente? | **MS** | aducto: M + M<sub>ligando</sub> | |
| ¿Qué proteína es esta banda? | **huella peptídica** (digestión + MS) | identidad | |
| ¿Hay agregados? | **UV-Vis** (A₃₂₀–₄₀₀ ≠ 0), **DLS**, pico en V₀ de la SEC | presencia de partículas grandes | en DLS-intensidad dominan las grandes |
| ¿Es homogénea? | **DLS** (PDI) | PDI < 0,1 mono; > 0,3 poli | |
| ¿Masa absoluta de cada especie? | **SEC-MALS**, **AUC** (equilibrio) | M sin suponer forma | |

# 6.Ejercicios de examen resueltos

Aquí solo están las preguntas de examen que **se pueden contestar con este tema**, **tal cual salen** (enunciado copiado y gráficas redibujadas en digital) y resueltas. Los apartados de otras técnicas (ITC, SPR, RMN, dinámica…) van en su tema. Del Tema 2 casi nunca cae una pregunta entera: suele aparecer como **un apartado** o como dato de apoyo (SEC frente a SDS-PAGE, DLS, MS) dentro de preguntas de otras técnicas.

##### EX-1 · Diciembre 2019, pregunta 2 completa · Dominio N-terminal α/β de una proteína de membrana · 3 puntos

<div class="enun" markdown="1">
**2.** Un grupo de científicos holandeses quiere estudiar la **oligomerización** de proteína de **40 kDa** que contiene un dominio N-terminal α/β seguido de **dos hélices de transmembrana separadas por 17 residuos** y, finalmente, un segmento C-terminal intrínsecamente desordenado que, según algunos autores, interacciona con el dominio C-terminal. Atendiendo a análisis previos de mutagénesis dirigida, en los que las mutaciones que afectan a la oligomerización se encuentran en el dominio N-terminal, deciden hacer una construcción del mismo eliminando por deleción génica el resto del gen.

Hacen entonces un análisis de estabilidad mediante midiendo la fluorescencia de la proteína a 345 nm, con el resultado que se muestra a la derecha e incluyendo el valor de T<sub>m</sub> que obtienen con la siguiente fórmula para la constante del equilibrio del plegamiento:

**K = (Y<sub>F</sub> − Y) / (Y − Y<sub>UF</sub>)**

Donde Y<sub>F</sub> es la fluorescencia de la forma plegada cuyo valor asumen el extrapolado a 280 K e Y<sub>UF</sub> sería la correspondiente a la forma desplegada, asignándosele un valor extrapolado a 380 K.
</div>

[[IMG img/emm02/ex_dic19_fluo.jpg 62%]]
<p class="cap">Fluorescencia a 345 nm frente a la temperatura, redibujada del examen (valores aproximados).</p>

<div class="enun" markdown="1">
Hacen entonces un análisis mediante calorimetría diferencial de barrido (**DSC**), con el resultado de la derecha.
</div>

[[IMG img/emm02/ex_dic19_dsc.jpg 62%]]
<p class="cap">DSC redibujada del examen (valores aproximados).</p>

<div class="enun" markdown="1">
Cuando miden la disolución de la proteína por dispersión dinámica de luz (**DLS**) tras los experimentos anteriores, el diámetro promedio de las partículas es superior a **1 µm**.

Explique, de forma breve y razonada, a qué se debe la aparente discrepancia de los resultados obtenidos mediante las dos técnicas, indicando si alguno(s) de los distintos valores de T<sub>m</sub> sería correcto.

*(Puntuación máxima: 3,0 puntos)*
</div>

⚠️ El enunciado dice que el segmento C-terminal «interacciona con el dominio C-terminal»; por el contexto debería ser el **N-terminal**.

**Por qué va en este tema:** la clave para contestarla es el **DLS** y la **agregación**, que son de este tema. La fluorescencia y la DSC las veremos a fondo en los Temas 3 y 9, pero aquí solo hace falta saber que una Tm necesita un despliegue reversible.

**Cómo se razona, paso a paso:**

1. **Empieza por el dato más fuerte, el DLS.** Una proteína de 40 kDa (y aquí solo su dominio N-terminal, más pequeño todavía) tiene un diámetro de **unos pocos nm**. Partículas de **más de 1 µm** son **cientos de veces** más grandes: son **agregados**. Y como el DLS se midió **después** de calentar, la proteína **ha agregado durante los experimentos**.
2. **¿Por qué agrega?** La construcción es un dominio **aislado** de una proteína de membrana: le han quitado las hélices transmembrana y el segmento C-terminal que interacciona con él. Es probable que deje **zonas hidrofóbicas expuestas** que en la proteína completa estaban tapadas. Al calentar, se despliega, expone más zonas hidrofóbicas y **se pega con otras cadenas** (efecto hidrofóbico).
3. **Mira la fluorescencia (figura A).** No hay una **sigmoide** (dos mesetas unidas por una transición), que es lo que da un despliegue cooperativo de dos estados. La intensidad **baja de forma casi lineal** con ondulaciones. Una bajada así se explica por el **apagamiento térmico** normal de la fluorescencia y por la **pérdida de proteína** de la disolución al agregar y precipitar (menos moléculas en el haz).
4. **¿De dónde sale entonces la Tm = 347,1 K?** De la fórmula de **dos estados**, con unas Y<sub>F</sub> e Y<sub>UF</sub> **extrapoladas** de una recta (194,91 a 280 K y 43,84 a 380 K). Con esa fórmula, la «Tm» es simplemente el punto donde la curva pasa por la mitad, **(194,91 + 43,84)/2 ≈ 119**, y en la gráfica eso ocurre hacia **320 K** (donde apunta la flecha). Es un número **sin significado físico**: sale de dividir una recta por la mitad. ⚠️ **Posible error en el enunciado:** la flecha marca unos **320 K**, pero la etiqueta dice **347,1 K**. Puede que sea a propósito, para ver si lo detectas. En cualquier caso, ese valor no vale.
5. **Mira la DSC.** Salen **varias** «transiciones» (Tm1 ≈ 282 K, Tm2 ≈ 323 K, Tm3 ≈ 338 K), pequeñas, una de ellas **hacia abajo** (un proceso que **desprende calor**, que es típico de la agregación y no del despliegue, que absorbe calor), y una capacidad calorífica que **cae** sin parar a alta temperatura. Una proteína que se despliega en dos estados daría **un solo pico endotérmico** con líneas base razonables antes y después.
6. **Conclusión sobre la Tm.** La Tm de equilibrio solo tiene sentido si el despliegue es **reversible** (plegada ⇌ desplegada). La agregación lo hace **irreversible**: hay una tercera especie (el agregado) que va «robando» proteína del equilibrio. Por eso las Tm de las dos técnicas **no coinciden** y **ninguna** es una Tm termodinámica válida; como mucho son **temperaturas aparentes** a las que pasa algo (como el inicio de la agregación).

> **Respuesta de 10:** El DLS posterior a los experimentos muestra partículas de **más de 1 µm**, mucho mayores que una proteína de 40 kDa (unos pocos nm): la proteína **ha agregado** al calentarla. Es esperable, porque el dominio N-terminal aislado ha perdido las hélices transmembrana y el segmento C-terminal que interaccionaba con él, y probablemente expone **superficies hidrofóbicas** que, al desplegarse, favorecen la asociación inespecífica entre cadenas. Por eso la fluorescencia a 345 nm **no muestra una transición sigmoide** sino un descenso casi lineal, que se explica por el **apagamiento térmico** y por la **pérdida de proteína soluble** al agregar. La Tm = 347,1 K resulta de aplicar el modelo de **dos estados** con líneas base **extrapoladas** a una curva sin transición, así que no tiene significado (además, el punto medio de la curva está hacia 320 K, no en 347 K). La DSC tampoco muestra un pico endotérmico único, sino varias señales pequeñas (alguna **exotérmica**, típica de la agregación) y una línea base que cae a alta temperatura. Las dos técnicas discrepan porque **el proceso es irreversible**: no hay equilibrio entre la forma plegada y la desplegada, condición necesaria para definir la Tm y para usar K = (Y<sub>F</sub> − Y)/(Y − Y<sub>UF</sub>). **Ningún valor de Tm es correcto** como parámetro termodinámico; como mucho son temperaturas **aparentes**. Habría que repetir el estudio en condiciones que eviten la agregación (menor concentración, aditivos, detergente o la proteína completa en nanodiscos) y comprobar la **reversibilidad** (enfriar y volver a medir) y la ausencia de agregados por **DLS** antes y después.

⚠️ **Error en la respuesta de los compañeros** (Comp. p. 8): dicen que «los Tm correctos se corresponden con los del DSC, pues muestra cada cambio sin que el oligómero interfiera». No es así: la DSC **también** está afectada por la agregación (las señales exotérmicas y la línea base que cae lo demuestran) y una DSC irreversible **no da Tm termodinámicas**. Además llaman «oligómeros» a lo que son **agregados**.

##### EX-2 · SLR1 y OsGID1/GA (grupo de Katoh) · ejercicio 13 de VIOQUE_3, apartados i y ii

<div class="enun" markdown="1">
Durante la última década se ha avanzado en el conocimiento de las rutas de señalización mediadas por giberelina (GA), en las que están implicado su receptor (**OsGD1**), la proteína DELLA (**SLR1**, inhibidor de OsGD1:GA) y la proteína tipo F-box **GID2**. El equipo de Katoh ha estudiado mediante cromatografía de exclusión molecular (SEC) diversos complejos OsGD1/GA/SLR1 utilizando **diversas construcciones** de las proteínas fusionadas a etiquetas de tiorredoxina (Trx), entre ellas diversas **especies de SLR1 truncadas**.

**i.** Explique muy brevemente el fundamento de la técnica e interprete las gráficas. **(1 puntos)**

**ii.** ¿Qué experimento bioquímico usaría de control para este experimento? **(0.5 puntos)**
</div>

[[IMG img/emm02/ex_slr1_sec.jpg 80%]]
<p class="cap">Cromatogramas de SEC redibujados del examen (volúmenes aproximados). Arriba, las flechas de los patrones.</p>

Los apartados **iii y iv** son de **ITC** y no se pueden hacer con este tema: van resueltos en el **Tema 10**.

###### Apartados i y ii: la SEC

**Cómo leer la figura:** cada fila es un cromatograma (absorbancia frente al **volumen de elución**, de 10 a 20 mL). Arriba están las flechas de los **patrones** (134, 67, 43 y 25 kDa): cuanto más a la izquierda, más grande. Las filas van por parejas: cada construcción de SLR1 **sola** y, debajo, **mezclada con Trx-GID1 y GA**. La primera fila es **Trx-GID1 sola**.

**Cómo se razona:**

1. **¿Qué buscas?** Si dos proteínas se unen, el complejo es **más grande** que cada una, así que **sale antes** (pico desplazado a **menor Ve**). Si no se unen, la mezcla da los dos picos de siempre, en su sitio.
2. **Compara cada pareja**, fijándote en dónde sale el pico de **GID1** (≈ 13,6 mL en la primera fila) y el de cada SLR1 sola:
   - **M1-H327** (sola ≈ 11,7 mL): en la mezcla el pico principal sale a ≈ 11,6 mL y **el de GID1 casi desaparece** → GID1 está **dentro del complejo**: **se une**.
   - **M1-A172** (sola ≈ 12,9 mL): en la mezcla el pico se adelanta a ≈ 12,5 mL → **se une**.
   - **M1-E104** (sola ≈ 14,2 mL): en la mezcla el pico sigue en ≈ 14,2 mL, **sin desplazarse**, y GID1 sigue libre → **no se une**.
   - **M28-A112** (sola ≈ 14,8 mL): en la mezcla sale un pico a ≈ 13,5 mL, **antes** que las dos proteínas solas → **se une**.
3. **¿Qué región hace falta?** M28-A112 se une y le faltan los 27 primeros residuos: **el extremo 1–27 no hace falta**. M1-E104 **no** se une y solo le faltan, respecto a A112, los residuos **105–112**: **esa zona es imprescindible**. Así, **la región mínima de unión a GID1 está entre los residuos 28 y 112**, en el extremo N-terminal de SLR1 (donde están los motivos **DELLA y TVHYNP**; ⚠️ lo de los motivos no está en el enunciado, es del paper de Sato *et al.*, grupo de Katoh). Por eso los autores eligen **M28-A112** para la ITC del apartado iii.
4. **Un detalle fino que da nota:** la región N-terminal de las DELLA es **intrínsecamente desordenada**. Una IDP tiene un radio hidrodinámico **mayor** que una globular de la misma masa, así que **sale antes de lo que le tocaría** y la SEC **sobrestima su masa**. Por eso aquí la SEC sirve para ver **si** hay complejo (comparando los Ve), pero no para calcular su masa ni su estequiometría con el calibrado.

> **Respuesta de 10 (i):** La SEC separa las moléculas en estado **nativo** según su **radio hidrodinámico**: las grandes no penetran en los poros de la resina y eluyen a **menor volumen**. Si dos proteínas forman un complejo estable, este eluye **antes** que cada componente por separado y el pico de la proteína libre disminuye. Con **M1-H327, M1-A172 y M28-A112**, la mezcla con Trx-GID1 + GA da un pico a **menor volumen de elución** que las proteínas aisladas (o desaparece el pico de GID1 libre): se forma el complejo **GID1/GA/SLR1**. Con **M1-E104** el pico no se desplaza y GID1 sigue libre: **no hay unión**. Por tanto, el extremo 1–27 es prescindible y los residuos **105–112 son necesarios**: la región **28–112** del N-terminal de SLR1 es la que basta para unirse a GID1:GA (por eso se usa después en la ITC). Como esa región es probablemente **desordenada**, su Ve no refleja bien su masa (la SEC la sobrestimaría), así que aquí la técnica se usa de forma **cualitativa** (se une / no se une), no para calcular masas.

> **Respuesta de 10 (ii):** Controles necesarios:
>
> - Pasar **Trx sola** mezclada con GID1/GA, para descartar que el desplazamiento se deba a la **etiqueta** y no a SLR1. Todas las proteínas llevan Trx, así que es el control clave.
> - Repetir las mezclas **sin GA**: si la unión depende de la giberelina, no debe formarse el complejo.
> - Analizar las **fracciones** del pico desplazado por **SDS-PAGE**, para comprobar que contienen **las dos proteínas** (las bandas de Trx-GID1 y Trx-SLR1 tienen masas distintas).

⚠️ **Sobre la respuesta de los compañeros** (VIOQUE_3 p. 14):

- En **i** dicen que el volumen de elución es el mismo en todos los casos «excepto en el de M28-A112». No es así: también se desplazan (o desaparece el pico de GID1 libre) con **M1-H327 y M1-A172**; la que **no** se une es **M1-E104**. Y ese resultado es justo el que da información: dice que los residuos 105–112 son necesarios.
- Dicen que la Trx «no afecta en nada en la elución». Afecta, porque **suma masa y tamaño**; lo que hay que demostrar con un control es que **no se une** a GID1.
- En **ii** proponen un **Western blot** «para comprobar que cada eluyente corresponde a los tamaños correctos». Es un control flojo: si usas un anticuerpo anti-Trx, **reconoce las dos proteínas** (las dos llevan Trx) y no te dice que se unan entre ellas. Los controles importantes son **Trx sola** y **sin GA**.

<div class="newpage"></div>

# 7.Ejercicios propuestos: gráficas de papers reales

Todos estos ejercicios salen de **figuras de papers publicados**, como hace el profesor en el examen: una gráfica real, varias preguntas de fundamento y de interpretación, y la consistencia entre técnicas. Las gráficas están **redibujadas en digital** con los números que dan los propios papers (texto, tablas o pies de figura). Lo que el paper no da con números (la forma exacta de los picos, los volúmenes de elución) está dibujado de forma aproximada y se avisa en el pie. Dos de los papers (P1 y P3) son del **grupo del propio profesor** en Sevilla, y en el P3 él es coautor.

##### P1 · Citocromo c acetil-mimético: MALDI-TOF y digestión con tripsina

<div class="enun" markdown="1">
**Márquez, I. *et al.* (2021) «Structural and functional insights into lysine acetylation of cytochrome c using mimetic point mutants». *FEBS Open Bio* 11, 3304. DOI 10.1002/2211-5463.13284.**

En las células, el citocromo c (Cc) humano se acetila en dos lisinas, **Lys8** y **Lys53**. Para imitar la acetilación, los autores cambian cada lisina por **glutamina** (K8Q, K53Q). Como control, cambian también cada lisina por **alanina** (K8A, K53A). Antes de estudiar las proteínas comprueban que son las correctas con SDS-PAGE (todas dan una banda por debajo de 15 kDa) y con MALDI-TOF (figura). Según el pie, la masa del WT, de K8Q y de K53Q es **12 235 Da**, y la de K8A y K53A es **12 179 Da**. «El pico más cercano a 12 500 m/z corresponde a la formación de un aducto de base de Schiff».
</div>

[[IMG img/emm02/pa_maldi_cc.jpg 80%]]
<p class="cap">Redibujado de Márquez <i>et al.</i> 2021, Fig. 3A, con las masas de su pie de figura (anchura y altura de los picos, aproximadas).</p>

[[IMG img/emm02/pa_tripsina.jpg 88%]]
<p class="cap">Dónde corta la tripsina en los residuos 1–13 del Cc según el residuo 8 (esquema hecho a partir de las masas de la Fig. S1B del paper).</p>

<div class="enun" markdown="1">
1. Explica el fundamento de la técnica. ¿Por qué cada proteína da **un pico principal** y no una envolvente de picos?
2. Calcula cuánto debería cambiar la masa en **K→Q** y en **K→A**, y comprueba si cuadra con lo medido. (Masas de residuo: Lys 128,17; Gln 128,13; Ala 71,08 Da.)
3. ¿Por qué ni la SDS-PAGE ni el MALDI sirven para demostrar que K8Q y K53Q son los mutantes correctos?
4. Para demostrarlo, cortan la banda del gel, la digieren con **tripsina** y miden los péptidos (segundo esquema, arriba). El paper da estas masas: **AIFIMK = 722 Da**, **QIFIMK = 779 Da**, **KTGQAPGYSYTAANANK = 1741 Da** y **KTGQAPGYSYTAANQNK = 1799 Da**. Explica por qué la tripsina sí distingue K, Q y A, y qué péptido esperas en cada proteína.
5. ¿Qué es el pico a ≈ 12 500? ¿Podría ser un dímero o un contaminante?
6. La concentración la miden por UV-Vis con **ε<sub>550</sub> = 28,92 mM⁻¹ cm⁻¹** (Cc reducido). Si una muestra reducida da **A<sub>550</sub> = 0,578** en una cubeta de 1 cm, ¿qué concentración tiene?
</div>

##### P2 · BPTI: ESI-MS para contar puentes disulfuro

<div class="enun" markdown="1">
**Irvine, A. G. *et al.* (2014) «Protein disulfide-isomerase interacts with a substrate protein at all stages along its folding pathway». *PLoS ONE* 9, e82511. DOI 10.1371/journal.pone.0082511.** (Lo tienes en `macromoleculas/papers/`.)

El BPTI es una proteína pequeña con **6 cisteínas** que forman **3 puentes disulfuro** en el estado nativo. Los autores usan también un doble mutante **C38S/C55S**, que solo puede formar 2 puentes. Miden por **ESI-MS** cada proteína en cuatro estados: **reducida** (todas las Cys con –SH libre), **reducida + iodoacetamida (IAM)** en urea 8 M, **replegada** (después de dejarla oxidarse y plegarse) y **replegada + IAM**. La IAM se une a cada –SH libre y le añade un grupo carboxamidometilo. Masas deconvolucionadas (Tabla 1 del paper):
</div>

| | **BPTI silvestre** | **C38S/C55S** |
|---|---|---|
| Reducida | 6649,3 | 6616,4 |
| Reducida + IAM | 6991,5 | 6844,9 |
| Replegada | 6643,0 | 6613,1 |
| Replegada + IAM | 6641,9 | 6611,8 |

[[IMG img/emm02/pa_bpti_esi.jpg 92%]]
<p class="cap">Espectros deconvolucionados dibujados a partir de la Tabla 1 de Irvine <i>et al.</i> 2014 (el paper solo enseña los espectros de las formas replegadas, en la Fig. S1).</p>

<div class="enun" markdown="1">
1. ¿Por qué se habla de masa «**deconvolucionada**»? ¿Qué se ve en el espectro ESI antes de deconvolucionar?
2. ¿Cuántos puentes disulfuro tiene cada proteína replegada? Justifícalo con las masas.
3. ¿Cuántas Cys libres tenía cada proteína reducida? Justifícalo con lo que añade la IAM.
4. ¿Qué demuestra que la masa de la forma replegada **no cambie** al tratarla con IAM en urea 8 M? ¿Para qué sirve la urea?
5. Comprueba que la diferencia de masa entre el silvestre reducido y el mutante reducido corresponde a dos cambios Cys→Ser.
</div>

##### P3 · CNNM4: SEC-MALS de un dímero que depende de la concentración

<div class="enun" markdown="1">
**Giménez-Mascarell, P. *et al.* (2019) «Structural insights into the intracellular region of the human magnesium transport mediator CNNM4». *Int. J. Mol. Sci.* 20, 6279. DOI 10.3390/ijms20246279.** (Coautores: A. Díaz-Quintana e I. Díaz-Moreno.)

Se analizan por **SEC-MALS** (columna Superdex 200) dos construcciones de la región intracelular de CNNM4. Una es el **dominio cNMP** solo, con 20 936,78 Da de masa de monómero. La otra, **BAT-cNMP-Ctail**, lleva además el módulo de Bateman y tiene 47 861,17 Da de monómero. Cada una se mide a **1 y a 10 mg/mL**, en la forma silvestre y en el mutante **F631A**. La Phe631 está en la interfaz del dímero de cNMP. Masas medidas por MALS (pie de la Fig. 4B):
</div>

| Construcción | 1 mg/mL | 10 mg/mL |
|---|---|---|
| cNMP silvestre | 24 740 ± 60 Da | 33 920 ± 50 Da |
| cNMP F631A | 21 730 ± 50 Da | 26 440 ± 50 Da |
| BAT-cNMP-Ctail silvestre | 51 120 ± 60 Da | 63 610 ± 100 Da |
| BAT-cNMP-Ctail F631A | 49 230 ± 80 Da | 60 920 ± 90 Da |

[[IMG img/emm02/pa_secmals.jpg 96%]]
<p class="cap">Redibujado de Giménez-Mascarell <i>et al.</i> 2019, Fig. 4B, con las masas del pie de figura. ⚠️ Los volúmenes de elución y la forma de los picos son aproximados (el paper no da los números).</p>

<div class="enun" markdown="1">
1. Fundamento del SEC-MALS. ¿Por qué se dice que da una masa **absoluta** y la SEC sola no?
2. Interpreta las masas del dominio cNMP silvestre. ¿Es monómero, dímero o una mezcla? ¿Por qué cambia con la concentración?
3. Si en disolución solo hay monómero y dímero, el MALS da una masa media **en peso**: M<sub>medida</sub> = M<sub>mono</sub> × (1 + f), donde f es la **fracción en peso que está como dímero**. Calcula f en los cuatro casos del cNMP. ¿Qué hace la mutación F631A?
4. Haz lo mismo con BAT-cNMP-Ctail. ¿Por qué aquí la mutación F631A casi no cambia nada?
5. ¿Por qué la línea de masa **no es plana** a lo largo del pico, sino que baja de la parte delantera a la trasera?
6. Con 10 mg/mL, en BAT-cNMP-Ctail solo un tercio de la masa sale como dímero, y aun así los autores hablan de «predominio del dímero a alta concentración». ¿Qué hay que tener en cuenta sobre la concentración que llega realmente al detector?
</div>

##### P4 · ESI frente a MALDI en un proteoma completo

<div class="enun" markdown="1">
**Nadler, W. M. *et al.* (2017) «MALDI versus ESI: the impact of the ion source on peptide identification». *J. Proteome Res.* 16, 1207–1215.** (Diapositiva T2 p. 7; son también las figuras 1–4 del Tema 2 de los apuntes de tu compañera.)

Los autores digieren con tripsina **todo el proteoma** de células humanas de páncreas. Separan las proteínas en fracciones por tamaño y analizan los péptidos de cada fracción con ESI y con MALDI (los dos con el mismo tipo de analizador). Luego comparan qué péptidos ve cada fuente.
</div>

Usa las cuatro figuras de Nadler del apartado 3.3 (fraccionamiento, cada aminoácido, propiedades de los péptidos y MS/MS de la Met oxidada).

<div class="enun" markdown="1">
1. Explica en qué se diferencian ESI y MALDI: cómo pasa el péptido a gas y cuántas cargas suele llevar.
2. ¿Por qué MALDI favorece los péptidos que **acaban en Arg**? (Pista: la tripsina corta después de Lys y de Arg.)
3. Si tu proteína tiene una **metionina oxidada** (+16 Da) y quieres verla, ¿qué fuente eliges?
4. Si ESI ve muchos más péptidos, ¿por qué los autores recomiendan usar **las dos**?
5. ⚠️ Los apuntes de compañeros dicen que en la figura 1 «se fracciona la proteína en 13 partes». Corrige la frase.
</div>

##### P5 · Ultracentrifugación analítica (AUC): velocidad, equilibrio y asociación

<div class="enun" markdown="1">
**Howlett, G. J., Minton, A. P. y Rivas, G. (2006) «Analytical ultracentrifugation for the study of protein association and assembly». *Curr. Opin. Chem. Biol.* 10, 430–436.** (Diapositivas T2 p. 16–17; figuras 5–7 del Tema 2 de los apuntes de tu compañera.)
</div>

Usa la figura de Howlett del apartado 4.5.

<p class="cap">Redibujado (cualitativo) de las figuras de Howlett <i>et al.</i> 2006: (a) perfiles de velocidad de sedimentación a tiempos crecientes; (b) gradientes de equilibrio; (c) c(s) de un sistema monómero–dímero irreversible frente a uno reversible; (d) masa media de A* frente a la concentración de B.</p>

<div class="enun" markdown="1">
1. ¿Qué se mide en (a) y qué en (b)? ¿De qué depende cada experimento: de la masa, de la forma o de las dos?
2. En (b), ¿por qué la curva de la proteína grande sube más pegada al fondo de la celda?
3. En (c) hay dos muestras de una proteína que forma dímeros. ¿Cuál tiene un equilibrio monómero ⇄ dímero **rápido** y cuál tiene dos especies que **no se interconvierten**? ¿Cómo lo sabes?
4. En (d), A* es una proteína marcada (se ve solo ella) y B, su ligando. ¿Cómo sacarías la K<sub>D</sub> de esta curva?
5. Compara esta técnica con el SEC-MALS del P3: ¿qué ventaja tiene el AUC para un equilibrio rápido?
</div>

<div class="newpage"></div>

# 8.Soluciones de los ejercicios propuestos

**P1. Citocromo c acetil-mimético.**

1. **MALDI-TOF.** La proteína se mezcla con una **matriz** que absorbe el láser. Al disparar, la matriz se vaporiza y arrastra a la proteína a gas, pasándole un protón: sale casi siempre como **[M+H]⁺**, con **una sola carga**. El **TOF** separa por tiempo de vuelo: las más pesadas tardan más. Por eso cada proteína da **un pico principal en m/z ≈ M + 1**, y no la envolvente de muchas cargas que da el ESI. Ojo: la masa **incluye el hemo**, porque en los citocromos de tipo c va unido **covalentemente** (enlaces tioéter con dos Cys) y no se pierde al ionizar.
2. **K→Q:** 128,13 − 128,17 = **−0,04 Da**. Eso es indetectable: por eso K8Q y K53Q dan **la misma masa que el WT (12 235)**. **K→A:** 71,08 − 128,17 = **−57,09 Da**. Medido: 12 235 − 12 179 = **56 Da** ✓. La diferencia de 1 Da entra en la precisión del MALDI a 12 kDa (± 1 Da). Así que K8A y K53A son los mutantes correctos, pero el MALDI no distingue K8A de K53A: los dos pierden lo mismo.
3. La **SDS-PAGE** tiene un error de **± 1–2 kDa**, así que no ve diferencias de 0,04 ni de 57 Da (todas las bandas salen iguales, por debajo de 15 kDa). El **MALDI** ve los 57 Da de K→A, pero **no** los 0,04 Da de K→Q, ni la posición de la mutación.
4. La **tripsina corta después de Lys y de Arg**. Si el residuo 8 es Lys, corta después de él y sale **IFIMK**. Si es **Ala o Gln, no corta** (corte «perdido») y sale un péptido **más largo** que lleva el residuo 8: **AIFIMK (722)** o **QIFIMK (779)**. La diferencia entre los dos, 779 − 722 = **57**, es justo Gln − Ala ✓. Con la Lys53 pasa lo mismo: si no corta en la posición 53 sale el péptido largo 39–55, con **A (1741)** o con **Q (1799)**. Así se demuestra **qué** residuo hay y **dónde** está. ⚠️ 1799 − 1741 = 58 y no 57, por el **redondeo** de las masas del paper.
5. **No es un dímero:** el dímero saldría a ≈ 24 470 (2M+H). **Tampoco un contaminante:** aparece en **todas** las proteínas, siempre unos ≈ 265 Da por encima de su pico. Es un **aducto** que se forma en la propia ionización: un grupo carbonilo reacciona con un **–NH₂** de la proteína (una Lys) y forma una **base de Schiff**, como dice el paper. Son los **picos «extra» del MALDI** que se ven en la teoría (aductos, Na⁺, matriz). ⚠️ El origen químico exacto lo citan de un trabajo anterior; no viene explicado en este paper.
6. **Lambert-Beer:** c = A/(ε·l) = 0,578/(28,92 mM⁻¹ cm⁻¹ × 1 cm) = **0,0200 mM = 20,0 µM**. Se usa la banda α del hemo a 550 nm y no A<sub>280</sub>, porque es **mucho más intensa y específica** del Cc reducido (lo verás en el Tema 3).

**P2. BPTI y sus disulfuros.**

1. El **ESI** da **muchas cargas** (z = 4, 5, 6…), así que en el espectro aparece una **envolvente** de picos a distintos m/z para la misma molécula. La **deconvolución** usa dos picos vecinos para sacar z y convierte toda la envolvente en **un solo pico de masa** M (en Da, no en m/z). Lo que se ve en la figura ya está deconvolucionado.
2. Cada puente disulfuro **quita 2 H** (2 × 1,008 = 2,016 Da), porque Cys–SH + HS–Cys → Cys–S–S–Cys. **Silvestre:** 6649,3 − 6643,0 = 6,3 ≈ 3 × 2,016 = 6,05 → **3 puentes**. **Mutante:** 6616,4 − 6613,1 = 3,3 ≈ 2 × 2,016 = 4,03 → **2 puentes**. La diferencia de 0,7 Da está dentro de la precisión (± 1 Da, como dice el paper). Los propios autores comparan con la masa teórica: 6643 (3 SS) y 6613 (2 SS) ✓.
3. Cada –SH libre que reacciona con la IAM gana un **carboxamidometilo**: –H se cambia por –CH₂–CO–NH₂, así que suma **+57,02 Da**. **Silvestre:** 6991,5 − 6649,3 = 342,2 = 6 × 57,03 → **6 Cys libres** ✓. **Mutante:** 6844,9 − 6616,4 = 228,5 ≈ 4 × 57,02 = 228,1 → **4 Cys libres** ✓. ⚠️ El paper dice que el grupo carboxamidometilo pesa **58 Da**. Es verdad para el grupo, pero la masa que **se suma** es 57, porque sustituye a un H. Con 58 no cuadraría (6 × 58 = 348).
4. Si la forma replegada **no gana masa** con IAM, es que **no le queda ningún –SH libre**: todas las Cys están en puentes (los autores estiman que < 1–2 % de las moléculas tendría –SH libres). La **urea 8 M desnaturaliza** la proteína para que la IAM llegue a todas las Cys, también a las **enterradas**. Sin urea, una Cys libre escondida en el interior no reaccionaría y daría un falso «no hay –SH libres».
5. **Cys→Ser** cambia un **S** (32,07) por un **O** (16,00): **−16,06 Da** por mutación, **−32,1 Da** las dos. 6649,3 − 32,1 = **6617,2**, y el medido es **6616,4** ✓ (± 1 Da). La SDS-PAGE no vería **ninguna** de estas diferencias (6 Da, 32 Da, 342 Da en una proteína de 6,6 kDa).

**P3. CNNM4 por SEC-MALS.**

1. La **SEC** separa por **tamaño** (radio hidrodinámico), y la masa se saca con una **calibración** con patrones globulares. Es una masa **aparente**: falla si la proteína no es globular o si interacciona con la columna. En el **SEC-MALS**, a la salida de la columna un detector de **dispersión de luz a varios ángulos** y uno de **índice de refracción** (que da la concentración) miden la masa **en cada punto del pico**. La intensidad dispersada es ∝ M × c, así que M sale **de primeros principios**, sin calibrar y sin suponer forma: es una masa **absoluta**.
2. Monómero = 20,9 kDa y dímero = 41,9 kDa. A **1 mg/mL** da **24,7 kDa** y a **10 mg/mL**, **33,9 kDa**: valores **intermedios** que **suben con la concentración**. Es una **mezcla monómero ⇄ dímero en equilibrio rápido**: el MALS ve la masa **media**. Al aumentar la concentración, el equilibrio se desplaza hacia el **dímero** (ley de acción de masas), y por eso la masa sube. Si fueran dos especies sin equilibrio, saldrían **dos picos separados**, cada uno con su masa constante.
3. f = M<sub>medida</sub>/M<sub>mono</sub> − 1:
    - **cNMP silvestre:** 24,74/20,94 − 1 = **0,18** a 1 mg/mL y 33,92/20,94 − 1 = **0,62** a 10 mg/mL.
    - **cNMP F631A:** 21,73/20,94 − 1 = **0,04** y 26,44/20,94 − 1 = **0,26**.

    **F631A dimeriza mucho menos**, aunque no lo anula del todo: la **Phe631 forma parte de la interfaz** del dímero (es hidrofóbica y está enterrada entre las hebras β4 y β5 de las dos subunidades). Cambiarla por Ala **debilita** la unión (sube la K<sub>D</sub>).
4. **BAT-cNMP-Ctail silvestre:** 51,12/47,86 − 1 = **0,07** y 63,61/47,86 − 1 = **0,33**. **F631A:** 49,23/47,86 − 1 = **0,03** y 60,92/47,86 − 1 = **0,27**. Aquí la mutación **casi no cambia nada**, porque esta construcción tiene **otra interfaz de dimerización**: el **módulo de Bateman** (dominios CBS), que sigue intacto. Romper la interfaz del cNMP no basta para separar el dímero.
5. Como el equilibrio es **rápido**, cada punto del pico tiene la mezcla que toca a **su concentración**. La parte **delantera** del pico, y sobre todo el centro, están **más concentrados** y tienen más dímero, que además eluye un poco antes por ser más grande. La **cola**, más diluida, tiene más monómero. Por eso la masa **baja** de delante a atrás. Una línea de masa **plana** indica una especie **homogénea**.
6. En la columna la muestra **se diluye** mucho (de 10 a 20 veces). La concentración que llega al detector es bastante menor que la inyectada, así que el equilibrio está **más desplazado hacia el monómero** de lo que estaría en el tubo a 10 mg/mL. «Predominio del dímero» encaja bien con el cNMP (62 % en peso), pero para BAT-cNMP-Ctail los números dan **un tercio**. ⚠️ Esto es una lectura crítica tuya; en el examen, decirlo así suma.

**P4. ESI frente a MALDI.**

1. **ESI:** la muestra en disolución sale por un capilar a alto voltaje y forma **gotas cargadas** que se van evaporando hasta liberar los iones. Da **muchas cargas** (envolvente) y se acopla directamente a una **cromatografía líquida**. **MALDI:** la muestra cristaliza con una **matriz**, y un **láser** vaporiza la matriz y la ioniza. Da casi siempre **una carga** ([M+H]⁺). Las dos son **fuentes suaves**: la molécula no se rompe.
2. En MALDI la carga es **un protón**, y se lo queda el grupo **más básico**. La **Arg** (guanidinio, pK<sub>a</sub> ≈ 12,5) lo capta mejor que la Lys, así que un péptido trípsico que **acaba en Arg** se ioniza y se detecta mejor.
3. **ESI.** En MALDI, el péptido con Met oxidada pierde CH₃SOH (**64 Da**) al fragmentarse y casi no da fragmentos b e y: no se puede leer la secuencia. En ESI sale la serie completa. ⚠️ El porqué químico no se dijo en clase.
4. Porque **no ven los mismos péptidos**: cada fuente favorece péptidos distintos (en MALDI, los que acaban en Arg, los básicos de pI alto y los que llevan Tyr o Phe; en ESI, los que acaban en Lys, los más alifáticos y los de Met oxidada; la His, en cambio, la ve peor ESI, figura 3h). Solo el 39 % de los péptidos salen con las dos. Combinando las dos se **cubre más secuencia** y la identificación es más completa.
5. No se fracciona «la proteína», sino **el proteoma completo** (miles de proteínas distintas) en **13 fracciones por tamaño**, cortando el gel de SDS-PAGE (GeLC-MS). Así cada fracción es **menos compleja**, y las señales de MS se solapan menos. La figura 1d lo comprueba: cada péptido aparece en **una o dos** fracciones: la separación es buena.

**P5. AUC.**

1. **(a) Velocidad de sedimentación:** a alta velocidad, el **frente** (la frontera) de la proteína avanza hacia el fondo con el tiempo, y lo rápido que avanza da el **coeficiente de sedimentación s**. s depende de la **masa y de la forma** (fricción): una proteína alargada sedimenta más despacio que una globular de la misma masa. **(b) Equilibrio de sedimentación:** a menor velocidad, la sedimentación y la **difusión** se compensan y queda un **gradiente estable** (sin movimiento neto). Su forma depende **solo de la masa** (la masa «flotante»), **no de la forma**.
2. Cuanto mayor es la masa, más «tira» la fuerza centrífuga frente a la difusión. El gradiente es **más empinado** y la proteína se acumula **más cerca del fondo** (radio mayor). El gradiente es una **exponencial en r²** cuyo exponente es proporcional a M.
3. **Azul (irreversible):** **dos picos estrechos y separados** a s fijos: dos especies que **no se interconvierten** durante el experimento. Cada pico es una especie con su s. **Rojo (reversible):** picos **anchos**, a posiciones **intermedias** y que **cambian con la concentración**. Es el **«pico de reacción»** de un equilibrio monómero ⇄ dímero **rápido**: las moléculas cambian de estado mientras sedimentan. Es lo mismo que en el SEC-MALS del P3: un equilibrio rápido da **valores medios**.
4. A* (ve solo ella) pasa de **libre** (masa de A*) a **unida** (masa de A*B) al subir [B]. La **masa media** sigue una **sigmoide** frente a log[B]. El **punto medio** (la mitad de A* unida) está en **[B] = K<sub>D</sub>** (si B está en exceso). Ajustando la curva se obtiene K<sub>D</sub>, y también la **estequiometría**, por la masa final.
5. El AUC trabaja **en disolución libre**, sin columna. **No diluye** la muestra durante la medida ni la separa del ligando, y **no hay interacción con una matriz**. Por eso se puede estudiar el equilibrio a la concentración que tú eliges y sacar las constantes. En el SEC-MALS, la columna **diluye** y **separa** las especies mientras eluyen (P3, apartado 6).
