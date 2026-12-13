# Problemas del Tema 10, por tipo

## Tipo A · El pH de UNA disolución (y todas sus especies)

**Cómo reconocerlo:** en el vaso hay **una sola sustancia** (un ácido, una base o una sal) disuelta en agua, o dos cosas que reaccionan y dejan **una sola** (P10-2). Te piden el **pH**, el **grado de disociación**, las **concentraciones de todas las especies**, o la **Ka** a partir de una propiedad coligativa.

### La teoría que necesitas para este tipo (explicada desde cero)

Todo el tipo A se resuelve con **una pregunta**: **¿qué hay en el vaso?** Según la respuesta, la fórmula es una u otra.

[[IMG img/t10_TA_receta.svg 100%]]

#### Paso 0 · Lo mínimo para entender ácidos y bases, desde cero

**Antes de nada:** este tema es el **Tema 9 aplicado a los ácidos**. Si no tienes claro qué es un equilibrio o qué es una K, lee primero el **Paso 0 y el Paso 1 del Tipo A del Tema 9** (las dos salas con personas). Aquí lo doy por visto, pero lo repito con números cada vez que sale.

**① Iones: átomos con carga.**

[[IMG img/t10_Z10_iones.svg 100%]]

- Un átomo tiene **cargas positivas** (en el centro) y **negativas** (los electrones, alrededor), las mismas: en total, **cero**.
- Si **pierde** un electrón, le sobra carga positiva: es un **catión** (Na⁺, K⁺). Si **gana** uno, le sobra negativa: es un **anión** (Cl⁻). El **+** o el **−** de arriba dice la carga.
- Las **sales** (NaCl, KNO₃…) están hechas de iones. Al echarlas en agua, el agua **las separa** en sus iones: **NaCl → Na⁺ + Cl⁻**.
- El **H⁺** es un hidrógeno que ha perdido su único electrón: un protón suelto. En agua nunca va solo: se pega a una molécula de agua y forma **H₃O⁺** (ion hidronio). Por eso **«H⁺» y «H₃O⁺» se usan como si fueran lo mismo**.
- El **OH⁻** (ion hidróxido) es un agua a la que le falta un H⁺.

> **H₃O⁺ es lo que hace ÁCIDA una disolución** (el limón, el vinagre). **OH⁻ es lo que la hace BÁSICA** (la lejía, el jabón). Si se juntan, se anulan y forman agua: H₃O⁺ + OH⁻ → 2 H₂O.

**② Qué es un ácido y qué es una base (Brønsted, diap. 5-7).**

[[IMG img/t10_Z10_pasamanos.svg 100%]]

Piensa en el H⁺ como **una pelota** que se pasan las moléculas:
- **Ácido = el que DA un H⁺.** Al echar un ácido HA en agua, le pasa su H⁺ al agua: **HA + H₂O → A⁻ + H₃O⁺**. Aparece H₃O⁺: la disolución se vuelve **ácida**.
- **Base = la que COGE un H⁺.** El amoníaco (NH₃) le quita un H⁺ al agua: **NH₃ + H₂O → NH₄⁺ + OH⁻**. Al agua le falta un H⁺ y queda OH⁻: la disolución se vuelve **básica**. ¡El NH₃ no tiene ningún OH⁻ dentro! Lo «fabrica» quitándole un H⁺ al agua.
- **Lo que queda después de pasar la pelota** también cuenta:
  - El **A⁻** es el ácido sin su H⁺: **podría volver a cogerlo**, así que es una base. Se llama **base conjugada** del HA («conjugado» = su pareja).
  - El **NH₄⁺** es la base con el H⁺ que cogió: **podría volver a soltarlo**, así que es un ácido. Es el **ácido conjugado** del NH₃.
  - Cada pareja (HA/A⁻, NH₄⁺/NH₃) se diferencia **solo en un H⁺**: es un **par conjugado**.
- **El agua puede hacer las dos cosas:** coge el H⁺ del ácido y le da uno al NH₃. Se dice que es **anfótera** («las dos cosas»). Igual que el HCO₃⁻ o el HSO₃⁻ de los problemas P10-5 y P10-10: tienen un H⁺ que pueden soltar **y** pueden coger otro.

⚠️ **La primera idea de ácido (Arrhenius, diap. 3-4)** decía: ácido = suelta H⁺; base = suelta OH⁻ (como la NaOH → Na⁺ + OH⁻). Funciona para el HCl y la NaOH, pero **no explica el NH₃**, que no tiene OH⁻. Por eso se usa la de Brønsted (dar/coger H⁺), que vale para todo.

[[IMG img/t10_T_bronsted.svg 100%]]

**③ El agua y el pH (diap. 8-10).**

Hasta el agua pura se pasa la pelota a sí misma, muy poquito: **H₂O + H₂O ⇌ H₃O⁺ + OH⁻**. Es un equilibrio del Tema 9, con su K, que aquí se llama **Kw** (w de *water*, agua):

$$K_w = [\text{H}_3\text{O}^+]\,[\text{OH}^-] = 1{,}0\cdot 10^{-14} \quad (25\ ^\circ\text{C})$$

(El agua es un líquido puro, así que **no entra** en la K, como en el Tema 9.)
- En agua pura hay lo mismo de los dos: [H₃O⁺] = [OH⁻] = 10⁻⁷ M (porque 10⁻⁷ · 10⁻⁷ = 10⁻¹⁴).
- **Se cumple siempre, en cualquier disolución acuosa:** si echo un ácido y sube el H₃O⁺, el OH⁻ baja para que el producto siga siendo 10⁻¹⁴. **Si sé uno, sé el otro:** [OH⁻] = 10⁻¹⁴ / [H₃O⁺].
- **Ejemplo:** [H₃O⁺] = 10⁻³ M → [OH⁻] = 10⁻¹⁴/10⁻³ = 10⁻¹¹ M.

**El pH** es una forma cómoda de decir cuánto H₃O⁺ hay, **contando ceros**:

[[IMG img/t10_Z10_ph.svg 100%]]

$$\text{pH} = -\log[\text{H}_3\text{O}^+]$$

- [H₃O⁺] = 0,001 M = 10⁻³ → **pH = 3**. El «menos» del log es para que salga un número positivo.
- **pH < 7: ácido** · **pH = 7: neutro** (agua pura) · **pH > 7: básico**.
- **Ojo, es al revés de lo que parece:** **más pH = menos ácido**. Y **cada unidad de pH es 10 veces más (o menos) H₃O⁺**: pH 3 tiene 10 veces más H₃O⁺ que pH 4.
- Lo mismo con el OH⁻: **pOH = −log[OH⁻]**, y como [H₃O⁺]·[OH⁻] = 10⁻¹⁴, **pH + pOH = 14**.
- **Ejemplo con números no redondos** (P10-5): pH 4,54 → [H₃O⁺] = 10^(−4,54) = 2,9·10⁻⁵ M → [OH⁻] = 10⁻¹⁴ / 2,9·10⁻⁵ = 3,5·10⁻¹⁰ M.

[[IMG img/t10_T_escala.svg 100%]]

#### Paso 1 · Fuerte o débil: ¿se rompe todo o un poco? (diap. 11-16)

Aquí vuelven **las salas del Tema 9**. Echo 100 moléculas de ácido en agua. La «sala A» son las moléculas **sin romper** (HA) y la «sala B», las **rotas** (A⁻ + H₃O⁺):

[[IMG img/t10_Z10_salas.svg 100%]]

- **Ácido fuerte** (HCl, HNO₃, H₂SO₄ el primer H) y **base fuerte** (NaOH, KOH): la puerta es **de solo ida**. Se rompen **todas** y ninguna vuelve. No hay equilibrio: se escribe **→**.
  - **Cuenta:** [H₃O⁺] = la concentración que echo. **HCl 0,010 M → [H₃O⁺] = 0,010 = 10⁻² → pH 2.** Con NaOH 0,010 M: [OH⁻] = 10⁻² → pOH 2 → pH 12.
- **Ácido débil** (acético, fórmico, el de casi todos los problemas) y **base débil** (NH₃, aminas): la puerta va en los dos sentidos, pero **casi todas vuelven**. Se rompen **muy pocas** (en el acético 0,10 M, solo 1 de cada 75). Es un **equilibrio** (⇌) del Tema 9, con su K.

**La K de un ácido se llama Ka** (de «ácido»). Es la K del Tema 9 escrita para esta reacción: productos arriba, reactivos abajo, y el agua (líquido puro) no entra:

$$\text{HA} + \text{H}_2\text{O} \rightleftharpoons \text{A}^- + \text{H}_3\text{O}^+ \qquad K_a = \dfrac{[\text{A}^-]\,[\text{H}_3\text{O}^+]}{[\text{HA}]}$$

- **Ka pequeña = se rompe poco = ácido débil.** Acético: Ka = 1,8·10⁻⁵ (0,000018: pequeñísima).
- Para una base es igual, y su K se llama **Kb**: B + H₂O ⇌ BH⁺ + OH⁻, Kb = [BH⁺][OH⁻]/[B].
- Como las K son números feos, se usa el **pKa = −log Ka** (igual que el pH). Acético: pKa = −log(1,8·10⁻⁵) = **4,74**. **Cuanto más pequeño el pKa, más fuerte el ácido.**

[[IMG img/t10_T_fuerza.svg 100%]]

**Cuánto se rompe: el grado de disociación α (diap. 16).** Es la «α» del Tema 9: α = [H₃O⁺]/c (en %, × 100). **Cuanto más diluido, más se rompe.** En el P10-1 (bromoacético 0,0500 M) se rompe el **14,6 %**; en el P10-3, el **32 %**; el acético 0,10 M, solo el 1,3 %.

<div class="preg-aviso">🎓 <b>Pregunta de teoría de examen</b> · sale de lo que acabas de hacer</div>

##### T10-2.1 · Segundo parcial, 19 de diciembre de 2024 (ej. 1b) · El pH de un ácido fuerte concentrado

[[SOL|Pregunta del examen| 177:255-310]]

[[IMG img/t10_Q_fuerte.svg 100%]]

**Lo que te preguntan:** en el Paso 1 acabas de ver que con un ácido fuerte **[H₃O⁺] = c**. Pero si lo mides con el pH-metro en una disolución **concentrada**, no sale −log c. ¿Por qué? ¿Sale mayor o menor?

**Respuesta:** porque el pH-metro mide la **actividad** de los H₃O⁺, no su concentración (Tema 8). En una disolución concentrada la actividad es **menor** que la concentración, así que el **pH medido sale mayor** que el calculado.

**Míralo en el dibujo:**
1. **En el papel** (fotograma 1): HCl 1,0 M → se rompe todo → [H₃O⁺] = 1,0 M → pH = 0.
2. **En el vaso de verdad** (fotograma 2): hay tantos iones que cada H₃O⁺ va rodeado de Cl⁻ que lo frenan (atmósfera iónica). «Actúa» como si hubiera menos: a = γ·c, con γ < 1.
3. **Con el logaritmo:** −log 0,8 = 0,10 > 0. El pH sale **más grande**: se comporta como algo **menos ácido** de lo que dice el papel. (También está en el Tema 8, ficha T8-7.7.)

#### Paso 2 · Un ácido débil: la película

[[IMG img/t10_TA_pelicula.svg 100%]]

1. **Lo que echo:** c mol/L de HA. Aún no se ha roto nada.
2. **Se rompe un poco:** cada HA que se rompe da **un A⁻ y un H₃O⁺**. Si se rompen x: quedan c − x de HA y salen x y x.
3. **Equilibrio:** se cumple la Ka con esa fila:

$$K_a = \dfrac{x\cdot x}{c - x}$$

**La pregunta del atajo** (diap. 12). La ecuación tiene una x abajo (c − x) que complica las cuentas. Pero como un ácido débil se rompe **muy poco**, x es pequeñísimo comparado con c: si tengo 0,10 M y se rompen 0,0013, quedan 0,0987, **casi lo mismo** que 0,10. Así que puedo cambiar c − x por c. ¿Cuándo vale? **Si c es más de 100 veces mayor que la Ka.** Entonces:

$$x = \sqrt{K_a\cdot c}$$

(Sale de x²/c = Ka → x² = Ka·c → raíz cuadrada.) Si no vale el atajo, **ecuación de segundo grado** (x² + Ka·x − Ka·c = 0), con la fórmula de las matemáticas.

**Ejemplo con números:** acético 0,10 M, Ka = 1,8·10⁻⁵. 100·Ka = 0,0018 < 0,10 → atajo: x = √(1,8·10⁻⁶) = 1,34·10⁻³ M → **pH 2,87**. α = 1,34·10⁻³/0,10 = 1,3 % (< 5 %, el atajo era bueno).

#### Paso 3 · Una base débil: lo mismo, pero con OH⁻

B + H₂O ⇌ BH⁺ + OH⁻. Misma tabla y misma fórmula, pero **x es [OH⁻]**: saco el pOH y luego **pH = 14 − pOH**.

**Ejemplo:** NH₃ 0,10 M, Kb = 1,8·10⁻⁵ → x = 1,34·10⁻³ M de OH⁻ → pOH 2,87 → **pH 11,13**.

#### Paso 4 · Una sal: ¿qué ion hace algo?

Una sal se separa entera en sus iones (NaCl → Na⁺ + Cl⁻). Algunos de esos iones **reaccionan con el agua** pasándose la pelota (H⁺): a eso se le llama **hidrólisis** («romper el agua»). Para saber quién lo hace, pregunto a cada ion **de dónde viene** (diap. 19-20):
- Na⁺, K⁺, Cl⁻, NO₃⁻ vienen de **fuertes** (NaOH, KOH, HCl, HNO₃). Piensa en el Cl⁻: es lo que queda del HCl, que suelta su H⁺ **siempre** (puerta de solo ida). Así que el Cl⁻ **nunca** vuelve a coger un H⁺. No hacen nada: son **espectadores** (miran).
- En cambio, el ion que viene de un **débil** sí que hace algo, porque su pareja es un equilibrio (puerta de ida y vuelta):
- **El anión de un ácido débil** (HCOO⁻, AcO⁻, CO₃²⁻) **es una base débil**. Su Kb = Kw/Ka.
- **El catión de una base débil** (NH₄⁺) **es un ácido débil**. Su Ka = Kw/Kb.

**Ejemplo:** formiato potásico 0,250 M (pKa del fórmico = 3,74). El K⁺ no hace nada; el HCOO⁻ es una base con pKb = 14 − 3,74 = 10,26 → x = √(10⁻¹⁰·²⁶ · 0,250) = 3,7·10⁻⁶ M de OH⁻ → **pH 8,57** (P10-9).

[[IMG img/t10_T_hidrolisis.svg 100%]]

**La regla de las sales (diap. 19-20)**, mirando de qué ácido y de qué base viene cada ion:

| La sal viene de… | Ejemplo | ¿Quién hidroliza? | pH | Problema donde sale |
|---|---|---|---|---|
| ácido fuerte + base fuerte | NaCl, KNO₃ | nadie | 7 | (el NaCl del P10-11) |
| ácido débil + base fuerte | HCOOK, AcONa | el anión coge H⁺ | > 7 | P10-9: 8,57 |
| ácido fuerte + base débil | NH₄Cl | el catión da H⁺ | < 7 | P10-42: 4,78 |
| ácido débil + base débil | acetato de amonio | los dos | depende de Ka y Kb | pregunta al final del tipo A |

**La K del ion** se saca de su pareja: **Ka · Kb = Kw = 10⁻¹⁴**, o con logaritmos, **pKa + pKb = 14** (diap. 19). ⚠️ (Por qué: si sumas la reacción del ácido y la de su base conjugada, sale la del agua; y sumar reacciones es multiplicar sus K, Paso 3 del Tipo A del Tema 9.) **En la práctica:** ¿me dan el pKa del acético (4,74) y tengo acetato? Su pKb = 14 − 4,74 = 9,26.

#### Paso 5 · Varios H: polipróticos y anfóteros

- **Poliprótico** = ácido con **varios H** que puede soltar, uno detrás de otro (H₂A tiene 2; H₃PO₄, 3). Cada H tiene su Ka (Ka1, Ka2, Ka3), y cada una mucho más pequeña que la anterior (cuesta más soltar el segundo).
- **H₂A, H₃PO₄** (polipróticos): **solo la 1.ª Ka da el pH** (diap. 18), porque el segundo H casi no se suelta. Y la última especie sale igual a la Ka siguiente: en un H₂A, **[A²⁻] = Ka2**.
- **HA⁻ de un poliprótico** (HCO₃⁻, HSO₃⁻, H₂PO₄⁻, HOx⁻): puede **dar** un H⁺ y puede **cogerlo**. Es **anfótero**: **pH = (pKa1 + pKa2)/2** (diap. 38), sin importar la concentración.

**Recuerda en tres líneas:**
1. **¿Qué hay en el vaso?** Fuerte → c. Débil → tabla con Ka o Kb. Sal → mira qué ion hace algo.
2. **Atajo** x = √(K·c) si c > 100·K; si no, segundo grado.
3. **Varios H:** solo cuenta la 1.ª Ka; el anfótero, media de los pKa.

### Antes de los problemas: las herramientas de cálculo

No es química nueva: son las cuentas que vas a hacer en todos los problemas del tipo.

**1. Pasar de pK a K y de K a pK** (calculadora): Ka = 10^(−pKa); pKa = −log Ka. Ejemplo: pKa 4,74 → Ka = 10⁻⁴·⁷⁴ = 1,82·10⁻⁵.

**2. Kw, el puente entre ácido y base:**

$$K_a \cdot K_b = 10^{-14} \qquad pK_a + pK_b = 14 \qquad [\text{OH}^-] = \dfrac{10^{-14}}{[\text{H}_3\text{O}^+]}$$

**3. La ecuación de segundo grado** (cuando no vale el atajo):

$$x = \dfrac{-K + \sqrt{K^2 + 4\,K\,c}}{2}$$

**4. De gramos a molaridad:** c = (g / M) / V(L). Ejemplo: 1,00 g de Na₂CO₃ (M = 105,99) en 0,100 L → 0,00943 mol / 0,100 L = 0,0943 M.

**5. Presión osmótica y crioscopia (Tema 8)** — muchos problemas de este tipo la piden. El profesor quiere que **no uses la «i»**: escribe los equilibrios y suma las especies.
- **Escribo las reacciones:** la sal se disocia entera (NaA → Na⁺ + A⁻); el débil, en parte (HA ⇌ A⁻ + H₃O⁺, con su tabla).
- **Saco la concentración de cada especie** en el equilibrio: [HA] = c − x, [A⁻] = x, [H₃O⁺] = x, [Na⁺] = c…
- **c_total = la suma** de todas (las moléculas sin romper **y** los iones). En un ácido débil: (c − x) + x + x = **c + x**.
- Π = c_total · R · T, con R = 0,08206 atm·L/(mol·K), la constante de los gases, y T en kelvin.
- ΔTf = Kf · m_total. Si la disolución es diluida y su densidad es la del agua, **m ≈ M**.

### La historia, momento a momento

1. **Lo que echo.** Leo qué sustancia hay y cuánta (si me dan gramos, a mol/L). Si me echan **dos** cosas y una es fuerte, primero las **hago reaccionar** del todo (como en P10-2) y me quedo con lo que sobra.
2. **¿Qué hace en el agua?** Me pregunto si es fuerte o débil, ácido o base, o un ion que hidroliza, o un anfótero. **Esta es la decisión del problema.**
3. **El equilibrio.** Si es débil: tabla, K, x. Con x saco el pH y, si me piden, las demás especies (las que salen de la 2.ª o 3.ª Ka se calculan **metiendo** las del 1.er equilibrio en esas K).

**Qué pienso en cada momento:**
- En **lo que echo**: ¿me dan pKa o pKb? ¿de quién? (el pKb del NH₃ no es el pKa del NH₄⁺: hay que restar de 14).
- En **qué hace**: ¿el ion que me queda **da** H⁺, lo **coge**, o las **dos** cosas?
- En **el equilibrio**: ¿puedo usar el atajo (c > 100·K)? ¿El resultado es razonable (ácido < 7, base > 7)?

[[PLAN
lo que echo --[① ¿fuerte, débil, sal, anfótero?]--> qué especie hace algo --[② tabla con Ka ó Kb (atajo si c > 100·K)]--> x --[③ −log]--> !pH
x --[④ en las otras K]--> !las demás especies
[cada especie] --[⑤ suma × R·T  ó  × Kf]--> !Π ó Tf
]]

##### P10-1 · 2ª convocatoria, 11 de septiembre de 2020 (ej. 6) y 3ª convocatoria, 1 de diciembre de 2020 (ej. 6) · Ácido bromoacético: punto de congelación y Π

[[SOL 123:553-651]]

[[IMG img/t10_P10-1.svg 100%]]

⚠️ **Viene del Tema 8** (era el P8-15): mezcla un ácido débil (este tema) con dos propiedades coligativas (Tema 8). La parte de coligativas está explicada entera para que te sirva de **repaso del Tema 8**.

### Los detalles del enunciado

- **«El ácido bromoacético, BrCH₂COOH»**: un ácido acético con un Br. Suelta **un** H⁺: BrCH₂COOH ⇌ BrCH₂COO⁻ + H⁺. Lo escribo HA.
- **«pKa = 2,902»**: Ka = 10⁻²·⁹⁰² = **1,253·10⁻³**. Es débil, pero **bastante menos débil** que el acético (pKa 4,74): el Br «tira» de los electrones y suelta el H⁺ con más facilidad ⚠️.
- **«0,0500 M»**: la concentración que **echo**. Ojo: 100·Ka = 0,125 **> 0,0500** → **el atajo no vale**: segundo grado.
- **«valor esperado del punto de congelación»**: Tf = 0 °C − ΔTf, con ΔTf = Kf·m (Tema 8).
- **«Considera que la densidad de la disolución es la del agua pura»**: 1 L de disolución ≈ 1 kg de agua → **m ≈ M**.
- **«y de su presión osmótica a 25 °C»**: Π = c_total·R·T con T = 298,15 K.
- **La clave de coligativas:** el hielo y la membrana «notan» **todo lo que hay disuelto**: el HA sin romper, el A⁻ y el H₃O⁺. Por eso no uso «i»: escribo el equilibrio, saco las tres concentraciones y las **sumo**: (c − x) + x + x = **c + x**.

**Datos:** c = 0,0500 M · pKa = 2,902 · Kf = 1,86 °C·kg/mol · T = 298,15 K. **Me piden:** Tf y Π.

**¿Qué pasa? Momento a momento** (mira la película):
- **Momento 1:** echo el ácido, 0,0500 M. Si no se rompiera nada, habría solo 0,0500 M de HA disuelto.
- **Momento 2:** se rompe una parte x: por cada HA que se rompe aparecen un A⁻ y un H₃O⁺.
- **Momento 3:** en el equilibrio hay 0,0500 − x de HA, x de A⁻ y x de H₃O⁺. Sumadas: **0,0500 + x**. Eso es lo que «ve» el hielo y lo que «ve» la membrana.

**Reacción** BrCH₂COOH + H₂O ⇌ BrCH₂COO⁻ + H₃O⁺

| | HA | A⁻ | H₃O⁺ | Suma de las tres |
|---|---|---|---|---|
| Inicio (M) | 0,0500 | 0 | 0 | 0,0500 |
| Cambio | −x | +x | +x | |
| **Equilibrio** | **0,0500 − x** | **x** | **x** | **0,0500 + x** |

**Lo que vamos a hacer:** Paso pKa a Ka (①) y compruebo si vale el atajo (②). Resuelvo la ecuación de segundo grado (③). Sumo las concentraciones de las tres especies del equilibrio (④). Con m ≈ M, el ΔTf y la Tf (⑤). Y la Π (⑥).

[[PLAN
pKa = 2,902 --[① 10^−pKa]--> Ka = 1,253·10⁻³ --[② ¿c > 100·Ka? NO]--> segundo grado --[③ x²/(0,0500 − x) = Ka]--> x = 7,31·10⁻³ M
HA + A⁻ + H₃O⁺ --[④ suma]--> 0,0573 M --[⑤ ΔTf = Kf·m]--> !Tf
0,0573 M --[⑥ × R·T]--> !Π
]]

**① De pKa a Ka**

$$K_a = 10^{-2{,}902} = 1{,}253\cdot 10^{-3}$$

**② ¿Vale el atajo?** 100·Ka = 0,1253, y c = 0,0500 es **más pequeño**. El ácido se va a romper bastante: x no se puede despreciar (si lo hiciera, x = √(Ka·c) = 7,9·10⁻³, un 8 % de error).

**③ Cuánto se rompe** (momento 3: la Ka con la fila del equilibrio)

$$\dfrac{x^2}{0{,}0500 - x} = 1{,}253\cdot 10^{-3} \quad\Rightarrow\quad x^2 + 1{,}253\cdot 10^{-3}\,x - 6{,}265\cdot 10^{-5} = 0$$

$$x = \dfrac{-1{,}253\cdot 10^{-3} + \sqrt{(1{,}253\cdot 10^{-3})^2 + 4\cdot 6{,}265\cdot 10^{-5}}}{2} = 7{,}31\cdot 10^{-3}\ \text{M}$$

**Comprobación:** α = 7,31·10⁻³/0,0500 = **14,6 %** (más del 5 %: hacía falta el segundo grado). Y de paso, pH = −log(7,31·10⁻³) = 2,14.

**④ Concentración total** (la fila del equilibrio, sumada)

$$c_{total} = [\text{HA}] + [\text{A}^-] + [\text{H}_3\text{O}^+] = (0{,}0500 - x) + x + x = 0{,}0500 + x = 0{,}0573\ \text{M} \approx 0{,}0573\ \text{m}$$

(Hay más que los 0,0500 que eché porque una parte del ácido se ha roto en dos iones; pero mucho menos que el doble, porque solo se rompe el 14,6 %.)

**⑤ Punto de congelación** (Tema 8: ΔTf = Kf·m)

$$\Delta T_f = 1{,}86\ \tfrac{^\circ\text{C·kg}}{\text{mol}} \cdot 0{,}0573\ \tfrac{\text{mol}}{\text{kg}} = 0{,}107\ ^\circ\text{C} \quad\Rightarrow\quad T_f = 0 - 0{,}107 = -0{,}107\ ^\circ\text{C}$$

**⑥ Presión osmótica** (Tema 8: Π = c_total·R·T; R = 0,08206 atm·L/(mol·K), la constante de los gases)

$$\Pi = 0{,}0573 \cdot 0{,}08206 \cdot 298{,}15 = 1{,}40\ \text{atm}$$

RESULTADO: **Tf = −0,107 °C · Π = 1,40 atm** (α = 14,6 %)

**Lo que tienes que llevarte:**
- **Ka → x (tabla) → suma de la fila del equilibrio (c + x) → coligativa.** Es el camino de ida; el P10-3 es el de vuelta.
- **Comprueba el atajo** (c > 100·Ka). Con pKa < 3 casi nunca vale.
- **Repaso del Tema 8:** las coligativas dependen de **todo lo disuelto**, roto o sin romper. Sin «i»: equilibrio → cada especie → suma.

##### P10-2 · Segundo parcial, 15 de enero de 2020 (ej. 2) · Oxálico + NaOH en la misma cantidad: pH y Π

[[SOL 115:322-410]]

[[IMG img/t10_P10-2.svg 100%]]

### Los detalles del enunciado

- **«100,0 mL de ácido oxálico (HOOC-COOH) 0,500 M»**: un ácido **diprótico** (dos COOH): H₂Ox. Tengo 100,0 · 0,500 = **50,0 mmol**.
- **«después de añadir 100,0 mL de NaOH 0,500 M»**: otros **50,0 mmol** de una base **fuerte**. Mismos mmol que de ácido: 1 a 1.
- **«pKa1 = 1,25, pKa2 = 4,27»**: el primer H sale muy fácil; el segundo, menos.
- **«Calcula el pH y la presión osmótica a 25 °C de dicha disolución»**: de la mezcla final (200,0 mL).
- **La clave:** la NaOH, al ser fuerte, **reacciona del todo** y solo le da para quitar **un** H⁺ a cada oxálico. Lo que queda es **NaHOx**, una sal ácida **anfótera**.

**Datos:** 50,0 mmol H₂Ox · 50,0 mmol NaOH · V final = 200,0 mL · pKa1 = 1,25 · pKa2 = 4,27. **Me piden:** pH y Π.

**¿Qué pasa? Momento a momento:**
- **Momento 1:** el oxálico solo, 50 mmol.
- **Momento 2:** echo 50 mmol de OH⁻. Cada OH⁻ le quita **un** H⁺ a un oxálico (el más fácil, el primero): H₂Ox + OH⁻ → HOx⁻ + H₂O. Como hay justo lo mismo, se gastan los dos enteros.
- **Momento 3:** en el vaso quedan **50 mmol de HOx⁻ y 50 mmol de Na⁺** en 200 mL. El HOx⁻ puede dar su segundo H⁺ (hace de ácido, Ka2) o coger uno (hace de base, vuelve a H₂Ox): **anfótero**.

**Reacción** H₂Ox + OH⁻ → HOx⁻ + H₂O

| | H₂Ox | OH⁻ | HOx⁻ | Na⁺ |
|---|---|---|---|---|
| Antes (mmol) | 50,0 | 50,0 | 0 | 50,0 |
| Reacciona | −50,0 | −50,0 | +50,0 | |
| **Después** | **0** | **0** | **50,0** | **50,0** |

**Lo que vamos a hacer:** Cuento mmol (①) y hago reaccionar la base fuerte (②). Veo que queda el anfótero HOx⁻ y uso la media de los pKa (③). Para Π, escribo la disociación del NaHOx y sumo las concentraciones de lo que queda en 200 mL (④), y multiplico por R·T (⑤).

[[PLAN
50 mmol H₂Ox + 50 mmol OH⁻ --[① ② reacciona todo]--> 50 mmol HOx⁻ + 50 mmol Na⁺ --[③ anfótero]--> !pH = (pKa1 + pKa2)/2
[Na⁺] + [HOx⁻] --[④ suma en 200 mL]--> 0,500 M --[⑤ × R·T]--> !Π
]]

**① Los mmol**

$$n(\text{H}_2\text{Ox}) = 100{,}0 \cdot 0{,}500 = 50{,}0\ \text{mmol} \qquad n(\text{OH}^-) = 100{,}0 \cdot 0{,}500 = 50{,}0\ \text{mmol}$$

**② Reacciona el fuerte** (momento 2): como hay lo mismo, se gastan los dos. Queda **50,0 mmol de HOx⁻** (y el Na⁺, espectador).

**③ El pH del anfótero** (momento 3: el HOx⁻ está entre el pKa1 y el pKa2)

$$\text{pH} = \dfrac{pK_{a1} + pK_{a2}}{2} = \dfrac{1{,}25 + 4{,}27}{2} = 2{,}76$$

**④ Concentración de cada especie** (Tema 8, sin «i»). Lo que queda en el vaso es la sal NaHOx, que se disocia entera:

**Reacción** NaHOx → Na⁺ + HOx⁻

$$[\text{Na}^+] = [\text{HOx}^-] = \dfrac{50{,}0\ \text{mmol}}{200{,}0\ \text{mL}} = 0{,}250\ \text{M} \qquad [\text{H}_3\text{O}^+] = 10^{-2{,}76} = 0{,}0017\ \text{M}$$

$$c_{total} = 0{,}250 + 0{,}250 + 0{,}0017 = 0{,}502\ \text{M}$$

**⑤ Presión osmótica** (R = 0,08206 atm·L/(mol·K), la constante de los gases)

$$\Pi = 0{,}502 \cdot 0{,}08206 \cdot 298{,}15 = 12{,}3\ \text{atm}$$

(Sin contar el H₃O⁺ salen 12,2 atm; el profesor da 12,3.)

RESULTADO: **pH = 2,76 · Π ≈ 12,3 atm**

**Lo que tienes que llevarte:**
- **Ácido diprótico + base fuerte 1 : 1 → sal ácida (anfótera)** → pH = media de los dos pKa.
- **El fuerte reacciona primero y del todo**; luego miro qué queda.
- **En la Π cuentan también los iones espectadores** (el Na⁺).

##### P10-3 · Segundo parcial, 17 de enero de 2019 (ej. 2) · Ácido HA: α y Ka a partir de la presión osmótica

[[SOL 100:246-323]]

[[IMG img/t10_P10-3.svg 100%]]

⚠️ **Viene del Tema 8** (era el P8-14). Es el P10-1 al revés: allí iba de la Ka a la coligativa; aquí, de la coligativa a la Ka. La parte de Π sirve de **repaso del Tema 8**.

### Los detalles del enunciado

- **«ácido monoprótico HA»**: suelta **un** H⁺: HA + H₂O ⇌ A⁻ + H₃O⁺.
- **«0,100 M»**: lo que **echo** (concentración inicial).
- **«presión osmótica de 3,22 atm a 25 °C»**: la Π depende de **todo lo que hay disuelto de verdad**: [HA] sin romper + [A⁻] + [H₃O⁺]. Es el dato que me dice **cuánto se ha roto**.
- **«porcentaje de ionización»**: α = lo roto / lo inicial · 100.
- **«y su Ka»**: la K del equilibrio, con las concentraciones del equilibrio.

**Datos:** c = 0,100 M · Π = 3,22 atm · T = 298,15 K. **Me piden:** α (%) y Ka.

**¿Qué pasa? Momento a momento:**
- **Momento 1:** echo 0,100 M de HA. Si no se rompiera nada, la Π correspondería a 0,100 M.
- **Momento 2:** se rompe x: desaparecen x de HA y aparecen x de A⁻ y x de H₃O⁺.
- **Momento 3:** sumando la fila del equilibrio: (0,100 − x) + x + x = **0,100 + x**. Si se rompiera todo serían 0,200. Como sale algo en medio, lo que pasa de 0,100 es justo **lo roto**.

**Reacción** HA + H₂O ⇌ A⁻ + H₃O⁺

| | HA | A⁻ | H₃O⁺ | Suma de las tres |
|---|---|---|---|---|
| Inicio (M) | 0,100 | 0 | 0 | 0,100 |
| **Equilibrio** | **0,100 − x** | **x** | **x** | **0,100 + x** |

**Lo que vamos a hacer:** Con la Π saco la concentración total de lo disuelto (①). La igualo a la suma de la fila del equilibrio, 0,100 + x, y saco x (②). Con x, el porcentaje (③) y la Ka (④).

[[PLAN
Π = 3,22 atm --[① c = Π/(R·T)]--> c_total = 0,1316 M --[② (0,100 − x) + x + x = 0,1316]--> x = 0,0316 M
x / 0,100 --[③ × 100]--> !α %
x² / (0,100 − x) --[④ Ka]--> !Ka
]]

**① Concentración total de lo disuelto** (Tema 8: Π = c·R·T; R = 0,08206 atm·L/(mol·K), la constante de los gases)

$$c_{total} = \dfrac{\Pi}{R\,T} = \dfrac{3{,}22}{0{,}08206 \cdot 298{,}15} = 0{,}1316\ \text{M}$$

**② Lo que se ha roto** (momento 3: la suma de [HA] + [A⁻] + [H₃O⁺] tiene que dar eso)

$$(0{,}100 - x) + x + x = 0{,}100 + x = 0{,}1316 \quad\Rightarrow\quad x = 0{,}0316\ \text{M}$$

**③ Porcentaje de ionización**

$$\alpha = \dfrac{0{,}0316}{0{,}100}\cdot 100 = 31{,}6\ \% \approx 32\ \%$$

**④ Ka** (con la fila del equilibrio)

$$K_a = \dfrac{[\text{A}^-][\text{H}_3\text{O}^+]}{[\text{HA}]} = \dfrac{0{,}0316^2}{0{,}100 - 0{,}0316} = \dfrac{9{,}99\cdot 10^{-4}}{0{,}0684} = 1{,}46\cdot 10^{-2}$$

RESULTADO: **α ≈ 32 % · Ka ≈ 1,5·10⁻²**

**Lo que tienes que llevarte:**
- **Ácido débil: [HA] + [A⁻] + [H₃O⁺] = c + x.** Lo que la Π marca de más sobre lo que echaste es lo que se ha roto.
- Con x ya tienes todo: α = x/c y Ka = x²/(c − x). Aquí **no** desprecies x (es un 32 %).

##### P10-4 · Primera convocatoria, 5 de febrero de 2018 (ej. 3) · H₃PO₄ 0,2000 M: pH, % de ionización, todas las especies y Π

[[SOL 91:141-294]]

[[IMG img/t10_P10-4.svg 100%]]

### Los detalles del enunciado

- **«H₃PO₄ 0,2000 M»**: ácido **triprótico** (tres H que puede soltar, uno detrás de otro).
- **«Ka1 = 7,1·10⁻³, Ka2 = 6,3·10⁻⁸, Ka3 = 4,2·10⁻¹³»**: cada una ~100 000 veces más pequeña que la anterior → **Ka1 ≫ Ka2 ≫ Ka3**: solo la primera cuenta para el pH (diap. 18).
- **«porcentaje de ionización»**: de la 1.ª ruptura, α = x/0,2000.
- **«las concentraciones de todas las especies»**: H₃PO₄, H₂PO₄⁻, HPO₄²⁻, PO₄³⁻, H₃O⁺ y OH⁻. Las de la 2.ª y 3.ª se sacan **metiendo** las de la 1.ª en Ka2 y Ka3.
- **«presión osmótica a 30 °C»**: T = 303,15 K; c_total = suma de las especies del equilibrio = 0,2000 + x.
- **Atajo:** 100·Ka1 = 0,71 > 0,2000 → **no vale**: segundo grado.

**Datos:** c = 0,2000 M · Ka1, Ka2, Ka3 · T = 303,15 K. **Me piden:** pH, α, todas las especies, Π.

**¿Qué pasa? Momento a momento:**
- **Momento 1:** echo H₃PO₄ 0,2000 M.
- **Momento 2:** la primera ruptura (Ka1) suelta x de H₂PO₄⁻ y x de H₃O⁺. Es la única que importa: se rompe un 17 %.
- **Momento 3:** el H₂PO₄⁻ podría soltar otro H⁺ (Ka2), pero con Ka2 = 6,3·10⁻⁸ y con tanto H₃O⁺ ya en el vaso (ion común), casi no lo hace. Y el HPO₄²⁻, todavía menos.

**Reacción** H₃PO₄ + H₂O ⇌ H₂PO₄⁻ + H₃O⁺ (Ka1) · H₂PO₄⁻ + H₂O ⇌ HPO₄²⁻ + H₃O⁺ (Ka2) · HPO₄²⁻ + H₂O ⇌ PO₄³⁻ + H₃O⁺ (Ka3)

**Lo que vamos a hacer:** Resuelvo la 1.ª ruptura con segundo grado (①) → pH (②) y α (③). Con Ka2 saco HPO₄²⁻ (④), con Ka3 el PO₄³⁻ (⑤), con Kw el OH⁻ (⑥). Y la Π (⑦).

[[PLAN
H₃PO₄ 0,2000 M --[① x²/(0,2000 − x) = Ka1]--> x = 0,0343 M --[② −log]--> !pH
x / 0,2000 --[③ × 100]--> !α
Ka2 = [HPO₄²⁻]·x / x --[④]--> !HPO₄²⁻ = Ka2 --[⑤ Ka3 = PO₄³⁻·x / HPO₄²⁻]--> !PO₄³⁻
0,2000 + x --[⑦ × R·T (303 K)]--> !Π
]]

**① La 1.ª ruptura** (segundo grado; c = 0,2000, Ka1 = 7,1·10⁻³)

$$\dfrac{x^2}{0{,}2000 - x} = 7{,}1\cdot 10^{-3} \quad\Rightarrow\quad x = \dfrac{-7{,}1\cdot10^{-3} + \sqrt{(7{,}1\cdot10^{-3})^2 + 4\cdot 7{,}1\cdot10^{-3}\cdot 0{,}2000}}{2} = 0{,}0343\ \text{M}$$

Así: [H₂PO₄⁻] = [H₃O⁺] = 0,0343 M y [H₃PO₄] = 0,2000 − 0,0343 = **0,166 M**.

**② pH**

$$\text{pH} = -\log 0{,}0343 = 1{,}47$$

**③ Porcentaje de ionización**

$$\alpha = \dfrac{0{,}0343}{0{,}2000}\cdot 100 = 17\ \%$$

**④ HPO₄²⁻** (meto en la Ka2 las concentraciones de la 1.ª: [H₂PO₄⁻] = [H₃O⁺] y se van)

$$K_{a2} = \dfrac{[\text{HPO}_4^{2-}]\,[\text{H}_3\text{O}^+]}{[\text{H}_2\text{PO}_4^-]} \quad\Rightarrow\quad [\text{HPO}_4^{2-}] = K_{a2} = 6{,}3\cdot 10^{-8}\ \text{M}$$

**⑤ PO₄³⁻** (meto en la Ka3)

$$[\text{PO}_4^{3-}] = \dfrac{K_{a3}\,[\text{HPO}_4^{2-}]}{[\text{H}_3\text{O}^+]} = \dfrac{4{,}2\cdot10^{-13}\cdot 6{,}3\cdot 10^{-8}}{0{,}0343} = 7{,}7\cdot 10^{-19}\ \text{M}$$

**⑥ OH⁻** (con Kw)

$$[\text{OH}^-] = \dfrac{10^{-14}}{0{,}0343} = 2{,}9\cdot 10^{-13}\ \text{M}$$

**⑦ Presión osmótica** (sumo las especies que acabo de calcular: H₃PO₄ 0,166 + H₂PO₄⁻ 0,0343 + H₃O⁺ 0,0343 = 0,2000 + x = 0,2343 M; R = 0,08206 atm·L/(mol·K), la constante de los gases; T = 303,15 K)

$$\Pi = 0{,}2343 \cdot 0{,}08206 \cdot 303{,}15 = 5{,}83\ \text{atm}$$

RESULTADO: **pH = 1,47 · α = 17 % · [H₃PO₄] = 0,166 M · [H₂PO₄⁻] = [H₃O⁺] = 0,034 M · [HPO₄²⁻] = 6,3·10⁻⁸ M · [PO₄³⁻] = 7,8·10⁻¹⁹ M · [OH⁻] = 2,9·10⁻¹³ M · Π ≈ 5,82 atm**

**Lo que tienes que llevarte:**
- **Poliprótico: el pH sale solo de Ka1.** Las demás especies se sacan metiendo lo que ya sabes en Ka2 y Ka3, **de una en una**.
- **[HPO₄²⁻] = Ka2** (la «penúltima» especie de un poliprótico solo es igual a la Ka siguiente).
- **Las especies minúsculas no cuentan en la Π**: solo las que están en cantidades apreciables.

##### P10-5 · Primera convocatoria, 6 de febrero de 2015 (ej. 2) · Bisulfito sódico (NaHSO₃): SO₃²⁻ y pH; y después con NaOH

[[SOL 56:606-715]]

[[IMG img/t10_P10-5.svg 100%]]

### Los detalles del enunciado

- **«100 mL de NaHSO₃ 0,050 M»**: 5,0 mmol de HSO₃⁻ (y 5,0 de Na⁺, espectador). El HSO₃⁻ es el H₂SO₃ al que le falta **un** H: es **anfótero** (puede dar el 2.º H⁺ o recuperar el 1.º).
- **«a) [SO₃²⁻] y el pH»**: el pH del anfótero; el SO₃²⁻ sale de la Ka2.
- **«b) ¿pH si se añaden 30 mL de NaOH 0,10 M?»**: 3,0 mmol de una base **fuerte**: reacciona **del todo** con el HSO₃⁻ y forma SO₃²⁻ (es un problema de tipo C metido aquí).
- **«Ka1 = 1,3·10⁻², Ka2 = 6,3·10⁻⁸»**: pKa1 = 1,89 y pKa2 = 7,20.

**Datos:** 5,0 mmol HSO₃⁻ en 100 mL · 3,0 mmol NaOH · pKa1 = 1,89 · pKa2 = 7,20. **Me piden:** [SO₃²⁻] y pH; pH tras la NaOH.

**¿Qué pasa? Momento a momento:**
- **Momento 1:** solo HSO₃⁻ (y Na⁺). Anfótero → pH a mitad de camino entre los dos pKa.
- **Momento 2:** echo 3,0 mmol de OH⁻. Cada OH⁻ le quita el H⁺ a un HSO₃⁻: HSO₃⁻ + OH⁻ → SO₃²⁻ + H₂O.
- **Momento 3:** quedan 2,0 mmol de HSO₃⁻ y se han formado 3,0 mmol de SO₃²⁻. **Las dos formas a la vez: un tampón** HSO₃⁻/SO₃²⁻.

**Reacción** HSO₃⁻ + OH⁻ → SO₃²⁻ + H₂O

**Lo que vamos a hacer:** a) Paso las Ka a pKa (①) y uso la media para el pH (②). Saco el [H₃O⁺] (③) y lo meto en la Ka2 para el SO₃²⁻ (④). b) Tabla de mmol con la NaOH (⑤) y Henderson-Hasselbalch (⑥).

[[PLAN
Ka1, Ka2 --[① −log]--> 1,89 y 7,20 --[② media]--> !pH = 4,54 --[③ 10^−pH]--> [H₃O⁺] --[④ Ka2·[HSO₃⁻]/[H₃O⁺]]--> !SO₃²⁻
5,0 mmol HSO₃⁻ + 3,0 mmol OH⁻ --[⑤ reacciona todo el OH⁻]--> 2,0 HSO₃⁻ · 3,0 SO₃²⁻ --[⑥ H-H con pKa2]--> !pH
]]

**① Los pKa:** pKa1 = −log(1,3·10⁻²) = 1,89 · pKa2 = −log(6,3·10⁻⁸) = 7,20.

**② pH del anfótero** (momento 1)

$$\text{pH} = \dfrac{1{,}89 + 7{,}20}{2} = 4{,}54$$

**③ [H₃O⁺]:** 10⁻⁴·⁵⁴ = 2,9·10⁻⁵ M.

**④ SO₃²⁻** (meto en la Ka2; el HSO₃⁻ casi no ha cambiado: 0,050 M)

$$[\text{SO}_3^{2-}] = \dfrac{K_{a2}\,[\text{HSO}_3^-]}{[\text{H}_3\text{O}^+]} = \dfrac{6{,}3\cdot10^{-8}\cdot 0{,}050}{2{,}9\cdot 10^{-5}} = 1{,}1\cdot 10^{-4}\ \text{M}$$

**⑤ b) La NaOH** (momento 2: 30 mL · 0,10 M = 3,0 mmol)

| | HSO₃⁻ | OH⁻ | SO₃²⁻ |
|---|---|---|---|
| Antes (mmol) | 5,0 | 3,0 | 0 |
| Reacciona | −3,0 | −3,0 | +3,0 |
| **Después** | **2,0** | **0** | **3,0** |

**⑥ Henderson-Hasselbalch** (momento 3: el par es HSO₃⁻/SO₃²⁻, así que va con **pKa2**)

$$\text{pH} = 7{,}20 + \log\dfrac{3{,}0}{2{,}0} = 7{,}20 + 0{,}18 = 7{,}38$$

RESULTADO: **a) [SO₃²⁻] = 1,1·10⁻⁴ M; pH = 4,54 · b) pH = 7,38**

**Lo que tienes que llevarte:**
- **HSO₃⁻, HCO₃⁻, H₂PO₄⁻…: anfóteros → media de los pKa.**
- Si al anfótero le echas un fuerte, **deja de ser anfótero**: se forma un **tampón** con el pKa del par que toca (aquí HSO₃⁻/SO₃²⁻ → pKa2).

<div class="preg-aviso">🎓 <b>Pregunta de teoría de examen</b> · sale de lo que acabas de hacer</div>

##### T10-6.12 · Primera convocatoria, 23 de enero de 2020 (ej. 1d) · El NaHSO₃: ¿tiene capacidad reguladora?

[[SOL|Pregunta del examen| 119:513-556]]

[[IMG img/t10_Q_hso3.svg 100%]]

**Lo que te preguntan:** el NaHSO₃ reacciona con ácidos fuertes (da H₂SO₃) y con bases fuertes (da SO₃²⁻). ¿Tiene, por tanto, capacidad reguladora?

**Lo acabas de hacer en el P10-5.** Usa sus números:
1. **El NaHSO₃ solo** (P10-5 a): 5,0 mmol de HSO₃⁻, pH 4,54. Si le echo solo **0,5 mmol de HCl**, se forma H₂SO₃ (HSO₃⁻ + H₃O⁺ → H₂SO₃), pero el cociente pasa de «casi nada» a 4,5/0,5: pH ≈ 1,89 + log 9 ≈ **2,8**. **Baja 1,7 unidades.**
2. **Después de la NaOH** (P10-5 b): hay 2,0 de HSO₃⁻ y 3,0 de SO₃²⁻ (pH 7,38). Los mismos 0,5 mmol de HCl dejan 2,5 y 2,5: pH **7,20**. **Baja solo 0,18.**

**Respuesta:** **algo sí, pero poca.** Neutraliza las dos cosas, pero un tampón regula bien cuando tiene **las dos formas del par a la vez** y su pH está cerca de un pKa (pKa ± 1, diap. 29). El HSO₃⁻ solo está a casi 3 unidades de los dos pKa (1,89 y 7,20). Se vuelve **buen** tampón cuando ya hay HSO₃⁻ **y** SO₃²⁻ en cantidades parecidas, como en el P10-5 b. ⚠️ (Respuesta razonada por mí; el PDF no la trae.)

##### P10-6 · Segundo parcial, 15 de enero de 2013 (ej. 2) · Na₂CO₃: pH y todas las especies

[[SOL 30:427-584]]

[[IMG img/t10_P10-6.svg 100%]]

### Los detalles del enunciado

- **«1,00 g de Na₂CO₃ (M = 105,99 g/mol) en 100 mL de agua»**: 9,43·10⁻³ mol en 0,100 L → **0,0943 M** de CO₃²⁻ (y el doble de Na⁺).
- **El CO₃²⁻ es una base:** viene del HCO₃⁻ (ácido débil) → coge un H⁺ del agua y deja OH⁻.
- **«pKa1 = 6,5; pKa2 = 12,3»**: ⚠️ ojo, valores **distintos** de los habituales (6,35 y 10,33): son los que pone el examen y con ellos se hace la cuenta.
- **La Kb del CO₃²⁻** sale de la Ka de su ácido conjugado, que es el **HCO₃⁻ (Ka2)**: pKb1 = 14 − 12,3 = **1,7**. Kb1 = 10⁻¹·⁷ = 0,020: ¡muy grande! → **segundo grado**.
- **«todas las especies (excepto el agua)»**: Na⁺, CO₃²⁻, HCO₃⁻, H₂CO₃, OH⁻ y H₃O⁺.

**Datos:** c = 0,0943 M · pKa1 = 6,5 · pKa2 = 12,3. **Me piden:** pH y todas las especies.

**¿Qué pasa? Momento a momento:**
- **Momento 1:** disuelvo la sal: 0,0943 M de CO₃²⁻ y 0,1887 M de Na⁺ (espectador).
- **Momento 2:** el CO₃²⁻ coge un H⁺ del agua: CO₃²⁻ + H₂O ⇌ HCO₃⁻ + OH⁻ (Kb1). Con esta Kb tan grande se rompe un **37 %**.
- **Momento 3:** el HCO₃⁻ podría coger otro H⁺ (Kb2 = 10⁻⁷·⁵), pero casi nada: [H₂CO₃] = Kb2.

**Reacción** CO₃²⁻ + H₂O ⇌ HCO₃⁻ + OH⁻ (Kb1 = Kw/Ka2) · HCO₃⁻ + H₂O ⇌ H₂CO₃ + OH⁻ (Kb2 = Kw/Ka1)

**Lo que vamos a hacer:** Concentración (①). Kb1 a partir de Ka2 (②). Segundo grado para x = [OH⁻] (③). pH (④). Las demás especies (⑤).

[[PLAN
1,00 g / 105,99 / 0,100 L --[① c]--> 0,0943 M --[② pKb1 = 14 − pKa2]--> Kb1 = 10⁻¹·⁷ --[③ x²/(0,0943 − x) = Kb1]--> x = [OH⁻] = 0,0345 M --[④ pOH → pH]--> !pH
x --[⑤ Kb2, Kw]--> !H₂CO₃ = Kb2 · CO₃²⁻ = c − x · H₃O⁺
]]

**① Concentración**

$$c = \dfrac{1{,}00 / 105{,}99}{0{,}100} = 0{,}0943\ \text{M}$$

**② La Kb del carbonato** (su ácido conjugado es el HCO₃⁻, cuya Ka es la **Ka2**)

$$pK_{b1} = 14 - pK_{a2} = 14 - 12{,}3 = 1{,}7 \qquad K_{b1} = 10^{-1{,}7} = 0{,}0200$$

**③ Cuánto OH⁻** (100·Kb1 = 2,0 > 0,0943 → segundo grado)

$$\dfrac{x^2}{0{,}0943 - x} = 0{,}0200 \quad\Rightarrow\quad x = \dfrac{-0{,}0200 + \sqrt{0{,}0200^2 + 4\cdot0{,}0200\cdot0{,}0943}}{2} = 0{,}0345\ \text{M}$$

**④ pH**

$$\text{pOH} = -\log 0{,}0345 = 1{,}46 \qquad \text{pH} = 14 - 1{,}46 = 12{,}54$$

**⑤ Las demás especies**
- [HCO₃⁻] = [OH⁻] = **0,0345 M**; [CO₃²⁻] = 0,0943 − 0,0345 = **0,0598 M**.
- [H₂CO₃]: en Kb2 = [H₂CO₃][OH⁻]/[HCO₃⁻], [OH⁻] y [HCO₃⁻] son iguales y se van → **[H₂CO₃] = Kb2 = 10⁻⁽¹⁴ ⁻ ⁶·⁵⁾ = 3,16·10⁻⁸ M**.
- [H₃O⁺] = 10⁻¹⁴/0,0345 = **2,9·10⁻¹³ M**. [Na⁺] = 2·0,0943 = **0,189 M**.

RESULTADO: **pH = 12,54 · [OH⁻] = [HCO₃⁻] = 3,45·10⁻² M · [CO₃²⁻] = 5,98·10⁻² M · [H₂CO₃] = 3,16·10⁻⁸ M · [H₃O⁺] = 2,88·10⁻¹³ M**

**Lo que tienes que llevarte:**
- **La Kb de una base A²⁻ sale con la ÚLTIMA Ka** (la de su ácido conjugado HA⁻): Kb1 = Kw/Ka2. Es el error más típico.
- **Base poliprótica:** solo cuenta Kb1; la especie más protonada sale igual a Kb2.

##### P10-7 · Segundo parcial, 16 de enero de 2012 (ej. 3) · Ácido malónico: pH y todas las especies

[[SOL 20:471-611]]

[[IMG img/t10_P10-7.svg 100%]]

### Los detalles del enunciado

- **«19,5 g de ácido malónico (propanodioico) en 0,250 L»**: diprótico (dos COOH), H₂A. Con M = 104,06 → 0,1874 mol → **0,750 M**.
- **«pKa1 = 2,80; pKa2 = 5,73»**: Ka1 = 1,58·10⁻³ ≫ Ka2 = 1,86·10⁻⁶ → el pH sale **solo de Ka1**.
- **«todas las especies en las que se puede encontrar»**: H₂A, HA⁻ y A²⁻ (y H₃O⁺).
- **Atajo:** 100·Ka1 = 0,158 < 0,750 → **vale**, pero hago el segundo grado para comprobar.

**Datos:** 19,5 g · 0,250 L · M = 104,06 · pKa1 = 2,80 · pKa2 = 5,73. **Me piden:** pH y [H₂A], [HA⁻], [A²⁻].

**¿Qué pasa? Momento a momento:**
- **Momento 1:** 0,750 M de H₂A.
- **Momento 2:** la 1.ª ruptura da x de HA⁻ y x de H₃O⁺ (un 4,5 %).
- **Momento 3:** la 2.ª ruptura casi no ocurre: [A²⁻] = Ka2.

**Reacción** H₂A + H₂O ⇌ HA⁻ + H₃O⁺ (Ka1) · HA⁻ + H₂O ⇌ A²⁻ + H₃O⁺ (Ka2)

**Lo que vamos a hacer:** Concentración (①). 1.ª ruptura con Ka1 (②) → pH (③). [A²⁻] con Ka2 (④).

[[PLAN
19,5 g / 104,06 / 0,250 L --[① c]--> 0,750 M --[② x²/(0,750 − x) = Ka1]--> x = 0,0337 M --[③ −log]--> !pH
x --[④ Ka2]--> !A²⁻ = Ka2
]]

**① Concentración**

$$c = \dfrac{19{,}5/104{,}06}{0{,}250} = 0{,}750\ \text{M}$$

**② 1.ª ruptura** (Ka1 = 10⁻²·⁸⁰ = 1,585·10⁻³; con el atajo, x = √(1,585·10⁻³·0,750) = 0,0345; con segundo grado:)

$$x = \dfrac{-1{,}585\cdot10^{-3} + \sqrt{(1{,}585\cdot10^{-3})^2 + 4\cdot1{,}585\cdot10^{-3}\cdot0{,}750}}{2} = 0{,}0337\ \text{M}$$

**③ pH**

$$\text{pH} = -\log 0{,}0337 = 1{,}47$$

[H₂A] = 0,750 − 0,0337 = **0,716 M**; [HA⁻] = [H₃O⁺] = **0,0337 M**.

**④ A²⁻** (en la Ka2, [HA⁻] y [H₃O⁺] se van)

$$[\text{A}^{2-}] = K_{a2} = 10^{-5{,}73} = 1{,}86\cdot 10^{-6}\ \text{M}$$

RESULTADO: **pH = 1,47 · [H₂A] = 0,716 M · [HA⁻] = 3,37·10⁻² M · [A²⁻] = 1,86·10⁻⁶ M**

**Lo que tienes que llevarte:**
- **Diprótico = un ácido débil normal con Ka1** + **[A²⁻] = Ka2**. Siempre igual.

##### P10-8 · Convocatoria de diciembre, 5 de diciembre de 2011 (ej. 6) · Ácido adípico: pH y especies

[[SOL 16:266-421]]

[[IMG img/t10_P10-8.svg 100%]]

### Los detalles del enunciado

- **«ácido adípico (hexanodioico)… diprótico»**: H₂A, con dos COOH.
- **«Ka1 = 3,9·10⁻⁵ y Ka2 = 3,9·10⁻⁶»**: ¡solo 10 veces distintas! ⚠️ Aun así el profesor aplica la regla de la diap. 18 (solo Ka1 para el pH), y sale bien porque la 2.ª ruptura está frenada por el H₃O⁺ de la 1.ª.
- **«una disolución saturada… aproximadamente 0,10 M en la especie diprotonada»**: c = 0,10 M de H₂A.
- **«cada una de las especies iónicas (incluyendo OH⁻)»**: HA⁻, A²⁻, H₃O⁺ y OH⁻.
- **Atajo:** 100·Ka1 = 0,0039 < 0,10 → vale.

**Datos:** c = 0,10 M · Ka1 = 3,9·10⁻⁵ · Ka2 = 3,9·10⁻⁶. **Me piden:** pH, [HA⁻], [A²⁻], [OH⁻].

**¿Qué pasa? Momento a momento:** igual que el malónico (P10-7). La 1.ª ruptura se lleva un 2 %; la 2.ª queda en [A²⁻] = Ka2.

**Reacción** H₂A + H₂O ⇌ HA⁻ + H₃O⁺ (Ka1) · HA⁻ + H₂O ⇌ A²⁻ + H₃O⁺ (Ka2)

**Lo que vamos a hacer:** Atajo con Ka1 (①) → pH (②). A²⁻ = Ka2 (③). OH⁻ con Kw (④).

[[PLAN
H₂A 0,10 M --[① x = √(Ka1·c)]--> x = 2,0·10⁻³ M --[② −log]--> !pH
x --[③ Ka2]--> !A²⁻ --[④ Kw / x]--> !OH⁻
]]

**① 1.ª ruptura** (atajo)

$$x = \sqrt{3{,}9\cdot 10^{-5}\cdot 0{,}10} = 1{,}97\cdot 10^{-3} \approx 2{,}0\cdot 10^{-3}\ \text{M}$$

**② pH:** −log(2,0·10⁻³) = **2,7**. [HA⁻] = [H₃O⁺] = 2,0·10⁻³ M; [H₂A] ≈ 0,10 M.

**③ A²⁻:** [A²⁻] = Ka2 = **3,9·10⁻⁶ M**.

**④ OH⁻:** 10⁻¹⁴/2,0·10⁻³ = **5,0·10⁻¹² M**.

RESULTADO: **pH = 2,7 · [HA⁻] = [H₃O⁺] = 2,0·10⁻³ M · [A²⁻] = 3,9·10⁻⁶ M · [OH⁻] = 5,0·10⁻¹² M**

**Lo que tienes que llevarte:**
- Mismo esquema que el malónico: **Ka1 para el pH, Ka2 para el A²⁻, Kw para el OH⁻**.

##### P10-9 · Segundo parcial, 18 de enero de 2011 (ej. 5) · Formiato potásico y bicarbonato potásico

[[SOL 5:198-279]]

[[IMG img/t10_P10-9.svg 100%]]

### Los detalles del enunciado

- **«formiato potásico 0,250 M»**: HCOOK → K⁺ (espectador) + **HCOO⁻**, que viene del fórmico (débil) → **base débil**.
- **«bicarbonato potásico 0,250 M»**: KHCO₃ → K⁺ + **HCO₃⁻**, que puede dar un H⁺ (a CO₃²⁻) **o** cogerlo (a H₂CO₃) → **anfótero**.
- **«pKa(HCOOH) = 3,74»**: para el formiato necesito pKb = 14 − 3,74 = **10,26**.
- **«pKa1(H₂CO₃) = 6,36; pKa2 = 10,33»**: los dos pKa entre los que está el HCO₃⁻.
- **Son dos disoluciones distintas**, no una mezcla.

**Datos:** formiato 0,250 M, pKa 3,74 · bicarbonato 0,250 M, pKa1 6,36, pKa2 10,33. **Me piden:** el pH de cada una.

**¿Qué pasa? Momento a momento:**
- **Formiato:** el HCOO⁻ coge un poquito de H⁺ del agua (HCOO⁻ + H₂O ⇌ HCOOH + OH⁻) → algo básica.
- **Bicarbonato:** el HCO₃⁻ hace a la vez de ácido y de base → su pH queda entre los dos pKa.

**Reacción** HCOO⁻ + H₂O ⇌ HCOOH + OH⁻ (Kb = Kw/Ka)

**Lo que vamos a hacer:** Formiato: pKb (①), atajo para el OH⁻ (②), pH (③). Bicarbonato: media de los pKa (④).

[[PLAN
HCOO⁻ 0,250 M --[① pKb = 14 − 3,74]--> Kb = 5,5·10⁻¹¹ --[② x = √(Kb·c)]--> [OH⁻] = 3,7·10⁻⁶ --[③ pOH → pH]--> !pH formiato
HCO₃⁻ --[④ (pKa1 + pKa2)/2]--> !pH bicarbonato
]]

**① La Kb del formiato:** pKb = 14 − 3,74 = 10,26 → Kb = 10⁻¹⁰·²⁶ = 5,5·10⁻¹¹.

**② El OH⁻** (atajo: c ≫ 100·Kb)

$$x = \sqrt{5{,}5\cdot 10^{-11}\cdot 0{,}250} = 3{,}7\cdot 10^{-6}\ \text{M}$$

**③ pH del formiato**

$$\text{pOH} = -\log(3{,}7\cdot10^{-6}) = 5{,}43 \qquad \text{pH} = 14 - 5{,}43 = 8{,}57$$

**④ pH del bicarbonato** (anfótero)

$$\text{pH} = \dfrac{6{,}36 + 10{,}33}{2} = 8{,}35$$

RESULTADO: **formiato potásico: pH = 8,57 · bicarbonato potásico: pH = 8,35**

**Lo que tienes que llevarte:**
- **Ion que solo puede coger H⁺** (HCOO⁻, AcO⁻, CO₃²⁻) → **base débil con Kb = Kw/Ka**.
- **Ion que puede dar y coger** (HCO₃⁻) → **anfótero**: media de los pKa, sin importar la concentración.

<div class="preg-aviso">🎓 <b>Pregunta de teoría de examen</b> · sale de lo que acabas de hacer</div>

##### T10-4.2 · Primera convocatoria, 20 de enero de 2022 (ej. 1d) · Acetato sódico + cloruro de piridinio

[[SOL|Pregunta del examen| 148:457-515]]

##### T10-6.3 · Segunda convocatoria, 16 de junio de 2014 (ej. 1e, V/F) y T10-6.11 · Primera convocatoria, 5 de febrero de 2019 (ej. 1d) · El acetato de amonio, ¿tampón?

[[SOL|Pregunta del examen (2014)| 48:326-342]]

[[SOL|Pregunta del examen (2019)| 104:482-542]]

[[IMG img/t10_Q_amonio.svg 100%]]

**Las tres preguntas son la misma situación:** en el vaso hay **un ácido débil y una base débil que NO son pareja** (NH₄⁺ y AcO⁻; o PyH⁺ y AcO⁻). Es lo del P10-9 (dos sales que hidrolizan), pero con un ion ácido y otro básico a la vez.

**Míralo en el dibujo** (acetato de amonio, 10 mmol de cada ion):
1. **Solo:** el NH₄⁺ tira el pH hacia abajo y el AcO⁻ hacia arriba. Con los mismos moles, el pH queda **a mitad de camino** entre los dos pKa: (4,74 + 9,26)/2 = **7,0** (como un anfótero ⚠️).
2. **Si echo 1 mmol de HCl:** se lo come el **AcO⁻** (AcO⁻ + H₃O⁺ → AcOH). Pero queda 9 AcO⁻ frente a 1 AcOH: pH ≈ 4,74 + log 9 ≈ **5,7**.
3. **Si echo 1 mmol de NaOH:** se lo come el **NH₄⁺** (NH₄⁺ + OH⁻ → NH₃): pH ≈ 9,26 + log (1/9) ≈ **8,3**.

**Respuestas:**
- **T10-6.3 (V/F) y T10-6.11:** **verdadero / sí**: tiene «esponja» para el ácido (AcO⁻) y para la base (NH₄⁺), y su pH no depende de la concentración. **El matiz:** su capacidad es **pequeña**, porque pH 7 está lejos de los pKa de los dos pares: con 1 mmol se mueve 1,3 unidades, cuando un acético/acetato 10 + 10 mmol solo se movería 0,09. ⚠️ (El PDF no trae la respuesta; razonado con las diapositivas.)
- **T10-4.2 (acetato sódico + cloruro de piridinio, mismos moles):** pH ≈ **5,0**, la media de 4,74 y 14 − 8,75 = 5,25. El PyH⁺ y el AcO⁻ casi no reaccionan entre sí (pKa muy cercanos: K = 10^(4,74 − 5,25) ≈ 0,3). **Sí** regula, y aquí **mejor** que el acetato de amonio, porque 5,0 está cerca de los dos pKa. ⚠️ (Respuesta mía.)

### Lo que cae de teoría y no sale en los problemas: ácidos y bases de Lewis (diap. 21-22)

[[IMG img/t10_T_lewis.svg 100%]]

**Con lo que ya has hecho:** en todos los problemas con NH₃ (P10-42, P10-62…) el NH₃ **coge un H⁺**. ¿Con qué lo coge? Con su **par de electrones libre** del N. Lewis generaliza eso **sin hablar de H⁺**:
- **Base de Lewis:** **da un par de electrones** (tiene pares solitarios): NH₃, H₂O, OH⁻, F⁻, Cl⁻, aminas, éteres.
- **Ácido de Lewis:** **acepta ese par** (le falta un par o tiene sitio libre): BF₃, AlCl₃, FeCl₃, los cationes metálicos (Cu²⁺, Fe³⁺, Al³⁺) y el propio H⁺.
- Al juntarse forman un **enlace covalente coordinado** (los dos electrones los pone la base) y el producto es un **aducto**: BF₃ + :NH₃ → F₃B←NH₃.

**Lo que hay que saber de la diap. 22:** todo ácido de Brønsted es de Lewis (el H⁺ acepta un par), pero **no al revés**: el BF₃ **no tiene ningún H**. El FeCl₃ y el AlCl₃ se usan como **catalizadores** (Friedel-Crafts). El Al₂O₃ es **anfótero de Lewis**. Y los **complejos del Tema 11** son esto mismo: el metal recibe pares de los ligandos.

<div class="preg-aviso">🎓 <b>Pregunta de teoría de examen</b> · sale de lo que acabas de hacer</div>

##### T10-5.1 a T10-5.6 · La pregunta de Lewis (ha caído seis veces)

[[SOL|T10-5.1 · Segundo parcial, 18 de enero de 2011 (ej. 1d, test): BF₃ + NH₃| 4:341-390]]

[[SOL|T10-5.2 · Febrero, 3 de febrero de 2011 (ej. 2d, V/F): «solo los compuestos con H pueden ser ácidos»| 9:700-715]]

[[SOL|T10-5.3 · Segundo parcial, 16 de enero de 2012 (ej. 1b): AlCl₃, SiCl₄ o F⁻| 20:198-237]]

[[SOL|T10-5.4 · Primera convocatoria de 2013 (ej. 1d): qué son, con un ejemplo| 34:637-665]]

[[SOL|T10-5.5 · Primera convocatoria, 7 de febrero de 2014 (ej. 1d): éter + AlCl₃| 46:535-641]]

[[SOL|T10-5.6 · Primera convocatoria, 11 de enero de 2024 (ej. 1c): dos ejemplos de cada| 170:368-391]]

**El truco para todas: pregunta a cada especie «¿te sobra un par o te falta?».** Si le sobra (tiene pares solitarios) → **base**. Si le falta (octeto incompleto, catión) → **ácido**.

- **T10-5.1 (BF₃ + NH₃):** el N del NH₃ tiene un par libre y el B del BF₃ solo 6 electrones. El N **da**, el B **acepta** → el BF₃ actúa como **ácido de Lewis** (y no de Brønsted: no tiene H⁺).
- **T10-5.2 (V/F):** **falso**. Solo es verdad con Arrhenius y Brønsted. Con Lewis, BF₃, AlCl₃, FeCl₃, Cu²⁺… son ácidos sin tener H.
- **T10-5.3:** el **AlCl₃** (al Al le falta un par: solo 6 electrones). El SiCl₄ tiene el octeto completo ⚠️ (puede aceptar algo con orbitales d, pero mucho menos). El F⁻ tiene 4 pares libres: es **base**.
- **T10-5.4 y T10-5.6 (definiciones y ejemplos):** ácido = acepta un par (**BF₃, AlCl₃**); base = da un par (**NH₃, H₂O**). Pon siempre una reacción: BF₃ + :NH₃ → F₃B←NH₃, o Cu²⁺ + 4 NH₃ → [Cu(NH₃)₄]²⁺.
- **T10-5.5 (éter + AlCl₃):** el O del éter tiene dos pares libres → **base**; el AlCl₃ los acepta → **ácido**. Las cargas del dibujo lo confirman: el O queda **+** (ha prestado electrones) y el Al **−** (los ha recibido).
