<div class="cab" markdown="1">
<div class="t1">Tema 5 : Microscopía electrónica y crio-EM</div>
<div class="t2">2º CURSO / PRIMER CUATRIMESTRE</div>
<div class="n">JAVIER FALERO ÁLVAREZ</div>
<div class="g">GRADO EN BIOQUÍMICA · ESTRUCTURA DE MACROMOLÉCULAS</div>
<hr>
</div>

[[TOC]]

<div class="idea" markdown="1">
**Cómo leer estos apuntes.** De microscopía electrónica **solo ha caído una pregunta** (recordada por un compañero): reconocer que una imagen es de **TEM** y no de SEM, y explicarla. Lo que entra en esa respuesta lleva <span class="ex">📌 EXAMEN</span> en el título: TEM frente a SEM y la preparación de la muestra (tinción negativa o hielo). El resto lleva la etiqueta gris <span class="nx">📖 no ha caído</span>, y los detalles técnicos, <span class="nx">📖 solo leer</span>. Aun así, la crio-EM es la técnica estructural que más crece y puede caer en una gráfica de un paper (FSC, mapa a cierta resolución), así que el apartado 6 conviene entenderlo. Las figuras con ⚠️ las he calculado o dibujado yo.
</div>

<div class="newpage"></div>

# 1.Por qué electrones y no luz <span class="nx">📖 no ha caído</span>

## 1.1 Dónde encaja la microscopía electrónica

La microscopía electrónica (**ME**, en inglés **EM**) cubre una franja enorme de tamaños: desde células y orgánulos hasta **macromoléculas** sueltas. En la diapositiva de comparación de técnicas (T5 diap. 4) se ve que solapa con la microscopía óptica por arriba y con la difracción de rayos X y la RMN por abajo. Hoy, con la **criomicroscopía electrónica (crio-EM)**, llega a **resolución casi atómica** (2–4 Å) en complejos grandes.

[[IMG img/emm05/d04.jpg 58%]]
<p class="cap">Diapositiva del profesor (T5 diap. 4): rango de tamaños de cada técnica estructural. La microscopía electrónica (recuadro rojo) va de las células (µm) a las macromoléculas (nm y Å).</p>

## 1.2 El límite de resolución de un microscopio

La **resolución** es la **distancia mínima entre dos puntos** a la que todavía se ven como dos puntos separados. En un microscopio óptico la limita la **difracción** de la luz, y la da la fórmula de **Abbe** (T5 diap. 5):

**d = λ / (2·n·sen α) = λ / (2·N.A.)**

donde **λ** es la longitud de onda, **n** el índice de refracción del medio, **α** el semiángulo con que la lente recoge la luz y **N.A.** la **apertura numérica**. Lo importante: **la resolución es, como mucho, la mitad de la longitud de onda**. Con luz visible (λ = 350–800 nm) no se baja de unos **200 nm**: se ven células y orgánulos, pero nunca una proteína (de 2 a 20 nm).

[[IMG img/emm05/d05.jpg 52%]]
<p class="cap">Diapositiva del profesor (T5 diap. 5): formación de la imagen en un microscopio óptico (aumento A2/A1 = L2/L1) y límite de resolución de Abbe (siglo XIX, con el microscopio de Leeuwenhoek del siglo XVII al lado).</p>

## 1.3 Los electrones también son ondas

La solución es usar algo con una λ mucho más corta. La **hipótesis de De Broglie** (T5 diap. 6) dice que toda partícula con momento **p** tiene asociada una onda:

**λ = h / p = h / (m·v)**

Un electrón acelerado a mucha velocidad tiene una λ **minúscula**. Que los electrones se comportan como ondas se demostró con el **experimento de Davisson y Germer**: un haz de electrones que choca con un cristal da un **patrón de difracción** que cumple la **ley de Bragg** (2d·sen θ = n·λ), igual que los rayos X (Tema 6).

[[IMG img/emm05/d06.jpg 52%]]
<p class="cap">Diapositiva del profesor (T5 diap. 6): dualidad onda-partícula, experimento de Davisson y Germer y patrón de difracción de electrones de una aleación Ni-Mn.</p>

[[IMG img/emm05/f5_lambda.jpg 100%]]
<p class="cap">A: longitud de onda del electrón según el voltaje que lo acelera (con la corrección relativista, porque a 100 kV ya va a más de la mitad de la velocidad de la luz). A 100 kV, λ = 0,037 Å, el valor de la diapositiva 8. B: comparación de escalas. ⚠️ Cálculo propio con λ = h/p.</p>

Fíjate en la figura B: la λ de los electrones (0,02–0,04 Å) es **cien veces más pequeña que un enlace**. Si solo dependiera de la λ, veríamos átomos sin problema. **La resolución real la limitan otras cosas** (T5 diap. 47): las **aberraciones de las lentes**, el **contraste** de la imagen y, sobre todo, el **daño por radiación** de la muestra.

## 1.4 Microscopio óptico frente a electrónico

Los dos funcionan con **el mismo principio** (T5 diap. 8 y 47): una fuente, una lente **condensadora** que concentra el haz sobre la muestra, una lente **objetivo** que forma la imagen y lentes **proyectoras** que la amplían. La diferencia es que el electrónico usa **electrones acelerados** (λ = 0,037 Å a 100 kV) en lugar de luz (λ = 350–800 nm), y por eso es **ideal para ensamblados macromoleculares de gran tamaño** (T5 diap. 8).

[[IMG img/emm05/d08.jpg 58%]]
<p class="cap">Diapositiva del profesor (T5 diap. 8): microscopio óptico frente a electrónico. Las piezas son equivalentes; el electrónico está «al revés» (la fuente arriba) y todo va dentro de un tubo en vacío.</p>

# 2.Cómo funciona un microscopio electrónico <span class="nx">📖 no ha caído</span>

## 2.1 La fuente de electrones <span class="nx">📖 solo leer</span>

El **cañón de electrones** (T5 diap. 9) tiene tres partes:

- un **filamento** (cátodo) de **wolframio** o de **hexaboruro de lantano (LaB₆)**, que se calienta y emite electrones;
- el **cilindro de Wehnelt**, que tiene un voltaje algo más negativo que el filamento y **estrecha el haz**;
- un **ánodo** circular, a un voltaje muy positivo respecto al cátodo (100–300 kV), que **acelera** los electrones. El haz pasa por su agujero central.

En la diapositiva, con 200 kV los electrones van a **209 000 km/s (0,7 c)** y tienen una λ de **0,0025 nm** (0,025 Å). ⚠️ Los microscopios modernos de crio-EM usan además **cañones de emisión de campo** (FEG), con un haz más coherente; no viene en las diapositivas.

<div class="warn" markdown="1">
⚠️ **Todo va en vacío** (no lo dice la diapositiva, pero es clave): los electrones chocarían con las moléculas del aire y se dispersarían. Por eso la muestra no puede llevar agua líquida (se evaporaría en el vacío): o se **seca** (tinción negativa) o se **congela** (crio-EM). Es el problema central de la preparación de muestras (apartado 4).

</div>

## 2.2 Las lentes son imanes

Los electrones tienen carga, así que no se enfocan con vidrio sino con **campos eléctricos y magnéticos**. Sobre un electrón actúa la **fuerza de Lorentz** (T5 diap. 10):

**F = −e·(E + v × B)**,   **|F| = e·v·B·sen(v, B)**

Una **lente electromagnética** es una **bobina** de cobre por la que pasa corriente: crea un campo magnético que hace que los electrones **giren en espiral** y converjan en un punto (el foco). Cambiando la corriente se cambia la distancia focal, sin mover nada. Así se **enfoca** y se **desenfoca** el microscopio (apartado 5).

[[IMG img/emm05/d10.jpg 52%]]
<p class="cap">Diapositiva del profesor (T5 diap. 10): fuerza de Lorentz, una bobina real y el esquema de una lente magnética, con la trayectoria en espiral de los electrones hacia el foco.</p>

[[IMG img/emm05/d11.jpg 58%]]
<p class="cap">Diapositiva del profesor (T5 diap. 11, de myscope.training): óptica del TEM. El haz baja por la lente condensadora y la apertura, atraviesa la muestra y la lente objetivo forma la imagen: en foco, por debajo del foco o por encima (<i>over focus</i>).</p>

# 3.TEM y SEM: cómo se forma la imagen <span class="ex">📌 EXAMEN</span>

## 3.1 Transmisión frente a barrido

Hay dos tipos de microscopio electrónico (T5 diap. 13):

| | **TEM** (transmisión) | **SEM** (barrido) |
|---|---|---|
| Qué detecta | Los electrones que **atraviesan** la muestra | Los electrones que **rebotan** (retrodispersados) o que **arranca** de la muestra (secundarios) |
| Detector | **Debajo** de la muestra | **Al lado**, por encima |
| Muestra | Muy **fina** (< 100 nm) | Gruesa; se ve su **superficie** |
| Imagen | **Proyección 2D** del interior del objeto | Relieve de la **superficie** (aspecto 3D) |
| Resolución | Hasta < 2 Å (crio-EM) | Unos nm |
| Uso en biología estructural | **Sí: es el que se usa** (tinción negativa, crio-EM, tomografía) | No (células, tejidos, materiales) |

[[IMG img/emm05/c5_temsem.jpg 100% fija]]
<p class="cap">Izquierda: diapositiva del profesor (T5 diap. 13). Derecha, en 3D: en el **TEM** el haz baja por la columna, las lentes magnéticas (anillos de cobre) lo enfocan, **atraviesa** la muestra (muy fina) y forma la imagen en el detector **de debajo**: lo que se ve es una **proyección** de todo el espesor. En el **SEM** un haz muy fino **barre** la superficie punto a punto y un detector **al lado** recoge los electrones secundarios que salen de ella: se ve el **relieve**, no el interior. ⚠️ Dibujo propio.</p>

<div class="examen" markdown="1">
📌 **Ha salido en examen** (según recuerda un compañero, VIOQUE_2, pregunta 8): había que decir que la imagen era de **TEM**, «la SEM no entra». En el temario solo se estudia el TEM. Resuelto en **EX-1**.
</div>

## 3.2 Qué le pasa al electrón al chocar con la muestra

Cuando un electrón del haz pasa cerca de un átomo (T5 diap. 14):

- **no se dispersa** (pasa recto);
- se **dispersa elásticamente**: el **núcleo**, con su carga positiva, le cambia la **dirección** sin quitarle energía. **Es lo que forma la imagen** en el TEM;
- se **dispersa inelásticamente**: choca con los **electrones** del átomo y **pierde energía**. Esa energía va a la muestra: **ioniza** y **rompe enlaces**. Es el **daño por radiación**;
- también puede salir un electrón **retrodispersado**, un electrón **secundario** arrancado del átomo, o **rayos X** (los que usa el SEM).

[[IMG img/emm05/d14.jpg 55%]]
<p class="cap">Diapositiva del profesor (T5 diap. 14): lo que le puede pasar a un electrón de la fuente al pasar junto a un núcleo (N). El TEM usa los dispersados elásticamente (rojo); el SEM, los retrodispersados y secundarios.</p>

## 3.3 La imagen del TEM: cinco ideas clave

La diapositiva 15 resume cómo se forma la imagen. Son las cinco ideas del tema:

1. **La muestra dispersa electrones.**
2. Las **interferencias** entre los electrones dispersados y los que pasan intactos dan una imagen de **contraste de fase** (apartado 5).
3. La imagen es la **proyección bidimensional de un objeto tridimensional**: como una radiografía, todo lo que hay a lo largo del haz se suma en un punto de la imagen.
4. La estructura 3D se obtiene a partir de **proyecciones desde orientaciones diferentes** (apartado 6).
5. El **límite inferior absoluto de resolución** lo marca el **daño a la muestra por radiación**.

[[IMG img/emm05/d15.jpg 55%]]
<p class="cap">Diapositiva del profesor (T5 diap. 15): formación de la imagen en el TEM, dispersión elástica e inelástica, y una proyección (la sombra de un objeto 3D).</p>

**El daño por radiación** es el problema de fondo de toda la técnica. Para no destruir la proteína hay que usar **muy pocos electrones** (dosis baja), y con pocos electrones la imagen tiene **muchísimo ruido**: la **relación señal-ruido (SNR)** de una sola molécula es bajísima. Por eso, como dice la conclusión del tema (T5 diap. 47), **los mayores problemas son el contraste y la relación señal-ruido**, y la solución es **promediar miles de imágenes** (apartado 6).

# 4.Preparación de muestras <span class="ex">📌 EXAMEN</span>

El problema: la proteína tiene que estar **en el vacío** del microscopio, y además, al ser de átomos ligeros (C, N, O, H), **casi no dispersa los electrones**: da muy poco contraste. Hay dos soluciones (T5 diap. 17–22).

## 4.1 Tinción negativa

Se pone una gota de la proteína sobre una **rejilla** con una película de carbono, se quita el exceso y se añade una disolución de una **sal de un metal pesado**: **uranio** (acetato de uranilo), **molibdeno** o **wolframio** (T5 diap. 18 y 19). Al secarse, la sal **rodea** a la proteína y la **moldea**, como la escayola alrededor de una huella. Los átomos pesados dispersan muchísimo los electrones, así que:

- la **sal** se ve **oscura** y la **proteína**, que la desplaza, se ve **clara**. Por eso se llama tinción «**negativa**»: no se tiñe la proteína, sino lo que la rodea;
- la imagen tiene **mucho contraste** y es muy rápida de obtener;
- pero solo se ve la **silueta** (el molde), con una resolución de **10–15 Å** (T5 diap. 19).

[[IMG img/emm05/d18.jpg 55%]]
<p class="cap">Diapositiva del profesor (T5 diap. 18, de J. Sancho, Unizar): la gota de proteína en tampón y la de sal de metal pesado sobre la rejilla, y una micrografía real con las partículas claras sobre fondo oscuro.</p>

Además de la baja resolución, **el agente de tinción puede alterar la muestra** (T5 diap. 19):

[[IMG img/emm05/d19.jpg 55%]]
<p class="cap">Diapositiva del profesor (T5 diap. 19): artefactos de la tinción negativa. De arriba abajo: fiel al original; parte de la muestra no se ve (la tinción es heterogénea); la tinción no ha entrado en las cavidades; la muestra está distorsionada (aplastada) por el tratamiento.</p>

## 4.2 Inclusión en azúcares (casi no se usa) <span class="nx">📖 solo leer</span>

Otra opción es incluir la muestra en una **disolución de azúcares** (glucosa, trehalosa) que la protege de la deshidratación (T5 diap. 20). El contraste se debe a la **mayor opacidad de la muestra** frente al azúcar. Se usó con la **bacteriorrodopsina** y la **tubulina**, pero **no se usa mucho actualmente**.

## 4.3 Crio-EM: la muestra en hielo vítreo

La solución moderna es **congelar** la muestra **tan rápido** que el agua no tiene tiempo de formar cristales de hielo: se queda como un **sólido amorfo**, el **hielo vítreo** («vidrio» de agua). La proteína queda **hidratada**, en su **forma nativa** y en **orientaciones al azar** (T5 diap. 21):

1. Se pone un **volumen muy pequeño** (unos 3 µL) de proteína en una **rejilla** sujeta con unas **pinzas**.
2. Se quita el exceso con papel de filtro y queda una **capa de líquido finísima** (de decenas de nm) en los agujeros de la película de soporte.
3. Se **hunde** de golpe la rejilla en **etano líquido** (a −160 °C según la diapositiva; ⚠️ normalmente se trabaja hacia −180 °C, enfriado con nitrógeno líquido). El etano enfría mucho más rápido que el nitrógeno líquido, que al tocar la rejilla hierve y forma una capa de gas aislante.
4. La rejilla se guarda y se mete en el microscopio **siempre a temperatura de nitrógeno líquido**, con un **criosoporte** y una **estación de crio-transferencia** (T5 diap. 22), para que el hielo no se caliente y cristalice.

[[IMG img/emm05/d21.jpg 55%]]
<p class="cap">Diapositiva del profesor (T5 diap. 21): preparación de muestras para crio-EM. La rejilla con la gota se hunde en etano líquido y queda una capa fina de hielo con las partículas.</p>

[[IMG img/emm05/x5_hielo_c.jpg 70% fija]]
<p class="cap">Cómo es una muestra de crio-EM: una lámina de hielo vítreo con complejos de GroEL (amarillo) congelados en orientaciones al azar. El haz de electrones la atraviesa de arriba abajo, y cada partícula da una proyección distinta según cómo esté girada. ⚠️ Escena construida por mí con la estructura 1AON a baja resolución.</p>

## 4.4 Tinción negativa frente a crio-EM

[[IMG img/emm05/c5_tincion.jpg 100% fija]]
<p class="cap">Arriba: esquema de las dos preparaciones. Abajo: cómo se ven las micrografías, simuladas con la estructura de GroEL (1AON). En tinción negativa (A) se ven siluetas claras y nítidas. En crio-EM (B), las partículas se ven más oscuras que el fondo, con poco contraste y mucho ruido, pero con su estructura interna. ⚠️ Imágenes simuladas por mí. A la derecha, en 3D, con la β-galactosidasa (PDB 5A1A): en **tinción negativa** la sal de uranilo (bolas negras) **rodea** la proteína y se seca hasta media altura, así que se ve su molde, no su interior; en **crio-EM** la proteína está entera, en su forma nativa, dentro de una capa de **hielo vítreo** (bolas azules, agua sin cristalizar). ⚠️ Dibujo propio.</p>

| | **Tinción negativa** | **Crio-EM** |
|---|---|---|
| Estado de la muestra | **Seca**, en sal de metal pesado | **Hidratada**, en hielo vítreo |
| Qué se ve | El **molde** de sal: la silueta | **La propia proteína** (su densidad de carga) |
| Contraste | **Alto** (los metales dispersan mucho) | **Muy bajo** (proteína y agua dispersan casi igual) |
| Resolución | **10–15 Å** | **2–4 Å** (promediando miles de partículas) |
| Artefactos | Aplastamiento, tinción irregular, deshidratación | Pocos (hielo grueso, orientación preferente) |
| Uso | **Comprobar la muestra** rápido (¿está entera?, ¿agregada?, ¿homogénea?) | **Estructura de alta resolución** |

<div class="idea" markdown="1">
**En la práctica se usan las dos:** primero tinción negativa para ver si la muestra es **homogénea** (partículas sueltas, del mismo tamaño, sin agregados), y después crio-EM para la estructura. Es como el **SEC** o el **DLS** del Tema 2: un control de calidad.
</div>

# 5.El contraste: de la fase a la intensidad <span class="nx">📖 no ha caído</span>

## 5.1 Objetos opacos y objetos translúcidos

Hay dos maneras de que un objeto dé contraste:

- **Objetos opacos** (T5 diap. 16): **absorben** parte de la radiación, y la **amplitud** (intensidad) de la onda **disminuye** donde está el objeto. Se ve una sombra. Es el **contraste de amplitud**: lo que pasa con la tinción negativa.
- **Objetos translúcidos** (T5 diap. 24): **no absorben** casi nada. La onda los atraviesa **sin cambiar de intensidad**, pero se **retrasa** un poco donde el objeto es más grueso: **cambia de fase**. El ojo y las cámaras solo ven intensidad, así que **un objeto de fase es invisible**. Las células vivas al microscopio óptico y **las proteínas en hielo** son objetos de fase.

[[IMG img/emm05/d24.jpg 55%]]
<p class="cap">Diapositiva del profesor (T5 diap. 24): un objeto translúcido. La sección de la muestra varía, la onda se curva (cambia de fase) sin cambiar su intensidad.</p>

## 5.2 Convertir la fase en intensidad

En el microscopio óptico, **Fritz Zernike** (1934) lo resolvió con el **disco de fase**: una placa que **retrasa 90° (¼ de λ)** la luz que no ha sido desviada por la muestra. Al interferir con la desviada, las diferencias de fase se convierten en **diferencias de intensidad** (T5 diap. 25: células en campo claro, casi invisibles, frente a contraste de fase).

En el microscopio electrónico (T5 diap. 26), el contraste se genera si:

- se **eliminan** algunos electrones dispersados **cerrando la apertura** (contraste de amplitud);
- hay **aberraciones esféricas** en la lente;
- la imagen **no está enfocada**: el plano de la imagen no es el conjugado del plano del objeto. **Es la forma más usada: se trabaja desenfocado.**

[[IMG img/emm05/d26.jpg 55%]]
<p class="cap">Diapositiva del profesor (T5 diap. 26): contraste en microscopía electrónica. La desviación angular genera diferencias en la trayectoria de los rayos, y el contraste aparece si se cierra la apertura, por las aberraciones o al desenfocar.</p>

## 5.3 Las aberraciones

Una lente real no enfoca todos los rayos en el mismo punto (T5 diap. 27). En la **aberración esférica**, los rayos que pasan por el borde de la lente se enfocan antes que los del centro. En la **cromática**, los electrones con distinta energía se enfocan en sitios distintos. Las lentes magnéticas tienen bastantes aberraciones, y por eso **la resolución real está muy lejos de la λ**.

[[IMG img/emm05/d27.jpg 52%]]
<p class="cap">Diapositiva del profesor (T5 diap. 27): una lente ideal (A) y lentes con aberraciones (B–D), en las que los rayos no convergen en un solo punto F.</p>

## 5.4 El desenfoque da contraste

Al **desenfocar** la lente objetivo (unos pocos **µm**), las proteínas en hielo empiezan a verse. Cuanto más desenfoque, **más contraste**, pero los detalles finos se **emborronan** y aparecen **halos** alrededor de las partículas (T5 diap. 28, serie de desenfoque de la ferritina).

[[IMG img/emm05/d28.jpg 55%]]
<p class="cap">Diapositiva del profesor (T5 diap. 28): serie de desenfoque de la ferritina sobre película de carbono de 5 nm, a 100 kV, de −4,8 µm a +4,0 µm. Cerca del foco (~0 µm) casi no se ve nada; lejos del foco, sí.</p>

[[IMG img/emm05/f5_desenfoque.jpg 100%]]
<p class="cap">Lo mismo con GroEL vista desde arriba (imágenes simuladas a 300 kV). Fila de arriba: sin ruido; de abajo: con el ruido de una imagen real de dosis baja. En foco no se distingue del fondo; a 1,5–3 µm se ve el anillo de 7 subunidades; a 5 µm se ve bien la forma, pero los detalles finos se han perdido. ⚠️ Simulación propia.</p>

## 5.5 La función de transferencia de contraste (CTF)

La imagen que da el microscopio **no es el objeto**, sino el objeto «**emborronado**» por el microscopio. Matemáticamente es una **convolución** del objeto con la **función de dispersión de un punto (PSF)**, que es la imagen que daría un punto (T5 diap. 29, el elefante).

[[IMG img/emm05/d29.jpg 52%]]
<p class="cap">Diapositiva del profesor (T5 diap. 29): el objeto (el elefante punteado) convolucionado con la función de dispersión de punto (PSF) da la imagen, que es una versión emborronada del objeto.</p>

Lo mismo, visto en el **espacio de frecuencias** (en «detalles grandes y pequeños», que es como se analiza la imagen con la **transformada de Fourier**), se llama **función de transferencia de contraste (CTF)** (T5 diap. 30). Dice **cuánto contraste pasa a la imagen para cada tamaño de detalle**. Tiene tres características importantes:

- **oscila** entre valores positivos y negativos: algunos detalles salen con el contraste **invertido**;
- tiene **ceros**: los detalles de esos tamaños **no salen en la imagen**;
- se **amortigua** a frecuencias altas (detalles finos): por eso la imagen pierde resolución.

La posición de los ceros depende del **desenfoque**: más desenfoque → oscila más rápido. Por eso se toman imágenes con **varios desenfoques** (para cubrir los ceros de unas con las otras) y se **corrige la CTF** con el ordenador. En el espectro de potencia de la imagen (la transformada de Fourier al cuadrado) la CTF se ve como **anillos de Thon**, y de ellos se calcula el desenfoque de cada micrografía.

[[IMG img/emm05/d30.jpg 55%]]
<p class="cap">Diapositiva del profesor (T5 diap. 30): dos CTF distintas dan dos imágenes distintas del mismo elefante. Abajo, los anillos de Thon de tres micrografías.</p>

[[IMG img/emm05/f5_ctf.jpg 100%]]
<p class="cap">A: CTF calculada a 300 kV para dos desenfoques: oscila, tiene ceros (frecuencias que no se ven) y se amortigua. B y C: anillos de Thon que darían. Con más desenfoque, los anillos están más juntos. ⚠️ Cálculo propio (Cs = 2,7 mm, 7 % de contraste de amplitud).</p>

<div class="warn" markdown="1">
**Lo que tienes que saber de la CTF** (sin fórmulas): el microscopio no transmite igual todos los detalles; hay tamaños que **no se ven** (ceros) y otros que salen **invertidos**. Se trabaja **desenfocado** para tener contraste, con **varios desenfoques**, y luego el ordenador **corrige la CTF** antes de promediar. Lo marca el PLAN de repaso como algo que se puede **saltar** en detalle.
</div>

# 6.Partículas aisladas: de miles de imágenes 2D a un mapa 3D <span class="nx">📖 no ha caído</span>

## 6.1 La idea: una proyección por cada orientación

Cada partícula del hielo está en una **orientación distinta**, y la imagen de cada una es una **proyección 2D** distinta de la misma estructura 3D (T5 diap. 33). Si se tienen proyecciones desde **muchas** orientaciones y se sabe desde dónde se tomó cada una, se puede **reconstruir el objeto 3D** (es la misma idea que un TAC del hospital).

[[IMG img/emm05/d33.jpg 55%]]
<p class="cap">Diapositiva del profesor (T5 diap. 33): el haz atraviesa la muestra vitrificada, se obtienen proyecciones 2D de partículas en distintas orientaciones y, a partir de ellas, el mapa 3D y el modelo atómico.</p>

[[IMG img/emm05/x5_groel.jpg 100%]]
<p class="cap">GroEL (14 subunidades en dos anillos de 7) y sus proyecciones. Desde arriba se ve un anillo con simetría 7; de lado, una «caja» con bandas horizontales. Son la misma molécula vista desde dos direcciones. ⚠️ Estructura 1AON (sin GroES) y proyecciones calculadas por mí.</p>

## 6.2 El ruido y el promediado

Como la dosis tiene que ser baja (daño por radiación), **una sola partícula es casi todo ruido**. La solución es **promediar**: si se suman N imágenes **iguales** (misma orientación, bien alineadas), la señal se suma N veces y el ruido solo √N veces, así que la **relación señal-ruido mejora como √N**.

[[IMG img/emm05/f5_promedio.jpg 100%]]
<p class="cap">GroEL de perfil (simulado). Con una partícula (N = 1) casi no se ve nada; con 10 se intuye la forma; con 100 se ve bien, y con 1000 es casi igual que la señal real. ⚠️ Simulación propia.</p>

## 6.3 El procesado paso a paso

El procesado de partículas aisladas (*single-particle analysis*, T5 diap. 37, con una vaca como ejemplo) es:

1. **Imágenes sin procesar:** se toman **miles de micrografías** y se **seleccionan** (a mano o con un programa) **cientos de miles** de partículas.
2. **Alinear y clasificar:** las partículas que tienen **la misma orientación** se agrupan en **clases 2D** y se **promedian**. Cada clase es una vista limpia de la molécula.
3. **Modelo 3D inicial:** de las clases se construye un primer modelo de baja resolución.
4. **Proyecciones del modelo:** se calculan las proyecciones del modelo en todas las orientaciones y se **compara** cada partícula con ellas, para saber **desde qué ángulo** se vio.
5. **Reconstrucción:** con los ángulos de todas las partículas se calcula un **mapa 3D** mejor, y se repite el ciclo (**refinamiento**) hasta que no mejora.

[[IMG img/emm05/d37.jpg 55%]]
<p class="cap">Diapositiva del profesor (T5 diap. 37): criba de partículas y reconstrucción 3D. Imágenes sin procesar → alinear y clasificar → promedios de clases 2D → modelo 3D inicial → proyecciones → reconstrucción del modelo 3D.</p>

[[IMG img/emm05/f5_clases2d.jpg 76%]]
<p class="cap">De partículas sueltas a clases 2D, con GroEL simulada: arriba, una partícula de cada vista tal como sale en la micrografía; abajo, la clase 2D (promedio de ~300 partículas con la misma orientación). ⚠️ Simulación propia.</p>

[[IMG img/emm05/d34.jpg 55%]]
<p class="cap">Diapositiva del profesor (T5 diap. 34, Liao <i>et al.</i> 2013, <i>Nature</i>): promedios de clases 2D del canal iónico TRPV1. Cada recuadro es una vista distinta (desde arriba, de lado, inclinada).</p>

<div class="idea" markdown="1">
**La regla de oro** (T5 diap. 34 y 38): **cuanto mayor sea el número de imágenes 2D y más amplio sea el rango de ángulos, más fidedigna será la reconstrucción 3D**. Si todas las partículas se ven desde el mismo lado (**orientación preferente**, porque se pegan a la superficie del hielo por una cara), faltan vistas y el mapa sale **deformado** en esa dirección. Es el ejercicio **P3**.
</div>

## 6.4 Lo que se obtiene: el mapa 3D

El resultado es un **mapa de densidad 3D** (en realidad, de **potencial electrostático**: los electrones «ven» la carga de núcleos y electrones). Dentro del mapa se **construye el modelo atómico** (T5 diap. 38: TRPV1 a **3,4 Å**).

[[IMG img/emm05/d38.jpg 55%]]
<p class="cap">Diapositiva del profesor (T5 diap. 38): reconstrucción 3D del canal TRPV1 a 3,4 Å (Liao <i>et al.</i> 2013). Fue una de las primeras estructuras de una proteína de membrana a resolución casi atómica por crio-EM.</p>

[[IMG img/emm05/d35.jpg 55%]]
<p class="cap">Diapositiva del profesor (T5 diap. 35): reconstrucción del conector del bacteriófago φ29 a partir de muchas vistas (izquierda) y el mapa 3D (amarillo).</p>

## 6.5 Calidad mejor que cantidad

No vale cualquier partícula. En el núcleo icosaédrico de la **piruvato deshidrogenasa** (T5 diap. 39), un mapa hecho con las **139 mejores** partículas es mejor que uno con las **138 peores** de un total de 963, y con solo las **9 mejores** todavía se ve la forma. Por eso se **criban** las partículas: se descartan las que no se alinean bien (rotas, agregadas, con mal hielo).

## 6.6 La «revolución de la resolución»

[[IMG img/emm05/d40.jpg 58%]]
<p class="cap">Diapositiva del profesor (T5 diap. 40): el ribosoma por crio-EM a lo largo del tiempo. Subunidad 50S y ribosoma 70S a 25 Å (1987–1995), 14,9 Å (1998), 7,5 Å (2000), 5,7 Å (2005) y 2,9 Å; ribosoma 80S humano (Khatter <i>et al.</i> 2015).</p>

En 30 años se pasó de **25 Å** (una mancha) a **menos de 3 Å** (cadenas laterales). Según la conclusión del tema (T5 diap. 47), se debe a **la nueva generación de detectores** (cámaras de detección directa de electrones, que permiten además corregir el movimiento de la muestra), **la mejora de la óptica** y **el desarrollo del software**. ⚠️ Por esto se dio el **Premio Nobel de Química de 2017** a Dubochet, Frank y Henderson (no lo dice la diapositiva).

## 6.7 Cómo se mide la resolución: la curva FSC

⚠️ **Esto no está en las diapositivas**, pero sale en **todos** los papers de crio-EM (y los compañeros lo ponen como la gráfica típica de crio-EM). Las partículas se dividen al azar en **dos mitades** y se hace un mapa con cada una (**dos medios mapas independientes**, el método *gold standard*). Luego se comparan los dos mapas **para cada tamaño de detalle**: la **correlación de capas de Fourier (FSC)**.

- A **frecuencias bajas** (detalles grandes) los dos mapas coinciden: **FSC ≈ 1**.
- A **frecuencias altas** (detalles finos) hay más ruido que señal, cada mapa tiene su propio ruido y no coinciden: **FSC → 0**.
- La **resolución** es la frecuencia a la que la FSC cae por debajo de **0,143** (el criterio que se usa con medios mapas). Antes se usaba **0,5**, que es más estricto.

[[IMG img/emm05/f5_fsc.jpg 76%]]
<p class="cap">Curvas FSC calculadas con dos medios mapas de β-galactosidasa (6CVM) con ruido. El mapa bueno cruza 0,143 a 2,7 Å; el peor, a 4,0 Å. ⚠️ Cálculo propio; un mapa real se hace con partículas, no añadiendo ruido.</p>

<div class="warn" markdown="1">
**Ojo con dos cosas al leer un paper:**

- la resolución es un número **global**, un promedio. Las zonas **flexibles** (bucles, colas, dominios móviles) tienen **peor resolución local** y a veces **no se ven** en el mapa (como los residuos que «faltan» en rayos X, Tema 6). Se representa con un **mapa de resolución local** coloreado;
- la FSC debe calcularse entre medios mapas **independientes**, con el umbral **0,143**. Si se usa 0,5, la resolución sale peor; si los medios mapas no son independientes, sale **mejor de lo real**.
</div>

## 6.8 Qué se ve a cada resolución

[[IMG img/emm05/x5_res.jpg 100%]]
<p class="cap">Mapa de densidad (malla azul) de un fragmento de lisozima (residuos 1–40, dos hélices) calculado a cuatro resoluciones, con el modelo atómico dentro. ⚠️ Mapas calculados por mí a partir de 1LYZ.</p>

| Resolución | Qué se ve | Qué se puede hacer |
|---|---|---|
| **> 15 Å** | Solo la **forma** global (tinción negativa, tomografía) | Ver la arquitectura, encajar estructuras conocidas |
| **6–10 Å** | **Hélices α** como cilindros, láminas β como planos | Saber la topología, encajar dominios |
| **3–4 Å** | La **cadena principal** y las cadenas laterales **grandes** (Trp, Tyr, Phe, Arg) | **Construir el modelo atómico** |
| **< 2,5 Å** | Casi todas las **cadenas laterales**, aguas, ligandos | Ver interacciones con detalle (como un buen cristal) |

# 7.Tomografía electrónica <span class="nx">📖 no ha caído</span>

## 7.1 Una sola muestra, muchas inclinaciones

En la **tomografía** (crio-ET) no se promedian moléculas distintas: se toman **imágenes de la misma zona** de la muestra **inclinándola** poco a poco (por ejemplo de −60° a +60°, de 2° en 2°) y con esas proyecciones se reconstruye en 3D **ese trozo concreto** (T5 diap. 32). Es como un TAC de la muestra.

[[IMG img/emm05/c5_tomo.jpg 100% fija]]
<p class="cap">Izquierda: diapositiva del profesor (T5 diap. 32). Derecha, en 3D: la **misma muestra** (las bolas rojas son las partículas dentro del hielo) se inclina a −60°, 0° y +60° bajo el haz, que siempre baja vertical. En cada inclinación las partículas se proyectan en otra posición; juntando todas las proyecciones se reconstruye el volumen. No se puede pasar de unos ±60–70°, porque la muestra se vuelve demasiado gruesa: por eso falta información (la «cuña perdida»). ⚠️ Dibujo propio.</p>

**Para qué sirve:** para objetos que **no son todos iguales** (virus pleomórficos, orgánulos, el interior de una **célula**). Se ven las macromoléculas **en su contexto celular (*in situ*)**. Si en el tomograma aparecen muchas copias de un mismo complejo, se pueden recortar y promediar (**promediado de subtomogramas**) para mejorar la resolución.

[[IMG img/emm05/d36.jpg 55%]]
<p class="cap">Diapositiva del profesor (T5 diap. 36, Shah <i>et al.</i> 2023): tomografía y análisis <i>in situ</i> del ensamblaje de rotavirus dentro de células infectadas, con promediado de subtomogramas de los intermedios (TLP inmaduro, SLP, DLP y DLP con envoltura).</p>

<div class="warn" markdown="1">
⚠️ **Limitaciones** (no vienen en las diapositivas): no se puede inclinar la muestra hasta 90° (la rejilla se interpone y el hielo se vuelve muy grueso), así que **faltan las proyecciones de los ángulos altos** (la **cuña perdida**, *missing wedge*) y el mapa sale estirado en la dirección del haz. Además, cada inclinación recibe dosis, así que el **ruido es mayor** que en partículas aisladas. Las células enteras son demasiado gruesas y hay que cortarlas en láminas finas con un haz de iones (**cryo-FIB**).
</div>

[[IMG img/emm05/d46.jpg 55%]]
<p class="cap">Diapositiva del profesor (T5 diap. 46, Earl <i>et al.</i> 2017, <i>COSB</i>): estrategias para estudiar proteínas de membrana por crio-EM: en detergente, nanodiscos o liposomas, y tomografía con promediado de subtomogramas.</p>

# 8.Cristales bidimensionales <span class="nx">📖 no ha caído</span>

## 8.1 Proteínas de membrana ordenadas en un plano

Las **proteínas de membrana** tienden a colocarse **en un mismo plano**, el de la membrana (T5 diap. 42). Si se **solubilizan con detergentes** (dodecilmaltósido, decilmaltósido, octilglucósido, Tritón X-100…) y luego se **mezclan con lípidos** quitando poco a poco el detergente, a veces se ordenan en una red regular: un **cristal 2D**, de una sola molécula de espesor.

[[IMG img/emm05/d42.jpg 55%]]
<p class="cap">Diapositiva del profesor (T5 diap. 42): formación de cristales 2D de transportadores, canales y receptores. Solubilización con detergentes → mezcla con lípidos → cristales 2D.</p>

Con un cristal 2D se combina **imagen y difracción de electrones**: las moléculas están todas en la misma orientación y repetidas miles de veces, así que el promediado es muy eficaz. Se ha usado con la **bacteriorrodopsina**, la **lactosa permeasa**, el complejo IV con citocromo c y la **ATP sintasa de Na⁺** de *Ilyobacter tartaricus* (T5 diap. 23, 41 y 44). ⚠️ La bacteriorrodopsina fue la primera proteína de membrana cuya estructura se vio, por cristalografía electrónica (Henderson y Unwin, 1975).

[[IMG img/emm05/c5_cristal2d.jpg 100% fija]]
<p class="cap">Diapositiva del profesor (T5 diap. 44, Vonck <i>et al.</i> 2002; Hakulinen <i>et al.</i> 2012): cristal 2D del componente F0 (el anillo c) de la ATP sintasa de Na⁺: micrografía, mapa de proyección con los anillos y estructura. A la derecha, qué es un cristal 2D: **una sola capa** de proteína de membrana con las moléculas ordenadas en una red, aquí trímeros de **bacteriorrodopsina** como en la membrana púrpura (⚠️ dibujo propio con el PDB 1C3W y su simetría; la membrana púrpura real es una red parecida).</p>

## 8.2 Filtrado de la imagen con la transformada de Fourier

En la imagen de un cristal 2D, la red regular es invisible entre el ruido. Pero su **transformada de Fourier** muestra **puntos** discretos (la red) sobre un fondo difuso (el ruido). El **filtrado** consiste en hacer la transformada de Fourier, **quedarse solo con los puntos** de la red (ajustando una función de filtrado que elimina el fondo disperso) y hacer la **transformada inversa**: sale una imagen limpia de la red (T5 diap. 45).

[[IMG img/emm05/d45.jpg 55%]]
<p class="cap">Diapositiva del profesor (T5 diap. 45, J. Sancho): filtrado. (A) micrografía con ruido, (B) su transformada de Fourier con los puntos de la red, (C) solo los puntos, (D) la imagen filtrada con la red visible.</p>

# 9.Resumen: cómo leer una figura de microscopía electrónica

## 9.1 La receta para el examen

1. **Qué técnica es:** **TEM** (transmisión). Los electrones atraviesan la muestra y se dispersan **elásticamente** en los núcleos; la imagen es una **proyección 2D**. Di si es **tinción negativa** (silueta clara sobre fondo oscuro, 10–15 Å) o **crio-EM** (muestra hidratada en hielo vítreo, poco contraste, alta resolución promediando).
2. **Micrografías:** mira la **barra de escala** y el **tamaño** de las partículas. ¿Son **homogéneas** (todas del mismo tamaño y forma)? ¿Hay **agregados**, fibras, anillos? ¿Se ven en todas las **orientaciones**?
3. **Clases 2D:** son **promedios** de muchas partículas con la misma orientación. Distintas clases = distintas **vistas** (o distintas **conformaciones**). Si casi todas son la misma vista → **orientación preferente**.
4. **Mapa 3D:** di la **resolución** (FSC a 0,143) y qué se puede ver con ella (tabla del apartado 6.8). Las zonas que **no se ven** en el mapa son **flexibles**.
5. **Modelo:** ¿encaja la estructura (de rayos X, AlphaFold) dentro del mapa? Lo que AlphaFold predice con poca confianza y no aparece en el mapa suele ser **desordenado**.
6. **Consistencia con otras técnicas:** el tamaño y el estado de oligomerización tienen que cuadrar con **SEC-MALS** y **DLS** (Tema 2) y con **SAXS** (Tema 4); la estructura secundaria, con el **CD** (Tema 3).

## 9.2 Crio-EM frente a las otras técnicas estructurales

| | **Crio-EM** | **Rayos X** (Tema 6) | **RMN** (Tema 7) | **SAXS** (Tema 4) |
|---|---|---|---|---|
| Muestra | Disolución congelada | **Cristal** | Disolución | Disolución |
| Tamaño | Mejor **grande** (> 100 kDa); difícil < 50 kDa | Cualquiera que cristalice | **Pequeña** (< 40–50 kDa) | Cualquiera |
| Resolución | 2–4 Å (hasta < 1,5 Å) | 1–3 Å | Atómica (conjunto de modelos) | > 10 Å (forma) |
| Ventaja | No cristaliza; ve **varias conformaciones** en la misma muestra | Muy alta resolución | **Dinámica** en disolución | Rápido; tamaño y forma en disolución |
| Problema | Proteínas pequeñas, orientación preferente, flexibilidad | Hay que **cristalizar** | Tamaño | Baja resolución |

[[IMG img/emm05/d47.jpg 52%]]
<p class="cap">Diapositiva del profesor (T5 diap. 47): conclusiones del tema.</p>

<div class="idea" markdown="1">
**Las cuatro conclusiones del profesor** (T5 diap. 47), que valen como respuesta de «fundamento»: (1) la microscopía electrónica se basa en **los mismos principios que la óptica**, pero la imagen se genera por la **dispersión de electrones**; (2) los mayores problemas son el **contraste** y la **relación señal-ruido**; (3) la resolución está limitada por el **daño por radiación** y la metodología; (4) los **nuevos detectores**, la **óptica** y el **software** han convertido la crio-EM en una técnica excelente en biología estructural.
</div>

# 10.Ejercicios de examen resueltos

En los exámenes que tenemos **no ha salido ninguna gráfica de microscopía electrónica**. Solo hay una pregunta, que un compañero recuerda de memoria (VIOQUE_2, pregunta 8, junto con la difracción de fibra de ADN, que va en los Temas 6 y 12). La pongo reconstruida para que sepas qué contestar si sale algo parecido.

##### EX-1 · Pregunta de memoria (VIOQUE_2, pregunta 8): ¿TEM o SEM?

<div class="enun" markdown="1">
⚠️ **Enunciado reconstruido** a partir de lo que recuerda un compañero: «Microscopía electrónica TEM y SEM […] Con respecto a la microscopía había que poner que se trataba de TEM (la SEM no entra)». No tenemos la imagen. La pregunta sería del tipo:

**Se muestra una micrografía electrónica de [una macromolécula o un complejo]. ¿De qué tipo de microscopía electrónica se trata? Explica su fundamento y en qué se diferencia del otro tipo.**
</div>

**Respuesta de 10:**

- **Es microscopía electrónica de transmisión (TEM).** Es la que se usa en biología estructural: un haz de electrones acelerados (100–300 kV, λ ≈ 0,02–0,04 Å según De Broglie, λ = h/m·v) **atraviesa** una muestra muy fina, y el detector está **debajo** de ella. Los electrones que **se dispersan elásticamente** en los núcleos de los átomos interfieren con los que pasan intactos y forman una imagen de **contraste de fase**, que es la **proyección 2D** del objeto 3D. Las lentes son **electromagnéticas** (bobinas que desvían los electrones por la fuerza de Lorentz) y todo trabaja en vacío.
- **La SEM (barrido)** detecta los electrones **retrodispersados** y los **secundarios** que salen de la **superficie** de la muestra, con el detector **al lado**; da imágenes del **relieve** de objetos grandes (células, tejidos), con resolución de nm. No sirve para ver la estructura de macromoléculas.
- **Cómo se reconoce una imagen de TEM:** se ven **proyecciones** (siluetas o partículas «transparentes» con estructura interna), no superficies con sombras. Si las partículas se ven **claras sobre fondo oscuro**, es **tinción negativa** (sal de U, Mo o W; resolución 10–15 Å). Si se ven con poco contraste sobre gris, es **crio-EM** (muestra vitrificada en hielo).
- **Para qué sirve:** comprobar la homogeneidad y el tamaño de la muestra (tinción negativa) y, promediando cientos de miles de partículas en orientaciones al azar, reconstruir el **mapa 3D** a resolución casi atómica (crio-EM). La resolución está limitada por el **daño por radiación**, que obliga a usar dosis bajas y da imágenes con mucho ruido.

# 11.Ejercicios propuestos: papers reales, formato de examen

Como en el examen nunca ha salido una gráfica de microscopía, estos ejercicios copian la **forma** de las preguntas de otras técnicas («Un grupo de investigadores…», fundamento + interpretación + consistencia con otra técnica). Las figuras son las **originales** de papers de acceso abierto con licencia **CC BY**. El **P5** usa figuras calculadas por mí y va marcado. Los papers también tienen errores: hay apartados para encontrarlos (sobre todo en el **P2**).

##### P1 · Los péptidos p3 del Alzheimer: TEM y CD (copia la forma de Diciembre 2019, pregunta 2: varias técnicas sobre la agregación)

<div class="enun" markdown="1">
La proteína precursora del amiloide (APP) se corta de dos maneras. Por la vía «amiloidogénica» da el péptido **Aβ** (40 o 42 residuos), que forma las placas del Alzheimer. Por la otra vía, la α-secretasa corta entre la Lys16 y la Leu17 y da los péptidos **p3** (Aβ17–40 y Aβ17–42, de **~2,4 kDa**), que se consideraban inofensivos. Un grupo de investigadores de Londres estudió si los p3 también se agregan.

Tomaron muestras de **p3₄₀** y **p3₄₂** en distintas fases de la agregación (monómero recién purificado por SEC, oligómeros al final de la fase de latencia, protofibras y fibras) y las observaron por **TEM con tinción negativa** (acetato de uranilo, figura 1a y b, barras de 50 nm). Midieron la distancia entre giros de las fibras (c) y su anchura (d) y registraron el **dicroísmo circular** del monómero, los oligómeros y las fibras (e y f).
</div>

[[IMG img/emm05/pr5_p3_a.jpg 92% fija]]
<p class="cap">Figura 1 del ejercicio. Original: Tian, Torres-Flores, Shang, Zhang… Viles (2025) <i>Nat. Commun.</i> 16, 2040, fig. 3 (CC BY).</p>

**1.1.** Explique brevemente la técnica de la figura 1a–b. ¿Por qué las fibras se ven claras sobre fondo oscuro? ¿Por qué no se ve nada en las muestras de monómero? **(0,75 puntos)**

**1.2.** Interprete las figuras 1a–d. ¿En qué se parecen y en qué se diferencian las fibras de p3₄₀ y p3₄₂? **(0,5 puntos)**

**1.3.** Interprete las figuras 1e–f. ¿Es consistente con lo que se ve por TEM? **(0,75 puntos)**

<div class="enun" markdown="1">
Por último, con imágenes de tinción negativa de los oligómeros hicieron un **análisis de partículas aisladas** y obtuvieron las **clases 2D** de la figura 2 (≈ 150 partículas por clase; barras de 10 nm). Los autores dicen que las clases de la fila de arriba son **anillos** de 7–10 nm con un canal central de 1–2 nm, y que las de abajo son **protofibras curvas**.
</div>

[[IMG img/emm05/pr5_p3_b.jpg 56% fija]]
<p class="cap">Figura 2 del ejercicio. Original: Tian <i>et al.</i> (2025), fig. 9 (CC BY).</p>

**1.4.** ¿Qué es una clase 2D y por qué se ve mejor que una partícula suelta? ¿Qué limitaciones tiene usar solo ~150 partículas por clase y tinción negativa? **(0,5 puntos)**

**1.5.** Los autores proponen que los anillos de p3₄₂ forman **poros** en la membrana de las neuronas. ¿Qué técnica usaría para ver la estructura del anillo a mayor resolución, y en qué condiciones? **(0,5 puntos)**

*Paper:* Tian, Y., Torres-Flores, A. P., Shang, Q., Zhang, H. … Viles, J. H. (2025) «The p3 peptides (Aβ17-40/42) rapidly form amyloid fibrils that cross-seed with full-length Aβ». *Nat. Commun.* 16, 2040. DOI 10.1038/s41467-025-57341-4.

##### P2 · CgeA, una proteína de la cubierta de la espora: SEC-MALS, tinción negativa, crio-EM y AlphaFold (copia la forma de la pregunta de la PFTMK: masa por dos técnicas)

<div class="enun" markdown="1">
La proteína **CgeA** (133 residuos) forma parte de la capa más externa de la espora de *Bacillus subtilis*, donde se glicosila en la Thr112. Un grupo de investigadores coreanos la purificó (con una cola de His en el extremo N) y la analizó por **SEC-MALS** (figura 1A: A₂₈₀ en línea continua y masa molar en línea discontinua; la masa media del pico principal es **84 kDa**) y por **TEM con tinción negativa** (B, el recuadro es una partícula ampliada). Después midieron por **crio-EM** la proteína silvestre: (C) clases 2D y (D) mapa 3D con simetría C6.
</div>

[[IMG img/emm05/pr5_cgea_a.jpg 80% fija]]
<p class="cap">Figura 1 del ejercicio. Original: Park, Kim, Baek, Jo… Ha (2025) <i>J. Microbiol.</i> 63, e2504013, fig. 1 (CC BY).</p>

**2.1.** Interprete la figura 1A. ¿Qué estado de oligomerización tiene CgeA? **(0,5 puntos)**

**2.2.** Interprete las figuras 1B y 1C. ¿Qué forma tiene la partícula? ¿Por qué en la tinción negativa se ven casi solo anillos y en las clases 2D de crio-EM aparecen también vistas «rectangulares»? ¿Es consistente con el SEC-MALS? **(0,75 puntos)**

<div class="enun" markdown="1">
El mapa de la proteína silvestre (1D) tenía poca resolución, y en él **no aparecían los 60 primeros residuos**, que AlphaFold 3 predice como dos hélices largas con **pLDDT bajo** unidas por bucles al núcleo hexamérico (residuos 61–133). Los autores introdujeron dos cisteínas (**A42C/D97C**) para formar un **puente disulfuro** que «atara» las hélices al núcleo, y repitieron la crio-EM (figura 2: A, micrografía; B, clases 2D; C, modelo de AlphaFold, izquierda, y modelo experimental, derecha, sobre el mapa). El mapa final tiene **3,05 Å** de resolución (FSC = 0,143). El bucle de los residuos 110–114, donde está la Thr112, no se ve en el mapa.
</div>

[[IMG img/emm05/pr5_cgea_b.jpg 62% fija]]
<p class="cap">Figura 2 del ejercicio. Original: Park <i>et al.</i> (2025), fig. 3 (CC BY).</p>

**2.3.** ¿Por qué no se ven en el mapa las hélices N-terminales ni el bucle 110–114? ¿Funcionó la estrategia del disulfuro para verlas? **(0,75 puntos)**

**2.4.** ¿Qué se puede ver en un mapa de 3,05 Å que no se veía en el de la figura 1D? **(0,5 puntos)**

**2.5.** En los métodos del paper, la resolución del mapa de la proteína silvestre es de **6,08 Å**, y en el texto de resultados y en el pie de la figura 1D, de **6,8 Å**. Además, el SEC-MALS da 84 kDa. Señale qué no cuadra y cómo lo comprobaría. **(0,5 puntos)**

*Paper:* Park, M., Kim, D., Baek, Y., Jo, E. … Ha, N.-C. (2025) «Cryo-EM structure of the glycosylated protein CgeA in the crust of *Bacillus subtilis* endospores». *J. Microbiol.* 63, e2504013. DOI 10.71150/jm.2504013.

##### P3 · Orientación preferente: fundir la muestra con un láser (copia la forma de un apartado de «fundamento + interpretación»)

<div class="enun" markdown="1">
Al preparar una rejilla de crio-EM, muchas proteínas se **pegan a la interfase aire-agua** de la capa de líquido por su cara más hidrofóbica antes de congelarse, y quedan casi todas en la misma orientación. Un grupo de investigadores de Lausana propuso una solución: **fundir** la muestra ya vitrificada con un pulso de **láser de 30 µs** (tras depositar encima una capa de 20 nm de hielo amorfo), dejar que las partículas giren mientras está líquida y volver a **vitrificarla** al apagar el láser.

La figura muestra el esquema (a, b) y, para tres complejos, el mapa 3D y la **distribución de orientaciones** de las partículas (elevación frente a azimut; rojo = muchas partículas, blanco = ninguna) en una muestra convencional (arriba) y en una muestra «fundida y revitrificada» (abajo): (c) **proteasoma T20S** (simetría D7), (d) **subunidad 50S del ribosoma** (sin simetría, C1) y (e) **hemaglutinina** (C3). Debajo de cada mapa se da el **SCF\*** (de 0 a 1; 1 = todas las orientaciones igual de representadas) y la resolución.
</div>

[[IMG img/emm05/pr5_laser.jpg 90% fija]]
<p class="cap">Figura del ejercicio. Original: Straub, Harder, Mowry, Barrass… Lorenz (2025) <i>Nat. Methods</i> 22, 1880, fig. 3 (CC BY).</p>

**3.1.** Explique por qué la crio-EM necesita partículas en **muchas orientaciones** distintas para reconstruir un mapa 3D. ¿Qué le pasa al mapa si faltan vistas? **(0,75 puntos)**

**3.2.** Interprete las distribuciones de orientaciones de las muestras convencionales. ¿Cuál de los tres complejos tiene el problema más grave? ¿Por qué el proteasoma lo sufre menos? **(0,75 puntos)**

**3.3.** Interprete el efecto del tratamiento en los tres complejos, con el SCF\* y la resolución. ¿Mejora siempre? **(0,75 puntos)**

**3.4.** Proponga otra forma de conseguir más vistas de una proteína con orientación preferente. **(0,25 puntos)**

*Paper:* Straub, M. S., Harder, O. F., Mowry, N. J., Barrass, S. V. … Lorenz, U. J. (2025) «Laser flash melting cryo-EM samples to overcome preferred orientation». *Nat. Methods* 22, 1880–1886. DOI 10.1038/s41592-025-02796-y.

##### P4 · La lisozima por crio-EM: el problema de las proteínas pequeñas (copia la forma de Enero 2025, pregunta 1: técnica + ejes + interpretación)

<div class="enun" markdown="1">
La **lisozima** (14 kDa) es la proteína más estudiada por rayos X, pero nunca se había resuelto por crio-EM de partículas aisladas. Un grupo de investigadores de Oxford la unió a un «andamio» de **dos nanocuerpos unidos covalentemente** (un *homoDi-Gembody*, homoDiGb), de modo que cada complejo lleva **dos lisozimas** y pesa unos **60 kDa**. La figura muestra: (a) una micrografía (barra de 5 nm), (b) clases 2D, (c) el procesado (número de partículas en cada paso, clasificación 3D en 8 clases y refinamiento local con una **máscara** sobre una lisozima), (d) detalles del mapa final, (e) curvas **FSC** del mapa completo (*Whole*) y del refinamiento local (*Local*) y (f) distribución de orientaciones.
</div>

[[IMG img/emm05/pr5_lyz.jpg 84% fija]]
<p class="cap">Figura del ejercicio. Original: Yi, Mamalis, Ye, Carrique… Gilbert (2025) <i>Nat. Chem. Biol.</i>, Extended Data Fig. 6 (CC BY).</p>

**4.1.** ¿Por qué es tan difícil ver por crio-EM una proteína de 14 kDa? ¿Cómo lo resuelve el andamio de nanocuerpos? **(0,75 puntos)**

**4.2.** Explique qué se representa en la figura (e) y cómo se obtiene de ella la resolución. ¿Qué resolución tiene el mapa de la lisozima? **(0,75 puntos)**

**4.3.** ¿Por qué el refinamiento local da mejor resolución que el mapa completo? ¿Qué indica la clasificación 3D en 8 clases de tamaño parecido? **(0,5 puntos)**

**4.4.** Con esa resolución, ¿qué se puede ver en el mapa (figura d)? ¿Qué técnica daría la estructura de la lisozima con más detalle, y por qué aun así tiene interés hacerla por crio-EM? **(0,5 puntos)**

**4.5.** Interprete la figura (f). **(0,25 puntos)**

*Paper:* Yi, G., Mamalis, D., Ye, M., Carrique, L. … Gilbert, R. J. C. (2025) «Covalently constrained 'Di-Gembodies' enable parallel structure solutions by cryo-EM». *Nat. Chem. Biol.* DOI 10.1038/s41589-025-01972-7.

##### P5 · Leer una curva FSC y elegir el mapa (figuras simuladas; copia la forma de una pregunta de interpretación)

<div class="enun" markdown="1">
⚠️ **Figuras calculadas por mí** (no son de un paper), para practicar la lectura de una FSC. Un grupo de investigadores ha procesado dos conjuntos de datos de crio-EM de la **β-galactosidasa** (465 kDa, tetrámero). La figura 1 muestra las curvas **FSC** entre medios mapas independientes de los dos mapas resultantes. La figura 2 muestra cómo se ve un mismo fragmento de proteína a distintas resoluciones.
</div>

[[IMG img/emm05/f5_fsc.jpg 64%]]
<p class="cap">Figura 1 del ejercicio (la del apartado 6.7). ⚠️ Calculada por mí.</p>

[[IMG img/emm05/x5_res.jpg 90%]]
<p class="cap">Figura 2 del ejercicio (la del apartado 6.8). ⚠️ Calculada por mí con la lisozima.</p>

**5.1.** ¿Qué resolución tiene cada mapa? ¿Por qué se usa el umbral 0,143 y no 0,5? ¿Qué resolución daría cada mapa con el criterio 0,5? **(0,75 puntos)**

**5.2.** Los investigadores quieren saber qué cadenas laterales del sitio activo se unen a un inhibidor. ¿Les sirve cada mapa? Use la figura 2. **(0,5 puntos)**

**5.3.** En el mapa «bueno», un bucle de la superficie no se ve. ¿Significa que el mapa está mal? ¿Qué otra técnica estudiaría ese bucle? **(0,5 puntos)**

**5.4.** Si en lugar de dividir las partículas en dos mitades al azar se hubieran refinado juntas y después divididas, ¿cómo cambiaría la FSC? **(0,25 puntos)**

# 12.Soluciones de los ejercicios propuestos

Cada apartado lleva una **«Respuesta de 10»**, escrita como la pondrías en el examen. Lo que no sale ni en las diapositivas ni en el paper va marcado con ⚠️.

###### P1 · Péptidos p3

**1.1. Respuesta de 10:** Es **TEM con tinción negativa**. Se deposita la muestra sobre una rejilla con película de carbono, se añade una sal de un metal pesado (aquí **acetato de uranilo**) y se deja secar: la sal rodea a las estructuras y las moldea. Un haz de electrones acelerados atraviesa la muestra; los átomos pesados de la sal **dispersan muchísimos electrones** (se ven **oscuros**), mientras que el péptido, que desplaza la sal y es de átomos ligeros, deja pasar más (se ve **claro**). Es una **proyección 2D** con mucho contraste pero baja resolución (**10–15 Å**): solo se ve la silueta. En el **monómero** no se ve nada porque un péptido de ~2,4 kDa mide ~1–2 nm: está por debajo de lo que resuelve la tinción negativa y no da contraste suficiente. Lo que sí confirma la imagen es que la muestra de partida **no tiene agregados**.

**1.2. Respuesta de 10:** Los dos péptidos siguen la misma secuencia: **monómero** (nada visible) → **oligómeros** (puntos pequeños) → **protofibras** cortas y curvas → **fibras** largas y no ramificadas, típicas del **amiloide**. Las fibras se diferencian en la **torsión** y la **anchura**: las de **p3₄₀** giran poco (distancia entre giros ≈ **120 nm**, rango 106–134) y son anchas (**11–14 nm**); las de **p3₄₂** están mucho más **retorcidas** (≈ **56 nm**, 41–71) y son más estrechas (**8–12 nm**). Además, las de p3₄₀ se parecen a las de **Aβ₄₀** y las de p3₄₂ a las de **Aβ₄₂**: perder los 16 primeros residuos no cambia la morfología de la fibra. La dispersión de valores indica cierto **polimorfismo**.

**1.3. Respuesta de 10:** El **CD en el UV lejano** (Tema 3) mide la estructura secundaria. El **monómero** tiene un mínimo intenso hacia **198 nm**: **ovillo aleatorio** (desordenado). Las **fibras** tienen un **mínimo a 217 nm** y un **máximo a 195–198 nm**: espectro de **lámina β**, el de la estructura **cruzada β** del amiloide. Los **oligómeros** son intermedios: algo de lámina β, pero la mezcla todavía tiene mucho monómero desordenado. Es **consistente** con el TEM: el monómero no tiene estructura ni se ve, y a medida que aparecen protofibras y fibras aumenta la lámina β.

**1.4. Respuesta de 10:** Una **clase 2D** es el **promedio** de muchas partículas que tienen la **misma orientación** (y forma), alineadas entre sí. Al promediar N imágenes, la señal se suma y el ruido se compensa: la **relación señal-ruido mejora como √N**, y se ven detalles (el canal central del anillo) que en una partícula suelta no se distinguen. **Limitaciones:** con **~150 partículas** la mejora es pequeña (√150 ≈ 12 veces) y puede haber **sesgo** (si se eligen las partículas a mano, se pueden «crear» formas por alineamiento de ruido); además, la **tinción negativa** solo da la **silueta** del molde de sal, puede **aplastar** o deformar oligómeros pequeños y no deja ver el interior. Un canal de 1–2 nm está en el límite de lo que resuelve. Son anillos **probables**, no una estructura.

**1.5. Respuesta de 10:** **Crio-EM** (de partículas aisladas o, en la membrana, **tomografía crio-ET**), con los oligómeros **hidratados** en hielo vítreo, sin tinción, para ver la densidad del propio péptido. Mejor aún, **insertados en membranas** (liposomas o **nanodiscos**, T5 diap. 46), que es donde formarían el poro. Habría que recoger muchas más partículas (cientos de miles) y separar las distintas especies por **clasificación 2D y 3D**, porque los oligómeros son heterogéneos. ⚠️ Los autores citan que ya lo hicieron con Aβ₄₂ por crio-EM y crio-ET. Los poros también se pueden estudiar funcionalmente por patch-clamp (lo hacen en el paper: conductancias de ~200 pS).

###### P2 · CgeA

**2.1. Respuesta de 10:** El **SEC-MALS** (Tema 2) mide la **masa molar absoluta** de lo que sale de la columna, sin depender de la forma. El pico principal (≈ 27 min) tiene una masa casi **constante de 84 kDa** a lo largo del pico (una sola especie). La CgeA tiene 133 residuos: ⚠️ ≈ **15 kDa** por subunidad (≈ 17 kDa con la cola de His, cálculo mío con ~110 Da por residuo). 84/15 ≈ 5,6, es decir, unas **6 subunidades**: un **hexámero**. El pequeño pico anterior (≈ 25 min) es una especie mayor, minoritaria (agregados u oligómeros de hexámeros).

**2.2. Respuesta de 10:** La tinción negativa muestra **partículas sueltas, homogéneas**, de **~10 nm**, con forma de **anillo** o **rosquilla** con un **poro central** (recuadro). Las clases 2D de crio-EM muestran **dos tipos de vista**: anillos con **simetría de 6** (vista desde arriba) y formas **rectangulares** (vista de lado, el anillo de canto). En la tinción negativa se ven casi solo anillos porque la partícula, plana, **se apoya sobre su cara** en la película de carbono al secarse: **orientación preferente**. En crio-EM, en hielo, las partículas están más **al azar** y aparecen vistas laterales, imprescindibles para reconstruir en 3D. Es **consistente** con el SEC-MALS: un anillo de **6 subunidades** con simetría C6.

**2.3. Respuesta de 10:** Lo que **no se ve** en un mapa de crio-EM es lo que **no tiene una posición fija** en todas las partículas: al promediar miles de partículas, una parte **flexible** está en un sitio distinto en cada una y su densidad se **difumina** hasta desaparecer. Las hélices N-terminales están unidas al núcleo por **bucles flexibles** (AlphaFold les da **pLDDT bajo**, poca confianza) y el bucle 110–114 está en la superficie: los dos son **flexibles o desordenados**. La estrategia del disulfuro **no funcionó del todo**: mejoró la calidad global del mapa (de ~6 a 3,05 Å), pero las hélices N-terminales **siguen sin verse** (en amarillo en el modelo de AlphaFold, fuera del mapa; solo hay una densidad débil, la flecha), y los autores reconocen que **el disulfuro no se ve** en el mapa. ⚠️ Es posible que no se forme, o que las hélices sigan moviéndose. Es como los residuos «que faltan» en un cristal (Tema 6).

**2.4. Respuesta de 10:** A **~6–7 Å** solo se ven la **forma** del hexámero y, como mucho, las hélices como cilindros: no se puede construir un modelo atómico (por eso usaron AlphaFold). A **3,05 Å** se ve la **cadena principal** y las **cadenas laterales** grandes, así que se puede construir el **modelo atómico** y ver las **interacciones**: los enlaces de hidrógeno entre Ser84 y Thr82 de una subunidad y Glu127 de la vecina alrededor del poro, y las interacciones **hidrofóbicas** y de **apilamiento π-π** entre subunidades. Y se ve que la Thr112 (la que se glicosila) queda en la superficie expuesta del hexámero.

**2.5. Respuesta de 10:** **6,08 Å y 6,8 Å no son lo mismo**: es una errata en una de las dos partes del paper. Se comprueba con la **curva FSC** (Supplementary Fig. S1) y la tabla de datos (Table S2): la resolución es la frecuencia a la que la FSC entre medios mapas cruza **0,143**. Sobre la masa: 84 kDa entre 6 da **14 kDa por subunidad**, que cuadra con los 133 residuos **sin** la cola de His, pero la proteína se purificó con una cola de His N-terminal (≈ 2–3 kDa más por subunidad, ⚠️ si no se cortó). Con la cola, un hexámero pesaría ~100 kDa. Hay que comprobar si se cortó la cola y comparar con la masa teórica; o el SEC-MALS subestima la masa (por ejemplo, por un mal valor de dn/dc), o la muestra es una mezcla con algo de pentámero. Además, en la figura 1A la curva de masa a la izquierda (≈ 22–24 min) baja de 300 a 150 kDa y es muy ruidosa: es la **zona sin proteína** (señal baja) y no debería representarse.

###### P3 · Orientación preferente

**3.1. Respuesta de 10:** Cada imagen de crio-EM es una **proyección 2D** de la partícula a lo largo del haz. Para reconstruir el objeto 3D hacen falta proyecciones desde **todas las direcciones** (como en un TAC): cada proyección aporta información sobre un «corte» del objeto en el espacio de Fourier, y solo con muchas orientaciones distintas se llena todo el espacio. Si las partículas tienen **orientación preferente** (se pegan a la interfase aire-agua siempre por la misma cara), faltan vistas: el mapa queda **mal muestreado** en algunas direcciones, sale **estirado o con artefactos** (rayas) en esa dirección, con resolución **anisótropa** (buena en unas direcciones y mala en otras), y a veces ni siquiera se puede reconstruir. Lo dice la diapositiva: **cuanto más amplio sea el rango de ángulos, más fidedigna será la reconstrucción 3D**.

**3.2. Respuesta de 10:** El **50S** (d, arriba) es el peor: casi toda la gráfica está **en blanco** (orientaciones sin ninguna partícula) y las partículas se concentran en **unas pocas manchas**: SCF\* = **0,42**. La **hemaglutinina** (e) tiene una preferencia clara por las vistas de **arriba y abajo** (franjas rojas en la parte alta y baja), SCF\* = 0,60. El **proteasoma** (c) prefiere las **vistas laterales** (la banda roja en elevación ≈ 0), pero tiene partículas en todas las orientaciones: SCF\* = 0,89. Lo sufre menos porque tiene **simetría D7**: cada partícula aporta 14 vistas equivalentes, y con muy pocas orientaciones distintas ya se cubren todas. El 50S **no tiene simetría** (C1) y necesita todas las vistas de verdad.

**3.3. Respuesta de 10:** En el **50S** el tratamiento redistribuye las partículas por casi todas las orientaciones: el SCF\* sube de **0,42 a 0,90** y la resolución mejora algo (**3,5 → 3,4 Å**), y según los autores desaparecen los artefactos del mapa. En el **proteasoma**, el SCF\* sube de 0,89 a 0,97 (el reparto ya era bueno), pero la resolución **no mejora** (2,6 → 2,8 Å; ⚠️ puede deberse a que el hielo queda algo más grueso, menos partículas u otras diferencias entre muestras). En la **hemaglutinina** no funciona: el SCF\* casi no cambia (**0,60 → 0,58**) y la resolución empeora un poco (2,9 → 3,0 Å); según los autores, porque al estar líquida la muestra las partículas **vuelven a pegarse** a la interfase en su orientación preferida. **No mejora siempre:** ayuda mucho cuando faltan vistas por completo (50S), poco cuando la distribución ya era aceptable, y nada si la proteína se readsorbe enseguida.

**3.4. Respuesta de 10:** **Inclinar la rejilla** en el microscopio (por ejemplo 30–40°) al tomar las imágenes, para ver la misma partícula desde otro ángulo (con el inconveniente de que el hielo parece más grueso y el desenfoque varía en la imagen). Otras opciones citadas en el paper: añadir **detergentes** o proteínas pequeñas que tapen la interfase aire-agua, usar soportes de **grafeno** u **óxido de grafeno**, **vitrificar más rápido** para que las partículas no lleguen a la interfase, o unir un **Fab o un nanocuerpo** que cambie la cara que se pega.

###### P4 · Lisozima con homoDiGb

**4.1. Respuesta de 10:** Una proteína de 14 kDa es muy **pequeña** (~3 nm) y está hecha de átomos ligeros: en el hielo da **muy poco contraste**, y con la dosis baja (daño por radiación) su imagen queda enterrada en el ruido. Así no se puede **localizar** la partícula en la micrografía ni, sobre todo, **determinar su orientación** al alinearla: sin orientaciones fiables no hay reconstrucción 3D. Por eso menos del 3,5 % de las estructuras del EMDB son de menos de 100 kDa (según los autores). El andamio de dos nanocuerpos unidos covalentemente forma un complejo **más grande** (~60 kDa, con dos lisozimas), **rígido** y con una forma **asimétrica y reconocible** (en «V»), así que las partículas se ven y se pueden alinear; las lisozimas «van de pasajeras».

**4.2. Respuesta de 10:** Es la **curva FSC** (correlación de capas de Fourier) *gold standard*: las partículas se dividen en **dos mitades independientes**, se hace un mapa con cada una y se calcula su correlación para cada **frecuencia espacial** (cada tamaño de detalle). A frecuencias bajas (detalles grandes) los dos mapas coinciden (FSC ≈ 1); a frecuencias altas el ruido domina y la correlación cae a 0. La **resolución** es la frecuencia a la que la FSC cruza el umbral **0,143** (línea discontinua). El mapa completo tiene **3,53 Å** y el refinamiento local sobre la lisozima, **3,16 Å**. ⚠️ En la figura el eje X no está rotulado (frecuencia espacial, Å⁻¹).

**4.3. Respuesta de 10:** El complejo **no es totalmente rígido**: las dos mitades pueden **oscilar** un poco una respecto de la otra (los autores lo miden con un análisis de variabilidad 3D). Si se alinea la partícula entera, las partes que se mueven se emborronan. Con una **máscara** sobre una sola lisozima y su nanocuerpo, el programa alinea solo esa parte, y su densidad sale más nítida (**3,16 Å** frente a 3,53 Å). La **clasificación 3D en 8 clases** de tamaño parecido (10–14 % cada una) con mapas casi iguales indica **heterogeneidad continua** (pequeños movimientos), no estados bien distintos; los autores se quedan con las mejores clases (233 961 partículas de 1,27 millones iniciales). Es lo de la diapositiva 39: **calidad mejor que cantidad**.

**4.4. Respuesta de 10:** A **3,2 Å** se ve la **cadena principal** con sus hélices y la mayoría de **cadenas laterales** (los recuadros de los residuos 21–40 y 87–110), y se puede **construir el modelo atómico**; incluso se identifican interacciones en la interfase (con un ion cloruro, en rojo). La **cristalografía de rayos X** (Tema 6) da la lisozima a **resolución mucho mayor** (< 1 Å, cristaliza muy bien). El interés de hacerla por crio-EM es **demostrar el método**: si funciona con una proteína de 14 kDa, se puede aplicar a proteínas pequeñas **que no cristalizan** o a varias proteínas a la vez (con los heteroDiGb), sin necesidad de cristales.

**4.5. Respuesta de 10:** Es la **distribución de orientaciones** de las partículas usadas en el mapa final: hay partículas en **todas** las orientaciones (no hay zonas en blanco), aunque con más densidad en algunas (rojo, elevación ≈ 0). No hay una orientación preferente grave: el mapa está bien muestreado en todas las direcciones, lo que hace fiable la resolución.

###### P5 · Curva FSC simulada

**5.1. Respuesta de 10:** El **mapa bueno** cruza 0,143 a **2,7 Å** y el **peor**, a **4,0 Å**. El umbral **0,143** se usa cuando la FSC se calcula entre **dos medios mapas independientes**: corresponde a la resolución que tendría el mapa **completo** (con todas las partículas) con una correlación de 0,5 con el objeto real. El criterio **0,5** es más estricto y se usaba antes: con él, el mapa bueno daría ≈ **3,5 Å** y el peor ≈ **4,7 Å** (donde las curvas cortan la línea de puntos).

**5.2. Respuesta de 10:** Con el **mapa bueno (2,7 Å)** sí: se ven casi todas las **cadenas laterales** (como el panel de 2 Å de la figura 2) y la densidad del inhibidor, así que se puede ver qué residuos lo tocan. Con el **peor (4,0 Å)** se ve la cadena principal y como mucho las cadenas laterales **grandes** (panel de 4 Å): se sabría **dónde** se une, pero no las interacciones concretas. Para eso harían falta más partículas buenas o mejor preparación, o un cristal (Tema 6).

**5.3. Respuesta de 10:** **No.** La resolución de 2,7 Å es **global**; las zonas flexibles tienen **peor resolución local**. Un bucle de superficie que tiene una posición distinta en cada partícula se **promedia** y su densidad desaparece: indica que es **flexible o desordenado**, no que el mapa esté mal. Se puede comprobar con un **mapa de resolución local**. Para estudiar su movilidad: **RMN** (relajación ¹⁵N y NOE heteronuclear, Temas 7–8), aunque la β-galactosidasa es demasiado grande para la RMN; mejor **dinámica molecular** (Tema 8), o el **factor B** si hay un cristal (Tema 6).

**5.4. Respuesta de 10:** Saldría **demasiado alta** (resolución «mejor» de la real). Si los dos medios mapas se refinan juntos, **comparten el mismo ruido** (el modelo de referencia «se ajusta» al ruido y lo copia en las dos mitades), y ese ruido común **correlaciona** incluso a frecuencias altas. La FSC no caería a cero y daría una resolución falsa (**sobreajuste**). Por eso se usa el método *gold standard*, con las dos mitades refinadas por separado desde el principio.
