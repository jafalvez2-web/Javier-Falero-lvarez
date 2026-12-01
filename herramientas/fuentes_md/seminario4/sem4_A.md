<div class="portada" markdown="1">

# Seminario 4 · Grupo A

**Química General · 1.º de Bioquímica · Temas 8 (disoluciones) y 9 (equilibrio químico)**

Los 4 problemas del grupo A resueltos y explicados desde cero: qué pasa en el laboratorio, el planteamiento en flechas y la resolución paso a paso

</div>

<div class="newpage"></div>

## Antes de empezar

⚠️ **Todavía no tengo las clases de los temas 8 y 9** (ni transcripciones ni diapositivas), así que esto **no** es la forma exacta del profesor: está resuelto con el método general. Cuando me pases las clases, lo adapto a como lo explica él.

Cada problema va igual que en el Tema 7:
1. **Enunciado** y **dibujo** de lo que pasa en el laboratorio.
2. **Datos**, **¿Qué pasa?** (explicado despacio) y **las fórmulas** que hacen falta.
3. **Lo que vamos a hacer** y el **planteamiento en flechas**.
4. **Resolución** flecha a flecha (①, ②…), **resultado** y **lo que tienes que llevarte**.

| Problema | Tema | De qué va |
|---|---|---|
| A1 · Refrigerante | 8 | descenso crioscópico (moles de soluto) + mezcla con x + presión osmótica |
| A2 · Yodo en CS₂ | 9 | coeficiente de reparto (extracción) |
| A3 · EcoSolv-3000 | 8 | presión de vapor y Clausius-Clapeyron (temperatura de ebullición) |
| A4 · COBr₂ | 9 | constante de equilibrio, grado de disociación y Le Châtelier |

<div class="newpage"></div>

## A1 · Refrigerante: etilenglicol + metanol

<div class="enun" markdown="1">
Un químico recibe una muestra de 990 g de un líquido refrigerante industrial que ocupa un volumen de 920 mL. La muestra es una mezcla de etilenglicol (C₂H₆O₂) y metanol en 800 mL de agua. Tras su estudio, se observa una temperatura de congelación de −10,00 °C. Determina las cantidades de cada soluto en dicha muestra y su presión osmótica a 25 °C.
</div>

[[IMG img/sem4_A1.svg 100%]]

**Datos:** 990 g de muestra · 920 mL de muestra · 800 mL de agua · congela a −10,00 °C · T = 25 °C para Π. **Me piden:** gramos de etilenglicol y de metanol, y la presión osmótica.

**Datos que no da y hay que saber:** Kc del agua = **1,86 °C·kg/mol** (viene en el grupo B del mismo seminario) · densidad del agua = 1,00 g/mL · M(C₂H₆O₂) = 62,07 g/mol · M(CH₃OH) = 32,04 g/mol.

**¿Qué pasa?** El refrigerante es agua con dos cosas disueltas: **etilenglicol y metanol**. Los dos son **no electrolitos**: se disuelven como moléculas enteras, sin romperse en iones, así que cada molécula cuenta como **una partícula** (i = 1).

Cuando disuelves algo en agua, **el agua congela a una temperatura más baja** (por eso se echa sal o anticongelante). El agua pura congela a 0 °C y esta mezcla a −10,00 °C: **ha bajado 10,00 °C**. Ese descenso **solo depende de cuántas partículas de soluto hay por kg de agua**, no de qué soluto sean. Es una **propiedad coligativa**.

Así que el termómetro me dice **cuántos moles de soluto hay en total** (glicol + metanol juntos), pero no cuánto hay de cada uno. Para separarlos uso la **balanza**: sé cuántos gramos de soluto hay en total. Es el mismo truco de las mezclas del Tema 7: **una x y dos pistas**.

La **presión osmótica** es la otra propiedad coligativa. Si separo la muestra de agua pura con una membrana que solo deja pasar agua, el agua tiende a entrar en la muestra para diluirla. Π es la presión que habría que hacer para frenarlo. También depende solo de las partículas: Π = M · R · T.

**Las fórmulas:**

$$\Delta T_c = K_c \cdot m \qquad\quad m = \dfrac{\text{mol de soluto}}{\text{kg de disolvente}} \qquad\quad \Pi = M \cdot R \cdot T \qquad\quad M = \dfrac{\text{mol de soluto}}{\text{L de disolución}}$$

**Ojo con dos cosas:** la **molalidad** (m) va con los **kg de agua** (0,800 kg); la **molaridad** (M) va con los **litros de disolución** (los 920 mL de la muestra entera).

**Lo que vamos a hacer:** Primero saco la masa de solutos: lo que pesa la muestra menos lo que pesa el agua (①). Con el descenso de la temperatura de congelación saco la molalidad (②) y, multiplicando por los kg de agua, los moles totales de soluto (③). Como no sé cuánto hay de cada uno, llamo x a los gramos de glicol, escribo los moles de cada soluto y su suma la igualo a los moles totales (④). Con eso tengo los gramos de cada uno. Para la presión osmótica, los moles totales entre el volumen de la muestra me dan la molaridad (⑤), y Π = M·R·T (⑥).

[[PLAN
990 g − 800 g --[① resta]--> 190 g de solutos
10,00 °C --[② ÷ Kc]--> molalidad --[③ × 0,800 kg]--> mol de soluto totales
x = g de glicol --[④ ecuación: mol glicol + mol metanol = total]--> !g de glicol y g de metanol
mol totales --[⑤ ÷ 0,920 L]--> molaridad --[⑥ × R × T]--> !Π
]]

**① Masa de solutos** (el agua: 800 mL × 1,00 g/mL = 800 g)

$$m(\text{solutos}) = 990\ \text{g} - 800\ \text{g} = 190\ \text{g de solutos}$$

**② Molalidad, con el descenso de la temperatura de congelación**

$$\Delta T_c = 0\ ^\circ\text{C} - (-10{,}00\ ^\circ\text{C}) = 10{,}00\ ^\circ\text{C}$$

$$m = \dfrac{\Delta T_c}{K_c} = \dfrac{10{,}00\ ^\circ\text{C}}{1{,}86\ \dfrac{^\circ\text{C}\cdot\text{kg}}{\text{mol}}} = 5{,}376\ \dfrac{\text{mol}}{\text{kg de agua}}$$

**③ Moles totales de soluto** (en 0,800 kg de agua)

$$n = 5{,}376\ \dfrac{\text{mol}}{\text{kg}} \cdot 0{,}800\ \text{kg} = 4{,}301\ \text{mol de soluto (glicol + metanol)}$$

**④a · Lo que no sé lo llamo x**

$$\text{g de etilenglicol} = x$$

**④b · El metanol sale de la balanza** (entre los dos pesan 190 g)

$$\text{g de metanol} = 190 - x$$

**④c · Cada uno a moles**

$$n(\text{glicol}) = \dfrac{x}{62{,}07} \qquad n(\text{metanol}) = \dfrac{190 - x}{32{,}04}$$

**④d · La suma es el total de ③** (cada molécula es una partícula, i = 1)

$$\dfrac{x}{62{,}07} + \dfrac{190 - x}{32{,}04} = 4{,}301$$

**④e · Hago las divisiones.** 1/62,07 = 0,016111. Parto la segunda fracción: 190/32,04 = 5,9301 y x/32,04 = 0,031211·x.

$$0{,}016111\,x + 5{,}9301 - 0{,}031211\,x = 4{,}301$$

**④f · Junto las x** (0,016111 − 0,031211 = −0,015100)

$$-0{,}015100\,x + 5{,}9301 = 4{,}301$$

**④g · Paso el número al otro lado**

$$-0{,}015100\,x = 4{,}301 - 5{,}9301 = -1{,}629$$

**④h · Despejo x**

$$x = \dfrac{-1{,}629}{-0{,}015100} = 107{,}9\ \text{g de etilenglicol} \qquad \text{metanol} = 190 - 107{,}9 = 82{,}1\ \text{g}$$

(En moles: 107,9/62,07 = 1,738 mol de glicol y 82,1/32,04 = 2,563 mol de metanol; suman 4,301 ✓.)

**⑤ Molaridad** (los moles de soluto en el volumen de la muestra, 0,920 L)

$$M = \dfrac{4{,}301\ \text{mol}}{0{,}920\ \text{L}} = 4{,}675\ \dfrac{\text{mol}}{\text{L}}$$

**⑥ Presión osmótica a 25 °C** (T = 298,15 K)

$$\Pi = M \cdot R \cdot T = 4{,}675\ \dfrac{\text{mol}}{\text{L}} \cdot 0{,}08206\ \dfrac{\text{atm}\cdot\text{L}}{\text{mol}\cdot\text{K}} \cdot 298{,}15\ \text{K} = 114\ \text{atm}$$

RESULTADO: **≈ 108 g de etilenglicol y 82 g de metanol · Π ≈ 114 atm**

**Lo que tienes que llevarte:**
- Las coligativas **cuentan partículas**: con un dato coligativo sacas los **moles totales** de soluto, aunque sean dos solutos distintos. Para repartirlos hace falta **otro dato** (aquí, la masa) y una x.
- **m (molalidad) va con kg de disolvente; M (molaridad), con litros de disolución.** En este problema salen las dos.
- ⚠️ El metanol es volátil y en la realidad complicaría las cosas. En el ejercicio se trata como un soluto normal.

<div class="newpage"></div>

## A2 · Extracción del yodo con CS₂ (coeficiente de reparto)

<div class="enun" markdown="1">
El coeficiente de reparto a 20 °C del yodo (I₂) entre el disulfuro de carbono y el agua es 420. Determina la masa de yodo que se extrae de 0,100 L de disolución acuosa que contiene 2,54 mg de I₂ agitando con 10,0 mL de CS₂.
</div>

[[IMG img/sem4_A2.svg 100%]]

**Datos:** K = 420 (CS₂/agua) · 100 mL de agua con 2,54 mg de I₂ · 10,0 mL de CS₂. **Me piden:** los mg de I₂ que pasan al CS₂.

**¿Qué pasa?** El agua y el CS₂ **no se mezclan**: forman dos capas, como el agua y el aceite. Pongo los dos en un **embudo de decantación**, agito y dejo reposar.

El I₂ es una molécula **apolar**: en agua se disuelve poco y en CS₂ (también apolar) se disuelve muy bien. Al agitar, el I₂ **se reparte entre las dos capas** hasta llegar a un **equilibrio**. El **coeficiente de reparto** dice cómo se reparte:

$$K = \dfrac{[\text{I}_2]_{\text{CS}_2}}{[\text{I}_2]_{\text{agua}}} = 420$$

O sea, en el equilibrio la **concentración** de I₂ en el CS₂ es 420 veces la del agua. Ojo: concentración, no masa. Como hay mucho menos CS₂ (10 mL) que agua (100 mL), el reparto en masa no es 420 a 1.

Al final abro la llave y saco la capa de abajo, el CS₂ (es más denso que el agua), con el I₂ que se ha llevado. **Extraer** es justo eso: sacar el I₂ del agua llevándolo a otro disolvente.

**La otra pista es que el yodo se conserva:** lo que se va al CS₂ más lo que queda en el agua tiene que dar los 2,54 mg que había.

**Lo que vamos a hacer:** Llamo x a los mg de I₂ que se van al CS₂; lo que queda en el agua es 2,54 − x (①). Escribo la concentración en cada capa, dividiendo entre su volumen (②). Las meto en la fórmula de K, que vale 420 (③), y despejo x poco a poco (④).

[[PLAN
x = mg en CS₂ --[① lo que se conserva]--> 2,54 − x en agua --[② ÷ volumen de cada capa]--> concentraciones --[③ K = 420]--> ecuación --[④ despejo]--> !mg extraídos
]]

**① Lo que no sé lo llamo x**

$$\text{mg de I}_2\ \text{en el CS}_2 = x \qquad \text{mg de I}_2\ \text{que quedan en el agua} = 2{,}54 - x$$

**② Concentraciones** (mg entre mL; valen las mismas unidades en las dos capas porque se van a dividir)

$$[\text{I}_2]_{\text{CS}_2} = \dfrac{x}{10{,}0\ \text{mL}} \qquad [\text{I}_2]_{\text{agua}} = \dfrac{2{,}54 - x}{100\ \text{mL}}$$

**③ Las meto en K**

$$420 = \dfrac{\dfrac{x}{10{,}0}}{\dfrac{2{,}54 - x}{100}}$$

**④a · Quito las fracciones.** Dividir entre una fracción es multiplicar por la de abajo dada la vuelta:

$$420 = \dfrac{x}{10{,}0} \cdot \dfrac{100}{2{,}54 - x} = \dfrac{10\,x}{2{,}54 - x}$$

**④b · Paso el denominador multiplicando**

$$420\,(2{,}54 - x) = 10\,x \quad\Rightarrow\quad 1066{,}8 - 420\,x = 10\,x$$

**④c · Junto las x y despejo**

$$1066{,}8 = 430\,x \quad\Rightarrow\quad x = \dfrac{1066{,}8}{430} = 2{,}48\ \text{mg}$$

**Comprobación:** en el agua quedan 2,54 − 2,48 = 0,06 mg. Concentraciones: 2,48/10,0 = 0,248 mg/mL y 0,06/100 = 0,0006 mg/mL → 0,248/0,0006 ≈ 420 ✓

RESULTADO: **se extraen 2,48 mg de I₂** (el 97,7 % del que había)

**Lo que tienes que llevarte:**
- **K de reparto = concentración en un disolvente / concentración en el otro.** Cada concentración, con **su** volumen.
- **El soluto se conserva:** x en una capa y (total − x) en la otra. Siempre es una ecuación con una x.
- Con poco CS₂ (10 mL) ya se saca casi todo, porque K es muy grande.

<div class="newpage"></div>

## A3 · ¿A qué temperatura hierve el EcoSolv-3000? (Clausius-Clapeyron)

<div class="enun" markdown="1">
Un laboratorio de química orgánica trabaja con un nuevo disolvente experimental llamado EcoSolv-3000, cuya presión de vapor a 25 °C es de 120 mmHg. Este compuesto tiene una masa molar de 120 g/mol y una entalpía de vaporización (ΔH°vap) de 45,0 kJ/mol. ¿A qué temperatura hervirá EcoSolv-3000 a presión atmosférica?
</div>

[[IMG img/sem4_A3.svg 100%]]

**Datos:** Pvap = 120 mmHg a 25 °C · ΔHvap = 45,0 kJ/mol · M = 120 g/mol (**sobra**). **Me piden:** la temperatura de ebullición a presión atmosférica (760 mmHg).

**¿Qué pasa?** En un líquido, algunas moléculas escapan a la fase gas. En un recipiente cerrado, ese vapor hace una presión: la **presión de vapor**. **Cuanto más caliente está el líquido, más moléculas escapan y más presión de vapor hay.** Es la curva morada del dibujo, que sube cada vez más deprisa.

Un líquido **hierve** cuando su presión de vapor **iguala a la presión de fuera** (la atmosférica, 760 mmHg). En ese momento se pueden formar burbujas de vapor **dentro** del líquido, porque empujan tan fuerte como el aire de encima.

Así que la pregunta es: **¿a qué temperatura la presión de vapor llega a 760 mmHg?** Conozco **un punto** de la curva (25 °C, 120 mmHg), y la ecuación de **Clausius-Clapeyron** me dice cómo es la curva (depende de ΔHvap). Con eso puedo ir de un punto a otro.

$$\ln\dfrac{P_2}{P_1} = -\dfrac{\Delta H_{vap}}{R}\left(\dfrac{1}{T_2} - \dfrac{1}{T_1}\right)$$

**Ojo:** T siempre en **kelvin**, ΔHvap en **J/mol** para que cuadre con R = 8,314 J/(mol·K). Las presiones pueden ir en cualquier unidad, pero las dos en la misma (aquí mmHg), porque van divididas.

**Lo que vamos a hacer:** Pongo en orden los dos puntos: el que conozco (P₁, T₁) y el que busco (P₂ = 760 mmHg, T₂ = ?) (①). Calculo el logaritmo de P₂/P₁ (②). Despejo 1/T₂ de la ecuación (③) y le doy la vuelta para tener T₂ (④), que paso a °C.

[[PLAN
P₁ = 120 mmHg, T₁ = 298,15 K --[① P₂ = 760 mmHg]--> ln (P₂/P₁) --[② Clausius-Clapeyron]--> 1/T₂ --[③ doy la vuelta]--> T₂ en K --[④ − 273,15]--> !T de ebullición (°C)
]]

**① Los dos puntos**

$$P_1 = 120\ \text{mmHg},\ T_1 = 25 + 273{,}15 = 298{,}15\ \text{K} \qquad P_2 = 760\ \text{mmHg},\ T_2 = ?$$

$$\Delta H_{vap} = 45{,}0\ \text{kJ/mol} = 45\,000\ \text{J/mol}$$

**② El logaritmo**

$$\ln\dfrac{P_2}{P_1} = \ln\dfrac{760}{120} = \ln 6{,}333 = 1{,}846$$

**③a · Despejo el paréntesis.** Paso −ΔH/R al otro lado (multiplicando por −R/ΔH):

$$\dfrac{1}{T_2} - \dfrac{1}{T_1} = -\dfrac{R}{\Delta H_{vap}} \cdot \ln\dfrac{P_2}{P_1} = -\dfrac{8{,}314 \cdot 1{,}846}{45\,000} = -3{,}410\cdot10^{-4}\ \text{K}^{-1}$$

**③b · Despejo 1/T₂**

$$\dfrac{1}{T_2} = \dfrac{1}{298{,}15} - 3{,}410\cdot10^{-4} = 3{,}3540\cdot10^{-3} - 3{,}410\cdot10^{-4} = 3{,}0130\cdot10^{-3}\ \text{K}^{-1}$$

**④ Le doy la vuelta y paso a °C**

$$T_2 = \dfrac{1}{3{,}0130\cdot10^{-3}} = 331{,}9\ \text{K} \qquad 331{,}9 - 273{,}15 = 58{,}7\ ^\circ\text{C}$$

**Comprobación de sentido:** para que la presión de vapor suba de 120 a 760 mmHg hay que **calentar**, así que T₂ tiene que ser mayor que 25 °C ✓

RESULTADO: **hierve a ≈ 332 K = 58,7 °C**

**Lo que tienes que llevarte:**
- **Hervir = presión de vapor igual a la presión de fuera.** A presión atmosférica, P₂ = 760 mmHg.
- **Clausius-Clapeyron une dos puntos** de la curva de presión de vapor: si conoces uno y ΔHvap, sacas cualquier otro.
- **T en kelvin y ΔH en J/mol.** Y la **masa molar sobraba**: lee bien qué datos hacen falta.

<div class="newpage"></div>

## A4 · COBr₂ ⇌ Br₂ + CO: ¿cuánto Br₂ para que α sea del 50 %?

<div class="enun" markdown="1">
Se introduce en un recipiente de reacción de 1,000 L una muestra de 0,750 moles de COBr₂ y se permite que llegue al equilibrio COBr₂ (g) ⇌ Br₂ (g) + CO (g) a una temperatura de 454 K. Cuando se ha establecido este, se determina que se ha disociado el 57,1 % del material inicial. ¿Cuántos moles de Br₂ habría que añadir o quitar a la mezcla para que el grado de disociación sea del 50 %?
</div>

[[IMG img/sem4_A4.svg 100%]]

**Datos:** V = 1,000 L · 0,750 mol de COBr₂ al principio · T = 454 K · α = 57,1 % en el primer equilibrio. **Me piden:** cuántos moles de Br₂ añadir (o quitar) para que α = 50 %.

**¿Qué pasa?** Meto COBr₂ en un recipiente cerrado. Una parte se **rompe** (se disocia) en Br₂ y CO, pero no todo: llega un momento en que se rompe tanto como se vuelve a formar. Es el **equilibrio**.

El **grado de disociación (α)** dice qué fracción del COBr₂ inicial se ha roto: α = 57,1 % significa que de cada 100 COBr₂ se han roto 57,1.

Me piden que se rompa **menos**, solo el 50 %. ¿Cómo lo consigo? Con **Le Châtelier**: si **añado un producto** (Br₂), el equilibrio "se defiende" gastando producto, o sea, **se va hacia la izquierda**: se vuelve a formar COBr₂ y la disociación baja. Así que habrá que **añadir** Br₂, no quitar.

**La clave es que la Kc no cambia**, porque la temperatura no cambia. Así que:
1. Con el primer equilibrio (α = 57,1 %) **calculo la Kc**.
2. En el segundo equilibrio (α = 50 %) **conozco el COBr₂ y el CO**, y con la misma Kc **despejo el Br₂** que tiene que haber.
3. Comparo ese Br₂ con el que se ha formado por la reacción: la diferencia es lo que he añadido.

Como V = 1,000 L, **moles = concentración** (mol/L) y puedo trabajar directamente con moles.

$$\text{COBr}_2\,(g) \rightleftharpoons \text{Br}_2\,(g) + \text{CO}\,(g) \qquad K_c = \dfrac{[\text{Br}_2]\,[\text{CO}]}{[\text{COBr}_2]}$$

**Lo que vamos a hacer:** Con α = 57,1 % hago la tabla del primer equilibrio (①) y calculo Kc (②). Para el segundo equilibrio, con α = 50 %, saco el COBr₂ que queda y el CO que se ha formado (③). El CO solo sale de la reacción, pero el Br₂ también lo añado yo, así que no lo sé. Lo despejo de la misma Kc (④). Por último, el Br₂ que hay menos el que ha formado la reacción es el que he añadido (⑤).

[[PLAN
Equilibrio 1 :: 0,750 mol, α = 0,571 --[① tabla]--> mol en equilibrio --[② Kc = Br₂·CO / COBr₂]--> Kc = 0,570
Equilibrio 2 :: α = 0,50 --[③ tabla]--> COBr₂ y CO --[④ misma Kc]--> Br₂ que tiene que haber --[⑤ − Br₂ de la reacción]--> !Br₂ añadido
]]

**① Tabla del primer equilibrio** (se disocia el 57,1 % de 0,750 mol: 0,750 · 0,571 = 0,4283 mol)

| | COBr₂ | Br₂ | CO |
|---|---|---|---|
| Inicio (mol) | 0,750 | 0 | 0 |
| Cambio | −0,4283 | +0,4283 | +0,4283 |
| **Equilibrio 1** | **0,3218** | **0,4283** | **0,4283** |

(Por cada COBr₂ que se rompe sale 1 Br₂ y 1 CO.)

**② Kc** (V = 1 L, así que mol = mol/L)

$$K_c = \dfrac{[\text{Br}_2]\,[\text{CO}]}{[\text{COBr}_2]} = \dfrac{0{,}4283 \cdot 0{,}4283}{0{,}3218} = 0{,}570$$

**③ Tabla del segundo equilibrio** (α = 50 %: se ha roto la mitad del COBr₂ inicial, 0,375 mol). Llamo «a» a los moles de Br₂ que añado:

| | COBr₂ | Br₂ | CO |
|---|---|---|---|
| Inicio (mol) | 0,750 | **a** (lo que añado) | 0 |
| Cambio | −0,375 | +0,375 | +0,375 |
| **Equilibrio 2** | **0,375** | **0,375 + a** | **0,375** |

(Como la Kc no depende del camino, puedo pensar que pongo el Br₂ desde el principio. Sale lo mismo que si lo añado al equilibrio 1.)

**④ Misma Kc → despejo el Br₂ del equilibrio 2**

$$0{,}570 = \dfrac{[\text{Br}_2] \cdot 0{,}375}{0{,}375} \quad\Rightarrow\quad [\text{Br}_2] = 0{,}570\ \text{mol}$$

(El 0,375 de arriba y el de abajo se van: el Br₂ que tiene que haber es justo el valor de Kc.)

**⑤ Br₂ añadido**

$$0{,}375 + a = 0{,}570 \quad\Rightarrow\quad a = 0{,}570 - 0{,}375 = 0{,}195\ \text{mol de Br}_2$$

**Comprobación de sentido:** sale **positivo**, así que hay que **añadir** Br₂, como decía Le Châtelier (más producto → hacia la izquierda → se disocia menos) ✓. Y con la Kc: 0,570 · 0,375 / 0,375 = 0,570 ✓

RESULTADO: **hay que añadir ≈ 0,195 mol de Br₂**

**Lo que tienes que llevarte:**
- **α (grado de disociación) = moles que se rompen / moles iniciales.** Con α haces la tabla inicio-cambio-equilibrio.
- **La Kc solo cambia con la temperatura.** Si añades o quitas sustancias, el equilibrio se mueve, pero la Kc es la misma. Por eso se calcula en un equilibrio y se usa en el otro.
- **Le Châtelier para saber si añadir o quitar:** si quiero que se disocie menos, añado un producto (o quito, si quiero que se disocie más). Y compruébalo con el signo del resultado.
