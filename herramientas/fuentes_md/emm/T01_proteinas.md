<div class="cab" markdown="1">
<div class="t1">Tema 1 : Proteínas. Estructura</div>
<div class="t2">2º CURSO / PRIMER CUATRIMESTRE</div>
<div class="n">JAVIER FALERO ÁLVAREZ</div>
<div class="g">GRADO EN BIOQUÍMICA · ESTRUCTURA DE MACROMOLÉCULAS</div>
<hr>
</div>

# 0.Cómo usar estos apuntes

Este tema es la base de toda la asignatura. En el examen no sale como una pregunta de técnica, sino de cuatro formas:

- te ponen una **estructura en 3D** y tienes que decir qué es (barril TIM, *jelly roll*, propulsor β…) y de qué clase (α, β, α/β, α+β);
- te piden **describir una proteína del PDB**: si es un oligómero, cuántos dominios tiene y de qué clase son (Enero 2026, pregunta 1.1). **El profesor ha dicho que esta pregunta saldrá en todos los exámenes**: el método está en el apartado 11 (paso 3) y hay 15 ejercicios para practicarla (Tipo C del apartado 13);
- te piden **dibujar** aminoácidos o un motivo β-α-β (1.ª convocatoria de 2024);
- tienes que **reconocer aminoácidos** en un modelo de barras (los dos «Test» de las diapositivas).

Cada cosa está explicada primero con palabras sencillas y, en el mismo párrafo, con los términos que tienes que usar en el examen (**en negrita**). Casi todo el tema sale de tres fenómenos físicos (apartado 1): si los entiendes, el resto se deduce en lugar de memorizarse.

- «(T1 p. 17)» quiere decir página 17 del PDF del Tema 1 del profesor.
- Colores de las estructuras 3D (los de las diapositivas): <span style="color:#e8202a">**rojo = hélice α**</span>, <span style="color:#18b4c8">**azul turquesa = hebra β**</span>, **gris = lazos**. En las imágenes en **arcoíris**, el color va del **azul (extremo N)** al **rojo (extremo C)**, para seguir la cadena.
- ⚠️ marca lo que **no viene en las diapositivas** o algo que conviene comprobar.
- Al final están los **ejercicios de examen resueltos** y los **ejercicios propuestos**, con las soluciones al final. Detrás va un **extra** (apartado 15) con gráficas de los apuntes de compañeros que no salen en las diapositivas, por si el profesor las saca.

# 1.Las tres fuerzas que explican todo el tema

## 1.1 El efecto hidrofóbico

Ya sabes que el aceite y el agua no se mezclan: si echas unas gotas de aceite en agua y agitas, al rato las gotitas se han juntado en una mancha grande. Lo curioso es que **no es que el aceite se atraiga a sí mismo, es el agua la que lo echa**. Las moléculas de agua están todo el rato haciendo y deshaciendo puentes de H entre ellas. Cuando tienen al lado una molécula **apolar**, con la que no pueden hacer puentes de H, se ven obligadas a **ordenarse a su alrededor** formando una especie de «jaula». Ordenarse supone **perder entropía**, y eso es desfavorable. Si las moléculas apolares se juntan, hay **menos superficie apolar en contacto con el agua**, se liberan esas moléculas de agua ordenadas y **la entropía del agua aumenta**. A esto se le llama **efecto hidrofóbico**.

[[IMG img/emm01/f_hidro1.jpg 100%]]

En una proteína ocurre exactamente lo mismo. La cadena tiene residuos **apolares (hidrofóbicos)** y residuos **polares (hidrofílicos)**. Al plegarse, los apolares quedan **enterrados en el interior** formando un **núcleo hidrofóbico**, y los polares y cargados quedan **expuestos al disolvente**, en la superficie. Es la principal fuerza que impulsa el **plegamiento**.

[[IMG img/emm01/f_hidro2.jpg 92%]]

## 1.2 Los puentes de hidrógeno

¿Por qué una cadena lateral es apolar y otra polar? Depende de **cómo se reparten los electrones** en sus enlaces:

[[IMG img/emm01/f_polar.jpg 100%]]

En un enlace **C–H**, los dos átomos atraen a los electrones más o menos igual (tienen una **electronegatividad** parecida), así que el enlace no tiene «polos»: es **apolar** y el agua no tiene con qué interaccionar. El **O** y el **N**, en cambio, atraen mucho los electrones (son muy **electronegativos**). En un enlace **O–H** o **N–H** los electrones se van hacia el O o el N, que queda con una **carga parcial negativa (δ−)**, mientras que el H queda con una **carga parcial positiva (δ+)**. Ese enlace es un **dipolo**, y por eso es **polar**.

Ese H con carga δ+ es atraído por un O o un N de otra molécula que tenga un **par de electrones libre**. Esa atracción es el **puente de hidrógeno**: el grupo que pone el H (N–H, O–H) es el **dador** y el O o N que lo recibe es el **aceptor**. Un puente de H suelto es débil, mucho más que un enlace covalente, pero una proteína tiene cientos, y **todos juntos** dan mucha estabilidad.

Los puentes de H más importantes del tema son los del **esqueleto** (la cadena principal): el **C=O** de un residuo (aceptor) con el **N–H** de otro (dador). De ellos dependen la hélice α y la lámina β (apartado 4).

## 1.3 El impedimento estérico

Cada átomo ocupa un volumen (su **radio de van der Waals**). Si dos átomos se acercan más de lo que permite ese volumen, se repelen con mucha fuerza: dos átomos no pueden estar en el mismo sitio a la vez. Esto se llama **impedimento estérico**.

Parece una tontería, pero explica muchas cosas del tema: por qué la cadena no puede adoptar cualquier forma (diagrama de **Ramachandran**, apartado 3), por qué la **Gly**, que no tiene cadena lateral, es tan flexible, y por qué la **Pro** es tan rígida.

<div class="idea" markdown="1">
**Las tres fuerzas en una diapositiva del profesor (T1 p. 9).** Cada nivel de estructura se mantiene por fuerzas distintas:

- **estructura primaria** (la secuencia): enlaces covalentes;
- **estructura secundaria** (hélices y láminas): **puentes de H** del esqueleto;
- **estructura terciaria** (el plegamiento) y **cuaternaria** (la asociación de varias cadenas): puentes de H, **efecto hidrófobo** y **interacciones electrostáticas** (atracción entre grupos con carga + y −, los **puentes salinos**).
</div>

[[IMG img/emm01/d18.jpg 62%]]

# 2.Los aminoácidos

## 2.1 La estructura general

Todos los aminoácidos tienen una parte común y se diferencian en una sola pieza, como las llaves de un mismo llavero: misma cabeza y distinto paletón. En el centro hay un **carbono α (Cα)** unido a cuatro grupos:

- un **grupo amino** (–NH₂);
- un **grupo carboxilo** (–COOH);
- un **hidrógeno**;
- una **cadena lateral (R)**, que es lo único que cambia de uno a otro.

[[IMG img/emm01/f_calfa.jpg 100%]]

Como el Cα tiene cuatro sustituyentes distintos (salvo en la Gly), es un **carbono quiral**. En las proteínas los aminoácidos son siempre **L-aminoácidos** (T1 p. 3).

Al unirse, el –NH₂ de uno y el –COOH del otro forman el **enlace peptídico** y queda una **cadena principal (esqueleto)** que se repite: N–Cα–C(=O)–N–Cα–C(=O)… Dentro de la proteína a cada aminoácido se le llama **residuo**. **Como el esqueleto es igual en todos, para saber qué residuo es solo hay que mirar la cadena lateral.**

## 2.2 Polares y apolares

Si aplicas el apartado 1.2 a la cadena lateral, la clasificación se deduce sola:

- Si la cadena lateral **solo tiene C e H** (todo gris en 3D), no tiene dipolos y es **apolar o hidrofóbica**. Es el caso de los **alifáticos** (Gly, Ala, Val, Leu, Ile), la **Pro** y la **Phe**. Estos residuos son los que quedan enterrados en el núcleo hidrofóbico.
- Si tiene **O o N con H** (rojo o azul), puede hacer **puentes de H con el agua** y es **polar o hidrofílica**: Ser, Thr, Asn, Gln…
- **El S es un caso intermedio**, porque es poco electronegativo. La **Met** se comporta prácticamente como apolar. El –SH de la **Cys** es algo polar, y por eso el profesor la pone entre las polares con un «WHY?» al lado (T1 p. 5).
- Lo que cuenta es la **proporción**. La **Tyr** tiene un –OH, pero va en un anillo de 6 carbonos, así que en conjunto es bastante hidrofóbica. Con el **Trp** y su N pasa lo mismo.

## 2.3 Los aminoácidos con carga: ácidos y básicos

Algunas cadenas laterales tienen grupos que pueden **ceder o captar un protón (H⁺)**: son grupos **ionizables**. Un grupo **ácido** (–COOH) puede soltar su H⁺ y quedar como **carboxilato (–COO⁻)**, con **carga negativa**. Un grupo **básico** (–NH₂) puede captar un H⁺ y quedar como **–NH₃⁺**, con **carga positiva**.

[[IMG img/emm01/f_ioniza.jpg 92%]]

Que lo hagan o no depende de comparar el **pKa** del grupo con el **pH** del medio. Piensa que el pKa es el pH al que el grupo está «a medias»: la mitad de las moléculas tienen el H⁺ y la otra mitad no. **Si el pH es mayor que el pKa, predomina la forma sin el H⁺ (desprotonada); si es menor, predomina la forma con el H⁺ (protonada).** A pH fisiológico (≈ 7):

[[IMG img/emm01/f_pka.jpg 100%]]

- **Asp y Glu** (pKa ≈ 3,9–4,5, T1 p. 5): como 7 > 4, están **desprotonados (–COO⁻)**. Son los **residuos ácidos** y tienen carga −. Por eso se les llama aspartato y glutamato.
- **Lys y Arg** (pKa ≈ 10,5 y ≈ 12,5 ⚠️; estos dos valores no vienen en las diapositivas): como 7 < pKa, están **protonados**. Son los **residuos básicos** y tienen carga +. La Lys acaba en un grupo **amina** y la Arg en un **guanidinio** (T1 p. 6).
- **His** (pKa del imidazol ≈ **6,5**, T1 p. 7): su pKa está **muy cerca de 7**, así que a pH fisiológico coexisten la forma **protonada (histidinio, +)** y la **neutra**, y basta un pequeño cambio de pH para pasar de una a otra. Por eso la His aparece tanto en los **centros activos**: puede actuar como **dador o aceptor de protones** en la catálisis.

La **Asn** y la **Gln** son el Asp y el Glu con el –OH del carboxilo cambiado por un **–NH₂**, es decir, son sus **amidas**. Una amida no se ioniza, así que son **polares sin carga**. Como solo se diferencian en un átomo, en 3D se confunden mucho con el Asp y el Glu.

## 2.4 La escala de hidrofobicidad: el índice de hidropatía (T1 p. 8)

Esta es la primera gráfica del tema. Vamos a leerla paso a paso.

[[IMG img/emm01/d15.jpg 70%]]

**El experimento.** Se pone cada aminoácido en un sistema de dos fases, agua y un disolvente orgánico (octanol en la gráfica de la derecha), y se deja que se reparta. Un aminoácido hidrofóbico se irá sobre todo al octanol y uno polar se quedará en el agua. El cociente de concentraciones es el **coeficiente de reparto** K = [aa]orgánico / [aa]agua, y a partir de él se calcula la **energía libre de transferencia**, ΔG = −RT·ln K.

**Cómo se lee:**

1. **Eje Y:** cada barra es un aminoácido.
2. **Eje X (ΔG):** cuanto **más negativo** (barra hacia la izquierda), **más favorable es pasar al medio orgánico**, es decir, más **hidrofóbico** es el aminoácido. Cuanto **más positivo**, más **hidrofílico**.
3. **Abajo** (barras rojas y naranjas): **Trp, Phe, Leu, Ile**. Son los más hidrofóbicos: forman el **núcleo** de las proteínas y los **segmentos transmembrana**.
4. **Arriba** (barras azules): **Asp⁻, Glu⁻, Lys⁺, Arg⁺**. Son los **cargados**, y quedan **en la superficie**, en contacto con el agua.
5. **El detalle que hay que ver:** **Asp0 y Glu0** (protonados, sin carga) están mucho más abajo que **Asp⁻ y Glu⁻**, y lo mismo pasa con His⁺ y His0. **Lo que más hidrofilia da a un residuo es la carga neta.**

**Para qué sirve:** si en una secuencia aparece un tramo de unos **20 residuos seguidos de la parte baja de la escala** (Leu, Ile, Val, Phe…), probablemente es una **hélice transmembrana** (apartado 10.4).

## 2.5 Los 20 aminoácidos, por familias

Memorizar 20 dibujos sueltos no tiene sentido, porque la mayoría se obtienen unos de otros **cambiando un solo grupo**:

[[IMG img/emm01/f_familias.jpg 100%]]

<p class="cap">Dibujo propio. Lo sombreado es la cadena lateral; el resto es la parte común.</p>

1. **Alifáticos (solo C e H, apolares).** Se van añadiendo carbonos: la **Gly** no tiene nada, la **Ala** tiene un –CH₃, y **Val, Leu e Ile** tienen cadenas **ramificadas** (en forma de «Y»). La diferencia entre estos tres es **dónde está la ramificación**:
    - **Val:** se ramifica en el primer carbono de la cadena (**Cβ**);
    - **Leu:** primero un –CH₂– y luego se ramifica (en el **Cγ**);
    - **Ile:** se ramifica en el **Cβ**, pero uno de los brazos es más largo.

    La Leu y la Ile son **isómeros**: tienen los mismos átomos colocados de otra forma.
2. **Un grupo polar cambia el carácter.**
    - A la Ala se le pone un –OH (**hidroxilo**) y tienes la **Ser**, que ya es polar.
    - Si en la Ser cambias el O por un S tienes la **Cys**, con un **tiol (–SH)**.
    - Si en la Val cambias un –CH₃ por un –OH tienes la **Thr**.
    - Si a la Phe le pones un –OH en la punta del anillo tienes la **Tyr**.
3. **Ácidos y sus amidas.** El **Asp** y el **Glu** acaban en un **carboxilato** (dos O), y el Glu tiene un –CH₂– más. La **Asn** y la **Gln** son lo mismo con un O cambiado por –NH₂.
4. **Anillos y cadenas largas.**
    - **Aromáticos:** la **Phe** tiene un anillo de benceno (**fenilo**), la **Tyr** un fenilo con –OH y el **Trp** dos anillos fusionados con un N (**indol**).
    - La **His** tiene un anillo de 5 con 2 N (**imidazol**), el grupo que capta y cede protones.
    - La **Lys** tiene una cadena larga de 4 –CH₂– con una **amina (–NH₃⁺)** al final. La **Arg** tiene otra cadena larga que acaba en un **guanidinio**, con 3 N.
    - La **Pro** es especial: su cadena lateral **se cierra sobre el N del esqueleto** y forma un anillo (**pirrolidina**). Es un **iminoácido**.
    - La **Met** tiene un S en medio de la cadena (un **tioéter**).

Con esto claro, la tabla de los 20 es solo un repaso:

[[IMG img/emm01/f_aa20.jpg 82%]]

## 2.6 Cómo reconocerlos en un modelo 3D

**Colores** (los de las diapositivas): **gris = C**, **rojo = O**, **azul = N**, **amarillo = S**. En las estructuras de rayos X los H casi nunca se ven.

[[IMG img/emm01/d06.jpg 49%]] [[IMG img/emm01/d09.jpg 49%]]

<p class="cap">T1 p. 3 y 5: así pone el profesor los aminoácidos.</p>

Para reconocerlos no hace falta memoria, hace falta un orden. Hazte estas cuatro preguntas sobre la cadena lateral:

[[IMG img/emm01/f_arbol.jpg 100%]]

El orden tiene sentido: los anillos y el azufre se ven enseguida y descartan 7 aminoácidos de golpe. Con los que quedan basta con mirar qué grupo hay al final de la cadena y contar carbonos.

**Ejemplo resuelto.** Del Cα sale un –CH₂–, luego otro –CH₂– y la cadena acaba en un C unido a un O (rojo) y a un N (azul).

1. ¿Anillo? No.
2. ¿Amarillo? No.
3. ¿Qué hay al final? Un O y un N en el mismo carbono: es un **grupo amida**, así que es **Asn o Gln**.
4. ¿Corta o larga? Hay dos –CH₂– antes de la amida: es la larga, la **Gln**.

⚠️ **Trampa real:** en una estructura de rayos X el **N y el O apenas se distinguen**, porque los rayos X se dispersan por los electrones (Tema 6) y el N y el O tienen casi los mismos (7 y 8). Por eso **Asn/Asp** y **Gln/Glu** muchas veces solo se distinguen por el entorno: con qué forman puentes de H o si están cerca de un metal. Si dudas en el examen, **dilo y razónalo**: eso también puntúa.

## 2.7 Los aminoácidos que vuelven a salir en otros temas

- **Trp y Tyr absorben en el UV y fluorescen** (T1 p. 4). Sus anillos son **aromáticos**, con electrones deslocalizados que absorben luz hacia **280 nm** y emiten parte como fluorescencia. Es la **fluorescencia intrínseca** del Tema 3, que cayó en Enero 2026 con los 8 Trp de la transferrina.
- **His y Cys coordinan metales** (Zn, Cu, Fe). El N del imidazol y el S del tiol tienen **pares de electrones libres** que forman **enlaces de coordinación** con el metal (T1 p. 7). En el Tema 14 forman los **dedos de zinc**.
- **Cys–Cys:** dos Cys pueden **oxidarse** y unirse por un enlace covalente **S–S (puente disulfuro)**, que fija dos zonas de la cadena entre sí (apartado 10.2).
- **Gly:** como su cadena lateral es solo un H, casi no tiene impedimento estérico. Es el residuo **más flexible**: aparece en los **giros** cerrados y en el **colágeno**.
- **Pro:** su anillo bloquea el giro del enlace N–Cα, así que es **rígida**. Además, su N **no tiene H**, así que no puede actuar como **dador** en el puente de H de la hélice: por eso **rompe las hélices α**. Es también la única que forma enlaces peptídicos **cis** con cierta frecuencia (apartado 3.1).

[[IMG img/emm01/f_pro.jpg 80%]]

<div class="newpage"></div>

# 3.El enlace peptídico y el diagrama de Ramachandran

## 3.1 El enlace peptídico es plano

Dos aminoácidos se unen por una **reacción de condensación**: el –COOH de uno reacciona con el –NH₂ del siguiente, se libera una molécula de agua y se forma una **amida**, que en las proteínas se llama **enlace peptídico** (T1 p. 10).

[[IMG img/emm01/f_condensa.jpg 100%]]

El N tiene un par de electrones libre que no se queda en el N, sino que **se comparte con el grupo C=O de al lado**. Ese reparto se llama **resonancia** (o **deslocalización electrónica**), y el enlace real es un **híbrido de resonancia** entre dos formas. El resultado es que el enlace C–N tiene **carácter parcial de doble enlace**: es más corto que un enlace simple y, como cualquier doble enlace, **no puede girar**. Los 6 átomos del grupo (Cα, C, O, N, H y el Cα siguiente) quedan en el **mismo plano**: el **plano peptídico**.

[[IMG img/emm01/f_cistrans.jpg 100%]]

**¿Cis o trans?** Como el enlace no gira, solo hay dos posibilidades. En la configuración **trans** los dos Cα quedan a lados opuestos del enlace, y en la **cis** quedan del mismo lado, tan cerca que sus cadenas laterales **chocan (impedimento estérico)**. Por eso casi todos los enlaces son **trans**. **La excepción es la Pro:** su N ya lleva unido un carbono del anillo, así que también hay choque en la forma trans. Las dos formas quedan casi igual de desfavorecidas y la **cis** aparece mucho más que en el resto (aun así es rara, p ≈ 1/4000, y solo cuando el segundo residuo es Pro, T1 p. 11). El ejemplo del profesor es la **plastocianina** de *Synechocystis*, con **Pro36 y Pro86 en cis**.

[[IMG img/emm01/d22.jpg 55%]]

[[IMG img/emm01/d20.jpg 49%]] [[IMG img/emm01/d21.jpg 49%]]

<p class="cap">T1 p. 10–11: la amida y el híbrido de resonancia.</p>

## 3.2 Los ángulos φ y ψ

Si el enlace peptídico no gira, la cadena solo se puede doblar por los Cα. Cada Cα está entre dos planos peptídicos y tiene **dos enlaces que sí pueden girar** (T1 p. 12):

- **φ (fi):** el giro alrededor del enlace **N–Cα**;
- **ψ (psi):** el giro alrededor del enlace **Cα–C**.

La cadena es como una persiana de lamas rígidas: las lamas no se doblan (son los **planos peptídicos**) y todo el movimiento está en las uniones entre ellas (los **Cα**). Así, la conformación de todo el esqueleto queda descrita por **dos ángulos diedros por residuo, φ y ψ**.

[[IMG img/emm01/f_phipsi.jpg 92%]]

[[IMG img/emm01/d23.jpg 55%]]

## 3.3 Cómo leer un diagrama de Ramachandran

No todas las parejas (φ, ψ) son posibles: con muchas combinaciones los átomos de un plano peptídico chocarían con los del siguiente o con la cadena lateral (**impedimento estérico**). Por ejemplo, **φ = ψ = 0 es una conformación no permitida** (T1 p. 12). El **diagrama de Ramachandran** representa qué combinaciones aparecen de verdad en las proteínas.

[[IMG img/emm01/f_rama_zonas.jpg 58%]]

1. **Los ejes:** φ en el eje X y ψ en el eje Y, los dos de −180° a +180°.
2. **Cada punto es un residuo** de la proteína, colocado según sus dos ángulos.
3. **Zonas vacías:** combinaciones **estéricamente prohibidas**, en las que los átomos chocarían.
4. **Las zonas con muchos puntos son las estructuras secundarias.** Esta es la clave del diagrama: una hélice α no es más que **muchos residuos seguidos con el mismo par de ángulos** (φ ≈ −57°, ψ ≈ −47°). Si todos tienen los mismos ángulos, todos los puntos caen en el mismo sitio y forman una región densa. Con las láminas β pasa lo mismo.
5. **Región de abajo a la izquierda:** **hélice α dextrógira** (φ −57°, ψ −47°; T1 p. 17).
6. **Región de arriba a la izquierda:** **lámina β**. Paralela: φ −119°, ψ +113°. Antiparalela: φ −139°, ψ +135° (T1 p. 22). Al lado está la **hélice de poliprolina II** (φ −75°, ψ +145°; T1 p. 19).
7. **Mitad derecha (φ > 0):** casi vacía. Ahí está la región de **hélice levógira**, que casi solo ocupa la **Gly**.

[[IMG img/emm01/f_rama_idea.jpg 90%]]

**Las dos excepciones:**

- **Gly:** como no tiene cadena lateral, tiene muchos menos choques posibles y ocupa **regiones prohibidas para el resto**, también con φ positivo.
- **Pro:** el anillo une la cadena lateral al N, así que el enlace N–Cα no puede girar y **φ queda fijo en ≈ −65°** ⚠️ (el número no viene en las diapositivas; se ve en el diagrama de la Pro, T1 p. 13).

## 3.4 El diagrama de Ramachandran y la clase de proteína

Estos dos diagramas los he calculado con las coordenadas reales del PDB (puntos verdes = Gly):

[[IMG img/emm01/f_rama_mb.jpg 48%]] [[IMG img/emm01/f_rama_gfp.jpg 48%]]

- **Mioglobina** (solo hélices): casi todos los puntos están en la **región α**.
- **GFP** (solo láminas): casi todos están en la **región β**.
- Los puntos verdes con φ > 0 son **glicinas**.

Si una proteína tiene puntos **repartidos entre las dos regiones**, tiene hélices y láminas: es **α/β o α+β**.

💡 **Para rayos X (Tema 6):** en una estructura bien refinada **casi todos los residuos caen en regiones permitidas**. Si aparecen residuos que **no son Gly** en regiones prohibidas, probablemente hay **errores en el modelo**. Por eso el diagrama de Ramachandran se usa para **validar** estructuras.

<div class="newpage"></div>

# 4.Estructura secundaria

La **estructura secundaria** es lo que aparece cuando varios residuos seguidos tienen los mismos φ y ψ: la cadena forma un **patrón regular que se repite** (T1 p. 14). La mantienen los **puentes de H entre grupos del esqueleto**: el C=O de un residuo con el N–H de otro.

**¿Por qué existen hélices y láminas?** El esqueleto está lleno de grupos C=O y N–H. En la superficie de la proteína pueden hacer puentes de H con el agua, pero en el **interior hidrofóbico** (o dentro de una membrana) no hay agua. Un C=O o un N–H sin pareja ahí dentro es muy desfavorable. La hélice α y la lámina β son **las dos formas de que el esqueleto forme puentes de H consigo mismo**.

## 4.1 La hélice α

La cadena se enrolla como un muelle, con el paso justo para que **el C=O de cada residuo i quede enfrente del N–H del residuo i+4** y formen un puente de H. Como **todos los residuos hacen lo mismo**, todos los C=O y N–H del esqueleto quedan emparejados **dentro de la propia hélice**, con los puentes de H **casi paralelos al eje**. Esa es la razón de que sea tan estable.

[[IMG img/emm01/f_helice_hb.jpg 100%]]

[[IMG img/emm01/r_helix_hb.jpg 92%]]

<p class="cap">La misma idea en una hélice real (hélice H de la mioglobina, PDB 1A6M, residuos 126–145), con solo el esqueleto y el Cβ. Las líneas naranjas discontinuas son los puentes de H C=O(i)···H–N(i+4): todos van casi paralelos al eje y todos los grupos del esqueleto quedan emparejados. Los Cβ (las cadenas laterales) apuntan hacia fuera.</p>

Sus parámetros (T1 p. 17) salen de esa geometría:

- **3,6 residuos por vuelta**: es el giro necesario para que i quede frente a i+4.
- **Elevación de 0,15 nm por residuo**: el **paso de rosca** es 3,6 × 0,15 = 0,54 nm.
- **Dextrógira:** gira como un tornillo normal, que es lo que permiten los ángulos de los L-aminoácidos.
- **Las cadenas laterales apuntan hacia fuera**, porque el interior de la hélice está ocupado por el esqueleto.
- **Momento dipolar:** cada enlace peptídico es un pequeño dipolo y en la hélice todos apuntan en la misma dirección. Se suman, y la hélice tiene una **carga parcial + en el extremo N** y **− en el extremo C**.

En la misma tabla aparecen dos hélices menos frecuentes: la **3₁₀**, más estrecha (puente i→i+3, 3 residuos por vuelta), y la **π**, más ancha (puente i→i+5, 4,4 residuos por vuelta). Suelen ser tramos cortos.

[[IMG img/emm01/d33.jpg 49%]] [[IMG img/emm01/d34.jpg 49%]]

<p class="cap">T1 p. 17: hélices α, 3₁₀ y π, y la tabla de sus parámetros.</p>

## 4.2 Hélices anfipáticas y la héptada

Si la hélice da una vuelta cada 3,6 residuos, **los residuos i, i+3/i+4 e i+7 quedan en la misma cara**. Si en esas posiciones hay residuos apolares, la hélice tiene **una cara hidrofóbica y otra hidrofílica**: es una **hélice anfipática** (T1 p. 18). La cara hidrofóbica mira hacia el núcleo de la proteína o hacia los lípidos de la membrana, y la hidrofílica hacia el agua.

[[IMG img/emm01/f_rueda.jpg 100%]]

<p class="cap">Rueda helicoidal: la hélice vista desde su eje.</p>

De aquí sale la **héptada** de las superhélices (*coiled coils*, apartado 7.2). Dos vueltas son 7,2 residuos, casi 7, así que el residuo 8 cae casi encima del 1. Si se ponen residuos hidrofóbicos en las posiciones **a y d** de cada grupo de 7 (**abcdefg**), quedan alineados en **una franja a lo largo de la hélice**. Dos hélices se juntan para enterrar esa franja y se enrollan una sobre otra. La regla de «una Leu cada 7» **se deduce de los 3,6 residuos por vuelta**.

[[IMG img/emm01/d36.jpg 50%]]

## 4.3 La hélice de poliprolina II (PPII)

Es una hélice **levógira**, muy **extendida**, de **3 residuos por vuelta** y **sin puentes de H internos** (T1 p. 19). Como no forma puentes de H consigo misma, aparece donde la cadena está **expuesta al disolvente** y puede formarlos con el agua: en lazos y en las **proteínas intrínsecamente desordenadas**. Tres hélices PPII enrolladas forman el **colágeno** (apartado 10.3).

[[IMG img/emm01/r_ppii.jpg 85%]]

<p class="cap">Una cadena de colágeno (PDB 1BKV, residuos 1–13, Pro e hidroxiprolina): fíjate en lo estirada que está comparada con la hélice α de arriba y en que no hay ningún puente de H dentro de la propia cadena.</p>

## 4.4 Las láminas β

Una **hebra β** es un tramo de cadena **casi totalmente extendido**, en zigzag. Una hebra sola no puede formar puentes de H consigo misma, porque sus C=O y N–H apuntan hacia los lados. **Necesita otra hebra al lado**: los puentes de H se forman **entre hebras vecinas**, perpendiculares a ellas. Varias hebras unidas así forman una **lámina β** (T1 p. 22).

- **Lámina antiparalela:** las hebras vecinas van en **sentidos opuestos** (↑↓↑↓). Los puentes de H quedan **lineales**, más estables. Para pasar de una hebra a la siguiente basta un **giro corto** (una horquilla β), así que es la disposición más común.
- **Lámina paralela:** las hebras van en el **mismo sentido** (↑↑↑) y los puentes de H quedan algo **inclinados**. Además hay un problema de conexión: la hebra 1 acaba en un extremo de la lámina y la 2 empieza en el contrario, así que hace falta un **conector largo que cruce de vuelta**, que suele ser una hélice α. Es el motivo **β-α-β** (apartado 5.2), y por eso las láminas paralelas casi siempre van acompañadas de hélices.
- **Las cadenas laterales se alternan** a un lado y otro de la lámina por el zigzag. Si en la secuencia se alternan residuos apolares y polares, **una cara de la lámina es hidrofóbica y la otra hidrofílica**. Esto explica los **barriles β** y la **fibroína** de la seda (apartados 9 y 10).
- Las láminas reales no son planas: tienen una **torsión** característica (T1 p. 22).
- En los dibujos, cada hebra es una **flecha** que va del extremo N al C.

[[IMG img/emm01/f_laminas.jpg 100%]]

[[IMG img/emm01/r_anti.jpg 49%]] [[IMG img/emm01/r_par.jpg 49%]]

<p class="cap">En 3D, con una proteína real (proteína G, PDB 1PGA; esqueleto y Cβ). Izquierda: hebras 1 y 2, <b>antiparalelas</b> (una horquilla): los puentes de H (naranja) van rectos de una hebra a otra. Derecha: hebras 1 y 4, <b>paralelas</b> (las dos empiezan por el mismo lado): los puentes de H van inclinados. Los Cβ salen alternando arriba y abajo de la lámina.</p>

[[IMG img/emm01/d43.jpg 49%]] [[IMG img/emm01/d44.jpg 49%]]

<p class="cap">T1 p. 22: láminas paralelas y antiparalelas, y la torsión de la lámina.</p>

## 4.5 Giros y lazos

Los **giros** son tramos cortos que **invierten la dirección de la cadena** (T1 p. 23–24):

- **giro β:** 4 residuos, con un puente de H entre el C=O del residuo i y el N–H del i+3. Abundan la **Gly**, que por su flexibilidad permite ángulos que otros residuos no pueden adoptar, y la **Pro**, que con su φ fijo ya introduce un doblez. En el **tipo II**, la posición i+2 es siempre **Gly**. Alrededor del **25 %** de los residuos están en giros.
- **giro γ:** 3 residuos (puente i→i+2).
- **giro α:** 5 residuos (puente i→i+4).

[[IMG img/emm01/r_turn.jpg 62%]]

<p class="cap">Giro β real en la ubiquitina (PDB 1UBQ, residuos 4–13, todos los átomos). La cadena viene por la izquierda, gira en Thr7-Leu8-Thr9-Gly10 y vuelve en sentido contrario. El puente de H que cierra el giro va del C=O de i (Thr7) al N–H de i+3 (Gly10). Los otros dos puentes de H (a la izquierda) ya son los de la horquilla que se forma después del giro. Fíjate en la Gly en i+3: sin cadena lateral, permite el doblez.</p>

Los **lazos** son regiones sin un patrón regular y suelen estar en la **superficie**, expuestos al disolvente.

[[IMG img/emm01/r_loop.jpg 60%]]

<p class="cap">Citocromo c (PDB 1HRC): las hélices en rojo y dos lazos largos (morado, residuos 40–57, y magenta, 70–85) que rodean el hemo (barras grises). Son tramos sin hélice ni lámina, en la superficie de la proteína. Los lazos de este tipo, cuyos extremos quedan muy juntos, se llaman <b>lazos Ω</b> (⚠️ el nombre no viene en las diapositivas).</p>

<div class="newpage"></div>

# 5.Motivos (estructura supersecundaria) y diagramas topológicos

## 5.1 Formas de representar una proteína

La misma proteína se puede representar de tres formas (T1 p. 25, con la plastocianina):

[[IMG img/emm01/d50.jpg 70%]]

- **la cadena principal**, con todos los átomos del esqueleto. Es exacta, pero no se entiende nada;
- **el diagrama de Richardson** (de cintas): las hélices son **espirales** y las hebras **flechas**. Es la representación de casi todas las figuras de examen;
- **el diagrama topológico:** un esquema plano con **flechas o triángulos (hebras)** y **cilindros o círculos (hélices)**, unidos en el orden de la secuencia. Sirve para ver **la conectividad**, es decir, en qué orden se unen los elementos.

## 5.2 Los motivos

Un **motivo** o **estructura supersecundaria** es una combinación sencilla de 2–4 elementos de estructura secundaria que se repite en muchas proteínas distintas (T1 p. 26). Las proteínas se construyen combinando estas piezas, y cada motivo existe porque resuelve un problema geométrico concreto.

### Hélice-giro-hélice (HTH)

Dos hélices unidas por un giro corto (T1 p. 26). Aparece en proteínas que **unen Ca²⁺**: en el lazo hay Asp y Glu, cuyos carboxilatos (−) coordinan el Ca²⁺, y una Gly que da la flexibilidad necesaria para el giro. ⚠️ Esta versión se llama «mano EF», nombre que no viene en las diapositivas. También aparece en las proteínas que **unen DNA** (Tema 14), donde la segunda hélice, la **hélice de reconocimiento**, tiene el tamaño justo para **encajar en el surco mayor**.

[[IMG img/emm01/r_ef.jpg 95%]]

[[IMG img/emm01/r_hth.jpg 80%]]

<p class="cap">Izquierda: calmodulina (PDB 1CLL), con 4 manos EF (2 en cada lóbulo); cada Ca²⁺ (esfera verde) está sujeto por el lazo que une dos hélices. La hélice larga del centro no es otro motivo: es la última hélice de la mano EF 2 que sigue sin cortarse y hace de primera hélice de la mano EF 3, uniendo los dos lóbulos (⚠️ en disolución su parte central es flexible). Derecha: represor del fago λ unido a DNA (PDB 1LMB): la hélice de reconocimiento (rojo) se mete en el surco mayor del DNA (azul) y la otra hélice del motivo (amarillo) la sostiene.</p>

[[IMG img/emm01/d52.jpg 55%]]

### Horquilla β (*hairpin*)

**Dos hebras antiparalelas consecutivas unidas por un giro corto** (T1 p. 29). La cadena llega al final de una hebra, da un giro cerrado y vuelve pegada a sí misma. Es la forma más sencilla de construir una lámina antiparalela.

[[IMG img/emm01/m_hairpin.jpg 40%]]

[[IMG img/emm01/d58.jpg 49%]]

<p class="cap">Izquierda: horquilla β real (residuos 1–17 de la ubiquitina). Derecha: T1 p. 29.</p>

### β-α-β

**Dos hebras paralelas de la misma lámina, conectadas por una hélice α** que pasa por encima (T1 p. 30). Dos hebras paralelas no se pueden unir con un giro corto, porque la primera acaba en un extremo de la lámina y la segunda empieza en el otro. Hace falta un conector que vuelva atrás, y la hélice lo hace. Además, la hélice no está colocada al azar: **empaqueta su cara apolar contra la cara apolar de la lámina** (efecto hidrofóbico, T1 p. 30). ⚠️ El cruce es casi siempre **dextrógiro** (no viene escrito en la diapositiva).

[[IMG img/emm01/m_bab.jpg 60%]]

[[IMG img/emm01/d59.jpg 49%]]

<p class="cap">Izquierda: β-α-β real (residuos 1–40 de la flavodoxina). Derecha: T1 p. 30.</p>

**Así se dibuja en el examen** (lo pidieron en 2024):

[[IMG img/emm01/f_bab.jpg 70%]]

### Greca (*greek key*)

**Cuatro hebras antiparalelas.** Las tres primeras van seguidas, cada una al lado de la anterior (unidas por horquillas). La **cuarta vuelve por un lazo largo y se coloca junto a la primera** (T1 p. 30). El nombre viene del dibujo de las cenefas de las cerámicas griegas, que tiene esa misma forma.

[[IMG img/emm01/f3_greca.jpg 100%]]

<p class="cap">Dibujo propio. Izquierda: la greca en 3D. Las hebras 1-2-3 van seguidas con horquillas, y la 4 vuelve por un lazo largo por encima para colocarse junto a la 1 (orden en la lámina: 4-1-2-3). Derecha: la cenefa griega que le da nombre.</p>

[[IMG img/emm01/r_greek.jpg 55%]]

<p class="cap">Una greca real: primer dominio de la γB-cristalina (PDB 4GCR, residuos 1–87). Las cuatro hebras de la primera greca, numeradas en el orden de la secuencia: la 4 (roja) acaba junto a la 1 (azul). El resto del dominio, en gris, es la segunda greca.</p>

### *Jelly roll* (brazo de gitano)

**Ocho hebras antiparalelas organizadas en dos láminas** (T1 p. 31). Su nombre explica cómo se forma. Imagina una horquilla muy larga, con las hebras 1-2-3-4 emparejadas con las 8-7-6-5, y **enróllala sobre sí misma** como el bizcocho de un brazo de gitano. Al aplastar el rollo quedan **dos láminas enfrentadas**, un **sándwich β**, en el que las hebras vecinas **no son consecutivas** en la secuencia.

[[IMG img/emm01/f3_jelly.jpg 100%]]

<p class="cap">Dibujo propio: cómo se forma un <i>jelly roll</i>, paso a paso. ① Una horquilla muy larga en la que cada hebra se empareja con su «compañera» del otro brazo (1-8, 2-7, 3-6, 4-5). ② Se enrolla como el bizcocho de un brazo de gitano, y las parejas quedan una al lado de otra alrededor del rollo. ③ Al aplastar el rollo quedan dos láminas enfrentadas: 1-8-3-6 y 2-7-4-5. Por eso las hebras vecinas de una lámina no son consecutivas en la secuencia.</p>

[[IMG img/emm01/d60.jpg 49%]] [[IMG img/emm01/d61.jpg 49%]]

<p class="cap">T1 p. 30–31: greca y jelly roll.</p>

### Diagramas topológicos de los tres motivos de hebras

[[IMG img/emm01/f_topo.jpg 100%]]

<p class="cap">Dibujo propio. Los números son el orden en la secuencia; las líneas grises, los lazos.</p>

- **meandro (*up-down*):** cada hebra se une a su vecina (1-2-3-4) mediante horquillas;
- **greca:** el lazo largo lleva la hebra 4 al lado de la 1;
- **jelly roll:** los lazos se anidan unos dentro de otros. Las hebras 1-8-3-6 forman una lámina y las 5-4-7-2 la otra.

# 6.Clasificación de las estructuras

## 6.1 Dominios

Un **dominio** es una región de la cadena que **se pliega de forma independiente**, con **su propio núcleo hidrofóbico**. Si cortaras la proteína y lo aislaras, en muchos casos seguiría plegado. Suelen tener entre 50 y 250 residuos, y las proteínas grandes suelen estar formadas por varios. Por ejemplo, la **transferrina** tiene **2 lóbulos y cada uno tiene 2 subdominios**.

[[IMG img/emm01/f_dominios.jpg 85%]]

## 6.2 Las cuatro clases (Chothia y Levitt)

Los **dominios** se clasifican según su estructura secundaria (T1 p. 32):

| Clase | Qué tiene | Cómo se ve | Ejemplos |
|---|---|---|---|
| **α** | Solo hélices | Todo rojo | Mioglobina, citocromo b562, bacteriorrodopsina |
| **β** | Solo láminas (casi siempre antiparalelas) | Todo azul | GFP, inmunoglobulinas, *jelly roll*, propulsores |
| **α/β** | Hélices y hebras **alternadas** en la secuencia (β-α-β-α…); láminas **paralelas** | Lámina central rodeada de hélices | Barril TIM, flavodoxina, LDH, herradura |
| **α+β** | Hélices y hebras **en regiones separadas** de la secuencia; láminas **antiparalelas** | Una zona roja y otra azul, separadas | Lisozima, ubiquitina, IL-8 |

[[IMG img/emm01/d63.jpg 49%]] [[IMG img/emm01/d64.jpg 49%]]

<p class="cap">T1 p. 32: clasificación de Chothia y Levitt, y CATH.</p>

**α/β frente a α+β**, que es lo que más se confunde. Las dos tienen hélices y hebras; la diferencia está en **el orden en que aparecen en la secuencia**:

- En la **α/β**, la cadena alterna hebra, hélice, hebra, hélice… Cada hélice sirve de **conector** para volver al principio de la siguiente hebra, así que las hebras quedan **paralelas** (apartado 4.4) y las hélices **empaquetadas alrededor de la lámina**. En el fondo es el motivo **β-α-β repetido**.
- En la **α+β**, las hélices están en una región de la secuencia y las hebras en otra. Las hebras se unen entre sí por horquillas, así que la lámina es **antiparalela** (T1 p. 39).

[[IMG img/emm01/f_clases.jpg 100%]]

**Para decidir:** ¿las hélices están **entre** las hebras de la secuencia o **aparte**?

## 6.3 CATH y SCOP

Son **bases de datos** que clasifican jerárquicamente todos los dominios del PDB (T1 p. 32–33). **CATH** tiene cuatro niveles, uno por letra, de lo más general a lo más concreto:

| Nivel | Qué mira | Ejemplo con el barril TIM |
|---|---|---|
| **C**lase | El contenido de estructura secundaria | α/β |
| **A**rquitectura | La forma global, sin mirar la conectividad | Barril α/β |
| **T**opología | La forma y el orden de conexión de los elementos | Barril TIM |
| **H**omología | El parentesco evolutivo | Superfamilia de la triosa fosfato isomerasa |

**SCOP** hace lo mismo con otros nombres (clase, *fold*, superfamilia, familia).

[[IMG img/emm01/f_cath.jpg 100%]]

<p class="cap">Dibujo propio: los cuatro niveles de CATH con el ejemplo del barril TIM.</p>

<div class="newpage"></div>

# 7.Proteínas <span style="text-transform:none">α</span>

Solo tienen hélices (T1 p. 33–34). Lo que decide la forma es **cómo se empaquetan las caras hidrofóbicas** de sus hélices anfipáticas.

## 7.1 Haces de hélices

Varias hélices **antiparalelas**, con los ejes **casi paralelos**, empaquetadas como los cilindros de un manojo y con sus caras hidrofóbicas hacia el centro. El ejemplo del profesor es el **citocromo b562**, un **haz de 4 hélices** que une un grupo hemo.

[[IMG img/emm01/t_b562.jpg 50%]]

[[IMG img/emm01/d67.jpg 49%]]

<p class="cap">Izquierda: citocromo b562 (PDB 256B). Derecha: T1 p. 34.</p>

**¿Cómo encajan dos hélices?** Su superficie no es lisa, porque está cubierta de cadenas laterales, y dos hélices encajan como dos piezas complementarias. Hay dos modelos:

- **botón-ojal** (*knobs into holes*): las cadenas laterales de una hélice (los botones) entran en los huecos que dejan las de la otra (los ojales). Las hélices quedan a unos **20°**;
- **crestas-ranuras** (*ridges into grooves*): las filas de cadenas laterales de una hélice encajan en los surcos de la otra, con ángulos de ~20° o ~50°.

## 7.2 Superhélices (*coiled coils*)

Dos o más hélices α **enrolladas una sobre otra**, como los cabos de una cuerda (T1 p. 28). Se forman por lo explicado en el apartado 4.2: la **héptada abcdefg** con residuos hidrofóbicos en **a y d** (típicamente **Leu en d** y **Val/Ile en a**) crea una franja hidrofóbica a lo largo de cada hélice, y las hélices se asocian para enterrarla.

Ejemplos: la **cremallera de leucinas** (GCN4) y la **α-queratina** (T1 p. 41).

[[IMG img/emm01/t_cc.jpg 60%]]

[[IMG img/emm01/d55.jpg 49%]]

<p class="cap">Izquierda: cremallera de leucinas de GCN4 (PDB 2ZTA), dos hélices en colores distintos. Derecha: T1 p. 28.</p>

**Cómo reconocerla:** es **muy alargada**, con **2–3 hélices larguísimas enrolladas** y sin núcleo globular.

### Patrones GXXXG y AXXXA: cómo se juntan dos hélices muy de cerca (T1 p. 29)

**La idea:** **GXXXG** quiere decir **Gly, tres residuos cualesquiera y otra Gly** (en AXXXA son Ala). En una hélice α hay 3,6 residuos por vuelta, así que los residuos **i** e **i+4** caen **uno encima del otro, en la misma cara** de la hélice. Con dos Gly así, esa cara queda **plana**, sin cadenas laterales que estorben, como una pared lisa. Dos hélices con esa cara lisa se pueden **pegar muchísimo**: es la **interfaz de dimerización** de proteínas como la **glicoforina A**, una proteína de membrana que dimeriza a través de su hélice transmembrana. Como los esqueletos quedan tan juntos, incluso se forman **puentes de H entre las dos hélices**, del tipo **Cα–H···O=C** (las líneas de puntos de la diapositiva).

[[IMG img/emm01/d57.jpg 62%]]
<p class="cap">T1 p. 29: dímero de glicoforina A (PDB 1ALO) y de la resolvasa (1HJR). Las esferas son las Gly del motivo GXXXG; los puntos negros, puentes de H entre las dos hélices.</p>

La diapositiva cita el paper de **Kleiger et al. (2002) *Biochemistry* 41, 5990**, que es de donde salen estas gráficas (redibujadas de los apuntes de una compañera; no vienen en la diapositiva):

[[IMG img/emm01/pf_gxxxg.jpg 100%]]
<p class="cap">Redibujado de Kleiger et al. 2002. (A) Enriquecimiento de parejas Gly–Gly y Ala–Ala según cuántos residuos hay entre ellas; (B) distancia entre los ejes de dos hélices empaquetadas; (C) AXXXA por genoma (⚠️ esquema: las barras no son los valores reales).</p>

**Cómo se lee cada panel:**

1. **Panel A.** El eje X dice **cuántos residuos hay entre las dos Z** (Z = Gly o Ala): ZZ, ZX₁Z, ZX₂Z… El eje Y es el **enriquecimiento**: cuánto más (o menos) aparece esa pareja en las hélices de lo que tocaría por azar (0 % = lo esperado). Las dos curvas tienen un **pico enorme en ZX₃Z** (Gly ≈ +41 %, Ala ≈ +30 %) y los demás están cerca de 0 o por debajo. **Qué demuestra:** solo con 3 residuos en medio (i, i+4) las dos Z caen **en la misma cara** de la hélice, y por eso la naturaleza las selecciona: sirven para algo, para hacer esa cara plana.
2. **Panel B.** El eje X es la **distancia entre los ejes** de dos hélices que se tocan; el eje Y, cuántas parejas de hélices hay con esa distancia. Las parejas normales (gris) están hacia **9–10 Å**. Las que se tocan **por un GXXXG** (línea negra) están **más juntas**, hacia **7–8 Å**: la Gly **no tiene cadena lateral** y los esqueletos se pueden acercar. Con **AXXXA** (naranja) apenas se acercan más que las normales: el –CH₃ de la Ala ya ocupa sitio.
3. **Panel C.** Cada barra es un **genoma**. En los organismos **termófilos** (rojo, viven a altas temperaturas) el AXXXA está algo **más enriquecido** que en los mesófilos (azul). Los autores lo relacionan con que el AXXXA da un empaquetamiento con **más contactos de van der Waals**, que podría ayudar a la estabilidad. ⚠️ El paper **no** dice que el GXXXG «se evite» en los termófilos (eso lo ponen mal unos apuntes de compañeros).

**Lo que tienes que saber decir:** GXXXG (y AXXXA) son **motivos de interacción entre hélices**: dos Gly (o Ala) en **i, i+4** hacen una cara **plana** que permite empaquetar dos hélices **muy juntas**, con puentes de H Cα–H···O entre ellas. Es típico de las **interfaces de dimerización de hélices transmembrana** (glicoforina A).

## 7.3 Globinas

Son proteínas de **forma globular** (T1 p. 34) con **8 hélices (A–H)** unidas por lazos de longitud variable y un **grupo hemo** alojado en un bolsillo. El hemo es una molécula plana y muy apolar, así que queda **en un bolsillo hidrofóbico** entre las hélices, protegido del agua. Las hélices que van seguidas en la secuencia no tienen por qué quedar juntas en el espacio.

[[IMG img/emm01/t_mb.jpg 60%]]

[[IMG img/emm01/d68.jpg 49%]]

<p class="cap">Izquierda: mioglobina (PDB 1A6M) con el hemo en barras. Derecha: T1 p. 34.</p>

**Cómo reconocerla:** es globular, **toda roja**, con hélices que se cruzan en ángulos distintos (no paralelas como en un haz) y un **grupo hemo**.

<div class="newpage"></div>

# 8.Proteínas <span style="text-transform:none">α</span>/<span style="text-transform:none">β</span>

Tienen hélices y hebras alternadas y **láminas paralelas** (T1 p. 35–36). Son las más abundantes entre las enzimas. **Todas son el motivo β-α-β repetido**, y lo que cambia es qué hace la lámina: cerrarse en un barril, quedarse abierta o curvarse.

## 8.1 Barril α/β o barril TIM

Su nombre viene de la **triosa fosfato isomerasa (TIM)**. Se construye repitiendo **8 veces una unidad β-α**: cada hebra «sube» y su hélice «baja» por fuera para empezar la siguiente, igual que en el β-α-β. Esto tiene varias consecuencias (T1 p. 35):

- las **8 hebras quedan paralelas** y, como cada unidad está un poco girada respecto a la anterior, **se cierran formando un barril central**;
- las **8 hélices** quedan **todas por fuera**, rodeando el barril;
- entre el barril y las hélices hay un **núcleo hidrofóbico**, con una interfase hoja-hélice rica en **Val, Leu e Ile**;
- es un dominio **grande** (más de 200 residuos) y muy **regular**;
- el **centro activo** está siempre en los **lazos del extremo C de las hebras**, en uno de los extremos del barril.

[[IMG img/emm01/t_tim_top.jpg 70%]]

[[IMG img/emm01/t_tim_rb.jpg 60%]]

<p class="cap">Triosa fosfato isomerasa (PDB 7TIM) vista desde arriba del barril: izquierda por estructura secundaria y derecha en arcoíris (N azul → C rojo).</p>

[[IMG img/emm01/f_tim_esq.jpg 55%]]

[[IMG img/emm01/t_tim_side.jpg 60%]]

[[IMG img/emm01/d70.jpg 49%]]

<p class="cap">Izquierda: el mismo barril visto de lado. Derecha: T1 p. 35.</p>

**Cómo reconocerlo:** visto **desde el eje del barril** parece un dónut, con un **anillo exterior de hélices rojas** y un **anillo interior de hebras azules**. En el arcoíris se ve que la cadena **va dando la vuelta** alrededor del barril.

## 8.2 Lámina α/β abierta (plegamiento de Rossmann)

Es la misma idea, pero **la lámina no se cierra**: queda una **lámina central, mayoritariamente paralela, con hélices empaquetadas a los dos lados** (T1 p. 36). Es una familia muy variable: cambia el número de hebras, su orden en la lámina no tiene por qué coincidir con el de la secuencia y puede haber alguna antiparalela. El **centro activo** está en una **hendidura** que se forma donde se invierte el orden de las hebras. El ejemplo del profesor es la **lactato deshidrogenasa**, cuyo dominio de unión al NAD⁺ es un **plegamiento de Rossmann**. Otro ejemplo es la **flavodoxina**.

[[IMG img/emm01/t_ldh.jpg 60%]]

[[IMG img/emm01/d71.jpg 49%]]

<p class="cap">Izquierda: dominio de unión a NAD de la lactato deshidrogenasa (PDB 1PZG, residuos 20–165). Derecha: T1 p. 36.</p>

**Cómo reconocerla:** tiene **tres capas, α-β-α**: una lámina azul en el centro y hélices rojas delante y detrás.

## 8.3 Herradura (repeticiones ricas en leucina, LRR)

Está formada por **unidades β-lazo-α repetidas** muchas veces (T1 p. 36):

- las **hebras** forman una **lámina paralela curvada** en la **cara cóncava** (interna);
- las **hélices** quedan en la **cara convexa** (externa);
- las **leucinas** de cada repetición (de ahí el nombre) forman el núcleo hidrofóbico entre las dos capas.

**¿Por qué se curva?** Las hélices ocupan más volumen que las hebras. Al estar todas en la cara externa, la estructura se curva, igual que se curva un libro si pones algo más grueso en un lado. Ejemplo: el **inhibidor de ribonucleasa**.

[[IMG img/emm01/t_lrr.jpg 75%]]

[[IMG img/emm01/d72.jpg 49%]]

<p class="cap">Izquierda: inhibidor de ribonucleasa (PDB 1A4Y). Derecha: T1 p. 36.</p>

**Cómo reconocerla:** tiene **forma de herradura o de «C»**, con las hebras **azules por dentro** y las hélices **rojas por fuera**.

<div class="newpage"></div>

# 9.Proteínas <span style="text-transform:none">β</span>

Solo tienen láminas, casi siempre **antiparalelas**, porque las hebras se conectan con horquillas y **no necesitan conectores largos** (T1 p. 37). El problema de una lámina β aislada es que tiene **dos caras**, y si una es hidrofóbica queda expuesta al agua. Hay tres formas de resolverlo:

- **cerrar la lámina sobre sí misma**: los **barriles**;
- **enfrentarla a otra lámina**: los **sándwiches**;
- **disponer varias láminas en círculo**: los **propulsores**.

[[IMG img/emm01/f_beta3.jpg 100%]]

## 9.1 Barriles β

Una lámina **antiparalela** que **se cierra sobre sí misma** formando un cilindro, construida con **horquillas β adyacentes** (T1 p. 37). Como en una hebra las cadenas laterales se alternan hacia dentro y hacia fuera, los residuos **hidrofóbicos e hidrofílicos se alternan** en la secuencia. Así, los hidrofóbicos quedan en el interior del barril (o en el exterior, si está en una membrana).

Ejemplo: la **GFP** (proteína verde fluorescente), un barril de **11 hebras** con una hélice que lo atraviesa **por dentro** y que lleva el **cromóforo**.

[[IMG img/emm01/t_gfp.jpg 60%]]

[[IMG img/emm01/t_gfp_top.jpg 65%]]

<p class="cap">GFP (PDB 1EMA) de lado y desde arriba.</p>

**Cómo reconocerlo:** de lado es un **cilindro de hebras azules**, y desde el eje un **anillo de hebras**. **No tiene hélices rodeándolo**, y esa es la diferencia con el barril TIM.

## 9.2 Propulsores β

Varias **láminas de 4 hebras antiparalelas** (las **palas**) dispuestas **radialmente alrededor de un eje central**, como las aspas de una hélice de barco (T1 p. 38). Cada pala empaqueta su cara hidrofóbica contra la siguiente. Suelen tener **de 4 a 8 palas**. El ejemplo del profesor es la **neuraminidasa (sialidasa)**, con 6.

[[IMG img/emm01/t_neu.jpg 55%]]

[[IMG img/emm01/t_neu_rb.jpg 55%]]

<p class="cap">Sialidasa (PDB 1EUR) vista desde el eje del propulsor. En el arcoíris se ve que cada pala es un tramo seguido de la secuencia.</p>

[[IMG img/emm01/d75.jpg 55%]]

**Cómo reconocerlo:** visto de frente tiene **simetría radial**, con 4–8 palas de hebras azules y un **canal central**.

## 9.3 Grecas: sándwiches β

Son **dos láminas antiparalelas enfrentadas por sus caras hidrofóbicas**, con conexiones de tipo **greca**. Son estructuras **quirales**: la greca siempre gira en el mismo sentido (T1 p. 37–38). Ejemplos:

- la **γ-cristalina** del cristalino del ojo, con dos dominios de dos grecas cada uno (T1 p. 38);
- la **plastocianina** (T1 p. 25);
- los **dominios de inmunoglobulina**.

[[IMG img/emm01/t_cry.jpg 85%]]

[[IMG img/emm01/d76.jpg 49%]]

<p class="cap">Izquierda: γ-cristalina (PDB 1ELP), dos dominios. Derecha: T1 p. 38.</p>

## 9.4 *Jelly roll*

También es un **sándwich β** de dos láminas, pero sus 8 hebras siguen la conectividad del brazo de gitano (apartado 5.2). Ejemplos: el **TNF-α**, las proteínas de la **cápside de muchos virus**, la concanavalina A y la proteína YPM de la diapositiva (T1 p. 31).

[[IMG img/emm01/t_tnf.jpg 45%]]

[[IMG img/emm01/t_tnf_rb.jpg 45%]]

<p class="cap">Monómero de TNF-α (PDB 1TNF). En el arcoíris se ve que las hebras vecinas no son consecutivas en la secuencia.</p>

[[IMG img/emm01/r_jelly.jpg 40%]]

<p class="cap">Un <i>jelly roll</i> de una cápside de virus (proteína de la cubierta del virus satélite de la necrosis del tabaco, PDB 2BUK), con sus 8 hebras numeradas y coloreadas en el orden de la secuencia (en los papers de virus se llaman B, C, D, E, F, G, H, I). Las hebras grises son tramos extra de esta proteína. Compara con el paso ③ del dibujo del apartado 5.2: las hebras vecinas son 1-8, 3-6…, no 1-2.</p>

**¿Greca o *jelly roll*?** Las dos son sándwiches β y tienen **la misma arquitectura**: lo que cambia es la **topología** (el orden de conexión). Con una imagen 3D coloreada por estructura secundaria **no se pueden distinguir**, así que en el examen basta con decir **«sándwich β (tipo greca / *jelly roll*)»** y justificarlo. Si te dan el arcoíris o el diagrama topológico:

- en el *jelly roll* hay **8 hebras** y los lazos **cruzan de una lámina a la otra** por los dos extremos;
- en la greca hay grupos de **4 hebras** y la última vuelve junto a la primera.

## 9.5 Hélice β paralela

En lugar de una lámina plana, la cadena **se enrolla como un solenoide** y en cada vuelta coloca 2 o 3 hebras cortas. Las vueltas se apilan, de modo que cada hebra queda encima de la de la vuelta anterior y forma puentes de H con ella. Así se forman **láminas paralelas** a lo largo del eje (T1 p. 39). Ejemplo: la **pectato liasa**.

[[IMG img/emm01/t_pel.jpg 60%]]

[[IMG img/emm01/d77.jpg 49%]]

<p class="cap">Izquierda: pectato liasa C (PDB 1AIR). Derecha: T1 p. 39.</p>

**Cómo reconocerla:** es un **prisma alargado** con **muchas hebras cortas apiladas**, perpendiculares al eje largo.

<div class="newpage"></div>

# 10.Proteínas <span style="text-transform:none">α</span>+<span style="text-transform:none">β</span>, pequeñas, fibrosas, de membrana y desordenadas

## 10.1 α+β

Las hélices y las hebras están en **regiones separadas de la secuencia**, sin alternarse, y las láminas suelen ser **antiparalelas** (T1 p. 39). Ejemplos: la **interleucina 8** (una lámina de 3 hebras con una hélice C-terminal encima), la **lisozima** y la **ubiquitina**.

[[IMG img/emm01/t_lyz.jpg 60%]]

[[IMG img/emm01/d78.jpg 49%]]

<p class="cap">Izquierda: lisozima de huevo (PDB 1LYZ): una región de hélices (roja) y otra de lámina antiparalela (azul). Derecha: T1 p. 39, IL-8.</p>

## 10.2 Proteínas pequeñas

Tienen **menos de 60 aminoácidos**, **poca estructura secundaria**, y se estabilizan con **puentes disulfuro** o **cationes metálicos unidos** (T1 p. 40). El motivo es que con tan pocos residuos **no se puede formar un núcleo hidrofóbico** suficiente para mantener el plegamiento. Lo que la estructura no consigue con interacciones débiles lo consigue con **enlaces covalentes S–S** entre Cys, que actúan como grapas, o con la coordinación de un metal.

[[IMG img/emm01/t_crn.jpg 60%]]

[[IMG img/emm01/d79.jpg 49%]]

<p class="cap">Izquierda: crambina (PDB 1CRN, 46 aa) con sus 6 Cys (3 puentes disulfuro) en naranja. Derecha: T1 p. 40, α-bungarotoxina.</p>

⚠️ La α-bungarotoxina de la diapositiva tiene **74 aminoácidos**, algo más de 60, pero sirve de ejemplo porque tiene **5 puentes disulfuro** y muy poca estructura.

**Cómo reconocerlas:** son **muy pequeñas**, con mucho lazo gris y pocas hebras o hélices cortas. Si se ven **Cys unidas en barras**, son los disulfuros.

## 10.3 Proteínas fibrosas

Son **alargadas**, tienen **función estructural** y una **secuencia muy repetitiva**, y **cristalizan mal** (T1 p. 41). Lo interesante es que la secuencia repetitiva **impone** una estructura repetitiva:

| Proteína | Secuencia | Estructura y por qué |
|---|---|---|
| **α-queratina** (pelo, uñas) | Héptadas con Leu/Ile en a y d | **Superhélice** de hélices α (apartado 4.2), con **puentes disulfuro** entre cadenas. Es dura e insoluble. |
| **Fibroína** (seda) | **(Gly-Ser-Gly-Ala-Gly-Ala)ₙ** | **Láminas β** apiladas. Como en la hebra las cadenas laterales se alternan, **una cara de la lámina es toda de Gly** y la otra de Ala/Ser. Las caras de Gly, sin cadena lateral, se apilan muy juntas. Es flexible pero no se estira. |
| **Colágeno** (tendones, hueso) | **(Gly-X-Y)ₙ**, con X e Y = Pro o **hidroxiprolina** | **Triple hélice** de 3 hélices **PPII**. La Pro y la Hyp fijan la conformación PPII. Cada tercer residuo queda **en el eje de la triple hélice**, donde **solo cabe un H**, así que tiene que ser Gly. |

[[IMG img/emm01/f3_fibroina.jpg 92%]]

<p class="cap">Dibujo propio de la fibroína de la seda. Cada lámina tiene una cara con solo Gly (gris, un H) y otra con Ala/Ser (amarillo). Las láminas se apilan cara de Gly con cara de Gly (muy juntas) y cara de Ala con cara de Ala (más separadas). ⚠️ Las distancias (≈ 3,5 y 5,7 Å) son las de la bibliografía, no vienen en las diapositivas.</p>

Las tres cadenas del colágeno se mantienen unidas por puentes de H **(Gly)N–H···O=C(X)** (T1 p. 20).

[[IMG img/emm01/t_col.jpg 40%]]

[[IMG img/emm01/d39.jpg 49%]]

<p class="cap">Izquierda: péptido de colágeno (PDB 1BKV), tres cadenas. Derecha: T1 p. 20.</p>

## 10.4 Proteínas de membrana

En el interior de la bicapa lipídica hay dos condiciones que la proteína tiene que cumplir. Primero, el medio es **hidrofóbico**, así que la superficie en contacto con los lípidos tiene que ser **apolar**. Segundo, **no hay agua**, así que **todos los C=O y N–H del esqueleto tienen que formar puentes de H entre sí**. Solo hay dos estructuras que cumplen las dos condiciones (T1 p. 43):

| Tipo | Por qué funciona | Ejemplo |
|---|---|---|
| **Haces de hélices α** | La hélice forma todos los puentes de H de su esqueleto ella sola (i→i+4). Unos **20 residuos apolares** × 0,15 nm ≈ 3 nm, justo el grosor del núcleo hidrofóbico de la bicapa. | Bacteriorrodopsina (7 hélices transmembrana) |
| **Barriles β** | Una hebra aislada dejaría C=O y N–H sin pareja, pero en un **barril cerrado** cada hebra se empareja con sus dos vecinas. Por la alternancia de residuos, la **cara exterior es apolar** (hacia los lípidos) y el **interior es polar**: forma un poro acuoso. | Porinas de la membrana externa de bacterias |

[[IMG img/emm01/f_membrana.jpg 100%]]

[[IMG img/emm01/t_br.jpg 50%]]

[[IMG img/emm01/t_porin.jpg 70%]]

<p class="cap">Bacteriorrodopsina (PDB 1C3W) y porina OmpF (PDB 2OMF).</p>

Las hélices transmembrana suelen empaquetarse mediante **motivos GxxxG** (T1 p. 29 y 43). Dos Gly separadas por tres residuos (i e i+4) quedan en la misma cara de la hélice (apartado 4.2). Como no tienen cadena lateral, dejan una **superficie plana** que permite que dos hélices se acerquen mucho y se empaqueten por interacciones de van der Waals.

## 10.5 Proteínas intrínsecamente desordenadas (IDPs)

**No tienen una estructura tridimensional fija**: existen como un **conjunto de conformaciones** que se interconvierten continuamente (T1 p. 45).

¿Por qué no se pliegan? Tienen **secuencias de baja complejidad**: muy ricas en **Gln, Ser, Pro, Gly y Ala**, o en residuos cargados, y **pobres en residuos hidrofóbicos**. Sin residuos hidrofóbicos **no puede formarse un núcleo hidrofóbico**, y por tanto falta la principal fuerza que impulsa el plegamiento (apartado 1.1). Tienden a adoptar conformación **PPII**, y muchas **se pliegan al unirse a su diana** (**plegamiento acoplado a la unión**).

[[IMG img/emm01/f3_idp.jpg 100%]]

<p class="cap">Dibujo propio. Izquierda: una IDP no tiene una estructura, sino muchas: cada línea es una «foto» distinta de la misma cadena. Derecha: al unirse a su diana, el tramo que la toca se pliega (aquí en hélice) y el resto sigue desordenado.</p>

[[IMG img/emm01/d89.jpg 49%]] [[IMG img/emm01/d90.jpg 49%]]

<p class="cap">T1 p. 45: proteína Tau y distintos grados de desorden.</p>

💡 **Sale en los exámenes:** la **protimosina α** es una IDP. Así se reconoce una IDP con las técnicas de los otros temas (cada una la verás en su tema):

| Técnica | Qué se ve si es una IDP |
|---|---|
| CD | Mínimo hacia **200 nm** (*random coil*) |
| HSQC | Picos **poco dispersos**, entre 7,5 y 8,5 ppm de ¹H |
| NOE heteronuclear | Bajo o negativo (mucha flexibilidad) |
| SAXS (Kratky) | Una curva que **no baja** (no es globular) |

<div class="newpage"></div>

# 11.Chuleta: cómo identificar una estructura en 3D

## Paso 1: ¿qué colores hay?

| Lo que ves | Clase |
|---|---|
| Todo rojo (hélices) | **α** → paso 2A |
| Todo azul (hebras) | **β** → paso 2B |
| Una lámina azul **rodeada** de hélices rojas | **α/β** → paso 2C |
| Una zona roja **separada** de una zona azul | **α+β** |
| Casi todo gris, muy pequeña, con Cys en barras | **Proteína pequeña** (disulfuros) |

## Paso 2: ¿qué forma tiene?

**2A. Proteínas α:**

| Forma | Plegamiento |
|---|---|
| 4 hélices paralelas empaquetadas | **Haz de 4 hélices** (citocromo b562) |
| 2–3 hélices larguísimas enrolladas | **Superhélice / *coiled coil*** (cremallera de leucinas, queratina) |
| Globular, ~8 hélices cruzadas con un **hemo** | **Globina** (mioglobina, hemoglobina) |
| 7 hélices largas paralelas, de ~20 residuos | **Proteína de membrana α** (bacteriorrodopsina) |

**2B. Proteínas β:**

| Forma | Plegamiento |
|---|---|
| Cilindro o anillo de hebras, **sin hélices alrededor** | **Barril β** (GFP; si es enorme y de membrana, **porina**) |
| Palas dispuestas en círculo con un canal central | **Propulsor β** |
| Dos láminas enfrentadas | **Sándwich β: greca o *jelly roll*** (inmunoglobulina, cristalina, TNF, virus) |
| Prisma largo con hebras cortas apiladas | **Hélice β** (pectato liasa) |
| Cadena alargada y fina, sin estructura | **Colágeno** (si son 3 cadenas trenzadas) o **IDP** |

**2C. Proteínas α/β:**

| Forma | Plegamiento |
|---|---|
| Anillo de hélices con un barril de hebras dentro | **Barril TIM** |
| Tres capas: hélices-lámina-hélices | **Lámina abierta / Rossmann** (LDH, flavodoxina) |
| Herradura con hebras dentro y hélices fuera | **Herradura LRR** (inhibidor de ribonucleasa) |

## Paso 3: describir la estructura (la pregunta fija del examen)

<div class="idea" markdown="1">
**El profesor ha dicho que pondrá en todos los exámenes una pregunta como la 1.1 de Enero 2026:** te enseña la estructura de una proteína del PDB y te pide que la **describas**: «si es o no un oligómero, número de dominios por monómero, en qué clase de la clasificación estructural caerían sus dominios, etc.; y comente la figura en relación con los experimentos». Vale **0,5 puntos**, pero sale **siempre**, así que hay que llevarla automatizada. En el apartado 13 (Tipo C) tienes **15 ejercicios** de este tipo con proteínas reales de papers.
</div>

Contesta **siempre en este orden**. Son seis pasos y cada uno es una frase o dos.

**① ¿Es un oligómero?** Cuenta las **cadenas**: en las figuras suelen ir **cada una de un color**.

- **Monómero:** una sola cadena.
- **Oligómero:** varias cadenas unidas **sin enlaces covalentes**. Se nombra por el número de cadenas: **dímero** (2), **trímero** (3), **tetrámero** (4)…
- **Homo-** si las cadenas son **iguales** (homodímero de la triosafosfato isomerasa), **hetero-** si son **distintas** (la hemoglobina es un heterotetrámero **α₂β₂**: dos cadenas α y dos β).
- ⚠️ **La trampa del cristal:** el fichero del PDB guarda la **unidad asimétrica** del cristal, que puede tener **varias copias** de la proteína sin que sea un oligómero de verdad (el citocromo c de 3ZCF tiene 4 copias y es un monómero; la lignina peroxidasa de 1LGA tiene 2 y es un monómero). Lo que vale es la **unidad biológica**, la que existe en disolución. Si te dicen que es un oligómero, o ves que las cadenas tienen una **interfaz grande** y simétrica, lo es; si dudas, dilo y propón cómo comprobarlo: **SEC-MALS** o **ultracentrifugación** (Tema 2).

[[IMG img/emm01/d_tim.jpg 32%]] [[IMG img/emm01/d_omp.jpg 30%]] [[IMG img/emm01/d_hla.jpg 32%]]
<p class="cap">Tres oligómeros reales, cada cadena de un color. Izquierda: homodímero (triosafosfato isomerasa, 7TIM). Centro: homotrímero visto desde arriba (porina OmpK36, 6RCP). Derecha: heterotrímero (HLA-B27: cadena pesada en rojo, β2-microglobulina en turquesa y péptido en amarillo, 1HSA).</p>

**② ¿Cuántos dominios tiene cada cadena?** Un **dominio** es una parte de la cadena que se **pliega por su cuenta** y forma una **bola compacta** con su propio núcleo hidrofóbico (apartado 6.1). Para contarlos busca **bolas separadas** unidas por un **conector** (*linker*) o una bisagra. Si dos mitades se parecen mucho entre sí se llaman **lóbulos** (transferrina, calmodulina). Una proteína pequeña (< 100–150 residuos) suele tener **un solo dominio**.

**③ ¿De qué clase es cada dominio?** Usa la clasificación del apartado 6.2 (**α**, **β**, **α/β** o **α+β**) y, si lo reconoces, nombra el **plegamiento** o el **motivo** (globina, barril TIM, Rossmann, greca, *jelly roll*, hélice-giro-hélice…). Hazlo **dominio a dominio**: una misma cadena puede tener dominios de clases distintas (la LDH tiene un dominio de Rossmann α/β y otro α+β).

**④ ¿Tiene cofactores o ligandos?** Mira lo que va **en barras o esferas** y que no es proteína: hemo, metales, nucleótidos, azúcares, un péptido… Di tres cosas:

- **qué es** (hemo b, Cu, Ca²⁺, NAD…);
- **cómo se une**: **covalente** (el hemo c del citocromo c, por dos Cys) o **no covalente** (el hemo b de la hemoglobina y de las peroxidasas);
- **qué residuos lo sujetan** (ligandos del metal: His, Cys, Met, Asp/Glu).

**⑤ ¿Qué residuos te señalan?** Si la figura marca residuos concretos es **porque salen en los experimentos**: los **Trp** (y Tyr) son los fluoróforos de la **fluorescencia intrínseca** (Tema 3); los residuos catalíticos, los del sitio de unión o las mutaciones del paper. Di **dónde están** (enterrados o en la superficie, cerca de qué).

**⑥ Relaciónalo con los experimentos.** Es la parte que más se olvida y la que más puntos da. Usa esta tabla:

| Lo que ves en la estructura | La técnica que lo aprovecha |
|---|---|
| Muchas **hélices** (clase α) | **CD en el UV lejano**: mínimos a 208 y 222 nm |
| Mucha **lámina β** | **CD en el UV lejano**: mínimo hacia 217 nm |
| **Trp** (o Tyr) marcados | **Fluorescencia intrínseca**: informa de su entorno (terciaria) |
| **Hemo**, **Cu**, flavina… | **Absorción UV-visible** y **CD en el visible** (Tema 3); **XAS** para el metal (Tema 3) |
| Varias cadenas (oligómero) | **SEC-MALS**, **ultracentrifugación** o **DLS** (Tema 2) |
| Varios dominios o zonas flexibles | **SAXS** (Tema 4), **RMN** (Tema 7), **dinámica molecular** (Tema 8) |
| Un ligando, péptido o DNA unido | **ITC**, **SPR** (Tema 10), **RMN** (perturbación de desplazamientos químicos, Tema 7) |

**Frase molde de 10:** «Es un **[monómero / homodímero / heterotetrámero α₂β₂…]**. Cada cadena tiene **[n]** dominios: **[nombre]**, de clase **[α / β / α/β / α+β]**, con un plegamiento **[tipo]**. Tiene **[cofactor]** unido **[covalentemente / no covalentemente]** a **[residuos]**. En la figura se señalan **[residuos]**, que **[son los fluoróforos / el sitio activo / la mutación]** de los experimentos: **[técnica]** seguirá **[qué]**.»

<div class="newpage"></div>

# 12.Ejercicios de examen resueltos

Aquí solo están las preguntas y apartados de examen que **se pueden contestar con este tema**, tal cual salen y resueltos. Los apartados de otras técnicas (CD, fluorescencia, rayos X, DSC…) van en su tema.

#### Tipo A · Describir una estructura del PDB

##### EX-1 · Enero 2026, pregunta 1, apartado 1.1 (0,5 puntos) · Apotransferrina humana

Es la pregunta 1 del examen de Enero 2026 **tal cual**, con el apartado que es de este tema.

<div class="enun" markdown="1">
**1.** El equipo del Prof. Saptarshi Mukherjee (Pradesh, IN) ha estudiado la actividad tipo «*esterasa*» de la forma *apo* (sin hierro) de la transferrina sérica humana, cuya estructura se muestra a la derecha.

**1.1.** Describa la estructura de la proteína: si es o no un oligómero, número de dominios por monómero, en qué clase de la clasificación estructural caerían sus dominios estructurales, etc.; y comente la figura en relación con los experimentos que luego se muestran (ver 1.2). **(0,5 puntos)**
</div>

[[IMG img/emm01/ex_ene26_2hau.jpg 78%]]
<p class="cap">Figura del apartado 1.1: estructura de la apotransferrina humana (PDB 2HAU), tomada del original.</p>

###### Apartado 1.1: describir la estructura

**Cómo se hace:** sigue el paso 3 de la chuleta: oligómero, dominios, clase, cofactores, residuos señalados y relación con la técnica.

**Qué hay en la figura:** una sola cadena con **dos mitades**, el **lóbulo N** y el **lóbulo C**, unidas por un **conector** (*linker*). Cada lóbulo tiene **dos subdominios** (N1 y N2, C1 y C2), y entre ellos queda una **hendidura** donde se uniría el hierro (*Iron Binding Cleft*). Están marcados **8 triptófanos** en naranja.

[[IMG img/emm01/t_2hau_dom.jpg 80%]]

<p class="cap">2HAU coloreada por subdominios (rangos aproximados): N1 en amarillo, N2 en rosa, C1 en lila, C2 en turquesa, conector en gris y Trp en naranja.</p>

> **Respuesta de 10 (1.1):**
>
> - **Oligomerización:** la apotransferrina es un **monómero**: una sola cadena de unos 680 residuos.
> - **Dominios:** tiene **dos lóbulos** homólogos (N y C) unidos por un **conector** (*linker*), y **cada lóbulo tiene dos subdominios** (N1/N2 y C1/C2). En total, **4 dominios estructurales**.
> - **Clase:** cada subdominio es de clase **α/β**: una **lámina β central rodeada de hélices α**, del tipo lámina abierta.
> - **Hierro:** el hierro se une en la **hendidura entre los dos subdominios** de cada lóbulo. En la forma **apo** (sin hierro) la hendidura está **abierta**.
> - **Relación con los experimentos:** la figura señala los **8 Trp** (W8, W128 y W264 en el lóbulo N; W344, W358, W441, W460 y W550 en el C) porque son los **fluoróforos intrínsecos** que se siguen en la **fluorescencia** del apartado 1.2. Están repartidos por los cuatro subdominios y algunos cerca de las hendiduras, así que su fluorescencia cambia si los surfactantes alteran el plegamiento o se unen cerca. Como tiene muchas hélices y láminas, el **CD en el UV lejano** sirve para seguir los cambios de estructura secundaria.

⚠️ Los límites exactos de los subdominios del dibujo son aproximados. En el examen basta con decir que hay 2 lóbulos × 2 subdominios.

Los apartados **1.2 y 1.3** (CD y fluorescencia de Trp) no se pueden hacer con este tema: van resueltos en el **Tema 3**.

⚠️ **Error en las respuestas de compañeros** (Comp. p. 10): en el 1.1 ponen «2 dominios»; son 2 lóbulos con 2 subdominios cada uno, 4 en total.

#### Tipo B · Dibujar

##### EX-2 · 1.ª convocatoria 2024 · Dibujar tres aminoácidos

<div class="enun" markdown="1">
**2. DIBUJAR 3 AMINOÁCIDOS:** con carga; sin carga: polares; no polares: hidrófobo.

*(Es la pregunta tal como la recuerda una compañera en VIOQUE_2.pdf, p. 3; no tenemos el enunciado original del examen.)*
</div>

**Cómo se hace:** te piden **uno de cada grupo**: uno **con carga**, uno **polar sin carga** y uno **apolar (hidrófobo)**. Dibuja el **esqueleto común** igual en los tres y cambia solo la cadena lateral, y di en cada uno **por qué** es de ese grupo.

> **Respuesta de 10** (dibujo y explicación):
>
> - **Esqueleto común:** H₂N–Cα(H)(R)–COOH. Indica que es un **L-aminoácido** y que a pH 7 está como **zwitterión** (NH₃⁺ y COO⁻).
> - **Con carga: Asp**, R = –CH₂–**COO⁻**. Su carboxilo (pKa ≈ 3,9) está **desprotonado a pH 7**, con carga negativa. (También vale **Lys**, R = –(CH₂)₄–**NH₃⁺**, con carga positiva.)
> - **Polar sin carga: Ser**, R = –CH₂–**OH**. El O es más electronegativo que el H, así que el enlace O–H es un **dipolo** y puede hacer **puentes de H** (dador y aceptor), pero no se ioniza a pH 7.
> - **Apolar (hidrófobo): Val**, R = –CH(**CH₃**)₂. Solo tiene enlaces **C–H**, que no son polares: no hace puentes de H con el agua y tiende a quedar **enterrado** en el núcleo hidrofóbico.
>
> Los dibujos están en el apartado 2.5.

##### EX-3 · 1.ª convocatoria 2024 · Dibujar un motivo β-α-β

<div class="enun" markdown="1">
**3.** Dibuja patrón beta-hélice-beta e indica las restricciones conformacionales y las interacciones que se dan entre ellas.

*(Tal como la recuerda una compañera en VIOQUE_2.pdf, p. 4.)*
</div>

> **Respuesta de 10:** el dibujo del apartado 5.2 y estas ideas:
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
3. Hazte las cuatro preguntas del apartado 2.6 (anillo → azufre → punta → contar carbonos).

Las dos vistas son la misma molécula girada 45°: úsalas para ver lo que queda tapado en una.

> **Solución** (la que tiene la diapositiva, oculta en las casillas): **H – G – S – T – G – I – L – V**
>
> Razonado con las cuatro preguntas:
>
> - **1.º residuo:** ¿anillo? Sí, de 5 con dos N azules → **His**.
> - **2.º:** no cuelga nada → **Gly**.
> - **3.º:** sin anillo ni S; en la punta 1 O, y la cadena es recta (CH₂–OH) → **Ser**.
> - **4.º:** 1 O, pero con «Y» (un brazo OH y otro CH₃) → **Thr**.
> - **5.º:** nada → **Gly**.
> - **6.º:** solo gris; «Y» pegada al Cα con un brazo largo → **Ile**.
> - **7.º:** solo gris; un CH₂ y luego la «Y» → **Leu**.
> - **8.º:** solo gris; «Y» pegada al Cα, brazos cortos → **Val**.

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

#### Tipo D · Proteínas fibrosas

##### EX-6 · Péptidos de colágeno (ejercicio 14 de VIOQUE_3, apartado b)

Es una pregunta de examen que solo tenemos en foto (VIOQUE_3.pdf, p. 14). Aquí va el apartado que es de este tema.

<div class="enun" markdown="1">
El colágeno es el componente estructural más importante de la matriz extracelular. Dicha proteína presenta una triple hélice formada por tres cadenas polipeptídicas superenrolladas de largas repeticiones (G-X-Y). El equipo de Li y colaboradores han caracterizado distintos péptidos colágenomiméticos (CMPs) con permutaciones de la secuencia desde el punto de vista estructural.

**b)** ¿Qué aminoácidos aparecen en las repeticiones de la figura? **(0,5 puntos)**
</div>

**La figura del examen** (redibujada). La foto está muy borrosa: solo se copian la forma de las curvas y los rótulos que se leen.

[[IMG img/emm01/ex_colageno.jpg 88%]]
<p class="cap">Redibujo cualitativo de las figuras del ejercicio 14 de VIOQUE_3. (a) Desnaturalización seguida por CD a 225 nm: cada péptido pierde la triple hélice a su Tm. (c) Una barra por estructura de colágeno del PDB, agrupadas por el tipo de repetición. ⚠️ Los valores no se leen en la foto; que el péptido con PPG funda antes que el de GPO no se lee en la foto, lo sé de la bibliografía.</p>

**Cómo se lee para este apartado:** los rótulos de los grupos (abajo en la gráfica c) dicen qué repeticiones tienen los péptidos: **PPG** y **GPO**. Basta con traducir las letras.

> **Respuesta de 10 (b):** las repeticiones son **Gly-X-Y**, y en la figura aparecen como **PPG** y **GPO**: **G = glicina**, **P = prolina** y **O = 4-hidroxiprolina (Hyp)**. ⚠️ En la foto los rótulos se leen con dificultad; en estos estudios suelen usarse (PPG)ₙ, (POG)ₙ y (GPO)ₙ.
>
> - **Gly** está **cada tres residuos** porque en la triple hélice esa posición queda **en el eje, en el centro**, donde las tres cadenas se tocan: solo cabe un residuo **sin cadena lateral** (cualquier otro chocaría: **impedimento estérico**).
> - **Pro** y **Hyp** tienen el **anillo** que fija el ángulo φ y obligan a cada cadena a adoptar una hélice **levógira extendida de tipo poliprolina II**, que es la que se enrolla en la triple hélice.
> - La **Hyp** se forma por **hidroxilación postraduccional** de la Pro (necesita **vitamina C**) y su OH **estabiliza** la triple hélice (sobre todo en la posición Y).
> - **PPG** y **GPO** son las dos **Gly-X-Y** leídas desde otro punto: en PPG la Gly va al final, pero sigue estando **cada tres residuos** (…PPG PPG… = …P **G**PP **G**P…). Cambiar dónde empiezas a leer es la «permutación de la secuencia» del enunciado. La diferencia real es la posición **Y**: en PPG es **Pro** y en GPO es **Hyp**, que estabiliza más la triple hélice (por eso funde más tarde en la gráfica a).

Los apartados **a** (CD, Tema 3), **c** (factores B de rayos X, Tema 6) y **d** (DSC, Tema 9) no se pueden hacer con este tema: van en sus temas.

<div class="newpage"></div>

# 13.Ejercicios propuestos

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

#### Tipo C · Describe la estructura (la pregunta fija del examen, 0,5 puntos)

Es la pregunta que el profesor pone **en todos los exámenes** (Enero 2026, 1.1). Contesta siempre con los **6 pasos** del apartado 11 (paso 3): oligómero → dominios → clase → cofactores → residuos señalados → relación con los experimentos. Las proteínas son **reales** y el contexto sale del paper que se cita. Las figuras van como en el examen: cada cadena de un color, o rojo = hélice, turquesa = hebra y gris = lazo. Las soluciones, con la figura señalada, están en el apartado 14.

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

##### C4 · Plastocianina de álamo (PDB 1PLC)

<div class="enun" markdown="1">
La **plastocianina** transporta electrones en la fotosíntesis, del citocromo *f* al fotosistema I; el grupo del profesor estudia esta transferencia en Sevilla. Su estructura se resolvió a 1,33 Å (Guss, Bartunik y Freeman 1992, *Acta Cryst. B* 48, 790), y se muestra a la derecha. **Describa la estructura** de la proteína y coméntela en relación con el hecho de que la proteína oxidada es de un **color azul intenso**.
</div>

[[IMG img/emm01/d_pc.jpg 60%]]

##### C5 · Inhibidor de quimotripsina 2, CI2 (PDB 2CI2)

<div class="enun" markdown="1">
El **CI2** de la cebada es el modelo con el que el grupo de Alan Fersht estudió el **plegamiento en dos estados** (Tema 9), siguiendo la **fluorescencia de su único Trp**. Su estructura cristalina es la de McPhalen y James (1987, *Biochemistry* 26, 261). **Describa la estructura**: oligómero o no, número de dominios, clase estructural; y comente qué técnicas usaría para seguir su desplegamiento.
</div>

[[IMG img/emm01/d_ci2.jpg 52%]]

##### C6 · Homeodominio Engrailed (PDB 1ENH)

<div class="enun" markdown="1">
Religa y colaboradores (2005, *Nature* 437, 1053) estudian el plegamiento del **homeodominio Engrailed** de *Drosophila*, un dominio de **unión a DNA** de 61 residuos. Lo siguen por **CD a 222 nm** y por la **fluorescencia de su único Trp**, marcado en la figura. **Describa la estructura** y coméntela en relación con esos experimentos.
</div>

[[IMG img/emm01/e_enh.jpg 62%]]

##### C7 · Citocromo c humano (PDB 3ZCF)

<div class="enun" markdown="1">
Márquez y colaboradores (2021, *FEBS Open Bio* 11, 3304), del IIQ de Sevilla, estudian cómo la **acetilación de lisinas** cambia el **citocromo c** humano. Siguen su desplegamiento térmico por **CD en el UV lejano y en el visible** y por la **fluorescencia del Trp59**. El fichero 3ZCF tiene **4 cadenas**; la figura muestra la cadena A. **Describa la estructura** y coméntela en relación con esas técnicas.
</div>

[[IMG img/emm01/e_cyc.jpg 62%]]

##### C8 · Calmodulina (PDB 1CLL)

<div class="enun" markdown="1">
La **calmodulina** es el sensor de Ca²⁺ de las células eucariotas. La figura muestra su estructura cristalina con calcio (Chattopadhyaya et al. 1992, *J. Mol. Biol.* 228, 1177). Las esferas grises son iones. **Describa la estructura** (oligómero, dominios, clase, motivos, cofactores). En disolución, la RMN muestra que la hélice que une las dos mitades es **flexible**: ¿qué técnica de baja resolución usaría para ver cómo cambia la forma global al unir Ca²⁺?
</div>

[[IMG img/emm01/d_cam.jpg 62%]]

##### C9 · Lignina peroxidasa (PDB 1LGA)

<div class="enun" markdown="1">
La **lignina peroxidasa** (LiP) del hongo *Phanerochaete chrysosporium* degrada la lignina de la madera. La figura muestra la estructura de Poulos y colaboradores (1993, *J. Biol. Chem.* 268, 4429), con el grupo prostético en barras y dos iones en esferas. El fichero tiene **dos cadenas** en la unidad asimétrica; se muestra una. **Describa la estructura** y diga qué técnicas espectroscópicas aprovecharían su cofactor.
</div>

[[IMG img/emm01/d_lip.jpg 60%]]

##### C10 · Triosafosfato isomerasa de levadura (PDB 7TIM)

<div class="enun" markdown="1">
Davenport y colaboradores (1991, *Biochemistry* 30, 5821) resolvieron la **triosafosfato isomerasa** (TIM) unida a un análogo del estado de transición, el fosfoglicolohidroxamato (en barras). Cada cadena va de un color. **Describa la estructura**: oligomerización, dominios y clase de cada uno, y dónde está el sitio activo. ¿Cómo comprobaría en disolución el estado de oligomerización?
</div>

[[IMG img/emm01/d_tim.jpg 66%]]

##### C11 · Lactato deshidrogenasa de *Toxoplasma gondii* (PDB 1PZG)

<div class="enun" markdown="1">
Kavanagh, Elling y Wilson (2004, *Biochemistry* 43, 879) resolvieron la **lactato deshidrogenasa 1** (LDH1) del parásito *Toxoplasma gondii* con un análogo del NAD, el APAD (en barras). Es la misma estructura que usa el profesor en la diapositiva T1 p. 36. Cada cadena va de un color. **Describa la estructura**: oligomerización, número de dominios de cada cadena y su clase, y dónde se une el cofactor.
</div>

[[IMG img/emm01/d_ldh.jpg 60%]]

##### C12 · HLA-B27 (PDB 1HSA)

<div class="enun" markdown="1">
Madden y colaboradores (1992, *Cell* 70, 1035) resolvieron la molécula de histocompatibilidad **HLA-B27** con un péptido unido. El profesor usa complejos HLA–péptido en el Tema 8 (dinámica molecular). En la figura, cada cadena va de un color. **Describa la estructura**: cuántas cadenas hay y de qué tipo, dominios de cada una, su clase, y dónde se une el péptido.
</div>

[[IMG img/emm01/d_hla.jpg 60%]]

##### C13 · SET/TAF-Iβ (PDB 2E50)

<div class="enun" markdown="1">
**SET** (TAF-Iβ) es una **chaperona de histonas** con la que el grupo de Irene Díaz-Moreno (IIQ, Sevilla) ha visto que interacciona el citocromo c. Su estructura la resolvieron Muto y colaboradores (2007, *PNAS* 104, 4285). La unidad asimétrica tiene **4 cadenas**; la figura muestra dos, cada una de un color. **Describa la estructura** (oligomerización, dominios, clase) y diga qué le falta a la estructura cristalina si la proteína tiene una **cola C-terminal muy ácida** de unos 50 residuos que no se ve en el mapa de densidad.
</div>

[[IMG img/emm01/d_set.jpg 66%]]

##### C14 · Porina OmpK36 de *Klebsiella pneumoniae* (PDB 6RCP)

<div class="enun" markdown="1">
Wong y colaboradores (2019, *Nat. Commun.* 10, 3957) resolvieron la **porina OmpK36** de una cepa de *K. pneumoniae* resistente a carbapenémicos. La figura muestra la unidad biológica **vista desde fuera de la bacteria** (perpendicular a la membrana), cada cadena de un color. El fichero tiene 18 cadenas en la unidad asimétrica. **Describa la estructura** y explique por qué una **mutación que estrecha el poro** puede hacer a la bacteria resistente a un antibiótico.
</div>

[[IMG img/emm01/d_omp.jpg 52%]]

##### C15 · Represor del fago λ unido a su operador (PDB 1LMB)

<div class="enun" markdown="1">
Beamer y Pabo (1992, *J. Mol. Biol.* 227, 177) refinaron el complejo del **dominio N-terminal del represor λ** con su **DNA operador**. En la figura, cada cadena va de un color (dos de proteína y dos de DNA). **Describa la estructura**: oligomerización, clase, motivos y cómo reconoce el DNA. ¿Qué técnica usaría para medir la afinidad y la estequiometría de la unión?
</div>

[[IMG img/emm01/d_lam.jpg 62%]]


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

# 14.Soluciones de los ejercicios propuestos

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

> **C4 · Plastocianina:**

[[IMG img/emm01/d_pc_s.jpg 86% fija]]

> 1. **Oligómero:** **monómero** (una cadena de 99 residuos).
> 2. **Dominios:** **uno**, pequeño y compacto.
> 3. **Clase β:** un **sándwich β** de **8 hebras** en **dos láminas** enfrentadas, con topología de **greca** (plegamiento de cupredoxina). Solo hay una **hélice muy corta** (residuos 51–54) en un lazo, que no cambia la clase.
> 4. **Cofactor:** un **ion Cu** (cobre «azul», de **tipo 1**) unido de forma **no covalente** pero muy fuerte a **cuatro ligandos**: **His37**, **Cys84**, **His87** y **Met92**. Está en un **extremo** del sándwich, cerca de la superficie, por donde entran y salen los electrones.
> 5. **Residuos señalados:** los **cuatro ligandos del Cu**.
> 6. **Relación con el color azul:** el Cu²⁺ unido al **S de la Cys84** da una banda de **transferencia de carga S(Cys) → Cu** muy intensa hacia **600 nm**, que absorbe el naranja y deja pasar el azul. Esa banda se sigue por **absorción UV-visible** (y desaparece al reducirse a Cu⁺, que es incoloro), y el entorno del metal se estudia por **XAS** (Tema 3). Como es casi todo **lámina β**, su **CD en el UV lejano** tendrá un mínimo hacia **217 nm**.

> **C5 · CI2:**

[[IMG img/emm01/d_ci2_s.jpg 80% fija]]

> 1. **Oligómero:** **monómero** (64 residuos ordenados en el cristal, del 20 al 83; los 19 primeros están desordenados).
> 2. **Dominios:** **uno**.
> 3. **Clase α+β:** **una hélice α** (residuos 31–43) empaquetada contra una **lámina β mixta** (hebras paralelas y antiparalelas). La hélice y la lámina están **separadas en la secuencia** (no alternan), por eso es α+β y no α/β. El núcleo hidrofóbico queda entre la hélice y la lámina.
> 4. **Cofactores:** ninguno, y tampoco tiene disulfuros.
> 5. **Lazo reactivo:** el lazo largo que sobresale (con el enlace **Met59–Glu60**) es el que entra en el sitio activo de la proteasa como si fuera un sustrato, y así la inhibe.
> 6. **Técnicas:** el **único Trp (Trp24 en la numeración del cristal; Trp5 en la de 64 residuos que usa Fersht)**, en la primera hebra, queda **enterrado** contra el núcleo: su **fluorescencia** cambia mucho al desplegarse (estructura terciaria). El **CD en el UV lejano** sigue la hélice y la lámina (secundaria). Si los dos dan la **misma curva**, el desplegamiento es de **dos estados**, que es lo que se encontró con el CI2.

> **C6 · Homeodominio Engrailed:**

[[IMG img/emm01/e_enh_sol.jpg 80% fija]]

> 1. **Oligómero:** **monómero** (61 residuos).
> 2. **Dominios:** **uno**.
> 3. **Clase α:** **tres hélices** empaquetadas. Las hélices **2 y 3** forman un **hélice-giro-hélice** (HTH), el motivo de unión a DNA del apartado 5.2; la **hélice 3** es la **hélice de reconocimiento**, la que entra en el **surco mayor** del DNA. Antes de la hélice 1 hay un **brazo N-terminal** desordenado que, con DNA, entra en el surco menor.
> 4. **Cofactores:** ninguno.
> 5. **Trp48:** el **único Trp**, en la hélice 3 y **enterrado en el núcleo hidrofóbico** que forman las tres hélices.
> 6. **Técnicas:** al ser **todo α**, el **CD a 222 nm** mide cuánta **hélice** hay (secundaria). El **Trp48** solo tiene su fluorescencia «nativa» cuando las tres hélices están **empaquetadas** a su alrededor: informa de la **terciaria**. Comparar las dos curvas dice si se forman a la vez (dos estados) o no.

> **C7 · Citocromo c humano:**

[[IMG img/emm01/e_cyc_sol.jpg 90% fija]]

> 1. **Oligómero:** **monómero** (104 residuos). ⚠️ Las 4 cadenas de 3ZCF son **copias del cristal**, no un tetrámero.
> 2. **Dominios:** **uno**, globular.
> 3. **Clase α:** **5 hélices** (N-terminal, 50s, 60s, 70s y C-terminal; las N- y C-terminal empaquetadas entre sí) y muchos **lazos Ω** que envuelven el hemo. Las dos hebras β son muy cortas y no cambian la clase.
> 4. **Cofactor:** un **hemo c** unido **covalentemente** por dos enlaces **tioéter** con la **Cys14** y la **Cys17** (motivo CXXCH). El Fe tiene dos **ligandos axiales**: **His18** y **Met80**. El hemo queda en una **hendidura**, con un borde expuesto por donde entran y salen los electrones.
> 5. **Trp59:** el **único Trp**, **pegado al hemo**, que **apaga** su fluorescencia.
> 6. **Técnicas:** el **CD en el UV lejano** sigue las **hélices**; el **CD en el visible** sigue el **hemo**, que solo da señal de CD porque está en el entorno **quiral** de la proteína; la **fluorescencia del Trp59** sube cuando el Trp se **aleja del hemo** (al desplegarse la zona que los rodea).

> **C8 · Calmodulina:**

[[IMG img/emm01/d_cam_s.jpg 92% fija]]

> 1. **Oligómero:** **monómero** (148 residuos).
> 2. **Dominios:** **dos**, el **lóbulo N** y el **lóbulo C**, muy parecidos entre sí, unidos por una **hélice central** larga (en el cristal).
> 3. **Clase α:** cada lóbulo tiene **dos motivos mano EF** (*EF-hand*): **hélice–lazo–hélice**, con el Ca²⁺ unido en el lazo. En total, **4 manos EF**.
> 4. **Cofactores:** **4 Ca²⁺**, uno por mano EF, unidos de forma **no covalente** por los **carboxilatos** de Asp y Glu del lazo y por oxígenos del esqueleto.
> 5. **Lo señalado:** las esferas son los Ca²⁺.
> 6. **Técnicas:** como la hélice central es **flexible** en disolución, la forma global cambia; para verlo, la técnica de baja resolución es el **SAXS** (Tema 4), que da el **radio de giro** y la forma (más o menos alargada). Detalle útil: la calmodulina **no tiene Trp**, así que su fluorescencia intrínseca es la de sus **Tyr**.

> **C9 · Lignina peroxidasa:**

[[IMG img/emm01/d_lip_s.jpg 92% fija]]

> 1. **Oligómero:** **monómero** (unos 340 residuos). ⚠️ Las dos cadenas del fichero son copias del cristal.
> 2. **Dominios:** el hemo queda **entre dos dominios**, uno **distal** y otro **proximal** (el plegamiento típico de las peroxidasas de clase II).
> 3. **Clase α:** unas **8 hélices** principales; solo tiene alguna hebra corta suelta.
> 4. **Cofactores:**
>     - un **hemo b** unido de forma **no covalente** (sin tioéteres, al contrario que el citocromo c). El Fe tiene un **ligando proximal**, la **His176**, y por el lado **distal** queda libre para reaccionar con el H₂O₂; la **His47 distal** ayuda en esa reacción;
>     - **dos Ca²⁺** **estructurales**, uno en cada dominio, que estabilizan el plegamiento;
>     - **azúcares** (NAG): es una **glicoproteína**.
> 5. **Trp171:** está en la **superficie**; es donde se oxidan los sustratos grandes, como la lignina, que no caben en el bolsillo del hemo.
> 6. **Técnicas:** el hemo tiene la **banda Soret** (≈ 400 nm) y las bandas α/β en el visible: **absorción UV-visible** para seguir sus estados de oxidación, **CD en el visible** para el entorno del hemo y **XAS** para el Fe (Tema 3). El **CD en el UV lejano** dará el espectro de una proteína **α** (mínimos a 208 y 222 nm).

> **C10 · Triosafosfato isomerasa:**

[[IMG img/emm01/d_tim_s.jpg 100% fija]]
<p class="cap">Una de las dos cadenas, vista por el eje del barril, con el sitio activo señalado.</p>

> 1. **Oligómero:** **homodímero** (dos cadenas iguales de 247 residuos).
> 2. **Dominios:** **uno por cadena**.
> 3. **Clase α/β:** es el **barril TIM** (apartado 8.1), y esta enzima le da nombre: **8 hebras β paralelas** forman un barril por dentro y **8 hélices α** lo rodean por fuera, en **8 unidades β-α** seguidas.
> 4. **Ligando:** el **inhibidor** (PGH) está en el **extremo C-terminal de las hebras** del barril, que es donde está el **sitio activo** de todos los barriles TIM.
> 5. **Residuos del sitio activo:** **Lys12**, **His95** y **Glu165** (el catalítico); también se cierra encima un lazo móvil (el lazo 6).
> 6. **Estado de oligomerización en disolución:** **SEC-MALS** (debe dar ≈ 2 × 27 kDa ≈ 54 kDa) o **ultracentrifugación analítica** (Tema 2). En la SEC sola, la masa depende de la forma; el MALS da la masa **absoluta**.

> **C11 · Lactato deshidrogenasa:**

[[IMG img/emm01/d_ldh_s.jpg 74% fija]]

[[IMG img/emm01/d_ldh_m.jpg 74% fija]]
<p class="cap">Arriba: el tetrámero con sus cuatro subunidades. Abajo: una subunidad, con sus dos dominios y el análogo del NAD.</p>

> 1. **Oligómero:** **homotetrámero** (4 cadenas iguales de unos 330 residuos).
> 2. **Dominios:** **dos por cadena**: el dominio de **unión al NAD** y el dominio **catalítico**.
> 3. **Clase:** el dominio de unión al NAD es **α/β**, el **plegamiento de Rossmann** (apartado 8.2): una **lámina β paralela abierta** con hélices a los dos lados. El dominio catalítico es **α+β**.
> 4. **Cofactor:** el **APAD** (análogo del NAD) se une de forma **no covalente** en el **extremo C-terminal de las hebras** de la lámina de Rossmann, en la **hendidura entre los dos dominios**, junto al sustrato.
> 5. **Residuos:** no se señalan.
> 6. **Técnicas:** el oligómero se comprobaría por **SEC-MALS** (≈ 4 × 35 kDa ≈ 140 kDa). La unión del NAD(H) se puede seguir por la **fluorescencia del NADH** (se excita a 340 nm y emite hacia 460 nm) o por **ITC**.

> **C12 · HLA-B27:**

[[IMG img/emm01/d_hla_s.jpg 92% fija]]

> 1. **Oligómero:** **heterotrímero**: la **cadena pesada** (276 residuos), la **β2-microglobulina** (99 residuos) y el **péptido** (9 residuos). ⚠️ El fichero tiene dos complejos iguales en la unidad asimétrica.
> 2. **Dominios:** la cadena pesada tiene **tres**: **α1**, **α2** y **α3**. La β2-microglobulina es **un dominio**.
> 3. **Clase:**
>     - **α1 + α2** forman juntos una **plataforma**: una **lámina β de 8 hebras antiparalelas** (4 de cada dominio) que hace de **suelo**, con **dos hélices α largas** encima, una de cada dominio. Es **α+β**;
>     - **α3** y la **β2-microglobulina** son **dominios de tipo inmunoglobulina**: **sándwiches β** (clase **β**), con un disulfuro cada uno.
> 4. **Ligando:** el **péptido** se une **en la hendidura entre las dos hélices**, apoyado en la lámina β, de forma **no covalente** (puentes de H con sus extremos y bolsillos para sus cadenas laterales).
> 5. **Lo señalado:** cada cadena de un color en el enunciado.
> 6. **Técnicas:** la estabilidad del complejo con distintos péptidos se estudia por **dinámica molecular** (RMSD a lo largo de la trayectoria, Tema 8) y por **desnaturalización térmica** seguida por CD (Tema 9).

> **C13 · SET/TAF-Iβ:**

[[IMG img/emm01/d_set_s.jpg 96% fija]]

> 1. **Oligómero:** **homodímero**. ⚠️ Las 4 cadenas de la unidad asimétrica son **dos dímeros**.
> 2. **Dominios:** cada cadena tiene una **hélice N-terminal muy larga** (unos 55 residuos) y un dominio globular, la **«orejera»** (*earmuff*). El dímero tiene forma de **auriculares**: las dos hélices largas son la diadema y las dos orejeras, los cascos.
> 3. **Clase:** las dos hélices largas se empaquetan **en antiparalelo** formando una **superhélice** (*coiled coil*, apartado 7.2), que es la **interfaz de dimerización**. La orejera es **α+β** (una lámina β con hélices).
> 4. **Cofactores:** ninguno (la glucosa del fichero es del tampón de cristalización).
> 5. **Lo señalado:** las dos cadenas.
> 6. **Lo que falta:** la **cola C-terminal ácida** **no se ve** porque está **desordenada**: es una región **intrínsecamente desordenada** (apartado 10.5) que no tiene una posición fija en el cristal. Para estudiarla: **RMN** (picos poco dispersos, Tema 7), **SAXS** (Tema 4) o **CD** (mínimo hacia 200 nm).

> **C14 · Porina OmpK36:**

[[IMG img/emm01/d_omp_s.jpg 70% fija]]

[[IMG img/emm01/d_omp_side.jpg 48% fija]]
<p class="cap">Arriba: el trímero visto desde fuera de la bacteria. Abajo: un monómero visto de lado (dentro de la membrana).</p>

> 1. **Oligómero:** **homotrímero** (3 cadenas iguales de unos 350 residuos). ⚠️ Las 18 cadenas del fichero son **6 trímeros**.
> 2. **Dominios:** **uno por cadena**.
> 3. **Clase β:** cada monómero es un **barril β** de **16 hebras antiparalelas** (apartado 10.4): una **proteína de membrana β**, de la **membrana externa** de las bacterias gramnegativas. Por fuera del barril quedan residuos **hidrofóbicos** (tocan los lípidos) y por dentro, **polares** (tocan el agua del poro).
> 4. **Cofactores:** ninguno.
> 5. **Lo señalado:** cada cadena de un color; cada monómero tiene **su propio poro**.
> 6. **Resistencia:** los antibióticos como los carbapenémicos **entran** en la bacteria **por estos poros**. Si una mutación **estrecha el poro** (en estas cepas, en el lazo que se mete dentro del barril), entra **menos antibiótico** y la bacteria resiste más, aunque también le entran peor los nutrientes.

> **C15 · Represor λ con su operador:**

[[IMG img/emm01/d_lam_s.jpg 92% fija]]

> 1. **Oligómero:** el dominio N-terminal del represor es un **homodímero** unido a un **DNA de doble cadena** (las otras dos cadenas).
> 2. **Dominios:** **uno por cadena de proteína** (residuos 1–92).
> 3. **Clase α:** **5 hélices** por monómero. Las hélices **2 y 3** forman un **hélice-giro-hélice** (HTH): la **hélice 3** (de **reconocimiento**) entra en el **surco mayor** y lee las bases. La **hélice 5** de cada monómero se empaqueta con la del otro: es la **interfaz del dímero**. El **brazo N-terminal** abraza el DNA por el otro lado.
> 4. **Ligando:** el **DNA operador**. Como es **palindrómico**, cada monómero reconoce una mitad, separadas por una vuelta de hélice: así las dos hélices de reconocimiento entran en **dos surcos mayores seguidos** del mismo lado.
> 5. **Lo señalado:** cada cadena de un color.
> 6. **Afinidad y estequiometría:** **ITC** (Tema 10), que da la **K<sub>D</sub>**, la **n** (estequiometría) y el **ΔH** en un solo experimento. También vale la **SPR** (K<sub>D</sub> y cinéticas).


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

> **E3:** los diagramas del apartado 5.2.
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

**Recuento del tema:** 6 ejercicios de examen resueltos (Enero 2026 1.1, 2 de 2024, los 2 tests de las diapositivas y el apartado b del colágeno) y 46 ejercicios propuestos (6 de aminoácidos, 16 de estructuras, 15 de describir la estructura, 1 de Ramachandran y 8 preguntas cortas).

<div class="newpage"></div>

# 15.Extra: gráficas de los apuntes de compañeros que no salen en las diapositivas

<div class="idea" markdown="1">
Estas gráficas están en el apartado «Tema 1» de los apuntes de una compañera (*Gráficas analizadas*), pero **no aparecen en las diapositivas del profesor** y no se vieron en clase. Van aquí **por si acaso**, porque el profesor puede sacar cualquier gráfica de un paper. Están **explicadas desde cero**, igual que las del resto del tema. ⚠️ Todo este apartado es materia que **no dio en clase**.

Las de **dinámica molecular** de esos mismos apuntes (oligoglicina y vimentina estirada) irán en el **Tema 8**, que es donde se explica la técnica.
</div>

## 15.1 La paradoja de la cisteína

**De dónde sale.** Los paneles A y B son de **Marino y Gladyshev (2010) *J. Mol. Biol.* 404, 902**. Miraron miles de estructuras del PDB para ver **dónde se colocan** los átomos de cada aminoácido y **qué carga parcial** tienen. El panel C es una curva típica de valoración de un tiol (⚠️ los apuntes no dicen de qué paper sale).

[[IMG img/emm01/pf_cys.jpg 100% fija]]
<p class="cap">(A) % de veces que cada átomo de la cadena aparece enterrado; (B) carga parcial de cada átomo; (C) absorbancia a 240 nm frente al pH para tres tioles con distinto pK<sub>a</sub>. Valores aproximados, redibujados.</p>

**Cómo se lee el panel A.** En el eje X están los **átomos** de la cadena, desde el esqueleto (N, C, Cα) hasta la punta de la cadena lateral (Cβ, γ, δ, ε). En el eje Y, el **% de veces que ese átomo está enterrado**, es decir, escondido del agua dentro de la proteína. Cada línea es un aminoácido. La **Cys** (naranja) es la línea **más alta** en todos los átomos: es el residuo que **más se entierra**, más incluso que la Met o la Ala. La **Ser** (azul), que es polar, es la más baja: suele estar en la superficie.

**Cómo se lee el panel B.** Ahora el eje Y es la **carga parcial** de cada átomo: cuánto tira de los electrones (negativo) o cuánto los cede (positivo). Los átomos del esqueleto (N, C, O, Cα) son iguales en todos. Lo interesante es el final: la **Cys** (naranja) y la **Ser** (azul) tienen **casi la misma distribución de cargas**, con el **S** y el **O** de la punta negativos, mientras que la **Ala** (verde), apolar, no tiene ese átomo polar.

**La paradoja.** Por el panel A, la Cys parece **hidrofóbica** (se esconde dentro). Por el panel B, su química se parece a la de un residuo **polar**, la Ser. Entonces, ¿por qué casi no hay Cys en la superficie? La explicación de los autores es que la evolución **las ha quitado de la superficie** porque el **–SH es muy reactivo**: en la superficie se oxidaría y formaría disulfuros donde no toca. No se esconde por ser apolar, sino por ser **peligrosa**.

**Cómo se lee el panel C.** El –SH de la Cys es un **ácido débil**: R–SH ⇄ R–S⁻ + H⁺. Solo la forma **desprotonada (tiolato, R–S⁻)** absorbe a **240 nm**, así que la absorbancia a 240 nm mide **cuánto tiolato hay**. Cada curva es una **valoración**: a pH bajo casi todo está como R–SH (absorbancia baja) y a pH alto como R–S⁻ (absorbancia alta). El **punto medio** de cada curva es su **pK<sub>a</sub>** (6; 7,5 y 8,5).

**Cuánto tiolato hay a pH 7.** Con Henderson-Hasselbalch, la fracción de R–S⁻ es 1/(1 + 10<sup>pKa − pH</sup>):

- con **pK<sub>a</sub> = 6**: 1/(1 + 10<sup>−1</sup>) = **0,91**, es decir, el **91 %** está como tiolato;
- con **pK<sub>a</sub> = 8,5** (el de una Cys libre en agua, aproximadamente): 1/(1 + 10<sup>1,5</sup>) = **0,03**, solo el **3 %**.

**Para qué sirve.** La forma **reactiva** (nucleófila) es la **R–S⁻**. Una enzima que usa una Cys en su centro activo le **baja el pK<sub>a</sub>** (rodeándola de cargas positivas, por ejemplo) para que a pH fisiológico casi toda esté como tiolato y sea mucho más reactiva.

> **Si te lo preguntan:** la Cys es el residuo **más enterrado** (panel A), pero su distribución de cargas es la de un residuo **polar** como la Ser (panel B). Su escasez en la superficie no se debe a que sea hidrofóbica, sino a su **reactividad**. Su reactividad depende de la fracción de **tiolato**, que se mide por la **absorbancia a 240 nm** frente al pH: el punto medio da el **pK<sub>a</sub>**, y cuanto más bajo es, más tiolato hay a pH 7 y más reactiva es la Cys.

## 15.2 Hidrofobicidad medida en una membrana (Wimley y White)

**De dónde sale.** **Wimley y White (1996) *Nat. Struct. Biol.* 3, 842**. Es el mismo paper de la escala de hidropatía de la diapositiva T1 p. 8 (apartado 2.4), pero estas tres gráficas no están en la diapositiva. Midieron cuánto le cuesta a un péptido pequeño pasar de una **membrana** (vesículas del lípido POPC) al **agua**: la **energía libre de transferencia, ΔG**.

[[IMG img/emm01/pf_ww.jpg 100% fija]]
<p class="cap">(A) Péptidos Ac-Trp-Leu<sub>m</sub>: ΔG frente a la longitud; (B) escala de interfase de cada residuo; (C) escala de interfase frente a la de octanol. Valores de las tablas de Wimley y White (⚠️ en C, los de octanol pueden variar unas centésimas).</p>

**El signo de ΔG (bicapa → agua).** Si es **positivo**, sacar el péptido de la membrana **cuesta** energía: el péptido **prefiere la membrana**. Si es **negativo**, prefiere el **agua**.

**Cómo se lee el panel A.** Usan péptidos con un Trp y un número creciente de **Leu** (AcWL<sub>m</sub>). Cada punto es un péptido; en el eje X, su longitud, y en el Y, su ΔG. Los puntos caen en una **recta**: **cada Leu que añades suma lo mismo**, unos **+0,56 kcal/mol**. Eso demuestra que la hidrofobicidad es **aditiva**: se puede dar un valor a **cada residuo** y sumarlos.

**Cómo se lee el panel B.** Es la escala que sale de esas medidas: una barra por residuo, ordenadas de más negativa a más positiva.

- A la **derecha** (positivas, prefieren la membrana) están los **aromáticos**: **Trp** (el que más), Phe y Tyr.
- A la **izquierda** (negativas, prefieren el agua) están los **cargados**: Glu⁻, Asp⁻, Lys⁺, His⁺ y Arg⁺.
- En el **centro** (cerca de 0), los polares sin carga y los pequeños.

**¿Por qué el Trp es el que más?** Porque esta escala no mide el centro de la membrana, sino su **interfase**: la zona de las **cabezas polares** de los lípidos, que es mitad polar y mitad apolar. El Trp encaja perfecto: su anillo, grande y apolar, se mete entre las colas, y el **N–H del indol** forma puentes de H con los fosfatos y el agua de la superficie.

**Cómo se lee el panel C.** Cada punto es un residuo. En el eje X, su ΔG medido con **octanol** (el disolvente apolar clásico, el de la diapositiva); en el Y, su ΔG en la **interfase** de la membrana. Los puntos siguen una recta, pero con **pendiente ≈ 0,5**: la interfase es **la mitad de hidrofóbica** que el octanol. El punto que más se sale es el **enlace peptídico** (triángulo): en octanol cuesta mucho (−1,15 kcal/mol) y en la interfase casi nada (−0,12), porque en la interfase puede seguir haciendo **puentes de H** con el agua y las cabezas polares.

**Consecuencia.** Como al enlace peptídico le cuesta poco estar en la interfase, los péptidos se **pegan** a la superficie de la membrana, y allí tienden a formar **hélices α**, que emparejan todos sus C=O y N–H.

> **Si te lo preguntan:** el ΔG de transferencia es **aditivo** (cada Leu suma ≈ 0,56 kcal/mol). En la **interfase** de la membrana los más favorecidos son los **aromáticos**, sobre todo el Trp, y los menos, los **cargados**. La interfase es la mitad de hidrofóbica que el octanol, y el **enlace peptídico** se tolera mucho mejor en ella: por eso los péptidos se unen a la superficie de las membranas formando hélices.

⚠️ Los apuntes dicen que el octanol «no revela los resultados correctos». Es más exacto decir que el octanol es un buen modelo del **centro** de la bicapa, pero **no de la interfase**.

## 15.3 Metaloproteasas y zinc: el «interruptor de cisteína» y el TIMP

**De qué va.** Las **metaloproteasas de matriz** (MMP) son proteasas que cortan proteínas de la matriz extracelular, como el colágeno. Tienen en su centro activo un **Zn²⁺** sujeto por **tres His**, dentro del motivo **HExxHxxGxxH**. Para cortar, el Zn necesita un **cuarto ligando**: una **molécula de agua**, que, activada por el Zn y el **Glu** del motivo, **ataca el enlace peptídico** del sustrato. Las figuras son de dos estructuras del PDB de la **MMP-3**: **1SLM** (la enzima inactiva, con su propéptido) y **1UEA** (la enzima unida a su inhibidor natural, el **TIMP-1**). Las he dibujado y he medido las distancias en los propios ficheros.

**La proenzima (1SLM): el «interruptor de cisteína».** La enzima se fabrica con un trozo extra, el **propéptido**, que tiene una **Cys** (la Cys75). En la figura de la derecha se ve que el **S de esa Cys** está pegado al Zn, a **2,2 Å** (es un enlace de coordinación): ocupa el **sitio del agua**. Sin agua no hay ataque, y la enzima está **inactiva** (es un **zimógeno**). Cuando se corta el propéptido, la Cys se suelta, entra el agua y la enzima se **«enciende»**. Por eso se llama **interruptor de cisteína** (*cysteine switch*).

[[IMG img/emm01/r_mmp_pro.jpg 49%]] [[IMG img/emm01/r_mmp_pro_zoom.jpg 49%]]
<p class="cap">1SLM: proMMP-3 completa (propéptido en amarillo) y su centro activo. Distancias al Zn²⁺: tres N de His a 1,8–1,9 Å y el S de la Cys75 a 2,2 Å.</p>

**El inhibidor (1UEA).** El TIMP-1 es una proteína que mete su **extremo N-terminal** en la hendidura de la MMP. Su primer residuo, la **Cys1**, se une al Zn con **dos átomos a la vez**: el **N del grupo amino terminal** (2,2 Å) y el **O de su C=O** (2,1 Å). Es una **quelación bidentada**, que **desplaza el agua catalítica**. Además, el resto del TIMP **tapa la hendidura** por donde entraría el sustrato.

[[IMG img/emm01/r_mmp_timp.jpg 49%]] [[IMG img/emm01/r_mmp_timp_zoom.jpg 49%]]
<p class="cap">1UEA: MMP-3 (rojo) con TIMP-1 (azul) y su centro activo. Distancias al Zn²⁺: tres N de His a 2,0–2,3 Å, el N del extremo NH₂ de la Cys1 del TIMP a 2,2 Å y el O de su C=O a 2,1 Å.</p>

> **Si te lo preguntan:** el Zn²⁺ catalítico de las MMP está unido a **tres His** y necesita un **agua** como cuarto ligando para hidrolizar el enlace peptídico. En la **proenzima**, el S de una **Cys del propéptido** ocupa ese sitio y la enzima está inactiva (interruptor de cisteína). El **TIMP** inhibe uniendo **directamente al Zn** el NH₂ y el C=O de su Cys1, desplazando el agua, y tapando la hendidura.

⚠️ **Error en los apuntes de compañeros:** dicen que el TIMP bloquea el sitio activo «**sin unirse directamente al zinc**». En la estructura 1UEA se ve que **sí se une** directamente, con dos átomos de su Cys1.

## 15.4 Los aminoácidos como vectores

**De qué va.** ⚠️ Los apuntes no dicen de qué paper sale y no he encontrado la figura original. Lo que explican es una forma de **convertir una secuencia en números** para compararla. Esta figura es un **ejemplo mío** de cómo se construye, no la figura original:

[[IMG img/emm01/pf_vect.jpg 88% fija]]
<p class="cap">(A) Cada aminoácido como un vector cuyas coordenadas son dos propiedades suyas (hidropatía de Kyte-Doolittle y volumen); (B) suma acumulada de la hidropatía a lo largo de una secuencia de ejemplo.</p>

**Cómo se lee el panel A.** Cada aminoácido es una **flecha** que sale del origen. La coordenada X es su **hidropatía** y la Y, su **volumen**. Los **hidrofóbicos** (I, V, L, F, en naranja) apuntan a la **derecha**; los **cargados y polares** (R, K, D, E, N, Q, en azul), a la **izquierda**. Los más **grandes** (W, Y, R) son las flechas más **altas**. Aminoácidos parecidos tienen flechas **parecidas**.

**Cómo se lee el panel B.** Se recorre la secuencia **sumando** la propiedad de cada residuo, uno tras otro. El eje X es la **posición** en la secuencia y el Y, la **suma acumulada**. Un tramo que **sube** es una zona **hidrofóbica** (por ejemplo, un segmento que se entierra o que atraviesa la membrana); un tramo que **baja**, una zona **polar**.

**Para qué sirve.** Si haces el recorrido de la **misma proteína en varias especies** y salen **casi iguales**, la proteína tiene un **patrón de propiedades conservado** en la evolución: aunque cambien residuos concretos, se cambian por otros **parecidos** (de flecha parecida), y se conservan el plegamiento y la función. Las pequeñas diferencias son las **mutaciones** de cada rama evolutiva.

> **Si te lo preguntan:** representar cada aminoácido como un **vector de propiedades fisicoquímicas** (hidropatía, volumen…) permite convertir una secuencia en un **perfil numérico**. Si los perfiles de una proteína en varias especies son casi iguales, las sustituciones son **conservativas** y la estructura y la función se conservan.
