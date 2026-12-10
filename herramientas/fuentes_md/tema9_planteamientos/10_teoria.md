<div class="newpage"></div>

## 1. Equilibrio dinámico (diap. 3-4)

Un sistema está en **equilibrio dinámico** cuando **dos procesos contrarios** ocurren **a la vez y a la misma velocidad**. El ejemplo de la diapositiva 3 es un **líquido en un recipiente cerrado**: unas moléculas escapan al vapor y otras vuelven al líquido. Cuando se van tantas como vuelven, la cantidad de vapor ya no cambia.

[[IMG img/t9_T_dinamico.svg 100%]]

En una reacción pasa lo mismo (diap. 4, síntesis del metanol):
- **Al principio** solo hay reactivos: solo va la reacción **directa** (→), y va rápida.
- En cuanto se forma algo de producto, empieza la **inversa** (←).
- La directa **se frena** (quedan menos reactivos) y la inversa **se acelera** (hay más productos).
- Cuando **las dos velocidades se igualan**, las cantidades **dejan de cambiar**: es el **equilibrio químico**. Se escribe con **doble flecha** ⇌.

**Ojo:** en el equilibrio las concentraciones son **constantes**, no **iguales**. Y dependen de lo que pusiste al principio (diap. 4).

**Analogía:** una escalera mecánica de subida y otra de bajada con la misma gente pasando por minuto. La gente no para de moverse, pero en cada piso siempre hay el mismo número de personas.

### Pregunta de teoría de examen · apartado 1

##### T9-1.1 · Segundo parcial, 19 de enero de 2012 (ej. 1d) · ¿Qué gráfico es correcto?

[[SOL|Enunciado (PDF de exámenes; no trae solución)| 21:300-478]]

**Lo que te preguntan:** te dan tres gráficas de cómo cambian con el tiempo las presiones de SO₂, O₂ y SO₃ hasta llegar al equilibrio, y tienes que decir cuál puede ser verdad para 2 SO₂ + O₂ ⇌ 2 SO₃ con Kp = 4,5.

**Respuesta: el gráfico 1 (el de la izquierda).**

**Cómo leer cada gráfica:** cada línea es la presión de un gas. Al principio (izquierda) cambian; cuando se vuelven **planas**, se ha llegado al equilibrio. Para saber si una gráfica es posible hay que mirar **dos cosas**.

**① ¿Cambian en la proporción de la reacción?** (es el momento «reacciona»). La reacción dice: por cada **2** de SO₂ que se gastan, se gasta **1** de O₂ (la **mitad**) y se forman **2** de SO₃. Así que lo que baja el O₂ tiene que ser **la mitad** de lo que baja el SO₂, y lo que sube el SO₃ tiene que ser **igual** a lo que baja el SO₂.
- **Gráfico 2:** el SO₂ y el O₂ empiezan en 2 y el **O₂ baja más que el SO₂**. Imposible: el O₂ tiene que bajar la mitad. ✗
- **Gráfico 3:** el SO₂ baja 1 (de 2 a 1), el O₂ baja 0,5 (de 2 a 1,5) y el SO₃ sube 1. La proporción está bien ✓, pero falta la segunda comprobación.
- **Gráfico 1:** el SO₂ empieza en 2 y el O₂ en 1. El SO₂ baja ≈ 1,2, el O₂ ≈ 0,6 y el SO₃ sube ≈ 1,2 ✓.

**② ¿Se cumple la K al final?** (es el momento «equilibrio»). Con las presiones de la parte plana:

$$K_p = \dfrac{P_{SO_3}^2}{P_{SO_2}^2\cdot P_{O_2}}$$

- **Gráfico 3:** 1² / (1²·1,5) = 0,67. No es 4,5 ✗. Esa gráfica se para antes de tiempo: aún tendría que seguir formando SO₃.
- **Gráfico 1:** hago la tabla empezando con 2 y 1 atm (se gastan 2y de SO₂ e y de O₂, y se forman 2y de SO₃) y busco la y que da 4,5. Sale y ≈ 0,58: P(SO₃) = 1,16, P(SO₂) = 0,84 y P(O₂) = 0,42 → 1,16²/(0,84²·0,42) = 4,5 ✓. Justo lo que se ve en el gráfico 1.

**Lo que tienes que llevarte:** una gráfica de equilibrio se comprueba con **la estequiometría** (cuánto cambia cada uno) y con **la K** (dónde se para).

## 2. La constante de equilibrio (diap. 5-8)

Da igual lo que pongas al principio: en el equilibrio, las concentraciones siempre cumplen **una relación fija**, la **constante de equilibrio** (diap. 5).

[[IMG img/t9_T_K.svg 100%]]

- **Kc:** con **concentraciones** (mol/L) en el equilibrio. Supone comportamiento **ideal** (coeficiente de actividad γ = 1). La de verdad, la **termodinámica (Keq)**, usa **actividades** (a = γ·[ ]); por eso **no tiene unidades** (diap. 5). La actividad es la del Tema 8.
- **Depende de cómo escribas la reacción** (diap. 6): si doblas los coeficientes, la K se eleva al cuadrado; si le das la vuelta, es 1/K; si sumas dos reacciones, multiplicas sus K. Ejemplo de la diapositiva: 2 N₂O + O₂ → 4 NO sale de sumar (2 N₂O → 2 N₂ + O₂) y dos veces (N₂ + O₂ → 2 NO), así que **K = K(a)·K(b)²**.

**Reacción** 2 N₂O (g) → 2 N₂ (g) + O₂ (g) · 2 N₂ (g) + 2 O₂ (g) → 4 NO (g) · 2 N₂O (g) + O₂ (g) → 4 NO (g) (suma: K = K(a)·K(b)²)

### Kp: con presiones (diap. 7)

Si todo es gas, puedo usar las **presiones parciales**. Como P = (n/V)·R·T = [ ]·R·T, cada concentración se cambia por P/(RT) y sale:

$$K_p = K_c\,(R\,T)^{\Delta n}$$

[[IMG img/t9_T_Kp.svg 100%]]

### Grado de disociación α (diap. 8)

En una **disociación** (una molécula se rompe en dos o más), **α** es la fracción de lo que pusiste que se ha roto. α pequeño → casi no se ha roto nada. Lo que **queda sin romper** es **1 − α**.

[[IMG img/t9_T_alfa.svg 100%]]

## 3. Significado del valor numérico de K (diap. 9)

**Solo entran en la K las cosas cuya concentración o presión puede cambiar:** gases y especies disueltas. Un **sólido** o un **líquido puro** tiene siempre la misma «concentración» (por mucho que eches, sigue siendo sólido puro), así que **no aparece en la K**. Ejemplo de la diapositiva:

**Reacción** C (s) + O₂ (g) → CO₂ (g) (Kp = P(CO₂)/P(O₂): el carbono sólido no entra)

[[IMG img/t9_T_valorK.svg 100%]]

Los valores de K de las reacciones químicas suelen estar entre **10⁻¹⁰ y 10¹⁰** (diap. 9).

[[IMG img/t9_T_solidos.svg 100%]]

⚠️ El dibujo de los dos recipientes (poco o mucho sólido, misma presión de CO₂) no está en las diapositivas; es la consecuencia directa de que el sólido no entre en la K, y es justo lo que preguntan en examen.

## 4. Predicción del sentido del cambio: Q (diap. 10)

Si la reacción **todavía no** está en equilibrio, calculo **Q (cociente de reacción)**: la misma expresión que la K, pero con las concentraciones **de ahora**.

[[IMG img/t9_T_QK.svg 100%]]

- **Q = K:** está en equilibrio.
- **Q < K** (o Q = 0 porque no hay productos): va hacia la **derecha** (directa).
- **Q > K** (o Q = ∞ porque no hay reactivos): va hacia la **izquierda** (inversa).

**Truco para no liarte:** Q tiene los productos arriba. Si Q es más pequeño que K, es que **faltan productos**: se forman.

## 5. Le Châtelier (diap. 11-16)

**Si perturbas un equilibrio, el sistema responde llegando a un nuevo equilibrio que contrarresta en parte la perturbación** (diap. 11). Tres cosas lo perturban: **las cantidades, la presión o el volumen, y la temperatura**.

### 5.1 Cambio las cantidades (diap. 12)

[[IMG img/t9_T_lech_cant.svg 100%]]

Si añado SO₃ (un producto), Q se hace mayor que K, y la reacción va **hacia la izquierda** gastando parte del SO₃ que añadí, hasta que Q vuelve a valer K. **La K no cambia**: solo cambian las cantidades.

### 5.2 Cambio la presión o el volumen (diap. 13-14)

La presión se puede cambiar de **tres maneras** (diap. 13), y **no todas mueven el equilibrio**:

| Cómo cambio la presión | ¿Se mueve? |
|---|---|
| Añado o quito un **reactivo o producto gaseoso** | Sí: es el caso 5.1 |
| Añado un **gas inerte** (He, N₂ si no reacciona) **sin cambiar el volumen** | **No**: las presiones parciales de cada gas no cambian |
| **Cambio el volumen** del recipiente | **Sí**: hacia el lado con menos moles de gas si lo reduzco |

[[IMG img/t9_T_lech_V.svg 100%]]

**¿Por qué cambiar el volumen mueve el equilibrio?** En la Kc del SO₃ (diap. 14), si escribo cada concentración como n/V, sobra un **V** arriba:

$$K_c = \dfrac{(n_{SO_3})^2}{(n_{SO_2})^2\,n_{O_2}}\cdot V$$

Si V baja de 10 L a 1 L, para que K siga igual la fracción de moles tiene que **subir 10 veces**: tiene que haber **más SO₃**. Es decir: va hacia el lado con **menos moles de gas** (2 SO₃ frente a 3 de reactivos).

[[IMG img/t9_T_lech_inerte.svg 100%]]

⚠️ El caso del **globo** (presión fija: al meter gas, el volumen crece) no está en las diapositivas, pero ha caído en examen (T9-5.9). La clave: lo que importa no es la presión total, sino **si cambian las presiones parciales (o las concentraciones) de los gases que reaccionan**.

### 5.3 Cambio la temperatura (diap. 15) y el catalizador (diap. 16)

**La temperatura es lo único que cambia el valor de K.**

[[IMG img/t9_T_lech_T.svg 100%]]

**Cuánto** cambia la K lo dice la **ecuación de van't Hoff**, que sale de juntar ΔG° = ΔH° − TΔS° y ΔG° = −RT·ln K, suponiendo que ΔH° y ΔS° no cambian con la temperatura (diap. 15):

$$\ln\dfrac{K_{eq}(T_1)}{K_{eq}(T_2)} = \dfrac{\Delta H^0}{R}\left(\dfrac{1}{T_2} - \dfrac{1}{T_1}\right)$$

[[IMG img/t9_T_vanthoff.svg 100%]]

**Catalizador (diap. 16):** acelera la reacción **en los dos sentidos por igual**. El equilibrio se alcanza **antes**, pero es **el mismo**: ni cambia la composición ni la K.

### Preguntas de teoría de examen · apartado 5

**El método para TODAS estas preguntas** (piensa en el recipiente):
1. **¿Qué se ha tocado?** Una cantidad, el volumen, un gas inerte o la temperatura.
2. **¿Afecta a algo que esté en la K?** Si es un **sólido** o un **líquido puro**, no. Si es un **gas inerte a volumen fijo**, no.
3. Si afecta: **¿Q ya no vale K?** Entonces el equilibrio va hacia donde Q vuelva a valer K (o, si es la T, **cambia la K**).

##### T9-5.1 · Segundo parcial, 18 de enero de 2011 (ej. 1c, test) · P₄ + H₂: reduzco el volumen

<div class="enun" markdown="1">
En el equilibrio P₄ (s) + 6 H₂ (g) ⇌ 4 PH₃ (g), ΔH = 21,6 kJ/mol. Si el volumen del sistema se reduce, ¿cuál es **falso**? · La cantidad de H₂ disminuye · La cantidad de PH₃ aumenta · La cantidad de P₄ disminuye · La cantidad de P₄ no cambia
</div>

**Lo que te preguntan:** en P₄ (s) + 6 H₂ (g) ⇌ 4 PH₃ (g), si reduzco el volumen, ¿cuál de las cuatro frases es **falsa**?

**Respuesta: «la cantidad de P₄ no cambia» es la falsa.**

**Explicado con el método** (¿qué toco?, ¿afecta a la K?, ¿hacia dónde va?):
1. **Qué toco:** el volumen. Al hacerlo más pequeño, los gases se aprietan y su presión sube.
2. **Hacia dónde va:** el sistema intenta bajar esa presión, y la forma de hacerlo es tener **menos moléculas de gas** (diap. 14). Cuento solo los **gases**: a la izquierda hay **6** (H₂; el P₄ es sólido y no cuenta) y a la derecha **4** (PH₃). Va hacia la **derecha**.
3. **Qué pasa con cada uno** al ir a la derecha:
    - el H₂ se gasta: **disminuye** (verdadera);
    - el PH₃ se forma: **aumenta** (verdadera);
    - el P₄ también es un reactivo y **se gasta**: **disminuye** (verdadera).
4. Por tanto «el P₄ no cambia» es la **falsa**.

**La trampa:** el P₄ es sólido y **no entra en la K**, pero eso no quiere decir que no reaccione. Si la reacción avanza hacia la derecha, se gasta P₄ como cualquier reactivo. «No entra en la K» significa que su **cantidad no afecta** al equilibrio, no que no cambie.

##### T9-5.2 · Convocatoria de febrero, 3 de febrero de 2011 (ej. 1d, test) · H₂S + I₂

<div class="enun" markdown="1">
Sobre el equilibrio H₂S (g) + I₂ (s) ⇌ 2 HI (g) + S (s), ΔH° = 73,6 kJ/mol, ¿cuál es **falso**? · Un aumento del volumen produce un aumento de la cantidad de azufre · Un aumento de la temperatura favorece la formación de HI · Una disminución del volumen produce un aumento de la cantidad de yodo (I₂) · Si se añade más azufre, el equilibrio se desplazará hacia la izquierda
</div>

**Lo que te preguntan:** en H₂S (g) + I₂ (s) ⇌ 2 HI (g) + S (s), con ΔH° > 0, ¿cuál de las cuatro frases es **falsa**?

**Respuesta: «si se añade más azufre, el equilibrio se desplazará hacia la izquierda» es la falsa.**

**Primero, cuento los gases:** a la izquierda, **1** (H₂S; el I₂ es sólido); a la derecha, **2** (HI; el S es sólido). Y ΔH° > 0: hacia la derecha es **endotérmica**.

**Ahora cada frase:**
- **«Un aumento del volumen produce un aumento de la cantidad de azufre»:** más volumen → los gases tienen más sitio y su presión baja → el sistema va hacia **más gas** → **derecha** → se forma S. **Verdadera.**
- **«Un aumento de la temperatura favorece la formación de HI»:** al calentar, el equilibrio va hacia el lado que **gasta calor** (el endotérmico), que es la derecha → se forma HI. **Verdadera.**
- **«Una disminución del volumen produce un aumento de la cantidad de I₂»:** menos volumen → hacia **menos gas** → **izquierda** → se forma I₂. **Verdadera.**
- **«Si se añade más azufre, se desplaza hacia la izquierda»:** el S es **sólido**. Los sólidos no entran en la K (su «concentración» es siempre la misma), así que añadir más **no cambia Q**: Q sigue valiendo K y **no se mueve**. **Falsa.**

**Para recordarlo:** echar o quitar un sólido (mientras quede algo) **no mueve** el equilibrio.

##### T9-5.3 · Convocatoria de junio, 17 de junio de 2011 (ej. 1e, test) · NaHCO₃: reduzco el volumen

<div class="enun" markdown="1">
En el equilibrio 2 NaHCO₃ (s) ⇌ Na₂CO₃ (s) + CO₂ (g) + H₂O (g), si el volumen del sistema se reduce, ¿cuál es **falso**? · La cantidad de Na₂CO₃ disminuye · La cantidad de CO₂ disminuye · La cantidad de NaHCO₃ no varía · La cantidad de NaHCO₃ aumenta
</div>

**Lo que te preguntan:** en 2 NaHCO₃ (s) ⇌ Na₂CO₃ (s) + CO₂ (g) + H₂O (g), si reduzco el volumen, ¿cuál es **falsa**?

**Respuesta: «la cantidad de NaHCO₃ no varía» es la falsa.**

**Explicado paso a paso.**
1. **Cuento los gases:** a la izquierda, **0** (solo hay un sólido); a la derecha, **2** (CO₂ y H₂O).
2. **Reduzco el volumen:** suben las presiones del CO₂ y del H₂O. El sistema va hacia **menos gas**: la **izquierda**.
3. **Qué pasa al ir a la izquierda:** el CO₂, el H₂O y el Na₂CO₃ reaccionan entre sí y forman NaHCO₃:
    - el Na₂CO₃ **disminuye** (verdadera);
    - el CO₂ **disminuye** (verdadera);
    - el NaHCO₃ **aumenta** (verdadera).
4. Por tanto, «el NaHCO₃ no varía» es la **falsa**.

**Fíjate:** como Kp = P(CO₂)·P(H₂O) solo tiene gases, al final las presiones vuelven a sus valores de antes. Lo que cambia es **cuánto hay de cada sólido**.

##### T9-5.4 · Convocatoria de febrero, 5 de diciembre de 2011 (ej. 1f, test) · KHCO₃: aumento el volumen

<div class="enun" markdown="1">
En el equilibrio 2 KHCO₃ (s) ⇌ K₂CO₃ (s) + CO₂ (g) + H₂O (g), si el volumen del sistema aumenta, ¿cuál es **falso**? · La cantidad de K₂CO₃ aumenta · La cantidad de H₂O disminuye · La cantidad de CO₂ aumenta · La cantidad de KHCO₃ disminuye
</div>

**Lo que te preguntan:** en 2 KHCO₃ (s) ⇌ K₂CO₃ (s) + CO₂ (g) + H₂O (g), si **aumento** el volumen, ¿cuál es **falsa**?

**Respuesta: «la cantidad de H₂O disminuye» es la falsa.**

**Explicado paso a paso.** Es la pregunta anterior al revés (es la misma reacción, con potasio).
1. **Gases:** 0 a la izquierda, 2 a la derecha.
2. **Aumento el volumen:** los gases tienen más sitio y sus presiones bajan. El sistema intenta recuperarlas formando **más gas**: va a la **derecha**.
3. **Al ir a la derecha:**
    - se forma K₂CO₃: **aumenta** (verdadera);
    - se forma H₂O: **aumenta**, no disminuye (**falsa**);
    - se forma CO₂: **aumenta** (verdadera);
    - se gasta KHCO₃: **disminuye** (verdadera).

**Para recordarlo:** más volumen ⟶ lado con **más** moles de gas; menos volumen ⟶ lado con **menos**.

##### T9-5.5 · Convocatoria de febrero, 6 de febrero de 2012 (ej. 1a) · SO₃: volumen y nitrógeno

<div class="enun" markdown="1">
En un recipiente cerrado se establece la reacción 2 SO₂ + O₂ ⇌ 2 SO₃ (K = 4). ¿En qué sentido se desplazará el equilibrio si: i) se aumenta la presión reduciendo el volumen del recipiente, y ii) se aumenta la presión introduciendo nitrógeno gaseoso?
</div>

**Lo que te preguntan:** en 2 SO₂ + O₂ ⇌ 2 SO₃, ¿hacia dónde va si subo la presión **de dos formas distintas**: i) apretando el recipiente, ii) metiendo N₂?

**Respuesta:** i) hacia la **derecha**; ii) **no se mueve**. Subir la presión no siempre mueve el equilibrio: depende de **cómo** la subas.

**i) Reduzco el volumen** (diap. 14):
1. Gases: 2 + 1 = **3** a la izquierda, **2** a la derecha.
2. Al apretar, todas las presiones parciales suben. El sistema intenta aliviarlo teniendo **menos moléculas de gas** → **derecha** → se forma SO₃.
3. Con números: las concentraciones se multiplican por el mismo factor, y como arriba hay 2 y abajo 3, Q **baja** por debajo de K → avanza a la derecha.

**ii) Meto N₂ con el volumen fijo** (diap. 13):
1. El N₂ no reacciona con nadie (es **inerte**).
2. La presión **total** sube, porque ahora hay más moléculas en el recipiente.
3. Pero cada gas sigue teniendo **los mismos moles en el mismo volumen**: su concentración y su **presión parcial no cambian**. La K solo mira las de SO₂, O₂ y SO₃, así que **Q sigue valiendo K** → **no se mueve**.

**Imagínatelo:** en una habitación con 10 personas entran 10 más que no hablan con nadie. La habitación está más llena, pero las conversaciones de los 10 primeros siguen igual.

##### T9-5.6 · Segundo parcial, 15 de enero de 2013 (ej. 1a) · CaCO₃ a 1000 °C

<div class="enun" markdown="1">
En un recipiente se introduce un poco de CaCO₃ y se cierra. Al calentar a 1000 °C se establece el equilibrio CaCO₃ (s) ⇌ CaO (s) + CO₂ (g), ΔH° = 178 kJ/mol. ¿Cómo se modifica el equilibrio si: i) disminuye la temperatura; ii) aumenta la presión introduciendo N₂ (g); iii) se retira un poco de CaO (s); iv) aumenta la presión disminuyendo el volumen del recipiente?
</div>

**Lo que te preguntan:** en CaCO₃ (s) ⇌ CaO (s) + CO₂ (g), con ΔH° = 178 kJ/mol, ¿qué pasa si i) enfrío, ii) meto N₂, iii) quito CaO, iv) reduzco el volumen?

**Antes de nada:** solo hay un gas, así que **Kp = P(CO₂)**. El equilibrio es «la presión de CO₂ tiene que valer Kp».

**Respuesta, una a una:**
- **i) Enfrío → izquierda, y la K baja.** La reacción es endotérmica (ΔH° > 0): hacia la derecha **gasta calor**. Si quito calor, el equilibrio va hacia el lado que lo **suelta**, la izquierda. Es el único cambio que **cambia la K**: a menos temperatura, Kp más pequeña → en el nuevo equilibrio hay **menos CO₂**.
- **ii) Meto N₂ → no se mueve.** Volumen fijo: la P(CO₂) no cambia, así que sigue valiendo Kp.
- **iii) Quito un poco de CaO → no se mueve.** Es sólido, no está en la K. Mientras quede algo de CaO, da igual cuánto.
- **iv) Reduzco el volumen → izquierda.** Al apretar, la P(CO₂) sube por encima de Kp. Para bajarla, parte del CO₂ se junta con CaO y forma CaCO₃ (izquierda), hasta que la P(CO₂) **vuelve a valer Kp**. Al final, la **misma presión** de CO₂ que antes, pero **menos moles** de CO₂ (porque el volumen es menor) y más CaCO₃.

##### T9-5.7 · Segundo parcial, 14 de enero de 2014 (ej. 1a) · NaHCO₃ en el horno

<div class="enun" markdown="1">
En un recipiente se introduce un poco de NaHCO₃ y se cierra. Al calentar en un horno se establece el equilibrio 2 NaHCO₃ (s) ⇌ Na₂CO₃ (s) + H₂O (g) + CO₂ (g), ΔH° > 0. ¿Cómo se modifica el equilibrio si: i) aumenta la presión introduciendo N₂ (g); ii) se retira un poco de sólido; iii) aumenta la presión disminuyendo el volumen del recipiente; iv) se abre el recipiente?
</div>

**Lo que te preguntan:** en 2 NaHCO₃ (s) ⇌ Na₂CO₃ (s) + H₂O (g) + CO₂ (g), con ΔH° > 0, ¿qué pasa si i) meto N₂, ii) quito sólido, iii) reduzco el volumen, iv) abro el recipiente?

**Antes de nada:** **Kp = P(H₂O)·P(CO₂)** (los sólidos no entran).

**Respuesta, una a una:**
- **i) N₂ a volumen fijo → no se mueve.** No cambia ninguna presión parcial.
- **ii) Quito sólido → no se mueve**, siempre que quede algo de los dos sólidos.
- **iii) Reduzco el volumen → izquierda.** Suben las presiones de los gases y el sistema va hacia **menos gas** (0 a la izquierda frente a 2 a la derecha): se forma NaHCO₃.
- **iv) Abro el recipiente → derecha, y no para nunca.** Momento a momento:
    1. Al abrir, el CO₂ y el H₂O **se escapan** al aire.
    2. Sus presiones bajan, Q < K, y la reacción va a la **derecha** para reponerlos.
    3. Pero lo que se forma **también se escapa**. Nunca consigue llegar a Q = K.
    4. Resultado: **todo el NaHCO₃ acaba descomponiéndose**.

⚠️ Así funciona la levadura química (bicarbonato) en el horno: el CO₂ que suelta hace subir la masa.

**La idea clave del iv):** un equilibrio solo existe en un **recipiente cerrado**. Si un producto gaseoso se va, la reacción sigue hasta el final.

##### T9-5.8 · Primera convocatoria, 6 de febrero de 2015 (ej. 1d) · CaO + CO₂ ⇌ CaCO₃

<div class="enun" markdown="1">
Si se establece en un recipiente cerrado el equilibrio CaO (s) + CO₂ (g) ⇌ CaCO₃ (s), ΔH = −177,6 kJ/mol, ¿hacia dónde se desplaza si: (i) aumenta la temperatura; (ii) disminuye la proporción CaO/CaCO₃; (iii) aumenta el volumen del recipiente?
</div>

**Lo que te preguntan:** en CaO (s) + CO₂ (g) ⇌ CaCO₃ (s), con ΔH = −177,6 kJ/mol, ¿hacia dónde va si (i) caliento, (ii) cambia la proporción de sólidos, (iii) aumento el volumen?

**Antes de nada:** es la reacción del T9-5.6 **al revés**. Aquí el CO₂ es **reactivo**, así que Kp = 1/P(CO₂), y la reacción hacia la derecha es **exotérmica**.

**Respuesta, una a una:**
- **(i) Caliento → izquierda** (se suelta CO₂). Hacia la derecha la reacción **suelta** calor; si le doy calor, el equilibrio va hacia el lado que lo **gasta**, la izquierda. La K cambia (baja), y en el nuevo equilibrio hay **más** CO₂.
- **(ii) Cambio la proporción CaO/CaCO₃ → no se mueve.** Los dos son **sólidos**: no entran en la K. Mientras haya de los dos, su proporción da igual.
- **(iii) Aumento el volumen → izquierda.** Al tener más sitio, la P(CO₂) baja por debajo de la del equilibrio. Para recuperarla, se descompone CaCO₃ y suelta CO₂ (izquierda, el lado con **más gas**: 1 frente a 0), hasta que la P(CO₂) vuelve a su valor.

**Truco:** cuando solo hay un gas, piensa siempre «¿la presión de ese gas está por encima o por debajo de la del equilibrio?». Si está por debajo, el equilibrio produce más gas; si está por encima, lo gasta.

##### T9-5.9 · Segunda convocatoria, 10 de septiembre de 2015 (ej. 1d) · N₂O₄ en un globo

<div class="enun" markdown="1">
Se establece el equilibrio N₂O₄ (g) ⇌ 2 NO₂ (g) en el interior de un globo parcialmente lleno. ¿Hacia dónde se desplaza el equilibrio si se inyecta nitrógeno para terminar de inflar dicho globo? Justifica la respuesta.
</div>

**Lo que te preguntan:** en N₂O₄ (g) ⇌ 2 NO₂ (g) dentro de un **globo**, ¿hacia dónde va si meto N₂ para terminar de inflarlo?

**Respuesta: hacia la derecha (se forma más NO₂).**

**Explicado momento a momento.**
1. **La trampa:** un globo **no es un recipiente rígido**. Su goma hace que la presión de dentro sea más o menos la de fuera. Si meto gas, el globo **se hincha**: lo que cambia es el **volumen**.
2. **Meto N₂:** el N₂ no reacciona, pero ocupa sitio y el globo crece. Ahora el N₂O₄ y el NO₂ tienen **más volumen** para ellos: sus concentraciones y sus **presiones parciales bajan** (la presión total es la misma, pero ahora parte de ella la hace el N₂).
3. **Es como aumentar el volumen:** el sistema intenta recuperar presión formando **más moléculas de gas**. Gases: 1 a la izquierda, 2 a la derecha → **derecha**, se forma NO₂ (dibujo del apartado 5.2).

**Compáralo con el T9-5.5 ii):** en un recipiente **rígido**, meter un gas inerte **no** mueve el equilibrio, porque el volumen no cambia. En un globo **sí**, porque el volumen crece. ⚠️ Esta comparación es mía: las diapositivas solo tratan el recipiente rígido.

##### T9-5.10 · Primera convocatoria, 3 de febrero de 2016 (ej. 1b) · El cobalto: rosa o azul

<div class="enun" markdown="1">
En la reacción [Co(H₂O)₆]²⁺ (rosa) + 4 Cl⁻ ⇌ CoCl₄²⁻ (azul) + 6 H₂O, ΔH° > 0. Si partimos de una disolución de color burdeos (entre rosa y morado) con aproximadamente la misma concentración de [Co(H₂O)₆]²⁺ y CoCl₄²⁻, ¿qué color adoptará si: (i) se calienta; (ii) se añade NaCl; (iii) se añade AgNO₃ (Kps(AgCl) = 1,8·10⁻¹⁰)?
</div>

**Lo que te preguntan:** en [Co(H₂O)₆]²⁺ (rosa) + 4 Cl⁻ ⇌ CoCl₄²⁻ (azul) + 6 H₂O, con ΔH° > 0, partiendo de una disolución burdeos (mitad y mitad), ¿qué color se ve si (i) caliento, (ii) añado NaCl, (iii) añado AgNO₃?

**La clave:** el color te dice **hacia dónde va**. Si se forma más CoCl₄²⁻, se ve **azul**; si se forma más [Co(H₂O)₆]²⁺, se ve **rosa**. El burdeos es la mezcla de los dos.

**Respuesta, una a una:**
- **(i) Caliento → azul.** ΔH° > 0: hacia la derecha **gasta calor**. Al darle calor, va a la derecha → más CoCl₄²⁻ → azul. (Al enfriar, vuelve a rosa.)
- **(ii) Añado NaCl → azul.** El NaCl se disuelve en Na⁺ y Cl⁻. El Cl⁻ es un **reactivo**: si añado reactivo, el equilibrio lo gasta yendo a la derecha → azul.
- **(iii) Añado AgNO₃ → rosa.** Aquí está el truco: el Ag⁺ **no** está en el equilibrio, pero se lleva por delante el Cl⁻, porque forma AgCl, un sólido muy insoluble (Kps = 1,8·10⁻¹⁰ es muy pequeño: precipita casi todo el Cl⁻).

**Reacción** Ag⁺ (ac) + Cl⁻ (ac) → AgCl (s) (le roba el Cl⁻ al equilibrio del cobalto)

Sin Cl⁻, el equilibrio pierde un reactivo y va a la **izquierda** para reponerlo → más [Co(H₂O)₆]²⁺ → **rosa** (y además se ve un precipitado blanco de AgCl).

(El agua es el disolvente, un líquido puro: no entra en la K.)

##### T9-5.11 · Primera convocatoria, 1 de febrero de 2017 (ej. 1d) · CaCO₃ con válvula

<div class="enun" markdown="1">
En un recipiente cerrado que dispone de una válvula de salida se establece el equilibrio a 1000 °C: CaCO₃ (s) ⇌ CaO (s) + CO₂ (g) (ΔH > 0). ¿Hacia dónde se desplaza el equilibrio si se añade CaO? ¿Y si se abre la válvula durante unos segundos?
</div>

**Lo que te preguntan:** en CaCO₃ (s) ⇌ CaO (s) + CO₂ (g), en un recipiente con válvula, ¿qué pasa si añado CaO? ¿Y si abro la válvula unos segundos?

**Antes de nada:** Kp = P(CO₂).

**Respuesta:**
- **Añadir CaO → no se mueve.** Es sólido, no entra en la K: la P(CO₂) sigue valiendo Kp.
- **Abrir la válvula unos segundos → derecha.** Momento a momento:
    1. Abro: se escapa parte del CO₂. Su presión **baja** por debajo de Kp.
    2. Cierro: el sistema ya no está en equilibrio (Q < K). Se descompone más CaCO₃ y suelta CO₂: va a la **derecha**.
    3. Para cuando la P(CO₂) vuelve a valer **exactamente Kp** (la temperatura no ha cambiado).
    4. Al final: **la misma P(CO₂)** que antes, pero **menos CaCO₃ y más CaO** (el CO₂ que se escapó ha salido, en el fondo, del CaCO₃).

**Diferencia con el T9-5.7 iv):** allí el recipiente se queda **abierto** y la reacción no para nunca. Aquí se abre unos segundos y se vuelve a cerrar, así que se llega a un **nuevo equilibrio**.

##### T9-5.12 · Primera convocatoria, 5 de febrero de 2018 (ej. 1e) · CuO: helio y CO

<div class="enun" markdown="1">
Se establece el equilibrio 4 CuO (s) ⇌ 2 Cu₂O (s) + O₂ (g) en un recipiente cerrado a 1000 °C. ¿Hacia dónde se desplazará el equilibrio si se añade He para aumentar la presión? ¿Y si se añade CO (g) (2 CO + O₂ → 2 CO₂)?
</div>

**Lo que te preguntan:** en 4 CuO (s) ⇌ 2 Cu₂O (s) + O₂ (g), ¿hacia dónde va si añado He para subir la presión? ¿Y si añado CO, que reacciona con el O₂?

**Antes de nada:** Kp = P(O₂). Solo importa la presión de oxígeno.

**Respuesta:**
- **He → no se mueve.** El helio es **inerte** (no reacciona) y el recipiente es cerrado (volumen fijo). Sube la presión total, pero la **P(O₂) no cambia**, así que Q sigue valiendo K. (Es lo mismo que el N₂ del T9-5.5 ii.)
- **CO → derecha.** El CO no está en el equilibrio, pero **se come el O₂**:

**Reacción** 2 CO (g) + O₂ (g) → 2 CO₂ (g) (el CO se come el O₂ del equilibrio)

Momento a momento: al gastarse O₂, su presión baja por debajo de Kp. El equilibrio repone el O₂ que le quitan yendo a la **derecha**: se descompone más CuO en Cu₂O. Si hay mucho CO, puede acabar descomponiéndose todo el CuO.

**Es el mismo truco que el AgNO₃ del cobalto (T9-5.10):** añadir algo que **reacciona con una especie del equilibrio** es como **quitar** esa especie.

##### T9-5.13 · Prácticas: Primera convocatoria, 5 de febrero de 2018 (ej. 2) y Primera convocatoria, 12 de febrero de 2021 (ej. 2) · Cromato y dicromato

<div class="enun" markdown="1">
Escribe las reacciones implicadas en el equilibrio cromato–dicromato tanto en medio ácido como en básico. Indica cuál será el comportamiento de una disolución de cromato potásico al añadir primero NaOH 1 M y luego HCl 1 M. ¿Y si partes de una disolución de dicromato potásico? (2021: si se parte de cromato y se añade ácido, ¿qué colores se esperan?)
</div>

**Lo que te preguntan:** las reacciones del equilibrio cromato–dicromato en ácido y en básico, y qué color se ve si a cromato (o a dicromato) le añades primero NaOH y luego HCl.

⚠️ Es de las prácticas de laboratorio, no de las diapositivas.

**Respuesta.** Es **un solo equilibrio**, y lo mueve la cantidad de H⁺:

**Reacción** 2 CrO₄²⁻ (amarillo) + 2 H⁺ → Cr₂O₇²⁻ (naranja) + H₂O (en medio ácido) · Cr₂O₇²⁻ (naranja) + 2 OH⁻ → 2 CrO₄²⁻ (amarillo) + H₂O (en medio básico)

**Cómo pensarlo:**
- El **H⁺** es un **reactivo** para pasar de cromato a dicromato. Si añado ácido (HCl, más H⁺), va hacia el **dicromato: naranja**.
- El **OH⁻** se come los H⁺ (forma agua). Quitar H⁺ hace que vaya hacia el **cromato: amarillo**.

**Momento a momento:**
- **Cromato (amarillo):**
    1. + NaOH: ya está del lado del cromato; quitar H⁺ no cambia nada → **sigue amarillo**.
    2. + HCl: el ácido neutraliza primero el NaOH, y cuando sobra H⁺ va hacia el dicromato → **naranja**.
- **Dicromato (naranja):**
    1. + NaOH: el OH⁻ quita H⁺ → hacia el cromato → **amarillo**.
    2. + HCl: vuelven a sobrar H⁺ → **naranja** otra vez.

**2021 (cromato + ácido):** se pasa del **amarillo al naranja**.

**Lo que demuestra:** el equilibrio es **reversible**: puedes ir y volver tantas veces como quieras cambiando la cantidad de H⁺.

## 6. Cálculos de equilibrio (diap. 17-19)

**Los 7 pasos de la diapositiva 17:**
1. **Ajustar** la reacción.
2. **Condiciones iniciales** (concentraciones o presiones).
3. **Sentido del cambio** (Q frente a K).
4. Llamar **x** a lo que cambia hasta el equilibrio.
5. Escribir **las concentraciones en el equilibrio** en función de x (la tabla).
6. Escribir **la expresión de K** (con los coeficientes).
7. **Resolver** para x.

[[IMG img/t9_T_pasos.svg 100%]]

**El ejemplo de las diapositivas 18-19:** 0,0240 mol de N₂O₄ en 0,372 L a 25 °C.

**Reacción** N₂O₄ (g) → 2 NO₂ (g) (en equilibrio: N₂O₄ ⇌ 2 NO₂)

| | N₂O₄ | NO₂ |
|---|---|---|
| Inicio (mol) | 0,0240 | 0 |
| Cambio | −x | +2x |
| Equilibrio | 0,0240 − x | 2x |

$$K_c = \dfrac{[\text{NO}_2]^2}{[\text{N}_2\text{O}_4]} = \dfrac{\left(\dfrac{2x}{0{,}372}\right)^2}{\dfrac{0{,}0240 - x}{0{,}372}} \quad\Rightarrow\quad x = 3{,}00\cdot 10^{-3}\ \text{mol} \quad\Rightarrow\quad n(\text{N}_2\text{O}_4) = 0{,}0210\ \text{mol}$$

⚠️ **Errata de la diapositiva 18:** pone K = 4,61·10³, pero con su propia solución sale **4,61·10⁻³**. Compruébalo: [NO₂] = 0,00600/0,372 = 0,01613 M; [N₂O₄] = 0,0210/0,372 = 0,05645 M → 0,01613²/0,05645 = 4,61·10⁻³.

**Cuidado con los moles y los litros:** la K va con **concentraciones**. Si la tabla está en moles, divide entre V **dentro** de la K (como en la diapositiva). Si V = 1 L, moles = concentración.

## 7. ⚠️ Reparto entre dos disolventes (extracción)

⚠️ **No está en las diapositivas del Tema 9**, pero cae en examen (2019, 2025) y está en el **Seminario 4**. Es un equilibrio más: el **soluto** pasa de un disolvente a otro que **no se mezcla** con el primero (agua y CS₂, agua y CCl₄…), hasta que se reparte de forma fija.

**Reacción** I₂ (agua) → I₂ (orgánico) (en equilibrio: K_D = [I₂]org / [I₂]agua)

[[IMG img/t9_T_reparto.svg 100%]]

- El I₂ es **apolar**: en agua se disuelve poco y en disolventes orgánicos apolares, mucho. Por eso K_D es **grande** (85, 420…).
- K_D compara **concentraciones**, no masas: si pongo poco orgánico, se lleva menos masa de la que diría la K.
- El **embudo de decantación**: echo las dos fases, agito (el soluto pasa de una a otra), dejo reposar (dos capas) y saco la de abajo (la más densa: CS₂ y CCl₄ son más densos que el agua).
- **Varias extracciones con poco disolvente sacan más que una con mucho** (P9-11).

### Pregunta de teoría de examen · apartado 7

##### T9-7.1 · Prácticas: Primera convocatoria, 6 de febrero de 2015 (ej. 1) · El coeficiente de reparto

<div class="enun" markdown="1">
¿Qué es el coeficiente de reparto y qué utilidad tiene en una separación por extracción?
</div>

**Lo que te preguntan:** qué es el coeficiente de reparto y para qué sirve al separar algo por extracción.

**Respuesta:** es la **constante de equilibrio** del paso de un soluto entre dos disolventes **que no se mezclan**:

$$K_D = \dfrac{[\text{soluto}]_{\text{disolvente 1}}}{[\text{soluto}]_{\text{disolvente 2}}} \quad\text{(en el equilibrio, a una T dada)}$$

**Explicado momento a momento** (con el embudo de decantación):
1. Tengo el soluto en un disolvente (por ejemplo, I₂ en agua). Añado otro disolvente que **no se mezcla** con él (CCl₄): se forman dos capas.
2. **Agito:** el soluto pasa de una capa a otra en los dos sentidos.
3. **Equilibrio:** llega un momento en que pasa lo mismo en los dos sentidos. Entonces las dos concentraciones están en una **proporción fija**: esa proporción es K_D. No depende de cuánto soluto haya, solo del soluto, de los disolventes y de la temperatura.

**Utilidad:**
- Si K_D es **grande** para el compuesto que quiero sacar (el I₂ es apolar y está mucho más a gusto en CCl₄), al agitar **pasa casi todo al segundo disolvente**. Separo las capas abriendo la llave del embudo y ya lo tengo separado del resto.
- Si los demás compuestos tienen K_D **pequeña**, se quedan en el agua: así separo unos de otros.
- Conociendo K_D puedo **calcular cuánto se extrae** y decidir cuántas extracciones hacen falta. Es mejor hacer **varias extracciones con poco disolvente** que una con mucho (problema P9-11).

<div class="newpage"></div>
