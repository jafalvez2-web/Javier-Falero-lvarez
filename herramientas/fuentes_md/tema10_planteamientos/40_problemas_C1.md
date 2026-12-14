## Tipo C · Fabricar o ajustar un tampón con un ácido o una base fuerte

**Cómo reconocerlo:** tienes un ácido débil, una base débil o una de sus sales (a veces un tampón ya hecho) y **añades un ácido fuerte (HCl, H₂SO₄) o una base fuerte (NaOH, KOH)** para **llegar a un pH**. Te preguntan **cuánto** fuerte hace falta (mL, g), a veces **si hay que echar ácido o base**, y muchas veces la **Π** del tampón final o **cuánto hay que diluir**.

### La teoría que necesitas para este tipo (explicada desde cero)

#### Paso 1 · El fuerte reacciona hasta el final

[[IMG img/t10_TC_pelicula.svg 100%]]

Un ácido débil y su base conjugada **no** reaccionan entre sí (tipo B). Pero un **fuerte** sí: el OH⁻ de la NaOH le arranca el H⁺ a un ácido débil, y el H₃O⁺ del HCl se lo da a una base débil. Y lo hacen **del todo** (→, no ⇌), porque el fuerte es mucho más fuerte que cualquier cosa del vaso (diap. 7: el H⁺ pasa del ácido más fuerte a la base más fuerte).

$$\text{HA} + \text{OH}^- \to \text{A}^- + \text{H}_2\text{O} \qquad \text{A}^- + \text{H}_3\text{O}^+ \to \text{HA} + \text{H}_2\text{O}$$

**Con las salas:** el fuerte es una puerta de **solo ida**. Una vez que el OH⁻ le ha quitado el H⁺ al ácido, **no se lo devuelve nunca**. Por eso se hace como un problema de **«reactivo limitante»**: es como hacer bocadillos con 10 panes y 4 lonchas. Solo puedes hacer 4 bocadillos: las lonchas (lo que hay menos) **se acaban enteras** y **sobran** 10 − 4 = 6 panes. Aquí igual: se gasta entero el que hay menos, y del otro sobra la diferencia.

**La idea clave:** si echo **menos** fuerte que débil, el fuerte se gasta entero y **fabrica** la otra forma del par. Ya tengo las dos: **un tampón** (diap. 27, métodos 2, 3, 5 y 6).

**Ejemplo con números:** 10 mmol de acético + 4 mmol de NaOH → reaccionan 4 (la NaOH es lo que hay menos) → quedan 10 − 4 = 6 mmol de acético y se forman 4 de acetato (cada OH⁻ que reacciona fabrica un acetato) → pH = 4,74 + log (4/6) = 4,74 − 0,18 = **4,56**.

#### Paso 2 · La tabla de mmol: antes · reacciona · después

[[IMG img/t10_TC_mmol.svg 100%]]

Todos los problemas de este tipo son **esta tabla**. Lo que hay que saber hacer es:
1. Poner en la fila «antes» los mmol de cada uno (M × mL).
2. Ver **quién se acaba**: el que hay menos (casi siempre, el fuerte).
3. La fila «después» va a **Henderson-Hasselbalch**.

#### Paso 3 · Al revés: me dan el pH y la incógnita son los mmol del fuerte

Es lo que más cae. Llamo **y** a los mmol de fuerte que echo:

| | HA | OH⁻ | A⁻ |
|---|---|---|---|
| Antes | n | y | 0 |
| Después | n − y | 0 | y |

$$\text{pH} = pK_a + \log\dfrac{y}{n - y}$$

**Cómo se despeja la y, paso a paso** (es siempre igual; lo vas a hacer en casi todos los problemas, así que míralo despacio):
1. Paso el pKa restando y quito el log con la tecla 10ˣ (Paso 4 del Tipo B): y/(n − y) = 10^(pH − pKa). Ese número lo calculo ya y lo llamo **r**.
2. Paso el (n − y) de abajo arriba multiplicando: y = r·(n − y) = r·n − r·y.
3. Junto las y a la izquierda (el −r·y pasa sumando): y + r·y = r·n. «Saco factor común»: y + r·y es (1 + r)·y (igual que V₁ + 0,5·V₁ = 1,5·V₁ en el Tipo B).
4. Divido entre (1 + r):

$$y = \dfrac{r\,n}{1 + r} \qquad \text{(molde 1)}$$

**Ejemplo:** 125 mmol de NH₄Cl (NH₄⁺ es el ácido), quiero pH 9,00 con NaOH (pKa 9,255). r = 10^(9,00 − 9,255) = 10⁻⁰·²⁵⁵ = 0,556 → y = 0,556 · 125 / 1,556 = 69,5/1,556 = **44,7 mmol** de NaOH (P10-44). **Comprobación:** quedan 125 − 44,7 = 80,3 de NH₄⁺ y se forman 44,7 de NH₃ → 9,255 + log (44,7/80,3) = 9,255 − 0,254 = 9,00 ✓

**Los otros dos moldes** (salen con los mismos pasos 1-4):
- **Molde 2 · echo HCl a una base** (B + H₃O⁺ → BH⁺, o A⁻ + H₃O⁺ → HA): ahora la base es la que **baja**, n − y, y va **arriba**; el ácido que fabrico, y, va abajo. (n − y)/y = r → n − y = r·y → n = y + r·y = (1 + r)·y → **y = n/(1 + r)**. Ejemplo: 80 mmol de (HOCH₂)₃CNH₂, r = 0,871 → y = 80/1,871 = 42,8 mmol (P10-24).
- **Molde 3 · al principio ya había de las dos formas** (un tampón hecho al que echo un poco de fuerte): por ejemplo (a − y)/(b + y) = r. No te aprendas fórmula: paso (b + y) arriba → a − y = r·b + r·y → números a un lado y las y al otro → a − r·b = (1 + r)·y → y = (a − r·b)/(1 + r). Es lo que hiciste en el P10-15 y el P10-16 del Tipo B.

**Siempre, al final, comprueba**: mete la y en el cociente y mira que sale r.

#### Paso 4 · ¿Echo ácido o base? ¿Con qué par me quedo?

- **Calcula primero el pH de lo que tienes.** Si es mayor que el que quieres, echa **ácido** (HCl); si es menor, **base** (NaOH).
- **Con polipróticos, mira entre qué dos pKa cae el pH que quieres**: ese es el par final. Y cuenta los H que hay que quitar **antes** de llegar a ese par.

**Ejemplo:** Na₂HPO₄ y quiero pH 3,00. El 3,00 está cerca de pKa1 (2,15): el par final es **H₃PO₄/H₂PO₄⁻**. Primero el HCl tiene que pasar **todo** el HPO₄²⁻ a H₂PO₄⁻ (un H por cada uno) y después, **un poco más**, para fabricar H₃PO₄ (P10-30).

#### Paso 5 · Base débil: lo mismo, con el pKa del ácido conjugado

NH₃, aminas ((CH₃CH₂)₃N, (CH₃)₃N, (HOCH₂)₃CNH₂): pKa = 14 − pKb. El HCl fabrica BH⁺: B + H₃O⁺ → BH⁺. La sal BH⁺Cl⁻ con NaOH fabrica B: BH⁺ + OH⁻ → B + H₂O.

**Recuerda en tres líneas:**
1. **El fuerte reacciona del todo** y fabrica la otra forma del par.
2. **Tabla de mmol** → la fila «después» a Henderson-Hasselbalch.
3. Si me dan el pH: r = 10^(pH − pKa) y despejo la y con el molde que toque (Paso 3).

#### Paso 6 · Las seis maneras de preparar un tampón (diap. 26-27)

Primero se elige el par (**pKa cerca del pH**), luego el cociente con H-H y luego las cantidades. Y hay seis maneras de tener las dos formas a la vez; **ya las has visto todas en los problemas**:

| Con un ácido débil HA | Problema | Con una base débil B | Problema |
|---|---|---|---|
| HA + su sal NaA | P10-15, P10-22 | B + su sal BH⁺Cl⁻ | P10-43 |
| **HA + un poco de NaOH** (se forma A⁻) | P10-28, P10-47 b | **B + un poco de HCl** (se forma BH⁺) | P10-24, P10-38 |
| **NaA + un poco de HCl** (se forma HA) | P10-30, P10-45 | **BH⁺Cl⁻ + un poco de NaOH** (se forma B) | P10-40, P10-44 |

**La clave de las de «un poco de fuerte»:** el fuerte se gasta **entero** y fabrica la otra forma. Si echas demasiado (igual o más que el débil), ya no hay tampón.

### Antes de los problemas: las herramientas de cálculo

**1. mmol de fuertes y sus «H» o «OH».** HCl → 1 H⁺. **H₂SO₄ → 2 H⁺** (P10-33). NaOH, KOH → 1 OH⁻. Sólidos: g / M (en mg/mmol). KOH 8,68 g = 8680 mg / 56,11 = 155 mmol.

**2. Disoluciones comerciales** (densidad y riqueza): para pasar a molaridad, me imagino **1 L** de la botella (puedo elegir cualquier volumen: la molaridad no depende de cuánto coja). Ejemplo: HCl 37 %, d = 1,19 g/mL:
1. 1 L = 1000 mL pesa 1000 · 1,19 = 1190 g (la densidad dice cuántos g pesa cada mL).
2. Solo el 37 % es HCl: 1190 · 0,37 = 440 g de HCl.
3. A moles: 440 g / 36,5 g/mol = 12,06 mol. Están en 1 L → **12,06 M**.

**3. Disoluciones isoosmóticas** (Tema 8): «la misma Π que el NaCl al x %» → misma **concentración total de especies disueltas**. Sin «i»: escribo la disociación del NaCl, NaCl → Na⁺ + Cl⁻. NaCl 1 % = 10 g/L / 58,44 = 0,171 M → [Na⁺] = [Cl⁻] = 0,171 M → **c_total = 0,342 M**. Con eso saco el volumen final: V = mmol totales de especies / 0,342.

**4. Diluir no cambia el pH de un tampón**: el cociente base/ácido es el mismo (se diluyen igual los dos). Pero sí cambia la Π.

**5. Las especies del tampón final** (para la Π, sin «i»): escribo la disociación de cada sal y la reacción del fuerte, y sumo: ácido débil + base conjugada + **todos los espectadores** (Na⁺, K⁺, Cl⁻, SO₄²⁻). El fuerte que reacciona deja **su ion espectador** (el Cl⁻ del HCl, el Na⁺ de la NaOH).

### La historia, momento a momento

1. **Lo que tengo.** El débil (o su sal, o un tampón): lo paso a **mmol**. Calculo su pH para saber si tengo que subir o bajar.
2. **Echo el fuerte (y mmol).** Reacciona **del todo** con la forma del par que le toca: el OH⁻ con el ácido, el H₃O⁺ con la base. Tabla: antes · reacciona · después.
3. **Lo que queda.** Un tampón con n − y y y (o n + y y m − y). Henderson-Hasselbalch con el pH que me piden → despejo y → mL o g.

**Qué pienso en cada momento:**
- En **lo que tengo**: ¿qué pH tiene? ¿Subir o bajar? ¿Qué par tendré al final (pKa más cerca del pH)?
- En **echo el fuerte**: ¿qué especie se come? ¿Hay que pasar antes por otro H (polipróticos)?
- En **lo que queda**: ¿qué espectadores quedan, para la Π?

[[PLAN
lo que tengo --[① M × mL]--> n mmol --[② ¿subir o bajar? ¿qué par?]--> NaOH ó HCl --[③ tabla con y]--> n − y · y --[④ H-H con el pH pedido]--> y = r·n/(1 + r) --[⑤ ÷ M  ó  × masa molar]--> !mL ó g
cada especie del vaso --[⑥ suma × R·T]--> !Π
]]

##### P10-23 · 2ª convocatoria, 1 de julio de 2026 (ej. 6) · KH₂PO₄ + KOH sólido hasta pH 7,00, y su Π a 37 °C

[[SOL 191:636-717]]

[[IMG img/t10_P10-23.svg 100%]]

⚠️ Este examen **no trae la solución del profesor**: el resultado es el mío.

### Los detalles del enunciado

- **«500 mL de una disolución de KH₂PO₄ 0,800 M»**: el vaso del que parto. El KH₂PO₄ es una sal: da K⁺ y **H₂PO₄⁻**.
- **«la cantidad de KOH sólido (en g) que habría que añadir»**: el KOH es una **base fuerte**. Lo echo en polvo (sólido), con la espátula, y me piden los **gramos**.
- **«para preparar una disolución reguladora de pH 7,00»**: echo KOH hasta que el vaso sea un tampón de pH 7,00.
- **«la presión osmótica de la disolución resultante a 37 °C»**: la Π del vaso final. T = 37 + 273,15 = 310,15 K.
- **«pKa1 = 2,15; pKa2 = 7,20; pKa3 = 12,38. M(KOH) = 56,11 g/mol»**: los tres pKa del fosfórico, y lo que pesa un mol de KOH.
- **«Supón que la adición de KOH no modifica el volumen»**: el polvo no cambia el volumen: sigue habiendo **500 mL** (lo necesito para la Π).

**Datos:** KH₂PO₄ 0,800 M, 500 mL · pKa1 = 2,15, pKa2 = 7,20, pKa3 = 12,38 · M(KOH) = 56,11 g/mol · 37 °C. **Me piden:** los g de KOH y la Π.

**Antes de nada: son DOS momentos.**

| Momento | Qué hay | Qué pasa |
|---|---|---|
| **1** | solo KH₂PO₄ (H₂PO₄⁻) | anfótero: pH 4,68. Quiero 7,00 → hay que subirlo |
| **2** | + KOH | cada OH⁻ convierte un H₂PO₄⁻ en HPO₄²⁻ → tampón de pH 7,00 |

**Lo que vamos a hacer:**
- ① Qué hay en el vaso al principio y si hay que subir o bajar el pH.
- ② Qué hace el KOH y qué pareja queda.
- ③ La tabla en mmol, Henderson-Hasselbalch y despejo la y.
- ④ De mmol a gramos.
- ⑤ La Π.

[[PLAN
400 mmol H₂PO₄⁻ + y mmol OH⁻ --[③ tabla: quedan 400 − y y y · H-H con pKa2]--> y/(400 − y) = 10^−0,20 = 0,631 --[despejo]--> y = 154,7 mmol --[④ × 56,11 mg/mmol]--> !8,68 g de KOH
K⁺ 554,7 + H₂PO₄⁻ 245,3 + HPO₄²⁻ 154,7 mmol --[⑤ ÷ 500 mL · Π = c·R·T]--> !Π = 48,6 atm
]]

#### 🧪 Momento 1 · El vaso de KH₂PO₄, antes de echar nada

[[IMG img/t10_P10-23_L1.svg 100%]]

**① Qué hay.** La sal se rompe entera (→):

**Reacción** KH₂PO₄ → K⁺ + H₂PO₄⁻

Los mmol: 500 mL · 0,800 M = **400 mmol de H₂PO₄⁻** (y 400 de K⁺).

**¿Qué pH tiene ahora?** El H₂PO₄⁻ es un **anfótero**, como en el P10-19 (vaso 2): pH = (pKa1 + pKa2)/2 = (2,15 + 7,20)/2 = **4,68**.

**¿Subir o bajar?** Estoy en 4,68 y quiero 7,00: hay que **subir** → echo una **base**. Por eso el enunciado dice KOH ✔.

#### 🧪 Momento 2 · Echo el KOH

[[IMG img/t10_P10-23_L2.svg 100%]]

**② Qué hace el KOH, momento a momento** (Paso 1 de este tipo):
1. Es una base fuerte: se rompe **entera** (→) en K⁺ y OH⁻.

**Reacción** KOH → K⁺ + OH⁻

2. Cada OH⁻ le quita un H a un H₂PO₄⁻. ¿Cuál de sus dos H? El que le queda «suelto», el 2.º. El H₂PO₄⁻ se convierte en **HPO₄²⁻**, y el OH⁻ en agua. Va **del todo** (→):

**Reacción** H₂PO₄⁻ + OH⁻ → HPO₄²⁻ + H₂O

3. El K⁺ no hace nada (pero cuenta para la Π).

**¿Qué pareja queda?** H₂PO₄⁻ (lo que sobra) y HPO₄²⁻ (lo que se fabrica): se diferencian en el **2.º H** → va el **pKa2 = 7,20**. Además, 7,00 está muy cerca de 7,20 ✔. Es un tampón: **H-H**.

**③ La tabla en mmol** (Paso 2). El KOH que echo lo llamo **y mmol**. Echo menos KOH que H₂PO₄⁻, así que el KOH se acaba entero:

| | H₂PO₄⁻ | OH⁻ (del KOH) | HPO₄²⁻ |
|---|---|---|---|
| Antes (mmol) | 400 | y | 0 |
| Reacciona | −y | −y | +y |
| **Después** | **400 − y** | **0** | **y** |

**Henderson-Hasselbalch con pH 7,00.** Arriba la base (HPO₄²⁻, y), abajo el ácido (H₂PO₄⁻, 400 − y):

$$7{,}00 = 7{,}20 + \log\dfrac{y}{400 - y}$$

Despejo la y paso a paso (es el molde 1 del Paso 3):
1. Paso el 7,20 restando: log[y/(400 − y)] = 7,00 − 7,20 = **−0,20**.
2. Quito el log con 10 elevado a: y/(400 − y) = 10⁻⁰·²⁰ = **0,631**.
3. Paso el (400 − y) multiplicando: y = 0,631 · (400 − y).
4. Reparto el 0,631: 0,631 · 400 = 252,4 → y = 252,4 − 0,631·y.
5. Junto las y a la izquierda: sumo 0,631·y a los dos lados → y + 0,631·y = 252,4 → **1,631·y = 252,4**.
6. Paso el 1,631 dividiendo: y = 252,4 / 1,631 = **154,7 mmol de KOH**.

$$y = \dfrac{0{,}631\cdot 400}{1{,}631} = \dfrac{252{,}4}{1{,}631} = 154{,}7\ \text{mmol}$$

**Compruebo:** quedan 400 − 154,7 = **245,3 mmol de H₂PO₄⁻** y se forman **154,7 mmol de HPO₄²⁻**. 154,7 / 245,3 = 0,631 → log 0,631 = −0,20 → pH = 7,20 − 0,20 = **7,00** ✔.

**¿Tiene sentido?** pH 7,00 está un poco por debajo del pKa2 (7,20), así que tiene que quedar algo más de ácido que de base: 245,3 > 154,7 ✔.

**④ De mmol a gramos.** Un mol de KOH pesa 56,11 g, es decir, **un mmol pesa 56,11 mg**:
1. 154,7 mmol · 56,11 mg/mmol = 8680 mg.
2. 8680 mg = **8,68 g de KOH** (1 g = 1000 mg).

$$m = 154{,}7\ \text{mmol}\cdot 56{,}11\ \dfrac{\text{mg}}{\text{mmol}} = 8680\ \text{mg} = 8{,}68\ \text{g}$$

#### ⑤ La presión osmótica del vaso final

Para la Π cuenta **todo lo disuelto** (sin «i»: escribo qué hay y lo sumo). Miro la fila «después» de la tabla y los iones que no reaccionan:
- **K⁺:** 400 (del KH₂PO₄) + 154,7 (del KOH) = **554,7 mmol**. Los dos dan K⁺.
- **H₂PO₄⁻:** **245,3 mmol** (lo que sobra).
- **HPO₄²⁻:** **154,7 mmol** (lo que se fabrica).
- El OH⁻ ya no está: se ha convertido en agua.

1. Sumo: 554,7 + 245,3 + 154,7 = **954,7 mmol**.
2. En 500 mL (el KOH no cambia el volumen): 954,7 / 500 = **1,909 M**.
3. Π = c · R · T, con R = 0,08206 atm·L/(mol·K) y T = 310,15 K.

$$\Pi = c\cdot R\cdot T = 1{,}909\cdot 0{,}08206\cdot 310{,}15 = 48{,}6\ \text{atm}$$

1. 1,909 · 0,08206 = 0,1567.
2. 0,1567 · 310,15 = **48,6 atm**.

**¿Tiene sentido?** Es mucha presión porque el vaso está muy concentrado (casi 2 M de cosas disueltas) ✔.

RESULTADO: **8,68 g de KOH · Π = 48,6 atm** (⚠️ sin solución del profesor)

**Lo que tienes que llevarte:**
- **KOH sólido = mmol directos** (g/M). Sin volumen que añadir.
- **El K⁺ del KOH también cuenta en la Π.**

##### P10-24 · Segundo parcial, 18 de diciembre de 2025 (ej. 2) · Tris base ((HOCH₂)₃CNH₂) + HCl hasta pH 8,00

[[SOL 186:262-371]]

[[IMG img/t10_P10-24.svg 100%]]

⚠️ Este examen **no trae la solución del profesor**: el resultado es el mío.

### Los detalles del enunciado

- **«El compuesto "Tris base" (tris(hidroximetil)aminometano, (HOCH₂)₃C-NH₂)»**: «Tris» es solo el nombre corto de la molécula **(HOCH₂)₃CNH₂**. Lo importante es el final, **–NH₂**: es una amina, como el NH₃. Puede **coger un H** y convertirse en (HOCH₂)₃CNH₃⁺. Es una **base débil**.
- **«es una base que se utiliza para la formación de tampones»**: con su ácido conjugado, (HOCH₂)₃CNH₃⁺, forma un tampón.
- **«100 mL de una disolución de Tris base 0,80 M»**: el vaso de partida.
- **«y HCl 1,5 M»**: un ácido fuerte que voy a echar.
- **«a) El pH de la disolución de Tris base de partida»**: el pH del vaso antes de echar nada, como en el Tipo A.
- **«b) ¿Qué volumen de HCl 1,5 M hay que añadir para obtener dicha disolución reguladora?»**: cuántos mL de HCl para llegar a pH 8,00.
- **«pKb = 5,94»**: la de la base. Para Henderson-Hasselbalch necesitaré el pKa de su pareja.

**Datos:** (HOCH₂)₃CNH₂ 0,80 M, 100 mL · pKb = 5,94 · HCl 1,5 M · pH final 8,00. **Me piden:** el pH de partida y los mL de HCl.

**Antes de nada: son DOS momentos.**

| Momento | Qué hay | Qué es | Cómo se hace |
|---|---|---|---|
| **1** | solo (HOCH₂)₃CNH₂ | una base débil | tabla con la Kb |
| **2** | + HCl | cada H₃O⁺ convierte una base en su ácido → tampón | tabla en mmol + H-H al revés |

⚠️ (En los exámenes de 2012 y 2014 dan pKb = 8,1 para esta misma molécula. Usa siempre el del enunciado.)

**Lo que vamos a hacer:**
- Momento 1: la Kb, la tabla y el pH (①).
- Momento 2: qué hace el HCl (②), el pKa de la pareja (③), la tabla en mmol y la y (④), y los mL (⑤).

[[PLAN
Momento 1: (HOCH₂)₃CNH₂ 0,80 M --[① Kb = 10^−5,94 · tabla, x = √(Kb·c)]--> [OH⁻] = 9,58·10⁻⁴ M --[pH = 14 − pOH]--> !pH 10,98
Momento 2: 80 mmol base + y mmol H₃O⁺ --[③ pKa = 14 − 5,94 = 8,06 · ④ (80 − y)/y = 10^−0,06]--> y = 42,8 mmol --[⑤ ÷ 1,5 M]--> !28,5 mL de HCl
]]

#### 🧪 Momento 1 · El (HOCH₂)₃CNH₂ solo

[[IMG img/t10_P10-24_L1.svg 100%]]

**① Su Kb.** Kb = 10 elevado a menos el pKb:

$$K_b = 10^{-5{,}94} = 1{,}15\cdot 10^{-6}$$

**La tabla** (como el profesor en el Ejercicio 10.3, que es de una base). La base le quita un H al agua y deja un OH⁻, pero solo unas pocas (⇌):

**Reacción** (HOCH₂)₃CNH₂ + H₂O ⇌ (HOCH₂)₃CNH₃⁺ + OH⁻

| | (HOCH₂)₃CNH₂ | (HOCH₂)₃CNH₃⁺ | OH⁻ |
|---|---|---|---|
| Inicio (M) | 0,80 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,80 − x** | **x** | **x** |

$$K_b = \dfrac{[\text{(HOCH}_{2}\text{)}_{3}\text{CNH}_{3}^{+}]\cdot[\text{OH}^{-}]}{[\text{(HOCH}_{2}\text{)}_{3}\text{CNH}_{2}]} = \dfrac{x\cdot x}{0{,}80 - x} = 1{,}15\cdot 10^{-6}$$

**¿Quito la x de «0,80 − x»?** Sí: 100·Kb = 1,15·10⁻⁴, y 0,80 es muchísimo mayor. Queda x²/0,80 = 1,15·10⁻⁶:
1. Paso el 0,80 multiplicando: x² = 1,15·10⁻⁶ · 0,80 = 9,19·10⁻⁷.
2. Hago la raíz: x = √(9,19·10⁻⁷) = **9,58·10⁻⁴ M**.

**Ojo:** la x es el **[OH⁻]** (la reacción suelta OH⁻). Primero el pOH y luego el pH:
1. pOH = −log(9,58·10⁻⁴) = 3,02.
2. pH = 14 − 3,02 = **10,98**.

**¿Tiene sentido?** Es una base, así que el pH es mayor que 7 ✔. Solo reacciona 9,58·10⁻⁴/0,80 = 0,0012: **1 de cada 830**.

**¿Subir o bajar?** Estoy en 10,98 y quiero 8,00: hay que **bajar** → echo un **ácido** (el HCl del enunciado) ✔.

#### 🧪 Momento 2 · Echo el HCl

[[IMG img/t10_P10-24_L2.svg 100%]]

**② Qué hace el HCl, momento a momento** (Paso 1 de este tipo):
1. Es un ácido fuerte: se rompe **entero** (→): HCl + H₂O → H₃O⁺ + Cl⁻.
2. Cada H₃O⁺ le **da su H** a una molécula de (HOCH₂)₃CNH₂, que se convierte en (HOCH₂)₃CNH₃⁺. Va **del todo** (→):

**Reacción** (HOCH₂)₃CNH₂ + H₃O⁺ → (HOCH₂)₃CNH₃⁺ + H₂O

3. El Cl⁻ no hace nada.

Lo que queda es base que sobra + su ácido fabricado: un **tampón**.

**③ El pKa de la pareja.** Henderson-Hasselbalch usa el **pKa** del ácido, (HOCH₂)₃CNH₃⁺, y me han dado el pKb de la base. Como son pareja, pKa + pKb = 14:

$$\text{p}K_a = 14 - \text{p}K_b = 14 - 5{,}94 = 8{,}06$$

El pH que quiero (8,00) está pegado a 8,06: me va a salir **casi mitad y mitad**.

**④ La tabla en mmol** (Paso 2). Los mmol de base: 100 mL · 0,80 M = **80 mmol**. El HCl que echo lo llamo **y mmol**:

| | (HOCH₂)₃CNH₂ | H₃O⁺ (del HCl) | (HOCH₂)₃CNH₃⁺ |
|---|---|---|---|
| Antes (mmol) | 80 | y | 0 |
| Reacciona | −y | −y | +y |
| **Después** | **80 − y** | **0** | **y** |

**Henderson-Hasselbalch con pH 8,00.** Arriba la base (la que no tiene el H): (HOCH₂)₃CNH₂, que es 80 − y. Abajo el ácido: (HOCH₂)₃CNH₃⁺, que es y.

$$8{,}00 = 8{,}06 + \log\dfrac{80 - y}{y}$$

Despejo la y paso a paso (es el molde 2 del Paso 3):
1. Paso el 8,06 restando: log[(80 − y)/y] = 8,00 − 8,06 = **−0,06**.
2. Quito el log con 10 elevado a: (80 − y)/y = 10⁻⁰·⁰⁶ = **0,871**.
3. La y de abajo la paso multiplicando: 80 − y = 0,871·y.
4. Junto las y a la derecha: sumo y a los dos lados → 80 = 0,871·y + y = **1,871·y**.
5. Paso el 1,871 dividiendo: y = 80 / 1,871 = **42,8 mmol de HCl**.

$$y = \dfrac{80}{1{,}871} = 42{,}8\ \text{mmol}$$

**Compruebo:** quedan 80 − 42,8 = **37,2 mmol de (HOCH₂)₃CNH₂** y se forman **42,8 mmol de (HOCH₂)₃CNH₃⁺**. 37,2 / 42,8 = 0,87 → log 0,87 = −0,06 → pH = 8,06 − 0,06 = **8,00** ✔.

**¿Tiene sentido?** pH 8,00 un pelín por debajo del pKa (8,06) → un poco más de ácido que de base: 42,8 > 37,2 ✔. Casi mitad y mitad, como había pensado.

**⑤ De mmol a mL.** El HCl es 1,5 M: 1,5 mmol en cada mL:

$$V = \dfrac{42{,}8\ \text{mmol}}{1{,}5\ \text{mmol/mL}} = 28{,}5\ \text{mL}$$

RESULTADO: **a) pH = 10,98 · b) 28,5 mL de HCl 1,5 M** (⚠️ sin solución del profesor)

**Lo que tienes que llevarte:**
- **Base débil + HCl**: la base va arriba del log (n − y) y el ácido conjugado abajo (y).
- **Me dan pKb → pKa = 14 − pKb** para Henderson-Hasselbalch.

##### P10-25 · 3ª convocatoria, 16 de octubre de 2025 (ej. 5) · K₂HPO₄ + HCl: pH antes y después, y su Π

[[SOL 183:172-304]]

[[IMG img/t10_P10-25.svg 100%]]

### Los detalles del enunciado

- **«100 mL de una disolución de K₂HPO₄ 0,500 M»**: el vaso de partida. El K₂HPO₄ es una sal: da 2 K⁺ y **HPO₄²⁻**.
- **«el pH antes y después de añadir 20,0 mL de HCl 0,90 M»**: dos pH: el del vaso solo, y el del vaso después de echarle HCl (un ácido fuerte).
- **«y la presión osmótica a 25 °C tras la adición del HCl»**: la Π del vaso final.
- **«suponiendo volúmenes aditivos»**: el volumen final es la suma: 100 + 20,0 = **120 mL**.
- **«pKa1 = 2,15; pKa2 = 7,20; pKa3 = 12,38»**: los del fosfórico.

**Datos:** K₂HPO₄ 0,500 M, 100 mL · HCl 0,90 M, 20,0 mL · pKa2 = 7,20 · pKa3 = 12,38 · 25 °C. **Me piden:** el pH antes, el pH después y la Π.

**Antes de nada: son DOS momentos.** Aquí no hay que despejar ninguna y: me dan cuánto HCl echo. Es el Paso 1 de este tipo **hacia delante**: echo el fuerte, miro qué queda y calculo el pH.

| Momento | Qué hay | Qué es | Cómo se hace |
|---|---|---|---|
| **1** | solo K₂HPO₄ (HPO₄²⁻) | un anfótero | media de dos pKa |
| **2** | + 18 mmol de HCl | tampón H₂PO₄⁻ / HPO₄²⁻ | tabla en mmol + H-H |

**Lo que vamos a hacer:**
- Momento 1: qué hay (①) y el pH del anfótero (②).
- Momento 2: los mmol de HCl y qué hace (③), la tabla (④), el pH (⑤) y la Π (⑥).

[[PLAN
Momento 1: HPO₄²⁻ 0,500 M --[② anfótero: (pKa2 + pKa3)/2]--> !pH 9,79
Momento 2: 50 mmol HPO₄²⁻ + 18 mmol H₃O⁺ --[④ tabla: quedan 32 y se forman 18]--> 32 HPO₄²⁻ + 18 H₂PO₄⁻ --[⑤ H-H con pKa2]--> !pH 7,45
Π: K⁺ 100 + Cl⁻ 18 + HPO₄²⁻ 32 + H₂PO₄⁻ 18 = 168 mmol --[⑥ ÷ 120 mL · Π = c·R·T]--> !Π = 34 atm
]]

#### 🧪 Momento 1 · El K₂HPO₄ solo

[[IMG img/t10_P10-25_L1.svg 100%]]

**① Qué hay.** La sal se rompe entera (→):

**Reacción** K₂HPO₄ → 2 K⁺ + HPO₄²⁻

Los mmol: 100 mL · 0,500 M = **50 mmol de HPO₄²⁻**, y el doble de K⁺: 2 · 50 = **100 mmol de K⁺**.

**② El HPO₄²⁻ es un anfótero.** Mira la fila: H₃PO₄ → H₂PO₄⁻ → **HPO₄²⁻** → PO₄³⁻. Le queda un H, así que puede darlo (y hacerse PO₄³⁻: el **3.er** H, pKa3) o coger uno (y volver a ser H₂PO₄⁻: el **2.º** H, pKa2).

**¿Qué pKa promedio?** Los dos que lo **rodean**: el pKa2 y el pKa3. **Ojo:** no es la media de pKa1 y pKa2; esa es la del H₂PO₄⁻ (P10-19 y P10-23).

$$\text{pH} = \dfrac{\text{p}K_{a2} + \text{p}K_{a3}}{2} = \dfrac{7{,}20 + 12{,}38}{2} = \dfrac{19{,}58}{2} = 9{,}79$$

**¿Tiene sentido?** El HPO₄²⁻ está más a la derecha de la fila (le quedan pocos H), así que es más básico que el H₂PO₄⁻ (que daba 4,68) ✔.

#### 🧪 Momento 2 · Echo el HCl

[[IMG img/t10_P10-25_L2.svg 100%]]

**③ Cuánto HCl echo y qué hace.** 20,0 mL · 0,90 M = **18 mmol de HCl**.
1. El HCl es un ácido fuerte: se rompe **entero**: HCl + H₂O → H₃O⁺ + Cl⁻. Son 18 mmol de H₃O⁺ y 18 de Cl⁻.
2. Cada H₃O⁺ le **da su H** a un HPO₄²⁻, que se convierte en H₂PO₄⁻. Va **del todo** (→):

**Reacción** HPO₄²⁻ + H₃O⁺ → H₂PO₄⁻ + H₂O

3. El Cl⁻ y el K⁺ no hacen nada (pero cuentan para la Π).

**④ La tabla en mmol.** Hay menos H₃O⁺ (18) que HPO₄²⁻ (50), así que **el H₃O⁺ se acaba entero** y sobra HPO₄²⁻:

| | HPO₄²⁻ | H₃O⁺ (del HCl) | H₂PO₄⁻ |
|---|---|---|---|
| Antes (mmol) | 50 | 18 | 0 |
| Reacciona | −18 | −18 | +18 |
| **Después** | **32** | **0** | **18** |

Quedan HPO₄²⁻ y H₂PO₄⁻ a la vez: un **tampón**. Se diferencian en el **2.º H** → va el **pKa2 = 7,20**.

**⑤ El pH, con Henderson-Hasselbalch directo** (los dos están en los mismos 120 mL, así que pongo mmol). Arriba la base (HPO₄²⁻), abajo el ácido (H₂PO₄⁻):

$$\text{pH} = 7{,}20 + \log\dfrac{32}{18} = 7{,}20 + 0{,}25 = 7{,}45$$

1. Divido: 32 / 18 = 1,78.
2. log 1,78 = 0,25.
3. pH = 7,20 + 0,25 = **7,45**.

**¿Tiene sentido?** El HCl ha bajado el pH de 9,79 a 7,45 ✔. Queda más base que ácido, así que el pH está un poco por encima del pKa2 ✔.

#### ⑥ La presión osmótica del vaso final

Cuenta **todo lo disuelto** en los 120 mL (sin «i»: escribo qué hay y lo sumo):
- **K⁺: 100 mmol** (del K₂HPO₄, dos por cada uno).
- **Cl⁻: 18 mmol** (del HCl).
- **HPO₄²⁻: 32 mmol** (lo que sobra).
- **H₂PO₄⁻: 18 mmol** (lo que se fabrica).
- El H₃O⁺ ya no está: se ha convertido en agua.

1. Sumo: 100 + 18 + 32 + 18 = **168 mmol**.
2. En 120 mL: 168 / 120 = **1,40 M**.
3. Π = c · R · T, con R = 0,08206 atm·L/(mol·K) y T = 25 + 273,15 = 298,15 K.

$$\Pi = c\cdot R\cdot T = 1{,}40\cdot 0{,}08206\cdot 298{,}15 = 34\ \text{atm}$$

1. 1,40 · 0,08206 = 0,1149.
2. 0,1149 · 298,15 = 34,3 → **34 atm** (como el profesor).

RESULTADO: **pH inicial 9,79 · pH final 7,45 · Π = 34 atm**

**Lo que tienes que llevarte:**
- **HPO₄²⁻ solo: media de pKa2 y pKa3** (no de pKa1 y pKa2).
- En la Π: **K⁺, Cl⁻ y las dos formas del fosfato**.
- **Me dan cuánto fuerte echo → tabla hacia delante** (quien hay menos se acaba) y H-H con lo que queda.

##### P10-26 · 2ª convocatoria, 4 de julio de 2025 (ej. 3) · Trietilamina + HCl: pH 11,0 con 0,050 M de tampón, y su Π

[[SOL 181:393-522]]

[[IMG img/t10_P10-26.svg 100%]]

### Los detalles del enunciado

- **«500 mL de una disolución reguladora de pH 11,0»**: el tampón final: 500 mL y pH 11,0.
- **«en la que la concentración total de buffer (base y ácido conjugado) sea 0,050 M»**: si sumo la base y su ácido conjugado, tiene que dar 0,050 M. En 500 mL eso son 0,050 · 500 = **25 mmol entre los dos**.
- **«trietilamina (Et₃N) 0,200 M»**: «Et₃N» es como abrevia el profesor la **(CH₃CH₂)₃N**. Es una amina: **base débil**, que puede coger un H y hacerse (CH₃CH₂)₃NH⁺ (su ácido conjugado).
- **«y otra de HCl 2,0 M»**: el ácido fuerte que fabrica el ácido conjugado.
- **«qué volumen de cada disolución habría que tomar… (además de añadir agua hasta completar los 500 mL)»**: los mL de (CH₃CH₂)₃N, los mL de HCl, y el resto agua.
- **«la presión osmótica a 25 °C de la disolución reguladora formada»**: la Π del tampón final.
- **«pKb(Et₃N) = 3,25»**: el pKb de la (CH₃CH₂)₃N.

**Datos:** 500 mL · pH 11,0 · tampón total 0,050 M · (CH₃CH₂)₃N 0,200 M · HCl 2,0 M · pKb = 3,25 · 25 °C. **Me piden:** los mL de (CH₃CH₂)₃N y de HCl, y la Π.

**La clave del problema:** solo tengo **dos** botellas, la base y el HCl. El ácido conjugado, (CH₃CH₂)₃NH⁺, **no lo tengo en ninguna botella**: lo fabrica el HCl a partir de la base. Así que **todo** el tampón (los 25 mmol) sale de la botella de (CH₃CH₂)₃N. El HCl solo convierte una parte.

**Antes de nada: son DOS momentos.**

| Momento | Qué hago | Cómo |
|---|---|---|
| **1** | mido la (CH₃CH₂)₃N | 25 mmol ÷ 0,200 M |
| **2** | echo HCl y agua hasta 500 mL | tabla en mmol + H-H al revés |

**Lo que vamos a hacer:**
- Momento 1: los mmol y los mL de (CH₃CH₂)₃N (①).
- Momento 2: qué hace el HCl (②), el pKa de la pareja (③), la tabla y la y (④), los mL de HCl (⑤) y la Π (⑥).

[[PLAN
0,050 M · 500 mL = 25 mmol --[① ÷ 0,200 M]--> !125 mL de (CH₃CH₂)₃N
25 mmol base + y mmol H₃O⁺ --[③ pKa = 14 − 3,25 = 10,75 · ④ (25 − y)/y = 10^0,25]--> y = 9,0 mmol --[⑤ ÷ 2,0 M]--> !4,5 mL de HCl
16,0 + 9,0 + 9,0 = 34 mmol en 500 mL --[⑥ Π = c·R·T]--> !Π = 1,7 atm
]]

#### 🧪 Momento 1 · Mido la (CH₃CH₂)₃N

[[IMG img/t10_P10-26_L1.svg 100%]]

**① Cuánta base necesito.** Todo el tampón sale de ella:
1. mmol de tampón: 0,050 M · 500 mL = **25 mmol**.
2. mL de botella: 25 mmol / 0,200 M = **125 mL de (CH₃CH₂)₃N**. (mmol ÷ M = mL.)

#### 🧪 Momento 2 · Echo el HCl y completo con agua

[[IMG img/t10_P10-26_L2.svg 100%]]

**② Qué hace el HCl** (Paso 1 de este tipo):
1. Es un ácido fuerte: se rompe **entero**: HCl + H₂O → H₃O⁺ + Cl⁻.
2. Cada H₃O⁺ le **da su H** a una (CH₃CH₂)₃N, que se convierte en (CH₃CH₂)₃NH⁺. Va **del todo** (→):

**Reacción** (CH₃CH₂)₃N + H₃O⁺ → (CH₃CH₂)₃NH⁺ + H₂O

3. El Cl⁻ no hace nada (pero cuenta para la Π).

Fíjate en que el total no cambia: cada (CH₃CH₂)₃N que desaparece se convierte en una (CH₃CH₂)₃NH⁺. Base + ácido siguen sumando **25 mmol** ✔.

**③ El pKa de la pareja:** pKa = 14 − pKb = 14 − 3,25 = **10,75**. El pH que quiero (11,0) está por encima: tiene que quedar **más base que ácido**.

**④ La tabla en mmol.** El HCl que echo lo llamo **y mmol**:

| | (CH₃CH₂)₃N | H₃O⁺ (del HCl) | (CH₃CH₂)₃NH⁺ |
|---|---|---|---|
| Antes (mmol) | 25 | y | 0 |
| Reacciona | −y | −y | +y |
| **Después** | **25 − y** | **0** | **y** |

**Henderson-Hasselbalch con pH 11,0.** Arriba la base, (CH₃CH₂)₃N (25 − y). Abajo el ácido, (CH₃CH₂)₃NH⁺ (y):

$$11{,}0 = 10{,}75 + \log\dfrac{25 - y}{y}$$

Despejo la y paso a paso (molde 2 del Paso 3, como en el P10-24):
1. Paso el 10,75 restando: log[(25 − y)/y] = 11,0 − 10,75 = **0,25**.
2. Quito el log: (25 − y)/y = 10⁰·²⁵ = **1,778**.
3. La y de abajo la paso multiplicando: 25 − y = 1,778·y.
4. Junto las y a la derecha: sumo y → 25 = 1,778·y + y = **2,778·y**.
5. Paso el 2,778 dividiendo: y = 25 / 2,778 = **9,0 mmol de HCl**.

**Compruebo:** quedan 25 − 9,0 = **16,0 mmol de (CH₃CH₂)₃N** y se forman **9,0 mmol de (CH₃CH₂)₃NH⁺**. 16,0 / 9,0 = 1,78 → log 1,78 = 0,25 → pH = 10,75 + 0,25 = **11,0** ✔. Y 16,0 + 9,0 = 25 mmol de tampón ✔.

**⑤ Los mL de HCl:** 9,0 mmol / 2,0 M = **4,5 mL**.

**El agua:** 500 − 125 − 4,5 = 370,5 mL. En la práctica: echo la base y el HCl en un matraz de 500 mL y lo enraso con agua.

#### ⑥ La presión osmótica

Cuenta **todo lo disuelto** en los 500 mL:
- **(CH₃CH₂)₃N: 16,0 mmol** (la base que sobra).
- **(CH₃CH₂)₃NH⁺: 9,0 mmol** (el ácido fabricado).
- **Cl⁻: 9,0 mmol** (del HCl).

1. Sumo: 16,0 + 9,0 + 9,0 = **34 mmol**.
2. En 500 mL: 34 / 500 = **0,068 M**.
3. Π = c · R · T, con R = 0,08206 atm·L/(mol·K) y T = 298,15 K.

$$\Pi = c\cdot R\cdot T = 0{,}068\cdot 0{,}08206\cdot 298{,}15 = 1{,}7\ \text{atm}$$

1. 0,068 · 0,08206 = 0,00558.
2. 0,00558 · 298,15 = **1,7 atm**.

**¿Tiene sentido?** Es poca presión porque el tampón está muy diluido (0,050 M) ✔.

RESULTADO: **125 mL de (CH₃CH₂)₃N 0,200 M + 4,5 mL de HCl 2,0 M (y agua hasta 500 mL) · Π = 1,7 atm**

**Lo que tienes que llevarte:**
- **«Concentración total de tampón»** = base + ácido conjugado. Si solo tienes una de las dos sustancias, **toda** sale de ella.

##### P10-27 · Segundo parcial, 19 de diciembre de 2024 (ej. 4) · NaHCO₃ a pH 6,70 y agua hasta la Π del NaCl 1 %

[[SOL 177:513-619]]

[[IMG img/t10_P10-27.svg 100%]]

### Los detalles del enunciado

- **«una disolución reguladora de pH 6,70»**: el tampón final, de pH 6,70.
- **«partiendo de 100 mL de una disolución de NaHCO₃ 0,450 M»**: el vaso de partida. El NaHCO₃ (bicarbonato de sodio) da Na⁺ y **HCO₃⁻**.
- **«añadiendo HCl 0,500 M o NaOH 0,500 M»**: no dicen cuál. **Primero hay que decidir** si subir o bajar el pH.
- **«y luego agua hasta que tenga la misma presión osmótica que una disolución de NaCl al 1,0 % (p/v)»**: después, diluyo con agua. ¿Hasta cuándo? Hasta que su Π sea igual a la de un NaCl al 1 %. Misma Π a la misma temperatura quiere decir **misma concentración total de cosas disueltas** (Π = c·R·T).
- **«¿Qué volúmenes se necesitan, suponiendo que sean aditivos?»**: los mL de HCl (o NaOH) y los mL de agua. Los volúmenes se suman.
- **«pKa1 = 6,35; pKa2 = 10,32»**: los dos pKa del ácido carbónico (H₂CO₃ → HCO₃⁻ → CO₃²⁻).

**Datos:** NaHCO₃ 0,450 M, 100 mL · HCl o NaOH 0,500 M · pH final 6,70 · NaCl al 1,0 % · pKa1 = 6,35 · pKa2 = 10,32. **Me piden:** los mL de ácido (o base) y de agua.

**Antes de nada: son TRES momentos.**

| Momento | Qué hago | Cómo |
|---|---|---|
| **1** | miro el pH del NaHCO₃ solo | anfótero: media de pKa1 y pKa2 → decido HCl o NaOH |
| **2** | echo HCl hasta pH 6,70 | tabla en mmol + H-H al revés |
| **3** | echo agua hasta la Π del NaCl 1 % | sumo todo lo disuelto y divido entre 0,342 M |

**Lo que vamos a hacer:**
- Momento 1: el pH de partida y la decisión (①).
- Momento 2: qué hace el HCl (②), la tabla y la y (③), y los mL de HCl (④).
- Momento 3: la concentración que tiene el NaCl 1 % (⑤), lo que hay disuelto en mi vaso (⑥), y el volumen final y el agua (⑦).

[[PLAN
Momento 1: HCO₃⁻ solo --[① (6,35 + 10,32)/2]--> pH 8,34 > 6,70 --[hay que bajar]--> HCl
Momento 2: 45 mmol HCO₃⁻ + y mmol H₃O⁺ --[③ (45 − y)/y = 10^0,35]--> y = 13,9 mmol --[④ ÷ 0,500 M]--> !27,8 mL de HCl
Momento 3: Na⁺ 45 + Cl⁻ 13,9 + HCO₃⁻ 31,1 + H₂CO₃ 13,9 = 103,9 mmol --[⑦ ÷ 0,342 M]--> 304 mL --[− 100 − 27,8]--> !176 mL de agua
]]

#### 🧪 Momento 1 · El NaHCO₃ solo: ¿HCl o NaOH?

[[IMG img/t10_P10-27_L1.svg 100%]]

**① Qué hay y qué pH tiene.** La sal se rompe entera: NaHCO₃ → Na⁺ + HCO₃⁻. Los mmol: 100 mL · 0,450 M = **45 mmol de HCO₃⁻** (y 45 de Na⁺).

El HCO₃⁻ está **en medio** de la fila H₂CO₃ → HCO₃⁻ → CO₃²⁻: es un **anfótero** (como el vaso 1 del P10-10). Su pH es la media de los dos pKa que lo rodean:

$$\text{pH} = \dfrac{\text{p}K_{a1} + \text{p}K_{a2}}{2} = \dfrac{6{,}35 + 10{,}32}{2} = 8{,}34$$

**¿Subir o bajar?** Estoy en 8,34 y quiero 6,70: hay que **bajar** → echo **HCl** (la NaOH lo subiría todavía más).

**¿Qué pareja va a quedar?** 6,70 está cerca del **pKa1 = 6,35**, la pareja del 1.er H: **H₂CO₃ / HCO₃⁻**. El HCl le pone un H al HCO₃⁻ y lo convierte en H₂CO₃.

#### 🧪 Momento 2 · Echo el HCl

[[IMG img/t10_P10-27_L2.svg 100%]]

**② Qué hace el HCl:**
1. Se rompe **entero**: HCl + H₂O → H₃O⁺ + Cl⁻.
2. Cada H₃O⁺ le **da su H** a un HCO₃⁻, del todo (→):

**Reacción** HCO₃⁻ + H₃O⁺ → H₂CO₃ + H₂O

3. El Cl⁻ no hace nada (pero cuenta para la Π).

**③ La tabla en mmol.** El HCl que echo lo llamo **y mmol**:

| | HCO₃⁻ | H₃O⁺ (del HCl) | H₂CO₃ |
|---|---|---|---|
| Antes (mmol) | 45 | y | 0 |
| Reacciona | −y | −y | +y |
| **Después** | **45 − y** | **0** | **y** |

**Henderson-Hasselbalch con pH 6,70 y el pKa1.** Arriba la base (HCO₃⁻, 45 − y), abajo el ácido (H₂CO₃, y):

$$6{,}70 = 6{,}35 + \log\dfrac{45 - y}{y}$$

Despejo la y paso a paso (molde 2 del Paso 3):
1. Paso el 6,35 restando: log[(45 − y)/y] = 6,70 − 6,35 = **0,35**.
2. Quito el log: (45 − y)/y = 10⁰·³⁵ = **2,239**.
3. La y de abajo la paso multiplicando: 45 − y = 2,239·y.
4. Junto las y a la derecha: sumo y → 45 = 2,239·y + y = **3,239·y**.
5. Paso el 3,239 dividiendo: y = 45 / 3,239 = **13,9 mmol de HCl**.

**Compruebo:** quedan 45 − 13,9 = **31,1 mmol de HCO₃⁻** y se forman **13,9 mmol de H₂CO₃**. 31,1 / 13,9 = 2,24 → log 2,24 = 0,35 → pH = 6,35 + 0,35 = **6,70** ✔.

**④ Los mL de HCl:** 13,9 mmol / 0,500 M = **27,8 mL ≈ 28 mL**.

#### 🧪 Momento 3 · Echo agua hasta la Π del NaCl al 1 %

[[IMG img/t10_P10-27_L3.svg 100%]]

**Primero: ¿el agua cambia el pH?** No. Al diluir, la base y el ácido se diluyen **igual**, y su cociente (31,1/13,9) no cambia. El pH sigue en 6,70. Lo que sí cambia es la Π, porque baja la concentración.

**⑤ La concentración del NaCl al 1 %** (lo que tengo que igualar):
1. 1,0 % (p/v) = 1,0 g en 100 mL = **10 g en 1 L**.
2. Lo que pesa un mol de NaCl: 22,99 + 35,45 = **58,44 g/mol**.
3. Mol en 1 L: 10 / 58,44 = **0,171 M de NaCl**.
4. Se rompe entero: NaCl → Na⁺ + Cl⁻. Hay 0,171 M de Na⁺ y 0,171 M de Cl⁻ → en total, 0,171 + 0,171 = **0,342 M** de cosas disueltas.

**⑥ Lo que hay disuelto en mi vaso** (tras el HCl), en mmol:
- **Na⁺: 45** (del NaHCO₃).
- **Cl⁻: 13,9** (del HCl).
- **HCO₃⁻: 31,1** (lo que sobra).
- **H₂CO₃: 13,9** (lo fabricado).

Sumo: 45 + 13,9 + 31,1 + 13,9 = **103,9 mmol**.

**⑦ El volumen final.** Quiero que esos 103,9 mmol estén a **0,342 M**, igual que el NaCl. Despejo el volumen de c = n / V → V = n / c:

$$V = \dfrac{103{,}9\ \text{mmol}}{0{,}342\ \text{M}} = 304\ \text{mL}$$

**El agua que echo:** el vaso ya tenía 100 mL (NaHCO₃) + 27,8 mL (HCl) = 127,8 mL. Para llegar a 304 mL:

$$\text{agua} = 304 - 100 - 27{,}8 = 176\ \text{mL} \approx 180\ \text{mL}$$

RESULTADO: **HCl (no NaOH): 28 mL de HCl 0,500 M · y ≈ 180 mL de agua (176 mL)**

**Lo que tienes que llevarte:**
- **Isoosmótico = misma concentración total de especies disueltas.** Suma los mmol de todas las especies, divide entre esa concentración y tienes el volumen.
- **Diluir no cambia el pH de un tampón.**

##### P10-28 · Segundo parcial, 21 de diciembre de 2023 (ej. 4) · Ácido cítrico + NaOH hasta pH 5,00, y su Π

[[SOL 168:490-610]]

[[IMG img/t10_P10-28.svg 100%]]

### Los detalles del enunciado

- **«Partiendo de 500,0 mL de una disolución de ácido cítrico (CitH₃) 0,100 M»**: el vaso de partida. El ácido cítrico (el del limón) es H₃C₆H₅O₇. El profesor lo abrevia **CitH₃**: «Cit» es todo el trozo C₆H₅O₇ y los **3 H** son los que puede soltar. Aquí lo escribo **H₃Cit** (los H delante, como en H₃PO₄). Tiene **TRES H**: es **triprótico**, como el fosfórico del P10-17.
- **Sus cuatro formas**, quitando un H cada vez: **H₃Cit → H₂Cit⁻ → HCit²⁻ → Cit³⁻**. Cada paso tiene su pKa.
- **«¿qué volumen de NaOH 2,0 M se debe añadir para obtener un pH de 5,00?»**: echo NaOH (base fuerte) hasta que el pH-metro marque 5,00. Me piden los mL.
- **«¿Cuál es la presión osmótica de la disolución resultante a 25 °C?»**: la Π del vaso final, con T = 298,15 K.
- **«Supón volúmenes aditivos»**: los volúmenes se suman (500,0 + lo que eche de NaOH).
- **«calcula solo las concentraciones de las especies químicas más significativas»**: para la Π solo cuento lo que hay en cantidad grande; lo que es muy poquito lo desprecio.
- **«pKa1 = 3,15; pKa2 = 4,77; pKa3 = 6,39»**: uno por cada H.

**Datos:** 500,0 mL de H₃Cit 0,100 M · NaOH 2,0 M · pH final 5,00 · pKa1 = 3,15 · pKa2 = 4,77 · pKa3 = 6,39 · 25 °C. **Me piden:** los mL de NaOH y la Π.

**Antes de nada: ¿qué pareja va a quedar?** Miro dónde cae el 5,00 entre los pKa:

[[IMG img/t10_P10-28_L1.svg 100%]]

- 3,15 (pKa1) … **4,77 (pKa2)** … **5,00** … 6,39 (pKa3).
- El 5,00 está **pegado al pKa2**. El pKa2 es el del **2.º H**: la pareja **H₂Cit⁻ (ácido) / HCit²⁻ (base)**.
- Para tener esa pareja, la NaOH tiene que quitar **el 1.er H a todos** (H₃Cit → H₂Cit⁻) y luego **el 2.º H a una parte** (H₂Cit⁻ → HCit²⁻).

**Y son CUATRO momentos:**

| Momento | Qué hago | Cómo |
|---|---|---|
| **1** | miro el vaso de partida | 50 mmol de H₃Cit |
| **2** | echo los primeros 50 mmol de NaOH | quitan el 1.er H a todos → 50 mmol de H₂Cit⁻ |
| **3** | echo y mmol más de NaOH | quitan el 2.º H a unos pocos → tampón; la y con H-H |
| **4** | calculo la Π | sumo lo disuelto y divido entre el volumen |

**Lo que vamos a hacer:**
- Momento 1: los mmol de partida (①).
- Momento 2: qué hace la NaOH con el 1.er H (②).
- Momento 3: la tabla del 2.º H y la y con H-H (③), y los mL de NaOH (④).
- Momento 4: las concentraciones (⑤) y la Π (⑥).

[[PLAN
Momento 1: 500,0 mL · 0,100 M --[①]--> 50 mmol H₃Cit
Momento 2: 50 mmol H₃Cit + 50 mmol OH⁻ --[② 1.er H fuera]--> 50 mmol H₂Cit⁻
Momento 3: 50 H₂Cit⁻ + y OH⁻ --[③ y/(50 − y) = 10^0,23]--> y = 31,5 mmol --[④ (50 + 31,5) ÷ 2,0 M]--> !40,7 mL de NaOH
Momento 4: Na⁺ 81,5 + H₂Cit⁻ 18,5 + HCit²⁻ 31,5 --[⑤ ÷ 540,7 mL]--> 0,243 M --[⑥ × R·T]--> !Π = 5,9 atm
]]

#### 🧪 Momento 1 · El ácido cítrico solo

[[IMG img/t10_P10-28_L2.svg 100%]]

**① Los mmol de partida:** 500,0 mL · 0,100 M = **50 mmol de H₃Cit**.

Así, con todos sus H puestos, el vaso es muy ácido (pH ≈ 2,08: no lo piden, sale con la tabla del ácido débil del P10-1, porque 0,100 > 100·Ka1). Quiero 5,00: hay que **SUBIR** el pH → por eso echo **NaOH**.

#### 🧪 Momento 2 · Los primeros 50 mmol de NaOH: fuera el 1.er H

[[IMG img/t10_P10-28_L3.svg 100%]]

**② Qué hace la NaOH:**
1. Se rompe **entera**: NaOH → Na⁺ + OH⁻.
2. El OH⁻ es una base fuerte: le **arranca un H** a quien se lo dé más fácil. ¿Quién lo da más fácil? El que tiene el pKa **más pequeño** (el ácido más fuerte): el **H₃Cit** (pKa1 = 3,15). Por eso los OH⁻ van primero a por el **1.er H de todos los H₃Cit**:

**Reacción** H₃Cit + OH⁻ → H₂Cit⁻ + H₂O

3. El Na⁺ no hace nada (pero cuenta para la Π).

| | H₃Cit | OH⁻ (de la NaOH) | H₂Cit⁻ |
|---|---|---|---|
| Antes (mmol) | 50 | 50 | 0 |
| Reacciona | −50 | −50 | +50 |
| **Después** | **0** | **0** | **50** |

Para esto hacen falta **50 mmol de OH⁻** = 50 / 2,0 M = **25 mL** de NaOH.

**¿Ya estoy en 5,00?** No. Ahora todo es H₂Cit⁻, que está **en medio** de la fila (puede dar un H y coger un H): es un **anfótero**, como el HCO₃⁻ del P10-27. Su pH es la media de los pKa que lo rodean: (3,15 + 4,77)/2 = **3,96**. Todavía falta subir hasta 5,00 → sigo echando NaOH.

#### 🧪 Momento 3 · y mmol más de NaOH: fuera el 2.º H (a unos pocos)

[[IMG img/t10_P10-28_L4.svg 100%]]

**③ Ahora el OH⁻ va a por el 2.º H.** Ya no queda H₃Cit, así que le quita el H al H₂Cit⁻:

**Reacción** H₂Cit⁻ + OH⁻ → HCit²⁻ + H₂O

Lo que echo de más lo llamo **y mmol**:

| | H₂Cit⁻ | OH⁻ (de la NaOH) | HCit²⁻ |
|---|---|---|---|
| Antes (mmol) | 50 | y | 0 |
| Reacciona | −y | −y | +y |
| **Después** | **50 − y** | **0** | **y** |

Me quedan H₂Cit⁻ (ácido) y HCit²⁻ (base) juntos: **un tampón** de la pareja del 2.º H → **Henderson-Hasselbalch con el pKa2**. Arriba la base (HCit²⁻, y), abajo el ácido (H₂Cit⁻, 50 − y):

$$5{,}00 = 4{,}77 + \log\dfrac{y}{50 - y}$$

Despejo la y paso a paso (molde 1 del Paso 3):
1. Paso el 4,77 restando: log[y/(50 − y)] = 5,00 − 4,77 = **0,23**.
2. Quito el log: y/(50 − y) = 10⁰·²³ = **1,698**.
3. El (50 − y) de abajo lo paso multiplicando: y = 1,698·(50 − y) = 1,698·50 − 1,698·y = **84,9 − 1,698·y**.
4. Junto las y a la izquierda: sumo 1,698·y → y + 1,698·y = 84,9 → **2,698·y = 84,9**.
5. Paso el 2,698 dividiendo: y = 84,9 / 2,698 = **31,5 mmol**.

**Compruebo:** HCit²⁻ = **31,5 mmol**; quedan 50 − 31,5 = **18,5 mmol de H₂Cit⁻**. 31,5 / 18,5 = 1,70 → log 1,70 = 0,23 → pH = 4,77 + 0,23 = **5,00** ✔.

**¿Tiene sentido?** pH 5,00 es un poco **más** que el pKa2 (4,77) → tiene que haber un poco **más de base** (31,5) que de ácido (18,5) ✔.

**④ Los mL de NaOH.** Ojo, la NaOH ha trabajado **dos veces**: 50 mmol para el 1.er H (Momento 2) + 31,5 mmol para el 2.º (Momento 3):

$$n_{\text{NaOH}} = 50 + 31{,}5 = 81{,}5\ \text{mmol} \quad\Rightarrow\quad V = \dfrac{81{,}5\ \text{mmol}}{2{,}0\ \text{M}} = 40{,}7\ \text{mL}$$

(25 mL del Momento 2 + 15,7 mL del Momento 3.)

#### 🧪 Momento 4 · La Π del vaso final

[[IMG img/t10_P10-28_L5.svg 100%]]

**⑤ El volumen final:** 500,0 + 40,7 = **540,7 mL**. Lo que hay disuelto (como pide el profesor, solo lo importante):
- **Na⁺: 81,5 mmol** (uno por cada NaOH) → 81,5 / 540,7 = **0,151 M**.
- **H₂Cit⁻: 18,5 mmol** → 18,5 / 540,7 = **0,034 M**.
- **HCit²⁻: 31,5 mmol** → 31,5 / 540,7 = **0,058 M**.

Sumo: 0,151 + 0,034 + 0,058 = **0,243 M**.

¿Y el H₃Cit y el Cit³⁻? Salen muy poquito (⚠️ cálculo mío, con la Ka1 y la Ka3 como en el P10-17: ≈ 0,26 y ≈ 1,3 mmol; con ellos la Π subiría a ≈ 6,0 atm). El profesor los desprecia («resto despreciable»).

**⑥ La Π** (R = 0,08206 atm·L/(mol·K), T = 25 + 273,15 = 298,15 K):

$$\Pi = c\cdot R\cdot T = 0{,}243\cdot0{,}08206\cdot298{,}15 = 5{,}95 \approx 5{,}9\ \text{atm}$$

RESULTADO: **40,7 mL de NaOH 2,0 M · [Na⁺] = 0,151 M, [H₂Cit⁻] = 0,034 M, [HCit²⁻] = 0,058 M · Π ≈ 5,9 atm**

**Lo que tienes que llevarte:**
- **Poliprótico:** para llegar a un par, **primero se quitan enteros los H anteriores**. NaOH total = n (por cada H completo) + y.
- **El 2.º H no empieza hasta que se acaba el 1.º:** la base fuerte quita primero, entero, el H más fácil (pKa más pequeño); solo después va a por el siguiente. Por eso la NaOH total suma los dos trabajos.

##### P10-29 · 2ª convocatoria, 7 de julio de 2023 (ej. 3) · NaH₂PO₄ + Na₂HPO₄ llevado a pH 7,0, y su Π

[[SOL 162:486-599]]

[[IMG img/t10_P10-29.svg 100%]]

### Los detalles del enunciado

- **«Se prepara una disolución mezclando 250 mL de NaH₂PO₄ 0,120 M con 150 mL de Na₂HPO₄ 0,280 M»**: echo dos botellas en el mismo vaso. Las dos son sales y se rompen enteras:
  - NaH₂PO₄ → Na⁺ + **H₂PO₄⁻**
  - Na₂HPO₄ → **2** Na⁺ + **HPO₄²⁻** (lleva dos Na, suelta dos Na⁺)
- H₂PO₄⁻ y HPO₄²⁻ son **la misma cosa con un H de diferencia** (la pareja del 2.º H del fosfórico, como en el P10-20). Tener las dos juntas = **ya es un tampón** antes de echar nada.
- **«A) Calcula qué volumen de NaOH 6 M o de HCl 6 M hay que añadir para tener una disolución reguladora de pH 7,0»**: no dicen cuál de los dos. **Primero miro el pH que tengo** y decido si subir (NaOH) o bajar (HCl).
- **«B) Calcula la presión osmótica de la disolución resultante a 25 °C»**: la Π del vaso final, T = 298,15 K.
- **«Supón que los volúmenes son aditivos»**: se suman: 250 + 150 + lo que eche.
- **«Valores del pKa del H₃PO₄: 2,12, 7,21, 12,67»**: los tres del fosfórico. Uso el **pKa2 = 7,21**, el de la pareja H₂PO₄⁻/HPO₄²⁻. (⚠️ En otros exámenes el pKa3 viene como 12,38; aquí uso los de este.)

**Datos:** 250 mL NaH₂PO₄ 0,120 M · 150 mL Na₂HPO₄ 0,280 M · NaOH o HCl 6 M · pH final 7,0 · pKa2 = 7,21 · 25 °C. **Me piden:** qué echo y cuántos mL; y la Π.

**Antes de nada: son TRES momentos.**

| Momento | Qué hago | Cómo |
|---|---|---|
| **1** | mezclo las dos botellas y miro el pH | mmol de cada una + H-H → decido HCl o NaOH |
| **2** | echo HCl hasta pH 7,00 | tabla en mmol + H-H al revés |
| **3** | calculo la Π | sumo todo lo disuelto y divido entre el volumen |

**Lo que vamos a hacer:**
- Momento 1: los mmol (①) y el pH de partida (②).
- Momento 2: qué hace el HCl, la tabla y la y (③), y los mL de HCl (④).
- Momento 3: lo disuelto (⑤) y la Π (⑥).

[[PLAN
Momento 1: 30 mmol H₂PO₄⁻ + 42 mmol HPO₄²⁻ --[② 7,21 + log(42/30)]--> pH 7,36 > 7,0 --[hay que bajar]--> HCl
Momento 2: 42 HPO₄²⁻ + y H₃O⁺ --[③ (42 − y)/(30 + y) = 10^−0,21]--> y = 14,5 mmol --[④ ÷ 6 M]--> !2,4 mL de HCl
Momento 3: Na⁺ 114 + Cl⁻ 14,5 + 72 de fosfato = 200,5 mmol --[⑤ ÷ 402,4 mL]--> 0,498 M --[⑥ × R·T]--> !Π = 12,2 atm
]]

#### 🧪 Momento 1 · Mezclo las dos botellas

[[IMG img/t10_P10-29_L1.svg 100%]]

**① Los mmol** (mL · M = mmol):
- NaH₂PO₄: 250 · 0,120 = **30 mmol** → 30 mmol de H₂PO₄⁻ y 30 de Na⁺.
- Na₂HPO₄: 150 · 0,280 = **42 mmol** → 42 mmol de HPO₄²⁻ y 2 · 42 = **84** de Na⁺.
- Na⁺ en total: 30 + 84 = **114 mmol**. Volumen: 250 + 150 = **400 mL**.

**② El pH de partida.** Ya es tampón → **Henderson-Hasselbalch directo** (como en el 10.7 del profesor). Arriba la base (HPO₄²⁻, la que tiene un H menos), abajo el ácido (H₂PO₄⁻):

$$\text{pH} = 7{,}21 + \log\dfrac{42}{30} = 7{,}21 + \log 1{,}4 = 7{,}21 + 0{,}15 = 7{,}36$$

(No hace falta pasar a M: los dos están en el mismo vaso, el volumen se tacha arriba y abajo.)

**¿Subir o bajar?** Estoy en 7,36 y quiero 7,0: hay que **bajar** → echo **HCl**. ¿Tiene sentido? Hay más base (42) que ácido (30) → pH por encima del pKa2; para bajarlo tengo que pasar base a ácido.

#### 🧪 Momento 2 · Echo el HCl

[[IMG img/t10_P10-29_L2.svg 100%]]

**③ Qué hace el HCl:**
1. Se rompe **entero**: HCl + H₂O → H₃O⁺ + Cl⁻.
2. Cada H₃O⁺ le **da su H** a la base del tampón, el HPO₄²⁻, del todo (→):

**Reacción** HPO₄²⁻ + H₃O⁺ → H₂PO₄⁻ + H₂O

3. El Cl⁻ no hace nada (pero cuenta para la Π).

El HCl que echo lo llamo **y mmol**. Ojo: aquí **ya había H₂PO₄⁻ desde el principio** (30), así que al final tengo 30 **más** los y que se fabrican:

| | HPO₄²⁻ | H₃O⁺ (del HCl) | H₂PO₄⁻ |
|---|---|---|---|
| Antes (mmol) | 42 | y | 30 |
| Reacciona | −y | −y | +y |
| **Después** | **42 − y** | **0** | **30 + y** |

**Henderson-Hasselbalch con pH 7,00:**

$$7{,}00 = 7{,}21 + \log\dfrac{42 - y}{30 + y}$$

Despejo la y paso a paso (molde 3 del Paso 3, el de «ya había de las dos»):
1. Paso el 7,21 restando: log[(42 − y)/(30 + y)] = 7,00 − 7,21 = **−0,21** (negativo: hay menos base que ácido, normal porque el pH queda por debajo del pKa).
2. Quito el log: (42 − y)/(30 + y) = 10⁻⁰·²¹ = **0,617**.
3. El (30 + y) de abajo lo paso multiplicando: 42 − y = 0,617·(30 + y) = 0,617·30 + 0,617·y = **18,5 + 0,617·y**.
4. Las y a la derecha y los números a la izquierda: 42 − 18,5 = y + 0,617·y → **23,5 = 1,617·y**.
5. Paso el 1,617 dividiendo: y = 23,5 / 1,617 = **14,5 mmol de HCl**.

**Compruebo:** HPO₄²⁻ = 42 − 14,5 = **27,5 mmol**; H₂PO₄⁻ = 30 + 14,5 = **44,5 mmol**. 27,5 / 44,5 = 0,618 → log 0,618 = −0,21 → pH = 7,21 − 0,21 = **7,00** ✔.

**④ Los mL de HCl:** 14,5 mmol / 6 M = **2,4 mL**. (Muy poquito, porque el HCl está muy concentrado.)

#### 🧪 Momento 3 · La Π del vaso final

[[IMG img/t10_P10-29_L3.svg 100%]]

**⑤ Lo que hay disuelto** (en mmol):
- **Na⁺: 114** (no cambia: viene de las dos sales).
- **Cl⁻: 14,5** (entra con el HCl).
- **H₂PO₄⁻: 44,5** y **HPO₄²⁻: 27,5**. Fíjate: 44,5 + 27,5 = **72** = 30 + 42. El HCl **no crea ni destruye fosfato**, solo lo cambia de forma.

Sumo: 114 + 14,5 + 44,5 + 27,5 = **200,5 mmol**. Volumen final: 400 + 2,4 = **402,4 mL**.

$$c = \dfrac{200{,}5\ \text{mmol}}{402{,}4\ \text{mL}} = 0{,}498\ \text{M}$$

(El H₃PO₄ y el PO₄³⁻ salen muchísimo más pequeños, ≈ 0,0006 y 0,00006 mmol: no cuentan.)

**⑥ La Π** (R = 0,08206 atm·L/(mol·K), T = 298,15 K):

$$\Pi = c\cdot R\cdot T = 0{,}498\cdot0{,}08206\cdot298{,}15 = 12{,}2\ \text{atm}$$

**¿Por qué el profesor pone 12,3?** Si te olvidas de los 2,4 mL de HCl y divides entre 400 mL: 200,5/400 = 0,501 M → Π = 12,3 atm. ⚠️ Parece que él no sumó esos 2,4 mL (el enunciado dice volúmenes aditivos, así que lo correcto es 402,4 mL). La diferencia es mínima: las dos valen.

RESULTADO: **pH inicial 7,36 → hay que echar HCl: 2,4 mL de HCl 6 M · Π = 12,2 atm** (el profesor: 12,3)

**Lo que tienes que llevarte:**
- **Antes de decidir HCl o NaOH, calcula el pH que tienes.**
- Los fosfatos totales no cambian con el HCl (solo cambia la forma); se suman el Cl⁻ que entra.
- **Si el vaso ya era tampón**, en la tabla lo fabricado se **suma** a lo que ya había (30 + y), y lo gastado se resta (42 − y).

##### P10-30 · Segundo parcial, 22 de diciembre de 2022 (ej. 2) · Na₂HPO₄ + HCl hasta pH 3,00

[[SOL 158:290-365]]

[[IMG img/t10_P10-30.svg 100%]]

### Los detalles del enunciado

- **«Se tienen 250 mL de una disolución de Na₂HPO₄ 0,300 M»**: el vaso de partida. La sal se rompe entera: Na₂HPO₄ → 2 Na⁺ + **HPO₄²⁻**.
- **El HPO₄²⁻ en la fila del fosfórico**: H₃PO₄ → H₂PO₄⁻ → **HPO₄²⁻** → PO₄³⁻. Está **en medio** (puede dar un H y puede coger un H): es un **anfótero**, como el HCO₃⁻ del P10-27.
- **«Calcula el pH inicial»**: el pH del Na₂HPO₄ solo, antes de echar nada.
- **«y qué volumen de HCl 2,0 M hay que añadir para obtener una disolución reguladora de pH 3,00»**: echo HCl (ácido fuerte) hasta que el pH-metro marque 3,00. Me piden los mL.
- **«pKa1 = 2,15; pKa2 = 7,20; pKa3 = 12,38»**: uno por cada H del fosfórico.

**Datos:** 250 mL de Na₂HPO₄ 0,300 M · HCl 2,0 M · pH final 3,00 · pKa1 = 2,15 · pKa2 = 7,20 · pKa3 = 12,38. **Me piden:** el pH inicial y los mL de HCl.

**Antes de nada: ¿qué pareja va a quedar?** Es lo mismo que en el P10-28, pero **al revés** (echo ácido, voy hacia la izquierda de la fila):

[[IMG img/t10_P10-30_L1.svg 100%]]

- 2,15 (pKa1) … **3,00** … 7,20 (pKa2) … 12,38 (pKa3).
- El 3,00 está **pegado al pKa1**: la pareja del **1.er H**, **H₃PO₄ (ácido) / H₂PO₄⁻ (base)**.
- **La trampa:** yo empiezo en HPO₄²⁻, que está **dos casillas** a la derecha del H₃PO₄. Si usas el pKa2 (el de la pareja de al lado) te sale un disparate. El HCl tiene que poner **un H a todos** (HPO₄²⁻ → H₂PO₄⁻) y luego **otro H a unos pocos** (H₂PO₄⁻ → H₃PO₄).

**Y son TRES momentos:**

| Momento | Qué hago | Cómo |
|---|---|---|
| **1** | miro el Na₂HPO₄ solo | anfótero: media de pKa2 y pKa3 |
| **2** | echo los primeros 75 mmol de HCl | ponen un H a todos → 75 mmol de H₂PO₄⁻ |
| **3** | echo z mmol más de HCl | ponen el 2.º H a unos pocos → tampón; la z con H-H |

**Lo que vamos a hacer:**
- Momento 1: los mmol y el pH inicial (①).
- Momento 2: el 1.er H, a todos (②).
- Momento 3: la tabla del 2.º H y la z con H-H (③), y los mL de HCl (④).

[[PLAN
Momento 1: 75 mmol HPO₄²⁻ --[① (7,20 + 12,38)/2]--> !pH inicial 9,79
Momento 2: 75 HPO₄²⁻ + 75 H₃O⁺ --[② todos cogen un H]--> 75 mmol H₂PO₄⁻
Momento 3: 75 H₂PO₄⁻ + z H₃O⁺ --[③ (75 − z)/z = 10^0,85]--> z = 9,3 mmol --[④ (75 + 9,3) ÷ 2,0 M]--> !42,1 mL de HCl
]]

#### 🧪 Momento 1 · El Na₂HPO₄ solo: el pH inicial

[[IMG img/t10_P10-30_L2.svg 100%]]

**① Los mmol:** 250 mL · 0,300 M = **75 mmol de HPO₄²⁻** (y 2 · 75 = 150 de Na⁺, que no hacen nada).

**El pH inicial.** El HPO₄²⁻ es anfótero: su pH es la media de los **dos pKa que lo rodean** en la fila. A su izquierda está el pKa2 (H₂PO₄⁻ ⇌ HPO₄²⁻) y a su derecha el pKa3 (HPO₄²⁻ ⇌ PO₄³⁻):

$$\text{pH} = \dfrac{\text{p}K_{a2} + \text{p}K_{a3}}{2} = \dfrac{7{,}20 + 12{,}38}{2} = \dfrac{19{,}58}{2} = 9{,}79$$

Estoy en 9,79 y quiero 3,00: hay que **bajar muchísimo** → echo **HCl**.

#### 🧪 Momento 2 · Los primeros 75 mmol de HCl: un H a todos

[[IMG img/t10_P10-30_L3.svg 100%]]

**② Qué hace el HCl:**
1. Se rompe **entero**: HCl + H₂O → H₃O⁺ + Cl⁻.
2. El H₃O⁺ le da su H a quien lo coja más fácil: la base más fuerte que hay, el **HPO₄²⁻**. Hasta que no se acaban todos los HPO₄²⁻, no va a por el siguiente:

**Reacción** HPO₄²⁻ + H₃O⁺ → H₂PO₄⁻ + H₂O

3. El Cl⁻ no hace nada.

| | HPO₄²⁻ | H₃O⁺ (del HCl) | H₂PO₄⁻ |
|---|---|---|---|
| Antes (mmol) | 75 | 75 | 0 |
| Reacciona | −75 | −75 | +75 |
| **Después** | **0** | **0** | **75** |

Esto son 75 mmol / 2,0 M = **37,5 mL** de HCl.

**¿Ya estoy en 3,00?** No. Ahora todo es H₂PO₄⁻, que también es anfótero (está entre el pKa1 y el pKa2): pH = (2,15 + 7,20)/2 = **4,68**. Todavía falta bajar → sigo echando HCl.

#### 🧪 Momento 3 · z mmol más de HCl: el 2.º H, a unos pocos

[[IMG img/t10_P10-30_L4.svg 100%]]

**③ Ahora el H₃O⁺ le da el H al H₂PO₄⁻** (ya no queda HPO₄²⁻):

**Reacción** H₂PO₄⁻ + H₃O⁺ → H₃PO₄ + H₂O

Lo que echo de más lo llamo **z mmol** (uso z para no confundirlo con los 75 de antes):

| | H₂PO₄⁻ | H₃O⁺ (del HCl) | H₃PO₄ |
|---|---|---|---|
| Antes (mmol) | 75 | z | 0 |
| Reacciona | −z | −z | +z |
| **Después** | **75 − z** | **0** | **z** |

Quedan H₂PO₄⁻ (base) y H₃PO₄ (ácido) juntos: **tampón** del 1.er H → **Henderson-Hasselbalch con el pKa1**. Arriba la base (75 − z), abajo el ácido (z):

$$3{,}00 = 2{,}15 + \log\dfrac{75 - z}{z}$$

Despejo la z paso a paso (molde 2 del Paso 3):
1. Paso el 2,15 restando: log[(75 − z)/z] = 3,00 − 2,15 = **0,85**.
2. Quito el log: (75 − z)/z = 10⁰·⁸⁵ = **7,08**.
3. La z de abajo la paso multiplicando: 75 − z = 7,08·z.
4. Junto las z a la derecha: sumo z → 75 = 7,08·z + z = **8,08·z**.
5. Paso el 8,08 dividiendo: z = 75 / 8,08 = **9,3 mmol**.

**Compruebo:** H₃PO₄ = **9,3 mmol**; quedan 75 − 9,3 = **65,7 mmol de H₂PO₄⁻**. 65,7 / 9,3 = 7,06 → log 7,06 = 0,85 → pH = 2,15 + 0,85 = **3,00** ✔.

**¿Tiene sentido?** pH 3,00 está **por encima** del pKa1 (2,15) → tiene que haber **más base** (65,7) que ácido (9,3) ✔. Por eso z es pequeñito.

**④ Los mL de HCl.** El HCl ha trabajado **dos veces**: 75 mmol (Momento 2) + 9,3 mmol (Momento 3):

$$n_{\text{HCl}} = 75 + 9{,}3 = 84{,}3\ \text{mmol} \quad\Rightarrow\quad V = \dfrac{84{,}3\ \text{mmol}}{2{,}0\ \text{M}} = 42{,}1\ \text{mL}$$

(37,5 mL del Momento 2 + 4,6 mL del Momento 3.)

**¿Y si hubiera usado el pKa2 (la trampa)?** 3,00 = 7,20 + log[(75 − y)/y] → log = −4,20 → el cociente sería 0,00006 → y ≈ 75 mmol → 37,5 mL. ¡Pero eso es justo el Momento 2, donde el pH es 4,68, no 3,00! Esa pareja no puede dar pH 3,00: está a más de 4 unidades de su pKa. Te faltarían los 4,6 mL del 2.º H.

RESULTADO: **pH inicial 9,79 · 42,1 mL de HCl 2,0 M**

**Lo que tienes que llevarte:**
- **Mira dónde cae el pH pedido entre los pKa**: ese es el par final. Los H anteriores se pasan **enteros**.
- **Echando ácido, se va hacia la izquierda de la fila:** primero se pone un H a todos los de la casilla de partida y solo después el siguiente H. El ácido fuerte total suma los dos trabajos (75 + 9,3).

##### P10-31 · Segunda convocatoria, 13 de septiembre de 2022 (ej. 5) · Ácido cítrico: pH y NaOH para pH 5,0

[[SOL 152:68-168]]

[[IMG img/t10_P10-31.svg 100%]]

### Los detalles del enunciado

- **«Se dispone de 250,0 mL de una disolución 0,1250 M de ácido cítrico»**: el mismo ácido de **tres H** del P10-28 (H₃C₆H₅O₇, que abrevio **H₃Cit**). Fila: **H₃Cit → H₂Cit⁻ → HCit²⁻ → Cit³⁻**.
- **«Ka1 = 7,4·10⁻⁴, Ka2 = 1,7·10⁻⁵, Ka3 = 4,0·10⁻⁷»**: esta vez me dan las **Ka**, no los pKa. Para usar H-H y ver dónde cae el pH, las paso a pKa con **pKa = −log Ka** (en la calculadora: log, el número, y le cambias el signo):
  - pKa1 = −log(7,4·10⁻⁴) = **3,13**
  - pKa2 = −log(1,7·10⁻⁵) = **4,77**
  - pKa3 = −log(4,0·10⁻⁷) = **6,40**
- **«a) Calcula el pH de la disolución inicial»**: el pH del ácido cítrico solo (antes de echar NaOH).
- **«b) ¿Qué volumen de NaOH 1,50 M hay que añadir para tener una disolución reguladora de pH 5,0?»**: los mL de NaOH para llegar a pH 5,0. Igual que el P10-28.

**Datos:** 250,0 mL de H₃Cit 0,1250 M · Ka1, Ka2, Ka3 (pKa 3,13 · 4,77 · 6,40) · NaOH 1,50 M · pH final 5,0. **Me piden:** a) el pH inicial; b) los mL de NaOH.

**Antes de nada: ¿qué pareja va a quedar?**

[[IMG img/t10_P10-31_L1.svg 100%]]

- 3,13 (pKa1) … **4,77 (pKa2)** … **5,0** … 6,40 (pKa3).
- El 5,0 está **pegado al pKa2**: pareja **H₂Cit⁻ (ácido) / HCit²⁻ (base)**.
- La NaOH quita **el 1.er H a todos** y **el 2.º H a una parte** (como en el P10-28).

**Y son TRES momentos:**

| Momento | Qué hago | Cómo |
|---|---|---|
| **1** | el ácido cítrico solo → apartado a) | ácido débil: tabla con x y la Ka1 (como el 10.1 del profesor) |
| **2** | echo los primeros 31,25 mmol de NaOH | quitan el 1.er H a todos → 31,25 mmol de H₂Cit⁻ |
| **3** | echo y mmol más de NaOH | quitan el 2.º H a unos pocos → tampón; la y con H-H |

**Lo que vamos a hacer:**
- Momento 1: la reacción con el agua y la tabla (①), quito la x (②), el pH (③).
- Momento 2: los mmol y el 1.er H (④).
- Momento 3: la tabla del 2.º H y la y con H-H (⑤), y los mL de NaOH (⑥).

[[PLAN
Momento 1: H₃Cit 0,1250 M --[① tabla con x y Ka1]--> x²/0,1250 = 7,4·10⁻⁴ --[③ x = [H₃O⁺]]--> !pH 2,02
Momento 2: 31,25 mmol H₃Cit + 31,25 OH⁻ --[④ 1.er H fuera]--> 31,25 mmol H₂Cit⁻
Momento 3: 31,25 H₂Cit⁻ + y OH⁻ --[⑤ y/(31,25 − y) = 10^0,23]--> y = 19,7 mmol --[⑥ (31,25 + 19,7) ÷ 1,50 M]--> !34,0 mL de NaOH
]]

#### 🧪 Momento 1 · El ácido cítrico solo: el pH inicial (a)

[[IMG img/t10_P10-31_L2.svg 100%]]

**① Qué pasa en el vaso.** El ácido cítrico es **débil**: solo unos pocos le dan su **1.er H** al agua, y se queda en equilibrio (⇌). Los otros dos H casi no se sueltan (sus Ka son mucho más pequeñas), así que **para el pH solo cuenta la Ka1** (como el fosfórico del P10-17).

**Reacción** H₃Cit + H₂O ⇌ H₂Cit⁻ + H₃O⁺

La tabla, como hace el profesor (Ejercicio 10.1), en M:

| | H₃Cit | H₂Cit⁻ | H₃O⁺ |
|---|---|---|---|
| Inicio (M) | 0,1250 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,1250 − x** | **x** | **x** |

$$K_{a1} = \dfrac{[\text{H}_2\text{Cit}^-]\cdot[\text{H}_3\text{O}^+]}{[\text{H}_3\text{Cit}]} = \dfrac{x\cdot x}{0{,}1250 - x} = 7{,}4\cdot10^{-4}$$

**② ¿Quito la x de «0,1250 − x»?** La regla: si c > 100·K, sí. 100 · 7,4·10⁻⁴ = **0,074**, y c = **0,1250**: 0,1250 > 0,074 → **sí, la quito**. Me queda:

$$\dfrac{x^2}{0{,}1250} = 7{,}4\cdot10^{-4}$$

**③ Despejo la x:**
1. Paso el 0,1250 multiplicando: x² = 7,4·10⁻⁴ · 0,1250 = **9,25·10⁻⁵**.
2. Raíz: x = √(9,25·10⁻⁵) = **9,6·10⁻³ M**.
3. La x es el [H₃O⁺]: pH = −log(9,6·10⁻³) = **2,02**.

**Compruebo que quitar la x estaba bien:** x/c = 0,0096/0,1250 = 0,077 → solo se ha roto un **7,7 %**: casi todo sigue entero ✔. (Si la haces sin quitar la x, con la ecuación de 2.º grado, sale x = 9,25·10⁻³ → pH 2,03. La diferencia es de una centésima; el profesor da **2,02**, que es la de quitar la x.)

#### 🧪 Momento 2 · Los primeros 31,25 mmol de NaOH: fuera el 1.er H

[[IMG img/t10_P10-31_L3.svg 100%]]

**④ Los mmol de partida:** 250,0 mL · 0,1250 M = **31,25 mmol de H₃Cit**.

La NaOH se rompe entera (NaOH → Na⁺ + OH⁻) y el OH⁻ quita primero el H **más fácil** de soltar, el del pKa más pequeño: el **1.er H del H₃Cit**.

**Reacción** H₃Cit + OH⁻ → H₂Cit⁻ + H₂O

| | H₃Cit | OH⁻ (de la NaOH) | H₂Cit⁻ |
|---|---|---|---|
| Antes (mmol) | 31,25 | 31,25 | 0 |
| Reacciona | −31,25 | −31,25 | +31,25 |
| **Después** | **0** | **0** | **31,25** |

Son 31,25 / 1,50 = **20,8 mL** de NaOH. Ahora todo es H₂Cit⁻ (anfótero): pH = (3,13 + 4,77)/2 = **3,95**. Aún falta para 5,0 → sigo.

#### 🧪 Momento 3 · y mmol más de NaOH: el 2.º H, a unos pocos

[[IMG img/t10_P10-31_L4.svg 100%]]

**⑤ Ahora el OH⁻ le quita el 2.º H al H₂Cit⁻:**

**Reacción** H₂Cit⁻ + OH⁻ → HCit²⁻ + H₂O

| | H₂Cit⁻ | OH⁻ (de la NaOH) | HCit²⁻ |
|---|---|---|---|
| Antes (mmol) | 31,25 | y | 0 |
| Reacciona | −y | −y | +y |
| **Después** | **31,25 − y** | **0** | **y** |

Tampón del 2.º H → **H-H con el pKa2**. Arriba la base (HCit²⁻, y), abajo el ácido (H₂Cit⁻, 31,25 − y):

$$5{,}0 = 4{,}77 + \log\dfrac{y}{31{,}25 - y}$$

Despejo la y paso a paso (molde 1 del Paso 3):
1. Paso el 4,77 restando: log[y/(31,25 − y)] = 5,0 − 4,77 = **0,23**.
2. Quito el log: y/(31,25 − y) = 10⁰·²³ = **1,70**.
3. Paso el (31,25 − y) multiplicando: y = 1,70·(31,25 − y) = 1,70·31,25 − 1,70·y = **53,1 − 1,70·y**.
4. Junto las y a la izquierda: y + 1,70·y = 53,1 → **2,70·y = 53,1**.
5. Paso el 2,70 dividiendo: y = 53,1 / 2,70 = **19,7 mmol**.

**Compruebo:** HCit²⁻ = **19,7 mmol**; quedan 31,25 − 19,7 = **11,6 mmol de H₂Cit⁻**. 19,7 / 11,6 = 1,70 → log 1,70 = 0,23 → pH = 4,77 + 0,23 = **5,0** ✔.

**⑥ Los mL de NaOH.** Dos trabajos: 31,25 (1.er H) + 19,7 (2.º H):

$$n_{\text{NaOH}} = 31{,}25 + 19{,}7 = 50{,}9\ \text{mmol} \quad\Rightarrow\quad V = \dfrac{50{,}9\ \text{mmol}}{1{,}50\ \text{M}} = 34{,}0\ \text{mL}$$

(20,8 mL del Momento 2 + 13,1 mL del Momento 3; sin redondear, 33,95 ≈ 34,0 mL.)

⚠️ **El profesor da 36,80 mL y no me sale.** Con estas Ka, por el camino del profesor (H-H) salen 34,0 mL. Ni siquiera la cuenta exacta con las tres Ka (contando el poquito de Cit³⁻ que se forma a pH 5) llega: da 34,5 mL. Para que salieran 36,8 mL (55,2 mmol) el pKa2 tendría que ser 4,48, que no es el del enunciado. Lo más probable es una errata en la solución. En el examen, plantea como aquí: el planteamiento es lo que puntúa.

RESULTADO: **a) pH = 2,02 · b) 34,0 mL de NaOH 1,50 M (el profesor da 36,80 mL ⚠️)**

**Lo que tienes que llevarte:**
- El mismo esquema que el P10-28. Si tu número no coincide con la solución, **revisa el planteamiento**; si el planteamiento está bien, quédate con él.
- **Si te dan Ka en vez de pKa**, pásalas con pKa = −log Ka antes de nada: así ves dónde cae el pH pedido y usas H-H.

##### P10-32 · Primera convocatoria, 20 de enero de 2022 (ej. 2) · (HOCH₂)₃CNH₂ + HCl y dilución hasta la Π del NaCl 0,1 %

[[SOL 148:512-641]]

[[IMG img/t10_P10-32.svg 100%]]

### Los detalles del enunciado

- **«Se prepara una disolución reguladora añadiendo 1,00 mL de HCl 2,0 M a 250,0 mL de una disolución 0,100 M de una amina (TRIS: (CH₂OH)₃C-NH₂…)»**: el vaso de partida es una **base débil**, (HOCH₂)₃CNH₂. El profesor la llama **«TRIS»** (es su nombre corto, como en el P10-24). Su ácido conjugado (cuando coge un H) es **(HOCH₂)₃CNH₃⁺**. Le echo un poquito de HCl.
- **«pKb = 8,06»**: ⚠️ aquí dan pKb = 8,06 (en otros exámenes, el 8,06 es el pKa). Uso el del enunciado, que es lo que hace el profesor para que le salga pH 7,00. Para H-H necesito el **pKa** de la pareja: pKa = 14 − pKb = 14 − 8,06 = **5,94**.
- **«¿Qué dilución habría que aplicar después para que la disolución tenga la misma presión osmótica que una disolución de NaCl de 0,1 % (p/v) a 25 °C…?»**: después de hacer el tampón, echo agua hasta que su Π sea igual a la de un NaCl al 0,1 %. Misma Π (a la misma T) = **misma concentración total de cosas disueltas**. «Qué dilución» = **cuántas veces** hay que diluir.
- **«y qué pH tendría la disolución?»**: el pH después de diluir.
- **«M(NaCl) = 58,442 g/mol»**: lo que pesa un mol de NaCl.
- **«Supón que las densidades de todas las disoluciones son de 1,00 g/mL»**: para que los volúmenes se sumen sin líos.

**Datos:** 250,0 mL de (HOCH₂)₃CNH₂ 0,100 M · 1,00 mL de HCl 2,0 M · pKb = 8,06 (pKa = 5,94) · NaCl al 0,1 % · M(NaCl) = 58,442. **Me piden:** cuántas veces diluir y el pH.

**Antes de nada: son CUATRO momentos.**

| Momento | Qué hago | Cómo |
|---|---|---|
| **1** | miro la base sola | mmol de partida |
| **2** | echo el HCl | tabla en mmol + H-H → pH |
| **3** | cuento lo disuelto en mi tampón | sumo mmol y divido entre el volumen |
| **4** | diluyo hasta la Π del NaCl 0,1 % | divido mi concentración entre la del NaCl |

**Lo que vamos a hacer:**
- Momento 1: los mmol (①).
- Momento 2: qué hace el HCl y la tabla (②), y el pH con H-H (③).
- Momento 3: la concentración total de mi tampón (④).
- Momento 4: la del NaCl 0,1 % (⑤), las veces que diluyo (⑥) y el pH final (⑦).

[[PLAN
Momento 2: 25,0 base + 2,0 H₃O⁺ --[② tabla]--> 23,0 base · 2,0 ácido · 2,0 Cl⁻ --[③ 5,94 + log(23,0/2,0)]--> !pH 7,00
Momento 3: 27,0 mmol ÷ 251 mL --[④]--> 0,1076 M
Momento 4: NaCl 1 g/L ÷ 58,442 × 2 iones --[⑤]--> 0,0342 M --[⑥ 0,1076 ÷ 0,0342]--> !diluir 3,14 veces · pH 7,00
]]

#### 🧪 Momento 1 · La base sola

[[IMG img/t10_P10-32_L1.svg 100%]]

**① Los mmol:**
- Base: 250,0 mL · 0,100 M = **25,0 mmol de (HOCH₂)₃CNH₂**.
- HCl que voy a echar: 1,00 mL · 2,0 M = **2,0 mmol**.

La base sola, en agua, hace lo de las bases débiles: unas pocas cogen un H del agua (⇌). Su pH sería 9,47 (no lo piden; sale con la tabla de la base débil como en el 10.3 del profesor). Le voy a echar HCl para hacer el tampón.

#### 🧪 Momento 2 · Echo el HCl: el tampón

[[IMG img/t10_P10-32_L2.svg 100%]]

**② Qué hace el HCl:**
1. Se rompe **entero**: HCl + H₂O → H₃O⁺ + Cl⁻.
2. Cada H₃O⁺ le **da su H** a una molécula de base, del todo (→):

**Reacción** (HOCH₂)₃CNH₂ + H₃O⁺ → (HOCH₂)₃CNH₃⁺ + H₂O

3. El Cl⁻ no hace nada (pero cuenta para la Π).

| | (HOCH₂)₃CNH₂ | H₃O⁺ (del HCl) | (HOCH₂)₃CNH₃⁺ |
|---|---|---|---|
| Antes (mmol) | 25,0 | 2,0 | 0 |
| Reacciona | −2,0 | −2,0 | +2,0 |
| **Después** | **23,0** | **0** | **2,0** |

El HCl se acaba (era el que menos había). Quedan **23,0 mmol de base** y se forman **2,0 mmol de su ácido** → las dos juntas: **tampón**.

**③ El pH, con Henderson-Hasselbalch directo** (como en el 10.7 del profesor). Arriba la base, abajo el ácido, con el pKa = 5,94:

$$\text{pH} = 5{,}94 + \log\dfrac{23{,}0}{2{,}0} = 5{,}94 + \log 11{,}5 = 5{,}94 + 1{,}06 = 7{,}00$$

(Los mmol valen igual que las M: están en el mismo vaso, el volumen se tacha.)

**¿Tiene sentido?** Hay mucha más base que ácido → pH **por encima** del pKa (5,94) ✔. ⚠️ El cociente 11,5 está justo fuera del «entre 0,1 y 10» de la diapositiva 25 (el tampón no es de los buenos), pero el profesor usa H-H igual.

#### 🧪 Momento 3 · ¿Cuántas cosas disueltas tiene mi tampón?

[[IMG img/t10_P10-32_L3.svg 100%]]

**④ Sumo todo lo disuelto** (en mmol):
- **(HOCH₂)₃CNH₂: 23,0**
- **(HOCH₂)₃CNH₃⁺: 2,0**
- **Cl⁻: 2,0** (del HCl)

Total: 23,0 + 2,0 + 2,0 = **27,0 mmol**. Volumen: 250,0 + 1,00 = **251 mL**.

$$c_{\text{mía}} = \dfrac{27{,}0\ \text{mmol}}{251\ \text{mL}} = 0{,}1076\ \text{M}$$

#### 🧪 Momento 4 · Diluyo hasta la Π del NaCl al 0,1 %

[[IMG img/t10_P10-32_L4.svg 100%]]

**⑤ La concentración del NaCl al 0,1 %** (lo que tengo que igualar):
1. 0,1 % (p/v) = 0,1 g en 100 mL = **1 g en 1 L**.
2. Mol en 1 L: 1 / 58,442 = **0,01711 M de NaCl**.
3. Se rompe entero: NaCl → Na⁺ + Cl⁻. Hay 0,01711 M de Na⁺ y 0,01711 M de Cl⁻ → en total 2 · 0,01711 = **0,0342 M** de cosas disueltas.

**⑥ ¿Cuántas veces diluyo?** Mi tampón tiene 0,1076 M y quiero 0,0342 M:

$$\text{veces} = \dfrac{0{,}1076}{0{,}0342} = 3{,}14$$

¿Qué quiere decir «diluir 3,14 veces»? Al echar agua, los **27,0 mmol no cambian**: solo crece el volumen. Para que la concentración baje 3,14 veces, el volumen tiene que hacerse **3,14 veces más grande**:
- Volumen final: 251 mL · 3,14 = **789 mL** (o directamente: 27,0 mmol / 0,0342 M = 789 mL).
- Agua que echo: 789 − 251 = **538 mL**.

[[IMG img/t10_P10-32_L5.svg 100%]]

**⑦ ¿Y el pH?** **No cambia: 7,00.** En H-H solo importa el **cociente** base/ácido = 23,0/2,0. El agua no quita ni pone mmol de ninguno de los dos: el cociente sigue siendo 11,5 y el pH sigue siendo 5,94 + 1,06 = **7,00**.

RESULTADO: **hay que diluir 3,14 veces (hasta ≈ 789 mL, echando ≈ 538 mL de agua) · pH = 7,00**

**Lo que tienes que llevarte:**
- ⚠️ Fíjate en que 23/2 = 11,5 está **fuera** del 0,1-10 de la diap. 25: H-H justo en el límite. El profesor lo usa igual.
- **Diluir N veces** = hacer el volumen N veces más grande. N = c que tengo / c que quiero. El pH de un tampón no cambia al diluir.

##### P10-33 · Segundo parcial, 13 de enero de 2022 (ej. 2) · Carbonato + bicarbonato llevado a pH 9,50 con H₂SO₄

[[SOL 143:335-439]]

[[IMG img/t10_P10-33.svg 100%]]

### Los detalles del enunciado

- **«Se mezclan dos disoluciones de 250,0 mL, una de carbonato sódico 0,100 M y otra de hidrogenocarbonato sódico 0,150 M»**: echo dos botellas en el mismo vaso. Las dos son sales y se rompen enteras:
  - carbonato sódico: Na₂CO₃ → 2 Na⁺ + **CO₃²⁻**
  - hidrogenocarbonato sódico (bicarbonato): NaHCO₃ → Na⁺ + **HCO₃⁻**
- CO₃²⁻ y HCO₃⁻ son la misma cosa con **un H de diferencia**: la pareja del **2.º H** del ácido carbónico (H₂CO₃ → HCO₃⁻ → CO₃²⁻). Juntas = **ya es un tampón** (como el P10-29).
- **«¿Cuál es el pH de la disolución resultante?»**: el pH de la mezcla, antes de echar nada más.
- **«¿Qué volumen de H₂SO₄ 1,00 M o Ca(OH)₂ 1,00 M hay que añadir para llevarla a un pH de 9,50?»**: no dicen cuál. Primero miro el pH que tengo y decido si bajar (H₂SO₄, ácido) o subir (Ca(OH)₂, base).
- **¡Ojo con el H₂SO₄!** El ácido sulfúrico tiene **dos H** y aquí los suelta **los dos** (se toma como fuerte): H₂SO₄ + 2 H₂O → **2 H₃O⁺** + SO₄²⁻. Así que **cada mmol de H₂SO₄ da 2 mmol de H₃O⁺**. (Igual con el Ca(OH)₂, que daría 2 OH⁻.)
- **«pKa1(H₂CO₃) = 6,35; pKa2(H₂CO₃) = 10,33»**: uso el **pKa2**, el de la pareja HCO₃⁻/CO₃²⁻.

**Datos:** 250,0 mL Na₂CO₃ 0,100 M · 250,0 mL NaHCO₃ 0,150 M · H₂SO₄ o Ca(OH)₂ 1,00 M · pH final 9,50 · pKa2 = 10,33. **Me piden:** el pH de la mezcla y los mL que hay que echar.

**Antes de nada: son DOS momentos.**

| Momento | Qué hago | Cómo |
|---|---|---|
| **1** | mezclo las dos botellas y miro el pH | mmol de cada una + H-H → decido H₂SO₄ o Ca(OH)₂ |
| **2** | echo H₂SO₄ hasta pH 9,50 | tabla en mmol de H₃O⁺ + H-H al revés; al final, ÷ 2 |

**Lo que vamos a hacer:**
- Momento 1: los mmol (①) y el pH (②).
- Momento 2: qué hace el H₂SO₄ y la tabla (③), la y con H-H (④), y de H₃O⁺ a mL de H₂SO₄ (⑤).

[[PLAN
Momento 1: 25,0 mmol CO₃²⁻ + 37,5 mmol HCO₃⁻ --[② 10,33 + log(25,0/37,5)]--> !pH 10,15 --[quiero 9,50: bajar]--> H₂SO₄
Momento 2: 25,0 CO₃²⁻ + y H₃O⁺ --[④ (25,0 − y)/(37,5 + y) = 10^−0,83]--> y = 16,9 mmol H₃O⁺ --[⑤ ÷ 2]--> 8,47 mmol H₂SO₄ --[÷ 1,00 M]--> !8,5 mL de H₂SO₄
]]

#### 🧪 Momento 1 · Mezclo las dos botellas

[[IMG img/t10_P10-33_L1.svg 100%]]

**① Los mmol** (mL · M = mmol):
- Na₂CO₃: 250,0 · 0,100 = **25,0 mmol de CO₃²⁻**.
- NaHCO₃: 250,0 · 0,150 = **37,5 mmol de HCO₃⁻**.
- Volumen: 250,0 + 250,0 = **500 mL**.

**② El pH de la mezcla.** Ya es tampón → **Henderson-Hasselbalch directo**. Arriba la base (CO₃²⁻, la que tiene un H menos), abajo el ácido (HCO₃⁻):

$$\text{pH} = 10{,}33 + \log\dfrac{25{,}0}{37{,}5} = 10{,}33 + \log 0{,}667 = 10{,}33 - 0{,}18 = 10{,}15$$

(El log de un número menor que 1 es negativo: hay menos base que ácido → pH un poco por debajo del pKa2.)

**¿Subir o bajar?** Estoy en 10,15 y quiero 9,50: hay que **bajar** → echo **H₂SO₄** (el Ca(OH)₂ lo subiría).

#### 🧪 Momento 2 · Echo el H₂SO₄

[[IMG img/t10_P10-33_L2.svg 100%]]

**③ Qué hace el H₂SO₄:**
1. Se rompe **entero** y suelta **sus dos H**: H₂SO₄ + 2 H₂O → 2 H₃O⁺ + SO₄²⁻.
2. Cada H₃O⁺ le da su H a la base del tampón, el **CO₃²⁻**, del todo (→):

**Reacción** CO₃²⁻ + H₃O⁺ → HCO₃⁻ + H₂O

3. El SO₄²⁻ no hace nada.

**Truco para no liarse:** hago la tabla con los **mmol de H₃O⁺** (los llamo **y**), y solo al final los paso a H₂SO₄ dividiendo entre 2. Ojo: ya había **37,5 de HCO₃⁻** desde el principio, así que al final hay 37,5 **más** los y que se fabrican:

| | CO₃²⁻ | H₃O⁺ | HCO₃⁻ |
|---|---|---|---|
| Antes (mmol) | 25,0 | y | 37,5 |
| Reacciona | −y | −y | +y |
| **Después** | **25,0 − y** | **0** | **37,5 + y** |

**④ Henderson-Hasselbalch con pH 9,50:**

$$9{,}50 = 10{,}33 + \log\dfrac{25{,}0 - y}{37{,}5 + y}$$

Despejo la y paso a paso (molde 3 del Paso 3, el de «ya había de las dos», como en el P10-29):
1. Paso el 10,33 restando: log[(25,0 − y)/(37,5 + y)] = 9,50 − 10,33 = **−0,83**.
2. Quito el log: (25,0 − y)/(37,5 + y) = 10⁻⁰·⁸³ = **0,148**.
3. El (37,5 + y) de abajo lo paso multiplicando: 25,0 − y = 0,148·(37,5 + y) = 0,148·37,5 + 0,148·y = **5,55 + 0,148·y**.
4. Las y a la derecha y los números a la izquierda: 25,0 − 5,55 = y + 0,148·y → **19,45 = 1,148·y**.
5. Paso el 1,148 dividiendo: y = 19,45 / 1,148 = **16,9 mmol de H₃O⁺**.

**Compruebo:** CO₃²⁻ = 25,0 − 16,9 = **8,1 mmol**; HCO₃⁻ = 37,5 + 16,9 = **54,4 mmol**. 8,1 / 54,4 = 0,149 → log 0,149 = −0,83 → pH = 10,33 − 0,83 = **9,50** ✔.

**⑤ De H₃O⁺ a mL de H₂SO₄.** Cada H₂SO₄ da 2 H₃O⁺, así que necesito **la mitad** de H₂SO₄:

$$n_{\text{H}_2\text{SO}_4} = \dfrac{16{,}9}{2} = 8{,}47\ \text{mmol} \quad\Rightarrow\quad V = \dfrac{8{,}47\ \text{mmol}}{1{,}00\ \text{M}} = 8{,}5\ \text{mL}$$

**¿Tiene sentido?** Si te olvidas del ÷ 2 te saldrían 16,9 mL: el doble. El H₂SO₄ «vale por dos» ácidos como el HCl.

RESULTADO: **pH de la mezcla = 10,15 · hay que echar H₂SO₄: 8,5 mL de H₂SO₄ 1,00 M**

**Lo que tienes que llevarte:**
- **H₂SO₄ → 2 H⁺; Ca(OH)₂ → 2 OH⁻.** Divide entre 2 al final.
- **Con H₂SO₄ haz la tabla en H₃O⁺** y divide entre 2 solo al final: así la tabla es igual que con HCl.

##### P10-34 · Segunda convocatoria, 14 de septiembre de 2021 (ej. 3) · Trietilamina + HCl: pH, Π, y HCl hasta pH 10

[[SOL 136:670-762]]

[[IMG img/t10_P10-34.svg 100%]]

### Los detalles del enunciado

- **«Se preparan dos disoluciones de 100,0 mL: una de trietilamina 0,200 M (Kb = 5,2·10⁻⁴)»**: la trietilamina es **(CH₃CH₂)₃N**, una **base débil** (como el amoníaco: el N coge un H). Cuando coge un H se convierte en su ácido, **(CH₃CH₂)₃NH⁺**. (Es la misma del P10-26.)
- **«y otra de ácido clorhídrico 0,160 M»**: HCl, ácido fuerte.
- **«a) Calcula el pH y la presión osmótica a 25 °C que se obtienen al mezclarlas (suponiendo volúmenes aditivos)»**: echo una botella en la otra (100,0 + 100,0 = 200 mL) y calculo el pH y la Π de la mezcla.
- **«b) ¿Cuántos mL de HCl 1,0 M hay que añadir para llevarla a pH 10,00?»**: a esa mezcla, le echo un HCl más concentrado hasta pH 10,00.
- **De Kb a pKa** (para H-H necesito el pKa del ácido de la pareja):
  1. pKb = −log Kb = −log(5,2·10⁻⁴) = **3,28**.
  2. pKa = 14 − pKb = 14 − 3,28 = **10,72**.

**Datos:** 100,0 mL (CH₃CH₂)₃N 0,200 M · 100,0 mL HCl 0,160 M · Kb = 5,2·10⁻⁴ (pKa = 10,72) · HCl 1,0 M · pH final 10,00 · 25 °C. **Me piden:** a) pH y Π de la mezcla; b) mL de HCl 1,0 M.

**Antes de nada: son TRES momentos.**

| Momento | Qué hago | Cómo |
|---|---|---|
| **1** | mezclo la base con el HCl | tabla en mmol + H-H → pH (a) |
| **2** | cuento lo disuelto | sumo mmol y divido entre 200 mL → Π (a) |
| **3** | echo HCl 1,0 M hasta pH 10,00 | otra tabla, con los mmol de «después» + H-H al revés (b) |

**Lo que vamos a hacer:**
- Momento 1: los mmol (①), qué hace el HCl y la tabla (②), el pH (③).
- Momento 2: la Π (④).
- Momento 3: la tabla nueva y la y (⑤), y los mL (⑥).

[[PLAN
Momento 1: 20 mmol (CH₃CH₂)₃N + 16 mmol H₃O⁺ --[② tabla]--> 4 base · 16 ácido · 16 Cl⁻ --[③ 10,72 + log(4/16)]--> !pH 10,11
Momento 2: 4 + 16 + 16 = 36 mmol ÷ 200 mL --[④ × R·T]--> !Π = 4,40 atm
Momento 3: 4 base + y H₃O⁺ --[⑤ (4 − y)/(16 + y) = 10^−0,72]--> y = 0,80 mmol --[⑥ ÷ 1,0 M]--> !0,80 mL = 800 μL de HCl
]]

#### 🧪 Momento 1 · Mezclo la base con el HCl

[[IMG img/t10_P10-34_L1.svg 100%]]

**① Los mmol:**
- (CH₃CH₂)₃N: 100,0 mL · 0,200 M = **20 mmol**.
- HCl: 100,0 mL · 0,160 M = **16 mmol** de H₃O⁺ (el HCl se rompe entero: HCl + H₂O → H₃O⁺ + Cl⁻).

**② Qué hace el HCl.** Cada H₃O⁺ le da su H a una (CH₃CH₂)₃N, del todo (→):

**Reacción** (CH₃CH₂)₃N + H₃O⁺ → (CH₃CH₂)₃NH⁺ + H₂O

| | (CH₃CH₂)₃N | H₃O⁺ (del HCl) | (CH₃CH₂)₃NH⁺ |
|---|---|---|---|
| Antes (mmol) | 20 | 16 | 0 |
| Reacciona | −16 | −16 | +16 |
| **Después** | **4** | **0** | **16** |

El HCl se acaba (hay menos). Quedan **4 de base** y hay **16 de su ácido** → **tampón**. El Cl⁻ (16 mmol) no hace nada, pero cuenta para la Π.

**③ El pH con Henderson-Hasselbalch directo.** Arriba la base (4), abajo el ácido (16):

$$\text{pH} = 10{,}72 + \log\dfrac{4}{16} = 10{,}72 + \log 0{,}25 = 10{,}72 - 0{,}60 = 10{,}11$$

**¿Tiene sentido?** Hay más ácido (16) que base (4) → pH **por debajo** del pKa (10,72) ✔. (Y sigue siendo básico, porque el pKa de esta pareja es muy alto.)

#### 🧪 Momento 2 · La Π de la mezcla

[[IMG img/t10_P10-34_L2.svg 100%]]

**④ Sumo lo disuelto:**
- **(CH₃CH₂)₃N: 4 mmol**
- **(CH₃CH₂)₃NH⁺: 16 mmol**
- **Cl⁻: 16 mmol**

Total: 4 + 16 + 16 = **36 mmol** en 200 mL → c = 36 / 200 = **0,180 M**.

$$\Pi = c\cdot R\cdot T = 0{,}180\cdot0{,}08206\cdot298{,}15 = 4{,}40\ \text{atm}$$

(R = 0,08206 atm·L/(mol·K), la constante de los gases; T = 25 + 273,15 = 298,15 K.)

#### 🧪 Momento 3 · Un poquito más de HCl, hasta pH 10,00

[[IMG img/t10_P10-34_L3.svg 100%]]

**⑤ La tabla nueva.** Ahora parto de **lo que había al final del Momento 1** (4 de base y 16 de ácido), no de los 20 del principio. El HCl 1,0 M que echo lo llamo **y mmol**; hace lo mismo: se come base y fabrica ácido.

| | (CH₃CH₂)₃N | H₃O⁺ (del HCl) | (CH₃CH₂)₃NH⁺ |
|---|---|---|---|
| Antes (mmol) | 4 | y | 16 |
| Reacciona | −y | −y | +y |
| **Después** | **4 − y** | **0** | **16 + y** |

**H-H con pH 10,00:**

$$10{,}00 = 10{,}72 + \log\dfrac{4 - y}{16 + y}$$

Despejo la y paso a paso (molde 3 del Paso 3, «ya había de las dos»):
1. Paso el 10,72 restando: log[(4 − y)/(16 + y)] = 10,00 − 10,72 = **−0,72**.
2. Quito el log: (4 − y)/(16 + y) = 10⁻⁰·⁷² = **0,191**.
3. El (16 + y) de abajo lo paso multiplicando: 4 − y = 0,191·(16 + y) = 0,191·16 + 0,191·y = **3,05 + 0,191·y**.
4. Las y a la derecha y los números a la izquierda: 4 − 3,05 = y + 0,191·y → **0,95 = 1,191·y**.
5. Paso el 1,191 dividiendo: y = 0,95 / 1,191 = **0,80 mmol de HCl**.

**Compruebo:** base = 4 − 0,80 = **3,20**; ácido = 16 + 0,80 = **16,80**. 3,20 / 16,80 = 0,190 → log 0,190 = −0,72 → pH = 10,72 − 0,72 = **10,00** ✔.

**⑥ Los mL:** 0,80 mmol / 1,0 M = **0,80 mL**. Como 1 mL = 1000 μL (microlitros): 0,80 mL = **800 μL**. (Es poquísimo: solo hay que bajar el pH una décima.)

⚠️ El resultado es muy sensible al redondeo del pKa: con el pKa sin redondear (10,716) sale 0,77 mL. El profesor da 800 μL, que es lo que sale con pKa = 10,72.

RESULTADO: **a) pH = 10,11 · Π = 4,40 atm · b) 0,80 mL = 800 μL de HCl 1,0 M**

**Lo que tienes que llevarte:**
- **Base débil + HCl en menor cantidad = tampón.** Y para afinar el pH, otra tabla con los mmol de «después».
- **Si añades algo a un vaso que ya has calculado**, la nueva tabla empieza con los mmol de «Después» de la anterior.

##### P10-35 · Segundo parcial, 27 de enero de 2021 (ej. 3) · Na₂HPO₄ hasta pH 7,00: ¿HCl o NaOH?

[[SOL 129:422-526]]

[[IMG img/t10_P10-35.svg 100%]]

### Los detalles del enunciado

- **«Se quiere preparar una disolución reguladora de pH 7,00 a partir de 100,0 mL de una disolución de Na₂HPO₄ 0,200 M»**: el vaso de partida. La sal se rompe entera: Na₂HPO₄ → 2 Na⁺ + **HPO₄²⁻**. El HPO₄²⁻ está en medio de la fila del fosfórico: es **anfótero** (como en el P10-30).
- **«¿Qué volumen (en mL) de ácido HCl 1 M o NaOH 1 M habría que añadir a la disolución inicial?»**: no dicen cuál: primero miro el pH que tengo y decido.
- **«Los pKa del H₃PO₄ son: pKa1 = 2,15, pKa2 = 7,20, pKa3 = 12,38»**.

**Datos:** 100,0 mL de Na₂HPO₄ 0,200 M · HCl o NaOH 1 M · pH final 7,00 · pKa 2,15 / 7,20 / 12,38. **Me piden:** los mL de HCl (o NaOH).

**Antes de nada: ¿qué pareja va a quedar?** (Compáralo con el P10-30: mismo vaso de partida, pero otro pH.)

[[IMG img/t10_P10-35_L1.svg 100%]]

- 2,15 (pKa1) … **7,00** … **7,20 (pKa2)** … 12,38 (pKa3).
- El 7,00 está **pegado al pKa2**: la pareja **H₂PO₄⁻ (ácido) / HPO₄²⁻ (base)**.
- El HPO₄²⁻ ya es un miembro de esa pareja: solo hay que **poner un H a una parte** de ellos. Un único paso (en el P10-30 eran dos).

**Y son DOS momentos:**

| Momento | Qué hago | Cómo |
|---|---|---|
| **1** | miro el Na₂HPO₄ solo | anfótero: media de pKa2 y pKa3 → decido HCl o NaOH |
| **2** | echo HCl hasta pH 7,00 | tabla en mmol + H-H al revés |

**Lo que vamos a hacer:**
- Momento 1: los mmol y el pH de partida (①).
- Momento 2: qué hace el HCl y la tabla (②), la y con H-H (③), y los mL (④).

[[PLAN
Momento 1: 20,0 mmol HPO₄²⁻ --[① (7,20 + 12,38)/2]--> pH 9,79 > 7,00 --[hay que bajar]--> HCl
Momento 2: 20,0 HPO₄²⁻ + y H₃O⁺ --[③ (20,0 − y)/y = 10^−0,20]--> y = 12,3 mmol --[④ ÷ 1 M]--> !12,3 mL de HCl
]]

#### 🧪 Momento 1 · El Na₂HPO₄ solo

[[IMG img/t10_P10-35_L2.svg 100%]]

**① Los mmol y el pH.** 100,0 mL · 0,200 M = **20,0 mmol de HPO₄²⁻**. Es anfótero: su pH es la media de los dos pKa que lo rodean:

$$\text{pH} = \dfrac{7{,}20 + 12{,}38}{2} = 9{,}79$$

Estoy en 9,79 y quiero 7,00: hay que **bajar** → echo **HCl** (la NaOH lo subiría).

#### 🧪 Momento 2 · Echo el HCl

[[IMG img/t10_P10-35_L3.svg 100%]]

**② Qué hace el HCl:** se rompe entero (HCl + H₂O → H₃O⁺ + Cl⁻) y cada H₃O⁺ le da su H a un HPO₄²⁻, del todo:

**Reacción** HPO₄²⁻ + H₃O⁺ → H₂PO₄⁻ + H₂O

El HCl que echo lo llamo **y mmol**:

| | HPO₄²⁻ | H₃O⁺ (del HCl) | H₂PO₄⁻ |
|---|---|---|---|
| Antes (mmol) | 20,0 | y | 0 |
| Reacciona | −y | −y | +y |
| **Después** | **20,0 − y** | **0** | **y** |

**③ Henderson-Hasselbalch con pH 7,00 y el pKa2.** Arriba la base (HPO₄²⁻, 20,0 − y), abajo el ácido (H₂PO₄⁻, y):

$$7{,}00 = 7{,}20 + \log\dfrac{20{,}0 - y}{y}$$

Despejo la y paso a paso (molde 2 del Paso 3):
1. Paso el 7,20 restando: log[(20,0 − y)/y] = 7,00 − 7,20 = **−0,20**.
2. Quito el log: (20,0 − y)/y = 10⁻⁰·²⁰ = **0,631**.
3. La y de abajo la paso multiplicando: 20,0 − y = 0,631·y.
4. Junto las y a la derecha: sumo y → 20,0 = 0,631·y + y = **1,631·y**.
5. Paso el 1,631 dividiendo: y = 20,0 / 1,631 = **12,3 mmol de HCl**.

**Compruebo:** quedan 20,0 − 12,3 = **7,7 mmol de HPO₄²⁻** y se forman **12,3 de H₂PO₄⁻**. 7,7 / 12,3 = 0,63 → log 0,63 = −0,20 → pH = 7,20 − 0,20 = **7,00** ✔.

**¿Tiene sentido?** pH 7,00 está un poco **por debajo** del pKa2 (7,20) → tiene que haber un poco **más de ácido** (12,3) que de base (7,7) ✔. Es decir, he pasado algo más de la mitad.

**④ Los mL:** 12,3 mmol / 1 M = **12,3 mL de HCl 1 M**.

RESULTADO: **hay que echar HCl: 12,3 mL de HCl 1 M**

**Lo que tienes que llevarte:**
- **pH pedido < pKa → más ácido que base** en el tampón final (aquí 12,3 frente a 7,7).
- **Mismo vaso, distinto pH pedido, distinta pareja:** con HPO₄²⁻ a pH 7 basta un H (P10-35); a pH 3 hacen falta dos (P10-30).

##### P10-36 · 2ª convocatoria, 11 de septiembre de 2020 (ej. 5) y 3ª convocatoria, 1 de diciembre de 2020 (ej. 5) · (NH₄)₂SO₄ + NH₃: pH, y HCl 12 M hasta pH 9

[[SOL 123:451-555]]

[[IMG img/t10_P10-36.svg 100%]]

### Los detalles del enunciado

- **«Se prepara un volumen de 0,500 L de una disolución que contiene 4,05 g de (NH₄)₂SO₄ y 1,68 g de NH₃»**: dos cosas disueltas en el mismo vaso (500 mL). Me dan **gramos**, así que tendré que pasarlos a mmol con la masa molar.
  - (NH₄)₂SO₄ (sulfato de amonio) es una sal y se rompe entera: (NH₄)₂SO₄ → **2** NH₄⁺ + SO₄²⁻. ¡El subíndice 2 del paréntesis dice que suelta **dos** NH₄⁺!
  - NH₃ (amoníaco) es una **base débil**. Su ácido (cuando coge un H) es el **NH₄⁺**.
- NH₃ y NH₄⁺ juntos = **ya es un tampón** (la pareja NH₄⁺/NH₃).
- **«(a) ¿Cuál es el pH de esta disolución?»**: el pH de la mezcla tal cual.
- **«(b) ¿Cuántos mililitros de HCl 12 M se deben añadir a 0,500 L de la disolución original para cambiar su pH a 9,00?»**: echo HCl muy concentrado hasta pH 9,00.
- **«M(NH₃) = 17,031 g/mol, M((NH₄)₂SO₄) = 132,139 g/mol»**: lo que pesa un mol de cada uno.
- **«pKb(NH₃) = 4,74»**: para H-H necesito el pKa del NH₄⁺: pKa = 14 − 4,74 = **9,26**.

**Datos:** 4,05 g (NH₄)₂SO₄ · 1,68 g NH₃ · 0,500 L · HCl 12 M · pH final 9,00 · pKb = 4,74 (pKa = 9,26). **Me piden:** a) el pH; b) los mL de HCl.

**Antes de nada: son DOS momentos.**

| Momento | Qué hago | Cómo |
|---|---|---|
| **1** | disuelvo las dos cosas y miro el pH | g → mmol + H-H (a) |
| **2** | echo HCl hasta pH 9,00 | tabla en mmol + H-H al revés (b) |

**Lo que vamos a hacer:**
- Momento 1: de gramos a mmol (①) y el pH (②).
- Momento 2: qué hace el HCl y la tabla (③), la y con H-H (④), y los mL (⑤).

[[PLAN
Momento 1: 4,05 g (NH₄)₂SO₄ y 1,68 g NH₃ --[① ÷ M, y × 2 NH₄⁺]--> 61,3 mmol NH₄⁺ · 98,6 mmol NH₃ --[② 9,26 + log(98,6/61,3)]--> !pH 9,47
Momento 2: 98,6 NH₃ + y H₃O⁺ --[④ (98,6 − y)/(61,3 + y) = 10^−0,26]--> y = 41,9 mmol --[⑤ ÷ 12 M]--> !3,49 mL de HCl
]]

#### 🧪 Momento 1 · Disuelvo las dos cosas: el pH (a)

[[IMG img/t10_P10-36_L1.svg 100%]]

**① De gramos a mmol** (mol = g / M; y × 1000 para mmol):
- (NH₄)₂SO₄: 4,05 / 132,139 = 0,03065 mol = **30,65 mmol de sal**. Cada una suelta **2 NH₄⁺** → 2 · 30,65 = **61,3 mmol de NH₄⁺** (y 30,65 de SO₄²⁻, que no hace nada).
- NH₃: 1,68 / 17,031 = 0,0986 mol = **98,6 mmol de NH₃**.

**② El pH con Henderson-Hasselbalch directo.** Arriba la base (NH₃), abajo el ácido (NH₄⁺):

$$\text{pH} = 9{,}26 + \log\dfrac{98{,}6}{61{,}3} = 9{,}26 + \log 1{,}609 = 9{,}26 + 0{,}21 = 9{,}47$$

**¿Tiene sentido?** Hay más base (98,6) que ácido (61,3) → pH por encima del pKa (9,26) ✔. (El profesor da 9,46: es redondeo; sin redondear sale 9,467.)

**¿Subir o bajar?** Estoy en 9,47 y quiero 9,00: **bajar** → el HCl, como dice el enunciado.

#### 🧪 Momento 2 · Echo el HCl 12 M

[[IMG img/t10_P10-36_L2.svg 100%]]

**③ Qué hace el HCl:** se rompe entero (HCl + H₂O → H₃O⁺ + Cl⁻) y cada H₃O⁺ le da su H a un NH₃, del todo:

**Reacción** NH₃ + H₃O⁺ → NH₄⁺ + H₂O

El HCl que echo lo llamo **y mmol**. Ya había 61,3 de NH₄⁺, así que al final hay 61,3 **más** y:

| | NH₃ | H₃O⁺ (del HCl) | NH₄⁺ |
|---|---|---|---|
| Antes (mmol) | 98,6 | y | 61,3 |
| Reacciona | −y | −y | +y |
| **Después** | **98,6 − y** | **0** | **61,3 + y** |

**④ H-H con pH 9,00:**

$$9{,}00 = 9{,}26 + \log\dfrac{98{,}6 - y}{61{,}3 + y}$$

Despejo la y paso a paso (molde 3 del Paso 3, «ya había de las dos»):
1. Paso el 9,26 restando: log[(98,6 − y)/(61,3 + y)] = 9,00 − 9,26 = **−0,26**.
2. Quito el log: (98,6 − y)/(61,3 + y) = 10⁻⁰·²⁶ = **0,550**.
3. El (61,3 + y) de abajo lo paso multiplicando: 98,6 − y = 0,550·(61,3 + y) = 0,550·61,3 + 0,550·y = **33,7 + 0,550·y**.
4. Las y a la derecha y los números a la izquierda: 98,6 − 33,7 = y + 0,550·y → **64,9 = 1,550·y**.
5. Paso el 1,550 dividiendo: y = 64,9 / 1,550 = **41,9 mmol de HCl**.

**Compruebo:** NH₃ = 98,6 − 41,9 = **56,7**; NH₄⁺ = 61,3 + 41,9 = **103,2**. 56,7 / 103,2 = 0,549 → log 0,549 = −0,26 → pH = 9,26 − 0,26 = **9,00** ✔.

**⑤ Los mL:** 41,9 mmol / 12 M = **3,49 mL de HCl 12 M** (el profesor: 3,48 mL, por redondeo).

RESULTADO: **a) pH = 9,47 · b) 3,49 mL de HCl 12 M** (el profesor: 9,46 y 3,48 mL, por redondeo)

**Lo que tienes que llevarte:**
- **(NH₄)₂SO₄ da 2 NH₄⁺.** Fíjate siempre en los subíndices de la sal.
- **Si te dan gramos**, el primer paso es siempre g ÷ M = mol (× 1000 = mmol), y luego multiplicar por los iones que suelta cada fórmula.

##### P10-37 · Primera convocatoria, 23 de enero de 2020 (ej. 4) · NaH₂PO₄ hasta pH 8,0: ¿NaOH o HCl?

[[SOL 120:130-231]]

[[IMG img/t10_P10-37.svg 100%]]

### Los detalles del enunciado

- **«Se parte de 500,0 mL de una disolución de NaH₂PO₄ 0,250 M»**: el vaso de partida. La sal se rompe entera: NaH₂PO₄ → Na⁺ + **H₂PO₄⁻**. El H₂PO₄⁻ está en medio de la fila del fosfórico (H₃PO₄ → **H₂PO₄⁻** → HPO₄²⁻ → PO₄³⁻): es **anfótero**.
- **«y se quiere preparar una disolución reguladora de pH 8,0 añadiendo, bien NaOH 1,00 M o HCl 1,00 M»**: una de las dos. Primero miro el pH que tengo.
- **«¿Qué volumen y qué reactivo hay que añadir?»**: cuál (NaOH o HCl) y cuántos mL.
- **«Ka1 = 7,52·10⁻³; Ka2 = 6,23·10⁻⁸; Ka3 = 4,5·10⁻¹³»**: me dan Ka; las paso a pKa con pKa = −log Ka:
  - pKa1 = −log(7,52·10⁻³) = **2,12**
  - pKa2 = −log(6,23·10⁻⁸) = **7,21**
  - pKa3 = −log(4,5·10⁻¹³) = **12,35**

**Datos:** 500,0 mL de NaH₂PO₄ 0,250 M · NaOH o HCl 1,00 M · pH final 8,0 · pKa 2,12 / 7,21 / 12,35. **Me piden:** qué reactivo y cuántos mL.

**Antes de nada: ¿qué pareja va a quedar?**

[[IMG img/t10_P10-37_L1.svg 100%]]

- 2,12 (pKa1) … **7,21 (pKa2)** … **8,0** … 12,35 (pKa3).
- El 8,0 está **pegado al pKa2**: pareja **H₂PO₄⁻ (ácido) / HPO₄²⁻ (base)**.
- Empiezo en H₂PO₄⁻ y tengo que pasar una parte a HPO₄²⁻: **quitar un H** (hacia la derecha de la fila) → eso lo hace una **base**: la NaOH.

**Y son DOS momentos:**

| Momento | Qué hago | Cómo |
|---|---|---|
| **1** | miro el NaH₂PO₄ solo | anfótero: media de pKa1 y pKa2 → decido NaOH o HCl |
| **2** | echo NaOH hasta pH 8,0 | tabla en mmol + H-H al revés |

**Lo que vamos a hacer:**
- Momento 1: los mmol y el pH de partida (①).
- Momento 2: qué hace la NaOH y la tabla (②), la y con H-H (③), y los mL (④).

[[PLAN
Momento 1: 125 mmol H₂PO₄⁻ --[① (2,12 + 7,21)/2]--> pH 4,67 < 8,0 --[hay que subir]--> NaOH
Momento 2: 125 H₂PO₄⁻ + y OH⁻ --[③ y/(125 − y) = 10^0,79]--> y = 108 mmol --[④ ÷ 1,00 M]--> !108 mL de NaOH
]]

#### 🧪 Momento 1 · El NaH₂PO₄ solo

[[IMG img/t10_P10-37_L2.svg 100%]]

**① Los mmol y el pH.** 500,0 mL · 0,250 M = **125 mmol de H₂PO₄⁻**. Es anfótero: su pH es la media de los dos pKa que lo rodean (el de su izquierda, pKa1, y el de su derecha, pKa2):

$$\text{pH} = \dfrac{2{,}12 + 7{,}21}{2} = \dfrac{9{,}33}{2} = 4{,}67$$

Estoy en 4,67 y quiero 8,0: hay que **subir** → echo **NaOH** (el HCl lo bajaría aún más).

#### 🧪 Momento 2 · Echo la NaOH

[[IMG img/t10_P10-37_L3.svg 100%]]

**② Qué hace la NaOH:** se rompe entera (NaOH → Na⁺ + OH⁻) y cada OH⁻ le **quita un H** a un H₂PO₄⁻, del todo:

**Reacción** H₂PO₄⁻ + OH⁻ → HPO₄²⁻ + H₂O

La NaOH que echo la llamo **y mmol**:

| | H₂PO₄⁻ | OH⁻ (de la NaOH) | HPO₄²⁻ |
|---|---|---|---|
| Antes (mmol) | 125 | y | 0 |
| Reacciona | −y | −y | +y |
| **Después** | **125 − y** | **0** | **y** |

**③ H-H con pH 8,0 y el pKa2.** Arriba la base (HPO₄²⁻, y), abajo el ácido (H₂PO₄⁻, 125 − y):

$$8{,}0 = 7{,}21 + \log\dfrac{y}{125 - y}$$

Despejo la y paso a paso (molde 1 del Paso 3):
1. Paso el 7,21 restando: log[y/(125 − y)] = 8,0 − 7,21 = **0,79**.
2. Quito el log: y/(125 − y) = 10⁰·⁷⁹ = **6,17**.
3. Paso el (125 − y) multiplicando: y = 6,17·(125 − y) = 6,17·125 − 6,17·y = **771 − 6,17·y**.
4. Junto las y a la izquierda: y + 6,17·y = 771 → **7,17·y = 771**.
5. Paso el 7,17 dividiendo: y = 771 / 7,17 = **108 mmol de NaOH** (107,6).

**Compruebo:** se forman **107,6 mmol de HPO₄²⁻** y quedan 125 − 107,6 = **17,4 de H₂PO₄⁻**. 107,6 / 17,4 = 6,18 → log 6,18 = 0,79 → pH = 7,21 + 0,79 = **8,0** ✔.

**¿Tiene sentido?** pH 8,0 está bastante **por encima** del pKa2 → casi todo tiene que ser base (108 de 125) ✔.

**④ Los mL:** 108 mmol / 1,00 M = **108 mL de NaOH 1,00 M**.

RESULTADO: **hay que echar NaOH: 108 mL de NaOH 1,00 M**

**Lo que tienes que llevarte:**
- ⚠️ 8,0 está a 0,8 del pKa2: dentro del intervalo pKa ± 1, pero con poca capacidad frente a bases.
- **¿NaOH o HCl?** Si el pH pedido es mayor que el que tienes, base (quita H, hacia la derecha de la fila); si es menor, ácido (pone H, hacia la izquierda).


