<div class="cab" markdown="1">
<div class="t1">Tema 6 : Difracción de rayos X</div>
<div class="t2">2º CURSO / PRIMER CUATRIMESTRE</div>
<div class="n">JAVIER FALERO ÁLVAREZ</div>
<div class="g">GRADO EN BIOQUÍMICA · ESTRUCTURA DE MACROMOLÉCULAS</div>
<hr>
</div>

[[TOC]]

<div class="newpage"></div>

# 1.La idea: ver átomos sin lente <span class="ex">· ha caído en examen</span>

## 1.1 Lo mínimo sobre ondas

La luz, los rayos X y las ondas de radio son la misma cosa: **ondas electromagnéticas**. Una onda se describe con tres datos:

- La **longitud de onda (λ)**: la distancia entre dos crestas seguidas. Los rayos X tienen una λ diminuta, de **~1 Å** (0,1 nm); la luz visible, de 400–700 nm.
- La **amplitud**: lo alta que es la cresta. Lo que mide un detector es la **intensidad**, que es la amplitud **al cuadrado**.
- La **fase**: en qué punto del ciclo está la onda en un sitio dado (en una cresta, en un valle o a medio camino). Dos ondas pueden ser iguales en λ y amplitud y estar **desfasadas**: una en cresta cuando la otra está en valle.

Cuando dos ondas llegan al mismo punto, **se suman**. Si llegan **en fase** (cresta con cresta), se refuerzan: **interferencia constructiva**. Si llegan **desfasadas media onda** (cresta con valle), se anulan: **interferencia destructiva**. Es lo que pasa con las olas de dos piedras tiradas a un estanque: en unos sitios el agua sube el doble y en otros se queda quieta. **Toda la cristalografía se basa en esto.**

## 1.2 Por qué rayos X

Para ver un objeto, la luz que usamos tiene que tener una **longitud de onda** del orden de lo que queremos ver. Con la fórmula de **Abbe** (la misma del Tema 5), lo más pequeño que se puede distinguir es, como mucho, **λ/2**. Con luz visible no se pueden ver átomos, que están separados ~**1,5 Å** (0,15 nm): es como intentar palpar las letras de un libro con guantes de boxeo. Los **rayos X** tienen justo la λ adecuada: **~1,5 Å**.

Pero hay tres problemas, y la cristalografía es la solución a cada uno:

| Problema | Solución |
|---|---|
| **No hay lentes para rayos X**: no se pueden enfocar para formar una imagen | Se **miden** la dirección y la intensidad de los rayos que salen desviados y la imagen se **reconstruye calculando** (con la transformada de Fourier) |
| **Una molécula sola dispersa muy poco** | Se usa un **cristal**: millones de moléculas iguales y ordenadas que **suman** su señal |
| Además, el detector **no mide la fase** de las ondas | Hay que **recuperarla** con trucos (apartado 6): es el «problema de la fase» |

[[IMG img/emm06/d07.jpg 55%]]
<p class="cap">«¿Dónde está la lente?». La lente del microscopio se sustituye por un ordenador: se miden los haces, se calcula el mapa de densidad electrónica y se construye un modelo que encaje en él.</p>

**Qué ven los rayos X: los electrones.** Los rayos X rebotan (se **dispersan**) en las **nubes de electrones** de los átomos. Por eso lo que se obtiene no es una foto de los átomos, sino un **mapa de densidad electrónica**: dónde hay muchos electrones (átomos pesados, enlaces) y dónde no. Sobre ese mapa se **construye el modelo atómico**.

## 1.3 Por qué hace falta un cristal

Un **cristal** es una **repetición ordenada en 3D** de la misma unidad, la **celdilla unidad**, que contiene una o varias moléculas relacionadas por **simetría**. En la figura se ve el proceso de una molécula a un cristal, con una proteína real (la ubiquitina).

[[IMG img/emm06/c6_cristal.jpg 100% fija]]
<p class="cap">1: una molécula. 2: la celdilla (a = 50,8, b = 42,8, c = 29,0 Å) contiene 4 copias (cada color) que se obtienen de la primera girándola 180° alrededor de tres ejes. 3: el cristal es esa caja repetida en las tres direcciones (aquí 3 × 2 × 2; uno real tiene ~10¹² moléculas).</p>

**Por qué el cristal amplifica la señal.** Cada molécula desvía (dispersa) un poquito de los rayos X en todas direcciones. En un cristal hay millones de moléculas **iguales y colocadas igual**. En casi todas las direcciones, las ondas que salen de unas y otras llegan desfasadas y **se anulan** (interferencia destructiva, apartado 1.1). Pero en unas **pocas direcciones concretas** llegan todas en fase y **se suman** (constructiva). Resultado: la señal, que con una sola molécula era continua y débil, se concentra en **puntos** muy intensos. Por ejemplo, con la crambina:

[[IMG img/emm06/f6_cristal_fft.jpg 92% fija]]
<p class="cap">Proyección 2D de la crambina (PDB 1CRN) y su transformada de Fourier. Arriba, el objeto; abajo, su difracción. Con 2 × 2 moléculas el pico central es 16 (= 4²) veces más intenso; con 6 × 6, 1296 (= 36²) veces. Si la celdilla es más grande, los puntos salen más juntos: la separación de los puntos es la inversa del tamaño de la celdilla.</p>

<div class="idea" markdown="1">
**Las 3 ideas que hay que decir siempre en el fundamento.** (1) Se **cristaliza** la proteína y se irradia con **rayos X** (λ ≈ 1 Å, del orden de las distancias entre átomos). (2) Los electrones dispersan los rayos X y, por la **ley de Bragg**, solo hay señal en direcciones concretas: un **patrón de puntos** (reflexiones). (3) Con las **intensidades** y las **fases** se calcula, por **transformada de Fourier**, el **mapa de densidad electrónica**, y en él se construye y **refina** el modelo atómico.
</div>

# 2.Obtener el cristal <span class="nx">· no ha caído</span>

## 2.1 Cristalizar una proteína

Para que una proteína cristalice hay que llevarla **poco a poco** a un estado en el que «sobra» proteína disuelta (**sobresaturación**), pero sin que precipite de golpe como un amorfo. Se baja su solubilidad con:

- **quitar agua** (evaporación);
- llevar el **pH cerca del punto isoeléctrico** (pI), donde la proteína es menos soluble;
- **sal** (efecto *salting-out*), **polietilenglicol (PEG)** o disolventes orgánicos como **precipitantes**;
- **temperatura** y **ligandos** que estabilicen una conformación.

El **diagrama de fases** dice qué pasa a cada concentración de proteína y de precipitante:

- **soluble** (subsaturación): no pasa nada;
- **metaestable**: los cristales que ya existen **crecen**, pero no nacen nuevos;
- **nucleación**: nacen cristales (núcleos) espontáneamente;
- **precipitación**: la proteína cae como un **agregado amorfo** (no sirve).

El método más usado es la **difusión de vapor** en **gota colgante** o **gota sentada**. Se mezcla una gota de proteína con la misma cantidad de solución precipitante, y se cierra junto a un pocillo con precipitante **más concentrado**. El agua pasa en forma de vapor de la gota al pocillo; la gota se concentra poco a poco y recorre el diagrama de fases hasta la zona de **nucleación**.

[[IMG img/emm06/c6_gota.jpg 92% fija]]
<p class="cap">Izquierda: una gota colgante: la gota cuelga del cubreobjetos sobre el pocillo; el agua sale de la gota (flechas) hacia la reserva, más concentrada. Derecha: el diagrama de fases. La gota empieza en C<sub>p</sub>/C<sub>A</sub> y, al perder agua, se concentra a lo largo de la diagonal hasta 2C<sub>p</sub>/2C<sub>A</sub>, en la zona de nucleación.</p>

**Requisitos de la muestra:** **5–20 mg/mL** y unos **20 mg** en total, **pureza ≥ 95 %** (homogénea en electroforesis) y bien plegada (se comprueba por **dicroísmo circular** o un **espectro de RMN 1D**). La calidad del cristal se juzga al **microscopio**: transparente, caras lisas, bordes nítidos y que brille con **luz polarizada**.

**¿Es de proteína o de sal?** Un cristal de proteína: solo aparece en las gotas con proteína (no en el control); es **frágil**; tiene **mucha agua** (~50 %), así que los **colorantes difunden** dentro; y da un **patrón de difracción** típico, con muchos puntos muy juntos, porque su celdilla es muy grande.

<div class="leer" markdown="1">
**Cómo se buscan las condiciones** <span class="nx">· solo leer</span><br>Cada proteína necesita un **barrido** de condiciones (pH, sal, PEG, temperatura): con las **matrices de Jancarik** (condiciones que ya funcionaron con otras proteínas) o con barridos aleatorios (**CRYSTOOL**). Así se han obtenido, por ejemplo, cristales de **plastocianina** en gota colgante y sentada.

**Proteínas de membrana.** Son difíciles porque tienen una zona hidrofóbica. Se cristalizan *in surfo*, en **micelas de detergente**, o *in meso*, en **fases lipídicas cúbicas (LCP)**: un «queso» de bicapas de monoacilglicerol donde la proteína se mueve en 2D y se ordena (bacteriorrodopsina, Landau 1996).
</div>

# 3.La ley de Bragg: cuándo hay un punto <span class="ex">· ha caído en examen</span>

## 3.1 Los planos que reflejan

Piensa en un huerto plantado en filas perfectas. Según desde dónde lo mires, ves los árboles alineados en **filas** de distintas direcciones: filas rectas, filas en diagonal, filas en otra diagonal más inclinada… Un cristal es igual, en 3D: dentro se pueden trazar **familias de planos paralelos** que pasan por puntos equivalentes, separados una distancia **d**. Cada familia (cada «dirección de filas») se nombra con tres números, los **índices de Miller (hkl)**, que dicen cuántas veces cortan esos planos los ejes a, b y c de la celdilla.

**William L. Bragg** (1913) vio que la difracción se entiende como si los rayos X **rebotaran** en esos planos, como la luz en un espejo. Pero hay muchos planos uno detrás de otro, y el rayo que rebota en el segundo plano recorre un **camino más largo** que el que rebota en el primero: exactamente **2·d·sen θ** de más. Si ese camino extra es un número **entero** de longitudes de onda (1, 2, 3…), las dos ondas salen **en fase y se suman**; si no, salen desfasadas y, sumando todos los planos, se **anulan**:

<div class="fml"><b>n · λ = 2 · d · sen θ</b>   (ley de Bragg)</div>

donde **n** es un número entero, **λ** la longitud de onda, **d** la distancia entre planos y **θ** el ángulo de incidencia.

[[IMG img/emm06/c6_bragg.jpg 74% fija]]
<p class="cap">el haz (azul y rojo) llega a planos paralelos de átomos (en marrón) y sale con el mismo ángulo θ.</p>

[[IMG img/emm06/f6_bragg.jpg 92% fija]]
<p class="cap"> A: con el ángulo adecuado, el camino extra (verde) es justo una λ: las dos ondas salen en fase y su suma es una onda el doble de alta (recuadro). B: con otro ángulo salen a destiempo y se anulan: no hay punto.</p>

**Qué significa en la práctica**:

- Solo se detecta difracción **cuando se cumple Bragg**: por eso el patrón es de **puntos discretos** y no una mancha.
- Cada punto (cada **reflexión hkl**) corresponde a **una familia de planos**.
- Su **intensidad** depende de **cuántos electrones** hay en esos planos.
- Como en cada orientación solo unas pocas familias cumplen Bragg, el cristal **se gira** durante el experimento para registrar todas.
- **Distancias pequeñas dan ángulos grandes**: sen θ = λ/2d. Los puntos lejos del centro corresponden a d pequeñas, es decir, a **detalle fino** (alta resolución).

<div class="examen" markdown="1">
📌 **Ha salido en examen**: explicar la ley de Bragg y que la **difracción** no es lo mismo que la **refracción**. Resuelto en EX-1.
</div>

## 3.2 El experimento

La muestra (un cristal de 0,1 mm, congelado a 100 K con un crioprotector) se coloca en un **goniómetro** que la **gira** en el haz; detrás, un **detector** registra los puntos.

[[IMG img/emm06/c6_difrac.jpg 72% fija]]
<p class="cap">del difractómetro: la fuente da un haz de rayos X (amarillo); el cristal (verde) gira; cada rayo que cumple Bragg (rojo) llega al detector y deja un punto. Los puntos más intensos están cerca del centro.</p>

<div class="leer" markdown="1">
**La fuente: el sincrotrón** <span class="nx">· solo leer</span><br>En el laboratorio los rayos X salen de un **tubo** (λ del cobre = 1,54 Å). Los mejores datos se toman en un **sincrotrón**: un anillo donde electrones casi a la velocidad de la luz emiten rayos X al curvarse (imanes de curvatura, onduladores, *wigglers*). Su haz es muy **brillante**, muy **colimado** y **sintonizable** (se puede elegir λ, útil para el MAD del apartado 6). En España está **ALBA** (Barcelona); otros ejemplos son **Diamond** (Reino Unido, línea I23) y los **láseres de electrones libres (XFEL)** de 4.ª generación, con pulsos de femtosegundos.
</div>

<div class="leer" markdown="1">
**Espacio recíproco y esfera de Ewald** <span class="nx">· solo leer</span><br>Como sen θ es proporcional a **1/d**, se representa cada familia de planos por un **punto** a una distancia 1/d del origen, en la dirección perpendicular a los planos. Todos esos puntos forman la **red recíproca**: el patrón de difracción es, literalmente, una imagen de ella. **P. P. Ewald** dio la construcción geométrica: se dibuja una esfera de radio **1/λ**; un punto de la red recíproca difracta **cuando toca la esfera**. Girar el cristal gira la red y va haciendo que nuevos puntos toquen la esfera. Los puntos que se pueden medir están dentro de la **esfera de resolución** (radio 2/λ): la resolución máxima posible es **λ/2**.
</div>

[[IMG img/emm06/c6_ewald.jpg 84% fija]]
<p class="cap">Izquierda: los puntos de la red recíproca que tocan la esfera de Ewald (azul) están en rojo: son los que difractan con esa orientación del cristal. Derecha: el esquema de clase.</p>

# 4.De los puntos al mapa: Fourier y la fase <span class="bx">· base para el examen</span>

## 4.1 Factor de estructura

Cada punto del patrón (cada reflexión hkl) es una onda que sale del cristal. Esa onda es la **suma** de las ondas que salen de **todos los átomos** de la celdilla: cada átomo contribuye a **todos** los puntos. Lo que aporta cada átomo es su **factor de dispersión atómica (f)**, que crece con su **número de electrones**: un S (16 electrones) dispersa mucho más que un H (1). Y cada átomo contribuye con una **fase** distinta, según dónde esté colocado dentro de la celdilla. La suma de todas las aportaciones para una reflexión es el **factor de estructura F(hkl)**:

<div class="fml"><b>F(hkl) = f<sub>A</sub> + f<sub>B</sub> + f<sub>C</sub> + … = |F(hkl)| · e<sup>iφ(hkl)</sup></b></div>

Se escribe como un **número complejo** porque así se guardan a la vez los dos datos de una onda: el **módulo |F|** (la amplitud, lo grande que es) y la **fase φ** (en qué punto del ciclo empieza). Una forma de imaginarlo es una flecha: |F| es su longitud y φ el ángulo hacia el que apunta. Sumar las aportaciones de los átomos es poner sus flechas una detrás de otra.

## 4.2 La densidad electrónica es la transformada de Fourier de F

Ahora el camino inverso: de los puntos medidos a la molécula. Cualquier forma, por complicada que sea, se puede construir **sumando ondas** sencillas de distintas longitudes de onda, cada una con su amplitud y su fase (igual que un sonido complejo es la suma de muchas notas). Cada reflexión hkl aporta una de esas ondas. Si se conocieran todos los F (amplitud y fase de cada una), al sumarlas se reconstruiría la **densidad electrónica** en cada punto (x, y, z) de la celdilla. Esa suma es la **transformada de Fourier**:

<div class="fml"><b>ρ(x, y, z) = (1/V) · Σ<sub>hkl</sub> |F(hkl)| · e<sup>−2πi(hx + ky + lz) + iφ(hkl)</sup></b></div>

## 4.3 El problema de la fase

El detector solo mide **cuánta luz** llega a cada punto, es decir, la **intensidad**, que es el **cuadrado de la amplitud**: **I ∝ |F|²**. **La fase se pierde**: el detector no sabe en qué punto del ciclo llegó cada onda. Es como tener todas las notas de una canción con su volumen, pero sin saber en qué momento suena cada una: no se puede reconstruir la canción. Y la fase lleva **la mayor parte de la información**: si se combinan las amplitudes de una molécula con las fases de otra, sale la **segunda**, como se ve con dos «moléculas» de juguete.

[[IMG img/emm06/f6_fase.jpg 90% fija]]
<p class="cap">Se toman las amplitudes de una molécula y las fases de la otra y se hace la transformada inversa: lo que sale se parece siempre a la que puso las fases. Por eso, sin fases no hay estructura.</p>

<div class="leer" markdown="1">
**Cómo se recuperan las fases** <span class="nx">· solo leer</span><br>Son tres métodos:

- **Reemplazo isomorfo múltiple (MIR)**. Se empapa el cristal en sales de **metales pesados** (Hg, Pt, U…) que se unen sin cambiar la estructura (cristales **isomorfos**). El metal, con muchos electrones, cambia un poco las intensidades. De esas diferencias se sitúan los metales, con un **mapa de Patterson** (calculado solo con intensidades, sin fases), y con ellos se estiman las fases. Así se resolvieron la **hemoglobina** (Perutz) y la **mioglobina** (Kendrew).
- **Dispersión anómala (MAD/SAD)**. A ciertas λ, cerca del borde de absorción de un átomo pesado, el factor de dispersión tiene una parte «anómala» (f = f⁰ + f' + if''). Entonces deja de cumplirse la **ley de Friedel**: I(hkl) ≠ I(−h−k−l). Esa diferencia da las fases. Lo típico es expresar la proteína con **selenometionina**. Necesita un sincrotrón, para poder elegir λ.
- **Reemplazo molecular (MR)**. Se usan las fases de una **proteína homóloga** ya resuelta (con **≥ 30–40 % de identidad**, porque tiene un plegamiento parecido). Se **gira (R)** y se **traslada (T)** su modelo dentro de la celdilla nueva hasta que encaje con las intensidades medidas. Es el método más usado hoy; también con modelos de **AlphaFold**.
</div>

[[IMG img/emm06/c6_mr.jpg 78% fija]]
<p class="cap">del reemplazo molecular: la lisozima humana (PDB 1LZ1) como modelo conocido (gris); girada y trasladada, se coloca con sus copias de simetría (colores) en la celdilla del cristal nuevo (caja azul).</p>

## 4.4 Refinar el modelo

Con unas fases aproximadas se calcula un primer mapa, se construye el modelo (programas **COOT**, **Phenix**, **CCP4**), se calculan con él unas fases mejores, sale un mapa mejor… y así en **ciclos** («síntesis de Fourier sucesivas») hasta que el modelo explica los datos.

# 5.El mapa de densidad electrónica <span class="ex">· ha caído en examen</span>

## 5.1 Qué se ve en las figuras de los papers

El **mapa de densidad electrónica** es una nube 3D: en cada punto de la celdilla dice cuántos electrones hay. Para dibujarlo se elige un valor y se traza una **malla** (*mesh*) que rodea las zonas donde la densidad pasa de ese valor, como las curvas de nivel de un mapa de montaña que rodean las zonas por encima de cierta altura. Ese valor se da en **σ** (desviaciones estándar del mapa, una medida de cuánto varía la densidad de media): «contorneado a 1σ» quiere decir que la malla envuelve los puntos con densidad una σ por encima de la media. Cuanto más alto el σ, más exigente: solo quedan las zonas con muchos electrones. Hay tres tipos:

| Mapa | Qué es | Para qué sirve | Color típico |
|---|---|---|---|
| **2F<sub>o</sub> − F<sub>c</sub>** | La densidad «real» con menos sesgo del modelo | Ver dónde están los átomos y **mejorar el modelo** | Azul, a 1σ |
| **F<sub>o</sub> − F<sub>c</sub>** (de diferencia) | Lo **observado menos lo calculado** con el modelo | **Buscar errores** | Verde (+3σ) y rojo (−3σ) |
| **Mapa omit** | Un F<sub>o</sub> − F<sub>c</sub> calculado **quitando del modelo** un trozo (por ejemplo, el ligando) | Demostrar que la densidad del ligando **está en los datos** y no la ha puesto el modelo | Verde o gris |

**F<sub>o</sub>** son los factores de estructura **observados** (medidos) y **F<sub>c</sub>** los **calculados** a partir del modelo.

**Cómo se lee el F<sub>o</sub> − F<sub>c</sub>:**

- **Verde (positivo)**: hay electrones en los datos que el modelo **no explica**. Falta algo: un ligando, un agua, una conformación alternativa.
- **Rojo (negativo)**: el modelo pone átomos **donde no hay electrones**. Algo está mal colocado o no está (ocupación menor de 1).

[[IMG img/emm06/c6_mapas.jpg 100% fija]]
<p class="cap">Mallas azules: 2F<sub>o</sub>−F<sub>c</sub> a 1σ. A: el modelo no lleva la benzamidina y tiene la Gln192 girada; aparece densidad verde (+3σ) donde falta el ligando y roja (−3σ) donde sobra la cadena lateral. B: con el ligando colocado y la Gln192 corregida, el verde y el rojo desaparecen y el 2F<sub>o</sub>−F<sub>c</sub> envuelve el ligando.</p>

<div class="examen" markdown="1">
📌 **Ha salido en examen** (Enero 2025, pregunta 2.3): comentar el mapa de densidad del inhibidor NU6300 en la CDK2 (densidad continua entre el inhibidor y la Lys89, es decir, un enlace covalente). Resuelto en EX-4.
</div>

## 5.2 La resolución: cuánto detalle tiene el mapa

La **resolución (d<sub>mín</sub>)** es la **distancia d más pequeña** cuyos puntos se han medido bien, es decir, los puntos **más alejados** del centro del detector: **1/d = 2·sen θ/λ**. **Cuanto más pequeño el número, mejor.**

[[IMG img/emm06/c6_res.jpg 100% fija]]
<p class="cap">mapa de los residuos 42–46 de la crambina (PDB 1CRN, con la Tyr44 arriba) a cuatro resoluciones. A 1,0–1,5 Å el anillo aromático tiene su «agujero» en el centro; a 2,5 Å es un disco macizo; a 3,5 Å la cadena es un tubo con bultos.</p>

| Resolución | Qué se ve | Cómo de fiable es el modelo |
|---|---|---|
| **< 1,2 Å** (atómica) | Átomos separados; a veces los H | Excelente; se pueden refinar B anisótropos |
| **1,5–2,0 Å** | Anillos con hueco, aguas, orientación de los carbonilos | Muy bueno |
| **2,5–3,0 Å** | Cadenas laterales y su forma, pero no los átomos uno a uno | Bueno, el típico de los papers |
| **> 3,5 Å** | La cadena principal y la estructura secundaria; las cadenas laterales, apenas | Hay que tener cuidado con los detalles |

Los límites de la tabla son orientativos.

# 6.¿Es bueno el modelo? R, R<sub>free</sub> y la tabla de estadísticas <span class="ex">· ha caído en examen</span>

Todo paper de cristalografía trae una **tabla de estadísticas**: arriba, la **toma de datos** (*data collection*); abajo, el **refinamiento** (*refinement*). Entre paréntesis va la **capa de más alta resolución** (*outer shell*), que siempre es la peor.

## 6.1 La calidad de los datos: R<sub>merge</sub>, I/σ, completitud

Antes de juzgar el modelo hay que juzgar los **datos**: si las intensidades están mal medidas, ningún modelo será bueno. Cada reflexión se mide **varias veces** (por la simetría del cristal y por las vueltas del giro: es la **redundancia** o **multiplicidad**). Si los datos son buenos, todas esas medidas de lo mismo deberían dar casi lo mismo. **R<sub>merge</sub>** (o R<sub>sym</sub>) mide **cuánto se diferencian** de su media, en tanto por uno:

<div class="fml"><b>R<sub>merge</sub> = Σ<sub>hkl</sub> Σ<sub>i</sub> |I<sub>i</sub>(hkl) − Ī(hkl)| / Σ<sub>hkl</sub> Σ<sub>i</sub> I<sub>i</sub>(hkl)</b></div>

Valores correctos: **< 0,05** a baja resolución, **< 0,1** de media; en la capa de alta resolución es normal que sea mucho mayor. R<sub>merge</sub> sube con la redundancia aunque los datos sean mejores. Por eso se usa también **R<sub>meas</sub>** (o R<sub>p.i.m.</sub>), que **corrige por la redundancia N**.

| Fila de la tabla | Qué es | Qué se espera |
|---|---|---|
| **Resolution** | Intervalo de d medido | Cuanto más pequeño el segundo número, mejor |
| **Completeness** | % de las reflexiones posibles que se han medido | > 95 % |
| **Redundancy / Multiplicity** | Veces que se ha medido cada reflexión | 3–10 (en cristalografía en serie, cientos) |
| **I/σ(I)** | Señal frente a ruido | Media > 10; en la última capa, ~1–2 (se corta ahí) |
| **CC<sub>1/2</sub>** | Correlación entre dos mitades de los datos | ~0,99 de media; ≥ 0,3–0,5 en la última capa |
| **R<sub>merge</sub> / R<sub>meas</sub>** | Concordancia entre medidas repetidas | < 0,1 de media |

[[IMG img/emm06/f6_datos.jpg 100% fija]]
<p class="cap">Qué miden las filas de la tabla de toma de datos. A: en el detector, los puntos del borde son los de <b>más resolución</b> y también los más débiles; esa capa externa es la que va entre paréntesis. B: cada reflexión se mide varias veces (redundancia); R<sub>merge</sub> suma lo que se aparta cada medida de la media. C: la señal/ruido (azul) cae al ir a más resolución y se corta cuando I/σ ≈ 2; la completitud (verde) también baja en la última capa.</p>

## 6.2 La calidad del modelo: R y R<sub>free</sub>

Una vez construido el modelo (las posiciones de todos los átomos), se puede **calcular** qué patrón de puntos daría, y compararlo con el que se **midió**. Si el modelo es bueno, se parecerán mucho. El **factor R** mide la diferencia relativa entre los dos (cuánto se equivoca el modelo, en tanto por uno):

<div class="fml"><b>R<sub>work</sub> = Σ ||F<sub>obs</sub>| − |F<sub>calc</sub>|| / Σ |F<sub>obs</sub>|</b></div>

- Un modelo perfecto daría **R = 0**; átomos puestos **al azar**, ~0,6.
- Se empieza a refinar con **R < 0,4**; **R > 0,55** indica un **error grave** (por ejemplo, una celdilla mal asignada); al terminar, **R < 0,2**.

**R<sub>free</sub>**: se aparta un **5–10 % de las reflexiones**, que **no se usan para refinar**, y se calcula R solo con ellas. Es el «examen sorpresa» del modelo: si el modelo se ha ajustado al ruido (**sobreajuste**), R<sub>work</sub> baja pero **R<sub>free</sub> no**.

[[IMG img/emm06/c6_rfree.jpg 100% fija]]
<p class="cap"> A la derecha, de dónde sale cada R: de todos los puntos medidos se aparta al azar un 5–10 % (cuadrados rojos) que nunca se usa para refinar; R<sub>work</sub> (azul) se calcula con el resto y R<sub>free</sub> (rojo) solo con los apartados. A: refinado normal; los dos R bajan juntos y R<sub>free</sub> queda unas centésimas por encima. B: se añaden parámetros sin datos que los justifiquen (aguas de más, B individuales a baja resolución): R<sub>work</sub> sigue bajando y R<sub>free</sub> sube.</p>

**Lo que hay que mirar**:

- **R<sub>free</sub> − R<sub>work</sub> ≈ 0,02–0,05**. Una diferencia mucho mayor indica sobreajuste.
- **R<sub>work</sub> ≈ resolución/10** como regla rápida: a 2,0 Å, R ≈ 0,20.
- **Desviaciones de la geometría ideal**: enlaces **< 0,02 Å** y ángulos **< 2–4°**.

[[IMG img/emm06/d56.jpg 70%]]
<p class="cap">Tabla de estadísticas de tres estructuras del mismo dominio PAS-GAF (a 100 K en sincrotrón y a temperatura ambiente con láser de electrones libres). La de 100 K, a 1,35 Å, tiene R<sub>work</sub>/R<sub>free</sub> = 0,141/0,171; las de temperatura ambiente, a 2,1–2,2 Å, ~0,18/0,21 y B medio mucho mayor (43–50 frente a 25 Å²).</p>

<div class="examen" markdown="1">
📌 **Ha salido en examen**: comentar una tabla de cristalografía (todos los R) y escribir un pie de figura; elegir entre dos estructuras por su resolución y su R (Diciembre 2019, pregunta 3.1); y un R = 0,202 con factores B. Resueltos en los EX-2, EX-5 y EX-6.
</div>

# 7.Factor B, ocupación y residuos que no se ven <span class="ex">· ha caído en examen</span>

## 7.1 El factor B (factor térmico)

Cada átomo del modelo lleva, además de sus coordenadas, un **factor B** (o **factor térmico**, o de **temperatura**) que mide **cuánto se «emborrona»** su densidad. Ese desorden puede ser:

- **dinámico**: el átomo **vibra o se mueve** (movilidad de la molécula);
- **estático**: está en posiciones **algo distintas** de una celdilla a otra.

Si se debiera solo a la vibración térmica, el B se relaciona con cuánto se aparta el átomo, de media, de su posición: el **desplazamiento cuadrático medio** ⟨u²⟩ (la media de los cuadrados de esos desplazamientos, en Å²):

<div class="fml"><b>B = (8/3)·π²·⟨u²⟩ ≈ 26,3·⟨u²⟩</b></div>

Aquí ⟨u²⟩ es el desplazamiento en 3D; medido en una sola dirección, la misma relación se escribe B = 8π²⟨u²⟩ (como en el Tema 8). Lo importante: **B alto = el átomo se mueve más o está peor definido**. Valores normales: **cadena principal 5–35 Å²**, **cadenas laterales 5–60 Å²**.

[[IMG img/emm06/c6_bfac.jpg 100% fija]]
<p class="cap">Izquierda: factor B de cada residuo. El interior tiene B bajo (~2–15 Å²), los lazos de la superficie más alto, y el extremo C-terminal llega a 65 Å². Las cadenas laterales (rojo) casi siempre tienen más B que la cadena principal (azul). Derecha: la misma proteína en 3D; cuanto más gruesa y roja, más B.</p>

**Cómo se interpreta el factor B en una pregunta de examen:**

1. **Compara con la media** de la proteína: un grupo «normal» tiene un B parecido a la media.
2. **Extremos N- y C-terminales, lazos y cadenas laterales expuestas** tienen B más alto: es lo esperable.
3. Un **ligando o un metal con B mucho mayor que la proteína** que lo rodea suele estar **poco ocupado** (no está en todas las celdillas) o **mal sujeto**. Si su B es **parecido** al de los residuos que lo coordinan, está **bien unido**.
4. El B también depende de la **temperatura** de medida y de la **resolución**: no se comparan B absolutos entre estructuras distintas sin cuidado.

## 7.2 La ocupación

El **factor de población u ocupación** dice en **qué fracción de las celdillas** está ese átomo: 1,0 si está siempre; 0,5 si en la mitad (por ejemplo, una cadena lateral con **dos conformaciones**, A y B, o un ligando que solo se une en parte). Ocupación y B están **acoplados**: un ligando a media ocupación refinado con ocupación 1 sale con **B muy alto**. Para comprobarlo se mira el **F<sub>o</sub> − F<sub>c</sub>**.

[[IMG img/emm06/c6_ocup.jpg 52% fija]]
<p class="cap">Una cadena lateral con dos conformaciones en el cristal real de la FABP4 (PDB 7FWS): en la mitad de las celdillas el Glu129 apunta hacia un lado (A, azul) y en la otra mitad hacia el otro (B, naranja). En el fichero PDB aparece dos veces, con ocupación 0,50 cada una.</p>

## 7.3 Los residuos que «no se ven»

Si una parte de la proteína es **muy flexible** (un extremo, un lazo largo, una etiqueta de His), en cada celdilla está en una posición distinta y su densidad se **promedia hasta desaparecer**. **No hay densidad, y esos residuos no se modelan**: faltan en el fichero PDB (aparecen como *missing residues* en la cabecera) y en las figuras.

[[IMG img/emm06/c6_invis.jpg 100% fija]]
<p class="cap">Por qué faltan residuos. Izquierda: la cola C-terminal de la lisozima T4 (roja) está en una posición distinta en cada celdilla, así que al promediar millones de celdillas su densidad se diluye. Derecha: el modelo final no la incluye.</p>

Qué hay que decir: **no es que no existan**, es que están **desordenados** (dinámicos o con muchas conformaciones). Es información sobre la **dinámica**: se puede confirmar con **RMN** (NOE heteronuclear bajo, Tema 8), **dinámica molecular** (RMSF alto) o **SAXS**.

<div class="examen" markdown="1">
📌 **Ha salido en examen**: por qué hay residuos (de la tabla) que no se ven en la imagen; respuesta: **dinámica**. Factores B de la proteína (32 Å²), el metal (31 Å²) y el ligando (56 Å²) con un Zn²⁺. Factores B de los péptidos de colágeno. Resueltos en los EX-2, EX-6 y EX-7.
</div>

# 8.Validación: geometría y Ramachandran <span class="ex">· ha caído en examen</span>

Un modelo puede ajustarse a los datos y aun así tener una **química imposible**. La validación comprueba:

1. Que **R ha convergido**.
2. La **geometría**: longitudes de enlace (σ < 0,02 Å), ángulos (σ < 4°), **ángulos diedros** (ω del enlace peptídico ≈ 180°, φ y ψ, y los χ de las cadenas laterales), **quiralidad** (Cα, y Cβ de Thr e Ile) y **planaridad** de los anillos.
3. La **resolución y la precisión** de la estructura.
4. Las **vibraciones y el desorden** (factores B).

**El diagrama de Ramachandran.** Cada residuo tiene dos giros libres en la cadena principal: **φ** (alrededor del enlace N–Cα) y **ψ** (alrededor de Cα–C). Por choques entre átomos, solo unas combinaciones son posibles: las de la **hélice α**, la **lámina β** y, menos, la **α levógira**. En un buen modelo, **> 98 %** de los residuos caen en las zonas **favorecidas** y casi ninguno en las **prohibidas** (*outliers*) (criterio de MolProbity).

[[IMG img/emm06/c6_ramach.jpg 100% fija]]
<p class="cap">diagrama de Ramachandran calculado con 746 residuos de seis estructuras de alta resolución (2LZM, 3PTB, 1CRN, 7FWS, 1UBQ, 1LZ1). Azul oscuro: zona favorecida (80 % de los residuos); azul claro: permitida (98 %). La Gly, sin cadena lateral, ocupa zonas prohibidas para el resto. Derecha: qué son φ y ψ en un tripéptido real.</p>

**El fichero PDB.** Cada línea ATOM tiene: número y nombre del átomo, residuo, cadena, número de residuo, **coordenadas x, y, z (Å)**, **ocupación** y **factor B**. Si el B es anisótropo, se añaden líneas ANISOU.

# 9.Difracción de fibras (ADN y amiloides) <span class="ex">· ha caído en examen</span>

Ha caído en examen: hay que saber por qué el patrón de un ADN no sale en **puntos discretos**, sino en **bandas**.

Una **fibra** es un conjunto de moléculas largas **alineadas a lo largo de un eje**, pero **giradas al azar** alrededor de él. Es un orden intermedio entre el cristal (todo orientado) y la disolución (nada orientado):

| Muestra | Orden | Patrón |
|---|---|---|
| **Cristal** | Las moléculas orientadas en las 3 direcciones | **Puntos** discretos |
| **Fibra** | Orientadas solo a lo largo del eje; giradas al azar | **Líneas** horizontales (*layer lines*) y **arcos** |
| **Disolución** (SAXS, Tema 4) | Ninguno | **Anillos** concéntricos |

[[IMG img/emm06/f6_fibra.jpg 100% fija]]
<p class="cap">A: cristal. B: fibra de ADN-B (modelo de fosfatos en hélice de 34 Å de paso, 10 pares por vuelta, más las bases apiladas cada 3,4 Å). C: fibra amiloide cross-β (hebras cada 4,75 Å, láminas cada 10 Å). D: la misma molécula en disolución.</p>

[[IMG img/emm06/c6_fibra3d.jpg 84% fija]]
<p class="cap">izquierda, fibra de ADN (dodecámero 1BNA apilado en 9 fibras paralelas); derecha, la espina amiloide del segmento IATLYV de la adhesina Als5 (PDB 6RHB, el paper del P3), repetida con la simetría del cristal.</p>

**Cómo se lee el patrón del ADN** (la famosa «Foto 51» de **Rosalind Franklin**):

- La **X** central dice que es una **hélice**.
- La separación entre las **líneas horizontales** es **1/P**: el **paso de hélice**, **P = 34 Å** (una vuelta).
- La mancha **arriba y abajo** (meridiano), a **3,4 Å**, son las **bases apiladas**: **10 pares por vuelta** (34/3,4).
- El ángulo de la X da el **radio** de la hélice (~10 Å, donde están los fosfatos).
- La **cuarta línea**, que falta o es débil, indica que las **dos hebras están desplazadas** entre sí: hay un **surco mayor y otro menor**.

**El patrón cross-β de los amiloides**: un arco **en el meridiano a 4,7 Å** (distancia entre hebras β apiladas a lo largo de la fibra) y otro **en el ecuador a ~10 Å** (distancia entre láminas). Es la «firma» de que una fibra es amiloide.

**Recuerda: en todos los casos, distancia real = 1 / distancia en el patrón** (más lejos del centro = distancia más pequeña).

# 10.Temperatura, sincrotrones y XFEL <span class="nx">· no ha caído</span>

<div class="leer" markdown="1">
**Datos a 100 K o a temperatura ambiente** <span class="nx">· solo leer</span><br>Casi todos los cristales se miden **congelados a 100 K** (nitrógeno líquido) para **frenar el daño por radiación**. Pero el frío **congela** también conformaciones y cambia la red de aguas. Con la **cristalografía en serie de femtosegundos (SFX)** en un **XFEL** (como SACLA, en Japón), cada microcristal recibe **un solo pulso** de femtosegundos y se mide **antes de destruirse** («difracción antes de la destrucción»). Así se trabaja a **temperatura ambiente (293 K)** y se pueden hacer experimentos **resueltos en el tiempo**. Por ejemplo, la estructura del PAS-GAF a 77 K y a 293 K muestra cambios en la Cys24.

**Simetría.** Los cristales tienen ejes de rotación de orden **2, 3, 4 y 6** (nunca 5) y traslaciones. Según los ejes y ángulos de la celdilla hay **7 sistemas cristalinos**: cúbico, hexagonal, tetragonal, romboédrico, ortorrómbico, monoclínico y triclínico. Las proteínas, al ser **quirales**, no pueden tener planos de reflexión ni centros de inversión.
</div>

# 11.Resumen: cómo leer una figura de rayos X en el examen <span class="bx">· base para el examen</span>

## 11.1 La receta

1. **Fundamento en 4 frases**: cristal → rayos X → Bragg da un patrón de puntos (intensidades) → con las fases, la transformada de Fourier da el mapa de densidad electrónica → se construye y refina el modelo.
2. **Si te dan la tabla**: comenta la **resolución**, la **completitud**, **I/σ** y **R<sub>merge</sub>** (datos) y luego **R<sub>work</sub>/R<sub>free</sub>**, la geometría y el **Ramachandran** (modelo). Mira **siempre** la última capa (entre paréntesis).
3. **Si te dan un mapa**: di qué mapa es (2F<sub>o</sub>−F<sub>c</sub> a 1σ, F<sub>o</sub>−F<sub>c</sub> a ±3σ u *omit*). Di si la densidad **cubre bien** el ligando o la cadena lateral y si hay **densidad continua** (enlace covalente) o verde o roja (errores).
4. **Si te dan factores B**: compáralos con la media y busca los extremos, los lazos, la ocupación y la flexibilidad.
5. **Si faltan residuos**: están **desordenados**, no ausentes.

## 11.2 Rayos X frente a las otras técnicas estructurales

| | Rayos X | Crio-EM (T5) | RMN (T7) | SAXS (T4) |
|---|---|---|---|---|
| **Muestra** | **Cristal** | Hielo vítreo | Disolución (¹⁵N, ¹³C) | Disolución |
| **Tamaño** | Sin límite, si cristaliza | Mejor grande (> 100 kDa) | Pequeña (< 30–40 kDa) | Cualquiera |
| **Resolución** | Hasta < 1 Å | 2–4 Å | Atómica (conjunto de modelos) | 10–20 Å (forma) |
| **Dinámica** | Solo a través de B y ocupación | Clases 3D | Sí, directa | Flexibilidad global |
| **Lo malo** | Hay que cristalizar; partes flexibles invisibles | Proteínas pequeñas, difíciles | Tamaño | Baja resolución |

# 12.Ejercicios de examen resueltos

Son las preguntas de examen que se contestan con este tema, resueltas.

##### EX-1 · Convocatoria anterior

<div class="enun" markdown="1">
**6.** Explique la **ley de Bragg** y la diferencia entre **difracción** y **refracción**. Ponga un ejemplo cotidiano de cada fenómeno. **(0,5 puntos)**
</div>

> **Respuesta de 10.** La **difracción** es la desviación de una onda al encontrarse con objetos o rendijas de un tamaño parecido a su longitud de onda; cuando hay muchos objetos **ordenados**, las ondas dispersadas **interfieren**: se suman en unas direcciones y se anulan en otras. En un cristal, los rayos X (λ ≈ 1 Å) se dispersan en los electrones de átomos que forman **familias de planos paralelos** separados una distancia d. Las ondas reflejadas en planos sucesivos solo están en fase si la diferencia de camino, **2·d·sen θ**, es un número entero de longitudes de onda: **n·λ = 2·d·sen θ** (**ley de Bragg**, con θ el ángulo de incidencia). Solo en esos ángulos hay un haz difractado, y por eso el patrón es de **puntos discretos**, cada uno de una familia de planos (hkl). Su posición da las distancias d (y la celdilla) y su intensidad depende de los electrones de esos planos. La **refracción** es otra cosa: es el **cambio de dirección** de la luz al **pasar de un medio a otro** con distinto índice de refracción (n). Depende de la velocidad de la luz en cada medio (ley de Snell), no de interferencias ni de un orden periódico. El **prisma** separa colores por **refracción** (n depende de λ: dispersión); un **CD** da colores por **difracción**, porque sus pistas forman una red de ~1,6 µm.


##### EX-2 · Convocatoria anterior

<div class="enun" markdown="1">
**7.** Se ha resuelto por difracción de rayos X la estructura del dominio PAS-GAF de un fitocromo bacteriano a 100 K (PDB 5K5B). La tabla resume la toma de datos y el refinamiento (entre paréntesis, la capa de mayor resolución).

| Parámetro | Valor |
|---|---|
| Temperatura | 100 K |
| Resolución (Å) | 46,97–1,35 (1,38–1,35) |
| R<sub>merge</sub> (%) | 3,60 (56,0) |
| I/σI | 18,37 (2,31) |
| CC<sub>1/2</sub> | 99,9 (76,5) |
| Completitud (%) | 98,07 (95,69) |
| Redundancia | 4,36 (4,23) |
| R<sub>work</sub>/R<sub>free</sub> | 0,141/0,171 (0,260/0,288) |
| B medio (Å²) | 25,47 |
| Desviación de enlaces (Å) / ángulos (°) | 0,010 / 1,506 |

**a)** Comente los parámetros R de la tabla y la calidad de la estructura. **(0,75 puntos)**

**b)** Los primeros residuos N-terminales de la proteína cristalizada no aparecen en el modelo. ¿Por qué? **(0,25 puntos)**

**c)** Escriba un pie para una figura de esta estructura. **(0,25 puntos)**
</div>

> **Respuesta de 10 (los R).** La tabla tiene dos bloques. **Toma de datos**: la resolución llega a **1,35 Å** (muy alta), con completitud del **98 %** y redundancia **4,4**. **R<sub>merge</sub>** mide cuánto difieren entre sí las medidas repetidas de una misma reflexión (equivalentes por simetría o medidas varias veces): **3,6 %** de media es excelente (< 5–10 %). En la última capa sube al 56 % porque las reflexiones de alta resolución son débiles, lo que se acepta si I/σ (2,3) y CC<sub>1/2</sub> (76,5 %) siguen siendo buenos.

<div></div>

> **Refinamiento**: **R<sub>work</sub>** compara las amplitudes observadas con las calculadas con el modelo, usando el 90–95 % de las reflexiones con que se ha refinado. **R<sub>free</sub>** es lo mismo con el 5–10 % que se apartaron y **nunca** se usaron para refinar: es una validación independiente que detecta el **sobreajuste**. Aquí R<sub>work</sub>/R<sub>free</sub> = **0,141/0,171**: ambos muy por debajo de 0,20 y con una diferencia de 0,03, normal. El modelo explica bien los datos y no está sobreajustado. Las desviaciones de la geometría ideal (0,010 Å y 1,5°) son correctas. En todos los R, **cuanto más pequeño, mejor**.

> **Respuesta de 10 (residuos que no se ven).** Los residuos que aparecen en la secuencia (o en la tabla) pero no en la estructura son zonas **desordenadas**: un extremo o un lazo muy **flexible** adopta una posición distinta en cada celdilla del cristal. Al promediar ~10¹² moléculas su densidad electrónica se diluye y **no hay densidad** donde construirlos, así que no se modelan. No faltan en la proteína: es una señal de **dinámica**, que se puede confirmar con RMN (NOE heteronuclear), con dinámica molecular (RMSF) o con SAXS. Los residuos que sí se ven pero tienen **factor B alto** son los que están en el límite: se mueven, pero aún se distinguen.

> **Respuesta de 10 (pie de foto, ejemplo).** «**Figura 1.** Estructura cristalográfica del dominio PAS-GAF a 1,35 Å de resolución (PDB 5K5B; R<sub>work</sub>/R<sub>free</sub> = 0,141/0,171). (A) Representación en cintas coloreada por estructura secundaria; no se observa densidad para los primeros residuos N-terminales, que no se han modelado. (B) Detalle del sitio de unión del cromóforo con el mapa 2F<sub>o</sub>−F<sub>c</sub> contorneado a 1σ (malla azul).» Un buen pie de figura dice **qué es**, la **resolución**, el **código PDB**, **qué representa cada color**, **a qué σ está el mapa** y **qué falta**.


##### EX-3 · Convocatoria anterior

<div class="enun" markdown="1">
**8.** La figura muestra el patrón de difracción de rayos X de una **fibra de ADN-B** hidratada (el eje de la fibra es vertical). ¿Por qué no se observan puntos discretos, como en el patrón de un cristal de proteína? ¿Qué información estructural da este patrón? **(0,75 puntos)**

[[IMG img/emm06/ex6_fibra_adn.jpg 45%]]
</div>

[[IMG img/emm06/f6_fibra.jpg 92% fija]]
<p class="cap fuera">Patrones de comparación: cristal (A), fibra de ADN (B), fibra amiloide (C) y disolución (D).</p>

> **Respuesta de 10.** Es un patrón de **difracción de fibra**. Las moléculas de ADN están **alineadas a lo largo del eje de la fibra**, pero **giradas al azar** alrededor de él y sin formar una red tridimensional ordenada. Al no haber celdilla que se repita en las tres direcciones, la condición de Bragg no selecciona puntos aislados: la difracción de todas las orientaciones alrededor del eje se **promedia** y los puntos se convierten en **líneas horizontales** (*layer lines*). En un **cristal**, en cambio, las moléculas están orientadas y repetidas en 3D, y se ven **puntos discretos**. El patrón da información de la **hélice**. La **X** indica estructura **helicoidal**. La separación entre las líneas es la inversa del **paso de hélice** (34 Å). La reflexión fuerte en el meridiano a **3,4 Å** es la distancia entre **bases apiladas**, de donde salen **10 pares de bases por vuelta**. Que falte la cuarta línea indica que las dos hebras están desfasadas: **surco mayor y menor**. Las distancias son **inversas** a la posición en el patrón: lo más alejado del centro corresponde a lo más pequeño.


##### EX-4 · Enero 2025

<div class="enun" markdown="1">
**2.3** Los autores obtienen entonces la estructura del complejo CDK2/ciclina A unido a NU6300 mediante difracción de rayos X, y muestran la figura a la derecha. Comente la imagen indicando qué es lo que se muestra y qué puede usted deducir de la misma. **(1 punto)**
</div>

[[IMG img/emm02/ex_cdk2_estructura.jpg 80%]]
<p class="cap">Vista estereoscópica del NU6300 (amarillo) en el sitio del ATP de la CDK2, con su mapa de densidad electrónica.</p>

<div class="examen" markdown="1">
📌 **Ha salido en examen**: Enero 2025, pregunta 2.3 (1 punto). El resto de la pregunta (SPR, MS, STD) está en los Temas 2 y 10.
</div>

> **Respuesta de 10.** La figura muestra el **sitio de unión de ATP** de la CDK2 con el **NU6300** (amarillo) y los residuos que lo rodean (verde): **E81** y **L83** de la **bisagra** (*hinge*), **F80** (residuo *gatekeeper*), F82, H84 y **K89**. La malla es el **mapa de densidad electrónica** (2F<sub>o</sub>−F<sub>c</sub>, o un mapa *omit* del ligando) calculado a partir de la difracción del cristal: indica dónde hay electrones, es decir, átomos. Los dos paneles son una **vista estereoscópica** de lo mismo. Se deduce que: (1) el inhibidor ocupa el **bolsillo del ATP** y forma **puentes de hidrógeno con la bisagra**, así que es un inhibidor **competitivo con el ATP**; (2) la densidad es **continua** entre el grupo **vinil-sulfona** y la cadena lateral de la **Lys89**, señal de un **enlace covalente** entre ambos; (3) la densidad está **bien definida** alrededor del ligando, así que su posición es fiable y su **ocupación es alta**. Es la confirmación estructural del **aducto** que veía la espectrometría de masas. Para estar seguros habría que ver un **mapa omit** (calculado sin el ligando en el modelo), que descarta que la densidad la «ponga» el propio modelo.

##### EX-5 · Diciembre 2019

<div class="enun" markdown="1">
Un doctorando pretende hacer cálculos de dinámica molecular de diversos mutantes de una metaloproteína de 16 kDa de masa molecular, en los que la función del cofactor está afectada por la unión remota de un ión divalente, a unos 30 Å del centro catalítico. En la base de datos de Brookhaven, se encuentra con dos ficheros de coordenadas obtenidas mediante difracción de rayos X. La primera corresponde a la proteína silvestre, determinada con datos a 2,5 Å de resolución, y un factor R de 0.27. La segunda, a un mutante (C45S) con datos a 1.5 Å de resolución, con un R de 0.22.

**1.** Antes de comenzar a modelar los mutantes que quiere estudiar, decide hacer un modelo de la estructura del silvestre a partir del C45S. Tras obtener dicho modelo, lanza dos cálculos de dinámica. El primero utilizando la estructura cristalográfica del silvestre y, el segundo, utilizando el modelo del silvestre basado en la estructura del mutante C45S. En el análisis de las trayectorias se encuentra que la primera se estabiliza a los 24 ns, alcanzando un valor de RMSD de 8 Å con respecto a la estructura inicial. Durante las trayectorias, el radio de giro de la proteína aumenta en 3 Å. En el segundo cálculo, la trayectoria se estabiliza tras 3 ns, con un RMSD de 2,1 Å. El radio de giro no cambia. Explique los resultados, y decida qué estructura utilizaría en el apartado 2. **(1 punto)**
</div>

**De qué tema es cada parte:** la calidad de las dos estructuras (resolución y R) es de este tema; el RMSD y el radio de giro de la trayectoria son del **Tema 8** (dinámica): te pongo lo justo.

**Lo justo del Tema 8.** El **RMSD** mide cuánto se ha alejado la estructura de la inicial a lo largo de la simulación: si se estabiliza pronto en 1–3 Å, la estructura es estable. El **radio de giro (R<sub>g</sub>)** mide lo compacta que es la proteína: si aumenta, se está **abriendo o desplegando**.

> **Respuesta de 10.** De las dos estructuras cristalográficas, la del **mutante C45S es mucho mejor**: tiene **1,5 Å** de resolución (frente a 2,5 Å) y **R = 0,22** (frente a 0,27). Un R de 0,27 a 2,5 Å indica un modelo **mal refinado** o con errores (lo esperable a esa resolución sería R ≈ 0,20–0,25), y a 2,5 Å la posición de las cadenas laterales es menos precisa. La dinámica lo confirma. Partiendo del **silvestre cristalográfico**, el RMSD tarda 24 ns en estabilizarse y llega a **8 Å**, y el **R<sub>g</sub> aumenta 3 Å**: la proteína **se despliega o se abre parcialmente** durante la simulación. Eso indica que la estructura de partida tenía **errores** (contactos o cadenas laterales mal colocadas, quizás el sitio del metal mal definido) y no es estable en el campo de fuerzas. Con el **modelo del silvestre construido sobre el C45S**, el RMSD se estabiliza en **3 ns a 2,1 Å** y el R<sub>g</sub> **no cambia**: la proteína se mantiene **plegada y compacta**, el comportamiento esperado de una proteína estable. Para el apartado 2 usaría el **modelo basado en el C45S**. Habría que comprobar que la mutación C45S (una Cys por una Ser, cambio pequeño) está lejos de la zona de estudio o no altera el plegamiento, y que el modelo conserva el ion y el cofactor.

##### EX-6 · Convocatoria anterior

<div class="enun" markdown="1">
**10.** Se ha resuelto por difracción de rayos X la estructura de una **metaloproteína de Zn²⁺** con un inhibidor unido en su sitio activo, a **2,0 Å** de resolución, con **R = 0,202** y **R<sub>free</sub> = 0,241**. Los factores B medios son: proteína, **32 Å²**; Zn²⁺, **31 Å²**; inhibidor, **56 Å²**; moléculas de agua, **38 Å²**. En el diagrama de Ramachandran, el 97,8 % de los residuos está en zonas favorecidas, el 2,0 % en zonas permitidas y un residuo (Asn88) fuera de ellas. En el sitio activo, el OH de la Tyr157 está a 2,7 Å de un oxígeno del inhibidor.

**a)** Comente los parámetros de calidad de la estructura. **(0,5 puntos)**

**b)** Los autores proponen que el inhibidor está unido en todas las moléculas del cristal. ¿Es coherente con los factores B? ¿Cómo lo comprobaría? **(0,5 puntos)**

**c)** ¿Qué interacción forma la Tyr157 con el inhibidor? **(0,25 puntos)**
</div>

> **Respuesta de 10.** Es una estructura de **difracción de rayos X**. **R = 0,202** indica que el modelo explica bien los datos: está en el valor típico de una estructura bien refinada (< 0,20–0,25). El **R<sub>free</sub> = 0,241** es unas centésimas mayor (0,04), lo normal: el modelo **no está sobreajustado**. A 2,0 Å, un R ≈ 0,20 es lo esperado. El **factor B** mide el desorden (vibración o diferencias entre celdillas) de cada átomo. El **Zn²⁺ (31 Å²)** tiene un B igual que la media de la **proteína (32 Å²)**: está **bien ordenado y totalmente ocupado**, sujeto firmemente por sus ligandos de coordinación (Cys, His…), como se espera de un cofactor estructural. El **inhibidor (56 Å²)** tiene un B casi el **doble** que la proteína: o se mueve mucho en el sitio de unión o **no está en todas las celdillas (ocupación parcial)**, lo que **no apoya** la hipótesis de los autores. Para comprobar la hipótesis miraría el **mapa F<sub>o</sub>−F<sub>c</sub>** (o un mapa *omit*) del ligando, para ver si tiene densidad clara, y refinaría su **ocupación**. La **Tyr157** está a **2,7 Å** de un O del inhibidor: es la distancia típica de un **puente de hidrógeno** (2,6–3,2 Å) entre su OH y el inhibidor, que ayuda a fijarlo. El **diagrama de Ramachandran** valida la geometría: aquí el 97,8 % está en zonas favorecidas y solo un residuo (Asn88) queda fuera, una geometría buena. Ese residuo hay que mirarlo en el mapa: si su densidad es clara, puede ser un residuo tenso de verdad (a menudo funcional); si no, es un error del modelo.


##### EX-7 · Convocatoria anterior

<div class="enun" markdown="1">
El colágeno es el componente estructural más importante de la matriz extracelular. Su triple hélice está formada por tres cadenas con largas repeticiones (G-X-Y). Un equipo ha caracterizado distintos péptidos colagenomiméticos.

Después analizan las estructuras de dos de estos péptidos depositadas en la base de datos PDB y obtienen los resultados de la figura. Explique brevemente cómo se obtuvieron las estructuras y qué indican los gráficos. **(1 punto)**
</div>

[[IMG img/emm01/ex_col_b.jpg 65%]]

[[IMG img/emm06/c6_colageno.jpg 92% fija]]
<p class="cap fuera">Para ver lo que significa: triple hélice real de un péptido de colágeno (PDB 1K6F, (PPG)₁₀, 1,3 Å) coloreada por el factor B de cada Cα. Los extremos son rojos y gruesos (B alto) y el centro azul (B bajo).</p>

> **Respuesta de 10.** Las estructuras se obtuvieron por **difracción de rayos X**: se **cristalizaron** los péptidos, se irradiaron los cristales con rayos X y, del patrón de difracción (intensidades más fases), se calculó un **mapa de densidad electrónica** sobre el que se construyó y **refinó** el modelo atómico depositado en el PDB. Los gráficos representan el **factor B** (factor térmico) de cada residuo, que mide su **movilidad o desorden** en el cristal: B bajo = rígido y bien definido; B alto = flexible. En los dos péptidos el B es **bajo en el centro** de la triple hélice y **sube en los extremos N- y C-terminales**, que están menos sujetos (efecto «deshilachado» de los extremos). Comparando ambos, el **(PPG)₁₀** tiene el **B más alto** en toda la cadena (≈ 22–25 Å² en el centro y ≈ 60 Å² en los extremos, frente a ≈ 15 y ≈ 40 Å² del (GPO)₁₀): es más flexible. su triple hélice está **peor empaquetada** en los extremos, lo que sería coherente con una **menor estabilidad térmica** (la Tm del apartado a: ≈ 34 °C frente a ≈ 55 °C). Como las dos estructuras tienen la misma resolución (1,3 Å), la comparación es válida. Hay que recordar que el B también depende de la resolución y de los contactos del cristal, así que la comparación es más fiable entre estructuras de resolución parecida.


# 13.Ejercicios propuestos: papers reales, formato de examen

Cada ejercicio copia la **forma** de las preguntas de examen, con un paper distinto y sus figuras originales (licencia CC BY). Algunos apartados piden **encontrar errores en el paper**.

##### P1 · La butanol deshidrogenasa YqdH con NADH: tabla, mapa y factores B

<div class="enun" markdown="1">
Un grupo de investigadores estudia la butanol deshidrogenasa **YqdH** de la bacteria *Fusobacterium nucleatum*, una enzima con un dominio de unión de nucleótido (**NTB**) y un dominio catalítico (**CAT**) con un sitio metálico (Co²⁺). Resuelven por difracción de rayos X la enzima sin ligando (**NAT**) y la enzima tras empapar el cristal **1 minuto en NADH 10 mM y Co²⁺ 2 mM** (**ADP**, por lo que encontraron). Las estadísticas están en la tabla y las estructuras en la figura.

**1.1** Comente los parámetros de la tabla e indique si las dos estructuras son de buena calidad. **(1 punto)**

**1.2** El cristal se empapó en NADH, pero el modelo se llama «ADP». Usando el panel B, explique qué mapas se muestran, qué se ve del NADH y por qué. **(1 punto)**

**1.3** Interprete los paneles C y D. ¿Qué relación tienen con el apartado anterior? **(0,75 puntos)**

**1.4** Encuentre al menos **dos erratas o incoherencias** entre la tabla y el texto del paper, que dice: «*The final models yielded R<sub>work</sub>/R<sub>free</sub> values of 0.1849/0.2327 for native FnYqdH and 0.2008/0.2490 for NADH-soaked FnYqdH*». **(0,5 puntos)**
</div>

[[IMG img/emm06/pr6_yqdh_t1.jpg 70%]]
<p class="cap src">Original: Bai et al. (2025) PLoS One, tabla 1 (CC BY).</p>

[[IMG img/emm06/pr6_yqdh_f1.jpg 82%]]
<p class="cap src">Original: Bai et al. (2025) PLoS One, fig. 1 (CC BY). B: 2F<sub>o</sub>−F<sub>c</sub> (azul, 1σ) y F<sub>o</sub>−F<sub>c</sub> (verde +3σ, rojo −3σ). C: representación *putty* por factor B. D: factor B normalizado por residuo.</p>

*Paper:* Bai X., Nam K. H., Xu Y. et al. (2025) «Structural flexibility of the nicotinamide group of NADH in butanol dehydrogenase YqdH from *Fusobacterium nucleatum*». *PLoS One* 20: e0338369. DOI 10.1371/journal.pone.0338369.

##### P2 · «Lo que pone en el bote no es lo que hay en el cristal»: ligandos equivocados en FABP4

<div class="enun" markdown="1">
Un grupo de una empresa farmacéutica ha resuelto **216 estructuras** de la proteína de unión a ácidos grasos **FABP4** con distintos ligandos, todas a muy alta resolución (~1 Å), empapando los cristales con hasta 60 mM de compuesto en 30 % de DMSO. Al revisarlas encuentran que en **33 casos (15 %)** el ligando del cristal **no es el que se había añadido**. La figura muestra uno de ellos (PDB 7FWS).

**2.1** Explique qué es la malla naranja, qué es un mapa *omit* y por qué se usa para colocar un ligando. **(0,75 puntos)**

**2.2** Explique, con la figura, por qué los autores concluyen que el ligando esperado (izquierda) **no** es el que hay en el cristal. ¿Qué indicaría la resolución de 1,10 Å sobre la fiabilidad de la conclusión? **(1 punto)**

**2.3** Proponga dos experimentos que no sean de rayos X para confirmar la identidad real del ligando. **(0,5 puntos)**

**2.4** Un estudiante dice: «si el ligando no es el esperado, los autores deberían haber modelado el ligando esperado y bajar su ocupación a 0,5». ¿Es correcto? Razónelo con R<sub>free</sub> y el mapa F<sub>o</sub>−F<sub>c</sub>. **(0,5 puntos)**
</div>

[[IMG img/emm06/pr6_fabp_f20.jpg 74%]]
<p class="cap">Original: Ehler et al. (2025) Acta Cryst. D, fig. 20 (CC BY). Arriba: compuesto esperado (izquierda), mapa F<sub>o</sub>−F<sub>c</sub> *omit* a 4 r.m.s.d. con el modelo final (centro; en gris, el compuesto esperado superpuesto) y aducto real (derecha). Abajo: reacción propuesta.</p>

*Paper:* Ehler A., Bartelmus C., Benz J., Plitzko I., Rudolph M. G. (2025) «A high-resolution data set of fatty acid-binding protein structures. III. Unexpectedly high occurrence of wrong ligands». *Acta Cryst. D* 81: 451–476. DOI 10.1107/S2059798325006096.

##### P3 · Espinas amiloides de la adhesina Als5 de *Candida*: cristales y fibras

<div class="enun" markdown="1">
La adhesina **Als5** de la levadura *Candida albicans* forma agregados amiloides en la superficie celular. Para buscar qué segmentos forman el núcleo amiloide, los autores cristalizan péptidos cortos de la proteína (156NTVTFN161, 196IATLYV201 y 369TSYVGV374) y resuelven sus estructuras por rayos X (a 1,1–1,4 Å, con λ = 0,8729 Å en el ESRF). El segmento más largo, 322SNGIVIVATTRTV334, no cristaliza, así que hacen **difracción de fibra** de sus agregados.

**3.1** ¿Por qué el segmento 322–334 da anillos y arcos (panel inferior derecho) y no puntos? ¿Qué significan las distancias de **4,6 Å** y **~9 Å**? **(1 punto)**

**3.2** Describa la estructura de los tres segmentos cristalizados. ¿Por qué se llama «cremallera estérica» (*steric zipper*)? **(0,75 puntos)**

**3.3** La celdilla del cristal de IATLYV es a = 9,49 Å, b = 17,87 Å, c = 22,42 Å. ¿Por qué el eje a mide casi exactamente 2 × 4,75 Å? **(0,5 puntos)**

**3.4** En la discusión, los autores escriben «*156NTVFN160 and 196IATLYV201 formed cross-β spines in vitro*». Compárelo con la figura y señale el error. **(0,25 puntos)**
</div>

[[IMG img/emm06/pr6_als5_f2.jpg 80%]]
<p class="cap">Original: Golan et al. (2022) Front. Mol. Biosci., fig. 2 (CC BY). Estructuras cristalinas de tres segmentos (vistos a lo largo del eje de la fibra y girados 90°) y difracción de fibra del segmento 322–334.</p>

*Paper:* Golan N., Schwartz-Perov S., Landau M., Lipke P. N. (2022) «Structure and Conservation of Amyloid Spines From the *Candida albicans* Als5 Adhesin». *Front. Mol. Biosci.* 9: 926959. DOI 10.3389/fmolb.2022.926959.

##### P4 · La frataxina bacteriana CyaY a 100 K y a temperatura ambiente

<div class="enun" markdown="1">
**CyaY** es la frataxina de *E. coli* (en humanos, su defecto causa la ataxia de Friedreich). Los autores resuelven cuatro estructuras: dos a **temperatura ambiente** (RT XRD, en un difractómetro de laboratorio, y RT SSX, por cristalografía en serie con microcristales en un sincrotrón) y dos **congeladas a 100 K** (Cryo XRD y Cryo MX). Esta es su tabla 1 (resumida):

| | RT XRD | Cryo XRD | Cryo MX | RT SSX |
|---|---|---|---|---|
| Temperatura (K) | 298 | 100 | 100 | 293 |
| a, b, c (Å) | 45,17, 45,17, 101,13 | 44,46, 44,46, 98,43 | 44,48, 44,48, 98,16 | 45,20, 45,20, 101,10 |
| Resolución (Å) | 2,00 | 1,50 | 1,06 | 1,7 |
| CC<sub>1/2</sub> | 0,877 (0,221) | 0,998 (0,582) | 0,999 (0,351) | **0,336 (0,06)** |
| I/σI | 5,88 (1,32) | 14,11 (1,74) | 13,51 (0,44) | 1,99 (1,05) |
| Completitud (%) | 93,7 (77,8) | 99,89 (99,51) | 98,56 (81,91) | 98,87 (98,37) |
| R<sub>work</sub>/R<sub>free</sub> | 0,251/0,271 | 0,200/0,223 | 0,19/0,23 | 0,257/0,308 |
| Átomos de ligando/ion/agua | 43 | 159 | 122 | 43 |
| B proteína / B ligando-agua (Å²) | 25,01 / 20,66 | 14,53 / 28,44 | 13,41 / 25,08 | 24,95 / 20,66 |
| Desviación de ángulos (°) | 0,45 | 1,48 | 2,231 | 2,1810 |
| Ramachandran favorecidos (%) | 99,04 | 99,04 | 99,04 | 97,12 |

**4.1** ¿Por qué la celdilla es más grande a temperatura ambiente y por qué hay menos aguas modeladas? Use la figura de las aguas. **(0,75 puntos)**

**4.2** ¿Por qué el B de la proteína es casi el doble a temperatura ambiente? **(0,5 puntos)**

**4.3** Ordene las cuatro estructuras de mejor a peor calidad, razonándolo con la tabla. **(0,75 puntos)**

**4.4** Señale **tres valores sospechosos** de la tabla que un revisor debería pedir que se explicaran. **(0,75 puntos)**
</div>

[[IMG img/emm06/pr6_cyay_f2.jpg 52%]]
<p class="cap src">Original: Shafiei et al. (2025) ChemBioChem, fig. 2 (CC BY). Aguas definidas (esferas) en Cryo MX (A), RT XRD (B), Cryo XRD (C) y RT SSX (D).</p>

*Paper:* Shafiei A., Baldir N., Na J., Kim J. H., DeMirci H. et al. (2025) «Comparative Structural Analysis of *Escherichia coli* CyaY at Room and Cryogenic Temperatures Using Macromolecular and Serial Crystallography». *ChemBioChem* 26: e202500442. DOI 10.1002/cbic.202500442.

##### P5 · ¿Sobreajuste o modelo correcto? Curvas de refinamiento (figura simulada)

<div class="enun" markdown="1">
Dos estudiantes refinan el mismo conjunto de datos a 2,0 Å. La estudiante A sigue el protocolo normal. El estudiante B, a partir del ciclo 8, añade 300 moléculas de agua sin comprobar el mapa y refina un factor B anisótropo por átomo.

[[IMG img/emm06/f6_rfree.jpg 82% fija]]

**5.1** Explique qué son R<sub>work</sub> y R<sub>free</sub> y cómo se calcula cada uno. **(0,75 puntos)**

**5.2** El estudiante B dice que su modelo es mejor porque su R<sub>work</sub> final es 0,11. ¿Tiene razón? **(0,75 puntos)**

**5.3** ¿Qué mapas miraría para decidir qué aguas sobran? ¿Qué factor B esperaría para un agua bien colocada? **(0,5 puntos)**
</div>

# 14.Soluciones de los ejercicios propuestos

###### P1 · YqdH con NADH

**1.1. Respuesta de 10:** Son dos estructuras de **rayos X** a resolución media: **2,50 Å** (NAT) y **2,70 Å** (ADP), con el mismo grupo espacial (**I222**) y celdillas casi iguales (cristales **isomorfos**: el empapado no ha cambiado el empaquetamiento). Los datos son buenos: **completitud** del 99,9–100 %, **multiplicidad** 6,6 y 12,4, **I/σ** de 11 de media (2,1 y 1,6 en la última capa, donde se suele cortar) y **CC<sub>1/2</sub>** de 0,96 y 0,95. El refinamiento es correcto: **R<sub>work</sub>/R<sub>free</sub> = 0,185/0,237 y 0,201/0,249**, dentro de lo esperable a 2,5–2,7 Å (R ≈ 0,20, R<sub>free</sub> 0,04–0,05 mayor). La geometría es buena (enlaces 0,008–0,009 Å, ángulos 0,9–1,1°) y el **Ramachandran** también: 97–96 % favorecidos, 0,26 % y 0 % prohibidos. Los **factores B** de la estructura ADP son **más altos** (proteína 57 frente a 38 Å²): el cristal empapado está algo más desordenado, lo que encaja con su peor resolución. El metal (87 y 104 Å²) y el ADP (81 Å²) tienen B mucho **mayor que la proteína**: o se mueven mucho o tienen **ocupación parcial**.

**1.2. Respuesta de 10:** El panel B muestra el **2F<sub>o</sub>−F<sub>c</sub> a 1σ** (malla azul), que indica dónde hay electrones y sirve para construir el modelo, y el **F<sub>o</sub>−F<sub>c</sub> a ±3σ** (verde y rojo), que marca lo que el modelo no explica (verde) o lo que sobra (rojo). Del NADH solo hay densidad clara para la **adenina, la ribosa y el difosfato**, es decir, la **mitad ADP**. Según el paper, al construir el NADH entero apareció **densidad negativa (roja) en la zona de la nicotinamida** y en el mapa *omit* no se veía. Por eso se modeló solo como ADP. La nicotinamida **sí está** en la molécula (se empapó NADH), pero está **desordenada**: adopta muchas posiciones distintas en el cristal y su densidad se promedia hasta desaparecer. La mitad ADP está bien sujeta al dominio NTB y la nicotinamida interacciona débilmente.

**1.3. Respuesta de 10:** El panel C pinta la proteína por **factor B** (*putty*: más grueso y rojo = más móvil) y el D da el B normalizado por residuo. El **dominio NTB** (residuos 1–~190) tiene B mucho más alto que el **CAT**, sobre todo en la **hélice α2**, el **lazo β3–α3** y el **lazo β6–β7** (picos amarillos del panel D). En la estructura con ADP (azul) esos picos **bajan** respecto a la nativa (rojo): la unión del ADP **ordena** parte del dominio NTB. Encaja con el 1.2: la zona donde iría la nicotinamida queda en la región más flexible del NTB, sin un bolsillo rígido que la sujete. Por eso no se ve.

**1.4. Respuesta de 10:** (1) El **R<sub>free</sub> de la nativa**: el texto dice **0,2327** y la tabla **0,2373**. (2) En la tabla, la última capa de resolución de la nativa está escrita **«(2.54.2.50)»** en lugar de «2,54–2,50». (3) La resolución de refinamiento del ADP es **35,49–2,72 Å**, mientras que los datos llegan a **2,70 Å** (no es un error grave, pero no coincide). (4) La definición de R<sub>work</sub> del pie de tabla, «Σ||Fobs| Σ |Fcalc||», ha **perdido el signo menos**: es Σ||F<sub>obs</sub>| − |F<sub>calc</sub>|| / Σ|F<sub>obs</sub>|. Bastan dos de ellos.

###### P2 · Ligandos equivocados en FABP4

**2.1. Respuesta de 10:** La malla naranja es un **mapa de diferencia F<sub>o</sub>−F<sub>c</sub> de tipo *omit*** contorneado a **4 r.m.s.d.** (4σ). Un mapa *omit* se calcula **quitando el ligando del modelo**, de modo que la densidad que aparece en su sitio **solo puede venir de los datos** (F<sub>o</sub>) y no del modelo que hemos puesto (si el ligando estuviera en el modelo, F<sub>c</sub> «sesgaría» el mapa hacia lo que esperamos ver). Es la forma honesta de demostrar que un ligando está y de ver **qué forma tiene** realmente.

**2.2. Respuesta de 10:** La densidad *omit* es **más grande** que el compuesto esperado (ácido 2-(1-benzotiofeno-3-carbonil)benzoico, en gris). Si se coloca el compuesto esperado, queda un trozo de densidad **sin explicar** y, además, el compuesto **chocaría** (rayas rojas) con la Ala76. La densidad se explica con un **segundo anillo de tiofeno** unido al primero: un **aducto** formado por reacción de dos moléculas (panel b). Además, el cristal ha seleccionado **un solo diastereómero** (2S,3R). A **1,10 Å** se distinguen casi los átomos uno a uno (hay incluso hueco en los anillos) y el **azufre**, con 16 electrones, da una densidad mucho más fuerte que C, N u O: la forma del mapa es **inequívoca** y la conclusión muy fiable. A 3 Å no se podría haber dicho.

**2.3. Respuesta de 10:** (1) **Espectrometría de masas** (Tema 2) de la solución del compuesto (LC-MS): se vería una masa que corresponde al **dímero o aducto** además de la del compuesto. También de un cristal disuelto, para ver qué se ha unido. (2) **RMN** (¹H y ¹³C) del compuesto, para identificar su estructura real y su pureza. Opcionalmente, una **valoración de la unión** (ITC o STD, Tema 10) con el compuesto puro frente al aducto, para ver cuál se une de verdad.

**2.4. Respuesta de 10:** **No.** Si el ligando del cristal no es el esperado, poner el esperado (aunque sea a ocupación 0,5) deja **densidad verde (+) sin explicar** donde está el anillo extra, y **densidad roja (−)** donde el modelo pone átomos que no están. El modelo no explica los datos y **R<sub>free</sub>**, que se calcula con reflexiones no usadas en el refinado, sería **peor** que con el aducto correcto. Bajar la ocupación solo es correcto cuando el **mismo** ligando está en parte de las celdillas, no para «tapar» un ligando equivocado. Lo correcto es lo que hacen los autores: modelar lo que dice la densidad y comprobarlo por otra vía.

###### P3 · Espinas amiloides de Als5

**3.1. Respuesta de 10:** Porque el segmento 322–334 forma **fibras**, no un cristal tridimensional. Las fibrillas están más o menos **alineadas** a lo largo de un eje, pero **giradas al azar** alrededor de él y sin una red 3D ordenada, así que no hay celdilla que dé puntos de Bragg. La difracción de todas las orientaciones se promedia en **arcos** (y en anillos, si la alineación es mala). Es el **patrón cross-β** típico de los amiloides. El arco de **4,6 Å**, en el **meridiano** (dirección del eje de la fibra), es la **distancia entre hebras β** consecutivas apiladas a lo largo de la fibra (unidas por puentes de H). El de **~9 Å**, en el **ecuador** (perpendicular), es la **distancia entre láminas β** enfrentadas, que depende del tamaño de las cadenas laterales que quedan entre ellas. Que las hebras sean **perpendiculares al eje** de la fibra es lo que define el cross-β.

**3.2. Respuesta de 10:** Los tres segmentos forman **láminas β** en las que cada péptido es una hebra extendida, apilada sobre la siguiente a ~4,8 Å a lo largo del eje de la fibra (vista girada 90°). Dos láminas se enfrentan **cara con cara** y sus cadenas laterales **se intercalan** como los dientes de una **cremallera**, sin agua entre ellas (interfase «seca»): por eso se llama **cremallera estérica**. Hay diferencias: NTVTFN y TSYVGV muestran láminas enfrentadas compactas, e IATLYV hebras más extendidas; en TSYVGV las hebras están **dobladas** (según los autores, una estructura de tipo **LARKS**, más débil y reversible, como en los amiloides funcionales). Las esferas son **aguas ordenadas**, que quedan **fuera** de la interfase seca.

**3.3. Respuesta de 10:** Porque el eje a del cristal es la **dirección de apilamiento de las hebras** (el eje de la fibra). En el grupo P2₁2₁2₁, el **eje helicoidal 2₁** a lo largo de a relaciona una hebra con la siguiente, girada 180° y desplazada **a/2**. Así, dentro de una celdilla caben **dos hebras** separadas **4,75 Å**: a = 2 × 4,75 ≈ 9,5 Å. Es la misma distancia que da el arco meridiano de 4,6–4,8 Å en la difracción de fibra: cristal y fibra cuentan lo mismo.

**3.4. Respuesta de 10:** En la figura (y en el resto del paper) el segmento es **156NTVTFN161**, de **seis** residuos. En esa frase falta una **T** («NTVFN») y el último número (160) no coincide. Es una **errata** de la discusión.

###### P4 · CyaY a 100 K y a temperatura ambiente

**4.1. Respuesta de 10:** Al **congelar** a 100 K el cristal **se contrae**: el agua y la proteína se empaquetan más y la celdilla encoge (~1 Å en a y b y ~3 Å en c: de 101 a 98 Å). A temperatura ambiente la red está **dilatada**. Hay **menos aguas** a temperatura ambiente (43 átomos frente a 122–159) porque, con más agitación térmica, muchas moléculas de agua **se mueven** y su densidad se emborrona hasta no poder modelarse: solo quedan las muy unidas. En la figura, las dos estructuras a temperatura ambiente (B y D) comparten la **misma red de aguas**, más reducida, y las congeladas (A y C) tienen más aguas y en posiciones algo distintas. Además, el frío puede «congelar» aguas y conformaciones que a 25 °C no estarían fijas.

**4.2. Respuesta de 10:** El factor B incluye el **movimiento térmico**: a 298 K los átomos vibran mucho más que a 100 K, y además hay **más conformaciones** accesibles (desorden dinámico). Por eso el B de la proteína pasa de ~13–15 a **~25 Å²**. También influye la resolución (2,0 y 1,7 Å frente a 1,5 y 1,06 Å): los datos peores dan B mayores.

**4.3. Respuesta de 10:** De mejor a peor: **Cryo MX** (1,06 Å, CC<sub>1/2</sub> 0,999, R/R<sub>free</sub> 0,19/0,23), después **Cryo XRD** (1,50 Å, CC<sub>1/2</sub> 0,998, I/σ 14, R 0,200/0,223), después **RT XRD** (2,00 Å, CC<sub>1/2</sub> 0,88, I/σ 5,9, completitud 93,7 %, R 0,251/0,271) y la peor **RT SSX**. Aunque dice 1,7 Å, su **CC<sub>1/2</sub> global es 0,336** y su **I/σ medio 1,99**: valores propios de la **capa de más alta resolución**, no de todo el conjunto. Además tiene el R<sub>free</sub> más alto (**0,308**) y la mayor diferencia R<sub>free</sub> − R<sub>work</sub> (0,05). Sus datos no justifican 1,7 Å: probablemente la resolución real es peor.

**4.4. Respuesta de 10:** Cualquiera de estos: (1) **CC<sub>1/2</sub> = 0,336 e I/σ = 1,99** de media en RT SSX, imposibles para un conjunto que se dice a 1,7 Å (en la última capa, CC<sub>1/2</sub> = 0,06). (2) **B de ligando/agua (20,66 Å²) y número de átomos (43) idénticos** en RT XRD y RT SSX, que son experimentos distintos: parece un valor **copiado**. (3) Ramachandran **exactamente 99,04 %** en tres estructuras distintas. (4) Desviaciones de **ángulos de 2,23–2,18°** en Cryo MX y RT SSX, demasiado altas para datos a 1,06 Å (lo normal es ~1–1,5°), frente a 0,45° en RT XRD, demasiado baja (geometría muy restringida). (5) En las estructuras a temperatura ambiente, el **B de las aguas es menor que el de la proteína** (20,7 frente a 25), cuando lo normal es que las aguas tengan B mayor.

###### P5 · Curvas de refinamiento

**5.1. Respuesta de 10:** Ambos miden la concordancia entre las amplitudes **observadas** (|F<sub>obs</sub>|, de las intensidades medidas) y las **calculadas** con el modelo (|F<sub>calc</sub>|): **R = Σ||F<sub>obs</sub>| − |F<sub>calc</sub>|| / Σ|F<sub>obs</sub>|**. **R<sub>work</sub>** se calcula con el 90–95 % de las reflexiones que se usan para **refinar** el modelo. **R<sub>free</sub>** se calcula con el **5–10 % apartado al azar al principio**, que **nunca** se usa en el refinamiento. Por eso es una **validación cruzada**: mide si el modelo predice datos que no ha «visto».

**5.2. Respuesta de 10:** **No.** Su R<sub>work</sub> baja a 0,11 (muy por debajo de lo esperable a 2,0 Å, ~0,18–0,20), pero su **R<sub>free</sub> sube** de 0,27 a 0,28 a partir del ciclo 8 y la diferencia R<sub>free</sub> − R<sub>work</sub> llega a **0,17**. Es **sobreajuste**: al añadir 300 aguas sin densidad y 6 parámetros de B anisótropo por átomo (algo que solo se justifica a resolución atómica, < 1,2–1,5 Å), el modelo tiene tantos parámetros que **se ajusta al ruido** de las reflexiones de trabajo, pero predice peor las libres. El modelo de A, con R/R<sub>free</sub> ≈ 0,19/0,22, es el correcto.

**5.3. Respuesta de 10:** Miraría el **2F<sub>o</sub>−F<sub>c</sub> a 1σ** (cada agua debe estar dentro de una esfera de densidad) y el **F<sub>o</sub>−F<sub>c</sub> a ±3σ**: un agua sin densidad saldrá con **densidad roja** encima. También comprobaría que cada agua está a **2,6–3,2 Å** de un donador o aceptor de puentes de H. Un agua bien colocada tiene un **B parecido o algo mayor que el de los átomos de proteína vecinos** (por ejemplo, 20–40 Å² en una estructura con B medio de 25). Las de **B muy alto** (> 60–80 Å²) o que se van a ocupaciones bajas son candidatas a eliminarse.
