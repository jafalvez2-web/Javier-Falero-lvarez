<div class="cab" markdown="1">
<div class="t1">Tema 9 : Estabilidad y plegamiento de proteínas</div>
<div class="t2">2º CURSO / PRIMER CUATRIMESTRE</div>
<div class="n">JAVIER FALERO ÁLVAREZ</div>
<div class="g">GRADO EN BIOQUÍMICA · ESTRUCTURA DE MACROMOLÉCULAS</div>
<hr>
</div>

[[TOC]]

<div class="newpage"></div>

<div class="idea" markdown="1">
**En el examen, este tema cae casi siempre como «te doy una curva de desnaturalización o una DSC: ¿qué técnica es, qué Tm o ΔG sale y es válida?»**. Ha salido en Diciembre 2019 (fluorescencia frente a T + DSC + DLS, pregunta entera de 3 puntos), en el ejercicio 7 de VIOQUE_3 (fluorescencia y CD dan Tm distintas), en el colágeno (DSC) y en las preguntas recordadas de 2024 (**DSC** y **orden de contacto**). Lo imprescindible está en los apartados **2, 3, 4 y 8.6**.

La proteína modelo de casi todos los dibujos 3D es el **inhibidor de quimotripsina 2 (CI2, PDB 2CI2)**, la proteína de dos estados que usa el profesor en el análisis Φ. Las cadenas desplegadas e intermedias de los dibujos son **cadenas generadas al azar** (no son estructuras medidas): sirven para ver la idea.
</div>

# 1.Desnaturalización y el experimento de Anfinsen <span class="bx">· base para el examen</span>

Una proteína **plegada** (nativa, **N**) está en equilibrio con su forma **desplegada** (desnaturalizada, **D** o **U**). La desplegada no es una estructura: es un **conjunto enorme de conformaciones** que se interconvierten, sin estructura terciaria y casi sin secundaria. Para estudiar el equilibrio hay que **desplazarlo** hacia D con:

- **Agentes químicos** (codisolventes): **urea** y **cloruro de guanidinio** (GdnHCl, unas 2 veces más potente). Se unen mejor a la forma **desplegada**, que expone mucha más superficie (cadena principal y cadenas laterales), y por eso la favorecen.
- **Temperatura**: al calentar gana el término entrópico (−TΔS) y la proteína se despliega.
- Otros: pH extremo, presión, detergentes.

⚠️ En los apuntes de compañeros (GRAFICOS_EMM, p. 10) pone que «la urea se une a las regiones hidrofóbicas». Es una **simplificación**: la urea interacciona sobre todo con la **cadena principal** (puentes de H con los grupos peptídicos) y con cadenas laterales de todo tipo de la forma desplegada; lo importante es que la D expone **más superficie** que la N.

**El experimento de Anfinsen** (ribonucleasa A, 124 aa, **14 kDa**, **4 puentes disulfuro**). Con **urea 8 M + β-mercaptoetanol** (rompe los S–S) la enzima se despliega y pierde toda la actividad. Si se **quita la urea y después el β-mercaptoetanol**, los S–S se vuelven a formar **bien** y se recupera ~95 % de la actividad. Si se oxida **en urea** (los S–S se forman con la cadena desplegada) se recupera ~1 %: hay **105 formas** de emparejar 8 Cys y solo una es la nativa.

[[IMG img/emm09/c9_anfinsen.jpg 70% fija]]
<p class="cap">Arriba: actividad de la ribonucleasa en cada paso del experimento de Anfinsen (valores aproximados). Abajo, en 3D: la ribonucleasa A (7RSA) con sus 4 puentes disulfuro en dorado, los mismos que se forman bien o mal según el orden en que se quitan la urea y el reductor.</p>

**Conclusión (dogma de Anfinsen):** la **secuencia contiene toda la información** para llegar a la estructura nativa, que es la de **mínima energía libre** (control **termodinámico**). Las chaperonas y las isomerasas aceleran el proceso o evitan la agregación, pero no deciden la estructura.

# 2.Modelos de dos y de tres estados <span class="ex">· ha caído en examen</span>

**Dos estados (N ⇌ D).** Solo se pueblan la forma nativa y la desplegada: el desplegamiento es **cooperativo** (todo o nada). Es lo que hacen casi todas las proteínas **pequeñas, de un dominio y menos de ~100 residuos** (CI2, Sso7d, SH3…).

**Tres estados (N ⇌ I ⇌ D).** Se puebla un **intermediario (I)** en equilibrio. El típico es el **glóbulo fundido** (*molten globule*): compacto, **conserva la estructura secundaria** pero ha perdido el empaquetamiento de las cadenas laterales (la estructura terciaria). Pasa en proteínas **de más de ~100 residuos** o de **varios dominios** (cada dominio puede desplegarse por su cuenta).

[[IMG img/emm09/c9_estados.jpg 70% fija]]
<p class="cap">Arriba a la izquierda: dos estados, fracción nativa frente a urea del silvestre (azul) y de un mutante desestabilizado (rojo, la curva se desplaza a menos urea). A la derecha: poblaciones en tres estados, con el intermediario (naranja) que aparece entre N (verde) y D (rojo). Abajo, en 3D y con los mismos colores: CI2 nativa (verde), un intermediario que solo conserva la hélice (naranja con la hélice en morado) y la cadena desplegada (rojo). ⚠️ CI2 es de dos estados; el intermediario es un dibujo para ver la idea.</p>

**Cómo se sabe si son dos estados (lo que se pregunta):**

1. **Distintas técnicas dan la misma curva.** Si la fluorescencia (terciaria), el CD a 222 nm (secundaria) y cualquier otra sonda dan curvas normalizadas **superpuestas**, con la misma Tm o Cm, solo hay N y D. Si **no coinciden**, hay intermediario (ejercicio 7 de VIOQUE_3, EX-2).
2. **DSC**: en dos estados la entalpía calorimétrica (área del pico) es **igual** a la de van't Hoff (forma del pico). ⚠️ Esto no viene en las diapositivas, pero es el criterio estándar (sale en el propuesto P2).
3. **Cinética**: un diagrama de Chevron en forma de **V** (apartado 8.5).

# 3.Estabilidad en el equilibrio: desnaturalización química y térmica <span class="ex">· ha caído en examen</span>

## 3.1 Qué se mide: fluorescencia y CD

Se añade urea (o se calienta) y se sigue una **señal** que distinga N de D:

- **Fluorescencia del Trp**: en el nativo el Trp suele estar **enterrado** y emite a **~330–335 nm**; desplegado queda **expuesto al agua** y el máximo se desplaza al **rojo (~350–355 nm)**. La intensidad puede **bajar o subir**: depende de qué grupos apagan el Trp en el nativo (en el citocromo c, el **hemo** lo apaga en el nativo y la intensidad **sube** al desplegar). ⚠️ Los apuntes de compañeros dicen que la intensidad «siempre disminuye»: lo fiable es el **desplazamiento de λ<sub>max</sub>**, no el sentido del cambio de intensidad (Tema 3).
- **CD en el UV lejano**: la hélice da mínimos a **208 y 222 nm**; el desplegado, un mínimo hacia **198 nm**. Se sigue la elipticidad a **222 nm**.

[[IMG img/emm09/c9_espectros.jpg 84% fija]]
<p class="cap">Arriba: espectros de emisión del Trp (izquierda) y de CD (centro) de 0 M (azul) a 6 M de urea (rojo). Derecha: las dos señales, normalizadas, coinciden (dos estados). Abajo, en 3D: CI2 nativa (verde) con el Trp24 enterrado (azul) y la cadena desplegada (rojo) con el Trp24 expuesto al agua.</p>

## 3.2 De la señal a K y a ΔG

En la zona de transición, la señal **Y** es la media de la del nativo (**Y<sub>F</sub>** o Y<sub>N</sub>) y la del desplegado (**Y<sub>UF</sub>**), pesadas por sus fracciones. Si α es la fracción desplegada:

**Y = (1 − α)·Y<sub>F</sub> + α·Y<sub>UF</sub> → α = (Y<sub>F</sub> − Y)/(Y<sub>F</sub> − Y<sub>UF</sub>)**

**K<sub>P</sub> = [N]/[D] = (1 − α)/α**  y  **ΔG<sub>P</sub> = −RT·ln K<sub>P</sub>**

La constante de **desplegamiento** es la inversa: **K<sub>D</sub> = [D]/[N] = (Y<sub>F</sub> − Y)/(Y − Y<sub>UF</sub>)** (la fórmula de Diciembre 2019) y **ΔG<sub>D</sub> = −RT·ln K<sub>D</sub> = −ΔG<sub>P</sub>**.

⚠️ **Cuidado con los signos.** La diapositiva define K = [N]/[D] (plegamiento, ΔG<sub>P</sub> < 0 si el nativo es estable), pero en la misma diapositiva rotula «K<sub>D</sub>» la flecha, y más adelante dice «ΔG > 0: nativo estable», que es el ΔG de **desplegar**. En los papers casi siempre se da **ΔG<sub>D</sub>** (de desplegar): **positivo = estable**. En el examen, di siempre cuál usas.

**Las líneas base.** Y<sub>F</sub> e Y<sub>UF</sub> **no son constantes**: cambian con la urea o con la temperatura (la fluorescencia baja al calentar aunque no cambie la estructura). Se ajustan **rectas** a las mesetas de antes y de después de la transición y se **extrapolan** a la zona de transición. Sin mesetas claras **no hay líneas base** y la K no tiene sentido (Diciembre 2019).

[[IMG img/emm09/c9_termica.jpg 70% fija]]
<p class="cap">Arriba a la izquierda: desnaturalización térmica seguida por fluorescencia, con las líneas base del nativo (verde) y del desplegado (rojo), cada una con su pendiente; la Tm es donde K = 1. A la derecha: un ligando que se une al nativo lo estabiliza y desplaza la curva a mayor temperatura (rojo). Abajo, en 3D: la mioglobina (1A6M) con su hemo (rojo), un ligando que la hace más estable que la apomioglobina. ⚠️ El ΔTm del dibujo es ilustrativo.</p>

## 3.3 Desnaturalización química: ΔG en agua, valor m y Cm

Con K solo se puede calcular ΔG en la **zona de transición** (entre ~10 y 90 % desplegado; fuera, el error es enorme). Para saber la estabilidad **sin urea** se usa la **extrapolación lineal**:

**ΔG<sub>D</sub> = ΔG<sub>D</sub><sup>H₂O</sup> − m·[urea]**

- **ΔG<sub>D</sub><sup>H₂O</sup>**: la estabilidad en agua (ordenada en el origen). Valores típicos: **20–60 kJ/mol** a 25 °C. Es **poco**: el equivalente a unos pocos puentes de H.
- **m**: la pendiente (kJ mol⁻¹ M⁻¹). Es **proporcional a la superficie que se expone** al desplegar, que a su vez depende del **tamaño** de la proteína. Un mutante que no cambia la forma del desplegamiento tiene la **misma m**.
- **C<sub>m</sub> = ΔG<sub>D</sub><sup>H₂O</sup>/m**: la concentración de urea a la que la mitad está desplegada (ΔG = 0).

[[IMG img/emm09/c9_dG.jpg 72% fija]]
<p class="cap">Arriba: curva de urea seguida por una señal (izquierda) y ΔG<sub>D</sub> calculado en la zona útil y extrapolado a 0 M (derecha): ΔG<sub>H₂O</sub> ≈ 19 kJ/mol, m ≈ 5,6 kJ mol⁻¹ M⁻¹, C<sub>m</sub> = 3,3 M. Abajo, en 3D: CI2 con las cadenas laterales apolares en naranja, enterradas en el nativo y expuestas en el desplegado. La superficie que se expone es lo que mide m.</p>

**Comparar mutantes.** Lo que se pregunta es **ΔΔG = ΔG<sub>silvestre</sub> − ΔG<sub>mutante</sub>**. Si la m es parecida, lo más fiable es **ΔΔG ≈ ⟨m⟩·ΔC<sub>m</sub>** (la extrapolación a 0 M tiene mucho error). Un mutante que **cambia mucho la m** es sospechoso: o el desplegamiento ya no es de dos estados, o el ajuste está mal (propuesto P1).

## 3.4 Desnaturalización térmica: Tm

Con temperatura, la **Tm** es la temperatura a la que **[N] = [D]** (K = 1, ΔG = 0). Un mutante desestabilizado tiene **menos Tm**; un ligando que se une **al nativo** la **sube**. Requisitos para que la Tm sea **termodinámica**:

1. **Reversible**: al enfriar se recupera la señal del nativo. Si la proteína **agrega** o se modifica químicamente, no hay equilibrio y la Tm es solo **aparente** (depende de la velocidad de calentamiento y de la concentración).
2. **Mesetas** antes y después para trazar las líneas base.
3. Si el sistema es un **oligómero** (como la triple hélice del colágeno), la Tm **depende de la concentración**.

# 4.Calorimetría diferencial de barrido (DSC) <span class="ex">· ha caído en examen</span>

## 4.1 Qué se mide

Dos células, una con la **muestra** y otra con el **tampón** (referencia), se calientan a la misma velocidad. El aparato mide la **potencia extra** que hay que dar a la muestra para que su temperatura suba igual: eso es la **capacidad calorífica de exceso, C<sub>p</sub>** frente a T. Al desplegarse, la proteína **absorbe calor** (rompe interacciones): aparece un **pico endotérmico**.

**De un termograma se sacan cuatro cosas:**

- **T<sub>m</sub>**: el **máximo** del pico (en dos estados).
- **ΔH<sub>cal</sub>**: el **área** bajo el pico (con la línea base restada). Es una medida **directa**, sin modelo.
- **ΔC<sub>p</sub>**: el **salto** entre la línea base de antes (nativo) y la de después (desplegado). Es **positivo**: el desplegado expone grupos apolares que ordenan el agua a su alrededor, y esa agua «absorbe» calor.
- **ΔH<sub>vH</sub>** (van't Hoff): sale de la **forma** del pico (lo estrecho que es). Si **ΔH<sub>cal</sub> = ΔH<sub>vH</sub>**, el despliegue es de **dos estados**. Si ΔH<sub>cal</sub>/ΔH<sub>vH</sub> > 1, hay **intermediarios** (o varios dominios); si < 1, hay **oligómeros** que se despliegan juntos. ⚠️ Esto último no está en las diapositivas.

A partir de Tm, ΔH y ΔC<sub>p</sub> se calcula ΔG a cualquier T (apartado 5), y con la **función de partición** se pueden deconvolucionar picos de varios estados.

[[IMG img/emm09/c9_dsc.jpg 78% fija]]
<p class="cap">Arriba a la izquierda: termograma de dos estados, con T<sub>m</sub> en el máximo, el área (rojo) = ΔH y el salto de línea base = ΔC<sub>p</sub>. A la derecha: la prueba de reversibilidad, volviendo a calentar: si se despliega reversiblemente el pico vuelve a salir (discontinua roja); si agrega, aparece calor desprendido (exotérmico) y en la segunda subida no hay pico (gris). Abajo, en 3D: el agua ordenada (azul claro) alrededor de los grupos apolares expuestos de una cadena desplegada, el origen de ΔC<sub>p</sub> > 0 (izquierda), y un agregado de cadenas desplegadas (derecha).</p>

## 4.2 Errores típicos al leer una DSC

- **«Más área (más ΔH) = más estable».** ⚠️ **Falso** (y está así en una respuesta de compañeros del colágeno). La estabilidad es **ΔG**, no ΔH: **ΔG = ΔH − TΔS**, y ΔH y TΔS son enormes y **se compensan** (apartado 5). Lo que dice directamente «más estable» en una DSC es una **Tm más alta**.
- **Picos hacia abajo** = procesos **exotérmicos**: en una proteína suele ser la **agregación**, no el desplegamiento.
- **Línea base que cae sin parar** a alta T: la proteína **precipita**.
- **Varios picos**: varios dominios que se despliegan por separado, intermediarios o mezcla de especies.
- **No reversible**: la Tm es aparente y ΔG no se puede calcular.

# 5.La curva de estabilidad <span class="bx">· base para el examen</span>

Con la ecuación de Gibbs-Helmholtz y un ΔC<sub>p</sub> constante:

**ΔG<sub>D</sub>(T) = ΔH<sub>m</sub>·(1 − T/T<sub>m</sub>) + ΔC<sub>p</sub>·[(T − T<sub>m</sub>) − T·ln(T/T<sub>m</sub>)]**

La curva es una **parábola invertida**: la proteína solo es estable (ΔG > 0) en una ventana de temperaturas.

- **T<sub>m</sub>**: desnaturalización por **calor** (ΔG = 0 a alta T).
- **T<sub>f</sub>** (o T<sub>c</sub>): desnaturalización por **frío** (ΔG = 0 a baja T, muchas veces por debajo de 0 °C).
- **T<sub>S</sub>**: **máxima estabilidad** (ΔS = 0, el máximo de la parábola).
- **T<sub>H</sub>**: donde ΔH = 0.

[[IMG img/emm09/c9_estab.jpg 92% fija]]
<p class="cap">Izquierda: ΔH, TΔS y ΔG de desplegar frente a T (como en las gráficas de Makhatadze y Privalov): ΔH y TΔS valen cientos de kJ/mol y se compensan; ΔG es la pequeña diferencia. Derecha: la curva de estabilidad de una proteína con T<sub>m</sub> = 65 °C, ΔH<sub>m</sub> = 400 kJ/mol y ΔC<sub>p</sub> = 7 kJ mol⁻¹ K⁻¹: T<sub>S</sub> ≈ 12 °C, T<sub>H</sub> ≈ 8 °C y T<sub>f</sub> ≈ −37 °C; a 25 °C, ΔG ≈ 30 kJ/mol.</p>

**Lo que hay que retener:** ΔG(25 °C) es de solo **20–60 kJ/mol**, la diferencia entre dos números enormes. Por eso **una sola mutación** (un ΔΔG de 5–15 kJ/mol) puede desplegar una proteína, y por eso **ΔH no mide la estabilidad**.

# 6.Qué estabiliza el nativo <span class="nx">· no ha caído</span>

## 6.1 Contribuciones mayoritarias y minoritarias

⚠️ **Falacia de la aditividad** (diapositiva): no se puede sumar «lo que aporta cada interacción», porque cada una cambia el entorno de las demás y porque en el desplegado también se forman interacciones (con el agua). Con esa advertencia, el balance aproximado es:

**ΔG<sub>D</sub> ≈ ΔG<sub>hidrófobo</sub> + ΔG<sub>puentes de H</sub> + ΔG<sub>vdW</sub> − TΔS<sub>conf</sub>**

- **Efecto hidrófobo**: el que más **estabiliza**. Enterrar grupos apolares libera el agua ordenada a su alrededor. Energías de transferencia del orden de **~150 J por Å²** de superficie apolar enterrada (diapositiva).
- **Puentes de H** (distancia D···A de **1,5–3,3 Å** en la diapositiva de Wendler 2010; los fuertes, ~2,8–3,0 Å entre N y O) y **van der Waals** (fuerzas de London, Keesom y Debye; potencial de Lennard-Jones): cada uno aporta poco, pero hay cientos y el empaquetamiento del nativo es casi perfecto.
- **Entropía conformacional**: la que más **desestabiliza**. La cadena desplegada tiene muchísimas conformaciones; el nativo, una.
- **Minoritarias (≲ 10 kJ/mol en total)**: electrostática, **puentes salinos**, interacciones **catión-π** y **π-π** (como en la barnasa, 1A2P), y el **dipolo de la hélice** (Baker 2015): una carga negativa en el extremo N (N-cap) y una positiva en el C la estabilizan.

[[IMG img/emm09/c9_contrib.jpg 74% fija]]
<p class="cap">Arriba: balance de las contribuciones a ΔG de desplegar (positivo = estabiliza el nativo). ⚠️ Barras ilustrativas, del orden de magnitud de la diapositiva; no son medidas de ninguna proteína y no se pueden sumar en sentido estricto. Abajo, en 3D: CI2 con su núcleo hidrófobo (naranja), los puentes de H de la cadena principal (azul claro) y sus puentes salinos (morado).</p>

## 6.2 El agua <span class="nx">· solo leer</span>

La diapositiva repasa los **modelos de agua** (tetraédrica, con puentes de H que se forman y rompen en ps), el mecanismo de **Grotthuss** de transporte del protón y la **tabla de interacciones agua–soluto**. Lo que necesitas es la idea: el agua alrededor de un grupo apolar está **más ordenada**; al enterrar ese grupo se libera (gana entropía), y por eso el efecto hidrófobo es **entrópico** a temperatura ambiente.

# 7.Cómo se pliega: Levinthal y los mecanismos <span class="bx">· base para el examen</span>

**La paradoja de Levinthal.** Si cada residuo tuviera solo unas pocas conformaciones (pongamos 10) y la proteína las probara **todas al azar** a 10⁻¹³ s cada una, una de **100 residuos** tardaría 10¹⁰⁰ × 10⁻¹³ = **10⁸⁷ s**, muchísimo más que la edad del universo (~10¹⁷ s). Las proteínas se pliegan en **µs–s**. Conclusión: **no buscan al azar**: hay **caminos** que llevan al nativo.

⚠️ La diapositiva dice «10⁷⁷ años para una proteína de **100 kDa**», pero el razonamiento se hace con **100 residuos** (unos 11 kDa); el número exacto depende de cuántas conformaciones se asignan a cada residuo.

**Mecanismos propuestos:**

- **Bastidor** (*framework*): primero se forma la **estructura secundaria** local (hélices, horquillas) y después se ensambla.
- **Colapso hidrofóbico**: primero la cadena se **compacta** (glóbulo fundido) para enterrar lo apolar, y dentro se forma la secundaria.
- **Nucleación-condensación** (el que mejor explica las proteínas de dos estados como CI2): se forma un **núcleo** pequeño, con algo de secundaria y algo de contactos de largo alcance **a la vez**, y el resto «condensa» alrededor.

[[IMG img/emm09/c9_mecan.jpg 92% fija]]
<p class="cap">Izquierda: los tres mecanismos como caminos en un plano «estructura secundaria frente a compactación»: bastidor (rojo, primero secundaria), colapso hidrofóbico (naranja, primero compactación) y nucleación-condensación (verde, las dos a la vez). Derecha, en 3D: CI2 con la hélice (rojo), que forma el núcleo junto con el colapso, y las hebras β (azul claro), que condensan alrededor.</p>

# 8.Cinética de plegamiento <span class="ex">· ha caído en examen</span>

## 8.1 Medir reacciones rápidas

El plegamiento de una proteína pequeña tarda **ms o menos**: no da tiempo a mezclar a mano. Técnicas (diapositiva):

- **Flujo detenido** (*stopped-flow*): dos jeringas mezclan en ~1 ms la proteína desplegada (en urea) con tampón (o la nativa con urea); el flujo se **para** y se sigue la señal (fluorescencia, CD) en la cubeta. Tiempo muerto ~**ms**.
- **Flujo continuo**: la mezcla fluye por un tubo y cada distancia es un tiempo. Tiempo muerto ~**µs**.
- **Salto de presión**: ~**ms**.
- **Salto de temperatura** (*T-jump*, con un láser que calienta en ns): ~**ns**.

La señal sigue una exponencial **Y(t) = Y<sub>∞</sub> + A·e<sup>−k<sub>obs</sub>·t</sup>**, de la que se saca **k<sub>obs</sub>**. En dos estados, **k<sub>obs</sub> = k<sub>P</sub> + k<sub>D</sub>** (la suma de plegamiento y desplegamiento, siempre, sea cual sea la dirección en que se mezcle).

## 8.2 Eyring y el estado de transición

**ln k<sub>P</sub> = λ − ΔG<sub>P</sub><sup>‡</sup>/RT** (λ incluye el factor preexponencial). El **estado de transición (ET‡)** es la configuración de máxima energía en el camino D → N. Por el postulado de **Hammond**, el ET se parece más al estado del que está más cerca en energía.

## 8.3 βT (o α de Tanford): dónde está el estado de transición

El ET expone **una parte** de la superficie que expone el desplegado. Esa fracción es:

**β<sub>T</sub> = m<sub>P</sub><sup>‡</sup>/(m<sub>P</sub><sup>‡</sup> − m<sub>D</sub><sup>‡</sup>) = m<sub>P</sub><sup>‡</sup>/m**

con m<sub>P</sub><sup>‡</sup> y m<sub>D</sub><sup>‡</sup> las pendientes de las dos ramas del Chevron (de signos opuestos). **β<sub>T</sub> ≈ 0**: ET parecido al desplegado; **β<sub>T</sub> ≈ 1**: parecido al nativo (compacto). En la mayoría de proteínas sale **0,6–0,9**: el ET ya es bastante compacto.

[[IMG img/emm09/c9_energia.jpg 82% fija]]
<p class="cap">Izquierda: diagrama de energía libre del plegamiento, con la barrera de plegamiento (ΔG<sub>P</sub><sup>‡</sup>, azul), la de desplegamiento (ΔG<sub>D</sub><sup>‡</sup>, rojo) y la estabilidad (ΔG<sub>P</sub>, verde). Derecha: perfiles con el ET cerca del desplegado (β<sub>T</sub> ≈ 0,2, rojo), en medio (negro) o cerca del nativo (β<sub>T</sub> ≈ 0,8, azul).</p>

## 8.4 El diagrama de Chevron

Se mide k<sub>obs</sub> a **muchas concentraciones de urea** (plegando a poca urea, desplegando a mucha) y se representa **ln k<sub>obs</sub> frente a [urea]**:

- **Rama izquierda** (poca urea): domina **k<sub>P</sub>**, que **baja** al subir la urea (ln k<sub>P</sub> = ln k<sub>P</sub><sup>H₂O</sup> − m<sub>P</sub><sup>‡</sup>[urea]/RT).
- **Rama derecha** (mucha urea): domina **k<sub>D</sub>**, que **sube** con la urea.
- **Mínimo**: en la **C<sub>m</sub>** (k<sub>P</sub> = k<sub>D</sub>, K = 1). Debe coincidir con la C<sub>m</sub> del equilibrio.
- **Dos estados**: forma de **V** con dos ramas rectas. Además, **K = k<sub>P</sub>/k<sub>D</sub>** calculada con las cinéticas da la misma ΔG que el equilibrio, y m = m<sub>P</sub><sup>‡</sup> − m<sub>D</sub><sup>‡</sup>.
- **Tres estados**: la rama de plegamiento se **curva** a poca urea (***roll-over***): se forma rápido un **intermediario** que se acumula y frena el plegamiento (Brockwell y Radford 2007).

[[IMG img/emm09/c9_chevron.jpg 98% fija]]
<p class="cap">Izquierda: trazas de replegamiento en flujo detenido a distinta urea final: cuanta más urea, más lento. Centro: Chevron de dos estados (forma de V), con la rama de plegamiento (azul), la de desplegamiento (rojo) y el mínimo en la C<sub>m</sub>. Derecha: Chevron de tres estados, con la curvatura (roll-over) de la rama de plegamiento.</p>

**Resumen de la cinética (diapositiva):** la cinética da **k<sub>P</sub>, k<sub>D</sub>, ΔG<sup>‡</sup>, β<sub>T</sub>** y, midiendo a varias T, **ΔC<sub>p</sub><sup>‡</sup>** (también da β<sub>T</sub>: qué fracción del ΔC<sub>p</sub> ya tiene el ET). Para saber si hay **estructura secundaria** en el ET o en un intermediario hay que medir con **CD**, no solo con fluorescencia.

## 8.5 Qué decide la velocidad

Datos de proteínas de dos estados (diapositiva):

- Suelen ser de **menos de ~100 residuos** (⚠️ la diapositiva pone «PM < 100 kDa»; debería ser **100 residuos**, ~11 kDa).
- Las **prolinas** (isomerización cis/trans, lenta) y los **disulfuros** complican la cinética.
- **No hay correlación** entre el contenido de estructura secundaria y k<sub>P</sub> o β<sub>T</sub>.
- **Sí la hay con la topología**: el **orden de contacto**.

## 8.6 Orden de contacto y velocidad de plegamiento <span class="ex">· ha caído en examen</span>

El **orden de contacto relativo** (Plaxco, Simons y Baker 1998; diapositiva de Jackson 1998) mide **lo lejos en la secuencia** que están, en promedio, los residuos que se tocan en el nativo:

**RCO = (1/(L·N))·Σ ΔS<sub>ij</sub>**

con N el número de contactos, ΔS<sub>ij</sub> = |i − j| la separación en secuencia de cada par en contacto y L la longitud de la proteína.

- **RCO bajo**: casi todos los contactos son **locales** (i con i+3, i+4: **hélices**). El núcleo se forma con poca pérdida de entropía → **plegamiento rápido**.
- **RCO alto**: muchos contactos entre residuos **lejanos** en secuencia (**láminas β** con hebras alejadas). Para formarlos hay que fijar un lazo largo (mucha entropía que pagar) → **plegamiento lento**.

Por eso las proteínas **todo α** se pliegan, en general, más rápido que las **todo β**, con independencia del tamaño. ⚠️ La diapositiva lo define como «razón entre contactos locales y de largo alcance»: no es eso exactamente, es la **separación media en secuencia** de los contactos dividida por L, aunque la idea (más contactos lejanos → más lento) es la misma.

[[IMG img/emm09/c9_co.jpg 74% fija]]
<p class="cap">Arriba: ln k<sub>f</sub> frente al orden de contacto relativo de 16 proteínas de dos estados. El RCO lo he calculado yo sobre cada PDB (contactos entre átomos pesados a < 6 Å); las k<sub>f</sub> son aproximadas, de la bibliografía. r = −0,84. Abajo, en 3D: los contactos entre Cα del λ-represor (todo α, RCO bajo), casi todos locales (azul), y de un dominio Fn3 de la tenascina (todo β, RCO alto), casi todos lejanos en secuencia (rojo).</p>

# 9.Análisis Φ: la estructura del estado de transición <span class="bx">· base para el examen</span>

El ET no se puede «ver» (dura ps), pero se puede saber **qué partes ya están formadas** en él con **mutagénesis**: se cambia un residuo (normalmente por Ala, quitando contactos sin cambiar la cadena principal) y se mide cómo cambian el equilibrio y la cinética.

**Φ = ΔΔG<sub>P</sub><sup>‡</sup>/ΔΔG<sub>P</sub>**

(el cambio de la barrera de plegamiento dividido entre el cambio de estabilidad)

- **Φ = 0**: la mutación desestabiliza el nativo pero **no el ET** → en el ET esa zona **aún no está formada** (está como en el desplegado). Solo cambia k<sub>D</sub>.
- **Φ = 1**: desestabiliza **igual** el ET que el nativo → en el ET esa zona **ya está formada** como en el nativo. Solo cambia k<sub>P</sub>.
- **Φ intermedio**: formada **a medias** (o mezcla de caminos).

**CI2** (Fersht; ~150 mutaciones): Φ de **0,6–0,8** en el **N-cap de la hélice** y de **0,2–0,5** en el resto del núcleo y en las hebras: **no hay** una parte totalmente formada y otra nada formada, sino un **núcleo difuso** con la hélice algo más formada. Es la prueba del mecanismo de **nucleación-condensación**.

[[IMG img/emm09/c9_phi.jpg 66% fija]]
<p class="cap">Arriba a la izquierda: qué significa Φ = 0 y Φ = 1 en el diagrama de energía (negro, silvestre; rojo, mutante). A la derecha: perfil de Φ por residuo en CI2, con la hélice (barra roja) y las hebras (azul claro). ⚠️ Valores ilustrativos que siguen el patrón de la diapositiva (N-cap 0,6–0,8, núcleo 0,2–0,5), no los de cada mutante publicado. Abajo, en 3D: CI2 coloreada y engrosada según Φ (rojo alto, azul bajo).</p>

**Condiciones para que Φ valga** (⚠️ no están en la diapositiva, pero salen en el propuesto P4): ΔΔG<sub>P</sub> tiene que ser **grande** (más de ~2–4 kJ/mol; si no, Φ es un cociente de dos números pequeños con mucho error), la mutación **no** debe cambiar la estructura del nativo ni el camino, y conviene que sea **conservativa** (las Gly → Ala, por ejemplo, cambian la **cadena principal** y dan Φ engañosos).

# 10.Intercambio hidrógeno/deuterio <span class="bx">· base para el examen</span>

## 10.1 El modelo

Los H de las **amidas** de la cadena principal se intercambian con el disolvente. En D₂O, cada N–H pasa a N–D, que **no se ve** en un HSQC ¹H-¹⁵N (Tema 7). Una amida **expuesta** se intercambia en segundos o minutos; una con **puente de H en una hélice o lámina**, enterrada, puede tardar **días**, porque solo se intercambia cuando la proteína **se abre** localmente:

**N–H (cerrado) ⇌ N–H (abierto) → N–D**, con k<sub>op</sub>, k<sub>cl</sub> y la velocidad química **k<sub>int</sub>**

**k<sub>ex</sub> = k<sub>op</sub>·k<sub>int</sub>/(k<sub>cl</sub> + k<sub>int</sub>)**

- **EX1** (k<sub>int</sub> ≫ k<sub>cl</sub>): cada apertura acaba en intercambio, **k<sub>ex</sub> = k<sub>op</sub>** → mide la **velocidad de apertura**.
- **EX2** (k<sub>cl</sub> ≫ k<sub>int</sub>, lo normal a pH neutro): **k<sub>ex</sub> = K<sub>op</sub>·k<sub>int</sub>** → mide el **equilibrio** de apertura. **Factor de protección FP = k<sub>int</sub>/k<sub>ex</sub> = 1/K<sub>op</sub>** y **ΔG<sub>op</sub> = RT·ln FP**: las amidas más protegidas solo se abren cuando se **despliega toda la proteína**, y su ΔG<sub>op</sub> es ≈ ΔG<sub>D</sub>.

## 10.2 Cómo se mide

- **HSQC en D₂O a distintos tiempos** (Andrec 1995: 9, 63 y 133 min): las señales se van apagando; la velocidad de cada una da su k<sub>ex</sub>. También al revés: proteína **deuterada en H₂O** (Mustafi 2013).
- **Método de competición** (Karsisiotis 2016): para intercambios rápidos. Según log FP, la amida es **rápida (< 1)**, **intermedia (1–2)** o **lenta (> 2)**.
- **Pulso de marca** (*pulse labeling*, Englander 2000): se deja plegar en D₂O un tiempo t<sub>f</sub> (stopped-flow), se da un **pulso** corto a pH alto en H₂O (las amidas aún no protegidas se marcan con H) y se apaga bajando el pH; después se mide por RMN qué amidas tienen H. Así se ve **en qué orden** se protege cada zona durante el plegamiento. En la **apomioglobina** (Li y Woodward 1999), las hélices **A, G y H** se protegen en los primeros ms (intermediario), y el resto después.

[[IMG img/emm09/c9_hdx.jpg 90% fija]]
<p class="cap">Arriba: decaimiento de la señal de tres tipos de amida en D₂O (izquierda); log FP estimado para cada residuo de CI2 (centro; ⚠️ calculado por mí a partir de los puentes de H del cristal y de la superficie expuesta, no medido), con los más protegidos en la hélice y en las hebras; y pulso de marca de una proteína de tres estados (derecha): la hélice se protege antes que las hebras. Abajo, en 3D: las amidas de CI2 coloreadas por protección (rojo lenta, naranja intermedia, azul claro rápida) y la apomioglobina con las hélices A, G y H (rojo), que se protegen primero, la B (naranja) y el resto (gris).</p>

# 11.El paisaje energético y la simulación <span class="nx">· solo leer</span>

La visión moderna (Dill y Chan) sustituye el «camino» por un **embudo de energía**: arriba, la anchura es la **entropía** (muchísimas conformaciones desplegadas); abajo, el nativo. Cada molécula baja por **su** camino.

- **Embudo liso**: dos estados, plegamiento rápido.
- **Embudo rugoso**: hay **mínimos locales** (intermediarios, **trampas cinéticas**: estructuras mal plegadas de las que cuesta salir).

[[IMG img/emm09/c9_paisaje.jpg 92% fija]]
<p class="cap">Izquierda: tiempo de una búsqueda al azar frente al número de residuos (la paradoja de Levinthal) comparado con el tiempo real de plegamiento. Centro y derecha: embudo liso (dos estados) y rugoso, con trampas cinéticas.</p>

La diapositiva muestra también la primera **simulación de dinámica molecular** de un plegamiento: el **subdominio de la villina** (36 residuos; Duan y Kollman 1998), siguiendo el **radio de giro** frente al tiempo (1 µs de simulación). Hoy se simulan plegamientos de proteínas pequeñas de µs a ms (Tema 8).

# 12.Resumen del tema <span class="bx">· base para el examen</span>

| Concepto | Lo que hay que saber |
|---|---|
| **Anfinsen** | la secuencia determina la estructura; el nativo es el mínimo de energía libre |
| **Dos estados** | N ⇌ D, cooperativo; todas las técnicas coinciden; ΔH<sub>cal</sub> = ΔH<sub>vH</sub>; Chevron en V |
| **Tres estados** | intermediario (glóbulo fundido: secundaria sí, terciaria no); las técnicas no coinciden |
| **Señales** | Trp: λ<sub>max</sub> 330–335 → ~350 nm; CD a 222 nm (hélice) |
| **K y ΔG** | K<sub>D</sub> = (Y<sub>F</sub> − Y)/(Y − Y<sub>UF</sub>); ΔG = −RT ln K; líneas base con pendiente |
| **Extrapolación lineal** | ΔG<sub>D</sub> = ΔG<sub>D</sub><sup>H₂O</sup> − m[urea]; C<sub>m</sub> = ΔG/m; m ∝ superficie expuesta |
| **Tm** | K = 1; válida solo si es reversible y hay mesetas |
| **DSC** | máximo = T<sub>m</sub>; área = ΔH; salto de línea base = ΔC<sub>p</sub> > 0; exotérmico = agregación |
| **Estabilidad** | ΔG(25 °C) = 20–60 kJ/mol; ΔH ≠ estabilidad; frío y calor desnaturalizan |
| **Contribuciones** | efecto hidrófobo, puentes de H y vdW frente a la entropía conformacional |
| **Levinthal** | la búsqueda no es al azar; bastidor, colapso, nucleación-condensación |
| **Cinética** | k<sub>obs</sub> = k<sub>P</sub> + k<sub>D</sub>; Chevron; β<sub>T</sub> = m<sub>P</sub><sup>‡</sup>/m |
| **Orden de contacto** | más contactos lejanos en secuencia (β) → plegamiento más lento |
| **Φ** | ΔΔG<sup>‡</sup>/ΔΔG; 0 no formado en el ET, 1 formado |
| **H/D** | EX2: k<sub>ex</sub> = K<sub>op</sub>·k<sub>int</sub>; FP = 1/K<sub>op</sub>; pulso de marca = orden de protección |

# 13.Ejercicios de examen resueltos

Solo los **apartados de plegamiento y estabilidad** de cada pregunta; el resto está en su tema.

##### EX-1 · Fluorescencia, DSC y DLS de un dominio de membrana (Diciembre 2019, pregunta 2)

<div class="enun" markdown="1">
**2.** Un grupo de científicos holandeses quiere estudiar la **oligomerización** de proteína de **40 kDa** que contiene un dominio N-terminal α/β seguido de **dos hélices de transmembrana separadas por 17 residuos** y, finalmente, un segmento C-terminal intrínsecamente desordenado que, según algunos autores, interacciona con el dominio C-terminal. Atendiendo a análisis previos de mutagénesis dirigida, en los que las mutaciones que afectan a la oligomerización se encuentran en el dominio N-terminal, deciden hacer una construcción del mismo eliminando por deleción génica el resto del gen.

Hacen entonces un análisis de estabilidad mediante midiendo la fluorescencia de la proteína a 345 nm, con el resultado que se muestra a la derecha e incluyendo el valor de T<sub>m</sub> que obtienen con la siguiente fórmula para la constante del equilibrio del plegamiento:

**K = (Y<sub>F</sub> − Y) / (Y − Y<sub>UF</sub>)**

Donde Y<sub>F</sub> es la fluorescencia de la forma plegada cuyo valor asumen el extrapolado a 280 K e Y<sub>UF</sub> sería la correspondiente a la forma desplegada, asignándosele un valor extrapolado a 380 K.

Hacen entonces un análisis mediante calorimetría diferencial de barrido (**DSC**), con el resultado de la derecha. Cuando miden la disolución de la proteína por dispersión dinámica de luz (**DLS**) tras los experimentos anteriores, el diámetro promedio de las partículas es superior a **1 µm**.

Explique, de forma breve y razonada, a qué se debe la aparente discrepancia de los resultados obtenidos mediante las dos técnicas, indicando si alguno(s) de los distintos valores de T<sub>m</sub> sería correcto. *(3,0 puntos)*
</div>

[[IMG img/emm02/ex_dic19_fluo.jpg 48%]]
<p class="cap">Fluorescencia a 345 nm frente a T, redibujada del examen (valores aproximados).</p>

[[IMG img/emm02/ex_dic19_dsc.jpg 48%]]
<p class="cap">DSC redibujada del examen (valores aproximados).</p>

[[IMG img/emm09/c9_dic19.jpg 80%]]
<p class="cap">Lo que se esperaría si el despliegue fuera reversible y de dos estados (verde) frente a lo que da el examen (rojo): en fluorescencia, una sigmoide con mesetas frente a una bajada casi recta; en DSC, un pico endotérmico frente a señales pequeñas, una exotérmica, y una línea base que cae.</p>

**Cómo se razona (con lo de este tema):**

1. **La fórmula exige dos estados y equilibrio.** K = (Y<sub>F</sub> − Y)/(Y − Y<sub>UF</sub>) es la constante de **desplegamiento** de un modelo **N ⇌ D reversible** (apartado 3.2). ⚠️ El enunciado la llama «del plegamiento», pero tal como está escrita es [D]/[N].
2. **Las líneas base están mal puestas.** No hay mesetas: Y<sub>F</sub> e Y<sub>UF</sub> son los extremos de una **recta** extrapolada a 280 y 380 K. Con eso, la «Tm» es simplemente el punto medio de una bajada casi lineal (y en la figura la flecha apunta a ~320 K, no a 347,1 K: ⚠️ posible error del enunciado).
3. **La DSC tampoco es de dos estados**: varias señales pequeñas (Tm1 ≈ 282, Tm2 ≈ 323, Tm3 ≈ 338 K), una **exotérmica** y una línea base que **cae** (precipitación).
4. **El DLS lo explica**: partículas de más de 1 µm = **agregados**. El proceso es **irreversible**: no hay equilibrio, no se puede definir ΔG ni Tm termodinámica.

> **Respuesta de 10.** La fórmula usada supone un desplegamiento **reversible de dos estados** (N ⇌ D) y unas **líneas base** bien definidas para la forma plegada y la desplegada. Ninguna de las dos condiciones se cumple. La fluorescencia no muestra una transición sigmoide con mesetas, sino una **bajada casi lineal** (apagamiento térmico y pérdida de proteína soluble), así que Y<sub>F</sub> e Y<sub>UF</sub> extrapoladas a 280 y 380 K no son las señales de N y D y la T<sub>m</sub> de 347,1 K no tiene significado (además, el punto medio de la curva está hacia 320 K). La **DSC** no da un pico endotérmico único, sino varias señales pequeñas, una **exotérmica**, y una línea base que cae a alta temperatura: típico de **agregación y precipitación**. El **DLS** lo confirma: tras calentar hay partículas de **más de 1 µm**, agregados de un dominio aislado que, al perder las hélices transmembrana y el segmento C-terminal, probablemente expone zonas hidrofóbicas. La discrepancia se debe a que el proceso es **irreversible**: las dos técnicas miden fenómenos distintos (cambio de entorno del Trp y calor de procesos que incluyen la agregación) y **ningún valor de T<sub>m</sub> es correcto** como parámetro termodinámico; como mucho son temperaturas **aparentes**. Habría que buscar condiciones en las que el despliegue sea reversible (comprobarlo enfriando y volviendo a medir: un segundo barrido de DSC con el mismo pico), sin agregados por DLS antes y después.

⚠️ La respuesta de compañeros (Comp. p. 8) dice que «los Tm correctos son los del DSC». No: la DSC **también** está afectada por la agregación (señal exotérmica y línea base que cae) y una DSC irreversible no da Tm termodinámicas.

##### EX-2 · Fluorescencia y CD dan Tm distintas (ejercicio 7 de VIOQUE_3, pregunta recordada)

<div class="enun" markdown="1">
**Lo que se recuerda del enunciado:** «Hago un experimento de fluorimetría. Representamos los datos de fluorimetría, mido la intensidad de fluorescencia. Hago una curva. Hago una medida de dicroísmo circular (estructura secundaria) y obtengo una curva desplazada a la anterior. Para cada curva obtengo una Tm diferente. ¿Qué puede haber pasado?»
</div>

[[IMG img/emm09/c9_tmdist.jpg 72%]]
<p class="cap">Arriba: fracción que ha cambiado según la fluorescencia (azul, estructura terciaria, T<sub>m</sub> ≈ 53 °C) y según el CD a 222 nm (morado, secundaria, T<sub>m</sub> ≈ 73 °C); a la derecha, las poblaciones de N, I y D que darían esas dos curvas. Abajo, en 3D: N (verde), el intermediario que conserva la hélice (naranja/morado) y D (rojo). ⚠️ Esquema: no tenemos la figura del examen.</p>

> **Respuesta de 10.** Cada técnica ve una cosa: la **fluorescencia del Trp**, el entorno de los Trp (**estructura terciaria**); el **CD a 222 nm**, las hélices (**estructura secundaria**). En un desplegamiento **de dos estados** las dos se pierden a la vez y las curvas normalizadas **coinciden** (misma T<sub>m</sub>). Si no coinciden, el desplegamiento **no es de dos estados**: se puebla un **intermediario** entre las dos T<sub>m</sub>. Si la fluorescencia cambia antes, el intermediario ha perdido la terciaria pero conserva la secundaria: un **glóbulo fundido** (N ⇌ I ⇌ D). Lo típico es que ocurra en proteínas de más de ~100 residuos o con varios dominios. Antes de concluirlo descartaría artefactos: misma concentración, misma velocidad de calentamiento, curvas normalizadas con sus líneas base, y desplegamiento **reversible y sin agregación**. Lo confirmaría con **DSC** (ΔH<sub>cal</sub>/ΔH<sub>vH</sub> > 1 o dos picos), con la sonda **ANS** (se une al glóbulo fundido) o con un **Chevron** con roll-over.

⚠️ La respuesta de compañeros dice que «al desplegarse el Trp queda expuesto y la fluorescencia **disminuye**». No siempre: puede **aumentar** (si en el nativo lo apagaba un grupo cercano, como el hemo del citocromo c). Lo fiable es el **desplazamiento al rojo** de λ<sub>max</sub>.

##### EX-3 · Péptidos de colágeno: DSC (ejercicio 14 de VIOQUE_3, apartado d)

<div class="enun" markdown="1">
El colágeno es el componente estructural más importante de la matriz extracelular. Dicha proteína presenta una triple hélice formada por tres cadenas polipeptídicas superenrolladas de largas repeticiones (G-X-Y). El equipo de Li y colaboradores han caracterizado distintos péptidos colágenomiméticos (CMPs) con permutaciones de la secuencia desde el punto de vista estructural.

**d)** En una última comparación entre las distintas construcciones, hicieron el experimento que se muestra —con línea base sustraída— a la derecha. Indique qué técnica se ha utilizado, y qué información se obtiene de ella. **(1 punto)**
</div>

[[IMG img/emm01/ex_col_dsc.jpg 46%]]
<p class="cap">Figura del apartado d, en esquema aproximado (la foto del examen no se lee bien): termogramas de DSC con la línea base restada.</p>

[[IMG img/emm09/c9_col.jpg 62%]]
<p class="cap">En 3D: la triple hélice de un péptido de colágeno (1BKV), con sus tres cadenas (rojo, azul y verde) y las Gly del eje en gris. El pico de la DSC es la separación de las tres cadenas.</p>

> **Respuesta de 10 (d).** Es **calorimetría diferencial de barrido (DSC)**: se calienta la disolución del péptido y la de referencia (tampón) a la misma velocidad, y se mide la **capacidad calorífica de exceso (C<sub>p</sub>)** frente a la temperatura. Con la línea base restada, cada **pico endotérmico** corresponde a la transición de **triple hélice a cadenas sueltas**, que absorbe calor porque se rompen los puentes de H entre cadenas (Gly N–H···O=C) y el agua ordenada. Del termograma se obtiene: la **T<sub>m</sub>** (el máximo del pico), la **entalpía de la transición, ΔH<sub>cal</sub>** (el área bajo el pico) y, si hay salto de línea base, el **ΔC<sub>p</sub>**. Comparando las construcciones, la de **mayor T<sub>m</sub>** forma la triple hélice **más estable**; una transición más estrecha indica más cooperatividad. Para que sean parámetros termodinámicos, la transición debe ser **reversible** (repetir el barrido), y como es la asociación de **tres cadenas**, la T<sub>m</sub> depende de la **concentración** de péptido: hay que comparar a la misma concentración.

⚠️ En el material de compañeros se dice que «**mayor entalpía, mayor estabilidad**». No: ΔH no mide la estabilidad (apartado 4.2), porque se compensa con TΔS. Lo que compara la estabilidad es la **T<sub>m</sub>** (o ΔG calculada con T<sub>m</sub>, ΔH y ΔC<sub>p</sub>).

##### EX-4 · Orden de contacto y velocidad de plegamiento (2024, pregunta recordada)

<div class="enun" markdown="1">
**Lo que se recuerda del enunciado:** «Orden de contacto y velocidad de plegamiento.» (No tenemos el texto exacto: probablemente pedía definirlo y relacionarlo con la velocidad de plegamiento.)
</div>

> **Respuesta de 10.** El **orden de contacto relativo** (RCO) mide la **separación media en la secuencia** de los residuos que están en contacto en la estructura nativa, dividida por la longitud: **RCO = (1/(L·N))·Σ|i − j|**, sumando sobre los N pares de residuos en contacto. Una proteína con RCO **bajo** tiene sobre todo contactos **locales** (residuos cercanos en secuencia, como los i, i+4 de una **hélice α**); una con RCO **alto** tiene muchos contactos entre residuos **lejanos** en secuencia (hebras de una **lámina β** separadas por lazos largos). En proteínas pequeñas de dos estados, el **logaritmo de la constante de plegamiento** (ln k<sub>P</sub>) **disminuye linealmente** al aumentar el RCO (Plaxco, Simons y Baker 1998), y esta correlación es mucho mejor que con el tamaño o con el contenido de estructura secundaria: las proteínas **todo α** se pliegan más rápido (hasta µs) que las **todo β** (ms–s). La razón es **entrópica**: para formar un contacto entre residuos lejanos hay que fijar todo el tramo de cadena que hay entre ellos, y eso cuesta más entropía en el estado de transición; con contactos locales, el núcleo de plegamiento se forma con menos coste. Indica que la **topología del nativo** determina en buena parte la velocidad, y apoya que el estado de transición tiene una topología parecida a la del nativo.

[[IMG img/emm09/c9_co.jpg 58%]]
<p class="cap">La misma figura del apartado 8.6, para dibujarla en la respuesta: ln k<sub>f</sub> frente al RCO y los contactos locales (azul) y lejanos (rojo) en una proteína todo α y en una todo β.</p>

##### EX-5 · DSC (2024, recordada) y DSC de los cucurbiturilos (ejercicio 9 de VIOQUE_3)

<div class="enun" markdown="1">
**Lo que se recuerda:** 2024: «DSC», sin más detalle. VIOQUE_3, ej. 9: «5 técnicas: dicroísmo circular, **microcalorimetría diferencial de barrido**, dispersión de luz ultravioleta, resonancia de plasmón en superficie y calorimetría de titulación isotérmica. Unas moléculas sintéticas macrocíclicas que se unen a lisinas dimetiladas.» (La parte de CD está en el Tema 3, EX-6; el SPR y la ITC, en el Tema 10.)
</div>

> **Respuesta de 10 (DSC en general).** La **DSC** mide la **capacidad calorífica de exceso** de una disolución de proteína frente a la de su tampón mientras se calientan a velocidad constante. El desplegamiento absorbe calor y aparece un **pico endotérmico**: su **máximo** es la **T<sub>m</sub>**, su **área** la **ΔH<sub>cal</sub>** (medida directa, sin modelo), y la diferencia entre las líneas base de antes y después, el **ΔC<sub>p</sub>** (positivo, por la hidratación de los grupos apolares que se exponen). Comparando ΔH<sub>cal</sub> con la entalpía de **van't Hoff** (de la forma del pico) se sabe si el desplegamiento es de **dos estados** (iguales) o tiene intermediarios. Con T<sub>m</sub>, ΔH y ΔC<sub>p</sub> se construye la **curva de estabilidad** ΔG(T). Requisitos: muestra pura, concentración conocida y **reversibilidad** (se comprueba con un segundo barrido); si la proteína agrega aparecen señales **exotérmicas** y la línea base cae, y la T<sub>m</sub> es solo aparente.

> **Respuesta de 10 (cucurbiturilos).** Si el macrociclo se une **al nativo** (a las lisinas dimetiladas de la superficie), desplaza el equilibrio N ⇌ D hacia N: la **T<sub>m</sub> sube** al aumentar la concentración de macrociclo, y el ΔT<sub>m</sub> es mayor cuanto más afín es la unión. Si la T<sub>m</sub> **no cambia**, la unión no afecta a la estabilidad (se une igual a N y a D, o no se une a esa temperatura). Si **baja**, se une mejor a la forma desplegada. Habría que comprobar con la **dispersión de luz** que el macrociclo no provoca **agregación**, que también deformaría el termograma. ⚠️ Al ser una pregunta recordada, no sabemos qué termogramas daban.

# 14.Ejercicios propuestos: papers reales, formato de examen

Cada ejercicio copia la **forma** de las preguntas del profesor con un paper distinto y sus figuras originales (licencia CC BY). Algunos apartados piden **encontrar errores**, que en los papers también los hay.

##### P1 · OTUB1: DSC y desnaturalización química de mutantes (copia la forma de Diciembre 2019-2 y de la DSC del colágeno)

<div class="enun" markdown="1">
La **OTUB1** es una desubiquitinasa humana (271 residuos) que tiende a **agregar**. Un grupo de investigadores estudia mutantes de un «punto caliente» de agregación (I67A, F133A, V173K, V173D y las combinaciones AD, AK y TM) con **DSC** (figura A–D) y con **desnaturalización por urea seguida por CD** (E–F). En el texto dan, para el WT, **ΔG<sub>D</sub> = 3,02 kcal/mol, C<sub>m</sub> = 4,1 M y m = 0,736 kcal mol⁻¹ M⁻¹**, y para el V173K, **ΔG<sub>D</sub> = 6,98 kcal/mol, C<sub>m</sub> = 4,93 M y m = 1,416 kcal mol⁻¹ M⁻¹**.

</div>

[[IMG img/emm09/p9_otub_f3.jpg 64% fija]]
<p class="cap src">Figura del ejercicio. Original: Majumder et al. (2024) J Biol Chem 300: 107315, fig. 3 (CC BY). (A) termogramas de DSC normalizados; (B) T<sub>m</sub>; (C) «ΔG»; (D) ΔH frente a ΔS; (E) fracción desplegada frente a urea (CD); (F) ΔG<sub>D</sub> frente a urea.</p>

<div class="enun" markdown="1">
**1.1** Indique qué técnica se usa en A y qué información dan los paneles A y B. Ordene los mutantes por estabilidad. **(0,75 puntos)**

**1.2** El panel C está rotulado «ΔG» (kJ/mol), con valores de 100 a 350 kJ/mol. ¿Es posible? ¿Qué cree que representa realmente? Use el panel D para justificarlo. **(0,75 puntos)**

**1.3** Explique cómo se obtienen los paneles E y F y qué es la recta de F. **(0,75 puntos)**

**1.4** Un estudiante concluye que el V173K es «más del doble de estable» que el WT (6,98 frente a 3,02 kcal/mol). Discuta esta conclusión. **(0,75 puntos)**
</div>



##### P2 · Cadena ligera FOR005: CD, DSC y reversibilidad (copia la forma del ejercicio 7 de VIOQUE_3)

<div class="enun" markdown="1">
En la **amiloidosis AL**, cadenas ligeras de anticuerpo mutadas forman fibras. Se estudia la cadena ligera del paciente **FOR005** y variantes que llevan las mutaciones del paciente en el dominio variable, en el constante o en ambos (cada color de la figura es una variante). (a) **CD en el UV lejano** de la proteína nativa (líneas continuas) y tras calentar y **volver a enfriar** (punteadas); (b) **CD en el UV cercano**; (c) desnaturalización térmica seguida por **CD a 205 nm**; (d) **DSC**. Los autores dan en una tabla las T<sub>m</sub> de CD y de DSC (coinciden) y las entalpías calorimétricas y de van't Hoff.

**2.1** ¿Qué información dan los paneles a y b? ¿Qué indican las líneas punteadas del panel a? **(0,75 puntos)**

**2.2** Interprete los paneles c y d. ¿Coinciden? ¿Qué variantes son más estables? **(0,75 puntos)**

**2.3** Con lo que ve en el panel a, ¿se pueden calcular ΔG de desplegamiento a partir de estas curvas para todas las variantes? **(0,5 puntos)**

**2.4** En la tabla, el cociente ΔH<sub>cal</sub>/ΔH<sub>vH</sub> es distinto de 1 y una variante da **dos picos** en DSC. ¿Qué significa? **(0,5 puntos)**
</div>

[[IMG img/emm09/p9_for_f2.jpg 70% fija]]
<p class="cap src">Figura del ejercicio. Original: Rottenaicher et al. (2023) Commun Biol 6: 209, fig. 2 (CC BY). Cada color es una variante de la cadena ligera.</p>

##### P3 · Dominio MATH de SPOP: diagramas de Chevron (copia la forma de las preguntas de cinética del tema)

<div class="enun" markdown="1">
El **dominio MATH** de la proteína SPOP (~140 residuos, sándwich β, 4 cisteínas) se pliega en presencia de **GdnHCl** y se sigue por **flujo detenido** con fluorescencia. La figura muestra log k<sub>obs</sub> frente a [GdnHCl] del silvestre a **pH 7,5** y a **pH 10**, y de los mutantes **C139S** (a pH 7,5 y 10) y **C139A**.

**3.1** ¿Qué es esta representación y cómo se obtiene cada punto? **(0,75 puntos)**

**3.2** Compare el silvestre a pH 7,5 y a pH 10. ¿Cuál es de dos estados? ¿Qué indica la meseta a poca GdnHCl? **(1 punto)**

**3.3** ¿Dónde está el mínimo de cada curva y qué significa? ¿Qué condición es más estable? **(0,5 puntos)**

**3.4** Un estudiante dice: «la meseta a poca GdnHCl es un error de medida, porque k<sub>obs</sub> siempre debe aumentar al quitar desnaturalizante». Corríjalo. **(0,25 puntos)**
</div>

[[IMG img/emm09/p9_math_f2.jpg 56% fija]]
<p class="cap src">Figura del ejercicio. Original: Pagano et al. (2025) Protein Sci 34: e70138, fig. 2 (CC BY). Diagramas de Chevron del dominio MATH silvestre y de los mutantes de Cys139.</p>

##### P4 · Dominio N2 de G3P: análisis Φ (copia la forma de lo que pide el tema: Φ y estado de transición)

<div class="enun" markdown="1">
El **dominio N2** de la proteína G3P del fago fd tiene una prolina, la **Pro161**, que puede estar *cis* o *trans*. Se hacen **35 mutaciones a Ala** y se mide, por stopped-flow, el cambio de la barrera de **replegamiento** (A, ΔΔG<sub>UN</sub><sup>‡</sup>) y de **desplegamiento** (B, ΔΔG<sub>NU</sub><sup>‡</sup>) a 15 °C y 2 M de urea, para la forma *cis* (barras blancas) y *trans* (grises). En C se compara ΔΔG<sub>D</sub> del equilibrio con la suma de las dos cinéticas. En D, los valores Φ sobre la estructura (azul < 0,3, amarillo 0,3–0,7, rojo > 0,7). Los autores definen **Φ = ΔΔG<sub>UN</sub><sup>‡</sup>/ΔΔG<sub>D</sub>**.

**4.1** Explique qué es el análisis Φ y qué significan Φ = 0 y Φ = 1. **(0,75 puntos)**

**4.2** ¿Qué demuestra el panel C? ¿Por qué es necesario comprobarlo? **(0,5 puntos)**

**4.3** Interprete el panel D: ¿qué parte de la proteína está formada en el estado de transición? **(0,75 puntos)**

**4.4** Dos de los Φ más altos son de **G146A** y **G153A**, y en A hay mutantes (como el R142A o el Q145A) con barras de replegamiento **positivas** y muy pequeño ΔΔG<sub>D</sub>. ¿Se puede confiar en esos Φ? **(0,5 puntos)**
</div>

[[IMG img/emm09/p9_g3p_f4.jpg 54% fija]]
<p class="cap src">Figura del ejercicio. Original: Weininger et al. (2025) Biomolecules 15: 259, fig. 4 (CC BY). (A) ΔΔG<sup>‡</sup> de replegamiento y (B) de desplegamiento de cada mutante, forma cis (blanco) y trans (gris); (C) ΔΔG<sub>D</sub> frente a la suma cinética; (D) Φ sobre la estructura.</p>

# 15.Soluciones de los ejercicios propuestos

###### P1 · OTUB1

**1.1. Respuesta de 10:** Es **DSC**: capacidad calorífica de exceso frente a la temperatura, normalizada. Cada variante da **un pico endotérmico** (desplegamiento); su máximo es la **T<sub>m</sub>**, que se resume en B. Por T<sub>m</sub>: **AK ≈ TM ≈ 64 °C > V173K ≈ 62 °C > F133A ≈ 59 °C > WT ≈ 56 °C > I67A ≈ 55 °C > AD ≈ 51,5 °C > V173D ≈ 48,5 °C**. La Lys en 173 (V173K) **estabiliza**; el Asp (V173D) **desestabiliza** mucho (~8 °C menos y un pico ancho y bajo). Las combinaciones con K son las más estables. ⚠️ No se muestra un segundo barrido: falta comprobar que el desplegamiento es **reversible**, y la OTUB1 agrega.

**1.2. Respuesta de 10:** **No es posible** que sea el ΔG de desplegamiento: a la T<sub>m</sub>, ΔG = 0 por definición, y a 25 °C las proteínas tienen ΔG de **20–60 kJ/mol**, no de 200–350. La propia figura lo contradice: el ΔG por urea del WT es **3,02 kcal/mol ≈ 12,6 kJ/mol**, unas 16 veces menos. Los valores del panel C (WT ~210, V173D ~110, AK ~360 kJ/mol) son **los mismos** que los ΔH del panel D (150–400 kJ/mol): el panel C es en realidad la **entalpía de desplegamiento (ΔH, el área del pico)**, mal rotulada. El panel D lo confirma: ΔH frente a ΔS es una recta (compensación entalpía–entropía) con pendiente ΔH/ΔS ≈ 400/1,3 ≈ **310 K**, del orden de la T<sub>m</sub> (en la T<sub>m</sub>, ΔG = 0 → **ΔS = ΔH/T<sub>m</sub>**): los ΔS se han calculado así a partir de ΔH. Y recuerda: un ΔH mayor **no** significa más estable.

**1.3. Respuesta de 10:** En E se mide la señal de **CD** (estructura secundaria) a cada concentración de urea, se ajustan las **líneas base** del nativo y del desplegado y se calcula la **fracción desplegada** α. En F, con **K<sub>D</sub> = α/(1 − α)**, se calcula **ΔG<sub>D</sub> = −RT ln K<sub>D</sub>** en la zona de transición y se ajusta la recta de la **extrapolación lineal**, **ΔG<sub>D</sub> = ΔG<sub>D</sub><sup>H₂O</sup> − m[urea]**: la ordenada en el origen es la estabilidad en agua, la pendiente es **−m** (proporcional a la superficie que se expone) y el corte con ΔG = 0 es la **C<sub>m</sub>**. Comprobación: m·C<sub>m</sub> = 0,736 × 4,1 = 3,02 ✓ y 1,416 × 4,93 = 6,98 ✓.

**1.4. Respuesta de 10:** La conclusión **no se sostiene**. La C<sub>m</sub> solo sube **0,8 M** (4,1 → 4,93) y la T<sub>m</sub>, ~6 °C: estabilización **moderada**. El ΔG<sub>D</sub> se duplica sobre todo porque la **m se duplica** (0,736 → 1,416). Una mutación puntual no debería duplicar la superficie que se expone al desplegar: una m tan distinta indica que el desplegamiento de alguna de las dos **no es de dos estados** (o que el ajuste está mal; en E, la curva del V173K no tiene una meseta nativa clara). Con una m media (~1,08 kcal mol⁻¹ M⁻¹), **ΔΔG ≈ ⟨m⟩·ΔC<sub>m</sub> ≈ 1,08 × 0,83 ≈ 0,9 kcal/mol (~4 kJ/mol)**, no 4 kcal/mol. Además, la extrapolación a 0 M es larga (de 3–7 M a 0) y amplifica el error de la pendiente.

###### P2 · FOR005

**2.1. Respuesta de 10:** (a) **CD en el UV lejano**: el mínimo hacia **218 nm** indica estructura **β** (los dominios de inmunoglobulina son sándwiches β). Las líneas **punteadas**, medidas tras calentar y enfriar, muestran si la proteína **recupera** la estructura secundaria: en algunas variantes coinciden con las continuas (**desplegamiento reversible**), y en otras quedan muy por debajo y sin el mínimo de 218 nm (**irreversible**: no se repliegan, seguramente agregan). (b) **CD en el UV cercano**: bandas finas de los aromáticos (Trp ~290–300 nm, Tyr ~280 nm) que indican que hay **estructura terciaria** bien empaquetada en todas.

**2.2. Respuesta de 10:** (c) Fracción plegada frente a T por CD: sigmoides con T<sub>m</sub> entre **~42 °C** (verde y negro) y **~58 °C** (rojo); el azul ~55 °C y el magenta y el cian, intermedios. (d) **DSC**: picos endotérmicos con máximos en las **mismas temperaturas**: **las T<sub>m</sub> de CD y de DSC coinciden**. Las variantes más estables son las de T<sub>m</sub> alta (rojo, azul); las de T<sub>m</sub> baja (~42 °C, verde y negro) se despliegan casi a temperatura corporal, lo que favorece la formación de fibras. ⚠️ No sé qué variante es cada color (va en la leyenda del paper, que no se reproduce aquí).

**2.3. Respuesta de 10:** **No para todas.** Para calcular ΔG (o usar la T<sub>m</sub> como parámetro termodinámico) el desplegamiento tiene que ser **reversible**. Las variantes que no recuperan el espectro tras enfriar (punteadas por debajo) se despliegan de forma **irreversible**: su T<sub>m</sub> es solo **aparente** (depende de la velocidad de calentamiento) y no se puede calcular ΔG con ella. Solo en las que se repliegan se puede hacer un análisis termodinámico.

**2.4. Respuesta de 10:** Si ΔH<sub>cal</sub>/ΔH<sub>vH</sub> ≠ 1, el desplegamiento **no es de dos estados**. Con **dos picos**, la cadena ligera (que tiene **dos dominios**, el variable V<sub>L</sub> y el constante C<sub>L</sub>) despliega **cada dominio por separado** a una T<sub>m</sub> distinta: la mutación desestabiliza uno de los dominios y lo separa del otro. ⚠️ El criterio ΔH<sub>cal</sub>/ΔH<sub>vH</sub> no está en las diapositivas, pero es el estándar.

###### P3 · Dominio MATH

**3.1. Respuesta de 10:** Es un **diagrama de Chevron**: el logaritmo de la constante observada de la relajación (k<sub>obs</sub>) frente a la concentración de **desnaturalizante**. Cada punto sale de un experimento de **flujo detenido**: se mezcla la proteína desplegada (en GdnHCl) con tampón para que se pliegue, o la nativa con GdnHCl para que se despliegue, se sigue la fluorescencia frente al tiempo y se ajusta una exponencial; su constante es **k<sub>obs</sub> = k<sub>P</sub> + k<sub>D</sub>**. A poca GdnHCl domina k<sub>P</sub> (rama izquierda) y a mucha, k<sub>D</sub> (rama derecha).

**3.2. Respuesta de 10:** A **pH 10** (círculos vacíos negros) el Chevron tiene forma de **V** con dos ramas rectas: **dos estados**. A **pH 7,5** (negros llenos) la rama de plegamiento se **aplana** por debajo de ~1 M (meseta en log k<sub>obs</sub> ≈ 0,45): es un ***roll-over***, típico de un **intermediario** que se forma rápido (dentro del tiempo muerto) y se acumula, de modo que el plegamiento ya no se acelera al quitar más desnaturalizante: **tres estados**. El C139A (morado) se comporta como el silvestre a pH 7,5; el **C139S** (verde) da una V sin meseta. Los autores relacionan el intermediario con el estado de la **Cys139**.

**3.3. Respuesta de 10:** El **mínimo** está en la **C<sub>m</sub>** (k<sub>P</sub> = k<sub>D</sub>, K = 1): silvestre a pH 7,5 ≈ **2,1 M**, C139A ≈ 2,1 M, C139S ≈ 1,6–1,7 M, silvestre a pH 10 ≈ **1,3 M**. El más estable es el **silvestre a pH 7,5** (y el C139A). A pH 10 la rama de desplegamiento está desplazada hacia arriba (desplegamiento **mucho más rápido**) y la C<sub>m</sub> es menor: el dominio es **menos estable**.

**3.4. Respuesta de 10:** No es un error. En dos estados, k<sub>obs</sub> sigue subiendo al quitar desnaturalizante (rama recta). La **meseta** (roll-over) indica que se forma un **intermediario** (o que el paso limitante ya no depende del desnaturalizante, por ejemplo la isomerización de una prolina): es información, no ruido. Se confirma porque el roll-over desaparece en ciertas condiciones (pH 10, C139S) y no en otras, con el mismo método.

###### P4 · Dominio N2 de G3P

**4.1. Respuesta de 10:** Se mutan residuos (aquí a Ala) y se mide cómo cambian la **estabilidad** (ΔΔG<sub>D</sub>) y la **barrera de plegamiento** (ΔΔG<sup>‡</sup>). **Φ = ΔΔG<sub>UN</sub><sup>‡</sup>/ΔΔG<sub>D</sub>**. Si **Φ = 0**, la mutación no cambia la barrera de plegamiento, solo acelera el desplegamiento: en el **estado de transición** esa zona **aún no está formada**. Si **Φ = 1**, cambia la barrera de plegamiento tanto como la estabilidad (solo afecta al replegamiento, como dicen los autores): la zona **ya está formada** en el ET como en el nativo.

**4.2. Respuesta de 10:** C muestra que el ΔΔG<sub>D</sub> del **equilibrio** es igual a la **suma** de los cambios en las dos barreras cinéticas (los puntos caen en la diagonal, pendiente 1). Es la comprobación de que el plegamiento es de **dos estados** (la energía libre del ET está bien definida entre N y D) y de que los datos cinéticos y de equilibrio son coherentes. Si no se cumpliera (por ejemplo, por un intermediario), los Φ no se podrían interpretar. Un punto (~−1,5, +4) se sale de la recta.

**4.3. Respuesta de 10:** La mayoría de los residuos tienen **Φ bajo (azul)**: en el ET están sin formar. Los **Φ altos (rojo)** están en la **horquilla β de la Pro161**, en la parte de arriba de la estructura: es el **núcleo de plegamiento**, la parte ya formada en el ET. Hay valores intermedios (amarillo) en la base de esa horquilla. El ET está **polarizado**: una zona bien formada y el resto casi desplegado (más parecido a un mecanismo con un núcleo localizado que al núcleo difuso de CI2).

**4.4. Respuesta de 10:** **Con precaución.** (1) Las **Gly → Ala** no solo quitan contactos de una cadena lateral: añaden un Cβ y **restringen la cadena principal** (la Gly puede tener φ/ψ que la Ala no admite). El Φ alto puede deberse a la **conformación del esqueleto** en ese giro y no a contactos de cadena lateral formados (los propios autores lo atribuyen a la cadena principal en G146A y G153A). (2) Cuando ΔΔG<sub>D</sub> es **muy pequeño** (menos de ~2–4 kJ/mol), Φ es el cociente de dos números pequeños con mucho error, y puede salir < 0 o > 1 sin significado físico. Los mutantes con barras de replegamiento positivas y ΔΔG<sub>D</sub> casi nulo (R142A, Q145A) **no dan Φ fiables**: se deben excluir.
