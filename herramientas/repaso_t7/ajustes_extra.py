"""Ajustes paso a paso que se meten DENTRO de los ejercicios del Repaso del Tema 7, justo después
de la línea donde aparece la reacción (en los Planteamientos esas reacciones salían ya ajustadas,
sin los pasos). Clave: código del problema → (línea ancla, bloque que va detrás)."""

_PASOS_FE_AL = '''
<p class="ajt">Ajuste de las dos reacciones, paso a paso (desde cero)</p>

Las dos son **redox**: el metal da electrones (se oxida) y el H⁺ del HCl los coge y se convierte en H₂ (se reduce). El Cl⁻ no hace nada (espectador): se añade al final para pasar a especies neutras.

###### Reacción 1 · Fe + HCl

*Semirreacción de **reducción**: H⁺ → H₂*

- Estados de oxidación: el H del H⁺ es **+1**; en el H₂ (elemento) es **0**. Cada H gana 1 e⁻: **se reduce**.
- Ajusto el H: hay 2 H en el H₂ → **2 H⁺**: 2 H⁺ → H₂
- Ajusto la carga: izquierda +2; derecha 0 → añado **2 e⁻ a la izquierda**.

**2 H⁺ + 2 e⁻ → H₂**

*Semirreacción de **oxidación**: Fe → Fe²⁺*

- Estados de oxidación: el Fe pasa de **0** (metal) a **+2**: **pierde 2 e⁻, se oxida**.
- El Fe ya está ajustado (1 y 1). Ajusto la carga: izquierda 0; derecha +2 → **2 e⁻ a la derecha**.

**Fe → Fe²⁺ + 2 e⁻**

*Igualo los electrones:* una gana 2 y la otra pierde 2: ya son iguales, no multiplico nada.

*Sumo y tacho los 2 e⁻* (están a los dos lados):

**Fe + 2 H⁺ → Fe²⁺ + H₂**

*Paso a especies neutras:* los 2 H⁺ vienen de 2 HCl, así que añado **2 Cl⁻ a cada lado**. A la izquierda: 2 H⁺ + 2 Cl⁻ = 2 HCl. A la derecha: Fe²⁺ + 2 Cl⁻ = FeCl₂.

**Fe + 2 HCl → FeCl₂ + H₂**

*Compruebo:* Fe 1 | 1 ✓ · H 2 | 2 ✓ · Cl 2 | 2 ✓.

###### Reacción 2 · Al + HCl

*Semirreacción de **reducción**:* la misma de antes:

**2 H⁺ + 2 e⁻ → H₂**

*Semirreacción de **oxidación**: Al → Al³⁺*

- Estados de oxidación: el Al pasa de **0** a **+3**: **pierde 3 e⁻, se oxida**.
- El Al ya está ajustado. Carga: izquierda 0; derecha +3 → **3 e⁻ a la derecha**.

**Al → Al³⁺ + 3 e⁻**

*Igualo los electrones:* la reducción gana 2 y la oxidación pierde 3. El número más pequeño que está en los dos es **6**: multiplico la reducción × 3 y la oxidación × 2.

- 6 H⁺ + 6 e⁻ → 3 H₂
- 2 Al → 2 Al³⁺ + 6 e⁻

*Sumo y tacho los 6 e⁻:*

**2 Al + 6 H⁺ → 2 Al³⁺ + 3 H₂**

*Paso a especies neutras:* añado **6 Cl⁻ a cada lado**: 6 H⁺ + 6 Cl⁻ = 6 HCl · 2 Al³⁺ + 6 Cl⁻ = 2 AlCl₃.

**2 Al + 6 HCl → 2 AlCl₃ + 3 H₂**

*Divido todo entre 2* (para tener 1 Al, que es lo que me sirve en el problema):

**Al + 3 HCl → AlCl₃ + 3/2 H₂**

*Compruebo:* Al 1 | 1 ✓ · H 3 | 3 ✓ · Cl 3 | 3 ✓.

> **Relaciones que voy a usar:** 1 Fe da 1 H₂ · 1 Al da 3/2 H₂
'''

_PASOS_CLO2 = '''
<p class="ajt">Ajuste de la reacción, paso a paso (desde cero, por el ion-electrón)</p>

<div class="punto" markdown="1">

**¿Por qué es una redox?** Porque el **Cl cambia de estado de oxidación**. Hay Cl en tres sitios y cada uno vale distinto:

- Cl₂ (elemento) → **0**
- ClO₂⁻ (clorito): 2 O = −4 y la carga es −1 → Cl = **+3**
- ClO₂ (producto, neutro): 2 O = −4 → Cl = **+4**
- Cl⁻ del NaCl → **−1**

Unos Cl **bajan** (0 → −1: el Cl₂ se **reduce**) y otros **suben** (+3 → +4: el clorito se **oxida**). Si algo sube y algo baja, es redox → se ajusta por el ion-electrón, igual que siempre.

**La trampa:** hay que emparejar bien cada Cl con su producto. El Cl₂ se va al **NaCl** (0 → −1) y el clorito se va al **ClO₂** (+3 → +4): el ClO₂ y el ClO₂⁻ se parecen (mismos átomos, solo cambia la carga), por eso van juntos. Como en el ClO₂⁻ → ClO₂ ya hay 2 O a cada lado, **no hace falta poner H₂O ni H⁺**: los pasos 3 y 4 de la receta se saltan.

</div>

El Na⁺ es espectador: trabajo con el ion clorito ClO₂⁻ y lo añado al final.

*Semirreacción de **reducción**: Cl₂ → Cl⁻*

- Estados de oxidación: en el Cl₂ (elemento) el Cl es **0**; en el Cl⁻, **−1**. Cada Cl gana 1 e⁻: **se reduce**.
- Ajusto el Cl: 2 a la izquierda → **2 Cl⁻**: Cl₂ → 2 Cl⁻
- Carga: izquierda 0; derecha −2 → **2 e⁻ a la izquierda**.

**Cl₂ + 2 e⁻ → 2 Cl⁻**

*Semirreacción de **oxidación**: ClO₂⁻ → ClO₂*

- Estados de oxidación: en el ClO₂⁻: 2 O valen −4 y la carga es −1, así que Cl − 4 = −1 → **Cl = +3**. En el ClO₂ (neutro): Cl − 4 = 0 → **Cl = +4**. **Pierde 1 e⁻, se oxida**.
- Cl: 1 y 1 ✓. O: 2 y 2 ✓ (no hace falta H₂O ni H⁺).
- Carga: izquierda −1; derecha 0 → **1 e⁻ a la derecha**.

**ClO₂⁻ → ClO₂ + e⁻**

*Igualo los electrones:* la reducción gana 2 y la oxidación pierde 1 → multiplico la oxidación × 2:

- Cl₂ + 2 e⁻ → 2 Cl⁻
- 2 ClO₂⁻ → 2 ClO₂ + 2 e⁻

*Sumo y tacho los 2 e⁻:*

**Cl₂ + 2 ClO₂⁻ → 2 ClO₂ + 2 Cl⁻**

*Paso a especies neutras:* añado **2 Na⁺ a cada lado**: 2 ClO₂⁻ + 2 Na⁺ = 2 NaClO₂ · 2 Cl⁻ + 2 Na⁺ = 2 NaCl.

**Cl₂ + 2 NaClO₂ → 2 ClO₂ + 2 NaCl**

*Compruebo:* Cl 2 + 2 = 4 | 2 + 2 = 4 ✓ · O 4 | 4 ✓ · Na 2 | 2 ✓ · cargas 0 | 0 ✓.

> **Relación que voy a usar:** 2 NaClO₂ dan 2 ClO₂ (1 : 1)
'''

_PASOS_31 = '''
<p class="ajt">Ajuste de las dos reacciones, paso a paso (no son redox: se ajustan contando H⁺ y OH⁻)</p>

Un ácido + una base → sal + agua. Cada H⁺ del ácido se junta con un OH⁻ de la base y forman **1 H₂O**.

###### Reacción 1 · ácido oxálico + NaOH

1. **¿Cuántos H ácidos tiene?** El H₂C₂O₄ tiene **2** H que puede soltar (es diprótico).
2. **¿Cuántos OH⁻ hacen falta?** Uno por cada H⁺ → **2 NaOH**.
3. **¿Qué agua sale?** 2 H⁺ + 2 OH⁻ → **2 H₂O**.
4. **¿Qué sal queda?** Lo que sobra: el C₂O₄²⁻ con los 2 Na⁺ → **Na₂C₂O₄**.

**H₂C₂O₄ + 2 NaOH → Na₂C₂O₄ + 2 H₂O**

*Compruebo:* C 2 | 2 ✓ · Na 2 | 2 ✓ · H 2 + 2 = 4 | 4 ✓ · O 4 + 2 = 6 | 4 + 2 = 6 ✓.

###### Reacción 2 · ácido sulfúrico + NaOH

1. El H₂SO₄ tiene **2** H ácidos → **2 NaOH**.
2. 2 H⁺ + 2 OH⁻ → **2 H₂O**.
3. Queda SO₄²⁻ con 2 Na⁺ → **Na₂SO₄**.

**H₂SO₄ + 2 NaOH → Na₂SO₄ + 2 H₂O**

*Compruebo:* S 1 | 1 ✓ · Na 2 | 2 ✓ · H 4 | 4 ✓ · O 4 + 2 = 6 | 4 + 2 = 6 ✓.

> **Relación que voy a usar en las dos:** 1 ácido por cada 2 NaOH
'''

_PASOS_34 = '''
<p class="ajt">Ajuste de las dos reacciones, paso a paso (no son redox)</p>

###### Reacción 1 · CaCO₃ + HCl

1. **El carbonato es una base:** el CO₃²⁻ coge **2 H⁺** y forma H₂CO₃.
2. **El H₂CO₃ no es estable:** se rompe en **H₂O + CO₂** (por eso burbujea).
3. **Los 2 H⁺ vienen de 2 HCl**, y sus 2 Cl⁻ se quedan con el Ca²⁺ → **CaCl₂**.

**CaCO₃ + 2 HCl → CaCl₂ + H₂O + CO₂**

*Compruebo:* Ca 1 | 1 ✓ · C 1 | 1 ✓ · O 3 | 1 + 2 = 3 ✓ · H 2 | 2 ✓ · Cl 2 | 2 ✓.

###### Reacción 2 · Ba(OH)₂ + HCl (la que valora lo que sobra)

1. El Ba(OH)₂ suelta **2 OH⁻** → hacen falta **2 HCl**.
2. 2 H⁺ + 2 OH⁻ → **2 H₂O**.
3. Queda Ba²⁺ con 2 Cl⁻ → **BaCl₂**.

**Ba(OH)₂ + 2 HCl → BaCl₂ + 2 H₂O**

*Compruebo:* Ba 1 | 1 ✓ · O 2 | 2 ✓ · H 2 + 2 = 4 | 4 ✓ · Cl 2 | 2 ✓.

> **Relaciones que voy a usar:** 1 CaCO₃ por cada 2 HCl · 1 Ba(OH)₂ por cada 2 HCl
'''

_PASOS_46 = '''
<p class="ajt">Las reacciones, ajustadas paso a paso (precipitación, no son redox)</p>

El Ag⁺ del AgNO₃ se junta con el Cl⁻ y forma AgCl, que es sólido: **1 Ag⁺ por cada Cl⁻**.

###### Reacción 1 · NaCl + AgNO₃

1. El NaCl tiene **1 Cl** → 1 AgNO₃ → 1 AgCl.
2. Lo que sobra (Na⁺ y NO₃⁻) forma NaNO₃.

**NaCl + AgNO₃ → AgCl + NaNO₃**

*Compruebo:* Na 1 | 1 ✓ · Cl 1 | 1 ✓ · Ag 1 | 1 ✓ · N 1 | 1 ✓ · O 3 | 3 ✓.

###### Reacción 2 · CaCl₂ + AgNO₃

1. El CaCl₂ tiene **2 Cl** → hacen falta **2 AgNO₃** → salen **2 AgCl**.
2. Los 2 NO₃⁻ se quedan con el Ca²⁺ → **Ca(NO₃)₂**.

**CaCl₂ + 2 AgNO₃ → 2 AgCl + Ca(NO₃)₂**

*Compruebo:* Ca 1 | 1 ✓ · Cl 2 | 2 ✓ · Ag 2 | 2 ✓ · N 2 | 2 ✓ · O 6 | 6 ✓.

> **Relaciones que voy a usar:** 1 NaCl da 1 AgCl · 1 CaCl₂ da 2 AgCl (todo el Cl acaba en el AgCl)
'''

_PASOS_ZN = '''
*Ajuste paso a paso de la reacción del Zn (ion-electrón):*

- **Oxidación:** el Zn pasa de **0** (metal) a **+2**: pierde 2 e⁻. Zn ya ajustado; carga 0 → +2 → 2 e⁻ a la derecha: **Zn → Zn²⁺ + 2 e⁻**
- **Reducción:** el Fe pasa de **+3** a **+2**: gana 1 e⁻. Carga +3 → +2 → 1 e⁻ a la izquierda: **Fe³⁺ + e⁻ → Fe²⁺**
- **Igualo los electrones:** uno pierde 2 y el otro gana 1 → multiplico la del Fe × 2: 2 Fe³⁺ + 2 e⁻ → 2 Fe²⁺
- **Sumo y tacho los 2 e⁻:** Zn + 2 Fe³⁺ → Zn²⁺ + 2 Fe²⁺
- **Compruebo:** Zn 1 | 1 ✓ · Fe 2 | 2 ✓ · cargas +6 | +2 + 4 = +6 ✓
'''

EXTRA = {
    'P7-1.1': ('- **Al + 3 HCl → AlCl₃ + 3/2 H₂** → 1 mol de Al da **3/2 mol de H₂**', _PASOS_FE_AL),
    # P7-1.3: su ajuste ya va en los Planteamientos (fuentes_md/tema7_planteamientos/64_ajustes_ap1.md)
    'P7-3.1': ('- **H₂SO₄ + 2 NaOH → Na₂SO₄ + 2 H₂O**', _PASOS_31),
    'P7-3.4': ('**Reacciones:** **CaCO₃ + 2 HCl → CaCl₂ + H₂O + CO₂** · **Ba(OH)₂ + 2 HCl → BaCl₂ + 2 H₂O** (2 OH⁻ → gasta 2 HCl)', _PASOS_34),
    'P7-4.6': ('**Datos:** 0,8870 g de mezcla NaCl + CaCl₂ → 2,210 g de AgCl. **Me piden:** % de cada uno.', _PASOS_46),
    'P7-6.27': ('**Zn + 2 Fe³⁺ → Zn²⁺ + 2 Fe²⁺**', _PASOS_ZN),
}


def aplica(texto):
    import re
    for cod, (ancla, bloque) in EXTRA.items():
        m = re.search(r'^##### ' + re.escape(cod) + r' ', texto, flags=re.M)
        k = texto.index(ancla, m.end())
        fin = texto.index('\n', k)
        texto = texto[:fin + 1] + bloque + texto[fin + 1:]
    return texto
