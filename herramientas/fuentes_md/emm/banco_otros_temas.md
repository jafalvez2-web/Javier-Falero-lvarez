# Banco de ejercicios de examen para otros temas

Apartados resueltos que se quitaron de los PDF de los Temas 1 y 2 porque **no se pueden contestar solo con ese tema**. Se integran en el PDF del tema que se indica cuando toque. Las rutas de imagen son las de `herramientas/`.


## ✅ YA USADO EN EL PDF DEL TEMA 3 · Para el Tema 3 · Enero 2026, pregunta 1, apartados 1.2 y 1.3 (apotransferrina y surfactantes)

(El enunciado general y el 1.1 están en el PDF del Tema 1.)

<div class="enun" markdown="1">
**1.2.** En su estudio, comienzan analizando el efecto de **4 agentes surfactantes** diferentes —bromuros de Hexadecil-trimetilamonio (CTAB), dodecil-trimetilamonio (DTAB), tetradecil-trimetilamonio (TTAB) y, también, SDS— sobre la proteína, haciendo valoraciones, como lo que se muestra parcialmente (Flu = fluorescencia) debajo de este texto.

Explique brevemente el fundamento de las dos técnicas empleadas **(0,5 puntos)**. Luego, interprete y razone los resultados, teniendo en cuenta que CMC es la concentración a partir de la cual un detergente comienza a formar micelas. **(1 punto)**
</div>

[[IMG img/emm01/ex_ene26_cd.jpg 55%]]
<p class="cap">(a) Espectros de CD de la apo-hTF con concentraciones crecientes de CTAB (figura original).</p>

[[IMG img/emm01/ex_ene26_fluo.jpg 100%]]
<p class="cap">(b) y (e) Fluorescencia de Trp, redibujadas del examen (valores aproximados).</p>

<div class="enun" markdown="1">
**1.3.** Dibuje un esquema que explique en detalle la interpretación que usted ha hecho de los resultados, explicando lo que sucede durante las valoraciones de los detergentes **(0,5 puntos)**, y haga un pie de figura al mismo que sea realmente informativo y ayude a interpretarlo **(0,5 puntos)**.

*(Puntuación máxima: 3,0 puntos)*
</div>

###### Apartado 1.2: fundamento de las dos técnicas e interpretación

**Lo justo de cada técnica** (a fondo en el Tema 3):

- **Dicroísmo circular (CD) en el UV lejano** (figura a). La luz polarizada circularmente puede girar a la derecha o a la izquierda. Una molécula **quiral** absorbe distinto una que otra, y esa diferencia es el **CD** (se da como **elipticidad, θ**). En el UV lejano (190–250 nm) quien absorbe es el **enlace peptídico**, y como en una hélice o en una lámina los enlaces peptídicos están ordenados de forma quiral, cada estructura secundaria da una **forma de espectro característica**: la **hélice α** da **dos mínimos a 208 y 222 nm**; la **lámina β**, un mínimo hacia **217 nm**; el **ovillo desordenado**, un mínimo hacia **200 nm**. Sirve para ver **qué estructura secundaria** hay y **si cambia**.
- **Fluorescencia del Trp** (figuras b y e). El **Trp** es fluorescente: se excita hacia **280–295 nm** y **emite** hacia **330–350 nm**. Su emisión es **muy sensible a su entorno**: en un entorno **apolar** (enterrado) emite más hacia el azul (λmax ≈ 330 nm) y, si se expone al **agua**, el máximo se va al **rojo** (≈ 350 nm). Además, los grupos cercanos pueden **apagar** (*quench*) su fluorescencia. Así que la **intensidad** y el **λmax** informan de lo que pasa **alrededor de cada Trp**, es decir, de cambios de **estructura terciaria** o de **unión** de algo cerca.

**Cómo se lee cada figura:**

1. **Figura a (CD con CTAB de 0 a 3 mM).** La proteína sola (verde oscuro) tiene **dos mínimos, ≈ 209 y ≈ 220 nm**: tiene **hélices α** (mezcladas con láminas β, como corresponde a una proteína α/β). Al añadir CTAB, el mínimo de 208 nm se hace **algo más negativo** (de ≈ −10 500 a ≈ −12 300) y el de 222 nm **casi no cambia**. La forma del espectro **se mantiene**: **no se despliega**, porque un despliegue daría un mínimo a 200 nm y la pérdida de la banda de 222 nm. Es un **cambio pequeño** de estructura secundaria. La línea rosa (**solo CTAB**) es el **control**: el surfactante solo no da señal, así que todo lo que se ve es de la proteína.
2. **Figura b (fluorescencia con TTAB de 0 a 15 mM).** Al añadir TTAB, la **intensidad sube mucho** (unas 3 veces) y el máximo sigue hacia **340–350 nm**. Los Trp «notan» el surfactante: su **entorno cambia**, lo más probable porque el surfactante se une cerca, deja a los Trp en un entorno **más apolar** y quita grupos que los apagaban.
3. **Figura e (intensidad frente a [surfactante], escala log).** Las curvas de los tres surfactantes **catiónicos** tienen la **misma forma**, en tres tramos:
    - por debajo de la **CAC** (*concentración de agregación crítica*: cuando el surfactante empieza a **unirse en grupo** sobre la proteína), la fluorescencia **no cambia**;
    - entre la **CAC** y la **CMC** (**región premicelar**) **sube mucho**: los monómeros de surfactante se van uniendo a la proteína;
    - por encima de la **CMC** (**región posmicelar**) **baja algo**: el surfactante sobrante forma **micelas libres**.
4. **Compara los surfactantes.** CTAB, TTAB y DTAB tienen la **misma cabeza** (trimetilamonio, **positiva**) y solo cambia la **longitud de la cola**: C16, C14 y C12. La CAC y la CMC van **CTAB < TTAB < DTAB** (≈ 0,03, 0,25 y 2 mM de CAC): **cuanto más larga y más hidrofóbica es la cola, antes se une** (a menor concentración). Eso demuestra que el **efecto hidrofóbico** participa en la unión.
5. **El SDS es distinto.** Tiene la misma cola que el DTAB (C12), pero su cabeza es **negativa** (sulfato), y el efecto que produce es **mucho menor**. La transferrina tiene un **pI ≈ 5,5–6** (⚠️ dato que no da el enunciado), así que a pH fisiológico tiene **carga neta negativa**: **atrae** a los surfactantes **catiónicos** y **repele** al SDS. Así que la unión también tiene una parte **electrostática**.

> **Respuesta de 10 (1.2):**
>
> - **Fundamento del CD:** el CD mide la **diferencia de absorción** de la luz polarizada circularmente a la izquierda y a la derecha por una molécula quiral. En el UV lejano absorben los **enlaces peptídicos**, y su disposición en hélices α (mínimos a 208 y 222 nm), láminas β (mínimo a ≈ 217 nm) u ovillo (mínimo a ≈ 200 nm) da espectros característicos, así que informa de la **estructura secundaria**.
> - **Fundamento de la fluorescencia:** el Trp se excita a 280–295 nm y emite a 330–350 nm. Su **intensidad y λmax** dependen de la **polaridad de su entorno** y de la presencia de grupos que lo **apagan**, así que informa de la **estructura terciaria** alrededor de los 8 Trp y de la **unión** de ligandos cerca de ellos.
> - **CD:** la apo-hTF tiene mínimos a ≈ 209 y 220 nm, propios de una proteína α/β. El CTAB solo **intensifica ligeramente el mínimo de 208 nm** sin cambiar la forma del espectro: se **conserva la estructura secundaria** (no hay desnaturalización), con un pequeño reajuste. El control con solo CTAB no da señal.
> - **Fluorescencia:** el TTAB **aumenta la intensidad** de emisión sin un gran desplazamiento del máximo: el surfactante se une cerca de los Trp y los deja en un entorno más **apolar** o menos apagado.
> - **Valoraciones:** con los tres surfactantes catiónicos, la fluorescencia no cambia hasta la **CAC**; entre la CAC y la **CMC** aumenta de forma **cooperativa**, porque los monómeros se unen a la proteína; por encima de la CMC disminuye algo, porque el surfactante forma **micelas libres** y la proteína se expande un poco, exponiendo algún Trp al agua. CAC y CMC siguen el orden **CTAB (C16) < TTAB (C14) < DTAB (C12)**: cuanto más larga la cadena, menor concentración hace falta, así que la unión tiene un fuerte componente **hidrofóbico**. El **SDS** (aniónico) apenas tiene efecto: la proteína tiene **carga neta negativa** a pH fisiológico y repele su cabeza sulfato, así que la unión también es **electrostática** (cabeza catiónica con Asp/Glu).

###### Apartado 1.3: esquema con pie de figura

**Cómo se hace:** dibuja las tres etapas de la valoración (debajo de la CAC, entre la CAC y la CMC, por encima de la CMC) y, debajo, la curva de fluorescencia con las tres zonas marcadas. El pie tiene que poder entenderse **sin leer la respuesta**: qué es cada símbolo, qué pasa en cada zona y por qué.

[[IMG img/emm01/f_ene26_esquema.jpg 100%]]

> **Pie de figura de 10:** **Modelo de la interacción de la apotransferrina humana (apo-hTF) con surfactantes catiónicos de tipo alquiltrimetilamonio.** La proteína (lila) tiene carga neta negativa a pH fisiológico (−) y 8 Trp (★) repartidos por sus cuatro subdominios. **①** Por debajo de la concentración de agregación crítica (CAC), los monómeros de surfactante (cabeza catiónica, círculo rojo; cola hidrocarbonada, línea) apenas interaccionan y la fluorescencia de Trp es basal. **②** Entre la CAC y la CMC (región premicelar), los monómeros se unen de forma cooperativa a la superficie: la cabeza con los Asp/Glu y la cola con zonas hidrofóbicas próximas a los Trp, que quedan en un entorno más apolar y aumentan su emisión. La estructura secundaria se conserva (CD). **③** Por encima de la CMC, el surfactante sobrante forma micelas libres y la proteína se expande ligeramente, exponiendo algún Trp al disolvente, y la emisión disminuye. Abajo: intensidad de fluorescencia frente a [surfactante] (escala log). La CAC y la CMC disminuyen al alargarse la cola (CTAB C16 < TTAB C14 < DTAB C12), lo que indica una contribución hidrofóbica. El SDS (aniónico), repelido por la carga negativa de la proteína, produce un efecto mucho menor, lo que indica una contribución electrostática.

⚠️ Lo que pasa exactamente por encima de la CMC (si la proteína se expande o si las micelas «roban» surfactante a la proteína) no se puede saber solo con estas figuras. En el examen basta con proponerlo de forma razonada, como aquí. **Errores en las respuestas de compañeros** (Comp. p. 10–15): en el 1.1 ponen «2 dominios» (son 2 lóbulos con 2 subdominios cada uno, 4 en total); en el 1.2 dicen que el Trp «absorbe fluorescencia» o «absorbe luz UV cuando se despliega» (el Trp **emite** fluorescencia), y sus reglas para leer el CD no son las de la diapositiva.



## Para los Temas 3 (a, CD), 6 (c, factores B) y 9 (d, DSC) · Péptidos de colágeno (VIOQUE_3, ej. 14) (✅ el apartado a ya está en el PDF del Tema 3)

(El enunciado general y el apartado b están en el PDF del Tema 1.)

##### EX-6 · Péptidos de colágeno (ejercicio 14 de VIOQUE_3, pregunta completa)

Es una pregunta de examen que solo tenemos en foto (VIOQUE_3.pdf, p. 14), así que las gráficas son **esquemas aproximados** y algunas palabras del enunciado estaban borrosas. El apartado b es del Tema 1 (colágeno, apartado 10.3). El a es de **CD** (Tema 3), el c de **factores B** de rayos X (Tema 6) y el d de **DSC** (Tema 9); te los resuelvo aquí también, con lo justo de cada técnica.

<div class="enun" markdown="1">
El colágeno es el componente estructural más importante de la matriz extracelular. Dicha proteína presenta una triple hélice formada por tres cadenas polipeptídicas superenrolladas de largas repeticiones (G-X-Y). El equipo de Li y colaboradores han caracterizado distintos péptidos colágenomiméticos (CMPs) con permutaciones de la secuencia desde el punto de vista estructural.

**a)** El primer análisis se muestra a la derecha. Indique qué técnica se ha utilizado, describa muy brevemente su fundamento, y explique qué información se obtiene, interpretando el resultado de la figura. **(1 punto)**
</div>

[[IMG img/emm01/ex_col_cd.jpg 55%]]
<p class="cap">Figura del apartado a, en esquema aproximado: la foto del examen no se lee bien. Señal de CD a 225 nm frente a la temperatura para los distintos péptidos.</p>

<div class="enun" markdown="1">
**b)** ¿Qué aminoácidos aparecen en las repeticiones de la figura? **(0,5 puntos)**

**c)** Posteriormente analizan estructuras de distintos colágenos procedentes de la base de datos PDB, obteniendo los resultados de la figura a la izquierda. Explique brevemente cómo se obtuvieron las estructuras y qué indican los gráficos. **(1 punto)**
</div>

[[IMG img/emm01/ex_col_b.jpg 65%]]
<p class="cap">Figura del apartado c, en esquema aproximado (la foto no se lee): factor B por residuo a lo largo de las repeticiones. Las alturas de las barras son inventadas; solo sirve para ver qué tipo de gráfico es.</p>

<div class="enun" markdown="1">
**d)** En una última comparación entre las distintas construcciones, hicieron el experimento que se muestra —con línea base sustraída— a la derecha. Indique qué técnica se ha utilizado, y qué información se obtiene de ella. **(1 punto)**
</div>

[[IMG img/emm01/ex_col_dsc.jpg 55%]]
<p class="cap">Figura del apartado d, en esquema aproximado (la foto no se lee): termogramas de DSC con la línea base restada.</p>

> **Respuesta de 10 (b):** las repeticiones son **Gly-X-Y**, y en la figura aparecen como **GPO** y **POG**: **G = glicina**, **P = prolina** y **O = 4-hidroxiprolina (Hyp)**.
>
> - **Gly** está **cada tres residuos** porque en la triple hélice esa posición queda **en el eje, en el centro**, donde las tres cadenas se tocan: solo cabe un residuo **sin cadena lateral** (cualquier otro chocaría: **impedimento estérico**).
> - **Pro** y **Hyp** tienen el **anillo** que fija el ángulo φ y obligan a cada cadena a adoptar una hélice **levógira extendida de tipo poliprolina II**, que es la que se enrolla en la triple hélice.
> - La **Hyp** se forma por **hidroxilación postraduccional** de la Pro (necesita **vitamina C**) y su OH **estabiliza** la triple hélice (sobre todo en la posición Y).
> - GPO y POG son la **misma repetición** con el marco de lectura desplazado (permutaciones de la secuencia, como dice el enunciado).

> **Respuesta (a), CD (Tema 3):** es **dicroísmo circular** seguido a **225 nm** frente a la **temperatura**. La triple hélice de colágeno (hélices de tipo poliprolina II) da una **banda positiva hacia 225 nm**, que desaparece al separarse las cadenas. La curva es una **sigmoide**: arriba, **triple hélice** (parte alta de la curva); abajo, **cadenas sueltas** (parte baja). El **punto medio** es la **Tm** (temperatura a la que la mitad de las triples hélices se han deshecho). Comparando las Tm de los distintos CMP se ve **cuál forma la triple hélice más estable**: la de mayor Tm.

> **Respuesta (c), factores B (Tema 6):** las estructuras del PDB se obtuvieron por **difracción de rayos X** de cristales de los péptidos: el **patrón de difracción** da un **mapa de densidad electrónica** sobre el que se construye el modelo atómico. Las barras son los **factores B** (factores de temperatura) de cada residuo, que miden **cuánto se mueve o qué desordenado está** cada átomo en el cristal: B bajo = rígido y bien definido; B alto = móvil. Lo esperable es que la **Gly** (en el centro de la triple hélice) tenga B **bajo** y que los residuos expuestos y los **extremos** de los péptidos tengan B **más alto**.

> **Respuesta (d), DSC (Tema 9):** es **calorimetría diferencial de barrido (DSC)**: se calienta la muestra y se mide la **capacidad calorífica (Cp)** frente a la temperatura, restando la línea base. Cada **pico** es la transición de **triple hélice a cadenas sueltas**, que **absorbe calor**. El **máximo** del pico da la **Tm** y el **área** da la **entalpía (ΔH)** de la transición. Comparando los picos de las distintas construcciones (numeradas en la figura) se ve cuáles son más estables (**mayor Tm**).

⚠️ **Error en la respuesta de los compañeros** (VIOQUE_3 p. 15): dicen «mayor entalpía = mayor estabilidad». La estabilidad se mide con **ΔG** (o, de forma práctica, con la **Tm**): una ΔH mayor puede compensarse con una ΔS mayor. ⚠️ Las figuras de la foto están muy borrosas: no se pueden leer los valores de Tm ni a qué péptido corresponde cada curva, así que la interpretación es la general.



## Para los Temas 10 (1 y 2, ITC), 7 (HMQC) y 8 (3 y 4, dinámica) · PfTMK (VIOQUE_5 p. 3)

##### EX-1 · Timidilato quinasa de *P. falciparum* (PFTMK) · pregunta completa, 3,5 puntos (VIOQUE_5 p. 3 y Comp. p. 16)

<div class="enun" markdown="1">
**2.** Un equipo de investigación estadounidense está estudiando la enzima Timidilato Kinasa de *P. falciparum* (PfTMK), esencial para la síntesis de deoxitimidina 5'-di-fosfato (TDP) a partir de deoxitimidina 5'-mono-fosfato (dTMP).

Según ensayos de cromatografía de exclusión molecular, la enzima tiene una masa molecular de 24,7 kDa, si bien en SDS-PAGE la enzima pura aparece en una banda de movilidad equivalente a unos 12,4 kDa. Análisis previos de otro grupo indican que la enzima presenta valores de K<sub>M</sub> de 22 ± 3.6 µM y 30 ± 7.2 µM para el sustrato y para dGMT, respectivamente. Las constantes catalíticas (k<sub>cat</sub>) para los dos sustratos son 3.2 ± 0.26 s⁻¹ y 2.7 ± 0.44 s⁻¹, respectivamente. Para indagar en el mecanismo de reacción hacen los experimentos que se muestran en la figura de la derecha.

**1)** Indique de qué técnica se trata y explique brevemente su fundamento.

**2)** Interprete todos los experimentos indicando si estos serían consistentes con los datos previos expuestos.
</div>

[[IMG img/emm02/ex_pftmk_itc.jpg 88%]]
<p class="cap">Figura del examen redibujada (valores aproximados). Arriba, potencia frente al tiempo en cada inyección; abajo, calor integrado por inyección frente a la relación molar ligando:PfTMK.</p>

<div class="enun" markdown="1">
Se registran entonces experimentos ¹H-¹³C HMQC, en presencia de dTMP y dGMP, del cual se muestra detalle. Explique razonadamente los resultados, discutiendo brevemente en relación a los modos de unión de los dos ligandos.
</div>

[[IMG img/emm02/ex_pftmk_hmqc.jpg 75%]]
<p class="cap">Detalle del HMQC redibujado (posiciones aproximadas). Negro: con dTMP; rosa: con dGMP; gris: otros picos.</p>

<div class="enun" markdown="1">
Finalmente, se hace un análisis teórico mediante Dinámica Molecular de la enzima con sustratos unidos, dTMP en naranja, dGMP en azul, cuyos resultados se muestran en la última figura. Los datos en el panel A corresponden a la totalidad de los átomos de la proteína, los del panel B a los átomos de la cadena principal y el panel C a los átomos del deoxinucleótido utilizado en la simulación.

**3)** Explique e interprete los resultados, indicando si son consistentes o no con lo expuesto anteriormente.

**4)** ¿Mediría usted algún parámetro adicional a partir de las trayectorias calculadas? En caso afirmativo, indique el parámetro y qué información obtendría.

*(Puntuación máxima: 3,5 puntos)*
</div>

[[IMG img/emm02/ex_pftmk_md.jpg 70%]]
<p class="cap">Dinámica molecular redibujada (forma aproximada): RMSD frente al tiempo. Naranja, dTMP; azul, dGMP.</p>

⚠️ El enunciado pone «dGMT»: es **dGMP**.

**De qué tema es cada parte:** el dato de SEC frente a SDS-PAGE es de este tema y lo necesitas para el apartado 2. La ITC (1 y 2) es del **Tema 10**, el HMQC del **Tema 7** y la dinámica molecular (3 y 4) del **Tema 8**. Te resuelvo **todos** los apartados aquí, explicando lo justo de cada técnica, y en esos temas los repasaremos con más fondo.

###### Parte de este tema: SEC frente a SDS-PAGE

**Cómo se razona:**

1. **¿Qué mide cada técnica?** La SEC es **nativa**: mide el complejo **plegado y entero**. La SDS-PAGE **desnaturaliza y separa** las subunidades: mide **una cadena**.
2. **Divide:** 24,7 / 12,4 = **1,99 ≈ 2**.
3. **¿Iguales o distintas?** Sale **una sola banda** en la SDS → las dos cadenas son **iguales**.
4. **¿Qué implica para el resto del ejercicio?** Si es un dímero, tiene **dos centros activos**, y un ligando puede ocupar **uno o los dos**. Esto es justo lo que distingue al dTMP del dGMP en la ITC.

> **Respuesta de 10 (parte de SEC/SDS):** La SEC separa las proteínas **en estado nativo** según su **radio hidrodinámico**: las de mayor tamaño no entran en los poros de la resina y eluyen antes; con una recta de calibrado (log M frente a Ve) se obtiene una masa aparente de **24,7 kDa** para la enzima plegada. La SDS-PAGE es **desnaturalizante**: el SDS despliega la proteína, separa las subunidades y les da una carga proporcional a su longitud, por lo que la banda de **12,4 kDa** corresponde a **una cadena**. Como 24,7/12,4 ≈ 2 y aparece una única banda, la PfTMK es un **homodímero** en disolución, con **dos centros activos**. Para confirmar la masa sin depender de la forma, haría **SEC-MALS** o **AUC**.

###### Apartado 1: qué técnica es y su fundamento

**Lo justo de la técnica (Tema 10):** la **calorimetría isotérmica de titulación (ITC)** mide el **calor** que se libera o se absorbe cuando dos moléculas se unen, a temperatura constante. Con una jeringa se va inyectando el **ligando** (aquí dTMP o dGMP) en una celda con la **proteína**, y el aparato mide la **potencia** que necesita para mantener la celda a la misma temperatura que una de referencia. Cada inyección da un **pico** (arriba). Al principio casi todo el ligando inyectado se une y el pico es grande; según se van ocupando los sitios, cada inyección une menos y los picos se hacen pequeños, hasta que solo queda el calor de dilución. El **área** de cada pico, dividida por los moles inyectados, se representa frente a la **relación molar** ligando:proteína (abajo) y sale una **sigmoide**: de su ajuste se obtienen **K<sub>D</sub>** (por la pendiente del tramo central), **n** (la estequiometría: la relación molar en el punto de inflexión) y **ΔH** (la altura del escalón). Con K<sub>D</sub> se calcula **ΔG = RT ln K<sub>D</sub>** y luego **TΔS = ΔH − ΔG**.

> **Respuesta de 10 (1):** Es una **calorimetría isotérmica de titulación (ITC)**. Se valoran alícuotas del ligando (dTMP o dGMP) sobre la PfTMK en la celda y se mide, a temperatura constante, la potencia necesaria para compensar el calor que se libera o se absorbe en cada inyección (termograma: picos de potencia frente al tiempo). Integrando cada pico y normalizando por los moles inyectados se obtiene la **isoterma de unión** (kcal/mol de inyectante frente a la relación molar ligando:proteína), cuyo ajuste a un modelo de sitios da en un solo experimento la **constante de disociación K<sub>D</sub>**, la **estequiometría n** y la **entalpía de unión ΔH**, y de ellas **ΔG** y **ΔS**.

###### Apartado 2: interpretar y ver si es consistente

**Cómo se razona:**

1. **Signo:** los picos van **hacia abajo** y la isoterma empieza en valores **negativos**: las dos uniones son **exotérmicas** (ΔH < 0). El escalón del dGMP es más grande (≈ −14 kcal/mol) que el del dTMP (≈ −9 kcal/mol): el dGMP libera **más calor** al unirse.
2. **Estequiometría (lo más importante):** mira dónde está el **punto de inflexión** en el eje x. Con dTMP está en **≈ 1**: **un dTMP por monómero**, es decir, **dos por dímero** (los dos centros activos ocupados). Con dGMP está en **≈ 0,5**: **un dGMP por dímero**, es decir, **solo uno de los dos centros** se ocupa (unión a **medio sitio**, *half-of-sites*).
3. **¿Cuadra con la SEC/SDS?** Sí: el **homodímero** tiene dos sitios; con n ≈ 1 por monómero los llena los dos y con n ≈ 0,5 solo uno. Que un ligando en un centro impida la unión en el otro indica **comunicación entre las subunidades** (asimetría inducida).
4. **¿Cuadra con las constantes cinéticas previas?** Las K<sub>M</sub> (22 y 30 µM) y las k<sub>cat</sub> (3,2 y 2,7 s⁻¹) son **parecidas**: la enzima usa bien **los dos sustratos**, dTMP algo mejor (mayor k<sub>cat</sub>/K<sub>M</sub>: 0,15 frente a 0,09 µM⁻¹ s⁻¹), y en la ITC **los dos se unen**. Las dos pendientes centrales son parecidas, así que las afinidades son del mismo orden. Pero ojo: **K<sub>M</sub> no es K<sub>D</sub>** (es una constante cinética), y los datos previos no decían nada de **cuántos sitios** se ocupan; eso es lo nuevo que aporta la ITC.
5. **Cuidado con ΔH:** que el dGMP desprenda más calor **no significa** que se una más fuerte: la afinidad la da **ΔG (K<sub>D</sub>)**. Un ΔH más negativo con un ΔG parecido significa un **TΔS más desfavorable** (compensación entalpía-entropía).

> **Respuesta de 10 (2):** Los dos ligandos se unen a la PfTMK de forma **exotérmica** (picos hacia abajo e isotermas negativas), con ΔH ≈ −9 kcal/mol para dTMP y ≈ −14 kcal/mol para dGMP. La diferencia principal está en la **estequiometría**: el punto de inflexión del dTMP está en una relación molar ≈ 1 (**un dTMP por monómero, dos por dímero**), mientras que el del dGMP está en ≈ 0,5 (**un dGMP por dímero**): el dGMP ocupa **solo uno de los dos centros activos** (unión a «medio sitio»), lo que implica que su unión en una subunidad impide o modifica la unión en la otra. Es **consistente** con la SEC y la SDS-PAGE, que muestran un **homodímero** (24,7/12,4 ≈ 2) con dos centros activos. También es compatible con los datos cinéticos previos: los dos nucleótidos son sustratos con K<sub>M</sub> y k<sub>cat</sub> parecidos (dTMP algo más eficiente), y en la ITC ambos se unen con afinidades del mismo orden. Sin embargo, la K<sub>M</sub> no es una constante de disociación, y los datos previos no informaban del número de sitios ocupados, que es lo que revela la ITC. El ΔH más negativo del dGMP no indica mayor afinidad (la da ΔG): con una K<sub>D</sub> parecida implica una contribución entrópica más desfavorable.

⚠️ Los valores son lecturas aproximadas de la figura del examen. El resultado de un dGMP por dímero coincide con el paper original (Chen *et al.*, *Biochemistry* 2020).

###### HMQC: modos de unión de los dos ligandos

**Lo justo de la técnica (Tema 7):** un **¹H-¹³C HMQC** es un espectro de RMN en 2D que da **un pico por cada grupo C–H** marcado; aquí se han marcado los **metilos de las Ile**. La posición del pico (**desplazamiento químico**) depende del **entorno** del grupo: si algo se une cerca o cambia la conformación, el pico **se mueve**.

**Cómo se razona:**

1. **Compara cada pareja negro/rosa.** La **I11** está casi en el mismo sitio con dTMP y con dGMP: su entorno apenas cambia (está lejos del sitio o se ve igual afectada por los dos).
2. La **I198** se desplaza **bastante más** con dGMP que con dTMP: su entorno es **distinto** según qué nucleótido esté unido, así que los dos ligandos **no se unen igual**.
3. **Relaciónalo con la ITC:** el dGMP solo ocupa **un centro del dímero**; un modo de unión distinto, que cambia el entorno de residuos como I198, es coherente con esa unión **asimétrica**.

> **Respuesta de 10 (HMQC):** El ¹H-¹³C HMQC de los metilos de Ile da un pico por cada metilo, cuyo desplazamiento químico depende de su entorno. Con dTMP (negro) y con dGMP (rosa), la mayoría de los picos coinciden o se mueven poco, como el de **I11**, cuyo entorno es casi igual con los dos ligandos. En cambio, la señal de **I198** aparece en una posición claramente **diferente** con dGMP: el entorno de este residuo depende del nucleótido unido, lo que indica que dTMP y dGMP tienen **modos de unión (o conformaciones del complejo) distintos**. Es coherente con la ITC, donde el dTMP ocupa los dos centros del dímero y el dGMP solo uno (unión asimétrica a «medio sitio»), y con el homodímero de la SEC/SDS-PAGE. Para confirmarlo, buscaría si con dGMP alguna señal aparece **duplicada** (una por subunidad ocupada y otra por la vacía).

⚠️ En la figura del examen no se ve con claridad un desdoblamiento de los picos; la lectura de posiciones es aproximada.

###### Apartado 3: dinámica molecular

**Lo justo de la técnica (Tema 8):** en una **dinámica molecular** se simula el movimiento de todos los átomos con las leyes de Newton. El **RMSD** mide **cuánto se aleja** la estructura en cada momento de la de partida: si sube y se estabiliza en una meseta baja, la estructura es **estable**; si sube mucho o fluctúa, **cambia o es inestable**.

**Cómo se razona:** en los paneles A (toda la proteína) y B (cadena principal), el RMSD con **dGMP (azul)** es **más alto y fluctúa más** que con **dTMP (naranja)**. En el panel C (el ligando), el dGMP también se mueve más dentro del sitio.

> **Respuesta de 10 (3):** Se representa el **RMSD** frente al tiempo de simulación respecto a la estructura inicial: (A) todos los átomos de la proteína, (B) la cadena principal y (C) el nucleótido. Con **dTMP** el RMSD alcanza una meseta **baja y estable**: el complejo es estable y el ligando permanece bien acomodado en el sitio. Con **dGMP** los valores son **mayores y más fluctuantes**, tanto en la proteína como en el ligando: el complejo es **menos estable** y el ligando más móvil. Es **consistente** con los datos previos: el dTMP es el mejor sustrato (menor K<sub>M</sub>, mayor k<sub>cat</sub>), y el dGMP se une de forma distinta y asimétrica, a un solo centro del dímero (ITC y HMQC), probablemente con un ajuste peor en el centro activo.

⚠️ La foto del examen es poco nítida: la forma de las curvas redibujadas es aproximada (en el panel A la etiqueta «dGMP» está sobre la curva más alta).

###### Apartado 4: otro parámetro de la trayectoria

> **Respuesta de 10 (4):** Sí. El más útil es el **RMSF** (fluctuación cuadrática media **por residuo**), que muestra **qué regiones** son más flexibles: por ejemplo, si los lazos que cierran el centro activo se mueven más con dGMP que con dTMP, o si las dos subunidades se comportan distinto (asimetría). También se podrían medir el **radio de giro (Rg)** (compacidad), los **puentes de H y contactos** ligando–proteína a lo largo del tiempo, las **distancias** entre el nucleótido y los residuos catalíticos, o estimar la **energía libre de unión** (MM-PBSA). Para validarlo con experimentos, el RMSF se compara con datos de **relajación de RMN** (R1, R2 y NOE heteronuclear, Tema 8).

⚠️ **Errores en las respuestas de compañeros de este ejercicio** (Comp. p. 16 y VIOQUE_3), aunque no sean de este tema: dicen que «el dTMP posee **mayor K<sub>M</sub>**, por lo que posee **mayor afinidad**». Es al revés por partida doble: el dTMP tiene **menor** K<sub>M</sub> (22 frente a 30 µM), y una K<sub>M</sub> **menor** indica **mayor afinidad aparente**. También usan «mayor ΔH, menos afín»: la afinidad la da **ΔG (Kd)**, no ΔH (lo vemos en el Tema 10).



## Para el Tema 10 · SLR1 y OsGID1/GA (VIOQUE_3 ej. 13), apartados iii y iv (ITC)

(El enunciado general y los apartados i y ii están en el PDF del Tema 2.)

<div class="enun" markdown="1">
**iii.** Tras analizar los resultados, dicho equipo decide profundizar en la interacción OsGD1:SLR1(M28-A112). Para ello realizan el experimento que se muestra debajo. Explique lo más brevemente posible el fundamento de la técnica utilizada y lo que pueda deducir de los resultados de la gráfica. **(1 punto)**
</div>

[[IMG img/emm02/ex_slr1_itc.jpg 62%]]
<p class="cap">Termogramas de ITC redibujados del examen (forma aproximada).</p>

<div class="enun" markdown="1">
**iv.** ¿Hay algún dato que se pueda obtener con la técnica pero que le es imposible deducir en esta representación? Razone la respuesta indicando qué datos necesita conocer. **(0.5 puntos)**
</div>

«OsGD1» es como lo escribe el enunciado; la proteína se llama **OsGID1**.

###### Apartado iii: la ITC

**Lo justo de la técnica (Tema 10):** la **calorimetría isotérmica de titulación (ITC)** inyecta poco a poco un compuesto sobre otro y mide el **calor** de cada inyección. En cada pico se suman dos calores: el de la **unión** (si la hay) y el de **dilución**, que aparece siempre al mezclar lo inyectado con el tampón de la celda y no tiene nada que ver con la unión. Por eso se hace un **control** inyectando sobre tampón solo: ese es el calor de dilución, que luego se resta.

**Cómo leer la figura:** hay dos trazas de potencia (µcal/s) frente al tiempo, y la flecha **EXO** apunta **hacia abajo** (exotérmico abajo):

- **«SLR1: tampón»** (arriba): SLR1(M28-A112) inyectada **sobre tampón solo**. Salen picos **hacia arriba**, todos **iguales**: el calor de dilución de esta proteína es **endotérmico** (absorbe calor).
- **«SLR1: tampón + OsGID1/GA»** (abajo): SLR1 inyectada sobre GID1 con GA. En las **primeras** inyecciones **casi no hay picos**; después van **creciendo** hasta igualarse con los del control.

**Cómo se razona:**

1. **¿Por qué al principio casi no hay pico?** Porque la SLR1 inyectada **se une** a GID1:GA, y esa unión **desprende calor** (exotérmica, hacia abajo). Ese calor **compensa** el calor de dilución, que va hacia arriba, y la suma queda cerca de cero.
2. **¿Por qué los picos crecen?** Según se **ocupa** GID1, cada inyección encuentra menos sitios libres: se une menos, hay menos calor de unión que compense y el pico se acerca al de dilución.
3. **¿Y al final?** Cuando GID1 está **saturada**, ya no hay unión y los picos son **iguales a los del control**: solo queda la dilución.

> **Respuesta de 10 (iii):** Es una **calorimetría isotérmica de titulación (ITC)**: se inyecta SLR1(M28-A112) sobre la celda y se mide, a temperatura constante, la potencia necesaria para compensar el **calor liberado o absorbido en cada inyección**. La traza superior (SLR1 sobre tampón) es el **control del calor de dilución**: picos **endotérmicos** (hacia arriba, con la flecha EXO hacia abajo) y constantes. Sobre OsGID1/GA, las primeras inyecciones dan picos **casi nulos**, que van **creciendo** hasta igualarse con los del control. Se explica porque la **unión** de SLR1 a OsGID1:GA es **exotérmica** (ΔH < 0) y su calor compensa el de dilución; a medida que OsGID1 se **satura**, se une menos ligando por inyección y solo queda el calor de dilución. Se deduce que SLR1(M28-A112) **se une directamente a OsGID1:GA** de forma **exotérmica y saturable**, lo que confirma la SEC.

⚠️ La forma de los picos está redibujada de una foto poco nítida; lo seguro es que el control tiene picos constantes y que con GID1/GA los primeros picos son mucho menores que los últimos.

###### Apartado iv: lo que la ITC puede dar pero no se ve aquí

> **Respuesta de 10 (iv):** Sí. La ITC permite obtener la **constante de afinidad (K<sub>a</sub> o K<sub>d</sub>)**, la **estequiometría (n)**, la **entalpía (ΔH)** y, a partir de ellas, **ΔG = −RT ln K<sub>a</sub>** y **ΔS = (ΔH − ΔG)/T**. Pero el termograma en bruto no basta: hay que **integrar cada pico** (calor por inyección), **restar el calor de dilución** del control y representar el calor por mol de inyectante frente a la **relación molar** (isoterma). Para eso hace falta conocer las **concentraciones exactas** de las dos proteínas (en la celda y en la jeringa), el **volumen de la celda** y la **temperatura**, y ajustar la isoterma a un modelo de unión.

⚠️ **Sobre la respuesta de los compañeros:**

- En **iii** dicen que la ITC «pasa de exotérmica a endotérmica al saturarse». Lo que **se ve** es cierto (al principio la señal neta es casi nula o algo exotérmica y al final los picos son endotérmicos), pero la explicación no: la **unión** es exotérmica siempre; lo que cambia es **cuánta unión hay** en cada inyección. Al saturarse **ya no hay unión** y solo queda el **calor de dilución**, que aquí es endotérmico y se resta como línea base.



## Para los Temas 10 (SPR, STD, ITC) y 6 (rayos X) · Enero 2025, pregunta 2 (CDK2 y NU6300)

##### EX-4 · Enero 2025, pregunta 2 completa · CDK2 y el inhibidor covalente NU6300 · 3,5 puntos

<div class="enun" markdown="1">
**2** En un trabajo de varios equipos (DOI: j.chembiol.2015.07.018) se ha estudiado de la inhibición por una serie de compuestos de la quinasa dependiente de ciclinas 2 (**CDK2**). El primer compuesto testado, conteniendo un grupo sulfona presentaba *in vitro* una K<sub>i</sub> de 2 µM, pero resultó ser ineficaz *in vivo*.

Buscando compuestos similares encontraron un derivado vinil-sulfona (NU6300) que, según datos de espectrometría de masas, se unía covalentemente a la proteína. Para comprobar este hallazgo hicieron los experimentos de la primera figura, con NU6300 y con NU6310, también inhibidor de CDK2. En el panel B se hizo lo mismo con distintas concentraciones de los dos compuestos. Los datos en negro son ajustes teóricos a las curvas.
</div>

[[IMG img/emm02/ex_cdk2_spr.jpg 80%]]
<p class="cap">SPR redibujado del examen (valores aproximados). A: respuesta normalizada con distintos tiempos de contacto. B: distintas concentraciones de inhibidor; en negro, los ajustes.</p>

<div class="enun" markdown="1">
**2.1** Explique brevemente en qué consiste la técnica que están utilizando, para qué, qué se puede observar y qué parámetros se pueden deducir de las curvas. **(0,75 puntos)**

**2.2** Comente los resultados de la gráfica, explicando de forma razonada si son o no consistentes con lo deducido de los datos de espectrometría de masas. **(0,75 puntos)**

**2.3** Los autores obtienen entonces la estructura del complejo CDK2/ciclina A unido a NU6300 mediante difracción de rayos X, y muestran la figura a la derecha. Comente la imagen indicando qué es lo que se muestra y qué puede usted deducir de la misma. **(1 punto)**

**2.4** Discuta brevemente si se podrían diferenciar —y cómo, en caso afirmativo— los dos inhibidores en un experimento de STD. **(0,5 puntos)**

**2.5** ¿Hay otra técnica por la que se pueda estudiar la interacción? Coméntela en dos o tres líneas. **(0,5 puntos)**
</div>

[[IMG img/emm02/ex_cdk2_estructura.jpg 90%]]
<p class="cap">Figura del apartado 2.3 (imagen estereoscópica del complejo CDK2/NU6300 con su mapa de densidad electrónica), tomada del original del paper.</p>

**De qué tema es cada parte:** la **espectrometría de masas** del 2.2 es de este tema. El **SPR** (2.1 y 2.2) y el **STD** (2.4) son del **Tema 10** y los **rayos X** (2.3) del **Tema 6**: te los resuelvo todos aquí con lo justo de cada técnica.

###### Apartado 2.1: SPR

**Lo justo de la técnica (Tema 10):** en la **resonancia de plasmón superficial (SPR)** una proteína se fija sobre una lámina de oro y se hace pasar por encima una disolución del compuesto. Cuando el compuesto se pega, cambia el **índice de refracción** junto a la superficie, y eso cambia el ángulo al que la luz «resuena» con los electrones del oro. La señal (en **RU**, unidades de respuesta) es proporcional a **cuánta masa se ha pegado**, en **tiempo real** y sin marcar nada.

> **Respuesta de 10 (2.1):** Es **resonancia de plasmón superficial (SPR)**. La CDK2 se inmoviliza en un chip con una película de oro y se hace fluir el inhibidor. La unión cambia el **índice de refracción** cerca de la superficie, lo que desplaza el ángulo de resonancia del plasmón, y la respuesta (RU) es proporcional a la masa unida, medida **en tiempo real y sin marcaje**. Se observa la **fase de asociación** (durante la inyección), la **meseta** (equilibrio) y la **fase de disociación** (al pasar tampón). En el panel A se varía el **tiempo de contacto** (respuesta normalizada) para ver si la disociación depende de él, como ocurriría si se formara un enlace covalente. En el panel B se inyectan **concentraciones crecientes** y, ajustando las curvas a un modelo de unión (en negro), se obtienen la constante de asociación **k<sub>on</sub>**, la de disociación **k<sub>off</sub>** y la constante de disociación de equilibrio **K<sub>D</sub> = k<sub>off</sub>/k<sub>on</sub>** (también de la respuesta en la meseta frente a la concentración).

###### Apartado 2.2: ¿es consistente con la espectrometría de masas?

**Lo que dice la MS.** Si NU6300 forma un **enlace covalente** (la vinil-sulfona reacciona con un residuo nucleófilo de la proteína, en el paper una **Lys**), el complejo **no se rompe** al ionizar y la masa deconvolucionada de la CDK2 **aumenta exactamente la masa del inhibidor** (en esta reacción de adición no se libera ningún grupo). Un inhibidor no covalente se soltaría y verías la CDK2 con su masa normal.

**Lo que dice el SPR (lo justo).** Las curvas son respuesta (cuánto ligando hay pegado a la proteína inmovilizada) frente al tiempo. Primero se inyecta el compuesto (sube: **asociación**) y luego se pasa tampón (baja: **disociación**). En el panel A se varía el **tiempo de contacto** (las inyecciones empiezan a −240, −120, −60 y −30 s y acaban todas a 0).

**Cómo se razona:**

1. **¿Qué esperarías si la unión fuera covalente?** Que la señal **no volviera a cero** en la disociación, porque el compuesto se queda pegado para siempre, y que la fracción que se queda **aumentara con el tiempo de contacto** (cuanto más tiempo juntos, más moléculas han tenido tiempo de reaccionar).
2. **¿Qué se ve?** Con **los dos compuestos**, la señal **vuelve prácticamente a la línea base**, y la curva de disociación es **la misma** sea cual sea el tiempo de contacto. Las curvas del panel B se ajustan bien a un modelo **reversible 1:1** (ajustes en negro). NU6300 se comporta **casi igual** que NU6310.
3. **Entonces, ¿contradice a la MS?** En apariencia sí. La forma de reconciliarlo es pensar en el **tiempo**: un inhibidor covalente suele unirse en **dos pasos**, primero un complejo **reversible rápido** (lo que ve el SPR en segundos o minutos) y después la **reacción covalente, lenta**. La MS se hace tras **incubar mucho más tiempo**, y entonces sí se ve el aducto.

> **Respuesta de 10 (2.2):** La espectrometría de masas indica unión **covalente** porque la masa de la CDK2 aumenta en la masa del NU6300 (**aducto**): el enlace covalente resiste la ionización, mientras que un ligando no covalente se disociaría. En el SPR, en cambio, **ambos compuestos** muestran una asociación y una disociación rápidas y la señal **vuelve a la línea base** tras la inyección; además, la disociación de NU6300 **no depende del tiempo de contacto** (panel A) y las curvas se ajustan a un modelo reversible (panel B). Si la unión covalente fuera rápida, esperaríamos una fracción de señal **que no se disocia** y que **aumentara con el tiempo de contacto**. Los datos solo son compatibles si la unión ocurre en **dos etapas**: un reconocimiento **reversible** rápido (lo que mide el SPR en la escala de segundos a minutos) seguido de una **reacción covalente lenta**, que solo se detecta tras incubaciones largas como las de la MS. Para comprobarlo se podría medir la MS a distintos tiempos de incubación, o hacer en SPR inyecciones mucho más largas.

⚠️ **No he podido comprobar en el paper** cuánto tiempo incubaron para la MS ni cómo lo interpretan ellos: la explicación de los dos pasos es la que encaja con la figura. ⚠️ **Error en la respuesta de los compañeros** (Comp. p. 3–4): dicen que «la meseta que encontramos afirma que se queda mucho tiempo ligado a ella». La meseta es la **asociación durante la inyección** (equilibrio de unión), no la disociación: en cuanto se pasa tampón, **la señal cae a cero**. La meseta no dice nada de la covalencia.

###### Apartado 2.3: el mapa de densidad electrónica

**Lo justo de la técnica (Tema 6):** en la **difracción de rayos X** de un cristal, los rayos X rebotan en los **electrones**. Del patrón de difracción se calcula un **mapa de densidad electrónica** (la «malla» que se ve en la figura), y dentro de él se coloca el modelo atómico. Donde hay malla, hay electrones: hay átomos y enlaces.

> **Respuesta de 10 (2.3):** La figura muestra el **sitio de unión de ATP** de la CDK2 con el NU6300 (en amarillo) y los residuos que lo rodean (en verde): E81 y L83 de la **bisagra** (*hinge*), F80 (residuo *gatekeeper*), F82, H84 y **K89**. La malla es el **mapa de densidad electrónica** (tipo 2F<sub>o</sub>−F<sub>c</sub>) calculado a partir de la difracción, sobre el que se ha construido el modelo. Se deduce que: (1) el inhibidor ocupa el **bolsillo del ATP** y forma puentes de H con la bisagra (inhibidor **competitivo con el ATP**); (2) la densidad es **continua** entre el grupo **vinil-sulfona** y la cadena lateral de la **Lys89**, lo que indica un **enlace covalente** entre ambos; (3) la densidad bien definida alrededor del ligando indica que su posición está bien determinada (ocupación alta). Es la confirmación estructural del aducto detectado por espectrometría de masas.

Los dos paneles son **casi idénticos**: es una **vista estereoscópica** (dos imágenes ligeramente giradas para verla en 3D cruzando la vista), no dos complejos distintos. ⚠️ **Error en la respuesta de los compañeros** (Comp. p. 5): en el 2.4 escriben «NU6200»; es **NU6300**. El resto de su razonamiento del STD es correcto.

###### Apartado 2.4: STD

**Lo justo de la técnica (Tema 10):** en el **STD** (*saturation transfer difference*, una técnica de RMN) se **satura** la proteína con un pulso de radiofrecuencia y esa saturación pasa a las moléculas de **ligando que están unidas**. Cuando el ligando **se suelta**, se lleva la «marca» a la disolución, donde se acumula y se detecta. Hace falta, por tanto, que el ligando **entre y salga** del sitio muchas veces (**intercambio rápido**, K<sub>D</sub> de µM a mM).

> **Respuesta de 10 (2.4):** Sí. El STD detecta ligandos que se unen **de forma reversible** e **intercambian rápidamente** entre la forma libre y la unida: la saturación de la proteína se transfiere al ligando unido y, al disociarse, se acumula en el ligando libre, cuyas señales aparecen en el espectro diferencia. **NU6310**, inhibidor **no covalente**, daría señales STD (y su intensidad relativa indicaría qué protones están más en contacto con la proteína: el epítopo). **NU6300**, una vez formado el **enlace covalente**, ya **no se disocia** y no puede transferir la saturación a la disolución, así que su señal STD sería débil y **disminuiría con el tiempo** a medida que avanza la reacción covalente. Siguiendo el STD a lo largo del tiempo se distinguirían los dos inhibidores.

###### Apartado 2.5: otra técnica para la interacción

> **Respuesta de 10 (2.5):** Para NU6310 (reversible), la **ITC** daría directamente K<sub>D</sub>, n y ΔH, y con ellas ΔG y ΔS. Para NU6300 la ITC de equilibrio no tiene sentido, porque la unión covalente es **irreversible**. Lo adecuado es seguir **la formación del aducto en el tiempo por espectrometría de masas** (fracción de CDK2 modificada frente al tiempo y a la concentración, de donde salen k<sub>inact</sub> y K<sub>I</sub>), o un **ensayo de actividad con dilución rápida** (*jump dilution*): si la actividad no se recupera al diluir, la inhibición es irreversible. También se podría usar el **¹H-¹⁵N HSQC** (Tema 7) para ver qué residuos del bolsillo cambian con cada inhibidor.



## Para el Tema 3 (CD), con DSC (9) y SPR/ITC (10) · Cucurbiturilos (VIOQUE_3 ej. 9) (✅ la parte de CD ya está en el PDF del Tema 3)

##### EX-5 · Cucurbiturilos y lisinas dimetiladas · ejercicio 9 de VIOQUE_3 (pregunta recordada)

<div class="enun" markdown="1">
**Lo que se recuerda del enunciado:** «5 técnicas: **dicroísmo circular**, **microcalorimetría diferencial de barrido**, **dispersión de luz ultravioleta**, **resonancia de plasmón en superficie** y **calorimetría de titulación isotérmica**. Unas moléculas sintéticas macrocíclicas que se unen a lisinas dimetiladas. ¿Cómo varía el dicroísmo según cuánto de la molécula le añades a la proteína?»
</div>

Es una pregunta **recordada** (no tenemos el enunciado ni la figura) sobre el mismo sistema que la pregunta 1 de **Enero 2025** (la lectina RSL dimetilada con el cucurbiturilo Q7, del grupo de P. Crowley). Lo de este tema es la **dispersión de luz**; el CD es del **Tema 3**, la DSC del **Tema 9** y el SPR y la ITC del **Tema 10**.

> **Respuesta (parte de dispersión de luz):** Los cucurbiturilos se unen a las **lisinas dimetiladas** de la superficie. Como un mismo macrociclo puede unir **dos proteínas** a la vez (Q8, por ejemplo, alberga dos grupos), o porque la unión cambia la carga superficial, al añadirlos la proteína puede **asociarse** o **agregar**. La dispersión de luz lo detecta: si al valorar con el macrociclo **aumenta la luz dispersada** (A a λ > 320 nm en UV-Vis, o el tamaño y el PDI en DLS), se están formando **ensamblajes o agregados** más grandes; si no cambia, la unión no altera el estado de asociación. Es un **control imprescindible** antes de interpretar el CD, porque las partículas grandes **dispersan la luz** y **distorsionan el espectro de CD**.


**El resto de técnicas de la pregunta** (sin la figura, solo lo que aportaría cada una):

- **CD (Tema 3) —lo que pregunta el enunciado recordado—:** si el macrociclo solo se une a las **lisinas de la superficie**, la **estructura secundaria no cambia**: el espectro de CD en el UV lejano debe quedar **igual** al añadir cantidades crecientes. Si el espectro cambia (o pierde intensidad), es que la unión **altera el plegamiento**, o que hay **agregación** que dispersa la luz (de ahí el control de dispersión de luz). ⚠️ El macrociclo no es quiral y no da CD propio, pero conviene medirlo solo como control, como el «Only CTAB» de Enero 2026.
- **DSC (Tema 9):** el pico de desnaturalización da la **Tm** y la **ΔH**. Si el macrociclo **estabiliza** la proteína al unirse, la Tm **sube**; si no cambia, la unión no afecta a la estabilidad.
- **SPR e ITC (Tema 10):** miden la **unión** directamente. La SPR da **k<sub>on</sub>, k<sub>off</sub> y K<sub>D</sub>**; la ITC da **K<sub>D</sub>, n** (cuántos macrociclos por proteína, que debería coincidir con el número de lisinas dimetiladas accesibles) y **ΔH**, y de ahí ΔG y ΔS.

⚠️ Al ser una pregunta recordada, no sé exactamente qué gráfica daban; la respuesta explica lo que la técnica podía aportar.

<div class="newpage"></div>

