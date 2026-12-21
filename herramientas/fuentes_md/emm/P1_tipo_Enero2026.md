<div class="cab" markdown="1">
<div class="t1">Entrenamiento: la pregunta 1 de Enero 2026</div>
<div class="t2">ESTRUCTURA DE MACROMOLÉCULAS · PREGUNTA FIJA DEL EXAMEN</div>
<div class="n">JAVIER FALERO ÁLVAREZ</div>
<div class="g">GRADO EN BIOQUÍMICA · ESTRUCTURA (TEMA 1) + CD Y FLUORESCENCIA (TEMA 3)</div>
<hr>
</div>

# 0.Por qué este documento

<div class="idea" markdown="1">
**El profesor dijo que pondrá una pregunta como la 1 de Enero 2026 en todos los exámenes.** Vale **3 puntos** de los 7 de técnicas, así que hay que llevarla **automatizada**. Siempre tiene las mismas tres partes:

| Apartado | Qué te piden | Puntos | Tema |
|---|---|---|---|
| **1.1** | Describir la estructura de una proteína del PDB que te dan en una imagen, y relacionarla con los experimentos | 0,5 | 1 |
| **1.2** | **Fundamento** de las dos técnicas (CD y fluorescencia) | 0,5 | 3 |
| **1.2** | **Interpretar** las gráficas (una valoración o una rampa) | 1,0 | 3 |
| **1.3** | **Esquema** de lo que pasa durante la valoración | 0,5 | 1 + 3 |
| **1.3** | **Pie de figura** informativo para el esquema | 0,5 | — |

**Cómo usar este documento:**

1. Apréndete las **plantillas** de la sección 1. Son frases y listas que sirven para cualquier proteína y cualquier valoración.
2. Repasa el **original** (sección 2), que está resuelto entero en el Tema 1 y el Tema 3.
3. Haz los **ejercicios nuevos** (secciones 3 y 4), que tienen el mismo formato y salen de **papers reales**: primero el enunciado, intenta contestar en un folio, y después mira la solución.
</div>

# 1.Plantillas para cada apartado

## 1.1.Describir la estructura (0,5 puntos)

**La idea:** el profesor te enseña una imagen de un PDB y quiere ver que sabes **leerla** con el vocabulario del Tema 1. Si sigues siempre la misma lista, no se te olvida nada.

**Lista de 6 pasos (en este orden):**

1. **Oligomerización:** ¿una cadena o varias? Mira si hay cadenas de colores distintos o una sola. Di «**monómero**», «**homodímero**», etc. ⚠️ El PDB puede tener varias copias en la **unidad asimétrica** del cristal sin que la proteína sea un oligómero en disolución (pasa con 3ZCF, sección 4).
2. **Dominios:** ¿cuántas unidades que se pliegan por separado? Busca **lóbulos** o **regiones compactas** unidas por un conector.
3. **Clase de cada dominio** (la de CATH/SCOP del Tema 1): **todo α**, **todo β**, **α/β** (alternan hebra–hélice, lámina paralela) o **α+β** (separadas). Si reconoces el **plegamiento** o un **motivo** (hélice-giro-hélice, Greek key, Rossmann…), dilo.
4. **Cofactores y ligandos:** hemo, metales, nucleótidos… Di **cómo** se unen (covalente o no, qué residuos los coordinan).
5. **Residuos señalados:** si la figura marca Trp, Cys, etc., **por algo es**: casi siempre son los **fluoróforos** de la fluorescencia del 1.2. Di **dónde están** (enterrados o expuestos, cerca de qué).
6. **Relación con los experimentos:** termina conectando: «el CD en el UV lejano seguirá las **hélices/láminas** y la fluorescencia de los **Trp** marcados seguirá su **entorno** (estructura terciaria)».

**Frase-molde de 10:** «Es un **[monómero]** de **[n]** dominios. El dominio es de clase **[todo α]**, con un **[motivo]**. Tiene **[cofactor]** unido a **[residuos]**. Los **[Trp marcados]** están **[enterrados en el núcleo / junto al cofactor]**, así que su **fluorescencia** informa de la **estructura terciaria** a su alrededor, y como la proteína es rica en **[hélices α]**, el **CD en el UV lejano** sirve para seguir su **estructura secundaria**.»

## 1.2.Fundamento de las dos técnicas (0,5 puntos): llévalo de memoria

**Dicroísmo circular (CD) en el UV lejano.** Una molécula **quiral** absorbe distinto la luz polarizada circularmente a la **izquierda** y a la **derecha**. El CD mide esa **diferencia** (ΔA = A<sub>L</sub> − A<sub>R</sub>), y se expresa como **elipticidad** (θ, en mdeg o en elipticidad molar por residuo). En el **UV lejano** (190–250 nm) absorben los **enlaces peptídicos**, y cómo están ordenados en el espacio da espectros característicos:

- **hélice α:** dos mínimos, a **208 y 222 nm** (y un máximo a 192 nm);
- **lámina β:** un mínimo hacia **217 nm**;
- **ovillo estadístico:** un mínimo hacia **200 nm**.

Por eso el CD lejano informa de la **estructura secundaria**. Siguiendo una sola longitud de onda (la de **222 nm**, la de las hélices) se ve cuánto se **pierde** al desnaturalizar.

[[IMG img/emm03/f_cd_estructuras.jpg 78%]]
<p class="cap">Espectros tipo de CD en el UV lejano (Tema 3): hélice α (mínimos a 208 y 222 nm), lámina β (≈ 217 nm) y ovillo (≈ 200 nm).</p>

**Fluorescencia intrínseca de Trp.** El **Trp** se excita a **280–295 nm** (a 295 nm solo el Trp) y emite entre **330 y 355 nm**. Su emisión depende del **entorno**:

- si está **enterrado** en un entorno **apolar**, emite a λ **corta** (≈ 330 nm);
- si queda **expuesto al agua**, la emisión se desplaza al **rojo** (≈ 350 nm);
- la **intensidad** sube o baja según los grupos cercanos que la **apagan** (*quenching*): el **hemo**, disulfuros, His protonadas, el propio agua…

Por eso informa de la **estructura terciaria** alrededor del Trp y de la **unión de ligandos** cerca de él.

[[IMG img/emm03/f_trp_entorno.jpg 88%]]
<p class="cap">Fluorescencia de Trp según su entorno (Tema 3): enterrado → máximo a λ corta; expuesto al agua → desplazado al rojo.</p>

## 1.2.Interpretar (1 punto): el protocolo de 5 preguntas

Delante de cualquier valoración (añadir un desnaturalizante, una sal, un surfactante) o rampa (temperatura), házte estas preguntas **en voz alta en el examen**:

1. **¿Qué se representa?** Eje X: lo que añades (a menudo en **escala log**). Eje Y: la señal (θ<sub>222</sub>, intensidad, λ<sub>max</sub>…).
2. **¿Hay líneas base** al principio y al final? Si las hay, la proteína pasa de un **estado** a **otro**.
3. **¿Cómo es la transición?** **Sigmoide estrecha** = **cooperativa** (todo o nada, dos estados). Ancha o en escalones = **intermedios** o varios dominios.
4. **¿Dónde está el punto medio?** (C<sub>m</sub>, T<sub>m</sub>, CMC…). Ahí está la mitad de cada estado: **K = 1** y **ΔG = 0**. Compáralo entre muestras (mutantes, detergentes): **más alto = más estable** (o se une peor, según el caso).
5. **¿Coinciden las dos técnicas?**
    - **Sí** (mismo punto medio): secundaria y terciaria se pierden **a la vez** → **dos estados**.
    - **No:** hay un **intermedio** (por ejemplo, se pierde la terciaria antes que la secundaria: **glóbulo fundido**).
    - **El CD no cambia y la fluorescencia sí:** la **secundaria se conserva**, solo cambia el **entorno de los Trp** (unión de un ligando o reajuste local). Es lo que pasa en el original con los surfactantes.

[[IMG img/emm03/f_tm_distintas.jpg 60%]]
<p class="cap">Si el CD (secundaria) y la fluorescencia (terciaria) dan puntos medios distintos, entre ellos hay un intermedio (Tema 3).</p>

**Tabla rápida de patrones:**

| Lo que ves | Qué significa |
|---|---|
| θ<sub>222</sub> se hace **menos negativo** | se **pierden hélices** |
| θ<sub>222</sub> se hace **más negativo** | se **forman hélices** (o la proteína se compacta) |
| Trp: λ<sub>max</sub> se va al **rojo** (330 → 350 nm) | el Trp queda **expuesto al agua**: **se despliega** |
| Trp: λ<sub>max</sub> se va al **azul** | el Trp queda en un entorno **más apolar** (se pliega o se une algo hidrofóbico) |
| Trp: la **intensidad sube** | se **aleja un apagador** (hemo, agua) o queda más protegido |
| Trp: la **intensidad baja** | se **acerca un apagador** o queda más expuesto al agua |
| CD y fluorescencia con el **mismo** punto medio | **dos estados**, transición cooperativa |
| Puntos medios **distintos** | **intermedio** |

⚠️ Que la intensidad suba o baje al desplegar **depende de cada proteína**: no hay regla fija. Lo que siempre vale es el **desplazamiento al rojo** del máximo cuando el Trp queda expuesto al agua.

**Si te dan un porcentaje plegado, calcula ΔG** (sale gratis y suma): K = [N]/[D] = f/(1 − f) y **ΔG<sub>D−N</sub> = RT ln K** (a 25 °C, RT = 0,593 kcal/mol).

## 1.3.Esquema y pie de figura (1 punto)

**Cómo es un esquema de 10 (0,5 puntos):**

1. **Tres viñetas** (o cuatro): el estado **inicial**, el del **punto medio** y el **final**, con flechas y lo que añades escrito encima de cada flecha.
2. En cada viñeta, dibuja lo que **mide cada técnica**: las **hélices** (cilindros, para el CD), los **Trp** (estrellas, para la fluorescencia) y los **ligandos o apagadores** (hemo, surfactante, iones).
3. Debajo, la **curva** con las mismas zonas numeradas (①, ②, ③), para que se vea qué viñeta va con qué parte de la gráfica.

**Cómo es un pie de 10 (0,5 puntos).** Tiene que entenderse **sin leer tu respuesta**. Escríbelo siempre con estas partes:

1. **Título en negrita** que diga la conclusión, no «Esquema de la valoración». Por ejemplo: «**La sal pliega el En-HD L16A en una transición cooperativa de dos estados.**»
2. **Qué es cada símbolo:** «Los cilindros rojos son hélices α; la estrella naranja es el Trp48…».
3. **Qué pasa en cada zona** (①, ②, ③) y **de qué dato sale** (θ<sub>222</sub>, intensidad, punto medio…).
4. **Lo que es hipótesis**, marcado como tal: «Se propone que…».

**Errores típicos que quitan puntos:**

- Decir que el Trp «**absorbe** fluorescencia» (absorbe luz y **emite** fluorescencia).
- Confundir la **escala log** del eje X: el punto medio en log[X] = 0 es [X] = **1 M**, no 0 M.
- Decir «se desnaturaliza» cuando el **CD no cambia**: si la secundaria se conserva, **no** hay desnaturalización.
- Contar dominios por **colores** del dibujo sin mirar la estructura, o llamar oligómero a las copias del cristal.

# 2.El original: Enero 2026, pregunta 1 (apotransferrina y surfactantes)

Está resuelta **entera** en los apuntes: el **1.1 en el Tema 1** (EX-1) y el **1.2 y 1.3 en el Tema 3** (EX-1). Aquí va el enunciado tal cual y el **resumen** de la solución, para que veas cómo encaja cada plantilla.

<div class="enun" markdown="1">
**1.** El equipo del Prof. Saptarshi Mukherjee (Pradesh, IN) ha estudiado la actividad tipo «*esterasa*» de la forma *apo* (sin hierro) de la transferrina sérica humana, cuya estructura se muestra a la derecha.

**1.1.** Describa la estructura de la proteína: si es o no un oligómero, número de dominios por monómero, en qué clase de la clasificación estructural caerían sus dominios estructurales, etc.; y comente la figura en relación con los experimentos que luego se muestran (ver 1.2). **(0,5 puntos)**

**1.2.** En su estudio, comienzan analizando el efecto de **4 agentes surfactantes** diferentes —CTAB, DTAB, TTAB y, también, SDS— sobre la proteína, haciendo valoraciones como lo que se muestra parcialmente (Flu = fluorescencia). Explique brevemente el fundamento de las dos técnicas empleadas **(0,5 puntos)**. Luego, interprete y razone los resultados, teniendo en cuenta que CMC es la concentración a partir de la cual un detergente comienza a formar micelas. **(1 punto)**

**1.3.** Dibuje un esquema que explique en detalle la interpretación que usted ha hecho de los resultados, explicando lo que sucede durante las valoraciones de los detergentes **(0,5 puntos)**, y haga un pie de figura al mismo que sea realmente informativo y ayude a interpretarlo **(0,5 puntos)**.
</div>

[[IMG img/emmP1/ex_ene26_2hau.jpg 70%]]
<p class="cap">Figura del 1.1: apotransferrina humana (PDB 2HAU) con los 8 Trp marcados (original del examen).</p>

[[IMG img/emm03/ex_ene26_cd.jpg 48%]]
<p class="cap">(a) CD en el UV lejano de la apo-hTF con CTAB creciente (original del examen).</p>

[[IMG img/emm03/ex_ene26_fluo.jpg 100%]]
<p class="cap">(b) Espectros de fluorescencia de Trp con TTAB y (e) intensidad frente a [surfactante] en escala log (redibujadas del examen).</p>

**Resumen de la solución (paso a paso con las plantillas):**

- **1.1 (los 6 pasos):** ① **monómero** (≈ 680 residuos); ② **2 lóbulos** (N y C) unidos por un conector, cada uno con **2 subdominios** → **4 dominios**; ③ cada subdominio es **α/β** (lámina central con hélices alrededor); ④ el **Fe** se uniría en la **hendidura** entre los subdominios de cada lóbulo, que en la forma **apo** está **abierta**; ⑤ los **8 Trp** marcados están repartidos por los 4 subdominios; ⑥ son los fluoróforos del 1.2, y la riqueza en hélices hace útil el CD lejano.

[[IMG img/emmP1/t_2hau_dom.jpg 72%]]
<p class="cap">2HAU por subdominios: N1 amarillo, N2 rosa, C1 lila, C2 turquesa, conector gris, Trp naranja (límites aproximados).</p>

- **1.2 (las 5 preguntas):** el **CD casi no cambia** (solo se intensifica un poco el mínimo de 208 nm) → la **secundaria se conserva**, **no** hay desnaturalización. La **fluorescencia sube** al añadir surfactante → los Trp notan un entorno **más apolar**: el surfactante **se une** cerca. En la gráfica (e) hay **tres tramos**: nada hasta la **CAC**, subida **cooperativa** entre la CAC y la **CMC** (se une surfactante monomérico), y bajada suave por encima de la CMC (micelas libres). El orden **CTAB (C16) < TTAB (C14) < DTAB (C12)** dice que cuenta la **cola hidrofóbica**; el **SDS** (misma cola que el DTAB pero cabeza **negativa**) apenas actúa → también cuenta la **atracción electrostática** con la proteína, de carga neta negativa.
- **1.3:** tres viñetas (debajo de la CAC, entre CAC y CMC, encima de la CMC) y la curva debajo con las tres zonas.

[[IMG img/emm03/f_ene26_esquema.jpg 100%]]
<p class="cap">El esquema de 10 del original (Tema 3). Su pie completo está en el Tema 3, EX-1.</p>

<div class="newpage"></div>

# 3.Ejercicio E2: el homeodominio Engrailed L16A, plegado con sal

**Fuente real:** Religa, Markson, Mayor, Freund y Fersht (2005), *Nature* 437, 1053–1056 (está en `macromoleculas/papers`). La estructura es la del PDB **1ENH** (proteína silvestre). Las curvas están **redibujadas** a partir de lo que dice el texto del paper: transición cooperativa con punto medio hacia **1 M de NaCl**, ≈ **98 % plegada a 3,5 M**, ΔG = **2,3 kcal/mol**; los puntos son ilustrativos.

## 3.1.Enunciado (formato de examen)

<div class="enun" markdown="1">
**1.** El grupo del Prof. Alan Fersht (Cambridge, UK) estudia el plegamiento del **homeodominio Engrailed** (En-HD), un dominio de unión a DNA de *Drosophila* de 61 residuos, cuya estructura (PDB 1ENH) se muestra a la derecha con su único triptófano marcado. El mutante **L16A** (la Leu16, totalmente enterrada en la hélice 1, cambiada por Ala) está **desnaturalizado a fuerza iónica fisiológica**.

**1.1.** Describa la estructura de la proteína: si es o no un oligómero, número de dominios, en qué clase de la clasificación estructural caería, motivos que reconozca; y comente la figura en relación con los experimentos que luego se muestran. **(0,5 puntos)**

**1.2.** Los autores valoran el mutante L16A con **NaCl** y siguen la señal de **CD a 222 nm** y la **fluorescencia del Trp** (excitación a 280 nm), que se muestran normalizadas frente al logaritmo de la concentración de sal. Explique brevemente el fundamento de las dos técnicas **(0,5 puntos)**. Interprete y razone los resultados, teniendo en cuenta que la proteína es **muy básica** (muchas Lys y Arg). ¿Cuánto vale ΔG de desplegamiento a 3,5 M de NaCl, si en esas condiciones la proteína está plegada en un 98 %? **(1 punto)**

**1.3.** Dibuje un esquema que explique lo que sucede durante la valoración con sal **(0,5 puntos)** y haga un pie de figura informativo **(0,5 puntos)**.
</div>

[[IMG img/emmP1/e_enh.jpg 66%]]
<p class="cap">Figura del 1.1: homeodominio Engrailed (PDB 1ENH), con el Trp48 en barras naranjas.</p>

[[IMG img/emmP1/p1_enh_sal.jpg 100%]]
<p class="cap">Figura del 1.2: En-HD L16A a 25 °C frente a log [NaCl]. (A) CD a 222 nm y (B) fluorescencia de Trp, ambas normalizadas (0 = desplegada, 1 = plegada). Redibujado a partir de Religa et al. 2005 (Nature 437:1053).</p>

## 3.2.Solución

###### Apartado 1.1: describir la estructura

**Cómo se lee la figura (los 6 pasos):** hay **una sola cadena**, sin cofactores, con **tres hélices** y nada de láminas. Las hélices 2 y 3 forman un **hélice-giro-hélice** (el motivo de unión a DNA del Tema 1), y la **hélice 3** es la que se mete en el surco mayor del DNA (**hélice de reconocimiento**). El **Trp48** está en la hélice 3, mirando **hacia dentro**, al **núcleo hidrofóbico** que forman las tres hélices.

[[IMG img/emmP1/e_enh_sol.jpg 78%]]
<p class="cap">1ENH con sus elementos señalados: hélices 1, 2 y 3, giro del hélice-giro-hélice, brazo N-terminal (desordenado) y Trp48 en el núcleo.</p>

> **Respuesta de 10 (1.1):**
>
> - **Oligomerización:** es un **monómero** (una sola cadena de 61 residuos).
> - **Dominios:** **un solo dominio**, pequeño y compacto.
> - **Clase:** **todo α**. Tiene **tres hélices** empaquetadas: las hélices **2 y 3** forman un **hélice-giro-hélice** (HTH), y la **hélice 3** es la **hélice de reconocimiento** que entra en el surco mayor del DNA. Antes de la hélice 1 hay un **brazo N-terminal** flexible que en el complejo con DNA entra en el surco menor.
> - **Cofactores:** no tiene.
> - **Trp48:** es el **único Trp**. Está en la hélice 3 y **enterrado en el núcleo hidrofóbico** que forman las tres hélices, junto a la Leu16 de la hélice 1 (la que se muta).
> - **Relación con los experimentos:** al ser **todo α**, el **CD a 222 nm** mide directamente cuánta **hélice** hay. Como el Trp48 está **en el núcleo**, su **fluorescencia** solo será la «nativa» cuando las tres hélices estén **empaquetadas**: informa de la **estructura terciaria**. El mutante L16A pierde un residuo grande del núcleo (Leu → Ala deja un hueco), por eso es tan inestable.

###### Apartado 1.2: fundamento e interpretación

**Fundamento:** el de la plantilla 1.2 (CD lejano a 222 nm = hélices; fluorescencia de Trp = entorno del Trp, terciaria).

**Interpretación (las 5 preguntas):**

1. **Qué se representa:** la señal **normalizada** (0 = desplegada, 1 = plegada) frente a **log [NaCl]**. Ojo con la escala: −1 es 0,1 M; 0 es **1 M**; 0,5 es ≈ 3,2 M.
2. **Líneas base:** a **poca sal** la señal es la del estado **desplegado (D)**; a **mucha sal**, la del **nativo (N)**. Es decir: **la sal pliega** la proteína.
3. **Forma:** una **sigmoide única y estrecha** → transición **cooperativa**, de **dos estados** (D ⇄ N), sin intermedios visibles.
4. **Punto medio:** hacia **log [NaCl] = 0**, o sea **1 M**. Ahí hay 50 % de cada estado (K = 1, ΔG = 0).
5. **¿Coinciden las técnicas?** **Sí**: el CD (hélices, secundaria) y la fluorescencia del Trp48 (núcleo, terciaria) tienen la **misma curva** → las hélices se forman y se empaquetan **a la vez**. Es un plegamiento **todo o nada**.

**¿Por qué la sal pliega la proteína?** El En-HD es **muy básico**: tiene muchas cargas **positivas** (Lys, Arg) que en el estado plegado quedan **cerca unas de otras** y se **repelen**. En la proteína silvestre, el núcleo hidrofóbico compensa esa repulsión; en L16A, con el núcleo debilitado, **la repulsión gana** y la proteína se despliega a fuerza iónica fisiológica (145 mM). Los iones de la sal (Na⁺, Cl⁻) **apantallan** las cargas (Tema 1: la fuerza de las interacciones electrostáticas baja con la fuerza iónica), quitan la repulsión y el equilibrio se desplaza hacia **N**.

**Cálculo de ΔG a 3,5 M:**

- f = 0,98, así que **K = [N]/[D] = 0,98 / 0,02 = 49**;
- **ΔG<sub>D−N</sub> = RT ln K = 0,593 × ln 49 = 0,593 × 3,89 ≈ 2,3 kcal/mol.**

Coincide con el valor que da el paper (2,3 kcal/mol): la proteína es **poco estable** incluso con mucha sal (una proteína típica tiene 5–15 kcal/mol).

> **Respuesta de 10 (1.2):**
>
> - **Fundamento:** [plantilla de CD a 222 nm y de fluorescencia de Trp].
> - **Resultados:** las dos señales pasan de la línea base del estado **desplegado** (poca sal) a la del **nativo** (mucha sal) en una **única transición sigmoide y estrecha**, con el punto medio hacia **1 M de NaCl**. La transición es **cooperativa**, de **dos estados**.
> - **Las dos técnicas coinciden:** la formación de **hélices** (CD) y el **empaquetamiento del núcleo** alrededor del Trp48 (fluorescencia) ocurren **a la vez**; no se detectan intermedios.
> - **Por qué:** la proteína tiene muchas cargas **positivas**; en el mutante L16A, con el núcleo debilitado, su **repulsión** desestabiliza el estado nativo. La sal **apantalla** esas cargas y el equilibrio se desplaza hacia N.
> - **ΔG a 3,5 M:** K = 0,98/0,02 = 49 → ΔG = RT ln K ≈ **2,3 kcal/mol**: aun con mucha sal es una proteína **marginalmente estable**.

⚠️ El paper no da los espectros completos ni dice si la fluorescencia sube o baja al plegarse: las curvas están **normalizadas**. En el examen, si te dan la intensidad sin normalizar, mira hacia dónde va y razónalo con la tabla de patrones.

###### Apartado 1.3: esquema con pie de figura

[[IMG img/emmP1/p1_enh_esq.jpg 100%]]

**Pie de figura de 10:** **La sal pliega el homeodominio Engrailed L16A en una transición cooperativa de dos estados.** Arriba, los tres estados de la valoración; los cilindros son **hélices α** (rosa pálido = hélices transitorias; rojo = hélices nativas empaquetadas), la estrella naranja es el **Trp48** y los signos + azules son las cargas positivas de Lys y Arg. **①** A poca sal (fuerza iónica fisiológica), la **repulsión** entre cargas positivas, junto con el núcleo debilitado por la mutación L16A, mantiene la proteína en el estado **desplegado (D)**: solo hay hélices fluctuantes, el Trp48 está expuesto y el CD a 222 nm es poco negativo. **②** Al añadir NaCl, los iones **apantallan** las cargas y aparece el estado **nativo (N)**; hacia **1 M** hay 50 % de cada uno (K = 1). **③** A 3,5 M, ≈ **98 %** está plegado (K = 49, ΔG = 2,3 kcal/mol): las tres hélices están empaquetadas y el Trp48 queda **enterrado** en el núcleo. Abajo, la fracción plegada frente a log [NaCl]: el CD a 222 nm (hélices) y la fluorescencia del Trp48 (núcleo) dan la **misma sigmoide**, así que secundaria y terciaria se forman **a la vez**.

<div class="newpage"></div>

# 4.Ejercicio E3: el citocromo c humano, desnaturalización térmica

**Fuente real:** Márquez, Pérez-Mejías, Guerra-Castellano, …, De la Rosa y Díaz-Moreno (2021), *FEBS Open Bio* 11, 3304, «*Structural and functional insights into lysine acetylation of cytochrome c*» (del IIQ de Sevilla, el centro del profesor). Los **valores de T<sub>m</sub>** son los de su **Tabla 2**. La **forma** de las curvas es un **esquema**: los autores ajustaron la primera componente principal (P1) de los espectros, que no se puede copiar exacta. La estructura es la del PDB **3ZCF** (citocromo c humano, cadena A).

## 4.1.Enunciado (formato de examen)

<div class="enun" markdown="1">
**1.** El grupo de la Prof.ª Irene Díaz-Moreno (IIQ, Sevilla) estudia cómo la **acetilación de lisinas** afecta al **citocromo c** humano (Cc), cuya estructura (PDB 3ZCF) se muestra a la derecha. Para imitar la lisina acetilada, cambian la **Lys8** o la **Lys53** por Gln o Ala.

**1.1.** Describa la estructura de la proteína: si es o no un oligómero, número de dominios, clase estructural, cofactores y cómo están unidos; y comente la figura en relación con los experimentos que luego se muestran. **(0,5 puntos)**

**1.2.** Registran el **CD** en el **UV lejano** (185–250 nm) y en el **visible** (300–600 nm), y la **fluorescencia de Trp**, mientras calientan la proteína oxidada de 10 a 105 °C. Explique brevemente el fundamento de las dos técnicas **(0,5 puntos)**. Interprete los resultados de la proteína silvestre (WT). ¿Qué indica la transición a 28,5 °C que aparece **solo** en el CD visible del mutante **K8A**? **(1 punto)**

**1.3.** Dibuje un esquema de lo que le sucede al Cc WT durante la rampa de temperatura **(0,5 puntos)** y haga un pie de figura informativo **(0,5 puntos)**.
</div>

[[IMG img/emmP1/e_cyc.jpg 66%]]
<p class="cap">Figura del 1.1: citocromo c humano (PDB 3ZCF, cadena A), con el hemo y el Trp59 en barras.</p>

[[IMG img/emmP1/p1_cyc_T.jpg 100%]]
<p class="cap">Figura del 1.2: rampas de temperatura del Cc oxidado (pH 7,4). (A) CD en el UV lejano: T<sub>m</sub> = 55,5 y 87,1 °C (WT); 52,5 y 86,5 °C (K8A). (B) CD en el visible: 62,4 y 87,4 °C (WT); 28,5, 56,1 y 84,1 °C (K8A). (C) Fluorescencia de Trp59 (WT): 48,6, 58,2 y 93,4 °C. T<sub>m</sub> de la Tabla 2 de Márquez et al. 2021 (FEBS Open Bio 11:3304); la forma de las curvas es esquemática.</p>

## 4.2.Solución

###### Apartado 1.1: describir la estructura

**Cómo se lee la figura:** una sola cadena de 104 residuos que **envuelve** un grupo **hemo**. Las hélices (rojo) están por fuera; hay muchos **bucles** (gris) y solo dos hebras β muy cortas (azul). El hemo está **unido covalentemente** por dos Cys y el Fe tiene dos ligandos axiales. El **Trp59** está **pegado al hemo**.

[[IMG img/emmP1/e_cyc_sol.jpg 92%]]
<p class="cap">3ZCF con sus elementos señalados: hélices N-terminal, 50s, 60s y C-terminal; hemo con su Fe; Cys14 y Cys17 (enlaces tioéter al hemo); His18 y Met80 (ligandos axiales del Fe); Trp59 junto al hemo.</p>

> **Respuesta de 10 (1.1):**
>
> - **Oligomerización:** **monómero**. ⚠️ El PDB 3ZCF tiene **4 cadenas** en la unidad asimétrica del cristal, pero son copias del empaquetamiento cristalino: en disolución el Cc es un monómero.
> - **Dominios:** **un solo dominio**, globular y pequeño (104 residuos).
> - **Clase:** **todo α** (plegamiento «citocromo c»): **5 hélices** (N-terminal, 50s, 60s, 70s y C-terminal), con las hélices **N- y C-terminal empaquetadas entre sí**, y muchos **bucles Ω** alrededor del hemo. Las dos hebras β son tan cortas que no cambian la clase.
> - **Cofactor:** un **hemo c**, unido **covalentemente** por dos enlaces **tioéter** con la **Cys14** y la **Cys17** (motivo CXXCH). El Fe tiene **dos ligandos axiales**: la **His18** y la **Met80**. El hemo queda casi entero **dentro** de una hendidura, con un borde expuesto (por donde se intercambian electrones).
> - **Trp59:** el **único Trp**. Está **junto al hemo** (puente de H con un propionato), y el hemo **apaga** su fluorescencia (transferencia de energía).
> - **Relación con los experimentos:** el **CD lejano** seguirá las **hélices**; el **CD en el visible** sigue el **hemo**, que es un cromóforo que solo da señal de CD porque está en un entorno **quiral** (la hendidura de la proteína); y la **fluorescencia del Trp59** dice **a qué distancia** está del hemo. Las Lys8 (hélice N-terminal) y Lys53 (hélice 50s) están en la **superficie**, en caras opuestas.

###### Apartado 1.2: fundamento e interpretación

**Fundamento:** el de la plantilla 1.2, añadiendo una idea: el **CD en el visible** (300–600 nm, la banda **Soret** hacia 410 nm) no ve el esqueleto, sino el **hemo**. El hemo por sí solo es plano y **no quiral**; da señal de CD porque está **dentro de la proteína**, rodeado de residuos quirales. Si la **hendidura del hemo** se abre o cambia, su CD cambia.

**Interpretación (las 5 preguntas):**

1. **Qué se representa:** el cambio de cada señal frente a la **temperatura**.
2. **Líneas base:** nativo a baja T; desplegado a ≈ 100 °C.
3. **Forma:** **no** es una sola sigmoide: hay **escalones** → hay **intermedios**. El Cc no se despliega de golpe.
4. **Puntos medios (WT):**
    - **CD lejano:** **55,5 °C** y **87,1 °C**. La primera transición se lleva una **parte** de las hélices; la segunda, el **resto**.
    - **CD visible (hemo):** **62,4 °C** y **87,4 °C**. La hendidura del hemo se altera en dos pasos.
    - **Fluorescencia de Trp59:** **48,6, 58,2 y 93,4 °C**. Primero **sube** (dos pasos) y al final **baja**.
5. **¿Coinciden las técnicas?** **No del todo**, y eso es lo informativo:
    - la fluorescencia cambia **antes** (48,6 °C) que el CD lejano (55,5 °C): primero se mueve la región del **Trp59** respecto al hemo y después se pierde secundaria;
    - la **subida** de fluorescencia significa que el Trp59 se **aleja del hemo** (deja de estar apagado): la **hendidura se abre**;
    - la **bajada final** (93,4 °C) es porque el Trp59 queda **expuesto al agua** al desplegarse del todo, que apaga su emisión (lo dicen los autores).

**Cómo lo explican los autores:** el Cc se pliega en unidades llamadas **foldons** (modelo de Englander), con estabilidades distintas. Las regiones **menos estructuradas** (bucles: foldons **III, IV y V**, donde están el Trp59 y la Met80) se pierden en la **primera transición**; las **hélices N- y C-terminal** y la **60s** (foldons **I y II**, los más estables) se funden en la **segunda**, hacia 87 °C.

**K8A en el CD visible (28,5 °C):** la Lys8 está en la **hélice N-terminal** (foldon I), la misma que lleva la **Cys14 y la Cys17** que sujetan el hemo. Quitar su carga (como hace la acetilación) **altera la hendidura del hemo**, que se reorganiza ya a **28,5 °C**, casi a temperatura ambiente. Como el **CD lejano** del K8A es casi igual al WT (52,5 / 86,5 °C), las **hélices no cambian**: el efecto es **local**, sobre el entorno del hemo.

> **Respuesta de 10 (1.2):**
>
> - **Fundamento:** [plantilla de CD y fluorescencia], añadiendo que el **CD visible** sigue al **hemo**, que solo es ópticamente activo por estar en el entorno quiral de la proteína.
> - **CD lejano (WT):** **dos transiciones** (55,5 y 87,1 °C): el Cc pierde las hélices **en dos etapas**, así que el desplegamiento **no es de dos estados** y hay un **intermedio** con parte de las hélices.
> - **CD visible (WT):** dos transiciones (62,4 y 87,4 °C) en el entorno del hemo: la hendidura se abre en la primera etapa y se pierde del todo con las hélices.
> - **Fluorescencia (WT):** el Trp59 está **apagado por el hemo** en el nativo. Su emisión **sube** (48,6 y 58,2 °C) cuando se **aleja del hemo** al abrirse los bucles, y **baja** al final (93,4 °C) cuando queda **expuesto al agua**.
> - **Conclusión:** primero se pierden las regiones **menos estables** (bucles alrededor del hemo, con el Trp59 y la Met80) y después las **hélices N-, C-terminal y 60s**, las más estables (modelo de **foldons**).
> - **K8A:** el CD lejano no cambia (hélices intactas), pero en el CD visible aparece una transición a **28,5 °C**: neutralizar la Lys8, en la hélice que lleva las **Cys14/Cys17** del hemo, **desestabiliza localmente la hendidura del hemo**. La acetilación de la Lys8 podría alterar el entorno del hemo a temperatura fisiológica.

⚠️ El paper da **dos** transiciones de fluorescencia para los mutantes y **tres** para el WT, porque en los mutantes las dos primeras se solapan. En el examen basta con interpretar las del WT.

###### Apartado 1.3: esquema con pie de figura

[[IMG img/emmP1/p1_cyc_esq.jpg 100%]]

**Pie de figura de 10:** **El citocromo c se despliega con la temperatura en etapas: primero se abren los bucles que rodean el hemo y después se funden las hélices.** Arriba, tres estados de la rampa; los cilindros rojos son **hélices α** (arriba, las de los foldons I y II: N-terminal, C-terminal y 60s; abajo, las de las regiones menos estables), el cuadrado es el **hemo** con su **Fe**, y la estrella es el **Trp59**. **①** En el nativo, el Trp59 está **junto al hemo**, que **apaga** su fluorescencia por transferencia de energía. **②** Entre 50 y 60 °C se abren las regiones menos estables (bucles 40–60, foldons III–V): el Trp59 se **aleja del hemo** y su fluorescencia **sube** (48,6 y 58,2 °C), se pierde **parte** de las hélices (CD lejano, 55,5 °C) y cambia el entorno quiral del hemo (CD visible, 62,4 °C). **③** Hacia 87–93 °C se funden las hélices más estables (CD lejano, 87,1 °C) y el Trp59 queda **expuesto al agua**, que apaga su emisión (93,4 °C). Abajo, las curvas esquemáticas de CD lejano (azul) y fluorescencia (rojo), con las mismas zonas.

# 5.Resumen para llevar al examen

<div class="idea" markdown="1">
1. **1.1 = los 6 pasos:** oligómero → dominios → clase (y motivo) → cofactores → residuos marcados → relación con las técnicas.
2. **1.2 fundamento:** CD lejano = enlaces peptídicos ordenados = **secundaria** (208/222 hélice, 217 lámina, 200 ovillo); Trp = **entorno** del Trp = **terciaria** (λ al rojo si se expone; intensidad según apagadores).
3. **1.2 interpretación = las 5 preguntas:** qué se representa, líneas base, forma, punto medio, si coinciden las técnicas. **Coinciden = dos estados; no coinciden = intermedio; CD igual y Trp cambia = unión o cambio local sin desnaturalizar.**
4. **Calcula si puedes:** K = f/(1 − f), ΔG = RT ln K.
5. **1.3 = tres viñetas + la curva con zonas numeradas.** El pie: título que diga la conclusión, qué es cada símbolo, qué pasa en cada zona y de qué dato sale.
</div>

**Ejercicios del mismo tipo que hay en los apuntes:** el original (Tema 1, EX-1 y Tema 3, EX-1), E2 y E3 de aquí. ⚠️ Cuando haga los temas siguientes, añadiré aquí más ejercicios de este formato con papers reales (por ejemplo, con plastocianina, del grupo del profesor).
