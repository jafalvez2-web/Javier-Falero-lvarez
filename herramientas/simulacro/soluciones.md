<div class="portada" markdown="1">

# Simulacro del 2.º parcial · Soluciones

**Química General · Temas 7 a 11**

Cada problema resuelto **entero**, paso a paso: de qué tipo es y cómo se reconoce, qué pasa en el vaso momento a momento, el plan en flechas, las cuentas y la trampa. El examen sigue la estructura de los segundos parciales de 2022 a 2025 (5 problemas, sin teoría).

</div>

<div class="newpage"></div>

## Resultados (para corregir rápido)

| Problema | Resultado | Tipo (dónde está en tus apuntes) |
|---|---|---|
| **1** (1,5) | 14,9 g de CaCl₂ | Tema 8 · descenso crioscópico |
| **2** (2,5) | pH inicial 11,48 · 64,5 mL de HCl 1,0 M | Tema 10 · tipo C, fabricar un tampón con un fuerte (como el R3 del repaso, P10-24) |
| **3** (2,5) | K_P = 0,141 · ΔH° ≈ +57 kJ/mol · α = 0,36 (36 %) | Tema 9 · K a partir de un % (como tu R2) + van't Hoff y α (como tu R5) |
| **4** (1) | pH 9,28 · no precipita (el tampón deja el pH en 8,96) | Tema 11 · tipo C, hidróxidos y pH |
| **5** (2,5) | a) 75,3 % CaCO₃ y 24,7 % MgCO₃ · b) 2 KMnO₄ + 5 H₂C₂O₄ + 3 H₂SO₄ → 2 MnSO₄ + K₂SO₄ + 10 CO₂ + 8 H₂O; 37,6 mL | Tema 7 · a) gravimetría con x (como tu R5) · b) redox, camino del elemento (como tu R8) |

**Cómo puntuarte:** si el planteamiento está bien y fallas una cuenta, el profesor suele quitar poco. Si te falta el planteamiento (la reacción, la tabla, el «por qué»), quita casi todo. Por eso en cada problema te marco **qué tiene que salir escrito sí o sí**.

<div class="newpage"></div>

## Problema 1 · Descenso crioscópico (1,5 puntos)

**¿Cuántos gramos de CaCl₂ hay que disolver en 500 g de agua para que la disolución congele a −1,50 °C? Supón que el CaCl₂ está totalmente disociado. M(CaCl₂) = 110,98 g/mol, K_f(H₂O) = 1,86 °C·kg/mol.**

<p class="tipo">Tipo: Tema 8 · propiedades coligativas, descenso crioscópico con un electrolito.</p>

**Qué pasa en el vaso:** el CaCl₂ es una sal (electrolito fuerte): al echarlo en agua **se rompe entero** en sus iones. Al agua le da igual qué partícula sea: lo que baja el punto de congelación es **cuántas partículas** hay disueltas por kg de agua.

**Reacción** CaCl₂ → Ca²⁺ + 2 Cl⁻

Por cada mol de CaCl₂ que echo hay **3 mol de partículas** nadando (1 Ca²⁺ + 2 Cl⁻).

**Lo que vamos a hacer:** con la fórmula del descenso saco la molalidad total de partículas (①). Con la reacción, la del CaCl₂ (②). Con los 0,500 kg de agua, los moles (③), y los paso a gramos (④).

[[PLAN
ΔT = 1,50 °C --[① ÷ K_f]--> m total de partículas --[② ÷ 3 (reacción)]--> m de CaCl₂ --[③ × 0,500 kg]--> mol de CaCl₂ --[④ × 110,98]--> !g de CaCl₂
]]

**① Molalidad total de partículas.** El agua pura congela a 0 °C y quiero −1,50 °C → ΔT = 1,50 °C:

$$\Delta T = K_f \cdot m_{\text{total}} \;\Rightarrow\; m_{\text{total}} = \dfrac{1{,}50\ \text{°C}}{1{,}86\ \text{°C}\cdot\text{kg/mol}} = 0{,}806\ \text{mol/kg}$$

**② Molalidad de CaCl₂.** Cada CaCl₂ da 3 partículas: m(CaCl₂) = 0,806 / 3 = **0,269 mol/kg** (con el factor *i* de las diapositivas del Tema 8 es lo mismo: *i* = 3).

**③ Moles en 500 g de agua:** n = 0,269 mol/kg × 0,500 kg = **0,1344 mol**.

**④ Gramos:** m = 0,1344 mol × 110,98 g/mol = **14,9 g**.

RESULTADO: **14,9 g de CaCl₂**

<div class="punto" markdown="1">

**La trampa:** olvidarte de que la sal se rompe y dividir solo entre 1 (saldrían 49,8 g, el triple). **Lo que tiene que salir escrito:** la reacción de disociación y que las partículas son 3 por cada CaCl₂.

</div>

<div class="newpage"></div>

## Problema 2 · Fabricar un tampón con HCl (2,5 puntos)

**Se tienen 200 mL de una disolución de NH₃ 0,500 M. Calcula el pH inicial y qué volumen de HCl 1,0 M hay que añadir para obtener una disolución reguladora de pH 9,00. (pK_b(NH₃) = 4,74).**

<p class="tipo">Tipo: Tema 10 · C, fabricar un tampón echando un fuerte a una débil (como el R3 del Repaso de ácido-base, P10-24, el del Tris). Este tipo cae en TODOS los segundos parciales recientes.</p>

**Cómo lo reconozco:** «qué volumen de HCl (o NaOH) hay que añadir para obtener una disolución reguladora de pH X». Tengo **una** especie débil (NH₃) y le echo un fuerte que **se come una parte** y fabrica su pareja (NH₄⁺). Lo que queda, NH₃ + NH₄⁺, es un tampón.

**Qué pasa en el vaso, momento a momento:**

- **Momento 1:** solo NH₃ en agua: base débil. Coge un poquito de H del agua → algo básico (pH inicial).
- **Momento 2:** echo HCl, ácido fuerte. Cada H₃O⁺ que entra **se lo come un NH₃** y lo convierte en NH₄⁺ (reacción completa, →).
- **Momento 3:** paro cuando NH₃ y NH₄⁺ están en la proporción que da pH 9,00 (Henderson-Hasselbalch).

### a) pH inicial: base débil sola

**Reacción** NH₃ + H₂O ⇌ NH₄⁺ + OH⁻

1. K_b = 10⁻⁴·⁷⁴ = **1,82·10⁻⁵**.
2. Tabla: inicio 0,500 / cambio −x, +x, +x / equilibrio 0,500 − x, x, x → K_b = x² / (0,500 − x).
3. ¿Quito la x? 100·K_b = 1,8·10⁻³, muchísimo menor que 0,500 → **sí**: x² = 1,82·10⁻⁵ × 0,500 = 9,10·10⁻⁶.
4. x = √(9,10·10⁻⁶) = **3,02·10⁻³ M**. **Ojo: es el [OH⁻]**, no el H₃O⁺.
5. pOH = −log(3,02·10⁻³) = **2,52** → pH = 14 − 2,52 = **11,48**.

### b) Volumen de HCl para pH 9,00

**Reacción** NH₃ + H₃O⁺ → NH₄⁺ + H₂O

**El pK_a que necesito:** el tampón es NH₄⁺/NH₃, y en Henderson-Hasselbalch va el pK_a **del ácido de la pareja (NH₄⁺)**: pK_a = 14 − 4,74 = **9,26**.

**Lo que vamos a hacer:** cuento los mmol de NH₃ (①). Llamo y a los mmol de HCl que echo y hago la tabla (②). Meto lo que queda en Henderson-Hasselbalch y despejo y (③). Lo paso a mL (④).

[[PLAN
200 mL de NH₃ 0,500 M --[① n = M·V]--> 100 mmol de NH₃ --[② y mmol de HCl: tabla]--> NH₃ = 100 − y · NH₄⁺ = y --[③ Henderson, pKa 9,26]--> y mmol --[④ ÷ 1,0 M]--> !mL de HCl
]]

**① mmol de NH₃:** 200 mL × 0,500 M = **100 mmol**.

**② Tabla en mmol** (y = mmol de HCl que echo):

| | NH₃ | H₃O⁺ | NH₄⁺ |
|---|---|---|---|
| Antes | 100 | y | 0 |
| Reacciona | −y | −y | +y |
| Después | 100 − y | 0 | y |

**③ Henderson-Hasselbalch.** Base y ácido están en el **mismo volumen**, así que puedo poner los mmol directamente (el volumen se tacha arriba y abajo):

$$9{,}00 = 9{,}26 + \log\dfrac{100 - y}{y} \;\Rightarrow\; \log\dfrac{100 - y}{y} = -0{,}26 \;\Rightarrow\; \dfrac{100 - y}{y} = 10^{-0{,}26} = 0{,}550$$

Despejo y (despacio):

1. Paso la y multiplicando: 100 − y = 0,550·y
2. Junto las y a un lado: 100 = 0,550·y + 1·y = 1,550·y
3. y = 100 / 1,550 = **64,5 mmol de HCl**

**④ Volumen:** V = 64,5 mmol / 1,0 M = **64,5 mL**.

RESULTADO: **pH inicial 11,48 · hay que añadir 64,5 mL de HCl 1,0 M**

**¿Tiene sentido?** pH 9,00 es un poco **menor** que el pK_a (9,26): tiene que haber **más ácido (NH₄⁺) que base (NH₃)**. Quedan 64,5 de NH₄⁺ y 35,5 de NH₃ ✓.

<div class="punto" markdown="1">

**Lo que tiene que salir escrito sí o sí:** la reacción NH₃ + H₃O⁺ → NH₄⁺, la tabla con y, el pK_a = 14 − pK_b y Henderson-Hasselbalch.

**Las trampas:** usar el pK_b (4,74) en Henderson-Hasselbalch, cuando va el pK_a del NH₄⁺ (9,26). Y en el pH inicial, olvidar que la x es el OH⁻ (pH = 14 − pOH).

</div>

<div class="newpage"></div>

## Problema 3 · K a partir de un %, van't Hoff y α (2,5 puntos)

**Para el equilibrio N₂O₄ (g) ⇌ 2 NO₂ (g), una mezcla en equilibrio a 25 °C y a una presión total de 1,00 atm contiene un 31,2 % en moles de NO₂. Calcula K_P a 25 °C. Sabiendo que a 45 °C K_P = 0,60, estima la entalpía de la reacción (ΔH°) y el grado de disociación del N₂O₄ a 45 °C cuando la presión total es de 1,00 atm.**

(Lo parto en tres trozos, a), b) y c), para ir por orden.)

<p class="tipo">Tipo: Tema 9 · a) como tu R2 (la K a partir de un %) · b) y c) como tu R5 (van't Hoff y grado de disociación).</p>

**Qué pasa en el recipiente:** el N₂O₄ (incoloro) se rompe en parte en 2 NO₂ (marrón). Al llegar al equilibrio hay de los dos. El dato «31,2 % en moles de NO₂» es una **foto del equilibrio**: de cada 100 moléculas de gas, 31,2 son de NO₂.

### a) K_P a 25 °C

**La idea (lo que no te salió en el R2):** un % en moles es una **fracción molar**: y(NO₂) = 0,312. Y en un gas, **la presión de cada uno = su fracción molar × la presión total** (Tema 8): P_A = y_A · P_T. Con eso **no necesito saber cuántos moles hay**.

1. Fracciones molares: y(NO₂) = 0,312 → y(N₂O₄) = 1 − 0,312 = **0,688** (solo hay dos gases y suman 1).
2. Presiones parciales (P_T = 1,00 atm): P(NO₂) = 0,312 × 1,00 = **0,312 atm** · P(N₂O₄) = 0,688 × 1,00 = **0,688 atm**.
3. La K_P (el NO₂ lleva un 2 delante → al cuadrado):

$$K_P = \dfrac{P_{\text{NO}_2}^2}{P_{\text{N}_2\text{O}_4}} = \dfrac{(0{,}312)^2}{0{,}688} = \dfrac{0{,}0973}{0{,}688} = 0{,}141$$

### b) ΔH° con la ecuación de van't Hoff (diapositiva 15)

Tengo dos K a dos temperaturas. **La K sube al calentar (0,141 → 0,60) → la reacción es endotérmica (ΔH° > 0).** Las temperaturas, en kelvin: T₁ = 298,15 K, T₂ = 318,15 K.

$$\ln\dfrac{K_2}{K_1} = -\dfrac{\Delta H^\circ}{R}\left(\dfrac{1}{T_2}-\dfrac{1}{T_1}\right)$$

1. Lado izquierdo: ln(0,60 / 0,141) = ln(4,24) = **1,445**.
2. El paréntesis: 1/318,15 − 1/298,15 = 0,0031432 − 0,0033540 = **−2,108·10⁻⁴ K⁻¹**.
3. Despejo: ΔH° = −R · 1,446 / (−2,108·10⁻⁴) = 8,3145 × 1,445 / 2,108·10⁻⁴ = **5,70·10⁴ J/mol ≈ +57 kJ/mol**.

### c) Grado de disociación a 45 °C y 1,00 atm

**La idea (lo que no te salió en el R5):** ahora no me dan moles ni %: tengo que escribir la K_P **en función de α**. Parto de 1 mol de N₂O₄ (me lo invento porque α no depende de cuánto ponga) y se disocia una fracción α:

| | N₂O₄ | NO₂ |
|---|---|---|
| Inicio (mol) | 1 | 0 |
| Cambio | −α | +2α |
| Equilibrio | 1 − α | 2α |

**Moles totales:** (1 − α) + 2α = **1 + α**. Las fracciones molares son cada uno entre el total, y la presión de cada uno es su fracción × P_T:

$$P_{\text{NO}_2} = \dfrac{2\alpha}{1+\alpha}\,P_T \qquad P_{\text{N}_2\text{O}_4} = \dfrac{1-\alpha}{1+\alpha}\,P_T$$

Lo meto en la K_P:

$$K_P = \dfrac{\left(\dfrac{2\alpha}{1+\alpha}\right)^2 P_T^2}{\dfrac{1-\alpha}{1+\alpha}\,P_T} = \dfrac{4\alpha^2}{(1+\alpha)(1-\alpha)}\,P_T = \dfrac{4\alpha^2\,P_T}{1-\alpha^2}$$

(Un (1 + α) de abajo se tacha con uno de arriba, y (1 + α)(1 − α) = 1 − α².)

Con K_P = 0,60 y P_T = 1,00 atm, despejo α:

1. 0,60 · (1 − α²) = 4α² → 0,60 − 0,60α² = 4α²
2. 0,60 = 4,60α² → α² = 0,60 / 4,60 = 0,1304
3. α = √0,1304 = **0,361**

RESULTADO: **a) K_P = 0,141 · b) ΔH° ≈ +57 kJ/mol (endotérmica) · c) α = 0,36 (se disocia el 36 %)**

**¿Tiene sentido?** A 25 °C el α era 0,312 / (2 − 0,312) = 0,18; a 45 °C es 0,36. Al calentar una endotérmica, se disocia **más** (Le Châtelier) ✓.

<div class="punto" markdown="1">

**Lo que tiene que salir escrito sí o sí:** a) P = y·P_T y la K_P con el cuadrado · b) van't Hoff con las T en kelvin · c) la tabla con α, los moles totales 1 + α y la K_P en función de α.

**Si te has liado:** el a) es tu R2 (allí el % es del NO del aire, aquí del NO₂). El c) es tu R5 (P9-8): allí es COCl₂ ⇌ CO + Cl₂ y sale K_P = α²P/(1 − α²). Aquí sale 4α² porque el NO₂ lleva un 2 delante.

</div>

<div class="newpage"></div>

## Problema 4 · Hidróxido y pH (1 punto)

**¿A partir de qué pH empieza a precipitar el Mg(OH)₂ en una disolución 0,050 M de MgCl₂? ¿Precipitará si la disolución es, además, 0,10 M en NH₃ y 0,20 M en NH₄Cl? (K_PS(Mg(OH)₂) = 1,8·10⁻¹¹; pK_b(NH₃) = 4,74).**

<p class="tipo">Tipo: Tema 11 · C, hidróxidos y pH (como el E4 de «Solubilidad en 5 ejercicios»).</p>

**Qué pasa en el vaso:** hay Mg²⁺ nadando. Si voy subiendo el pH (más OH⁻), llega un momento en que el Mg²⁺ y el OH⁻ «no caben» juntos y aparece el primer cristal de Mg(OH)₂.

**Reacción** Mg(OH)₂ (s) ⇌ Mg²⁺ + 2 OH⁻

$$K_{ps} = [\text{Mg}^{2+}]\,[\text{OH}^-]^2$$

**a) Empieza a precipitar = justo Q = K_ps** (el primer cristal). El Mg²⁺ es 0,050 M (el MgCl₂ se rompe entero):

$$[\text{OH}^-] = \sqrt{\dfrac{K_{ps}}{[\text{Mg}^{2+}]}} = \sqrt{\dfrac{1{,}8\cdot 10^{-11}}{0{,}050}} = 1{,}90\cdot 10^{-5}\ \text{M}$$

pOH = −log(1,90·10⁻⁵) = 4,72 → **pH = 14 − 4,72 = 9,28**. Por debajo de pH 9,28 no precipita; por encima, sí.

**b) ¿Qué pH pone el NH₃/NH₄Cl?** Es una pareja (el NH₄⁺ es el NH₃ con un H de más) → **tampón** → Henderson-Hasselbalch. pK_a(NH₄⁺) = 14 − 4,74 = 9,26:

$$\text{pH} = 9{,}26 + \log\dfrac{[\text{NH}_3]}{[\text{NH}_4^+]} = 9{,}26 + \log\dfrac{0{,}10}{0{,}20} = 9{,}26 - 0{,}30 = 8{,}96$$

8,96 es **menor** que 9,28 → **no precipita**. Comprobación con Q: [OH⁻] = 10⁻⁽¹⁴ ⁻ ⁸·⁹⁶⁾ = 9,1·10⁻⁶ M → Q = 0,050 × (9,1·10⁻⁶)² = 4,1·10⁻¹² < 1,8·10⁻¹¹ ✓.

RESULTADO: **a) pH 9,28 · b) no precipita (el tampón deja el pH en 8,96)**

<div class="punto" markdown="1">

**Las trampas:** de la K_ps sacas el **OH⁻**, no el pH: luego pOH y pH = 14 − pOH. Y el OH⁻ va **al cuadrado** (raíz cuadrada para despejarlo).

</div>

<div class="newpage"></div>

## Problema 5 · Gravimetría con x y redox, camino del elemento (2,5 puntos)

**Una muestra de 0,5000 g de una dolomita que contiene únicamente CaCO₃ y MgCO₃ se calcina hasta que se transforma por completo en CaO y MgO (se desprende CO₂). El residuo pesa 0,2700 g. a) Calcula el porcentaje de CaCO₃ y de MgCO₃ en la dolomita. b) En otra muestra de 0,2500 g de la misma dolomita, todo el calcio se precipita como oxalato de calcio (CaC₂O₄); el precipitado se filtra, se lava y se disuelve en H₂SO₄ diluido, y el ácido oxálico liberado se valora con KMnO₄ 0,0200 M (que se reduce a Mn²⁺, mientras que el ácido oxálico se oxida a CO₂). Ajusta la reacción de valoración utilizando las especies químicas en forma neutra y calcula el volumen de KMnO₄ que se gastará. M(CaCO₃) = 100,09; M(MgCO₃) = 84,31; M(CaO) = 56,08; M(MgO) = 40,30 g/mol.**

<p class="tipo">Tipo: Tema 7 · a) gravimetría de una mezcla con x (tu R5) · b) redox con camino del elemento (tu R8). El profesor junta dos cosas en el mismo problema, como en el último del parcial de 2025.</p>

### a) Gravimetría con x

**Cómo lo reconozco:** «contiene **únicamente** A y B» y **un solo** peso al final (el residuo). Dos incógnitas → **x para una, (total − x) para la otra**.

**Qué pasa en el crisol, momento a momento:**

- **Momento 1:** meto 0,5000 g de dolomita (CaCO₃ + MgCO₃, no sé cuánto de cada uno).
- **Momento 2:** calcino (calor fuerte): cada carbonato **pierde su CO₂**, que se va como gas.
- **Momento 3:** peso lo que queda: CaO + MgO = 0,2700 g. **Pesa menos porque se ha ido el CO₂.**

**Reacción** CaCO₃ → CaO + CO₂

**Reacción** MgCO₃ → MgO + CO₂

**La idea:** cada gramo de carbonato se convierte en una cantidad fija de óxido. Como 1 CaCO₃ da 1 CaO, **1 g de CaCO₃ deja 56,08 / 100,09 = 0,5603 g de CaO**. Y **1 g de MgCO₃ deja 40,30 / 84,31 = 0,4780 g de MgO**.

[[PLAN
x g de CaCO₃ --[① × 56,08/100,09]--> g de CaO --[② CaO + MgO = 0,2700]--> ecuación con x --[③ despejo]--> g de CaCO₃ --[④ ÷ 0,5000 · 100]--> !% de cada uno
(0,5000 − x) g de MgCO₃ --[① × 40,30/84,31]--> g de MgO --[② CaO + MgO = 0,2700]--> ecuación con x
]]

**① Lo que deja cada carbonato:** CaO = 0,5603·x · MgO = 0,4780·(0,5000 − x).

**② La ecuación** (lo que deja uno + lo que deja el otro = el residuo):

$$0{,}5603\,x + 0{,}4780\,(0{,}5000 - x) = 0{,}2700$$

**③ Despejo x (despacio)**

1. Quito el paréntesis: 0,4780 × 0,5000 = 0,2390 → 0,5603·x + 0,2390 − 0,4780·x = 0,2700
2. Junto las x: (0,5603 − 0,4780)·x = 0,2700 − 0,2390 → 0,0823·x = 0,0310
3. x = 0,0310 / 0,0823 = **0,3767 g de CaCO₃**
4. MgCO₃: 0,5000 − 0,3767 = **0,1233 g**

**④ Porcentajes:** CaCO₃ = 0,3767 / 0,5000 × 100 = **75,3 %** · MgCO₃ = 100 − 75,3 = **24,7 %**.

**¿Tiene sentido?** Si fuera todo CaCO₃ el residuo pesaría 0,5000 × 0,5603 = 0,2801 g; si fuera todo MgCO₃, 0,5000 × 0,4780 = 0,2390 g. Mis 0,2700 g están entre los dos, más cerca del CaCO₃ → hay más CaCO₃ ✓.

### b) La valoración del calcio con permanganato

**Qué pasa, momento a momento (el camino del Ca, como en tu R8):**

- **Momento 1:** disuelvo la dolomita y echo oxalato: **solo el Ca²⁺** precipita como CaC₂O₄. **1 CaCO₃ → 1 Ca²⁺ → 1 CaC₂O₄.**
- **Momento 2:** filtro (el Mg se queda en el líquido y se tira) y disuelvo el sólido en H₂SO₄: CaC₂O₄ + H₂SO₄ → CaSO₄ + H₂C₂O₄. **1 CaC₂O₄ → 1 H₂C₂O₄.**
- **Momento 3:** valoro el oxálico con KMnO₄. **Es la única proporción que no es 1 : 1**, y sale del ajuste redox.

**El camino:** 1 CaCO₃ → 1 Ca²⁺ → 1 CaC₂O₄ → 1 H₂C₂O₄. Las reacciones de en medio no hace falta ajustarlas; la de la valoración sí, y entera (es redox y piden especies neutras).

### b-1) Ajuste de la reacción por el ion-electrón

*Semirreacción de **reducción**: MnO₄⁻ → Mn²⁺*

- Estados de oxidación: en el MnO₄⁻ los 4 O valen −8 y la carga es −1, así que Mn − 8 = −1 → **Mn = +7**. En el Mn²⁺, **+2**. **Gana 5 e⁻, se reduce** (es el oxidante).
- Mn: 1 y 1 ✓. O con H₂O: 4 O a la izquierda → **4 H₂O a la derecha**: MnO₄⁻ → Mn²⁺ + 4 H₂O
- H con H⁺: 8 H a la derecha → **8 H⁺ a la izquierda**: MnO₄⁻ + 8 H⁺ → Mn²⁺ + 4 H₂O
- Carga: izquierda −1 + 8 = +7; derecha +2 → **5 e⁻ a la izquierda**.

**MnO₄⁻ + 8 H⁺ + 5 e⁻ → Mn²⁺ + 4 H₂O**

*Semirreacción de **oxidación**: H₂C₂O₄ → CO₂*

- Estados de oxidación: en el H₂C₂O₄ (neutro): 2 H = +2 y 4 O = −8, así que 2 C = +6 → **C = +3**. En el CO₂, **C = +4**. Cada C pierde 1 e⁻ y hay 2: **pierde 2 e⁻, se oxida**.
- C: 2 a la izquierda → **2 CO₂**: H₂C₂O₄ → 2 CO₂. O: 4 y 4 ✓.
- H con H⁺: 2 H a la izquierda → **2 H⁺ a la derecha**: H₂C₂O₄ → 2 CO₂ + 2 H⁺
- Carga: izquierda 0; derecha +2 → **2 e⁻ a la derecha**.

**H₂C₂O₄ → 2 CO₂ + 2 H⁺ + 2 e⁻**

*Igualo los electrones:* una gana 5 y la otra pierde 2 → el mínimo común es 10: la reducción × 2 y la oxidación × 5:

- 2 MnO₄⁻ + 16 H⁺ + 10 e⁻ → 2 Mn²⁺ + 8 H₂O
- 5 H₂C₂O₄ → 10 CO₂ + 10 H⁺ + 10 e⁻

*Sumo y tacho:* los 10 e⁻ se van. H⁺: 16 a la izquierda y 10 a la derecha → quedan **6 H⁺ a la izquierda**.

**2 MnO₄⁻ + 5 H₂C₂O₄ + 6 H⁺ → 2 Mn²⁺ + 10 CO₂ + 8 H₂O**

*Paso a especies neutras (lo piden):* el MnO₄⁻ viene del **KMnO₄** (añado 2 K⁺) y el ácido es el **H₂SO₄**: los 6 H⁺ son **3 H₂SO₄** (añado 3 SO₄²⁻). A la derecha, con 2 K⁺ y 3 SO₄²⁻ formo **2 MnSO₄ + K₂SO₄**:

**2 KMnO₄ + 5 H₂C₂O₄ + 3 H₂SO₄ → 2 MnSO₄ + K₂SO₄ + 10 CO₂ + 8 H₂O**

*Compruebo:* K 2 | 2 ✓ · Mn 2 | 2 ✓ · S 3 | 2 + 1 ✓ · C 10 | 10 ✓ · H 10 + 6 = 16 | 16 ✓ · O 8 + 20 + 12 = 40 | 8 + 4 + 20 + 8 = 40 ✓.

> **Relación que voy a usar:** 2 KMnO₄ por cada 5 H₂C₂O₄

### b-2) Volumen de KMnO₄

**Lo que vamos a hacer:** con el % del apartado a) saco los gramos de CaCO₃ que hay en 0,2500 g (①) y los paso a mmol (②). Por el camino, son los mismos mmol de oxálico (③). Con la reacción, los mmol de MnO₄⁻ (④) y el volumen (⑤).

[[PLAN
0,2500 g de dolomita --[① × 75,34 %]--> g de CaCO₃ --[② ÷ 100,09]--> mmol de CaCO₃ --[③ camino 1 : 1 : 1 : 1]--> mmol de H₂C₂O₄ --[④ × 2/5]--> mmol de MnO₄⁻ --[⑤ ÷ 0,0200 M]--> !mL de KMnO₄
]]

**① g de CaCO₃:** 0,2500 g × 0,7534 = **0,1884 g** (uso el % sin redondear: 75,34 %).

**② mmol de CaCO₃:** 188,4 mg / 100,09 mg/mmol = **1,882 mmol**.

**③ mmol de oxálico:** por el camino, los mismos: **1,882 mmol**.

**④ mmol de permanganato** (2 MnO₄⁻ por cada 5 H₂C₂O₄):

$$n = 1{,}882\ \text{mmol de H}_2\text{C}_2\text{O}_4 \cdot \dfrac{2\ \text{mmol de MnO}_4^-}{5\ \text{mmol de H}_2\text{C}_2\text{O}_4} = 0{,}7527\ \text{mmol}$$

**⑤ Volumen:**

$$V = \dfrac{0{,}7527\ \text{mmol}}{0{,}0200\ \text{mmol/mL}} = 37{,}6\ \text{mL}$$

RESULTADO: **a) 75,3 % de CaCO₃ y 24,7 % de MgCO₃ · b) 2 KMnO₄ + 5 H₂C₂O₄ + 3 H₂SO₄ → 2 MnSO₄ + K₂SO₄ + 10 CO₂ + 8 H₂O; se gastan 37,6 mL de KMnO₄**

<div class="punto" markdown="1">

**Lo que tiene que salir escrito sí o sí:** a) las dos reacciones de calcinación, «x g de CaCO₃ y (0,5000 − x) g de MgCO₃» y la ecuación «óxido de uno + óxido del otro = residuo» · b) el camino del Ca, las dos semirreacciones (×2 y ×5), la reacción en especies neutras y el factor **2/5**.

**Las trampas:** a) poner que el residuo es lo que pesaba la muestra (se va el CO₂) · b) pensar que el Mg también gasta permanganato (no: se ha quedado en el líquido al filtrar) y usar 1 : 1 entre permanganato y oxálico.

**Si te has liado:** el a) es tu R5 (P7-4.6) y el b) es tu R8 (P7-6.14).

</div>
