<div class="cab" markdown="1">
<div class="t1">Tema 7 : Resonancia magnética nuclear</div>
<div class="t2">2º CURSO / PRIMER CUATRIMESTRE</div>
<div class="n">JAVIER FALERO ÁLVAREZ</div>
<div class="g">GRADO EN BIOQUÍMICA · ESTRUCTURA DE MACROMOLÉCULAS</div>
<hr>
</div>

[[TOC]]



<div class="newpage"></div>

# 1.Qué es la RMN y para qué sirve <span class="bx">· base para el examen</span>

## 1.1 La técnica en una frase

Algunos núcleos atómicos se comportan como **imanes diminutos**. Si se mete la proteína dentro de un **imán muy potente**, esos núcleos se orientan con el campo, y se les puede dar un «empujón» con una onda de **radio** (la misma clase de onda que la de una emisora de FM). Cada núcleo solo responde a **una frecuencia concreta**, y esa frecuencia cambia un poquito según **qué tiene alrededor**: si está en una hélice o en un lazo, junto a un anillo aromático o rodeado de agua, si hay un ligando pegado cerca… La **resonancia magnética nuclear (RMN)** mide esas frecuencias. El resultado, el **espectro**, es una lista de señales en la que cada una corresponde a un átomo concreto de la proteína.

Es la misma física que la **resonancia magnética de los hospitales**: allí se miden los H del agua del cuerpo; aquí, los de una proteína en un tubo.

## 1.2 Qué la hace especial

- La proteína está **en disolución**, como en la célula, a la temperatura y el pH que se quieran. No hace falta cristalizarla (rayos X, Tema 6) ni congelarla (crio-EM, Tema 5).
- Da información **átomo a átomo**: se puede saber qué residuo concreto cambia cuando se une un ligando, cuál se mueve o cuál está desplegado.
- Mide **movimientos** (dinámica) en tiempos muy distintos, desde picosegundos hasta segundos.
- **Su gran limitación es el tamaño.** Por encima de ~30–50 kDa las señales se hacen anchas y se pisan unas a otras (apartado 3).
- **Necesita mucha muestra** (~0,1–1 mM, cientos de µL), y además **marcada con isótopos** ¹⁵N y ¹³C (apartado 2.1).

| Para qué se usa la RMN en proteínas | Qué se mira | Apartado |
|---|---|---|
| ¿Está **plegada**? | Si las señales están repartidas o amontonadas | 4 |
| ¿Dónde se une un **ligando**? | Qué señales se mueven (CSP) o desaparecen | 5–6 |
| ¿Cómo de **rápido** se une? | Cómo se mueven las señales al añadir ligando | 6 |
| ¿Qué partes son **flexibles**? | Relajación y NOE heteronuclear | 3, 9 |
| La **estructura** 3D | Distancias entre H (NOE) → conjunto de modelos | 9–10 |

# 2.Cómo funciona: espín, campo y pulso <span class="bx">· base para el examen</span>

## 2.1 Núcleos que son imanes: el espín

Muchos núcleos tienen una propiedad llamada **espín**: se comportan como si fueran pequeñas bolas cargadas girando sobre sí mismas, y una carga que gira es un **imán** (como una brújula diminuta). No todos los núcleos la tienen:

- **Sí** tienen espín útil (**I = ½**): el **¹H**, el **¹³C**, el **¹⁵N** y el **³¹P**.
- **No** tienen (I = 0): el **¹²C** y el **¹⁶O**, que son justo los isótopos normales del C y del O. Son «invisibles».

Esto es un problema: en una proteína normal, casi todos los C son ¹²C y casi todos los N son ¹⁴N (que da señales malas). Por eso hay que **marcar** la proteína: se expresa en *E. coli* dándole como **únicas fuentes** de N y C el **¹⁵NH₄Cl** y la **¹³C-glucosa**, y así todos los N y C de la proteína salen ¹⁵N y ¹³C.

## 2.2 Dentro del imán: dos niveles de energía (efecto Zeeman)

Fuera de un campo magnético, las brújulas nucleares apuntan en cualquier dirección y todas tienen la misma energía. Dentro de un campo **B₀** (el del imán del aparato), un núcleo de espín ½ solo puede ponerse de **dos maneras**:

- **α**: a favor del campo. Es la más cómoda, la de **menos energía**.
- **β**: en contra del campo. Más energía.

Es como una brújula en el campo de la Tierra: apuntar al norte cuesta menos que apuntar al sur. La diferencia de energía entre los dos niveles es proporcional a la intensidad del imán:

<div class="fml">ΔE = h·ν = ħ·γ·B₀</div>

- **B₀**: lo potente que es el imán (en teslas, T). Cuanto más fuerte, más separados los niveles.
- **γ** (**razón giromagnética**): lo «buen imán» que es cada tipo de núcleo. El ¹H es el mejor: su γ es ~4 veces la del ¹³C y ~10 veces la del ¹⁵N.
- **h** y **ħ** (= h/2π): la constante de Planck.

Esta separación en dos niveles se llama **efecto Zeeman**.

[[IMG img/emm07/c7_zeeman.jpg 100%]]
<p class="cap">Izquierda: los dos niveles se separan más cuanto mayor es B₀. Centro: la población de α es solo un poco mayor que la de β. Derecha: los espines en el campo; los rojos (α) apuntan a favor de B₀ y los azules (β) en contra, y cada uno gira en cono alrededor de B₀.</p>

**Por qué la RMN es tan poco sensible.** Para que haya señal tiene que haber **más núcleos abajo (α) que arriba (β)**: los de abajo absorben la onda de radio y suben. Pero la diferencia de energía es tan pequeña que el calor del ambiente casi iguala las dos poblaciones (es la **distribución de Boltzmann**). A 400 MHz, de cada millón de ¹H solo sobran unos **64** en α. Solo esos pocos dan señal. Por eso se usan **imanes cada vez más potentes** (de 600 a 1200 MHz), **muestras concentradas** y **sondas enfriadas** (criogénicas, que meten menos ruido).

## 2.3 La frecuencia de Larmor: la «emisora» de cada núcleo

Las brújulas nucleares no se quedan quietas apuntando al campo: **giran en cono** alrededor de él, como una **peonza** inclinada que bambolea mientras gira. A ese movimiento se le llama **precesión**, y su velocidad es la **frecuencia de Larmor**:

<div class="fml">ν₀ = γ·B₀ / 2π</div>

Es justo la frecuencia de la onda de radio que el núcleo es capaz de absorber: si se le manda esa frecuencia, absorbe (**entra en resonancia**, de ahí el nombre); si se le manda otra, no le pasa nada. Igual que un columpio: solo sube si lo empujas al ritmo de su balanceo.

En un imán de 14,1 T, el ¹H resuena a **600 MHz**, el ¹³C a ~150 MHz y el ¹⁵N a ~60 MHz. Por eso los aparatos se nombran por la frecuencia del ¹H: «un 600», «un 900».

## 2.4 El experimento: pulso, señal (FID) y espectro

**El punto de partida.** Si se suman todas las brújulas nucleares de la muestra, como hay un poquito más en α, sale una pequeña **magnetización neta (M)** que apunta en la dirección del campo (el eje **z**). Mientras M apunte en z, no se puede medir: es una flecha quieta en la misma dirección que el imán gigante.

**Los pasos:**

1. **El pulso.** Se envía durante unos microsegundos una onda de radio a la frecuencia de Larmor (es un segundo campo, **B₁**, perpendicular a B₀). El efecto es **tumbar M**. Un **pulso de 90°** la deja en el **plano xy**, perpendicular al campo.
2. **La señal.** Tumbada en el plano xy, M **gira** alrededor de z a la frecuencia de Larmor, como la aguja de un reloj muy rápido. Un imán que gira junto a una **bobina** de cable genera una corriente eléctrica en ella (es el principio de una dinamo). Esa corriente es la señal.
3. **La FID.** La señal oscila y se va **apagando** poco a poco, porque M vuelve a su posición de equilibrio (es la **relajación**, apartado 3). Por eso se llama **FID** (*free induction decay*, «decaimiento de la inducción libre»).
4. **Del tiempo a las frecuencias.** En la muestra hay muchos núcleos, cada uno girando a **su** frecuencia, así que la FID es una **mezcla** de muchas oscilaciones a la vez, como un acorde con muchas notas. La **transformada de Fourier** es una operación matemática que separa esa mezcla en sus notas: convierte la FID (señal frente a tiempo) en el **espectro** (intensidad frente a frecuencia), con **un pico por cada frecuencia** distinta.

[[IMG img/emm07/c7_pulso.jpg 96%]]
<p class="cap">Izquierda: la FID, suma de dos frecuencias que decaen, y su transformada de Fourier, con dos picos. Derecha: el pulso B₁ (verde) tumba M (gris → morado) al plano xy; al girar ahí, M induce la señal en la bobina (naranja).</p>

# 3.Relajación: T₁, T₂ y el tamaño de la proteína <span class="ex">· ha caído en examen</span>

## 3.1 Qué son T₁ y T₂

Después del pulso, M está tumbada en el plano xy. Poco a poco vuelve a su sitio (de pie, en z). Esa vuelta al equilibrio se llama **relajación**, y tiene **dos partes** que ocurren a la vez:

- **T₁ (relajación longitudinal o espín-red)**: es lo que tarda la componente **vertical** (M<sub>z</sub>) en **volver a crecer** hasta su valor inicial. Para eso los núcleos tienen que **devolver la energía** que absorbieron al **entorno** (al resto de la molécula y al disolvente, lo que se llama «la red»). En la práctica, T₁ dice **cuánto hay que esperar** antes de repetir el experimento.
- **T₂ (relajación transversal o espín-espín)**: es lo que tarda en **desaparecer** la componente **horizontal** (M<sub>xy</sub>), que es la que da la señal. Desaparece porque las brújulas individuales **se desfasan**: cada una nota campos un poco distintos de sus vecinas y gira a una velocidad algo distinta. Al principio todas giran juntas, como un grupo de corredores que sale a la vez; al rato están repartidas por toda la pista, y si se suman se anulan. Aquí no hay intercambio de energía con el entorno.

Siempre se cumple **T₂ ≤ T₁**: la señal horizontal se puede perder por desfase antes de que la vertical se haya recuperado.

[[IMG img/emm07/c7_relax.jpg 82%]]
<p class="cap">Arriba: M<sub>z</sub> crece con T₁ (verde) y M<sub>xy</sub> cae con T₂ (morado). Abajo, en 3D y con los mismos colores: las flechas verdes son M<sub>z</sub> creciendo tras el pulso; las moradas, los espines del plano xy abriéndose en abanico hasta que su suma se anula.</p>

**Ojo:** relajarse **no** es «emitir radiación». El núcleo no suelta la energía en forma de luz u ondas de radio (eso es despreciable). La pierde porque los **campos magnéticos que fluctúan** a su alrededor (creados por los núcleos vecinos al moverse la molécula) le «roban» la energía.

## 3.2 Por qué depende del tamaño: el tiempo de correlación τc

Lo que hace relajar a un núcleo son esos **campos que fluctúan** cuando la molécula **gira** en la disolución (las moléculas en agua están dando vueltas sin parar). Lo rápido que gira una molécula se mide con el **tiempo de correlación rotacional (τc)**: aproximadamente, el tiempo que tarda en girar un radián (~57°). Cuanto **más grande** es la molécula, **más despacio** gira y más largo es τc. Una regla aproximada, en agua a 25 °C: **τc (ns) ≈ 0,6 × masa (kDa)**. Una proteína de 10 kDa tiene τc ≈ 6 ns.

**Y el tamaño cambia la forma de las señales:**

- Una **molécula pequeña** gira rápido (τc corto). Los campos de alrededor fluctúan tan deprisa que se promedian, las brújulas apenas se desfasan, y **T₂ es largo**: la FID dura mucho y las **señales son finas**.
- Una **proteína grande** gira lento (τc largo). Las brújulas se desfasan enseguida, **T₂ es corto**: la FID se apaga pronto y las **señales son anchas**. Además, una proteína grande tiene **más** señales, así que se **pisan** unas con otras.

La relación entre la anchura de una señal (a media altura) y T₂ es:

<div class="fml">Δν½ = 1 / (π·T₂)</div>

Cuanto más corto es T₂, más ancha la señal. Una señal que dura poco en el tiempo es ancha en frecuencia: es una propiedad general de la transformada de Fourier.

[[IMG img/emm07/c7_tauc.jpg 70%]]
<p class="cap">Izquierda: T₁ (verde) y T₂ (morado) frente a τc. En la zona de las macromoléculas (a la derecha del mínimo), al crecer τc <b>T₁ sube y T₂ baja</b>. Centro: una proteína pequeña (azul) da una señal fina y una grande (rojo) una ancha. Abajo, a la misma escala: la <b>ubiquitina</b> (8,5 kDa, azul) y la <b>hemoglobina</b> (64 kDa, rojo); la grande gira más despacio.</p>

<div class="examen" markdown="1">
📌 **Ha caído en examen** (1.ª convocatoria 2024): explicar T₁ y T₂. Resuelto en **EX-6**.

**Ojo:** en las macromoléculas, T₁ **no** se acorta al aumentar τc: a la derecha del mínimo de la curva, **T₁ se alarga y T₂ se acorta** al crecer τc. Solo para moléculas pequeñas (a la izquierda del mínimo) T₁ baja al aumentar τc.
</div>

**Cómo se supera el límite de tamaño** <span class="nx">· solo leer</span><br>Hay tres trucos. La **deuteración** cambia los ¹H que no se intercambian con el agua por ²H (deuterio), que es peor imán (γ más pequeña) y por tanto «molesta» menos a sus vecinos, con lo que T₂ se alarga. El **TROSY** es un tipo de experimento que se queda solo con la parte de la señal que relaja más despacio. El **marcaje selectivo de metilos** marca solo los grupos CH₃ de Ile, Leu y Val en una proteína deuterada: los metilos giran muy rápido sobre su enlace aunque la proteína sea enorme, así que dan señales finas. Así se llega a complejos de cientos de kDa. Es lo que se hace en el ejercicio de la **PFTMK** (EX-4): HMQC de los **metilos de Ile**.

# 4.El desplazamiento químico <span class="ex">· ha caído en examen</span>

## 4.1 Qué es

Si todos los ¹H de la proteína resonaran exactamente a la misma frecuencia, el espectro sería un solo pico y la RMN no serviría para nada. Lo que la hace útil es que **cada núcleo nota un campo un poco distinto**.

**Por qué.** Cada núcleo está rodeado de **electrones**. Dentro del imán, esos electrones se mueven y crean un pequeño campo **en contra** de B₀, que **protege** al núcleo de una parte del campo externo. Es el **apantallamiento**: como una sombrilla que tapa un poco el sol. Cuantos más electrones tiene alrededor, más apantallado está, menos campo nota y a menor frecuencia resuena. Como la cantidad de electrones depende de **a qué está unido el átomo y qué tiene cerca**, la frecuencia de cada núcleo es una pista de su **entorno químico**.

**Cómo se expresa.** Las diferencias son minúsculas (unas pocas millonésimas de la frecuencia), así que se dan en **partes por millón (ppm)** respecto a una molécula de referencia (TMS o DSS). Eso es el **desplazamiento químico (δ)**:

<div class="fml">δ (ppm) = (ν − ν<sub>ref</sub>) / ν<sub>ref</sub> × 10⁶</div>

La ventaja de dividir por ν<sub>ref</sub> es que δ **no depende del imán**: una señal a 8,3 ppm sale a 8,3 ppm en un aparato de 400 MHz y en uno de 900 MHz. Por tradición, en los espectros δ **crece hacia la izquierda**.

- **Desapantallado** (pocos electrones alrededor: unido a un N o un O, que se los llevan, o cerca de un anillo aromático): δ **alto**, a la **izquierda**.
- **Apantallado** (muchos electrones alrededor, como los H de un metilo): δ **bajo**, a la **derecha**.

<div class="keep" markdown="1">

## 4.2 Las regiones del espectro ¹H de una proteína

Cada tipo de H de una proteína cae en una zona característica:

| Grupo | δ ¹H típico |
|---|---|
| **H de amida** (N–H de la cadena principal), azul | **7–10 ppm** |
| **Aromáticos** (anillos de Phe, Tyr, Trp), verde | 6,5–7,5 ppm |
| **Hα** (el H del carbono α), gris | 3,5–5,5 ppm |
| **Metilos** (CH₃) y otros alifáticos, naranja | 0–2 ppm |

</div>

[[IMG img/emm07/c7_1d.jpg 100%]]
<p class="cap">Izquierda: espectro ¹H de una proteína plegada (arriba) y desplegada (abajo), coloreado por regiones. Derecha: de dónde sale cada región en la ubiquitina, con los mismos colores: H de amida (azul), aromáticos (verde), Hα (gris) y metilos (naranja).</p>

## 4.3 Dispersión: ver si la proteína está plegada

Esta es la aplicación más sencilla y una de las que más se pregunta.

**En una proteína plegada**, cada residuo tiene un entorno **único**: uno está enterrado en el núcleo, otro justo encima de un anillo de Phe, otro en una hélice, otro en una lámina. Cada uno nota un apantallamiento distinto, así que las señales salen **repartidas** por todo el espectro (se dice que están **dispersas**): las amidas, desde ~6,5 hasta ~10 ppm; y hay metilos incluso **por debajo de 0 ppm** (los que quedan encima de un anillo aromático).

**En una proteína desplegada**, todos los residuos están igual: rodeados de agua y sin vecinos fijos. Sus entornos se parecen, así que las señales se **amontonan** en los valores típicos de los aminoácidos sueltos (llamados de «*random coil*», ovillo al azar): las **amidas entre 7,8 y 8,5 ppm** y los metilos en ~0,9 ppm.

**Regla de examen:** **señales dispersas = plegada**; **señales amontonadas en 7,8–8,5 ppm = desplegada o desordenada**. Es lo que hay que reconocer en el ARID de Diciembre 2019 (EX-3).

Hay un caso intermedio, el **glóbulo fundido** (Tema 9): tiene estructura secundaria pero las cadenas laterales se mueven mucho. Sus señales están **dispersas como en el nativo pero son anchas** (cada residuo salta entre muchas conformaciones, apartado 6), y a veces ni se ven. Al desnaturalizarlo con urea aparecen las señales finas y amontonadas del desplegado:

[[IMG img/emm07/s7_d30.jpg 68%]]
<p class="cap">HSQC de una proteína con urea creciente. A 0 M (glóbulo fundido) casi no se ven señales, porque son muy anchas; a 10 M urea o 8 M cloruro de guanidinio (desplegada) hay muchas señales finas, todas entre ~7,7 y 8,8 ppm de ¹H.</p>
<p class="cap src">Redfield C. (2004) Protein NMR Techniques, Methods Mol. Biol. 278, Humana Press.</p>

# 5.Espectros 2D: el HSQC <span class="ex">· ha caído en examen</span>

## 5.1 Por qué hace falta el 2D

Una proteína de 100 residuos tiene **cientos de H**. En un espectro normal (1D, solo el eje de ¹H) sus señales se pisan unas con otras (figura del apartado 4.2) y no se puede distinguir ninguna. La solución es **abrir un segundo eje**: un espectro **bidimensional (2D)** reparte las señales en un **plano**, con el δ de un núcleo en un eje y el de otro núcleo en el otro. Es como pasar de una lista de nombres a un mapa con calles y números: lo que en una línea se pisaba, en el plano queda separado.

## 5.2 El ¹H-¹⁵N HSQC: la «huella dactilar» de la proteína

El **HSQC** (*heteronuclear single quantum coherence*) es el espectro 2D más usado. Da **un punto por cada pareja H–N unidos directamente por un enlace**. Cada punto se coloca en el plano según el δ de su ¹H (eje x) y el de su ¹⁵N (eje y).

**Cómo «sabe» el aparato qué H está unido a qué N.** Los dos núcleos se «comunican» a través de los electrones del enlace que los une (es el **acoplamiento escalar**, apartado 8; para un enlace N–H vale ¹J<sub>NH</sub> ≈ 90 Hz). El experimento pasa la magnetización del ¹H al ¹⁵N por ese enlace y de vuelta. Solo los pares **unidos por un enlace** dan pico.

**Cómo se lee:**

- **Eje x**: δ ¹H (6–10 ppm). **Eje y**: δ ¹⁵N (100–135 ppm).
- **Cada punto es un enlace N–H**. Casi todos son el **N–H de la cadena principal** (el del enlace peptídico), y cada residuo tiene uno, así que hay **un punto por residuo**. **Excepciones:** las **prolinas** no dan punto (su N está en el anillo y no tiene H), ni el **primer residuo** (su NH₃⁺ intercambia el H con el agua tan rápido que no se ve).
- Salen también algunos N–H de **cadenas laterales**: **parejas** de puntos a la misma altura de ¹⁵N (~112 ppm), que son los NH₂ de **Asn y Gln**; los N–H del anillo de los **Trp** (~10 ppm de ¹H, ~129 de ¹⁵N); y las **Gly**, más arriba (~105–110 ppm de ¹⁵N).
- Necesita la proteína **marcada con ¹⁵N** (apartado 2.1).

[[IMG img/emm07/c7_hsqc.jpg 70%]]
<p class="cap">Arriba: HSQC de una proteína plegada (azul, puntos dispersos) y desplegada (rojo, puntos amontonados en 7,8–8,5 ppm de ¹H). Abajo, con los mismos colores: cada palito azul es un enlace N–H de amida de la ubiquitina, y cada uno da un punto del HSQC; en la cadena desplegada (rojo) todos los N–H tienen un entorno parecido.</p>

El HSQC es tan sensible al entorno que funciona como una **huella dactilar** de la proteína: si cambia la conformación, se une un ligando, se pliega o se despliega, los puntos **se mueven**. Para saber qué residuo es cada punto hay que **asignar** el espectro (apartado 10).

## 5.3 El ¹H-¹³C HSQC/HMQC

Es lo mismo, pero con **¹³C**: un punto por cada grupo C–H. Se usa sobre todo para los **metilos** (los CH₃ de Ile, Leu, Val, Ala, Met y Thr). Sus señales son **intensas** (tres H iguales suman su señal) y **finas** (el metilo gira muy rápido sobre su enlace), así que sirven para estudiar proteínas grandes. El **HMQC** (*heteronuclear multiple quantum coherence*) es una variante que da la misma información; para el examen, **HSQC y HMQC se leen igual**.

<div class="examen" markdown="1">
📌 **Ha caído en examen** en **cinco preguntas**: Enero 2026-2 (¹⁵N-¹H HSQC de CERT con nanodiscos), Enero 2025-1.3 (¹H-¹⁵N HSQC de RSLex\* con Q7), Diciembre 2019-1 (¹⁵N-HSQC del ARID con DNA), PFTMK (¹H-¹³C HMQC de metilos de Ile) y PriB (¹⁵N-HSQC con el péptido DnaT). Resueltas en **EX-1 a EX-5**.

**Mira siempre el eje** antes de decir qué espectro es: si pone **¹⁵N**, es un **¹H-¹⁵N HSQC** de los N–H de amida.
</div>

# 6.Intercambio químico: cómo se mueven las señales al unir un ligando <span class="ex">· ha caído en examen</span>

## 6.1 Dos estados y la escala de tiempo de la RMN

**El planteamiento.** Una proteína se une a un ligando. Un residuo del sitio de unión tiene ahora **dos entornos posibles**: el de la proteína **libre** (**A**, en el que su señal sale a δ<sub>A</sub>) y el de la proteína **unida** (**B**, con su señal en δ<sub>B</sub>). Las moléculas de proteína no se quedan quietas en uno de los dos: el ligando se une y se suelta continuamente, así que cada residuo **salta** de A a B y de B a A. Lo rápido que salta se mide con la **constante de intercambio k** (k = k<sub>on</sub>[L] + k<sub>off</sub>, en s⁻¹).

**La pregunta es qué se ve en el espectro**, y la respuesta depende de comparar dos cosas:

- **k**: cuántas veces por segundo salta el residuo entre A y B.
- **Δν**: la diferencia de frecuencia (en Hz) entre las dos señales. Es, por así decirlo, el tiempo que necesita el aparato para «darse cuenta» de que son dos frecuencias distintas.

Una comparación cotidiana: una foto de alguien que se mueve. Si se mueve **muy despacio** comparado con la velocidad de la cámara, en la foto salen nítidas las dos posturas (dos fotos). Si se mueve **muy deprisa**, sale una sola figura, la postura media. Si se mueve **a una velocidad parecida** a la de la cámara, sale **borroso**.

| Régimen | Condición | Qué se ve |
|---|---|---|
| **Lento** | k ≪ Δν | **Dos señales**, una en A y otra en B; sus intensidades dicen cuánto hay de cada uno |
| **Coalescencia** | k = π·Δν/√2 ≈ **2,22·Δν** | **Una sola señal muy ancha**, a mitad de camino |
| **Intermedio** | k ≈ Δν | Señales **muy anchas**, que a menudo **desaparecen** |
| **Rápido** | k ≫ Δν | **Una señal** fina en la **media ponderada** de δ<sub>A</sub> y δ<sub>B</sub> |

En el régimen intermedio, la frecuencia del núcleo cambia al azar **mientras se está midiendo**: las brújulas se desfasan, igual que con un T₂ corto, y la señal se ensancha tanto que puede perderse en el ruido.

[[IMG img/emm07/c7_inter.jpg 92%]]
<p class="cap">Izquierda: forma de la señal de un núcleo que salta entre A (azul) y B (rojo), separados 200 Hz, al aumentar k de arriba abajo: dos señales (lento), ensanchamiento, coalescencia (morado), una señal ancha y una fina en la media (rápido). Derecha: los dos estados en 3D, con los mismos colores: la proteína libre (A, azul) y unida al ligando (B, rojo; ligando en verde).</p>

**Dos consecuencias importantes:**

- Δν depende del residuo (Δν en Hz = Δδ en ppm × frecuencia del aparato en MHz). Así, la **misma** unión puede estar en régimen rápido para un residuo cuya señal se mueve poco (Δδ pequeño) y en intermedio para otro cuya señal se mueve mucho (Δδ grande).
- Una unión **fuerte** (K<sub>D</sub> < µM) suele tener k<sub>off</sub> lento y estar en régimen **lento**. Una unión **débil** (K<sub>D</sub> de µM a mM) suele estar en régimen **rápido**.

## 6.2 Valoraciones en el HSQC

Una **valoración** es el experimento típico para estudiar una unión: se registra un HSQC de la proteína (marcada con ¹⁵N) sola, y luego otro después de cada adición de ligando. El ligando **no está marcado**, así que **no se ve**: solo se ven las señales de la proteína y cómo se mueven. Lo que hacen esas señales dice en qué régimen estamos:

[[IMG img/emm07/c7_valor.jpg 92%]]
<p class="cap">Lo que se ve en el HSQC al añadir ligando (de negro, 0 eq, a rojo, 4 eq). Rápido: la señal se desplaza poco a poco hasta la posición del complejo. Intermedio: se ensancha y desaparece a mitad de valoración, y reaparece al final. Lento: la señal libre pierde intensidad y la unida aparece en otro sitio.</p>

- **Rápido**: la señal **«camina»** en línea recta desde la posición libre hacia la unida. Como la posición es la media de libre y unida, cuánto ha caminado dice qué fracción está unida, y de ahí se puede ajustar la **K<sub>D</sub>**. Es lo que pasa, por ejemplo, con el **citocromo c** valorado con el **citocromo c₁** (Moreno-Beltrán et al., 2014).
- **Intermedio**: las señales se **ensanchan y desaparecen**. ¡Cuidado!: una señal que desaparece **también es un residuo afectado** por la unión.
- **Lento**: la señal libre se va **apagando** y la del complejo va **apareciendo** en otro sitio; no hay posiciones intermedias.

Además, si el complejo es **mucho más grande** que la proteína sola (por ejemplo, al unirse a un nanodisco, a una membrana o a un DNA largo), **todas** las señales del complejo se ensanchan porque gira más despacio (**τc aumenta**, apartado 3.2). Es otra razón por la que **desaparecen señales** (EX-1 y EX-3).

[[IMG img/emm07/s7_d37.jpg 64% fija]]
<p class="cap">Valoración del citocromo c (¹⁵N) con su pareja, el citocromo c₁. Las señales de Gln24, Gly9 y Gly85 se desplazan poco a poco al añadir c₁ (régimen rápido); las de Gly53, Phe44 o Ser62 no se mueven. Abajo a la izquierda, los residuos afectados pintados sobre la superficie: forman un <b>parche</b> en una cara (la que se une a c₁), mientras que la cara opuesta (azul) no cambia.</p>
<p class="cap src">Moreno-Beltrán B. et al. (2014) Biochim. Biophys. Acta 1837: 1717–1729.</p>

## 6.3 El CSP: dónde se une el ligando

Para resumir cuánto se ha movido cada señal en un solo número se calcula la **perturbación del desplazamiento químico (CSP)**. Como cada punto del HSQC se mueve en dos ejes a la vez, se combinan los dos movimientos (como la distancia en un plano, con Pitágoras). El ¹⁵N se multiplica por un factor α pequeño porque su escala en ppm es ~5–10 veces más amplia que la del ¹H:

<div class="fml">CSP = Δδ = √( Δδ<sub>H</sub>² + (α·Δδ<sub>N</sub>)² ),  con α ≈ 0,1–0,2</div>

Se representa como **barras por residuo**, con una línea de umbral (normalmente la **media**, o la **media + 1 desviación estándar**). Los residuos por encima del umbral se pintan sobre la estructura (figura de abajo).

**Cómo se interpreta** (lo que se pide en el examen):

1. Los residuos con **CSP grande** o cuyas **señales desaparecen** son los que han cambiado de entorno: el **sitio de unión** o zonas que han **cambiado de conformación**.
2. Si esos residuos, aunque estén lejos en la secuencia, forman un **parche continuo** en la superficie de la estructura, es una **unión específica** en ese sitio.
3. Si los cambios están **repartidos por toda la superficie**, son pequeños o afectan a casi todas las señales, la interacción es **inespecífica** (o hay un cambio global, o el complejo es muy grande).
4. ¡Ojo!: un CSP puede deberse a un efecto **alostérico** (un cambio de conformación lejos del sitio) y no a contacto directo con el ligando. Para distinguirlo se usan mutantes o los NOEs entre proteína y ligando.

[[IMG img/emm07/c7_csp.jpg 90% fija]]
<p class="cap">Arriba: CSP por residuo de la ubiquitina al unirse un ligando, con la media (naranja) y la media + 1σ (rojo). Abajo: los mismos residuos pintados sobre la superficie con los mismos colores. Los residuos de CSP grande (8, 42–44, 68–72) están lejos en la secuencia pero <b>juntos en la superficie</b>, alrededor del ligando (verde): es el <b>sitio de unión</b> (en la ubiquitina real es el parche hidrofóbico de la Ile44).</p>

# 7.Paramagnetismo: contacto, pseudocontacto y PRE <span class="nx">· no ha caído</span>

Un **electrón desapareado** (el de un metal como Cu²⁺ o Fe³⁺, el de un lantánido o el de una sonda química con un radical nitróxido) también es un imán, y **muchísimo más potente** que un núcleo: ~**660 veces** más que un ¹H. Si hay uno cerca de un núcleo, lo nota de tres maneras:

- **Contacto (de Fermi)**: el electrón desapareado se «reparte» a través de los enlaces hasta el núcleo. Solo afecta a los átomos **unidos** al metal, pero los desplaza muchísimo (decenas o cientos de ppm, fuera de las zonas normales del espectro).
- **Pseudocontacto**: el metal actúa **a través del espacio**, sin pasar por los enlaces. Pasa con metales cuyo campo no es igual en todas las direcciones (los lantánidos). El desplazamiento depende de la **distancia** al metal (como r⁻³) y del **ángulo**, así que da información de dónde está cada núcleo y sirve para calcular estructuras.
- **PRE** (*paramagnetic relaxation enhancement*, aumento paramagnético de la relajación): el electrón hace que los núcleos cercanos **relajen mucho más rápido** (T₂ corto), así que sus señales se **ensanchan hasta desaparecer**. El efecto baja muy deprisa con la distancia (como **r⁻⁶**), pero el electrón es tan potente que llega hasta **~25 Å**, mucho más lejos que el NOE (apartado 9). Las señales que desaparecen dicen qué residuos están cerca de la sonda.

[[IMG img/emm07/c7_pre.jpg 70%]]
<p class="cap">PRE en la plastocianina. Arriba: intensidad con Cu(II) paramagnético frente a Cu(I) diamagnético por residuo; las barras rojas (por debajo de 0,5) son los residuos cuyas señales desaparecen, los ligandos del cobre (His37, Cys84, His87, Met92) y los que tienen su N a menos de ~12 Å. Abajo, en 3D y con los mismos colores: el Cu (naranja) y los residuos borrados (rojo), todos a su alrededor.</p>

# 8.Acoplamientos: escalar (J), dipolar y RDCs <span class="nx">· solo leer</span>

Dos núcleos cercanos no son independientes: cada uno nota el pequeño imán del otro. Se pueden «comunicar» de dos maneras:

| | Acoplamiento **escalar (J)** | Acoplamiento **dipolar** |
|---|---|---|
| Por dónde | **A través de los enlaces** (por los electrones que los unen) | **A través del espacio** (como dos imanes cerca) |
| Alcance | 1–3 enlaces | Hasta ~5 Å (el NOE) |
| En disolución | Se ve: parte cada señal en varias (multipletes) | Se anula al girar la molécula, pero deja su efecto en la relajación: el **NOE** (apartado 9) |
| Da | Qué está **unido** a qué y **ángulos** | **Distancias** entre H |

## 8.1 La constante J y la ecuación de Karplus

El acoplamiento entre dos H separados por **tres enlaces** (se escribe ³J, en Hz) depende del **ángulo de giro** entre ellos: cuando están alineados se «oyen» bien y J es grande; cuando están en ángulo recto, J es casi cero. Esa relación es la **ecuación de Karplus**. Para el H del N (H<sup>N</sup>) y el Hα de un mismo residuo, ese ángulo es el **φ** del diagrama de Ramachandran (Tema 1), así que J dice en qué estructura secundaria está el residuo:

- **³J<sub>HN-Hα</sub> < 6 Hz** → φ ≈ −60°: **hélice α**.
- **³J<sub>HN-Hα</sub> > 8 Hz** → φ ≈ −120°: **lámina β**.

[[IMG img/emm07/c7_karplus.jpg 96%]]
<p class="cap">Izquierda: curva de Karplus para ³J<sub>HN-Hα</sub> frente a φ, con los φ reales de los residuos de la hélice (rojo) y de las hebras (cian) de la ubiquitina. Derecha: los mismos residuos en la estructura, con los mismos colores.</p>

## 8.2 Acoplamientos dipolares residuales (RDCs)

En disolución, la molécula gira en todas direcciones y el acoplamiento dipolar se anula al promediar. Si se consigue que la proteína se **oriente un poco** (disolviéndola en un medio con cierto orden, como bicelas, fagos o geles estirados), ya no se anula del todo y queda un **resto** de unos Hz: el **RDC**. Su valor depende del **ángulo del enlace N–H respecto al campo**, así que dice cómo está **orientado** cada enlace respecto a un eje común para toda la molécula. Es información de **largo alcance** (cómo se colocan zonas lejanas entre sí), que complementa a los NOEs, que solo ven lo cercano.

# 9.El NOE: distancias entre hidrógenos <span class="ex">· ha caído en examen</span>

## 9.1 El NOE y el NOESY <span class="bx">· base para el examen</span>

Dos ¹H que están **muy cerca en el espacio** (aunque no haya enlaces entre ellos) se influyen como dos imanes. Si se perturba uno de ellos con un pulso, la señal del otro **cambia de intensidad**: parte de la magnetización pasa de uno al otro. Es el **efecto nuclear Overhauser (NOE)**. Se mide como el cambio relativo de intensidad:

<div class="fml">η = (I − I₀) / I₀  ∝  r⁻⁶</div>

donde I₀ es la intensidad normal, I la intensidad tras perturbar al vecino y r la distancia entre los dos H. **Lo importante es el r⁻⁶**: el NOE baja **muy rápido** con la distancia (al doble de distancia, 2⁶ = 64 veces menos). Por eso solo se ve entre H a **menos de ~5 Å**, y la intensidad da una **regla** de distancias: NOE fuerte (< 2,5–3 Å), medio (< 3,5 Å), débil (< 5 Å).

El espectro **NOESY** es un 2D con el ¹H en los dos ejes. En la diagonal salen las señales normales; cada pico **fuera de la diagonal** dice que **esos dos H están a menos de 5 Å**, estén donde estén en la secuencia. Los más valiosos son los NOEs entre residuos **lejanos en la secuencia** (el 5 con el 70, por ejemplo): si se tocan, la cadena tiene que estar plegada de forma que los acerque. Con cientos de estas distancias se reconstruye el **plegamiento** (apartado 10).

[[IMG img/emm07/c7_noe.jpg 100%]]
<p class="cap">Izquierda: intensidad del NOE frente a la distancia; al doble de distancia, 64 veces menos. Derecha, en 3D con el mismo verde: los H que están a menos de 5 Å del metilo δ de la Ile44 de la ubiquitina (líneas discontinuas; más oscuras cuanto más cerca). Cada línea sería un pico del NOESY.</p>

## 9.2 Los NOEs de la estructura secundaria <span class="nx">· no ha caído</span>

Cada estructura secundaria coloca los H de residuos cercanos a distancias características, y por eso deja un **patrón** de NOEs:

- **Hélice α** (la cadena enrollada): los H<sup>N</sup> de residuos **seguidos** quedan cerca (**d<sub>NN</sub>(i,i+1) ≈ 2,8 Å**), y también aparecen NOEs entre el residuo i y el **i+3** y el **i+4**, que en la hélice quedan una vuelta por encima.
- **Hebra β** (la cadena estirada): el Hα de un residuo queda muy cerca del H<sup>N</sup> del siguiente (**d<sub>αN</sub>(i,i+1) ≈ 2,2 Å**), y hay NOEs entre **hebras vecinas** de la lámina.

[[IMG img/emm07/c7_ssnoe.jpg 78%]]
<p class="cap">Arriba: tres distancias medidas en la hélice (rojo) y en las hebras (cian) de la ubiquitina. En la hélice, d<sub>NN</sub>(i,i+1) y d<sub>αN</sub>(i,i+3) están por debajo de 5 Å (dan NOE); en la hebra, d<sub>αN</sub>(i,i+1) es muy corta y d<sub>αN</sub>(i,i+3) está a 8,7 Å (no da NOE). Abajo, en 3D: los H<sup>N</sup>–H<sup>N</sup> seguidos de la hélice (verde) y los Hα–H<sup>N</sup> seguidos de una horquilla β (morado).</p>

## 9.3 El NOE heteronuclear: qué partes se mueven

<div class="examen" markdown="1">
📌 **Ha caído en examen**: Diciembre 2019-1 (el ARID: «ausencia de NOEs heteronucleares para las amidas de los extremos») y Diciembre 2019-3.3 (qué datos validan una dinámica: relajación T₁/T₂ + NOE heteronuclear). Resuelto en **EX-3**; el 3.3 va en el Tema 8.
</div>

**No confundir con el NOE entre dos ¹H.** El **NOE heteronuclear {¹H}-¹⁵N** se mide entre el ¹H y el ¹⁵N de **un mismo enlace N–H**. Como la distancia N–H es siempre la misma, **no da distancias**: lo que cambia de un residuo a otro es **cuánto se mueve** ese enlace. Mide la **flexibilidad** de cada N–H en movimientos muy rápidos (de **picosegundos a nanosegundos**):

- **≈ 0,8**: el N–H está **rígido**, sujeto por la estructura plegada.
- **< 0,6, o negativo**: el N–H **se mueve mucho**. Pasa en los extremos de la cadena, en lazos y en regiones **desordenadas**.

Se suele medir junto con **R₁ (= 1/T₁)** y **R₂ (= 1/T₂)**. Con los tres se calcula el **parámetro de orden S²**, que va de **0** (el enlace se mueve libremente en todas direcciones) a **1** (totalmente rígido), y el término **R<sub>ex</sub>**, un R₂ más alto de lo normal que indica que esa zona **cambia de conformación** en tiempos más lentos (µs–ms).

[[IMG img/emm07/c7_conjunto.jpg 62% fija]]
<p class="cap">Arriba: dispersión (RMSD) de los 10 modelos RMN de la ubiquitina por residuo (real) y NOE heteronuclear esperado (simulado). Los dos coinciden: el núcleo (azul) es rígido y está bien definido, y la cola C-terminal 71–76 (rojo) es flexible, con NOE heteronuclear bajo o negativo y cada modelo en una posición distinta. Abajo, en 3D y con los mismos colores: los 10 modelos superpuestos.</p>

# 10.Determinar una estructura por RMN <span class="nx">· no ha caído</span>

## 10.1 Asignación

Un HSQC con 100 puntos no sirve de mucho si no se sabe **qué residuo es cada punto**. Averiguarlo es la **asignación**, y es el primer paso de cualquier estudio.

En proteínas pequeñas sin marcar se usan dos espectros de ¹H. El **TOCSY** conecta todos los H de un **mismo residuo** (por acoplamiento J), y el dibujo que forman dice el **tipo** de aminoácido. El **NOESY** conecta cada residuo con el **siguiente** (por el NOE d<sub>αN</sub>(i,i+1), apartado 9.2).

En proteínas marcadas con **¹³C y ¹⁵N** se usan experimentos 3D de **triple resonancia** (¹H, ¹⁵N y ¹³C), como el **HNCA**, el **HNCACB** o el **CBCA(CO)NH**. Cada punto del HSQC se conecta con los Cα y Cβ de **su residuo y del anterior**. Los δ de Cα y Cβ dicen qué aminoácido es (por ejemplo, la Gly no tiene Cβ y la Ala tiene un Cβ a ~19 ppm), y como cada residuo «apunta» al anterior se puede ir **caminando** por la cadena, como en un dominó. Es la **asignación secuencial**.

## 10.2 De las restricciones al conjunto de modelos

La RMN no da una «foto» de la proteína, sino una **lista de condiciones** que la estructura tiene que cumplir (**restricciones**). Con ellas se calcula la estructura:

1. Se reúnen las restricciones: **distancias** de los NOEs (cientos o miles: «el H tal está a menos de 5 Å del H cual»), **ángulos** φ y ψ (de las J y de los δ de Cα, Cβ, C' y Hα), **puentes de H** y **RDCs**.
2. Un programa (CYANA/DYANA, XPLOR-NIH, ARIA) parte de cadenas al azar y las va moviendo por **dinámica molecular simulada** (*simulated annealing*: se «calienta» la cadena en el ordenador para que se mueva mucho y se enfría poco a poco) hasta encontrar formas que **cumplan todas las restricciones** sin que choquen átomos.
3. Se calculan cientos de estructuras y se quedan las **~20 de menor energía** (las que menos incumplen). Ese grupo es el **conjunto** (*ensemble*), y es lo que se deposita en el PDB.

**El RMSD del conjunto** mide cuánto se parecen entre sí esos ~20 modelos (la distancia media entre átomos equivalentes). Es la **precisión** de la estructura (no su exactitud). Un RMSD **< 0,5–1 Å** en la cadena principal indica una zona **bien definida**. Una zona con RMSD alto (los modelos apuntan cada uno a un sitio) puede ser de dos tipos: **flexible de verdad** (si el NOE heteronuclear es bajo) o simplemente **mal definida** porque había pocos NOEs ahí. Para distinguirlo hay que mirar la relajación.

| RMN frente a rayos X | RMN | Rayos X |
|---|---|---|
| Muestra | Disolución | Cristal |
| Tamaño | < ~30–50 kDa (más con trucos) | Sin límite claro |
| Resultado | **Conjunto** de modelos | Un modelo (+ factores B) |
| Precisión | **RMSD** del conjunto | **Resolución** (Å) |
| Dinámica | **Directa** (relajación, intercambio) | Solo factores B |
| H | Se ven | Casi nunca |

# 11.Proteínas desordenadas y de membrana <span class="nx">· solo leer</span>

Las **proteínas intrínsecamente desordenadas (IDPs)** no tienen una estructura fija: son cadenas que cambian de forma continuamente. La RMN es de las pocas técnicas que dan información **residuo a residuo** sobre ellas. Su HSQC tiene las señales **amontonadas** en 7,8–8,5 ppm (como cualquier desplegada), pero **finas**, porque se mueven tanto que se comportan como moléculas pequeñas. Con los δ de Cα y Cβ se ve si algún tramo tiene **tendencia** a formar hélice, y con el **PRE** de una sonda paramagnética se ven **contactos pasajeros** entre zonas lejanas. Las **proteínas de membrana** se estudian metidas en **micelas, bicelas o nanodiscos** (pequeños trozos de membrana solubles, como en EX-1), con RMN en disolución o en estado sólido.

# 12.Resumen: cómo leer una figura de RMN en el examen <span class="bx">· base para el examen</span>

1. **Mira los ejes**: ¿qué núcleos? ¹H-¹⁵N = amidas de la cadena principal (un punto por residuo salvo Pro); ¹H-¹³C = grupos C–H (metilos, si el rango de ¹H es 0–2 ppm).
2. **Di qué es**: un espectro bidimensional heteronuclear (**HSQC** o **HMQC**), que correlaciona cada ¹H con el heteronúcleo **unido por un enlace**, a través del **acoplamiento escalar**. Los parámetros son los **desplazamientos químicos**, que dependen del **entorno electrónico** de cada núcleo (apantallamiento).
3. **¿Plegada?** Señales **dispersas** = plegada; **amontonadas en 7,8–8,5** = desordenada.
4. **¿Qué pasa al añadir algo?** Señales que **se desplazan poco a poco** (rápido), que **desaparecen** (intermedio, o complejo muy grande que aumenta τc) o que se **apagan y aparecen en otro sitio** (lento).
5. **¿Dónde?** Barras de **CSP** con umbral → residuos afectados → pintados en la estructura: **parche continuo = sitio específico**; repartidos por todas partes = inespecífico o cambio global.
6. **¿Flexibilidad?** NOE heteronuclear, R₁, R₂, S², o RMSD alto en el conjunto.
7. **Propón una comprobación**: mutantes del sitio, **ITC** (K<sub>D</sub>, n, ΔH; Tema 10), SPR, fluorescencia, NOE heteronuclear o relajación (dinámica), o la estructura del complejo.

# 13.Ejercicios de examen resueltos

Solo los **apartados de RMN** de cada pregunta; los de otras técnicas están en su tema (ITC y fluorescencia en el 10 y el 3, dinámica molecular en el 8, SAXS en el 4).

##### EX-1 · Enero 2026

<div class="enun" markdown="1">
**2.** El equipo de C. Kojima (Osaka, JP) ha estudiado cómo distinguir interacciones específicas e inespecíficas de la proteína de transporte de ceramida (CERT), utilizando para ello su dominio de homología de Plekstrina (PH) y nanodiscos de dimiristoil-fosfatidil-colina (DMPC) conteniendo o no dimiristoil-fosfatidil-inositol-4-P (DMPI4P). Tras hacer espectros ¹⁵N-¹H HSQC de las proteínas en ausencia y en presencia de nanodiscos con DMPC y DMPIP4P (A y B) o sólo con DMPC (C y D) obtienen los siguientes resultados. Las barras magenta corresponden a señales que desaparecen en el HSQC al añadir los nanodiscos. En las superficies, el color magenta indica señales que desaparecen, en naranja y rojo, datos de los paneles A y C que son significativos.

**2.1** Explique brevemente qué parámetros están observando, y a qué fenómenos físicos o químicos se deben. **(0,75 puntos)**

**2.2** Comente los resultados de la gráfica, y explique si la interacción de la proteína con los distintos nanodiscos es similar o no. En caso negativo, explicar los datos en base a los dos modos de interacción. **(0,75 puntos)**
</div>

[[IMG img/emm07/ex7_cert.jpg 68%]]
<p class="cap src">Figura del examen (Enero 2026, p. 4).</p>

**Cómo se razona:**

1. **Ejes**: ¹⁵N-¹H HSQC → un punto por N–H de amida. Las barras son el **CSP** de cada residuo; las magenta, señales que **desaparecen**.
2. **Dos parámetros**: el **desplazamiento** (CSP) y la **intensidad** (señales que se pierden).
3. **Con PI4P (A, B)**: pocos residuos con CSP significativo, **agrupados** en una zona de la superficie → **sitio específico**.
4. **Solo DMPC (C, D)**: muchas señales **desaparecen**, repartidas por toda la superficie, y los CSP son pequeños → **unión inespecífica**, más débil, a la bicapa.

> **Respuesta de 10 (2.1).** El ¹⁵N-¹H HSQC da un punto por cada enlace **N–H de amida** de la cadena principal (un residuo cada uno, salvo las prolinas), a través del **acoplamiento escalar** de un enlace entre ¹H y ¹⁵N. Se observan dos parámetros: (1) el **desplazamiento químico** de cada señal, que depende del **entorno electrónico** del núcleo (apantallamiento por la nube electrónica); al unirse el nanodisco cambia el entorno de los residuos de la zona de contacto (o de las zonas que cambian de conformación) y su señal se **desplaza**: se resume en el **CSP** = √(Δδ<sub>H</sub>² + (α·Δδ<sub>N</sub>)²) por residuo. (2) La **intensidad**: algunas señales **desaparecen** (barras magenta) por dos fenómenos: el **intercambio químico intermedio** entre la forma libre y la unida (cuando la velocidad de intercambio es del orden de la diferencia de frecuencias, la señal se ensancha hasta no verse), y el **aumento del tamaño** del complejo: un nanodisco tiene ~150–200 kDa, así que el dominio unido **gira mucho más despacio** (τc mayor), su **T₂ se acorta** y sus señales se ensanchan.

> **Respuesta de 10 (2.2).** **No es similar.** Con nanodiscos que contienen **PI4P** (A y B), los residuos con CSP significativo o con señales que desaparecen son **pocos** y están **agrupados** en una región concreta de la superficie del dominio PH (en el bolsillo de unión de fosfoinosítidos: W33, N35, H38, W40, D82, lectura aproximada de la figura): es una **interacción específica** del dominio PH con la cabeza del **PI4P**, en un sitio definido. Con nanodiscos de **solo DMPC** (C y D) los CSP son **pequeños** pero **desaparecen muchas señales repartidas por toda la superficie**: la proteína se asocia a la bicapa de forma **inespecífica** (electrostática e hidrofóbica, con muchas orientaciones posibles), en un intercambio intermedio entre formas libre y unida y con el aumento de tamaño que supone pegarse al nanodisco. Los dos modos son, por tanto: (1) una **interacción inespecífica** con la superficie lipídica, que **acerca** la proteína a la membrana, y (2) una **interacción específica** con el **PI4P**, que da la **selectividad** y la orientación del dominio.


##### EX-2 · Enero 2025

<div class="enun" markdown="1">
En la figura a la derecha se muestran **valoraciones de RSLex\*** —a dos concentraciones diferentes— con **Q7** y medidas mediante RMN. Tras el último punto (rojo) se añade ácido N-ciclohexil-3-aminopropanosulfónico (**CAPS**, espectro gris claro), que es una molécula que se une a Q7 con valores de K<sub>D</sub> menores de 1 mM.

**1.3** Explique brevemente qué tipo de espectro se ha usado, y qué son las señales que en él se observan. **(0,5 puntos)**

**1.4** Explique de forma razonada, pero breve, el comportamiento de las cuatro señales. ¿Por qué se etiquetan sólo dos de ellas? **(0,75 puntos)**
</div>

[[IMG img/emm07/ex7_rsl.jpg 88%]]
<p class="cap">Figura del examen (Enero 2025): detalle del HSQC de RSLex\* a 0,1 y 0,3 mM con 0, 1, 2, 4 y 8 equivalentes de Q7 (negro → rojo) y tras añadir CAPS (gris claro). El eje vertical es δ ¹⁵N (119–120 ppm). La pregunta completa, con el SAXS (1.1–1.2), está en el Tema 4.</p>

> **Respuesta de 10 (1.3).** Es un espectro bidimensional **¹H-¹⁵N HSQC** de la proteína marcada con ¹⁵N: el eje horizontal es el desplazamiento químico del ¹H y el vertical el del ¹⁵N. Cada señal corresponde a un **enlace N–H de amida** de la cadena principal (un residuo cada una; las prolinas no dan señal), detectado gracias al **acoplamiento escalar** ¹H–¹⁵N a través de un enlace. Las dos etiquetadas, **K34\*** y **K79\***, son las amidas de las dos **lisinas dimetiladas**, que son los **sitios de unión del Q7**.

> **Respuesta de 10 (1.4).** Al añadir Q7, las señales de **K34\* y K79\*** se **desplazan de forma gradual** con cada equivalente (flechas), siempre en la misma dirección: es **intercambio rápido** en la escala de la RMN, propio de una unión **débil** (K<sub>D</sub> en el rango µM–mM): el desplazamiento observado es la media ponderada entre la forma libre y la unida. Se mueven porque el Q7 se une a esas lisinas dimetiladas y cambia su entorno. Las **otras dos señales** apenas se mueven: son de residuos **lejos de los sitios** de unión y sirven de control de que la proteína no cambia globalmente. A **0,3 mM** los desplazamientos son mayores y las señales del final de la valoración son más **débiles y anchas**, lo que encaja con que el Q7 **une trímeros entre sí** (complejos más grandes, τc mayor; es lo que muestra el SAXS del apartado 1.2). Al añadir **CAPS**, que se une al Q7 con más afinidad, el CAPS **secuestra el Q7** y las señales **vuelven hacia la posición de la proteína libre**: la unión es **reversible** y se debe al Q7. Solo se etiquetan dos porque son las únicas que **cambian**: los **sitios de unión** (K34\*, la lisina dimetilada original, y K79\*, la nueva lisina de la mutación N79K); las otras dos no aportan información sobre la unión.


##### EX-3 · Diciembre 2019

<div class="enun" markdown="1">
**1.** Un equipo de investigación trabaja con el dominio ARID de una oncoproteína, que supuestamente une ácidos nucleicos. Tras expresar el gen en *E. coli* y producir la proteína en medio enriquecido en ¹⁵N, registraron los espectros ¹⁵N-HSQC que se muestran en el panel A, en presencia (azul) y ausencia de DNA (negro).

Otros investigadores habían observado la ausencia de NOEs heteronucleares para las amidas de los extremos N- y C-terminal del dominio ARID libre. Por ello prueban otra construcción, en la que se han eliminado residuos de dichos extremos. Se comparan en el panel B los espectros ¹⁵N-HSQC de las dos construcciones en ausencia de DNA.

Compare e interprete los resultados de los dos paneles y proponga algún tipo de experimento adicional para confirmar su explicación.

Deciden entonces hacer valoraciones de la proteína con DNA para determinar la afinidad del complejo ARID:DNA midiendo cambios en desplazamientos químicos. Los resultados no coinciden con los previos de otros autores, obtenidos mediante EMSA. Sugiera un experimento alternativo e indique el tipo de información que podría obtener del mismo. **(Puntuación máxima: 4,0 puntos)**
</div>

[[IMG img/emm07/ex7_arid.jpg 94%]]
<p class="cap src">Figura del examen (Diciembre 2019, p. 1).</p>

**Cómo se razona:**

1. **Panel A**: muchas señales **dispersas** (el dominio está plegado) y un **montón de señales en 7,8–8,5 ppm** de ¹H: residuos **desordenados**. Con DNA, unas señales se **desplazan** y otras **desaparecen**.
2. **El dato del enunciado**: sin NOE heteronuclear en los extremos → los **extremos son flexibles**.
3. **Panel B**: la construcción corta (1000–1119) **pierde justo las señales amontonadas del centro** y conserva las dispersas → las señales del montón eran de los extremos desordenados, y el dominio plegado no cambia.
4. **El problema de la valoración**: si la afinidad es alta, la RMN está en régimen lento o intermedio y no se puede ajustar bien la K<sub>D</sub> con los desplazamientos; y el EMSA no es un equilibrio en disolución.

> **Respuesta de 10 (paneles A y B).** El ¹⁵N-HSQC da un punto por cada N–H de amida. En el panel A, el ARID libre (negro) tiene muchas señales **dispersas** (de ~6,5 a ~10 ppm de ¹H), propias de un dominio **plegado**, más un grupo de señales **intensas y amontonadas entre 7,8 y 8,5 ppm** de ¹H, propias de residuos **desordenados**, expuestos al disolvente. Al añadir DNA (azul), varias señales del dominio plegado **se desplazan** (cambia su entorno químico por la unión) y otras **se ensanchan hasta desaparecer**, por **intercambio intermedio** entre las formas libre y unida y porque el complejo con el DNA es **más grande** (τc mayor, T₂ más corto); las señales del montón central apenas cambian. La ausencia de **NOE heteronuclear** en los extremos indica que esas amidas se mueven libremente en la escala de ps–ns: son **extremos flexibles**. El panel B lo confirma: la construcción **1000–1119**, sin los extremos, **conserva** las señales dispersas en las mismas posiciones (el dominio **sigue plegado igual**) y **pierde** las señales amontonadas del centro, que eran, por tanto, de los **extremos desordenados**, que no participan en la estructura ni (a juzgar por el panel A) en la unión al DNA.

> **Respuesta de 10 (experimento para confirmarlo).** Medir el **NOE heteronuclear {¹H}-¹⁵N** y la **relajación R₁ y R₂** de la construcción larga, residuo a residuo: los extremos deben dar NOE heteronuclear bajo o negativo y R₂ bajo, y el núcleo del dominio, NOE ≈ 0,8. Como alternativas: **asignar** el espectro (experimentos triple resonancia con ¹³C/¹⁵N) para comprobar que las señales del montón son de los extremos; los desplazamientos de Cα/Cβ dirían que no tienen estructura secundaria; o **CD** de las dos construcciones (la misma estructura secundaria por residuo plegado).

> **Respuesta de 10 (alternativa al EMSA).** La **calorimetría isotérmica de titulación (ITC)** (Tema 10): se valora el DNA sobre la proteína midiendo el **calor** de cada inyección, y en un solo experimento, en **disolución** y en el **equilibrio**, da la **K<sub>D</sub>**, la **estequiometría (n)** y la **entalpía (ΔH)**, y de ahí ΔG y ΔS. Otras opciones son la **anisotropía de fluorescencia** con un DNA marcado con un fluoróforo o la **SPR** (que además da k<sub>on</sub> y k<sub>off</sub>). El EMSA no es un método de equilibrio (el complejo se puede disociar durante la electroforesis) y la valoración por RMN solo da una K<sub>D</sub> fiable en **régimen rápido** (uniones débiles), así que no es raro que no coincidan.


##### EX-4 · Convocatoria anterior

<div class="enun" markdown="1">
La timidilato quinasa de *Plasmodium falciparum* (PfTMK) es un **homodímero**. Por ITC se ha visto que el dTMP se une a los dos centros activos del dímero y el dGMP solo a uno. Se registran entonces experimentos ¹H-¹³C HMQC de la PfTMK, con los metilos de las Ile marcados, en presencia de dTMP y de dGMP, de los que se muestra un detalle. **Explique razonadamente los resultados, discutiendo brevemente en relación a los modos de unión de los dos ligandos.**
</div>

[[IMG img/emm07/ex7_pftmk.jpg 66%]]
<p class="cap">Detalle del ¹H-¹³C HMQC de los metilos δ de Ile de la PfTMK con dTMP (negro) y con dGMP (rojo).</p>

> **Respuesta de 10.** El ¹H-¹³C HMQC correlaciona cada ¹H con el ¹³C al que está unido; aquí la proteína tiene marcados los **metilos de las isoleucinas**, que dan señales intensas y finas aunque la proteína sea un dímero de ~25 kDa, y cuyo desplazamiento químico depende de su **entorno**. Con **dTMP** (negro), cada Ile da **una** señal (I11, I198): las dos subunidades del dímero están en el **mismo estado** (los dos centros ocupados, simétrico). Con **dGMP** (rojo) la señal de **I198** está en **otra posición** (0,81 frente a 0,76 ppm de ¹H) y parte de la señal coincide con la del dTMP, y algo parecido pasa con **I11**: cada metilo da **dos señales**, una por subunidad. Es lo esperable si el dímero es **asimétrico**: una subunidad con dGMP y la otra **vacía o en otra conformación** (unión a «medio sitio», como decía la ITC con n ≈ 0,5). Como las Ile **cambian de entorno de forma distinta** con cada ligando, los dos nucleótidos tienen **modos de unión diferentes**: el dTMP ocupa los dos centros de forma equivalente, y el dGMP solo uno, induciendo un cambio que se transmite a la otra subunidad (**cooperatividad negativa**).

La lectura de los picos dobles es aproximada (la figura es pequeña).


##### EX-5 · Convocatoria anterior

<div class="enun" markdown="1">
**2.** En *E. coli* la replicación tras la reparación del daño al DNA se reinicia a través de la ruta dependiente de PriA. En dicha ruta, la acción de PriA, PriB y DnaT sobre el ssDNA conduce a la formación de un complejo DNA-proteína que recluta al complejo de replicación DnaB-DnaC. El Dr. Ueda, en Singapur, decide estudiar la interacción entre PriB y DnaT. DnaT es una proteína ácida de 19,5 kDa y consta de dos dominios unidos por un espaciador. El dominio C-terminal une al ssDNA y entonces forma un multímero. PriB es una proteína básica dimérica de 11,4 kDa que estabiliza el complejo PriA-ssDNA. Para estudiar la interacción diseñan el péptido DnaT (63-87) y valoran con el mismo una muestra de PriB etiquetada con N¹⁵, obteniendo los resultados de la figura.

**i.** Explicar brevemente el experimento y sus fundamentos.

**ii.** ¿Qué se deduce de los resultados en la gráfica?
</div>

[[IMG img/emm07/ex7_prib.jpg 90%]]
<p class="cap">Detalle del ¹⁵N-HSQC de PriB sin (negro) y con (rojo) el péptido DnaT(63–87), y CSP por residuo de PriB.</p>

> **Respuesta de 10 (i).** Es una **valoración seguida por RMN**: se registra un **¹H-¹⁵N HSQC** de PriB marcada con ¹⁵N sin péptido y tras añadir el péptido DnaT(63–87), que **no está marcado** y por tanto no se ve. El HSQC da un punto por cada N–H de amida de PriB (salvo prolinas), detectado por el **acoplamiento escalar** ¹H–¹⁵N; la posición (desplazamiento químico) depende del **entorno electrónico** de cada amida. Si el péptido se une, los residuos de la **zona de contacto** (y los que cambien de conformación) cambian de entorno y su señal **se mueve**. Cuánto se mueve cada uno se resume en el **CSP**, √(Δδ<sub>H</sub>² + (α·Δδ<sub>N</sub>)²), representado por residuo (derecha).

> **Respuesta de 10 (ii).** Muchas señales se quedan donde estaban (G1, T5, I13…) y otras se **desplazan** (T3, G6, K10, T11, I14…): el péptido **se une** a PriB. Las señales se ven en una posición nueva, sin duplicarse, lo que apunta a **intercambio rápido** (unión débil, típica de un péptido; con dos puntos de la valoración no se puede asegurar). En el CSP, la mayoría de los residuos tienen valores pequeños (< 0,05 ppm), pero hay picos claros alrededor de los residuos **~41–45** y **~61–65** (el máximo, ~0,32 ppm, hacia el 65) y algo hacia el **~110**: son las regiones de PriB que **forman el sitio de unión** del péptido (o cambian al unirlo). Al ser regiones lejanas en la secuencia, probablemente están **juntas en la estructura** del dímero; habría que pintarlas sobre la estructura para comprobar que forman un **parche**. Como PriB es **básica** y el péptido de DnaT es **ácido**, es esperable un componente **electrostático** en la unión.


##### EX-6 · 1.ª convocatoria 2024

<div class="enun" markdown="1">
**4.** Explique los procesos de **relajación T₁ y T₂** en RMN y cómo dependen del tamaño de la molécula. **(0,5 puntos)**
</div>

> **Respuesta de 10.** Tras el pulso de radiofrecuencia, la magnetización neta M, que el pulso ha sacado de su posición de equilibrio a lo largo de B₀, vuelve al equilibrio por dos procesos. La **relajación longitudinal o espín-red (T₁)** es la recuperación de la componente **M<sub>z</sub>**: los espines vuelven a poblar los niveles α y β según Boltzmann y ceden la energía absorbida al entorno («red») en forma de calor; M<sub>z</sub>(t) = M₀(1 − e<sup>−t/T₁</sup>). T₁ marca cuánto hay que esperar entre pulsos. La **relajación transversal o espín-espín (T₂)** es la desaparición de la componente **M<sub>xy</sub>**, porque los espines, que el pulso había puesto en fase, se **desfasan** al notar campos locales ligeramente distintos; no hay intercambio de energía con el entorno; M<sub>xy</sub>(t) = M₀ e<sup>−t/T₂</sup>, y siempre T₂ ≤ T₁. Las dos se deben a **campos magnéticos fluctuantes** creados por los núcleos vecinos (interacción dipolar, anisotropía del desplazamiento químico) al **moverse la molécula**, y dependen de su **tiempo de correlación τc**. En macromoléculas, al aumentar el tamaño, τc crece, **T₁ se alarga y T₂ se acorta**. Como la anchura de la señal es Δν½ = 1/(πT₂), las proteínas grandes dan **señales anchas** y solapadas, que es el principal límite de tamaño de la RMN. Medidas residuo a residuo (R₁ = 1/T₁, R₂ = 1/T₂, con el NOE heteronuclear), dan la **dinámica** de la cadena (parámetro de orden S²) y, si R₂ está aumentado, la existencia de **intercambio conformacional** en µs–ms.


##### EX-7 · 1.ª convocatoria 2024

<div class="enun" markdown="1">
**5.** Explique qué es el **intercambio químico** en RMN y cómo afecta a las señales del espectro según su velocidad. **(0,5 puntos)**
</div>

> **Respuesta de 10.** Cuando un núcleo **alterna** entre dos entornos A y B (por ejemplo, proteína libre y unida a un ligando, o dos conformaciones) con una constante de intercambio **k**, el espectro depende de cómo es k frente a la diferencia de frecuencias **Δν** entre los dos estados: si **k ≪ Δν** (intercambio **lento**) se ven **dos señales**, una por estado, con intensidades proporcionales a las poblaciones; si **k ≫ Δν** (**rápido**) se ve **una sola señal**, fina, en la **media ponderada** de las dos posiciones, que en una valoración se **desplaza gradualmente** y permite calcular la K<sub>D</sub>; y si **k ≈ Δν** (**intermedio**), las señales se **ensanchan** y pueden **desaparecer**, con una **coalescencia** en k ≈ 2,22·Δν. Así la RMN distingue uniones débiles (rápido) de fuertes (lento) y localiza en el HSQC los residuos afectados, tanto los que se desplazan como los que desaparecen.

# 14.Ejercicios propuestos: papers reales, formato de examen

Cada ejercicio copia la **forma** de las preguntas de examen, con un paper distinto y sus figuras originales (licencia CC BY). Algunos apartados piden **encontrar errores en el paper**.

##### P1 · Sis1 y el péptido EEVD de la Hsp70

<div class="enun" markdown="1">
El co-chaperón **Sis1** de levadura (una proteína J) se une al extremo C-terminal **EEVD** de la chaperona **Hsp70** (Ssa1). Para ver dónde, se valora el **dominio J de Sis1 (residuos 1–81)**, marcado con ¹⁵N (1 mM), con concentraciones crecientes de un péptido que contiene el motivo EEVD.

**1.1** Indique qué tipo de experimento es la figura 1 y qué son las señales. Explique qué ocurre con K32, G40 y G75 durante la valoración y qué régimen de intercambio indica. **(1 punto)**

**1.2** En la figura 2, interprete el CSP (C) y la relación de intensidades (E). ¿Dónde se une el péptido? ¿Por qué los residuos de E y de C no son exactamente los mismos? **(1 punto)**

**1.3** Los autores dicen que la unión es **débil**. ¿Qué datos de las figuras lo apoyan? Proponga una técnica para medir la K<sub>D</sub> y explique qué más daría. **(0,75 puntos)**

**1.4** Encuentre una **incoherencia** entre el apartado 1.1 y la relación de intensidades del panel E, sabiendo que en un régimen rápido puro la intensidad no debería caer. **(0,25 puntos)**
</div>

[[IMG img/emm07/p7_sis_f2.jpg 92%]]
<p class="cap src">Figura 1. Original: Lopes et al. (2025) Molecules 30: 11, fig. 2 (CC BY). Rojo: libre; azul, marrón, magenta: + 1, 2 y 4 mM de péptido.</p>

[[IMG img/emm07/p7_sis_f4.jpg 80%]]
<p class="cap src">Figura 2. Original: Lopes et al. (2025) Molecules 30: 11, fig. 4 (CC BY). A: HSQC libre (azul) y con 4 equivalentes de péptido (cian). B: estructuras libre y unida. C: CSP (umbral, línea azul). D, F: residuos de C y E pintados en la estructura. E: intensidad unida/libre.</p>

*Paper:* Lopes J. L. S. et al. (2025) «NMR Studies on the Structure of Yeast Sis1 and the Dynamics of Its Interaction with Ssa1-EEVD». *Molecules* 30(1): 11. DOI 10.3390/molecules30010011.

##### P2 · CaBP2: tres regímenes de intercambio en la misma proteína

<div class="enun" markdown="1">
La **CaBP2** es una proteína de unión a Ca²⁺ de la familia de la calmodulina, con cuatro motivos **EF-hand** (EF1–EF4; el EF2 no une Ca²⁺) en dos lóbulos. Para ver en qué orden se llenan los sitios, valoran la proteína marcada con ¹⁵N (CaBP2LΔNH) con Ca²⁺, de 1:0 a 1:20, y siguen el ¹⁵N-¹H HSQC.

**2.1** Explique qué representa el panel A (izquierda) y qué significan las barras amarillas (*missing residues*, residuos que desaparecen a concentraciones bajas de Ca²⁺). **(0,75 puntos)**

**2.2** En el panel B los autores clasifican las glicinas en intercambio **lento, intermedio y rápido**. Explique qué se ve en el espectro en cada caso, usando G96, G175 y G104 del panel C. ¿Qué lóbulo une el Ca²⁺ con más afinidad? **(1,25 puntos)**

**2.3** Interprete el panel D (G175 y G141). **(0,5 puntos)**
</div>

[[IMG img/emm07/p7_cabp_f4.jpg 72%]]
<p class="cap src">Original: Maxeiner et al. (2026) J. Biol. Chem. 302: 113492, fig. 4 (CC BY). A: CSP entre 1:0 y 1:20 (media, negro; media + 1σ, azul), en la estructura a la derecha. B: régimen de intercambio de cada Gly. C: HSQC de la valoración (morado → rojo). D: cortes 1D de G175 (gris) y G141 (negro).</p>

*Paper:* Maxeiner S. et al. (2026) «Molecular basis for a Ca²⁺ binding hierarchy in the EF-hand motifs of CaBP2». *J. Biol. Chem.* 302(10): 113492. DOI 10.1016/j.jbc.2026.113492.

##### P3 · Lisozima I59T: plegada, desplegada y todo a la vez

<div class="enun" markdown="1">
La variante **I59T** de la lisozima humana causa una **amiloidosis** hereditaria. Para estudiar su desnaturalización térmica a pH 1,2, los autores registran ¹H-¹⁵N HSQC a varias temperaturas.

**3.1** Describa los tres espectros del panel A. ¿Qué indica la distribución de las señales a 25 °C y a 45 °C? ¿Qué está pasando a 35 °C y qué régimen de intercambio es? **(1 punto)**

**3.2** En el panel F se compara la R₂ de cada residuo en el estado nativo (N) y desnaturalizado (D). Explique qué es R₂ y por qué en D es tan variable a lo largo de la secuencia mientras que en N es casi constante. **(0,75 puntos)**

**3.3** El panel E sigue el desplegamiento con la RMN (volumen de los picos de cada residuo, negro) y con el CD a 222 y 270 nm. ¿Qué ventaja tiene la RMN frente al CD para estudiar el desplegamiento? **(0,5 puntos)**

**3.4** En el panel B, el eje y está etiquetado «*Temperature [°C]*» y la leyenda dice que las barras son «*residues showing denatured peaks*». Explique qué representa la altura de cada barra. ¿Se puede leer la figura sin el pie? **(0,25 puntos)**
</div>

[[IMG img/emm07/p7_lyz_f1.jpg 54%]]
<p class="cap src">Original: Fuchigami et al. (2025) Adv. Sci. 12: e03957, fig. 1 (CC BY). A: HSQC a 25, 35 y 45 °C (N, N + D, D). B: temperatura a la que aparece el pico desnaturalizado de cada residuo (HSQC, rosa; CEST, amarillo). E: desplegamiento por RMN y CD. F: R₂ de N (azul) y D (rosa).</p>

*Paper:* Fuchigami S. et al. (2025) «Amyloid Forming Human Lysozyme Intermediates are Stabilized by Non-Native Amide-π Interactions». *Adv. Sci.* 12(34): e03957. DOI 10.1002/advs.202503957.

##### P4 · El dominio I82 de la titina: un conjunto con dos conformaciones

<div class="enun" markdown="1">
La **titina** es la proteína más grande del cuerpo humano y actúa como un muelle en el músculo. Los autores resuelven por RMN la estructura del dominio **I82** (tipo inmunoglobulina, 102 residuos) y encuentran que el lazo entre las hebras E y F adopta **dos conformaciones** (I82<sub>IN</sub>, rojo; I82<sub>OUT</sub>, azul).

**4.1** Explique qué se muestra en la figura 1B y qué es el RMSD de la figura 1C. ¿Qué zonas están mejor y peor definidas? ¿Significa un RMSD alto siempre que una zona es flexible? **(1 punto)**

**4.2** Interprete la figura 2 (relajación). ¿Qué partes son flexibles en la escala de ps–ns? ¿Qué indica el pico de R₂ y R<sub>ex</sub> en los residuos 70–78? **(1,25 puntos)**

**4.3** Encuentre **dos errores** en la figura 2 o en su pie, que dice: «*(A) ¹H-¹⁵N NOE. (B) ¹⁵N R₂. (C) ¹⁵N R₁. (D) S². (E) S<sub>f</sub>². (F) R<sub>ex</sub>*». **(0,5 puntos)**
</div>

[[IMG img/emm07/p7_tit_f1.jpg 62%]]
<p class="cap src">Figura 1. Original: Rees et al. (2026) J. Biomol. NMR 80: 14, fig. 1B–C (CC BY). B: los 10 mejores modelos de cada conformero; recuadro verde, zona heterogénea. C: RMSD por residuo (línea, cadena principal; puntos, todos los átomos pesados).</p>

[[IMG img/emm07/p7_tit_f3.jpg 92%]]
<p class="cap src">Figura 2. Original: Rees et al. (2026) J. Biomol. NMR 80: 14, fig. 3 (CC BY). Cajas naranjas: hebras β; flecha azul: zona heterogénea.</p>

*Paper:* Rees M. et al. (2026) «Solution NMR study of the titin I-band IgI domain I82 shows unusual conformational dynamics». *J. Biomol. NMR* 80(1): 14. DOI 10.1007/s10858-026-00493-2.

# 15.Soluciones de los ejercicios propuestos

###### P1 · Sis1 y EEVD

**1.1. Respuesta de 10:** Es una **valoración** seguida por **¹H-¹⁵N HSQC** de Sis1 1–81 marcada con ¹⁵N (el péptido no está marcado y no se ve). Cada señal es un **N–H de amida** de un residuo. Las señales de **K32** y **G40** se **desplazan poco a poco** en la misma dirección al aumentar el péptido (rojo → azul → marrón → magenta): es **intercambio rápido** (k ≫ Δν), propio de una unión **débil**; la posición es la media ponderada de la forma libre y la unida. **G75** no se mueve: está lejos del sitio de unión (sirve de control; la señal de G40 la cruza durante la valoración, de ahí que la mencionen).

**1.2. Respuesta de 10:** El CSP (C) es grande, por encima del umbral (~0,12 ppm), en los residuos **~30–48**, con máximos (~0,5 ppm) hacia el 34 y el 39: el final de la **hélice α2**, el **lazo** y la **hélice α3**. La relación de intensidades (E) cae casi a **0** en los residuos **~28–34 y ~38–47**: son señales que **desaparecen** al unirse el péptido. Pintados en la estructura (D y F), los dos grupos forman una **misma zona**, la superficie **entre α2 y α3**: ahí se une el péptido EEVD. No coinciden exactamente porque miden cosas distintas: un residuo puede **desplazarse** sin perder intensidad (rápido, Δν pequeño) y otro puede **desaparecer** por intercambio **intermedio** (Δν grande) o por un cambio de dinámica sin que se pueda medir su desplazamiento (si desaparece, no hay CSP que calcular). Juntos dan el sitio completo.

**1.3. Respuesta de 10:** Apoyan que es débil: (1) el **intercambio rápido** (desplazamiento gradual); (2) que hace falta **4 mM** de péptido (4 equivalentes) para llegar casi a saturación con la proteína a 1 mM, lo que indica una K<sub>D</sub> en el rango **alto de µM–mM**. Para medir la K<sub>D</sub>: ajustar el **CSP frente a [péptido]** a un modelo de un sitio (vale porque es rápido) o, mejor, una **ITC** (Tema 10), que da K<sub>D</sub>, **estequiometría** y **ΔH** (y ΔS) en un solo experimento en disolución; con uniones tan débiles hacen falta concentraciones altas.

**1.4. Respuesta de 10:** En un intercambio rápido **puro**, la señal se desplaza pero **no** pierde intensidad. En E muchas señales del sitio caen casi a **0**: para esos residuos el régimen **no** es rápido, sino **intermedio** (su Δν entre libre y unido es mayor). La unión es la misma, pero **cada residuo** tiene su Δν: K32 y G40 están en régimen rápido y los del centro del sitio, en intermedio. Decir sin más que «la unión está en intercambio rápido» es una **simplificación**.

###### P2 · CaBP2

**2.1. Respuesta de 10:** El panel A es el **CSP** de cada residuo entre la proteína **sin Ca²⁺ (1:0)** y **saturada (1:20)**, calculado como √(Δδ<sub>H</sub>² + (0,1·Δδ<sub>N</sub>)²); la línea negra es la media y la azul, la media + 1σ. Los residuos por encima de la azul (por ejemplo, R92, G104, A105, R108, K130, A160, G170, E176) son los que más cambian de entorno al unir Ca²⁺: están en los **lazos de los EF1, EF3 y EF4** y en sus hélices (a la derecha, sobre la estructura). Las barras **amarillas** son residuos cuyas señales **desaparecen** a concentraciones **bajas** de Ca²⁺: a mitad de la valoración están en **intercambio intermedio** (o la proteína es una mezcla de estados que se intercambian), sobre todo en el **lóbulo C** (EF3 y EF4). Que desaparezcan también indica que están afectados por la unión.

**2.2. Respuesta de 10:** En intercambio **lento** (verde oscuro, como **G96** del EF1 o G170, G205 y G207 del lóbulo C), la señal libre **pierde intensidad** y aparece otra **en otra posición**, sin puntos intermedios: en el panel C, G96 solo aparece en rojo (con Ca²⁺), lejos de donde estaba. Es propio de una **unión fuerte** (k<sub>off</sub> lento). En intercambio **intermedio** (verde claro, **G175**), la señal se **ensancha** y casi desaparece a mitad de la valoración (amarillo y verde muy débiles) antes de reaparecer. En intercambio **rápido** (verde pálido, **G104**, G111, G129), la señal **se desplaza poco a poco** de morado a rojo: unión **débil** en ese sitio. Como los residuos de los EF3 y EF4 (**lóbulo C**) responden ya a Ca²⁺ bajo y en régimen lento o intermedio, el **lóbulo C une el Ca²⁺ con más afinidad**; en el lóbulo N, el EF1 tiene residuos lentos (G96, G99) y otros rápidos (G104, G111). El orden exacto de llenado de los sitios lo da el paper con más datos (ITC de mutantes, fig. 1).

**2.3. Respuesta de 10:** Son **cortes 1D** (a la δ ¹⁵N de cada pico) a cada relación de Ca²⁺. **G175** (gris) se va **ensanchando y bajando** de 1:0 a 1:2 (intercambio intermedio) y a 1:5–1:20 se convierte en una señal **fina en otra posición**. **G141** (negro, en el EF2, que no une Ca²⁺) apenas cambia hasta 1:2 y **solo crece** a 1:5–1:20: responde **tarde**, cuando ya se han llenado los sitios de alta afinidad, por un cambio conformacional del lóbulo N al ocuparse el EF1 (sitio de menor afinidad). Es la «jerarquía» de unión que da el título del paper.

###### P3 · Lisozima I59T

**3.1. Respuesta de 10:** A **25 °C** las señales están **muy dispersas** (de ~7 a 10,5 ppm de ¹H y de 105 a 130 de ¹⁵N): la proteína está **plegada** (estado **N**). A **45 °C** casi todas se **amontonan entre 7,8 y 8,5 ppm** de ¹H: la proteína está **desplegada** (estado **D**). A **35 °C** se ven **los dos juegos de señales a la vez**, las de N y las de D: hay una **mezcla** de moléculas plegadas y desplegadas que se interconvierten **lentamente** en la escala de la RMN (k ≪ Δν): **intercambio lento**. Las intensidades de cada juego dan la **población** de cada estado.

**3.2. Respuesta de 10:** **R₂ = 1/T₂** es la velocidad de relajación transversal: cuanto más **rígido** y más **lento** gira un N–H, mayor es R₂ (y más ancha su señal). En el estado **N** todos los N–H se mueven con la proteína entera, que gira como un bloque: R₂ ≈ 10 s⁻¹ y **casi constante**. En **D** cada tramo se mueve por su cuenta: los tramos muy **flexibles** dan R₂ bajo (~10–20 s⁻¹) y los tramos que conservan **estructura residual** o forman **agrupamientos hidrofóbicos** transitorios (zonas de ~20–30, 80–90, ~100–125) dan R₂ altos (60–80 s⁻¹), incluso más que en N, por **intercambio conformacional** (R<sub>ex</sub>). El estado desnaturalizado **no es un ovillo al azar**: tiene zonas «pegajosas», que son las que pueden iniciar la **agregación amiloide**.

**3.3. Respuesta de 10:** El CD da una **sola curva**, promedio de toda la proteína (estructura secundaria a 222 nm, entorno de los aromáticos a 270 nm). La RMN da una curva **por residuo** (líneas negras finas): se ve si **todos** los residuos se despliegan a la vez (cooperativo, dos estados) o si algunos se despliegan antes que otros, lo que delata **intermedios**. Aquí casi todas las curvas coinciden con el CD, pero el paper detecta (con CEST) un estado intermedio que el CD no ve.

**3.4. Respuesta de 10:** Cada barra va desde la parte de arriba (45 °C) **hasta la temperatura más baja a la que se detecta el pico desnaturalizado** de ese residuo, por HSQC (rosa) o por CEST (amarillo, más sensible). Es decir, la **altura** de la barra (medida desde arriba) indica **desde qué temperatura** se ve el estado D: los residuos con barras rosas que bajan hasta 5–10 °C (alrededor del 50) tienen señal desnaturalizada **incluso en frío**. La figura es **difícil de leer sin el pie**: el eje y no dice qué se representa (solo «temperatura») y las barras parecen salir de arriba. No es un error de datos, es una representación poco clara: en el examen, explica siempre qué es cada eje.

###### P4 · Titina I82

**4.1. Respuesta de 10:** La figura 1B es la superposición de los **10 mejores modelos** (menor energía, menos violaciones de restricciones) de cada conformero obtenidos por RMN: el **conjunto** (*ensemble*). Donde los modelos coinciden, la estructura está **bien definida**; donde se abren, mal definida. El **RMSD** por residuo (1C) mide cuánto se aparta cada residuo de la media del conjunto: es la **precisión** de la estructura. Es bajo (< 0,5 Å en la cadena principal) en casi todas las hebras y sube en los **extremos** (7–10 y 90–95), en el lazo **C'–D (~45–53)** y en el lazo **E–F (~70)**. Los puntos (todos los átomos pesados) son más altos que las líneas (cadena principal) porque las cadenas laterales expuestas están peor definidas. Un RMSD alto **no** significa siempre flexibilidad: puede ser **falta de restricciones** (pocos NOEs en esa zona). Para saberlo hay que mirar la **relajación** (4.2).

**4.2. Respuesta de 10:** El **NOE heteronuclear** es ≈ 0,8–0,9 en casi todo el dominio (**rígido** en ps–ns), y es **bajo o negativo** en los **extremos (1–8 y 98–102)** y bajo en **~50–53**: esos tramos son **flexibles** en ps–ns. Coincide con **S²** bajo en las mismas zonas y con R₂ bajo (relajan como moléculas pequeñas). R₁ es casi constante (~1,5 s⁻¹) salvo en los extremos (más alto). En los residuos **70–78** (lazo E–F, la zona de las dos conformaciones) **R₂ sube mucho** (hasta ~27 s⁻¹, frente a ~10) y **R<sub>ex</sub>** es de hasta ~22 Hz, pero el NOE heteronuclear y S² son **normales**: no es flexibilidad rápida, sino **intercambio conformacional en la escala de µs–ms** entre las dos conformaciones (IN y OUT). Es la prueba de dinámica de que el «desdoblamiento» del conjunto es real y no un artefacto del cálculo.

**4.3. Respuesta de 10:** (1) **El pie cambia de orden R₁ y R₂**: dice «(B) ¹⁵N R₂. (C) ¹⁵N R₁», pero en la figura el panel **B es R₁** (eje «R₁ / s⁻¹», valores ~1,5 s⁻¹) y el **C es R₂** (eje «R₂ / s⁻¹», valores ~10 s⁻¹). Además, por la física: en una proteína de este tamaño, **R₂ > R₁**, así que el panel con valores de 10 tiene que ser R₂. (2) **El eje y del panel B** tiene las marcas **0, 1, 2, 2, 3, 3**: hay números **repetidos** (probablemente 0,5 en 0,5 redondeado a entero). (3) Detalle menor: el panel E (S<sub>f</sub>²) solo tiene unas pocas barras sin explicar por qué (son los residuos ajustados con el modelo extendido).
