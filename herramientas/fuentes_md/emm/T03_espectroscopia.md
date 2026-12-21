<div class="cab" markdown="1">
<div class="t1">Tema 3 : Técnicas espectroscópicas</div>
<div class="t2">2º CURSO / PRIMER CUATRIMESTRE</div>
<div class="n">JAVIER FALERO ÁLVAREZ</div>
<div class="g">GRADO EN BIOQUÍMICA · ESTRUCTURA DE MACROMOLÉCULAS</div>
<hr>
</div>

# 0.Lo que vale este tema y lo mínimo que tienes que saber

<div class="idea" markdown="1">
**Importancia: ⭐⭐⭐ (muy alta).** Es de los temas que más caen, porque la **fluorescencia** y el **dicroísmo circular (CD)** salen en casi todas las preguntas de estabilidad o de interacción:

- **Enero 2026, pregunta 1 (apartados 1.2 y 1.3, 2,5 puntos):** CD y fluorescencia de Trp con surfactantes.
- **Enero 2026, apartado 2.5:** ¿se podría estudiar una interacción por **fluorimetría**?
- **Protimosina α:** **FRET de molécula única** y **CD a 222 nm**.
- **Ejercicios de VIOQUE_3:** fluorescencia y CD dan **Tm distintas** (ej. 7), CD del **colágeno** (ej. 14) y CD con **cucurbiturilos** (ej. 9).
- Y como dato dentro de otras preguntas: la fluorescencia frente a la temperatura de **Diciembre 2019** (está en el Tema 2).

**Lo mínimo (si vas justo de tiempo, estudia solo esto):**

1. **Lambert-Beer:** A = ε·c·l. A 280 nm absorben **Trp y Tyr**: así se mide la concentración.
2. **Fluorescencia del Trp:** se excita a 280–295 nm y emite a **330–350 nm**. **Enterrado → λmax ≈ 330 nm; expuesto al agua → ≈ 350 nm** (se va al rojo). La intensidad sube o baja según los grupos de alrededor (**apagamiento**). Informa de la **estructura terciaria** y de la **unión** de algo cerca del Trp.
3. **FRET:** un fluoróforo **donador** cede su energía a un **aceptor** sin emitir luz, solo si están **a menos de 10 nm**, sus espectros **se solapan** y están **bien orientados**. Es una **regla para medir distancias**. En molécula única (**smFRET**) cada pico del histograma es una **población**.
4. **CD:** diferencia de absorción de la luz polarizada circular izquierda y derecha. En el **UV lejano** da la **estructura secundaria**: **hélice α = mínimos a 208 y 222 nm** (y máximo a 190); **lámina β = mínimo a 217 nm**; **desordenado = mínimo a 200 nm**. Siguiendo **222 nm** frente a la temperatura o al desnaturalizante sale la **Tm**.
5. **Si la fluorescencia (terciaria) y el CD (secundaria) dan Tm distintas, hay un intermediario:** el plegamiento no es de dos estados.
6. **IR:** la **banda amida I** (1600–1700 cm⁻¹, sobre todo el C=O) también da la estructura secundaria: **hélice ≈ 1650–1658**, **lámina ≈ 1620–1640**.

**Lo que puedes saltarte:** la física de la regla de selección, los radicales de His, el FTIR-2D y la **absorción de rayos X (XANES/EXAFS)**. ⚠️ Las diapositivas de XAS, FTIR-2D, birrefringencia y la tabla de análisis del CD están **ocultas** en la presentación del curso (no se proyectan), y nunca han caído. Te dejo un resumen corto al final por si acaso.
</div>

- «(T3 diap. 15)» quiere decir diapositiva 15 del Tema 3 del profesor.
- ⚠️ marca lo que **no viene en las diapositivas**, los errores de las diapositivas o de los compañeros, y lo que conviene comprobar.
- Al final están **las preguntas de examen que se contestan con este tema**, copiadas tal cual y resueltas, y después los **ejercicios propuestos** con sus soluciones.

# 1.La luz y la materia: qué mide un espectro

## 1.1 La idea de todo el tema

La luz es energía que viene en paquetes, los **fotones**, y cada fotón lleva una energía que depende de su longitud de onda: **E = h·c / λ** (T3 diap. 5). Cuanto **más corta es la λ, más energía**. Una molécula solo puede «comerse» un fotón si su energía coincide **exactamente** con un salto entre dos de sus niveles de energía. Es como una máquina de vending que solo acepta la moneda justa: si el fotón trae de más o de menos, pasa de largo. Esto es la **condición de Bohr: ΔE = h·ν** (T3 diap. 6).

Según la zona del espectro, la luz hace cosas distintas en la proteína, y por eso cada técnica del tema usa una zona:

[[IMG img/emm03/f_espectro.jpg 100%]]
<p class="cap">Cada zona del espectro electromagnético provoca un tipo de transición. En este tema usamos el UV-Vis (electrones de valencia: absorción, fluorescencia y CD), el IR (vibraciones) y, de pasada, los rayos X (XAS).</p>

- Con **luz UV o visible** (190–700 nm) se promueven **electrones de valencia** de un orbital a otro más energético: son las **transiciones electrónicas**. De aquí salen la **absorción UV-Vis**, la **fluorescencia** y el **dicroísmo circular**.
- Con **luz infrarroja** (más larga, menos energía) no da para mover electrones, solo para hacer **vibrar los enlaces**: son las **transiciones vibracionales** (**IR**).
- Con **rayos X** (muchísima energía) se arrancan electrones de **capas internas** del átomo (**XAS**, al final del tema).

## 1.2 Niveles electrónicos y vibracionales

Cada estado electrónico (el fundamental **S₀** y el excitado **S₁**) tiene dentro una escalera de **niveles de vibración** más finos (T3 diap. 5, el diagrama de **Perrin-Jablonski**). Un fotón UV sube la molécula de S₀ a S₁ (y a alguno de sus escalones vibracionales); un fotón IR solo la sube un escalón dentro de S₀.

[[IMG img/emm03/f_niveles.jpg 92%]]
<p class="cap">Niveles electrónicos (gruesos) con sus subniveles de vibración (finos). La luz UV-Vis provoca saltos electrónicos y el IR, saltos vibracionales.</p>

La **regla de selección** (T3 diap. 6, **Δl = ±1**) dice que no todos los saltos están igual de «permitidos»: un salto permitido absorbe mucho (coeficiente de extinción **ε** grande) y uno «prohibido» absorbe muy poco (ε pequeño). Por eso cada grupo químico absorbe **a sus λ** y **con su intensidad**, y eso es lo que nos deja reconocerlos en un espectro. No hace falta que sepas más de la física de esta regla.

[[IMG img/emm03/d05.jpg 62%]]
<p class="cap">Diapositiva del profesor (T3 diap. 5): energía de la luz según λ y transiciones entre niveles de energía.</p>

# 2.Absorción: la ley de Lambert-Beer

## 2.1 La ley

Cuando la luz atraviesa una cubeta con una disolución, una parte la absorben las moléculas y sale menos luz de la que entró. Cuantas **más moléculas** hay (concentración **c**) y **más camino** recorre la luz (longitud de la cubeta **l**, normalmente 1 cm), más luz se pierde. La caída es **exponencial**: I/I₀ = e^(−µ·c·l) (T3 diap. 7). Para trabajar con números cómodos se define la **transmitancia** T = I/I₀ (la fracción de luz que pasa) y la **absorbancia A = log(I₀/I)**, y queda la **ley de Lambert-Beer**:

**A = ε · c · l**

[[IMG img/emm03/f_lambert.jpg 95%]]
<p class="cap">Izquierda: entra I₀, las moléculas absorben y sale I. Derecha: la absorbancia es proporcional a la concentración, así que con A y ε se calcula c.</p>

El **coeficiente de extinción ε** dice **cuánto absorbe** una sustancia a cada λ. Según la diapositiva (T3 diap. 7):

- es una propiedad **intrínseca** de cada sustancia, pero **en un ambiente concreto**: si cambia el entorno (pH, polaridad, plegamiento), cambia ε;
- **depende del tipo de transición** (permitida o prohibida);
- es **anisótropo**: la molécula absorbe más si la luz le llega con una orientación que con otra;
- en disolución, con las moléculas girando al azar y luz sin polarizar, ese efecto **se promedia** y ε se comporta como **isótropo**. (Cuando la luz sí está polarizada y la molécula es quiral, aparece el **dicroísmo circular**: apartado 5.)

**Para qué la usarás:** para saber **la concentración exacta** de tu proteína, que hace falta en casi todas las técnicas cuantitativas (ITC, CD, fluorescencia…). Se mide la **A₂₈₀** y se divide por ε₂₈₀·l.

⚠️ **No viene en las diapositivas, pero es lo que se hace en el laboratorio:** el ε₂₈₀ de una proteína se calcula sumando lo que aporta cada cromóforo: **ε₂₈₀ ≈ 5500·(nº de Trp) + 1490·(nº de Tyr) + 125·(nº de cistinas)** en M⁻¹ cm⁻¹ (método de Pace). Lo usarás en el ejercicio propuesto P1.

<div class="warn" markdown="1">
**Ojo con dos trampas (enlazan con el Tema 2):**

- Lambert-Beer solo vale si **toda la luz que falta se ha absorbido**. Si hay **agregados**, la luz se **dispersa** y «parece» absorbancia: por eso una A₃₂₀–₃₄₀ distinta de cero es señal de agregados y la concentración saldría **sobrestimada**.
- A **absorbancias muy altas** (A > 1,5–2) la relación deja de ser lineal: diluye la muestra.
</div>

# 3.Los cromóforos de las proteínas

Un **cromóforo** es el trozo de la molécula que absorbe la luz. En una proteína hay tres tipos (T3 diap. 10–11):

## 3.1 El enlace peptídico (UV lejano, < 240 nm)

El grupo amida del enlace peptídico tiene dos transiciones:

- **n → π\* a 220 nm**, débil (**ε ≈ 0,1 mM⁻¹ cm⁻¹**: es «casi prohibida»). Un electrón del par libre del oxígeno pasa al orbital π* del C=O.
- **π → π\* a 190 nm**, muy intensa (**ε ≈ 7 mM⁻¹ cm⁻¹**). Los electrones π del enlace peptídico están **deslocalizados** entre el O, el C y el N (por eso el enlace es plano, Tema 1).

Como hay un enlace peptídico **por residuo**, todas las proteínas absorben muchísimo por debajo de 230 nm. Y lo más importante: como los enlaces peptídicos están **ordenados** de forma distinta en una hélice, en una lámina o en un ovillo, estas mismas transiciones son las que «ven» el **dicroísmo circular** (apartado 5). (Para la Pro, la π→π* está hacia 200 nm, T3 diap. 24.)

[[IMG img/emm03/r3_pept.jpg 75%]]

<p class="cap">El cromóforo del UV lejano en 3D: un tramo de esqueleto real (proteína G, PDB 1PGA). Cada enlace peptídico (el C=O y el N–H del centro, por ejemplo) absorbe a 190–220 nm, y hay uno por residuo.</p>

## 3.2 Los aminoácidos aromáticos (UV cercano, 250–300 nm)

Los anillos aromáticos de **Trp, Tyr y Phe** tienen electrones π deslocalizados que absorben en el **UV cercano** (T3 diap. 11):

| Residuo | λmax (nm) | ε (mM⁻¹ cm⁻¹) | Lo que tienes que retener |
|---|---|---|---|
| **Trp** | **280** | **5,6** | el que más absorbe: domina la A₂₈₀ |
| **Tyr** | 274 | 1,4 | cuatro veces menos que el Trp |
| **Phe** | 257 | 0,2 | casi no se ve |

[[IMG img/emm03/f_cromoforos.jpg 100%]]
<p class="cap">Izquierda: el espectro de una proteína (escala logarítmica) está dominado por el enlace peptídico por debajo de 240 nm y por los aromáticos hacia 280 nm. Derecha: ε del Trp, la Tyr y la Phe. Por eso medir a 280 nm es, en la práctica, contar Trp y Tyr.</p>

[[IMG img/emm03/r3_aromat.jpg 70%]]

<p class="cap">Lisozima de clara de huevo (PDB 2LZT) con sus aromáticos en barras: 6 Trp (morado), 3 Tyr (verde) y 3 Phe (naranja). Con la tabla: ε₂₈₀ ≈ 6 × 5500 + 3 × 1490 ≈ 37 500 M⁻¹ cm⁻¹ (más algo de sus 4 disulfuros); los Trp mandan.</p>

Esto explica por qué **una proteína sin Trp ni Tyr casi no absorbe a 280 nm** y hay que medirla de otra forma (a 205–214 nm, donde absorbe el enlace peptídico, o por un método colorimétrico). Además, los **puentes disulfuro** absorben débilmente hacia **250–270 nm** (transición n → σ*, T3 diap. 24).

[[IMG img/emm03/d11.jpg 60%]]
<p class="cap">Diapositiva del profesor (T3 diap. 11): espectros de absorción del Trp (azul), la Tyr (verde) y la Phe (naranja), con su λmax y su ε.</p>

## 3.3 Grupos prostéticos y ligandos

Los **grupos prostéticos** absorben «según su naturaleza» (T3 diap. 10). ⚠️ Ejemplos que no vienen en la diapositiva: el **hemo** tiene una banda muy intensa hacia **410 nm** (banda de Soret; por eso la sangre es roja), las **flavinas** hacia **450 nm** (amarillas) y el **retinal** de la rodopsina hacia 500 nm. Muchos ligandos (fármacos, flavonoides) también absorben y se ven sumados al espectro de la proteína, como la **eupatorina** unida a la albúmina (BSA) del ejemplo de la diapositiva.

[[IMG img/emm03/d10.jpg 60%]]
<p class="cap">Diapositiva del profesor (T3 diap. 10): transiciones del enlace peptídico y espectro de la albúmina (BSA) sola y con el flavonoide eupatorina, que añade su propia banda.</p>

La **histidina** no es un cromóforo en las proteínas, salvo cuando forma **radicales** por transferencia de electrones en algunos péptidos (T3 diap. 12); y el cromóforo de la **GFP** contiene un anillo de **imidazolio** parecido al de la His⁺. No hace falta que te lo aprendas.

[[IMG img/emm03/t3_gfp.jpg 60%]]
<p class="cap">GFP (PDB 1EMA): un barril β de 11 hebras con el cromóforo (esferas) protegido en el centro. El cromóforo se forma solo, por ciclación de tres residuos de la propia cadena (Ser-Tyr-Gly).</p>

# 4.Fluorescencia

## 4.1 Qué pasa después de absorber: el diagrama de Jablonski

Cuando una molécula absorbe un fotón, se queda en un estado excitado con energía de sobra y tiene que deshacerse de ella. El **diagrama de Perrin-Jablonski** (T3 diap. 14) muestra los caminos:

[[IMG img/emm03/f_jablonski.jpg 95%]]
<p class="cap">① La absorción sube la molécula a S₁. ② En picosegundos baja al escalón más bajo de S₁ perdiendo algo de energía como calor. ③ Desde ahí vuelve a S₀ emitiendo luz (fluorescencia), o sin emitir (calor, apagamiento), o pasa al triplete T₁ (fosforescencia, mucho más lenta).</p>

1. **Absorción** (10⁻¹⁵ s): sube de S₀ a un nivel vibracional alto de S₁ (o de S₂).
2. **Relajación vibracional y conversión interna** (10⁻¹² s): baja **sin emitir luz** al escalón más bajo de S₁. La energía que pierde se va como **calor** al disolvente.
3. Desde el fondo de S₁ vuelve a S₀ por uno de estos caminos:
    - **fluorescencia** (≈ 10⁻⁹ s, nanosegundos): **emite un fotón**;
    - **caminos no radiativos**: la energía se pierde como calor o **se transfiere a otro grupo** cercano (**apagamiento**, ***quenching***, y **FRET**, apartado 4.6);
    - **cruce entre sistemas** al triplete **T₁**, desde el que puede emitir **fosforescencia** (mucho más lenta, ms–s).

**Dos consecuencias importantes:**

- Como antes de emitir se ha perdido algo de energía en el paso ②, **la luz emitida tiene menos energía (λ más larga) que la absorbida**. Esa diferencia es el **desplazamiento de Stokes** (T3 diap. 15). Es lo que permite separar la luz que emite la muestra de la que le metes.
- Solo una fracción de las moléculas excitadas vuelve emitiendo luz. Esa fracción es el **rendimiento cuántico (Φ<sub>F</sub>)**: fotones emitidos / fotones absorbidos. Y depende de **lo rápidos que sean los caminos que compiten** con la fluorescencia, es decir, del **entorno**.

[[IMG img/emm03/f_stokes.jpg 65%]]
<p class="cap">Espectros de absorción (excitación) y de emisión del Trp. La emisión está desplazada hacia el rojo: es el desplazamiento de Stokes.</p>

## 4.2 La fluorescencia intrínseca de las proteínas

Los tres aromáticos fluorescen en el UV (T3 diap. 16):

| Aminoácido | λmax de emisión (nm) | Φ<sub>F</sub> | Brillo (ε·Φ<sub>F</sub>) | Abundancia en proteínas |
|---|---|---|---|---|
| **Trp** | **348** | **0,20** | **1,10** | 1,4 % |
| Tyr | 303 | 0,14 | 0,20 | 3,2 % |
| Phe | 282 | 0,04 | 0,08 | 3,9 % |

El **brillo** de un fluoróforo es lo que absorbe (ε) por la fracción que reemite (Φ<sub>F</sub>). El Trp brilla **unas 5 veces más que la Tyr** y 14 veces más que la Phe, así que **la fluorescencia de una proteína es, en la práctica, la de sus Trp**. Además, en las proteínas la Tyr suele estar apagada y, si hay Trp cerca, le cede su energía. ⚠️ Truco de laboratorio que no viene en la diapositiva: excitando a **295 nm** (en vez de a 280) solo se excita el Trp, porque la Tyr ya no absorbe ahí.

Que haya **pocos Trp** (1,4 %) es una ventaja: una proteína tiene 1, 2 o pocos más, así que cada uno es un **chivato** de **su zona concreta** de la proteína.

[[IMG img/emm03/d16.jpg 60%]]
<p class="cap">Diapositiva del profesor (T3 diap. 16): el rendimiento cuántico depende del entorno; tabla de λmax, Φ<sub>F</sub>, brillo y abundancia de los aromáticos.</p>

## 4.3 Por qué la fluorescencia del Trp «siente» el plegamiento

La diapositiva lo resume en tres frases (T3 diap. 16): **el rendimiento cuántico depende del entorno del residuo**, por **transferencia de energía al entorno** y por **transferencia por resonancia con otros grupos**; y por eso **es sensible al estado de plegamiento**. Hay dos cosas que cambian:

1. **La posición del máximo (λmax).** En el estado excitado el Trp es **más polar** que en el fundamental. Si está rodeado de **agua**, las moléculas de agua se reorientan a su alrededor y **lo estabilizan**: baja la energía del estado excitado y la luz emitida sale con **menos energía**, más hacia el rojo. Si está **enterrado** en el núcleo hidrofóbico, nadie lo estabiliza y emite más hacia el azul. Resultado: **Trp enterrado → λmax ≈ 330 nm; Trp expuesto al agua → λmax ≈ 350 nm**. ⚠️ Los valores concretos (330 y 350) no vienen en la diapositiva, que solo da los 348 nm del Trp libre en agua; son los de la bibliografía.
2. **La intensidad.** Depende de qué grupos tenga **cerca** el Trp. Algunos le **roban la energía** sin emitir (**apagadores**, *quenchers*): otros grupos de la proteína (disulfuros, His protonada, el propio enlace peptídico), un **hemo** o un ligando que absorba donde emite el Trp. Por eso, al desplegarse, la intensidad puede **bajar** (el Trp queda expuesto al agua, que también apaga) o **subir** (el Trp se aleja de un apagador). **No hay una regla fija**: lo seguro es que **cambia**.

[[IMG img/emm03/f_trp_entorno.jpg 100%]]
<p class="cap">Izquierda: en la proteína plegada el Trp está enterrado; al desplegarse queda rodeado de agua. Derecha: el espectro se desplaza hacia el rojo (de ≈ 330 a ≈ 350 nm) y la intensidad cambia (aquí baja, pero puede subir).</p>

**El ejemplo clásico de que la intensidad puede subir: el citocromo c.** Su único Trp (W59) está pegado al **hemo**, que absorbe justo donde emite el Trp y le roba la energía por FRET: en la proteína plegada la fluorescencia está **casi apagada**. Al desplegarse, el Trp se aleja del hemo y la fluorescencia **aumenta muchísimo**. (Es el ejemplo que sale en las respuestas de tus compañeros del ejercicio 7 de VIOQUE_3.)

[[IMG img/emm03/t3_cytc.jpg 60%]]
<p class="cap">Citocromo c de caballo (PDB 1HRC): el Trp59 (naranja) está pegado al hemo (gris), que le apaga la fluorescencia. Al desplegarse se separan y la fluorescencia sube.</p>

**El pH también cambia la fluorescencia** del Trp libre (T3 diap. 15): a pH 2, 7 y 12 cambian la intensidad de absorción y de emisión, porque se protonan o desprotonan los grupos cercanos al anillo. Es otro ejemplo de que **las propiedades de un fluoróforo dependen del ambiente**.

[[IMG img/emm03/d15.jpg 60%]]
<p class="cap">Diapositiva del profesor (T3 diap. 15): espectros de absorción (a–c) y de emisión (e–g) del Trp a pH 2, 7 y 12, con el desplazamiento de Stokes.</p>

## 4.4 Para qué se usa en el examen

**1) Seguir el desplegamiento.** Se mide el espectro de emisión a distintas concentraciones de **urea** o **cloruro de guanidinio**, o a distintas **temperaturas**, y se representa el **λmax** o la **intensidad** frente a la condición. Sale una **sigmoide**: arriba y abajo las dos mesetas (plegada y desplegada) y en medio la transición. El **punto medio** es la **Cm** (concentración de desnaturalizante) o la **Tm** (temperatura). Con el modelo de dos estados se pasa a fracción plegada y a **ΔG** (Tema 9). Fíjate en que la fluorescencia informa de la **estructura terciaria** (el entorno del Trp), no de la secundaria.

[[IMG img/emm03/f_desnat.jpg 100%]]
<p class="cap">Desplegamiento seguido por fluorescencia: el λmax pasa de ≈ 332 a ≈ 352 nm (izquierda), y eso se convierte en fracción plegada (derecha). El punto medio es la Cm o la Tm.</p>

**2) Seguir una unión.** Si un ligando se une **cerca de un Trp**, su fluorescencia cambia (sube, baja o se desplaza). Se valora añadiendo ligando y se representa la intensidad frente a la concentración: sale una **curva de unión** de la que se obtiene la **K<sub>D</sub>**. Es lo que pasaba con los surfactantes y la transferrina (Enero 2026, EX-1).

<div class="warn" markdown="1">
**Controles que siempre te pueden preguntar** (⚠️ no vienen en las diapositivas, pero son los que se esperan en «¿qué controles haría?»):

- **Medir el ligando solo**: puede fluorescer él mismo o dispersar luz (micelas, nanodiscos, agregados).
- **Efecto de filtro interno**: si el ligando absorbe a la λ de excitación o de emisión, «se come» luz y la intensidad baja **sin que haya unión**. Se corrige con las absorbancias o con un control con Trp libre (N-acetil-triptófanamida, NATA).
- **Concentración de proteína** baja (A < 0,1) para que la señal sea proporcional a la concentración.
- **Dilución**: corregir la señal por el volumen añadido.
</div>

## 4.5 Sondas extrínsecas y BiFC

**Sondas extrínsecas.** Si tu proteína **no tiene un Trp en el sitio que te interesa** (o no tiene ninguno), puedes **pegarle un fluoróforo** artificial de forma covalente (T3 diap. 17). El ejemplo de la diapositiva es la **fluoresceína-maleimida**: la **maleimida** reacciona con el **–SH de una Cys**, así que con un mutante con una sola Cys pones la sonda **exactamente donde quieres**. La fluoresceína absorbe hacia 490 nm y emite hacia 520 nm, lejos de la proteína, y brilla mucho más que el Trp. Según la diapositiva sirven para:

- determinar la **topografía de estructuras secundarias**,
- analizar **mecanismos enzimáticos**,
- estudiar **procesos dinámicos**,
- seguir el **plegamiento** y los cambios conformacionales,
- analizar **interacciones cuaternarias**.

[[IMG img/emm03/f_maleimida.jpg 92%]]

<p class="cap">Dibujo propio: la maleimida reacciona con el –SH de la única Cys y la sonda queda pegada justo ahí.</p>

⚠️ Otras sondas que conviene conocer aunque no estén en la diapositiva: el **ANS**, que casi no fluoresce en agua y brilla al unirse a **parches hidrofóbicos expuestos** (sirve para detectar **glóbulos fundidos** e intermediarios), y la **tioflavina T (ThT)**, que brilla al unirse a **fibras amiloides** (la usa el paper de Coombs de tu carpeta).

[[IMG img/emm03/d17.jpg 55%]]
<p class="cap">Diapositiva del profesor (T3 diap. 17): espectros de excitación y emisión de la fluoresceína-maleimida y usos de las sondas extrínsecas.</p>

**BiFC (complementación bimolecular de la fluorescencia).** Se parte una **proteína fluorescente** (por ejemplo, la YFP) en **dos mitades** que, por separado, no brillan. Cada mitad se fusiona por ingeniería genética a una de las dos proteínas que quieres saber si interaccionan. Si **se unen**, acercan las dos mitades, la proteína fluorescente **se reconstruye** y **brilla** (T3 diap. 18). Se usa sobre todo **en células**: en el ejemplo de la diapositiva, el citocromo c y SET/TAF-Iβ (trabajo del grupo del profesor en Sevilla) se ven juntos en el núcleo.

[[IMG img/emm03/f_bifc.jpg 92%]]
<p class="cap">BiFC: cada mitad de la proteína fluorescente va fusionada a una proteína; solo brilla si las dos proteínas se juntan.</p>

⚠️ **Limitación que viene bien decir:** la reconstrucción de la proteína fluorescente es **prácticamente irreversible** y tarda en madurar, así que el BiFC dice **si** dos proteínas se encuentran, pero **no** sirve para medir afinidades ni para seguir la disociación.

## 4.6 FRET: una regla para medir distancias

**La idea.** Si tienes dos fluoróforos muy cerca, el primero (el **donador**, D) puede pasarle su energía de excitación al segundo (el **aceptor**, A) **sin emitir ningún fotón**: es una transferencia «por resonancia», parecida a cuando haces sonar un diapasón y otro igual que está al lado empieza a vibrar. Entonces, aunque solo excites al donador, **emite el aceptor**. Es la **transferencia de energía de resonancia de Förster (FRET)** (T3 diap. 19).

[[IMG img/emm03/f_fret.jpg 100%]]
<p class="cap">Arriba: requisitos del FRET. A la izquierda, el espectro de emisión del donador se solapa con el de absorción del aceptor; a la derecha, la eficiencia cae bruscamente con la distancia (R₀ es la distancia a la que E = 50 %). Abajo: si D y A están lejos emite el donador; si están cerca, emite el aceptor.</p>

**Los tres requisitos** (T3 diap. 19, paneles a, b y c), que son lo que preguntan siempre:

1. **Solapamiento espectral:** el **espectro de emisión del donador** tiene que **solaparse** con el **de absorción del aceptor** (panel a). Si no, el aceptor no puede «aceptar» esa energía.
2. **Distancia:** tienen que estar **a menos de ≈ 10 nm** (panel b). La eficiencia cae con la **sexta potencia** de la distancia:

    **E = 1 / [1 + (r/R₀)⁶]**

    donde **R₀** (el **radio de Förster**, típicamente 2–6 nm) es la distancia a la que la eficiencia es del 50 %. ⚠️ La fórmula no está en la diapositiva, pero es la que da sentido a «menos de 10 nm».
3. **Orientación:** los dipolos de los dos fluoróforos tienen que estar **bien orientados** (panel c). Si están perpendiculares, no hay FRET aunque estén cerca.

**Por qué es tan útil.** Como E cambia tanto entre 0,5·R₀ y 1,5·R₀, el FRET funciona como una **«regla espectroscópica»** para distancias de **2 a 10 nm**, justo el tamaño de las proteínas y de sus complejos. Sirve para:

- saber si **dos proteínas se unen** (una lleva el donador y otra el aceptor),
- medir **distancias dentro de una proteína** y ver si **se compacta o se expande** (las dos sondas en la misma cadena),
- seguir **cambios conformacionales** en el tiempo,
- y, con proteínas fluorescentes (CFP-YFP, CFP-Venus, como en la diapositiva), hacerlo **en células**.

[[IMG img/emm03/r3_fret.jpg 55%]]

<p class="cap">Cómo se monta un FRET intramolecular en una proteína real (lisozima del fago T4, PDB 2LZM): se mutan dos residuos de la superficie a Cys (aquí S44C e I150C, elegidos como ejemplo) y se marcan con el donador (verde) y el aceptor (rojo). Sus Cα están a ≈ 3,6 nm, dentro del rango del FRET. Si la proteína se abre o se cierra, cambia r y con ella E.</p>

[[IMG img/emm03/d19.jpg 60%]]
<p class="cap">Diapositiva del profesor (T3 diap. 19): (a) solapamiento espectral, (b) distancia menor de 10 nm y (c) orientación correcta, con el par CFP–Venus.</p>

**FRET de molécula única (smFRET).** ⚠️ No está en las diapositivas, pero **cayó en el examen de la protimosina**, así que tienes que entenderlo. En vez de medir millones de moléculas a la vez (que da un **promedio**), se usa una muestra **muy diluida** (picomolar) y un microscopio confocal con un láser enfocado en un volumen diminuto (≈ 1 fL). Las moléculas pasan **de una en una** por el láser y cada paso da un **destello** de fotones del donador y del aceptor, con el que se calcula la **E de esa molécula**. Con miles de destellos se construye un **histograma de eficiencias**:

- **cada pico es una población** de moléculas con una distancia D–A típica;
- la **posición** del pico dice **cuánto de cerca** están las sondas (E alta = cerca = cadena **compacta**; E baja = lejos = cadena **extendida**);
- el **área** de cada pico dice **qué fracción** de moléculas está en ese estado. Por eso, valorando con un ligando, se puede calcular la **fracción unida** y la **K<sub>D</sub>**, incluso a concentraciones **picomolares**, imposibles para otras técnicas.

[[IMG img/emm03/f_smfret.jpg 100%]]
<p class="cap">smFRET. Derecha: una cadena con el donador y el aceptor en dos Cys pasa por el volumen del láser. Izquierda: histogramas de eficiencia; al añadir ligando, la población libre (E baja, extendida) se convierte en la unida (E alta, más compacta).</p>

<div class="warn" markdown="1">
**Requisitos y controles de un experimento de FRET** (se preguntaron en la protimosina; ⚠️ no vienen en las diapositivas):

- **Marcaje:** la proteína tiene que llevar **un donador y un aceptor** en posiciones concretas, normalmente **dos Cys** introducidas por mutagénesis (con maleimidas). Hay que **comprobar el marcaje** (espectrometría de masas, Tema 2) y **quitar la sonda libre**.
- **El marcaje no debe cambiar la proteína:** comprobar que la proteína marcada **se une igual** que la silvestre (actividad, competición con proteína sin marcar, CD).
- **Pareja de sondas** con buen solapamiento y un **R₀ parecido** a la distancia que esperas medir.
- **Controles de solo donador y solo aceptor**, para corregir el paso de luz de un canal al otro y la excitación directa del aceptor.
- **Anisotropía** de las sondas: que giren libremente (si no, la orientación falsea la distancia).
- Para **smFRET**: concentración **picomolar** (una molécula cada vez en el volumen), tampones **filtrados** y sin impurezas fluorescentes, y superficies tratadas para que la proteína no se pegue.
</div>

# 5.Actividad óptica: el dicroísmo circular

## 5.1 Qué es la actividad óptica

Una molécula es **quiral** si no se puede superponer con su imagen en el espejo, como tu mano derecha y tu mano izquierda. Las proteínas lo son por partida doble (T3 diap. 21):

- por sus **centros quirales**: el **Cα** de todos los aminoácidos menos la Gly (y los carbonos C1'–C5' de los azúcares en los ácidos nucleicos);
- por sus **conformaciones quirales**: la **hélice α** es dextrógira, la **lámina β** está retorcida y la doble hélice del DNA también gira hacia un lado.

[[IMG img/emm03/f3_quiral.jpg 70%]]

<p class="cap">Dibujo propio: la L-alanina y su imagen en el espejo (D). Por mucho que la gires, no la puedes superponer con la otra: eso es ser quiral.</p>

Una molécula quiral trata distinto a la luz polarizada que gira hacia un lado que a la que gira hacia el otro. Hay dos fenómenos (T3 diap. 21):

- **Birrefringencia:** distinto **índice de refracción** para las dos polarizaciones. Gira el plano de la luz polarizada (**rotación óptica**), ocurre a **todas** las λ y es la del polarímetro de las clases de química orgánica. ⚠️ En el curso no se usa (su diapositiva está oculta).
- **Dicroísmo circular (CD):** distinto **coeficiente de extinción** (distinta absorción) para las dos polarizaciones. Es el que se usa en proteínas.

## 5.2 Cómo se mide el CD

La luz **polarizada circularmente** es luz cuyo campo eléctrico va girando como un sacacorchos, hacia la izquierda (L) o hacia la derecha (R). El aparato (T3 diap. 22) tiene una **fuente**, un **monocromador** que elige la λ, un **polarizador circular** que alterna L y R y un **detector**. Si la muestra es quiral, **absorbe un poco más una de las dos** (ε<sub>L</sub> ≠ ε<sub>R</sub>). La diferencia es **ΔA = A<sub>L</sub> − A<sub>R</sub>** (o **Δε = ε<sub>L</sub> − ε<sub>R</sub>**).

[[IMG img/emm03/f_cd_luz.jpg 100%]]
<p class="cap">Antes de la muestra, la luz circular izquierda y la derecha tienen la misma amplitud. Una muestra quiral absorbe más una que otra; al recombinarlas, la luz sale con polarización elíptica. El ángulo de esa elipse es la elipticidad θ.</p>

Al salir con amplitudes distintas, la suma de las dos ya no es luz polarizada en un plano sino **elíptica**, y el ángulo que describe esa elipse es la **elipticidad (θ)**. Es lo que mide el aparato, y es proporcional a ΔA (T3 diap. 22–23):

**θ(λ) = 2,303 · (180/4π) · c · l · Δε = 32,99 · ΔA**

Para comparar proteínas y concentraciones distintas se usa la **elipticidad molar**:

**[θ] = 3299 · Δε**   (en deg cm² dmol⁻¹; el 100 es un factor arbitrario que se arrastra por convención)

Dos cosas de la diapositiva que son importantes para el examen (T3 diap. 22):

- el CD es una propiedad **intrínseca** de la muestra;
- **solo aparece a las λ donde hay absorción**: si un grupo no absorbe a una λ, no puede dar CD a esa λ.

⚠️ No viene en la diapositiva: en los papers casi siempre verás la **elipticidad molar por residuo** ([θ]<sub>MRW</sub>, en deg cm² dmol⁻¹), que divide por el número de enlaces peptídicos para que proteínas de distinto tamaño sean comparables, o directamente los **mdeg** que da el aparato (como en la protimosina).

## 5.3 CD y estructura secundaria (UV lejano, 190–250 nm)

En el **UV lejano** los que absorben son los **enlaces peptídicos** (n→π* a 220 nm y π→π* a 190 nm, T3 diap. 24). Un enlace peptídico aislado casi no da CD, pero en una **hélice** o en una **lámina** cientos de ellos están **ordenados** de forma quiral y repetida, y sus transiciones se acoplan. Por eso **cada estructura secundaria da una «huella» distinta** (T3 diap. 25):

[[IMG img/emm03/f_cd_ref.jpg 75%]]
<p class="cap">Espectros de CD de referencia: hélice α (rojo), lámina β (turquesa) y estructura desordenada (negro). Los números son las λ de los máximos y mínimos que tienes que saberte.</p>

| Estructura | Máximo positivo | Mínimos negativos | Cómo reconocerla |
|---|---|---|---|
| **Hélice α** | **≈ 190 nm** (intenso) | **208–209 y 222 nm** | dos mínimos parecidos, una «W» |
| **Lámina β** | ≈ 195 nm | **≈ 217 nm** (uno solo, más débil) | una «V» ancha; **más variable** (paralela o antiparalela, más o menos retorcida) |
| **Giros** | variable | variable | minoritarios, no se ven solos |
| **Desordenado** | ≈ 0 hacia 220 nm | **≈ 200 nm** (intenso) | un solo pozo profundo a 200 nm y casi nada a 222 |

⚠️ La diapositiva da 209 nm para el primer mínimo de la hélice; en casi todos los libros y papers verás **208 nm**. Las dos valen.

[[IMG img/emm03/d25.jpg 60%]]
<p class="cap">Diapositiva del profesor (T3 diap. 25): espectros de CD de la hélice α, la lámina β y el ovillo aleatorio.</p>

[[IMG img/emm03/f_cd_estructuras.jpg 100%]]

<p class="cap">Cada estructura con su espectro: una proteína toda α (mioglobina, PDB 1A6M) da la «W» con mínimos a 208 y 222 nm; una toda β (GFP, PDB 1EMA), un mínimo a 217 nm; una desordenada (dibujo de un conjunto de conformaciones), un pozo a 200 nm. Espectros esquemáticos.</p>

**Una proteína real es una mezcla.** Su espectro es la **suma ponderada** de los espectros de referencia (más o menos). Por eso, con programas de **deconvolución** (como los de la tabla oculta de la diapositiva 33), se estima el **porcentaje** de hélice, lámina y ovillo. Esa estimación es **aproximada** (± 5–10 %), sobre todo para la lámina β. Lo que el CD hace muy bien es **comparar**: si la forma del espectro **cambia** o **no cambia** al añadir algo, al mutar o al calentar.

**La señal a 222 nm** es la más usada: es casi toda de la **hélice α**, así que **[θ]₂₂₂ más negativa = más hélice**. Siguiendo [θ]₂₂₂ frente a la temperatura o al desnaturalizante se obtiene la **curva de fusión** de la estructura secundaria, con su **Tm**.

[[IMG img/emm03/f_cd_tm.jpg 100%]]
<p class="cap">Al calentar, la proteína pasa de espectro de hélice a espectro de ovillo (izquierda). Siguiendo la señal a 222 nm frente a la temperatura sale una sigmoide cuyo punto medio es la Tm (derecha).</p>

## 5.4 CD en el UV cercano (250–320 nm): estructura terciaria

En el **UV cercano** absorben los **aromáticos** (π→π*, 250–300 nm) y los **disulfuros** (n→σ*, 250–270 nm) (T3 diap. 24). Un Trp o una Tyr sueltos en agua casi no dan CD, pero en una proteína **plegada** están **fijos** en un entorno quiral y rígido, y dan **bandas finas** características. Si la proteína pierde la estructura terciaria, esas bandas **desaparecen**. ⚠️ La diapositiva solo da las transiciones; lo de «UV cercano = estructura terciaria» es la forma estándar de usarlo.

[[IMG img/emm03/f_cd_cercano.jpg 100%]]
<p class="cap">Izquierda: el espectro de una proteína real en el UV lejano es una mezcla de los de referencia. Derecha: en el UV cercano la proteína plegada da bandas finas de sus aromáticos, que desaparecen al desplegarse.</p>

**El caso del colágeno** (cae en el ejercicio 14 de VIOQUE_3). ⚠️ No está en las diapositivas: la triple hélice del colágeno, formada por hélices de tipo **poliprolina II** (levógiras y extendidas, Tema 1), da un espectro con un **máximo positivo pequeño hacia 220–225 nm** y un mínimo negativo intenso hacia 198 nm. Al separarse las tres cadenas, el máximo de 225 nm **desaparece**, así que siguiendo esa banda frente a la temperatura se obtiene la Tm de la triple hélice.

<div class="warn" markdown="1">
**Requisitos de muestra para el CD** (⚠️ no vienen en las diapositivas; te los pueden pedir en «¿qué requisitos debe cumplir la muestra?»):

- Proteína **pura** (cualquier contaminante con estructura suma su señal) y con la **concentración exacta** (sin ella, [θ] no vale).
- Tampones **transparentes** por debajo de 200 nm: fosfato o fluoruro; evitar **cloruro**, imidazol, DTT o Tris a altas concentraciones, que absorben en el UV lejano.
- **Sin agregados**: dispersan la luz y deforman el espectro (enlaza con el Tema 2).
- **Medir el tampón solo** (con el ligando, si lo hay) y **restarlo**: es el «Only CTAB» de Enero 2026.
</div>

# 6.Espectroscopia infrarroja (IR)

## 6.1 El enlace como un muelle

Un enlace entre dos átomos se comporta como un **muelle** con dos bolas: si lo estiras, tira hacia atrás con una fuerza proporcional a lo que lo has estirado (**ley de Hooke, F = −k·Δx**). Así que **vibra** con una frecuencia que depende de lo **duro** que sea el muelle (la constante de fuerza **k**, mayor en un doble enlace que en uno sencillo) y de lo **pesadas** que sean las bolas (la masa **m**): **ω₀ = √(k/m)** (T3 diap. 29, el oscilador armónico simple). La luz infrarroja tiene justo la energía de estas vibraciones, y cada enlace absorbe a **su** frecuencia (T3 diap. 27).

[[IMG img/emm03/f_ir_muelle.jpg 100%]]
<p class="cap">Izquierda: el enlace C=O como un muelle. Derecha: la banda amida I es sobre todo el estiramiento del C=O del enlace peptídico, con algo de flexión del C–N–H.</p>

Dos cosas de la diapositiva (T3 diap. 27):

- Para que una vibración absorba en el IR tiene que **cambiar el reparto de cargas** (el dipolo) de la molécula. Por eso el C=O, que es muy polar, absorbe muchísimo.
- Los tipos de vibración son la **tensión** (estiramiento, el enlace se alarga y se acorta; simétrica o asimétrica) y la **deformación** (flexión, cambia el ángulo).

En IR no se habla de λ sino de **número de onda** (cm⁻¹, el inverso de λ): **más cm⁻¹ = más energía = vibración más rápida**.

## 6.2 La banda amida I y la estructura secundaria

El enlace peptídico tiene varias bandas, y la importante es la **banda amida I (1600–1700 cm⁻¹)** (T3 diap. 28). Es una vibración **concertada** de **tensión del C=O** (la mayor parte), **flexión del C–N–H** y **tensión del N–H**. Es sensible a:

- los **puentes de hidrógeno**: si el O del C=O está formando un puente de H, el muelle se **«ablanda»** (k menor) y vibra a **menos cm⁻¹**;
- el **acoplamiento entre los dipolos** de enlaces peptídicos vecinos, que depende de cómo estén ordenados.

[[IMG img/emm03/r_anti.jpg 60%]]

<p class="cap">Los C=O que vibran en la banda amida I, en una lámina β real (proteína G, PDB 1PGA). Cada C=O (rojo) está unido por un puente de H (naranja) a un N–H de la otra hebra: ese puente de H «ablanda» el muelle y baja la frecuencia.</p>

Como en una hélice, en una lámina y en un ovillo los C=O forman puentes de H distintos y están ordenados de forma distinta, **la amida I da la estructura secundaria**, igual que el CD:

| Estructura | Amida I (T3 diap. 28) | Tabla de la diap. 29 |
|---|---|---|
| **Hélice α** | **1650–1658 cm⁻¹** | 1650–1660 |
| **Lámina β** | **1620–1640 cm⁻¹** | 1630 |
| **β antiparalela** | gran desdoblamiento: **1625 y 1688 cm⁻¹** | — |
| **Ovillo** | **1675 cm⁻¹** | 1680–1700 |

[[IMG img/emm03/f_ir_amida.jpg 75%]]
<p class="cap">Posición de la banda amida I según la estructura secundaria. La lámina β tiene la frecuencia más baja (sus C=O forman puentes de H muy fuertes) y la antiparalela da además una banda débil a 1688 cm⁻¹.</p>

La diapositiva 29 añade la tensión **N–H** (≈ 3290–3300 cm⁻¹ en hélice y lámina; 3400 en ovillo) y la **amida II** (C–N–H, hacia 1520–1540). Y el ejemplo del panel A: una serie de espectros con dos bandas de **lámina β** (1626 y 1643 cm⁻¹) y una de **ovillo** (1679 cm⁻¹), cuya proporción va cambiando: así se sigue, por IR, cómo una proteína **gana o pierde lámina β** (por ejemplo, al formar agregados o fibras).

[[IMG img/emm03/d29.jpg 60%]]
<p class="cap">Diapositiva del profesor (T3 diap. 29): ley de Hooke, tabla de frecuencias y espectros de la banda amida I con las zonas de lámina β y de ovillo.</p>

<div class="warn" markdown="1">
⚠️ **Discrepancias que conviene conocer:**

- Las dos diapositivas no dan el mismo número para el **ovillo** (1675 frente a 1680–1700). Y en la bibliografía general el ovillo suele ponerse hacia **1640–1650 cm⁻¹** y la zona de **1660–1690** se asigna a **giros**. En el examen usa los valores del profesor, pero no te sorprendas si un paper dice otra cosa.
- ⚠️ No viene en la diapositiva: el **agua absorbe muchísimo hacia 1640 cm⁻¹**, justo encima de la amida I. Por eso las proteínas se miden en **D₂O** o en capas muy finas.
</div>

**IR frente a CD:** el CD es mejor para la **hélice α**; el IR es mejor para la **lámina β** y funciona con muestras que el CD no admite (**agregados, fibras amiloides, membranas, sólidos**). ⚠️ El **FTIR-2D** (correlación bidimensional, diapositiva oculta) sirve para ver **en qué orden** cambian las distintas bandas en una transición.

# 7.Absorción de rayos X (XAS): solo lo justo

⚠️ **Estas diapositivas (34–47) están ocultas** en la presentación del curso y la técnica **no ha caído nunca**. Si no tienes tiempo, sáltatelo.

**La idea.** Un fotón de rayos X con la energía justa **arranca un electrón de una capa interna** (K, L o M) de un átomo concreto, normalmente un **metal** de una metaloproteína. Ese electrón (el **fotoelectrón**) sale como una **onda** y **rebota** en los átomos vecinos (los ligandos). La onda que sale y la que vuelve **interfieren** (de forma constructiva o destructiva según la distancia), y eso hace que el coeficiente de absorción **oscile** por encima del umbral. Por eso el espectro tiene dos regiones:

- **XANES** (hasta ≈ 40 eV por encima del umbral; predomina la **dispersión múltiple**): la **posición del umbral** da el **estado de oxidación** del metal y, con el **pre-pico**, su **geometría** de coordinación y su estado de espín.
- **EXAFS** (de ≈ 40 eV hasta 1 keV; predomina la **dispersión simple**): con su **transformada de Fourier** se obtiene una función de distribución radial y, ajustándola a un modelo, el **número de ligandos (N)**, sus **distancias (R)** con mucha precisión y el **desorden** (factor de Debye-Waller, Δσ²).

[[IMG img/emm03/r3_cu.jpg 50%]]

<p class="cap">Lo que «ve» el XAS: el entorno del metal. Plastocianina (PDB 1PLC), con el Cu (esfera) unido a His37, Cys84, His87 y Met92. El EXAFS daría cuántos ligandos tiene (N = 4) y a qué distancia está cada uno; el XANES, si el cobre es Cu⁺ o Cu²⁺.</p>

**Pros:** información **local de alta resolución** del entorno del metal, en **cualquier estado** (disolución, polvo, cristales) y permite análisis cinéticos. **Contras:** difícil de interpretar, solo ve el entorno del metal y necesita un **sincrotrón**.

# 8.Chuleta: qué técnica para qué pregunta

| Pregunta | Técnica | Qué miras | Ojo |
|---|---|---|---|
| ¿Qué concentración tengo? | **UV-Vis (A₂₈₀)** | A = ε·c·l | sin agregados (A₃₄₀ ≈ 0) |
| ¿Qué estructura secundaria tiene? | **CD UV lejano** (o **IR**) | 208/222 (α), 217 (β), 200 (ovillo) | tampón transparente |
| ¿Está plegada? ¿Ha cambiado la terciaria? | **Fluorescencia de Trp**, **CD UV cercano** | λmax 330 → 350; bandas del UV cercano | la intensidad puede subir o bajar |
| ¿Cuál es su Tm o su ΔG? | **CD a 222 nm** o **fluorescencia** frente a T o [urea] | punto medio de la sigmoide | solo si es reversible |
| ¿Hay intermediarios? | **comparar CD y fluorescencia** | si dan Tm distintas, sí | normaliza las dos curvas |
| ¿Se une un ligando? | **Fluorescencia** (Trp cerca) | curva de unión → K<sub>D</sub> | filtro interno, ligando solo |
| ¿A qué distancia están dos puntos? ¿Se compacta? | **FRET** (o **smFRET**) | E = 1/[1 + (r/R₀)⁶] | marcaje, solapamiento, < 10 nm |
| ¿Interaccionan en la célula? | **BiFC** o **FRET** con proteínas fluorescentes | brilla / hay FRET | BiFC es irreversible |
| ¿Hay lámina β en un agregado o fibra? | **IR (amida I)** | 1620–1640 cm⁻¹ | agua a 1640: usar D₂O |
| ¿Cómo es el entorno del metal? | **XAS** (XANES/EXAFS) | umbral, N, R | sincrotrón |

<div class="newpage"></div>

# 9.Ejercicios de examen resueltos

Aquí solo están las preguntas y apartados de examen que **se pueden contestar con este tema**, tal cual salen y resueltos. Los apartados de otras técnicas (RMN, ITC, rayos X, DSC…) van en su tema.

#### Tipo A · Fluorescencia de Trp y CD con un ligando

##### EX-1 · Enero 2026, pregunta 1, apartados 1.2 y 1.3 (2,5 puntos) · Apotransferrina humana y surfactantes

Es la pregunta 1 del examen de Enero 2026 **tal cual**, con los apartados que son de este tema. El 1.1 (describir la estructura) está resuelto en el Tema 1.

<div class="enun" markdown="1">
**1.** El equipo del Prof. Saptarshi Mukherjee (Pradesh, IN) ha estudiado la actividad tipo «*esterasa*» de la forma *apo* (sin hierro) de la transferrina sérica humana, cuya estructura se muestra a la derecha.

**1.2.** En su estudio, comienzan analizando el efecto de **4 agentes surfactantes** diferentes —bromuros de Hexadecil-trimetilamonio (CTAB), dodecil-trimetilamonio (DTAB), tetradecil-trimetilamonio (TTAB) y, también, SDS— sobre la proteína, haciendo valoraciones, como lo que se muestra parcialmente (Flu = fluorescencia) debajo de este texto.

Explique brevemente el fundamento de las dos técnicas empleadas **(0,5 puntos)**. Luego, interprete y razone los resultados, teniendo en cuenta que CMC es la concentración a partir de la cual un detergente comienza a formar micelas. **(1 punto)**
</div>

[[IMG img/emm03/ex_ene26_cd.jpg 52%]]
<p class="cap">(a) Espectros de CD de la apo-hTF con concentraciones crecientes de CTAB (figura original del examen).</p>

[[IMG img/emm03/ex_ene26_fluo.jpg 100%]]
<p class="cap">(b) y (e) Fluorescencia de Trp, redibujadas del examen (valores aproximados).</p>

<div class="enun" markdown="1">
**1.3.** Dibuje un esquema que explique en detalle la interpretación que usted ha hecho de los resultados, explicando lo que sucede durante las valoraciones de los detergentes **(0,5 puntos)**, y haga un pie de figura al mismo que sea realmente informativo y ayude a interpretarlo **(0,5 puntos)**.

*(Puntuación máxima: 3,0 puntos)*
</div>

###### Apartado 1.2: fundamento de las dos técnicas e interpretación

**Cómo se lee cada figura:**

1. **Figura a (CD con CTAB de 0 a 3 mM).** La proteína sola (verde oscuro) tiene un **mínimo hacia 209 nm** y un **hombro hacia 220 nm**: tiene **hélices α**, mezcladas con láminas β, como corresponde a una proteína α/β (apartado 5.3). Al añadir CTAB, el mínimo de 208 nm se hace **algo más negativo** (de ≈ −10 500 a ≈ −12 300) y se desplaza un poco hacia λ más cortas (la flecha), mientras que la zona de 222 nm **casi no cambia**. La forma del espectro **se mantiene**: **no se despliega**, porque un despliegue daría un pozo a 200 nm y la pérdida de la banda de 222 nm. Es un **cambio pequeño** de estructura secundaria. La línea rosa (**solo CTAB**) es el **control**: el surfactante solo no da señal, así que todo lo que se ve es de la proteína.
2. **Figura b (fluorescencia con TTAB de 0 a 15 mM).** Al añadir TTAB, la **intensidad sube mucho** (unas 3 veces) y el máximo se queda hacia **340–350 nm**, con un ligero corrimiento al azul. Los Trp «notan» el surfactante: su **entorno cambia**, lo más probable porque el surfactante se une cerca, deja a los Trp en un entorno **más apolar** y aparta grupos que los apagaban (apartado 4.3).
3. **Figura e (intensidad frente a [surfactante], escala log).** Las curvas de los tres surfactantes **catiónicos** tienen la **misma forma**, en tres tramos:
    - por debajo de la **CAC** (*concentración de agregación crítica*: cuando el surfactante empieza a **unirse en grupo** sobre la proteína), la fluorescencia **no cambia**;
    - entre la **CAC** y la **CMC** (**región premicelar**) **sube mucho**: los monómeros de surfactante se van uniendo a la proteína;
    - por encima de la **CMC** (**región posmicelar**) **baja algo**: el surfactante sobrante forma **micelas libres**.
4. **Compara los surfactantes.** CTAB, TTAB y DTAB tienen la **misma cabeza** (trimetilamonio, **positiva**) y solo cambia la **longitud de la cola**: C16, C14 y C12. La CAC y la CMC van **CTAB < TTAB < DTAB** (≈ 0,04, 0,3 y 2 mM de CAC): **cuanto más larga y más hidrofóbica es la cola, antes se une** (a menor concentración). Eso demuestra que el **efecto hidrofóbico** participa en la unión.
5. **El SDS es distinto.** Tiene la misma cola que el DTAB (C12), pero su cabeza es **negativa** (sulfato), y el efecto que produce es **mucho menor**. La transferrina tiene un **pI ≈ 5,5–6** (⚠️ dato que no da el enunciado), así que a pH fisiológico tiene **carga neta negativa**: **atrae** a los surfactantes **catiónicos** y **repele** al SDS. Así que la unión también tiene una parte **electrostática**.

**Respuesta de 10 (1.2):**

- **Fundamento del CD:** el CD mide la **diferencia de absorción** de la luz polarizada circularmente a la izquierda y a la derecha por una molécula quiral (se expresa como elipticidad, θ). En el UV lejano absorben los **enlaces peptídicos**, y su disposición en hélices α (mínimos a 208 y 222 nm), láminas β (mínimo a ≈ 217 nm) u ovillo (mínimo a ≈ 200 nm) da espectros característicos, así que informa de la **estructura secundaria**.
- **Fundamento de la fluorescencia:** el Trp se excita a 280–295 nm y emite a 330–350 nm. Su **intensidad y su λmax** dependen de la **polaridad de su entorno** y de los grupos cercanos que lo **apagan**, así que informa de la **estructura terciaria** alrededor de los 8 Trp y de la **unión** de ligandos cerca de ellos.
- **CD:** la apo-hTF tiene un mínimo a ≈ 209 nm y un hombro a ≈ 220 nm, propios de una proteína α/β. El CTAB solo **intensifica ligeramente el mínimo de 208 nm** sin cambiar la forma del espectro: se **conserva la estructura secundaria** (no hay desnaturalización), con un pequeño reajuste. El control con solo CTAB no da señal.
- **Fluorescencia:** el TTAB **aumenta la intensidad** de emisión sin un gran desplazamiento del máximo: el surfactante se une cerca de los Trp y los deja en un entorno más **apolar** o menos apagado.
- **Valoraciones:** con los tres surfactantes catiónicos, la fluorescencia no cambia hasta la **CAC**; entre la CAC y la **CMC** aumenta de forma **cooperativa**, porque los monómeros se unen a la proteína; por encima de la CMC disminuye algo, porque el surfactante forma **micelas libres** y la proteína se expande un poco, exponiendo algún Trp al agua. CAC y CMC siguen el orden **CTAB (C16) < TTAB (C14) < DTAB (C12)**: cuanto más larga la cadena, menor concentración hace falta, así que la unión tiene un fuerte componente **hidrofóbico**. El **SDS** (aniónico) apenas tiene efecto: la proteína tiene **carga neta negativa** a pH fisiológico y repele su cabeza sulfato, así que la unión también es **electrostática** (cabeza catiónica con Asp/Glu).

###### Apartado 1.3: esquema con pie de figura

**Cómo se hace:** dibuja las tres etapas de la valoración (debajo de la CAC, entre la CAC y la CMC, por encima de la CMC) y, debajo, la curva de fluorescencia con las tres zonas marcadas. El pie tiene que poder entenderse **sin leer la respuesta**: qué es cada símbolo, qué pasa en cada zona y por qué.

[[IMG img/emm03/f_ene26_esquema.jpg 100%]]

**Pie de figura de 10:** **Modelo de la interacción de la apotransferrina humana (apo-hTF) con surfactantes catiónicos de tipo alquiltrimetilamonio.** La proteína (lila) tiene carga neta negativa a pH fisiológico (−) y 8 Trp (★) repartidos por sus cuatro subdominios. **①** Por debajo de la concentración de agregación crítica (CAC), los monómeros de surfactante (cabeza catiónica, círculo rojo; cola hidrocarbonada, línea) apenas interaccionan y la fluorescencia de Trp es basal. **②** Entre la CAC y la CMC (región premicelar), los monómeros se unen de forma cooperativa a la superficie: la cabeza con los Asp/Glu y la cola con zonas hidrofóbicas próximas a los Trp, que quedan en un entorno más apolar y aumentan su emisión. La estructura secundaria se conserva (CD). **③** Por encima de la CMC, el surfactante sobrante forma micelas libres y la proteína se expande ligeramente, exponiendo algún Trp al disolvente, y la emisión disminuye. Abajo: intensidad de fluorescencia frente a [surfactante] (escala log). La CAC y la CMC disminuyen al alargarse la cola (CTAB C16 < TTAB C14 < DTAB C12), lo que indica una contribución hidrofóbica. El SDS (aniónico), repelido por la carga negativa de la proteína, produce un efecto mucho menor, lo que indica una contribución electrostática.

⚠️ Lo que pasa exactamente por encima de la CMC (si la proteína se expande o si las micelas «roban» surfactante a la proteína) no se puede saber solo con estas figuras. En el examen basta con proponerlo de forma razonada, como aquí. **Errores en las respuestas de compañeros** (Comp. p. 10–15): dicen que el Trp «absorbe fluorescencia» o «absorbe luz UV cuando se despliega» (el Trp **emite** fluorescencia, y absorbe tanto plegado como desplegado), y sus reglas para leer el CD no son las de la diapositiva.

##### EX-2 · Enero 2026, pregunta 2, apartado 2.5 (0,5 puntos) · Dominio PH de CERT y nanodiscos

Los apartados 2.1–2.4 de esta pregunta son de **RMN e ITC** (Temas 7 y 10). El 2.5 se contesta con este tema; te copio el enunciado general para que tengas el contexto.

<div class="enun" markdown="1">
**2.** El equipo de C. Kojima (Osaka, JP) ha estudiado cómo distinguir interacciones específicas e inespecíficas de la proteína de transporte de ceramida (CERT), utilizando para ello su dominio de homología de Plekstrina (PH) y nanodiscos de dimiristoil-fosfatidil-colina (DMPC) conteniendo o no dimiristoil-fosfatidil-inositol-4-P (DMPI4P). […]

**2.5** ¿Se podrían estudiar estas interacciones mediante fluorimetría? Justifique su respuesta y explique si espera ver diferencias entre los dos nanodiscos. **(0,5 puntos)**
</div>

[[IMG img/emm03/f3_nanodisco.jpg 100%]]

<p class="cap">Dibujo propio del sistema (no es la figura del examen). Un nanodisco es un trocito de bicapa (lípidos en azul) rodeado por un cinturón de proteína (MSP, morado). El dominio PH lleva un Trp (★). Sin PI4P se acerca poco y de forma inespecífica; con PI4P (amarillo) se une de forma específica y el Trp puede quedar cerca de los lípidos. Ojo: la MSP también tiene Trp.</p>

**Cómo se razona:**

1. **¿Qué necesito para seguir una unión por fluorescencia?** Un fluoróforo cuya señal **cambie** al unirse. Lo más sencillo es el **Trp de la propia proteína** (apartado 4.4). ⚠️ Los dominios PH tienen un **Trp conservado** en su hélice C-terminal; si hay algún Trp o Tyr cerca de los lazos que tocan la membrana, al meterse en el entorno **apolar** de los lípidos su emisión se iría **al azul** y, normalmente, **subiría**.
2. **¿Y si el Trp no está cerca del sitio de unión?** Se usa **FRET**: nanodiscos con un pequeño porcentaje de un lípido con **sonda** (por ejemplo, **dansil-PE**, que absorbe donde emite el Trp). Si la proteína se pega a la membrana, el Trp queda a menos de 10 nm del dansilo y aparece emisión del aceptor. También se puede marcar la proteína con una sonda extrínseca en una Cys.
3. **¿Diferencias entre nanodiscos?** Sí. Con **PI4P** hay una unión **específica**: el bolsillo básico del dominio PH reconoce la cabeza fosforilada, con **más afinidad** (la curva se satura a menos concentración de nanodisco) y probablemente con un cambio de señal **mayor** porque los lazos se insertan en la membrana. Con **solo DMPC** la unión es **inespecífica**, más débil (electrostática o superficial): cambio pequeño y curva que no satura bien. De cada curva se saca una **K<sub>D</sub>**.
4. **Los problemas (lo que da la nota):** los **nanodiscos dispersan la luz** y su proteína de andamiaje (**MSP**, derivada de la apolipoproteína A-I) **también tiene Trp** (⚠️ compruébalo en la secuencia de la MSP usada), que sumaría su fluorescencia. Hay que restar la señal de **los nanodiscos solos** a cada concentración o usar sondas que emitan a λ largas (FRET a un lípido marcado).

**Respuesta de 10 (2.5):** Sí, en principio. La unión del dominio PH a los nanodiscos podría seguirse por la **fluorescencia intrínseca** de sus Trp/Tyr si alguno está cerca de la región que contacta con la membrana: al pasar a un entorno lipídico apolar, su emisión se desplazaría al azul y aumentaría, y valorando con nanodiscos se obtendría una curva de unión y la **K<sub>D</sub>**. Si los Trp no están en la interfaz, se puede usar **FRET** entre el Trp y un lípido con sonda (p. ej. dansil-PE) incorporado al nanodisco, o marcar la proteína con una sonda extrínseca. Se esperan **diferencias**: con **DMPI4P** la unión es **específica** (reconocimiento del fosfoinosítido por el bolsillo básico), con **mayor afinidad** y probablemente mayor cambio de señal; con **solo DMPC** la unión es **inespecífica y débil**, con un cambio pequeño y sin saturación clara. Hay que controlar la **dispersión de luz** de los nanodiscos y la fluorescencia de los **Trp de la MSP**, restando la señal de los nanodiscos solos, y corregir el **filtro interno**.

⚠️ Lo del Trp conservado y la composición de la MSP no lo da el enunciado: en el examen basta con decir que hace falta un Trp (o una sonda) cerca de la zona de unión y nombrar los controles.

#### Tipo B · FRET de molécula única y CD de una proteína desordenada

##### EX-3 · Protimosina α e histona H1 (Comp. p. 18 y VIOQUE_4) · apartados de FRET y CD

El último apartado de esta pregunta («qué haría para comprobar los resultados con otros métodos») se contesta con técnicas de interacción (ITC, RMN): va en el **Tema 10**.

<div class="enun" markdown="1">
**1.** La protimosina α es una proteína intrínsecamente desordenada que es capaz de unirse a la histona H1.0. La figura de la derecha muestra un análisis conformacional de la protimosina α. **Explique** de forma razonada el resultado.
</div>

[[IMG img/emm03/ex_prot_cd.jpg 62%]]
<p class="cap">Figura de la derecha, redibujada de la foto del examen (VIOQUE_4; valores aproximados): [θ] a 222 nm de la protimosina α frente al pH. Recuadro: espectros de CD a pH neutro (1) y a pH ácido (2).</p>

<div class="enun" markdown="1">
En un laboratorio de Zurich han medido los experimentos que e representan en la figura de la izquierda, en los que se han realizado valoraciones de H1 sobre una muestra.

**Explique** los fundamentos de la técnica y sus conclusiones sobre los resultados.

Para hacer estos experimentos, ¿qué requisitos deben cumplir las muestras? Explique brevemente qué controles haría usted para comprobar que lo cumplen.
</div>

[[IMG img/emm03/ex_prot_fret.jpg 100%]]
<p class="cap">Figura de la izquierda, redibujada del examen (valores aproximados). (a) Histogramas de eficiencia FRET de la protimosina α marcada al añadir H1. (b) Fracción unida frente a [H1] para varias construcciones. (c) K<sub>D</sub> frente a la fuerza iónica.</p>

<div class="warn" markdown="1">
⚠️ **Hay dos versiones de la figura de CD.** En la foto del examen (VIOQUE_4) el eje x es el **pH** y el eje y la [θ]₂₂₂, con espectros a pH neutro y ácido en el recuadro. En la versión «limpia» del documento de compañeros (Comp. p. 18) pone «*Fraction folded*» frente a «*Ionic strength*», con un recuadro rotulado «*mdeg at 222 nm*» frente a «*Ionic strength*» que en realidad son **espectros** (el eje x debería ser λ). Esa versión parece **retocada y con los rótulos cambiados**, así que me fío de la foto. La interpretación es la misma: lo que la hace cambiar es **neutralizar sus cargas**, ya sea protonándolas (pH ácido) o apantallándolas con sal. Las **leyendas del panel b** («Capamulin II», «Structure α1»…) tampoco tienen sentido en ninguna de las dos versiones: no se pueden usar para decir qué construcción es cada curva.
</div>

**Lo que hay que saber de la proteína** (⚠️ no viene en el enunciado): la protimosina α (ProTα) es una proteína **desordenada** y **extremadamente ácida**: casi la mitad de sus residuos son **Glu y Asp**, con una carga neta de unos **−44**. La histona H1 es **muy básica** (≈ +53). El trabajo de Zúrich es del grupo de B. Schuler (Borgia *et al.*, *Nature* 2018), que demostró que forman un complejo de **afinidad picomolar** en el que **las dos siguen desordenadas**. El CD frente al pH es de un trabajo anterior (Uversky *et al.*, *Biochemistry* 1999).

###### Primer apartado: el CD (figura de la derecha)

**Cómo se razona:**

1. **¿Qué técnica?** **CD en el UV lejano**: el recuadro son espectros (190–250 nm) y la curva grande sigue la señal a **222 nm**, que es la de la **hélice α**.
2. **¿Cómo está a pH neutro?** El espectro 1 tiene un **pozo profundo hacia 200 nm** y casi **nada a 222 nm**: es el espectro de una proteína **desordenada** (apartado 5.3). Cuadra con que sea una IDP: con −44 cargas, las repulsiones entre los Glu/Asp la mantienen **extendida** y sin estructura.
3. **¿Qué pasa al bajar el pH?** Por debajo de pH ≈ 5,5, la [θ]₂₂₂ se hace **más negativa** (de ≈ −1 000 a ≈ −5 000 deg cm² dmol⁻¹) de forma **cooperativa** (una sigmoide, con el punto medio hacia **pH 4,3–4,5**), y el espectro 2 muestra un **hombro a 222 nm**: aparece **algo de hélice α**.
4. **¿Por qué ese pH?** Es el **pKa de los carboxilos** de Glu y Asp (≈ 4). Al protonarlos, la proteína **pierde su carga negativa**, dejan de repelerse, la cadena se **colapsa** y forma algo de estructura secundaria.
5. **¿Se pliega del todo?** **No.** Una hélice completa daría una [θ]₂₂₂ de unos −30 000; −5 000 es solo una **pequeña fracción de hélice** (⚠️ estimación aproximada, del orden del 10–15 %). Es un estado **parcialmente plegado** y compacto, no una proteína globular.
6. **Relación con la H1:** la histona, con su carga positiva, **neutraliza las cargas** de la ProTα igual que lo hace el pH ácido. Así que es esperable que, al unirse, la ProTα también **se compacte**, que es lo que se ve en el FRET.

**Respuesta de 10 (CD):** Es **dicroísmo circular en el UV lejano**. A pH neutro, el espectro de la protimosina α (1) presenta un mínimo intenso hacia 200 nm y una señal casi nula a 222 nm, típico de una proteína **desordenada**, como corresponde a una IDP muy ácida cuyas cargas negativas se repelen y mantienen la cadena extendida. Al bajar el pH, la elipticidad a 222 nm se hace más negativa de forma **cooperativa**, con el punto medio hacia **pH 4,4**, y el espectro (2) muestra un hombro a 222 nm: se forma **algo de hélice α**. El punto medio coincide con el **pKa de los carboxilos de Glu y Asp**: su protonación **neutraliza la carga neta**, elimina la repulsión electrostática y permite que la cadena **colapse** y adquiera estructura secundaria **parcial**. La magnitud de la señal (≈ −5000 deg cm² dmol⁻¹, muy lejos de la de una hélice completa) indica un estado **parcialmente plegado**, no una proteína globular. Lo que gobierna la conformación de la ProTα es, por tanto, su **carga**: esto anticipa que la unión de la histona H1, muy básica, también la **compactará** al neutralizar sus cargas.

###### Segundo apartado: fundamento del smFRET y conclusiones (figura de la izquierda)

**Cómo se razona cada panel:**

1. **¿Qué técnica?** **FRET de molécula única** (apartado 4.6): la ProTα lleva un **donador** y un **aceptor** en dos puntos de la cadena, y cada molécula que pasa por el láser da su propia **eficiencia FRET**. Por eso hay **histogramas** (nº de moléculas frente a E) y no un solo valor.
2. **Panel a.** Sin H1 hay **un pico a E ≈ 0,4** (en rojo): la ProTα libre, **extendida** (las sondas, lejos). Al añadir H1 aparece **un segundo pico a E ≈ 0,6–0,65** (morado) que va **creciendo** mientras el primero **disminuye**, hasta que solo queda el segundo. E más alta = sondas más cerca: la ProTα **unida a H1 está más compacta**.
3. **Hay dos picos, no uno que se desplaza:** la ProTα está **libre o unida**, dos poblaciones, y el intercambio entre ellas es **lento** comparado con lo que tarda una molécula en cruzar el láser (ms). Con la **fracción de área** del pico morado se calcula la **fracción unida** para cada [H1].
4. **Panel b.** La fracción unida frente a [H1] da **curvas de unión** (sigmoides en escala log). La concentración de H1 a la que la fracción es 0,5 es la **K<sub>D</sub>**. Las dos curvas de la izquierda tienen **K<sub>D</sub> de pocos pM** (afinidad **altísima**); las de la derecha, de **10⁴–10⁵ pM** (10–100 nM): esas construcciones se unen **miles de veces peor**. Solo una técnica de molécula única puede medir K<sub>D</sub> picomolares, porque hay que trabajar a concentraciones por debajo de la K<sub>D</sub>.
5. **Panel c.** La K<sub>D</sub> sube de ≈ 2 pM a ≈ 300 pM al pasar de 70 a 340 mM de fuerza iónica: **la sal debilita la unión** (log K<sub>D</sub> crece de forma lineal con la fuerza iónica). La sal **apantalla las cargas**, así que la unión es **electrostática**: los Glu/Asp de la ProTα con las Lys/Arg de la H1.

**Respuesta de 10 (FRET):** Se trata de **FRET de molécula única (smFRET)** en disolución. La ProTα se marca con un **fluoróforo donador** y uno **aceptor** en dos posiciones de la cadena; al excitar el donador, este transfiere energía al aceptor de forma no radiativa con una eficiencia E = 1/[1 + (r/R₀)⁶], que depende de la distancia entre ambos (< 10 nm), del solapamiento espectral y de la orientación. Con la muestra a concentración picomolar, las moléculas atraviesan de una en una el volumen confocal del láser y para cada una se calcula E; el histograma de E muestra las **poblaciones** presentes. (a) La ProTα libre da un único pico a **E ≈ 0,4** (cadena desordenada y **extendida** por la repulsión entre sus cargas). Al valorar con H1 aparece un pico a **E ≈ 0,65** cuya área crece a costa del primero: la ProTα **unida es más compacta**, y la existencia de dos picos indica dos poblaciones (libre y unida) que se intercambian lentamente. (b) La fracción de área del pico de E alta da la **fracción unida**, cuya representación frente a [H1] permite obtener la **K<sub>D</sub>**: para la proteína completa es del orden **picomolar**, una afinidad altísima, mientras que otras construcciones se unen con K<sub>D</sub> miles de veces mayores, lo que indica que la unión depende de las regiones que faltan en ellas. (c) La K<sub>D</sub> aumenta unas **100 veces** al pasar de 70 a 340 mM de fuerza iónica: la sal apantalla las cargas, así que la interacción es fundamentalmente **electrostática**, entre la ProTα muy ácida y la H1 muy básica. Es coherente con el CD: neutralizar las cargas de la ProTα la compacta.

⚠️ El paper (Borgia *et al.*, 2018) demuestra además que en el complejo **las dos proteínas siguen desordenadas**: es un complejo «difuso» de muy alta afinidad. Eso no se puede deducir solo con esta figura; si lo mencionas, dilo como información adicional.

###### Tercer apartado: requisitos de las muestras y controles

**Respuesta de 10 (requisitos y controles):**

- **Marcaje específico:** la ProTα no tiene Cys (⚠️ compruébalo en su secuencia), así que hay que introducir **dos Cys** por mutagénesis en las posiciones elegidas y marcarlas con un **donador** y un **aceptor** (maleimidas) cuyo **R₀** sea del orden de la distancia esperada (≈ 5 nm). **Control:** espectrometría de masas para ver que lleva las dos sondas, y purificación para eliminar la sonda libre y las moléculas con una sola sonda.
- **Que el marcaje no altere la proteína:** **control** de que la ProTα marcada se une a H1 igual que la silvestre (competición con proteína sin marcar) y de que su espectro de CD no cambia.
- **Concentración picomolar** de la proteína marcada (una molécula cada vez en el volumen confocal). **Control:** la frecuencia de destellos.
- **Pureza y tampones limpios**, filtrados y sin impurezas fluorescentes; la **fuerza iónica exacta** (la K<sub>D</sub> depende mucho de ella); y superficies pasivadas para que estas proteínas tan cargadas no se peguen al cristal (que a pM quitaría casi toda la muestra).
- **Muestras de solo donador y solo aceptor**, para corregir la fuga de luz entre canales y la excitación directa del aceptor, y medidas de **anisotropía** de las sondas para comprobar que giran libremente (la orientación no falsea E).
- La **H1** no va marcada; debe estar pura y a concentraciones conocidas (A₂₈₀ o, si no tiene Trp, por otro método).

⚠️ **Errores en las respuestas de compañeros:**

- (Comp. p. 18) «La protimosina posee una estructura de hélice alfa, pues posee un mínimo…». **No**: a pH neutro es **desordenada** (mínimo a 200 nm, casi nada a 222); solo forma algo de hélice al neutralizar sus cargas.
- (Comp. p. 18) «A mayor concentración de histona, el solapamiento va aumentando». El **solapamiento espectral** es una propiedad de la **pareja de sondas** y **no cambia**; lo que cambia es la **distancia** y, con ella, E.
- (Comp. p. 18) «Llega un momento en el que solo se puede observar el fluoróforo de la histona H1». La histona **no está marcada**: los dos picos son **la ProTα libre y la unida**.
- (VIOQUE_3 p. 8) «A mayor concentración de histona, más intensa es la fluorescencia». El eje es la **eficiencia FRET**, no la intensidad.
- (VIOQUE_3 p. 7) «Al ir subiendo el pH se desnaturaliza (a pH 6 toda la proteína está desnaturalizada)». La ProTα **no tiene un estado nativo plegado** que se desnaturalice: a pH neutro es una IDP; lo que hace el pH ácido es **inducir** estructura parcial.
- (VIOQUE_3 p. 8) «La histona se une mayoritariamente por el dominio C-terminal». Con la leyenda que tenemos **no se puede deducir** qué construcción es cada curva.

#### Tipo C · Comparar fluorescencia y CD

##### EX-4 · Fluorescencia y CD dan Tm distintas (ejercicio 7 de VIOQUE_3, pregunta recordada)

<div class="enun" markdown="1">
**Lo que se recuerda del enunciado:** «Hago un experimento de fluorimetría. Representamos los datos de fluorimetría, mido la intensidad de fluorescencia. Hago una curva. Hago una medida de dicroísmo circular (estructura secundaria) y obtengo una curva desplazada a la anterior. Para cada curva obtengo una Tm diferente. ¿Qué puede haber pasado?»
</div>

No tenemos la figura; este esquema muestra el tipo de resultado:

[[IMG img/emm03/f_tm_distintas.jpg 65%]]
<p class="cap">Esquema (no es la figura del examen): la fluorescencia de Trp (estructura terciaria) y el CD a 222 nm (secundaria) dan transiciones con puntos medios distintos. Entre las dos curvas hay un intermediario.</p>

**Cómo se razona:**

1. **¿Qué ve cada técnica?** La **fluorescencia de Trp** ve la **estructura terciaria** (el entorno de los Trp). El **CD a 222 nm** ve la **estructura secundaria** (las hélices).
2. **¿Qué esperaría si el despliegue fuera de dos estados?** Si solo existen la forma **plegada (N)** y la **desplegada (U)**, la terciaria y la secundaria se pierden **a la vez**, y **todas las técnicas dan la misma curva** normalizada y la misma Tm.
3. **¿Qué significa que no coincidan?** Que existe al menos **un intermediario (I)**: N → I → U. Lo típico es que primero se pierda la terciaria (Tm de la fluorescencia **más baja**) y la proteína quede como un **glóbulo fundido** (*molten globule*): **compacta y con su estructura secundaria**, pero con las cadenas laterales sueltas. Después, a más temperatura, se pierden las hélices (Tm del CD **más alta**).
4. **Antes de concluir, descarta artefactos:** que las dos curvas estén **normalizadas** igual, que se hayan medido a la **misma concentración** de proteína y con la misma velocidad de calentamiento, y que el proceso sea **reversible** y **sin agregación** (si agrega, ninguna Tm vale, como en Diciembre 2019, Tema 2).
5. **Cómo confirmarlo** (⚠️ esto ya es del Tema 9, solo para que lo nombres): una **sonda como el ANS**, que brilla con el glóbulo fundido; o una **DSC**, que en un proceso de dos estados da un ΔH calorimétrico igual al de van't Hoff.

**Respuesta de 10:** La fluorescencia de Trp informa de la **estructura terciaria** (el entorno de los Trp) y el CD a 222 nm de la **estructura secundaria**. Si el desplegamiento fuera un proceso **de dos estados** (N ⇌ U, cooperativo), ambas se perderían a la vez y las curvas normalizadas de las dos técnicas **coincidirían**, con la misma Tm. Que den **Tm distintas** indica que el desplegamiento **no es de dos estados**: hay al menos un **intermediario** que se puebla en el intervalo entre las dos Tm. Si la fluorescencia cambia a menor temperatura que el CD, ese intermediario ha perdido la estructura terciaria pero conserva la secundaria, como un **glóbulo fundido**. Antes de concluirlo hay que comprobar que la diferencia no se deba a artefactos (normalización, distinta concentración o velocidad de calentamiento, irreversibilidad o agregación). Se podría confirmar con **ANS** (que se une al glóbulo fundido) o con **DSC** (relación entre ΔH calorimétrica y de van't Hoff).

⚠️ **Sobre la respuesta de los compañeros** (VIOQUE_3 p. 10): la idea del intermediario es **correcta**, y el ejemplo del citocromo c también (su Trp59 está apagado por el hemo y la fluorescencia **sube** al desplegarse). Pero dicen que «midiendo el triptófano, cuando la proteína se desnaturaliza la intensidad decae», como regla general: **no hay regla fija**; puede subir o bajar según los apagadores cercanos, y lo más fiable es el **corrimiento del λmax al rojo**.

#### Tipo D · CD de péptidos y de complejos

##### EX-5 · Péptidos de colágeno (ejercicio 14 de VIOQUE_3), apartado a

Es una pregunta que solo tenemos en foto (VIOQUE_3, p. 14). El apartado b (aminoácidos de la repetición) está en el Tema 1; el c (factores B) va en el Tema 6 y el d (DSC) en el Tema 9.

<div class="enun" markdown="1">
El colágeno es el componente estructural más importante de la matriz extracelular. Dicha proteína presenta una triple hélice formada por tres cadenas polipeptídicas superenrolladas de largas repeticiones (G-X-Y). El equipo de Li y colaboradores han caracterizado distintos péptidos colágenomiméticos (CMPs) con permutaciones de la secuencia desde el punto de vista estructural.

**a)** El primer análisis se muestra a la derecha. Indique qué técnica se ha utilizado, describa muy brevemente su fundamento, y explique qué información se obtiene, interpretando el resultado de la figura. **(1 punto)**
</div>

[[IMG img/emm03/ex_col_cd.jpg 52%]]
<p class="cap">Esquema aproximado de la figura del apartado a (la foto del examen no se lee bien): señal de CD a 225 nm frente a la temperatura para dos péptidos.</p>

**Cómo se razona:**

1. **¿Qué técnica?** El eje y es la elipticidad a **225 nm** y el x la **temperatura**: es **CD** siguiendo una banda concreta al calentar (curva de fusión).
2. **¿Por qué 225 nm?** Porque la triple hélice del colágeno (cadenas en conformación de **poliprolina II**) da una **banda positiva hacia 220–225 nm** que **desaparece** cuando las tres cadenas se separan (apartado 5.4).
3. **¿Qué se ve?** Una **sigmoide** que baja: arriba, **triple hélice**; abajo, **cadenas sueltas**. El **punto medio** es la **Tm**. La transición es brusca porque la triple hélice se deshace de forma **cooperativa**.
4. **¿Qué información da?** Comparando las Tm de los distintos CMP se ve **qué secuencia forma la triple hélice más estable**: la de mayor Tm.

**Respuesta de 10 (a):** Es **dicroísmo circular** (CD): la diferencia de absorción de la luz polarizada circularmente a izquierda y derecha por una molécula quiral, que en el UV lejano informa de la estructura secundaria de los enlaces peptídicos. Aquí se sigue la elipticidad a **225 nm** frente a la **temperatura**: la triple hélice del colágeno, formada por tres cadenas en conformación de poliprolina II, da una **banda positiva característica a ≈ 225 nm** que desaparece cuando las cadenas se separan. Por eso la curva es una **sigmoide** cooperativa: la meseta de baja temperatura corresponde a la **triple hélice** y la de alta a las **cadenas sueltas**; su punto medio es la **Tm** de la triple hélice. Comparando las Tm de los distintos péptidos (permutaciones de la repetición G-X-Y) se determina **cuál forma la triple hélice más estable** (mayor Tm). Para que esa Tm sea válida, la transición debe ser **reversible** (comprobar al enfriar) y hay que tener en cuenta que, al ser una asociación de tres cadenas, la Tm **depende de la concentración** de péptido.

⚠️ Las figuras de la foto están muy borrosas: no se pueden leer los valores de Tm ni a qué péptido corresponde cada curva, así que la interpretación es la general.

##### EX-6 · Cucurbiturilos y lisinas dimetiladas (ejercicio 9 de VIOQUE_3, pregunta recordada)

<div class="enun" markdown="1">
**Lo que se recuerda del enunciado:** «5 técnicas: **dicroísmo circular**, **microcalorimetría diferencial de barrido**, **dispersión de luz ultravioleta**, **resonancia de plasmón en superficie** y **calorimetría de titulación isotérmica**. Unas moléculas sintéticas macrocíclicas que se unen a lisinas dimetiladas. ¿Cómo varía el dicroísmo según cuánto de la molécula le añades a la proteína?»
</div>

Es una pregunta **recordada** (no tenemos el enunciado ni la figura) sobre el mismo sistema que la pregunta 1 de **Enero 2025** (la lectina RSL dimetilada con el cucurbiturilo Q7, del grupo de P. Crowley). Lo que pregunta es el **CD**; la DSC, el SPR y la ITC van en sus temas (9 y 10).

[[IMG img/emm03/f3_cucurbit.jpg 55%]]

<p class="cap">Dibujo propio: los cucurbiturilos (anillos amarillos) se enhebran en las cadenas laterales de Lys dimetiladas que asoman en la superficie. No tocan el esqueleto, así que la estructura secundaria no tiene por qué cambiar.</p>

**Respuesta de 10 (CD):** El CD en el UV lejano informa de la estructura secundaria. Si el cucurbiturilo solo se une a las **lisinas dimetiladas de la superficie**, la estructura secundaria **no cambia**: al añadir cantidades crecientes de macrociclo, el espectro de CD debe quedar **igual** (mismas bandas y misma intensidad). Si el espectro cambia o pierde intensidad, es que la unión **altera el plegamiento** o que se forman **ensamblajes o agregados** que dispersan la luz y deforman el espectro: por eso hay que medir a la vez la **dispersión de luz** (A a λ > 320 nm o DLS) como control. ⚠️ El macrociclo no es quiral y no da CD propio, pero hay que medirlo solo como blanco (como el «Only CTAB» de Enero 2026) y restarlo. En el **UV cercano**, en cambio, sí podría verse un cambio pequeño si el macrociclo se une cerca de un aromático (Phe, Tyr, Trp) y cambia su entorno.

⚠️ Al ser una pregunta recordada, no sé exactamente qué gráfica daban; la respuesta explica lo que la técnica podía mostrar.

<div class="newpage"></div>

# 10.Ejercicios propuestos

##### P1 · Lambert-Beer y concentración

<div class="enun" markdown="1">
Una proteína de **21 500 Da** tiene **2 Trp**, **5 Tyr** y **un puente disulfuro**. Su disolución da **A₂₈₀ = 0,42** en una cubeta de 1 cm y **A₃₄₀ = 0,00**. (a) Calcula su ε₂₈₀ con los valores de Pace (Trp 5500, Tyr 1490, cistina 125 M⁻¹ cm⁻¹). (b) Calcula su concentración en µM y en mg/mL. (c) ¿Para qué sirve el dato de A₃₄₀?
</div>

##### P2 · Una proteína sin Trp

<div class="enun" markdown="1">
Un péptido de 40 residuos **no tiene ni Trp ni Tyr**. (a) ¿Por qué no puedes medir su concentración a 280 nm? (b) ¿A qué λ podrías medirlo y por qué? (c) ¿Podrías seguir su plegamiento por fluorescencia intrínseca? ¿Qué harías?
</div>

##### P3 · Leer espectros de CD

<div class="enun" markdown="1">
Tienes los espectros de CD de tres proteínas: **A** tiene mínimos a **208 y 222 nm** de intensidad parecida y un máximo a 192 nm; **B** tiene un solo mínimo, ancho y débil, hacia **217 nm** y un máximo a 196 nm; **C** tiene un mínimo muy intenso a **199 nm** y casi nada a 222 nm. (a) ¿Qué estructura secundaria predomina en cada una? (b) Al añadir trifluoroetanol (TFE) a C, aparece un hombro a 222 nm. ¿Qué ha pasado? (c) ¿Qué tampón **no** usarías para medir por debajo de 200 nm?
</div>

##### P4 · Fluorescencia y desplegamiento

<div class="enun" markdown="1">
Una proteína con **un solo Trp** emite con λmax = **331 nm**. En **urea 8 M** emite a **352 nm** y con **la mitad de intensidad**. Otra proteína, también con un Trp, emite **4 veces más** en urea 8 M que en tampón. (a) Explica el desplazamiento del λmax de la primera. (b) ¿Cómo es posible que la segunda emita más desplegada? Pon un ejemplo. (c) ¿Qué es más fiable para seguir el desplegamiento: la intensidad o el λmax?
</div>

##### P5 · Calcular distancias con FRET

<div class="enun" markdown="1">
Una pareja donador–aceptor tiene **R₀ = 5,4 nm**. (a) ¿Qué eficiencia esperas si las sondas están a 5,4 nm? (b) Mides **E = 0,80** en la proteína libre y **E = 0,20** con un ligando. Calcula las dos distancias. (c) ¿Qué ha hecho el ligando? (d) ¿Por qué no podrías medir con esta pareja una distancia de 15 nm?
</div>

##### P6 · Histogramas de smFRET

<div class="enun" markdown="1">
Mides por smFRET una proteína marcada al añadir un ligando. En el caso **1**, el histograma tiene **un solo pico** que **se desplaza** poco a poco de E = 0,3 a E = 0,6. En el caso **2**, hay **dos picos fijos** (E = 0,3 y E = 0,6) cuyas áreas cambian. (a) ¿Qué significa cada caso? (b) En el caso 2, la fracción del pico de E = 0,6 es 0,25 con 10 pM de ligando y 0,75 con 90 pM. ¿Qué K<sub>D</sub> aproximada tiene (suponiendo unión 1:1 y ligando en exceso)? (c) Además de los dos picos, hay un pico a E ≈ 0. ¿Qué es?
</div>

##### P7 · Curva de fusión por CD

<div class="enun" markdown="1">
Sigues una proteína α por CD a **222 nm** al calentar de 20 a 90 °C: la señal pasa de **−18 000** a **−3 000** deg cm² dmol⁻¹ con una sigmoide cuyo punto medio está a **58 °C**. Al enfriar, vuelve a **−17 500**. (a) ¿Qué es 58 °C? (b) ¿Por qué es importante lo que pasa al enfriar? (c) Repites el experimento con la mitad de concentración y sale la misma Tm. ¿Qué te dice eso? (d) Si la proteína fuera un dímero que se disocia al desplegarse, ¿qué esperarías al cambiar la concentración?
</div>

##### P8 · IR de un agregado

<div class="enun" markdown="1">
Una proteína nativa muestra la banda amida I centrada en **1654 cm⁻¹**. Tras incubarla varios días a 37 °C se forma un precipitado, cuya amida I tiene un máximo intenso a **1622 cm⁻¹** y uno débil a **1690 cm⁻¹**. (a) ¿Qué estructura tenía la proteína nativa? (b) ¿Y el precipitado? (c) ¿Por qué el IR es mejor que el CD para estudiar el precipitado? (d) ¿Por qué se mide en D₂O?
</div>

##### P9 · Elegir técnica

<div class="enun" markdown="1">
Di qué técnica del tema usarías para cada pregunta y qué mirarías: (a) si un mutante conserva la estructura secundaria del silvestre; (b) si un ligando se une cerca del único Trp; (c) si dos dominios de una proteína se acercan al unir ATP; (d) si dos proteínas interaccionan dentro de la célula; (e) si una proteína pasa a lámina β al agregar en membranas; (f) el estado de oxidación del cobre de una plastocianina.
</div>

##### P10 · Integra técnicas (estilo examen)

<div class="enun" markdown="1">
Valoras una proteína con un fármaco **que absorbe a 340 nm**. La fluorescencia del Trp (excitando a 295 nm, emisión a 340 nm) **baja un 70 %** al añadir el fármaco hasta 50 µM, y el CD en el UV lejano **no cambia**. (a) ¿Qué concluyes del CD? (b) Un compañero dice: «la fluorescencia baja, así que el fármaco se une cerca del Trp». ¿Qué control falta? (c) Si tras corregir sigue habiendo una bajada del 50 % que se satura, ¿cómo sacarías la K<sub>D</sub>? (d) ¿Qué técnica de otro tema confirmaría la unión sin depender de la luz?
</div>

##### P11 · BiFC frente a FRET

<div class="enun" markdown="1">
Quieres saber si dos proteínas, X e Y, interaccionan en células y si la interacción se deshace al añadir un fármaco. (a) Explica cómo harías un BiFC. (b) ¿Te serviría el BiFC para ver que el fármaco deshace el complejo? ¿Por qué? (c) ¿Qué harías en su lugar?
</div>

# 11.Soluciones de los ejercicios propuestos

**P1.** (a) ε₂₈₀ = 2 × 5500 + 5 × 1490 + 1 × 125 = 11 000 + 7450 + 125 = **18 575 M⁻¹ cm⁻¹**. (b) c = A/(ε·l) = 0,42/18 575 = 2,26 × 10⁻⁵ M = **22,6 µM**; en masa: 22,6 × 10⁻⁶ mol/L × 21 500 g/mol = 0,486 g/L = **0,49 mg/mL**. (c) Para comprobar que **no hay dispersión de luz** (agregados): la proteína no absorbe a 340 nm, así que A₃₄₀ = 0 confirma que toda la A₂₈₀ es absorción y que la concentración es correcta.

**P2.** (a) Porque a 280 nm solo absorben de verdad el **Trp y la Tyr** (la Phe casi nada); sin ellos, la A₂₈₀ es prácticamente cero. (b) Hacia **205–214 nm**, donde absorbe el **enlace peptídico** (transiciones n→π* y π→π*), que tiene todo péptido; con un tampón transparente en esa zona. También por métodos colorimétricos (BCA) o, si tiene Phe, a 257 nm (muy poco sensible). (c) No por fluorescencia **intrínseca** (la Phe da muy poca señal). Habría que poner una **sonda extrínseca** (fluoresceína-maleimida en una Cys introducida), o usar **CD**.

**P3.** (a) **A: hélice α** (208 + 222 y máximo a 190). **B: lámina β** (un mínimo ancho y débil a 217). **C: desordenada** (pozo profundo a 200 y casi nada a 222). (b) El TFE favorece los **puentes de H intramoleculares** y **induce hélice α** en péptidos con tendencia a formarla: el hombro a 222 nm indica que ha aparecido algo de hélice. (c) Uno con **cloruro** a alta concentración (NaCl, Tris-HCl concentrado) o con **imidazol** o DTT: absorben mucho por debajo de 200 nm. Mejor **fosfato** o **fluoruro**.

**P4.** (a) En la proteína plegada el Trp está **enterrado** en un entorno apolar (331 nm); en urea queda **expuesto al agua**, que estabiliza su estado excitado polar y desplaza la emisión **al rojo** (352 nm). La intensidad baja porque el agua y otros grupos lo apagan. (b) Porque en la proteína plegada el Trp estaba **apagado** por un grupo cercano; al desplegarse se aleja de él y emite más. Ejemplo: el **citocromo c**, cuyo Trp59 está pegado al **hemo**, que le roba la energía por FRET. (c) El **λmax**: siempre se desplaza al rojo al exponerse el Trp, mientras que la intensidad puede subir o bajar.

**P5.** (a) A r = R₀, **E = 0,5** (50 %). (b) Despejando: r = R₀ · (1/E − 1)^(1/6). Con E = 0,80: r = 5,4 × (0,25)^(1/6) = 5,4 × 0,794 = **4,3 nm**. Con E = 0,20: r = 5,4 × 4^(1/6) = 5,4 × 1,26 = **6,8 nm**. (c) El ligando **separa** los dos puntos marcados unos 2,5 nm: provoca un **cambio conformacional** que abre la proteína (o separa dos dominios). (d) A 15 nm, E = 1/[1 + (15/5,4)⁶] ≈ 0,002: **no hay FRET medible**. El FRET solo funciona hasta ≈ 2·R₀ (< 10 nm).

**P6.** (a) **Caso 1:** la proteína cambia entre los dos estados **muy deprisa** comparado con el tiempo que tarda en cruzar el láser (ms), así que cada molécula da un **promedio** y el pico se desplaza de forma continua (o bien la unión provoca un cambio gradual). **Caso 2:** hay **dos poblaciones** (libre y unida) que se intercambian **lentamente**; el ligando cambia sus proporciones, no sus posiciones. (b) Fracción unida = [L]/(K<sub>D</sub> + [L]). Con 0,25 a 10 pM: K<sub>D</sub> = 10 × (1 − 0,25)/0,25 = **30 pM**. Con 0,75 a 90 pM: K<sub>D</sub> = 90 × 0,25/0,75 = **30 pM** ✓. (c) Moléculas que solo tienen **donador** (el aceptor no se ha unido o se ha fotodestruido): no hay transferencia y salen con E ≈ 0. Se excluyen del análisis (por ejemplo, excitando alternativamente al aceptor para ver cuáles lo tienen).

**P7.** (a) La **Tm**: la temperatura a la que la mitad de la proteína ha perdido sus hélices. (b) Porque la Tm solo tiene significado termodinámico (y solo se puede calcular ΔG) si el proceso es **reversible**. Recuperar −17 500 de −18 000 (≈ 97 %) indica que **se replegó casi toda**. (c) Que la transición **no depende de la concentración**: es un proceso **monomolecular** (un monómero que se despliega), sin asociación ni agregación implicadas. (d) Que la Tm **subiera al aumentar la concentración** (y bajara al diluir), porque la disociación del dímero depende de la concentración.

**P8.** (a) **Hélice α** (1650–1658 cm⁻¹). (b) **Lámina β antiparalela**, con el desdoblamiento típico (banda fuerte hacia 1620–1630 y débil hacia 1690). Una lámina β a frecuencia tan baja (1622) es típica de los **agregados intermoleculares y amiloides**, con puentes de H muy fuertes. (c) Porque el precipitado **dispersa mucho la luz** y deforma el espectro de CD (y no se puede tener en disolución), mientras que el IR funciona con **sólidos, agregados y películas**. (d) Porque el **agua absorbe muchísimo hacia 1640 cm⁻¹**, encima de la amida I; el D₂O desplaza su banda.

**P9.** (a) **CD en el UV lejano**: comparar la forma de los espectros (208/222/217/200). (b) **Fluorescencia del Trp**: cambio de intensidad o de λmax al valorar con el ligando (con controles de filtro interno). (c) **FRET** con donador y aceptor en los dos dominios: si se acercan, E aumenta. (d) **BiFC** o **FRET** con proteínas fluorescentes (CFP–YFP) en microscopía. (e) **IR (amida I)**: aparición de la banda de 1620–1640 cm⁻¹ (el CD no va bien con membranas y agregados). (f) **XAS (XANES)**: la posición del umbral de absorción del Cu depende de su estado de oxidación (o, más sencillo, la banda de absorción visible del Cu²⁺ a ≈ 600 nm, que da el color azul de la plastocianina oxidada; ⚠️ esto no está en el tema).

**P10.** (a) Que el fármaco **no cambia la estructura secundaria**: no despliega la proteína. (b) El **efecto de filtro interno**: el fármaco absorbe a 340 nm, justo a la λ de emisión, así que «se come» parte de la luz emitida aunque no se una. Hay que medir la absorbancia del fármaco a 295 y 340 nm y **corregir**, o hacer el mismo experimento con **NATA** (Trp libre), que no se une: la bajada en NATA es solo filtro interno. (c) Representando la **fracción de cambio** (ΔF/ΔF<sub>máx</sub>) frente a [fármaco] y ajustando a un modelo de unión (1:1), corrigiendo por dilución; de ahí sale la **K<sub>D</sub>**. (d) La **ITC** (Tema 10), que mide el calor de unión y da K<sub>D</sub>, n y ΔH sin usar luz (o RMN, por perturbación de desplazamientos químicos).

**P11.** (a) Se fusiona la **mitad N-terminal** de una proteína fluorescente (p. ej. YFP) a X y la **mitad C-terminal** a Y, se expresan en células y se mira al microscopio: si hay fluorescencia, X e Y se han juntado. Controles: cada fusión con una proteína que no interaccione. (b) **No**: una vez reconstruida, la proteína fluorescente **no se vuelve a separar** (es prácticamente irreversible), así que el BiFC no detecta la disociación. (c) **FRET** entre X-CFP e Y-YFP (o Venus): el FRET es **reversible**, así que si el fármaco separa las proteínas, la eficiencia FRET **baja** y se puede seguir en el tiempo.

**Recuento del tema:** 6 preguntas de examen resueltas (Enero 2026 1.2–1.3 y 2.5, protimosina α, VIOQUE_3 ejercicios 7, 9 y 14a) y 11 ejercicios propuestos.
