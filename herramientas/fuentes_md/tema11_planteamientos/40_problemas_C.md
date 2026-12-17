## Tipo C · Hidróxidos: solubilidad y pH

**Cómo reconocerlo:** el precipitado es un **hidróxido** (Fe(OH)₂, Al(OH)₃, Mg(OH)₂, Cd(OH)₂, Cu(OH)₂…) y en el enunciado salen **pH**, NH₃, NH₄⁺, ácido acético, tampones o «separar dos metales». Te preguntan **a qué pH** empieza a precipitar, **cuánto ácido o base** echar para que no precipite, o **en qué intervalo de pH** se separan dos metales.

### La teoría que necesitas para este tipo (explicada desde cero)

#### Paso 1 · Solubilidad y pH (diap. 12)

**Primero, qué es un hidróxido.** Es una sal cuyo ion negativo es el **OH⁻** (el ion hidróxido del Tema 10, el que hace básica una disolución). Mg(OH)₂ = un Mg²⁺ y **dos** OH⁻; Fe(OH)₃ = un Fe³⁺ y **tres** OH⁻. Casi todos son **poco solubles**: precipitan como polvos o «gelatinas».

**La idea de la diapositiva 12:** si el ion negativo de la sal es una **base** (y el OH⁻ es LA base), **el pH cambia cuánto se disuelve**. Vamos momento a momento con el Mg(OH)₂.

[[IMG img/t11_T_ph.svg 100%]]

**Momento 1 · En agua.** El Mg(OH)₂ casi no se disuelve. Su equilibrio (salas: fondo ⇌ iones nadando) es:

**Reacción** Mg(OH)₂ (s) ⇌ Mg²⁺ + 2 OH⁻

$$K_{ps} = [\text{Mg}^{2+}]\cdot[\text{OH}^-]^2 = 1{,}8\cdot 10^{-11}$$

**Momento 2 · Echo ácido (H₃O⁺).** El H₃O⁺ y el OH⁻ **se anulan** y forman agua (Tema 10: H₃O⁺ + OH⁻ → 2 H₂O). Así que el ácido **se va comiendo los OH⁻** que nadan en la sala B.

**Momento 3 · El sólido se disuelve.** Como faltan OH⁻ nadando, **vuelven menos** al cristal, pero **siguen saliendo** igual: el sólido se va deshaciendo. Es **Le Châtelier** (Tema 9): quito un producto → el equilibrio va hacia la derecha → **se disuelve más**. Si echo ácido suficiente, **se disuelve todo**.

**Momento 4 · Al revés: subo el pH** (echo OH⁻, por ejemplo con NaOH o NH₃). Es el **ion común** del Tipo A: hay más OH⁻ nadando, vuelven más al cristal → **se disuelve menos**.

**¿Cómo de fuerte es el efecto del ácido? La K de la reacción completa, paso a paso.** Aquí necesitas la **regla de sumar reacciones** del Tema 9 (Tipo A, Paso 3, el de las «reglas raras»). Si no te acuerdas, vuelve a mirarla: es la de las salas A → B → C, donde **sumar reacciones = multiplicar sus K**.

[[IMG img/t11_Z11_suma.svg 100%]]

- **Reacción 1, el sólido se disuelve:** Mg(OH)₂ ⇌ Mg²⁺ + 2 OH⁻, con **K₁ = Kps = 1,8·10⁻¹¹** (diminuta).
- **Reacción 2, el ácido se come los dos OH⁻:** 2 OH⁻ + 2 H₃O⁺ ⇌ 4 H₂O. ¿Cuál es su K? Mira el agua del Tema 10: **2 H₂O ⇌ H₃O⁺ + OH⁻, con K = Kw = 10⁻¹⁴**. La reacción 2 es esa misma pero:
  - **al revés** (H₃O⁺ + OH⁻ → agua) → la K se da la vuelta: **1/Kw = 1/10⁻¹⁴ = 10¹⁴**;
  - y **dos veces** (2 OH⁻ y 2 H₃O⁺) → la K se eleva al cuadrado: **(10¹⁴)² = 10²⁸**.
  - Así que **K₂ = 1/Kw² = 10²⁸**: un número gigantesco, la reacción va **hasta el final**.
- **Sumo las dos reacciones.** Los 2 OH⁻ salen en la 1 (a la derecha) y se gastan en la 2 (a la izquierda): **se tachan**. Queda:

$$\text{Mg(OH)}_2 + 2\,\text{H}_3\text{O}^+ \rightleftharpoons \text{Mg}^{2+} + 4\,\text{H}_2\text{O} \qquad K = K_1\cdot K_2 = \dfrac{K_{ps}}{K_w^2} = \dfrac{1{,}8\cdot 10^{-11}}{(10^{-14})^2} = 1{,}8\cdot 10^{17}$$

**Cómo se hace esa cuenta:** (10⁻¹⁴)² = 10⁻²⁸ (al elevar una potencia de 10 al cuadrado, el exponente se multiplica por 2). Dividir entre 10⁻²⁸ es lo mismo que multiplicar por 10²⁸. Y 1,8·10⁻¹¹ · 10²⁸ = 1,8·10⁻¹¹⁺²⁸ = **1,8·10¹⁷** (al multiplicar potencias de 10, los exponentes se suman).

**Qué quiere decir:** una K de 10¹⁷ es **enorme** (Tema 9: K grande → casi todo a la derecha). **En medio ácido el Mg(OH)₂ se disuelve casi entero** (diap. 12). ⚠️ Esta K y su cuenta no están escritas en la diapositiva: la diapositiva solo dice que en ácido se disuelve; la cuenta es para que veas **cuánto**.

**En una frase:** hidróxido + **ácido** → se disuelve; hidróxido + **base** → se disuelve menos (ion común).

#### Paso 2 · A qué pH precipita un hidróxido (⚠️ la cuenta no está en las diapositivas, pero es su Kps)

Para un metal Mⁿ⁺ con concentración c, **empieza** a precipitar M(OH)ₙ cuando Q = Kps:

$$c\cdot[\text{OH}^-]^n = K_{ps} \quad\Rightarrow\quad [\text{OH}^-] = \sqrt[n]{\dfrac{K_{ps}}{c}} \quad\Rightarrow\quad \text{pOH} \quad\Rightarrow\quad \text{pH} = 14 - \text{pOH}$$

- **Por debajo** de ese pH: no precipita (todo disuelto).
- **Por encima**: precipita, y cuanto más alto el pH, menos metal queda disuelto.

**Ejemplo con números** (con la Kps que da el P11-13, 7,1·10⁻¹²; cada problema trae la suya): Mg²⁺ 0,0100 M, Kps(Mg(OH)₂) = 7,1·10⁻¹² → [OH⁻] = √(7,1·10⁻¹²/0,0100) = 2,66·10⁻⁵ M → pOH 4,57 → **pH 9,43**.

[[IMG img/t11_T_hidrox.svg 100%]]

#### Paso 3 · Separar dos metales con el pH

Cada hidróxido empieza a precipitar a un pH distinto. **Si subo el pH justo hasta antes de que empiece el segundo**, el primero ya ha precipitado (casi todo) y el segundo sigue disuelto. Es la **precipitación fraccionada del tipo B**, pero el «reactivo» es el **OH⁻** y se controla con el **pH**.

**¿Y cómo fijo el pH?** Con un **tampón** (Tema 10): NH₃/NH₄⁺ para pH ≈ 9; acético/acetato para pH ≈ 4-5. Por eso en estos problemas sale Henderson-Hasselbalch.

**Recuerda en tres líneas:**
1. **Hidróxidos:** más pH → menos soluble; más ácido → más soluble (diap. 12).
2. **pH al que empieza:** Kps → [OH⁻] → pOH → pH.
3. **Para fijarlo, un tampón** (Tema 10): [OH⁻] = Kb·[B]/[BH⁺], o pH = pKa + log(base/ácido).

### Antes de los problemas: las herramientas de cálculo

**1. De [OH⁻] a pH y vuelta:** pOH = −log[OH⁻]; pH = 14 − pOH; [OH⁻] = 10^(pH−14).

**2. Raíces:** Fe(OH)₂ y Mg(OH)₂ → raíz **cuadrada**; Al(OH)₃ y Fe(OH)₃ → raíz **cúbica**.

**3. Base débil (Tema 10):** B + H₂O ⇌ BH⁺ + OH⁻ → Kb = x²/(c − x). Si sé el x que quiero, despejo c: **c = x²/Kb + x**.

**4. Tampón con una base débil (Tema 10):**

$$[\text{OH}^-] = K_b\cdot\dfrac{[\text{NH}_3]}{[\text{NH}_4^+]} \qquad \text{ó} \qquad \text{pH} = pK_a(\text{NH}_4^+) + \log\dfrac{[\text{NH}_3]}{[\text{NH}_4^+]}, \quad pK_a = 14 - pK_b$$

**5. Al echar un ácido fuerte a una base débil** (NH₃ + HCl): NH₃ + H₃O⁺ → NH₄⁺ + H₂O, reacción completa (tipo C del Tema 10): los mmol de HCl se convierten en mmol de NH₄⁺.

### La historia, momento a momento

1. **Lo que hay:** el metal disuelto (o el hidróxido sólido) y, a veces, un ácido, una base o un tampón.
2. **¿Qué [OH⁻] permite la Kps?** Con la concentración del metal, la Kps me da la [OH⁻] **máxima** sin que precipite (o la **mínima** para que empiece).
3. **¿Qué tengo que echar para tener esa [OH⁻]?** Base débil, tampón, ácido para frenarla… Aquí entra el Tema 10.

**Qué pienso en cada momento:**
- ¿Me piden que **precipite** (busco el pH mínimo) o que **no precipite** (busco el pH máximo)?
- ¿Cuántos OH⁻ tiene el hidróxido? (raíz cuadrada o cúbica)
- ¿Qué tengo en el vaso para fijar el pH? Base débil sola → Kb y x. Base + su ácido → tampón.

[[PLAN
[Mⁿ⁺] --[① Kps: ⁿ√(Kps/c)]--> [OH⁻] límite --[② pOH, 14 − pOH]--> !pH límite
[OH⁻] límite --[③ Kb ó Henderson (Tema 10)]--> lo que hay que echar --[④ mol → g ó mL]--> !cantidad
]]

##### P11-11 · 2ª convocatoria, 4 de julio de 2025 (ej. 5) · ¿Cuánta base débil para que empiece a precipitar Fe(OH)₂?

[[SOL 181:683-770]]

[[IMG img/t11_P11-11.svg 100%]]

### Los detalles del enunciado

- **«microlitros de una disolución 0,10 M de base débil (B)»**: la base que echo; la incógnita es su volumen (en µL: muy poquito).
- **La reacción que da el enunciado** (B + H₂O ⇌ BH⁺ + OH⁻): la base da OH⁻ **solo en parte** (pKb = 4,74, como el NH₃).
- **«para iniciar la precipitación de Fe(OH)₂»**: **empieza** → Q = Kps.
- **«100 mL de una disolución de FeCl₂ 1,0·10⁻⁴ M»**: [Fe²⁺] = 1,0·10⁻⁴ M.
- **«Supón volumen constante»**: los µL no cambian los 100 mL.
- **Kps(Fe(OH)₂) = 1,6·10⁻¹⁴**: Fe(OH)₂ ⇌ Fe²⁺ + 2 OH⁻.

**Datos:** [Fe²⁺] = 1,0·10⁻⁴ M · V = 100 mL · c(B) = 0,10 M · pKb = 4,74 · Kps = 1,6·10⁻¹⁴. **Me piden:** µL de B.

**¿Qué pasa? Momento a momento:**
- **Momento 1:** Fe²⁺ disuelto, pH ≈ 7: no precipita.
- **Momento 2:** echo un poco de B: se forma algo de OH⁻ (B + H₂O ⇌ BH⁺ + OH⁻).
- **Momento 3:** cuando [OH⁻] llega al valor que pide la Kps, aparece el primer Fe(OH)₂.

**Reacción** Fe(OH)₂ (s) ⇌ Fe²⁺ + 2 OH⁻ · B + H₂O ⇌ BH⁺ + OH⁻

**Lo que vamos a hacer:** [OH⁻] para que empiece (①). Concentración de B que da ese OH⁻ (②, Tema 10 al revés). mmol de B y µL (③).

[[PLAN
[Fe²⁺] = 1,0·10⁻⁴ --[① √(Kps/[Fe²⁺])]--> [OH⁻] = 1,26·10⁻⁵ M --[② c_B = x²/Kb + x]--> c_B en el vaso --[③ × 100 mL / 0,10 M]--> !µL de B
]]

**① El OH⁻ para que empiece**

$$[\text{OH}^-] = \sqrt{\dfrac{1{,}6\cdot 10^{-14}}{1{,}0\cdot 10^{-4}}} = 1{,}26\cdot 10^{-5}\ \text{M}$$

**② Cuánta B hace falta en el vaso** (la base débil del Tema 10, despejando c). Kb = 10⁻⁴·⁷⁴ = 1,82·10⁻⁵; x = [OH⁻] = 1,26·10⁻⁵:

$$K_b = \dfrac{x^2}{c_B - x} \quad\Rightarrow\quad c_B = \dfrac{x^2}{K_b} + x = \dfrac{(1{,}26\cdot 10^{-5})^2}{1{,}82\cdot 10^{-5}} + 1{,}26\cdot 10^{-5} = 2{,}14\cdot 10^{-5}\ \text{M}$$

(Aquí **no** vale el atajo: c_B no es mucho mayor que Kb y la base se rompe en un 59 %.)

**③ Volumen de B 0,10 M**

$$n = 2{,}14\cdot 10^{-5}\ \tfrac{\text{mol}}{\text{L}}\cdot 0{,}100\ \text{L} = 2{,}14\cdot 10^{-6}\ \text{mol} \qquad V = \dfrac{2{,}14\cdot 10^{-6}}{0{,}10} = 2{,}1\cdot 10^{-5}\ \text{L} = 21\ \mu\text{L}$$

RESULTADO: **≈ 21 µL de B 0,10 M** (el profesor da 23 µL ⚠️: con estos datos sale 21; la diferencia puede ser de redondeo y no cambia la idea)

**Lo que tienes que llevarte:**
- **Kps → [OH⁻] → cuánta base** (el Tema 10 al revés).
- Con concentraciones tan pequeñas la base débil **se rompe mucho**: no uses el atajo x = √(Kb·c).

##### P11-12 · 2ª convocatoria, 5 de julio de 2024 (ej. 6) y Segundo parcial, 16 de enero de 2012 (ej. 4) · Al(OH)₃ en ácido acético: ¿cuánto acetato puedo echar?

[[SOL 173:354-505]]

[[SOL|El mismo problema en 2012| 20:612-723]]

[[IMG img/t11_P11-12.svg 100%]]

### Los detalles del enunciado

- **«Al(OH)₃ ⇌ Al³⁺ + 3 OH⁻, Kps = 1,3·10⁻³³»**: tres OH⁻ → raíz **cúbica**.
- **a) «pH mínimo al que precipita… 0,075 M en Al³⁺»**: por debajo no precipita; a ese pH empieza.
- **b) «[Al³⁺] = 0,075 M y [CH₃COOH] = 1,00 M»**: en el vaso hay ácido acético (pH ≈ 2,4, no precipita).
- **«cantidad máxima de CH₃COONa que se puede añadir»**: al echar acetato se forma un **tampón** acético/acetato y el pH **sube**. El máximo es el que lleva el pH justo al del apartado a).
- **«250,0 mL», «volumen constante»**: [CH₃COO⁻] × 0,2500 L = mol de CH₃COONa.
- **pKa = 4,74** (2024) o Ka = 1,8·10⁻⁵ (2012): da lo mismo.

**Datos:** [Al³⁺] = 0,075 M · Kps = 1,3·10⁻³³ · [CH₃COOH] = 1,00 M · pKa = 4,74 · V = 250,0 mL · M = 82,03 g/mol. **Me piden:** a) pH; b) g de CH₃COONa.

**¿Qué pasa? Momento a momento:**
- **Momento 1:** Al³⁺ en ácido acético 1,00 M: pH ≈ 2,4, muy poco OH⁻: no precipita.
- **Momento 2:** echo CH₃COONa: se forma el tampón CH₃COOH/CH₃COO⁻ y el pH sube.
- **Momento 3:** cuando el pH llega a 3,41, el OH⁻ es justo el que pide la Kps: empieza el Al(OH)₃. Ese es el máximo de acetato.

**Reacción** Al(OH)₃ (s) ⇌ Al³⁺ + 3 OH⁻ · CH₃COOH + H₂O ⇌ CH₃COO⁻ + H₃O⁺

**Lo que vamos a hacer:** [OH⁻] con la Kps (①) → pH (②). Henderson-Hasselbalch al revés: el [CH₃COO⁻] que da ese pH (③). A gramos (④).

[[PLAN
[Al³⁺] = 0,075 --[① ∛(Kps/[Al³⁺])]--> [OH⁻] = 2,59·10⁻¹¹ --[② pOH, 14 − pOH]--> !pH = 3,41
pH = 3,41 --[③ Henderson: [CH₃COO⁻] = Ka·[CH₃COOH]/[H₃O⁺]]--> [CH₃COO⁻] = 0,047 M --[④ × 0,2500 L × 82,03]--> !g de CH₃COONa
]]

**① El OH⁻ para que empiece**

$$[\text{OH}^-] = \sqrt[3]{\dfrac{1{,}3\cdot 10^{-33}}{0{,}075}} = 2{,}59\cdot 10^{-11}\ \text{M}$$

**② pH:** pOH = 10,59 → **pH = 3,41**. Fíjate: el Al(OH)₃ precipita ¡a pH ácido! Su Kps es tan pequeña que basta poquísimo OH⁻.

**③ El acetato que da ese pH** ([H₃O⁺] = 10⁻³·⁴¹ = 3,86·10⁻⁴ M; Ka = 1,82·10⁻⁵)

$$K_a = \dfrac{[\text{CH}_3\text{COO}^-][\text{H}_3\text{O}^+]}{[\text{CH}_3\text{COOH}]} \quad\Rightarrow\quad [\text{CH}_3\text{COO}^-] = \dfrac{1{,}82\cdot 10^{-5}\cdot 1{,}00}{3{,}86\cdot 10^{-4}} = 0{,}047\ \text{M}$$

(Es lo mismo que pH = pKa + log([CH₃COO⁻]/[CH₃COOH]) despejado.)

**④ Gramos**

$$m = 0{,}047\ \tfrac{\text{mol}}{\text{L}}\cdot 0{,}2500\ \text{L}\cdot 82{,}03\ \tfrac{\text{g}}{\text{mol}} = 0{,}96\ \text{g}$$

RESULTADO: **a) pH = 3,41 · b) 0,96 g de CH₃COONa**

**Lo que tienes que llevarte:**
- **El tampón fija el pH, y el pH fija el OH⁻** que «ve» la Kps.
- **Pasos:** Kps → OH⁻ → pH → Henderson → sal.

##### P11-13 · 3ª convocatoria, 20 de octubre de 2023 (ej. 5) · Separar Cd²⁺ y Mg²⁺ con el pH y fabricar el tampón

[[SOL 165:70-188]]

[[IMG img/t11_P11-13.svg 100%]]

### Los detalles del enunciado

- **«0,0100 mol/L de cada uno de los iones Cd²⁺ y Mg²⁺»**: dos metales; los dos forman hidróxidos M(OH)₂.
- **a) «¿A qué pH… precipitar la cantidad máxima de uno de ellos… sin precipitar el otro?»**: subir el pH **justo hasta el borde** de que empiece el segundo. Ese pH es el del segundo.
- **b) «¿Qué porcentaje del ion precipitado quedará todavía en disolución?»**: el del tipo B: cuánto queda del primero cuando empieza el segundo.
- **c) «¿Qué volúmenes de NH₃ 0,025 M y NH₄Cl 0,025 M… 1 L… de ese pH?»**: un **tampón** NH₃/NH₄⁺ (tipo B del Tema 10). Como las dos tienen la **misma concentración**, la relación de moles = relación de volúmenes.
- **Kps(Mg(OH)₂) = 7,1·10⁻¹² · Kps(Cd(OH)₂) = 4,5·10⁻¹⁵ · pKb = 4,74** → pKa(NH₄⁺) = 9,26.

**Datos:** [Cd²⁺] = [Mg²⁺] = 0,0100 M · las dos Kps · pKb = 4,74. **Me piden:** pH, % de Cd que queda, volúmenes.

**¿Qué pasa? Momento a momento:**
- **Momento 1:** los dos disueltos, subo el pH.
- **Momento 2:** a pH 7,83 empieza el Cd(OH)₂ (Kps más pequeña); el Mg²⁺ sigue disuelto.
- **Momento 3:** sigo subiendo; el Cd²⁺ va precipitando. A pH 9,43 empezaría el Mg(OH)₂: **paro ahí**.

**Reacción** Cd(OH)₂ (s) ⇌ Cd²⁺ + 2 OH⁻ · Mg(OH)₂ (s) ⇌ Mg²⁺ + 2 OH⁻

**Lo que vamos a hacer:** [OH⁻] y pH a los que empieza cada uno (①). Me quedo en el pH del Mg (②). Cd²⁺ que queda a ese pH (③). Tampón: relación NH₃/NH₄⁺ (④) y volúmenes (⑤).

[[PLAN
cada ion 0,0100 --[① √(Kps/c), pH]--> Cd empieza 7,83 · Mg empieza 9,43 --[② paro antes del Mg]--> !pH 9,43
[OH⁻] del Mg --[③ Kps(Cd)/[OH⁻]²]--> [Cd²⁺] queda --[%]--> !0,063 %
pH 9,43 --[④ Henderson, pKa 9,26]--> NH₃/NH₄⁺ = 1,48 --[⑤ V₁ + V₂ = 1 L]--> !volúmenes
]]

**① A qué pH empieza cada uno**

$$\text{Mg: } [\text{OH}^-] = \sqrt{\dfrac{7{,}1\cdot 10^{-12}}{0{,}0100}} = 2{,}66\cdot 10^{-5} \to \text{pH } 9{,}43 \qquad \text{Cd: } [\text{OH}^-] = \sqrt{\dfrac{4{,}5\cdot 10^{-15}}{0{,}0100}} = 6{,}7\cdot 10^{-7} \to \text{pH } 7{,}83$$

**② El pH:** el Cd(OH)₂ empieza antes. Para precipitar **el máximo de Cd** sin que caiga el Mg, llevo el pH a **9,43** (justo antes de que empiece el Mg(OH)₂).

**③ El Cd²⁺ que queda** ([OH⁻] = 2,66·10⁻⁵ M)

$$[\text{Cd}^{2+}] = \dfrac{4{,}5\cdot 10^{-15}}{(2{,}66\cdot 10^{-5})^2} = 6{,}3\cdot 10^{-6}\ \text{M} \ \to\ \dfrac{6{,}3\cdot 10^{-6}}{0{,}0100}\cdot 100 = 0{,}063\ \%$$

Menos del 0,1 %: el Cd está completo (de hecho, ya era completo a pH 9,33).

**④ El tampón** (Tema 10): pKa(NH₄⁺) = 14 − 4,74 = 9,26

$$9{,}43 = 9{,}26 + \log\dfrac{n_{\text{NH}_3}}{n_{\text{NH}_4^+}} \quad\Rightarrow\quad \dfrac{n_{\text{NH}_3}}{n_{\text{NH}_4^+}} = 10^{0{,}17} = 1{,}48$$

**⑤ Volúmenes** (despacio, que aquí se salta pasos):

**1. De moles a volúmenes.** El 1,48 de ④ es una relación de **moles**: por cada mol de NH₄⁺ tiene que haber 1,48 mol de NH₃. Los moles de cada uno son n = M·V, y **las dos disoluciones son 0,025 M**:

$$\frac{n_{\text{NH}_3}}{n_{\text{NH}_4^+}} = \frac{0{,}025\cdot V_{\text{NH}_3}}{0{,}025\cdot V_{\text{NH}_4\text{Cl}}} = \frac{V_{\text{NH}_3}}{V_{\text{NH}_4\text{Cl}}} = 1{,}48$$

El 0,025 está arriba y abajo y **se tacha**: la relación de volúmenes es la misma que la de moles. O sea, **por cada 1 mL de NH₄Cl echo 1,48 mL de NH₃**:

$$V_{\text{NH}_3} = 1{,}48\cdot V_{\text{NH}_4\text{Cl}} \qquad \text{(ecuación 1)}$$

**2. Lo que pide el enunciado: 1 L de tampón.** Los dos volúmenes juntos tienen que sumar 1 L = 1000 mL:

$$V_{\text{NH}_3} + V_{\text{NH}_4\text{Cl}} = 1000\ \text{mL} \qquad \text{(ecuación 2)}$$

**3. Meto la 1 en la 2.** Donde pone V(NH₃) escribo 1,48·V(NH₄Cl):

$$1{,}48\cdot V_{\text{NH}_4\text{Cl}} + 1\cdot V_{\text{NH}_4\text{Cl}} = 1000 \;\Rightarrow\; 2{,}48\cdot V_{\text{NH}_4\text{Cl}} = 1000$$

(1,48 trozos de NH₃ + 1 trozo de NH₄Cl = **2,48 trozos** que llenan los 1000 mL.)

**4. Despejo** (el 2,48 está multiplicando, pasa dividiendo):

$$V_{\text{NH}_4\text{Cl}} = \frac{1000}{2{,}48} = 403\ \text{mL}$$

**5. El NH₃ es lo que falta hasta 1000:** V(NH₃) = 1000 − 403 = **597 mL**. Compruebo con la ecuación 1: 1,48 × 403 = 597 ✓.

RESULTADO: **a) pH 9,43 (precipita el Cd(OH)₂) · b) queda el 0,063 % del Cd²⁺ · c) 597 mL de NH₃ + 403 mL de NH₄Cl** (el profesor da 0,064 %: redondeo)

**Lo que tienes que llevarte:**
- **Precipitación fraccionada con pH:** el «reactivo» es el OH⁻ y lo controlo con un tampón.
- **El pH de trabajo es el del que NO quiero que precipite** (el borde).

##### P11-14 · 3ª convocatoria, 1 de diciembre de 2021 (ej. 5) · Mn(OH)₂ en un tampón acético

[[SOL 139:540-617]]

[[IMG img/t11_P11-14.svg 100%]]

### Los detalles del enunciado

- **«solubilidad del Mn(OH)₂ (en gramos por litro)»**: s en mol/L × 88,953 g/mol.
- **«disolución reguladora… 0,100 M en ácido acético y 0,500 M en acetato sódico»**: un tampón: **fija el pH**. Aunque se disuelva Mn(OH)₂ (que aporta OH⁻), el tampón se lo come y el pH no cambia ⚠️.
- **Kps = 1,9·10⁻¹³ · pKa = 4,74**.

**Datos:** [CH₃COOH] = 0,100 M · [CH₃COO⁻] = 0,500 M · pKa = 4,74 · Kps = 1,9·10⁻¹³. **Me piden:** s en g/L.

**¿Qué pasa? Momento a momento:**
- **Momento 1:** el tampón tiene un pH de 5,44: casi no hay OH⁻.
- **Momento 2:** echo Mn(OH)₂. Con tan poco OH⁻, Q queda muy por debajo de la Kps: **se disuelve**.
- **Momento 3:** ¿hasta cuánto? s = Kps / [OH⁻]². Sale un número absurdo: se disuelve **todo**.

**Reacción** Mn(OH)₂ (s) ⇌ Mn²⁺ + 2 OH⁻

**Lo que vamos a hacer:** pH del tampón (①) → [OH⁻] (②). s = Kps/[OH⁻]² (③) y a g/L (④).

[[PLAN
tampón 0,100 / 0,500 --[① Henderson]--> pH 5,44 --[② 10^(pH−14)]--> [OH⁻] = 2,7·10⁻⁹ --[③ Kps/[OH⁻]²]--> s --[④ × 88,953]--> !g/L
]]

**① pH del tampón**

$$\text{pH} = 4{,}74 + \log\dfrac{0{,}500}{0{,}100} = 4{,}74 + 0{,}70 = 5{,}44$$

**② OH⁻:** [OH⁻] = 10^(5,44 − 14) = 2,7·10⁻⁹ M.

**③ Solubilidad:** s = [Mn²⁺] cuando Q = Kps, con el OH⁻ fijado por el tampón:

$$s = \dfrac{K_{ps}}{[\text{OH}^-]^2} = \dfrac{1{,}9\cdot 10^{-13}}{(2{,}7\cdot 10^{-9})^2} = 2{,}5\cdot 10^{4}\ \text{M}$$

**④ En g/L:** 2,5·10⁴ × 88,953 = **2,2·10⁶ g/L**. Ningún litro puede tener 2 toneladas disueltas: significa que **se disuelve todo lo que eches** (⚠️ en la práctica, el tampón se acabaría antes).

RESULTADO: **s = 2,2·10⁶ g/L: completamente soluble**

**Lo que tienes que llevarte:**
- **En un tampón ácido, un hidróxido es soluble:** es la diapositiva 12 con números.
- Si sale un número absurdo, interprétalo: «completamente soluble».

##### P11-15 · 2ª convocatoria, 14 de septiembre de 2021 (ej. 4) · Sulfato de cobre en la piscina

[[SOL 137:70-181]]

[[IMG img/t11_P11-15.svg 100%]]

### Los detalles del enunciado

- **«CuSO₄… en proporción de 0,40 ppm»**: 0,40 mg/L de CuSO₄ → 0,40·10⁻³/159,61 = **2,51·10⁻⁶ M** de Cu²⁺.
- **«límite máximo de pH… para que no precipite el Cu(OH)₂»**: el pH al que **empieza** (por encima, precipita).
- **«si a 5 L… añadimos 1 mL de NaOH 0,01 M»**: 0,01 mmol de OH⁻ en ≈ 5 L → [OH⁻] = 2·10⁻⁶ M. Calculo Q y comparo (⚠️ tomo el agua como neutra y solo cuento el OH⁻ de la NaOH, como el profesor).
- **Kps(Cu(OH)₂) = 1,8·10⁻¹⁹**.

**Datos:** 0,40 ppm de CuSO₄ · M = 159,61 · Kps = 1,8·10⁻¹⁹. **Me piden:** pH máximo; ¿precipita con la NaOH?

**¿Qué pasa? Momento a momento:**
- **Momento 1:** el Cu²⁺ disuelto en la piscina (2,5·10⁻⁶ M).
- **Momento 2:** si el pH sube por encima del límite, aparece Cu(OH)₂ (agua turbia).
- **Momento 3:** echo un mililitro de NaOH: ¿Q pasa la Kps?

**Reacción** Cu(OH)₂ (s) ⇌ Cu²⁺ + 2 OH⁻

**Lo que vamos a hacer:** [Cu²⁺] (①). [OH⁻] máximo y pH (②). OH⁻ que pone la NaOH (③) y Q (④).

[[PLAN
0,40 ppm --[① / 159,61]--> [Cu²⁺] = 2,51·10⁻⁶ --[② √(Kps/[Cu²⁺]), pH]--> !pH máx 7,4
1 mL NaOH 0,01 M --[③ / 5 L]--> [OH⁻] = 2·10⁻⁶ --[④ Q = [Cu²⁺][OH⁻]²]--> !Q > Kps: precipita
]]

**① Cobre:** [Cu²⁺] = 0,40·10⁻³ g/L / 159,61 g/mol = 2,51·10⁻⁶ M.

**② pH máximo**

$$[\text{OH}^-] = \sqrt{\dfrac{1{,}8\cdot 10^{-19}}{2{,}51\cdot 10^{-6}}} = 2{,}68\cdot 10^{-7}\ \text{M} \to \text{pOH } 6{,}57 \to \text{pH } 7{,}43$$

**③ El OH⁻ de la NaOH:** 1 mL × 0,01 M = 0,01 mmol en 5 L → [OH⁻] = 2·10⁻⁶ M.

**④ ¿Precipita?**

$$Q = 2{,}51\cdot 10^{-6}\cdot(2\cdot 10^{-6})^2 = 1\cdot 10^{-17} > 1{,}8\cdot 10^{-19}$$

RESULTADO: **a) pH máximo 7,4 · b) Q = 1·10⁻¹⁷ > Kps: sí precipita Cu(OH)₂**

**Lo que tienes que llevarte:**
- **«Límite máximo de pH para que no precipite»** = pH al que empieza.
- **¿Precipita?** = Q con lo que hay, comparado con la Kps.

##### P11-16 · Segundo parcial, 15 de enero de 2020 (ej. 3) · MgCl₂ en amoníaco: cuánto HCl para que no precipite

[[SOL 115:410-486]]

[[IMG img/t11_P11-16.svg 100%]]

### Los detalles del enunciado

- **«1,000 L de MgCl₂ 0,010 M en NH₃ 0,05 M»**: el NH₃ es una base: da OH⁻ y haría precipitar el Mg(OH)₂.
- **«sin que precipite Mg(OH)₂»**: tengo que **bajar** el [OH⁻] hasta el máximo que permite la Kps.
- **«volumen mínimo de HCl 12 M»**: el HCl convierte NH₃ en NH₄⁺ (NH₃ + H₃O⁺ → NH₄⁺, completa) y forma un **tampón** NH₃/NH₄⁺ que baja el OH⁻.
- **«no hay variación de volumen»**: mmol de HCl = mmol de NH₄⁺ en 1 L.
- **Kps = 1,8·10⁻¹¹ · pKb = 4,74.**

**Datos:** [Mg²⁺] = 0,010 M · [NH₃]₀ = 0,05 M · V = 1,000 L · HCl 12 M · Kps = 1,8·10⁻¹¹ · Kb = 1,82·10⁻⁵. **Me piden:** mL de HCl.

**¿Qué pasa? Momento a momento:**
- **Momento 1:** sin HCl, el NH₃ 0,05 M da [OH⁻] = √(1,82·10⁻⁵·0,05) = 9,5·10⁻⁴ M → Q = 0,010·(9,5·10⁻⁴)² = 9·10⁻⁹ > Kps: **precipitaría**.
- **Momento 2:** echo HCl: parte del NH₃ pasa a NH₄⁺. Tengo un tampón y el OH⁻ baja.
- **Momento 3:** cuando el OH⁻ llega al máximo permitido, ya no precipita. Esa es la cantidad mínima de HCl.

**Reacción** NH₃ + H₃O⁺ → NH₄⁺ + H₂O · NH₃ + H₂O ⇌ NH₄⁺ + OH⁻

| | NH₃ | H₃O⁺ (HCl) | NH₄⁺ |
|---|---|---|---|
| Antes (mol) | 0,050 | y | 0 |
| Reacciona | −y | −y | +y |
| **Después** | **0,050 − y** | **0** | **y** |

**Lo que vamos a hacer:** [OH⁻] máximo con la Kps (①). Tampón: Kb = [NH₄⁺][OH⁻]/[NH₃] con la tabla, despejo y (②). mL de HCl (③).

[[PLAN
[Mg²⁺] = 0,010 --[① √(Kps/[Mg²⁺])]--> [OH⁻] máx = 4,24·10⁻⁵ --[② Kb = y·[OH⁻]/(0,050 − y)]--> y = 0,0150 mol --[③ / 12 M]--> !mL de HCl
]]

**① El OH⁻ máximo**

$$[\text{OH}^-] = \sqrt{\dfrac{1{,}8\cdot 10^{-11}}{0{,}010}} = 4{,}24\cdot 10^{-5}\ \text{M}$$

**② El NH₄⁺ que hace falta** (tampón, Tema 10)

$$K_b = \dfrac{[\text{NH}_4^+][\text{OH}^-]}{[\text{NH}_3]} \quad\Rightarrow\quad 1{,}82\cdot 10^{-5} = \dfrac{y\cdot 4{,}24\cdot 10^{-5}}{0{,}050 - y} \quad\Rightarrow\quad y = 0{,}0150\ \text{M}$$

**③ HCl:** 0,0150 mol en 1 L → V = 0,0150 mol / 12 mol/L = 1,25·10⁻³ L = **1,25 mL**.

RESULTADO: **≈ 1,3 mL de HCl 12 M** (el profesor da «1 mL», redondeando)

**Lo que tienes que llevarte:**
- Para **evitar** que precipite un hidróxido en NH₃, echo **NH₄⁺** (o un ácido que lo fabrique): el tampón baja el OH⁻.
- El HCl reacciona **completo** con el NH₃ (tabla del tipo C del Tema 10).

##### P11-17 · 2ª convocatoria, 4 de septiembre de 2018 (ej. 5) · Mg(OH)₂ con (NH₄)₂SO₄

[[SOL 94:158-253]]

[[IMG img/t11_P11-17.svg 100%]]

### Los detalles del enunciado

- **«0,150 L de MgCl₂ 0,100 M a 0,350 L de NH₃ 0,150 M»**: volumen total **0,500 L** → [Mg²⁺] = 0,0150/0,500 = **0,030 M**; [NH₃] = 0,0525/0,500 = **0,105 M**.
- **«¿Cuántos gramos de (NH₄)₂SO₄ deben estar presentes para evitar la precipitación?»**: el NH₄⁺ forma tampón con el NH₃ y baja el OH⁻ (como en el P11-16, pero ahora echo directamente NH₄⁺).
- **(NH₄)₂SO₄ → 2 NH₄⁺ + SO₄²⁻**: ¡**dos** NH₄⁺ por fórmula!
- **Kps = 1,8·10⁻¹¹ · pKb = 4,74 · M = 132,14 g/mol.**

**Datos:** [Mg²⁺] = 0,030 M · [NH₃] = 0,105 M · V = 0,500 L · Kps = 1,8·10⁻¹¹ · Kb = 1,82·10⁻⁵. **Me piden:** g de (NH₄)₂SO₄.

**¿Qué pasa? Momento a momento:**
- **Momento 1:** al mezclar, el NH₃ daría bastante OH⁻: precipitaría Mg(OH)₂.
- **Momento 2:** con (NH₄)₂SO₄ en el vaso, el tampón NH₃/NH₄⁺ baja el OH⁻.
- **Momento 3:** el mínimo de sal es el que deja el OH⁻ justo en el máximo permitido.

**Reacción** NH₃ + H₂O ⇌ NH₄⁺ + OH⁻ · sulfato de amonio: (NH₄)₂SO₄ → 2 NH₄⁺ + SO₄²⁻

**Lo que vamos a hacer:** Concentraciones en la mezcla (①). [OH⁻] máximo (②). [NH₄⁺] con la Kb (③). Moles de sal = moles de NH₄⁺ / 2 (④) y gramos.

[[PLAN
mezcla 0,500 L --[① mol / V]--> Mg²⁺ 0,030 · NH₃ 0,105 --[② √(Kps/[Mg²⁺])]--> [OH⁻] = 2,45·10⁻⁵ --[③ Kb·[NH₃]/[OH⁻]]--> [NH₄⁺] = 0,078 M --[④ × 0,500 L / 2 × 132,14]--> !g
]]

**① Mezcla:** [Mg²⁺] = 0,030 M; [NH₃] = 0,105 M.

**② OH⁻ máximo**

$$[\text{OH}^-] = \sqrt{\dfrac{1{,}8\cdot 10^{-11}}{0{,}030}} = 2{,}45\cdot 10^{-5}\ \text{M}$$

**③ NH₄⁺ necesario**

$$[\text{NH}_4^+] = \dfrac{K_b\,[\text{NH}_3]}{[\text{OH}^-]} = \dfrac{1{,}82\cdot 10^{-5}\cdot 0{,}105}{2{,}45\cdot 10^{-5}} = 0{,}078\ \text{M}$$

**④ Gramos:** 0,078 M × 0,500 L = 0,039 mol de NH₄⁺ → **0,0195 mol** de (NH₄)₂SO₄ × 132,14 = **2,58 g**.

RESULTADO: **≈ 2,6 g de (NH₄)₂SO₄** (el profesor da 2,51 g ⚠️: con estos datos sale 2,58; el planteamiento es el mismo)

**Lo que tienes que llevarte:**
- **Cuidado con el 2** del (NH₄)₂SO₄: mol de sal = mol de NH₄⁺ / 2.
- Primero **mezcla** (volumen total), después Kps y tampón.

##### P11-18 · 2ª convocatoria, 14 de septiembre de 2017 (ej. 5) · Cd²⁺ y Mg²⁺ otra vez

[[SOL 82:563-662]]

[[IMG img/t11_P11-18.svg 100%]]

### Los detalles del enunciado

- **Es el P11-13 sin el apartado del tampón:** mismos iones (0,0100 M), mismas Kps.

**Datos:** [Cd²⁺] = [Mg²⁺] = 0,0100 M · Kps(Mg(OH)₂) = 7,1·10⁻¹² · Kps(Cd(OH)₂) = 4,5·10⁻¹⁵. **Me piden:** pH y % de Cd que queda.

**¿Qué pasa? Momento a momento:** igual que en el P11-13: subo el pH, a 7,83 empieza el Cd(OH)₂, a 9,43 empezaría el Mg(OH)₂: me paro ahí.

**Reacción** Cd(OH)₂ (s) ⇌ Cd²⁺ + 2 OH⁻ · Mg(OH)₂ (s) ⇌ Mg²⁺ + 2 OH⁻

**Lo que vamos a hacer:** pH al que empieza el Mg (①) y Cd que queda a ese pH (②).

[[PLAN
Mg²⁺ 0,0100 --[① √(Kps/c)]--> [OH⁻] = 2,66·10⁻⁵ → pH 9,4 --[② Kps(Cd)/[OH⁻]²]--> !0,06 % de Cd
]]

**①** [OH⁻] = √(7,1·10⁻¹²/0,0100) = 2,66·10⁻⁵ M → **pH 9,4**.

**②** [Cd²⁺] = 4,5·10⁻¹⁵/(2,66·10⁻⁵)² = 6,3·10⁻⁶ M → **0,063 %**.

RESULTADO: **pH 9,4 · queda el 0,06 % del Cd²⁺** (el profesor: 0,062 %)

**Lo que tienes que llevarte:** el mismo esquema que el P11-13; si te piden fijar el pH, sigue con el tampón.

##### P11-19 · 1ª convocatoria, 6 de febrero de 2015 (ej. 3) · El intervalo de pH para separar Fe³⁺ y Zn²⁺

[[SOL 56:715-760]]

[[SOL|Sigue el enunciado y la solución| 57:70-121]]

[[IMG img/t11_P11-19.svg 100%]]

### Los detalles del enunciado

- **«intervalo de pH que permitiría separar los iones Fe³⁺ y Zn²⁺»**: entre qué pH precipita uno y el otro sigue disuelto.
- **«cada uno con una concentración 0,010 M»**.
- **Kps(Fe(OH)₃) = 1,1·10⁻³⁶** (tres OH⁻: raíz cúbica) · **Kps(Zn(OH)₂) = 1,8·10⁻¹⁴**.

**Datos:** [Fe³⁺] = [Zn²⁺] = 0,010 M · las dos Kps. **Me piden:** el intervalo de pH.

**¿Qué pasa? Momento a momento:**
- **Momento 1:** subo el pH. A pH 2,68 empieza el Fe(OH)₃.
- **Momento 2:** a pH 3,68 ya ha precipitado el 99,9 % del Fe³⁺ (completo).
- **Momento 3:** a pH 8,13 empezaría el Zn(OH)₂. Entre medias, separo.

**Reacción** Fe(OH)₃ (s) ⇌ Fe³⁺ + 3 OH⁻ · Zn(OH)₂ (s) ⇌ Zn²⁺ + 2 OH⁻

**Lo que vamos a hacer:** pH al que empieza el Fe (①) y al que está completo (②). pH al que empieza el Zn (③).

[[PLAN
Fe³⁺ 0,010 --[① ∛(Kps/0,010)]--> pH 2,68 (empieza)
Fe³⁺ 1,0·10⁻⁵ (0,1 %) --[② ∛(Kps/10⁻⁵)]--> pH 3,68 (completo)
Zn²⁺ 0,010 --[③ √(Kps/0,010)]--> pH 8,13 --[intervalo]--> !de 3,68 a 8,13
]]

**① Empieza el Fe(OH)₃**

$$[\text{OH}^-] = \sqrt[3]{\dfrac{1{,}1\cdot 10^{-36}}{0{,}010}} = 4{,}8\cdot 10^{-12}\ \text{M} \to \text{pOH } 11{,}32 \to \text{pH } 2{,}68$$

**② Fe completo** (queda el 0,1 %: [Fe³⁺] = 1,0·10⁻⁵ M)

$$[\text{OH}^-] = \sqrt[3]{\dfrac{1{,}1\cdot 10^{-36}}{1{,}0\cdot 10^{-5}}} = 4{,}8\cdot 10^{-11}\ \text{M} \to \text{pH } 3{,}68$$

**③ Empieza el Zn(OH)₂**

$$[\text{OH}^-] = \sqrt{\dfrac{1{,}8\cdot 10^{-14}}{0{,}010}} = 1{,}34\cdot 10^{-6}\ \text{M} \to \text{pOH } 5{,}87 \to \text{pH } 8{,}13$$

RESULTADO: **el profesor da «entre 2,68 y 8,13»** (desde que empieza el Fe hasta que empieza el Zn). ⚠️ Para que el Fe³⁺ esté **completo** (99,9 %), el intervalo útil es **de 3,68 a 8,13**. Pon el del profesor, y si quieres, añade el matiz.

**Lo que tienes que llevarte:**
- **Intervalo de separación:** por abajo, el pH al que precipita (completo) el primero; por arriba, el pH al que empieza el segundo.
- Cada unidad de pH multiplica el OH⁻ por 10: en un M(OH)₃, el metal disuelto baja **1000 veces**.

<div class="preg-aviso">🎓 <b>Pregunta de teoría de examen</b> · sale de lo que acabas de hacer</div>

##### T11-4.1 · Convocatoria de febrero, 3 de febrero de 2011 (ej. 2b) · «La solubilidad del Fe(OH)₃ aumenta con el pH» (V/F)

[[SOL|Pregunta del examen| 9:662-676]]

[[IMG img/t11_Q_feoh3.svg 100%]]

**Lo que te preguntan:** si al **subir** el pH se disuelve **más** Fe(OH)₃. Acabas de verlo en el P11-19: al pasar de pH 2,68 a 3,68, el Fe³⁺ disuelto bajó de 0,010 a 0,00001 M.

**Respuesta: FALSO.** La solubilidad **disminuye** al subir el pH.
- **Por qué** (diap. 12 + ion común): Fe(OH)₃ ⇌ Fe³⁺ + 3 OH⁻. Subir el pH es **echar OH⁻**, un producto del equilibrio: se va a la izquierda y **precipita más**. Al revés, el ácido se come los OH⁻ y lo disuelve.
- **Con números:** s = [Fe³⁺] = Kps/[OH⁻]³.

| pH | [OH⁻] (M) | s (M) |
|---|---|---|
| 3 | 10⁻¹¹ | 1,1·10⁻³ |
| 5 | 10⁻⁹ | 1,1·10⁻⁹ |
| 7 | 10⁻⁷ | 1,1·10⁻¹⁵ |

  Cada unidad de pH, **s se divide por 1000** (porque el OH⁻ va al cubo).
