<div class="cab" markdown="1">
<div class="t1">Tema 7 : Resonancia magnética nuclear</div>
<div class="t2">2º CURSO / PRIMER CUATRIMESTRE</div>
<div class="n">JAVIER FALERO ÁLVAREZ</div>
<div class="g">GRADO EN BIOQUÍMICA · ESTRUCTURA DE MACROMOLÉCULAS</div>
<hr>
</div>

[[TOC]]

<div class="idea" markdown="1">
**La RMN es la técnica que más cae**: ha salido en **5 de las 10 preguntas largas** de técnicas que tenemos, casi siempre como un **HSQC** con un ligando (desplazamientos, señales que desaparecen, CSP). Si solo tienes tiempo para una cosa, apréndete bien los apartados **5 y 6**.
</div>

<div class="newpage"></div>

# 1.Qué es la RMN y para qué sirve <span class="bx">· base para el examen</span>

La **resonancia magnética nuclear (RMN)** mide cómo absorben **radiofrecuencia** ciertos núcleos atómicos (¹H, ¹³C, ¹⁵N, ³¹P…) cuando la muestra está dentro de un **campo magnético muy intenso** (B₀). Cada núcleo absorbe a una frecuencia que depende de su **entorno químico**, así que el espectro es una especie de «huella» de cada átomo de la proteína.

Frente a las otras técnicas estructurales, lo que la hace especial es:

- La proteína está **en disolución**, a temperatura y pH controlados: no hace falta cristal (rayos X, Tema 6) ni congelarla (crio-EM, Tema 5).
- Da información **átomo a átomo**: qué residuo cambia cuando se une un ligando, cuál se mueve, cuál está desplegado.
- Mide **dinámica** en muchas escalas de tiempo (de picosegundos a segundos).
- Su gran limitación es el **tamaño**: por encima de ~30–50 kDa las señales se ensanchan y se solapan (apartado 3). Y necesita mucha muestra (~0,1–1 mM, cientos de µL) **marcada con ¹⁵N y ¹³C**.

| Para qué se usa la RMN en proteínas | Qué se mira | Apartado |
|---|---|---|
| ¿Está **plegada**? | Dispersión de las señales | 4 |
| ¿Dónde se une un **ligando**? | Desplazamientos (CSP) y señales que desaparecen | 5–6 |
| ¿Cómo de **rápido** se une? | Tipo de intercambio | 6 |
| ¿Qué partes son **flexibles**? | Relajación y NOE heteronuclear | 3, 9 |
| La **estructura** 3D | NOEs, J, RDCs → conjunto de modelos | 8–10 |

# 2.La condición de resonancia: espín, campo y pulso <span class="bx">· base para el examen</span>

## 2.1 El espín nuclear y los dos niveles (efecto Zeeman)

Algunos núcleos tienen **espín** (I ≠ 0) y se comportan como **pequeños imanes**. Los que usamos en proteínas tienen **I = ½**: ¹H, ¹³C, ¹⁵N y ³¹P. El ¹²C y el ¹⁶O (I = 0) no se ven, y por eso hay que **marcar** las proteínas con ¹³C y ¹⁵N (se expresan en *E. coli* con ¹⁵NH₄Cl y ¹³C-glucosa como únicas fuentes).

Sin campo, las orientaciones del espín tienen la misma energía. Dentro de un campo **B₀**, un núcleo de espín ½ solo puede estar en **dos estados**: **α** (a favor del campo, más estable) y **β** (en contra). La diferencia de energía es proporcional al campo:

<div class="fml">ΔE = h·ν = ħ·γ·B₀</div>

donde **γ** es la **razón giromagnética**, propia de cada núcleo (la del ¹H es ~4 veces la del ¹³C y ~10 veces la del ¹⁵N). Este desdoblamiento se llama **efecto Zeeman**.

[[IMG img/emm07/c7_zeeman.jpg 100%]]
<p class="cap">Izquierda: los dos niveles se separan más cuanto mayor es B₀. Centro: la población de α es solo un poco mayor que la de β. Derecha: los espines en el campo; los rojos (α) apuntan a favor de B₀ y los azules (β) en contra, y cada uno gira en cono alrededor de B₀. ⚠️ Esquema propio (en el dibujo hay muchos más α que en la realidad, para que se vea).</p>

La diferencia de energía es **muy pequeña** (radiofrecuencia), así que, por la distribución de **Boltzmann**, sobra muy poco en el nivel α: unos **64 núcleos por millón** a 400 MHz ⚠️ (el número es mío; el profesor da la idea). Por eso **la RMN es poco sensible**: solo esa pequeña diferencia da señal. Para ganar señal se usan **campos más altos** (imanes de 600–1200 MHz), **más muestra** y **sondas criogénicas**.

## 2.2 La frecuencia de Larmor

Los espines no están quietos: **precesan** (giran en cono, como una peonza) alrededor de B₀ a la **frecuencia de Larmor**:

<div class="fml">ν₀ = γ·B₀ / 2π</div>

Es justo la frecuencia de la radiación que absorben: es la **condición de resonancia**. En un imán de 14,1 T, el ¹H resuena a **600 MHz**, el ¹³C a ~150 y el ¹⁵N a ~60. Por eso los espectrómetros se nombran por la frecuencia del ¹H («un 600»).

## 2.3 Magnetización, pulso y FID

Sumando todos los espines de la muestra se obtiene una **magnetización neta M**, paralela a B₀ (eje z), porque hay un poco más de α. M no se puede medir mientras esté en z.

El experimento es:

1. Se aplica un **pulso de radiofrecuencia** (campo B₁, perpendicular a B₀, a la frecuencia de Larmor) de unos µs. Un **pulso de 90°** tumba M al **plano xy**.
2. En el plano xy, M **gira** a la frecuencia de Larmor e induce una corriente en la **bobina** del aparato.
3. Esa corriente es la **FID** (*free induction decay*): una señal oscilante que **decae** porque M vuelve al equilibrio (relajación, apartado 3).
4. La **transformada de Fourier** convierte la FID (tiempo) en el **espectro** (frecuencia): un **pico** por cada frecuencia distinta.

[[IMG img/emm07/c7_pulso.jpg 96%]]
<p class="cap">Izquierda: la FID, suma de dos frecuencias que decaen, y su transformada de Fourier, con dos picos. Derecha: el pulso B₁ (verde) tumba M (gris → morado) al plano xy; al girar ahí, M induce la señal en la bobina (naranja). ⚠️ Esquema propio.</p>

# 3.Relajación: T₁, T₂ y el tamaño de la proteína <span class="ex">· ha caído en examen</span>

## 3.1 Qué son T₁ y T₂

Tras el pulso, M vuelve al equilibrio por dos caminos a la vez:

- **T₁, relajación longitudinal (espín-red)**: M<sub>z</sub> **vuelve a crecer** hasta M₀. Los espines devuelven la energía absorbida al **entorno** («la red»). Marca cuánto hay que **esperar entre pulsos** para repetir el experimento.
- **T₂, relajación transversal (espín-espín)**: M<sub>xy</sub> **desaparece** porque los espines individuales se **desfasan** entre sí (cada uno gira a una velocidad un poco distinta por los campos de sus vecinos). No hay intercambio de energía con el entorno.

Siempre **T₂ ≤ T₁**: M<sub>xy</sub> puede perderse por desfase antes de que M<sub>z</sub> se recupere.

[[IMG img/emm07/c7_relax.jpg 82%]]
<p class="cap">Arriba: M<sub>z</sub> crece con T₁ (verde) y M<sub>xy</sub> cae con T₂ (morado). Abajo, en 3D y con los mismos colores: las flechas verdes son M<sub>z</sub> creciendo tras el pulso; las moradas, los espines del plano xy abriéndose en abanico hasta que su suma se anula. ⚠️ Curvas y dibujos propios.</p>

⚠️ **Error de los compañeros (VIOQUE_2):** escribieron que la relajación es «liberar radiación». **No**: la relajación no emite radiación (la emisión espontánea a radiofrecuencia es despreciable); el espín pierde la energía por **interacciones con los campos magnéticos fluctuantes** de su entorno, que vienen del **movimiento** de la molécula.

## 3.2 Por qué depende del tamaño: el tiempo de correlación τc

Lo que hace relajar a un núcleo son los **campos magnéticos fluctuantes** que crean sus vecinos al **girar la molécula** en la disolución. La velocidad de giro se mide con el **tiempo de correlación rotacional (τc)**: el tiempo que tarda la molécula en girar ~1 radián. Es **proporcional al tamaño** (en agua a 25 °C, τc en ns ≈ 0,6 × masa en kDa ⚠️, regla aproximada).

- Una **molécula pequeña** gira rápido (τc corto): **T₂ largo** → la FID dura mucho → **señales finas**.
- Una **proteína grande** gira lento (τc largo): **T₂ corto** → la FID se apaga enseguida → **señales anchas**. Además, hay más señales y se **solapan**.

La anchura de la señal a media altura es:

<div class="fml">Δν½ = 1 / (π·T₂)</div>

[[IMG img/emm07/c7_tauc.jpg 70%]]
<p class="cap">Izquierda: T₁ (verde) y T₂ (morado) frente a τc. En la zona de las macromoléculas (a la derecha del mínimo), al crecer τc <b>T₁ sube y T₂ baja</b>. Centro: una proteína pequeña (azul) da una señal fina y una grande (rojo) una ancha. Abajo, a la misma escala: la <b>ubiquitina</b> (8,5 kDa, azul) y la <b>hemoglobina</b> (64 kDa, rojo); la grande gira más despacio. ⚠️ Curvas calculadas con la teoría de Bloembergen–Purcell–Pound para dos ¹H a 600 MHz (unidades relativas); proteínas de los PDB 1D3Z y 4HHB.</p>

<div class="examen" markdown="1">
📌 **Ha caído en examen** (1.ª convocatoria 2024, recordada en VIOQUE_2): explicar T₁ y T₂. Resuelto en **EX-6**.

⚠️ **Error de los compañeros:** dicen que **T₁ se hace más corto** al aumentar τc. En las macromoléculas es **al revés**: a la derecha del mínimo de la curva, **T₁ se alarga y T₂ se acorta** al crecer τc. Solo para moléculas pequeñas (a la izquierda del mínimo) T₁ baja al aumentar τc.
</div>

**Cómo se supera el límite de tamaño** <span class="nx">· solo leer</span><br>Con **deuteración** (cambiar los ¹H no intercambiables por ²H, que tiene una γ más pequeña y da menos relajación), con la técnica **TROSY** (que selecciona la componente de la señal que relaja más despacio) y con el **marcaje selectivo de metilos** (por ejemplo, solo los metilos de Ile, Leu y Val en una proteína deuterada, que giran rápido aunque la proteína sea grande). Así se llega a complejos de cientos de kDa. Es lo que se hace en el ejercicio de la **PFTMK** (EX-4): HMQC de los **metilos de Ile**.

# 4.El desplazamiento químico <span class="ex">· ha caído en examen</span>

## 4.1 Qué es

Si todos los ¹H resonaran a la misma frecuencia, la RMN no serviría. Pero los **electrones** que rodean a cada núcleo crean un pequeño campo que se opone a B₀: lo **apantallan**. Cada núcleo nota un campo efectivo distinto según su **entorno químico** y resuena a una frecuencia un poco diferente.

Esa diferencia se expresa como **desplazamiento químico (δ)**, en **partes por millón (ppm)** respecto a una referencia (TMS o DSS):

<div class="fml">δ (ppm) = (ν − ν<sub>ref</sub>) / ν<sub>ref</sub> × 10⁶</div>

Al dividir por ν<sub>ref</sub>, δ **no depende del imán**: una señal a 8,3 ppm sale a 8,3 ppm en un aparato de 400 y en uno de 900 MHz. En el eje, δ crece **hacia la izquierda** (por tradición).

- **Desapantallado** (cerca de átomos electronegativos o de anillos aromáticos): δ **alto**, a la izquierda.
- **Apantallado** (rodeado de electrones, como un metilo): δ **bajo**, a la derecha.

<div class="keep" markdown="1">

## 4.2 Las regiones del espectro ¹H de una proteína

| Grupo | δ ¹H típico |
|---|---|
| **H de amida** (N–H), azul | **7–10 ppm** |
| **Aromáticos**, verde | 6,5–7,5 ppm |
| **Hα**, gris | 3,5–5,5 ppm |
| **Metilos** y alifáticos, naranja | 0–2 ppm |

</div>

[[IMG img/emm07/c7_1d.jpg 100%]]
<p class="cap">Izquierda: espectro ¹H de una proteína plegada (arriba) y desplegada (abajo), coloreado por regiones. Derecha: de dónde sale cada región en la ubiquitina, con los mismos colores: H de amida (azul), aromáticos (verde), Hα (gris) y metilos (naranja). ⚠️ Espectro simulado; posiciones de los H reales (PDB 1D3Z).</p>

## 4.3 Dispersión: ver si la proteína está plegada

En una proteína **plegada**, cada residuo tiene un entorno **único** (enterrado, junto a un anillo aromático, en una hélice o en una lámina), así que las señales están **repartidas** («**dispersas**»): amidas desde ~6,5 hasta ~10 ppm y metilos por debajo de 0 ppm (los que están encima de un anillo aromático).

En una proteína **desplegada**, todos los residuos están rodeados de agua y su entorno es parecido: las señales se **amontonan** en los valores de los aminoácidos sueltos («*random coil*»): las **amidas entre 7,8 y 8,5 ppm** y los metilos en ~0,9 ppm.

**Regla de examen:** **señales dispersas = plegada**; **señales amontonadas en 7,8–8,5 ppm = desplegada o desordenada**. Es lo que hay que reconocer en el ARID de Diciembre 2019 (EX-3).

Hay un caso intermedio, el **glóbulo fundido**: tiene estructura secundaria pero las cadenas laterales se mueven. Sus señales están **dispersas como en el nativo pero son anchas** (intercambio intermedio entre muchas conformaciones), y a veces ni se ven. Al desnaturalizar con urea se ven aparecer las señales finas y amontonadas del desplegado:

[[IMG img/emm07/s7_d30.jpg 68%]]
<p class="cap">HSQC de una proteína con urea creciente. A 0 M (glóbulo fundido) casi no se ven señales, porque son muy anchas; a 10 M urea o 8 M cloruro de guanidinio (desplegada) hay muchas señales finas, todas entre ~7,7 y 8,8 ppm de ¹H.</p>
<p class="cap src">Redfield C. (2004) Protein NMR Techniques, Methods Mol. Biol. 278, Humana Press.</p>

# 5.Espectros 2D: el HSQC <span class="ex">· ha caído en examen</span>

## 5.1 Por qué hace falta el 2D

En el espectro ¹H de una proteína de 100 residuos hay **cientos de señales solapadas** (figura del apartado 4.2): no se distinguen. Un espectro **bidimensional** separa las señales en dos ejes, cada uno con el δ de un núcleo distinto, y así cada una queda en su sitio.

## 5.2 El ¹H-¹⁵N HSQC: la «huella dactilar» de la proteína

El **HSQC** (*heteronuclear single quantum coherence*) correlaciona cada **¹H** con el **heteronúcleo (¹⁵N o ¹³C) al que está directamente unido**. La transferencia se hace a través del **acoplamiento escalar** de un enlace (¹J<sub>NH</sub> ≈ 90 Hz, apartado 8), así que solo dan pico los pares **unidos por un enlace**.

Cómo se lee:

- **Eje x**: δ ¹H (6–10 ppm). **Eje y**: δ ¹⁵N (100–135 ppm).
- **Cada punto es un enlace N–H**. Sobre todo, el **N–H de amida de la cadena principal**: **un punto por residuo**, **salvo las prolinas** (no tienen H en el N) y el primer residuo (NH₃⁺, que intercambia rápido con el agua).
- Salen también algunos N–H de cadenas laterales: **parejas** de puntos a la misma altura de ¹⁵N (~112 ppm) de los NH₂ de **Asn y Gln**; los N<sup>ε</sup>–H de los **Trp** (~10 ppm de ¹H, ~129 de ¹⁵N); y las **Gly**, más arriba (~105–110 ppm de ¹⁵N).
- Necesita la proteína **marcada con ¹⁵N**.

[[IMG img/emm07/c7_hsqc.jpg 70%]]
<p class="cap">Arriba: HSQC de una proteína plegada (azul, puntos dispersos) y desplegada (rojo, puntos amontonados en 7,8–8,5 ppm de ¹H). Abajo, con los mismos colores: cada palito azul es un enlace N–H de amida de la ubiquitina, y cada uno da un punto del HSQC; en la cadena desplegada (rojo) todos los N–H tienen un entorno parecido. ⚠️ Espectros simulados; N–H reales (PDB 1D3Z).</p>

Un HSQC es tan sensible al entorno que se usa como «**huella dactilar**»: si cambia la conformación, se une un ligando, se pliega o se despliega la proteína, los puntos **se mueven**. Para saber qué residuo es cada punto hay que **asignar** el espectro (apartado 10).

## 5.3 El ¹H-¹³C HSQC/HMQC

Lo mismo, con **¹³C**: un punto por cada grupo C–H. Es muy útil para los **metilos** (CH₃ de Ile, Leu, Val, Ala, Met, Thr): dan señales **intensas** (tres H iguales) y estrechas (giran rápido), y permiten estudiar proteínas grandes. El **HMQC** (*heteronuclear multiple quantum coherence*) es una variante que da la misma información (un pico por C–H unido); para el examen, **HSQC y HMQC se leen igual**.

<div class="examen" markdown="1">
📌 **Ha caído en examen** en **cinco preguntas**: Enero 2026-2 (¹⁵N-¹H HSQC de CERT con nanodiscos), Enero 2025-1.3 (¹H-¹⁵N HSQC de RSLex\* con Q7), Diciembre 2019-1 (¹⁵N-HSQC del ARID con DNA), PFTMK (¹H-¹³C HMQC de metilos de Ile) y PriB (¹⁵N-HSQC con el péptido DnaT). Resueltas en **EX-1 a EX-5**.

⚠️ **Error de los compañeros (Enero 2025):** la respuesta «de chat» dice que las señales son de «cuatro metioninas» en un «¹H-¹³C HMQC». **Mira siempre el eje**: si pone **¹⁵N**, es un **¹H-¹⁵N HSQC** de los N–H de amida.
</div>

# 6.Intercambio químico: cómo se mueven las señales al unir un ligando <span class="ex">· ha caído en examen</span>

## 6.1 Dos estados y la escala de tiempo de la RMN

Imagina una proteína que se une a un ligando. Un residuo del sitio de unión tiene **dos entornos**: libre (**A**, con δ<sub>A</sub>) y unido (**B**, con δ<sub>B</sub>). La proteína salta de uno a otro con una **constante de intercambio k** (k = k<sub>on</sub>[L] + k<sub>off</sub>). Lo que se ve en el espectro depende de cómo es **k comparada con la diferencia de frecuencias Δν** (en Hz) entre A y B:

| Régimen | Condición | Qué se ve |
|---|---|---|
| **Lento** | k ≪ Δν | **Dos señales**, una en A y otra en B; sus intensidades reflejan las poblaciones |
| **Coalescencia** | k = π·Δν/√2 ≈ **2,22·Δν** | **Una sola señal muy ancha**, a mitad de camino |
| **Intermedio** | k ≈ Δν | Señales **muy anchas**, que a menudo **desaparecen** |
| **Rápido** | k ≫ Δν | **Una señal** fina en la **media ponderada** de δ<sub>A</sub> y δ<sub>B</sub> |

La idea física: si el núcleo salta mucho más rápido de lo que se tarda en distinguir las dos frecuencias, el aparato solo «ve» el **promedio**; si salta muy despacio, ve **las dos**; si salta a una velocidad parecida, la frecuencia del núcleo cambia **al azar** mientras se mide, la señal se **desfasa** (como un T₂ más corto) y se ensancha.

[[IMG img/emm07/c7_inter.jpg 92%]]
<p class="cap">Izquierda: forma de la señal de un núcleo que salta entre A (azul) y B (rojo), separados 200 Hz, al aumentar k de arriba abajo: dos señales (lento), ensanchamiento, coalescencia (morado), una señal ancha y una fina en la media (rápido). Derecha: los dos estados en 3D, con los mismos colores: la proteína libre (A, azul) y unida al ligando (B, rojo; ligando en verde). ⚠️ Curvas calculadas con las ecuaciones de Bloch–McConnell; ubiquitina del PDB 1D3Z.</p>

Δν depende del núcleo y del imán (Δν = Δδ en ppm × frecuencia en MHz): la **misma** unión puede estar en régimen rápido para un residuo con Δδ pequeño y en intermedio para otro con Δδ grande. ⚠️ Y una unión **fuerte** (K<sub>D</sub> < µM, k<sub>off</sub> lento) suele estar en régimen **lento**; una **débil** (K<sub>D</sub> de µM–mM) en **rápido**.

## 6.2 Valoraciones en el HSQC

En una **valoración** se registra un HSQC de la proteína marcada con ¹⁵N tras cada adición del ligando (no marcado, así que **no se ve**). Lo que hacen las señales dice el régimen:

[[IMG img/emm07/c7_valor.jpg 92%]]
<p class="cap">Lo que se ve en el HSQC al añadir ligando (de negro, 0 eq, a rojo, 4 eq). Rápido: la señal se desplaza poco a poco hasta la posición del complejo. Intermedio: se ensancha y desaparece a mitad de valoración, y reaparece al final. Lento: la señal libre pierde intensidad y la unida aparece en otro sitio. ⚠️ Esquema propio.</p>

- **Rápido**: la señal **«camina»** en línea recta. Del desplazamiento frente a [L] se puede ajustar la **K<sub>D</sub>**. Es lo que pasa en el ejemplo del profesor: el **citocromo c** valorado con el **citocromo c₁** (Moreno-Beltrán et al., 2014).
- **Intermedio**: las señales se **ensanchan y desaparecen**. ¡Cuidado!: una señal que desaparece **también es un residuo afectado** por la unión.
- **Lento**: una señal se **apaga** y otra **aparece**; no hay posiciones intermedias.

Además, si el complejo es **mucho más grande** que la proteína libre (por ejemplo, al unirse a un nanodisco, a una membrana o a un DNA largo), **todas** las señales del complejo se ensanchan porque **τc aumenta** (apartado 3): es otra razón por la que **desaparecen señales** (EX-1 y EX-3).

[[IMG img/emm07/s7_d37.jpg 64% fija]]
<p class="cap">Valoración del citocromo c (¹⁵N) con su pareja, el citocromo c₁. Las señales de Gln24, Gly9 y Gly85 se desplazan poco a poco al añadir c₁ (régimen rápido); las de Gly53, Phe44 o Ser62 no se mueven. Abajo a la izquierda, los residuos afectados pintados sobre la superficie: forman un <b>parche</b> en una cara (la que se une a c₁), mientras que la cara opuesta (azul) no cambia.</p>
<p class="cap src">Moreno-Beltrán B. et al. (2014) Biochim. Biophys. Acta 1837: 1717–1729.</p>

## 6.3 El CSP: dónde se une el ligando

Para resumir cuánto se ha movido cada señal se calcula la **perturbación del desplazamiento químico (CSP)**, combinando los dos ejes (el ¹⁵N se pondera porque su escala en ppm es ~5–10 veces más amplia):

<div class="fml">CSP = Δδ = √( Δδ<sub>H</sub>² + (α·Δδ<sub>N</sub>)² ),  con α ≈ 0,1–0,2</div>

Se representa como **barras por residuo**, con un umbral (normalmente la **media** o la **media + 1 desviación estándar**). Los residuos por encima del umbral se pintan sobre la estructura (figura de abajo).

**Cómo se interpreta** (lo que el profesor quiere en el examen):

1. Los residuos con **CSP grande** o cuyas **señales desaparecen** son los que cambian de entorno: el **sitio de unión** o zonas con **cambio conformacional**.
2. Si esos residuos forman un **parche continuo** en la superficie, es una **unión específica** en un sitio.
3. Si los cambios están **repartidos por toda la superficie**, son de poca magnitud o afectan a casi todas las señales, la interacción es **inespecífica** (o hay un cambio global, o el complejo es muy grande).
4. ¡Ojo!: un CSP puede deberse a un efecto **alostérico** (un cambio de conformación lejos del sitio) y no a contacto directo. ⚠️ Para separar unos de otros se usan mutantes o los NOEs intermoleculares.

[[IMG img/emm07/c7_csp.jpg 90% fija]]
<p class="cap">Arriba: CSP por residuo de la ubiquitina al unirse un ligando, con la media (naranja) y la media + 1σ (rojo). Abajo: los mismos residuos pintados sobre la superficie con los mismos colores. Los residuos de CSP grande (8, 42–44, 68–72) están lejos en la secuencia pero <b>juntos en la superficie</b>, alrededor del ligando (verde): es el <b>sitio de unión</b> (en la ubiquitina real es el parche hidrofóbico de la Ile44). ⚠️ CSP simulados (decrecen con la distancia al ligando); estructura del PDB 1D3Z.</p>

# 7.Paramagnetismo: contacto, pseudocontacto y PRE <span class="nx">· no ha caído</span>

Un **electrón desapareado** (un metal como Cu²⁺, Fe³⁺ o un lantánido, o una sonda con un radical nitróxido) tiene un momento magnético ~**660 veces** mayor que el de un ¹H. Si está cerca, cambia las señales de tres maneras:

- **Contacto (Fermi)**: el electrón desapareado se **deslocaliza** a través de los enlaces hasta el núcleo. Da desplazamientos enormes en los átomos **unidos** al metal (decenas o cientos de ppm, fuera del rango normal).
- **Pseudocontacto**: interacción **a través del espacio** con un metal de susceptibilidad **anisótropa** (lantánidos). El desplazamiento depende de la **distancia (r⁻³) y del ángulo**: sirve como restricción para calcular estructuras.
- **PRE** (*paramagnetic relaxation enhancement*): el electrón acelera la **relajación** de los núcleos cercanos (∝ **r⁻⁶**), que se **ensanchan hasta desaparecer**. Se miden distancias de hasta **~25 Å**, mucho más que con el NOE.

[[IMG img/emm07/c7_pre.jpg 70%]]
<p class="cap">PRE en la plastocianina. Arriba: intensidad con Cu(II) paramagnético frente a Cu(I) diamagnético por residuo; las barras rojas (por debajo de 0,5) son los residuos cuyas señales desaparecen, los ligandos del cobre (His37, Cys84, His87, Met92) y los que tienen su N a menos de ~12 Å. Abajo, en 3D y con los mismos colores: el Cu (naranja) y los residuos borrados (rojo), todos a su alrededor. ⚠️ Cálculo propio con un modelo r⁻⁶ y una constante ajustada a mano; estructura de rayos X real (PDB 1PLC).</p>

⚠️ Este ejemplo lo he elegido yo porque el profesor menciona los cristales de **plastocianina** de su grupo en el Tema 6; él no hace el cálculo.

# 8.Acoplamientos: escalar (J), dipolar y RDCs <span class="nx">· solo leer</span>

Dos núcleos pueden «hablarse» de dos maneras:

| | Acoplamiento **escalar (J)** | Acoplamiento **dipolar** |
|---|---|---|
| Cómo | **A través de los enlaces** (por los electrones de enlace) | **A través del espacio** (como dos imanes) |
| Alcance | 1–3 enlaces | Hasta ~5 Å (NOE) |
| En disolución | Se ve: desdobla las señales en multipletes | Se promedia a cero por la rotación, pero queda su efecto en la relajación: el **NOE** (apartado 9) |
| Da | Qué está **unido** a qué y **ángulos diedros** | **Distancias** entre H |

## 8.1 La constante J y la ecuación de Karplus

El acoplamiento entre dos H separados por **tres enlaces** (³J) depende del **ángulo diedro** entre ellos, según la **ecuación de Karplus**. Para el H<sup>N</sup> y el Hα de un mismo residuo, el ángulo es **φ**:

- **³J<sub>HN-Hα</sub> < 6 Hz** → φ ≈ −60°: **hélice α**.
- **³J<sub>HN-Hα</sub> > 8 Hz** → φ ≈ −120°: **lámina β**.

[[IMG img/emm07/c7_karplus.jpg 96%]]
<p class="cap">Izquierda: curva de Karplus para ³J<sub>HN-Hα</sub> frente a φ, con los φ reales de los residuos de la hélice (rojo) y de las hebras (cian) de la ubiquitina. Derecha: los mismos residuos en la estructura, con los mismos colores. ⚠️ Cálculo propio con la parametrización de Vuister y Bax; φ medidos en el PDB 1D3Z.</p>

## 8.2 Acoplamientos dipolares residuales (RDCs)

Si se **orienta un poco** la proteína (con bicelas, fagos o geles estirados), el acoplamiento dipolar ya no se promedia del todo y queda un **residuo** de unos Hz. Depende del **ángulo del enlace N–H respecto al campo**: da la **orientación** de cada enlace respecto a un sistema común, información de **largo alcance** que complementa a los NOEs (que son locales).

# 9.El NOE: distancias entre hidrógenos <span class="ex">· ha caído en examen</span>

## 9.1 El NOE y el NOESY <span class="bx">· base para el examen</span>

El **efecto nuclear Overhauser (NOE)** es la transferencia de magnetización entre dos ¹H **cercanos en el espacio** a través del acoplamiento dipolar. Si se perturba un H, la intensidad del otro cambia:

<div class="fml">η = (I − I₀) / I₀  ∝  r⁻⁶</div>

Por la dependencia con **r⁻⁶**, el NOE solo se ve entre H a **menos de ~5 Å**, y es una **regla** de distancias: fuerte (< 2,5–3 Å), medio (< 3,5 Å), débil (< 5 Å).

En el espectro **NOESY** (2D, ¹H frente a ¹H), cada pico fuera de la diagonal es un **par de H a menos de 5 Å**, sea cual sea su separación en la secuencia. Los NOEs entre residuos **lejanos en la secuencia** son los que definen el **plegamiento**.

[[IMG img/emm07/c7_noe.jpg 100%]]
<p class="cap">Izquierda: intensidad del NOE frente a la distancia; al doble de distancia, 64 veces menos. Derecha, en 3D con el mismo verde: los H que están a menos de 5 Å del metilo δ de la Ile44 de la ubiquitina (líneas discontinuas; más oscuras cuanto más cerca). Cada línea sería un pico del NOESY. ⚠️ Curva propia; distancias medidas en el PDB 1D3Z.</p>

## 9.2 Los NOEs de la estructura secundaria <span class="nx">· no ha caído</span>

Cada estructura secundaria deja un **patrón** de NOEs entre residuos cercanos:

- **Hélice α**: los H<sup>N</sup> de residuos **seguidos** están cerca (**d<sub>NN</sub>(i,i+1) ≈ 2,8 Å**) y aparecen NOEs **(i,i+3)** y **(i,i+4)**.
- **Hebra β**: el Hα de un residuo está muy cerca del H<sup>N</sup> del siguiente (**d<sub>αN</sub>(i,i+1) ≈ 2,2 Å**) y hay NOEs entre **hebras vecinas**.

[[IMG img/emm07/c7_ssnoe.jpg 78%]]
<p class="cap">Arriba: tres distancias medidas en la hélice (rojo) y en las hebras (cian) de la ubiquitina. En la hélice, d<sub>NN</sub>(i,i+1) y d<sub>αN</sub>(i,i+3) están por debajo de 5 Å (dan NOE); en la hebra, d<sub>αN</sub>(i,i+1) es muy corta y d<sub>αN</sub>(i,i+3) está a 8,7 Å (no da NOE). Abajo, en 3D: los H<sup>N</sup>–H<sup>N</sup> seguidos de la hélice (verde) y los Hα–H<sup>N</sup> seguidos de una horquilla β (morado). ⚠️ Medidas propias en el PDB 1D3Z.</p>

## 9.3 El NOE heteronuclear: qué partes se mueven

<div class="examen" markdown="1">
📌 **Ha caído en examen**: Diciembre 2019-1 (el ARID: «ausencia de NOEs heteronucleares para las amidas de los extremos») y Diciembre 2019-3.3 (qué datos validan una dinámica: relajación T₁/T₂ + NOE heteronuclear). Resuelto en **EX-3**; el 3.3 va en el Tema 8.
</div>

**No confundir con el NOE ¹H–¹H.** El **NOE heteronuclear {¹H}-¹⁵N** mide cómo cambia la señal del ¹⁵N de cada amida al saturar los ¹H. **No da distancias**: da la **flexibilidad** de cada N–H en la escala de **picosegundos–nanosegundos**:

- **≈ 0,8**: el N–H está **rígido** (en la estructura plegada).
- **< 0,6, o negativo**: el N–H se **mueve mucho** (extremos, lazos y regiones **desordenadas**).

Se mide junto con **R₁ (= 1/T₁)** y **R₂ (= 1/T₂)**. De los tres se saca el **parámetro de orden S²** (de 0, movimiento libre, a 1, rígido) y el término **R<sub>ex</sub>**, que indica **intercambio conformacional** en µs–ms (R₂ anormalmente alto).

[[IMG img/emm07/c7_conjunto.jpg 62% fija]]
<p class="cap">Arriba: dispersión (RMSD) de los 10 modelos RMN de la ubiquitina por residuo (real) y NOE heteronuclear esperado (simulado). Los dos coinciden: el núcleo (azul) es rígido y está bien definido, y la cola C-terminal 71–76 (rojo) es flexible, con NOE heteronuclear bajo o negativo y cada modelo en una posición distinta. Abajo, en 3D y con los mismos colores: los 10 modelos superpuestos. ⚠️ RMSD calculado por mí sobre el PDB 1D3Z; el NOE heteronuclear es una simulación con valores típicos.</p>

# 10.Determinar una estructura por RMN <span class="nx">· no ha caído</span>

## 10.1 Asignación

Antes de nada hay que saber **qué residuo es cada señal**: la **asignación**. En proteínas pequeñas sin marcar se usan el **TOCSY** (todos los H de un mismo residuo, conectados por J: da el «tipo» de aminoácido) y el **NOESY** (para encadenar cada residuo con el siguiente por los NOEs d<sub>αN</sub>(i,i+1)).

En proteínas marcadas con **¹³C y ¹⁵N** se usan experimentos **triple resonancia** (3D), como el **HNCA**, el **HNCACB** o el **CBCA(CO)NH**: cada amida del HSQC se conecta con los Cα y Cβ de **su residuo y del anterior**. Los δ de Cα y Cβ dicen qué tipo de aminoácido es (por ejemplo, la Gly no tiene Cβ y la Ala tiene un Cβ a ~19 ppm), y así se «camina» por la cadena: es la **asignación secuencial**.

## 10.2 De las restricciones al conjunto de modelos

1. Se recogen las **restricciones**: distancias de los **NOEs** (cientos o miles), **ángulos** φ y ψ (de las J y de los δ de Cα, Cβ, C' y Hα), **puentes de H**, y las **RDCs**.
2. Un programa (CYANA/DYANA, XPLOR-NIH, ARIA) busca, por **dinámica molecular simulada** (*simulated annealing*), estructuras que **cumplan todas las restricciones** sin choques.
3. Se calculan cientos de estructuras y se guardan las **~20 de menor energía** (las que menos violan las restricciones): el **conjunto** (*ensemble*), que se deposita en el PDB.

**El RMSD del conjunto** mide cuánto se parecen entre sí los modelos: es la **precisión** de la estructura (no su exactitud). Un RMSD **< 0,5–1 Å** en la cadena principal indica una zona **bien definida**; las zonas con RMSD alto son o **flexibles** (si el NOE heteronuclear es bajo) o **mal definidas por falta de NOEs**. ⚠️ Esta última distinción es importante y no la explica el profesor con estas palabras: para saber si una zona «abierta» del conjunto se mueve de verdad hay que mirar la relajación.

| RMN frente a rayos X | RMN | Rayos X |
|---|---|---|
| Muestra | Disolución | Cristal |
| Tamaño | < ~30–50 kDa (más con trucos) | Sin límite claro |
| Resultado | **Conjunto** de modelos | Un modelo (+ factores B) |
| Precisión | **RMSD** del conjunto | **Resolución** (Å) |
| Dinámica | **Directa** (relajación, intercambio) | Solo factores B |
| H | Se ven | Casi nunca |

# 11.Proteínas desordenadas y de membrana <span class="nx">· solo leer</span>

Las **proteínas intrínsecamente desordenadas (IDPs)** no tienen una estructura fija. La RMN es de las pocas técnicas que dan información **residuo a residuo**: su HSQC tiene las señales **amontonadas** en 7,8–8,5 ppm, pero **finas** (se mueven mucho, como moléculas pequeñas). Con los δ de Cα y Cβ se ve si tienen **tendencia** a formar hélice en algún tramo (estructura secundaria «residual») y con las **PREs** de una sonda paramagnética se ven contactos **transitorios** de largo alcance. Las **proteínas de membrana** se estudian en **micelas, bicelas o nanodiscos** (como en EX-1), con RMN en disolución o en estado sólido.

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

##### EX-1 · CERT y nanodiscos: unión específica e inespecífica (Enero 2026, pregunta 2, apartados 2.1 y 2.2)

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

> **Respuesta de 10 (2.2).** **No es similar.** Con nanodiscos que contienen **PI4P** (A y B), los residuos con CSP significativo o con señales que desaparecen son **pocos** y están **agrupados** en una región concreta de la superficie del dominio PH (en el bolsillo de unión de fosfoinosítidos: W33, N35, H38, W40, D82 ⚠️, lectura aproximada de la figura): es una **interacción específica** del dominio PH con la cabeza del **PI4P**, en un sitio definido. Con nanodiscos de **solo DMPC** (C y D) los CSP son **pequeños** pero **desaparecen muchas señales repartidas por toda la superficie**: la proteína se asocia a la bicapa de forma **inespecífica** (electrostática e hidrofóbica, con muchas orientaciones posibles), en un intercambio intermedio entre formas libre y unida y con el aumento de tamaño que supone pegarse al nanodisco. Los dos modos son, por tanto: (1) una **interacción inespecífica** con la superficie lipídica, que **acerca** la proteína a la membrana, y (2) una **interacción específica** con el **PI4P**, que da la **selectividad** y la orientación del dominio.

⚠️ Los compañeros (Comp. p. 14–15) dan los dos modos bien; les falta explicar **por qué desaparecen** las señales (intercambio intermedio y τc).

##### EX-2 · RSLex\* con Q7 y CAPS (Enero 2025, pregunta 1, apartados 1.3 y 1.4)

<div class="enun" markdown="1">
En la figura a la derecha se muestran **valoraciones de RSLex\*** —a dos concentraciones diferentes— con **Q7** y medidas mediante RMN. Tras el último punto (rojo) se añade ácido N-ciclohexil-3-aminopropanosulfónico (**CAPS**, espectro gris claro), que es una molécula que se une a Q7 con valores de K<sub>D</sub> menores de 1 mM.

**1.3** Explique brevemente qué tipo de espectro se ha usado, y qué son las señales que en él se observan. **(0,5 puntos)**

**1.4** Explique de forma razonada, pero breve, el comportamiento de las cuatro señales. ¿Por qué se etiquetan sólo dos de ellas? **(0,75 puntos)**
</div>

[[IMG img/emm07/ex7_rsl.jpg 88%]]
<p class="cap">Figura del examen (Enero 2025): detalle del HSQC de RSLex\* a 0,1 y 0,3 mM con 0, 1, 2, 4 y 8 equivalentes de Q7 (negro → rojo) y tras añadir CAPS (gris claro). El eje vertical es δ ¹⁵N (119–120 ppm). La pregunta completa, con el SAXS (1.1–1.2), está en el Tema 4.</p>

> **Respuesta de 10 (1.3).** Es un espectro bidimensional **¹H-¹⁵N HSQC** de la proteína marcada con ¹⁵N: el eje horizontal es el desplazamiento químico del ¹H y el vertical el del ¹⁵N. Cada señal corresponde a un **enlace N–H de amida** de la cadena principal (un residuo cada una; las prolinas no dan señal), detectado gracias al **acoplamiento escalar** ¹H–¹⁵N a través de un enlace. Las dos etiquetadas, **K34\*** y **K79\***, son las amidas de las dos **lisinas dimetiladas**, que son los **sitios de unión del Q7**.

> **Respuesta de 10 (1.4).** Al añadir Q7, las señales de **K34\* y K79\*** se **desplazan de forma gradual** con cada equivalente (flechas), siempre en la misma dirección: es **intercambio rápido** en la escala de la RMN, propio de una unión **débil** (K<sub>D</sub> en el rango µM–mM): el desplazamiento observado es la media ponderada entre la forma libre y la unida. Se mueven porque el Q7 se une a esas lisinas dimetiladas y cambia su entorno. Las **otras dos señales** apenas se mueven: son de residuos **lejos de los sitios** de unión y sirven de control de que la proteína no cambia globalmente. A **0,3 mM** los desplazamientos son mayores y las señales del final de la valoración son más **débiles y anchas**, lo que encaja con que el Q7 **une trímeros entre sí** (complejos más grandes, τc mayor; es lo que muestra el SAXS del apartado 1.2). Al añadir **CAPS**, que se une al Q7 con más afinidad, el CAPS **secuestra el Q7** y las señales **vuelven hacia la posición de la proteína libre**: la unión es **reversible** y se debe al Q7. Solo se etiquetan dos porque son las únicas que **cambian**: los **sitios de unión** (K34\*, la lisina dimetilada original, y K79\*, la nueva lisina de la mutación N79K); las otras dos no aportan información sobre la unión.

⚠️ **Errores de la respuesta «de chat» de los compañeros:** habla de «cuatro **metioninas**» y de un «¹H-¹³C **HMQC**»: es inventado; el eje es ¹⁵N. Y dice que solo se etiquetan dos porque son «las únicas asignadas»: lo importante es que son **los dos sitios de unión del Q7**. ⚠️ Que el CAPS haga volver las señales a la posición libre es mi lectura de la figura (en el original se ven las señales grises claras cerca de las negras).

##### EX-3 · El dominio ARID y el DNA (Diciembre 2019, pregunta 1, 4 puntos)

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

⚠️ Los compañeros proponen «intercambio con deuterio» para confirmar que los extremos son flexibles. Funcionaría de forma indirecta, pero lo **directo** (y lo que cita el enunciado) es el **NOE heteronuclear y la relajación**.

##### EX-4 · PFTMK: el HMQC de los metilos de Ile con dTMP y dGMP (pregunta sin fecha, VIOQUE_5 p. 3, apartado de RMN)

<div class="enun" markdown="1">
(Contexto: la timidilato quinasa de *P. falciparum*, PfTMK, es un **homodímero**; por ITC, el dTMP se une a los dos centros del dímero y el dGMP solo a uno). Se registran entonces experimentos ¹H-¹³C HMQC, en presencia de dTMP y dGMP, del cual se muestra detalle. **Explique razonadamente los resultados, discutiendo brevemente en relación a los modos de unión de los dos ligandos.**
</div>

[[IMG img/emm07/ex7_pftmk.jpg 66%]]
<p class="cap">Figura del examen: detalle del ¹H-¹³C HMQC de los metilos δ de Ile de la PfTMK con dTMP (negro) y con dGMP (rojo). La pregunta completa (SEC, ITC y dinámica) está en los Temas 2, 10 y 8.</p>

> **Respuesta de 10.** El ¹H-¹³C HMQC correlaciona cada ¹H con el ¹³C al que está unido; aquí la proteína tiene marcados los **metilos de las isoleucinas**, que dan señales intensas y finas aunque la proteína sea un dímero de ~25 kDa, y cuyo desplazamiento químico depende de su **entorno**. Con **dTMP** (negro), cada Ile da **una** señal (I11, I198): las dos subunidades del dímero están en el **mismo estado** (los dos centros ocupados, simétrico). Con **dGMP** (rojo) la señal de **I198** está en **otra posición** (0,81 frente a 0,76 ppm de ¹H) y parte de la señal coincide con la del dTMP, y algo parecido pasa con **I11**: cada metilo da **dos señales**, una por subunidad. Es lo esperable si el dímero es **asimétrico**: una subunidad con dGMP y la otra **vacía o en otra conformación** (unión a «medio sitio», como decía la ITC con n ≈ 0,5). Como las Ile **cambian de entorno de forma distinta** con cada ligando, los dos nucleótidos tienen **modos de unión diferentes**: el dTMP ocupa los dos centros de forma equivalente, y el dGMP solo uno, induciendo un cambio que se transmite a la otra subunidad (**cooperatividad negativa**).

⚠️ Mi lectura de los picos dobles es aproximada (figura pequeña). VIOQUE_3 lo lee igual (desdoblamiento de I198 con dGMP). En el banco de otros temas había escrito que «no se ve con claridad un desdoblamiento»: con el recorte nuevo, a más resolución, sí se ve.

⚠️ **Error de los compañeros:** dicen que «el HSQC muestra mayor expresión de los enlaces C–H». El HMQC no mide «expresión»: mide **desplazamientos químicos** (entorno de cada metilo).

##### EX-5 · PriB y el péptido DnaT(63–87) (pregunta sin fecha, Comp. p. 19, apartados i y ii)

<div class="enun" markdown="1">
**2.** En *E. coli* la replicación tras la reparación del daño al DNA se reinicia a través de la ruta dependiente de PriA. En dicha ruta, la acción de PriA, PriB y DnaT sobre el ssDNA conduce a la formación de un complejo DNA-proteína que recluta al complejo de replicación DnaB-DnaC. El Dr. Ueda, en Singapur, decide estudiar la interacción entre PriB y DnaT. DnaT es una proteína ácida de 19,5 kDa y consta de dos dominios unidos por un espaciador. El dominio C-terminal une al ssDNA y entonces forma un multímero. PriB es una proteína básica dimérica de 11,4 kDa que estabiliza el complejo PriA-ssDNA. Para estudiar la interacción diseñan el péptido DnaT (63-87) y valoran con el mismo una muestra de PriB etiquetada con N¹⁵, obteniendo los resultados de la figura.

**i.** Explicar brevemente el experimento y sus fundamentos.

**ii.** ¿Qué se deduce de los resultados en la gráfica?
</div>

[[IMG img/emm07/ex7_prib.jpg 90%]]
<p class="cap">Figura del examen: detalle del ¹⁵N-HSQC de PriB sin (negro) y con (rojo) el péptido DnaT(63–87), y CSP por residuo de PriB. Los apartados iii y iv (RMSF de una dinámica) van en el Tema 8.</p>

> **Respuesta de 10 (i).** Es una **valoración seguida por RMN**: se registra un **¹H-¹⁵N HSQC** de PriB marcada con ¹⁵N sin péptido y tras añadir el péptido DnaT(63–87), que **no está marcado** y por tanto no se ve. El HSQC da un punto por cada N–H de amida de PriB (salvo prolinas), detectado por el **acoplamiento escalar** ¹H–¹⁵N; la posición (desplazamiento químico) depende del **entorno electrónico** de cada amida. Si el péptido se une, los residuos de la **zona de contacto** (y los que cambien de conformación) cambian de entorno y su señal **se mueve**. Cuánto se mueve cada uno se resume en el **CSP**, √(Δδ<sub>H</sub>² + (α·Δδ<sub>N</sub>)²), representado por residuo (derecha).

> **Respuesta de 10 (ii).** Muchas señales se quedan donde estaban (G1, T5, I13…) y otras se **desplazan** (T3, G6, K10, T11, I14…): el péptido **se une** a PriB. Las señales se ven en una posición nueva, sin duplicarse, lo que apunta a **intercambio rápido** (unión débil, típica de un péptido; ⚠️ con dos puntos de la valoración no se puede asegurar). En el CSP, la mayoría de los residuos tienen valores pequeños (< 0,05 ppm), pero hay picos claros alrededor de los residuos **~41–45** y **~61–65** (el máximo, ~0,32 ppm, hacia el 65) y algo hacia el **~110**: son las regiones de PriB que **forman el sitio de unión** del péptido (o cambian al unirlo). Al ser regiones lejanas en la secuencia, probablemente están **juntas en la estructura** del dímero; habría que pintarlas sobre la estructura para comprobar que forman un **parche**. Como PriB es **básica** y el péptido de DnaT es **ácido**, es esperable un componente **electrostático** en la unión. ⚠️ Esto último es deducción mía a partir del enunciado.

⚠️ **Errores de los compañeros (Comp. p. 20):** dicen que el gráfico de CSP es «un HSQC especializado» (no: es un gráfico **derivado** del HSQC), que «cada pico corresponde a un aminoácido excepto el NH de las cadenas laterales» (las cadenas laterales de Asn, Gln y Trp **sí** dan señal) y deducen «la región C-terminal contiene el sitio de reconocimiento», cuando los picos de CSP de PriB están en **41–45 y 61–65**, no en el extremo C.

##### EX-6 · Relajación T₁ y T₂ (1.ª convocatoria 2024, recordada en VIOQUE_2)

<div class="enun" markdown="1">
⚠️ Enunciado reconstruido: los compañeros recuerdan que había que **explicar la relajación T₁ y T₂** en RMN.
</div>

> **Respuesta de 10.** Tras el pulso de radiofrecuencia, la magnetización neta M, que el pulso ha sacado de su posición de equilibrio a lo largo de B₀, vuelve al equilibrio por dos procesos. La **relajación longitudinal o espín-red (T₁)** es la recuperación de la componente **M<sub>z</sub>**: los espines vuelven a poblar los niveles α y β según Boltzmann y ceden la energía absorbida al entorno («red») en forma de calor; M<sub>z</sub>(t) = M₀(1 − e<sup>−t/T₁</sup>). T₁ marca cuánto hay que esperar entre pulsos. La **relajación transversal o espín-espín (T₂)** es la desaparición de la componente **M<sub>xy</sub>**, porque los espines, que el pulso había puesto en fase, se **desfasan** al notar campos locales ligeramente distintos; no hay intercambio de energía con el entorno; M<sub>xy</sub>(t) = M₀ e<sup>−t/T₂</sup>, y siempre T₂ ≤ T₁. Las dos se deben a **campos magnéticos fluctuantes** creados por los núcleos vecinos (interacción dipolar, anisotropía del desplazamiento químico) al **moverse la molécula**, y dependen de su **tiempo de correlación τc**. En macromoléculas, al aumentar el tamaño, τc crece, **T₁ se alarga y T₂ se acorta**. Como la anchura de la señal es Δν½ = 1/(πT₂), las proteínas grandes dan **señales anchas** y solapadas, que es el principal límite de tamaño de la RMN. Medidas residuo a residuo (R₁ = 1/T₁, R₂ = 1/T₂, con el NOE heteronuclear), dan la **dinámica** de la cadena (parámetro de orden S²) y, si R₂ está aumentado, la existencia de **intercambio conformacional** en µs–ms.

⚠️ **Errores de la respuesta de los compañeros:** (1) «T₁ se hace más rápida al aumentar τc»: falso en macromoléculas (T₁ se **alarga**). (2) «La relajación es liberar radiación»: falso, es transferencia de energía al entorno por campos fluctuantes.

##### EX-7 · Intercambio químico (1.ª convocatoria 2024, recordada en VIOQUE_2)

<div class="enun" markdown="1">
⚠️ Enunciado reconstruido: «una frase» sobre el **intercambio químico** en RMN (no recuerdan más).
</div>

> **Respuesta de 10.** Cuando un núcleo **alterna** entre dos entornos A y B (por ejemplo, proteína libre y unida a un ligando, o dos conformaciones) con una constante de intercambio **k**, el espectro depende de cómo es k frente a la diferencia de frecuencias **Δν** entre los dos estados: si **k ≪ Δν** (intercambio **lento**) se ven **dos señales**, una por estado, con intensidades proporcionales a las poblaciones; si **k ≫ Δν** (**rápido**) se ve **una sola señal**, fina, en la **media ponderada** de las dos posiciones, que en una valoración se **desplaza gradualmente** y permite calcular la K<sub>D</sub>; y si **k ≈ Δν** (**intermedio**), las señales se **ensanchan** y pueden **desaparecer**, con una **coalescencia** en k ≈ 2,22·Δν. Así la RMN distingue uniones débiles (rápido) de fuertes (lento) y localiza en el HSQC los residuos afectados, tanto los que se desplazan como los que desaparecen.

# 14.Ejercicios propuestos: papers reales, formato de examen

Cada ejercicio copia la **forma** de las preguntas del profesor, con un paper distinto y sus figuras originales (licencia CC BY). Algunos apartados piden **encontrar errores en el paper**.

##### P1 · Sis1 y el péptido EEVD de la Hsp70 (copia la forma de PriB y de RSLex\*: valoración en el HSQC + CSP)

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

##### P2 · CaBP2: tres regímenes de intercambio en la misma proteína (copia la forma de Enero 2026, 2.1–2.2: parámetros del HSQC y su origen físico)

<div class="enun" markdown="1">
La **CaBP2** es una proteína de unión a Ca²⁺ de la familia de la calmodulina, con cuatro motivos **EF-hand** (EF1–EF4; el EF2 no une Ca²⁺) en dos lóbulos. Para ver en qué orden se llenan los sitios, valoran la proteína marcada con ¹⁵N (CaBP2LΔNH) con Ca²⁺, de 1:0 a 1:20, y siguen el ¹⁵N-¹H HSQC.

**2.1** Explique qué representa el panel A (izquierda) y qué significan las barras amarillas (*missing residues*, residuos que desaparecen a concentraciones bajas de Ca²⁺). **(0,75 puntos)**

**2.2** En el panel B los autores clasifican las glicinas en intercambio **lento, intermedio y rápido**. Explique qué se ve en el espectro en cada caso, usando G96, G175 y G104 del panel C. ¿Qué lóbulo une el Ca²⁺ con más afinidad? **(1,25 puntos)**

**2.3** Interprete el panel D (G175 y G141). **(0,5 puntos)**
</div>

[[IMG img/emm07/p7_cabp_f4.jpg 72%]]
<p class="cap src">Original: Maxeiner et al. (2026) J. Biol. Chem. 302: 113492, fig. 4 (CC BY). A: CSP entre 1:0 y 1:20 (media, negro; media + 1σ, azul), en la estructura a la derecha. B: régimen de intercambio de cada Gly. C: HSQC de la valoración (morado → rojo). D: cortes 1D de G175 (gris) y G141 (negro).</p>

*Paper:* Maxeiner S. et al. (2026) «Molecular basis for a Ca²⁺ binding hierarchy in the EF-hand motifs of CaBP2». *J. Biol. Chem.* 302(10): 113492. DOI 10.1016/j.jbc.2026.113492.

##### P3 · Lisozima I59T: plegada, desplegada y todo a la vez (copia la forma de Diciembre 2019-1: dispersión y extremos desordenados)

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

##### P4 · El dominio I82 de la titina: un conjunto con dos conformaciones (copia la forma de Diciembre 2019-3.3 y de EX-3: relajación y NOE heteronuclear)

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

**1.4. Respuesta de 10:** En un intercambio rápido **puro**, la señal se desplaza pero **no** pierde intensidad. En E muchas señales del sitio caen casi a **0**: para esos residuos el régimen **no** es rápido, sino **intermedio** (su Δν entre libre y unido es mayor). La unión es la misma, pero **cada residuo** tiene su Δν: K32 y G40 están en régimen rápido y los del centro del sitio, en intermedio. Decir sin más que «la unión está en intercambio rápido» es una **simplificación**. ⚠️ Esta «incoherencia» la planteo yo para practicar; el paper no la discute.

###### P2 · CaBP2

**2.1. Respuesta de 10:** El panel A es el **CSP** de cada residuo entre la proteína **sin Ca²⁺ (1:0)** y **saturada (1:20)**, calculado como √(Δδ<sub>H</sub>² + (0,1·Δδ<sub>N</sub>)²); la línea negra es la media y la azul, la media + 1σ. Los residuos por encima de la azul (por ejemplo, R92, G104, A105, R108, K130, A160, G170, E176) son los que más cambian de entorno al unir Ca²⁺: están en los **lazos de los EF1, EF3 y EF4** y en sus hélices (a la derecha, sobre la estructura). Las barras **amarillas** son residuos cuyas señales **desaparecen** a concentraciones **bajas** de Ca²⁺: a mitad de la valoración están en **intercambio intermedio** (o la proteína es una mezcla de estados que se intercambian), sobre todo en el **lóbulo C** (EF3 y EF4). Que desaparezcan también indica que están afectados por la unión.

**2.2. Respuesta de 10:** En intercambio **lento** (verde oscuro, como **G96** del EF1 o G170, G205 y G207 del lóbulo C), la señal libre **pierde intensidad** y aparece otra **en otra posición**, sin puntos intermedios: en el panel C, G96 solo aparece en rojo (con Ca²⁺), lejos de donde estaba. Es propio de una **unión fuerte** (k<sub>off</sub> lento). En intercambio **intermedio** (verde claro, **G175**), la señal se **ensancha** y casi desaparece a mitad de la valoración (amarillo y verde muy débiles) antes de reaparecer. En intercambio **rápido** (verde pálido, **G104**, G111, G129), la señal **se desplaza poco a poco** de morado a rojo: unión **débil** en ese sitio. Como los residuos de los EF3 y EF4 (**lóbulo C**) responden ya a Ca²⁺ bajo y en régimen lento o intermedio, el **lóbulo C une el Ca²⁺ con más afinidad**; en el lóbulo N, el EF1 tiene residuos lentos (G96, G99) y otros rápidos (G104, G111). ⚠️ El orden exacto de llenado de los sitios lo da el paper con más datos (ITC de mutantes, fig. 1).

**2.3. Respuesta de 10:** Son **cortes 1D** (a la δ ¹⁵N de cada pico) a cada relación de Ca²⁺. **G175** (gris) se va **ensanchando y bajando** de 1:0 a 1:2 (intercambio intermedio) y a 1:5–1:20 se convierte en una señal **fina en otra posición**. **G141** (negro, en el EF2, que no une Ca²⁺) apenas cambia hasta 1:2 y **solo crece** a 1:5–1:20: responde **tarde**, cuando ya se han llenado los sitios de alta afinidad, por un cambio conformacional del lóbulo N al ocuparse el EF1 (sitio de menor afinidad). Es la «jerarquía» de unión que da el título del paper.

###### P3 · Lisozima I59T

**3.1. Respuesta de 10:** A **25 °C** las señales están **muy dispersas** (de ~7 a 10,5 ppm de ¹H y de 105 a 130 de ¹⁵N): la proteína está **plegada** (estado **N**). A **45 °C** casi todas se **amontonan entre 7,8 y 8,5 ppm** de ¹H: la proteína está **desplegada** (estado **D**). A **35 °C** se ven **los dos juegos de señales a la vez**, las de N y las de D: hay una **mezcla** de moléculas plegadas y desplegadas que se interconvierten **lentamente** en la escala de la RMN (k ≪ Δν): **intercambio lento**. Las intensidades de cada juego dan la **población** de cada estado.

**3.2. Respuesta de 10:** **R₂ = 1/T₂** es la velocidad de relajación transversal: cuanto más **rígido** y más **lento** gira un N–H, mayor es R₂ (y más ancha su señal). En el estado **N** todos los N–H se mueven con la proteína entera, que gira como un bloque: R₂ ≈ 10 s⁻¹ y **casi constante**. En **D** cada tramo se mueve por su cuenta: los tramos muy **flexibles** dan R₂ bajo (~10–20 s⁻¹) y los tramos que conservan **estructura residual** o forman **agrupamientos hidrofóbicos** transitorios (zonas de ~20–30, 80–90, ~100–125) dan R₂ altos (60–80 s⁻¹), incluso más que en N, por **intercambio conformacional** (R<sub>ex</sub>). El estado desnaturalizado **no es un ovillo al azar**: tiene zonas «pegajosas», que son las que pueden iniciar la **agregación amiloide**.

**3.3. Respuesta de 10:** El CD da una **sola curva**, promedio de toda la proteína (estructura secundaria a 222 nm, entorno de los aromáticos a 270 nm). La RMN da una curva **por residuo** (líneas negras finas): se ve si **todos** los residuos se despliegan a la vez (cooperativo, dos estados) o si algunos se despliegan antes que otros, lo que delata **intermedios**. Aquí casi todas las curvas coinciden con el CD, pero el paper detecta (con CEST) un estado intermedio que el CD no ve.

**3.4. Respuesta de 10:** Cada barra va desde la parte de arriba (45 °C) **hasta la temperatura más baja a la que se detecta el pico desnaturalizado** de ese residuo, por HSQC (rosa) o por CEST (amarillo, más sensible). Es decir, la **altura** de la barra (medida desde arriba) indica **desde qué temperatura** se ve el estado D: los residuos con barras rosas que bajan hasta 5–10 °C (alrededor del 50) tienen señal desnaturalizada **incluso en frío**. La figura es **difícil de leer sin el pie**: el eje y no dice qué se representa (solo «temperatura») y las barras parecen salir de arriba. ⚠️ No es un error de datos, es una representación poco clara: en el examen, explica siempre qué es cada eje.

###### P4 · Titina I82

**4.1. Respuesta de 10:** La figura 1B es la superposición de los **10 mejores modelos** (menor energía, menos violaciones de restricciones) de cada conformero obtenidos por RMN: el **conjunto** (*ensemble*). Donde los modelos coinciden, la estructura está **bien definida**; donde se abren, mal definida. El **RMSD** por residuo (1C) mide cuánto se aparta cada residuo de la media del conjunto: es la **precisión** de la estructura. Es bajo (< 0,5 Å en la cadena principal) en casi todas las hebras y sube en los **extremos** (7–10 y 90–95), en el lazo **C'–D (~45–53)** y en el lazo **E–F (~70)**. Los puntos (todos los átomos pesados) son más altos que las líneas (cadena principal) porque las cadenas laterales expuestas están peor definidas. Un RMSD alto **no** significa siempre flexibilidad: puede ser **falta de restricciones** (pocos NOEs en esa zona). Para saberlo hay que mirar la **relajación** (4.2).

**4.2. Respuesta de 10:** El **NOE heteronuclear** es ≈ 0,8–0,9 en casi todo el dominio (**rígido** en ps–ns), y es **bajo o negativo** en los **extremos (1–8 y 98–102)** y bajo en **~50–53**: esos tramos son **flexibles** en ps–ns. Coincide con **S²** bajo en las mismas zonas y con R₂ bajo (relajan como moléculas pequeñas). R₁ es casi constante (~1,5 s⁻¹) salvo en los extremos (más alto). En los residuos **70–78** (lazo E–F, la zona de las dos conformaciones) **R₂ sube mucho** (hasta ~27 s⁻¹, frente a ~10) y **R<sub>ex</sub>** es de hasta ~22 Hz, pero el NOE heteronuclear y S² son **normales**: no es flexibilidad rápida, sino **intercambio conformacional en la escala de µs–ms** entre las dos conformaciones (IN y OUT). Es la prueba de dinámica de que el «desdoblamiento» del conjunto es real y no un artefacto del cálculo.

**4.3. Respuesta de 10:** (1) **El pie cambia de orden R₁ y R₂**: dice «(B) ¹⁵N R₂. (C) ¹⁵N R₁», pero en la figura el panel **B es R₁** (eje «R₁ / s⁻¹», valores ~1,5 s⁻¹) y el **C es R₂** (eje «R₂ / s⁻¹», valores ~10 s⁻¹). Además, por la física: en una proteína de este tamaño, **R₂ > R₁**, así que el panel con valores de 10 tiene que ser R₂. (2) **El eje y del panel B** tiene las marcas **0, 1, 2, 2, 3, 3**: hay números **repetidos** (probablemente 0,5 en 0,5 redondeado a entero). (3) Detalle menor: el panel E (S<sub>f</sub>²) solo tiene unas pocas barras sin explicar por qué (son los residuos ajustados con el modelo extendido). ⚠️ El error 1 lo he comprobado leyendo los ejes de la figura; el 2 también.
