<div class="cab" markdown="1">
<div class="t1">Tema 10 : Interacciones entre biomoléculas</div>
<div class="t2">2º CURSO / PRIMER CUATRIMESTRE</div>
<div class="n">JAVIER FALERO ÁLVAREZ</div>
<div class="g">GRADO EN BIOQUÍMICA · ESTRUCTURA DE MACROMOLÉCULAS</div>
<hr>
</div>

[[TOC]]

<div class="newpage"></div>

<div class="idea" markdown="1">
**En el examen, este tema cae casi siempre como «te doy un termograma de ITC, un sensorgrama de SPR o un espectro de STD: explica la técnica y di qué se une, cuánto y cómo»**. Ha salido en Enero 2026 (ITC de CERT con nanodiscos), Enero 2025 (SPR y STD de los inhibidores de CDK2), PfTMK (ITC con estequiometría distinta), SLR1 (ITC con calor de dilución), PTR1 (cribado por STD) y en varias preguntas de «¿qué otra técnica usaría para medir la afinidad?». Lo imprescindible está en los apartados **3, 4, 5, 7 y 9**.

Los dibujos 3D usan estructuras reales: **barnasa–barstar** (1BRS), **plastocianina–citocromo f** (2PCF), la **proteasa del VIH-1 con amprenavir** (3NU3), la **quinasa p38 con SB203580** (1A9U) y **estreptavidina–biotina** (1STP). Las superficies enterradas, los residuos de interfaz, el CSP y el «epítopo STD» de los dibujos están **calculados** sobre esas estructuras; las curvas de las gráficas, con los modelos de las diapositivas.
</div>

# 1.Las interacciones en la célula: difusión y encuentro <span class="nx">· solo leer</span>

La célula está **abarrotada** (*crowding*): 300–400 g/L de macromoléculas. Las proteínas se unen a otras proteínas (máquinas moleculares, receptores, complejos de señalización), a lípidos y a ácidos nucleicos. Antes de unirse, **tienen que encontrarse**, y eso depende de la **difusión**.

**Coeficiente de difusión (Stokes-Einstein):** **D = k<sub>B</sub>T/f**, con **f = 6πηr** (η, viscosidad; r, radio hidrodinámico). Cuanto más grande la molécula o más viscoso el medio, más despacio difunde. En el citoplasma D es varias veces menor que en agua.

**Constante de encuentro (límite difusional):** k<sub>enc</sub> = 4·10³·π·N<sub>0</sub>·r<sub>AB</sub>·(D<sub>A</sub> + D<sub>B</sub>) M⁻¹s⁻¹, del orden de **10⁹–10¹⁰ M⁻¹s⁻¹** para moléculas pequeñas; para proteínas, que solo se unen si chocan **en la orientación correcta**, la k<sub>on</sub> real suele ser **10⁵–10⁷ M⁻¹s⁻¹** (⚠️ este rango no está en la diapositiva).

**Canalización (*channelling*, Berg y von Hippel).** Buscar la diana es más rápido si se **reduce la dimensionalidad**: en 3D, τ<sub>3D</sub> = (R²/3D<sub>3D</sub>)·(R/ρ); pegada a una membrana (2D), τ<sub>2D</sub> = (R²/2D<sub>2D</sub>)·ln(R/ρ); deslizándose por el DNA (1D), τ<sub>1D</sub> = R²/3D<sub>1D</sub> (R, distancia que recorrer; ρ, tamaño de la diana). Así encuentran su sitio los factores de transcripción, y así pasan los transportadores de electrones entre los complejos de la mitocondria (supercomplejos). Las **modificaciones postraduccionales** pueden cambiar estas rutas de difusión (citocromo c fosforilado, Moreno-Beltrán 2017).

[[IMG img/emm10/c10_difusion.jpg 84% fija]]
<p class="cap">Izquierda: D frente al radio hidrodinámico (Stokes-Einstein, 25 °C) en agua y en un citoplasma unas 5 veces más viscoso. Derecha: tiempo medio de búsqueda en 3D, 2D y 1D (Berg-von Hippel, con D y ρ típicos): a distancias grandes la búsqueda en menos dimensiones es mucho más rápida.</p>

# 2.Cómo se forma un complejo: el paisaje de energía <span class="bx">· base para el examen</span>

La **dinámica browniana** (BD) simula cómo dos proteínas se acercan por difusión, guiadas por la **electrostática**. El resultado es un **paisaje de energía** con tres zonas:

1. **Proteínas libres**: difunden de forma independiente.
2. **Complejo de encuentro** (*colectivo de colisión*): las dos proteínas están juntas, pero en **muchas orientaciones**, en un pozo **ancho y poco profundo**. Es dinámico: se forma y se rompe rápido.
3. **Complejo específico** (estado de unión funcional): tras **reorientarse y desolvatarse** la interfaz, se llega a **una orientación** concreta, en un pozo **estrecho y profundo**.

[[IMG img/emm10/c10_paisaje.jpg 82% fija]]
<p class="cap">Arriba: perfil de energía libre a lo largo de la coordenada de unión (esquema). Abajo, en 3D y con los mismos colores: barnasa (azul) y barstar (rojo) libres, chocando con cualquier orientación, y su complejo específico (1BRS), con una única orientación.</p>

# 3.Afinidad y cinética: K<sub>D</sub>, k<sub>on</sub>, k<sub>off</sub> y vida media <span class="ex">· ha caído en examen</span>

Para M + L ⇌ C, con **k<sub>on</sub>** (asociación, M⁻¹s⁻¹) y **k<sub>off</sub>** (disociación, s⁻¹):

- **Constante de disociación:** **K<sub>D</sub> = [M][L]/[C] = k<sub>off</sub>/k<sub>on</sub>** (en M). **Menor K<sub>D</sub> = más afinidad.** Es la concentración de ligando libre a la que la mitad de la proteína está unida.
- **Fracción unida (grado de saturación):** **α = [C]/[M]<sub>0</sub> = [L]/(K<sub>D</sub> + [L])**.
- **Tiempo de vida del complejo:** **λ = 1/k<sub>off</sub>**; **vida media: t<sub>1/2</sub> = λ·ln 2 = ln 2/k<sub>off</sub>**. En farmacología se llama **tiempo de residencia** (P3).
- **Energía libre:** **ΔG° = RT·ln K<sub>D</sub>** (= −RT·ln K<sub>a</sub>, con K<sub>a</sub> = 1/K<sub>D</sub>).

Dos complejos con la **misma K<sub>D</sub>** pueden ser muy distintos: uno se forma y se rompe deprisa (k<sub>on</sub> y k<sub>off</sub> altas) y otro despacio. Solo las técnicas **cinéticas** (SPR) lo distinguen; las de **equilibrio** (ITC, valoraciones) dan solo K<sub>D</sub>.

[[IMG img/emm10/c10_kd.jpg 80% fija]]
<p class="cap">Arriba a la izquierda: fracción unida frente a [L] libre para tres K<sub>D</sub> (el punto marca α = 0,5 en [L] = K<sub>D</sub>). Derecha: complejo que queda tras quitar el ligando libre, con tres k<sub>off</sub> y sus vidas medias. Abajo, en 3D: la interfaz barnasa (azul)–barstar (rojo), una de las uniones proteína–proteína más fuertes que se conocen (K<sub>D</sub> ≈ 10⁻¹⁴ M); los residuos de la interfaz están en barras y la superficie enterrada está calculada sobre 1BRS.</p>

**Tipos de complejos (Nooren y Thornton).** Según la afinidad y la vida media:

- **Obligados**: las subunidades no existen solas (muchos oligómeros). Son **permanentes**.
- **No obligados**: cada proteína existe sola. Pueden ser **permanentes** (fuertes, como barnasa–barstar o anticuerpo–antígeno) o **transitorios** (débiles, K<sub>D</sub> µM–mM, como los **complejos redox**: citocromo c, plastocianina, ferredoxina), que se forman y se rompen en milisegundos para pasar un electrón y soltarse. Algunos transitorios se vuelven **permanentes** si cambian las condiciones (fosforilación, unión de un ligando).

# 4.Calorimetría isotérmica de titulación (ITC) <span class="ex">· ha caído en examen</span>

## 4.1 El aparato y qué se mide

La **ITC** mide el **calor que se libera o se absorbe** cuando dos moléculas se unen, a **temperatura constante**. Hay dos celdas dentro de una **camisa adiabática**: la de **referencia** (agua o tampón) y la de **muestra** (con la proteína **M**). Una **jeringa** inyecta el **ligando L** en pequeñas alícuotas (inyecciones discretas) mientras agita. El aparato aplica la **potencia** necesaria para que las dos celdas sigan a la **misma temperatura**: si la unión desprende calor (**exotérmica**), hace falta **menos** potencia en la celda de muestra y el pico sale hacia **abajo** (en la mayoría de los aparatos; mira siempre la flecha «EXO» del eje).

Las concentraciones se eligen para que M **se sature** de L tras unas cuantas inyecciones. Como el calor se mide a **presión constante**, el calor de unión **es la entalpía**: **q = ΔH**.

[[IMG img/emm10/c10_aparatos.jpg 80% fija]]
<p class="cap">Esquema de la ITC (izquierda) y de la SPR (derecha, apartado 5).</p>

## 4.2 Del termograma a la isoterma: K<sub>D</sub>, n y ΔH

- **Termograma** (arriba): potencia (µcal/s) frente al tiempo. Cada inyección da un **pico**. Al principio casi todo el L inyectado se une y los picos son **grandes**; al ir ocupándose los sitios, **menguan**, hasta que solo queda el **calor de dilución** (picos pequeños e iguales).
- **Isoterma de unión** (abajo): el **área** de cada pico, dividida por los moles inyectados (kcal/mol de inyectante), frente a la **relación molar** L:M. Sale una **sigmoide**. Del ajuste a un modelo de sitios:
  - **ΔH**: la **altura del escalón** (de la meseta inicial a la final).
  - **n (estequiometría)**: la **relación molar del punto de inflexión**. n = 1, un L por M; n = 0,5, un L por cada dos M (por ejemplo, uno por dímero); n = 2, dos L por M.
  - **K<sub>D</sub>**: la **pendiente** del tramo central (más vertical, más afín).
  - Y de ahí **ΔG = RT ln K<sub>D</sub>** y **TΔS = ΔH − ΔG**. **Un solo experimento da toda la termodinámica.**

[[IMG img/emm10/c10_itc.jpg 80% fija]]
<p class="cap">Termogramas e isotermas calculados con el modelo de un tipo de sitios (K<sub>D</sub> = 0,5 µM, ΔH = −10 kcal/mol, con un calor de dilución de −0,6). Azul: n = 1; rojo: n = 0,5 (un ligando por dímero, como el dGMP en la PfTMK). Verde, ΔH; morado, la inflexión (n); naranja, la pendiente (K<sub>D</sub>).</p>

El ejemplo de la diapositiva es la **vancomicina** con el péptido **L-Lys-D-Ala-D-Ala** (el extremo de la pared bacteriana al que se une el antibiótico): unión exotérmica con la inflexión en la relación molar 1.

## 4.3 La forma de la curva: el valor c y el signo

⚠️ **Esto no viene en las diapositivas**, pero explica casi todos los «errores» de las ITC de los papers. La forma de la isoterma depende de **c = n·[M]·K<sub>a</sub>** = n·[M]/K<sub>D</sub>:

- **c entre ~10 y ~1000**: sigmoide clara; se obtienen bien **K<sub>D</sub>, n y ΔH**.
- **c ≪ 10** (unión débil o poca proteína): la curva es casi una **recta inclinada**, sin meseta; K<sub>D</sub> sale con mucho error y **n no se puede fijar** (P1, el compuesto A6).
- **c ≫ 1000** (unión muy fuerte): un **escalón vertical**; n y ΔH se leen muy bien, pero **K<sub>D</sub> no**: cualquier K<sub>D</sub> muy pequeña da la misma curva (P2, el Ap₄A, con K<sub>D</sub> «no determinada»). La solución es la **ITC de desplazamiento** (4.6).

**El signo de ΔH no dice si la unión es fuerte**: hay uniones **endotérmicas** (ΔH > 0, picos hacia arriba) muy afines, impulsadas por la **entropía**. La afinidad la da **ΔG**.

[[IMG img/emm10/c10_itc_c.jpg 86% fija]]
<p class="cap">Izquierda: isotermas con la misma ΔH y distinto valor c. Derecha: una unión exotérmica y otra endotérmica con la misma K<sub>D</sub>.</p>

## 4.4 El calor de dilución y los controles

El calor que mide el aparato **no es solo el de unión**:

**q<sub>medida</sub> = q<sub>unión</sub> + q<sub>dilución</sub> + q<sub>otros</sub> + q<sub>inyección</sub>**

- **q<sub>dilución</sub>**: al inyectar L en la celda se diluye; si L se **autoasocia** (péptidos, proteínas) o el tampón no es **idéntico** al de la celda, da calor. Se mide con un **control**: inyectar L sobre **tampón solo** (*injection of water into water* para el calor de la propia inyección).
- **q<sub>otros</sub>**: **ionización del tampón** (si la unión libera o capta protones, el tampón los capta o cede con su propia ΔH), cambios de conformación…
- **q<sub>inyección</sub>**: el trabajo mecánico de inyectar y agitar.

Por eso hay que **dializar** los dos componentes en el mismo tampón y **restar** el control. En la ITC de la SLR1 (EX-3), el calor de dilución es **endotérmico** y la unión exotérmica: al principio se compensan y los picos son casi nulos; al saturarse solo queda la dilución.

## 4.5 Firmas termodinámicas

Con ΔH y ΔG se sabe **qué impulsa** la unión (**ΔG = ΔH − TΔS**):

- **Entalpía favorable (ΔH < 0)**: se forman **puentes de H, pares iónicos e interacciones de van der Waals** mejores que los que había con el agua.
- **Entropía favorable (−TΔS < 0)**: **efecto hidrofóbico** (se liberan moléculas de agua ordenadas de las superficies apolares), cambios en el estado de **solvatación**. **Desfavorable**: se pierden **grados de libertad conformacional** (la proteína o el ligando se quedan rígidos al unirse).

Dos ligandos con la **misma K<sub>D</sub>** pueden tener **firmas muy distintas**. En el diseño de fármacos contra la proteasa del VIH, los inhibidores de última generación (como el **amprenavir** y sus sucesores) ganan afinidad con **ΔH más favorable** (puentes de H con la cadena principal del sitio activo), y son menos sensibles a las mutaciones de resistencia (⚠️ esto último no lo dijo el profesor).

[[IMG img/emm10/c10_firmas.jpg 74% fija]]
<p class="cap">Arriba: tres firmas con el mismo ΔG = −10 kcal/mol (valores ilustrativos): dirigida por entalpía, mixta y dirigida por entropía. Abajo, en 3D: la proteasa del VIH-1 (dímero, azul y azul claro) con el amprenavir (verde, 3NU3); en azul claro discontinuo, los puentes de H del inhibidor calculados sobre la estructura (≤ 3,3 Å), y en morado los colgajos (*flaps*) que se cierran encima.</p>

**Compensación entalpía-entropía.** Muchas veces, una mutación o un cambio de ligando que hace **más negativa ΔH** hace también **más negativa TΔS**, y ΔG apenas cambia (lo vimos en la PfTMK: el dGMP desprende más calor que el dTMP pero no se une más fuerte).

## 4.6 ITC de desplazamiento

Si un ligando **A** se une **demasiado fuerte** (c ≫ 1000), se pre-satura la proteína con un ligando **débil B** y se titula con A: A tiene que **desplazar** a B, y su afinidad **aparente** baja hasta un valor medible:

**K<sub>D</sub><sup>A|B</sup> = K<sub>D</sub><sup>A</sup>·(1 + [B]/K<sub>D</sub><sup>B</sup>)**

Midiendo por separado B (K<sub>D</sub><sup>B</sup>) y A sobre el complejo con B (K<sub>D</sub><sup>A|B</sup>), se despeja **K<sub>D</sub><sup>A</sup>**. El ejemplo de la diapositiva: **proteasa del VIH** titulada con **amprenavir** (a), con **acetil-pepstatina** (b) y la proteasa con acetil-pepstatina titulada con amprenavir (c).

[[IMG img/emm10/c10_desplaz.jpg 80% fija]]
<p class="cap">Isotermas calculadas: A sola (escalón, K<sub>D</sub> inaccesible), B sola (débil) y A sobre el complejo P·B con [B] = 200 µM (sigmoide medible). Valores ilustrativos.</p>

## 4.7 Errores típicos al leer una ITC

- «Los picos hacia abajo son endotérmicos». Depende del aparato: **mira la flecha EXO**. En la mayoría, abajo = exotérmico.
- «La reacción pasa de exotérmica a endotérmica al saturarse» (respuesta de compañeros en la SLR1, EX-3). La **unión** tiene siempre el mismo ΔH; lo que cambia es **cuánta unión hay** en cada inyección. Al final solo queda la **dilución**.
- «Mayor |ΔH| = más afinidad». La afinidad la da **ΔG** (K<sub>D</sub>), no ΔH (EX-2).
- «Sin sigmoide no hay unión». Puede ser unión **débil** (c bajo) o **inespecífica**; lo que sí indica es que no hay unión **saturable** medible en ese rango (EX-1).
- Leer n sin saber **qué va en la celda y qué en la jeringa**: n = 0,5 con la proteína en la celda es «un ligando por dímero»; si se invierten, sería al revés.

# 5.Resonancia de plasmón superficial (SPR) <span class="ex">· ha caído en examen</span>

## 5.1 Fundamento

Un haz de luz **polarizada** llega a través de un **prisma** a una lámina fina de **oro** (~50 nm) y se refleja. A un **ángulo** concreto, la energía de la luz excita los **plasmones** (oscilaciones colectivas de los electrones) del oro y la reflexión cae a un **mínimo**. Ese ángulo depende del **índice de refracción** justo al otro lado del oro (unos 200 nm). Sobre el oro se **inmoviliza** una de las moléculas (el **ligando**, en la jerga de SPR) y por un **canal de flujo** se hace pasar la otra (el **analito**). Cuando el analito se une, **aumenta la masa** junto a la superficie, cambia el índice de refracción y **se desplaza el ángulo**. La señal se da en **unidades de respuesta (RU)**: 1 RU ≈ 1 pg/mm² de proteína unida (⚠️ esta equivalencia no está en la diapositiva). Todo en **tiempo real y sin marcaje**.

## 5.2 La inmovilización

Hay que fijar una de las moléculas a la superficie (previamente modificada, normalmente con una matriz de dextrano carboximetilado, el chip **CM5**):

- **Adsorción física**.
- **Unión covalente** (por ejemplo, acoplamiento por aminas: las Lys de la proteína a los carboxilos activados de la matriz).
- **Por afinidad**: **estreptavidina–biotina** (la estreptavidina está en el chip y la molécula va biotinilada; K<sub>D</sub> ≈ 10⁻¹⁴ M, prácticamente irreversible), **antígeno–anticuerpo**, **Ni²⁺–cola de His**…

Siempre se usa un **canal de referencia** sin ligando (o con una proteína irrelevante) y se resta, para quitar el cambio de índice de refracción del propio tampón y la unión inespecífica.

## 5.3 El sensorgrama: k<sub>on</sub>, k<sub>off</sub> y K<sub>D</sub>

El **sensorgrama** es la respuesta (RU) frente al tiempo:

1. **Línea base** (solo tampón).
2. **Asociación**: se inyecta el analito y la señal **sube**. La velocidad depende de **k<sub>on</sub>·C + k<sub>off</sub>**.
3. **Equilibrio (meseta)**: la señal se estabiliza en **R<sub>eq</sub>**, cuando se unen tantas moléculas como se sueltan.
4. **Disociación**: se vuelve a pasar tampón y la señal **baja** con una exponencial de constante **k<sub>off</sub>**.
5. **Regeneración**: una solución (pH bajo, sal alta) despega lo que queda para el siguiente ciclo.

Ajustando las curvas a distintas concentraciones se obtienen **k<sub>on</sub>** y **k<sub>off</sub>**, y **K<sub>D</sub> = k<sub>off</sub>/k<sub>on</sub>**. También se puede sacar K<sub>D</sub> del **equilibrio**: R<sub>eq</sub> frente a C es una hipérbola que llega a la mitad de su máximo en C = K<sub>D</sub>. La **vida media** del complejo es **τ<sub>1/2</sub> = ln 2/k<sub>off</sub>**.

[[IMG img/emm10/c10_spr.jpg 84% fija]]
<p class="cap">Arriba: sensorgramas calculados (modelo 1:1, k<sub>on</sub> = 10⁵ M⁻¹s⁻¹, k<sub>off</sub> = 10⁻² s⁻¹) a seis concentraciones, con sus fases, y la meseta frente a la concentración (K<sub>D</sub> = 100 nM). Abajo, en 3D: estreptavidina (azul) con biotina (esferas verdes, 1STP), la pareja que se usa para capturar moléculas biotiniladas en el chip.</p>

## 5.4 El ejemplo de la diapositiva: IL-7 y heparina

La interleucina 7 se une a la heparina con **dos afinidades** (Zhang 2012): baja (**k<sub>on</sub> = 177 M⁻¹s⁻¹, k<sub>off</sub> = 0,011 s⁻¹, K<sub>D</sub> = 62 µM**) y alta (**k<sub>on</sub> = 61.000 M⁻¹s⁻¹, k<sub>off</sub> = 0,012 s⁻¹, K<sub>D</sub> = 440 nM**). La **k<sub>off</sub> es casi igual**: el complejo dura lo mismo (t<sub>1/2</sub> ≈ 60 s) y la diferencia de afinidad está **toda en k<sub>on</sub>**, es decir, en lo fácil que es **formar** el complejo.

⚠️ **Error en la diapositiva (o redondeo del paper):** con los datos de la fila de alta afinidad, k<sub>off</sub>/k<sub>on</sub> = 0,012/61.000 = **197 nM**, no 440 nM. El de baja sí cuadra (0,011/177 = 62 µM). La diferencia puede venir de que la K<sub>D</sub> se sacó del equilibrio y no de las constantes cinéticas, pero si te lo dan en un examen, **comprueba siempre K<sub>D</sub> = k<sub>off</sub>/k<sub>on</sub>**.

[[IMG img/emm10/c10_il7.jpg 80% fija]]
<p class="cap">Sensorgramas calculados con las constantes de la diapositiva para la IL-7 con heparina: la baja afinidad necesita concentraciones de µM a cientos de µM para dar la misma señal que la alta a sub-µM; las dos se disocian igual de rápido.</p>

## 5.5 Errores típicos al leer un SPR

- «La meseta indica que el compuesto se queda unido mucho tiempo» (compañeros, Enero 2025, EX-4). La meseta es el **equilibrio durante la inyección**; lo que dice cuánto dura el complejo es la **disociación**.
- Una disociación que **no vuelve a la línea base** puede ser unión **covalente** o casi irreversible, pero también **unión inespecífica** a la matriz o **agregación** del analito.
- Curvas «cuadradas» (subida y bajada instantáneas): k<sub>on</sub> y k<sub>off</sub> demasiado rápidas para el aparato; **solo** se puede usar el equilibrio (P1, compuesto A6). A veces es solo el **salto de índice de refracción** del tampón (típico con DMSO), y hay que restarlo con el canal de referencia.
- Si el analito se une más rápido de lo que llega por el flujo (**transporte de masa**), la k<sub>on</sub> sale falsa (⚠️ no está en las diapositivas).

# 6.Complejos proteína–proteína: electrostática, interfaces y hot spots <span class="bx">· base para el examen</span>

## 6.1 Electrostática

Muchos complejos transitorios se forman porque las dos proteínas tienen **parches de carga opuesta** (por ejemplo, el **parche ácido** de la plastocianina frente a las **lisinas** del citocromo f). La electrostática **orienta** a las proteínas en el complejo de encuentro y acelera la asociación. Se comprueba midiendo la constante de velocidad frente a la **fuerza iónica (I)**: la sal **apantalla** las cargas, y

**ln k = ln k<sub>∞</sub> − ΔV(I)/k<sub>B</sub>T**

donde k<sub>∞</sub> es la constante a fuerza iónica infinita (sin electrostática) y ΔV, la energía de interacción electrostática. Si se atraen (ΔV < 0), **k baja al subir la sal**; si se repelen, **sube**. Con **mutantes de carga** (de la diapositiva: WT, D47R, D44K, D44A/D47A, D44K/D47K; Watkins 1994 y De la Cerda 1999) la pendiente cambia: neutralizar una carga la reduce y **invertirla** puede convertir la atracción en repulsión.

[[IMG img/emm10/c10_ionica.jpg 72% fija]]
<p class="cap">Arriba: ln k frente a √I para un silvestre que atrae y mutantes que neutralizan o invierten cargas (modelo de la diapositiva, valores ilustrativos). Abajo, en 3D: el complejo plastocianina (azul)–citocromo f (naranja, con su hemo; 2PCF): el parche ácido de la plastocianina (esferas rojas, D/E 42–61) frente a las lisinas del citocromo f (esferas azules); en verde azulado, el cobre.</p>

## 6.2 Interfaces

La **interfaz** es la superficie que queda **enterrada** al formarse el complejo: la suma de la superficie accesible al disolvente de las dos proteínas libres, menos la del complejo. En la diapositiva, la del **citocromo f–plastocianina** es de **1138 Å²** (525 de la Cf y 613 de la Pc). Las interfaces de complejos permanentes suelen ser **mayores** y más **hidrofóbicas**; las de complejos transitorios, más pequeñas y **polares**, con más agua y más cargas (⚠️ esta generalización no la dijo el profesor).

⚠️ Al calcular la superficie enterrada sobre la estructura **2PCF** (Shrake-Rupley, sonda de 1,4 Å) sale **≈ 1660 Å²**, más que los 1138 Å² de la diapositiva. La diapositiva parece corresponder a otro complejo o a otro programa (el valor depende del modelo, de la especie y del método). Para barnasa–barstar (1BRS) sale **≈ 1550 Å²**.

## 6.3 Barrido de alaninas y *hot spots*

Se muta a **Ala** cada residuo de la interfaz y se mide la pérdida de energía de unión, **ΔΔG = ΔG<sub>mutante</sub> − ΔG<sub>silvestre</sub>**. Casi siempre, **unos pocos residuos** (los ***hot spots***, ΔΔG ≥ 2 kcal/mol) aportan casi toda la energía, y suelen estar en el **centro** de la interfaz, rodeados de residuos que la **aíslan del agua**. El ejemplo de la diapositiva es el complejo **angiogenina–inhibidor de ribonucleasa** (DeLano 2002); el más famoso es **barnasa–barstar**.

[[IMG img/emm10/c10_alascan.jpg 72% fija]]
<p class="cap">Arriba: ΔΔG al mutar a Ala residuos de la interfaz barnasa–barstar (valores aproximados de Schreiber y Fersht, 1995; ⚠️ no están en la diapositiva). Rojo, ≥ 4 kcal/mol; naranja, 2–4; gris, < 2. Abajo, en 3D con los mismos colores: los hot spots sobre 1BRS, agrupados en el centro de la interfaz.</p>

## 6.4 Proteínas desordenadas (IDPs) <span class="nx">· solo leer</span>

Muchas interacciones las hacen **regiones desordenadas** que reconocen a su diana con **motivos lineales cortos**: **SLiMs** (*short linear motifs*), **ELMs** (*eukaryotic linear motifs*, la base de datos que los recoge) y **MoRFs** (*molecular recognition features*, tramos que **se pliegan al unirse**). Una IDP puede unir varias dianas con el mismo motivo (**alovalencia**). Son interacciones de **afinidad moderada y alta especificidad**, ideales para la señalización. Un caso extremo es la protimosina α con la histona H1 (EX-6): **dos IDPs** que forman un complejo de altísima afinidad **sin plegarse**.

# 7.La interfaz por RMN <span class="ex">· ha caído en examen</span>

La RMN da información **residuo a residuo** de la interfaz: **NOEs intermoleculares** (si la unión es fuerte), **transferencia de saturación**, **cartografía de desplazamientos químicos** (CSP), de intercambio H/D, **paramagnética** y **acoplamientos dipolares residuales**.

## 7.1 Los regímenes de intercambio

Lo que se ve en una valoración depende de la **velocidad de intercambio** entre libre y unido (**k<sub>ex</sub> = k<sub>on</sub>[L] + k<sub>off</sub>**) comparada con la **diferencia de frecuencias** entre las dos formas (Δω):

- **Lento** (k<sub>ex</sub> ≪ Δω; uniones **fuertes**): **dos señales**, la de la libre baja y la de la unida crece.
- **Rápido** (k<sub>ex</sub> ≫ Δω; uniones **débiles**, K<sub>D</sub> µM–mM): **una sola señal** que se **desplaza** de forma gradual hasta la posición del complejo.
- **Intermedio** (k<sub>ex</sub> ≈ Δω): la señal se **ensancha** y puede **desaparecer**.

[[IMG img/emm10/c10_regimenes.jpg 84% fija]]
<p class="cap">Señal de un núcleo al añadir ligando (de abajo, libre, a arriba, saturada) en los tres regímenes, calculada con las ecuaciones de Bloch-McConnell para dos sitios separados 100 Hz.</p>

## 7.2 Cartografía de desplazamiento químico (CSP)

Se registra el **¹H-¹⁵N HSQC** de la proteína marcada con ¹⁵N al ir añadiendo la pareja **sin marcar**. Los residuos de la interfaz (o los que cambian de conformación) se **mueven**. Se resume con el desplazamiento promedio de cada residuo:

**Δδ<sub>prom</sub> = √[(Δδ<sub>H</sub>² + Δδ<sub>N</sub>²/25)/2]**

(el ¹⁵N se divide por 25 porque su escala en ppm es unas 5 veces más ancha). Se representa Δδ por residuo, se marca un **umbral** y los residuos por encima se colorean sobre la estructura. Ventajas: es **muy sensible** y, en régimen **rápido**, la **titulación** (Δδ frente a [ligando]) **da K<sub>D</sub>**. Inconvenientes: **requiere titulaciones** y RMN de la proteína asignada, y un CSP no distingue **contacto directo** de **cambio de conformación** a distancia.

[[IMG img/emm10/c10_csp.jpg 82% fija]]
<p class="cap">Arriba a la izquierda: CSP por residuo de la plastocianina, simulado a partir de la distancia de cada residuo a la cyt f en 2PCF (rojo, sobre el umbral). Derecha: curvas de titulación para tres K<sub>D</sub>. Abajo, en 3D: la plastocianina coloreada y engrosada según el mismo CSP (rojo, alto; azul, bajo), con la cyt f en gris: el CSP alto cae en la cara que toca a la cyt f.</p>

**El ejemplo de la diapositiva: citocromo c y citocromo c₁** (complejo III de la mitocondria). La dinámica browniana y las valoraciones por RMN muestran que el citocromo c se une con **dos sitios**: uno **proximal** (K<sub>D1</sub> = 0,30 µM) y otro **distal** (K<sub>D2</sub> = 40 µM), en estequiometría Cc:Cc1 = 2:1 (Moreno-Beltrán 2015).

## 7.3 Transferencia de saturación cruzada <span class="nx">· no ha caído</span>

Se usa la proteína **B** marcada con ²H y ¹⁵N (deuterada, para que la saturación no se difunda por ella) y la **A** sin marcar. Se **saturan** con radiofrecuencia los **H alifáticos de A** (0–3 ppm) y se registra el **HSQC de B**: los N–H de B que están **en contacto** con A reciben la saturación y su señal **baja**. Se comparan las intensidades **sin A, con 10:1 y con 2:1** (Nakanishi 2002). Da la **interfaz directa** de B, sin confundirla con cambios de conformación lejanos.

## 7.4 Efectos paramagnéticos <span class="nx">· solo leer</span>

Si una de las proteínas tiene un **centro paramagnético** (un metal con electrones desapareados, como el hemo oxidado del citocromo f), los núcleos de la otra sufren **desplazamientos por pseudocontacto** (PCS), que dependen de la **distancia r** (como 1/r³) y del **ángulo** respecto a los ejes del tensor de susceptibilidad magnética. Son **restricciones de distancia y orientación de largo alcance**: así se determinó el complejo **2PCF** (Ubbink 1998).

# 8.Docking proteína–proteína <span class="bx">· base para el examen</span>

## 8.1 El problema y los métodos

El **docking** busca la **mejor forma de unir dos moléculas** de estructura conocida. Problemas: (1) **rastrear** todas las posiciones relativas (**6 grados de libertad de configuración**: 3 de rotación y 3 de traslación) y los cambios de **conformación** (N grados más); (2) **evaluar** la energía de cada posición; (3) **seleccionar** las más probables. La aproximación habitual es tratar las proteínas como **cuerpos rígidos**, y el proceso tiene **dos pasos**: **rastreo y filtrado** (con criterios groseros de complementariedad geométrica: cubos de superficie, esferas, normales…) y **evaluación** con una función de puntuación (*scoring*).

- **Búsqueda sistemática:** **BiGGER** (digitaliza las superficies en cubos), **Hex** (transformada de Fourier) y **HDOCK**.
- **Dinámica:** **dinámica browniana** (SDA).
- **Dinámica con restricciones:** **HADDOCK**.
- **CAPRI**: la competición en la que se prueban los programas con complejos aún no publicados.

**BiGGER** (Palma 1999): genera geometrías girando una proteína **15° por paso** y trasladándola **1 Å por paso** (**10⁷–10⁸ geometrías**); filtra por **complementariedad de superficie** con una representación **suave** (permite algo de solapamiento para simular la flexibilidad de las cadenas laterales) y por **afinidades empíricas entre cadenas laterales**; y puntúa con una función f(P1, P2, P3, P4) de **complementariedad de superficie, contactos de cadenas laterales, electrostática y solvatación**, ajustada con **redes neuronales**. Con filtros de RMN (**BiGGER-NMR**) y de transferencia de electrones se resolvió el complejo **citocromo c₅₅₃–ferredoxina** (Morelli 2000).

## 8.2 HADDOCK

**HADDOCK** (*High Ambiguity Driven DOCKing*) usa los datos experimentales (CSP, mutagénesis, intercambio H/D) como **restricciones de interacción ambiguas (AIRs)**:

- **Residuos activos**: los que tienen **CSP significativo** y **más del 50 % de superficie accesible**. Deben estar en la interfaz.
- **Residuos pasivos**: sus **vecinos en superficie**. Pueden estar en la interfaz.
- Cada AIR obliga a que **algún** átomo de un residuo activo esté cerca de **algún** activo o pasivo de la otra proteína («ambigua»: no se dice cuál con cuál).

**Pasos:** (1) generar las restricciones (AIRs); (2) minimizar cada proteína por separado; (3) **docking de cuerpo rígido**; (4) evaluar; (5) **dinámica de las regiones flexibles** (semiflexible); (6) **refinamiento en agua**; (7) **análisis**: se seleccionan las **100 de menor energía**, se **agrupan en clusters** por RMSD y se analizan (energía intermolecular, violaciones de las AIRs, superficie enterrada).

[[IMG img/emm10/c10_docking.jpg 80% fija]]
<p class="cap">Arriba a la izquierda: un buen scoring da un «embudo» (las mejores puntuaciones cerca de la estructura real), con algún falso positivo (esquema). Derecha: los dos clusters del docking Cc6–Cf de la diapositiva (Díaz-Moreno 2005). Abajo, en 3D: la plastocianina separada de la cyt f, con los residuos activos (rojo; los diez de mayor CSP simulado) y pasivos (verde) y algunas AIRs (morado).</p>

**Cómo leer la tabla de clusters (Díaz-Moreno 2005, citocromo c₆–citocromo f):** el **cluster 1** tiene **92** de las 100 estructuras, E<sub>inter</sub> = −253 kcal/mol (sobre todo **electrostática**, −201) y **1683 Å²** enterrados; el **cluster 2**, solo **5**. La solución fiable es la **más poblada, de menor energía y sin violaciones** de las AIRs. Un cluster con energía parecida pero **muy poco poblado** no es una alternativa seria.

# 9.Interacción proteína–ligando <span class="ex">· ha caído en examen</span>

## 9.1 Afinidad y cribado

Para la diana D y el ligando L: **K<sub>D</sub> = ([D]<sub>0</sub> − [C])·[L]/[C]**, y si la diana es limitante, **α = [C]/[D]<sub>0</sub> = [L]/(K<sub>D</sub> + [L])** (apartado 3). El **cribado** (*screening*) busca, en colecciones de miles de compuestos, los que se unen (fármacos, ligandos de afinidad, catalizadores). Técnicas de la diapositiva:

| Técnica | Qué da |
|---|---|
| Espectrometría de masas | masa del complejo, estequiometría, interacciones no covalentes, epítopos |
| SPR | cinética de unión, relación molar, concentración de proteína activa |
| Centrifugación analítica | masa en disolución, estequiometría, ensamblaje |
| Microcalorimetría (ITC, DSC) | termodinámica, relación molar, estabilidad |
| Espectroscopía | cambios de conformación, plegamiento |
| *Stopped-flow* | cinética, mecanismo de reacción |

## 9.2 Polarización de fluorescencia <span class="bx">· base para el examen</span>

Se excita con luz **polarizada** una sonda fluorescente pequeña. Si está **libre**, **gira** muy deprisa durante la vida del estado excitado y emite luz **despolarizada** (polarización **baja**). **Unida** a la proteína, gira **despacio** y la emisión conserva la polarización (**alta**). Valorando la sonda con proteína sale una curva de unión (**K<sub>D</sub>**). En **competición**, un compuesto sin marcar que **desplaza** a la sonda hace **bajar** la polarización (IC<sub>50</sub>): sirve para cribar. Es lo mismo que la **anisotropía de fluorescencia** del Tema 3.

[[IMG img/emm10/c10_fp.jpg 78% fija]]
<p class="cap">Unión directa (izquierda) y competición (derecha) seguidas por polarización de fluorescencia (curvas calculadas).</p>

## 9.3 RMN: diana y ligando

**Ventajas de la RMN para el cribado** (diapositiva): detecta **interacciones débiles**; no requiere conocer la **función**; permite calcular **K<sub>D</sub>**; separa los **componentes** de una mezcla; da información **estructural**.

Se puede observar la **diana** (CSP en el HSQC, protección de superficie: necesita proteína marcada y asignada) o el **ligando**. La clave para observar el ligando es que la **diana** grande tiene **relajación rápida, difusión lenta y NOE negativo**, y el **ligando** pequeño, **relajación lenta, difusión rápida y NOE positivo**. Cuando el ligando se une, **adquiere las propiedades de la diana**: eso es lo que se detecta, y **no hace falta marcar la proteína** ni que sea pequeña.

## 9.4 STD (*saturation transfer difference*)

1. Se registra un espectro **off-resonance** (irradiando lejos de cualquier señal): es la **referencia**.
2. Se registra un espectro **on-resonance**: se **satura selectivamente** una zona donde **solo hay señales de la proteína** (por ejemplo, metilos a ~0 ppm o aromáticos a ~7 ppm, con un tren de pulsos gaussianos de unos segundos). La saturación se reparte por toda la proteína por **difusión de espín** (es grande y su NOE es eficiente).
3. Los ligandos **unidos** reciben la saturación por **NOE** desde la proteína. Al **disociarse** (k<sub>off</sub>), se llevan la «marca» a la disolución, donde se **acumula** porque hay mucho ligando libre (exceso de 50–100 veces) y relaja despacio.
4. **Espectro diferencia (STD) = off − on.** Solo aparecen las señales de los compuestos que **se unen**. Los que no se unen se restan a cero. Con un **filtro T₂** (*spin-lock*) se eliminan las señales anchas de la propia proteína.

**Requisitos:** intercambio **rápido** (K<sub>D</sub> de ~10⁻⁸ a 10⁻³ M; si el ligando no se suelta, no transfiere; si se une demasiado poco, tampoco); **proteína grande** (> 15–20 kDa, para que la difusión de espín sea eficiente); **exceso de ligando**. Ventajas: poca proteína (µM), **sin marcar**, y se pueden ensayar **mezclas** de compuestos a la vez (cribado).

**Mapa de epítopo:** la intensidad STD relativa de cada protón del ligando indica **qué parte** está más cerca de la proteína.

[[IMG img/emm10/c10_std.jpg 98% fija]]
<p class="cap">Izquierda: la mezcla de la diapositiva (Lepre 2004) con el dominio quinasa de p38 (42 kDa), redibujada: en la referencia salen el ácido nicotínico (*) y el p-fenoxibenzoico (υ); en el STD solo quedan las del p-fenoxibenzoico, que es el que se une (señales aproximadas). Derecha, en 3D: otro ligando de p38, el SB203580 (1A9U), coloreado por su «epítopo STD» estimado del número de átomos de la proteína a menos de 5 Å de cada grupo (normalizado al mayor): el 4-fluorofenilo, metido en el bolsillo hidrofóbico, recibiría la mayor saturación.</p>

⚠️ El epítopo del dibujo 3D es una **estimación** con átomos pesados, no un STD medido.

## 9.5 SAR por RMN y docking proteína–ligando <span class="nx">· solo leer</span>

**SAR por RMN** (*structure-activity relationships*, Shuker 1996): (1) registrar el HSQC de la diana; (2) añadir ligandos y quedarse con los que **perturban** el espectro; (3) buscar **fragmentos** que se unan a **sitios adyacentes**; (4) **optimizar** cada fragmento; (5) **unirlos** en un solo ligando, cuya afinidad es aproximadamente el **producto** de las de los fragmentos.

**Docking proteína–ligando:** el ligando es pequeño y **flexible**, así que se busca también su conformación. Métodos: construcción progresiva (**FlexX**, DOCK, GROW), búsqueda conformacional, descripción de sitios (**GRID**, LUDI), **algoritmos genéticos (GOLD)**, templado simulado (**AutoDock**), dinámica molecular y bases de datos. Es el primer filtro de un **cribado virtual** (P1, el compuesto A6); sus resultados **hay que comprobarlos** experimentalmente (ITC, SPR, STD).

# 10.Resumen: qué técnica elegir <span class="bx">· base para el examen</span>

| Técnica | Qué da | Necesita | Limitaciones |
|---|---|---|---|
| **ITC** | K<sub>D</sub>, **n**, **ΔH**, ΔG, ΔS en un experimento | mucha muestra (µM–mM), sin marcar, en disolución | K<sub>D</sub> de ~10 nM a ~100 µM (fuera: desplazamiento); controles de dilución |
| **SPR** | **k<sub>on</sub>, k<sub>off</sub>**, K<sub>D</sub>, tiempo real | inmovilizar una molécula | la inmovilización puede alterar la unión; unión inespecífica, transporte de masa |
| **CSP (HSQC)** | **qué residuos** forman la interfaz; K<sub>D</sub> si intercambio rápido | proteína marcada con ¹⁵N y asignada | no distingue contacto de cambio conformacional |
| **STD** | **si** un compuesto se une (cribado) y el **epítopo** del ligando | proteína grande sin marcar, ligando en exceso | solo uniones reversibles con intercambio rápido |
| **Polarización de fluorescencia** | K<sub>D</sub>, cribado por competición | sonda fluorescente | la sonda puede alterar la unión |
| **Docking** | modelo del complejo | estructuras de los dos | es una predicción: hay que comprobarla |

Las preguntas de examen del tipo «¿qué otra técnica usaría para medir la afinidad?» se contestan con **ITC** (termodinámica y estequiometría en disolución), **SPR** (cinética) o **anisotropía/polarización de fluorescencia**, justificando por qué cada una complementa a la que ya se ha usado.

<div class="newpage"></div>

# 11.Ejercicios de examen resueltos

Cada enunciado va **tal cual** (con sus erratas); las erratas se señalan con ⚠️. Primero se explica **cómo se razona** y luego la **respuesta de 10**.

##### EX-1 · CERT y nanodiscos: la ITC (Enero 2026, pregunta 2, apartados 2.3 y 2.4)

<div class="enun" markdown="1">
**2.** El equipo de C. Kojima (Osaka, JP) ha estudiado cómo distinguir interacciones específicas e inespecíficas de la proteína de transporte de ceramida (CERT), utilizando para ello su dominio de homología de Plekstrina (PH) y nanodiscos de dimiristoil-fosfatidil-colina (DMPC) conteniendo o no dimiristoil-fosfatidil-inositol-4-P (DMPI4P). *(Los apartados 2.1 y 2.2, de ¹⁵N-¹H HSQC, están resueltos en el Tema 7, EX-1.)*

**2.3** Para obtener más información, hicieron los experimentos que se muestran, utilizando los nanodiscos con (izquierda) y sin DMPIP4 (derecha). Explique el fundamento de la técnica, indicando la información que se puede obtener en ambos casos. **(0,75 puntos)**

**2.4** Poniendo todos los datos en común, indique si concuerdan con los primeros, y si se puede explicar con mayor profundidad las interacciones con los dos tipos de nanodiscos. **(0,75 puntos)**
</div>

[[IMG img/emm10/ex10_cert_itc.jpg 70% fija]]
<p class="cap src">Figura del examen (Enero 2026, pregunta 2). Arriba, flujo de calor frente al tiempo; abajo, ΔH por mol de inyectante frente a la relación molar. Izquierda, nanodiscos DMPC + DMPIP4; derecha, solo DMPC.</p>

⚠️ El enunciado escribe el lípido de tres formas («DMPI4P», «DMPIP4P», «DMPIP4»): es el mismo, **PI4P** dimiristoilado.

**Cómo se razona:**

1. **Signo:** la flecha EXO apunta hacia abajo y los picos van hacia abajo: **todo es exotérmico**.
2. **Con PI4P (izquierda):** picos grandes (hasta −1,4 µcal/s) que **menguan**; isoterma **sigmoide** de ≈ −20 a ≈ −1 kcal/mol, con la inflexión en una relación molar de **≈ 0,85–0,9**: unión **saturable y específica**, muy **entálpica** y de alta afinidad (pendiente muy vertical).
3. **Solo DMPC (derecha):** picos **pequeños y casi iguales** (≈ −0,25 µcal/s) y puntos **planos** en ≈ −3 kcal/mol: **no hay sigmoide**, no se satura nada en este rango. Es calor de **dilución** y, como mucho, una asociación **débil e inespecífica** a muchos lípidos a la vez.
4. **Con el HSQC (Tema 7):** con PI4P, pocos residuos agrupados (sitio de unión del fosfoinosítido); con DMPC, muchas señales que desaparecen repartidas por la superficie (asociación inespecífica). **Concuerda**.

> **Respuesta de 10 (2.3).** Es una **calorimetría isotérmica de titulación (ITC)**: se inyecta uno de los componentes en la celda que contiene el otro y se mide, a temperatura constante, la **potencia** que hay que aplicar para compensar el calor liberado o absorbido en cada inyección (arriba; la flecha EXO indica que los picos hacia abajo son exotérmicos). Integrando cada pico y dividiendo por los moles inyectados se obtiene la **isoterma de unión** (abajo), cuyo ajuste a un modelo de sitios da la **constante de disociación K<sub>D</sub>** (pendiente), la **estequiometría n** (punto de inflexión) y la **entalpía ΔH** (altura del escalón), y de ellas **ΔG = RT ln K<sub>D</sub>** y **TΔS = ΔH − ΔG**. Con nanodiscos **DMPC + PI4P** la unión es **exotérmica y saturable**: isoterma sigmoide con ΔH ≈ −20 kcal/mol, inflexión en una relación molar ≈ 0,85–0,9 (aproximadamente **un dominio PH por cada PI4P accesible**, ⚠️ suponiendo que la relación molar sea PH:PI4P, que el enunciado no aclara) y una pendiente muy pronunciada, de alta afinidad (K<sub>D</sub> sub-µM, que no se puede calcular sin las concentraciones). Con nanodiscos de **solo DMPC** los picos son pequeños y constantes y la isoterma es **plana** (≈ −3 kcal/mol): **no hay unión saturable** medible; solo se ve el calor de dilución y, a lo sumo, una interacción **débil e inespecífica**, de la que no se pueden obtener K<sub>D</sub> ni n.

> **Respuesta de 10 (2.4).** **Sí concuerdan.** En el HSQC, con PI4P las perturbaciones se concentran en **pocos residuos agrupados** (el bolsillo básico de unión del fosfoinosítido), y la ITC confirma que es una unión **específica**, **saturable**, de estequiometría definida y alta afinidad. Con solo DMPC el HSQC mostraba CSP pequeños pero **muchas señales que desaparecen** repartidas por la superficie, típico de una asociación **inespecífica** a la bicapa (intercambio intermedio con muchas orientaciones y aumento de tamaño al pegarse al nanodisco); la ITC lo confirma: **no hay isoterma** ni estequiometría, porque el dominio se asocia de forma débil y no saturable a cualquier zona de la membrana. La ITC añade la **termodinámica**: la unión específica al PI4P está dominada por la **entalpía** (ΔH ≈ −20 kcal/mol), propia de **puentes de H y pares iónicos** entre las Lys/Arg del bolsillo y el fosfato del inositol, mientras que la asociación inespecífica apenas da calor de unión, lo que sugiere que es **débil** y probablemente impulsada por **entropía** (contactos hidrofóbicos y liberación de agua o contraiones). El modelo que resulta: el dominio PH se **acerca** a la membrana mediante interacciones inespecíficas débiles y se **ancla** de forma específica y orientada al PI4P.

##### EX-2 · Timidilato quinasa de *P. falciparum* (PfTMK): la ITC (VIOQUE_5 p. 3, apartados 1 y 2)

<div class="enun" markdown="1">
**2.** Un equipo de investigación estadounidense está estudiando la enzima Timidilato Kinasa de *P. falciparum* (PfTMK), esencial para la síntesis de deoxitimidina 5'-di-fosfato (TDP) a partir de deoxitimidina 5'-mono-fosfato (dTMP).

Según ensayos de cromatografía de exclusión molecular, la enzima tiene una masa molecular de 24,7 kDa, si bien en SDS-PAGE la enzima pura aparece en una banda de movilidad equivalente a unos 12,4 kDa. Análisis previos de otro grupo indican que la enzima presenta valores de K<sub>M</sub> de 22 ± 3.6 µM y 30 ± 7.2 µM para el sustrato y para dGMT, respectivamente. Las constantes catalíticas (k<sub>cat</sub>) para los dos sustratos son 3.2 ± 0.26 s⁻¹ y 2.7 ± 0.44 s⁻¹, respectivamente. Para indagar en el mecanismo de reacción hacen los experimentos que se muestran en la figura de la derecha.

**1)** Indique de qué técnica se trata y explique brevemente su fundamento.

**2)** Interprete todos los experimentos indicando si estos serían consistentes con los datos previos expuestos.
</div>

[[IMG img/emm02/ex_pftmk_itc.jpg 80% fija]]
<p class="cap">Figura del examen redibujada (valores aproximados). Arriba, potencia frente al tiempo en cada inyección; abajo, calor integrado por inyección frente a la relación molar ligando:PfTMK.</p>

⚠️ El enunciado pone «dGMT»: es **dGMP**. El resto de la pregunta (HMQC y dinámica) está en los Temas 7 y 8.

**Cómo se razona:**

1. **Signo:** picos hacia abajo, isotermas negativas: las dos uniones son **exotérmicas**. Escalón del dGMP (≈ −14 kcal/mol) mayor que el del dTMP (≈ −9).
2. **Estequiometría:** inflexión del dTMP en **≈ 1** (uno por monómero, dos por dímero) y del dGMP en **≈ 0,5** (uno por dímero: unión a **medio sitio**).
3. **Con la SEC y la SDS-PAGE:** 24,7/12,4 ≈ 2 → **homodímero** con dos centros activos. Cuadra.
4. **Con la cinética:** K<sub>M</sub> y k<sub>cat</sub> parecidas; los dos se unen con afinidades del mismo orden. Pero **K<sub>M</sub> no es K<sub>D</sub>**, y la cinética no decía cuántos sitios se ocupan.
5. **Cuidado:** que el dGMP desprenda más calor **no** significa que se una más fuerte.

> **Respuesta de 10 (1).** Es una **calorimetría isotérmica de titulación (ITC)**. Se valoran alícuotas del ligando (dTMP o dGMP) sobre la PfTMK en la celda y se mide, a temperatura constante, la potencia necesaria para compensar el calor que se libera o se absorbe en cada inyección (termograma: picos de potencia frente al tiempo). Como se mide a presión constante, ese calor es la **entalpía de unión**. Integrando cada pico y normalizando por los moles inyectados se obtiene la **isoterma de unión** (kcal/mol de inyectante frente a la relación molar ligando:proteína), cuyo ajuste a un modelo de sitios da en un solo experimento la **constante de disociación K<sub>D</sub>**, la **estequiometría n** y la **entalpía de unión ΔH**, y de ellas **ΔG** y **ΔS**.

> **Respuesta de 10 (2).** Los dos ligandos se unen a la PfTMK de forma **exotérmica** (picos hacia abajo e isotermas negativas), con ΔH ≈ −9 kcal/mol para dTMP y ≈ −14 kcal/mol para dGMP. La diferencia principal está en la **estequiometría**: el punto de inflexión del dTMP está en una relación molar ≈ 1 (**un dTMP por monómero, dos por dímero**), mientras que el del dGMP está en ≈ 0,5 (**un dGMP por dímero**): el dGMP ocupa **solo uno de los dos centros activos** (unión a «medio sitio»), lo que implica que su unión en una subunidad impide o modifica la unión en la otra (comunicación entre subunidades). Es **consistente** con la SEC y la SDS-PAGE, que muestran un **homodímero** (24,7/12,4 ≈ 2) con dos centros activos. También es compatible con los datos cinéticos previos: los dos nucleótidos son sustratos con K<sub>M</sub> y k<sub>cat</sub> parecidos (dTMP algo más eficiente, k<sub>cat</sub>/K<sub>M</sub> 0,15 frente a 0,09 µM⁻¹s⁻¹), y en la ITC ambos se unen con pendientes parecidas, es decir, afinidades del mismo orden. Sin embargo, la K<sub>M</sub> no es una constante de disociación, y los datos previos no informaban del número de sitios ocupados, que es lo que revela la ITC. El ΔH más negativo del dGMP no indica mayor afinidad (la da ΔG): con una K<sub>D</sub> parecida implica una contribución entrópica más desfavorable (**compensación entalpía-entropía**).

⚠️ Los valores son lecturas aproximadas de la figura. El resultado de un dGMP por dímero coincide con el paper original (Chen *et al.*, *Biochemistry* 2020). ⚠️ **Errores típicos de compañeros** en esta pregunta: «mayor K<sub>M</sub> = mayor afinidad» (es al revés, y además K<sub>M</sub> no es afinidad) y «el dGMP tiene más ΔH, luego es menos afín» (ΔH no mide la afinidad).

##### EX-3 · SLR1 y OsGID1/GA: ITC con calor de dilución (VIOQUE_3, ejercicio 13, apartados iii y iv)

<div class="enun" markdown="1">
*(El enunciado general y los apartados i y ii, de SEC, están en el Tema 2.)*

**iii.** Tras analizar los resultados, dicho equipo decide profundizar en la interacción OsGD1:SLR1(M28-A112). Para ello realizan el experimento que se muestra debajo. Explique lo más brevemente posible el fundamento de la técnica utilizada y lo que pueda deducir de los resultados de la gráfica. **(1 punto)**

**iv.** ¿Hay algún dato que se pueda obtener con la técnica pero que le es imposible deducir en esta representación? Razone la respuesta indicando qué datos necesita conocer. **(0.5 puntos)**
</div>

[[IMG img/emm02/ex_slr1_itc.jpg 56% fija]]
<p class="cap">Termogramas de ITC redibujados del examen (forma aproximada). Arriba: SLR1 inyectada sobre tampón; abajo: sobre OsGID1 con GA.</p>

⚠️ «OsGD1» es como lo escribe el enunciado; la proteína se llama **OsGID1**.

**Cómo se razona:**

1. **Control (arriba):** SLR1 sobre tampón → picos **hacia arriba** (EXO abajo) y **todos iguales**: calor de **dilución endotérmico**.
2. **Muestra (abajo):** al principio **casi no hay picos**; luego **crecen** hasta igualarse con los del control.
3. **Por qué:** la **unión es exotérmica** y su calor **compensa** el de dilución; al saturarse GID1 se une cada vez menos y solo queda la dilución.

> **Respuesta de 10 (iii).** Es una **calorimetría isotérmica de titulación (ITC)**: se inyecta SLR1(M28-A112) sobre la celda y se mide, a temperatura constante, la potencia necesaria para compensar el **calor liberado o absorbido en cada inyección**. La traza superior (SLR1 sobre tampón) es el **control del calor de dilución**: picos **endotérmicos** (hacia arriba, con la flecha EXO hacia abajo) y constantes. Sobre OsGID1/GA, las primeras inyecciones dan picos **casi nulos**, que van **creciendo** hasta igualarse con los del control. Se explica porque la **unión** de SLR1 a OsGID1:GA es **exotérmica** (ΔH < 0) y su calor compensa el de dilución; a medida que OsGID1 se **satura**, se une menos ligando por inyección y solo queda el calor de dilución. Se deduce que SLR1(M28-A112) **se une directamente a OsGID1:GA** de forma **exotérmica y saturable**, lo que confirma la SEC.

> **Respuesta de 10 (iv).** Sí. La ITC permite obtener la **constante de afinidad (K<sub>a</sub> o K<sub>D</sub>)**, la **estequiometría (n)**, la **entalpía (ΔH)** y, a partir de ellas, **ΔG = −RT ln K<sub>a</sub>** y **ΔS = (ΔH − ΔG)/T**. Pero el termograma en bruto no basta: hay que **integrar cada pico** (calor por inyección), **restar el calor de dilución** del control y representar el calor por mol de inyectante frente a la **relación molar** (isoterma), y ajustarla a un modelo de unión. Para eso hace falta conocer las **concentraciones exactas** de las dos proteínas (en la celda y en la jeringa), el **volumen de la celda** y de cada inyección y la **temperatura**.

⚠️ **Error de la respuesta de compañeros:** dicen que la ITC «pasa de exotérmica a endotérmica al saturarse». La **unión** es exotérmica siempre; lo que cambia es **cuánta unión hay** en cada inyección. Al saturarse **ya no hay unión** y solo queda el **calor de dilución**, que aquí es endotérmico.

##### EX-4 · CDK2 y los inhibidores NU6300 y NU6310: SPR, STD y otra técnica (Enero 2025, pregunta 2)

<div class="enun" markdown="1">
**2** En un trabajo de varios equipos (DOI: j.chembiol.2015.07.018) se ha estudiado de la inhibición por una serie de compuestos de la quinasa dependiente de ciclinas 2 (**CDK2**). El primer compuesto testado, conteniendo un grupo sulfona presentaba *in vitro* una K<sub>i</sub> de 2 µM, pero resultó ser ineficaz *in vivo*.

Buscando compuestos similares encontraron un derivado vinil-sulfona (NU6300) que, según datos de espectrometría de masas, se unía covalentemente a la proteína. Para comprobar este hallazgo hicieron los experimentos de la primera figura, con NU6300 y con NU6310, también inhibidor de CDK2. En el panel B se hizo lo mismo con distintas concentraciones de los dos compuestos. Los datos en negro son ajustes teóricos a las curvas.

**2.1** Explique brevemente en qué consiste la técnica que están utilizando, para qué, qué se puede observar y qué parámetros se pueden deducir de las curvas. **(0,75 puntos)**

**2.2** Comente los resultados de la gráfica, explicando de forma razonada si son o no consistentes con lo deducido de los datos de espectrometría de masas. **(0,75 puntos)**

*(2.3, el mapa de densidad electrónica, está en el Tema 6.)*

**2.4** Discuta brevemente si se podrían diferenciar —y cómo, en caso afirmativo— los dos inhibidores en un experimento de STD. **(0,5 puntos)**

**2.5** ¿Hay otra técnica por la que se pueda estudiar la interacción? Coméntela en dos o tres líneas. **(0,5 puntos)**
</div>

[[IMG img/emm02/ex_cdk2_spr.jpg 76% fija]]
<p class="cap">SPR redibujado del examen (valores aproximados). A: respuesta normalizada con distintos tiempos de contacto. B: distintas concentraciones de inhibidor; en negro, los ajustes.</p>

**Cómo se razona (2.2):**

1. **Si la unión fuera covalente y rápida**, la señal **no volvería a cero** en la disociación, y la fracción que queda **crecería con el tiempo de contacto**.
2. **Lo que se ve:** con los **dos** compuestos la señal **vuelve a la línea base**, la disociación es **igual** sea cual sea el tiempo de contacto, y las curvas se ajustan a un modelo **reversible 1:1**.
3. **Cómo se reconcilia con la MS:** unión en **dos pasos**, un complejo **reversible rápido** (lo que ve el SPR en segundos a minutos) y una **reacción covalente lenta**, que solo se ve tras incubaciones largas (MS).

> **Respuesta de 10 (2.1).** Es **resonancia de plasmón superficial (SPR)**. La CDK2 se inmoviliza en un chip con una película de oro y se hace fluir el inhibidor por un canal. La unión cambia el **índice de refracción** junto a la superficie, lo que desplaza el ángulo de resonancia del plasmón; la respuesta (RU) es proporcional a la masa unida y se mide **en tiempo real y sin marcaje**. Se observan la **fase de asociación** (durante la inyección), la **meseta** (equilibrio) y la **fase de disociación** (al pasar tampón). En el panel A se varía el **tiempo de contacto** (respuesta normalizada) para ver si la disociación depende de él, como ocurriría si se formara un enlace covalente. En el panel B se inyectan **concentraciones crecientes** y, ajustando las curvas a un modelo de unión (en negro), se obtienen **k<sub>on</sub>**, **k<sub>off</sub>** y **K<sub>D</sub> = k<sub>off</sub>/k<sub>on</sub>** (también de la meseta frente a la concentración), y el tiempo de residencia (1/k<sub>off</sub>).

> **Respuesta de 10 (2.2).** La espectrometría de masas indica unión **covalente** porque la masa de la CDK2 aumenta en la masa del NU6300 (**aducto**): el enlace covalente resiste la ionización, mientras que un ligando no covalente se disociaría. En el SPR, en cambio, **ambos compuestos** muestran una asociación y una disociación rápidas y la señal **vuelve a la línea base** tras la inyección; además, la disociación de NU6300 **no depende del tiempo de contacto** (panel A) y las curvas se ajustan a un modelo reversible (panel B). Si la unión covalente fuera rápida, esperaríamos una fracción de señal **que no se disocia** y que **aumentara con el tiempo de contacto**. Los datos solo son compatibles si la unión ocurre en **dos etapas**: un reconocimiento **reversible** rápido (lo que mide el SPR en la escala de segundos a minutos) seguido de una **reacción covalente lenta**, que solo se detecta tras incubaciones largas como las de la MS. Para comprobarlo se podría medir la MS a distintos tiempos de incubación, o hacer en SPR inyecciones mucho más largas.

> **Respuesta de 10 (2.4).** Sí. El STD detecta ligandos que se unen **de forma reversible** e **intercambian rápidamente** entre la forma libre y la unida: la saturación de la proteína se transfiere al ligando unido y, al disociarse, se acumula en el ligando libre, cuyas señales aparecen en el espectro diferencia. **NU6310**, inhibidor **no covalente**, daría señales STD (y su intensidad relativa indicaría qué protones están más en contacto con la proteína: el epítopo). **NU6300**, al principio, también (su primer paso es reversible), pero una vez formado el **enlace covalente** ya **no se disocia** y no puede transferir la saturación a la disolución, así que su señal STD **disminuiría con el tiempo** a medida que avanza la reacción covalente. Siguiendo el STD a lo largo del tiempo se distinguirían los dos inhibidores.

> **Respuesta de 10 (2.5).** Para NU6310 (reversible), la **ITC** daría directamente K<sub>D</sub>, n y ΔH, y con ellas ΔG y ΔS, en disolución y sin inmovilizar la proteína. Para NU6300 la ITC de equilibrio no tiene sentido, porque la unión covalente es **irreversible**: lo adecuado es seguir **la formación del aducto en el tiempo por espectrometría de masas** (fracción de CDK2 modificada frente al tiempo y la concentración), o un **ensayo de actividad con dilución rápida**: si la actividad no se recupera al diluir, la inhibición es irreversible. También se podría usar el **¹H-¹⁵N HSQC** para ver qué residuos del bolsillo cambian con cada inhibidor.

⚠️ No he podido comprobar en el paper cuánto tiempo incubaron para la MS; la explicación de los dos pasos es la que encaja con la figura. ⚠️ **Errores de la respuesta de compañeros:** dicen que «la meseta que encontramos afirma que se queda mucho tiempo ligado a ella» (la meseta es el **equilibrio durante la inyección**; en cuanto se pasa tampón, la señal cae a cero) y en el 2.4 escriben «NU6200» (es **NU6300**).

##### EX-5 · PTR1 de *Leishmania*: cribado por RMN (VIOQUE_3, ejercicio 12, apartado c)

<div class="enun" markdown="1">
**1.** La leishmaniasis es una enfermedad tropical de importancia para la salud pública en ciertos países. Algunos productos naturales parecen ser efectivos para atajar la infección, pero sus dianas proteicas se desconocen. Mensah y colaboradores han abordado la búsqueda de inhibidores naturales para la **pteridina reductasa 1** (PTR1), enzima crucial para la biosíntesis del ADN como objetivo validado del parásito *Leishmania*. Para ello han recurrido a cálculos de acoplamiento (docking) seguidos de dinámica molecular obteniendo los resultados que se muestran en la figura *(apartados a y b, en el Tema 8, EX-4)*.

**c)** Para hacer un escrutinio experimental de alto rendimiento mediante resonancia magnética nuclear para seleccionar de los distintos compuestos aquellos que unen PTR1, ¿qué tipo de experimento haría? Explique su fundamento y justifique la respuesta. **(1,5 puntos)**
</div>

**Cómo se razona:** hay **diez compuestos** y se quiere saber **cuáles se unen**, rápido y con poca proteína. Observar la **proteína** (HSQC) obligaría a marcarla con ¹⁵N, asignarla y hacer un experimento por compuesto, y la PTR1 es un **tetrámero grande** (≈ 120 kDa; ⚠️ dato del paper, no del enunciado), con un HSQC difícil. Observar el **ligando** con **STD** es lo adecuado: proteína **sin marcar**, poca cantidad, y se pueden ensayar **mezclas** de compuestos, que se distinguen por sus señales. Y que la proteína sea grande **favorece** el STD.

> **Respuesta de 10 (c).** Haría **STD (*saturation transfer difference*)**, un experimento de RMN que observa el **ligando**. Se prepara la PTR1 (**sin marcar**, a concentración µM) con un **exceso** de 50–100 veces de cada compuesto o de **mezclas** de varios compuestos cuyas señales no se solapen. Se registran dos espectros ¹H: uno **on-resonance**, saturando selectivamente una región donde solo hay señales de la proteína (por ejemplo, metilos a ~0 ppm), y otro **off-resonance** (irradiando lejos de cualquier señal) como referencia. La saturación se extiende por toda la proteína por **difusión de espín** y pasa por **NOE** a los ligandos **unidos**; al disociarse, estos se llevan la saturación a la disolución, donde se **acumula** porque hay mucho ligando libre. En el **espectro diferencia** (off − on) solo aparecen las señales de los compuestos que **se unen**; los que no se unen se restan a cero. Se justifica porque: (1) no hace falta **marcar** isotópicamente la PTR1 ni asignar su espectro; (2) se necesita **poca proteína**; (3) se pueden cribar **mezclas** en un solo experimento (alto rendimiento); (4) funciona mejor con proteínas **grandes** como la PTR1 (difusión de espín eficiente); y (5) detecta uniones **débiles** (µM–mM), típicas de productos naturales sin optimizar. Además, la intensidad relativa de cada protón da el **epítopo** (qué parte del compuesto toca la proteína), que se puede comparar con la pose del docking. Como control, el STD de cada compuesto **sin proteína** debe ser nulo, y para confirmar que se unen al **sitio activo** se haría un experimento de **competición** con un ligando conocido (si lo desplaza, su STD baja).

⚠️ Los compañeros proponen «HSQC de la proteína con cada compuesto». Funciona, pero no es de **alto rendimiento** (un experimento por compuesto, con proteína marcada y asignada); el STD es la respuesta que encaja con el enunciado.

##### EX-6 · Preguntas cortas: «¿con qué otra técnica lo comprobaría?» (cucurbiturilos, VIOQUE_3 ej. 9; protimosina α, VIOQUE_4; ARID, Diciembre 2019)

Son tres preguntas **recordadas o parciales** que piden lo mismo: proponer una técnica del Tema 10 para medir la interacción.

<div class="enun" markdown="1">
**a)** *(Cucurbiturilos, recordada.)* «5 técnicas: dicroísmo circular, microcalorimetría diferencial de barrido, dispersión de luz ultravioleta, **resonancia de plasmón en superficie** y **calorimetría de titulación isotérmica**. Unas moléculas sintéticas macrocíclicas que se unen a lisinas dimetiladas.» ¿Qué aporta cada una de las dos últimas?

**b)** *(Protimosina α e histona H1, apartado final; el resto, en el Tema 3, EX-3.)* ¿Qué haría para comprobar los resultados por otros métodos?

**c)** *(ARID y DNA, Diciembre 2019; el resto, en los Temas 7 y 8.)* Deciden entonces hacer valoraciones de la proteína con DNA para determinar la afinidad del complejo ARID:DNA midiendo cambios en desplazamientos químicos. Los resultados no coinciden con los previos de otros autores, obtenidos mediante EMSA. Sugiera un experimento alternativo e indique el tipo de información que podría obtener del mismo.
</div>

⚠️ Los enunciados de a) y b) son **recordados**: no tenemos la figura de esa parte.

> **Respuesta de 10 (a).** La **SPR** mide la unión en tiempo real: se inmoviliza la proteína dimetilada en el chip y se pasa el macrociclo (o al revés); da **k<sub>on</sub>**, **k<sub>off</sub>** y **K<sub>D</sub> = k<sub>off</sub>/k<sub>on</sub>**, es decir, cuánto dura cada contacto macrociclo–lisina. La **ITC** valora el macrociclo sobre la proteína en disolución y da **K<sub>D</sub>**, la **estequiometría n** (que debería coincidir con el número de **lisinas dimetiladas accesibles**, si cada una aloja un macrociclo) y **ΔH**, y de ahí ΔG y TΔS: la inclusión de un grupo catiónico y apolar en la cavidad del cucurbiturilo suele estar **dirigida por entalpía**, por la liberación de agua «de alta energía» de la cavidad y las interacciones ion-dipolo con los carbonilos del borde (⚠️ esto último no se dio en clase). Como el macrociclo es pequeño, en SPR conviene inmovilizar la **proteína** (la señal es proporcional a la masa que se une, y será pequeña).

> **Respuesta de 10 (b).** La protimosina α (muy **ácida**) y la histona H1 (muy **básica**) son dos **IDPs** que se unen con una afinidad altísima (K<sub>D</sub> del orden de **pM** a fuerza iónica fisiológica; ⚠️ dato del paper original, Borgia 2018) y que **siguen desordenadas** en el complejo. Para comprobarlo: (1) **ITC**, que da n y ΔH directamente y, a varias **fuerzas iónicas**, la dependencia de K<sub>D</sub> con la sal (a I baja la unión será tan fuerte que la K<sub>D</sub> no se podrá leer, c ≫ 1000: habría que subir la sal o usar desplazamiento); (2) **¹H-¹⁵N HSQC** de la protimosina marcada al añadir H1: si el complejo sigue desordenado, las señales seguirán **amontonadas en 7,8–8,5 ppm** (no aparece dispersión de un plegado), con CSP pequeños repartidos por los tramos cargados; (3) **SPR** o **anisotropía de fluorescencia** para la K<sub>D</sub> y su dependencia con la sal. La dependencia de K<sub>D</sub> con la fuerza iónica confirmaría que la unión es **electrostática** (apartado 6.1).

> **Respuesta de 10 (c).** La **ITC**: se valora el DNA sobre la proteína midiendo el **calor** de cada inyección y, en un solo experimento, en **disolución** y en el **equilibrio**, da la **K<sub>D</sub>**, la **estequiometría (n)** y la **entalpía (ΔH)**, y de ahí ΔG y ΔS. Otras opciones son la **anisotropía de fluorescencia** con un DNA marcado o la **SPR** (DNA biotinilado sobre estreptavidina; da además k<sub>on</sub> y k<sub>off</sub>). El EMSA no es un método de equilibrio (el complejo se puede disociar durante la electroforesis) y la valoración por RMN solo da una K<sub>D</sub> fiable en **régimen rápido** (uniones débiles), así que no es raro que no coincidan.

# 12.Ejercicios propuestos: papers reales, formato de examen

Cada ejercicio copia la **forma** de las preguntas del profesor, con un paper distinto y sus figuras originales (licencia CC BY). Algunos apartados piden **encontrar errores**.

##### P1 · El efector fúngico PevD1 y la proteína NRP: SPR e ITC (copia la forma de Enero 2025-2 y de Enero 2026-2.3)

<div class="enun" markdown="1">
El hongo *Verticillium dahliae* secreta la proteína efectora **PevD1**, que se une al dominio DCD de la proteína **NRP** de la planta y compite con el criptocromo **CRY2**. Para medir las interacciones, se inmovilizó NRP en un chip CM5 por acoplamiento de aminas y se inyectaron PevD1 o CRY2 a distintas concentraciones (panel B); además se hicieron ITC inyectando NRP (jeringa) sobre PevD1 o CRY2 (celda) (panel C). En el panel D se repitió el SPR con mutantes de PevD1 en la interfaz.
</div>

[[IMG img/emm10/p10_pev_f2.jpg 86% fija]]
<p class="cap src">Yang <i>et al.</i> (2026) <i>J Biol Chem</i> 302:113431, figura 2 (CC BY). A: estructuras predichas; B: SPR de PevD1–NRP y NRP–CRY2; C: ITC; D: SPR de los mutantes E108A, L111G y triple.</p>

<div class="enun" markdown="1">
**1.1** Explique el fundamento de las dos técnicas e indique qué parámetros se obtienen de cada una. **(0,75 puntos)**

**1.2** Compare la unión de PevD1 y de CRY2 a NRP con los datos de SPR. ¿Qué constante explica la diferencia de afinidad? Calcule la vida media de cada complejo. **(0,75 puntos)**

**1.3** Interprete las ITC. ¿Son coherentes con el SPR? Los autores escriben: «la ΔH positiva indica que la unión está dirigida por la entropía, sobre todo por interacciones hidrofóbicas y desolvatación». Discútalo. **(0,75 puntos)**

**1.4** Encuentre el error: en el panel D, el triple mutante aparece con «K<sub>D</sub> = 22,6 µM». Compruébelo con sus k<sub>on</sub> y k<sub>off</sub>. ¿Qué residuo es más importante para la unión? **(0,5 puntos)**

Por cribado virtual (docking contra la interfaz de PevD1) se encontró el compuesto **A6**, que se ensayó por SPR (PevD1 inmovilizada) e ITC (figura 3).
</div>

[[IMG img/emm10/p10_pev_f3.jpg 86% fija]]
<p class="cap src">Yang <i>et al.</i> (2026) <i>J Biol Chem</i> 302:113431, figura 3 (CC BY). A: cribado virtual; B: SPR de A6 sobre PevD1; C: ITC de A6 con PevD1; D: SPR de PevD1 (preincubada con 100 µM de A6) sobre NRP.</p>

<div class="enun" markdown="1">
**1.5** Interprete los paneles B y C. ¿Por qué en B solo se da una K<sub>D</sub> y no k<sub>on</sub> ni k<sub>off</sub>? ¿Qué fiabilidad tienen N = 1,05 ± 0,513 y K<sub>D</sub> = 65,8 µM de la ITC? **(0,75 puntos)**
</div>

##### P2 · Pirofosfatasa con dominios CBS: estequiometría por ITC (copia la forma de la PfTMK)

<div class="enun" markdown="1">
La **pirofosfatasa con dominios CBS** de *Desulfitobacterium hafniense* (dhPPase) es un **tetrámero** regulado por nucleótidos de adenina: el **AMP** la inhibe y el **Ap₄A** (dos adenosinas unidas por cuatro fosfatos) la activa. Las estructuras de una enzima homóloga muestran **un AMP por subunidad** y **un Ap₄A por cada dos subunidades**. Se titularon con AMP o Ap₄A (jeringa) los mutantes **K95A** y **E126A** (8 µM de subunidad en la celda). La tabla recoge los parámetros de los ajustes (n por subunidad; K<sub>N</sub>, constante de disociación).

| Variante | Ligando | ΔH (kcal/mol) | n | K<sub>N</sub> (µM) |
|---|---|---|---|---|
| silvestre | AMP | −5,6 | 0,79 | 0,8 |
| K95A | AMP | −2,6 | 2,41 | 4,6 |
| E126A | AMP | −3,8 | 1,05 | 1,9 |
| silvestre | Ap₄A | −10,3 | 0,41 | no determinada |
| K95A | Ap₄A | −13,7 | 0,45 | no determinada |
</div>

[[IMG img/emm10/p10_ppase_f6.jpg 72% fija]]
<p class="cap src">Anashkin <i>et al.</i> (2024) <i>Int J Mol Sci</i> 25:5768, figura 6 (CC BY); tabla: extracto de su tabla 4. Arriba, termogramas del K95A con AMP y con Ap₄A; abajo, isotermas de K95A (negro) y E126A (blanco).</p>

<div class="enun" markdown="1">
**2.1** Explique qué se representa en cada panel y cómo se obtienen n, ΔH y K de la figura. **(0,75 puntos)**

**2.2** Interprete la estequiometría de AMP y de Ap₄A en el silvestre y en el K95A. ¿Qué indica que K95A tenga n ≈ 2,4 para AMP? **(0,75 puntos)**

**2.3** ¿Por qué no se pudo determinar la constante de disociación del Ap₄A, si la curva es la más «bonita» de la figura? ¿Cómo la mediría? **(0,75 puntos)**

**2.4** Encuentre el error: un estudiante concluye que «el Ap₄A se une con más afinidad que el AMP porque su ΔH es mucho más negativa». **(0,25 puntos)**
</div>

##### P3 · Inhibidores de la hemaglutinina del virus de la gripe: SPR y tiempo de residencia (copia la forma de Enero 2025-2.1)

<div class="enun" markdown="1">
Los compuestos **ING-1636** y **SA-67** se unen a la **hemaglutinina (HA)** del virus de la gripe e impiden el cambio de conformación que fusiona la membrana viral con la del endosoma, que ocurre a **pH ácido** (~5). Se inmovilizó HA de los subtipos H3 o H7 y se inyectaron los compuestos. La figura 3 muestra la respuesta en el equilibrio frente a la concentración (pH 7,2) y la figura 4, la K<sub>D</sub> y el tiempo de residencia a pH 7,2, 6,4 y 6,2. A pH 7,2, con H7: ING-1636, k<sub>on</sub> = 6,62·10³ M⁻¹s⁻¹ y k<sub>off</sub> = 5,21·10⁻² s⁻¹; SA-67, k<sub>on</sub> = 2,83·10⁴ M⁻¹s⁻¹ y k<sub>off</sub> = 2,14·10⁻² s⁻¹.
</div>

[[IMG img/emm10/p10_ha_f3.jpg 62% fija]]
<p class="cap src">Anirudhan <i>et al.</i> (2026) <i>J Biol Chem</i> 302:111150, figura 3 (CC BY): respuesta en el equilibrio (RU) frente a la concentración de compuesto, con (A) H3 HA y (B) H7 HA.</p>

[[IMG img/emm10/p10_ha_f4.jpg 62% fija]]
<p class="cap src">Anirudhan <i>et al.</i> (2026) <i>J Biol Chem</i> 302:111150, figura 4 (CC BY): K<sub>D</sub> (A, B) y tiempo de residencia (C, D) frente al pH.</p>

<div class="enun" markdown="1">
**3.1** ¿Qué se representa en la figura 3 y cómo se obtiene de ella la K<sub>D</sub>? Estime la K<sub>D</sub> de SA-67 con H7. **(0,5 puntos)**

**3.2** Calcule con las constantes cinéticas la K<sub>D</sub> y el tiempo de residencia de los dos compuestos con H7 a pH 7,2. ¿Cuál dura más unido? **(0,75 puntos)**

**3.3** Interprete la figura 4. ¿Qué ventaja tendría para el fármaco lo que se observa? **(0,75 puntos)**

**3.4** Encuentre el error: un estudiante dice que «si la K<sub>D</sub> de SA-67 con H7 a pH 6,2 es 3 nM, su tiempo de residencia tiene que ser mucho mayor que a pH 7,2, porque K<sub>D</sub> y tiempo de residencia miden lo mismo». **(0,25 puntos)**
</div>

##### P4 · TDP-43 y la epigalocatequina galato (EGCG): STD, trNOE, CSP y HADDOCK (copia la forma de PTR1 c y de Enero 2026-2)

<div class="enun" markdown="1">
La **TDP-43** forma agregados en la ELA. Su región de dos motivos de reconocimiento de RNA (**RRM1-RRM2**, residuos 102–269, ~20 kDa) agrega in vitro, y la **EGCG** (polifenol del té verde) lo impide. Para ver si se unen directamente, se registraron un STD (TDP-43 sin marcar con 100 veces de EGCG; saturación a 0,55 ppm) y un NOESY de la EGCG libre y con la proteína (figura 2). Después se valoró TDP-43 marcada con ¹⁵N con EGCG y se calcularon los CSP; los residuos con CSP > 0,045 ppm se usaron como restricciones en HADDOCK (figura 5).
</div>

[[IMG img/emm10/p10_tdp_f2.jpg 58% fija]]
<p class="cap src">Morando <i>et al.</i> (2025) <i>Sci Rep</i> 15:17879, figura 2 (CC BY). a: espectro ¹H de la EGCG (arriba) y STD con TDP-43 (abajo); b: NOESY de la EGCG libre (picos de cruce en rojo); c: trNOE con la proteína (en negro).</p>

[[IMG img/emm10/p10_tdp_f5.jpg 92% fija]]
<p class="cap src">Morando <i>et al.</i> (2025) <i>Sci Rep</i> 15:17879, figura 5 (CC BY). a, b: HSQC durante la valoración con EGCG; c: CSP por residuo (línea: 0,045 ppm); d: residuos con CSP alto (rojo) y señales que desaparecen (amarillo) sobre el modelo.</p>

<div class="enun" markdown="1">
**4.1** Explique el fundamento del STD y qué se deduce del panel a de la figura 2. ¿Qué protones de la EGCG están más cerca de la proteína? **(0,75 puntos)**

**4.2** En el NOESY (b, c), los picos de cruce cambian de signo al añadir la proteína. Explique por qué y qué confirma. **(0,5 puntos)**

**4.3** Interprete la figura 5. ¿En qué régimen de intercambio está la valoración? ¿Qué significan los residuos en amarillo? **(0,75 puntos)**

**4.4** Explique cómo se usan los CSP en HADDOCK. HADDOCK dio dos clusters casi igual de poblados, con puntuaciones de −54,6 y −54,9, y la EGCG en posiciones algo distintas. ¿Qué concluiría? **(0,5 puntos)**

**4.5** Encuentre el error: un estudiante propone «calcular la K<sub>D</sub> con la intensidad del STD, porque cuanto más intenso, más afín». **(0,25 puntos)**
</div>

# 13.Soluciones de los ejercicios propuestos

###### P1 · PevD1 y NRP

**1.1.** **SPR**: NRP inmovilizada sobre el oro del chip; al pasar PevD1 o CRY2, la unión cambia el índice de refracción y desplaza el ángulo de resonancia; la respuesta (RU) frente al tiempo muestra asociación, equilibrio y disociación, y su ajuste da **k<sub>on</sub>**, **k<sub>off</sub>** y **K<sub>D</sub> = k<sub>off</sub>/k<sub>on</sub>**. **ITC**: se inyecta NRP sobre PevD1 o CRY2 y se mide el calor de cada inyección; la isoterma da **K<sub>D</sub>**, **n** y **ΔH**, y de ahí ΔG y −TΔS. Aquí los picos van **hacia arriba**: unión **endotérmica**.

**1.2.** PevD1–NRP: k<sub>on</sub> = 6,28·10² M⁻¹s⁻¹, k<sub>off</sub> = 1,20·10⁻⁴ s⁻¹, K<sub>D</sub> = 0,19 µM. NRP–CRY2: k<sub>on</sub> = 3,43·10³ M⁻¹s⁻¹, k<sub>off</sub> = 1,49·10⁻² s⁻¹, K<sub>D</sub> = 4,34 µM. Las dos K<sub>D</sub> cuadran con k<sub>off</sub>/k<sub>on</sub>. CRY2 se **asocia más rápido** (5 veces más k<sub>on</sub>), pero se **suelta unas 125 veces más deprisa**: la mayor afinidad de PevD1 se debe a su **k<sub>off</sub> muy baja**. Vidas medias (ln 2/k<sub>off</sub>): PevD1–NRP ≈ **5800 s (~1,6 h)**; NRP–CRY2 ≈ **47 s**. Se ve en el sensorgrama: la disociación de PevD1 es casi plana; la de CRY2 cae rápido. Así PevD1 puede **desplazar** a CRY2 y quedarse.

**1.3.** Las dos ITC son **endotérmicas** (picos positivos) con isotermas sin meseta clara (valor c bajo). K<sub>D</sub>(ITC) = 5,7 µM para PevD1 y 73 µM para CRY2: el **orden** coincide con el SPR (PevD1 más afín), pero los valores no: PevD1 sale **30 veces más débil** en ITC que en SPR (0,19 µM). Posibles causas: la inmovilización (en SPR, la superficie concentra NRP y puede haber **avidez** o reunión), que la ITC con c bajo da K<sub>D</sub> poco precisas, y distintas construcciones o tampones. Sobre la cita: es correcto que con **ΔH > 0** la unión solo puede ocurrir porque **−TΔS es más negativo** (−9,42 kcal/mol): está **dirigida por entropía**, y lo típico es atribuirlo a la **desolvatación** de superficies apolares (efecto hidrofóbico) o a la liberación de contraiones. Pero ⚠️ la ITC **no demuestra** que sean interacciones hidrofóbicas: es una **hipótesis compatible**. Además, la de CRY2 (ΔH = +80 y −TΔS = −85,6 kcal/mol) es una compensación entalpía-entropía **enorme** para una K<sub>D</sub> de 73 µM, probablemente un artefacto del ajuste de una curva sin sigmoide.

**1.4.** Con k<sub>on</sub> = 3,51·10² M⁻¹s⁻¹ y k<sub>off</sub> = 7,95·10⁻² s⁻¹, **K<sub>D</sub> = 7,95·10⁻²/3,51·10² = 2,26·10⁻⁴ M = 226 µM**, no 22,6 µM: el número del panel tiene un **error de un factor 10**. Comprobando los otros: E108A, 2,31·10⁻²/324 = **71 µM** ✓; L111G, 2,90·10⁻³/433 = **6,7 µM** ✓. Respecto al silvestre (0,19 µM), **E108A** pierde ~375 veces la afinidad (sobre todo porque k<sub>off</sub> sube ~190 veces) y L111G, ~35 veces: **E108 es el residuo clave** (un hot spot; probablemente forma un puente salino o de H con NRP). El triple mutante, con el valor bien calculado (226 µM), es el peor, como cabe esperar.

**1.5.** El sensorgrama de A6 es **«cuadrado»**: la señal sube y baja **instantáneamente** al empezar y acabar la inyección. k<sub>on</sub> y k<sub>off</sub> son demasiado rápidas para medirlas, así que solo se usa la **respuesta en el equilibrio** frente a la concentración (K<sub>D</sub> = 35 µM). Además, con DMSO al 5 % hay que corregir el **salto de índice de refracción** del disolvente. La ITC tiene picos **exotérmicos** que apenas menguan y una isoterma **casi recta**, sin meseta: **c muy bajo**. Por eso **n = 1,05 ± 0,513** (un 50 % de error: n no está determinada) y la K<sub>D</sub> de 65,8 µM es solo una estimación; que esté en el mismo orden que la del SPR (35 µM) es lo único que se puede afirmar. Para mejorarla habría que aumentar la concentración de proteína en la celda (subir c) o fijar n = 1 en el ajuste.

###### P2 · dhPPase con dominios CBS

**2.1.** Arriba, el **termograma** del K95A: picos **exotérmicos** al inyectar AMP (izquierda) o Ap₄A (derecha). Abajo, las **isotermas** (ΔH por mol de inyectante frente a la relación molar ligando:subunidad) de K95A y E126A, ya corregidas por dilución, con su ajuste a un modelo de un tipo de sitios. **n** = relación molar en la inflexión; **ΔH** = altura del escalón; **K** = de la pendiente.

**2.2.** Silvestre: AMP n ≈ 0,8 → aproximadamente **un AMP por subunidad** (como en la estructura); Ap₄A n ≈ 0,41 → **un Ap₄A por cada dos subunidades**: la molécula, con dos adenosinas, **une dos subunidades** colocando cada adenina en el sitio que ocupa un AMP. En K95A con AMP, n ≈ **2,4**: se ocupan **más de dos sitios por subunidad**, es decir, la mutación ha **abierto un sitio adicional** (los autores proponen el segundo sitio, «silencioso», del módulo CBS). Con Ap₄A el K95A sigue en n ≈ 0,45: la mutación no cambia la estequiometría del activador. La curva de AMP del K95A, además, no llega a una meseta en el rango medido (afinidad baja, c pequeño), así que su n tiene más incertidumbre.

**2.3.** Porque la curva del Ap₄A es un **escalón casi vertical**: el valor **c es altísimo** (unión muy fuerte a 8 µM de proteína). Con c ≫ 1000, cualquier K<sub>D</sub> muy pequeña da la misma curva: se leen muy bien **n** (la posición del escalón) y **ΔH** (su altura), pero **no la K<sub>D</sub>** (la pendiente). Se mediría con **ITC de desplazamiento** (preincubar con AMP, más débil, y titular con Ap₄A: K<sub>D</sub><sup>Ap4A|AMP</sup> = K<sub>D</sub><sup>Ap4A</sup>(1 + [AMP]/K<sub>D</sub><sup>AMP</sup>)), bajando mucho la concentración de proteína, o por **SPR**.

**2.4.** **ΔH no mide la afinidad**: la da **ΔG** (K<sub>D</sub>). Que el Ap₄A sea más afín se deduce de que su curva es mucho **más vertical** (c mayor), no de su ΔH. Además, por mol de ligando el Ap₄A une **dos** sitios, así que su ΔH no es comparable directamente con la de un AMP.

###### P3 · Inhibidores de la hemaglutinina

**3.1.** La **respuesta en el equilibrio** (meseta de cada inyección, R<sub>eq</sub>) frente a la concentración: una **hipérbola** cuyo ajuste da R<sub>max</sub> y **K<sub>D</sub>** (la concentración a la que R<sub>eq</sub> = R<sub>max</sub>/2). Para SA-67 con H7, R<sub>max</sub> ≈ 30 RU y la mitad (15 RU) se alcanza hacia **0,5–1 µM**: K<sub>D</sub> ≈ **0,5–1 µM** (los autores dan 0,41 µM).

**3.2.** ING-1636: K<sub>D</sub> = 5,21·10⁻²/6,62·10³ = **7,9 µM**; tiempo de residencia = 1/k<sub>off</sub> = **19 s**. SA-67: K<sub>D</sub> = 2,14·10⁻²/2,83·10⁴ = **0,76 µM**; residencia = **47 s** (los autores dan 54 s y 0,41 µM; la diferencia puede deberse a que su K<sub>D</sub> sale del equilibrio). SA-67 es ~10 veces más afín y dura ~2,5 veces más unido.

**3.3.** Al **bajar el pH** de 7,2 a 6,2, la K<sub>D</sub> **baja** (de µM a nM con H7, más de 100 veces para SA-67) y el **tiempo de residencia sube** (con H3, de menos de 1 s a varios cientos de s). Los compuestos se unen **mejor justo a pH de endosoma**, que es donde tienen que actuar: impiden el cambio de conformación de la HA cuando este va a ocurrir. En un organismo, donde la concentración de fármaco sube y baja, un **tiempo de residencia largo** mantiene la diana bloqueada aunque el fármaco libre desaparezca.

**3.4.** No miden lo mismo: K<sub>D</sub> = k<sub>off</sub>/k<sub>on</sub>, y el tiempo de residencia es **1/k<sub>off</sub>**. La K<sub>D</sub> puede bajar porque **sube k<sub>on</sub>** sin que cambie k<sub>off</sub>. En este caso, con H7 la K<sub>D</sub> de SA-67 mejora ~270 veces, pero el tiempo de residencia solo **~11 veces**: el resto de la mejora está en la **asociación**.

###### P4 · TDP-43 y EGCG

**4.1.** Fundamento del STD como en el apartado 9.4 (on-resonance en la proteína a 0,55 ppm, off-resonance lejos, diferencia off − on). En el STD aparecen señales de la EGCG: **se une** a TDP-43. Las más intensas, respecto al espectro de referencia, son las de **H2″/H6″** (anillo D, el galato) y **H2′/H6′** (anillo B); **H6/H8** (anillo A) y **H3** son más débiles, y **H2** no se ve: los **anillos aromáticos B y D** están en contacto más estrecho con la proteína. ⚠️ Es una lectura cualitativa: para un epítopo cuantitativo hay que normalizar cada señal por su intensidad de referencia.

**4.2.** Una molécula **pequeña** libre gira rápido y su NOE es **positivo**: picos de cruce de **signo opuesto** a la diagonal (b). **Unida** a una proteína grande, adopta el τc de la proteína y su NOE se vuelve **negativo**: picos de cruce del **mismo signo** que la diagonal (**NOE transferido**, trNOE; c). Como el ligando está en exceso e intercambia, lo que se ve es la EGCG libre que «recuerda» haber estado unida. Confirma la **unión** y que es **reversible con intercambio rápido**.

**4.3.** Varias señales del HSQC se **desplazan de forma gradual** con la EGCG (panel b, flechas): **intercambio rápido**, uniones **débiles** (µM–mM). Los CSP mayores (sobre 0,045 ppm) se reparten por **los dos RRM** y la zona entre ellos (panel d, rojo). Los residuos en **amarillo** son señales que **desaparecen**: **intercambio intermedio** en esos sitios (o zonas cuya dinámica cambia). Que haya residuos afectados en ambos dominios, sin un único bolsillo, sugiere **varios sitios** de baja afinidad.

**4.4.** Los residuos con CSP significativo y **expuestos** son **activos**, y sus vecinos en superficie, **pasivos**; con ellos se definen las **AIRs**, que obligan a la EGCG a quedar cerca de algún activo. HADDOCK genera, refina y agrupa en clusters. Dos clusters **con la misma puntuación y similar población** y con la EGCG en **posiciones algo distintas** indican que **no hay un sitio único bien definido**: la EGCG se une de forma **promiscua** a una superficie, con varias poses posibles. No se puede elegir una estructura; el modelo hay que comprobarlo (mutagénesis, PREs).

**4.5.** La intensidad STD depende de **muchas cosas** además de la afinidad: k<sub>off</sub> (si el ligando no se suelta, no transfiere), el tiempo de saturación, el exceso de ligando y la relajación del ligando libre. Un ligando **demasiado afín** da un STD **débil**. La K<sub>D</sub> por STD se puede estimar con una **titulación** (factor de amplificación frente a la concentración de ligando, a tiempo de saturación corto), no con la intensidad de un solo espectro; mejor medirla por **ITC** o por la titulación de los **CSP** (intercambio rápido).
