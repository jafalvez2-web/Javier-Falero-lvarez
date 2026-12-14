# Problemas del Tema 10, por tipo

## Tipo A · El pH de UNA disolución (y todas sus especies)

**Cómo reconocerlo:** en el vaso hay **una sola sustancia** (un ácido, una base o una sal) disuelta en agua, o dos cosas que reaccionan y dejan **una sola** (P10-2). Te piden el **pH**, el **grado de disociación**, las **concentraciones de todas las especies**, o la **Ka** a partir de una propiedad coligativa.

### La teoría que necesitas para este tipo (explicada desde cero)

Todo el tipo A se resuelve con **una pregunta**: **¿qué hay en el vaso?** Según la respuesta, la cuenta es una u otra. Vamos a ir viendo cada caso, desde cero; al final de la teoría (Paso 5) tienes un dibujo resumen con todos.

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
- **Ejemplo con números no redondos** (P10-5): pH 4,54 → [H₃O⁺] = 10⁻⁴·⁵⁴ = 2,9·10⁻⁵ M → [OH⁻] = 10⁻¹⁴ / 2,9·10⁻⁵ = 3,5·10⁻¹⁰ M.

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

**La pregunta del atajo** (diap. 12). La ecuación tiene una x abajo (c − x) que complica las cuentas. Pero como un ácido débil se rompe **muy poco**, x es pequeñísimo comparado con c: si tengo 0,10 M y se rompen 0,0013, quedan 0,0987, **casi lo mismo** que 0,10. Así que puedo cambiar c − x por c. ¿Cuándo vale? **Si c es más de 100 veces mayor que la Ka** (la regla de la diapositiva 12). Por qué esa regla: cuanto más grande es c comparado con la Ka, **menor parte** del ácido se rompe; con c > 100·Ka se rompe como mucho un 10 % y el error de cambiar c − x por c es pequeño. Al final siempre lo compruebo: si α (lo roto entre lo que eché) sale **menor del 5 %**, el atajo era bueno. Entonces:

$$x = \sqrt{K_a\cdot c}$$

(Sale así: con el atajo, Ka = x²/c. Paso la c que divide al otro lado multiplicando: x² = Ka·c. Y hago la raíz cuadrada: x = √(Ka·c).)

**Ejemplo con números:** acético 0,10 M, Ka = 1,8·10⁻⁵.
1. ¿Vale el atajo? 100·Ka = 100 · 1,8·10⁻⁵ = 0,0018, y c = 0,10 es mayor → **sí**.
2. x = √(Ka·c) = √(1,8·10⁻⁵ · 0,10) = √(1,8·10⁻⁶) = **1,34·10⁻³ M** = [H₃O⁺].
3. pH = −log(1,34·10⁻³) = **2,87**.
4. Compruebo: α = 1,34·10⁻³ / 0,10 = 0,013 = **1,3 %** (< 5 %, el atajo era bueno).

**Si NO vale el atajo: la ecuación de segundo grado, paso a paso.** Lo hago con los números del P10-1 (c = 0,0500 M, Ka = 1,253·10⁻³), que es donde la vas a usar la primera vez:
1. **Escribo la Ka con la fila del equilibrio:** 1,253·10⁻³ = x² / (0,0500 − x).
2. **Paso el (0,0500 − x), que divide, al otro lado multiplicando:** 1,253·10⁻³ · (0,0500 − x) = x².
3. **Reparto la multiplicación** (el 1,253·10⁻³ multiplica a los dos trozos del paréntesis): 6,265·10⁻⁵ − 1,253·10⁻³·x = x².
4. **Lo paso todo al lado de la x²** (lo que resta pasa sumando y al revés), para que quede «= 0»: **x² + 1,253·10⁻³·x − 6,265·10⁻⁵ = 0**.
5. **Es una ecuación de segundo grado** de las de matemáticas, a·x² + b·x + c = 0, con **a = 1** (lo que va con x²), **b = 1,253·10⁻³** (lo que va con x) y **c = −6,265·10⁻⁵** (el número solo, **con su signo menos**). (Ojo: esta «c» de la fórmula de matemáticas no es la concentración; es el número suelto.)
6. **La fórmula de siempre:** x = [−b ± √(b² − 4·a·c)] / (2·a). Como c es negativo, «− 4·a·c» se convierte en «+ 4 · 6,265·10⁻⁵». Me quedo con el **+** de la raíz, porque con el − saldría una x negativa, y una concentración no puede ser negativa:

$$x = \dfrac{-1{,}253\cdot 10^{-3} + \sqrt{(1{,}253\cdot 10^{-3})^2 + 4\cdot 6{,}265\cdot 10^{-5}}}{2} = 7{,}31\cdot 10^{-3}\ \text{M}$$

**Siempre es igual**, cambiando los números: **x² + Ka·x − Ka·c = 0** (con Kb si es una base). Por eso, en los problemas, a partir de ahora escribo directamente esa ecuación y la fórmula.

#### Paso 3 · Una base débil: lo mismo, pero con OH⁻

B + H₂O ⇌ BH⁺ + OH⁻. Misma película que el ácido: echo c de base, se convierten x en BH⁺ y salen x de OH⁻.

| | B | BH⁺ | OH⁻ |
|---|---|---|---|
| Lo que echo | c | 0 | 0 |
| Equilibrio | c − x | x | x |

Misma fórmula (Kb = x²/(c − x), atajo x = √(Kb·c)), pero **ahora x es [OH⁻]**, no [H₃O⁺]. Así que con x saco el **pOH** y luego **pH = 14 − pOH**.

**Ejemplo:** NH₃ 0,10 M, Kb = 1,8·10⁻⁵ → x = √(1,8·10⁻⁵ · 0,10) = 1,34·10⁻³ M de OH⁻ → pOH = −log(1,34·10⁻³) = 2,87 → pH = 14 − 2,87 = **11,13** (básico, como tiene que ser).

#### Paso 4 · Una sal: ¿qué ion hace algo?

Una sal se separa entera en sus iones (NaCl → Na⁺ + Cl⁻). Algunos de esos iones **reaccionan con el agua** pasándose la pelota (H⁺): a eso se le llama **hidrólisis** («romper el agua»). Para saber quién lo hace, pregunto a cada ion **de dónde viene** (diap. 19-20):
- Na⁺, K⁺, Cl⁻, NO₃⁻ vienen de **fuertes** (NaOH, KOH, HCl, HNO₃). Piensa en el Cl⁻: es lo que queda del HCl, que suelta su H⁺ **siempre** (puerta de solo ida). Así que el Cl⁻ **nunca** vuelve a coger un H⁺. No hacen nada: son **espectadores** (miran).
- En cambio, el ion que viene de un **débil** sí que hace algo, porque su pareja es un equilibrio (puerta de ida y vuelta):
- **El anión de un ácido débil** (HCOO⁻, CH₃COO⁻, CO₃²⁻) **es una base débil**: puede volver a coger el H⁺ que soltó su ácido. Su Kb = Kw/Ka (de dónde sale, justo debajo de la tabla).
- **El catión de una base débil** (NH₄⁺) **es un ácido débil**: puede soltar el H⁺ que cogió el NH₃. Su Ka = Kw/Kb.

**Ejemplo:** formiato potásico 0,250 M (pKa del fórmico = 3,74), el del P10-9.
1. HCOOK → K⁺ + HCOO⁻. El K⁺ viene de la KOH (fuerte): no hace nada. El HCOO⁻ viene del fórmico (débil): es una base.
2. Su pKb = 14 − 3,74 = 10,26 (de dónde sale el 14, justo debajo) → Kb = 10⁻¹⁰·²⁶ = 5,5·10⁻¹¹.
3. Es una base débil (Paso 3): x = √(Kb·c) = √(5,5·10⁻¹¹ · 0,250) = 3,7·10⁻⁶ M de OH⁻.
4. pOH = −log(3,7·10⁻⁶) = 5,43 → pH = 14 − 5,43 = **8,57** (algo básico).

[[IMG img/t10_T_hidrolisis.svg 100%]]

**La regla de las sales (diap. 19-20)**, mirando de qué ácido y de qué base viene cada ion:

| La sal viene de… | Ejemplo | ¿Quién hidroliza? | pH | Problema donde sale |
|---|---|---|---|---|
| ácido fuerte + base fuerte | NaCl, KNO₃ | nadie | 7 | (el NaCl del P10-11) |
| ácido débil + base fuerte | HCOOK, CH₃COONa | el anión coge H⁺ | > 7 | P10-9: 8,57 |
| ácido fuerte + base débil | NH₄Cl | el catión da H⁺ | < 7 | P10-42: 4,78 |
| ácido débil + base débil | acetato de amonio | los dos | depende de Ka y Kb | pregunta del Tipo B (después del tampón) |

**La K del ion** se saca de su pareja: **Ka · Kb = Kw = 10⁻¹⁴**, o con logaritmos, **pKa + pKb = 14** (diap. 19).

⚠️ **De dónde sale** (no está así en la diapositiva). Escribo las dos reacciones de la pareja acético/acetato y las sumo:

| | Reacción | Su K |
|---|---|---|
| El ácido suelta su H⁺ | CH₃COOH + H₂O ⇌ CH₃COO⁻ + H₃O⁺ | Ka |
| La base coge un H⁺ | CH₃COO⁻ + H₂O ⇌ CH₃COOH + OH⁻ | Kb |
| **Sumadas** (el CH₃COOH y el CH₃COO⁻ salen a los dos lados y se tachan) | **H₂O + H₂O ⇌ H₃O⁺ + OH⁻** | **Ka · Kb** |

La suma es **la reacción del agua**, cuya K es Kw. Y sumar reacciones es **multiplicar** sus K (Tema 9, Tipo A, Paso 3, las salas A → B → C). Así que **Ka · Kb = Kw = 10⁻¹⁴**.

**Con logaritmos:** hago −log a los dos lados. El log de una multiplicación es la **suma** de los logs, así que −log Ka + (−log Kb) = −log 10⁻¹⁴, o sea, **pKa + pKb = 14**.

**En la práctica:** ¿me dan el pKa del acético (4,74) y tengo acetato? Su pKb = 14 − 4,74 = 9,26. Con números: Ka = 1,8·10⁻⁵, Kb = 10⁻¹⁴ / 1,8·10⁻⁵ = 5,6·10⁻¹⁰.

#### Paso 5 · Varios H: polipróticos y anfóteros

**Poliprótico** = ácido con **varios H** que puede soltar, uno detrás de otro (H₂A tiene 2; H₃PO₄, 3). Cada H tiene su Ka (Ka1, Ka2, Ka3), y cada una **mucho más pequeña** que la anterior: cuesta más soltar el segundo H⁺, porque el HA⁻ ya tiene carga negativa y «sujeta» más al H⁺ que le queda.

**La película de un H₂A** (con el malónico del P10-7: 0,750 M, Ka1 = 1,58·10⁻³, Ka2 = 1,86·10⁻⁶):
1. **Primera ruptura:** H₂A + H₂O ⇌ HA⁻ + H₃O⁺ (Ka1). Es un ácido débil normal (Paso 2): salen x de HA⁻ y x de H₃O⁺ (x = 0,0337 M).
2. **Segunda ruptura:** HA⁻ + H₂O ⇌ A²⁻ + H₃O⁺ (Ka2). Ka2 es unas 1000 veces más pequeña y además ya hay mucho H₃O⁺ en el vaso que la frena (Le Châtelier: hay mucho producto). **Casi no pasa nada**: el H₃O⁺ que añade es despreciable. Por eso **el pH sale solo de la Ka1** (diap. 18).
3. **¿Cuánto A²⁻ hay?** Escribo la Ka2 y meto lo que ya sé de la 1.ª ruptura, [HA⁻] = [H₃O⁺] = x:

$$K_{a2} = \dfrac{[\text{A}^{2-}]\cdot[\text{H}_3\text{O}^+]}{[\text{HA}^-]} = \dfrac{[\text{A}^{2-}]\cdot x}{x}$$

   La x está arriba y abajo multiplicando, así que **se tacha** (como 5·3/3 = 5). Queda **[A²⁻] = Ka2** = 1,86·10⁻⁶ M. Solo funciona así cuando [HA⁻] y [H₃O⁺] valen lo mismo, es decir, en el ácido H₂A solo.

**Anfótero** = el HA⁻ de un poliprótico (HCO₃⁻, HSO₃⁻, H₂PO₄⁻, HC₂O₄⁻) **echado solo en agua** (como sal: NaHCO₃, NaHSO₃…). Ojo, que se lía fácil: la **Ka1 es la del 1.er H** (H₂A → HA⁻) y la **Ka2 la del 2.º H** (HA⁻ → A²⁻); ninguna es «del anfótero». El HA⁻ está **en medio de la fila** H₂A —(Ka1)→ HA⁻ —(Ka2)→ A²⁻, así que puede ir hacia los dos lados: **soltar** su H (es la 2.ª pérdida, Ka2; hace de ácido) o **coger** un H⁺ y volver a H₂A (es la 1.ª pérdida al revés; hace de base, y su Kb = Kw/**Ka1**, porque al coger el H⁺ se forma H₂A, que es el de la 1.ª pérdida; la Kw/Ka2 es la Kb del A²⁻, no la del HA⁻). Hace las dos cosas un poquito y **se queda en medio** de los dos pKa:

$$\text{pH} = \dfrac{pK_{a1} + pK_{a2}}{2} \quad \text{(diap. 38)}$$

- **Ejemplo:** NaHCO₃ (pKa1 = 6,36, pKa2 = 10,33) → pH = (6,36 + 10,33)/2 = **8,35**.
- **De dónde sale (lo verás con números en el P10-2):** el profesor (Ejercicio 10.5) escribe lo que hace el anfótero con el agua (suelta H₃O⁺ con Ka2, suelta OH⁻ con Kb = Kw/Ka1) más «H₃O⁺ + OH⁻ → agua» (1/Kw), y las suma: queda 2 HA⁻ ⇌ H₂A + A²⁻ (uno le pasa su H a otro), con K = Ka2/Ka1. Se hace la tabla con la x como siempre (c − 2x, x, x) y el pH que sale es justo esta media. La fórmula es el atajo.
- **No depende de la concentración:** NaHCO₃ 0,1 M o 0,01 M dan el mismo pH.
- ⚠️ La fórmula es de la diapositiva; la deducción completa es larga y no la piden. La idea: lo que suelta (2.ª pérdida, Ka2) y lo que coge (1.ª pérdida al revés, Ka1) se compensan, y el pH queda **justo a mitad de camino** entre los dos pKa.

**Todo el tipo A en un dibujo** (ahora que ya has visto cada caso; vuelve a él cuando no sepas por dónde empezar un problema):

[[IMG img/t10_TA_receta.svg 100%]]

**Recuerda en tres líneas:**
1. **¿Qué hay en el vaso?** Fuerte → c. Débil → tabla con Ka o Kb. Sal → mira qué ion hace algo.
2. **Atajo** x = √(K·c) si c > 100·K; si no, segundo grado.
3. **Varios H:** solo cuenta la 1.ª Ka; el anfótero, media de los pKa.

### Antes de los problemas: las herramientas de cálculo

No es química nueva: son las cuentas que vas a hacer en todos los problemas del tipo.

**1. Pasar de pK a K y de K a pK** (calculadora): Ka = 10^(−pKa); pKa = −log Ka. Ejemplo: pKa 4,74 → Ka = 10⁻⁴·⁷⁴ = 1,82·10⁻⁵.

**2. Kw, el puente entre ácido y base:**

$$K_a \cdot K_b = 10^{-14} \qquad pK_a + pK_b = 14 \qquad [\text{OH}^-] = \dfrac{10^{-14}}{[\text{H}_3\text{O}^+]}$$

**3. La ecuación de segundo grado** (cuando no vale el atajo; de dónde sale, paso a paso, en el Paso 2). Con la ecuación x² + K·x − K·c = 0 (K es la Ka o la Kb, y c la concentración), la fórmula queda:

$$x = \dfrac{-K + \sqrt{K^2 + 4\,K\,c}}{2}$$

**4. De gramos a molaridad:** c = (g / M) / V(L). Ejemplo: 1,00 g de Na₂CO₃ (M = 105,99) en 0,100 L → 0,00943 mol / 0,100 L = 0,0943 M.

**5. Presión osmótica y crioscopia (Tema 8)** — muchos problemas de este tipo la piden. El profesor quiere que **no uses la «i»**: escribe los equilibrios y suma las especies.
- **Escribo las reacciones:** la sal se disocia entera (NaA → Na⁺ + A⁻); el débil, en parte (HA ⇌ A⁻ + H₃O⁺, con su tabla).
- **Saco la concentración de cada especie** en el equilibrio: [HA] = c − x, [A⁻] = x, [H₃O⁺] = x, [Na⁺] = c…
- **c_total = la suma** de todas (las moléculas sin romper **y** los iones). En un ácido débil: (c − x) + x + x = **c + x**.
- Π = c_total · R · T, con R = 0,08206 atm·L/(mol·K), la constante de los gases, y T en kelvin.
- ΔTf = Kf · m_total (Kf es la constante crioscópica del Tema 8, la del agua 1,86 °C·kg/mol). La m es la **molalidad** (moles por kg de **agua**), no la molaridad (moles por litro de **disolución**). Si la disolución es diluida y su densidad es la del agua, 1 L de disolución ≈ 1 kg de agua, así que **m ≈ M**.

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

- **«El ácido bromoacético, BrCH₂COOH, tiene un pKa = 2,902»**: es el ácido acético (CH₃COOH) con un Br en lugar de un H. Tiene **un** H que puede soltar: el del –COOH. Es un **ácido débil** (⇌). Ka = 10⁻²·⁹⁰² = **1,253·10⁻³**. Es bastante menos débil que el acético (pKa 4,74), porque el Br «tira» de los electrones y el H se suelta con más facilidad ⚠️ (esto no viene en las diapositivas).
- **«Calcula el valor esperado del punto de congelación de una disolución de BrCH₂COOH (aq) 0,0500 M»**: 0,0500 M es lo que **echo**. Para el punto de congelación uso el Tema 8: ΔTf = Kf·m y Tf = 0 °C − ΔTf.
- **«y de su presión osmótica a 25 °C»**: Π = c_total·R·T, con T = 25 + 273,15 = **298,15 K**.
- **«(Kf(H₂O) = 1,86 °C·m⁻¹)»**: la constante crioscópica del agua: 1,86 °C por cada mol/kg de cosas disueltas.
- **«Considera que la densidad de la disolución es la del agua pura»**: 1 L de disolución pesa 1 kg, que es prácticamente todo agua. Así que **molalidad ≈ molaridad** (m ≈ M).
- **La clave:** el hielo y la membrana «notan» **todo lo que hay disuelto**: el BrCH₂COOH sin romper, el BrCH₂COO⁻ y el H₃O⁺. Sin «i»: escribo el equilibrio, saco la concentración de cada especie y las **sumo**.

**Datos:** c = 0,0500 M · pKa = 2,902 · Kf = 1,86 °C·kg/mol · T = 298,15 K. **Me piden:** Tf y Π.

**Antes de nada: ¿qué pasa en el vaso, momento a momento?**

| Momento | Qué pasa | Qué pienso |
|---|---|---|
| **1** | Echo el ácido: 0,0500 M de BrCH₂COOH | Es un ácido débil: se rompe una parte x (⇌) |
| **2** | Se ha roto x: hay 0,0500 − x de BrCH₂COOH, x de BrCH₂COO⁻ y x de H₃O⁺ | Lo disuelto en total es la suma: 0,0500 + x |
| **3** | El hielo y la membrana notan ese total | ΔTf = Kf·m y Π = c·R·T con 0,0500 + x |

**Lo que vamos a hacer:**
- Paso el pKa a Ka (①) y miro si puedo quitar la x (②).
- Saco x con la ecuación de 2.º grado (③).
- Sumo las tres especies (④).
- Calculo ΔTf y Tf (⑤) y la Π (⑥).

[[PLAN
pKa 2,902 --[① 10^−pKa]--> Ka = 1,253·10⁻³ --[② ¿c > 100·Ka? NO]--> 2.º grado
x²/(0,0500 − x) = Ka --[③ fórmula]--> x = 7,31·10⁻³ M
(0,0500 − x) + x + x --[④ suma]--> 0,0573 M --[⑤ ΔTf = Kf·m]--> !Tf = −0,107 °C
0,0573 M --[⑥ × R·T]--> !Π = 1,40 atm
]]

#### 🧪 Momento 1 · Echo el ácido al agua

[[IMG img/t10_P10-1_L1.svg 100%]]

**① De pKa a Ka**

$$K_a = 10^{-2{,}902} = 1{,}253\cdot 10^{-3}$$

**La reacción y la tabla** (como el 10.1 del profesor):

**Reacción** BrCH₂COOH + H₂O ⇌ BrCH₂COO⁻ + H₃O⁺

| | BrCH₂COOH | BrCH₂COO⁻ | H₃O⁺ |
|---|---|---|---|
| Inicio (M) | 0,0500 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,0500 − x** | **x** | **x** |

$$K_a = \dfrac{[\text{BrCH}_{2}\text{COO}^{-}]\cdot[\text{H}_{3}\text{O}^{+}]}{[\text{BrCH}_{2}\text{COOH}]} = \dfrac{x\cdot x}{0{,}0500 - x} = 1{,}253\cdot10^{-3}$$

**② ¿Puedo quitar la x?** Para eso c tendría que ser más de 100 veces la Ka. Pero 100·Ka = 0,1253, y c = 0,0500 es **más pequeña**. **No**: el ácido se rompe bastante y la x no se puede tirar. (Si la tirara, me saldría x = √(Ka·c) = 7,9·10⁻³ en vez de 7,31·10⁻³: un 8 % de error.)

**③ La ecuación de 2.º grado, paso a paso**
1. Escribo la Ka: x² / (0,0500 − x) = 1,253·10⁻³.
2. Paso el (0,0500 − x) multiplicando al otro lado: x² = 1,253·10⁻³ · (0,0500 − x).
3. Reparto: 1,253·10⁻³ · 0,0500 = **6,265·10⁻⁵**. Queda x² = 6,265·10⁻⁵ − 1,253·10⁻³·x.
4. Paso todo a la izquierda: **x² + 1,253·10⁻³·x − 6,265·10⁻⁵ = 0**.
5. Leo los tres números: a = 1 (lo que va con x²), b = 1,253·10⁻³ (lo que va con x) y número suelto = −6,265·10⁻⁵.
6. Fórmula: x = [−b + √(b² − 4·a·(número suelto))] / (2·a). Me quedo con el «+», porque con el «−» sale una x negativa, y no hay concentraciones negativas.
7. Dentro de la raíz: b² = (1,253·10⁻³)² = 1,570·10⁻⁶; −4·1·(−6,265·10⁻⁵) = +2,506·10⁻⁴. Suma: **2,522·10⁻⁴**.
8. Raíz: √(2,522·10⁻⁴) = **0,01588**.
9. x = (−0,001253 + 0,01588) / 2 = 0,01463 / 2 = **7,31·10⁻³ M**.

$$x = \dfrac{-1{,}253\cdot 10^{-3} + \sqrt{(1{,}253\cdot 10^{-3})^2 + 4\cdot 6{,}265\cdot 10^{-5}}}{2} = 7{,}31\cdot 10^{-3}\ \text{M}$$

**Compruebo** metiendo la x en la Ka: (7,31·10⁻³)² / (0,0500 − 0,00731) = 5,34·10⁻⁵ / 0,04269 = 1,25·10⁻³ ✔.

**¿Cuánto se ha roto?** 7,31·10⁻³ / 0,0500 = **14,6 %**. Es mucho para un débil, y por eso hacía falta el 2.º grado. De paso, pH = −log(7,31·10⁻³) = 2,14.

#### 🧪 Momento 2 · El equilibrio: todo lo que hay disuelto

[[IMG img/t10_P10-1_L2.svg 100%]]

**④ Concentración total** (sumo la fila del equilibrio)
1. [BrCH₂COOH] = 0,0500 − 0,00731 = **0,0427 M**.
2. [BrCH₂COO⁻] = **0,00731 M**.
3. [H₃O⁺] = **0,00731 M**.
4. Suma: 0,0427 + 0,00731 + 0,00731 = **0,0573 M**. Las x se juntan: (0,0500 − x) + x + x = 0,0500 + x.

$$c_{total} = (0{,}0500 - x) + x + x = 0{,}0500 + x = 0{,}0573\ \text{M} \approx 0{,}0573\ \text{m}$$

**¿Tiene sentido?** Hay más de los 0,0500 que eché, porque lo que se rompe da dos cosas. Pero mucho menos del doble, porque solo se rompe el 14,6 % ✔.

#### 🧪 Momento 3 · Lo que notan el hielo y la membrana

**⑤ Punto de congelación** (Tema 8: ΔTf = Kf·m)
1. ΔTf = 1,86 · 0,0573 = **0,107 °C**: es lo que **baja** el punto de congelación.
2. El agua pura congela a 0 °C, así que Tf = 0 − 0,107 = **−0,107 °C**.

$$\Delta T_f = 1{,}86\ \tfrac{^\circ\text{C·kg}}{\text{mol}} \cdot 0{,}0573\ \tfrac{\text{mol}}{\text{kg}} = 0{,}107\ ^\circ\text{C} \quad\Rightarrow\quad T_f = -0{,}107\ ^\circ\text{C}$$

**⑥ Presión osmótica** (Tema 8: Π = c_total·R·T, con R = 0,08206 atm·L/(mol·K))
1. Multiplico: 0,0573 · 0,08206 = 4,70·10⁻³.
2. Por 298,15: 4,70·10⁻³ · 298,15 = **1,40 atm**.

$$\Pi = 0{,}0573 \cdot 0{,}08206 \cdot 298{,}15 = 1{,}40\ \text{atm}$$

**¿Tiene sentido?** Si no se rompiera nada (solo 0,0500 M), saldría ΔTf = 0,093 °C y Π = 1,22 atm. Como algo se rompe, ambas salen un poco mayores ✔.

**Resultado: Tf = −0,107 °C · Π = 1,40 atm** (α = 14,6 %; igual que el profesor ✔)

**Lo que tienes que llevarte:**
- **Ka → x (tabla) → suma de la fila del equilibrio (c + x) → coligativa.** Es el camino de ida; el P10-3 es el de vuelta.
- **Comprueba el atajo** (c > 100·Ka). Con pKa < 3 casi nunca vale.
- **Repaso del Tema 8:** las coligativas dependen de **todo lo disuelto**, roto o sin romper. Sin «i»: equilibrio → cada especie → suma.

##### P10-2 · Segundo parcial, 15 de enero de 2020 (ej. 2) · Oxálico + NaOH en la misma cantidad: pH y Π

[[SOL 115:322-410]]

[[IMG img/t10_P10-2.svg 100%]]

### Los detalles del enunciado

- **«100,0 mL de ácido oxálico (HOOC-COOH) 0,500 M»**: el oxálico tiene **dos** grupos COOH, así que tiene **dos H que puede soltar**: es **diprótico** (Paso 5). Lo escribo **H₂C₂O₄** (Ox = el resto de la molécula). Cuánto hay: 100,0 mL · 0,500 M = **50,0 mmol**.
- **«después de añadir 100,0 mL de NaOH 0,500 M»**: 100,0 · 0,500 = **50,0 mmol** de NaOH, una **base fuerte** (Paso 0).
- **«pKa1 = 1,25, pKa2 = 4,27»**: los dos H **no** salen igual de fácil. Cuanto más pequeño el pKa, más fácil sale el H: el **primero** sale muy fácil (1,25) y el **segundo** cuesta más (4,27).
- **«Calcula el pH y la presión osmótica… de dicha disolución»**: de la mezcla, que tiene 100,0 + 100,0 = **200,0 mL**.

**Datos:** 50,0 mmol H₂C₂O₄ · 50,0 mmol NaOH · V = 200,0 mL · pKa1 = 1,25 · pKa2 = 4,27. **Me piden:** pH y Π.

### Lo nuevo de este problema: echo un fuerte sobre un débil

Hasta ahora en el vaso había **una** sustancia. Aquí hay **dos**, y una es fuerte. Lo que pasa, en tres ideas:

**1. La NaOH se rompe entera** en cuanto toca el agua (es fuerte, puerta de solo ida):

**Reacción** NaOH → Na⁺ + OH⁻

Así que echar 50,0 mmol de NaOH es echar **50,0 mmol de OH⁻** y **50,0 mmol de Na⁺**. El Na⁺ viene de un fuerte: **no hace nada** en toda la película (espectador, Paso 4). Solo cuenta al final, en la Π.

**2. El OH⁻ le arranca un H⁺ al oxálico, y lo hace hasta el final.** El OH⁻ es una base fuerte: coge H⁺ con muchísimas ganas y **no lo devuelve** (con ese H⁺ forma H₂O, agua). Por eso esta reacción va con **→** y no con ⇌: no es un equilibrio, es «hasta que se acabe uno de los dos».

**3. ¿Cuál de los dos H le quita?** El **primero**, el que sale más fácil (pKa1 = 1,25). Mientras quede algún oxálico con sus dos H, el OH⁻ va a por el H fácil de ese. Solo cuando **todos** han perdido el primero, el OH⁻ que sobrara empezaría con el segundo. (Aquí no sobra, ahora lo ves.)

**Reacción** H₂C₂O₄ + OH⁻ → HC₂O₄⁻ + H₂O

**Cómo se lee:** un oxálico con dos H (H₂C₂O₄) + un OH⁻ → un oxálico que ya solo tiene **un** H (HC₂O₄⁻, con carga − porque ha perdido un H⁺) + una molécula de agua.

### Qué pasa en el vaso, momento a momento (mira el dibujo)

- **Momento 1 (antes de echar nada):** 50,0 mmol de H₂C₂O₄ en 100 mL. Se rompe muy poco por su cuenta; no me importa, porque lo siguiente lo cambia todo.
- **Momento 2 (echo la NaOH):** entran 50,0 mmol de OH⁻ y 50,0 de Na⁺. Cada OH⁻ le quita su primer H a un H₂C₂O₄. Hay **50 OH⁻ y 50 H₂C₂O₄**: como hacer bocadillos con 50 panes y 50 lonchas, **se acaban los dos a la vez**. No sobra nada.
- **Momento 3 (lo que queda):** 50,0 mmol de **HC₂O₄⁻** y 50,0 mmol de **Na⁺**, en 200,0 mL. Ni H₂C₂O₄ ni OH⁻.

La tabla de mmol (el Na⁺ va aparte porque no reacciona):

| | H₂C₂O₄ | OH⁻ | HC₂O₄⁻ |
|---|---|---|---|
| Antes (mmol) | 50,0 | 50,0 | 0 |
| Reacciona | −50,0 | −50,0 | +50,0 |
| **Después** | **0** | **0** | **50,0** |

Y además, sin tocarlo: **Na⁺ = 50,0 mmol** (los que trajo la NaOH).

### Antes de seguir: de quién es cada pKa (que no se te mezclen)

El oxálico tiene **dos** H y los suelta **uno detrás de otro**. Cada vez que suelta uno hay una reacción distinta, y **cada reacción tiene su Ka**:

**Reacción** H₂C₂O₄ ⇌ HC₂O₄⁻ + H⁺

Esa es la **1.ª pérdida**: el oxálico entero suelta su **primer** H. Su constante es la **Ka1** (pKa1 = 1,25).

**Reacción** HC₂O₄⁻ ⇌ C₂O₄²⁻ + H⁺

Esa es la **2.ª pérdida**: el que ya ha perdido uno suelta el **segundo** H. Su constante es la **Ka2** (pKa2 = 4,27).

O sea, en fila: **H₂C₂O₄ —(Ka1)→ HC₂O₄⁻ —(Ka2)→ C₂O₄²⁻**. La Ka1 es del primer H y la Ka2 del segundo. **Ninguna de las dos «es del anfótero»**.

### ¿Y qué hace el HC₂O₄⁻ que ha quedado? Es un anfótero

Mira dónde está el HC₂O₄⁻ en esa fila: **justo en medio**. Es lo que **sale** de la 1.ª pérdida y lo que **entra** en la 2.ª. Por eso puede ir hacia los dos lados (es lo que en el Paso 5 llamamos **anfótero**):

- **Hacia la derecha** (hace de **ácido**): suelta su H, que es el **segundo** H del oxálico. Es la 2.ª pérdida tal cual → **Ka2**. Tira el pH **hacia abajo** (suelta H⁺).
- **Hacia la izquierda** (hace de **base**): coge un H⁺ y vuelve a ser H₂C₂O₄. Tira el pH **hacia arriba** (se come H⁺). Escrita como base en agua: HC₂O₄⁻ + H₂O ⇌ H₂C₂O₄ + OH⁻. Su constante es una **Kb**, y la Kb se saca con la regla del Paso 4, **Ka · Kb = Kw**, usando la Ka **de su propia pareja**. ¿Cuál es su pareja? La que se forma al coger el H⁺: el **H₂C₂O₄**. Y el H₂C₂O₄ → HC₂O₄⁻ es la **1.ª pérdida**. Así que:

$$K_b(\text{HC}_2\text{O}_4^-) = \dfrac{K_w}{K_{a1}} = \dfrac{10^{-14}}{10^{-1{,}25}} = 1{,}8\cdot 10^{-13}$$

**¡Ojo, la trampa!** La Kb que sale de la Ka2 (Kw/Ka2 = 10⁻¹⁴ / 10⁻⁴·²⁷ = 1,9·10⁻¹⁰) **no es la del HC₂O₄⁻**: es la del **C₂O₄²⁻** cuando coge un H⁺ y se convierte en HC₂O₄⁻ (la pareja HC₂O₄⁻/C₂O₄²⁻ es la de la 2.ª pérdida). Regla para no liarte: **la Kb de una especie sale de la Ka de la especie que se forma cuando coge el H⁺**. El HC₂O₄⁻ cogiendo H⁺ da H₂C₂O₄ → Ka1. El C₂O₄²⁻ cogiendo H⁺ da HC₂O₄⁻ → Ka2 (es lo del P10-6 con el carbonato: Kb1 = Kw/Ka2).

Las dos cosas pasan solo un poco (⇌) y se compensan: el pH se queda **a mitad de camino** entre el pKa del primer H y el del segundo. Por eso, como viste en el Paso 5 con el bicarbonato:

$$\text{pH} = \dfrac{pK_{a1} + pK_{a2}}{2}$$

**Lo que vamos a hacer:** mmol (①). La NaOH reacciona entera con el primer H (②). Escribo lo que hace el HC₂O₄⁻ con el agua y lo junto en una reacción, como el profesor (③). Tabla con la x, como siempre (④). Con la x, el pH (⑤) y la Π (⑥).

[[PLAN
50 mmol H₂C₂O₄ + 50 mmol OH⁻ --[① ② reaccionan enteros (1 a 1)]--> 0,250 M HC₂O₄⁻ + 0,250 M Na⁺ --[③ sus reacciones con el agua, sumadas]--> 2 HC₂O₄⁻ ⇌ H₂C₂O₄ + C₂O₄²⁻
2 HC₂O₄⁻ ⇌ H₂C₂O₄ + C₂O₄²⁻ --[④ tabla con x]--> x = 0,00728 M --[⑤ Ka1]--> !pH
x = 0,00728 M --[⑥ sumo todo × R·T]--> !Π
]]

**① Los mmol**

$$n(\text{H}_2\text{C}_2\text{O}_4) = 100{,}0 \cdot 0{,}500 = 50{,}0\ \text{mmol} \qquad n(\text{OH}^-) = n(\text{Na}^+) = 100{,}0 \cdot 0{,}500 = 50{,}0\ \text{mmol}$$

**② La NaOH reacciona** (momento 2): 50,0 de OH⁻ con 50,0 de H₂C₂O₄, uno a uno. Se gastan los dos. Quedan **50,0 mmol de HC₂O₄⁻** y los 50,0 de Na⁺, que miran. En concentración, en los 200,0 mL (mmol/mL = mol/L = M):

$$[\text{HC}_2\text{O}_4^-]_0 = \dfrac{50{,}0\ \text{mmol}}{200{,}0\ \text{mL}} = 0{,}250\ \text{M} \qquad [\text{Na}^+] = \dfrac{50{,}0}{200{,}0} = 0{,}250\ \text{M}$$

El «₀» quiere decir **al principio**: es lo que hay **antes** de que el anfótero se mueva, igual que la «c» de la primera fila de la tabla de un ácido débil (Paso 2). Ahora el HC₂O₄⁻ se va a mover un poco y bajará. El Na⁺ no: se queda en 0,250 M para siempre.

**③ Qué hace el HC₂O₄⁻ con el agua, y cómo lo junta el profesor** (así lo hace él en el Ejercicio 10.5, con el bicarbonato)

**Momento a momento en el vaso:** el HC₂O₄⁻ hace a la vez las dos cosas que vimos arriba, cada una **con el agua**:

**Reacción** HC₂O₄⁻ + H₂O ⇌ C₂O₄²⁻ + H₃O⁺

Unos HC₂O₄⁻ le **dan** su H al agua: aparecen C₂O₄²⁻ y **H₃O⁺**. Manda la **Ka2**.

**Reacción** HC₂O₄⁻ + H₂O ⇌ H₂C₂O₄ + OH⁻

Otros HC₂O₄⁻ le **quitan** un H al agua: aparecen H₂C₂O₄ y **OH⁻**. Hace de base, así que manda su **Kb**, que sale de la Ka1 (lo vimos arriba): Kb = Kw/Ka1.

**Reacción** H₃O⁺ + OH⁻ ⇌ H₂O + H₂O

Y el **H₃O⁺** de la primera y el **OH⁻** de la segunda **se encuentran en el vaso y se hacen agua** (es la del agua, Kw, pero al revés: su K es 1/Kw).

**¿Qué ha pasado al final, mirando el vaso entero?** Un HC₂O₄⁻ ha soltado un H y otro ha cogido uno. El agua no ha ganado ni perdido nada (da un H en una reacción y lo recupera en la otra), y el H₃O⁺ y el OH⁻ han desaparecido juntándose. Lo que queda es:

**Reacción** 2 HC₂O₄⁻ ⇌ H₂C₂O₄ + C₂O₄²⁻

**Por qué se puede hacer así (sumar).** Pongo las tres reacciones una debajo de otra y junto **todo lo de la izquierda** con **todo lo de la derecha**, como si fuera una sola. Lo que sale **a los dos lados** se tacha (en rojo), igual que en matemáticas 5 + a = 3 + a + 2 deja 5 = 3 + 2:

$$\begin{array}{rcl} \text{HC}_2\text{O}_4^- + \textcolor{red}{\cancel{\text{H}_2\text{O}}} & \rightleftharpoons & \text{C}_2\text{O}_4^{2-} + \textcolor{red}{\cancel{\text{H}_3\text{O}^+}} \\ \text{HC}_2\text{O}_4^- + \textcolor{red}{\cancel{\text{H}_2\text{O}}} & \rightleftharpoons & \text{H}_2\text{C}_2\text{O}_4 + \textcolor{red}{\cancel{\text{OH}^-}} \\ \textcolor{red}{\cancel{\text{H}_3\text{O}^+}} + \textcolor{red}{\cancel{\text{OH}^-}} & \rightleftharpoons & \textcolor{red}{\cancel{\text{H}_2\text{O}}} + \textcolor{red}{\cancel{\text{H}_2\text{O}}} \\ \hline 2\,\text{HC}_2\text{O}_4^- & \rightleftharpoons & \text{H}_2\text{C}_2\text{O}_4 + \text{C}_2\text{O}_4^{2-} \end{array}$$

**¿Y la K?** Al sumar reacciones, **sus K se multiplican**. No hace falta creérselo: lo compruebo escribiendo cada K como su fracción y multiplicándolas. Lo que está arriba en una y abajo en otra se tacha (como 3/5 · 5/2 = 3/2):

$$K_{a2}\cdot K_b \cdot \dfrac{1}{K_w} = \dfrac{[\text{C}_2\text{O}_4^{2-}]\,\textcolor{red}{\cancel{[\text{H}_3\text{O}^+]}}}{[\text{HC}_2\text{O}_4^-]} \cdot \dfrac{[\text{H}_2\text{C}_2\text{O}_4]\,\textcolor{red}{\cancel{[\text{OH}^-]}}}{[\text{HC}_2\text{O}_4^-]} \cdot \dfrac{1}{\textcolor{red}{\cancel{[\text{H}_3\text{O}^+]}}\,\textcolor{red}{\cancel{[\text{OH}^-]}}} = \dfrac{[\text{H}_2\text{C}_2\text{O}_4]\,[\text{C}_2\text{O}_4^{2-}]}{[\text{HC}_2\text{O}_4^-]^2}$$

¡Lo que queda es justo la K de la reacción sumada! (El HC₂O₄⁻ sale al cuadrado porque está dos veces abajo.) Y con números, como Kb = Kw/Ka1, la Kw también se tacha:

$$K = K_{a2}\cdot \dfrac{\cancel{K_w}}{K_{a1}} \cdot \dfrac{1}{\cancel{K_w}} = \dfrac{K_{a2}}{K_{a1}} = \dfrac{5{,}37\cdot 10^{-5}}{0{,}0562} = 9{,}55\cdot 10^{-4}$$

Es una K **pequeña**: la reacción pasa **muy poco** (lo esperado: el HC₂O₄⁻ casi no se mueve).

**④ La tabla con la x** (momento 4)

**Reacción** 2 HC₂O₄⁻ ⇌ H₂C₂O₄ + C₂O₄²⁻

**¿Por qué el H₂C₂O₄ empieza en 0, si el enunciado me da oxálico?** Porque el oxálico del enunciado **ya no existe**: en el paso ② la NaOH le quitó el primer H a los 50 mmol, y **todos** se convirtieron en HC₂O₄⁻ (en la tabla de mmol quedaban 0 de H₂C₂O₄). Así que, justo antes de este equilibrio, en el vaso solo hay HC₂O₄⁻ y Na⁺. El H₂C₂O₄ de esta tabla es **otro, nuevo**: el poquito que **vuelve a formarse** cuando un HC₂O₄⁻ coge un H. Ese poquito es la x.

| Momento | H₂C₂O₄ en el vaso |
|---|---|
| ① Lo que te dan | 50 mmol (0,500 M en 100 mL) |
| ② Después de la NaOH | **0** (se convirtió todo en HC₂O₄⁻) |
| ④ En el equilibrio del anfótero | **x** = 0,0073 M (vuelve a aparecer un poquito) |

x = lo que se forma de H₂C₂O₄ (y de C₂O₄²⁻, que sale a la vez, uno de cada). Por cada uno que se forma se gastan **dos** HC₂O₄⁻ (el que da el H y el que lo coge): por eso **−2x**.

| | 2 HC₂O₄⁻ | H₂C₂O₄ | C₂O₄²⁻ |
|---|---|---|---|
| Principio (M) | 0,250 | 0 | 0 |
| Cambio | −2x | +x | +x |
| **Equilibrio** | **0,250 − 2x** | **x** | **x** |

Escribo la K (lo de la derecha multiplicado entre lo de la izquierda; el 2 de delante del HC₂O₄⁻ pasa a ser un **cuadrado**, igual que en el Tema 9):

$$9{,}55\cdot 10^{-4} = \dfrac{[\text{H}_2\text{C}_2\text{O}_4]\cdot[\text{C}_2\text{O}_4^{2-}]}{[\text{HC}_2\text{O}_4^-]^2} = \dfrac{x \cdot x}{(0{,}250 - 2x)^2} = \dfrac{x^2}{(0{,}250 - 2x)^2}$$

**Despeje.** Arriba y abajo hay cuadrados, así que hago la **raíz cuadrada a los dos lados** y desaparecen (igual que 9/4 = 3²/2², y su raíz es 3/2):

$$\sqrt{9{,}55\cdot 10^{-4}} = \dfrac{x}{0{,}250 - 2x} \quad\Rightarrow\quad 0{,}0309 = \dfrac{x}{0{,}250 - 2x}$$

Paso el denominador multiplicando al otro lado y reparto:

$$0{,}0309 \cdot (0{,}250 - 2x) = x \quad\Rightarrow\quad 0{,}00773 - 0{,}0618\,x = x$$

Junto las x en un lado (sumo 0,0618x a los dos lados) y divido:

$$0{,}00773 = 1{,}0618\,x \quad\Rightarrow\quad x = \dfrac{0{,}00773}{1{,}0618} = 0{,}00728\ \text{M}$$

**Compruebo:** 0,250 − 2·0,00728 = 0,2354; y 0,00728 / 0,2354 = 0,0309 ✔.

**Lo que hay en el equilibrio:**
- [HC₂O₄⁻] = 0,250 − 2x = **0,235 M** (ha bajado un poco desde 0,250: lo que preguntabas)
- [H₂C₂O₄] = x = **0,0073 M**
- [C₂O₄²⁻] = x = **0,0073 M**
- [Na⁺] = **0,250 M** (no hace nada)

[[IMG img/t10_P10-2_reparto.svg 100%]]

**⑤ El pH** (momento 5)

Ya sé cuánto hay de cada cosa. El H₃O⁺ lo saco de la Ka1, porque en su fórmula ya conozco todo menos el H₃O⁺:

$$K_{a1} = \dfrac{[\text{HC}_2\text{O}_4^-]\cdot[\text{H}_3\text{O}^+]}{[\text{H}_2\text{C}_2\text{O}_4]} \quad\Rightarrow\quad 0{,}0562 = \dfrac{0{,}2354 \cdot [\text{H}_3\text{O}^+]}{0{,}00728}$$

Despejo: paso el 0,00728 multiplicando a la izquierda y el 0,2354 dividiendo:

$$[\text{H}_3\text{O}^+] = \dfrac{0{,}0562 \cdot 0{,}00728}{0{,}2354} = 1{,}74\cdot 10^{-3}\ \text{M} \quad\Rightarrow\quad \text{pH} = -\log(1{,}74\cdot 10^{-3}) = 2{,}76$$

**¡Es lo mismo que da la fórmula de la diapositiva!** pH = (pKa1 + pKa2)/2 = (1,25 + 4,27)/2 = 2,76. En el examen puedes usar directamente la fórmula; la tabla es para que veas de dónde sale y qué pasa en el vaso.

**De dónde sale la fórmula** (el profesor lo hace así al final del Ejercicio 10.5). Lo hago con letras: c en vez de 0,250.
1. Si la x es pequeña, c − 2x ≈ c. La raíz de la tabla queda x/c = √(Ka2/Ka1), o sea, **x = c·√(Ka2/Ka1)**.
2. El H₃O⁺ de la Ka1 (paso ⑤): [H₃O⁺] = Ka1·x/c = Ka1·√(Ka2/Ka1). Meto el Ka1 dentro de la raíz (al entrar se eleva al cuadrado): √(Ka1²·Ka2/Ka1) = **√(Ka1·Ka2)**. ¡La c se ha ido! Por eso el pH de un anfótero **no depende de la concentración**.
3. Con números: √(0,0562 · 5,37·10⁻⁵) = √(3,02·10⁻⁶) = 1,74·10⁻³ M ✔ (lo mismo que arriba).
4. Con −log: la raíz es «elevar a 1/2», y el log baja el 1/2 delante; el log de una multiplicación es la suma de los log. Así: pH = −log √(Ka1·Ka2) = ½·(−log Ka1 − log Ka2) = **(pKa1 + pKa2)/2**.

**¿Tiene sentido?** Sí: es ácido (2,76 < 7) porque el HC₂O₄⁻ suelta su segundo H con bastante facilidad (pKa2 = 4,27 es pequeño). Y es menos ácido que el oxálico solo, porque la NaOH ya se ha comido la mitad de los H.

**⑥ La presión osmótica** (momento 6)

**¿Para qué quiero las concentraciones?** La Π (presión osmótica, P10-1 y Tema 8) depende de **cuántas partículas disueltas hay por litro**, sean del tipo que sean: un Na⁺ empuja igual que un HC₂O₄⁻. Por eso sumo las concentraciones de **todo** lo disuelto (el agua no, que es el disolvente). Con la fila de equilibrio de la tabla:

$$c_{total} = \underbrace{0{,}250}_{\text{Na}^+} + \underbrace{(0{,}250 - 2x)}_{\text{HC}_2\text{O}_4^-} + \underbrace{x}_{\text{H}_2\text{C}_2\text{O}_4} + \underbrace{x}_{\text{C}_2\text{O}_4^{2-}} + \underbrace{0{,}0017}_{\text{H}_3\text{O}^+}$$

**Mira qué pasa con las x:** −2x + x + x = 0, **se van**. Es lógico: por cada dos HC₂O₄⁻ que se gastan aparecen dos partículas nuevas (un H₂C₂O₄ y un C₂O₄²⁻). El número de oxalatos no cambia, solo cambian de forma. Queda:

$$c_{total} = 0{,}250 + 0{,}250 + 0{,}0017 = 0{,}5017\ \text{M}$$

El 0,0017 es el H₃O⁺ libre del vaso (el del pH, ⑤). Y el **x** del H₂C₂O₄ **no** es el oxálico del enunciado (ese se lo comió entero la NaOH en ②): es el poquito que vuelve a formarse en el equilibrio del anfótero (④).

Π = c_total · R · T, con R = 0,08206 atm·L/(mol·K) (la constante de los gases) y T = 25 + 273,15 = 298,15 K:

$$\Pi = 0{,}5017 \cdot 0{,}08206 \cdot 298{,}15 = 12{,}3\ \text{atm}$$

Es justo lo que da el profesor (**12,3 atm**). Si te olvidas del H₃O⁺ y pones 0,500 M, sale 12,2 atm: casi lo mismo, pero el bueno es 12,3.

RESULTADO: **pH = 2,76 · Π = 12,3 atm**

**Lo que tienes que llevarte:**
- **Si echas un fuerte sobre un débil, primero lo haces reaccionar entero** (→, tabla de mmol) y **después** miras qué ha quedado en el vaso.
- **El OH⁻ va siempre a por el H más fácil** (el del pKa más pequeño).
- **pKa1 = la del 1.er H que se pierde (H₂C₂O₄ → HC₂O₄⁻); pKa2 = la del 2.º (HC₂O₄⁻ → C₂O₄²⁻).** El anfótero está entre las dos pérdidas, y por eso su pH es la media.
- **Diprótico + NaOH en la misma cantidad (1 a 1)**: solo queda el anfótero HA⁻, y el pH es la media de los dos pKa.
- **El Na⁺ no hace nada, pero cuenta en la Π.** Y los iones que ya están sueltos no se vuelven a «disolver»: se divide entre el volumen y se suman.
- **El anfótero, como el profesor:** sus reacciones con el agua (suelta H₃O⁺ con Ka2; suelta OH⁻ con Kb = Kw/Ka1; el H₃O⁺ y el OH⁻ se hacen agua con 1/Kw) sumadas dan 2 HC₂O₄⁻ ⇌ H₂C₂O₄ + C₂O₄²⁻ con K = Ka2/Ka1. Tabla 0,250 − 2x, x, x; raíz a los dos lados; el H₃O⁺ de la Ka1. Sale lo mismo que con la fórmula (pKa1 + pKa2)/2, porque [H₃O⁺] = √(Ka1·Ka2).
- **Para la Π, las x se van** (−2x + x + x = 0): los oxalatos cambian de forma pero siguen siendo 0,250 M. Solo se suma el H₃O⁺ libre.

##### P10-3 · Segundo parcial, 17 de enero de 2019 (ej. 2) · Ácido HA: α y Ka a partir de la presión osmótica

[[SOL 100:246-323]]

[[IMG img/t10_P10-3.svg 100%]]

⚠️ **Viene del Tema 8** (era el P8-14). Es el P10-1 al revés: allí iba de la Ka a la coligativa; aquí, de la coligativa a la Ka. La parte de Π sirve de **repaso del Tema 8**.

### Los detalles del enunciado

- **«Una disolución acuosa de un ácido monoprótico HA 0,100 M»**: «monoprótico» quiere decir que tiene **un** H para soltar. No dicen cuál es, así que lo llamo **HA** (A = el resto de la molécula). Es débil (⇌): HA + H₂O ⇌ A⁻ + H₃O⁺. 0,100 M es lo que **echo**.
- **«tiene una presión osmótica de 3,22 atm a 25 °C»**: la Π depende de **todo lo que hay disuelto de verdad**: el HA sin romper + el A⁻ + el H₃O⁺. Es el dato que me va a decir **cuánto se ha roto**. T = 25 + 273,15 = **298,15 K**.
- **«¿Cuál es el porcentaje de ionización del ácido a esta concentración»**: el % de HA que se ha roto: α = (lo roto / lo que eché) · 100.
- **«y su Ka?»**: la constante del equilibrio, con las concentraciones del equilibrio.

**Datos:** c = 0,100 M · Π = 3,22 atm · T = 298,15 K. **Me piden:** α (%) y Ka.

**Antes de nada: ¿qué pasa en el vaso, momento a momento?**

| Momento | Qué pasa | Qué pienso |
|---|---|---|
| **1** | Echo 0,100 M de HA | Se rompe una parte x, pero no sé cuánto vale |
| **2** | Equilibrio: 0,100 − x de HA, x de A⁻ y x de H₃O⁺ | En total hay 0,100 + x disuelto; eso es lo que nota la membrana |
| **3** | Mido la Π: 3,22 atm | Con Π = c·R·T saco el total → saco x → α y Ka |

**Lo que vamos a hacer:**
- Con la Π saco la concentración total de lo disuelto (①).
- La igualo a la suma de la fila del equilibrio, 0,100 + x, y saco x (②).
- Con x, el porcentaje (③) y la Ka (④).

[[PLAN
Π = 3,22 atm --[① c = Π/(R·T)]--> c_total = 0,1316 M
0,100 + x = 0,1316 --[② despejo x]--> x = 0,0316 M
x / 0,100 --[③ × 100]--> !α = 32 %
x² / (0,100 − x) --[④ Ka]--> !Ka = 1,5·10⁻²
]]

#### 🧪 Momento 1 · Echo el HA al agua

[[IMG img/t10_P10-3_L1.svg 100%]]

**La reacción y la tabla** (como el 10.1 del profesor, pero aquí x no la saco con la Ka, porque **la Ka es lo que me piden**):

**Reacción** HA + H₂O ⇌ A⁻ + H₃O⁺

| | HA | A⁻ | H₃O⁺ | Suma de las tres |
|---|---|---|---|---|
| Inicio (M) | 0,100 | 0 | 0 | 0,100 |
| Cambio | −x | +x | +x | |
| **Equilibrio** | **0,100 − x** | **x** | **x** | **0,100 + x** |

Fíjate en la última columna: si no se rompiera nada, habría 0,100 M disuelto. Si se rompiera todo, 0,200 M (0,100 de A⁻ + 0,100 de H₃O⁺). Como es débil, saldrá **algo en medio**, y lo que pase de 0,100 es justo **lo roto (x)**.

#### 🧪 Momento 2 · El equilibrio: lo que nota la membrana

[[IMG img/t10_P10-3_L2.svg 100%]]

**① Concentración total de lo disuelto** (Tema 8: Π = c·R·T; despejo c pasando R·T dividiendo)
1. Π = c·R·T, así que c = Π / (R·T).
2. R·T = 0,08206 · 298,15 = **24,47**.
3. c_total = 3,22 / 24,47 = **0,1316 M**.

$$c_{total} = \dfrac{\Pi}{R\,T} = \dfrac{3{,}22}{0{,}08206 \cdot 298{,}15} = 0{,}1316\ \text{M}$$

**② Lo que se ha roto** (la suma de la fila del equilibrio tiene que dar eso)
1. (0,100 − x) + x + x = 0,1316.
2. Junto las x: −x + x + x = +x. Queda 0,100 + x = 0,1316.
3. Paso el 0,100 restando: x = 0,1316 − 0,100 = **0,0316 M**.

$$(0{,}100 - x) + x + x = 0{,}100 + x = 0{,}1316 \quad\Rightarrow\quad x = 0{,}0316\ \text{M}$$

Así que en el equilibrio hay [HA] = 0,100 − 0,0316 = **0,0684 M**, [A⁻] = [H₃O⁺] = **0,0316 M**. (De paso, pH = −log 0,0316 = 1,50.)

**③ Porcentaje de ionización**

$$\alpha = \dfrac{0{,}0316}{0{,}100}\cdot 100 = 31{,}6\ \% \approx 32\ \%$$

**④ La Ka** (meto las concentraciones del equilibrio)
1. Arriba: [A⁻]·[H₃O⁺] = 0,0316 · 0,0316 = **9,99·10⁻⁴**.
2. Abajo: [HA] = **0,0684**.
3. Ka = 9,99·10⁻⁴ / 0,0684 = **1,46·10⁻²** ≈ 1,5·10⁻².

$$K_a = \dfrac{[\text{A}^-]\cdot[\text{H}_3\text{O}^+]}{[\text{HA}]} = \dfrac{0{,}0316\cdot 0{,}0316}{0{,}100 - 0{,}0316} = \dfrac{9{,}99\cdot 10^{-4}}{0{,}0684} = 1{,}46\cdot 10^{-2}$$

**Ojo:** aquí **no** se puede quitar la x de abajo. Se ha roto un 32 %, y si pusiera 0,100 en vez de 0,0684 me saldría 1,0·10⁻², que está mal.

**Compruebo** al revés: con Ka = 1,46·10⁻² y c = 0,100, la ecuación de 2.º grado da x = 0,0316 → total 0,1316 → Π = 0,1316 · 24,47 = 3,22 atm ✔.

**¿Tiene sentido?** Ka ≈ 10⁻² es un ácido débil «de los fuertes»: por eso se rompe tanto (32 %) ✔.

**Resultado: α ≈ 32 % · Ka ≈ 1,5·10⁻²** (igual que el profesor ✔)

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
- **Momento 3:** el H₂PO₄⁻ podría soltar otro H⁺ (Ka2), pero con Ka2 = 6,3·10⁻⁸ y con tanto H₃O⁺ ya en el vaso (que lo empuja hacia atrás, Le Châtelier del Tema 9), casi no lo hace. Y el HPO₄²⁻, todavía menos.

**Reacción** H₃PO₄ + H₂O ⇌ H₂PO₄⁻ + H₃O⁺ (Ka1) · H₂PO₄⁻ + H₂O ⇌ HPO₄²⁻ + H₃O⁺ (Ka2) · HPO₄²⁻ + H₂O ⇌ PO₄³⁻ + H₃O⁺ (Ka3)

**Lo que vamos a hacer:** Resuelvo la 1.ª ruptura con segundo grado (①) → pH (②) y α (③). Con Ka2 saco HPO₄²⁻ (④), con Ka3 el PO₄³⁻ (⑤), con Kw el OH⁻ (⑥). Y la Π (⑦).

[[PLAN
H₃PO₄ 0,2000 M --[① x²/(0,2000 − x) = Ka1]--> x = 0,0343 M --[② −log]--> !pH
x / 0,2000 --[③ × 100]--> !α
Ka2 = [HPO₄²⁻]·x / x --[④]--> !HPO₄²⁻ = Ka2 --[⑤ Ka3 = PO₄³⁻·x / HPO₄²⁻]--> !PO₄³⁻
0,2000 + x --[⑦ × R·T (303 K)]--> !Π
]]

#### 🧪 Momento 1 · La 1.ª ruptura

[[IMG img/t10_P10-4_L1.svg 100%]]

**① La 1.ª ruptura** (como el 10.1 del profesor: reacción, tabla y K)

**Reacción** H₃PO₄ + H₂O ⇌ H₂PO₄⁻ + H₃O⁺

| | H₃PO₄ | H₂PO₄⁻ | H₃O⁺ |
|---|---|---|---|
| Inicio (M) | 0,2000 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,2000 − x** | **x** | **x** |

$$K_{a1} = \dfrac{[\text{H}_2\text{PO}_4^-]\cdot[\text{H}_3\text{O}^+]}{[\text{H}_3\text{PO}_4]} = \dfrac{x\cdot x}{0{,}2000 - x} = 7{,}1\cdot 10^{-3}$$

**¿Puedo quitar la x?** 100·Ka1 = 0,71, que es **mayor** que 0,2000 → **no**: segundo grado, paso a paso:
1. Paso el (0,2000 − x) multiplicando: x² = 7,1·10⁻³ · (0,2000 − x).
2. Reparto: 7,1·10⁻³ · 0,2000 = **1,42·10⁻³**. Queda x² = 1,42·10⁻³ − 7,1·10⁻³·x.
3. Todo a la izquierda: **x² + 7,1·10⁻³·x − 1,42·10⁻³ = 0** (a = 1, b = 7,1·10⁻³, número suelto = −1,42·10⁻³).
4. Dentro de la raíz: b² = 5,04·10⁻⁵; −4·1·(−1,42·10⁻³) = +5,68·10⁻³. Suma: **5,73·10⁻³**. Raíz: **0,0757**.
5. x = (−0,0071 + 0,0757) / 2 = 0,0686 / 2 = **0,0343 M** (me quedo con el «+»: con el «−» la x saldría negativa).

$$x = \dfrac{-7{,}1\cdot10^{-3} + \sqrt{(7{,}1\cdot10^{-3})^2 + 4\cdot 7{,}1\cdot10^{-3}\cdot 0{,}2000}}{2} = 0{,}0343\ \text{M}$$

**Compruebo:** 0,0343² / (0,2000 − 0,0343) = 1,176·10⁻³ / 0,1657 = 7,1·10⁻³ ✔.

Así: [H₂PO₄⁻] = [H₃O⁺] = 0,0343 M y [H₃PO₄] = 0,2000 − 0,0343 = **0,166 M**.

**② pH**

$$\text{pH} = -\log 0{,}0343 = 1{,}465 \approx 1{,}46$$

(El profesor da 1,47 porque redondea antes la x a 0,034: −log 0,034 = 1,47. Las dos valen.)

**③ Porcentaje de ionización**

$$\alpha = \dfrac{0{,}0343}{0{,}2000}\cdot 100 = 17\ \%$$

#### 🧪 Momento 2 · Las otras rupturas y todo lo que hay

[[IMG img/t10_P10-4_L2.svg 100%]]

**④ HPO₄²⁻** (lo de la teoría, Paso 5: meto en la Ka2 lo que sé de la 1.ª ruptura, [H₂PO₄⁻] = [H₃O⁺] = 0,0343. Están una arriba y otra abajo con el mismo número, así que **se tachan**)

$$K_{a2} = \dfrac{[\text{HPO}_4^{2-}]\,[\text{H}_3\text{O}^+]}{[\text{H}_2\text{PO}_4^-]} \quad\Rightarrow\quad [\text{HPO}_4^{2-}] = K_{a2} = 6{,}3\cdot 10^{-8}\ \text{M}$$

**⑤ PO₄³⁻** (escribo la Ka3 = [PO₄³⁻]·[H₃O⁺] / [HPO₄²⁻] y **despejo** el PO₄³⁻: paso el [HPO₄²⁻] que divide multiplicando y el [H₃O⁺] que multiplica dividiendo)

$$[\text{PO}_4^{3-}] = \dfrac{K_{a3}\,[\text{HPO}_4^{2-}]}{[\text{H}_3\text{O}^+]} = \dfrac{4{,}2\cdot10^{-13}\cdot 6{,}3\cdot 10^{-8}}{0{,}0343} = 7{,}7\cdot 10^{-19}\ \text{M}$$

**⑥ OH⁻** (con Kw)

**¿Qué pinta un OH⁻ en un ácido?** Me piden «todas las especies», y aunque el vaso sea muy ácido, **siempre** hay un poquito de OH⁻. No viene del H₃PO₄: viene **del agua**. Lo vimos en el Paso 0: hasta el agua pura se pasa el H a sí misma, muy poquito:

**Reacción** H₂O + H₂O ⇌ H₃O⁺ + OH⁻

Y su K, la **Kw**, vale **siempre** 10⁻¹⁴, en cualquier disolución con agua:

$$K_w = [\text{H}_3\text{O}^+]\cdot[\text{OH}^-] = 10^{-14}$$

**Qué pasa en el vaso:** el H₃PO₄ ha llenado el vaso de H₃O⁺ (0,0343 M, muchísimo más que los 10⁻⁷ M del agua pura). Como el H₃O⁺ es producto de esa reacción del agua, por Le Châtelier (Tema 9) el equilibrio se va **hacia la izquierda**: casi todo el OH⁻ se junta con H₃O⁺ y vuelve a ser agua. Queda muy poquito OH⁻: justo el que hace falta para que la multiplicación siga dando 10⁻¹⁴.

**El despeje:** en Kw = [H₃O⁺]·[OH⁻], el [OH⁻] está multiplicado por el [H₃O⁺]. Para dejarlo solo, divido los dos lados entre el [H₃O⁺] (como en 12 = 3·y → y = 12/3):

$$[\text{OH}^-] = \dfrac{K_w}{[\text{H}_3\text{O}^+]} = \dfrac{10^{-14}}{0{,}0343} = 2{,}9\cdot 10^{-13}\ \text{M}$$

**Compruebo:** 0,0343 · 2,9·10⁻¹³ = 9,9·10⁻¹⁵ ≈ 10⁻¹⁴ ✔.

**¿Tiene sentido?** Sí: en agua pura habría 10⁻⁷ M de OH⁻; aquí hay 2,9·10⁻¹³, **un millón de veces menos**, porque el vaso está lleno de H₃O⁺. Es tan poco que no cuenta para nada (ni para el pH ni para la Π): lo calculo solo porque piden todas las especies.

**¿Y no debería usar el H₃O⁺ final (el de las tres rupturas) y la concentración final para el α?** Es justo lo que hay que preguntarse, y **tienes razón en la idea**: el H₃O⁺ que hay al final en el vaso es la suma de lo que suelta cada ruptura. Lo que pasa es que, cuando lo haces con números, las otras dos no cambian nada:

| H₃O⁺ que suelta… | Cuánto (M) |
|---|---|
| la 1.ª ruptura (Ka1) | 0,0343 |
| la 2.ª ruptura (Ka2): tanto como HPO₄²⁻ se forma (lo acabas de sacar en ④) | + 0,000 000 063 |
| la 3.ª ruptura (Ka3): tanto como PO₄³⁻ se forma (⑤) | + 0,000 000 000 000 000 000 77 |
| **H₃O⁺ final** | **0,034 300 063…** → pH = 1,465, **el mismo** |

La 2.ª ruptura añade unas **medio millón de veces menos** H₃O⁺ que la 1.ª: es como sumarle un céntimo a 5000 €. Por eso el profesor (Ejercicio 10.2, que es este mismo caso con H₃PO₄ 3,0 M) dice que «los siguientes equilibrios no van a cambiar las concentraciones de H₂PO₄⁻ y H₃O⁺», y el pH sale solo de la 1.ª.

**Y el α sí es el «real»:** el porcentaje de ionización mide **cuánto H₃PO₄ ha desaparecido** de los 0,2000 M que eché. El H₃PO₄ solo desaparece en la **1.ª** ruptura (la 2.ª y la 3.ª gastan H₂PO₄⁻ y HPO₄²⁻, no H₃PO₄). Así que el H₃PO₄ final es exactamente 0,2000 − x = 0,166 M, y α = (0,2000 − 0,166)/0,2000 = x/0,2000 = 17 % es el porcentaje final de verdad.

**¿Por qué el P10-2 se hace distinto?** Por **lo que hay en el vaso al empezar**. Mira la fila del ácido: H₃PO₄ —(Ka1)→ H₂PO₄⁻ —(Ka2)→ HPO₄²⁻ —(Ka3)→ PO₄³⁻.
- **Aquí (P10-4) empiezo en la punta de la fila (H₃PO₄):** solo puede **soltar** H, uno detrás de otro, y cada vez muchísimo menos. Manda la 1.ª ruptura y las demás son «céntimos» → una tabla con Ka1 y ya.
- **En el P10-2 empiezo en medio de la fila (HC₂O₄⁻, el anfótero):** puede **soltar** un H (Ka2) **y coger** uno (Kb = Kw/Ka1), y las dos cosas pasan **en cantidades parecidas** (0,0073 M cada una). Ninguna es un «céntimo» al lado de la otra, así que no puedo quedarme con una sola: por eso el profesor las junta en una (Ejercicio 10.5).

**Regla:** ¿empiezo con el ácido entero (H₂A, H₃A)? → **solo la 1.ª ruptura**. ¿Empiezo con uno de en medio (HA⁻, H₂PO₄⁻, HCO₃⁻)? → **anfótero**, como el P10-2.

**⑦ Presión osmótica** (sumo las especies que acabo de calcular: H₃PO₄ 0,166 + H₂PO₄⁻ 0,0343 + H₃O⁺ 0,0343 = 0,2000 + x = 0,2343 M; R = 0,08206 atm·L/(mol·K), la constante de los gases; T = 303,15 K)

$$\Pi = 0{,}2343 \cdot 0{,}08206 \cdot 303{,}15 = 5{,}83\ \text{atm}$$

RESULTADO: **pH = 1,46 (prof. 1,47) · α = 17 % · [H₃PO₄] = 0,166 M · [H₂PO₄⁻] = [H₃O⁺] = 0,034 M · [HPO₄²⁻] = 6,3·10⁻⁸ M · [PO₄³⁻] = 7,7·10⁻¹⁹ M · [OH⁻] = 2,9·10⁻¹³ M · Π ≈ 5,83 atm** (el profesor: 7,8·10⁻¹⁹ y 5,82, por redondeos)

**Lo que tienes que llevarte:**
- **Poliprótico: el pH sale solo de Ka1.** Las demás especies se sacan metiendo lo que ya sabes en Ka2 y Ka3, **de una en una**.
- **[HPO₄²⁻] = Ka2**, por lo mismo que [A²⁻] = Ka2 en un H₂A (teoría, Paso 5): en la Ka2, [H₂PO₄⁻] y [H₃O⁺] valen lo mismo y se tachan.
- **Las especies minúsculas no cuentan en la Π**: solo las que están en cantidades apreciables.

##### P10-5 a) · Primera convocatoria, 6 de febrero de 2015 (ej. 2) · Bisulfito sódico (NaHSO₃): SO₃²⁻ y pH (el b, en el Tipo C)

[[SOL 56:606-715]]

[[IMG img/t10_P10-5.svg 100%]]

### Los detalles del enunciado

- **«100 mL de NaHSO₃ 0,050 M»**: 5,0 mmol de HSO₃⁻ (y 5,0 de Na⁺, espectador). El HSO₃⁻ es el H₂SO₃ al que le falta **un** H: es **anfótero** (puede dar el 2.º H⁺ o recuperar el 1.º).
- **«a) [SO₃²⁻] y el pH»**: el pH del anfótero; el SO₃²⁻ sale de la Ka2.
- **«b) ¿pH si se añaden 30 mL de NaOH 0,10 M?»**: ⏭️ **este apartado lo hacemos más adelante, en el Tipo C** (al final, «P10-5 b»). Necesita el **tampón**, que todavía no te he explicado. Ahora solo el a).
- **«Ka1 = 1,3·10⁻², Ka2 = 6,3·10⁻⁸»**: pKa1 = 1,89 y pKa2 = 7,20.

**Datos:** 5,0 mmol HSO₃⁻ en 100 mL · pKa1 = 1,89 · pKa2 = 7,20. **Me piden (a):** [SO₃²⁻] y pH.

**¿Qué pasa? Momento a momento:**
- **Momento 1:** solo HSO₃⁻ (y Na⁺). Anfótero → pH a mitad de camino entre los dos pKa.
- **Momento 2:** el HSO₃⁻ suelta un poquito de H⁺ (se hace SO₃²⁻) y coge otro poquito (se hace H₂SO₃). Se queda **en medio**: casi todo sigue siendo HSO₃⁻.

**Lo que vamos a hacer:** a) El pH con la media de los dos pKa, porque es un anfótero (①). El [SO₃²⁻] con la Ka2, que ya tiene todo menos él (②).

[[PLAN
HSO₃⁻ 0,050 M --[① anfótero: (pKa1 + pKa2)/2]--> !pH 4,54 --[② Ka2 despejada]--> ![SO₃²⁻]
]]

#### 🧪 Momento 1 · Disuelvo la sal

[[IMG img/t10_P10-5a_L1.svg 100%]]

**Reacción** NaHSO₃ → Na⁺ + HSO₃⁻

La sal se parte entera (→): 0,050 M de HSO₃⁻ y 0,050 M de Na⁺. El Na⁺ no hace nada (viene del NaOH, una base fuerte: no le quita ni le da H a nadie).

#### 🧪 Momento 2 · El equilibrio del anfótero

[[IMG img/t10_P10-5a_L2.svg 100%]]

**① El pH: la media de los dos pKa** (la forma más corta, la del examen)

El HSO₃⁻ es anfótero: unos HSO₃⁻ dan su H (eso baja el pH) y otros cogen uno (eso lo sube). Se compensan, y el pH se queda **justo a mitad de camino** entre los dos pKa. Es la fórmula de la diapositiva, y el profesor llega a ella al final del Ejercicio 10.5. Paso a paso:
1. pKa1 = −log(1,3·10⁻²) = **1,89**.
2. pKa2 = −log(6,3·10⁻⁸) = **7,20**.
3. Sumo: 1,89 + 7,20 = 9,09. Divido entre 2: **pH = 4,54**.
4. [H₃O⁺] = 10⁻⁴·⁵⁴ = **2,88·10⁻⁵ M** (lo necesito para el ②).

$$\text{pH} = \dfrac{\text{p}K_{a1} + \text{p}K_{a2}}{2} = \dfrac{1{,}89 + 7{,}20}{2} = 4{,}54 \;\Rightarrow\; [\text{H}_3\text{O}^+] = 10^{-4{,}54} = 2{,}88\cdot 10^{-5}\ \text{M}$$

**② El [SO₃²⁻]: con la Ka2.** El SO₃²⁻ sale cuando el HSO₃⁻ suelta su H: HSO₃⁻ + H₂O ⇌ SO₃²⁻ + H₃O⁺, con Ka2 = [SO₃²⁻]·[H₃O⁺] / [HSO₃⁻]. De esta fórmula ya lo sé todo menos el [SO₃²⁻]:
- el [H₃O⁺], del pH que acabo de sacar: 2,88·10⁻⁵ M;
- el [HSO₃⁻]: casi todo sigue como HSO₃⁻ (se mueve muy poco), así que es 0,050 M.

Despejo el [SO₃²⁻], paso a paso:
1. Ka2 = [SO₃²⁻]·[H₃O⁺] / [HSO₃⁻].
2. El [HSO₃⁻] está dividiendo: lo paso al otro lado **multiplicando**: Ka2·[HSO₃⁻] = [SO₃²⁻]·[H₃O⁺].
3. El [H₃O⁺] está multiplicando: lo paso **dividiendo**: [SO₃²⁻] = Ka2·[HSO₃⁻] / [H₃O⁺].
4. Números: arriba 6,3·10⁻⁸ · 0,050 = 3,15·10⁻⁹; entre 2,88·10⁻⁵ → **1,1·10⁻⁴ M**.

$$[\text{SO}_3^{2-}] = \dfrac{K_{a2}\cdot[\text{HSO}_3^-]}{[\text{H}_3\text{O}^+]} = \dfrac{6{,}3\cdot 10^{-8}\cdot 0{,}050}{2{,}88\cdot 10^{-5}} = 1{,}1\cdot 10^{-4}\ \text{M}$$

**🔎 Solo si quieres ver de dónde sale todo esto** (el método completo del profesor, Ejercicio 10.5). En el examen no hace falta: con las dos líneas de arriba basta.

Lo hago como el profesor (Ejercicio 10.5) y como en el P10-2: escribo lo que hace el HSO₃⁻ con el agua y lo sumo. Lo que sale a los dos lados (H₂O, H₃O⁺ y OH⁻) se tacha, y las K se multiplican:

| Qué pasa en el vaso | Reacción | K |
|---|---|---|
| unos HSO₃⁻ dan su H al agua | HSO₃⁻ + H₂O ⇌ SO₃²⁻ + H₃O⁺ | Ka2 |
| otros HSO₃⁻ le quitan un H al agua | HSO₃⁻ + H₂O ⇌ H₂SO₃ + OH⁻ | Kb = Kw/Ka1 |
| el H₃O⁺ y el OH⁻ se encuentran y se hacen agua | H₃O⁺ + OH⁻ ⇌ H₂O + H₂O | 1/Kw |
| **sumadas** | **2 HSO₃⁻ ⇌ H₂SO₃ + SO₃²⁻** | **Ka2 · (Kw/Ka1) · (1/Kw) = Ka2/Ka1** |

**Reacción** 2 HSO₃⁻ ⇌ H₂SO₃ + SO₃²⁻

$$K = \dfrac{K_{a2}}{K_{a1}} = \dfrac{6{,}30\cdot 10^{-8}}{0{,}0130} = 4{,}85\cdot 10^{-6}$$

x = lo que se forma de H₂SO₃ (y de SO₃²⁻, uno de cada); por cada uno se gastan **dos** HSO₃⁻ → −2x.

| | 2 HSO₃⁻ | H₂SO₃ | SO₃²⁻ |
|---|---|---|---|
| Principio (M) | 0,050 | 0 | 0 |
| Cambio | −2x | +x | +x |
| **Equilibrio** | **0,050 − 2x** | **x** | **x** |

Escribo la K y hago la **raíz cuadrada a los dos lados** (arriba y abajo hay cuadrados):

$$4{,}85\cdot 10^{-6} = \dfrac{x^2}{(0{,}050 - 2x)^2} \;\Rightarrow\; 2{,}20\cdot 10^{-3} = \dfrac{x}{0{,}050 - 2x}$$

Paso el denominador multiplicando, reparto, junto las x y divido:

$$1{,}10\cdot 10^{-4} - 4{,}40\cdot 10^{-3}\,x = x \;\Rightarrow\; 1{,}10\cdot 10^{-4} = 1{,}004\,x \;\Rightarrow\; x = 1{,}10\cdot 10^{-4}\ \text{M}$$

**En el equilibrio:** [HSO₃⁻] = 0,050 − 2x = **0,0498 M** · [H₂SO₃] = [SO₃²⁻] = x = **1,10·10⁻⁴ M**. El HSO₃⁻ casi no se mueve.

Y el [SO₃²⁻] es la x: **1,1·10⁻⁴ M**, lo mismo que con la Ka2 ✔.

Saco el H₃O⁺ de la Ka1, que ya tiene todo menos él (Ka1 = [HSO₃⁻]·[H₃O⁺] / [H₂SO₃]; paso el [H₂SO₃] multiplicando y el [HSO₃⁻] dividiendo):

$$[\text{H}_3\text{O}^+] = \dfrac{K_{a1}\cdot[\text{H}_{2}\text{SO}_{3}]}{[\text{HSO}_{3}^{-}]} = \dfrac{0{,}0130\cdot 1{,}10\cdot 10^{-4}}{0{,}0498} = 2{,}86\cdot 10^{-5}\ \text{M} \;\Rightarrow\; \text{pH} = 4{,}54$$

Sale lo mismo que con la media: **pH = 4,54** ✔.

RESULTADO: **a) [SO₃²⁻] = 1,1·10⁻⁴ M; pH = 4,54** (el b, en el Tipo C)

**Lo que tienes que llevarte:**
- **HSO₃⁻, HCO₃⁻, H₂PO₄⁻…: anfóteros → media de los pKa.**
- **Anfótero: el pH con la media de los pKa; cualquier especie, con su Ka despejada** (sabiendo ya el H₃O⁺ y que el anfótero casi no se mueve).

##### P10-6 · Segundo parcial, 15 de enero de 2013 (ej. 2) · Na₂CO₃: pH y todas las especies

[[SOL 30:427-584]]

[[IMG img/t10_P10-6.svg 100%]]

### Los detalles del enunciado

- **«Se disuelve 1,00 g de Na₂CO₃ (M = 105,99 g/mol) en 100 mL de agua»**: el Na₂CO₃ (carbonato sódico) es una **sal**: en el agua se parte entera (→) en **2 Na⁺ + CO₃²⁻**. El Na⁺ no hace nada. El **CO₃²⁻ es una base**: es el ácido carbónico (H₂CO₃) sin sus dos H, así que tiene «hambre» de H y se los quita al agua.
- **«Calcula el pH de la disolución»**: como el CO₃²⁻ le quita H al agua, deja OH⁻ → pH **básico**.
- **«y las concentraciones de todas las especies químicas presentes en ella (excepto el agua)»**: Na⁺, CO₃²⁻, HCO₃⁻, H₂CO₃, OH⁻ y H₃O⁺.
- **«(pKa1 = 6,5 ; pKa2 = 12,3)»**: las dos pKa del H₂CO₃. ⚠️ Son **distintas** de las habituales (6,35 y 10,33, como en el P10-9), pero son las del examen y con ellas se hace la cuenta.
- **¿Qué Kb uso?** El CO₃²⁻ coge un H y se vuelve HCO₃⁻. Esa pareja (HCO₃⁻ / CO₃²⁻) es la del **2.º H**, así que su Kb sale de la **Ka2**: pKb1 = 14 − 12,3 = **1,7** → Kb1 = 10⁻¹·⁷ = **0,0200**. ¡Es muy grande para una base débil!

**Datos:** 1,00 g · M = 105,99 g/mol · 100 mL · pKa1 = 6,5 · pKa2 = 12,3. **Me piden:** pH y todas las especies.

**Antes de nada: ¿qué pasa en el vaso, momento a momento?**

| Momento | Qué pasa | Qué pienso |
|---|---|---|
| **1** | Disuelvo la sal: 0,0943 M de CO₃²⁻ y el doble de Na⁺ | El CO₃²⁻ es una base: coge un H del agua (Kb1) |
| **2** | Equilibrio: CO₃²⁻ + H₂O ⇌ HCO₃⁻ + OH⁻ | Con Kb1 tan grande se rompe mucho → 2.º grado |
| **3** | El HCO₃⁻ podría coger otro H (Kb2 = 10⁻⁷·⁵) | Casi nada: [H₂CO₃] = Kb2 |

**Lo que vamos a hacer:**
- Concentración de CO₃²⁻ (①) y su Kb1 a partir de la Ka2 (②).
- Tabla y 2.º grado para x = [OH⁻] (③) → pH (④).
- Las demás especies (⑤).

[[PLAN
1,00 g / 105,99 / 0,100 L --[① c]--> 0,0943 M
pKb1 = 14 − pKa2 --[②]--> Kb1 = 0,0200
x²/(0,0943 − x) = Kb1 --[③ 2.º grado]--> x = [OH⁻] = 0,0345 M --[④ pOH → pH]--> !pH 12,54
x --[⑤ Kb2 y Kw]--> !CO₃²⁻ · HCO₃⁻ · H₂CO₃ · H₃O⁺ · Na⁺
]]

#### 🧪 Momento 1 · Disuelvo la sal y el CO₃²⁻ coge H del agua

[[IMG img/t10_P10-6_L1.svg 100%]]

**① Concentración**
1. Moles: 1,00 g / 105,99 g/mol = **9,43·10⁻³ mol** de Na₂CO₃.
2. Cada Na₂CO₃ da **un** CO₃²⁻ y **dos** Na⁺: 9,43·10⁻³ mol de CO₃²⁻ y 1,887·10⁻² mol de Na⁺.
3. En 0,100 L: [CO₃²⁻] = 9,43·10⁻³ / 0,100 = **0,0943 M**; [Na⁺] = **0,189 M**.

**Reacción** Na₂CO₃ → 2 Na⁺ + CO₃²⁻

**② La Kb del carbonato.** El CO₃²⁻ coge un H y pasa a HCO₃⁻. Su pareja es el HCO₃⁻, cuya Ka es la **Ka2**: Ka·Kb = Kw → en logaritmos, pKa + pKb = 14.

$$pK_{b1} = 14 - pK_{a2} = 14 - 12{,}3 = 1{,}7 \qquad K_{b1} = 10^{-1{,}7} = 0{,}0200$$

**③ Cuánto OH⁻** (como el 10.3 del profesor: base débil, tabla con x)

**Reacción** CO₃²⁻ + H₂O ⇌ HCO₃⁻ + OH⁻

| | CO₃²⁻ | HCO₃⁻ | OH⁻ |
|---|---|---|---|
| Inicio (M) | 0,0943 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,0943 − x** | **x** | **x** |

$$K_{b1} = \dfrac{[\text{HCO}_3^-]\cdot[\text{OH}^-]}{[\text{CO}_3^{2-}]} = \dfrac{x\cdot x}{0{,}0943 - x} = 0{,}0200$$

**¿Puedo quitar la x?** 100·Kb1 = 2,0, muchísimo **mayor** que 0,0943 → **no**: 2.º grado, paso a paso:
1. Paso el (0,0943 − x) multiplicando: x² = 0,0200 · (0,0943 − x).
2. Reparto: 0,0200 · 0,0943 = **1,886·10⁻³**. Queda x² = 1,886·10⁻³ − 0,0200·x.
3. Todo a la izquierda: **x² + 0,0200·x − 1,886·10⁻³ = 0** (a = 1, b = 0,0200, número suelto = −1,886·10⁻³).
4. Dentro de la raíz: b² = 4,00·10⁻⁴; −4·1·(−1,886·10⁻³) = +7,54·10⁻³. Suma: **7,94·10⁻³**. Raíz: **0,0891**.
5. x = (−0,0200 + 0,0891) / 2 = 0,0691 / 2 = **0,0345 M** = [OH⁻] (con el «+»; con el «−» sale negativa).

$$x = \dfrac{-0{,}0200 + \sqrt{0{,}0200^2 + 4\cdot0{,}0200\cdot0{,}0943}}{2} = 0{,}0345\ \text{M}$$

**Compruebo:** 0,0345² / (0,0943 − 0,0345) = 1,190·10⁻³ / 0,0598 = 0,0199 ≈ 0,0200 ✔. Se ha roto 0,0345/0,0943 = **37 %**: con el atajo me habría salido mal.

**④ pH** (la x es el [OH⁻], así que primero el pOH)
1. pOH = −log(0,0345) = **1,46**.
2. pH = 14 − 1,46 = **12,54**.

$$\text{pOH} = -\log 0{,}0345 = 1{,}46 \qquad \text{pH} = 14 - 1{,}46 = 12{,}54$$

#### 🧪 Momento 2 · El equilibrio: todas las especies

[[IMG img/t10_P10-6_L2.svg 100%]]

**⑤ Las demás especies**
- **[HCO₃⁻] = [OH⁻] = 0,0345 M** (las dos son la x).
- **[CO₃²⁻]** = 0,0943 − 0,0345 = **0,0598 M**.
**[H₂CO₃]**: sale cuando el HCO₃⁻ coge **otro** H: HCO₃⁻ + H₂O ⇌ H₂CO₃ + OH⁻. Su pareja es la del 1.er H, así que su Kb sale de la **Ka1**: pKb2 = 14 − 6,5 = 7,5 → Kb2 = 10⁻⁷·⁵ = 3,16·10⁻⁸. Escribo la Kb2:

$$K_{b2} = \dfrac{[\text{H}_2\text{CO}_3]\cdot[\text{OH}^-]}{[\text{HCO}_3^-]}$$

El [OH⁻] (arriba) y el [HCO₃⁻] (abajo) valen **lo mismo**, 0,0345, y se tachan. Queda **[H₂CO₃] = Kb2 = 3,16·10⁻⁸ M** (es lo mismo que [A²⁻] = Ka2 en un ácido diprótico, pero al revés).

- **[H₃O⁺]**, del agua (Kw = [H₃O⁺]·[OH⁻] → despejo dividiendo entre [OH⁻]): 10⁻¹⁴ / 0,0345 = **2,9·10⁻¹³ M**.
- **[Na⁺] = 0,189 M** (no cambia: no hace nada).

**¿Tiene sentido?** Base → muy poco H₃O⁺ y pH alto ✔. El H₂CO₃ casi no aparece porque el vaso está lleno de OH⁻ ✔.

**Resultado: pH = 12,54 · [OH⁻] = [HCO₃⁻] = 3,45·10⁻² M · [CO₃²⁻] = 5,98·10⁻² M · [H₂CO₃] = 3,16·10⁻⁸ M · [H₃O⁺] = 2,88·10⁻¹³ M · [Na⁺] = 0,189 M** (igual que el profesor ✔)

**Lo que tienes que llevarte:**
- **La Kb de una base A²⁻ sale con la ÚLTIMA Ka** (la de su ácido conjugado HA⁻): Kb1 = Kw/Ka2. Es el error más típico.
- **Base poliprótica:** solo cuenta Kb1; la especie más protonada sale igual a Kb2.

##### P10-7 · Segundo parcial, 16 de enero de 2012 (ej. 3) · Ácido malónico: pH y todas las especies

[[SOL 20:471-611]]

[[IMG img/t10_P10-7.svg 100%]]

### Los detalles del enunciado

- **«Calcula el pH de una disolución formada por 19,5 g de ácido malónico (propanodioico) en 0,250 L de agua»**: el ácido malónico (su nombre oficial es propanodioico) tiene **dos** grupos –COOH, así que tiene **dos H** que puede soltar, uno detrás de otro: es **diprótico**. Su fórmula, escrita con los H que se van delante, es **H₂C₃H₂O₄**.
- **«y las concentraciones de todas las especies químicas en las que se puede encontrar en disolución»**: el ácido puede estar entero (H₂C₃H₂O₄), sin el 1.er H (HC₃H₂O₄⁻) o sin los dos (C₃H₂O₄²⁻). El profesor las llama AH₂, AH⁻ y A²⁻. Y también el H₃O⁺.
- **«(M(C₃H₄O₄) = 104,06 g/mol»**: para pasar los gramos a moles.
- **«pKa1 = 2,80; pKa2 = 5,73)»**: Ka1 = 10⁻²·⁸⁰ = **1,585·10⁻³** (el 1.er H) y Ka2 = 10⁻⁵·⁷³ = **1,86·10⁻⁶** (el 2.º). La Ka2 es unas **850 veces** más pequeña: el 2.º H cuesta mucho más soltarlo.

**Datos:** 19,5 g · 0,250 L · M = 104,06 g/mol · pKa1 = 2,80 · pKa2 = 5,73. **Me piden:** pH, [H₂C₃H₂O₄], [HC₃H₂O₄⁻], [C₃H₂O₄²⁻].

**Antes de nada: ¿qué pasa en el vaso, momento a momento?**

| Momento | Qué pasa | Qué pienso |
|---|---|---|
| **1** | Echo 0,750 M de H₂C₃H₂O₄ | Suelta su 1.er H (Ka1): una parte x |
| **2** | Hay x de HC₃H₂O₄⁻ y x de H₃O⁺ | El pH sale de aquí |
| **3** | El HC₃H₂O₄⁻ podría soltar el 2.º H (Ka2) | Casi no lo hace (Ka2 pequeña y el vaso ya está lleno de H₃O⁺): [C₃H₂O₄²⁻] = Ka2 |

**Reacción** H₂C₃H₂O₄ + H₂O ⇌ HC₃H₂O₄⁻ + H₃O⁺ (Ka1)

**Reacción** HC₃H₂O₄⁻ + H₂O ⇌ C₃H₂O₄²⁻ + H₃O⁺ (Ka2)

**Lo que vamos a hacer:**
- Concentración (①).
- 1.ª ruptura con la Ka1: tabla con x (②) → pH (③).
- [C₃H₂O₄²⁻] con la Ka2 (④).

[[PLAN
19,5 g / 104,06 / 0,250 L --[① c]--> 0,750 M
x²/(0,750 − x) = Ka1 --[② tabla y 2.º grado]--> x = 0,0337 M --[③ −log]--> !pH 1,47
Ka2 con HC₃H₂O₄⁻ = H₃O⁺ --[④ se tachan]--> !C₃H₂O₄²⁻ = Ka2
]]

#### 🧪 Momento 1 · La 1.ª ruptura

[[IMG img/t10_P10-7_L1.svg 100%]]

**① Concentración**
1. Moles: 19,5 g / 104,06 g/mol = **0,1874 mol**.
2. En 0,250 L: 0,1874 / 0,250 = **0,750 M**.

$$c = \dfrac{19{,}5/104{,}06}{0{,}250} = 0{,}750\ \text{M}$$

**② La 1.ª ruptura** (como el 10.1 del profesor)

| | H₂C₃H₂O₄ | HC₃H₂O₄⁻ | H₃O⁺ |
|---|---|---|---|
| Inicio (M) | 0,750 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,750 − x** | **x** | **x** |

$$K_{a1} = \dfrac{[\text{HC}_3\text{H}_2\text{O}_4^-]\cdot[\text{H}_3\text{O}^+]}{[\text{H}_2\text{C}_3\text{H}_2\text{O}_4]} = \dfrac{x\cdot x}{0{,}750 - x} = 1{,}585\cdot10^{-3}$$

**¿Puedo quitar la x?** 100·Ka1 = 0,158, y c = 0,750 es mayor, pero solo 4,7 veces: **va justo**. Quitándola: x = √(1,585·10⁻³ · 0,750) = 0,0345 → pH 1,46. El profesor da 0,0337 → pH 1,47, que es lo que sale **sin quitarla** (2.º grado). Lo hago así, paso a paso:
1. x² = 1,585·10⁻³ · (0,750 − x).
2. Reparto: 1,585·10⁻³ · 0,750 = **1,189·10⁻³**. Queda x² = 1,189·10⁻³ − 1,585·10⁻³·x.
3. Todo a la izquierda: **x² + 1,585·10⁻³·x − 1,189·10⁻³ = 0** (a = 1, b = 1,585·10⁻³, número suelto = −1,189·10⁻³).
4. Dentro de la raíz: b² = 2,5·10⁻⁶; −4·1·(−1,189·10⁻³) = 4,752·10⁻³. Suma: **4,754·10⁻³**. Raíz: **0,0690**.
5. x = (−0,00159 + 0,0690) / 2 = 0,0674 / 2 = **0,0337 M**.

$$x = \dfrac{-1{,}585\cdot10^{-3} + \sqrt{(1{,}585\cdot10^{-3})^2 + 4\cdot1{,}585\cdot10^{-3}\cdot0{,}750}}{2} = 0{,}0337\ \text{M}$$

**Compruebo:** 0,0337² / (0,750 − 0,0337) = 1,136·10⁻³ / 0,716 = 1,59·10⁻³ ✔. Se rompe 0,0337/0,750 = **4,5 %**.

**③ pH** (la x es el [H₃O⁺])

$$\text{pH} = -\log 0{,}0337 = 1{,}47$$

Y: [H₂C₃H₂O₄] = 0,750 − 0,0337 = **0,716 M**; [HC₃H₂O₄⁻] = [H₃O⁺] = **0,0337 M**.

#### 🧪 Momento 2 · La 2.ª ruptura casi no pasa

[[IMG img/t10_P10-7_L2.svg 100%]]

**④ El C₃H₂O₄²⁻ con la Ka2.** Escribo la Ka2 de la 2.ª ruptura:

$$K_{a2} = \dfrac{[\text{C}_3\text{H}_2\text{O}_4^{2-}]\cdot[\text{H}_3\text{O}^+]}{[\text{HC}_3\text{H}_2\text{O}_4^-]}$$

1. Meto lo que ya sé de la 1.ª ruptura: [H₃O⁺] = 0,0337 (arriba) y [HC₃H₂O₄⁻] = 0,0337 (abajo).
2. Son **el mismo número** arriba y abajo → **se tachan** (0,0337/0,0337 = 1).
3. Queda: **[C₃H₂O₄²⁻] = Ka2 = 1,86·10⁻⁶ M**.

$$[\text{C}_3\text{H}_2\text{O}_4^{2-}] = K_{a2} = 10^{-5{,}73} = 1{,}86\cdot 10^{-6}\ \text{M}$$

**¿Tiene sentido?** Es unas 18 000 veces menos que el HC₃H₂O₄⁻: el 2.º H casi no se suelta. Y lo que añade de H₃O⁺ (1,86·10⁻⁶) no cambia el pH ✔.

**Resultado: pH = 1,47 · [H₂C₃H₂O₄] = 0,716 M · [HC₃H₂O₄⁻] = [H₃O⁺] = 3,37·10⁻² M · [C₃H₂O₄²⁻] = 1,86·10⁻⁶ M** (igual que el profesor ✔)

**Lo que tienes que llevarte:**
- **Diprótico = un ácido débil normal con Ka1** + **[C₃H₂O₄²⁻] = Ka2**. Siempre igual.

##### P10-8 · Convocatoria de diciembre, 5 de diciembre de 2011 (ej. 6) · Ácido adípico: pH y especies

[[SOL 16:266-421]]

[[IMG img/t10_P10-8.svg 100%]]

### Los detalles del enunciado

- **«El ácido adípico (hexanodioico) es un ácido diprótico»**: dos grupos –COOH, así que tiene **dos H** que suelta uno detrás de otro. Lo escribo **H₂C₆H₈O₄** (los dos H que se van, delante).
- **«que tiene Ka1 = 3,9·10⁻⁵ y Ka2 = 3,9·10⁻⁶»**: ¡solo **10 veces** distintas! ⚠️ Aun así el profesor aplica la regla de la diapositiva 18 (el pH, solo con la Ka1), y sale bien porque la 2.ª ruptura está frenada por el H₃O⁺ que ya ha soltado la 1.ª.
- **«Una disolución saturada de ácido adípico es aproximadamente 0,10 M en la especie diprotonada»**: «saturada» quiere decir que no cabe más; «diprotonada» = con sus 2 H = H₂C₆H₈O₄. O sea: c = **0,10 M** de H₂C₆H₈O₄.
- **«Calcula el pH de la disolución y la concentración de cada una de las especies iónicas en esta disolución (incluyendo OH⁻)»**: las que tienen carga: HC₆H₈O₄⁻, C₆H₈O₄²⁻, H₃O⁺ y OH⁻.

**Datos:** c = 0,10 M · Ka1 = 3,9·10⁻⁵ · Ka2 = 3,9·10⁻⁶. **Me piden:** pH, [HC₆H₈O₄⁻], [C₆H₈O₄²⁻], [H₃O⁺], [OH⁻].

**Antes de nada: ¿qué pasa en el vaso, momento a momento?** Lo mismo que el malónico (P10-7):

| Momento | Qué pasa | Qué pienso |
|---|---|---|
| **1** | 0,10 M de H₂C₆H₈O₄ suelta su 1.er H (Ka1) | Tabla con x → pH |
| **2** | El HC₆H₈O₄⁻ casi no suelta el 2.º | [C₆H₈O₄²⁻] = Ka2 |
| **3** | El agua sigue haciendo su poquito de OH⁻ | [OH⁻] = Kw/[H₃O⁺] |

**Reacción** H₂C₆H₈O₄ + H₂O ⇌ HC₆H₈O₄⁻ + H₃O⁺ (Ka1)

**Reacción** HC₆H₈O₄⁻ + H₂O ⇌ C₆H₈O₄²⁻ + H₃O⁺ (Ka2)

**Lo que vamos a hacer:**
- Tabla con x y la Ka1 (①) → pH (②).
- [C₆H₈O₄²⁻] con la Ka2 (③).
- [OH⁻] con la Kw (④).

[[PLAN
H₂C₆H₈O₄ 0,10 M --[① x = √(Ka1·c)]--> x = 2,0·10⁻³ M --[② −log]--> !pH 2,7
Ka2 con HC₆H₈O₄⁻ = H₃O⁺ --[③ se tachan]--> !C₆H₈O₄²⁻ = Ka2
Kw / H₃O⁺ --[④]--> !OH⁻ = 5,0·10⁻¹² M
]]

#### 🧪 Momento 1 · La 1.ª ruptura

[[IMG img/t10_P10-8_L1.svg 100%]]

**① La 1.ª ruptura** (como el 10.1 del profesor)

| | H₂C₆H₈O₄ | HC₆H₈O₄⁻ | H₃O⁺ |
|---|---|---|---|
| Inicio (M) | 0,10 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,10 − x** | **x** | **x** |

$$K_{a1} = \dfrac{[\text{HC}_{6}\text{H}_{8}\text{O}_{4}^{-}]\cdot[\text{H}_{3}\text{O}^{+}]}{[\text{H}_{2}\text{C}_{6}\text{H}_{8}\text{O}_{4}]} = \dfrac{x\cdot x}{0{,}10 - x} = 3{,}9\cdot10^{-5}$$

**¿Puedo quitar la x?** 100·Ka1 = 3,9·10⁻³, mucho menor que 0,10 → **sí**: se rompe tan poco que 0,10 − x ≈ 0,10.
1. Queda x²/0,10 = 3,9·10⁻⁵.
2. Paso el 0,10 multiplicando: x² = 3,9·10⁻⁵ · 0,10 = **3,9·10⁻⁶**.
3. Raíz: x = √(3,9·10⁻⁶) = **1,97·10⁻³ ≈ 2,0·10⁻³ M**.

$$x = \sqrt{3{,}9\cdot 10^{-5}\cdot 0{,}10} = 1{,}97\cdot 10^{-3} \approx 2{,}0\cdot 10^{-3}\ \text{M}$$

**Compruebo:** se rompe 0,002/0,10 = **2 %**, menos del 5 %: quitar la x estaba bien ✔.

**② pH** (la x es el [H₃O⁺]): −log(2,0·10⁻³) = **2,7**. Y [HC₆H₈O₄⁻] = [H₃O⁺] = **2,0·10⁻³ M**; [H₂C₆H₈O₄] ≈ **0,10 M**.

#### 🧪 Momento 2 · Las demás especies

[[IMG img/t10_P10-8_L2.svg 100%]]

**③ El C₆H₈O₄²⁻ con la Ka2**

$$K_{a2} = \dfrac{[\text{C}_6\text{H}_8\text{O}_4^{2-}]\cdot[\text{H}_3\text{O}^+]}{[\text{HC}_6\text{H}_8\text{O}_4^-]}$$

1. Meto lo de la 1.ª ruptura: [H₃O⁺] = 2,0·10⁻³ (arriba) y [HC₆H₈O₄⁻] = 2,0·10⁻³ (abajo).
2. Mismo número arriba y abajo → **se tachan**.
3. Queda **[C₆H₈O₄²⁻] = Ka2 = 3,9·10⁻⁶ M**.

**¿Tiene sentido?** Aunque la Ka2 sea solo 10 veces menor que la Ka1, el C₆H₈O₄²⁻ (3,9·10⁻⁶) sale unas **500 veces** menos que el HC₆H₈O₄⁻ (2,0·10⁻³): el H₃O⁺ de la 1.ª ruptura frena la 2.ª (Le Châtelier, Tema 9). Por eso el pH puede salir solo de la Ka1 ✔.

**④ El OH⁻** viene del agua (H₂O + H₂O ⇌ H₃O⁺ + OH⁻), y su Kw = [H₃O⁺]·[OH⁻] = 10⁻¹⁴ se cumple siempre. Despejo dividiendo entre el [H₃O⁺], como en el ⑥ del P10-4:
1. [OH⁻] = 10⁻¹⁴ / 2,0·10⁻³ = **5,0·10⁻¹² M**.
2. Compruebo: 2,0·10⁻³ · 5,0·10⁻¹² = 10⁻¹⁴ ✔.

Muy poco, porque el vaso está lleno de H₃O⁺.

**Resultado: pH = 2,7 · [H₂C₆H₈O₄] ≈ 0,10 M · [HC₆H₈O₄⁻] = [H₃O⁺] = 2,0·10⁻³ M · [C₆H₈O₄²⁻] = 3,9·10⁻⁶ M · [OH⁻] = 5,0·10⁻¹² M** (igual que el profesor ✔)

**Lo que tienes que llevarte:**
- Mismo esquema que el malónico: **Ka1 para el pH, Ka2 para el C₆H₈O₄²⁻, Kw para el OH⁻**.

##### P10-9 · Segundo parcial, 18 de enero de 2011 (ej. 5) · Formiato potásico y bicarbonato potásico

[[SOL 5:198-279]]

[[IMG img/t10_P10-9.svg 100%]]

### Los detalles del enunciado

- **«Calcula el pH de una disolución 0,250 M de formiato potásico»**: el formiato potásico (HCOOK) es una **sal**: se parte entera en K⁺ (no hace nada) + **HCOO⁻**. El HCOO⁻ es el ácido fórmico (HCOOH, débil) sin su H: solo puede **coger** un H del agua → **base débil**.
- **«y de una disolución de bicarbonato potásico 0,250 M»**: KHCO₃ → K⁺ + **HCO₃⁻**. El HCO₃⁻ está **en medio** del ácido carbónico: puede dar su H (y pasar a CO₃²⁻) **o** coger uno (y pasar a H₂CO₃) → **anfótero**.
- **«pKa(HCOOH) = 3,74»**: para el formiato necesito pKb = 14 − 3,74 = **10,26**.
- **«pKa1(H₂CO₃) = 6,36; pKa2 = 10,33»**: los dos pKa entre los que está el HCO₃⁻.
- **Son dos disoluciones distintas**, no una mezcla.

**Datos:** formiato 0,250 M, pKa 3,74 · bicarbonato 0,250 M, pKa1 6,36, pKa2 10,33. **Me piden:** el pH de cada una.

**¿Qué pasa? Momento a momento:**
- **Formiato:** el HCOO⁻ coge un poquito de H⁺ del agua (HCOO⁻ + H₂O ⇌ HCOOH + OH⁻) → algo básica.
- **Bicarbonato:** el HCO₃⁻ hace a la vez de ácido y de base → su pH queda entre los dos pKa.

| Vaso | Qué hay | Qué pasa | Cómo saco el pH |
|---|---|---|---|
| **1** | HCOO⁻ 0,250 M (y K⁺) | coge un poquito de H del agua → OH⁻ | base débil: tabla con x y Kb |
| **2** | HCO₃⁻ 0,250 M (y K⁺) | da un poquito y coge otro poquito | anfótero: media de los pKa |

**Lo que vamos a hacer:** Formiato: pKb (①), atajo para el OH⁻ (②), pH (③). Bicarbonato: anfótero, media de los dos pKa (④).

[[PLAN
HCOO⁻ 0,250 M --[① pKb = 14 − 3,74]--> Kb = 5,5·10⁻¹¹ --[② x = √(Kb·c)]--> [OH⁻] = 3,7·10⁻⁶ --[③ pOH → pH]--> !pH formiato
HCO₃⁻ 0,250 M --[④ anfótero: (pKa1 + pKa2)/2]--> !pH bicarbonato
]]

#### 🧪 Vaso 1 · El formiato potásico

[[IMG img/t10_P10-9_L1.svg 100%]]

**① La Kb del formiato.** Su pareja es el HCOOH, con pKa 3,74. Como pKa + pKb = 14:
1. pKb = 14 − 3,74 = **10,26**.
2. Kb = 10⁻¹⁰·²⁶ = **5,5·10⁻¹¹**.

**② El OH⁻** (atajo: c ≫ 100·Kb)

Como hace el profesor (Ejercicios 10.1 y 10.3): reacción, tabla y K.

**Reacción** HCOO⁻ + H₂O ⇌ HCOOH + OH⁻

| | HCOO⁻ | HCOOH | OH⁻ |
|---|---|---|---|
| Inicio (M) | 0,250 | 0 | 0 |
| Cambio | −x | +x | +x |
| **Equilibrio** | **0,250 − x** | **x** | **x** |

$$K_b = \dfrac{[\text{HCOOH}]\cdot[\text{OH}^{-}]}{[\text{HCOO}^{-}]} = \dfrac{x\cdot x}{0{,}250 - x}$$

**¿Puedo quitar la x de «0,250 − x»?** Sí: c = 0,250 es mucho mayor que 100·Kb = 5,5·10⁻⁹. Eso quiere decir que se rompe muy poco, así que x es tan pequeña al lado de 0,250 que restarla no cambia nada: 0,250 − x ≈ 0,250. Queda Kb = x²/0,250 → paso el 0,250 multiplicando: x² = Kb·0,250 → raíz: x = √(Kb·0,250):

$$x = \sqrt{5{,}5\cdot 10^{-11}\cdot 0{,}250} = 3{,}7\cdot 10^{-6}\ \text{M}$$

Ojo: aquí la x es el **[OH⁻]** (la reacción suelta OH⁻), así que primero sale el pOH = −log x, y luego pH = 14 − pOH.

**③ pH del formiato** (la x es el [OH⁻]: primero el pOH)
1. pOH = −log(3,7·10⁻⁶) = **5,43**.
2. pH = 14 − 5,43 = **8,57**.

$$\text{pOH} = -\log(3{,}7\cdot10^{-6}) = 5{,}43 \qquad \text{pH} = 14 - 5{,}43 = 8{,}57$$

**¿Tiene sentido?** Una base muy débil → pH algo por encima de 7 ✔.

#### 🧪 Vaso 2 · El bicarbonato potásico

[[IMG img/t10_P10-9_L2.svg 100%]]

**④ pH del bicarbonato** (anfótero)

**La forma más corta (la del examen): la media de los dos pKa.** El HCO₃⁻ es anfótero: unos HCO₃⁻ dan su H (eso baja el pH) y otros cogen uno (eso lo sube). Se compensan, y el pH se queda **justo a mitad de camino** entre los dos pKa. Es la fórmula de la diapositiva, y el profesor llega a ella al final del Ejercicio 10.5:

1. Sumo los dos pKa: 6,36 + 10,33 = **16,69**.
2. Divido entre 2: **8,35**.

$$\text{pH} = \dfrac{\text{p}K_{a1} + \text{p}K_{a2}}{2} = \dfrac{6{,}36 + 10{,}33}{2} = 8{,}35$$

**🔎 Solo si quieres ver de dónde sale la media** (el método completo del profesor, Ejercicio 10.5). En el examen no hace falta: con la línea de arriba basta.

Las Ka (Ka = 10 elevado a menos el pKa): Ka1 = 10⁻⁶·³⁶ = 4,37·10⁻⁷ · Ka2 = 10⁻¹⁰·³³ = 4,68·10⁻¹¹.

Lo hago como el profesor (Ejercicio 10.5) y como en el P10-2: escribo lo que hace el HCO₃⁻ con el agua y lo sumo. Lo que sale a los dos lados (H₂O, H₃O⁺ y OH⁻) se tacha, y las K se multiplican:

| Qué pasa en el vaso | Reacción | K |
|---|---|---|
| unos HCO₃⁻ dan su H al agua | HCO₃⁻ + H₂O ⇌ CO₃²⁻ + H₃O⁺ | Ka2 |
| otros HCO₃⁻ le quitan un H al agua | HCO₃⁻ + H₂O ⇌ H₂CO₃ + OH⁻ | Kb = Kw/Ka1 |
| el H₃O⁺ y el OH⁻ se encuentran y se hacen agua | H₃O⁺ + OH⁻ ⇌ H₂O + H₂O | 1/Kw |
| **sumadas** | **2 HCO₃⁻ ⇌ H₂CO₃ + CO₃²⁻** | **Ka2 · (Kw/Ka1) · (1/Kw) = Ka2/Ka1** |

**Reacción** 2 HCO₃⁻ ⇌ H₂CO₃ + CO₃²⁻

$$K = \dfrac{K_{a2}}{K_{a1}} = \dfrac{4{,}68\cdot 10^{-11}}{4{,}37\cdot 10^{-7}} = 1{,}07\cdot 10^{-4}$$

x = lo que se forma de H₂CO₃ (y de CO₃²⁻, uno de cada); por cada uno se gastan **dos** HCO₃⁻ → −2x.

| | 2 HCO₃⁻ | H₂CO₃ | CO₃²⁻ |
|---|---|---|---|
| Principio (M) | 0,250 | 0 | 0 |
| Cambio | −2x | +x | +x |
| **Equilibrio** | **0,250 − 2x** | **x** | **x** |

Escribo la K y hago la **raíz cuadrada a los dos lados** (arriba y abajo hay cuadrados):

$$1{,}07\cdot 10^{-4} = \dfrac{x^2}{(0{,}250 - 2x)^2} \;\Rightarrow\; 0{,}0104 = \dfrac{x}{0{,}250 - 2x}$$

Paso el denominador multiplicando, reparto, junto las x y divido:

$$2{,}59\cdot 10^{-3} - 0{,}0207\,x = x \;\Rightarrow\; 2{,}59\cdot 10^{-3} = 1{,}021\,x \;\Rightarrow\; x = 2{,}54\cdot 10^{-3}\ \text{M}$$

**En el equilibrio:** [HCO₃⁻] = 0,250 − 2x = **0,245 M** · [H₂CO₃] = [CO₃²⁻] = x = **2,54·10⁻³ M**. El HCO₃⁻ casi no se mueve.

Saco el H₃O⁺ de la Ka1, que ya tiene todo menos él (Ka1 = [HCO₃⁻]·[H₃O⁺] / [H₂CO₃]; paso el [H₂CO₃] multiplicando y el [HCO₃⁻] dividiendo):

$$[\text{H}_3\text{O}^+] = \dfrac{K_{a1}\cdot[\text{H}_{2}\text{CO}_{3}]}{[\text{HCO}_{3}^{-}]} = \dfrac{4{,}37\cdot 10^{-7}\cdot 2{,}54\cdot 10^{-3}}{0{,}245} = 4{,}52\cdot 10^{-9}\ \text{M} \;\Rightarrow\; \text{pH} = 8{,}35$$

Sale lo mismo que con la media: **pH = 8,35** ✔.

RESULTADO: **formiato potásico: pH = 8,57 · bicarbonato potásico: pH = 8,35**

**Lo que tienes que llevarte:**
- **Ion que solo puede coger H⁺** (HCOO⁻, CH₃COO⁻, CO₃²⁻) → **base débil con Kb = Kw/Ka**.
- **Ion que puede dar y coger** (HCO₃⁻) → **anfótero**: tabla de 2 HCO₃⁻ ⇌ H₂CO₃ + CO₃²⁻ (o su atajo, la media de los pKa). El pH no depende de la concentración: en la tabla, x/(c − 2x) = √K para cualquier c, y el H₃O⁺ = Ka1·x/(c − 2x) sale siempre igual.

### Lo que cae de teoría y no sale en los problemas: ácidos y bases de Lewis (diap. 21-22)

[[IMG img/t10_T_lewis.svg 100%]]

**Con lo que ya has visto:** en el Paso 0, el NH₃ **coge un H⁺** del agua. ¿Con qué lo coge? El N del NH₃ tiene **dos electrones que no usa en ningún enlace** (un **par libre** o «par solitario»), y con ellos «agarra» el H⁺, que no tiene ningún electrón. Lewis generaliza eso **sin hablar de H⁺**:
- **Base de Lewis:** **da un par de electrones** (tiene pares solitarios): NH₃, H₂O, OH⁻, F⁻, Cl⁻, aminas, éteres.
- **Ácido de Lewis:** **acepta ese par** (le falta un par o tiene sitio libre): BF₃, AlCl₃, FeCl₃, los cationes metálicos (Cu²⁺, Fe³⁺, Al³⁺) y el propio H⁺.
- Al juntarse forman un **enlace covalente coordinado** (los dos electrones los pone la base) y el producto es un **aducto**: BF₃ + :NH₃ → F₃B←NH₃.

**Lo que hay que saber de la diap. 22:** todo ácido de Brønsted es de Lewis (el H⁺ acepta un par), pero **no al revés**: el BF₃ **no tiene ningún H**. El FeCl₃ y el AlCl₃ se usan como **catalizadores** (en una reacción de química orgánica llamada Friedel-Crafts; solo hace falta el nombre). El Al₂O₃ es **anfótero de Lewis**. Y los **complejos del Tema 12** son esto mismo: el metal recibe pares de los ligandos.

**Dos palabras que salen en las respuestas:** el **octeto** es la regla de que un átomo «quiere» tener **8 electrones** a su alrededor (del tema de enlace). El B del BF₃ solo tiene **6**: le **faltan 2**, justo un par → por eso acepta uno.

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
