Teoría de cada tipo de problema del Tema 7, «explicada desde cero» (como en los temas 8 y 9).
build_t7_planteamientos.py mete cada bloque justo debajo del título de su tipo:
1A, 1B (apartado 1), 3A, 3B (apartado 3), 4A (apartado 4) y R1…R7 (los 7 tipos de redox).
Dentro de cada bloque: @T@ = «La teoría que necesitas…», @H@ = «Antes de los problemas: las herramientas
de cálculo», @M@ = «La historia, momento a momento». Los dibujos: labspecs_t7_tipos.py → img/t7_*.svg

@@ 1A
@T@

En este tipo hay **una mezcla de dos sustancias que reaccionan las dos a la vez**, y no sabes cuánto hay de cada una. Vamos poco a poco.

###### Paso 1 · La idea en una frase

> **Cada sustancia de la mezcla reacciona por su cuenta, con su propia reacción. Lo que mides al final es la suma de lo que ha hecho cada una.**

###### Paso 2 · ¿Consecutivas o simultáneas? (lo explicó en clase)

Cuando hay varias reacciones, lo primero es saber cómo van entre ellas. El profesor lo dijo así:

[[IMG img/t7_T1A_carriles.svg 100%]]

- **Consecutivas** (en fila): el producto de una es el reactivo de la siguiente, A → B → C. **Se pueden sumar** y trabajar con la reacción neta. Lo que se forma y se gasta por el camino (B) es un **intermedio**.
- **Simultáneas** (en paralelo): son **independientes**, aunque compartan reactivo (O₂, HCl) o producto (CO₂, H₂). **No se pueden sumar.** Si las sumas, estás diciendo que reacciona una de una por cada una de la otra, y eso es mentira.

**En este tipo las reacciones son siempre simultáneas:** el Fe y el Al de una aleación reaccionan con el HCl cada uno a su ritmo. Por eso escribes **una reacción por cada componente**.

###### Paso 3 · ¿Cómo saco cuánto hay de cada uno? (el ejemplo del dibujo)

[[IMG img/t7_T1A_mezcla.svg 100%]]

1. No sé cuánto hay de cada metal. Llamo **x** a los gramos de uno. Como el total es 10,0 g, **el otro es 10,0 − x**. Así, con una sola letra lo tengo todo.
2. Cada uno, por su reacción, da H₂. **¡Ojo, distinto!** 1 Fe da 1 H₂, pero 1 Al da 1,5 H₂ (porque el Al forma AlCl₃ y el Fe forma FeCl₂).
3. Lo que **mido** es el H₂ total. Esa es **la cosa en común** con la que monto la ecuación.

**Ejemplo con números.** Si se recogen 0,400 mol de H₂:

$$\frac{x}{55{,}85}+1{,}5\cdot\frac{10{,}0-x}{26{,}98}=0{,}400$$

$$0{,}01790\,x + 0{,}5560 - 0{,}05560\,x = 0{,}400 \;\Rightarrow\; 0{,}03770\,x = 0{,}156 \;\Rightarrow\; x = 4{,}14\ \text{g de Fe}$$

Y de Al: 10,0 − 4,14 = 5,86 g. ⚠️ (los números del ejemplo son inventados; el método es el de los problemas de examen)

**Recuerda en tres líneas:**
1. Una reacción **por cada componente**, nunca sumadas.
2. **x** y **(total − x)**.
3. La ecuación sale de **lo que tienen en común** (gas, precipitado, ácido gastado…).

@H@

**1. Gramos ↔ moles:** n = m / M. Te harán falta las masas molares de los dos componentes.

**2. Coeficientes de cada reacción.** Ajusta **cada una por separado** (por tanteo). Fíjate en la sal que forma cada metal: Fe → FeCl₂ (Fe²⁺), Al → AlCl₃ (Al³⁺), Zn → ZnCl₂, Mg → MgCl₂.

**3. Gases.** Si te dan el volumen del gas, pásalo a moles con **PV = nRT** (R = 0,08206 atm·L/(mol·K), T en K, P en atm; 1 atm = 760 mmHg).

**4. Ecuación de primer grado.** Con una incógnita x, agrupa los números con x a un lado y los sueltos al otro. Comprueba al final que x sale **entre 0 y el total**: si no, te has equivocado en un coeficiente.

**5. Balance de masa** (la barra de Zn en AgNO₃): la masa de la barra cambia porque **sale** un metal y **entra** otro. Masa final = masa inicial − lo que se disuelve + lo que se deposita.

@M@

1. **Antes:** en el vaso está la mezcla sólida (Fe y Al juntos), y no sé cuánto hay de cada uno. Solo sé la masa total.
2. **Echo el ácido:** los dos metales empiezan a burbujear **a la vez**. Cada uno con su reacción.
3. **Se acaba:** ya no queda metal (el ácido estaba en exceso). Recojo y mido **todo** el H₂ junto: no sé cuánto vino de cada metal.

**Qué pienso en cada momento:**
- En **1**: ¿qué componentes hay? ¿Reaccionan los dos? (A veces uno no reacciona, como el Cu con HCl: entonces es más fácil).
- En **2**: escribo **una reacción por cada uno** y veo cuánto gas da cada mol.
- En **3**: el dato medido es la **suma**. Monto la ecuación con x y (total − x).

**El plan de siempre:**

[[PLAN
masa total --[① llamo x a uno]--> x y (total − x) --[② ÷ M y coeficientes de cada reacción]--> gas de cada uno (con x) --[③ suma = gas medido]--> !x (gramos de cada uno)
]]

@@ 1B
@T@

Aquí la reacción **no sale perfecta**: se pierde parte por el camino, y a veces hay **varios pasos seguidos**. Dos ideas: el **limitante** y el **rendimiento**.

###### Paso 1 · El reactivo limitante (los bocadillos)

[[IMG img/t7_T1B_bocadillos.svg 100%]]

> **El reactivo que se acaba primero para la reacción. Todo lo que se forma se calcula desde él.**

El profesor lo dijo así: *«cuando se consume uno de los reactivos, la reacción no continúa: se para»*. Para saber cuál es: calcula **cuánto necesitarías** del otro y compáralo con **lo que tienes**.

**Ejemplo:** 10 panes y 3 lonchas, receta 2 + 1. Para 3 lonchas necesito 6 panes: **tengo 10, sobran**. Las lonchas son el limitante → **3 bocadillos**.

###### Paso 2 · El rendimiento: lo que sale de verdad

La reacción no siempre va al 100 %. En clase dio dos motivos: que se llegue a un **equilibrio** (tema 9) o que haya **reacciones secundarias** (parte de los reactivos se va por otro lado).

$$\%\ \text{rendimiento}=\frac{\text{lo que obtengo de verdad}}{\text{lo que obtendría al 100 \%}}\times100$$

**Ejemplo:** si al 100 % saldrían 50,0 g y obtengo 40,0 g, el rendimiento es 40,0/50,0 · 100 = **80,0 %**.

###### Paso 3 · Varios pasos seguidos (la cadena)

Si el producto de un paso es el reactivo del siguiente (**consecutivas**), en **cada paso** se pierde una parte:

[[IMG img/t7_T1B_cadena.svg 100%]]

- **Hacia delante** (me dan el reactivo y busco producto): **multiplico** por el rendimiento de cada paso. Sale **menos**.
- **Hacia atrás** (me dicen cuánto producto quiero y busco reactivo): **divido** por el rendimiento de cada paso. Sale **más**, porque tengo que poner de sobra para compensar lo que se pierde. El profesor dijo que este es el caso que más interesa.

**Truco para no equivocarte:** piensa si el número tiene que salir más grande o más pequeño. Si buscas reactivo y te sale menos de lo que necesitarías al 100 %, has multiplicado donde había que dividir.

**Recuerda en tres líneas:**
1. Los productos, **desde el limitante**.
2. Reactivo → producto: **× rendimiento**. Producto → reactivo: **÷ rendimiento**.
3. En una cadena, **un rendimiento por paso**, y cada uno solo en **su** paso.

@H@

**1. Ajustar cada paso por tanteo** (diapositivas): primero los elementos que salen en un solo compuesto a cada lado; al final los elementos libres (O₂, H₂…); los grupos que no cambian (SO₄²⁻, NO₃⁻), como una unidad.

**2. Factores de conversión en cadena** (como en clase con la aleación): pon «apellidos» a las unidades (g de Al, mol de Al, mol de H₂…). Si se tachan bien, la cuenta está bien. Hazlo **en una sola operación**, para no redondear a mitad.

**3. Porcentaje como factor:** 97 % → × 97/100 (o ÷ 97/100 si vas hacia atrás).

**4. Masas molares** de cada sustancia de la cadena.

**5. Dismutaciones** (como el Cl₂ en base caliente): el mismo elemento acaba en **dos productos**. Ajusta bien para saber qué parte va a cada uno.

**6. Cifras significativas:** al final, tantas como el dato que menos tenga. El 100 de los porcentajes y los coeficientes no cuentan (son exactos).

@M@

1. **Al principio:** tengo los reactivos de la **primera** reacción.
2. **Paso 1:** reaccionan, pero solo el (por ejemplo) 90 % llega al producto. El resto se pierde.
3. **Paso 2:** ese producto es ahora el reactivo de la segunda reacción, que también tiene su rendimiento.
4. **Al final:** obtengo el producto, mucho menos de lo que daría todo al 100 %.

**Qué pienso en cada momento:**
- En **1**: ¿hay limitante? ¿Desde dónde empiezo?
- En **2** y **3**: cada paso, **su** reacción ajustada y **su** rendimiento.
- En **4**: ¿voy hacia delante (× rendimientos) o hacia atrás (÷ rendimientos)?

**El plan de siempre:**

[[PLAN
lo que me dan --[① ÷ M]--> mol --[② coeficientes paso a paso]--> mol del otro extremo --[③ × ó ÷ cada rendimiento]--> !lo que piden
]]

@@ 3A
@T@

Este tipo es la **valoración**: cómo se mide cuánto ácido o cuánta base hay en una disolución. Es la base de todo el resto del tema (y del redox).

###### Paso 1 · La idea en una frase

> **Voy echando gota a gota una disolución que conozco (en la bureta) sobre lo que quiero medir (en el matraz). Cuando lo del matraz se acaba, lo noto, y miro cuánto he echado.**

###### Paso 2 · Qué pasa dentro del matraz, momento a momento

[[IMG img/t7_T3A_valoracion.svg 100%]]

- En el matraz hay un ácido. No sé cuántos H⁺ hay. Le echo **dos gotas de fenolftaleína**, el indicador (lo contó el profesor de las prácticas: *«porque si no, yo no sé cuándo es ácida y cuándo es básica»*).
- Abro la bureta con NaOH. **Cada OH⁻ que cae se come un H⁺**: H⁺ + OH⁻ → H₂O. Mientras haya H⁺, el OH⁻ desaparece nada más caer.
- Cuando ya no quedan H⁺, la siguiente gota de OH⁻ **sobra**, el medio se vuelve básico y la fenolftaleína se pone **rosa**. Es el **punto final** (punto de equivalencia). Cierro la llave y leo los mL.

En el tema 7 todo esto es **estequiométrico**: si uno de los dos es fuerte, la reacción va **al 100 %** (lo dijo en clase).

###### Paso 3 · Cuántos H⁺ da cada uno

Es lo que más se falla. **No todos dan uno:**

[[IMG img/t7_T3A_cuantos.svg 100%]]

**Ejemplo:** valoro 25,00 mL de H₂SO₄ y gasto 20,00 mL de NaOH 0,1000 M.
- mol de NaOH = 0,02000 L · 0,1000 = 2,000·10⁻³ mol.
- H₂SO₄ + 2 NaOH → … : mol de H₂SO₄ = 2,000·10⁻³ / 2 = 1,000·10⁻³ mol.
- [H₂SO₄] = 1,000·10⁻³ / 0,02500 L = **0,04000 M**. (Si lo hubieras hecho 1 : 1, te saldría el doble.)

###### Paso 4 · La alícuota: un trozo de la disolución

Casi nunca se valora todo: se disuelve la muestra en un matraz aforado grande y se coge **un trozo** con la pipeta.

[[IMG img/t7_T3A_alicuota.svg 100%]]

El profesor insistió en esto: *«la concentración es una propiedad intensiva»*. Es la misma en el trozo que en el todo, pero **los moles no**. Por eso, al final: **mol en todo = mol en la alícuota × V total / V alícuota**.

###### Paso 5 · Estandarizar y mezclas de dos bases

- **Estandarizar** = valorar una disolución contra algo **pesado** de lo que te fías (un **patrón primario**, como el ácido oxálico dihidratado) para saber su concentración exacta. Luego esa disolución ya sirve para valorar otras cosas.
- **Mezcla de dos bases** (KOH y LiOH): es como el tipo A del apartado 1. Llamo x a los gramos de una y (total − x) a los de la otra, y la cosa en común son **los H⁺ que gastan entre las dos**.

**Recuerda en tres líneas:**
1. mL × M de la bureta = mol de valorante → (reacción) → mol de lo del matraz.
2. Cuenta los H⁺ y los OH⁻: H₂SO₄ y oxálico dan 2; Ba(OH)₂, Ca(OH)₂ y Mg(OH)₂ dan 2.
3. Si valoras un trozo, **× V total / V alícuota**.

@H@

**1. Moles de una disolución:** n = M · V (V en litros). **Truco de clase:** mL × M = **mmol**, sin pasar a litros.

**2. Masa molar de los hidratos:** el oxálico **dihidratado** (H₂C₂O₄·2H₂O) pesa 126,07 g/mol, no 90,03: el agua de la fórmula también se pesa.

**3. Concentración:** M = n / V, con el volumen **de lo que valoras** (el matraz), no el de la bureta.

**4. Alícuota:** × V total / V alícuota (10 mL de 100 mL → × 10).

**5. Composición:** % = masa de lo que buscas / masa de muestra · 100. Si es un elemento dentro de un compuesto (% de Li en una mezcla), primero pasa de moles del compuesto a moles del elemento (cuántos átomos tiene la fórmula).

@M@

1. **Preparo la muestra:** peso un sólido (o cojo un volumen), lo disuelvo y enraso en un matraz aforado.
2. **Cojo la alícuota** con la pipeta y la paso a un Erlenmeyer. Le echo el indicador.
3. **Valoro:** gota a gota desde la bureta, hasta el cambio de color.
4. **Leo el gasto** (mL) de la bureta.

**Qué pienso en cada momento:**
- En **1**: ¿qué hay disuelto? ¿Cuántos H⁺ u OH⁻ da cada cosa?
- En **2**: ¿qué fracción del total he cogido?
- En **3**: ¿qué reacción ocurre en el matraz? Ajustada, con sus coeficientes.
- En **4**: mL × M = mol de valorante. A partir de ahí, la estequiometría.

**El plan de siempre:**

[[PLAN
mL × M de la bureta --[① n = M·V]--> mol de valorante --[② coeficientes (¿cuántos H⁺?)]--> mol en la alícuota --[③ × V total / V alícuota]--> mol en todo --[④ × M, ÷ V…]--> !lo que piden
]]

@@ 3B
@T@

La **retrovaloración** (valoración por retroceso) es la idea del **mármol** de clase. Parece rara, pero es una resta.

###### Paso 1 · La idea en una frase

> **Echo de más un reactivo que conozco, se come la muestra, y valoro lo que ha sobrado. Lo que se comió la muestra = lo que eché − lo que sobró.**

###### Paso 2 · ¿Por qué no valoro directamente?

Porque la muestra es un **sólido** (mármol, CaCO₃, un antiácido…) que no se puede valorar gota a gota: reacciona despacio y no se disuelve en agua. En cambio, **en exceso de ácido** se disuelve entero (el profesor: *«salen burbujitas»*, es el CO₂).

###### Paso 3 · El ejemplo del dibujo, momento a momento

[[IMG img/t7_T3B_retro.svg 100%]]

1. Echo HCl: **10 H⁺**. Este número **lo sé**, porque conozco el volumen y la molaridad del HCl.
2. Echo la muestra de CaCO₃. Se come H⁺ (y suelta CO₂), pero no veo cuántos.
3. Valoro con NaOH. La NaOH **solo ve los H⁺ que quedan**. El profesor: la base reacciona *«con el ácido más fuerte que en ese momento esté ahí»*, que es el HCl que sobra; no con el CaCl₂ ni con el CO₂.
4. Gasto 4 OH⁻ → sobraban **4 H⁺**.

**Los que se comió la muestra = 10 − 4 = 6 H⁺.** Como CaCO₃ + 2 HCl → CaCl₂ + H₂O + CO₂, cada CaCO₃ se come 2 H⁺ → **3 CaCO₃**.

**Ejemplo con números (el mármol de clase):** en 2,00 L de HCl 2,52 M hay 5,04 mol. Después, una alícuota de 10,0 mL gasta 24,87 mL de NaOH 0,9987 M → [HCl] que queda = 2,484 M → en los 2,00 L quedan 4,968 mol. **Reaccionaron 5,04 − 4,968 = 0,072 mol de HCl** → 0,036 mol de CaCO₃.

###### Paso 4 · Trabaja en moles, no en concentraciones

El profesor lo dijo claro: *«para no trabajar directamente con restas de concentraciones»*, pasa todo a **moles** y resta moles. Los moles no dependen del volumen; las concentraciones sí.

**Recuerda en tres líneas:**
1. Lo que valoro **no es** lo que busco: es **lo que sobró**.
2. **Reaccionaron = añadidos − sobrantes** (en moles).
3. Con los que reaccionaron, la reacción de la muestra (carbonato: 2 H⁺).

@H@

**1. Moles añadidos:** n = M · V del reactivo en exceso (o m / M si te lo dan pesado).

**2. Moles sobrantes:** los saca la valoración: mL × M del valorante → (coeficientes) → mol del exceso. **Ojo con la alícuota:** si valoras 10 mL de 2 L, multiplica por 200.

**3. Cuántos H⁺ u OH⁻:** H₂SO₄ = 2 H⁺; Ba(OH)₂ y Ca(OH)₂ = 2 OH⁻; un carbonato se come 2 H⁺; un hidróxido M(OH)₂ se come 2 H⁺; Al(OH)₃, 3.

**4. Metal desconocido** (XCO₃ o X₂CO₃): con los moles de carbonato y los gramos de muestra sacas la masa molar: M = g / mol. Le restas lo que pesa el CO₃ (60,01) y te queda el metal; lo buscas en la tabla.

**5. Riqueza o pureza:** % = g de lo puro / g de muestra · 100.

@M@

1. **Pongo** un volumen conocido de ácido (lo sé todo de él).
2. **Echo la muestra:** reacciona toda; el ácido sobra.
3. **Cojo** (a veces) una alícuota de lo que queda.
4. **Valoro** con una base lo que sobró.

**Qué pienso en cada momento:**
- En **1**: mol añadidos (este número no cambia).
- En **2**: ¿qué reacción hace la muestra con el ácido? ¿Cuántos H⁺ se come cada unidad?
- En **3**: ¿qué fracción del total valoro?
- En **4**: mol que sobran → resta → mol que reaccionaron → muestra.

**El plan de siempre:**

[[PLAN
Rama A: añadido :: M · V del ácido --[① n = M·V]--> mol añadidos
Rama B: sobra :: mL × M de la base --[② n y coeficientes (× alícuota)]--> mol que sobran
Junto :: añadidos − sobran --[③ resta]--> mol que reaccionaron --[④ reacción de la muestra]--> !lo que piden
]]

@@ 4A
@T@

Aquí se mide **pesando**: la **gravimetría**. Y aprenderás el truco más útil del tema: **el camino del elemento**.

###### Paso 1 · ¿Qué es precipitar?

Una sal soluble en agua está **rota en iones** que nadan sueltos. Si mezclo dos disoluciones y alguna pareja catión-anión es **insoluble**, se junta y cae como **sólido** (precipitado). Ejemplo de clase: KBr + AgNO₃ → **AgBr(s)** (amarillento) + KNO₃. El K⁺ y el NO₃⁻ siguen sueltos: son **espectadores**.

La ecuación que importa es la **iónica neta**, solo con los que reaccionan: Ag⁺(aq) + Br⁻(aq) → AgBr(s).

###### Paso 2 · La idea de la gravimetría

> **Convierto lo que quiero medir en un sólido de fórmula conocida, lo separo, lo seco (o lo calcino) y lo peso.**

Es más precisa que una valoración, porque **la balanza es más exacta que el material de volumen** (lo dijo en clase).

###### Paso 3 · El camino del elemento (el ejemplo de clase del Mg)

[[IMG img/t7_T4A_camino.svg 100%]]

El Mg²⁺ del agua precipita como MgNH₄PO₄; al calcinar, pasa a **Mg₂P₂O₇**, que es lo que se pesa. Hay reacciones en medio que ni sabes ajustar, pero **da igual**. El profesor: *«ni siquiera me hace falta ajustar cada reacción intermedia: me hace falta el camino de conservación que ha ido siguiendo el magnesio»*.

**La única pregunta:** ¿cuántos átomos del elemento hay en la fórmula del sólido que peso? En el Mg₂P₂O₇ hay **2 Mg** → mol de Mg = 2 × mol de Mg₂P₂O₇.

Otros caminos típicos: Al → Al₂O₃ (**2 Al** por fórmula); S → BaSO₄ (1 S); Cl⁻ → AgCl (1 Cl); Fe → Fe₂O₃ (**2 Fe**); Cu → CuO (1 Cu).

###### Paso 4 · Si hay dos incógnitas, necesito dos datos

[[IMG img/t7_T4A_dos.svg 100%]]

Una mezcla de dos sales o un hidrato con fórmula desconocida tienen **dos incógnitas**. Cada dato del enunciado (la masa total, el precipitado, el agua que se pierde al calentar…) es **una ecuación**. Es lo mismo que el tipo A del apartado 1.

###### Paso 5 · ppm: para cosas que hay muy poquito

**ppm** = gramos de lo que busco por cada **millón** de gramos de muestra = **mg/kg**. En agua, como 1 L pesa 1 kg, **ppm ≈ mg/L**.

**Ejemplo:** 0,02696 g de Mg en 500 mL de agua = 26,96 mg / 0,500 L = **53,9 ppm**.

**Recuerda en tres líneas:**
1. Lo que pesas es un sólido **de fórmula conocida**.
2. **Camino del elemento**: cuenta los átomos en la fórmula del sólido.
3. Dos incógnitas → dos datos (dos ecuaciones).

@H@

**1. Masa del precipitado → moles:** n = m / M (con la masa molar **del sólido pesado**, no la del ion).

**2. Átomos por fórmula:** Mg₂P₂O₇ → 2 Mg; Al₂O₃ → 2 Al; Fe₂O₃ → 2 Fe; alumbre KAl(SO₄)₂·12H₂O → 1 Al y 2 S; BaSO₄ → 1 S y 1 Ba.

**3. Alícuota:** si solo precipitas parte de la disolución, × V total / V alícuota.

**4. El volumen evaporado no cambia los moles:** si concentras una disolución hirviéndola, se va el agua, no el soluto.

**5. %, ppm y fórmula empírica:** % = g / g muestra · 100; ppm = g / g muestra · 10⁶ (≈ mg/L en agua). Para una fórmula: pasa cada parte a moles y divide por el más pequeño.

@M@

1. **Tengo la muestra disuelta:** el elemento que busco está en forma de ion.
2. **Echo el reactivo precipitante** (en exceso, para que caiga todo): aparece el sólido.
3. **Filtro, lavo y seco** (o calcino: el sólido puede cambiar de fórmula).
4. **Peso** el sólido final.

**Qué pienso en cada momento:**
- En **1**: ¿qué elemento quiero contar?
- En **2**: ¿con quién precipita? ¿Hay otro ion que también precipite? (Si sí, tengo dos incógnitas.)
- En **3**: ¿cuál es la fórmula del sólido **que se pesa** (después de calcinar)?
- En **4**: g → mol del sólido → × átomos del elemento → lo que piden.

**El plan de siempre:**

[[PLAN
g del sólido pesado --[① ÷ M del sólido]--> mol de sólido --[② × átomos del elemento en la fórmula]--> mol del elemento --[③ × M, × V total/V alícuota]--> g del elemento --[④ ÷ muestra]--> !%, ppm o fórmula
]]

@@ R1
@T@

Antes de los siete tipos, la teoría que sirve para **todos**: qué es una redox y cómo se cuentan los electrones. Está aquí porque este es el tipo base.

###### Paso 1 · La idea en una frase

> **En una redox uno da electrones y otro los coge. Los electrones no se pierden: todos los que da uno los coge el otro.**

###### Paso 2 · Quién da y quién coge: mira los números de oxidación

[[IMG img/t7_R_escalera.svg 100%]]

- El que **pierde** e⁻ **sube** su número de oxidación: **se oxida** y es el **reductor** (Fe²⁺, oxálico, H₂O₂, I⁻…).
- El que **gana** e⁻ **baja** su número: **se reduce** y es el **oxidante** (MnO₄⁻, Cr₂O₇²⁻…).

**Cuántos e⁻ = cuánto sube o baja**, por el número de átomos que cambian. El Cr₂O₇²⁻ tiene 2 Cr que bajan 3 cada uno: **6 e⁻**.

###### Paso 3 · Los electrones son monedas

[[IMG img/t7_R_monedas.svg 100%]]

Cada Fe²⁺ da **una** moneda; cada MnO₄⁻ necesita **cinco**. Así que hacen falta **5 Fe²⁺ por cada MnO₄⁻**. Esta es la «relación de la reacción» de todos los problemas.

$$\text{mol de reductor}\times e^-\text{ que da} = \text{mol de oxidante}\times e^-\text{ que coge}$$

**Ejemplo:** gasto 20,0 mL de KMnO₄ 0,0200 M → 4,00·10⁻⁴ mol de MnO₄⁻ → coge 5 × 4,00·10⁻⁴ = 2,00·10⁻³ mol de e⁻ → había **2,00·10⁻³ mol de Fe²⁺**.

###### Paso 4 · La valoración redox es igual que la ácido-base

Es lo mismo que el apartado 3, pero en vez de pasar H⁺ pasan e⁻: lo que quiero medir en el matraz y el oxidante conocido en la bureta. El profesor dijo que en muchos casos **ni siquiera hace falta indicador**, porque el propio reactivo tiene color. ⚠️ El ejemplo de siempre (no lo dijo en clase): el permanganato es **morado**; mientras haya Fe²⁺ se gasta y desaparece el color, y la primera gota que sobra deja el matraz **rosa**.

**Recuerda en tres líneas:**
1. Sube = se oxida = reductor. Baja = se reduce = oxidante.
2. e⁻ dados = e⁻ cogidos.
3. Las relaciones de siempre: MnO₄⁻ : Fe²⁺ = 1 : 5; Cr₂O₇²⁻ : Fe²⁺ = 1 : 6; MnO₄⁻ : oxálico o H₂O₂ = 2 : 5.

@H@

**1. Números de oxidación:** O = −2, H = +1, la suma da la carga del ion. Mn en MnO₄⁻: x + 4·(−2) = −1 → x = +7.

**2. Ajuste ion-electrón** (el que recomienda): O con H₂O, H con H⁺, carga con e⁻, igualar e⁻ y sumar. Lo tienes desde cero al principio de este apartado.

**3. Moles del valorante:** n = M · V (mL × M = mmol).

**4. Alícuota:** × V total / V alícuota.

**5. Unidades del resultado:** g/L, % en masa (1 mL de disolución diluida ≈ 1 g), % en volumen de un gas (PV = nRT, R = 0,08206 atm·L/(mol·K)).

@M@

1. **En el matraz:** lo que quiero medir (el reductor), disuelto, en medio ácido.
2. **Abro la bureta:** cada gota de oxidante reacciona al momento y le quita e⁻ a lo del matraz.
3. **Se acaba lo del matraz:** la siguiente gota ya no reacciona y se nota (color).
4. **Leo los mL** gastados.

**Qué pienso en cada momento:**
- En **1** y **2**: ¿quién da y quién coge? ¿Cuántos e⁻ cada uno? (o la reacción ajustada).
- En **3**: en este instante, e⁻ dados = e⁻ cogidos.
- En **4**: mL × M → mol → relación → mol de lo del matraz → lo que piden.

@@ R2
@T@

Este tipo es la estequiometría del apartado 1, pero con una reacción redox. La única dificultad es **ajustarla bien**, y saber **qué ecuación usar**.

###### Paso 1 · La idea en una frase

> **No mido nada: predigo cuánto reactivo hace falta para que reaccione todo el otro. Lo de siempre: moles → relación de la reacción ajustada → moles.**

###### Paso 2 · ¿Iónica o neutra? (lo explicó en clase con el Cu y el HNO₃)

La ecuación iónica solo tiene **lo que cambia**:

$$\text{Cu}+2\text{NO}_3^-+4\text{H}^+\rightarrow\text{Cu}^{2+}+2\text{NO}_2+2\text{H}_2\text{O}$$

Pero el HNO₃ hace **dos papeles**: oxida (los 2 NO₃⁻ que pasan a NO₂) y además pone los H⁺ y los **NO₃⁻ que acompañan al Cu²⁺** en el Cu(NO₃)₂. La neutra lo cuenta todo:

$$\text{Cu}+4\,\text{HNO}_3\rightarrow\text{Cu(NO}_3)_2+2\,\text{NO}_2+2\,\text{H}_2\text{O}$$

**Ejemplo:** para 1,00 mol de Cu, la iónica diría 2 mol de NO₃⁻, pero de **HNO₃ hacen falta 4,00 mol**. **Si te piden cantidad de un ácido (o de cualquier sustancia neutra), usa la neutra.**

###### Paso 3 · Medio básico

Si la reacción es en medio básico (cromato con ditionito), **ajústala en ácido** y al final añade a los dos lados tantos OH⁻ como H⁺ haya: H⁺ + OH⁻ → H₂O. Es lo que recomienda el profesor: *«el que no falla nunca es el de protones»*.

**Recuerda en tres líneas:**
1. Ajusta la redox entera (ion-electrón).
2. Cantidad de un ácido → **ecuación neutra**.
3. Reactivo comercial: ÷ riqueza y ÷ densidad.

@H@

**1. Reactivo comercial:** de gramos puros a gramos de disolución, **÷ riqueza/100**; de gramos a mL, **÷ densidad**.

**2. Moles:** n = m / M, o n = M · V.

**3. Mezclas:** si la muestra tiene dos metales y solo uno reacciona (el Au no se disuelve en HNO₃), la cuenta va solo con el que reacciona.

**4. Gases:** PV = nRT si te piden el volumen del gas que sale (NO₂, NO…).

@M@

1. **Tengo** una cantidad conocida de una sustancia.
2. **Añado** el otro reactivo hasta que reacciona todo el primero.
3. **Al final** no sobra ninguno (o sobra lo que yo quiera).

**Qué pienso en cada momento:**
- En **1**: mol de lo que tengo.
- En **2**: la reacción **ajustada** (¿neutra o iónica?).
- En **3**: mol del otro → a la unidad que piden (g, mL de comercial…).

@@ R3
@T@

###### La idea en una frase

> **El Ca²⁺ no es redox, así que lo meto dentro de algo que sí lo es (el oxalato) y valoro eso. Es el camino del elemento de la gravimetría, pero terminando en una valoración.**

Mira el dibujo del Mg en el apartado 4: el Mg «viajaba» de una fórmula a otra sin perderse. Aquí pasa lo mismo con el Ca:

$$\text{Ca}^{2+}\ \xrightarrow{\text{precipito}}\ \text{CaC}_2\text{O}_4(s)\ \xrightarrow{\text{disuelvo en ácido}}\ \text{H}_2\text{C}_2\text{O}_4\ \xrightarrow{\text{valoro con MnO}_4^-}\ \text{CO}_2$$

**En cada paso, 1 Ca = 1 oxalato.** La única redox es la última: el oxálico (C de +3 a +4, 2 C → da 2 e⁻) con el permanganato (coge 5 e⁻) → **2 MnO₄⁻ : 5 H₂C₂O₄**.

**Ejemplo:** gasto 2,00·10⁻⁴ mol de MnO₄⁻ → oxálico = 2,00·10⁻⁴ × 5/2 = 5,00·10⁻⁴ mol → **Ca = 5,00·10⁻⁴ mol** = 0,0200 g.

⚠️ Este método del Ca con oxalato no se explicó en clase: sale en los problemas de examen.

@H@

**1. Relación 2 : 5** (permanganato : oxálico), por e⁻: 2 × 5 = 5 × 2.

**2. Camino 1 : 1:** Ca = CaC₂O₄ = H₂C₂O₄. Si te piden **CaO** o **CaCO₃**, también 1 : 1, pero con su masa molar.

**3. Unidades pequeñas:** 1 g = 10³ mg = 10⁶ μg.

@M@

1. **Muestra** (sangre, caliza disuelta) con Ca²⁺.
2. **Precipito** con oxalato: todo el Ca cae como CaC₂O₄.
3. **Filtro** y **disuelvo** el sólido en H₂SO₄: ahora tengo oxálico.
4. **Valoro** el oxálico con KMnO₄.

**Qué pienso en cada momento:**
- En **2** y **3**: 1 Ca = 1 oxalato, sin pérdidas.
- En **4**: la redox, 2 : 5.

@@ R4
@T@

###### La idea en una frase

> **Si no tengo la reacción, cuento monedas: los e⁻ que da uno son los que coge el otro. Con eso saco la relación o en qué acaba una especie.**

Usa la **escalera de números de oxidación** del tipo 1. Hay dos preguntas típicas:

- **¿En qué acaba?** Sé cuántos e⁻ da el reductor (por ejemplo, 2 mol de e⁻). Sé cuántos átomos los cogen (1 mol de I). Cada I coge 2 → su número **baja 2**: de +5 a +3.
- **¿Qué relación hay?** El AsH₃ (As −3) pasa a AsO₄³⁻ (As +5): **da 8 e⁻**. El dicromato coge 6. Relación: 8 · n(AsH₃) = 6 · n(Cr₂O₇²⁻) → **3 AsH₃ : 4 Cr₂O₇²⁻**.

**Ejemplo:** 1,00·10⁻³ mol de SO₃²⁻ (S de +4 a +6: da 2 e⁻) reaccionan con 1,00·10⁻³ mol de IO₃⁻ (I en +5). e⁻ = 2,00·10⁻³ mol, entre 1,00·10⁻³ mol de I → 2 e⁻ por I → **I acaba en +3**. ⚠️ (ejemplo inventado para ver el método)

@H@

**1. Números de oxidación** con la regla de que la suma da la carga. En el ICl, el I es **+1** (el Cl, más electronegativo, es −1).

**2. e⁻ por molécula** = cambio por átomo × átomos que cambian.

**3. mol de e⁻** = mol de la especie × e⁻ por molécula.

@M@

1. **Mezclo** el oxidante y el reductor; reaccionan del todo.
2. **Cada e⁻** que suelta uno lo coge el otro.
3. **Al final**, cada especie ha acabado en un número de oxidación nuevo.

**Qué pienso en cada momento:** ¿cuántos e⁻ en total? ¿Entre cuántos átomos se reparten? ¿Cuánto baja (o sube) cada uno?

@@ R5
@T@

###### La idea en una frase

> **Lo que quiero medir convierte I⁻ en I₂, y ese I₂ lo cuento con tiosulfato. El yodo solo lleva los e⁻ de un sitio a otro.**

[[IMG img/t7_R_mensajero.svg 100%]]

Las dos reacciones de siempre:

$$2\,\text{I}^-\rightarrow\text{I}_2+2e^-\qquad\qquad \text{I}_2+2\,\text{S}_2\text{O}_3^{2-}\rightarrow 2\,\text{I}^-+\text{S}_4\text{O}_6^{2-}$$

**1 I₂ gasta 2 S₂O₃²⁻.** Y como el yodo empieza y acaba como I⁻, en la cuenta final **te lo puedes saltar**: los e⁻ que pone el tiosulfato (1 por S₂O₃²⁻) son los que cogió lo que mides.

**Ejemplo (Cu):** gasto 1,50·10⁻³ mol de S₂O₃²⁻ → I₂ = 7,50·10⁻⁴ mol → Cu²⁺ = 2 × 7,50·10⁻⁴ = **1,50·10⁻³ mol** (1 Cu : 1 S₂O₃²⁻).

⚠️ La yodometría no se explicó en clase: sale en los problemas de examen.

@H@

**1. Relación tiosulfato : I₂ = 2 : 1.**

**2. Primera reacción** (lo que mides con I⁻): Cu²⁺ (2 Cu²⁺ → 1 I₂); IO₃⁻ + 5 I⁻ → 3 I₂ (¡**3** I₂ por yodato!).

**3. Limitante** en la primera reacción si te dan cantidades de todo (KIO₃, KI, ácido).

@M@

1. **Muestra** con lo que quiero medir.
2. **Echo KI en exceso:** se forma I₂ (color marrón).
3. **Valoro el I₂** con tiosulfato hasta que desaparece el color.

**Qué pienso en cada momento:**
- En **2**: ¿cuántos I₂ da cada unidad de lo que mido?
- En **3**: 2 S₂O₃²⁻ por I₂. Luego vuelvo hacia atrás.

@@ R6
@T@

###### La idea en una frase

> **Es la retrovaloración del mármol, pero con redox: echo de más un reactivo, valoro lo que sobra y resto.**

Mira el dibujo del apartado 3 (tipo B): la barra entera es lo que añadí (lo sé), un trozo se lo comió la muestra (lo que busco) y el resto lo mide la valoración.

$$\text{mol que reaccionaron} = \text{mol añadidos} - \text{mol que sobran}$$

**Ojo:** las dos reacciones tienen **relaciones distintas**. MnO₂ + oxálico va **1 : 1** (el Mn coge 2 e⁻ y el oxálico da 2), pero el oxálico que sobra con el permanganato va **5 : 2**.

**Ejemplo:** añado 5,00·10⁻³ mol de oxálico; el sobrante gasta 4,00·10⁻⁴ mol de MnO₄⁻ → sobran 4,00·10⁻⁴ × 5/2 = 1,00·10⁻³ mol → reaccionaron 4,00·10⁻³ mol → **MnO₂ = 4,00·10⁻³ mol**.

@H@

**1. Resta en moles**, nunca en concentraciones.

**2. Cada reacción con su relación** (por e⁻ o ajustada).

**3. A veces la valoración del sobrante es ácido-base** (el HNO₃ que sobra del Sn, con NaOH 1 : 1).

@M@

1. **Echo** el reactivo en exceso (cantidad conocida).
2. **Reacciona** con toda la muestra; sobra parte.
3. **Valoro** lo que sobra.

**Qué pienso en cada momento:** en 1, mol añadidos; en 2, la relación con la muestra; en 3, mol que sobran → resta.

@@ R7
@T@

###### La idea en una frase

> **Hay dos valoraciones: o la primera me da un dato para la segunda, o cada una «ve» una parte distinta de la misma muestra.**

- **Estandarizar:** primero valoro mi disolución contra algo que conozco bien (dicromato pesado). Con eso sé su concentración y ya la uso en la segunda.
- **Qué ve cada valoración:** un oxidante **solo ve lo que todavía se puede oxidar**. El Fe³⁺ ya está oxidado: el permanganato **no lo ve**. Si reduzco antes todo el Fe a Fe²⁺ (con Zn), una segunda valoración ve **todo** el Fe.

**Ejemplo:** 1.ª valoración: Fe²⁺ = 2,0·10⁻³ mol. 2.ª valoración (después de reducir): Fe total = 3,0·10⁻³ mol. → **Fe³⁺ = 3,0·10⁻³ − 2,0·10⁻³ = 1,0·10⁻³ mol**.

**La misma sustancia, dos papeles:** el H₂O₂ es reductor frente al permanganato (pasa a O₂) y oxidante frente al Fe²⁺ (pasa a H₂O); el oxálico gasta **2 NaOH** como ácido y va **5 : 2** con el permanganato.

@H@

**1. Guarda el dato de la primera** (la concentración) con todas sus cifras.

**2. Una relación para cada reacción.**

**3. Muchas veces lo que piden es la diferencia** entre lo que ve una valoración y lo que ve la otra.

@M@

1. **Primera valoración:** me da un número (concentración o moles).
2. **Lo apunto** y lo llevo a la segunda.
3. **Segunda valoración:** con ese número y su propia relación saco lo que busco (o resto).

**Qué pienso en cada momento:** ¿qué ve cada valoración? ¿Qué dato pasa de una a otra?
