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

[[IMG img/emm03/x_lambert.jpg 78% fija]]

**La gráfica de la ley:** si mides la absorbancia de disoluciones cada vez más concentradas, sale una **recta** que pasa por el cero. Su pendiente es ε·l, así que con la A de tu muestra lees su concentración.

[[IMG img/emm03/f_lambert_graf.jpg 55%]]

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

[[IMG img/emm03/x_fluo.jpg 78% fija]]

**Cómo se ve en el espectro de emisión** (al desplegarse, el máximo se va al rojo; la intensidad aquí baja, pero podría subir):

[[IMG img/emm03/f_trp_espectro.jpg 60%]]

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

<div class="examen" markdown="1">
📌 **Ha salido en examen.** Diciembre 2019, pregunta 2: fluorescencia frente a T de una proteína de membrana, con K = (Y<sub>F</sub> − Y)/(Y − Y<sub>UF</sub>) y T<sub>m</sub> = 347,1 K, comparada con DSC y DLS. VIOQUE_3, ejercicio 7: fluorescencia y CD dan T<sub>m</sub> distintas (**EX-4**). Para practicar: **P3, P5 y P8**.
</div>

**2) Seguir una unión.** Si un ligando se une **cerca de un Trp**, su fluorescencia cambia (sube, baja o se desplaza). Se valora añadiendo ligando y se representa la intensidad frente a la concentración: sale una **curva de unión** de la que se obtiene la **K<sub>D</sub>**. Es lo que pasaba con los surfactantes y la transferrina (Enero 2026, EX-1).

<div class="examen" markdown="1">
📌 **Ha salido en examen.** Enero 2026, 1.2: intensidad de fluorescencia del Trp de la apotransferrina frente a la concentración de surfactante (CTAB, TTAB, DTAB y SDS), con su CAC y su CMC (**EX-1**). Enero 2026, 2.5: «¿se podría hacer por fluorimetría?» (**EX-2**). Para practicar: **P1 y P4**.
</div>

<div class="warn" markdown="1">
**Controles que siempre te pueden preguntar** (⚠️ no vienen en las diapositivas, pero son los que se esperan en «¿qué controles haría?»):

- **Medir el ligando solo**: puede fluorescer él mismo o dispersar luz (micelas, nanodiscos, agregados).
- **Efecto de filtro interno**: si el ligando absorbe a la λ de excitación o de emisión, «se come» luz y la intensidad baja **sin que haya unión**. Se corrige con las absorbancias o con un control con Trp libre (N-acetil-triptófanamida, NATA). Lo tienes dibujado justo debajo de este recuadro.
- **Concentración de proteína** baja (A < 0,1) para que la señal sea proporcional a la concentración.
- **Dilución**: corregir la señal por el volumen añadido.
</div>

[[IMG img/emm03/f_filtro.jpg 92%]]

<p class="cap">Dibujo propio del efecto de filtro interno: el detector solo ve el centro de la cubeta, y un ligando que absorbe a esas λ hace de «gafas de sol» para la luz que entra y para la que sale.</p>

### Apagamiento dinámico y estático (Stern-Volmer)

⚠️ **No está en las diapositivas**, pero sale en casi todos los papers de «proteína + fármaco» con fluorescencia (como el propuesto P1), así que conviene entenderlo. Cuando un ligando **apaga** (*quench*) la fluorescencia del Trp, puede hacerlo de dos formas:

- **Apagamiento dinámico (por choques):** el ligando no está unido. El Trp se excita y, **durante los ≈ 10 ns** que dura excitado, el ligando choca con él y le roba la energía. Si sube la temperatura, las moléculas se mueven más, chocan más y **el apagamiento aumenta**.
- **Apagamiento estático (por unión):** el ligando **ya está unido** a la proteína formando un **complejo** antes de que llegue la luz, y ese complejo no emite. Si sube la temperatura, el complejo se deshace un poco y **el apagamiento disminuye**.

Se distinguen con la **gráfica de Stern-Volmer**: se representa **F₀/F** (fluorescencia sin ligando entre fluorescencia con ligando) frente a la concentración de ligando **[Q]**. Sale una recta, **F₀/F = 1 + K<sub>SV</sub>·[Q]**, cuya pendiente es la **constante de Stern-Volmer (K<sub>SV</sub>)**. Se hace a varias temperaturas y se mira **hacia dónde va la pendiente**:

[[IMG img/emm03/f_quench.jpg 92%]]

<p class="cap">Dibujo propio. Arriba, qué pasa en cada tipo de apagamiento. Abajo, cómo se reconoce en la gráfica de Stern-Volmer: si la pendiente crece con la temperatura es dinámico; si baja, es estático (hay un complejo, es decir, el ligando se une).</p>

Hay una segunda comprobación: como K<sub>SV</sub> = k<sub>q</sub>·τ₀ (τ₀ ≈ 10⁻⁸ s, el tiempo que dura excitado el Trp), se puede calcular la **constante de apagamiento k<sub>q</sub>**. Si sale **mucho mayor que ≈ 2 × 10¹⁰ M⁻¹ s⁻¹** (lo más rápido que pueden chocar dos moléculas en agua), no puede ser por choques: es **estático**. Es justo el razonamiento del P1.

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

[[IMG img/emm03/x_fret.jpg 78% fija]]

**Los tres requisitos** (T3 diap. 19, paneles a, b y c), que son lo que preguntan siempre:

1. **Solapamiento espectral:** el **espectro de emisión del donador** tiene que **solaparse** con el **de absorción del aceptor** (panel a). Si no, el aceptor no puede «aceptar» esa energía.
2. **Distancia:** tienen que estar **a menos de ≈ 10 nm** (panel b). La eficiencia cae con la **sexta potencia** de la distancia:

    **E = 1 / [1 + (r/R₀)⁶]**

    donde **R₀** (el **radio de Förster**, típicamente 2–6 nm) es la distancia a la que la eficiencia es del 50 %. ⚠️ La fórmula no está en la diapositiva, pero es la que da sentido a «menos de 10 nm».
3. **Orientación:** los dipolos de los dos fluoróforos tienen que estar **bien orientados** (panel c). Si están perpendiculares, no hay FRET aunque estén cerca.

Las gráficas de los dos primeros requisitos:

[[IMG img/emm03/f_fret_req.jpg 92%]]

<p class="cap">Izquierda: el solapamiento (naranja) entre la emisión del donador y la absorción del aceptor. Derecha: la eficiencia cae de golpe alrededor de R₀; por debajo de R₀/2 es casi 1 y por encima de 2·R₀ casi 0.</p>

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

<div class="examen" markdown="1">
📌 **Ha salido en examen.** Protimosina α e histona H1: histogramas de eficiencia de smFRET y fracción unida frente a [H1], requisitos de la muestra y controles (**EX-3**). Para practicar: **P2**.
</div>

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

[[IMG img/emm03/x_cd.jpg 78% fija]]

Al salir con amplitudes distintas, la suma de las dos ya no es luz polarizada en un plano sino **elíptica**, y el ángulo que describe esa elipse es la **elipticidad (θ)**. Es lo que mide el aparato, y es proporcional a ΔA (T3 diap. 22–23):

[[IMG img/emm03/f_cd_luz.jpg 100%]]
<p class="cap">Antes de la muestra, la luz circular izquierda y la derecha tienen la misma amplitud. Una muestra quiral absorbe más una que otra; al recombinarlas, la luz sale con polarización elíptica. El ángulo de esa elipse es la elipticidad θ.</p>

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

<div class="examen" markdown="1">
📌 **Ha salido en examen.** Enero 2026, 1.2: CD en el UV lejano de la apotransferrina con CTAB (**EX-1**). Protimosina α: fracción plegada por CD a 222 nm (**EX-3**). Colágeno: CD a 225 nm frente a T (**EX-5**). VIOQUE_3, ejercicio 7: CD y fluorescencia con T<sub>m</sub> distintas (**EX-4**). Para practicar: **P3, P5, P8 y P9**.
</div>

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

[[IMG img/emm03/x_ir.jpg 64% fija]]

Dos cosas de la diapositiva (T3 diap. 27):

- Para que una vibración absorba en el IR tiene que **cambiar el reparto de cargas** (el dipolo) de la molécula. Por eso el C=O, que es muy polar, absorbe muchísimo.
- Los tipos de vibración son la **tensión** (estiramiento, el enlace se alarga y se acorta; simétrica o asimétrica) y la **deformación** (flexión, cambia el ángulo).

En IR no se habla de λ sino de **número de onda** (cm⁻¹, el inverso de λ): **más cm⁻¹ = más energía = vibración más rápida**.

## 6.2 La banda amida I y la estructura secundaria

<div class="examen" markdown="1">
El IR **todavía no ha salido** en los exámenes que tenemos, pero está en el temario y tu profesor puede sorprender. Para practicar: **P6 y P7**.
</div>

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

[[IMG img/emm03/f_xas.jpg 92%]]

<p class="cap">Dibujo propio de un espectro de absorción de rayos X: el salto (umbral) y lo que hay justo alrededor es el XANES; las oscilaciones de después son el EXAFS, y salen de que la onda del electrón arrancado rebota en los átomos vecinos.</p>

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

# 10.Ejercicios propuestos: papers reales, formato de examen

Están escritos **como los pone tu profesor**: «Un grupo de investigadores…», el experimento y la figura, y apartados con su puntuación. Cada uno copia la **forma** de una pregunta real de examen (se indica cuál), pero con **otra proteína, otro paper y otras gráficas**, para que practiques el razonamiento y no te aprendas una respuesta de memoria.

Las figuras son las **originales de los papers**. Todos son de acceso abierto con licencia **CC BY**, que permite reproducirlas citando la fuente (va en cada pie). Hay dos excepciones, que van redibujadas y avisadas: el P8 (plastocianinas, cuya licencia no es CC BY) y el P9 (Engrailed, del *Nature*, que no es de acceso abierto). Igual que en el examen, **los papers también tienen errores**: hay apartados para encontrarlos.

##### P1 · CD1d y detergentes: fluorescencia intrínseca y nanoDSF (copia la forma de Enero 2026, pregunta 1)

<div class="enun" markdown="1">
La **CD1d** es una proteína del sistema inmunitario que presenta **lípidos** a los linfocitos NKT. Tiene un surco hidrofóbico donde se aloja el lípido y va unida a la **β2-microglobulina (β2m)**. En el laboratorio, los lípidos se cargan en la CD1d disueltos en **detergentes**, y un grupo de investigadores quiso saber si los propios detergentes se unen a la proteína o la desestabilizan. El complejo hCD1d/β2m tiene **16 Trp**, 8 de ellos en el surco (figura 1A).

Primero midieron la **fluorescencia intrínseca del Trp** (excitación a **285 nm**, emisión de 300 a 500 nm) de hCD1d 100 nM con concentraciones crecientes de cada detergente, después de incubar toda la noche a 37 °C. La figura 1B representa (F − F₀)/F₀ frente a la concentración de detergente. La línea de puntos vertical marca la **CMC** de cada detergente, y la curva roja es el ajuste a una isoterma de unión, con la K<sub>D</sub> que sale.
</div>

[[IMG img/emm03/pr3_cd1d_itf.jpg 62% fija]]
<p class="cap">Figura 1 del ejercicio. Original: Miles, Finn y McShan (2026) <i>Protein Sci.</i> 35, e70417, fig. 2 (CC BY). Estructura de la CD1d del PDB 1ZT4 con los Trp en rosa.</p>

**1.1.** Describa brevemente el fundamento de la técnica de la figura 1B. ¿Por qué se excita a 285 nm? ¿Por qué la señal puede **subir** con unos detergentes y **bajar** con otros? **(0,5 puntos)**

**1.2.** Interprete la figura 1B. ¿Qué detergentes parecen unirse a la proteína y cuáles no? Compare cada K<sub>D</sub> con la CMC del detergente: ¿se une el detergente como **monómero** o como **micela**? Comente el caso del **LDAO**. **(1 punto)**

<div class="enun" markdown="1">
Para comprobarlo, midieron la estabilidad térmica de hCD1d 1 µM con cada detergente (0 a 1000 µM) por **nanoDSF**. La figura 2 representa la derivada del cociente de fluorescencia F₃₅₀/F₃₃₀ frente a la temperatura, y ΔT<sub>m</sub> es el cambio de T<sub>m</sub> con 1000 µM de detergente. La T<sub>m</sub> de la proteína sola es de unos **66 °C**. Una tercera técnica (MST, termoforesis), que no se basa en el Trp, dio para el **SDS** una K<sub>D</sub> mayor de 10 000 µM, es decir, sin unión detectable.
</div>

[[IMG img/emm03/pr3_cd1d_dsf.jpg 66% fija]]
<p class="cap">Figura 2 del ejercicio. Original: Miles <i>et al.</i> (2026), fig. 4 (CC BY).</p>

**1.3.** Describa el fundamento del nanoDSF e interprete la figura 2. Con estos datos, ¿son **consistentes** las K<sub>D</sub> de la figura 1B con una unión real al surco? Razone en particular el caso del **SDS**. **(0,75 puntos)**

**1.4.** Dibuje un **esquema** de lo que le ocurre a la hCD1d al aumentar la concentración de un detergente como el CTAB, con su **pie de figura**. **(0,5 puntos)**

**1.5.** En la tabla 1 del paper, la K<sub>D</sub> del **DDM** medida por fluorescencia es de **51,4 ± 12,5 µM**, y su CMC es de 170 µM. Compárela con la de la figura 1B. ¿Cuál de los dos valores es más creíble? **(0,25 puntos)**

*Paper:* Miles, U. Z., Finn, M. G. y McShan, A. C. (2026) «Detergents alter the stability and lipid binding properties of the CD1d immunoreceptor». *Protein Sci.* 35, e70417. DOI 10.1002/pro.70417.

##### P2 · SRSF1 y ARN: FRET de molécula única (copia la forma de la pregunta de protimosina α e histona H1)

<div class="enun" markdown="1">
**SRSF1** es una proteína del *splicing* que se une al ARN. Tiene dos dominios plegados de unión a ARN (**RRM1 y RRM2**, que reconocen las secuencias CA y GGA) y un dominio **desordenado** muy rico en Arg y Ser, el **dominio RS** (carga neta **+19**). Cuando la quinasa SRPK1 fosforila las serinas del dominio RS, la proteína pasa a tener carga neta **negativa** (pSRSF1).

Un grupo de investigadores marcó un ARN de cadena sencilla de 33 nucleótidos con las dianas CA y GGA (rU33<sup>CA/GGA</sup>) con un **donador (Cy3B) en el extremo 5′** y un **aceptor (CF660R) en el 3′**, y midió el **FRET de molécula única** del ARN a **50 pM**, solo y con distintas construcciones de la proteína (fuerza iónica 0,2 M). Figura 1: **(c)** histogramas de eficiencia de transferencia (E) del ARN solo y con RRM12, con el dominio RS, con SRSF1 completa y con pSRSF1 (los asteriscos marcan poblaciones de agregados, identificadas por FCS en los recuadros); **(d)** fracción de ARN unido frente a la concentración de SRSF1, con los histogramas de la valoración en el recuadro; **(e)** K<sub>D</sub> de cada construcción con tres ARN; **(f)** K<sub>D</sub> del dominio RS frente a la longitud del ARN.
</div>

[[IMG img/emm03/pr3_srsf1_a.jpg 88% fija]]
<p class="cap">Figura 1 del ejercicio. Original: Synakewicz <i>et al.</i> (2026) <i>Nat. Commun.</i> 17, 11278, fig. 1c–f (CC BY).</p>

**2.1.** Describa el fundamento del FRET de molécula única. ¿Qué requisitos tiene que cumplir la muestra y por qué se mide a una concentración tan baja (50 pM)? ¿Qué controles haría? **(0,75 puntos)**

**2.2.** Interprete la figura 1c. ¿Qué le pasa a la **conformación del ARN** al unirse cada construcción? ¿Por qué el dominio RS compacta el ARN y la pSRSF1 no? **(1 punto)**

**2.3.** Explique cómo se obtiene la fracción unida de la figura 1d a partir de los histogramas, y qué significa la K<sub>D</sub> que dan. ¿Podría medir esta K<sub>D</sub> por ITC? **(0,75 puntos)**

<div class="enun" markdown="1">
Para ver el papel de la carga, prepararon péptidos del dominio RS con distinta carga neta, cambiando serinas por **glutamato** o **fosfoserina**. La figura 2 muestra **(b)** el cambio de eficiencia de transferencia del ARN al unirse cada péptido y **(c)** la K<sub>D</sub> aparente (escala logarítmica) frente a la carga neta del dominio RS.
</div>

[[IMG img/emm03/pr3_srsf1_b.jpg 88% fija]]
<p class="cap">Figura 2 del ejercicio. Original: Synakewicz <i>et al.</i> (2026), fig. 2b–c (CC BY).</p>

**2.4.** Interprete la figura 2. ¿Qué tipo de interacción domina la unión del dominio RS al ARN? ¿Qué esperaría que pasara con la K<sub>D</sub> si se midiera a fuerza iónica 0,5 M? **(0,5 puntos)**

**2.5.** Proponga otra técnica para validar la K<sub>D</sub> y diga qué información adicional daría. **(0,5 puntos)**

*Paper:* Synakewicz, M. *et al.* (2026) «Phosphorylation tunes electrostatically driven protein-RNA interactions». *Nat. Commun.* 17, 11278. DOI 10.1038/s41467-026-77886-2.

##### P3 · VP6 de rotavirus: CD y fluorescencia al calentar no dan lo mismo (copia la forma de VIOQUE_3 ejercicio 7 y Diciembre 2019, pregunta 2)

<div class="enun" markdown="1">
La **VP6** forma la capa intermedia de la cápside del rotavirus. Un grupo de investigadores expresó en *E. coli* su **dominio de cabeza (VP6H)**, que tiene sobre todo **lámina β** (46 % según el espectro de CD), y estudió su desplegamiento térmico. Calentaron una disolución 10 µM de 20 a 90 °C y siguieron a la vez: la **elipticidad a 218 nm**; la **fluorescencia del Trp** a 340 nm (máximo de la proteína plegada) y a 355 nm (máximo de la desplegada); la **luz a 295 nm** que llega al detector de fluorescencia (la longitud de onda de excitación); y el **voltaje (HV)** del fotomultiplicador del aparato de CD. Figura: **(A)** espectros de CD y **(B)** de fluorescencia a 20 °C, a 90 °C, al volver a enfriar a 20 °C y tras una noche a 4 °C; **(C)** elipticidad a 218 nm y fluorescencia a 340 y 355 nm frente a T; **(D)** HV a 218 nm y señal a 295 nm frente a T.
</div>

[[IMG img/emm03/pr3_vp6.jpg 80% fija]]
<p class="cap">Figura del ejercicio. Original: Strachan, Mashapa y Gildenhuys (2024) <i>Biosci. Rep.</i> 44, BSR20232178, fig. 3A–D (sin urea) (CC BY).</p>

**3.1.** ¿Qué nivel de estructura sigue cada técnica? ¿Por qué el CD se sigue a 218 nm y no a 222 nm? **(0,5 puntos)**

**3.2.** Interprete el panel C. ¿Cuántas transiciones ve el CD y a qué temperaturas? ¿Por qué la fluorescencia no da una curva sigmoidea? ¿Es un desplegamiento de **dos estados**? **(1 punto)**

**3.3.** ¿Qué miden en realidad la señal a 295 nm y el HV del panel D? ¿Qué le pasa a la muestra y desde qué temperatura? ¿Por qué la señal a 295 nm **baja** por encima de 70 °C? **(0,75 puntos)**

**3.4.** Con los paneles A y B, ¿es reversible el desplegamiento? ¿Qué le ha pasado al entorno del Trp? ¿Se pueden sacar T<sub>m</sub> y ΔH termodinámicas de estos datos? **(0,5 puntos)**

**3.5.** Proponga un experimento para confirmar lo que ocurre en el panel D. **(0,25 puntos)**

*Paper:* Strachan, Mashapa y Gildenhuys (2024) «Spectroscopic analysis of the bacterially expressed head domain of rotavirus VP6». *Biosci. Rep.* 44, BSR20232178. DOI 10.1042/BSR20232178.

##### P4 · BSA y eupatorina: apagamiento, FRET y CD

<div class="enun" markdown="1">
La **seroalbúmina bovina (BSA)** transporta fármacos en la sangre. Tiene **2 Trp** (Trp134, en la superficie, y Trp213, en un bolsillo hidrofóbico), **20 Tyr** y **17 puentes disulfuro**. La **eupatorina** es un flavonoide que absorbe a 220 y 340 nm. Un grupo de investigadores excitó a **280 nm** una disolución de BSA **3,0 × 10⁻⁷ M** y fue añadiendo eupatorina. Figura: **(A)** espectros de emisión de la BSA sola (a) y con eupatorina de 2 a 16 × 10⁻⁷ M (b→i); (j) es la eupatorina sola. **(B)** Representación de Stern-Volmer a 288, 298 y 308 K; las pendientes (K<sub>SV</sub>) son 7,60, 6,63 y 6,21 × 10⁵ M⁻¹. **(C)** Emisión de la BSA (a) y absorción de la eupatorina (b); con este solapamiento calculan **R₀ = 1,56 nm** y una distancia Trp–eupatorina **r = 1,64 nm**. **(D)** CD en el UV lejano con relaciones eupatorina : BSA de 0:1, 1:1, 4:1 y 8:1; el porcentaje de hélice baja de 56,5 % a 44,2 %. Los autores corrigen el filtro interno con F<sub>cor</sub> = F<sub>obs</sub> · exp[(A<sub>ex</sub> + A<sub>em</sub>)/2] y escriben que las bandas de 208 y 222 nm «se deben a la transición n→π* del enlace peptídico».
</div>

[[IMG img/emm03/pr3_bsa.jpg 86% fija]]
<p class="cap">Figura del ejercicio. Originales: Xu <i>et al.</i> (2013) <i>Int. J. Mol. Sci.</i> 14, 14185, figs. 2, 3, 7 y 9 (CC BY). Es el paper que cita la diapositiva T3 p. 10.</p>

**4.1.** ¿Qué residuos emiten al excitar a 280 nm? ¿Qué cambiaría para ver solo el Trp? ¿Por qué se trabaja con una concentración de BSA tan baja? **(0,5 puntos)**

**4.2.** Interprete los paneles A y B. Calcule k<sub>q</sub> (τ₀ ≈ 10⁻⁸ s) y decida si el apagamiento es **estático o dinámico**. ¿Qué indica la variación de K<sub>SV</sub> con la temperatura? **(1 punto)**

**4.3.** Indique las condiciones para que haya FRET, calcule la eficiencia con los datos del panel C y comente la limitación de dar «una distancia» en una proteína con dos Trp. **(0,75 puntos)**

**4.4.** Interprete el panel D. Corrija la frase de los autores sobre las bandas de 208 y 222 nm. **(0,5 puntos)**

**4.5.** Revise la fórmula de corrección del filtro interno que usan los autores. **(0,25 puntos)**

*Paper:* Xu, H. *et al.* (2013) «Characterization of the interaction between eupatorin and bovine serum albumin by spectroscopic and molecular modeling methods». *Int. J. Mol. Sci.* 14, 14185–14203. DOI 10.3390/ijms140714185.

##### P5 · Citocromo c acetilado: CD en el UV lejano y en el visible (grupo de Sevilla)

<div class="enun" markdown="1">
El **citocromo c (Cc)** es una hemoproteína pequeña (≈ 12 kDa, sobre todo hélice α) cuyo hierro está coordinado por la **His18** y la **Met80**. Un grupo de investigadores de Sevilla quiso saber cómo afecta la **acetilación de lisinas** a su estructura y preparó mutantes que la imitan: **K8A, K8Q, K53A y K53Q** (la Gln imita a la lisina acetilada, porque es neutra y de tamaño parecido). La figura muestra el CD de la forma oxidada en **(A)** el UV lejano (185–250 nm) y **(B)** el UV cercano y el visible (300–500 nm). En la tabla están las T<sub>m</sub> que obtuvieron calentando de 10 a 105 °C y siguiendo el CD en las dos regiones y la fluorescencia del **Trp59**, que está a pocos Å del hemo. Los autores concluyen que las mutaciones tienen «un efecto despreciable sobre el entorno del hemo».
</div>

[[IMG img/emm03/pr3_cyc_cd.jpg 74% fija]]
<p class="cap">Figura del ejercicio. Original: Márquez <i>et al.</i> (2021) <i>FEBS Open Bio</i> 11, 3304, fig. 4 (CC BY).</p>

| T<sub>m</sub> (°C) | CD 185–250 nm | CD 300–600 nm | Fluorescencia del Trp59 |
|---|---|---|---|
| Silvestre | 55,5 / 87,1 | 62,4 / 87,4 | 48,6 / 58,2 / 93,4 |
| K8A | 52,5 / 86,5 | **28,5** / 56,1 / 84,1 | 53,2 / 88,4 |
| K8Q | 53,2 / 88,2 | **29,1** / 69,1 / 87,8 | 51,2 / 90,1 |
| K53A | 57,7 / 82,1 | 49,0 / 83,5 | 52,4 / 88,8 |
| K53Q | 55,7 / 87,8 | 53,6 / 87,0 | 57,6 / 92,5 |

**5.1.** ¿Qué información da el CD en cada región de la figura? ¿Por qué el hemo, que no es quiral, da señal de CD? **(0,5 puntos)**

**5.2.** Interprete el panel A. ¿Cambia la estructura secundaria en los mutantes? ¿Qué precaución hay que tener antes de decir que el K8Q tiene «más hélice»? **(0,5 puntos)**

**5.3.** Interprete el panel B y relaciónelo con la tabla. ¿Está de acuerdo con la conclusión de los autores sobre el entorno del hemo? **(0,75 puntos)**

**5.4.** Con la tabla, ¿se despliega el silvestre en un proceso de dos estados? ¿Qué se pierde antes? Explique por qué la fluorescencia del Trp59 **sube** en las primeras transiciones y **baja** al final. **(0,75 puntos)**

*Paper:* Márquez, I., Pérez-Mejías, G., Guerra-Castellano, A., Olloqui-Sariego, J. L., Andreu, R., Calvente, J. J., De la Rosa, M. A. y Díaz-Moreno, I. (2021) «Structural and functional insights into lysine acetylation of cytochrome c using mimetic point mutants». *FEBS Open Bio* 11, 3304–3323. DOI 10.1002/2211-5463.13284.

##### P6 · Hemoglobina y peroxinitrito: fluorescencia, IR y dispersión de luz (copia la forma de Diciembre 2019, pregunta 2: técnicas que no cuadran)

<div class="enun" markdown="1">
El **peroxinitrito** (PN) es un oxidante que se forma en la inflamación y que modifica Tyr, Trp, Cys y Met. Un grupo de investigadores trató **hemoglobina humana** (Hb, un tetrámero α₂β₂ de 64 kDa, casi toda **hélice α**, con un **hemo** por cadena) con PN 5–100 µM. Figura 1: **(a)** emisión de fluorescencia de Hb **15 µM** excitada a 285 nm; **(b)** los mismos espectros normalizados; **(c)** intensidad a 350 nm; **(d)** espectro de absorción. Figura 2: deconvolución en gaussianas de la banda **amida I** del espectro de **FTIR**. Con las áreas, los autores dan para la Hb nativa **66 % de hélice α, 25 % de lámina β y 9 % de giros**, y para la Hb con PN 100 µM, **9 % de hélice y 71 % de lámina**. Por **DLS**, la Hb nativa tiene un diámetro hidrodinámico (Z-average) de **148–150 nm** con PDI 0,28–0,35, que sube a 178–235 nm con PN 100 µM.
</div>

[[IMG img/emm03/pr3_hb_fluo.jpg 68% fija]]
<p class="cap">Figura 1 del ejercicio. Original: Basha <i>et al.</i> (2026) <i>Protein Sci.</i> 35, e70762, fig. 1a–d (CC BY).</p>

[[IMG img/emm03/pr3_hb_ftir.jpg 80% fija]]
<p class="cap">Figura 2 del ejercicio. Original: Basha <i>et al.</i> (2026), fig. 4 (CC BY).</p>

**6.1.** Interprete la figura 1. ¿A qué se debe la emisión a 350 nm y por qué baja con el PN? ¿Por qué, en la Hb, esta emisión es débil incluso en la proteína nativa? **(0,75 puntos)**

**6.2.** ¿Qué problema tiene medir la fluorescencia de la Hb a 15 µM? Use la figura 1d. **(0,5 puntos)**

**6.3.** Describa el fundamento del análisis de la banda amida I e interprete la figura 2. **(0,75 puntos)**

**6.4.** Señale al menos **tres datos** del enunciado o de las figuras que no son consistentes con lo que se sabe de la Hb o entre sí. **(1 punto)**

*Paper:* Basha *et al.* (2026) «Peroxynitrite-induced structural remodeling and aggregation of hemoglobin under nitroxidative stress». *Protein Sci.* 35, e70762. DOI 10.1002/pro.70762.

##### P7 · Fibras de insulina por infrarrojo

<div class="enun" markdown="1">
Varios laboratorios europeos prepararon **fibras amiloides de insulina bovina** a partir del mismo lote (20 h a 65 °C) y compararon sus resultados. Para el **ATR-FTIR** se deposita una gota de muestra en el cristal de diamante y **se seca con nitrógeno**. Figura: **(a)** espectros de las disoluciones nativas y de las fibras de dos laboratorios (sitios 1 y 5); **(b)** su **segunda derivada** en la región 1600–1700 cm⁻¹.
</div>

[[IMG img/emm03/pr3_ins_ir.jpg 64% fija]]
<p class="cap">Figura del ejercicio. Original: Nyström <i>et al.</i> (2026) <i>Eur. Biophys. J.</i> 55, 439, fig. 12 (CC BY).</p>

**7.1.** ¿Qué vibraciones dan las bandas de 1650 y 1540 cm⁻¹? ¿Por qué se usa la primera para la estructura secundaria? **(0,5 puntos)**

**7.2.** Interprete la figura: asigne las bandas de 1654 y 1636 cm⁻¹. ¿Qué ha pasado al incubar? ¿Son iguales las fibras de los dos laboratorios? **(0,75 puntos)**

**7.3.** ¿Para qué sirve la segunda derivada? ¿Cómo evitan el problema del agua y qué otra solución hay? **(0,5 puntos)**

**7.4.** ¿Por qué el IR funciona mejor que el CD para estudiar fibras? **(0,25 puntos)**

*Paper:* Nyström, S. *et al.* (2026) «Standardization of cross-site biophysical studies of bovine insulin amyloids is challenged by structural polymorphism». *Eur. Biophys. J.* 55, 439. DOI 10.1007/s00249-025-01811-6.


##### P8 · Plastocianinas: CD y fluorescencia al calentar (grupo de tu profesor; copia la forma de VIOQUE_3 ejercicio 7)

<div class="enun" markdown="1">
**Olloqui-Sariego, J. L., Márquez, I., Frutos-Beltrán, E., Díaz-Moreno, I., De la Rosa, M. A., Calvente, J. J., Andreu, R. y Díaz-Quintana, A. (2018) «Key role of the local hydrophobicity in the east patch of plastocyanins on their thermal stability and redox properties». *ACS Omega* 3, 3686–3696.** (Es un paper de tu profesor. ⚠️ Su licencia no es CC BY, así que la figura va redibujada con sus números reales.)

La **plastocianina (Pc)** es una proteína **β** pequeña con un **cobre** que pasa de Cu²⁺ (oxidada, **azul**) a Cu⁺ (reducida, incolora). Se comparan la Pc de una cianobacteria **mesófila** (*Synechocystis*, Syn-Pc), su mutante **V48I** (Val→Ile en el «parche este», al lado del cobre) y la de una **termófila** (*Phormidium*, Pho-Pc). Se calienta de 25 a 95 °C siguiendo el **CD a 219 nm** y la **fluorescencia del Trp31** (excitando a 275 nm, emisión a 350 nm). El Trp31 está en un bolsillo hidrofóbico tapado por el parche este. La concentración se mide con A₂₈₀ y con A₅₉₇ (ε₅₉₇ = 4500 M⁻¹ cm⁻¹ para el cobre azul oxidado).
</div>

[[IMG img/emm03/t3_pc.jpg 100%]]
<p class="cap">Curvas calculadas con el modelo de dos estados a partir de las T<sub>m</sub> y ΔH reales de la Tabla 1 de Olloqui-Sariego <i>et al.</i> 2018 (su figura 2 muestra los datos medidos).</p>

| T<sub>m</sub> (°C) | Syn-Pc silvestre | Syn-Pc V48I | Pho-Pc |
|---|---|---|---|
| Fluorescencia, oxidada | 59,8 | 67,1 | 81,8 |
| Fluorescencia, reducida | 68,5 | 68,7 | 75,7 |
| CD 219 nm, oxidada | 63,1 | 67,0 | 74,6 |
| CD 219 nm, reducida | 72,0 | 73,8 | 73,9 |
| CD 219 nm, apoproteína | 43,4 | 44,1 | 49,3 |

**8.1.** ¿Qué parte de la proteína «ve» cada técnica? ¿Por qué el CD se mide a 219 nm y no a 222 nm? **(0,5 puntos)**

**8.2.** ¿Por qué la T<sub>m</sub> de la misma muestra no coincide siempre por CD y por fluorescencia? Pon un ejemplo de la tabla. **(0,5 puntos)**

**8.3.** Compara la holoproteína con la **apoproteína** (sin cobre). ¿Qué aporta el cobre a la estabilidad? **(0,5 puntos)**

**8.4.** ¿Qué hace la mutación V48I? Compárala con la apoproteína. ¿Dónde actúa la mutación? **(0,75 puntos)**

**8.5.** ¿Para qué sirve medir A₅₉₇? ¿Por qué no sirve para la forma reducida? Si una Pc oxidada da A₅₉₇ = 0,18 en 1 cm, ¿qué concentración tiene? **(0,5 puntos)**

**8.6.** Los autores ajustan las curvas a un modelo de **dos estados**. ¿Qué condición hay que comprobar antes de hacerlo? **(0,25 puntos)**


##### P9 · Homeodominio Engrailed L16A: plegarlo con sal (copia la forma de la pregunta de protimosina α: CD frente a fuerza iónica)

<div class="enun" markdown="1">
**Religa, T. L., Markson, J. S., Mayor, U., Freund, S. M. V. y Fersht, A. R. (2005) «Solution structure of a protein denatured state and folding intermediate». *Nature* 437, 1053–1056.** (⚠️ No es de acceso abierto: figura redibujada.)

El homeodominio de Engrailed (En-HD) tiene **tres hélices**. El mutante **L16A** (Leu16→Ala, en el núcleo hidrofóbico) está **desplegado a fuerza iónica fisiológica** (≈ 145 mM), pero **se pliega al añadir NaCl**: está plegado en más del 98 % a 3,5 M. Los autores siguen el CD a 222 nm y la fluorescencia del Trp frente al logaritmo de la concentración de sal.
</div>

[[IMG img/emmP1/p1_enh_sal.jpg 92%]]
<p class="cap">Esquema de la fig. 3d de Religa <i>et al.</i> 2005: transición cooperativa con punto medio ≈ 1 M de NaCl, ≈ 10 % plegada a 0,5 M y ≈ 98 % a 3,5 M. Los puntos concretos son ilustrativos.</p>

**9.1.** ¿Qué mide cada panel? ¿Qué cambia en la proteína para que suba la señal del CD a 222 nm y para que cambie la fluorescencia del Trp? **(0,5 puntos)**

**9.2.** Las dos curvas son casi iguales y tienen el mismo punto medio. ¿Qué significa? **(0,5 puntos)**

**9.3.** ¿Por qué la sal estabiliza esta proteína? (Pista: el homeodominio es muy básico, porque se une al DNA.) **(0,5 puntos)**

**9.4.** El paper dice que el estado «desplegado» a baja sal es en realidad un **intermediario con hélices**. ¿Cómo lo verías en un **espectro** de CD completo a 0,1 M de NaCl? ¿Qué le pasa entonces a la idea de «0 = desplegada» del eje Y? **(0,75 puntos)**

**9.5.** ¿Qué técnica de otro tema usarías para ver la estructura de ese estado? (Es la que usaron los autores.) **(0,25 puntos)**


# 11.Soluciones de los ejercicios propuestos

Cada apartado lleva una **«Respuesta de 10»**, escrita como la pondrías en el examen. Lo que no sale ni en las diapositivas ni en el paper va marcado con ⚠️.

**P1 · CD1d y detergentes**

**1.1. Respuesta de 10:** Es **fluorescencia intrínseca del Trp**. El Trp absorbe hacia 280 nm y emite entre 330 y 350 nm. Su emisión depende mucho del **entorno**: en un sitio hidrofóbico y enterrado emite más y hacia 330 nm; expuesto al agua emite menos y hacia 350 nm; y la apagan los grupos cercanos (*quenchers*). Se excita a **285 nm** para excitar sobre todo el Trp (a 295 nm sería solo el Trp, sin la Tyr). Como **8 de los 16 Trp** están en el surco, cualquier cosa que se meta en el surco o cambie su conformación modifica la señal. La señal puede **bajar** si el ligando apaga los Trp (empaquetamiento hidrofóbico o un grupo *quencher*) o si la proteína se despliega y los Trp quedan en agua, y puede **subir** si el ligando provoca un cambio conformacional que aleja a los Trp de sus apagadores naturales. Por eso se representa (F − F₀)/F₀, que puede ser positivo o negativo.

**1.2. Respuesta de 10:** Dan una curva de unión con **saturación** el **Tween 20** (K<sub>D</sub> 4,9 µM), el **Tween 80** (4,6 µM), el **Brij-35** (8,4 µM), el **DDM**, el **CTAB** (41,5 µM) y el **SDS** (35,5 µM, con la señal **bajando**). No cambian, o lo hacen al azar, el **desoxicolato**, el **CHAPS** y el **ODG**: no se unen, o su unión no cambia los Trp. En casi todos los que se unen, la K<sub>D</sub> está **por debajo de la CMC** (Tween 20: 4,9 frente a 59 µM; Brij-35: 8,4 frente a 91 µM; CTAB: 41,5 frente a 920 µM): la curva se completa antes de que existan micelas, así que lo que se une son **monómeros** del detergente, probablemente al surco hidrofóbico donde iría la cola del lípido. En el Tween 80 la K<sub>D</sub> (4,6 µM) y la CMC (12 µM) están muy cerca y no se puede descartar del todo la contribución de micelas. El **LDAO** no cambia nada hasta llegar a su **CMC** (≈ 1000 µM), y entonces la señal sube de golpe: no hay unión de monómeros, sino un efecto de las **micelas**, que perturban o empiezan a desnaturalizar la proteína. Su K<sub>D</sub> «> 10 000 µM» no es una afinidad real. Además, las barras de error del SDS son enormes (35,5 ± 22,6 µM).

**1.3. Respuesta de 10:** El **nanoDSF** sigue la fluorescencia del Trp mientras se calienta, midiendo a la vez a **330 y 350 nm**. Al desplegarse, los Trp pasan al agua y su emisión se desplaza al **rojo**, así que el cociente **F₃₅₀/F₃₃₀ sube**. El máximo de su **derivada** frente a T marca la **T<sub>m</sub>**. No hace falta marcar la proteína. En la figura 2, la proteína sola funde a ≈ 66 °C (curva verde). Casi todos los detergentes **desplazan el pico hacia la izquierda**: bajan la T<sub>m</sub> entre **8 y 14 °C** (CTAB −14,2; LDAO −13,4; SDS −13,1; DDM −12,4; Brij-35 −11,4; desoxicolato −10,0; Tween 80 −9,7; Tween 20 −8,3 °C). Con CTAB, SDS y LDAO el pico además se **aplana y se ensancha**: con mucho detergente, parte de la proteína ya está desplegada al empezar. Solo el **CHAPS** y el **ODG** casi no la afectan (−1,3 y −0,8 °C).

Por tanto, un cambio en la fluorescencia del Trp **no demuestra una unión al surco**: puede ser que el detergente esté **desestabilizando o desplegando** la proteína. En el **SDS** las tres técnicas no cuadran como unión: la fluorescencia da una «K<sub>D</sub>» de 35 µM, pero la MST, que no depende del Trp, no ve unión, y el nanoDSF muestra una desestabilización de 13 °C. Lo más coherente es que el SDS, un detergente **aniónico y desnaturalizante**, **despliega parcialmente** la CD1d, y la bajada de fluorescencia es la exposición de los Trp. En el Tween 20, el Tween 80 o el Brij-35, en cambio, la MST sí da K<sub>D</sub> parecidas (1,8, 3,2 y 1,7 µM), así que su unión es real, aunque también desestabilicen. El **desoxicolato** es el caso contrario: no cambia la fluorescencia a 25 °C, pero baja la T<sub>m</sub> 10 °C.

**1.4. Respuesta de 10:** Un esquema con tres viñetas, de izquierda a derecha y con [CTAB] creciente:

1. **[CTAB] < K<sub>D</sub>:** CD1d/β2m nativa, con el surco vacío y los Trp del surco dibujados como estrellas.
2. **K<sub>D</sub> < [CTAB] < CMC:** monómeros de CTAB (cabeza + y cola larga) con la cola metida en el surco. Cambia la fluorescencia de los Trp y la proteína es menos estable (T<sub>m</sub> más baja).
3. **[CTAB] > CMC (920 µM):** micelas en la disolución y la proteína parcialmente desplegada, recubierta de detergente.

*Pie de figura:* «Esquema de la interacción de la hCD1d con el CTAB. A concentraciones por debajo de la CMC, los monómeros de detergente ocupan el surco hidrofóbico de unión de lípidos (K<sub>D</sub> ≈ 40 µM por fluorescencia del Trp) y desestabilizan la proteína (ΔT<sub>m</sub> ≈ −14 °C por nanoDSF). Por encima de la CMC, las micelas favorecen el desplegamiento parcial.» ⚠️ El modo de unión exacto (la cola en el surco) es una hipótesis razonable, no algo que demuestren estos datos.

**1.5. Respuesta de 10:** La figura 1B dice **251,4 ± 12,5 µM** y la tabla **51,4 ± 12,5 µM**: el error es el mismo y solo cambia un «2», así que es una **errata**. Es más creíble **51,4 µM** por tres razones: (1) en la curva de la figura, la mitad de la subida está hacia **5 × 10⁻⁵ M**, no en 2,5 × 10⁻⁴; (2) 51,4 µM está **por debajo de la CMC** (170 µM), como en los demás detergentes que se unen como monómeros, mientras que 251 µM estaría por encima, con micelas; (3) la MST da 35,3 µM, del mismo orden.

**P2 · SRSF1 y ARN**

**2.1. Respuesta de 10:** El **FRET** es una transferencia de energía **no radiativa** entre un fluoróforo **donador** excitado y un **aceptor** cercano, con eficiencia E = 1/[1 + (r/R₀)⁶]. Es muy sensible a distancias entre 0,5 y 1,5 veces R₀ (unos 3–8 nm): es una «regla» molecular. En el **FRET de molécula única**, la disolución es tan diluida que por el volumen de enfoque de un microscopio confocal (≈ 1 fL) pasa **una sola molécula cada vez**. Cada paso da un destello de fotones, y con los fotones del donador y del aceptor se calcula **la E de esa molécula**. El histograma de muchas moléculas muestra las **poblaciones** (ARN libre y unido) en lugar de un promedio. Por eso hay que trabajar a **pM**. Requisitos: el ARN tiene que llevar los dos fluoróforos en posiciones definidas (aquí, en los extremos 5′ y 3′), los fluoróforos deben ser fotoestables y **no deben alterar la unión**, y la muestra tiene que estar libre de agregados y de fluoróforo suelto. Controles: el **ARN libre**; una muestra **solo con donador** (pico a E ≈ 0 y corrección de la fuga de señal), o excitación alterna para descartar las moléculas con el aceptor fotodestruido; y comprobar con ARN sin marcar o con otra técnica que el marcaje no cambia la afinidad.

**2.2. Respuesta de 10:** El ARN libre tiene ⟨E⟩ = **0,45**. Con los **RRM12** baja a **0,41**: los extremos se separan un poco porque los dominios plegados, al unirse a CA y GGA, **rigidizan y estiran** el ARN. Con el **dominio RS** sube a **0,78**: el ARN se **compacta** mucho. El dominio RS es desordenado y tiene muchas Arg (+19), y el ARN es un polianión: al unirse, **neutralizan sus cargas** y, como los dos son flexibles, se colapsan juntos. Con **SRSF1 completa**, **0,71**: domina la compactación por el RS, algo limitada por los RRM. Con **pSRSF1**, **0,41**, igual que con los RRM12 solos: el dominio RS fosforilado ya **no es positivo** (la proteína pasa a carga neta −12) y no compacta el ARN, así que solo actúan los RRM. Los **asteriscos** son poblaciones de E baja y anchas que, por FCS, difunden más despacio (curvas desplazadas a tiempos mayores): son **agregados** u oligómeros, no el complejo 1:1.

**2.3. Respuesta de 10:** Durante la valoración, el histograma tiene **dos picos**: ARN libre (E ≈ 0,45) y unido (E ≈ 0,71). Se ven separados porque el intercambio entre libre y unido es **lento** comparado con el paso de una molécula por el foco (milisegundos). La **fracción unida** es el área del pico unido dividida por el área total. Se representa frente a [SRSF1] y se ajusta a una isoterma 1:1: la **K<sub>D</sub> = 0,48 nM** es la concentración de proteína a la que **la mitad del ARN está unido**. Como el ARN está a 50 pM, muy por debajo de la K<sub>D</sub>, la proteína libre es prácticamente la total. Es una afinidad **muy alta** (subnanomolar). Por **ITC** no se podría medir: el ITC necesita concentraciones µM para que el calor se detecte, y con una K<sub>D</sub> de 0,5 nM el parámetro c = [proteína]/K<sub>D</sub> sería de miles. La isoterma sería un **escalón**, de la que se saca n y ΔH pero no la K<sub>D</sub> (haría falta un experimento de desplazamiento).

**2.4. Respuesta de 10:** El log K<sub>D</sub> cae **linealmente** con la carga neta del dominio RS, unos **cinco órdenes de magnitud** de +3 a +20 (ΔG de −8 a −18 k<sub>B</sub>T), y los péptidos con **glutamato** y con **fosfoserina** caen en la **misma recta**. Por tanto, lo que importa es la **carga neta**, no la química del residuo: la unión es **electrostática** e inespecífica (el panel b muestra además que la compactación del ARN crece con la carga). A **fuerza iónica 0,5 M**, los iones apantallarían más las cargas, la atracción sería más débil y la **K<sub>D</sub> aumentaría** (menor afinidad). Es lo mismo que pasaba con la protimosina α y la histona H1, que también se unen por electrostática.

**2.5. Respuesta de 10:** Por ejemplo, **RMN**: un **¹H-¹⁵N HSQC** de los RRM o del dominio RS marcado con ¹⁵N, valorado con el ARN. Las **perturbaciones de desplazamiento químico** dirían **qué residuos** contactan con el ARN, y su curva frente a la concentración daría otra estimación de la afinidad (para afinidades tan altas, solo un límite). Otra opción es la **anisotropía de fluorescencia** del ARN marcado, una medida en conjunto que debería dar la misma K<sub>D</sub> si el marcaje y el método de molécula única no introducen artefactos. O el **SPR**, que daría además k<sub>on</sub> y k<sub>off</sub>.

**P3 · VP6 de rotavirus**

**3.1. Respuesta de 10:** El **CD a 218 nm** sigue la **estructura secundaria** de toda la proteína. Se mide a 218 nm porque VP6H es sobre todo **lámina β**, cuyo mínimo está hacia 216–218 nm (222 nm es la banda de la **hélice α**). La **fluorescencia del Trp** sigue la **estructura terciaria** alrededor de los Trp: si quedan expuestos al agua, la emisión baja y se desplaza al rojo (de 340 a 355 nm). La señal a 295 nm y el HV no miden estructura, sino **turbidez**.

**3.2. Respuesta de 10:** El CD a 218 nm se hace **menos negativo** en **dos etapas**: una de ≈ 44 a 60 °C, una meseta hasta ≈ 68 °C y otra caída rápida de 68 a 79 °C. Dos transiciones con una meseta indican un **intermediario**. La fluorescencia a 340 y 355 nm **baja de forma lineal** en todo el intervalo, sin escalones. Es porque **la intensidad de fluorescencia baja con la temperatura en cualquier proteína**, aunque no se despliegue (más choques y más desactivación no radiativa). Por eso la intensidad a una sola longitud de onda es mala sonda: habría que usar el **cociente 355/340** o el λ<sub>máx</sub>, como el nanoDSF. Además, la luz dispersada por los agregados contamina la señal. Con dos transiciones por CD y una fluorescencia que no coincide, **no es un proceso de dos estados**.

**3.3. Respuesta de 10:** La señal a **295 nm** en el detector de fluorescencia es **luz de excitación dispersada** (dispersión Rayleigh): solo llega al detector si hay **partículas grandes**. El **HV** es el voltaje que el fotomultiplicador del CD necesita para mantener la señal: **sube cuando llega menos luz**, porque la muestra absorbe o dispersa más. Las dos dicen lo mismo: la proteína **agrega** a partir de ≈ **50 °C**, con un máximo de dispersión entre 60 y 68 °C que **coincide con el intermediario** del CD, y el HV sigue subiendo hasta 90 °C. Por encima de 70 °C la señal a 295 nm **baja** porque los agregados se hacen tan grandes que **precipitan** y salen del haz (la dispersión que se mide en ángulo disminuye), mientras que la muestra sigue siendo más turbia (HV alto).

**3.4. Respuesta de 10:** **No es reversible**. Al volver a enfriar a 20 °C, e incluso tras una noche a 4 °C, el espectro de CD no recupera el de la proteína nativa: se queda con un mínimo poco profundo y desplazado, y el de 4 °C incluso pierde más. La fluorescencia tampoco se recupera: se queda en unos dos tercios de la intensidad y con el **máximo desplazado al rojo** (de ≈ 340 a ≈ 347 nm), es decir, con los Trp **más expuestos al agua**. Como el proceso es irreversible y hay agregación, **no hay equilibrio**: las temperaturas de transición son solo **aparentes** y no se pueden sacar T<sub>m</sub> ni ΔH termodinámicas con un modelo de dos estados.

**3.5. Respuesta de 10:** **DLS** a temperaturas crecientes (Tema 2): el radio hidrodinámico debería pasar de unos nm a cientos de nm a partir de 50 °C. También se puede repetir el experimento a **varias concentraciones**: si la segunda transición es agregación, se desplazará con la concentración. Otra opción es la **DSC** con un segundo barrido: si el segundo barrido no muestra el pico, el proceso es irreversible.

⚠️ **Nota mía, no del paper:** una elipticidad de ≈ −3400 deg cm² dmol⁻¹ a 218 nm es **muy pequeña** para una proteína con un 46 % de lámina β (lo normal serían varios miles más). Puede indicar un error en la concentración o en la conversión a elipticidad por residuo, o parte de la proteína agregada desde el principio.


**P4 · BSA y eupatorina**

**4.1. Respuesta de 10:** A 280 nm absorben **el Trp y la Tyr**, pero casi toda la emisión es del **Trp**: la Tyr le pasa su energía por FRET. Para ver **solo el Trp**, se excita a **295 nm**, donde la Tyr ya no absorbe. Con los valores de Pace, ε₂₈₀ = 2 × 5500 + 20 × 1490 + 17 × 125 = 11 000 + 29 800 + 2125 = **42 925 M⁻¹ cm⁻¹** (el valor de tablas que se suele usar es 43 824, casi igual). A 1,0 × 10⁻⁵ M: A₂₈₀ = 42 925 × 1,0 × 10⁻⁵ = **0,43**. A 3,0 × 10⁻⁷ M: A₂₈₀ = **0,013**.  Se trabaja a una concentración tan baja porque **conviene para que la propia proteína **no absorba la luz de excitación** antes de que llegue al centro de la cubeta (filtro interno de la proteína): por encima de A ≈ 0,05–0,1, la fluorescencia deja de ser proporcional a la concentración.

**4.2. Respuesta de 10:** La **intensidad baja** de forma regular al añadir eupatorina: hay **apagamiento** (*quenching*). El **λ<sub>máx</sub> no se mueve**: el Trp **no cambia de polaridad** (no se expone al agua ni se entierra más). La eupatorina le roba energía sin desplegar la proteína alrededor del Trp. Los autores lo confirman con espectros sincrónicos (Δλ = 15 y 60 nm), en los que tampoco se mueve el máximo.

k<sub>q</sub> = K<sub>SV</sub> / τ₀ = 7,60 × 10⁵ / 10⁻⁸ = **7,6 × 10¹³ M⁻¹ s⁻¹**, unas **4000 veces más** que el límite de difusión. Ninguna molécula puede chocar tan deprisa, así que el apagamiento **no es por choques**: es **estático**, porque se forma un **complejo** BSA–eupatorina que no emite. Lo confirma la temperatura: en el apagamiento **dinámico**, al calentar hay más choques y K<sub>SV</sub> **sube**; en el **estático**, el complejo se deshace un poco al calentar y K<sub>SV</sub> **baja** (7,60 → 6,63 → 6,21). Es lo que se ve. La emisión propia de la eupatorina (j) es despreciable.

**4.3. Respuesta de 10:** Un **donador fluorescente** (el Trp), un **solapamiento** entre la emisión del donador y la absorción del aceptor (la integral **J**, que es lo que muestra el panel C), y una **distancia corta**, menor de unos 8–10 nm. E = R₀⁶ / (R₀⁶ + r⁶) = 1 / [1 + (1,64/1,56)⁶] = 1 / (1 + 1,35) = **0,43**. Es decir, un **43 %**: la fluorescencia del Trp bajaría a algo más de la mitad solo por la transferencia de energía. Como r ≈ R₀, E ≈ 0,5: es la zona donde el FRET es más sensible a la distancia.

Con dos Trp, la señal es la **suma** de los dos. La «distancia» que sale es un promedio que solo tiene sentido si uno de los dos domina. Los autores suponen que es el **Trp213**, el del bolsillo hidrofóbico donde se unen los fármacos, pero no lo demuestran con estos datos (haría falta, por ejemplo, la albúmina humana, que solo tiene un Trp, o un mutante). ⚠️ Además, un R₀ de 1,56 nm es muy pequeño para una pareja Trp–flavonoide; los números hay que tomarlos con cautela.

**4.4. Respuesta de 10:** La **forma** no cambia (siguen los dos mínimos de **208 y 222 nm** típicos de la **hélice α**) y solo baja la **intensidad**. La proteína **sigue siendo α**, pero pierde **parte** de sus hélices: de 56,5 % a 44,2 % con 8 eupatorinas por BSA. Con relaciones 1:1 casi no cambia (54,1 %). MRE₂₀₈ (8:1) = −(44,2 × 290 + 4000) = **−16 800 deg cm² dmol⁻¹** (frente a −20 400 de la BSA sola).

La banda de **222 nm** es la **n→π*** del enlace peptídico, y la de **208 nm** es la **π→π*** (componente paralela al eje de la hélice). La π→π* perpendicular da el máximo positivo a ≈ 190 nm. ⚠️ El paper atribuye las dos a n→π*, y eso es un error.

**Conclusión, como en el examen:** La eupatorina se une a la BSA formando un **complejo** (apagamiento **estático**: k<sub>q</sub> mucho mayor que el límite difusional y K<sub>SV</sub> que baja con la temperatura), cerca del Trp213 (FRET, r ≈ 1,6 nm), sin cambiar la polaridad del entorno del Trp (λ<sub>máx</sub> fijo). Con mucho exceso de ligando, la BSA pierde algo de hélice α sin cambiar de tipo de estructura (CD).

**4.5. Respuesta de 10:** Porque la eupatorina **absorbe a 340 nm**, justo donde emite el Trp: «se come» parte de la luz emitida aunque no se una a la proteína, y eso parecería apagamiento. Hay que corregirlo. ⚠️ La fórmula habitual es F<sub>cor</sub> = F<sub>obs</sub> · **10**^[(A<sub>ex</sub> + A<sub>em</sub>)/2], porque la absorbancia es un logaritmo decimal. Los autores escriben «exp» (base e), que corrige de menos si se aplica tal cual. Con estas concentraciones tan bajas, la diferencia es pequeña.




**P5 · Citocromo c acetilado**

**5.1. Respuesta de 10:** El CD mide la diferencia de absorción entre luz circular izquierda y derecha. En el **UV lejano** (185–250 nm) absorbe el **enlace peptídico** y la señal depende de la **estructura secundaria** (hélice α: máximo a ≈ 193 nm y mínimos a 208 y 222 nm). En el **UV cercano y el visible** (300–500 nm) absorben las cadenas aromáticas y, sobre todo, el **hemo** (banda **Soret**, ≈ 400–410 nm). Esta región informa de la **estructura terciaria** y del **entorno del hemo**. El hemo es plano y no es quiral por sí mismo, pero dentro de la proteína sus transiciones se acoplan con las del entorno quiral (aromáticos, enlaces peptídicos y la orientación de sus ligandos): es un **CD inducido**. Si el bolsillo del hemo cambia, el CD de la Soret cambia.

**5.2. Respuesta de 10:** Todos los espectros tienen la **misma forma**: máximo a ≈ 193 nm y mínimos a 208 y 222 nm, típicos de la **hélice α**. Las mutaciones **no cambian el tipo de estructura** ni el plegamiento. El K8Q, y algo menos el K53A y el K53Q, dan bandas **más intensas**, pero la señal está en **mdeg**, sin normalizar. Un error del 10–20 % en la concentración da diferencias así. Para decir que hay «más hélice» habría que convertir a **elipticidad por residuo** con una concentración medida con precisión (por ejemplo, con la absorbancia de la Soret) y, aun así, el cambio sería pequeño.

**5.3. Respuesta de 10:** En la región de la Soret aparece un **doblete** (efecto Cotton): positivo a ≈ 403–405 nm y negativo a ≈ 415 nm, característico del hemo nativo con su coordinación His18/Met80. A 25 °C, todos los mutantes conservan el doblete y se parecen al silvestre. Solo el K8A tiene el mínimo de 415 nm algo más profundo, y el K53A sube por encima de 440 nm. Así que **a temperatura ambiente** la conclusión de los autores es razonable. Pero la tabla dice otra cosa sobre la **estabilidad**: los mutantes **K8A y K8Q** tienen una transición a **28,5 y 29,1 °C** que **solo aparece en el CD visible**. Su entorno del hemo empieza a cambiar **por debajo de 37 °C**, sin que cambien las hélices (el UV lejano no la ve: es un cambio **local**). El K53A también baja la primera transición del hemo de 62,4 a 49,0 °C. Por tanto, el efecto sobre el entorno del hemo **no es despreciable** en cuanto a estabilidad, aunque a 25 °C la estructura sea la misma. ⚠️ Atribuir esa transición a la Met80 sería una hipótesis, no un dato de la figura.

**5.4. Respuesta de 10:** **No es de dos estados**: cada técnica da **T<sub>m</sub> distintas** y **varias transiciones**. En el silvestre, la estructura secundaria cae a 55,5 y 87,1 °C, el entorno del hemo a 62,4 y 87,4 °C y el Trp59 a 48,6, 58,2 y 93,4 °C. Hay **intermediarios**: la proteína se despliega por partes (los autores lo explican con un modelo de cinco «*foldons*»). Lo primero que cambia es el **entorno del Trp59** (48,6 °C), antes que las hélices (55,5 °C), y queda bastante hélice hasta casi 90 °C. En la proteína nativa, el **Trp59** casi no emite porque está a pocos Å del **hemo**, que absorbe donde emite el Trp y le roba la energía por **FRET**. Cuando el bolsillo del hemo se abre y el hemo **se aleja**, el FRET disminuye y la fluorescencia **sube** (48,6 y 58,2 °C). Al final (93,4 °C), la proteína se despliega del todo, el Trp queda en **agua** y la fluorescencia **baja**. ⚠️ En la tabla 2 del paper, la columna de fluorescencia está rotulada «185–250 nm», que es la región del CD en el UV lejano: es una errata, porque la fluorescencia del Trp se excita hacia 280–295 nm y se mide entre 300 y 400 nm.

**P6 · Hemoglobina y peroxinitrito**

**6.1. Respuesta de 10:** La emisión a **350 nm** es la del **Trp** (excitando a 285 nm también absorbe la Tyr, que le pasa la energía). Baja de forma progresiva con el PN, un **37 %** con 100 µM, y el **λ<sub>máx</sub> no se mueve** (figura 1b): no hay un gran desplegamiento que exponga los Trp al agua. Lo más probable es que el PN **oxide o nitre los propios Trp** (a productos que no emiten) y altere su entorno. En la Hb, esta emisión es débil incluso en la proteína nativa porque cada cadena tiene un **hemo** que absorbe muchísimo entre 350 y 450 nm, donde emite el Trp, y está cerca: el hemo **apaga el Trp por FRET**.

**6.2. Respuesta de 10:** A **15 µM**, la Hb absorbe demasiado. ⚠️ Con un ε₂₈₀ del tetrámero del orden de 10⁵ M⁻¹ cm⁻¹ (valor de tablas, no del paper), A₂₈₅ ≈ 2: casi toda la luz de excitación se absorbe en la cara de la cubeta (**filtro interno primario**). Además, la **banda Soret** del hemo (≈ 415 nm, figura 1d) absorbe la luz emitida en la región 380–450 nm (**filtro interno secundario**). Las «depresiones» del espectro cerca de 415 y 460 nm (figura 1a–b) son probablemente esa absorción, no bandas de emisión (⚠️ es mi interpretación). Y como la muestra con PN **absorbe más** (figura 1d, curva azul), parte de la «bajada» de fluorescencia puede ser un **artefacto** de filtro interno. Habría que diluir hasta A < 0,05–0,1 o corregir con las absorbancias.

**6.3. Respuesta de 10:** La **banda amida I** (1600–1700 cm⁻¹) es sobre todo la vibración de **estiramiento del C=O** del enlace peptídico. Su frecuencia depende de los **puentes de hidrógeno** que forma el C=O, y esos dependen de la **estructura secundaria**: hélice α ≈ 1650–1658 cm⁻¹, lámina β ≈ 1620–1640 cm⁻¹ (más una banda débil hacia 1685 cm⁻¹ si es antiparalela), giros ≈ 1660–1685 cm⁻¹, desordenado ≈ 1640–1648 cm⁻¹, y **lámina β intermolecular de agregados** ≈ 1610–1625 cm⁻¹. Como las bandas se solapan, la banda se **descompone en gaussianas** y el área de cada una se toma como la fracción de esa estructura. En la Hb nativa domina la componente de **1650 cm⁻¹** (hélice α). Con PN 20 µM domina la de **1623 cm⁻¹** y con 100 µM la banda se reparte en muchas componentes de 1609 a 1714 cm⁻¹: la Hb **pierde hélice** y gana **lámina β intermolecular**, típica de **agregados**. Es coherente con el aumento de tamaño por DLS y con la unión de colorantes de amiloide (ThT, rojo Congo) que dan los autores.

**6.4. Respuesta de 10:** Algunos datos que no cuadran:

1. **Lámina β en la Hb nativa.** La Hb tiene el **plegamiento de globina**, todo α (unos 75 % de hélice) y **sin lámina β**. Asignarle un 25 % de lámina está mal: la banda de ≈ 1609 cm⁻¹ es de **cadenas laterales** (anillo de la Tyr, Arg), no de estructura secundaria, y la de 1625 cm⁻¹ en la nativa apunta a una mala resta del agua o de la línea base.
2. **Componentes que sobran.** En la Hb nativa hay **dos gaussianas en la misma posición** (1650,20 y 1650,45 cm⁻¹), y en la Hb con 100 µM de PN ajustan **diez bandas** a una envolvente sin rasgos claros. Es **sobreajuste**: las posiciones deberían justificarse con la **segunda derivada**. Las componentes de 1700–1714 cm⁻¹ ni siquiera son de amida I (probablemente C=O de grupos carboxilo o de productos de oxidación).
3. **El tamaño por DLS de la Hb nativa.** Un tetrámero de 64 kDa tiene un diámetro de unos **5–6 nm**, no de **150 nm**. Un Z-average de 150 nm con PDI 0,3 dice que la muestra «nativa» **ya estaba agregada** o tenía polvo. Como el Z-average se pesa por intensidad (∝ d⁶), unas pocas partículas grandes lo dominan.
4. **La fluorescencia a 15 µM**, con el filtro interno del apartado 6.2.

Conclusión: los datos sugieren que el PN agrega la Hb, pero las cifras de estructura secundaria y de tamaño **no se pueden tomar al pie de la letra**.

**P7 · Fibras de insulina por infrarrojo**

**7.1. Respuesta de 10:** La banda de ≈ 1650 cm⁻¹ es la **amida I**, sobre todo el **estiramiento del C=O** del enlace peptídico. La de ≈ 1540 cm⁻¹ es la **amida II** (flexión del N–H acoplada al estiramiento C–N). La amida I se usa para la estructura secundaria porque la frecuencia del C=O depende de los **puentes de hidrógeno** que forma, y esos dependen de si está en hélice, en lámina o en giros.

**7.2. Respuesta de 10:** **1654 cm⁻¹ = hélice α**: es la banda de las tres disoluciones de insulina nativa, que se superponen. **1636 cm⁻¹ = lámina β**. Al incubar 20 h a 65 °C, la banda de hélice baja y aparece una banda fuerte de lámina: la insulina ha pasado de **α a β**, que es lo que ocurre al formar **fibras amiloides** (lámina β cruzada). Las fibras de los dos laboratorios **no son iguales**. Las del **sitio 1** tienen un pico de lámina muy intenso y solo queda un hombro hacia 1665 cm⁻¹. Las del **sitio 5** tienen dos máximos de altura parecida (≈ 1654 y 1636 cm⁻¹), con una segunda derivada menos profunda a 1636 cm⁻¹. O la conversión es incompleta o se ha formado **otro polimorfo**. Por eso el paper habla de «polimorfismo estructural» aunque el lote y el protocolo eran los mismos.

**7.3. Respuesta de 10:** La amida I es una **suma de bandas solapadas**. La **segunda derivada estrecha** las bandas: cada **mínimo** marca la posición de una componente (aquí 1636, 1654, 1664–1667 y 1694–1695 cm⁻¹) aunque en el espectro original solo se vea un hombro. El agua absorbe muchísimo hacia **1640 cm⁻¹** y taparía la amida I. Aquí lo evitan **secando la muestra** con nitrógeno sobre el cristal del ATR. La otra solución es medir en **D₂O**, que desplaza su banda a otras frecuencias.

**7.4. Respuesta de 10:** Las fibras son **agregados grandes** que **dispersan la luz** y precipitan, y eso deforma el espectro de CD. El IR funciona con **sólidos, películas y agregados**, y además distingue la lámina β **intermolecular** de los amiloides (1615–1636 cm⁻¹) de la lámina de una proteína globular.

**P8 · Plastocianinas**

**8.1.** El **CD a 219 nm** sigue la **estructura secundaria** de toda la proteína. La Pc es casi toda **lámina β**, y la lámina β tiene su mínimo hacia **217–219 nm**, no a 222 nm (que es la banda de la hélice). La **fluorescencia del Trp31** es una sonda **local**: ve solo el bolsillo hidrofóbico donde está el Trp, junto al parche este. Cuando ese bolsillo se abre, el Trp se expone al agua.

**8.2.** Porque cada técnica mira **una parte distinta**. Si las dos dieran exactamente la misma T<sub>m</sub>, todo se perdería a la vez (dos estados puros). Por ejemplo, en la Pho-Pc oxidada el Trp31 aguanta hasta **81,8 °C**, pero la estructura secundaria se pierde a **74,6 °C**. En la Syn-Pc oxidada es al revés: el entorno del Trp cae antes (59,8) que la estructura secundaria (63,1). Las diferencias de varios grados dicen que el desplegamiento **no es perfectamente de dos estados**, aunque los autores lo ajusten así para comparar.

**8.3.** Sin cobre, la T<sub>m</sub> cae a **43–49 °C**, es decir, **20–30 °C menos** que la holoproteína. El **cobre** es un «grapa»: tres de sus ligandos (dos His, una Cys y una Met) están en lazos distintos y los mantiene juntos. La matriz proteica por sí sola es poco estable.

**8.4.** La V48I sube la T<sub>m</sub> de la forma **oxidada** (59,8 → 67,1 °C por fluorescencia; 63,1 → 67,0 °C por CD) y casi no cambia la reducida. En la **apoproteína** solo sube **0,7 °C** (43,4 → 44,1). Por tanto la mutación **no estabiliza la proteína en sí**, sino la interacción con el **cobre**: actúa a través del centro metálico, como dicen los autores. Además, acerca la Syn-Pc al comportamiento de la termófila.

**8.5.** A₅₉₇ mide **solo la proteína con el cobre oxidado** (la banda azul, de transferencia de carga Cys→Cu²⁺), mientras que A₂₈₀ mide toda la proteína. El cociente A₅₉₇/A₂₈₀ dice qué fracción tiene cobre (pureza y carga del metal). El **Cu⁺** tiene los orbitales d llenos (d¹⁰) y no da esa banda: la forma reducida es **incolora**. c = 0,18 / 4500 = **4,0 × 10⁻⁵ M = 40 µM**. ⚠️ El origen de la banda azul (transferencia de carga) no está en las diapositivas.

**8.6.** Que el desplegamiento sea **reversible**: al enfriar, la señal tiene que volver a la de la proteína nativa. Sin reversibilidad no hay equilibrio, y la T<sub>m</sub> y la ΔH no tienen sentido termodinámico. Las ΔH desiguales entre técnicas (de 300 a 4500 kJ/mol) también avisan de que el modelo es una aproximación.


**P9 · Engrailed L16A**

**9.1.** **(A)** El **CD a 222 nm**, la cantidad de **hélice α**: sube cuando se forman o se completan las tres hélices. **(B)** La **fluorescencia del Trp**: cambia cuando el Trp pasa de un entorno expuesto al agua a quedar **empaquetado en el núcleo hidrofóbico** (estructura terciaria).

**9.2.** Que la estructura secundaria y la terciaria se forman **a la vez**: es una transición **cooperativa** de **dos estados**, sin un intermediario que se vea a concentraciones de sal intermedias. Las dos técnicas, que miran cosas distintas, dan el mismo punto medio (≈ 1 M).

**9.3.** El En-HD tiene **muchos residuos básicos** (Lys y Arg, para unirse al fosfato del DNA). En la proteína plegada esas cargas positivas quedan cerca y **se repelen**. La sal **apantalla** esas repulsiones y además refuerza el efecto hidrofóbico, así que favorece el plegamiento. Con L16A el núcleo ya está debilitado y basta la repulsión para desplegarla a baja sal.

**9.4.** A 0,1 M no saldría un espectro de proteína desordenada (un mínimo profundo a ≈ 200 nm), sino un espectro con **mínimos a 208 y 222 nm más débiles**: tiene **hélices** (las hélices 1 y 3 casi formadas), pero sin el núcleo empaquetado. Por eso el «0» del eje no es «sin estructura», sino **el estado de baja sal**. La normalización dice qué fracción ha pasado al estado nativo, no cuánta hélice hay en total.

**9.5.** **RMN** (Tema 7): los autores resolvieron la estructura de ese estado desnaturalizado por RMN, que funciona con proteínas en disolución aunque no cristalicen.

**Recuento del tema:** 6 preguntas de examen resueltas (Enero 2026 1.2–1.3 y 2.5, protimosina α, VIOQUE_3 ejercicios 7, 9 y 14a) y 9 ejercicios propuestos con el formato del profesor: 7 con las figuras originales de papers CC BY (CD1d, SRSF1, VP6, BSA–eupatorina, citocromo c, hemoglobina e insulina) y 2 redibujados (plastocianinas y Engrailed).
