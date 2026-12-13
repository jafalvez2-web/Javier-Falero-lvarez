<div class="portada" markdown="1">

# Seminario 5 · Grupo A

**Química General · 1.º de Bioquímica · Temas 10 (equilibrio ácido-base) y 11 (equilibrio de solubilidad)**

Los 4 problemas del grupo A resueltos y explicados desde cero: qué pasa en el laboratorio, los detalles del enunciado, el planteamiento en flechas y la resolución paso a paso

</div>

<div class="newpage"></div>

## Antes de empezar

⚠️ **Tengo las diapositivas de los temas 10 y 11, pero no las transcripciones de clase.** Todo lo que uso sale de las diapositivas (te digo cuál: «T10, diap. 25»). Lo que no está en ellas lo marco con ⚠️.

Cada problema va igual que en el Seminario 4:
1. **Enunciado** y **dibujo** de lo que pasa en el laboratorio.
2. **Los detalles del enunciado**: qué significa cada palabra y si cambia las cuentas.
3. **Datos**, **¿Qué pasa?** (explicado despacio) y **las fórmulas**.
4. **Lo que vamos a hacer** y el **planteamiento en flechas**.
5. **Resolución** flecha a flecha (①, ②…), **resultado** y **lo que tienes que llevarte**.

| Problema | Tema | Tipo de ejercicio |
|---|---|---|
| A1 · Formiato de amonio | 10 (+ 8) | pH de una sal de ácido débil y base débil + presión osmótica + preparar un tampón añadiendo HCl |
| A2 · Ácido malónico con NaOH | 10 | curva de valoración de un ácido diprótico: los 5 puntos |
| A3 · Tampón de fosfato | 10 | preparar un tampón de pH y concentración dados con dos sales |
| A4 · Ag⁺ y Ba²⁺ con cromato | 11 | precipitación fraccionada: quién precipita antes y si se separan |

### Las 3 ideas que salen en todo el seminario

- **pKa y pKb del mismo par suman 14** (a 25 °C): pKa + pKb = pKw = 14 (T10, diap. 19). Si te dan pKb(NH₃) = 4,75, el NH₄⁺ tiene pKa = 9,25.
- **Henderson-Hasselbalch** (T10, diap. 25): en una mezcla de un ácido débil y su base conjugada

$$\text{pH} = \text{p}K_a + \log\dfrac{[\text{base conjugada}]}{[\text{ácido}]}$$

  Como las dos están en el mismo vaso (mismo volumen), **puedo poner moles en vez de concentraciones**: el volumen se va.
- **Cuando hay una reacción ácido-base, primero la hago completa (como en el Tema 7: «lo que hay antes → lo que reacciona → lo que queda») y luego miro qué queda en el vaso.** Lo que queda decide qué fórmula de pH uso.

<div class="newpage"></div>

## A1 · Formiato de amonio: pH, presión osmótica y tampón

<div class="enun" markdown="1">
Se parte de una disolución de formiato de amonio 0,050 M. a) Calcula el pH y la presión osmótica a 25 °C. b) ¿Qué volumen de HCl 0,150 o de NaOH 0,150 M hay que añadir a 100 mL de dicha disolución para tener una disolución reguladora de pH 4,0? pKa(HCOOH) = 3,75 y pKb(NH₃) = 4,75.
</div>

[[IMG img/sem5_A1.svg 100%]]

### Los detalles del enunciado

- **«Formiato de amonio»**: es una **sal**, HCOONH₄. «Formiato» es el anión del ácido fórmico (HCOOH → HCOO⁻) y «amonio» es NH₄⁺. En agua se separa del todo en sus dos iones.
- **«0,050 M»**: 0,050 mol de sal por litro. Como cada fórmula da un NH₄⁺ y un HCOO⁻, hay **0,050 M de cada ion**.
- **«pKa(HCOOH) = 3,75»**: el fórmico es un ácido **débil**, así que su base conjugada, HCOO⁻, es una base débil que coge un poco de H⁺ del agua.
- **«pKb(NH₃) = 4,75»**: el NH₃ es una base **débil**, así que su ácido conjugado, NH₄⁺, es un ácido débil que suelta un poco de H⁺. **Ojo: te dan el pKb del NH₃, pero el que está en el vaso es el NH₄⁺**: hay que pasar a pKa (pKa = 14 − 4,75 = 9,25).
- **«Presión osmótica»**: es del Tema 8 (Π = c·R·T). Aquí **sí cambia las cuentas** que sea una sal: se disocia en dos iones. **El profesor pidió no usar la «i» ni «contar partículas»**: escribo la disociación y el equilibrio, saco la concentración de cada especie y la Π sale de **su suma**.
- **«a 25 °C»**: T = 298,15 K para Π, y además es la temperatura a la que Kw = 10⁻¹⁴ (pKa + pKb = 14).
- **«HCl 0,150 o NaOH 0,150 M»**: te dejan elegir. **Uno de los dos no sirve** para llegar a pH 4,0, y parte del ejercicio es saber cuál.
- **«a 100 mL de dicha disolución»**: la cantidad de sal que hay es fija: 100 mL × 0,050 M = 5,00 mmol de cada ion.
- **«disolución reguladora de pH 4,0»**: reguladora = tampón = mezcla de un ácido débil y su base conjugada (T10, diap. 25-26). El pH 4,0 me dice **qué par** tiene que ser: el que tenga el pKa cerca de 4.

**Datos:** sal 0,050 M · pKa(HCOOH) = 3,75 · pKb(NH₃) = 4,75 · 25 °C · 100 mL · HCl o NaOH 0,150 M · pH buscado 4,0. **Me piden:** a) pH y Π; b) qué volumen de HCl o NaOH añadir.

### a) pH y presión osmótica

**¿Qué pasa?** Al disolver la sal tengo dos iones, y **los dos son débiles**:
- El **NH₄⁺** es un ácido débil: le da un H⁺ al agua y **baja** el pH.
- El **HCOO⁻** es una base débil: coge un H⁺ del agua y **sube** el pH.

Es como un tira y afloja: el pH final depende de quién tira más fuerte. Esto es el caso 4 de la hidrólisis: «**sales de ácidos débiles y bases débiles: el pH depende de Ka y de Kb**» (T10, diap. 20).

**Reacciones** NH₄⁺ + H₂O ⇌ NH₃ + H₃O⁺ · HCOO⁻ + H₂O ⇌ HCOOH + OH⁻

**La fórmula:** cuando la sal tiene la misma cantidad de los dos iones, el pH queda justo **a mitad de camino entre los dos pKa**:

$$\text{pH} = \dfrac{\text{p}K_a(\text{HCOOH}) + \text{p}K_a(\text{NH}_4^+)}{2}$$

⚠️ Esta fórmula **no está escrita como tal en la diapositiva 20** (solo dice que «depende de Ka y Kb»). Es la misma que la del anfótero de la diapositiva 38 (pH = (pKa1 + pKa2)/2), y fíjate en algo curioso: **no depende de la concentración**. Te da el 6,5 de la solución.

**Lo que vamos a hacer:** Primero paso el pKb del NH₃ al pKa del NH₄⁺, que es el ácido que tengo en el vaso (①). Con los dos pKa hago la media y tengo el pH (②). Para la presión osmótica escribo la disociación de la sal y saco la concentración de cada ion (③); su suma es la concentración total, y aplico Π = c_total·R·T (④).

[[PLAN
pKb(NH₃) = 4,75 --[① 14 − pKb]--> pKa(NH₄⁺) = 9,25
3,75 y 9,25 --[② media de los dos pKa]--> !pH
HCOONH₄ → NH₄⁺ + HCOO⁻ --[③ cada especie]--> [NH₄⁺] = [HCOO⁻] = 0,050 M
0,100 M --[④ Π = c_total · R · T]--> !Π
]]

**① El pKa del NH₄⁺** (pKa + pKb = 14, T10, diap. 19)

$$\text{p}K_a(\text{NH}_4^+) = 14 - \text{p}K_b(\text{NH}_3) = 14 - 4{,}75 = 9{,}25$$

**② La media de los dos pKa**

$$\text{pH} = \dfrac{3{,}75 + 9{,}25}{2} = \dfrac{13{,}00}{2} = 6{,}50$$

Sale **un poco ácido**: el NH₄⁺ (pKa 9,25 → Ka = 5,6·10⁻¹⁰) tira un poco más que el HCOO⁻ (Kb = 10⁻¹⁰·²⁵ = 5,6·10⁻¹¹). Lo que el NH₄⁺ tira hacia abajo gana a lo que el HCOO⁻ tira hacia arriba.

**③ Cada especie** (la sal se disocia entera; luego cada ion hace su pequeño equilibrio con el agua)

**Reacción** HCOONH₄ → NH₄⁺ + HCOO⁻

**Reacción** NH₄⁺ + H₂O ⇌ NH₃ + H₃O⁺ · HCOO⁻ + H₂O ⇌ HCOOH + OH⁻

$$[\text{NH}_4^+] = [\text{HCOO}^-] = 0{,}050\ \text{M} \qquad c_{total} = 0{,}050 + 0{,}050 = 0{,}100\ \text{M}$$

(Los dos equilibrios están tan poco desplazados (Ka y Kb ≈ 10⁻¹⁰) que el NH₃, el HCOOH, el H₃O⁺ y el OH⁻ que se forman son despreciables: no cambian la suma.)

**④ Presión osmótica**

$$\Pi = c_{total} \cdot R \cdot T = 0{,}100\ \dfrac{\text{mol}}{\text{L}} \cdot 0{,}08206\ \dfrac{\text{atm}\cdot\text{L}}{\text{mol}\cdot\text{K}} \cdot 298{,}15\ \text{K} = 2{,}45\ \text{atm}$$

RESULTADO: **pH = 6,50 · Π = 2,45 atm**

### b) ¿Cuánto HCl (o NaOH) para un tampón de pH 4,0?

**¿Qué pasa?** Un tampón necesita **un ácido débil y su base conjugada a la vez**, en cantidades parecidas. Y funciona bien en el intervalo **pKa ± 1** (T10, diap. 29).

**Ojo: pKa y pH no son lo mismo.** El **pKa** es un número **fijo del ácido** (como su DNI: el del HCOOH es 3,75 siempre). El **pH** es de **la disolución** y cambia según cuánto ácido y cuánta base pongas. Lo que los une es **Henderson**:

$$\text{pH} = \text{p}K_a + \log\dfrac{\text{base}}{\text{ácido}}$$

El pKa es el **punto de partida** y el logaritmo es **cuánto me muevo** de él según la mezcla. Para que siga siendo un tampón (las dos cosas en cantidades parecidas), la relación base/ácido tiene que estar entre 1/10 y 10:

| base / ácido | log | pH del tampón |
|---|---|---|
| 1/10 (10 veces más ácido) | −1 | pKa − 1 |
| 1 (igual de los dos) | 0 | pKa |
| 10 (10 veces más base) | +1 | pKa + 1 |

O sea: **con un par concreto solo puedo fabricar tampones de pH entre pKa − 1 y pKa + 1**. Fuera de eso uno de los dos casi no está y ya no amortigua. Por eso, para saber **qué par** me sirve para un pH de 4,0, miro **en qué ventana cae el 4,0**. Es el paso 1 de la diapositiva 26: «selecciona un ácido débil con un **pKa próximo** al pH deseado». En mi vaso hay dos pares posibles:

| Par | pKa | Funciona entre | ¿Sirve para pH 4,0? |
|---|---|---|---|
| HCOOH / HCOO⁻ | 3,75 | pH 2,75 y 4,75 | **sí** |
| NH₄⁺ / NH₃ | 9,25 | pH 8,25 y 10,25 | no |

Así que necesito el par **HCOOH / HCOO⁻**. El HCOO⁻ ya lo tengo; me falta **HCOOH**. ¿Cómo lo fabrico? **Dándole H⁺ al HCOO⁻**, o sea, **añadiendo un ácido fuerte**: el HCl. Es justo lo que dice la diapositiva 27 del Tema 10: «partir de una disolución de **sal de ácido débil** y **añadir un ácido fuerte (HCl)**».

**¿Por qué no NaOH?** El NaOH le quitaría H⁺ al NH₄⁺ y fabricaría NH₃: tendría el par NH₄⁺/NH₃, que tampona a pH ≈ 9,25, muy lejos de 4,0. **El NaOH no sirve.**

**Reacción** HCOO⁻ + H⁺ → HCOOH

Esta reacción es **completa**: el H⁺ del HCl es fuerte y se lo come el HCOO⁻ entero. Cada mmol de HCl convierte **1 mmol de HCOO⁻ en 1 mmol de HCOOH**. El NH₄⁺ no hace nada (ya es ácido, no coge más H⁺): es un espectador.

**«Pero si me dan la concentración del HCl (0,150 M), ya sé la [H⁺], ¿no?»** No, por tres motivos:
- **0,150 M es lo que hay en el frasco de HCl, no en el vaso.** Si calculas −log 0,150 = 0,82, ese es el pH **del frasco**.
- **Los H⁺ no se quedan sueltos en el vaso.** En cuanto caen, el HCOO⁻ los atrapa (la reacción de arriba es completa) y se convierten en HCOOH. El HCOO⁻ funciona como una **esponja** de H⁺. Lo que decide el pH final no son los H⁺ que echo, sino **cuánto HCOOH y cuánto HCOO⁻ quedan** → Henderson. Al final la [H₃O⁺] del vaso es 10⁻⁴ = 0,0001 M, muchísimo menos que 0,150 M.
- **No sé cuánto HCl echo**: precisamente es lo que me preguntan. El 0,150 M solo sirve **al final** (paso ⑤) para pasar los mmol de HCl a mL.

**Lo que vamos a hacer:** Saco los mmol de HCOO⁻ que hay en los 100 mL (①). Llamo x a los mmol de HCl que añado y escribo la tabla «antes → reacciona → queda» (②). Con Henderson saco qué relación base/ácido necesito para pH 4,0 (③). Igualo esa relación a lo que queda de la tabla y despejo x (④). Por último paso los mmol de HCl a mL (⑤).

[[PLAN
100 mL × 0,050 M --[① mmol]--> 5,00 mmol de HCOO⁻
x = mmol de HCl --[② antes / reacciona / queda]--> HCOO⁻: 5,00 − x · HCOOH: x
pH 4,0 --[③ Henderson]--> base / ácido = 1,778
(5,00 − x) / x = 1,778 --[④ despejo x]--> x = 1,80 mmol de HCl
1,80 mmol --[⑤ ÷ 0,150 M]--> !mL de HCl
]]

**① mmol de HCOO⁻ que hay**

$$n(\text{HCOO}^-) = 100\ \text{mL} \cdot 0{,}050\ \dfrac{\text{mmol}}{\text{mL}} = 5{,}00\ \text{mmol}$$

**② Tabla de la reacción** (x = mmol de HCl que añado)

| | HCOO⁻ | + H⁺ | → HCOOH |
|---|---|---|---|
| antes | 5,00 | x | 0 |
| reacciona | − x | − x | + x |
| queda | **5,00 − x** | 0 | **x** |

**③ Henderson: ¿qué relación necesito?**

$$4{,}0 = 3{,}75 + \log\dfrac{n(\text{HCOO}^-)}{n(\text{HCOOH})}$$

Paso el 3,75 al otro lado:

$$\log\dfrac{n(\text{HCOO}^-)}{n(\text{HCOOH})} = 4{,}0 - 3{,}75 = 0{,}25$$

Quito el logaritmo (10 elevado a cada lado):

$$\dfrac{n(\text{HCOO}^-)}{n(\text{HCOOH})} = 10^{0{,}25} = 1{,}778$$

Tiene sentido: el pH (4,0) está **por encima** del pKa (3,75), así que tiene que haber **más base que ácido**.

**④ Igualo con lo que queda en la tabla**

$$\dfrac{5{,}00 - x}{x} = 1{,}778$$

Paso la x multiplicando:

$$5{,}00 - x = 1{,}778\,x$$

Junto las x:

$$5{,}00 = 2{,}778\,x \qquad\Rightarrow\qquad x = \dfrac{5{,}00}{2{,}778} = 1{,}80\ \text{mmol de HCl}$$

Queda: 1,80 mmol de HCOOH y 5,00 − 1,80 = 3,20 mmol de HCOO⁻ (3,20/1,80 = 1,78 ✓).

**⑤ A mililitros de HCl**

$$V = \dfrac{1{,}80\ \text{mmol}}{0{,}150\ \text{mmol/mL}} = 12{,}0\ \text{mL de HCl}$$

RESULTADO: **hay que añadir 12,0 mL de HCl 0,150 M** (el NaOH no sirve)

**Lo que tienes que llevarte:**
- **Sal de ácido débil + base débil:** los dos iones hidrolizan y se compensan. Con la misma cantidad de los dos, pH = media de los dos pKa.
- **Te dan pKb pero en el vaso está el ácido conjugado → pKa = 14 − pKb.**
- **Presión osmótica de una sal → sin «i»:** escribe la disociación, saca la concentración de cada ion y súmalas (aquí 0,050 + 0,050 = 0,100 M).
- **Preparar un tampón añadiendo ácido o base fuerte:** elige el par con el pKa cerca del pH que quieres; el reactivo fuerte **fabrica** la parte que te falta con una reacción completa. Tabla «antes/reacciona/queda» + Henderson con **moles** (el volumen se va).

<div class="newpage"></div>

## A2 · Curva de valoración del ácido malónico con NaOH

<div class="enun" markdown="1">
Se quiere obtener la curva de valoración de 100,0 mL de una disolución de ácido malónico 0,250 M (HOOC-CH₂-COOH, pKa₁ = 2,83; pKa₂ = 5,69) con NaOH 1,00 M. Calcula los valores de pH y volumen necesarios para los puntos más significativos de dicha curva. Supón volúmenes aditivos.
</div>

[[IMG img/sem5_A2.svg 100%]]

### Los detalles del enunciado

- **«Ácido malónico, HOOC-CH₂-COOH»**: tiene **dos grupos –COOH**, o sea, **dos H⁺ que puede soltar**. Es un ácido **diprótico** (poliprótico, T10, diap. 38). Lo llamo **H₂A** para abreviar.
- **«pKa₁ = 2,83; pKa₂ = 5,69»**: el primer H⁺ sale más fácil (pKa más pequeño) que el segundo. Como los dos pKa están bastante separados, **los H⁺ salen de uno en uno**: primero todos los primeros, luego todos los segundos.
- **«100,0 mL … 0,250 M»**: 100,0 × 0,250 = **25,0 mmol** de ácido.
- **«NaOH 1,00 M»**: base fuerte; cada mL lleva 1,00 mmol de OH⁻, y cada OH⁻ arranca un H⁺.
- **«Puntos más significativos»**: son los 5 de la diapositiva 38 del Tema 10: inicio, 1.ª semiequivalencia, 1.ª equivalencia, 2.ª semiequivalencia, 2.ª equivalencia.
- **«Supón volúmenes aditivos»**: el volumen total es 100 mL + los mL de NaOH. **Solo cambia las cuentas en el punto 5** (que es el único donde necesito una concentración; en los demás uso fórmulas sin volumen).

**Datos:** 100,0 mL · H₂A 0,250 M · pKa₁ = 2,83 · pKa₂ = 5,69 · NaOH 1,00 M. **Me piden:** volumen de NaOH y pH en los 5 puntos.

**¿Qué pasa?** Pongo el ácido en el erlenmeyer y voy añadiendo NaOH con la bureta. Cada OH⁻ le quita un H⁺ al ácido. Como los H⁺ salen de uno en uno, son **dos valoraciones seguidas**:

**Reacciones** H₂A + OH⁻ → HA⁻ + H₂O · HA⁻ + OH⁻ → A²⁻ + H₂O

- Para quitar el **primer** H⁺ a los 25,0 mmol necesito 25,0 mmol de OH⁻ = **25,0 mL** (1.ª equivalencia).
- Para quitar el **segundo**, otros 25,0 mL: **50,0 mL** en total (2.ª equivalencia).
- Las **semiequivalencias** están a la mitad de cada tramo: **12,5 mL** y **37,5 mL**.

### Qué hay en el vaso en cada punto y qué fórmula toca (T10, diap. 38)

| Punto | mL NaOH | Qué hay en el vaso | Fórmula del pH |
|---|---|---|---|
| 1 · inicio | 0 | solo H₂A (ácido débil) | ácido débil con Ka₁ |
| 2 · 1.ª semieq. | 12,5 | mitad H₂A, mitad HA⁻ (tampón) | pH = pKa₁ |
| 3 · 1.ª eq. | 25,0 | solo HA⁻ (sal ácida, anfótero) | pH = (pKa₁ + pKa₂)/2 |
| 4 · 2.ª semieq. | 37,5 | mitad HA⁻, mitad A²⁻ (tampón) | pH = pKa₂ |
| 5 · 2.ª eq. | 50,0 | solo A²⁻ (base débil) | hidrólisis con Kb = Kw/Ka₂ |

**Lo que vamos a hacer:** Saco los mmol de ácido y con ellos los volúmenes de las dos equivalencias y las dos semiequivalencias (①). Luego voy punto por punto: en el 1 tengo un ácido débil y uso Ka₁ con la x (②); en el 2 y el 4 hay mitad y mitad, así que Henderson da pH = pKa (③); en el 3 tengo el anfótero y hago la media de los pKa (④); y en el 5 tengo la base A²⁻: saco su concentración con el volumen total, su Kb y el pOH (⑤).

[[PLAN
100,0 mL × 0,250 M --[① mmol de ácido]--> 25,0 mmol: eq. 25,0 y 50,0 mL · semieq. 12,5 y 37,5 mL
punto 1: H₂A 0,250 M --[② ácido débil, Ka₁, x]--> !pH₁
puntos 2 y 4: mitad y mitad --[③ Henderson con log 1 = 0]--> !pH = pKa₁ y pH = pKa₂
punto 3: solo HA⁻ --[④ media de pKa₁ y pKa₂]--> !pH₃
punto 5: 25,0 mmol A²⁻ en 150 mL --[⑤ Kb = Kw/Ka₂ → [OH⁻] → pOH]--> !pH₅
]]

**① Los volúmenes de los puntos**

$$n(\text{H}_2\text{A}) = 100{,}0\ \text{mL} \cdot 0{,}250\ \text{M} = 25{,}0\ \text{mmol}$$

$$V_{\text{eq},1} = \dfrac{25{,}0\ \text{mmol}}{1{,}00\ \text{mmol/mL}} = 25{,}0\ \text{mL} \qquad V_{\text{eq},2} = 2 \cdot 25{,}0 = 50{,}0\ \text{mL}$$

$$V_{\text{semi},1} = \dfrac{25{,}0}{2} = 12{,}5\ \text{mL} \qquad V_{\text{semi},2} = 25{,}0 + 12{,}5 = 37{,}5\ \text{mL}$$

**② Punto 1 (0 mL): solo ácido malónico.** Es un ácido débil; el segundo H⁺ casi no sale (Ka₂ es mucho más pequeña), así que solo cuenta Ka₁ (T10, diap. 38, «1) inicio»).

**Reacción** H₂A + H₂O ⇌ HA⁻ + H₃O⁺

$$K_{a1} = 10^{-2{,}83} = 1{,}48 \cdot 10^{-3}$$

Lo que se disocia lo llamo x: queda 0,250 − x de H₂A y salen x de HA⁻ y x de H₃O⁺:

$$K_{a1} = \dfrac{x \cdot x}{0{,}250 - x}$$

Aproximo 0,250 − x ≈ 0,250 (el ácido es débil):

$$x^2 = 1{,}48 \cdot 10^{-3} \cdot 0{,}250 = 3{,}70 \cdot 10^{-4} \qquad x = \sqrt{3{,}70\cdot 10^{-4}} = 0{,}0192\ \text{M}$$

$$\text{pH}_1 = -\log(0{,}0192) = 1{,}72$$

⚠️ **Ojo:** x = 0,0192 es un 7,7 % de 0,250, más del 5 %, así que la aproximación va justita. Sin aproximar (ecuación de 2.º grado: x² + 1,48·10⁻³ x − 3,70·10⁻⁴ = 0) sale x = 0,0185 M y **pH = 1,73**. El profesor da 1,72, el de la aproximación: cualquiera de los dos vale si explicas lo que haces.

**③ Puntos 2 y 4 (12,5 y 37,5 mL): mitad y mitad → pH = pKa.** En la semiequivalencia he gastado la mitad del ácido de ese tramo, así que hay la misma cantidad de ácido que de base conjugada. Con Henderson:

$$\text{pH} = \text{p}K_a + \log\dfrac{12{,}5}{12{,}5} = \text{p}K_a + \log 1 = \text{p}K_a + 0$$

$$\text{pH}_2 = \text{p}K_{a1} = 2{,}83 \qquad\qquad \text{pH}_4 = \text{p}K_{a2} = 5{,}69$$

Son las zonas planas de la curva: ahí la mezcla es un tampón y el pH cambia poco.

### El punto 4 entero, paso a paso (37,5 mL de NaOH)

**③a · ¿Cuánto OH⁻ he echado?**

$$n(\text{OH}^-) = 37{,}5\ \text{mL} \cdot 1{,}00\ \dfrac{\text{mmol}}{\text{mL}} = 37{,}5\ \text{mmol}$$

**③b · Los primeros 25,0 mmol de OH⁻ le quitan el primer H⁺ a todo el ácido**

**Reacción** H₂A + OH⁻ → HA⁻ + H₂O

| | H₂A | + OH⁻ | → HA⁻ |
|---|---|---|---|
| antes | 25,0 | 37,5 | 0 |
| reacciona | − 25,0 | − 25,0 | + 25,0 |
| queda | 0 | **12,5** | **25,0** |

Se acaba el H₂A y me sobran 12,5 mmol de OH⁻.

**③c · Los 12,5 mmol de OH⁻ que sobran le quitan el segundo H⁺ a una parte del HA⁻**

**Reacción** HA⁻ + OH⁻ → A²⁻ + H₂O

| | HA⁻ | + OH⁻ | → A²⁻ |
|---|---|---|---|
| antes | 25,0 | 12,5 | 0 |
| reacciona | − 12,5 | − 12,5 | + 12,5 |
| queda | **12,5** | 0 | **12,5** |

**③d · ¿Qué hay en el vaso?** 12,5 mmol de HA⁻ y 12,5 mmol de A²⁻: un ácido débil y su base conjugada, **mitad y mitad** = un tampón.

**③e · ¿Qué pKa uso? El del par que tengo.** El par es HA⁻ / A²⁻, y la reacción que los une es la del **segundo** H⁺:

**Reacción** HA⁻ + H₂O ⇌ A²⁻ + H₃O⁺ (su constante es Ka₂)

Así que uso **pKa₂ = 5,69** (no el pKa₁, que es del par H₂A / HA⁻, y aquí ya no queda H₂A).

**③f · Henderson** (T10, diap. 25), con la base (A²⁻) arriba y el ácido (HA⁻) abajo:

$$\text{pH}_4 = \text{p}K_{a2} + \log\dfrac{[\text{A}^{2-}]}{[\text{HA}^-]}$$

Las dos están en el mismo vaso de 100,0 + 37,5 = 137,5 mL:

$$[\text{A}^{2-}] = \dfrac{12{,}5}{137{,}5} = 0{,}0909\ \text{M} \qquad [\text{HA}^-] = \dfrac{12{,}5}{137{,}5} = 0{,}0909\ \text{M}$$

$$\text{pH}_4 = 5{,}69 + \log\dfrac{0{,}0909}{0{,}0909} = 5{,}69 + \log 1 = 5{,}69 + 0 = 5{,}69$$

Fíjate en que el 137,5 está arriba y abajo y se va: por eso se pueden poner directamente los mmol (12,5/12,5).


**④ Punto 3 (25,0 mL): solo HA⁻, el anfótero.** El HA⁻ puede **soltar** su otro H⁺ (es ácido, Ka₂) o **coger** uno de vuelta (es base). Es la «sal ácida» de la diapositiva 38:

$$\text{pH}_3 = \dfrac{\text{p}K_{a1} + \text{p}K_{a2}}{2} = \dfrac{2{,}83 + 5{,}69}{2} = 4{,}26$$

**⑤ Punto 5 (50,0 mL): solo A²⁻, una base débil** (T10, diap. 38, «5) hidrólisis»).

**⑤a · ¿Cuánto OH⁻ he echado?**

$$n(\text{OH}^-) = 50{,}0\ \text{mL} \cdot 1{,}00\ \dfrac{\text{mmol}}{\text{mL}} = 50{,}0\ \text{mmol}$$

**⑤b · Los primeros 25,0 mmol quitan el primer H⁺**

**Reacción** H₂A + OH⁻ → HA⁻ + H₂O

| | H₂A | + OH⁻ | → HA⁻ |
|---|---|---|---|
| antes | 25,0 | 50,0 | 0 |
| reacciona | − 25,0 | − 25,0 | + 25,0 |
| queda | 0 | **25,0** | **25,0** |

**⑤c · Los otros 25,0 mmol quitan el segundo H⁺ a todo el HA⁻**

**Reacción** HA⁻ + OH⁻ → A²⁻ + H₂O

| | HA⁻ | + OH⁻ | → A²⁻ |
|---|---|---|---|
| antes | 25,0 | 25,0 | 0 |
| reacciona | − 25,0 | − 25,0 | + 25,0 |
| queda | 0 | 0 | **25,0** |

**⑤d · ¿Qué hay en el vaso?** Solo 25,0 mmol de A²⁻ (y Na⁺, que es espectador). No queda nada de ácido ni sobra OH⁻. Ya **no es un tampón** (no hay pareja): es una **base débil sola**, y para eso Henderson no sirve. El A²⁻ le quita un H⁺ al agua y suelta OH⁻ (hidrólisis):

**Reacción** A²⁻ + H₂O ⇌ HA⁻ + OH⁻

**⑤e · Concentración del A²⁻** (aquí sí hace falta el volumen; volúmenes aditivos: 100,0 + 50,0 = 150,0 mL)

$$[\text{A}^{2-}] = \dfrac{25{,}0\ \text{mmol}}{150{,}0\ \text{mL}} = 0{,}1667\ \text{M}$$

**⑤f · Su Kb.** El A²⁻ es la base conjugada del HA⁻, y ese par va con **Ka₂** (pKa + pKb = 14, T10, diap. 19):

$$\text{p}K_b = 14 - \text{p}K_{a2} = 14 - 5{,}69 = 8{,}31 \qquad K_b = \dfrac{K_w}{K_{a2}} = 10^{-8{,}31} = 4{,}90 \cdot 10^{-9}$$

**⑤g · Tabla del equilibrio** (lo que coge el A²⁻ del agua lo llamo x)

| | A²⁻ | ⇌ HA⁻ | + OH⁻ |
|---|---|---|---|
| inicio | 0,1667 | 0 | 0 |
| cambio | − x | + x | + x |
| equilibrio | 0,1667 − x | x | **x** |

**⑤h · La expresión de Kb**

$$K_b = \dfrac{[\text{HA}^-]\,[\text{OH}^-]}{[\text{A}^{2-}]} = \dfrac{x \cdot x}{0{,}1667 - x}$$

**⑤i · Aproximo** (Kb es muy pequeña, así que x es diminuta: 0,1667 − x ≈ 0,1667)

$$4{,}90\cdot 10^{-9} = \dfrac{x^2}{0{,}1667} \qquad x^2 = 4{,}90\cdot 10^{-9} \cdot 0{,}1667 = 8{,}17 \cdot 10^{-10}$$

$$x = [\text{OH}^-] = \sqrt{8{,}17\cdot 10^{-10}} = 2{,}86 \cdot 10^{-5}\ \text{M}$$

(Comprobación: 2,86·10⁻⁵ / 0,1667 = 0,02 %, mucho menos del 5 % ✓)

**⑤j · pOH y pH** (lo que sale es OH⁻, así que primero el pOH)

$$\text{pOH} = -\log(2{,}86\cdot 10^{-5}) = 4{,}54 \qquad \text{pH}_5 = 14 - 4{,}54 = 9{,}46$$

Sale **básico** aunque haya echado «justo» la base necesaria: en la equivalencia de un ácido débil el pH es mayor que 7, porque lo que queda (A²⁻) es una base.

RESULTADO: **0 mL → pH 1,72 · 12,5 mL → 2,83 · 25,0 mL → 4,26 · 37,5 mL → 5,69 · 50,0 mL → 9,46**

**Lo que tienes que llevarte:**
- **Ácido diprótico = dos valoraciones seguidas.** Cada equivalencia gasta los mismos mL de base.
- **Los 5 puntos de la diap. 38 y su receta:** ácido débil (Ka₁) → pKa₁ → media de los pKa → pKa₂ → base débil (Kb = Kw/Ka₂).
- **Semiequivalencia = pH igual al pKa**, sin cuentas.
- **Solo en el último punto necesitas el volumen total** (volúmenes aditivos).

<div class="newpage"></div>

## A3 · Preparar un tampón de fosfato de pH 7,00

<div class="enun" markdown="1">
Se necesita preparar 500 mL de una disolución reguladora de concentración total 0,90 M y de pH 7,00 a partir de KH₂PO₄ 1,5 M y K₃PO₄ sólido. ¿Qué volumen y qué masa de cada sustancia se debe tomar? pKa(H₃PO₄) = 2,12 (pKa₁); 7,21 (pKa₂); 12,67 (pKa₃).
</div>

[[IMG img/sem5_A3.svg 100%]]

### Los detalles del enunciado

- **«500 mL»**: es el volumen final del matraz aforado. Lo que mido y peso lo meto en el matraz y enraso con agua.
- **«Concentración total 0,90 M»**: es la suma de **todas las formas del fosfato** que haya (H₂PO₄⁻ + HPO₄²⁻). En 0,500 L: 0,450 mol de fosfato en total. **Esto es la segunda ecuación del problema.**
- **«pH 7,00»**: me dice qué par tengo que tener al final: el que tiene el pKa cerca de 7, o sea, **pKa₂ = 7,21**, que es el par **H₂PO₄⁻ / HPO₄²⁻** (T10, diap. 26: se elige el par con el pKa próximo al pH).
- **«KH₂PO₄ 1,5 M»**: me lo dan **disuelto**, así que me preguntan **un volumen** (mL de esa disolución). Aporta H₂PO₄⁻ (el K⁺ es espectador).
- **«K₃PO₄ sólido»**: me lo dan **sólido**, así que me preguntan **una masa** (g). Aporta PO₄³⁻, que es una base bastante fuerte (pKa₃ = 12,67).
- **«pKa₁ = 2,12 y pKa₃ = 12,67»**: **no se usan en las cuentas**. Sirven para darte cuenta de que el par bueno es el del pKa₂.
- **Fíjate que ninguno de los dos reactivos es el HPO₄²⁻** que necesito. Lo tengo que **fabricar** mezclándolos.

**Datos:** 500 mL · 0,90 M total · pH 7,00 · KH₂PO₄ 1,5 M · K₃PO₄ sólido (M = 212,27 g/mol) · pKa₂ = 7,21. **Me piden:** mL de KH₂PO₄ y g de K₃PO₄.

**¿Qué pasa?** Tengo H₂PO₄⁻ (ácido del par) y PO₄³⁻ (que es demasiado básico). Cuando los junto, el PO₄³⁻ le quita un H⁺ al H₂PO₄⁻ y **los dos se convierten en HPO₄²⁻**:

**Reacción** PO₄³⁻ + H₂PO₄⁻ → 2 HPO₄²⁻

Es como si el H₂PO₄⁻ tuviera 2 H y el PO₄³⁻ ninguno: se reparten y cada uno queda con 1 H (HPO₄²⁻). La reacción es completa (el PO₄³⁻ es mucho más base que el HPO₄²⁻). Pongo **de sobra** H₂PO₄⁻, así que todo el PO₄³⁻ desaparece y queda la mezcla **H₂PO₄⁻ / HPO₄²⁻** = el tampón que quiero.

Las cuentas tienen dos partes: primero **qué tiene que haber al final** (Henderson + total), y después **qué tengo que poner al principio** para que salga eso (la reacción al revés).

**Lo que vamos a hacer:** Saco los moles totales de fosfato (①). Con Henderson saco la relación HPO₄²⁻/H₂PO₄⁻ que da pH 7,00 (②). Con la relación y el total tengo dos ecuaciones y saco los moles de cada uno al final (③). Luego miro la reacción: cada mol de K₃PO₄ fabrica 2 de HPO₄²⁻, así que el K₃PO₄ es la mitad del HPO₄²⁻ (④), y lo paso a gramos (⑤). El KH₂PO₄ que pongo es el que queda más el que se gastó (⑥), y lo paso a mL (⑦).

[[PLAN
0,90 M × 0,500 L --[① mol]--> 0,450 mol de fosfato en total
pH 7,00 --[② Henderson con pKa₂]--> HPO₄²⁻ / H₂PO₄⁻ = 0,617
relación + total --[③ x = mol de H₂PO₄⁻]--> 0,278 mol H₂PO₄⁻ · 0,172 mol HPO₄²⁻
0,172 mol HPO₄²⁻ --[④ ÷ 2 (reacción)]--> 0,0858 mol K₃PO₄ --[⑤ × 212,27]--> !g de K₃PO₄
0,278 + 0,0858 --[⑥ KH₂PO₄ que pongo]--> 0,364 mol --[⑦ ÷ 1,5 M]--> !mL de KH₂PO₄
]]

**① Fosfato total**

$$n_{\text{total}} = 0{,}90\ \dfrac{\text{mol}}{\text{L}} \cdot 0{,}500\ \text{L} = 0{,}450\ \text{mol}$$

**② Henderson con el pKa₂** (la base es HPO₄²⁻, el ácido es H₂PO₄⁻)

$$7{,}00 = 7{,}21 + \log\dfrac{n(\text{HPO}_4^{2-})}{n(\text{H}_2\text{PO}_4^-)}$$

$$\log\dfrac{n(\text{HPO}_4^{2-})}{n(\text{H}_2\text{PO}_4^-)} = 7{,}00 - 7{,}21 = -0{,}21 \qquad\Rightarrow\qquad \dfrac{n(\text{HPO}_4^{2-})}{n(\text{H}_2\text{PO}_4^-)} = 10^{-0{,}21} = 0{,}617$$

Tiene sentido: pH 7,00 está **por debajo** del pKa (7,21), así que hay **más ácido que base**.

**③a · Lo que no sé lo llamo x**

$$n(\text{H}_2\text{PO}_4^-) = x \qquad n(\text{HPO}_4^{2-}) = 0{,}617\,x$$

**③b · Los dos suman el total**

$$x + 0{,}617\,x = 0{,}450 \qquad 1{,}617\,x = 0{,}450 \qquad x = 0{,}2784\ \text{mol}$$

$$n(\text{H}_2\text{PO}_4^-)_{\text{final}} = 0{,}2784\ \text{mol} \qquad n(\text{HPO}_4^{2-})_{\text{final}} = 0{,}450 - 0{,}2784 = 0{,}1716\ \text{mol}$$

**④ ¿Cuánto K₃PO₄ hace falta?** Tabla de la reacción (y = mol de K₃PO₄, z = mol de KH₂PO₄ que pongo):

| | PO₄³⁻ | + H₂PO₄⁻ | → 2 HPO₄²⁻ |
|---|---|---|---|
| antes | y | z | 0 |
| reacciona | − y | − y | + 2y |
| queda | 0 | **z − y** | **2y** |

Todo el HPO₄²⁻ sale de la reacción, y sale **el doble** que el PO₄³⁻ que puse:

$$2y = 0{,}1716 \qquad\Rightarrow\qquad y = n(\text{K}_3\text{PO}_4) = 0{,}0858\ \text{mol}$$

**⑤ A gramos** (M(K₃PO₄) = 3·39,10 + 30,97 + 4·16,00 = 212,27 g/mol)

$$m = 0{,}0858\ \text{mol} \cdot 212{,}27\ \dfrac{\text{g}}{\text{mol}} = 18{,}2\ \text{g de K}_3\text{PO}_4$$

**⑥ ¿Cuánto KH₂PO₄ pongo?** Lo que queda (z − y) tiene que ser 0,2784:

$$z - 0{,}0858 = 0{,}2784 \qquad\Rightarrow\qquad z = 0{,}3642\ \text{mol de KH}_2\text{PO}_4$$

**Comprobación:** el fósforo ni se crea ni se destruye: 0,0858 + 0,3642 = 0,450 mol ✓ (es el total del ①).

**⑦ A mililitros**

$$V = \dfrac{0{,}3642\ \text{mol}}{1{,}5\ \text{mol/L}} = 0{,}243\ \text{L} = 243\ \text{mL}$$

**Cómo se hace en el laboratorio:** peso 18,2 g de K₃PO₄, mido 243 mL de KH₂PO₄ 1,5 M, lo meto todo en un matraz aforado de 500 mL, disuelvo y enraso.

RESULTADO: **18,2 g de K₃PO₄ y 243 mL de KH₂PO₄ 1,5 M** (el profesor redondea: 18 g y 240 mL)

**Lo que tienes que llevarte:**
- **El pH elige el par** (el pKa más cercano). Los otros pKa son de adorno.
- **Concentración total = suma de las formas del par** → segunda ecuación, junto con Henderson.
- **Si ninguno de tus reactivos es exactamente el par, mira qué reacción ocurre al mezclarlos** (aquí PO₄³⁻ + H₂PO₄⁻ → 2 HPO₄²⁻) y haz la tabla al revés: de lo que quieres al final a lo que tienes que poner.
- **Disolución → te preguntan volumen; sólido → te preguntan masa.**

<div class="newpage"></div>

## A4 · Precipitación fraccionada: Ag⁺ y Ba²⁺ con cromato

<div class="enun" markdown="1">
Una disolución contiene iones Ag⁺ (0,05 M) y iones Ba²⁺ (0,05 M). Se añade K₂CrO₄ gradualmente para precipitar los cromatos correspondientes. Calcula las concentraciones de CrO₄²⁻ a las que precipitarán y si se podrán separar cuantitativamente los dos iones. Kps(Ag₂CrO₄) = 1,1·10⁻¹²; Kps(BaCrO₄) = 1,2·10⁻¹⁰.
</div>

[[IMG img/sem5_A4.svg 100%]]

### Los detalles del enunciado

- **«Ag⁺ (0,05 M) y Ba²⁺ (0,05 M)»**: los dos iones están **en el mismo vaso**, a la vez.
- **«Se añade K₂CrO₄ gradualmente»**: gota a gota, con la bureta. La [CrO₄²⁻] **va subiendo poco a poco** desde cero. El K⁺ es espectador. Esto es la **precipitación fraccionada** (T11, diap. 10): el que necesite menos CrO₄²⁻ precipita primero.
- **«Las concentraciones de CrO₄²⁻ a las que precipitarán»**: la [CrO₄²⁻] justa en la que **empieza** a salir el sólido de cada uno, o sea, cuando **Qps = Kps** (T11, diap. 10: si Qps > Kps, precipita).
- **«Separar cuantitativamente»**: según la diapositiva 10 del Tema 11, una precipitación es **completa** si precipita el **99,9 % o más** (queda disuelto **menos del 0,1 %**). Separar cuantitativamente = que el primero haya precipitado al 99,9 % **antes** de que empiece el segundo.
- **«Ag₂CrO₄»**: ¡ojo con el **2**! Lleva **dos Ag⁺** por cada CrO₄²⁻, así que en el Kps la [Ag⁺] va **al cuadrado**. **Esto cambia las cuentas.**
- **«BaCrO₄»**: 1 a 1, sin cuadrados.
- **Los dos Kps no se pueden comparar directamente** para saber quién precipita antes, porque las fórmulas son distintas (2:1 y 1:1). Hay que hacer la cuenta.
- ⚠️ No dice nada del volumen que añades, así que **desprecio la dilución** (es lo normal en estos problemas).

**Datos:** [Ag⁺] = [Ba²⁺] = 0,05 M · Kps(Ag₂CrO₄) = 1,1·10⁻¹² · Kps(BaCrO₄) = 1,2·10⁻¹⁰. **Me piden:** la [CrO₄²⁻] a la que empieza cada precipitado y si se pueden separar.

**¿Qué pasa?** Es como llenar dos cubos con un grifo: según voy echando CrO₄²⁻, el primero que «se llena» (Qps llega a Kps) es el que empieza a precipitar. Mientras precipita, va sacando Ag⁺ de la disolución y la [Ag⁺] baja. Cuando el CrO₄²⁻ llegue a lo que necesita el Ba²⁺, empieza el segundo. La pregunta es: **¿cuánto Ag⁺ queda disuelto en ese momento?** Si queda menos del 0,1 %, los he separado.

**Reacciones** Ag₂CrO₄ (s) ⇌ 2 Ag⁺ + CrO₄²⁻ · BaCrO₄ (s) ⇌ Ba²⁺ + CrO₄²⁻

$$K_{ps}(\text{Ag}_2\text{CrO}_4) = [\text{Ag}^+]^2\,[\text{CrO}_4^{2-}] \qquad K_{ps}(\text{BaCrO}_4) = [\text{Ba}^{2+}]\,[\text{CrO}_4^{2-}]$$

**Lo que vamos a hacer:** Con el Kps de cada uno y su ion a 0,05 M, despejo la [CrO₄²⁻] a la que empieza a precipitar (① para la plata, ② para el bario). El que necesite menos precipita primero. Luego, en el momento en que empieza el BaCrO₄, meto esa [CrO₄²⁻] en el Kps de la plata y saco la [Ag⁺] que queda disuelta (③). La comparo con la inicial en tanto por ciento y veo si es menos del 0,1 % (④).

[[PLAN
Kps(Ag₂CrO₄) y [Ag⁺] = 0,05 --[① despejo CrO₄²⁻]--> !4,4·10⁻¹⁰ M
Kps(BaCrO₄) y [Ba²⁺] = 0,05 --[② despejo CrO₄²⁻]--> !2,4·10⁻⁹ M → precipita 1.º la plata
[CrO₄²⁻] = 2,4·10⁻⁹ --[③ Kps de la plata]--> [Ag⁺] que queda
[Ag⁺] que queda / 0,05 --[④ % que queda ¿< 0,1 %?]--> !¿se separan?
]]

**① ¿Cuándo empieza el Ag₂CrO₄?** (Qps = Kps, con [Ag⁺] = 0,05 M)

$$[\text{CrO}_4^{2-}] = \dfrac{K_{ps}}{[\text{Ag}^+]^2} = \dfrac{1{,}1\cdot 10^{-12}}{(0{,}05)^2} = \dfrac{1{,}1\cdot 10^{-12}}{2{,}5\cdot 10^{-3}} = 4{,}4 \cdot 10^{-10}\ \text{M}$$

**② ¿Cuándo empieza el BaCrO₄?** (con [Ba²⁺] = 0,05 M)

$$[\text{CrO}_4^{2-}] = \dfrac{K_{ps}}{[\text{Ba}^{2+}]} = \dfrac{1{,}2\cdot 10^{-10}}{0{,}05} = 2{,}4 \cdot 10^{-9}\ \text{M}$$

4,4·10⁻¹⁰ < 2,4·10⁻⁹ → **precipita primero el Ag₂CrO₄** (rojo), aunque su Kps no sea mucho más pequeño en proporción: el cuadrado de 0,05 ayuda mucho.

⚠️ En la solución de la foto parece poner «2,1·10⁻⁹», pero con los datos sale **2,4·10⁻⁹** (1,2·10⁻¹⁰ / 0,05). Seguramente es un 4 mal leído en la foto o una errata.

**③ ¿Cuánta plata queda cuando empieza el bario?** En ese momento [CrO₄²⁻] = 2,4·10⁻⁹ M y la disolución sigue saturada de Ag₂CrO₄:

$$[\text{Ag}^+]^2 = \dfrac{K_{ps}}{[\text{CrO}_4^{2-}]} = \dfrac{1{,}1\cdot 10^{-12}}{2{,}4\cdot 10^{-9}} = 4{,}58\cdot 10^{-4}$$

$$[\text{Ag}^+] = \sqrt{4{,}58\cdot 10^{-4}} = 0{,}0214\ \text{M}$$

**④ ¿Qué porcentaje queda?**

$$\%\ \text{que queda} = \dfrac{0{,}0214}{0{,}05} \cdot 100 = 42{,}8\ \%$$

Para separar cuantitativamente tendría que quedar **menos del 0,1 %** (T11, diap. 10). Queda un **42,8 %**: cuando empieza a precipitar el BaCrO₄, casi la mitad de la plata sigue disuelta. Los dos precipitados saldrían mezclados.

RESULTADO: **Ag₂CrO₄ empieza a 4,4·10⁻¹⁰ M de CrO₄²⁻ · BaCrO₄ a 2,4·10⁻⁹ M · queda un 42,8 % de Ag⁺ → NO se pueden separar cuantitativamente**

**Lo que tienes que llevarte:**
- **Empieza a precipitar cuando Qps = Kps** → despejas el ion que añades.
- **Mira la fórmula del sólido:** si lleva un 2 (Ag₂CrO₄), ese ion va **al cuadrado** en el Kps. No compares Kps de sales con fórmulas distintas a ojo.
- **Separación cuantitativa:** en el momento en que empieza el segundo, calcula cuánto queda del primero. Si queda < 0,1 % (precipitado ≥ 99,9 %), se separan; si no, no.
