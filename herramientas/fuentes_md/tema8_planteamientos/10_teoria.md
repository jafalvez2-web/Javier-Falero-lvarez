## 1. Tipos de disoluciones (diap. 3)

Una **disolución** es una **mezcla homogénea**: la mires por donde la mires, es igual (misma composición y mismas propiedades en todos los puntos). Tiene dos partes:
- **Disolvente:** lo que hay **en mayor cantidad**. Decide el **estado** de la disolución (si el disolvente es agua líquida, la disolución es líquida).
- **Soluto(s):** lo demás, lo que está disuelto.

[[IMG img/t8_T_tipos.svg 92%]]

Hay disoluciones **gaseosas** (el aire, el gas natural), **líquidas** (vinagre, agua de mar) y **sólidas** (el latón, Cu + Zn). En este tema casi todo son **líquidas**, y casi siempre el disolvente es agua.

**Cómo distinguirlos cuando los dos son líquidos:** el disolvente es el que hay **más**. Un poco de alcohol en mucha agua: el disolvente es el agua. Si echas un poco de agua en mucho alcohol, el disolvente pasa a ser el alcohol. Y **«homogénea»** quiere decir que no ves partes: el soluto está repartido en moléculas o iones sueltos entre las del disolvente. Si se ven dos capas (aceite y agua), eso **no** es una disolución.

## 2. Concentración (diap. 4-5)

La **concentración** dice cuánto soluto hay en una cantidad de disolución o de disolvente. Las fórmulas están en la caja de herramientas. Lo que importa entender:

- **Porcentajes y ppm** son «gramos de soluto por cada tanto de disolución». Un 0,86 % en masa son 0,86 g de soluto en 100 g de disolución (no en 100 g de agua).
- **Fracción molar (x):** de cada 100 moléculas, cuántas son de una cosa. Es la que manda en **la presión de vapor** (Raoult).
- **Molaridad (M):** moles por **litro de disolución**. Se usa en **la presión osmótica**.
- **Molalidad (m):** moles por **kilo de disolvente**. Se usa en **ΔTe y ΔTf**. Como va con masas, **no cambia con la temperatura**.

**Truco:** en disoluciones acuosas **diluidas**, 1 L de disolución tiene casi 1 kg de agua, así que **M ≈ m**. Si no te dan la densidad, puedes usar esa aproximación (dilo en el examen). Si te dan la densidad, hay que hacer la cuenta (problemas P8-1 y P8-13).

**¿Por qué tantas unidades?** Porque cada propiedad «mira» una cosa distinta:
- La **presión de vapor** depende de **cuántas moléculas de cada tipo** hay en la superficie → cuenta moléculas → **fracción molar**.
- La **presión osmótica** es una presión en un **volumen** de disolución (como la de un gas, P = n·R·T/V) → **molaridad**.
- **ΔTe y ΔTf** se miden **calentando o enfriando**: el volumen cambia con la T, pero los kilos no → **molalidad**.

**Un mismo vaso en las cuatro unidades.** Disuelvo 5,85 g de NaCl (0,100 mol) en 100 g de agua (5,549 mol):

$$\%\ \text{masa} = \dfrac{5{,}85}{5{,}85 + 100}\cdot 100 = 5{,}53\ \% \qquad m = \dfrac{0{,}100\ \text{mol}}{0{,}100\ \text{kg}} = 1{,}00\ m \qquad x_{NaCl} = \dfrac{0{,}100}{0{,}100 + 5{,}549} = 0{,}0177$$

Para la **molaridad** me falta el volumen: con la densidad (si fuera 1,04 g/mL, los 105,85 g ocuparían 101,8 mL → M = 0,100/0,1018 = 0,982 M). Fíjate en que el % va sobre **la disolución entera** (105,85 g), y la molalidad, sobre **el agua sola** (100 g).

## 3. Interacciones en disolución (diap. 6-9)

### Disolver = 3 pasos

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

### Sales en agua (diap. 9)

El agua es un **dipolo**: el O es un poco negativo (δ−) y los H un poco positivos (δ+). Cuando echas una sal, las moléculas de agua rodean a cada ion: el **O mira a los cationes** y los **H miran a los aniones**. Es la **hidratación** (fuerzas **ion-dipolo**), y libera energía. Si esas fuerzas ganan a las que mantienen unido el cristal, la sal se disuelve. Para casi todas las sales solubles **ΔHsol > 0**: se disuelven por el **aumento de entropía**. Y en la disolución los iones **siguen hidratados**.

**Imagínatelo así:** el cristal de sal es una red de + y − muy agarrados. Las moléculas de agua llegan a la esquina del cristal, se pegan a un ion por el lado que le atrae y lo van «arrancando». Una vez fuera, el ion va siempre **con su escolta de agua** alrededor. Por eso al disolver sal no ves los iones: están rodeados y separados por moléculas de agua.

[[IMG img/t8_T_ionico.svg 92%]]

### Preguntas de teoría de examen · apartado 3

##### T8-3.1 · Segundo parcial, 18 de enero de 2011 (ej. 1a, test) · ¿Qué proceso puede ser exotérmico?

<div class="enun" markdown="1">
En una disolución, ¿qué proceso puede ser exotérmico? · La disociación del soluto · El aumento del desorden · La disociación del disolvente · La interacción entre soluto y disolvente
</div>

**Respuesta: la interacción entre soluto y disolvente.** Separar las moléculas del soluto o del disolvente **cuesta** energía (pasos 1 y 2, ΔH > 0). Lo único que **libera** energía es que soluto y disolvente se atraigan (paso 3, ΔHc < 0). El «aumento del desorden» es entropía, no entalpía.

##### T8-3.2 · Segundo parcial, 14 de enero de 2014 (ej. 1d) · Adhesión, cohesión y ΔHsol

<div class="enun" markdown="1">
En la disolución de un soluto en un disolvente, ¿cómo afectan las fuerzas de adhesión y cohesión a la entalpía de disolución? ¿Qué posibles situaciones se pueden encontrar?
</div>

**Respuesta:** ΔHsol = ΔHa + ΔHb + ΔHc. Romper la **cohesión** (soluto–soluto y disolvente–disolvente) cuesta energía; formar la **adhesión** (soluto–disolvente) la libera. Situaciones (diap. 7-8):
- **cohesión ≈ adhesión → ΔHsol ≈ 0**: disolución **ideal** (benceno–tolueno);
- **adhesión > cohesión → ΔHsol < 0**: exotérmica (acetona–cloroformo);
- **cohesión algo mayor → ΔHsol > 0**: endotérmica, pero se disuelve porque aumenta la entropía (CS₂–acetona);
- **cohesión mucho mayor → ΔHsol ≫ 0**: no se disuelve, dos fases (octano–agua).

##### T8-3.3 · Segundo parcial, 18 de enero de 2018 (ej. 1c) · ¿Más favorecida que una ideal?

<div class="enun" markdown="1">
¿Es posible encontrar una combinación de disolvente y soluto cuya disolución esté más favorecida que la de una disolución ideal?
</div>

**Respuesta: sí.** En una ideal ΔHsol ≈ 0 y se disuelve solo por la entropía. Si las fuerzas de **adhesión son mayores que las de cohesión**, ΔHsol < 0: además de la entropía, **la energía también favorece** la mezcla. Ejemplo: acetona–cloroformo (diap. 7). Se nota en que su presión de vapor es **menor** que la de Raoult (las moléculas «no quieren» irse de la mezcla).

##### T8-3.4 · Segundo parcial, 21 de diciembre de 2023 (ej. 1b) y 1ª convocatoria, 23 de enero de 2025 (ej. 1d) · Acetona y cloroformo: ΔHsol < 0

<div class="enun" markdown="1">
¿Por qué la entalpía de disolución de una mezcla de acetona y cloroformo es negativa? (2025: … y qué consecuencias tiene en la presión de vapor de la disolución respecto a la calculada por la ley de Raoult).
</div>

**Respuesta:** la acetona pura (CH₃–CO–CH₃) y el cloroformo puro (CHCl₃) solo tienen fuerzas dipolo-dipolo y de dispersión. Pero **mezclados** forman **enlaces de hidrógeno**: el H del CHCl₃ (muy positivo, porque los tres Cl le quitan densidad electrónica) se une al O del C=O de la acetona. ⚠️ (El enlace de hidrógeno concreto no está en la diapositiva 7; es la explicación habitual.)

**Reacción** Cl₃C–H + O=C(CH₃)₂ → Cl₃C–H···O=C(CH₃)₂ (enlace de hidrógeno que solo existe en la mezcla)

Así la **adhesión es mayor que la cohesión** → ΔHsol < 0. **Consecuencia:** las moléculas están más «sujetas» en la mezcla que en los líquidos puros, se escapan menos al vapor y **la presión de vapor es menor que la de Raoult** (desviación negativa).

## 4. Solubilidad (diap. 10-12)

- **Saturada:** tiene el **máximo** de soluto que se puede disolver a esa temperatura. **No saturada:** tiene menos. **Sobresaturada:** tiene más del máximo; es **inestable** (un golpe o un cristalito y precipita lo que sobra).
- **Solubilidad** = la concentración de la disolución saturada. ⚠️ Aquí «solubilidad» es simplemente eso; el Kps es del Tema 11.

### Efecto de la temperatura (diap. 10-11)

- **Sólidos iónicos:** casi siempre se disuelven **más** al calentar (curvas de solubilidad). No hay una regla fija con ΔHsol: las curvas se miden. Separar sustancias aprovechando que tienen solubilidades distintas es la **cristalización fraccionada**.
- **Gases en agua:** se disuelven **menos** al calentar. Por eso un refresco caliente pierde antes el gas y por eso el agua fría que se calienta suelta burbujas. (En disolventes orgánicos suele ser al revés.)

**¿Por qué el gas se va al calentar?** Una molécula de gas disuelta está «retenida» por el agua de alrededor. Al calentar, todas las moléculas se mueven más rápido y a la de gas le cuesta menos escaparse: se va. Lo del sólido es distinto: para disolverlo hay que **romper su cristal**, y eso es más fácil con más energía (más T).
- Un gas se disuelve **mucho más si reacciona** con el disolvente (CO₂ en agua, O₂ con la hemoglobina):

**Reacción** 4 O₂ (g) + Hb (ac) → Hb(O₂)₄ (ac)

### Efecto de la presión: ley de Henry (diap. 12)

La presión **no afecta** a la solubilidad de sólidos y líquidos, pero **sí a la de los gases**:

$$C_{\text{gas}} = k \cdot P_{\text{gas}}$$

**La concentración del gas disuelto es proporcional a la presión de ese gas encima del líquido.** El doble de presión, el doble de gas disuelto.

**¿Por qué?** Lo que pasa en la superficie es un equilibrio: moléculas de gas que entran en el líquido y moléculas disueltas que salen. Si aprieto el gas (más presión), hay **más moléculas chocando** contra la superficie por segundo, entran más, y el líquido acaba con más gas disuelto. La k depende **del gas y de la temperatura** (por eso cada problema te la da). Y Henry solo vale si el gas **no reacciona** con el disolvente (pregunta T8-4.6).

**El ejemplo de siempre:** una botella de refresco cerrada tiene CO₂ a varias atm encima del líquido, así que lleva mucho CO₂ disuelto. Al abrirla, la presión de CO₂ cae a casi cero, el líquido tiene «demasiado» gas para esa presión y lo suelta en forma de burbujas.

[[IMG img/t8_T_henry.svg 100%]]

### Preguntas de teoría de examen · apartado 4

##### T8-4.1 · Segundo parcial, 18 de enero de 2011 (ej. 2c); Convocatoria de febrero, 6 de febrero de 2012 (ej. 1b); 1ª convocatoria, 7 de febrero de 2014 (ej. 1a) · El refresco que burbujea al abrirlo

<div class="enun" markdown="1">
Un refresco solo empieza a formar burbujas y «perder gas» cuando se abre la botella por primera vez. (2012: ¿Por qué suelen dejar de burbujear pasado un tiempo cuando se vuelven a tapar?) (2014: ¿Qué ley se pone de manifiesto?)
</div>

**Respuesta: ley de Henry**, C = k·P. La botella se llena con **CO₂ a presión alta**, así que en el líquido hay **mucho CO₂ disuelto**. Al **abrir**, el CO₂ de encima se escapa y su presión baja hasta la del aire (casi nada de CO₂). Ahora el líquido tiene **más gas del que le corresponde** a esa presión: lo que sobra sale en **burbujas**. Al **volver a tapar**, el gas que sale se queda en el hueco de arriba, su presión sube y llega un momento en que **se alcanza otra vez el equilibrio**: ya no sale más (deja de burbujear).

##### T8-4.2 · Segundo parcial, 13 de enero de 2015 (ej. 1c) · El minero y la Coca-Cola

<div class="enun" markdown="1">
Un minero que trabajaba a 260 m por debajo del nivel del mar se tomó una Coca-Cola antes de subir a la superficie. Cuando abrió la botella, esta no soltó ningún gas. Sin embargo, durante la subida no pudo dejar de eructar. ¿Por qué?
</div>

**Respuesta: ley de Henry.** A 260 m bajo el nivel del mar la **presión del aire es mayor**, así que al abrir la botella la presión de fuera era parecida a la de dentro: el CO₂ seguía «cómodo» disuelto y no salió. Se lo bebió con todo ese CO₂ disuelto. Al **subir**, la presión exterior **baja**, la solubilidad del CO₂ baja (C = k·P) y el gas que sobra **sale del líquido en su estómago**: eructos.

##### T8-4.3 · Primera convocatoria, 12 de febrero de 2021 (ej. 1a) · Los buceadores

<div class="enun" markdown="1">
¿Cómo se explica que cuando los buceadores pasan tiempo sumergidos a gran profundidad tengan que subir lentamente a la superficie para eliminar el exceso de N₂ en sangre?
</div>

**Respuesta: ley de Henry.** En profundidad respiran aire a **presión alta** (la del agua de encima), y en su sangre se disuelve **mucho más N₂** (C = k·P). Si suben rápido, la presión baja de golpe y el N₂ que sobra **sale de la sangre formando burbujas** (como al abrir un refresco), que pueden tapar vasos (enfermedad descompresiva). Subiendo despacio, el N₂ sobrante tiene tiempo de irse **poco a poco por los pulmones**.

##### T8-4.4 · 1ª convocatoria, 1 de febrero de 2017 (ej. 1b) · Cubitos blancos y cubitos transparentes

<div class="enun" markdown="1">
Los cubitos de hielo suelen ser blancos debido a las burbujas formadas por el aire que estaba disuelto en el agua. Sin embargo, si se hierve el agua inmediatamente antes de congelarla, los cubitos de hielo resultantes son transparentes. ¿Por qué?
</div>

**Respuesta:** la solubilidad de un gas en agua **disminuye al subir la temperatura** (diap. 11). Al **hervir**, casi todo el aire disuelto se va. Si la congelas enseguida (antes de que vuelva a disolverse aire), no hay gas que forme burbujas y el hielo sale **transparente**.

##### T8-4.5 · Segundo parcial, 21 de diciembre de 2023 (ej. 1c) · Burbujas en el vaso de agua fría

<div class="enun" markdown="1">
Cuando alguien se deja un vaso o una botella de agua fría a temperatura ambiente, al cabo de un tiempo suelen aparecer burbujas de aire en las paredes. Explica este fenómeno.
</div>

**Respuesta:** el agua **fría** tiene disuelto bastante aire (los gases se disuelven más en frío). Al **calentarse** hasta la temperatura ambiente, la solubilidad del aire **baja** y el aire que sobra sale de la disolución. Se queda pegado en las paredes porque ahí (en las pequeñas irregularidades del vidrio) es donde le resulta más fácil formar burbujas.

##### T8-4.6 · 1ª convocatoria, 5 de febrero de 2018 (ej. 1a) · Henry no sirve con CO₂ en NaOH

<div class="enun" markdown="1">
¿Por qué la ley de Henry no funciona para calcular la cantidad de CO₂ disuelto en una disolución de NaOH?
</div>

**Respuesta:** la ley de Henry vale para un gas que **solo se disuelve**, sin reaccionar. El CO₂ es un **ácido** y el NaOH una **base**: el CO₂ **reacciona** y se convierte en carbonato. Ese CO₂ ya no está como gas disuelto, así que el líquido sigue «admitiendo» más y **se disuelve muchísimo más** de lo que dice Henry (diap. 11: «la solubilidad aumenta si el gas reacciona con el disolvente»).

**Reacción** CO₂ + 2 OH⁻ → CO₃²⁻ + H₂O

## 5. Disolución ideal y desviaciones (diap. 13-17)

### Presión de vapor

Si pones un líquido en un recipiente cerrado, algunas moléculas se escapan al gas y otras vuelven al líquido. Llega un momento en que **se escapan tantas como vuelven**: es un **equilibrio dinámico**. La presión que hace ese vapor es la **presión de vapor (P⁰)**. Depende **solo del líquido y de la temperatura** (más caliente → más moléculas escapan → más P⁰). Un líquido con P⁰ alta es **volátil** (se evapora fácil, hierve a T baja).

**Ojo, no depende de cuánto líquido haya:** un vaso o una piscina de agua a 25 °C tienen la misma P⁰. Más líquido tiene más superficie para escaparse, pero también más superficie para volver: se compensa. Lo que sí la cambia es **qué** líquido es (cuánto se atraen sus moléculas: las que se atraen poco escapan fácil, como la acetona) y **la temperatura**.

### Ley de Raoult y ley de Dalton (diap. 13)

En una mezcla, cada componente solo «ocupa» una parte de la superficie del líquido, así que solo puede escaparse en esa proporción:

$$P_A = x_A \cdot P_A^0 \qquad P_B = x_B \cdot P_B^0 \qquad P_T = P_A + P_B \ (\text{Dalton})$$

- Si el soluto **no es volátil** (sal, azúcar), solo cuenta el disolvente: P = x_disolvente · P⁰. Como x_disolvente < 1, **la presión de vapor baja**. Ese descenso es el origen de todas las propiedades coligativas (apartado 6).
- La composición del **vapor** no es la del líquido: y_A = P_A / P_T. **El vapor siempre es más rico en el componente más volátil.**

**Un ejemplo con números.** Mezcla con la mitad de moléculas de cada uno (x_A = x_B = 0,5), P_A⁰ = 100 mmHg y P_B⁰ = 40 mmHg:

$$P_A = 0{,}5\cdot 100 = 50 \qquad P_B = 0{,}5\cdot 40 = 20 \qquad P_T = 70\ \text{mmHg} \qquad y_A = \dfrac{50}{70} = 0{,}71$$

En el líquido hay un 50 % de A, pero en el vapor hay un **71 %**: A, que es el más volátil, «se escapa mejor». Esta idea es la base de la destilación.

[[IMG img/t8_T_raoult.svg 100%]]

### Desviaciones (diap. 14)

Raoult se cumple en disoluciones **ideales** (ΔHsol ≈ 0) y en las **muy diluidas** (x_soluto < 0,02). Si no:

| Lo que se mide | Las moléculas… | Fuerzas | ΔHsol |
|---|---|---|---|
| **P mayor** que Raoult (desviación **positiva**) | se escapan **más** de la mezcla: «están incómodas» | cohesión > adhesión | **> 0** |
| **P menor** que Raoult (desviación **negativa**) | se escapan **menos**: «están a gusto» mezcladas | adhesión > cohesión | **< 0** |

**Cómo pensarlo:** Raoult supone que una molécula de A está igual de cómoda rodeada de A que de B. Si en la mezcla **está más a gusto** (la atraen más), le cuesta más escapar: hay **menos vapor** del que dice Raoult y además, al mezclarlos, se ha soltado calor. Si **está peor**, escapa más: **más vapor**. Así se unen el apartado 3 (fuerzas y ΔHsol) con este (presión de vapor).

### Temperatura de ebullición de una mezcla (diap. 15)

Un líquido **hierve cuando su presión de vapor llega a la presión de fuera** (1 atm para la temperatura de ebullición normal). Para una mezcla ideal de A y B: a cada temperatura calculo P = x_A·P_A⁰ + x_B·P_B⁰ con las P⁰ de esa temperatura, y busco **a qué temperatura esa suma vale 1 atm**. Siempre sale **entre las Teb de los dos puros**.

**¿Por qué hierve cuando P vapor = P de fuera?** Hervir es que se formen **burbujas de vapor dentro del líquido**. Una burbuja solo puede existir si el vapor de dentro empuja tanto como la atmósfera que aprieta desde fuera; si empuja menos, la burbuja se aplasta. Por eso en la montaña (menos presión fuera) el agua hierve a menos de 100 °C, y en la olla a presión, a más.

[[IMG img/t8_T_teb.svg 100%]]

### Destilación fraccionada y azeótropos (diap. 16-17)

Al hervir una mezcla, **el vapor sale más rico en el componente más volátil** y en el líquido se queda más del menos volátil. Si condensas ese vapor y lo vuelves a hervir, el nuevo vapor es todavía más rico… Repitiendo muchas veces (eso hace la **columna de fraccionamiento**), separas los dos líquidos: **destilación fraccionada**.

Si la disolución **no es ideal**, el diagrama puede tener un **máximo o un mínimo**: el **azeótropo**. En ese punto **el vapor tiene la misma composición que el líquido**, así que destilar no cambia nada: **no se puede pasar de ahí**. Ejemplo: **etanol–agua, azeótropo al 96 %** en peso de etanol (por eso el alcohol de farmacia es del 96 %).

[[IMG img/t8_T_destil.svg 100%]]

### Preguntas de teoría de examen · apartado 5

##### T8-5.1 · Convocatoria de febrero, 3 de febrero de 2011 (ej. 1b) y Convocatoria de diciembre, 5 de diciembre de 2011 (ej. 1d), test · Evaporación de una mezcla

<div class="enun" markdown="1">
¿Cuál de los siguientes enunciados sobre la evaporación de una mezcla de dos líquidos es falso (2011 feb.) / verdadero (2011 dic.)? · En el líquido disminuye la proporción del componente de mayor (o menor) presión de vapor · En el vapor disminuye la proporción del componente de menor temperatura de ebullición · En el líquido aumenta la proporción del componente de mayor (o menor) temperatura de ebullición · En el vapor aumenta la proporción del componente de mayor presión de vapor
</div>

**La idea para no fallar:** el más volátil = **mayor presión de vapor = menor temperatura de ebullición**. Ese se va al **vapor** (en el vapor **aumenta**) y en el **líquido** queda **menos** de él (y más del otro).

- **Febrero:** el falso es «en el vapor **disminuye** la proporción del componente de **menor** temperatura de ebullición» (el de menor Teb es el volátil: en el vapor **aumenta**).
- **Diciembre:** el verdadero es «en el vapor **aumenta** la proporción del componente de **mayor presión de vapor**» (los otros tres los marca el profesor como F).

##### T8-5.2 · Presión de vapor MENOR que la de Raoult: Segundo parcial 18 ene. 2011 (ej. 2b); Conv. diciembre, 10 dic. 2012 (ej. 1d); Primera conv., 4 feb. 2012 (ej. 1b); Tercera conv., 4 dic. 2017 (ej. 1c); 1ª conv., 22 ene. 2026 (ej. 1a)

<div class="enun" markdown="1">
2011: Se puede calcular la presión de vapor de cualquier mezcla de benceno y tolueno a partir de la fracción molar y de las presiones de vapor de ambos. Sin embargo, la de acetona y disulfuro de carbono da siempre valores más bajos que los teóricos. · 2012: ¿Cómo se explica que una mezcla de acetona y cloroformo tenga una presión de vapor menor que lo que predice la ley de Raoult? · 2012: ¿Cómo varía la presión de vapor de una disolución de dos líquidos volátiles si las interacciones entre moléculas de cada tipo son más intensas que entre moléculas iguales? · 2017: ¿Cómo cambia la presión de vapor respecto a una ideal si la entalpía de disolución es negativa? · 2026: Una mezcla de dos líquidos miscibles tiene una presión de vapor menor que la esperada según Raoult y Dalton. ¿Qué indica sobre la entalpía de disolución?
</div>

**Respuesta (la misma idea para todas):**
- **Benceno–tolueno** es una disolución **ideal**: moléculas muy parecidas, cohesión ≈ adhesión, ΔHsol ≈ 0. Por eso Raoult funciona.
- Si **la presión de vapor es menor** que la de Raoult (desviación **negativa**): las moléculas se escapan **menos** de la mezcla que de los líquidos puros. Eso quiere decir que **en la mezcla se atraen más** → **adhesión > cohesión** → al mezclarlos se libera energía → **ΔHsol < 0**.
- Y al revés (2017): si ΔHsol < 0, la presión de vapor **es menor** que la ideal.
- 2012 «interacciones entre moléculas **de distinto** tipo más intensas»: adhesión > cohesión → **P menor que la de Raoult**; la curva P–x queda **por debajo** de la recta.
- Acetona–cloroformo: enlace de hidrógeno C–H···O=C solo en la mezcla (ficha T8-3.4).

⚠️ **Ojo con 2011:** el enunciado dice que **acetona–CS₂** da **valores más bajos**, pero la diapositiva 8 pone CS₂–acetona como ejemplo de **ΔHsol > 0**, que daría valores **más altos**. En el examen contesta con el razonamiento: «más bajos → adhesión > cohesión → ΔHsol < 0».

##### T8-5.3 · Segundo parcial, 10 de enero de 2017 (ej. 1a) · CBr₄ en acetona: presión MAYOR que Raoult

<div class="enun" markdown="1">
Cuando se mide la presión de vapor de una disolución de CBr₄ en acetona (x_CBr₄ = 0,3) se obtiene una presión de vapor mayor que la predicha por la ley de Raoult. ¿Qué se puede deducir sobre las fuerzas intermoleculares y de la entalpía de disolución?
</div>

**Respuesta:** presión **mayor** → las moléculas se escapan **más** de la mezcla → **están peor mezcladas que solas** → **cohesión > adhesión** → romper las fuerzas de cada líquido cuesta más de lo que se gana al mezclarlos → **ΔHsol > 0** (endotérmica). Tiene sentido: el CBr₄ es **apolar** y la acetona **polar**; entre ellos solo hay fuerzas débiles, peores que las dipolo-dipolo acetona–acetona.

##### T8-5.4 · Segundo parcial, 13 de enero de 2015 (ej. 1b) y Segundo parcial, 11 de enero de 2016 (ej. 1d) · Metanol–agua y la gráfica con ΔHsol < 0

<div class="enun" markdown="1">
2015: Suponiendo una disolución ideal, ¿cómo varía la presión de vapor de una mezcla de metanol y agua en función de la concentración de las dos sustancias? Si la presión de vapor es menor que la calculada, ¿qué podemos deducir de las fuerzas intermoleculares? · 2016: Dibuja una gráfica que muestre la variación de la presión de vapor de una disolución formada por dos compuestos volátiles en función de la concentración, si se sabe que ΔHsol < 0.
</div>

**Respuesta:**
- **Ideal:** P = x_MeOH·P⁰_MeOH + x_agua·P⁰_agua. Es una **recta** entre P⁰ del agua (x_MeOH = 0) y P⁰ del metanol (x_MeOH = 1). Cada presión parcial es también una recta que sale de 0.
- **Si sale menor:** desviación negativa → **adhesión > cohesión** (los enlaces de hidrógeno metanol–agua son más fuertes que los de cada uno por separado) → ΔHsol < 0.
- **Gráfica con ΔHsol < 0:** la curva de P total queda **por debajo** de la recta de Raoult (como la verde de la figura del apartado 5).

##### T8-5.5 · 3ª convocatoria, 20 de octubre de 2023 (ej. 1d) · Presión, líquido y vapor: las leyes

<div class="enun" markdown="1">
Se tiene una disolución formada por dos líquidos volátiles y miscibles (A y B). A una determinada temperatura, ¿qué relación hay entre la presión de vapor de la disolución, la proporción de los dos compuestos en la mezcla y la proporción de los dos compuestos en el vapor? Nombra las leyes implicadas.
</div>

**Respuesta:**
- **Ley de Raoult:** cada componente aporta P_A = x_A·P_A⁰ (x en el **líquido**).
- **Ley de Dalton:** la presión total es la suma, P = P_A + P_B, y la fracción molar en el **vapor** es la parte que aporta cada uno: y_A = P_A/P.
- Consecuencia: **el vapor es más rico que el líquido en el componente más volátil** (el de mayor P⁰).

##### T8-5.6 · La temperatura de ebullición de una mezcla de dos volátiles: 1ª conv., 20 ene. 2022 (ej. 1c); Segundo parcial, 22 dic. 2022 (ej. 1a); 2ª conv., 7 jul. 2023 (ej. 1d); 1ª conv., 11 ene. 2024 (ej. 1d)

<div class="enun" markdown="1">
2022: ¿Qué relación tienen la ley de Raoult y el punto de ebullición normal de una disolución en la que el soluto también es volátil? · 2022: ¿Qué relación hay entre la presión de vapor de una mezcla de dos líquidos volátiles y miscibles y la temperatura de ebullición de esa mezcla? · 2023: Mezcla ideal, A más volátil que B. Dibuja una gráfica de cómo cambiaría la presión de vapor de dicha disolución con la temperatura y cómo se podría determinar la temperatura de ebullición normal de una mezcla x_A = x_B = 0,5. · 2024: ¿Cómo se puede determinar la temperatura de ebullición de una disolución formada por dos compuestos volátiles a partir de las curvas de presión de vapor de los compuestos puros?
</div>

**Respuesta (diap. 15):** un líquido **hierve cuando su presión de vapor iguala la presión exterior** (1 atm para la Teb normal). Para la mezcla:
1. Dibujo las curvas P⁰–T de A y de B puros (suben con la temperatura; la de A está por encima porque es más volátil).
2. A cada temperatura calculo con **Raoult + Dalton** P = x_A·P_A⁰ + x_B·P_B⁰. Con x_A = x_B = 0,5 es **la media** de las dos curvas: queda **entre** ellas.
3. Donde esa curva **corta la línea de 1 atm**, esa es la **temperatura de ebullición** de la mezcla. Sale entre la Teb de A (más baja) y la de B.

(Es la figura «Hierve cuando su presión de vapor llega a 1 atm» de arriba.)

##### T8-5.7 · Destilación fraccionada: Primera conv., 12 feb. 2021 (ej. 1b); Segundo parcial, 19 dic. 2024 (ej. 1a); 1ª conv., 22 ene. 2026 (ej. 1b)

<div class="enun" markdown="1">
¿En qué consiste una destilación fraccionada? (2024: explícalo usando un diagrama T vs. x_A).
</div>

**Respuesta (diap. 16):** es separar dos líquidos miscibles aprovechando que **al hervir, el vapor es más rico en el más volátil**. En el diagrama T–x hay dos curvas: la del **líquido** (abajo, a qué T empieza a hervir cada mezcla) y la del **vapor** (arriba, qué composición tiene el vapor). Partiendo de una mezcla x₁:
1. Caliento hasta que hierve (subo hasta la curva del líquido).
2. El vapor que sale tiene la composición de la curva del vapor **a esa misma T** (me muevo en horizontal hacia el volátil).
3. Lo condenso (bajo en vertical) y lo vuelvo a hervir: el nuevo vapor es aún más rico.

Cada «escalón» es una evaporación + condensación. La **columna de fraccionamiento** hace muchos escalones seguidos: arriba sale el volátil casi puro y abajo queda el menos volátil.

##### T8-5.8 · Azeótropos: 1ª conv., 1 feb. 2017 (ej. 1a); 1ª conv., 5 feb. 2021 (ej. 1a); 2ª conv., 5 jul. 2024 (ej. 1e)

<div class="enun" markdown="1">
2017: ¿Por qué no se pueden separar dos líquidos por destilación si forman un azeótropo? Explícalo con una gráfica. · 2021: ¿Qué es un azeótropo? Pon un ejemplo. · 2024: ¿Qué es un azeótropo?
</div>

**Respuesta (diap. 17):** un **azeótropo** es una mezcla de composición concreta que **hierve como si fuera un líquido puro**: el **vapor tiene la misma composición que el líquido**. Aparece en disoluciones **no ideales**: el diagrama T–x tiene un **mínimo** (azeótropo de ebullición mínima, desviación positiva) o un **máximo** (de ebullición máxima, desviación negativa), y ahí las curvas del líquido y del vapor **se tocan**. Al destilar, los escalones te llevan **hacia el azeótropo** y ahí te quedas: el vapor ya no se enriquece más, así que **no puedes separar los dos líquidos puros**. **Ejemplo:** etanol–agua, azeótropo al **96 % en peso de etanol**.

##### T8-5.9 · 1ª convocatoria, 5 de febrero de 2019 (ej. 1b) · Desviación positiva y temperatura de congelación

<div class="enun" markdown="1">
Si una disolución presenta una desviación positiva respecto a una disolución ideal, ¿su temperatura de congelación será mayor o menor que la esperada por la fórmula del descenso crioscópico?
</div>

**Respuesta: mayor** (congela a una T menos baja de lo esperado). ⚠️ Esta pregunta junta dos apartados y el razonamiento es mío, no está en las diapositivas: el descenso crioscópico sale de que **el soluto baja la presión de vapor del disolvente** (diap. 18). Con desviación **positiva**, la presión de vapor es **mayor** que la de Raoult: el soluto la baja **menos** de lo esperado. Si baja menos, todos los efectos coligativos son **más pequeños**: ΔTf menor → la Tf queda **más alta** que la que da ΔTf = Kf·m.

## 6. Propiedades coligativas (diap. 18-23)

**Coligativas = dependen solo del número de partículas de soluto, no de qué soluto sea.** Un mol de glucosa y un mol de urea hacen exactamente lo mismo. Todas salen de lo mismo: **el soluto (no volátil) baja la presión de vapor del disolvente** (Raoult, P = x_disolvente·P⁰). Se estudian en disoluciones **diluidas** (< 0,2 M).

**La idea de fondo:** las moléculas de soluto «ocupan sitio» entre las del disolvente y lo distraen. Hay menos moléculas de disolvente en la superficie para escaparse (baja la P de vapor), y por eso cambian a la vez la temperatura a la que hierve, a la que congela y la tendencia del agua a entrar desde fuera (ósmosis). Las cuatro propiedades son **cuatro caras de la misma cosa**, y por eso todas dependen solo de **cuántas partículas** hay.

### Aumento ebulloscópico y descenso crioscópico (diap. 18-19)

- Con la presión de vapor más baja, hay que **calentar más** para que llegue a 1 atm: **hierve a T más alta**.

$$\Delta T_e = T_e(\text{disolución}) - T_e(\text{puro}) = K_e \cdot m$$

- Y **congela a T más baja**:

$$\Delta T_f = T_f(\text{puro}) - T_f(\text{disolución}) = K_f \cdot m$$

Ke y Kf son **del disolvente** (agua: Ke = 0,512, Kf = 1,86 °C·kg/mol). **m es la molalidad.** Aplicaciones (diap. 20): anticongelantes (propilenglicol–agua), sal en las carreteras para que no se forme hielo, seres vivos con anticongelantes naturales.

**Cómo leer el diagrama de fases de abajo:** la curva de la disolución (presión de vapor) queda **por debajo** de la del agua pura. Si sigues la línea de 1 atm, la disolución corta su curva **más a la derecha** (hierve más tarde, ΔTe) y la línea sólido–líquido se desplaza **a la izquierda** (congela antes, ΔTf). ⚠️ Una forma intuitiva de verlo (no viene en las diapositivas): el hielo que se forma es **agua pura**; las partículas de soluto estorban a las moléculas de agua que intentan colocarse en el cristal, y hay que enfriar más para conseguirlo. Fíjate también en que **Kf (1,86) es mayor que Ke (0,512)**: la misma sal baja la Tf más de lo que sube la Te.

[[IMG img/t8_T_fases.svg 100%]]

### Dos disoluciones en un recipiente cerrado (diap. 21)

Si pones una disolución diluida y una concentrada en una campana cerrada, la **diluida tiene más presión de vapor**: se evapora más agua de ella y esa agua se condensa en la concentrada. El trasvase **para cuando las presiones de vapor se igualan**, o sea, cuando **las dos tienen la misma concentración** (misma fracción molar de soluto). Problema P8-25.

[[IMG img/t8_T_dosvasos.svg 92%]]

### Ósmosis y presión osmótica (diap. 22-23)

Una **membrana semipermeable** deja pasar el disolvente pero no el soluto. Si separas agua de una disolución con ella, **el agua pasa hacia la disolución** (de la diluida, **hipotónica**, a la concentrada, **hipertónica**) para igualar concentraciones (**isotónicas**). La **presión osmótica Π** es la presión que hay que hacer sobre la disolución para **frenar** ese paso:

$$\Pi = M \cdot R \cdot T \qquad (\text{con electrolitos: } \Pi = i \cdot M \cdot R \cdot T)$$

**M es la molaridad**, R = 0,08206 atm·L/(mol·K) y T en K. Es muy grande incluso con poca concentración: una disolución 0,1 M da unos 2,4 atm.

**¿Por qué el agua va hacia lo concentrado?** Mira la membrana: por el lado del agua pura **todas** las moléculas que chocan contra los poros son de agua; por el lado de la disolución, parte de los choques son de soluto, que no pasa. Así que **pasa más agua de la pura a la disolución** que al revés. El nivel de la disolución sube hasta que el peso de esa columna de líquido empuja lo bastante para igualar el paso en los dos sentidos: esa presión es Π.

**La cuenta de los 2,4 atm:** Π = 0,1 · 0,08206 · 298 = 2,45 atm, que es la presión de una columna de agua de unos 25 m. Por eso la ósmosis es tan útil para **medir masas molares** de moléculas grandes (proteínas): con muy poca concentración ya da una presión que se mide bien.

**Glóbulos rojos (diap. 23):** en **agua pura** (hipotónica) les entra agua, se hinchan y revientan (**hemólisis**); en una disolución **muy salada** (hipertónica) pierden agua y se arrugan; en suero **isotónico** (NaCl 0,9 %) no les pasa nada.

[[IMG img/t8_T_osmosis.svg 100%]]

### Preguntas de teoría de examen · apartado 6

##### T8-6.1 · Convocatoria de febrero, 3 feb. 2011 (ej. 1e) y Convocatoria de diciembre, 5 dic. 2011 (ej. 1e), test · Glóbulos rojos

<div class="enun" markdown="1">
En general, si se sumerge un glóbulo rojo en agua destilada (febrero) / en una disolución concentrada de NaCl (diciembre), la ósmosis le producirá: un aumento de volumen · su volumen no cambia · una disminución de volumen · una disminución (o aumento) de la cantidad de soluto/NaCl
</div>

**Respuestas:**
- **Agua destilada → aumento de volumen.** Dentro del glóbulo hay más soluto que fuera (el agua es hipotónica), así que entra agua.
- **NaCl concentrado → disminución de volumen.** Fuera hay más soluto (hipertónica), así que sale agua del glóbulo.

En ósmosis **solo se mueve el agua**: la cantidad de soluto de dentro no cambia.

##### T8-6.2 · Convocatoria de junio, 17 jun. 2011 (ej. 2, V/F) y Convocatoria de junio, 10 jun. 2013 (ej. 1d) · ¿Cuál hierve o congela antes?

<div class="enun" markdown="1">
2011: Las temperaturas de ebullición del agua, una disolución 1 M de NaCl y una disolución 1 M de glucosa cumplen: Te(NaCl) < Te(H₂O) < Te(glucosa). · 2013: Tenemos tres disoluciones acuosas de igual concentración molal: glicerol, cloruro potásico y fosfato cálcico. ¿Cuál de ellas se congelará a menor temperatura?
</div>

**La idea:** gana la que tiene **más partículas** (i·m más grande).
- **2011: falso.** El agua pura es la que hierve **más baja**. Glucosa (i = 1) sube 1 unidad, NaCl (i = 2) sube el doble. Lo correcto: **Te(H₂O) < Te(glucosa) < Te(NaCl)**.
- **2013:** glicerol i = 1; KCl → K⁺ + Cl⁻, i = 2; **Ca₃(PO₄)₂ → 3 Ca²⁺ + 2 PO₄³⁻, i = 5**. Congela a menor temperatura **el fosfato cálcico** (en teoría; en la realidad i será menor por los pares iónicos de iones tan cargados, apartado 7, y además es muy poco soluble).

##### T8-6.3 · Primera convocatoria, 6 de febrero de 2015 (ej. 1c) · ¿Qué es la presión de vapor y qué le hace un soluto?

<div class="enun" markdown="1">
¿Qué es la presión de vapor de un líquido? ¿Cómo se modifica por la presencia de un soluto?
</div>

**Respuesta:** es la presión que ejerce el vapor de un líquido **en equilibrio** con él en un recipiente cerrado (se evaporan tantas moléculas como se condensan). Depende del líquido y de la temperatura. Un **soluto no volátil la baja**: según Raoult, P = x_disolvente·P⁰, y x_disolvente < 1 (el soluto «ocupa» parte de la superficie y quedan menos moléculas de disolvente que puedan escapar). Ese descenso es lo que provoca el aumento ebulloscópico y el descenso crioscópico.

##### T8-6.4 · Primera convocatoria, 23 de enero de 2020 (ej. 1b) · Presión de vapor y coligativas con el diagrama de fases

<div class="enun" markdown="1">
Explica la relación que hay entre presión de vapor y las propiedades coligativas de una disolución usando el diagrama de fases del agua.
</div>

**Respuesta (diap. 18):** en el diagrama P–T, la curva líquido–vapor de la disolución queda **por debajo** de la del agua pura (el soluto baja la presión de vapor). Consecuencias, mirando a 1 atm:
- la curva líquido–vapor corta la línea de 1 atm **más a la derecha**: **Te sube** (aumento ebulloscópico);
- el punto triple se desplaza hacia abajo y a la izquierda, y la línea sólido–líquido también: **Tf baja** (descenso crioscópico).

El líquido «gana terreno» por los dos lados. (Es la figura del apartado 6.)

##### T8-6.5 · Segundo parcial, 18 de enero de 2018 (ej. 1d) · La toalla en el mar o en la piscina

<div class="enun" markdown="1">
Se pone a secar una toalla que se ha caído al agua. Suponiendo que se puede realizar la prueba en exactamente las mismas condiciones, ¿cuándo tardaría más en secarse: si se cae al mar o a una piscina?
</div>

**Respuesta: la del mar tarda más.** El agua de mar tiene sales disueltas, que **bajan su presión de vapor** (Raoult): el agua se evapora **más despacio** que el agua casi pura de la piscina. Además, según se va evaporando el agua, la sal se concentra y la presión de vapor baja todavía más.

##### T8-6.6 · 1ª convocatoria, 11 de enero de 2024 (ej. 1a) · Presión de vapor y presión osmótica a nivel molecular

<div class="enun" markdown="1">
A nivel molecular, ¿qué relación hay entre la presión de vapor y la presión osmótica?
</div>

**Respuesta:** las dos salen de lo mismo: **en la disolución hay menos moléculas de disolvente «libres»** por unidad de superficie o de volumen, porque parte del sitio lo ocupan las partículas de soluto (que además retienen disolvente a su alrededor). Por eso:
- **se escapan menos al vapor** → la presión de vapor baja;
- a través de una membrana, **pasan más moléculas de agua desde el lado puro** (donde hay más) que desde la disolución → el agua entra en la disolución, y Π es la presión necesaria para igualar esos dos flujos.

En los dos casos el agua «tiende a ir» hacia donde hay más soluto (igual que en los dos vasos de la campana). ⚠️ La explicación molecular la añado yo; las diapositivas 18 y 22 dan cada fenómeno por separado.

## 7. Disoluciones de electrolitos (diap. 24-28)

### El factor i de van't Hoff (diap. 24-25)

Un **electrolito** se rompe en iones al disolverse, y **cada ion cuenta como una partícula** en las coligativas:

**Reacción** NaCl (s) → Na⁺ (ac) + Cl⁻ (ac) (i = 2) · MgCl₂ (s) → Mg²⁺ (ac) + 2 Cl⁻ (ac) (i = 3)

$$i = \dfrac{\text{n.º real de partículas en disolución}}{\text{n.º de unidades de fórmula iniciales}}$$

y las fórmulas llevan i: ΔTe = i·Ke·m, ΔTf = i·Kf·m, Π = i·M·R·T. **i es un valor experimental** (se mide con una coligativa). Con **mezclas o electrolitos débiles** es mejor **sumar todas las partículas** (diap. 25).

### Por qué i real sale más pequeño (diap. 26-28)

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

### Actividad (diap. 28)

Por eso cada ion tiene **dos concentraciones**: la **estequiométrica** c (la del papel, suponiendo disociación completa) y la **efectiva**, que es la **actividad**:

$$a_i = \gamma \cdot c_i$$

γ es el **coeficiente de actividad**: en disoluciones muy diluidas γ ≈ 1 (a ≈ c) y al concentrar γ < 1 (a < c).

**Para qué sirve:** la actividad es la concentración que «nota» la disolución. Cuando en los Temas 9 a 11 escribamos las K, lo riguroso es ponerlas con actividades; en la práctica usamos concentraciones porque trabajamos con disoluciones diluidas, donde γ ≈ 1. Por eso los resultados con sales concentradas se alejan de lo calculado.

[[IMG img/t8_T_electrolito.svg 100%]]

### Preguntas de teoría de examen · apartado 7

##### T8-7.1 · Segundo parcial, 14 de enero de 2014 (ej. 1c) · ¿Qué es i y por qué no es entero?

<div class="enun" markdown="1">
¿Qué es el factor i de van't Hoff y por qué no es siempre un número entero?
</div>

**Respuesta:** i = n.º real de partículas en disolución / n.º de unidades de fórmula disueltas (diap. 24). Para un electrolito fuerte, en teoría es el número de iones (NaCl 2, MgCl₂ 3). Pero **se mide experimentalmente** con una coligativa, y al aumentar la concentración los iones forman **pares iónicos** y quedan frenados por su **atmósfera iónica**: actúan como menos partículas. Por eso sale un número **no entero y menor** que el teórico (NaCl 1,0 m: i = 1,81). También sale no entero con **electrolitos débiles**, que se disocian solo en parte (entre 1 y 2).

##### T8-7.2 · Al concentrar, i baja: Segundo parcial, 10 ene. 2017 (ej. 1c); Segundo parcial, 18 ene. 2018 (ej. 1b); 2ª convocatoria, 1 jul. 2026 (ej. 1c)

<div class="enun" markdown="1">
2017: Explica por qué cuando se mide experimentalmente i para disoluciones de NaCl se obtienen: 1,0 m → 1,81; 0,10 m → 1,87; 0,0010 m → 1,97; dilución infinita → 2. · 2018: ¿Cómo se explica que a medida que aumenta la concentración, el factor i sea cada vez más pequeño que el esperado? · 2026: ¿Por qué las propiedades coligativas se alejan de la idealidad a medida que aumenta la concentración de soluto?
</div>

**Respuesta:** en disoluciones **muy diluidas** los iones están lejos unos de otros y se comportan como partículas **independientes**: i → 2 para el NaCl. Al **concentrar**, los iones están más cerca y se atraen: se forman **pares iónicos** (Na⁺Cl⁻ juntos = una partícula) y cada ion queda rodeado por su **atmósfera iónica**, que lo frena (diap. 27-28). **Actúan menos partículas** de las que hay, así que i (y todas las coligativas) salen **más pequeños** que lo ideal. Por eso las coligativas «ideales» solo se cumplen en disoluciones diluidas (< 0,2 M, diap. 18).

##### T8-7.3 · NaCl frente a MgSO₄: 2ª convocatoria, 7 jul. 2023 (ej. 1c) y 1ª convocatoria, 23 ene. 2020 (ej. 1c)

<div class="enun" markdown="1">
2023: Los coeficientes de van't Hoff de dos disoluciones, una 0,10 m de NaCl y otra 0,10 m de MgSO₄, son 1,87 y 1,21. Explica esta diferencia y por qué no coinciden con los teóricos. · 2020: Se mide la presión osmótica a 25 °C de una disolución de MgSO₄ 0,10 M y se obtiene 2,96 atm. ¿Coincide con lo esperado? Explica lo que sucede.
</div>

**Respuesta:**
- Los dos deberían tener **i = 2** (dos iones). No coinciden por los **pares iónicos** y la atmósfera iónica.
- El MgSO₄ se aleja **mucho más** porque sus iones tienen **carga 2+ y 2−**: se atraen con mucha más fuerza que Na⁺ y Cl⁻ (carga 1), así que forman muchos más pares iónicos (diap. 26-27: «a mayor carga, mayor tendencia a formar agregados»).
- **2020, con números:** lo esperado (i = 2) es

$$\Pi = 2 \cdot 0{,}10 \cdot 0{,}08206 \cdot 298{,}15 = 4{,}89\ \text{atm}$$

  Se mide 2,96 atm, mucho menos. El i real es 2,96 / (0,10 · 0,08206 · 298,15) = **1,21**, justo el de la tabla para MgSO₄ 0,10 m. Muchos Mg²⁺ y SO₄²⁻ van en pares.

##### T8-7.4 · ¿Qué es la actividad? Segundo parcial 19 ene. 2012 (ej. 1c); Primera conv. 4 feb. 2012 (ej. 1a); Tercera conv. 11 dic. 2013 (ej. 1d); Segundo parcial 11 ene. 2016 (ej. 1a); Segunda conv. 15 sep. 2016 (ej. 1d); Tercera conv. 4 dic. 2017 (ej. 1d); 1ª conv. 20 ene. 2022 (ej. 1b); 3ª conv. 21 nov. 2022 (ej. 1c); 1ª conv. 22 ene. 2026 (ej. 1c)

<div class="enun" markdown="1">
Explica qué es la actividad y el coeficiente de actividad · ¿Cuándo y por qué se deben utilizar actividades en lugar de concentraciones? · ¿En qué se diferencia de la concentración estequiométrica? · ¿Por qué y en qué condiciones la actividad y la concentración no son iguales? · ¿La actividad de una especie química puede ser mayor que su concentración estequiométrica?
</div>

**Respuesta (diap. 28):**
- La **concentración estequiométrica** (c) es la que calculas suponiendo que el electrolito se disocia del todo y que los iones van cada uno por su lado.
- La **actividad** (a) es la **concentración efectiva**: la que de verdad «actúa» en las propiedades y en los equilibrios, teniendo en cuenta que los iones se atraen (pares iónicos, atmósfera iónica).
- Se relacionan con el **coeficiente de actividad** γ: **a = γ·c**.
- **Cuándo son distintas:** en disoluciones **concentradas** y con iones de **carga alta**. En disoluciones **muy diluidas** γ ≈ 1 y se pueden usar concentraciones. Hay que usar actividades cuando se quieren resultados exactos en disoluciones no diluidas (pH medido, constantes de equilibrio, coligativas reales).
- **¿Puede a > c?** Con lo que dan las diapositivas, **no**: las atracciones entre iones solo pueden **reducir** la concentración efectiva, así que γ ≤ 1. ⚠️ (Fuera del temario: en disoluciones **muy** concentradas γ puede volver a superar 1, porque casi toda el agua está atada a los iones. Si cae, contesta lo de las diapositivas y, si quieres, añade esto como matiz.)

##### T8-7.5 · Segundo parcial, 21 dic. 2023 (ej. 1a) y Segundo parcial, 22 dic. 2022 (ej. 1c) · γ baja al concentrar; actividad e i

<div class="enun" markdown="1">
2023: ¿Por qué el coeficiente de actividad disminuye al aumentar la concentración? · 2022: ¿Qué relación hay entre la actividad y el factor de van't Hoff?
</div>

**Respuesta:**
- **γ baja al concentrar** porque los iones están más cerca: más **atracciones entre iones de carga contraria**, más **pares iónicos** y una **atmósfera iónica** más densa que frena a cada ion. Cuanto más concentrado, menor fracción de los iones actúa como libre: a = γ·c con γ cada vez más pequeño.
- **Relación con i:** son dos caras de lo mismo. Si los iones actuasen como libres (γ = 1), i sería el teórico. Las mismas atracciones que hacen γ < 1 hacen que **i experimental < i teórico**. Las coligativas «miden» la concentración efectiva de partículas: con i·c estás usando, en la práctica, algo parecido a la actividad.

##### T8-7.6 · 3ª convocatoria, 1 de diciembre de 2021 (ej. 1d) · γ a partir de la presión osmótica

<div class="enun" markdown="1">
¿Cómo se podría estimar el coeficiente de actividad del Na⁺ y el Cl⁻ en una disolución a partir de la medición de la presión osmótica de dicha disolución?
</div>

**Respuesta:**
1. Mido Π y calculo la concentración **efectiva** de partículas: c_efectiva = Π / (R·T).
2. La concentración **estequiométrica** de partículas es 2·c(NaCl) (dos iones por fórmula).
3. Su cociente da i/2 y, suponiendo que Na⁺ y Cl⁻ se comportan igual, el coeficiente de actividad medio:

$$\gamma \approx \dfrac{\Pi / (R T)}{2 \cdot c_{\text{NaCl}}} = \dfrac{i}{2}$$

⚠️ Es una estimación; la fórmula de γ a partir de Π no está en las diapositivas, solo la idea de que i y a están relacionados.

##### T8-7.7 · Segundo parcial, 19 de diciembre de 2024 (ej. 1b) · El pH de un ácido fuerte concentrado

<div class="enun" markdown="1">
Cuando se mide experimentalmente el pH de disoluciones de ácidos fuertes relativamente concentradas se encuentran desviaciones respecto al valor calculado como −log[H₃O⁺]. ¿A qué se debe esta desviación? ¿El pH experimental es mayor o menor que el calculado?
</div>

**Respuesta:** el pH-metro mide la **actividad** de los H₃O⁺, no su concentración: pH_real = −log a(H₃O⁺). En una disolución concentrada **a = γ·c con γ < 1**, así que a < c. El logaritmo de un número más pequeño es más negativo, y con el signo menos queda: **pH experimental mayor que el calculado** (la disolución se comporta como algo menos ácida de lo que dice el papel).

<div class="newpage"></div>
