## Tipo B · Tampones hechos: mezclar un ácido débil y su base conjugada

**Cómo reconocerlo:** te dan **dos disoluciones** que son **las dos formas de un mismo par** (acético y acetato, NH₃ y NH₄Cl, H₂PO₄⁻ y HPO₄²⁻, (CH₃CH₂)₃N y (CH₃CH₂)₃NH⁺…). Te piden el pH de cada una por separado (eso es tipo A), el de la **mezcla**, **qué volúmenes mezclar** para un pH, o las especies y la Π del tampón. A veces, al final, añaden **un poco** de HCl o NaOH (eso ya es la idea del tipo C).

### La teoría que necesitas para este tipo (explicada desde cero)

#### Paso 0 · Qué es un tampón, con palabras normales

**Tampón** (o disolución **reguladora**) = una disolución que **aguanta su pH**: le echas un poco de ácido o de base y el pH **casi no cambia**. La sangre es un tampón (pH 7,4 siempre), y por eso no te mueres si comes algo ácido.

**¿Cómo se consigue?** Teniendo en el vaso, **a la vez**, las dos formas de una pareja (Paso 0 del Tipo A):
- un **ácido débil HA** (que puede **dar** H⁺) y
- su **base conjugada A⁻** (que puede **coger** H⁺).

Por ejemplo, ácido acético (HA) **y** acetato sódico (que en agua da Na⁺ y A⁻). ⚠️ Es como tener **un portero en cada puerta**: si entra ácido (H₃O⁺), el A⁻ se lo come (A⁻ + H₃O⁺ → HA); si entra base (OH⁻), el HA se la come (HA + OH⁻ → A⁻ + H₂O). Lo que echas **desaparece** y el pH casi no se mueve.

**¿De dónde sale la fórmula del pH de un tampón?** De la Ka, despejando. No hay nada nuevo:
1. La Ka del ácido: Ka = [A⁻]·[H₃O⁺] / [HA].
2. Despejo el H₃O⁺: [H₃O⁺] = Ka · [HA] / [A⁻].
3. Le aplico «−log» a los dos lados (para pasar a pH y pKa). Para eso hacen falta **dos reglas de los logaritmos**, que puedes comprobar con la calculadora:<br>**(a) El log de una multiplicación es la suma de los logs:** log (2 · 3) = log 2 + log 3 → 0,778 = 0,301 + 0,477.<br>**(b) Darle la vuelta a un cociente le cambia el signo al log:** log (1/2) = −0,301 = −log (2/1).
4. Con la regla (a) parto el lado derecho en dos trozos: −log [H₃O⁺] = −log Ka − log ([HA]/[A⁻]). El primer trozo es el **pH**, el segundo el **pKa**, y con la regla (b) −log ([HA]/[A⁻]) = **+log ([A⁻]/[HA])**. Junto todo:

$$\text{pH} = pK_a + \log\dfrac{[\text{A}^-]}{[\text{HA}]} = pK_a + \log\dfrac{[\text{base}]}{[\text{ácido}]}$$

Esa es la **ecuación de Henderson-Hasselbalch** (los apellidos de dos señores). **Es la Ka, escrita con logaritmos.** Lo que la hace útil: en un tampón, **[HA] y [A⁻] son prácticamente lo que echo** (ahora verás por qué), así que el pH sale directamente del **cociente** de lo que echo.

**Comprobación con números** (para que veas que es lo mismo): acético, Ka = 1,8·10⁻⁵ (pKa = −log 1,8·10⁻⁵ = 4,745), con [HA] = 0,10 M y [A⁻] = 0,20 M.
- Con el paso 2: [H₃O⁺] = 1,8·10⁻⁵ · 0,10 / 0,20 = 9,0·10⁻⁶ M → pH = −log 9,0·10⁻⁶ = **5,05**.
- Con la fórmula: pH = 4,745 + log (0,20/0,10) = 4,745 + 0,301 = **5,05**. Lo mismo.

**Ejemplo, a mano:** acético (pKa 4,74), 0,10 M de ácido y 0,10 M de acetato → cociente 0,10/0,10 = 1 → log 1 = 0 → **pH = 4,74**. Si pongo el doble de acetato: log 2 = 0,30 → pH = 5,04.

#### Paso 1 · Al mezclar un ácido débil con su base conjugada NO pasa nada

[[IMG img/t10_TB_pelicula.svg 100%]]

El acético y el acetato **no reaccionan entre sí** (los dos son el mismo «equipo», uno con la pelota y otro sin ella): el acetato es justo lo que queda cuando el acético suelta su H⁺. Si los mezclas, simplemente **conviven**. Y eso es un **tampón** (diap. 24): un ácido débil y su base conjugada **a la vez**.

**Imagínatelo:** dos equipos en el mismo vaso, uno que puede **dar** H⁺ (HA) y otro que puede **cogerlos** (A⁻). Cada uno frena al otro. Es **Le Châtelier** (Tema 9): en HA ⇌ H⁺ + A⁻, si ya hay mucho A⁻ en el vaso, la reacción se va hacia la izquierda y el HA casi no se rompe; y al revés, el A⁻ casi no coge H⁺ del agua porque ya hay mucho HA. Por eso **lo que echas es lo que hay**. (Las diapositivas a esto lo llaman **efecto del ion común**, diap. 23: «común» porque el A⁻ lo tienen los dos, el que suelta el HA y el que echo con la sal. En el Paso 6 lo ves con números.)

#### Paso 2 · El pH lo da el cociente: Henderson-Hasselbalch

$$\text{pH} = pK_a + \log\dfrac{[\text{base}]}{[\text{ácido}]}$$

- **Mitad y mitad → pH = pKa.**
- **Doble de base que de ácido** → pH = pKa + log 2 = pKa + 0,30.
- **Diez veces más base** → pH = pKa + 1 (el límite del tampón).

**El truco de los mmol** ⚠️: las dos especies están en el **mismo vaso**, con el **mismo volumen**. Al dividir [base]/[ácido], el volumen se va. Así que puedo poner **mmol** directamente:

$$\text{pH} = pK_a + \log\dfrac{n_{\text{base}}}{n_{\text{ácido}}}$$

**Compruébalo con números:** 60 mL de acético 0,150 M (60 · 0,150 = 9,0 mmol) + 40 mL de acetato 0,610 M (40 · 0,610 = 24,4 mmol). El vaso tiene 60 + 40 = 100 mL.
- Con concentraciones: [base] = 24,4/100 = 0,244 M; [ácido] = 9,0/100 = 0,090 M → 0,244/0,090 = **2,71**.
- Con mmol: 24,4/9,0 = **2,71**. El mismo número: el «/100» de arriba y el de abajo se van.

pH = 4,76 + log 2,71 = 4,76 + 0,43 = **5,19** (P10-15; el enunciado de ese problema da pKa 4,76 en vez de 4,74: usa siempre el que te den). No he tenido que calcular ninguna concentración.

#### Paso 3 · ¿Qué pKa uso? El del par que tengo en el vaso

- **Ácido débil HA / A⁻:** su pKa.
- **Base débil B / BH⁺** (NH₃/NH₄⁺, aminas): el **pKa del ácido conjugado = 14 − pKb** (sale de pKa + pKb = 14, Paso 4 del Tipo A). Ejemplo: NH₃, pKb = 4,74 → pKa del NH₄⁺ = 14 − 4,74 = 9,26. La «base» de la fórmula es B; el «ácido», BH⁺.
- **Poliprótico:** mira **qué dos especies** tienes y usa el pKa **que las une**:

| En el vaso hay | Par | pKa |
|---|---|---|
| H₃PO₄ + H₂PO₄⁻ | 1.er H | pKa1 = 2,15 |
| H₂PO₄⁻ + HPO₄²⁻ | 2.º H | pKa2 = 7,20 |
| HPO₄²⁻ + PO₄³⁻ | 3.er H | pKa3 = 12,38 |

**Ejemplo:** NaH₂PO₄ 0,10 M + Na₂HPO₄ 0,15 M → el par es H₂PO₄⁻/HPO₄²⁻ → pH = 7,21 + log (0,15/0,10) = 7,21 + 0,18 = **7,38** (P10-20; con la Ka2 = 6,2·10⁻⁸ de ese enunciado, pKa2 = −log 6,2·10⁻⁸ = 7,21 en vez de 7,20).

#### Paso 4 · Al revés: quiero un pH, ¿qué cociente necesito?

Despejo el cociente de Henderson-Hasselbalch, paso a paso:
1. Parto de pH = pKa + log (cociente).
2. Paso el pKa al otro lado restando: **pH − pKa = log (cociente)**.
3. Quito el log. El log es «a qué número elevo el 10»: si log (algo) = 0,30, es que algo = 10⁰·³⁰ = 2. En la calculadora es la tecla **10ˣ** (la que «deshace» el log). Así:

$$\dfrac{n_{\text{base}}}{n_{\text{ácido}}} = 10^{\,\text{pH} - pK_a}$$

**Ejemplo:** quiero pH 7,00 con H₂PO₄⁻/HPO₄²⁻ (pKa 7,20) → pH − pKa = 7,00 − 7,20 = −0,20 → HPO₄²⁻/H₂PO₄⁻ = 10⁻⁰·²⁰ = 0,63. Por cada 1 mmol de H₂PO₄⁻, 0,63 de HPO₄²⁻. **Comprobación:** 7,20 + log 0,63 = 7,20 − 0,20 = 7,00 ✓.

#### Paso 5 · Las especies «raras» de un tampón

Si te piden **todas** las especies, el H₃O⁺ del tampón se mete en **las otras K**. ¿Por qué se puede? Porque **todos los equilibrios están en el mismo vaso**: el H₃O⁺ que hay es uno solo, y lo comparten todas las Ka. El pH ya lo sé (Henderson-Hasselbalch), así que en cada Ka solo me queda una incógnita.
- En un tampón H₂PO₄⁻/HPO₄²⁻, el H₃PO₄ sale de la Ka1 y el PO₄³⁻ de la Ka3.
- **Ejemplo** (el del Paso 3, pH 7,4 → [H₃O⁺] = 10⁻⁷·⁴ = 4,0·10⁻⁸ M): Ka1 = [H₂PO₄⁻]·[H₃O⁺] / [H₃PO₄]. El [H₃PO₄] está abajo dividiendo: lo paso arriba multiplicando y la Ka1 baja → [H₃PO₄] = [H₂PO₄⁻]·[H₃O⁺] / Ka1 = 0,10 · 4,0·10⁻⁸ / 7,5·10⁻³ = **5,3·10⁻⁷ M**. Casi nada: a pH 7,4 el fosfórico está casi todo en las dos formas del medio.
- [OH⁻] = 10⁻¹⁴/[H₃O⁺] (Kw, Paso 0 del Tipo A).
- Los cationes salen de escribir cómo se rompen las sales: NaH₂PO₄ → Na⁺ + H₂PO₄⁻ (un Na⁺ por cada una) y Na₂HPO₄ → 2 Na⁺ + HPO₄²⁻ (**dos** Na⁺ por cada una).

#### Paso 6 · Por qué el pH casi no se mueve, y hasta cuándo (diap. 23-30)

[[IMG img/t10_T_tampon.svg 100%]]

**El efecto del ion común (diap. 23):** si al acético le echo acetato, por Le Châtelier el acético **se rompe todavía menos**. Con números (α = la fracción que se rompe = x/c, Tipo A):
- **Acético 0,10 M solo:** x = √(1,8·10⁻⁵ · 0,10) = 1,34·10⁻³ M → α = 1,34·10⁻³ / 0,10 = 0,013 = **1,3 %**.
- **Acético 0,10 M + acetato 0,10 M:** en la Ka = x · [A⁻] / [HA], ahora [A⁻] ≈ 0,10 (el que he echado) y [HA] ≈ 0,10 → Ka = x · 0,10/0,10 = x → x = 1,8·10⁻⁵ M → α = 1,8·10⁻⁵ / 0,10 = **0,018 %**. ¡70 veces menos!

Por eso en el tampón «lo que echo es lo que hay».

**Cómo funciona (diap. 28):** si echo un ácido, se lo come la base conjugada (A⁻ + H₃O⁺ → HA); si echo una base, se la come el ácido (HA + OH⁻ → A⁻). Solo cambia **un poco** el cociente. Lo verás con números en la pregunta que va después del P10-15.

[[IMG img/t10_T_intervalo.svg 100%]]

**Hasta cuándo (diap. 25 y 29):**
- **Intervalo de regulación:** pKa − 1 < pH < pKa + 1 (cociente base/ácido entre 0,1 y 10). **Para elegir el par, el pKa más cercano al pH que quieres** (P10-22).
- **Capacidad reguladora:** **cuánto** ácido o base aguanta. Más concentrado y más «mitad y mitad» = más capacidad (P10-22 b).
- Henderson-Hasselbalch vale con el cociente entre 0,1 y 10 y concentraciones > 100·Ka.

**Los tampones del cuerpo (diap. 30):** el **bicarbonato** en la sangre (CO₂ + H₂O → H₂CO₃ ⇌ HCO₃⁻ + H⁺: el de los P10-10 y P10-27), el **fosfato** dentro de las células (H₂PO₄⁻/HPO₄²⁻, pKa2 = 7,2, perfecto para 7,4: el de los P10-14, P10-17, P10-20), y la **hemoglobina**, los aminoácidos y las proteínas.

**Recuerda en tres líneas:**
1. **Ácido débil + su base conjugada no reaccionan: lo que echo es lo que hay.**
2. **pH = pKa + log(mmol base / mmol ácido)**, con el pKa **del par que tengo**.
3. Si me piden un pH, **despejo el cociente** y lo convierto en volúmenes.

### Antes de los problemas: las herramientas de cálculo

**1. mmol = M × mL.** Ejemplo: 150,0 mL de NaHCO₃ 0,250 M → 37,5 mmol.

**2. Concentración en % (p/v):** gramos por 100 mL. Acetato sódico al 5,00 % = 5,00 g / 100 mL = 50,0 g/L → /82,03 g/mol = **0,610 M**.

**3. Dos incógnitas, dos ecuaciones** (para «qué volúmenes mezclo»; 1 = ácido, 2 = base):
- La del **pH**: los mmol de base entre los de ácido, c₂·V₂ / (c₁·V₁) = 10^(pH − pKa).
- La del **volumen total**: V₁ + V₂ = V.

Cómo se resuelve, paso a paso:
1. Calculo el número de la derecha, 10^(pH − pKa) (Paso 4).
2. De la primera saco V₂ en función de V₁: paso c₁·V₁ arriba multiplicando y c₂ abajo dividiendo → V₂ = (10^(pH − pKa) · c₁ / c₂) · V₁. Todo lo del paréntesis es **un número**; llámalo m. Queda V₂ = m·V₁.
3. Lo meto en la segunda: V₁ + m·V₁ = V. «Saco factor común»: V₁ + m·V₁ es (1 + m)·V₁ (con números: V₁ + 0,5·V₁ = 1,5·V₁).
4. Divido: **V₁ = V / (1 + m)**, y luego **V₂ = V − V₁**.
5. **Comprueba** metiendo los mmol en Henderson-Hasselbalch: tiene que salir el pH que querías.

**4. Presión osmótica de un tampón** (Tema 8): escribo cómo se rompe cada cosa (→ las sales, del todo; ⇌ el ácido débil, que en el tampón casi no se rompe), saco la concentración de **cada especie** y las sumo: c_total. Ojo: Na₂HPO₄ → 2 Na⁺ + HPO₄²⁻ da **dos** Na⁺, y si hay HCl, su Cl⁻ también está. Π = c_total·R·T, R = 0,08206 atm·L/(mol·K), la constante de los gases.

### La historia, momento a momento

1. **Lo que echo.** Dos disoluciones: paso cada una a **mmol** de la especie que importa (el ácido débil y la base conjugada). Si me piden el pH de cada una **por separado**, eso es tipo A (ácido débil, base débil o anfótero).
2. **Lo que reacciona.** **Nada**: son las dos formas del mismo par. Lo único que cambia es el volumen (no me importa para el cociente).
3. **Lo que queda.** Un tampón con n_base y n_ácido → Henderson-Hasselbalch. Si después añaden un fuerte, ese **sí** reacciona entero (tipo C) y vuelvo a aplicar H-H con los mmol nuevos.

**Qué pienso en cada momento:**
- En **lo que echo**: ¿cuál es el ácido y cuál la base? (la que tiene un H más es el ácido).
- En **lo que reacciona**: ¿hay algún fuerte? Si no, nada reacciona.
- En **lo que queda**: ¿qué pKa une a mis dos especies? ¿Está el cociente entre 0,1 y 10?

[[PLAN
disolución 1 + disolución 2 --[① M × mL]--> mmol de ácido y de base --[② no reaccionan]--> tampón --[③ pH = pKa + log (n_base / n_ácido)]--> !pH
pH deseado --[④ 10^(pH − pKa)]--> cociente --[⑤ con V₁ + V₂ = V]--> !volúmenes
]]

##### P10-10 · 3ª convocatoria, 22 de octubre de 2024 (ej. 3) · NaHCO₃ + Na₂CO₃: pH de cada una y de la mezcla

[[SOL 174:462-558]]

[[IMG img/t10_P10-10.svg 100%]]

### Los detalles del enunciado

**Antes de nada: aquí hay TRES vasos distintos.**

El problema pregunta **tres** pH, y cada uno es **un vaso diferente**. Lo que pasa en un vaso **no** pasa en los otros:

| Vaso | Qué tiene | Qué me piden |
|---|---|---|
| **Vaso 1** | solo los 150,0 mL de NaHCO₃ 0,250 M | su pH |
| **Vaso 2** | solo los 100,0 mL de Na₂CO₃ 0,300 M | su pH |
| **Vaso 3** | el vaso 1 y el vaso 2 echados juntos (250,0 mL) | su pH |

Así que lo resuelvo como **tres problemas pequeños, uno detrás de otro**. Míralos en el dibujo de arriba: los dos primeros vasos son los de la izquierda, y el tercero es la mezcla.

**Ojo con el CO₃²⁻, que es lo que lía:** en el vaso 1 va a salir un **poquito** de CO₃²⁻ (2,5·10⁻³ M), que **fabrica** el bicarbonato él solo. En el vaso 2 el CO₃²⁻ lo **echas tú** con el Na₂CO₃ (0,300 M, 120 veces más). Lo vas a ver en las escenas de laboratorio de cada vaso. Son dos cosas distintas en dos vasos distintos: no es que se calcule «otra vez».

**Datos:** NaHCO₃ 0,250 M (150,0 mL) · Na₂CO₃ 0,300 M (100,0 mL) · pKa1 = 6,35 · pKa2 = 10,33 (del H₂CO₃). **Me piden:** el pH de los tres vasos.

**Lo que vamos a hacer:** Vaso 1: el NaHCO₃ se rompe (①) y queda un anfótero: media de los dos pKa (②). Vaso 2: el Na₂CO₃ se rompe (③) y queda una base débil: tabla con la Kb (④). Vaso 3: miro si reaccionan al mezclarlos (⑤), concentraciones en 250 mL (⑥) y Henderson-Hasselbalch con el pKa2 (⑦).

[[PLAN
Vaso 1: NaHCO₃ 0,250 M --[① se rompe entero]--> HCO₃⁻ 0,250 M --[② anfótero: (pKa1 + pKa2)/2]--> !pH 8,34
Vaso 2: Na₂CO₃ 0,300 M --[③ se rompe entero]--> CO₃²⁻ 0,300 M --[④ base: tabla con Kb = Kw/Ka2]--> !pH 11,90
Vaso 3: 37,5 mmol HCO₃⁻ + 30,0 mmol CO₃²⁻ --[⑤ no reaccionan · ⑥ ÷ 250 mL]--> 0,150 M y 0,120 M --[⑦ H-H con pKa2]--> !pH 10,23
]]

#### 🧪 Vaso 1 · Solo el NaHCO₃

**Primero, míralo en el laboratorio.** A la izquierda, lo que haces con las manos (el bote, la botella, el pH-metro); en el centro, el vaso dibujado en grande con todo lo que hay dentro, y debajo sus datos.

[[IMG img/t10_P10-10_L1.svg 100%]]

[[IMG img/t10_P10-10_L2.svg 100%]]

Ahora lo mismo con números: ① es la escena 1 y ② es la escena 2.

**① Qué hay en el vaso.** El NaHCO₃ es una **sal**: en cuanto toca el agua se rompe entera (→) en sus dos iones:

**Reacción** NaHCO₃ → Na⁺ + HCO₃⁻

Así que en el vaso hay 0,250 M de Na⁺ (que no hace nada, Paso 4 del Tipo A) y **0,250 M de HCO₃⁻**.

**② El HCO₃⁻ es un anfótero.** Está **en medio** de la fila del carbónico: H₂CO₃ —(Ka1)→ HCO₃⁻ —(Ka2)→ CO₃²⁻. Puede soltar su H (y hacerse CO₃²⁻) o coger uno (y hacerse H₂CO₃). Es el mismo caso que el P10-2.

**La forma más corta (la del examen): la media de los dos pKa.** Unos HCO₃⁻ dan su H (eso baja el pH) y otros cogen uno (eso lo sube). Se compensan, y el pH se queda **justo a mitad de camino** entre los dos pKa. Es la fórmula de la diapositiva, y el profesor llega a ella al final del Ejercicio 10.5:

$$\text{pH} = \dfrac{\text{p}K_{a1} + \text{p}K_{a2}}{2} = \dfrac{6{,}35 + 10{,}33}{2} = 8{,}34$$

Por el camino se forma un **poquito** de CO₃²⁻ y de H₂CO₃: 0,0025 M de cada uno (es lo que ves en la escena 2). La cuenta está en el recuadro de abajo.

**🔎 Solo si quieres ver de dónde sale la media** (el método completo del profesor, Ejercicio 10.5). En el examen no hace falta: con la línea de arriba basta.

Las Ka (Ka = 10 elevado a menos el pKa): Ka1 = 10⁻⁶·³⁵ = 4,47·10⁻⁷ · Ka2 = 10⁻¹⁰·³³ = 4,68·10⁻¹¹.

| Qué pasa en el vaso | Reacción | K |
|---|---|---|
| unos HCO₃⁻ dan su H al agua | HCO₃⁻ + H₂O ⇌ CO₃²⁻ + H₃O⁺ | Ka2 |
| otros HCO₃⁻ le quitan un H al agua | HCO₃⁻ + H₂O ⇌ H₂CO₃ + OH⁻ | Kb = Kw/Ka1 |
| el H₃O⁺ y el OH⁻ se encuentran y se hacen agua | H₃O⁺ + OH⁻ ⇌ H₂O + H₂O | 1/Kw |
| **sumadas** (se tachan H₂O, H₃O⁺ y OH⁻; en el P10-2 está explicado por qué) | **2 HCO₃⁻ ⇌ H₂CO₃ + CO₃²⁻** | **Ka2/Ka1** |

$$K = \dfrac{K_{a2}}{K_{a1}} = \dfrac{4{,}68\cdot 10^{-11}}{4{,}47\cdot 10^{-7}} = 1{,}05\cdot 10^{-4}$$

| | 2 HCO₃⁻ | H₂CO₃ | CO₃²⁻ |
|---|---|---|---|
| Inicio (M) | 0,250 | 0 | 0 |
| Cambio | −2x | +x | +x |
| **Equilibrio** | **0,250 − 2x** | **x** | **x** |

$$1{,}05\cdot 10^{-4} = \dfrac{x^2}{(0{,}250 - 2x)^2} \;\Rightarrow\; \text{raíz a los dos lados:}\; 0{,}0102 = \dfrac{x}{0{,}250 - 2x}$$

Paso el (0,250 − 2x) multiplicando y reparto: 0,0102·0,250 − 0,0102·2x = x → 2,56·10⁻³ − 0,0205x = x. Junto las x (sumo 0,0205x a los dos lados): 2,56·10⁻³ = 1,0205x → **x = 2,51·10⁻³ M**.

**Lo que hay en el vaso 1 al final:** [HCO₃⁻] = 0,250 − 2x = 0,245 M · [H₂CO₃] = x = 2,51·10⁻³ M · **[CO₃²⁻] = x = 2,51·10⁻³ M** (el poquito que fabrica el bicarbonato él solo; casi todo sigue siendo HCO₃⁻).

**El pH:** el H₃O⁺ lo saco de la Ka1, que ya tiene todo menos él. Ka1 = [HCO₃⁻]·[H₃O⁺]/[H₂CO₃] → paso el [H₂CO₃] multiplicando y el [HCO₃⁻] dividiendo:

$$[\text{H}_3\text{O}^+] = \dfrac{K_{a1}\cdot[\text{H}_2\text{CO}_3]}{[\text{HCO}_3^-]} = \dfrac{4{,}47\cdot 10^{-7}\cdot 2{,}51\cdot 10^{-3}}{0{,}245} = 4{,}57\cdot 10^{-9}\ \text{M} \;\Rightarrow\; \text{pH} = -\log(4{,}57\cdot 10^{-9}) = 8{,}34$$

Sale lo mismo que con la media: **pH = 8,34** ✔.

#### 🧪 Vaso 2 · Solo el Na₂CO₃ (otro vaso, empiezo de cero)

**Primero, en el laboratorio.** Es otro vaso, que no tiene nada que ver con el vaso 1.

[[IMG img/t10_P10-10_L3.svg 100%]]

[[IMG img/t10_P10-10_L4.svg 100%]]

Ahora con números: ③ es la escena 3 y ④ es la escena 4.

**③ Qué hay en el vaso.** El Na₂CO₃ también es una **sal**: se rompe entera, y como lleva **dos** Na, suelta dos Na⁺ por cada CO₃²⁻:

**Reacción** Na₂CO₃ → 2 Na⁺ + CO₃²⁻

En el vaso: 0,600 M de Na⁺ (no hace nada) y **0,300 M de CO₃²⁻**. Este CO₃²⁻ **lo he echado yo**: no tiene nada que ver con el poquito del vaso 1.

**④ El CO₃²⁻ es una base.** Ya ha perdido sus dos H: está **en la punta** de la fila (H₂CO₃ → HCO₃⁻ → CO₃²⁻). Solo puede hacer una cosa: **coger** un H del agua, y al hacerlo suelta OH⁻ (por eso el vaso será básico):

**Reacción** CO₃²⁻ + H₂O ⇌ HCO₃⁻ + OH⁻

**Su Kb** (la regla del P10-2: la Kb sale de la Ka de lo que se forma al coger el H). Al coger el H se forma HCO₃⁻, y la Ka del HCO₃⁻ (soltar su H) es la **Ka2**:

$$K_b = \dfrac{K_w}{K_{a2}} = \dfrac{10^{-14}}{4{,}68\cdot 10^{-11}} = 2{,}14\cdot 10^{-4}$$

(¿Y el HCO₃⁻ que se forma? ¿No hace de anfótero como en el vaso 1? Lo compruebo con números justo después de sacar el pH.)

La tabla, como el profesor (Ejercicio 10.3, que es este mismo caso con el CN⁻):

| | CO₃²⁻ | HCO₃⁻ | OH⁻ |
|---|---|---|---|
| Inicio (M) | 0,300 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,300 − x** | **x** | **x** |

$$K_b = \dfrac{[\text{HCO}_3^-]\cdot[\text{OH}^-]}{[\text{CO}_3^{2-}]} = \dfrac{x\cdot x}{0{,}300 - x} = 2{,}14\cdot 10^{-4}$$

**¿Puedo quitar la x de «0,300 − x»?** Casi: 100·Kb = 0,0214 es menor que 0,300, pero solo unas 14 veces. Para no equivocarme, no la quito. Paso el (0,300 − x) multiplicando: x² = 2,14·10⁻⁴·0,300 − 2,14·10⁻⁴·x, y lo paso todo a un lado: x² + 2,14·10⁻⁴·x − 6,42·10⁻⁵ = 0. Es de 2.º grado; con la fórmula (me quedo con el +, porque con el − la x saldría negativa):

$$x = \dfrac{-2{,}14\cdot10^{-4} + \sqrt{(2{,}14\cdot10^{-4})^2 + 4\cdot 6{,}42\cdot10^{-5}}}{2} = 7{,}90\cdot 10^{-3}\ \text{M} = [\text{OH}^-]$$

(Si hubiera quitado la x: x = √(2,14·10⁻⁴·0,300) = 8,01·10⁻³, casi lo mismo: por eso decía «casi».)

**El pH:** aquí la x es el **OH⁻**, así que primero el pOH y luego pH = 14 − pOH:

$$\text{pOH} = -\log(7{,}90\cdot 10^{-3}) = 2{,}10 \qquad \text{pH} = 14 - 2{,}10 = 11{,}90$$

**¿Y el HCO₃⁻ que se forma aquí? ¿Por qué no hace de anfótero como en el vaso 1?**

**Sí que lo hace.** Un HCO₃⁻ es igual en cualquier vaso: siempre puede dar su H o coger otro. Lo que cambia es **cuánto hay** y **quién manda**:

| | Vaso 1 | Vaso 2 |
|---|---|---|
| ¿Qué echo yo? | HCO₃⁻ 0,250 M | CO₃²⁻ 0,300 M |
| ¿Quién manda? | el HCO₃⁻ (es lo único que hay) | el CO₃²⁻ |
| ¿Cuánto HCO₃⁻ hay? | 0,245 M (casi todo lo que eché) | 0,0079 M (el poco que fabrica el CO₃²⁻) |
| ¿Qué tiene alrededor? | otros HCO₃⁻ | mucho CO₃²⁻ (0,292 M) y OH⁻ (0,0079 M) |

[[IMG img/t10_P10-10_comp.svg 100%]]

En el vaso 1, el HCO₃⁻ es lo único que hay, así que su «dar y coger» es **lo que decide** el pH. En el vaso 2 es un producto pequeño, y el pH lo decide el CO₃²⁻ (la tabla de arriba). Lo compruebo con números, usando lo que ha salido de la tabla: [HCO₃⁻] = [OH⁻] = x = 7,90·10⁻³ M y [CO₃²⁻] = 0,300 − 0,0079 = 0,292 M.

1. **¿Coge otro H?** La reacción es HCO₃⁻ + H₂O ⇌ H₂CO₃ + OH⁻, con Kb = Kw/Ka1 = 10⁻¹⁴ / 4,47·10⁻⁷ = 2,24·10⁻⁸. Escribo Kb = [H₂CO₃]·[OH⁻] / [HCO₃⁻] y despejo el [H₂CO₃]: paso el [HCO₃⁻] multiplicando y el [OH⁻] dividiendo.

$$[\text{H}_2\text{CO}_3] = \dfrac{K_b\cdot[\text{HCO}_3^-]}{[\text{OH}^-]} = \dfrac{2{,}24\cdot 10^{-8}\cdot 7{,}90\cdot 10^{-3}}{7{,}90\cdot 10^{-3}} = 2{,}24\cdot 10^{-8}\ \text{M}$$

Sale **350.000 veces menos** que el OH⁻ que ya hay (7,90·10⁻³ / 2,24·10⁻⁸ ≈ 350.000): no cambia el pH. ¿Por qué tan poco? Por dos cosas: su Kb es pequeñísima, y en el vaso ya hay mucho OH⁻, que empuja esta reacción hacia atrás (Le Châtelier).

2. **¿Da su H?** La reacción es HCO₃⁻ + H₂O ⇌ CO₃²⁻ + H₃O⁺, con Ka2. Despejo igual: [H₃O⁺] = Ka2·[HCO₃⁻] / [CO₃²⁻] = 4,68·10⁻¹¹ · 7,90·10⁻³ / 0,292 = **1,27·10⁻¹² M**. Es justo el H₃O⁺ de pH 11,90 (10⁻¹¹·⁹⁰ = 1,26·10⁻¹²) ✔: no añade nada nuevo. Además, dar su H es volver a ser CO₃²⁻, que es la reacción de la tabla hacia atrás, y eso el ⇌ de la tabla ya lo cuenta.

3. **El equilibrio del anfótero también se cumple aquí:**

$$\dfrac{[\text{H}_2\text{CO}_3]\cdot[\text{CO}_3^{2-}]}{[\text{HCO}_3^-]^2} = \dfrac{2{,}24\cdot 10^{-8}\cdot 0{,}292}{(7{,}90\cdot 10^{-3})^2} = 1{,}05\cdot 10^{-4} = \dfrac{K_{a2}}{K_{a1}}\ ✔$$

La K es la misma que en el vaso 1. Lo que cambia es lo que sale: aquí el H₂CO₃ es 2,24·10⁻⁸ M, y en el vaso 1 era 0,0025 M, porque aquí hay muy poco HCO₃⁻ y mucho CO₃²⁻ empujando hacia atrás.

**La regla** (la misma que en el P10-4): mira **qué echas tú**.
- Si echas **el del medio** (HCO₃⁻), es un anfótero: vaso 1.
- Si echas **el de la punta** (CO₃²⁻), es una base. El HCO₃⁻ que se forma es un «céntimo» para el pH: vaso 2.

#### 🧪 Vaso 3 · Echo los dos vasos juntos

**Primero, en el laboratorio.**

[[IMG img/t10_P10-10_L5.svg 100%]]

[[IMG img/t10_P10-10_L6.svg 100%]]

Ahora con números: ⑤ y ⑥ son la escena 5, y ⑦ es la escena 6.

**⑤ Momento a momento: ¿reaccionan al juntarlos?** Ahora en el mismo vaso hay HCO₃⁻ (del vaso 1) y CO₃²⁻ (del vaso 2). Lo único que podrían hacer es pasarse un H: el CO₃²⁻ le quita el H a un HCO₃⁻:

**Reacción** HCO₃⁻ + CO₃²⁻ ⇌ CO₃²⁻ + HCO₃⁻

¡Fíjate: **sale lo mismo que entra**! El que tenía el H lo pierde y el que no lo tenía lo gana, pero al final sigue habiendo un HCO₃⁻ y un CO₃²⁻. **No cambia nada.** Así que los moles se quedan como estaban:

- HCO₃⁻: los del vaso 1 → 150,0 mL · 0,250 M = **37,5 mmol**
- CO₃²⁻: los del vaso 2 → 100,0 mL · 0,300 M = **30,0 mmol**

(Los poquitos del vaso 1 (2,5·10⁻³ M de CO₃²⁻ y de H₂CO₃) son un «céntimo» al lado de esto: no cuentan.)

**⑥ Concentraciones en el vaso 3.** Ahora todo está en 150,0 + 100,0 = 250,0 mL:

$$[\text{HCO}_3^-]_0 = \dfrac{37{,}5\ \text{mmol}}{250{,}0\ \text{mL}} = 0{,}150\ \text{M} \qquad [\text{CO}_3^{2-}]_0 = \dfrac{30{,}0\ \text{mmol}}{250{,}0\ \text{mL}} = 0{,}120\ \text{M}$$

**⑦ El pH, directo con Henderson-Hasselbalch**, como hace el profesor con los tampones (Ejercicios 10.7 y 10.8).

**¿Por qué aquí sí puedo usarla?** Tengo **mucho** de un ácido débil (HCO₃⁻, 0,150 M) y **mucho** de su pareja sin H (CO₃²⁻, 0,120 M) a la vez: es un **tampón** (Paso 0 del Tipo B). Cada uno frena al otro (Paso 1 del Tipo B), así que casi no se mueven: **lo que echo es lo que hay**. El profesor lo dice así en el 10.6: «las concentraciones son elevadas, podemos considerar [ ] = [ ]₀».

**¿Qué pKa?** El de la pareja que tengo en el vaso (Paso 3 del Tipo B). El HCO₃⁻ y el CO₃²⁻ se diferencian en el **2.º H** del carbónico (HCO₃⁻ → CO₃²⁻), así que es el **pKa2 = 10,33**. Arriba va la base (CO₃²⁻, la que no tiene el H) y abajo el ácido (HCO₃⁻):

$$\text{pH} = \text{p}K_{a2} + \log\dfrac{[\text{CO}_3^{2-}]}{[\text{HCO}_3^-]} = 10{,}33 + \log\dfrac{0{,}120}{0{,}150} = 10{,}33 + \log 0{,}8 = 10{,}33 - 0{,}10 = 10{,}23$$

**Atajo:** como las dos están en los mismos 250 mL, el volumen se va y puedes poner directamente los mmol: log(30,0/37,5) = log 0,8, lo mismo. Así te ahorras el paso ⑥.

**¿Por qué NO la he usado en los vasos 1 y 2?** Henderson-Hasselbalch necesita las **dos** formas de la pareja en cantidad. En el vaso 1 solo eché HCO₃⁻ (no hay CO₃²⁻ al principio) y en el vaso 2 solo eché CO₃²⁻ (no hay HCO₃⁻). Si la pones, uno de los dos sería 0 y log(0/…) o log(…/0) no existe. Por eso allí van el anfótero y la tabla de la base. Henderson-Hasselbalch es **solo para el vaso 3**, donde hay de las dos.

**¿De dónde sale la fórmula?** (solo para que veas que no es magia, Paso 2 del Tipo B). Es la Ka2 despejada, como la escribe el profesor en el 10.6: [H₃O⁺] = Ka2·[HCO₃⁻]/[CO₃²⁻] = 4,68·10⁻¹¹ · 0,150 / 0,120 = 5,85·10⁻¹¹ M → pH = −log(5,85·10⁻¹¹) = 10,23 ✔. Sale lo mismo: Henderson-Hasselbalch es esta misma cuenta con el −log ya hecho.

**¿Tiene sentido?** Sí: hay algo más de ácido (HCO₃⁻, 37,5) que de base (CO₃²⁻, 30,0), así que el pH queda un poco por debajo del pKa2 (10,33).

RESULTADO: **vaso 1 (NaHCO₃): pH 8,34 · vaso 2 (Na₂CO₃): pH 11,90 · vaso 3 (mezcla): pH 10,23**

**Lo que tienes que llevarte:**
- **Tres vasos, tres problemas:** HCO₃⁻ solo = anfótero (pH 8,34); CO₃²⁻ solo = base con Kb = Kw/Ka2 (pH 11,90); juntos = tampón con Ka2 (pH 10,23).
- El CO₃²⁻ del vaso 1 es el **poquito que fabrica** el bicarbonato; el del vaso 2 es el que **echas tú**. No se mezclan las cuentas de un vaso con las de otro.
- Antes de usar un pKa, pregúntate **qué par** tienes en el vaso.

<div class="preg-aviso">🎓 <b>Pregunta de teoría de examen</b> · sale de lo que acabas de hacer</div>

##### T10-6.8 · Primera convocatoria, 5 de febrero de 2018 (ej. 1b) · El NaHCO₃: ¿tiene capacidad reguladora?

[[SOL|Pregunta del examen| 90:541-580]]

[[IMG img/t10_Q_hco3.svg 100%]]

**Lo que te preguntan:** el NaHCO₃ tiene pH = (pKa1 + pKa2)/2 sea cual sea su concentración. ¿Tiene capacidad reguladora?

**Usa los números del P10-10 que acabas de hacer:**
1. **NaHCO₃ solo** (37,5 mmol, pH 8,34) + **1 mmol de HCl.** El HCl se lo come el bicarbonato: HCO₃⁻ + H₃O⁺ → H₂CO₃ + H₂O. Quedan 37,5 − 1 = 36,5 mmol de HCO₃⁻ (la base) y 1 mmol de H₂CO₃ (el ácido). Ese par es el del **1.er H** → pKa1: pH = 6,35 + log (36,5/1) = 6,35 + 1,56 = **7,91**. **Baja 0,43.**
2. **La mezcla del P10-10** (37,5 HCO₃⁻ + 30,0 CO₃²⁻, pH 10,23) + **1 mmol de HCl.** Ahora se lo come el carbonato: CO₃²⁻ + H₃O⁺ → HCO₃⁻ + H₂O. Quedan 30,0 − 1 = 29,0 de CO₃²⁻ y 37,5 + 1 = 38,5 de HCO₃⁻: pH = 10,33 + log (29,0/38,5) = 10,33 − 0,12 = **10,21**. **Baja 0,02.**

**Respuesta: sí, algo, pero poca.** El HCO₃⁻ neutraliza ácidos (HCO₃⁻ + H₃O⁺ → H₂CO₃) y bases (HCO₃⁻ + OH⁻ → CO₃²⁻), pero al principio no hay H₂CO₃ ni CO₃²⁻: la primera gota cambia mucho el cociente. Y 8,3 está a 2 unidades de los dos pKa (6,35 y 10,33): fuera del intervalo pKa ± 1. Que el pH no dependa de la concentración **solo dice dónde está**, no cuánto aguanta. ⚠️ (Razonado por mí; el PDF no la trae.)

##### P10-11 · Segunda convocatoria, 5 de julio de 2024 (ej. 3) · Prácticas: el mismo tampón fosfato por dos caminos

[[SOL 172:520-749 173:71-113]]

[[IMG img/t10_P10-11.svg 100%]]

### Los detalles del enunciado

- **«tres botellas de 1 L: (A) NaH₂PO₄ 0,550 M, (B) Na₂HPO₄ 0,350 M y HCl 2,0 M»**: dos sales del fosfórico y un ácido fuerte.
- **«formen 500 mL… mezclando 100 mL de (A) con 200 mL de (B) y llevándolo hasta 500 mL con agua»**: es lo que hace el **grupo 1**.
- **«al resto de la clase… el mismo pH y la misma concentración de tampón partiendo de (A) o (B) y añadiendo HCl 2,0 M y agua»**: es el **grupo 2**. Tengo que decidir si usar A o B y calcular cuántos mL de cada cosa.
- **«¿Tienen la misma presión osmótica… a 25 °C?»**: hay que contar **todo** lo que hay disuelto en cada vaso, también los Na⁺ y los Cl⁻.
- **«pKa1 = 2,15; pKa2 = 7,20; pKa3 = 12,38»**: los tres H del H₃PO₄. La fila es H₃PO₄ →(1.º H) H₂PO₄⁻ →(2.º H) HPO₄²⁻ →(3.er H) PO₄³⁻.

**Datos:** A 0,550 M · B 0,350 M · HCl 2,0 M · pKa1 = 2,15 · pKa2 = 7,20 · pKa3 = 12,38 · T = 25 °C · V = 500 mL. **Me piden:** el pH y la concentración de tampón del grupo 1, los volúmenes del grupo 2 y comparar las dos Π.

**Antes de nada: son DOS vasos distintos.** Los dos grupos acaban con el mismo pH, pero cada uno llega por un camino diferente:

| | Grupo 1 | Grupo 2 |
|---|---|---|
| ¿Qué echa? | A + B + agua | B + HCl + agua |
| ¿Qué tengo que calcular? | el pH, la concentración y la Π | cuántos mL de B y de HCl, y la Π |

**Lo que vamos a hacer:** Grupo 1: los mmol de cada botella (①), si reaccionan (②), el pH (③), la concentración de tampón (④) y la Π (⑤). Grupo 2: si uso A o B (⑥), cuánto B (⑦), qué hace el HCl (⑧), cuánto HCl (⑨), cuánta agua (⑩), la Π (⑪) y por qué sale distinta (⑫).

[[PLAN
Grupo 1: 100 mL A + 200 mL B --[① mL × M]--> 55 mmol H₂PO₄⁻ + 70 mmol HPO₄²⁻ --[③ H-H con pKa2]--> !pH 7,30 --[④ ÷ 500 mL]--> !0,250 M
Grupo 1: todo lo disuelto (320 mmol) --[⑤ ÷ 500 mL × R·T]--> !Π₁ = 15,7 atm
Grupo 2: 0,250 M × 500 mL --[⑦ 125 mmol ÷ 0,350 M]--> !357 mL de B --[⑨ H-H: n = 55,3 mmol ÷ 2,0 M]--> !27,7 mL de HCl
Grupo 2: todo lo disuelto (430 mmol) --[⑪ ÷ 500 mL × R·T]--> !Π₂ = 21,1 atm (prof. 21,0)
]]

#### 🧪 Grupo 1 · A + B + agua

**Primero, míralo en el laboratorio.**

[[IMG img/t10_P10-11_L1.svg 100%]]

**① Cuánto echo de cada botella (en mmol).** mL × M = mmol (Paso 1 de «Antes de los problemas»). Las dos son sales, así que se rompen enteras (→):

**Reacción** NaH₂PO₄ → Na⁺ + H₂PO₄⁻

A: 100 mL · 0,550 M = **55,0 mmol** de NaH₂PO₄. Da 55,0 mmol de Na⁺ y **55,0 mmol de H₂PO₄⁻**.

**Reacción** Na₂HPO₄ → 2 Na⁺ + HPO₄²⁻

B: 200 mL · 0,350 M = **70,0 mmol** de Na₂HPO₄. Como lleva **dos** Na, da 2 · 70,0 = 140 mmol de Na⁺ y **70,0 mmol de HPO₄²⁻**.

Na⁺ en total: 55,0 + 140 = **195 mmol**. El Na⁺ no hace nada (Paso 4 del Tipo A), pero lo apunto porque luego cuenta en la Π.

**② ¿Reaccionan entre ellos?** Mira la fila del fosfórico: H₃PO₄ → **H₂PO₄⁻ → HPO₄²⁻** → PO₄³⁻. El H₂PO₄⁻ y el HPO₄²⁻ están uno al lado del otro: se diferencian en **un** H, el 2.º. Son la misma pareja, así que **no reaccionan** (Paso 1 del Tipo B). Tengo mucho de los dos a la vez, y eso es un **tampón**.

**③ El pH, con Henderson-Hasselbalch directo** (como el profesor en el 10.7). La pareja es la del **2.º H**, así que va el **pKa2 = 7,20** (Paso 3 del Tipo B). Arriba va la que no tiene ese H (HPO₄²⁻) y abajo la que lo tiene (H₂PO₄⁻). Como los dos están en el mismo vaso, puedo poner los mmol directamente:

$$\text{pH} = \text{p}K_{a2} + \log\dfrac{n(\text{HPO}_4^{2-})}{n(\text{H}_2\text{PO}_4^-)} = 7{,}20 + \log\dfrac{70{,}0}{55{,}0} = 7{,}20 + \log 1{,}273 = 7{,}20 + 0{,}105 = 7{,}30$$

Con la calculadora: 70,0 ÷ 55,0 = 1,273, y log 1,273 = 0,105. **¿Tiene sentido?** Hay algo más de HPO₄²⁻ que de H₂PO₄⁻, así que el pH queda un poco por encima de 7,20 ✔.

**④ La concentración de tampón.** Es todo el fosfato junto (H₂PO₄⁻ + HPO₄²⁻) dividido entre el volumen final, 500 mL:

$$c_{\text{tampón}} = \dfrac{55{,}0 + 70{,}0}{500\ \text{mL}} = \dfrac{125\ \text{mmol}}{500\ \text{mL}} = 0{,}250\ \text{M}$$

Por separado: [H₂PO₄⁻] = 55,0/500 = 0,110 M y [HPO₄²⁻] = 70,0/500 = 0,140 M.

**⑤ La presión osmótica del grupo 1.** La fórmula es Π = c_total · R · T, con R = 0,08206 atm·L/(mol·K) (la constante de los gases) y T en kelvin: 25 + 273,15 = 298,15 K. La c_total es **la suma de todo lo que hay disuelto**, cada especie por separado (lo vimos en el Tema 8):

| Especie | De dónde viene | mmol |
|---|---|---|
| Na⁺ | 55,0 de A + 140 de B | 195 |
| H₂PO₄⁻ | de A | 55,0 |
| HPO₄²⁻ | de B | 70,0 |
| **Total** | | **320** |

(El H₃O⁺ del pH 7,30 es 5·10⁻⁸ M, que no es nada al lado de esto. ⚠️ Tampoco cuento lo poquito que se mueve el equilibrio: el profesor tampoco lo hace.)

$$c_{\text{total}} = \dfrac{320\ \text{mmol}}{500\ \text{mL}} = 0{,}640\ \text{M}$$

$$\Pi_1 = 0{,}640 \cdot 0{,}08206 \cdot 298{,}15 = 0{,}640 \cdot 24{,}47 = 15{,}7\ \text{atm}$$

#### 🧪 Grupo 2 · B + HCl + agua (otro vaso, empiezo de cero)

Me piden llegar **al mismo pH (7,30)** y **a la misma concentración de tampón (0,250 M)**, en 500 mL, usando A o B, más HCl y agua.

**⑥ ¿Uso A o B?** El HCl es un ácido: lo que hace es **bajar** el pH. Así que tengo que empezar con algo cuyo pH esté **por encima** de 7,30:
- **A solo** (H₂PO₄⁻, anfótero entre el 1.º y el 2.º H): pH = (2,15 + 7,20)/2 = **4,67**. Ya está por debajo de 7,30, y si le echo ácido baja todavía más. **No sirve.**
- **B solo** (HPO₄²⁻, anfótero entre el 2.º y el 3.er H): pH = (7,20 + 12,38)/2 = **9,79**. Está por encima, y con HCl puedo bajarlo hasta 7,30. **Sirve.**

Hay otra forma de verlo: al HPO₄²⁻ le falta el H para ser H₂PO₄⁻. El HCl le da ese H y **fabrica la pareja** que falta para tener el tampón.

[[IMG img/t10_P10-11_L2.svg 100%]]

**⑦ ¿Cuánto B?** La misma concentración de tampón quiere decir el mismo fosfato total: 0,250 M en 500 mL.

$$n_{\text{fosfato}} = 0{,}250\ \text{M} \cdot 500\ \text{mL} = 125\ \text{mmol}$$

El HCl **no crea ni destruye fosfato**: solo le pone un H (un HPO₄²⁻ se convierte en un H₂PO₄⁻, y sigue siendo un fosfato). Así que **todo** el fosfato tiene que venir de B: 125 mmol de Na₂HPO₄.

$$V_B = \dfrac{125\ \text{mmol}}{0{,}350\ \text{M}} = 357\ \text{mL}$$

[[IMG img/t10_P10-11_L3.svg 100%]]

**⑧ Qué hace el HCl.** El HCl es fuerte, así que se rompe entero:

**Reacción** HCl + H₂O → H₃O⁺ + Cl⁻

El H₃O⁺ le da su H a un HPO₄²⁻. Como el H₃O⁺ viene de un ácido **fuerte**, el HPO₄²⁻ se lo come **entero**: la reacción va del todo (→), no se queda a medias. Esto lo verás a fondo en el Tipo C:

**Reacción** HPO₄²⁻ + H₃O⁺ → H₂PO₄⁻ + H₂O

Llamo **n** a los mmol de HCl que echo. Hago una tabla en mmol con lo que hay antes, lo que reacciona y lo que queda después:

| | HPO₄²⁻ | H₃O⁺ | H₂PO₄⁻ |
|---|---|---|---|
| Antes (mmol) | 125 | n | 0 |
| Reacciona | −n | −n | +n |
| **Después** | **125 − n** | **0** | **n** |

O sea: **cada mmol de HCl fabrica un mmol de H₂PO₄⁻**, y el HPO₄²⁻ que queda es 125 − n. El Cl⁻ no hace nada y se queda en el vaso (n mmol).

**⑨ ¿Cuánto HCl para que el pH sea 7,30?** Pongo lo que queda después en Henderson-Hasselbalch (la pareja sigue siendo la del 2.º H: pKa2):

$$7{,}30 = 7{,}20 + \log\dfrac{125 - n}{n}$$

La despejo paso a paso:
1. Resto 7,20 a los dos lados: 7,30 − 7,20 = **0,10** = log((125 − n)/n).
2. Quito el log: pongo «10 elevado a» a los dos lados. (125 − n)/n = 10⁰·¹⁰ = **1,259**. Es decir, por cada 1 mmol de H₂PO₄⁻ tiene que haber 1,259 de HPO₄²⁻.
3. Paso la n que divide al otro lado multiplicando: 125 − n = 1,259 · n.
4. Sumo n a los dos lados para juntar las n: 125 = 1,259·n + 1·n = **2,259 · n**.
5. Divido entre 2,259: n = 125 ÷ 2,259 = **55,3 mmol**.

**Compruebo:** HPO₄²⁻ = 125 − 55,3 = 69,7 mmol. 69,7 ÷ 55,3 = 1,260, y 7,20 + log 1,260 = 7,20 + 0,10 = 7,30 ✔.

$$V_{\text{HCl}} = \dfrac{55{,}3\ \text{mmol}}{2{,}0\ \text{M}} = 27{,}7\ \text{mL}$$

**¿Por qué 55,3 y no 55,0 como en el grupo 1?** Si copias la proporción exacta del grupo 1 (55,0 de H₂PO₄⁻ y 70,0 de HPO₄²⁻) sale n = 55,0 mmol y 27,5 mL. El profesor parte del pH ya redondeado a 7,30, y por eso le sale 55,3. La diferencia es solo de redondeo; en el examen pon la del profesor: **27,7 mL**.

**⑩ El agua.** Hay que llegar a 500 mL. ⚠️ Suponiendo que los volúmenes se suman:

$$V_{\text{agua}} = 500 - 357 - 27{,}7 = 115\ \text{mL}$$

En la práctica se hace así: echas los 357 mL de B y los 27,7 mL de HCl en un matraz de 500 mL, y completas con agua hasta la marca.

[[IMG img/t10_P10-11_L4.svg 100%]]

**⑪ La presión osmótica del grupo 2.** Hago lo mismo que en ⑤: cuento todo lo disuelto. Cada especie sale de su reacción:

| Especie | De dónde viene | mmol |
|---|---|---|
| Na⁺ | Na₂HPO₄ → 2 Na⁺ + HPO₄²⁻: 2 · 125 | 250 |
| Cl⁻ | HCl → H₃O⁺ + Cl⁻ (el H₃O⁺ se gastó en ⑧) | 55,3 |
| H₂PO₄⁻ | lo que fabricó el HCl | 55,3 |
| HPO₄²⁻ | 125 − 55,3 | 69,7 |
| **Total** | | **430,3** |

$$c_{\text{total}} = \dfrac{430{,}3\ \text{mmol}}{500\ \text{mL}} = 0{,}861\ \text{M}$$

$$\Pi_2 = 0{,}861 \cdot 0{,}08206 \cdot 298{,}15 = 0{,}861 \cdot 24{,}47 = 21{,}1\ \text{atm}$$

(El profesor pone 21,0 atm. Con 55,0 mmol exactos, el total es 430 mmol → 0,860 M → 21,0 atm. Es otra vez el redondeo.)

[[IMG img/t10_P10-11_pi.svg 100%]]

**⑫ ¿Por qué sale más en el grupo 2?** Resto los dos totales: 430 − 320 = **110 mmol de más**. Ahora míralos:
- **Na⁺:** en el grupo 2 hay 250 − 195 = **55 de más**. B trae 2 Na⁺ por cada fosfato, y A solo 1.
- **Cl⁻:** hay **55 de más**, que en el grupo 1 no había.

55 Na⁺ + 55 Cl⁻ es justo **el NaCl que se forma**: por cada H₂PO₄⁻ que fabrica el HCl, queda un Na⁺ y un Cl⁻ sueltos en el agua. Es lo que dice el profesor: «es mayor porque por cada molécula de H₂PO₄⁻ que se forma, también se forma una de NaCl».

**Lo que añade el profesor:** ¿y si se usa la botella entera de B (1 L)? Son 1000 mL · 0,350 M = 350 mmol de fosfato, que es 350 ÷ 125 = **2,8 veces** lo de antes. Todo se multiplica por 2,8:
- HCl: 2,8 · 55,3 = 154,9 mmol, que con 2,0 M son 154,9 ÷ 2,0 = **77,5 mL**.
- Volumen final: 2,8 · 500 = 1400 mL = **1,4 L**.

Las concentraciones salen las mismas: 0,11 M de H₂PO₄⁻ y 0,14 M de HPO₄²⁻.

RESULTADO: **Grupo 1: pH = 7,30 y 0,250 M de tampón · Grupo 2: 357 mL de B + 27,7 mL de HCl 2,0 M + agua hasta 500 mL · Π₁ = 15,7 atm, Π₂ = 21,1 atm (prof. 21,0): NO tienen la misma Π**

**Lo que tienes que llevarte:**
- **Mismo pH y misma concentración de tampón ≠ misma disolución**: el camino con HCl deja **NaCl** de más.
- **Por cada H₂PO₄⁻ que fabricas con HCl queda un Cl⁻** (y el Na⁺ sigue ahí): más especies disueltas → más Π.
- **Para la Π, cuenta TODO lo disuelto**: escribe la reacción de cada cosa que echas (→ sales y fuertes) y suma cada especie, también los Na⁺ y los Cl⁻.
- **Si el HCl tiene que fabricar la pareja**, empieza por la forma SIN el H (la de pH más alto) y llama n a los mmol de HCl.

##### P10-12 · Primera convocatoria de 2023 (el PDF pone «12 de febrero de 2021») (ej. 4) · Trietilamina y cloruro de trietilamonio: pH y volúmenes para pH 10

[[SOL 160:495-580]]

[[IMG img/t10_P10-12.svg 100%]]

### Los detalles del enunciado

- **«dos botellas de 2,00 L: una con trietilamina 0,230 M»**: la trietilamina es (CH₃CH₂)₃N. Es una **base débil**, de la misma familia que el NH₃: tres grupos CH₃CH₂ pegados a un N. Igual que el NH₃, puede coger un H con el N.
- **«otra con cloruro de trietilamonio 0,360 M»**: es (CH₃CH₂)₃NH⁺Cl⁻, una **sal**. Es la trietilamina que ya ha cogido su H, (CH₃CH₂)₃NH⁺, acompañada de un Cl⁻. El (CH₃CH₂)₃NH⁺ es su **pareja** (el ácido conjugado): puede volver a soltar ese H.
- **«Calcula el pH de cada una»**: dos problemas del Tipo A, uno con una base débil sola y otro con un ácido débil solo.
- **«qué volúmenes hay que mezclar para obtener 0,500 L de pH 10,00»**: mezclo las dos y tengo un **tampón**. Hay dos cosas que no sé: cuántos mL tomo de cada botella.
- **«pKb = 3,22»**: es de la trietilamina, la base.

**Datos:** (CH₃CH₂)₃N 0,230 M · (CH₃CH₂)₃NH⁺Cl⁻ 0,360 M · pKb = 3,22 · V = 500 mL · pH = 10,00. **Me piden:** el pH de cada botella y los volúmenes de la mezcla.

**Antes de nada: son TRES vasos distintos.** Cada uno es un problema pequeño:

| Vaso | Qué tiene | Qué me piden |
|---|---|---|
| **Botella 1** | solo (CH₃CH₂)₃N 0,230 M | su pH |
| **Botella 2** | solo (CH₃CH₂)₃NH⁺Cl⁻ 0,360 M | su pH |
| **Vaso 3** | un poco de cada botella, 500 mL en total | cuántos mL de cada una para pH 10,00 |

**Lo que vamos a hacer:** Botella 1: la Kb (①), la tabla y el OH⁻ (②), el pH (③). Botella 2: la sal se rompe (④), la Ka del (CH₃CH₂)₃NH⁺ (⑤), la tabla y el pH (⑥). Vaso 3: el cociente que da pH 10 (⑦), las dos ecuaciones (⑧) y los volúmenes (⑨).

[[PLAN
Botella 1: (CH₃CH₂)₃N 0,230 M --[① Kb = 10^−3,22 · ② tabla con x]--> [OH⁻] = 0,0115 M --[③ pOH → pH]--> !pH 12,06
Botella 2: (CH₃CH₂)₃NH⁺ 0,360 M --[⑤ pKa = 14 − 3,22 · ⑥ tabla con x]--> [H₃O⁺] = 2,44·10⁻⁶ M --[pH = −log]--> !pH 5,61
Vaso 3: pH 10,00 --[⑦ 10^(10,00 − 10,78)]--> base/ácido = 0,166 --[⑧ ⑨ dos ecuaciones]--> !103 mL + 397 mL
]]

#### 🧪 Botella 1 · La trietilamina sola

[[IMG img/t10_P10-12_L1.svg 100%]]

**① Su Kb.** Me dan el pKb, y la Kb es 10 elevado a menos el pKb:

$$K_b = 10^{-3{,}22} = 6{,}03\cdot 10^{-4}$$

**② Qué hace en el agua, con la tabla** (como el profesor en el Ejercicio 10.3, que es una base). La (CH₃CH₂)₃N le quita un H al agua, y el agua se queda como OH⁻:

**Reacción** (CH₃CH₂)₃N + H₂O ⇌ (CH₃CH₂)₃NH⁺ + OH⁻

| | (CH₃CH₂)₃N | (CH₃CH₂)₃NH⁺ | OH⁻ |
|---|---|---|---|
| Inicio (M) | 0,230 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,230 − x** | **x** | **x** |

$$K_b = \dfrac{[(\text{CH}_3\text{CH}_2)_3\text{NH}^+]\cdot[\text{OH}^-]}{[(\text{CH}_3\text{CH}_2)_3\text{N}]} = \dfrac{x\cdot x}{0{,}230 - x} = 6{,}03\cdot 10^{-4}$$

**¿Quito la x de «0,230 − x»?** La regla del profesor dice que se puede si c > 100·Kb: 100 · 6,03·10⁻⁴ = 0,0603, y 0,230 es mayor. Pero el profesor da **pH 12,06**, que es lo que sale **sin quitarla**. Si la quitas sale 12,07. Así que la dejo, para que te salga su número. Resuelvo la ecuación entera:

1. Paso el (0,230 − x) multiplicando: x² = 6,03·10⁻⁴ · (0,230 − x).
2. Reparto: x² = 6,03·10⁻⁴ · 0,230 − 6,03·10⁻⁴ · x = 1,387·10⁻⁴ − 6,03·10⁻⁴·x.
3. Lo paso todo a la izquierda: x² + 6,03·10⁻⁴·x − 1,387·10⁻⁴ = 0. Es de 2.º grado, con a = 1, b = 6,03·10⁻⁴ y c = −1,387·10⁻⁴.
4. Fórmula: x = [−b + √(b² − 4·a·c)] / (2·a). Me quedo con el +, porque con el − la x saldría negativa:
   - b² = (6,03·10⁻⁴)² = 3,64·10⁻⁷
   - −4·a·c = −4 · 1 · (−1,387·10⁻⁴) = +5,548·10⁻⁴
   - b² − 4·a·c = 3,64·10⁻⁷ + 5,548·10⁻⁴ = 5,552·10⁻⁴, y su raíz es 0,02356

$$x = \dfrac{-6{,}03\cdot 10^{-4} + 0{,}02356}{2} = \dfrac{0{,}02296}{2} = 0{,}0115\ \text{M} = [\text{OH}^-]$$

**③ El pH.** La x es el **OH⁻**, así que primero saco el pOH y luego le resto a 14:

$$\text{pOH} = -\log(0{,}0115) = 1{,}94 \qquad \text{pH} = 14 - 1{,}94 = 12{,}06$$

**¿Tiene sentido?** Es una base, así que el pH tiene que ser mayor que 7 ✔. Se ha roto 0,0115/0,230 = 0,05, el 5 %: **1 de cada 20** moléculas, como en el dibujo.

#### 🧪 Botella 2 · El cloruro de trietilamonio solo (otro vaso, empiezo de cero)

[[IMG img/t10_P10-12_L2.svg 100%]]

**④ La sal se rompe entera** (→):

**Reacción** (CH₃CH₂)₃NH⁺Cl⁻ → (CH₃CH₂)₃NH⁺ + Cl⁻

Queda **0,360 M de (CH₃CH₂)₃NH⁺** y 0,360 M de Cl⁻. El Cl⁻ viene del HCl, que es fuerte, así que no hace nada (Paso 4 del Tipo A).

**⑤ La Ka del (CH₃CH₂)₃NH⁺.** El (CH₃CH₂)₃NH⁺ es un ácido: suelta su H. Pero el enunciado solo me da el pKb de su pareja. Las dos están unidas por pKa + pKb = 14 (Paso 4 del Tipo A):

$$\text{p}K_a = 14 - \text{p}K_b = 14 - 3{,}22 = 10{,}78 \qquad K_a = 10^{-10{,}78} = 1{,}66\cdot 10^{-11}$$

**⑥ Qué hace en el agua, con la tabla** (como el profesor en el Ejercicio 10.1, que es un ácido):

**Reacción** (CH₃CH₂)₃NH⁺ + H₂O ⇌ (CH₃CH₂)₃N + H₃O⁺

| | (CH₃CH₂)₃NH⁺ | (CH₃CH₂)₃N | H₃O⁺ |
|---|---|---|---|
| Inicio (M) | 0,360 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,360 − x** | **x** | **x** |

$$K_a = \dfrac{x\cdot x}{0{,}360 - x} = 1{,}66\cdot 10^{-11}$$

**¿Quito la x?** Sí, y sin dudas: 100·Ka = 1,66·10⁻⁹, muchísimo menor que 0,360. Se rompe tan poco que 0,360 − x ≈ 0,360. Queda x²/0,360 = 1,66·10⁻¹¹. Paso el 0,360 multiplicando y hago la raíz:

$$x^2 = 1{,}66\cdot 10^{-11}\cdot 0{,}360 = 5{,}98\cdot 10^{-12} \;\Rightarrow\; x = \sqrt{5{,}98\cdot 10^{-12}} = 2{,}44\cdot 10^{-6}\ \text{M} = [\text{H}_3\text{O}^+]$$

$$\text{pH} = -\log(2{,}44\cdot 10^{-6}) = 5{,}61$$

**¿Tiene sentido?** Es un ácido, así que el pH tiene que ser menor que 7 ✔. Pero es muy débil (Ka de 10⁻¹¹), por eso el pH solo baja hasta 5,6.

#### 🧪 Vaso 3 · La mezcla de pH 10,00

[[IMG img/t10_P10-12_L3.svg 100%]]

**¿Qué pasa al mezclar las dos botellas?** La (CH₃CH₂)₃N y el (CH₃CH₂)₃NH⁺ son la **misma pareja**: se diferencian en un H. Así que **no reaccionan** (Paso 1 del Tipo B). Si tengo mucho de las dos a la vez, es un **tampón**, y su pH lo da Henderson-Hasselbalch, directo, como el profesor en el 10.7.

**⑦ El cociente que necesito para pH 10,00** (Paso 4 del Tipo B).
- **¿Qué pKa?** El de la pareja: pKa = 10,78, el del (CH₃CH₂)₃NH⁺ (lo saqué en ⑤). ¡Ojo!, no el pKb: en Henderson-Hasselbalch siempre va un pKa.
- **¿Quién va arriba?** La que **no tiene** el H, que es la base (CH₃CH₂)₃N. Abajo va la que sí lo tiene, el ácido (CH₃CH₂)₃NH⁺.

$$10{,}00 = 10{,}78 + \log\dfrac{n_{(\text{CH}_3\text{CH}_2)_3\text{N}}}{n_{(\text{CH}_3\text{CH}_2)_3\text{NH}^+}}$$

Despejo el cociente:
1. Resto 10,78 a los dos lados: 10,00 − 10,78 = **−0,78** = log(cociente).
2. Quito el log, poniendo «10 elevado a» a los dos lados: cociente = 10⁻⁰·⁷⁸ = **0,166**.

Es decir: por cada **1** mmol de (CH₃CH₂)₃NH⁺ tiene que haber **0,166** mmol de (CH₃CH₂)₃N. Que es lo mismo que **1 de base por cada 6 de ácido** (1/0,166 = 6,0). **¿Tiene sentido?** Quiero pH 10,00, que está **por debajo** del pKa (10,78), así que necesito **más ácido que base** ✔.

**⑧ Las dos ecuaciones.** Llamo **V₁** a los mL de la botella 1 (la base) y **V₂** a los mL de la botella 2 (el ácido). mL × M = mmol:
- mmol de (CH₃CH₂)₃N = 0,230 · V₁
- mmol de (CH₃CH₂)₃NH⁺ = 0,360 · V₂

Tengo dos cosas que no sé, así que necesito dos ecuaciones:
- **Ecuación del pH** (la de ⑦): 0,230·V₁ / (0,360·V₂) = 0,166
- **Ecuación del volumen:** V₁ + V₂ = 500

**⑨ Las resuelvo paso a paso** (Herramienta 3 de «Antes de los problemas»):
1. En la del pH, paso el (0,360·V₂) al otro lado multiplicando: 0,230·V₁ = 0,166 · 0,360 · V₂ = **0,0598·V₂**.
2. Divido entre 0,230 para dejar V₁ sola: V₁ = (0,0598 / 0,230)·V₂ = **0,260·V₂**. O sea, V₁ es algo más de la cuarta parte de V₂.
3. Meto eso en la del volumen. Donde pone V₁, escribo 0,260·V₂: 0,260·V₂ + V₂ = 500.
4. Saco V₂ factor común: (0,260 + 1)·V₂ = **1,260·V₂ = 500**.
5. Divido entre 1,260: V₂ = 500 / 1,260 = **397 mL** de cloruro de trietilamonio.
6. Y V₁ = 500 − 397 = **103 mL** de trietilamina.

**Compruebo:**
- mmol de base: 0,230 · 103 = 23,7. mmol de ácido: 0,360 · 397 = 142,9.
- pH = 10,78 + log(23,7 / 142,9) = 10,78 + log(0,166) = 10,78 − 0,78 = **10,00** ✔.

RESULTADO: **pH de la trietilamina = 12,06 · pH del cloruro de trietilamonio = 5,61 · se mezclan 103 mL de trietilamina con 397 mL de cloruro de trietilamonio**

**Lo que tienes que llevarte:**
- **Base débil: el pKa del tampón es 14 − pKb.** Con él, la base ((CH₃CH₂)₃N) va **arriba** del log.
- **Volúmenes:** ecuación del pH + ecuación del volumen total.
- **Tres vasos, tres problemas:** base sola (tabla con Kb → OH⁻), ácido solo (tabla con Ka = 10^−(14 − pKb) → H₃O⁺), mezcla (Henderson-Hasselbalch).

##### P10-13 · 3ª convocatoria, 3 de diciembre de 2018 (ej. 5) · Ácido succínico, hidrogenosuccinato y su mezcla

[[SOL 96:303-371]]

[[IMG img/t10_P10-13.svg 100%]]

### Los detalles del enunciado

- **«ácido succínico (ácido butanodioico)… 0,500 M»**: es H₂C₄H₄O₄. Tiene **dos** grupos COOH, así que tiene **dos H** que puede soltar: es diprótico (Paso 5 del Tipo A). La fila es H₂C₄H₄O₄ →(1.er H) HC₄H₄O₄⁻ →(2.º H) C₄H₄O₄²⁻.
- **«pKa1 = 4,2, pKa2 = 5,6»**: el pKa1 es el del 1.er H y el pKa2 el del 2.º.
- **«hidrogenosuccinato sódico 0,300 M»**: es NaHC₄H₄O₄, una sal. Al disolverse da Na⁺ y HC₄H₄O₄⁻, el que ya ha perdido el 1.er H pero conserva el 2.º.
- **«Si se mezclan 300 mL de la primera y 500 mL de la segunda»**: un tercer vaso con las dos cosas juntas.

**Datos:** H₂C₄H₄O₄ 0,500 M · NaHC₄H₄O₄ 0,300 M · pKa1 = 4,2 · pKa2 = 5,6 · 300 mL + 500 mL. **Me piden:** el pH de cada disolución y el de la mezcla.

**Antes de nada: son TRES vasos distintos.** Cada uno es un problema pequeño:

| Vaso | Qué tiene | Qué es | Cómo se hace |
|---|---|---|---|
| **Vaso 1** | solo H₂C₄H₄O₄ 0,500 M | un ácido débil | tabla con la Ka1 |
| **Vaso 2** | solo NaHC₄H₄O₄ 0,300 M | un anfótero | media de los dos pKa |
| **Vaso 3** | 300 mL del 1 + 500 mL del 2 | un tampón | Henderson-Hasselbalch |

**Lo que vamos a hacer:** Vaso 1: la Ka1 (①), la tabla y el pH (②). Vaso 2: la sal se rompe (③) y el pH con la media de los pKa (④). Vaso 3: los mmol de cada uno (⑤), si reaccionan (⑥) y el pH (⑦).

[[PLAN
Vaso 1: H₂C₄H₄O₄ 0,500 M --[① Ka1 = 10^−4,2 · ② tabla, x = √(Ka1·c)]--> [H₃O⁺] = 5,6·10⁻³ M --[pH = −log]--> !pH 2,3
Vaso 2: HC₄H₄O₄⁻ 0,300 M --[④ anfótero: (4,2 + 5,6)/2]--> !pH 4,9
Vaso 3: 150 mmol H₂C₄H₄O₄ + 150 mmol HC₄H₄O₄⁻ --[⑦ H-H con pKa1: log(150/150) = 0]--> !pH 4,2
]]

#### 🧪 Vaso 1 · El ácido succínico solo

[[IMG img/t10_P10-13_L1.svg 100%]]

**① Su Ka1.** El ácido succínico tiene dos H, pero para el pH solo cuenta el **primero**: el 2.º se suelta mucho menos, y además el H₃O⁺ que ya ha soltado el 1.º lo frena. Es lo mismo que en el P10-4. Ka1 = 10 elevado a menos el pKa1:

$$K_{a1} = 10^{-4{,}2} = 6{,}3\cdot 10^{-5}$$

**② La tabla** (como el profesor en el Ejercicio 10.1):

**Reacción** H₂C₄H₄O₄ + H₂O ⇌ HC₄H₄O₄⁻ + H₃O⁺

| | H₂C₄H₄O₄ | HC₄H₄O₄⁻ | H₃O⁺ |
|---|---|---|---|
| Inicio (M) | 0,500 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,500 − x** | **x** | **x** |

$$K_{a1} = \dfrac{[\text{HC}_4\text{H}_4\text{O}_4^-]\cdot[\text{H}_3\text{O}^+]}{[\text{H}_2\text{C}_4\text{H}_4\text{O}_4]} = \dfrac{x\cdot x}{0{,}500 - x} = 6{,}3\cdot 10^{-5}$$

**¿Quito la x de «0,500 − x»?** Sí: 100·Ka1 = 6,3·10⁻³, y 0,500 es mucho mayor. Se rompe tan poco que 0,500 − x ≈ 0,500. Queda x²/0,500 = 6,3·10⁻⁵:
1. Paso el 0,500 multiplicando: x² = 6,3·10⁻⁵ · 0,500 = 3,15·10⁻⁵.
2. Hago la raíz: x = √(3,15·10⁻⁵) = **5,6·10⁻³ M** = [H₃O⁺].

$$\text{pH} = -\log(5{,}6\cdot 10^{-3}) = 2{,}25 \approx 2{,}3$$

**¿Tiene sentido?** Es un ácido, así que el pH es menor que 7 ✔. Se ha roto 5,6·10⁻³/0,500 = 0,011, el 1,1 %: **1 de cada 90**, y quitar la x estaba bien.

#### 🧪 Vaso 2 · El hidrogenosuccinato sódico solo (otro vaso, empiezo de cero)

[[IMG img/t10_P10-13_L2.svg 100%]]

**③ La sal se rompe entera** (→):

**Reacción** NaHC₄H₄O₄ → Na⁺ + HC₄H₄O₄⁻

Queda **0,300 M de HC₄H₄O₄⁻** y 0,300 M de Na⁺. El Na⁺ no hace nada (Paso 4 del Tipo A).

**④ El HC₄H₄O₄⁻ es un anfótero.** Mira la fila: H₂C₄H₄O₄ → **HC₄H₄O₄⁻** → C₄H₄O₄²⁻. Está **en medio**: le queda un H, así que puede darlo (y hacerse C₄H₄O₄²⁻) o coger otro (y volver a ser H₂C₄H₄O₄). Es el mismo caso que el P10-2 y el vaso 1 del P10-10.

**La forma más corta (la del examen): la media de los dos pKa.** El HC₄H₄O₄⁻ es anfótero: unos HC₄H₄O₄⁻ dan su H (eso baja el pH) y otros cogen uno (eso lo sube). Se compensan, y el pH se queda **justo a mitad de camino** entre los dos pKa. Es la fórmula de la diapositiva, y el profesor llega a ella al final del Ejercicio 10.5:

$$\text{pH} = \dfrac{\text{p}K_{a1} + \text{p}K_{a2}}{2} = \dfrac{4{,}2 + 5{,}6}{2} = 4{,}9$$

**🔎 Solo si quieres ver de dónde sale la media** (el método completo del profesor, Ejercicio 10.5). En el examen no hace falta: con la línea de arriba basta.

Las Ka (Ka = 10 elevado a menos el pKa): Ka1 = 10⁻⁴·² = 6,31·10⁻⁵ · Ka2 = 10⁻⁵·⁶ = 2,51·10⁻⁶.

Lo hago como el profesor (Ejercicio 10.5) y como en el P10-2: escribo lo que hace el HC₄H₄O₄⁻ con el agua y lo sumo. Lo que sale a los dos lados (H₂O, H₃O⁺ y OH⁻) se tacha, y las K se multiplican:

| Qué pasa en el vaso | Reacción | K |
|---|---|---|
| unos HC₄H₄O₄⁻ dan su H al agua | HC₄H₄O₄⁻ + H₂O ⇌ C₄H₄O₄²⁻ + H₃O⁺ | Ka2 |
| otros HC₄H₄O₄⁻ le quitan un H al agua | HC₄H₄O₄⁻ + H₂O ⇌ H₂C₄H₄O₄ + OH⁻ | Kb = Kw/Ka1 |
| el H₃O⁺ y el OH⁻ se encuentran y se hacen agua | H₃O⁺ + OH⁻ ⇌ H₂O + H₂O | 1/Kw |
| **sumadas** | **2 HC₄H₄O₄⁻ ⇌ H₂C₄H₄O₄ + C₄H₄O₄²⁻** | **Ka2 · (Kw/Ka1) · (1/Kw) = Ka2/Ka1** |

**Reacción** 2 HC₄H₄O₄⁻ ⇌ H₂C₄H₄O₄ + C₄H₄O₄²⁻

$$K = \dfrac{K_{a2}}{K_{a1}} = \dfrac{2{,}51\cdot 10^{-6}}{6{,}31\cdot 10^{-5}} = 0{,}0398$$

x = lo que se forma de H₂C₄H₄O₄ (y de C₄H₄O₄²⁻, uno de cada); por cada uno se gastan **dos** HC₄H₄O₄⁻ → −2x.

| | 2 HC₄H₄O₄⁻ | H₂C₄H₄O₄ | C₄H₄O₄²⁻ |
|---|---|---|---|
| Principio (M) | 0,300 | 0 | 0 |
| Cambio | −2x | +x | +x |
| **Equilibrio** | **0,300 − 2x** | **x** | **x** |

Escribo la K y hago la **raíz cuadrada a los dos lados** (arriba y abajo hay cuadrados):

$$0{,}0398 = \dfrac{x^2}{(0{,}300 - 2x)^2} \;\Rightarrow\; 0{,}200 = \dfrac{x}{0{,}300 - 2x}$$

Paso el denominador multiplicando, reparto, junto las x y divido:

$$0{,}0599 - 0{,}399\,x = x \;\Rightarrow\; 0{,}0599 = 1{,}399\,x \;\Rightarrow\; x = 0{,}0428\ \text{M}$$

**En el equilibrio:** [HC₄H₄O₄⁻] = 0,300 − 2x = **0,214 M** · [H₂C₄H₄O₄] = [C₄H₄O₄²⁻] = x = **0,0428 M**. Aquí el HC₄H₄O₄⁻ sí se mueve bastante (29 %), porque los dos pKa están muy cerca y la K no es tan pequeña.

Saco el H₃O⁺ de la Ka1, que ya tiene todo menos él (Ka1 = [HC₄H₄O₄⁻]·[H₃O⁺] / [H₂C₄H₄O₄]; paso el [H₂C₄H₄O₄] multiplicando y el [HC₄H₄O₄⁻] dividiendo):

$$[\text{H}_3\text{O}^+] = \dfrac{K_{a1}\cdot[\text{H}_{2}\text{C}_{4}\text{H}_{4}\text{O}_{4}]}{[\text{HC}_{4}\text{H}_{4}\text{O}_{4}^{-}]} = \dfrac{6{,}31\cdot 10^{-5}\cdot 0{,}0428}{0{,}214} = 1{,}26\cdot 10^{-5}\ \text{M} \;\Rightarrow\; \text{pH} = 4{,}90$$

Sale lo mismo que con la media: **pH = 4,9** ✔.

#### 🧪 Vaso 3 · Mezclo 300 mL del vaso 1 con 500 mL del vaso 2

[[IMG img/t10_P10-13_L3.svg 100%]]

**⑤ Cuántos mmol echo de cada uno** (mL × M = mmol):
- Del vaso 1: 300 mL · 0,500 M = **150 mmol de H₂C₄H₄O₄**.
- Del vaso 2: 500 mL · 0,300 M = **150 mmol de HC₄H₄O₄⁻** (y 150 de Na⁺, que no hace nada).

El volumen total es 300 + 500 = 800 mL.

**⑥ ¿Reaccionan al mezclarlos?** El H₂C₄H₄O₄ y el HC₄H₄O₄⁻ están uno al lado del otro en la fila: se diferencian en **un** H, el 1.º. Son la misma pareja, así que **no reaccionan** (Paso 1 del Tipo B). Hay mucho de los dos a la vez: es un **tampón**.

**⑦ El pH, con Henderson-Hasselbalch directo** (como el profesor en el 10.7):
- **¿Qué pKa?** La pareja se diferencia en el **1.er H**, así que va el **pKa1 = 4,2**. Ojo: no es el pKa2. El pKa2 sería para la pareja HC₄H₄O₄⁻ / C₄H₄O₄²⁻, y en este vaso no hay C₄H₄O₄²⁻.
- **¿Quién va arriba?** La que no tiene ese H, el HC₄H₄O₄⁻. Abajo va el H₂C₄H₄O₄.
- Como están los dos en los mismos 800 mL, pongo los mmol directamente:

$$\text{pH} = \text{p}K_{a1} + \log\dfrac{n(\text{HC}_4\text{H}_4\text{O}_4^-)}{n(\text{H}_2\text{C}_4\text{H}_4\text{O}_4)} = 4{,}2 + \log\dfrac{150}{150} = 4{,}2 + \log 1 = 4{,}2 + 0 = 4{,}2$$

log 1 = 0, porque 10⁰ = 1. **Regla:** cuando hay **mitad y mitad** de la pareja, el pH es justo el pKa.

**¿Tiene sentido?** El vaso 1 tenía pH 2,3 y el vaso 2 tenía 4,9. La mezcla queda entre los dos, en 4,2 ✔.

RESULTADO: **vaso 1 (H₂C₄H₄O₄): pH 2,3 · vaso 2 (NaHC₄H₄O₄): pH 4,9 · vaso 3 (mezcla): pH 4,2**

**Lo que tienes que llevarte:**
- **H₂A + HA⁻ → pKa1; HA⁻ + A²⁻ → pKa2.** Mitad y mitad → pH = pKa.

##### P10-14 · Primera convocatoria, 5 de febrero de 2018 (ej. 5) · KH₂PO₄ + K₂HPO₄: qué volúmenes para pH 7

[[SOL 91:397-493]]

[[IMG img/t10_P10-14.svg 100%]]

### Los detalles del enunciado

- **«una 0,250 M de KH₂PO₄»**: es la **botella 1**. El KH₂PO₄ es una sal: en el agua se rompe en K⁺ y H₂PO₄⁻. Cada litro lleva 0,250 mol de H₂PO₄⁻.
- **«y otra 0,320 M de K₂HPO₄»**: es la **botella 2**. Se rompe en 2 K⁺ y HPO₄²⁻. Cada litro lleva 0,320 mol de HPO₄²⁻.
- **«preparar 1,000 L de una disolución de pH = 7»**: tengo que echar un poco de cada botella en un recipiente vacío, y el total tiene que ser 1,000 L con pH 7,00. No sé cuánto echar de cada una: **son dos incógnitas**. Las llamo **V₁** (litros de la botella 1) y **V₂** (litros de la botella 2).
- **«Ka1 = 7,1·10⁻³, Ka2 = 6,3·10⁻⁸, Ka3 = 4,2·10⁻¹³»**: el fosfórico tiene tres H y por eso da tres Ka. Ahora vemos que **solo hace falta la Ka2**.

**Datos:** botella 1: KH₂PO₄ 0,250 M · botella 2: K₂HPO₄ 0,320 M · Ka2 = 6,3·10⁻⁸ · total 1,000 L · pH 7,00. **Me piden:** V₁ y V₂.

**Antes de nada: aquí solo hay UN vaso** (la mezcla), pero lo que pregunta es **al revés** que en el P10-13. Allí me daban los volúmenes y me pedían el pH. Aquí me dan el pH y me piden los volúmenes.

| Qué hay | Qué es | Qué hago |
|---|---|---|
| Botella 1 (KH₂PO₄) | el ácido de la pareja, H₂PO₄⁻ | la mido: V₁ |
| Botella 2 (K₂HPO₄) | la base de la pareja, HPO₄²⁻ | la mido: V₂ |
| La mezcla (1,000 L, pH 7,00) | un tampón | Henderson-Hasselbalch **al revés** |

**Lo que vamos a hacer:**
- ① Qué tiene cada botella por dentro y qué Ka uso.
- ② Si reaccionan al mezclarlas.
- ③ Henderson-Hasselbalch al revés: el cociente base/ácido que da pH 7,00.
- ④ Dos ecuaciones con V₁ y V₂, y las resuelvo.
- ⑤ La comprobación.

[[PLAN
pH 7,00 --[① pKa2 = 7,20 · ③ H-H: log(cociente) = 7,00 − 7,20]--> HPO₄²⁻/H₂PO₄⁻ = 0,630 --[④ 0,320·V₂ = 0,630·0,250·V₁]--> V₂ = 0,492·V₁ --[④ V₁ + V₂ = 1,000]--> !V₁ = 0,670 L · V₂ = 0,330 L
]]

#### 🧪 ① Qué hay dentro de cada botella

[[IMG img/t10_P10-14_L1.svg 100%]]

Las dos son sales, y las sales se rompen **enteras** (→):

**Reacción** KH₂PO₄ → K⁺ + H₂PO₄⁻

**Reacción** K₂HPO₄ → 2 K⁺ + HPO₄²⁻

El K⁺ no hace nada (Paso 4 del Tipo A), como el Na⁺. Lo que importa es:
- **Botella 1:** 1 H₂PO₄⁻ por cada KH₂PO₄ → **0,250 mol de H₂PO₄⁻ por litro**.
- **Botella 2:** 1 HPO₄²⁻ por cada K₂HPO₄ → **0,320 mol de HPO₄²⁻ por litro**. Los 2 K⁺ no cambian esto: lo que cuenta es que sale **un** HPO₄²⁻.

**¿Qué Ka uso?** Pongo la fila del fosfórico y miro qué H separa a mis dos especies:

H₃PO₄ →(1.er H, Ka1)→ **H₂PO₄⁻** →(2.º H, **Ka2**)→ **HPO₄²⁻** →(3.er H, Ka3)→ PO₄³⁻

El H₂PO₄⁻ y el HPO₄²⁻ están **uno al lado del otro**: se diferencian en el **2.º H**. Por eso va la **Ka2**. La Ka1 sería para H₃PO₄/H₂PO₄⁻ y la Ka3 para HPO₄²⁻/PO₄³⁻. En este vaso no hay ni H₃PO₄ ni PO₄³⁻, así que esas dos sobran (el enunciado las da para despistar).

$$\text{p}K_{a2} = -\log(6{,}3\cdot 10^{-8}) = 7{,}20$$

(En la calculadora: −log(6,3E−8) = 7,2007 → 7,20.)

#### ② ¿Reaccionan al mezclarlas?

No. El H₂PO₄⁻ y el HPO₄²⁻ son **la misma pareja** (se diferencian en un H), y una pareja no reacciona consigo misma (Paso 1 del Tipo B). Lo que echo es lo que hay: tendré H₂PO₄⁻ y HPO₄²⁻ a la vez, y eso es un **tampón**. Para el pH de un tampón, el profesor usa Henderson-Hasselbalch directo (Ejercicios 10.7 y 10.8).

#### 🧪 ③ Henderson-Hasselbalch al revés: ¿cuánta base por cada ácido?

[[IMG img/t10_P10-14_L2.svg 100%]]

**Primero lo pienso sin números.** El pKa2 es 7,20 y yo quiero pH 7,00, un poco **por debajo**:
- Si echara mitad y mitad, el pH sería justo 7,20 (lo vimos en el P10-13: mitad y mitad → pH = pKa).
- Para bajarlo un poco tiene que haber **algo más de ácido (H₂PO₄⁻) que de base (HPO₄²⁻)**.
- Así que el cociente base/ácido tiene que salir **menor que 1**.

**Ahora con números.** Escribo Henderson-Hasselbalch. Arriba va la que **no tiene** ese 2.º H (la base, HPO₄²⁻) y abajo la que lo tiene (el ácido, H₂PO₄⁻):

$$\text{pH} = \text{p}K_{a2} + \log\dfrac{n(\text{HPO}_4^{2-})}{n(\text{H}_2\text{PO}_4^-)}$$

Pongo mols en vez de concentraciones porque los dos están en el **mismo** 1,000 L: al dividir una concentración entre la otra, los litros se van.

Meto lo que sé (pH = 7,00 y pKa2 = 7,20). Lo que no sé es el cociente:

$$7{,}00 = 7{,}20 + \log(\text{cociente})$$

Despejo paso a paso:
1. Paso el 7,20 restando al otro lado: log(cociente) = 7,00 − 7,20 = **−0,20**.
2. Para quitar el log, hago **10 elevado a** los dos lados (es lo contrario del log, como dividir es lo contrario de multiplicar): cociente = 10⁻⁰·²⁰.
3. En la calculadora: 10^(−0,20) = 0,631. El profesor lo deja en **0,630**.

$$\dfrac{n(\text{HPO}_4^{2-})}{n(\text{H}_2\text{PO}_4^-)} = 10^{\,7{,}00 - 7{,}20} = 10^{-0{,}20} = 0{,}630$$

**¿Qué quiere decir 0,630?** Que por cada mol de H₂PO₄⁻ tiene que haber 0,630 mol de HPO₄²⁻. Es más o menos **5 de ácido por cada 3 de base** (3/5 = 0,6). Es menor que 1, como había pensado ✔.

#### ④ Las dos ecuaciones y los volúmenes

**Cuántos mol echo de cada uno** (mol = M × L):
- De la botella 1: n(H₂PO₄⁻) = 0,250 · V₁.
- De la botella 2: n(HPO₄²⁻) = 0,320 · V₂.

**Ecuación 1, la del pH.** Meto esos mols en el cociente:

$$\dfrac{0{,}320\cdot V_2}{0{,}250\cdot V_1} = 0{,}630$$

**Ecuación 2, la del volumen.** Entre las dos tienen que llenar el litro:

$$V_1 + V_2 = 1{,}000\ \text{L}$$

Dos ecuaciones y dos incógnitas. Las resuelvo **por sustitución**: de la 1 saco V₂ en función de V₁ y lo meto en la 2.

**Despejo V₂ de la ecuación 1:**
1. El 0,250·V₁ está dividiendo, así que lo paso multiplicando: 0,320·V₂ = 0,630 · 0,250·V₁.
2. Multiplico los números: 0,630 · 0,250 = 0,1575 → **0,320·V₂ = 0,1575·V₁**.
3. El 0,320 está multiplicando a V₂, así que lo paso dividiendo: V₂ = (0,1575 / 0,320)·V₁.
4. Divido: 0,1575 / 0,320 = 0,492 → **V₂ = 0,492·V₁**.

Quiere decir que por cada litro de la botella 1 echo 0,492 L de la botella 2.

**Lo meto en la ecuación 2:**
1. Donde pone V₂ escribo 0,492·V₁: V₁ + 0,492·V₁ = 1,000.
2. Junto las V₁. V₁ es «1·V₁», y 1 + 0,492 = 1,492 → **1,492·V₁ = 1,000**. (Es como 1 manzana + 0,492 manzanas = 1,492 manzanas.)
3. Paso el 1,492 dividiendo: V₁ = 1,000 / 1,492 = **0,670 L**.
4. Ya tengo V₁, así que saco V₂ de la ecuación 2: V₂ = 1,000 − 0,670 = **0,330 L**.

$$V_1 = \dfrac{1{,}000}{1{,}492} = 0{,}670\ \text{L} \qquad V_2 = 1{,}000 - 0{,}670 = 0{,}330\ \text{L}$$

**¿Tiene sentido?** Saco V₂ también con la otra ecuación: 0,492 · 0,670 = 0,330 L. Da lo mismo ✔.

#### ⑤ Compruebo que da pH 7,00

1. Mol de H₂PO₄⁻: 0,250 · 0,670 = **0,1675 mol**.
2. Mol de HPO₄²⁻: 0,320 · 0,330 = **0,1056 mol**.
3. Cociente: 0,1056 / 0,1675 = 0,630.
4. log 0,630 = −0,20.
5. pH = 7,20 + (−0,20) = **7,00** ✔.

**¿Tiene sentido?** Hay más ácido (0,1675 mol) que base (0,1056 mol), y por eso el pH queda un poco por debajo del pKa ✔. Ojo: echo **mucho** más volumen de la botella 1 (0,670 L frente a 0,330 L) por dos razones. Necesito más ácido que base, y además la botella 1 está menos concentrada (0,250 M frente a 0,320 M), así que hace falta más volumen para tener los mismos mols.

RESULTADO: **0,670 L de KH₂PO₄ 0,250 M + 0,330 L de K₂HPO₄ 0,320 M**

**Lo que tienes que llevarte:**
- **pH < pKa → más ácido que base.** Comprueba siempre que el resultado tiene sentido así.
- **H-H al revés:** pH → log(cociente) = pH − pKa → cociente = 10^(pH − pKa) → dos ecuaciones (cociente y volumen total).

##### P10-15 · Segunda convocatoria, 14 de septiembre de 2017 (ej. 3) · Acético, acetato al 5 %, su mezcla, y HCl para pH 5

[[SOL 82:346-455]]

[[IMG img/t10_P10-15.svg 100%]]

### Los detalles del enunciado

- **«ácido acético 0,150 M»**: es CH₃COOH, un **ácido débil** (pKa 4,76). Su H «suelto» es el del final, el del COOH. Al darlo se queda en CH₃COO⁻ (acetato).
- **«acetato de sodio al 5,00 % (p/v)»**: es CH₃COONa, una sal. «5,00 % (p/v)» quiere decir **5,00 gramos en cada 100 mL** de disolución (p = peso, v = volumen). No me lo dan en M: lo tendré que pasar.
- **«pH de cada disolución»**: cada botella **por separado**, como en el Tipo A.
- **«mezclar 60,0 mL de la primera con 40,0 mL de la segunda»**: un tercer vaso con las dos cosas.
- **«M(AcONa) = 82,034 g/mol»**: lo que pesa un mol de acetato de sodio (AcONa es como abrevia el profesor el CH₃COONa). Hace falta para pasar los gramos a mol.
- **«¿Cuántos mL de HCl 1,000 M… para llegar a pH 5,0?»**: a ese tercer vaso le echo HCl hasta que el pH baje a 5,0.

**Datos:** CH₃COOH 0,150 M · CH₃COONa al 5,00 % (p/v), M = 82,034 g/mol · pKa = 4,76 · 60,0 mL + 40,0 mL · HCl 1,000 M · pH final 5,0. **Me piden:** el pH de las dos disoluciones, el de la mezcla y los mL de HCl.

**Antes de nada: son CUATRO momentos distintos.** Cada uno es un problema pequeño:

| Momento | Qué tiene | Qué es | Cómo se hace |
|---|---|---|---|
| **Vaso 1** | solo CH₃COOH 0,150 M | un ácido débil | tabla con la Ka |
| **Vaso 2** | solo CH₃COONa 0,610 M | una base débil (el CH₃COO⁻) | tabla con la Kb |
| **Vaso 3** | 60,0 mL del 1 + 40,0 mL del 2 | un tampón | Henderson-Hasselbalch |
| **Momento 4** | vaso 3 + HCl | el tampón «comiéndose» el HCl | tabla en mmol + Henderson-Hasselbalch al revés |

**Lo que vamos a hacer:**
- Vaso 1: la Ka (①), la tabla y el pH (②).
- Vaso 2: los gramos a M (③), la Kb (④), la tabla y el pH (⑤).
- Vaso 3: los mmol de cada uno (⑥) y el pH (⑦).
- Momento 4: qué hace el HCl (⑧), la tabla en mmol y cuánto HCl hace falta (⑨).

[[PLAN
Vaso 1: CH₃COOH 0,150 M --[① Ka = 10^−4,76 · ② tabla, x = √(Ka·c)]--> [H₃O⁺] = 1,61·10⁻³ M --[pH = −log]--> !pH 2,79
Vaso 2: 5,00 g en 100 mL --[③ ÷ 82,034 g/mol]--> CH₃COO⁻ 0,610 M --[④ Kb = Kw/Ka · ⑤ tabla, x = √(Kb·c)]--> [OH⁻] = 1,87·10⁻⁵ M --[pH = 14 − pOH]--> !pH 9,27
Vaso 3: 9,0 mmol CH₃COOH + 24,4 mmol CH₃COO⁻ --[⑦ H-H: 4,76 + log(24,4/9,0)]--> !pH 5,19
Momento 4: + y mmol HCl --[⑨ quedan 24,4 − y y 9,0 + y · H-H con pH 5,00]--> y = 3,20 mmol --[÷ 1,000 M]--> !3,20 mL de HCl
]]

#### 🧪 Vaso 1 · El ácido acético solo

[[IMG img/t10_P10-15_L1.svg 100%]]

**① Su Ka.** Ka = 10 elevado a menos el pKa:

$$K_a = 10^{-4{,}76} = 1{,}74\cdot 10^{-5}$$

**② La tabla** (como el profesor en los Ejercicios 10.1 y 10.3). El CH₃COOH le da su H al agua, pero solo unos pocos (⇌):

**Reacción** CH₃COOH + H₂O ⇌ CH₃COO⁻ + H₃O⁺

| | CH₃COOH | CH₃COO⁻ | H₃O⁺ |
|---|---|---|---|
| Inicio (M) | 0,150 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,150 − x** | **x** | **x** |

$$K_a = \dfrac{[\text{CH}_{3}\text{COO}^{-}]\cdot[\text{H}_{3}\text{O}^{+}]}{[\text{CH}_{3}\text{COOH}]} = \dfrac{x\cdot x}{0{,}150 - x} = 1{,}74\cdot 10^{-5}$$

**¿Quito la x de «0,150 − x»?** La regla del profesor: sí, si c es más de 100 veces la K. 100·Ka = 100 · 1,74·10⁻⁵ = 1,74·10⁻³ = 0,00174, y 0,150 es mucho mayor ✔. Se rompe tan poco que 0,150 − x ≈ 0,150. Queda x²/0,150 = 1,74·10⁻⁵:
1. Paso el 0,150 multiplicando: x² = 1,74·10⁻⁵ · 0,150 = 2,61·10⁻⁶.
2. Hago la raíz: x = √(2,61·10⁻⁶) = **1,61·10⁻³ M**.

La x es el **[H₃O⁺]** (la reacción suelta H₃O⁺), así que el pH sale directo:

$$\text{pH} = -\log(1{,}61\cdot 10^{-3}) = 2{,}79$$

**¿Tiene sentido?** Es un ácido, así que el pH es menor que 7 ✔. Se ha roto 1,61·10⁻³/0,150 = 0,0107, el 1,1 %: **1 de cada 93**, y quitar la x estaba bien.

#### 🧪 Vaso 2 · El acetato de sodio solo (otro vaso, empiezo de cero)

[[IMG img/t10_P10-15_L2.svg 100%]]

**③ Paso el 5,00 % a M.** M es mol por litro, así que necesito los **mol** que hay en **un litro**.
1. **Gramos en un litro:** 5,00 g en 100 mL. Un litro son 1000 mL, 10 veces más, así que hay 10 veces más gramos: 5,00 · 10 = **50,0 g en 1 L**.
2. **Lo que pesa un mol de CH₃COONa:** el enunciado lo da, **M = 82,034 g/mol**. Cada mol pesa 82,034 g. (Sale de sumar lo que pesa cada átomo: 2 C + 3 H + 2 O + 1 Na = 24,022 + 3,024 + 31,998 + 22,990 = 82,034.)
3. **Mol en esos 50,0 g:** divido entre lo que pesa uno: 50,0 / 82,034 = **0,610 mol**. Como están en 1 L → **0,610 M**.

$$c = \dfrac{50{,}0\ \text{g/L}}{82{,}034\ \text{g/mol}} = 0{,}610\ \text{M}$$

**La sal se rompe entera** (→):

**Reacción** CH₃COONa → Na⁺ + CH₃COO⁻

Queda **0,610 M de CH₃COO⁻** y 0,610 M de Na⁺. El Na⁺ no hace nada (Paso 4 del Tipo A).

**④ El CH₃COO⁻ es una base débil.** Es el acético que ha perdido su H. Si se encuentra agua, le quita un H y vuelve a ser CH₃COOH, dejando un OH⁻. Por eso sube el pH. Para la tabla necesito su **Kb**, que sale de la Ka de su pareja (Paso 4 del Tipo A):

$$K_b = \dfrac{K_w}{K_a} = \dfrac{1{,}0\cdot 10^{-14}}{1{,}74\cdot 10^{-5}} = 5{,}75\cdot 10^{-10}$$

(También se puede así: pKb = 14 − pKa = 14 − 4,76 = 9,24 → Kb = 10⁻⁹·²⁴ = 5,75·10⁻¹⁰. Sale lo mismo.)

**⑤ La tabla** (como el profesor en el Ejercicio 10.3, que es de una base):

**Reacción** CH₃COO⁻ + H₂O ⇌ CH₃COOH + OH⁻

| | CH₃COO⁻ | CH₃COOH | OH⁻ |
|---|---|---|---|
| Inicio (M) | 0,610 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,610 − x** | **x** | **x** |

$$K_b = \dfrac{[\text{CH}_{3}\text{COOH}]\cdot[\text{OH}^{-}]}{[\text{CH}_{3}\text{COO}^{-}]} = \dfrac{x\cdot x}{0{,}610 - x} = 5{,}75\cdot 10^{-10}$$

**¿Quito la x?** Sí: 100·Kb = 5,75·10⁻⁸, y 0,610 es muchísimo mayor. Queda x²/0,610 = 5,75·10⁻¹⁰:
1. Paso el 0,610 multiplicando: x² = 5,75·10⁻¹⁰ · 0,610 = 3,51·10⁻¹⁰.
2. Hago la raíz: x = √(3,51·10⁻¹⁰) = **1,87·10⁻⁵ M**.

**Ojo:** aquí la x es el **[OH⁻]** (la reacción suelta OH⁻, no H₃O⁺). Así que primero saco el pOH y luego el pH con pH + pOH = 14:
1. pOH = −log(1,87·10⁻⁵) = 4,73.
2. pH = 14 − 4,73 = **9,27**.

$$\text{pH} = 14 - \text{pOH} = 14 - 4{,}73 = 9{,}27$$

**¿Tiene sentido?** Es una base, así que el pH es mayor que 7 ✔. Solo lo hace 1,87·10⁻⁵/0,610, **1 de cada 33 000** CH₃COO⁻ (la Kb es muy pequeña).

⚠️ El profesor da **9,24**. Con los datos del enunciado sale 9,27: repetí la cuenta y está bien. Fíjate en que 9,24 coincide justo con el pKb, así que puede ser una errata. Tú pon tu cuenta bien hecha.

#### 🧪 Vaso 3 · Mezclo 60,0 mL del vaso 1 con 40,0 mL del vaso 2

[[IMG img/t10_P10-15_L3.svg 100%]]

**⑥ Cuántos mmol echo de cada uno** (mL × M = mmol):
- Del vaso 1: 60,0 mL · 0,150 M = **9,0 mmol de CH₃COOH**.
- Del vaso 2: 40,0 mL · 0,610 M = **24,4 mmol de CH₃COO⁻** (y 24,4 de Na⁺, que no hace nada).

El volumen total es 60,0 + 40,0 = 100 mL.

**¿Reaccionan al mezclarlos?** El CH₃COOH y el CH₃COO⁻ se diferencian en **un** H: son la misma pareja, así que **no reaccionan** (Paso 1 del Tipo B). Hay mucho de los dos a la vez: es un **tampón**.

**⑦ El pH, con Henderson-Hasselbalch directo** (como el profesor en el 10.7):
- **Arriba** va la que no tiene el H, el CH₃COO⁻ (la base). **Abajo**, el CH₃COOH (el ácido).
- Como los dos están en los mismos 100 mL, pongo los mmol directamente.

$$\text{pH} = \text{p}K_a + \log\dfrac{n(\text{CH}_3\text{COO}^-)}{n(\text{CH}_3\text{COOH})} = 4{,}76 + \log\dfrac{24{,}4}{9{,}0}$$

1. Divido: 24,4 / 9,0 = 2,71.
2. log 2,71 = 0,43.
3. pH = 4,76 + 0,43 = **5,19**.

**¿Tiene sentido?** Hay más base (24,4) que ácido (9,0), así que el pH queda por encima del pKa (5,19 > 4,76) ✔. Y está entre los dos vasos de antes (2,79 y 9,27) ✔.

#### 🧪 Momento 4 · Al vaso 3 le echo HCl hasta que el pH baja a 5,00

[[IMG img/t10_P10-15_L4.svg 100%]]

**⑧ Qué hace el HCl, momento a momento** (lo verás a fondo en el Tipo C; aquí lo justo):
1. **El HCl es un ácido fuerte:** en el agua suelta su H **entero** (→). Cada HCl da un H₃O⁺ y un Cl⁻.

**Reacción** HCl + H₂O → H₃O⁺ + Cl⁻

2. **Ese H₃O⁺ cae en un vaso lleno de CH₃COO⁻**, que es una base: le encanta coger un H. Así que **cada H₃O⁺ que entra se lo come un CH₃COO⁻**, que se convierte en CH₃COOH:

**Reacción** CH₃COO⁻ + H₃O⁺ → CH₃COOH + H₂O

3. **¿Por qué va del todo (→)?** Esta reacción es la de la Ka **al revés**, así que su K es 1/Ka = 1/(1,74·10⁻⁵) = 57 500. Es enorme: va hasta que se acaba el H₃O⁺.
4. **El Cl⁻ no hace nada** (viene de un ácido fuerte, como el Na⁺ viene de una base fuerte).

Resultado: el HCl **quita CH₃COO⁻ y fabrica CH₃COOH**. El pH baja, pero poco, porque el H₃O⁺ no se queda suelto.

**⑨ La tabla en mmol y cuánto HCl hace falta.** No sé cuánto HCl hace falta: lo llamo **y mmol**. Cada H₃O⁺ gasta un CH₃COO⁻ y fabrica un CH₃COOH:

| | CH₃COO⁻ | H₃O⁺ (del HCl) | CH₃COOH |
|---|---|---|---|
| Antes (mmol) | 24,4 | y | 9,0 |
| Reacciona | −y | −y | +y |
| **Después** | **24,4 − y** | **0** | **9,0 + y** |

Sigue habiendo de los dos: sigue siendo un **tampón**, y vale Henderson-Hasselbalch.

**Ahora Henderson-Hasselbalch con pH 5,00, y despejo y paso a paso:**

$$5{,}00 = 4{,}76 + \log\dfrac{24{,}4 - y}{9{,}0 + y}$$

1. Paso el 4,76 restando: log[(24,4 − y)/(9,0 + y)] = 5,00 − 4,76 = **0,24**.
2. Quito el log haciendo 10 elevado a los dos lados: (24,4 − y)/(9,0 + y) = 10⁰·²⁴ = **1,738**.
3. El (9,0 + y) está dividiendo, así que lo paso multiplicando: 24,4 − y = 1,738 · (9,0 + y).
4. Reparto el 1,738 entre los dos de dentro del paréntesis: 1,738 · 9,0 = 15,64, y 1,738 · y = 1,738·y → 24,4 − y = 15,64 + 1,738·y.
5. Junto las y a la derecha: sumo y a los dos lados → 24,4 = 15,64 + 1,738·y + y = 15,64 + **2,738·y**.
6. Junto los números a la izquierda: resto 15,64 a los dos lados → 24,4 − 15,64 = 2,738·y → **8,76 = 2,738·y**.
7. Paso el 2,738 dividiendo: y = 8,76 / 2,738 = **3,20 mmol de HCl**.

$$y = \dfrac{8{,}76}{2{,}738} = 3{,}20\ \text{mmol}$$

**De mmol a mL:** el HCl es 1,000 M, es decir, 1,000 mmol en cada mL. Para 3,20 mmol hacen falta 3,20 / 1,000 = **3,20 mL**.

**Compruebo:**
1. Quedan 24,4 − 3,20 = **21,2 mmol de CH₃COO⁻** y 9,0 + 3,20 = **12,2 mmol de CH₃COOH**.
2. 21,2 / 12,2 = 1,738 → log 1,738 = 0,24.
3. pH = 4,76 + 0,24 = **5,00** ✔.

**¿Tiene sentido?** El pH solo tenía que bajar un poco (de 5,19 a 5,00) y hace falta poco HCl: 3,20 mmol frente a los 24,4 de CH₃COO⁻ que hay. Si lo echara en 100 mL de agua sola, esos 3,20 mmol darían [H₃O⁺] = 3,20/103,2 = 0,031 M → pH 1,5. El tampón se lo «come» casi todo.

RESULTADO: **pH(CH₃COOH) = 2,79 · pH(CH₃COONa) = 9,27 (prof. 9,24) · pH(mezcla) = 5,19 · 3,20 mL de HCl 1,000 M**

**Lo que tienes que llevarte:**
- **El HCl que echas a un tampón fabrica ácido débil** (A⁻ + H₃O⁺ → HA): resta de la base y suma al ácido.
- **% (p/v) = gramos en 100 mL**: multiplica por 10 para tener g/L.
- **Base débil sola → la x es el OH⁻:** primero pOH = −log x, luego pH = 14 − pOH.

<div class="preg-aviso">🎓 <b>Pregunta de teoría de examen</b> · sale de lo que acabas de hacer</div>

##### La pregunta que más cae: «¿Cómo funciona un tampón?» (T10-6.4, 6.5, 6.7, 6.10, 6.13 y 6.14)

[[SOL|T10-6.4 · Segundo parcial, 11 de enero de 2016 (ej. 1c)| 63:256-279]]

[[SOL|T10-6.5 · Primera convocatoria, 3 de febrero de 2016 (ej. 1a)| 66:555-595]]

[[SOL|T10-6.7 · Segunda convocatoria, 14 de septiembre de 2017 (ej. 1d)| 81:224-268]]

[[SOL|T10-6.10 · Primera convocatoria, 5 de febrero de 2019 (ej. 1c)| 104:460-483]]

[[SOL|T10-6.13 · Segunda convocatoria, 14 de septiembre de 2021 (ej. 1d)| 135:490-517]]

[[SOL|T10-6.14 · Primera convocatoria, 11 de enero de 2024 (ej. 1b)| 170:346-369]]

[[IMG img/t10_Q_tampon.svg 100%]]

**Con el tampón del P10-15 que acabas de hacer** (9,0 mmol de CH₃COOH + 24,4 de CH₃COO⁻ en 100 mL, pH 5,19):

| Echo… | En 100 mL de agua | En el tampón del P10-15 |
|---|---|---|
| 1 mmol de HCl | nadie se lo come → [H₃O⁺] = 1/100 = 0,01 M → **pH 2,00** (baja 5) | CH₃COO⁻ + H₃O⁺ → CH₃COOH: 10,0 CH₃COOH y 23,4 CH₃COO⁻ → 4,76 + log (23,4/10,0) = **pH 5,13** (baja 0,06) |
| 1 mmol de NaOH | [OH⁻] = 0,01 M → pOH 2 → **pH 12,00** (sube 5) | CH₃COOH + OH⁻ → CH₃COO⁻: 8,0 CH₃COOH y 25,4 CH₃COO⁻ → 4,76 + log (25,4/8,0) = **pH 5,26** (sube 0,07) |

> **Respuesta modelo (apréndetela así):** un tampón contiene a la vez un **ácido débil (HA) y su base conjugada (A⁻)** en cantidades parecidas (diap. 24). Si se añade un ácido, la base conjugada lo neutraliza: **A⁻ + H₃O⁺ → HA + H₂O**. Si se añade una base, el ácido débil la neutraliza: **HA + OH⁻ → A⁻ + H₂O** (diap. 28). Así el H₃O⁺ o el OH⁻ añadidos no quedan libres: solo cambia ligeramente el cociente [A⁻]/[HA] y, por Henderson-Hasselbalch, **pH = pKa + log([A⁻]/[HA])**, el pH varía muy poco. Funciona mientras el cociente esté entre 0,1 y 10 (pKa ± 1) y no se gaste una de las dos formas.

**Lo que tiene de particular cada una:**
- **T10-6.4, 6.13 y 6.14:** la respuesta modelo tal cual. Pon **las dos reacciones** y **Henderson-Hasselbalch** (es lo que puntúa). Si quieres rematar, la tabla de arriba con números.
- **T10-6.5:** añade un ejemplo concreto con su reacción (el acético/acetato del P10-15).
- **T10-6.7 («en qué consiste y cómo actúa»):** primero **en qué consiste** (ácido débil + base conjugada, o base débil + ácido conjugado, en concentraciones parecidas) y luego la respuesta modelo.
- **T10-6.10 («¿en qué se basa la capacidad?»):** en que hay **a la vez** quien neutraliza ácidos (A⁻) y quien neutraliza bases (HA), y en el **efecto del ion común** (diap. 23): las dos formas están en concentraciones altas, así que lo que echo solo mueve un poco su cociente.

<div class="preg-aviso">🎓 <b>Pregunta de teoría de examen</b> · sale de lo que acabas de hacer</div>

##### T10-4.2 · Primera convocatoria, 20 de enero de 2022 (ej. 1d) · Acetato sódico + cloruro de piridinio

[[SOL|Pregunta del examen| 148:457-515]]

##### T10-6.3 · Segunda convocatoria, 16 de junio de 2014 (ej. 1e, V/F) y T10-6.11 · Primera convocatoria, 5 de febrero de 2019 (ej. 1d) · El acetato de amonio, ¿tampón?

[[SOL|Pregunta del examen (2014)| 48:326-342]]

[[SOL|Pregunta del examen (2019)| 104:482-542]]

[[IMG img/t10_Q_amonio.svg 100%]]

**Las tres preguntas son la misma situación:** en el vaso hay **un ácido débil y una base débil que NO son pareja** (NH₄⁺ y CH₃COO⁻; o C₅H₅NH⁺ y CH₃COO⁻). Es lo del P10-9 del Tipo A (sales que hidrolizan), pero con un ion ácido y otro básico a la vez. La pongo aquí, y no en el Tipo A, porque para contestarla hace falta saber **qué es un tampón y cómo funciona**, que acabas de ver.

**Míralo en el dibujo** (acetato de amonio, 10 mmol de cada ion):
1. **Solo:** el NH₄⁺ tira el pH hacia abajo y el CH₃COO⁻ hacia arriba. ¿Cuánto sale? El profesor lo hace así en el **Ejercicio 10.4** (cianuro amónico, el mismo caso). Lo que hace cada ion con el agua, más el H₃O⁺ y el OH⁻ que se encuentran y se hacen agua:

| Qué pasa en el vaso | Reacción | K |
|---|---|---|
| el NH₄⁺ da su H al agua | NH₄⁺ + H₂O ⇌ NH₃ + H₃O⁺ | Kw/Kb(NH₃) |
| el CH₃COO⁻ le quita un H al agua | CH₃COO⁻ + H₂O ⇌ CH₃COOH + OH⁻ | Kw/Ka(CH₃COOH) |
| el H₃O⁺ y el OH⁻ se hacen agua | H₃O⁺ + OH⁻ ⇌ H₂O + H₂O | 1/Kw |
| **sumadas** (se tachan H₂O, H₃O⁺ y OH⁻, como en el P10-2) | **NH₄⁺ + CH₃COO⁻ ⇌ NH₃ + CH₃COOH** | **Kw/(Ka·Kb)** |

$$K = \dfrac{K_w}{K_a\cdot K_b} = \dfrac{10^{-14}}{1{,}8\cdot 10^{-5}\cdot 1{,}8\cdot 10^{-5}} = 3{,}1\cdot 10^{-5}$$

   Tabla con c de cada ion: NH₄⁺ y CH₃COO⁻ quedan en c − x; NH₃ y CH₃COOH, en x. Así K = x²/(c − x)², y con la raíz: x/(c − x) = √(3,1·10⁻⁵) = 5,6·10⁻³ (se rompe muy poco). El H₃O⁺ lo saca el profesor de la Ka del ácido: Ka = [CH₃COO⁻]·[H₃O⁺]/[CH₃COOH]. Paso el [CH₃COOH] multiplicando y el [CH₃COO⁻] dividiendo: [H₃O⁺] = Ka·[CH₃COOH]/[CH₃COO⁻] = Ka · x/(c − x) = 1,8·10⁻⁵ · 5,6·10⁻³ = 1,0·10⁻⁷ M → **pH = 7,0**. La c se ha ido: **no depende de la concentración**.
2. **Si echo 1 mmol de HCl:** se lo come el **CH₃COO⁻** (CH₃COO⁻ + H₃O⁺ → CH₃COOH). Pero queda 9 CH₃COO⁻ frente a 1 CH₃COOH: pH ≈ 4,74 + log 9 ≈ **5,7**.
3. **Si echo 1 mmol de NaOH:** se lo come el **NH₄⁺** (NH₄⁺ + OH⁻ → NH₃): pH ≈ 9,26 + log (1/9) ≈ **8,3**.

**Respuestas:**
- **T10-6.3 (V/F) y T10-6.11:** **verdadero / sí**: tiene «esponja» para el ácido (CH₃COO⁻) y para la base (NH₄⁺), y su pH no depende de la concentración. **El matiz:** su capacidad es **pequeña**, porque pH 7 está lejos de los pKa de los dos pares: con 1 mmol se mueve 1,3 unidades, cuando un acético/acetato 10 + 10 mmol solo se movería 0,09. ⚠️ (El PDF no trae la respuesta; razonado con las diapositivas.)
- **T10-4.2 (acetato sódico + cloruro de piridinio, mismos moles):** pH ≈ **5,0**, la media de 4,74 y 14 − 8,75 = 5,25. El C₅H₅NH⁺ y el CH₃COO⁻ casi no reaccionan entre sí, porque sus pKa están muy cerca (4,74 y 5,25): ninguno «gana» claramente al pasarse el H⁺. ⚠️ (Con números: la K de C₅H₅NH⁺ + CH₃COO⁻ ⇌ C₅H₅N + CH₃COOH es Ka(C₅H₅NH⁺)/Ka(CH₃COOH) = 10⁻⁵·²⁵ / 10⁻⁴·⁷⁴ = 10^(4,74 − 5,25) ≈ 0,3, y sale de sumar las dos reacciones, como en el Paso 4 del Tipo A.) **Sí** regula, y aquí **mejor** que el acetato de amonio, porque 5,0 está cerca de los dos pKa. ⚠️ (Respuesta mía.)

##### P10-16 · Segundo parcial, 11 de enero de 2016 (ej. 2) · Fórmico + formiato: pH, presión osmótica y NaOH para pH 4

[[SOL 63:335-428]]

[[IMG img/t10_P10-16.svg 100%]]

### Los detalles del enunciado

- **«30 mL de ácido fórmico 0,052 M (pKa = 3,74)»**: el ácido fórmico es HCOOH, un **ácido débil**. Su H «suelto» es el del final, el del COOH. Al darlo se queda en HCOO⁻ (formiato).
- **«y 30 mL de formiato sódico 0,060 M»**: es HCOONa, una sal. En el agua da Na⁺ y HCOO⁻, la base de la pareja.
- **«el pH de la disolución»**: el de la mezcla de las dos.
- **«la presión osmótica de dicha disolución a 25 °C»**: la Π de esa misma mezcla. Para la Π cuenta **todo** lo que hay disuelto (Tema 8).
- **«¿cuántos mL de NaOH 0,10 M… para tener un pH de 4,00?»**: a la mezcla le echo NaOH hasta que el pH suba a 4,00.

**Datos:** HCOOH 0,052 M, 30 mL · HCOONa 0,060 M, 30 mL · pKa = 3,74 · 25 °C · NaOH 0,10 M · pH final 4,00. **Me piden:** el pH, la Π y los mL de NaOH.

**Antes de nada: son DOS momentos.**

| Momento | Qué tiene | Qué es | Qué me piden |
|---|---|---|---|
| **Momento 1** | 30 mL de HCOOH + 30 mL de HCOONa | un tampón | el pH y la Π |
| **Momento 2** | lo de antes + NaOH | el tampón «comiéndose» la NaOH | los mL de NaOH para pH 4,00 |

**Lo que vamos a hacer:**
- Momento 1: los mmol de cada uno (①), el pH con Henderson-Hasselbalch (②) y la Π, contando todo lo disuelto (③).
- Momento 2: qué hace la NaOH (④), y la tabla en mmol y cuánta NaOH hace falta (⑤).

[[PLAN
Momento 1: 1,56 mmol HCOOH + 1,80 mmol HCOO⁻ --[② H-H: 3,74 + log(1,80/1,56)]--> !pH 3,80
Π: 1,56 + 1,80 + 1,80 = 5,16 mmol en 60 mL --[③ c = 0,0860 M · Π = c·R·T]--> !Π = 2,10 atm
Momento 2: + y mmol OH⁻ --[⑤ quedan 1,56 − y y 1,80 + y · H-H con pH 4,00]--> y = 0,368 mmol --[÷ 0,10 M]--> !3,7 mL de NaOH
]]

#### 🧪 Momento 1 · Mezclo las dos disoluciones

[[IMG img/t10_P10-16_L1.svg 100%]]

**① Cuántos mmol echo de cada uno** (mL × M = mmol):
- Del fórmico: 30 mL · 0,052 M = **1,56 mmol de HCOOH**.
- Del formiato: 30 mL · 0,060 M = 1,80 mmol de HCOONa.

La sal se rompe entera (→):

**Reacción** HCOONa → Na⁺ + HCOO⁻

Así que esos 1,80 mmol de HCOONa dan **1,80 mmol de HCOO⁻** y **1,80 mmol de Na⁺**. El Na⁺ no hace nada en el pH (Paso 4 del Tipo A), pero **sí cuenta para la Π**.

El volumen total es 30 + 30 = 60 mL.

**¿Reaccionan al mezclarlos?** El HCOOH y el HCOO⁻ se diferencian en **un** H: son la misma pareja, así que **no reaccionan** (Paso 1 del Tipo B). Hay de los dos a la vez: es un **tampón**.

**② El pH, con Henderson-Hasselbalch directo** (como el profesor en el 10.7):
- **Arriba** va la que no tiene el H, el HCOO⁻ (la base). **Abajo**, el HCOOH (el ácido).
- Los dos están en los mismos 60 mL, así que pongo los mmol directamente.

$$\text{pH} = \text{p}K_a + \log\dfrac{n(\text{HCOO}^-)}{n(\text{HCOOH})} = 3{,}74 + \log\dfrac{1{,}80}{1{,}56}$$

1. Divido: 1,80 / 1,56 = 1,154.
2. log 1,154 = 0,062.
3. pH = 3,74 + 0,062 = **3,80**.

**¿Tiene sentido?** Hay un poco más de base (1,80) que de ácido (1,56), así que el pH queda un poco por encima del pKa (3,80 > 3,74) ✔.

**③ La presión osmótica.** La Π depende de **cuántas cosas hay disueltas**, sean lo que sean (Tema 8). El profesor pidió que no se use «i»: se escriben las reacciones, se saca cuánto hay de cada especie y se suman.

**¿Qué hay en el vaso?**
- **HCOO⁻: 1,80 mmol** y **Na⁺: 1,80 mmol**, de la sal, que se rompe entera.
- **HCOOH: 1,56 mmol.** ¿Se rompe el fórmico (HCOOH + H₂O ⇌ HCOO⁻ + H₃O⁺)? Casi nada. Lo compruebo con el pH: [H₃O⁺] = 10⁻³·⁸⁰ = 1,58·10⁻⁴ M, y en 60 mL eso son 1,58·10⁻⁴ · 60 = **0,0095 mmol**. Al lado de 1,56 no se nota, así que el HCOOH se queda en 1,56 mmol. (Se rompe tan poco porque en el vaso ya hay mucho HCOO⁻, y eso le frena: es el efecto del ion común.)

**Sumo todo:**
1. 1,56 + 1,80 + 1,80 = **5,16 mmol** en 60 mL.
2. Lo paso a concentración: 5,16 mmol / 60 mL = **0,0860 M**. (mmol/mL es lo mismo que mol/L: los dos «mili» se van.)

**La fórmula:** Π = c · R · T, con c = 0,0860 M, R = 0,08206 atm·L/(mol·K) (la constante de los gases) y T en kelvin: 25 + 273,15 = 298,15 K.

$$\Pi = c\cdot R\cdot T = 0{,}0860 \cdot 0{,}08206 \cdot 298{,}15 = 2{,}10\ \text{atm}$$

1. 0,0860 · 0,08206 = 0,007057.
2. 0,007057 · 298,15 = **2,10 atm**.

#### 🧪 Momento 2 · Le echo NaOH hasta que el pH sube a 4,00

[[IMG img/t10_P10-16_L2.svg 100%]]

**④ Qué hace la NaOH, momento a momento** (lo verás a fondo en el Tipo C; aquí lo justo). Es lo contrario de lo que hacía el HCl en el P10-15:
1. **La NaOH es una base fuerte:** en el agua se rompe **entera** (→) en Na⁺ y OH⁻.

**Reacción** NaOH → Na⁺ + OH⁻

2. **Ese OH⁻ cae en un vaso con HCOOH**, que es un ácido: tiene un H que dar. Así que **cada OH⁻ que entra le quita el H a un HCOOH**, que se convierte en HCOO⁻, y el OH⁻ se hace agua:

**Reacción** HCOOH + OH⁻ → HCOO⁻ + H₂O

3. **¿Por qué va del todo (→)?** Su K es Ka/Kw = 10⁻³·⁷⁴ / 10⁻¹⁴ = 10¹⁰·²⁶ = 1,8·10¹⁰. Es enorme: va hasta que se acaba el OH⁻.
4. **El Na⁺ no hace nada.**

Resultado: la NaOH **quita HCOOH y fabrica HCOO⁻**. Hay más base y menos ácido, así que el pH **sube**, pero poco, porque el OH⁻ no se queda suelto.

**⑤ La tabla en mmol y cuánta NaOH hace falta.** No sé cuánta NaOH echar: la llamo **y mmol**. Cada OH⁻ gasta un HCOOH y fabrica un HCOO⁻:

| | HCOOH | OH⁻ (de la NaOH) | HCOO⁻ |
|---|---|---|---|
| Antes (mmol) | 1,56 | y | 1,80 |
| Reacciona | −y | −y | +y |
| **Después** | **1,56 − y** | **0** | **1,80 + y** |

Sigue habiendo de los dos: sigue siendo un **tampón**, y vale Henderson-Hasselbalch.

**Ahora Henderson-Hasselbalch con pH 4,00, y despejo y paso a paso** (igual que en el P10-15):

$$4{,}00 = 3{,}74 + \log\dfrac{1{,}80 + y}{1{,}56 - y}$$

1. Paso el 3,74 restando: log[(1,80 + y)/(1,56 − y)] = 4,00 − 3,74 = **0,26**.
2. Quito el log haciendo 10 elevado a los dos lados: (1,80 + y)/(1,56 − y) = 10⁰·²⁶ = **1,820**.
3. El (1,56 − y) está dividiendo, así que lo paso multiplicando: 1,80 + y = 1,820 · (1,56 − y).
4. Reparto el 1,820: 1,820 · 1,56 = 2,839, y 1,820 · y = 1,820·y → 1,80 + y = 2,839 − 1,820·y.
5. Junto las y a la izquierda: sumo 1,820·y a los dos lados → 1,80 + y + 1,820·y = 2,839 → 1,80 + **2,820·y** = 2,839.
6. Junto los números a la derecha: resto 1,80 a los dos lados → 2,820·y = 2,839 − 1,80 = **1,039**.
7. Paso el 2,820 dividiendo: y = 1,039 / 2,820 = **0,368 mmol de NaOH**.

$$y = \dfrac{1{,}039}{2{,}820} = 0{,}368\ \text{mmol}$$

**De mmol a mL:** la NaOH es 0,10 M, es decir, 0,10 mmol en cada mL. Para 0,368 mmol hacen falta 0,368 / 0,10 = **3,7 mL**.

**Compruebo:**
1. Quedan 1,56 − 0,368 = **1,192 mmol de HCOOH** y 1,80 + 0,368 = **2,168 mmol de HCOO⁻**.
2. 2,168 / 1,192 = 1,82 → log 1,82 = 0,26.
3. pH = 3,74 + 0,26 = **4,00** ✔.

**¿Tiene sentido?** Para subir el pH hay que echar base ✔, y como solo sube 0,20, hace falta poca: 0,368 mmol frente a los 1,56 de HCOOH que hay.

RESULTADO: **a) pH = 3,80 · b) Π = 2,10 atm · c) 3,7 mL de NaOH 0,10 M**

**Lo que tienes que llevarte:**
- **NaOH a un tampón: resta del ácido y suma a la base.**
- **Para la Π de un tampón:** ácido + base + el catión de la sal (el ácido débil casi no se rompe: compruébalo con el pH).

##### P10-17 · Primera convocatoria, 7 de febrero de 2014 (ej. 4) · KH₂PO₄ + K₂HPO₄: pH, todas las especies y Π

[[SOL 47:129-357]]

[[IMG img/t10_P10-17.svg 100%]]

### Los detalles del enunciado

- **«25,0 mL de KH₂PO₄ 0,320 M»**: una sal que en el agua da K⁺ y **H₂PO₄⁻** (el ácido de la pareja).
- **«y 35,0 mL de K₂HPO₄ 0,291 M»**: otra sal, que da 2 K⁺ y **HPO₄²⁻** (la base de la pareja).
- **«el pH»**: el de la mezcla.
- **«las concentraciones de todas las especies»**: **todo** lo que hay en el vaso. Eso incluye las dos que he echado (H₂PO₄⁻ y HPO₄²⁻), los de los extremos de la fila (H₃PO₄ y PO₄³⁻, que salen en cantidades muy pequeñas), el K⁺, y el H₃O⁺ y el OH⁻ del agua.
- **«Ka1 = 7,5·10⁻³, Ka2 = 6,2·10⁻⁸, Ka3 = 4,2·10⁻¹³»**: la Ka2 es para el pH. La Ka1 y la Ka3 sirven para sacar los de los extremos.
- **«la presión osmótica a 37 °C»**: la Π de la mezcla. T = 37 + 273,15 = 310,15 K.

**Datos:** KH₂PO₄ 0,320 M, 25,0 mL · K₂HPO₄ 0,291 M, 35,0 mL · Ka1, Ka2, Ka3 · 37 °C. **Me piden:** pH, la concentración de cada especie y la Π.

**Antes de nada: aquí solo hay UN vaso** (la mezcla), pero me piden **tres cosas** de él:

| Qué me piden | Qué uso |
|---|---|
| el pH | Henderson-Hasselbalch con el pKa2 |
| las especies | el [H₃O⁺] dentro de cada Ka |
| la Π | la suma de todas las especies |

**Lo que vamos a hacer:**
- ① Los mmol de cada sal, cómo se rompen y las concentraciones en los 60,0 mL.
- ② El pH, con Henderson-Hasselbalch, y ③ el [H₃O⁺].
- ④ El H₃PO₄, con la Ka1. ⑤ El PO₄³⁻, con la Ka3. ⑥ El OH⁻, con la Kw.
- ⑦ La Π.

[[PLAN
8,00 mmol H₂PO₄⁻ + 10,19 mmol HPO₄²⁻ en 60,0 mL --[① ÷ 60,0 mL]--> 0,133 M y 0,170 M --[② H-H con pKa2]--> !pH 7,31 --[③ 10^−pH]--> [H₃O⁺] = 4,9·10⁻⁸ M
[H₃O⁺] --[④ despejo de la Ka1]--> !H₃PO₄ 8,7·10⁻⁷ M --[⑤ despejo de la Ka3]--> !PO₄³⁻ 1,46·10⁻⁶ M
todas las especies --[⑦ suma = 0,776 M · Π = c·R·T]--> !Π = 19,7 atm
]]

#### 🧪 ① Mezclo las dos sales

[[IMG img/t10_P10-17_L1.svg 100%]]

**Cuántos mmol echo de cada sal** (mL × M = mmol):
- KH₂PO₄: 25,0 mL · 0,320 M = **8,00 mmol**.
- K₂HPO₄: 35,0 mL · 0,291 M = **10,19 mmol**.

**Cómo se rompen** (→, enteras, porque son sales):

**Reacción** KH₂PO₄ → K⁺ + H₂PO₄⁻

**Reacción** K₂HPO₄ → 2 K⁺ + HPO₄²⁻

Por tanto:
- **H₂PO₄⁻:** 8,00 mmol (uno por cada KH₂PO₄).
- **HPO₄²⁻:** 10,19 mmol (uno por cada K₂HPO₄).
- **K⁺:** 8,00 (del KH₂PO₄) + 2 · 10,19 (el K₂HPO₄ da **dos** cada uno) = 8,00 + 20,38 = **28,38 mmol**.

**Las concentraciones** (mmol ÷ mL = M). El volumen total es 25,0 + 35,0 = 60,0 mL:
- [H₂PO₄⁻] = 8,00 / 60,0 = **0,133 M**.
- [HPO₄²⁻] = 10,19 / 60,0 = **0,170 M**.
- [K⁺] = 28,38 / 60,0 = **0,473 M**.

**¿Reaccionan al mezclarlos?** El H₂PO₄⁻ y el HPO₄²⁻ se diferencian en **un** H (el 2.º): son la misma pareja, así que **no reaccionan**. Es un **tampón**.

#### ② y ③ El pH y el H₃O⁺

**El pKa que toca:** la pareja H₂PO₄⁻ / HPO₄²⁻ es la del **2.º H** (como en el P10-14), así que va la Ka2:

$$\text{p}K_{a2} = -\log(6{,}2\cdot 10^{-8}) = 7{,}21$$

**Henderson-Hasselbalch directo** (como el profesor en el 10.7). Arriba la base (HPO₄²⁻), abajo el ácido (H₂PO₄⁻):

$$\text{pH} = 7{,}21 + \log\dfrac{0{,}170}{0{,}133} = 7{,}21 + 0{,}11 = 7{,}31$$

1. Divido: 0,170 / 0,133 = 1,27.
2. log 1,27 = 0,11.
3. pH = 7,21 + 0,11 = **7,31**.

**¿Tiene sentido?** Hay algo más de base que de ácido, así que el pH queda un poco por encima del pKa2 ✔.

**③ El [H₃O⁺]:** es al revés que el pH. Si pH = −log[H₃O⁺], entonces [H₃O⁺] = 10 elevado a menos el pH:

$$[\text{H}_3\text{O}^+] = 10^{-7{,}31} = 4{,}9\cdot 10^{-8}\ \text{M}$$

#### 🧪 ④ ⑤ ⑥ Las especies «raras»

[[IMG img/t10_P10-17_L2.svg 100%]]

**¿Por qué hay H₃PO₄ y PO₄³⁻ si no los he echado?** Porque en el vaso **todo se mueve un poquito**:
- Algún H₂PO₄⁻ **coge** un H y se hace H₃PO₄.
- Algún HPO₄²⁻ **suelta** su H y se hace PO₄³⁻.

Son poquísimos, pero el examen pide cuánto hay. **La idea clave** (la del profesor en el Ejercicio 10.6): **cada Ka se cumple siempre** en el vaso, porque sus tres especies están ahí. Conozco dos de las tres (la del medio y el H₃O⁺), así que **despejo la que falta**.

**¿Y no cambian el 0,133 y el 0,170?** No. Lo que pasa a H₃PO₄ o a PO₄³⁻ es tan poco (ahora lo verás: millonésimas) que el [H₂PO₄⁻] y el [HPO₄²⁻] se quedan como estaban. Es el «[ ] = [ ]₀» del profesor en el 10.6.

**④ El H₃PO₄, con la Ka1.** La Ka1 es la del 1.er H, la que une al H₃PO₄ con el H₂PO₄⁻:

**Reacción** H₃PO₄ + H₂O ⇌ H₂PO₄⁻ + H₃O⁺

$$K_{a1} = \dfrac{[\text{H}_2\text{PO}_4^-]\cdot[\text{H}_3\text{O}^+]}{[\text{H}_3\text{PO}_4]}$$

Lo que busco ([H₃PO₄]) está **abajo**. Lo despejo:
1. Paso el [H₃PO₄] multiplicando al otro lado: Ka1 · [H₃PO₄] = [H₂PO₄⁻] · [H₃O⁺].
2. Paso la Ka1 dividiendo: [H₃PO₄] = [H₂PO₄⁻] · [H₃O⁺] / Ka1.

$$[\text{H}_3\text{PO}_4] = \dfrac{[\text{H}_2\text{PO}_4^-]\cdot[\text{H}_3\text{O}^+]}{K_{a1}} = \dfrac{0{,}133\cdot 4{,}9\cdot 10^{-8}}{7{,}5\cdot 10^{-3}} = 8{,}7\cdot 10^{-7}\ \text{M}$$

1. Arriba: 0,133 · 4,9·10⁻⁸ = 6,52·10⁻⁹.
2. Divido: 6,52·10⁻⁹ / 7,5·10⁻³ = **8,7·10⁻⁷ M**.

**¿Tiene sentido?** 0,133 / 8,7·10⁻⁷ ≈ 150 000: hay **1 H₃PO₄ por cada 150 000 H₂PO₄⁻**. Casi nada ✔. Es lógico: el pH (7,31) está muy lejos del pKa1 (2,12), y a ese pH el H₂PO₄⁻ casi no quiere coger un H.

**⑤ El PO₄³⁻, con la Ka3.** La Ka3 es la del 3.er H, la que une al HPO₄²⁻ con el PO₄³⁻:

**Reacción** HPO₄²⁻ + H₂O ⇌ PO₄³⁻ + H₃O⁺

$$K_{a3} = \dfrac{[\text{PO}_4^{3-}]\cdot[\text{H}_3\text{O}^+]}{[\text{HPO}_4^{2-}]}$$

Ahora lo que busco ([PO₄³⁻]) está **arriba**. Lo despejo:
1. Paso el [HPO₄²⁻] multiplicando al otro lado: Ka3 · [HPO₄²⁻] = [PO₄³⁻] · [H₃O⁺].
2. Paso el [H₃O⁺] dividiendo: [PO₄³⁻] = Ka3 · [HPO₄²⁻] / [H₃O⁺].

$$[\text{PO}_4^{3-}] = \dfrac{K_{a3}\cdot[\text{HPO}_4^{2-}]}{[\text{H}_3\text{O}^+]} = \dfrac{4{,}2\cdot 10^{-13}\cdot 0{,}170}{4{,}9\cdot 10^{-8}} = 1{,}46\cdot 10^{-6}\ \text{M}$$

1. Arriba: 4,2·10⁻¹³ · 0,170 = 7,14·10⁻¹⁴.
2. Divido: 7,14·10⁻¹⁴ / 4,9·10⁻⁸ = **1,46·10⁻⁶ M**.

**¿Tiene sentido?** 0,170 / 1,46·10⁻⁶ ≈ 116 000: hay **1 PO₄³⁻ por cada 116 000 HPO₄²⁻** ✔.

**⑥ El OH⁻, con la Kw.** En cualquier agua se cumple [H₃O⁺] · [OH⁻] = Kw = 1,0·10⁻¹⁴. Paso el [H₃O⁺] dividiendo:

$$[\text{OH}^-] = \dfrac{K_w}{[\text{H}_3\text{O}^+]} = \dfrac{1{,}0\cdot 10^{-14}}{4{,}9\cdot 10^{-8}} = 2{,}0\cdot 10^{-7}\ \text{M}$$

(El profesor da 2,04·10⁻⁷: es lo mismo con un decimal más.)

**Todas juntas** (de más a menos):

| Especie | Concentración (M) | De dónde sale |
|---|---|---|
| K⁺ | 0,473 | de las dos sales |
| HPO₄²⁻ | 0,170 | del K₂HPO₄ |
| H₂PO₄⁻ | 0,133 | del KH₂PO₄ |
| PO₄³⁻ | 1,46·10⁻⁶ | Ka3 |
| H₃PO₄ | 8,7·10⁻⁷ | Ka1 |
| OH⁻ | 2,0·10⁻⁷ | Kw |
| H₃O⁺ | 4,9·10⁻⁸ | del pH |

#### ⑦ La presión osmótica

Para la Π cuenta **todo lo disuelto**, así que sumo la columna de la tabla. Los cuatro de abajo son millonésimas: no cambian la suma.
1. 0,473 + 0,170 + 0,133 = **0,776 M**.
2. Π = c · R · T, con R = 0,08206 atm·L/(mol·K) (la constante de los gases) y T = 310,15 K.

$$\Pi = c\cdot R\cdot T = 0{,}776\cdot 0{,}08206\cdot 310{,}15 = 19{,}7\ \text{atm}$$

1. 0,776 · 0,08206 = 0,06368.
2. 0,06368 · 310,15 = **19,7 atm**.

**Ojo con el K⁺:** es lo que más pesa en la Π (0,473 de 0,776). Si te olvidas de que el K₂HPO₄ da **dos** K⁺, te sale mal.

RESULTADO: **pH = 7,31 · [H₃PO₄] = 8,7·10⁻⁷ · [H₂PO₄⁻] = 0,133 · [HPO₄²⁻] = 0,170 · [PO₄³⁻] = 1,46·10⁻⁶ · [K⁺] = 0,473 · [H₃O⁺] = 4,9·10⁻⁸ · [OH⁻] = 2,0·10⁻⁷ M · Π = 19,7 atm**

**Lo que tienes que llevarte:**
- **Especies raras de un tampón:** el H₃O⁺ en la Ka de «al lado».
- **El K₂HPO₄ aporta dos K⁺.** En la Π cuentan.
- **Cada Ka se cumple siempre:** conozco dos de sus tres especies → despejo la tercera.

##### P10-18 · Segundo parcial, 14 de enero de 2014 (ej. 2) · Fórmico y formiato: cada uno, la mezcla, y HCl o NaOH para pH 4

[[SOL 43:415-524]]

[[IMG img/t10_P10-18.svg 100%]]

### Los detalles del enunciado

- **«ácido fórmico 0,052 M (pKa = 3,74)»**: HCOOH, un **ácido débil** (el mismo del P10-16).
- **«y otra de formiato sódico 0,060 M»**: HCOONa, una sal que da Na⁺ y HCOO⁻, la **base** de la pareja.
- **«a) el pH de cada una de las disoluciones por separado»**: cada botella sola, como en el Tipo A.
- **«b) …cuando se mezclan 30 mL de la primera y 20 mL de la segunda»**: un tercer vaso con las dos cosas.
- **«c) ¿HCl 0,10 M o NaOH 0,10 M… para tener un pH de 4,00?»**: no me dicen cuál de los dos. **Primero tengo que decidir** si hay que subir o bajar el pH, y luego calcular cuánto.

**Datos:** HCOOH 0,052 M · HCOONa 0,060 M · pKa = 3,74 · 30 mL + 20 mL · HCl o NaOH 0,10 M · pH final 4,00. **Me piden:** el pH de cada disolución y de la mezcla, y qué echar y cuánto.

**Antes de nada: son CUATRO momentos distintos.** Es casi igual que el P10-15, pero con fórmico:

| Momento | Qué tiene | Qué es | Cómo se hace |
|---|---|---|---|
| **Vaso 1** | solo HCOOH 0,052 M | un ácido débil | tabla con la Ka |
| **Vaso 2** | solo HCOONa 0,060 M | una base débil (el HCOO⁻) | tabla con la Kb |
| **Vaso 3** | 30 mL del 1 + 20 mL del 2 | un tampón | Henderson-Hasselbalch |
| **Momento 4** | vaso 3 + HCl o NaOH | el tampón «comiéndoselo» | decidir cuál + tabla en mmol + Henderson-Hasselbalch al revés |

**Lo que vamos a hacer:**
- Vaso 1: la Ka y la tabla (①).
- Vaso 2: la Kb y la tabla (②).
- Vaso 3: los mmol y el pH (③).
- Momento 4: ¿HCl o NaOH? (④), y la tabla en mmol y cuánto hace falta (⑤).

[[PLAN
Vaso 1: HCOOH 0,052 M --[① Ka = 10^−3,74 · tabla, x = √(Ka·c)]--> [H₃O⁺] = 3,08·10⁻³ M --[pH = −log]--> !pH 2,51
Vaso 2: HCOO⁻ 0,060 M --[② Kb = Kw/Ka · tabla, x = √(Kb·c)]--> [OH⁻] = 1,82·10⁻⁶ M --[pH = 14 − pOH]--> !pH 8,26
Vaso 3: 1,56 mmol HCOOH + 1,20 mmol HCOO⁻ --[③ H-H: 3,74 + log(1,20/1,56)]--> !pH 3,63
Momento 4: 3,63 < 4,00 --[④ hay que subir → NaOH · ⑤ H-H con pH 4,00]--> y = 0,581 mmol --[÷ 0,10 M]--> !5,8 mL de NaOH
]]

#### 🧪 Vaso 1 · El ácido fórmico solo

[[IMG img/t10_P10-18_L1.svg 100%]]

**① Su Ka.** Ka = 10 elevado a menos el pKa:

$$K_a = 10^{-3{,}74} = 1{,}82\cdot 10^{-4}$$

**La tabla** (como el profesor en los Ejercicios 10.1 y 10.3):

**Reacción** HCOOH + H₂O ⇌ HCOO⁻ + H₃O⁺

| | HCOOH | HCOO⁻ | H₃O⁺ |
|---|---|---|---|
| Inicio (M) | 0,052 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,052 − x** | **x** | **x** |

$$K_a = \dfrac{[\text{HCOO}^{-}]\cdot[\text{H}_{3}\text{O}^{+}]}{[\text{HCOOH}]} = \dfrac{x\cdot x}{0{,}052 - x} = 1{,}82\cdot 10^{-4}$$

**¿Quito la x de «0,052 − x»?** La regla del profesor: sí, si c es más de 100 veces la K. 100·Ka = 100 · 1,82·10⁻⁴ = 0,0182, y 0,052 es mayor ✔ (aunque por poco: solo unas 3 veces). La quito: 0,052 − x ≈ 0,052. Queda x²/0,052 = 1,82·10⁻⁴:
1. Paso el 0,052 multiplicando: x² = 1,82·10⁻⁴ · 0,052 = 9,46·10⁻⁶.
2. Hago la raíz: x = √(9,46·10⁻⁶) = **3,08·10⁻³ M** = [H₃O⁺].

$$\text{pH} = -\log(3{,}08\cdot 10^{-3}) = 2{,}51$$

**¿Tiene sentido?** Es un ácido, así que el pH es menor que 7 ✔. Se ha roto 3,08·10⁻³/0,052 = 0,059, el 6 %: **1 de cada 17**. Es más que en otros problemas porque el fórmico es más fuerte que el acético (Ka más grande) y está más diluido.

(Si no quitaras la x y lo hicieras de 2.º grado, saldría pH 2,52. El profesor da **2,51**, que es lo que sale quitándola: por eso lo hago así.)

#### 🧪 Vaso 2 · El formiato sódico solo (otro vaso, empiezo de cero)

[[IMG img/t10_P10-18_L2.svg 100%]]

**La sal se rompe entera** (→):

**Reacción** HCOONa → Na⁺ + HCOO⁻

Queda **0,060 M de HCOO⁻** y 0,060 M de Na⁺. El Na⁺ no hace nada (Paso 4 del Tipo A).

**② El HCOO⁻ es una base débil:** le quita un H al agua y deja un OH⁻. Su Kb sale de la Ka de su pareja:

$$K_b = \dfrac{K_w}{K_a} = \dfrac{1{,}0\cdot 10^{-14}}{1{,}82\cdot 10^{-4}} = 5{,}5\cdot 10^{-11}$$

(O así: pKb = 14 − 3,74 = 10,26 → Kb = 10⁻¹⁰·²⁶ = 5,5·10⁻¹¹. Sale lo mismo.)

**La tabla** (como el profesor en el Ejercicio 10.3):

**Reacción** HCOO⁻ + H₂O ⇌ HCOOH + OH⁻

| | HCOO⁻ | HCOOH | OH⁻ |
|---|---|---|---|
| Inicio (M) | 0,060 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,060 − x** | **x** | **x** |

$$K_b = \dfrac{[\text{HCOOH}]\cdot[\text{OH}^{-}]}{[\text{HCOO}^{-}]} = \dfrac{x\cdot x}{0{,}060 - x} = 5{,}5\cdot 10^{-11}$$

**¿Quito la x?** Sí: 100·Kb = 5,5·10⁻⁹, y 0,060 es muchísimo mayor. Queda x²/0,060 = 5,5·10⁻¹¹:
1. Paso el 0,060 multiplicando: x² = 5,5·10⁻¹¹ · 0,060 = 3,30·10⁻¹².
2. Hago la raíz: x = √(3,30·10⁻¹²) = **1,82·10⁻⁶ M**.

**Ojo:** la x es el **[OH⁻]**. Primero el pOH y luego el pH:
1. pOH = −log(1,82·10⁻⁶) = 5,74.
2. pH = 14 − 5,74 = **8,26**.

**¿Tiene sentido?** Es una base, así que el pH es mayor que 7 ✔. Solo lo hace 1 de cada 33 000 HCOO⁻.

#### 🧪 Vaso 3 · Mezclo 30 mL del vaso 1 con 20 mL del vaso 2

[[IMG img/t10_P10-18_L3.svg 100%]]

**③ Cuántos mmol echo de cada uno** (mL × M = mmol):
- Del vaso 1: 30 mL · 0,052 M = **1,56 mmol de HCOOH**.
- Del vaso 2: 20 mL · 0,060 M = **1,20 mmol de HCOO⁻** (y 1,20 de Na⁺, que no hace nada).

El volumen total es 30 + 20 = 50 mL.

**¿Reaccionan?** No: HCOOH y HCOO⁻ son la misma pareja (se diferencian en un H). Es un **tampón**.

**El pH, con Henderson-Hasselbalch directo** (como el profesor en el 10.7). Arriba la base (HCOO⁻), abajo el ácido (HCOOH), en mmol:

$$\text{pH} = 3{,}74 + \log\dfrac{1{,}20}{1{,}56}$$

1. Divido: 1,20 / 1,56 = 0,769.
2. log 0,769 = **−0,11**. Sale negativo porque el número es menor que 1: hay menos base que ácido.
3. pH = 3,74 + (−0,11) = 3,74 − 0,11 = **3,63**.

**¿Tiene sentido?** Hay más ácido (1,56) que base (1,20), así que el pH queda por **debajo** del pKa (3,63 < 3,74) ✔.

#### 🧪 Momento 4 · ¿HCl o NaOH? Y cuánto

[[IMG img/t10_P10-18_L4.svg 100%]]

**④ Primero decido: ¿subir o bajar?**
- Ahora estoy en pH **3,63** y quiero **4,00**: hay que **subir** el pH.
- Para subir el pH hay que echar una **base** → **NaOH**.
- Si echara HCl, el pH bajaría todavía más (como en el P10-15), y me alejaría.

Otra forma de verlo: quiero pH 4,00, que está **por encima** del pKa (3,74). Para eso tiene que haber **más base que ácido**. Ahora hay más ácido (1,56 frente a 1,20), así que tengo que convertir ácido en base, y eso lo hace la NaOH.

**Qué hace la NaOH** (lo mismo que en el P10-16; lo verás a fondo en el Tipo C):
1. Se rompe entera: NaOH → Na⁺ + OH⁻.
2. Cada OH⁻ le quita el H a un HCOOH, del todo (→):

**Reacción** HCOOH + OH⁻ → HCOO⁻ + H₂O

3. El Na⁺ no hace nada.

**⑤ La tabla en mmol y cuánta NaOH hace falta.** La NaOH que echo la llamo **y mmol**:

| | HCOOH | OH⁻ (de la NaOH) | HCOO⁻ |
|---|---|---|---|
| Antes (mmol) | 1,56 | y | 1,20 |
| Reacciona | −y | −y | +y |
| **Después** | **1,56 − y** | **0** | **1,20 + y** |

**Henderson-Hasselbalch con pH 4,00, y despejo y paso a paso:**

$$4{,}00 = 3{,}74 + \log\dfrac{1{,}20 + y}{1{,}56 - y}$$

1. Paso el 3,74 restando: log[(1,20 + y)/(1,56 − y)] = 4,00 − 3,74 = **0,26**.
2. Quito el log con 10 elevado a: (1,20 + y)/(1,56 − y) = 10⁰·²⁶ = **1,820**.
3. Paso el (1,56 − y) multiplicando: 1,20 + y = 1,820 · (1,56 − y).
4. Reparto el 1,820: 1,820 · 1,56 = 2,839 → 1,20 + y = 2,839 − 1,820·y.
5. Junto las y a la izquierda: sumo 1,820·y a los dos lados → 1,20 + **2,820·y** = 2,839.
6. Junto los números a la derecha: resto 1,20 → 2,820·y = 2,839 − 1,20 = **1,639**.
7. Paso el 2,820 dividiendo: y = 1,639 / 2,820 = **0,581 mmol de NaOH**.

**De mmol a mL:** NaOH 0,10 M son 0,10 mmol en cada mL → 0,581 / 0,10 = **5,8 mL**.

**Compruebo:**
1. Quedan 1,56 − 0,581 = **0,979 mmol de HCOOH** y 1,20 + 0,581 = **1,781 mmol de HCOO⁻**.
2. 1,781 / 0,979 = 1,82 → log 1,82 = 0,26.
3. pH = 3,74 + 0,26 = **4,00** ✔.

**¿Tiene sentido?** Ahora hay más base que ácido, y el pH queda por encima del pKa (4,00 > 3,74) ✔. Comparado con el P10-16 (mismo fórmico, mismo objetivo), hace falta más NaOH (0,581 frente a 0,368 mmol) porque aquí se empieza más abajo (3,63 frente a 3,80).

RESULTADO: **pH(HCOOH) = 2,51 · pH(HCOONa) = 8,26 · pH(mezcla) = 3,63 · hay que echar NaOH: 5,8 mL de NaOH 0,10 M**

**Lo que tienes que llevarte:**
- **¿Subir o bajar?** Compara el pH que tienes con el que quieres antes de elegir HCl o NaOH.
- **Para subir el pH de un tampón → NaOH; para bajarlo → HCl.** Lo mismo con el pKa: pH > pKa pide más base que ácido.

##### P10-19 · Primera convocatoria de 2013 (el PDF pone «4 de febrero de 2012») (ej. 3) y 3ª convocatoria, 11 de diciembre de 2013 (ej. 3) · H₃PO₄ y KH₂PO₄: cada uno, la mezcla y su Π

[[SOL 35:115-288]]

[[IMG img/t10_P10-19.svg 100%]]

### Los detalles del enunciado

- **«dos disoluciones independientes de 250 mL cada una»**: dos vasos distintos, cada uno de 250 mL.
- **«una disolviendo 15,00 g de KH₂PO₄»**: pesas 15,00 g del sólido y lo disuelves en agua hasta 250 mL. El KH₂PO₄ da K⁺ y **H₂PO₄⁻**.
- **«y otra diluyendo 5,00 mL de H₃PO₄ (densidad 1,88 g/mL, riqueza 85 %)»**: el H₃PO₄ (ácido fosfórico) viene en una botella **concentrada**, que no es ácido puro:
  - **«densidad 1,88 g/mL»**: cada mL del líquido de la botella pesa 1,88 g.
  - **«riqueza 85 %»**: de cada 100 g de ese líquido, 85 g son H₃PO₄ y el resto es agua.
  - Tomas 5,00 mL de esa botella y los llevas con agua hasta 250 mL.
- **«a) el pH de cada disolución»**: cada vaso por separado.
- **«b) …mezclando las dos disoluciones iniciales»**: junto los dos vasos enteros: 250 + 250 = 500 mL.
- **«c) la presión osmótica a 25 °C de esta última»**: la Π de la mezcla. (La 3.ª convocatoria de 2013 es igual, pero sin la Π.)
- **«M(KH₂PO₄) = 136,09 g/mol; H₃PO₄: Ka1 = 7,5·10⁻³, Ka2 = 6,2·10⁻⁸, Ka3 = 4,2·10⁻¹³»**: lo que pesa un mol de KH₂PO₄, y las Ka del fosfórico. Lo que pesa un mol de H₃PO₄ no lo da: se saca sumando los átomos (97,99 g/mol).

**Datos:** 15,00 g KH₂PO₄ en 250 mL · 5,00 mL de H₃PO₄ (1,88 g/mL, 85 %) en 250 mL · Ka1 = 7,5·10⁻³ · Ka2 = 6,2·10⁻⁸ · 25 °C. **Me piden:** el pH de cada una, el de la mezcla y la Π de la mezcla.

**Antes de nada: son TRES vasos distintos.** Cada uno es un problema pequeño:

| Vaso | Qué tiene | Qué es | Cómo se hace |
|---|---|---|---|
| **Vaso 1** | solo H₃PO₄ | un ácido débil (no tanto: Ka1 grande) | tabla con la Ka1, de 2.º grado |
| **Vaso 2** | solo KH₂PO₄ | un anfótero (el H₂PO₄⁻) | media de los dos pKa |
| **Vaso 3** | los dos enteros juntos | un tampón | Henderson-Hasselbalch con el pKa1 |

**Lo que vamos a hacer:**
- Vaso 1: la concentración (①), la tabla y el pH (②).
- Vaso 2: la concentración (③) y el pH con la media de los pKa (④).
- Vaso 3: las concentraciones en 500 mL (⑤), el pH (⑥) y la Π (⑦).

[[PLAN
Vaso 1: 5,00 mL · 1,88 g/mL · 0,85 --[① ÷ 97,99 g/mol ÷ 0,250 L]--> H₃PO₄ 0,326 M --[② tabla con Ka1, 2.º grado]--> [H₃O⁺] = 0,0459 M --[pH = −log]--> !pH 1,34
Vaso 2: 15,00 g --[③ ÷ 136,09 g/mol ÷ 0,250 L]--> H₂PO₄⁻ 0,441 M --[④ anfótero: (2,12 + 7,21)/2]--> !pH 4,67
Vaso 3: 0,163 M H₃PO₄ + 0,220 M H₂PO₄⁻ --[⑥ H-H con pKa1]--> !pH 2,25 --[⑦ suma 0,604 M · Π = c·R·T]--> !Π = 14,8 atm
]]

#### 🧪 Vaso 1 · El H₃PO₄ solo

[[IMG img/t10_P10-19_L1.svg 100%]]

**① Su concentración, paso a paso** (de mL de la botella a mol/L):
1. **Cuánto pesa lo que tomo:** 5,00 mL · 1,88 g/mL = **9,40 g** de líquido. (La densidad dice cuántos g pesa cada mL.)
2. **Cuánto de eso es H₃PO₄:** solo el 85 %, así que 9,40 · 0,85 = **7,99 g de H₃PO₄**. El resto es agua.
3. **Lo que pesa un mol de H₃PO₄:** 3 H + 1 P + 4 O = 3 · 1,008 + 30,974 + 4 · 15,999 = 3,024 + 30,974 + 63,996 = **97,99 g/mol**.
4. **Cuántos mol son:** 7,99 / 97,99 = **0,0815 mol**.
5. **En cuánto volumen:** 250 mL = 0,250 L → 0,0815 / 0,250 = **0,326 M**.

$$[\text{H}_3\text{PO}_4] = \dfrac{5{,}00\cdot 1{,}88\cdot 0{,}85\,/\,97{,}99}{0{,}250} = \dfrac{0{,}0815}{0{,}250} = 0{,}326\ \text{M}$$

**② La tabla** (como el profesor en el Ejercicio 10.1). Para el pH solo cuenta el **1.er H** (Ka1): el 2.º se suelta muchísimo menos (Ka2 es 100 000 veces más pequeña) y el H₃O⁺ que ya ha soltado el 1.º lo frena.

**Reacción** H₃PO₄ + H₂O ⇌ H₂PO₄⁻ + H₃O⁺

| | H₃PO₄ | H₂PO₄⁻ | H₃O⁺ |
|---|---|---|---|
| Inicio (M) | 0,326 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,326 − x** | **x** | **x** |

$$K_{a1} = \dfrac{[\text{H}_{2}\text{PO}_{4}^{-}]\cdot[\text{H}_{3}\text{O}^{+}]}{[\text{H}_{3}\text{PO}_{4}]} = \dfrac{x\cdot x}{0{,}326 - x} = 7{,}5\cdot 10^{-3}$$

**¿Quito la x de «0,326 − x»?** La regla del profesor: solo si c es más de 100 veces la K. 100·Ka1 = 100 · 7,5·10⁻³ = **0,75**, y c = 0,326 es **menor**. ✘ **No la quito**: el H₃PO₄ se rompe bastante y la x no es despreciable. Toca la ecuación de 2.º grado.

**Monto la ecuación de 2.º grado:**
1. Paso el (0,326 − x) multiplicando: x² = 7,5·10⁻³ · (0,326 − x).
2. Reparto: x² = 7,5·10⁻³ · 0,326 − 7,5·10⁻³·x = 2,445·10⁻³ − 7,5·10⁻³·x.
3. Lo paso todo a la izquierda: **x² + 7,5·10⁻³·x − 2,445·10⁻³ = 0**.

Es de la forma a·x² + b·x + c = 0, con **a = 1**, **b = 7,5·10⁻³** y **c = −2,445·10⁻³**. La fórmula es x = [−b + √(b² − 4·a·c)] / (2·a). Me quedo con el **+**, porque con el − la x saldría negativa, y una concentración no puede ser negativa.

**Cada trozo de la fórmula:**
1. b² = (7,5·10⁻³)² = 5,625·10⁻⁵.
2. 4·a·c = 4 · 1 · (−2,445·10⁻³) = −9,78·10⁻³. Al restarlo, el menos con menos da más: b² − 4·a·c = 5,625·10⁻⁵ + 9,78·10⁻³ = **9,84·10⁻³**.
3. La raíz: √(9,84·10⁻³) = **0,0992**.
4. −b + raíz: −0,0075 + 0,0992 = 0,0917.
5. Divido entre 2·a = 2: x = 0,0917 / 2 = **0,0459 M** = [H₃O⁺].

$$x = \dfrac{-7{,}5\cdot 10^{-3} + \sqrt{(7{,}5\cdot 10^{-3})^2 + 4\cdot 7{,}5\cdot 10^{-3}\cdot 0{,}326}}{2} = 0{,}0459\ \text{M}$$

$$\text{pH} = -\log(0{,}0459) = 1{,}34$$

**¿Tiene sentido?** Es un ácido y el pH es muy bajo ✔. Se ha roto 0,0459/0,326 = 0,14, el 14 %: **1 de cada 7**. Es mucho, y por eso no se podía quitar la x. (Si la hubiera quitado: x = √(7,5·10⁻³ · 0,326) = 0,0494 → pH 1,31. Daría un poco mal.)

#### 🧪 Vaso 2 · El KH₂PO₄ solo (otro vaso, empiezo de cero)

[[IMG img/t10_P10-19_L2.svg 100%]]

**③ Su concentración:**
1. **Cuántos mol son 15,00 g:** 15,00 / 136,09 = **0,1102 mol**.
2. **En 0,250 L:** 0,1102 / 0,250 = **0,441 M**.

**La sal se rompe entera** (→):

**Reacción** KH₂PO₄ → K⁺ + H₂PO₄⁻

Queda **0,441 M de H₂PO₄⁻** y 0,441 M de K⁺. El K⁺ no hace nada.

**④ El H₂PO₄⁻ es un anfótero.** Mira la fila: H₃PO₄ → **H₂PO₄⁻** → HPO₄²⁻ → PO₄³⁻. Está **en medio** de los dos primeros pasos: puede dar un H (y hacerse HPO₄²⁻, con la Ka2) o coger uno (y volver a ser H₃PO₄, con la Ka1). Es el mismo caso que el P10-13 (vaso 2).

Los pKa que rodean al H₂PO₄⁻ son el **pKa1** (el paso de H₃PO₄ a H₂PO₄⁻) y el **pKa2** (de H₂PO₄⁻ a HPO₄²⁻):
- pKa1 = −log(7,5·10⁻³) = **2,12**.
- pKa2 = −log(6,2·10⁻⁸) = **7,21**.

(El pKa3 no se usa: es el paso de HPO₄²⁻ a PO₄³⁻, que no toca al H₂PO₄⁻.)

**La forma más corta (la del examen): la media de los dos pKa.** Unos H₂PO₄⁻ dan su H (eso baja el pH) y otros cogen uno (eso lo sube). Se compensan, y el pH se queda **justo a mitad de camino** entre los dos pKa. Es la fórmula de la diapositiva, y el profesor llega a ella al final del Ejercicio 10.5:

$$\text{pH} = \dfrac{\text{p}K_{a1} + \text{p}K_{a2}}{2} = \dfrac{2{,}12 + 7{,}21}{2} = \dfrac{9{,}33}{2} = 4{,}67$$

**🔎 Solo si quieres ver de dónde sale la media** (el método completo del profesor, Ejercicio 10.5). En el examen no hace falta: con la línea de arriba basta.

Las Ka (Ka = 10 elevado a menos el pKa): Ka1 = 10⁻²·¹² = 7,59·10⁻³ · Ka2 = 10⁻⁷·²¹ = 6,17·10⁻⁸.

Lo hago como el profesor (Ejercicio 10.5) y como en el P10-2: escribo lo que hace el H₂PO₄⁻ con el agua y lo sumo. Lo que sale a los dos lados (H₂O, H₃O⁺ y OH⁻) se tacha, y las K se multiplican:

| Qué pasa en el vaso | Reacción | K |
|---|---|---|
| unos H₂PO₄⁻ dan su H al agua | H₂PO₄⁻ + H₂O ⇌ HPO₄²⁻ + H₃O⁺ | Ka2 |
| otros H₂PO₄⁻ le quitan un H al agua | H₂PO₄⁻ + H₂O ⇌ H₃PO₄ + OH⁻ | Kb = Kw/Ka1 |
| el H₃O⁺ y el OH⁻ se encuentran y se hacen agua | H₃O⁺ + OH⁻ ⇌ H₂O + H₂O | 1/Kw |
| **sumadas** | **2 H₂PO₄⁻ ⇌ H₃PO₄ + HPO₄²⁻** | **Ka2 · (Kw/Ka1) · (1/Kw) = Ka2/Ka1** |

**Reacción** 2 H₂PO₄⁻ ⇌ H₃PO₄ + HPO₄²⁻

$$K = \dfrac{K_{a2}}{K_{a1}} = \dfrac{6{,}17\cdot 10^{-8}}{7{,}59\cdot 10^{-3}} = 8{,}13\cdot 10^{-6}$$

x = lo que se forma de H₃PO₄ (y de HPO₄²⁻, uno de cada); por cada uno se gastan **dos** H₂PO₄⁻ → −2x.

| | 2 H₂PO₄⁻ | H₃PO₄ | HPO₄²⁻ |
|---|---|---|---|
| Principio (M) | 0,441 | 0 | 0 |
| Cambio | −2x | +x | +x |
| **Equilibrio** | **0,441 − 2x** | **x** | **x** |

Escribo la K y hago la **raíz cuadrada a los dos lados** (arriba y abajo hay cuadrados):

$$8{,}13\cdot 10^{-6} = \dfrac{x^2}{(0{,}441 - 2x)^2} \;\Rightarrow\; 2{,}85\cdot 10^{-3} = \dfrac{x}{0{,}441 - 2x}$$

Paso el denominador multiplicando, reparto, junto las x y divido:

$$1{,}26\cdot 10^{-3} - 5{,}70\cdot 10^{-3}\,x = x \;\Rightarrow\; 1{,}26\cdot 10^{-3} = 1{,}006\,x \;\Rightarrow\; x = 1{,}25\cdot 10^{-3}\ \text{M}$$

**En el equilibrio:** [H₂PO₄⁻] = 0,441 − 2x = **0,438 M** · [H₃PO₄] = [HPO₄²⁻] = x = **1,25·10⁻³ M**. El H₂PO₄⁻ casi no se mueve.

Saco el H₃O⁺ de la Ka1, que ya tiene todo menos él (Ka1 = [H₂PO₄⁻]·[H₃O⁺] / [H₃PO₄]; paso el [H₃PO₄] multiplicando y el [H₂PO₄⁻] dividiendo):

$$[\text{H}_3\text{O}^+] = \dfrac{K_{a1}\cdot[\text{H}_{3}\text{PO}_{4}]}{[\text{H}_{2}\text{PO}_{4}^{-}]} = \dfrac{7{,}59\cdot 10^{-3}\cdot 1{,}25\cdot 10^{-3}}{0{,}438} = 2{,}16\cdot 10^{-5}\ \text{M} \;\Rightarrow\; \text{pH} = 4{,}67$$

Sale lo mismo que con la media: **pH = 4,67** ✔.

#### 🧪 Vaso 3 · Junto los dos vasos enteros

[[IMG img/t10_P10-19_L3.svg 100%]]

**⑤ Las concentraciones en la mezcla.** Junto 250 mL + 250 mL = **500 mL**. Los mol de cada cosa son los mismos que había, pero ahora están en el **doble** de volumen, así que cada concentración se queda en la **mitad**:
- H₃PO₄: 0,0815 mol / 0,500 L = **0,163 M** (es 0,326 / 2).
- H₂PO₄⁻: 0,1102 mol / 0,500 L = **0,220 M** (es 0,441 / 2).
- K⁺: igual que el H₂PO₄⁻, **0,220 M**.

**¿Reaccionan al mezclarlos?** El H₃PO₄ y el H₂PO₄⁻ se diferencian en **un** H (el 1.º): son la misma pareja, así que **no reaccionan**. Es un **tampón**.

**⑥ El pH, con Henderson-Hasselbalch directo** (como el profesor en el 10.7):
- **¿Qué pKa?** La pareja se diferencia en el **1.er H**, así que va el **pKa1 = 2,12** (como el H₂C₄H₄O₄ / HC₄H₄O₄⁻ del P10-13).
- **Arriba** va la que no tiene ese H, el H₂PO₄⁻. **Abajo**, el H₃PO₄.

$$\text{pH} = \text{p}K_{a1} + \log\dfrac{[\text{H}_2\text{PO}_4^-]}{[\text{H}_3\text{PO}_4]} = 2{,}12 + \log\dfrac{0{,}220}{0{,}163}$$

1. Divido: 0,220 / 0,163 = 1,35.
2. log 1,35 = 0,13.
3. pH = 2,12 + 0,13 = **2,25**.

**¿Tiene sentido?** Hay algo más de H₂PO₄⁻ que de H₃PO₄, así que el pH queda un poco por encima del pKa1 ✔. Y está entre el del vaso 1 (1,34) y el del vaso 2 (4,67) ✔.

⚠️ **Un matiz (no lo dice el profesor):** aquí la Ka1 es grande, y el H₃PO₄ de la mezcla todavía se rompe un poco (1 de cada 29: [H₃O⁺] = 10⁻²·²⁵ = 5,6·10⁻³ M, frente a 0,163). Eso mueve un pelín el 0,163 y el 0,220. Con la cuenta exacta sale **2,28**. El profesor usa Henderson-Hasselbalch directo y da **2,25**: pon eso en el examen.

#### ⑦ La presión osmótica de la mezcla

Para la Π cuenta **todo lo disuelto** (sin «i»: se escribe qué hay y se suma):
- **K⁺: 0,220 M** (de la sal, que se rompe entera).
- **H₂PO₄⁻: 0,220 M** (de la sal).
- **H₃PO₄: 0,163 M** (el profesor lo toma como que no se rompe).

1. Sumo: 0,220 + 0,220 + 0,163 = **0,604 M**. (Con más decimales, 0,6040.)
2. Π = c · R · T, con R = 0,08206 atm·L/(mol·K) y T = 25 + 273,15 = 298,15 K.

$$\Pi = c\cdot R\cdot T = 0{,}604\cdot 0{,}08206\cdot 298{,}15 = 14{,}8\ \text{atm}$$

1. 0,604 · 0,08206 = 0,04956.
2. 0,04956 · 298,15 = **14,8 atm**.

(⚠️ Si contaras también el poquito de H₃PO₄ que se rompe, que suma 0,0056 M de H₃O⁺, saldría 14,9 atm. El profesor da **14,8**.)

RESULTADO: **pH(H₃PO₄) = 1,34 · pH(KH₂PO₄) = 4,67 · pH(mezcla) = 2,25 · Π = 14,8 atm**

**Lo que tienes que llevarte:**
- **Disolución con densidad y riqueza:** V·d·riqueza = gramos puros → moles.
- **H₃PO₄ + H₂PO₄⁻ → pKa1.** Y si Ka es grande, H-H es una aproximación.
- **Ka grande (100·Ka > c) → 2.º grado.** Calcula cada trozo de la fórmula por separado.

##### P10-20 · Convocatoria de febrero, 6 de febrero de 2012 (ej. 3) · Tampón NaH₂PO₄/Na₂HPO₄: pH y todas las especies

[[SOL 25:442-625]]

[[IMG img/t10_P10-20.svg 100%]]

### Los detalles del enunciado

- **«una disolución reguladora de NaH₂PO₄ 0,10 M / Na₂HPO₄ 0,15 M»**: el tampón **ya está hecho**. No hay que mezclar nada: en el vaso hay 0,10 M de NaH₂PO₄ y 0,15 M de Na₂HPO₄.
- **«el pH»**: con Henderson-Hasselbalch.
- **«las concentraciones de todas las especies químicas»**: lo mismo que en el P10-17. Las que echo (H₂PO₄⁻ y HPO₄²⁻), las de los extremos de la fila (H₃PO₄ y PO₄³⁻), el Na⁺, el H₃O⁺ y el OH⁻.
- **«H₃PO₄: Ka1 = 7,5·10⁻³, Ka2 = 6,2·10⁻⁸, Ka3 = 4,2·10⁻¹³»**: la Ka2 para el pH, y la Ka1 y la Ka3 para los extremos.

**Datos:** NaH₂PO₄ 0,10 M · Na₂HPO₄ 0,15 M · Ka1, Ka2, Ka3. **Me piden:** el pH y todas las especies.

**Antes de nada: es el P10-17 otra vez**, pero más fácil, porque ya me dan las concentraciones (no hay que mezclar ni dividir entre volúmenes) y no piden la Π.

**Lo que vamos a hacer:**
- ① Cómo se rompen las sales: qué hay en el vaso.
- ② El pH, con Henderson-Hasselbalch, y ③ el [H₃O⁺].
- ④ El H₃PO₄ con la Ka1, y el PO₄³⁻ con la Ka3.
- ⑤ El OH⁻ y el Na⁺.

[[PLAN
0,10 M H₂PO₄⁻ + 0,15 M HPO₄²⁻ --[② H-H con pKa2]--> !pH 7,4 --[③ 10^−pH]--> [H₃O⁺] = 4,0·10⁻⁸ M
[H₃O⁺] --[④ despejo de la Ka1 y de la Ka3]--> !H₃PO₄ 5,3·10⁻⁷ M · PO₄³⁻ 1,6·10⁻⁶ M --[⑤ Kw y las sales]--> !OH⁻ 2,5·10⁻⁷ M · Na⁺ 0,40 M
]]

#### 🧪 ① ② ③ Qué hay en el vaso y su pH

[[IMG img/t10_P10-20_L1.svg 100%]]

**① Cómo se rompen las sales** (→, enteras):

**Reacción** NaH₂PO₄ → Na⁺ + H₂PO₄⁻

**Reacción** Na₂HPO₄ → 2 Na⁺ + HPO₄²⁻

- **H₂PO₄⁻: 0,10 M** (uno por cada NaH₂PO₄).
- **HPO₄²⁻: 0,15 M** (uno por cada Na₂HPO₄).
- **Na⁺:** 0,10 (del NaH₂PO₄) + 2 · 0,15 (el Na₂HPO₄ da **dos**) = 0,10 + 0,30 = **0,40 M**.

**¿Reaccionan?** No: H₂PO₄⁻ y HPO₄²⁻ son la pareja del **2.º H**. Es un tampón.

**② El pH, con Henderson-Hasselbalch directo** (como el profesor en el 10.7). Va el pKa2 = −log(6,2·10⁻⁸) = 7,21. Arriba la base (HPO₄²⁻), abajo el ácido (H₂PO₄⁻):

$$\text{pH} = 7{,}21 + \log\dfrac{0{,}15}{0{,}10} = 7{,}21 + 0{,}18 = 7{,}39 \approx 7{,}4$$

1. Divido: 0,15 / 0,10 = 1,5.
2. log 1,5 = 0,18.
3. pH = 7,21 + 0,18 = 7,39. El profesor lo redondea a **7,4** (los datos vienen con dos cifras).

**¿Tiene sentido?** Más base que ácido → pH algo por encima del pKa2 ✔.

**③ El [H₃O⁺]** = 10 elevado a menos el pH. Uso 7,4, como el profesor:

$$[\text{H}_3\text{O}^+] = 10^{-7{,}4} = 4{,}0\cdot 10^{-8}\ \text{M}$$

#### 🧪 ④ ⑤ Las especies «raras»

[[IMG img/t10_P10-20_L2.svg 100%]]

Igual que en el P10-17: **cada Ka se cumple siempre** en el vaso. De cada una conozco dos especies, así que despejo la tercera. El 0,10 y el 0,15 no cambian (es el «[ ] = [ ]₀» del profesor en el 10.6).

**④ El H₃PO₄, con la Ka1** (H₃PO₄ + H₂O ⇌ H₂PO₄⁻ + H₃O⁺):

$$K_{a1} = \dfrac{[\text{H}_2\text{PO}_4^-]\cdot[\text{H}_3\text{O}^+]}{[\text{H}_3\text{PO}_4]}$$

El que busco está **abajo**:
1. Paso el [H₃PO₄] multiplicando: Ka1 · [H₃PO₄] = [H₂PO₄⁻] · [H₃O⁺].
2. Paso la Ka1 dividiendo: [H₃PO₄] = [H₂PO₄⁻] · [H₃O⁺] / Ka1.

$$[\text{H}_3\text{PO}_4] = \dfrac{0{,}10\cdot 4{,}0\cdot 10^{-8}}{7{,}5\cdot 10^{-3}} = 5{,}3\cdot 10^{-7}\ \text{M}$$

1. Arriba: 0,10 · 4,0·10⁻⁸ = 4,0·10⁻⁹.
2. Divido: 4,0·10⁻⁹ / 7,5·10⁻³ = **5,3·10⁻⁷ M**.

**El PO₄³⁻, con la Ka3** (HPO₄²⁻ + H₂O ⇌ PO₄³⁻ + H₃O⁺):

$$K_{a3} = \dfrac{[\text{PO}_4^{3-}]\cdot[\text{H}_3\text{O}^+]}{[\text{HPO}_4^{2-}]}$$

El que busco está **arriba**:
1. Paso el [HPO₄²⁻] multiplicando: Ka3 · [HPO₄²⁻] = [PO₄³⁻] · [H₃O⁺].
2. Paso el [H₃O⁺] dividiendo: [PO₄³⁻] = Ka3 · [HPO₄²⁻] / [H₃O⁺].

$$[\text{PO}_4^{3-}] = \dfrac{4{,}2\cdot 10^{-13}\cdot 0{,}15}{4{,}0\cdot 10^{-8}} = 1{,}6\cdot 10^{-6}\ \text{M}$$

1. Arriba: 4,2·10⁻¹³ · 0,15 = 6,3·10⁻¹⁴.
2. Divido: 6,3·10⁻¹⁴ / 4,0·10⁻⁸ = **1,6·10⁻⁶ M**.

**⑤ El OH⁻**, con la Kw ([H₃O⁺] · [OH⁻] = 1,0·10⁻¹⁴; paso el [H₃O⁺] dividiendo):

$$[\text{OH}^-] = \dfrac{1{,}0\cdot 10^{-14}}{4{,}0\cdot 10^{-8}} = 2{,}5\cdot 10^{-7}\ \text{M}$$

**El Na⁺** ya lo tengo del paso ①: **0,40 M**.

**Todas juntas** (de más a menos):

| Especie | Concentración (M) | De dónde sale |
|---|---|---|
| Na⁺ | 0,40 | de las dos sales (el Na₂HPO₄ da dos) |
| HPO₄²⁻ | 0,15 | del Na₂HPO₄ |
| H₂PO₄⁻ | 0,10 | del NaH₂PO₄ |
| PO₄³⁻ | 1,6·10⁻⁶ | Ka3 |
| H₃PO₄ | 5,3·10⁻⁷ | Ka1 |
| OH⁻ | 2,5·10⁻⁷ | Kw |
| H₃O⁺ | 4,0·10⁻⁸ | del pH |

RESULTADO: **pH = 7,4 · [H₃PO₄] = 5,3·10⁻⁷ · [H₂PO₄⁻] = 0,10 · [HPO₄²⁻] = 0,15 · [PO₄³⁻] = 1,6·10⁻⁶ · [Na⁺] = 0,40 · [H₃O⁺] = 4,0·10⁻⁸ · [OH⁻] = 2,5·10⁻⁷ M**

**Lo que tienes que llevarte:**
- **Siempre el mismo esquema:** el par da el pH; el H₃O⁺ en las otras Ka da las especies raras.
- **Tampón ya hecho:** las concentraciones van directas a Henderson-Hasselbalch; las especies raras, con su Ka.

##### P10-21 · Convocatoria de junio, 17 de junio de 2011 (ej. 5) · Tampón Na₂HPO₄/Na₃PO₄: pH, H₂PO₄⁻ y H₃PO₄

[[SOL 13:250-362]]

[[IMG img/t10_P10-21.svg 100%]]

### Los detalles del enunciado

- **«una disolución reguladora de Na₂HPO₄ 0,15 M / Na₃PO₄ 0,10 M»**: otro tampón ya hecho, pero ahora con los dos **últimos** de la fila: **HPO₄²⁻** (el ácido de la pareja, porque aún tiene un H) y **PO₄³⁻** (la base, que ya no tiene ninguno).
- **«el pH»**: con Henderson-Hasselbalch, pero con **otro pKa** (ahora lo vemos).
- **«las concentraciones de H₂PO₄⁻ y de H₃PO₄»**: las que están **hacia atrás** en la fila. Se sacan de una en una.

**Datos:** Na₂HPO₄ 0,15 M · Na₃PO₄ 0,10 M · Ka1 = 7,5·10⁻³ · Ka2 = 6,2·10⁻⁸ · Ka3 = 4,2·10⁻¹³. **Me piden:** pH, [H₂PO₄⁻] y [H₃PO₄].

**Antes de nada: es el P10-20 pero corrido un sitio a la derecha** en la fila del fosfato:

| | Pareja | pKa | Especies raras |
|---|---|---|---|
| P10-20 | H₂PO₄⁻ / HPO₄²⁻ | pKa2 = 7,21 | una a cada lado |
| **P10-21** | **HPO₄²⁻ / PO₄³⁻** | **pKa3 = 12,38** | las dos a la izquierda |

**Lo que vamos a hacer:**
- ① Cómo se rompen las sales, qué pKa toca y el pH con Henderson-Hasselbalch. ② El [H₃O⁺].
- ③ El H₂PO₄⁻, con la Ka2.
- ④ El H₃PO₄, con la Ka1 y el valor del paso ③.

[[PLAN
0,15 M HPO₄²⁻ + 0,10 M PO₄³⁻ --[① H-H con pKa3]--> !pH 12,20 --[② 10^−pH]--> [H₃O⁺] = 6,31·10⁻¹³ M
[H₃O⁺] --[③ despejo de la Ka2]--> !H₂PO₄⁻ 1,53·10⁻⁶ M --[④ despejo de la Ka1]--> !H₃PO₄ 1,29·10⁻¹⁶ M
]]

#### 🧪 ① ② Qué hay en el vaso y su pH

[[IMG img/t10_P10-21_L1.svg 100%]]

**① Cómo se rompen las sales** (→, enteras):

**Reacción** Na₂HPO₄ → 2 Na⁺ + HPO₄²⁻

**Reacción** Na₃PO₄ → 3 Na⁺ + PO₄³⁻

- **HPO₄²⁻: 0,15 M.**
- **PO₄³⁻: 0,10 M.**
- (Na⁺: 2 · 0,15 + 3 · 0,10 = 0,60 M. No hace nada y no lo piden.)

**¿Qué pKa toca?** Pongo la fila y miro qué H separa a mis dos especies:

H₃PO₄ →(1.er H, Ka1)→ H₂PO₄⁻ →(2.º H, Ka2)→ **HPO₄²⁻** →(3.er H, **Ka3**)→ **PO₄³⁻**

Se diferencian en el **3.er H**, así que va la **Ka3**:

$$\text{p}K_{a3} = -\log(4{,}2\cdot 10^{-13}) = 12{,}38$$

**¿Reaccionan?** No: son pareja. Es un tampón, y su pH estará cerca de 12,38: **muy básico**.

**El pH, con Henderson-Hasselbalch directo.** Arriba la que no tiene el H (PO₄³⁻), abajo la que lo tiene (HPO₄²⁻):

$$\text{pH} = 12{,}38 + \log\dfrac{0{,}10}{0{,}15} = 12{,}38 - 0{,}18 = 12{,}20$$

1. Divido: 0,10 / 0,15 = 0,667.
2. log 0,667 = **−0,18**. Es negativo porque hay menos base que ácido.
3. pH = 12,38 − 0,18 = **12,20**.

**¿Tiene sentido?** Más ácido (0,15) que base (0,10) → pH un poco por debajo del pKa3 ✔.

⚠️ **Un matiz (no lo dice el profesor):** el PO₄³⁻ es una base bastante fuerte (Kb = Kw/Ka3 = 1,0·10⁻¹⁴ / 4,2·10⁻¹³ = 0,024). Le quita H al agua lo bastante como para mover un poco el 0,15 y el 0,10, y con la cuenta exacta saldría 12,11. El profesor usa Henderson-Hasselbalch directo y da **12,20**: pon eso.

**② El [H₃O⁺]:**

$$[\text{H}_3\text{O}^+] = 10^{-12{,}20} = 6{,}31\cdot 10^{-13}\ \text{M}$$

Poquísimo H₃O⁺, porque el vaso es muy básico.

#### 🧪 ③ ④ Hacia atrás en la fila, de una en una

[[IMG img/t10_P10-21_L2.svg 100%]]

**La idea:** el H₂PO₄⁻ está **al lado** del HPO₄²⁻, así que lo saco con la Ka2 (la que une a esos dos). El H₃PO₄ está al lado del H₂PO₄⁻, así que lo saco con la Ka1, usando el H₂PO₄⁻ que acabo de calcular. **No se puede saltar** del HPO₄²⁻ al H₃PO₄ de golpe: cada Ka une solo a dos vecinos.

**③ El H₂PO₄⁻, con la Ka2** (H₂PO₄⁻ + H₂O ⇌ HPO₄²⁻ + H₃O⁺):

$$K_{a2} = \dfrac{[\text{HPO}_4^{2-}]\cdot[\text{H}_3\text{O}^+]}{[\text{H}_2\text{PO}_4^-]}$$

El que busco está **abajo**:
1. Paso el [H₂PO₄⁻] multiplicando: Ka2 · [H₂PO₄⁻] = [HPO₄²⁻] · [H₃O⁺].
2. Paso la Ka2 dividiendo: [H₂PO₄⁻] = [HPO₄²⁻] · [H₃O⁺] / Ka2.

$$[\text{H}_2\text{PO}_4^-] = \dfrac{0{,}15\cdot 6{,}31\cdot 10^{-13}}{6{,}2\cdot 10^{-8}} = 1{,}53\cdot 10^{-6}\ \text{M}$$

1. Arriba: 0,15 · 6,31·10⁻¹³ = 9,47·10⁻¹⁴.
2. Divido: 9,47·10⁻¹⁴ / 6,2·10⁻⁸ = **1,53·10⁻⁶ M**.

**¿Tiene sentido?** 0,15 / 1,53·10⁻⁶ ≈ 100 000: hay **1 H₂PO₄⁻ por cada 100 000 HPO₄²⁻** ✔. A pH 12 casi nadie quiere coger un H.

**④ El H₃PO₄, con la Ka1** (H₃PO₄ + H₂O ⇌ H₂PO₄⁻ + H₃O⁺), usando el H₂PO₄⁻ del paso ③:

$$K_{a1} = \dfrac{[\text{H}_2\text{PO}_4^-]\cdot[\text{H}_3\text{O}^+]}{[\text{H}_3\text{PO}_4]}$$

El que busco está **abajo** (igual que en el ③):
1. Paso el [H₃PO₄] multiplicando: Ka1 · [H₃PO₄] = [H₂PO₄⁻] · [H₃O⁺].
2. Paso la Ka1 dividiendo: [H₃PO₄] = [H₂PO₄⁻] · [H₃O⁺] / Ka1.

$$[\text{H}_3\text{PO}_4] = \dfrac{1{,}53\cdot 10^{-6}\cdot 6{,}31\cdot 10^{-13}}{7{,}5\cdot 10^{-3}} = 1{,}29\cdot 10^{-16}\ \text{M}$$

1. Arriba: 1,53·10⁻⁶ · 6,31·10⁻¹³ = 9,65·10⁻¹⁹. (Multiplico los números, 1,53 · 6,31 = 9,65, y sumo los exponentes, −6 + (−13) = −19.)
2. Divido: 9,65·10⁻¹⁹ / 7,5·10⁻³ = **1,29·10⁻¹⁶ M**. (Divido los números, 9,65 / 7,5 = 1,29, y resto los exponentes, −19 − (−3) = −16.)

**¿Tiene sentido?** Es un número ridículo: en un litro no llega a haber ni una millonésima de millonésima de mol. Es lógico, porque el H₃PO₄ está **tres pasos** a la izquierda, en un vaso muy básico ✔.

RESULTADO: **pH = 12,20 · [H₂PO₄⁻] = 1,53·10⁻⁶ M · [H₃PO₄] = 1,29·10⁻¹⁶ M**

**Lo que tienes que llevarte:**
- **HPO₄²⁻ + PO₄³⁻ → pKa3.** Para ir «hacia atrás», una Ka cada vez.
- **Cada Ka une solo a dos vecinos:** para ir dos pasos hacia atrás, dos despejes seguidos.

##### P10-22 · Segundo parcial, 18 de enero de 2011 (ej. 6) · Elegir el par para pH 5 y cuánta NaOH aguanta

[[SOL 5:278-428]]

[[IMG img/t10_P10-22.svg 100%]]

### Los detalles del enunciado

- **«Se quiere preparar 500 mL de una disolución reguladora con pH = 5,00»**: un tampón de 500 mL en total que esté en pH 5,00.
- **«dispones de… ácido fórmico, ácido acético, ácido fosfórico, formiato sódico, acetato sódico y dihidrogenofosfato sódico»**: tres parejas para elegir:
  - HCOOH / HCOO⁻ (fórmico / formiato), pKa 3,74.
  - CH₃COOH / CH₃COO⁻ (acético / acetato), pKa 4,74.
  - H₃PO₄ / H₂PO₄⁻ (fosfórico / dihidrogenofosfato), pKa 2,15.
- **«todas de concentración 0,150 M»**: las seis botellas tienen la misma concentración. Eso simplifica mucho (ahora lo vemos).
- **«a) ¿Qué volúmenes y disoluciones deberías utilizar?»**: qué pareja, y cuántos mL de cada botella.
- **«b) ¿Cuánto NaOH (en mg)… para que la disolución reguladora dejase de ser eficaz?»**: cuánta NaOH se «come» el tampón antes de dejar de funcionar.

**Datos:** 500 mL · pH 5,00 · todas 0,150 M · pKa 3,74 (fórmico), 4,74 (acético), 2,15 (fosfórico). **Me piden:** la pareja y sus volúmenes, y los mg de NaOH que aguanta.

**Antes de nada: son TRES momentos.**

| Momento | Qué hago | Cómo |
|---|---|---|
| **1** | elijo la pareja | la del pKa más cerca de 5,00 |
| **2** | mezclo las dos botellas | Henderson-Hasselbalch al revés (como el P10-14) |
| **3** | echo NaOH hasta que el tampón deja de funcionar | tabla en mmol hasta que base/ácido = 10 |

**Lo que vamos a hacer:**
- ① Elijo la pareja.
- ② El cociente base/ácido para pH 5,00 y los dos volúmenes.
- ③ Cuándo deja de ser eficaz, y la tabla con la NaOH.
- ④ De mmol a mg.

[[PLAN
pH 5,00 --[① pKa más cerca]--> acético/acetato, pKa 4,74 --[② V₂/V₁ = 10^0,26 = 1,82 · V₁ + V₂ = 500]--> !177 mL de CH₃COOH + 323 mL de CH₃COONa
26,6 mmol CH₃COOH + 48,4 mmol CH₃COO⁻ --[③ + y mmol OH⁻ hasta (48,4 + y)/(26,6 − y) = 10]--> y = 19,8 mmol --[④ × 40,00 mg/mmol]--> !792 mg de NaOH
]]

#### 🧪 Momento 1 · ¿Qué pareja elijo?

[[IMG img/t10_P10-22_L1.svg 100%]]

**① La regla (diap. 26):** un tampón funciona bien cuando el pH que quiero está **cerca de su pKa**, como mucho a 1 de distancia (pKa − 1 hasta pKa + 1). Así que elijo la pareja con el pKa **más cerca de 5,00**:
- Fosfórico: 5,00 − 2,15 = 2,85 de distancia. **Demasiado lejos** ✘ (su franja llega solo hasta 3,15).
- Fórmico: 5,00 − 3,74 = 1,26 de distancia. **Se pasa de 1** ✘ (su franja llega hasta 4,74).
- Acético: 5,00 − 4,74 = **0,26** de distancia. **Muy cerca** ✔.

**Elijo acético (CH₃COOH) + acetato sódico (CH₃COONa).**

#### 🧪 Momento 2 · ¿Cuánto de cada botella?

[[IMG img/t10_P10-22_L2.svg 100%]]

**② Henderson-Hasselbalch al revés** (como en el P10-14). Arriba la base (CH₃COO⁻), abajo el ácido (CH₃COOH):

$$5{,}00 = 4{,}74 + \log\dfrac{n(\text{CH}_3\text{COO}^-)}{n(\text{CH}_3\text{COOH})}$$

1. Paso el 4,74 restando: log(cociente) = 5,00 − 4,74 = **0,26**.
2. Quito el log con 10 elevado a: cociente = 10⁰·²⁶ = **1,82**.

Tiene que haber 1,82 veces más acetato que acético. Es mayor que 1, como tiene que ser, porque el pH que quiero (5,00) está por encima del pKa (4,74).

**Ahora, lo bueno de que todas sean 0,150 M.** Los mmol son mL × 0,150 en las dos botellas. Al dividir uno entre otro, el 0,150 se va:

$$\dfrac{n(\text{CH}_3\text{COO}^-)}{n(\text{CH}_3\text{COOH})} = \dfrac{0{,}150\cdot V_2}{0{,}150\cdot V_1} = \dfrac{V_2}{V_1}$$

Así que **el cociente de mmol es el cociente de volúmenes**. Llamo V₁ a los mL de CH₃COOH y V₂ a los de CH₃COONa.

**Las dos ecuaciones:**
- La del pH: V₂ / V₁ = 1,82 → paso V₁ multiplicando: **V₂ = 1,82·V₁**.
- La del volumen: **V₁ + V₂ = 500 mL**.

**Las resuelvo por sustitución** (como en el P10-14):
1. Donde pone V₂ escribo 1,82·V₁: V₁ + 1,82·V₁ = 500.
2. Junto las V₁: 1 + 1,82 = 2,82 → **2,82·V₁ = 500**.
3. Paso el 2,82 dividiendo: V₁ = 500 / 2,82 = **177 mL de CH₃COOH**.
4. V₂ = 500 − 177 = **323 mL de CH₃COONa**.

**Los mmol de cada uno** (los necesito para el apartado b):
- CH₃COOH: 177 mL · 0,150 M = **26,6 mmol**.
- CH₃COO⁻: 323 mL · 0,150 M = **48,4 mmol** (el CH₃COONa se rompe entero: CH₃COONa → Na⁺ + CH₃COO⁻).

**Compruebo:** 48,4 / 26,6 = 1,82 → log 1,82 = 0,26 → pH = 4,74 + 0,26 = **5,00** ✔.

#### 🧪 Momento 3 · Echo NaOH hasta que el tampón ya no puede más

[[IMG img/t10_P10-22_L3.svg 100%]]

**③ ¿Cuándo deja de ser eficaz?** Un tampón funciona mientras el cociente base/ácido esté entre **0,1 y 10** (diap. 29). Eso es lo mismo que decir que el pH esté entre pKa − 1 y pKa + 1. Si echo NaOH, el cociente **sube**: el tampón deja de servir cuando llega a **10**. En ese momento pH = 4,74 + log 10 = 4,74 + 1 = **5,74**.

**Qué hace la NaOH** (como en el P10-16):
1. Se rompe entera: NaOH → Na⁺ + OH⁻.
2. Cada OH⁻ le quita el H a un CH₃COOH, del todo (→):

**Reacción** CH₃COOH + OH⁻ → CH₃COO⁻ + H₂O

3. El Na⁺ no hace nada.

**La tabla en mmol.** La NaOH que aguanta la llamo **y mmol**:

| | CH₃COOH | OH⁻ (de la NaOH) | CH₃COO⁻ |
|---|---|---|---|
| Antes (mmol) | 26,6 | y | 48,4 |
| Reacciona | −y | −y | +y |
| **Después** | **26,6 − y** | **0** | **48,4 + y** |

**Pongo el cociente igual a 10** y despejo la y paso a paso:

$$\dfrac{48{,}4 + y}{26{,}6 - y} = 10$$

1. El (26,6 − y) está dividiendo, así que lo paso multiplicando: 48,4 + y = 10 · (26,6 − y).
2. Reparto el 10: 10 · 26,6 = 266, y 10 · y = 10·y → 48,4 + y = 266 − 10·y.
3. Junto las y a la izquierda: sumo 10·y a los dos lados → 48,4 + **11·y** = 266.
4. Junto los números a la derecha: resto 48,4 → 11·y = 266 − 48,4 = **217,6**.
5. Paso el 11 dividiendo: y = 217,6 / 11 = 19,78 ≈ **19,8 mmol de NaOH**.

**Compruebo:** quedan 26,6 − 19,8 = **6,8 mmol de CH₃COOH** y 48,4 + 19,8 = **68,2 mmol de CH₃COO⁻**. 68,2 / 6,8 = 10,0 ✔. Ya casi no queda CH₃COOH para comerse más OH⁻.

**④ De mmol a mg.** Lo que pesa un mol de NaOH: Na + O + H = 22,99 + 16,00 + 1,008 = **40,00 g/mol**, que es lo mismo que 40,00 mg/mmol (los dos «mili» se van):

$$19{,}8\ \text{mmol}\cdot 40{,}00\ \dfrac{\text{mg}}{\text{mmol}} = 792\ \text{mg de NaOH}$$

**¿Tiene sentido?** Es menos de 1 g de NaOH para medio litro de tampón. Parece poco, pero son casi 20 mmol de OH⁻. En 500 mL de agua sola, eso daría [OH⁻] = 19,8/500 = 0,040 M → pH 12,6. El tampón lo deja en 5,74.

RESULTADO: **a) acético + acetato: 177 mL de CH₃COOH 0,150 M + 323 mL de CH₃COONa 0,150 M · b) 792 mg de NaOH**

**Lo que tienes que llevarte:**
- **Elegir tampón = pKa más cerca del pH** (máximo ± 1).
- **Deja de ser eficaz cuando el cociente llega a 10 (o a 1/10).**
- **Misma concentración en las dos botellas → el cociente de mmol es el cociente de volúmenes.**

<div class="preg-aviso">🎓 <b>Pregunta de teoría de examen</b> · sale de lo que acabas de hacer</div>

##### T10-6.9 · Primera convocatoria, 5 de febrero de 2018 (ej. 1d) · Intervalo de regulación y capacidad reguladora

[[SOL|Pregunta del examen| 90:601-640]]

[[IMG img/t10_Q_capacidad.svg 100%]]

**Es justo lo que has calculado en el P10-22 b.** El tampón de pH 5,00 (26,6 CH₃COOH + 48,4 CH₃COO⁻) aguanta NaOH hasta que el cociente llega a 10: 19,8 mmol (792 mg). En ese momento pH = 5,74 = pKa + 1.

**Respuesta** (diap. 29):
- **Intervalo de regulación:** el rango de pH en el que el tampón neutraliza ácidos y bases manteniendo el pH casi constante: **pKa − 1 < pH < pKa + 1** (cociente base/ácido entre 0,1 y 10). En el P10-22: **3,74 a 5,74**.
- **Capacidad reguladora:** la **cantidad** de ácido o base que puede neutralizar sin que el pH cambie apreciablemente. Es máxima con las dos formas **concentradas y en cantidades parecidas**. En el P10-22: 19,8 mmol de NaOH.

**Para no confundirlos:** el intervalo dice **dónde** (qué pH); la capacidad, **cuánto**. El mismo tampón 10 veces más diluido tiene **el mismo intervalo** pero aguanta 10 veces menos (79 mg).
