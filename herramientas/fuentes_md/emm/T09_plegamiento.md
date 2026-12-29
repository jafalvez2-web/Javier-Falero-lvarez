<div class="cab" markdown="1">
<div class="t1">Tema 9 : Estabilidad y plegamiento de proteínas</div>
<div class="t2">2º CURSO / PRIMER CUATRIMESTRE</div>
<div class="n">JAVIER FALERO ÁLVAREZ</div>
<div class="g">GRADO EN BIOQUÍMICA · ESTRUCTURA DE MACROMOLÉCULAS</div>
<hr>
</div>

[[TOC]]

<div class="newpage"></div>

# 1.Qué es plegarse y cómo se estudia <span class="bx">· base para el examen</span>

Una proteína sale del ribosoma como una **cadena** de aminoácidos, un hilo largo. Para funcionar tiene que **plegarse**: enrollarse sobre sí misma hasta una forma 3D concreta, la **estructura nativa** (**N**). Este tema trata de tres preguntas:

1. **¿Cuánto le cuesta a la proteína perder esa forma?** Es su **estabilidad** (apartados 2–6).
2. **¿Cómo de rápido se pliega, y por qué camino?** Es la **cinética** del plegamiento (apartados 7–10).
3. **¿Qué partes se forman primero?** (apartados 9 y 10).

## 1.1 Lo mínimo de termodinámica que hace falta

Todo el tema se apoya en cuatro magnitudes. Merece la pena tenerlas claras antes de seguir.

- **Equilibrio y constante K.** Una proteína en disolución no está «plegada o desplegada para siempre»: cada molécula se despliega y se vuelve a plegar continuamente. En un momento dado, una parte de las moléculas está nativa (N) y otra desplegada (**D**, a veces llamada U, de *unfolded*). La **constante de equilibrio** dice cuántas hay de cada: K = [D]/[N]. Si K = 0,001, por cada molécula desplegada hay mil nativas.
- **Energía libre ΔG.** Es la forma de expresar K en energía: **ΔG = −RT·ln K** (R = 8,314 J mol⁻¹ K⁻¹; T en kelvin). Se usa ΔG porque es más cómodo de comparar y de sumar. La **estabilidad** de una proteína es el **ΔG de desplegarla (ΔG<sub>D</sub>)**: cuanto más positivo, más le cuesta desplegarse y más estable es. Con el ejemplo de antes, K = 0,001 a 25 °C da ΔG<sub>D</sub> = −8,314 × 298 × ln 0,001 ≈ **+17 kJ/mol**.
- **Entalpía ΔH.** El **calor** que se absorbe o se desprende. Desplegar una proteína rompe muchas interacciones (puentes de H, contactos de van der Waals), y eso **cuesta calor**: ΔH de desplegar es positivo y grande.
- **Entropía ΔS.** Mide el **desorden**, el número de formas posibles. Una cadena desplegada puede adoptar muchísimas conformaciones; la nativa, una sola. Al desplegarse la entropía **aumenta**, y eso **favorece** el desplegamiento.

Las tres se relacionan así: **ΔG = ΔH − T·ΔS**. Desplegar cuesta calor (ΔH > 0) pero gana desorden (TΔS > 0). La proteína es estable mientras gane el primer término. Al **calentar**, el término T·ΔS crece y acaba ganando: por eso el calor desnaturaliza.

## 1.2 Desnaturalizar: cómo se «empuja» el equilibrio

Para medir la estabilidad hay que **desplegar** la proteína de forma controlada y ver cuánto cuesta. La forma desplegada **no es una estructura**: es un **conjunto enorme de conformaciones** que cambian sin parar, sin estructura terciaria y casi sin secundaria. Se puede desplegar de varias formas:

- **Agentes químicos** (desnaturalizantes): **urea** y **cloruro de guanidinio** (GdnHCl, unas 2 veces más potente). Interaccionan mejor con la forma desplegada, sobre todo con la **cadena principal** (puentes de H con los grupos peptídicos), porque esta expone mucha más superficie. Cuanta más urea, más se favorece D. Decir que «la urea se une a las regiones hidrofóbicas» es una **simplificación**: lo importante es que la D expone **más superficie** que la N.
- **Temperatura**: al calentar gana el término −TΔS (apartado 1.1) y la proteína se despliega.
- Otros: pH extremo, presión, detergentes.

## 1.3 El experimento de Anfinsen: la secuencia decide la forma

**La pregunta:** ¿la forma nativa está «escrita» en la secuencia, o hace falta algo externo que la construya?

**El experimento** se hizo con la ribonucleasa A (124 aminoácidos, **14 kDa**, **4 puentes disulfuro**, es decir, 4 enlaces covalentes S–S entre pares de Cys).

1. Con **urea 8 M + β-mercaptoetanol** (un reductor que rompe los S–S), la enzima se despliega del todo y pierde toda la actividad.
2. Si se **quita primero la urea y después el β-mercaptoetanol**, la cadena se pliega sola, los S–S se vuelven a formar **entre las Cys correctas** y se recupera ~95 % de la actividad.
3. Si se hace al revés (se deja que los S–S se formen **en urea**, con la cadena todavía desplegada), solo se recupera ~1 %. Las 8 Cys se emparejan al azar, y de las **105 formas** posibles de emparejarlas solo una es la nativa.

[[IMG img/emm09/c9_anfinsen.jpg 70% fija]]
<p class="cap">Arriba: actividad de la ribonucleasa en cada paso del experimento de Anfinsen (valores aproximados). Abajo, en 3D: la ribonucleasa A (7RSA) con sus 4 puentes disulfuro en dorado, los mismos que se forman bien o mal según el orden en que se quitan la urea y el reductor.</p>

**Conclusión (dogma de Anfinsen):** la **secuencia contiene toda la información** para llegar a la estructura nativa, que es la de **mínima energía libre**. Por eso se habla de control **termodinámico**. Las chaperonas y las isomerasas de la célula ayudan (aceleran el proceso o evitan que la proteína se pegue a otras), pero no deciden la forma.

# 2.Modelos de dos y de tres estados <span class="ex">· ha caído en examen</span>

Cuando una proteína se despliega, ¿pasa directamente de N a D o se para en algún punto intermedio? Hay dos casos.

**Dos estados (N ⇌ D).** En cada momento, cada molécula está **o** nativa **o** desplegada, y nunca a medias. El desplegamiento es **cooperativo**, de todo o nada: en cuanto se rompe una parte, se cae todo, como un castillo de naipes. Es lo que hacen casi todas las proteínas **pequeñas, de un solo dominio y de menos de ~100 residuos** (CI2, Sso7d, SH3…).

**Tres estados (N ⇌ I ⇌ D).** Entre N y D aparece una forma intermedia estable, el **intermediario (I)**, que llega a acumularse en la disolución. El más típico es el **glóbulo fundido** (*molten globule*): es compacto y **conserva la estructura secundaria** (las hélices y las láminas), pero ha perdido el empaquetamiento fino de las cadenas laterales (la **estructura terciaria**). Pasa en proteínas **de más de ~100 residuos** o de **varios dominios**, porque cada dominio puede desplegarse por su cuenta.

[[IMG img/emm09/c9_estados.jpg 70% fija]]
<p class="cap">Arriba a la izquierda: dos estados, fracción nativa frente a urea del silvestre (azul) y de un mutante desestabilizado (rojo, la curva se desplaza a menos urea). A la derecha: poblaciones en tres estados, con el intermediario (naranja) que aparece entre N (verde) y D (rojo). Abajo, en 3D y con los mismos colores: CI2 nativa (verde), un intermediario que solo conserva la hélice (naranja con la hélice en morado) y la cadena desplegada (rojo). CI2 es de dos estados: el intermediario solo ilustra el concepto.</p>

**Cómo se sabe si son dos estados** (es lo que se pregunta en el examen):

1. **Distintas técnicas dan la misma curva.** Cada técnica «mira» una cosa distinta. La fluorescencia del Trp ve la estructura **terciaria**, y el CD a 222 nm, la **secundaria** (apartado 3.1). Si las curvas normalizadas **se superponen** (misma Tm o Cm), la secundaria y la terciaria se pierden a la vez: solo hay N y D. Si **no coinciden** (por ejemplo, la terciaria se pierde antes que la secundaria), existe un intermediario con secundaria pero sin terciaria (EX-2).
2. **Calorimetría (DSC)**: en dos estados, el calor medido directamente (ΔH<sub>cal</sub>, el área del pico) es **igual** al que se deduce de la forma del pico (ΔH<sub>vH</sub>) (apartado 4.1).
3. **Cinética**: un diagrama de Chevron en forma de **V** (apartado 8.4).

# 3.Estabilidad en el equilibrio: desnaturalización química y térmica <span class="ex">· ha caído en examen</span>

**La estrategia general:** se añade cada vez más urea (o se calienta cada vez más), se mide en cada punto una **señal** que sea distinta para N y para D, y de cómo cambia la señal se saca la fracción desplegada, la K y el ΔG.

## 3.1 Qué se mide: fluorescencia y CD

Hacen falta señales que **cambien** al desplegarse. Las dos más usadas son:

- **Fluorescencia del Trp** (Tema 3). El triptófano emite luz, y el color de esa luz depende de su entorno. En el nativo suele estar **enterrado** en el interior apolar de la proteína y emite hacia **330–335 nm**. Al desplegarse queda **rodeado de agua** y su máximo se desplaza al **rojo (~350–355 nm)**. La intensidad, en cambio, puede **bajar o subir**, según qué grupos «apagaban» el Trp en el nativo (en el citocromo c, el **hemo** lo apaga en el nativo y la intensidad **sube** al desplegar). Ojo: lo fiable es el **desplazamiento de λ<sub>max</sub>**, no el sentido del cambio de intensidad.
- **Dicroísmo circular (CD) en el UV lejano** (Tema 3). Ve la **estructura secundaria**. La hélice α da dos mínimos, a **208 y 222 nm**; la cadena desplegada, un mínimo hacia **198 nm**. Basta con seguir la señal a **222 nm**: al desplegarse, la hélice se pierde y la señal se hace menos negativa.

[[IMG img/emm09/c9_espectros.jpg 84% fija]]
<p class="cap">Arriba: espectros de emisión del Trp (izquierda) y de CD (centro) de 0 M (azul) a 6 M de urea (rojo). Derecha: las dos señales, normalizadas, coinciden (dos estados). Abajo, en 3D: CI2 nativa (verde) con el Trp24 enterrado (azul) y la cadena desplegada (rojo) con el Trp24 expuesto al agua.</p>

## 3.2 De la señal a K y a ΔG

En la zona de la transición hay una mezcla de moléculas nativas y desplegadas. La señal que se mide (**Y**) es la **media** de la señal del nativo (**Y<sub>F</sub>**, de *folded*) y la del desplegado (**Y<sub>UF</sub>**, de *unfolded*), cada una pesada por cuántas moléculas hay. Si la señal está justo a mitad de camino entre Y<sub>F</sub> e Y<sub>UF</sub>, la mitad de las moléculas está desplegada.

Si α es la fracción desplegada (de 0 a 1):

**Y = (1 − α)·Y<sub>F</sub> + α·Y<sub>UF</sub> → α = (Y<sub>F</sub> − Y)/(Y<sub>F</sub> − Y<sub>UF</sub>)**

Con α ya se tiene la constante de **desplegamiento** y su ΔG:

**K<sub>D</sub> = [D]/[N] = α/(1 − α) = (Y<sub>F</sub> − Y)/(Y − Y<sub>UF</sub>)** y **ΔG<sub>D</sub> = −RT·ln K<sub>D</sub>**

La de **plegamiento** es la inversa: K<sub>P</sub> = [N]/[D] = 1/K<sub>D</sub>, y ΔG<sub>P</sub> = −ΔG<sub>D</sub>.

**Ejemplo.** Si Y<sub>F</sub> = 100, Y<sub>UF</sub> = 20 y se mide Y = 80: α = (100 − 80)/(100 − 20) = 0,25. Hay un 25 % desplegado, K<sub>D</sub> = 0,25/0,75 = 0,33 y, a 25 °C, ΔG<sub>D</sub> = −8,314 × 298 × ln 0,33 ≈ +2,7 kJ/mol.

**Cuidado con los signos.** Con el ΔG de **desplegar** (ΔG<sub>D</sub>), positivo significa nativo estable. Con el de **plegar** (ΔG<sub>P</sub>), es al revés: negativo significa nativo estable. En los papers casi siempre se da **ΔG<sub>D</sub>**. En el examen, di siempre cuál usas.

**Las líneas base.** Y<sub>F</sub> e Y<sub>UF</sub> **no son constantes**: cambian algo con la urea o con la temperatura aunque la estructura no cambie (por ejemplo, la fluorescencia baja al calentar). Por eso se ajustan **rectas** a las mesetas de antes y de después de la transición, y se **prolongan** hasta la zona de transición para saber qué valdrían Y<sub>F</sub> e Y<sub>UF</sub> en cada punto. **Sin mesetas claras no hay líneas base**, y la K no tiene sentido (es justo lo que había que ver en EX-1).

[[IMG img/emm09/c9_termica.jpg 70% fija]]
<p class="cap">Arriba a la izquierda: desnaturalización térmica seguida por fluorescencia, con las líneas base del nativo (verde) y del desplegado (rojo), cada una con su pendiente; la Tm es donde K = 1. A la derecha: un ligando que se une al nativo lo estabiliza y desplaza la curva a mayor temperatura (rojo). Abajo, en 3D: la mioglobina (1A6M) con su hemo (rojo), un ligando que la hace más estable que la apomioglobina.</p>

## 3.3 Desnaturalización química: ΔG en agua, valor m y Cm

**El problema.** Lo que interesa es la estabilidad de la proteína **en agua, sin urea**. Pero sin urea casi todo está nativo (K diminuta) y no se puede medir. Solo se puede calcular ΔG en la **zona de transición** (entre ~10 y 90 % desplegado); fuera de ella, el error es enorme.

**La solución: extrapolar.** En la zona de transición, ΔG<sub>D</sub> baja **en línea recta** al aumentar la urea. Se calcula ΔG<sub>D</sub> en varios puntos, se traza la recta y se **prolonga hasta 0 M**:

**ΔG<sub>D</sub> = ΔG<sub>D</sub><sup>H₂O</sup> − m·[urea]**

- **ΔG<sub>D</sub><sup>H₂O</sup>** (donde la recta corta el eje, a 0 M) es la **estabilidad en agua**. Valores típicos: **20–60 kJ/mol** a 25 °C. Es **muy poco**, el equivalente a unos pocos puentes de H.
- **m** (la pendiente, en kJ mol⁻¹ M⁻¹) dice **cuánto desestabiliza cada molar de urea**. Como la urea actúa sobre la superficie que se expone al desplegar, **m es proporcional a esa superficie** y, por tanto, al **tamaño** de la proteína. Un mutante que se despliega igual que el silvestre tiene la **misma m**.
- **C<sub>m</sub> = ΔG<sub>D</sub><sup>H₂O</sup>/m** es la concentración de urea a la que la mitad está desplegada (ΔG = 0, K = 1). Es el **punto medio** de la curva.

[[IMG img/emm09/c9_dG.jpg 72% fija]]
<p class="cap">Arriba: curva de urea seguida por una señal (izquierda) y ΔG<sub>D</sub> calculado en la zona útil y extrapolado a 0 M (derecha): ΔG<sub>H₂O</sub> ≈ 19 kJ/mol, m ≈ 5,6 kJ mol⁻¹ M⁻¹, C<sub>m</sub> = 3,3 M. Abajo, en 3D: CI2 con las cadenas laterales apolares en naranja, enterradas en el nativo y expuestas en el desplegado. La superficie que se expone es lo que mide m.</p>

**Comparar mutantes.** Si se cambia un aminoácido, ¿la proteína es más o menos estable? Se calcula **ΔΔG = ΔG<sub>silvestre</sub> − ΔG<sub>mutante</sub>**. Si la m de los dos es parecida, lo más fiable es **ΔΔG ≈ ⟨m⟩·ΔC<sub>m</sub>** (la m media por la diferencia de C<sub>m</sub>), porque la extrapolación a 0 M tiene mucho error. Un mutante que **cambia mucho la m** es sospechoso: o ya no se despliega en dos estados, o el ajuste está mal (propuesto P1).

## 3.4 Desnaturalización térmica: Tm

Si en vez de urea se usa calor, el equivalente a la C<sub>m</sub> es la **Tm** (temperatura de *melting*, de fusión): la temperatura a la que hay **tantas nativas como desplegadas** (K = 1, ΔG = 0). Cuanto más alta la Tm, más calor aguanta la proteína. Un mutante desestabilizado tiene **menos Tm**; un ligando que se une **al nativo** la **sube**, porque «sujeta» la forma nativa (figura anterior, derecha).

Para que la Tm signifique algo termodinámico se tienen que cumplir tres condiciones:

1. **Reversible**: al enfriar, la proteína se vuelve a plegar y se recupera la señal del nativo. Si la proteína **agrega** (las cadenas desplegadas se pegan entre sí) o se modifica químicamente, no hay equilibrio, y la Tm es solo **aparente**: depende de lo rápido que se caliente y de la concentración.
2. **Mesetas** antes y después de la transición, para trazar las líneas base.
3. Si es un **oligómero** (varias cadenas que se separan al desplegarse, como la triple hélice del colágeno), la Tm **depende de la concentración**.

# 4.Calorimetría diferencial de barrido (DSC) <span class="ex">· ha caído en examen</span>

## 4.1 Qué se mide

Desplegar una proteína **absorbe calor**, porque hay que romper sus interacciones. La DSC mide directamente ese calor mientras se calienta la muestra.

**El aparato.** Tiene dos células: una con la **muestra** (proteína en tampón) y otra con **solo tampón** (la referencia). Las dos se calientan a la misma velocidad. Cuando la proteína empieza a desplegarse, la célula de la muestra «se come» calor y el aparato tiene que darle **potencia extra** para que no se quede atrás. Esa potencia extra, dividida por la velocidad de calentamiento, es la **capacidad calorífica de exceso, C<sub>p</sub>**, y se representa frente a T. El resultado (el **termograma**) es un **pico** hacia arriba (**endotérmico**, que absorbe calor) justo donde se despliega la proteína.

**De un termograma se sacan cuatro cosas:**

- **T<sub>m</sub>**: la temperatura del **máximo** del pico (en dos estados).
- **ΔH<sub>cal</sub>**: el **área** bajo el pico, después de restar la línea base. Es el calor total de desplegar, medido **directamente**, sin suponer ningún modelo.
- **ΔC<sub>p</sub>**: el **escalón** entre la línea base de antes (nativo) y la de después (desplegado). Siempre es **positivo**. El desplegado expone grupos apolares, que ordenan el agua a su alrededor, y esa agua ordenada hace falta calentarla más (absorbe más calor por grado).
- **ΔH<sub>vH</sub>** (de van't Hoff): sale de la **forma** del pico, de lo estrecho que es. Un pico estrecho significa una transición muy cooperativa. Si **ΔH<sub>cal</sub> = ΔH<sub>vH</sub>**, el despliegue es de **dos estados**. Si ΔH<sub>cal</sub>/ΔH<sub>vH</sub> > 1, hay **intermediarios** (o varios dominios); si es < 1, hay **oligómeros** que se despliegan juntos.

Con Tm, ΔH y ΔC<sub>p</sub> se puede calcular ΔG a cualquier temperatura (apartado 5). Con un análisis más fino (la **función de partición**) se pueden separar picos de varios estados.

[[IMG img/emm09/c9_dsc.jpg 78% fija]]
<p class="cap">Arriba a la izquierda: termograma de dos estados, con T<sub>m</sub> en el máximo, el área (rojo) = ΔH y el salto de línea base = ΔC<sub>p</sub>. A la derecha: la prueba de reversibilidad, volviendo a calentar: si se despliega reversiblemente el pico vuelve a salir (discontinua roja); si agrega, aparece calor desprendido (exotérmico) y en la segunda subida no hay pico (gris). Abajo, en 3D: el agua ordenada (azul claro) alrededor de los grupos apolares expuestos de una cadena desplegada, el origen de ΔC<sub>p</sub> > 0 (izquierda), y un agregado de cadenas desplegadas (derecha).</p>

**Cómo se comprueba la reversibilidad:** se calienta, se enfría y se **vuelve a calentar**. Si el pico vuelve a salir igual, el despliegue es reversible y los números valen.

## 4.2 Errores típicos al leer una DSC

- **«Más área (más ΔH) = más estable».** **Falso**. La estabilidad es **ΔG**, no ΔH. Como **ΔG = ΔH − TΔS**, y ΔH y TΔS son números enormes que **se compensan** casi del todo (apartado 5), un ΔH grande no dice nada por sí solo. Lo que en una DSC indica directamente «más estable» es una **Tm más alta**.
- **Picos hacia abajo** = procesos que **desprenden** calor (exotérmicos). En una proteína suele ser la **agregación**, no el desplegamiento.
- **Línea base que cae sin parar** a alta temperatura: la proteína **precipita**.
- **Varios picos**: varios dominios que se despliegan por separado, intermediarios o una mezcla de especies.
- **No reversible**: la Tm es aparente y no se puede calcular ΔG.

# 5.La curva de estabilidad <span class="bx">· base para el examen</span>

**La pregunta:** ¿cómo cambia la estabilidad (ΔG<sub>D</sub>) con la temperatura? Parece lógico que una proteína sea más estable cuanto más fría esté, pero no es así: **también se despliega con el frío**.

ΔH y ΔS de desplegar no son constantes: los dos **cambian con la temperatura**, y lo que los hace cambiar es el ΔC<sub>p</sub> de la DSC. Al calentar crece TΔS y gana el desplegado. Al enfriar mucho, ΔH se hace cada vez más pequeño (incluso negativo) y deja de compensar. El resultado es que ΔG<sub>D</sub> frente a T tiene forma de **parábola invertida**, y la proteína solo es estable (ΔG > 0) en una **ventana** de temperaturas.

La ecuación de Gibbs-Helmholtz (con ΔC<sub>p</sub> constante) permite dibujar esa curva con los tres números de la DSC:

**ΔG<sub>D</sub>(T) = ΔH<sub>m</sub>·(1 − T/T<sub>m</sub>) + ΔC<sub>p</sub>·[(T − T<sub>m</sub>) − T·ln(T/T<sub>m</sub>)]**

donde ΔH<sub>m</sub> es el ΔH de desplegar a la Tm. Los puntos importantes de la curva:

- **T<sub>m</sub>**: desnaturalización por **calor** (el corte con ΔG = 0 a alta T).
- **T<sub>f</sub>** (o T<sub>c</sub>): desnaturalización por **frío** (el corte con ΔG = 0 a baja T; muchas veces por debajo de 0 °C, y por eso no se suele ver).
- **T<sub>S</sub>**: temperatura de **máxima estabilidad** (el máximo de la parábola, donde ΔS = 0).
- **T<sub>H</sub>**: donde ΔH = 0.

[[IMG img/emm09/c9_estab.jpg 92% fija]]
<p class="cap">Izquierda: ΔH, TΔS y ΔG de desplegar frente a T (como en las gráficas de Makhatadze y Privalov): ΔH y TΔS valen cientos de kJ/mol y se compensan; ΔG es la pequeña diferencia. Derecha: la curva de estabilidad de una proteína con T<sub>m</sub> = 65 °C, ΔH<sub>m</sub> = 400 kJ/mol y ΔC<sub>p</sub> = 7 kJ mol⁻¹ K⁻¹: T<sub>S</sub> ≈ 12 °C, T<sub>H</sub> ≈ 8 °C y T<sub>f</sub> ≈ −37 °C; a 25 °C, ΔG ≈ 30 kJ/mol.</p>

**Lo que hay que retener:** ΔG a 25 °C es de solo **20–60 kJ/mol**, y sale de **restar dos números enormes** (ΔH y TΔS, de cientos de kJ/mol). Por eso las proteínas son **marginalmente estables**: **una sola mutación** (un ΔΔG de 5–15 kJ/mol) puede desplegarlas. Y por eso **ΔH no mide la estabilidad**.

# 6.Qué estabiliza el nativo <span class="nx">· no ha caído</span>

## 6.1 Contribuciones mayoritarias y minoritarias

¿Qué «fuerzas» mantienen plegada a la proteína? Antes de contestar, una advertencia (la **falacia de la aditividad**): no se puede medir lo que aporta cada interacción por separado y sumarlo, porque cada una cambia el entorno de las demás, y porque en el desplegado también se forman interacciones (con el agua). Con esa advertencia, el balance aproximado es:

**ΔG<sub>D</sub> ≈ ΔG<sub>hidrófobo</sub> + ΔG<sub>puentes de H</sub> + ΔG<sub>vdW</sub> − TΔS<sub>conf</sub>**

- **Efecto hidrófobo**: el que más **estabiliza**. Los grupos apolares (cadenas de Leu, Ile, Val, Phe…) obligan al agua de su alrededor a ordenarse. Al **enterrarlos** dentro de la proteína, esa agua queda libre y gana desorden, y eso favorece el plegamiento. Aporta del orden de **~150 J por Å²** de superficie apolar enterrada.
- **Puentes de H** (distancia D···A de **1,5–3,3 Å**; los fuertes, de ~2,8–3,0 Å entre N y O) y **van der Waals** (atracciones débiles entre átomos muy próximos; potencial de Lennard-Jones). Cada uno aporta poco, pero hay cientos, y en el nativo los átomos encajan casi a la perfección.
- **Entropía conformacional**: la que más **desestabiliza**. La cadena desplegada tiene muchísimas formas posibles; el nativo, una. Plegarse obliga a «renunciar» a ese desorden.
- **Minoritarias (≲ 10 kJ/mol en total)**: electrostática, **puentes salinos** (un + y un − enfrentados), interacciones **catión-π** y **π-π** (como en la barnasa, 1A2P), y el **dipolo de la hélice** (Baker 2015): una hélice es como un pequeño imán eléctrico, y una carga negativa en su extremo N (N-cap) o una positiva en el C la estabilizan.

[[IMG img/emm09/c9_contrib.jpg 74% fija]]
<p class="cap">Arriba: balance de las contribuciones a ΔG de desplegar (positivo = estabiliza el nativo). Son órdenes de magnitud, no medidas de una proteína concreta. Abajo, en 3D: CI2 con su núcleo hidrófobo (naranja), los puentes de H de la cadena principal (azul claro) y sus puentes salinos (morado).</p>

## 6.2 El agua <span class="nx">· solo leer</span>

El agua forma una red **tetraédrica** de puentes de H que se rompen y se rehacen en picosegundos. Por esa red el protón «salta» de molécula en molécula (mecanismo de **Grotthuss**). Lo que necesitas es la idea: el agua alrededor de un grupo apolar está **más ordenada**; al enterrar ese grupo se libera (gana entropía), y por eso el efecto hidrófobo es **entrópico** a temperatura ambiente.

# 7.Cómo se pliega: Levinthal y los mecanismos <span class="bx">· base para el examen</span>

Hasta aquí, el **equilibrio** (cuánto cuesta desplegar). A partir de aquí, el **camino**: cómo llega la cadena desde el desplegado hasta el nativo.

**La paradoja de Levinthal.** Supón que cada residuo pudiera estar solo en unas pocas conformaciones (pongamos 10) y que la proteína las probara **todas al azar**, a 10⁻¹³ s cada una. Una proteína de **100 residuos** tiene 10¹⁰⁰ combinaciones, y tardaría 10¹⁰⁰ × 10⁻¹³ = **10⁸⁷ s**, muchísimo más que la edad del universo (~10¹⁷ s). Pero las proteínas reales se pliegan en **µs–s**. Conclusión: **no buscan al azar**; hay **caminos** que llevan al nativo, y cada paso bien dado se «guarda». (El número exacto depende de cuántas conformaciones se asignan a cada residuo, pero la conclusión es la misma.)

**Mecanismos propuestos** (tres formas de imaginar ese camino):

- **Bastidor** (*framework*): primero se forma la **estructura secundaria** local (hélices, horquillas), cada trozo por su cuenta, y después esas piezas se ensamblan.
- **Colapso hidrofóbico**: primero la cadena se **compacta** de golpe para esconder lo apolar del agua (como una bola desordenada, el glóbulo fundido), y dentro de esa bola se va formando la estructura secundaria.
- **Nucleación-condensación** (el que mejor explica las proteínas de dos estados, como CI2): se forma un **núcleo** pequeño, con algo de estructura secundaria y algunos contactos lejanos **a la vez**, y el resto de la proteína se «condensa» alrededor rápidamente.

[[IMG img/emm09/c9_mecan.jpg 92% fija]]
<p class="cap">Izquierda: los tres mecanismos como caminos en un plano «estructura secundaria frente a compactación»: bastidor (rojo, primero secundaria), colapso hidrofóbico (naranja, primero compactación) y nucleación-condensación (verde, las dos a la vez). Derecha, en 3D: CI2 con la hélice (rojo), que forma el núcleo junto con el colapso, y las hebras β (azul claro), que condensan alrededor.</p>

# 8.Cinética de plegamiento <span class="ex">· ha caído en examen</span>

**Lo mínimo de cinética.** La termodinámica dice **adónde** se llega (cuántas moléculas hay de N y de D al final). La cinética dice **cómo de rápido**. La rapidez se mide con una **constante de velocidad k** (en s⁻¹). Por ejemplo, k = 10 s⁻¹ significa que el proceso tarda del orden de 1/k = 0,1 s. Hay dos:

- **k<sub>P</sub>**: velocidad de **plegamiento** (D → N).
- **k<sub>D</sub>**: velocidad de **desplegamiento** (N → D).

Las dos están relacionadas con el equilibrio: **K = k<sub>P</sub>/k<sub>D</sub>** (con K de plegamiento). Una proteína estable se pliega deprisa y se despliega despacio.

## 8.1 Medir reacciones rápidas

El plegamiento de una proteína pequeña tarda **milisegundos o menos**: no da tiempo a mezclar a mano. Hacen falta aparatos especiales. El «**tiempo muerto**» de cada uno es lo que tarda en mezclar: lo que pase antes no se ve.

- **Flujo detenido** (*stopped-flow*): dos jeringas empujadas a la vez mezclan en ~1 ms la proteína desplegada (en mucha urea) con tampón, de modo que la urea se diluye y la proteína empieza a plegarse. El flujo se **para** y se sigue la señal (fluorescencia, CD) en la cubeta. Tiempo muerto ~**ms**.
- **Flujo continuo**: la mezcla fluye sin parar por un tubo, y cada distancia a lo largo del tubo corresponde a un tiempo. Tiempo muerto ~**µs**.
- **Salto de presión**: ~**ms**.
- **Salto de temperatura** (*T-jump*, con un láser que calienta la muestra en nanosegundos): ~**ns**.

La señal cambia con el tiempo siguiendo una **exponencial**:

**Y(t) = Y<sub>∞</sub> + A·e<sup>−k<sub>obs</sub>·t</sup>**

donde Y<sub>∞</sub> es la señal final, A cuánto cambia y **k<sub>obs</sub>** (la constante observada) lo rápido que cambia. En dos estados, **k<sub>obs</sub> = k<sub>P</sub> + k<sub>D</sub>**. Ojo: es siempre la **suma**, tanto si se mezcla para plegar como para desplegar, porque lo que se ve es lo rápido que el sistema llega al equilibrio, y a eso contribuyen las dos reacciones.

## 8.2 Eyring y el estado de transición

Para pasar de D a N, la proteína tiene que superar una **barrera de energía**, como una bola que tiene que subir una colina antes de caer al valle del otro lado. La cima de esa colina es el **estado de transición (ET‡)**: la conformación de **máxima energía** del camino, por la que tienen que pasar todas las moléculas. Dura picosegundos, así que no se puede ver directamente. Cuanto más alta la barrera (ΔG<sup>‡</sup>), más lenta la reacción.

La ecuación de Eyring relaciona la velocidad con la altura de la barrera:

**ln k<sub>P</sub> = λ − ΔG<sub>P</sub><sup>‡</sup>/RT**

donde λ es una constante (incluye el factor preexponencial) y ΔG<sub>P</sub><sup>‡</sup> es la altura de la barrera de plegamiento. Según el postulado de **Hammond**, el ET **se parece más** al estado que tiene más cerca en energía.

## 8.3 βT (o α de Tanford): dónde está el estado de transición

**La pregunta:** ¿el ET se parece más al desplegado (aún «abierto») o al nativo (ya compacto)?

La urea actúa sobre la superficie expuesta (apartado 3.3): el valor m mide cuánta superficie se expone al pasar de N a D. Pues bien, la urea también cambia la velocidad, y de cuánto la cambia se saca cuánta superficie expone **el ET** comparado con el desplegado. Esa fracción es β<sub>T</sub>:

**β<sub>T</sub> = m<sub>P</sub><sup>‡</sup>/(m<sub>P</sub><sup>‡</sup> − m<sub>D</sub><sup>‡</sup>) = m<sub>P</sub><sup>‡</sup>/m**

con m<sub>P</sub><sup>‡</sup> y m<sub>D</sub><sup>‡</sup> las pendientes de las dos ramas del Chevron (apartado 8.4; tienen signos opuestos).

- **β<sub>T</sub> ≈ 0**: el ET expone casi tanta superficie como el desplegado; se parece a D.
- **β<sub>T</sub> ≈ 1**: el ET está casi tan enterrado como el nativo; se parece a N.
- En la mayoría de proteínas sale **0,6–0,9**: el ET ya es bastante compacto.

[[IMG img/emm09/c9_energia.jpg 82% fija]]
<p class="cap">Izquierda: diagrama de energía libre del plegamiento, con la barrera de plegamiento (ΔG<sub>P</sub><sup>‡</sup>, azul), la de desplegamiento (ΔG<sub>D</sub><sup>‡</sup>, rojo) y la estabilidad (ΔG<sub>P</sub>, verde). Derecha: perfiles con el ET cerca del desplegado (β<sub>T</sub> ≈ 0,2, rojo), en medio (negro) o cerca del nativo (β<sub>T</sub> ≈ 0,8, azul).</p>

## 8.4 El diagrama de Chevron

**Qué es.** Es la gráfica clave de la cinética de plegamiento. Se mide k<sub>obs</sub> a **muchas concentraciones de urea**: a poca urea, mezclando para plegar; a mucha urea, mezclando para desplegar. Luego se representa **ln k<sub>obs</sub> frente a [urea]**. Sale una forma de **V** (*chevron* es el galón en V de los uniformes).

**Cómo se lee:**

- **Rama izquierda** (poca urea): domina **k<sub>P</sub>** (casi todo se pliega). Al subir la urea el plegamiento se frena, y la rama **baja**: ln k<sub>P</sub> = ln k<sub>P</sub><sup>H₂O</sup> − m<sub>P</sub><sup>‡</sup>[urea]/RT.
- **Rama derecha** (mucha urea): domina **k<sub>D</sub>** (casi todo se despliega). Al subir la urea el desplegamiento se acelera, y la rama **sube**.
- **Mínimo**: donde k<sub>P</sub> = k<sub>D</sub>, es decir, K = 1. Es la **C<sub>m</sub>**, y debe coincidir con la C<sub>m</sub> de la curva de equilibrio.
- **Dos estados**: una **V** con dos ramas rectas. Además, la K calculada con las velocidades (k<sub>P</sub>/k<sub>D</sub>) da el mismo ΔG que el equilibrio, y m = m<sub>P</sub><sup>‡</sup> − m<sub>D</sub><sup>‡</sup>.
- **Tres estados**: la rama de plegamiento se **curva** a poca urea (***roll-over***). Lo que pasa es que se forma rápido un **intermediario**, que se acumula y frena el paso final al nativo (Brockwell y Radford 2007).

[[IMG img/emm09/c9_chevron.jpg 98% fija]]
<p class="cap">Izquierda: trazas de replegamiento en flujo detenido a distinta urea final: cuanta más urea, más lento. Centro: Chevron de dos estados (forma de V), con la rama de plegamiento (azul), la de desplegamiento (rojo) y el mínimo en la C<sub>m</sub>. Derecha: Chevron de tres estados, con la curvatura (roll-over) de la rama de plegamiento.</p>

**Resumen de la cinética:** la cinética da **k<sub>P</sub>, k<sub>D</sub>, ΔG<sup>‡</sup> y β<sub>T</sub>**. Midiendo a varias temperaturas también da **ΔC<sub>p</sub><sup>‡</sup>**, otra forma de saber qué fracción de la superficie ya está enterrada en el ET. Para saber si el ET o un intermediario tienen **estructura secundaria** hay que medir con **CD**, no solo con fluorescencia.

## 8.5 Qué decide la velocidad

En las proteínas de dos estados se ha visto que:

- Suelen ser de **menos de ~100 residuos** (~11 kDa).
- Las **prolinas** (que giran lentamente entre las formas cis y trans) y los **disulfuros** complican la cinética.
- **No hay relación** entre cuánta estructura secundaria tiene una proteína y lo rápido que se pliega (k<sub>P</sub>) o su β<sub>T</sub>.
- **Sí la hay con la topología**, es decir, con **qué residuos se tocan** en el nativo. Se mide con el **orden de contacto** (apartado 8.6).

## 8.6 Orden de contacto y velocidad de plegamiento <span class="ex">· ha caído en examen</span>

Si en el nativo se tocan residuos que están **cerca en la secuencia** (el 5 con el 8, por ejemplo), es fácil juntarlos: basta con un pequeño giro. Si se tocan residuos **muy lejanos** (el 5 con el 80), hay que «atrapar» un lazo largo de cadena en la posición justa, y eso es mucho menos probable (cuesta mucha entropía). El **orden de contacto relativo** (RCO; Plaxco, Simons y Baker 1998) mide eso: **lo lejos en la secuencia** que están, de media, los residuos que se tocan en el nativo.

**RCO = (1/(L·N))·Σ ΔS<sub>ij</sub>**

con N el número de pares en contacto, ΔS<sub>ij</sub> = |i − j| la separación en secuencia de cada par y L la longitud de la proteína. Es decir: se suma la separación de todos los pares, se divide por cuántos pares hay (separación media) y por la longitud (para poder comparar proteínas de distinto tamaño).

- **RCO bajo**: casi todos los contactos son **locales** (el i con el i+3 o el i+4, como en las **hélices**). Se forman con poca pérdida de entropía → **plegamiento rápido**.
- **RCO alto**: muchos contactos entre residuos **lejanos** (**láminas β** con hebras alejadas en la secuencia) → **plegamiento lento**.

Por eso las proteínas **todo α** se pliegan, en general, más rápido que las **todo β**, sea cual sea su tamaño.

[[IMG img/emm09/c9_co.jpg 74% fija]]
<p class="cap">Arriba: ln k<sub>f</sub> frente al orden de contacto relativo de 16 proteínas de dos estados. El RCO está calculado sobre cada PDB (contactos entre átomos pesados a < 6 Å); las k<sub>f</sub> son aproximadas, de la bibliografía. r = −0,84. Abajo, en 3D: los contactos entre Cα del λ-represor (todo α, RCO bajo), casi todos locales (azul), y de un dominio Fn3 de la tenascina (todo β, RCO alto), casi todos lejanos en secuencia (rojo).</p>

# 9.Análisis Φ: la estructura del estado de transición <span class="bx">· base para el examen</span>

**La pregunta:** el ET dura picosegundos y no se puede «ver». ¿Cómo saber **qué partes de la proteína ya están formadas** en él?

**El truco: mutar y medir.** Se cambia un aminoácido (normalmente por Ala, que quita los contactos de la cadena lateral sin tocar la cadena principal) y se miden dos cosas:

- cuánto **se desestabiliza el nativo** (ΔΔG<sub>P</sub>, del equilibrio, apartado 3.3);
- cuánto **se desestabiliza el ET**, es decir, cuánto sube la barrera (ΔΔG<sub>P</sub><sup>‡</sup>, de la velocidad de plegamiento, apartado 8).

Si la zona de la mutación **ya está formada** en el ET, al quitarle contactos el ET pierde lo mismo que el nativo. Si **aún no está formada**, el ET ni se entera (en él esa zona estaba «suelta» igual que en el desplegado). El cociente es Φ:

**Φ = ΔΔG<sub>P</sub><sup>‡</sup>/ΔΔG<sub>P</sub>**

(cuánto sube la barrera dividido entre cuánto baja la estabilidad)

- **Φ = 0**: la mutación desestabiliza el nativo pero **no el ET** → en el ET esa zona **aún no está formada**. Solo cambia k<sub>D</sub>.
- **Φ = 1**: desestabiliza **igual** el ET y el nativo → en el ET esa zona **ya está formada** como en el nativo. Solo cambia k<sub>P</sub>.
- **Φ intermedio**: la zona está formada **a medias** (o hay una mezcla de caminos).

**El ejemplo clásico: CI2** (Fersht; unas 150 mutaciones). Φ vale **0,6–0,8** en el **N-cap de la hélice** y **0,2–0,5** en el resto del núcleo y en las hebras. Es decir, **no hay** una parte totalmente formada y otra nada formada, sino un **núcleo difuso**, con la hélice algo más formada. Es la prueba del mecanismo de **nucleación-condensación** (apartado 7).

[[IMG img/emm09/c9_phi.jpg 66% fija]]
<p class="cap">Arriba a la izquierda: qué significa Φ = 0 y Φ = 1 en el diagrama de energía (negro, silvestre; rojo, mutante). A la derecha: perfil de Φ por residuo en CI2, con la hélice (barra roja) y las hebras (azul claro). Abajo, en 3D: CI2 coloreada y engrosada según Φ (rojo alto, azul bajo).</p>

**Condiciones para que Φ valga**:

- ΔΔG<sub>P</sub> tiene que ser **grande** (más de ~2–4 kJ/mol). Si no, Φ es el cociente de dos números pequeños, con mucho error.
- La mutación **no** debe cambiar la estructura del nativo ni el camino de plegamiento.
- Conviene que sea **conservativa**: un cambio Gly → Ala, por ejemplo, cambia la **cadena principal** y da valores de Φ engañosos.

# 10.Intercambio hidrógeno/deuterio <span class="bx">· base para el examen</span>

## 10.1 El modelo

Cada aminoácido tiene en la cadena principal un grupo **N–H** (la amida). Ese H no está fijo: se puede **intercambiar** con los H del agua. Si la proteína se pone en **agua pesada (D₂O)**, los N–H se van convirtiendo en N–D. El deuterio **no se ve** en un HSQC ¹H-¹⁵N (Tema 7), así que la señal de cada residuo **va desapareciendo** a medida que se intercambia.

Lo rápido que se intercambia cada N–H depende de lo **protegido** que esté:

- Una amida **expuesta** al agua (en un lazo) se intercambia en segundos o minutos.
- Una amida **enterrada** y con **puente de H** (en una hélice o una lámina) puede tardar **días**, porque solo se intercambia cuando esa zona de la proteína **se abre** un momento.

Así, la velocidad de intercambio de cada residuo dice lo **estable** que es la estructura a su alrededor.

En forma de esquema (cada N–H protegido se abre, y solo abierto se puede intercambiar):

**N–H (cerrado) ⇌ N–H (abierto) → N–D**

con k<sub>op</sub> (velocidad de apertura), k<sub>cl</sub> (de cierre) y **k<sub>int</sub>** (la velocidad química de intercambio de una amida libre, sin proteger). La velocidad que se mide es:

**k<sub>ex</sub> = k<sub>op</sub>·k<sub>int</sub>/(k<sub>cl</sub> + k<sub>int</sub>)**

Hay dos casos límite:

- **EX1** (k<sub>int</sub> ≫ k<sub>cl</sub>): cada vez que se abre, da tiempo a intercambiarse antes de cerrar. **k<sub>ex</sub> = k<sub>op</sub>**, así que se mide la **velocidad de apertura**.
- **EX2** (k<sub>cl</sub> ≫ k<sub>int</sub>; es lo normal a pH neutro): se abre y se cierra muchas veces antes de intercambiarse. **k<sub>ex</sub> = K<sub>op</sub>·k<sub>int</sub>** (con K<sub>op</sub> = k<sub>op</sub>/k<sub>cl</sub>), así que se mide el **equilibrio** de apertura.

En EX2 se define el **factor de protección**, que dice cuántas veces más lento se intercambia esa amida que una libre: **FP = k<sub>int</sub>/k<sub>ex</sub> = 1/K<sub>op</sub>**. De él sale la energía de apertura: **ΔG<sub>op</sub> = RT·ln FP**. Las amidas más protegidas solo se abren cuando se **despliega toda la proteína**, y su ΔG<sub>op</sub> coincide con ΔG<sub>D</sub>.

## 10.2 Cómo se mide

- **HSQC en D₂O a distintos tiempos** (Andrec 1995: 9, 63 y 133 min): las señales se van apagando, y lo rápido que se apaga cada una da su k<sub>ex</sub>. También se puede hacer al revés: proteína **deuterada en H₂O** (Mustafi 2013).
- **Método de competición** (Karsisiotis 2016): para intercambios rápidos. Según log FP, la amida es **rápida (< 1)**, **intermedia (1–2)** o **lenta (> 2)**.
- **Pulso de marca** (*pulse labeling*, Englander 2000). Sirve para ver **en qué orden** se forma cada zona durante el plegamiento:
  1. Se deja plegar la proteína (desplegada y deuterada) durante un tiempo t<sub>f</sub>, en un stopped-flow.
  2. Se da un **pulso** corto en H₂O a pH alto: las amidas que **todavía no** están protegidas se marcan con H; las ya protegidas no.
  3. Se baja el pH para «congelar» el marcaje y se mide por RMN qué amidas tienen H.
  
  Repitiendo con varios t<sub>f</sub>, se ve qué zonas se protegen antes. En la **apomioglobina** (Li y Woodward 1999), las hélices **A, G y H** se protegen en los primeros milisegundos (un intermediario), y el resto después.

[[IMG img/emm09/c9_hdx.jpg 90% fija]]
<p class="cap">Arriba: decaimiento de la señal de tres tipos de amida en D₂O (izquierda); log FP estimado para cada residuo de CI2 (centro; estimado a partir de los puentes de H del cristal y de la superficie expuesta), con los más protegidos en la hélice y en las hebras; y pulso de marca de una proteína de tres estados (derecha): la hélice se protege antes que las hebras. Abajo, en 3D: las amidas de CI2 coloreadas por protección (rojo lenta, naranja intermedia, azul claro rápida) y la apomioglobina con las hélices A, G y H (rojo), que se protegen primero, la B (naranja) y el resto (gris).</p>

# 11.El paisaje energético y la simulación <span class="nx">· solo leer</span>

La visión moderna (Dill y Chan) cambia la idea de «un camino» por la de un **embudo de energía**. Arriba del embudo, que es muy ancho, están las muchísimas conformaciones desplegadas (mucha **entropía**). Abajo, en la punta, está el nativo. Cada molécula **baja por su propio camino**, pero todas acaban en el mismo sitio.

- **Embudo liso**: se baja sin obstáculos; dos estados y plegamiento rápido.
- **Embudo rugoso**: hay **hoyos** por el camino (**mínimos locales**): intermediarios y **trampas cinéticas**, estructuras mal plegadas de las que cuesta salir.

[[IMG img/emm09/c9_paisaje.jpg 92% fija]]
<p class="cap">Izquierda: tiempo de una búsqueda al azar frente al número de residuos (la paradoja de Levinthal) comparado con el tiempo real de plegamiento. Centro y derecha: embudo liso (dos estados) y rugoso, con trampas cinéticas.</p>

Un hito es la primera **simulación de dinámica molecular** de un plegamiento: el **subdominio de la villina** (36 residuos; Duan y Kollman 1998), siguiendo el **radio de giro** frente al tiempo (1 µs de simulación). Hoy se simulan plegamientos de proteínas pequeñas de µs a ms (Tema 8).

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

##### EX-1 · Diciembre 2019

<div class="enun" markdown="1">
**2.** Un grupo de científicos holandeses quiere estudiar la **oligomerización** de proteína de **40 kDa** que contiene un dominio N-terminal α/β seguido de **dos hélices de transmembrana separadas por 17 residuos** y, finalmente, un segmento C-terminal intrínsecamente desordenado que, según algunos autores, interacciona con el dominio C-terminal. Atendiendo a análisis previos de mutagénesis dirigida, en los que las mutaciones que afectan a la oligomerización se encuentran en el dominio N-terminal, deciden hacer una construcción del mismo eliminando por deleción génica el resto del gen.

Hacen entonces un análisis de estabilidad mediante midiendo la fluorescencia de la proteína a 345 nm, con el resultado que se muestra a la derecha e incluyendo el valor de T<sub>m</sub> que obtienen con la siguiente fórmula para la constante del equilibrio del plegamiento:

**K = (Y<sub>F</sub> − Y) / (Y − Y<sub>UF</sub>)**

Donde Y<sub>F</sub> es la fluorescencia de la forma plegada cuyo valor asumen el extrapolado a 280 K e Y<sub>UF</sub> sería la correspondiente a la forma desplegada, asignándosele un valor extrapolado a 380 K.

Hacen entonces un análisis mediante calorimetría diferencial de barrido (**DSC**), con el resultado de la derecha. Cuando miden la disolución de la proteína por dispersión dinámica de luz (**DLS**) tras los experimentos anteriores, el diámetro promedio de las partículas es superior a **1 µm**.

Explique, de forma breve y razonada, a qué se debe la aparente discrepancia de los resultados obtenidos mediante las dos técnicas, indicando si alguno(s) de los distintos valores de T<sub>m</sub> sería correcto. *(3,0 puntos)*
</div>

[[IMG img/emm02/ex_dic19_fluo.jpg 48%]]
<p class="cap">Fluorescencia a 345 nm frente a T.</p>

[[IMG img/emm02/ex_dic19_dsc.jpg 48%]]
<p class="cap">DSC.</p>

[[IMG img/emm09/c9_dic19.jpg 80%]]
<p class="cap">Lo que se esperaría si el despliegue fuera reversible y de dos estados (verde) frente a lo que da el examen (rojo): en fluorescencia, una sigmoide con mesetas frente a una bajada casi recta; en DSC, un pico endotérmico frente a señales pequeñas, una exotérmica, y una línea base que cae.</p>

[[IMG img/emm02/c2_ex1_fluo.jpg 62%]]
<p class="cap fuera">Lo que va pasando en la cubeta al calentar (el dominio N-terminal representado con una proteína α/β pequeña): a baja temperatura, dominios plegados y sueltos; hacia 330 K, algunos se despliegan y se pegan; a alta temperatura, agregados enormes, que son los que ve el DLS al final.</p>

**Cómo se razona (con lo de este tema):**

1. **La fórmula exige dos estados y equilibrio.** K = (Y<sub>F</sub> − Y)/(Y − Y<sub>UF</sub>) es la constante de **desplegamiento** de un modelo **N ⇌ D reversible** (apartado 3.2). Ojo: el enunciado la llama «del plegamiento», pero tal como está escrita es [D]/[N].
2. **Las líneas base están mal puestas.** No hay mesetas: Y<sub>F</sub> e Y<sub>UF</sub> son los extremos de una **recta** extrapolada a 280 y 380 K. Con eso, la «Tm» es simplemente el punto medio de una bajada casi lineal (y en la figura la flecha apunta a ~320 K, no a 347,1 K: posible error del enunciado).
3. **La DSC tampoco es de dos estados**: varias señales pequeñas (Tm1 ≈ 282, Tm2 ≈ 323, Tm3 ≈ 338 K), una **exotérmica** y una línea base que **cae** (precipitación).
4. **El DLS lo explica**: partículas de más de 1 µm = **agregados**. El proceso es **irreversible**: no hay equilibrio, no se puede definir ΔG ni Tm termodinámica.

> **Respuesta de 10.** La fórmula usada supone un desplegamiento **reversible de dos estados** (N ⇌ D) y unas **líneas base** bien definidas para la forma plegada y la desplegada. Ninguna de las dos condiciones se cumple. La fluorescencia no muestra una transición sigmoide con mesetas, sino una **bajada casi lineal** (apagamiento térmico y pérdida de proteína soluble), así que Y<sub>F</sub> e Y<sub>UF</sub> extrapoladas a 280 y 380 K no son las señales de N y D y la T<sub>m</sub> de 347,1 K no tiene significado (además, el punto medio de la curva está hacia 320 K). La **DSC** no da un pico endotérmico único, sino varias señales pequeñas, una **exotérmica**, y una línea base que cae a alta temperatura: típico de **agregación y precipitación**. El **DLS** lo confirma: tras calentar hay partículas de **más de 1 µm**, agregados de un dominio aislado que, al perder las hélices transmembrana y el segmento C-terminal, probablemente expone zonas hidrofóbicas. La discrepancia se debe a que el proceso es **irreversible**: las dos técnicas miden fenómenos distintos (cambio de entorno del Trp y calor de procesos que incluyen la agregación) y **ningún valor de T<sub>m</sub> es correcto** como parámetro termodinámico; como mucho son temperaturas **aparentes**. Habría que buscar condiciones en las que el despliegue sea reversible (comprobarlo enfriando y volviendo a medir: un segundo barrido de DSC con el mismo pico), sin agregados por DLS antes y después.


##### EX-2 · Convocatoria anterior

<div class="enun" markdown="1">
Se ha estudiado la desnaturalización térmica de una proteína globular soluble de 14 kDa, con un solo Trp y dos hélices α largas. Una disolución 5 µM a pH 7 se calentó de 20 a 90 °C a 1 °C/min y se registró: **(A)** la intensidad de fluorescencia a 340 nm, excitando a 295 nm, y **(B)** la elipticidad molar a 222 nm.

**a)** Interprete los resultados. ¿Por qué no se obtiene la misma T<sub>m</sub> con las dos técnicas? **(1 punto)**

**b)** ¿Qué experimento haría para confirmar su hipótesis? ¿Podría calcular la ΔG de desplegamiento con estos datos? **(0,5 puntos)**

[[IMG img/emm03/ex_tm_distintas.jpg 100%]]
</div>

> **Respuesta de 10.** La fluorescencia cae con el punto medio hacia **48 °C** y la [θ]<sub>222</sub> sube con el punto medio hacia **66 °C**. Cada técnica ve una cosa: la **fluorescencia del Trp**, el entorno de los Trp (**estructura terciaria**); el **CD a 222 nm**, las hélices (**estructura secundaria**). En un desplegamiento **de dos estados** las dos se pierden a la vez y las curvas normalizadas **coinciden** (misma T<sub>m</sub>). Si no coinciden, el desplegamiento **no es de dos estados**: se puebla un **intermediario** entre las dos T<sub>m</sub>. Si la fluorescencia cambia antes, el intermediario ha perdido la terciaria pero conserva la secundaria: un **glóbulo fundido** (N ⇌ I ⇌ D). Lo típico es que ocurra en proteínas de más de ~100 residuos o con varios dominios. Antes de concluirlo descartaría artefactos: misma concentración, misma velocidad de calentamiento, curvas normalizadas con sus líneas base, y desplegamiento **reversible y sin agregación**. Lo confirmaría con **DSC** (ΔH<sub>cal</sub>/ΔH<sub>vH</sub> > 1 o dos picos), con la sonda **ANS** (se une al glóbulo fundido) o con un **Chevron** con roll-over. Con estas curvas **no** se puede calcular la ΔG con el modelo de dos estados (ΔG = −RT·ln K, con K = f<sub>D</sub>/f<sub>N</sub>), porque ese modelo supone N ⇌ D y aquí hay un intermediario: habría que ajustar un modelo de tres estados.

[[IMG img/emm09/c9_tmdist.jpg 72%]]
<p class="cap fuera">Esquema de la interpretación. Arriba: fracción que ha cambiado según la fluorescencia (azul, estructura terciaria) y según el CD a 222 nm (morado, secundaria); a la derecha, las poblaciones de N, I y D que darían esas dos curvas. Abajo, en 3D: N (verde), el intermediario que conserva la hélice (naranja/morado) y D (rojo).</p>


##### EX-3 · Convocatoria anterior

<div class="enun" markdown="1">
El colágeno es el componente estructural más importante de la matriz extracelular. Dicha proteína presenta una triple hélice formada por tres cadenas polipeptídicas superenrolladas de largas repeticiones (G-X-Y). El equipo de Li y colaboradores han caracterizado distintos péptidos colágenomiméticos (CMPs) con variaciones de la secuencia desde el punto de vista estructural.

**d)** En una última comparación entre las distintas construcciones, hicieron el experimento que se muestra —con línea base sustraída— a la derecha. Indique qué técnica se ha utilizado, y qué información se obtiene de ella. **(1 punto)**
</div>

[[IMG img/emm01/ex_col_dsc.jpg 46%]]
<p class="cap">Termogramas de DSC, con la línea base restada, de cuatro péptidos (1–4).</p>

[[IMG img/emm09/c9_col.jpg 62%]]
<p class="cap fuera">En 3D: la triple hélice de un péptido de colágeno (1BKV), con sus tres cadenas (rojo, azul y verde) y las Gly del eje en gris. El pico de la DSC es la separación de las tres cadenas.</p>

> **Respuesta de 10 (d).** Es **calorimetría diferencial de barrido (DSC)**: se calienta la disolución del péptido y la de referencia (tampón) a la misma velocidad, y se mide la **capacidad calorífica de exceso (C<sub>p</sub>)** frente a la temperatura. Con la línea base restada, cada **pico endotérmico** corresponde a la transición de **triple hélice a cadenas sueltas**, que absorbe calor porque se rompen los puentes de H entre cadenas (Gly N–H···O=C) y el agua ordenada. Del termograma se obtiene: la **T<sub>m</sub>** (el máximo del pico), la **entalpía de la transición, ΔH<sub>cal</sub>** (el área bajo el pico) y, si hay salto de línea base, el **ΔC<sub>p</sub>**. Comparando las construcciones, la de **mayor T<sub>m</sub>** forma la triple hélice **más estable**: los péptidos 1–3 funden hacia **45–49 °C**, con picos cada vez mayores, y el **4** hacia **60 °C**, así que el 4 es el más estable. Que el 3 tenga más área que el 1 **no** lo hace mucho más estable (ver abajo); una transición más estrecha indica más cooperatividad. Para que sean parámetros termodinámicos, la transición debe ser **reversible** (repetir el barrido), y como es la asociación de **tres cadenas**, la T<sub>m</sub> depende de la **concentración** de péptido: hay que comparar a la misma concentración.

**Ojo:** «mayor entalpía, mayor estabilidad» es falso: ΔH no mide la estabilidad (apartado 4.2), porque se compensa con TΔS. Lo que compara la estabilidad es la **T<sub>m</sub>** (o ΔG calculada con T<sub>m</sub>, ΔH y ΔC<sub>p</sub>).

##### EX-4 · 2024

<div class="enun" markdown="1">
Defina el **orden de contacto relativo** de una proteína y explique su relación con la velocidad de plegamiento. Ponga un ejemplo de proteína todo α y otro de proteína todo β. **(0,75 puntos)**
</div>

> **Respuesta de 10.** El **orden de contacto relativo** (RCO) mide la **separación media en la secuencia** de los residuos que están en contacto en la estructura nativa, dividida por la longitud: **RCO = (1/(L·N))·Σ|i − j|**, sumando sobre los N pares de residuos en contacto. Una proteína con RCO **bajo** tiene sobre todo contactos **locales** (residuos cercanos en secuencia, como los i, i+4 de una **hélice α**); una con RCO **alto** tiene muchos contactos entre residuos **lejanos** en secuencia (hebras de una **lámina β** separadas por lazos largos). En proteínas pequeñas de dos estados, el **logaritmo de la constante de plegamiento** (ln k<sub>P</sub>) **disminuye linealmente** al aumentar el RCO (Plaxco, Simons y Baker 1998), y esta correlación es mucho mejor que con el tamaño o con el contenido de estructura secundaria: las proteínas **todo α** se pliegan más rápido (hasta µs) que las **todo β** (ms–s). La razón es **entrópica**: para formar un contacto entre residuos lejanos hay que fijar todo el tramo de cadena que hay entre ellos, y eso cuesta más entropía en el estado de transición; con contactos locales, el núcleo de plegamiento se forma con menos coste. Indica que la **topología del nativo** determina en buena parte la velocidad, y apoya que el estado de transición tiene una topología parecida a la del nativo.

[[IMG img/emm09/c9_co.jpg 58%]]
<p class="cap fuera">La misma figura del apartado 8.6, para dibujarla en la respuesta: ln k<sub>f</sub> frente al RCO y los contactos locales (azul) y lejanos (rojo) en una proteína todo α y en una todo β.</p>

##### EX-5 · 2024

<div class="enun" markdown="1">
Los cucurbit[n]urilos son macrociclos sintéticos que se unen a las cadenas laterales de **lisina dimetilada**. Para saber si la unión afecta a la estabilidad, se dimetilaron químicamente todas las lisinas de una proteína pequeña (Me₂-P) y se registraron termogramas de **DSC** de Me₂-P 50 µM con 0, 2, 5 y 10 equivalentes de cucurbit[7]urilo (Q7). En todos los casos, un segundo barrido reprodujo el primero.

**a)** Explique el fundamento de la DSC y qué parámetros se obtienen de un termograma. **(0,75 puntos)**

**b)** Interprete el efecto de Q7. ¿A qué forma de la proteína se une preferentemente? **(0,5 puntos)**

[[IMG img/emm09/ex9_q7_dsc.jpg 60%]]
</div>

> **Respuesta de 10 (a).** La **DSC** mide la **capacidad calorífica de exceso** de una disolución de proteína frente a la de su tampón mientras se calientan a velocidad constante. El desplegamiento absorbe calor y aparece un **pico endotérmico**: su **máximo** es la **T<sub>m</sub>**, su **área** la **ΔH<sub>cal</sub>** (medida directa, sin modelo), y la diferencia entre las líneas base de antes y después, el **ΔC<sub>p</sub>** (positivo, por la hidratación de los grupos apolares que se exponen). Comparando ΔH<sub>cal</sub> con la entalpía de **van't Hoff** (de la forma del pico) se sabe si el desplegamiento es de **dos estados** (iguales) o tiene intermediarios. Con T<sub>m</sub>, ΔH y ΔC<sub>p</sub> se construye la **curva de estabilidad** ΔG(T). Requisitos: muestra pura, concentración conocida y **reversibilidad** (se comprueba con un segundo barrido); si la proteína agrega aparecen señales **exotérmicas** y la línea base cae, y la T<sub>m</sub> es solo aparente.

> **Respuesta de 10 (b).** Sin Q7, la Me₂-P se despliega con un solo pico endotérmico a **T<sub>m</sub> ≈ 62 °C**. Al añadir Q7 el pico **se desplaza a temperaturas más altas** (≈ 63,6; 65,4 y 67 °C con 2, 5 y 10 equivalentes), con una forma y un área parecidas: el Q7 **estabiliza** la proteína y lo hace más cuanto más se añade. Un ligando que se une **más fuerte al nativo** que al desplegado desplaza el equilibrio N ⇌ D hacia N, y hay que calentar más para desplegarla: la **T<sub>m</sub> sube**, tanto más cuanto más afín es la unión y mayor es su concentración. Por tanto, el Q7 se une **preferentemente al nativo**, a las lisinas dimetiladas expuestas en su superficie. Si la T<sub>m</sub> no cambiara, la unión no afectaría a la estabilidad; si bajara, se uniría mejor a la forma desplegada. Como el segundo barrido reproduce el primero, el proceso es **reversible** y las T<sub>m</sub> son válidas. Habría que comprobar con la **dispersión de luz** que el macrociclo no provoca **agregación**, que también deformaría el termograma.

# 14.Ejercicios propuestos: papers reales, formato de examen

Cada ejercicio copia la **forma** de las preguntas de examen con un paper distinto y sus figuras originales (licencia CC BY). Algunos apartados piden **encontrar errores**, que en los papers también los hay.

##### P1 · OTUB1: DSC y desnaturalización química de mutantes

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



##### P2 · Cadena ligera FOR005: CD, DSC y reversibilidad

<div class="enun" markdown="1">
En la **amiloidosis AL**, cadenas ligeras de anticuerpo mutadas forman fibras. Se estudia la cadena ligera del paciente **FOR005** y variantes que llevan las mutaciones del paciente en el dominio variable, en el constante o en ambos (cada color de la figura es una variante). (a) **CD en el UV lejano** de la proteína nativa (líneas continuas) y tras calentar y **volver a enfriar** (punteadas); (b) **CD en el UV cercano**; (c) desnaturalización térmica seguida por **CD a 205 nm**; (d) **DSC**. Los autores dan en una tabla las T<sub>m</sub> de CD y de DSC (coinciden) y las entalpías calorimétricas y de van't Hoff.

**2.1** ¿Qué información dan los paneles a y b? ¿Qué indican las líneas punteadas del panel a? **(0,75 puntos)**

**2.2** Interprete los paneles c y d. ¿Coinciden? ¿Qué variantes son más estables? **(0,75 puntos)**

**2.3** Con lo que ve en el panel a, ¿se pueden calcular ΔG de desplegamiento a partir de estas curvas para todas las variantes? **(0,5 puntos)**

**2.4** En la tabla, el cociente ΔH<sub>cal</sub>/ΔH<sub>vH</sub> es distinto de 1 y una variante da **dos picos** en DSC. ¿Qué significa? **(0,5 puntos)**
</div>

[[IMG img/emm09/p9_for_f2.jpg 70% fija]]
<p class="cap src">Figura del ejercicio. Original: Rottenaicher et al. (2023) Commun Biol 6: 209, fig. 2 (CC BY). Cada color es una variante de la cadena ligera.</p>

##### P3 · Dominio MATH de SPOP: diagramas de Chevron

<div class="enun" markdown="1">
El **dominio MATH** de la proteína SPOP (~140 residuos, sándwich β, 4 cisteínas) se pliega en presencia de **GdnHCl** y se sigue por **flujo detenido** con fluorescencia. La figura muestra log k<sub>obs</sub> frente a [GdnHCl] del silvestre a **pH 7,5** y a **pH 10**, y de los mutantes **C139S** (a pH 7,5 y 10) y **C139A**.

**3.1** ¿Qué es esta representación y cómo se obtiene cada punto? **(0,75 puntos)**

**3.2** Compare el silvestre a pH 7,5 y a pH 10. ¿Cuál es de dos estados? ¿Qué indica la meseta a poca GdnHCl? **(1 punto)**

**3.3** ¿Dónde está el mínimo de cada curva y qué significa? ¿Qué condición es más estable? **(0,5 puntos)**

**3.4** Un estudiante dice: «la meseta a poca GdnHCl es un error de medida, porque k<sub>obs</sub> siempre debe aumentar al quitar desnaturalizante». Corríjalo. **(0,25 puntos)**
</div>

[[IMG img/emm09/p9_math_f2.jpg 56% fija]]
<p class="cap src">Figura del ejercicio. Original: Pagano et al. (2025) Protein Sci 34: e70138, fig. 2 (CC BY). Diagramas de Chevron del dominio MATH silvestre y de los mutantes de Cys139.</p>

##### P4 · Dominio N2 de G3P: análisis Φ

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

**1.1. Respuesta de 10:** Es **DSC**: capacidad calorífica de exceso frente a la temperatura, normalizada. Cada variante da **un pico endotérmico** (desplegamiento); su máximo es la **T<sub>m</sub>**, que se resume en B. Por T<sub>m</sub>: **AK ≈ TM ≈ 64 °C > V173K ≈ 62 °C > F133A ≈ 59 °C > WT ≈ 56 °C > I67A ≈ 55 °C > AD ≈ 51,5 °C > V173D ≈ 48,5 °C**. La Lys en 173 (V173K) **estabiliza**; el Asp (V173D) **desestabiliza** mucho (~8 °C menos y un pico ancho y bajo). Las combinaciones con K son las más estables. No se muestra un segundo barrido: falta comprobar que el desplegamiento es **reversible**, y la OTUB1 agrega.

**1.2. Respuesta de 10:** **No es posible** que sea el ΔG de desplegamiento: a la T<sub>m</sub>, ΔG = 0 por definición, y a 25 °C las proteínas tienen ΔG de **20–60 kJ/mol**, no de 200–350. La propia figura lo contradice: el ΔG por urea del WT es **3,02 kcal/mol ≈ 12,6 kJ/mol**, unas 16 veces menos. Los valores del panel C (WT ~210, V173D ~110, AK ~360 kJ/mol) son **los mismos** que los ΔH del panel D (150–400 kJ/mol): el panel C es en realidad la **entalpía de desplegamiento (ΔH, el área del pico)**, mal rotulada. El panel D lo confirma: ΔH frente a ΔS es una recta (compensación entalpía–entropía) con pendiente ΔH/ΔS ≈ 400/1,3 ≈ **310 K**, del orden de la T<sub>m</sub> (en la T<sub>m</sub>, ΔG = 0 → **ΔS = ΔH/T<sub>m</sub>**): los ΔS se han calculado así a partir de ΔH. Y recuerda: un ΔH mayor **no** significa más estable.

**1.3. Respuesta de 10:** En E se mide la señal de **CD** (estructura secundaria) a cada concentración de urea, se ajustan las **líneas base** del nativo y del desplegado y se calcula la **fracción desplegada** α. En F, con **K<sub>D</sub> = α/(1 − α)**, se calcula **ΔG<sub>D</sub> = −RT ln K<sub>D</sub>** en la zona de transición y se ajusta la recta de la **extrapolación lineal**, **ΔG<sub>D</sub> = ΔG<sub>D</sub><sup>H₂O</sup> − m[urea]**: la ordenada en el origen es la estabilidad en agua, la pendiente es **−m** (proporcional a la superficie que se expone) y el corte con ΔG = 0 es la **C<sub>m</sub>**. Comprobación: m·C<sub>m</sub> = 0,736 × 4,1 = 3,02 ✓ y 1,416 × 4,93 = 6,98 ✓.

**1.4. Respuesta de 10:** La conclusión **no se sostiene**. La C<sub>m</sub> solo sube **0,8 M** (4,1 → 4,93) y la T<sub>m</sub>, ~6 °C: estabilización **moderada**. El ΔG<sub>D</sub> se duplica sobre todo porque la **m se duplica** (0,736 → 1,416). Una mutación puntual no debería duplicar la superficie que se expone al desplegar: una m tan distinta indica que el desplegamiento de alguna de las dos **no es de dos estados** (o que el ajuste está mal; en E, la curva del V173K no tiene una meseta nativa clara). Con una m media (~1,08 kcal mol⁻¹ M⁻¹), **ΔΔG ≈ ⟨m⟩·ΔC<sub>m</sub> ≈ 1,08 × 0,83 ≈ 0,9 kcal/mol (~4 kJ/mol)**, no 4 kcal/mol. Además, la extrapolación a 0 M es larga (de 3–7 M a 0) y amplifica el error de la pendiente.

###### P2 · FOR005

**2.1. Respuesta de 10:** (a) **CD en el UV lejano**: el mínimo hacia **218 nm** indica estructura **β** (los dominios de inmunoglobulina son sándwiches β). Las líneas **punteadas**, medidas tras calentar y enfriar, muestran si la proteína **recupera** la estructura secundaria: en algunas variantes coinciden con las continuas (**desplegamiento reversible**), y en otras quedan muy por debajo y sin el mínimo de 218 nm (**irreversible**: no se repliegan, seguramente agregan). (b) **CD en el UV cercano**: bandas finas de los aromáticos (Trp ~290–300 nm, Tyr ~280 nm) que indican que hay **estructura terciaria** bien empaquetada en todas.

**2.2. Respuesta de 10:** (c) Fracción plegada frente a T por CD: sigmoides con T<sub>m</sub> entre **~42 °C** (verde y negro) y **~58 °C** (rojo); el azul ~55 °C y el magenta y el cian, intermedios. (d) **DSC**: picos endotérmicos con máximos en las **mismas temperaturas**: **las T<sub>m</sub> de CD y de DSC coinciden**. Las variantes más estables son las de T<sub>m</sub> alta (rojo, azul); las de T<sub>m</sub> baja (~42 °C, verde y negro) se despliegan casi a temperatura corporal, lo que favorece la formación de fibras.

**2.3. Respuesta de 10:** **No para todas.** Para calcular ΔG (o usar la T<sub>m</sub> como parámetro termodinámico) el desplegamiento tiene que ser **reversible**. Las variantes que no recuperan el espectro tras enfriar (punteadas por debajo) se despliegan de forma **irreversible**: su T<sub>m</sub> es solo **aparente** (depende de la velocidad de calentamiento) y no se puede calcular ΔG con ella. Solo en las que se repliegan se puede hacer un análisis termodinámico.

**2.4. Respuesta de 10:** Si ΔH<sub>cal</sub>/ΔH<sub>vH</sub> ≠ 1, el desplegamiento **no es de dos estados**. Con **dos picos**, la cadena ligera (que tiene **dos dominios**, el variable V<sub>L</sub> y el constante C<sub>L</sub>) despliega **cada dominio por separado** a una T<sub>m</sub> distinta: la mutación desestabiliza uno de los dominios y lo separa del otro.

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
