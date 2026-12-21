<div class="portada" markdown="1">

# Tema 1 · Proteínas: estructura

**Estructura de Macromoléculas · Grado en Bioquímica (Sevilla)**

Teoría explicada desde cero · Cómo reconocer cada estructura en 3D · Ejercicios de examen resueltos · Ejercicios propuestos con solución

</div>

<div class="newpage"></div>

# Cómo usar este documento

Este tema es la **base de toda la asignatura**. En el examen no sale como una pregunta de técnica, sino así:

- te ponen una **estructura en 3D** y tienes que decir **qué es** (barril TIM, *jelly roll*, greca, propulsor…) y **de qué clase** (α, β, α/β, α+β);
- te piden **describir una proteína del PDB**: si es oligómero, cuántos dominios tiene y de qué clase son (Enero 2026, 1.1);
- te piden **dibujar** aminoácidos o un motivo β-α-β (1.ª convocatoria de 2024);
- tienes que **reconocer aminoácidos** en un modelo de barras (los dos «Test» de las diapositivas).

**Cómo está hecho:**

- **Teoría (apartados 1–10):** solo lo que entra, explicado como si no supieras nada, con las imágenes de las diapositivas del profesor y con imágenes 3D de **proteínas reales del PDB** generadas para este documento.
- **Cita de las diapositivas:** «(T1 p. 17)» quiere decir página 17 del PDF del Tema 1.
- **Colores de las estructuras 3D** (igual que en las diapositivas): <span style="color:#e8202a">**rojo = hélice α**</span>, <span style="color:#18b4c8">**azul turquesa = hebra β**</span>, **gris = lazos y giros**. Cuando una imagen va en **arcoíris**, el color va del **azul (extremo N)** al **rojo (extremo C)**, para que puedas seguir la cadena.
- ⚠️ marca lo que **no viene en las diapositivas** o algo que conviene comprobar.
- **Ejercicios:** primero los **de examen, resueltos**; después los **propuestos**, con todas las **soluciones al final** para que los intentes antes.

| Apartado | Qué tienes que saber hacer | Peso en el examen |
|---|---|---|
| 1. Aminoácidos | Reconocer los 20 en 3D y dibujarlos | Medio (tests, dibujo) |
| 2. Enlace peptídico y Ramachandran | φ, ψ, zonas α y β, Gly y Pro | Medio (también en rayos X) |
| 3. Estructura secundaria | Hélice α, láminas β, giros | Base |
| 4. Motivos | β-α-β, horquilla, greca, *jelly roll*, HTH | **Alto** |
| 5. Clasificación | Clases α, β, α/β, α+β; CATH | **Alto** |
| 6–9. Plegamientos | Reconocerlos en 3D | **Alto** |
| 10. Fibrosas, membrana, IDPs | Reconocerlas y saber qué las caracteriza | Medio |
| 11. Chuleta | Cómo identificar una estructura paso a paso | **Imprescindible** |

<div class="newpage"></div>

# 1. Los aminoácidos

## 1.1 Cómo es un aminoácido

Todos los aminoácidos tienen la misma «base» y se diferencian en una sola pieza. En el centro hay un **carbono α (Cα)** con cuatro cosas unidas:

- un **grupo amino** (NH₂);
- un **grupo carboxilo** (COOH);
- un **hidrógeno**;
- una **cadena lateral (R)**, que es la que cambia de un aminoácido a otro.

En las proteínas son siempre **L-aminoácidos** (T1 p. 3). Es lo único que hay que saber de la isomería.

[[IMG img/emm01/d05.jpg 62%]]

<p class="cap">T1 p. 3. Isomería: en las proteínas, siempre la forma L.</p>

**Idea clave para reconocerlos en 3D:** cuando los aminoácidos se unen, forman un **esqueleto** que se repite (N – Cα – C(=O) – N – Cα – C(=O)…). El esqueleto es igual en todos, así que **para saber cuál es, mira solo lo que cuelga del Cα**.

## 1.2 Los 20, dibujados

En el dibujo, la **cadena lateral va coloreada** según el grupo: <span style="background:#ffd98c">no polar</span>, <span style="background:#d9bfff">aromático</span>, <span style="background:#b3f2b3">polar neutro</span>, <span style="background:#ffb3b3">ácido</span>, <span style="background:#b3d9ff">básico</span>. Lo que no está coloreado es el «esqueleto» común (NH₂–CH–COOH).

[[IMG img/emm01/f_aa20.jpg 100%]]

<p class="cap">Los 20 aminoácidos (dibujo propio). La Gly no tiene nada coloreado porque su cadena lateral es solo un H.</p>

## 1.3 Cómo se ven en un modelo 3D de barras

**Código de colores** (el de todas las diapositivas): **gris = C**, **rojo = O**, **azul = N**, **amarillo = S**, **blanco = H** (en las estructuras de rayos X casi nunca se dibujan los H).

[[IMG img/emm01/d06.jpg 49%]] [[IMG img/emm01/d09.jpg 49%]]

[[IMG img/emm01/d10.jpg 49%]] [[IMG img/emm01/d11.jpg 49%]]

<p class="cap">T1 p. 3, 5 y 6: los aminoácidos tal y como los pone el profesor.</p>

### Truco para cada uno

| Grupo | Aminoácido | Cómo se reconoce en 3D |
|---|---|---|
| No polares | **Gly (G)** | No tiene nada colgando. Es el más pequeño. |
| | **Ala (A)** | Un solo carbono colgando (CH₃). |
| | **Val (V)** | Una **«Y»**: se ramifica nada más salir del Cα. |
| | **Leu (L)** | Un carbono más y después la «Y». |
| | **Ile (I)** | Se ramifica en el primer carbono: un brazo corto y otro largo. |
| | **Met (M)** | Cadena lineal con un **S amarillo en medio**. |
| Aromáticos | **Phe (F)** | Hexágono sin nada en la punta. |
| | **Tyr (Y)** | Hexágono con un **OH rojo en la punta**. |
| | **Trp (W)** | **Dos anillos pegados** (6 + 5) con un N azul. Es el más grande. |
| Polares neutros | **Ser (S)** | CH₂ y un **OH rojo**. |
| | **Thr (T)** | Como la Val, pero una punta de la «Y» es un **OH**. |
| | **Cys (C)** | Como la Ser, pero con un **S amarillo** al final. |
| | **Pro (P)** | **Anillo que se cierra sobre el N del esqueleto.** Es la única que lo hace. |
| | **Asn (N)** | Corta; acaba en **C=O y NH₂** (un rojo y un azul). |
| | **Gln (Q)** | Como la Asn, pero un carbono más larga. |
| Ácidos (−) | **Asp (D)** | Corto; acaba en **dos O rojos**. |
| | **Glu (E)** | Como el Asp, pero un carbono más largo. |
| Básicos (+) | **His (H)** | **Anillo de 5 con dos N azules.** |
| | **Lys (K)** | Cadena larga y recta con **un N** al final. |
| | **Arg (R)** | Cadena larga que acaba en un C con **tres N**: una «Y» azul. |

### Parejas que se confunden

| Pareja | Cómo distinguirlas |
|---|---|
| Asn / Asp (y Gln / Glu) | La punta: N azul + O rojo (amida) o dos O rojos (ácido). ⚠️ En rayos X real, N y O casi no se distinguen. |
| Val / Thr | La Thr tiene un OH en lugar de un CH₃. |
| Ser / Cys | O rojo o S amarillo. |
| Phe / Tyr | La Tyr tiene un OH en la punta. |
| Leu / Ile | La Leu se ramifica en el 2.º carbono y la Ile en el 1.º. |
| Lys / Arg | La Lys acaba en 1 N y la Arg en 3 N. |
| His / Trp | La His tiene un solo anillo de 5; el Trp tiene dos anillos pegados. |

## 1.4 Los aminoácidos que vuelven a salir en otros temas

- **Trp y Tyr fluorescen** (T1 p. 4). Es la **fluorescencia intrínseca** del Tema 3, que cayó en Enero 2026: se usaron los **8 Trp de la transferrina**.
- **His:** su pKa es **≈ 6,5**, cerca del pH de la célula, así que puede estar cargada o no. Además **une metales** (Cu, Zn, Fe; T1 p. 7).
- **Cys:** forma **puentes disulfuro** (–S–S–) entre dos Cys y también une metales. Con la His forma los dedos de zinc del Tema 14.
- **Pro:** rompe las hélices y es la única que forma enlaces peptídicos **cis** con cierta frecuencia (apartado 2).
- **Gly:** es la más flexible porque no tiene cadena lateral. Aparece en giros y en el colágeno.

<div class="newpage"></div>

# 2. El enlace peptídico y el diagrama de Ramachandran

## 2.1 El enlace peptídico es plano

Dos aminoácidos se unen perdiendo una molécula de agua: el COOH de uno se une al NH₂ del siguiente y se forma una **amida**, el **enlace peptídico** (T1 p. 10).

Este enlace es un **híbrido de resonancia**: los electrones están repartidos entre el O, el C y el N, así que el enlace C–N tiene **carácter parcial de doble enlace** (T1 p. 11). **Consecuencia:** no puede girar, y los 6 átomos del grupo amida quedan en un **plano**.

[[IMG img/emm01/d20.jpg 49%]] [[IMG img/emm01/d21.jpg 49%]]

<p class="cap">T1 p. 10–11: la amida y el híbrido de resonancia.</p>

**¿Cis o trans?** Casi siempre es **trans**: los dos Cα quedan en lados opuestos y no chocan. El **cis** solo aparece con cierta frecuencia **cuando el segundo residuo es una prolina**. Ejemplo del profesor: la **plastocianina** de *Synechocystis*, con Pro36 y Pro86 en cis (T1 p. 11).

[[IMG img/emm01/d22.jpg 60%]]

## 2.2 Los ángulos φ y ψ

Si el enlace peptídico no gira, ¿qué gira? **Los dos enlaces que salen del Cα** (T1 p. 12):

- **φ (fi):** el giro alrededor del enlace **N–Cα**;
- **ψ (psi):** el giro alrededor del enlace **Cα–C**.

Piensa en la cadena como una serie de **tarjetas planas** (los grupos amida) unidas por **bisagras** (los Cα). Cada bisagra tiene dos ángulos: φ y ψ. **Con los φ y ψ de todos los residuos queda definida la forma del esqueleto.**

[[IMG img/emm01/d23.jpg 55%]]

## 2.3 El diagrama de Ramachandran

No todos los ángulos son posibles: con muchas combinaciones de φ y ψ los átomos chocan. Por ejemplo, **φ = ψ = 0 está prohibido** (T1 p. 12).

El **diagrama de Ramachandran** pone φ en el eje X y ψ en el eje Y (los dos de −180° a +180°) y marca **un punto por residuo**. Los puntos se acumulan en pocas zonas:

[[IMG img/emm01/f_rama_zonas.jpg 58%]]

| Zona | Dónde está | Valores típicos (T1 p. 17, 19 y 22) |
|---|---|---|
| **Hélice α** (dextrógira) | Abajo a la izquierda | φ = −57°, ψ = −47° |
| **Lámina β** | Arriba a la izquierda | Paralela: φ = −119°, ψ = +113°. Antiparalela: φ = −139°, ψ = +135° |
| **Poliprolina II (PPII)** | Arriba, a la derecha de la β | φ = −75°, ψ = +145° |
| **Hélice levógira** | Arriba a la derecha (φ > 0) | Casi solo la **Gly** |

**Dos excepciones importantes:**

- **Gly:** como no tiene cadena lateral, choca con menos cosas y puede estar **casi en cualquier sitio**, también con φ positivo.
- **Pro:** su anillo está atado al N, así que **φ queda fijo en ≈ −65°**. Por eso rompe las hélices. ⚠️ El valor de −65° no viene en las diapositivas; ahí solo se ve en el diagrama de la Pro (T1 p. 13).

## 2.4 El diagrama de Ramachandran «delata» la clase de proteína

Estos dos diagramas los he calculado con las coordenadas reales del PDB (puntos verdes = Gly):

[[IMG img/emm01/f_rama_mb.jpg 48%]] [[IMG img/emm01/f_rama_gfp.jpg 48%]]

- **Mioglobina** (todo hélices): casi todos los puntos están en la **zona α**.
- **GFP** (todo láminas): casi todos están en la **zona β**.
- Los puntos verdes de la derecha (φ > 0) son **glicinas**.

💡 **Para rayos X (Tema 6):** una estructura bien hecha tiene **casi todos sus residuos en zonas permitidas**. Si hay residuos que no son Gly en zonas prohibidas, el modelo tiene errores. El diagrama de Ramachandran se usa para **validar** estructuras.

<div class="newpage"></div>

# 3. Estructura secundaria

Cuando varios residuos seguidos tienen φ y ψ parecidos, los planos peptídicos forman un **patrón que se repite**: eso es la **estructura secundaria** (T1 p. 14). Lo que la mantiene son los **puentes de hidrógeno** entre el **C=O** de un enlace peptídico y el **N–H** de otro.

## 3.1 La hélice α

[[IMG img/emm01/d33.jpg 49%]] [[IMG img/emm01/d34.jpg 49%]]

<p class="cap">T1 p. 17: hélices α, 3₁₀ y π, y la tabla de sus parámetros.</p>

| Dato | Hélice α | Para que te acuerdes |
|---|---|---|
| Residuos por vuelta | **3,6** | «3 y pico» |
| Elevación por residuo | **0,15 nm** (1,5 Å) | Paso de vuelta = 3,6 × 0,15 = 0,54 nm |
| Puente de H | **C=O del residuo i con N–H del i+4** | Cada residuo «agarra» al que está 4 más allá |
| Sentido | **Dextrógira** | Gira como un tornillo normal |
| Cadenas laterales | Apuntan **hacia fuera** | El interior lo llena el esqueleto |
| Dipolo | Extremo N **+**, extremo C **−** | Todos los C=O apuntan hacia el mismo lado |

**Hélices raras** (misma tabla): la **3₁₀** (3 residuos por vuelta, puente i→i+3, más estrecha) y la **π** (4,4 residuos por vuelta, i→i+5, más ancha). Suelen ser tramos cortos.

**Hélice anfipática:** una cara tiene residuos **apolares** y la contraria **polares**. Así, la cara apolar se apoya en el interior de la proteína o en la membrana (T1 p. 18).

[[IMG img/emm01/d36.jpg 55%]]

## 3.2 La hélice de poliprolina II (PPII)

Es una hélice **levógira**, muy estirada, de **3 residuos por vuelta** y **sin puentes de H internos** (T1 p. 19). Abunda en lazos y en las **proteínas desordenadas (IDPs)**. Tres hélices PPII enrolladas forman el **colágeno** (apartado 10).

## 3.3 Las láminas β

Una **hebra β** es un tramo de cadena casi estirado. Una sola hebra no es estable: necesita **otra hebra al lado** para formar puentes de H entre ellas. Varias hebras juntas forman una **lámina β** (T1 p. 22).

[[IMG img/emm01/d43.jpg 49%]] [[IMG img/emm01/d44.jpg 49%]]

<p class="cap">T1 p. 22: láminas paralelas y antiparalelas, y la lámina β, que se suele combar.</p>

- **Antiparalela:** las hebras vecinas van en **sentido contrario** (↑↓↑↓). Los puentes de H están rectos y son más estables. Es la más común.
- **Paralela:** las hebras van en el **mismo sentido** (↑↑↑). Para pasar del final de una al principio de la siguiente hace falta un **conector largo**, que suele ser una hélice (motivo β-α-β, apartado 4).
- **Las láminas no son planas:** están **torcidas** (T1 p. 22).
- En los dibujos, las hebras son **flechas** que apuntan del N al C.

## 3.4 Giros y lazos

Los **giros** cambian bruscamente la dirección de la cadena (T1 p. 23–24):

- **giro β:** 4 residuos, con puente de H entre el O del residuo i y el N del i+3. Abundan **Pro y Gly** (en el tipo II, la posición i+2 es siempre **Gly**). Son el **25 %** de los residuos;
- **giro γ:** 3 residuos (puente i→i+2);
- **giro α:** 5 residuos (puente i→i+4).

Los **lazos** son tramos sin patrón fijo, normalmente en la superficie.

<div class="newpage"></div>

# 4. Motivos (estructura supersecundaria) y diagramas topológicos

## 4.1 Cómo se dibuja una proteína

Hay tres formas de dibujar la misma proteína (T1 p. 25, con la plastocianina):

[[IMG img/emm01/d50.jpg 70%]]

- **cadena principal:** todos los átomos. No se entiende nada;
- **diagrama de Richardson** (dibujo de cintas): hélices como **espirales** y hebras como **flechas**. Es el que usan casi todas las figuras de los exámenes;
- **diagrama topológico:** un esquema plano con **flechas o triángulos (hebras) y cilindros o círculos (hélices)**, unidos en el orden de la secuencia. Sirve para ver **en qué orden se conectan** los elementos.

## 4.2 Los motivos

Un **motivo** es una combinación sencilla de 2–4 elementos de estructura secundaria que aparece en muchas proteínas (T1 p. 26). Son las **piezas de Lego** con las que se construyen los plegamientos.

### Hélice-giro-hélice (HTH)

Dos hélices unidas por un giro corto (T1 p. 26). Aparece en proteínas que **unen Ca²⁺** (el lazo tiene Asp y Glu, que agarran el calcio, y una Gly en la posición 6 para permitir el giro; ⚠️ se llama «mano EF», nombre que no viene en las diapositivas) y en las que **unen DNA** (Tema 14: la segunda hélice entra en el surco mayor).

[[IMG img/emm01/d52.jpg 55%]]

### Horquilla β (*hairpin*)

**Dos hebras antiparalelas seguidas, unidas por un giro corto** (T1 p. 29). Es el motivo más sencillo.

[[IMG img/emm01/m_hairpin.jpg 30%]] [[IMG img/emm01/d58.jpg 49%]]

<p class="cap">Izquierda: horquilla β real (residuos 1–17 de la ubiquitina). Derecha: T1 p. 29.</p>

### β-α-β

**Dos hebras paralelas de la misma lámina, conectadas por una hélice α** que pasa por encima (T1 p. 30). Es la forma de unir dos hebras paralelas: hace falta un conector largo que «vuelva atrás». La hélice se apoya sobre la lámina por **efecto hidrofóbico**. ⚠️ El cruce es casi siempre **dextrógiro** (esto no viene escrito en la diapositiva).

[[IMG img/emm01/m_bab.jpg 33%]] [[IMG img/emm01/d59.jpg 49%]]

<p class="cap">Izquierda: β-α-β real (residuos 1–40 de la flavodoxina). Derecha: T1 p. 30.</p>

**Así se dibuja en el examen** (lo pidieron en 2024):

[[IMG img/emm01/f_bab.jpg 70%]]

### Greca (*greek key*)

**Cuatro hebras antiparalelas.** Las tres primeras van seguidas, una al lado de otra, y la **cuarta vuelve y se coloca junto a la primera** (T1 p. 30). Se llama así por el dibujo de las cerámicas griegas.

### *Jelly roll* (brazo de gitano)

**Ocho hebras antiparalelas en dos láminas** (T1 p. 31). Imagina una horquilla muy larga (hebras 1-2-3-4 emparejadas con 8-7-6-5) que **se enrolla sobre sí misma** como un brazo de gitano. Al final quedan **dos láminas enfrentadas** (un **sándwich β**).

[[IMG img/emm01/d60.jpg 49%]] [[IMG img/emm01/d61.jpg 49%]]

<p class="cap">T1 p. 30–31: greca y jelly roll.</p>

### Diagramas topológicos de los tres motivos de hebras

[[IMG img/emm01/f_topo.jpg 100%]]

<p class="cap">Dibujo propio. Los números son el orden en la secuencia; las líneas grises, los lazos que las unen.</p>

**Cómo se leen:**

- **meandro:** cada hebra se une a su vecina (1-2-3-4), con horquillas seguidas;
- **greca:** el lazo largo de arriba lleva la hebra 4 al lado de la 1;
- **jelly roll:** los lazos se meten unos dentro de otros. Las hebras 1-8-3-6 forman una lámina y la 5-4-7-2 la otra.

<div class="newpage"></div>

# 5. Clasificación de las estructuras

## 5.1 Dominios

Un **dominio** es un trozo de la cadena que **se pliega por su cuenta**, con su propio núcleo hidrofóbico. Suelen tener entre 50 y 250 residuos. Una proteína grande suele tener varios dominios. Por ejemplo, la **transferrina** tiene **2 lóbulos y cada uno tiene 2 subdominios**.

## 5.2 Las cuatro clases (Chothia y Levitt)

Se clasifican los **dominios** según su estructura secundaria (T1 p. 32):

| Clase | Qué tiene | Cómo reconocerla | Ejemplos |
|---|---|---|---|
| **α** | Solo hélices | Todo rojo | Mioglobina, citocromo b562, bacteriorrodopsina |
| **β** | Solo láminas (casi siempre antiparalelas) | Todo azul | GFP, inmunoglobulinas, *jelly roll*, propulsores |
| **α/β** | Hélices y hebras **alternadas** en la secuencia (β-α-β-α…), láminas **paralelas** | Lámina central rodeada de hélices | Barril TIM, flavodoxina, LDH, herradura |
| **α+β** | Hélices y hebras **en zonas separadas** de la secuencia, láminas **antiparalelas** | Una zona roja y otra azul, separadas | Lisozima, ubiquitina, IL-8 |

[[IMG img/emm01/d63.jpg 49%]] [[IMG img/emm01/d64.jpg 49%]]

<p class="cap">T1 p. 32: clasificación de Chothia y Levitt, y CATH.</p>

**La diferencia entre α/β y α+β** es la que más se confunde. Las dos tienen hélices y hebras, pero:

- en **α/β**, la cadena **va y viene** entre hebra y hélice (β-α-β-α…). Las hebras son **paralelas** y las hélices **las rodean**;
- en **α+β**, primero van unas y luego otras: hay una **parte α** y una **parte β**, y las hebras suelen ser **antiparalelas** (T1 p. 39).

## 5.3 CATH y SCOP

Son las **bases de datos** que clasifican todos los dominios del PDB (T1 p. 32–33). **CATH** tiene cuatro niveles, uno por letra:

| Nivel | Qué mira | Ejemplo con el barril TIM |
|---|---|---|
| **C**lase | Estructura secundaria | α/β |
| **A**rquitectura | Forma global, sin mirar el orden de conexión | Barril α/β |
| **T**opología | Forma + orden de conexión de los elementos | Barril TIM |
| **H**omología | Parentesco evolutivo | Superfamilia de la triosa fosfato isomerasa |

**SCOP** hace lo mismo con otros nombres (clase, *fold*, superfamilia, familia).

<div class="newpage"></div>

# 6. Proteínas <span style="text-transform:none">α</span>

Solo tienen hélices (T1 p. 33–34).

## 6.1 Haces (fardos) de hélices

Varias hélices **antiparalelas** con los ejes **casi paralelos**, empaquetadas como un manojo de lápices. El ejemplo del profesor es el **citocromo b562**: un **haz de 4 hélices** con un hemo.

[[IMG img/emm01/t_b562.jpg 30%]] [[IMG img/emm01/d67.jpg 49%]]

<p class="cap">Izquierda: citocromo b562 (PDB 256B). Derecha: T1 p. 34.</p>

**Cómo encajan dos hélices:**

- **botón-ojal** (*knobs into holes*): las cadenas laterales de una hélice (botones) entran en los huecos de la otra (ojales). El ángulo entre hélices es de unos **20°**;
- **crestas-ranuras** (*ridges into grooves*): las filas de cadenas laterales de una encajan en los surcos de la otra, con ángulos de ~20° o ~50°.

## 6.2 Superhélices (*coiled coils*)

Dos o más hélices **enrolladas una sobre otra**, como una cuerda (T1 p. 28). Necesitan una **secuencia periódica**: la **héptada «abcdefg»**, con residuos hidrofóbicos en **a y d** (Leu en d, Val/Ile en a). Esos residuos forman una «cremallera» hidrofóbica entre las dos hélices.

Ejemplos: la **cremallera de leucinas** (GCN4) y la **queratina** (T1 p. 41).

[[IMG img/emm01/t_cc.jpg 26%]] [[IMG img/emm01/d55.jpg 49%]]

<p class="cap">Izquierda: cremallera de leucinas de GCN4 (PDB 2ZTA), dos hélices de colores distintos. Derecha: T1 p. 28.</p>

**Cómo reconocer un *coiled coil*:** es **muy alargado**, está formado por **2–3 hélices larguísimas enrolladas** y no tiene un núcleo globular.

## 6.3 Globinas

**Aspecto esférico** (T1 p. 34). Son **8 hélices (A–H)** unidas por lazos de longitud variable, con un **hemo** encajado en un bolsillo. Las hélices que van seguidas en la secuencia **no quedan al lado** en la estructura.

[[IMG img/emm01/t_mb.jpg 45%]] [[IMG img/emm01/d68.jpg 49%]]

<p class="cap">Izquierda: mioglobina (PDB 1A6M) con el hemo en barras. Derecha: T1 p. 34.</p>

**Cómo reconocerla:** es una bola **toda roja**, con hélices que se cruzan en distintos ángulos (no paralelas como en un haz) y un **grupo hemo**.

<div class="newpage"></div>

# 7. Proteínas <span style="text-transform:none">α</span>/<span style="text-transform:none">β</span>

Hélices y hebras alternadas, con **láminas paralelas** (T1 p. 35–36). Son **las más abundantes** en las enzimas.

## 7.1 Barril α/β o barril TIM

[[IMG img/emm01/t_tim_top.jpg 40%]] [[IMG img/emm01/t_tim_rb.jpg 40%]]

<p class="cap">Triosa fosfato isomerasa (PDB 7TIM) vista desde arriba del barril: izquierda por estructura secundaria y derecha en arcoíris (N azul → C rojo).</p>

Es el plegamiento más famoso (T1 p. 35):

- **8 unidades β-α** seguidas: **8 hebras paralelas** forman un **barril en el centro** y **8 hélices** lo rodean por fuera;
- es grande: **más de 200 residuos**;
- es muy **regular y simétrico**;
- tiene un **núcleo hidrofóbico** y la interfase hoja-hélice es de **Val, Leu, Ile**;
- **el centro activo** está siempre en los **lazos del extremo C de las hebras**, en la «boca» del barril.

[[IMG img/emm01/t_tim_side.jpg 38%]] [[IMG img/emm01/d70.jpg 49%]]

<p class="cap">Izquierda: el mismo barril visto de lado. Derecha: T1 p. 35.</p>

**Cómo reconocerlo:** visto **desde arriba**, es un **anillo de hélices rojas** con un **círculo de hebras azules dentro**, como una rosquilla. En el arcoíris se ve que la cadena **va dando la vuelta** como las agujas del reloj.

## 7.2 Lámina α/β abierta (tipo Rossmann)

**Una lámina central** (no cerrada en barril) con **hélices a los dos lados** (T1 p. 36). Es muy variable: cambia el número de hebras, no tienen por qué estar seguidas y puede haber hebras paralelas y antiparalelas. El **centro activo** está en una **ranura**. Ejemplo del profesor: la **lactato deshidrogenasa**, cuyo dominio de unión al NAD⁺ es un plegamiento de Rossmann. Otro ejemplo es la **flavodoxina**.

[[IMG img/emm01/t_ldh.jpg 36%]] [[IMG img/emm01/d71.jpg 49%]]

<p class="cap">Izquierda: dominio de unión a NAD de la lactato deshidrogenasa (PDB 1PZG, residuos 20–165). Derecha: T1 p. 36.</p>

**Cómo reconocerla:** es un **«sándwich» rojo-azul-rojo**: una lámina azul en medio, vista de canto o de frente, con hélices rojas **por delante y por detrás**.

## 7.3 Herradura (repeticiones ricas en leucina, LRR)

Unidades **β-lazo-α** repetidas muchas veces (T1 p. 36):

- las **hebras** forman una **lámina paralela curvada** por la **cara interna**;
- las **hélices** quedan todas en la **cara externa**;
- las **leucinas** forman el núcleo hidrofóbico entre la lámina y las hélices.

Ejemplo: el **inhibidor de ribonucleasa**.

[[IMG img/emm01/t_lrr.jpg 45%]] [[IMG img/emm01/d72.jpg 49%]]

<p class="cap">Izquierda: inhibidor de ribonucleasa (PDB 1A4Y). Derecha: T1 p. 36.</p>

**Cómo reconocerla:** tiene **forma de herradura o de «C»**, con hebras **azules por dentro** y hélices **rojas por fuera**. Es inconfundible.

<div class="newpage"></div>

# 8. Proteínas <span style="text-transform:none">β</span>

Solo láminas, sobre todo **antiparalelas**, porque se unen por horquillas y **no necesitan grandes lazos** (T1 p. 37).

## 8.1 Barriles β

Una lámina **antiparalela** que **se cierra sobre sí misma** formando un cilindro. Se construye con **horquillas β adyacentes**. Los residuos **hidrófilos e hidrófobos se alternan**, porque en una hebra las cadenas laterales apuntan una hacia dentro y otra hacia fuera (T1 p. 37).

Ejemplo: la **GFP** (proteína verde fluorescente) es un barril de **11 hebras** con una hélice que pasa **por dentro** y lleva el cromóforo.

[[IMG img/emm01/t_gfp.jpg 36%]] [[IMG img/emm01/t_gfp_top.jpg 36%]]

<p class="cap">GFP (PDB 1EMA) de lado y desde arriba.</p>

**Cómo reconocerlo:** de lado es una **«lata» de hebras azules casi paralelas al eje**; desde arriba es un **anillo de hebras azules**. **No hay hélices rodeándolo**: esa es la diferencia con el barril TIM.

## 8.2 Propulsores β (*up-down*)

**Láminas de 4 hebras** antiparalelas (las **palas**), unidas por lazos largos, colocadas **en círculo** alrededor de un eje central (T1 p. 38). Suelen tener **4 a 8 palas**. El ejemplo del profesor es la **neuraminidasa (sialidasa)**, con 6 palas.

[[IMG img/emm01/t_neu.jpg 40%]] [[IMG img/emm01/t_neu_rb.jpg 40%]]

<p class="cap">Sialidasa (PDB 1EUR) vista desde el eje del propulsor. En el arcoíris se ve que cada pala es un tramo seguido de la secuencia.</p>

[[IMG img/emm01/d75.jpg 60%]]

**Cómo reconocerlo:** visto de frente, es un **«molinillo» o una flor** de 4–8 pétalos de hebras azules, con un **agujero o canal en el centro**.

## 8.3 Grecas: sándwiches β

Dos láminas antiparalelas enfrentadas, con conexiones de tipo **greca**. Son estructuras **quirales**: la greca siempre gira hacia el mismo lado (T1 p. 37–38). Ejemplos:

- la **γ-cristalina** del cristalino: dos dominios, cada uno con dos grecas (T1 p. 38);
- la **plastocianina** (T1 p. 25);
- los **dominios de inmunoglobulina**.

[[IMG img/emm01/t_cry.jpg 44%]] [[IMG img/emm01/d76.jpg 49%]]

<p class="cap">Izquierda: γ-cristalina (PDB 1ELP), dos dominios. Derecha: T1 p. 38.</p>

## 8.4 *Jelly roll*

También es un **sándwich β** de dos láminas, pero las 8 hebras están conectadas como en el brazo de gitano (apartado 4). Ejemplos: el **TNF-α**, las proteínas de la cápside de muchos **virus**, la concanavalina A y la proteína YPM de la diapositiva (T1 p. 31).

[[IMG img/emm01/t_tnf.jpg 30%]] [[IMG img/emm01/t_tnf_rb.jpg 30%]]

<p class="cap">Monómero de TNF-α (PDB 1TNF). En el arcoíris se ve que las hebras que quedan juntas no son seguidas en la secuencia.</p>

**Greca o *jelly roll*?** Las dos son sándwiches β. **En el examen, con una imagen 3D sin colores por secuencia, basta con decir «sándwich β (tipo greca / *jelly roll*)»** y explicar por qué. Para distinguirlas hay que seguir la cadena (arcoíris o diagrama topológico):

- *jelly roll*: **8 hebras**, con lazos que **cruzan de una lámina a la otra** por los dos extremos;
- greca: grupos de **4 hebras** en los que la última vuelve junto a la primera.

## 8.5 Hélice β paralela

Las hebras **no forman una lámina plana**, sino que la cadena **da vueltas como un muelle**: en cada vuelta pone 2 o 3 hebras cortas. Las vueltas se apilan y forman **láminas paralelas** a lo largo del eje (T1 p. 39). Ejemplo: la **pectato liasa**.

[[IMG img/emm01/t_pel.jpg 32%]] [[IMG img/emm01/d77.jpg 49%]]

<p class="cap">Izquierda: pectato liasa C (PDB 1AIR). Derecha: T1 p. 39.</p>

**Cómo reconocerla:** es un **prisma alargado** con **muchas hebras cortas apiladas como los escalones de una escalera de caracol**, todas perpendiculares al eje largo.

<div class="newpage"></div>

# 9. Proteínas <span style="text-transform:none">α</span>+<span style="text-transform:none">β</span> y proteínas pequeñas

## 9.1 α+β

Las hélices y las hebras están **separadas en la secuencia**, no alternadas, y las láminas suelen ser **antiparalelas** (T1 p. 39). Ejemplos: la **interleucina 8** (una lámina de 3 hebras con una hélice C-terminal encima), la **lisozima** y la **ubiquitina**.

[[IMG img/emm01/t_lyz.jpg 38%]] [[IMG img/emm01/d78.jpg 49%]]

<p class="cap">Izquierda: lisozima de huevo (PDB 1LYZ): una zona de hélices (roja) y otra de lámina antiparalela (azul). Derecha: T1 p. 39, IL-8.</p>

## 9.2 Proteínas pequeñas

Tienen **menos de 60 aminoácidos**, **poca estructura secundaria** y se mantienen gracias a **puentes disulfuro** o a **cationes unidos** (T1 p. 40). Como son tan pequeñas, **no tienen un núcleo hidrofóbico suficiente** para estabilizarse solas.

[[IMG img/emm01/t_crn.jpg 38%]] [[IMG img/emm01/d79.jpg 49%]]

<p class="cap">Izquierda: crambina (PDB 1CRN, 46 aa) con sus 6 Cys (3 puentes disulfuro) en naranja. Derecha: T1 p. 40, α-bungarotoxina.</p>

⚠️ La α-bungarotoxina de la diapositiva tiene **74 aminoácidos**, algo más de 60, pero sirve de ejemplo porque tiene **5 puentes disulfuro** y muy poca estructura.

**Cómo reconocerlas:** son **muy pequeñas**, con mucho lazo gris y pocas hebras o hélices cortas. Si en la imagen se ven **Cys unidas en barras**, son los disulfuros.

<div class="newpage"></div>

# 10. Proteínas fibrosas, de membrana y desordenadas

## 10.1 Fibrosas

Son **alargadas**, tienen **función estructural**, una **composición de aminoácidos peculiar** y **cristalizan mal** (T1 p. 41).

| Proteína | Estructura | Secuencia típica | Propiedad |
|---|---|---|---|
| **α-queratina** (pelo, uñas) | **Superhélice** de hélices α + **puentes disulfuro** entre cadenas | Héptadas con Leu/Ile en a y d | Dura e insoluble |
| **Fibroína** (seda) | **Láminas β** apiladas | **Gly-Ser-Gly-Ala-Gly-Ala**: una cara de Gly y otra de Ala/Ser | Blanda y flexible |
| **Colágeno** (tendones, hueso) | **Triple hélice** de 3 hélices **PPII** enrolladas | **(Gly-X-Y)ₙ**, con X e Y = Pro o **hidroxiprolina** | No se estira |

**¿Por qué hay una Gly cada 3 residuos en el colágeno?** Porque es la que queda **en el centro de la triple hélice**, donde solo cabe un H. Las tres cadenas se unen por puentes de H **(Gly)N–H···O=C(X)** (T1 p. 20).

[[IMG img/emm01/t_col.jpg 18%]] [[IMG img/emm01/d39.jpg 49%]]

<p class="cap">Izquierda: péptido de colágeno (PDB 1BKV), tres cadenas. Derecha: T1 p. 20.</p>

## 10.2 Proteínas de membrana

En la membrana, el interior de la bicapa es **hidrofóbico** y **no hay agua** para hacer puentes de H. Por eso, **todos los grupos N–H y C=O del esqueleto tienen que estar emparejados entre sí**. Solo hay dos formas de conseguirlo (T1 p. 43):

| Tipo | Cómo es | Ejemplo |
|---|---|---|
| **Haces de hélices α** | Hélices transmembrana de **~20 residuos hidrofóbicos** (lo justo para cruzar la bicapa) | Bacteriorrodopsina (7 hélices) |
| **Barriles β** | Barril de hebras antiparalelas con la **cara exterior hidrofóbica** (hacia los lípidos) y el **interior hidrofílico** (un poro) | Porinas de la membrana externa de bacterias |

[[IMG img/emm01/t_br.jpg 26%]] [[IMG img/emm01/t_porin.jpg 32%]]

<p class="cap">Bacteriorrodopsina (PDB 1C3W) y porina OmpF (PDB 2OMF).</p>

Las hélices de membrana suelen empaquetarse mediante **motivos GxxxG**, en los que dos Gly permiten que las hélices se acerquen mucho (T1 p. 29 y 43).

## 10.3 Proteínas intrínsecamente desordenadas (IDPs)

**No tienen una estructura fija**: son un conjunto de conformaciones que cambian todo el rato (T1 p. 45).

- Tienen **secuencias de baja complejidad**, ricas en **Gln, Ser, Pro, Gly y Ala**, y pobres en residuos hidrofóbicos.
- Tienden a formar **PPII**.
- Muchas **se pliegan al unirse a su diana**.

[[IMG img/emm01/d89.jpg 49%]] [[IMG img/emm01/d90.jpg 49%]]

<p class="cap">T1 p. 45: proteína Tau y distintos grados de desorden.</p>

💡 **Sale en los exámenes:** la **protimosina α** es una IDP. Así se reconoce una IDP con las técnicas de los otros temas:

| Técnica | Qué se ve si es una IDP |
|---|---|
| CD | Mínimo hacia **200 nm** |
| HSQC | Picos **amontonados** entre 7,5 y 8,5 ppm de ¹H |
| NOE heteronuclear | Bajo o negativo |
| SAXS (Kratky) | Una curva que **no baja** |

<div class="newpage"></div>

# 11. Chuleta: cómo identificar una estructura en 3D

## Paso 1: ¿qué colores hay?

| Lo que ves | Clase |
|---|---|
| Todo rojo (hélices) | **α** → paso 2A |
| Todo azul (hebras) | **β** → paso 2B |
| Una lámina azul **rodeada** de hélices rojas, alternadas | **α/β** → paso 2C |
| Una zona roja **separada** de una zona azul | **α+β** |
| Casi todo gris, muy pequeña, con Cys en barras | **Proteína pequeña** (disulfuros) |

## Paso 2: ¿qué forma tiene?

**2A. Proteínas α:**

| Forma | Plegamiento |
|---|---|
| 4 hélices paralelas en un manojo | **Haz de 4 hélices** (citocromo b562) |
| 2–3 hélices larguísimas enrolladas | **Superhélice / *coiled coil*** (cremallera de leucinas, queratina) |
| Bola de ~8 hélices cruzadas con un **hemo** | **Globina** (mioglobina, hemoglobina) |
| 7 hélices largas paralelas, de ~20 residuos | **Proteína de membrana α** (bacteriorrodopsina) |

**2B. Proteínas β:**

| Forma | Plegamiento |
|---|---|
| Lata o anillo de hebras, **sin hélices alrededor** | **Barril β** (GFP; si es enorme y está en membrana: **porina**) |
| Molinillo de 4–8 palas con un agujero central | **Propulsor β** |
| Dos láminas enfrentadas (sándwich) | **Greca** o ***jelly roll*** (inmunoglobulina, cristalina, TNF, virus) |
| Prisma largo con hebras cortas como escalones | **Hélice β** (pectato liasa) |
| Una cadena alargada y fina, sin estructura | **Colágeno** (si son 3 cadenas trenzadas) o **IDP** |

**2C. Proteínas α/β:**

| Forma | Plegamiento |
|---|---|
| Rosquilla: anillo de hélices con un barril de hebras dentro | **Barril TIM** |
| Sándwich hélices-lámina-hélices | **Lámina abierta / Rossmann** (LDH, flavodoxina) |
| Herradura con hebras dentro y hélices fuera | **Herradura LRR** (inhibidor de ribonucleasa) |

## Paso 3: los detalles que dan puntos

Además de nombrar el plegamiento, el profesor quiere que **describas lo que ves**:

1. **¿Una o varias cadenas?** Si hay varios colores de cadena, es un **oligómero** (dímero, trímero…).
2. **¿Cuántos dominios?** Busca **zonas compactas separadas** por una «bisagra» o un conector.
3. **¿Clase de cada dominio?**
4. **¿Hay cofactores?** Hemo, metales (esferas), flavina… y **para qué sirven**.
5. **¿Qué residuos señalan?** Por ejemplo, Trp para fluorescencia o His/Cys para metales. **Relaciónalo con la técnica** de la pregunta.

<div class="newpage"></div>

# 12. Ejercicios de examen resueltos

#### Tipo A · Describir una estructura del PDB

##### EX-1 · Enero 2026, pregunta 1.1 (0,5 puntos) · Apotransferrina humana (PDB 2HAU)

[[IMG img/emm01/ex_ene26_11.jpg 100%]]

**Cómo se hace:** sigue el paso 3 de la chuleta: oligómero, dominios, clase, cofactores, residuos señalados y relación con la técnica.

**Qué hay en la figura:** una sola cadena con **dos mitades**, el **lóbulo N** y el **lóbulo C**, unidas por un **conector** (*linker*). Cada lóbulo tiene **dos subdominios** (N1 y N2, C1 y C2), y entre ellos queda una **hendidura** donde se uniría el hierro (*Iron Binding Cleft*). Están marcados **8 triptófanos** en naranja.

[[IMG img/emm01/t_2hau_dom.jpg 55%]]

<p class="cap">2HAU coloreada por subdominios (rangos aproximados): N1 en amarillo, N2 en rosa, C1 en lila, C2 en turquesa, conector en gris y Trp en naranja.</p>

> **Respuesta de 10:**
>
> - **Oligomerización:** la apotransferrina es un **monómero**: una sola cadena de unos 680 residuos.
> - **Dominios:** tiene **dos lóbulos** homólogos (N y C) unidos por un conector, y **cada lóbulo tiene dos subdominios** (N1/N2 y C1/C2). En total, **4 dominios estructurales**.
> - **Clase:** cada subdominio es de clase **α/β**: una **lámina β central rodeada de hélices α**, del tipo lámina abierta.
> - **Hierro:** el hierro se une en la **hendidura entre los dos subdominios** de cada lóbulo. En la forma **apo** (sin hierro) la hendidura está **abierta**.
> - **Relación con los experimentos:** la figura señala los **8 Trp** (W8, W128 y W264 en el lóbulo N; W344, W358, W441, W460 y W550 en el C) porque son los **fluoróforos intrínsecos** que se siguen en la **fluorescencia** de la pregunta 1.2. Algunos están cerca de las hendiduras, así que su fluorescencia cambia si los surfactantes alteran el plegamiento o se unen ahí. Como tiene muchas hélices y láminas, el **CD en el UV lejano** también sirve para seguir los cambios de estructura secundaria.

⚠️ Los límites exactos de los subdominios del dibujo son aproximados. En el examen basta con decir que hay 2 lóbulos × 2 subdominios.

#### Tipo B · Dibujar

##### EX-2 · 1.ª convocatoria 2024 · «Dibuje tres aminoácidos»

(Pregunta recordada por una compañera; no tenemos el enunciado exacto.)

**Cómo se hace:** dibuja el **esqueleto común** igual en los tres y cambia solo la cadena lateral. Elige tres de grupos distintos para demostrar que conoces la clasificación.

> **Respuesta de 10** (dibujo y explicación):
>
> - **Esqueleto común:** H₂N–Cα(H)(R)–COOH. Indica que es un **L-aminoácido** y que a pH 7 está como **zwitterión** (NH₃⁺ y COO⁻).
> - **Ser (polar neutro):** R = –CH₂–**OH**.
> - **Asp (ácido):** R = –CH₂–**COO⁻**, con carga negativa a pH 7.
> - **Lys (básico):** R = –(CH₂)₄–**NH₃⁺**, con carga positiva a pH 7.
>
> Puedes copiar los dibujos de la tabla del apartado 1.2.

##### EX-3 · 1.ª convocatoria 2024 · «Dibuje un motivo β-α-β, indicando sus restricciones e interacciones»

> **Respuesta de 10:** el dibujo del apartado 4.2 y estas ideas:
>
> - Hay **dos hebras β paralelas** (flechas en el mismo sentido) **de la misma lámina**, unidas por puentes de H **entre hebras**.
> - Las conecta una **hélice α** que va por **encima de la lámina**, en sentido contrario a las hebras.
> - **Restricción:** dos hebras paralelas no se pueden unir con un giro corto, porque una acaba arriba y la otra empieza abajo. Hace falta un **conector largo** que vuelva, y ese conector es la hélice.
> - **Interacciones:** **puentes de H** entre las dos hebras y **efecto hidrofóbico** entre la cara apolar de la hélice y la lámina (T1 p. 30).
> - El cruce es casi siempre **dextrógiro** ⚠️ (no viene en las diapositivas).
> - Es la unidad básica de las proteínas **α/β** (barril TIM, Rossmann).

#### Tipo C · Reconocer aminoácidos en 3D (los tests de las diapositivas)

##### EX-4 · Diapositiva «TEST 1: Identifique secuencia de aminoácidos» (T1 p. 6)

[[IMG img/emm01/d12.jpg 70%]]

**Cómo se hace:**

1. Sigue el **esqueleto** (la cadena N–Cα–C=O que se repite).
2. En cada Cα, mira **qué cuelga**.
3. Usa la tabla del apartado 1.3.

Las dos vistas son la misma molécula girada 45°: úsalas para ver lo que queda tapado en una.

> **Solución** (la que tiene la diapositiva, oculta en las casillas): **H – G – S – T – G – I – L – V**
>
> - **His**: el anillo de 5 con dos N azules, arriba a la derecha.
> - **Gly**: nada colgando.
> - **Ser**: un CH₂ con un OH.
> - **Thr**: la «Y» con un OH y un CH₃.
> - **Gly**.
> - **Ile**: ramificada en el primer carbono, con un brazo largo.
> - **Leu**: la «Y» un carbono más allá.
> - **Val**: la «Y» pegada al Cα.

##### EX-5 · Diapositiva «Test 2: Identifique aminoácidos» (T1 p. 7)

[[IMG img/emm01/d13.jpg 70%]]

Es el centro activo de una proteína **α** (todo hélices). Hay **dos iones metálicos** (esferas verdes) y un **ácido graso** (en verde) unido.

> **Lo que se puede asegurar** ⚠️ (la diapositiva no trae la solución):
>
> - Los dos **anillos de 5 con dos N** (abajo en el centro y abajo a la izquierda) son **His**, y la de arriba a la izquierda también parece una His. Están **coordinando los metales** con sus N.
> - Las cadenas que acaban en **dos O rojos** y que **apuntan a los metales** son **Asp o Glu** (carboxilatos que se unen al metal). El que hace de puente entre los dos metales es largo, así que probablemente es un **Glu**.
> - El que acaba en **C=O + N–H** (arriba a la derecha) es una **amida: Asn o Gln**.
> - Las ramificadas sin O ni N (abajo a la izquierda y abajo a la derecha) son **Val, Leu o Ile**, que forman el bolsillo hidrofóbico del ácido graso.
>
> **Idea del ejercicio:** los metales se unen a **His, Asp y Glu** (N y O con pares de electrones libres) y los ligandos apolares se meten en bolsillos de **Val, Leu, Ile y Phe**.

<div class="newpage"></div>

# 13. Ejercicios propuestos

Inténtalos antes de mirar las soluciones del apartado 14.

#### Tipo A · ¿Qué aminoácidos son?

Cada imagen es un trozo de **8 residuos** de una proteína real. Escribe la secuencia **empezando por el extremo N** (marcado). Colores: gris C, rojo O, azul N, amarillo S.

##### A1 (fácil)

[[IMG img/emm01/a1.jpg 75%]]

##### A2

[[IMG img/emm01/a2.jpg 75%]]

##### A3

[[IMG img/emm01/a3.jpg 75%]]

##### A4

[[IMG img/emm01/a4.jpg 75%]]

##### A5

[[IMG img/emm01/a5.jpg 75%]]

##### A6 (difícil: hay cadenas que se tapan)

[[IMG img/emm01/a6.jpg 75%]]

<div class="newpage"></div>

#### Tipo B · ¿Qué estructura es?

Para cada imagen di:

1. la **clase** (α, β, α/β, α+β, pequeña, membrana o fibrosa);
2. el **plegamiento** o motivo (barril TIM, *jelly roll*…);
3. **en qué te has fijado** (2 o 3 pistas).

Son proteínas reales del PDB con los colores de siempre (rojo hélice, azul hebra, gris lazo).

<table class="imgs"><tr><td><img src="img/emm01/e01.jpg"><div class="lbl">B1</div></td><td><img src="img/emm01/e02.jpg"><div class="lbl">B2</div></td><td><img src="img/emm01/e03.jpg"><div class="lbl">B3</div></td></tr><tr><td><img src="img/emm01/e04.jpg"><div class="lbl">B4</div></td><td><img src="img/emm01/e05.jpg"><div class="lbl">B5</div></td><td><img src="img/emm01/e06.jpg"><div class="lbl">B6</div></td></tr><tr><td><img src="img/emm01/e07.jpg"><div class="lbl">B7</div></td><td><img src="img/emm01/e08.jpg"><div class="lbl">B8</div></td><td><img src="img/emm01/e09.jpg"><div class="lbl">B9</div></td></tr><tr><td><img src="img/emm01/e10.jpg"><div class="lbl">B10 (barras naranjas = Cys)</div></td><td><img src="img/emm01/e11.jpg"><div class="lbl">B11</div></td><td><img src="img/emm01/e12.jpg"><div class="lbl">B12</div></td></tr><tr><td><img src="img/emm01/e13.jpg"><div class="lbl">B13</div></td><td><img src="img/emm01/e14.jpg"><div class="lbl">B14 (esfera = Cu)</div></td><td><img src="img/emm01/e15.jpg"><div class="lbl">B15</div></td></tr><tr><td><img src="img/emm01/e16.jpg"><div class="lbl">B16</div></td></tr></table>

<div class="newpage"></div>

#### Tipo C · Describe la estructura (estilo Enero 2026, 0,5 puntos)

##### C1 · Dominio PH de CERT (PDB 2RSG)

<div class="enun" markdown="1">
Es el dominio que se estudia con nanodiscos en la **pregunta 2 de Enero 2026** (unión a PI4P por RMN e ITC). Describe su estructura: oligómero o no, número de dominios, clase estructural y plegamiento. ¿Qué técnica usarías para comprobar que está bien plegado antes de los experimentos de unión?
</div>

[[IMG img/emm01/c_cert.jpg 40%]] [[IMG img/emm01/c_cert_rb.jpg 40%]]

##### C2 · TNF-α (PDB 1TNF)

<div class="enun" markdown="1">
La figura muestra la unidad biológica del TNF-α (cada cadena en un color). Describe la estructura: oligomerización, plegamiento de cada monómero y clase. Si quisieras comprobar en disolución el estado de oligomerización, ¿qué técnica del Tema 2 usarías?
</div>

[[IMG img/emm01/c_tnf3.jpg 50%]]

##### C3 · Hemoglobina humana (PDB 4HHB)

<div class="enun" markdown="1">
Describe la estructura (cada cadena en un color, hemos en barras): oligómero, plegamiento de cada cadena, clase y cofactores. ¿Qué técnica espectroscópica usarías para seguir cambios de su estructura secundaria y qué espectro esperas?
</div>

[[IMG img/emm01/c_hb.jpg 50%]]

#### Tipo D · Ramachandran

##### D1

<div class="enun" markdown="1">
Estos son los diagramas de Ramachandran de tres proteínas reales (puntos verdes = Gly). Di de qué clase es cada una (α, β o α/β) y por qué. ¿Por qué casi todos los puntos con φ > 0 son verdes?
</div>

<table class="imgs"><tr><td><img src="img/emm01/f_rama_x1.jpg"></td><td><img src="img/emm01/f_rama_x2.jpg"></td><td><img src="img/emm01/f_rama_x3.jpg"></td></tr></table>

#### Tipo E · Preguntas cortas

##### E1

<div class="enun" markdown="1">
¿Por qué el enlace peptídico es plano? ¿Qué configuración tiene casi siempre y cuándo aparece la otra? Pon el ejemplo de la diapositiva.
</div>

##### E2

<div class="enun" markdown="1">
Explica la diferencia entre una proteína α/β y una α+β. Pon un ejemplo de cada una.
</div>

##### E3

<div class="enun" markdown="1">
Dibuja el diagrama topológico de una greca y el de un *jelly roll*.
</div>

##### E4

<div class="enun" markdown="1">
En la estructura de rayos X de una proteína, un residuo tiene φ = +60° y ψ = +40°. ¿Qué aminoácido esperas que sea? Si fuera una Val, ¿qué pensarías del modelo?
</div>

##### E5

<div class="enun" markdown="1">
Esta secuencia forma parte de una proteína fibrosa: ···LEEKVKALEEKVKALEEKV··· (la L se repite cada 7 residuos). ¿Qué estructura forma y por qué? ¿Qué posiciones de la héptada ocupan las Leu?
</div>

##### E6

<div class="enun" markdown="1">
La fibroína de la seda tiene la secuencia (Gly-Ser-Gly-Ala-Gly-Ala)ₙ y el colágeno (Gly-Pro-Hyp)ₙ. Explica qué estructura forma cada una y por qué necesitan tanta Gly.
</div>

##### E7

<div class="enun" markdown="1">
Una proteína de 50 aminoácidos casi sin hélices ni láminas es estable a 90 °C. Al tratarla con DTT (que reduce los disulfuros) se despliega. Explica qué tipo de proteína es y por qué.
</div>

##### E8

<div class="enun" markdown="1">
Una proteína de membrana tiene un único tramo de 21 residuos seguidos muy hidrofóbicos. ¿Qué estructura secundaria forma en la membrana? ¿Por qué no podría ser una sola hebra β?
</div>

<div class="newpage"></div>

# 14. Soluciones de los ejercicios propuestos

#### Tipo A

| Ej. | Secuencia (N → C) | Proteína | Pistas |
|---|---|---|---|
| **A1** | **M Q I F V K T L** | Ubiquitina 1–8 (1UBQ) | El S amarillo **en medio** de la primera cadena es Met. El hexágono sin OH es Phe. Larga con un N al final, Lys. Una «Y» con un OH, Thr. |
| **A2** | **Y V Q E R T I F** | GFP 92–99 (1EMA) | El hexágono con OH es Tyr. La que acaba en tres N es Arg. Dos O, Glu; N + O, Gln. |
| **A3** | **K P W Y E P I Y** | TNF-α 112–119 (1TNF) | Dos anillos pegados con N, Trp. El anillo que se cierra sobre el esqueleto (dos veces) es Pro. |
| **A4** | **T A H I I Y N S** | Concanavalina A 49–56 (3CNA) | El anillo de 5 con 2 N es His. Las dos «ramificadas en el primer C» son Ile. N + O cortos, Asn. CH₂–OH, Ser. |
| **A5** | **K L T L K F I C** | GFP 41–48 (1EMA) | Termina en un **S amarillo al final** de una cadena corta: Cys. |
| **A6** | **V Q L A D H Y Q** | GFP 176–183 (1EMA) | Dos O cortos, Asp; anillo de 5 con 2 N, His; un solo CH₃, Ala. |

#### Tipo B

| Ej. | Clase | Plegamiento | Pistas |
|---|---|---|---|
| **B1** | α/β | **Barril TIM** (triosa fosfato isomerasa, 7TIM, vista oblicua) | Hebras azules en círculo en el centro, rodeadas de un anillo de hélices rojas. |
| **B2** | β | **Barril β** (*up-down*, 8 hebras): proteína de unión a retinol (1RBP), una lipocalina | Lata de hebras antiparalelas con una hélice corta pegada por fuera. El barril no está rodeado de hélices. |
| **B3** | α | **Globina** (cadena α de la hemoglobina, 4HHB) | Bola toda roja de hélices cruzadas. |
| **B4** | β | **Sándwich β, tipo *jelly roll*** (concanavalina A, 3CNA) | Dos láminas grandes antiparalelas enfrentadas. |
| **B5** | β | **Propulsor β de 7 palas** (subunidad Gβ de la proteína G, 1GP2) | Molinillo de palas de 4 hebras con un canal central. La hélice suelta es el extremo N. |
| **B6** | β | **Hélice β paralela** (pectato liasa C, 1AIR) | Prisma largo con muchas hebras cortas apiladas como escalones. |
| **B7** | α/β | **Lámina α/β abierta**, tipo flavodoxina, con su FMN en barras (1FLV) | Lámina central con hélices a los dos lados. |
| **B8** | β | **Sándwich β tipo greca**: dominio de inmunoglobulina (cadena ligera REI, 1REI) | Dos láminas antiparalelas enfrentadas, sin hélices. |
| **B9** | α+β | **Ubiquitina** (1UBQ, plegamiento *β-grasp*) | Una lámina mixta que abraza una hélice. Hélice y lámina están en zonas distintas de la secuencia. |
| **B10** | Pequeña | **BPTI** (inhibidor de tripsina, 58 aa, 5PTI) | Muy pequeña, con mucho lazo y **3 puentes disulfuro** (barras naranjas). |
| **B11** | Membrana β | **Porina** (OmpF, 2OMF): barril de 16 hebras | Barril β enorme, de muchas hebras. |
| **B12** | α | **Haz de 4 hélices** (citocromo b562, 256B) | Cuatro hélices paralelas en un manojo. |
| **B13** | β | **Barril β de 11 hebras** (GFP, 1EMA) | Lata de hebras con una hélice **dentro** del barril. |
| **B14** | β | **Sándwich β tipo greca: plastocianina** (cupredoxina, 1PLC), con su Cu | Dos láminas enfrentadas con un ion Cu en un extremo. Es el ejemplo del profesor (T1 p. 11 y 25). |
| **B15** | Membrana α | **Haz de 7 hélices transmembrana** (bacteriorrodopsina, 1C3W) | Siete hélices largas, paralelas, de unos 20 residuos. |
| **B16** | α+β | **Interleucina 8** (3IL8) | Lámina de 3 hebras antiparalelas con una hélice C-terminal encima. |

#### Tipo C

> **C1 · Dominio PH de CERT:**
>
> - Es un **monómero** de **un solo dominio** (~120 residuos).
> - **Clase β:** un **sándwich β de 7 hebras antiparalelas** en dos láminas casi perpendiculares que forman una especie de barril abierto. Un extremo está **tapado por una hélice α C-terminal**. Ese es el plegamiento PH (homología de plecstrina).
> - Los lazos del extremo abierto (en el arcoíris, los de arriba) forman el **bolsillo básico** donde se une el PI4P.
> - **Para comprobar que está plegado:** un **¹H-¹⁵N HSQC con los picos bien dispersos** (Tema 7) o un **CD en el UV lejano** con el mínimo de lámina β hacia **217 nm** (Tema 3).

> **C2 · TNF-α:**
>
> - Es un **homotrímero**: tres cadenas idénticas.
> - Cada monómero es un **sándwich β de tipo *jelly roll*** (clase **β**), de ~157 residuos.
> - Los tres monómeros se asocian con simetría de orden 3, formando una especie de «campana».
> - **Para el estado de oligomerización en disolución:** **SEC-MALS**, que da la masa absoluta (debería salir ~3 × 17 kDa ≈ 52 kDa), o **DLS** para el tamaño (Tema 2).

> **C3 · Hemoglobina:**
>
> - Es un **heterotetrámero α₂β₂**: cuatro cadenas, dos α y dos β.
> - Cada cadena tiene **plegamiento de globina** (clase **α**, 8 hélices A–H) con un **grupo hemo**, que es donde se une el O₂.
> - **Cambios de estructura secundaria:** **CD en el UV lejano**. Para una proteína toda α se esperan **dos mínimos en 208 y 222 nm** y un máximo hacia 190 nm (Tema 3).

#### Tipo D

> **D1:**
>
> - **X** tiene puntos en la zona **α y en la zona β**, en cantidades parecidas: **α/β**. Es la triosa fosfato isomerasa.
> - **Y** tiene casi todo en la **zona α**: **α**. Es el citocromo b562.
> - **Z** tiene casi todo en la **zona β**: **β**. Es un dominio de inmunoglobulina.
> - Los puntos con φ > 0 son casi todos de **Gly**, porque es el único residuo sin cadena lateral y puede adoptar conformaciones **levógiras** sin chocar.

#### Tipo E

> **E1:** el enlace C–N tiene **carácter parcial de doble enlace por resonancia**, así que no gira y los 6 átomos del grupo amida quedan en un plano. Casi siempre es **trans**, porque así los Cα no chocan. El **cis** aparece con cierta frecuencia **solo cuando el segundo residuo es Pro** (p ≈ 1/4000 en general). Ejemplo: la **plastocianina** de *Synechocystis* (T1 p. 11).

> **E2:**
>
> - **α/β:** hélices y hebras **alternadas** en la secuencia (unidades β-α-β), con láminas **paralelas** rodeadas de hélices. Ejemplo: el **barril TIM**.
> - **α+β:** hélices y hebras **en zonas separadas** de la secuencia, con láminas **antiparalelas**. Ejemplos: la **lisozima** o la **IL-8**.

> **E3:** los diagramas del apartado 4.2.
>
> - **Greca:** 4 flechas antiparalelas en el orden espacial **4-1-2-3**; la hebra 4 vuelve junto a la 1 por un lazo largo.
> - ***Jelly roll*:** 8 flechas en el orden espacial **1-8-3-6 | 5-4-7-2**, con los lazos metidos unos dentro de otros.

> **E4:** φ positivo es la zona de **hélice levógira**, que en la práctica solo ocupa la **Gly** (no tiene cadena lateral que choque). Si fuera una **Val**, que está ramificada en el Cβ, sería una conformación muy desfavorable: probablemente es un **error del modelo** que habría que revisar en el mapa de densidad (Tema 6).

> **E5:** la **Leu cada 7 residuos** es la firma de la **héptada abcdefg**. Forma una **superhélice (*coiled coil*)** de hélices α. Las Leu están en la posición **d**, y la posición **a** (la V en este ejemplo) también es hidrofóbica. Así, **a y d forman una franja hidrofóbica** a lo largo de cada hélice, y dos hélices se enrollan para enterrarla («cremallera de leucinas»). Las E y K de las posiciones e y g pueden formar puentes salinos entre hélices.

> **E6:**
>
> - **Fibroína:** **láminas β** apiladas. En la hebra, las cadenas laterales se alternan arriba y abajo, así que **una cara de la lámina queda toda de Gly y la otra de Ala/Ser**. Las caras de Gly de dos láminas encajan muy juntas (son pequeñas).
> - **Colágeno:** **triple hélice** de tres cadenas PPII. La Gly cada 3 residuos es la que queda **en el centro**, donde solo cabe un H. La Pro y la Hyp dan rigidez y fijan la conformación PPII (T1 p. 20 y 42).

> **E7:** es una **proteína pequeña** (< 60 aa) con **puentes disulfuro**. Al ser tan pequeña, **no tiene núcleo hidrofóbico** suficiente para estabilizarse con interacciones débiles: la mantienen los **enlaces covalentes S–S**. El DTT los reduce y la proteína se despliega (T1 p. 40). Ejemplos: crambina, BPTI y α-bungarotoxina.

> **E8:** forma una **hélice α transmembrana**. Con 21 residuos × 0,15 nm ≈ **3,2 nm**, lo justo para **cruzar la bicapa**. En la hélice, **todos los C=O y N–H del esqueleto están unidos entre sí** (i → i+4), así que no hace falta agua.
>
> Una **hebra β sola** dejaría sus C=O y N–H **sin pareja** dentro de la membrana, donde no hay agua con la que formar puentes de H. Eso es muy desfavorable. Por eso las hebras β solo se usan en membrana cuando forman un **barril** cerrado, como las porinas, donde cada hebra se empareja con sus vecinas.

**Recuento del tema:** 5 ejercicios de examen resueltos (1 de Enero 2026, 2 de 2024 y los 2 tests de las diapositivas) y 34 ejercicios propuestos (6 de aminoácidos, 16 de estructuras, 3 de descripción, 1 de Ramachandran y 8 preguntas cortas).
