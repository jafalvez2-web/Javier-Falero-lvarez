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

## 2.2 SDS-PAGE

**Cómo funciona.** Antes de cargar la muestra se calienta con **SDS**, un detergente con carga negativa, y normalmente con **β-mercaptoetanol** o **DTT**, que rompen los **puentes disulfuro**. El SDS **desnaturaliza** la proteína, **separa las subunidades** y las recubre de cargas negativas en una cantidad **proporcional a su longitud**. Así todas tienen la misma carga por unidad de longitud y la misma forma de «churro», y en el gel de poliacrilamida, que actúa como una malla, **solo cuenta el tamaño de la cadena**: las cortas avanzan más hacia el polo +. Comparando con un **marcador** de masas conocidas sale la masa de **cada cadena**.

[[IMG img/emm02/x_sds.jpg 96% fija]]

La idea clave es que, como desnaturaliza y separa las subunidades, **la SDS-PAGE te da la masa de UNA cadena polipeptídica**, no la del complejo. Además, si en el carril aparece una sola banda, sabes que la muestra está **pura**.

## 2.3 SEC + SDS-PAGE = estado de oligomerización <span class="ex">· ha caído en examen</span>

Juntando las dos técnicas: la SEC (nativa) mide el complejo entero y la SDS-PAGE (desnaturalizante) mide una cadena. Al dividir, sale el **número de subunidades**:

[[IMG img/emm02/c2_sec_sds.jpg 100%]]

<p class="cap">A la izquierda, la SEC ve el dímero entero (las dos cadenas, en dos naranjas, unidas como en la proteína nativa). A la derecha, en la SDS-PAGE cada cadena va por separado, desplegada y recubierta de SDS (colas amarillas, cabezas azules con carga negativa): la banda da la masa de una sola cadena.</p>

Es exactamente el razonamiento del ejercicio de la **PFTMK** (la pregunta va en el Tema 10, porque sus apartados son de ITC, RMN y dinámica): 24,7 / 12,4 ≈ 2, así que es un **homodímero**. «Homo» porque en la SDS sale **una sola banda**: las dos cadenas son iguales. Si salieran dos bandas distintas cuya suma diera la masa de la SEC, sería un **heterodímero**.

<div class="idea" markdown="1">
**Cómo redactarlo:** «La SEC es una técnica **nativa** que separa por **radio hidrodinámico** y, tras calibrar con patrones, da una masa aparente de 24,7 kDa para la proteína **plegada**. La SDS-PAGE es **desnaturalizante**: separa las subunidades y da la masa de **cada cadena** (12,4 kDa). Como 24,7/12,4 ≈ 2 y aparece una sola banda, la enzima es un **homodímero** en disolución. Sería conveniente confirmarlo con **SEC-MALS** o **AUC**, porque la SEC supone que la proteína es globular.»
</div>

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

### Cómo interpretar un DLS en el examen

1. **Di qué es:** el DLS mide las fluctuaciones de la luz dispersada por partículas que se mueven por movimiento browniano; con la función de autocorrelación saca el coeficiente de difusión D y, con la ecuación de Stokes-Einstein, el **radio hidrodinámico**.
2. **Mira qué gráfica te dan:**
   - **Curva de autocorrelación**: ¿cae pronto (pequeñas) o tarde (grandes)? ¿Una sola caída limpia o un hombro a τ largos (agregados)? ¿Línea base en 0?
   - **Distribución de tamaños**: ¿un pico o varios? ¿En intensidad, volumen o número?
3. **Compara el tamaño con lo esperado.** Una proteína globular de 10–100 kDa mide **pocos nm** (r<sub>h</sub> de 2–5 nm). Si sale de **cientos de nm o µm**, son **agregados** (es la clave de EX-1). Si sale algo mayor de lo esperado, puede ser un **oligómero** o una proteína **alargada o desordenada**.
4. **Comenta la homogeneidad con el PDI**: < 0,3 homogénea; alto → agregados, varias especies o despliegue.
5. **Si hay un pico de agregados en intensidad**, aclara que en intensidad pesan muchísimo (∝ d⁶) y que en volumen probablemente son muy pocos.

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

## 4.5 Ultracentrifugación analítica (AUC): solo la idea <span class="nx">· no ha caído</span>

Se centrifuga la muestra a velocidades enormes y se sigue con un sistema óptico **cómo se va al fondo** la proteína. Compiten dos cosas: la **fuerza centrífuga**, que la empuja al fondo, y la **difusión**, que tiende a repartirla por todo el tubo.

[[IMG img/emm02/x_auc.jpg 78% fija]]

- **Velocidad de sedimentación** (muy rápido, ≈ 50 000 rpm): se mide lo rápido que avanza la proteína hacia el fondo. Eso da el **coeficiente de sedimentación (s)**, que depende de la **masa y de la forma**. Sirve para **contar especies** (monómero, dímero, agregados): el programa da una gráfica **c(s)** con un pico por especie.
- **Equilibrio de sedimentación** (despacio, horas): la proteína deja de moverse y queda un gradiente que depende **solo de la masa**. Da la **masa absoluta**.

Su ventaja es que trabaja en disolución, sin columna, así que ve los equilibrios monómero ⇄ dímero tal como están: si el equilibrio es rápido, en vez de dos picos sale **un pico ancho en medio** que se mueve al cambiar la concentración.

[[IMG img/emm02/c2_auc.jpg 82%]]
<p class="cap">c(s) de una proteína que forma dímeros (aquí, la enolasa). Si monómero y dímero no se interconvierten (negro), salen dos picos: el monómero, más pequeño, sedimenta más despacio (S menor). Si se unen y separan muy rápido (rojo, ⇌), cada molécula pasa parte del tiempo de monómero y parte de dímero y sale un pico ancho en medio.</p>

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

Aquí solo están las preguntas de examen que **se pueden contestar con este tema**, resueltas. Los apartados de otras técnicas (ITC, SPR, RMN, dinámica…) van en su tema. Del Tema 2 casi nunca cae una pregunta entera: suele aparecer como **un apartado** o como dato de apoyo (SEC frente a SDS-PAGE, DLS, MS) dentro de preguntas de otras técnicas.

##### EX-1 · Diciembre 2019

<div class="enun" markdown="1">
**2.** Un grupo de científicos holandeses quiere estudiar la **oligomerización** de proteína de **40 kDa** que contiene un dominio N-terminal α/β seguido de **dos hélices de transmembrana separadas por 17 residuos** y, finalmente, un segmento C-terminal intrínsecamente desordenado que, según algunos autores, interacciona con el dominio C-terminal. Atendiendo a análisis previos de mutagénesis dirigida, en los que las mutaciones que afectan a la oligomerización se encuentran en el dominio N-terminal, deciden hacer una construcción del mismo eliminando por deleción génica el resto del gen.

Hacen entonces un análisis de estabilidad mediante midiendo la fluorescencia de la proteína a 345 nm, con el resultado que se muestra a la derecha e incluyendo el valor de T<sub>m</sub> que obtienen con la siguiente fórmula para la constante del equilibrio del plegamiento:

**K = (Y<sub>F</sub> − Y) / (Y − Y<sub>UF</sub>)**

Donde Y<sub>F</sub> es la fluorescencia de la forma plegada cuyo valor asumen el extrapolado a 280 K e Y<sub>UF</sub> sería la correspondiente a la forma desplegada, asignándosele un valor extrapolado a 380 K.
</div>

[[IMG img/emm02/ex_dic19_fluo.jpg 62%]]
<p class="cap">Fluorescencia a 345 nm frente a la temperatura.</p>

<div class="enun" markdown="1">
Hacen entonces un análisis mediante calorimetría diferencial de barrido (**DSC**), con el resultado de la derecha.
</div>

[[IMG img/emm02/ex_dic19_dsc.jpg 62%]]
<p class="cap">DSC.</p>

<div class="enun" markdown="1">
Cuando miden la disolución de la proteína por dispersión dinámica de luz (**DLS**) tras los experimentos anteriores, el diámetro promedio de las partículas es superior a **1 µm**.

Explique, de forma breve y razonada, a qué se debe la aparente discrepancia de los resultados obtenidos mediante las dos técnicas, indicando si alguno(s) de los distintos valores de T<sub>m</sub> sería correcto.

*(Puntuación máxima: 3,0 puntos)*
</div>

El enunciado dice que el segmento C-terminal «interacciona con el dominio C-terminal»; por el contexto debería ser el **N-terminal**.

**Por qué va en este tema:** la clave para contestarla es el **DLS** y la **agregación**, que son de este tema. La fluorescencia y la DSC las veremos a fondo en los Temas 3 y 9, pero aquí solo hace falta saber que una Tm necesita un despliegue reversible.

**Cómo se razona, paso a paso:**

1. **Empieza por el dato más fuerte, el DLS.** Una proteína de 40 kDa (y aquí solo su dominio N-terminal, más pequeño todavía) tiene un diámetro de **unos pocos nm**. Partículas de **más de 1 µm** son **cientos de veces** más grandes: son **agregados**. Y como el DLS se midió **después** de calentar, la proteína **ha agregado durante los experimentos**.
2. **¿Por qué agrega?** La construcción es un dominio **aislado** de una proteína de membrana: le han quitado las hélices transmembrana y el segmento C-terminal que interacciona con él. Es probable que deje **zonas hidrofóbicas expuestas** que en la proteína completa estaban tapadas. Al calentar, se despliega, expone más zonas hidrofóbicas y **se pega con otras cadenas** (efecto hidrofóbico).
3. **Mira la fluorescencia (figura A).** No hay una **sigmoide** (dos mesetas unidas por una transición), que es lo que da un despliegue cooperativo de dos estados. La intensidad **baja de forma casi lineal** con ondulaciones. Una bajada así se explica por el **apagamiento térmico** normal de la fluorescencia y por la **pérdida de proteína** de la disolución al agregar y precipitar (menos moléculas en el haz).
[[IMG img/emm02/c2_ex1_fluo.jpg 70%]]
<p class="cap">Lo que va pasando en la cubeta al calentar (el dominio N-terminal representado con una proteína α/β pequeña): a baja temperatura, dominios plegados y sueltos; hacia 330 K, algunos se despliegan y se pegan; a alta temperatura, agregados enormes, que son los que ve el DLS al final.</p>

4. **¿De dónde sale entonces la Tm = 347,1 K?** De la fórmula de **dos estados**, con unas Y<sub>F</sub> e Y<sub>UF</sub> **extrapoladas** de una recta (194,91 a 280 K y 43,84 a 380 K). Con esa fórmula, la «Tm» es simplemente el punto donde la curva pasa por la mitad, **(194,91 + 43,84)/2 ≈ 119**, y en la gráfica eso ocurre hacia **320 K** (donde apunta la flecha). Es un número **sin significado físico**: sale de dividir una recta por la mitad. **Posible error en el enunciado:** la flecha marca unos **320 K**, pero la etiqueta dice **347,1 K**. Puede que sea a propósito, para ver si lo detectas. En cualquier caso, ese valor no vale.
5. **Mira la DSC.** Salen **varias** «transiciones» (Tm1 ≈ 282 K, Tm2 ≈ 323 K, Tm3 ≈ 338 K), pequeñas, una de ellas **hacia abajo** (un proceso que **desprende calor**, que es típico de la agregación y no del despliegue, que absorbe calor), y una capacidad calorífica que **cae** sin parar a alta temperatura. Una proteína que se despliega en dos estados daría **un solo pico endotérmico** con líneas base razonables antes y después.
6. **Conclusión sobre la Tm.** La Tm de equilibrio solo tiene sentido si el despliegue es **reversible** (plegada ⇌ desplegada). La agregación lo hace **irreversible**: hay una tercera especie (el agregado) que va «robando» proteína del equilibrio. Por eso las Tm de las dos técnicas **no coinciden** y **ninguna** es una Tm termodinámica válida; como mucho son **temperaturas aparentes** a las que pasa algo (como el inicio de la agregación).

> **Respuesta de 10:** El DLS posterior a los experimentos muestra partículas de **más de 1 µm**, mucho mayores que una proteína de 40 kDa (unos pocos nm): la proteína **ha agregado** al calentarla. Es esperable, porque el dominio N-terminal aislado ha perdido las hélices transmembrana y el segmento C-terminal que interaccionaba con él, y probablemente expone **superficies hidrofóbicas** que, al desplegarse, favorecen la asociación inespecífica entre cadenas. Por eso la fluorescencia a 345 nm **no muestra una transición sigmoide** sino un descenso casi lineal, que se explica por el **apagamiento térmico** y por la **pérdida de proteína soluble** al agregar. La Tm = 347,1 K resulta de aplicar el modelo de **dos estados** con líneas base **extrapoladas** a una curva sin transición, así que no tiene significado (además, el punto medio de la curva está hacia 320 K, no en 347 K). La DSC tampoco muestra un pico endotérmico único, sino varias señales pequeñas (alguna **exotérmica**, típica de la agregación) y una línea base que cae a alta temperatura. Las dos técnicas discrepan porque **el proceso es irreversible**: no hay equilibrio entre la forma plegada y la desplegada, condición necesaria para definir la Tm y para usar K = (Y<sub>F</sub> − Y)/(Y − Y<sub>UF</sub>). **Ningún valor de Tm es correcto** como parámetro termodinámico; como mucho son temperaturas **aparentes**. Habría que repetir el estudio en condiciones que eviten la agregación (menor concentración, aditivos, detergente o la proteína completa en nanodiscos) y comprobar la **reversibilidad** (enfriar y volver a medir) y la ausencia de agregados por **DLS** antes y después.


##### EX-2 · Convocatoria anterior

<div class="enun" markdown="1">
Durante la última década se ha avanzado en el conocimiento de las rutas de señalización mediadas por giberelina (GA), en las que están implicado su receptor (**OsGD1**), la proteína DELLA (**SLR1**, inhibidor de OsGD1:GA) y la proteína tipo F-box **GID2**. El equipo de Katoh ha estudiado mediante cromatografía de exclusión molecular (SEC) diversos complejos OsGD1/GA/SLR1 utilizando **diversas construcciones** de las proteínas fusionadas a etiquetas de tiorredoxina (Trx), entre ellas diversas **especies de SLR1 truncadas**.

**i.** Explique muy brevemente el fundamento de la técnica e interprete las gráficas. **(1 puntos)**

**ii.** ¿Qué experimento bioquímico usaría de control para este experimento? **(0.5 puntos)**
</div>

[[IMG img/emm02/ex_slr1_sec.jpg 80%]]
<p class="cap">Cromatogramas de SEC. Arriba, las flechas de los patrones.</p>

Los apartados **iii y iv** son de **ITC** y no se pueden hacer con este tema: van resueltos en el **Tema 10**.

###### Apartados i y ii: la SEC

**Cómo leer la figura:** cada fila es un cromatograma (absorbancia frente al **volumen de elución**, de 10 a 20 mL). Arriba están las flechas de los **patrones** (134, 67, 43 y 25 kDa): cuanto más a la izquierda, más grande. Las filas van por parejas: cada construcción de SLR1 **sola** y, debajo, **mezclada con Trx-GID1 y GA**. La primera fila es **Trx-GID1 sola**.

[[IMG img/emm02/c2_ex2_sec.jpg 70%]]
<p class="cap">Lo que eluye en cada pico marcado (estructuras de GID1 con giberelina y del dominio DELLA unido, PDB 2ZSH; la etiqueta Trx no se dibuja). 1: GID1 con su GA. 2: el N-terminal de SLR1 solo, desordenado. 3: los dos juntos, más grande, sale antes. 4: sin los residuos 105–112, SLR1 no se une y cada una sale en su sitio.</p>

**Cómo se razona:**

1. **¿Qué buscas?** Si dos proteínas se unen, el complejo es **más grande** que cada una, así que **sale antes** (pico desplazado a **menor Ve**). Si no se unen, la mezcla da los dos picos de siempre, en su sitio.
2. **Compara cada pareja**, fijándote en dónde sale el pico de **GID1** (≈ 13,6 mL en la primera fila) y el de cada SLR1 sola:
   - **M1-H327** (sola ≈ 11,7 mL): en la mezcla el pico principal sale a ≈ 11,6 mL y **el de GID1 casi desaparece** → GID1 está **dentro del complejo**: **se une**.
   - **M1-A172** (sola ≈ 12,9 mL): en la mezcla el pico se adelanta a ≈ 12,5 mL → **se une**.
   - **M1-E104** (sola ≈ 14,2 mL): en la mezcla el pico sigue en ≈ 14,2 mL, **sin desplazarse**, y GID1 sigue libre → **no se une**.
   - **M28-A112** (sola ≈ 14,8 mL): en la mezcla sale un pico a ≈ 13,5 mL, **antes** que las dos proteínas solas → **se une**.
3. **¿Qué región hace falta?** M28-A112 se une y le faltan los 27 primeros residuos: **el extremo 1–27 no hace falta**. M1-E104 **no** se une y solo le faltan, respecto a A112, los residuos **105–112**: **esa zona es imprescindible**. Así, **la región mínima de unión a GID1 está entre los residuos 28 y 112**, en el extremo N-terminal de SLR1 (donde están los motivos **DELLA y TVHYNP**). Por eso los autores eligen **M28-A112** para la ITC del apartado iii.
4. **Un detalle fino que da nota:** la región N-terminal de las DELLA es **intrínsecamente desordenada**. Una IDP tiene un radio hidrodinámico **mayor** que una globular de la misma masa, así que **sale antes de lo que le tocaría** y la SEC **sobrestima su masa**. Por eso aquí la SEC sirve para ver **si** hay complejo (comparando los Ve), pero no para calcular su masa ni su estequiometría con el calibrado.

> **Respuesta de 10 (i):** La SEC separa las moléculas en estado **nativo** según su **radio hidrodinámico**: las grandes no penetran en los poros de la resina y eluyen a **menor volumen**. Si dos proteínas forman un complejo estable, este eluye **antes** que cada componente por separado y el pico de la proteína libre disminuye. Con **M1-H327, M1-A172 y M28-A112**, la mezcla con Trx-GID1 + GA da un pico a **menor volumen de elución** que las proteínas aisladas (o desaparece el pico de GID1 libre): se forma el complejo **GID1/GA/SLR1**. Con **M1-E104** el pico no se desplaza y GID1 sigue libre: **no hay unión**. Por tanto, el extremo 1–27 es prescindible y los residuos **105–112 son necesarios**: la región **28–112** del N-terminal de SLR1 es la que basta para unirse a GID1:GA (por eso se usa después en la ITC). Como esa región es probablemente **desordenada**, su Ve no refleja bien su masa (la SEC la sobrestimaría), así que aquí la técnica se usa de forma **cualitativa** (se une / no se une), no para calcular masas.

> **Respuesta de 10 (ii):** Controles necesarios:
>
> - Pasar **Trx sola** mezclada con GID1/GA, para descartar que el desplazamiento se deba a la **etiqueta** y no a SLR1. Todas las proteínas llevan Trx, así que es el control clave.
> - Repetir las mezclas **sin GA**: si la unión depende de la giberelina, no debe formarse el complejo.
> - Analizar las **fracciones** del pico desplazado por **SDS-PAGE**, para comprobar que contienen **las dos proteínas** (las bandas de Trx-GID1 y Trx-SLR1 tienen masas distintas).



# 7.Ejercicios propuestos: papers reales, formato de examen

Están escritos **como las preguntas de examen**: un grupo de investigadores, un experimento, la figura y apartados con su puntuación. Las figuras son las **originales de los papers** (todos de acceso abierto con licencia CC BY, que permite reproducirlas citando la fuente), salvo la del P8, que es de un paper sin acceso abierto y está redibujada. Debajo de cada enunciado está la referencia. Las soluciones están en el apartado 8 y van **como las escribirías en el examen**.

Como en los exámenes, **los papers también tienen errores**. En varios ejercicios hay un apartado que te pide buscarlos: se valora mucho que detectes cuándo los datos no cuadran.

##### P1 · Citocromo c acetil-mimético: MALDI-TOF y espectro visible

<div class="enun" markdown="1">
El citocromo c (Cc) humano se acetila en las células en dos lisinas, **Lys8** y **Lys53**. Un grupo de investigadores quiere estudiar el efecto de esta modificación. Para imitar la acetilación, sustituyen cada lisina por **glutamina** (K8Q, K53Q) y, como control, por **alanina** (K8A, K53A). Antes de estudiar las proteínas comprueban su identidad y su estado, con los resultados de la figura: (A) espectros de masas, normalizados, de la proteína silvestre (WT) y de los mutantes; (B) espectros de absorción visible de las formas oxidada (línea discontinua) y reducida (línea continua).
</div>

[[IMG img/emm02/pr_cc_maldi.jpg 80% fija]]
<p class="cap src">Figura original: Márquez <i>et al.</i> (2021) <i>FEBS Open Bio</i> 11, 3304, Fig. 3 (CC BY).</p>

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
<p class="cap">Figura original: Giménez-Mascarell <i>et al.</i> (2019) <i>Int. J. Mol. Sci.</i> 20, 6279, Fig. 4A–B (CC BY; recortado el panel C, de SAXS, que es del Tema 4). En B, la absorbancia (líneas finas) y la masa medida a lo largo del pico (líneas gruesas, eje derecho).</p>

<div class="enun" markdown="1">
**a)** Describa brevemente el fundamento de la técnica. ¿Por qué da una masa absoluta y la SEC sola no? **(0,75 puntos)**

**b)** Interprete los resultados del dominio cNMP. Si en disolución solo hay monómero y dímero, la masa medida es M = M<sub>monómero</sub> × (1 + f), donde f es la fracción en peso de dímero: calcule f en cada caso. ¿Qué efecto tiene la mutación F631A y por qué, a la vista del panel A? **(1,25 puntos)**

**c)** ¿Por qué la mutación F631A apenas afecta a BAT-cNMP-Ctail? ¿Por qué la masa no es constante a lo largo de cada pico? **(1 punto)**
</div>

*Paper:* Giménez-Mascarell, P. *et al.* (2019) «Structural insights into the intracellular region of the human magnesium transport mediator CNNM4». *Int. J. Mol. Sci.* 20, 6279. DOI 10.3390/ijms20246279.

##### P4 · CD2AP: una mutación que rompe oligómeros (SEC, gel nativo, SEC-MALS y DLS)

<div class="enun" markdown="1">
**CD2AP** es una proteína de andamiaje de los podocitos del riñón, con grandes regiones intrínsecamente desordenadas. Su monómero pesa **≈ 73 kDa** y tiende a formar oligómeros. La mutación **K301M** se ha encontrado en pacientes con síndrome nefrótico. Un grupo de investigadores quiere saber si la mutación afecta a la oligomerización. Primero analizan las dos proteínas por **cromatografía de exclusión molecular** en una columna Superose 6 (figura 1A; en 1B, superpuestos con los patrones de masa molecular) y por **electroforesis en gel nativo azul** (BN-PAGE, figura 1C, a 5 y 12 µM).
</div>

[[IMG img/emm02/pr_cd2ap_sec.jpg 92% fija]]
<p class="cap src">Figura 1 del ejercicio. Original: Qadri <i>et al.</i> (2026) <i>Biosci. Rep.</i> 46, BSR20260426, Fig. 2 (CC BY).</p>

<div class="enun" markdown="1">
**a)** Describa brevemente el fundamento de la cromatografía de exclusión molecular e interprete la figura 1. ¿Qué aporta el gel? **(1 punto)**

A continuación analizan las muestras por **SEC-MALS** (figura 2). En A y A' se representan la señal de dispersión de luz a 90° (azul) y la de índice de refracción (rojo); en B y B', la masa molecular calculada a lo largo del pico (azul) junto con el índice de refracción (rojo).
</div>

[[IMG img/emm02/pr_cd2ap_mals.jpg 92% fija]]
<p class="cap src">Figura 2 del ejercicio. Original: Qadri <i>et al.</i> (2026), Fig. 3 (CC BY).</p>

<div class="enun" markdown="1">
**b)** ¿Qué información aporta esta técnica que no daba la de la figura 1? Interprete los resultados: ¿cuántas subunidades tiene cada oligómero? ¿Qué indica la forma de la curva de masa en cada caso? **(1 punto)**

Por último, miden por **DLS** la distribución de tamaños ponderada por intensidad (figura 3; A–C en condiciones nativas, D en **urea 8 M**). En el texto, los autores dan un radio hidrodinámico de **54 nm** para la proteína silvestre y de **37 nm** para K301M, con un índice de polidispersión de «**0,285 %**», y dicen que en urea las dos proteínas tienen un radio de 100–120 nm porque están «desplegadas o expandidas».
</div>

[[IMG img/emm02/pr_cd2ap_dls.jpg 92% fija]]
<p class="cap src">Figura 3 del ejercicio. Original: Qadri <i>et al.</i> (2026), Fig. 4 (CC BY).</p>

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
<p class="cap src">Figura original: Fessel <i>et al.</i> (2026) <i>Toxins</i> 18, 300, Fig. 2A–D (CC BY; recortados los paneles E y F, de actividad).</p>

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
<p class="cap src">Figura original: Considine <i>et al.</i> (2025) <i>mAbs</i> 17, 2512211, Fig. 6 (CC BY).</p>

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
<p class="cap src">Figura original: Koul <i>et al.</i> (2025) <i>Biophys. J.</i> 124, 1178, Fig. 1C (CC BY).</p>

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

*Paper:* Nadler, W. M. *et al.* (2017) «MALDI versus ESI: the impact of the ion source on peptide identification». *J. Proteome Res.* 16, 1207–1215.

[[IMG img/emm02/t2_nadler_f1.jpg 84% fija]]
<p class="cap">Figura 1 del ejercicio. Redibujo de la figura 1 de Nadler <i>et al.</i> 2017 (valores leídos a ojo; el paper no es de acceso abierto).</p>

<div class="enun" markdown="1">
**b)** Las figuras 2 y 3 comparan los péptidos que identifica cada fuente: en la 2, (a) la identificación de los péptidos que llevan cada aminoácido, relativa a lo esperado, y (b) el último aminoácido del péptido; en la 3, distintas propiedades de los péptidos que ve solo MALDI (naranja), solo ESI (azul) o las dos (verde). Describa brevemente el fundamento de las dos fuentes de ionización e interprete los resultados. **(1,5 puntos)**
</div>

[[IMG img/emm02/t2_nadler_f2.jpg 84% fija]]
<p class="cap">Figura 2 del ejercicio. Redibujo de la figura 2 de Nadler <i>et al.</i> 2017. En el original, (b) son tres logos de secuencia; aquí solo se dibuja la última posición.</p>

[[IMG img/emm02/t2_nadler_f3.jpg 86% fija]]
<p class="cap">Figura 3 del ejercicio. Redibujo de la figura 3 de Nadler <i>et al.</i> 2017: (a) índice alifático; (b) GRAVY; (c) punto isoeléctrico; (d) carga neta a pH 1; (e) carga del ion en ESI de los péptidos con una Arg, Lys o His de más; (f) número de aminoácidos básicos; (g) masa del péptido; (h) identificación de los péptidos con His.</p>

<div class="enun" markdown="1">
**c)** Explique los resultados de la figura 4: (a) modificaciones encontradas con cada fuente; (b) cociente entre la forma sin oxidar y la oxidada del mismo péptido; (c) espectros MS/MS del péptido AVEYLLMGIPGDR con la Met oxidada y sin oxidar; (d) una reacción. **(1 punto)**
</div>

[[IMG img/emm02/t2_nadler_f4.jpg 100% fija]]
<p class="cap">Figura 4 del ejercicio. Redibujo de la figura 4 de Nadler <i>et al.</i> 2017 (masas de los fragmentos calculadas; alturas a ojo).</p>

# 8.Soluciones de los ejercicios propuestos

### P1 · Citocromo c acetil-mimético

[[IMG img/emm02/c2_p1.jpg 80%]]
<p class="cap">Debajo, cada proteína del panel A, con el número de su pico (citocromo c humano, PDB 3ZCF, con su hemo y, en amarillo, el residuo 8 o 53). Cambiar Lys por Ala quita 57 Da; cambiarla por Gln no cambia la masa, y por eso el WT, K8Q y K53Q salen en el mismo sitio.</p>

> **a) Respuesta de 10.** Es **MALDI-TOF**. La proteína se cocristaliza con una **matriz** que absorbe el láser. Al disparar, la matriz se vaporiza, arrastra a la proteína a fase gas y le cede un protón: sale casi siempre como **[M+H]⁺**, con **una sola carga**. El **TOF** separa los iones por su tiempo de vuelo (los más pesados tardan más), así que cada proteína da **un pico principal a m/z ≈ M**. La masa incluye el **hemo**, que en los citocromos c va unido **covalentemente** a dos Cys. El WT, K8Q y K53Q dan **≈ 12 237 Da**, y K8A y K53A, **≈ 12 177–12 180 Da**. El cambio **K→A** debería restar 128,17 − 71,08 = **57,09 Da**, y se miden ≈ 57–60 Da: cuadra con la precisión del MALDI a 12 kDa (± 2–3 Da). En cambio, **K→Q** solo cambia la masa en 128,13 − 128,17 = **−0,04 Da**, que es indetectable. Por tanto, el MALDI confirma los mutantes K→A (pero no distingue K8A de K53A, que pierden lo mismo) y **no sirve** para los K→Q.

El pie de figura dice 12 235 y 12 179 Da, y los rótulos del panel, 12 237 y 12 177–12 180 Da: es la misma medida con ± 2 Da.

> **b) Respuesta de 10.** La **tripsina corta detrás de Lys y de Arg**. En la proteína silvestre corta detrás de la Lys8 y sale **IFIMK**. Si el residuo 8 es Ala o Gln, **no corta** ahí, y sale un péptido más largo que **contiene el residuo 8**: **AIFIMK (722 Da)** o **QIFIMK (779 Da)**. La diferencia, 779 − 722 = **57 Da**, es justo Gln − Ala. Con la posición 53 pasa lo mismo: sale el péptido largo con **A (1741 Da)** o con **Q (1799 Da)**. Así se demuestra **qué residuo hay** y **en qué posición**, cosa que la masa de la proteína entera no podía decir.

1799 − 1741 = 58, no 57: es el redondeo de las masas del paper.

> **c) Respuesta de 10.** Todos los mutantes dan el **mismo espectro** que el WT: la banda de **Soret** (≈ 410–415 nm) y, en la forma reducida, las **bandas α y β** (550 y 520 nm). Por tanto, el **entorno del hemo** no ha cambiado, y las proteínas se reducen y se oxidan igual. Concentración (Lambert-Beer): c = A/(ε·l) = 0,578 / (28,92 mM⁻¹ cm⁻¹ × 1 cm) = **0,0200 mM = 20,0 µM**.

### P2 · BPTI y sus disulfuros

[[IMG img/emm02/c2_p2.jpg 80%]]
<p class="cap">BPTI (PDB 5PTI) en tres de los estados de la tabla: cada puente S–S quita 2 H, y cada –SH libre que reacciona con la IAM suma 57 Da (bolitas verdes).</p>

> **a) Respuesta de 10.** Es **ESI-MS**. La muestra en disolución sale por un capilar a varios kV y forma **gotas cargadas**. Al evaporarse el disolvente, las gotas encogen hasta que la repulsión entre cargas las rompe, y al final quedan iones con **muchas cargas**, [M+zH]^z+. Cada molécula da una **envolvente** de picos a distintos m/z (uno por cada valor de z). La **deconvolución** usa dos picos vecinos para calcular z y convierte toda la envolvente en **un solo pico de masa M**.

> **b) Respuesta de 10.** Cada puente disulfuro **resta 2 H** (2,016 Da). **Silvestre:** 6649,3 − 6643,0 = 6,3 ≈ 3 × 2,016 → **3 puentes**. **Mutante:** 6616,4 − 6613,1 = 3,3 ≈ 2 × 2,016 = 4,0 → **2 puentes**, dentro de la precisión (± 1 Da). Cada –SH libre que reacciona con la IAM suma un carboxamidometilo: **+57,02 Da**. **Silvestre:** 6991,5 − 6649,3 = 342,2 = 6 × 57,03 → **6 Cys libres**. **Mutante:** 6844,9 − 6616,4 = 228,5 ≈ 4 × 57,02 → **4 Cys libres**. **Cys→Ser** cambia un S (32,07) por un O (16,00): −16,06 Da por mutación, **−32,1 Da** las dos. 6649,3 − 32,1 = 6617,2, y se miden 6616,4 ✓.

El paper dice que el carboxamidometilo pesa **58 Da**. Eso es lo que pesa el grupo, pero lo que **se suma** es 57, porque sustituye a un H. Con 58 no cuadraría (6 × 58 = 348).

Ojo: en el mutante C38S/C55S quedan las Cys 5, 14, 30 y 51. En la estructura nativa solo la 30 y la 51 están juntas (la 5 y la 14 están a unos 24 Å), así que el segundo puente que indica la masa tiene que ser un puente **no nativo**.

> **c) Respuesta de 10.** Si la forma replegada **no gana masa** con IAM, es que **no le queda ningún –SH libre**: todas las Cys están formando puentes. La **urea 8 M desnaturaliza** la proteína para que la IAM llegue también a las Cys **enterradas**. Sin urea, una Cys libre escondida en el interior no reaccionaría y daría un falso «no hay –SH libres».

### P3 · CNNM4 por SEC-MALS

[[IMG img/emm02/c2_p3.jpg 80%]]
<p class="cap">Lo que hay en cada pico marcado (dominio cNMP de CNNM4, PDB 6G52; la Phe631 de cada cadena, en rojo). La masa medida es intermedia entre monómero y dímero porque los dos se interconvierten deprisa; con F631A el equilibrio se desplaza hacia el monómero.</p>

> **a) Respuesta de 10.** La **SEC** separa por **tamaño (radio hidrodinámico)**, y la masa se obtiene de una **calibración con patrones globulares**: es una masa **aparente**, que falla si la proteína no es globular o interacciona con la columna. En el **SEC-MALS**, a la salida de la columna se miden la **dispersión de luz a varios ángulos** y la **concentración** (índice de refracción o absorbancia). Como la luz dispersada es ∝ **M × c**, la masa sale **en cada punto del pico**, sin calibración y sin suponer ninguna forma: es una masa **absoluta**.

> **b) Respuesta de 10.** El monómero de cNMP pesa 20,9 kDa y el dímero, 41,9 kDa. Se miden **24,7 kDa** a 1 mg/mL y **33,9 kDa** a 10 mg/mL: valores **intermedios** que **suben con la concentración**. Es un **equilibrio monómero ⇄ dímero rápido**: el MALS ve la masa media, y al concentrar, el equilibrio se desplaza hacia el dímero. Con f = M<sub>medida</sub>/M<sub>mono</sub> − 1: **silvestre**, f = **0,18** y **0,62**; **F631A**, f = **0,04** y **0,26**. La mutación **dimeriza mucho menos**, porque en el panel A la **Phe631** está en el centro de la **interfaz** del dímero (entre las hebras β4 y β5 de las dos subunidades, rodeada de residuos hidrofóbicos). Cambiarla por Ala debilita la interfaz.

> **c) Respuesta de 10.** En BAT-cNMP-Ctail, f = **0,07** y **0,33** (silvestre), y **0,03** y **0,27** (F631A): la mutación casi no cambia nada, porque esta construcción tiene **otra interfaz de dimerización**, el **módulo de Bateman**, que sigue intacto. La masa **baja a lo largo del pico** porque el equilibrio es rápido: la parte más concentrada del pico (y la delantera, donde sale el dímero, que es más grande) tiene más dímero, y la cola, más diluida, tiene más monómero. Una línea de masa **plana** indicaría una especie homogénea.

### P4 · CD2AP

> **a) Respuesta de 10.** En la **SEC**, la columna está rellena de bolitas porosas: las moléculas grandes no entran en los poros y salen **antes**, y las pequeñas recorren los poros y salen **después**. Se separa por **radio hidrodinámico**. La proteína silvestre eluye a **≈ 13 mL**, con un hombro hacia 12 mL, y K301M a **≈ 16 mL**: el mutante es **mucho más pequeño**. Comparado con los patrones (1B), el silvestre sale entre los más grandes. Pero CD2AP es en buena parte **desordenada**, y una proteína desordenada ocupa mucho más volumen que una globular de la misma masa: **la SEC sobreestima su masa**, así que no se puede convertir el volumen de elución en un número de subunidades. El **gel nativo** (sin SDS, las proteínas conservan su estado de oligomerización) lo confirma: el silvestre forma sobre todo especies muy grandes (> 669 kDa, que apenas entran en el gel, más a 12 µM), y K301M da bandas más pequeñas (≈ 440 y ≈ 150 kDa).

[[IMG img/emm02/c2_p4_sec.jpg 88%]]
<p class="cap">Lo que eluye en cada pico (CD2AP dibujada con sus tres dominios SH3 reales, PDB 3U23, unidos por tramos desordenados): el silvestre sale antes porque forma oligómeros grandes; K301M, sobre todo dímeros.</p>

> **b) Respuesta de 10.** El **SEC-MALS** da la **masa absoluta** en cada punto del pico, sin depender de la forma, que es justo el problema de la figura 1. **Silvestre:** la masa va de **≈ 650 kDa** en el frente del pico a **≈ 200 kDa** en la cola (media ≈ 400–450 kDa): con un monómero de 73 kDa son **unas 5–7 subunidades** de media. Como la masa **no es constante**, es una **mezcla heterogénea** de oligómeros de distintos tamaños, que pueden estar en equilibrio. **K301M:** **≈ 150–200 kDa** y la línea es casi **plana**: una especie más homogénea, de **2–3 subunidades** (sobre todo dímero). La mutación **rompe los oligómeros grandes**. El pico pequeño de dispersión a ≈ 45 min, sin apenas señal de índice de refracción, son **agregados grandes**, que dispersan mucha luz aunque haya muy poca masa (la luz dispersada es ∝ M × c).

[[IMG img/emm02/c2_p4_mals.jpg 88%]]
<p class="cap">Los mismos oligómeros vistos con el MALS: en el silvestre la masa cambia a lo largo del pico (oligómeros de varios tamaños); en K301M es casi constante.</p>

El paper da tres rangos distintos para la proteína silvestre: 300–500 kDa en el texto, 350–600 en el pie y ≈ 650–200 en la gráfica.

> **c) Respuesta de 10.** El **DLS** ilumina la muestra con un láser y mide cómo **fluctúa** la intensidad dispersada por el movimiento browniano de las partículas. La **función de autocorrelación** decae más deprisa cuanto más rápido se mueven, lo que da el **coeficiente de difusión**, y con **Stokes-Einstein**, el **radio hidrodinámico**. Las dos proteínas tienen **dos poblaciones**, de **≈ 8–10 nm** y de **≈ 60–80 nm**. La distribución está **ponderada por intensidad**, y la intensidad crece con **r⁶**: una partícula de 70 nm dispersa millones de veces más que una de 8 nm. La población grande **domina la señal pero es minoritaria en número y en masa**. Los oligómeros del SEC-MALS (≈ 400 kDa, que en una proteína globular serían ≈ 5–6 nm de radio, y algo más al ser desordenada) se corresponden con el pico **pequeño**. Los radios de **54 y 37 nm** no describen la especie mayoritaria: son agregados. **Errores:** (1) el **PDI no tiene unidades**: es 0,285, no «0,285 %», y un PDI > 0,2 indica una muestra polidispersa; (2) en **urea 8 M**, una cadena desplegada de 73 kDa (≈ 640 residuos) tendría un radio de **≈ 9 nm**, no de 100–120 nm: un pico único a 100 nm indica que en urea **la proteína agrega**, no que esté «expandida».

[[IMG img/emm02/c2_p4_dls.jpg 88%]]
<p class="cap">Qué da cada pico del DLS: el pequeño, los oligómeros (la mayoría de la proteína); el grande, unos pocos agregados que, por ser grandes, dispersan casi toda la luz.</p>


### P5 · CysHv

[[IMG img/emm02/c2_p5.jpg 80%]]
<p class="cap">Las dos especies de los paneles A y D (cistatina C humana: monómero, PDB 3GAX; dímero por intercambio de dominios, PDB 1G96). El dímero es alargado, por eso sale algo antes de lo que le tocaría en la SEC y su diámetro en el DLS casi duplica el del monómero.</p>

> **a) Respuesta de 10.** A 0 °C hay **un solo pico** a ≈ 14,4 mL, junto al patrón de 13,7 kDa: es el **monómero** (12,3 kDa). A 37 °C, el pico del monómero baja y aparece otro a **≈ 11,7 mL**, entre los patrones de 44 y 29 kDa: es el **dímero** (24,6 kDa). Sale algo más grande de lo esperado porque la SEC da masas **aparentes**, y un dímero alargado (por intercambio de dominios) tiene un radio hidrodinámico mayor que uno globular. En el panel B, el dímero **aumenta con el tiempo**, con la **temperatura** (A) y con la **concentración** (≈ 28 % a 0,4 g/L y ≈ 48 % a 1,2 g/L tras 72 h): es una asociación entre dos moléculas, que se favorece al concentrar. **No es un equilibrio rápido**: tarda **días**, y en la SEC salen **dos picos separados** (si se interconvirtieran durante la carrera, saldría un pico intermedio).

> **b) Respuesta de 10.** En condiciones **reductoras** (que rompen los puentes disulfuro) sale **una sola banda** de ≈ 14 kDa en todas las muestras. En condiciones **no reductoras**, casi todo sigue siendo monómero, y solo a 1,2 g/L aparece una banda **muy débil** a ≈ 27–30 kDa. Como la SEC ve hasta un **≈ 48 % de dímero**, la mayor parte del dímero **no está unida por puentes disulfuro**: se separa con el SDS, así que es **no covalente** (encaja con un intercambio de dominios). La proteína migra **más abajo** (≈ 11 kDa) en condiciones no reductoras porque los **puentes disulfuro internos** la mantienen **compacta** incluso en SDS, y una proteína compacta corre más que una cadena estirada.

> **c) Respuesta de 10.** El **DLS** mide las **fluctuaciones** de la luz dispersada por el movimiento browniano: de su autocorrelación sale el **coeficiente de difusión** y, con Stokes-Einstein, el **diámetro hidrodinámico**. En el panel D, el monómero tiene un máximo en **≈ 2,1 nm** y el dímero, en **≈ 3,9 nm**: el dímero es claramente mayor, lo que confirma que son dos especies distintas. El cociente (≈ 1,9) es mucho mayor que el de dos esferas compactas (2^(1/3) ≈ 1,26), lo que apunta a un dímero **alargado**, como uno por intercambio de dominios. **No estoy de acuerdo** con que coincida con el modelo: el monómero da **2,1 nm frente a 3,80 nm**. Además, una proteína globular de 12 kDa tiene un diámetro de **≈ 3 nm**, así que 2,1 nm es **demasiado pequeño**. La distribución **en número** desplaza los picos hacia los tamaños pequeños, y los propios autores dan **3,75 nm** de media en otra figura del mismo paper.


### P6 · IgE por DLS

[[IMG img/emm02/c2_p6.jpg 80%]]
<p class="cap">Lo que hay en cada muestra, con el número de su pico (el anticuerpo se dibuja con la estructura de una IgG, PDB 1IGT, que tiene la misma forma en Y).</p>

> **a) Respuesta de 10.** El **DLS** mide las fluctuaciones de la luz dispersada por las partículas que se mueven por **movimiento browniano**. De la **función de autocorrelación** sale el coeficiente de difusión y, con **Stokes-Einstein**, el **diámetro hidrodinámico**. El **Z-average** es el diámetro medio que da el ajuste por **cumulantes**, ponderado por **intensidad**. El **PDI** (índice de polidispersión, sin unidades, de 0 a 1) mide **lo ancha que es la distribución**: < 0,1, una muestra monodispersa; > 0,2–0,3, una mezcla de tamaños.

> **b) Respuesta de 10.** **Sin tratar:** pico principal a **16,5 nm** y Z-average de ≈ **14 nm**, lo esperable para un anticuerpo de 190 kDa: está **monomérico**. **56 °C:** todo el pico se desplaza a **34,5 nm** (Z ≈ 29 nm): el anticuerpo forma **oligómeros o agregados solubles** pequeños. **80 °C:** pico a **29 nm** (Z ≈ 24 nm), y además el **NTA** cuenta muchas partículas de **50–250 nm**: **agregados grandes**. **Congelación-descongelación:** pico a **17,5 nm** y Z ≈ 15 nm, sin diferencias significativas con la muestra sin tratar: el anticuerpo **resiste** este tratamiento.

> **c) Respuesta de 10.** **No.** El PDI mide la **anchura relativa** de la distribución, no si la proteína está bien. Al calentar, **toda** la población se ha hecho más grande a la vez, y la distribución es más estrecha en proporción, pero la proteína está **agregada** (el Z-average se ha duplicado). Hay que mirar **siempre el tamaño y el PDI juntos**. Los picos de **≈ 1 nm** son demasiado pequeños para una proteína de 190 kDa: son componentes del **tampón** o ruido del ajuste. Los de **> 1000 nm** son **polvo o agregados muy grandes**, en el límite de lo que el DLS puede medir. En intensidad parecen pequeños, pero no se deben interpretar como especies de la muestra.


### P7 · OAS2 por AUC

[[IMG img/emm02/c2_p7.jpg 50%]]
<p class="cap">El único pico, a 6,5 S, es el dímero de OAS2 (PDB 9H1Z): no aparece monómero a ninguna concentración.</p>

> **a) Respuesta de 10.** Es **velocidad de sedimentación** en una **ultracentrífuga analítica**. Se centrifuga a alta velocidad y se sigue con un sistema óptico **cómo avanza el frente** de proteína hacia el fondo. Del análisis de la serie de perfiles se obtiene la **distribución c(s)**: cuánta proteína hay con cada **coeficiente de sedimentación s**, que depende de la **masa y de la forma**.

> **b) Respuesta de 10.** A las **cuatro concentraciones** (un intervalo de 8 veces) sale **un único pico estrecho** en el **mismo valor, 6,5 S**, cuyo tamaño solo crece con la concentración. No aparece ningún pico de monómero, y el pico **no se desplaza ni se ensancha**. Si hubiera un equilibrio monómero ⇄ dímero en este intervalo, el pico se movería con la concentración (como el SEC-MALS de CNNM4). Por tanto, es **una sola especie estable**: si es un dímero, su K<sub>D</sub> está **muy por debajo** de 0,16 g/L. El valor de s **no basta** para decir que es un dímero, porque depende de la masa **y de la forma**: hace falta combinarlo con la fricción (el coeficiente friccional f/f₀), con el **equilibrio de sedimentación** o con el **SEC-MALS** para obtener la masa.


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
