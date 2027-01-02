<div class="cab" markdown="1">
<div class="t1">Tema 4 : Morfología externa: SAXS</div>
<div class="t2">2º CURSO / PRIMER CUATRIMESTRE</div>
<div class="n">JAVIER FALERO ÁLVAREZ</div>
<div class="g">GRADO EN BIOQUÍMICA · ESTRUCTURA DE MACROMOLÉCULAS</div>
<hr>
</div>

[[TOC]]

<div class="newpage"></div>

# 1.Para qué sirve el SAXS <span class="ex">· ha caído en examen</span>

## 1.1 La idea de todo el tema

Las proteínas tienen formas y tamaños muy distintos: la lisozima es una bolita, el colágeno un bastón larguísimo, la hemoglobina un tetrámero compacto y la aspartato transcarbamilasa un enorme complejo con forma de triángulo. La **forma** está ligada a la **función**, así que necesitamos técnicas que nos digan **qué tamaño y qué forma tiene una macromolécula**.

[[IMG img/emm04/d04.jpg 62%]]
<p class="cap">Diversidad de formas y tamaños de proteínas, todas a la misma escala (barra de 5 nm).</p>

El **SAXS** (*Small-Angle X-ray Scattering*, **dispersión de rayos X a bajo ángulo**) hace exactamente eso: se ilumina con rayos X una **disolución** de la proteína, sin cristalizarla, y se mide cómo **se desvía** la luz a ángulos muy pequeños. De ese patrón se saca el **tamaño**, la **forma**, si la proteína está **plegada o desordenada** y si hay **agregados**.

La diferencia con los **rayos X de cristalografía** (Tema 6) es clave: en el cristal todas las moléculas están ordenadas y la difracción da posiciones atómicas. En disolución las moléculas **giran al azar**, la señal se **promedia** en todas las orientaciones y solo queda información de **baja resolución** (> 1 nm): la «silueta» de la molécula, no sus átomos.

[[IMG img/emm04/c4_idea.jpg 100% fija]]
<p class="cap">Por qué el SAXS solo da la forma. En un cristal todas las moléculas están en la misma orientación y se pueden ver los átomos (izquierda). En disolución hay millones de moléculas girando al azar (centro): la señal de cada orientación se suma con todas las demás y lo que queda es una «silueta» borrosa, de 1–2 nm de resolución (derecha).</p>

## 1.2 Dónde encaja frente a otras técnicas

[[IMG img/emm04/d06.jpg 62%]]
<p class="cap">Escala de tamaños que cubre cada técnica estructural. El SAXS va de ~1 nm a algunos cientos de nm: de macromoléculas a orgánulos pequeños.</p>

El SAXS cubre el **hueco** entre la microscopía (objetos grandes, poca resolución) y la cristalografía o la RMN (resolución atómica, pero con límites: hay que cristalizar, o la proteína tiene que ser pequeña). **¿Para qué sirve el SAXS?**

- es una técnica estructural de **baja resolución**, que se convierte en **alta resolución si se combina con modelos moleculares** (estructuras de rayos X, RMN o AlphaFold, apartado 9);
- da la **arquitectura** (forma) de la macromolécula;
- **no tiene límite de tamaño**, al contrario que la RMN;
- informa de la **calidad de la muestra** (agregados, polidispersidad);
- da **dimensiones**: **radio de giro (R<sub>G</sub>)**, **distancia máxima entre átomos (D<sub>max</sub>)**, **volumen**, **masa molecular** y **longitud**;
- informa de la **flexibilidad conformacional**.

**Ventajas:** la proteína está **en disolución**, en condiciones casi fisiológicas, y se puede cambiar el tampón, añadir un ligando, calentar o mezclar rápido (SAXS resuelto en el tiempo). **Inconvenientes:** baja resolución, y necesita muestras **muy puras y monodispersas**, porque cualquier agregado domina la señal (apartado 6).

# 2.Medir tamaño: radio de giro y D<sub>max</sub> <span class="ex">· ha caído en examen</span>

## 2.1 El radio de giro (R<sub>G</sub>)

Una esfera tiene un radio, pero una proteína real es irregular: ¿qué «radio» se le da? Se usa el **radio de giro (R<sub>G</sub>)**, que es, dicho de forma sencilla, **lo lejos que están, de media, los átomos del centro de la molécula**.

Cómo se calcula: se toma el centro de la molécula, se mide la distancia r de cada átomo a ese centro, se eleva cada distancia al cuadrado, se hace la media y se saca la raíz:

**R<sub>G</sub> = √(media de r²) = √(Σ mᵢ·rᵢ² / Σ mᵢ)**

(cada átomo cuenta según su masa mᵢ; en SAXS, según sus electrones, pero en una proteína viene a ser lo mismo). Se usa la media de los cuadrados y no la media normal porque así pesan más los átomos alejados, que son los que dicen si la molécula es grande o alargada.

**Qué hay que retener:** cuanto más **grande** es la molécula, mayor es su R<sub>G</sub>; y a igual masa, una molécula **alargada** o **desplegada** tiene un R<sub>G</sub> **mayor** que una compacta, porque tiene átomos más lejos del centro. Valores típicos: una proteína globular de 15 kDa tiene un R<sub>G</sub> de unos 15 Å; desplegada, puede doblarlo.

[[IMG img/emm04/c4_rg.jpg 100% fija]]
<p class="cap">El radio de giro en 3D. Izquierda: cada bolita es un átomo (Cα), coloreada de azul (cerca del centro) a rojo (lejos); las líneas negras son algunas de las distancias r<sub>i</sub> al centro. R<sub>G</sub> es la raíz de la media de todos los r<sub>i</sub>², y la esfera amarilla tiene ese radio. Centro y derecha: la <b>misma cadena</b> de 129 residuos plegada (lisozima, R<sub>G</sub> ≈ 14 Å) y desplegada al azar (R<sub>G</sub> ≈ 34 Å). Al desplegarse, la masa se aleja del centro y el R<sub>G</sub> se dispara: así se ve por SAXS que una proteína se ha desnaturalizado.</p>

## 2.2 La distancia máxima (D<sub>max</sub>)

**D<sub>max</sub>** es la **mayor distancia entre dos átomos** de la molécula (D<sub>max</sub> = Max(d<sub>i,j</sub>)): la «longitud» de la molécula de punta a punta.

Comparar los dos números da la **forma**:

- en una **esfera**, D<sub>max</sub> ≥ 2·R<sub>G</sub> (para una esfera maciza de radio R, R<sub>G</sub> = √(3/5)·R ≈ 0,77·R, así que D<sub>max</sub> = 2R ≈ 2,6·R<sub>G</sub>);
- en un objeto **alargado** (un elipsoide, un bastón), **D<sub>max</sub> >> 2·R<sub>G</sub>**.

[[IMG img/emm04/x4_rg.jpg 96% fija]]
<p class="cap">R<sub>G</sub> (esfera amarilla, radio = R<sub>G</sub>) y D<sub>max</sub> (línea azul entre los dos Cα más alejados) calculados sobre estructuras reales del PDB. La lisozima (129 residuos) es globular. La calmodulina (144 residuos, casi la misma masa) tiene forma de pesa: dos dominios separados por una hélice larga. Su R<sub>G</sub> y su D<sub>max</sub> son mucho mayores, aunque pese casi lo mismo.</p>

Fíjate en el ejemplo: **misma masa, tamaño muy distinto**. Por eso el SAXS no solo «pesa» la proteína: dice **cómo está repartida** esa masa.

<div class="idea" markdown="1">
**Para el examen:** si te dan un R<sub>G</sub> y un D<sub>max</sub>, compáralos. D<sub>max</sub>/R<sub>G</sub> ≈ 2,6–3 → **globular**. D<sub>max</sub>/R<sub>G</sub> mucho mayor → **alargada, con varios dominios o desordenada**. Y si el R<sub>G</sub> **cambia** al añadir algo (un ligando, un ion, un desnaturalizante), la proteína **ha cambiado de tamaño o de forma**.
</div>

# 3.Un poco de física: la dispersión y el vector q <span class="ex">· ha caído en examen</span>

## 3.1 Qué se mide: hacia dónde se desvían los rayos X

Cuando los rayos X atraviesan la disolución, casi todos pasan **rectos**. Unos pocos chocan con los electrones de la proteína y **salen desviados** un pequeño ángulo, sin perder energía (es decir, con la **misma λ**): es la **dispersión elástica**. **El SAXS es dispersión elástica.** (Si además perdieran energía, sería **inelástica**.)

El ángulo entre el haz que entra y el que sale desviado se llama **2θ**. Lo que mide el SAXS es **cuánta intensidad sale a cada ángulo**. Y la gracia es que ese reparto depende del **tamaño y la forma** de la molécula.

**Una analogía.** Piensa en la sombra de una mano delante de una linterna, pero al revés: aquí no se mira la sombra, sino el «halo» de luz desviada alrededor del haz. Un objeto grande desvía la luz poco, hacia ángulos muy pequeños, cerca del centro; un objeto pequeño la desvía más, hacia ángulos mayores. Por eso el tamaño de la molécula se lee en **cómo cae la intensidad al alejarse del centro**.

<div class="leer" markdown="1">
**De dónde sale el nombre «transferencia de momento»** <span class="nx">· solo leer</span><br>Una onda tiene un **número de onda k = 2π/λ** y transporta un **momento** (p = h/λ = ħ·k, de De Broglie). El vector **k** apunta hacia donde viaja la onda. Al desviarse, la onda cambia de dirección y por tanto de momento: la diferencia entre el k que entra y el que sale es la **transferencia de momento**, **Q = k<sub>i</sub> − k<sub>f</sub>**.
</div>

<div class="warn" markdown="1">
**OJO con la notación:** en muchos textos y papers la transferencia de momento se llama **S** en lugar de **Q** (o q minúscula). Es lo mismo. Y fíjate en las **unidades**: puede venir en **Å⁻¹** o en **nm⁻¹**, y **1 Å⁻¹ = 10 nm⁻¹**. Un R<sub>G</sub> sacado con q en nm⁻¹ sale en nm.
</div>

## 3.2 El eje x de todas las gráficas: q

En vez de dar el ángulo, en SAXS se usa siempre una magnitud que combina el **ángulo** y la **longitud de onda**:

**q = 4π·sen θ / λ**

(sale de la geometría del triángulo que forman el haz que entra y el que sale, con |k<sub>i</sub>| = |k<sub>f</sub>| = 2π/λ porque la λ no cambia). Se usa q y no el ángulo porque así los experimentos hechos con distinta λ caen en la misma escala y se pueden comparar. **q pequeño = ángulo pequeño, cerca del haz directo.**

## 3.3 Lo más importante: q pequeño = distancias grandes

Esta es la clave para leer **cualquier** gráfica de SAXS: q funciona «al revés» que las distancias (igual que en la ley de Bragg del Tema 6, donde distancias pequeñas daban ángulos grandes). Una zona de la curva con un valor de q informa sobre distancias del orden de **d ≈ 2π/q**. Por ejemplo, q = 0,05 Å⁻¹ corresponde a d ≈ 125 Å (el tamaño de una proteína entera); q = 0,5 Å⁻¹, a d ≈ 12 Å (detalles internos):

- **q pequeño** (ángulos muy pequeños) → **distancias grandes** → el **tamaño global** de la molécula;
- **q grande** → **distancias pequeñas** → **detalles internos**.

Por eso para ver proteínas (decenas de Å) hacen falta **ángulos muy pequeños**: de ahí el nombre de la técnica.

[[IMG img/emm04/c4_regiones.jpg 100% fija]]
<p class="cap">Curva de SAXS de la lisozima (calculada a partir de 1LYZ) con las tres zonas. Arriba, la distancia aproximada que «mira» cada q (d ≈ 2π/q). A la derecha, lo que «ve» cada zona, con el mismo color de fondo: a q bajo solo el <b>tamaño global</b> (una esfera de radio R<sub>G</sub>), en la zona media la <b>forma</b> (la silueta de baja resolución) y a q alto los <b>detalles internos</b> (hélices, láminas), que en la práctica casi no se ven porque hay muy poca señal.</p>

## 3.4 Quién dispersa: los electrones

Los rayos X los dispersan los **electrones** de los átomos: cuantos más electrones tiene un átomo (mayor **número atómico Z**), más dispersa. Consecuencias:

- la dispersión depende de la **composición (Z)**, del **tamaño y la forma** y de la **flexibilidad**, y de la **λ**;
- la intensidad **decae de forma monótona** al aumentar Q.

Una consecuencia importante: lo que cuenta es la **diferencia de densidad electrónica** entre la proteína y el disolvente (el **contraste**). La proteína tiene algo más de electrones por volumen que el agua, y los ácidos nucleicos bastante más (por los fosfatos). Por eso el ADN y el ARN se ven muy bien por SAXS (ejercicio P3).

[[IMG img/emm04/c4_contraste.jpg 100% fija]]
<p class="cap">El contraste. El agua también tiene electrones, así que la proteína solo «se ve» por la diferencia entre su densidad electrónica y la del agua (flecha). El ADN, con sus fosfatos, tiene muchos más electrones por volumen y da mucha más señal.</p>

# 4.El experimento <span class="ex">· ha caído en examen</span>

## 4.1 Cómo se mide

Un haz de rayos X **monocromático** (λ ≈ 1 Å, normalmente de un **sincrotrón**) atraviesa un **capilar** con la proteína en disolución. Casi todo el haz pasa recto y se para en el **beam stop**. Una pequeña parte se dispersa y llega a un **detector 2D**, donde forma **anillos** concéntricos (las moléculas giran al azar, así que la dispersión es igual en todas las direcciones alrededor del haz). Se **promedia cada anillo** y queda una curva de **intensidad frente a q**: el **perfil de SAXS, I(q)**.

[[IMG img/emm04/c4_montaje.jpg 100% fija]]
<p class="cap">Montaje de un experimento de SAXS: esquema (izquierda) y el mismo montaje en 3D (derecha). El haz atraviesa el capilar con la proteína y los rayos dispersados llegan al detector. Como en disolución hay moléculas en <b>todas las orientaciones</b>, el patrón son <b>anillos</b>, no puntos: cada anillo corresponde a un ángulo 2θ, es decir, a un valor de q, y promediando cada anillo se obtiene I(q).</p>

## 4.2 Restar el tampón

El agua y las sales del tampón **también dispersan**. Por eso se mide la **muestra** (proteína + tampón) y luego **el tampón solo**, y se **resta**: lo que queda es la señal de la proteína. El tampón tiene que ser **idéntico** (lo ideal es usar el de la última diálisis o el de la columna), porque cualquier diferencia queda como un error en la curva, sobre todo a q alto, donde la señal de la proteína es muy débil.

[[IMG img/emm04/d16.jpg 66%]]
<p class="cap">Esquema del experimento y curvas reales de la albúmina sérica bovina (BSA, Mertens <i>et al.</i> 2010): (1) muestra, (2) tampón, (3) diferencia, que es el perfil de la proteína. A q alto la diferencia es casi todo ruido.</p>

[[IMG img/emm04/c4_resta.jpg 92%]]
<p class="cap">Lo mismo, con lo que hay dentro del capilar. Se mide primero el capilar <b>solo con tampón</b> (agua y sales: dispersa poco y casi igual a todos los ángulos, curva roja) y luego <b>con la proteína</b> (curva negra). La proteína es solo una pequeña parte de los electrones del capilar, así que su señal (azul) es la <b>diferencia</b> entre dos curvas casi iguales: a q alto, donde la proteína apenas dispersa, solo queda ruido.</p>

La ecuación que une la curva con la estructura:

**I(Q) = 4π ∫₀^D<sub>max</sub> P(r) · sen(qr)/(qr) dr**

No hay que saber usarla, solo entender lo que dice: la curva I(q) es una **suma de todas las distancias r** que hay dentro de la molécula, pesadas por cuántas veces aparece cada distancia, **P(r)** (apartado 8).

<div class="examen" markdown="1">
📌 **Ha salido en examen.** Enero 2025, apartado 1.1: «Explicar brevemente de qué técnica se trata, qué son las variables que aparecen como ordenada y abscisa en la gráfica y qué información aporta (1 punto)». La respuesta es lo de los apartados 1, 3 y 4: SAXS, dispersión **elástica**; abscisa **q = 4π·sen θ/λ** (Å⁻¹); ordenada **I(q)**, la intensidad dispersada (en escala log). Resuelto en **EX-1**.
</div>

## 4.3 La calidad de la muestra es clave

**La calidad de la muestra es clave.** La intensidad dispersada por una partícula crece con el **cuadrado de su masa** (apartado 5.2), así que **un 1 % de agregados grandes puede dominar toda la curva a q bajo**. Por eso:

- la muestra tiene que ser **monodispersa** (una sola especie). Se comprueba antes con **SEC** y **DLS** (Tema 2);
- muchos sincrotrones hacen **SEC-SAXS**: la muestra pasa por una columna de exclusión molecular justo antes del haz, se mide una curva cada pocos segundos y solo se usan las del **centro del pico**, donde el R<sub>G</sub> es constante. Así se separan los agregados y la proteína se mide pura (ejercicios P4 y P7).

[[IMG img/emm04/c4_calidad.jpg 100% fija]]
<p class="cap">Lo que hay en el tubo en cada caso. Si todas las moléculas son iguales (verde), la curva es la de una molécula. Si hay una mezcla de especies (naranja), la curva es un promedio y el R<sub>G</sub> y la masa salen intermedios. Si hay aunque sea un agregado grande (rojo), como dispersa en proporción al cuadrado de su masa, domina toda la curva a q bajo.</p>

# 5.La curva I(q): tamaño, masa y forma <span class="ex">· ha caído en examen</span>

## 5.1 La forma de la curva depende de la forma de la molécula

El perfil de intensidad frente a q **depende de la forma y del tamaño** de la molécula. Moléculas con formas distintas dan curvas distintas:

[[IMG img/emm04/d17.jpg 48%]]
<p class="cap">Curvas calculadas para cuerpos de la misma masa con formas distintas. La esfera (negro) da oscilaciones muy marcadas; el elipsoide alargado (rojo) y el achatado (azul), oscilaciones más suaves; dos esferas juntas (verde), otro patrón; y un bastón largo (celeste), una caída casi recta sin oscilaciones.</p>

Lo mismo con proteínas reales:

[[IMG img/emm04/c4_formas.jpg 100% fija]]
<p class="cap">Curvas calculadas a partir de estructuras del PDB. A: a la misma concentración en mg/mL, la intensidad a q → 0 es mayor cuanto mayor es la masa (el trímero de RSL, con 270 residuos, el doble que la lisozima). B: normalizadas a I(0), se ve solo la forma: la lisozima y el trímero compactos caen con oscilaciones, la calmodulina alargada cae antes, y la cadena desplegada cae poco a poco y sin oscilaciones. A la derecha, las cuatro moléculas con las que se han calculado las curvas: las dos compactas (lisozima y trímero) son las que tienen un <b>mínimo marcado</b>; la calmodulina, con forma de pesa, y la cadena desplegada no lo tienen.</p>

La intensidad cae muchísimo (miles de veces) desde q pequeño a q grande, así que el eje y se pone en **escala logarítmica**: cada marca del eje es 10 veces la anterior. Cómo leer una curva I(q) así:

1. **El principio (q → 0), I(0):** cuanto más alto, **más masa** (a igual concentración).
2. **Lo rápido que cae al principio:** cuanto antes cae, **más grande** es la molécula (mayor R<sub>G</sub>).
3. **Oscilaciones (mínimos y máximos) en la zona media:** son propias de moléculas **compactas, plegadas y rígidas**. Una cadena **desordenada** cae suave, sin oscilaciones.

[[IMG img/emm04/d18.jpg 62%]]
<p class="cap">Curvas de SAXS de muchas proteínas reales (colores) y el perfil calculado a partir de su estructura (negro), con las estructuras a la derecha. Cada forma deja una «huella» distinta. Para sacarle todo el partido hay que comparar con estructuras tridimensionales (apartado 9).</p>

## 5.2 I(0): la masa y el estado de oligomerización

La intensidad extrapolada a q = 0, **I(0)**, es proporcional a la **concentración** de partículas por el **cuadrado de su masa**. Si la concentración se da en mg/mL (masa por volumen), queda:

**I(0) / c ∝ M**

La proporcionalidad I(0)/c ∝ M es la base para estimar la masa. Para sacar la masa absoluta hay que **calibrar** (con agua o con una proteína patrón de masa conocida, como la BSA o la lisozima), o usar métodos que no dependen de la concentración (el **volumen de Porod**, apartado 7.3).

**Para qué sirve:** para saber el **estado de oligomerización**. Si una proteína pasa de **monómero a trímero** a la misma concentración en mg/mL, **I(0)/c se multiplica por 3**:

[[IMG img/emm04/c4_I0.jpg 88%]]
<p class="cap">Curvas calculadas de una subunidad de la lectina RSL y del trímero completo (2BT9), a la misma concentración en mg/mL; a la derecha, las dos partículas. El trímero tiene I(0)/c tres veces mayor, cae antes (es más grande) y tiene oscilaciones más marcadas (es muy compacto y simétrico).</p>

En un SEC-SAXS se puede hacer en cada punto del pico: con la concentración (del UV) y la I(0) (del SAXS) se calcula el **número de subunidades N** (ejercicio P4, la transtiretina, N = 4).

<div class="examen" markdown="1">
📌 **Ha salido en examen.** Enero 2025, apartado 1.2: la lectina RSLex* con mucho Q7 da una curva que **sube mucho a q bajo** (aumenta I(0)), mientras que RSL* casi no cambia. Subir a q bajo = partículas **más grandes y más pesadas**: el Q7 «cose» varios trímeros de RSLex* en disolución. Resuelto en **EX-1**.
</div>

# 6.La gráfica de Guinier: R<sub>G</sub>, I(0) y agregados <span class="ex">· ha caído en examen</span>

## 6.1 La aproximación de Guinier

A q muy pequeño, cualquier partícula cumple una ley sencilla, la **aproximación de Guinier**:

**I(q) = I(0) · exp(−q²·R<sub>G</sub>²/3)**

Tomando logaritmos:

**ln I(q) = ln I(0) − (R<sub>G</sub>²/3)·q²**

¿Por qué tomar logaritmos? Porque una curva exponencial es difícil de leer a ojo, pero su logaritmo es una **recta**, y de una recta se saca fácilmente la pendiente y el corte con el eje. Es la ecuación de una **recta** si se representa **ln I frente a q²**: es la **gráfica de Guinier**. De ella salen dos números:

- la **pendiente = −R<sub>G</sub>²/3**, así que **R<sub>G</sub> = √(−3 · pendiente)**;
- el **corte con el eje** (q = 0) = **ln I(0)**.

Solo vale a q pequeño: en la zona **q·R<sub>G</sub> < 1,3**.

[[IMG img/emm04/c4_guinier.jpg 100% fija]]
<p class="cap">Gráfica de Guinier calculada para la lisozima. Una buena muestra da una recta (negro); con un 1 % de agregados enormes la curva sube a q bajo (rojo); si las moléculas se repelen (muestra concentrada, poca sal), baja a q bajo (azul). La línea verde marca el límite q·R<sub>G</sub> = 1,3. A la derecha, qué hay en el tubo en cada caso: moléculas sueltas e iguales (recta) o, además, unas pocas partículas <b>enormes</b> formadas por muchas moléculas pegadas. Aunque sean pocas, dispersan muchísimo a q bajo (I(0) crece con el cuadrado de la masa de cada partícula), y por eso la curva se dispara cerca de q = 0.</p>

## 6.2 Lo que dice la forma de la gráfica de Guinier

La gráfica de Guinier es el **primer control de calidad** de un experimento de SAXS, porque indica el **estado de agregación**:

- **Recta** en toda la zona de Guinier → muestra **monodispersa**, en buen estado. Se puede fiar uno del R<sub>G</sub>.
- **Se curva hacia arriba a q bajo** (sube a la izquierda) → hay **agregados** o partículas mucho más grandes. Los agregados pesan tanto que dominan la señal a q bajo y el R<sub>G</sub> que sale es falso (demasiado grande).
- **Se curva hacia abajo a q bajo** → **repulsión entre moléculas**: la muestra está demasiado **concentrada** o con **poca fuerza iónica**, y las moléculas se mantienen separadas entre sí. Hay que **diluir** o añadir sal. El R<sub>G</sub> sale falso (demasiado pequeño).

[[IMG img/emm04/d19.jpg 54%]]
<p class="cap">Arriba, albúmina: (1) agregada, (2) en buen estado, (3) diluida con repulsión. A la derecha, su gráfica de Guinier: la agregada se curva hacia arriba, la buena es recta y la repulsiva se aplana a q bajo. Abajo, lisozima plegada y desnaturalizada (apartado 7). Ojo: aquí q se llama s y va en nm⁻¹.</p>

<div class="examen" markdown="1">
📌 **Ha salido en examen.** Enero 2025, apartado 1.2: la curva verde de RSLex* sube mucho a q bajo, como una albúmina agregada. Pero aquí no es «basura»: es un **ensamblaje controlado** de trímeros mediado por el Q7, porque depende de la cantidad de Q7 y no aparece en RSL*. Resuelto en **EX-1**.
</div>

# 7.La gráfica de Kratky: ¿plegada o desordenada? <span class="nx">· no ha caído</span>

## 7.1 Qué se representa

En la **gráfica de Kratky** se representa **q²·I(q) frente a q**. Multiplicar por q² amplifica la zona media de la curva y deja ver muy bien si la proteína está **plegada** o **desplegada**:

- **Proteína plegada y globular:** sube, hace un **pico en forma de campana** y **vuelve a bajar** hacia cero. Es porque una partícula compacta tiene una superficie definida y su intensidad cae muy deprisa (como q⁻⁴, la **ley de Porod**).
- **Proteína desplegada** (cadena al azar, IDP): sube y se queda en una **meseta**, o **sigue subiendo** a q alto, sin volver a bajar. Una cadena flexible cae mucho más despacio (como q⁻²).
- **Parcialmente plegada o con partes flexibles** (dominios unidos por conectores, colas desordenadas): un pico, pero que **no vuelve a cero**, o varios picos.

[[IMG img/emm04/c4_kratky.jpg 100% fija]]
<p class="cap">Gráficas de Kratky calculadas. A: q²·I frente a q. La lisozima (plegada) hace una campana que baja; la calmodulina (dos dominios) tiene dos máximos; la cadena desplegada se queda en meseta. B: Kratky adimensional (apartado 7.2): una proteína globular tiene el pico en q·R<sub>G</sub> = √3 con una altura de 1,1. A la derecha, la molécula que da cada curva: compacta (campana), dos dominios unidos por una hélice (dos jorobas) y cadena al azar (meseta que no baja).</p>

Se ve bien con la lisozima: **plegada** (1) da una campana alta; con **urea 8 M** (2) o a **90 °C** (3) la campana baja; y con **urea 8 M + 90 °C** (4), totalmente desplegada, solo queda una **meseta**.

## 7.2 El Kratky adimensional

Para comparar proteínas de tamaños distintos se normaliza: se representa **(q·R<sub>G</sub>)²·I(q)/I(0) frente a q·R<sub>G</sub>**. Es el **Kratky adimensional** (*dimensionless Kratky*, con el citocromo c). Su gran ventaja es que tiene una **referencia fija**: una proteína **globular y compacta** tiene el máximo en **q·R<sub>G</sub> = √3 ≈ 1,73** con una altura de **≈ 1,1**. Entonces:

- máximo en (√3; 1,1) y caída hasta cerca de cero → **globular**;
- máximo **desplazado a la derecha y más alto** → **alargada** o con varios dominios;
- **sin máximo**, meseta o subida → **desordenada**.

[[IMG img/emm04/d20.jpg 62%]]
<p class="cap">Lo que se obtiene de los datos. Arriba, Kratky adimensional del citocromo c (globular: campana con máximo hacia √3 ≈ 1,73). Abajo, gráfica de Porod-Debye (apartado 7.3).</p>

## 7.3 El volumen de Porod (de pasada) <span class="nx">· solo leer</span>

A q alto, una partícula compacta cumple la **ley de Porod**: I(q) ∝ q⁻⁴. Si se representa **q⁴·I(q) frente a q⁴** (gráfica de **Porod-Debye**), una partícula compacta da una **meseta**. Con esa meseta y con I(0) se calcula el **volumen de Porod**, que da una estimación de la **masa** sin necesidad de saber la concentración (la masa es aproximadamente la mitad del volumen de Porod en Å³; regla práctica). Si no hay meseta, la partícula es flexible. Solo necesitas saber que existe.

<div class="warn" markdown="1">
**Ojo:** en la gráfica de Kratky, la que **sube sin parar** es la cadena **desplegada y flexible**. Las partículas rígidas y compactas hacen la **campana que vuelve a bajar**.
</div>

<div class="examen" markdown="1">
📌 **Todavía no ha salido en examen**, pero es la gráfica que mejor responde a «¿está plegada?», y en los papers sale siempre junto a la curva I(q). Para practicar: **P1, P2, P3 y P7**.
</div>

# 8.La función de distribución de distancias P(r) y D<sub>max</sub> <span class="nx">· no ha caído</span>

## 8.1 Qué es P(r)

Imagina que mides **todas las distancias** entre **todas las parejas de átomos** de la molécula y haces un histograma: eso es la **función de distribución de distancias por pares, P(r)**. En el eje X va la **distancia r** (Å o nm) y en el eje Y **cuántas parejas** están a esa distancia. Se calcula a partir de la curva I(q) con una **transformada de Fourier inversa** (es la ecuación del apartado 4.2 «al revés»; lo hace un programa, el GNOM).

Lo que se lee en ella:

- **D<sub>max</sub>** es donde **P(r) vuelve a cero**: no hay ninguna pareja de átomos más alejada que eso.
- El **R<sub>G</sub>** también sale de P(r), y debe coincidir con el de Guinier. Si no coinciden, algo va mal (agregados, mala resta del tampón).
- La **forma** de la curva da la **forma** de la molécula.

[[IMG img/emm04/c4_pr.jpg 100% fija]]
<p class="cap">P(r) calculadas a partir de estructuras reales. La lisozima (globular) da una campana casi simétrica; la calmodulina, dos jorobas (distancias dentro de cada dominio y entre los dos dominios) y una D<sub>max</sub> mucho mayor; el trímero de RSL, una campana más ancha; la cadena desplegada, un pico a r pequeño y una cola larguísima. A la derecha, las moléculas: la D<sub>max</sub> es la distancia entre los dos átomos más alejados de cada una.</p>

## 8.2 Cómo se lee la forma de P(r)

| Forma de P(r) | Qué significa |
|---|---|
| **Campana simétrica** | Partícula **globular** y compacta |
| **Pico a r pequeño y cola larga hacia la derecha** (asimétrica) | Partícula **alargada** (el pico es el «grosor» y la cola, la longitud) o **desordenada** |
| **Dos o más jorobas** | **Varios dominios** separados (o un oligómero con subunidades separadas) |
| **Pico pequeño y D<sub>max</sub> enorme**, cola que baja muy despacio | Cadena **desordenada** (IDP o desnaturalizada) |

<div class="warn" markdown="1">
**Ojo:** en un objeto **alargado** (cilindro, bastón) el pico está a **r pequeño** (el diámetro) y la curva tiene una **cola larga** hasta D<sub>max</sub>.
</div>

# 9.Modelar la molécula a partir de la curva <span class="nx">· no ha caído</span>

Con una curva de SAXS se pueden hacer dos cosas para tener una imagen de la molécula: **ajustar coordenadas** atómicas conocidas o construir un modelo **ab initio**.

## 9.1 Ajuste de coordenadas: ¿cuadra la estructura con la disolución?

Si hay una estructura atómica (de rayos X, RMN o AlphaFold), un programa (el más usado es el **CRYSOL**) **calcula la curva de SAXS que daría esa estructura** y la compara con la experimental. La calidad del ajuste se mide con el **χ²** (chi cuadrado):

- **χ² ≈ 1** → la estructura reproduce los datos **dentro del error**: la molécula en disolución es como la estructura.
- **χ² >> 1** → no cuadra: la molécula en disolución tiene **otra conformación**, otro estado de oligomerización o partes flexibles.

También se miran los **residuos** (experimental − calculado, dividido por el error): deben repartirse **al azar** alrededor de cero. Si forman «ondas», el modelo falla en esa zona de q.

[[IMG img/emm04/f4_ajuste.jpg 100%]]
<p class="cap">Ajuste de dos modelos a una curva «experimental» simulada de la proteína de unión a maltosa (MBP) con maltosa. El modelo cerrado (1ANF, con maltosa) da χ² ≈ 1 y residuos al azar. El modelo abierto (1OMP, sin maltosa) da χ² ≈ 15 y residuos con una onda clara. Así se demuestra por SAXS que el ligando cierra la proteína.</p>

[[IMG img/emm04/x4_mbp.jpg 92% fija]]
<p class="cap">Las dos estructuras de la MBP del ejemplo, superpuestas por un dominio (el de la derecha). Al unir la maltosa (verde), el otro dominio gira y la hendidura se cierra. El R<sub>G</sub> solo cambia 1 Å, pero la curva de SAXS lo detecta (residuos de la figura anterior).</p>

<div class="examen" markdown="1">
📌 **Ha salido en examen.** Enero 2025: «la curva celeste es el **ajuste** de los datos de la proteína libre a un **modelo teórico basado en la estructura**». Es justo esto: el perfil calculado a partir del trímero del cristal. Como se superpone a los datos negros, la RSL libre en disolución **es el trímero del cristal**. Resuelto en **EX-1**.
</div>

## 9.2 Modelos de complejos y cambios de conformación

Con el ajuste de coordenadas se pueden **construir complejos**: se colocan las estructuras de las dos proteínas en distintas posiciones relativas y se busca la que mejor reproduce la curva del complejo. Es lo que se hizo con el reloj circadiano de cianobacterias: la quinasa **KaiC** (un hexámero en anillo) y la **KaiA** se encajan en la **envoltura** obtenida por SAXS, y se ve dónde se une KaiA.

[[IMG img/emm04/d21.jpg 62%]]
<p class="cap">Curva experimental de KaiC y el ajuste del modelo (χ² = 1,0), envolturas de KaiA, KaiC y del complejo KaiC-KaiA, con las estructuras atómicas encajadas dentro.</p>

También se ven **cambios de conformación**, como el de la **DNA-PKcs** humana al fosforilarse: la envoltura de la forma fosforilada es distinta y la cavidad de la quinasa cambia de posición.

[[IMG img/emm04/d22.jpg 55%]]
<p class="cap">Envolturas de SAXS de la DNA-PKcs sin fosforilar (gris) y fosforilada (naranja), con la estructura atómica encajada. Se señala la cavidad de la quinasa y el anillo.</p>

## 9.3 Modelado ab initio: la envoltura de bolitas

Si **no hay estructura**, se puede construir un modelo «desde cero» (**ab initio**). Los programas (**DAMMIF**, **DAMMIN**, **GASBOR**) llenan un volumen con cientos de **«bolitas»** (*dummy atoms*) y las van quitando y poniendo al azar hasta que la curva calculada de las bolitas reproduce la experimental. Se repite muchas veces y se promedian los modelos. El resultado es una **envoltura**: la silueta de la molécula a baja resolución (~10–20 Å).

[[IMG img/emm04/x4_beads.jpg 92% fija]]
<p class="cap">Cómo es un modelo ab initio, con la MBP como ejemplo. Izquierda: el modelo de bolitas, que es lo único que da el programa. Derecha: la estructura atómica encaja dentro de la envoltura.</p>

<div class="warn" markdown="1">
**Ojo:** un modelo ab initio es **solo una forma posible**: varias formas distintas pueden dar la misma curva. Hay que ver que los modelos de varias repeticiones se parecen entre sí y, mejor aún, que encaja una estructura conocida. Y si la proteína es **flexible**, una sola forma no tiene sentido: se usan **conjuntos** de muchas conformaciones (el método **EOM**).
</div>

# 10.Resumen: cómo leer una figura de SAXS en el examen <span class="bx">· base para el examen</span>

### Fundamento para ponerlo en el examen

> **Fundamento del SAXS.** La **dispersión de rayos X a bajo ángulo** ilumina con rayos X una **disolución** de la macromolécula (sin cristalizar) y mide la **intensidad dispersada de forma elástica** (sin cambio de λ) a ángulos muy pequeños. Los rayos X los dispersan los **electrones**, y la señal procede del **contraste** de densidad electrónica entre la molécula y el disolvente, por lo que se **resta el tampón** medido por separado. Como las moléculas **giran al azar**, la señal se **promedia** en todas las orientaciones y da información de **baja resolución** (tamaño y forma global). Se representa **I(q) frente a q = 4π·senθ/λ** (2θ es el ángulo de dispersión): **q pequeño corresponde a distancias grandes** (d ≈ 2π/q). La intensidad extrapolada a q = 0, **I(0)**, es proporcional a la **concentración (en mg/mL) por la masa**, por lo que **I(0)/c ∝ M** y da el **estado de oligomerización**. La **gráfica de Guinier** (ln I frente a q², válida para q·R<sub>G</sub> < 1,3) es una **recta** cuya **pendiente = −R<sub>G</sub>²/3** da el **radio de giro** y cuyo corte da I(0); si se curva hacia arriba a q bajo, hay **agregados**. La **gráfica de Kratky** (q²·I frente a q) distingue una proteína **plegada** (campana que vuelve a bajar) de una **desordenada** (meseta o subida). La **función de distribución de distancias P(r)** da la **D<sub>max</sub>** y la **forma** (campana simétrica = globular; cola larga = alargada; varias jorobas = dominios). Finalmente, la curva se puede **comparar con estructuras** conocidas (χ²) o usar para construir **modelos ab initio** de baja resolución.

## 10.1 Lo que te da cada gráfica

| Gráfica | Ejes | Qué te dice |
|---|---|---|
| **Perfil I(q)** | I(q) (log) frente a q (Å⁻¹ o nm⁻¹) | Tamaño (lo rápido que cae), masa (I(0)), forma (oscilaciones), agregados (subida a q bajo) |
| **Guinier** | ln I frente a q² | **R<sub>G</sub>** (pendiente = −R<sub>G</sub>²/3) e **I(0)** (corte). Recta = monodispersa; arriba = agregados; abajo = repulsión |
| **Kratky** | q²·I frente a q (o adimensional) | **Plegada** (campana que baja) o **desordenada** (meseta o subida) |
| **P(r)** | P(r) frente a r (Å) | **D<sub>max</sub>** (donde vuelve a cero) y forma: simétrica = globular, cola = alargada, jorobas = dominios |
| **Ajuste a un modelo** | I(q) experimental y calculada; χ² | ¿Cuadra la estructura con la disolución? χ² ≈ 1 sí, χ² >> 1 no |

## 10.2 La receta para el examen

1. **Qué técnica es:** SAXS, dispersión **elástica** de rayos X por una **disolución** de macromoléculas a ángulos pequeños. Se resta el tampón.
2. **Los ejes:** abscisa **q = 4π·sen θ/λ** (la transferencia de momento; q pequeño = distancias grandes); ordenada **I(q)**, la intensidad dispersada (normalmente en log).
3. **Qué información da:** tamaño (R<sub>G</sub>, D<sub>max</sub>), masa y oligomerización (I(0)), forma, plegamiento y flexibilidad (Kratky, P(r)), calidad de la muestra (Guinier), y comparación con estructuras (χ²). Baja resolución (> 1 nm).
4. **Interpretar:** compara siempre las curvas **a q bajo** (tamaño y masa) y **en la zona media** (forma). Si una curva **sube a q bajo** → partículas más grandes (oligomerización o agregación). Si **pierde las oscilaciones** y el Kratky se queda en meseta → se despliega. Si **se superpone** al modelo → la estructura es la de la disolución.
5. **Consistencia con otras técnicas:** el R<sub>G</sub> y el estado de oligomerización tienen que cuadrar con la **SEC**, la **SEC-MALS** y el **DLS** (Tema 2), y el plegamiento con el **CD** (Tema 3) y la **RMN** (Tema 7).

[[IMG img/emm04/d23.jpg 55%]]

<div class="idea" markdown="1">
**SAXS frente a DLS (los dos miden «tamaño»):** el **DLS** (Tema 2) mide el **radio hidrodinámico R<sub>H</sub>** a partir de lo rápido que **difunde** la partícula; el **SAXS** mide el **R<sub>G</sub>** a partir de cómo **dispersa** los rayos X. Para una esfera compacta, R<sub>G</sub>/R<sub>H</sub> ≈ 0,77; para una molécula alargada o desordenada, el cociente es mayor (valores de referencia). El DLS es más rápido y barato y es muy sensible a los agregados. El SAXS da además la **forma**.
</div>

## 10.3 Qué verás según cómo esté la proteína

En el SAXS, cada situación de la proteína deja su huella en **las cuatro gráficas a la vez**. Cada fila es un caso: perfil I(q), Guinier, Kratky y P(r), calculados a partir de estructuras reales del PDB, y a la derecha la molécula. La curva gris a trazos es la **referencia** con la que se compara, y a la derecha va dibujada también en gris: la lisozima plegada (1LYZ) o, en el caso 2, una sola subunidad. La curva de color es el caso, y su molécula va dibujada en ese mismo color.

[[IMG img/emm04/c4_saxs_casos1.jpg 92%]]

<p class="cap">Casos 1–3: lisozima (PDB 1LYZ); lectina RSL, una subunidad y el trímero (PDB 2BT9), a la misma concentración en mg/mL; lisozima con un 1 % de agregados.</p>

1. **Globular y compacta:** la I(q) cae y hace una pequeña oscilación; el **Guinier es una recta**; el **Kratky es una campana que vuelve a bajar**; la **P(r) es una campana simétrica** que llega a cero en la D<sub>max</sub>. Es la proteína «buena», plegada y monodispersa.
2. **Oligómero (trímero):** la **I(0)/c es tres veces mayor** (pesa el triple); la I(q) **cae antes** y el Guinier tiene **más pendiente** (R<sub>G</sub> mayor); la P(r) se va a distancias mayores (D<sub>max</sub> mayor). Sigue siendo compacto: campana en el Kratky.
3. **Con unos pocos agregados:** la curva **sube a q bajo** y el **Guinier se curva hacia arriba** a la izquierda. El resto de la curva (Kratky) casi no cambia, porque la mayoría de las moléculas siguen bien. El R<sub>G</sub> que sale del Guinier es falso. Si se curvara **hacia abajo**, sería repulsión (muestra muy concentrada, poca sal).

[[IMG img/emm04/c4_saxs_casos2.jpg 92%]]

<p class="cap">Casos 4 y 5: la cadena de la lisozima desplegada al azar (misma masa) y la calmodulina (PDB 1CLL), dos dominios unidos por una hélice larga.</p>

4. **Desplegada o desordenada:** misma I(0) (misma masa), pero **sin oscilaciones**; R<sub>G</sub> mucho mayor (más pendiente en el Guinier); el **Kratky no baja: se queda en meseta**; la P(r) tiene el pico a r pequeño y una **cola larguísima**.
5. **Alargada, con dos dominios:** R<sub>G</sub> mayor que el de una globular de masa parecida; el Kratky tiene **dos máximos** (o un pico que no vuelve a cero); la P(r) tiene **dos jorobas** y una D<sub>max</sub> mucho mayor.

**Cómo te lo pueden preguntar:**

- «**Explique la técnica y los ejes**»: siempre igual (pasos 1–3 de la receta del apartado 10.2).
- «**¿Qué le pasa a la proteína con el ligando / la mutación / el tratamiento?**»: compara con la referencia **a q bajo** (¿sube? → más grande: oligomeriza o agrega, casos 2 y 3) y **en la zona media** (¿pierde las oscilaciones? → se despliega, caso 4). Es el EX-1 (la RSLex* con Q7 que sube a q bajo).
- «**¿Está la muestra en buen estado?**»: el Guinier (caso 3: recta o curvada).
- «**¿Está plegada?**»: el Kratky (campana frente a meseta, casos 1 y 4).
- «**¿Qué forma tiene?**»: la P(r) (simétrica, cola o jorobas, casos 1, 4 y 5).
- «**¿Es un monómero o un oligómero?**»: la I(0)/c comparada con la de un patrón o con la masa de la secuencia (caso 2), y que cuadre con la SEC-MALS (Tema 2).

## 10.4 Controles

**Para qué sirven.** Que la curva que interpretas sea **solo de la proteína** y que la muestra esté **en buen estado**. Bastan dos.

[[IMG img/emm04/c4_ctrl_saxs_casos.jpg 92%]]

<p class="cap">Lisozima (PDB 1LYZ) y unos agregados. Curvas dibujadas para explicar.</p>

**Control 1 · Restar el tampón** (apartado 4.2).

- **El problema:** el agua y las sales del tampón **también dispersan** los rayos X.
- **Qué haces:** mides el capilar con **el tampón solo**, exactamente el mismo en que está la proteína, y lo **restas** de la muestra.
- **Qué ves:** lo que queda es la curva de la proteína. Donde más se nota es a q alto, porque allí la proteína ya dispersa muy poco.

**Control 2 · Mirar el Guinier** (apartado 6.2).

- **El problema:** unos pocos agregados disparan la señal a q bajo y dan un R<sub>G</sub> y una masa falsos.
- **Qué haces:** antes de sacar ningún número, haces la gráfica de Guinier.
- **Qué ves:** si es una **recta**, la muestra está bien y el R<sub>G</sub> vale; si **se curva hacia arriba** a q bajo, hay agregados (hacia abajo, repulsión).

# 11.Ejercicios de examen resueltos

Aquí solo están las preguntas y apartados de examen que **se pueden contestar con este tema**, resueltos. El SAXS ha salido en **Enero 2025**. Los apartados 1.3–1.5 de esa misma pregunta son de **RMN** y van en el Tema 7.

##### EX-1 · Enero 2025

<div class="enun" markdown="1">
**1.** Los **cucurbiturilos** son moléculas macrocíclicas sintéticas formadas por monómeros de glicourilo unidas por puentes metilenos. Dichas moléculas **reconocen los residuos de lisinas dimetilados**. Recientemente, el equipo de P. Crowley ha dimetilado una lisina de **la lectina de *Ralstonia solanacearum*** (**RSL**), que forma **trímeros hexagonales** con estructura tipo «*β-propeller*», para acomplejarla con el cucurbiturilo **Q7**. La forma con dimetil-lisina en posición 34 se denomina **RSL\***. Posteriormente diseña una mutación (N79K/T82Y) dando lugar a **RSLex**, cuya forma dimetilada es **RSLex\***.
</div>

[[IMG img/emm04/ex4_ene25_saxs.jpg 90% fija]]
<p class="cap src">Figura original del examen.</p>

<div class="enun" markdown="1">
**1.1** Explicar **brevemente** de qué técnica se trata, qué son las variables que aparecen como ordenada y abscisa en la gráfica y qué información aporta. **(1 punto)**

**1.2** **Interpreta el experimento**: ¿Cuál es la diferencia entre los comportamientos de RSL\* y RSLex\*? **(0,5 puntos)**
</div>

**De dónde sale:** es el paper de Guagnini, Engilberge, Ramberg, Pérez y Crowley (2020), «Engineered assembly of a protein–cucurbituril biohybrid», *Chem. Commun.* 56, DOI 10.1039/c9cc07198a (grupo de Peter Crowley, Universidad de Galway). Su resumen dice literalmente que, **al contrario que la proteína original, la variante modificada se ensambla en disolución controlada por el Q7, como demuestran la RMN y el SAXS**. En el cristal, RSL\* con Q7 ya formaba láminas y jaulas (PDB 6F7W y 6F7X); la mutación N79K añade una **segunda lisina** (K79) que también se dimetila, así que cada subunidad tiene **dos sitios** para el Q7 y el Q7 puede **unir trímeros entre sí**.

[[IMG img/emm04/x4_rsl_q7.jpg 52%]]
<p class="cap">El trímero de RSL\* con Q7 (PDB 6F7W), mirando por el eje del propulsor. Cada color es una subunidad; las moléculas de Q7 (esferas verdes) abrazan las lisinas dimetiladas (K34*, palitos verdes). Con un solo sitio por subunidad, un Q7 no puede unir dos trímeros en disolución; en RSLex\* hay dos (K34* y K79*).</p>

###### Apartado 1.1: la técnica, los ejes y la información

**Cómo se lee la figura:**

1. **Eje X: q (Å⁻¹)**, de 0,03 a 0,5 Å⁻¹. Es la transferencia de momento (apartado 3).
2. **Eje Y: I(q)**, en escala logarítmica (de 5 a 10, probablemente ln I en unidades arbitrarias: el enunciado no lo dice).
3. **Las curvas:** negro = proteína sin Q7; amarillo y verde = con concentraciones crecientes de Q7; celeste = curva **calculada** a partir de la estructura del trímero.
4. **La forma:** cae suave hasta un **mínimo hacia q ≈ 0,2 Å⁻¹** y tiene un **máximo secundario hacia 0,25–0,3 Å⁻¹**. Esas oscilaciones son propias de una partícula **compacta y simétrica** (el trímero en propulsor β). A q > 0,3 la señal es casi ruido.

**Respuesta de 10 (1.1):**

- **Técnica:** es **SAXS**, dispersión de rayos X a bajo ángulo. Un haz monocromático de rayos X atraviesa una **disolución** de la proteína y los electrones lo **dispersan de forma elástica** (cambia la dirección, no la energía). Se registra la intensidad dispersada a ángulos muy pequeños en un detector 2D, se promedia en anillos y **se resta la dispersión del tampón**.
- **Abscisa:** **q = 4π·sen θ/λ** (Å⁻¹), el módulo de la **transferencia de momento**, que depende del ángulo de dispersión (2θ) y de la longitud de onda. A q pequeño se observan distancias grandes (el tamaño global) y a q grande, detalles más pequeños.
- **Ordenada:** **I(q)**, la intensidad dispersada a cada q, en escala logarítmica.
- **Información:** es una técnica estructural de **baja resolución** (> 1 nm) en disolución. Da el **tamaño** (R<sub>G</sub> por la aproximación de Guinier, D<sub>max</sub> por la función P(r)), la **masa** y el **estado de oligomerización** (I(0)/c ∝ M), la **forma** global y la **flexibilidad** (gráficas de Kratky y P(r)), la presencia de **agregados** y, comparando con el perfil calculado a partir de una estructura (la curva celeste, χ²), si la estructura del cristal es la misma que en disolución. Aquí la curva celeste se superpone a los datos negros en las dos proteínas: **sin Q7, RSL\* y RSLex\* son el trímero del cristal**.

###### Apartado 1.2: interpretación

**Cómo se lee la figura:**

1. **RSL\* (izquierda):** con Q7, las curvas amarilla y verde **se superponen casi del todo** con la negra en la zona de q < 0,2, donde está la información de tamaño y forma: el mínimo de 0,2 sigue en su sitio. La verde está algo por encima a q bajo (de ≈ 8,4 a ≈ 8,9) y a q alto.
2. **RSLex\* (derecha):** la amarilla (poco Q7) sigue igual que la negra. La **verde (más Q7) sube muchísimo a q bajo**: de ≈ 8,5 a ≈ **9,8** a q ≈ 0,03 Å⁻¹, y la subida es cada vez más empinada al acercarse a q = 0. Además, el mínimo de 0,2 Å⁻¹ desaparece.
3. **La subida a q bajo** significa más intensidad a ángulos pequeños, es decir, partículas **más grandes y más pesadas**: aumenta **I(0)** (masa) y el **R<sub>G</sub>** (la caída inicial es más brusca). Es lo mismo que la albúmina **agregada** del apartado 6.2, pero aquí depende de la concentración de Q7.
4. **El desplazamiento de la verde a q alto** (en las dos proteínas) no es información de forma: a q > 0,3 casi toda la señal es fondo, y el exceso de Q7 libre (una molécula de ~1,2 kDa que también dispersa) sube el fondo si no se resta bien.

[[IMG img/emm04/c4_ene25.jpg 100% fija]]
<p class="cap">Lo que significa cada caso, con curvas calculadas: si el Q7 se une pero la proteína sigue siendo un trímero, la curva no cambia (izquierda); si una parte de los trímeros se ensambla en partículas grandes, la curva sube a q bajo y el resto queda igual (derecha). A la derecha, las partículas con las que se han calculado: un trímero suelto y una lámina de 9 trímeros unidos (como los que el Q7 «cose» en RSLex\*).</p>

**Respuesta de 10 (1.2):**

- **RSL\*:** al añadir Q7, el perfil de SAXS **apenas cambia**: se superpone al de la proteína libre y al modelo del trímero en toda la zona de q bajo y medio. El Q7 se une a la K34 dimetilada, pero **no cambia el tamaño ni la forma**: RSL\* sigue siendo un **trímero en disolución**. Con un solo sitio por subunidad, el Q7 no puede unir trímeros entre sí en disolución (el ensamblaje en láminas y jaulas solo se ve en el cristal, a muy alta concentración).
- **RSLex\*:** con poco Q7 tampoco cambia, pero con **más Q7** la intensidad **aumenta mucho a q bajo**, lo que indica un aumento de **I(0)** y del **R<sub>G</sub>**: se forman **partículas mucho mayores** que el trímero. La mutación N79K introduce una **segunda lisina dimetilable** (K79\*), de modo que cada subunidad tiene **dos sitios** para el Q7, y el Q7 puede hacer de **puente entre trímeros**, que **se ensamblan en disolución** de forma dependiente de la concentración de Q7.
- **Diferencia:** RSL\* une Q7 sin oligomerizar; RSLex\* forma **ensamblajes de orden superior mediados por Q7 en disolución**. Para confirmarlo se podría medir la masa por **SEC-MALS** o el tamaño por **DLS**, o analizar la curva por Guinier y P(r) para calcular el R<sub>G</sub>, la D<sub>max</sub> y el número de trímeros.


# 12.Ejercicios propuestos: papers reales, formato de examen

Están escritos **como las preguntas de examen**: «Un grupo de investigadores…», el experimento y la figura, y apartados con su puntuación. Cada uno copia la **forma** de una pregunta real de examen (se indica cuál), pero con **otra proteína, otro paper y otras gráficas**, para que practiques el razonamiento y no te aprendas una respuesta de memoria.

Todas las figuras son las **originales de los papers**, todos de acceso abierto con licencia **CC BY**, que permite reproducirlas citando la fuente (va en cada pie). Igual que en el examen, **los papers también tienen errores**: hay apartados para encontrarlos (sobre todo en el P6 y el P7).

##### P1 · VSG LiTat 1.3: ¿monómero, dímero o trímero?

<div class="enun" markdown="1">
El parásito *Trypanosoma brucei gambiense*, causante de la enfermedad del sueño, está cubierto por millones de copias de una **glicoproteína variable de superficie (VSG)**. La VSG **LiTat 1.3** es el antígeno en el que se basan las pruebas de diagnóstico de la enfermedad. El grupo de W. Versées (VIB-VUB, Bruselas) quiso saber si en disolución es un **dímero** o un **trímero**, porque AlphaFold predice las dos cosas. En SDS-PAGE, la proteína purificada da una sola banda algo por encima de **50 kDa**.

Primero la analizaron por **cromatografía de exclusión molecular analítica** (AGF) a distintas concentraciones (figura 1A, con un patrón de calibrado en gris: a = 670 kDa, b = 158 kDa, c = 44 kDa, d = 17 kDa, e = 1,35 kDa) y por **SEC-MALS** (figura 1B). Después midieron el **SAXS** del pico principal (figura 1C, con la región de Guinier en el recuadro), la **gráfica de Kratky normalizada** con dos proteínas de referencia, BSA y Tau (figura 1D), y la **P(r)** (figura 1E).
</div>

[[IMG img/emm04/pr4_vsg.jpg 100% fija]]
<p class="cap src">Figura 1 del ejercicio. Original: Danel, Geens, Mares-Mejía, Versées <i>et al.</i> (2026) <i>PLoS Pathog.</i> 22, e1014530, fig. 2 (CC BY).</p>

**1.1.** Interprete la figura 1A. La AGF da masas aparentes de **≈ 280 kDa** (pico principal) y **≈ 100 kDa** (pico menor). ¿Qué estado de oligomerización sugieren? ¿Por qué no hay que fiarse del todo de la masa que da una columna de exclusión? **(0,5 puntos)**

**1.2.** Interprete la figura 1B (SEC-MALS). ¿Es consistente con la AGF? ¿Qué estado de oligomerización tiene la proteína? **(0,5 puntos)**

**1.3.** Explique brevemente qué técnica se usa en la figura 1C, qué son la ordenada y la abscisa, y qué indica el recuadro. **(0,75 puntos)**

**1.4.** Interprete las figuras 1D y 1E: ¿es la VSG LiTat 1.3 una proteína globular y rígida, desordenada, o algo intermedio? ¿Para qué sirven la BSA y la Tau en la figura 1D? **(0,75 puntos)**

**1.5.** El perfil de SAXS calculado con el modelo de AlphaFold del trímero (un solo modelo rígido) da **χ² = 167,9** frente a los datos, mientras que un **conjunto de conformaciones** con el dominio C-terminal flexible los ajusta muy bien. ¿Qué significa? **(0,5 puntos)**

*Paper:* Danel, P., Geens, R., Mares-Mejía, I., Versées, W. *et al.* (2026) «The major diagnostic VSG LiTat 1.3 of the human parasite *Trypanosoma brucei gambiense* is a trimer in solution». *PLoS Pathog.* 22, e1014530. DOI 10.1371/journal.ppat.1014530.

##### P2 · Dominio RTX y cationes: plegar una proteína desordenada con calcio

<div class="enun" markdown="1">
Las toxinas bacterianas de tipo **RTX** (*repeats-in-toxin*), como la toxina adenilato ciclasa de *Bordetella pertussis* (tos ferina), tienen dominios con muchas repeticiones del motivo GGXGXDXUX. Dentro de la bacteria, donde casi no hay Ca²⁺, estos dominios están **desordenados**. Cuando la toxina sale al medio extracelular, rico en Ca²⁺, se **pliegan en un «rollo β»** (β-roll) que une un ion en cada vuelta.

Un grupo de investigadores estudió por SAXS un dominio RTX (RTX-v) en Tris 50 mM sin cationes divalentes (gris) o con **MgCl₂, CaCl₂, SrCl₂ o BaCl₂** a distintas concentraciones (figura 1C; las curvas están desplazadas verticalmente para verlas mejor) y calculó el **R<sub>G</sub>** de cada muestra (figura 1D). Los radios iónicos de los cuatro iones son: **Mg²⁺ 86 pm, Ca²⁺ 114 pm, Sr²⁺ 132 pm y Ba²⁺ 149 pm**.
</div>

[[IMG img/emm04/pr4_rtx_a.jpg 64% fija]]
<p class="cap src">Figura 1 del ejercicio (C y D). Original: Gudinas, Shambharkar, Chang, Fernández <i>et al.</i> (2025) <i>Biophys. J.</i> 124, 4243, fig. 1 (CC BY).</p>

**2.1.** ¿Qué se representa en los ejes de la figura 1C? ¿Cómo se ha calculado el R<sub>G</sub> de la figura 1D y en qué zona de la curva? **(0,5 puntos)**

**2.2.** Interprete la figura 1D: ¿qué iones pliegan el dominio, cuáles no y cuáles solo en parte? **(0,75 puntos)**

<div class="enun" markdown="1">
Con los mismos datos representaron el **Kratky adimensional** (figura 2A, cada ion frente a la muestra sin cationes, en gris) y la **P(r)** normalizada (figura 2C).
</div>

[[IMG img/emm04/pr4_rtx_b.jpg 100% fija]]
<p class="cap src">Figura 2 del ejercicio (A y C). Original: Gudinas <i>et al.</i> (2025), fig. 2 (CC BY).</p>

**2.3.** Interprete las figuras 2A y 2C. ¿Son consistentes con la figura 1D? **(0,75 puntos)**

**2.4.** Relacione la selectividad por los iones con su tamaño. **(0,5 puntos)**

**2.5.** Proponga otra técnica que confirme que lo que se forma con Ca²⁺ es estructura β, y diga qué esperaría ver. **(0,5 puntos)**

*Paper:* Gudinas, A., Shambharkar, P., Chang, Y., Fernández, J. *et al.* (2025) «Ion-selective conformational stabilization of a disordered repeats-in-toxin protein domain». *Biophys. J.* 124, 4243. DOI 10.1016/j.bpj.2025.10.014.

##### P3 · Un G-cuádruplex de ADN telomérico: plegado frente a desplegado

<div class="enun" markdown="1">
Los extremos de los cromosomas humanos (los **telómeros**) tienen repeticiones de la secuencia TTAGGG, ricas en guanina. En presencia de **K⁺**, cuatro guaninas forman un **cuarteto de G** y varios cuartetos se apilan en un **G-cuádruplex** (G4). El oligonucleótido **2GKU** (24 nucleótidos) forma en K⁺ un G4 llamado «híbrido 1». El **Li⁺** es demasiado pequeño para estabilizar el G4, y a **pH 11,5** las guaninas se desprotonan y el G4 se deshace.

Un grupo de investigadores midió por SEC-SAXS el 2GKU en **KCl a pH 7,2** (negro), en **LiCl a pH 7,2** (rojo) y en **KCl a pH 11,5** (azul). La figura 1 muestra el perfil de SAXS (A), el Kratky adimensional (B, la línea de puntos marca la posición y la altura del máximo de una partícula globular) y la P(r) normalizada (C).
</div>

[[IMG img/emm04/pr4_g4.jpg 100% fija]]
<p class="cap src">Figura 1 del ejercicio. Original: Monsen, Sabo, Gray, Hopkins <i>et al.</i> (2025) <i>Nucleic Acids Res.</i> 53, gkaf043, fig. 2 (CC BY).</p>

**3.1.** El SAXS se usa sobre todo con proteínas. ¿Por qué un ácido nucleico de solo 24 nucleótidos se ve bien por SAXS? **(0,5 puntos)**

**3.2.** Interprete las tres gráficas. ¿En qué condiciones está plegado el 2GKU? ¿Qué le hace el Li⁺? **(1,25 puntos)**

**3.3.** A pH 11,5, la D<sub>max</sub> es de **≈ 83 Å**, mientras que una sola hebra de 24 nucleótidos con la geometría de la forma B mediría **≈ 75 Å** de punta a punta. ¿Qué significa? **(0,5 puntos)**

**3.4.** En un experimento resuelto en el tiempo, pasan el 2GKU de pH 11,5 a pH 7,2 (con K⁺) en milisegundos y miden una curva de SAXS cada pocos milisegundos. El R<sub>G</sub> baja de **24,3 a 12,6 Å** en menos de un segundo. ¿Cómo cambiarían con el tiempo la gráfica de Guinier y la P(r)? **(0,5 puntos)**

**3.5.** ¿Qué otra técnica del curso confirmaría que se ha formado un G4, y qué se vería? **(0,25 puntos)**

*Paper:* Monsen, R. C., Sabo, T. M., Gray, R., Hopkins, J. B. *et al.* (2025) «Early events in G-quadruplex folding captured by time-resolved small-angle X-ray scattering». *Nucleic Acids Res.* 53, gkaf043. DOI 10.1093/nar/gkaf043.

##### P4 · Transtiretina y fármacos contra la amiloidosis: SEC-SAXS y ajuste a estructuras

<div class="enun" markdown="1">
La **transtiretina (TTR)** es una proteína de la sangre que transporta la hormona tiroidea (T4). Es un **homotetrámero** de 4 subunidades de ~14 kDa con **dos sitios de unión de T4**. Cuando el tetrámero se disocia, los monómeros se despliegan parcialmente y forman fibras **amiloides** (amiloidosis por TTR). Dos fármacos, el **tafamidis** y el **tolcapona**, se unen a los sitios de T4 y **estabilizan el tetrámero**.

Un grupo de investigadores de Taiwán estudió la TTR por **SEC-SWAXS** (SAXS y WAXS a la vez, a la salida de una columna de exclusión). La figura 1a muestra, a lo largo del pico de elución, el UV<sub>280</sub>, el índice de refracción (dRI), la I(0), el R<sub>G</sub> y el número de subunidades **N**, calculado como N = (I(0)/C)/(I(0)/c del monómero), donde C es la concentración de monómero que da el UV. Las figuras 1b y 1c comparan los datos (círculos) con los perfiles calculados con **CRYSOL** a partir de cinco estructuras cristalinas de la TTR, con su χ² (1c es una ampliación de la zona de q alto).
</div>

[[IMG img/emm04/pr4_ttr_a.jpg 70% fija]]
<p class="cap src">Figura 1 del ejercicio. Original: Shih, Feng, Agrawal, Liao <i>et al.</i> (2025) <i>J. Appl. Cryst.</i> 58, 1373, fig. 1a–c (CC BY).</p>

**4.1.** Explique para qué se mide el SAXS a la salida de una columna. ¿Qué indica que el R<sub>G</sub> sea **constante** (24,3 Å) a lo largo del pico? ¿Qué estado de oligomerización tiene la TTR? **(0,75 puntos)**

**4.2.** Interprete las figuras 1b y 1c: ¿qué significan los χ²? ¿Por qué las cinco estructuras se distinguen solo a q alto? **(0,5 puntos)**

<div class="enun" markdown="1">
Después incubaron la TTR con cada fármaco en relación **1:1** (un fármaco por tetrámero, que solo llena el primer sitio de T4) en **urea 8 M** a 37 °C, y la pasaron por SEC-SWAXS (figura 2a, tafamidis; 2b, tolcapona; la zona gris marca el pico). La figura 2c compara el perfil del complejo con tafamidis con el calculado a partir de su estructura cristalina. Sin urea, los dos complejos tienen un R<sub>G</sub> de **25,2 Å**, y con relación **2:1** (los dos sitios llenos) en urea 8 M conservan un R<sub>G</sub> de **≈ 25,8 Å**.
</div>

[[IMG img/emm04/pr4_ttr_b.jpg 50% fija]]
<p class="cap src">Figura 2 del ejercicio. Original: Shih <i>et al.</i> (2025), fig. 7a–c (CC BY).</p>

**4.3.** Interprete la figura 2. ¿Cuál de los dos fármacos protege mejor el tetrámero cuando solo hay uno por tetrámero? ¿Qué indica la flecha de la figura 2c a q bajo? **(1 punto)**

**4.4.** Con todos los datos, ¿es consistente decir que los dos fármacos estabilizan igual el tetrámero? **(0,5 puntos)**

**4.5.** Proponga otra técnica para seguir la disociación del tetrámero en urea. **(0,25 puntos)**

*Paper:* Shih, O., Feng, Y.-H., Agrawal, A., Liao, K.-F. *et al.* (2025) «Differentiating the solution structures and stability of transthyretin tetramer complexed with tolcapone and tafamidis using SEC-SWAXS and NMR». *J. Appl. Cryst.* 58, 1373. DOI 10.1107/S1600576725004716.

##### P5 · Un transportador ABC visto en movimiento: SAXS resuelto en el tiempo

<div class="enun" markdown="1">
**TM287/288** es un transportador ABC heterodimérico de la bacteria *Thermotoga maritima*. Como todos los exportadores ABC, usa la energía del **ATP** para cambiar de conformación: pasa de **abierto hacia dentro** (IF, *inward-facing*) a un estado **ocluido** (Occ) y luego a **abierto hacia fuera** (OF, *outward-open*).

Un grupo de investigadores mezcló el transportador con **ATP-Mg²⁺** en un aparato de **flujo detenido** (*stopped-flow*) delante del haz de un sincrotrón y midió curvas de SAXS a distintos tiempos, de 0 a 240 s. En la figura 1 representan el **cambio de R<sub>G</sub>** (ΔR<sub>G</sub>) frente al tiempo. A partir de modelos estructurales calcularon los R<sub>G</sub> teóricos de cada estado: **IF 47,9 Å, Occ 44,0 Å y OF 45,4 Å**. Una estructura cristalina con el estado IF más cerrado daría un ΔR<sub>G</sub> de solo **−0,2 Å** al pasar a Occ.
</div>

[[IMG img/emm04/pr4_tm287.jpg 46% fija]]
<p class="cap src">Figura 1 del ejercicio. Original: Schröder, De Vecchis, Gruzinov, Schäfer <i>et al.</i> (2026) <i>Biophys. J.</i> 125, 2648, fig. 2A (CC BY).</p>

**5.1.** ¿Cómo se obtiene el R<sub>G</sub> de cada punto? ¿Por qué hace falta un sincrotrón para este experimento? **(0,5 puntos)**

**5.2.** Interprete la figura 1 con los R<sub>G</sub> teóricos de cada estado. **(1 punto)**

**5.3.** El cambio de R<sub>G</sub> es de solo 2–3 Å en una molécula de ~48 Å. ¿Es fiable? ¿Qué otro parámetro de las curvas comprobaría para descartar que el cambio se deba a que el transportador se agrega o se disocia? **(0,5 puntos)**

**5.4.** ¿Qué modelo del estado inicial IF es consistente con los datos: el abierto (47,9 Å) o el cristalino más cerrado? **(0,5 puntos)**

*Paper:* Schröder, C., De Vecchis, D., Gruzinov, A., Schäfer, L. V. *et al.* (2026) «Capturing transient states of heterodimeric ABC transporter TM287/288 by time-resolved small-angle X-ray scattering». *Biophys. J.* 125, 2648. DOI 10.1016/j.bpj.2026.04.016.

##### P6 · CD2AP y una mutación del síndrome nefrótico: SEC-MALS y SAXS que no cuadran

<div class="enun" markdown="1">
La **CD2AP** es una proteína adaptadora del **diafragma de filtración** del riñón (en los podocitos), con regiones intrínsecamente desordenadas. La mutación **K301M** está asociada al **síndrome nefrótico**. Un grupo de investigadores de Lucknow (India) comparó la proteína normal (WT) y el mutante. El monómero tiene **≈ 73 kDa**.

Primero los analizaron por **SEC-MALS** (figura 1: A y A′, cromatogramas con la señal de dispersión de luz a 90° en azul y del índice de refracción en rojo; B y B′, masa molecular a lo largo del pico).
</div>

[[IMG img/emm04/pr4_cd2ap_mals.jpg 88% fija]]
<p class="cap src">Figura 1 del ejercicio. Original: Qadri, Tripathi, Faheem, Meshram <i>et al.</i> (2026) <i>Biosci. Rep.</i> 46, BSR20260426, fig. 3 (CC BY).</p>

**6.1.** Interprete la figura 1. ¿Qué estado de oligomerización tienen la WT y el mutante? ¿Es la WT una sola especie? **(0,75 puntos)**

<div class="enun" markdown="1">
Después midieron el SAXS (figura 2: A y A′, perfiles; B y B′, gráficas de Guinier con q en nm⁻¹; C y C′, P(r)). Los autores dan R<sub>G</sub> = **10,7 nm** (WT) y **9,6 nm** (K301M), y D<sub>max</sub> = **35,5 nm** y **33,9 nm**, y dicen que han ajustado la recta de Guinier en la zona **q·R<sub>G</sub> ≤ 1,3**, «que corresponde a q ≲ 0,12 nm⁻¹».
</div>

[[IMG img/emm04/pr4_cd2ap_saxs.jpg 88% fija]]
<p class="cap src">Figura 2 del ejercicio. Original: Qadri <i>et al.</i> (2026), fig. 8 (CC BY).</p>

**6.2.** Calcule el R<sub>G</sub> de la WT a partir de la pendiente de la figura 2B. Compruebe si se ha respetado el límite q·R<sub>G</sub> ≤ 1,3. **(0,75 puntos)**

**6.3.** ¿Qué forma tiene la proteína según la P(r)? **(0,5 puntos)**

**6.4.** Para una proteína **globular** de ~400 kDa se esperaría un R<sub>G</sub> de unos **5 nm**. ¿Es consistente el R<sub>G</sub> de 10,7 nm con el SEC-MALS? ¿Qué explicaciones se le ocurren? **(0,5 puntos)**

**6.5.** Señale al menos **tres problemas** de presentación o de análisis en las figuras 1 y 2. **(0,5 puntos)**

*Paper:* Qadri, S., Tripathi, P., Faheem, M., Meshram, R. J. *et al.* (2026) «The K301M mutation impairs the structure and oligomerization of CD2AP: consequences for nephrotic syndrome». *Biosci. Rep.* 46, BSR20260426. DOI 10.1042/BSR20260426.

##### P7 · Nucleoproteína del virus Yezo: SEC-SAXS, AlphaFold y modelo ab initio

<div class="enun" markdown="1">
El **virus Yezo** es un ortonairovirus transmitido por garrapatas, descubierto en Japón en 2021. Su **nucleoproteína (N)** envuelve el ARN del virus. Un grupo de investigadores purificó el **dominio 1 (D1)** de la N (**14,3 kDa**) y lo estudió por **SEC-SAXS**: la figura 1 muestra la intensidad media (azul) y el R<sub>G</sub> (naranja) a lo largo de la elución (b), el perfil de SAXS (c, con s = q), el **Kratky adimensional** (d) y la **P(r)** (e).
</div>

[[IMG img/emm04/pr4_yezv_a.jpg 88% fija]]
<p class="cap src">Figura 1 del ejercicio. Original: Gladysheva, Yanshin, Radchenko, Osinkina <i>et al.</i> (2026) <i>Int. J. Mol. Sci.</i> 27, 5492, fig. 1b–e (CC BY).</p>

**7.1.** ¿Qué representa la figura 1b? Para el análisis se usaron solo las curvas de los fotogramas 1300–1380. ¿Por qué esos? **(0,5 puntos)**

**7.2.** El análisis da **R<sub>G</sub> = 19 ± 1 Å** y **D<sub>max</sub> = 65 Å**, y una masa estimada por SAXS de **13,8 kDa**. Los autores concluyen que la proteína es un monómero «**compacto y predominantemente globular**». Con las figuras 1d y 1e, ¿está de acuerdo? **(1 punto)**

<div class="enun" markdown="1">
Por último compararon los datos (azul) con el perfil calculado con **CRYSOL** a partir del modelo de **AlphaFold3** (verde) y con un modelo de «residuos ficticios» de **GASBOR** (naranja) (figura 2a), y reconstruyeron la forma de la proteína ab initio con **DAMMIN** (b, envoltura verde con el modelo de AlphaFold dentro) y GASBOR (c).
</div>

[[IMG img/emm04/pr4_yezv_b.jpg 58% fija]]
<p class="cap src">Figura 2 del ejercicio. Original: Gladysheva <i>et al.</i> (2026), fig. 2 (CC BY).</p>

**7.3.** Explique la diferencia entre lo que hace el CRYSOL y lo que hacen el DAMMIN y el GASBOR. ¿Qué indican los χ² de la figura 2a? **(0,75 puntos)**

**7.4.** ¿Es consistente la envoltura de la figura 2b (68 × 31 Å) con la P(r) y el R<sub>G</sub>? **(0,5 puntos)**

**7.5.** Señale un problema en la figura 2a. **(0,25 puntos)**

*Paper:* Gladysheva, A. V., Yanshin, V. A., Radchenko, I. A., Osinkina, D. V. *et al.* (2026) «Solution Structure of Nucleoprotein Domain 1 from the Emerging Yezo Virus». *Int. J. Mol. Sci.* 27, 5492. DOI 10.3390/ijms27125492.

# 13.Soluciones de los ejercicios propuestos

Cada apartado lleva una **«Respuesta de 10»**, escrita como la pondrías en el examen.

###### P1 · VSG LiTat 1.3

**1.1. Respuesta de 10:** La **AGF** separa por **tamaño hidrodinámico**: las moléculas grandes no entran en los poros de la resina y salen antes. Comparando con el patrón, el pico principal (≈ 11 mL, cerca de la γ-globulina de 158 kDa y algo antes) sale a ≈ 280 kDa y el menor (≈ 13 mL) a ≈ 100 kDa. Las dos fracciones contienen la VSG (el gel del recuadro). Con un monómero de ~50 kDa, 280 kDa serían 5–6 subunidades y 100 kDa unas 2, lo que no cuadra con nada sencillo. El pico principal domina a todas las concentraciones, así que hay un **oligómero estable** que no se disocia al diluir. Pero la AGF da una masa **aparente**: compara con proteínas globulares, y una proteína **alargada**, flexible o glicosilada sale antes de lo que le tocaría por su masa (parece más pesada). Además, la VSG está glicosilada y el gel da una masa aproximada.

**1.2. Respuesta de 10:** El **SEC-MALS** mide la masa **absoluta** a partir de la luz dispersada y la concentración (índice de refracción), **sin depender de la forma** ni de patrones (Tema 2). Da **124–146 kDa** en el pico principal, casi constante en el centro del pico: con ~45–50 kDa por subunidad, es un **trímero** (3 × 45 ≈ 135 kDa). Es consistente con la AGF en que hay un oligómero estable, pero la masa de la AGF (280 kDa) está **sobrestimada** casi al doble: la proteína **no es globular**, es alargada (lo confirma el SAXS). La masa del monómero se estima del gel y del propio MALS.

**1.3. Respuesta de 10:** Es **SAXS**: dispersión elástica de rayos X por la proteína en disolución, a ángulos pequeños, restando el tampón. En la abscisa va **q = 4π·sen θ/λ** (Å⁻¹) y en la ordenada la intensidad **I(q)** en escala absoluta (cm⁻¹) y logarítmica. La curva tiene oscilaciones (un mínimo hacia 0,13 Å⁻¹): es una partícula con estructura definida. El **recuadro** es la **gráfica de Guinier** (ln I frente a q²): es una **recta larga**, así que la muestra es **monodispersa**, sin agregados ni repulsión, y de la pendiente sale el R<sub>G</sub> (= √(−3·pendiente)) y del corte, I(0), que da una masa consistente con el **trímero**.

**1.4. Respuesta de 10:** En el **Kratky normalizado**, la **BSA** (gris) es la referencia de proteína **globular y rígida**: campana con el máximo hacia q·R<sub>G</sub> ≈ 1,7, que vuelve casi a cero. La **Tau** (marrón) es la referencia de **IDP**: sube sin parar. La VSG (negro) es **intermedia**: tiene **varios máximos** (hacia 2 y hacia 5), propios de una partícula con **varios dominios** u oligomérica, y la curva **no vuelve a cero**, lo que indica **cierta flexibilidad**. La **P(r)** no es una campana simétrica: tiene **dos máximos** (≈ 40 y 70 Å), un hombro a ≈ 120 Å y una **cola larga** hasta **D<sub>max</sub> ≈ 165 Å**: la partícula es **alargada** (relación de elongación > 2, según los autores) y con varios dominios. Conclusión: un **trímero alargado, no globular, con partes flexibles**. Cuadra con la sobrestimación de masa de la AGF.

**1.5. Respuesta de 10:** El **χ²** mide lo bien que el perfil calculado reproduce los datos dentro del error: ≈ 1 es un buen ajuste. **167,9** es pésimo: el trímero de AlphaFold como **una sola estructura rígida no existe así en disolución**. Que un **conjunto de conformaciones** con el dominio C-terminal en distintas posiciones ajuste bien indica que ese dominio es **flexible** y se mueve respecto al núcleo trimérico (lo que ya sugería el Kratky que no volvía a cero). El SAXS mide el **promedio** de todas las conformaciones de la disolución, y un modelo rígido no lo reproduce.

###### P2 · Dominio RTX y cationes

**2.1. Respuesta de 10:** En la abscisa, **q** (nm⁻¹, en escala log) = 4π·sen θ/λ; en la ordenada, la intensidad dispersada **I(q)** en unidades arbitrarias (escala log), con las curvas **desplazadas** para que no se solapen. El R<sub>G</sub> se calcula con la **aproximación de Guinier**: se representa ln I frente a q² en la zona de **q bajo** (q·R<sub>G</sub> < 1,3, como dicen los autores), se ajusta una recta y R<sub>G</sub> = √(−3·pendiente).

**2.2. Respuesta de 10:** Sin cationes (Tris) el R<sub>G</sub> es de **3,8 nm**: el dominio está **desordenado**. Con **Mg²⁺** (1 y 10 mM) sigue igual (3,5–3,8 nm): el Mg²⁺ **no lo pliega**. Con **Ca²⁺**, ya a **1 mM** (y a 3 mM), el R<sub>G</sub> baja a **2,0 nm**: se **compacta**, se pliega en el rollo β. Con **Sr²⁺** hace falta más concentración: a 1 mM se queda en **3,1 nm** (plegado parcial) y a **10 mM** llega a **2,1 nm**, como con Ca²⁺. Con **Ba²⁺**, incluso a 10 mM solo baja a **2,7 nm**: plegado **parcial**. Orden de eficacia: **Ca²⁺ > Sr²⁺ > Ba²⁺ >> Mg²⁺**. En la figura 1C se ve lo mismo: con Ca²⁺ y Sr²⁺ 10 mM aparecen **oscilaciones** a q medio y alto (estructura ordenada), que no tienen la muestra sin cationes ni la de Mg²⁺.

**2.3. Respuesta de 10:** En el **Kratky adimensional**, sin cationes (gris) la curva **sube y se queda en meseta** hacia 1,5–2: **desordenado**. Con Mg²⁺ es igual (un máximo ancho que casi no baja). Con **Ca²⁺** y **Sr²⁺ 10 mM** aparece una **campana** con el máximo hacia q·R<sub>G</sub> ≈ 2 y altura ≈ 1,2, que **baja** hasta ≈ 0,4: **plegado y compacto**, cerca de la referencia globular (√3; 1,1). Con Sr²⁺ 1 mM y con Ba²⁺ hay un máximo pero bajan menos: **intermedios**, parcialmente plegados. En la **P(r)**, sin cationes y con Mg²⁺ la curva es ancha, con un hombro y una cola larga hasta **D<sub>max</sub> ≈ 15–16 nm** (desordenada). Con Ca²⁺ y Sr²⁺ 10 mM es **estrecha y casi simétrica**, con D<sub>max</sub> ≈ 9–10 nm (compacta). Con Ba²⁺ y Sr²⁺ 1 mM, intermedia (D<sub>max</sub> 12–13 nm). Todo es **consistente** con los R<sub>G</sub>: las tres gráficas dicen lo mismo.

**2.4. Respuesta de 10:** Los sitios del rollo β están hechos para el **Ca²⁺** (114 pm). El **Sr²⁺** (132 pm) es algo mayor y cabe, pero con menos afinidad: necesita más concentración para plegar igual. El **Ba²⁺** (149 pm) es demasiado grande y solo ocupa bien algunos sitios: plegado parcial. El **Mg²⁺** (86 pm) es demasiado pequeño y además prefiere rodearse de agua (una capa de hidratación muy fuerte, dato que no da el enunciado), así que no se coordina bien con los Asp de los sitios. La selectividad es por el **tamaño del ion**, con un óptimo en el Ca²⁺.

**2.5. Respuesta de 10:** **Dicroísmo circular en el UV lejano** (Tema 3). Sin cationes, un espectro de **ovillo**, con un mínimo hacia **200 nm**. Con Ca²⁺, un espectro de **lámina β**, con un mínimo hacia **218 nm**. Una valoración con Ca²⁺ siguiendo la señal a 218 nm daría además la afinidad por cada ion. (Es lo que hicieron los autores: el Ca²⁺ se une unas cinco veces mejor que el Sr²⁺.) También valdría la **RMN** (un ¹H-¹⁵N HSQC con las señales muy dispersas al plegarse, Tema 7).

###### P3 · G-cuádruplex 2GKU

**3.1. Respuesta de 10:** Los rayos X los dispersan los **electrones**, y la señal depende de la **diferencia de densidad electrónica** con el disolvente (el **contraste**). Los ácidos nucleicos tienen muchos **fosfatos** (P, con Z = 15) y son mucho más densos en electrones que las proteínas, así que tienen **mucho más contraste** con el agua. Por eso un oligonucleótido de solo ~7,5 kDa da buena señal. (La dispersión depende de la **composición (Z)**.)

**3.2. Respuesta de 10:** **(A) Perfil:** en KCl pH 7,2 (negro) y LiCl (rojo), I(q) es plana al principio y cae a partir de q ≈ 0,1 Å⁻¹: partícula **pequeña y compacta**. A pH 11,5 (azul) la curva cae **antes**, desde q muy bajo, y **más despacio** a q alto: partícula **más grande y desordenada**. **(B) Kratky adimensional:** en K⁺ y Li⁺ hay una **campana** con el máximo justo en la referencia globular (q·R<sub>G</sub> ≈ √3, altura ≈ 1,1) que **baja**: **plegado y compacto**. A pH 11,5 la curva sube y se queda en una **meseta** hacia 1,7: **desplegado y flexible**. **(C) P(r):** en K⁺, una **campana estrecha** con el máximo a ≈ 15 Å y **D<sub>max</sub> ≈ 40 Å**. En Li⁺, casi igual, con una D<sub>max</sub> **algo mayor** (≈ 45 Å). A pH 11,5, una curva **ancha y baja**, con cola larga hasta **D<sub>max</sub> ≈ 83 Å**: desordenado. Conclusión: el 2GKU está **plegado en G4 con K⁺** y **desplegado a pH 11,5**. Con **Li⁺** sigue **compacto**, casi del tamaño del G4, pero algo más grande: no forma un G4 estable, aunque las bases siguen **apiladas** y la hebra plegada sobre sí misma (los autores lo confirman por CD).

**3.3. Respuesta de 10:** Una D<sub>max</sub> **mayor** que la de una hebra rígida y estirada en forma B significa que a pH 11,5 la hebra está **extendida y flexible**, explorando conformaciones muy estiradas (las repulsiones entre los fosfatos y las guaninas desprotonadas la estiran). No hay ningún plegamiento. Como D<sub>max</sub> es la distancia **máxima** de todas las conformaciones de la disolución, basta con que algunas estén muy extendidas para que sea grande. Por eso para describirla se necesita un **conjunto de conformaciones** (EOM), no un solo modelo.

**3.4. Respuesta de 10:** En la **gráfica de Guinier**, la pendiente (−R<sub>G</sub>²/3) se haría **menos negativa** con el tiempo: la recta se iría **aplanando**, de R<sub>G</sub> = 24,3 Å a 12,6 Å. I(0) **no cambiaría** (misma masa: es una sola hebra que se pliega, no se une a otras), y si cambiara indicaría agregación. En la **P(r)**, la curva ancha con cola hasta 83 Å se iría **estrechando** hacia una campana con D<sub>max</sub> ≈ 45–48 Å: el **colapso** de la hebra extendida a una partícula compacta.

**3.5. Respuesta de 10:** El **dicroísmo circular** en el UV cercano (Tema 3). Los G4 tienen espectros de CD característicos de las bases apiladas: el **híbrido 1** da un **máximo hacia 290 nm**, un hombro hacia 265 nm y un mínimo hacia 240 nm. La hebra desplegada da un espectro casi plano.

###### P4 · Transtiretina

**4.1. Respuesta de 10:** El **SEC-SAXS** separa la muestra por tamaño justo antes del haz, así que se mide cada especie **pura**, sin agregados, y se elige la zona del pico donde la muestra es homogénea. Que el **R<sub>G</sub> sea constante (24,3 Å)** en todo el pico indica una **sola especie** (monodispersa): si hubiera mezcla de oligómeros, el R<sub>G</sub> bajaría del principio al final del pico. Con la concentración (UV) y la I(0) se calcula **N ≈ 4** en todo el pico: la TTR es un **tetrámero** en disolución, como en el cristal.

**4.2. Respuesta de 10:** El **χ²** mide lo bien que el perfil calculado con CRYSOL a partir de cada estructura cristalina reproduce los datos (≈ 1 sería perfecto). El mejor es **1TTA** (χ² = 6,1) y el peor, **3I9P** (11,6): todas reproducen el tetrámero, pero 1TTA es la que más se parece a la proteína en disolución. Se distinguen **solo a q alto** porque las cinco son el **mismo tetrámero** con el mismo tamaño y la misma forma global, así que coinciden a q bajo (la zona de tamaño y forma). Solo difieren en **detalles pequeños** (la posición de algunos lazos y cadenas laterales, la hidratación), que corresponden a distancias cortas y por tanto a **q alto** (por eso el paper mide también WAXS). Ningún χ² es ≈ 1: en disolución hay detalles (lazos móviles, agua) que ningún cristal reproduce del todo.

**4.3. Respuesta de 10:** Con **tafamidis 1:1** en urea 8 M (2a), I(0) da un **pico único** y en la zona gris el R<sub>G</sub> se mantiene **constante en ≈ 30 Å**: sigue siendo un **tetrámero**, algo más grande que sin urea (25,2 Å), quizá con partes expandidas. A partir del fotograma 40 el R<sub>G</sub> sube (hasta 54 Å) en la cola del pico, donde la señal es baja (especies más grandes que salen mezcladas). Con **tolcapona 1:1** (2b), el pico es más ancho, I(0) no vuelve a la línea base y el R<sub>G</sub> está siempre por encima de **47 Å** y sube hasta 60 Å: la TTR se ha **agregado**. Por tanto, con un fármaco por tetrámero, el **tafamidis protege mucho mejor**. En la figura 2c, el perfil del complejo con tafamidis coincide con el calculado de su estructura cristalina (4D7B en el paper; la leyenda pone 8AWW) en la zona media, pero **a q bajo los datos suben por encima del modelo** (la flecha): hay una **pequeña fracción de agregados** o especies grandes incluso en el pico.

**4.4. Respuesta de 10:** **Depende de la relación fármaco:proteína.** Sin urea, los dos complejos tienen el mismo R<sub>G</sub> (25,2 Å), y con **dos fármacos por tetrámero (2:1)** los dos conservan el tetrámero en urea 8 M (R<sub>G</sub> ≈ 25,8 Å): con los dos sitios llenos estabilizan **igual**. Pero con **uno solo (1:1)**, el tafamidis mantiene el tetrámero y el tolcapona no: el tafamidis se une mucho mejor al **primer sitio** (es lo que dicen los autores, citando medidas termodinámicas previas). Así que no es consistente decir que estabilizan igual en todas las condiciones.

**4.5. Respuesta de 10:** Por ejemplo, la **RMN**: un ¹H-¹⁵N HSQC (Tema 7) de la TTR marcada con ¹⁵N en urea creciente. Las señales del tetrámero plegado (dispersas) desaparecen y aparecen las del monómero desplegado (agrupadas en 7,8–8,5 ppm). O la **fluorescencia del Trp** o el **CD a 218 nm** frente a la concentración de urea (Tema 3), aunque esas miden el desplegamiento, no directamente la disociación. La **SEC-MALS** daría la masa de cada especie.

###### P5 · Transportador ABC TM287/288

**5.1. Respuesta de 10:** De cada curva se hace una **gráfica de Guinier** (ln I frente a q², a q bajo) y se calcula R<sub>G</sub> = √(−3·pendiente). Los errores salen del ajuste. Hace falta un **sincrotrón** porque para seguir un cambio en segundos hay que medir cada curva en **milisegundos** (exposiciones de 25 ms en el paper), y con una fuente de laboratorio no habría bastantes fotones dispersados para tener una curva con poco ruido en tan poco tiempo.

**5.2. Respuesta de 10:** Al añadir ATP, el R<sub>G</sub> **baja rápido**: en **10–30 s** llega a **ΔR<sub>G</sub> ≈ −3 Å** (zona rosa). Luego **sube un poco** y se estabiliza en **ΔR<sub>G</sub> ≈ −2 Å** desde los 60 s hasta el final (zona amarilla). Con los valores teóricos: IF → Occ da ΔR<sub>G</sub> = 44,0 − 47,9 = **−3,9 Å**, y Occ → OF, **+1,4 Å** (en total, IF → OF = −2,5 Å). Así que el mínimo transitorio corresponde a la acumulación del estado **ocluido** (más compacto: los dominios de unión de nucleótido se juntan al unir ATP), y la meseta final, al estado **abierto hacia fuera**, en el que se abre la parte transmembrana hacia el exterior. El transportador pasa por **IF → Occ → OF**, y se ve en tiempo real. Que el mínimo experimental (−3 Å) sea algo menor que el teórico (−3,9 Å) es lógico: ninguna población es del 100 %, todas las moléculas no cambian a la vez.

**5.3. Respuesta de 10:** Es fiable porque es **sistemático** en varios puntos consecutivos y bastante mayor que las barras de error (±0,5 Å), y porque todas las curvas se miden con la misma muestra. Para descartar agregación o disociación hay que comprobar **I(0)**: si el transportador se agregara, I(0) **aumentaría** (y la gráfica de Guinier se curvaría hacia arriba); si se disociaran las dos subunidades, **disminuiría**. Si I(0) se mantiene **constante**, la masa no cambia y la variación de R<sub>G</sub> es un **cambio de conformación**. En el paper las diferencias se ven en q = 0,015–0,05 Å⁻¹ (cambios a gran escala).

**5.4. Respuesta de 10:** El **IF abierto** (47,9 Å): con él, el paso a Occ da −3,9 Å, del orden del −3 Å medido. Un IF más cerrado, como el de la estructura cristalina, daría solo −0,2 Å al pasar a Occ, y no habría ningún mínimo visible. En disolución, el transportador en reposo está **más abierto** que en el cristal (el empaquetamiento del cristal o el detergente lo cierran). Es un ejemplo de lo que el SAXS aporta: comprobar si una estructura cristalina representa la molécula en disolución.

###### P6 · CD2AP

**6.1. Respuesta de 10:** En la **WT** (A, B), la masa del MALS **no es constante** a lo largo del pico: baja de **≈ 650 kDa** al principio a **≈ 200 kDa** al final. Es una **mezcla de oligómeros** de distinto tamaño (de unas 3 a unas 9 subunidades de 73 kDa), que no se separan del todo: **no es una sola especie**. Los autores dan una media de 400–450 kDa (5–7 subunidades). En el **K301M** (A′, B′) la masa es casi **constante, ≈ 150–200 kDa**: **dímeros o trímeros**, más homogéneos, que eluyen más tarde (a 73 min frente a 65 min de la WT: son más pequeños). La mutación **reduce la oligomerización**.

**6.2. Respuesta de 10:** En la figura 2B, la recta va de ln I ≈ **10,37** en q² = 0,012 nm⁻² a ≈ **9,76** en q² = 0,028 nm⁻². Pendiente = (9,76 − 10,37)/(0,028 − 0,012) ≈ **−38 nm²**. R<sub>G</sub> = √(3 × 38) ≈ **10,7 nm**, el valor de los autores. Pero la zona de ajuste llega hasta q = √0,028 = **0,167 nm⁻¹**, y q·R<sub>G</sub> = 0,167 × 10,7 = **1,79**, muy por encima de 1,3. Ni siquiera el primer punto (q = √0,012 = 0,11 nm⁻¹; q·R<sub>G</sub> = 1,17) está del todo dentro. **No se ha respetado el límite de Guinier** que los propios autores dicen haber usado (q ≲ 0,12 nm⁻¹). Lo mismo en el mutante: pendiente ≈ −31 nm², R<sub>G</sub> ≈ 9,6 nm, y q llega a √0,042 = 0,205 nm⁻¹, con q·R<sub>G</sub> ≈ 2. Fuera de la zona de Guinier, el R<sub>G</sub> que sale **no es fiable** (en partículas grandes y alargadas suele salir **subestimado**). Además, en B′ los puntos se curvan respecto a la recta.

**6.3. Respuesta de 10:** En los dos casos la P(r) es **asimétrica**: un máximo a r ≈ 10 (nm, aunque el eje no lo dice), un hombro hacia 20 y una **cola larga** hasta D<sub>max</sub> ≈ 35–38 (WT) y ≈ 34 (K301M). Es una partícula **alargada** o con dominios separados y flexibles, no globular. La WT es algo más extendida, con el hombro más marcado. D<sub>max</sub>/R<sub>G</sub> ≈ 3,3–3,5: alargada, pero no un bastón.

**6.4. Respuesta de 10:** **No cuadra del todo.** Un R<sub>G</sub> de 10,7 nm es el doble del de una proteína globular de 400 kDa. Explicaciones posibles: (1) la CD2AP tiene **regiones desordenadas** y forma oligómeros **muy extendidos y flexibles**, con un R<sub>G</sub> mucho mayor que el de una proteína compacta de la misma masa; (2) la muestra es una **mezcla de oligómeros** (lo dice el MALS), y el SAXS da un R<sub>G</sub> **promediado y pesado hacia las especies más grandes** (dispersan más: I ∝ M²), así que un poco de oligómeros grandes sube mucho el R<sub>G</sub>; (3) el SAXS se midió **sin columna** a 7 mg/mL, y puede haber **agregados**; (4) el ajuste de Guinier está fuera de su zona de validez (apartado 6.2), así que el número en sí es dudoso. El valor de ~5 nm para una proteína globular de 400 kDa sale de la relación empírica R<sub>G</sub> ≈ 0,22·N<sup>0,38</sup> nm (N = número de residuos).

**6.5. Respuesta de 10:** Algunos problemas:

1. **Guinier fuera de su zona** (q·R<sub>G</sub> ≈ 1,8–2 frente a 1,3), contradiciendo lo que dice el propio texto.
2. **Ejes de la P(r) sin unidades** («r (Distance)»): ¿nm o Å? Por el texto deben ser nm.
3. **Perfiles en escalas distintas:** WT de 10⁰ a 10⁵ y K301M de 10⁻⁶ a 10¹. Así no se pueden comparar las intensidades. Y el rótulo «log₁₀q» en un eje que ya es logarítmico es redundante.
4. **SEC-MALS:** la masa de la WT cambia 3 veces a lo largo del pico (650 a 200 kDa), así que dar «una media» no tiene mucho sentido. Además, el texto dice 300–500 kDa y la figura muestra hasta 650. En B′, la curva de índice de refracción tiene un **salto brusco** hacia 74,7 min, que parece un artefacto.
5. La tabla del paper dice que el R<sub>G</sub> sale «de P(r)», mientras que el texto dice que sale de Guinier.
6. Se midió el SAXS **sin SEC** en una muestra heterogénea: el R<sub>G</sub> es un promedio difícil de interpretar.

###### P7 · Nucleoproteína del virus Yezo

**7.1. Respuesta de 10:** Es el **cromatograma del SEC-SAXS**: la intensidad dispersada media de cada fotograma (azul) a lo largo de la elución, que dibuja el pico de la proteína, y el **R<sub>G</sub>** calculado en cada fotograma (naranja). Se eligen los fotogramas **del centro del pico** (1300–1380) porque ahí la concentración es máxima (más señal) y el **R<sub>G</sub> es constante** (≈ 20 Å), es decir, la muestra es una **sola especie**. En los bordes del pico hay poca señal o mezcla con otras especies. El tampón se resta con los fotogramas de antes del pico.

**7.2. Respuesta de 10:** **Monómero, sí:** la masa por SAXS (13,8 kDa) coincide con la teórica (14,3 kDa). **Globular, no del todo.** En el **Kratky adimensional** (1d), el máximo está hacia **s·R<sub>G</sub> ≈ 2,3** con una altura de **≈ 1,4**, desplazado a la derecha y por encima de la referencia globular (√3 ≈ 1,73; 1,1), y la curva **no vuelve a cero** a s·R<sub>G</sub> altos (se queda hacia 1). Eso indica una partícula **alargada** y con **cierta flexibilidad**. La **P(r)** (1e) **no es simétrica**: máximo a r ≈ 20 Å y una **cola larga** hasta D<sub>max</sub> = 65 Å, propia de una forma **alargada**. Además, D<sub>max</sub>/R<sub>G</sub> = 65/19 ≈ **3,4**, más que lo de una esfera (≈ 2,6). Es un dominio **compacto pero alargado**, con extremos algo flexibles (lo que también da la dinámica molecular del paper). Los autores exageran al llamarlo «globular» (más adelante en el paper reconocen que es «ligeramente alargado»).

**7.3. Respuesta de 10:** El **CRYSOL** calcula el perfil de SAXS de una **estructura atómica** ya conocida (aquí, el modelo de AlphaFold3) y lo compara con los datos: comprueba si esa estructura **es la de la disolución**. El **DAMMIN** y el **GASBOR** son **ab initio**: no usan ninguna estructura. El DAMMIN llena un volumen con «bolitas» (*dummy atoms*) y el GASBOR con una cadena de «residuos ficticios» (tantos como residuos tiene la proteína), y los mueven hasta reproducir la curva. Dan una **envoltura** de baja resolución. Los χ² son **1,7** (CRYSOL) y **1,3** (GASBOR), los dos cercanos a 1: el **modelo de AlphaFold reproduce bien la proteína en disolución**, y el modelo ab initio, que está hecho para ajustar los datos, lo hace algo mejor.

**7.4. Respuesta de 10:** Sí. La envoltura mide **68 × 31 Å**: es alargada (más del doble de larga que de ancha) y su longitud coincide con la **D<sub>max</sub> = 65 Å** de la P(r) (las bolitas tienen su propio radio, así que la envoltura sale algo mayor). Una forma alargada explica la **cola de la P(r)** y el **máximo desplazado del Kratky**. Y el modelo de AlphaFold **encaja dentro** de la envoltura. Las tres cosas son coherentes, y contradicen que sea «globular».

**7.5. Respuesta de 10:** En la leyenda de la figura 2a, la línea azul (los **datos experimentales**) **no tiene nombre**. Además, la escala del eje Y va de 0 a −9 en log₁₀ I y la curva ocupa solo una pequeña parte, con mucho ruido a s > 0,25 Å⁻¹ que no se ha recortado: no se ve bien la diferencia entre los dos modelos. Y se usa **s** para lo que en el texto es q, sin decirlo.
