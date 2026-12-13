## Tipo C · La temperatura: van't Hoff

**Cómo reconocerlo:** salen **dos temperaturas**, o **ΔH°**, o la **presión de vapor** de un líquido y **a qué temperatura hierve**. Te piden ΔH°, la K a otra T o la T a la que la K vale algo.

### La teoría que necesitas para este tipo (explicada desde cero)

Aquí aprendes **lo único que cambia la K: la temperatura** (diap. 15), y cómo se calcula con van't Hoff.

#### Paso 1 · La temperatura cambia las «puertas»

En las salas del tipo A, la K salía de las puertas: el 30 % que se va y el 10 % que vuelve (30/10 = 3). **Echar gente no cambiaba la K** (tipo B). Pero si **cambio las puertas**, sí:
- Si ahora se va el **40 %** de A y vuelve el 10 % de B, al final hay 20 en A y 80 en B: **K = 80/20 = 4**. La K ha **subido**.

**En química, la temperatura es lo que cambia las puertas.** Calentar hace que unas reacciones vayan más fácilmente que otras, y **la K cambia de número**. ¿Sube o baja? Depende del **calor de la reacción**.

**¿Qué es ΔH (el «calor de reacción»)?** Hay reacciones que **necesitan** calor para ir (cocinar un huevo) y otras que **sueltan** calor (quemar madera):
- **Endotérmica** (ΔH positivo, ΔH > 0): **chupa** calor. El calor es como **un reactivo más**: calor + A ⇌ B.
- **Exotérmica** (ΔH negativo, ΔH < 0): **suelta** calor. El calor es como **un producto más**: A ⇌ B + calor.

> **Calentar es «echar calor».** Y por Le Châtelier (tipo B), el equilibrio intenta gastar lo que echo.

[[IMG img/t9_T_lech_T.svg 100%]]

- **Endotérmica:** el calor está a la izquierda (es reactivo). Caliento → gasta calor → va a la **derecha** → más productos → **la K sube**.
- **Exotérmica:** el calor está a la derecha (es producto). Caliento → va a la **izquierda** → **la K baja**.
- Al **enfriar**, todo al revés.

**Diferencia con el tipo B:** echar o quitar sustancias mueve el equilibrio **sin cambiar la K**. La temperatura sí **cambia el número de la K**.

**Y el catalizador (diap. 16):** es como **engrasar las puertas**: la gente pasa más rápido **en los dos sentidos por igual**. Se llega **antes** al equilibrio, pero es **el mismo**: ni cambia lo que hay al final ni la K.

#### Paso 2 · La presión de vapor es una K

**Evaporar agua también es un equilibrio:** en un recipiente cerrado con agua, unas moléculas del líquido escapan al aire (se evaporan) y otras del aire vuelven al líquido (se condensan). Cuando se van tantas como vuelven: equilibrio (son las salas otra vez: «líquido» y «vapor»).

**Reacción** H₂O (l) ⇌ H₂O (g)

El líquido **no entra en la K** (es un líquido puro), así que **Kp = P_vapor**: la presión que hace el vapor **es** la constante de equilibrio. Se llama **presión de vapor**.

[[IMG img/t9_TC_vapor.svg 100%]]

- Evaporar **cuesta calor** (endotérmico; por eso el sudor te enfría): al calentar, la K (la presión de vapor) **sube**.
- Un líquido **hierve cuando su presión de vapor llega a la presión de fuera**. El agua llega a 1 atm a 100 °C: por eso hierve a 100 °C al nivel del mar. En la montaña hay menos presión fuera y hierve antes (a menos de 100 °C).

**Lo mismo con un sólido que suelta gas** (NH₄Cl, CaCO₃): el sólido no entra en la K, y la K es la presión (o el producto de presiones) de los gases (diap. 8).

[[IMG img/t9_T_solidos.svg 100%]]

#### Paso 3 · Van't Hoff: la fórmula que une dos temperaturas

Si sé la K a una temperatura, ¿cuánto vale a otra? Lo dice la ecuación de **van't Hoff** (diap. 15):

[[IMG img/t9_TC_receta.svg 100%]]

$$\ln\dfrac{K_1}{K_2} = \dfrac{\Delta H^0}{R}\left(\dfrac{1}{T_2} - \dfrac{1}{T_1}\right)$$

**Cómo leerla, pieza a pieza:**
- **K₁** es la K a la temperatura **T₁**; **K₂** es la K a la temperatura **T₂**. Es el **mismo** equilibrio a dos temperaturas.
- **ΔH°** es el calor de la reacción (en **J/mol**). Es el «puente» entre las dos.
- **R = 8,314** (un número fijo; aquí con esta versión porque ΔH va en julios).
- **ln** es el logaritmo de la calculadora (Paso 0 del tipo A).
- Hay **5 números** (K₁, T₁, K₂, T₂, ΔH°): **te dan 4 y sacas el que falta**. Siempre igual.

**Ejemplo, paso a paso:** el agua tiene presión de vapor Kp = 1 atm a 100 °C, y ΔH° = 40 640 J/mol. ¿Cuánto vale a 25 °C?
1. **Temperaturas a kelvin:** T₁ = 100 + 273 = 373 K; T₂ = 25 + 273 = 298 K. K₁ = 1; K₂ = ? (la incógnita).
2. **Lo de dentro del paréntesis:** 1/298 − 1/373 = 0,003356 − 0,002681 = 0,000675.
3. **Multiplico por ΔH°/R:** 40 640/8,314 = 4888 → 4888 × 0,000675 = **3,30**.
4. Así que **ln(1/K₂) = 3,30**. Para quitar el ln, e elevado a los dos lados: 1/K₂ = e^3,30 = 27,1.
5. **K₂ = 1/27,1 = 0,037 atm.**

Tiene sentido: a menos temperatura, el agua se evapora menos, así que su presión de vapor es menor.

[[IMG img/t9_T_vanthoff.svg 100%]]

**Tres cuidados que dan muchos puntos:**
- **T en kelvin** (+273,15).
- **ΔH° en J/mol** (si te lo dan en kJ, × 1000), porque R = 8,314 J/(mol·K).
- **Comprueba el sentido al final:** si ΔH° > 0, la T más alta tiene que tener la K más alta.

**Recuerda:** solo la temperatura cambia la K; endotérmica → calentar sube la K; van't Hoff une dos K y dos T con ΔH°.

### Antes de los problemas: las herramientas de cálculo

**1. Logaritmos y exponenciales** (matemáticas; van't Hoff los necesita)
- ln es el logaritmo **neperiano** (tecla «ln» de la calculadora, no «log»).
- ln(a/b) = ln a − ln b. Si a < b, sale **negativo**: no pasa nada.
- Para quitar un ln: **e elevado** a los dos lados. Si ln(K₁/K₂) = 3,295 → K₁/K₂ = e^3,295 = 26,98.

$$\ln\dfrac{K_1}{K_2} = y \ \Rightarrow\ \dfrac{K_1}{K_2} = e^{\,y}$$

**2. Despejar una T de van't Hoff** (siempre igual): despeja **1/T**, y al final dale la vuelta (1 ÷ el número). No hagas «1/T₂ = …» y te olvides del último paso: un 1/T de 0,0035 no es una temperatura, sí lo es 287 K.

**3. Unidades** (todas, antes de empezar):
- T en **kelvin** (+ 273,15).
- ΔH° en **J/mol** (× 1000), porque R = 8,314 J/(mol·K).
- Las dos K en **las mismas unidades**; para presiones, **1 atm = 760 mmHg**.

**4. La presión de vapor es una K** (diap. 3 y 15)
- Líquido ⇌ vapor: el líquido es una fase pura y **no entra**: **Kp = P vapor**.
- Un líquido **hierve** cuando su presión de vapor **iguala la presión de fuera**. Por eso «¿a qué T hierve a 1 atm?» = «¿a qué T vale K = 1 atm?». (Esto se vio en el Tema 8, propiedades coligativas.)

**5. Gases que salen de un sólido** (diap. 15 y apartado 5): el sólido no entra en la K. Si salen dos gases **a la vez y uno a uno** (NH₄Cl → NH₃ + HCl), tienen la misma presión parcial: **cada uno es la mitad de la total**.

**6. α y la presión total: la Kp sin moles ni volumen** (diap. 7-8 juntas). Para A ⇌ B + C, empezando con n mol de A:

| | A | B | C | Total |
|---|---|---|---|---|
| Equilibrio | n(1 − α) | nα | nα | n(1 + α) |

Cada presión parcial es su fracción en el gas por la total (Dalton, como en el Tema 8: P_A = y_A·P_T), y la n se va. **No te lo aprendas aquí:** en el **P9-8 (pasos ④ a ⑦)** lo hago trozo a trozo y con números; esto es solo el resultado final:

$$K_p = \dfrac{\alpha^2\,P_T}{1-\alpha^2} \qquad \text{(para A ⇌ 2 B: } K_p = \dfrac{4\alpha^2\,P_T}{1-\alpha^2}\text{)}$$

⚠️ Estas dos fórmulas no están escritas en las diapositivas; se deducen en cada problema (P9-8 y P9-9). Mejor que sepas deducirlas a memorizarlas.

### La historia, momento a momento

1. **A la temperatura 1** el equilibrio tiene una K₁ (me la dan, o la saco de un dato: una presión, un α…).
2. **Caliento o enfrío.** La K **cambia**: si la reacción es endotérmica (ΔH° > 0), al calentar **sube**; si es exotérmica, **baja**.
3. **A la temperatura 2** el equilibrio tiene otra K₂. Van't Hoff une los dos momentos.

**Qué pienso en cada momento:**
- **¿Qué es la K aquí?** En la evaporación, **K = presión de vapor** (el líquido no entra). En una descomposición de un sólido, **K = producto de las presiones de los gases**. Si me dan α, la K sale con la tabla.
- **¿Cuál de los 5 números (K₁, T₁, K₂, T₂, ΔH°) es la incógnita?** Los otros cuatro tienen que estar (o salir de algo).
- **Unidades:** T en **kelvin**, ΔH° en **J/mol** (R = 8,314), las dos K en **las mismas unidades**.
- **Al final, comprueba el sentido:** si ΔH° > 0, la T más alta tiene la K más alta.

$$\ln\dfrac{K_1}{K_2} = \dfrac{\Delta H^0}{R}\left(\dfrac{1}{T_2} - \dfrac{1}{T_1}\right)$$

[[PLAN
K₁ a T₁ · K₂ a T₂ (uno es la incógnita) --[① T en K, ΔH° en J/mol]--> datos --[② ln (K₁/K₂)]--> ecuación de van't Hoff --[③ despejo]--> !ΔH°, K o T
]]

##### P9-5 · Primera convocatoria, 5 de febrero de 2018 (ej. 2) · La presión de vapor del agua y a qué temperatura hierve

[[SOL 90:695-842 91:70-134]]

[[IMG img/t9_P9-5.svg 100%]]

### Los detalles del enunciado

- **«En el equilibrio de evaporización del agua: H₂O (l) ⇌ H₂O (g)»**: la evaporación es un equilibrio (diap. 3). El líquido **no entra** en la K: **Kp = P_H₂O (gas) = presión de vapor**.
- **«ΔH° = 40,64 kJ/mol»**: positiva (evaporar cuesta energía): al calentar, la K (la presión de vapor) **sube**. En J/mol: 40 640.
- **«Sabiendo que KP = 1 atm a 100 °C»**: el punto conocido: a 100 °C (373,15 K) la presión de vapor es 1 atm. Es justo por qué el agua **hierve a 100 °C** a nivel del mar.
- **«calcula la presión de vapor del agua a 25 °C»**: la K a T₂ = 298,15 K.
- **«¿A qué temperatura hervirá el agua si se baja la presión exterior hasta 0,020 atm?»**: hierve cuando su presión de vapor **iguala a la de fuera**: busco la T a la que **Kp = 0,020 atm**.

**Datos:** ΔH° = 40 640 J/mol · Kp = 1 atm a 373,15 K. **Me piden:** Kp a 298,15 K y la T a la que Kp = 0,020 atm.

**¿Qué pasa? Momento a momento:**
- **Momento 1:** a 100 °C, en el recipiente cerrado, el vapor hace 1 atm.
- **Momento 2:** enfrío a 25 °C: se escapan menos moléculas; la presión del vapor baja mucho (K más pequeña).
- **Momento 3:** abro a una presión de fuera de solo 0,020 atm: el agua hierve en cuanto su presión de vapor llega a 0,020 atm, que es **a menos de 25 °C**.

**Lo que vamos a hacer:** Escribo los datos con T en kelvin y ΔH° en J/mol (①). Con van't Hoff saco la Kp a 25 °C (②, ③). Luego repito con la Kp = 0,020 atm como dato y la T como incógnita (④, ⑤).

[[PLAN
Kp = 1 atm a 373,15 K · ΔH° = 40 640 J/mol --[① unidades]--> T en K, J/mol --[② van't Hoff a 298,15 K]--> ln (K₁/K₂) = 3,295 --[③ despejo]--> !Kp (25 °C) = 0,0370 atm
Kp = 0,020 atm --[④ van't Hoff con T incógnita]--> 1/T --[⑤ doy la vuelta]--> !T ≈ 14 °C
]]

**① Los datos en las unidades buenas**

$$K_1 = 1\ \text{atm},\ T_1 = 373{,}15\ \text{K} \qquad T_2 = 298{,}15\ \text{K} \qquad \Delta H^0 = 40\,640\ \text{J/mol}$$

**② Van't Hoff** (momento 1 → momento 2)

$$\ln\dfrac{K_1}{K_2} = \dfrac{40\,640}{8{,}314}\left(\dfrac{1}{298{,}15} - \dfrac{1}{373{,}15}\right) = 4888{,}1 \cdot 6{,}741\cdot10^{-4} = 3{,}295$$

**③ Despejo K₂**

$$\dfrac{K_1}{K_2} = e^{3{,}295} = 26{,}98 \quad\Rightarrow\quad K_2 = \dfrac{1}{26{,}98} = 0{,}0371\ \text{atm} \ \ (28{,}2\ \text{mmHg})$$

(El profesor da 3,696·10⁻² atm = 28,09 mmHg: usó 273 en vez de 273,15. Es el mismo resultado.)

**Comprobación de sentido:** a menos T, menos presión de vapor ✓ (ΔH° > 0).

**④ ¿A qué T vale Kp = 0,020 atm?** (momento 3; ahora K₂ = 0,020 y T₂ es la incógnita)

$$\ln\dfrac{1}{0{,}020} = 3{,}912 = 4888{,}1\left(\dfrac{1}{T_2} - \dfrac{1}{373{,}15}\right) \quad\Rightarrow\quad \dfrac{1}{T_2} = \dfrac{3{,}912}{4888{,}1} + \dfrac{1}{373{,}15} = 8{,}003\cdot10^{-4} + 2{,}6799\cdot10^{-3} = 3{,}4802\cdot10^{-3}$$

**⑤ Le doy la vuelta**

$$T_2 = \dfrac{1}{3{,}4802\cdot10^{-3}} = 287{,}3\ \text{K} = 14{,}2\ ^\circ\text{C}$$

RESULTADO: **P vapor (25 °C) ≈ 0,037 atm (28 mmHg) · a 0,020 atm hierve a ≈ 14 °C**

**Lo que tienes que llevarte:**
- **Evaporación = equilibrio con Kp = presión de vapor.**
- **Hervir = presión de vapor igual a la de fuera.** Menos presión fuera → hierve a menos T (por eso en la montaña el agua hierve a menos de 100 °C ⚠️).

##### P9-6 · Seminario 4, grupo A (problema 3) · ¿A qué temperatura hierve el EcoSolv-3000?

[[IMG img/t9_P9-6.svg 100%]]

### Los detalles del enunciado

- **«presión de vapor a 25 °C es de 120 mmHg»**: K₁ = 120 mmHg a 298,15 K. Para trabajar en atm: 120/760.
- **«masa molar de 120 g/mol»**: **sobra**. No hace falta para nada (es una trampa).
- **«ΔH°vap de 45,0 kJ/mol»**: 45 000 J/mol, positiva.
- **«¿A qué temperatura hervirá … a presión atmosférica?»**: busco la T a la que **K = 1 atm (760 mmHg)**.

**¿Qué pasa? Momento a momento:**
- **Momento 1:** a 25 °C, el vapor del EcoSolv hace 120 mmHg.
- **Momento 2:** caliento: se escapan más moléculas, la presión del vapor sube. Cuando llega a **760 mmHg** (la de fuera), hierve. Esa es la T que busco.

@@SEM4_A3@@

##### P9-7 · Segunda convocatoria, 5 de julio de 2024 (ej. 5) · El NH₄Cl se descompone: Kp desde la presión total y ΔH°

[[SOL 173:239-353]]

[[IMG img/t9_P9-7.svg 100%]]

### Los detalles del enunciado

- **«se calienta el cloruro amónico (sólido), se descompone produciendo cloruro de hidrógeno y amoniaco en fase gas»**: NH₄Cl (s) ⇌ NH₃ (g) + HCl (g). El sólido **no entra en la K**.
- **«La presión total en el equilibrio a 427 °C vale 4560 mmHg y a 459 °C vale 8360 mmHg»**: es la **suma** de P_NH₃ + P_HCl. Como salen **a la vez, uno y uno** (y no había antes), las dos presiones son **iguales**: cada una es **la mitad** de la total.
- **«a) El valor de la constante de equilibrio KP»**: la calculo en **atm** (4560/760 = 6 atm, 8360/760 = 11 atm).
- **«b) La entalpía … suponiendo que no varía con la temperatura»**: es la hipótesis de van't Hoff (diap. 15). Con dos K a dos T → ΔH°.

**¿Qué pasa? Momento a momento:**
- **Momento 1:** a 427 °C, el sólido suelta NH₃ y HCl hasta que la presión total es 6 atm: 3 + 3.
- **Momento 2:** a 459 °C se descompone más: 11 atm (5,5 + 5,5). La K ha subido → es **endotérmica**.

**Lo que vamos a hacer:** Paso las presiones a atm y las reparto a medias (①). Kp = P_NH₃·P_HCl a cada T (②). Con las dos K y las dos T, van't Hoff (③) y despejo ΔH° (④).

[[PLAN
P_T = 4560 mmHg = 6 atm --[① ÷ 2]--> P_NH₃ = P_HCl = 3 atm --[② Kp = P_NH₃·P_HCl]--> !Kp (427 °C) = 9,00
P_T = 8360 mmHg = 11 atm --[① ÷ 2]--> 5,5 atm cada gas --[② Kp = P_NH₃·P_HCl]--> !Kp (459 °C) = 30,25 --[③ van't Hoff con las dos]--> −1,212 = (ΔH°/R)(−6,24·10⁻⁵) --[④ despejo]--> !ΔH°
]]

**① Presiones parciales** (momento 1 y 2: NH₃ y HCl salen 1 a 1)

**Reacción** NH₄Cl (s) → NH₃ (g) + HCl (g) (en equilibrio, ⇌; el sólido no entra en la K)

$$427\ ^\circ\text{C}: \ \dfrac{4560}{760} = 6{,}00\ \text{atm} \Rightarrow P_{NH_3} = P_{HCl} = 3{,}00\ \text{atm} \qquad 459\ ^\circ\text{C}: \ \dfrac{8360}{760} = 11{,}0\ \text{atm} \Rightarrow 5{,}50\ \text{atm cada uno}$$

**② Kp a cada temperatura**

$$K_p(427\ ^\circ\text{C}) = 3{,}00 \cdot 3{,}00 = 9{,}00 \qquad K_p(459\ ^\circ\text{C}) = 5{,}50 \cdot 5{,}50 = 30{,}25$$

**③ Van't Hoff** (T₁ = 700,15 K, T₂ = 732,15 K)

$$\ln\dfrac{9{,}00}{30{,}25} = \dfrac{\Delta H^0}{8{,}314}\left(\dfrac{1}{732{,}15} - \dfrac{1}{700{,}15}\right)$$

$$-1{,}2123 = \dfrac{\Delta H^0}{8{,}314}\cdot(-6{,}243\cdot10^{-5})$$

**④ Despejo ΔH°**

$$\Delta H^0 = \dfrac{1{,}2123 \cdot 8{,}314}{6{,}243\cdot10^{-5}} = 1{,}614\cdot10^{5}\ \text{J/mol} = 161\ \text{kJ/mol}$$

**Comprobación de sentido:** al calentar la K sube → ΔH° > 0 ✓.

RESULTADO: **Kp = 9,00 (427 °C) y 30,25 (459 °C) · ΔH° ≈ 161 kJ/mol**

**Lo que tienes que llevarte:**
- **Sólido que suelta gases:** la K es el producto de las presiones de los gases. Si salen a la vez y en la misma proporción, se reparten la presión total.
- **Dos K a dos T → ΔH°.**

<div class="preg-aviso">🎓 <b>Preguntas de teoría de examen</b> · salen de lo que acabas de hacer</div>

El P9-7 era un **sólido que suelta gases al calentarlo** (NH₄Cl), con ΔH° > 0: al subir la T, la K subió de 9,00 a 30,25. Las preguntas de teoría que más caen son **exactamente ese tipo de equilibrio** (CaCO₃, NaHCO₃, CaO…) y **lo mezclan todo**: temperatura (esto, Tipo C), echar o quitar cosas y volumen (Tipo B). Ya tienes todas las piezas.

**El método completo:**
1. **¿Qué se ha tocado?** Una cantidad, el volumen, un gas inerte o **la temperatura**.
2. **Si es la temperatura:** el calor es un reactivo (ΔH > 0) o un producto (ΔH < 0). **Cambia la K.**
3. **Si es otra cosa:** ¿afecta a algo que esté en la K? (sólidos y gas inerte a V fijo, no). Si afecta, ¿hacia dónde vuelve Q a valer K?

[[IMG img/t9_Q9_cobalto.svg 100%]]

##### T9-5.6 · Segundo parcial, 15 de enero de 2013 (ej. 1a) · CaCO₃ a 1000 °C

<div class="enun" markdown="1">
En un recipiente se introduce un poco de CaCO₃ y se cierra. Al calentar a 1000 °C se establece el equilibrio CaCO₃ (s) ⇌ CaO (s) + CO₂ (g), ΔH° = 178 kJ/mol. ¿Cómo se modifica el equilibrio si: i) disminuye la temperatura; ii) aumenta la presión introduciendo N₂ (g); iii) se retira un poco de CaO (s); iv) aumenta la presión disminuyendo el volumen del recipiente?
</div>

**Lo que te preguntan:** en CaCO₃ (s) ⇌ CaO (s) + CO₂ (g), con ΔH° = 178 kJ/mol, ¿qué pasa si i) enfrío, ii) meto N₂, iii) quito CaO, iv) reduzco el volumen?

**Antes de nada:** solo hay un gas, así que **Kp = P_CO₂**. El equilibrio es «la presión de CO₂ tiene que valer Kp».

**Respuesta, una a una:**
- **i) Enfrío → izquierda, y la K baja.** La reacción es endotérmica (ΔH° > 0): hacia la derecha **gasta calor**. Si quito calor, el equilibrio va hacia el lado que lo **suelta**, la izquierda. Es el único cambio que **cambia la K**: a menos temperatura, Kp más pequeña → en el nuevo equilibrio hay **menos CO₂**.
- **ii) Meto N₂ → no se mueve.** Volumen fijo: la P_CO₂ no cambia, así que sigue valiendo Kp.
- **iii) Quito un poco de CaO → no se mueve.** Es sólido, no está en la K. Mientras quede algo de CaO, da igual cuánto.
- **iv) Reduzco el volumen → izquierda.** Al apretar, la P_CO₂ sube por encima de Kp. Para bajarla, parte del CO₂ se junta con CaO y forma CaCO₃ (izquierda), hasta que la P_CO₂ **vuelve a valer Kp**. Al final, la **misma presión** de CO₂ que antes, pero **menos moles** de CO₂ (porque el volumen es menor) y más CaCO₃.

##### T9-5.8 · Primera convocatoria, 6 de febrero de 2015 (ej. 1d) · CaO + CO₂ ⇌ CaCO₃

<div class="enun" markdown="1">
Si se establece en un recipiente cerrado el equilibrio CaO (s) + CO₂ (g) ⇌ CaCO₃ (s), ΔH = −177,6 kJ/mol, ¿hacia dónde se desplaza si: (i) aumenta la temperatura; (ii) disminuye la proporción CaO/CaCO₃; (iii) aumenta el volumen del recipiente?
</div>

**Lo que te preguntan:** en CaO (s) + CO₂ (g) ⇌ CaCO₃ (s), con ΔH = −177,6 kJ/mol, ¿hacia dónde va si (i) caliento, (ii) cambia la proporción de sólidos, (iii) aumento el volumen?

**Antes de nada:** es la reacción del T9-5.6 **al revés**. Aquí el CO₂ es **reactivo**, así que Kp = 1/P_CO₂, y la reacción hacia la derecha es **exotérmica**.

**Respuesta, una a una:**
- **(i) Caliento → izquierda** (se suelta CO₂). Hacia la derecha la reacción **suelta** calor; si le doy calor, el equilibrio va hacia el lado que lo **gasta**, la izquierda. La K cambia (baja), y en el nuevo equilibrio hay **más** CO₂.
- **(ii) Cambio la proporción CaO/CaCO₃ → no se mueve.** Los dos son **sólidos**: no entran en la K. Mientras haya de los dos, su proporción da igual.
- **(iii) Aumento el volumen → izquierda.** Al tener más sitio, la P_CO₂ baja por debajo de la del equilibrio. Para recuperarla, se descompone CaCO₃ y suelta CO₂ (izquierda, el lado con **más gas**: 1 frente a 0), hasta que la P_CO₂ vuelve a su valor.

**Truco:** cuando solo hay un gas, piensa siempre «¿la presión de ese gas está por encima o por debajo de la del equilibrio?». Si está por debajo, el equilibrio produce más gas; si está por encima, lo gasta.

##### T9-5.7 · Segundo parcial, 14 de enero de 2014 (ej. 1a) · NaHCO₃ en el horno

<div class="enun" markdown="1">
En un recipiente se introduce un poco de NaHCO₃ y se cierra. Al calentar en un horno se establece el equilibrio 2 NaHCO₃ (s) ⇌ Na₂CO₃ (s) + H₂O (g) + CO₂ (g), ΔH° > 0. ¿Cómo se modifica el equilibrio si: i) aumenta la presión introduciendo N₂ (g); ii) se retira un poco de sólido; iii) aumenta la presión disminuyendo el volumen del recipiente; iv) se abre el recipiente?
</div>

**Lo que te preguntan:** en 2 NaHCO₃ (s) ⇌ Na₂CO₃ (s) + H₂O (g) + CO₂ (g), con ΔH° > 0, ¿qué pasa si i) meto N₂, ii) quito sólido, iii) reduzco el volumen, iv) abro el recipiente?

**Antes de nada:** **Kp = P_H₂O·P_CO₂** (los sólidos no entran).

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

##### P9-8 · 1ª convocatoria, 11 de enero de 2024 (ej. 2) · Fosgeno: ΔH° y % de disociación

[[SOL 170:500-598]]

[[IMG img/t9_P9-8.svg 100%]]

### Los detalles del enunciado

- **«COCl₂ ⇌ CO (g) + Cl₂ (g)»**: una molécula da **dos**. Todo gas.
- **«KP 6,7·10⁻⁹ a 99,8 °C y 4,44·10⁻² a 395 °C»**: dos K a dos T → **ΔH°** (van't Hoff). La K sube muchísimo → endotérmica.
- **«porcentaje de disociación del COCl₂ a 395 °C cuando la presión total es de 1,00 atm»**: α con la Kp de 395 °C. Hay que escribir la Kp **en función de α y de la P_T** (presión total) (no me dan moles ni volumen).

**¿Qué pasa? Momento a momento:**
- **Momento 1:** fosgeno puro.
- **Momento 2:** a 99,8 °C casi no se rompe nada (K = 6,7·10⁻⁹).
- **Momento 3:** a 395 °C se rompe el 20 %: de cada 20 COCl₂, 4 dan 4 CO y 4 Cl₂.

**Lo que vamos a hacer:** Van't Hoff con las dos K para ΔH° (① a ③). Para α: tabla con n mol y α (④), fracciones molares (⑤), Kp con P_A = y_A·P_T (⑥) y despejo α (⑦).

[[PLAN
K = 6,7·10⁻⁹ a 372,95 K · K = 4,44·10⁻² a 668,15 K --[① ln (K₁/K₂)]--> −15,71 --[② 1/T₂ − 1/T₁]--> −1,185·10⁻³ --[③ ΔH° = R·ln ÷ paréntesis]--> !ΔH°
n mol COCl₂, α --[④ tabla]--> n(1 − α) · nα · nα --[⑤ ÷ total, la n se tacha]--> (1 − α)/(1 + α) · α/(1 + α) --[⑥ P_A = y_A·P_T en la Kp]--> α²P_T/(1 − α²) = 0,0444 --[⑦ despejo]--> !α
]]

**① Logaritmo** (T₁ = 99,8 + 273,15 = 372,95 K; T₂ = 395 + 273,15 = 668,15 K)

$$\ln\dfrac{K_1}{K_2} = \ln\dfrac{6{,}7\cdot10^{-9}}{4{,}44\cdot10^{-2}} = \ln(1{,}509\cdot10^{-7}) = -15{,}71$$

**② El paréntesis**

$$\dfrac{1}{T_2} - \dfrac{1}{T_1} = \dfrac{1}{668{,}15} - \dfrac{1}{372{,}95} = 1{,}4967\cdot10^{-3} - 2{,}6813\cdot10^{-3} = -1{,}1846\cdot10^{-3}\ \text{K}^{-1}$$

**③ ΔH°**

$$\Delta H^0 = \dfrac{R \cdot \ln(K_1/K_2)}{\frac{1}{T_2} - \frac{1}{T_1}} = \dfrac{8{,}314 \cdot (-15{,}71)}{-1{,}1846\cdot10^{-3}} = 1{,}10\cdot10^{5}\ \text{J/mol} = 1{,}1\cdot10^{2}\ \text{kJ/mol}$$

**④ La tabla con α** (momento 3)

**¿Por qué «n»?** El enunciado no dice cuántos moles de fosgeno hay: solo da la **presión total** (1,00 atm). Igual que en el P9-2, la K solo usa **fracciones**, así que la cantidad me da igual. Esta vez, en lugar de elegir 100, la llamo **n** (un número cualquiera) y vas a ver que **se tacha sola** en el paso ⑤.

**¿Por qué «nα»?** α es **la fracción que se rompe** (Tipo A, Paso 6). Si tengo n moles y se rompe la fracción α, se rompen **n·α**. Con números: si tuviera 10 mol y α = 0,2 (el 20 %), se romperían 10 · 0,2 = 2 mol.

**Reacción** COCl₂ (g) → CO (g) + Cl₂ (g) (en equilibrio, ⇌)

| | COCl₂ | CO | Cl₂ | Total |
|---|---|---|---|---|
| Inicio | n | 0 | 0 | n |
| Cambio | −nα | +nα | +nα | |
| **Equilibrio** | **n − nα** | **nα** | **nα** | **n + nα** |
| Con 10 mol y α = 0,2 | 10 − 2 = 8 | 2 | 2 | 12 |

- **COCl₂:** tenía n y se han roto nα → quedan **n − nα**.
- **CO y Cl₂:** cada COCl₂ que se rompe da 1 CO y 1 Cl₂ → **nα** de cada uno.
- **Total:** (n − nα) + nα + nα. Un −nα y un +nα se anulan → queda **n + nα**.

**Una forma más corta de escribir lo mismo («sacar factor común»):** n − nα = **n·(1 − α)** y n + nα = **n·(1 + α)**. Compruébalo con números: 10 − 10·0,2 = 8, y 10·(1 − 0,2) = 10·0,8 = 8. Es lo mismo; solo «saco la n fuera» porque está en los dos trozos.

**⑤ Fracciones molares** (y = moles de ese gas / moles totales, Paso 0)

$$y_{COCl_2} = \dfrac{n\,(1 - \alpha)}{n\,(1 + \alpha)} \qquad y_{CO} = y_{Cl_2} = \dfrac{n\,\alpha}{n\,(1 + \alpha)}$$

**La n está arriba y abajo multiplicando, así que se tacha** (igual que 3·5 / 3·7 = 5/7: el 3 se va). Por eso me daba igual cuánto valía:

$$y_{COCl_2} = \dfrac{1 - \alpha}{1 + \alpha} \qquad y_{CO} = y_{Cl_2} = \dfrac{\alpha}{1 + \alpha}$$

Con los números de antes (α = 0,2): y_COCl₂ = 0,8/1,2 = 0,667, y con los moles 8/12 = 0,667. **Sale lo mismo.**

**⑥ La Kp con presiones parciales, trozo a trozo**

La Kp de esta reacción es (productos arriba, reactivo abajo):

$$K_p = \dfrac{P_{CO}\cdot P_{Cl_2}}{P_{COCl_2}}$$

**Trozo 1 · Cada presión parcial** (Dalton, P_A = y_A · P_T):

$$P_{CO} = P_{Cl_2} = \dfrac{\alpha}{1+\alpha}\cdot P_T \qquad P_{COCl_2} = \dfrac{1-\alpha}{1+\alpha}\cdot P_T$$

**Trozo 2 · Lo de arriba.** P_CO · P_Cl₂ es **lo mismo multiplicado por sí mismo** (las dos valen igual), o sea, **al cuadrado**. Al elevar al cuadrado, cada cosa se eleva al cuadrado:

$$P_{CO}\cdot P_{Cl_2} = \dfrac{\alpha^2}{(1+\alpha)^2}\cdot P_T^2$$

**Trozo 3 · Divido arriba entre abajo.** Lo hago por partes:
- **Las P_T:** arriba P_T² (= P_T·P_T), abajo P_T. Se tacha una → queda **P_T** arriba.
- **Los (1 + α):** arriba (1 + α)² en el denominador, abajo (1 + α) en el denominador. Dividir entre una fracción es multiplicar por ella dada la vuelta: (1 + α)/(1 − α). Así que un (1 + α) se tacha y queda **(1 + α)·(1 − α)** abajo.
- **Lo que queda:** α² arriba.

$$K_p = \dfrac{\alpha^2\,P_T}{(1+\alpha)\,(1-\alpha)}$$

**Trozo 4 · (1 + α)·(1 − α) = 1 − α².** Si lo multiplicas todo con todo: 1·1 − 1·α + α·1 − α·α = 1 − α + α − α² = **1 − α²** (el −α y el +α se anulan). Con números: 1,2 · 0,8 = 0,96, y 1 − 0,2² = 1 − 0,04 = 0,96 ✓.

$$K_p = \dfrac{\alpha^2\,P_T}{1-\alpha^2}$$

**⑦ Despejo α** (P_T = 1,00 atm, Kp = 0,0444), paso a paso

1. Meto los números: 0,0444 = α² · 1 / (1 − α²).
2. Paso el (1 − α²) que divide al otro lado multiplicando: **0,0444·(1 − α²) = α²**.
3. Reparto el 0,0444: 0,0444 − 0,0444·α² = α².
4. Junto las α² en un lado: 0,0444 = α² + 0,0444·α² = **1,0444·α²** (tengo 1 α² más 0,0444 α²).
5. Despejo: α² = 0,0444 / 1,0444 = **0,04251**.
6. Raíz cuadrada: α = √0,04251 = **0,206** → el **20,6 %**.

**Comprobación con números** (empiezo con 1 mol, α = 0,206): quedan 0,794 de COCl₂ y salen 0,206 de CO y 0,206 de Cl₂. Total 1,206. Fracciones: 0,794/1,206 = 0,658 y 0,206/1,206 = 0,171. Con P_T = 1: Kp = 0,171 · 0,171 / 0,658 = **0,0444** ✓.

RESULTADO: **ΔH° ≈ 1,1·10² kJ/mol · α ≈ 20,6 %**

**Lo que tienes que llevarte:**
- **Si una molécula se rompe en dos trozos distintos (como el fosgeno) y te dan α y P_T:** Kp = α²P_T/(1 − α²). No hace falta saber moles ni volumen: la n se tacha. Pero mejor que sepas **sacarlo** (pasos ④ a ⑥) que memorizarlo.
- Si cambias la P_T, cambia α (Le Châtelier), pero no la K.

##### P9-9 · Segundo parcial, 19 de diciembre de 2024 (ej. 3) · I₂ ⇌ 2 I: ΔH° y la temperatura para α = 2 %

[[SOL 177:421-513]]

[[IMG img/t9_P9-9.svg 100%]]

### Los detalles del enunciado

- **«I₂ (g) ⇌ 2 I (g)»**: una molécula da **dos átomos**. Ojo con el **2**: en la K va al cuadrado y en la tabla sale 2nα.
- **«KP 1,8·10⁻⁴ a 872 K y 0,048 a 1173 K»**: dos K a dos T → ΔH°. Ya están en kelvin.
- **«estima la entalpía»**: «estima» porque van't Hoff supone ΔH° constante.
- **«a qué temperatura el grado de disociación … a una presión de 1 atm sería del 2 %»**: con α = 0,02 y P_T = 1 atm saco la **K que hace falta**, y con van't Hoff la **T** a la que la K vale eso.

**¿Qué pasa? Momento a momento:**
- **Momento 1:** I₂ a 1 atm.
- **Momento 2:** a la T buscada, de cada 50 I₂ se rompe 1 (2 %) y da 2 átomos. Esa proporción fija la Kp. Busco la T que da esa Kp.

**Lo que vamos a hacer:** ΔH° con las dos K (①, ②). Tabla con α para I₂ ⇌ 2 I (③) y la Kp para α = 0,02 (④). Van't Hoff otra vez, ahora con la T como incógnita (⑤, ⑥).

[[PLAN
1,8·10⁻⁴ a 872 K · 0,048 a 1173 K --[① ln (K₁/K₂) y paréntesis]--> −5,586 y −2,943·10⁻⁴ --[② ΔH°]--> !ΔH° ≈ 158 kJ/mol
α = 0,02, P_T = 1 atm --[③ tabla]--> n(1 − α) · 2nα --[④ Kp = 4α²P_T/(1 − α²)]--> Kp = 1,60·10⁻³ --[⑤ van't Hoff con 872 K]--> 1/T --[⑥ doy la vuelta]--> !T
]]

**① El logaritmo y el paréntesis**

$$\ln\dfrac{1{,}8\cdot10^{-4}}{0{,}048} = \ln(3{,}75\cdot10^{-3}) = -5{,}586 \qquad \dfrac{1}{1173} - \dfrac{1}{872} = 8{,}525\cdot10^{-4} - 1{,}1468\cdot10^{-3} = -2{,}943\cdot10^{-4}$$

**② ΔH°**

$$\Delta H^0 = \dfrac{8{,}314 \cdot (-5{,}586)}{-2{,}943\cdot10^{-4}} = 1{,}58\cdot10^{5}\ \text{J/mol} \approx 158\ \text{kJ/mol}$$

(El profesor redondea a 160 kJ/mol.)

**③ La tabla con α** (por cada I₂ que se rompe salen **2** I)

Igual que en el P9-8: no sé cuántos moles hay, así que los llamo **n** (se tachará), y se rompen **nα**. **La diferencia:** cada I₂ que se rompe da **2** átomos de I, así que salen **2nα**.

**Reacción** I₂ (g) → 2 I (g) (en equilibrio, ⇌)

| | I₂ | I | Total |
|---|---|---|---|
| Inicio | n | 0 | n |
| Cambio | −nα | +2nα | |
| **Equilibrio** | **n − nα = n(1 − α)** | **2nα** | **n − nα + 2nα = n(1 + α)** |
| Con 100 mol y α = 0,02 | 98 | 4 | 102 |

(Total: −nα + 2nα = +nα, así que n + nα = n(1 + α), como en el P9-8.)

**④ Kp para α = 0,02 y P_T = 1 atm**, trozo a trozo (es lo mismo que en el P9-8 ⑥; mira allí cada paso si te pierdes)

1. **Fracciones** (la n se tacha): y_I = 2α/(1 + α) · y_I₂ = (1 − α)/(1 + α).
2. **Presiones** (Dalton): P_I = 2α/(1 + α) · P_T · P_I₂ = (1 − α)/(1 + α) · P_T.
3. **La Kp:** Kp = P_I² / P_I₂ (el 2 de «2 I» va de exponente).
4. **Arriba, al cuadrado:** (2α)² = 2α · 2α = **4α²**. **De ahí sale el 4.** Y queda 4α²/(1 + α)² · P_T².
5. **Divido** como en el P9-8: se tacha una P_T y un (1 + α), y (1 + α)(1 − α) = 1 − α².

$$K_p = \dfrac{P_I^2}{P_{I_2}} = \dfrac{4\alpha^2 P_T}{1-\alpha^2} = \dfrac{4\cdot 0{,}02^2 \cdot 1}{1 - 0{,}02^2} = \dfrac{4\cdot 0{,}0004}{1 - 0{,}0004} = \dfrac{0{,}0016}{0{,}9996} = 1{,}60\cdot10^{-3}$$

**Comprobación con los números de la tabla** (100 mol, α = 0,02): fracciones 4/102 = 0,0392 y 98/102 = 0,961. Kp = 0,0392² / 0,961 = 0,00154/0,961 = **1,60·10⁻³** ✓.

**⑤ Van't Hoff con la T como incógnita** (punto conocido: K₁ = 1,8·10⁻⁴ a T₁ = 872 K; quiero la T a la que K = 1,60·10⁻³)

Es la misma ecuación del paso ②, pero ahora lo que no sé es **una temperatura**. Paso a paso:

1. **Escribo van't Hoff** con lo que sé (ΔH° = 1,58·10⁵ J/mol del paso ②):

$$\ln\dfrac{1{,}8\cdot10^{-4}}{1{,}60\cdot10^{-3}} = \dfrac{1{,}58\cdot10^{5}}{8{,}314}\left(\dfrac{1}{T} - \dfrac{1}{872}\right)$$

2. **Calculo lo que son números:** ln(1,8·10⁻⁴ / 1,60·10⁻³) = ln(0,1125) = **−2,185** · 1,58·10⁵ / 8,314 = **18 981** · 1/872 = **1,1468·10⁻³**:

$$-2{,}185 = 18\,981\cdot\left(\dfrac{1}{T} - 1{,}1468\cdot10^{-3}\right)$$

3. **Paso el 18 981 al otro lado dividiendo** (está multiplicando a todo el paréntesis): −2,185 / 18 981 = **−1,151·10⁻⁴**:

$$-1{,}151\cdot10^{-4} = \dfrac{1}{T} - 1{,}1468\cdot10^{-3}$$

4. **Paso el 1,1468·10⁻³ al otro lado sumando** (está restando):

$$\dfrac{1}{T} = 1{,}1468\cdot10^{-3} - 1{,}151\cdot10^{-4} = 1{,}0317\cdot10^{-3}$$

**⑥ Le doy la vuelta**

$$T = \dfrac{1}{1{,}0317\cdot10^{-3}} = 969\ \text{K}$$

**Comprobación de sentido:** la K que necesito (1,6·10⁻³) está entre las dos que me dan → la T tiene que estar entre 872 y 1173 K ✓.

RESULTADO: **ΔH° ≈ 1,6·10² kJ/mol · α = 2 % a T ≈ 969 K** (el profesor: 968 K)

**Lo que tienes que llevarte:**
- **Si una molécula se rompe en dos trozos iguales (como el I₂ en 2 I):** Kp = 4α²P_T/(1 − α²). El 4 sale de (2α)² = 4α².
- **Van't Hoff dos veces:** primero para ΔH°, luego para la T con la K que pide el problema.

## Tipo D · Reparto entre dos disolventes (extracción)

⚠️ No está en las diapositivas del Tema 9: es del Seminario 4 y de los exámenes.

**Cómo reconocerlo:** un soluto (casi siempre **I₂**) en **agua**, y se **agita con otro disolvente que no se mezcla** (CS₂, CCl₄, «un disolvente orgánico»). Te dan la **constante de reparto** (o «la solubilidad es X veces mayor en…») y preguntan **cuánto pasa** al otro disolvente o **cuánto queda** en el agua.

### La teoría que necesitas para este tipo (explicada desde cero)

⚠️ El reparto **no está en las diapositivas del Tema 9**: viene del Seminario 4 y de los exámenes. Pero es **un equilibrio más**, y se entiende igual.

#### Paso 1 · La idea en una frase

> **Un soluto (el yodo) que está en agua se pasa en buena parte a otro disolvente que no se mezcla con el agua, hasta que la proporción entre las dos capas es fija: esa proporción es K_D.**

**Reacción** I₂ (agua) → I₂ (orgánico) (en equilibrio: K_D = [I₂]org / [I₂]agua)

#### Paso 2 · Por qué el yodo se va al orgánico

- **Polar** = molécula con un lado un poco positivo y otro un poco negativo (como un imán pequeñito); **apolar** = sin esos lados. Las polares se atraen entre ellas; las apolares, entre ellas.
- El agua es **polar** y el I₂ es **apolar**: en agua está «incómodo» y se disuelve poco.
- El CCl₄ o el CS₂ son **apolares**: el I₂ está «a gusto» y se disuelve mucho («semejante disuelve a semejante», Tema 8).
- El agua y el orgánico **no se mezclan**: forman dos capas, como el agua y el aceite.

#### Paso 3 · La película del embudo, con números

[[IMG img/t9_TD_extraccion.svg 100%]]

Ejemplo: 10 moléculas de I₂ en agua, mismo volumen de orgánico, K_D = 4.
1. **Al principio:** las 10 están en el agua.
2. **Agito y dejo reposar:** el I₂ pasa de una capa a otra hasta el equilibrio. Con K_D = 4 y el mismo volumen, por cada 1 que queda en el agua hay 4 en el orgánico: **8 al orgánico, 2 en el agua**. Abro la llave y me llevo el orgánico.
3. **Segunda extracción con orgánico limpio:** de las 2 que quedaban, otra vez 4 de cada 5 al orgánico: 1,6 al orgánico y quedan 0,4.

**Comprobación de la K:** (8/V) / (2/V) = 4 ✓.

[[IMG img/t9_T_reparto.svg 100%]]

#### Paso 4 · Dos cosas que hay que tener claras

- **K_D va con concentraciones**, no con masas: cada masa, dividida entre **el volumen de su capa**. Si pongo poco orgánico, se lleva menos de lo que parece por la K.
- **El I₂ se conserva:** si al orgánico pasan x, en el agua quedan (total − x). Con eso, la K da una ecuación con una sola x.

**Truco:** varias extracciones pequeñas sacan más que una grande (P9-11).

**Recuerda:** K_D = [orgánico]/[agua]; x en una capa, total − x en la otra; cada extracción empieza con lo que quedó en el agua.

### Antes de los problemas: las herramientas de cálculo

**1. Inmiscibles y el embudo de decantación** (Tema 8, «semejante disuelve a semejante»)
- Agua (polar) y CCl₄ o CS₂ (apolares) **no se mezclan**: forman **dos capas**. La de abajo es la más densa (CCl₄ y CS₂ pesan más que el agua).
- El I₂ es apolar: está **mucho más a gusto** en el orgánico. Por eso K_D es grande.

**2. La K de reparto es de concentraciones** (masa ÷ volumen de **su** capa). Las masas en mg o g valen tal cual, porque la masa molar aparece arriba y abajo y se va: **no hace falta pasar a moles**.

$$K_D = \dfrac{[\text{I}_2]_{org}}{[\text{I}_2]_{agua}} = \dfrac{m_{org}/V_{org}}{m_{agua}/V_{agua}}$$

**3. Lo que se conserva:** el yodo no aparece ni desaparece. Si al orgánico pasan x, en el agua quedan (total − x). Es lo mismo que la fila del equilibrio de una tabla.

**4. Fracción que queda en el agua tras una extracción** ⚠️ (se deduce de lo anterior; no lo dio el profesor):

$$\text{queda} = \text{total}\cdot\dfrac{1}{1 + K_D\,\dfrac{V_{org}}{V_{agua}}}$$

**5. Rendimiento** (Tema 7): si una reacción va al 95 %, saca el 95 % de lo que diría la estequiometría. Para **obtener** una cantidad real, divido entre 0,95 (preparo para **más**).

**6. Ajuste redox en medio ácido** (Tema 7): está explicado paso a paso en `Redox_T7_tipos.pdf`. Aquí se repite entero en el P9-12.

### La historia, momento a momento

1. **Echo el orgánico** en el embudo de decantación: dos capas. Todo el soluto está en el agua.
2. **Agito:** el soluto pasa de una capa a otra en los dos sentidos (equilibrio dinámico).
3. **Reposo:** las capas se separan y el soluto queda **repartido**: concentración en el orgánico = K_D × concentración en el agua. Abro la llave y saco la capa de abajo.
4. (Si hay **segunda extracción**: pongo orgánico **limpio** y repito con lo que **quedó** en el agua.)

**Qué pienso en cada momento:**
- **El soluto se conserva:** x en el orgánico, total − x en el agua.
- **K_D es de concentraciones:** cada masa, dividida entre **su** volumen.
- «La solubilidad es 85 veces mayor en CCl₄» **es** K_D = 85.

[[PLAN
x = soluto en el orgánico --[① lo que se conserva]--> total − x en el agua --[② ÷ volumen de cada capa]--> concentraciones --[③ K_D]--> ecuación --[④ despejo]--> !x
]]

##### P9-10 · Seminario 4, grupo A (problema 2) · Extracción del yodo con CS₂

[[IMG img/t9_P9-10.svg 100%]]

### Los detalles del enunciado

- **«El coeficiente de reparto a 20 °C del yodo entre el disulfuro de carbono y el agua es 420»**: K = [I₂]CS₂/[I₂]agua = 420. El que se nombra **primero** va **arriba**.
- **«0,100 L de disolución acuosa que contiene 2,54 mg de I₂»**: el total de yodo y el volumen del agua (100 mL).
- **«agitando con 10,0 mL de CS₂»**: el volumen del orgánico. Mucho menos que el agua.
- **«la masa de yodo que se extrae»**: lo que pasa al CS₂ (x).

**¿Qué pasa? Momento a momento:**
- **Momento 1:** los 2,54 mg de I₂ están en el agua; el CS₂, limpio debajo.
- **Momento 2:** agito y dejo reposar: casi todo el I₂ se ha ido al CS₂ (le gusta 420 veces más).

@@SEM4_A2@@

##### P9-11 · Segunda convocatoria, 13 de septiembre de 2019 (ej. 5) · Yodo en CCl₄: una extracción y luego otra

[[SOL 108:248-362]]

[[IMG img/t9_P9-11.svg 100%]]

### Los detalles del enunciado

- **«25 mL de una disolución acuosa conteniendo 2,000 mg de I₂»**: total y volumen del agua.
- **«se agita con 5 mL de CCl₄ (inmiscible con el agua)»**: no se mezclan: dos capas.
- **«se deja separar y se retira la fase orgánica»**: me llevo el CCl₄ con su yodo. En el agua queda el resto.
- **«la solubilidad del I₂ es 85 veces mayor en CCl₄»**: **K_D = 85** (CCl₄/agua).
- **«y si se repite dicha extracción una segunda vez»**: con **otros 5 mL de CCl₄ limpio**, sobre el agua que quedó (que ya solo tiene lo que no se extrajo).
- **«M(I₂) = 253,81 g/mol»**: **sobra** (todo se puede hacer en mg).

**¿Qué pasa? Momento a momento:**
- **Momento 1:** 2,000 mg en 25 mL de agua.
- **Momento 2:** primera extracción: casi todo pasa al CCl₄; quedan 0,111 mg en el agua.
- **Momento 3:** retiro el CCl₄, pongo CCl₄ limpio y repito: del 0,111 mg vuelve a pasar casi todo; quedan 0,006 mg.

**Lo que vamos a hacer:** Planteo el reparto de la 1.ª extracción con x (①, ②) y despejo (③). Repito con lo que queda (④). Y miro el truco de la fracción que queda (⑤).

[[PLAN
2,000 mg: x al CCl₄, 2,000 − x en el agua --[① concentraciones]--> (x/5) y ((2,000 − x)/25) --[② K_D = 85]--> ecuación --[③ despejo]--> !quedan 0,111 mg
0,111 mg: y al CCl₄ nuevo --[④ lo mismo]--> !quedan 0,0062 mg
]]

**① Concentraciones tras la 1.ª extracción** (momento 2)

$$[\text{I}_2]_{CCl_4} = \dfrac{x}{5\ \text{mL}} \qquad [\text{I}_2]_{agua} = \dfrac{2{,}000 - x}{25\ \text{mL}}$$

**② K_D**

$$85 = \dfrac{x/5}{(2{,}000 - x)/25} = \dfrac{25\,x}{5\,(2{,}000 - x)} = \dfrac{5\,x}{2{,}000 - x}$$

**③ Despejo**

$$85\,(2{,}000 - x) = 5\,x \ \Rightarrow\ 170 = 90\,x \ \Rightarrow\ x = 1{,}889\ \text{mg al CCl}_4 \qquad \text{quedan } 2{,}000 - 1{,}889 = 0{,}111\ \text{mg}$$

**④ 2.ª extracción** (momento 3: mismo planteamiento con 0,111 mg)

$$85 = \dfrac{5\,y}{0{,}111 - y} \ \Rightarrow\ 85 \cdot 0{,}111 = 90\,y \ \Rightarrow\ y = 0{,}105\ \text{mg} \qquad \text{quedan } 0{,}111 - 0{,}105 = 0{,}0062\ \text{mg}$$

**⑤ El truco** ⚠️ (no lo pide, pero ayuda a entenderlo): en cada extracción queda en el agua **la misma fracción**:

$$\text{fracción que queda} = \dfrac{1}{1 + K_D\cdot\dfrac{V_{org}}{V_{agua}}} = \dfrac{1}{1 + 85\cdot\dfrac{5}{25}} = \dfrac{1}{18}$$

2,000/18 = 0,111 mg; 0,111/18 = 0,0062 mg ✓. **Una sola** extracción con 10 mL dejaría 2,000/(1 + 85·10/25) = 0,057 mg: **dos de 5 mL sacan más que una de 10 mL.**

RESULTADO: **quedan 0,11 mg tras la 1.ª extracción y ≈ 0,006 mg (≈ 0,01 mg) tras la 2.ª**

**Lo que tienes que llevarte:**
- **«X veces más soluble en…» = K_D = X.**
- **Cada extracción empieza con lo que quedó en el agua** y orgánico limpio.
- **Varias extracciones pequeñas sacan más que una grande.**

<div class="preg-aviso">🎓 <b>Pregunta de teoría de examen</b> · sale de lo que acabas de hacer</div>

Acabas de hacer dos extracciones seguidas con K_D = 85 (P9-11): esta pregunta es explicar con palabras lo que has calculado (mira otra vez el dibujo del embudo del principio del tipo).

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

##### P9-12 · Segundo parcial, 18 de diciembre de 2025 (ej. 5) · Se fabrica I₂ (redox con rendimiento) y se extrae (reparto)

[[SOL 186:505-640]]

[[IMG img/t9_P9-12.svg 100%]]

### Los detalles del enunciado

- **«Se genera I₂ a partir de la oxidación de KI con K₂Cr₂O₇ (que se reduce a Cr³⁺) en medio ácido (H₂SO₄)»**: primera parte, **Tema 7**: el I⁻ se oxida a I₂ y el dicromato se reduce a Cr³⁺. Hay que **ajustar desde cero**.
- **«¿Qué cantidades (en gramos) de KI y de K₂Cr₂O₇ hacen falta para generar 0,50 g de I₂, sabiendo que la reacción tiene un rendimiento del 95 %?»**: quiero **obtener de verdad** 0,50 g. Como solo sale el 95 % de lo teórico, tengo que **preparar para más**: teórico = real / 0,95.
- **«la mezcla de reacción, contenida en 100 mL de agua, se extrae con 30 mL de un disolvente orgánico»**: segunda parte, **reparto**: los 0,50 g de I₂ en 100 mL de agua, con 30 mL de orgánico.
- **«KD = 1,0·10²»**: K_D = [I₂]org/[I₂]agua = 100.
- **«¿Cuánto yodo … se podrá recuperar de la fase orgánica?»**: x, lo que pasa al orgánico.
- La solución no viene en el PDF (es del examen de 2025).

**¿Qué pasa? Momento a momento:**
- **Momento 1:** en el matraz, KI + K₂Cr₂O₇ + H₂SO₄ reaccionan y se forma I₂ (el 95 % de lo teórico): 0,50 g en 100 mL de agua.
- **Momento 2:** lo paso al embudo con 30 mL de orgánico, agito y reposo: casi todo el I₂ pasa al orgánico.

**Lo que vamos a hacer:** Ajusto la redox desde cero (①). Paso los 0,50 g reales a moles teóricos con el rendimiento (②). Con la reacción ajustada, moles y gramos de KI y K₂Cr₂O₇ (③). Después, el reparto con x (④, ⑤).

[[PLAN
semirreacciones --[① ajuste]--> Cr₂O₇²⁻ + 6 I⁻ + 14 H⁺ → 2 Cr³⁺ + 3 I₂ + 7 H₂O
0,50 g I₂ ÷ 253,81 --[② ÷ 0,95]--> 2,074·10⁻³ mol teóricos --[③ × 6/3 · × 1/3]--> !0,69 g KI · 0,20 g K₂Cr₂O₇
0,50 g: x al orgánico --[④ (x/30)/((0,50 − x)/100) = 100]--> ecuación --[⑤ despejo]--> !x ≈ 0,48 g
]]

**①a · Quién se oxida y quién se reduce.** El I pasa de −1 (I⁻) a 0 (I₂): **se oxida**. El Cr pasa de +6 (Cr₂O₇²⁻) a +3 (Cr³⁺): **se reduce**.

**①b · Semirreacción de oxidación** (2 I⁻ para hacer un I₂; pierden 2 e⁻)

**Reacción** 2 I⁻ → I₂ + 2 e⁻

**①c · Semirreacción de reducción** (medio ácido): ajusto el Cr (2), los O con H₂O (7), los H con H⁺ (14) y las cargas con e⁻ (izquierda −2 + 14 = +12; derecha 2·(+3) = +6 → faltan 6 e⁻ a la izquierda)

**Reacción** Cr₂O₇²⁻ + 14 H⁺ + 6 e⁻ → 2 Cr³⁺ + 7 H₂O

**①d · Igualo electrones** (la oxidación × 3) **y sumo**

**Reacción** Cr₂O₇²⁻ + 6 I⁻ + 14 H⁺ → 2 Cr³⁺ + 3 I₂ + 7 H₂O

**①e · Con las especies del enunciado** (K⁺ y SO₄²⁻ de espectadores)

**Reacción** K₂Cr₂O₇ + 6 KI + 7 H₂SO₄ → Cr₂(SO₄)₃ + 4 K₂SO₄ + 3 I₂ + 7 H₂O

**② Moles de I₂ teóricos** (los que tendría que dar si fuera al 100 %)

$$n_{real} = \dfrac{0{,}50\ \text{g}}{253{,}81\ \text{g/mol}} = 1{,}970\cdot10^{-3}\ \text{mol} \qquad n_{teórico} = \dfrac{1{,}970\cdot10^{-3}}{0{,}95} = 2{,}074\cdot10^{-3}\ \text{mol}$$

**③ Reactivos** (por cada 3 I₂: 6 KI y 1 K₂Cr₂O₇)

$$\text{KI}: \ 2{,}074\cdot10^{-3}\cdot\dfrac{6}{3} = 4{,}147\cdot10^{-3}\ \text{mol} \cdot 166{,}00 = 0{,}69\ \text{g}$$

$$\text{K}_2\text{Cr}_2\text{O}_7: \ 2{,}074\cdot10^{-3}\cdot\dfrac{1}{3} = 6{,}91\cdot10^{-4}\ \text{mol} \cdot 294{,}18 = 0{,}20\ \text{g}$$

**④ El reparto** (momento 2: x g al orgánico, 0,50 − x en el agua)

$$100 = \dfrac{x/30}{(0{,}50 - x)/100} = \dfrac{100\,x}{30\,(0{,}50 - x)}$$

**⑤ Despejo**

$$30\,(0{,}50 - x) = x \ \Rightarrow\ 15 = 31\,x \ \Rightarrow\ x = 0{,}48\ \text{g}$$

RESULTADO: **0,69 g de KI y 0,20 g de K₂Cr₂O₇ · se recuperan ≈ 0,48 g de I₂ en el orgánico (97 %)**

**Lo que tienes que llevarte:**
- **Rendimiento:** lo que quiero obtener ÷ rendimiento = lo que tengo que preparar (siempre **más**).
- **Dos temas en un problema:** primero la estequiometría redox (Tema 7) y luego el equilibrio de reparto (Tema 9). Cada parte con su película.
