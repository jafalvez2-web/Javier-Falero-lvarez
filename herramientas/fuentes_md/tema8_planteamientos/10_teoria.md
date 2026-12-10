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

**Lo que te preguntan:** al evaporarse una mezcla de dos líquidos, ¿qué le pasa a la proporción de cada uno en el líquido y en el vapor? Hay que elegir la falsa (febrero) o la verdadera (diciembre).

**La idea para no fallar:** traduce todo a «el volátil» y «el otro». **El más volátil** es a la vez el de **mayor presión de vapor** y el de **menor temperatura de ebullición** (se escapa más fácil, así que hierve antes). Son tres formas de decir lo mismo.

**Qué pasa al evaporar:** el volátil se escapa más, así que:
- en el **vapor** hay **más** volátil que en el líquido (en el vapor **aumenta** su proporción);
- en el **líquido** se va quedando **menos** volátil y **más** del otro.

**Ahora cada opción:**
- «En el vapor disminuye la proporción del componente de **menor Teb**»: el de menor Teb es el volátil, y en el vapor **aumenta**. **Falsa**: es la respuesta de **febrero**.
- «En el vapor aumenta la proporción del componente de **mayor presión de vapor**»: el de mayor P de vapor es el volátil, y sí, en el vapor aumenta. **Verdadera**: es la respuesta de **diciembre**.
- Las del líquido: en el líquido **disminuye** el volátil (el de mayor P de vapor o menor Teb) y **aumenta** el otro (el de mayor Teb o menor P de vapor). Con eso compruebas cada versión (el profesor marca como F las otras tres de diciembre).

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

##### T8-5.5 · 3ª convocatoria, 20 de octubre de 2023 (ej. 1d) · Presión, líquido y vapor: las leyes

<div class="enun" markdown="1">
Se tiene una disolución formada por dos líquidos volátiles y miscibles (A y B). A una determinada temperatura, ¿qué relación hay entre la presión de vapor de la disolución, la proporción de los dos compuestos en la mezcla y la proporción de los dos compuestos en el vapor? Nombra las leyes implicadas.
</div>

**Lo que te preguntan:** en una mezcla de dos líquidos volátiles A y B, cómo se relacionan tres cosas: la presión de vapor, la composición del **líquido** y la composición del **vapor**. Y qué leyes son.

**Respuesta:** las unen **la ley de Raoult** (líquido → presión) y **la ley de Dalton** (presión → vapor).

**Explicado paso a paso.**
1. **Del líquido a la presión: Raoult.** Cada líquido aporta una presión proporcional a lo que hay de él **en el líquido** (x):

$$P_A = x_A\,P_A^0 \qquad P_B = x_B\,P_B^0$$

2. **La presión total: Dalton.** El vapor es una mezcla de gases y la presión total es la suma de las parciales: P = P_A + P_B.
3. **Del vapor: Dalton otra vez.** En una mezcla de gases, cada presión parcial es su fracción molar **en el gas** (y) por la total, así que

$$y_A = \dfrac{P_A}{P}$$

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

(Es la figura «Hierve cuando su presión de vapor llega a 1 atm» de arriba.)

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

**Lo que te preguntan:** qué le pasa por ósmosis a un glóbulo rojo si lo metes en agua destilada (febrero) o en una disolución concentrada de NaCl (diciembre).

**Respuestas:**
- **Agua destilada → aumento de volumen** (se hincha, y puede reventar: hemólisis).
- **NaCl concentrado → disminución de volumen** (se arruga).

**Explicado paso a paso.**
1. **El glóbulo rojo es una bolsita** cuya membrana deja pasar el agua pero no las sales ni las proteínas (es **semipermeable**). Dentro tiene una disolución con una concentración parecida a la del suero (NaCl 0,9 %).
2. **La regla de la ósmosis:** el agua pasa **de donde hay menos soluto a donde hay más**, para igualar concentraciones.
3. **En agua destilada:** fuera no hay soluto (es **hipotónica**), dentro sí. El agua **entra** en el glóbulo → se hincha.
4. **En NaCl concentrado:** fuera hay más soluto que dentro (es **hipertónica**). El agua **sale** del glóbulo → se arruga.
5. **Las opciones de soluto son falsas:** en ósmosis **solo se mueve el agua**. La cantidad de soluto de dentro del glóbulo **no cambia** (lo que cambia es su concentración, porque cambia el agua).

##### T8-6.2 · Convocatoria de junio, 17 jun. 2011 (ej. 2, V/F) y Convocatoria de junio, 10 jun. 2013 (ej. 1d) · ¿Cuál hierve o congela antes?

<div class="enun" markdown="1">
2011: Las temperaturas de ebullición del agua, una disolución 1 M de NaCl y una disolución 1 M de glucosa cumplen: Te(NaCl) < Te(H₂O) < Te(glucosa). · 2013: Tenemos tres disoluciones acuosas de igual concentración molal: glicerol, cloruro potásico y fosfato cálcico. ¿Cuál de ellas se congelará a menor temperatura?
</div>

**Lo que te preguntan:** ordenar disoluciones según su temperatura de ebullición (2011) o decir cuál congela a menor temperatura (2013), todas con la misma concentración.

**La idea:** las coligativas **solo cuentan partículas**. Con la misma concentración, gana la que **más partículas** suelta por cada unidad disuelta, es decir, la de **mayor i** (i·m más grande): esa hierve más alto y congela más bajo.

**2011: falso.**
- **Agua pura:** no tiene soluto, no sube nada: es la que hierve **más bajo** (100 °C).
- **Glucosa** 1 M: no se rompe en iones, **i = 1**. Sube «1 unidad».
- **NaCl** 1 M: se rompe en Na⁺ y Cl⁻, **i = 2**. Sube el doble.
- Orden correcto: **Te(H₂O) < Te(glucosa) < Te(NaCl)**. El enunciado pone el agua en medio y el NaCl el más bajo: está **al revés**.

**2013: el fosfato cálcico.** Cuento las partículas de cada uno:
- **Glicerol:** molécula, no se rompe: **i = 1**.
- **KCl** → K⁺ + Cl⁻: **i = 2**.
- **Ca₃(PO₄)₂** → 3 Ca²⁺ + 2 PO₄³⁻: **i = 5**.

Con la misma molalidad, el que da más partículas baja más la Tf: **congela a menor temperatura el fosfato cálcico**. (Matiz: es en teoría. En la realidad su i será bastante menor que 5, porque sus iones tienen mucha carga y forman pares iónicos (apartado 7), y además es muy poco soluble.)

##### T8-6.3 · Primera convocatoria, 6 de febrero de 2015 (ej. 1c) · ¿Qué es la presión de vapor y qué le hace un soluto?

<div class="enun" markdown="1">
¿Qué es la presión de vapor de un líquido? ¿Cómo se modifica por la presencia de un soluto?
</div>

**Lo que te preguntan:** qué es la presión de vapor y qué le hace un soluto.

**Respuesta:** es la presión que hace el vapor de un líquido cuando está **en equilibrio** con el líquido en un recipiente cerrado. Un soluto no volátil **la baja**.

**Explicado momento a momento.**
1. **Pongo un líquido en un recipiente cerrado y vacío.** Las moléculas de la superficie que van más rápido se escapan y pasan a gas.
2. **El vapor se va acumulando.** Cuantas más moléculas hay en el gas, más chocan con la superficie del líquido y **vuelven** a él.
3. **Equilibrio:** llega un momento en que **se escapan tantas como vuelven**. La cantidad de vapor ya no cambia, y la presión que hace es la **presión de vapor**. Solo depende de **qué líquido** es (si sus moléculas se atraen poco, se escapan fácil: P alta) y de la **temperatura** (en caliente se escapan más).

**Con un soluto no volátil** (sal, azúcar): las partículas de soluto ocupan parte de la superficie y además «distraen» a las de disolvente. Hay **menos moléculas de disolvente que puedan escaparse**, así que en el equilibrio hay menos vapor. Es la ley de Raoult:

$$P = x_{disolvente}\cdot P^0 \qquad (x_{disolvente} < 1 \ \Rightarrow\ P < P^0)$$

Ese descenso de la presión de vapor es el origen del **aumento ebulloscópico** y del **descenso crioscópico**.

##### T8-6.4 · Primera convocatoria, 23 de enero de 2020 (ej. 1b) · Presión de vapor y coligativas con el diagrama de fases

<div class="enun" markdown="1">
Explica la relación que hay entre presión de vapor y las propiedades coligativas de una disolución usando el diagrama de fases del agua.
</div>

**Lo que te preguntan:** explicar con el diagrama de fases del agua por qué un soluto sube la Te y baja la Tf.

**Respuesta (diap. 18):** el soluto **baja la curva líquido–vapor**, y eso desplaza a la vez el punto de ebullición (a la derecha) y el de congelación (a la izquierda).

**Explicado paso a paso** (mira la figura del apartado 6):
1. **El diagrama P–T del agua pura** tiene tres curvas que separan sólido, líquido y gas, y se juntan en el **punto triple**. La curva **líquido–vapor** es la presión de vapor a cada temperatura.
2. **Con soluto,** la presión de vapor es **menor** a todas las temperaturas (Raoult): la curva líquido–vapor de la disolución queda **por debajo** de la del agua pura.
3. **Ebullición:** sigo la línea horizontal de **1 atm**. La curva del agua pura la corta a 100 °C. La de la disolución, que está más abajo, tiene que llegar a una T **más alta** para alcanzar 1 atm → **Te sube** (ΔTe).
4. **Congelación:** al bajar la curva líquido–vapor, el punto donde se cruza con la curva sólido–vapor (el punto triple) se mueve **hacia abajo y a la izquierda**, y con él la línea sólido–líquido. Esa línea corta la de 1 atm a una T **más baja** → **Tf baja** (ΔTf).

**En resumen:** la zona del **líquido se hace más ancha por los dos lados**: la disolución sigue líquida a temperaturas a las que el agua pura ya habría hervido o congelado.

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

##### T8-6.6 · 1ª convocatoria, 11 de enero de 2024 (ej. 1a) · Presión de vapor y presión osmótica a nivel molecular

<div class="enun" markdown="1">
A nivel molecular, ¿qué relación hay entre la presión de vapor y la presión osmótica?
</div>

**Lo que te preguntan:** pensando en moléculas, ¿qué tienen en común la bajada de la presión de vapor y la presión osmótica?

**Respuesta:** las dos salen de lo mismo: **en la disolución hay menos moléculas de disolvente «libres»** que en el disolvente puro, porque parte del sitio lo ocupan las partículas de soluto (que además retienen disolvente a su alrededor).

**Explicado paso a paso.**
1. **Presión de vapor:** mira la superficie del líquido. En el agua pura, **todas** las moléculas de la superficie son de agua y pueden escaparse. En la disolución, algunas posiciones las ocupa el soluto. **Se escapan menos** moléculas de agua por segundo → menos vapor → **la presión de vapor baja**.
2. **Presión osmótica:** ahora mira la membrana. Por el lado del agua pura, **todos** los choques contra los poros son de agua, y pasa mucha. Por el lado de la disolución, parte de los choques son de soluto, que no pasa: **pasa menos agua**. El resultado neto es que **el agua entra en la disolución**. Π es la presión que hay que hacer sobre la disolución para que pase la misma agua en los dos sentidos.
3. **La idea común:** el agua «tiende a ir» hacia donde hay soluto, porque allí está «diluida» y escapa menos. Por el aire lo hace evaporándose (los dos vasos en la campana) y a través de una membrana, por ósmosis.

⚠️ La explicación molecular la añado yo; las diapositivas 18 y 22 dan cada fenómeno por separado.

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

##### T8-7.4 · ¿Qué es la actividad? Segundo parcial 19 ene. 2012 (ej. 1c); Primera conv. 4 feb. 2012 (ej. 1a); Tercera conv. 11 dic. 2013 (ej. 1d); Segundo parcial 11 ene. 2016 (ej. 1a); Segunda conv. 15 sep. 2016 (ej. 1d); Tercera conv. 4 dic. 2017 (ej. 1d); 1ª conv. 20 ene. 2022 (ej. 1b); 3ª conv. 21 nov. 2022 (ej. 1c); 1ª conv. 22 ene. 2026 (ej. 1c)

<div class="enun" markdown="1">
Explica qué es la actividad y el coeficiente de actividad · ¿Cuándo y por qué se deben utilizar actividades en lugar de concentraciones? · ¿En qué se diferencia de la concentración estequiométrica? · ¿Por qué y en qué condiciones la actividad y la concentración no son iguales? · ¿La actividad de una especie química puede ser mayor que su concentración estequiométrica?
</div>

**Lo que te preguntan** (nueve exámenes, la misma idea): qué es la actividad y el coeficiente de actividad, en qué se diferencia de la concentración, cuándo hay que usarla y si puede ser mayor que la concentración.

**Respuesta (diap. 28):** la **actividad** es la **concentración efectiva**: la que de verdad «actúa». Se relaciona con la concentración del papel mediante el **coeficiente de actividad** γ:

$$a = \gamma \cdot c$$

**Explicado paso a paso.**
1. **La concentración estequiométrica (c)** es la que calculas con la balanza y el matraz, suponiendo que el electrolito se separa del todo y que cada ion va por su lado. Es «lo que hay en el papel».
2. **Pero los iones se atraen:** forman pares iónicos y van frenados por su atmósfera iónica (apartado 7). En las propiedades (coligativas, equilibrios, pH) se comportan como si hubiera **menos** de los que hay. Esa concentración «que se nota» es la **actividad**.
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
