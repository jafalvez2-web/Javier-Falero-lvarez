## Tipo D · El factor de van't Hoff real (sales que no se separan del todo y ácidos débiles)

**Cómo reconocerlo:** te dan una **concentración** y un **dato coligativo medido** (Tf o Π) de un **electrolito** y te piden **i**, o el **grado de disociación α**, o la **Ka**, o usar ese i para otra coligativa.

**La idea:** la coligativa medida cuenta las partículas **de verdad**. Si las comparo con las que «deberían» salir, sé cuánto se ha disociado.
- **Sal concentrada:** i medido **menor** que el número de iones → **pares iónicos** (Na⁺ y Cl⁻ que van juntos y cuentan como una partícula).
- **Ácido débil HA:** solo se disocia una parte x → partículas = (c − x) + x + x = **c + x**.

> **¿Calculo la i o la pongo yo? La pregunta que lo decide todo: ¿me dan una propiedad coligativa MEDIDA de esa misma disolución (una Tf, una Te o una Π de verdad, del laboratorio)?**
> - **NO me dan nada medido** (me dan la sal y me piden Π, ΔTe, cuántos gramos…) → **pongo la i del papel**, contando iones: NaCl → 2, CaCl₂ → 3, glucosa → 1. Ejemplos: P8-1 (suero, i = 2), P8-3 y P8-4 (sal en el agua, i = 2).
> - **SÍ me dan una medida** (como en el P8-13: «congela a −0,225 °C») → la medida ya **cuenta las partículas de verdad**, con sus pares iónicos. **Calculo la i real** con esa medida y la uso para lo demás. Ejemplos: P8-12 (te piden la i), P8-13 (la i del hielo, para la Π).
> - **Es un ácido o una base débil** → la i no es un número entero ni me la dan medida: la saco **de la Ka** (partículas = c + x). Ejemplo: P8-15. Si en cambio me dan la Π medida, hago al revés: de la Π saco x y la Ka (P8-14).
>
> ⚠️ Esta regla resumida es mía, no del profesor; sale de cómo están resueltos todos los problemas de examen.

### La teoría que necesitas para este tipo (explicada desde cero)

Hasta ahora hemos dicho «NaCl → i = 2». Es **mentira a medias**: eso es **en el papel**. En la realidad i sale **menor**, y hay que entender por qué.

#### Idea 1 · En la realidad, algunos iones van de la mano

> **Si hay muchos iones, se atraen: algunos + y − se quedan juntos (par iónico) y cuentan como UNA partícula, no dos.**

[[IMG img/t8_TD_puerta.svg 100%]]

En el dibujo hay 10 NaCl. En el papel, cada uno da 2 iones sueltos: **20 partículas, i = 2**. En una disolución concentrada, 3 parejas van juntas: 3 + 14 = **17 partículas, i = 1,7**.

- **Par iónico** (diap. 27): un catión y un anión unidos por atracción eléctrica.
- **Atmósfera iónica** (diap. 28): aunque no vayan pegados, cada ion va rodeado de iones de carga contraria que lo «frenan».

**Imagínatelo:** cuentas cuánta gente cruza una puerta. Si algunos van de la mano, la puerta «ve» un grupo por pareja: cuentas menos.

#### Idea 2 · Cuándo pasa más

La tabla de la diapositiva 26 (i medido):

| Soluto | 1,0 m | 0,10 m | 0,010 m | 0,0010 m | dilución infinita |
|---|---|---|---|---|---|
| NaCl | 1,81 | 1,87 | 1,94 | 1,97 | 2 |
| MgSO₄ | 1,09 | 1,21 | 1,53 | 1,82 | 2 |
| Pb(NO₃)₂ | 1,31 | 2,13 | 2,63 | 2,89 | 3 |

Léela así:
- **De derecha a izquierda** (más concentrado): i baja. Iones más juntos → más parejas.
- **NaCl frente a MgSO₄** (los dos deberían dar 2): el MgSO₄ baja muchísimo más. Sus iones tienen **carga 2+ y 2−**, y se atraen unas **4 veces más** que Na⁺ y Cl⁻. Más carga → más parejas.
- Solo en disoluciones **muy diluidas** se llega al valor del papel.

**Ejemplo con números:** NaCl 0,10 m. Si i fuera 2, ΔTf = 2 · 1,86 · 0,10 = 0,372 °C. Se mide 0,348 °C. Entonces:

$$i = \dfrac{\Delta T_f}{K_f\cdot m} = \dfrac{0{,}348}{1{,}86\cdot 0{,}10} = 1{,}87$$

#### Idea 3 · Los ácidos débiles: solo se rompen algunos

⚠️ (Adelanto del Tema 10; la diapositiva 25 solo dice que con electrolitos débiles hay que sumar todas las partículas.)

[[IMG img/t8_TD_acido.svg 100%]]

Un **ácido débil** HA (como el ácido del vinagre) **no** se rompe del todo: solo una parte de sus moléculas suelta el H⁺. En el dibujo, de 10 HA se rompe 1: quedan 9 enteras + 1 H⁺ + 1 A⁻ = **11 partículas**.

- La fracción que se rompe se llama **α** (grado de disociación): aquí α = 1/10 = 0,10.
- **i = 1 + α** = 1,10 (entre 1, si no se rompe nada, y 2, si se rompe todo).
- Con concentraciones: c − x enteras + x H⁺ + x A⁻ = **c + x** partículas.
- Cuánto se rompe lo dice la **Ka** del ácido: cuanto mayor, más se rompe.

**Recuerda:** el i real se **mide** con la coligativa (i = ΔT/(K·m) o i = Π/(M·R·T)) y es **menor** que el del papel por las parejas de iones; en un ácido débil, i = 1 + α.

### Antes de los problemas: las herramientas de cálculo

No es química nueva: son las cuentas y los trucos que vas a necesitar para los problemas de este tipo.

**1. Esperado frente a medido:** la i «de libro» es el número de iones (i ideal). La i **medida** sale de la coligativa: i = ΔT/(K·m) o i = Π/(M·R·T). Si sale **menor**, hay pares iónicos (diap. 26).

**2. Ácido débil y su disociación** (adelanto del Tema 10 ⚠️): un ácido débil HA solo se rompe **en parte**:

**Reacción** HA → H⁺ + A⁻ (en equilibrio, ⇌)

| | HA | H⁺ | A⁻ | Partículas |
|---|---|---|---|---|
| Inicio | c | 0 | 0 | c |
| Equilibrio | c − x | x | x | **c + x** |

- **Grado de disociación:** α = x/c. Y **i = 1 + α** (para HA → 2 partículas).
- **Ka** = x·x/(c − x) (es la K del Tema 9 para un ácido).
- **pKa** = −log Ka → **Ka = 10 elevado a (−pKa)**.

**3. La ecuación de segundo grado** (si te dan la Ka y buscas x): x² + Ka·x − Ka·c = 0 →

$$x = \dfrac{-K_a + \sqrt{K_a^2 + 4K_a c}}{2}$$

**4. Usar la i de una propiedad en otra:** la i es la **misma** para todas las coligativas de **la misma disolución** (mismas partículas). Pero la Π va con **M** y la Tf con **m**: si son distintas, hay que pasar de una a otra (con la densidad).

### La historia, momento a momento

1. **Echo el electrolito:** una sal (o un ácido débil).
2. **Se rompe… pero no del todo.** La sal concentrada: algunos iones van **en parejas** (un Na⁺ pegado a un Cl⁻) y cuentan como uno. El ácido débil: solo una parte x de las moléculas suelta su H⁺.
3. **Mido** la coligativa: me dice **cuántas partículas hay de verdad**.
4. **Comparo** con las que habría si todo se rompiera: de ahí saco i real, α o Ka.

**Qué pienso en cada momento:**
- En **2**: ¿cuántas partículas saldrían si se rompiera todo? ¿Y si no se rompe nada? La verdad está entre las dos.
- En **3**: despejo **partículas totales** (o i) de la medida.
- En **4**: partículas = c + x (ácido) → x → α, Ka.

**El plan de siempre:**

[[PLAN
dato medido (ΔTf  ó  Π) --[① ÷ (K·m)  ó  ÷ (M·R·T)]--> i real  ó  partículas totales --[② comparo con lo esperado]--> !i, α, Ka…
]]

##### P8-12 · Segundo parcial, 27 de enero de 2021 (ej. 2) · i del Pb(NO₃)₂ 1,00 m

[[SOL 129:334-422]]

[[IMG img/t8_P8-12.svg 100%]]

### Los detalles del enunciado

- **«disolución acuosa 1,00 m»**: molalidad directa, no hay que calcularla.
- **«Pb(NO₃)₂»**: es una sal: Pb²⁺ + 2 NO₃⁻ → **3 iones**. Ese es el i **esperado**.
- **«−4,892 °C»**: ΔTf = 4,892 °C (el agua pura congela a 0 °C).
- **«Calcula el coeficiente de van't Hoff»**: el i **real**, el que sale del experimento.
- **«explica por qué no es el esperado»**: hay que dar la razón (pares iónicos).

**Datos:** m = 1,00 · ΔTf = 4,892 °C · Kf = 1,86. **Me piden:** i real y por qué no es 3.

**¿Qué pasa?** De ΔTf = i·Kf·m despejo i. Sale menos de 3 porque, con una disolución tan concentrada (1 m) y un ion con carga **2+**, muchos Pb²⁺ y NO₃⁻ se quedan pegados (pares iónicos) y cuentan como una sola partícula.

**Reacción** Pb(NO₃)₂ → Pb²⁺ + 2 NO₃⁻

**Lo que vamos a hacer:** Despejo i de la fórmula del descenso crioscópico (①) y lo comparo con 3 (②).

[[PLAN
ΔTf = 4,892 °C --[① ÷ (Kf · m)]--> i = 2,63 --[② comparo con 3 iones]--> !pares iónicos
]]

**① Factor de van't Hoff real**

$$i = \dfrac{\Delta T_f}{K_f \cdot m} = \dfrac{4{,}892}{1{,}86 \cdot 1{,}00} = 2{,}63$$

**② ¿Por qué no es 3?** Si todos los iones fueran sueltos, i = 3. Sale **2,63**: hay **menos partículas** de las esperadas. A esta concentración los iones están muy cerca y, al tener carga 2+, el Pb²⁺ atrae con fuerza a los NO₃⁻: se forman **pares iónicos** (Pb²⁺·NO₃⁻) que se mueven juntos y **cuentan como una partícula** (diap. 23–24).

RESULTADO: **i = 2,63** (esperado 3; es menor por los pares iónicos)

**Lo que tienes que llevarte:**
- **i medido < número de iones** → pares iónicos. Más acusado cuanto **más concentrada** y **más carga** tienen los iones.

##### P8-13 · Segundo parcial, 13 de enero de 2022 (ej. 3) · Π del MgSO₄ usando el i medido en la congelación

[[SOL 143:437-524]]

[[IMG img/t8_P8-13.svg 100%]]

### Los detalles del enunciado

- **«MgSO₄ 0,1161 M»**: **molaridad** (mol por litro de disolución). Me sirve para Π, **pero no para ΔTf**, que va con **molalidad**.
- **«densidad de 1,176 g/mL»**: es la que me permite pasar de M a m (saco los kg de agua de un litro).
- **«temperatura de congelación de −0,225 °C»**: ΔTf = 0,225 °C → de aquí saco el **i real**.
- **«Calcula la presión osmótica … a 25 °C»**: T = 298,15 K. Uso el **mismo i** (es la misma disolución).
- **MgSO₄ → Mg²⁺ + SO₄²⁻**: esperaría i = 2, pero con iones 2+ y 2− habrá muchos pares iónicos. No puedo suponer i = 2: **lo calculo**.

**Datos:** M = 0,1161 · ρ = 1,176 g/mL · ΔTf = 0,225 °C · M(MgSO₄) = 120,368 · Kf = 1,86. **Me piden:** Π.

**¿Qué pasa?** Necesito i, y me lo da la congelación. Pero para la congelación necesito la **molalidad**, y me dan **molaridad**: cojo **1 L** de disolución, lo peso con la densidad, le quito lo que pesa la sal y lo que queda es agua.

**Reacción** MgSO₄ → Mg²⁺ + SO₄²⁻

**Lo que vamos a hacer:** Cojo 1 L de disolución y saco su masa (①), la masa de sal (②) y la de agua (③). Con eso la molalidad (④), y con ΔTf el i real (⑤). Con ese i y la molaridad, Π (⑥).

[[PLAN
1 L de disolución --[① × 1176 g/L]--> 1176 g --[② − 0,1161 mol × 120,368]--> 1162,0 g de agua
0,1161 mol / 1,1620 kg --[④ molalidad]--> 0,09991 m --[⑤ i = ΔTf / (Kf·m)]--> i = 1,21
i · M · R · T --[⑥ Π]--> !Π
]]

**① Masa de 1 L de disolución**

$$1000\ \text{mL} \cdot 1{,}176\ \text{g/mL} = 1176\ \text{g}$$

**② Masa de MgSO₄ en ese litro**

$$0{,}1161\ \text{mol} \cdot 120{,}368\ \text{g/mol} = 13{,}97\ \text{g}$$

**③ Masa de agua** (lo que queda)

$$1176 - 13{,}97 = 1162{,}0\ \text{g} = 1{,}1620\ \text{kg}$$

**④ Molalidad**

$$m = \dfrac{0{,}1161\ \text{mol}}{1{,}1620\ \text{kg}} = 0{,}09991\ \text{mol/kg}$$

**⑤ i real**

$$i = \dfrac{0{,}225}{1{,}86 \cdot 0{,}09991} = 1{,}21$$

(Muy lejos de 2: el MgSO₄, con cargas 2+ y 2−, forma muchísimos pares iónicos.)

**⑥ Presión osmótica** (R = 0,08206 atm·L/(mol·K), la constante de los gases)

$$\Pi = i\cdot M\cdot R\cdot T = 1{,}21 \cdot 0{,}1161 \cdot 0{,}08206 \cdot 298{,}15 = 3{,}44\ \text{atm}$$

RESULTADO: **Π = 3,44 atm** (con i = 2 habrían salido 5,68 atm)

**Lo que tienes que llevarte:**
- **El i medido en una coligativa vale para todas** (misma disolución).
- **M → m:** cojo 1 L, masa con la densidad, le resto el soluto → kg de agua.

##### P8-14 · Segundo parcial, 17 de enero de 2019 (ej. 2) · α y Ka de un ácido débil por presión osmótica

[[SOL 100:246-323]]

[[IMG img/t8_P8-14.svg 100%]]

### Los detalles del enunciado

- **«ácido monoprótico HA»**: suelta **un** H⁺: HA ⇌ H⁺ + A⁻.
- **«0,100 M»**: lo que se echa (concentración inicial de HA).
- **«presión osmótica de 3,22 atm a 25 °C»**: me da las partículas **totales** de verdad (HA sin romper + H⁺ + A⁻).
- **«porcentaje de ionización»**: α = parte disociada / inicial · 100.
- **«y su Ka»**: con las concentraciones en el equilibrio (Tema 10).

**Datos:** c = 0,100 M · Π = 3,22 atm · T = 298,15 K. **Me piden:** α (%) y Ka.

**¿Qué pasa?** Si no se disociara nada, habría 0,100 M de partículas. Si se disociara todo, 0,200 M. Π me dice que hay algo en medio: el exceso sobre 0,100 es justo lo disociado.

**Reacción** HA ⇌ H⁺ + A⁻

| | HA | H⁺ | A⁻ | Total |
|---|---|---|---|---|
| Inicio | 0,100 | 0 | 0 | 0,100 |
| Equilibrio | 0,100 − x | x | x | **0,100 + x** |

**Lo que vamos a hacer:** Con Π saco la concentración total de partículas (①). La igualo a 0,100 + x y saco x (②). Con x, el porcentaje (③) y la Ka (④).

[[PLAN
Π = 3,22 atm --[① c = Π/(R·T)]--> 0,1316 M de partículas --[② 0,100 + x = 0,1316]--> x = 0,0316
x / 0,100 --[③ × 100]--> !α %
x² / (0,100 − x) --[④ Ka]--> !Ka
]]

**① Partículas totales**

$$c_{tot} = \dfrac{\Pi}{R\,T} = \dfrac{3{,}22}{0{,}08206 \cdot 298{,}15} = 0{,}1316\ \text{M}$$

**② Lo disociado**

$$0{,}100 + x = 0{,}1316 \quad\Rightarrow\quad x = 0{,}0316\ \text{M}$$

**③ Porcentaje de ionización**

$$\alpha = \dfrac{0{,}0316}{0{,}100}\cdot 100 = 31{,}6\ \%$$

**④ Ka**

$$K_a = \dfrac{[\text{H}^+][\text{A}^-]}{[\text{HA}]} = \dfrac{0{,}0316^2}{0{,}100 - 0{,}0316} = \dfrac{9{,}99\cdot 10^{-4}}{0{,}0684} = 1{,}46\cdot 10^{-2}$$

RESULTADO: **α ≈ 32 % · Ka ≈ 1,5·10⁻²**

**Lo que tienes que llevarte:**
- **Ácido débil: partículas = c + x.** El exceso de partículas sobre lo que echaste es lo disociado.
- Aquí la coligativa va de **dato** a **Ka**. En P8-15 es al revés.

##### P8-15 · 2ª convocatoria, 11 de septiembre de 2020 (ej. 6) · Tf y Π del ácido bromoacético a partir de su pKa

[[SOL 123:553-651]]

[[IMG img/t8_P8-15.svg 100%]]

### Los detalles del enunciado

- **«pKa = 2,902»**: Ka = 10⁻²·⁹⁰² = **1,253·10⁻³**. Es un ácido débil, pero **no tan débil**: no puedo despreciar x frente a 0,0500 (lo compruebo).
- **«BrCH₂COOH … 0,0500 M»**: c inicial.
- **«valor esperado del punto de congelación»**: Tf = 0 − ΔTf.
- **«Considera que la densidad de la disolución es la del agua pura»**: me permite tomar **m ≈ M** para el ΔTf.
- **T = 298,15 K** para Π.

**Datos:** c = 0,0500 M · Ka = 1,253·10⁻³ · Kf = 1,86. **Me piden:** Tf y Π.

**¿Qué pasa?** Es P8-14 al revés: ahora sé Ka y calculo cuánto se disocia (x) con la tabla. Las partículas totales son 0,0500 + x, y con eso Tf y Π.

**Reacción** BrCH₂COOH ⇌ H⁺ + BrCH₂COO⁻

**Lo que vamos a hacer:** Paso pKa a Ka (①). Planteo el equilibrio y resuelvo la ecuación de segundo grado (②). Sumo las partículas (③). Con m ≈ M, el ΔTf y la Tf (④). Y Π (⑤).

[[PLAN
pKa = 2,902 --[① 10^−pKa]--> Ka = 1,253·10⁻³ --[② x²/(0,0500 − x) = Ka]--> x = 7,31·10⁻³
0,0500 + x --[③ partículas]--> 0,0573 M --[④ × Kf]--> !Tf
0,0573 M --[⑤ × R·T]--> !Π
]]

**① Ka**

$$K_a = 10^{-2{,}902} = 1{,}253\cdot 10^{-3}$$

**② Cuánto se disocia.** En el equilibrio: [H⁺] = [A⁻] = x; [HA] = 0,0500 − x.

$$\dfrac{x^2}{0{,}0500 - x} = 1{,}253\cdot 10^{-3}$$

Paso todo a un lado: x² + 1,253·10⁻³ x − 6,265·10⁻⁵ = 0

$$x = \dfrac{-1{,}253\cdot 10^{-3} + \sqrt{(1{,}253\cdot 10^{-3})^2 + 4\cdot 6{,}265\cdot 10^{-5}}}{2} = 7{,}31\cdot 10^{-3}\ \text{M}$$

(Es un 15 % de 0,0500: **no** se podía despreciar.)

**③ Partículas totales**

$$c_{tot} = 0{,}0500 + 0{,}00731 = 0{,}0573\ \text{M} \ \ (\approx 0{,}0573\ \text{m})$$

**④ Punto de congelación**

$$\Delta T_f = 1{,}86 \cdot 0{,}0573 = 0{,}107\ ^\circ\text{C} \quad\Rightarrow\quad T_f = -0{,}107\ ^\circ\text{C}$$

**⑤ Presión osmótica** (R = 0,08206 atm·L/(mol·K), la constante de los gases)

$$\Pi = M\cdot R\cdot T = 0{,}0573 \cdot 0{,}08206 \cdot 298{,}15 = 1{,}40\ \text{atm}$$

RESULTADO: **Tf = −0,107 °C · Π = 1,40 atm**

**Lo que tienes que llevarte:**
- **Ka ⟶ x (tabla) ⟶ partículas c + x ⟶ coligativa.** El i efectivo aquí es 0,0573/0,0500 = 1,15.
- Comprueba siempre si x es despreciable: si es más del 5 %, ecuación de segundo grado.

## Tipo E · Raoult con dos líquidos volátiles (disolución ideal)

**Cómo reconocerlo:** **dos líquidos** que se evaporan los dos (A y B), «disolución ideal», presiones de vapor de los puros (P⁰), y te piden la **presión total**, la **composición del vapor**, o al revés: las **P⁰** a partir de presiones totales medidas.

**Las tres fórmulas** (diap. 13–15):

$$P_A = x_A\,P_A^0 \qquad P = P_A + P_B \qquad y_A = \dfrac{P_A}{P}$$

(x = fracción molar en el **líquido**; y = fracción molar en el **vapor**.) El vapor siempre es **más rico en el más volátil** (el de P⁰ mayor).

### La teoría que necesitas para este tipo (explicada desde cero)

Ahora **los dos** líquidos se evaporan (por ejemplo, benceno y tolueno). Ya no hay un soluto que «estorba»: los dos aportan vapor.

#### Paso 1 · Qué es la presión de vapor de un líquido

En un frasco cerrado, algunas moléculas del líquido se escapan al aire de arriba y otras vuelven. Cuando **se escapan tantas como vuelven**, la cantidad de vapor ya no cambia: la presión que hace es la **presión de vapor P⁰** (diap. 13).
- Solo depende del **líquido** y de la **temperatura**.
- Un líquido **volátil** (acetona, alcohol) tiene P⁰ **alta**: sus moléculas se atraen poco y escapan fácil.

#### Paso 2 · Mezcla de dos: cada uno aporta según lo que hay de él

> **Cada líquido aporta su presión de vapor multiplicada por la fracción que hay de él en el líquido (Raoult). La total es la suma (Dalton).**

[[IMG img/t8_TE_patio.svg 100%]]

Mira el ejemplo del dibujo: mitad de moléculas de A y mitad de B, con P⁰ de A = 100 mmHg y P⁰ de B = 40 mmHg.

$$P_A = x_A\,P_A^0 = 0{,}5\cdot 100 = 50 \qquad P_B = x_B\,P_B^0 = 0{,}5\cdot 40 = 20 \qquad P = 50 + 20 = 70\ \text{mmHg}$$

#### Paso 3 · El vapor NO tiene la misma composición que el líquido

Cada gas en el vapor está en la proporción de su presión:

$$y_A = \dfrac{P_A}{P} = \dfrac{50}{70} = 0{,}71$$

En el **líquido** hay un 50 % de A; en el **vapor**, un **71 %**. ¿Por qué? Porque A es más volátil: se escapa con más facilidad. Es como un patio con mitad de niños inquietos y mitad tranquilos: por la puerta salen muchos más inquietos.

> **El vapor siempre es más rico en el más volátil (el de P⁰ mayor).**

**Cuidado con las letras:** **x** es la fracción en el **líquido**; **y**, en el **vapor**. La misma P_A los une: x_A·P_A⁰ = P_A = y_A·P.

#### Paso 4 · Para qué sirve: destilar

Si cojo ese vapor (71 % de A) y lo enfrío, vuelve a ser líquido con 71 % de A. Si lo vuelvo a evaporar, el nuevo vapor tendrá todavía más A… Repitiéndolo muchas veces separo los dos líquidos: es la **destilación fraccionada** (diap. 16). El P8-19 pide justo un paso de estos.

**Recuerda:** P_A = x_A·P_A⁰ (líquido) → P = P_A + P_B → y_A = P_A/P (vapor).

### Antes de los problemas: las herramientas de cálculo

No es química nueva: son las cuentas y los trucos que vas a necesitar para los problemas de este tipo.

**1. Fracción molar** (diap. 5): mol de uno ÷ mol totales. Si te dan gramos, primero a moles con cada masa molar. x_A + x_B = 1.

**2. Presiones parciales en el vapor** (Tema 5, gases; igual que en el Tema 9): en el vapor cada gas empuja según su fracción: P_A = y_A·P. Por eso y_A = P_A/P.

**3. Dos sitios, dos fracciones:** **x** es en el **líquido** (de ahí sale Raoult); **y** es en el **vapor** (de ahí salen las presiones parciales). La misma P_A une los dos:

$$x_A\,P_A^0 = P_A = y_A\,P$$

**4. Dos medidas, dos incógnitas** (P8-17, P8-18): si me dan dos presiones totales con dos composiciones, escribo Raoult para las dos y tengo **un sistema de dos ecuaciones** con P_A⁰ y P_B⁰. Lo resuelvo restando o sustituyendo.

**5. Condensar el vapor** (P8-19): si cojo el vapor y lo enfrío hasta que sea líquido, ese líquido nuevo tiene **x = y del vapor anterior**. Es un paso de destilación.

### La historia, momento a momento

1. **Mezclo** los dos líquidos (los dos se evaporan).
2. **En el recipiente cerrado** se escapan moléculas de A y de B hasta el equilibrio. Cada uno escapa según **cuánto hay en la superficie** (x) y **lo volátil que es** (P⁰): P_A = x_A·P_A⁰.
3. **El vapor** tiene las dos presiones sumadas (P total) y es **más rico en el más volátil** que el líquido.

**Qué pienso en cada momento:**
- En **1**: x de cada uno en el **líquido**.
- En **2**: Raoult para cada uno.
- En **3**: suma y y = P_A/P.

**El plan de siempre:**

[[PLAN
g  ó  mol --[① fracciones molares x]--> x_A, x_B --[② Raoult × P⁰]--> P_A, P_B --[③ suma]--> P --[④ y = P_A / P]--> !composición del vapor
]]

##### P8-16 · 1ª convocatoria, 6 de febrero de 2015 (ej. 4) · Presión y composición del vapor de A + B (25 g de cada)

[[SOL 57:128-254]]

[[IMG img/t8_P8-16.svg 100%]]

### Los detalles del enunciado

- **«disolución ideal»**: vale Raoult tal cual.
- **«A (100 g/mol) y B (110 g/mol)»**: para pasar gramos a moles. Aunque pongo **la misma masa** (25 g), **no** hay los mismos moles.
- **«A 55 °C, A … 95 mmHg y B 42 mmHg»**: las P⁰. **A es el más volátil.**
- **a) «la presión parcial de la disolución»**: quiere decir la **presión total** de vapor (la suma).
- **b) «fracción molar de cada componente en el vapor y su porcentaje en masa»**: y_A, y_B, y luego pasar el vapor a % en masa (con las masas molares).

**Datos:** 25 g A (M 100) · 25 g B (M 110) · P_A⁰ = 95 · P_B⁰ = 42 mmHg. **Me piden:** P; y_A, y_B y % en masa del vapor.

**¿Qué pasa?** El líquido tiene casi mitad y mitad, pero A, que se evapora más, «manda» en el vapor.

**Lo que vamos a hacer:** Moles (①) y fracciones molares del líquido (②). Presiones parciales y total (③). Fracciones del vapor (④). Y el vapor en % en masa (⑤).

[[PLAN
25 g ÷ 100  ·  25 g ÷ 110 --[① moles]--> 0,250  ·  0,2273 mol --[② fracción molar]--> x_A = 0,524
x · P⁰ --[③ Raoult y suma]--> !P = 69,8 mmHg --[④ P_A / P]--> !y_A = 0,713 --[⑤ × M, a %]--> !69 % de A
]]

**① Moles**

$$n_A = \dfrac{25}{100} = 0{,}250\ \text{mol} \qquad n_B = \dfrac{25}{110} = 0{,}2273\ \text{mol}$$

**② Fracciones molares en el líquido**

$$x_A = \dfrac{0{,}250}{0{,}4773} = 0{,}524 \qquad x_B = 1 - 0{,}524 = 0{,}476$$

**③ Presiones parciales y total**

$$P_A = 0{,}524 \cdot 95 = 49{,}8\ \text{mmHg} \qquad P_B = 0{,}476 \cdot 42 = 20{,}0\ \text{mmHg}$$

$$P = 49{,}8 + 20{,}0 = 69{,}8 \approx 70\ \text{mmHg}$$

**④ Composición del vapor**

$$y_A = \dfrac{49{,}8}{69{,}8} = 0{,}713 \qquad y_B = 1 - 0{,}713 = 0{,}287$$

**⑤ Vapor en % en masa.** Cojo 1 mol de vapor: 0,713 mol de A y 0,287 mol de B.

$$0{,}713 \cdot 100 = 71{,}3\ \text{g de A} \qquad 0{,}287 \cdot 110 = 31{,}6\ \text{g de B}$$

$$\%A = \dfrac{71{,}3}{71{,}3 + 31{,}6}\cdot 100 = 69{,}3\ \% \qquad \%B = 30{,}7\ \%$$

RESULTADO: **P ≈ 70 mmHg · vapor: y_A = 0,71, y_B = 0,29 · 69 % de A y 31 % de B en masa**

**Lo que tienes que llevarte:**
- **Misma masa ≠ mismos moles.** Raoult va con **fracción molar**.
- El vapor (71 % de A) es más rico en el volátil que el líquido (52 %): **eso es lo que aprovecha la destilación.**

##### P8-17 · 1ª convocatoria, 23 de enero de 2020 (ej. 3) · Las presiones de vapor de los puros con dos medidas

[[SOL 119:651-764]]

[[IMG img/t8_P8-17.svg 100%]]

### Los detalles del enunciado

- **«comportamiento ideal»**: Raoult.
- **«1,2 moles de A y 2,3 moles de B … 331 mmHg»**: primera medida. Total 3,5 mol.
- **«adición de otro mol de B … 347 mmHg»**: segunda medida: ahora 1,2 mol de A y **3,3** de B (total 4,5).
- **Dos incógnitas (P_A⁰ y P_B⁰) y dos medidas → sistema de dos ecuaciones.**
- **«qué compuesto es más volátil»**: el de mayor P⁰. (También se ve sin cuentas: al añadir B **sube** la presión, así que B es más volátil que la mezcla.)

**Datos:** (1,2 A; 2,3 B) → 331 mmHg · (1,2 A; 3,3 B) → 347 mmHg. **Me piden:** P_A⁰, P_B⁰ y el más volátil.

**¿Qué pasa?** Cada medida es una ecuación P = x_A P_A⁰ + x_B P_B⁰. Dos ecuaciones, dos incógnitas.

**Lo que vamos a hacer:** Escribo la ecuación de la primera medida (①) y la de la segunda (②). Las multiplico por los moles totales para quitar denominadores y las resto (③). Saco P_B⁰ y luego P_A⁰ (④).

[[PLAN
(1,2·P_A⁰ + 2,3·P_B⁰)/3,5 = 331 --[① medida 1]--> 1,2 P_A⁰ + 2,3 P_B⁰ = 1158,5
(1,2·P_A⁰ + 3,3·P_B⁰)/4,5 = 347 --[② medida 2]--> 1,2 P_A⁰ + 3,3 P_B⁰ = 1561,5 --[③ resto]--> !P_B⁰ = 403 --[④ sustituyo]--> !P_A⁰ = 193
]]

**① Primera medida** (x_A = 1,2/3,5, x_B = 2,3/3,5)

$$\dfrac{1{,}2}{3{,}5}P_A^0 + \dfrac{2{,}3}{3{,}5}P_B^0 = 331 \quad\Rightarrow\quad 1{,}2\,P_A^0 + 2{,}3\,P_B^0 = 1158{,}5$$

**② Segunda medida** (x_A = 1,2/4,5, x_B = 3,3/4,5)

$$\dfrac{1{,}2}{4{,}5}P_A^0 + \dfrac{3{,}3}{4{,}5}P_B^0 = 347 \quad\Rightarrow\quad 1{,}2\,P_A^0 + 3{,}3\,P_B^0 = 1561{,}5$$

**③ Resto (②) − (①)**: el término de A se va

$$1{,}0\,P_B^0 = 1561{,}5 - 1158{,}5 = 403\ \text{mmHg}$$

**④ Sustituyo en (①)**

$$1{,}2\,P_A^0 = 1158{,}5 - 2{,}3\cdot 403 = 231{,}6 \quad\Rightarrow\quad P_A^0 = 193\ \text{mmHg}$$

RESULTADO: **P_A⁰ ≈ 193 mmHg · P_B⁰ ≈ 403 mmHg · B es el más volátil**

⚠️ El profesor da 1,8·10² y 4,1·10² mmHg. Con los datos del enunciado salen 193 y 403 (puedes comprobarlo: (1,2·193 + 2,3·403)/3,5 = 331 ✓). La conclusión (B más volátil) es la misma.

**Lo que tienes que llevarte:**
- **Dos P⁰ desconocidas = dos medidas = sistema.** Multiplica por los moles totales para quitar fracciones.

##### P8-18 · Segundo parcial, 18 de diciembre de 2025 (ej. 3) · Las presiones de vapor de los puros (otra versión)

[[SOL 186:369-446]]

[[IMG img/t8_P8-18.svg 100%]]

### Los detalles del enunciado

- **«en la misma proporción molar»**: x_A = x_B = **0,5**.
- **«125 mmHg» y «131 mmHg cuando la fracción molar de A es 0,30»**: dos medidas → dos ecuaciones.
- Al **bajar** A (de 0,5 a 0,3) la presión **sube** → B es el más volátil (ya lo sé antes de calcular).
- La solución no viene en el PDF (es del examen de 2025).

**Datos:** x_A = 0,5 → 125 mmHg · x_A = 0,30 → 131 mmHg. **Me piden:** P_A⁰ y P_B⁰.

**¿Qué pasa?** Igual que P8-17, con las fracciones dadas directamente.

**Lo que vamos a hacer:** Ecuación de la primera medida (①), de la segunda (②), y resuelvo por sustitución (③).

[[PLAN
0,5 P_A⁰ + 0,5 P_B⁰ = 125 --[① ×2]--> P_A⁰ + P_B⁰ = 250
0,3 P_A⁰ + 0,7 P_B⁰ = 131 --[② y ③ sustituyo P_A⁰ = 250 − P_B⁰]--> !P_B⁰ = 140 · P_A⁰ = 110
]]

**① Primera medida**

$$0{,}5\,P_A^0 + 0{,}5\,P_B^0 = 125 \quad\Rightarrow\quad P_A^0 + P_B^0 = 250 \quad\Rightarrow\quad P_A^0 = 250 - P_B^0$$

**② Segunda medida**

$$0{,}3\,P_A^0 + 0{,}7\,P_B^0 = 131$$

**③ Sustituyo**

$$0{,}3\,(250 - P_B^0) + 0{,}7\,P_B^0 = 131 \ \Rightarrow\ 75 + 0{,}4\,P_B^0 = 131 \ \Rightarrow\ P_B^0 = 140\ \text{mmHg}$$

$$P_A^0 = 250 - 140 = 110\ \text{mmHg}$$

RESULTADO: **P_A⁰ = 110 mmHg · P_B⁰ = 140 mmHg** (comprobación: 0,3·110 + 0,7·140 = 131 ✓)

**Lo que tienes que llevarte:**
- «Misma proporción molar» = **x = 0,5** para los dos.

##### P8-19 · Segundo parcial, 22 de diciembre de 2022 (ej. 4) · Benceno-tolueno: del vapor al líquido

[[SOL 158:468-558]]

[[IMG img/t8_P8-19.svg 100%]]

### Los detalles del enunciado

- **«en equilibrio con su fase de vapor a 25 °C … 50,4 mmHg»**: P total.
- **«el vapor contiene un 62,0 % (en moles) de C₆H₆»**: dato del **vapor**: y_benceno = 0,620. **No** es la composición del líquido.
- **«porcentaje de tolueno en el líquido»**: x_tolueno · 100.
- **«y su presión de vapor»**: P⁰ del tolueno puro (la incógnita).
- **P⁰ benceno = 95,1 mmHg.** Benceno y tolueno son muy parecidos: disolución **ideal**.

**Datos:** P = 50,4 mmHg · y_benceno = 0,620 · P⁰_benceno = 95,1 mmHg. **Me piden:** x_tolueno (%) y P⁰_tolueno.

**¿Qué pasa?** Ahora voy **al revés**: del vapor al líquido. Con y y P saco cada presión parcial (Dalton: P_i = y_i · P). Con Raoult paso de la presión parcial del benceno a su fracción en el líquido.

**Lo que vamos a hacer:** Presión parcial del benceno con Dalton (①); su fracción en el líquido con Raoult (②); la del tolueno es lo que falta (③). Presión parcial del tolueno (④) y su P⁰ con Raoult (⑤).

[[PLAN
y_benc · P --[① Dalton]--> P_benc = 31,25 --[② ÷ P⁰_benc]--> x_benc = 0,329 --[③ 1 − x]--> !x_tol = 0,671
0,380 · 50,4 --[④ Dalton]--> P_tol = 19,15 --[⑤ ÷ x_tol]--> !P⁰_tol = 28,5 mmHg
]]

**① Presión parcial del benceno** (Dalton)

$$P_{benc} = 0{,}620 \cdot 50{,}4 = 31{,}25\ \text{mmHg}$$

**② Su fracción en el líquido** (Raoult)

$$x_{benc} = \dfrac{31{,}25}{95{,}1} = 0{,}329$$

**③ Tolueno en el líquido**

$$x_{tol} = 1 - 0{,}329 = 0{,}671 \quad (67{,}1\ \%)$$

**④ Presión parcial del tolueno**

$$P_{tol} = 0{,}380 \cdot 50{,}4 = 19{,}15\ \text{mmHg}$$

**⑤ P⁰ del tolueno**

$$P^0_{tol} = \dfrac{19{,}15}{0{,}671} = 28{,}5\ \text{mmHg}$$

RESULTADO: **67,1 % de tolueno en el líquido · P⁰_tolueno = 28,5 mmHg**

**Lo que tienes que llevarte:**
- **Dalton (y·P) en el vapor, Raoult (x·P⁰) en el líquido.** La presión parcial es el puente entre los dos.
- El líquido tiene solo 33 % de benceno, pero el vapor 62 %: el benceno es el más volátil.

## Tipo F · ¿Ideal o no? Desviaciones de Raoult, fuerzas y ΔHsol

**Cómo reconocerlo:** te dan la composición de una mezcla de dos líquidos, sus P⁰ y la **presión de vapor medida**, y te preguntan por **las fuerzas intermoleculares** (adhesión/cohesión), el **signo de ΔHsol** o si es ideal.

**La receta:** calculo **lo que daría si fuera ideal** (Raoult) y lo comparo con lo **medido** (diap. 8 y 16):

| Comparación | Desviación | Fuerzas | ΔHsol |
|---|---|---|---|
| P real **<** P ideal | **negativa** | adhesión (A–B) **>** cohesión (A–A, B–B): las moléculas «se quedan» en el líquido | **< 0** (exotérmica) |
| P real **=** P ideal | ideal | iguales: A y B parecidos | **≈ 0** |
| P real **>** P ideal | **positiva** | adhesión **<** cohesión: se escapan más | **> 0** (endotérmica) |

### La teoría que necesitas para este tipo (explicada desde cero)

En el tipo E suponíamos que la mezcla era **ideal**: que cumple Raoult. Aquí aprendes **cuándo no la cumple** y qué te dice eso de las moléculas.

#### Paso 1 · Las moléculas también tienen «amigos»

- **Cohesión:** lo que se atraen las moléculas **iguales** (A con A, B con B).
- **Adhesión:** lo que se atraen las moléculas **distintas** (A con B).

Para mezclar A y B tengo que **separar** a cada uno de los suyos (cuesta energía) y luego **juntarlos** con los otros (se libera energía) (diap. 6). El balance es ΔHsol:

$$\Delta H_{sol} = \underbrace{\Delta H_a + \Delta H_b}_{\text{separar: cuesta}} + \underbrace{\Delta H_c}_{\text{juntar A con B: se libera}}$$

#### Paso 2 · Tres posibilidades, y cómo se ven en el vapor

> **Si en la mezcla las moléculas están más a gusto, se escapan menos (menos vapor). Si están más incómodas, se escapan más.**

[[IMG img/t8_TF_fiesta.svg 100%]]

Es como una fiesta: si los invitados mezclados se caen muy bien, se va menos gente a casa; si se caen mal, se va más.

| Lo que mido | Qué pasa en la mezcla | Fuerzas | ΔHsol |
|---|---|---|---|
| P **igual** que Raoult | igual de a gusto | adhesión ≈ cohesión | ≈ 0 (ideal) |
| P **menor** que Raoult | más a gusto: se escapan menos | adhesión > cohesión | < 0: se calienta |
| P **mayor** que Raoult | más incómodas: se escapan más | cohesión > adhesión | > 0: se enfría |

#### Paso 3 · Ejemplos reales (diap. 7-8)

- **Benceno + tolueno:** casi iguales → **ideal**.
- **Acetona + cloroformo:** el H del cloroformo se engancha al O de la acetona (un enlace de hidrógeno que no tenían por separado) → adhesión fuerte → **P menor** y ΔHsol < 0.
- **Algo apolar + algo polar** (CBr₄ + acetona, CS₂ + acetona): se atraen poco entre ellos → **P mayor** y ΔHsol > 0.

#### Paso 4 · Cómo se hace en un problema

1. Calculo **lo que daría Raoult** (como en el tipo E).
2. Lo **comparo** con lo que se mide.
3. Menor → adhesión > cohesión → ΔHsol < 0. Mayor → al revés.

**Ejemplo:** Raoult da 70 mmHg y se miden 60 → las moléculas «no quieren» irse → adhesión > cohesión → ΔHsol < 0.

### Antes de los problemas: las herramientas de cálculo

No es química nueva: son las cuentas y los trucos que vas a necesitar para los problemas de este tipo.

**1. Lo mismo que el tipo E** para calcular la P ideal (fracciones molares y Raoult).

**2. Cohesión y adhesión** (diap. 6-8 y apartado 3 de la teoría): **cohesión** = A con A o B con B; **adhesión** = A con B. Si al mezclarlos se atraen **más** que antes (adhesión fuerte), las moléculas se escapan **menos** y además se **desprende calor** (ΔHsol < 0).

**3. Puentes de hidrógeno y polaridad** (Tema 6): para justificar **por qué** la adhesión es fuerte o débil, mira si se pueden formar puentes de hidrógeno **entre A y B** (acetona + cloroformo, sí: el H del CHCl₃ con el O de la acetona) o si uno es polar y el otro no (más débil).

### La historia, momento a momento

1. **Mezclo** A y B.
2. **Las moléculas cambian de vecinas:** antes cada una estaba rodeada de las suyas; ahora, de las otras. Si se llevan **mejor** con las nuevas, se quedan más «agarradas».
3. **Mido** la presión de vapor y la comparo con la de Raoult (la que daría si se llevaran igual).

**Qué pienso en cada momento:**
- En **2**: ¿pueden formar puentes de H o interacciones nuevas entre ellas?
- En **3**: P medida menor → agarradas → adhesión > cohesión → ΔHsol < 0.

**El plan de siempre:**

[[PLAN
composición --[① fracciones molares]--> x_A, x_B --[② Raoult: x_A·P_A⁰ + x_B·P_B⁰]--> P ideal --[③ comparo con P medida]--> !fuerzas y signo de ΔHsol
]]

##### P8-20 · Segundo parcial, 15 de enero de 2020 (ej. 4) · Acetona + cloroformo

[[SOL 115:495-625]]

[[IMG img/t8_P8-20.svg 100%]]

### Los detalles del enunciado

- **«50 mL de acetona con 50 mL de cloroformo»**: me dan **volúmenes**. Para Raoult necesito **moles**: volumen × densidad = gramos; ÷ masa molar = moles.
- **«180 mmHg (acetona) y 160 mmHg (CHCl₃)»**: las P⁰.
- **«la presión de vapor de la disolución resultante de 147 mmHg»**: la P **medida**. Ojo: es **menor que las dos P⁰**. Eso ya huele a desviación negativa fuerte.
- **«signo de la entalpía de disolución» y «relación entre fuerzas»**: lo de la tabla.
- Densidades y masas molares: para pasar mL → mol.

**Datos:** 50 mL acetona (0,784 g/mL; 58,08) · 50 mL CHCl₃ (1,49 g/mL; 76,14) · P⁰: 180 y 160 mmHg · P real = 147 mmHg. **Me piden:** signo de ΔHsol y fuerzas.

**¿Qué pasa?** El H del cloroformo (muy ácido por los tres Cl) forma un **puente de hidrógeno** con el O de la acetona. Esa atracción A–B es más fuerte que las de cada líquido solo: las moléculas «no quieren» irse al vapor → la P baja.

**Reacción** Cl₃C–H + O=C(CH₃)₂ → Cl₃C–H···O=C(CH₃)₂ (puente de hidrógeno entre las dos)

**Lo que vamos a hacer:** Paso los volúmenes a moles (①), saco las fracciones molares (②), la P ideal con Raoult (③) y la comparo con 147 mmHg (④).

[[PLAN
50 mL × 0,784 ÷ 58,08  ·  50 mL × 1,49 ÷ 76,14 --[① moles]--> 0,675  ·  0,979 mol --[② fracción molar]--> x_acetona = 0,408
x·P⁰ + x·P⁰ --[③ Raoult]--> P ideal = 168 mmHg --[④ 147 < 168]--> !adhesión > cohesión, ΔHsol < 0
]]

**① Moles de cada uno**

$$n_{acet} = \dfrac{50 \cdot 0{,}784}{58{,}08} = \dfrac{39{,}2}{58{,}08} = 0{,}675\ \text{mol} \qquad n_{CHCl_3} = \dfrac{50 \cdot 1{,}49}{76{,}14} = \dfrac{74{,}5}{76{,}14} = 0{,}979\ \text{mol}$$

**② Fracciones molares**

$$x_{acet} = \dfrac{0{,}675}{1{,}654} = 0{,}408 \qquad x_{CHCl_3} = 0{,}592$$

**③ P si fuera ideal**

$$P_{ideal} = 0{,}408 \cdot 180 + 0{,}592 \cdot 160 = 73{,}5 + 94{,}7 = 168\ \text{mmHg}$$

**④ Comparo.** Real **147 < 168** ideal → **desviación negativa** → las fuerzas de **adhesión** (acetona–cloroformo) son **mayores** que las de **cohesión** → al mezclar se desprende calor: **ΔHsol < 0**.

RESULTADO: **adhesión > cohesión · ΔHsol < 0** (desviación negativa: 147 < 168 mmHg)

**Lo que tienes que llevarte:**
- **Volúmenes → (× densidad) → gramos → (÷ M) → moles → x.**
- **Acetona-cloroformo** es **el ejemplo** de desviación negativa (por el puente de hidrógeno). Sale también en teoría (T8-3.4).

##### P8-21 · Segundo parcial, 21 de diciembre de 2023 (ej. 5) · Líquido y vapor, y el signo de ΔHsol

[[SOL 168:608-710]]

[[IMG img/t8_P8-21.svg 100%]]

### Los detalles del enunciado

- **«0,302 atm»**: P total. Aquí en **atm** (da igual, todo en las mismas unidades).
- **«Calcula la fracción molar de A y B en el líquido y en el vapor … suponiendo un comportamiento ideal»**: primero **suponer ideal** y despejar x_A de P = x_A P_A⁰ + (1 − x_A) P_B⁰.
- **«Si la composición real … es x_A = 0,6»**: segunda parte: con la composición **de verdad**, calculo qué P daría si fuera ideal y la comparo con 0,302.
- **P_A⁰ = 0,102 atm, P_B⁰ = 0,485 atm**: B mucho más volátil.

**Datos:** P = 0,302 atm · P_A⁰ = 0,102 · P_B⁰ = 0,485 atm · x_A real = 0,6. **Me piden:** x y y suponiendo ideal; signo de ΔHsol.

**¿Qué pasa?** Dos partes:
1. Si fuera ideal, ¿qué composición daría 0,302 atm? → x_A = 0,478.
2. Pero la composición real es x_A = 0,6, que si fuera ideal daría **menos** presión (más del poco volátil A). Como mide **más**, se escapan más moléculas de lo que tocaría → desviación positiva.

**Lo que vamos a hacer:** Despejo x_A suponiendo ideal (①), saco y_A (②). Calculo la P ideal para x_A = 0,6 (③) y comparo (④).

[[PLAN
0,302 = x_A·0,102 + (1 − x_A)·0,485 --[① despejo]--> !x_A = 0,478 --[② y_A = x_A·P_A⁰ / P]--> !y_A = 0,161
x_A = 0,6 --[③ Raoult]--> P ideal = 0,255 atm --[④ 0,302 > 0,255]--> !ΔHsol > 0
]]

**① Fracción molar en el líquido (suponiendo ideal)**

$$0{,}302 = 0{,}102\,x_A + 0{,}485\,(1 - x_A) = 0{,}485 - 0{,}383\,x_A$$

$$x_A = \dfrac{0{,}485 - 0{,}302}{0{,}383} = 0{,}478 \qquad x_B = 0{,}522$$

**② En el vapor**

$$y_A = \dfrac{0{,}478 \cdot 0{,}102}{0{,}302} = 0{,}161 \qquad y_B = 0{,}839$$

**③ P ideal con la composición real**

$$P_{ideal} = 0{,}6 \cdot 0{,}102 + 0{,}4 \cdot 0{,}485 = 0{,}0612 + 0{,}194 = 0{,}255\ \text{atm}$$

**④ Comparo.** Real **0,302 > 0,255** ideal → **desviación positiva** → cohesión > adhesión → **ΔHsol > 0** (endotérmica).

RESULTADO: **ideal: x_A = 0,478, x_B = 0,522; y_A = 0,161, y_B = 0,839 · real: P > P ideal → ΔHsol > 0**

**Lo que tienes que llevarte:**
- **P ideal siempre con la composición real**, y luego comparar.
- **Más presión de la que toca → se escapan → les cuesta estar juntas → ΔHsol > 0.**

##### P8-22 · Segundo parcial, 16 de enero de 2012 (ej. 1d) · A + B con x_B = 0,40 y 38 mmHg

[[SOL 20:271-336]]

[[IMG img/t8_P8-22.svg 100%]]

### Los detalles del enunciado

- **«la fracción molar de B es x_B = 0,40»**: x_A = 0,60.
- **«38 mmHg»**: la P medida.
- **«17 y 95 mmHg respectivamente»**: P_A⁰ = 17 y P_B⁰ = 95 (el orden es A, B).
- **«¿Qué puedes decir de las fuerzas … y de ΔHsol?»**: comparar con Raoult.
- No hay solución del profesor en el PDF para este apartado.

**Datos:** x_A = 0,60, x_B = 0,40 · P_A⁰ = 17 · P_B⁰ = 95 · P real = 38 mmHg.

**Lo que vamos a hacer:** P ideal con Raoult (①) y comparo (②).

[[PLAN
0,60·17 + 0,40·95 --[① Raoult]--> P ideal = 48,2 mmHg --[② 38 < 48,2]--> !adhesión > cohesión, ΔHsol < 0
]]

**① P ideal**

$$P_{ideal} = 0{,}60\cdot 17 + 0{,}40\cdot 95 = 10{,}2 + 38{,}0 = 48{,}2\ \text{mmHg}$$

**② Comparo.** Real **38 < 48,2** → desviación **negativa** → **adhesión > cohesión** → **ΔHsol < 0**.

RESULTADO: **desviación negativa: fuerzas A–B más fuertes que A–A y B–B · ΔHsol < 0**

##### P8-23 · Segundo parcial, 19 de enero de 2012 (ej. 1b) · A + B con x_B = 0,60 y 64 mmHg

[[SOL 21:195-266]]

[[IMG img/t8_P8-23.svg 100%]]

### Los detalles del enunciado

- Los mismos líquidos que P8-22 (P⁰ 17 y 95), ahora **x_B = 0,60** (x_A = 0,40) y **64 mmHg**.
- **«y de la naturaleza de A y B»**: si la mezcla es ideal, es que A y B **se parecen** (fuerzas parecidas).

**Lo que vamos a hacer:** P ideal (①) y comparo (②).

[[PLAN
0,40·17 + 0,60·95 --[① Raoult]--> P ideal = 63,8 mmHg --[② 64 ≈ 63,8]--> !ideal, ΔHsol ≈ 0
]]

**① P ideal**

$$P_{ideal} = 0{,}40\cdot 17 + 0{,}60\cdot 95 = 6{,}8 + 57{,}0 = 63{,}8\ \text{mmHg}$$

**② Comparo.** Real **64 ≈ 63,8** → se cumple Raoult → disolución **ideal**: adhesión ≈ cohesión, **ΔHsol ≈ 0**, y A y B son de **naturaleza parecida** (tipo de molécula y fuerzas similares, como benceno y tolueno).

RESULTADO: **ideal · ΔHsol ≈ 0 · A y B químicamente parecidos**

**Lo que tienes que llevarte (P8-22 y P8-23):**
- **Mismos líquidos, distinta medida → distinta conclusión.** Lo que manda es **comparar con Raoult**.

##### P8-24 · 1ª convocatoria, 12 de febrero de 2021 (ej. 1d) · Acetona en etanol

[[SOL 160:268-318]]

[[IMG img/t8_P8-24.svg 100%]]

### Los detalles del enunciado

- **«x_acetona = 0,40»**: x_etanol = 0,60.
- **«90,6 mmHg a 20 °C»**: P medida.
- **P⁰(etanol) = 43,6 mmHg; P⁰(acetona) = 184,8 mmHg** (en el PDF salen sin coma: «43 6» y «184 8»).
- **«¿Qué relación hay entre las fuerzas de adhesión y cohesión?»**: comparar con Raoult.

**Lo que vamos a hacer:** P ideal (①) y comparo (②).

[[PLAN
0,40·184,8 + 0,60·43,6 --[① Raoult]--> P ideal = 100,1 mmHg --[② 90,6 < 100,1]--> !adhesión > cohesión
]]

**① P ideal**

$$P_{ideal} = 0{,}40\cdot 184{,}8 + 0{,}60\cdot 43{,}6 = 73{,}9 + 26{,}2 = 100{,}1\ \text{mmHg}$$

**② Comparo.** Real **90,6 < 100,1** → desviación **negativa** → **adhesión** (acetona–etanol) **> cohesión** → ΔHsol < 0.

RESULTADO: **adhesión > cohesión** (desviación negativa; ΔHsol < 0)

**Lo que tienes que llevarte:**
- El O de la acetona acepta el puente de hidrógeno del O–H del etanol: atracción A–B extra.

## Tipo G · Dos vasos en un recipiente cerrado

**Cómo reconocerlo:** **dos disoluciones** (o una disolución y agua pura) en **el mismo recipiente cerrado**, sin tocarse. Te preguntan qué pasa, o las concentraciones cuando se llega al equilibrio.

**La idea** (diap. 17, y T8-6.x): el vaso **más diluido** tiene **más presión de vapor** → se evapora más agua de él → esa agua se **condensa en el más concentrado**. El agua pasa **del diluido al concentrado** hasta que las dos tengan **la misma presión de vapor**, es decir, **la misma fracción molar** (igual que la ósmosis, pero a través del aire).

### La teoría que necesitas para este tipo (explicada desde cero)

#### La idea en una frase

> **El agua viaja por el aire desde el vaso más diluido hasta el más concentrado, hasta que los dos tienen la misma concentración** (diap. 21).

#### Por qué pasa

1. Cada vaso tiene su presión de vapor (Raoult). El **más diluido** tiene más agua en la superficie → **más presión de vapor** → se evapora más.
2. En la campana cerrada, el vapor que sobra del diluido **se condensa** en el concentrado (que tiene menos presión de vapor y «acepta» más agua).
3. El diluido **pierde** agua (se concentra) y el concentrado la **gana** (se diluye).
4. Para cuando los dos tienen **la misma presión de vapor**, es decir, **la misma concentración**.

Es lo mismo que la **ósmosis** (el agua va hacia donde hay más soluto), pero sin membrana: a través del aire.

#### La película, con números

[[IMG img/t8_TG_pelicula.svg 100%]]

Vaso 1: 0,1 mol de azúcar en 100 g de agua (1 m, concentrado). Vaso 2: 0,1 mol en 200 g (0,5 m, diluido). Sale agua del 2 y entra en el 1. Si pasan w gramos:

$$\dfrac{0{,}1}{(100 + w)/1000} = \dfrac{0{,}1}{(200 - w)/1000} \ \Rightarrow\ 100 + w = 200 - w \ \Rightarrow\ w = 50\ \text{g}$$

Al final, los dos con 150 g de agua y 0,667 m.

**Tres reglas:**
- **Solo se mueve el agua.** Los moles de soluto de cada vaso no cambian.
- **Lo que sale de uno entra en el otro** (w).
- **Con sales,** compara **partículas** (i·m): NaCl 0,1 m equivale a 0,2 m de azúcar.

### Antes de los problemas: las herramientas de cálculo

No es química nueva: son las cuentas y los trucos que vas a necesitar para los problemas de este tipo.

**1. El agua es la única que se mueve:** los solutos (sacarosa, urea, sal) **no se evaporan**. Solo pasa agua de un vaso al otro, a través del aire.

**2. Conservación:** si del vaso 1 salen w gramos de agua, al vaso 2 llegan **los mismos w**. Los moles de soluto de cada vaso **no cambian**.

**3. Cuándo se para:** cuando los dos vasos tienen **la misma presión de vapor**, es decir, **la misma fracción molar de agua** (o, en diluido, la misma molalidad de partículas). Esa igualdad es la ecuación.

$$\dfrac{n_1}{\text{kg agua}_1 - w} = \dfrac{n_2}{\text{kg agua}_2 + w}$$

**4. Comparar concentraciones con molalidad:** para saber cuál es el más diluido, calcula la **molalidad de partículas** de cada vaso (con su i).

### La historia, momento a momento

1. **Pongo los dos vasos** en una campana cerrada, sin tocarse. El aire de dentro se llena de vapor de agua.
2. **El más diluido evapora más** (tiene más agua en la superficie). Ese vapor sobra para el más concentrado y se **condensa** en él.
3. **El agua viaja** por el aire: el diluido pierde agua (se concentra), el concentrado la gana (se diluye).
4. **Se para** cuando los dos tienen la misma concentración.

**Qué pienso en cada momento:**
- En **1**: moles de soluto y kg de agua de cada vaso.
- En **2**: ¿cuál tiene menos molalidad? De ese sale el agua.
- En **4**: igualo molalidades con w y despejo.

**El plan de siempre:**

[[PLAN
cada vaso --[① mol de soluto y molalidad]--> ¿cuál está más diluido? --[② w = g de agua que pasan]--> igualo concentraciones --[③ despejo w]--> !concentraciones finales
]]

##### P8-25 · 1ª convocatoria, 11 de enero de 2024 (ej. 4) · Sacarosa y urea en el mismo recipiente

[[SOL 170:662-750 171:70-155]]

[[IMG img/t8_P8-25.svg 100%]]

### Los detalles del enunciado

- **«Se ponen en un mismo recipiente cerrado dos vasos»**: el agua puede viajar de un vaso a otro **como vapor**.
- **«2,50 g de sacarosa (M 342,30) en 85,0 g de agua»** y **«0,515 g de urea (M 60,055) en 92,5 g de H₂O»**: los dos solutos son **no volátiles** y **no electrolitos** (i = 1). **Los solutos no se mueven: solo se mueve el agua.**
- **«concentraciones … cuando se alcanza el equilibrio»**: cuando las dos presiones de vapor sean iguales → **misma fracción molar de soluto** (y, por tanto, misma molalidad).
- **«La cantidad de agua que permanece como vapor se considera despreciable»**: toda el agua que sale de un vaso acaba en el otro.

**Datos:** sacarosa 2,50 g / 85,0 g de agua · urea 0,515 g / 92,5 g de agua. **Me piden:** concentraciones finales (y cuánta agua pasa).

**¿Qué pasa?** Calculo la molalidad de cada uno para ver cuál está más diluido: la sacarosa (0,0859 m) está **más diluida** que la urea (0,0927 m). Así que el agua pasa **de la sacarosa a la urea**. Si llamo **w** a los gramos que pasan, la sacarosa se queda con 85,0 − w y la urea con 92,5 + w, y al final las dos molalidades son iguales.

**Lo que vamos a hacer:** Moles y molalidad de cada vaso (①) para ver hacia dónde va el agua (②). Llamo w a los gramos que pasan y escribo el agua final de cada vaso (③). Igualo las concentraciones (④), despejo w (⑤) y calculo la concentración final (⑥).

[[PLAN
2,50 ÷ 342,30  ·  0,515 ÷ 60,055 --[① moles y molalidad]--> 0,0859 m  ·  0,0927 m --[② el diluido cede agua]--> sacarosa → urea
w = g de agua que pasan --[③ agua final]--> 85,0 − w  ·  92,5 + w --[④ mol sac/(85,0 − w) = mol urea/(92,5 + w)]--> ecuación --[⑤ despejo]--> w = 3,36 g --[⑥ m y x finales]--> !0,0895 m
]]

**① Moles y molalidad de cada vaso**

$$n_{sac} = \dfrac{2{,}50}{342{,}30} = 7{,}304\cdot 10^{-3}\ \text{mol} \qquad m_{sac} = \dfrac{7{,}304\cdot 10^{-3}}{0{,}0850} = 0{,}0859\ \text{m}$$

$$n_{urea} = \dfrac{0{,}515}{60{,}055} = 8{,}576\cdot 10^{-3}\ \text{mol} \qquad m_{urea} = \dfrac{8{,}576\cdot 10^{-3}}{0{,}0925} = 0{,}0927\ \text{m}$$

**② ¿Hacia dónde va el agua?** La sacarosa está **más diluida** → su agua tiene **más presión de vapor** → **el agua pasa del vaso de sacarosa al de urea**.

**③a · Lo que no sé lo llamo w**

$$w = \text{gramos de agua que pasan de la sacarosa a la urea}$$

**③b · Agua final en cada vaso**

$$\text{sacarosa: } 85{,}0 - w \qquad \text{urea: } 92{,}5 + w$$

**④ Al final, misma concentración** (mol de soluto por gramo de agua)

$$\dfrac{7{,}304\cdot 10^{-3}}{85{,}0 - w} = \dfrac{8{,}576\cdot 10^{-3}}{92{,}5 + w}$$

**⑤a · Multiplico en cruz**

$$7{,}304\cdot 10^{-3}\,(92{,}5 + w) = 8{,}576\cdot 10^{-3}\,(85{,}0 - w)$$

**⑤b · Abro paréntesis**

$$0{,}6756 + 7{,}304\cdot 10^{-3}\,w = 0{,}7290 - 8{,}576\cdot 10^{-3}\,w$$

**⑤c · Junto las w y despejo**

$$15{,}88\cdot 10^{-3}\,w = 0{,}0534 \quad\Rightarrow\quad w = 3{,}36\ \text{g}$$

**⑥ Concentraciones finales.** Sacarosa con 85,0 − 3,36 = 81,64 g de agua; urea con 92,5 + 3,36 = 95,86 g:

$$m = \dfrac{7{,}304\cdot 10^{-3}}{0{,}08164} = 0{,}0895\ \text{m} \qquad \left(\text{urea: } \dfrac{8{,}576\cdot 10^{-3}}{0{,}09586} = 0{,}0895\ \text{m} \ ✓\right)$$

Fracción molar de soluto (81,64 g de agua = 4,532 mol):

$$x = \dfrac{7{,}304\cdot 10^{-3}}{4{,}532 + 0{,}0073} = 1{,}61\cdot 10^{-3}$$

RESULTADO: **las dos quedan 0,0895 m (x_soluto = 0,00161) · pasan ≈ 3,4 g de agua de la sacarosa a la urea**

**Lo que tienes que llevarte:**
- **El agua viaja del diluido al concentrado** hasta igualar concentraciones. Los solutos no se mueven.
- **Una incógnita (w)** y una ecuación: concentración final del uno = la del otro.
- Si uno de los vasos fuera **agua pura**, pasaría **toda** al de la disolución.
