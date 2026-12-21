<div class="cab" markdown="1">
<div class="t1">Tema 2 : Control de calidad de las muestras</div>
<div class="t2">2º CURSO / PRIMER CUATRIMESTRE</div>
<div class="n">JAVIER FALERO ÁLVAREZ</div>
<div class="g">GRADO EN BIOQUÍMICA · ESTRUCTURA DE MACROMOLÉCULAS</div>
<hr>
</div>

# 0.Lo que vale este tema y lo mínimo que tienes que saber

<div class="idea" markdown="1">
**Importancia: ⭐⭐ (media).** En los exámenes que tenemos, este tema **nunca ha salido como pregunta entera**. Siempre aparece como **un apartado o un dato** dentro de una pregunta de otra técnica:

- **PFTMK:** la SEC da 24,7 kDa y la SDS-PAGE 12,4 kDa → hay que deducir que es un **dímero**.
- **Diciembre 2019, pregunta 2:** el **DLS** da partículas de más de 1 µm → la proteína **ha agregado**, y por eso las Tm no valen.
- **SLR1 (ejercicio 13 de VIOQUE_3):** fundamento de la **SEC** e interpretar qué construcciones forman complejo (1 punto), más un **control** (0,5 puntos).
- **Enero 2025, 2.2:** la **espectrometría de masas** dice que el inhibidor se une **covalentemente**, y hay que ver si cuadra con el SPR.

**Lo mínimo (si vas justo de tiempo, estudia solo esto):**

1. **SEC:** separa por **tamaño**; las grandes salen **antes**; con patrones se calcula la masa. Es **nativa**.
2. **SDS-PAGE:** **desnaturaliza** y da la masa de **una cadena**. **SEC ÷ SDS = nº de subunidades.**
3. **Espectrometría de masas:** masa **exacta** (± 1 Da). Sirve para ver **mutantes, modificaciones y ligandos covalentes** (la masa sube lo que pesa el ligando). MALDI da **una carga**, ESI da **muchas** (hay que **deconvolucionar**).
4. **Oligómero ≠ agregado.**
5. **DLS:** mide el **radio hidrodinámico** por cómo **parpadea** la luz dispersada. **Partículas enormes o PDI alto = agregados.** En **intensidad** las grandes dominan muchísimo (∝ d⁶).
6. **SEC-MALS:** da la **masa absoluta** de cada pico de la SEC.

**Lo que puedes saltarte:** la química de la ionización (colisión electrónica, ácido-base…), la tabla de analizadores salvo el **TOF**, la tabla de enzimas de la huella peptídica, los predictores de agregación (AGGRESCAN, TANGO…) y el detalle de la ultracentrifugación.
</div>

- «(T2 p. 5)» quiere decir página 5 del PDF del Tema 2 del profesor.
- ⚠️ marca lo que **no viene en las diapositivas**, los errores de las diapositivas o de tus apuntes, y lo que conviene comprobar.
- Al final están **todos los ejercicios de examen** en los que sale algo de este tema, **copiados tal cual y resueltos enteros**, y después los **ejercicios propuestos** con sus soluciones.

# 1.¿Por qué hay que controlar la calidad?

Las técnicas de los temas siguientes (RMN, rayos X, ITC, SAXS…) son **muy caras**: horas de aparato, proteína marcada con isótopos, cristales… Antes de gastar ese dinero tienes que estar seguro de **tres cosas**, que son las preguntas de la diapositiva (T2 p. 1):

1. **¿Tengo exactamente la muestra que quiero?** Es la **identidad**: que sea mi proteína, que sea el mutante correcto y que no tenga modificaciones inesperadas.
2. **¿Oligomeriza mi muestra?** Es el **estado de oligomerización**: si va sola o en grupos de 2, 3, 4…
3. **¿Agrega?** Es la **homogeneidad**: si se está pegando en grumos que estropearán cualquier medida.

La imagen del profesor de la «chatarra» convertida en una bola compacta resume la idea: **«¡Gastemos dinero solo con muestras analizables!»** (T2 p. 16). Y además, para todas las técnicas cuantitativas, hace falta **saber exactamente la concentración**.

Para responder a cada pregunta hay técnicas de **baja resolución** (rápidas y baratas, dan la masa aproximada: SEC y SDS-PAGE) y de **alta resolución** (dan la masa exacta: espectrometría de masas).

# 2.Masa molecular a baja resolución

## 2.1 Cromatografía de exclusión molecular (SEC)

**Cómo funciona.** La columna está rellena de **bolitas porosas** (en tus apuntes, «esponjas»). Imagina un aparcamiento lleno de laberintos pequeñitos: un coche pequeño se mete por todos los recovecos y tarda mucho en salir, mientras que un camión no cabe por ninguno y cruza por el pasillo principal. En la columna pasa lo mismo: las moléculas **grandes no caben en los poros**, solo pueden ir por el espacio entre las bolitas y **salen antes**; las **pequeñas entran en los poros**, recorren mucho más volumen y **salen después**. Por eso se llama **cromatografía de exclusión molecular (SEC)** o **filtración en gel**: separa por **tamaño**, y el dato que se mide es el **volumen de elución (Ve)**, que es **menor cuanto mayor es la molécula**.

[[IMG img/emm02/f_sec.jpg 100%]]

Dos límites que conviene conocer:

- Lo **tan grande que no entra en ningún poro** sale todo junto en el **volumen de exclusión** (*void volume*, V₀). Un pico en V₀ suele ser **agregado**.
- Lo **tan pequeño que entra en todos los poros** sale todo junto al final, en el **volumen total**.

**Cómo se saca la masa: el calibrado.** El Ve depende del tamaño, pero el tamaño no es directamente la masa. Por eso se pasan **patrones de masa conocida** y se hace una **recta de calibrado de log M frente a Ve** (en la zona útil de la columna es casi una recta). Luego pasas tu proteína, mides su Ve y lees su masa en la recta.

[[IMG img/emm02/f_sec_calib.jpg 100%]]

**Dos usos** (T2 p. 3): la SEC **preparativa** sirve para **purificar** (separar tu proteína de agregados y contaminantes) y la **analítica** sirve para **medir** la masa aparente y el estado de oligomerización. Y es una técnica **nativa**: la proteína pasa plegada y con sus subunidades unidas, así que **ves el complejo entero**.

[[IMG img/emm02/d06.jpg 55%]]

<p class="cap">Diapositiva del profesor (T2 p. 3): la muestra entra en la columna, las de alta masa salen antes (Ve menor) y las de baja masa después.</p>

<div class="warn" markdown="1">
**La trampa de la SEC (sale mucho en las preguntas de «¿es consistente?»):** la SEC **no mide la masa, mide el tamaño** (el **radio hidrodinámico**, lo que ocupa la molécula al moverse en el agua con su capa de agua). El calibrado supone que tu proteína es **globular como los patrones**. Si es **alargada** o **desordenada** (una IDP, un extremo flexible, una etiqueta larga), ocupa mucho más de lo que pesa y **sale antes de lo que le tocaría: la SEC sobrestima su masa**. Y si se pega a la resina, sale tarde y **la subestima**. Por eso la SEC sola nunca es una prueba definitiva; la masa real la da el **SEC-MALS** (apartado 4.5).
</div>

## 2.2 SDS-PAGE

**Cómo funciona.** Antes de cargar la muestra se calienta con **SDS**, un detergente con carga negativa, y normalmente con **β-mercaptoetanol** o **DTT**, que rompen los **puentes disulfuro**. El SDS **desnaturaliza** la proteína, **separa las subunidades** y las recubre de cargas negativas en una cantidad **proporcional a su longitud**. Así todas tienen la misma carga por unidad de longitud y la misma forma de «churro», y en el gel de poliacrilamida, que actúa como una malla, **solo cuenta el tamaño de la cadena**: las cortas avanzan más hacia el polo +. Comparando con un **marcador** de masas conocidas sale la masa de **cada cadena** (T2 p. 4).

[[IMG img/emm02/f_sds.jpg 100%]]

La idea clave es que, como desnaturaliza y separa las subunidades, **la SDS-PAGE te da la masa de UNA cadena polipeptídica**, no la del complejo. Además, si en el carril aparece una sola banda, sabes que la muestra está **pura**.

## 2.3 SEC + SDS-PAGE = estado de oligomerización

Juntando las dos técnicas: la SEC (nativa) mide el complejo entero y la SDS-PAGE (desnaturalizante) mide una cadena. Al dividir, sale el **número de subunidades**:

[[IMG img/emm02/f_sec_sds.jpg 100%]]

Es exactamente el razonamiento del ejercicio de la **PFTMK** (EX-1): 24,7 / 12,4 ≈ 2, así que es un **homodímero**. «Homo» porque en la SDS sale **una sola banda**: las dos cadenas son iguales. Si salieran dos bandas distintas cuya suma diera la masa de la SEC, sería un **heterodímero**.

<div class="idea" markdown="1">
**Cómo redactarlo:** «La SEC es una técnica **nativa** que separa por **radio hidrodinámico** y, tras calibrar con patrones, da una masa aparente de 24,7 kDa para la proteína **plegada**. La SDS-PAGE es **desnaturalizante**: separa las subunidades y da la masa de **cada cadena** (12,4 kDa). Como 24,7/12,4 ≈ 2 y aparece una sola banda, la enzima es un **homodímero** en disolución. Sería conveniente confirmarlo con **SEC-MALS** o **AUC**, porque la SEC supone que la proteína es globular.»
</div>

# 3.Masa a alta resolución: espectrometría de masas

## 3.1 ¿Para qué hace falta tanta precisión?

La SDS-PAGE tiene un error de **varios kDa**. Eso no basta para responder a preguntas como estas (T2 p. 4):

- **¿Es esta realmente mi proteína?**
- **¿Es el mutante que quiero?** Una mutación puntual cambia la masa unas decenas de Da.
- **¿Tiene alguna modificación postraduccional** (fosforilación, oxidación, acetilación…)?

La **espectrometría de masas (MS)** mide la masa con un error de **≈ 1 Da o menos**. El ejemplo de la diapositiva (Guerra-Castellano *et al.* 2015, T2 p. 5) es el citocromo c silvestre (WT) frente al mutante **Y48pCMF**, en el que la Tyr48 se cambia por p-carboximetil-fenilalanina, que imita una fosfotirosina. En la **SDS-PAGE** los dos dan **la misma banda**; en la **MS**, el WT sale a **12 235,3** y el mutante a **12 277,9**: **Δ ≈ 43 Da**. Cuadra con el cambio químico, porque el −OH de la Tyr (17 Da) se sustituye por un −CH₂−COOH (59 Da), que suma **42 Da**.

[[IMG img/emm02/f_sds_vs_ms.jpg 100%]]

[[IMG img/emm02/d10.jpg 49%]] [[IMG img/emm02/d12.jpg 49%]]

<p class="cap">Izquierda: SDS-PAGE frente a MS de WT y Y48pCMF (T2 p. 5). Derecha: MALDI frente a ESI (T2 p. 6).</p>

Los cambios de masa que tienes que saber reconocer (⚠️ la tabla no está en las diapositivas, pero es lo que se usa para interpretar un espectro):

[[IMG img/emm02/f_shifts.jpg 92%]]

La fila importante para el examen es la del **ligando covalente**: si un fármaco forma un **enlace covalente** con la proteína, el complejo **no se separa** al ionizarlo, y la masa de la proteína **aumenta exactamente lo que pesa el fármaco** (menos lo que pierda al reaccionar, si se libera algún grupo). Se llama **aducto**. Un ligando **no covalente**, en cambio, normalmente se suelta en la ionización y verías la proteína con su masa normal. Esto es lo que se pregunta en Enero 2025 (EX-4).

## 3.2 Partes de un espectrómetro de masas

Un espectrómetro **no pesa moléculas, pesa iones**: no puede medir directamente la masa, pero sí cómo se mueve un ion en un campo eléctrico o magnético, y eso depende de la **relación masa/carga (m/z)**. Por eso la muestra pasa por cuatro partes (T2 p. 6):

[[IMG img/emm02/f_ms_esquema.jpg 100%]]

1. **Entrada:** directa, o acoplada a una cromatografía de gases (GC) o líquida (LC).
2. **Fuente de ionización:** pasa las moléculas a **iones en fase gas**. Es el paso difícil con proteínas, porque son grandes y frágiles.
3. **Analizador:** separa los iones según su **m/z**, en **vacío**. Puede haber dos en serie (MS/MS).
4. **Detector:** cuenta los iones. El resultado es el **espectro**: intensidad frente a m/z.

Fíjate en que el eje X es **m/z**, no masa: un ion de 10 000 Da con 10 cargas sale a m/z ≈ 1000.

## 3.3 Fuentes de ionización «suaves»: MALDI y ESI

Para proteínas se usan dos fuentes **suaves**, que ionizan sin romper la molécula:

[[IMG img/emm02/f_maldi_esi.jpg 100%]]

**MALDI** (*Matrix-Assisted Laser Desorption Ionization*). Mezclas la proteína con una **matriz** (una molécula orgánica pequeña que absorbe la luz del láser) y lo dejas **cristalizar** en una placa. Un **láser pulsado** calienta la matriz, que se **vaporiza** de golpe y arrastra a la proteína al gas (**desorción**), y por el camino le **transfiere un protón (H⁺)**. Como la proteína no absorbe el láser directamente, no se rompe. El resultado son iones con **casi siempre una sola carga**, [M+H]⁺. Se acopla casi siempre a un analizador **TOF** (MALDI-TOF), porque los dos funcionan por pulsos.

**ESI** (*ElectroSpray Ionization*). La muestra va **en líquido** por una aguja con **varios kV**. Sale en forma de un **spray de gotitas cargadas**. El disolvente se evapora, la gota **encoge**, sus cargas quedan cada vez más apretadas y, cuando la **repulsión entre cargas** supera a la **tensión superficial** (F<sub>Coulomb</sub> > γ, T2 p. 6), la gota **se rompe** en otras más pequeñas. Al final quedan iones de proteína con **muchas cargas**: [M+zH]^z+. Como trabaja con disoluciones, se acopla fácilmente a una **HPLC (LC/MS)**.

| | **MALDI** | **ESI** |
|---|---|---|
| Muestra | sólida, cocristalizada con matriz | **líquida** (se acopla a LC) |
| Cómo ioniza | láser → la matriz se vaporiza y cede H⁺ | spray en campo eléctrico → las gotas encogen y se rompen |
| Cargas | casi siempre **1** ([M+H]⁺) | **muchas** ([M+zH]^z+) |
| Espectro | pocos picos, fácil de leer | «peine» de picos: hay que **deconvolucionar** |
| Analizador típico | TOF | cuadrupolo, trampa, Orbitrap |

La tabla de la diapositiva T2 p. 7 (Nadler *et al.* 2017) compara cuántos péptidos de un proteoma detecta cada fuente: ESI detecta más (42 % frente a 19 %) y MALDI favorece los péptidos con **Arg** en el extremo C. Ahí sale el **GRAVY** (*grand average of hydropathy*), la media del índice de hidropatía de la secuencia del Tema 1: **positivo = hidrofóbico**. No hace falta memorizar la tabla.

## 3.4 Analizadores: basta con el TOF

La tabla de analizadores (T2 p. 7) dice qué propiedad del ion usa cada uno para separarlos: energía cinética (sector eléctrico), momento (sector magnético), estabilidad de la trayectoria (cuadrupolo), frecuencia de resonancia (trampa iónica, FT-ICR, Orbitrap) o **velocidad (TOF)**. Del único que conviene saber el fundamento es el **TOF** (*time of flight*, tiempo de vuelo):

[[IMG img/emm02/f_tof.jpg 100%]]

Todos los iones se **aceleran con el mismo campo**, así que salen con la **misma energía cinética** (E = ½mv²). Con la misma energía, los **ligeros van más rápido** y los pesados más lento, como si empujaras igual de fuerte a una pelota de ping-pong y a una de petanca. Midiendo **cuánto tardan en llegar** al detector se sabe su **m/z**. El **reflector** de la diapositiva (T2 p. 8) es un «espejo» de iones que alarga el recorrido y corrige pequeñas diferencias de energía, y así mejora la resolución.

## 3.5 Cómo leer un espectro MALDI

En un MALDI de una proteína pura no sale un solo pico. Aparecen siempre unos cuantos, y hay que saber qué es cada uno:

[[IMG img/emm02/f_maldi_spec.jpg 100%]]

- **[M+H]⁺:** el principal. Su m/z es la masa + 1 (un protón pesa ≈ 1,007 Da).
- **[M+2H]²⁺:** la misma molécula con dos protones. Sale a **(M+2)/2**, más o menos **a la mitad**.
- **[2M+H]⁺:** **dos moléculas pegadas** con un protón, al **doble**. ⚠️ Puede ser un **dímero formado en la propia ionización**, no uno real de la disolución, así que el MALDI **no sirve para demostrar que una proteína es un dímero**: para eso, SEC, SEC-MALS o AUC.
- Picos pequeños **justo a la derecha** del principal: **aductos** de matriz o de sales (Na⁺ +22, K⁺ +38).

## 3.6 ESI: la envolvente de cargas y la deconvolución

En el ESI, cada molécula puede llevar un número distinto de protones (10, 11, 12…), así que **la misma proteína sale como un «peine» de picos**: uno por cada estado de carga. A esto se le llama **envolvente de cargas** (T2 p. 18). Cuantas más cargas, menor m/z, así que **los picos de la izquierda tienen más carga**.

[[IMG img/emm02/f_esi.jpg 100%]]

**Deconvolucionar** es pasar de ese peine a **un solo pico con la masa M**. Se hace con dos picos del peine. La idea es que tienes dos ecuaciones (una por pico) y dos incógnitas (M y z):

- Un pico de m/z = **r₁** con **z₁** cargas cumple: **r₁ · z₁ = M + z₁ · m<sub>p</sub>**, donde m<sub>p</sub> ≈ 1,007 Da es la masa del protón.
- Un pico **j posiciones a su derecha** tiene **z₁ − j** cargas y m/z = **r₂**: **r₂ · (z₁ − j) = M + (z₁ − j) · m<sub>p</sub>**.

Restando una ecuación de la otra y despejando (T2 p. 18):

<div class="idea" markdown="1">
**z₁ = j · (r₂ − m<sub>p</sub>) / (r₂ − r₁)**  y después  **M = z₁ · (r₁ − m<sub>p</sub>)**

Para dos picos **vecinos**, j = 1. r₁ es el de **menor** m/z (más cargas).
</div>

**Ejemplo resuelto** con la figura de arriba. Dos picos vecinos: r₁ = 1211,79 y r₂ = 1304,94.

1. z₁ = (1304,94 − 1,007) / (1304,94 − 1211,79) = 1303,93 / 93,15 = **14,0** → el pico r₁ tiene **14 cargas** y r₂ tiene 13.
2. M = 14 × (1211,79 − 1,007) = 14 × 1210,78 = **16 951 Da** (≈ 17 kDa: es la masa de la apomioglobina de caballo).

**Truco para comprobar:** z tiene que salir un **número entero**. Si te sale 13,6, te has equivocado de pico o en las cuentas.

[[IMG img/emm02/d36.jpg 55%]]

<p class="cap">Diapositiva de la deconvolución (T2 p. 18): espectro ESI con su envolvente de cargas, el pico deconvolucionado y las fórmulas.</p>

## 3.7 Huella peptídica (basta con la idea)

Para **identificar** una proteína (por ejemplo, una banda de un gel que no sabes qué es) se usa la **huella peptídica** (T2 p. 8–9). Se **digiere** con una enzima que corta en sitios conocidos, se miden las masas de los **péptidos** por MS y se buscan en una base de datos: cada proteína da un conjunto de masas de péptidos característico, como una huella dactilar. La enzima típica es la **tripsina**, que corta **después de Lys (K) y Arg (R)**, **salvo si el siguiente residuo es Pro**. La tabla completa de la diapositiva (Arg-C, Asp-N, quimotripsina, CNBr…) no hace falta memorizarla.

⚠️ En tus apuntes pones que la tripsina corta «K R en el C-terminal» pero no pones la excepción de la **Pro**, que sí está en la tabla de la diapositiva (columna «No corta»).

# 4.Oligomerización y agregación

## 4.1 No es lo mismo

Las dos cosas significan «varias cadenas juntas», pero son muy distintas (T2 p. 10):

[[IMG img/emm02/f_olig_agreg.jpg 100%]]

- Un **oligómero** es parte del **estado nativo**: un **número fijo** de subunidades unidas por **contactos específicos**, como la hemoglobina (tetrámero). Todas las partículas son iguales (**monodisperso**) y es funcional.
- Un **agregado** suele deberse a la **desnaturalización**: las cadenas desplegadas exponen sus zonas **hidrofóbicas**, que se pegan unas con otras sin orden, igual que en el efecto hidrofóbico del Tema 1. Salen grumos de **todos los tamaños** (**polidisperso**), sin función y, muchas veces, **irreversibles**.

¿Por qué importa en el examen? Porque **un agregado estropea casi cualquier medida**. Dispersa la luz (falsea la absorbancia, la fluorescencia y el CD) y la agregación es un proceso **irreversible**, así que en un experimento de **desnaturalización** ya no hay equilibrio entre plegada y desplegada, y **la Tm que calcules no vale**. Es exactamente lo que pasa en Diciembre 2019 (EX-2).

**Métodos** (T2 p. 10): espectro **UV-Vis**, **filtración en gel (SEC)**, **electroforesis nativa**, **dispersión de luz (DLS, MALS)** y **ultracentrifugación analítica (AUC)**. La tabla de la diapositiva dice que **SEC-MALS, AUC y SANS** son las que dan a la vez separación, número de especies, **masas** y **forma** (el SANS también la estructura).

[[IMG img/emm02/d19.jpg 55%]]

<p class="cap">Diapositiva «Oligomerización y agregación» (T2 p. 10) con la tabla de qué da cada método.</p>

## 4.2 UV-Vis: la forma más barata de ver agregados

Una proteína **solo absorbe por debajo de unos 300 nm** (el pico de 280 nm es de los Trp y Tyr). Por encima de **320 nm** la absorbancia **debería ser cero**. Si hay agregados, la luz choca con esas partículas grandes y **se desvía** (**dispersión**, *scattering*). Al detector le llega menos luz, y el aparato lo interpreta como absorbancia. Por eso, con agregados, el espectro tiene una **«línea base» que sube hacia las λ cortas**, porque la dispersión de partículas pequeñas frente a λ es **∝ 1/λ⁴** (dispersión de Rayleigh: por la misma razón el cielo es azul), y **no llega a cero a 320–400 nm**.

[[IMG img/emm02/f_uv_agreg.jpg 75%]]

La diapositiva (T2 p. 11) muestra anticuerpos monoclonales estresados por calor o por congelación: las muestras estresadas tienen la línea base levantada. En el recuadro se representa en **escala log-log**, donde la dispersión se ve como una recta. ⚠️ El detalle de la pendiente (−4 para partículas pequeñas, menos negativa si son más grandes) no lo pone la diapositiva.

[[IMG img/emm02/d21.jpg 49%]]

**En la práctica:** si ves absorbancia a 320–350 nm, **centrifuga o filtra** la muestra antes de medir y **no te fíes de la concentración** calculada con A₂₈₀, porque está inflada por la dispersión.

## 4.3 Dispersión dinámica de luz (DLS)

Es la técnica de este tema que más ha salido. Según la diapositiva (T2 p. 11), es un método de **baja resolución** que mide **radios hidrodinámicos, masa molecular** (estimada) **y polidispersión**.

### Fundamento

Ilumina la muestra con un **láser** y pon un detector de lado. Las partículas **dispersan** la luz. Además se están moviendo todo el rato al azar, golpeadas por las moléculas de agua (**movimiento browniano**), así que la luz que llega al detector **parpadea** (**fluctúa**). El truco está en **cómo de rápido parpadea**: las partículas **pequeñas** se mueven **deprisa** y la intensidad cambia rápido; las **grandes** se mueven **despacio** y la intensidad cambia lento.

[[IMG img/emm02/f_dls.jpg 100%]]

La velocidad con que se mueven es el **coeficiente de difusión (D)**, y está relacionado con el radio por la **ecuación de Stokes-Einstein** (T2 p. 12):

<div class="idea" markdown="1">
**D = k<sub>B</sub>·T / (6π·η·r<sub>h</sub>)**

k<sub>B</sub>: constante de Boltzmann; T: temperatura; η: viscosidad del disolvente; **r<sub>h</sub>: radio hidrodinámico**, el radio de una esfera que difundiría igual que tu partícula, contando su capa de agua.

**Cuanto más grande, menor D (difunde más despacio).** El DLS mide D y de ahí saca r<sub>h</sub>.
</div>

### La función de autocorrelación

¿Cómo se mide «lo rápido que parpadea»? Se compara la señal con **ella misma un tiempo τ después**. Si τ es muy corto, la partícula casi no se ha movido y la señal es casi igual: **correlación alta**. Si τ es largo, ya se ha movido y no se parece en nada: **correlación cero**. La curva de la correlación frente a τ (**función de autocorrelación**) cae antes para partículas pequeñas y más tarde para las grandes. **Del tiempo al que cae sale D, y de D sale r<sub>h</sub>.**

[[IMG img/emm02/f_dls_corr.jpg 80%]]

Lo que hay que mirar en la curva (T2 p. 12):

- **Línea base:** al final tiene que quedar **plana en cero**. Si no, algo va mal.
- **Amplitud** (el valor al principio, o **intercepto**): entre 0 y 1. Se acepta de **0,2 a 0,9**; lo normal es **0,4–0,8**. Muy baja = poca señal (muestra muy diluida, fluorescencia); más de 1 = fluctuaciones del número de partículas (algo grande entra y sale del haz).

[[IMG img/emm02/d24.jpg 49%]] [[IMG img/emm02/d26.jpg 49%]]

<p class="cap">Izquierda: tipos de función de autocorrelación (T2 p. 12). Derecha: artefactos comunes (T2 p. 13).</p>

### Artefactos (T2 p. 13)

[[IMG img/emm02/f_dls_artef.jpg 100%]]

- **Polvo:** línea base irregular o ausente, mal ajuste, PDI alto. → Filtra la muestra y limpia la cubeta.
- **Burbujas:** malos ajustes, intensidades muy altas o muy bajas, PDI alto. → Desgasifica y no agites.
- **Agregación y sedimentación:** intensidades elevadas, **caída gradual con un «hombro» alargado** y **la línea base no se estabiliza**. Es lo que se ve en el ejemplo de **SET/TAF-1β A205C** (T2 p. 15), donde el profesor apunta a mano «burbuja».

[[IMG img/emm02/d29.jpg 55%]]

<p class="cap">Ejemplo del profesor (T2 p. 15): SET/TAF-1β WT, con curvas limpias y superpuestas, frente al mutante A205C, con una curva con hombro anotada como «burbuja».</p>

### ¡Ojo con las representaciones! Número, volumen e intensidad

Este es el punto en el que más se equivoca la gente. La luz que dispersa una partícula pequeña crece **muchísimo** con su tamaño: la **intensidad dispersada es ∝ d⁶** (con el doble de diámetro dispersa 64 veces más). El volumen es ∝ d³. Así que la misma muestra se ve totalmente distinta según cómo la representes (T2 p. 13):

[[IMG img/emm02/f_dls_nvi.jpg 100%]]

Si tienes **el mismo número** de partículas de **5 nm** y de **50 nm** (diámetro 10 veces mayor):

- en **número**, los dos picos son iguales (1 : 1);
- en **volumen**, el de 50 nm es **1000 veces** mayor (10³);
- en **intensidad**, que es lo que mide de verdad el aparato, el de 50 nm es **un millón de veces** mayor (10⁶) y el pequeño **ni se ve**.

**Consecuencia para interpretar gráficas:** en una distribución **por intensidad**, un pico grande de agregados **no significa que haya muchos**: basta una cantidad minúscula para dominar la señal. Y al revés: si en intensidad casi todo es el pico pequeño, la muestra está **muy limpia**. Para decir **cuánta** proteína está agregada, mira la distribución en **volumen** o en **número**.

[[IMG img/emm02/d25.jpg 49%]] [[IMG img/emm02/d27.jpg 49%]]

<p class="cap">Izquierda: la diapositiva «OJO con las representaciones» (T2 p. 13). Derecha: modelos de ajuste (T2 p. 14).</p>

### Dos formas de ajustar: cumulantes o distribución

- **Radio cumulante** (*cumulant*): ajusta **un solo tamaño medio**, con una distribución **gaussiana** alrededor. Es para muestras **monodispersas** y da el **tamaño promedio** de las partículas y el **PDI**.
- **Distribución de tamaños:** no supone ninguna forma y puede dar **varias poblaciones** (por ejemplo, monómero + agregados) con su **proporción**. Es para muestras **polidispersas**.

### Índice de polidispersión (PDI)

El PDI dice **cómo de distintos entre sí** son los tamaños de la muestra: **cuanto más bajo, más homogénea** (T2 p. 14).

[[IMG img/emm02/f_pdi.jpg 100%]]

Con un **PDI alto** hay que sospechar (T2 p. 14) que la proteína está **desplegándose** (desplegada es más heterogénea: en el ejemplo, nativa PDI = 0,17 y desplegada PDI = 0,29), que hay **agregados**, que conviven **varias especies** (monómero y dímero, por ejemplo) o que hay **contaminantes**.

<div class="warn" markdown="1">
⚠️ **Posible error en la diapositiva (T2 p. 14):** define el PDI como **M̄w / M̄n** (masa media ponderada / masa media numérica). Ese cociente es la **dispersidad de los polímeros** y siempre vale **≥ 1** (1 = todas iguales). Pero la escala de colores de la misma diapositiva va de < 0,1 a > 1, que es la del **PDI del DLS**, un número de **0 a 1** que sale del **ajuste por cumulantes** (PDI = (σ/media)², anchura relativa de la distribución). En el examen usa la **escala de 0 a 1** y di que **más bajo = más monodispersa**.

⚠️ **Errores en tus apuntes (TEMA_2_Javier.pdf):**

- Pones «cuando PDI > 3». Es **> 0,3**: a partir de ahí la muestra se considera polidispersa.
- Pones que el PDI es «cuanto más cercano a 1, más dispersa». Con la escala del DLS es correcto, pero no cuadra con la fórmula M̄w/M̄n que copias justo al lado (en esa, 1 = homogénea). Quédate con la escala de 0 a 1.
- Pones «ESI-S»: es **ESI-MS**.
</div>

## 4.4 SEC-MALS: la masa absoluta

El **MALS** (*Multi-Angle Light Scattering*, dispersión de luz **estática** multiángulo) mide **cuánta luz** se dispersa (no cómo parpadea, que es lo del DLS) **a varios ángulos** (T2 p. 19). Para partículas del tamaño de una proteína, **la intensidad dispersada es proporcional a la masa molar × la concentración**. Si además sabes la concentración (con un detector de **índice de refracción** o de UV), sacas la **masa molar absoluta**, **sin patrones y sin suponer ninguna forma**.

Si se pone el MALS **a la salida de una SEC (SEC-MALS)**: la SEC **separa** las especies y el MALS **da la masa de cada pico**. Se representa la masa molar calculada en cada punto del pico:

[[IMG img/emm02/f_secmals.jpg 85%]]

- Una **línea plana** sobre un pico → todas las moléculas de ese pico pesan lo mismo (**homogéneo**).
- Una línea **inclinada** → mezcla de especies que no se han separado bien (por ejemplo, monómero y dímero en equilibrio rápido).

**El ejemplo del profesor** (Folta-Stogniew y Williams 1999, T2 p. 19) es la **enolasa de levadura**, que pesa unos 47 kDa por subunidad (⚠️ este dato no está en la diapositiva). **Con Mg²⁺** la masa promedio es **91,8 kDa** → es un **dímero**. **Con EDTA** (que secuestra el Mg²⁺) baja a **82,6 kDa** → parte de los dímeros **se disocian**: es una mezcla de dímero y monómero, y la masa promedio queda entre las dos. Conclusión: **el Mg²⁺ estabiliza el dímero**.

[[IMG img/emm02/d37.jpg 55%]]

<p class="cap">SEC-MALS de la enolasa con Mg²⁺ y con EDTA (T2 p. 19).</p>

**Por qué es tan útil en el examen:** es la respuesta a casi todos los «¿qué experimento harías para confirmar el estado de oligomerización?». La SEC sola depende de la forma; el SEC-MALS no.

## 4.5 Ultracentrifugación analítica (AUC): solo la idea

Se centrifuga la muestra a velocidades enormes (50 000 rpm) y se sigue con un sistema óptico **cómo se va al fondo** (T2 p. 15–16). Hay dos modos:

[[IMG img/emm02/f_auc.jpg 70%]]

- **Velocidad de sedimentación:** se mide **lo rápido que avanza el «frente»** de proteína hacia el fondo. Da el **coeficiente de sedimentación (s)**, que depende de la **masa y de la forma**. Sirve para ver **cuántas especies** hay (monómero, dímero, agregados) y en qué proporción.
- **Equilibrio de sedimentación:** a velocidad más baja, la sedimentación y la **difusión** se compensan y se llega a un **gradiente estable**. Depende **solo de la masa** (de la «masa de flotación»), no de la forma → da la **masa absoluta**.

[[IMG img/emm02/d31.jpg 49%]]

<p class="cap">Velocidad de sedimentación frente a equilibrio de sedimentación (T2 p. 16).</p>

# 5.Chuleta: qué técnica responde a cada pregunta

| Pregunta | Técnica | Qué te da | Ojo |
|---|---|---|---|
| ¿Está pura? | **SDS-PAGE** | bandas = cadenas distintas | baja resolución (± kDa) |
| ¿Cuánto pesa una cadena? | **SDS-PAGE** (aprox.) / **MS** (exacta) | masa de la cadena | |
| ¿Cuánto pesa el complejo nativo? | **SEC** (aparente) | masa aparente por calibrado | depende de la **forma** |
| ¿Cuántas subunidades? | **SEC ÷ SDS**; mejor **SEC-MALS** o **AUC** | n | |
| ¿Es mi proteína / mi mutante? ¿Tiene PTM? | **MS** (ESI o MALDI) | masa ± 1 Da; Δ de masa | |
| ¿El ligando se une covalentemente? | **MS** | aducto: M + M<sub>ligando</sub> | |
| ¿Qué proteína es esta banda? | **huella peptídica** (digestión + MS) | identidad | |
| ¿Hay agregados? | **UV-Vis** (A₃₂₀–₄₀₀ ≠ 0), **DLS**, pico en V₀ de la SEC | presencia de partículas grandes | en DLS-intensidad dominan las grandes |
| ¿Es homogénea? | **DLS** (PDI) | PDI < 0,1 mono; > 0,3 poli | |
| ¿Masa absoluta de cada especie? | **SEC-MALS**, **AUC** (equilibrio) | M sin suponer forma | |

# 6.Ejercicios de examen resueltos

Aquí están **todos** los ejercicios de tus documentos que tienen algo del Tema 2, **tal cual salen en el examen** (enunciado copiado y gráficas redibujadas en digital) y **resueltos enteros**, apartado por apartado. Muchos mezclan técnicas de otros temas: de esas te explico lo justo para resolverlas, y las repasaremos con más fondo en su tema.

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

##### EX-2 · Diciembre 2019, pregunta 2 completa · Dominio N-terminal α/β de una proteína de membrana · 3 puntos

<div class="enun" markdown="1">
**2.** Un grupo de científicos holandeses quiere estudiar la **oligomerización** de proteína de **40 kDa** que contiene un dominio N-terminal α/β seguido de **dos hélices de transmembrana separadas por 17 residuos** y, finalmente, un segmento C-terminal intrínsecamente desordenado que, según algunos autores, interacciona con el dominio C-terminal. Atendiendo a análisis previos de mutagénesis dirigida, en los que las mutaciones que afectan a la oligomerización se encuentran en el dominio N-terminal, deciden hacer una construcción del mismo eliminando por deleción génica el resto del gen.

Hacen entonces un análisis de estabilidad mediante midiendo la fluorescencia de la proteína a 345 nm, con el resultado que se muestra a la derecha e incluyendo el valor de T<sub>m</sub> que obtienen con la siguiente fórmula para la constante del equilibrio del plegamiento:

**K = (Y<sub>F</sub> − Y) / (Y − Y<sub>UF</sub>)**

Donde Y<sub>F</sub> es la fluorescencia de la forma plegada cuyo valor asumen el extrapolado a 280 K e Y<sub>UF</sub> sería la correspondiente a la forma desplegada, asignándosele un valor extrapolado a 380 K.
</div>

[[IMG img/emm02/ex_dic19_fluo.jpg 62%]]
<p class="cap">Fluorescencia a 345 nm frente a la temperatura, redibujada del examen (valores aproximados).</p>

<div class="enun" markdown="1">
Hacen entonces un análisis mediante calorimetría diferencial de barrido (**DSC**), con el resultado de la derecha.
</div>

[[IMG img/emm02/ex_dic19_dsc.jpg 62%]]
<p class="cap">DSC redibujada del examen (valores aproximados).</p>

<div class="enun" markdown="1">
Cuando miden la disolución de la proteína por dispersión dinámica de luz (**DLS**) tras los experimentos anteriores, el diámetro promedio de las partículas es superior a **1 µm**.

Explique, de forma breve y razonada, a qué se debe la aparente discrepancia de los resultados obtenidos mediante las dos técnicas, indicando si alguno(s) de los distintos valores de T<sub>m</sub> sería correcto.

*(Puntuación máxima: 3,0 puntos)*
</div>

⚠️ El enunciado dice que el segmento C-terminal «interacciona con el dominio C-terminal»; por el contexto debería ser el **N-terminal**.

**De qué tema es cada parte:** la clave es el **DLS** y la **agregación**, de este tema. La fluorescencia y la DSC las veremos a fondo en los **Temas 3 y 9**, pero con lo que sabes ya se resuelve **entera**.

**Cómo se razona, paso a paso:**

1. **Empieza por el dato más fuerte, el DLS.** Una proteína de 40 kDa (y aquí solo su dominio N-terminal, más pequeño todavía) tiene un diámetro de **unos pocos nm**. Partículas de **más de 1 µm** son **cientos de veces** más grandes: son **agregados**. Y como el DLS se midió **después** de calentar, la proteína **ha agregado durante los experimentos**.
2. **¿Por qué agrega?** La construcción es un dominio **aislado** de una proteína de membrana: le han quitado las hélices transmembrana y el segmento C-terminal que interacciona con él. Es probable que deje **zonas hidrofóbicas expuestas** que en la proteína completa estaban tapadas. Al calentar, se despliega, expone más zonas hidrofóbicas y **se pega con otras cadenas** (efecto hidrofóbico).
3. **Mira la fluorescencia (figura A).** No hay una **sigmoide** (dos mesetas unidas por una transición), que es lo que da un despliegue cooperativo de dos estados. La intensidad **baja de forma casi lineal** con ondulaciones. Una bajada así se explica por el **apagamiento térmico** normal de la fluorescencia y por la **pérdida de proteína** de la disolución al agregar y precipitar (menos moléculas en el haz).
4. **¿De dónde sale entonces la Tm = 347,1 K?** De la fórmula de **dos estados**, con unas Y<sub>F</sub> e Y<sub>UF</sub> **extrapoladas** de una recta (194,91 a 280 K y 43,84 a 380 K). Con esa fórmula, la «Tm» es simplemente el punto donde la curva pasa por la mitad, **(194,91 + 43,84)/2 ≈ 119**, y en la gráfica eso ocurre hacia **320 K** (donde apunta la flecha). Es un número **sin significado físico**: sale de dividir una recta por la mitad. ⚠️ **Posible error en el enunciado:** la flecha marca unos **320 K**, pero la etiqueta dice **347,1 K**. Puede que sea a propósito, para ver si lo detectas. En cualquier caso, ese valor no vale.
5. **Mira la DSC.** Salen **varias** «transiciones» (Tm1 ≈ 282 K, Tm2 ≈ 323 K, Tm3 ≈ 338 K), pequeñas, una de ellas **hacia abajo** (un proceso que **desprende calor**, que es típico de la agregación y no del despliegue, que absorbe calor), y una capacidad calorífica que **cae** sin parar a alta temperatura. Una proteína que se despliega en dos estados daría **un solo pico endotérmico** con líneas base razonables antes y después.
6. **Conclusión sobre la Tm.** La Tm de equilibrio solo tiene sentido si el despliegue es **reversible** (plegada ⇌ desplegada). La agregación lo hace **irreversible**: hay una tercera especie (el agregado) que va «robando» proteína del equilibrio. Por eso las Tm de las dos técnicas **no coinciden** y **ninguna** es una Tm termodinámica válida; como mucho son **temperaturas aparentes** a las que pasa algo (como el inicio de la agregación).

> **Respuesta de 10:** El DLS posterior a los experimentos muestra partículas de **más de 1 µm**, mucho mayores que una proteína de 40 kDa (unos pocos nm): la proteína **ha agregado** al calentarla. Es esperable, porque el dominio N-terminal aislado ha perdido las hélices transmembrana y el segmento C-terminal que interaccionaba con él, y probablemente expone **superficies hidrofóbicas** que, al desplegarse, favorecen la asociación inespecífica entre cadenas. Por eso la fluorescencia a 345 nm **no muestra una transición sigmoide** sino un descenso casi lineal, que se explica por el **apagamiento térmico** y por la **pérdida de proteína soluble** al agregar. La Tm = 347,1 K resulta de aplicar el modelo de **dos estados** con líneas base **extrapoladas** a una curva sin transición, así que no tiene significado (además, el punto medio de la curva está hacia 320 K, no en 347 K). La DSC tampoco muestra un pico endotérmico único, sino varias señales pequeñas (alguna **exotérmica**, típica de la agregación) y una línea base que cae a alta temperatura. Las dos técnicas discrepan porque **el proceso es irreversible**: no hay equilibrio entre la forma plegada y la desplegada, condición necesaria para definir la Tm y para usar K = (Y<sub>F</sub> − Y)/(Y − Y<sub>UF</sub>). **Ningún valor de Tm es correcto** como parámetro termodinámico; como mucho son temperaturas **aparentes**. Habría que repetir el estudio en condiciones que eviten la agregación (menor concentración, aditivos, detergente o la proteína completa en nanodiscos) y comprobar la **reversibilidad** (enfriar y volver a medir) y la ausencia de agregados por **DLS** antes y después.

⚠️ **Error en la respuesta de los compañeros** (Comp. p. 8): dicen que «los Tm correctos se corresponden con los del DSC, pues muestra cada cambio sin que el oligómero interfiera». No es así: la DSC **también** está afectada por la agregación (las señales exotérmicas y la línea base que cae lo demuestran) y una DSC irreversible **no da Tm termodinámicas**. Además llaman «oligómeros» a lo que son **agregados**.

##### EX-3 · SLR1 y OsGID1/GA (grupo de Katoh) · ejercicio 13 de VIOQUE_3, pregunta completa (pp. 13–14)

<div class="enun" markdown="1">
Durante la última década se ha avanzado en el conocimiento de las rutas de señalización mediadas por giberelina (GA), en las que están implicado su receptor (**OsGD1**), la proteína DELLA (**SLR1**, inhibidor de OsGD1:GA) y la proteína tipo F-box **GID2**. El equipo de Katoh ha estudiado mediante cromatografía de exclusión molecular (SEC) diversos complejos OsGD1/GA/SLR1 utilizando **diversas construcciones** de las proteínas fusionadas a etiquetas de tiorredoxina (Trx), entre ellas diversas **especies de SLR1 truncadas**.

**i.** Explique muy brevemente el fundamento de la técnica e interprete las gráficas. **(1 puntos)**

**ii.** ¿Qué experimento bioquímico usaría de control para este experimento? **(0.5 puntos)**
</div>

[[IMG img/emm02/ex_slr1_sec.jpg 80%]]
<p class="cap">Cromatogramas de SEC redibujados del examen (volúmenes aproximados). Arriba, las flechas de los patrones.</p>

<div class="enun" markdown="1">
**iii.** Tras analizar los resultados, dicho equipo decide profundizar en la interacción OsGD1:SLR1(M28-A112). Para ello realizan el experimento que se muestra debajo. Explique lo más brevemente posible el fundamento de la técnica utilizada y lo que pueda deducir de los resultados de la gráfica. **(1 punto)**
</div>

[[IMG img/emm02/ex_slr1_itc.jpg 62%]]
<p class="cap">Termogramas de ITC redibujados del examen (forma aproximada).</p>

<div class="enun" markdown="1">
**iv.** ¿Hay algún dato que se pueda obtener con la técnica pero que le es imposible deducir en esta representación? Razone la respuesta indicando qué datos necesita conocer. **(0.5 puntos)**
</div>

«OsGD1» es como lo escribe el enunciado; la proteína se llama **OsGID1**.

**De qué tema es cada parte:** i y ii son de este tema (SEC). iii y iv son de **ITC** (Tema 10): te los resuelvo también aquí con lo justo de la técnica.

###### Apartados i y ii: la SEC

**Cómo leer la figura:** cada fila es un cromatograma (absorbancia frente al **volumen de elución**, de 10 a 20 mL). Arriba están las flechas de los **patrones** (134, 67, 43 y 25 kDa): cuanto más a la izquierda, más grande. Las filas van por parejas: cada construcción de SLR1 **sola** y, debajo, **mezclada con Trx-GID1 y GA**. La primera fila es **Trx-GID1 sola**.

**Cómo se razona:**

1. **¿Qué buscas?** Si dos proteínas se unen, el complejo es **más grande** que cada una, así que **sale antes** (pico desplazado a **menor Ve**). Si no se unen, la mezcla da los dos picos de siempre, en su sitio.
2. **Compara cada pareja**, fijándote en dónde sale el pico de **GID1** (≈ 13,6 mL en la primera fila) y el de cada SLR1 sola:
   - **M1-H327** (sola ≈ 11,7 mL): en la mezcla el pico principal sale a ≈ 11,6 mL y **el de GID1 casi desaparece** → GID1 está **dentro del complejo**: **se une**.
   - **M1-A172** (sola ≈ 12,9 mL): en la mezcla el pico se adelanta a ≈ 12,5 mL → **se une**.
   - **M1-E104** (sola ≈ 14,2 mL): en la mezcla el pico sigue en ≈ 14,2 mL, **sin desplazarse**, y GID1 sigue libre → **no se une**.
   - **M28-A112** (sola ≈ 14,8 mL): en la mezcla sale un pico a ≈ 13,5 mL, **antes** que las dos proteínas solas → **se une**.
3. **¿Qué región hace falta?** M28-A112 se une y le faltan los 27 primeros residuos: **el extremo 1–27 no hace falta**. M1-E104 **no** se une y solo le faltan, respecto a A112, los residuos **105–112**: **esa zona es imprescindible**. Así, **la región mínima de unión a GID1 está entre los residuos 28 y 112**, en el extremo N-terminal de SLR1 (donde están los motivos **DELLA y TVHYNP**; ⚠️ lo de los motivos no está en el enunciado, es del paper de Sato *et al.*, grupo de Katoh). Por eso los autores eligen **M28-A112** para la ITC del apartado iii.
4. **Un detalle fino que da nota:** la región N-terminal de las DELLA es **intrínsecamente desordenada**. Una IDP tiene un radio hidrodinámico **mayor** que una globular de la misma masa, así que **sale antes de lo que le tocaría** y la SEC **sobrestima su masa**. Por eso aquí la SEC sirve para ver **si** hay complejo (comparando los Ve), pero no para calcular su masa ni su estequiometría con el calibrado.

> **Respuesta de 10 (i):** La SEC separa las moléculas en estado **nativo** según su **radio hidrodinámico**: las grandes no penetran en los poros de la resina y eluyen a **menor volumen**. Si dos proteínas forman un complejo estable, este eluye **antes** que cada componente por separado y el pico de la proteína libre disminuye. Con **M1-H327, M1-A172 y M28-A112**, la mezcla con Trx-GID1 + GA da un pico a **menor volumen de elución** que las proteínas aisladas (o desaparece el pico de GID1 libre): se forma el complejo **GID1/GA/SLR1**. Con **M1-E104** el pico no se desplaza y GID1 sigue libre: **no hay unión**. Por tanto, el extremo 1–27 es prescindible y los residuos **105–112 son necesarios**: la región **28–112** del N-terminal de SLR1 es la que basta para unirse a GID1:GA (por eso se usa después en la ITC). Como esa región es probablemente **desordenada**, su Ve no refleja bien su masa (la SEC la sobrestimaría), así que aquí la técnica se usa de forma **cualitativa** (se une / no se une), no para calcular masas.

> **Respuesta de 10 (ii):** Controles necesarios:
>
> - Pasar **Trx sola** mezclada con GID1/GA, para descartar que el desplazamiento se deba a la **etiqueta** y no a SLR1. Todas las proteínas llevan Trx, así que es el control clave.
> - Repetir las mezclas **sin GA**: si la unión depende de la giberelina, no debe formarse el complejo.
> - Analizar las **fracciones** del pico desplazado por **SDS-PAGE**, para comprobar que contienen **las dos proteínas** (las bandas de Trx-GID1 y Trx-SLR1 tienen masas distintas).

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

⚠️ **Sobre la respuesta de los compañeros** (VIOQUE_3 p. 14):

- En **i** dicen que el volumen de elución es el mismo en todos los casos «excepto en el de M28-A112». No es así: también se desplazan (o desaparece el pico de GID1 libre) con **M1-H327 y M1-A172**; la que **no** se une es **M1-E104**. Y ese resultado es justo el que da información: dice que los residuos 105–112 son necesarios.
- Dicen que la Trx «no afecta en nada en la elución». Afecta, porque **suma masa y tamaño**; lo que hay que demostrar con un control es que **no se une** a GID1.
- En **ii** proponen un **Western blot** «para comprobar que cada eluyente corresponde a los tamaños correctos». Es un control flojo: si usas un anticuerpo anti-Trx, **reconoce las dos proteínas** (las dos llevan Trx) y no te dice que se unan entre ellas. Los controles importantes son **Trx sola** y **sin GA**.
- En **iii** dicen que la ITC «pasa de exotérmica a endotérmica al saturarse». Lo que **se ve** es cierto (al principio la señal neta es casi nula o algo exotérmica y al final los picos son endotérmicos), pero la explicación no: la **unión** es exotérmica siempre; lo que cambia es **cuánta unión hay** en cada inyección. Al saturarse **ya no hay unión** y solo queda el **calor de dilución**, que aquí es endotérmico y se resta como línea base.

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

# 7.Ejercicios propuestos

##### P1 · Deconvolución de un espectro ESI

<div class="enun" markdown="1">
En el espectro ESI-MS de una proteína aparecen, entre otros, dos picos **vecinos** a **m/z = 1301,46** y **m/z = 1431,51**. (a) ¿Cuántas cargas tiene cada uno? (b) Calcula la masa de la proteína (m<sub>p</sub> = 1,007 Da). (c) ¿A qué m/z saldría el ion con 9 cargas?
</div>

##### P2 · SEC + SDS-PAGE

<div class="enun" markdown="1">
Calibras una columna de SEC con patrones: aldolasa (158 kDa) a **10,9 mL**, conalbúmina (75 kDa) a **12,2 mL** y ovoalbúmina (44 kDa) a **13,2 mL**. Tu proteína eluye a **11,6 mL**. En SDS-PAGE da **una sola banda de 27 kDa**. (a) Estima su masa nativa interpolando entre los dos patrones más cercanos (en escala log). (b) ¿Cuál es su estado de oligomerización? (c) Un compañero dice que, como la masa no sale un múltiplo exacto de 27, «la SEC está mal». ¿Qué le contestas? ¿Qué técnica usarías para confirmarlo?
</div>

##### P3 · Leer un MALDI

<div class="enun" markdown="1">
El MALDI-TOF de una proteína pura da picos a **m/z = 4283,5**, **8565,8** y **17 130,6**, siendo el de 8565,8 el más intenso. (a) Asigna cada pico. (b) ¿Cuál es la masa de la proteína? (c) Un compañero concluye por el pico a 17 130,6 que la proteína es un dímero. ¿Tiene razón?
</div>

##### P4 · ¿Es mi mutante?

<div class="enun" markdown="1">
Tu proteína silvestre tiene una masa deconvolucionada (ESI) de **23 450,2 Da**. Has preparado el mutante **C85S**. Las masas que obtienes en tres lotes distintos son: lote 1, **23 434,1**; lote 2, **23 530,2**; lote 3, **23 450,0**. Datos: masa de residuo de Cys = 103,14 Da y de Ser = 87,08 Da. (a) ¿Qué Δ de masa esperas para C85S? (b) ¿Qué ha pasado en cada lote? (c) ¿Podrías haberlo visto con una SDS-PAGE?
</div>

##### P5 · DLS: número, volumen e intensidad

<div class="enun" markdown="1">
El DLS de una proteína da dos picos: **d = 7 nm** y **d = 200 nm**. En la distribución por **intensidad**, el pico de 200 nm es el **60 %** de la señal. (a) ¿Significa que el 60 % de la proteína está agregada? Razónalo. (b) ¿Qué distribución mirarías para saber cuánta proteína está agregada? ¿Qué esperas ver? (c) El PDI es 0,45. ¿Qué indica? ¿Qué modelo de ajuste usarías?
</div>

##### P6 · UV-Vis y concentración

<div class="enun" markdown="1">
Mides el espectro de tu proteína para calcular la concentración con A₂₈₀. A **340 nm** la absorbancia es **0,08** (debería ser 0) y sube de forma continua hacia 250 nm. (a) ¿Qué está pasando y por qué? (b) ¿Puedes fiarte de la concentración calculada con A₂₈₀? (c) ¿Qué harías antes de medir por RMN?
</div>

##### P7 · SEC-MALS

<div class="enun" markdown="1">
En un SEC-MALS de una proteína cuya cadena pesa **36 kDa** (por MS), el pico principal da una masa **constante de 73 kDa** a lo largo del pico, y aparece un pico pequeño en el **volumen de exclusión** con una masa de **varios MDa**. (a) Interpreta los dos picos. (b) La SEC sola (con calibrado) había dado 110 kDa para el pico principal. ¿Cómo explicas la diferencia? (c) Si en lugar de una línea plana, la masa hubiera bajado de 73 a 40 kDa a lo largo del pico principal, ¿qué significaría?
</div>

##### P8 · Diapositiva de Guerra-Castellano (T2 p. 5)

<div class="enun" markdown="1">
Con la figura de SDS-PAGE frente a MS del citocromo c WT y Y48pCMF: (a) ¿por qué en la SDS-PAGE no se distinguen? (b) Calcula el Δ de masa con los valores de la MS y explica a qué se debe. (c) Si la Tyr48 se hubiera **fosforilado** de verdad, ¿qué Δ habrías esperado?
</div>

##### P9 · Artefactos del DLS

<div class="enun" markdown="1">
Mides por DLS tres muestras de la misma proteína y obtienes estas funciones de autocorrelación: (A) amplitud 0,75, caída única y línea base plana; (B) amplitud 0,7, caída principal en el mismo sitio que A, pero con un **hombro alargado a τ largos** y la línea base **no llega a cero**; (C) amplitud 0,8 y línea base con **ruido irregular** después de la caída. (a) ¿Qué ha pasado en cada una? (b) ¿Qué harías para arreglar B y C? (c) ¿Cuál de las tres usarías para un experimento de SAXS?
</div>

##### P10 · Integra técnicas (estilo examen)

<div class="enun" markdown="1">
Para una proteína nueva tienes estos datos: SDS-PAGE, una banda de **30 kDa**; ESI-MS, **30 142 Da**; SEC con calibrado, **95 kDa**; DLS, **r<sub>h</sub> = 4,3 nm**, **PDI = 0,12**; SEC-MALS, **61 kDa**, constante en el pico. (a) ¿Cuál es su estado de oligomerización? (b) ¿Por qué la SEC da 95 kDa? ¿Qué te dice de la forma de la proteína? (c) ¿Está la muestra en condiciones para un experimento de ITC? Razónalo.
</div>

##### P11 · Oligómero o agregado

<div class="enun" markdown="1">
Calientas una proteína monomérica a 60 °C durante 10 minutos y la pasas por SEC. Antes salía un pico a 14 mL; ahora sale un pico más pequeño a 14 mL y otro a **8 mL**, que es el **volumen de exclusión** de la columna. (a) ¿Qué es el pico a 8 mL? ¿Es un oligómero? (b) ¿Qué técnicas usarías para confirmarlo? (c) Si después enfrías la muestra y la vuelves a pasar, el pico a 8 mL sigue ahí. ¿Qué te dice eso?
</div>

<div class="newpage"></div>

# 8.Soluciones de los ejercicios propuestos

**P1.** (a) El de menor m/z tiene más cargas: r₁ = 1301,46 y r₂ = 1431,51. z₁ = (1431,51 − 1,007)/(1431,51 − 1301,46) = 1430,50/130,05 = **11,0**. El pico a 1301,46 tiene **11 cargas** y el de 1431,51, **10**. (b) M = 11 × (1301,46 − 1,007) = **14 305 Da** (es la lisozima de clara de huevo, ⚠️ dato que no hace falta saber). Comprobación: 10 × (1431,51 − 1,007) = 14 305 ✓. (c) m/z = (14 305 + 9 × 1,007)/9 = **1590,5**.

**P2.** (a) Entre aldolasa (log 158 = 2,199; 10,9 mL) y conalbúmina (log 75 = 1,875; 12,2 mL): pendiente = (1,875 − 2,199)/(12,2 − 10,9) = −0,249 por mL. A 11,6 mL: log M = 2,199 − 0,249 × 0,7 = 2,025 → **M ≈ 106 kDa**. (b) 106/27 ≈ **3,9 ≈ 4** → **homotetrámero** (una sola banda = cadenas iguales). (c) Que la SEC **no mide la masa sino el tamaño**: da una masa **aparente** que solo es exacta si la proteína es globular como los patrones. Una diferencia del 2 % es normal; incluso si saliera 130 kDa podría ser un tetrámero alargado. Para confirmarlo: **SEC-MALS** (masa absoluta sin suponer forma) o **AUC** en equilibrio.

**P3.** (a) 8565,8 = **[M+H]⁺** (el más intenso); 4283,5 = **[M+2H]²⁺** ((8564,8 + 2,014)/2 = 4283,4 ✓); 17 130,6 = **[2M+H]⁺** (2 × 8564,8 + 1,007 = 17 130,6 ✓). (b) **M = 8565,8 − 1,007 ≈ 8564,8 Da** (es la ubicuitina, ⚠️ no hace falta saberlo). (c) **No.** En MALDI aparecen dímeros **formados durante la ionización** al concentrarse la proteína en los cristales; el pico [2M+H]⁺ no prueba que en disolución sea un dímero. Para eso: **SEC-MALS**, **AUC** o SEC + SDS-PAGE.

**P4.** (a) C→S cambia un −SH por un −OH: Δ = 87,08 − 103,14 = **−16,06 Da** → se espera **23 434,1 Da**. (b) **Lote 1:** 23 434,1 → es **el mutante correcto**. **Lote 2:** 23 530,2 − 23 450,2 = **+80** → es la proteína **silvestre fosforilada** (no es el mutante: ⚠️ comprueba que no te hayas equivocado de plásmido). **Lote 3:** 23 450,0 ≈ masa del **silvestre** → la mutagénesis **no ha funcionado** (o se han mezclado tubos). (c) **No:** la SDS-PAGE tiene un error de ± 1–2 kDa y no distingue diferencias de 16 o de 80 Da.

**P5.** (a) **No.** La intensidad es ∝ d⁶: una partícula de 200 nm dispersa (200/7)⁶ ≈ **5 × 10⁸ veces** más que una de 7 nm. Un 60 % de la intensidad puede corresponder a un número **minúsculo** de agregados. (b) La distribución en **volumen** (o en masa) o en **número**. Lo esperable es que el pico de 7 nm sea **casi el 100 %** y el de 200 nm, una fracción pequeñísima. (c) PDI 0,45: muestra **polidispersa** (0,3–0,5), varias poblaciones. El ajuste por cumulantes (un solo tamaño medio) **no vale**: hay que usar el de **distribución de tamaños**. Y hay que limpiar la muestra (centrifugar, filtrar o pasarla por SEC) antes de otras técnicas.

**P6.** (a) Hay **partículas grandes (agregados o polvo)** que **dispersan la luz**. La proteína no absorbe a 340 nm; la «absorbancia» es luz desviada que no llega al detector. Sube hacia las λ cortas porque la dispersión es ∝ 1/λ⁴. (b) **No:** a 280 nm también hay dispersión sumada a la absorción, así que la A₂₈₀ está inflada y la concentración saldría **sobrestimada**. Como mínimo habría que corregir restando la contribución de la dispersión. (c) **Centrifugar o filtrar** (o pasar por SEC), volver a medir el espectro hasta que A₃₄₀ ≈ 0, y comprobar por **DLS** que la muestra es monodispersa.

**P7.** (a) Pico principal: 73/36 ≈ **2** → **dímero**, y **homogéneo**, porque la masa es constante a lo largo de todo el pico. Pico en el volumen de exclusión con varios MDa: **agregados** (pocos, porque el pico es pequeño). (b) La SEC supone una forma globular. Si da **más** masa (110) que el MALS (73), es que el dímero es **alargado** o tiene **zonas desordenadas**: su radio hidrodinámico es mayor que el de una proteína globular de 73 kDa y eluye antes. El MALS **no depende de la forma**, así que el dato bueno es **73 kDa**. (c) Que el pico es una **mezcla de dímero (72 kDa) y monómero (36 kDa)** que no se ha separado, probablemente en **equilibrio rápido** (como la enolasa con EDTA). El delantero del pico es más rico en dímero y la cola en monómero.

**P8.** (a) Porque la SDS-PAGE tiene una resolución de **kDa** y la diferencia es de unos **43 Da**. (b) Δ = 12 277,9 − 12 235,3 = **42,6 Da**. En Y48pCMF el −OH del anillo de la Tyr (17 Da) se sustituye por −CH₂−COOH (59 Da): **+42 Da** ✓. Es un mutante **fosfomimético**: imita la carga negativa de la fosfotirosina. (c) Una fosforilación suma **HPO₃ = +80 Da** → se esperarían unos **12 315 Da**.

**P9.** (a) **A:** muestra **buena** (amplitud dentro de 0,2–0,9, caída única, línea base plana). **B:** **agregación o sedimentación** (hombro a τ largos = partículas grandes que difunden despacio; línea base que no se estabiliza). **C:** **polvo** (línea base irregular, eventos sueltos de partículas grandes). (b) **B:** centrifugar, filtrar o purificar por SEC, y revisar las condiciones (concentración, pH, sal, temperatura) que favorecen la agregación. **C:** **filtrar** la muestra y el tampón y **limpiar bien la cubeta**. (c) La **A**: el SAXS es muy sensible a los agregados (dominan la señal a q bajo, como verás en el Tema 4).

**P10.** (a) La ESI-MS da la masa exacta de la cadena (30 142 Da) y la SDS-PAGE confirma una sola cadena de unos 30 kDa. El SEC-MALS da **61 kDa** ≈ 2 × 30,1 → **homodímero**, y homogéneo (masa constante). (b) La SEC sobrestima la masa (95 frente a 61 kDa) porque la proteína **no es globular**: es **alargada** o tiene **regiones flexibles**, con un radio hidrodinámico mayor que el de una proteína globular de 61 kDa. (c) **Sí:** PDI = 0,12 → casi monodispersa, sin agregados en el SEC-MALS, masa y estado de oligomerización conocidos. Para la ITC hace falta además conocer **bien la concentración** (A₂₈₀ sin dispersión) y tener la proteína y el ligando **en el mismo tampón**.

**P11.** (a) Material que sale en el **volumen de exclusión**: partículas **demasiado grandes** para entrar en los poros. Tras calentar, lo lógico es que sean **agregados** (polidispersos, inespecíficos) de proteína parcialmente desnaturalizada, **no un oligómero** nativo. Un oligómero tendría un tamaño definido y saldría a un volumen concreto dentro del rango de la columna. (b) **DLS** (partículas grandes, PDI alto), **UV-Vis** (dispersión a λ > 320 nm), **SEC-MALS** (masas enormes y variables a lo largo del pico) o **AUC**. (c) Que la agregación es **irreversible**: al enfriar, la proteína no vuelve a su estado monomérico. Por eso, en cualquier experimento de desnaturalización térmica de esta proteína, una Tm calculada con un modelo de equilibrio **no sería válida** (como en EX-2).
