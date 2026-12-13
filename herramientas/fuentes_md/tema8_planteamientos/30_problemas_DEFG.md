## Tipo D · El factor de van't Hoff real (sales que no se separan del todo y ácidos débiles)

**Cómo reconocerlo:** te dan una **concentración** y un **dato coligativo medido** (Tf o Π) de un **electrolito** y te piden **i**, o el **grado de disociación α**, o la **Ka**, o usar ese i para otra coligativa.

**La idea:** la coligativa medida cuenta las partículas **de verdad**. Si las comparo con las que «deberían» salir, sé cuánto se ha disociado.
- **Sal concentrada:** i medido **menor** que el número de iones → **pares iónicos** (Na⁺ y Cl⁻ que van juntos y cuentan como una partícula).
- **Ácido débil HA:** solo se disocia una parte x → partículas = (c − x) + x + x = **c + x**.

> **¿Calculo la i o la pongo yo? La pregunta que lo decide todo: ¿me dan una propiedad coligativa MEDIDA de esa misma disolución (una Tf, una Te o una Π de verdad, del laboratorio)?**
> - **NO me dan nada medido** (me dan la sal y me piden Π, ΔTe, cuántos gramos…) → **pongo la i del papel**, contando iones: NaCl → 2, CaCl₂ → 3, glucosa → 1. Ejemplos: P8-1 (suero, i = 2), P8-3 y P8-4 (sal en el agua, i = 2).
> - **SÍ me dan una medida** (como en el P8-13: «congela a −0,225 °C») → la medida ya **cuenta las partículas de verdad**, con sus pares iónicos. **Calculo la i real** con esa medida y la uso para lo demás. Ejemplos: P8-12 (te piden la i), P8-13 (la i del hielo, para la Π).
> - **Es un ácido o una base débil** → la i no es un número entero ni me la dan medida: la saco **de la Ka** (partículas = c + x). Ejemplo: P8-15 (resuelto en el Tema 10 como P10-1). Si en cambio me dan la Π medida, hago al revés: de la Π saco x y la Ka (P8-14, resuelto en el Tema 10 como P10-3).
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

#### Idea 4 · Lo que dicen las diapositivas 9 y 24-28, con sus dibujos

**Cómo se disuelve una sal (diap. 9)**

El agua es un **dipolo**: el O es un poco negativo (δ−) y los H un poco positivos (δ+). Cuando echas una sal, las moléculas de agua rodean a cada ion: el **O mira a los cationes** y los **H miran a los aniones**. Es la **hidratación** (fuerzas **ion-dipolo**), y libera energía. Si esas fuerzas ganan a las que mantienen unido el cristal, la sal se disuelve. Para casi todas las sales solubles **ΔHsol > 0**: se disuelven por el **aumento de entropía**. Y en la disolución los iones **siguen hidratados**.

**Imagínatelo así:** el cristal de sal es una red de + y − muy agarrados. Las moléculas de agua llegan a la esquina del cristal, se pegan a un ion por el lado que le atrae y lo van «arrancando». Una vez fuera, el ion va siempre **con su escolta de agua** alrededor. Por eso al disolver sal no ves los iones: están rodeados y separados por moléculas de agua.

[[IMG img/t8_T_ionico.svg 92%]]

**El factor i de van't Hoff (diap. 24-25)**

Un **electrolito** se rompe en iones al disolverse, y **cada ion cuenta como una partícula** en las coligativas:

**Reacción** NaCl (s) → Na⁺ (ac) + Cl⁻ (ac) (i = 2) · MgCl₂ (s) → Mg²⁺ (ac) + 2 Cl⁻ (ac) (i = 3)

$$i = \dfrac{\text{n.º real de partículas en disolución}}{\text{n.º de unidades de fórmula iniciales}}$$

y las fórmulas llevan i: ΔTe = i·Ke·m, ΔTf = i·Kf·m, Π = i·M·R·T. **i es un valor experimental** (se mide con una coligativa). Con **mezclas o electrolitos débiles** es mejor **sumar todas las partículas** (diap. 25).

**Por qué i real sale más pequeño (diap. 26-28)**

| Soluto | 1,0 m | 0,10 m | 0,010 m | 0,0010 m | dilución infinita |
|---|---|---|---|---|---|
| NaCl | 1,81 | 1,87 | 1,94 | 1,97 | 2 |
| MgSO₄ | 1,09 | 1,21 | 1,53 | 1,82 | 2 |
| Pb(NO₃)₂ | 1,31 | 2,13 | 2,63 | 2,89 | 3 |

- **i solo coincide con el teórico en disoluciones muy diluidas.**
- **Cuanto mayor es la carga de los iones, más se aleja** (MgSO₄, con 2+ y 2−, mucho más que NaCl).

**Por qué:** cuando hay muchos iones, se atraen entre sí. Algunos forman **pares iónicos** (un catión y un anión que van juntos y cuentan como **una** partícula). Además, cada ion está rodeado de una **atmósfera iónica** de iones de carga contraria que lo frena. El resultado: **actúan menos partículas de las que hay en el papel**.

**Analogía de la atmósfera iónica:** un famoso andando por la calle va rodeado de fans que no le dejan moverse con libertad; cuantos más fans (más concentración) y más famoso (más carga), más frenado va. Y los **pares iónicos** son como dos personas que van siempre cogidas de la mano: en la cuenta de «cuántas personas pasan por la puerta» cuentan como un grupo.

**Un ejemplo con números:** NaCl 0,10 m en agua. Si se separara del todo (i = 2), ΔTf = 2 · 1,86 · 0,10 = 0,372 °C. Con la i medida de la tabla (1,87), ΔTf = 1,87 · 1,86 · 0,10 = 0,348 °C. La diferencia es pequeña con NaCl; con MgSO₄ 0,10 m (i = 1,21) sale 0,225 °C en lugar de 0,372 °C: **casi la mitad**.

**Actividad (diap. 28)**

Por eso cada ion tiene **dos concentraciones**: la **estequiométrica** c (la del papel, suponiendo disociación completa) y la **efectiva**, que es la **actividad**:

$$a_i = \gamma \cdot c_i$$

γ es el **coeficiente de actividad**: en disoluciones muy diluidas γ ≈ 1 (a ≈ c) y al concentrar γ < 1 (a < c).

**Para qué sirve:** la actividad es la concentración que «nota» la disolución. Cuando en los Temas 9 a 11 escribamos las K, lo riguroso es ponerlas con actividades; en la práctica usamos concentraciones porque trabajamos con disoluciones diluidas, donde γ ≈ 1. Por eso los resultados con sales concentradas se alejan de lo calculado.

[[IMG img/t8_T_electrolito.svg 100%]]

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

<div class="preg-aviso">🎓 <b>Preguntas de teoría de examen</b> · salen de lo que acabas de hacer</div>

Acabas de medir que el Pb(NO₃)₂ 1,00 m tiene **i = 2,63** cuando «debería» tener 3. Estas tres preguntas son **explicar ese número**: qué es i, por qué no es entero, por qué baja al concentrar y por qué baja más con iones de carga 2 (mira el dibujo de los pares iónicos de la Idea 4).

##### T8-7.1 · Segundo parcial, 14 de enero de 2014 (ej. 1c) · ¿Qué es i y por qué no es entero?

<div class="enun" markdown="1">
¿Qué es el factor i de van't Hoff y por qué no es siempre un número entero?
</div>

**Lo que te preguntan:** qué es el factor i y por qué casi nunca sale un número entero.

**Respuesta (diap. 24):**

$$i = \dfrac{\text{n.º real de partículas en disolución}}{\text{n.º de unidades de fórmula que he disuelto}}$$

Es «cuántas partículas actúan por cada unidad que echo». Sale no entero porque **se mide** y las partículas **no siempre van separadas**.

**Explicado paso a paso.**
1. **En teoría** (en el papel): un electrolito fuerte se separa del todo. NaCl da 2 iones (i = 2), MgCl₂ da 3 (i = 3), la glucosa no se separa (i = 1).
2. **En la realidad, i se mide** con una coligativa: mides ΔTf o Π, y calculas cuántas partículas hacen falta para dar ese valor.
3. **Por qué sale menos y con decimales:** al concentrar, los iones están cerca y se atraen. Algunos van **en parejas** (un Na⁺ con un Cl⁻: **par iónico**) que cuentan como **una** partícula, y cada ion va frenado por la nube de iones de carga contraria que lo rodea (**atmósfera iónica**). Actúan menos partículas de las que hay en el papel. Como no todos los iones están emparejados, sino solo una parte, sale un número **entre 1 y 2** (NaCl 1,0 m: i = 1,81).
4. **También con electrolitos débiles** (un ácido débil): solo se rompe una parte de las moléculas, así que i está entre 1 y 2.

##### T8-7.2 · Al concentrar, i baja: Segundo parcial, 10 ene. 2017 (ej. 1c); Segundo parcial, 18 ene. 2018 (ej. 1b); 2ª convocatoria, 1 jul. 2026 (ej. 1c)

<div class="enun" markdown="1">
2017: Explica por qué cuando se mide experimentalmente i para disoluciones de NaCl se obtienen: 1,0 m → 1,81; 0,10 m → 1,87; 0,0010 m → 1,97; dilución infinita → 2. · 2018: ¿Cómo se explica que a medida que aumenta la concentración, el factor i sea cada vez más pequeño que el esperado? · 2026: ¿Por qué las propiedades coligativas se alejan de la idealidad a medida que aumenta la concentración de soluto?
</div>

**Lo que te preguntan:** por qué, al aumentar la concentración, el i medido es cada vez más pequeño que el teórico (y, en general, por qué las coligativas se alejan de lo ideal al concentrar).

**Respuesta:** porque al concentrar los iones están **más cerca** y **se atraen**: forman **pares iónicos** y quedan frenados por su **atmósfera iónica**. **Actúan menos partículas** de las que hay.

**Explicado con la tabla del NaCl** (1,0 m → 1,81; 0,10 m → 1,87; 0,0010 m → 1,97; dilución infinita → 2):
1. **Muy diluido (dilución infinita):** los iones están **muy lejos** unos de otros. Cada Na⁺ y cada Cl⁻ va a lo suyo, como partículas **independientes**. Se cumple la teoría: **i = 2**.
2. **Voy concentrando (0,0010 → 0,10 m):** los iones empiezan a estar cerca. Un catión «nota» a los aniones de alrededor y se rodea de una nube de carga negativa (atmósfera iónica) que lo frena: ya no actúa como una partícula del todo libre. i baja un poco: 1,97, 1,87.
3. **Concentrado (1,0 m):** muchos iones muy juntos. Además de la atmósfera iónica, bastantes Na⁺ y Cl⁻ se quedan **pegados en parejas** (pares iónicos), y cada pareja cuenta como **una** partícula. i baja más: **1,81**.

**Consecuencia (2026):** como todas las coligativas dependen del número de partículas, al concentrar **todas salen más pequeñas** que lo ideal. Por eso las fórmulas ideales solo se cumplen en disoluciones **diluidas** (< 0,2 M, diap. 18).

##### T8-7.3 · NaCl frente a MgSO₄: 2ª convocatoria, 7 jul. 2023 (ej. 1c) y 1ª convocatoria, 23 ene. 2020 (ej. 1c)

<div class="enun" markdown="1">
2023: Los coeficientes de van't Hoff de dos disoluciones, una 0,10 m de NaCl y otra 0,10 m de MgSO₄, son 1,87 y 1,21. Explica esta diferencia y por qué no coinciden con los teóricos. · 2020: Se mide la presión osmótica a 25 °C de una disolución de MgSO₄ 0,10 M y se obtiene 2,96 atm. ¿Coincide con lo esperado? Explica lo que sucede.
</div>

**Lo que te preguntan:** NaCl y MgSO₄ 0,10 m deberían tener los dos i = 2, pero dan 1,87 y 1,21. ¿Por qué no salen 2, y por qué el MgSO₄ se aleja tanto más? (2020: con una Π medida.)

**Respuesta:** no salen 2 por los **pares iónicos** y la **atmósfera iónica**. El MgSO₄ se aleja mucho más porque sus iones tienen **carga doble** (Mg²⁺ y SO₄²⁻) y se atraen con mucha más fuerza.

**Explicado paso a paso.**
1. **Los dos dan dos iones:** NaCl → Na⁺ + Cl⁻ y MgSO₄ → Mg²⁺ + SO₄²⁻. En teoría, i = 2 en los dos.
2. **Por qué no llegan a 2:** a 0,10 m los iones ya están lo bastante cerca para atraerse: algunos forman pares iónicos (cuentan como una partícula) y todos van frenados por su atmósfera iónica.
3. **Por qué el MgSO₄ mucho más:** la atracción entre dos iones depende de **sus cargas**. Entre un 2+ y un 2− es unas **cuatro veces** más fuerte que entre un 1+ y un 1− (2·2 = 4 frente a 1·1 = 1). Así que los iones del MgSO₄ se emparejan **muchísimo más** (diap. 26-27: «a mayor carga, mayor tendencia a formar agregados»). Con i = 1,21, es como si solo una pequeña parte de los iones fuera libre.

**2020, con números.** Lo esperado con i = 2:

$$\Pi = 2 \cdot 0{,}10 \cdot 0{,}08206 \cdot 298{,}15 = 4{,}89\ \text{atm}$$

Se mide **2,96 atm**, mucho menos. Despejando el i real:

$$i = \dfrac{2{,}96}{0{,}10 \cdot 0{,}08206 \cdot 298{,}15} = 1{,}21$$

Es justo el de la tabla para MgSO₄ 0,10 m: **no coincide con lo esperado** porque muchos Mg²⁺ y SO₄²⁻ van en pares.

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

<div class="preg-aviso">🎓 <b>Preguntas de teoría de examen</b> · salen de lo que acabas de hacer</div>

En el P8-13 el MgSO₄ daba **Π = 3,44 atm** con el i medido, y **5,68 atm** si usabas i = 2 «de libro»: la diferencia es que los iones **se estorban** y actúan como si hubiera menos. Eso es la **actividad**, la pregunta de teoría que más veces ha caído en este tema (nueve).

##### T8-7.4 · ¿Qué es la actividad? Segundo parcial 19 ene. 2012 (ej. 1c); Primera conv. 4 feb. 2012 (ej. 1a); Tercera conv. 11 dic. 2013 (ej. 1d); Segundo parcial 11 ene. 2016 (ej. 1a); Segunda conv. 15 sep. 2016 (ej. 1d); Tercera conv. 4 dic. 2017 (ej. 1d); 1ª conv. 20 ene. 2022 (ej. 1b); 3ª conv. 21 nov. 2022 (ej. 1c); 1ª conv. 22 ene. 2026 (ej. 1c)

<div class="enun" markdown="1">
Explica qué es la actividad y el coeficiente de actividad · ¿Cuándo y por qué se deben utilizar actividades en lugar de concentraciones? · ¿En qué se diferencia de la concentración estequiométrica? · ¿Por qué y en qué condiciones la actividad y la concentración no son iguales? · ¿La actividad de una especie química puede ser mayor que su concentración estequiométrica?
</div>

**Lo que te preguntan** (nueve exámenes, la misma idea): qué es la actividad y el coeficiente de actividad, en qué se diferencia de la concentración, cuándo hay que usarla y si puede ser mayor que la concentración.

**Respuesta (diap. 28):** la **actividad** es la **concentración efectiva**: la que de verdad «actúa». Se relaciona con la concentración del papel mediante el **coeficiente de actividad** γ:

$$a = \gamma \cdot c$$

**Explicado paso a paso.**
1. **La concentración estequiométrica (c)** es la que calculas con la balanza y el matraz, suponiendo que el electrolito se separa del todo y que cada ion va por su lado. Es «lo que hay en el papel».
2. **Pero los iones se atraen:** forman pares iónicos y van frenados por su atmósfera iónica (Idea 4 del Tipo D). En las propiedades (coligativas, equilibrios, pH) se comportan como si hubiera **menos** de los que hay. Esa concentración «que se nota» es la **actividad**.
3. **γ** dice qué fracción «actúa»: si γ = 0,8, es como si solo actuara el 80 % de la concentración.
4. **Cuándo a y c son distintas:** en disoluciones **concentradas** y con iones de **carga alta** (los iones están cerca y se atraen mucho). En disoluciones **muy diluidas**, los iones están lejos, γ ≈ 1 y **a ≈ c**: por eso normalmente usamos concentraciones.
5. **Cuándo hay que usar actividades:** cuando quieres resultados exactos en disoluciones que **no** son muy diluidas: el pH que mide un pH-metro, las constantes de equilibrio exactas, las coligativas reales.
6. **¿Puede a > c?** Con lo que dan las diapositivas, **no**: las atracciones entre iones solo pueden **reducir** la concentración efectiva, así que γ ≤ 1.

⚠️ (Fuera del temario: en disoluciones **muy** concentradas γ puede volver a superar 1, porque casi toda el agua está atada a los iones. Si cae, contesta lo de las diapositivas y, si quieres, añade esto como matiz.)

##### T8-7.5 · Segundo parcial, 21 dic. 2023 (ej. 1a) y Segundo parcial, 22 dic. 2022 (ej. 1c) · γ baja al concentrar; actividad e i

<div class="enun" markdown="1">
2023: ¿Por qué el coeficiente de actividad disminuye al aumentar la concentración? · 2022: ¿Qué relación hay entre la actividad y el factor de van't Hoff?
</div>

**Lo que te preguntan:** (2023) por qué γ baja al concentrar; (2022) qué relación hay entre la actividad y el factor i.

**Respuesta:** γ baja porque al concentrar hay **más atracciones entre iones**. Y la actividad e i son **dos caras de lo mismo**: las dos miden que actúan menos partículas de las que hay.

**Explicado paso a paso.**
1. **Por qué γ baja al concentrar:** con más concentración, los iones están **más cerca**. Cada ion tiene alrededor más iones de carga contraria (atmósfera iónica más densa) que lo frenan, y se forman **más pares iónicos**. Cada vez es menor la fracción de iones que actúa como libre → γ más pequeño → a = γ·c se queda cada vez más por debajo de c.
2. **Relación con i:**
    - Si los iones fueran totalmente libres, γ = 1 **y** i sería el teórico (2 para NaCl).
    - Las **mismas atracciones** que hacen γ < 1 hacen que **i experimental < i teórico**.
    - Las coligativas «miden» las partículas que actúan de verdad. Así que cuando usas i·c (con el i medido) estás usando, en la práctica, algo parecido a la **concentración efectiva** de partículas, que es la idea de la actividad.

**Para recordarlo:** concentro → más atracciones → γ baja **y** i baja.

##### T8-7.6 · 3ª convocatoria, 1 de diciembre de 2021 (ej. 1d) · γ a partir de la presión osmótica

<div class="enun" markdown="1">
¿Cómo se podría estimar el coeficiente de actividad del Na⁺ y el Cl⁻ en una disolución a partir de la medición de la presión osmótica de dicha disolución?
</div>

**Lo que te preguntan:** cómo estimar el coeficiente de actividad del Na⁺ y del Cl⁻ midiendo la presión osmótica de una disolución de NaCl.

**Respuesta:** comparando las partículas que **actúan** (las que da la Π medida) con las que **hay en el papel** (2 por cada NaCl). Ese cociente es una estimación de γ.

**Explicado paso a paso.**
1. **Mido Π** y calculo la concentración de partículas que actúan de verdad (la efectiva), despejando de Π = c·R·T:

$$c_{efectiva} = \dfrac{\Pi}{R\,T}$$

2. **Las partículas del papel:** cada NaCl da 2 iones, así que la concentración estequiométrica de partículas es **2·c(NaCl)**.
3. **El cociente** dice qué fracción de las partículas actúa. Suponiendo que Na⁺ y Cl⁻ se comportan igual, es el coeficiente de actividad medio:

$$\gamma \approx \dfrac{\Pi / (R T)}{2 \cdot c_{\text{NaCl}}} = \dfrac{i}{2}$$

**Ejemplo:** si para NaCl 0,10 M sale i = 1,87, entonces γ ≈ 1,87/2 ≈ 0,94.

⚠️ Es una estimación; la fórmula de γ a partir de Π no está en las diapositivas, solo la idea de que i y a están relacionados.

##### T8-7.7 · Segundo parcial, 19 de diciembre de 2024 (ej. 1b) · El pH de un ácido fuerte concentrado

<div class="enun" markdown="1">
Cuando se mide experimentalmente el pH de disoluciones de ácidos fuertes relativamente concentradas se encuentran desviaciones respecto al valor calculado como −log[H₃O⁺]. ¿A qué se debe esta desviación? ¿El pH experimental es mayor o menor que el calculado?
</div>

**Lo que te preguntan:** al medir el pH de un ácido fuerte concentrado, no sale −log[H₃O⁺]. ¿Por qué? ¿Sale mayor o menor?

**Respuesta:** porque el pH-metro mide la **actividad** de los H₃O⁺, no su concentración. Como en una disolución concentrada a < c, el **pH experimental sale mayor** que el calculado.

**Explicado paso a paso.**
1. **El cálculo de papel:** ácido fuerte → se disocia todo → [H₃O⁺] = c del ácido → pH = −log c.
2. **Lo que mide el aparato:** cuánto «actúan» los H₃O⁺, es decir, su **actividad**: pH = −log a(H₃O⁺).
3. **En una disolución concentrada:** los H₃O⁺ están rodeados de aniones que los frenan (atmósfera iónica), así que γ < 1 y **a = γ·c < c**.
4. **Con el logaritmo:** el log de un número más pequeño es más pequeño (más negativo), y con el signo menos delante, el pH queda **más grande**.

**Ejemplo:** si c = 1,0 M y γ = 0,8: pH calculado = −log 1,0 = 0; pH medido = −log 0,8 = **0,10**. La disolución se comporta como algo **menos ácida** de lo que dice el papel.

<div class="newpage"></div>

##### P8-14 · Segundo parcial, 17 de enero de 2019 (ej. 2) · α y Ka de un ácido débil por presión osmótica → **resuelto en el Tema 10 (P10-3)**

[[SOL 100:246-323]]

> **Aviso: este problema se ha trasladado al Tema 10.** Mezcla una coligativa (Tema 8) con un **ácido débil, su Ka y su grado de disociación** (Tema 10). Como el Tema 10 es el más avanzado de los dos, está resuelto entero allí como **P10-3**, con la parte de presión osmótica explicada paso a paso, para que te sirva también de repaso de este tema.
>
> **La idea del Tema 8 que usa:** un ácido débil HA da **c + x** partículas (HA sin romper + H⁺ + A⁻). La Π cuenta esas partículas: c_total = Π/(R·T) = 0,1316 M → x = 0,0316 M. Resultado: **α ≈ 32 %, Ka ≈ 1,5·10⁻²**.

##### P8-15 · 2ª convocatoria, 11 de septiembre de 2020 (ej. 6) · Tf y Π del ácido bromoacético a partir de su pKa → **resuelto en el Tema 10 (P10-1)**

[[SOL 123:553-651]]

> **Aviso: este problema se ha trasladado al Tema 10.** Es el P8-14 al revés: con la **pKa** se calcula cuánto se rompe el ácido (Tema 10) y con esas partículas, la Tf y la Π (Tema 8). Está resuelto entero en el Tema 10 como **P10-1**, con la congelación y la Π paso a paso como repaso de este tema.
>
> **La idea del Tema 8 que usa:** partículas = c + x = 0,0500 + 0,00731 = 0,0573 M → ΔTf = Kf·m = 1,86·0,0573 = 0,107 °C y Π = 0,0573·R·T. Resultado: **Tf = −0,107 °C, Π = 1,40 atm**.

## Tipo E · Raoult con dos líquidos volátiles (disolución ideal)

**Cómo reconocerlo:** **dos líquidos** que se evaporan los dos (A y B), «disolución ideal», presiones de vapor de los puros (P⁰), y te piden la **presión total**, la **composición del vapor**, o al revés: las **P⁰** a partir de presiones totales medidas.

**Las tres fórmulas** (diap. 13–15):

$$P_A = x_A\,P_A^0 \qquad P_T = P_A + P_B \qquad y_A = \dfrac{P_A}{P_T}$$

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

$$y_A = \dfrac{P_A}{P_T} = \dfrac{50}{70} = 0{,}71$$

En el **líquido** hay un 50 % de A; en el **vapor**, un **71 %**. ¿Por qué? Porque A es más volátil: se escapa con más facilidad. Es como un patio con mitad de niños inquietos y mitad tranquilos: por la puerta salen muchos más inquietos.

> **El vapor siempre es más rico en el más volátil (el de P⁰ mayor).**

**Cuidado con las letras:** **x** es la fracción en el **líquido**; **y**, en el **vapor**. La misma P_A los une: x_A·P_A⁰ = P_A = y_A·P_T. (P_T = presión total. Son las mismas letras que vas a usar en el Tema 9 con los gases.)

#### Paso 4 · Para qué sirve: destilar

Si cojo ese vapor (71 % de A) y lo enfrío, vuelve a ser líquido con 71 % de A. Si lo vuelvo a evaporar, el nuevo vapor tendrá todavía más A… Repitiéndolo muchas veces separo los dos líquidos: es la **destilación fraccionada** (diap. 16). El P8-19 pide justo un paso de estos.

**Recuerda:** P_A = x_A·P_A⁰ (líquido) → P_T = P_A + P_B → y_A = P_A/P_T (vapor).

#### Paso 5 · Lo que dicen las diapositivas 13-17, con sus dibujos

**Presión de vapor**

Si pones un líquido en un recipiente cerrado, algunas moléculas se escapan al gas y otras vuelven al líquido. Llega un momento en que **se escapan tantas como vuelven**: es un **equilibrio dinámico**. La presión que hace ese vapor es la **presión de vapor (P⁰)**. Depende **solo del líquido y de la temperatura** (más caliente → más moléculas escapan → más P⁰). Un líquido con P⁰ alta es **volátil** (se evapora fácil, hierve a T baja).

**Ojo, no depende de cuánto líquido haya:** un vaso o una piscina de agua a 25 °C tienen la misma P⁰. Más líquido tiene más superficie para escaparse, pero también más superficie para volver: se compensa. Lo que sí la cambia es **qué** líquido es (cuánto se atraen sus moléculas: las que se atraen poco escapan fácil, como la acetona) y **la temperatura**.

**Ley de Raoult y ley de Dalton (diap. 13)**

En una mezcla, cada componente solo «ocupa» una parte de la superficie del líquido, así que solo puede escaparse en esa proporción:

$$P_A = x_A \cdot P_A^0 \qquad P_B = x_B \cdot P_B^0 \qquad P_T = P_A + P_B \ (\text{Dalton})$$

- Si el soluto **no es volátil** (sal, azúcar), solo cuenta el disolvente: P = x_disolvente · P⁰. Como x_disolvente < 1, **la presión de vapor baja**. Ese descenso es el origen de todas las propiedades coligativas (apartado 6).
- La composición del **vapor** no es la del líquido: y_A = P_A / P_T. **El vapor siempre es más rico en el componente más volátil.**

**Un ejemplo con números.** Mezcla con la mitad de moléculas de cada uno (x_A = x_B = 0,5), P_A⁰ = 100 mmHg y P_B⁰ = 40 mmHg:

$$P_A = 0{,}5\cdot 100 = 50 \qquad P_B = 0{,}5\cdot 40 = 20 \qquad P_T = 70\ \text{mmHg} \qquad y_A = \dfrac{50}{70} = 0{,}71$$

En el líquido hay un 50 % de A, pero en el vapor hay un **71 %**: A, que es el más volátil, «se escapa mejor». Esta idea es la base de la destilación.

[[IMG img/t8_T_raoult.svg 100%]]

**Temperatura de ebullición de una mezcla (diap. 15)**

Un líquido **hierve cuando su presión de vapor llega a la presión de fuera** (1 atm para la temperatura de ebullición normal). Para una mezcla ideal de A y B: a cada temperatura calculo P = x_A·P_A⁰ + x_B·P_B⁰ con las P⁰ de esa temperatura, y busco **a qué temperatura esa suma vale 1 atm**. Siempre sale **entre las Teb de los dos puros**.

**¿Por qué hierve cuando P vapor = P de fuera?** Hervir es que se formen **burbujas de vapor dentro del líquido**. Una burbuja solo puede existir si el vapor de dentro empuja tanto como la atmósfera que aprieta desde fuera; si empuja menos, la burbuja se aplasta. Por eso en la montaña (menos presión fuera) el agua hierve a menos de 100 °C, y en la olla a presión, a más.

[[IMG img/t8_T_teb.svg 100%]]

**Destilación fraccionada y azeótropos (diap. 16-17)**

Al hervir una mezcla, **el vapor sale más rico en el componente más volátil** y en el líquido se queda más del menos volátil. Si condensas ese vapor y lo vuelves a hervir, el nuevo vapor es todavía más rico… Repitiendo muchas veces (eso hace la **columna de fraccionamiento**), separas los dos líquidos: **destilación fraccionada**.

Si la disolución **no es ideal**, el diagrama puede tener un **máximo o un mínimo**: el **azeótropo**. En ese punto **el vapor tiene la misma composición que el líquido**, así que destilar no cambia nada: **no se puede pasar de ahí**. Ejemplo: **etanol–agua, azeótropo al 96 %** en peso de etanol (por eso el alcohol de farmacia es del 96 %).

[[IMG img/t8_T_destil.svg 100%]]

### Antes de los problemas: las herramientas de cálculo

No es química nueva: son las cuentas y los trucos que vas a necesitar para los problemas de este tipo.

**1. Fracción molar** (diap. 5): mol de uno ÷ mol totales. Si te dan gramos, primero a moles con cada masa molar. x_A + x_B = 1.

**2. Presiones parciales en el vapor** (Tema 5, gases; igual que en el Tema 9): en el vapor cada gas empuja según su fracción: P_A = y_A·P_T. Por eso y_A = P_A/P_T.

**3. Dos sitios, dos fracciones:** **x** es en el **líquido** (de ahí sale Raoult); **y** es en el **vapor** (de ahí salen las presiones parciales). La misma P_A une los dos:

$$x_A\,P_A^0 = P_A = y_A\,P_T$$

**4. Dos medidas, dos incógnitas** (P8-17, P8-18): si me dan dos presiones totales con dos composiciones, escribo Raoult para las dos y tengo **un sistema de dos ecuaciones** con P_A⁰ y P_B⁰. Lo resuelvo restando o sustituyendo.

**5. Condensar el vapor** (P8-19): si cojo el vapor y lo enfrío hasta que sea líquido, ese líquido nuevo tiene **x = y del vapor anterior**. Es un paso de destilación.

### La historia, momento a momento

1. **Mezclo** los dos líquidos (los dos se evaporan).
2. **En el recipiente cerrado** se escapan moléculas de A y de B hasta el equilibrio. Cada uno escapa según **cuánto hay en la superficie** (x) y **lo volátil que es** (P⁰): P_A = x_A·P_A⁰.
3. **El vapor** tiene las dos presiones sumadas (P_T) y es **más rico en el más volátil** que el líquido.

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

**Datos:** 25 g A (M 100) · 25 g B (M 110) · P_A⁰ = 95 · P_B⁰ = 42 mmHg. **Me piden:** P_T; y_A, y_B y % en masa del vapor.

**¿Qué pasa?** El líquido tiene casi mitad y mitad, pero A, que se evapora más, «manda» en el vapor.

**Lo que vamos a hacer:** Moles (①) y fracciones molares del líquido (②). Presiones parciales y total (③). Fracciones del vapor (④). Y el vapor en % en masa (⑤).

[[PLAN
25 g ÷ 100  ·  25 g ÷ 110 --[① moles]--> 0,250  ·  0,2273 mol --[② fracción molar]--> x_A = 0,524
x · P⁰ --[③ Raoult y suma]--> !P_T = 69,8 mmHg --[④ P_A / P_T]--> !y_A = 0,713 --[⑤ × M, a %]--> !69 % de A
]]

**① Moles**

$$n_A = \dfrac{25}{100} = 0{,}250\ \text{mol} \qquad n_B = \dfrac{25}{110} = 0{,}2273\ \text{mol}$$

**② Fracciones molares en el líquido**

$$x_A = \dfrac{0{,}250}{0{,}4773} = 0{,}524 \qquad x_B = 1 - 0{,}524 = 0{,}476$$

**③ Presiones parciales y total**

$$P_A = 0{,}524 \cdot 95 = 49{,}8\ \text{mmHg} \qquad P_B = 0{,}476 \cdot 42 = 20{,}0\ \text{mmHg}$$

$$P_T = 49{,}8 + 20{,}0 = 69{,}8 \approx 70\ \text{mmHg}$$

**④ Composición del vapor**

$$y_A = \dfrac{49{,}8}{69{,}8} = 0{,}713 \qquad y_B = 1 - 0{,}713 = 0{,}287$$

**⑤ Vapor en % en masa.** Cojo 1 mol de vapor: 0,713 mol de A y 0,287 mol de B.

$$0{,}713 \cdot 100 = 71{,}3\ \text{g de A} \qquad 0{,}287 \cdot 110 = 31{,}6\ \text{g de B}$$

$$\%A = \dfrac{71{,}3}{71{,}3 + 31{,}6}\cdot 100 = 69{,}3\ \% \qquad \%B = 30{,}7\ \%$$

RESULTADO: **P_T ≈ 70 mmHg · vapor: y_A = 0,71, y_B = 0,29 · 69 % de A y 31 % de B en masa**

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

- **«en equilibrio con su fase de vapor a 25 °C … 50,4 mmHg»**: P_T (presión total).
- **«el vapor contiene un 62,0 % (en moles) de C₆H₆»**: dato del **vapor**: y_benceno = 0,620. **No** es la composición del líquido.
- **«porcentaje de tolueno en el líquido»**: x_tolueno · 100.
- **«y su presión de vapor»**: P⁰ del tolueno puro (la incógnita).
- **P⁰ benceno = 95,1 mmHg.** Benceno y tolueno son muy parecidos: disolución **ideal**.

**Datos:** P = 50,4 mmHg · y_benceno = 0,620 · P⁰_benceno = 95,1 mmHg. **Me piden:** x_tolueno (%) y P⁰_tolueno.

**¿Qué pasa?** Ahora voy **al revés**: del vapor al líquido. Con y y P_T saco cada presión parcial (Dalton: P_A = y_A · P_T). Con Raoult paso de la presión parcial del benceno a su fracción en el líquido.

**Lo que vamos a hacer:** Presión parcial del benceno con Dalton (①); su fracción en el líquido con Raoult (②); la del tolueno es lo que falta (③). Presión parcial del tolueno (④) y su P⁰ con Raoult (⑤).

[[PLAN
y_benc · P_T --[① Dalton]--> P_benc = 31,25 --[② ÷ P⁰_benc]--> x_benc = 0,329 --[③ 1 − x]--> !x_tol = 0,671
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
- **Dalton (y·P_T) en el vapor, Raoult (x·P⁰) en el líquido.** La presión parcial es el puente entre los dos.
- El líquido tiene solo 33 % de benceno, pero el vapor 62 %: el benceno es el más volátil.

<div class="preg-aviso">🎓 <b>Preguntas de teoría de examen</b> · salen de lo que acabas de hacer</div>

En el P8-19 (benceno-tolueno) has visto que **el vapor es más rico en el más volátil** que el líquido. Estas preguntas son eso con palabras: qué pasa al evaporar una mezcla, a qué temperatura hierve, y por qué destilando varias veces se separan (dibujos del Paso 5).

##### T8-5.1 · Convocatoria de febrero, 3 de febrero de 2011 (ej. 1b) y Convocatoria de diciembre, 5 de diciembre de 2011 (ej. 1d), test · Evaporación de una mezcla

<div class="enun" markdown="1">
¿Cuál de los siguientes enunciados sobre la evaporación de una mezcla de dos líquidos es falso (2011 feb.) / verdadero (2011 dic.)? · En el líquido disminuye la proporción del componente de mayor (o menor) presión de vapor · En el vapor disminuye la proporción del componente de menor temperatura de ebullición · En el líquido aumenta la proporción del componente de mayor (o menor) temperatura de ebullición · En el vapor aumenta la proporción del componente de mayor presión de vapor
</div>

**Lo que te preguntan:** al evaporarse una mezcla de dos líquidos, ¿qué le pasa a la proporción de cada uno en el líquido y en el vapor? Hay que elegir la falsa (febrero) o la verdadera (diciembre).

**La idea para no fallar:** traduce todo a «el volátil» y «el otro». **El más volátil** es a la vez el de **mayor presión de vapor** y el de **menor temperatura de ebullición** (se escapa más fácil, así que hierve antes). Son tres formas de decir lo mismo.

**Qué pasa al evaporar:** el volátil se escapa más, así que:
- en el **vapor** hay **más** volátil que en el líquido (en el vapor **aumenta** su proporción);
- en el **líquido** se va quedando **menos** volátil y **más** del otro.

**Ahora cada opción:**
- «En el vapor disminuye la proporción del componente de **menor Teb**»: el de menor Teb es el volátil, y en el vapor **aumenta**. **Falsa**: es la respuesta de **febrero**.
- «En el vapor aumenta la proporción del componente de **mayor presión de vapor**»: el de mayor P de vapor es el volátil, y sí, en el vapor aumenta. **Verdadera**: es la respuesta de **diciembre**.
- Las del líquido: en el líquido **disminuye** el volátil (el de mayor P de vapor o menor Teb) y **aumenta** el otro (el de mayor Teb o menor P de vapor). Con eso compruebas cada versión (el profesor marca como F las otras tres de diciembre).

##### T8-5.5 · 3ª convocatoria, 20 de octubre de 2023 (ej. 1d) · Presión, líquido y vapor: las leyes

<div class="enun" markdown="1">
Se tiene una disolución formada por dos líquidos volátiles y miscibles (A y B). A una determinada temperatura, ¿qué relación hay entre la presión de vapor de la disolución, la proporción de los dos compuestos en la mezcla y la proporción de los dos compuestos en el vapor? Nombra las leyes implicadas.
</div>

**Lo que te preguntan:** en una mezcla de dos líquidos volátiles A y B, cómo se relacionan tres cosas: la presión de vapor, la composición del **líquido** y la composición del **vapor**. Y qué leyes son.

**Respuesta:** las unen **la ley de Raoult** (líquido → presión) y **la ley de Dalton** (presión → vapor).

**Explicado paso a paso.**
1. **Del líquido a la presión: Raoult.** Cada líquido aporta una presión proporcional a lo que hay de él **en el líquido** (x):

$$P_A = x_A\,P_A^0 \qquad P_B = x_B\,P_B^0$$

2. **La presión total: Dalton.** El vapor es una mezcla de gases y la presión total es la suma de las parciales: P_T = P_A + P_B.
3. **Del vapor: Dalton otra vez.** En una mezcla de gases, cada presión parcial es su fracción molar **en el gas** (y) por la total, así que

$$y_A = \dfrac{P_A}{P_T}$$

4. **La consecuencia importante:** x_A e y_A **no son iguales**. El componente más volátil (mayor P⁰) aporta más presión de la que le tocaría por su x, así que **el vapor es más rico en el más volátil** que el líquido. Por ejemplo, con x_A = 0,5, P_A⁰ = 100 y P_B⁰ = 40 mmHg sale y_A = 50/70 = 0,71.

##### T8-5.6 · La temperatura de ebullición de una mezcla de dos volátiles: 1ª conv., 20 ene. 2022 (ej. 1c); Segundo parcial, 22 dic. 2022 (ej. 1a); 2ª conv., 7 jul. 2023 (ej. 1d); 1ª conv., 11 ene. 2024 (ej. 1d)

<div class="enun" markdown="1">
2022: ¿Qué relación tienen la ley de Raoult y el punto de ebullición normal de una disolución en la que el soluto también es volátil? · 2022: ¿Qué relación hay entre la presión de vapor de una mezcla de dos líquidos volátiles y miscibles y la temperatura de ebullición de esa mezcla? · 2023: Mezcla ideal, A más volátil que B. Dibuja una gráfica de cómo cambiaría la presión de vapor de dicha disolución con la temperatura y cómo se podría determinar la temperatura de ebullición normal de una mezcla x_A = x_B = 0,5. · 2024: ¿Cómo se puede determinar la temperatura de ebullición de una disolución formada por dos compuestos volátiles a partir de las curvas de presión de vapor de los compuestos puros?
</div>

**Lo que te preguntan** (cuatro versiones): cómo se saca la temperatura de ebullición de una mezcla de dos líquidos volátiles a partir de sus presiones de vapor.

**Respuesta (diap. 15):** una mezcla hierve cuando **su presión de vapor total** (la de Raoult + Dalton) **llega a la presión de fuera** (1 atm para la Teb normal).

**Explicado paso a paso.**
1. **Por qué hierve a esa presión:** hervir es formar burbujas de vapor **dentro** del líquido. Una burbuja solo aguanta si el vapor de dentro empuja tanto como la atmósfera de fuera. Así que el líquido hierve a la temperatura en que su presión de vapor vale 1 atm.
2. **Las curvas de los puros:** dibujo P⁰ frente a T para A y para B. Las dos **suben** con la temperatura (más calor, más moléculas se escapan). La de A queda **por encima** porque A es más volátil. A llega a 1 atm antes (Teb de A más baja) y B después.
3. **La curva de la mezcla:** a cada temperatura, P = x_A·P_A⁰ + x_B·P_B⁰. Con x_A = x_B = 0,5 es **la media** de las dos curvas: queda **entre** ellas.
4. **La Teb de la mezcla:** el punto donde esa curva **corta la línea horizontal de 1 atm**. Como la curva está entre las de A y B, la Teb sale **entre la de A y la de B** (más cerca de la del que haya más).

(Es la figura «Hierve cuando su presión de vapor llega a 1 atm» del Paso 5 de este tipo.)

##### T8-5.7 · Destilación fraccionada: Primera conv., 12 feb. 2021 (ej. 1b); Segundo parcial, 19 dic. 2024 (ej. 1a); 1ª conv., 22 ene. 2026 (ej. 1b)

<div class="enun" markdown="1">
¿En qué consiste una destilación fraccionada? (2024: explícalo usando un diagrama T vs. x_A).
</div>

**Lo que te preguntan:** qué es la destilación fraccionada y (2024) explicarla con un diagrama T frente a x_A.

**Respuesta (diap. 16):** es una forma de **separar dos líquidos que están mezclados**, aprovechando que **al hervir, el vapor es más rico en el más volátil**. Se repite muchas veces evaporar y condensar hasta que el volátil sale casi puro.

**Cómo es el diagrama T–x:** en horizontal, la composición (x_A, A el volátil); en vertical, la temperatura. Hay dos curvas que van de la Teb de B (izquierda, arriba) a la de A (derecha, abajo):
- la **curva del líquido** (la de abajo): a qué temperatura empieza a hervir cada mezcla;
- la **curva del vapor** (la de arriba): qué composición tiene el vapor que sale a esa temperatura.

**Explicado momento a momento** (partiendo de una mezcla x₁):
1. **Caliento** la mezcla: subo en vertical desde x₁ hasta tocar la **curva del líquido**. A esa T empieza a hervir.
2. **El vapor que sale** tiene la composición de la **curva del vapor a esa misma T**: me muevo **en horizontal** hasta la curva del vapor. Queda **más a la derecha**: más rico en A.
3. **Condenso ese vapor** (lo enfrío y vuelve a ser líquido, con la misma composición): bajo en vertical.
4. **Lo vuelvo a hervir:** se repite el escalón y el vapor nuevo es todavía más rico en A.

Cada **escalón** es una evaporación + una condensación. La **columna de fraccionamiento** (un tubo con relleno encima del matraz) hace muchísimos escalones seguidos: el vapor sube, se condensa en el relleno, vuelve a evaporarse… Arriba sale **A casi puro** y abajo, en el matraz, se queda **B**.

#### Lo mismo, pero con un gas disuelto: solubilidad y ley de Henry (diap. 10-12)

En este tipo la **presión del vapor** de cada líquido era proporcional a **cuánto hay de él en el líquido** (Raoult). Con un **gas disuelto** en agua pasa algo parecido visto al revés: **cuánto gas hay disuelto** es proporcional a **la presión de ese gas encima del líquido** (Henry). Es la otra cara del mismo equilibrio líquido-gas, y cae mucho en teoría.

- **Saturada:** tiene el **máximo** de soluto que se puede disolver a esa temperatura. **No saturada:** tiene menos. **Sobresaturada:** tiene más del máximo; es **inestable** (un golpe o un cristalito y precipita lo que sobra).
- **Solubilidad** = la concentración de la disolución saturada. ⚠️ Aquí «solubilidad» es simplemente eso; el Kps es del Tema 11.

**Efecto de la temperatura (diap. 10-11)**

- **Sólidos iónicos:** casi siempre se disuelven **más** al calentar (curvas de solubilidad). No hay una regla fija con ΔHsol: las curvas se miden. Separar sustancias aprovechando que tienen solubilidades distintas es la **cristalización fraccionada**.
- **Gases en agua:** se disuelven **menos** al calentar. Por eso un refresco caliente pierde antes el gas y por eso el agua fría que se calienta suelta burbujas. (En disolventes orgánicos suele ser al revés.)

**¿Por qué el gas se va al calentar?** Una molécula de gas disuelta está «retenida» por el agua de alrededor. Al calentar, todas las moléculas se mueven más rápido y a la de gas le cuesta menos escaparse: se va. Lo del sólido es distinto: para disolverlo hay que **romper su cristal**, y eso es más fácil con más energía (más T).
- Un gas se disuelve **mucho más si reacciona** con el disolvente (CO₂ en agua, O₂ con la hemoglobina):

**Reacción** 4 O₂ (g) + Hb (ac) → Hb(O₂)₄ (ac)

**Efecto de la presión: ley de Henry (diap. 12)**

La presión **no afecta** a la solubilidad de sólidos y líquidos, pero **sí a la de los gases**:

$$C_{\text{gas}} = k \cdot P_{\text{gas}}$$

**La concentración del gas disuelto es proporcional a la presión de ese gas encima del líquido.** El doble de presión, el doble de gas disuelto.

**¿Por qué?** Lo que pasa en la superficie es un equilibrio: moléculas de gas que entran en el líquido y moléculas disueltas que salen. Si aprieto el gas (más presión), hay **más moléculas chocando** contra la superficie por segundo, entran más, y el líquido acaba con más gas disuelto. La k depende **del gas y de la temperatura** (por eso cada problema te la da). Y Henry solo vale si el gas **no reacciona** con el disolvente (pregunta T8-4.6).

**El ejemplo de siempre:** una botella de refresco cerrada tiene CO₂ a varias atm encima del líquido, así que lleva mucho CO₂ disuelto. Al abrirla, la presión de CO₂ cae a casi cero, el líquido tiene «demasiado» gas para esa presión y lo suelta en forma de burbujas.

[[IMG img/t8_T_henry.svg 100%]]

<div class="preg-aviso">🎓 <b>Preguntas de teoría de examen</b> · salen de lo que acabas de hacer</div>

##### T8-4.1 · Segundo parcial, 18 de enero de 2011 (ej. 2c); Convocatoria de febrero, 6 de febrero de 2012 (ej. 1b); 1ª convocatoria, 7 de febrero de 2014 (ej. 1a) · El refresco que burbujea al abrirlo

<div class="enun" markdown="1">
Un refresco solo empieza a formar burbujas y «perder gas» cuando se abre la botella por primera vez. (2012: ¿Por qué suelen dejar de burbujear pasado un tiempo cuando se vuelven a tapar?) (2014: ¿Qué ley se pone de manifiesto?)
</div>

**Lo que te preguntan:** por qué el refresco cerrado no burbujea, al abrirlo sí, y (2012) por qué deja de burbujear si lo vuelves a tapar. (2014) Qué ley es.

**Respuesta: la ley de Henry**, C = k·P: la cantidad de gas disuelto es proporcional a la presión de ese gas encima del líquido.

**Explicado momento a momento.**
1. **En la fábrica:** meten el refresco con **CO₂ a presión alta** encima y lo cierran. Como P(CO₂) es alta, en el líquido se disuelve **mucho CO₂** (C = k·P grande). Dentro de la botella cerrada está **en equilibrio**: entra tanto CO₂ al líquido como sale. Por eso **no burbujea**.
2. **Al abrir:** el CO₂ de encima se escapa al aire y su presión cae casi a cero (en el aire casi no hay CO₂). Ahora el líquido tiene **mucho más gas del que le corresponde** a esa presión tan baja. Lo que sobra sale en forma de **burbujas**.
3. **Al volver a tapar (2012):** el CO₂ que sigue saliendo ya no se escapa: se acumula en el hueco de arriba y **su presión va subiendo**. Cuando la presión de arriba llega al valor que corresponde a lo que queda disuelto, se alcanza **otra vez el equilibrio**: ya no sale más y deja de burbujear (eso sí, con menos gas que al principio: por eso está «más flojo»).

##### T8-4.2 · Segundo parcial, 13 de enero de 2015 (ej. 1c) · El minero y la Coca-Cola

<div class="enun" markdown="1">
Un minero que trabajaba a 260 m por debajo del nivel del mar se tomó una Coca-Cola antes de subir a la superficie. Cuando abrió la botella, esta no soltó ningún gas. Sin embargo, durante la subida no pudo dejar de eructar. ¿Por qué?
</div>

**Lo que te preguntan:** por qué al abrir la Coca-Cola a 260 m bajo tierra no salió gas, pero al subir el minero no paraba de eructar.

**Respuesta: la ley de Henry** (C = k·P): el CO₂ que se puede tener disuelto depende de la presión de fuera.

**Explicado momento a momento.**
1. **Abajo, en la mina:** a 260 m bajo el nivel del mar tienes **más aire encima** de ti, así que la presión del aire es **mayor** que en la superficie. Al abrir la botella, la presión de fuera era **parecida a la de dentro**: el líquido no tenía «gas de sobra» y no salió casi nada.
2. **Se la bebe:** el CO₂ disuelto se va a su estómago, todavía disuelto.
3. **Subiendo:** la presión de fuera (y la de su cuerpo) **va bajando**. Con menos presión, en el líquido cabe **menos CO₂** (C = k·P más pequeño). El CO₂ que sobra **se separa del líquido** dentro del estómago, igual que en el refresco al abrirlo en la superficie… y sale por donde puede: **eructos**.

##### T8-4.3 · Primera convocatoria, 12 de febrero de 2021 (ej. 1a) · Los buceadores

<div class="enun" markdown="1">
¿Cómo se explica que cuando los buceadores pasan tiempo sumergidos a gran profundidad tengan que subir lentamente a la superficie para eliminar el exceso de N₂ en sangre?
</div>

**Lo que te preguntan:** por qué un buceador que ha estado mucho tiempo en profundidad tiene que subir despacio.

**Respuesta: la ley de Henry** (C = k·P), con el N₂ del aire disuelto en la sangre.

**Explicado momento a momento.**
1. **En la superficie:** respira aire a 1 atm; en su sangre hay disuelto un poco de N₂ (el aire tiene un 78 % de N₂, y no lo usamos: se disuelve y ya está).
2. **En profundidad:** el agua de encima aprieta, y el aire que respira de la botella tiene que estar a esa presión, **mucho mayor** (unas 1 atm más por cada 10 m). Con más presión de N₂, en la sangre se disuelve **mucho más N₂**. Si pasa mucho tiempo, la sangre y los tejidos se «cargan» de N₂.
3. **Si sube rápido:** la presión baja de golpe. Ahora la sangre tiene **más N₂ del que le corresponde** y ese N₂ sale formando **burbujas dentro del cuerpo** (como al abrir un refresco de golpe). Las burbujas pueden tapar vasos sanguíneos: es la **enfermedad por descompresión**.
4. **Si sube despacio:** la presión baja poco a poco y el N₂ que sobra tiene tiempo de volver a los pulmones con la sangre y **salir al respirar**, sin formar burbujas.

##### T8-4.4 · 1ª convocatoria, 1 de febrero de 2017 (ej. 1b) · Cubitos blancos y cubitos transparentes

<div class="enun" markdown="1">
Los cubitos de hielo suelen ser blancos debido a las burbujas formadas por el aire que estaba disuelto en el agua. Sin embargo, si se hierve el agua inmediatamente antes de congelarla, los cubitos de hielo resultantes son transparentes. ¿Por qué?
</div>

**Lo que te preguntan:** por qué los cubitos normales salen blancos y, si hierves el agua antes de congelarla, salen transparentes.

**Respuesta:** porque los gases se disuelven **peor en caliente** (diap. 11). Al hervir, el aire disuelto se va; sin aire, no hay burbujas en el hielo.

**Explicado momento a momento.**
1. **Agua del grifo:** lleva **aire disuelto** (O₂ y N₂) que no se ve.
2. **Al congelarla:** el hielo que se forma es **agua pura**: el aire no cabe en el cristal. Ese aire se va quedando atrapado entre el hielo en forma de **burbujas diminutas**. Las burbujas desvían la luz y el cubito se ve **blanco**, sobre todo en el centro (que es lo último en congelarse y donde se acumula el aire).
3. **Si antes la hiervo:** al calentar, el aire disuelto **se escapa** (a más temperatura, menos gas disuelto). El agua hervida casi no tiene aire.
4. **Si la congelo enseguida** (antes de que vuelva a disolverse aire del ambiente): no hay aire que formar burbujas → hielo **transparente**.

##### T8-4.5 · Segundo parcial, 21 de diciembre de 2023 (ej. 1c) · Burbujas en el vaso de agua fría

<div class="enun" markdown="1">
Cuando alguien se deja un vaso o una botella de agua fría a temperatura ambiente, al cabo de un tiempo suelen aparecer burbujas de aire en las paredes. Explica este fenómeno.
</div>

**Lo que te preguntan:** por qué en un vaso de agua fría que dejas en la mesa aparecen burbujitas en las paredes.

**Respuesta:** porque el aire se disuelve **mejor en agua fría que en templada**. Al calentarse, el agua ya no puede tener disuelto todo ese aire, y el que sobra sale en burbujas.

**Explicado momento a momento.**
1. **El agua fría** (de la nevera) tiene disuelto **bastante aire**: en frío los gases se disuelven más.
2. **La dejas en la mesa:** se va calentando hasta la temperatura de la habitación. A esa temperatura la **solubilidad del aire es menor**.
3. **El aire que sobra** tiene que salir de la disolución. Para salir forma burbujas, y las burbujas «nacen» más fácilmente **pegadas a las paredes**, en las pequeñas rayitas e irregularidades del vidrio, que en medio del líquido. Por eso las ves en las paredes y no flotando.

Es lo mismo que la pregunta de los cubitos, pero sin llegar a hervir.

##### T8-4.6 · 1ª convocatoria, 5 de febrero de 2018 (ej. 1a) · Henry no sirve con CO₂ en NaOH

<div class="enun" markdown="1">
¿Por qué la ley de Henry no funciona para calcular la cantidad de CO₂ disuelto en una disolución de NaOH?
</div>

**Lo que te preguntan:** por qué no puedes usar la ley de Henry para calcular cuánto CO₂ se disuelve en una disolución de NaOH.

**Respuesta:** porque Henry solo vale para un gas que **se disuelve sin reaccionar**, y el CO₂ **reacciona** con el NaOH.

**Explicado paso a paso.**
1. **Lo que dice Henry:** C = k·P. El gas entra en el líquido y sale de él hasta un equilibrio, y la cantidad disuelta depende solo de la presión. Pero eso supone que el gas **se queda como gas disuelto** (CO₂ suelto entre las moléculas de agua).
2. **Lo que pasa con NaOH:** el CO₂ es un óxido **ácido** y el NaOH es una **base**. En cuanto el CO₂ entra, reacciona con los OH⁻ y se convierte en **carbonato**:

**Reacción** CO₂ + 2 OH⁻ → CO₃²⁻ + H₂O

3. **Consecuencia:** el CO₂ que reacciona **desaparece como CO₂**. El líquido sigue «teniendo hueco» para más CO₂ disuelto, así que sigue entrando, y entrando… mientras quede NaOH. Se disuelve **muchísimo más** de lo que diría C = k·P. Es lo que dice la diapositiva 11: la solubilidad **aumenta mucho si el gas reacciona** con el disolvente (como el O₂ con la hemoglobina).

<div class="newpage"></div>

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

#### Paso 5 · Lo que dicen las diapositivas 6-8 y 14: disolver en tres pasos

Para que A se disuelva en B pasan tres cosas (diap. 6):
1. **Separar las moléculas del disolvente** para hacer hueco: cuesta energía (ΔHa > 0).
2. **Separar las moléculas del soluto**: cuesta energía (ΔHb > 0).
3. **Juntar soluto y disolvente**: se atraen y se libera energía (ΔHc < 0).

$$\Delta H_{sol} = \Delta H_a + \Delta H_b + \Delta H_c$$

[[IMG img/t8_T_dHsol.svg 100%]]

Dos palabras que salen en **todas** las preguntas de teoría:
- **Cohesión:** lo que se atraen las moléculas **iguales** entre sí (A con A, B con B). Es lo que hay que romper en los pasos 1 y 2.
- **Adhesión:** lo que se atraen las moléculas **distintas** (A con B). Es lo que se gana en el paso 3.

**Analogía:** una fiesta con dos grupos de amigos. Para mezclarlos tienes que separar a cada grupo (cuesta) y luego se juntan entre ellos. Si se caen mejor mezclados que antes, la fiesta «libera energía» (ΔHsol < 0). Si se llevaban mejor por separado, cuesta (ΔHsol > 0).

| Caso | Fuerzas | ΔHsol | Ejemplo (diap. 7-8) |
|---|---|---|---|
| **Ideal** | cohesión ≈ adhesión | ≈ 0 | benceno–tolueno |
| No ideal | **adhesión > cohesión** | **< 0** (exotérmica) | acetona–cloroformo |
| No ideal | cohesión algo mayor | **> 0** (endotérmica); se disuelve porque **aumenta la entropía** (el desorden) | disulfuro de carbono–acetona |
| No se mezclan | cohesión **mucho** mayor | **≫ 0**; la entropía no compensa | octano–agua (dos capas) |

**Cómo leer la tabla (el balance de energía):** los pasos 1 y 2 son lo que **pagas**; el paso 3 es lo que **cobras**. Si cobras más de lo que pagas, sobra energía y sale en forma de calor: la mezcla **se calienta** (ΔHsol < 0). Si pagas más, la mezcla **se enfría** (ΔHsol > 0), y aun así puede disolverse porque mezclado hay **mucho más desorden**.

**¿Qué es eso de la entropía?** Piensa en una baraja ordenada por palos: solo hay una forma de tenerla así, pero hay muchísimas formas de tenerla mezclada. La naturaleza tiende a lo que tiene más formas posibles, el **desorden**. Por eso dos líquidos parecidos se mezclan solos aunque no ganen energía (ΔHsol ≈ 0). Lo que no hace el desorden es pagar un ΔHsol **muy** grande: por eso el octano y el agua no se mezclan.

⚠️ **La regla rápida** (no viene así en las diapositivas, pero es lo mismo resumido): **«semejante disuelve a semejante».** Polar con polar (agua y alcohol) y apolar con apolar (benceno y tolueno, I₂ y CCl₄) se mezclan, porque la adhesión se parece a la cohesión. Polar con apolar (agua y octano) no, porque el agua tendría que romper sus puentes de hidrógeno sin recibir nada a cambio.

**Desviaciones (diap. 14)**

Raoult se cumple en disoluciones **ideales** (ΔHsol ≈ 0) y en las **muy diluidas** (x_soluto < 0,02). Si no:

| Lo que se mide | Las moléculas… | Fuerzas | ΔHsol |
|---|---|---|---|
| **P mayor** que Raoult (desviación **positiva**) | se escapan **más** de la mezcla: «están incómodas» | cohesión > adhesión | **> 0** |
| **P menor** que Raoult (desviación **negativa**) | se escapan **menos**: «están a gusto» mezcladas | adhesión > cohesión | **< 0** |

**Cómo pensarlo:** Raoult supone que una molécula de A está igual de cómoda rodeada de A que de B. Si en la mezcla **está más a gusto** (la atraen más), le cuesta más escapar: hay **menos vapor** del que dice Raoult y además, al mezclarlos, se ha soltado calor. Si **está peor**, escapa más: **más vapor**. Así se unen el apartado 3 (fuerzas y ΔHsol) con este (presión de vapor).

### Antes de los problemas: las herramientas de cálculo

No es química nueva: son las cuentas y los trucos que vas a necesitar para los problemas de este tipo.

**1. Lo mismo que el tipo E** para calcular la P ideal (fracciones molares y Raoult).

**2. Cohesión y adhesión** (diap. 6-8; Paso 5 de este tipo): **cohesión** = A con A o B con B; **adhesión** = A con B. Si al mezclarlos se atraen **más** que antes (adhesión fuerte), las moléculas se escapan **menos** y además se **desprende calor** (ΔHsol < 0).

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

- **«0,302 atm»**: P_T (presión total). Aquí en **atm** (da igual, todo en las mismas unidades).
- **«Calcula la fracción molar de A y B en el líquido y en el vapor … suponiendo un comportamiento ideal»**: primero **suponer ideal** y despejar x_A de P = x_A P_A⁰ + (1 − x_A) P_B⁰.
- **«Si la composición real … es x_A = 0,6»**: segunda parte: con la composición **de verdad**, calculo qué P daría si fuera ideal y la comparo con 0,302.
- **P_A⁰ = 0,102 atm, P_B⁰ = 0,485 atm**: B mucho más volátil.

**Datos:** P = 0,302 atm · P_A⁰ = 0,102 · P_B⁰ = 0,485 atm · x_A real = 0,6. **Me piden:** x y y suponiendo ideal; signo de ΔHsol.

**¿Qué pasa?** Dos partes:
1. Si fuera ideal, ¿qué composición daría 0,302 atm? → x_A = 0,478.
2. Pero la composición real es x_A = 0,6, que si fuera ideal daría **menos** presión (más del poco volátil A). Como mide **más**, se escapan más moléculas de lo que tocaría → desviación positiva.

**Lo que vamos a hacer:** Despejo x_A suponiendo ideal (①), saco y_A (②). Calculo la P ideal para x_A = 0,6 (③) y comparo (④).

[[PLAN
0,302 = x_A·0,102 + (1 − x_A)·0,485 --[① despejo]--> !x_A = 0,478 --[② y_A = x_A·P_A⁰ / P_T]--> !y_A = 0,161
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

<div class="preg-aviso">🎓 <b>Preguntas de teoría de examen</b> · salen de lo que acabas de hacer</div>

En el P8-20 y el P8-21 has visto con números que acetona y cloroformo dan **menos presión de vapor que la de Raoult** y que eso va con **ΔHsol < 0**: se atraen más mezclados (adhesión > cohesión). Estas preguntas son justo eso: **qué procesos pueden ser exotérmicos**, adhesión y cohesión, y el ejemplo de acetona y cloroformo (dibujo del Paso 5).

##### T8-3.1 · Segundo parcial, 18 de enero de 2011 (ej. 1a, test) · ¿Qué proceso puede ser exotérmico?

<div class="enun" markdown="1">
En una disolución, ¿qué proceso puede ser exotérmico? · La disociación del soluto · El aumento del desorden · La disociación del disolvente · La interacción entre soluto y disolvente
</div>

**Lo que te preguntan:** al disolver algo pasan varias cosas; ¿cuál de ellas puede **soltar** calor (exotérmica, ΔH < 0)?

**Respuesta: la interacción entre soluto y disolvente.**

**Explicado paso a paso.** Recuerda los tres pasos de la diapositiva 6 y mira cada opción:
- **«La disociación del soluto»:** es separar las partículas del soluto (paso 2). Para separar cosas que se atraen hay que **dar** energía: es endotérmico, nunca exotérmico.
- **«La disociación del disolvente»:** lo mismo, separar las moléculas del disolvente para hacer hueco (paso 1): **cuesta** energía.
- **«El aumento del desorden»:** es la **entropía**, no la entalpía. No es ni exotérmico ni endotérmico: es otra magnitud. Ayuda a que se disuelva, pero no suelta calor.
- **«La interacción entre soluto y disolvente»:** es el paso 3, cuando soluto y disolvente se juntan y se atraen. Cuando dos cosas que se atraen se acercan, **se libera** energía (como un imán que se pega a otro: no hay que empujarlo). Es la única que puede ser exotérmica.

**La regla para no fallar:** **separar cuesta, juntar libera.**

##### T8-3.2 · Segundo parcial, 14 de enero de 2014 (ej. 1d) · Adhesión, cohesión y ΔHsol

<div class="enun" markdown="1">
En la disolución de un soluto en un disolvente, ¿cómo afectan las fuerzas de adhesión y cohesión a la entalpía de disolución? ¿Qué posibles situaciones se pueden encontrar?
</div>

**Lo que te preguntan:** qué tienen que ver la cohesión y la adhesión con el calor que se suelta o se absorbe al disolver (ΔHsol), y qué casos hay.

**Respuesta:**

$$\Delta H_{sol} = \underbrace{\Delta H_a + \Delta H_b}_{\text{romper cohesión: }>0} + \underbrace{\Delta H_c}_{\text{formar adhesión: }<0}$$

**Explicado paso a paso.**
1. Para disolver tengo que **romper la cohesión**: separar las moléculas del disolvente entre sí (ΔHa) y las del soluto entre sí (ΔHb). Eso **cuesta** energía.
2. Luego se forma la **adhesión**: soluto y disolvente se atraen (ΔHc). Eso **libera** energía.
3. ΔHsol es el **balance**: lo que cobro con la adhesión menos lo que pago rompiendo la cohesión.

**Las cuatro situaciones** (diap. 7-8):
- **Cohesión ≈ adhesión → ΔHsol ≈ 0.** Lo que pago y lo que cobro son iguales: disolución **ideal**. Pasa cuando las moléculas son muy parecidas (benceno–tolueno). Se mezclan solo por el aumento de desorden.
- **Adhesión > cohesión → ΔHsol < 0** (exotérmica, la mezcla se calienta). Soluto y disolvente se atraen más que cada uno consigo mismo (acetona–cloroformo).
- **Cohesión algo mayor → ΔHsol > 0** (endotérmica, la mezcla se enfría). Pago un poco más de lo que cobro, pero **se disuelve igual** porque el aumento de desorden (entropía) lo compensa (CS₂–acetona).
- **Cohesión mucho mayor → ΔHsol ≫ 0.** Pago tanto que el desorden no lo compensa: **no se disuelven**, quedan dos capas (octano–agua).

##### T8-3.3 · Segundo parcial, 18 de enero de 2018 (ej. 1c) · ¿Más favorecida que una ideal?

<div class="enun" markdown="1">
¿Es posible encontrar una combinación de disolvente y soluto cuya disolución esté más favorecida que la de una disolución ideal?
</div>

**Lo que te preguntan:** una disolución ideal se forma «sin ayuda» de la energía (ΔHsol ≈ 0). ¿Puede haber alguna que se forme **con más facilidad** todavía?

**Respuesta: sí, cuando la adhesión es mayor que la cohesión (ΔHsol < 0).**

**Explicado paso a paso.** Para que algo se disuelva «con gusto» ayudan dos cosas:
1. **El desorden (entropía):** mezclado hay más desorden que separado. Esto ayuda **siempre**, también en la ideal.
2. **La energía (entalpía):** si al mezclar se suelta calor (ΔHsol < 0), la mezcla queda en un estado de **menos energía**, más estable.

En la **ideal** solo empuja el desorden (ΔHsol ≈ 0, la energía ni ayuda ni estorba). Si soluto y disolvente se atraen **más** entre ellos que consigo mismos (**adhesión > cohesión**), empujan **las dos cosas a la vez**: el desorden y la energía. Por eso esa disolución está **más favorecida** que la ideal.

**Ejemplo:** acetona y cloroformo (diap. 7). **Cómo se nota en el laboratorio:** al mezclarlos se calientan, y su presión de vapor sale **menor** que la de Raoult (las moléculas están tan a gusto mezcladas que se escapan menos al vapor).

##### T8-3.4 · Segundo parcial, 21 de diciembre de 2023 (ej. 1b) y 1ª convocatoria, 23 de enero de 2025 (ej. 1d) · Acetona y cloroformo: ΔHsol < 0

<div class="enun" markdown="1">
¿Por qué la entalpía de disolución de una mezcla de acetona y cloroformo es negativa? (2025: … y qué consecuencias tiene en la presión de vapor de la disolución respecto a la calculada por la ley de Raoult).
</div>

**Lo que te preguntan:** por qué al mezclar acetona y cloroformo se suelta calor (ΔHsol < 0) y (2025) qué le pasa a su presión de vapor.

**Respuesta:** porque en la mezcla aparece una atracción nueva que no tenía ninguno de los dos por separado: un **enlace de hidrógeno** entre el H del cloroformo y el O de la acetona. Eso hace que la **adhesión sea mayor que la cohesión**.

**Explicado paso a paso.**
1. **Acetona pura** (CH₃–CO–CH₃): es polar (el O del C=O es negativo), pero **no tiene H unidos a O, N o F**, así que entre moléculas de acetona **no hay enlaces de hidrógeno**: solo dipolo-dipolo y dispersión.
2. **Cloroformo puro** (CHCl₃): tampoco tiene enlaces de hidrógeno entre sus moléculas. Pero su H es **especial**: los tres Cl, muy electronegativos, le quitan electrones al C, y el C se los quita al H. Ese H queda **bastante positivo**.
3. **Al mezclarlos:** ese H positivo del cloroformo se pega al O negativo de la acetona. ⚠️ (El enlace de hidrógeno concreto no está en la diapositiva 7; es la explicación habitual.)

**Reacción** Cl₃C–H + O=C(CH₃)₂ → Cl₃C–H···O=C(CH₃)₂ (enlace de hidrógeno que solo existe en la mezcla)

4. **Balance:** rompo atracciones flojas (las de cada líquido puro) y formo una más fuerte (la de la mezcla) → cobro más de lo que pago → **ΔHsol < 0**.

**Consecuencia en la presión de vapor (2025):** una molécula de la mezcla está «enganchada» a otra de distinto tipo y le cuesta más escaparse que en su líquido puro. Se van menos moléculas al vapor, así que **la presión de vapor es menor que la que calcula Raoult** (desviación **negativa**).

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

<div class="preg-aviso">🎓 <b>Preguntas de teoría de examen</b> · salen de lo que acabas de hacer</div>

Con los cinco problemas de este tipo ya sabes leer una desviación: **por debajo de Raoult → se atraen más → ΔHsol < 0**; **por encima → se atraen menos → ΔHsol > 0**. Estas preguntas son las variantes que más caen, incluidos los **azeótropos** (las mezclas que se desvían tanto que no se pueden separar destilando).

##### T8-5.2 · Presión de vapor MENOR que la de Raoult: Segundo parcial 18 ene. 2011 (ej. 2b); Conv. diciembre, 10 dic. 2012 (ej. 1d); Primera conv., 4 feb. 2012 (ej. 1b); Tercera conv., 4 dic. 2017 (ej. 1c); 1ª conv., 22 ene. 2026 (ej. 1a)

<div class="enun" markdown="1">
2011: Se puede calcular la presión de vapor de cualquier mezcla de benceno y tolueno a partir de la fracción molar y de las presiones de vapor de ambos. Sin embargo, la de acetona y disulfuro de carbono da siempre valores más bajos que los teóricos. · 2012: ¿Cómo se explica que una mezcla de acetona y cloroformo tenga una presión de vapor menor que lo que predice la ley de Raoult? · 2012: ¿Cómo varía la presión de vapor de una disolución de dos líquidos volátiles si las interacciones entre moléculas de cada tipo son más intensas que entre moléculas iguales? · 2017: ¿Cómo cambia la presión de vapor respecto a una ideal si la entalpía de disolución es negativa? · 2026: Una mezcla de dos líquidos miscibles tiene una presión de vapor menor que la esperada según Raoult y Dalton. ¿Qué indica sobre la entalpía de disolución?
</div>

**Lo que te preguntan** (cinco versiones de la misma pregunta): por qué algunas mezclas tienen una presión de vapor **menor** que la de Raoult, y qué tiene que ver eso con las fuerzas y con ΔHsol.

**Respuesta:** presión de vapor menor que la de Raoult ⟺ **adhesión > cohesión** ⟺ **ΔHsol < 0**.

**Explicado paso a paso.**
1. **Qué supone Raoult:** que una molécula de A está **igual de cómoda** rodeada de moléculas de B que de las suyas (cohesión ≈ adhesión, ΔHsol ≈ 0). Entonces se escapa de la mezcla igual que de su líquido puro, solo que hay menos (x_A·P_A⁰). Eso pasa con **benceno–tolueno**, que son casi iguales: por eso con ellos Raoult funciona.
2. **Qué significa medir menos presión:** se escapan **menos** moléculas de las que dice Raoult. Si se escapan menos, es que en la mezcla **están más sujetas**: A y B se atraen **más** entre sí que cada uno consigo mismo → **adhesión > cohesión**.
3. **Y la energía:** si al mezclarlos se forman atracciones más fuertes que las que se rompen, sobra energía y sale como calor → **ΔHsol < 0** (la mezcla se calienta).

**Cada versión:**
- **2012 (acetona–cloroformo):** se forma un enlace de hidrógeno C–H···O=C que solo existe en la mezcla (ficha T8-3.4) → adhesión > cohesión → P menor.
- **2012 (interacciones entre moléculas distintas más intensas):** es justo adhesión > cohesión → **P menor que la de Raoult**; en la gráfica P–x la curva queda **por debajo** de la recta.
- **2017 y 2026:** van en los dos sentidos: si ΔHsol < 0, la P es menor que la ideal; y si la P es menor, ΔHsol < 0.

⚠️ **Ojo con 2011:** el enunciado dice que **acetona–CS₂** da **valores más bajos**, pero la diapositiva 8 pone CS₂–acetona como ejemplo de **ΔHsol > 0**, que daría valores **más altos**. En el examen contesta con el razonamiento: «más bajos → adhesión > cohesión → ΔHsol < 0».

##### T8-5.3 · Segundo parcial, 10 de enero de 2017 (ej. 1a) · CBr₄ en acetona: presión MAYOR que Raoult

<div class="enun" markdown="1">
Cuando se mide la presión de vapor de una disolución de CBr₄ en acetona (x_CBr₄ = 0,3) se obtiene una presión de vapor mayor que la predicha por la ley de Raoult. ¿Qué se puede deducir sobre las fuerzas intermoleculares y de la entalpía de disolución?
</div>

**Lo que te preguntan:** la mezcla de CBr₄ y acetona tiene una presión de vapor **mayor** que la de Raoult. ¿Qué dice eso de las fuerzas y de ΔHsol?

**Respuesta:** **cohesión > adhesión** y **ΔHsol > 0** (endotérmica). Es la **desviación positiva**, lo contrario de la ficha anterior.

**Explicado paso a paso.**
1. **Medir más presión** de la que dice Raoult quiere decir que se escapan **más** moléculas de las que tocaría.
2. Si se escapan más, es que en la mezcla **están peor** que en sus líquidos puros: A y B se atraen **menos** entre ellos que cada uno consigo mismo → **cohesión > adhesión**.
3. **Balance de energía:** rompo atracciones fuertes (las de cada líquido) y formo otras más flojas (las de la mezcla): pago más de lo que cobro → **ΔHsol > 0**. La mezcla se enfría al formarse.

**¿Tiene sentido con estas moléculas?** Sí. El **CBr₄** es **apolar** (es simétrico, como el CCl₄: los cuatro dipolos C–Br se anulan). La **acetona** es **polar**. Entre moléculas de acetona hay atracciones dipolo-dipolo; entre acetona y CBr₄ solo puede haber fuerzas más débiles. Al mezclarlos, las moléculas de acetona «pierden» a sus compañeras polares: están incómodas y se escapan más.

##### T8-5.4 · Segundo parcial, 13 de enero de 2015 (ej. 1b) y Segundo parcial, 11 de enero de 2016 (ej. 1d) · Metanol–agua y la gráfica con ΔHsol < 0

<div class="enun" markdown="1">
2015: Suponiendo una disolución ideal, ¿cómo varía la presión de vapor de una mezcla de metanol y agua en función de la concentración de las dos sustancias? Si la presión de vapor es menor que la calculada, ¿qué podemos deducir de las fuerzas intermoleculares? · 2016: Dibuja una gráfica que muestre la variación de la presión de vapor de una disolución formada por dos compuestos volátiles en función de la concentración, si se sabe que ΔHsol < 0.
</div>

**Lo que te preguntan:** (2015) cómo varía la presión de vapor de metanol–agua con la composición si fuera ideal, y qué significa que salga menor; (2016) dibujar P frente a la composición si ΔHsol < 0.

**Respuesta y explicación.**

**1. Si fuera ideal (Raoult + Dalton):**

$$P = x_{MeOH}\,P^0_{MeOH} + x_{agua}\,P^0_{agua}$$

En una gráfica con x_MeOH en el eje horizontal (de 0 a 1):
- la **presión parcial del metanol** es una recta que sale de **0** (no hay metanol) y llega a **P⁰ del metanol** (metanol puro);
- la del **agua** es una recta que baja desde **P⁰ del agua** hasta 0;
- la **total** es la suma: otra **recta** que va de P⁰ del agua a P⁰ del metanol. Como el metanol es más volátil, la recta **sube** hacia la derecha.

**2. Si sale menor que esa recta:** desviación **negativa** → las moléculas se escapan menos → están más sujetas en la mezcla → **adhesión > cohesión**. Aquí tiene una razón clara: el metanol (CH₃–OH) y el agua forman **enlaces de hidrógeno entre ellos** muy buenos. → ΔHsol < 0.

**3. La gráfica de 2016 (ΔHsol < 0):** dibuja la recta de Raoult (discontinua, de P⁰_B a P⁰_A) y, **por debajo** de ella, una curva que empieza y acaba en los mismos puntos (los líquidos puros siempre tienen su P⁰) pero se «hunde» en el medio. Es la curva verde de la figura del apartado 5.

##### T8-5.8 · Azeótropos: 1ª conv., 1 feb. 2017 (ej. 1a); 1ª conv., 5 feb. 2021 (ej. 1a); 2ª conv., 5 jul. 2024 (ej. 1e)

<div class="enun" markdown="1">
2017: ¿Por qué no se pueden separar dos líquidos por destilación si forman un azeótropo? Explícalo con una gráfica. · 2021: ¿Qué es un azeótropo? Pon un ejemplo. · 2024: ¿Qué es un azeótropo?
</div>

**Lo que te preguntan:** qué es un azeótropo, un ejemplo, y (2017) por qué no se pueden separar por destilación dos líquidos que lo forman.

**Respuesta (diap. 17):** un **azeótropo** es una mezcla de **composición concreta** que hierve **como si fuera un líquido puro**: el **vapor que sale tiene la misma composición que el líquido**. Ejemplo: **etanol–agua al 96 % en peso de etanol**.

**Explicado paso a paso.**
1. **Dónde aparece:** solo en disoluciones **no ideales**. En el diagrama T–x, las curvas del líquido y del vapor ya no van «limpias» de un puro al otro: tienen un **mínimo** (azeótropo de ebullición mínima, por desviación positiva) o un **máximo** (de ebullición máxima, por desviación negativa). En ese punto las dos curvas **se tocan**.
2. **Qué significa que se toquen:** que a esa composición líquido y vapor son **iguales**. Al hervir, el vapor no se enriquece en nada.
3. **Por qué no se puede separar (2017):** acuérdate de la destilación fraccionada: cada escalón te mueve hacia un lado. Con un azeótropo, los escalones te llevan **hacia el azeótropo**, y al llegar allí el vapor sale igual que el líquido: los escalones se hacen de tamaño cero. Te quedas **atascado** en esa composición y nunca llegas al líquido puro.
4. **El ejemplo:** por más que destiles una mezcla de agua y alcohol, no pasas del **96 %** de etanol. Por eso el alcohol de farmacia es de 96°. Para tener etanol puro hacen falta otros métodos.

En la gráfica: dibuja las dos curvas con un mínimo (o máximo) donde se tocan, y los escalones de destilación acabando justo en ese punto.

##### T8-5.9 · 1ª convocatoria, 5 de febrero de 2019 (ej. 1b) · Desviación positiva y temperatura de congelación

<div class="enun" markdown="1">
Si una disolución presenta una desviación positiva respecto a una disolución ideal, ¿su temperatura de congelación será mayor o menor que la esperada por la fórmula del descenso crioscópico?
</div>

**Lo que te preguntan:** si una disolución tiene **desviación positiva** (más presión de vapor que la de Raoult), ¿congela a una temperatura **mayor o menor** que la que sale con ΔTf = Kf·m?

**Respuesta: mayor.** Congela a una temperatura «menos baja» de lo esperado: el descenso crioscópico real es **más pequeño**.

⚠️ Esta pregunta junta dos apartados, y el razonamiento es mío, no está en las diapositivas.

**Explicado paso a paso.**
1. **De dónde sale el descenso crioscópico** (diap. 18): el soluto **baja la presión de vapor** del disolvente, y por eso cambian la Te y la Tf. Cuanto más baja la presión de vapor, **más baja la Tf**. La fórmula ΔTf = Kf·m supone que la bajada es la de Raoult (disolución ideal).
2. **Qué es la desviación positiva:** la presión de vapor es **mayor** que la de Raoult. O sea, el soluto la ha bajado **menos** de lo que la fórmula supone (las moléculas de disolvente se escapan más, porque están incómodas con el soluto: cohesión > adhesión).
3. **Consecuencia:** si la presión de vapor baja menos, **todos los efectos coligativos son más pequeños** → la Tf baja menos → la Tf real queda **por encima** de la calculada con Kf·m.

<div class="newpage"></div>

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

#### Lo que dice la diapositiva 21, con su dibujo

Si pones una disolución diluida y una concentrada en una campana cerrada, la **diluida tiene más presión de vapor**: se evapora más agua de ella y esa agua se condensa en la concentrada. El trasvase **para cuando las presiones de vapor se igualan**, o sea, cuando **las dos tienen la misma concentración** (misma fracción molar de soluto). Problema P8-25.

[[IMG img/t8_T_dosvasos.svg 92%]]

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

<div class="preg-aviso">🎓 <b>Pregunta de teoría de examen</b> · sale de lo que acabas de hacer</div>

En el P8-25 el agua pasa por el aire **del vaso más diluido al más concentrado**, porque la disolución más concentrada tiene **menos presión de vapor** y «atrapa» mejor el agua. La toalla mojada con agua de mar es lo mismo: la sal baja la presión de vapor y **se seca peor**.

##### T8-6.5 · Segundo parcial, 18 de enero de 2018 (ej. 1d) · La toalla en el mar o en la piscina

<div class="enun" markdown="1">
Se pone a secar una toalla que se ha caído al agua. Suponiendo que se puede realizar la prueba en exactamente las mismas condiciones, ¿cuándo tardaría más en secarse: si se cae al mar o a una piscina?
</div>

**Lo que te preguntan:** si una toalla se cae al mar o a una piscina, ¿cuál tarda más en secarse (en las mismas condiciones)?

**Respuesta: la del mar.**

**Explicado paso a paso.**
1. **Secarse = que el agua se evapore.** Y lo rápido que se evapora un líquido depende de su **presión de vapor**: cuanto mayor, más moléculas se escapan por segundo.
2. **La piscina** tiene agua casi pura: su presión de vapor es la del agua, P⁰.
3. **El mar** tiene **sales disueltas** (unos 35 g por litro). Las sales no se evaporan y **bajan la presión de vapor** del agua (Raoult: P = x_agua·P⁰, con x_agua < 1). Se escapan menos moléculas por segundo → se evapora **más despacio**.
4. **Y va a peor:** según se evapora el agua de la toalla del mar, la sal se queda en la tela y la disolución que queda está **cada vez más concentrada**: su presión de vapor baja todavía más. (Por eso la toalla del mar queda húmeda y acartonada mucho rato.)

<div class="newpage"></div>
