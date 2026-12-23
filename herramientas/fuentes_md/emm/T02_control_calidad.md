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

### ¿Ven lo mismo MALDI y ESI?

No. Como cargan la molécula de forma distinta, **cada fuente ve péptidos distintos**. Lo midieron Nadler *et al.* (2017), el paper de la tabla de la diapositiva T2 p. 7. Digirieron con **tripsina** todas las proteínas de unas células humanas de páncreas (miles a la vez) y midieron los péptidos con cada fuente. De más de 72 000 péptidos, solo el **39 %** salieron con las dos. Hay dos diferencias que se entienden con lo que acabas de ver.

**1. MALDI necesita una arginina.** En MALDI el péptido sale con **una sola carga**: tiene que quedarse con **un protón**, y se lo queda el grupo **más básico** que tenga. La tripsina corta siempre **detrás de una Lys o de una Arg**, así que todos los péptidos acaban en una de las dos. La **Arg** (grupo guanidinio, pK<sub>a</sub> ≈ 12,5) agarra el protón mucho mejor que la Lys (pK<sub>a</sub> ≈ 10,5). En **ESI**, en cambio, la gota reparte **varios protones**, y le basta con cualquier grupo básico.

**La gráfica: cuánto se identifican los péptidos según el aminoácido que llevan.** Un 1 es «lo esperado», según lo abundante que es ese aminoácido; por encima de 1, se identifican más de lo esperado, y por debajo, menos.

[[IMG img/emm02/t2_ms_rk.jpg 58%]]
<p class="cap">Simplificado de la figura 2a de Nadler <i>et al.</i> 2017: solo tres aminoácidos (valores leídos a ojo). La figura entera está en el ejercicio P8.</p>

Cómo se lee: con **MALDI** (naranja), los péptidos con **Arg** se identifican 1,6 veces más de lo esperado, y los de **Lys**, menos (0,8). Con **ESI** (azul) es al revés: la Lys sale bien (1,3) y la Arg, normal. Es justo lo que predice el número de cargas de cada fuente.

**2. MALDI pierde las metioninas oxidadas.** Durante la preparación, la **Met** se oxida con facilidad (Met → Met-sulfóxido, **+16 Da**). Para saber qué péptido es, dentro del espectrómetro se **rompe** y se miden los trozos (**espectro MS/MS**). Cada trozo tiene un aminoácido más que el anterior, así que la distancia entre picos dice la **secuencia**. Con una sola carga (MALDI), la Met oxidada se rompe la primera: pierde una molécula de CH₃SOH (**64 Da**), y el resto del péptido casi no se rompe. ⚠️ El MS/MS y la pérdida de 64 Da no se explicaron en clase.

**La gráfica: espectro de trozos (MS/MS) del mismo péptido con la Met oxidada, con cada fuente.**

[[IMG img/emm02/t2_metox.jpg 100%]]
<p class="cap">Esquema de la fig. 4c de Nadler <i>et al.</i> 2017 con el péptido AVEYLLM(ox)GIPGDR. Las masas de los trozos están calculadas; las alturas son un esquema.</p>

Cómo se lee: en **MALDI** (izquierda) casi todo es **un pico enorme a «precursor − 64»**, y los trozos (b, e y) son diminutos: no se puede leer la secuencia, y el péptido **no se identifica**. En **ESI** (derecha) sale la **escalera completa de trozos**, y la secuencia se lee sin problema.

**Conclusión:** ESI identifica más péptidos (42 % frente a 19 % en la tabla de la diapositiva), pero cada fuente ve algunos que la otra no ve: **son complementarias**, y lo ideal es usar las dos. En la tabla sale también el **GRAVY**, la media del índice de hidropatía del Tema 1 (**positivo = hidrofóbico**); no hace falta memorizarla.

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

En la ultracentrífuga **siempre compiten dos cosas**: la **fuerza centrífuga** empuja la proteína hacia el **fondo**, y la **difusión** tiende a repartirla **igual por todo el tubo**. Según cuál gane, hay dos modos de trabajo.

**Velocidad de sedimentación.** Se centrifuga **muy rápido** (≈ 50 000 rpm): gana la fuerza centrífuga y la proteína se va al fondo. Cada pocos minutos se hace una «foto» de la concentración a lo largo de la celda, y se mide **lo rápido que avanza el frente** de proteína. Esa velocidad da el **coeficiente de sedimentación (s)**, en Svedberg (S). s depende de la **masa y de la forma**: una proteína alargada roza más con el agua y va más despacio.

**La gráfica: perfiles de velocidad de sedimentación.** Cada curva es una foto, de más clara a más oscura según pasa el tiempo.

[[IMG img/emm02/t2_auc_a.jpg 58%]]
<p class="cap">Redibujo cualitativo de Howlett, Minton y Rivas 2006 (la revisión que cita la diapositiva T2 p. 16).</p>

Cómo se lee: a la izquierda del frente ya **no queda proteína**; a la derecha está la **meseta**, que baja un poco con el tiempo porque la celda se ensancha hacia el fondo. El **frente avanza** hacia el fondo, y su velocidad da s. Al fondo del todo se amontona la proteína.

**Equilibrio de sedimentación.** Se centrifuga **despacio** (≈ 8000 rpm) durante horas, hasta que la sedimentación y la difusión **se compensan**. La proteína deja de moverse y queda un **gradiente estable**, con menos proteína arriba y más abajo. Ese gradiente depende **solo de la masa** (la masa «de flotación», corregida por el empuje del agua) y no de la forma, así que da la **masa absoluta**.

**La gráfica: gradientes de equilibrio de tres proteínas de distinta masa.**

[[IMG img/emm02/t2_auc_b.jpg 58%]]
<p class="cap">Redibujo de Howlett <i>et al.</i> 2006; las curvas están calculadas con la ecuación del equilibrio para 30, 65 y 130 kDa a 8000 rpm.</p>

Cómo se lee: cuanto **más pesa**, **más empinada** es la curva (la de 130 kDa se amontona más en el fondo). Todas se cruzan cerca de c₀ porque la proteína no se crea ni se destruye: solo se redistribuye.

[[IMG img/emm02/d31.jpg 49%]]

<p class="cap">Velocidad de sedimentación frente a equilibrio de sedimentación (T2 p. 16).</p>

**Para qué es especialmente bueno: los equilibrios.** Como trabaja en disolución, sin una columna que diluya ni una matriz con la que interaccionar, el AUC puede ver un equilibrio monómero ⇄ dímero **tal como está**. Con la serie de fotos de velocidad, un programa calcula la **distribución c(s)**: cuánta proteína hay con cada valor de s, como un cromatograma sin columna.

**La gráfica: c(s) de una proteína que forma dímeros, en dos casos.**

[[IMG img/emm02/t2_auc_c.jpg 58%]]
<p class="cap">Redibujo cualitativo de Howlett <i>et al.</i> 2006.</p>

Cómo se lee: si el monómero y el dímero **no se interconvierten** (negro), salen **dos picos finos**, uno por especie. Si el equilibrio es **rápido** (rojo), cada molécula pasa muchas veces de monómero a dímero mientras sedimenta, y el aparato ve un **promedio**: un **pico ancho en medio**, que se mueve con la concentración. Es lo mismo que le pasa al SEC-MALS con un equilibrio rápido (apartado 4.4).

**Si te lo preguntan:** «La velocidad de sedimentación da s, que depende de la masa y de la forma, y sirve para contar especies (monómero, dímero, agregados). El equilibrio de sedimentación da la masa absoluta sin suponer una forma. Como trabaja en disolución, sin columna ni matriz, permite estudiar equilibrios reversibles y sacar K<sub>D</sub>.»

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

# 7.Ejercicios propuestos: papers reales, formato de examen

Están escritos **como las preguntas del profesor**: un grupo de investigadores, un experimento, la figura y apartados con su puntuación. Las figuras son las **originales de los papers** (todos de acceso abierto con licencia CC BY, que permite reproducirlas citando la fuente), salvo la del P8, que es de un paper sin acceso abierto y está redibujada. Debajo de cada enunciado está la referencia. Las soluciones están en el apartado 8 y van **como las escribirías en el examen**.

Como en los exámenes, **los papers también tienen errores**. En varios ejercicios hay un apartado que te pide buscarlos: el profesor valora mucho que detectes cuándo los datos no cuadran.

##### P1 · Citocromo c acetil-mimético: MALDI-TOF y espectro visible

<div class="enun" markdown="1">
El citocromo c (Cc) humano se acetila en las células en dos lisinas, **Lys8** y **Lys53**. Un grupo de investigadores quiere estudiar el efecto de esta modificación. Para imitar la acetilación, sustituyen cada lisina por **glutamina** (K8Q, K53Q) y, como control, por **alanina** (K8A, K53A). Antes de estudiar las proteínas comprueban su identidad y su estado, con los resultados de la figura: (A) espectros de masas, normalizados, de la proteína silvestre (WT) y de los mutantes; (B) espectros de absorción visible de las formas oxidada (línea discontinua) y reducida (línea continua).
</div>

[[IMG img/emm02/pr_cc_maldi.jpg 80% fija]]
<p class="cap">Figura original: Márquez <i>et al.</i> (2021) <i>FEBS Open Bio</i> 11, 3304, Fig. 3 (CC BY).</p>

<div class="enun" markdown="1">
**a)** Indique qué técnica se ha utilizado en el panel A, describa brevemente su fundamento e interprete el resultado. ¿Permite confirmar que se han obtenido los cuatro mutantes? (Masas de residuo: Lys 128,17; Gln 128,13; Ala 71,08 Da.) **(1,25 puntos)**

**b)** Para confirmar los mutantes, cortan la banda de la SDS-PAGE, la digieren con **tripsina** y miden los péptidos. Obtienen **AIFIMK (722 Da)** en K8A, **QIFIMK (779 Da)** en K8Q, **KTGQAPGYSYTAANANK (1741 Da)** en K53A y **KTGQAPGYSYTAANQNK (1799 Da)** en K53Q, mientras que la proteína silvestre da el péptido **IFIMK**. Explique por qué este experimento sí permite confirmar qué residuo hay en cada posición. **(1 punto)**

**c)** ¿Qué indica el panel B sobre los mutantes? Si una muestra reducida da A<sub>550</sub> = 0,578 en una cubeta de 1 cm (ε<sub>550</sub> = 28,92 mM⁻¹ cm⁻¹), ¿qué concentración tiene? **(0,75 puntos)**
</div>

*Paper:* Márquez, I. *et al.* (2021) «Structural and functional insights into lysine acetylation of cytochrome c using mimetic point mutants». *FEBS Open Bio* 11, 3304–3323. DOI 10.1002/2211-5463.13284.

##### P2 · BPTI: contar puentes disulfuro con ESI-MS

<div class="enun" markdown="1">
El inhibidor de tripsina pancreático bovino (**BPTI**) es una proteína pequeña con **6 cisteínas** que forman **3 puentes disulfuro** en el estado nativo. Un grupo de investigadores estudia su plegamiento oxidativo y, como control, prepara un doble mutante **C38S/C55S**, que solo puede formar 2 puentes. Miden cada proteína por **ESI-MS** en cuatro estados: **reducida**; **reducida y tratada con iodoacetamida (IAM)** en urea 8 M (la IAM se une a cada –SH libre); **replegada**; y **replegada y tratada con IAM** en urea 8 M. Las masas deconvolucionadas (Da) son:

| | **BPTI silvestre** | **C38S/C55S** |
|---|---|---|
| Reducida | 6649,3 | 6616,4 |
| Reducida + IAM | 6991,5 | 6844,9 |
| Replegada | 6643,0 | 6613,1 |
| Replegada + IAM | 6641,9 | 6611,8 |

**a)** Describa brevemente el fundamento de la técnica. ¿Por qué se dan masas «deconvolucionadas»? **(0,75 puntos)**

**b)** Interprete los resultados: ¿cuántos puentes disulfuro tiene cada proteína replegada y cuántas cisteínas libres tenía cada proteína reducida? Compruebe que la diferencia entre las dos proteínas reducidas se corresponde con la mutación. **(1,5 puntos)**

**c)** ¿Qué demuestra que la masa de las formas replegadas no cambie al tratarlas con IAM? ¿Para qué se añade la urea? **(0,75 puntos)**
</div>

*Paper:* Irvine, A. G. *et al.* (2014) «Protein disulfide-isomerase interacts with a substrate protein at all stages along its folding pathway». *PLoS ONE* 9, e82511 (Tabla 1). DOI 10.1371/journal.pone.0082511. El paper solo da la tabla, así que aquí no hay gráfica.

##### P3 · CNNM4: ¿existe el dímero del cristal en disolución? (SEC-MALS)

<div class="enun" markdown="1">
**CNNM4** es una proteína de membrana implicada en el transporte de Mg²⁺. Un grupo de investigadores resuelve la estructura cristalina de su dominio intracelular **cNMP** y observa que forma un **dímero** (panel A: a la izquierda, el dímero; a la derecha, los residuos de la interfaz). Para saber si ese dímero existe en disolución, analizan por **SEC-MALS** (panel B) el dominio cNMP (izquierda; monómero de 20 936,78 Da) y la región intracelular completa **BAT-cNMP-Ctail** (derecha; monómero de 47 861,17 Da), silvestres (gris) y con la mutación **F631A** (naranja y amarillo), a **1 y a 10 mg/mL**. Las masas medidas son:

| Construcción | 1 mg/mL | 10 mg/mL |
|---|---|---|
| cNMP silvestre | 24 740 ± 60 Da | 33 920 ± 50 Da |
| cNMP F631A | 21 730 ± 50 Da | 26 440 ± 50 Da |
| BAT-cNMP-Ctail silvestre | 51 120 ± 60 Da | 63 610 ± 100 Da |
| BAT-cNMP-Ctail F631A | 49 230 ± 80 Da | 60 920 ± 90 Da |
</div>

[[IMG img/emm02/pr_cnnm4.jpg 80% fija]]
<p class="cap">Figura original: Giménez-Mascarell <i>et al.</i> (2019) <i>Int. J. Mol. Sci.</i> 20, 6279, Fig. 4A–B (CC BY; recortado el panel C, de SAXS, que es del Tema 4). En B, la absorbancia (líneas finas) y la masa medida a lo largo del pico (líneas gruesas, eje derecho). ⚠️ El pie no dice qué línea es cada concentración; por las masas, las continuas son 10 mg/mL y las discontinuas, 1 mg/mL.</p>

<div class="enun" markdown="1">
**a)** Describa brevemente el fundamento de la técnica. ¿Por qué da una masa absoluta y la SEC sola no? **(0,75 puntos)**

**b)** Interprete los resultados del dominio cNMP. Si en disolución solo hay monómero y dímero, la masa medida es M = M<sub>monómero</sub> × (1 + f), donde f es la fracción en peso de dímero: calcule f en cada caso. ¿Qué efecto tiene la mutación F631A y por qué, a la vista del panel A? **(1,25 puntos)**

**c)** ¿Por qué la mutación F631A apenas afecta a BAT-cNMP-Ctail? ¿Por qué la masa no es constante a lo largo de cada pico? **(1 punto)**
</div>

*Paper:* Giménez-Mascarell, P. *et al.* (2019) «Structural insights into the intracellular region of the human magnesium transport mediator CNNM4». *Int. J. Mol. Sci.* 20, 6279. DOI 10.3390/ijms20246279. Es del grupo de Sevilla: el profesor es coautor.

##### P4 · CD2AP: una mutación que rompe oligómeros (SEC, gel nativo, SEC-MALS y DLS)

<div class="enun" markdown="1">
**CD2AP** es una proteína de andamiaje de los podocitos del riñón, con grandes regiones intrínsecamente desordenadas. Su monómero pesa **≈ 73 kDa** y tiende a formar oligómeros. La mutación **K301M** se ha encontrado en pacientes con síndrome nefrótico. Un grupo de investigadores quiere saber si la mutación afecta a la oligomerización. Primero analizan las dos proteínas por **cromatografía de exclusión molecular** en una columna Superose 6 (figura 1A; en 1B, superpuestos con los patrones de masa molecular) y por **electroforesis en gel nativo azul** (BN-PAGE, figura 1C, a 5 y 12 µM).
</div>

[[IMG img/emm02/pr_cd2ap_sec.jpg 92% fija]]
<p class="cap">Figura 1 del ejercicio. Original: Qadri <i>et al.</i> (2026) <i>Biosci. Rep.</i> 46, BSR20260426, Fig. 2 (CC BY).</p>

<div class="enun" markdown="1">
**a)** Describa brevemente el fundamento de la cromatografía de exclusión molecular e interprete la figura 1. ¿Qué aporta el gel? **(1 punto)**

A continuación analizan las muestras por **SEC-MALS** (figura 2). En A y A' se representan la señal de dispersión de luz a 90° (azul) y la de índice de refracción (rojo); en B y B', la masa molecular calculada a lo largo del pico (azul) junto con el índice de refracción (rojo).
</div>

[[IMG img/emm02/pr_cd2ap_mals.jpg 92% fija]]
<p class="cap">Figura 2 del ejercicio. Original: Qadri <i>et al.</i> (2026), Fig. 3 (CC BY).</p>

<div class="enun" markdown="1">
**b)** ¿Qué información aporta esta técnica que no daba la de la figura 1? Interprete los resultados: ¿cuántas subunidades tiene cada oligómero? ¿Qué indica la forma de la curva de masa en cada caso? **(1 punto)**

Por último, miden por **DLS** la distribución de tamaños ponderada por intensidad (figura 3; A–C en condiciones nativas, D en **urea 8 M**). En el texto, los autores dan un radio hidrodinámico de **54 nm** para la proteína silvestre y de **37 nm** para K301M, con un índice de polidispersión de «**0,285 %**», y dicen que en urea las dos proteínas tienen un radio de 100–120 nm porque están «desplegadas o expandidas».
</div>

[[IMG img/emm02/pr_cd2ap_dls.jpg 92% fija]]
<p class="cap">Figura 3 del ejercicio. Original: Qadri <i>et al.</i> (2026), Fig. 4 (CC BY).</p>

<div class="enun" markdown="1">
**c)** Describa brevemente el fundamento del DLS e interprete la figura 3. ¿Son coherentes estos radios con las masas del SEC-MALS? Comente cualquier afirmación de los autores que le parezca incorrecta. **(1 punto)**
</div>

*Paper:* Qadri, S. *et al.* (2026) «The K301M mutation impairs the structure and oligomerization of CD2AP: consequences for nephrotic syndrome». *Biosci. Rep.* 46, BSR20260426. DOI 10.1042/BSR20260426.

##### P5 · CysHv: una cistatina que se inactiva al dimerizar (SEC, SDS-PAGE y DLS)

<div class="enun" markdown="1">
Las **cistatinas** son inhibidores de proteasas de cisteína. Un grupo de investigadores purifica **CysHv**, una cistatina de sanguijuela de **12,3 kDa** con dos puentes disulfuro internos, como **monómero activo**. Observan que, al guardarla, pierde actividad, así que estudian su estado de oligomerización:
- (A) **SEC** de la proteína (0,4 g/L) tras 72 h a 0 °C o a 37 °C. Arriba, los volúmenes de elución de los patrones (en kDa).
- (B) **Porcentaje de monómero (M) y de dímero (D)** frente al tiempo a 37 °C, a tres concentraciones, calculado a partir de cromatogramas como los de A.
- (C) **SDS-PAGE** de las muestras incubadas 72 h, en condiciones **reductoras** y **no reductoras**.
- (D) **DLS** (distribución en número) del monómero y del dímero aislados por SEC.
</div>

[[IMG img/emm02/pr_cyshv.jpg 92% fija]]
<p class="cap">Figura original: Fessel <i>et al.</i> (2026) <i>Toxins</i> 18, 300, Fig. 2A–D (CC BY; recortados los paneles E y F, de actividad).</p>

<div class="enun" markdown="1">
**a)** Interprete los paneles A y B. ¿Qué factores favorecen la dimerización? ¿Es un equilibrio rápido? **(1 punto)**

**b)** ¿Está el dímero unido por puentes disulfuro entre las dos cadenas? Razónelo con el panel C. ¿Por qué la proteína migra a distinta altura en condiciones reductoras y no reductoras? **(1 punto)**

**c)** Describa brevemente el fundamento del DLS e interprete el panel D. Con un modelo del monómero y otro de un dímero por **intercambio de dominios** (*domain swapping*), los autores calculan diámetros hidrodinámicos de **3,80 y 5,08 nm**, y dicen que coinciden con el DLS. ¿Está de acuerdo? **(1 punto)**
</div>

*Paper:* Fessel, M. R. *et al.* (2026) «Environment-dependent dimerization as a functional switch in leech cystatin CysHv». *Toxins* 18, 300. DOI 10.3390/toxins18070300.

##### P6 · Anticuerpo IgE terapéutico: estabilidad por DLS

<div class="enun" markdown="1">
**MOv18 IgE** es un anticuerpo terapéutico contra el cáncer (una IgE pesa unos **190 kDa**). Para comprobar su estabilidad, un grupo de investigadores somete la formulación (1 mg/mL) a **calor** (56 °C durante 24 h; 80 °C durante 15 min) o a un ciclo de **congelación-descongelación (FT)**. Analizan las muestras por **NTA** (*nanoparticle tracking analysis*, que sigue al microscopio las partículas grandes una a una; paneles a y b) y por **DLS** (c: distribución de diámetros ponderada por intensidad, con el valor de cada pico; d: **Z-average** y **PDI**).
</div>

[[IMG img/emm02/pr_ige_dls.jpg 76% fija]]
<p class="cap">Figura original: Considine <i>et al.</i> (2025) <i>mAbs</i> 17, 2512211, Fig. 6 (CC BY).</p>

<div class="enun" markdown="1">
**a)** Describa el fundamento del DLS y explique qué son el Z-average y el PDI. **(0,75 puntos)**

**b)** Interprete los paneles c y d. ¿Qué le ocurre al anticuerpo con cada tratamiento? **(0,75 puntos)**

**c)** Las muestras calentadas tienen un PDI **menor** que la muestra sin tratar. ¿Quiere decir que están mejor? ¿Qué son los picos de ≈ 1 nm y de más de 1000 nm? **(0,5 puntos)**
</div>

*Paper:* Considine, A. *et al.* (2025) «Assessment of biophysical properties of the first-in-class anti-cancer IgE antibody drug MOv18 IgE demonstrates monomeric purity and stability». *mAbs* 17, 2512211. DOI 10.1080/19420862.2025.2512211.

##### P7 · OAS2: ¿dímero estable o equilibrio? (ultracentrifugación analítica)

<div class="enun" markdown="1">
La **2'-5'-oligoadenilato sintetasa 2 (OAS2)** humana es una enzima antiviral. Un grupo de investigadores quiere saber en qué estado de asociación está en disolución. Para ello realizan experimentos de **velocidad de sedimentación** a cuatro concentraciones de proteína (de 0,16 a 1,33 g/L) y obtienen las distribuciones **c(s)** de la figura.
</div>

[[IMG img/emm02/pr_oas2.jpg 46% fija]]
<p class="cap">Figura original: Koul <i>et al.</i> (2025) <i>Biophys. J.</i> 124, 1178, Fig. 1C (CC BY).</p>

<div class="enun" markdown="1">
**a)** Describa brevemente el fundamento del experimento y qué información se obtiene de él. **(0,5 puntos)**

**b)** Interprete la figura. ¿Qué se puede decir del equilibrio monómero ⇄ dímero? ¿Basta el valor de s para afirmar que es un dímero? **(1 punto)**
</div>

*Paper:* Koul, A. *et al.* (2025) «Structural and hydrodynamic characterization of dimeric human oligoadenylate synthetase 2». *Biophys. J.* 124, 1178. DOI 10.1016/j.bpj.2025.02.025. En acceso abierto solo está esta figura.

##### P8 · ESI frente a MALDI en un proteoma completo

<div class="enun" markdown="1">
Un grupo de investigadores quiere identificar el mayor número posible de proteínas de células humanas de páncreas por espectrometría de masas, y se pregunta qué fuente de ionización es mejor. Separan las proteínas por **SDS-PAGE**, cortan los carriles en **13 fracciones** según el tamaño, las digieren con **tripsina** y analizan los péptidos por espectrometría de masas en tándem, con una fuente **ESI** o **MALDI** y analizadores equivalentes. Identifican más de **72 000 péptidos**, de los que solo un **39 %** se detectan con las dos fuentes.

**a)** La figura 1 muestra la caracterización del fraccionamiento: (a) masas de todas las proteínas identificadas; (b) proteínas identificadas en cada fracción; (c) masas de las proteínas de cada fracción; (d) número de fracciones en las que aparece cada péptido. ¿Qué indica? ¿Por qué conviene fraccionar la muestra? **(0,5 puntos)**
</div>

*Paper:* Nadler, W. M. *et al.* (2017) «MALDI versus ESI: the impact of the ion source on peptide identification». *J. Proteome Res.* 16, 1207–1215. Es el paper de la diapositiva T2 p. 7, y sus figuras son también las figuras 1–4 del Tema 2 de los apuntes de Elena.


[[IMG img/emm02/t2_nadler_f1.jpg 84% fija]]
<p class="cap">Figura 1 del ejercicio. Redibujo de la figura 1 de Nadler <i>et al.</i> 2017 (valores leídos a ojo; el paper no es de acceso abierto).</p>

<div class="enun" markdown="1">
**b)** Las figuras 2 y 3 comparan los péptidos que identifica cada fuente: en la 2, (a) la identificación de los péptidos que llevan cada aminoácido, relativa a lo esperado, y (b) el último aminoácido del péptido; en la 3, distintas propiedades de los péptidos que ve solo MALDI (naranja), solo ESI (azul) o las dos (verde). Describa brevemente el fundamento de las dos fuentes de ionización e interprete los resultados. **(1,5 puntos)**
</div>

[[IMG img/emm02/t2_nadler_f2.jpg 84% fija]]
<p class="cap">Figura 2 del ejercicio. Redibujo de la figura 2 de Nadler <i>et al.</i> 2017. En el original, (b) son tres logos de secuencia; aquí solo se dibuja la última posición. ⚠️ Los porcentajes de K y R están estimados a ojo por la altura de las letras.</p>

[[IMG img/emm02/t2_nadler_f3.jpg 100% fija]]
<p class="cap">Figura 3 del ejercicio. Redibujo de la figura 3 de Nadler <i>et al.</i> 2017: (a) índice alifático; (b) GRAVY; (c) punto isoeléctrico; (d) carga neta a pH 1; (e) carga del ion en ESI de los péptidos con una Arg, Lys o His de más; (f) número de aminoácidos básicos; (g) masa del péptido; (h) identificación de los péptidos con His.</p>

<div class="enun" markdown="1">
**c)** Explique los resultados de la figura 4: (a) modificaciones encontradas con cada fuente; (b) cociente entre la forma sin oxidar y la oxidada del mismo péptido; (c) espectros MS/MS del péptido AVEYLLMGIPGDR con la Met oxidada y sin oxidar; (d) una reacción. **(1 punto)**
</div>

[[IMG img/emm02/t2_nadler_f4.jpg 100% fija]]
<p class="cap">Figura 4 del ejercicio. Redibujo de la figura 4 de Nadler <i>et al.</i> 2017 (masas de los fragmentos calculadas; alturas a ojo).</p>


<div class="newpage"></div>

# 8.Soluciones de los ejercicios propuestos

### P1 · Citocromo c acetil-mimético

> **a) Respuesta de 10.** Es **MALDI-TOF**. La proteína se cocristaliza con una **matriz** que absorbe el láser. Al disparar, la matriz se vaporiza, arrastra a la proteína a fase gas y le cede un protón: sale casi siempre como **[M+H]⁺**, con **una sola carga**. El **TOF** separa los iones por su tiempo de vuelo (los más pesados tardan más), así que cada proteína da **un pico principal a m/z ≈ M**. La masa incluye el **hemo**, que en los citocromos c va unido **covalentemente** a dos Cys. El WT, K8Q y K53Q dan **≈ 12 237 Da**, y K8A y K53A, **≈ 12 177–12 180 Da**. El cambio **K→A** debería restar 128,17 − 71,08 = **57,09 Da**, y se miden ≈ 57–60 Da: cuadra con la precisión del MALDI a 12 kDa (± 2–3 Da). En cambio, **K→Q** solo cambia la masa en 128,13 − 128,17 = **−0,04 Da**, que es indetectable. Por tanto, el MALDI confirma los mutantes K→A (pero no distingue K8A de K53A, que pierden lo mismo) y **no sirve** para los K→Q.

⚠️ El pie de figura dice 12 235 y 12 179 Da, y los rótulos del panel, 12 237 y 12 177–12 180 Da: es la misma medida con ± 2 Da.

> **b) Respuesta de 10.** La **tripsina corta detrás de Lys y de Arg**. En la proteína silvestre corta detrás de la Lys8 y sale **IFIMK**. Si el residuo 8 es Ala o Gln, **no corta** ahí, y sale un péptido más largo que **contiene el residuo 8**: **AIFIMK (722 Da)** o **QIFIMK (779 Da)**. La diferencia, 779 − 722 = **57 Da**, es justo Gln − Ala. Con la posición 53 pasa lo mismo: sale el péptido largo con **A (1741 Da)** o con **Q (1799 Da)**. Así se demuestra **qué residuo hay** y **en qué posición**, cosa que la masa de la proteína entera no podía decir.

⚠️ 1799 − 1741 = 58, no 57: es el redondeo de las masas del paper.

> **c) Respuesta de 10.** Todos los mutantes dan el **mismo espectro** que el WT: la banda de **Soret** (≈ 410–415 nm) y, en la forma reducida, las **bandas α y β** (550 y 520 nm). Por tanto, el **entorno del hemo** no ha cambiado, y las proteínas se reducen y se oxidan igual. Concentración (Lambert-Beer): c = A/(ε·l) = 0,578 / (28,92 mM⁻¹ cm⁻¹ × 1 cm) = **0,0200 mM = 20,0 µM**.

### P2 · BPTI y sus disulfuros

> **a) Respuesta de 10.** Es **ESI-MS**. La muestra en disolución sale por un capilar a varios kV y forma **gotas cargadas**. Al evaporarse el disolvente, las gotas encogen hasta que la repulsión entre cargas las rompe, y al final quedan iones con **muchas cargas**, [M+zH]^z+. Cada molécula da una **envolvente** de picos a distintos m/z (uno por cada valor de z). La **deconvolución** usa dos picos vecinos para calcular z y convierte toda la envolvente en **un solo pico de masa M**.

> **b) Respuesta de 10.** Cada puente disulfuro **resta 2 H** (2,016 Da). **Silvestre:** 6649,3 − 6643,0 = 6,3 ≈ 3 × 2,016 → **3 puentes**. **Mutante:** 6616,4 − 6613,1 = 3,3 ≈ 2 × 2,016 = 4,0 → **2 puentes**, dentro de la precisión (± 1 Da). Cada –SH libre que reacciona con la IAM suma un carboxamidometilo: **+57,02 Da**. **Silvestre:** 6991,5 − 6649,3 = 342,2 = 6 × 57,03 → **6 Cys libres**. **Mutante:** 6844,9 − 6616,4 = 228,5 ≈ 4 × 57,02 → **4 Cys libres**. **Cys→Ser** cambia un S (32,07) por un O (16,00): −16,06 Da por mutación, **−32,1 Da** las dos. 6649,3 − 32,1 = 6617,2, y se miden 6616,4 ✓.

⚠️ El paper dice que el carboxamidometilo pesa **58 Da**. Eso es lo que pesa el grupo, pero lo que **se suma** es 57, porque sustituye a un H. Con 58 no cuadraría (6 × 58 = 348).

> **c) Respuesta de 10.** Si la forma replegada **no gana masa** con IAM, es que **no le queda ningún –SH libre**: todas las Cys están formando puentes. La **urea 8 M desnaturaliza** la proteína para que la IAM llegue también a las Cys **enterradas**. Sin urea, una Cys libre escondida en el interior no reaccionaría y daría un falso «no hay –SH libres».

### P3 · CNNM4 por SEC-MALS

> **a) Respuesta de 10.** La **SEC** separa por **tamaño (radio hidrodinámico)**, y la masa se obtiene de una **calibración con patrones globulares**: es una masa **aparente**, que falla si la proteína no es globular o interacciona con la columna. En el **SEC-MALS**, a la salida de la columna se miden la **dispersión de luz a varios ángulos** y la **concentración** (índice de refracción o absorbancia). Como la luz dispersada es ∝ **M × c**, la masa sale **en cada punto del pico**, sin calibración y sin suponer ninguna forma: es una masa **absoluta**.

> **b) Respuesta de 10.** El monómero de cNMP pesa 20,9 kDa y el dímero, 41,9 kDa. Se miden **24,7 kDa** a 1 mg/mL y **33,9 kDa** a 10 mg/mL: valores **intermedios** que **suben con la concentración**. Es un **equilibrio monómero ⇄ dímero rápido**: el MALS ve la masa media, y al concentrar, el equilibrio se desplaza hacia el dímero. Con f = M<sub>medida</sub>/M<sub>mono</sub> − 1: **silvestre**, f = **0,18** y **0,62**; **F631A**, f = **0,04** y **0,26**. La mutación **dimeriza mucho menos**, porque en el panel A la **Phe631** está en el centro de la **interfaz** del dímero (entre las hebras β4 y β5 de las dos subunidades, rodeada de residuos hidrofóbicos). Cambiarla por Ala debilita la interfaz.

> **c) Respuesta de 10.** En BAT-cNMP-Ctail, f = **0,07** y **0,33** (silvestre), y **0,03** y **0,27** (F631A): la mutación casi no cambia nada, porque esta construcción tiene **otra interfaz de dimerización**, el **módulo de Bateman**, que sigue intacto. La masa **baja a lo largo del pico** porque el equilibrio es rápido: la parte más concentrada del pico (y la delantera, donde sale el dímero, que es más grande) tiene más dímero, y la cola, más diluida, tiene más monómero. Una línea de masa **plana** indicaría una especie homogénea.

### P4 · CD2AP

> **a) Respuesta de 10.** En la **SEC**, la columna está rellena de bolitas porosas: las moléculas grandes no entran en los poros y salen **antes**, y las pequeñas recorren los poros y salen **después**. Se separa por **radio hidrodinámico**. La proteína silvestre eluye a **≈ 13 mL**, con un hombro hacia 12 mL, y K301M a **≈ 16 mL**: el mutante es **mucho más pequeño**. Comparado con los patrones (1B), el silvestre sale entre los más grandes. Pero CD2AP es en buena parte **desordenada**, y una proteína desordenada ocupa mucho más volumen que una globular de la misma masa: **la SEC sobreestima su masa**, así que no se puede convertir el volumen de elución en un número de subunidades. El **gel nativo** (sin SDS, las proteínas conservan su estado de oligomerización) lo confirma: el silvestre forma sobre todo especies muy grandes (> 669 kDa, que apenas entran en el gel, más a 12 µM), y K301M da bandas más pequeñas (≈ 440 y ≈ 150 kDa).

> **b) Respuesta de 10.** El **SEC-MALS** da la **masa absoluta** en cada punto del pico, sin depender de la forma, que es justo el problema de la figura 1. **Silvestre:** la masa va de **≈ 650 kDa** en el frente del pico a **≈ 200 kDa** en la cola (media ≈ 400–450 kDa): con un monómero de 73 kDa son **unas 5–7 subunidades** de media. Como la masa **no es constante**, es una **mezcla heterogénea** de oligómeros de distintos tamaños, que pueden estar en equilibrio. **K301M:** **≈ 150–200 kDa** y la línea es casi **plana**: una especie más homogénea, de **2–3 subunidades** (sobre todo dímero). La mutación **rompe los oligómeros grandes**. El pico pequeño de dispersión a ≈ 45 min, sin apenas señal de índice de refracción, son **agregados grandes**, que dispersan mucha luz aunque haya muy poca masa (la luz dispersada es ∝ M × c).

⚠️ El paper da tres rangos distintos para la proteína silvestre: 300–500 kDa en el texto, 350–600 en el pie y ≈ 650–200 en la gráfica.

> **c) Respuesta de 10.** El **DLS** ilumina la muestra con un láser y mide cómo **fluctúa** la intensidad dispersada por el movimiento browniano de las partículas. La **función de autocorrelación** decae más deprisa cuanto más rápido se mueven, lo que da el **coeficiente de difusión**, y con **Stokes-Einstein**, el **radio hidrodinámico**. Las dos proteínas tienen **dos poblaciones**, de **≈ 8–10 nm** y de **≈ 60–80 nm**. La distribución está **ponderada por intensidad**, y la intensidad crece con **r⁶**: una partícula de 70 nm dispersa millones de veces más que una de 8 nm. La población grande **domina la señal pero es minoritaria en número y en masa**. Los oligómeros del SEC-MALS (≈ 400 kDa, que en una proteína globular serían ≈ 5–6 nm de radio, y algo más al ser desordenada) se corresponden con el pico **pequeño**. Los radios de **54 y 37 nm** no describen la especie mayoritaria: son agregados. **Errores:** (1) el **PDI no tiene unidades**: es 0,285, no «0,285 %», y un PDI > 0,2 indica una muestra polidispersa; (2) en **urea 8 M**, una cadena desplegada de 73 kDa (≈ 640 residuos) tendría un radio de **≈ 9 nm**, no de 100–120 nm: un pico único a 100 nm indica que en urea **la proteína agrega**, no que esté «expandida».

⚠️ Las dos críticas finales son mías, no del paper, y el cálculo del radio de la cadena desplegada es aproximado.

### P5 · CysHv

> **a) Respuesta de 10.** A 0 °C hay **un solo pico** a ≈ 14,4 mL, junto al patrón de 13,7 kDa: es el **monómero** (12,3 kDa). A 37 °C, el pico del monómero baja y aparece otro a **≈ 11,7 mL**, entre los patrones de 44 y 29 kDa: es el **dímero** (24,6 kDa). Sale algo más grande de lo esperado porque la SEC da masas **aparentes**, y un dímero alargado (por intercambio de dominios) tiene un radio hidrodinámico mayor que uno globular. En el panel B, el dímero **aumenta con el tiempo**, con la **temperatura** (A) y con la **concentración** (≈ 28 % a 0,4 g/L y ≈ 48 % a 1,2 g/L tras 72 h): es una asociación entre dos moléculas, que se favorece al concentrar. **No es un equilibrio rápido**: tarda **días**, y en la SEC salen **dos picos separados** (si se interconvirtieran durante la carrera, saldría un pico intermedio).

> **b) Respuesta de 10.** En condiciones **reductoras** (que rompen los puentes disulfuro) sale **una sola banda** de ≈ 14 kDa en todas las muestras. En condiciones **no reductoras**, casi todo sigue siendo monómero, y solo a 1,2 g/L aparece una banda **muy débil** a ≈ 27–30 kDa. Como la SEC ve hasta un **≈ 48 % de dímero**, la mayor parte del dímero **no está unida por puentes disulfuro**: se separa con el SDS, así que es **no covalente** (encaja con un intercambio de dominios). La proteína migra **más abajo** (≈ 11 kDa) en condiciones no reductoras porque los **puentes disulfuro internos** la mantienen **compacta** incluso en SDS, y una proteína compacta corre más que una cadena estirada.

> **c) Respuesta de 10.** El **DLS** mide las **fluctuaciones** de la luz dispersada por el movimiento browniano: de su autocorrelación sale el **coeficiente de difusión** y, con Stokes-Einstein, el **diámetro hidrodinámico**. En el panel D, el monómero tiene un máximo en **≈ 2,1 nm** y el dímero, en **≈ 3,9 nm**: el dímero es claramente mayor, lo que confirma que son dos especies distintas. El cociente (≈ 1,9) es mucho mayor que el de dos esferas compactas (2^(1/3) ≈ 1,26), lo que apunta a un dímero **alargado**, como uno por intercambio de dominios. **No estoy de acuerdo** con que coincida con el modelo: el monómero da **2,1 nm frente a 3,80 nm**. Además, una proteína globular de 12 kDa tiene un diámetro de **≈ 3 nm**, así que 2,1 nm es **demasiado pequeño**. La distribución **en número** desplaza los picos hacia los tamaños pequeños, y los propios autores dan **3,75 nm** de media en otra figura del mismo paper.

⚠️ El desacuerdo con el modelo es una lectura mía de la gráfica, no de los autores.

### P6 · IgE por DLS

> **a) Respuesta de 10.** El **DLS** mide las fluctuaciones de la luz dispersada por las partículas que se mueven por **movimiento browniano**. De la **función de autocorrelación** sale el coeficiente de difusión y, con **Stokes-Einstein**, el **diámetro hidrodinámico**. El **Z-average** es el diámetro medio que da el ajuste por **cumulantes**, ponderado por **intensidad**. El **PDI** (índice de polidispersión, sin unidades, de 0 a 1) mide **lo ancha que es la distribución**: < 0,1, una muestra monodispersa; > 0,2–0,3, una mezcla de tamaños.

> **b) Respuesta de 10.** **Sin tratar:** pico principal a **16,5 nm** y Z-average de ≈ **14 nm**, lo esperable para un anticuerpo de 190 kDa: está **monomérico**. **56 °C:** todo el pico se desplaza a **34,5 nm** (Z ≈ 29 nm): el anticuerpo forma **oligómeros o agregados solubles** pequeños. **80 °C:** pico a **29 nm** (Z ≈ 24 nm), y además el **NTA** cuenta muchas partículas de **50–250 nm**: **agregados grandes**. **Congelación-descongelación:** pico a **17,5 nm** y Z ≈ 15 nm, sin diferencias significativas con la muestra sin tratar: el anticuerpo **resiste** este tratamiento.

> **c) Respuesta de 10.** **No.** El PDI mide la **anchura relativa** de la distribución, no si la proteína está bien. Al calentar, **toda** la población se ha hecho más grande a la vez, y la distribución es más estrecha en proporción, pero la proteína está **agregada** (el Z-average se ha duplicado). Hay que mirar **siempre el tamaño y el PDI juntos**. Los picos de **≈ 1 nm** son demasiado pequeños para una proteína de 190 kDa: son componentes del **tampón** o ruido del ajuste. Los de **> 1000 nm** son **polvo o agregados muy grandes**, en el límite de lo que el DLS puede medir. En intensidad parecen pequeños, pero no se deben interpretar como especies de la muestra.

⚠️ La explicación de los picos de 1 nm y > 1000 nm es mía; el paper no la da.

### P7 · OAS2 por AUC

> **a) Respuesta de 10.** Es **velocidad de sedimentación** en una **ultracentrífuga analítica**. Se centrifuga a alta velocidad y se sigue con un sistema óptico **cómo avanza el frente** de proteína hacia el fondo. Del análisis de la serie de perfiles se obtiene la **distribución c(s)**: cuánta proteína hay con cada **coeficiente de sedimentación s**, que depende de la **masa y de la forma**.

> **b) Respuesta de 10.** A las **cuatro concentraciones** (un intervalo de 8 veces) sale **un único pico estrecho** en el **mismo valor, 6,5 S**, cuyo tamaño solo crece con la concentración. No aparece ningún pico de monómero, y el pico **no se desplaza ni se ensancha**. Si hubiera un equilibrio monómero ⇄ dímero en este intervalo, el pico se movería con la concentración (como el SEC-MALS de CNNM4). Por tanto, es **una sola especie estable**: si es un dímero, su K<sub>D</sub> está **muy por debajo** de 0,16 g/L. El valor de s **no basta** para decir que es un dímero, porque depende de la masa **y de la forma**: hace falta combinarlo con la fricción (el coeficiente friccional f/f₀), con el **equilibrio de sedimentación** o con el **SEC-MALS** para obtener la masa.

⚠️ Del paper solo se puede leer esta figura en abierto, así que no he comprobado con qué técnica confirman la masa del dímero.

### P8 · ESI frente a MALDI

**Cómo se razona la figura 1:**
- (a) La mayoría de las proteínas pesan entre **15 y 80 kDa**: es la forma típica de un proteoma.
- (b) En cada fracción se identifican **≈ 750–1000 proteínas**: ninguna fracción está vacía ni saturada.
- (c) La nube de masas **sube** de la fracción 1 a la 13: el gel ha separado **por tamaño**.
- (d) ≈ 2/3 de los péptidos salen en **una sola fracción** y ≈ 20 % en dos: cada proteína cae en su fracción, así que **el gel separa bien**.

> **a) Respuesta de 10.** La figura 1 es el **control del fraccionamiento**. Las proteínas se reparten bien entre las 13 fracciones, la masa sube de la primera a la última, y casi todos los péptidos aparecen en una o dos fracciones: el gel ha separado por tamaño. Conviene fraccionar para que en cada medida haya **menos péptidos a la vez**, sus señales **no se solapen** y, en ESI, **no compitan por la carga**.

**Cómo se razonan las figuras 2 y 3:**
- 2a: **Arg**, MALDI muy por encima (≈ 1,6); **Lys**, ESI por encima; **Met**, MALDI muy por debajo (≈ 0,3); **His**, ESI por debajo (≈ 0,6).
- 2b: los péptidos que solo ve MALDI acaban **casi todos en R**, y los que solo ve ESI, sobre todo en **K**.
- 3a–b: los péptidos «solo MALDI» son **menos alifáticos** y un poco **más hidrofílicos**, aunque las curvas casi se solapan.
- 3c–d y 3f: los «solo MALDI» son más a menudo **básicos** (pI 9–10, 2–3 cargas a pH 1, dos aminoácidos básicos).
- 3e: en ESI, un **Arg, Lys o His de más** sube la carga del ion de 2+ a **3+**.
- 3h: los péptidos con **His** se identifican peor en ESI (≈ 0,6) que en MALDI (≈ 1).

> **b) Respuesta de 10.** En **MALDI** el péptido se cocristaliza con una matriz que absorbe el láser y le cede **un protón**: sale con **una sola carga**. En **ESI** sale de un capilar a alto voltaje en gotas cargadas que se evaporan y se rompen, y queda con **varias cargas**. Como en MALDI el péptido debe quedarse con un único protón, se ionizan mejor los que tienen un grupo **muy básico**: la **Arg** (guanidinio, pK<sub>a</sub> ≈ 12,5). Como la tripsina corta detrás de Lys o Arg, los péptidos que **acaban en Arg** y los **más básicos** son los que gana MALDI (2a, 2b, 3c, 3d, 3f). En ESI basta con cualquier grupo básico, así que ve bien los que acaban en **Lys**. La His sube la carga en ESI a 3+ (3e), y esos péptidos se identifican peor (3h). La **hidrofobicidad influye poco** (3a–b). **Conclusión:** cada fuente ve péptidos distintos (solo el 39 % en común), así que son **complementarias**.

> **c) Respuesta de 10.** La oxidación de la **Met** (+16 Da) se encuentra mucho más con **ESI** (≈ 13 % de los péptidos) que con **MALDI** (≈ 3 %) (panel a). Además, en MALDI la forma oxidada de un mismo péptido se ve **unas 4 veces peor** que la no oxidada, y en ESI, igual (panel b). La razón está en los espectros **MS/MS** (panel c), en los que se rompe el péptido para leer su secuencia por los fragmentos b (extremo N) e y (extremo C). En **MALDI**, con una carga, la Met oxidada pierde **CH₃SOH (64 Da)** (panel d) antes que nada, y el espectro es un único pico a «**precursor − 64**», sin fragmentos útiles: el péptido no se identifica. En **ESI**, con dos cargas, sale la **serie completa de fragmentos** y se lee la secuencia.

⚠️ **Errores de los apuntes de Elena** sobre estas figuras:
- Dice que se fracciona «la proteína en 13 partes». Se fracciona **el proteoma entero** (miles de proteínas).
- Dice que MALDI detecta mejor los péptidos de **pI bajo** y a «pH más ácido». Es al revés: **pI alto (básicos)**. El «pH 1» no es una condición del experimento, sino una forma de **contar cargas**.
- Dice que MALDI es mejor con el **Trp**. En la figura 2a el Trp no tiene asterisco: las dos fuentes lo ven igual de mal. Los aromáticos que mejoran en MALDI son **Tyr y Phe**.
- Dice que en MALDI el espectro del péptido oxidado «es mucho más débil». No es débil: está **dominado por la pérdida de 64 Da**.
