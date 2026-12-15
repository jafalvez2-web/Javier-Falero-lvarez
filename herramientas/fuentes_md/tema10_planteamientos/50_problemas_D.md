## Tipo D · Curvas de valoración: el pH en cada punto

**Cómo reconocerlo:** «se van añadiendo distintos volúmenes de…», «curva de valoración», «los puntos más importantes/significativos», «el pH cuando se han añadido x mL», «punto de equivalencia», «indicador». Hay **un valorante** (casi siempre un fuerte) que se echa **poco a poco** sobre lo que hay en el matraz, y te piden el **pH en varios momentos**.

### La teoría que necesitas para este tipo (explicada desde cero)

#### Paso 1 · Qué es valorar (diap. 33)

[[IMG img/t10_TD_pelicula.svg 100%]]

**Para qué sirve:** tengo un ácido (o una base) y **no sé su concentración**. Le voy echando, gota a gota, una base (o un ácido) **de concentración conocida**, y miro **cuánta** hace falta para «neutralizarlo» justo. Con ese volumen saco la concentración que no sabía. Es como saber cuántos caramelos hay en un bote sin contarlos: los voy cambiando uno a uno por fichas que sí cuento.

- La **bureta** es un tubo largo con marcas y un grifo abajo: deja caer gotas y te dice cuántos mL has echado.

**Valorar** es echar, con una bureta, una disolución **conocida** (el **valorante**) sobre otra **desconocida** hasta que reaccionan justas. Las palabras de la diapositiva 33:
- **Punto de equivalencia:** se han gastado el ácido y la base **en proporción estequiométrica** (en la proporción que marca la reacción: con HA + OH⁻ → A⁻ + H₂O, uno a uno): ninguno sobra.
- **Punto final:** cuando **cambia de color el indicador** (un colorante que tiene un color en ácido y otro en básico; lo verás en el Paso 6). Si el indicador está bien elegido, coincide (casi) con el de equivalencia.
- **Curva de valoración:** pH frente al volumen añadido.

**El volumen de equivalencia sale por estequiometría** (diap. 36): mmol de lo que valoro = mmol de valorante → **V_eq = n / c_valorante**. Ejemplo: 2,5 mmol de acético con NaOH 0,10 M → V_eq = 25 mL.

[[IMG img/t10_T_curvas.svg 100%]]

**Fuerte con fuerte (diap. 34):** empieza muy bajo, sube despacio y en la equivalencia **salta de golpe** (en unas décimas de mL). En la equivalencia solo hay NaCl: **pH 7**. **Débil con fuerte:** empieza más arriba, tiene un tramo casi plano (el tampón) y la equivalencia **no es 7**.

#### Paso 2 · Un solo problema, cuatro momentos (diap. 35-36)

Cada vez que echo valorante, **primero reacciona del todo** (como en el tipo C) y **después** miro qué queda en el matraz. Según lo que quede, uso una fórmula u otra:

| Momento | Qué hay en el matraz | Qué fórmula | Ejemplo: 25 mL de acético 0,10 M + NaOH 0,10 M |
|---|---|---|---|
| ① **Inicio** (V = 0) | solo el ácido débil | tipo A: x = √(Ka·c) | pH 2,87 |
| ② **Antes de la equivalencia** | ácido + su base conjugada | **tampón**: H-H (tipo B) | a 12,5 mL (**semiequivalencia**): pH = pKa = 4,74 |
| ③ **Equivalencia** | **solo la base conjugada** (+ Na⁺) | **hidrólisis** (tipo A con Kb = Kw/Ka) | 2,5 mmol de CH₃COO⁻ en 50 mL → pH 8,72 |
| ④ **Después** | base conjugada + **fuerte que sobra** | manda el fuerte: [OH⁻] = sobrante/V total | a 35 mL: 1 mmol/60 mL → pH 12,22 |

**Las cuentas del ejemplo, una a una** (2,5 mmol de acético en 25 mL; V_eq = 2,5/0,10 = 25 mL; cada mL de NaOH trae 0,10 mmol de OH⁻):
- **① 0 mL:** solo acético 0,10 M → x = √(1,8·10⁻⁵ · 0,10) = 1,34·10⁻³ M → pH = **2,87**.
- **② 12,5 mL:** entran 12,5 · 0,10 = 1,25 mmol de OH⁻ → reaccionan con 1,25 de acético → quedan 2,5 − 1,25 = 1,25 de acético y se forman 1,25 de acetato → pH = 4,74 + log (1,25/1,25) = 4,74 + log 1 = 4,74 + 0 = **4,74**.
- **③ 25 mL:** entran 2,5 mmol de OH⁻ → se gasta **todo** el acético → solo quedan 2,5 mmol de acetato, ahora en 25 + 25 = 50 mL → 0,050 M. Es una base débil: Kb = 10⁻¹⁴/1,8·10⁻⁵ = 5,6·10⁻¹⁰ → [OH⁻] = √(5,6·10⁻¹⁰ · 0,050) = 5,3·10⁻⁶ M → pOH = 5,28 → pH = 14 − 5,28 = **8,72**.
- **④ 35 mL:** entran 3,5 mmol de OH⁻ → 2,5 se gastan con el acético y **sobra 1 mmol**, en 25 + 35 = 60 mL → [OH⁻] = 1/60 = 0,0167 M → pOH = 1,78 → pH = **12,22**. (El acetato también da algo de OH⁻, pero al lado del sobrante es nada.)

**La idea clave:** en la **semiequivalencia** (la mitad de V_eq) hay tanto ácido como base: **pH = pKa** (diap. 35). Y en la **equivalencia** de un débil el pH **no es 7**: queda la conjugada, que hidroliza.

#### Paso 3 · ¡El volumen total cambia!

Al echar valorante, el volumen crece: **V total = V inicial + V añadido**. En el tampón (H-H) no importa (el cociente es el mismo), pero **en la equivalencia y en el exceso sí**: divide entre el volumen total.

#### Paso 4 · Valorar una base débil con un ácido fuerte: la curva «al revés»

NH₃, aminas, acetato, propionato… con HCl. Los cuatro momentos son los mismos, pero bajando:
- ① base débil sola (pOH con Kb) · ② tampón (pH = pKa del conjugado en la mitad) · ③ **equivalencia ácida** (solo queda el BH⁺, que es ácido débil) · ④ manda el HCl que sobra.

#### Paso 5 · Polipróticos: cinco puntos (diap. 37-38)

Con un ácido diprótico H₂A se «encadenan» dos curvas: la NaOH quita primero el H más ácido y **después** el segundo.

| Punto | V | Qué hay | pH |
|---|---|---|---|
| ① inicio | 0 | H₂A | tipo A con Ka1 |
| ② 1.ª semiequivalencia | V_eq/2 | H₂A = HA⁻ | **pKa1** |
| ③ 1.ª equivalencia | V_eq | solo HA⁻ (anfótero) | **(pKa1 + pKa2)/2** (diap. 38) |
| ④ 2.ª semiequivalencia | 3·V_eq/2 | HA⁻ = A²⁻ | **pKa2** |
| ⑤ 2.ª equivalencia | 2·V_eq | solo A²⁻ | hidrólisis con Kb = Kw/Ka2 |

**Ejemplo:** 10 mmol de succínico con NaOH 0,200 M: V_eq = 50 mL → puntos a 0, 25, 50, 75 y 100 mL (P10-56).

#### Paso 6 · El indicador (diap. 31-32)

[[IMG img/t10_T_indicador.svg 100%]]

Un indicador es un ácido débil HIn de **otro color** que su base In⁻. **Cambia de color a pH ≈ pKa(HIn)**. Hay que elegirlo para que vire **en el salto de la curva**, cerca del pH de equivalencia: la fenolftaleína (≈ 8-10) para un ácido débil con NaOH. Si vira en otro sitio, «ves» la equivalencia en otro volumen y te sale **otra concentración** (P10-61).

**Recuerda en tres líneas:**
1. **Primero reacciona** (tabla de mmol), **luego miro qué queda**: ácido solo, tampón, conjugada sola o fuerte de sobra.
2. **Semiequivalencia: pH = pKa. Equivalencia de un débil: NO es 7** (hidrólisis).
3. **V_eq = n / c**; en la equivalencia y el exceso, **divide entre el volumen total**.

### Antes de los problemas: las herramientas de cálculo

**1. Elegir la fórmula según el momento** (es todo el tipo):

| Lo que queda | Fórmula |
|---|---|
| ácido débil solo | [H₃O⁺] = √(Ka·c) (o 2.º grado si 100·Ka > c) |
| base débil sola | [OH⁻] = √(Kb·c), Kb = Kw/Ka |
| par ácido/base | pH = pKa + log (n base / n ácido) |
| anfótero solo | tabla de 2 HA⁻ ⇌ H₂A + A²⁻ (K = Ka2/Ka1, como en el P10-2), o su atajo: pH = (pKa1 + pKa2)/2 |
| fuerte que sobra | [H₃O⁺] o [OH⁻] = mmol sobrantes / V total |

**2. ¿Cuándo el atajo no vale?** Si el ácido es «casi fuerte» (pKa1 del oxálico 1,25, HNO₂) el inicio hay que hacerlo con **la de 2.º grado**. Y H-H falla cuando la disociación del propio ácido cambia mucho las cantidades (⚠️ P10-57, punto ②).

**3. Volumen de equivalencia** con varios H: el 1.er H a V_eq, el 2.º a 2·V_eq; con una base tribásica (citrato) que recibe H⁺, igual: a V_eq, 2·V_eq y 3·V_eq.

### La historia, momento a momento

1. **Antes de echar nada.** El matraz tiene **una sola especie** (el débil). pH con Ka o Kb.
2. **Echo un poco.** El valorante **reacciona entero** y **fabrica la conjugada**. Ahora hay dos: **tampón**. El pH apenas se mueve (tramo plano).
3. **Justo la mitad.** Hay tanto de uno como de otro: **pH = pKa**. Es el punto «gratis».
4. **Justo la equivalencia.** Se ha acabado el débil: **solo queda la conjugada** (y el ion espectador). Hidroliza → pH básico (si valoraba un ácido) o ácido (si valoraba una base). Aquí está el **salto**.
5. **Me paso.** Sobra el fuerte, y ese **manda**: el pH lo fija lo que sobra dividido entre el volumen total.

**Qué pienso en cada momento:**
- **Antes de nada:** ¿cuántos mmol hay? ¿Cuál es V_eq?
- **En cada punto:** tabla antes/reacciona/después → ¿qué queda? → fórmula de la tabla de herramientas.
- **En la equivalencia y después:** ¿cuál es el volumen total?

[[PLAN
lo que valoro --[① n = c·V]--> n mmol --[② V_eq = n / c]--> V_eq
cada V --[③ tabla de mmol]--> ¿qué queda? --[④ fórmula del momento]--> !pH de cada punto
]]

##### P10-52 · 2ª convocatoria, 1 de julio de 2026 (ej. 5) · Curva del ácido succínico con NaOH 0,400 M

[[SOL 191:568-637]]

[[IMG img/t10_P10-52.svg 100%]]

⚠️ Este examen **no trae la solución del profesor**: el resultado es el mío.

### Los detalles del enunciado

- **«Se dispone de 100,0 mL de una disolución 0,125 M de ácido succínico (HOOC-CH₂-CH₂-COOH)»**: lo que hay en el **matraz**. Fíjate en la fórmula: tiene **dos –COOH**, y cada uno tiene un H que se puede ir → es un ácido **diprótico** (dos H). Lo escribo como **H₂C₄H₄O₄** (los dos H que se van, delante). mmol = 100,0 mL · 0,125 M = **12,5 mmol**.
- **«y se quiere calcular la curva de valoración con NaOH 0,400 M»**: «valorar» = ir echando la NaOH **poco a poco** desde una bureta e ir midiendo el pH. La curva es el dibujo del pH frente a los mL echados.
- **«Determina los volúmenes y el pH de los puntos más significativos de dicha curva»**: con un diprótico son **cinco puntos** (diap. 37-38): el inicio, la mitad del 1.er H, cuando se ha ido el 1.er H entero, la mitad del 2.º y cuando se han ido los dos.
- **«pKa(H₂Succ.) = 4,2 y 5,6»**: pKa1 = **4,2** (el 1.er H: pareja H₂C₄H₄O₄/HC₄H₄O₄⁻) y pKa2 = **5,6** (el 2.º H: pareja HC₄H₄O₄⁻/C₄H₄O₄²⁻). «Succ.» es la abreviatura del profesor para el succinato.
- **«Supón volúmenes aditivos»**: el volumen del matraz = 100,0 mL + lo que lleve echado de NaOH.

**Datos:** 12,5 mmol de H₂C₄H₄O₄ en 100,0 mL · pKa1 4,2 · pKa2 5,6 · NaOH 0,400 M. **Me piden:** el volumen y el pH de los cinco puntos.

**Antes de nada: ¿cuándo se acaba cada H?** La NaOH se rompe entera (NaOH → Na⁺ + OH⁻) y cada OH⁻ le quita un H al ácido, del todo. Primero se van los **1.os H** de todas las moléculas, y luego los **2.os**:

**Reacción** (1.er H) H₂C₄H₄O₄ + OH⁻ → HC₄H₄O₄⁻ + H₂O

**Reacción** (2.º H) HC₄H₄O₄⁻ + OH⁻ → C₄H₄O₄²⁻ + H₂O

1. Para quitar los 12,5 primeros H necesito **12,5 mmol de OH⁻** → V = 12,5 mmol / 0,400 M = **31,25 mL** (1.ª equivalencia).
2. Para los 12,5 segundos, otros 12,5 mmol → **otros 31,25 mL**: 62,5 mL en total (2.ª equivalencia).
3. Las mitades: 31,25/2 = **15,6 mL** y 31,25 + 15,6 = **46,9 mL**.

| Punto | V (mL) | Qué hay en el matraz | Cómo saco el pH |
|---|---|---|---|
| **①** | 0 | solo H₂C₄H₄O₄ | ácido débil solo (Ka1) |
| **②** | 15,6 | mitad H₂C₄H₄O₄, mitad HC₄H₄O₄⁻ | tampón: pH = pKa1 |
| **③** | 31,25 | solo HC₄H₄O₄⁻ | anfótero: (pKa1 + pKa2)/2 |
| **④** | 46,9 | mitad HC₄H₄O₄⁻, mitad C₄H₄O₄²⁻ | tampón: pH = pKa2 |
| **⑤** | 62,5 | solo C₄H₄O₄²⁻ | base débil sola (Kb = Kw/Ka2) |

**Lo que vamos a hacer:** un punto cada vez, en orden: ① tabla con x; ② y ④ tabla de mmol + H-H; ③ la media de los pKa; ⑤ tabla con x y la Kb.

[[PLAN
12,5 mmol --[÷ 0,400 M]--> V_eq1 = 31,25 mL · V_eq2 = 62,5 mL
① 0,125 M ácido débil --[x = √(Ka1·c)]--> !① 2,55
② 15,6 mL · ④ 46,9 mL --[mitad y mitad → log 1 = 0]--> !② 4,2 · ④ 5,6
③ 31,25 mL anfótero --[(pKa1 + pKa2)/2]--> !③ 4,9
⑤ 12,5 mmol C₄H₄O₄²⁻ en 162,5 mL --[Kb = Kw/Ka2 · x = √(Kb·c)]--> !⑤ 9,24
]]

#### 🧪 Paso 0 · El montaje

[[IMG img/t10_P10-52_L1.svg 100%]]

En la bureta, la NaOH 0,400 M; en el matraz, los 100,0 mL de ácido succínico con el electrodo del pH-metro. Abro la llave, cae NaOH, apunto el pH… y así hasta 62,5 mL y algo más.

#### 🧪 Punto ① · V = 0: el ácido succínico solo

[[IMG img/t10_P10-52_L2.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** nada todavía.
- **Qué hay en el vaso:** 12,5 mmol de H₂C₄H₄O₄ (ácido succínico) en 100 mL. Nada más. Tiene **dos H** para soltar: el 1.º se suelta más fácil (pKa1 4,2) que el 2.º (pKa2 5,6).
- **La reacción:** H₂C₄H₄O₄ + H₂O ⇌ HC₄H₄O₄⁻ + H₃O⁺.
- **Por qué esta y no otra:** En el vaso no hay ninguna base que le quite el H al H₂C₄H₄O₄: lo único que tiene cerca es el agua. Como es un ácido **débil**, solo unos pocos sueltan el H y casi todos se quedan como estaban: por eso **⇌** (va y vuelve), no →. El 2.º H ni se mueve: tan poquito que no cuenta.
- **Qué decide el pH:** el poquito de H₃O⁺ que fabrica esa reacción (tabla con x y la Ka) → **pH 2,55** (ácido, claro: solo hay ácido).

</div>

Todavía no he echado nada: es un **ácido débil solo**. Unos poquísimos sueltan su **1.er H** al agua. (El 2.º casi no se va: el HC₄H₄O₄⁻ que se forma es poquísimo y su Ka2 es más pequeña; lo ignoro.) Como hace el profesor (Ejercicios 10.1 y 10.3): reacción, tabla y K.

**Reacción** H₂C₄H₄O₄ + H₂O ⇌ HC₄H₄O₄⁻ + H₃O⁺

| | H₂C₄H₄O₄ | HC₄H₄O₄⁻ | H₃O⁺ |
|---|---|---|---|
| Inicio (M) | 0,125 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,125 − x** | **x** | **x** |

Ka1 = 10⁻⁴·² = **6,31·10⁻⁵**.

$$K_{a1} = \dfrac{[\text{HC}_{4}\text{H}_{4}\text{O}_{4}^{-}]\cdot[\text{H}_{3}\text{O}^{+}]}{[\text{H}_{2}\text{C}_{4}\text{H}_{4}\text{O}_{4}]} = \dfrac{x\cdot x}{0{,}125 - x}$$

**¿Puedo quitar la x de «0,125 − x»?** La regla: c > 100·K. 100·Ka1 = 6,31·10⁻³, y 0,125 es mayor (20 veces) → **sí**: 0,125 − x ≈ 0,125. Queda:
1. Ka1 = x² / 0,125.
2. Paso el 0,125 multiplicando: x² = 6,31·10⁻⁵ · 0,125 = **7,89·10⁻⁶**.
3. Raíz: x = √(7,89·10⁻⁶) = **2,81·10⁻³ M**.
4. La x es el [H₃O⁺] → pH = −log(2,81·10⁻³) = **2,55**.

$$x = \sqrt{6{,}31\cdot10^{-5}\cdot0{,}125} = 2{,}81\cdot10^{-3}\ \text{M} \Rightarrow \text{pH} = 2{,}55$$

**Compruebo la x:** 2,81·10⁻³ al lado de 0,125 es un 2 % → quitarla estaba bien ✔. (Sin quitarla, con la ecuación de 2.º grado, sale 2,56: la diferencia es de redondeo.)

#### 🧪 Punto ② · V = 15,6 mL: la mitad del 1.er H

[[IMG img/t10_P10-52_L3.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 15,6 mL · 0,4 M = **6,25 mmol de OH⁻** (y 6,25 de Na⁺), la mitad de los 12,5 mmol de ácido.
- **La reacción:** H₂C₄H₄O₄ + OH⁻ → HC₄H₄O₄⁻ + H₂O.
- **Por qué pasa:** El OH⁻ es una base **fuerte**: en cuanto cae al vaso le arranca el H al H₂C₄H₄O₄ que tiene delante y ya no se lo devuelve. Por eso la flecha es **→** (va hasta el final): cada OH⁻ que cae se come un H₂C₄H₄O₄, hasta que se acaba uno de los dos. Va a por el **1.er H** (el más fácil). Como hay 12,5 de ácido y solo 6,25 de OH⁻, se acaba el OH⁻: solo la mitad del ácido pierde su H.
- **Qué hay exactamente en el vaso ahora:** 6,25 mmol de H₂C₄H₄O₄ (los que no tocó nadie) + 6,25 mmol de HC₄H₄O₄⁻ (los recién fabricados) + 6,25 de Na⁺ (espectador: no reacciona con nada y no cuenta para el pH), en 115,6 mL. OH⁻: 0.
- **Qué decide el pH:** Tengo a la vez el ácido y su pareja (la base): eso es un **tampón**. El pH sale con Henderson-Hasselbalch, pH = pKa + log(base/ácido): pH = 4,2 + log(6,25/6,25) = 4,2 + log 1 = 4,2 + 0 = **4,2** (justo el pKa1: por eso se llama «mitad del 1.er H»).

</div>

He echado 15,6 mL · 0,400 M = **6,25 mmol de OH⁻**. Cada uno quita un 1.er H:

| | H₂C₄H₄O₄ | OH⁻ | HC₄H₄O₄⁻ |
|---|---|---|---|
| Antes (mmol) | 12,5 | 6,25 | 0 |
| Reacciona | −6,25 | −6,25 | +6,25 |
| **Después** | **6,25** | **0** | **6,25** |

Quedan las dos formas de la pareja del 1.er H, **mitad y mitad** → tampón → H-H con pKa1:

$$\text{pH} = 4{,}2 + \log\dfrac{6{,}25}{6{,}25} = 4{,}2 + \log 1 = 4{,}2 + 0 = 4{,}2$$

Por eso este punto sale **sin cuentas**: en la mitad, base = ácido, el cociente es 1, el log de 1 es 0 y **pH = pKa1**.

#### 🧪 Punto ③ · V = 31,25 mL: 1.ª equivalencia (se ha ido el 1.er H de todos)

[[IMG img/t10_P10-52_L4.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 31,25 mL · 0,4 M = **12,5 mmol de OH⁻**: uno por cada H₂C₄H₄O₄. Es la **1.ª equivalencia**.
- **Qué hay exactamente en el vaso ahora:** **solo HC₄H₄O₄⁻**: 12,5 mmol, con 12,5 de Na⁺ (espectador: no reacciona con nada y no cuenta para el pH), en 131,25 mL. H₂C₄H₄O₄: 0 (todos han perdido el 1.er H). OH⁻: 0 (se lo han comido todo). C₄H₄O₄²⁻: 0 (aún nadie ha perdido el 2.º H).
- **La reacción que queda:** 2 HC₄H₄O₄⁻ ⇌ H₂C₄H₄O₄ + C₄H₄O₄²⁻.
- **Por qué esta:** El HC₄H₄O₄⁻ es **anfótero**: le queda un H para dar y además puede coger otro. Como en el vaso solo hay HC₄H₄O₄⁻, se pasan el H entre ellos: uno lo da (y se queda en C₄H₄O₄²⁻) y otro lo coge (y vuelve a H₂C₄H₄O₄). Pasa muy poquito → **⇌**.
- **Qué decide el pH:** esa pareja de reacciones. El atajo: pH = (pKa1 + pKa2)/2 = (4,2 + 5,6)/2 = **4,9**. No depende de la concentración.

</div>

12,5 mmol de OH⁻ (31,25 mL · 0,400 M):

| | H₂C₄H₄O₄ | OH⁻ | HC₄H₄O₄⁻ |
|---|---|---|---|
| Antes (mmol) | 12,5 | 12,5 | 0 |
| Reacciona | −12,5 | −12,5 | +12,5 |
| **Después** | **0** | **0** | **12,5** |

Solo queda **HC₄H₄O₄⁻**: todavía tiene un H que puede dar (→ C₄H₄O₄²⁻) y puede coger uno (→ H₂C₄H₄O₄) → es un **anfótero**. Está en 100 + 31,25 = 131,25 mL → c = 12,5/131,25 = **0,0952 M** (para la media no hace falta, pero sí para el recuadro).

**La forma más corta: la media de los dos pKa.** Unos HC₄H₄O₄⁻ dan su H (eso baja el pH) y otros cogen uno (eso lo sube). Se compensan, y el pH se queda **justo a mitad de camino** entre los dos pKa. Es la fórmula de la diapositiva, y el profesor llega a ella al final del Ejercicio 10.5:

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
| Principio (M) | 0,0952 | 0 | 0 |
| Cambio | −2x | +x | +x |
| **Equilibrio** | **0,0952 − 2x** | **x** | **x** |

Escribo la K y hago la **raíz cuadrada a los dos lados** (arriba y abajo hay cuadrados):

$$0{,}0398 = \dfrac{x^2}{(0{,}0952 - 2x)^2} \;\Rightarrow\; 0{,}200 = \dfrac{x}{0{,}0952 - 2x}$$

Paso el denominador multiplicando, reparto, junto las x y divido:

$$0{,}0190 - 0{,}399\,x = x \;\Rightarrow\; 0{,}0190 = 1{,}399\,x \;\Rightarrow\; x = 0{,}0136\ \text{M}$$

**En el equilibrio:** [HC₄H₄O₄⁻] = 0,0952 − 2x = **0,0681 M** · [H₂C₄H₄O₄] = [C₄H₄O₄²⁻] = x = **0,0136 M**. Aquí el HC₄H₄O₄⁻ sí se mueve bastante (29 %), porque los dos pKa están muy cerca y la K no es tan pequeña.

Saco el H₃O⁺ de la Ka1, que ya tiene todo menos él (Ka1 = [HC₄H₄O₄⁻]·[H₃O⁺] / [H₂C₄H₄O₄]; paso el [H₂C₄H₄O₄] multiplicando y el [HC₄H₄O₄⁻] dividiendo):

$$[\text{H}_3\text{O}^+] = \dfrac{K_{a1}\cdot[\text{H}_{2}\text{C}_{4}\text{H}_{4}\text{O}_{4}]}{[\text{HC}_{4}\text{H}_{4}\text{O}_{4}^{-}]} = \dfrac{6{,}31\cdot 10^{-5}\cdot 0{,}0136}{0{,}0681} = 1{,}26\cdot 10^{-5}\ \text{M} \;\Rightarrow\; \text{pH} = 4{,}90$$

Sale lo mismo que con la media: **pH = 4,9** ✔.

#### 🧪 Punto ④ · V = 46,9 mL: la mitad del 2.º H

[[IMG img/t10_P10-52_L5.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 46,9 mL · 0,4 M = **18,75 mmol de OH⁻**: 12,5 ya se gastaron en quitar el 1.er H a todos, y los otros **6,25** van a por el 2.º H.
- **La reacción:** HC₄H₄O₄⁻ + OH⁻ → C₄H₄O₄²⁻ + H₂O.
- **Por qué pasa:** Ya no queda H₂C₄H₄O₄: el único que todavía tiene un H que dar es el HC₄H₄O₄⁻, así que el OH⁻ (fuerte, →) se lo quita a él. Solo hay 6,25 OH⁻ para 12,5 de HC₄H₄O₄⁻: la mitad.
- **Qué hay exactamente en el vaso ahora:** 6,25 mmol de HC₄H₄O₄⁻ + 6,25 mmol de C₄H₄O₄²⁻ + 18,75 de Na⁺ (espectador: no reacciona con nada y no cuenta para el pH), en 146,9 mL. H₂C₄H₄O₄: 0. OH⁻: 0.
- **Qué decide el pH:** Tengo a la vez el ácido y su pareja (la base): eso es un **tampón**. El pH sale con Henderson-Hasselbalch, pH = pKa + log(base/ácido): ahora con la 2.ª pareja: pH = pKa2 + log(6,25/6,25) = 5,6 + 0 = **5,6**.

</div>

En total llevo 46,9 mL · 0,400 M = **18,75 mmol de OH⁻**. Los primeros 12,5 ya se gastaron en los 1.os H (punto ③). Me quedan **6,25** para los 2.os H:

| | HC₄H₄O₄⁻ | OH⁻ | C₄H₄O₄²⁻ |
|---|---|---|---|
| Antes (mmol) | 12,5 | 6,25 | 0 |
| Reacciona | −6,25 | −6,25 | +6,25 |
| **Después** | **6,25** | **0** | **6,25** |

Mitad y mitad de la pareja del 2.º H → H-H con **pKa2**:

$$\text{pH} = 5{,}6 + \log\dfrac{6{,}25}{6{,}25} = 5{,}6 + 0 = 5{,}6$$

#### 🧪 Punto ⑤ · V = 62,5 mL: 2.ª equivalencia (se han ido los dos H)

[[IMG img/t10_P10-52_L6.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 62,5 mL · 0,4 M = **25 mmol de OH⁻**: dos por cada ácido (tiene dos H). Es la **2.ª equivalencia**.
- **Qué hay exactamente en el vaso ahora:** **solo C₄H₄O₄²⁻**: 12,5 mmol, con 25 de Na⁺ (espectador: no reacciona con nada y no cuenta para el pH), en 162,5 mL. Ni H₂C₄H₄O₄, ni HC₄H₄O₄⁻, ni OH⁻ sobrante.
- **La reacción que queda:** C₄H₄O₄²⁻ + H₂O ⇌ HC₄H₄O₄⁻ + OH⁻.
- **Por qué esta:** El C₄H₄O₄²⁻ es el ácido que ha perdido sus dos H y quiere recuperar uno. Ya no queda ningún ácido en el vaso, así que se lo quita al agua. Es una base **débil**: solo un poquito (**⇌**).
- **Qué decide el pH:** el OH⁻ que fabrica esa reacción, con Kb = Kw/Ka2 → **pH 9,24** (básico: solo queda base).

</div>

25 mmol de OH⁻ en total: 12,5 para los 1.os H y 12,5 para los 2.os. Queda **solo C₄H₄O₄²⁻**: 12,5 mmol en 100 + 62,5 = **162,5 mL** → c = 12,5/162,5 = **0,0769 M**.

El C₄H₄O₄²⁻ es la base de la pareja del 2.º H → es una **base débil**: coge un poco de H del agua y suelta OH⁻.

**Su Kb.** En una pareja, Ka · Kb = Kw (diapositivas). La pareja del C₄H₄O₄²⁻ es la del **2.º H**, así que uso la **Ka2**:
1. Ka2 = 10⁻⁵·⁶ = **2,51·10⁻⁶**.
2. Kb = Kw / Ka2 = 10⁻¹⁴ / 2,51·10⁻⁶ = **3,98·10⁻⁹**.

**Reacción** C₄H₄O₄²⁻ + H₂O ⇌ HC₄H₄O₄⁻ + OH⁻

| | C₄H₄O₄²⁻ | HC₄H₄O₄⁻ | OH⁻ |
|---|---|---|---|
| Inicio (M) | 0,0769 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,0769 − x** | **x** | **x** |

$$K_b = \dfrac{[\text{HC}_{4}\text{H}_{4}\text{O}_{4}^{-}]\cdot[\text{OH}^{-}]}{[\text{C}_{4}\text{H}_{4}\text{O}_{4}^{2-}]} = \dfrac{x\cdot x}{0{,}0769 - x}$$

**¿Puedo quitar la x?** 100·Kb = 3,98·10⁻⁷, y 0,0769 es muchísimo mayor → **sí**. Queda:
1. x² = Kb · 0,0769 = 3,98·10⁻⁹ · 0,0769 = **3,06·10⁻¹⁰**.
2. x = √(3,06·10⁻¹⁰) = **1,75·10⁻⁵ M** = [OH⁻].
3. ¡Ojo, es OH⁻! pOH = −log(1,75·10⁻⁵) = **4,76**.
4. pH = 14 − 4,76 = **9,24**.

$$[\text{OH}^-] = \sqrt{3{,}98\cdot10^{-9}\cdot0{,}0769} = 1{,}75\cdot10^{-5}\ \text{M} \Rightarrow \text{pOH} = 4{,}76 \quad \text{pH} = 9{,}24$$

**¿Tiene sentido?** Cuando se han ido todos los H de un ácido débil, lo que queda es una base → pH **por encima de 7** en la equivalencia ✔.

**Fíjate en la curva** (está calculada de verdad): en 31,25 mL **casi no se ve salto**, y en 62,5 mL hay un salto enorme. ⚠️ Es porque los dos pKa (4,2 y 5,6) están muy cerca: el 2.º H empieza a irse antes de que se acabe el 1.º, y la curva sube «de corrido». (Por eso, además, los puntos rojos de ② y ④ no caen clavados en 4,2 y 5,6: el cálculo exacto da 4,16 y 5,65. Lo de «pH = pKa» es la aproximación del profesor, y en el examen es lo que vale.)

**Resultado:** ① 0 mL → **2,55** · ② 15,6 mL → **4,2** · ③ 31,25 mL → **4,9** · ④ 46,9 mL → **5,6** · ⑤ 62,5 mL → **9,24**.

**Lo que tienes que llevarte:**
- **Diprótico = cinco puntos**, y tres de ellos salen **sin hacer cuentas** (pKa1, media, pKa2).
- **Los puntos ② y ④ (las mitades) salen sin cuentas**: mitad y mitad → log 1 = 0 → pH = pKa.

##### P10-53 · 1ª convocatoria, 22 de enero de 2026 (ej. 4) · Citrato potásico con HCl 1,50 M

[[SOL 190:476-593]]

[[IMG img/t10_P10-53.svg 100%]]

### Los detalles del enunciado

- **«Sobre 100,0 mL de una disolución de citrato potásico (K₃Cit) 0,750 M»**: lo que hay en el **matraz**. «Cit» es la abreviatura del profesor para el trozo **C₆H₅O₇**: K₃Cit = **K₃C₆H₅O₇**. Es una sal → se rompe entera: K₃C₆H₅O₇ → 3 K⁺ + C₆H₅O₇³⁻. El K⁺ solo mira. mmol = 100,0 mL · 0,750 M = **75 mmol de C₆H₅O₇³⁻**.
- **El C₆H₅O₇³⁻ es una base con TRES sitios para coger H**: es el ácido cítrico (H₃C₆H₅O₇) que ha perdido sus tres H. Lo puede ir recuperando de uno en uno.
- **«se añaden distintos volúmenes de HCl 1,50 M»**: aquí lo que va en la bureta es un **ácido fuerte**: cada H₃O⁺ le pone un H al citrato, del todo. El pH irá **bajando**.
- **«a) el pH antes de comenzar la adición»**: el citrato solo, V = 0.
- **«b) el pH cuando se han añadido 40,0 mL»**: 40,0 mL · 1,50 M = **60 mmol de H₃O⁺**.
- **«c) el volumen necesario para formar una disolución reguladora de pH 5,00»**: «reguladora» = tampón. Aquí me dan el pH y me piden el volumen: H-H al revés.
- **«Supón volúmenes aditivos en el caso de que sea necesario»**: V del matraz = 100,0 + lo echado. En H-H se tacha, así que aquí casi no hará falta.
- **«pKa1(CitH₃) = 3,13; pKa2 = 4,76; pKa3 = 6,40»**: CitH₃ = H₃C₆H₅O₇. Los tres pKa del cítrico.

**Datos:** 75 mmol C₆H₅O₇³⁻ en 100,0 mL · pKa 3,13 / 4,76 / 6,40 · HCl 1,50 M. **Me piden:** a) pH inicial; b) pH a 40,0 mL; c) mL para pH 5,00.

**Antes de nada: ¿qué pKa va con cada H que entra?** ¡Esta es la trampa! Mira la fila (dibujo 2): el HCl me lleva de **derecha a izquierda**.
1. El **1.er H** que entra convierte C₆H₅O₇³⁻ en **HC₆H₅O₇²⁻** → esa pareja es la del **pKa3** (6,40).
2. El **2.º H** convierte HC₆H₅O₇²⁻ en **H₂C₆H₅O₇⁻** → pareja del **pKa2** (4,76).
3. El 3.º → H₃C₆H₅O₇ → pKa1.

Y cuánto HCl hace falta para cada H: 75 mmol / 1,50 M = **50 mL** por H (1.ª equivalencia a 50 mL, 2.ª a 100, 3.ª a 150).

| Apartado | V (mL) | Qué hay en el matraz | Cómo saco el pH |
|---|---|---|---|
| **a** | 0 | solo C₆H₅O₇³⁻ | base débil sola (Kb = Kw/Ka3) |
| **b** | 40,0 | C₆H₅O₇³⁻ + HC₆H₅O₇²⁻ (no llega a 50) | tampón: H-H con pKa3 |
| **c** | ? | HC₆H₅O₇²⁻ + H₂C₆H₅O₇⁻ | tampón: H-H con pKa2, al revés |

**Lo que vamos a hacer:**
- a) la Kb (①), la tabla con x (②), el pH (③).
- b) la tabla de mmol (④) y H-H con pKa3 (⑤).
- c) elegir la pareja (⑥), el 1.er H entero + z (⑦), H-H al revés (⑧), los mL (⑨).

[[PLAN
a) C₆H₅O₇³⁻ 0,750 M --[① Kb = Kw/Ka3 · ② quito la x]--> [OH⁻] = 1,37·10⁻⁴ --[③ pOH → 14 − pOH]--> !10,14
b) 75 C₆H₅O₇³⁻ + 60 H₃O⁺ --[④ tabla]--> 15 / 60 --[⑤ H-H con pKa3]--> !5,80
c) 75 (1.er H entero) + z (2.º H) --[⑧ (75 − z)/z = 10^0,24 = 1,74]--> z = 27,4 --[⑨ 102,4 mmol ÷ 1,50 M]--> !68,3 mL
]]

#### 🧪 Paso 0 · El montaje y la fila

[[IMG img/t10_P10-53_L1.svg 100%]]

[[IMG img/t10_P10-53_L2.svg 100%]]

#### 🧪 Apartado a · V = 0: el citrato solo

[[IMG img/t10_P10-53_L3.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** nada todavía.
- **Qué hay en el vaso:** 75 mmol de C₆H₅O₇³⁻ (citrato) en 100,0 mL (0,750 M), y 225 mmol de K⁺ (espectador: no reacciona con nada y no cuenta para el pH). El citrato es el ácido cítrico **sin sus tres H**: es una base.
- **La reacción:** C₆H₅O₇³⁻ + H₂O ⇌ HC₆H₅O₇²⁻ + OH⁻.
- **Por qué esta y no otra:** En el vaso no hay ningún ácido que le dé un H al C₆H₅O₇³⁻: lo único que tiene cerca es el agua, y se lo quita a ella. Como es una base **débil**, solo unos pocos lo consiguen y casi todos se quedan como estaban: por eso **⇌** (va y vuelve), no →. Solo coge **un** H (el 2.º y el 3.º ni se notan).
- **Qué decide el pH:** el poquito de OH⁻ que fabrica esa reacción (tabla con x y la Kb) → **pH 10,14** (básico: solo hay base).

</div>

El C₆H₅O₇³⁻ solo es una **base débil**: unos poquísimos cogen un H del agua y sueltan OH⁻.

**① Su Kb.** La pareja del C₆H₅O₇³⁻ es la del 1.er H que coge → **pKa3**. En una pareja Ka · Kb = Kw:
1. Ka3 = 10⁻⁶·⁴⁰ = **3,98·10⁻⁷**.
2. Kb = Kw / Ka3 = 10⁻¹⁴ / 3,98·10⁻⁷ = **2,51·10⁻⁸**.

**Reacción** C₆H₅O₇³⁻ + H₂O ⇌ HC₆H₅O₇²⁻ + OH⁻

**② La tabla:**

| | C₆H₅O₇³⁻ | HC₆H₅O₇²⁻ | OH⁻ |
|---|---|---|---|
| Inicio (M) | 0,750 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,750 − x** | **x** | **x** |

$$K_b = \dfrac{[\text{HC}_{6}\text{H}_{5}\text{O}_{7}^{2-}]\cdot[\text{OH}^{-}]}{[\text{C}_{6}\text{H}_{5}\text{O}_{7}^{3-}]} = \dfrac{x\cdot x}{0{,}750 - x}$$

**¿Puedo quitar la x?** 100·Kb = 2,51·10⁻⁶, y 0,750 es muchísimo mayor → **sí**: 0,750 − x ≈ 0,750. Queda:
1. x² = Kb · 0,750 = 2,51·10⁻⁸ · 0,750 = **1,88·10⁻⁸**.
2. x = √(1,88·10⁻⁸) = **1,37·10⁻⁴ M** = [OH⁻].

**③ El pH.** ¡Es OH⁻! pOH = −log(1,37·10⁻⁴) = **3,86** → pH = 14 − 3,86 = **10,14**.

$$[\text{OH}^-] = \sqrt{2{,}51\cdot10^{-8}\cdot0{,}750} = 1{,}37\cdot10^{-4}\ \text{M} \Rightarrow \text{pOH} = 3{,}86 \quad \text{pH} = 10{,}14$$

**¿Tiene sentido?** Una base → pH por encima de 7 ✔.

#### 🧪 Apartado b · V = 40,0 mL

[[IMG img/t10_P10-53_L4.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 40,0 mL · 1,50 M = **60 mmol de H₃O⁺** (y 60 de Cl⁻).
- **La reacción:** C₆H₅O₇³⁻ + H₃O⁺ → HC₆H₅O₇²⁻ + H₂O.
- **Por qué pasa:** El HCl es un ácido **fuerte**: en el agua está todo roto en H₃O⁺ y Cl⁻. Cada H₃O⁺ que cae le pasa su H a un C₆H₅O₇³⁻ y lo convierte en HC₆H₅O₇²⁻, hasta el final (**→**), hasta que se acaba uno de los dos. Hay 75 de C₆H₅O₇³⁻ y 60 de H₃O⁺: se acaba el H₃O⁺, y quedan C₆H₅O₇³⁻ sin tocar.
- **Qué hay exactamente en el vaso ahora:** 15 mmol de C₆H₅O₇³⁻ (75 − 60) + 60 mmol de HC₆H₅O₇²⁻ + K⁺ y Cl⁻ (espectador: no reacciona con nada y no cuenta para el pH), en 140,0 mL. H₃O⁺ del HCl: 0.
- **Qué decide el pH:** Tengo a la vez el ácido y su pareja (la base): eso es un **tampón**. El pH sale con Henderson-Hasselbalch, pH = pKa + log(base/ácido): con la pareja HC₆H₅O₇²⁻/C₆H₅O₇³⁻, la del pKa3: pH = 6,40 + log(15/60) = 6,40 − 0,60 = **5,80**.

</div>

**④ La tabla.** 60 mmol de H₃O⁺. Como no llegan a 75, solo da para poner el **1.er H** a 60 citratos:

**Reacción** C₆H₅O₇³⁻ + H₃O⁺ → HC₆H₅O₇²⁻ + H₂O

| | C₆H₅O₇³⁻ | H₃O⁺ (del HCl) | HC₆H₅O₇²⁻ |
|---|---|---|---|
| Antes (mmol) | 75 | 60 | 0 |
| Reacciona | −60 | −60 | +60 |
| **Después** | **15** | **0** | **60** |

**⑤ H-H.** Quedan C₆H₅O₇³⁻ (base) y HC₆H₅O₇²⁻ (ácido): pareja del 1.er H que entra → **pKa3**:

$$\text{pH} = 6{,}40 + \log\dfrac{15}{60}$$

1. 15/60 = **0,25**.
2. log 0,25 = **−0,60**.
3. pH = 6,40 − 0,60 = **5,80**.

**¿Tiene sentido?** Hay más ácido (60) que base (15) → pH por debajo del pKa3 ✔.

⚠️ La cuenta exacta con las tres Ka (el punto rojo de la curva) da 5,94: como los pKa del cítrico están muy juntos, el 2.º H también empieza a entrar un poco y H-H es solo aproximado. En el examen, H-H como el profesor (5,80).

#### 🧪 Apartado c · ¿Cuántos mL para pH 5,00?

[[IMG img/t10_P10-53_L5.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 68,3 mL · 1,50 M = **102,4 mmol de H₃O⁺**: los primeros **75** convierten todo el citrato en HC₆H₅O₇²⁻, y los otros **27,4** van a por el siguiente paso.
- **La reacción:** primero C₆H₅O₇³⁻ + H₃O⁺ → HC₆H₅O₇²⁻ + H₂O (hasta acabar el C₆H₅O₇³⁻); después HC₆H₅O₇²⁻ + H₃O⁺ → H₂C₆H₅O₇⁻ + H₂O.
- **Por qué pasa:** El H₃O⁺ (fuerte, →) le da su H primero a la base más fuerte, el C₆H₅O₇³⁻. Cuando ya no queda, se lo da al siguiente que puede cogerlo: el HC₆H₅O₇²⁻.
- **Qué hay exactamente en el vaso ahora:** 47,6 mmol de HC₆H₅O₇²⁻ (75 − 27,4) + 27,4 mmol de H₂C₆H₅O₇⁻ + K⁺ y Cl⁻ (espectador: no reacciona con nada y no cuenta para el pH), en 168,3 mL. C₆H₅O₇³⁻: 0.
- **Qué decide el pH:** Tengo a la vez el ácido y su pareja (la base): eso es un **tampón**. El pH sale con Henderson-Hasselbalch, pH = pKa + log(base/ácido): con la pareja H₂C₆H₅O₇⁻/HC₆H₅O₇²⁻, la del pKa2: pH = 4,76 + log(47,6/27,4) = 4,76 + 0,24 = **5,00** ✔ (eso es lo que pedían).

</div>

**⑥ ¿Qué pareja?** Un tampón funciona cuando el pH está cerca de su pKa (pKa ± 1). 5,00 está entre 4,76 y 6,40, y **pegado al pKa2** (a 0,24; del pKa3 está a 1,40, fuera de su ± 1) → la pareja es la del **pKa2**: **HC₆H₅O₇²⁻ (base) / H₂C₆H₅O₇⁻ (ácido)**.

**⑦ Para llegar a esa pareja, el HCl tiene que hacer dos cosas:**
1. Poner el **1.er H a TODOS** los citratos: 75 mmol de H₃O⁺ → 75 HC₆H₅O₇²⁻.
2. Poner el **2.º H a unos cuantos**: z mmol más.

**Reacción** (2.º H) HC₆H₅O₇²⁻ + H₃O⁺ → H₂C₆H₅O₇⁻ + H₂O

| | HC₆H₅O₇²⁻ | H₃O⁺ (los z de más) | H₂C₆H₅O₇⁻ |
|---|---|---|---|
| Antes (mmol) | 75 | z | 0 |
| Reacciona | −z | −z | +z |
| **Después** | **75 − z** | **0** | **z** |

**⑧ H-H con pKa2**, al revés:

$$5{,}00 = 4{,}76 + \log\dfrac{75 - z}{z}$$

1. Paso el 4,76 restando: log[(75 − z)/z] = 5,00 − 4,76 = **0,24**.
2. Quito el log: (75 − z)/z = 10⁰·²⁴ = **1,74**.
3. Paso la z multiplicando: 75 − z = 1,74·z.
4. Junto las z (sumo z): 75 = 1,74·z + z = **2,74·z**.
5. Divido: z = 75 / 2,74 = **27,4 mmol**.

**Compruebo:** HC₆H₅O₇²⁻ = 75 − 27,4 = **47,6**; H₂C₆H₅O₇⁻ = **27,4**. 47,6/27,4 = 1,74 → log 1,74 = 0,24 → pH = 4,76 + 0,24 = **5,00** ✔.

**⑨ Los mL.** HCl total = 75 (el 1.er H, entero) + 27,4 (el 2.º, en parte) = **102,4 mmol** → V = 102,4 / 1,50 = **68,3 mL**.

**¿Tiene sentido?** 68,3 mL está entre 50 (1.ª equivalencia) y 100 (2.ª): estoy en el tramo del 2.º H ✔. Y 5,00 un poco por encima del pKa2 → algo más de base que de ácido: 47,6 > 27,4 ✔.

**Resultado: a) pH = 10,14 · b) pH = 5,80 · c) 68,3 mL de HCl** (el profesor: 10,14 · 5,80 · 68,3 mL ✔).

**Lo que tienes que llevarte:**
- **Una base tribásica con HCl** es un poliprótico al revés: el 1.er H⁺ va con pKa3.
- Para un pH entre dos pKa: el fuerte primero **completa** los H anteriores (75 enteros) y luego hace **z** del siguiente.

##### P10-54 · 1ª convocatoria, 23 de enero de 2025 (ej. 4) · HCl al que se añade nitrito sódico

[[SOL 180:507-590]]

[[IMG img/t10_P10-54.svg 100%]]

### Los detalles del enunciado

- **«Sobre 100,0 mL de una disolución de HCl 0,100 M»**: lo que hay en el **matraz** es el **ácido fuerte**. El HCl está roto entero (HCl + H₂O → H₃O⁺ + Cl⁻): mmol = 100,0 · 0,100 = **10 mmol de H₃O⁺** (y 10 de Cl⁻, que solo mira).
- **«se añaden distintos volúmenes de nitrito sódico 0,500 M»**: en la **bureta** va el **NaNO₂**, una sal → se rompe entera: NaNO₂ → Na⁺ + NO₂⁻. El Na⁺ solo mira. El **NO₂⁻** es la base de la pareja **HNO₂/NO₂⁻** → es una **base débil**. Cada mL trae 0,500 mmol de NO₂⁻.
- **¡Al revés de lo normal!** Hasta ahora, en el matraz había algo débil y en la bureta un fuerte. Aquí en el matraz está el **fuerte** (HCl) y lo que cae es **débil** (NO₂⁻). No pasa nada: hago lo mismo de siempre, tabla de mmol y mirar **qué queda**.
- **«Calcula el pH cuando se han añadido: a) 10,0 mL, b) 20,0 mL, c) 30,0 mL»**: tres momentos.
- **«Supón volúmenes aditivos»**: V del matraz = 100,0 + lo echado (aquí sí hace falta: en a y b calculo concentraciones).
- **«pKa(HNO₂) = 3,14»**: Ka = 10⁻³·¹⁴ = **7,24·10⁻⁴**.

**Datos:** 10 mmol H₃O⁺ en 100,0 mL · NaNO₂ 0,500 M · pKa 3,14. **Me piden:** el pH a 10, 20 y 30 mL.

**Antes de nada: ¿qué pasa cuando cae el NO₂⁻?** En el matraz hay H₃O⁺ (un ácido fuerte). El NO₂⁻ le coge el H, **del todo**:

**Reacción** NO₂⁻ + H₃O⁺ → HNO₂ + H₂O

¿Cuándo se acaba el H₃O⁺? Cuando he echado 10 mmol de NO₂⁻: 10 / 0,500 = **20 mL** (la equivalencia).

| Apartado | V (mL) | mmol NO₂⁻ echados | Qué queda en el matraz | Cómo saco el pH |
|---|---|---|---|---|
| **a** | 10,0 | 5 | sobra H₃O⁺ (fuerte) + HNO₂ | manda el fuerte: [H₃O⁺] directo |
| **b** | 20,0 | 10 | solo HNO₂ | ácido débil solo (tabla con x) |
| **c** | 30,0 | 15 | HNO₂ + sobra NO₂⁻ | tampón: H-H |

**Lo que vamos a hacer:**
- a) tabla (①), el H₃O⁺ que sobra y su concentración (②).
- b) tabla (③), el HNO₂ y su concentración (④), la tabla con x y la ecuación de 2.º grado (⑤).
- c) tabla (⑥) y H-H (⑦).

[[PLAN
a) 10 H₃O⁺ + 5 NO₂⁻ --[① tabla]--> sobran 5 H₃O⁺ --[② ÷ 110 mL]--> 0,0455 M --[−log]--> !1,34
b) 10 H₃O⁺ + 10 NO₂⁻ --[③ tabla]--> 10 HNO₂ --[④ ÷ 120 mL]--> 0,0833 M --[⑤ Ka, 2.º grado]--> !2,13
c) 10 H₃O⁺ + 15 NO₂⁻ --[⑥ tabla]--> 10 HNO₂ · 5 NO₂⁻ --[⑦ H-H]--> !2,84
]]

#### 🧪 Paso 0 · El montaje al revés

[[IMG img/t10_P10-54_L1.svg 100%]]

#### 🧪 Apartado a · 10,0 mL de NaNO₂

[[IMG img/t10_P10-54_L2.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 10,0 mL · 0,500 M = **5 mmol de NO₂⁻** (y 5 de Na⁺). Ojo: aquí en el vaso está el **HCl** (10 mmol de H₃O⁺) y lo que echo es la base débil.
- **La reacción:** NO₂⁻ + H₃O⁺ → HNO₂ + H₂O.
- **Por qué pasa:** El H₃O⁺ del HCl es **fuerte**: a cada NO₂⁻ que cae le pasa su H enseguida y hasta el final (**→**). Hay 10 de H₃O⁺ y solo 5 de NO₂⁻: se acaba el NO₂⁻ y **sobra H₃O⁺**.
- **Qué hay exactamente en el vaso ahora:** 5 mmol de H₃O⁺ (10 − 5) + 5 mmol de HNO₂ + Na⁺ y Cl⁻ (espectador: no reacciona con nada y no cuenta para el pH), en 110,0 mL. NO₂⁻: 0.
- **Qué decide el pH:** el H₃O⁺ que sobra del HCl. El HNO₂ también suelta un poquito, pero es una miseria al lado: **manda el fuerte**. [H₃O⁺] = 5/110 = 0,0455 M → **pH 1,34**.

</div>

**① La tabla.** 10,0 mL · 0,500 M = **5 mmol de NO₂⁻**:

| | NO₂⁻ | H₃O⁺ | HNO₂ |
|---|---|---|---|
| Antes (mmol) | 5 | 10 | 0 |
| Reacciona | −5 | −5 | +5 |
| **Después** | **0** | **5** | **5** |

**② Sobra ácido fuerte.** Quedan 5 mmol de H₃O⁺ (del HCl) y 5 de HNO₂. El que manda es el **fuerte**: el HNO₂ es débil y, con tanto H₃O⁺ ya en el agua, casi no se rompe (no le aporta casi nada). Así que:
1. Volumen: 100,0 + 10,0 = **110 mL**.
2. [H₃O⁺] = 5 / 110 = **0,0455 M**.
3. pH = −log(0,0455) = **1,34**.

**¿Tiene sentido?** He gastado la mitad del ácido fuerte, y además lo he diluido: el pH sube un poco desde el inicial (HCl 0,100 M → pH 1,00) ✔. (El profesor da 1,35; la diferencia es de redondeo.)

#### 🧪 Apartado b · 20,0 mL: la equivalencia

[[IMG img/t10_P10-54_L3.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 20,0 mL · 0,500 M = **10 mmol de NO₂⁻**: uno por cada H₃O⁺. **Equivalencia**.
- **Qué hay exactamente en el vaso ahora:** **solo HNO₂**: 10 mmol, con Na⁺ y Cl⁻ (espectador: no reacciona con nada y no cuenta para el pH), en 120,0 mL (0,0833 M). H₃O⁺ del HCl: 0. NO₂⁻: 0.
- **La reacción que queda:** HNO₂ + H₂O ⇌ NO₂⁻ + H₃O⁺.
- **Por qué esta:** Ya no queda base en el vaso: el HNO₂ solo puede darle el H al agua. Es un ácido **débil** → poquito (**⇌**).
- **Qué decide el pH:** el H₃O⁺ que fabrica, con la Ka → **pH 2,13** (ácido: solo queda un ácido).

</div>

**③ La tabla.** 20,0 mL · 0,500 M = **10 mmol de NO₂⁻**:

| | NO₂⁻ | H₃O⁺ | HNO₂ |
|---|---|---|---|
| Antes (mmol) | 10 | 10 | 0 |
| Reacciona | −10 | −10 | +10 |
| **Después** | **0** | **0** | **10** |

**④ Solo queda HNO₂**, un ácido débil: 10 mmol en 100,0 + 20,0 = 120 mL → c = 10/120 = **0,0833 M**.

**⑤ Ácido débil solo** (como el 10.1 del profesor):

**Reacción** HNO₂ + H₂O ⇌ NO₂⁻ + H₃O⁺

| | HNO₂ | NO₂⁻ | H₃O⁺ |
|---|---|---|---|
| Inicio (M) | 0,0833 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,0833 − x** | **x** | **x** |

$$K_a = \dfrac{[\text{NO}_{2}^{-}]\cdot[\text{H}_{3}\text{O}^{+}]}{[\text{HNO}_{2}]} = \dfrac{x\cdot x}{0{,}0833 - x} = 7{,}24\cdot10^{-4}$$

**¿Puedo quitar la x?** La regla: c > 100·Ka. 100·Ka = 0,0724, y c = 0,0833: se cumple **por los pelos**. El HNO₂ es un ácido débil «bastante fuerte» (Ka grande) y se rompe un 9 %. El profesor aquí **no la quita**: resuelve la ecuación entera. Lo hago así, paso a paso:
1. Paso el (0,0833 − x) multiplicando: x² = 7,24·10⁻⁴ · (0,0833 − x).
2. Reparto: x² = 6,03·10⁻⁵ − 7,24·10⁻⁴·x.
3. Lo paso todo a la izquierda: **x² + 7,24·10⁻⁴·x − 6,03·10⁻⁵ = 0**. Es de 2.º grado con a = 1, b = 7,24·10⁻⁴ y el número suelto = −6,03·10⁻⁵.
4. Fórmula: x = [−b + √(b² − 4·a·(número suelto))] / 2a (me quedo con el +: con el − la x saldría negativa).
5. Dentro de la raíz: b² = 5,24·10⁻⁷; −4·a·(número suelto) = −4 · 1 · (−6,03·10⁻⁵) = 4 · 6,03·10⁻⁵ = 2,41·10⁻⁴; suma = **2,42·10⁻⁴** → raíz = **0,01555**.
6. x = (−0,000724 + 0,01555) / 2 = 0,01483 / 2 = **7,41·10⁻³ M** = [H₃O⁺].
7. pH = −log(7,41·10⁻³) = **2,13**.

$$x = \dfrac{-7{,}24\cdot10^{-4} + \sqrt{(7{,}24\cdot10^{-4})^2 + 4\cdot6{,}03\cdot10^{-5}}}{2} = 7{,}41\cdot10^{-3}\ \text{M} \Rightarrow \text{pH} = 2{,}13$$

(Si hubiera quitado la x: x = √(7,24·10⁻⁴ · 0,0833) = 7,77·10⁻³ → pH 2,11. Casi lo mismo.)

**¿Tiene sentido?** En la equivalencia de esta valoración no queda base: queda un **ácido** (HNO₂) → pH ácido, por debajo de 7 ✔. (Es como valorar una base débil con un ácido fuerte: la equivalencia cae en zona ácida.)

#### 🧪 Apartado c · 30,0 mL: me paso

[[IMG img/t10_P10-54_L4.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 30,0 mL · 0,500 M = **15 mmol de NO₂⁻**: 10 se gastaron con el H₃O⁺ y **5 sobran**.
- **Qué hay exactamente en el vaso ahora:** 10 mmol de HNO₂ + 5 mmol de NO₂⁻ (el que ya no tiene con quién reaccionar) + Na⁺ y Cl⁻ (espectador: no reacciona con nada y no cuenta para el pH), en 130,0 mL. H₃O⁺ del HCl: 0.
- **La reacción que queda:** HNO₂ + H₂O ⇌ NO₂⁻ + H₃O⁺.
- **Por qué esta:** Ya no queda H₃O⁺ fuerte: el NO₂⁻ que cae ya no reacciona con nadie. En el vaso conviven el ácido (HNO₂) y su pareja (NO₂⁻).
- **Qué decide el pH:** Tengo a la vez el ácido y su pareja (la base): eso es un **tampón**. El pH sale con Henderson-Hasselbalch, pH = pKa + log(base/ácido): pH = 3,14 + log(5/10) = 3,14 − 0,30 = **2,84**.

</div>

**⑥ La tabla.** 30,0 mL · 0,500 M = **15 mmol de NO₂⁻**:

| | NO₂⁻ | H₃O⁺ | HNO₂ |
|---|---|---|---|
| Antes (mmol) | 15 | 10 | 0 |
| Reacciona | −10 | −10 | +10 |
| **Después** | **5** | **0** | **10** |

Ahora se acaba el H₃O⁺ (10) y **sobra NO₂⁻** (5). Quedan HNO₂ (ácido) y NO₂⁻ (su base) → **tampón**.

**⑦ H-H** (base = NO₂⁻ arriba, ácido = HNO₂ abajo):

$$\text{pH} = 3{,}14 + \log\dfrac{5}{10}$$

1. 5/10 = **0,5**.
2. log 0,5 = **−0,30**.
3. pH = 3,14 − 0,30 = **2,84**.

**¿Tiene sentido?** Más ácido (10) que base (5) → pH por debajo del pKa (3,14) ✔. Y la curva sube muy poco en todo el recorrido (de 1 a 3): como lo que echo es una base **débil**, nunca llega a pH básico.

**Resultado: a) pH 1,34 (sobra HCl) · b) pH 2,13 (equivalencia: HNO₂ solo) · c) pH 2,84 (tampón)** (el profesor: 1,35 · 2,13 · 2,84 ✔).

**Lo que tienes que llevarte:**
- **Da igual quién valore a quién**: tabla de mmol y mirar **qué queda**.
- Si lo que sobra es un **fuerte**, manda él: su concentración directa (el débil no aporta casi nada).

##### P10-55 · 1ª convocatoria, 11 de enero de 2024 (ej. 5) · NaH₂PO₄ con NaOH 1,00 M

[[SOL 171:155-273]]

[[IMG img/t10_P10-55.svg 100%]]

### Los detalles del enunciado

- **«se parte de 100,0 mL de una disolución 0,210 M de NaH₂PO₄»**: lo que hay en el **matraz**. Es una sal → se rompe entera: NaH₂PO₄ → Na⁺ + H₂PO₄⁻. El Na⁺ solo mira. mmol = 100,0 · 0,210 = **21 mmol de H₂PO₄⁻**.
- **El H₂PO₄⁻ es el ácido fosfórico (H₃PO₄) que ya ha perdido su 1.er H**: le quedan **dos** H por quitar, y además podría coger uno → es un **anfótero** (como el HSO₃⁻ del P10-5).
- **«y se van añadiendo distintos volúmenes de NaOH 1,00 M»**: en la **bureta**, la base fuerte: cada OH⁻ le quita un H al fosfato, del todo. El pH va **subiendo**.
- **«a) el pH inicial y cuando se han añadido b) 10,0 mL, c) 30,0 mL y d) 50,0 mL»**: cuatro momentos.
- **«Ka1 = 7,1·10⁻³; Ka2 = 6,3·10⁻⁸; Ka3 = 4,2·10⁻¹³»**: las paso a pKa (−log): pKa1 = **2,15** · pKa2 = **7,20** · pKa3 = **12,38**.

**Datos:** 21 mmol H₂PO₄⁻ en 100,0 mL · pKa 2,15 / 7,20 / 12,38 · NaOH 1,00 M. **Me piden:** el pH a 0, 10, 30 y 50 mL.

**Antes de nada: ¿qué H quita cada OH⁻?** Mira la fila (dibujo 2). Empiezo en el **H₂PO₄⁻** (2.º puesto) y la NaOH me lleva a la **derecha**:
1. Los primeros OH⁻ quitan el H que pasa H₂PO₄⁻ → **HPO₄²⁻** (pareja del **pKa2**):

**Reacción** H₂PO₄⁻ + OH⁻ → HPO₄²⁻ + H₂O

2. Cuando todos son HPO₄²⁻, los siguientes OH⁻ pasan HPO₄²⁻ → **PO₄³⁻** (pareja del **pKa3**):

**Reacción** HPO₄²⁻ + OH⁻ → PO₄³⁻ + H₂O

¿Cuánta NaOH por H? 21 mmol / 1,00 M = **21 mL**. Equivalencias a **21 mL** y **42 mL**.

| Apartado | V (mL) | mmol OH⁻ | Qué hay en el matraz | Cómo saco el pH |
|---|---|---|---|---|
| **a** | 0 | 0 | solo H₂PO₄⁻ | anfótero: (pKa1 + pKa2)/2 |
| **b** | 10 | 10 | H₂PO₄⁻ + HPO₄²⁻ (antes de 21) | tampón: H-H con pKa2 |
| **c** | 30 | 30 = 21 + 9 | HPO₄²⁻ + PO₄³⁻ (entre 21 y 42) | tampón: H-H con pKa3 |
| **d** | 50 | 50 = 42 + 8 | PO₄³⁻ + sobra OH⁻ (más de 42) | manda el fuerte: [OH⁻] directo |

**Lo que vamos a hacer:** a) la media de los pKa (①); b) tabla y H-H con pKa2 (②); c) dos tablas (los 21 primeros y los 9 siguientes) y H-H con pKa3 (③); d) el OH⁻ que sobra y su concentración (④).

[[PLAN
a) H₂PO₄⁻ solo (anfótero) --[① (pKa1 + pKa2)/2]--> !4,67
b) 21 H₂PO₄⁻ + 10 OH⁻ --[② tabla → 11 / 10 · H-H pKa2]--> !7,16
c) 21 H₂PO₄⁻ + 30 OH⁻ --[③ 21 → todo HPO₄²⁻; 9 más → 12 / 9 · H-H pKa3]--> !12,25
d) 50 OH⁻ − 42 gastados = 8 --[④ ÷ 150 mL → pOH]--> !12,73
]]

#### 🧪 Paso 0 · El montaje y la fila

[[IMG img/t10_P10-55_L1.svg 100%]]

[[IMG img/t10_P10-55_L2.svg 100%]]

#### 🧪 Apartado a · V = 0: el H₂PO₄⁻ solo

[[IMG img/t10_P10-55_L3.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** nada todavía.
- **Qué hay en el vaso:** 21 mmol de H₂PO₄⁻ en 100,0 mL (0,210 M) y 21 de Na⁺ (espectador: no reacciona con nada y no cuenta para el pH).
- **La reacción:** 2 H₂PO₄⁻ ⇌ H₃PO₄ + HPO₄²⁻.
- **Por qué esta y no otra:** El H₂PO₄⁻ está en medio de la fila del fosfórico: es **anfótero** (puede dar un H y puede coger otro). Solo hay H₂PO₄⁻, así que se pasan el H entre ellos: uno lo da y otro lo coge. Muy poquito → **⇌**.
- **Qué decide el pH:** el atajo del anfótero, con los dos pKa que lo rodean: pH = (2,15 + 7,20)/2 = **4,67**.

</div>

**① El anfótero.** El H₂PO₄⁻ está en medio de la fila, entre el pKa1 y el pKa2.

**La forma más corta (la del examen): la media de los dos pKa.** El H₂PO₄⁻ es anfótero: unos H₂PO₄⁻ dan su H (eso baja el pH) y otros cogen uno (eso lo sube). Se compensan, y el pH se queda **justo a mitad de camino** entre los dos pKa. Es la fórmula de la diapositiva, y el profesor llega a ella al final del Ejercicio 10.5:

$$\text{pH} = \dfrac{\text{p}K_{a1} + \text{p}K_{a2}}{2} = \dfrac{2{,}15 + 7{,}20}{2} = 4{,}67$$

**🔎 Solo si quieres ver de dónde sale la media** (el método completo del profesor, Ejercicio 10.5). En el examen no hace falta: con la línea de arriba basta.

Lo hago como el profesor (Ejercicio 10.5) y como en el P10-2: escribo lo que hace el H₂PO₄⁻ con el agua y lo sumo. Lo que sale a los dos lados (H₂O, H₃O⁺ y OH⁻) se tacha, y las K se multiplican:

| Qué pasa en el vaso | Reacción | K |
|---|---|---|
| unos H₂PO₄⁻ dan su H al agua | H₂PO₄⁻ + H₂O ⇌ HPO₄²⁻ + H₃O⁺ | Ka2 |
| otros H₂PO₄⁻ le quitan un H al agua | H₂PO₄⁻ + H₂O ⇌ H₃PO₄ + OH⁻ | Kb = Kw/Ka1 |
| el H₃O⁺ y el OH⁻ se encuentran y se hacen agua | H₃O⁺ + OH⁻ ⇌ H₂O + H₂O | 1/Kw |
| **sumadas** | **2 H₂PO₄⁻ ⇌ H₃PO₄ + HPO₄²⁻** | **Ka2 · (Kw/Ka1) · (1/Kw) = Ka2/Ka1** |

**Reacción** 2 H₂PO₄⁻ ⇌ H₃PO₄ + HPO₄²⁻

$$K = \dfrac{K_{a2}}{K_{a1}} = \dfrac{6{,}30\cdot 10^{-8}}{7{,}10\cdot 10^{-3}} = 8{,}87\cdot 10^{-6}$$

x = lo que se forma de H₃PO₄ (y de HPO₄²⁻, uno de cada); por cada uno se gastan **dos** H₂PO₄⁻ → −2x.

| | 2 H₂PO₄⁻ | H₃PO₄ | HPO₄²⁻ |
|---|---|---|---|
| Principio (M) | 0,210 | 0 | 0 |
| Cambio | −2x | +x | +x |
| **Equilibrio** | **0,210 − 2x** | **x** | **x** |

Escribo la K y hago la **raíz cuadrada a los dos lados** (arriba y abajo hay cuadrados):

$$8{,}87\cdot 10^{-6} = \dfrac{x^2}{(0{,}210 - 2x)^2} \;\Rightarrow\; 2{,}98\cdot 10^{-3} = \dfrac{x}{0{,}210 - 2x}$$

Paso el denominador multiplicando, reparto, junto las x y divido:

$$6{,}26\cdot 10^{-4} - 5{,}96\cdot 10^{-3}\,x = x \;\Rightarrow\; 6{,}26\cdot 10^{-4} = 1{,}006\,x \;\Rightarrow\; x = 6{,}22\cdot 10^{-4}\ \text{M}$$

**En el equilibrio:** [H₂PO₄⁻] = 0,210 − 2x = **0,209 M** · [H₃PO₄] = [HPO₄²⁻] = x = **6,22·10⁻⁴ M**. El H₂PO₄⁻ casi no se mueve.

Saco el H₃O⁺ de la Ka1, que ya tiene todo menos él (Ka1 = [H₂PO₄⁻]·[H₃O⁺] / [H₃PO₄]; paso el [H₃PO₄] multiplicando y el [H₂PO₄⁻] dividiendo):

$$[\text{H}_3\text{O}^+] = \dfrac{K_{a1}\cdot[\text{H}_{3}\text{PO}_{4}]}{[\text{H}_{2}\text{PO}_{4}^{-}]} = \dfrac{7{,}10\cdot 10^{-3}\cdot 6{,}22\cdot 10^{-4}}{0{,}209} = 2{,}11\cdot 10^{-5}\ \text{M} \;\Rightarrow\; \text{pH} = 4{,}67$$

Sale lo mismo que con la media: **pH = 4,67** ✔.

**¿Tiene sentido?** El H₂PO₄⁻ da su H más fácil (Ka2 = 6,3·10⁻⁸) que lo coge (Kb = Kw/Ka1 = 1,4·10⁻¹²) → gana lo ácido → pH ácido ✔. El profesor lo llama «sal ácida».

#### 🧪 Apartado b · V = 10,0 mL

[[IMG img/t10_P10-55_L4.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 10,0 mL · 1,00 M = **10 mmol de OH⁻** (y 10 de Na⁺).
- **La reacción:** H₂PO₄⁻ + OH⁻ → HPO₄²⁻ + H₂O.
- **Por qué pasa:** El OH⁻ es una base **fuerte**: en cuanto cae al vaso le arranca el H al H₂PO₄⁻ que tiene delante y ya no se lo devuelve. Por eso la flecha es **→** (va hasta el final): cada OH⁻ que cae se come un H₂PO₄⁻, hasta que se acaba uno de los dos. Hay 21 de H₂PO₄⁻ y 10 de OH⁻: se acaba el OH⁻.
- **Qué hay exactamente en el vaso ahora:** 11 mmol de H₂PO₄⁻ (21 − 10) + 10 mmol de HPO₄²⁻ + Na⁺ (espectador: no reacciona con nada y no cuenta para el pH), en 110,0 mL. OH⁻: 0.
- **Qué decide el pH:** Tengo a la vez el ácido y su pareja (la base): eso es un **tampón**. El pH sale con Henderson-Hasselbalch, pH = pKa + log(base/ácido): pH = 7,20 + log(10/11) = 7,20 − 0,04 = **7,16**.

</div>

**② La tabla.** 10,0 mL · 1,00 M = **10 mmol de OH⁻**. No llegan a 21: solo quitan el H a 10 H₂PO₄⁻:

| | H₂PO₄⁻ | OH⁻ | HPO₄²⁻ |
|---|---|---|---|
| Antes (mmol) | 21 | 10 | 0 |
| Reacciona | −10 | −10 | +10 |
| **Después** | **11** | **0** | **10** |

Quedan H₂PO₄⁻ (ácido) y HPO₄²⁻ (base) → tampón de la pareja del **pKa2**:

$$\text{pH} = 7{,}20 + \log\dfrac{10}{11}$$

1. 10/11 = **0,909**.
2. log 0,909 = **−0,04**.
3. pH = 7,20 − 0,04 = **7,16**.

**¿Tiene sentido?** Casi mitad y mitad (10 y 11) → pH casi igual al pKa2 ✔.

#### 🧪 Apartado c · V = 30,0 mL

[[IMG img/t10_P10-55_L5.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 30,0 mL · 1,00 M = **30 mmol de OH⁻**: los primeros **21** quitan un H a todos los H₂PO₄⁻ y los otros **9** van a por el siguiente H.
- **La reacción:** primero H₂PO₄⁻ + OH⁻ → HPO₄²⁻ + H₂O (hasta acabar el H₂PO₄⁻); después HPO₄²⁻ + OH⁻ → PO₄³⁻ + H₂O.
- **Por qué pasa:** El OH⁻ (fuerte, →) le quita el H primero al que lo suelta más fácil, el H₂PO₄⁻. Cuando ya no queda, va a por el siguiente que tiene H: el HPO₄²⁻.
- **Qué hay exactamente en el vaso ahora:** 12 mmol de HPO₄²⁻ (21 − 9) + 9 mmol de PO₄³⁻ + Na⁺ (espectador: no reacciona con nada y no cuenta para el pH), en 130,0 mL. H₂PO₄⁻: 0. OH⁻: 0.
- **Qué decide el pH:** Tengo a la vez el ácido y su pareja (la base): eso es un **tampón**. El pH sale con Henderson-Hasselbalch, pH = pKa + log(base/ácido): con la pareja HPO₄²⁻/PO₄³⁻, la del pKa3: pH = 12,38 + log(9/12) = 12,38 − 0,13 = **12,25**.

</div>

**③ Dos pasos.** 30,0 mL · 1,00 M = **30 mmol de OH⁻**. Los OH⁻ van **primero** al 1.er H que queda:

Paso 1: los **21 primeros** OH⁻ pasan **todos** los H₂PO₄⁻ a HPO₄²⁻:

| | H₂PO₄⁻ | OH⁻ | HPO₄²⁻ |
|---|---|---|---|
| Antes (mmol) | 21 | 30 | 0 |
| Reacciona | −21 | −21 | +21 |
| **Después** | **0** | **9** | **21** |

Paso 2: los **9 que sobran** le quitan el siguiente H a 9 HPO₄²⁻:

| | HPO₄²⁻ | OH⁻ | PO₄³⁻ |
|---|---|---|---|
| Antes (mmol) | 21 | 9 | 0 |
| Reacciona | −9 | −9 | +9 |
| **Después** | **12** | **0** | **9** |

Quedan HPO₄²⁻ (ácido) y PO₄³⁻ (base) → tampón de la pareja del **pKa3**:

$$\text{pH} = 12{,}38 + \log\dfrac{9}{12}$$

1. 9/12 = **0,75**.
2. log 0,75 = **−0,125**.
3. pH = 12,38 − 0,125 = **12,25** (el profesor redondea a 12,26).

⚠️ A pH 12 el agua ya tiene mucho OH⁻ y el PO₄³⁻ es una base bastante fuerte, así que H-H es solo aproximado (el cálculo exacto de la curva da 12,1). En el examen, H-H como el profesor.

#### 🧪 Apartado d · V = 50,0 mL: me paso

[[IMG img/t10_P10-55_L6.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 50,0 mL · 1,00 M = **50 mmol de OH⁻**: 21 para el 1.er paso + 21 para el 2.º = 42 gastados; **sobran 8**.
- **Qué hay exactamente en el vaso ahora:** 21 mmol de PO₄³⁻ + **8 mmol de OH⁻ libre** + Na⁺ (espectador: no reacciona con nada y no cuenta para el pH), en 150,0 mL.
- **Por qué el pH ya no lo decide ningún débil:** Ya no queda HPO₄²⁻ para comerse el OH⁻: el que cae se queda **libre**. También está el PO₄³⁻, que fabrica un poquito de OH⁻ con el agua, pero es una miseria al lado del OH⁻ que sobra del NaOH: **manda el fuerte**.
- **Qué decide el pH:** [OH⁻] = 8/150 = 0,0533 M → pOH = 1,27 → **pH 12,73**.

</div>

**④ El OH⁻ que sobra.** 50 mmol de OH⁻:
1. 21 para quitar el 1.er H (→ HPO₄²⁻) + 21 para el 2.º (→ PO₄³⁻) = **42 gastados**.
2. Sobran 50 − 42 = **8 mmol de OH⁻** (base fuerte: manda ella).
3. Volumen: 100,0 + 50,0 = **150 mL** → [OH⁻] = 8/150 = **0,0533 M**.
4. pOH = −log(0,0533) = **1,27** → pH = 14 − 1,27 = **12,73**.

⚠️ El PO₄³⁻ también coge H del agua y suelta algo más de OH⁻ (su Kb = Kw/Ka3 = 0,024, nada pequeña), así que el pH real es algo mayor (la curva exacta da 12,9). El profesor solo cuenta el OH⁻ que sobra: 12,73.

**Resultado: a) 4,67 (anfótero) · b) 7,16 (tampón H₂PO₄⁻/HPO₄²⁻) · c) 12,25 (tampón HPO₄²⁻/PO₄³⁻) · d) 12,73 (sobra NaOH)** (el profesor: 4,67 · 7,16 · 12,26 · 12,73 ✔).

**Lo que tienes que llevarte:**
- **Empezar con una sal ácida** es empezar la curva «a mitad»: el primer punto es el anfótero.
- Con un poliprótico, los OH⁻ **terminan un H antes de empezar el siguiente**: si sobran, haz una segunda tabla.

##### P10-56 · 3ª convocatoria, 20 de octubre de 2023 (ej. 3) · Los 5 puntos del succínico con NaOH 0,200 M

[[SOL 164:548-645]]

[[IMG img/t10_P10-56.svg 100%]]

### Los detalles del enunciado

- **«Calcula los 5 puntos más importantes en la curva de valoración»**: los cinco de un diprótico (diap. 37-38): el inicio, la mitad del 1.er H, el 1.er H entero, la mitad del 2.º y los dos H enteros.
- **«de 100 mL de una disolución de ácido succínico (HOOC-CH₂-CH₂-COOH) 0,100 M»**: en el **matraz**. El mismo ácido del P10-52: **dos –COOH** → diprótico, **H₂C₄H₄O₄**. mmol = 100 · 0,100 = **10 mmol**.
- **«con NaOH 0,200 M»**: en la **bureta**, la base fuerte: cada OH⁻ le quita un H, del todo.
- **«(pKa1 = 4,2; pKa2 = 5,6)»**: pKa1 para el 1.er H (pareja H₂C₄H₄O₄/HC₄H₄O₄⁻) y pKa2 para el 2.º (pareja HC₄H₄O₄⁻/C₄H₄O₄²⁻).

**Datos:** 10 mmol de H₂C₄H₄O₄ en 100 mL · pKa1 4,2 · pKa2 5,6 · NaOH 0,200 M. **Me piden:** volumen y pH de los cinco puntos.

**Antes de nada: ¿cuándo se acaba cada H?**

**Reacción** (1.er H) H₂C₄H₄O₄ + OH⁻ → HC₄H₄O₄⁻ + H₂O

**Reacción** (2.º H) HC₄H₄O₄⁻ + OH⁻ → C₄H₄O₄²⁻ + H₂O

1. 1.er H: 10 mmol de OH⁻ → V = 10 / 0,200 = **50 mL** (1.ª equivalencia).
2. 2.º H: otros 10 mmol → otros 50 mL → **100 mL** (2.ª equivalencia).
3. Las mitades: **25 mL** y **75 mL**.

| Punto | V (mL) | mmol OH⁻ | Qué hay en el matraz | Cómo saco el pH |
|---|---|---|---|---|
| **①** | 0 | 0 | solo H₂C₄H₄O₄ | ácido débil solo (Ka1) |
| **②** | 25 | 5 | 5 H₂C₄H₄O₄ + 5 HC₄H₄O₄⁻ | mitad y mitad: pH = pKa1 |
| **③** | 50 | 10 | 10 HC₄H₄O₄⁻ | anfótero: (pKa1 + pKa2)/2 |
| **④** | 75 | 15 | 5 HC₄H₄O₄⁻ + 5 C₄H₄O₄²⁻ | mitad y mitad: pH = pKa2 |
| **⑤** | 100 | 20 | 10 C₄H₄O₄²⁻ | base débil sola (Kb = Kw/Ka2) |

**Lo que vamos a hacer:** un punto cada vez: ① tabla con x; ② y ④ tabla de mmol + H-H; ③ la media; ⑤ la Kb y la tabla con x.

[[PLAN
10 mmol --[÷ 0,200 M]--> V_eq1 = 50 mL · V_eq2 = 100 mL
① 0,100 M ácido débil --[x = √(Ka1·c)]--> !① 2,6
② 25 mL · ④ 75 mL --[mitad y mitad → log 1 = 0]--> !② 4,2 · ④ 5,6
③ 50 mL anfótero --[(pKa1 + pKa2)/2]--> !③ 4,9
⑤ 10 mmol C₄H₄O₄²⁻ en 200 mL --[Kb = Kw/Ka2 · x = √(Kb·c)]--> !⑤ 9,15
]]

#### 🧪 Paso 0 · El montaje

[[IMG img/t10_P10-56_L1.svg 100%]]

#### 🧪 Punto ① · V = 0

[[IMG img/t10_P10-56_L2.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** nada todavía.
- **Qué hay en el vaso:** 10 mmol de H₂C₄H₄O₄ (ácido succínico) en 100 mL. Nada más. Tiene **dos H** para soltar: el 1.º se suelta más fácil (pKa1 4,2) que el 2.º (pKa2 5,6).
- **La reacción:** H₂C₄H₄O₄ + H₂O ⇌ HC₄H₄O₄⁻ + H₃O⁺.
- **Por qué esta y no otra:** En el vaso no hay ninguna base que le quite el H al H₂C₄H₄O₄: lo único que tiene cerca es el agua. Como es un ácido **débil**, solo unos pocos sueltan el H y casi todos se quedan como estaban: por eso **⇌** (va y vuelve), no →. El 2.º H ni se mueve: tan poquito que no cuenta.
- **Qué decide el pH:** el poquito de H₃O⁺ que fabrica esa reacción (tabla con x y la Ka) → **pH 2,6** (ácido, claro: solo hay ácido).

</div>

Ácido débil solo: unos poquísimos sueltan su 1.er H (el 2.º lo ignoro: casi nada). Como el profesor (10.1 y 10.3):

**Reacción** H₂C₄H₄O₄ + H₂O ⇌ HC₄H₄O₄⁻ + H₃O⁺

| | H₂C₄H₄O₄ | HC₄H₄O₄⁻ | H₃O⁺ |
|---|---|---|---|
| Inicio (M) | 0,100 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,100 − x** | **x** | **x** |

Ka1 = 10⁻⁴·² = **6,31·10⁻⁵**.

$$K_{a1} = \dfrac{[\text{HC}_{4}\text{H}_{4}\text{O}_{4}^{-}]\cdot[\text{H}_{3}\text{O}^{+}]}{[\text{H}_{2}\text{C}_{4}\text{H}_{4}\text{O}_{4}]} = \dfrac{x\cdot x}{0{,}100 - x}$$

**¿Puedo quitar la x?** 100·Ka1 = 6,31·10⁻³, y 0,100 es mayor (16 veces) → **sí**: 0,100 − x ≈ 0,100.
1. x² = 6,31·10⁻⁵ · 0,100 = **6,31·10⁻⁶**.
2. x = √(6,31·10⁻⁶) = **2,51·10⁻³ M** = [H₃O⁺].
3. pH = −log(2,51·10⁻³) = **2,60**.

$$x = \sqrt{6{,}31\cdot10^{-5}\cdot0{,}100} = 2{,}51\cdot10^{-3}\ \text{M} \Rightarrow \text{pH} = 2{,}6$$

(El profesor pone 2,5: es redondeo; la cuenta da 2,60.)

#### 🧪 Punto ② · V = 25 mL

[[IMG img/t10_P10-56_L3.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 25 mL · 0,2 M = **5 mmol de OH⁻** (y 5 de Na⁺), la mitad de los 10 mmol de ácido.
- **La reacción:** H₂C₄H₄O₄ + OH⁻ → HC₄H₄O₄⁻ + H₂O.
- **Por qué pasa:** El OH⁻ es una base **fuerte**: en cuanto cae al vaso le arranca el H al H₂C₄H₄O₄ que tiene delante y ya no se lo devuelve. Por eso la flecha es **→** (va hasta el final): cada OH⁻ que cae se come un H₂C₄H₄O₄, hasta que se acaba uno de los dos. Va a por el **1.er H** (el más fácil). Como hay 10 de ácido y solo 5 de OH⁻, se acaba el OH⁻: solo la mitad del ácido pierde su H.
- **Qué hay exactamente en el vaso ahora:** 5 mmol de H₂C₄H₄O₄ (los que no tocó nadie) + 5 mmol de HC₄H₄O₄⁻ (los recién fabricados) + 5 de Na⁺ (espectador: no reacciona con nada y no cuenta para el pH), en 125 mL. OH⁻: 0.
- **Qué decide el pH:** Tengo a la vez el ácido y su pareja (la base): eso es un **tampón**. El pH sale con Henderson-Hasselbalch, pH = pKa + log(base/ácido): pH = 4,2 + log(5/5) = 4,2 + log 1 = 4,2 + 0 = **4,2** (justo el pKa1: por eso se llama «mitad del 1.er H»).

</div>

25 mL · 0,200 M = **5 mmol de OH⁻**:

| | H₂C₄H₄O₄ | OH⁻ | HC₄H₄O₄⁻ |
|---|---|---|---|
| Antes (mmol) | 10 | 5 | 0 |
| Reacciona | −5 | −5 | +5 |
| **Después** | **5** | **0** | **5** |

Mitad y mitad de la pareja del 1.er H:

$$\text{pH} = 4{,}2 + \log\dfrac{5}{5} = 4{,}2 + \log 1 = 4{,}2 + 0 = 4{,}2$$

#### 🧪 Punto ③ · V = 50 mL

[[IMG img/t10_P10-56_L4.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 50 mL · 0,2 M = **10 mmol de OH⁻**: uno por cada H₂C₄H₄O₄. Es la **1.ª equivalencia**.
- **Qué hay exactamente en el vaso ahora:** **solo HC₄H₄O₄⁻**: 10 mmol, con 10 de Na⁺ (espectador: no reacciona con nada y no cuenta para el pH), en 150 mL. H₂C₄H₄O₄: 0 (todos han perdido el 1.er H). OH⁻: 0 (se lo han comido todo). C₄H₄O₄²⁻: 0 (aún nadie ha perdido el 2.º H).
- **La reacción que queda:** 2 HC₄H₄O₄⁻ ⇌ H₂C₄H₄O₄ + C₄H₄O₄²⁻.
- **Por qué esta:** El HC₄H₄O₄⁻ es **anfótero**: le queda un H para dar y además puede coger otro. Como en el vaso solo hay HC₄H₄O₄⁻, se pasan el H entre ellos: uno lo da (y se queda en C₄H₄O₄²⁻) y otro lo coge (y vuelve a H₂C₄H₄O₄). Pasa muy poquito → **⇌**.
- **Qué decide el pH:** esa pareja de reacciones. El atajo: pH = (pKa1 + pKa2)/2 = (4,2 + 5,6)/2 = **4,9**. No depende de la concentración.

</div>

50 mL · 0,200 M = **10 mmol de OH⁻**: justo para quitar todos los 1.os H:

| | H₂C₄H₄O₄ | OH⁻ | HC₄H₄O₄⁻ |
|---|---|---|---|
| Antes (mmol) | 10 | 10 | 0 |
| Reacciona | −10 | −10 | +10 |
| **Después** | **0** | **0** | **10** |

Solo HC₄H₄O₄⁻: puede dar su H y puede coger uno → **anfótero**. Unos dan (baja el pH), otros cogen (lo sube), se compensan y el pH queda a mitad de camino entre los dos pKa:

$$\text{pH} = \dfrac{\text{p}K_{a1} + \text{p}K_{a2}}{2} = \dfrac{4{,}2 + 5{,}6}{2} = 4{,}9$$

(🔎 De dónde sale esta media, con el método completo del profesor del Ejercicio 10.5, lo tienes paso a paso en el punto ③ del P10-52: es el mismo ácido.)

#### 🧪 Punto ④ · V = 75 mL

[[IMG img/t10_P10-56_L5.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 75 mL · 0,2 M = **15 mmol de OH⁻**: 10 ya se gastaron en quitar el 1.er H a todos, y los otros **5** van a por el 2.º H.
- **La reacción:** HC₄H₄O₄⁻ + OH⁻ → C₄H₄O₄²⁻ + H₂O.
- **Por qué pasa:** Ya no queda H₂C₄H₄O₄: el único que todavía tiene un H que dar es el HC₄H₄O₄⁻, así que el OH⁻ (fuerte, →) se lo quita a él. Solo hay 5 OH⁻ para 10 de HC₄H₄O₄⁻: la mitad.
- **Qué hay exactamente en el vaso ahora:** 5 mmol de HC₄H₄O₄⁻ + 5 mmol de C₄H₄O₄²⁻ + 15 de Na⁺ (espectador: no reacciona con nada y no cuenta para el pH), en 175 mL. H₂C₄H₄O₄: 0. OH⁻: 0.
- **Qué decide el pH:** Tengo a la vez el ácido y su pareja (la base): eso es un **tampón**. El pH sale con Henderson-Hasselbalch, pH = pKa + log(base/ácido): ahora con la 2.ª pareja: pH = pKa2 + log(5/5) = 5,6 + 0 = **5,6**.

</div>

75 mL · 0,200 M = **15 mmol de OH⁻**. Los primeros 10 ya se gastaron en los 1.os H (punto ③); quedan **5** para los 2.os:

| | HC₄H₄O₄⁻ | OH⁻ | C₄H₄O₄²⁻ |
|---|---|---|---|
| Antes (mmol) | 10 | 5 | 0 |
| Reacciona | −5 | −5 | +5 |
| **Después** | **5** | **0** | **5** |

Mitad y mitad de la pareja del 2.º H:

$$\text{pH} = 5{,}6 + \log\dfrac{5}{5} = 5{,}6 + 0 = 5{,}6$$

#### 🧪 Punto ⑤ · V = 100 mL

[[IMG img/t10_P10-56_L6.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 100 mL · 0,2 M = **20 mmol de OH⁻**: dos por cada ácido (tiene dos H). Es la **2.ª equivalencia**.
- **Qué hay exactamente en el vaso ahora:** **solo C₄H₄O₄²⁻**: 10 mmol, con 20 de Na⁺ (espectador: no reacciona con nada y no cuenta para el pH), en 200 mL. Ni H₂C₄H₄O₄, ni HC₄H₄O₄⁻, ni OH⁻ sobrante.
- **La reacción que queda:** C₄H₄O₄²⁻ + H₂O ⇌ HC₄H₄O₄⁻ + OH⁻.
- **Por qué esta:** El C₄H₄O₄²⁻ es el ácido que ha perdido sus dos H y quiere recuperar uno. Ya no queda ningún ácido en el vaso, así que se lo quita al agua. Es una base **débil**: solo un poquito (**⇌**).
- **Qué decide el pH:** el OH⁻ que fabrica esa reacción, con Kb = Kw/Ka2 → **pH 9,15** (básico: solo queda base).

</div>

100 mL · 0,200 M = **20 mmol de OH⁻**: 10 para los 1.os H y 10 para los 2.os. Queda **solo C₄H₄O₄²⁻**: 10 mmol en 100 + 100 = **200 mL** → c = 10/200 = **0,0500 M**.

Es la base de la pareja del 2.º H → **base débil**, con Kb = Kw / Ka2:
1. Ka2 = 10⁻⁵·⁶ = 2,51·10⁻⁶.
2. Kb = 10⁻¹⁴ / 2,51·10⁻⁶ = **3,98·10⁻⁹**.

**Reacción** C₄H₄O₄²⁻ + H₂O ⇌ HC₄H₄O₄⁻ + OH⁻

| | C₄H₄O₄²⁻ | HC₄H₄O₄⁻ | OH⁻ |
|---|---|---|---|
| Inicio (M) | 0,0500 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,0500 − x** | **x** | **x** |

$$K_b = \dfrac{[\text{HC}_{4}\text{H}_{4}\text{O}_{4}^{-}]\cdot[\text{OH}^{-}]}{[\text{C}_{4}\text{H}_{4}\text{O}_{4}^{2-}]} = \dfrac{x\cdot x}{0{,}0500 - x}$$

**¿Puedo quitar la x?** 100·Kb = 3,98·10⁻⁷, muchísimo menor que 0,0500 → **sí**.
1. x² = 3,98·10⁻⁹ · 0,0500 = **1,99·10⁻¹⁰**.
2. x = √(1,99·10⁻¹⁰) = **1,41·10⁻⁵ M** = [OH⁻].
3. ¡Es OH⁻! pOH = −log(1,41·10⁻⁵) = **4,85**.
4. pH = 14 − 4,85 = **9,15**.

$$[\text{OH}^-] = \sqrt{3{,}98\cdot10^{-9}\cdot0{,}0500} = 1{,}41\cdot10^{-5}\ \text{M} \Rightarrow \text{pOH} = 4{,}85 \quad \text{pH} = 9{,}15$$

**¿Tiene sentido?** Comparado con el P10-52 (9,24), aquí sale algo menos porque la base está más diluida (0,0500 M frente a 0,0769 M) ✔.

**Resultado:** ① 0 mL → **2,6** · ② 25 mL → **4,2** · ③ 50 mL → **4,9** · ④ 75 mL → **5,6** · ⑤ 100 mL → **9,15** (el profesor: 2,5 · 4,2 · 4,9 · 5,6 · 9,1; las diferencias son de redondeo).

**Lo que tienes que llevarte:**
- El mismo esquema que el P10-52: **apréndete la tabla de los cinco puntos**.

##### P10-57 · Primera convocatoria, 20 de enero de 2022 (ej. 4) · Los 5 puntos del ácido oxálico con NaOH 0,1500 M

[[SOL 149:68-232]]

[[IMG img/t10_P10-57.svg 100%]]

### Los detalles del enunciado

- **«Se quiere dibujar la curva de valoración de 100,0 mL de una disolución de ácido oxálico 0,1000 M»**: en el **matraz**. El ácido oxálico es **HOOC–COOH**: dos –COOH → **diprótico**, **H₂C₂O₄**. mmol = 100,0 · 0,1000 = **10 mmol**.
- **«con una disolución de NaOH 0,1500 M»**: en la **bureta**, la base fuerte (cada OH⁻ quita un H, del todo).
- **«Calcula el pH y el volumen añadido de base en los cinco puntos más importantes»**: los cinco de un diprótico (diap. 37-38). El profesor los llama: disolución de partida, disolución reguladora 1, punto de equivalencia 1, disolución reguladora 2 y punto de equivalencia 2.
- **«pKa1 = 1,25; pKa2 = 4,27»**: ¡ojo al pKa1! 1,25 es **muy bajo**: Ka1 = 10⁻¹·²⁵ = **0,0562**. Es un ácido débil «casi fuerte»: su 1.er H se va con muchísima facilidad. Esto va a cambiar el punto ①.

**Datos:** 10 mmol de H₂C₂O₄ en 100,0 mL · pKa1 1,25 · pKa2 4,27 · NaOH 0,1500 M. **Me piden:** V y pH de los cinco puntos.

**Antes de nada: ¿cuándo se acaba cada H?**

**Reacción** (1.er H) H₂C₂O₄ + OH⁻ → HC₂O₄⁻ + H₂O

**Reacción** (2.º H) HC₂O₄⁻ + OH⁻ → C₂O₄²⁻ + H₂O

1. 1.er H: 10 mmol / 0,1500 M = **66,7 mL** (1.ª equivalencia).
2. 2.º H: otros 66,7 → **133,3 mL** (2.ª equivalencia).
3. Las mitades: 66,7/2 = **33,3 mL** y 66,7 + 33,3 = **100,0 mL**.

| Punto | V (mL) | mmol OH⁻ | Qué hay en el matraz | Cómo saco el pH |
|---|---|---|---|---|
| **①** partida | 0 | 0 | solo H₂C₂O₄ | ácido débil (¡2.º grado!) |
| **②** reguladora 1 | 33,3 | 5 | 5 H₂C₂O₄ + 5 HC₂O₄⁻ | mitad y mitad: pKa1 |
| **③** equivalencia 1 | 66,7 | 10 | 10 HC₂O₄⁻ | anfótero: media de los pKa |
| **④** reguladora 2 | 100,0 | 15 | 5 HC₂O₄⁻ + 5 C₂O₄²⁻ | mitad y mitad: pKa2 |
| **⑤** equivalencia 2 | 133,3 | 20 | 10 C₂O₄²⁻ | base débil (Kb = Kw/Ka2) |

**Lo que vamos a hacer:** ① tabla con x y la ecuación de 2.º grado; ② y ④ tabla de mmol + H-H; ③ la media; ⑤ Kb y tabla con x.

[[PLAN
10 mmol --[÷ 0,1500 M]--> V_eq1 = 66,7 mL · V_eq2 = 133,3 mL
① 0,1000 M, Ka1 = 0,0562 --[no quito la x → 2.º grado]--> !① 1,28
② 33,3 mL · ④ 100,0 mL --[mitad y mitad]--> !② 1,25 · ④ 4,27
③ 66,7 mL anfótero --[(1,25 + 4,27)/2]--> !③ 2,76
⑤ 10 mmol C₂O₄²⁻ en 233,3 mL --[Kb = Kw/Ka2 · √(Kb·c)]--> !⑤ 8,45
]]

#### 🧪 Paso 0 · El montaje

[[IMG img/t10_P10-57_L1.svg 100%]]

#### 🧪 Punto ① · V = 0: la disolución de partida

[[IMG img/t10_P10-57_L2.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** nada todavía.
- **Qué hay en el vaso:** 10 mmol de H₂C₂O₄ (ácido oxálico) en 100,0 mL. Nada más. Tiene dos H; el 1.º se suelta **muy** fácil (pKa1 1,25).
- **La reacción:** H₂C₂O₄ + H₂O ⇌ HC₂O₄⁻ + H₃O⁺.
- **Por qué esta y no otra:** En el vaso no hay ninguna base que le quite el H al H₂C₂O₄: lo único que tiene cerca es el agua. Como es un ácido **débil**, solo unos pocos sueltan el H y casi todos se quedan como estaban: por eso **⇌** (va y vuelve), no →. ¡Ojo! Este es casi fuerte: aquí se rompe **casi la mitad**, y por eso la tabla con x se resuelve con la ecuación de 2.º grado (no se puede quitar la x).
- **Qué decide el pH:** el poquito de H₃O⁺ que fabrica esa reacción (tabla con x y la Ka) → **pH 1,28** (ácido, claro: solo hay ácido).

</div>

Como el profesor (10.1 y 10.3): reacción, tabla y K.

**Reacción** H₂C₂O₄ + H₂O ⇌ HC₂O₄⁻ + H₃O⁺

| | H₂C₂O₄ | HC₂O₄⁻ | H₃O⁺ |
|---|---|---|---|
| Inicio (M) | 0,1000 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,1000 − x** | **x** | **x** |

$$K_{a1} = \dfrac{[\text{HC}_{2}\text{O}_{4}^{-}]\cdot[\text{H}_{3}\text{O}^{+}]}{[\text{H}_{2}\text{C}_{2}\text{O}_{4}]} = \dfrac{x\cdot x}{0{,}1000 - x} = 0{,}0562$$

**¿Puedo quitar la x?** La regla: c > 100·Ka1. 100·Ka1 = 5,62, y c = 0,1000 es **muchísimo menor** → **NO**. Se rompe tanto que la x no es pequeña: hay que resolver la ecuación entera. Paso a paso:
1. Paso el (0,1000 − x) multiplicando: x² = 0,0562 · (0,1000 − x).
2. Reparto: x² = 0,00562 − 0,0562·x.
3. Todo a la izquierda: **x² + 0,0562·x − 0,00562 = 0** (a = 1, b = 0,0562, número suelto = −0,00562).
4. Fórmula: x = [−b + √(b² − 4·a·(número suelto))] / 2a (con el +: con el − saldría negativa).
5. Dentro de la raíz: b² = 0,00316; −4·1·(−0,00562) = 0,02249; suma = **0,02565** → raíz = **0,1602**.
6. x = (−0,0562 + 0,1602) / 2 = 0,1040 / 2 = **0,0520 M** = [H₃O⁺].
7. pH = −log(0,0520) = **1,28**.

$$x = \dfrac{-0{,}0562 + \sqrt{0{,}0562^2 + 4\cdot0{,}00562}}{2} = 0{,}0520\ \text{M} \Rightarrow \text{pH} = 1{,}28$$

**Compruebo:** x = 0,0520 de 0,1000 → se rompe un **52 %**. Por eso no se podía quitar ✔. (Si la hubiera quitado: x = √(0,0562 · 0,1) = 0,075 → pH 1,12. ¡Mal!)

#### 🧪 Punto ② · V = 33,3 mL: reguladora 1

[[IMG img/t10_P10-57_L3.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 33,3 mL · 0,1500 M = **5 mmol de OH⁻** (y 5 de Na⁺), la mitad de los 10 mmol de ácido.
- **La reacción:** H₂C₂O₄ + OH⁻ → HC₂O₄⁻ + H₂O.
- **Por qué pasa:** El OH⁻ es una base **fuerte**: en cuanto cae al vaso le arranca el H al H₂C₂O₄ que tiene delante y ya no se lo devuelve. Por eso la flecha es **→** (va hasta el final): cada OH⁻ que cae se come un H₂C₂O₄, hasta que se acaba uno de los dos. Va a por el 1.er H. Hay 10 de ácido y 5 de OH⁻: se acaba el OH⁻ y solo la mitad pierde su H.
- **Qué hay exactamente en el vaso ahora:** 5 mmol de H₂C₂O₄ + 5 mmol de HC₂O₄⁻ + 5 de Na⁺ (espectador: no reacciona con nada y no cuenta para el pH), en 133,3 mL. OH⁻: 0.
- **Qué decide el pH:** Tengo a la vez el ácido y su pareja (la base): eso es un **tampón**. El pH sale con Henderson-Hasselbalch, pH = pKa + log(base/ácido): pH = 1,25 + log(5/5) = **1,25**, como lo hace el profesor. ⚠️ Con un ácido tan fuerte H-H se queda corto (el de verdad es 1,72), pero en el examen se hace así.

</div>

33,3 mL · 0,1500 M = **5 mmol de OH⁻**:

| | H₂C₂O₄ | OH⁻ | HC₂O₄⁻ |
|---|---|---|---|
| Antes (mmol) | 10 | 5 | 0 |
| Reacciona | −5 | −5 | +5 |
| **Después** | **5** | **0** | **5** |

Mitad y mitad → H-H:

$$\text{pH} = 1{,}25 + \log\dfrac{5}{5} = 1{,}25 + 0 = 1{,}25$$

⚠️ **¡Fíjate!** Este pH (1,25) sale **más bajo que el del punto ①** (1,28), y eso es imposible: he echado base, el pH tiene que **subir**. ¿Qué pasa? Con un pKa1 tan bajo, el H₂C₂O₄ que queda **sigue rompiéndose mucho por su cuenta** (como en el punto ①), y ya no son «5 y 5»: hay bastante más HC₂O₄⁻ y H₃O⁺. H-H supone que nada se rompe, y aquí falla. La cuenta exacta (el punto rojo de la curva) da **1,72**. El profesor pone 1,25: en el examen da ese valor, pero ya sabes por qué no es exacto.

#### 🧪 Punto ③ · V = 66,7 mL: equivalencia 1

[[IMG img/t10_P10-57_L4.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 66,7 mL · 0,1500 M = **10 mmol de OH⁻**: uno por cada ácido. **1.ª equivalencia**.
- **Qué hay exactamente en el vaso ahora:** **solo HC₂O₄⁻**: 10 mmol, con 10 de Na⁺ (espectador: no reacciona con nada y no cuenta para el pH), en 166,7 mL. H₂C₂O₄: 0. OH⁻: 0. C₂O₄²⁻: 0.
- **La reacción que queda:** 2 HC₂O₄⁻ ⇌ H₂C₂O₄ + C₂O₄²⁻.
- **Por qué esta:** El HC₂O₄⁻ es **anfótero** (puede dar su H y puede coger otro). Solo hay HC₂O₄⁻, así que se lo pasan entre ellos: uno lo da y otro lo coge. Muy poquito → **⇌**.
- **Qué decide el pH:** el atajo del anfótero: pH = (pKa1 + pKa2)/2 = (1,25 + 4,27)/2 = **2,76**.

</div>

66,7 mL · 0,1500 M = **10 mmol de OH⁻**: todos los 1.os H:

| | H₂C₂O₄ | OH⁻ | HC₂O₄⁻ |
|---|---|---|---|
| Antes (mmol) | 10 | 10 | 0 |
| Reacciona | −10 | −10 | +10 |
| **Después** | **0** | **0** | **10** |

Solo HC₂O₄⁻ → **anfótero** (puede dar su H y puede coger uno). Unos dan, otros cogen, se compensan:

$$\text{pH} = \dfrac{\text{p}K_{a1} + \text{p}K_{a2}}{2} = \dfrac{1{,}25 + 4{,}27}{2} = 2{,}76$$

(🔎 El método completo del profesor del Ejercicio 10.5, de donde sale esta media, lo tienes paso a paso en el punto ③ del P10-52. ⚠️ Aquí, por el mismo motivo que en ②, el valor exacto es algo más alto: 2,9.)

#### 🧪 Punto ④ · V = 100,0 mL: reguladora 2

[[IMG img/t10_P10-57_L5.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 100,0 mL · 0,1500 M = **15 mmol de OH⁻**: 10 se gastaron en el 1.er H de todos y los otros **5** van a por el 2.º H.
- **La reacción:** HC₂O₄⁻ + OH⁻ → C₂O₄²⁻ + H₂O.
- **Por qué pasa:** Ya no queda H₂C₂O₄: el único con un H que dar es el HC₂O₄⁻, y el OH⁻ (fuerte, →) se lo quita. 5 de OH⁻ para 10 de HC₂O₄⁻: la mitad.
- **Qué hay exactamente en el vaso ahora:** 5 mmol de HC₂O₄⁻ + 5 mmol de C₂O₄²⁻ + 15 de Na⁺ (espectador: no reacciona con nada y no cuenta para el pH), en 200,0 mL.
- **Qué decide el pH:** Tengo a la vez el ácido y su pareja (la base): eso es un **tampón**. El pH sale con Henderson-Hasselbalch, pH = pKa + log(base/ácido): pH = 4,27 + log(5/5) = **4,27** (el pKa2).

</div>

100,0 mL · 0,1500 M = **15 mmol de OH⁻**: 10 ya se gastaron en los 1.os H; quedan **5** para los 2.os:

| | HC₂O₄⁻ | OH⁻ | C₂O₄²⁻ |
|---|---|---|---|
| Antes (mmol) | 10 | 5 | 0 |
| Reacciona | −5 | −5 | +5 |
| **Después** | **5** | **0** | **5** |

$$\text{pH} = 4{,}27 + \log\dfrac{5}{5} = 4{,}27 + 0 = 4{,}27$$

Aquí H-H sí funciona bien (la curva exacta da 4,27 ✔): el pKa2 no es tan bajo.

#### 🧪 Punto ⑤ · V = 133,3 mL: equivalencia 2

[[IMG img/t10_P10-57_L6.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 133,3 mL · 0,1500 M = **20 mmol de OH⁻**: dos por cada ácido. **2.ª equivalencia**.
- **Qué hay exactamente en el vaso ahora:** **solo C₂O₄²⁻**: 10 mmol, con 20 de Na⁺ (espectador: no reacciona con nada y no cuenta para el pH), en 233,3 mL (0,0429 M).
- **La reacción que queda:** C₂O₄²⁻ + H₂O ⇌ HC₂O₄⁻ + OH⁻.
- **Por qué esta:** El C₂O₄²⁻ ha perdido sus dos H y quiere recuperar uno. No queda ningún ácido, así que se lo quita al agua. Base **débil** → poquito (**⇌**).
- **Qué decide el pH:** el OH⁻ que fabrica, con Kb = Kw/Ka2 → **pH 8,45** (básico).

</div>

20 mmol de OH⁻: los dos H de todos. Queda **solo C₂O₄²⁻**: 10 mmol en 100,0 + 133,3 = **233,3 mL** → c = 10/233,3 = **0,0429 M**.

Base débil de la pareja del 2.º H → Kb = Kw / Ka2:
1. Ka2 = 10⁻⁴·²⁷ = 5,37·10⁻⁵.
2. Kb = 10⁻¹⁴ / 5,37·10⁻⁵ = **1,86·10⁻¹⁰**.

**Reacción** C₂O₄²⁻ + H₂O ⇌ HC₂O₄⁻ + OH⁻

| | C₂O₄²⁻ | HC₂O₄⁻ | OH⁻ |
|---|---|---|---|
| Inicio (M) | 0,0429 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,0429 − x** | **x** | **x** |

$$K_b = \dfrac{[\text{HC}_{2}\text{O}_{4}^{-}]\cdot[\text{OH}^{-}]}{[\text{C}_{2}\text{O}_{4}^{2-}]} = \dfrac{x\cdot x}{0{,}0429 - x}$$

**¿Puedo quitar la x?** 100·Kb = 1,86·10⁻⁸, muchísimo menor que 0,0429 → **sí**.
1. x² = 1,86·10⁻¹⁰ · 0,0429 = **7,98·10⁻¹²**.
2. x = √(7,98·10⁻¹²) = **2,82·10⁻⁶ M** = [OH⁻].
3. pOH = −log(2,82·10⁻⁶) = **5,55**.
4. pH = 14 − 5,55 = **8,45**.

$$[\text{OH}^-] = \sqrt{1{,}86\cdot10^{-10}\cdot0{,}0429} = 2{,}82\cdot10^{-6}\ \text{M} \Rightarrow \text{pOH} = 5{,}55 \quad \text{pH} = 8{,}45$$

**¿Tiene sentido?** Al final queda una base → pH por encima de 7 ✔.

**Resultado:** ① 0 mL → **1,28** · ② 33,3 mL → **1,25** · ③ 66,7 mL → **2,76** · ④ 100,0 mL → **4,27** · ⑤ 133,3 mL → **8,45** (igual que el profesor ✔; ⚠️ en ② el valor real es 1,72).

**Lo que tienes que llevarte:**
- **pKa1 muy bajo → 2.º grado en el inicio.**
- Si un pH «de H-H» sale **al revés** de lo que tiene que pasar (bajar echando base), sospecha: el ácido es casi fuerte y H-H falla.

##### P10-58 · 3ª convocatoria, 1 de diciembre de 2021 (ej. 3) y 3ª convocatoria, 21 de noviembre de 2022 · Trietilamina con HCl 0,200 M

[[SOL 139:336-443]]

[[IMG img/t10_P10-58.svg 100%]]

### Los detalles del enunciado

- **«Calcula los tres puntos más importantes de la curva de valoración»**: con algo que solo tiene **un** H que coger o dar, los puntos importantes son **tres**: el inicio, la mitad (disolución reguladora) y la equivalencia.
- **«de 50,0 mL de una disolución de trietilamina 0,120 M»**: en el **matraz**. La trietilamina es **(CH₃CH₂)₃N**: un N con tres trozos CH₃CH₂– pegados. Como el NH₃, ese N **coge un H⁺** → es una **base débil**. Al cogerlo se convierte en **(CH₃CH₂)₃NH⁺** (su ácido conjugado). mmol = 50,0 · 0,120 = **6 mmol**.
- **«(pKb = 3,22)»**: Kb = 10⁻³·²² = **6,03·10⁻⁴**. Para H-H necesito el pKa de la pareja: pKa = 14 − 3,22 = **10,78**.
- **«con HCl 0,200 M»**: en la **bureta**, ácido fuerte. Cada H₃O⁺ le pone un H a una (CH₃CH₂)₃N, del todo. El pH **baja**: es la curva «al revés» (Paso 4 de la teoría de este tipo).

**Datos:** 6 mmol de (CH₃CH₂)₃N en 50,0 mL · pKb 3,22 (pKa 10,78) · HCl 0,200 M. **Me piden:** V y pH de los tres puntos.

**Antes de nada: ¿cuándo se acaba la base?**

**Reacción** (CH₃CH₂)₃N + H₃O⁺ → (CH₃CH₂)₃NH⁺ + H₂O

1. Equivalencia: 6 mmol / 0,200 M = **30,0 mL**.
2. La mitad: **15,0 mL**.

| Punto | V (mL) | mmol H₃O⁺ | Qué hay en el matraz | Cómo saco el pH |
|---|---|---|---|---|
| **① inicio** | 0 | 0 | solo (CH₃CH₂)₃N | base débil sola (Kb) |
| **② reguladora** | 15,0 | 3 | 3 base + 3 ácido | mitad y mitad: pH = pKa |
| **③ equivalencia** | 30,0 | 6 | solo (CH₃CH₂)₃NH⁺ | ácido débil solo (Ka) |

**Lo que vamos a hacer:** ① tabla con x y Kb (2.º grado); ② tabla de mmol + H-H; ③ tabla de mmol, concentración y tabla con x con la Ka.

[[PLAN
6 mmol --[÷ 0,200 M]--> V_eq = 30,0 mL · mitad 15,0 mL
① (CH₃CH₂)₃N 0,120 M --[Kb · 2.º grado]--> [OH⁻] = 8,21·10⁻³ --[pOH → 14 − pOH]--> !① 11,91
② 3 base + 3 ácido --[log 1 = 0]--> !② 10,78
③ 6 mmol (CH₃CH₂)₃NH⁺ en 80 mL --[Ka = 10^−10,78 · √(Ka·c)]--> !③ 5,95
]]

#### 🧪 Paso 0 · El montaje

[[IMG img/t10_P10-58_L1.svg 100%]]

#### 🧪 Punto ① · V = 0: la trietilamina sola

[[IMG img/t10_P10-58_L2.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** nada todavía.
- **Qué hay en el vaso:** 6 mmol de (CH₃CH₂)₃N (trietilamina) en 50,0 mL (0,120 M). Nada más.
- **La reacción:** (CH₃CH₂)₃N + H₂O ⇌ (CH₃CH₂)₃NH⁺ + OH⁻.
- **Por qué esta y no otra:** En el vaso no hay ningún ácido que le dé un H al (CH₃CH₂)₃N: lo único que tiene cerca es el agua, y se lo quita a ella. Como es una base **débil**, solo unos pocos lo consiguen y casi todos se quedan como estaban: por eso **⇌** (va y vuelve), no →.
- **Qué decide el pH:** el poquito de OH⁻ que fabrica esa reacción (tabla con x y la Kb) → **pH 11,91** (básico: solo hay base).

</div>

Base débil sola: unas pocas moléculas le quitan un H al agua y sueltan OH⁻. Como el profesor (10.3):

**Reacción** (CH₃CH₂)₃N + H₂O ⇌ (CH₃CH₂)₃NH⁺ + OH⁻

| | (CH₃CH₂)₃N | (CH₃CH₂)₃NH⁺ | OH⁻ |
|---|---|---|---|
| Inicio (M) | 0,120 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,120 − x** | **x** | **x** |

$$K_b = \dfrac{[\text{(CH}_{3}\text{CH}_{2}\text{)}_{3}\text{NH}^{+}]\cdot[\text{OH}^{-}]}{[\text{(CH}_{3}\text{CH}_{2}\text{)}_{3}\text{N}]} = \dfrac{x\cdot x}{0{,}120 - x} = 6{,}03\cdot10^{-4}$$

**¿Puedo quitar la x?** 100·Kb = 0,0603 y c = 0,120: solo es el doble, la regla se cumple **por muy poco**. Es una base débil «bastante fuerte» y el profesor resuelve la ecuación entera. Paso a paso:
1. Paso el (0,120 − x) multiplicando: x² = 6,03·10⁻⁴ · (0,120 − x).
2. Reparto: x² = 7,24·10⁻⁵ − 6,03·10⁻⁴·x.
3. Todo a la izquierda: **x² + 6,03·10⁻⁴·x − 7,24·10⁻⁵ = 0** (a = 1, b = 6,03·10⁻⁴, número suelto = −7,24·10⁻⁵).
4. Fórmula: x = [−b + √(b² − 4·a·(número suelto))] / 2a.
5. Dentro de la raíz: b² = 3,6·10⁻⁷; −4·1·(−7,24·10⁻⁵) = 2,894·10⁻⁴; suma = **2,898·10⁻⁴** → raíz = **0,01702**.
6. x = (−0,000603 + 0,01702) / 2 = 0,01642 / 2 = **8,21·10⁻³ M** = [OH⁻].
7. ¡Es OH⁻! pOH = −log(8,21·10⁻³) = **2,09** → pH = 14 − 2,09 = **11,91**.

$$[\text{OH}^-] = \dfrac{-6{,}03\cdot10^{-4} + \sqrt{(6{,}03\cdot10^{-4})^2 + 4\cdot7{,}24\cdot10^{-5}}}{2} = 8{,}21\cdot10^{-3}\ \text{M} \Rightarrow \text{pOH} = 2{,}09 \quad \text{pH} = 11{,}91$$

(Quitando la x saldría 11,93: casi igual.)

#### 🧪 Punto ② · V = 15,0 mL: la disolución reguladora

[[IMG img/t10_P10-58_L3.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 15,0 mL · 0,200 M = **3 mmol de H₃O⁺** (y 3 de Cl⁻), la mitad de la base.
- **La reacción:** (CH₃CH₂)₃N + H₃O⁺ → (CH₃CH₂)₃NH⁺ + H₂O.
- **Por qué pasa:** El HCl es un ácido **fuerte**: en el agua está todo roto en H₃O⁺ y Cl⁻. Cada H₃O⁺ que cae le pasa su H a un (CH₃CH₂)₃N y lo convierte en (CH₃CH₂)₃NH⁺, hasta el final (**→**), hasta que se acaba uno de los dos. Hay 6 de base y 3 de H₃O⁺: se acaba el H₃O⁺.
- **Qué hay exactamente en el vaso ahora:** 3 mmol de (CH₃CH₂)₃N + 3 mmol de (CH₃CH₂)₃NH⁺ + 3 de Cl⁻ (espectador: no reacciona con nada y no cuenta para el pH), en 65,0 mL. H₃O⁺: 0.
- **Qué decide el pH:** Tengo a la vez el ácido y su pareja (la base): eso es un **tampón**. El pH sale con Henderson-Hasselbalch, pH = pKa + log(base/ácido): pH = 10,78 + log(3/3) = **10,78** (justo el pKa).

</div>

15,0 mL · 0,200 M = **3 mmol de H₃O⁺**:

| | (CH₃CH₂)₃N | H₃O⁺ | (CH₃CH₂)₃NH⁺ |
|---|---|---|---|
| Antes (mmol) | 6 | 3 | 0 |
| Reacciona | −3 | −3 | +3 |
| **Después** | **3** | **0** | **3** |

Base (3) y su ácido (3), mitad y mitad → H-H:

$$\text{pH} = 10{,}78 + \log\dfrac{3}{3} = 10{,}78 + 0 = 10{,}78$$

Ojo: aquí va el **pKa** (10,78), no el pKb. H-H siempre con el pKa de la pareja.

#### 🧪 Punto ③ · V = 30,0 mL: la equivalencia

[[IMG img/t10_P10-58_L4.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 30,0 mL · 0,200 M = **6 mmol de H₃O⁺**: uno por cada base. **Equivalencia**.
- **Qué hay exactamente en el vaso ahora:** **solo (CH₃CH₂)₃NH⁺**: 6 mmol, con 6 de Cl⁻ (espectador: no reacciona con nada y no cuenta para el pH), en 80,0 mL (0,075 M). (CH₃CH₂)₃N: 0. H₃O⁺ del HCl: 0.
- **La reacción que queda:** (CH₃CH₂)₃NH⁺ + H₂O ⇌ (CH₃CH₂)₃N + H₃O⁺.
- **Por qué esta:** El (CH₃CH₂)₃NH⁺ es la base con un H de más: puede soltarlo. No queda ninguna base en el vaso, así que se lo da al agua. Ácido **débil** → poquito (**⇌**).
- **Qué decide el pH:** el H₃O⁺ que fabrica, con Ka = Kw/Kb → **pH 5,95** (ácido: base débil + ácido fuerte da equivalencia ácida).

</div>

30,0 mL · 0,200 M = **6 mmol de H₃O⁺**:

| | (CH₃CH₂)₃N | H₃O⁺ | (CH₃CH₂)₃NH⁺ |
|---|---|---|---|
| Antes (mmol) | 6 | 6 | 0 |
| Reacciona | −6 | −6 | +6 |
| **Después** | **0** | **0** | **6** |

Solo queda **(CH₃CH₂)₃NH⁺**, el ácido de la pareja → **ácido débil**: da un poco su H al agua. 6 mmol en 50,0 + 30,0 = **80 mL** → c = 6/80 = **0,075 M**. Ka = 10⁻¹⁰·⁷⁸ = **1,66·10⁻¹¹**.

**Reacción** (CH₃CH₂)₃NH⁺ + H₂O ⇌ (CH₃CH₂)₃N + H₃O⁺

| | (CH₃CH₂)₃NH⁺ | (CH₃CH₂)₃N | H₃O⁺ |
|---|---|---|---|
| Inicio (M) | 0,075 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,075 − x** | **x** | **x** |

$$K_a = \dfrac{[\text{(CH}_{3}\text{CH}_{2}\text{)}_{3}\text{N}]\cdot[\text{H}_{3}\text{O}^{+}]}{[\text{(CH}_{3}\text{CH}_{2}\text{)}_{3}\text{NH}^{+}]} = \dfrac{x\cdot x}{0{,}075 - x}$$

**¿Puedo quitar la x?** 100·Ka = 1,66·10⁻⁹, muchísimo menor que 0,075 → **sí**.
1. x² = 1,66·10⁻¹¹ · 0,075 = **1,25·10⁻¹²**.
2. x = √(1,25·10⁻¹²) = **1,12·10⁻⁶ M** = [H₃O⁺].
3. pH = −log(1,12·10⁻⁶) = **5,95**.

$$x = \sqrt{1{,}66\cdot10^{-11}\cdot0{,}075} = 1{,}12\cdot10^{-6}\ \text{M} \Rightarrow \text{pH} = 5{,}95$$

**¿Tiene sentido?** Al valorar una **base** débil con un ácido fuerte, en la equivalencia queda su **ácido** → pH **por debajo de 7** ✔.

**Resultado:** ① 0 mL → **11,91** · ② 15,0 mL → **10,78** · ③ 30,0 mL → **5,95** (igual que el profesor ✔).

**Lo que tienes que llevarte:**
- **Base débil valorada con HCl: la equivalencia es ácida.**
- Valorar una **base**: en la mitad pH = **pKa** (no pKb); en la equivalencia queda su **ácido** → Ka y pH < 7.

##### P10-59 · Primera convocatoria, 5 de febrero de 2021 (ej. 4) · Ácido acético añadido sobre NaOH

[[SOL 133:425-510]]

[[IMG img/t10_P10-59.svg 100%]]

### Los detalles del enunciado

- **«Se va añadiendo poco a poco una disolución de ácido acético 0,1220 M»**: lo que va en la **bureta** es el **ácido débil**, CH₃COOH (el del vinagre).
- **«sobre 25,00 mL de NaOH 0,110 M»**: en el **matraz** está la **base fuerte**, rota entera (NaOH → Na⁺ + OH⁻): mmol = 25,00 · 0,110 = **2,75 mmol de OH⁻**. El Na⁺ solo mira.
- **¡Al revés de lo normal!** (como el P10-54): lo fuerte en el matraz, lo débil en la bureta. Se hace igual: tabla de mmol y mirar qué queda.
- **«Calcula el pH de la disolución resultante: a) en el punto de equivalencia»**: cuando lo echado de CH₃COOH es justo lo que había de OH⁻.
- **«b) cuando se han añadido 30,0 mL»**: 30,0 · 0,1220 = **3,66 mmol de CH₃COOH**.
- **«pKa = 4,74»**: el del acético. Ka = 10⁻⁴·⁷⁴ = 1,82·10⁻⁵.

**Datos:** 2,75 mmol OH⁻ en 25,00 mL · CH₃COOH 0,1220 M · pKa 4,74. **Me piden:** pH en la equivalencia y a 30,0 mL.

**Antes de nada: ¿qué pasa cuando cae el CH₃COOH?** En el matraz hay OH⁻ (fuerte): le quita el H a cada CH₃COOH que cae, **del todo**:

**Reacción** CH₃COOH + OH⁻ → CH₃COO⁻ + H₂O

¿Cuándo se acaba el OH⁻? Con 2,75 mmol de CH₃COOH → V = 2,75 / 0,1220 = **22,54 mL** (la equivalencia).

| Apartado | V (mL) | mmol CH₃COOH | Qué queda en el matraz | Cómo saco el pH |
|---|---|---|---|---|
| **a** | 22,54 | 2,75 | solo CH₃COO⁻ | base débil sola (Kb = Kw/Ka) |
| **b** | 30,0 | 3,66 | CH₃COO⁻ + sobra CH₃COOH | tampón: H-H |

**Lo que vamos a hacer:** a) el volumen (①), la tabla (②), la concentración y la base débil (③); b) la tabla (④) y H-H (⑤).

[[PLAN
a) 2,75 mmol OH⁻ --[① ÷ 0,1220 M]--> 22,54 mL --[② tabla]--> 2,75 CH₃COO⁻ en 47,54 mL --[③ Kb = Kw/Ka · √(Kb·c)]--> !8,75
b) 3,66 CH₃COOH + 2,75 OH⁻ --[④ tabla]--> 2,75 CH₃COO⁻ · 0,91 CH₃COOH --[⑤ H-H]--> !5,22
]]

#### 🧪 Paso 0 · El montaje al revés

[[IMG img/t10_P10-59_L1.svg 100%]]

#### 🧪 Apartado a · La equivalencia

[[IMG img/t10_P10-59_L2.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 22,54 mL · 0,1220 M = **2,75 mmol de CH₃COOH**. Ojo: aquí en el vaso está el **NaOH** (2,75 mmol de OH⁻) y lo que echo es el ácido débil. Uno por cada OH⁻: **equivalencia**.
- **Qué hay exactamente en el vaso ahora:** **solo CH₃COO⁻**: 2,75 mmol, con 2,75 de Na⁺ (espectador: no reacciona con nada y no cuenta para el pH), en 47,54 mL (0,0578 M). OH⁻: 0. CH₃COOH: 0.
- **La reacción que queda:** CH₃COO⁻ + H₂O ⇌ CH₃COOH + OH⁻.
- **Por qué esta:** Cada CH₃COOH que cayó perdió su H con el OH⁻ (fuerte, →: CH₃COOH + OH⁻ → CH₃COO⁻ + H₂O). Ahora solo queda CH₃COO⁻, que quiere recuperar el H; no hay ácido, así que se lo quita al agua. Base **débil** → poquito (**⇌**).
- **Qué decide el pH:** el OH⁻ que fabrica, con Kb = Kw/Ka → **pH 8,75** (básico).

</div>

**① El volumen:** V = 2,75 mmol / 0,1220 M = **22,54 mL**.

**② La tabla:**

| | CH₃COOH | OH⁻ | CH₃COO⁻ |
|---|---|---|---|
| Antes (mmol) | 2,75 | 2,75 | 0 |
| Reacciona | −2,75 | −2,75 | +2,75 |
| **Después** | **0** | **0** | **2,75** |

**③ Solo queda CH₃COO⁻**, la base de la pareja → **base débil**: coge un poco de H del agua y suelta OH⁻.
1. Volumen: 25,00 + 22,54 = **47,54 mL** → c = 2,75 / 47,54 = **0,0578 M**.
2. Kb = Kw / Ka = 10⁻¹⁴ / 1,82·10⁻⁵ = **5,50·10⁻¹⁰**.

**Reacción** CH₃COO⁻ + H₂O ⇌ CH₃COOH + OH⁻

| | CH₃COO⁻ | CH₃COOH | OH⁻ |
|---|---|---|---|
| Inicio (M) | 0,0578 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,0578 − x** | **x** | **x** |

$$K_b = \dfrac{[\text{CH}_{3}\text{COOH}]\cdot[\text{OH}^{-}]}{[\text{CH}_{3}\text{COO}^{-}]} = \dfrac{x\cdot x}{0{,}0578 - x}$$

**¿Puedo quitar la x?** 100·Kb = 5,50·10⁻⁸, muchísimo menor que 0,0578 → **sí**.
1. x² = 5,50·10⁻¹⁰ · 0,0578 = **3,18·10⁻¹¹**.
2. x = √(3,18·10⁻¹¹) = **5,64·10⁻⁶ M** = [OH⁻].
3. ¡Es OH⁻! pOH = −log(5,64·10⁻⁶) = **5,25**.
4. pH = 14 − 5,25 = **8,75**.

$$[\text{OH}^-] = \sqrt{5{,}50\cdot10^{-10}\cdot0{,}0578} = 5{,}64\cdot10^{-6}\ \text{M} \Rightarrow \text{pOH} = 5{,}25 \quad \text{pH} = 8{,}75$$

**¿Tiene sentido?** Ácido débil + base fuerte: en la equivalencia queda la base conjugada (CH₃COO⁻) → pH **básico** ✔. Da igual quién esté en la bureta.

#### 🧪 Apartado b · 30,0 mL: me paso

[[IMG img/t10_P10-59_L3.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 30,0 mL · 0,1220 M = **3,66 mmol de CH₃COOH**: 2,75 se los comió el OH⁻ y **0,91 sobran**.
- **Qué hay exactamente en el vaso ahora:** 0,91 mmol de CH₃COOH (el que ya no encontró OH⁻) + 2,75 mmol de CH₃COO⁻ + Na⁺ (espectador: no reacciona con nada y no cuenta para el pH), en 55,0 mL. OH⁻: 0.
- **La reacción que queda:** CH₃COOH + H₂O ⇌ CH₃COO⁻ + H₃O⁺.
- **Por qué esta:** Ya no queda OH⁻ fuerte: el CH₃COOH que cae ya no reacciona con nadie. Conviven el ácido (CH₃COOH) y su pareja (CH₃COO⁻).
- **Qué decide el pH:** Tengo a la vez el ácido y su pareja (la base): eso es un **tampón**. El pH sale con Henderson-Hasselbalch, pH = pKa + log(base/ácido): pH = 4,74 + log(2,75/0,91) = 4,74 + 0,48 = **5,22**.

</div>

**④ La tabla.** 3,66 mmol de CH₃COOH, pero solo hay 2,75 de OH⁻:

| | CH₃COOH | OH⁻ | CH₃COO⁻ |
|---|---|---|---|
| Antes (mmol) | 3,66 | 2,75 | 0 |
| Reacciona | −2,75 | −2,75 | +2,75 |
| **Después** | **0,91** | **0** | **2,75** |

Se acaba el OH⁻ y **sobra CH₃COOH** (0,91). Quedan el ácido y su base → **tampón**.

**⑤ H-H** (base = CH₃COO⁻ arriba, ácido = CH₃COOH abajo):

$$\text{pH} = 4{,}74 + \log\dfrac{2{,}75}{0{,}91}$$

1. 2,75 / 0,91 = **3,02**.
2. log 3,02 = **0,48**.
3. pH = 4,74 + 0,48 = **5,22**.

**¿Tiene sentido?** Hay más base (2,75) que ácido (0,91) → pH por encima del pKa (4,74) ✔. Y en la curva: después del salto, el pH ya no baja mucho más (el tampón aguanta).

**Resultado: a) pH 8,75 (equivalencia) · b) pH 5,22 (tampón)** (el profesor: 8,75 y 5,22 ✔).

**Lo que tienes que llevarte:**
- Aunque se valore «al revés», **la equivalencia de ácido débil + base fuerte siempre es básica** (solo queda la conjugada).

##### P10-60 · Primera convocatoria, 5 de febrero de 2019 (ej. 4) · Cloruro de trimetilamonio con NaOH 0,450 M

[[SOL 105:68-216]]

[[IMG img/t10_P10-60.svg 100%]]

### Los detalles del enunciado

- **«Calcula los volúmenes de NaOH añadidos y el pH en los puntos de la curva de valoración»**: para cada punto, dos cosas: los mL de la bureta y el pH.
- **«de 25,00 mL de una disolución 0,500 M de cloruro de trimetilamonio»**: en el **matraz**. «Trimetilamonio» = **(CH₃)₃NH⁺**: la trimetilamina, (CH₃)₃N (un N con tres CH₃, base débil como el NH₃), que ya ha cogido un H. «Cloruro de…» = con su Cl⁻: **(CH₃)₃NHCl**, una sal → se rompe entera: (CH₃)₃NHCl → (CH₃)₃NH⁺ + Cl⁻. El Cl⁻ solo mira. mmol = 25,00 · 0,500 = **12,5 mmol de (CH₃)₃NH⁺**.
- **El (CH₃)₃NH⁺ es un ÁCIDO débil**: es el ácido de la pareja (CH₃)₃NH⁺/(CH₃)₃N. Puede soltar su H. Por eso se valora con una **base**.
- **«(pKb = 4,13)»**: es el de la (CH₃)₃N. Para H-H y para la Ka del ácido: pKa = 14 − 4,13 = **9,87**.
- **«con NaOH 0,450 M»**: en la **bureta**, base fuerte: cada OH⁻ le quita el H a un (CH₃)₃NH⁺, del todo.
- **«a) Inicial, b) Disolución reguladora, c) Equivalencia y d) pH 13»**: los tres puntos de siempre (inicio, mitad, equivalencia) y uno más, pasada la equivalencia, donde me dan el pH y me piden el volumen.

**Datos:** 12,5 mmol (CH₃)₃NH⁺ en 25,00 mL · pKa 9,87 (pKb 4,13) · NaOH 0,450 M. **Me piden:** V y pH de a, b, c; y el V para pH 13.

**Antes de nada: ¿cuándo se acaba el ácido?**

**Reacción** (CH₃)₃NH⁺ + OH⁻ → (CH₃)₃N + H₂O

1. Equivalencia: 12,5 mmol / 0,450 M = **27,8 mL**.
2. La mitad: 6,25 mmol / 0,450 M = **13,9 mL**.

| Apartado | V (mL) | Qué hay en el matraz | Cómo saco el pH |
|---|---|---|---|
| **a** | 0 | solo (CH₃)₃NH⁺ | ácido débil solo (Ka) |
| **b** | 13,9 | mitad (CH₃)₃NH⁺, mitad (CH₃)₃N | pH = pKa |
| **c** | 27,8 | solo (CH₃)₃N | base débil sola (Kb) |
| **d** | ? | (CH₃)₃N + sobra OH⁻ | manda el OH⁻ que sobra |

**Lo que vamos a hacer:** a) tabla con x y la Ka (①); b) tabla de mmol + H-H (②); c) concentración y tabla con x con la Kb (③); d) el OH⁻ que tiene que sobrar y despejar V (④).

[[PLAN
a) (CH₃)₃NH⁺ 0,500 M --[① Ka = 10^−9,87 · √(Ka·c)]--> !5,09
b) 13,9 mL: 6,25 / 6,25 --[② log 1 = 0]--> !9,87
c) 27,8 mL: 12,5 mmol (CH₃)₃N en 52,8 mL --[③ Kb · √(Kb·c) · 14 − pOH]--> !11,62
d) pH 13 → [OH⁻] = 0,1 M --[④ (0,450·V − 12,5)/(25 + V) = 0,1]--> !42,9 mL
]]

#### 🧪 Paso 0 · El montaje

[[IMG img/t10_P10-60_L1.svg 100%]]

#### 🧪 Apartado a · V = 0: inicial

[[IMG img/t10_P10-60_L2.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** nada todavía.
- **Qué hay en el vaso:** 12,5 mmol de (CH₃)₃NH⁺ en 25,00 mL (0,500 M) y 12,5 de Cl⁻ (espectador: no reacciona con nada y no cuenta para el pH). El (CH₃)₃NH⁺ es la amina con un H de más: es un ácido.
- **La reacción:** (CH₃)₃NH⁺ + H₂O ⇌ (CH₃)₃N + H₃O⁺.
- **Por qué esta y no otra:** En el vaso no hay ninguna base que le quite el H al (CH₃)₃NH⁺: lo único que tiene cerca es el agua. Como es un ácido **débil**, solo unos pocos sueltan el H y casi todos se quedan como estaban: por eso **⇌** (va y vuelve), no →.
- **Qué decide el pH:** el poquito de H₃O⁺ que fabrica esa reacción (tabla con x y la Ka) → **pH 5,09** (ácido, claro: solo hay ácido).

</div>

**①** Ácido débil solo: unos poquísimos (CH₃)₃NH⁺ le dan su H al agua. Ka = 10⁻⁹·⁸⁷ = **1,35·10⁻¹⁰**.

**Reacción** (CH₃)₃NH⁺ + H₂O ⇌ (CH₃)₃N + H₃O⁺

| | (CH₃)₃NH⁺ | (CH₃)₃N | H₃O⁺ |
|---|---|---|---|
| Inicio (M) | 0,500 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,500 − x** | **x** | **x** |

$$K_a = \dfrac{[\text{(CH}_{3}\text{)}_{3}\text{N}]\cdot[\text{H}_{3}\text{O}^{+}]}{[\text{(CH}_{3}\text{)}_{3}\text{NH}^{+}]} = \dfrac{x\cdot x}{0{,}500 - x}$$

**¿Puedo quitar la x?** 100·Ka = 1,35·10⁻⁸, muchísimo menor que 0,500 → **sí**.
1. x² = 1,35·10⁻¹⁰ · 0,500 = **6,75·10⁻¹¹**.
2. x = √(6,75·10⁻¹¹) = **8,21·10⁻⁶ M** = [H₃O⁺].
3. pH = −log(8,21·10⁻⁶) = **5,09**.

$$x = \sqrt{1{,}35\cdot10^{-10}\cdot0{,}500} = 8{,}21\cdot10^{-6}\ \text{M} \Rightarrow \text{pH} = 5{,}09$$

#### 🧪 Apartado b · Disolución reguladora (la mitad)

[[IMG img/t10_P10-60_L3.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 13,9 mL · 0,450 M = **6,25 mmol de OH⁻** (y 6,25 de Na⁺), la mitad del ácido.
- **La reacción:** (CH₃)₃NH⁺ + OH⁻ → (CH₃)₃N + H₂O.
- **Por qué pasa:** El OH⁻ es una base **fuerte**: en cuanto cae al vaso le arranca el H al (CH₃)₃NH⁺ que tiene delante y ya no se lo devuelve. Por eso la flecha es **→** (va hasta el final): cada OH⁻ que cae se come un (CH₃)₃NH⁺, hasta que se acaba uno de los dos. Hay 12,5 de ácido y 6,25 de OH⁻: se acaba el OH⁻.
- **Qué hay exactamente en el vaso ahora:** 6,25 mmol de (CH₃)₃NH⁺ + 6,25 mmol de (CH₃)₃N + Na⁺ y Cl⁻ (espectador: no reacciona con nada y no cuenta para el pH), en 38,9 mL. OH⁻: 0.
- **Qué decide el pH:** Tengo a la vez el ácido y su pareja (la base): eso es un **tampón**. El pH sale con Henderson-Hasselbalch, pH = pKa + log(base/ácido): pH = 9,87 + log(6,25/6,25) = **9,87** (el pKa).

</div>

**②** 13,9 mL · 0,450 M = **6,25 mmol de OH⁻**:

| | (CH₃)₃NH⁺ | OH⁻ | (CH₃)₃N |
|---|---|---|---|
| Antes (mmol) | 12,5 | 6,25 | 0 |
| Reacciona | −6,25 | −6,25 | +6,25 |
| **Después** | **6,25** | **0** | **6,25** |

$$\text{pH} = 9{,}87 + \log\dfrac{6{,}25}{6{,}25} = 9{,}87 + 0 = 9{,}87$$

#### 🧪 Apartado c · Equivalencia

[[IMG img/t10_P10-60_L4.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 27,8 mL · 0,450 M = **12,5 mmol de OH⁻**: uno por cada ácido. **Equivalencia**.
- **Qué hay exactamente en el vaso ahora:** **solo (CH₃)₃N**: 12,5 mmol, con Na⁺ y Cl⁻ (espectador: no reacciona con nada y no cuenta para el pH), en 52,8 mL (0,237 M). (CH₃)₃NH⁺: 0. OH⁻: 0.
- **La reacción que queda:** (CH₃)₃N + H₂O ⇌ (CH₃)₃NH⁺ + OH⁻.
- **Por qué esta:** La (CH₃)₃N (trimetilamina) es el ácido que ha perdido su H: es una base. No queda ácido en el vaso, así que el H se lo quita al agua. Base **débil** → poquito (**⇌**).
- **Qué decide el pH:** el OH⁻ que fabrica, con la Kb (pKb 4,13) → **pH 11,62** (básico).

</div>

**③** 27,8 mL · 0,450 M = **12,5 mmol de OH⁻**: quitan el H a **todos**:

| | (CH₃)₃NH⁺ | OH⁻ | (CH₃)₃N |
|---|---|---|---|
| Antes (mmol) | 12,5 | 12,5 | 0 |
| Reacciona | −12,5 | −12,5 | +12,5 |
| **Después** | **0** | **0** | **12,5** |

Solo queda **(CH₃)₃N**, base débil. 12,5 mmol en 25,00 + 27,8 = **52,8 mL** → c = 12,5/52,8 = **0,237 M**. Kb = 10⁻⁴·¹³ = **7,41·10⁻⁵**.

**Reacción** (CH₃)₃N + H₂O ⇌ (CH₃)₃NH⁺ + OH⁻

| | (CH₃)₃N | (CH₃)₃NH⁺ | OH⁻ |
|---|---|---|---|
| Inicio (M) | 0,237 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,237 − x** | **x** | **x** |

$$K_b = \dfrac{[\text{(CH}_{3}\text{)}_{3}\text{NH}^{+}]\cdot[\text{OH}^{-}]}{[\text{(CH}_{3}\text{)}_{3}\text{N}]} = \dfrac{x\cdot x}{0{,}237 - x}$$

**¿Puedo quitar la x?** 100·Kb = 7,41·10⁻³, y 0,237 es 32 veces mayor → **sí**.
1. x² = 7,41·10⁻⁵ · 0,237 = **1,76·10⁻⁵**.
2. x = √(1,76·10⁻⁵) = **4,19·10⁻³ M** = [OH⁻].
3. ¡Es OH⁻! pOH = −log(4,19·10⁻³) = **2,38**.
4. pH = 14 − 2,38 = **11,62**.

$$[\text{OH}^-] = \sqrt{7{,}41\cdot10^{-5}\cdot0{,}237} = 4{,}19\cdot10^{-3}\ \text{M} \Rightarrow \text{pOH} = 2{,}38 \quad \text{pH} = 11{,}62$$

**Compruebo la x:** 4,19·10⁻³ de 0,237 es un 1,8 % → bien quitada ✔.

**¿Tiene sentido?** Valoro un **ácido** débil con base fuerte → en la equivalencia queda su base → pH básico ✔.

#### 🧪 Apartado d · ¿Cuántos mL para pH 13?

[[IMG img/t10_P10-60_L5.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 42,9 mL · 0,450 M = **19,3 mmol de OH⁻**: 12,5 se gastaron con el ácido y **sobran 6,8**.
- **Qué hay exactamente en el vaso ahora:** 12,5 mmol de (CH₃)₃N + **6,8 mmol de OH⁻ libre** + Na⁺ y Cl⁻ (espectador: no reacciona con nada y no cuenta para el pH), en 67,9 mL.
- **Por qué el pH ya no lo decide ningún débil:** Ya no queda (CH₃)₃NH⁺ para comerse el OH⁻: el que cae se queda **libre**. También está el (CH₃)₃N, que fabrica un poquito de OH⁻ con el agua, pero es una miseria al lado del OH⁻ que sobra del NaOH: **manda el fuerte**.
- **Qué decide el pH:** [OH⁻] = 6,8/67,9 = 0,10 M → pOH = 1 → **pH 13** ✔ (lo que pedían).

</div>

**④** pH 13 es más alto que la equivalencia (11,62): ya me he pasado, y lo que **sobra** es NaOH, una base **fuerte**. Manda ella (la (CH₃)₃N, al lado de tanto OH⁻, casi no aporta).
1. pH 13 → pOH = 14 − 13 = 1 → **[OH⁻] = 10⁻¹ = 0,1 M**.
2. El OH⁻ que sobra (en mmol): lo que echo menos lo que se gastó → **0,450·V − 12,5**.
3. El volumen total: **25 + V** mL.
4. Concentración = mmol / mL:

$$\dfrac{0{,}450\,V - 12{,}5}{25 + V} = 0{,}1$$

Despejo paso a paso:
1. Paso el (25 + V) multiplicando: 0,450·V − 12,5 = 0,1·(25 + V) = **2,5 + 0,1·V**.
2. Las V a la izquierda (resto 0,1·V) y los números a la derecha (sumo 12,5): 0,450·V − 0,1·V = 2,5 + 12,5 → **0,350·V = 15**.
3. Divido: V = 15 / 0,350 = **42,9 mL**.

**Compruebo:** OH⁻ echado = 0,450 · 42,9 = 19,3 mmol; sobran 19,3 − 12,5 = 6,8 mmol en 25 + 42,9 = 67,9 mL → 6,8/67,9 = 0,100 M → pOH 1 → pH **13** ✔.

**Resultado: a) pH 5,09 (0 mL) · b) pH 9,87 (13,9 mL) · c) pH 11,62 (27,8 mL) · d) 42,9 mL para pH 13** (igual que el profesor ✔).

**Lo que tienes que llevarte:**
- **La sal de una amina (BH⁺Cl⁻) se valora como un ácido débil.**
- Si te dan un pH **pasada la equivalencia**, manda el fuerte que sobra: (lo echado − lo gastado)/(V total) = [OH⁻].

##### P10-61 · Segundo parcial, 17 de enero de 2019 (ej. 3) · Vinagre: fenolftaleína frente a un indicador de pH 12

[[SOL 100:323-462]]

[[IMG img/t10_P10-61.svg 100%]]

### Los detalles del enunciado

- **«Se calcula, mediante una volumetría ácido-base, la concentración molar de ácido acético presente en 2,00 mL de vinagre»**: «volumetría» = valoración. El objetivo aquí **no es el pH**: es averiguar **cuánto ácido acético (CH₃COOH) hay** en el vinagre, midiendo cuánta NaOH hace falta para gastarlo.
- **«disuelto en 15,0 mL de agua»**: los 2,00 mL de vinagre se echan en 15,0 mL de agua → en el matraz hay **17,0 mL**. El agua no cambia los mmol de acético (solo diluye).
- **«Se utilizan NaOH 0,139 M como valorante y fenolftaleína como indicador»**: en la **bureta**, NaOH. El **indicador** es un tinte que **cambia de color** a un cierto pH (teoría, Paso 6). La fenolftaleína pasa de incolora a **rosa** a pH ≈ 8-10: justo en el **salto** de un ácido débil con NaOH.
- **«y se requieren 22,10 mL de base para llegar al punto final»**: «punto final» = cuando el indicador cambia de color y paro. Con la fenolftaleína, el punto final **coincide con la equivalencia**: 22,10 mL es el volumen bueno.
- **«uno de los miembros del equipo se equivocó y usó un indicador que cambia de color a pH 12»**: ese indicador no cambia en el salto: sigue sin cambiar **hasta pH 12**, así que el compañero **se pasa** echando NaOH… y cree que todo eso era para el acético.
- **«Calcula la diferencia entre las concentraciones obtenidas en ambos casos»**: la concentración «bien» (con 22,10 mL) menos la «mal» (con el volumen al que se llega a pH 12).
- **«pKa(CH₃COOH) = 4,74. Supón volúmenes aditivos»**: el volumen del matraz = 17,0 + lo echado.

**Datos:** 2,00 mL de vinagre en 17,0 mL · NaOH 0,139 M · 22,10 mL con fenolftaleína · el otro indicador vira a pH 12. **Me piden:** la diferencia de concentraciones.

**Antes de nada: la reacción y la idea.**

**Reacción** CH₃COOH + OH⁻ → CH₃COO⁻ + H₂O

En la equivalencia, **mmol de OH⁻ echados = mmol de CH₃COOH que había**. Por eso, si conozco los mL de NaOH, sé cuánto ácido había. Si me paso de mL, creo que había **más** ácido del que hay.

| Caso | Indicador | mL de NaOH | Qué pienso |
|---|---|---|---|
| **Bien** | fenolftaleína (vira en el salto) | 22,10 | mmol acético = mmol OH⁻ de 22,10 mL |
| **Mal** | vira a pH 12 (después del salto) | ? (más) | mmol acético = mmol OH⁻ de esos mL ✘ |

**Lo que vamos a hacer:** la concentración buena (①); el volumen al que se llega a pH 12 (②); la concentración mala (③); la resta (④).

[[PLAN
Bien: 22,10 mL · 0,139 M = 3,072 mmol --[① ÷ 2,00 mL de vinagre]--> !1,536 M
Mal: pH 12 → [OH⁻] sobrante = 0,01 M --[② (0,139·V − 3,072)/(17,0 + V) = 0,01]--> V = 25,13 mL --[③ × 0,139 ÷ 2,00]--> !1,747 M
1,747 − 1,536 --[④]--> !0,21 ≈ 0,2 M
]]

#### 🧪 Paso 0 · El montaje

[[IMG img/t10_P10-61_L1.svg 100%]]

#### 🧪 Bien · Con fenolftaleína

[[IMG img/t10_P10-61_L2.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 22,10 mL · 0,139 M = **3,072 mmol de OH⁻**: uno por cada CH₃COOH del vinagre. **Equivalencia**.
- **Qué hay exactamente en el vaso ahora:** **solo CH₃COO⁻**: 3,072 mmol, con 3,072 de Na⁺ (espectador: no reacciona con nada y no cuenta para el pH), en 39,1 mL. CH₃COOH: 0. OH⁻: 0.
- **La reacción que queda:** CH₃COO⁻ + H₂O ⇌ CH₃COOH + OH⁻.
- **Por qué esta:** Cada OH⁻ (fuerte, →) le quitó el H a un CH₃COOH. Ahora solo queda CH₃COO⁻, que coge un poquito de H del agua (base **débil**, **⇌**).
- **Qué decide el pH:** ese poquito de OH⁻ hace el pH **algo básico**: justo la zona donde la fenolftaleína se pone rosa (pH ≈ 8-10). Por eso este indicador avisa en el momento bueno.

</div>

**①** En el punto final (= equivalencia), lo que eché de OH⁻ es justo lo que había de acético:
1. mmol de OH⁻ = 22,10 mL · 0,139 M = **3,072 mmol**.
2. Por la reacción (1 a 1), mmol de CH₃COOH = **3,072 mmol**.
3. Estaban en los **2,00 mL de vinagre** (el agua de dilución no cuenta: me preguntan por el vinagre): c = 3,072 / 2,00 = **1,536 M**.

#### 🧪 Mal · Con el indicador de pH 12

[[IMG img/t10_P10-61_L3.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 25,13 mL · 0,139 M = **3,493 mmol de OH⁻**: 3,072 se los comió el ácido y **sobran 0,421**.
- **Qué hay exactamente en el vaso ahora:** 3,072 mmol de CH₃COO⁻ + **0,421 mmol de OH⁻ libre** + Na⁺ (espectador: no reacciona con nada y no cuenta para el pH), en 42,13 mL.
- **Por qué el pH ya no lo decide ningún débil:** Ya no queda CH₃COOH para comerse el OH⁻: el que cae se queda **libre**. También está el CH₃COO⁻, que fabrica un poquito de OH⁻ con el agua, pero es una miseria al lado del OH⁻ que sobra del NaOH: **manda el fuerte**.
- **Qué decide el pH:** [OH⁻] = 0,421/42,13 = 0,0100 M → pOH 2 → **pH 12**: aquí cambia el indicador malo, cuando ya te has pasado 3 mL.

</div>

**②** ¿A qué volumen llega el matraz a pH 12? Pasada la equivalencia, **sobra NaOH** (base fuerte) y manda ella (el CH₃COO⁻ es una base débil: no aporta casi nada al lado):
1. pH 12 → pOH = 14 − 12 = 2 → **[OH⁻] = 10⁻² = 0,01 M**.
2. OH⁻ que sobra (mmol) = lo que echo − lo que se gastó con el acético = **0,139·V − 3,072**.
3. Volumen total = **17,0 + V** mL.

$$\dfrac{0{,}139\,V - 3{,}072}{17{,}0 + V} = 0{,}01$$

Despejo paso a paso:
1. Paso el (17,0 + V) multiplicando: 0,139·V − 3,072 = 0,01·(17,0 + V) = **0,170 + 0,01·V**.
2. Las V a la izquierda y los números a la derecha: 0,139·V − 0,01·V = 0,170 + 3,072 → **0,129·V = 3,242**.
3. Divido: V = 3,242 / 0,129 = **25,13 mL**.

**Compruebo:** echo 0,139 · 25,13 = 3,493 mmol; sobran 3,493 − 3,072 = 0,421 mmol en 17,0 + 25,13 = 42,13 mL → 0,421/42,13 = 0,0100 M → pOH 2 → pH **12** ✔.

**③** El compañero cree que esos 25,13 mL eran la equivalencia:
1. mmol «de acético» = 25,13 · 0,139 = **3,493 mmol** (de verdad, 0,421 de ellos sobraron).
2. c = 3,493 / 2,00 = **1,747 M**.

**④ La diferencia:** 1,747 − 1,536 = **0,21 M ≈ 0,2 M**.

**¿Tiene sentido?** El indicador malo vira **tarde** → se echa NaOH de más → parece que había **más** ácido → concentración **mayor** ✔.

**Resultado: la diferencia es 0,2 M (1,536 M bien frente a 1,747 M mal)** (el profesor: 0,2 M ✔).

**Lo que tienes que llevarte:**
- **El indicador tiene que virar en el salto.** Si vira después, te pasas de base y sobrestimas el ácido.

##### P10-62 · Segundo parcial, 10 de enero de 2017 (ej. 3) · NH₃ con HCl 0,475 M

[[SOL 76:388-465]]

[[IMG img/t10_P10-62.svg 100%]]

### Los detalles del enunciado

- **«En la valoración de 20,00 mL de NH₃ 0,318 M»**: en el **matraz**, amoníaco: **base débil**. mmol = 20,00 · 0,318 = **6,36 mmol de NH₃**.
- **«con HCl 0,475 M»**: en la **bureta**, ácido fuerte. Cada H₃O⁺ le pone un H a un NH₃, del todo. El pH **baja**.
- **«calcula el pH cuando se han añadido (a) 10,00 mL, (b) 15,00 mL, (c) en el punto de equivalencia»**: tres momentos. ¡Ojo al orden! El de la equivalencia (c) cae **entre** a y b (lo calculo abajo: 13,39 mL). Los hago en el orden en que pasan en el matraz: a → c → b.
- **«(Kb = 1,8·10⁻⁵)»**: la del NH₃. pKb = −log(1,8·10⁻⁵) = 4,745 → pKa = 14 − 4,745 = **9,255**; Ka = Kw/Kb = 10⁻¹⁴/1,8·10⁻⁵ = **5,56·10⁻¹⁰**.

**Datos:** 6,36 mmol NH₃ en 20,00 mL · Kb 1,8·10⁻⁵ (pKa 9,255) · HCl 0,475 M. **Me piden:** el pH a 10,00 mL, a 15,00 mL y en la equivalencia.

**Antes de nada: ¿cuándo se acaba el NH₃?**

**Reacción** NH₃ + H₃O⁺ → NH₄⁺ + H₂O

Equivalencia: 6,36 mmol / 0,475 M = **13,39 mL**. Así que:

| Apartado | V (mL) | mmol H₃O⁺ | Dónde estoy | Qué hay | Cómo saco el pH |
|---|---|---|---|---|---|
| **a** | 10,00 | 4,75 | antes de 13,39 | NH₃ + NH₄⁺ | tampón: H-H |
| **c** | 13,39 | 6,36 | justo en 13,39 | solo NH₄⁺ | ácido débil solo (Ka) |
| **b** | 15,00 | 7,125 | después de 13,39 | NH₄⁺ + sobra H₃O⁺ | manda el fuerte |

**Lo que vamos a hacer:** a) tabla y H-H (①); c) tabla, concentración y tabla con x (②); b) tabla y el H₃O⁺ que sobra (③).

[[PLAN
a) 6,36 NH₃ + 4,75 H₃O⁺ --[① tabla → 1,61 / 4,75 · H-H]--> !8,79 ≈ 8,8
c) 13,39 mL: 6,36 NH₄⁺ en 33,39 mL --[② Ka · √(Ka·c)]--> !4,99 ≈ 5,0
b) 7,125 H₃O⁺ − 6,36 gastados = 0,765 --[③ ÷ 35,0 mL → −log]--> !1,66 ≈ 1,7
]]

#### 🧪 Paso 0 · El montaje

[[IMG img/t10_P10-62_L1.svg 100%]]

#### 🧪 Apartado a · 10,00 mL

[[IMG img/t10_P10-62_L2.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 10,00 mL · 0,475 M = **4,75 mmol de H₃O⁺** (y 4,75 de Cl⁻).
- **La reacción:** NH₃ + H₃O⁺ → NH₄⁺ + H₂O.
- **Por qué pasa:** El HCl es un ácido **fuerte**: en el agua está todo roto en H₃O⁺ y Cl⁻. Cada H₃O⁺ que cae le pasa su H a un NH₃ y lo convierte en NH₄⁺, hasta el final (**→**), hasta que se acaba uno de los dos. Hay 6,36 de NH₃ y 4,75 de H₃O⁺: se acaba el H₃O⁺.
- **Qué hay exactamente en el vaso ahora:** 1,61 mmol de NH₃ (6,36 − 4,75) + 4,75 mmol de NH₄⁺ + Cl⁻ (espectador: no reacciona con nada y no cuenta para el pH), en 30,00 mL. H₃O⁺: 0.
- **Qué decide el pH:** Tengo a la vez el ácido y su pareja (la base): eso es un **tampón**. El pH sale con Henderson-Hasselbalch, pH = pKa + log(base/ácido): pH = 9,255 + log(1,61/4,75) = 9,255 − 0,47 = **8,8**.

</div>

**①** 10,00 · 0,475 = **4,75 mmol de H₃O⁺**:

| | NH₃ | H₃O⁺ | NH₄⁺ |
|---|---|---|---|
| Antes (mmol) | 6,36 | 4,75 | 0 |
| Reacciona | −4,75 | −4,75 | +4,75 |
| **Después** | **1,61** | **0** | **4,75** |

Quedan NH₃ (base) y NH₄⁺ (ácido) → tampón → H-H:

$$\text{pH} = 9{,}255 + \log\dfrac{1{,}61}{4{,}75}$$

1. 1,61 / 4,75 = **0,339**.
2. log 0,339 = **−0,47**.
3. pH = 9,255 − 0,47 = **8,79** ≈ 8,8.

**¿Tiene sentido?** Más ácido que base → pH por debajo del pKa ✔.

#### 🧪 Apartado c · La equivalencia (13,39 mL)

[[IMG img/t10_P10-62_L3.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 13,39 mL · 0,475 M = **6,36 mmol de H₃O⁺**: uno por cada NH₃. **Equivalencia**.
- **Qué hay exactamente en el vaso ahora:** **solo NH₄⁺**: 6,36 mmol, con Cl⁻ (espectador: no reacciona con nada y no cuenta para el pH), en 33,39 mL (0,190 M). NH₃: 0. H₃O⁺ del HCl: 0.
- **La reacción que queda:** NH₄⁺ + H₂O ⇌ NH₃ + H₃O⁺.
- **Por qué esta:** El NH₄⁺ es el NH₃ con un H de más: puede soltarlo. No queda base, así que se lo da al agua. Ácido **débil** → poquito (**⇌**).
- **Qué decide el pH:** el H₃O⁺ que fabrica, con Ka = Kw/Kb → **pH 5,0** (ácido).

</div>

**②** 6,36 mmol de H₃O⁺: justo para todos los NH₃:

| | NH₃ | H₃O⁺ | NH₄⁺ |
|---|---|---|---|
| Antes (mmol) | 6,36 | 6,36 | 0 |
| Reacciona | −6,36 | −6,36 | +6,36 |
| **Después** | **0** | **0** | **6,36** |

Solo NH₄⁺ → **ácido débil**. 6,36 mmol en 20,00 + 13,39 = **33,39 mL** → c = 6,36/33,39 = **0,190 M**.

**Reacción** NH₄⁺ + H₂O ⇌ NH₃ + H₃O⁺

| | NH₄⁺ | NH₃ | H₃O⁺ |
|---|---|---|---|
| Inicio (M) | 0,190 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,190 − x** | **x** | **x** |

$$K_a = \dfrac{[\text{NH}_{3}]\cdot[\text{H}_{3}\text{O}^{+}]}{[\text{NH}_{4}^{+}]} = \dfrac{x\cdot x}{0{,}190 - x}$$

**¿Puedo quitar la x?** 100·Ka = 5,56·10⁻⁸, muchísimo menor que 0,190 → **sí**.
1. x² = 5,56·10⁻¹⁰ · 0,190 = **1,06·10⁻¹⁰**.
2. x = √(1,06·10⁻¹⁰) = **1,03·10⁻⁵ M** = [H₃O⁺].
3. pH = −log(1,03·10⁻⁵) = **4,99** ≈ 5,0.

$$x = \sqrt{5{,}56\cdot10^{-10}\cdot0{,}190} = 1{,}03\cdot10^{-5}\ \text{M} \Rightarrow \text{pH} = 4{,}99$$

**¿Tiene sentido?** Base débil + ácido fuerte → en la equivalencia queda el ácido conjugado → pH ácido ✔.

#### 🧪 Apartado b · 15,00 mL: me paso

[[IMG img/t10_P10-62_L4.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 15,00 mL · 0,475 M = **7,125 mmol de H₃O⁺**: 6,36 se gastaron con el NH₃ y **sobran 0,765**.
- **Qué hay exactamente en el vaso ahora:** 6,36 mmol de NH₄⁺ + **0,765 mmol de H₃O⁺ libre** + Cl⁻ (espectador: no reacciona con nada y no cuenta para el pH), en 35,00 mL. NH₃: 0.
- **Por qué el pH ya no lo decide ningún débil:** Ya no queda NH₃ para comerse el H₃O⁺: el que cae se queda **libre**. También está el NH₄⁺, que suelta un poquito de H₃O⁺, pero es una miseria al lado del H₃O⁺ que sobra del HCl: **manda el fuerte**.
- **Qué decide el pH:** [H₃O⁺] = 0,765/35,00 = 0,0219 M → **pH 1,7**.

</div>

**③** 15,00 · 0,475 = **7,125 mmol de H₃O⁺**, pero solo hay 6,36 de NH₃:

| | NH₃ | H₃O⁺ | NH₄⁺ |
|---|---|---|---|
| Antes (mmol) | 6,36 | 7,125 | 0 |
| Reacciona | −6,36 | −6,36 | +6,36 |
| **Después** | **0** | **0,765** | **6,36** |

**Sobra ácido fuerte** (0,765 mmol de H₃O⁺). Manda él (el NH₄⁺, débil, no aporta casi nada):
1. Volumen: 20,00 + 15,00 = **35,0 mL**.
2. [H₃O⁺] = 0,765 / 35,0 = **0,0219 M**.
3. pH = −log(0,0219) = **1,66** ≈ 1,7.

**¿Tiene sentido?** De 13,39 a 15,00 mL (solo 1,6 mL más) el pH cae de 5 a 1,7: es el **salto** de la curva. Pasada la equivalencia, cada gota de ácido fuerte ya no tiene NH₃ que la frene ✔.

**Resultado: a) pH 8,8 · b) pH 1,7 · c) pH 5,0** (el profesor: 8,8 · 1,7 · 5,0 ✔).

**Lo que tienes que llevarte:**
- **Pasada la equivalencia, el pH cae en picado**: en 1,6 mL pasa de 5 a 1,7.
- Si los apartados no van en orden de volumen, **ordénalos tú**: mira primero dónde cae la equivalencia.

<div class="preg-aviso">🎓 <b>Pregunta de teoría de examen</b> · sale de lo que acabas de hacer</div>

##### T10-7.1 · Segundo parcial, 18 de enero de 2011 (ej. 1e, test) · Base débil valorada con ácido fuerte

[[SOL|Pregunta del examen y respuesta marcada| 4:389-492]]

**Es la curva del P10-62 que acabas de dibujar** (NH₃ con HCl). Mira el dibujo de arriba y comprueba cada frase:
1. **«Hay más moles de ácido que de base»: falso.** En la equivalencia (13,39 mL) hay **los mismos** (6,36 mmol de cada): es la definición (diap. 33).
2. **«El pH es 7»: falso.** En la equivalencia solo queda **NH₄⁺**, que da H⁺ al agua: pH **4,99**. Solo es 7 en fuerte-fuerte.
3. **«Al principio el pH baja rápido y luego más lento»: falso** ⚠️. Enseguida se forma el tampón NH₃/NH₄⁺ y el pH baja **despacio** (a 10 mL aún está en 8,79); el bajón grande es **en la equivalencia** (de 4,99 a 1,66 en 1,6 mL).
4. **«En el punto de equivalencia no hay exceso ni de ácido ni de base»: verdadero.** Es la definición.

**Respuesta: la 4.**

##### P10-63 · Primera convocatoria, 3 de febrero de 2016 (ej. 4) · HNO₂ con NaOH 0,10 M

[[SOL 67:365-449]]

[[IMG img/t10_P10-63.svg 100%]]

### Los detalles del enunciado

- **«100 mL de ácido nitroso (HNO₂) 0,10 M»**: en el **matraz**, un **ácido débil**. mmol = 100 · 0,10 = **10 mmol de HNO₂**.
- **«se valoran con una disolución de NaOH 0,10 M»**: en la **bureta**, base fuerte. Cada OH⁻ le quita el H a un HNO₂, del todo. El pH **sube**.
- **«Calcula el pH para: a) la disolución inicial, b) el punto en el que se han agregado 80 mL de base, c) el punto de equivalencia, d) el punto al cual se han agregado 105 mL de base»**: los **cuatro momentos típicos** de una valoración (teoría, Paso 2): inicio, antes de la equivalencia (tampón), la equivalencia, y pasada la equivalencia.
- **«Ka = 4,5·10⁻⁴»**: pKa = −log(4,5·10⁻⁴) = **3,35**. Es una Ka bastante grande para un ácido débil: ojo en el inicio.

**Datos:** 10 mmol HNO₂ en 100 mL · Ka 4,5·10⁻⁴ (pKa 3,35) · NaOH 0,10 M. **Me piden:** el pH a 0, 80, 100 (equivalencia) y 105 mL.

**Antes de nada: ¿cuándo se acaba el HNO₂?**

**Reacción** HNO₂ + OH⁻ → NO₂⁻ + H₂O

Equivalencia: 10 mmol / 0,10 M = **100 mL**.

| Apartado | V (mL) | mmol OH⁻ | Qué hay en el matraz | Cómo saco el pH |
|---|---|---|---|---|
| **a** | 0 | 0 | solo HNO₂ | ácido débil (Ka) |
| **b** | 80 | 8 | 2 HNO₂ + 8 NO₂⁻ | tampón: H-H |
| **c** | 100 | 10 | solo NO₂⁻ | base débil (Kb = Kw/Ka) |
| **d** | 105 | 10,5 | NO₂⁻ + sobra 0,5 OH⁻ | manda el fuerte |

**Lo que vamos a hacer:** a) tabla con x y 2.º grado (①); b) tabla y H-H (②); c) tabla, concentración y tabla con x con la Kb (③); d) tabla y el OH⁻ que sobra (④).

[[PLAN
a) HNO₂ 0,10 M --[① Ka · 2.º grado → 6,49·10⁻³ M]--> !2,19 ≈ 2,2
b) 10 HNO₂ + 8 OH⁻ --[② tabla → 2 / 8 · H-H]--> !3,95
c) 10 NO₂⁻ en 200 mL --[③ Kb = Kw/Ka · √(Kb·c)]--> !8,02 ≈ 8,0
d) 10,5 OH⁻ − 10 = 0,5 --[④ ÷ 205 mL → pOH]--> !11,39 ≈ 11,4
]]

#### 🧪 Paso 0 · El montaje

[[IMG img/t10_P10-63_L1.svg 100%]]

#### 🧪 Apartado a · La disolución inicial

[[IMG img/t10_P10-63_L2.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** nada todavía.
- **Qué hay en el vaso:** 10 mmol de HNO₂ en 100 mL (0,10 M). Nada más.
- **La reacción:** HNO₂ + H₂O ⇌ NO₂⁻ + H₃O⁺.
- **Por qué esta y no otra:** En el vaso no hay ninguna base que le quite el H al HNO₂: lo único que tiene cerca es el agua. Como es un ácido **débil**, solo unos pocos sueltan el H y casi todos se quedan como estaban: por eso **⇌** (va y vuelve), no →.
- **Qué decide el pH:** el poquito de H₃O⁺ que fabrica esa reacción (tabla con x y la Ka) → **pH 2,2** (ácido, claro: solo hay ácido).

</div>

**①** Ácido débil solo (como el 10.1 del profesor):

**Reacción** HNO₂ + H₂O ⇌ NO₂⁻ + H₃O⁺

| | HNO₂ | NO₂⁻ | H₃O⁺ |
|---|---|---|---|
| Inicio (M) | 0,10 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,10 − x** | **x** | **x** |

$$K_a = \dfrac{[\text{NO}_{2}^{-}]\cdot[\text{H}_{3}\text{O}^{+}]}{[\text{HNO}_{2}]} = \dfrac{x\cdot x}{0{,}10 - x} = 4{,}5\cdot10^{-4}$$

**¿Puedo quitar la x?** 100·Ka = 0,045 y c = 0,10: solo es algo más del doble, **por los pelos**. Resuelvo la ecuación entera, paso a paso:
1. Paso el (0,10 − x) multiplicando: x² = 4,5·10⁻⁴ · (0,10 − x).
2. Reparto: x² = 4,5·10⁻⁵ − 4,5·10⁻⁴·x.
3. Todo a la izquierda: **x² + 4,5·10⁻⁴·x − 4,5·10⁻⁵ = 0** (a = 1, b = 4,5·10⁻⁴, número suelto = −4,5·10⁻⁵).
4. Fórmula: x = [−b + √(b² − 4·a·(número suelto))] / 2a.
5. Dentro de la raíz: b² = 2,0·10⁻⁷; −4·1·(−4,5·10⁻⁵) = 1,8·10⁻⁴; suma = **1,802·10⁻⁴** → raíz = **0,01342**.
6. x = (−0,00045 + 0,01342) / 2 = 0,01297 / 2 = **6,49·10⁻³ M** = [H₃O⁺].
7. pH = −log(6,49·10⁻³) = **2,19** ≈ 2,2.

$$x = \dfrac{-4{,}5\cdot10^{-4} + \sqrt{(4{,}5\cdot10^{-4})^2 + 4\cdot4{,}5\cdot10^{-5}}}{2} = 6{,}49\cdot10^{-3}\ \text{M} \Rightarrow \text{pH} = 2{,}19$$

(Quitando la x: x = √(4,5·10⁻⁵) = 6,71·10⁻³ → pH 2,17. Al redondear, 2,2 igual.)

#### 🧪 Apartado b · 80 mL

[[IMG img/t10_P10-63_L3.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 80 mL · 0,10 M = **8 mmol de OH⁻** (y 8 de Na⁺).
- **La reacción:** HNO₂ + OH⁻ → NO₂⁻ + H₂O.
- **Por qué pasa:** El OH⁻ es una base **fuerte**: en cuanto cae al vaso le arranca el H al HNO₂ que tiene delante y ya no se lo devuelve. Por eso la flecha es **→** (va hasta el final): cada OH⁻ que cae se come un HNO₂, hasta que se acaba uno de los dos. Hay 10 de HNO₂ y 8 de OH⁻: se acaba el OH⁻.
- **Qué hay exactamente en el vaso ahora:** 2 mmol de HNO₂ (10 − 8) + 8 mmol de NO₂⁻ + 8 de Na⁺ (espectador: no reacciona con nada y no cuenta para el pH), en 180 mL. OH⁻: 0.
- **Qué decide el pH:** Tengo a la vez el ácido y su pareja (la base): eso es un **tampón**. El pH sale con Henderson-Hasselbalch, pH = pKa + log(base/ácido): pH = 3,35 + log(8/2) = 3,35 + 0,60 = **3,95**.

</div>

**②** 80 mL · 0,10 M = **8 mmol de OH⁻**:

| | HNO₂ | OH⁻ | NO₂⁻ |
|---|---|---|---|
| Antes (mmol) | 10 | 8 | 0 |
| Reacciona | −8 | −8 | +8 |
| **Después** | **2** | **0** | **8** |

Tampón → H-H:

$$\text{pH} = 3{,}35 + \log\dfrac{8}{2}$$

1. 8/2 = **4**.
2. log 4 = **0,60**.
3. pH = 3,35 + 0,60 = **3,95** (el profesor pone 3,9).

**¿Tiene sentido?** Más base que ácido → por encima del pKa ✔.

#### 🧪 Apartado c · La equivalencia (100 mL)

[[IMG img/t10_P10-63_L4.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 100 mL · 0,10 M = **10 mmol de OH⁻**: uno por cada HNO₂. **Equivalencia**.
- **Qué hay exactamente en el vaso ahora:** **solo NO₂⁻**: 10 mmol, con 10 de Na⁺ (espectador: no reacciona con nada y no cuenta para el pH), en 200 mL (0,050 M). HNO₂: 0. OH⁻: 0.
- **La reacción que queda:** NO₂⁻ + H₂O ⇌ HNO₂ + OH⁻.
- **Por qué esta:** El NO₂⁻ es el HNO₂ que ha perdido su H y quiere recuperarlo. Ya no queda ningún ácido en el vaso, así que se lo quita al agua. Base **débil** → solo un poquito (**⇌**).
- **Qué decide el pH:** ese poquito de OH⁻, con Kb = Kw/Ka → **pH 8,0**. Básico, y no 7, porque lo que queda es una base.

</div>

**③** 10 mmol de OH⁻: todos los HNO₂ pasan a NO₂⁻:

| | HNO₂ | OH⁻ | NO₂⁻ |
|---|---|---|---|
| Antes (mmol) | 10 | 10 | 0 |
| Reacciona | −10 | −10 | +10 |
| **Después** | **0** | **0** | **10** |

Solo NO₂⁻ → **base débil**. 10 mmol en 100 + 100 = **200 mL** → c = **0,050 M**. Kb = Kw / Ka = 10⁻¹⁴ / 4,5·10⁻⁴ = **2,22·10⁻¹¹**.

**Reacción** NO₂⁻ + H₂O ⇌ HNO₂ + OH⁻

| | NO₂⁻ | HNO₂ | OH⁻ |
|---|---|---|---|
| Inicio (M) | 0,050 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,050 − x** | **x** | **x** |

$$K_b = \dfrac{[\text{HNO}_{2}]\cdot[\text{OH}^{-}]}{[\text{NO}_{2}^{-}]} = \dfrac{x\cdot x}{0{,}050 - x}$$

**¿Puedo quitar la x?** 100·Kb = 2,22·10⁻⁹, muchísimo menor que 0,050 → **sí**.
1. x² = 2,22·10⁻¹¹ · 0,050 = **1,11·10⁻¹²**.
2. x = √(1,11·10⁻¹²) = **1,05·10⁻⁶ M** = [OH⁻].
3. pOH = −log(1,05·10⁻⁶) = **5,98**.
4. pH = 14 − 5,98 = **8,02** ≈ 8,0.

$$[\text{OH}^-] = \sqrt{2{,}22\cdot10^{-11}\cdot0{,}050} = 1{,}05\cdot10^{-6}\ \text{M} \Rightarrow \text{pOH} = 5{,}98 \quad \text{pH} = 8{,}02$$

**¿Tiene sentido?** Ácido débil + base fuerte → equivalencia básica ✔ (poco, porque el NO₂⁻ es una base muy débil).

#### 🧪 Apartado d · 105 mL: me paso

[[IMG img/t10_P10-63_L5.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 105 mL · 0,10 M = **10,5 mmol de OH⁻**: 10 se gastaron con el HNO₂ y **sobran 0,5**.
- **Qué hay exactamente en el vaso ahora:** 10 mmol de NO₂⁻ + **0,5 mmol de OH⁻ libre** + Na⁺ (espectador: no reacciona con nada y no cuenta para el pH), en 205 mL. HNO₂: 0.
- **Por qué el pH ya no lo decide ningún débil:** Ya no queda HNO₂ para comerse el OH⁻: el que cae se queda **libre**. También está el NO₂⁻, que fabrica un poquito de OH⁻ con el agua, pero es una miseria al lado del OH⁻ que sobra del NaOH: **manda el fuerte**.
- **Qué decide el pH:** [OH⁻] = 0,5/205 = 2,44·10⁻³ M → pOH 2,61 → **pH 11,4**.

</div>

**④** 105 mL · 0,10 M = **10,5 mmol de OH⁻**:

| | HNO₂ | OH⁻ | NO₂⁻ |
|---|---|---|---|
| Antes (mmol) | 10 | 10,5 | 0 |
| Reacciona | −10 | −10 | +10 |
| **Después** | **0** | **0,5** | **10** |

**Sobra base fuerte** (0,5 mmol de OH⁻). Manda ella:
1. Volumen: 100 + 105 = **205 mL**.
2. [OH⁻] = 0,5 / 205 = **2,44·10⁻³ M**.
3. pOH = −log(2,44·10⁻³) = **2,61**.
4. pH = 14 − 2,61 = **11,39** ≈ 11,4.

**¿Tiene sentido?** Con solo 5 mL de más el pH salta de 8 a 11,4: es el salto ✔.

**Resultado: a) 2,2 · b) 3,95 (prof. 3,9) · c) 8,0 · d) 11,4** (el profesor: 2,2 · 3,9 · 8,0 · 11,4 ✔).

**Lo que tienes que llevarte:**
- **Los cuatro momentos de la tabla del Paso 2**, uno detrás de otro.
- Ácido débil + base fuerte: inicio con Ka (si va justo, 2.º grado), antes de la equivalencia H-H, en la equivalencia base débil con Kb = Kw/Ka, después manda el OH⁻ que sobra.

##### P10-64 · Convocatoria de junio, 10 de junio de 2013 (ej. 4) y 3ª convocatoria, 2 de diciembre de 2019 · Propionato sódico con HCl 0,9310 M

[[SOL 38:68-241]]

[[IMG img/t10_P10-64.svg 100%]]

### Los detalles del enunciado

- **«Si partimos de 100 mL de una disolución 0,500 M de propionato sódico»**: el propionato sódico es la sal CH₃CH₂COONa. En el agua se parte del todo (→): CH₃CH₂COONa → **CH₃CH₂COO⁻** + Na⁺. El Na⁺ no hace nada; el CH₃CH₂COO⁻ es la **base débil** (la pareja del ácido propiónico, CH₃CH₂COOH). mmol = 100 · 0,500 = **50 mmol de CH₃CH₂COO⁻** en el **matraz**.
- **«(M 78,08 g/mol, pKa 4,86)»**: la masa molar **no hace falta** (ya nos dan la concentración). El pKa = 4,86 es el del ácido propiónico: Ka = 10⁻⁴·⁸⁶ = **1,38·10⁻⁵**, y para la base Kb = Kw/Ka = 10⁻¹⁴ / 1,38·10⁻⁵ = **7,2·10⁻¹⁰**.
- **«y vamos añadiendo una disolución 0,9310 M de ácido clorhídrico»**: en la **bureta**, un ácido **fuerte**. Cada H₃O⁺ le **da su H** a un CH₃CH₂COO⁻, del todo (→). Ahora el pH **baja** (la curva va al revés que las del NaOH).
- **«calcula: a) El pH de la disolución inicial. b) El pH cuando se han añadido 25 mL. c) El pH en el punto de equivalencia. d) El pH cuando se han añadido 60 mL.»**: los **cuatro momentos típicos**: inicio, antes de la equivalencia (tampón), la equivalencia y pasada la equivalencia.

**Datos:** 50 mmol de CH₃CH₂COO⁻ en 100 mL · pKa 4,86 · HCl 0,9310 M. **Me piden:** el pH a 0, 25 mL, equivalencia y 60 mL.

**Antes de nada: ¿cuándo se acaba el CH₃CH₂COO⁻?**

**Reacción** CH₃CH₂COO⁻ + H₃O⁺ → CH₃CH₂COOH + H₂O

Equivalencia: 50 mmol / 0,9310 M = **53,7 mL**.

| Apartado | V (mL) | mmol H₃O⁺ | Qué hay en el matraz | Cómo saco el pH |
|---|---|---|---|---|
| **a** | 0 | 0 | solo CH₃CH₂COO⁻ | base débil (Kb) |
| **b** | 25 | 23,3 | 26,7 CH₃CH₂COO⁻ + 23,3 CH₃CH₂COOH | tampón: H-H |
| **c** | 53,7 | 50 | solo CH₃CH₂COOH | ácido débil (Ka) |
| **d** | 60 | 55,86 | CH₃CH₂COOH + sobran 5,86 H₃O⁺ | manda el fuerte |

**Lo que vamos a hacer:** a) tabla con x con la Kb (①); b) tabla y H-H (②); c) tabla, concentración y tabla con x con la Ka (③); d) tabla y el H₃O⁺ que sobra (④).

[[PLAN
a) CH₃CH₂COO⁻ 0,500 M --[① Kb · √(Kb·c) → pOH 4,72]--> !9,28
b) 50 base + 23,3 H₃O⁺ --[② tabla → 26,7 / 23,3 · H-H]--> !4,92
c) 50 CH₃CH₂COOH en 153,7 mL --[③ Ka · √(Ka·c)]--> !2,67
d) 55,86 H₃O⁺ − 50 = 5,86 --[④ ÷ 160 mL → pH]--> !1,44
]]

#### 🧪 Paso 0 · El montaje

[[IMG img/t10_P10-64_L1.svg 100%]]

#### 🧪 Apartado a · La disolución inicial

[[IMG img/t10_P10-64_L2.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** nada todavía.
- **Qué hay en el vaso:** 50 mmol de CH₃CH₂COO⁻ (propionato) en 100 mL (0,500 M) y 50 de Na⁺ (espectador: no reacciona con nada y no cuenta para el pH). El propionato es el ácido propiónico sin su H: una base.
- **La reacción:** CH₃CH₂COO⁻ + H₂O ⇌ CH₃CH₂COOH + OH⁻.
- **Por qué esta y no otra:** En el vaso no hay ningún ácido que le dé un H al CH₃CH₂COO⁻: lo único que tiene cerca es el agua, y se lo quita a ella. Como es una base **débil**, solo unos pocos lo consiguen y casi todos se quedan como estaban: por eso **⇌** (va y vuelve), no →.
- **Qué decide el pH:** el poquito de OH⁻ que fabrica esa reacción (tabla con x y la Kb) → **pH 9,28** (básico: solo hay base).

</div>

**①** Base débil sola (como el 10.3 del profesor). La reacción con el agua:

**Reacción** CH₃CH₂COO⁻ + H₂O ⇌ CH₃CH₂COOH + OH⁻

| | CH₃CH₂COO⁻ | CH₃CH₂COOH | OH⁻ |
|---|---|---|---|
| Inicio (M) | 0,500 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,500 − x** | **x** | **x** |

$$K_b = \dfrac{[\text{CH}_{3}\text{CH}_{2}\text{COOH}]\cdot[\text{OH}^{-}]}{[\text{CH}_{3}\text{CH}_{2}\text{COO}^{-}]} = \dfrac{x\cdot x}{0{,}500 - x} = 7{,}2\cdot10^{-10}$$

**¿Puedo quitar la x?** 100·Kb = 7,2·10⁻⁸, muchísimo menor que 0,500 → **sí**: se rompe tan poco que 0,500 − x ≈ 0,500.
1. Queda x²/0,500 = 7,2·10⁻¹⁰.
2. Paso el 0,500 multiplicando: x² = 7,2·10⁻¹⁰ · 0,500 = **3,6·10⁻¹⁰**.
3. Raíz: x = √(3,6·10⁻¹⁰) = **1,9·10⁻⁵ M**. Ojo: esta x es el **[OH⁻]** (la reacción suelta OH⁻).
4. pOH = −log(1,9·10⁻⁵) = **4,72**.
5. pH = 14 − 4,72 = **9,28** (el profesor pone 9,29: es redondeo).

$$[\text{OH}^-] = \sqrt{7{,}2\cdot10^{-10}\cdot0{,}500} = 1{,}9\cdot10^{-5}\ \text{M} \Rightarrow \text{pOH} = 4{,}72 \quad \text{pH} = 9{,}28$$

**¿Tiene sentido?** Una base, aunque débil → pH por encima de 7 ✔.

#### 🧪 Apartado b · 25 mL

[[IMG img/t10_P10-64_L3.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 25 mL · 0,9310 M = **23,3 mmol de H₃O⁺** (y 23,3 de Cl⁻).
- **La reacción:** CH₃CH₂COO⁻ + H₃O⁺ → CH₃CH₂COOH + H₂O.
- **Por qué pasa:** El HCl es un ácido **fuerte**: en el agua está todo roto en H₃O⁺ y Cl⁻. Cada H₃O⁺ que cae le pasa su H a un CH₃CH₂COO⁻ y lo convierte en CH₃CH₂COOH, hasta el final (**→**), hasta que se acaba uno de los dos. Hay 50 de base y 23,3 de H₃O⁺: se acaba el H₃O⁺.
- **Qué hay exactamente en el vaso ahora:** 26,7 mmol de CH₃CH₂COO⁻ (50 − 23,3) + 23,3 mmol de CH₃CH₂COOH + Na⁺ y Cl⁻ (espectador: no reacciona con nada y no cuenta para el pH), en 125 mL. H₃O⁺: 0.
- **Qué decide el pH:** Tengo a la vez el ácido y su pareja (la base): eso es un **tampón**. El pH sale con Henderson-Hasselbalch, pH = pKa + log(base/ácido): pH = 4,86 + log(26,7/23,3) = 4,86 + 0,06 = **4,92**.

</div>

**②** 25 mL · 0,9310 M = **23,3 mmol de H₃O⁺**:

| | CH₃CH₂COO⁻ | H₃O⁺ | CH₃CH₂COOH |
|---|---|---|---|
| Antes (mmol) | 50 | 23,3 | 0 |
| Reacciona | −23,3 | −23,3 | +23,3 |
| **Después** | **26,7** | **0** | **23,3** |

Quedan la base y su ácido juntos → **tampón** → H-H (base arriba, ácido abajo; los mmol valen igual que las M porque el volumen es el mismo para los dos):

$$\text{pH} = 4{,}86 + \log\dfrac{26{,}7}{23{,}3}$$

1. 26,7/23,3 = **1,15**.
2. log 1,15 = **0,06**.
3. pH = 4,86 + 0,06 = **4,92**.

**¿Tiene sentido?** Casi mitad y mitad → pH casi igual al pKa (4,86), un pelín por encima porque hay algo más de base ✔.

#### 🧪 Apartado c · La equivalencia (53,7 mL)

[[IMG img/t10_P10-64_L4.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 53,7 mL · 0,9310 M = **50 mmol de H₃O⁺**: uno por cada propionato. **Equivalencia**.
- **Qué hay exactamente en el vaso ahora:** **solo CH₃CH₂COOH**: 50 mmol, con Na⁺ y Cl⁻ (espectador: no reacciona con nada y no cuenta para el pH), en 153,7 mL (0,325 M). CH₃CH₂COO⁻: 0. H₃O⁺ del HCl: 0.
- **La reacción que queda:** CH₃CH₂COOH + H₂O ⇌ CH₃CH₂COO⁻ + H₃O⁺.
- **Por qué esta:** Todo el propionato se ha convertido en ácido propiónico. No queda base, así que el ácido solo puede darle el H al agua. Ácido **débil** → poquito (**⇌**).
- **Qué decide el pH:** el H₃O⁺ que fabrica, con la Ka → **pH 2,67** (ácido).

</div>

**③** Han entrado 50 mmol de H₃O⁺: todos los CH₃CH₂COO⁻ pasan a CH₃CH₂COOH:

| | CH₃CH₂COO⁻ | H₃O⁺ | CH₃CH₂COOH |
|---|---|---|---|
| Antes (mmol) | 50 | 50 | 0 |
| Reacciona | −50 | −50 | +50 |
| **Después** | **0** | **0** | **50** |

Solo queda el **ácido débil**. Volumen: 100 + 53,7 = **153,7 mL** → c = 50 / 153,7 = **0,325 M**.

**Reacción** CH₃CH₂COOH + H₂O ⇌ CH₃CH₂COO⁻ + H₃O⁺

| | CH₃CH₂COOH | CH₃CH₂COO⁻ | H₃O⁺ |
|---|---|---|---|
| Inicio (M) | 0,325 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,325 − x** | **x** | **x** |

$$K_a = \dfrac{[\text{CH}_{3}\text{CH}_{2}\text{COO}^{-}]\cdot[\text{H}_{3}\text{O}^{+}]}{[\text{CH}_{3}\text{CH}_{2}\text{COOH}]} = \dfrac{x\cdot x}{0{,}325 - x} = 1{,}38\cdot10^{-5}$$

**¿Puedo quitar la x?** 100·Ka = 1,38·10⁻³, mucho menor que 0,325 → **sí**.
1. x² = 1,38·10⁻⁵ · 0,325 = **4,49·10⁻⁶**.
2. x = √(4,49·10⁻⁶) = **2,12·10⁻³ M** = [H₃O⁺].
3. pH = −log(2,12·10⁻³) = **2,67**.

$$[\text{H}_3\text{O}^+] = \sqrt{1{,}38\cdot10^{-5}\cdot0{,}325} = 2{,}12\cdot10^{-3}\ \text{M} \Rightarrow \text{pH} = 2{,}67$$

**¿Tiene sentido?** Base débil + ácido fuerte → en la equivalencia queda un ácido → equivalencia **ácida** ✔.

#### 🧪 Apartado d · 60 mL: me paso

[[IMG img/t10_P10-64_L5.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 60 mL · 0,9310 M = **55,86 mmol de H₃O⁺**: 50 se gastaron con el propionato y **sobran 5,86**.
- **Qué hay exactamente en el vaso ahora:** 50 mmol de CH₃CH₂COOH + **5,86 mmol de H₃O⁺ libre** + Na⁺ y Cl⁻ (espectador: no reacciona con nada y no cuenta para el pH), en 160 mL. CH₃CH₂COO⁻: 0.
- **Por qué el pH ya no lo decide ningún débil:** Ya no queda CH₃CH₂COO⁻ para comerse el H₃O⁺: el que cae se queda **libre**. También está el CH₃CH₂COOH, que suelta un poquito de H₃O⁺, pero es una miseria al lado del H₃O⁺ que sobra del HCl: **manda el fuerte**.
- **Qué decide el pH:** [H₃O⁺] = 5,86/160 = 0,0366 M → **pH 1,44**.

</div>

**④** 60 mL · 0,9310 M = **55,86 mmol de H₃O⁺**:

| | CH₃CH₂COO⁻ | H₃O⁺ | CH₃CH₂COOH |
|---|---|---|---|
| Antes (mmol) | 50 | 55,86 | 0 |
| Reacciona | −50 | −50 | +50 |
| **Después** | **0** | **5,86** | **50** |

**Sobra ácido fuerte** y manda él (el poquito de H₃O⁺ que daría el CH₃CH₂COOH no se nota al lado):
1. Volumen: 100 + 60 = **160 mL**.
2. [H₃O⁺] = 5,86 / 160 = **0,0366 M**.
3. pH = −log(0,0366) = **1,44**.

**¿Tiene sentido?** Pasado el salto, el pH cae por debajo del de la equivalencia (2,67) ✔.

**Resultado: a) 9,28 (prof. 9,29) · b) 4,92 · c) 2,67 · d) 1,44** ✔

**Lo que tienes que llevarte:**
- **Sal de ácido débil + HCl** = base débil valorada: equivalencia **ácida**.
- Base débil valorada con ácido fuerte: lo mismo que al revés — inicio con Kb, tampón con H-H, equivalencia con la Ka del ácido que se forma, después manda el H₃O⁺ que sobra.

##### P10-65 · Convocatoria de diciembre, 10 de diciembre de 2012 (ej. 3) · (HOCH₂)₃CNH₂ con HCl 0,250 M

[[SOL 27:69-178]]

[[IMG img/t10_P10-65.svg 100%]]

### Los detalles del enunciado

- **«Calcula de pH de una disolución que contiene 100 mL de Tris (2-amino-2-hidroximetilpropan-1,3-diol) 0,100 M»**: «Tris» es el nombre corto del **(HOCH₂)₃CNH₂**, el mismo del P10-48. El nombre largo entre paréntesis es su nombre oficial y no hace falta para nada. Lo que importa es el final **–NH₂**, como el amoníaco: ese N **coge un H⁺**, así que es una **base débil**. Cuando lo coge pasa a **(HOCH₂)₃CNH₃⁺**, su ácido. mmol = 100 · 0,100 = **10 mmol de (HOCH₂)₃CNH₂** en el **matraz**.
- **«en las siguientes condiciones: a) Disolución inicial»**: el Tris solo, sin nada de HCl.
- **«b) Después de añadir 20,0 mL de HCl 0,250 M»**: el HCl es un ácido **fuerte**: cada H₃O⁺ le **da su H** al Tris, del todo (→). 20,0 · 0,250 = **5 mmol**: **justo la mitad** de los 10.
- **«c) Después de añadir 40 mL de HCl 0,250 M»**: 40 · 0,250 = **10 mmol**: llega para todos los Tris → **equivalencia**.
- **«pKb = 8,1»**: Kb = 10⁻⁸·¹ = **7,9·10⁻⁹**. Para su ácido: pKa = 14 − 8,1 = **5,9**, así que Ka = 10⁻⁵·⁹ = **1,26·10⁻⁶**. ⚠️ El Tris de verdad tiene un pKb de unos 5,9 (pKa de unos 8,1, como en otros problemas del tema): parece que aquí se han cambiado los números. Aun así, **manda el del enunciado**, y con él salen las soluciones del profesor.

**Datos:** 10 mmol de (HOCH₂)₃CNH₂ en 100 mL · pKb 8,1 (pKa 5,9) · HCl 0,250 M. **Me piden:** el pH a 0, 20 y 40 mL.

**Antes de nada: ¿cuándo se acaba el Tris?**

**Reacción** (HOCH₂)₃CNH₂ + H₃O⁺ → (HOCH₂)₃CNH₃⁺ + H₂O

Equivalencia: 10 mmol / 0,250 M = **40 mL**.

| Apartado | V (mL) | mmol H₃O⁺ | Qué hay en el matraz | Cómo saco el pH |
|---|---|---|---|---|
| **a** | 0 | 0 | solo (HOCH₂)₃CNH₂ | base débil (Kb) |
| **b** | 20 | 5 | 5 (HOCH₂)₃CNH₂ + 5 (HOCH₂)₃CNH₃⁺ | tampón mitad y mitad: pH = pKa |
| **c** | 40 | 10 | solo (HOCH₂)₃CNH₃⁺ | ácido débil (Ka) |

**Lo que vamos a hacer:**
- a) Tabla con x usando la Kb (①).
- b) Tabla y H-H, que con mitad y mitad da el pKa (②).
- c) Tabla, concentración y tabla con x usando la Ka (③).

[[PLAN
a) (HOCH₂)₃CNH₂ 0,100 M --[① Kb · √(Kb·c) → pOH 4,55]--> !9,45
b) 10 base + 5 H₃O⁺ --[② tabla → 5 / 5 · H-H]--> !5,90
c) 10 (HOCH₂)₃CNH₃⁺ en 140 mL --[③ Ka · √(Ka·c)]--> !3,52
]]

#### 🧪 Paso 0 · El montaje

[[IMG img/t10_P10-65_L1.svg 100%]]

#### 🧪 Apartado a · La disolución inicial

[[IMG img/t10_P10-65_L2.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** nada todavía.
- **Qué hay en el vaso:** 10 mmol de (HOCH₂)₃CNH₂ (Tris) en 100 mL (0,100 M). Nada más.
- **La reacción:** (HOCH₂)₃CNH₂ + H₂O ⇌ (HOCH₂)₃CNH₃⁺ + OH⁻.
- **Por qué esta y no otra:** En el vaso no hay ningún ácido que le dé un H al (HOCH₂)₃CNH₂: lo único que tiene cerca es el agua, y se lo quita a ella. Como es una base **débil**, solo unos pocos lo consiguen y casi todos se quedan como estaban: por eso **⇌** (va y vuelve), no →.
- **Qué decide el pH:** el poquito de OH⁻ que fabrica esa reacción (tabla con x y la Kb) → **pH 9,45** (básico: solo hay base).

</div>

**①** Base débil sola (como el 10.3 del profesor):

**Reacción** (HOCH₂)₃CNH₂ + H₂O ⇌ (HOCH₂)₃CNH₃⁺ + OH⁻

| | (HOCH₂)₃CNH₂ | (HOCH₂)₃CNH₃⁺ | OH⁻ |
|---|---|---|---|
| Inicio (M) | 0,100 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,100 − x** | **x** | **x** |

$$K_b = \dfrac{[\text{(HOCH}_{2}\text{)}_{3}\text{CNH}_{3}^{+}]\cdot[\text{OH}^{-}]}{[\text{(HOCH}_{2}\text{)}_{3}\text{CNH}_{2}]} = \dfrac{x\cdot x}{0{,}100 - x} = 7{,}9\cdot10^{-9}$$

**¿Puedo quitar la x?** 100·Kb = 7,9·10⁻⁷, muchísimo menor que 0,100. Así que **sí**: 0,100 − x ≈ 0,100.
1. Queda x²/0,100 = 7,9·10⁻⁹.
2. Paso el 0,100 multiplicando: x² = 7,9·10⁻⁹ · 0,100 = **7,9·10⁻¹⁰**.
3. Raíz: x = √(7,9·10⁻¹⁰) = **2,8·10⁻⁵ M**. Esta x es el **[OH⁻]**.
4. pOH = −log(2,8·10⁻⁵) = **4,55**.
5. pH = 14 − 4,55 = **9,45**.

$$[\text{OH}^-] = \sqrt{7{,}9\cdot10^{-9}\cdot0{,}100} = 2{,}8\cdot10^{-5}\ \text{M} \Rightarrow \text{pOH} = 4{,}55 \quad \text{pH} = 9{,}45$$

**¿Tiene sentido?** Es una base, así que el pH tiene que quedar por encima de 7 ✔.

#### 🧪 Apartado b · 20 mL: justo la mitad

[[IMG img/t10_P10-65_L3.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 20 mL · 0,250 M = **5 mmol de H₃O⁺** (y 5 de Cl⁻), la mitad del Tris.
- **La reacción:** (HOCH₂)₃CNH₂ + H₃O⁺ → (HOCH₂)₃CNH₃⁺ + H₂O.
- **Por qué pasa:** El HCl es un ácido **fuerte**: en el agua está todo roto en H₃O⁺ y Cl⁻. Cada H₃O⁺ que cae le pasa su H a un (HOCH₂)₃CNH₂ y lo convierte en (HOCH₂)₃CNH₃⁺, hasta el final (**→**), hasta que se acaba uno de los dos. Hay 10 de Tris y 5 de H₃O⁺: se acaba el H₃O⁺.
- **Qué hay exactamente en el vaso ahora:** 5 mmol de (HOCH₂)₃CNH₂ + 5 mmol de (HOCH₂)₃CNH₃⁺ + Cl⁻ (espectador: no reacciona con nada y no cuenta para el pH), en 120 mL. H₃O⁺: 0.
- **Qué decide el pH:** Tengo a la vez el ácido y su pareja (la base): eso es un **tampón**. El pH sale con Henderson-Hasselbalch, pH = pKa + log(base/ácido): pH = 5,9 + log(5/5) = **5,90** (el pKa).

</div>

**②** 20,0 mL · 0,250 M = **5 mmol de H₃O⁺**:

| | (HOCH₂)₃CNH₂ | H₃O⁺ | (HOCH₂)₃CNH₃⁺ |
|---|---|---|---|
| Antes (mmol) | 10 | 5 | 0 |
| Reacciona | −5 | −5 | +5 |
| **Después** | **5** | **0** | **5** |

Quedan la base y su ácido juntos, así que es un **tampón** y uso H-H:

$$\text{pH} = 5{,}9 + \log\dfrac{5}{5}$$

1. 5/5 = **1**.
2. log 1 = **0** (porque 10⁰ = 1).
3. pH = 5,9 + 0 = **5,90**, que es justo el pKa.

**Truco que sale de aquí:** si has echado **justo la mitad** del volumen de equivalencia (20 de 40 mL), queda mitad base y mitad ácido. Entonces **pH = pKa, sin cuentas**.

#### 🧪 Apartado c · 40 mL: la equivalencia

[[IMG img/t10_P10-65_L4.svg 100%]]

<div class="punto" markdown="1">

**🔍 Qué está pasando en este punto, despacio**

- **Qué he echado con la bureta:** 40 mL · 0,250 M = **10 mmol de H₃O⁺**: uno por cada Tris. **Equivalencia**.
- **Qué hay exactamente en el vaso ahora:** **solo (HOCH₂)₃CNH₃⁺**: 10 mmol, con Cl⁻ (espectador: no reacciona con nada y no cuenta para el pH), en 140 mL (0,0714 M). (HOCH₂)₃CNH₂: 0. H₃O⁺ del HCl: 0.
- **La reacción que queda:** (HOCH₂)₃CNH₃⁺ + H₂O ⇌ (HOCH₂)₃CNH₂ + H₃O⁺.
- **Por qué esta:** El (HOCH₂)₃CNH₃⁺ es el Tris con un H de más: puede soltarlo. No queda base, así que se lo da al agua. Ácido **débil** → poquito (**⇌**).
- **Qué decide el pH:** el H₃O⁺ que fabrica, con Ka = Kw/Kb → **pH 3,52** (ácido).

</div>

**③** Entran 10 mmol de H₃O⁺, así que todo el Tris pasa a su ácido:

| | (HOCH₂)₃CNH₂ | H₃O⁺ | (HOCH₂)₃CNH₃⁺ |
|---|---|---|---|
| Antes (mmol) | 10 | 10 | 0 |
| Reacciona | −10 | −10 | +10 |
| **Después** | **0** | **0** | **10** |

Solo queda el **ácido débil** (HOCH₂)₃CNH₃⁺, con su Cl⁻, que no hace nada. Volumen: 100 + 40 = **140 mL**, así que c = 10 / 140 = **0,0714 M**.

**Reacción** (HOCH₂)₃CNH₃⁺ + H₂O ⇌ (HOCH₂)₃CNH₂ + H₃O⁺

| | (HOCH₂)₃CNH₃⁺ | (HOCH₂)₃CNH₂ | H₃O⁺ |
|---|---|---|---|
| Inicio (M) | 0,0714 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,0714 − x** | **x** | **x** |

$$K_a = \dfrac{[\text{(HOCH}_{2}\text{)}_{3}\text{CNH}_{2}]\cdot[\text{H}_{3}\text{O}^{+}]}{[\text{(HOCH}_{2}\text{)}_{3}\text{CNH}_{3}^{+}]} = \dfrac{x\cdot x}{0{,}0714 - x} = 1{,}26\cdot10^{-6}$$

**¿Puedo quitar la x?** 100·Ka = 1,26·10⁻⁴, mucho menor que 0,0714. Así que **sí**.
1. x² = 1,26·10⁻⁶ · 0,0714 = **9,0·10⁻⁸**.
2. x = √(9,0·10⁻⁸) = **3,0·10⁻⁴ M**, que es el [H₃O⁺].
3. pH = −log(3,0·10⁻⁴) = **3,52**.

$$[\text{H}_3\text{O}^+] = \sqrt{1{,}26\cdot10^{-6}\cdot0{,}0714} = 3{,}0\cdot10^{-4}\ \text{M} \Rightarrow \text{pH} = 3{,}52$$

**¿Tiene sentido?** Base débil + ácido fuerte: en la equivalencia queda un ácido, así que la equivalencia es **ácida** ✔.

**Resultado: a) 9,45 · b) 5,90 · c) 3,52** (igual que el profesor ✔)

**Lo que tienes que llevarte:**
- **Si te piden un volumen que es justo la mitad de V_eq, el pH es el pKa: sin cuentas.**
- Base débil + ácido fuerte: inicio con Kb, a mitad de camino pH = pKa, en la equivalencia queda el ácido débil (Ka) y el pH es ácido.

