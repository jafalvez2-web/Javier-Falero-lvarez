# Teoría del Tema 10 (las diapositivas, explicadas)

## 1. Arrhenius (diap. 3-4)

La primera idea de ácido y base, la más sencilla:

- **Ácido:** en agua suelta **H⁺** (que en realidad va pegado a un agua: **H₃O⁺**). HCl → H⁺ + Cl⁻.
- **Base:** en agua suelta **OH⁻**. NaOH → Na⁺ + OH⁻.
- **Neutralización:** ácido + base → sal + agua (el H⁺ y el OH⁻ se juntan y forman H₂O).

**Lo que NO explica** (diap. 4), y por eso hace falta otra teoría:
- Solo vale **en agua**.
- No explica los **anfóteros**: el H₂PO₄⁻ o el HCO₃⁻ pueden hacer de ácido **y** de base.
- No explica por qué el **NH₃** o el **NaClO** son básicos si **no tienen OH⁻** que soltar.

## 2. Brønsted, el agua y el pH (diap. 5-10)

### Ácido = da un H⁺; base = lo coge

[[IMG img/t10_T_bronsted.svg 100%]]

**Brønsted-Lowry** (diap. 5): una reacción ácido-base es **pasar un protón (H⁺)** de uno a otro.
- **Ácido** = el que **da** el H⁺. **Base** = la que lo **coge**.
- Al dar el H⁺, el ácido se convierte en su **base conjugada** (HA → A⁻). Al cogerlo, la base se convierte en su **ácido conjugado** (NH₃ → NH₄⁺). Un **par conjugado** son dos especies que solo se diferencian en un H⁺.
- Ahora sí se explica el NH₃: **coge un H⁺ del agua** y deja un OH⁻ suelto.
- **Anfótero** (diap. 5): puede hacer de ácido o de base. El **agua** es el ejemplo más importante.

**Con quién va el H⁺** (diap. 7): el H⁺ pasa **del ácido más fuerte a la base más fuerte**. Un ácido **fuerte** tiene una base conjugada **muy débil** (el Cl⁻ no coge H⁺ de nadie), y al revés.

### El agua se rompe un poquito: Kw

[[IMG img/t10_T_escala.svg 100%]]

Hasta el agua pura tiene unos pocos iones: un agua le pasa un H⁺ a otra (**autoionización**, diap. 9):

$$\text{H}_2\text{O} + \text{H}_2\text{O} \rightleftharpoons \text{H}_3\text{O}^+ + \text{OH}^- \qquad K_w = [\text{H}_3\text{O}^+][\text{OH}^-] = 1{,}0\cdot10^{-14}$$

- En agua pura hay **los mismos** de cada uno: 10⁻⁷ M y 10⁻⁷ M.
- **Kw se cumple SIEMPRE** en cualquier disolución acuosa: si sube el H₃O⁺, baja el OH⁻ y al revés. Si sé uno, sé el otro: **[OH⁻] = 10⁻¹⁴ / [H₃O⁺]**.
- Kw es una K de equilibrio, así que **depende de la temperatura** (los 10⁻¹⁴ son a 25 °C).

### El pH: una forma cómoda de escribir [H₃O⁺]

(diap. 10) Las concentraciones de H₃O⁺ son números feos (10⁻³, 10⁻⁹…). El pH los convierte en números de 0 a 14:

$$\text{pH} = -\log[\text{H}_3\text{O}^+] \qquad \text{pOH} = -\log[\text{OH}^-] \qquad \text{pH} + \text{pOH} = 14$$

- **pH < 7 ácido · pH = 7 neutro · pH > 7 básico** (a 25 °C).
- Cada unidad de pH es **10 veces** más (o menos) H₃O⁺.
- **Para volver** de pH a concentración: [H₃O⁺] = 10^(−pH). Ejemplo: pH 4,54 → [H₃O⁺] = 10⁻⁴·⁵⁴ = 2,9·10⁻⁵ M.

### Pregunta de teoría de examen · apartado 2

##### T10-2.1 · Segundo parcial, 19 de diciembre de 2024 (ej. 1b) · El pH de un ácido fuerte concentrado

[[SOL|Pregunta del examen| 177:255-310]]

**Lo que te preguntan:** al medir el pH de un ácido fuerte concentrado no sale −log[H₃O⁺]. ¿Por qué? ¿Sale mayor o menor?

**Respuesta:** porque el pH-metro mide la **actividad** de los H₃O⁺, no su concentración. En una disolución concentrada la actividad es menor que la concentración, así que el **pH experimental sale mayor** que el calculado.

**Explicado paso a paso.**
1. **El cálculo de papel:** ácido fuerte → se rompe todo → [H₃O⁺] = c → pH = −log c.
2. **Lo que mide el aparato:** cuánto «actúan» los H₃O⁺, es decir, su **actividad** (Tema 8): a = γ·c.
3. **En una disolución concentrada** hay muchos iones: cada H₃O⁺ va rodeado de aniones que lo frenan (atmósfera iónica). Por eso γ < 1 y **a < c**.
4. **Con el logaritmo:** el log de un número más pequeño es más negativo; con el signo menos delante, el pH sale **más grande**.

**Ejemplo:** HCl 1,0 M con γ = 0,8: pH calculado = −log 1,0 = 0; pH medido = −log 0,8 = **0,10**. Se comporta como algo **menos ácido** de lo que dice el papel. (También está en el Tema 8, ficha T8-7.7.)

## 3. Fuerza de ácidos y bases (diap. 11-16)

[[IMG img/t10_T_fuerza.svg 100%]]

### Fuertes: se rompen del todo

(diap. 11) Un ácido **fuerte** (HCl, HBr, HI, HNO₃, HClO₄, el 1.er H del H₂SO₄) se rompe **entero**: **[H₃O⁺] = c del ácido**. Una base fuerte (NaOH, KOH, Ca(OH)₂): **[OH⁻] = c × número de OH⁻**. El agua se desprecia salvo que la disolución sea muy diluida (≈ 10⁻⁷ M).

**Ejemplo:** HCl 0,020 M → pH = −log 0,020 = 1,70. NaOH 0,010 M → pOH = 2 → pH = 12.

### Débiles: se rompen un poco, con su Ka

(diap. 6, 13-14) Un ácido **débil** solo se rompe en parte, y la Ka dice cuánto:

$$\text{HA} + \text{H}_2\text{O} \rightleftharpoons \text{A}^- + \text{H}_3\text{O}^+ \qquad K_a = \dfrac{[\text{A}^-][\text{H}_3\text{O}^+]}{[\text{HA}]}$$

Con una base débil, igual pero con Kb y OH⁻ (NH₃ + H₂O ⇌ NH₄⁺ + OH⁻). **Ka más pequeña = más débil.** pKa = −log Ka: **pKa más grande = más débil.**

### Los «puntos a considerar» del profesor (diap. 12)

Esta diapositiva es **la receta** para cualquier ácido o base débil:
1. **¿Qué especies hay?** Si es un ácido: HA, A⁻ y H₃O⁺ (desprecio el OH⁻).
2. **¿Qué reacciones las producen?** La del ácido (Ka) y la del agua (Kw).
3. **¿Puedo despreciar alguna?** La del agua, salvo que el ácido esté muy diluido o sea tan débil como el agua.
4. **¿Puedo simplificar?** **Si c ≥ 100·Ka**, el ácido casi no se rompe: c − x ≈ c. Entonces **x = √(Ka·c)**.
5. **¿Es razonable?** La aproximación vale si **α = x/c < 5 %**. Y un ácido debe dar pH < 7; una base, pH > 7.

### El grado de disociación α (diap. 16)

$$\alpha = \dfrac{[\text{H}_3\text{O}^+]}{[\text{HA}]_0} \qquad \alpha(\%) = \alpha\cdot 100$$

**Cuanto más diluido, más se rompe** (el α aumenta al diluir).

**Ejemplo de los dos casos:**
- Acético 0,10 M (Ka = 1,8·10⁻⁵): 100·Ka = 0,0018 < 0,10 → aproximo: x = √(1,8·10⁻⁶) = 1,34·10⁻³ M → pH 2,87, α = 1,3 % ✓.
- Bromoacético 0,050 M (Ka = 1,25·10⁻³): 100·Ka = 0,125 > 0,050 → **NO** puedo aproximar: segundo grado → x = 7,31·10⁻³ M, α = 14,6 % (es el P10-1).

## 4. Polipróticos e hidrólisis de sales (diap. 17-20)

### Ácidos polipróticos: varios H, uno detrás de otro

(diap. 17-18) El H₂A suelta sus H⁺ **de uno en uno**, cada uno con su Ka:

$$\text{H}_2\text{A} \rightleftharpoons \text{HA}^- + \text{H}^+ \ (K_{a1}) \qquad \text{HA}^- \rightleftharpoons \text{A}^{2-} + \text{H}^+ \ (K_{a2})$$

Las tres ideas de la diapositiva 18:
1. **Ka1 ≫ Ka2**: el H₃O⁺ sale casi todo de la **primera** ruptura. El pH se calcula **como un ácido débil normal con Ka1**.
2. Las concentraciones que salen de la 1.ª se meten **directamente** en la 2.ª. Como [HA⁻] ≈ [H₃O⁺], al meterlas en la Ka2 se van y queda **[A²⁻] = Ka2**.
3. No se puede sumar todo en una reacción neta y resolver de golpe.

### El pH de una sal: ¿de dónde vienen sus iones?

[[IMG img/t10_T_hidrolisis.svg 100%]]

(diap. 19-20) Al disolver una sal, sus iones pueden reaccionar con el agua (**hidrólisis**). La regla es mirar **de qué ácido y de qué base viene** cada ion:

1. **Ácido fuerte + base fuerte** (NaCl, KNO₃): no hidroliza → **pH 7**.
2. **Ácido débil + base fuerte** (CH₃COONa, NaF, KCN): el anión **coge H⁺ del agua** → **pH > 7**.
3. **Ácido fuerte + base débil** (NH₄Cl): el catión **da H⁺ al agua** → **pH < 7**.
4. **Ácido débil + base débil** (NH₄CN, acetato de amonio): los dos hidrolizan → **depende de Ka y Kb**.

**La K del ion que hidroliza** se saca de la de su pareja (diap. 19):

$$K_a(\text{NH}_4^+) = \dfrac{K_w}{K_b(\text{NH}_3)} \qquad pK_a + pK_b = 14$$

**Ejemplo:** NH₄Cl 0,250 M, pKb(NH₃) = 4,74 → pKa(NH₄⁺) = 9,26 → x = √(10⁻⁹·²⁶ · 0,250) = 1,17·10⁻⁵ M → **pH 4,93** (P10-51).

**El anfótero** (diap. 38): una sal como NaHCO₃ trae un ion que puede dar **y** coger H⁺. Su pH es la media de los dos pKa que lo rodean: **pH = (pKa1 + pKa2)/2**, y **no depende de la concentración**.

### Preguntas de teoría de examen · apartado 4

##### T10-4.1 · Convocatoria de febrero, 3 de febrero de 2011 (ej. 1c, test) · La sal de un ácido fuerte y una base débil

[[SOL|Pregunta del examen y respuesta marcada| 9:368-437]]

**Lo que te preguntan:** ¿qué pH tiene la sal que sale de un ácido fuerte y una base débil (como NH₄Cl)?

**Respuesta: débilmente ácido.**

**Explicado paso a paso.**
1. La sal tiene dos iones. El que viene del **ácido fuerte** (Cl⁻) es una base **muy débil**: no hace nada.
2. El que viene de la **base débil** (NH₄⁺) es un ácido **débil**: da un H⁺ al agua: NH₄⁺ + H₂O ⇌ NH₃ + H₃O⁺.
3. Sale H₃O⁺ → **ácido**. Pero **poco**, porque Ka(NH₄⁺) = 5,6·10⁻¹⁰ es muy pequeña: **débilmente** ácido (pH 4-6), no fuertemente.

##### T10-4.2 · Primera convocatoria, 20 de enero de 2022 (ej. 1d) · Acetato sódico + cloruro de piridinio

[[SOL|Pregunta del examen| 148:457-515]]

**Lo que te preguntan:** mezclo los mismos moles de acetato sódico (AcONa) y cloruro de piridinio (PyH⁺Cl⁻). ¿Qué pH tiene? ¿Es un tampón?

**Respuesta:** pH ≈ **5,0** (la media de los dos pKa: 4,74 y 14 − 8,75 = 5,25). **Sí** es un tampón: en el vaso hay a la vez un ácido débil y una base débil que no se anulan.

**Explicado paso a paso.**
1. **¿Qué iones hay?** Na⁺ y Cl⁻ (espectadores), AcO⁻ (una base débil) y PyH⁺ (un ácido débil, el ácido conjugado de la piridina).
2. **¿Reaccionan entre ellos?** El PyH⁺ le puede pasar su H⁺ al AcO⁻: PyH⁺ + AcO⁻ ⇌ Py + AcOH. Pero los dos son débiles y sus pKa (5,25 y 4,74) están muy cerca, así que **casi no reaccionan** (K = 10^(4,74 − 5,25) ≈ 0,3).
3. **El pH:** con los mismos moles de los dos, el pH queda **a mitad de camino** entre los dos pKa: (4,74 + 5,25)/2 ≈ **5,0** (como un anfótero ⚠️).
4. **¿Tampón?** Sí: si echo un ácido, lo come el AcO⁻ (o la piridina que se forme); si echo una base, la come el PyH⁺ (o el AcOH). Hay una «esponja» para cada ataque.

⚠️ La respuesta del profesor no está en el PDF; esta es la mía con la teoría de las diapositivas.

## 5. Lewis (diap. 21-22)

[[IMG img/t10_T_lewis.svg 100%]]

Lewis amplía la idea **sin hablar de H⁺**, hablando de **electrones** (diap. 21):
- **Base de Lewis:** **da un par de electrones** (tiene pares solitarios): NH₃, H₂O, OH⁻, F⁻, Cl⁻, aminas, éteres.
- **Ácido de Lewis:** **acepta ese par** (tiene el octeto incompleto o sitio libre): BF₃, AlCl₃, FeCl₃, los cationes metálicos, y el propio H⁺.
- Al juntarse forman un **enlace covalente coordinado** (los dos electrones los pone la base) y el producto se llama **aducto**.

**Lo que hay que saber de la diap. 22:**
- **Todo ácido de Brønsted es ácido de Lewis** (el H⁺ acepta un par), pero **no al revés**: el **BF₃** es ácido de Lewis y **no** de Brønsted (no tiene H⁺ que dar).
- El FeCl₃ y el AlCl₃ son ácidos de Lewis que se usan como **catalizadores** (Friedel-Crafts).
- También hay **anfóteros de Lewis**: el Al₂O₃ reacciona con ácidos (da AlCl₃) y con bases (da [Al(OH)₄]⁻).
- **Los complejos del Tema 11** son exactamente esto: el metal (ácido de Lewis) recibe pares de los ligandos (bases de Lewis).

### Preguntas de teoría de examen · apartado 5

##### T10-5.1 · Segundo parcial, 18 de enero de 2011 (ej. 1d, test) · BF₃ + NH₃

[[SOL|Pregunta del examen y respuesta marcada| 4:341-390]]

**Lo que te preguntan:** en BF₃ + NH₃ → F₃B–NH₃, ¿qué hace el BF₃?

**Respuesta: actúa como un ácido de Lewis.**

**Explicado paso a paso.**
1. **¿Quién tiene un par libre?** El N del NH₃ (un par solitario). **¿A quién le falta?** Al B del BF₃: solo tiene 6 electrones a su alrededor (octeto incompleto).
2. El N **da** su par y el B lo **acepta** → enlace coordinado F₃B←NH₃ (el aducto).
3. El que acepta el par es el **ácido de Lewis**: el BF₃.
4. **Por qué no es de Brønsted:** el BF₃ no tiene ningún H⁺ que dar. Solo la teoría de Lewis lo explica.

##### T10-5.2 · Convocatoria de febrero, 3 de febrero de 2011 (ej. 2d, verdadero o falso) · «Solo los compuestos con H pueden ser ácidos»

[[SOL|Pregunta del examen| 9:700-715]]

**Lo que te preguntan:** ¿verdadero o falso que solo los compuestos con hidrógeno pueden actuar como ácidos?

**Respuesta: falso.**

**Explicado paso a paso.**
1. **Es verdad solo con Arrhenius y Brønsted**: ahí el ácido tiene que soltar un H⁺, así que necesita tener H.
2. **Con Lewis no hace falta**: un ácido es cualquier especie que **acepte un par de electrones**.
3. **Contraejemplos:** BF₃, AlCl₃, FeCl₃, Cu²⁺, Fe³⁺… ninguno tiene H y todos son ácidos de Lewis (diap. 22).

##### T10-5.3 · Segundo parcial, 16 de enero de 2012 (ej. 1b) · AlCl₃, SiCl₄ o F⁻

[[SOL|Pregunta del examen| 20:198-237]]

**Lo que te preguntan:** de AlCl₃, SiCl₄ y F⁻, ¿cuál es probable que actúe como ácido de Lewis?

**Respuesta: el AlCl₃.**

**Explicado paso a paso** (pregunta a cada uno: ¿le falta un par o le sobra?):
1. **AlCl₃:** el Al tiene 3 electrones de valencia y forma 3 enlaces → solo **6 electrones** a su alrededor. **Le falta un par** → acepta uno → **ácido de Lewis** (diap. 22: catalizador de Friedel-Crafts).
2. **SiCl₄:** el Si forma 4 enlaces → **octeto completo**. No tiene hueco en su capa de valencia ni pares libres en el Si: no es ni ácido ni base claros. ⚠️ (En realidad puede aceptar pares usando orbitales d, pero mucho menos que el AlCl₃.)
3. **F⁻:** tiene **4 pares solitarios** y carga negativa → **da** pares → es una **base de Lewis**, no un ácido.

##### T10-5.4 · Primera convocatoria de 2013 (ej. 1d) · Qué son, con un ejemplo de cada

[[SOL|Pregunta del examen| 34:637-665]]

**Lo que te preguntan:** definir ácido y base de Lewis con un ejemplo de cada uno.

**Respuesta:**
- **Ácido de Lewis:** especie que **acepta un par de electrones** porque tiene el octeto incompleto o un orbital vacío. Ejemplo: **BF₃** (o AlCl₃, Cu²⁺, H⁺).
- **Base de Lewis:** especie que **da un par de electrones** que no está compartiendo (par solitario). Ejemplo: **NH₃** (o H₂O, OH⁻, F⁻).

**Explicado paso a paso:** al juntarse, la base pone los dos electrones del enlace (**enlace covalente coordinado**) y se forma un **aducto**: BF₃ + :NH₃ → F₃B←NH₃ (diap. 21). Pon siempre la reacción del ejemplo: así se ve quién da y quién recibe.

##### T10-5.5 · Primera convocatoria, 7 de febrero de 2014 (ej. 1d) · Quién es quién: éter + AlCl₃

[[SOL|Pregunta del examen| 46:535-641]]

**Lo que te preguntan:** qué son un ácido y una base de Lewis, y quién es quién en la reacción del dietil éter con AlCl₃.

**Respuesta:** el **éter** es la **base de Lewis** (da un par del O) y el **AlCl₃** es el **ácido de Lewis** (lo acepta). Se forma el aducto Et₂O⁺–Al⁻Cl₃.

**Explicado paso a paso.**
1. **Busca los pares libres:** el O del éter (CH₃CH₂–O–CH₂CH₃) tiene **dos pares solitarios** (en el dibujo del enunciado, los dos puntos sobre el O).
2. **Busca el hueco:** el Al del AlCl₃ solo tiene 6 electrones: le falta un par.
3. **La flecha** va del par del O al Al: el O **da** (base) y el Al **acepta** (ácido).
4. **Las cargas del dibujo** lo confirman: el O se queda con **carga +** (ha prestado electrones) y el Al con **carga −** (los ha recibido).

##### T10-5.6 · Primera convocatoria, 11 de enero de 2024 (ej. 1c) · Dos ejemplos de cada

[[SOL|Pregunta del examen| 170:368-391]]

**Lo que te preguntan:** qué son un ácido y una base de Lewis, con **dos** ejemplos de cada.

**Respuesta:**
- **Ácido de Lewis** (acepta un par de electrones): **BF₃** y **AlCl₃** (octeto incompleto). Otros: FeCl₃, Cu²⁺, Fe³⁺, H⁺.
- **Base de Lewis** (da un par de electrones): **NH₃** y **H₂O** (pares solitarios). Otros: OH⁻, F⁻, Cl⁻, aminas.

**Explicado paso a paso:** pon una reacción que lo demuestre, por ejemplo BF₃ + NH₃ → F₃B←NH₃, o Cu²⁺ + 4 NH₃ → [Cu(NH₃)₄]²⁺ (el metal acepta cuatro pares: un complejo, que es una reacción ácido-base de Lewis).

## 6. Disoluciones reguladoras (diap. 23-30)

### El efecto del ion común (diap. 23)

Si a un ácido débil (acético) le echo un ion que ya sale en su equilibrio (H₃O⁺ con HCl, o acetato con acetato sódico), por **Le Châtelier** el equilibrio se va **a la izquierda**: el ácido **se rompe todavía menos**. Esto es el **efecto del ion común**, y es la base de los tampones.

**Ejemplo:** acético 0,10 M solo → α = 1,3 %. Acético 0,10 M + acetato sódico 0,10 M → x = Ka = 1,8·10⁻⁵ M → α = 0,018 %: casi no se rompe.

### Qué es un tampón y cómo funciona

[[IMG img/t10_T_tampon.svg 100%]]

(diap. 24, 28) Un **tampón** (disolución reguladora) es una disolución cuyo pH **apenas cambia** al añadir **un poco** de ácido o de base. Lleva a la vez:
1. un **ácido débil y su base conjugada** (acético + acetato), o
2. una **base débil y su ácido conjugado** (NH₃ + NH₄⁺).

**Cómo funciona** (diap. 28): tiene una «esponja» para cada ataque.
- **Si echo un ácido**, la base conjugada se lo come: A⁻ + H₃O⁺ → HA + H₂O. Sube un poco el HA y baja un poco el A⁻.
- **Si echo una base**, el ácido débil se la come: HA + OH⁻ → A⁻ + H₂O. Baja un poco el HA y sube un poco el A⁻.
- En los dos casos el H₃O⁺ o el OH⁻ **no se quedan sueltos**; solo cambia un poco el **cociente A⁻/HA**, y el pH se mueve muy poco.

### Henderson-Hasselbalch: el pH de un tampón

[[IMG img/t10_T_intervalo.svg 100%]]

(diap. 25) Sale de despejar la Ka y tomar logaritmos:

$$\text{pH} = pK_a + \log\dfrac{[\text{base conjugada}]}{[\text{ácido}]}$$

- **Mitad y mitad** → log 1 = 0 → **pH = pKa**.
- Más base que ácido → pH > pKa; más ácido → pH < pKa.
- **Límites** (diap. 25): vale si **0,1 < base/ácido < 10** y si las dos concentraciones son **> 100·Ka**.
- ⚠️ Como base y ácido están en el **mismo volumen**, puedo poner **mmol** en lugar de concentraciones.
- Con una base débil (NH₃/NH₄⁺) uso el **pKa del ácido conjugado**: pKa = 14 − pKb = 14 − 4,74 = 9,26.

**Ejemplo:** 0,10 mol NH₃ + 0,20 mol NH₄Cl → pH = 9,26 + log (0,10/0,20) = 9,26 − 0,30 = **8,96**.

### Cómo se prepara un tampón (diap. 26-27)

**Pasos** (diap. 26): 1) elige un ácido débil con **pKa cerca del pH** que quieres; 2) calcula el **cociente base/ácido** con H-H; 3) calcula las cantidades.

**Seis maneras** (diap. 27), en dos grupos:

| Con un ácido débil HA | Con una base débil B |
|---|---|
| mezclar **HA + su sal** (NaA) | mezclar **B + su sal** (BH⁺Cl⁻) |
| **HA + un poco de base fuerte** (NaOH): se forma A⁻ | **B + un poco de ácido fuerte** (HCl): se forma BH⁺ |
| **sal NaA + un poco de ácido fuerte** (HCl): se forma HA | **sal BH⁺Cl⁻ + un poco de base fuerte** (NaOH): se forma B |

La clave de las de «un poco de fuerte»: **el fuerte se gasta entero** y fabrica la otra forma. Si echas demasiado, te pasas y ya no hay tampón.

### Capacidad reguladora e intervalo de regulación (diap. 29)

- **Capacidad reguladora:** **cuánto** ácido o base puede neutralizar el tampón **sin que el pH cambie apreciablemente** (≈ 1 unidad). Es **máxima** cuando el ácido y la base conjugada están **en concentraciones altas y parecidas**. Más concentrado = más capacidad (más «esponja»).
- **Intervalo de regulación:** el rango de pH en el que funciona bien: **pKa − 1 < pH < pKa + 1** (base/ácido entre 1/10 y 10).

**Ejemplo:** tampón acético/acetato (pKa 4,74) → regula de **3,74 a 5,74**. Si quieres pH 9, no sirve: usa NH₄⁺/NH₃ (pKa 9,26).

### Tampones fisiológicos (diap. 30)

Las biomoléculas solo funcionan en un pH muy concreto, y el agua sola no lo aguanta (una gota de ácido lo cambia mucho). Por eso los líquidos del cuerpo llevan tampones:
- **Bicarbonato** (sangre): CO₂ + H₂O → H₂CO₃ ⇌ HCO₃⁻ + H⁺.
- **Fosfato** (dentro de las células): H₂PO₄⁻ ⇌ HPO₄²⁻ + H⁺ (pKa2 = 7,2, perfecto para pH 7,4).
- **Hemoglobina**, y en general **aminoácidos y proteínas**.

### Preguntas de teoría de examen · apartado 6

Casi todas preguntan lo mismo (**cómo funciona un tampón**). Te pongo primero la respuesta modelo completa y después cada pregunta con lo que tiene de particular.

> **Respuesta modelo: «¿Cómo actúa un tampón frente a un ácido o una base?»**
> Un tampón contiene a la vez un ácido débil (HA) y su base conjugada (A⁻) en cantidades parecidas (diap. 24). Si se añade un ácido, la base conjugada lo neutraliza: A⁻ + H₃O⁺ → HA + H₂O. Si se añade una base, el ácido débil la neutraliza: HA + OH⁻ → A⁻ + H₂O (diap. 28). Así el H₃O⁺ o el OH⁻ añadidos no quedan libres: solo cambia ligeramente el cociente [A⁻]/[HA], y por Henderson-Hasselbalch, pH = pKa + log([A⁻]/[HA]), el pH varía muy poco. Funciona mientras el cociente esté entre 0,1 y 10 (pKa ± 1) y mientras no se gaste una de las dos formas.

##### T10-6.1 · Convocatoria de febrero, 3 de febrero de 2011 (ej. 2c, verdadero o falso) · Acético + hidróxido sódico

[[SOL|Pregunta del examen| 9:680-701]]

**Lo que te preguntan:** ¿se puede formar un tampón con ácido acético e hidróxido sódico?

**Respuesta: verdadero**, siempre que el NaOH esté **en menos cantidad** que el acético.

**Explicado paso a paso.**
1. El NaOH es fuerte y reacciona **entero** con el acético: AcOH + OH⁻ → AcO⁻ + H₂O.
2. Si echo **menos** NaOH que acético (por ejemplo, la mitad), queda acético sin reaccionar **y** se ha formado acetato: **ya tengo las dos formas** → tampón (diap. 27, 2.º método).
3. Si echo **igual o más** NaOH, se gasta todo el acético y solo queda acetato (o acetato + NaOH sobrante): **no** hay tampón.

##### T10-6.2 · Segundo parcial, 16 de enero de 2012 (ej. 1a) · Ácido de pKa 5 + base fuerte: cómo, y su intervalo

[[SOL|Pregunta del examen| 20:127-199]]

**Lo que te preguntan:** cómo se obtiene un tampón a partir de un ácido débil (pKa = 5) y una base fuerte, y cuál es su intervalo de regulación.

**Respuesta:** añadiendo al ácido débil **menos moles de base fuerte que de ácido** (lo ideal, la **mitad**), para que se forme parte de la base conjugada. Su intervalo de regulación es **pH 4 a 6** (pKa ± 1).

**Explicado paso a paso.**
1. HA + OH⁻ → A⁻ + H₂O: la base fuerte reacciona **entera** y convierte parte del HA en A⁻.
2. Con la mitad de base: mitad HA, mitad A⁻ → pH = pKa = 5 y **máxima capacidad**.
3. **Intervalo:** pKa − 1 a pKa + 1 = **4 a 6** (diap. 29). Fuera de ahí una de las dos formas es menos del 10 % de la otra y ya no regula bien.

##### T10-6.3 · Segunda convocatoria, 16 de junio de 2014 (ej. 1e, verdadero o falso) · El acetato de amonio, ¿tampón?

[[SOL|Pregunta del examen| 48:326-342]]

**Lo que te preguntan:** ¿es verdad que una disolución de acetato de amonio es un tampón?

**Respuesta: verdadero** ⚠️ (el profesor no da la respuesta en el PDF; lo razono con las diapositivas y con la pregunta T10-6.12, que es la misma).

**Explicado paso a paso.**
1. **¿Qué iones hay?** NH₄⁺ (ácido débil, pKa 9,26) y AcO⁻ (base débil, pKb 9,26).
2. **Frente a un ácido:** lo neutraliza el **AcO⁻**: AcO⁻ + H₃O⁺ → AcOH + H₂O.
3. **Frente a una base:** la neutraliza el **NH₄⁺**: NH₄⁺ + OH⁻ → NH₃ + H₂O.
4. Hay una «esponja» para cada ataque → **sí regula**. Su pH es (14 − pKb + pKa)/2 = (14 − 4,74 + 4,74)/2 = **7,0**.
5. **El matiz:** no es un tampón «de libro» (un par conjugado HA/A⁻), y su capacidad es **menor** que la de un acético/acetato, porque 7,0 queda lejos de los pKa de los dos pares (4,74 y 9,26): al principio el pH se mueve más.

##### T10-6.4 · Segundo parcial, 11 de enero de 2016 (ej. 1c) · ¿Cómo funciona un tampón?

[[SOL|Pregunta del examen| 63:256-279]]

**Respuesta:** la **respuesta modelo** de arriba, tal cual. **Pon las dos reacciones** (con el ácido y con la base) y **Henderson-Hasselbalch**: son los puntos que se puntúan.

##### T10-6.5 · Primera convocatoria, 3 de febrero de 2016 (ej. 1a) · ¿Cómo funciona un tampón?

[[SOL|Pregunta del examen| 66:555-595]]

**Respuesta:** la **respuesta modelo**. Añade un ejemplo concreto para que se vea: tampón acético/acetato; con HCl: CH₃COO⁻ + H₃O⁺ → CH₃COOH + H₂O; con NaOH: CH₃COOH + OH⁻ → CH₃COO⁻ + H₂O.

##### T10-6.6 · Primera convocatoria, 1 de febrero de 2017 (ej. 1e) · Tres maneras de preparar NH₄⁺/NH₃

[[SOL|Pregunta del examen| 80:317-361]]

**Lo que te preguntan:** tres maneras de preparar un tampón NH₃/NH₄⁺ y su intervalo de regulación (pKb = 4,74).

**Respuesta** (diap. 27):
1. **Mezclar NH₃ y una sal de amonio** (NH₄Cl) en la proporción adecuada.
2. **NH₃ + un poco de ácido fuerte** (HCl, menos moles que de NH₃): NH₃ + H₃O⁺ → NH₄⁺ + H₂O. Queda NH₃ y se forma NH₄⁺.
3. **NH₄Cl + un poco de base fuerte** (NaOH, menos moles que de NH₄⁺): NH₄⁺ + OH⁻ → NH₃ + H₂O. Queda NH₄⁺ y se forma NH₃.

**Intervalo:** pKa(NH₄⁺) = 14 − 4,74 = **9,26** → regula de **8,26 a 10,26**.

**La trampa:** te dan el **pKb** y el intervalo va con el **pKa** del ácido conjugado. Si pones 4,74 ± 1 está mal.

##### T10-6.7 · Segunda convocatoria, 14 de septiembre de 2017 (ej. 1d) · En qué consiste un tampón y cómo actúa

[[SOL|Pregunta del examen| 81:224-268]]

**Respuesta:** **en qué consiste:** un ácido débil y su base conjugada (o una base débil y su ácido conjugado) en concentraciones parecidas (diap. 24). **Cómo actúa:** la **respuesta modelo** (las dos reacciones y H-H).

##### T10-6.8 · Primera convocatoria, 5 de febrero de 2018 (ej. 1b) · El NaHCO₃: ¿tiene capacidad reguladora?

[[SOL|Pregunta del examen| 90:541-580]]

**Lo que te preguntan:** una disolución de NaHCO₃ tiene pH = (pKa1 + pKa2)/2 sea cual sea su concentración. ¿Tiene capacidad reguladora?

**Respuesta: sí, algo**, porque el HCO₃⁻ puede neutralizar ácidos **y** bases. Pero es **pequeña** (menor que la de un tampón HCO₃⁻/CO₃²⁻ o H₂CO₃/HCO₃⁻) porque su pH, 8,3, está **lejos de los dos pKa** (6,35 y 10,33).

**Explicado paso a paso.**
1. **Frente a un ácido:** HCO₃⁻ + H₃O⁺ → H₂CO₃ + H₂O (hace de base).
2. **Frente a una base:** HCO₃⁻ + OH⁻ → CO₃²⁻ + H₂O (hace de ácido).
3. **Por qué poca capacidad:** al principio no hay H₂CO₃ ni CO₃²⁻. Las primeras gotas forman un poquito de uno de ellos y el cociente cambia muchísimo (de casi 0 a algo), así que el pH se mueve más que en un tampón «mitad y mitad». Un tampón regula bien cerca de su **pKa** (diap. 29), y 8,3 está a 2 unidades de los dos.
4. **El dato de que no depende de la concentración** no significa que regule: solo dice dónde está el pH, no cuánto aguanta. ⚠️ (Respuesta razonada por mí; el PDF no la trae.)

##### T10-6.9 · Primera convocatoria, 5 de febrero de 2018 (ej. 1d) · Intervalo y capacidad

[[SOL|Pregunta del examen| 90:601-640]]

**Respuesta** (diap. 29):
- **Intervalo de regulación:** el rango de pH en el que el tampón neutraliza eficazmente ácidos y bases manteniendo el pH casi constante: **pKa − 1 < pH < pKa + 1** (base/ácido entre 1/10 y 10).
- **Capacidad reguladora:** la **cantidad** de ácido o base que puede neutralizar sin que el pH cambie apreciablemente (≈ 1 unidad). Es máxima con el ácido y la base conjugada **concentrados y en cantidades parecidas**.

**Para que no los confundas:** el intervalo dice **dónde** (qué pH); la capacidad dice **cuánto** aguanta. Un tampón 0,01 M y otro 1 M de acético/acetato tienen el **mismo intervalo** (3,74-5,74) pero el segundo tiene **100 veces más capacidad**.

##### T10-6.10 · Primera convocatoria, 5 de febrero de 2019 (ej. 1c) · ¿En qué se basa la capacidad de regulación?

[[SOL|Pregunta del examen| 104:460-483]]

**Respuesta:** en que el tampón contiene **a la vez** una especie que neutraliza ácidos (la base conjugada) y otra que neutraliza bases (el ácido débil), y en el **efecto del ion común** (diap. 23-24): las dos formas están en concentraciones altas, y lo que se añade solo cambia un poco su cociente. Luego, la **respuesta modelo**.

##### T10-6.11 · Primera convocatoria, 5 de febrero de 2019 (ej. 1d) · El acetato de amonio: ¿capacidad reguladora?

[[SOL|Pregunta del examen| 104:482-542]]

**Lo que te preguntan:** el acetato de amonio tiene pH = (14 − pKb + pKa)/2 sea cual sea su concentración. ¿Tiene capacidad reguladora?

**Respuesta: sí** (es la misma idea que T10-6.3): tiene el NH₄⁺ para neutralizar bases y el AcO⁻ para neutralizar ácidos. Con pKa(AcOH) = 4,74 y pKb(NH₃) = 4,74, su pH es 7,0.

**Explicado paso a paso:** frente a un ácido, AcO⁻ + H₃O⁺ → AcOH + H₂O; frente a una base, NH₄⁺ + OH⁻ → NH₃ + H₂O. Como en el NaHCO₃ (T10-6.8), la capacidad es **menor** que la de un par «mitad y mitad», porque pH 7 está lejos de los pKa de los dos pares. ⚠️ (Razonado por mí; el PDF no trae la respuesta.)

##### T10-6.12 · Primera convocatoria, 23 de enero de 2020 (ej. 1d) · El NaHSO₃: ¿capacidad reguladora?

[[SOL|Pregunta del examen| 119:513-556]]

**Lo que te preguntan:** el NaHSO₃ reacciona con ácidos fuertes (da H₂SO₃) y con bases fuertes (da SO₃²⁻). ¿Tiene, por tanto, capacidad reguladora?

**Respuesta:** **algo sí, pero poca**: es el mismo caso que el NaHCO₃ (T10-6.8). Poder reaccionar con los dos no basta para ser un buen tampón.

**Explicado paso a paso.**
1. HSO₃⁻ + H₃O⁺ → H₂SO₃ + H₂O y HSO₃⁻ + OH⁻ → SO₃²⁻ + H₂O: neutraliza las dos cosas.
2. Su pH es (pKa1 + pKa2)/2 ≈ 4,5 (P10-5), a casi 3 unidades de los dos pKa (1,9 y 7,2): **fuera del intervalo pKa ± 1** de los dos pares.
3. Por eso las primeras gotas de ácido o de base mueven el pH bastante. Se convierte en un **buen** tampón cuando ya hay HSO₃⁻ **y** SO₃²⁻ en cantidades parecidas (por ejemplo, tras añadir NaOH: el P10-5 b, pH 7,38). ⚠️ (Razonado por mí.)

##### T10-6.13 · Segunda convocatoria, 14 de septiembre de 2021 (ej. 1d) · Frente a ácidos o bases

[[SOL|Pregunta del examen| 135:490-517]]

**Respuesta:** la **respuesta modelo**, con las dos reacciones y Henderson-Hasselbalch.

##### T10-6.14 · Primera convocatoria, 11 de enero de 2024 (ej. 1b) · Frente a un ácido o una base

[[SOL|Pregunta del examen| 170:346-369]]

**Respuesta:** la **respuesta modelo**. Si quieres rematar, añade un ejemplo con números: tampón con 10 mmol AcOH y 10 mmol AcO⁻ (pH 4,74); echo 1 mmol de HCl → 11 mmol AcOH y 9 mmol AcO⁻ → pH = 4,74 + log(9/11) = **4,65**. Solo ha bajado 0,09. En agua pura, ese mismo mmol en 100 mL daría pH 2.

## 7. Indicadores y curvas de valoración (diap. 31-38)

### Indicadores (diap. 31-32)

[[IMG img/t10_T_indicador.svg 100%]]

Un **indicador** es un ácido débil (HIn) cuya forma ácida y cuya forma básica (In⁻) tienen **colores distintos**. El color que ves depende de cuál de las dos domine (diap. 31): si el 90 % o más es HIn, color 1; si el 90 % o más es In⁻, color 2; en medio, el intermedio. Por eso **cada indicador cambia de color alrededor de su pKa** (diap. 32).
- **Fenolftaleína:** incolora hasta pH 8,2; rosa de 8,2 a 12 (diap. 31).
- Se echa **muy poca**, porque también es un ácido y participaría en el equilibrio.

### Valorar: lo que hay que saber de memoria (diap. 33)

- **Valorante:** la disolución de concentración **conocida** que se va añadiendo (en la bureta).
- **Punto de equivalencia:** el punto en que se ha añadido **justo** la cantidad estequiométrica: ni sobra ácido ni sobra base.
- **Punto final:** el punto en que el **indicador cambia de color**. Se elige el indicador para que coincida con la equivalencia.
- **Curva de valoración:** pH frente al volumen de valorante.

### Las curvas (diap. 34-38)

[[IMG img/t10_T_curvas.svg 100%]]

**Fuerte con fuerte** (diap. 34): empieza muy bajo, sube despacio, en la equivalencia **salta de golpe** (unas décimas de mL) y en la equivalencia el pH es **7** (solo hay NaCl).

**Débil con fuerte** (diap. 35-36), los **tres puntos** del profesor:
1. **Inicio:** solo hay ácido débil → pH con Ka.
2. **Semiequivalencia** (la mitad de la base): mitad HA, mitad A⁻ → tampón → **pH = pKa**.
3. **Equivalencia:** todo el HA es A⁻ → hidrólisis con **Kb = Kw/Ka** → **pH > 7**.
- Después: manda el **exceso de base fuerte**.
- Los volúmenes de cada punto se calculan por **estequiometría** (mmol de ácido = mmol de base).

**Poliprótico** (diap. 37-38), **cinco puntos**: inicio (Ka1) · 1.ª semiequivalencia (pH = pKa1) · 1.ª equivalencia (anfótero: pH = (pKa1 + pKa2)/2) · 2.ª semiequivalencia (pH = pKa2) · 2.ª equivalencia (hidrólisis con Kb = Kw/Ka2).

### Pregunta de teoría de examen · apartado 7

##### T10-7.1 · Segundo parcial, 18 de enero de 2011 (ej. 1e, test) · Base débil valorada con ácido fuerte

[[SOL|Pregunta del examen y respuesta marcada| 4:389-492]]

**Lo que te preguntan:** ¿qué frase es verdadera sobre la valoración de una base débil con un ácido fuerte?

**Respuesta: «en el punto de equivalencia no hay exceso ni de ácido ni de base».**

**Explicado frase a frase.**
1. «Hay más moles de ácido que de base»: **falso**. En la equivalencia hay **los mismos** (es la definición, diap. 33).
2. «El pH es 7»: **falso**. En la equivalencia solo queda el **ácido conjugado** de la base (NH₄⁺), que hidroliza → pH **< 7**. Solo es 7 en fuerte-fuerte.
3. «Al principio el pH baja rápido y luego más lento»: **falso** ⚠️. Baja algo al principio, pero enseguida se forma el tampón B/BH⁺ y el pH baja **despacio**; el bajón grande es en la **equivalencia**.
4. «No hay exceso ni de ácido ni de base»: **verdadero**. Es la definición de punto de equivalencia.

<div class="newpage"></div>
