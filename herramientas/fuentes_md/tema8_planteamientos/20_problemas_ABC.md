# Problemas de examen del Tema 8, por tipo

## Tipo A · De la concentración a la propiedad coligativa (y al revés)

**Cómo reconocerlo:** te dan **cuánto soluto hay** (gramos, %, M, m) y te piden **cuánto sube la Te, cuánto baja la Tf, cuánto baja la presión de vapor o cuánto vale Π**. O al revés: te dan el ΔT que quieres y te piden **cuánto soluto** echar.

**La pregunta clave:** ¿qué concentración pide cada fórmula?
- **ΔTe y ΔTf → molalidad** (mol / **kg de disolvente**).
- **Π → molaridad** (mol / **L de disolución**).
- **ΔP → fracción molar** (Raoult).

Y siempre: **¿es electrolito?** Sal → i = número de iones. Azúcar, urea, glicerol… → i = 1.

### La teoría que necesitas para este tipo (explicada desde cero)

Este es el tipo más importante del tema: aquí se aprenden las **propiedades coligativas** (diap. 18-25). Vamos poco a poco.

#### Paso 0 · Qué es una disolución (diap. 3)

Una **disolución** es una **mezcla homogénea**: la mires por donde la mires, es igual (misma composición y mismas propiedades en todos los puntos). Tiene dos partes:
- **Disolvente:** lo que hay **en mayor cantidad**. Decide el **estado** de la disolución (si el disolvente es agua líquida, la disolución es líquida).
- **Soluto(s):** lo demás, lo que está disuelto.

[[IMG img/t8_T_tipos.svg 92%]]

Hay disoluciones **gaseosas** (el aire, el gas natural), **líquidas** (vinagre, agua de mar) y **sólidas** (el latón, Cu + Zn). En este tema casi todo son **líquidas**, y casi siempre el disolvente es agua.

**Cómo distinguirlos cuando los dos son líquidos:** el disolvente es el que hay **más**. Un poco de alcohol en mucha agua: el disolvente es el agua. Si echas un poco de agua en mucho alcohol, el disolvente pasa a ser el alcohol. Y **«homogénea»** quiere decir que no ves partes: el soluto está repartido en moléculas o iones sueltos entre las del disolvente. Si se ven dos capas (aceite y agua), eso **no** es una disolución.

#### Paso 0 bis · Las unidades de concentración, y por qué cada propiedad usa una (diap. 4-5)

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

#### Paso 1 · La idea en una frase

> **Un soluto que no se evapora «estorba» al agua: hay menos moléculas de agua en la superficie, se escapan menos, y por eso cambian cuatro cosas a la vez.**

Mira el dibujo. A la izquierda, agua pura: toda la superficie es agua y se escapan 6 moléculas. A la derecha he puesto azúcar (las bolas amarillas): ocupan sitio en la superficie y **no se van nunca**. Ahora solo se escapan 4.

[[IMG img/t8_TA_idea.svg 100%]]

Eso que se escapa es el **vapor**, y la presión que hace es la **presión de vapor**. Con soluto, **la presión de vapor baja**. Es la ley de Raoult:

$$P = x_{agua}\cdot P^0$$

**Ejemplo:** si el 98 % de las moléculas son de agua (x_agua = 0,98), la presión de vapor es el 98 % de la del agua pura.

#### Paso 2 · «Coligativa» = solo importa CUÁNTAS partículas hay

A las moléculas de agua les da igual **qué** les estorba: azúcar, urea o lo que sea. Solo importa **cuántas** partículas estorban. Por eso estas propiedades se llaman **coligativas** (diap. 18): dependen **solo del número de partículas**, no de qué soluto sea.

**Ejemplo:** 1 mol de glucosa (180 g) y 1 mol de urea (60 g) en 1 kg de agua congelan **exactamente a la misma temperatura**, aunque pesen distinto.

#### Paso 3 · Las cuatro cosas que cambian (con un ejemplo de verdad)

Cojo **1 mol de glucosa en 1 kg de agua** y miro qué pasa:

[[IMG img/t8_TA_cuatro.svg 100%]]

**① Baja la presión de vapor.** Es lo del paso 1: de 23,76 a 23,34 mmHg a 25 °C.

**② Hierve a más temperatura (aumento ebulloscópico).** El agua hierve cuando su presión de vapor llega a **1 atm** (la del aire). Si la presión de vapor es más baja, hay que **calentar más** para llegar a 1 atm. Hierve a 100,51 °C en vez de a 100 °C.

$$\Delta T_e = K_e\cdot m \qquad\text{ejemplo: } \Delta T_e = 0{,}512 \cdot 1 = 0{,}512\ ^\circ\text{C} \ \Rightarrow\ T_e = 100{,}51\ ^\circ\text{C}$$

**③ Congela a menos temperatura (descenso crioscópico).** El hielo que se forma es **agua pura**: el azúcar no entra en el hielo. Las moléculas de azúcar estorban a las de agua que intentan colocarse en el cristal, y hay que **enfriar más**. Congela a −1,86 °C en vez de a 0 °C.

$$\Delta T_f = K_f\cdot m \qquad\text{ejemplo: } \Delta T_f = 1{,}86 \cdot 1 = 1{,}86\ ^\circ\text{C} \ \Rightarrow\ T_f = -1{,}86\ ^\circ\text{C}$$

(Por eso se echa sal en las carreteras: el agua con sal no congela a 0 °C. Y por eso se usa anticongelante en los coches, diap. 20.)

**④ El agua quiere entrar (ósmosis).** Pon agua pura y una disolución separadas por una **membrana** que deja pasar el agua pero no el azúcar. El agua **pasa hacia la disolución** (diap. 22). ¿Por qué? Por el lado del agua pura, todo lo que choca con la membrana es agua y pasa mucha; por el otro lado, parte de los choques son de azúcar, que no pasa. Al final entra más agua de la que sale, y la columna de la disolución **sube**.

La **presión osmótica Π** es lo que tendrías que **apretar** la disolución para que el agua deje de entrar:

$$\Pi = M\cdot R\cdot T \qquad (R = 0{,}08206) \qquad\text{ejemplo: } 0{,}1\ \text{M a } 25\ ^\circ\text{C}: \ \Pi = 0{,}1 \cdot 0{,}08206 \cdot 298 = 2{,}4\ \text{atm}$$

¡2,4 atm con muy poquito azúcar! Es como el peso de una columna de agua de 25 m.

**Los glóbulos rojos** (diap. 23) lo ven todos los días: en agua pura les entra agua y revientan; en agua muy salada pierden agua y se arrugan; en suero (NaCl 0,9 %) se quedan igual.

#### Paso 4 · ¿Qué concentración uso en cada fórmula?

Es **lo que más se falla** en los problemas. Cada propiedad «mira» una cosa distinta:

[[IMG img/t8_TA_conc.svg 100%]]

- **ΔTe y ΔTf → molalidad m** (mol de soluto / **kg de disolvente**). Se mide calentando o enfriando, y al cambiar la T el volumen cambia pero los kilos no.
- **Π → molaridad M** (mol de soluto / **L de disolución**). Es una presión en un volumen, como un gas.
- **ΔP → fracción molar x.** Cuenta moléculas en la superficie.

**K_e y K_f son del disolvente** (agua: 0,512 y 1,86 °C·kg/mol). Te las dan. **R = 0,08206** y **T en kelvin** en la Π.

#### Paso 5 · Las sales cuentan doble (o triple): el factor i

Una sal en agua **se rompe en iones**, y cada ion es una partícula que estorba (diap. 24-25):

[[IMG img/t8_TA_i.svg 100%]]

Así que todas las fórmulas llevan **i** (cuántas partículas da cada unidad):

$$\Delta T_e = i\,K_e\,m \qquad \Delta T_f = i\,K_f\,m \qquad \Pi = i\,M\,R\,T$$

- Azúcares, urea, alcoholes (no se rompen): **i = 1**.
- NaCl: **i = 2**. CaCl₂ o MgCl₂: **i = 3**.
- Si el enunciado no lo dice, **piénsalo tú**: ¿es una sal? Entonces se rompe.

**Recuerda en tres líneas:**
1. Soluto → baja la presión de vapor → hierve más alto, congela más bajo, el agua quiere entrar.
2. Todo depende de **cuántas partículas** (por eso las sales llevan i).
3. ΔT con **molalidad**, Π con **molaridad**, ΔP con **fracción molar**.

#### Paso 6 · Lo que dicen las diapositivas 18-23, con sus dibujos

**Coligativas = dependen solo del número de partículas de soluto, no de qué soluto sea.** Un mol de glucosa y un mol de urea hacen exactamente lo mismo. Todas salen de lo mismo: **el soluto (no volátil) baja la presión de vapor del disolvente** (Raoult, P = x_disolvente·P⁰). Se estudian en disoluciones **diluidas** (< 0,2 M).

**La idea de fondo:** las moléculas de soluto «ocupan sitio» entre las del disolvente y lo distraen. Hay menos moléculas de disolvente en la superficie para escaparse (baja la P de vapor), y por eso cambian a la vez la temperatura a la que hierve, a la que congela y la tendencia del agua a entrar desde fuera (ósmosis). Las cuatro propiedades son **cuatro caras de la misma cosa**, y por eso todas dependen solo de **cuántas partículas** hay.

#### Aumento ebulloscópico y descenso crioscópico: el diagrama de fases (diap. 18-19)

- Con la presión de vapor más baja, hay que **calentar más** para que llegue a 1 atm: **hierve a T más alta**.

$$\Delta T_e = T_e(\text{disolución}) - T_e(\text{puro}) = K_e \cdot m$$

- Y **congela a T más baja**:

$$\Delta T_f = T_f(\text{puro}) - T_f(\text{disolución}) = K_f \cdot m$$

Ke y Kf son **del disolvente** (agua: Ke = 0,512, Kf = 1,86 °C·kg/mol). **m es la molalidad.** Aplicaciones (diap. 20): anticongelantes (propilenglicol–agua), sal en las carreteras para que no se forme hielo, seres vivos con anticongelantes naturales.

**Cómo leer el diagrama de fases de abajo:** la curva de la disolución (presión de vapor) queda **por debajo** de la del agua pura. Si sigues la línea de 1 atm, la disolución corta su curva **más a la derecha** (hierve más tarde, ΔTe) y la línea sólido–líquido se desplaza **a la izquierda** (congela antes, ΔTf). ⚠️ Una forma intuitiva de verlo (no viene en las diapositivas): el hielo que se forma es **agua pura**; las partículas de soluto estorban a las moléculas de agua que intentan colocarse en el cristal, y hay que enfriar más para conseguirlo. Fíjate también en que **Kf (1,86) es mayor que Ke (0,512)**: la misma sal baja la Tf más de lo que sube la Te.

[[IMG img/t8_T_fases.svg 100%]]

#### Ósmosis y presión osmótica (diap. 22-23)

Una **membrana semipermeable** deja pasar el disolvente pero no el soluto. Si separas agua de una disolución con ella, **el agua pasa hacia la disolución** (de la diluida, **hipotónica**, a la concentrada, **hipertónica**) para igualar concentraciones (**isotónicas**). La **presión osmótica Π** es la presión que hay que hacer sobre la disolución para **frenar** ese paso:

$$\Pi = M \cdot R \cdot T \qquad (\text{con electrolitos: } \Pi = i \cdot M \cdot R \cdot T)$$

**M es la molaridad**, R = 0,08206 atm·L/(mol·K) y T en K. Es muy grande incluso con poca concentración: una disolución 0,1 M da unos 2,4 atm.

**¿Por qué el agua va hacia lo concentrado?** Mira la membrana: por el lado del agua pura **todas** las moléculas que chocan contra los poros son de agua; por el lado de la disolución, parte de los choques son de soluto, que no pasa. Así que **pasa más agua de la pura a la disolución** que al revés. El nivel de la disolución sube hasta que el peso de esa columna de líquido empuja lo bastante para igualar el paso en los dos sentidos: esa presión es Π.

**La cuenta de los 2,4 atm:** Π = 0,1 · 0,08206 · 298 = 2,45 atm, que es la presión de una columna de agua de unos 25 m. Por eso la ósmosis es tan útil para **medir masas molares** de moléculas grandes (proteínas): con muy poca concentración ya da una presión que se mide bien.

**Glóbulos rojos (diap. 23):** en **agua pura** (hipotónica) les entra agua, se hinchan y revientan (**hemólisis**); en una disolución **muy salada** (hipertónica) pierden agua y se arrugan; en suero **isotónico** (NaCl 0,9 %) no les pasa nada.

[[IMG img/t8_T_osmosis.svg 100%]]

### Antes de los problemas: las herramientas de cálculo

No es química nueva: son las cuentas y los trucos que vas a necesitar para los problemas de este tipo.

**1. Traducir la concentración** (Tema 4 y diap. 4-5). Casi nunca te la dan en la unidad que pide la fórmula:
- **% en masa** → me invento **100 g de disolución**: los g de soluto son el %, y el resto es disolvente.
- **Densidad** (g/mL) → pasa de **gramos de disolución a mililitros** (o al revés). La necesito para ir de % o m a **M**.
- **Masa de disolución = masa de soluto + masa de disolvente.** Los kg de la molalidad son solo del **disolvente**.

$$m = \dfrac{\text{mol soluto}}{\text{kg disolvente}} \qquad M = \dfrac{\text{mol soluto}}{\text{L disolución}} \qquad x_{soluto} = \dfrac{\text{mol soluto}}{\text{mol totales}}$$

**2. Masas molares:** muchas veces no te las dan (NaCl 58,44; sacarosa C₁₂H₂₂O₁₁ 342,30; urea 60,06; glucosa 180,16; agua 18,02). Súmalas tú con la tabla.

**3. ¿Cuántos iones da cada sal?** (Tema 3, formulación): cuenta los iones que salen al disolverla. NaCl → 2; CaCl₂ → 3 (Ca²⁺ + 2 Cl⁻); Na₂SO₄ → 3; MgSO₄ → 2; Pb(NO₃)₂ → 3; Al₂(SO₄)₃ → 5. Ese número es la **i ideal**.

**4. Constantes del agua** (vienen en el enunciado, pero conviene reconocerlas): Kf = 1,86 °C·kg/mol; Ke = 0,512 °C·kg/mol; R = 0,08206 atm·L/(mol·K) para Π.

**5. ΔT es una diferencia:** Tf de la disolución = Tf del puro − ΔTf; Te de la disolución = Te del puro + ΔTe. En °C o K da lo mismo (una diferencia de 1 °C es 1 K). Para **Π**, la T sí va en **kelvin**.

### La historia, momento a momento

1. **Agua pura** (o el disolvente puro): congela a su Tf, hierve a su Te, tiene su presión de vapor P⁰.
2. **Echo el soluto** y se disuelve: si es sal, **se rompe en iones** (cada trocito cuenta). Ahora en la superficie hay **menos moléculas de agua** que pueden escaparse, y las de agua están «distraídas» con el soluto.
3. **Lo que mido:** la presión de vapor **baja**, hay que calentar **más** para que hierva, enfriar **más** para que congele, y si pongo una membrana con agua pura al lado, el agua **entra** (Π).

**Qué pienso en cada momento:**
- En **1**: ¿qué disolvente? (sus constantes).
- En **2**: ¿cuántas **partículas** pone cada unidad de soluto? (i). ¿Cuántos moles? ¿En cuánto disolvente o disolución?
- En **3**: ¿qué propiedad me piden? Elige la concentración que va con ella.

**El plan de siempre:**

[[PLAN
lo que me dan (g, %) --[① ÷ masa molar]--> mol de soluto --[② ÷ kg de disolvente  ó  ÷ L de disolución]--> m  ó  M --[③ × i × K  ó  × i·R·T]--> !ΔT  ó  Π
]]

##### P8-1 · Segundo parcial, 18 de enero de 2011 (ej. 4) · Presión osmótica del suero fisiológico (NaCl 0,86 %)

[[SOL 5:134-198]]

[[IMG img/t8_P8-1.svg 100%]]

### Los detalles del enunciado

- **«NaCl al 0,86 %»**: es **% en masa** (cuando no dice nada, es en masa): **0,86 g de NaCl en 100 g de disolución**. Es el suero fisiológico, que es **isotónico con la sangre**.
- **«a la temperatura normal del cuerpo (37 °C)»**: T = 37 + 273,15 = **310,15 K**. Cambia las cuentas: Π depende de T.
- **«La densidad de la disolución es 1,005 g/mL»**: la necesito porque Π va con **molaridad** (litros de disolución) y el % me da **gramos** de disolución. La densidad pasa de gramos a mililitros.
- **No dice que el NaCl sea electrolito**, pero lo es: NaCl → Na⁺ + Cl⁻, **i = 2**. Si te olvidas, sale la mitad.
- **No da la masa molar del NaCl**: M(NaCl) = 22,99 + 35,45 = **58,44 g/mol**.

**Datos:** 0,86 g NaCl / 100 g disolución · ρ = 1,005 g/mL · T = 310,15 K · i = 2. **Me piden:** Π.

**¿Qué pasa?** Si pusieras este suero y agua pura separados por una membrana, el agua pasaría hacia el suero. Π es la presión que habría que hacer para impedirlo. Para calcularla necesito la **molaridad**, y el dato está en %: hay que traducir. El truco es **inventarme una cantidad cómoda**: cojo **100 g de disolución**. Así sé que tengo 0,86 g de NaCl, y con la densidad sé qué volumen ocupan esos 100 g.

**La fórmula** (diap. 25):

$$\Pi = i \cdot M \cdot R \cdot T$$

**Lo que vamos a hacer:** Cojo 100 g de suero: tienen 0,86 g de NaCl, que paso a moles (①). Con la densidad, paso los 100 g de suero a volumen (②). Moles entre litros me da la molaridad (③). Y con i = 2 aplico Π = i·M·R·T (④).

[[PLAN
100 g de suero → 0,86 g NaCl --[① ÷ 58,44]--> 0,01472 mol NaCl
100 g de suero --[② ÷ 1,005 g/mL]--> 99,50 mL = 0,09950 L
0,01472 mol / 0,09950 L --[③ M = n/V]--> 0,1479 M --[④ × i·R·T (i = 2)]--> !Π
]]

**① Moles de NaCl en 100 g de suero**

$$n = \dfrac{0{,}86\ \text{g}}{58{,}44\ \text{g/mol}} = 0{,}01472\ \text{mol de NaCl}$$

**② Volumen de esos 100 g de suero** (con la densidad)

$$V = \dfrac{100\ \text{g}}{1{,}005\ \text{g/mL}} = 99{,}50\ \text{mL} = 0{,}09950\ \text{L}$$

**③ Molaridad**

$$M = \dfrac{0{,}01472\ \text{mol}}{0{,}09950\ \text{L}} = 0{,}1479\ \text{M}$$

**④ Presión osmótica** (i = 2: cada NaCl da un Na⁺ y un Cl⁻; R = 0,08206 atm·L/(mol·K), la constante de los gases)

**Reacción** NaCl → Na⁺ + Cl⁻

$$\Pi = 2 \cdot 0{,}1479\ \dfrac{\text{mol}}{\text{L}} \cdot 0{,}08206\ \dfrac{\text{atm}\cdot\text{L}}{\text{mol}\cdot\text{K}} \cdot 310{,}15\ \text{K} = 7{,}53\ \text{atm}$$

RESULTADO: **Π ≈ 7,5 atm** (es la presión osmótica de la sangre: por eso este suero es isotónico)

**Lo que tienes que llevarte:**
- **Dato en %** → me invento **100 g** de disolución. **Densidad** → paso de gramos a litros.
- **Π va con molaridad y T en kelvin.** Con sales, **i = número de iones**.

<div class="preg-aviso">🎓 <b>Preguntas de teoría de examen</b> · salen de lo que acabas de hacer</div>

Acabas de calcular que el suero fisiológico (NaCl 0,86 %) tiene **Π ≈ 7,5 atm**, la misma que la sangre: por eso es **isotónico** y no le hace nada a un glóbulo rojo. Estas dos preguntas son lo que pasa si **no** es isotónico, y qué está pasando con las moléculas (mira el dibujo de los glóbulos rojos del Paso 6).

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

##### P8-2 · Segunda convocatoria, 15 de septiembre de 2016 (ej. 4) · Las cuatro propiedades coligativas de una vez

[[SOL 69:144-317]]

[[IMG img/t8_P8-2.svg 100%]]

### Los detalles del enunciado

- **«no electrolito»**: no se rompe en iones → **i = 1**. Cada molécula es una partícula.
- **«masa molar de 139,30 g/mol»**: me dice cuántos moles son 1,00 g.
- **«en 150 g de agua»**: me dan los **kg de disolvente** directamente (0,150 kg): perfecto para la **molalidad**.
- **«La presión de vapor del agua a 25 °C es 23,76 mmHg»**: es P⁰ del disolvente puro. Para la **disminución** de la presión de vapor uso Raoult.
- **Kf = 1,86 y Ke = 0,52** (°C/m = °C·kg/mol): las constantes del agua.
- **Para Π no da la densidad**: como la disolución es muy diluida, tomo **M ≈ m** (1 kg de agua ≈ 1 L de disolución). Hay que decirlo.

**Datos:** 1,00 g de soluto (M = 139,30) · 150 g de agua · 25 °C · P⁰ = 23,76 mmHg · Kf = 1,86 · Ke = 0,52. **Me piden:** ΔP, ΔTf, ΔTe y Π.

**¿Qué pasa?** Es el problema más «de libro»: el mismo número de partículas provoca las cuatro coligativas a la vez. Calculo **los moles una vez** y luego cada propiedad con su concentración: ΔP con **fracción molar**, ΔT con **molalidad**, Π con **molaridad**.

**Las fórmulas** (diap. 13, 19 y 22):

$$\Delta P = P^0 - P = P^0 - x_{agua}P^0 = x_{soluto} \cdot P^0 \qquad \Delta T_f = K_f \cdot m \qquad \Delta T_e = K_e \cdot m \qquad \Pi = M \cdot R \cdot T$$

(El ΔP sale de Raoult: el agua «pierde» justo la fracción que ocupa el soluto.)

**Lo que vamos a hacer:** Saco los moles de soluto (①) y los moles de agua (②). Con los dos, la fracción molar del soluto y el descenso de presión de vapor (③). Con los moles y los kg de agua, la molalidad (④), y con ella ΔTf (⑤) y ΔTe (⑥). Para Π uso M ≈ m (⑦).

[[PLAN
1,00 g --[① ÷ 139,30]--> 7,179·10⁻³ mol de soluto
150 g de agua --[② ÷ 18,015]--> 8,326 mol de agua
mol soluto / mol totales --[③ x_soluto × P⁰]--> !ΔP
mol soluto / 0,150 kg --[④ molalidad]--> 0,04786 m --[⑤ × Kf]--> !ΔTf
0,04786 m --[⑥ × Ke]--> !ΔTe
M ≈ m --[⑦ × R·T]--> !Π
]]

**① Moles de soluto**

$$n_s = \dfrac{1{,}00\ \text{g}}{139{,}30\ \text{g/mol}} = 7{,}179 \cdot 10^{-3}\ \text{mol}$$

**② Moles de agua**

$$n_{agua} = \dfrac{150\ \text{g}}{18{,}015\ \text{g/mol}} = 8{,}326\ \text{mol}$$

**③ Descenso de la presión de vapor.** Fracción molar del soluto:

$$x_s = \dfrac{7{,}179\cdot 10^{-3}}{8{,}326 + 0{,}00718} = 8{,}615 \cdot 10^{-4}$$

$$\Delta P = x_s \cdot P^0 = 8{,}615\cdot 10^{-4} \cdot 23{,}76\ \text{mmHg} = 2{,}05 \cdot 10^{-2}\ \text{mmHg}$$

**④ Molalidad**

$$m = \dfrac{7{,}179\cdot 10^{-3}\ \text{mol}}{0{,}150\ \text{kg}} = 0{,}04786\ \text{mol/kg}$$

**⑤ Descenso crioscópico**

$$\Delta T_f = 1{,}86 \cdot 0{,}04786 = 8{,}90 \cdot 10^{-2}\ ^\circ\text{C}$$

**⑥ Aumento ebulloscópico**

$$\Delta T_e = 0{,}52 \cdot 0{,}04786 = 2{,}49 \cdot 10^{-2}\ ^\circ\text{C}$$

(El profesor pone 2,50·10⁻²: es el mismo resultado con otro redondeo.)

**⑦ Presión osmótica** (M ≈ m = 0,04786 M; T = 298,15 K; i = 1; R = 0,08206 atm·L/(mol·K), la constante de los gases)

$$\Pi = i\cdot M\cdot R\cdot T = 1 \cdot 0{,}04786\ \dfrac{\text{mol}}{\text{L}} \cdot 0{,}08206\ \dfrac{\text{atm}\cdot\text{L}}{\text{mol}\cdot\text{K}} \cdot 298{,}15\ \text{K} = 1{,}17\ \text{atm}$$

RESULTADO: **ΔP = 2,05·10⁻² mmHg · ΔTf = 8,90·10⁻² °C · ΔTe = 2,49·10⁻² °C · Π = 1,17 atm**

**Lo que tienes que llevarte:**
- **Una sola cuenta de moles y cuatro concentraciones distintas**: x para ΔP, m para ΔT, M para Π.
- Fíjate en lo **pequeños** que son ΔP y ΔT y lo **grande** que es Π: por eso la presión osmótica es la que se usa para medir masas molares de proteínas.

<div class="preg-aviso">🎓 <b>Preguntas de teoría de examen</b> · salen de lo que acabas de hacer</div>

En el P8-2 has calculado **las cuatro propiedades coligativas a la vez** (ΔP, ΔTf, ΔTe y Π) de la misma disolución. Estas preguntas te piden explicar con palabras eso mismo: **qué le hace un soluto a la presión de vapor** y por qué eso sube la Te y baja la Tf (el diagrama de fases del Paso 6), y **cuál hierve o congela antes** comparando cuántas partículas hay.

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

**Explicado paso a paso** (mira el diagrama de fases del Paso 6 del Tipo A):
1. **El diagrama P–T del agua pura** tiene tres curvas que separan sólido, líquido y gas, y se juntan en el **punto triple**. La curva **líquido–vapor** es la presión de vapor a cada temperatura.
2. **Con soluto,** la presión de vapor es **menor** a todas las temperaturas (Raoult): la curva líquido–vapor de la disolución queda **por debajo** de la del agua pura.
3. **Ebullición:** sigo la línea horizontal de **1 atm**. La curva del agua pura la corta a 100 °C. La de la disolución, que está más abajo, tiene que llegar a una T **más alta** para alcanzar 1 atm → **Te sube** (ΔTe).
4. **Congelación:** al bajar la curva líquido–vapor, el punto donde se cruza con la curva sólido–vapor (el punto triple) se mueve **hacia abajo y a la izquierda**, y con él la línea sólido–líquido. Esa línea corta la de 1 atm a una T **más baja** → **Tf baja** (ΔTf).

**En resumen:** la zona del **líquido se hace más ancha por los dos lados**: la disolución sigue líquida a temperaturas a las que el agua pura ya habría hervido o congelado.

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

##### P8-3 · Segundo parcial, 19 de diciembre de 2024 (ej. 2) · ¿Cuánta sal para que el agua hierva 1 °C más?

[[SOL 177:365-422]]

[[IMG img/t8_P8-3.svg 100%]]

### Los detalles del enunciado

- **«cuántos gramos de NaCl»**: es el problema **al revés**: me dan el efecto (ΔTe) y piden la causa (cuánto soluto).
- **«a 1,0 kg de agua»**: kg de disolvente directamente → molalidad sin más cuentas.
- **«aumentase 1,0 °C»**: ΔTe = 1,0 °C.
- **No da Ke del agua**: hay que saberla, **Ke = 0,512 °C·kg/mol** (la da el examen de 2025). Tampoco M(NaCl) = 58,44 g/mol.
- **NaCl → i = 2.** Si no lo pones, te sale el doble de sal.

**Datos:** 1,0 kg de agua · ΔTe = 1,0 °C · Ke = 0,512 · i = 2. **Me piden:** g de NaCl.

**¿Qué pasa?** La fórmula de siempre, pero despejo la molalidad: ΔTe = i·Ke·m → m = ΔTe / (i·Ke). Con la molalidad y el kilo de agua tengo moles, y con la masa molar, gramos.

**Lo que vamos a hacer:** Despejo la molalidad de la fórmula del aumento ebulloscópico (①). Como hay 1,0 kg de agua, eso son los moles (②), y los paso a gramos (③).

[[PLAN
ΔTe = 1,0 °C --[① ÷ (i · Ke)]--> molalidad --[② × 1,0 kg]--> mol de NaCl --[③ × 58,44]--> !g de NaCl
]]

**① Molalidad necesaria**

$$m = \dfrac{\Delta T_e}{i \cdot K_e} = \dfrac{1{,}0}{2 \cdot 0{,}512} = 0{,}977\ \text{mol/kg}$$

**② Moles en 1,0 kg de agua**

$$n = 0{,}977\ \dfrac{\text{mol}}{\text{kg}} \cdot 1{,}0\ \text{kg} = 0{,}977\ \text{mol de NaCl}$$

**③ A gramos**

$$m = 0{,}977\ \text{mol} \cdot 58{,}44\ \text{g/mol} = 57\ \text{g de NaCl}$$

RESULTADO: **≈ 57 g de NaCl**

**Lo que tienes que llevarte:**
- **Problema al revés:** despejo m de ΔT = i·K·m, y luego moles → gramos.
- Las **constantes del agua** te las tienes que saber si no las dan: **Kf = 1,86 y Ke = 0,512 °C·kg/mol**.

##### P8-4 · Segundo parcial, 18 de diciembre de 2025 (ej. 1) · El mito de la sal para cocer el huevo

[[SOL 186:185-262]]

[[IMG img/t8_P8-4.svg 100%]]

### Los detalles del enunciado

- **«una cucharada de sal (NaCl, aprox. 20 g)»**: el soluto, 20 g. NaCl → **i = 2**.
- **«a 1 L de agua»**: el agua pura tiene ρ ≈ 1 g/mL → **1 L de agua ≈ 1 kg**. Lo necesito en kg para la molalidad.
- **«Keb = 0,512 °C·kg/mol»**: Ke del agua (aquí sí la dan).
- **«¿Qué aumento se espera?»**: piden ΔTe, no la Te final (si la piden: 100 + ΔTe).
- La solución no viene en el PDF (es del examen de 2025).

**Datos:** 20 g NaCl · 1 kg de agua · Ke = 0,512 · i = 2. **Me piden:** ΔTe.

**¿Qué pasa?** Directo: gramos → moles → molalidad → ΔTe. Y luego **interpretar**: ¿20 g de sal suben la temperatura lo suficiente como para cocer antes el huevo?

**Lo que vamos a hacer:** Paso los 20 g de sal a moles (①); entre 1 kg de agua es la molalidad (②); y con i = 2 aplico ΔTe = i·Ke·m (③).

[[PLAN
20 g NaCl --[① ÷ 58,44]--> 0,342 mol --[② ÷ 1 kg de agua]--> 0,342 m --[③ × i · Ke]--> !ΔTe
]]

**① Moles de NaCl**

$$n = \dfrac{20\ \text{g}}{58{,}44\ \text{g/mol}} = 0{,}342\ \text{mol}$$

**② Molalidad**

$$m = \dfrac{0{,}342\ \text{mol}}{1\ \text{kg}} = 0{,}342\ \text{mol/kg}$$

**③ Aumento ebulloscópico**

$$\Delta T_e = 2 \cdot 0{,}512 \cdot 0{,}342 = 0{,}35\ ^\circ\text{C}$$

RESULTADO: **la Te sube solo ≈ 0,35 °C** (de 100 a 100,35 °C): el mito es falso, el huevo tarda prácticamente lo mismo

**Lo que tienes que llevarte:**
- **1 L de agua ≈ 1 kg** (agua pura, densidad 1).
- Las coligativas con concentraciones normales dan **efectos pequeños** (décimas de grado). Para subir 1 °C hacen falta 57 g por litro (P8-3).

## Tipo B · Masa molar (o fórmula) con una propiedad coligativa

**Cómo reconocerlo:** te dan **los gramos** de una sustancia desconocida, **cuánto disolvente** y **un dato coligativo** (ΔT o Π), y te piden **la masa molar**, o cuántos átomos tiene la molécula, o la fórmula molecular, o si «puede ser» un compuesto.

**La idea:** la coligativa cuenta **partículas** → me da los **moles**. La balanza me da los **gramos**. Gramos ÷ moles = **masa molar**.

### La teoría que necesitas para este tipo (explicada desde cero)

Es la **misma física del tipo A**, pero **al revés**: no te piden el ΔT, te lo dan, y con él descubres **qué sustancia es**.

#### La idea en una frase

> **La coligativa me dice cuántos moles hay; la balanza, cuántos gramos. Gramos ÷ moles = masa molar.**

[[IMG img/t8_TB_canicas.svg 100%]]

**Por qué funciona:** la coligativa cuenta partículas y le da igual quiénes son (tipo A, paso 2). Así que, midiendo cuánto baja la Tf, sé **cuántos moles** de partículas hay, **sin saber qué es la sustancia**. Es como un saco de canicas: lo peso (gramos), alguien me dice cuántas canicas hay (moles), y divido para saber lo que pesa una.

#### El ejemplo del dibujo, paso a paso

Disuelvo **3,00 g** de una sustancia X en **100 g de agua** y congela a **−0,310 °C**.
1. **¿Cuánto ha bajado?** ΔTf = 0 − (−0,310) = 0,310 °C.
2. **¿Qué molalidad hace eso?** m = ΔTf / Kf = 0,310 / 1,86 = 0,1667 mol/kg.
3. **¿Cuántos moles hay?** En 0,100 kg de agua: 0,1667 · 0,100 = 0,01667 mol.
4. **Masa molar:** 3,00 g / 0,01667 mol = **180 g/mol**. Es la glucosa.

$$M_{molar} = \dfrac{\text{gramos (balanza)}}{\text{moles (coligativa)}}$$

#### Tres cosas que tienes que saber

- **Con Π es igual,** pero sale la **molaridad**: moles = M × litros de disolución. ⚠️ (No viene en las diapositivas, pero es útil saberlo.) La Π se usa para moléculas **grandes** (proteínas): con muy pocos moles el ΔT sería diminuto, pero la Π aún se mide bien.
- **Si es una sal, ojo con i.** La coligativa cuenta **iones**. Si la sal da 2 iones y te olvidas, la masa molar te sale **la mitad**. Así se resuelven los «¿puede ser el compuesto X?» (P8-8).
- **Si no te dan la K del disolvente,** se calibra: primero con un soluto conocido (sacas K), luego con el desconocido (sacas M) (P8-5).

**Recuerda:** coligativa → moles; balanza → gramos; dividir → masa molar.

### Antes de los problemas: las herramientas de cálculo

No es química nueva: son las cuentas y los trucos que vas a necesitar para los problemas de este tipo.

**1. Masa molar = gramos ÷ moles.** Si sé cuántos gramos he pesado y cuántos moles son, la masa molar sale sola. La coligativa me da los moles.

**2. Calibrar el disolvente** (P8-5): si no te dan la K del disolvente, te dan **un experimento con un soluto conocido**. Con él sacas la K, y con esa K haces el desconocido. Es como pesar primero algo conocido para comprobar la balanza.

**3. «¿Cuántos átomos tiene la molécula?»** (azufre S_n, fósforo P_n): masa molar de la molécula ÷ masa molar de un átomo = n.

**4. Fórmula empírica y molecular** (Tema 2, combustión): la combustión da la **fórmula empírica** (la proporción, CH₂O…). La coligativa da la **masa molar**. Masa molar ÷ masa de la fórmula empírica = cuántas veces se repite.

**5. «¿Puede ser el compuesto X?»:** calcula la masa molar con los datos, súmala para X **y piensa en su i**: si X es una sal, la masa molar «aparente» sale **dividida** entre i. Compara las dos.

### La historia, momento a momento

1. **Peso** una sustancia que no sé qué es (gramos).
2. **La disuelvo** en una cantidad conocida de disolvente.
3. **Mido** cuánto baja la Tf (o sube la Te, o la Π).
4. **Pienso hacia atrás:** ese ΔT lo ha hecho un número de partículas. Partículas = moles. Gramos ÷ moles = masa molar: ya sé **cuánto pesa cada molécula** sin haberla visto.

**Qué pienso en cada momento:**
- En **3**: ¿qué fórmula? Despejo **la concentración** (m o M), no la masa molar directamente.
- En **4**: concentración × kg (o × L) = moles. Y ¿es electrolito? Si lo es, esos moles son de **partículas**, no de compuesto.

**El plan de siempre:**

[[PLAN
ΔT  ó  Π --[① ÷ (i·K)  ó  ÷ (i·R·T)]--> m  ó  M --[② × kg de disolvente  ó  × L]--> mol --[③ g ÷ mol]--> !masa molar
]]

##### P8-5 · Segundo parcial, 13 de enero de 2015 (ej. 2) · Masa molar con un disolvente desconocido (calibrar Kf)

[[SOL 52:456-581]]

[[IMG img/t8_P8-5.svg 100%]]

### Los detalles del enunciado

- **«un disolvente que tiene un punto de congelación de 30,16 °C»**: **no es agua**, y **no me dan su Kf**. Eso cambia todo: primero tengo que **averiguar Kf**.
- **«0,617 g de p-diclorobenceno (M 147,00 g/mol)»**: una sustancia **conocida**. Sirve para **calibrar**: como sé sus moles y mido su ΔTf, despejo Kf.
- **«en 10,00 g del disolvente»**: 0,01000 kg (para la molalidad). Las dos disoluciones usan la misma cantidad de disolvente.
- **«27,81 °C» y «26,47 °C»**: las temperaturas de congelación de las dos disoluciones. Los descensos son 30,16 − 27,81 = 2,35 °C y 30,16 − 26,47 = 3,69 °C.
- Son compuestos orgánicos en un disolvente orgánico: **i = 1** (no se rompen en iones).

**Datos:** Tf puro = 30,16 °C · conocido: 0,617 g, M = 147,00, Tf = 27,81 °C · desconocido: 0,526 g, Tf = 26,47 °C · 10,00 g de disolvente. **Me piden:** M del desconocido.

**¿Qué pasa?** Es como calibrar una balanza con una pesa conocida: con el p-diclorobenceno **mido cuánto baja la Tf por cada mol/kg** (eso es Kf). Luego, con el desconocido, uso esa Kf para saber cuántos moles hay, y con los gramos saco la masa molar.

**Lo que vamos a hacer:** Con el p-diclorobenceno: moles (①), molalidad (②) y Kf = ΔTf / m (③). Con el desconocido: molalidad = ΔTf / Kf (④), moles (⑤) y masa molar = g / mol (⑥).

[[PLAN
0,617 g / 147,00 --[① mol]--> 4,197·10⁻³ mol --[② ÷ 0,01000 kg]--> 0,4197 m --[③ Kf = 2,35 / m]--> Kf = 5,60
3,69 °C --[④ ÷ Kf]--> 0,659 m --[⑤ × 0,01000 kg]--> 6,59·10⁻³ mol --[⑥ 0,526 g ÷ mol]--> !masa molar
]]

**① Moles de p-diclorobenceno**

$$n = \dfrac{0{,}617\ \text{g}}{147{,}00\ \text{g/mol}} = 4{,}197 \cdot 10^{-3}\ \text{mol}$$

**② Su molalidad**

$$m = \dfrac{4{,}197\cdot 10^{-3}\ \text{mol}}{0{,}01000\ \text{kg}} = 0{,}4197\ \text{mol/kg}$$

**③ Kf del disolvente** (ΔTf = 30,16 − 27,81 = 2,35 °C)

$$K_f = \dfrac{\Delta T_f}{m} = \dfrac{2{,}35}{0{,}4197} = 5{,}60\ ^\circ\text{C}\cdot\text{kg/mol}$$

**④ Molalidad del desconocido** (ΔTf = 30,16 − 26,47 = 3,69 °C)

$$m = \dfrac{3{,}69}{5{,}60} = 0{,}659\ \text{mol/kg}$$

**⑤ Sus moles**

$$n = 0{,}659\ \dfrac{\text{mol}}{\text{kg}} \cdot 0{,}01000\ \text{kg} = 6{,}59 \cdot 10^{-3}\ \text{mol}$$

**⑥ Masa molar**

$$M = \dfrac{0{,}526\ \text{g}}{6{,}59 \cdot 10^{-3}\ \text{mol}} = 79{,}8\ \text{g/mol}$$

RESULTADO: **M ≈ 79,8 g/mol**

**Lo que tienes que llevarte:**
- **Si no te dan la constante (Kf o Ke), habrá una sustancia conocida para calibrarla.**
- Atajo: como el disolvente es el mismo y la misma cantidad, **los moles son proporcionales a ΔTf**: n_desc = n_conocido · 3,69/2,35. Sale igual.

##### P8-6 · 1ª convocatoria, 5 de febrero de 2021 (ej. 2) · ¿Cuántos átomos tiene la molécula de azufre?

[[SOL 133:182-282]]

[[IMG img/t8_P8-6.svg 100%]]

### Los detalles del enunciado

- **«se reduce 0,810 °C por encima del punto de ebullición»**: es una **errata**: quiere decir que **hierve 0,810 °C por encima** (aumenta). Un soluto **siempre sube** la Te. ΔTe = 0,810 °C.
- **«3,24 g de azufre en 40,0 g de benceno»**: soluto y kg de disolvente (0,0400 kg).
- **«Ke para el benceno es de 2,53»**: la constante del disolvente (no es agua).
- **«número de átomos de S en una molécula de azufre disuelto»**: el azufre no se disuelve como átomos sueltos, sino como moléculas S_n. Me piden **n**. Por eso no puedo usar M = 32: primero saco la **masa molar de la molécula** y luego la divido entre 32.
- **i = 1** (molécula, no iones).

**Datos:** 3,24 g de S · 40,0 g de benceno · ΔTe = 0,810 °C · Ke = 2,53 · M(S) = 32. **Me piden:** n de S_n.

**¿Qué pasa?** El termómetro cuenta **moléculas** de azufre, no átomos. Con ΔTe saco cuántos moles de moléculas hay; con los gramos, la masa molar de cada molécula; y viendo cuántas veces cabe 32 en ella, cuántos átomos tiene.

**Lo que vamos a hacer:** Despejo la molalidad (①), saco los moles de moléculas (②), la masa molar (③) y la divido entre 32 (④).

[[PLAN
ΔTe = 0,810 °C --[① ÷ Ke]--> 0,320 m --[② × 0,0400 kg]--> 0,0128 mol de S_n --[③ 3,24 g ÷ mol]--> 253 g/mol --[④ ÷ 32]--> !n (átomos por molécula)
]]

**① Molalidad**

$$m = \dfrac{0{,}810}{2{,}53} = 0{,}320\ \text{mol/kg}$$

**② Moles de moléculas de azufre**

$$n = 0{,}320\ \dfrac{\text{mol}}{\text{kg}} \cdot 0{,}0400\ \text{kg} = 0{,}0128\ \text{mol}$$

**③ Masa molar de la molécula**

$$M = \dfrac{3{,}24\ \text{g}}{0{,}0128\ \text{mol}} = 253\ \text{g/mol}$$

**④ Átomos por molécula**

$$n = \dfrac{253}{32} = 7{,}9 \approx 8$$

RESULTADO: **8 átomos de S por molécula: S₈**

**Lo que tienes que llevarte:**
- Las coligativas cuentan **las partículas tal como están en la disolución** (aquí moléculas S₈).
- **Lee con cuidado**: un soluto siempre **sube** la Te y **baja** la Tf, aunque el enunciado tenga una errata.

##### P8-7 · 3ª convocatoria, 22 de octubre de 2024 (ej. 4) · Del ascenso de la Te al descenso de la Tf (dietil éter)

[[SOL 174:556-653]]

[[IMG img/t8_P8-7.svg 100%]]

### Los detalles del enunciado

- **«sustancia no volátil»**: no aporta presión de vapor (vale Raoult con el disolvente solo) e **i = 1**.
- **«10,6 g en 740 g de dietil éter»**: gramos de soluto y **0,740 kg** de disolvente.
- **«su punto de ebullición aumenta 0,284 °C»**: ΔTe = 0,284 °C.
- **Ke = 2,11 y Kf = 1,79**: las dos constantes del **éter** (no del agua).
- **Dos preguntas**: ΔTf esperado y la masa molar. **Las dos salen de la misma molalidad.**

**Datos:** 10,6 g · 0,740 kg de éter · ΔTe = 0,284 °C · Ke = 2,11 · Kf = 1,79. **Me piden:** ΔTf y M.

**¿Qué pasa?** La molalidad es **una sola** (es la misma disolución). Con ΔTe la saco, y con ella hago las dos cosas: ΔTf = Kf·m, y moles → masa molar.

**Lo que vamos a hacer:** Saco la molalidad con el aumento ebulloscópico (①). Con ella, el descenso crioscópico (②). Y con los kg de éter, los moles (③) y la masa molar (④).

[[PLAN
ΔTe = 0,284 °C --[① ÷ Ke]--> 0,1346 m --[② × Kf]--> !ΔTf
0,1346 m --[③ × 0,740 kg]--> 0,0996 mol --[④ 10,6 g ÷ mol]--> !masa molar
]]

**① Molalidad**

$$m = \dfrac{0{,}284}{2{,}11} = 0{,}1346\ \text{mol/kg}$$

**② Descenso crioscópico**

$$\Delta T_f = 1{,}79 \cdot 0{,}1346 = 0{,}241\ ^\circ\text{C}$$

**③ Moles de soluto**

$$n = 0{,}1346\ \dfrac{\text{mol}}{\text{kg}} \cdot 0{,}740\ \text{kg} = 0{,}0996\ \text{mol}$$

**④ Masa molar**

$$M = \dfrac{10{,}6\ \text{g}}{0{,}0996\ \text{mol}} = 106\ \text{g/mol}$$

RESULTADO: **la Tf bajará 0,241 °C · M ≈ 106 g/mol**

**Lo que tienes que llevarte:**
- **De una coligativa a otra** pasando por la molalidad: ΔTf / ΔTe = Kf / Ke (aquí 0,284 · 1,79/2,11 = 0,241, directo).

##### P8-8 · 1ª convocatoria, 22 de enero de 2026 (ej. 2) · ¿Es nitrato de talio(I)?

[[SOL 190:255-374]]

[[IMG img/t8_P8-8.svg 100%]]

### Los detalles del enunciado

- **«Se cree que … es nitrato de talio(I)»**: TlNO₃ → Tl⁺ + NO₃⁻. La pregunta es **comprobarlo**: calculo lo que **debería** congelar si lo fuera y lo comparo con lo medido.
- **«0,750 g de polvo disuelto en 50,0 g de agua»**: soluto y 0,0500 kg de disolvente.
- **«−0,130 °C»**: ΔTf medido = 0,130 °C.
- **«Suponiendo que es un electrolito fuerte»**: se disocia del todo, **i = 2** (también para calcular la masa molar después).
- **«masa molecular del compuesto»**: la de verdad, con el dato medido.
- **«ρ disolución = 1,015 g/mL»**: solo para **Π**, que va con litros de disolución.

**Datos:** 0,750 g · 50,0 g de agua · ΔTf = 0,130 °C · M(TlNO₃) = 226 · Kc = 1,86 · i = 2 · ρ = 1,015 g/mL. **Me piden:** ¿es TlNO₃?, M y Π.

**¿Qué pasa?** Si fuera TlNO₃ (M = 226), 0,750 g serían unos moles concretos y la Tf bajaría una cantidad concreta. Si la Tf baja **menos**, es que hay **menos partículas**, o sea, la sustancia pesa **más** por mol.

**Lo que vamos a hacer:** Calculo el ΔTf que daría el TlNO₃ (①) y lo comparo con el medido (②). Con el ΔTf medido y i = 2 saco la molalidad real (③), los moles (④) y la masa molar (⑤). Para Π, saco el volumen de disolución con la densidad (⑥) y aplico Π = i·M·R·T (⑦).

[[PLAN
0,750 g ÷ 226 --[① ÷ 0,0500 kg · × 2·1,86]--> ΔTf esperado 0,247 °C --[② comparo con 0,130]--> !no es TlNO₃
0,130 °C --[③ ÷ (2·1,86)]--> 0,0349 m --[④ × 0,0500 kg]--> 1,75·10⁻³ mol --[⑤ 0,750 g ÷ mol]--> !M
50,75 g de disolución --[⑥ ÷ 1,015 g/mL]--> 50,0 mL --[⑦ Π = i·(n/V)·R·T]--> !Π
]]

**① ΔTf si fuera TlNO₃**

$$n = \dfrac{0{,}750}{226} = 3{,}32\cdot 10^{-3}\ \text{mol} \qquad m = \dfrac{3{,}32\cdot 10^{-3}}{0{,}0500} = 0{,}0664\ \text{mol/kg}$$

$$\Delta T_f = i \cdot K_f \cdot m = 2 \cdot 1{,}86 \cdot 0{,}0664 = 0{,}247\ ^\circ\text{C} \ \ (\text{congelaría a} \approx -0{,}25\ ^\circ\text{C})$$

**② Comparo:** se mide −0,130 °C, **casi la mitad**. Hay menos partículas de las que habría con TlNO₃ → **no es TlNO₃**. (El profesor pone −0,26 °C; con estos datos sale −0,25 °C. La conclusión es la misma.)

**③ Molalidad real** (con i = 2, porque se supone electrolito fuerte)

$$m = \dfrac{\Delta T_f}{i \cdot K_f} = \dfrac{0{,}130}{2 \cdot 1{,}86} = 0{,}0349\ \text{mol/kg}$$

**④ Moles**

$$n = 0{,}0349 \cdot 0{,}0500 = 1{,}75 \cdot 10^{-3}\ \text{mol}$$

**⑤ Masa molar**

$$M = \dfrac{0{,}750\ \text{g}}{1{,}75\cdot 10^{-3}\ \text{mol}} = 429\ \text{g/mol}$$

**⑥ Volumen de la disolución** (masa total = 50,0 g de agua + 0,750 g de soluto)

$$V = \dfrac{50{,}75\ \text{g}}{1{,}015\ \text{g/mL}} = 50{,}0\ \text{mL} = 0{,}0500\ \text{L}$$

**⑦ Presión osmótica** (T = 298,15 K; R = 0,08206 atm·L/(mol·K), la constante de los gases)

$$\Pi = i\cdot M\cdot R\cdot T = 2 \cdot \dfrac{1{,}75\cdot 10^{-3}}{0{,}0500} \cdot 0{,}08206 \cdot 298{,}15 = 1{,}71\ \text{atm}$$

RESULTADO: **no es TlNO₃ (congelaría a −0,25 °C) · M ≈ 429 g/mol · Π ≈ 1,71 atm**

**Lo que tienes que llevarte:**
- **«¿Puede ser X?»** → calcula lo que daría X y compáralo con lo medido.
- Para **Π** necesitas **litros de disolución**: masa total (soluto + disolvente) ÷ densidad.

##### P8-9 · Convocatoria de febrero, 6 de febrero de 2012 (ej. 4) · Fórmula molecular: combustión + presión osmótica

[[SOL 25:623-776]]

[[IMG img/t8_P8-9.svg 100%]]

### Los detalles del enunciado

- **«sustancia A no electrolítica que contiene C, H, O y N»**: i = 1 y solo esos cuatro elementos. El **O no se mide**: sale **por diferencia** (100 % − los demás).
- **a) «combustión completa de 2,175 g de A produjo 3,94 g de CO₂ y 1,89 g de H₂O»**: todo el C acaba en CO₂ y todo el H en H₂O (Tema 7). De ahí %C y %H.
- **b) «1,873 g de A produjeron 0,436 g de NH₃»**: todo el N acaba en NH₃. **Otra muestra con otra masa**: por eso trabajo con **porcentajes**, no con gramos.
- **c) «3,2 g de A en 100 mL de agua … 5,2 atm a 25 °C»**: la coligativa para la **masa molar**. Tomo V ≈ 100 mL de disolución (diluida).
- Las masas atómicas que da: C 12,01; N 14,01; O 16,00; H 1,01.

**Datos:** combustión 2,175 g → 3,94 g CO₂ y 1,89 g H₂O · 1,873 g → 0,436 g NH₃ · 3,2 g en 0,100 L → Π = 5,2 atm, 298,15 K. **Me piden:** fórmula molecular.

**¿Qué pasa?** Dos partes que no se mezclan hasta el final:
- **Tema 7 (análisis elemental):** con los productos saco el % de cada elemento → **fórmula empírica** (la proporción más simple).
- **Tema 8:** con Π saco la **masa molar** de verdad. Masa molar ÷ masa de la fórmula empírica = cuántas veces se repite.

**Lo que vamos a hacer:** Saco %C (①), %H (②), %N (③) y %O por diferencia (④). Con los % hago la fórmula empírica (⑤). Con Π saco los moles en la disolución (⑥) y la masa molar (⑦). Divido entre la masa de la empírica y multiplico (⑧).

[[PLAN
3,94 g CO₂ --[① C: ×12,01/44,01 ÷ 2,175]--> %C · 1,89 g H₂O --[② H: ×2·1,01/18,02 ÷ 2,175]--> %H
0,436 g NH₃ --[③ N: ×14,01/17,04 ÷ 1,873]--> %N --[④ 100 − resto]--> %O --[⑤ ÷ masa atómica, ÷ el menor]--> C₃H₇NO
Π = 5,2 atm --[⑥ n = Π·V/(R·T)]--> 0,02125 mol --[⑦ 3,2 g ÷ mol]--> 150,6 g/mol --[⑧ ÷ 73,1 → ×2]--> !C₆H₁₄N₂O₂
]]

**① % de C** (cada CO₂ lleva un C)

$$m_C = 3{,}94 \cdot \dfrac{12{,}01}{44{,}01} = 1{,}075\ \text{g} \qquad \%C = \dfrac{1{,}075}{2{,}175}\cdot 100 = 49{,}43\ \%$$

**② % de H** (cada H₂O lleva dos H)

$$m_H = 1{,}89 \cdot \dfrac{2 \cdot 1{,}01}{18{,}02} = 0{,}2119\ \text{g} \qquad \%H = \dfrac{0{,}2119}{2{,}175}\cdot 100 = 9{,}74\ \%$$

**③ % de N** (cada NH₃ lleva un N; M(NH₃) = 17,04)

$$m_N = 0{,}436 \cdot \dfrac{14{,}01}{17{,}04} = 0{,}3585\ \text{g} \qquad \%N = \dfrac{0{,}3585}{1{,}873}\cdot 100 = 19{,}14\ \%$$

**④ % de O** (por diferencia)

$$\%O = 100 - 49{,}43 - 9{,}74 - 19{,}14 = 21{,}69\ \%$$

**⑤ Fórmula empírica** (en 100 g: gramos ÷ masa atómica, y divido todo entre el más pequeño)

| | C | H | N | O |
|---|---|---|---|---|
| g en 100 g | 49,43 | 9,74 | 19,14 | 21,69 |
| mol | 4,116 | 9,645 | 1,366 | 1,356 |
| ÷ 1,356 | 3,04 | 7,11 | 1,01 | 1 |
| redondeo | **3** | **7** | **1** | **1** |

Fórmula empírica **C₃H₇NO**, que pesa 3·12,01 + 7·1,01 + 14,01 + 16,00 = **73,1 g/mol**.

**⑥ Moles a partir de Π** (i = 1, V = 0,100 L, T = 298,15 K)

$$n = \dfrac{\Pi \cdot V}{R \cdot T} = \dfrac{5{,}2 \cdot 0{,}100}{0{,}08206 \cdot 298{,}15} = 0{,}02125\ \text{mol}$$

**⑦ Masa molar**

$$M = \dfrac{3{,}2\ \text{g}}{0{,}02125\ \text{mol}} = 150{,}6\ \text{g/mol}$$

**⑧ ¿Cuántas veces la empírica?**

$$\dfrac{150{,}6}{73{,}1} = 2{,}06 \approx 2 \quad\Rightarrow\quad (\text{C}_3\text{H}_7\text{NO})_2 = \text{C}_6\text{H}_{14}\text{N}_2\text{O}_2$$

RESULTADO: **C₆H₁₄N₂O₂** (M = 146,2 g/mol)

**Lo que tienes que llevarte:**
- **Análisis elemental → fórmula empírica; coligativa → masa molar → fórmula molecular.**
- Si los datos vienen de **muestras distintas**, trabaja con **porcentajes**.

## Tipo C · Mezcla de dos solutos

**Cómo reconocerlo:** hay **dos solutos** en la misma disolución, te dan su **masa total** y **un dato coligativo**, y te piden **cuánto hay de cada uno** (gramos o %). Es el mismo truco de las mezclas del Tema 7: **una x y dos pistas**.

- **Pista 1 (la balanza):** g del primero + g del segundo = masa total → si el primero es x, el segundo es total − x.
- **Pista 2 (la coligativa):** cuenta las partículas **de los dos juntos** → partículas del 1.º + partículas del 2.º = total. **Ojo con la i de cada uno** (la sal cuenta doble).

### La teoría que necesitas para este tipo (explicada desde cero)

#### La idea en una frase

> **La coligativa no sabe quién es quién: cuenta TODAS las partículas de TODOS los solutos juntos.**

[[IMG img/t8_TC_portero.svg 100%]]

Imagínate a un portero de discoteca que solo cuenta **cabezas**. Entran 4 personas solas (sacarosa, i = 1) y 3 parejas (NaCl, que se rompe en 2 iones). El portero cuenta 4 + 3·2 = **10**. No sabe cuántas eran parejas y cuántas solas. Eso es lo que hace un ΔT o una Π.

La diapositiva 25 lo dice así: con mezclas, **se suman las concentraciones de todos los solutos**:

$$\Delta T_f = K_f\sum m_i \qquad \Pi = R\,T\sum M_i$$

#### Ejemplo

0,10 mol de sacarosa + 0,10 mol de NaCl en 1 kg de agua:
- partículas: 0,10 (sacarosa) + 2 · 0,10 (Na⁺ y Cl⁻) = **0,30 mol**;
- ΔTf = 1,86 · 0,30 = **0,558 °C** → congela a −0,558 °C.

#### ¿Y si no sé cuánto hay de cada uno?

Es lo que piden los problemas. Hay **dos incógnitas** (cuánto de cada uno), así que necesito **dos pistas**:
1. **La balanza:** g del 1.º + g del 2.º = masa total. Si el primero es x, el segundo es total − x.
2. **La coligativa:** partículas del 1.º + partículas del 2.º = partículas totales (con la i de cada uno).

Con las dos, una ecuación con una sola x.

**Recuerda:** partículas totales = i₁·n₁ + i₂·n₂.

### Antes de los problemas: las herramientas de cálculo

No es química nueva: son las cuentas y los trucos que vas a necesitar para los problemas de este tipo.

**1. Las partículas se suman:** la coligativa no distingue qué es cada partícula. Si hay dos solutos, el ΔT o la Π lo hacen **todas juntas**:

$$\text{partículas totales} = i_1\,n_1 + i_2\,n_2$$

**2. Dos incógnitas, dos ecuaciones** (matemáticas, como las mezclas del Tema 7): llamo **x** a los gramos del primero; el segundo es **(total − x)**. Paso cada uno a moles (÷ su masa molar) y los meto en la suma de partículas.

**3. Despejar una x en una ecuación lineal:** quita los denominadores, junta las x a un lado, despeja. Comprueba que sale **entre 0 y la masa total**.

### La historia, momento a momento

1. **Echo los dos solutos** (masa total conocida, pero no sé cuánto hay de cada uno).
2. **Se disuelven:** la sal se rompe en iones; el azúcar o el alcohol, no. Todas las partículas del agua están ahora «distraídas» por los dos.
3. **Mido** la coligativa: me dice **cuántas partículas hay en total**.
4. **Reparto:** busco cuántos gramos de cada uno dan **justo** ese número de partículas y suman la masa total.

**Qué pienso en cada momento:**
- En **2**: la i de **cada** soluto.
- En **3**: de la coligativa saco **mol de partículas totales**.
- En **4**: x y total − x → partículas de cada → suma = total.

**El plan de siempre:**

[[PLAN
dato coligativo --[① ÷ (R·T)  ó  ÷ K · × kg]--> mol de partículas totales
x = g del 1.º --[② partículas del 1.º + partículas del 2.º = total]--> !g de cada uno
]]

##### P8-10 · Segundo parcial, 14 de enero de 2014 (ej. 4) y 1ª convocatoria, 1 de febrero de 2017 (ej. 2) · NaCl + sacarosa por presión osmótica

[[SOL 43:639-737]]

[[SOL|Versión de 2017 (la misma, con M(sacarosa) = 342,30)| 80:357-462]]

[[IMG img/t8_P8-10.svg 100%]]

### Los detalles del enunciado

- **«250 mL de una disolución»**: el volumen de **disolución** → directo para la molaridad (0,250 L).
- **«10,2 g de una mezcla de NaCl y sacarosa»**: la **balanza** (pista 1).
- **«presión osmótica de 7,32 atm a 23 °C»**: la **coligativa** (pista 2). T = 23 + 273,15 = **296,15 K** (no 298).
- **El NaCl se rompe en Na⁺ y Cl⁻: i = 2. La sacarosa (C₁₂H₂₂O₁₁) no se disocia: i = 1.** Esta diferencia es lo que permite separar los dos.
- **M(sacarosa)**: en 2014 pone 343,30 y en 2017 342,30 (la buena es 342,30). Casi no cambia el resultado.
- **«porcentaje en masa de NaCl en la mezcla»**: % sobre los 10,2 g de sólido, no sobre la disolución.

**Datos:** 10,2 g de mezcla · 0,250 L · Π = 7,32 atm · T = 296,15 K. **Me piden:** % de NaCl.

**¿Qué pasa?** La presión osmótica no distingue: me dice **cuántas partículas hay en total**. Cada gramo de NaCl da muchas más partículas que un gramo de sacarosa (masa molar pequeña y además se rompe en dos). Con la x reparto los 10,2 g para que salgan justo esas partículas.

**Lo que vamos a hacer:** Con Π saco la concentración total de partículas y, con el volumen, los moles de partículas (①). Llamo x a los gramos de NaCl; la sacarosa es 10,2 − x (②); escribo las partículas de cada uno y las sumo (③); despejo x (④) y saco el % (⑤).

[[PLAN
Π = 7,32 atm --[① n = Π·V/(R·T)]--> 0,07530 mol de partículas
x = g de NaCl --[② balanza]--> sacarosa = 10,2 − x --[③ 2·x/58,44 + (10,2 − x)/343,30 = 0,07530]--> ecuación --[④ despejo]--> x = 1,46 g --[⑤ ÷ 10,2 · 100]--> !% NaCl
]]

**① Moles de partículas totales**

$$n = \dfrac{\Pi \cdot V}{R \cdot T} = \dfrac{7{,}32 \cdot 0{,}250}{0{,}08206 \cdot 296{,}15} = 0{,}07530\ \text{mol de partículas}$$

**②a · Lo que no sé lo llamo x**

$$\text{g de NaCl} = x$$

**②b · La sacarosa sale de la balanza**

$$\text{g de sacarosa} = 10{,}2 - x$$

**③a · Partículas que da el NaCl** (mol de NaCl × 2)

$$2 \cdot \dfrac{x}{58{,}44}$$

**③b · Partículas que da la sacarosa** (× 1)

$$\dfrac{10{,}2 - x}{343{,}30}$$

**③c · La suma es el total de ①**

$$2 \cdot \dfrac{x}{58{,}44} + \dfrac{10{,}2 - x}{343{,}30} = 0{,}07530$$

**④a · Hago las divisiones.** 2/58,44 = 0,034223. 10,2/343,30 = 0,029712 y 1/343,30 = 0,0029129:

$$0{,}034223\,x + 0{,}029712 - 0{,}0029129\,x = 0{,}07530$$

**④b · Junto las x** (0,034223 − 0,0029129 = 0,031310)

$$0{,}031310\,x = 0{,}07530 - 0{,}029712 = 0{,}045588$$

**④c · Despejo**

$$x = \dfrac{0{,}045588}{0{,}031310} = 1{,}456\ \text{g de NaCl}$$

**⑤ Porcentaje**

$$\%\ \text{NaCl} = \dfrac{1{,}456}{10{,}2}\cdot 100 = 14{,}3\ \%$$

RESULTADO: **14,3 % de NaCl** (y 85,7 % de sacarosa)

⚠️ En la versión de **2017** el profesor pone **15,3 %**, pero con M(sacarosa) = 342,30 sale también **14,3 %** (x = 1,454 g). Parece una errata de la solución.

**Lo que tienes que llevarte:**
- **Mezcla de dos solutos = una x**: la balanza da la masa del otro; la coligativa da las partículas totales.
- **Cada soluto con su i**: la sal cuenta **doble** en las partículas.

##### P8-11 · Seminario 4, grupo A (problema 1) · Refrigerante: etilenglicol + metanol por descenso crioscópico

@@SEM4_A1@@
