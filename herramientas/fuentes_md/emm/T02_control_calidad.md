<div class="cab" markdown="1">
<div class="t1">Tema 2 : Control de calidad de las muestras</div>
<div class="t2">2º CURSO / PRIMER CUATRIMESTRE</div>
<div class="n">JAVIER FALERO ÁLVAREZ</div>
<div class="g">GRADO EN BIOQUÍMICA · ESTRUCTURA DE MACROMOLÉCULAS</div>
<hr>
</div>

[[TOC]]

<div class="newpage"></div>


# 1.¿Por qué hay que controlar la calidad? <span class="bx">· base para el examen</span>

Las técnicas de los temas siguientes (RMN, rayos X, ITC, SAXS…) son **muy caras**: horas de aparato, proteína marcada con isótopos, cristales… Antes de gastar ese dinero tienes que estar seguro de **tres cosas**:

1. **¿Tengo exactamente la muestra que quiero?** Es la **identidad**: que sea mi proteína, que sea el mutante correcto y que no tenga modificaciones inesperadas.
2. **¿Oligomeriza mi muestra?** Es el **estado de oligomerización**: si va sola o en grupos de 2, 3, 4…
3. **¿Agrega?** Es la **homogeneidad**: si se está pegando en grumos que estropearán cualquier medida.

En resumen: **hay que gastar dinero solo con muestras analizables**. Y además, para todas las técnicas cuantitativas, hace falta **saber exactamente la concentración**.

Para responder a cada pregunta hay técnicas de **baja resolución** (rápidas y baratas, dan la masa aproximada: SEC y SDS-PAGE) y de **alta resolución** (dan la masa exacta: espectrometría de masas).

[[IMG img/emm02/f_tres_preguntas.jpg 100%]]

<p class="cap">Las tres preguntas del tema con proteínas reales en 3D. ① Identidad: citocromo c (PDB 1HRC) con la Tyr48 que se cambia en el mutante del ejemplo del apartado 3. ② Oligomerización: la hemoglobina (PDB 4HHB) es un tetrámero, cuatro cadenas (cada color, una) con contactos fijos. ③ Agregación: grumos de distintos tamaños, con las copias de la proteína pegadas sin orden.</p>

# 2.Masa molecular a baja resolución <span class="ex">· ha caído en examen</span>

## 2.1 Cromatografía de exclusión molecular (SEC)

**Cómo funciona.** La columna está rellena de **bolitas porosas**. Imagina un aparcamiento lleno de laberintos pequeñitos: un coche pequeño se mete por todos los recovecos y tarda mucho en salir, mientras que un camión no cabe por ninguno y cruza por el pasillo principal. En la columna pasa lo mismo: las moléculas **grandes no caben en los poros**, solo pueden ir por el espacio entre las bolitas y **salen antes**; las **pequeñas entran en los poros**, recorren mucho más volumen y **salen después**. Por eso se llama **cromatografía de exclusión molecular (SEC)** o **filtración en gel**: separa por **tamaño**, y el dato que se mide es el **volumen de elución (Ve)**, que es **menor cuanto mayor es la molécula**.

[[IMG img/emm02/c2_x_sec.jpg 96% fija]]

<p class="cap">Debajo de cada pico, la proteína que lo da, todas dibujadas a la misma escala: la aldolasa (158 kDa, roja) es grande, no entra en los poros y sale antes; la ribonucleasa A (13,7 kDa, verde) es pequeña, entra en los poros y sale después.</p>

**Los dos límites de la columna: V₀ y Vt.** Para entenderlos hay que fijarse en **dónde está el agua (el tampón)** dentro de la columna. Hay agua en dos sitios: **entre las bolitas** (los huecos de fuera) y **dentro de las bolitas** (los poros de la red de fibras). Cada molécula solo puede recorrer el agua en la que cabe, y **cuanta más agua tiene que recorrer, más tarda en salir** (es como recorrer una casa: si solo puedes ir por el pasillo terminas enseguida, pero si puedes entrar en todas las habitaciones tardas mucho más).

[[IMG img/emm02/c2_v0vt.jpg 92%]]

<p class="cap">Debajo, lo que sale en cada sitio: en V₀ un agregado de muchas ovoalbúminas (no entra en ningún poro), entre V₀ y Vt una ovoalbúmina suelta (entra en parte de los poros) y en Vt la azida, una molécula diminuta que entra en todos.</p>

- **V₀ (volumen de exclusión, *void volume*)**: es el volumen de **agua que hay fuera de las bolitas**. Lo **tan grande que no entra en ningún poro** (agregados, complejos enormes) solo puede recorrer esa agua, así que sale **todo junto y el primero**, en V₀. Por eso **un pico en V₀ suele significar agregado**. Nada puede salir antes de V₀.
- **Vt (volumen total)**: es **toda el agua de la columna**, la de fuera más la de dentro de las bolitas. Lo **tan pequeño que entra en todos los poros** (sales, azida, el propio tampón) recorre toda esa agua y sale **todo junto y el último**, en Vt.
- **Entre V₀ y Vt** salen las proteínas «normales», que entran en una parte de los poros: cuanto más pequeña, más poros puede usar y más tarde sale. Esa franja es la **zona útil** de la columna, y es donde se hace la recta de calibrado de abajo. Si dos proteínas salen las dos en V₀ (o las dos en Vt), la columna **no puede distinguirlas**: habría que usar otra columna con poros de otro tamaño.


**Cómo se saca la masa: el calibrado.** El Ve depende del tamaño, pero el tamaño no es directamente la masa. Por eso se pasan **patrones de masa conocida** y se hace una **recta de calibrado de log M frente a Ve** (en la zona útil de la columna es casi una recta). Luego pasas tu proteína, mides su Ve y lees su masa en la recta.

[[IMG img/emm02/c2_sec_calib.jpg 100%]]

<p class="cap">Cromatograma de los patrones, cada uno de un color y con su estructura real debajo de su pico (a la misma escala): de izquierda a derecha, ferritina, aldolasa, conalbúmina, ovoalbúmina, anhidrasa carbónica y ribonucleasa A. Cuanto más grande la proteína, antes sale.</p>

[[IMG img/emm02/c2_sec_recta.jpg 80%]]

<p class="cap">Con el Ve de cada patrón se hace la recta log M frente a Ve (mismos colores). Tu proteína se pasa igual y, con su Ve, se lee su masa en la recta.</p>

**Dos usos**: la SEC **preparativa** sirve para **purificar** (separar tu proteína de agregados y contaminantes) y la **analítica** sirve para **medir** la masa aparente y el estado de oligomerización. Y es una técnica **nativa**: la proteína pasa plegada y con sus subunidades unidas, así que **ves el complejo entero**.

[[IMG img/emm02/c2_d06.jpg 70%]]

<p class="cap">La muestra entra en la columna; debajo de cada pico, lo que lo forma: primero el agregado (en V₀), luego la proteína (en su Ve) y al final las sales y la azida (en Vt).</p>

<div class="warn" markdown="1">
**La trampa de la SEC (sale mucho en las preguntas de «¿es consistente?»):** la SEC **no mide la masa, mide el tamaño** (el **radio hidrodinámico**, lo que ocupa la molécula al moverse en el agua con su capa de agua). El calibrado supone que tu proteína es **globular como los patrones**. Si es **alargada** o **desordenada** (una IDP, un extremo flexible, una etiqueta larga), ocupa mucho más de lo que pesa y **sale antes de lo que le tocaría: la SEC sobrestima su masa**. Y si se pega a la resina, sale tarde y **la subestima**. Por eso la SEC sola nunca es una prueba definitiva; la masa real la da el **SEC-MALS** (apartado 4.4).
</div>

[[IMG img/emm02/c2_rh_forma.jpg 92%]]

<p class="cap">Dos proteínas reales de masa parecida (≈ 30 kDa), a la misma escala: la anhidrasa carbónica (azul) es globular; la tropomiosina (roja) es una hélice larguísima. Al girar en el agua, cada una barre la esfera dibujada alrededor (su radio hidrodinámico): la de la tropomiosina es mucho mayor, así que sale antes (pico rojo) y el calibrado le asigna una masa que no tiene.</p>

### Fundamento para ponerlo en el examen

> **Fundamento de la SEC.** La cromatografía de exclusión molecular (filtración en gel) separa las moléculas según su **tamaño** (su **radio hidrodinámico**) al pasar por una columna rellena de **bolitas porosas**. Las moléculas **grandes no entran en los poros**, recorren solo el volumen que hay entre las bolitas y **eluyen antes**; las **pequeñas penetran en los poros**, recorren más volumen y **eluyen después**. Todo lo que no cabe en ningún poro (agregados) sale junto en el **volumen de exclusión (V₀)**, y lo que entra en todos (sales), en el **volumen total (Vt)**. Entre ambos, el **log M** es aproximadamente lineal con el **volumen de elución (Ve)**, así que con una **recta de calibrado** hecha con **patrones** de masa conocida se estima la **masa aparente**. Es una técnica **nativa**: la proteína pasa plegada y con sus subunidades unidas, por lo que informa del **estado de oligomerización** y sirve también para **purificar**. La masa es solo **aparente**: el calibrado supone forma **globular**, y una proteína **alargada o desordenada** eluye antes y su masa se **sobrestima**.

## 2.2 SDS-PAGE

**Cómo funciona.** Antes de cargar la muestra se calienta con **SDS**, un detergente con carga negativa, y normalmente con **β-mercaptoetanol** o **DTT**, que rompen los **puentes disulfuro**. El SDS **desnaturaliza** la proteína, **separa las subunidades** y las recubre de cargas negativas en una cantidad **proporcional a su longitud**. Así todas tienen la misma carga por unidad de longitud y la misma forma de «churro», y en el gel de poliacrilamida, que actúa como una malla, **solo cuenta el tamaño de la cadena**: las cortas avanzan más hacia el polo +. Comparando con un **marcador** de masas conocidas sale la masa de **cada cadena**.

[[IMG img/emm02/x_sds.jpg 96% fija]]

La idea clave es que, como desnaturaliza y separa las subunidades, **la SDS-PAGE te da la masa de UNA cadena polipeptídica**, no la del complejo. Además, si en el carril aparece una sola banda, sabes que la muestra está **pura**.

Si se quita el agente reductor (DTT o β-mercaptoetanol), la SDS-PAGE es **no reductora**: los puentes disulfuro **no se rompen**, y dos cadenas unidas por un puente S–S salen juntas, en una banda del doble de masa. Y si además se quita el SDS, el gel es **nativo**: la proteína no se despliega y sus subunidades siguen juntas, así que cada banda es un **oligómero entero**, y los más grandes corren menos.

### Fundamento para ponerlo en el examen

> **Fundamento de la SDS-PAGE.** Es una electroforesis en gel de **poliacrilamida** en condiciones **desnaturalizantes**. La muestra se calienta con **SDS**, un detergente aniónico que **desnaturaliza** la proteína, **separa sus subunidades** y las recubre de **carga negativa proporcional a su longitud**, y con un **agente reductor** (DTT o β-mercaptoetanol) que rompe los **puentes disulfuro**. Así todas las cadenas tienen la misma relación **carga/masa** y una forma parecida, y en el gel, que actúa como un **tamiz**, migran hacia el polo positivo **solo según su tamaño**: las pequeñas avanzan más. Comparando con un **marcador** de masas conocidas se obtiene la **masa de cada cadena polipeptídica** (no la del complejo nativo), y el número de bandas indica la **pureza** de la muestra. Sin reductor (SDS-PAGE **no reductora**) se conservan los puentes disulfuro entre cadenas; sin SDS (gel **nativo**), la proteína mantiene su estructura cuaternaria.

### Qué verás según cómo esté la proteína

En cada gel: los **marcadores** (M, en kDa), la muestra **sin reductor** (no reductora: los puentes disulfuro siguen) y **con reductor** (reductora: se rompen).

[[IMG img/emm02/c2_sds_casos1.jpg 92%]]

<p class="cap">Casos 1 y 2: cistatina (PDB 3GAX) sola y en dímero (PDB 1G96).</p>

1. **La misma banda con y sin reductor, a la masa de una cadena:** una sola cadena, sin puentes disulfuro con otras.
2. **Un dímero que en la SEC sale como dímero da en la SDS-PAGE la banda de una cadena:** sus cadenas están unidas **sin** puentes disulfuro, y el SDS las separa.

[[IMG img/emm02/c2_sds_casos2.jpg 92%]]

<p class="cap">Casos 3 y 4: insulina (PDB 4INS), cuyas dos cadenas van unidas por puentes disulfuro (amarillo), y cistatina cortada en dos trozos.</p>

3. **Sin reductor, una banda; con reductor, dos más pequeñas que suman lo mismo:** las cadenas están unidas por **puentes disulfuro**. Si con reductor sale una sola banda de la mitad de masa, es un homodímero unido por S–S.
4. **Bandas más pequeñas que la cadena entera, con y sin reductor:** la proteína está **degradada** (cortada por proteasas).

**Cómo te lo pueden preguntar:** «¿está el dímero unido por puentes disulfuro?» (casos 2 y 3: compara no reductora y reductora); «¿cuántas subunidades tiene?» (masa de la SEC entre masa de la banda); «¿está pura y entera la proteína?» (caso 4).

### Controles

**Para qué sirven.** Un control es una medida extra para estar seguro de que lo que ves significa lo que crees. En la SDS-PAGE bastan dos.

[[IMG img/emm02/c2_ctrl_sds_casos.jpg 92%]]

<p class="cap">Cistatina (PDB 3GAX) e insulina (PDB 4INS), con sus dos cadenas unidas por puentes disulfuro (amarillo).</p>

**Control 1 · Los marcadores.**

- **El problema:** una banda sola no dice cuánto pesa la proteína.
- **Qué haces:** en otra calle del mismo gel cargas una **escalera de proteínas de masa conocida** (los marcadores, M).
- **Qué ves:** comparas la altura de tu banda con la de los marcadores y lees su masa (aquí, ≈ 12 kDa).

**Control 2 · Sin y con reductor.**

- **El problema:** el SDS separa las cadenas que van pegadas por fuerzas débiles, pero **no rompe los puentes disulfuro**.
- **Qué haces:** cargas la misma muestra **sin reductor** y **con reductor** (DTT o β-mercaptoetanol, que sí los rompen).
- **Qué ves:** si la banda **cambia** al añadir reductor, había cadenas unidas por puentes disulfuro; si no cambia, no los había.

## 2.3 SEC + SDS-PAGE = estado de oligomerización <span class="ex">· ha caído en examen</span>

Juntando las dos técnicas: la SEC (nativa) mide el complejo entero y la SDS-PAGE (desnaturalizante) mide una cadena. Al dividir, sale el **número de subunidades**:

[[IMG img/emm02/c2_sec_sds.jpg 100%]]

<p class="cap">A la izquierda, la SEC ve el dímero entero (las dos cadenas, en dos naranjas, unidas como en la proteína nativa). A la derecha, en la SDS-PAGE cada cadena va por separado, desplegada y recubierta de SDS (colas amarillas, cabezas azules con carga negativa): la banda da la masa de una sola cadena.</p>

Es exactamente el razonamiento del ejercicio de la **PFTMK** (la pregunta va en el Tema 10, porque sus apartados son de ITC, RMN y dinámica): 24,7 / 12,4 ≈ 2, así que es un **homodímero**. «Homo» porque en la SDS sale **una sola banda**: las dos cadenas son iguales. Si salieran dos bandas distintas cuya suma diera la masa de la SEC, sería un **heterodímero**.

<div class="idea" markdown="1">
**Cómo redactarlo:** «La SEC es una técnica **nativa** que separa por **radio hidrodinámico** y, tras calibrar con patrones, da una masa aparente de 24,7 kDa para la proteína **plegada**. La SDS-PAGE es **desnaturalizante**: separa las subunidades y da la masa de **cada cadena** (12,4 kDa). Como 24,7/12,4 ≈ 2 y aparece una sola banda, la enzima es un **homodímero** en disolución. Sería conveniente confirmarlo con **SEC-MALS** o **AUC**, porque la SEC supone que la proteína es globular.»
</div>

### Cómo interpretar una SEC en el examen

Siempre los mismos cinco pasos. Las soluciones de los ejercicios van con estos mismos números.

1. **Di qué es:** cromatografía **nativa** que separa por **radio hidrodinámico**: lo grande sale **antes** (menos volumen), lo pequeño **después**.
2. **Mira la gráfica y la referencia:** en el eje X, el **volumen de elución**; en el Y, cuánta proteína sale (absorbancia). ¿Hay **patrones** de masa conocida (arriba o en otra curva)? ¿Hay una muestra de **referencia** (la proteína sola, el silvestre, a 0 °C…)?
3. **Compara cada pico con los patrones y con la referencia:** si sale **antes**, es más grande (un oligómero, un complejo); si sale **después**, más pequeño. Un pico en **V₀** es agregado.
4. **Cuenta los picos:**
   - **Un pico**: una especie.
   - **Dos picos separados**: dos especies que **no** se interconvierten durante la carrera (si lo hicieran deprisa, saldría un solo pico en medio).
   - **Si se mezclan dos proteínas** y sale un pico **antes** que las dos por separado, forman un **complejo**. Si salen sus dos picos como cuando van solas, **no** se unen.
5. **Recuerda que la masa es aparente:** la SEC mide tamaño, no masa. Una proteína **alargada o desordenada** sale antes de lo que le toca y parece más pesada. Para el número de subunidades, se combina con la **SDS-PAGE** (masa de una cadena).

### Qué verás según cómo esté la proteína

Estos son los casos que salen en los ejercicios. En todos, las flechas de arriba son los **patrones** (en kDa) y la línea gris a trazos marca dónde sale el **monómero**, que es la referencia. Cada pico lleva escrito **qué es**, y debajo va la proteína que lo da **con el mismo nombre y el mismo color**, todas a la misma escala (cistatina, PDB 3GAX y 1G96; barnasa y barstar, PDB 1BRS). Así se hace en todas las figuras de «Qué verás» de los apuntes.

[[IMG img/emm02/c2_sec_casos1.jpg 92%]]

<p class="cap">Casos 1 y 2: la línea gris a trazos marca dónde sale el monómero.</p>

1. **Un pico junto al patrón de su masa:** la proteína es un **monómero** globular y la muestra es **homogénea**.
2. **Un pico antes del monómero:** es más grande. Si sale hacia el doble de la masa, es un **dímero**; hacia el triple o el cuádruple, un trímero o un tetrámero.

[[IMG img/emm02/c2_sec_casos2.jpg 92%]]

<p class="cap">Casos 3 y 4: dos especies en la misma muestra (el agregado, a menor escala).</p>

3. **Dos picos:** hay **dos especies**, por ejemplo monómero y dímero. La altura de cada pico dice cuánta proteína hay en cada una.
4. **Un pico en V₀:** es un **agregado**, tan grande que no entra en ningún poro. Si es pequeño, la mayor parte de la proteína sigue bien; para quitarlo, la SEC preparativa.

[[IMG img/emm02/c2_sec_casos3.jpg 92%]]

<p class="cap">Casos 5 y 6: A sola (azul), B sola (verde) y la mezcla de las dos (negro).</p>

5. **Mezcla de A y B que sale antes que cada una:** forman un **complejo**. Si en la mezcla desaparecen los picos de A y B sueltas, todo está unido; si quedan, sobra una de las dos.
6. **Mezcla de A y B que da los dos picos de siempre:** **no** se unen (o se unen tan poco que el complejo no aguanta la carrera).

[[IMG img/emm02/c2_sec_casos4.jpg 46%]]

<p class="cap">Caso 7: una proteína desordenada de la misma masa que el monómero.</p>

7. **Una proteína que sale mucho antes de lo que le toca por su masa:** no es globular. Es **desordenada** o **alargada**: ocupa más volumen y la SEC la hace parecer más pesada. Se comprueba con la masa de la SDS-PAGE o de la espectrometría de masas.

**Cómo te lo pueden preguntar:**

- «Explique el fundamento de la técnica e interprete la figura» → pasos 1–5 de arriba y decir qué caso es cada cromatograma.
- «¿En qué estado de oligomerización está la proteína?» → casos 1–3, comparando con los patrones y con la masa de una cadena (SDS-PAGE).
- «¿Se forma el complejo?» → casos 5 y 6. Es lo que se preguntó con SLR1 y GID1 (**EX-1**).
- «¿Es consistente la masa con la de la secuencia?» → caso 7: si sale más pesada, sospecha de una proteína desordenada o alargada antes que de un oligómero.
- «¿Qué control haría?» → los dos controles de abajo.

### Controles

**Para qué sirven.** En la SEC, la pregunta típica es «¿se forma el complejo?», y salió en el examen (**EX-1**, «¿qué experimento usaría de control?»). Bastan dos controles.

[[IMG img/emm02/c2_ctrl_sec_casos.jpg 92%]]

<p class="cap">Barnasa (A) y barstar (B), que forman un complejo (PDB 1BRS).</p>

**Control 1 · Pasar cada proteína por separado.**

- **El problema:** si solo pasas la mezcla, no sabes si su pico sale **antes** de lo que saldría cada una sola.
- **Qué haces:** pasas **A sola**, **B sola** y la **mezcla**, en la misma columna y con los mismos patrones.
- **Qué ves:** si la mezcla sale antes que las dos, han formado un complejo más grande. El piquito que queda donde sale B sola es la B que sobraba.

**Control 2 · SDS-PAGE de las fracciones.**

- **El problema:** que la mezcla salga antes dice que hay algo más grande, pero no **qué proteínas** lleva.
- **Qué haces:** recoges las fracciones que salen de la columna (cada mL) y las pasas por **SDS-PAGE**.
- **Qué ves:** si en las fracciones del pico de la mezcla aparecen **las bandas de A y de B juntas**, el complejo lleva las dos.

**Ojo:** si las proteínas llevan una etiqueta (como la Trx del EX-1), pasa también **la etiqueta sola** con la otra proteína, para descartar que sea la etiqueta la que se une.

# 3.Masa a alta resolución: espectrometría de masas <span class="ex">· ha caído en examen</span>

## 3.1 ¿Para qué hace falta tanta precisión?

La SDS-PAGE tiene un error de **varios kDa**. Eso no basta para responder a preguntas como estas:

- **¿Es esta realmente mi proteína?**
- **¿Es el mutante que quiero?** Una mutación puntual cambia la masa unas decenas de Da.
- **¿Tiene alguna modificación postraduccional** (fosforilación, oxidación, acetilación…)?

La **espectrometría de masas (MS)** mide la masa con un error de **≈ 1 Da o menos**.

**Ejemplo: citocromo c silvestre frente al mutante Y48pCMF** (Guerra-Castellano *et al.* 2015). En el mutante, la Tyr48 se cambia por p-carboximetil-fenilalanina, que imita una fosfotirosina. Primero, dónde está ese residuo:

[[IMG img/emm02/r2_y48.jpg 45%]]

<p class="cap">Citocromo c (PDB 1HRC): la Tyr48 (barras naranjas) que se cambia por pCMF. Es un cambio de un solo residuo, de 42 Da en una proteína de 12 235 Da: en el gel no se nota, en MS sí.</p>

[[IMG img/emm02/c2_sds_vs_ms.jpg 100%]]

Cómo se lee la gráfica: en la **SDS-PAGE** (izquierda) los dos dan **la misma banda**, porque 42 Da no se notan en un gel. En la **MS** (derecha) el WT sale a **12 235,3** y el mutante a **12 277,9**: **Δ ≈ 43 Da**. Cuadra con el cambio químico, porque el −OH de la Tyr (17 Da) se sustituye por un −CH₂−COOH (59 Da), que suma **42 Da**.

[[IMG img/emm02/c2_d10.jpg 70%]]

<p class="cap">Debajo de cada banda y de cada pico, la proteína que lo da: el citocromo c silvestre (gris, con su hemo y la Tyr48 en naranja) y el mutante Y48pCMF (rojo, con el −CH₂−COOH de la pCMF en azul). En el gel salen a la misma altura; en la MS, separados 43 Da.</p>

Los cambios de masa que tienes que saber reconocer:

[[IMG img/emm02/f_shifts.jpg 92%]]

La fila importante para el examen es la del **ligando covalente**: si un fármaco forma un **enlace covalente** con la proteína, el complejo **no se separa** al ionizarlo, y la masa de la proteína **aumenta exactamente lo que pesa el fármaco** (menos lo que pierda al reaccionar, si se libera algún grupo). Se llama **aducto**. Un ligando **no covalente**, en cambio, normalmente se suelta en la ionización y verías la proteína con su masa normal. Esto sale en Enero 2025 (CDK2), pero mezclado con SPR, así que esa pregunta va en el Tema 10.

[[IMG img/emm02/c2_aducto.jpg 100%]]

<p class="cap">Ejemplo real: KRAS G12C (19 292 Da) con el fármaco sotorasib (561 Da), que se une de forma covalente a la Cys12 (en amarillo). Espectros ya deconvolucionados (masa en el eje X). Izquierda: la proteína sola. Centro: con el fármaco covalente (verde) el pico se desplaza exactamente +561 Da, a 19 853; el piquito que queda en 19 292 es proteína que no ha reaccionado. Derecha: con un fármaco no covalente, la unión se pierde al ionizar y el pico no se mueve.</p>

## 3.2 Partes de un espectrómetro de masas

Un espectrómetro **no pesa moléculas, pesa iones**: no puede medir directamente la masa, pero sí cómo se mueve un ion en un campo eléctrico o magnético, y eso depende de la **relación masa/carga (m/z)**. Por eso la muestra pasa por cuatro partes:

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

**ESI** (*ElectroSpray Ionization*). La muestra va **en líquido** por una aguja con **varios kV**. Sale en forma de un **spray de gotitas cargadas**. El disolvente se evapora, la gota **encoge**, sus cargas quedan cada vez más apretadas y, cuando la **repulsión entre cargas** supera a la **tensión superficial** (F<sub>Coulomb</sub> > γ), la gota **se rompe** en otras más pequeñas. Al final quedan iones de proteína con **muchas cargas**: [M+zH]^z+. Como trabaja con disoluciones, se acopla fácilmente a una **HPLC (LC/MS)**.

[[IMG img/emm02/x_esi.jpg 78% fija]]

| | **MALDI** | **ESI** |
|---|---|---|
| Muestra | sólida, cocristalizada con matriz | **líquida** (se acopla a LC) |
| Cómo ioniza | láser → la matriz se vaporiza y cede H⁺ | spray en campo eléctrico → las gotas encogen y se rompen |
| Cargas | casi siempre **1** ([M+H]⁺) | **muchas** ([M+zH]^z+) |
| Espectro | pocos picos, fácil de leer | «peine» de picos: hay que **deconvolucionar** |
| Analizador típico | TOF | cuadrupolo, trampa, Orbitrap |

[[IMG img/emm02/d12.jpg 55%]]

### ¿Ven lo mismo MALDI y ESI? <span class="nx">· solo leer</span>

No del todo: como cargan la molécula de forma distinta, cada fuente identifica péptidos distintos (Nadler *et al.* 2017, ejercicio P8). Con MALDI el péptido lleva **una sola carga**, así que salen mejor los que tienen una **Arg** (el grupo más básico, que retiene el protón). Con ESI, que reparte varios protones, eso da igual. Por eso las dos fuentes son **complementarias**.

## 3.4 Analizadores: basta con el TOF

La tabla de analizadores dice qué propiedad del ion usa cada uno para separarlos: energía cinética (sector eléctrico), momento (sector magnético), estabilidad de la trayectoria (cuadrupolo), frecuencia de resonancia (trampa iónica, FT-ICR, Orbitrap) o **velocidad (TOF)**. Del único que conviene saber el fundamento es el **TOF** (*time of flight*, tiempo de vuelo):

Todos los iones se **aceleran con el mismo campo**, así que salen con la **misma energía cinética** (E = ½mv²). Con la misma energía, los **ligeros van más rápido** y los pesados más lento, como si empujaras igual de fuerte a una pelota de ping-pong y a una de petanca. Midiendo **cuánto tardan en llegar** al detector se sabe su **m/z**. El **reflector** es un «espejo» de iones que alarga el recorrido y corrige pequeñas diferencias de energía, y así mejora la resolución.

[[IMG img/emm02/x_tof.jpg 78% fija]]

## 3.5 Cómo leer un espectro MALDI

En un MALDI de una proteína pura no sale un solo pico. Aparecen siempre unos cuantos, y hay que saber qué es cada uno:

[[IMG img/emm02/c2_maldi_spec.jpg 100%]]

En el ejemplo, el citocromo c (M = 12 235 Da). Debajo de cada pico está el ion que lo produce (los protones, en amarillo):

- **[M+H]⁺:** el principal. Su m/z es la masa + 1 (un protón pesa ≈ 1,007 Da).
- **[M+2H]²⁺:** la misma molécula con dos protones. Sale a **(M+2)/2**, más o menos **a la mitad**.
- **[2M+H]⁺:** **dos moléculas pegadas** con un protón, al **doble**. Puede ser un **dímero formado en la propia ionización**, no uno real de la disolución, así que el MALDI **no sirve para demostrar que una proteína es un dímero**: para eso, SEC, SEC-MALS o AUC.
- Picos pequeños **justo a la derecha** del principal: **aductos** de matriz o de sales (Na⁺ +22, K⁺ +38).

### Fundamento para ponerlo en el examen

> **Fundamento de la espectrometría de masas (MALDI-TOF).** La espectrometría de masas mide la relación **masa/carga (m/z)** de **iones en fase gas**: la **fuente** ioniza la muestra, el **analizador** separa los iones según su m/z (en vacío) y el **detector** los cuenta, dando un espectro de **intensidad frente a m/z**. En el **MALDI** (*Matrix-Assisted Laser Desorption Ionization*), la proteína se **cocristaliza con una matriz** orgánica que absorbe la luz de un **láser pulsado**; la matriz se vaporiza, **arrastra a la proteína a la fase gas** (desorción) y le **cede un protón**. Es una ionización **suave**, que no rompe la proteína, y produce sobre todo iones con **una sola carga**, **[M+H]⁺**. Se acopla a un analizador de **tiempo de vuelo (TOF)**: todos los iones se aceleran con el mismo campo y adquieren la **misma energía cinética** (E = ½mv²), así que los de **menor m/z llegan antes** al detector, y el tiempo de vuelo da su m/z. Con una sola carga, el pico principal da directamente la **masa** (m/z = M + 1) con gran precisión. También aparecen **[M+2H]²⁺** a la mitad, **[2M+H]⁺** al doble (que puede formarse en la propia ionización, así que no demuestra un dímero) y **aductos** de sales.

## 3.6 ESI: la envolvente de cargas y la deconvolución

En el ESI, cada molécula puede llevar un número distinto de protones (10, 11, 12…), así que **la misma proteína sale como un «peine» de picos**: uno por cada estado de carga. A esto se le llama **envolvente de cargas**. Cuantas más cargas, menor m/z, así que **los picos de la izquierda tienen más carga**.

[[IMG img/emm02/c2_esi.jpg 100%]]

<p class="cap">Apomioglobina de caballo (M = 16 951 Da). Debajo, la misma proteína con 18, 15 y 12 protones (en amarillo): cada estado de carga da un pico distinto del peine. A la derecha, el pico deconvolucionado: la proteína sin cargas, con su masa M.</p>

**Deconvolucionar** es pasar de ese peine a **un solo pico con la masa M**. Se hace con dos picos del peine. La idea es que tienes dos ecuaciones (una por pico) y dos incógnitas (M y z):

- Un pico de m/z = **r₁** con **z₁** cargas cumple: **r₁ · z₁ = M + z₁ · m<sub>p</sub>**, donde m<sub>p</sub> ≈ 1,007 Da es la masa del protón.
- Un pico **j posiciones a su derecha** tiene **z₁ − j** cargas y m/z = **r₂**: **r₂ · (z₁ − j) = M + (z₁ − j) · m<sub>p</sub>**.

Restando una ecuación de la otra y despejando:

<div class="idea" markdown="1">
**z₁ = j · (r₂ − m<sub>p</sub>) / (r₂ − r₁)**  y después  **M = z₁ · (r₁ − m<sub>p</sub>)**

Para dos picos **vecinos**, j = 1. r₁ es el de **menor** m/z (más cargas).
</div>

**Ejemplo resuelto** con la figura de arriba. Dos picos vecinos: r₁ = 1211,79 y r₂ = 1304,94.

1. z₁ = (1304,94 − 1,007) / (1304,94 − 1211,79) = 1303,93 / 93,15 = **14,0** → el pico r₁ tiene **14 cargas** y r₂ tiene 13.
2. M = 14 × (1211,79 − 1,007) = 14 × 1210,78 = **16 951 Da** (≈ 17 kDa: es la masa de la apomioglobina de caballo).

**Truco para comprobar:** z tiene que salir un **número entero**. Si te sale 13,6, te has equivocado de pico o en las cuentas.

[[IMG img/emm02/c2_d36.jpg 80%]]

<p class="cap">Una mezcla de citocromo c y glucagón por ESI. Arriba, el espectro en m/z: los picos 8⁺ a 16⁺ son del citocromo c y los 3⁺ y 4⁺, del glucagón. Abajo, tras deconvolucionar, cada proteína da un solo pico con su masa: el glucagón (péptido de 29 residuos, verde) a 3 483 Da y el citocromo c a 12 355 Da.</p>

### Fundamento para ponerlo en el examen

> **Fundamento del ESI-MS.** En la ionización por **electrospray (ESI)**, la proteína **en disolución** sale por una aguja sometida a **varios kV** y forma un **spray de gotitas cargadas**. Al evaporarse el disolvente, cada gota **encoge** hasta que la **repulsión entre sus cargas supera a la tensión superficial** y se rompe en gotas más pequeñas, hasta liberar iones de la proteína con **muchas cargas**, **[M+zH]<sup>z+</sup>**. Es una ionización **suave** y, como trabaja en líquido, se acopla a una **HPLC (LC-MS)**. Como cada molécula puede llevar un número distinto de protones, la proteína aparece como una **envolvente de cargas**: un pico por cada estado de carga, con **menor m/z cuantas más cargas**. Con **dos picos vecinos** (r₁ < r₂) se plantea un sistema de dos ecuaciones, r·z = M + z·m<sub>p</sub>, y se despejan la carga, **z₁ = (r₂ − m<sub>p</sub>)/(r₂ − r₁)**, y la masa, **M = z₁·(r₁ − m<sub>p</sub>)**. Es la **deconvolución**, que convierte la envolvente en un solo pico con la masa de la proteína.

### Qué verás según cómo esté la proteína

Espectros ya **deconvolucionados**: en el eje X está la **masa** (no m/z). La comparación siempre es con la **masa calculada** con la secuencia, o con la proteína silvestre medida igual.

[[IMG img/emm02/c2_ms_casos1.jpg 92%]]

<p class="cap">Casos 1 y 2: KRAS (PDB 6OIM) y citocromo c silvestre y mutante (PDB 1HRC).</p>

1. **Un pico en la masa calculada:** es la proteína que querías, entera y sin modificaciones.
2. **El pico se desplaza unas decenas de Da:** ha cambiado un aminoácido (una mutación) o hay una modificación. La diferencia de masa dice cuál.

[[IMG img/emm02/c2_ms_casos2.jpg 92%]]

<p class="cap">Casos 3 y 4: KRAS con sotorasib unido de forma covalente (rojo) y con un ligando no covalente (azul); el ligando, en verde.</p>

3. **Un pico que pesa lo que la proteína más el ligando:** el ligando está unido **covalentemente**, porque aguanta la ionización y las condiciones desnaturalizantes.
4. **Solo el pico de la proteína aunque el ligando estuviera unido:** en condiciones desnaturalizantes, lo **no covalente** se suelta. Que no se vea no quiere decir que no se una.

[[IMG img/emm02/c2_ms_casos3.jpg 92%]]

<p class="cap">Casos 5 y 6: mezcla de KRAS libre y con ligando; citocromo c y un dímero de dos cadenas unidas.</p>

5. **Dos picos, sin y con el ligando (o la modificación):** solo **una parte** de la proteína ha reaccionado. La altura de cada pico da una idea de cuánto hay de cada una.
6. **Un pico al doble de la masa:** dos cadenas **unidas covalentemente** (por ejemplo, por un puente disulfuro).

**Cómo te lo pueden preguntar:** «¿se ha obtenido la proteína correcta / los mutantes?» (casos 1 y 2: resta masas); «¿se une el compuesto covalentemente?» (casos 3 y 4); «¿qué porcentaje ha reaccionado?» (caso 5); «¿por qué sale un pico al doble?» (caso 6).

### Controles

**Para qué sirven.** En la espectrometría de masas, todo se decide **comparando masas**, así que los controles son las referencias con las que comparas. Bastan dos.

[[IMG img/emm02/c2_ctrl_ms_casos.jpg 92%]]

<p class="cap">KRAS (PDB 6OIM) sin tratar y con el sotorasib unido (verde).</p>

**Control 1 · Medir la proteína sin tratar.**

- **El problema:** un pico solo no dice si la proteína ha cambiado.
- **Qué haces:** mides igual, el mismo día y en las mismas condiciones, la proteína **sin el tratamiento** (sin el ligando, sin la mutación…).
- **Qué ves:** la **diferencia de masa** entre las dos es lo que se ha añadido o cambiado (aquí, +561 Da, lo que pesa el ligando).

**Control 2 · Comparar con la masa de la secuencia.**

- **El problema:** tienes que saber si lo que mides es la proteína que querías, entera.
- **Qué haces:** calculas la masa a partir de su **secuencia de aminoácidos** (con un programa) y la comparas con la medida.
- **Qué ves:** si coinciden, es la proteína correcta y entera. Si no, la diferencia te dice qué le pasa: le falta un trozo, tiene una modificación…

## 3.7 Huella peptídica (basta con la idea) <span class="nx">· no ha caído</span>

Para **identificar** una proteína (por ejemplo, una banda de un gel que no sabes qué es) se usa la **huella peptídica**. Se **digiere** con una enzima que corta en sitios conocidos, se miden las masas de los **péptidos** por MS y se buscan en una base de datos: cada proteína da un conjunto de masas de péptidos característico, como una huella dactilar. La enzima típica es la **tripsina**, que corta **después de Lys (K) y Arg (R)**, **salvo si el siguiente residuo es Pro**. Hay otras enzimas (Arg-C, Asp-N, quimotripsina, CNBr…), pero no hace falta memorizarlas.


[[IMG img/emm02/c2_huella.jpg 100%]]

<p class="cap">Huella peptídica de la ubiquitina. Arriba, su secuencia: la tripsina corta después de cada K y R, y cada trozo (péptido) va de un color. En el centro, el espectro: cada péptido da un pico con su masa [M+H]⁺, del mismo color. Abajo, la ubiquitina en 3D con cada péptido coloreado igual, para ver de qué parte de la proteína sale cada pico.</p>

# 4.Oligomerización y agregación <span class="ex">· ha caído en examen</span>

## 4.1 No es lo mismo

Las dos cosas significan «varias cadenas juntas», pero son muy distintas:

- Un **oligómero** es parte del **estado nativo**: un **número fijo** de subunidades unidas por **contactos específicos**, como la hemoglobina (tetrámero). Todas las partículas son iguales (**monodisperso**) y es funcional.
- Un **agregado** suele deberse a la **desnaturalización**: las cadenas desplegadas exponen sus zonas **hidrofóbicas**, que se pegan unas con otras sin orden, igual que en el efecto hidrofóbico del Tema 1. Salen grumos de **todos los tamaños** (**polidisperso**), sin función y, muchas veces, **irreversibles**.

[[IMG img/emm02/c2_olig_agreg.jpg 92%]]

<p class="cap">Izquierda: la hemoglobina (PDB 4HHB), dos cadenas α y dos β (verde oscuro y claro), siempre 4 y siempre unidas por los mismos contactos. Derecha: un agregado, varias cadenas desplegadas (cada una de un rojo) enredadas al azar.</p>

¿Por qué importa en el examen? Porque **un agregado estropea casi cualquier medida**. Dispersa la luz (falsea la absorbancia, la fluorescencia y el CD) y la agregación es un proceso **irreversible**, así que en un experimento de **desnaturalización** ya no hay equilibrio entre plegada y desplegada, y **la Tm que calcules no vale**. Es exactamente lo que pasa en Diciembre 2019 (EX-2).

**Métodos**: espectro **UV-Vis**, **filtración en gel (SEC)**, **electroforesis nativa**, **dispersión de luz (DLS, MALS)** y **ultracentrifugación analítica (AUC)**. **SEC-MALS, AUC y SANS** son las que dan a la vez separación, número de especies, **masas** y **forma** (el SANS también la estructura).

[[IMG img/emm02/d19.jpg 55%]]

## 4.2 UV-Vis: la forma más barata de ver agregados <span class="nx">· no ha caído</span>

Una proteína **solo absorbe por debajo de unos 300 nm** (el pico de 280 nm es de los Trp y Tyr). Por encima de **320 nm** la absorbancia **debería ser cero**. Si hay agregados, la luz choca con esas partículas grandes y **se desvía** (**dispersión**, *scattering*). Al detector le llega menos luz, y el aparato lo interpreta como absorbancia. Por eso, con agregados, el espectro tiene una **«línea base» que sube hacia las λ cortas**, porque la dispersión de partículas pequeñas frente a λ es **∝ 1/λ⁴** (dispersión de Rayleigh: por la misma razón el cielo es azul), y **no llega a cero a 320–400 nm**.

[[IMG img/emm02/c2_uv_agreg.jpg 90%]]

Un ejemplo son los anticuerpos monoclonales estresados por calor o por congelación: las muestras estresadas tienen la línea base levantada. En el recuadro pequeño de la figura se representa en **escala log-log**, donde la dispersión se ve como una recta. La pendiente es −4 para partículas pequeñas y menos negativa si son más grandes.

[[IMG img/emm02/c2_d21.jpg 75%]]

<p class="cap">Debajo, lo que hay en cada muestra del anticuerpo (IgG): en el control, anticuerpos sueltos (verde) y la línea base a cero; cuanto más tiempo a 65 °C, más anticuerpos pegados (azul, rojo) y más alta la línea base por encima de 320 nm.</p>

**En la práctica:** si ves absorbancia a 320–350 nm, **centrifuga o filtra** la muestra antes de medir y **no te fíes de la concentración** calculada con A₂₈₀, porque está inflada por la dispersión.

### Fundamento para ponerlo en el examen

> **Fundamento del UV-Vis para detectar agregados.** Una proteína solo **absorbe por debajo de unos 300 nm** (el máximo de 280 nm es de los Trp y las Tyr), de modo que **por encima de 320 nm su absorbancia debería ser nula**. Si hay **agregados**, estas partículas grandes **dispersan la luz**: esa luz no llega al detector y el aparato la registra como una **absorbancia aparente**. El resultado es una **línea base levantada** que crece hacia las longitudes de onda cortas. Por tanto, una **A₃₂₀–₃₄₀ distinta de cero** indica **agregación**, y en ese caso la concentración calculada con la A₂₈₀ está **sobrestimada**: hay que centrifugar o filtrar la muestra.

## 4.3 Dispersión dinámica de luz (DLS) <span class="ex">· ha caído en examen</span>

Es la técnica de este tema que **más sale en el examen**, así que va despacio y en orden. Responde a tres preguntas sobre la muestra:

1. **¿Qué tamaño tienen las partículas?**
2. **¿Son todas del mismo tamaño** (muestra **monodispersa**, homogénea) **o hay de muchos tamaños** (**polidispersa**)?
3. **¿Hay agregados?**

El camino que sigue el aparato para responderlas es siempre el mismo, y cada paso se explica abajo:

**parpadeo de la luz → lo rápido que parpadea (autocorrelación) → lo rápido que se mueven las partículas (D) → su tamaño (r<sub>h</sub>)**

### Paso 1. La luz parpadea porque las partículas se mueven

Se ilumina la muestra con un **láser** y se pone un detector a un lado. Cada partícula (cada proteína) **desvía** un poco de luz hacia el detector: la **dispersa**. Si las partículas estuvieran quietas, al detector le llegaría siempre la misma cantidad de luz.

Pero no están quietas. Las moléculas de agua chocan con ellas sin parar y las empujan al azar de un lado a otro. Es el **movimiento browniano**: el mismo que hace temblar las motas de polvo que se ven flotando en un rayo de sol. Al moverse, la luz que dispersan unas partículas y otras se suma unas veces y se resta otras, así que la intensidad que llega al detector **sube y baja continuamente: parpadea**.

**Lo importante es la velocidad del parpadeo:**

- Las partículas **pequeñas** se mueven **deprisa** (los golpes del agua las lanzan lejos), así que la luz **parpadea rápido**.
- Las partículas **grandes** se mueven **despacio** (los golpes casi no las mueven, como una pelota de playa frente a una canica), así que la luz **parpadea lento**.

[[IMG img/emm02/x_dls.jpg 78% fija]]

Esto es lo que registra el detector en los dos casos:

[[IMG img/emm02/c2_dls_parpadeo.jpg 100%]]

### Paso 2. Medir lo rápido que parpadea: la función de autocorrelación

Mirando la señal de arriba a ojo se ve que una cambia más rápido que la otra, pero hace falta un **número**. Para eso el aparato hace una cosa sencilla: **compara la señal consigo misma un poco más tarde**.

**La idea, con un ejemplo cotidiano.** Imagina que haces una foto de una sala con gente y otra foto un tiempo τ después.

- Si τ es **una décima de segundo**, la gente casi no se ha movido: las dos fotos **se parecen muchísimo**.
- Si τ es **una hora**, todo el mundo se ha cambiado de sitio: las fotos **no se parecen en nada**.
- Si la gente **corre**, las fotos dejan de parecerse **antes** que si la gente **pasea**.

El aparato hace eso con la intensidad de luz: para cada tiempo τ calcula **cuánto se parece la señal a sí misma τ después**. Ese parecido se llama **correlación**: vale un máximo cuando se parecen mucho y **0** cuando no se parecen nada. La gráfica de la correlación frente a τ es la **función de autocorrelación** («auto» porque se compara la señal consigo misma).

[[IMG img/emm02/c2_dls_corr.jpg 72%]]

**Cómo se lee esta gráfica** (es la que suele salir en los papers):

- **Eje x: τ**, el tiempo entre las dos «fotos», en **escala logarítmica** (cada marca es 10 veces la anterior: 1, 10, 100, 1000 µs…), porque hay que abarcar desde microsegundos hasta segundos.
- **Eje y: la correlación** (aparece como g₂(τ) − 1 o «correlation coefficient»).
- **A la izquierda** (τ muy corto) la curva está **arriba**: la señal todavía se parece a sí misma.
- **En algún momento cae**: las partículas ya se han movido y la señal ya no se parece.
- **A la derecha** queda **plana en 0**.
- **Lo que importa es dónde cae.** Si cae **pronto** (más a la izquierda), las partículas se mueven rápido: son **pequeñas**. Si cae **tarde** (más a la derecha), son **grandes**.

**Del tiempo al que cae la curva, el aparato saca el coeficiente de difusión D**, que es la velocidad con la que se mueven las partículas (paso 3).

### Paso 3. De la velocidad al tamaño: Stokes-Einstein

La velocidad con la que una partícula se mueve al azar se mide con el **coeficiente de difusión (D)**. Depende de dos cosas: lo fuerte que la empuja el agua (la temperatura) y lo que le cuesta moverse (su tamaño y lo espeso que es el líquido). Eso lo dice la **ecuación de Stokes-Einstein**:

<div class="idea" markdown="1">
**D = k<sub>B</sub>·T / (6π·η·r<sub>h</sub>)**

- **k<sub>B</sub>·T**: la energía de los golpes del agua (k<sub>B</sub> es la constante de Boltzmann y T la temperatura en kelvin). Más temperatura → golpes más fuertes → se mueve más.
- **η**: la **viscosidad** del líquido, lo espeso que es. En miel, todo se mueve más despacio que en agua.
- **r<sub>h</sub>**: el **radio hidrodinámico**.

**Cuanto más grande es la partícula, menor es D**: se mueve más despacio. El aparato mide D, conoce T y η, y despeja r<sub>h</sub>.
</div>

**Qué es exactamente el radio hidrodinámico.** Una proteína no es una bola perfecta, y además arrastra una capa de agua pegada a su superficie. El r<sub>h</sub> es **el radio de una esfera que se movería igual de rápido** que la proteína, con su capa de agua incluida. Por eso:

- una proteína **globular** tiene un r<sub>h</sub> parecido a su tamaño real (por ejemplo, una proteína de ~15 kDa tiene un r<sub>h</sub> de unos 2 nm, es decir, un diámetro de unos 4 nm);
- una proteína **alargada o desordenada** roza más con el agua y se mueve más despacio, así que da un r<sub>h</sub> **mayor** del que le correspondería por su masa (es la misma trampa que la SEC, apartado 2.1).

Ojo con un detalle de los papers: unos dan el **radio** y otros el **diámetro** (el doble). Mira siempre cuál es antes de comparar.

### Paso 4. De la curva a los tamaños: las dos formas de ajustar

El aparato tiene una curva de autocorrelación y quiere sacar tamaños. Hay dos maneras de hacerlo, según lo que se suponga sobre la muestra.

**Forma 1: ajuste por cumulantes (un solo tamaño medio).** Supone que en la muestra hay **una sola población** de partículas, todas más o menos del mismo tamaño. Ajusta la curva con eso y da **dos números**:

- el **tamaño medio**, llamado **Z-average** (o radio cumulante);
- el **índice de polidispersión (PDI)**, que dice **cómo de distintos entre sí** son los tamaños alrededor de esa media (se explica justo abajo).

Es el resultado que da siempre el aparato por defecto, y **solo es fiable si la muestra es homogénea**. Si hay dos poblaciones (por ejemplo, proteína y agregados), el cumulante da un «tamaño medio» que no es ninguna de las dos, como decir que la altura media de una clase con niños y padres es 1,40 m.

**Forma 2: distribución de tamaños.** No supone nada: busca **qué mezcla de tamaños** explica la curva. El resultado es una gráfica con **uno o varios picos**, uno por cada población (por ejemplo, el monómero a 5 nm y los agregados a 300 nm), con la **proporción** de cada uno. Es la que hay que mirar cuando la muestra **no es homogénea**.

[[IMG img/emm02/c2_cumulantes.jpg 92%]]
<p class="cap">Izquierda: una muestra de proteínas sueltas, todas iguales; el ajuste por cumulantes da un solo pico (un tamaño medio y el PDI). Derecha: la misma proteína con agregados (rojo); el análisis de distribución separa el pico del monómero del de los agregados.</p>

### El índice de polidispersión (PDI)

Ahora que ya sabes de dónde sale: el **PDI** es un número entre **0 y 1** que mide **lo ancha que es la distribución de tamaños** comparada con el tamaño medio. Dicho de otro modo, cuánto se parecen entre sí las partículas.

- **PDI cercano a 0**: todas las partículas miden casi lo mismo. Muestra **monodispersa** (homogénea). Es lo que quieres.
- **PDI alto**: hay partículas de tamaños muy distintos. Muestra **polidispersa**.

Una comparación: en una caja de huevos de la misma talla, el PDI sería casi 0; en una bolsa con canicas, pelotas de tenis y balones, sería alto.

[[IMG img/emm02/c2_pdi.jpg 100%]]

<p class="cap">Debajo de cada intervalo de PDI, cómo es una muestra con ese valor (la misma proteína en todas): todas iguales; casi todas, con algún dímero; una mezcla de monómeros, dímeros y oligómeros; y, por último, de todo, desde monómeros hasta agregados grandes.</p>

**Valores de referencia:** < 0,1 monodispersa; 0,1–0,3 casi monodispersa (aceptable para proteínas); > 0,3 polidispersa; cerca de 1, la muestra no se puede analizar.

**Qué hacer si el PDI sale alto.** Sospecha, por este orden:

- que hay **agregados** (lo más frecuente);
- que conviven **varias especies**, por ejemplo monómero y dímero;
- que la proteína se está **desplegando**: una cadena desplegada adopta muchas formas y la muestra se vuelve más heterogénea (en el ejemplo, la proteína nativa da PDI = 0,17 y la desplegada 0,29);
- que hay **polvo o contaminantes** (ver artefactos, más abajo).

**Ejemplo: cómo leer una gráfica con dos PDI.** Esta gráfica tiene **dos medidas distintas**, una por curva: la proteína **nativa** y **la misma proteína** ya desnaturalizada (con urea o guanidinio, o calentando). Debajo está lo que hay en cada muestra:

[[IMG img/emm02/c2_pdi_natdesp.jpg 82% fija]]

Los dos PDI están por debajo de 0,3, así que **cada muestra, por separado, es aceptablemente homogénea**: hay **una sola población** de partículas, sin agregados (no hay ningún pico a cientos de nm) y el tamaño medio es fiable. Pero la gráfica no está para decir eso, sino para **comparar las dos curvas**, y hay tres cosas que leer:

1. **El pico se desplaza a la derecha** (R<sub>H</sub> de ~3,5 a ~5 nm). La cadena desplegada está **estirada**, ocupa más y se mueve más despacio, así que su radio hidrodinámico es **mayor**, aunque la masa sea la misma.
2. **El pico se ensancha y baja.** Una proteína nativa tiene **una sola forma**, así que todas las moléculas miden casi lo mismo: pico estrecho. Una desplegada no tiene forma fija: cada molécula está en una conformación distinta, unas más estiradas y otras más recogidas, así que hay **más variedad de tamaños**: pico ancho. (El pico es más bajo porque, al ser más ancho, la misma señal se reparte en más tamaños.)
3. **Por eso sube el PDI** (de 0,17 a 0,29): mide justo ese ensanchamiento. Que se acerque a 0,3 dice que la muestra desplegada es **más heterogénea**, no que tenga agregados.

**Conclusión que se escribiría:** las dos muestras son monodispersas y sin agregados; al desplegarse, la proteína **aumenta su R<sub>H</sub>** (se expande) y la muestra se vuelve **más heterogénea en tamaños** (PDI mayor), como se espera de una cadena sin estructura fija. El umbral de 0,3 sirve para decidir si la medida es fiable, **no** para decir si la proteína está plegada.

**¿Y si en una sola muestra solo una parte está desplegada?** Entonces **no salen dos picos**: 3,5 y 5 nm están demasiado cerca para que el DLS los separe (necesita que un tamaño sea unas **3–5 veces** el otro). Sale **un solo pico**, algo desplazado a la derecha, más ancho y con un PDI intermedio. **Dos picos en una misma muestra** quieren decir dos poblaciones de tamaños muy distintos; en una proteína, un segundo pico a decenas o cientos de nm suele ser **agregación**. Antes de afirmarlo, mira la distribución en **número o volumen** (Paso 5): la intensidad exagera tanto lo grande que ese pico puede ser de muy pocos agregados, o incluso de polvo.

[[IMG img/emm02/c2_una_muestra.jpg 96% fija]]

Ojo: el PDI se calcula con el ajuste de cumulantes. Si el PDI es alto, el Z-average **no vale** como tamaño de la proteína: hay que mirar la **distribución**.

### Paso 5. Número, volumen o intensidad: la trampa de las gráficas de DLS

Esto es lo que más se equivoca al leer un DLS, y se pregunta mucho.

**El problema.** Las partículas grandes dispersan **muchísima** más luz que las pequeñas. La intensidad que dispersa una partícula crece con la **sexta potencia** de su diámetro (**∝ d⁶**):

- con el **doble** de diámetro, dispersa 2⁶ = **64 veces** más luz;
- con **10 veces** el diámetro, dispersa 10⁶ = **un millón de veces** más.

Es como intentar contar cuánta gente hay en una habitación por el ruido: una sola persona gritando tapa a cien que susurran.

**La consecuencia.** El aparato mide luz, así que lo que da directamente es una distribución **en intensidad**. Pero se puede recalcular para expresarla de otras dos formas:

- **En intensidad**: cuánta **luz** dispersa cada población. Es lo que mide el aparato.
- **En volumen**: cuánto **volumen** (es decir, cuánta **masa** de proteína) hay en cada población. El volumen crece con d³.
- **En número**: cuántas **partículas** hay de cada tamaño.

**Ejemplo.** Una muestra con **el mismo número** de partículas de **5 nm** y de **50 nm** (diámetro 10 veces mayor):

[[IMG img/emm02/c2_dls_nvi.jpg 100%]]

<p class="cap">Debajo, las dos partículas a la misma escala: una hemoglobina (5 nm, azul; a la izquierda, ampliada) y una partícula de 50 nm (roja) en la que cabrían unas mil hemoglobinas (cada bolita roja tiene su tamaño). Por eso, con el mismo número de cada una, la grande se lleva casi todo el volumen y casi toda la luz.</p>

- **En número**: dos picos iguales (1 : 1), porque hay las mismas.
- **En volumen**: el de 50 nm es **1000 veces** mayor (10³), porque cada una ocupa 1000 veces más.
- **En intensidad**: el de 50 nm es **un millón de veces** mayor (10⁶) y el de 5 nm **ni se ve**.

**Cómo usarlo al interpretar una gráfica:**

1. **Mira primero el título del eje y**: «Intensity», «Volume» o «Number».
2. Si es **en intensidad** y hay un **pico grande de agregados**, eso **no significa que haya muchos agregados**: una cantidad minúscula basta para dominar la señal.
3. Si es **en intensidad** y **casi todo es el pico pequeño**, la muestra está **muy limpia**: si hubiera agregados, aunque fueran pocos, se verían.
4. Para decir **cuánta proteína está agregada**, mira la distribución **en volumen** (o en número).

### La calidad de la medida: amplitud y línea base

Antes de fiarse del tamaño hay que comprobar que la curva de autocorrelación es buena. Se miran dos cosas:

**La amplitud (o intercepto).** Es **la altura de la curva al principio**, a la izquierda, antes de caer. Dice **cuánta señal útil** hay: cuánto parpadea la luz de verdad comparado con el ruido del aparato. En teoría podría valer 1, pero en la práctica la óptica del aparato la rebaja.

- **Entre 0,2 y 0,9** se acepta; lo normal es **0,4–0,8**. Medida buena.
- **Muy baja** (cerca de 0): hay **poca señal**. La muestra está muy **diluida**, o la proteína **emite fluorescencia** (esa luz llega al detector pero no parpadea, y «aplana» la curva).
- **Mayor que 1**: algo **grande entra y sale** del haz de luz (polvo, un agregado enorme), y al pasar da destellos. Se llama «fluctuación del número de partículas».

**La línea base.** Es la **parte final** de la curva, a la derecha. Tiene que quedar **plana y en 0**: a tiempos largos, la señal ya no se parece a sí misma. Si no llega a 0 o se ve irregular, hay partículas muy grandes que se mueven tan despacio que siguen «parecidas» a tiempos largos (agregados) o algo raro en la muestra.

[[IMG img/emm02/c2_d24.jpg 82%]]
<p class="cap">Tipos de curva de autocorrelación y, debajo, lo que hay en la cubeta en cada caso. Rojo: tan pocas partículas que su número en el haz cambia mucho (fluctuación del número: amplitud por encima de 1). Azul: concentración adecuada, medida buena. Verde: demasiadas partículas, la luz rebota en varias antes de salir (dispersión múltiple: amplitud baja). Naranja: una proteína fluorescente (la GFP) emite luz propia que no parpadea con el movimiento (amplitud casi nula).</p>

### Artefactos: cómo se ve cada problema en la curva

Cada problema de la muestra deja una huella reconocible en la curva de autocorrelación (arriba, la curva; debajo, lo que hay en la cubeta; la discontinua azul es una muestra buena):

[[IMG img/emm02/c2_dls_artef.jpg 100%]]

- **Polvo.** Unas pocas motas grandes cruzan el haz de vez en cuando y dan destellos enormes. La curva cae bien pero la **línea base sale irregular, con ruido**, el ajuste es malo y el PDI sale alto. **Solución:** filtrar la muestra y limpiar la cubeta.
- **Burbujas.** Una burbuja es una partícula enorme que dispersa muchísimo y se mueve de forma rara. La curva tiene un **escalón** o una segunda caída, y la intensidad sale anormalmente alta o baja. **Solución:** desgasificar la muestra y no agitarla al cargarla.
- **Agregación y sedimentación.** Los agregados son grandes y lentos, así que la curva tiene una **segunda caída muy tardía** (un **«hombro» alargado** a τ largos) y la **línea base no llega a 0** o no se estabiliza. La intensidad sale alta. Si además los agregados se van al fondo (sedimentan), la señal va cambiando mientras se mide. Es lo importante para el examen: **hombro a tiempos largos = partículas grandes = agregados**.

**Un ejemplo real:** la proteína SET/TAF-1β silvestre da curvas limpias y todas iguales al repetir la medida. El mutante A205C da curvas que no se superponen, y una de ellas con un hombro (una burbuja o un agregado).

[[IMG img/emm02/c2_d29.jpg 75%]]

<p class="cap">Debajo, lo que hay en cada muestra: en el silvestre, solo dímeros de SET sueltos (morado), y por eso todas las repeticiones caen igual; en el A205C, además, una burbuja (o un agregado), que da la curva con hombro.</p>

### Fundamento para ponerlo en el examen

> **Fundamento del DLS.** La **dispersión dinámica de luz** ilumina la muestra con un **láser** y registra en el tiempo la **intensidad de la luz dispersada**. Por el **movimiento browniano** de las partículas, esa intensidad **fluctúa**, y fluctúa **más deprisa cuanto más pequeñas** son las partículas. La **función de autocorrelación** compara la señal consigo misma a tiempos τ crecientes: **decae antes** con partículas **pequeñas** y más tarde con las **grandes**. De su ajuste se obtiene el **coeficiente de difusión D** y, con la **ecuación de Stokes-Einstein**, **D = k<sub>B</sub>T/(6πηr<sub>h</sub>)**, el **radio hidrodinámico r<sub>h</sub>**: el de una esfera que difundiría igual, incluida su capa de agua. El ajuste por **cumulantes** da el tamaño medio (**Z-average**) y el **índice de polidispersión (PDI, de 0 a 1)**, que indica si la muestra es **monodispersa** (PDI bajo) o **polidispersa**; el ajuste a una **distribución** da las distintas poblaciones. Como la intensidad dispersada crece con **d⁶**, en la distribución **por intensidad** los **agregados destacan** aunque sean muy pocos; las distribuciones **en volumen o en número** reflejan mejor cuánta proteína hay en cada población. Es rápida, no invasiva y muy sensible a la **agregación**.

### Cómo interpretar un DLS en el examen

Siempre los mismos cinco pasos. Las soluciones de los ejercicios van con estos mismos números.

1. **Di qué es:** el DLS mide las fluctuaciones de la luz dispersada por partículas que se mueven por movimiento browniano; con la función de autocorrelación saca el coeficiente de difusión D y, con la ecuación de Stokes-Einstein, el **radio hidrodinámico**.
2. **Mira qué gráfica te dan y cuál es la referencia:**
   - **Curva de autocorrelación**: ¿cae pronto (pequeñas) o tarde (grandes)? ¿Una sola caída limpia o un hombro a τ largos (agregados)? ¿Línea base en 0?
   - **Distribución de tamaños**: ¿un pico o varios? ¿En intensidad, volumen o número?
   - **¿Con qué comparo?** Si hay una muestra de referencia (la proteína sin tratar, el silvestre…), cada muestra se compara con ella.
3. **Compara el tamaño con lo esperado:**
   - Una proteína globular de 10–100 kDa mide **pocos nm** (r<sub>h</sub> de 2–5 nm, d de 4–10 nm).
   - Si sale de **cientos de nm o µm**, son **agregados**.
   - Si sale algo mayor de lo esperado, puede ser un **oligómero** o una proteína **alargada o desordenada**. Un dímero **compacto** mide solo un poco más que el monómero; si mide **casi el doble**, es **alargado**.
   - Un pico **por debajo de 1 nm** es demasiado pequeño para una proteína: es ruido del ajuste o algo del tampón.
4. **Comenta la homogeneidad con el PDI** (no tiene unidades):
   - **< 0,1**: monodispersa, todas iguales.
   - **0,1–0,3**: una sola población, algo ancha; aceptable.
   - **> 0,3**: polidispersa: agregados, varias especies o despliegue.
   - Mírelo **siempre junto al tamaño**: un PDI bajo con un tamaño enorme sigue siendo un agregado.
5. **Fíjate en cómo está ponderada la distribución:**
   - **En intensidad**, las partículas grandes pesan muchísimo (∝ d⁶): un pico de agregados puede dominar la gráfica aunque sean muy pocos.
   - **En número**, pasa lo contrario: pesan más las pequeñas, y los picos salen a tamaños algo menores.

### Qué verás según cómo esté la proteína

Distribuciones de tamaño **en intensidad**, con el diámetro en escala logarítmica. La línea gris marca el tamaño del monómero, que es la referencia. Las proteínas son las de la SEC (cistatina), a la misma escala.

[[IMG img/emm02/c2_dls_casos1.jpg 92%]]

<p class="cap">Casos 1 y 2: monómero y dímero.</p>

1. **Un pico estrecho de pocos nm y PDI bajo:** muestra **monodispersa**, todas las moléculas iguales. Es lo que quieres antes de cualquier experimento.
2. **Un pico algo mayor que el del monómero:** **oligómero**. El DLS no separa monómero y dímero mezclados: sale un solo pico intermedio.

[[IMG img/emm02/c2_dls_casos2.jpg 92%]]

<p class="cap">Casos 3 y 4: unos pocos agregados (marrón) entre muchos monómeros; la proteína desplegada.</p>

3. **Un segundo pico de cientos de nm:** **agregados**. En intensidad parecen la mayoría, pero son muy pocos: lo grande dispersa muchísimo más (∝ d⁶).
4. **Un pico mayor y más ancho que el de la proteína plegada:** la proteína se ha **desplegado**; la cadena abierta ocupa más volumen.

[[IMG img/emm02/c2_dls_casos3.jpg 45%]]

<p class="cap">Caso 5: una mezcla de monómeros, oligómeros y agregados.</p>

5. **Un pico muy ancho y PDI > 0,3:** muestra **polidispersa**, con tamaños de todo tipo. El Z-average no sirve como tamaño de la proteína.

**Cómo te lo pueden preguntar:** «¿está la muestra en condiciones para el experimento?» (caso 1 frente a 3 y 5); «¿qué le pasa a la proteína al calentarla / con el tratamiento?» (casos 2–4, comparando con la referencia); «¿qué significa el PDI?» (casos 1 y 5).

### Controles

**Para qué sirven.** El DLS es muy sensible a lo grande, así que los controles sirven para que unas pocas partículas grandes no te engañen. Bastan dos.

[[IMG img/emm02/c2_ctrl_dls_casos.jpg 92%]]

<p class="cap">Cistatina (PDB 3GAX) y unos agregados (marrón).</p>

**Control 1 · Filtrar o centrifugar la muestra.**

- **El problema:** unas pocas motas de **polvo** dispersan muchísima luz y dan un pico enorme de micras que no es la proteína.
- **Qué haces:** **filtras** (o centrifugas) la muestra y el tampón antes de medir, y mides también **el tampón solo**.
- **Qué ves:** el pico del polvo **desaparece** al filtrar; el que queda, de pocos nm, es la proteína.

**Control 2 · Mirar la distribución en número.**

- **El problema:** en **intensidad**, unos pocos agregados parecen la mayoría, porque lo grande dispersa muchísimo más.
- **Qué haces:** pides al programa la distribución **en número** (cuántas partículas hay de cada tamaño).
- **Qué ves:** si en número casi todo es monómero, los agregados son **muy pocos** y la muestra sirve.

## 4.4 SEC-MALS: la masa absoluta <span class="nx">· no ha caído</span>

El **MALS** (*Multi-Angle Light Scattering*, dispersión de luz **estática** multiángulo) mide **cuánta luz** se dispersa (no cómo parpadea, que es lo del DLS) **a varios ángulos**. Para partículas del tamaño de una proteína, **la intensidad dispersada es proporcional a la masa molar × la concentración**. Si además sabes la concentración (con un detector de **índice de refracción** o de UV), sacas la **masa molar absoluta**, **sin patrones y sin suponer ninguna forma**.

[[IMG img/emm02/f_mals.jpg 92%]]

<p class="cap">Dibujo propio del montaje. La muestra sale de la columna y pasa por tres detectores seguidos: el UV (o el de índice de refracción, RI) dice cuánta proteína hay en cada gota (c), y el MALS dice cuánta luz dispersa. Dividiendo una cosa entre la otra sale la masa de lo que está pasando en ese momento.</p>

Si se pone el MALS **a la salida de una SEC (SEC-MALS)**: la SEC **separa** las especies y el MALS **da la masa de cada pico**. Se representa la masa molar calculada en cada punto del pico:

**Ojo, la gráfica tiene dos ejes Y y cada cosa se lee en el suyo.** La **curva gris** es la señal de concentración (índice de refracción o UV) y se lee en el eje **izquierdo**: dice **cuánta proteína** sale en cada momento. Los **puntos de color** son la masa que calcula el MALS y se leen en el eje **derecho**, en kDa: dicen **cuánto pesa** lo que sale en ese momento. Por eso los puntos del dímero quedan **por encima** de su pico: su pico es más bajo porque hay **menos** dímero, pero cada dímero **pesa más** (93 kDa) que un monómero (47 kDa). La altura del pico y la altura de los puntos no tienen nada que ver entre sí. Los puntos solo se dibujan donde hay pico, porque sin proteína no hay masa que calcular.

[[IMG img/emm02/c2_secmals.jpg 90%]]

<p class="cap">SEC-MALS de la enolasa. Debajo de cada pico, la especie que sale: primero el dímero (93 kDa, dos cadenas en rojo y rosa), por ser más grande; después el monómero (47 kDa, azul). La línea de puntos de cada pico es la masa que calcula el MALS: plana, porque cada pico tiene una sola especie.</p>

- Una **línea plana** sobre un pico → todas las moléculas de ese pico pesan lo mismo (**homogéneo**).
- Una línea **inclinada** → mezcla de especies que no se han separado bien (por ejemplo, monómero y dímero en equilibrio rápido).

**Ejemplo** (Folta-Stogniew y Williams 1999) es la **enolasa de levadura**, que pesa unos 47 kDa por subunidad. **Con Mg²⁺** la masa promedio es **91,8 kDa** → es un **dímero**. **Con EDTA** (que secuestra el Mg²⁺) baja a **82,6 kDa** → parte de los dímeros **se disocian**: es una mezcla de dímero y monómero, y la masa promedio queda entre las dos. Conclusión: **el Mg²⁺ estabiliza el dímero**.

[[IMG img/emm02/c2_d37.jpg 75%]]

<p class="cap">Debajo, lo que hay en cada muestra: con Mg²⁺ (esferas verdes), solo dímeros de enolasa; con EDTA, dímeros y monómeros sueltos, y por eso la masa media baja.</p>

**Por qué es tan útil en el examen:** es la respuesta a casi todos los «¿qué experimento harías para confirmar el estado de oligomerización?». La SEC sola depende de la forma; el SEC-MALS no.

### Fundamento para ponerlo en el examen

> **Fundamento del SEC-MALS.** El **MALS** (dispersión de luz **estática** multiángulo) mide **cuánta luz dispersa** la muestra a varios ángulos. Para partículas del tamaño de una proteína, esa intensidad es **proporcional a la masa molar por la concentración**; midiendo la concentración con un detector de **índice de refracción** o de **UV**, se obtiene la **masa molar absoluta**, **sin patrones y sin suponer ninguna forma**. Acoplado a la salida de una **SEC**, la columna **separa** las especies y el MALS da la **masa de cada pico**. Una **línea de masa plana** sobre un pico indica una especie **homogénea**; una línea **inclinada**, una **mezcla** sin separar (por ejemplo, monómero y dímero en equilibrio). Es la técnica de referencia para determinar el **estado de oligomerización**, porque no depende de la forma como la SEC sola.

## 4.5 Ultracentrifugación analítica (AUC): solo la idea <span class="nx">· no ha caído</span>

Se centrifuga la muestra a velocidades enormes y se sigue con un sistema óptico **cómo se va al fondo** la proteína. Compiten dos cosas: la **fuerza centrífuga**, que la empuja al fondo, y la **difusión**, que tiende a repartirla por todo el tubo.

[[IMG img/emm02/x_auc.jpg 78% fija]]

- **Velocidad de sedimentación** (muy rápido, ≈ 50 000 rpm): se mide lo rápido que avanza la proteína hacia el fondo. Eso da el **coeficiente de sedimentación (s)**, que depende de la **masa y de la forma**. Sirve para **contar especies** (monómero, dímero, agregados): el programa da una gráfica **c(s)** con un pico por especie.
- **Equilibrio de sedimentación** (despacio, horas): la proteína deja de moverse y queda un gradiente que depende **solo de la masa**. Da la **masa absoluta**.

Su ventaja es que trabaja en disolución, sin columna, así que ve los equilibrios monómero ⇄ dímero tal como están: si el equilibrio es rápido, en vez de dos picos sale **un pico ancho en medio** que se mueve al cambiar la concentración.

[[IMG img/emm02/c2_auc.jpg 82%]]
<p class="cap">c(s) de una proteína que forma dímeros (aquí, la enolasa). Si monómero y dímero no se interconvierten (negro), salen dos picos: el monómero, más pequeño, sedimenta más despacio (S menor). Si se unen y separan muy rápido (rojo, ⇌), cada molécula pasa parte del tiempo de monómero y parte de dímero y sale un pico ancho en medio.</p>

### Fundamento para ponerlo en el examen

> **Fundamento de la AUC.** La **ultracentrifugación analítica** centrifuga la muestra a velocidades muy altas y sigue con un sistema óptico **cómo sedimenta** la proteína, resultado de la competencia entre la **fuerza centrífuga**, que la lleva al fondo, y la **difusión**, que la reparte por el tubo. En **velocidad de sedimentación** se mide lo rápido que avanza la frontera y se obtiene el **coeficiente de sedimentación (s)**, que depende de la **masa y de la forma**; la distribución **c(s)** da un pico por especie (monómero, dímero, agregados). En **equilibrio de sedimentación**, a menor velocidad, se forma un gradiente estable que depende **solo de la masa** y da la **masa absoluta**. Trabaja **en disolución y sin columna**, por lo que ve los equilibrios de asociación tal como están.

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
| ¿Es homogénea? | **DLS** (PDI) | PDI < 0,1 mono; 0,1–0,3 aceptable; > 0,3 poli | |
| ¿Masa absoluta de cada especie? | **SEC-MALS**, **AUC** (equilibrio) | M sin suponer forma | |

# 6.Ejercicios propuestos: papers reales, formato de examen

Están escritos **como las preguntas de examen**: un grupo de investigadores, un experimento, la figura original del paper y dos o tres preguntas. **Las figuras solo tienen lo que se ha explicado en este tema** (se han recortado los paneles de otras técnicas), y todo se resuelve con los pasos de la teoría: los de la SEC (apartado 2.3), los del MALDI y el ESI (apartado 3) y los del DLS (apartado 4.3). Las soluciones están en el apartado 7, con esos mismos pasos. Hazlos antes que los de examen.

##### P1 · Citocromo c acetil-mimético: MALDI-TOF

<div class="enun" markdown="1">
El citocromo c (Cc) humano se acetila en las células en dos lisinas, **Lys8** y **Lys53**. Un grupo de investigadores quiere estudiar el efecto de esta modificación. Para imitar la acetilación, sustituyen cada lisina por **glutamina** (K8Q, K53Q) y, como control, por **alanina** (K8A, K53A). Antes de estudiar las proteínas comprueban su identidad y su estado, con los resultados de la figura: (A) espectros de masas, normalizados, de la proteína silvestre (WT) y de los mutantes; (B) espectros de absorción visible de las formas oxidada (línea discontinua) y reducida (línea continua); el panel B se interpreta en el Tema 3, aquí solo se usa el A.
</div>

[[IMG img/emm02/pr_cc_maldi.jpg 80% fija]]
<p class="cap src">Figura original: Márquez <i>et al.</i> (2021) <i>FEBS Open Bio</i> 11, 3304, Fig. 3 (CC BY).</p>

<div class="enun" markdown="1">
**a)** Indique qué técnica se ha utilizado en el panel A, describa brevemente su fundamento e interprete el resultado. ¿Permite confirmar que se han obtenido los cuatro mutantes? **(1,25 puntos)**

**b)** ¿Qué experimento haría para confirmar en qué posición está cada mutación? **(0,75 puntos)**
</div>

*Paper:* Márquez, I. *et al.* (2021) «Structural and functional insights into lysine acetylation of cytochrome c using mimetic point mutants». *FEBS Open Bio* 11, 3304–3323. DOI 10.1002/2211-5463.13284.

##### P2 · Porfobilinógeno desaminasa: intermedios de reacción por ESI-MS

<div class="enun" markdown="1">
La **porfobilinógeno desaminasa (PBGD)** humana es una enzima de la síntesis del hemo. Antes de trabajar une a su Cys261 un **cofactor** formado por dos anillos de pirrol, y después va añadiendo, uno a uno, anillos de su **sustrato** (el porfobilinógeno) a esa cadena. Los intermedios se llaman **E<sub>apo</sub>** (sin cofactor), **E<sub>holo</sub>** (con el cofactor) y **ES, ES<sub>2</sub> y ES<sub>3</sub>** (con 1, 2 y 3 anillos de sustrato). En pacientes con porfiria aguda intermitente se han encontrado las mutaciones **R167W** y **R173W**. Un grupo de investigadores analiza la enzima silvestre y los dos mutantes por espectrometría de masas, en **condiciones desnaturalizantes**:
</div>

[[IMG img/emm02/pr_pbgd_esi.jpg 84% fija]]
<p class="cap src">Figura original: Bustad <i>et al.</i> (2021) <i>iScience</i> 24, 102152, Fig. 2 (CC BY).</p>

<div class="enun" markdown="1">
**a)** Indique qué técnica se ha utilizado y describa brevemente su fundamento. ¿Por qué en el panel A hay tantos picos? Con dos picos vecinos del panel A, estime la masa de la proteína y compárela con la de los paneles B–D. **(1,25 puntos)**

**b)** Interprete los paneles B–D. ¿A qué corresponde la diferencia de masa entre picos consecutivos? ¿Qué efecto tiene cada mutación? **(1,25 puntos)**

**c)** ¿Qué indica que, en condiciones desnaturalizantes, se sigan viendo el cofactor y los anillos de sustrato unidos a la proteína? **(0,5 puntos)**
</div>

*Paper:* Bustad, H. J. *et al.* (2021) «Characterization of porphobilinogen deaminase mutants reveals that arginine-173 is crucial for polypyrrole elongation mechanism». *iScience* 24, 102152. DOI 10.1016/j.isci.2021.102152.

##### P3 · CD2AP: tamaño por DLS

<div class="enun" markdown="1">
**CD2AP** es una proteína de los podocitos del riñón que tiende a formar oligómeros. La mutación **K301M** se ha encontrado en pacientes con síndrome nefrótico. Para saber si la mutación cambia el tamaño de la proteína, un grupo de investigadores mide por **DLS** la proteína silvestre (A) y el mutante (B). La figura muestra la distribución de radios ponderada por **intensidad**.
</div>

[[IMG img/emm02/pr_cd2ap_ab.jpg 92% fija]]
<p class="cap src">Figura original: Qadri <i>et al.</i> (2026) <i>Biosci. Rep.</i> 46, BSR20260426, Fig. 4A–B (CC BY).</p>

<div class="enun" markdown="1">
**a)** Describa brevemente el fundamento del DLS. **(0,75 puntos)**

**b)** Interprete la figura. ¿Cuántas poblaciones hay y qué son? ¿En cuál está la mayor parte de la proteína? ¿Afecta la mutación al tamaño? **(1,25 puntos)**
</div>

*Paper:* Qadri, S. *et al.* (2026) «The K301M mutation impairs the structure and oligomerization of CD2AP: consequences for nephrotic syndrome». *Biosci. Rep.* 46, BSR20260426. DOI 10.1042/BSR20260426.

##### P4 · CysHv: una cistatina que dimeriza (SEC y SDS-PAGE)

<div class="enun" markdown="1">
Las **cistatinas** son inhibidores de proteasas. Un grupo de investigadores purifica **CysHv**, una cistatina de sanguijuela de **12,3 kDa**, como **monómero**. Al guardarla pierde actividad, así que estudian si cambia su estado de oligomerización:
- (A) **SEC** de la proteína tras 72 h a 0 °C o a 37 °C. Arriba, los volúmenes de elución de los patrones (en kDa).
- (B) **SDS-PAGE** de muestras a tres concentraciones incubadas 72 h a 0 °C o 37 °C, en condiciones **reductoras** y **no reductoras**.
</div>

[[IMG img/emm02/pr_cyshv_ac.jpg 86% fija]]
<p class="cap src">Figura original: Fessel <i>et al.</i> (2026) <i>Toxins</i> 18, 300, Fig. 2A y 2C (CC BY; recortados los demás paneles).</p>

<div class="enun" markdown="1">
**a)** Explique el fundamento de la SEC e interprete el panel A. ¿Qué especies hay en cada muestra? **(1 punto)**

**b)** Interprete el panel B. ¿Está el dímero unido por puentes disulfuro entre las dos cadenas? **(1 punto)**
</div>

*Paper:* Fessel, M. R. *et al.* (2026) «Environment-dependent dimerization as a functional switch in leech cystatin CysHv». *Toxins* 18, 300. DOI 10.3390/toxins18070300.

##### P5 · Anticuerpo IgE terapéutico: estabilidad por DLS

<div class="enun" markdown="1">
**MOv18 IgE** es un anticuerpo terapéutico contra el cáncer. Para comprobar su estabilidad, un grupo de investigadores somete la formulación a **calor** (56 °C durante 24 h; 80 °C durante 15 min) o a un ciclo de **congelación-descongelación (FT)**, y mide las muestras por **DLS**: (c) distribución de diámetros ponderada por intensidad, con el valor de cada pico; (d) **Z-average** (barras) y **PDI** (puntos azules). *Baseline* es el anticuerpo sin tratar.
</div>

[[IMG img/emm02/pr_ige_cd.jpg 62% fija]]
<p class="cap src">Figura original: Considine <i>et al.</i> (2025) <i>mAbs</i> 17, 2512211, Fig. 6c–d (CC BY).</p>

<div class="enun" markdown="1">
**a)** Describa el fundamento del DLS y explique qué son el Z-average y el PDI. **(0,75 puntos)**

**b)** Interprete la figura. ¿Qué le ocurre al anticuerpo con cada tratamiento? **(1,25 puntos)**
</div>

*Paper:* Considine, A. *et al.* (2025) «Assessment of biophysical properties of the first-in-class anti-cancer IgE antibody drug MOv18 IgE demonstrates monomeric purity and stability». *mAbs* 17, 2512211. DOI 10.1080/19420862.2025.2512211.

# 7.Soluciones de los ejercicios propuestos

### P1 · Citocromo c acetil-mimético

[[IMG img/emm02/c2_p1.jpg 80%]]
<p class="cap">Debajo, cada proteína del panel A, con el número de su pico (citocromo c humano, PDB 3ZCF, con su hemo y, en amarillo, el residuo 8 o 53). Cambiar Lys por Ala quita 57 Da; cambiarla por Gln no cambia la masa, y por eso el WT, K8Q y K53Q salen en el mismo sitio.</p>

> **a) Respuesta de 10.** Es **MALDI-TOF**. La proteína se cocristaliza con una **matriz** que absorbe el láser. Al disparar, la matriz se vaporiza, arrastra a la proteína a fase gas y le cede un protón: sale casi siempre como **[M+H]⁺**, con **una sola carga**. El **TOF** separa los iones por su tiempo de vuelo (los más pesados tardan más), así que cada proteína da **un pico principal a m/z ≈ M**. La masa incluye el **hemo**, que en los citocromos c va unido **covalentemente** a dos Cys. El WT, K8Q y K53Q dan **≈ 12 237 Da**, y K8A y K53A, **≈ 12 177–12 180 Da**. Cambiar una **Lys por Ala** quita ≈ **57–60 Da**: se le quita casi toda la cadena lateral, y el MALDI lo detecta. Cambiar una **Lys por Gln** no cambia la masa que se mide: las dos cadenas laterales pesan casi lo mismo, así que esos mutantes salen en el mismo sitio que el WT. Por tanto, el MALDI confirma que se han obtenido los mutantes K→A (pero no distingue K8A de K53A, que pierden lo mismo) y **no sirve** para los K→Q.

El pie de figura dice 12 235 y 12 179 Da, y los rótulos del panel, 12 237 y 12 177–12 180 Da: es la misma medida con ± 2 Da.

> **b) Respuesta de 10.** Una **huella peptídica**: se corta la banda de la proteína del gel, se **digiere con tripsina** y se miden las masas de los **péptidos**. La tripsina corta detrás de cada **Lys** y **Arg**. Si la Lys8 o la Lys53 se ha cambiado por Ala o por Gln, la tripsina **ya no corta ahí**, y el péptido de esa zona sale **más largo** que en el WT: así se sabe **en qué posición** está la mutación. Además, ese péptido es pequeño, así que con él sí se distingue Ala de Gln.

### P2 · PBGD por ESI-MS

[[IMG img/emm02/c2_pbgd.jpg 70%]]
<p class="cap">Debajo, la enzima en cada estado, con el número de su pico (PBGD humana: E<sub>apo</sub> y E<sub>holo</sub>, PDB 7AAJ; ES<sub>2</sub> del mutante R173W, PDB 7AAK). La Cys261, en amarillo; el cofactor, en marrón; los anillos de sustrato, en verde; el Trp173 del mutante, en rojo.</p>

> **a) Respuesta de 10.** Es **ESI-MS**. La muestra en disolución sale por un capilar a varios kV y forma **gotas cargadas**; al evaporarse el disolvente, las gotas se rompen y quedan iones con **muchos protones**, [M+zH]<sup>z+</sup>. Como cada molécula puede llevar un número distinto de protones, **la misma proteína da un peine de picos**, uno por cada carga (panel A: de 18+ a 40+). Los de la izquierda tienen más carga. La **deconvolución** usa dos picos vecinos para calcular z y M, y convierte el peine en un solo pico de masa M (paneles B–D). Con dos picos vecinos del panel A, **26+ a m/z ≈ 1547** y **25+ a m/z ≈ 1609** (leídos a ojo en el eje): z₁ = (1609 − 1) / (1609 − 1547) = 1608 / 62 ≈ **26** ✓ (coincide con la etiqueta), y M = 26 × (1547 − 1) ≈ **40 200 Da**: unos **40 kDa**, la masa de la enzima de los paneles B–D. Leyendo a ojo no se puede decir de qué intermedio es, porque se diferencian en solo 210 Da: por eso la deconvolución la hace el ordenador con todos los picos del peine, y da los valores exactos de B–D.

> **b) Respuesta de 10.** Restando picos consecutivos de la silvestre (B): E<sub>holo</sub> − E<sub>apo</sub> = 39 891,68 − 39 473,57 = **418 Da**, la masa del **cofactor** (dos anillos); ES − E<sub>holo</sub> = **209 Da**, ES<sub>2</sub> − ES = **210 Da** y ES<sub>3</sub> − ES<sub>2</sub> = **209 Da**: cada intermedio tiene **un anillo de sustrato más**, y cada anillo suma ≈ 210 Da (la mitad que el cofactor, que tiene dos). Así que la ESI separa y pesa **cada paso de la reacción**. En la **silvestre** hay sobre todo E<sub>holo</sub> y ES<sub>2</sub>, y algo de ES<sub>3</sub>: la enzima avanza por todos los pasos. **R167W** (C) tiene los mismos intermedios, pero con **más E<sub>holo</sub>** y menos ES<sub>2</sub>: los primeros pasos van **más lentos**. **R173W** (D) tiene casi solo **ES<sub>2</sub>**, sin ES<sub>3</sub>: se queda **atascada** en ES<sub>2</sub>, así que la Arg173 hace falta para añadir el tercer anillo.

> **c) Respuesta de 10.** En condiciones desnaturalizantes la proteína se despliega y **pierde todo lo que va unido de forma no covalente**. Si el cofactor y los anillos siguen ahí, es que están unidos **covalentemente** (a la Cys261).

Ojo: en el panel C pone «hPGBD» en lugar de «hPBGD»: es una errata.

### P3 · CD2AP

> **a) Respuesta de 10.** (Paso 1.) El **DLS** ilumina la muestra con un láser y mide cómo **fluctúa** la luz dispersada, porque las partículas se mueven por **movimiento browniano**. Con la **función de autocorrelación** se saca el **coeficiente de difusión** (las pequeñas se mueven más rápido) y, con **Stokes-Einstein**, el **radio hidrodinámico**.

> **b) Respuesta de 10.** Con los pasos del DLS:
> 2. **Gráfica y referencia:** distribución de radios **en intensidad**; la referencia es la silvestre (A).
> 3. **Tamaños:** las dos tienen **dos poblaciones**. Una de **≈ 8–10 nm**, de pocos nm: es la proteína (sus oligómeros). Otra de **≈ 60–80 nm**, mucho mayor que una proteína: son **agregados**.
> 5. **Ponderación:** está **en intensidad**, donde lo grande pesa muchísimo (∝ d⁶). El pico grande parece el principal, pero son **muy pocas partículas**: la mayor parte de la proteína está en el pico **pequeño**.
> 4. **PDI:** no lo dan, pero con dos poblaciones la muestra es **polidispersa**.
>
> **Efecto de la mutación:** los dos picos de K301M salen **algo más a la izquierda** que los de la silvestre (≈ 8 frente a ≈ 10 nm, y ≈ 60 frente a ≈ 80 nm): el mutante es **algo más pequeño**, forma oligómeros menores. Además su pico pequeño es más alto, así que tiene relativamente **menos agregados**.

[[IMG img/emm02/c2_p4_dls.jpg 88%]]
<p class="cap">Qué da cada pico del DLS: el pequeño, los oligómeros (la mayoría de la proteína); el grande, unos pocos agregados que, por ser grandes, dispersan casi toda la luz.</p>


### P4 · CysHv

[[IMG img/emm02/c2_p5.jpg 80%]]
<p class="cap">Las dos especies del panel A (cistatina C humana, de la misma familia: monómero, PDB 3GAX; dímero, PDB 1G96).</p>

> **a) Respuesta de 10.** Con los pasos de la SEC:
> 1. **Qué es:** cromatografía **nativa** que separa por **radio hidrodinámico**: lo grande sale antes, lo pequeño después.
> 2. **Gráfica y referencia:** absorbancia frente a volumen, con los patrones arriba (en kDa); la referencia es la muestra a 0 °C.
> 3. **Comparación:** a 0 °C sale un solo pico a **≈ 14,4 mL**, junto al patrón de 13,7 kDa: es el **monómero** (12,3 kDa). A 37 °C, ese pico baja y aparece otro **antes**, a **≈ 11,7 mL**, entre los patrones de 29 y 44 kDa: unos 25 kDa, el doble del monómero, el **dímero**.
> 4. **Picos:** dos picos separados, dos especies.
> 5. **Masa aparente:** la SEC da masa aparente; para confirmarlo se usa la SDS-PAGE (apartado b).
>
> **Conclusión:** a 0 °C solo hay monómero; a 37 °C, parte de la proteína forma **dímeros**.

> **b) Respuesta de 10.** La **SDS-PAGE** desnaturaliza con SDS y separa por **masa de cada cadena**. En condiciones **reductoras** (con DTT o β-mercaptoetanol) se rompen los puentes disulfuro; en **no reductoras**, no.
> - **Reductoras:** una sola banda de ≈ 14 kDa en todas las muestras: es la **cadena** de CysHv.
> - **No reductoras:** casi todo sigue a la altura del monómero, también en las muestras a 37 °C, que en la SEC tenían dímero. Solo a 1,2 g/L aparece una banda **muy débil** hacia 27–30 kDa.
>
> **Conclusión:** si el dímero estuviera unido por puentes S–S, en condiciones no reductoras saldría como una banda fuerte del doble de masa. Como no sale, el SDS lo separa: el dímero es **no covalente**, sin puentes disulfuro entre las cadenas. Solo una parte mínima, a la concentración más alta, lleva un puente disulfuro.


### P5 · IgE por DLS

[[IMG img/emm02/c2_p6.jpg 80%]]
<p class="cap">Lo que hay en cada muestra, con el número de su pico (el anticuerpo se dibuja con la estructura de una IgG, PDB 1IGT, que tiene la misma forma en Y).</p>

> **a) Respuesta de 10.** (Paso 1.) El **DLS** mide las fluctuaciones de la luz dispersada por las partículas que se mueven por **movimiento browniano**. De la **función de autocorrelación** sale el coeficiente de difusión y, con **Stokes-Einstein**, el **diámetro hidrodinámico**. El **Z-average** es el diámetro medio que da el ajuste por cumulantes. El **PDI** (sin unidades) mide lo ancha que es la distribución: < 0,1 monodispersa; 0,1–0,3, una población algo ancha; > 0,3, polidispersa.

> **b) Respuesta de 10.** Con los pasos del DLS:
> 2. **Gráfica y referencia:** distribución en intensidad (c) y Z-average y PDI (d); la referencia es el anticuerpo **sin tratar** (*baseline*), con su pico a **16,5 nm** y Z ≈ 14 nm.
> 3. **Tamaños**, comparados con la referencia:
>    - **56 °C:** el pico pasa a **34,5 nm** y el Z-average a ≈ 29 nm, el **doble**: el anticuerpo se ha **agregado** (oligómeros pequeños).
>    - **80 °C:** pico a **29 nm** y Z ≈ 24 nm: también **agregado**.
>    - **Congelación-descongelación:** pico a **17,5 nm** y Z ≈ 15 nm, casi igual que la referencia: lo **aguanta**.
>    - Los picos de **≈ 1 nm** son demasiado pequeños para una proteína (ruido o tampón), y los de **> 1000 nm**, polvo o agregados enormes.
> 4. **PDI:** las calentadas tienen un PDI **más bajo**, pero eso **no** quiere decir que estén mejor: se mira junto al tamaño, y su tamaño se ha duplicado. Simplemente **todo** el anticuerpo ha crecido a la vez.
> 5. **Ponderación:** en intensidad, los picos de > 1000 nm son muy pocas partículas.
>
> **Conclusión:** el calor agrega el anticuerpo; la congelación-descongelación, no.


# 8.Ejercicios de examen

Aquí están los apartados de examen que **se pueden hacer enteros con este tema**. Las preguntas en las que este tema solo aporta una frase se hacen en el tema de la otra técnica:

- **Diciembre 2019, pregunta 2** (oligomerización de una proteína de membrana: fluorescencia, DSC y DLS) → **Tema 9**, EX-1.
- **PfTMK** (la SEC y la SDS-PAGE solo son un dato para interpretar una ITC) → **Tema 10**, EX-2.

##### EX-1 · Convocatoria anterior

<div class="enun" markdown="1">
Durante la última década se ha avanzado en el conocimiento de las rutas de señalización mediadas por giberelina (GA), en las que están implicado su receptor (**OsGD1**), la proteína DELLA (**SLR1**, inhibidor de OsGD1:GA) y la proteína tipo F-box **GID2**. El equipo de Katoh ha estudiado mediante cromatografía de exclusión molecular (SEC) diversos complejos OsGD1/GA/SLR1 utilizando **diversas construcciones** de las proteínas fusionadas a etiquetas de tiorredoxina (Trx), entre ellas diversas **especies de SLR1 truncadas**.

**i.** Explique muy brevemente el fundamento de la técnica e interprete las gráficas. **(1 puntos)**

**ii.** ¿Qué experimento bioquímico usaría de control para este experimento? **(0.5 puntos)**
</div>

[[IMG img/emm02/ex_slr1_sec.jpg 74%]]
<p class="cap">Figura del examen: cromatogramas de SEC. Arriba, las flechas de los patrones (kDa).</p>

Los apartados **iii y iv** (otra técnica, la ITC) se hacen en el **Tema 10**, EX-3.



**Primero, qué significa cada nombre.** Todas las proteínas llevan pegada la **tiorredoxina (Trx)**, una proteína pequeña que se fusiona como **etiqueta**. Como la llevan todas, no cambia la comparación. Entre paréntesis va **qué trozo de SLR1** lleva cada construcción: el primer y el último residuo, con la letra de su aminoácido y su número en la secuencia. Así:

- **M1-H327** = desde el residuo 1 (una Met) hasta el 327 (una His).
- **M1-A172** = del residuo 1 al 172.
- **M1-E104** = del residuo 1 al 104.
- **M28-A112** = del residuo 28 al 112.

«Truncadas» quiere decir eso: **cortadas**, trozos más cortos de la misma proteína.

Se resuelve con los pasos de la SEC (apartado 2.3).

**Pasos 1 y 2 · Qué es y cómo leer la figura.** Cada fila es un cromatograma: cuánta proteína sale (absorbancia) frente al **volumen de elución**. Arriba están las flechas de los **patrones**: cuanto más a la izquierda sale algo, **más grande** es. La primera fila es **GID1 sola**. Después van **por parejas**: cada trozo de SLR1 **solo** y, debajo, **mezclado con GID1 y giberelina (GA<sub>3</sub>)**.

**Paso 4 · Qué buscas al mezclar.** Si las dos proteínas **se unen**, el complejo es **más grande** que cada una, así que sale **antes** (más a la izquierda), y los picos de las proteínas libres **bajan o desaparecen**. Si **no se unen**, la mezcla da los picos de las dos proteínas solas, **cada uno en su sitio**. Si esos dos picos salen muy cerca, se **solapan** y se ven como un solo pico más ancho.

[[IMG img/emm02/c2_ex2_sec.jpg 74%]]
<p class="cap">La misma figura con lo que hay en cada pico (estructuras de GID1 con giberelina y de un trozo N-terminal de una DELLA unido, PDB 2ZSH; la Trx no se dibuja). La línea verde punteada marca dónde sale GID1 sola; la gris punteada es de la figura original. 1: GID1 sola, o la que sobra en una mezcla. 2: el trozo 28–112 solo. 3: el complejo, un solo pico. 4: SLR1 1–104 y GID1 sin unirse, con sus picos solapados.</p>

**Pasos 3 y 4 · Fila a fila**, comparando con la referencia, GID1 sola (volúmenes leídos de la figura, aproximados):

1. **GID1 sola** sale a **≈ 13,2 mL** (1). Es la referencia: la línea verde.
2. **M1-H327.** Sola sale a ≈ 11,7 mL. En la mezcla, el pico grande sale a ≈ 11,5 mL y en la línea verde queda **un bultito pequeño** (1): es el GID1 que ha sobrado. Casi todo el GID1 **ha salido de su sitio** y ha ido al pico grande → **se une**. El pico se mueve muy poco porque esta SLR1 ya sale muy pronto, junto al patrón de 134 kDa: ahí la columna separa mal y sumarle GID1 apenas cambia dónde sale.
3. **M1-A172.** Sola sale a ≈ 12,5 mL. En la mezcla se adelanta a ≈ 12,3 mL y en la línea verde queda un **hombro** (1), el GID1 que sobra → **se une**.
4. **M1-E104.** Sola sale a ≈ 13,6 mL. En la mezcla (4) sale **un solo pico más ancho**, con el máximo hacia 13,8 mL y un hombro hacia 14,6 mL. **No aparece nada antes del GID1** (a la izquierda de la línea verde): no se ha formado nada más grande que GID1 → **no se une**. GID1 (13,2) y este trozo (13,6) salen tan cerca que sus picos se solapan. Con lo borrosa que es la figura, no se puede afinar más dónde está cada uno.
5. **M28-A112.** Solo sale a ≈ 14,2 mL (2). En la mezcla sale **un único pico** a ≈ 13,2 mL (3) y **no queda nada a 14,2 mL** → **todo el trozo está unido**. El complejo sale casi donde GID1 sola porque el trozo es pequeño comparado con GID1 y apenas cambia el tamaño. La prueba de la unión es que **el pico del trozo solo ha desaparecido**.

**Ojo con la afinidad.** Que en las mezclas con H327 y A172 sobre algo de GID1 **no** quiere decir que se unan peor. No sabemos **cuánto se cargó** de cada proteína: puede que simplemente pusieran **GID1 de más**. Además, en la SEC el complejo se **diluye** y se separa de las proteínas libres mientras baja por la columna. Un complejo débil **se rompería** por el camino, así que uno que llega entero al final es **bastante estable**. Con esta figura solo se puede decir **si se unen o no**, no cuál se une más fuerte. Para medir la afinidad hace falta otra técnica (la ITC del apartado iii).

**Qué trozo hace falta.** Compara las construcciones que se unen con la que no:

- **M28-A112 se une** y no tiene los residuos 1–27 → **los residuos 1–27 no hacen falta**.
- **M1-E104 no se une**, y tiene casi todo ese trozo (del 28 al 104). Lo único que le falta respecto a M28-A112 son los **residuos 105–112** → **esos residuos son imprescindibles**.
- Por tanto, **el trozo 28–112 basta para unirse a GID1 con giberelina**. Por eso los autores lo eligen para el experimento siguiente.

**Paso 5 · Por qué H327 sale tan pronto.** Tiene 327 residuos (unos 36 kDa) más la Trx, unos 50 kDa en total, pero sale junto al patrón de 134 kDa. Es la trampa de la SEC del apartado 2.1: la SEC **mide el tamaño, no la masa**. Una cadena **alargada o poco compacta** ocupa más y sale antes de lo que le tocaría por su masa. Por eso aquí la SEC sirve para ver **si** hay complejo comparando dónde salen los picos, pero no para calcular su masa con los patrones.

> **Respuesta de 10 (i):** La SEC separa las moléculas **nativas** por su **tamaño (radio hidrodinámico)**: las grandes no entran en los poros de la resina y salen a **menor volumen**. Si dos proteínas forman un complejo estable, este sale **antes** que cada una por separado y los picos de las proteínas libres bajan o desaparecen. Con **M1-H327** y **M1-A172**, el pico de SLR1 se adelanta ligeramente y el de GID1 libre casi desaparece (queda un resto pequeño, que puede ser GID1 en exceso): **se forma el complejo GID1/GA/SLR1**. Con **M28-A112**, el pico del trozo libre desaparece y sale un único pico: **todo el trozo forma complejo**. Con **M1-E104** no aparece ningún pico antes que el de GID1, solo los de las dos proteínas libres solapados: **no hay unión**. Por tanto, los residuos 1–27 son prescindibles y los **105–112 son necesarios**: la región **28–112** del extremo N-terminal de SLR1 basta para unirse a GID1:GA. Como la SEC depende de la forma (la SLR1 de 50 kDa sale como una de más de 134 kDa), aquí se usa de forma **cualitativa**: se une o no se une, sin calcular masas ni afinidades.

> **Respuesta de 10 (ii):** Controles necesarios:
>
> - Pasar **Trx sola** mezclada con GID1/GA, para descartar que el desplazamiento se deba a la **etiqueta** y no a SLR1. Todas las proteínas llevan Trx, así que es el control clave.
> - Repetir las mezclas **sin GA**: si la unión depende de la giberelina, no debe formarse el complejo.
> - Analizar las **fracciones** de cada pico por **SDS-PAGE**, para comprobar que el pico del complejo contiene **las dos proteínas** (Trx-GID1 y Trx-SLR1 dan bandas de masas distintas).

