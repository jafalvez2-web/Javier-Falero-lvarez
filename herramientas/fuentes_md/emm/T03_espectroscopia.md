<div class="cab" markdown="1">
<div class="t1">Tema 3 : Técnicas espectroscópicas</div>
<div class="t2">2º CURSO / PRIMER CUATRIMESTRE</div>
<div class="n">JAVIER FALERO ÁLVAREZ</div>
<div class="g">GRADO EN BIOQUÍMICA · ESTRUCTURA DE MACROMOLÉCULAS</div>
<hr>
</div>

[[TOC]]

<div class="newpage"></div>


# 1.La luz y la materia: qué mide un espectro <span class="bx">· base para el examen</span>

## 1.1 La idea de todo el tema

La luz es energía que viene en paquetes, los **fotones**, y cada fotón lleva una energía que depende de su longitud de onda: **E = h·c / λ**. Cuanto **más corta es la λ, más energía**. Una molécula solo puede «comerse» un fotón si su energía coincide **exactamente** con un salto entre dos de sus niveles de energía. Es como una máquina de vending que solo acepta la moneda justa: si el fotón trae de más o de menos, pasa de largo. Esto es la **condición de Bohr: ΔE = h·ν**.

Según la zona del espectro, la luz hace cosas distintas en la proteína, y por eso cada técnica del tema usa una zona:

[[IMG img/emm03/f_espectro.jpg 100%]]
<p class="cap">Cada zona del espectro electromagnético provoca un tipo de transición. En este tema usamos el UV-Vis (electrones de valencia: absorción, fluorescencia y CD), el IR (vibraciones) y, de pasada, los rayos X (XAS).</p>

- Con **luz UV o visible** (190–700 nm) se promueven **electrones de valencia** de un orbital a otro más energético: son las **transiciones electrónicas**. De aquí salen la **absorción UV-Vis**, la **fluorescencia** y el **dicroísmo circular**.
- Con **luz infrarroja** (más larga, menos energía) no da para mover electrones, solo para hacer **vibrar los enlaces**: son las **transiciones vibracionales** (**IR**).
- Con **rayos X** (muchísima energía) se arrancan electrones de **capas internas** del átomo (**XAS**, al final del tema).

## 1.2 Niveles electrónicos y vibracionales

Cada estado electrónico (el fundamental **S₀** y el excitado **S₁**) tiene dentro una escalera de **niveles de vibración** más finos (el diagrama de **Perrin-Jablonski**). Un fotón UV sube la molécula de S₀ a S₁ (y a alguno de sus escalones vibracionales); un fotón IR solo la sube un escalón dentro de S₀.

[[IMG img/emm03/f_niveles.jpg 92%]]
<p class="cap">Niveles electrónicos (gruesos) con sus subniveles de vibración (finos). La luz UV-Vis provoca saltos electrónicos y el IR, saltos vibracionales.</p>

La **regla de selección** (**Δl = ±1**) dice que no todos los saltos están igual de «permitidos»: un salto permitido absorbe mucho (coeficiente de extinción **ε** grande) y uno «prohibido» absorbe muy poco (ε pequeño). Por eso cada grupo químico absorbe **a sus λ** y **con su intensidad**, y eso es lo que nos deja reconocerlos en un espectro. No hace falta que sepas más de la física de esta regla.

[[IMG img/emm03/d05.jpg 62%]]

# 2.Absorción: la ley de Lambert-Beer <span class="nx">· no ha caído</span>

## 2.1 La ley

Cuando la luz atraviesa una cubeta con una disolución, una parte la absorben las moléculas y sale menos luz de la que entró. Cuantas **más moléculas** hay (concentración **c**) y **más camino** recorre la luz (longitud de la cubeta **l**, normalmente 1 cm), más luz se pierde. La caída es **exponencial**: I/I₀ = e^(−µ·c·l). Para trabajar con números cómodos se define la **transmitancia** T = I/I₀ (la fracción de luz que pasa) y la **absorbancia A = log(I₀/I)**, y queda la **ley de Lambert-Beer**:

**A = ε · c · l**

[[IMG img/emm03/x_lambert.jpg 78% fija]]

**La gráfica de la ley:** si mides la absorbancia de disoluciones cada vez más concentradas, sale una **recta** que pasa por el cero. Su pendiente es ε·l, así que con la A de tu muestra lees su concentración.

[[IMG img/emm03/f_lambert_graf.jpg 55%]]

El **coeficiente de extinción ε** dice **cuánto absorbe** una sustancia a cada λ:

- es una propiedad **intrínseca** de cada sustancia, pero **en un ambiente concreto**: si cambia el entorno (pH, polaridad, plegamiento), cambia ε;
- **depende del tipo de transición** (permitida o prohibida);
- es **anisótropo**: la molécula absorbe más si la luz le llega con una orientación que con otra;
- en disolución, con las moléculas girando al azar y luz sin polarizar, ese efecto **se promedia** y ε se comporta como **isótropo**. (Cuando la luz sí está polarizada y la molécula es quiral, aparece el **dicroísmo circular**: apartado 5.)

**Para qué la usarás:** para saber **la concentración exacta** de tu proteína, que hace falta en casi todas las técnicas cuantitativas (ITC, CD, fluorescencia…). Se mide la **A₂₈₀** y se divide por ε₂₈₀·l.

**Cómo se calcula en el laboratorio:** el ε₂₈₀ de una proteína se calcula sumando lo que aporta cada cromóforo: **ε₂₈₀ ≈ 5500·(nº de Trp) + 1490·(nº de Tyr) + 125·(nº de cistinas)** en M⁻¹ cm⁻¹ (método de Pace).

<div class="warn" markdown="1">
**Ojo con dos trampas (enlazan con el Tema 2):**

- Lambert-Beer solo vale si **toda la luz que falta se ha absorbido**. Si hay **agregados**, la luz se **dispersa** y «parece» absorbancia: por eso una A₃₂₀–₃₄₀ distinta de cero es señal de agregados y la concentración saldría **sobrestimada**.
- A **absorbancias muy altas** (A > 1,5–2) la relación deja de ser lineal: diluye la muestra.
</div>

# 3.Los cromóforos de las proteínas <span class="bx">· base para el examen</span>

Un **cromóforo** es el trozo de la molécula que absorbe la luz. En una proteína hay tres tipos: el **enlace peptídico** (apartado 3.1), los **aminoácidos aromáticos** (apartado 3.2) y los **grupos prostéticos y ligandos** (apartado 3.3).

## 3.1 El enlace peptídico (UV lejano, < 240 nm)

El grupo amida del enlace peptídico tiene dos transiciones:

- **n → π\* a 220 nm**, débil (**ε ≈ 0,1 mM⁻¹ cm⁻¹**: es «casi prohibida»). Un electrón del par libre del oxígeno pasa al orbital π* del C=O.
- **π → π\* a 190 nm**, muy intensa (**ε ≈ 7 mM⁻¹ cm⁻¹**). Los electrones π del enlace peptídico están **deslocalizados** entre el O, el C y el N (por eso el enlace es plano, Tema 1).

Como hay un enlace peptídico **por residuo**, todas las proteínas absorben muchísimo por debajo de 230 nm. Y lo más importante: como los enlaces peptídicos están **ordenados** de forma distinta en una hélice, en una lámina o en un ovillo, estas mismas transiciones son las que «ven» el **dicroísmo circular** (apartado 5). (Para la Pro, la π→π* está hacia 200 nm.)

[[IMG img/emm03/x_pept_orb.jpg 88% fija]]

<p class="cap">Los dos saltos electrónicos del enlace peptídico, con sus orbitales reales en 3D (calculados para la N-metilacetamida, la molécula más sencilla con un enlace peptídico; azul y rojo son los dos signos del orbital). El salto <b>n → π*</b> saca un electrón del par libre del O, que está en el plano, y lo lleva a un orbital que está por encima y por debajo del plano: los dos orbitales casi no se solapan y por eso la transición es «casi prohibida» y débil. El <b>π → π*</b> ocurre entre orbitales que están en la misma región y es muy intenso.</p>

## 3.2 Los aminoácidos aromáticos (UV cercano, 250–300 nm)

Los anillos aromáticos de **Trp, Tyr y Phe** tienen electrones π deslocalizados que absorben en el **UV cercano**:

| Residuo | λmax (nm) | ε (mM⁻¹ cm⁻¹) | Lo que tienes que retener |
|---|---|---|---|
| **Trp** | **280** | **5,6** | el que más absorbe: domina la A₂₈₀ |
| **Tyr** | 274 | 1,4 | cuatro veces menos que el Trp |
| **Phe** | 257 | 0,2 | casi no se ve |

[[IMG img/emm03/f_cromoforos.jpg 100%]]
<p class="cap">Izquierda: el espectro de una proteína (escala logarítmica) está dominado por el enlace peptídico por debajo de 240 nm y por los aromáticos hacia 280 nm. Derecha: ε del Trp, la Tyr y la Phe. Por eso medir a 280 nm es, en la práctica, contar Trp y Tyr.</p>

[[IMG img/emm03/r3_aromat.jpg 70%]]

<p class="cap">Lisozima de clara de huevo (PDB 2LZT) con sus aromáticos en barras: 6 Trp (morado), 3 Tyr (verde) y 3 Phe (naranja). Con la tabla: ε₂₈₀ ≈ 6 × 5500 + 3 × 1490 ≈ 37 500 M⁻¹ cm⁻¹ (más algo de sus 4 disulfuros); los Trp mandan.</p>

Esto explica por qué **una proteína sin Trp ni Tyr casi no absorbe a 280 nm** y hay que medirla de otra forma (a 205–214 nm, donde absorbe el enlace peptídico, o por un método colorimétrico). Además, los **puentes disulfuro** absorben débilmente hacia **250–270 nm** (transición n → σ*).

[[IMG img/emm03/d11.jpg 60%]]
<p class="cap">Espectros de absorción del Trp (azul), la Tyr (verde) y la Phe (naranja), con su λmax y su ε.</p>

## 3.3 Grupos prostéticos y ligandos

Los **grupos prostéticos** absorben «según su naturaleza». Por ejemplo, el **hemo** tiene una banda muy intensa hacia **410 nm** (banda de Soret; por eso la sangre es roja), las **flavinas** hacia **450 nm** (amarillas) y el **retinal** de la rodopsina hacia 500 nm. Muchos ligandos (fármacos, flavonoides) también absorben y se ven sumados al espectro de la proteína, como la **eupatorina** unida a la albúmina (BSA) del ejemplo.

[[IMG img/emm03/d10.jpg 60%]]
<p class="cap">Transiciones del enlace peptídico y espectro de la albúmina (BSA) sola y con el flavonoide eupatorina, que añade su propia banda.</p>

La **histidina** no es un cromóforo en las proteínas, salvo cuando forma **radicales** por transferencia de electrones en algunos péptidos; y el cromóforo de la **GFP** contiene un anillo de **imidazolio** parecido al de la His⁺. No hace falta que te lo aprendas.

[[IMG img/emm03/t3_gfp.jpg 60%]]
<p class="cap">GFP (PDB 1EMA): un barril β de 11 hebras con el cromóforo (esferas) protegido en el centro. El cromóforo se forma solo, por ciclación de tres residuos de la propia cadena (Ser-Tyr-Gly).</p>

### Fundamento para ponerlo en el examen

> **Fundamento de la espectroscopia de absorción UV-Vis.** Cuando la luz atraviesa una disolución, las moléculas absorben los fotones cuya energía coincide con una **transición electrónica**, y la luz transmitida disminuye de forma exponencial. La **absorbancia**, A = −log(I/I₀), sigue la **ley de Lambert-Beer**: **A = ε·c·l**, donde **ε** es el **coeficiente de extinción molar** (propio de cada sustancia y de su entorno, y dependiente de λ), **c** la concentración y **l** el camino óptico. En las proteínas absorben el **enlace peptídico** (UV lejano, < 240 nm), los **aromáticos** (Trp y Tyr, máximo a **280 nm**) y los **grupos prostéticos** (como el hemo, en el visible). Midiendo la **A₂₈₀** y con el **ε₂₈₀** calculado a partir del número de Trp, Tyr y cistinas se obtiene la **concentración** de la proteína. La ley solo vale si no hay **dispersión** por agregados (que falsea la absorbancia) y a absorbancias no muy altas, donde la relación es lineal.

# 4.Fluorescencia <span class="ex">· ha caído en examen</span>

## 4.1 Qué pasa después de absorber: el diagrama de Jablonski

Cuando una molécula absorbe un fotón, se queda en un estado excitado con energía de sobra y tiene que deshacerse de ella. El **diagrama de Perrin-Jablonski** muestra los caminos:

[[IMG img/emm03/f_jablonski.jpg 95%]]
<p class="cap">① La absorción sube la molécula a S₁. ② En picosegundos baja al escalón más bajo de S₁ perdiendo algo de energía como calor. ③ Desde ahí vuelve a S₀ emitiendo luz (fluorescencia), o sin emitir (calor, apagamiento), o pasa al triplete T₁ (fosforescencia, mucho más lenta).</p>

1. **Absorción** (10⁻¹⁵ s): sube de S₀ a un nivel vibracional alto de S₁ (o de S₂).
2. **Relajación vibracional y conversión interna** (10⁻¹² s): baja **sin emitir luz** al escalón más bajo de S₁. La energía que pierde se va como **calor** al disolvente.
3. Desde el fondo de S₁ vuelve a S₀ por uno de estos caminos:
    - **fluorescencia** (≈ 10⁻⁹ s, nanosegundos): **emite un fotón**;
    - **caminos no radiativos**: la energía se pierde como calor o **se transfiere a otro grupo** cercano (**apagamiento**, ***quenching***, y **FRET**, apartado 4.6);
    - **cruce entre sistemas** al triplete **T₁**, desde el que puede emitir **fosforescencia** (mucho más lenta, ms–s).

**Dos consecuencias importantes:**

- Como antes de emitir se ha perdido algo de energía en el paso ②, **la luz emitida tiene menos energía (λ más larga) que la absorbida**. Esa diferencia es el **desplazamiento de Stokes**. Es lo que permite separar la luz que emite la muestra de la que le metes.
- Solo una fracción de las moléculas excitadas vuelve emitiendo luz. Esa fracción es el **rendimiento cuántico (Φ<sub>F</sub>)**: fotones emitidos / fotones absorbidos. Y depende de **lo rápidos que sean los caminos que compiten** con la fluorescencia, es decir, del **entorno**.

[[IMG img/emm03/f_stokes.jpg 65%]]
<p class="cap">Espectros de absorción (excitación) y de emisión del Trp. La emisión está desplazada hacia el rojo: es el desplazamiento de Stokes.</p>

## 4.2 La fluorescencia intrínseca de las proteínas

Los tres aromáticos fluorescen en el UV:

| Aminoácido | λmax de emisión (nm) | Φ<sub>F</sub> | Brillo (ε·Φ<sub>F</sub>) | Abundancia en proteínas |
|---|---|---|---|---|
| **Trp** | **348** | **0,20** | **1,10** | 1,4 % |
| Tyr | 303 | 0,14 | 0,20 | 3,2 % |
| Phe | 282 | 0,04 | 0,08 | 3,9 % |

[[IMG img/emm03/d16.jpg 60%]]
<p class="cap">El rendimiento cuántico depende del entorno; tabla de λmax, Φ<sub>F</sub>, brillo y abundancia de los aromáticos.</p>

El **brillo** de un fluoróforo es lo que absorbe (ε) por la fracción que reemite (Φ<sub>F</sub>). El Trp brilla **unas 5 veces más que la Tyr** y 14 veces más que la Phe, así que **la fluorescencia de una proteína es, en la práctica, la de sus Trp**. Además, en las proteínas la Tyr suele estar apagada y, si hay Trp cerca, le cede su energía. Truco de laboratorio: excitando a **295 nm** (en vez de a 280) solo se excita el Trp, porque la Tyr ya no absorbe ahí.

Un detalle práctico: la intensidad de fluorescencia **baja al calentar** aunque la proteína no cambie, porque con más temperatura el Trp excitado pierde más energía por choques. Por eso, al seguir un desplegamiento térmico, es mejor fijarse en el **desplazamiento del máximo** (o en el cociente entre la emisión a 350 y a 330 nm) que en la intensidad a una sola longitud de onda.

Que haya **pocos Trp** (1,4 %) es una ventaja: una proteína tiene 1, 2 o pocos más, así que cada uno es un **chivato** de **su zona concreta** de la proteína.

## 4.3 Por qué la fluorescencia del Trp «siente» el plegamiento <span class="ex">· ha caído en examen</span>

En tres frases: **el rendimiento cuántico depende del entorno del residuo**, por **transferencia de energía al entorno** y por **transferencia por resonancia con otros grupos**; y por eso **es sensible al estado de plegamiento**. Hay dos cosas que cambian:

1. **La posición del máximo (λmax).** En el estado excitado el Trp es **más polar** que en el fundamental. Si está rodeado de **agua**, las moléculas de agua se reorientan a su alrededor y **lo estabilizan**: baja la energía del estado excitado y la luz emitida sale con **menos energía**, más hacia el rojo. Si está **enterrado** en el núcleo hidrofóbico, nadie lo estabiliza y emite más hacia el azul. Resultado: **Trp enterrado → λmax ≈ 330 nm; Trp expuesto al agua → λmax ≈ 350 nm**. (El Trp libre en agua emite a 348 nm.)
2. **La intensidad.** Depende de qué grupos tenga **cerca** el Trp. Algunos le **roban la energía** sin emitir (**apagadores**, *quenchers*): otros grupos de la proteína (disulfuros, His protonada, el propio enlace peptídico), un **hemo** o un ligando que absorba donde emite el Trp. Por eso, al desplegarse, la intensidad puede **bajar** (el Trp queda expuesto al agua, que también apaga) o **subir** (el Trp se aleja de un apagador). **No hay una regla fija**: lo seguro es que **cambia**.

[[IMG img/emm03/x_fluo.jpg 78% fija]]

**Cómo se ve en el espectro de emisión** (al desplegarse, el máximo se va al rojo; la intensidad aquí baja, pero podría subir):

[[IMG img/emm03/f_trp_espectro.jpg 60%]]

**El ejemplo clásico de que la intensidad puede subir: el citocromo c.** Su único Trp (W59) está pegado al **hemo**, que absorbe justo donde emite el Trp y le roba la energía por FRET: en la proteína plegada la fluorescencia está **casi apagada**. Al desplegarse, el Trp se aleja del hemo y la fluorescencia **aumenta muchísimo**.

[[IMG img/emm03/t3_cytc.jpg 60%]]
<p class="cap">Citocromo c de caballo (PDB 1HRC): el Trp59 (naranja) está pegado al hemo (gris), que le apaga la fluorescencia. Al desplegarse se separan y la fluorescencia sube.</p>

**El pH también cambia la fluorescencia** del Trp libre: a pH 2, 7 y 12 cambian la intensidad de absorción y de emisión, porque se protonan o desprotonan los grupos cercanos al anillo. Es otro ejemplo de que **las propiedades de un fluoróforo dependen del ambiente**.

[[IMG img/emm03/d15.jpg 60%]]
<p class="cap">Espectros de absorción (a–c) y de emisión (e–g) del Trp a pH 2, 7 y 12, con el desplazamiento de Stokes.</p>

### Fundamento para ponerlo en el examen

> **Fundamento de la fluorescencia intrínseca.** Una molécula que absorbe un fotón pasa a un **estado electrónico excitado** (S₁); pierde parte de la energía como calor (relajación vibracional) y vuelve al estado fundamental **emitiendo un fotón de menor energía**, es decir, de **mayor longitud de onda** (**desplazamiento de Stokes**). La fracción de moléculas que emiten es el **rendimiento cuántico (Φ<sub>F</sub>)**, que depende de los caminos no radiativos que compiten con la emisión y, por tanto, del **entorno**. En las proteínas, la fluorescencia procede casi toda del **Trp** (el más brillante; se excita selectivamente a **295 nm** y emite a **330–350 nm**). Su **λ<sub>max</sub>** depende de la **polaridad** del entorno: un Trp **enterrado** en el núcleo hidrofóbico emite hacia el **azul** (~330 nm) y uno **expuesto al agua**, hacia el **rojo** (~350 nm). Su **intensidad** depende de los grupos cercanos que lo **apagan** (*quenching*). Por eso, la fluorescencia del Trp es sensible al **plegamiento**, a los **cambios conformacionales** y a la **unión de ligandos** cerca de él: al desplegarse, el máximo se desplaza al rojo y la intensidad puede subir o bajar.

## 4.4 Para qué se usa en el examen <span class="ex">· ha caído en examen</span>

La fluorescencia del Trp se usa para dos preguntas: **¿cómo de estable es la proteína?** (seguir su desplegamiento) y **¿se le une un ligando?** (seguir una unión). Las dos se hacen igual: cambias algo poco a poco y vas midiendo cómo cambia la fluorescencia.

**1) Seguir el desplegamiento.**

**Qué quieres saber.** Cuánto aguanta la proteína plegada: cuánto hay que «castigarla» para que se despliegue. Una proteína que aguanta más es **más estable**.

**Cómo se la castiga.** Hay dos maneras:

- **Calentándola:** el calor agita la cadena y rompe las interacciones débiles que la mantienen plegada.
- **Con un desnaturalizante**, como la **urea** o el **cloruro de guanidinio**: son moléculas que, a concentraciones altas (varios molar), rodean la cadena y hacen que estar desplegada le «cueste» menos, así que la proteína se despliega.

**Qué haces.** Preparas varias muestras con cada vez más urea (o las calientas cada vez más), mides el espectro de emisión en cada una y apuntas el **λmax** (o la intensidad). Recuerda (apartado 4.3): plegada → λmax ≈ 330 nm; desplegada → λmax ≈ 350 nm.

**Qué sale: una sigmoide** (una curva en forma de S tumbada):

- **Al principio, una meseta:** con poca urea la proteína aguanta y sigue plegada; el λmax no cambia (≈ 330 nm).
- **En medio, una subida brusca:** se despliega en un intervalo estrecho. Es brusca porque el plegamiento es **cooperativo**: las interacciones se sujetan unas a otras, y cuando empiezan a romperse se cae todo a la vez.
- **Al final, otra meseta:** ya está toda desplegada (≈ 350 nm).

**El número que se saca: el punto medio.** En el centro de la subida, **la mitad de las moléculas están plegadas y la mitad desplegadas**. Si lo que variabas era la urea, ese punto se llama **Cm** (la concentración media de desnaturalizante); si era la temperatura, **Tm** (temperatura media, o de fusión). **Cuanto mayor es la Cm o la Tm, más estable es la proteína**, porque hace falta más castigo para desplegarla. Así se comparan, por ejemplo, una proteína silvestre y un mutante.

Si la proteína solo puede estar **plegada o desplegada** (sin estados intermedios), se dice que el desplegamiento es **de dos estados**. Entonces cada punto de la curva se puede pasar a **fracción plegada** (de 1 a 0, gráfica de la derecha) y, de ahí, a la energía de estabilización **ΔG**; eso se hace en el Tema 9. Fíjate en que la fluorescencia informa de la **estructura terciaria** (el entorno del Trp), no de la secundaria.

[[IMG img/emm03/f_desnat.jpg 100%]]
<p class="cap">Desplegamiento seguido por fluorescencia: el λmax pasa de ≈ 332 a ≈ 352 nm (izquierda), y eso se convierte en fracción plegada (derecha). El punto medio es la Cm o la Tm.</p>

<div class="examen" markdown="1">
📌 **Ha salido en examen.** Diciembre 2019, pregunta 2: fluorescencia frente a T de una proteína de membrana, con K = (Y<sub>F</sub> − Y)/(Y − Y<sub>UF</sub>) y T<sub>m</sub> = 347,1 K, comparada con DSC y DLS. Fluorescencia y CD dan T<sub>m</sub> distintas (**EX-4**). Para practicar: **P3**.
</div>

Si la curva tiene **dos escalones** con una meseta en medio, la proteína **no** pasa directamente de plegada a desplegada: hay un **intermediario**. Y si se sigue con dos técnicas (por ejemplo, fluorescencia del Trp, que ve la estructura terciaria, y CD, que ve la secundaria) y las curvas **no coinciden**, tampoco: se pierde una estructura antes que la otra. Cuando solo hay plegada y desplegada (desplegamiento **de dos estados**), todas las técnicas dan la misma curva.

**¿Es reversible?** Después de desplegar, se vuelve a enfriar (o se diluye la urea) y se mide otra vez el espectro. Si recupera el de la proteína nativa, el desplegamiento es **reversible**. Si no lo recupera, no lo es: lo más frecuente es que la proteína desplegada haya **agregado**. Solo si es reversible tiene sentido calcular una Tm o una ΔG de la curva.

**2) Seguir una unión.**

**Qué es una unión.** Un **ligando** es cualquier molécula que se pega a la proteína: un fármaco, un lípido, un surfactante, otra proteína… Se pega de forma **no covalente** (con interacciones débiles), así que está continuamente pegándose y soltándose. En cada momento, unas moléculas de proteína tienen el ligando puesto (**unidas**) y otras no (**libres**). Cuanto más ligando añades, más proteínas lo tienen puesto.

**Qué quieres saber.** Dos cosas: **si se une**, y **con qué fuerza** (la **afinidad**). Un ligando muy afín se pega con poquísima cantidad; uno poco afín necesita mucha.

**Por qué sirve la fluorescencia.** Si el ligando se pega **cerca de un Trp**, le cambia el entorno y la fluorescencia del Trp **cambia**: muchas veces **baja** (el ligando le roba la energía, se dice que lo **apaga**), y otras sube o se desplaza el máximo. Lo que importa es que **cambie**. Así que el cambio de fluorescencia te dice **cuántas proteínas tienen ya el ligando**.

**El experimento: una valoración.**

1. Pones la proteína en la cubeta y mides su espectro de emisión.
2. Añades un poco de ligando, mezclas y vuelves a medir. Repites con cada vez más ligando.
3. Representas la intensidad frente a la concentración de ligando.

[[IMG img/emm03/c3_union_casos1.jpg 92%]]

<p class="cap">Seroalbúmina bovina (marrón, PDB 4F5S) sola (1) y con eupatorina unida cerca de su Trp (2, verde). Curvas dibujadas para explicar, con K<sub>D</sub> = 10 µM.</p>

**Cómo se lee la curva (gráfica 1).** Al principio, cada poco de ligando que añades encuentra muchas proteínas libres y se une: la señal **baja mucho**. Según se van ocupando, cada adición encuentra menos proteínas libres y la señal baja cada vez menos. Al final ya están **todas unidas** y añadir más ligando no cambia nada: **meseta**. Esa meseta es la prueba de que hay un **sitio de unión** que se llena (se **satura**).

**La fracción unida (gráfica 2).** Es la misma curva puesta en otra escala: en vez de la intensidad, **qué parte de las proteínas tiene el ligando puesto**. Sin ligando vale 0 (ninguna); en la meseta vale 1 (todas). Se calcula con lo que ha bajado la señal respecto a lo que baja en total.

**La K<sub>D</sub> (constante de disociación).** Es **la concentración de ligando a la que la mitad de las proteínas lo tienen puesto** (fracción unida = 0,5). Para ser exactos, es la concentración de ligando **libre** (el que no está pegado); cuando añades mucho más ligando que proteína, como en estas valoraciones, el libre es prácticamente todo el que has añadido y se usa ese. Se lee en la gráfica: vas a 0,5 en el eje Y, cruzas hasta la curva y bajas al eje X. Se mide en unidades de concentración (µM, nM).

[[IMG img/emm03/c3_union_casos2.jpg 46%]]

<p class="cap">Dos ligandos que se unen a la misma proteína con distinta afinidad.</p>

**Lo que tienes que recordar: cuanto MENOR es la K<sub>D</sub>, MÁS AFÍN es el ligando.** Parece al revés, pero tiene lógica: si con solo 2 µM ya tienes la mitad de las proteínas ocupadas, el ligando se pega muy fuerte; si necesitas 40 µM, se pega peor. En el examen, cuando comparas dos curvas, la que **sube antes** (a menos concentración) es la más afín.

Es lo que pasaba con los surfactantes y la transferrina (Enero 2026, EX-1).

<div class="examen" markdown="1">
📌 **Ha salido en examen.** Enero 2026, 1.2: intensidad de fluorescencia del Trp de la apotransferrina frente a la concentración de surfactante (CTAB, TTAB, DTAB y SDS), con su CAC y su CMC (**EX-1**). Enero 2026, 2.5: «¿se podría hacer por fluorimetría?» (**EX-2**). Para practicar: **P1 y P4**.
</div>

### Los controles: ¿seguro que el cambio es por la unión? <span class="ex">· ha caído en examen</span>

**Para qué sirven.** Haces la valoración y la fluorescencia baja. Antes de decir «se une», hay que descartar que el ligando esté **estropeando la medida** por sí solo. Un **control** es una medida extra que hace justo eso. En el examen (Enero 2026, 2.5) basta con dar **dos**: el ligando solo y el filtro interno.

[[IMG img/emm03/c3_ctrl_casos1.jpg 92%]]

<p class="cap">Seroalbúmina bovina (PDB 4F5S) con eupatorina (verde). Curvas dibujadas para explicar.</p>

**Control 1 · Medir el ligando solo.**

- **El problema:** algunos ligandos **emiten luz** a las mismas λ que el Trp, o forman partículas (micelas, nanodiscos) que la **dispersan** hacia el detector. El fluorímetro no distingue de quién es la luz: **suma** la del ligando a la del Trp.
- **Qué haces:** repites la valoración **sin proteína**, solo tampón y ligando (curva verde), y la **restas** de lo que mediste (curva marrón).
- **Qué ves:** lo que queda (negro a trazos) es la bajada que de verdad se debe a la unión. Sin restar, la bajada parece más pequeña de lo que es, y la K<sub>D</sub> sale mal.

**Control 2 · Descartar el filtro interno.**

- **El problema:** si el ligando **absorbe** la luz con la que excitas o la que emite el Trp, se «come» parte de esa luz por el camino (dibujo de abajo). Llega menos luz al detector y la señal **baja aunque el ligando no se una**.
- **Qué haces:** repites la valoración con **Trp libre** (en vez de la proteína). El Trp libre no tiene ningún sitio al que el ligando se pueda unir.
- **Qué ves:** si la señal del Trp libre **no baja** (azul), la bajada de la proteína es por **unión**. Si **también baja** (rojo a trazos), es el filtro interno: el ligando se come la luz, no se une. (También se puede corregir midiendo la absorbancia del ligando a esas λ.)

[[IMG img/emm03/f_filtro.jpg 80%]]

<p class="cap">El filtro interno: el detector solo ve el centro de la cubeta, y un ligando que absorbe a esas λ hace de «gafas de sol» para la luz que entra y para la que sale.</p>

**Cómo se escribe en el examen:** «Haría una valoración de la proteína con el ligando siguiendo la fluorescencia del Trp y sacaría la K<sub>D</sub> de la curva. Como controles, mediría el ligando solo, por si emite o dispersa luz, y repetiría la valoración con Trp libre para descartar el filtro interno». Si el ligando dispersa mucho (los nanodiscos de EX-2), di que el control del ligando solo es el importante.

### Para ir más allá: ¿se une o solo choca? (apagamiento estático y dinámico) <span class="nx">· no ha caído</span>

**Cuándo te hace falta.** No ha salido en ningún examen. Pero sale en casi todos los papers de «proteína + fármaco» con fluorescencia (como el propuesto P4): si en una figura ves **F₀/F frente a la concentración de ligando**, es esto.

**El contexto.** Has hecho los controles de arriba y la fluorescencia sigue bajando de verdad: el ligando **apaga** el Trp. Para apagarlo, el ligando tiene que estar tocando al Trp justo cuando este está excitado (unos 10 ns). Eso puede pasar de dos maneras, y **solo una es una unión**:

- **Apagamiento estático (por unión):** el ligando **ya está unido** a la proteína, formando un **complejo**, antes de que llegue la luz, y ese complejo no emite. Es lo que querías demostrar. Si subes la temperatura, el complejo se deshace un poco y **el apagamiento disminuye**.
- **Apagamiento dinámico (por choques):** el ligando **no** está unido: va suelto por la disolución y, por casualidad, **choca** con el Trp mientras está excitado y le roba la energía. Si subes la temperatura, las moléculas se mueven más, chocan más y **el apagamiento aumenta**.

**Cómo se distinguen: la gráfica de Stern-Volmer.**

1. Llama **F₀** a la fluorescencia sin ligando y **F** a la fluorescencia con cada concentración de ligando **[Q]**. Calcula **F₀/F**: sin ligando vale 1, y cuanto más apaga, más grande.
2. Representa F₀/F frente a [Q]. Sale una recta, **F₀/F = 1 + K<sub>SV</sub>·[Q]**. Su pendiente, la **constante de Stern-Volmer (K<sub>SV</sub>)**, dice cuánto apaga.
3. Repite a dos o tres **temperaturas** y mira hacia dónde va la pendiente: si **sube** con la temperatura, es **dinámico** (choques); si **baja**, es **estático** (se une).

[[IMG img/emm03/f_quench.jpg 92%]]

<p class="cap">Arriba, qué pasa en cada tipo de apagamiento. Abajo, cómo se reconoce en la gráfica de Stern-Volmer: si la pendiente crece con la temperatura es dinámico; si baja, es estático (hay un complejo, es decir, el ligando se une).</p>

Hay una segunda comprobación: como K<sub>SV</sub> = k<sub>q</sub>·τ₀ (τ₀ ≈ 10⁻⁸ s, el tiempo que dura excitado el Trp), se puede calcular la **constante de apagamiento k<sub>q</sub>**. Si sale **mucho mayor que ≈ 2 × 10¹⁰ M⁻¹ s⁻¹** (lo más rápido que pueden chocar dos moléculas en agua), no puede ser por choques: es **estático**. En el P4, la temperatura basta para decidirlo.

### Qué verás según cómo esté la proteína

[[IMG img/emm03/c3_flu_casos1.jpg 92%]]

<p class="cap">Casos 1 y 2: la proteína GB1 plegada (con su Trp enterrado, amarillo) y desplegada.</p>

1. **Máximo hacia 330 nm y mucha intensidad:** el Trp está **enterrado** en un sitio hidrofóbico: la proteína está **plegada**.
2. **Máximo hacia 350 nm y menos intensidad:** el Trp está **expuesto al agua**: la proteína se ha **desplegado** (desplazamiento al rojo).

[[IMG img/emm03/c3_flu_casos2.jpg 92%]]

<p class="cap">Casos 3 y 4: albúmina sola y con eupatorina (verde) unida cerca de un Trp; la proteína GB1 a 0, 4 y 8 M de urea.</p>

3. **Baja la intensidad al añadir un ligando, sin moverse el máximo:** el ligando **apaga** el Trp. Si los dos controles (ligando solo y filtro interno) lo confirman y la bajada llega a una meseta, está **unido** cerca del Trp. Con Stern-Volmer a varias temperaturas se ve si el apagamiento es por unión (estático).
4. **λmax (o la intensidad) frente a la urea o la temperatura da una sigmoide:** es la **curva de desplegamiento**. El punto medio es la Cm (o la Tm).

**Cómo te lo pueden preguntar:** «¿está plegada la proteína?» (casos 1 y 2: mira el máximo); «¿se une el ligando?» (caso 3, y los controles del filtro interno y del ligando solo); «¿cómo seguiría el desplegamiento?» (caso 4).

## 4.5 Sondas extrínsecas y BiFC <span class="nx">· no ha caído</span>

**Sondas extrínsecas.** Si tu proteína **no tiene un Trp en el sitio que te interesa** (o no tiene ninguno), puedes **pegarle un fluoróforo** artificial de forma covalente. Un ejemplo es la **fluoresceína-maleimida**: la **maleimida** reacciona con el **–SH de una Cys**, así que con un mutante con una sola Cys pones la sonda **exactamente donde quieres**. La fluoresceína absorbe hacia 490 nm y emite hacia 520 nm, lejos de la proteína, y brilla mucho más que el Trp. Sirven para:

- determinar la **topografía de estructuras secundarias**,
- analizar **mecanismos enzimáticos**,
- estudiar **procesos dinámicos**,
- seguir el **plegamiento** y los cambios conformacionales,
- analizar **interacciones cuaternarias**.

[[IMG img/emm03/f_maleimida.jpg 92%]]

<p class="cap">La maleimida reacciona con el –SH de la única Cys y la sonda queda pegada justo ahí.</p>

Otras sondas que conviene conocer: el **ANS**, que casi no fluoresce en agua y brilla al unirse a **parches hidrofóbicos expuestos** (sirve para detectar **glóbulos fundidos** e intermediarios), y la **tioflavina T (ThT)**, que brilla al unirse a **fibras amiloides**.

[[IMG img/emm03/d17.jpg 55%]]
<p class="cap">Espectros de excitación y emisión de la fluoresceína-maleimida y usos de las sondas extrínsecas.</p>

**BiFC (complementación bimolecular de la fluorescencia).** Se parte una **proteína fluorescente** (por ejemplo, la YFP) en **dos mitades** que, por separado, no brillan. Cada mitad se fusiona por ingeniería genética a una de las dos proteínas que quieres saber si interaccionan. Si **se unen**, acercan las dos mitades, la proteína fluorescente **se reconstruye** y **brilla**. Se usa sobre todo **en células**: por ejemplo, el citocromo c y SET/TAF-Iβ se ven juntos en el núcleo.

[[IMG img/emm03/f_bifc.jpg 92%]]
<p class="cap">BiFC: cada mitad de la proteína fluorescente va fusionada a una proteína; solo brilla si las dos proteínas se juntan.</p>

**Limitación:** la reconstrucción de la proteína fluorescente es **prácticamente irreversible** y tarda en madurar, así que el BiFC dice **si** dos proteínas se encuentran, pero **no** sirve para medir afinidades ni para seguir la disociación.

### Fundamento para ponerlo en el examen

> **Fundamento de las sondas extrínsecas y del BiFC.** Cuando la proteína no tiene un Trp en la zona de interés, se **une covalentemente un fluoróforo** artificial en un sitio concreto (por ejemplo, una **maleimida** que reacciona con el –SH de una **Cys** única), y su emisión informa del entorno de ese punto. Otras sondas no se unen covalentemente: el **ANS** fluoresce al unirse a **parches hidrofóbicos expuestos** (glóbulos fundidos, intermediarios) y la **tioflavina T**, al unirse a **fibras amiloides**. En el **BiFC** (complementación bimolecular de la fluorescencia), una **proteína fluorescente se divide en dos mitades** no fluorescentes, cada una **fusionada** a una de las dos proteínas estudiadas: si estas **interaccionan**, las mitades se acercan, la proteína fluorescente **se reconstruye y emite**. Así se detecta la interacción en células, pero como la reconstrucción es **prácticamente irreversible**, no sirve para medir afinidades.

## 4.6 FRET: una regla para medir distancias <span class="ex">· ha caído en examen</span>

Si tienes dos fluoróforos muy cerca, el primero (el **donador**, D) puede pasarle su energía de excitación al segundo (el **aceptor**, A) **sin emitir ningún fotón**: es una transferencia «por resonancia», parecida a cuando haces sonar un diapasón y otro igual que está al lado empieza a vibrar. Entonces, aunque solo excites al donador, **emite el aceptor**. Es la **transferencia de energía de resonancia de Förster (FRET)**.

[[IMG img/emm03/x_fret.jpg 78% fija]]

**Los tres requisitos** (paneles a, b y c), que son lo que preguntan siempre:

1. **Solapamiento espectral:** el **espectro de emisión del donador** tiene que **solaparse** con el **de absorción del aceptor** (panel a). Si no, el aceptor no puede «aceptar» esa energía.
2. **Distancia:** tienen que estar **a menos de ≈ 10 nm** (panel b). La eficiencia cae con la **sexta potencia** de la distancia:

    **E = 1 / [1 + (r/R₀)⁶]**

    donde **R₀** (el **radio de Förster**, típicamente 2–6 nm) es la distancia a la que la eficiencia es del 50 %.
3. **Orientación:** los dipolos de los dos fluoróforos tienen que estar **bien orientados** (panel c). Si están perpendiculares, no hay FRET aunque estén cerca.

Las gráficas de los dos primeros requisitos:

[[IMG img/emm03/f_fret_req.jpg 92%]]

<p class="cap">Izquierda: el solapamiento (naranja) entre la emisión del donador y la absorción del aceptor. Derecha: la eficiencia cae de golpe alrededor de R₀; por debajo de R₀/2 es casi 1 y por encima de 2·R₀ casi 0.</p>

**Por qué es tan útil.** Como E cambia tanto entre 0,5·R₀ y 1,5·R₀, el FRET funciona como una **«regla espectroscópica»** para distancias de **2 a 10 nm**, justo el tamaño de las proteínas y de sus complejos. Sirve para:

- saber si **dos proteínas se unen** (una lleva el donador y otra el aceptor),
- medir **distancias dentro de una proteína** y ver si **se compacta o se expande** (las dos sondas en la misma cadena),
- seguir **cambios conformacionales** en el tiempo,
- y, con proteínas fluorescentes (CFP-YFP, CFP-Venus), hacerlo **en células**.

[[IMG img/emm03/r3_fret.jpg 55%]]

<p class="cap">Cómo se monta un FRET intramolecular en una proteína real (lisozima del fago T4, PDB 2LZM): se mutan dos residuos de la superficie a Cys (aquí S44C e I150C, elegidos como ejemplo) y se marcan con el donador (verde) y el aceptor (rojo). Sus Cα están a ≈ 3,6 nm, dentro del rango del FRET. Si la proteína se abre o se cierra, cambia r y con ella E.</p>

[[IMG img/emm03/d19.jpg 60%]]
<p class="cap">(a) solapamiento espectral, (b) distancia menor de 10 nm y (c) orientación correcta, con el par CFP–Venus.</p>

**FRET de molécula única (smFRET).** **Cayó en el examen de la protimosina.** En vez de medir millones de moléculas a la vez (que da un **promedio**), se usa una muestra **muy diluida** (picomolar) y un microscopio confocal con un láser enfocado en un volumen diminuto (≈ 1 fL). Las moléculas pasan **de una en una** por el láser y cada paso da un **destello** de fotones del donador y del aceptor, con el que se calcula la **E de esa molécula**. Con miles de destellos se construye un **histograma de eficiencias**:

- **cada pico es una población** de moléculas con una distancia D–A típica;
- la **posición** del pico dice **cuánto de cerca** están las sondas (E alta = cerca = cadena **compacta**; E baja = lejos = cadena **extendida**);
- el **área** de cada pico dice **qué fracción** de moléculas está en ese estado. Por eso, valorando con un ligando, se puede calcular la **fracción unida** y la **K<sub>D</sub>** (explicadas en el apartado 4.4), incluso a concentraciones **picomolares**, imposibles para otras técnicas.

[[IMG img/emm03/f_smfret.jpg 100%]]
<p class="cap">SmFRET. Derecha: una cadena con el donador y el aceptor en dos Cys pasa por el volumen del láser. Izquierda: histogramas de eficiencia; al añadir ligando, la población libre (E baja, extendida) se convierte en la unida (E alta, más compacta).</p>

<div class="examen" markdown="1">
📌 **Ha salido en examen.** Protimosina α e histona H1: histogramas de eficiencia de smFRET y fracción unida frente a [H1], requisitos de la muestra y controles (**EX-3**). Para practicar: **P2**.
</div>

### Fundamento para ponerlo en el examen

> **Fundamento del FRET.** La **transferencia de energía de resonancia de Förster** es un proceso **no radiativo** por el que un fluoróforo **donador** excitado cede su energía a un fluoróforo **aceptor** cercano, mediante un acoplamiento entre sus **dipolos**: al excitar solo al donador, su emisión **disminuye** y **aparece la emisión del aceptor**. Requiere: (1) **solapamiento** entre el **espectro de emisión del donador** y el **de absorción del aceptor**; (2) **distancia corta**, menor de ~10 nm; y (3) una **orientación** favorable de los dipolos. La **eficiencia** depende de la **sexta potencia de la distancia**: **E = 1/[1 + (r/R₀)⁶]**, donde **R₀** (radio de Förster, 2–6 nm) es la distancia a la que E = 50 %. Por eso funciona como una **regla espectroscópica** de **2 a 10 nm**, que permite saber si dos moléculas **se unen**, medir **distancias intramoleculares** y seguir **cambios conformacionales** (compactación o expansión). En el **FRET de molécula única (smFRET)**, con una muestra **muy diluida** y un microscopio confocal, se mide la eficiencia de **cada molécula** por separado: el **histograma de eficiencias** muestra un pico por **población** (su posición da la distancia y su área, la fracción de moléculas), lo que permite calcular fracciones unidas y **K<sub>D</sub>** incluso a concentraciones picomolares.

### Qué verás según cómo esté la proteína

Histogramas de **FRET de molécula única**: cuántas moléculas tienen cada eficiencia E. Aquí, un ARN con el donador (amarillo) y el aceptor (rojo) en sus extremos.

[[IMG img/emm03/c3_fret_casos1.jpg 92%]]

<p class="cap">Casos 1 y 2: el ARN libre, extendido, y compactado al unirse a una proteína (en turquesa).</p>

1. **Un pico a E baja:** donador y aceptor **lejos**: la cadena está **extendida**.
2. **Un pico a E alta:** donador y aceptor **cerca**: la cadena se ha **compactado** (por ejemplo, al unirse a otra molécula).

[[IMG img/emm03/c3_fret_casos2.jpg 92%]]

<p class="cap">Casos 3 y 4: libre y unido en la misma muestra; la valoración.</p>

3. **Dos picos:** hay **dos poblaciones**, libre y unida. El **área** de cada pico es la fracción de moléculas en ese estado.
4. **Fracción unida frente a la concentración de ligando:** una curva de unión; donde vale 0,5 está la **K<sub>D</sub>**.

**Cómo te lo pueden preguntar:** «explique el fundamento y las conclusiones» (casos 1–3: qué significa cada pico); «¿qué afinidad tiene?» (caso 4); «¿qué requisitos y controles?» (lo de abajo).

### Requisitos y controles del FRET <span class="ex">· ha caído en examen</span>

**Para qué sirven.** En el examen de la protimosina (**EX-3**) preguntaron qué requisitos debe cumplir la muestra y qué controles harías. Los **requisitos** son tres:

- la molécula lleva **un donador y un aceptor** en dos puntos concretos (normalmente dos Cys puestas por mutagénesis);
- las sondas están elegidas para que **R₀** se parezca a la distancia que quieres medir;
- en smFRET, la muestra está **muy diluida** (picomolar), para que pase una molécula cada vez.

Y los **controles** que lo comprueban son dos:

[[IMG img/emm03/c3_ctrl_fret_casos.jpg 92%]]

<p class="cap">El ARN marcado de los casos de arriba: con solo donador (gris) y con las dos sondas, unido a la proteína (en turquesa).</p>

**Control 1 · Una muestra con solo donador.**

- **El problema:** si a una molécula le falta el aceptor, no hay transferencia y da **E = 0** aunque esté compacta. En el histograma sale un pico que no es una población de verdad.
- **Qué haces:** mides una muestra marcada **solo con el donador**.
- **Qué ves:** dónde cae su pico (E ≈ 0). Así sabes que el pico a E ≈ 0 de tus medidas son moléculas mal marcadas, y no lo cuentas.

**Control 2 · Que las sondas no estorben.**

- **El problema:** le has cambiado dos aminoácidos y le has pegado dos moléculas; si eso cambia cómo se une, mides otra cosa.
- **Qué haces:** comparas la molécula marcada con la que **no lleva sondas**: que se una igual (misma curva de unión, o que la sin marcar compita con la marcada) y que tenga el mismo espectro de CD.
- **Qué ves:** si las curvas coinciden, las sondas no estorban.

# 5.Actividad óptica: el dicroísmo circular <span class="ex">· ha caído en examen</span>

## 5.1 Qué es la actividad óptica

Una molécula es **quiral** si no se puede superponer con su imagen en el espejo, como tu mano derecha y tu mano izquierda. Las proteínas lo son por partida doble:

- por sus **centros quirales**: el **Cα** de todos los aminoácidos menos la Gly (y los carbonos C1'–C5' de los azúcares en los ácidos nucleicos);
- por sus **conformaciones quirales**: la **hélice α** es dextrógira, la **lámina β** está retorcida y la doble hélice del DNA también gira hacia un lado.

[[IMG img/emm03/f3_quiral.jpg 70%]]

<p class="cap">La L-alanina y su imagen en el espejo (D). Por mucho que la gires, no la puedes superponer con la otra: eso es ser quiral.</p>

**Primero, qué es la luz polarizada.** La luz es una onda: un campo eléctrico que oscila mientras avanza. En la luz normal (la de una bombilla) ese campo oscila en todas las direcciones a la vez. Si se filtra para que oscile **siempre en el mismo plano**, por ejemplo solo arriba y abajo, es luz **polarizada en un plano** (la que dejan pasar unas gafas de sol polarizadas). Y si el campo, en vez de oscilar arriba y abajo, va **girando** mientras avanza, como la rosca de un sacacorchos, es luz **polarizada circularmente**. Puede girar hacia la **izquierda (L)** o hacia la **derecha (R)**.

**Qué le pasa a esa luz en una molécula quiral.** Una molécula quiral es como una tuerca: no le da igual que el sacacorchos gire a un lado o al otro. Por eso trata de forma distinta a la luz circular izquierda y a la derecha. Hay dos efectos:

- **Birrefringencia:** las dos luces **avanzan a distinta velocidad** dentro de la muestra (distinto índice de refracción). El resultado es que el plano de la luz polarizada **gira**: es la **rotación óptica** del polarímetro de química orgánica. No es lo que se usa en proteínas.
- **Dicroísmo circular (CD):** la muestra **absorbe un poco más** una de las dos luces que la otra (distinto coeficiente de extinción, ε<sub>L</sub> ≠ ε<sub>R</sub>). **Esto es el CD**, y es lo que se usa en proteínas.

## 5.2 Cómo se mide el CD

El aparato es un espectrofotómetro con una pieza más: un **polarizador** que manda a la muestra, alternando muy deprisa, luz circular **izquierda** y luz circular **derecha**, a cada longitud de onda. Mide cuánto absorbe la muestra de cada una y las **resta**:

**ΔA = A<sub>L</sub> − A<sub>R</sub>**

Si la muestra no es quiral, absorbe igual las dos y ΔA = 0. Si es quiral, ΔA es distinto de cero, positivo o negativo según cuál absorba más. **Representar ΔA frente a λ es el espectro de CD.** La diferencia es pequeñísima (una parte entre mil o menos de la absorbancia), por eso hace falta un aparato específico.

[[IMG img/emm03/x_cd.jpg 78% fija]]

**Las unidades: la elipticidad.** Por tradición, el aparato no da ΔA sino la **elipticidad (θ)**, en **miligrados (mdeg)**. La razón: al absorberse más una luz que otra, las dos dejan de ser iguales y, sumadas, la luz que sale ya no gira en un círculo sino en una **elipse**; θ mide lo «aplastada» que está esa elipse. Lo que importa es que **θ es simplemente ΔA multiplicado por un número** (θ = 32,99·ΔA, en grados): dice lo mismo.

[[IMG img/emm03/f_cd_luz.jpg 100%]]
<p class="cap">Antes de la muestra, la luz circular izquierda y la derecha tienen la misma amplitud; si la muestra absorbe más una que otra, salen con amplitudes distintas y, sumadas, dan una elipse.</p>

**Para comparar muestras.** Como θ depende de cuánta proteína hay, para comparar proteínas o concentraciones distintas se divide por la concentración, el camino óptico y el número de residuos: es la **elipticidad molar por residuo**, [θ]<sub>MRW</sub>, en deg·cm²·dmol⁻¹. En los papers verás o esto o directamente los mdeg que da el aparato. Para interpretar un espectro, lo que importa es su **forma** (dónde están los mínimos), no las unidades.

Dos ideas importantes para el examen:

- el CD es una propiedad **intrínseca** de la muestra;
- **solo aparece a las λ donde hay absorción**: si un grupo no absorbe a una λ, no puede dar CD a esa λ.


## 5.3 CD y estructura secundaria (UV lejano, 190–250 nm) <span class="ex">· ha caído en examen</span>

En el **UV lejano** los que absorben son los **enlaces peptídicos** (n→π* a 220 nm y π→π* a 190 nm). Un enlace peptídico aislado casi no da CD, pero en una **hélice** o en una **lámina** cientos de ellos están **ordenados** de forma quiral y repetida, y sus transiciones se acoplan. Por eso **cada estructura secundaria da una «huella» distinta**:

[[IMG img/emm03/f_cd_ref.jpg 75%]]
<p class="cap">Espectros de CD de referencia: hélice α (rojo), lámina β (turquesa) y estructura desordenada (negro). Los números son las λ de los máximos y mínimos que tienes que saberte.</p>

| Estructura | Máximo positivo | Mínimos negativos | Cómo reconocerla |
|---|---|---|---|
| **Hélice α** | **≈ 190 nm** (intenso) | **208–209 y 222 nm** | dos mínimos parecidos, una «W» |
| **Lámina β** | ≈ 195 nm | **≈ 217 nm** (uno solo, más débil) | una «V» ancha; **más variable** (paralela o antiparalela, más o menos retorcida) |
| **Giros** | variable | variable | minoritarios, no se ven solos |
| **Desordenado** | ≈ 0 hacia 220 nm | **≈ 200 nm** (intenso) | un solo pozo profundo a 200 nm y casi nada a 222 |

El primer mínimo de la hélice se da a **208–209 nm**; las dos cifras valen.

[[IMG img/emm03/d25.jpg 60%]]

[[IMG img/emm03/f_cd_estructuras.jpg 80%]]

<p class="cap">Cada estructura con su espectro: una proteína toda α (mioglobina, PDB 1A6M) da la «W» con mínimos a 208 y 222 nm; una toda β (GFP, PDB 1EMA), un mínimo a 217 nm; una desordenada (dibujo de un conjunto de conformaciones), un pozo a 200 nm. Espectros esquemáticos.</p>

**Una proteína real es una mezcla.** Su espectro es la **suma ponderada** de los espectros de referencia (más o menos). Por eso, con programas de **deconvolución**, se estima el **porcentaje** de hélice, lámina y ovillo. Esa estimación es **aproximada** (± 5–10 %), sobre todo para la lámina β. Lo que el CD hace muy bien es **comparar**: si la forma del espectro **cambia** o **no cambia** al añadir algo, al mutar o al calentar.

**La señal a 222 nm** es la más usada: es casi toda de la **hélice α**, así que **[θ]₂₂₂ más negativa = más hélice**. Siguiendo [θ]₂₂₂ frente a la temperatura o al desnaturalizante se obtiene la **curva de fusión** de la estructura secundaria, con su **Tm**.

[[IMG img/emm03/f_cd_tm.jpg 100%]]
<p class="cap">Al calentar, la proteína pasa de espectro de hélice a espectro de ovillo (izquierda). Siguiendo la señal a 222 nm frente a la temperatura sale una sigmoide cuyo punto medio es la Tm (derecha).</p>

<div class="examen" markdown="1">
📌 **Ha salido en examen.** Enero 2026, 1.2: CD en el UV lejano de la apotransferrina con CTAB (**EX-1**). Protimosina α: fracción plegada por CD a 222 nm (**EX-3**). Colágeno: CD a 225 nm frente a T (**EX-5**). CD y fluorescencia con T<sub>m</sub> distintas (**EX-4**). Para practicar: **P3, P4 y P5**.
</div>

### Fundamento para ponerlo en el examen

> **Fundamento del dicroísmo circular.** El CD mide la **diferencia de absorción** entre la luz **polarizada circularmente a la izquierda y a la derecha**, **ΔA = A<sub>L</sub> − A<sub>R</sub>**, que solo es distinta de cero en moléculas **quirales** y solo a las longitudes de onda a las que la molécula **absorbe**. Se expresa como **elipticidad (θ)**, en mdeg, o, normalizada por la concentración, el camino óptico y el número de residuos, como **elipticidad molar por residuo** ([θ]). Las proteínas son quirales por sus **Cα** y por sus **estructuras secundarias** ordenadas (la hélice α es dextrógira). En el **UV lejano (190–250 nm)** absorben los **enlaces peptídicos**, y su ordenación en la cadena da un espectro característico de cada **estructura secundaria**: la **hélice α** tiene un máximo a ~190 nm y **dos mínimos a 208 y 222 nm**; la **lámina β**, un mínimo a **~217 nm**; y el **ovillo desordenado**, un mínimo intenso a **~200 nm**. El espectro de una proteína es una combinación de ellos, y por **deconvolución** se estima el porcentaje de cada estructura. Siguiendo la señal a **222 nm** frente a la temperatura o a un desnaturalizante se obtiene la **curva de desnaturalización** y la **T<sub>m</sub>**. La muestra debe ser **pura**, de concentración conocida, sin agregados y en un tampón **transparente** en el UV lejano, restando el blanco.

### Qué verás según cómo esté la proteína

[[IMG img/emm03/c3_cd_casos1.jpg 92%]]

<p class="cap">Casos 1 y 2: una proteína toda hélice (mioglobina) y una toda lámina (tenascina).</p>

1. **Dos mínimos, a 208 y 222 nm, y un máximo hacia 192 nm:** **hélice α**.
2. **Un solo mínimo hacia 217 nm:** **lámina β**. Suele ser menos intenso que el de la hélice.

[[IMG img/emm03/c3_cd_casos2.jpg 92%]]

<p class="cap">Casos 3 y 4: una cadena desordenada; la mioglobina plegada y desplegada al calentar.</p>

3. **Un mínimo hacia 198 nm y casi nada a 222 nm:** proteína **desordenada** (o desplegada).
4. **[θ]₂₂₂ frente a la temperatura da una sigmoide:** se pierde la hélice al calentar. El punto medio es la **Tm**. Para dar una Tm, el desplegamiento tiene que ser **reversible**.

**Cómo te lo pueden preguntar:** «¿qué estructura secundaria tiene?» (casos 1–3: mira dónde están los mínimos); «¿cambia la estructura con la mutación o el ligando?» (si la forma es la misma, no cambia el tipo de estructura); «¿es estable?» (caso 4).

### Controles

**Para qué sirven.** Que el espectro de CD que comparas sea **solo de la proteína** y que se pueda comparar entre muestras. Bastan dos.

[[IMG img/emm03/c3_ctrl_cd_casos.jpg 92%]]

<p class="cap">Mioglobina (PDB 1A6M), toda hélice. Curvas dibujadas para explicar.</p>

**Control 1 · Restar el tampón.**

- **El problema:** el tampón y la cubeta también dan algo de señal, que se suma a la de la proteína.
- **Qué haces:** mides **el tampón solo**, en la misma cubeta, y lo **restas** del espectro de la muestra.
- **Qué ves:** lo que queda es el espectro de la proteína (aquí, una hélice α).

**Control 2 · Saber la concentración.**

- **El problema:** la elipticidad θ crece con la cantidad de proteína: la misma proteína, el doble de concentrada, da el doble de señal. Así no se pueden comparar dos muestras.
- **Qué haces:** mides bien la **concentración** (por ejemplo, con la absorbancia a 280 nm) y pasas a **elipticidad molar por residuo [θ]** (apartado 5.2).
- **Qué ves:** las dos curvas quedan iguales, como deben, porque es la misma proteína. Solo entonces una diferencia entre muestras significa un cambio de estructura.

## 5.4 CD en el UV cercano (250–320 nm): estructura terciaria <span class="nx">· no ha caído</span>

En el **UV cercano** absorben los **aromáticos** (π→π*, 250–300 nm) y los **disulfuros** (n→σ*, 250–270 nm). Un Trp o una Tyr sueltos en agua casi no dan CD, pero en una proteína **plegada** están **fijos** en un entorno quiral y rígido, y dan **bandas finas** características. Si la proteína pierde la estructura terciaria, esas bandas **desaparecen**. Por eso el UV cercano informa de la **estructura terciaria**.

Lo mismo pasa con un **grupo prostético** que absorba en el visible, como el **hemo** (banda de Soret, hacia 410 nm): solo no da CD, pero dentro de la proteína sí, y esa señal informa de su **entorno**.

[[IMG img/emm03/f_cd_cercano.jpg 100%]]
<p class="cap">Izquierda: el espectro de una proteína real en el UV lejano es una mezcla de los de referencia. Derecha: en el UV cercano la proteína plegada da bandas finas de sus aromáticos, que desaparecen al desplegarse.</p>

**El caso del colágeno** (ha caído en examen: **EX-5**). La triple hélice del colágeno, formada por hélices de tipo **poliprolina II** (levógiras y extendidas, Tema 1), da un espectro con un **máximo positivo pequeño hacia 220–225 nm** y un mínimo negativo intenso hacia 198 nm. Al separarse las tres cadenas, el máximo de 225 nm **desaparece**, así que siguiendo esa banda frente a la temperatura se obtiene la Tm de la triple hélice.

<div class="warn" markdown="1">
**Requisitos de muestra para el CD** (te los pueden pedir en «¿qué requisitos debe cumplir la muestra?»):

- Proteína **pura** (cualquier contaminante con estructura suma su señal) y con la **concentración exacta** (sin ella, [θ] no vale).
- Tampones **transparentes** por debajo de 200 nm: fosfato o fluoruro; evitar **cloruro**, imidazol, DTT o Tris a altas concentraciones, que absorben en el UV lejano.
- **Sin agregados**: dispersan la luz y deforman el espectro (enlaza con el Tema 2).
- **Medir el tampón solo** (con el ligando, si lo hay) y **restarlo**: es el «Only CTAB» de Enero 2026.
</div>

### Fundamento para ponerlo en el examen

> **Fundamento del CD en el UV cercano.** Entre **250 y 320 nm** absorben las cadenas laterales **aromáticas** (Trp, Tyr, Phe) y los **puentes disulfuro**. Libres en disolución casi no dan CD, pero en una proteína **plegada** quedan **fijos en un entorno quiral y rígido** y dan bandas finas características. Por eso el espectro en el UV cercano es una **huella de la estructura terciaria**: si la proteína pierde el empaquetamiento (por ejemplo, en un **glóbulo fundido**, que conserva la estructura secundaria), esas bandas **desaparecen** aunque el CD en el UV lejano se mantenga. Del mismo modo, un **grupo prostético** que absorbe en el visible (como el **hemo**) da CD cuando está dentro de la proteína, y su señal informa de su **entorno**.

# 6.Espectroscopia infrarroja (IR) <span class="nx">· no ha caído</span>

## 6.1 El enlace como un muelle

Un enlace entre dos átomos se comporta como un **muelle** con dos bolas: si lo estiras, tira hacia atrás con una fuerza proporcional a lo que lo has estirado (**ley de Hooke, F = −k·Δx**). Así que **vibra** con una frecuencia que depende de lo **duro** que sea el muelle (la constante de fuerza **k**, mayor en un doble enlace que en uno sencillo) y de lo **pesadas** que sean las bolas (la masa **m**): **ω₀ = √(k/m)** (el oscilador armónico simple). La luz infrarroja tiene justo la energía de estas vibraciones, y cada enlace absorbe a **su** frecuencia.

[[IMG img/emm03/x_ir.jpg 80% fija]]

Dos ideas:

- Para que una vibración absorba en el IR tiene que **cambiar el reparto de cargas** (el dipolo) de la molécula. Por eso el C=O, que es muy polar, absorbe muchísimo.
- Los tipos de vibración son la **tensión** (estiramiento, el enlace se alarga y se acorta; simétrica o asimétrica) y la **deformación** (flexión, cambia el ángulo).

En IR no se habla de λ sino de **número de onda** (cm⁻¹, el inverso de λ): **más cm⁻¹ = más energía = vibración más rápida**.

## 6.2 La banda amida I y la estructura secundaria

<div class="examen" markdown="1">
El IR **todavía no ha salido** en los exámenes que tenemos, pero está en el temario.
</div>

El enlace peptídico tiene varias bandas, y la importante es la **banda amida I (1600–1700 cm⁻¹)**. Es una vibración **concertada** de **tensión del C=O** (la mayor parte), **flexión del C–N–H** y **tensión del N–H**. Es sensible a:

- los **puentes de hidrógeno**: si el O del C=O está formando un puente de H, el muelle se **«ablanda»** (k menor) y vibra a **menos cm⁻¹**;
- el **acoplamiento entre los dipolos** de enlaces peptídicos vecinos, que depende de cómo estén ordenados.

[[IMG img/emm03/r_anti.jpg 60%]]

<p class="cap">Los C=O que vibran en la banda amida I, en una lámina β real (proteína G, PDB 1PGA). Cada C=O (rojo) está unido por un puente de H (naranja) a un N–H de la otra hebra: ese puente de H «ablanda» el muelle y baja la frecuencia.</p>

Como en una hélice, en una lámina y en un ovillo los C=O forman puentes de H distintos y están ordenados de forma distinta, **la amida I da la estructura secundaria**, igual que el CD:

| Estructura | Amida I | Otro rango habitual |
|---|---|---|
| **Hélice α** | **1650–1658 cm⁻¹** | 1650–1660 |
| **Lámina β** | **1620–1640 cm⁻¹** | 1630 |
| **β antiparalela** | gran desdoblamiento: **1625 y 1688 cm⁻¹** | — |
| **Ovillo** | **1675 cm⁻¹** | 1680–1700 |

[[IMG img/emm03/f_ir_amida.jpg 75%]]
<p class="cap">Posición de la banda amida I según la estructura secundaria. La lámina β tiene la frecuencia más baja (sus C=O forman puentes de H muy fuertes) y la antiparalela da además una banda débil a 1688 cm⁻¹.</p>

Además está la tensión **N–H** (≈ 3290–3300 cm⁻¹ en hélice y lámina; 3400 en ovillo) y la **amida II** (C–N–H, hacia 1520–1540). Y el ejemplo del panel A: una serie de espectros con dos bandas de **lámina β** (1626 y 1643 cm⁻¹) y una de **ovillo** (1679 cm⁻¹), cuya proporción va cambiando: así se sigue, por IR, cómo una proteína **gana o pierde lámina β** (por ejemplo, al formar agregados o fibras).

[[IMG img/emm03/d29.jpg 60%]]
<p class="cap">Ley de Hooke, tabla de frecuencias y espectros de la banda amida I con las zonas de lámina β y de ovillo.</p>

**Ojo:** el **agua absorbe muchísimo hacia 1640 cm⁻¹**, justo encima de la amida I. Por eso las proteínas se miden en **D₂O** o en capas muy finas.

**IR frente a CD:** el CD es mejor para la **hélice α**; el IR es mejor para la **lámina β** y funciona con muestras que el CD no admite (**agregados, fibras amiloides, membranas, sólidos**). El **FTIR-2D** (correlación bidimensional) sirve para ver **en qué orden** cambian las distintas bandas en una transición.

### Fundamento para ponerlo en el examen

> **Fundamento de la espectroscopia infrarroja.** La radiación **infrarroja** excita las **vibraciones de los enlaces** (tensión y deformación); cada enlace vibra, como un muelle, a una frecuencia que depende de su **constante de fuerza** y de las **masas** de los átomos, y solo absorbe si la vibración **cambia el momento dipolar**. Los espectros se expresan en **número de onda (cm⁻¹)**. En las proteínas, la banda más informativa es la **amida I (1600–1700 cm⁻¹)**, debida sobre todo a la **tensión del C=O** del enlace peptídico. Su frecuencia depende de los **puentes de hidrógeno** del C=O y del **acoplamiento** entre enlaces peptídicos vecinos, que son distintos en cada **estructura secundaria**: **hélice α ~1650–1658 cm⁻¹**, **lámina β ~1620–1640 cm⁻¹** (con una banda adicional a ~1688 cm⁻¹ si es antiparalela) y **ovillo ~1675 cm⁻¹**. Por eso da la **estructura secundaria**, sobre todo la **lámina β**, y funciona con muestras que el CD no admite (**agregados, fibras amiloides, membranas, sólidos**). Como el agua absorbe hacia 1640 cm⁻¹, se mide en **D₂O** o en capas muy finas.

# 7.Absorción de rayos X (XAS): solo lo justo <span class="nx">· solo leer</span>

Esta técnica **no ha caído nunca**.

Un fotón de rayos X con la energía justa **arranca un electrón de una capa interna** (K, L o M) de un átomo concreto, normalmente un **metal** de una metaloproteína. Ese electrón (el **fotoelectrón**) sale como una **onda** y **rebota** en los átomos vecinos (los ligandos). La onda que sale y la que vuelve **interfieren** (de forma constructiva o destructiva según la distancia), y eso hace que el coeficiente de absorción **oscile** por encima del umbral. Por eso el espectro tiene dos regiones:

[[IMG img/emm03/f_xas.jpg 92%]]

<p class="cap">Dibujo propio de un espectro de absorción de rayos X: el salto (umbral) y lo que hay justo alrededor es el XANES; las oscilaciones de después son el EXAFS, y salen de que la onda del electrón arrancado rebota en los átomos vecinos.</p>

- **XANES** (hasta ≈ 40 eV por encima del umbral; predomina la **dispersión múltiple**): la **posición del umbral** da el **estado de oxidación** del metal y, con el **pre-pico**, su **geometría** de coordinación y su estado de espín.
- **EXAFS** (de ≈ 40 eV hasta 1 keV; predomina la **dispersión simple**): con su **transformada de Fourier** se obtiene una función de distribución radial y, ajustándola a un modelo, el **número de ligandos (N)**, sus **distancias (R)** con mucha precisión y el **desorden** (factor de Debye-Waller, Δσ²).

[[IMG img/emm03/r3_cu.jpg 50%]]

<p class="cap">Lo que «ve» el XAS: el entorno del metal. Plastocianina (PDB 1PLC), con el Cu (esfera) unido a His37, Cys84, His87 y Met92. El EXAFS daría cuántos ligandos tiene (N = 4) y a qué distancia está cada uno; el XANES, si el cobre es Cu⁺ o Cu²⁺.</p>

**Pros:** información **local de alta resolución** del entorno del metal, en **cualquier estado** (disolución, polvo, cristales) y permite análisis cinéticos. **Contras:** difícil de interpretar, solo ve el entorno del metal y necesita un **sincrotrón**.

### Fundamento para ponerlo en el examen

> **Fundamento del XAS.** La **espectroscopia de absorción de rayos X** usa rayos X de un **sincrotrón** con la energía justa para **arrancar un electrón de una capa interna** (K, L o M) de un átomo concreto, normalmente el **metal** de una metaloproteína. El **fotoelectrón** sale como una onda que **rebota en los átomos vecinos** y **interfiere** con la onda saliente, lo que modula la absorción. En la región **XANES**, cerca del umbral, la **posición del umbral** da el **estado de oxidación** del metal y el pre-pico, su **geometría** de coordinación. En la región **EXAFS**, a energías mayores, la transformada de Fourier da una distribución radial de la que se obtienen el **número de ligandos**, sus **distancias** al metal con gran precisión y el **desorden**. Da información **local de alta resolución** del entorno del metal en cualquier estado de la muestra (disolución, polvo, cristal).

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

# 9.Ejercicios propuestos: papers reales, formato de examen

Son como las preguntas del examen: una figura original de un paper, el contexto del experimento y **dos o tres preguntas**. **Las figuras solo tienen lo que se explica en este tema** (fluorescencia del Trp, apagamiento, FRET y CD), y todo se razona con la teoría de los apartados 4 y 5. Las figuras son de acceso abierto con licencia CC BY, que permite reproducirlas citando la fuente. Las soluciones están en el apartado 10. Hazlos antes que los de examen.

##### P1 · CD1d y detergentes: fluorescencia del Trp

<div class="enun" markdown="1">
**Qué es la CD1d.** Es una proteína de la superficie de algunas células del sistema inmunitario. Su trabajo es **enseñar lípidos** a los linfocitos T para que los reconozcan. Los lleva metidos en un **surco hidrofóbico**, con las colas grasas dentro y la cabeza asomando (figura a: los Trp en rosa y un lípido en azul).

**Por qué hay detergentes.** Cuando se produce la CD1d para estudiarla, sale de las células que la fabrican con el surco **ya ocupado, pero por lípidos cualquiera** de esas células. Para estudiar un lípido concreto hay que **cambiárselo**: se añade el lípido que interesa y se deja que sustituya a los que traía. El problema es que los lípidos **no se disuelven en agua**, así que se añaden **disueltos en un detergente**. Un detergente es una molécula parecida a un lípido, con una cabeza polar y una cola hidrofóbica. Por encima de una concentración llamada **CMC** (concentración micelar crítica), sus moléculas se juntan en **micelas**: bolitas con las colas hacia dentro, donde se disuelve el lípido.

**La pregunta del experimento.** Como los detergentes se parecen a los lípidos, puede que **ellos mismos se metan en el surco** de la CD1d y estorben. Para comprobarlo, un grupo de investigadores midió la **fluorescencia del Trp** de la CD1d (excitando a 285 nm) con concentraciones crecientes de cada detergente. La figura b representa el cambio relativo de fluorescencia, (F − F₀)/F₀, frente a la concentración de detergente; la línea de puntos vertical marca la **CMC** de cada uno (la concentración a partir de la cual el detergente forma micelas), y la curva roja es un ajuste a una curva de unión, con su K<sub>D</sub>.
</div>

[[IMG img/emm03/pr3_cd1d_itf.jpg 62% fija]]
<p class="cap src">Figura original: Miles, Finn y McShan (2026) <i>Protein Sci.</i> 35, e70417, fig. 2 (CC BY).</p>

<div class="enun" markdown="1">
**a)** Explique el fundamento de la técnica. ¿Por qué la señal puede **subir** con unos detergentes y **bajar** con otros? **(1 punto)**

**b)** Explique de forma razonada el resultado. ¿Qué detergentes se unen a la proteína? ¿Se unen como moléculas sueltas o como micelas? Comente el caso del **LDAO**. **(1,5 puntos)**
</div>

*Paper:* Miles, U. Z., Finn, M. G. y McShan, A. C. (2026) «Detergents alter the stability and lipid binding properties of the CD1d immunoreceptor». *Protein Sci.* 35, e70417. DOI 10.1002/pro.70417.

##### P2 · SRSF1 y ARN: FRET de molécula única

<div class="enun" markdown="1">
**Qué es la SRSF1.** Es una proteína que se une al ARN mensajero y ayuda a cortarlo y empalmarlo (*splicing*). Tiene dos partes:

- dos dominios **plegados** que se unen al ARN, el **RRM1** y el **RRM2** (juntos, **RRM12**);
- una cola **desordenada**, sin estructura fija, llena de argininas y serinas: el **dominio RS**. Las argininas le dan mucha **carga positiva**, y el ARN es muy **negativo** (por sus fosfatos), así que se atraen.

En la célula, una **quinasa** (una enzima que pone fosfatos) fosforila las serinas del dominio RS. Cada fosfato añade carga negativa, y la proteína fosforilada (**pSRSF1**) pasa a tener carga neta **negativa**. La pregunta es cómo afecta cada parte, y la fosforilación, a la forma en que la proteína agarra el ARN.

**El experimento.** Un ARN de cadena sencilla es flexible: sus dos extremos pueden estar cerca (si el ARN se encoge) o lejos (si se estira). Un grupo de investigadores le puso un **fluoróforo donador** en un extremo y un **aceptor** en el otro, de modo que el FRET dice **lo cerca que están los extremos**. Si una proteína se une al ARN y lo encoge o lo estira, el FRET cambia. Midieron el **FRET de molécula única** del ARN a 50 pM, solo y con distintas partes de la proteína. Figura: **(c)** histogramas de eficiencia de transferencia del ARN solo y con los dos RRM (RRM12), con el dominio RS, con la SRSF1 completa y con la pSRSF1 (los asteriscos y los recuadros marcan agregados: no hace falta interpretarlos); **(d)** fracción de ARN unido frente a la concentración de SRSF1, con los histogramas de la valoración en el recuadro.
</div>

[[IMG img/emm03/pr3_srsf1_cd.jpg 84% fija]]
<p class="cap src">Figura original: Synakewicz <i>et al.</i> (2026) <i>Nat. Commun.</i> 17, 11278, fig. 1c–d (CC BY).</p>

<div class="enun" markdown="1">
**a)** Explique el fundamento de la técnica y sus conclusiones sobre los resultados de la figura. **(1,25 puntos)**

**b)** Para hacer estos experimentos, ¿qué requisitos deben cumplir las muestras? Explique brevemente qué controles haría para comprobar que los cumplen. **(1 punto)**
</div>

*Paper:* Synakewicz, M. *et al.* (2026) «Phosphorylation tunes electrostatically driven protein-RNA interactions». *Nat. Commun.* 17, 11278. DOI 10.1038/s41467-026-77886-2.

##### P3 · VP6 de rotavirus: CD y fluorescencia al calentar

<div class="enun" markdown="1">
**Qué es la VP6.** El rotavirus (el virus que da diarreas graves en niños) está envuelto en una **cápside**: una cáscara hecha de muchas copias de unas pocas proteínas. La **VP6** es la proteína de una de sus capas. Para estudiarla más fácilmente, un grupo de investigadores fabricó en bacterias solo un trozo de ella, el **dominio de cabeza** (la parte que queda hacia fuera de la capa), que tiene sobre todo **lámina β**.

**El experimento.** Para ver **cómo de estable** es y **cómo se despliega**, lo calentaron de 20 a 90 °C siguiéndolo con dos técnicas a la vez, y después lo volvieron a enfriar para ver si recuperaba su estructura. Figura: **(A)** espectros de CD y **(B)** espectros de fluorescencia del Trp a 20 °C, a 90 °C, al volver a enfriar a 20 °C y tras una noche a 4 °C; **(C)** elipticidad a 218 nm (rojo) y fluorescencia a 340 y 355 nm (azul y verde) frente a la temperatura.
</div>

[[IMG img/emm03/pr3_vp6_abc.jpg 80% fija]]
<p class="cap src">Figura original: Strachan, Mashapa y Gildenhuys (2024) <i>Biosci. Rep.</i> 44, BSR20232178, fig. 3A–C (CC BY; recortado el panel D).</p>

<div class="enun" markdown="1">
**a)** ¿Qué parte de la estructura sigue cada técnica? ¿Por qué el CD se sigue a 218 nm y no a 222 nm? **(0,75 puntos)**

**b)** Explique de forma razonada el panel C. ¿Coinciden las dos técnicas? ¿Se despliega la proteína en un solo paso? **(1 punto)**

**c)** Con los paneles A y B, ¿es reversible el desplegamiento? **(0,75 puntos)**
</div>

*Paper:* Strachan, Mashapa y Gildenhuys (2024) «Spectroscopic analysis of the bacterially expressed head domain of rotavirus VP6». *Biosci. Rep.* 44, BSR20232178. DOI 10.1042/BSR20232178.

##### P4 · Albúmina y eupatorina: apagamiento, FRET y CD

<div class="enun" markdown="1">
**Qué es la albúmina.** La **seroalbúmina** es la proteína más abundante de la sangre y **transporta** muchas moléculas poco solubles, entre ellas fármacos: los lleva pegados y los va soltando. Si un fármaco se une a la albúmina, eso cambia cuánto fármaco libre llega a los tejidos, así que siempre se estudia. Se suele usar la de vaca (**BSA**). Tiene **dos Trp**: uno en la superficie y otro en un bolsillo hidrofóbico donde se unen muchos fármacos.

**La molécula que se estudia.** La **eupatorina** es un **flavonoide**, un compuesto de las plantas que se está estudiando como posible fármaco. Los flavonoides absorben luz en el UV cercano, cerca de donde emite el Trp.

**El experimento.** Para saber si la eupatorina se une a la BSA, un grupo de investigadores excitó la BSA a 280 nm y fue añadiendo eupatorina, midiendo cómo cambiaba la fluorescencia de sus Trp. Figura: **(A)** espectros de emisión de la BSA sola (a) y con cantidades crecientes de eupatorina (b→i); (j) es la eupatorina sola. **(B)** Representación de Stern-Volmer a tres temperaturas. **(C)** Emisión de la BSA (a) y absorción de la eupatorina (b). **(D)** CD en el UV lejano de la BSA sola y con 1, 4 y 8 eupatorinas por cada BSA.
</div>

[[IMG img/emm03/pr3_bsa.jpg 86% fija]]
<p class="cap src">Figura original: Xu <i>et al.</i> (2013) <i>Int. J. Mol. Sci.</i> 14, 14185, figs. 2, 3, 7 y 9 (CC BY).</p>

<div class="enun" markdown="1">
**a)** Explique de forma razonada los paneles A y B. ¿Se une la eupatorina a la BSA? **(1,25 puntos)**

**b)** ¿Qué condiciones hacen falta para que haya FRET entre el Trp y la eupatorina? ¿Cuáles muestra el panel C? **(0,75 puntos)**

**c)** Explique de forma razonada el panel D. **(0,5 puntos)**
</div>

*Paper:* Xu, H. *et al.* (2013) «Characterization of the interaction between eupatorin and bovine serum albumin by spectroscopic and molecular modeling methods». *Int. J. Mol. Sci.* 14, 14185–14203. DOI 10.3390/ijms140714185.

##### P5 · Citocromo c: CD en el UV lejano y en el visible

<div class="enun" markdown="1">
**Qué es el citocromo c.** Es una proteína pequeña de la mitocondria que **transporta electrones**. Es sobre todo de **hélice α** y lleva un **hemo** (un anillo con un hierro en el centro, el que acepta y cede el electrón). El hemo absorbe en el **visible**, hacia 410 nm, y por eso la proteína es roja.

**Qué se quiere saber.** En la célula, algunas lisinas del citocromo c pueden **acetilarse**: se les pega un grupo acetilo en la cadena lateral, y la lisina **pierde su carga positiva**. Como no es fácil tener la proteína acetilada pura, se fabrican **mutantes que lo imitan**: se cambia la lisina (K) por **glutamina** (Q), que tiene un tamaño parecido pero **sin carga**, o por **alanina** (A), que quita la cadena lateral. Un grupo de investigadores lo hizo con dos lisinas (K8A, K8Q, K53A y K53Q) y quiso comprobar si las mutaciones cambian la estructura. Para ello midió el CD en **(A)** el UV lejano y **(B)** el visible. Los autores concluyen que las mutaciones tienen «un efecto despreciable sobre el entorno del hemo».
</div>

[[IMG img/emm03/pr3_cyc_cd.jpg 70% fija]]
<p class="cap src">Figura original: Márquez <i>et al.</i> (2021) <i>FEBS Open Bio</i> 11, 3304, fig. 4 (CC BY).</p>

<div class="enun" markdown="1">
**a)** ¿Qué información da el CD en cada región de la figura? **(0,75 puntos)**

**b)** Explique de forma razonada el panel A. ¿Qué precaución tendría antes de decir que el K8Q tiene «más hélice»? **(0,75 puntos)**

**c)** Explique de forma razonada el panel B. ¿Está de acuerdo con la conclusión de los autores? **(0,75 puntos)**
</div>

*Paper:* Márquez, I. *et al.* (2021) «Structural and functional insights into lysine acetylation of cytochrome c using mimetic point mutants». *FEBS Open Bio* 11, 3304–3323. DOI 10.1002/2211-5463.13284.

# 10.Soluciones de los ejercicios propuestos

Cada apartado lleva una **«Respuesta de 10»**, escrita como la pondrías en el examen.

### P1 · CD1d y detergentes

[[IMG img/emm03/c3_p1.jpg 52%]]
<p class="cap">Debajo, lo que pasa en cada tipo de curva, con el número de su panel (CD1d humana con la β2m, PDB 1ZT4; los Trp del surco, en rosa).</p>

> **a) Respuesta de 10.** Es **fluorescencia intrínseca del Trp**. El Trp absorbe hacia 280 nm y emite hacia 330–350 nm, y su emisión depende de su **entorno**: enterrado en un sitio hidrofóbico emite más y hacia el azul; expuesto al agua o cerca de un grupo que la apaga, emite menos. Varios Trp de la CD1d están en el **surco**, así que si un detergente se mete en él, o cambia la forma de la proteína, la fluorescencia cambia. Puede **subir** si los Trp quedan más protegidos o más lejos de los grupos que los apagaban, y **bajar** si quedan más expuestos o el detergente los apaga. Por eso se representa (F − F₀)/F₀, que puede ser positivo o negativo.

> **b) Respuesta de 10.** Dan una **curva de unión** que llega a una meseta el **Tween 20, el Tween 80, el Brij-35, el DDM y el CTAB** (la señal sube) y el **SDS** (la señal baja): se unen a la proteína. En casi todos, la curva se completa **antes de la línea de la CMC**, cuando todavía no hay micelas: lo que se une son **moléculas sueltas** de detergente, probablemente en el surco hidrofóbico, donde iría la cola del lípido. El **desoxicolato** y el **ODG** no cambian la señal (puntos al azar alrededor de 0): no se unen, o su unión no afecta a los Trp, y el CHAPS solo sube un poco al final. El **LDAO** no cambia nada hasta su **CMC** y entonces la señal sube de golpe: no se une como molécula suelta, y lo que se ve es el efecto de las **micelas**, que perturban la proteína. Por eso su «K<sub>D</sub> > 10 000 µM» no es una afinidad real.

Ojo: en el panel del DDM pone K<sub>D</sub> = 251,4 µM, pero la mitad de su subida está hacia **5 × 10⁻⁵ M** (≈ 50 µM). El valor que cuadra con la curva es ≈ 50 µM; el «2» delante sobra.

### P2 · SRSF1 y ARN

> **a) Respuesta de 10.** Es **FRET de molécula única**. Un fluoróforo **donador** excitado pasa su energía, sin emitir luz, a un **aceptor** cercano, y la eficiencia de esa transferencia, E = 1/[1 + (r/R₀)⁶], depende mucho de la **distancia** r entre los dos: es una regla para distancias de unos 2–10 nm. Con el ARN a pM, por el foco del láser pasa **una molécula cada vez**, y con los fotones del donador y del aceptor se calcula la E de cada una. El histograma muestra las **poblaciones** que hay, no un promedio. Aquí E mide lo **cerca que están los dos extremos del ARN**. El ARN solo da E ≈ **0,45**. Con los **RRM12** baja un poco (**0,41**): los dominios plegados se unen al ARN y lo **estiran** algo. Con el **dominio RS** sube mucho (**0,78**): el ARN se **compacta**. Con la **SRSF1 completa**, **0,71**: domina el efecto del dominio RS. Con la **pSRSF1**, **0,41**, igual que con los RRM solos: fosforilado, el dominio RS ya no compacta el ARN. En el panel d, durante la valoración hay **dos picos** (ARN libre y unido); la fracción unida es el área del pico de E alta, y la mitad del ARN está unido a **0,48 nM** de SRSF1: una afinidad **muy alta**.

[[IMG img/emm03/c3_p2.jpg 80%]]
<p class="cap">Debajo, el ARN marcado (donador amarillo, aceptor rojo) en cada histograma, con el número de su pico: libre, con los RRM (dominios RRM de SRSF1, PDB 1X4A y 2O3D) y con el dominio RS desordenado, que lo compacta.</p>

> **b) Respuesta de 10.** El ARN tiene que llevar **un donador y un aceptor** en posiciones conocidas (aquí, los dos extremos), y el marcaje **no debe cambiar la unión**. Las muestras tienen que estar **puras**, sin fluoróforo suelto ni **agregados**, y muy **diluidas** (pM), para que pase una sola molécula cada vez por el foco. Controles: el **ARN solo** como referencia; una muestra **solo con donador**, para ver dónde cae E = 0 y corregir la luz que se cuela de un canal a otro; y comprobar con ARN sin marcar (por ejemplo, compitiendo con el marcado) que el marcaje no cambia la afinidad. Los agregados se descartan porque se ven como poblaciones aparte (los asteriscos de la figura).

### P3 · VP6 de rotavirus

[[IMG img/emm03/c3_p3.jpg 80%]]
<p class="cap">Debajo, el dominio de cabeza de la VP6 (PDB 1QHD) en cada zona del panel C, con su número: plegado, en el intermediario y desplegado.</p>

> **a) Respuesta de 10.** El **CD en el UV lejano** sigue la **estructura secundaria** de toda la proteína. Se mide a **218 nm** porque la proteína es sobre todo **lámina β**, que tiene su mínimo hacia 217 nm (222 nm es la banda de la hélice α). La **fluorescencia del Trp** sigue la **estructura terciaria** alrededor de los Trp: cuando quedan expuestos al agua, la emisión baja y su máximo se desplaza al rojo, de 340 hacia 355 nm.

> **b) Respuesta de 10.** El CD a 218 nm se hace **menos negativo** (se pierde lámina β) en **dos pasos**: uno entre ≈ 45 y 60 °C, una meseta entre 60 y 68 °C y otro más brusco entre 68 y 80 °C. Dos transiciones con una meseta indican que hay un **intermediario**: la proteína **no** se despliega en un solo paso. La fluorescencia, en cambio, baja **de forma continua** en todo el intervalo, sin escalones, y **no coincide** con el CD. La intensidad de fluorescencia baja al calentar aunque la proteína no cambie, así que a una sola longitud de onda es una mala sonda: es mejor seguir el desplazamiento del máximo o el cociente entre 355 y 340 nm. Con las dos técnicas sin coincidir y dos transiciones en el CD, **no es un desplegamiento de dos estados**.

> **c) Respuesta de 10.** **No es reversible.** Al volver a enfriar a 20 °C, e incluso tras una noche a 4 °C, el espectro de CD (A) **no recupera** el de la proteína a 20 °C: se queda como a 90 °C, y el de 4 °C pierde todavía más. La fluorescencia (B) tampoco: se queda en unos dos tercios de la intensidad y con el **máximo desplazado al rojo** (de ≈ 340 a ≈ 347 nm), es decir, con los Trp **más expuestos al agua**. La proteína desplegada no vuelve a plegarse; lo más probable es que **agregue** al calentar.

### P4 · Albúmina y eupatorina

[[IMG img/emm03/c3_p4.jpg 80%]]
<p class="cap">Debajo, la BSA (PDB 4F5S) sola y con la eupatorina en el bolsillo del Trp213, con el número de su curva: el complejo apaga el Trp.</p>

> **a) Respuesta de 10.** Al añadir eupatorina, la **fluorescencia del Trp baja** (A, de a a i): hay **apagamiento**. El **máximo no se mueve** (≈ 335 nm): el entorno del Trp no cambia de polaridad, la proteína no se despliega alrededor de él. La eupatorina sola (j) casi no emite, así que no estorba. En la gráfica de **Stern-Volmer** (B), F₀/F sube en línea recta con la concentración de eupatorina, y la **pendiente baja al subir la temperatura** (288 K > 298 K > 308 K). En un apagamiento **dinámico** (por choques), al calentar hay más choques y la pendiente subiría; aquí baja, así que es **estático**: la eupatorina forma un **complejo** con la BSA, que se deshace un poco al calentar. Por tanto, **sí se une**.

> **b) Respuesta de 10.** Para que haya FRET hace falta un **donador fluorescente** (el Trp), que la **emisión del donador se solape con la absorción del aceptor**, y que los dos estén **cerca** (unos pocos nm) y con una orientación adecuada. El panel C muestra el **solapamiento**: la eupatorina absorbe entre 300 y 380 nm, justo donde emite el Trp. Si la eupatorina se une cerca de un Trp, puede haber FRET. La distancia no se ve en esta figura, y con dos Trp la señal es la suma de los dos.

> **c) Respuesta de 10.** El espectro tiene **dos mínimos, a 208 y 222 nm**: la BSA es sobre todo **hélice α**. Al añadir eupatorina, la **forma no cambia** y solo baja algo la **intensidad**, sobre todo con 8 eupatorinas por BSA (curva d): la proteína **sigue siendo α**, pero pierde **una parte** de sus hélices. Con 1 eupatorina por BSA casi no cambia nada.

### P5 · Citocromo c

[[IMG img/emm03/c3_p5.jpg 80%]]
<p class="cap">Debajo, el citocromo c humano (PDB 3ZCF) con su hemo y, en amarillo, la Lys8 y la Lys53, con el número de su región del CD: las hélices (A) y el hemo (B).</p>

> **a) Respuesta de 10.** El CD mide la diferencia de absorción entre la luz circular izquierda y la derecha. En el **UV lejano** (A) absorben los **enlaces peptídicos**, y la señal da la **estructura secundaria**. En el **visible** (B) absorbe el **hemo** (banda de Soret, hacia 400–410 nm). El hemo solo no da CD, pero dentro de la proteína sí, y la señal depende de **cómo está colocado y de lo que le rodea**: informa del **entorno del hemo**.

> **b) Respuesta de 10.** Todos los espectros tienen la **misma forma**: un máximo hacia 193 nm y dos mínimos a 208 y 222 nm, típicos de la **hélice α**. Las mutaciones **no cambian el tipo de estructura**. El K8Q, y algo menos el K53A y el K53Q, dan una señal **más intensa**, pero está en **mdeg**, sin dividir por la concentración: un error pequeño en la concentración da diferencias así. Antes de decir que tiene «más hélice» habría que pasarlo a **elipticidad por residuo** con una concentración medida con precisión.

> **c) Respuesta de 10.** En la zona del hemo, todos dan la **misma forma**: una banda **positiva hacia 403 nm** y una **negativa hacia 415 nm**. El entorno del hemo es, en lo esencial, **el mismo**. Hay diferencias pequeñas: el **K8A** tiene la banda de 415 nm más profunda, y el K53A se separa de los demás por encima de 440 nm. Así que la conclusión es razonable para el K53Q, el K8Q y, en buena parte, el K53A, pero el K8A sí cambia algo el entorno del hemo: decir que el efecto es «despreciable» en todos es demasiado.

# 11.Ejercicios de examen resueltos

Aquí están los apartados de examen que **se pueden hacer enteros con este tema**. Si una pregunta tiene otros apartados de técnicas que aún no has visto, se dice en qué tema se hacen. La única pregunta de fluorescencia que no está aquí es la de **Diciembre 2019, pregunta 2** (fluorescencia, DSC y DLS de una proteína de membrana): de este tema solo aporta una frase, así que se hace entera en el **Tema 9**, EX-1.

#### Tipo A · Fluorescencia de Trp y CD con un ligando

##### EX-1 · Enero 2026

<div class="enun" markdown="1">
**1.** El equipo del Prof. Saptarshi Mukherjee (Pradesh, IN) ha estudiado la actividad tipo «*esterasa*» de la forma *apo* (sin hierro) de la transferrina sérica humana, cuya estructura se muestra a la derecha.

**1.2.** En su estudio, comienzan analizando el efecto de **4 agentes surfactantes** diferentes —bromuros de Hexadecil-trimetilamonio (CTAB), dodecil-trimetilamonio (DTAB), tetradecil-trimetilamonio (TTAB) y, también, SDS— sobre la proteína, haciendo valoraciones, como lo que se muestra parcialmente (Flu = fluorescencia) debajo de este texto.

Explique brevemente el fundamento de las dos técnicas empleadas **(0,5 puntos)**. Luego, interprete y razone los resultados, teniendo en cuenta que CMC es la concentración a partir de la cual un detergente comienza a formar micelas. **(1 punto)**
</div>

[[IMG img/emm03/ex_ene26_figs.jpg 96%]]
<p class="cap">(a) Espectros de CD de la apo-hTF con concentraciones crecientes de CTAB. (b) y (e) Fluorescencia de Trp.</p>

<div class="enun" markdown="1">
**1.3.** Dibuje un esquema que explique en detalle la interpretación que usted ha hecho de los resultados, explicando lo que sucede durante las valoraciones de los detergentes **(0,5 puntos)**, y haga un pie de figura al mismo que sea realmente informativo y ayude a interpretarlo **(0,5 puntos)**.

*(Puntuación máxima: 3,0 puntos)*
</div>

El apartado **1.1** (describir la estructura de la transferrina) se hace en el **Tema 1**, EX-1.

###### Apartado 1.2: fundamento de las dos técnicas e interpretación

**Cómo se lee cada figura:**

1. **Figura a (CD con CTAB de 0 a 3 mM).** La proteína sola (verde oscuro) tiene un **mínimo hacia 209 nm** y un **hombro hacia 220 nm**: tiene **hélices α**, mezcladas con láminas β, como corresponde a una proteína α/β (apartado 5.3). Al añadir CTAB, el mínimo de 208 nm se hace **algo más negativo** (de ≈ −10 500 a ≈ −12 300) y se desplaza un poco hacia λ más cortas (la flecha), mientras que la zona de 222 nm **casi no cambia**. La forma del espectro **se mantiene**: **no se despliega**, porque un despliegue daría un pozo a 200 nm y la pérdida de la banda de 222 nm. Es un **cambio pequeño** de estructura secundaria. La línea rosa (**solo CTAB**) es el **control**: el surfactante solo no da señal, así que todo lo que se ve es de la proteína.
2. **Figura b (fluorescencia con TTAB de 0 a 15 mM).** Fíjate en dos cosas a la vez. **La intensidad sube mucho** (de ≈ 1,3 a ≈ 3,8 × 10⁷, unas 3 veces). Y **el máximo se corre al rojo**, de ≈ **332 nm** (morado, sin TTAB) a ≈ **350 nm** (curvas de arriba). Un máximo a 330 nm es el de un Trp **enterrado** en un entorno apolar; a 350 nm, el de un Trp **expuesto al agua** (apartado 4.3). Así que el surfactante **afloja la estructura terciaria** alrededor de los Trp: quedan **más expuestos** y, a la vez, **lejos de los grupos que los apagaban** dentro de la proteína (apartado 4.4), por eso emiten más. Las curvas **amarillas** (las de más TTAB) vuelven a bajar un poco: es la bajada de la región posmicelar que se ve en la figura e.
3. **Figura e (intensidad frente a [surfactante], escala log).** Las curvas de los tres surfactantes **catiónicos** tienen la **misma forma**, en tres tramos:
    - por debajo de la **CAC** (*concentración de agregación crítica*: cuando el surfactante empieza a **unirse en grupo** sobre la proteína), la fluorescencia **no cambia**;
    - entre la **CAC** y la **CMC** (**región premicelar**) **sube mucho**: los monómeros de surfactante se van uniendo a la proteína;
    - por encima de la **CMC** (**región posmicelar**) **baja algo**: el surfactante sobrante forma **micelas libres**.
4. **Compara los surfactantes.** CTAB, TTAB y DTAB tienen la **misma cabeza** (trimetilamonio, **positiva**) y solo cambia la **longitud de la cola**: C16, C14 y C12. La CAC y la CMC van **CTAB < TTAB < DTAB** (≈ 0,04, 0,3 y 2 mM de CAC): **cuanto más larga y más hidrofóbica es la cola, antes se une** (a menor concentración). Eso demuestra que el **efecto hidrofóbico** participa en la unión.
5. **El SDS es distinto.** Tiene la misma cola que el DTAB (C12), pero su cabeza es **negativa** (sulfato), y el efecto que produce es **mucho menor**. La transferrina tiene un **pI ≈ 5,5–6** (dato que no da el enunciado), así que a pH fisiológico tiene **carga neta negativa**: **atrae** a los surfactantes **catiónicos** y **repele** al SDS. Así que la unión también tiene una parte **electrostática**.

**Respuesta de 10 (1.2):**

- **Fundamento del CD:** el CD mide la **diferencia de absorción** de la luz polarizada circularmente a la izquierda y a la derecha por una molécula quiral (se expresa como elipticidad, θ). En el UV lejano absorben los **enlaces peptídicos**, y su disposición en hélices α (mínimos a 208 y 222 nm), láminas β (mínimo a ≈ 217 nm) u ovillo (mínimo a ≈ 200 nm) da espectros característicos, así que informa de la **estructura secundaria**.
- **Fundamento de la fluorescencia:** el Trp se excita a 280–295 nm y emite a 330–350 nm. Su **intensidad y su λmax** dependen de la **polaridad de su entorno** y de los grupos cercanos que lo **apagan**, así que informa de la **estructura terciaria** alrededor de los 8 Trp y de la **unión** de ligandos cerca de ellos.
- **CD:** la apo-hTF tiene un mínimo a ≈ 209 nm y un hombro a ≈ 220 nm, propios de una proteína α/β. El CTAB solo **intensifica ligeramente el mínimo de 208 nm** sin cambiar la forma del espectro: se **conserva la estructura secundaria** (no hay desnaturalización), con un pequeño reajuste. El control con solo CTAB no da señal.
- **Fluorescencia:** el TTAB **aumenta la intensidad** de emisión (unas 3 veces) y **desplaza el máximo al rojo** (de ≈ 332 a ≈ 350 nm): los Trp pasan a un entorno **más polar, más expuesto al disolvente**, y dejan de estar apagados por los grupos que los rodeaban en la proteína nativa. El surfactante **afloja la estructura terciaria** alrededor de los Trp. Como el CD no cambia, la **estructura secundaria se conserva**: no es una desnaturalización, sino un **reajuste local**.
- **Valoraciones:** con los tres surfactantes catiónicos, la fluorescencia no cambia hasta la **CAC**; entre la CAC y la **CMC** aumenta de forma **cooperativa**, porque los monómeros se unen a la proteína; por encima de la CMC disminuye algo, porque el surfactante forma **micelas libres** y la proteína se expande un poco, exponiendo algún Trp al agua. CAC y CMC siguen el orden **CTAB (C16) < TTAB (C14) < DTAB (C12)**: cuanto más larga la cadena, menor concentración hace falta, así que la unión tiene un fuerte componente **hidrofóbico**. El **SDS** (aniónico) apenas tiene efecto: la proteína tiene **carga neta negativa** a pH fisiológico y repele su cabeza sulfato, así que la unión también es **electrostática** (cabeza catiónica con Asp/Glu).

###### Apartado 1.3: esquema con pie de figura

**Cómo se hace:** dibuja las tres etapas de la valoración (debajo de la CAC, entre la CAC y la CMC, por encima de la CMC) y, debajo, la curva de fluorescencia con las tres zonas marcadas. El pie tiene que poder entenderse **sin leer la respuesta**: qué es cada símbolo, qué pasa en cada zona y por qué.

[[IMG img/emm03/f_ene26_esquema.jpg 100%]]

**Pie de figura de 10:** **Modelo de la interacción de la apotransferrina humana (apo-hTF) con surfactantes catiónicos de tipo alquiltrimetilamonio.** La proteína (lila) tiene carga neta negativa a pH fisiológico (−) y 8 Trp (★) repartidos por sus cuatro subdominios. **①** Por debajo de la concentración de agregación crítica (CAC), los monómeros de surfactante (cabeza catiónica, círculo rojo; cola hidrocarbonada, línea) apenas interaccionan y la fluorescencia de Trp es basal. **②** Entre la CAC y la CMC (región premicelar), los monómeros se unen de forma cooperativa a la superficie: la cabeza con los Asp/Glu y la cola con zonas hidrofóbicas próximas a los Trp. La estructura terciaria se afloja alrededor de los Trp: quedan más expuestos (máximo de 332 a 350 nm) y lejos de sus apagadores internos, y aumentan su emisión. La estructura secundaria se conserva (CD). **③** Por encima de la CMC, el surfactante sobrante forma micelas libres y la proteína se expande ligeramente, exponiendo algún Trp al disolvente, y la emisión disminuye. Abajo: intensidad de fluorescencia frente a [surfactante] (escala log). La CAC y la CMC disminuyen al alargarse la cola (CTAB C16 < TTAB C14 < DTAB C12), lo que indica una contribución hidrofóbica. El SDS (aniónico), repelido por la carga negativa de la proteína, produce un efecto mucho menor, lo que indica una contribución electrostática.

Lo que pasa exactamente por encima de la CMC (si la proteína se expande o si las micelas «roban» surfactante a la proteína) no se puede saber solo con estas figuras. En el examen basta con proponerlo de forma razonada, como aquí.

##### EX-2 · Enero 2026

<div class="enun" markdown="1">
**2.** El equipo de C. Kojima (Osaka, JP) ha estudiado cómo distinguir interacciones específicas e inespecíficas de la proteína de transporte de ceramida (CERT), utilizando para ello su dominio de homología de Plekstrina (PH) y nanodiscos de dimiristoil-fosfatidil-colina (DMPC) conteniendo o no dimiristoil-fosfatidil-inositol-4-P (DMPI4P). […]

**2.5** ¿Se podrían estudiar estas interacciones mediante fluorimetría? Justifique su respuesta y explique si espera ver diferencias entre los dos nanodiscos. **(0,5 puntos)**
</div>

[[IMG img/emm03/f3_nanodisco.jpg 100%]]

<p class="cap fuera">Esquema del sistema. Un nanodisco es un trocito de bicapa (lípidos en azul) rodeado por un cinturón de proteína (MSP, morado). El dominio PH lleva un Trp (★). Sin PI4P se acerca poco y de forma inespecífica; con PI4P (amarillo) se une de forma específica y el Trp puede quedar cerca de los lípidos. Ojo: la MSP también tiene Trp.</p>

**Cómo se razona:**

1. **¿Qué necesito para seguir una unión por fluorescencia?** Un fluoróforo cuya señal **cambie** al unirse. Lo más sencillo es el **Trp de la propia proteína** (apartado 4.4). Los dominios PH tienen un **Trp conservado** en su hélice C-terminal; si hay algún Trp o Tyr cerca de los lazos que tocan la membrana, al meterse en el entorno **apolar** de los lípidos su emisión se iría **al azul** y, normalmente, **subiría**.
2. **¿Y si el Trp no está cerca del sitio de unión?** Se usa **FRET**: nanodiscos con un pequeño porcentaje de un lípido con **sonda** (por ejemplo, **dansil-PE**, que absorbe donde emite el Trp). Si la proteína se pega a la membrana, el Trp queda a menos de 10 nm del dansilo y aparece emisión del aceptor. También se puede marcar la proteína con una sonda extrínseca en una Cys.
3. **¿Diferencias entre nanodiscos?** Sí. Con **PI4P** hay una unión **específica**: el bolsillo básico del dominio PH reconoce la cabeza fosforilada, con **más afinidad** (la curva se satura a menos concentración de nanodisco) y probablemente con un cambio de señal **mayor** porque los lazos se insertan en la membrana. Con **solo DMPC** la unión es **inespecífica**, más débil (electrostática o superficial): cambio pequeño y curva que no satura bien. De cada curva se saca una **K<sub>D</sub>**.
4. **Los problemas (lo que da la nota):** los **nanodiscos dispersan la luz** y su proteína de andamiaje (**MSP**, derivada de la apolipoproteína A-I) **también tiene Trp** (compruébalo en la secuencia de la MSP usada), que sumaría su fluorescencia. Hay que restar la señal de **los nanodiscos solos** a cada concentración o usar sondas que emitan a λ largas (FRET a un lípido marcado).

**Respuesta de 10 (2.5):** Sí, en principio. La unión del dominio PH a los nanodiscos podría seguirse por la **fluorescencia intrínseca** de sus Trp/Tyr si alguno está cerca de la región que contacta con la membrana: al pasar a un entorno lipídico apolar, su emisión se desplazaría al azul y aumentaría, y valorando con nanodiscos se obtendría una curva de unión y la **K<sub>D</sub>**. Si los Trp no están en la interfaz, se puede usar **FRET** entre el Trp y un lípido con sonda (p. ej. dansil-PE) incorporado al nanodisco, o marcar la proteína con una sonda extrínseca. Se esperan **diferencias**: con **DMPI4P** la unión es **específica** (reconocimiento del fosfoinosítido por el bolsillo básico), con **mayor afinidad** y probablemente mayor cambio de señal; con **solo DMPC** la unión es **inespecífica y débil**, con un cambio pequeño y sin saturación clara. Hay que controlar la **dispersión de luz** de los nanodiscos y la fluorescencia de los **Trp de la MSP**, restando la señal de los nanodiscos solos, y corregir el **filtro interno**.

Lo del Trp conservado y la composición de la MSP no lo da el enunciado: en el examen basta con decir que hace falta un Trp (o una sonda) cerca de la zona de unión y nombrar los controles.

#### Tipo B · FRET de molécula única y CD de una proteína desordenada

##### EX-3 · Convocatoria anterior

<div class="enun" markdown="1">
**1.** La protimosina α es una proteína intrínsecamente desordenada que es capaz de unirse a la histona H1.0. La figura de la derecha muestra un análisis conformacional de la protimosina α. **Explique** de forma razonada el resultado.
</div>

[[IMG img/emm03/ex_prot_cd.jpg 62%]]
<p class="cap">Figura de la derecha: [θ] a 222 nm de la protimosina α frente al pH. Recuadro: espectros de CD a pH neutro (1) y a pH ácido (2).</p>

<div class="enun" markdown="1">
En un laboratorio de Zurich han medido los experimentos que e representan en la figura de la izquierda, en los que se han realizado valoraciones de H1 sobre una muestra.

**Explique** los fundamentos de la técnica y sus conclusiones sobre los resultados.

Para hacer estos experimentos, ¿qué requisitos deben cumplir las muestras? Explique brevemente qué controles haría usted para comprobar que lo cumplen.
</div>

[[IMG img/emm03/ex_prot_fret.jpg 100%]]
<p class="cap">Figura de la izquierda. (a) Histogramas de eficiencia FRET de la protimosina α marcada al añadir H1. (b) Fracción unida frente a [H1] para varias construcciones. (c) K<sub>D</sub> frente a la fuerza iónica.</p>


**Lo que hay que saber de la proteína** (no viene en el enunciado): la protimosina α (ProTα) es una proteína **desordenada** y **extremadamente ácida**: casi la mitad de sus residuos son **Glu y Asp**, con una carga neta de unos **−44**. La histona H1 es **muy básica** (≈ +53). El trabajo de Zúrich es del grupo de B. Schuler (Borgia *et al.*, *Nature* 2018), que demostró que forman un complejo de **afinidad picomolar** en el que **las dos siguen desordenadas**. El CD frente al pH es de un trabajo anterior (Uversky *et al.*, *Biochemistry* 1999).

###### Primer apartado: el CD (figura de la derecha)

**Cómo se razona:**

1. **¿Qué técnica?** **CD en el UV lejano**: el recuadro son espectros (190–250 nm) y la curva grande sigue la señal a **222 nm**, que es la de la **hélice α**.
2. **¿Cómo está a pH neutro?** El espectro 1 tiene un **pozo profundo hacia 200 nm** y casi **nada a 222 nm**: es el espectro de una proteína **desordenada** (apartado 5.3). Cuadra con que sea una IDP: con −44 cargas, las repulsiones entre los Glu/Asp la mantienen **extendida** y sin estructura.
3. **¿Qué pasa al bajar el pH?** Por debajo de pH ≈ 5,5, la [θ]₂₂₂ se hace **más negativa** (de ≈ −1 000 a ≈ −5 000 deg cm² dmol⁻¹) de forma **cooperativa** (una sigmoide, con el punto medio hacia **pH 4,3–4,5**), y el espectro 2 muestra un **hombro a 222 nm**: aparece **algo de hélice α**.
4. **¿Por qué ese pH?** Es el **pKa de los carboxilos** de Glu y Asp (≈ 4). Al protonarlos, la proteína **pierde su carga negativa**, dejan de repelerse, la cadena se **colapsa** y forma algo de estructura secundaria.
5. **¿Se pliega del todo?** **No.** Una hélice completa daría una [θ]₂₂₂ de unos −30 000; −5 000 es solo una **pequeña fracción de hélice** (estimación aproximada, del orden del 10–15 %). Es un estado **parcialmente plegado** y compacto, no una proteína globular.
6. **Relación con la H1:** la histona, con su carga positiva, **neutraliza las cargas** de la ProTα igual que lo hace el pH ácido. Así que es esperable que, al unirse, la ProTα también **se compacte**, que es lo que se ve en el FRET.

**Respuesta de 10 (CD):** Es **dicroísmo circular en el UV lejano**. A pH neutro, el espectro de la protimosina α (1) presenta un mínimo intenso hacia 200 nm y una señal casi nula a 222 nm, típico de una proteína **desordenada**, como corresponde a una IDP muy ácida cuyas cargas negativas se repelen y mantienen la cadena extendida. Al bajar el pH, la elipticidad a 222 nm se hace más negativa de forma **cooperativa**, con el punto medio hacia **pH 4,4**, y el espectro (2) muestra un hombro a 222 nm: se forma **algo de hélice α**. El punto medio coincide con el **pKa de los carboxilos de Glu y Asp**: su protonación **neutraliza la carga neta**, elimina la repulsión electrostática y permite que la cadena **colapse** y adquiera estructura secundaria **parcial**. La magnitud de la señal (≈ −5000 deg cm² dmol⁻¹, muy lejos de la de una hélice completa) indica un estado **parcialmente plegado**, no una proteína globular. Lo que gobierna la conformación de la ProTα es, por tanto, su **carga**: esto anticipa que la unión de la histona H1, muy básica, también la **compactará** al neutralizar sus cargas.

###### Segundo apartado: fundamento del smFRET y conclusiones (figura de la izquierda)

**Cómo se razona cada panel:**

1. **¿Qué técnica?** **FRET de molécula única** (apartado 4.6): la ProTα lleva un **donador** y un **aceptor** en dos puntos de la cadena, y cada molécula que pasa por el láser da su propia **eficiencia FRET**. Por eso hay **histogramas** (nº de moléculas frente a E) y no un solo valor.
2. **Panel a.** Sin H1 hay **un pico a E ≈ 0,4** (en rojo): la ProTα libre, **extendida** (las sondas, lejos). Al añadir H1 aparece **un segundo pico a E ≈ 0,6–0,65** (morado) que va **creciendo** mientras el primero **disminuye**, hasta que solo queda el segundo. E más alta = sondas más cerca: la ProTα **unida a H1 está más compacta**.
3. **Hay dos picos, no uno que se desplaza:** la ProTα está **libre o unida**, dos poblaciones, y el intercambio entre ellas es **lento** comparado con lo que tarda una molécula en cruzar el láser (ms). Con la **fracción de área** del pico morado se calcula la **fracción unida** para cada [H1].
4. **Panel b.** La fracción unida frente a [H1] da **curvas de unión** (sigmoides en escala log). La concentración de H1 a la que la fracción es 0,5 es la **K<sub>D</sub>**. Las dos curvas de la izquierda llegan a la mitad hacia **50 y 200 pM** (afinidad **altísima**); las de la derecha, hacia **10⁵ y 2·10⁶ pM** (0,1–2 µM): esas construcciones se unen **miles de veces peor**. Los puntos azules sueltos, que se quedan a media altura sin formar curva, son fragmentos que no dan una unión clara. Solo una técnica de molécula única puede medir K<sub>D</sub> picomolares, porque hay que trabajar a concentraciones por debajo de la K<sub>D</sub>.
5. **Panel c.** El eje de la K<sub>D</sub> está en **nM** y en escala logarítmica. La K<sub>D</sub> sube de ≈ 10⁻³ nM (≈ 1–2 pM) a unos 160 mM de fuerza iónica hasta ≈ 2 nM a 345 mM, **unas mil veces**: **la sal debilita la unión** (log K<sub>D</sub> crece en línea recta con la fuerza iónica). La sal **apantalla las cargas**, así que la unión es **electrostática**: los Glu/Asp de la ProTα con las Lys/Arg de la H1.

**Respuesta de 10 (FRET):** Se trata de **FRET de molécula única (smFRET)** en disolución. La ProTα se marca con un **fluoróforo donador** y uno **aceptor** en dos posiciones de la cadena; al excitar el donador, este transfiere energía al aceptor de forma no radiativa con una eficiencia E = 1/[1 + (r/R₀)⁶], que depende de la distancia entre ambos (< 10 nm), del solapamiento espectral y de la orientación. Con la muestra a concentración picomolar, las moléculas atraviesan de una en una el volumen confocal del láser y para cada una se calcula E; el histograma de E muestra las **poblaciones** presentes. (a) La ProTα libre da un único pico a **E ≈ 0,4** (cadena desordenada y **extendida** por la repulsión entre sus cargas). Al valorar con H1 aparece un pico a **E ≈ 0,65** cuya área crece a costa del primero: la ProTα **unida es más compacta**, y la existencia de dos picos indica dos poblaciones (libre y unida) que se intercambian lentamente. (b) La fracción de área del pico de E alta da la **fracción unida**, cuya representación frente a [H1] permite obtener la **K<sub>D</sub>**: para las construcciones que mejor se unen es de **decenas de picomolar**, una afinidad altísima, mientras que otras construcciones se unen con K<sub>D</sub> miles de veces mayores, lo que indica que la unión depende de las regiones que faltan en ellas. (c) La K<sub>D</sub> aumenta unas **mil veces** (de ≈ 1 pM a ≈ 2 nM) al pasar de ≈ 160 a 345 mM de fuerza iónica: la sal apantalla las cargas, así que la interacción es fundamentalmente **electrostática**, entre la ProTα muy ácida y la H1 muy básica. Es coherente con el CD: neutralizar las cargas de la ProTα la compacta.

El paper (Borgia *et al.*, 2018) demuestra además que en el complejo **las dos proteínas siguen desordenadas**: es un complejo «difuso» de muy alta afinidad. Eso no se puede deducir solo con esta figura; si lo mencionas, dilo como información adicional.

###### Tercer apartado: requisitos de las muestras y controles

**Respuesta de 10 (requisitos y controles):**

- **Marcaje específico:** la ProTα no tiene Cys (compruébalo en su secuencia), así que hay que introducir **dos Cys** por mutagénesis en las posiciones elegidas y marcarlas con un **donador** y un **aceptor** (maleimidas) cuyo **R₀** sea del orden de la distancia esperada (≈ 5 nm). **Control:** espectrometría de masas para ver que lleva las dos sondas, y purificación para eliminar la sonda libre y las moléculas con una sola sonda.
- **Que el marcaje no altere la proteína:** **control** de que la ProTα marcada se une a H1 igual que la silvestre (competición con proteína sin marcar) y de que su espectro de CD no cambia.
- **Concentración picomolar** de la proteína marcada (una molécula cada vez en el volumen confocal). **Control:** la frecuencia de destellos.
- **Pureza y tampones limpios**, filtrados y sin impurezas fluorescentes; la **fuerza iónica exacta** (la K<sub>D</sub> depende mucho de ella); y superficies pasivadas para que estas proteínas tan cargadas no se peguen al cristal (que a pM quitaría casi toda la muestra).
- **Muestras de solo donador y solo aceptor**, para corregir la fuga de luz entre canales y la excitación directa del aceptor, y medidas de **anisotropía** de las sondas para comprobar que giran libremente (la orientación no falsea E).
- La **H1** no va marcada; debe estar pura y a concentraciones conocidas (A₂₈₀ o, si no tiene Trp, por otro método).


#### Tipo C · Comparar fluorescencia y CD

##### EX-4 · Convocatoria anterior

<div class="enun" markdown="1">
Se ha estudiado la desnaturalización térmica de una proteína globular soluble de 14 kDa, con un solo Trp y dos hélices α largas. Una disolución 5 µM a pH 7 se calentó de 20 a 90 °C a 1 °C/min y se registró: **(A)** la intensidad de fluorescencia a 340 nm, excitando a 295 nm, y **(B)** la elipticidad molar a 222 nm.

**a)** Explique brevemente el fundamento de las dos técnicas y qué nivel de estructura informa cada una. **(0,5 puntos)**

**b)** Interprete los resultados. ¿Por qué no se obtiene la misma T<sub>m</sub> con las dos técnicas? ¿Qué haría para confirmar su hipótesis? **(1 punto)**

[[IMG img/emm03/ex_tm_distintas.jpg 100%]]
</div>

Primero se pasan las dos curvas a **fracción desplegada** (0 = meseta de baja temperatura, 1 = meseta de alta). Así se ven juntas:

[[IMG img/emm03/f_tm_distintas.jpg 65%]]
<p class="cap fuera">Las dos curvas normalizadas: la fluorescencia (estructura terciaria) cambia hacia 48 °C y el CD a 222 nm (secundaria) hacia 66 °C. Entre las dos queda un intermediario.</p>

**Cómo se razona:**

1. **¿Qué ve cada técnica?** La **fluorescencia de Trp** ve la **estructura terciaria** (el entorno de los Trp). El **CD a 222 nm** ve la **estructura secundaria** (las hélices).
2. **¿Qué esperaría si el despliegue fuera de dos estados?** Si solo existen la forma **plegada (N)** y la **desplegada (U)**, la terciaria y la secundaria se pierden **a la vez**, y **todas las técnicas dan la misma curva** normalizada y la misma Tm.
3. **¿Qué significa que no coincidan?** Que existe al menos **un intermediario (I)**: N → I → U. Lo típico es que primero se pierda la terciaria (Tm de la fluorescencia **más baja**) y la proteína quede como un **glóbulo fundido** (*molten globule*): **compacta y con su estructura secundaria**, pero con las cadenas laterales sueltas. Después, a más temperatura, se pierden las hélices (Tm del CD **más alta**).
4. **Antes de concluir, descarta artefactos:** que las dos curvas estén **normalizadas** igual, que se hayan medido a la **misma concentración** de proteína y con la misma velocidad de calentamiento, y que el proceso sea **reversible** y **sin agregación** (si agrega, ninguna Tm vale, como en Diciembre 2019, Tema 9).
5. **Cómo confirmarlo** (esto ya es del Tema 9, solo para que lo nombres): una **sonda como el ANS**, que brilla con el glóbulo fundido; o una **DSC**, que en un proceso de dos estados da un ΔH calorimétrico igual al de van't Hoff.

**Respuesta de 10 (a):** La **fluorescencia** se basa en que el Trp, excitado a 295 nm (donde ya no absorbe la Tyr), emite luz a mayor λ; su intensidad y su λ<sub>max</sub> dependen de su **entorno** (apolar y enterrado → ≈ 330 nm; expuesto al agua → ≈ 350 nm y suele perder intensidad). El **CD** mide la diferencia de absorción de la luz polarizada circularmente a izquierdas y a derechas; en el UV lejano la absorben los enlaces peptídicos, y la hélice α da dos mínimos a 208 y **222 nm**. Por eso la fluorescencia de Trp informa de la **estructura terciaria** (el entorno de los Trp) y el CD a 222 nm de la **estructura secundaria**.

**Respuesta de 10 (b):** La fluorescencia cae de ≈ 100 a ≈ 35 u. a. con el punto medio hacia **48 °C**; la [θ]<sub>222</sub> pasa de −17,5 a −3 × 10³ con el punto medio hacia **66 °C**. La fluorescencia de Trp informa de la **estructura terciaria** (el entorno de los Trp) y el CD a 222 nm de la **estructura secundaria**. Si el desplegamiento fuera un proceso **de dos estados** (N ⇌ U, cooperativo), ambas se perderían a la vez y las curvas normalizadas de las dos técnicas **coincidirían**, con la misma Tm. Que den **Tm distintas** indica que el desplegamiento **no es de dos estados**: hay al menos un **intermediario** que se puebla en el intervalo entre las dos Tm. Si la fluorescencia cambia a menor temperatura que el CD, ese intermediario ha perdido la estructura terciaria pero conserva la secundaria, como un **glóbulo fundido**. Antes de concluirlo hay que comprobar que la diferencia no se deba a artefactos (normalización, distinta concentración o velocidad de calentamiento, irreversibilidad o agregación). Se podría confirmar con **ANS** (que se une al glóbulo fundido) o con **DSC** (relación entre ΔH calorimétrica y de van't Hoff).


#### Tipo D · CD de péptidos y de complejos

##### EX-5 · Convocatoria anterior

<div class="enun" markdown="1">
El colágeno es el componente estructural más importante de la matriz extracelular. Dicha proteína presenta una triple hélice formada por tres cadenas polipeptídicas superenrolladas de largas repeticiones (G-X-Y). El equipo de Li y colaboradores han caracterizado distintos péptidos colágenomiméticos (CMPs) con variaciones de la secuencia desde el punto de vista estructural.

**a)** El primer análisis se muestra a la derecha. Indique qué técnica se ha utilizado, describa muy brevemente su fundamento, y explique qué información se obtiene, interpretando el resultado de la figura. **(1 punto)**
</div>

Los demás apartados se hacen en otros temas: **b** (la estructura) en el **Tema 1**, EX-6; **c** (factores B) en el **Tema 6**, EX-7; y **d** (DSC) en el **Tema 9**, EX-3.

[[IMG img/emm03/ex_col_cd_enun.jpg 55%]]

**Cómo se razona:**

1. **¿Qué técnica?** El eje y es la elipticidad a **225 nm** y el x la **temperatura**: es **CD** siguiendo una banda concreta al calentar (curva de fusión).
2. **¿Por qué 225 nm?** Porque la triple hélice del colágeno (cadenas en conformación de **poliprolina II**) da una **banda positiva hacia 220–225 nm** que **desaparece** cuando las tres cadenas se separan (apartado 5.4).
3. **¿Qué se ve?** Una **sigmoide** que baja: arriba, **triple hélice**; abajo, **cadenas sueltas**. El **punto medio** es la **Tm**. La transición es brusca porque la triple hélice se deshace de forma **cooperativa**.
4. **¿Qué información da?** Comparando las Tm de los distintos CMP se ve **qué secuencia forma la triple hélice más estable**: la de mayor Tm. Aquí, CMP-1 (PPG)₁₀ se funde hacia **34 °C** y CMP-2 (GPO)₁₀ hacia **55 °C**.

**Respuesta de 10 (a):** Es **dicroísmo circular** (CD): la diferencia de absorción de la luz polarizada circularmente a izquierda y derecha por una molécula quiral, que en el UV lejano informa de la estructura secundaria de los enlaces peptídicos. Aquí se sigue la elipticidad a **225 nm** frente a la **temperatura**: la triple hélice del colágeno, formada por tres cadenas en conformación de poliprolina II, da una **banda positiva característica a ≈ 225 nm** que desaparece cuando las cadenas se separan. Por eso la curva es una **sigmoide** cooperativa: la meseta de baja temperatura corresponde a la **triple hélice** y la de alta a las **cadenas sueltas**; su punto medio es la **Tm** de la triple hélice. Comparando las Tm de los distintos péptidos (permutaciones de la repetición G-X-Y) se determina **cuál forma la triple hélice más estable** (mayor Tm): aquí **(GPO)₁₀**, con T<sub>m</sub> ≈ 55 °C frente a ≈ 34 °C de (PPG)₁₀. La única diferencia es la **hidroxiprolina (O)** en la posición Y, que estabiliza la triple hélice (fija el anillo en la conformación adecuada y ordena el agua que une las cadenas). Para que esa Tm sea válida, la transición debe ser **reversible** (comprobar al enfriar) y hay que tener en cuenta que, al ser una asociación de tres cadenas, la Tm **depende de la concentración** de péptido.


##### EX-6 · Convocatoria anterior

<div class="enun" markdown="1">
Los cucurbit[n]urilos son macrociclos sintéticos que reconocen las cadenas laterales de **lisina dimetilada**. Se han dimetilado químicamente todas las lisinas de la lectina RSL de *Ralstonia solanacearum* (RSL-Me₂; un trímero de 3 × 9,9 kDa que forma una hélice β, sin hélices α) y se ha valorado con cucurbit[7]urilo (Q7). La figura muestra **(A)** los espectros de CD en el UV lejano de RSL-Me₂ 20 µM con cantidades crecientes de Q7 y **(B)** la absorbancia a 350 nm de las mismas muestras.

**a)** Explique el fundamento del dicroísmo circular y qué información da en el UV lejano. **(0,5 puntos)**

**b)** Interprete los resultados. ¿Cambia la estructura secundaria de la lectina al unirse Q7? ¿Qué ocurre con 20 equivalentes? **(1 punto)**

[[IMG img/emm03/ex_q7_cd.jpg 100%]]
</div>

[[IMG img/emm03/f3_cucurbit.jpg 55%]]

<p class="cap fuera">Los cucurbiturilos (anillos amarillos) se enhebran en las cadenas laterales de Lys dimetiladas que asoman en la superficie. No tocan el esqueleto, así que la estructura secundaria no tiene por qué cambiar.</p>

**Respuesta de 10 (a):** El **CD** mide la diferencia de absorción entre la luz polarizada circularmente a izquierdas y a derechas (ΔA = A<sub>L</sub> − A<sub>R</sub>, expresada como elipticidad). Solo la dan las moléculas **quirales** o en un entorno quiral. En el **UV lejano** (190–250 nm) absorbe el **enlace peptídico**, y su ordenación en el espacio da un espectro característico de cada estructura secundaria: hélice α, mínimos a 208 y 222 nm; lámina β, un mínimo hacia 215–218 nm y un máximo hacia 195 nm; desordenada, un mínimo hacia 200 nm.

**Respuesta de 10 (b):** El espectro sin Q7 tiene un mínimo a ≈ 217 nm y un máximo a ≈ 196 nm: **estructura β**, como corresponde a la hélice β de la RSL. Con **1, 2 y 5 equivalentes** de Q7 los espectros se **superponen**: la unión del macrociclo **no cambia la estructura secundaria**. Tiene sentido, porque Q7 se enhebra en las cadenas laterales de las **Lys dimetiladas de la superficie**, sin tocar el esqueleto. Con **20 equivalentes** el espectro **conserva la forma** (mismo mínimo a 217 nm, no aparece el mínimo a 200 nm de una proteína desplegada), pero **pierde ≈ 20 % de intensidad**. A la vez, la **absorbancia a 350 nm**, donde la proteína no absorbe, sube de ≈ 0,01 a ≈ 0,2: la muestra **dispersa luz**. Q7 tiene varias Lys a las que unirse y puede **puentear proteínas**, formando **ensamblajes o agregados**. La pérdida de señal de CD es un **artefacto** de esa dispersión (llega menos luz al detector y el espectro se aplana), **no un desplegamiento**. El Q7 no es quiral y no da CD propio, pero hay que medirlo solo como blanco y restarlo. Además, con 20 equivalentes habría que comprobar el voltaje del detector (HT) y centrifugar o filtrar la muestra.

El apartado **c** (otra técnica para medir la afinidad) se hace en el **Tema 10**.

