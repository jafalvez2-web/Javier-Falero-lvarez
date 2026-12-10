# Problemas del Tema 9, por tipo

## Tipo A · El equilibrio con la tabla (de K a las cantidades, o de las cantidades a K)

**Cómo reconocerlo:** te dicen **qué metes** en un recipiente (moles, presión, composición) y te dan **la K** para que calcules cómo queda (presiones, concentraciones, α); o te dan **un dato del equilibrio** (un %, un α, una presión) para que calcules **la K**.

### La teoría que necesitas para este tipo (explicada desde cero)

Este es el tipo base del tema: aquí se aprende **qué es un equilibrio, qué es la K y cómo se hace la tabla** (diap. 3-8 y 17-19). Vamos poco a poco.

#### Paso 1 · Qué es un equilibrio (la idea en una frase)

> **Una reacción en un recipiente cerrado va en los dos sentidos a la vez. Cuando los dos sentidos van igual de rápido, las cantidades dejan de cambiar: eso es el equilibrio.**

[[IMG img/t9_T_dinamico.svg 100%]]

**Imagínatelo:** una escalera mecánica de bajada por la que alguien sube andando a la misma velocidad: se mueve todo el rato, pero se queda en el mismo escalón. En el equilibrio **la reacción no se para** (por eso se llama **dinámico**): lo que se forma en un sentido se deshace en el otro al mismo ritmo.

#### Paso 2 · La película: inicio → reacciona → equilibrio

Todo problema de equilibrio es esta película. Mira el ejemplo: meto 10 mol de N₂O₄ en un recipiente de 1 L.

[[IMG img/t9_TA_pelicula.svg 100%]]

1. **Inicio:** solo N₂O₄. Todavía no hay nada de NO₂.
2. **Reacciona:** cada N₂O₄ que se rompe da **2** NO₂ (lo dice la reacción: N₂O₄ ⇌ 2 NO₂). Si se rompen x, sale el **doble**, 2x.
3. **Equilibrio:** llega un momento en que ya no cambia. Aquí se han roto 3: quedan 7 N₂O₄ y hay 6 NO₂.

**La tabla es esa película escrita**, fila por fila: **inicio + cambio = equilibrio**. Lo único que hay que «pensar» es la fila del **cambio**: cuánto se gasta y cuánto sale de cada uno por cada x, con los números de la reacción ajustada (−x, +2x…).

#### Paso 3 · La K: una foto del final

> **La K es un número que se calcula con lo que hay EN EL EQUILIBRIO: productos arriba, reactivos abajo, cada uno elevado a su número de la reacción.**

[[IMG img/t9_TA_K.svg 100%]]

Para aA + bB ⇌ gG + hH (diap. 5-6):

$$K_c = \dfrac{[G]^g\,[H]^h}{[A]^a\,[B]^b}$$

**Ejemplo** (el del dibujo): N₂O₄ ⇌ 2 NO₂ con 7 M de N₂O₄ y 6 M de NO₂ → Kc = 6²/7 = 5,1. El **2** de «2 NO₂» hace que el NO₂ vaya **al cuadrado**.

**Tres reglas de la K:**
- **Sólidos y líquidos puros NO entran** (su «concentración» no cambia). En CaCO₃ (s) ⇌ CaO (s) + CO₂ (g), la K es solo [CO₂].
- **Solo vale en el equilibrio.** Con lo del inicio no se calcula la K.
- **Solo cambia con la temperatura.** Echar cosas, quitar cosas o apretar no cambian la K.

**Qué te dice su valor** (diap. 9): K muy grande → casi todo son productos («va casi hasta el final»); K muy pequeña → casi todo son reactivos («casi no reacciona»).

#### Paso 4 · Kc o Kp: concentraciones o presiones

Con gases, en lugar de concentraciones se pueden usar **presiones parciales** (lo que empuja cada gas). Eso es la **Kp** (diap. 7).

[[IMG img/t9_TA_parciales.svg 100%]]

- Cada gas empuja según **cuántas moléculas suyas** hay: **P(i) = x(i) · P total** (x = fracción molar).
- O con la ecuación de los gases: **P(i) = c(i)·R·T**.
- Las dos K se relacionan con Δn = moles de gas de productos − moles de gas de reactivos:

$$K_p = K_c\,(R\,T)^{\Delta n}$$

**Ejemplo:** N₂O₄ ⇌ 2 NO₂ tiene Δn = 2 − 1 = 1, así que Kp = Kc·(R·T). Si Δn = 0 (como en N₂ + O₂ ⇌ 2 NO), **Kp = Kc**.

#### Paso 5 · α, el grado de disociación

> **α = qué fracción de lo que puse se ha roto.**

[[IMG img/t9_T_alfa.svg 100%]]

Si pongo 10 y se rompen 3, α = 3/10 = 0,30 (30 %). Con α, la fila del cambio es «se rompe c₀·α» y queda «c₀·(1 − α)».

**Recuerda en tres líneas:**
1. Película: **inicio + cambio = equilibrio** (el cambio, con los números de la reacción).
2. **K = productos / reactivos**, con exponentes, **solo con el equilibrio**, sin sólidos ni líquidos.
3. Kc con mol/L; Kp con atm; **Kp = Kc·(RT)^Δn**.

### Antes de los problemas: las herramientas de cálculo

No es química nueva: son las cuentas y los trucos que vas a necesitar para los problemas de este tipo.

**1. Mezcla de gases: presión total y presiones parciales** (Tema 5, gases; se usa en la diap. 7)
- Cada gas de la mezcla empuja como si estuviera **él solo** en el recipiente: P_i = n_i·R·T/V = c_i·R·T.
- La **presión total** es la **suma**: P = P_A + P_B + … = c_total·R·T.
- **Fracción molar:** x_i = n_i / n_total (los % en moles son fracciones × 100). Y **P_i = x_i · P**.
- Imagínatelo: en un autobús con 100 personas, si 18 llevan camiseta roja, «el 18 %» de los empujones contra las paredes son rojos.

$$P_i = \dfrac{n_i\,R\,T}{V} = c_i\,R\,T \qquad P = \sum P_i \qquad x_i = \dfrac{n_i}{n_{total}} \qquad P_i = x_i\,P$$

**2. Si no me dan cantidades, me invento una cómoda** (como los 100 g del Tema 8): 100 mol de aire, n mol de reactivo… Al final se va, porque la K solo depende de **proporciones**.

**3. Cuándo el total de moles cambia** (mira la reacción ajustada):
- A → B + C: **aumenta** (1 → 2): la presión total sube al reaccionar.
- N₂ + O₂ → 2 NO: **no cambia** (2 → 2): Δn = 0, y el volumen o la presión **se van** de la K.

**4. La ecuación de segundo grado** (matemáticas): si te queda a·x² + b·x + c = 0,

$$x = \dfrac{-b \pm \sqrt{b^2 - 4ac}}{2a}$$

Sale **una sola** solución con sentido: la que da todas las cantidades del equilibrio **positivas** (x no puede ser mayor que lo que había al principio).

**5. R con sus unidades:** con presiones en atm y volúmenes en L, **R = 0,08206 atm·L/(mol·K)**. Con energías (van't Hoff), **R = 8,314 J/(mol·K)**. La T siempre en **kelvin** (+ 273,15).

### La historia, momento a momento

1. **Inicio.** Meto los reactivos en el recipiente cerrado. Aún no ha reaccionado nada: **Q = 0 < K**, así que va a ir **hacia la derecha**.
2. **Reacciona.** Se gastan reactivos y se forman productos, **en la proporción de la reacción ajustada**. Lo que cambia lo llamo **x** (con los coeficientes delante: −x, −2x, +2x…). Esto es lo único que hay que «pensar»: **cuánto se gasta y cuánto sale de cada uno por cada x**.
3. **Equilibrio.** Llega un momento en que ya no cambia nada. **Solo aquí** se cumple la K. Lo que hay en el recipiente es **inicio + cambio**.

**Qué pienso en cada momento:**
- En el **inicio**: ¿en qué unidades me lo dan? La Kc va con **mol/L**; la Kp, con **atm**. Si me dan moles y litros, divido. Si V = 1 L, moles = concentración.
- En el **cambio**: ¿qué dice la reacción ajustada? Si de 1 sale 1 + 1, el número de moléculas **aumenta** (la presión total sube).
- En el **equilibrio**: escribo la K con lo de esta fila, y **una sola incógnita, x**.

[[PLAN
lo que meto --[① ÷ V  ó  presiones]--> inicio --[② − x · + x (proporción de la reacción)]--> tabla --[③ K con la fila del equilibrio]--> ecuación en x --[④ resuelvo]--> !lo que me piden
]]

##### P9-1 · Convocatoria de febrero, 3 de febrero de 2011 (ej. 4) · La formamida se descompone: presión total

[[SOL 10:129-204]]

[[IMG img/t9_P9-1.svg 100%]]

### Los detalles del enunciado

- **«La formamida se descompone a alta temperatura HCONH₂ (g) ⇌ NH₃ (g) + CO (g)»**: todo es **gas**. Una molécula se rompe en **dos**: el número de moléculas **sube**, y con él la presión.
- **«Kc = 4,84 a 400 K»**: es Kc, así que trabajo con **concentraciones** (mol/L). Es bastante grande (> 1): se va a romper casi toda.
- **«Si se disocian 0,186 mol de HCONH₂ (g)»**: es lo que **meto** (el inicio); no quiere decir que se rompan todos.
- **«en un matraz de 2,16 L a 400 K»**: el volumen, para pasar a concentración; la T, para pasar a presión (en kelvin ya).
- **«presión total de la mezcla en equilibrio»**: la suma de las presiones de **los tres** gases.

**Datos:** 0,186 mol de HCONH₂ · V = 2,16 L · T = 400 K · Kc = 4,84. **Me piden:** P total en el equilibrio.

**¿Qué pasa? Momento a momento** (mira la película):
- **Momento 1:** solo formamida, 0,186 mol en 2,16 L. Aún no hay productos: Q = 0 < K → va a la derecha.
- **Momento 2:** cada formamida que se rompe da 1 NH₃ y 1 CO. Si se rompen x (mol/L), quedan 0,0861 − x y salen x y x.
- **Momento 3:** en el equilibrio, con K = 4,84, se rompe **casi toda** (98 %). Había 18 moléculas en el dibujo y ahora hay casi 35: **casi el doble de moléculas → casi el doble de presión**.

**Las fórmulas:**

$$K_c = \dfrac{[\text{NH}_3][\text{CO}]}{[\text{HCONH}_2]} \qquad P_{total} = c_{total}\cdot R\cdot T$$

**Lo que vamos a hacer:** Paso los moles a concentración (①). Hago la tabla con x (②). Escribo la Kc con la fila del equilibrio (③) y resuelvo la ecuación de segundo grado (④). Sumo las concentraciones de los tres gases (⑤) y lo paso a presión con P = c·R·T (⑥).

[[PLAN
0,186 mol ÷ 2,16 L --[① c₀]--> 0,0861 M --[② tabla]--> 0,0861 − x · x · x --[③ Kc = x²/(0,0861 − x)]--> ecuación --[④ 2.º grado]--> x = 0,0846 M
c total = 0,0861 + x --[⑤ suma]--> 0,1707 M --[⑥ × R·T]--> !P total
]]

**① Concentración inicial** (momento 1: lo que meto, por litro)

$$[\text{HCONH}_2]_0 = \dfrac{0{,}186\ \text{mol}}{2{,}16\ \text{L}} = 0{,}0861\ \text{M}$$

**② La tabla** (momento 2: por cada formamida que se rompe, sale 1 NH₃ y 1 CO)

**Reacción** HCONH₂ (g) → NH₃ (g) + CO (g) (en equilibrio, ⇌)

| | HCONH₂ | NH₃ | CO |
|---|---|---|---|
| Inicio (M) | 0,0861 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,0861 − x** | **x** | **x** |

**③ La Kc con la fila del equilibrio** (momento 3: solo aquí vale la K)

$$4{,}84 = \dfrac{x \cdot x}{0{,}0861 - x}$$

**④a · Quito el denominador**

$$4{,}84\,(0{,}0861 - x) = x^2 \quad\Rightarrow\quad 0{,}4168 - 4{,}84\,x = x^2$$

**④b · Todo a un lado** (ecuación de segundo grado: a = 1, b = 4,84, c = −0,4168)

$$x^2 + 4{,}84\,x - 0{,}4168 = 0$$

**④c · Fórmula** (me quedo con la solución positiva y menor que 0,0861)

$$x = \dfrac{-4{,}84 + \sqrt{4{,}84^2 + 4\cdot 0{,}4168}}{2} = \dfrac{-4{,}84 + 5{,}0093}{2} = 0{,}0846\ \text{M}$$

**Comprobación de sentido:** queda 0,0861 − 0,0846 = 0,0015 M de formamida: se ha roto el 98 %. Cuadra con una K grande.

**⑤ Concentración total de gas** (sumo los tres de la fila del equilibrio)

$$c_{total} = (0{,}0861 - x) + x + x = 0{,}0861 + x = 0{,}0861 + 0{,}0846 = 0{,}1707\ \text{M}$$

**⑥ Presión total** (gases ideales, P = (n/V)·R·T)

$$P_{total} = 0{,}1707\ \tfrac{\text{mol}}{\text{L}} \cdot 0{,}08206\ \tfrac{\text{atm·L}}{\text{mol·K}} \cdot 400\ \text{K} = 5{,}60\ \text{atm}$$

RESULTADO: **P total ≈ 5,60 atm** (al principio, sin reaccionar, habría 2,83 atm: casi se dobla)

**Lo que tienes que llevarte:**
- **La tabla siempre igual:** inicio, cambio con la proporción de la reacción, equilibrio. La K, solo con la fila del equilibrio.
- **Presión total = (suma de todas las concentraciones de gas) × R·T.** Si se rompen moléculas en más trozos, la presión sube.
- Si la K no es pequeña, **no** desprecies x: ecuación de segundo grado.

##### P9-2 · 1ª convocatoria, 23 de enero de 2025 (ej. 3) · El NO del aire caliente: Kp a partir de un %

[[SOL 180:405-507]]

[[IMG img/t9_P9-2.svg 100%]]

### Los detalles del enunciado

- **«Una muestra de aire, inicialmente a 1 atm»**: la presión del principio. Al calentar en un recipiente cerrado la presión **subirá** (más T), pero ya verás que **no hace falta**.
- **«razón molar de N₂ y O₂ de 79:21»**: de cada **100 moléculas**, 79 son de N₂ y 21 de O₂. Trabajo con **100 mol** (un número inventado cómodo, como los 100 g del Tema 8).
- **«se calienta a 2500 K en un recipiente cerrado»**: a esa T el N₂ y el O₂ reaccionan un poco (así se forma el NO de los motores ⚠️).
- **«el porcentaje en moles de NO resulta ser de 1,8 %»**: dato **del equilibrio**: x_NO = 0,018. Con él saco la x.
- **«Calcula KP para N₂ + O₂ ⇌ 2 NO»**: la K con presiones.

**Datos:** 79 mol N₂ y 21 mol O₂ (por cada 100) · en el equilibrio 1,8 % NO. **Me piden:** Kp.

**¿Qué pasa? Momento a momento:**
- **Momento 1:** aire: 79 N₂ y 21 O₂ de cada 100 moléculas.
- **Momento 2:** al calentar, cada N₂ se junta con un O₂ y salen **2 NO**. Si reaccionan x de cada uno, salen 2x de NO.
- **Momento 3:** en el equilibrio el NO es el 1,8 % de las moléculas. **El total sigue siendo 100**: se gastan 2 (1 N₂ + 1 O₂) y salen 2 NO. Por eso no importa la presión.

**Lo que vamos a hacer:** Hago la tabla en moles con 100 mol de aire (①). Veo que el total no cambia (②). Con el 1,8 % saco x (③) y las fracciones molares (④). Escribo la Kp con presiones parciales, P_i = x_i·P (⑤), y veo que la P se va (⑥).

[[PLAN
100 mol de aire: 79 N₂ + 21 O₂ --[① tabla en moles]--> 79 − x · 21 − x · 2x --[② total = 100]--> 1,8 % de NO --[③ 2x/100 = 0,018]--> x = 0,9 --[④ fracciones]--> 0,781 · 0,201 · 0,018 --[⑤ Kp con P_i = x_i·P]--> !Kp
]]

**① La tabla en moles** (cada N₂ + O₂ da 2 NO)

**Reacción** N₂ (g) + O₂ (g) → 2 NO (g) (en equilibrio, ⇌)

| | N₂ | O₂ | NO | Total |
|---|---|---|---|---|
| Inicio (mol) | 79 | 21 | 0 | 100 |
| Cambio | −x | −x | +2x | |
| **Equilibrio** | **79 − x** | **21 − x** | **2x** | **100** |

**② El total no cambia:** (79 − x) + (21 − x) + 2x = 100. Dos moles de gas a cada lado: **Δn = 0**.

**③ El 1,8 % de NO** (momento 3)

$$\dfrac{2x}{100} = 0{,}018 \quad\Rightarrow\quad x = 0{,}9\ \text{mol}$$

**④ Fracciones molares en el equilibrio**

$$x_{N_2} = \dfrac{79 - 0{,}9}{100} = 0{,}781 \qquad x_{O_2} = \dfrac{21 - 0{,}9}{100} = 0{,}201 \qquad x_{NO} = 0{,}018$$

**⑤ La Kp con presiones parciales** (cada P = x · P total)

$$K_p = \dfrac{P_{NO}^2}{P_{N_2}\cdot P_{O_2}} = \dfrac{(x_{NO}\,P)^2}{(x_{N_2}\,P)(x_{O_2}\,P)}$$

**⑥ La P total se va** (P² arriba y P·P abajo)

$$K_p = \dfrac{x_{NO}^2}{x_{N_2}\cdot x_{O_2}} = \dfrac{0{,}018^2}{0{,}781 \cdot 0{,}201} = \dfrac{3{,}24\cdot10^{-4}}{0{,}1570} = 2{,}1\cdot 10^{-3}$$

RESULTADO: **Kp ≈ 2,1·10⁻³** (K pequeña: a 2500 K solo se forma un poco de NO)

**Lo que tienes que llevarte:**
- **Me dan proporciones → me invento 100 mol.**
- **Si Δn = 0, la presión (y el volumen) se van de la K:** Kp = Kc y puedes usar moles o fracciones molares directamente.
- **Un dato del equilibrio (%, α, una presión) → saco x → K.**

## Tipo B · Perturbar un equilibrio: la K no cambia

**Cómo reconocerlo:** parte de un **sistema ya en equilibrio** y se **añade o quita** algo (un reactivo, un producto). Te piden el **nuevo equilibrio**, o **cuánto añadir** para conseguir algo.

### La teoría que necesitas para este tipo (explicada desde cero)

Aquí aprendes **qué pasa cuando le haces algo a un equilibrio** (diap. 10-12): echar o quitar una sustancia.

#### Paso 1 · Q: la K «de ahora mismo»

> **Q se calcula igual que la K, pero con lo que hay AHORA (aunque no esté en equilibrio). Comparando Q con K sabes hacia dónde va a ir.**

[[IMG img/t9_T_QK.svg 100%]]

- **Q < K:** hay «pocos productos» para lo que pide la K → va hacia la **derecha** (forma productos).
- **Q = K:** ya está en equilibrio → no se mueve.
- **Q > K:** hay «demasiados productos» → va hacia la **izquierda**.

**Truco:** al principio, si no hay productos, Q = 0, y siempre va a la derecha.

#### Paso 2 · Le Châtelier: el equilibrio se defiende

> **Si le haces algo a un equilibrio, se mueve para contrarrestarlo (en parte).** (diap. 11)

[[IMG img/t9_T_lech_cant.svg 100%]]

- **Echo un reactivo** → lo gasta → va a la **derecha**.
- **Echo un producto** → lo gasta → va a la **izquierda**.
- **Quito algo** → lo repone → va hacia el lado de lo que quité.
- **Echo o quito un sólido** → no está en la K → **no se mueve**.

#### Paso 3 · La película con números

Esto es lo que pasa en todos los problemas de este tipo. Ejemplo: A ⇌ B con K = 2, en 1 L.

[[IMG img/t9_TB_columpio.svg 100%]]

1. **Equilibrio 1:** 4 mol de A y 8 de B. Q = 8/4 = 2 = K ✓.
2. **Justo al echar 6 mol de A:** hay 10 de A y 8 de B. **Todavía no ha reaccionado nada**. Q = 8/10 = 0,8, **menor que K** → va a la derecha.
3. **Equilibrio 2:** pasan x de A a B hasta que Q vuelve a valer 2:

$$\dfrac{8 + x}{10 - x} = 2 \ \Rightarrow\ 8 + x = 20 - 2x \ \Rightarrow\ x = 4$$

Quedan 6 de A y 12 de B. Comprueba: 12/6 = 2 ✓.

**Fíjate en tres cosas:**
- La **K es la misma** antes y después: no he cambiado la temperatura.
- La **segunda tabla empieza con lo que hay justo después de echar** (fotograma 2), no con lo del principio.
- **Lo que echo no se gasta entero:** eché 6 de A y solo se gastaron 4. El equilibrio compensa **en parte**.

**Imagínatelo:** un columpio quieto. Le das un empujón (perturbas), se mueve y vuelve a pararse en el mismo punto de reposo (la misma K), pero las cantidades ya no son las de antes.

**Recuerda:** K del equilibrio 1 → perturbo (Q ≠ K, Le Châtelier dice el sentido) → nueva tabla con x → misma K.

### Antes de los problemas: las herramientas de cálculo

**1. Perturbar = foto del instante justo después** (diap. 12, ampliado)
- Antes de echar nada, todo cumple la K (equilibrio 1).
- **Justo después** de añadir, lo añadido está, pero aún no ha reaccionado nada: esa es la fila de «inicio» de la nueva tabla. Calcula Q con ella: si Q < K va a la derecha; si Q > K, a la izquierda.
- Imagínate un columpio quieto (equilibrio): le das un empujón (perturbo); se mueve y vuelve a pararse, **en el mismo punto de reposo** (la misma K), pero las cantidades ya no son las de antes.

**2. Lo añadido nunca se gasta del todo:** Le Châtelier **compensa en parte**. Si añado CO₂, se gasta algo de CO₂, pero al final hay **más** CO₂ que antes.

**3. Cuando Δn = 0, el volumen se va de la Kc:** en CO₂ + H₂ ⇌ CO + H₂O, arriba hay dos concentraciones y abajo dos: cada V se cancela y puedo poner **moles** directamente.

$$K_c = \dfrac{\frac{n_{CO}}{V}\cdot\frac{n_{H_2O}}{V}}{\frac{n_{CO_2}}{V}\cdot\frac{n_{H_2}}{V}} = \dfrac{n_{CO}\,n_{H_2O}}{n_{CO_2}\,n_{H_2}}$$

**4. α cuando hay de más de algo:** α es lo que se ha disociado **dividido entre lo que había del reactivo** que se disocia (no entre el total). Si quiero α = 0,50 de COBr₂, en el equilibrio quedan la **mitad** de los moles iniciales de COBr₂.

**5. «¿Cuánto tengo que añadir?»:** lo añadido (a) es una incógnita más en la fila de inicio. Como el α me lo dan, la x **ya la sé**, y la única incógnita es a.

### La historia, momento a momento

1. **Equilibrio 1.** Con sus datos calculo **la K** (si no me la dan).
2. **Perturbo.** Añado o quito algo. **Justo en ese instante** la mezcla ya no está en equilibrio: **Q ≠ K**. Le Châtelier me dice hacia dónde va a ir (añado reactivo → derecha; añado producto → izquierda).
3. **Equilibrio 2.** La reacción avanza x hasta que **Q vuelve a valer K**, **la misma K** (la temperatura no ha cambiado).

**La clave:** la K se saca **en el equilibrio 1** y se usa **en el equilibrio 2**. El «inicio» de la segunda tabla es **lo que hay justo después de perturbar**.

[[PLAN
equilibrio 1 --[① K]--> K --[② perturbo: Q ≠ K]--> sentido --[③ nueva tabla con x]--> equilibrio 2 --[④ misma K]--> !x y lo que me piden
]]

##### P9-3 · 1ª convocatoria, 5 de febrero de 2021 (ej. 3) · Añado CO₂: ¿cuánto H₂ queda?

[[SOL 133:281-425]]

[[IMG img/t9_P9-3.svg 100%]]

### Los detalles del enunciado

- **«a 960 K»**: la T no cambia en todo el problema → **la K es la misma** en los dos equilibrios.
- **«En el equilibrio, las concentraciones son…»**: el **equilibrio 1**: con estos cuatro números saco la Kc.
- **«perturbado por la adición de CO₂»**: añado un **reactivo** → Q < K → va a la **derecha**.
- **«cuando se alcanza un nuevo equilibrio, la concentración de CO₂ es 0,500 M»**: **no** dice cuánto CO₂ se añadió; dice cuánto queda **al final**. Es un dato del **equilibrio 2**. Esto es lo que hace el problema más fácil.
- **«¿Cuál es la concentración de H₂ en este nuevo equilibrio?»**: [H₂] en el equilibrio 2.

**Datos:** equilibrio 1: [CO₂] = 0,400 · [H₂] = 0,220 · [CO] = 0,240 · [H₂O] = 0,190 M · equilibrio 2: [CO₂] = 0,500 M. **Me piden:** [H₂] en el equilibrio 2.

**¿Qué pasa? Momento a momento:**
- **Momento 1:** equilibrio 1. Con sus concentraciones calculo Kc.
- **Momento 2:** echo CO₂ (un reactivo). Ahora Q < K: el CO₂ de más «empuja» a la derecha.
- **Momento 3:** reaccionan x mol/L de CO₂ con x de H₂ y forman x de CO y x de H₂O. El H₂ **baja** de 0,220 a 0,220 − x. Y en ese momento sé que el CO₂ es 0,500.

**Lo que vamos a hacer:** Calculo la Kc con el equilibrio 1 (①). Veo hacia dónde va al añadir CO₂ (②). Escribo el equilibrio 2 con x (③) y lo meto en la misma Kc (④). Resuelvo (⑤) y saco el H₂ (⑥).

[[PLAN
equilibrio 1 --[① Kc]--> 0,518 --[② + CO₂: Q < K]--> derecha --[③ equilibrio 2]--> CO₂ 0,500 · H₂ 0,220 − x · CO 0,240 + x · H₂O 0,190 + x
equilibrio 2 --[④ misma Kc]--> ecuación --[⑤ 2.º grado]--> x = 0,0162 --[⑥ 0,220 − x]--> ![H₂]
]]

**① Kc con el equilibrio 1** (momento 1)

**Reacción** CO₂ (g) + H₂ (g) → CO (g) + H₂O (g) (en equilibrio, ⇌)

$$K_c = \dfrac{[\text{CO}][\text{H}_2\text{O}]}{[\text{CO}_2][\text{H}_2]} = \dfrac{0{,}240 \cdot 0{,}190}{0{,}400 \cdot 0{,}220} = \dfrac{0{,}0456}{0{,}0880} = 0{,}518$$

**② Hacia dónde va** (momento 2). Al añadir CO₂, el denominador de Q crece: **Q < K** → **derecha**. Se gasta H₂.

**③ El equilibrio 2** (momento 3). El «inicio» es el equilibrio 1 más el CO₂ añadido. Como no sé cuánto CO₂ añadí pero sí cuánto queda (0,500), escribo directamente el final:

| | CO₂ | H₂ | CO | H₂O |
|---|---|---|---|---|
| Después de añadir | 0,400 + a | 0,220 | 0,240 | 0,190 |
| Cambio | −x | −x | +x | +x |
| **Equilibrio 2** | **0,500** (dato) | **0,220 − x** | **0,240 + x** | **0,190 + x** |

**④ La misma Kc**

$$0{,}518 = \dfrac{(0{,}240 + x)(0{,}190 + x)}{0{,}500\,(0{,}220 - x)}$$

**⑤a · Quito el denominador** (0,518 · 0,500 = 0,259)

$$(0{,}240 + x)(0{,}190 + x) = 0{,}259\,(0{,}220 - x)$$

**⑤b · Abro los paréntesis**

$$0{,}0456 + 0{,}430\,x + x^2 = 0{,}0570 - 0{,}259\,x$$

**⑤c · Todo a un lado**

$$x^2 + 0{,}689\,x - 0{,}0114 = 0$$

**⑤d · Fórmula** (la positiva)

$$x = \dfrac{-0{,}689 + \sqrt{0{,}689^2 + 4 \cdot 0{,}0114}}{2} = \dfrac{-0{,}689 + 0{,}7214}{2} = 0{,}0162\ \text{M}$$

**⑥ El H₂ del equilibrio 2**

$$[\text{H}_2] = 0{,}220 - 0{,}0162 = 0{,}204\ \text{M}$$

**Comprobación:** (0,256 · 0,206) / (0,500 · 0,204) = 0,0527/0,102 = 0,517 ≈ 0,518 ✓. Y el H₂ ha bajado, como dice Le Châtelier ✓. (Se añadieron a = 0,500 − 0,400 + x = 0,116 M de CO₂.)

RESULTADO: **[H₂] = 0,204 M**

**Lo que tienes que llevarte:**
- **Misma T → misma K** en los dos equilibrios.
- **Lee qué te dan del segundo equilibrio:** aquí, lo que **queda** de CO₂, no lo que se añade. Eso fija la fila del equilibrio.

##### P9-4 · Seminario 4, grupo A (problema 4) · COBr₂ ⇌ Br₂ + CO: ¿cuánto Br₂ para que α sea del 50 %?

[[IMG img/t9_P9-4.svg 100%]]

### Los detalles del enunciado

- **«recipiente de 1,000 L»**: **moles = concentración**. Puedo hacer la tabla en moles y meterla tal cual en la Kc.
- **«0,750 moles de COBr₂»**: el inicio.
- **«a 454 K»**: no cambia → misma Kc en los dos equilibrios.
- **«se ha disociado el 57,1 % del material inicial»**: **α = 0,571** en el equilibrio 1. Se rompen 0,750 · 0,571 mol.
- **«¿Cuántos moles de Br₂ habría que añadir o quitar … para que el grado de disociación sea del 50 %?»**: el equilibrio 2 tiene α = 0,50. Le Châtelier: para que se rompa **menos**, hay que **añadir producto** (Br₂). El signo del resultado lo confirmará.

**¿Qué pasa? Momento a momento** (mira la película):
- **Momento 1:** solo COBr₂.
- **Momento 2:** equilibrio 1: se ha roto el 57,1 %. Con esto calculo la Kc.
- **Momento 3:** añado Br₂: Q > K → vuelve hacia la izquierda, se rehace COBr₂.
- **Momento 4:** equilibrio 2: el COBr₂ roto (respecto al inicial) es solo el 50 %. **Misma Kc.**

@@SEM4_A4@@

<div class="newpage"></div>
