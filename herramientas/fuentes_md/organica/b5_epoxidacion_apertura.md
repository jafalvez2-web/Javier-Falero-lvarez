# Epoxidación de alquenos y apertura en medio ácido

<div class="nota" markdown="1">

**Oxidación de alquenos** · Tema 6, parte C (diapositiva 41) · ejemplo: **ciclopenteno → epóxido → diol trans (+ enantiómero)**

</div>

## 1. Reacción general

[[IMG img/org5_global.svg 100%]]

<div class="nota" markdown="1">

- Son **dos reacciones seguidas**, no una:
  - **Paso 1 · Epoxidación:** alqueno + peroxiácido (**MCPBA**) → **epóxido** + ácido. Si solo añades MCPBA, **te quedas aquí**.
  - **Paso 2 · Apertura en medio ácido:** epóxido + **H₂O**, con **H₃O⁺** como catalizador → **diol trans**.
- El H₃O⁺ es **catalizador**: va **encima de la flecha**. El segundo OH viene del **H₂O**, que es reactivo.
- El producto es una **pareja de enantiómeros**, **(1R,2R) y (1S,2S)**, al **50 %** cada uno: una **mezcla racémica**.

</div>

## 2. Mecanismo del paso 1: epoxidación con MCPBA

[[IMG img/org5_mcpba.svg 100%]]

Es **un solo paso (concertado)**: las 4 flechas ocurren a la vez.

1. El **doble enlace C=C** (nucleófilo) ataca al **O del OH** del peroxiácido. Es el O azul, el que pasa al alqueno.
2. El **enlace O–O** se rompe y sus electrones forman el **C=O nuevo** con el carbono del ácido.
3. Los electrones **π del C=O antiguo** suben al O, y ese O coge el **H**.
4. Los electrones del **enlace O–H** forman el **segundo enlace C–O** del epóxido.

Como los dos enlaces C–O se forman **a la vez y por la misma cara**, el O queda **delante** (cuñas) **en los dos C**.

<div class="aviso" markdown="1">

⚠️ En clase el profesor no dibujó el MCPBA: escribió **"O⁺ (no es real)"**. Es un atajo que significa "llega un átomo de O al doble enlace". La diapositiva solo da la ecuación con el peroxiácido. Este mecanismo de 4 flechas es el estándar, pero **no está en las diapositivas**.

</div>

## 3. Mecanismo del paso 2: apertura en medio ácido

[[IMG img/org5_apertura.svg 100%]]

**1) Se protona el epóxido.** Un par libre del O del epóxido coge un H del **H₃O⁺**. El O queda con **⊕**, y así el epóxido es mucho **mejor electrófilo**.

**2) El agua ataca a un C (S_N2).** El O del epóxido **tapa la cara de delante**, así que el H₂O ataca **por la cara de atrás**. El enlace C–O se rompe y sus electrones se quedan en el O, que pasa a ser un **–OH**.
- El OH que venía del epóxido queda **delante (cuña)**.
- El nuevo **–OH₂⁺** queda **detrás (rayitas)**.

**3) El agua quita el H⁺.** Otra molécula de H₂O hace de base, quita el H del –OH₂⁺ y se **recupera el H₃O⁺**.

**¿Por qué salen dos enantiómeros?** El agua puede atacar **al C2 (camino a)** o **al C1 (camino b)**. Los dos caminos son igual de probables:
- **a)** sale el **(1R,2R)**;
- **b)** sale el **(1S,2S)**, que es su **imagen especular**.

## 4. Resumen

| | Paso 1 | Paso 2 |
|---|---|---|
| **Reactivos** | MCPBA (peroxiácido) | H₂O, H₃O⁺ (cat.) |
| **Producto** | epóxido (O por una cara) | diol **trans** |
| **Mecanismo** | concertado (1 paso, 4 flechas) | Int. prot. → S_N2 por detrás → Int. prot. |
| **Estereoquímica** | los 2 C–O por la **misma cara** | los 2 OH en **caras opuestas** |

| Diol | C1 | C2 | ¿Se forma? |
|---|---|---|---|
| trans (cuña / rayitas) | R | R | **sí, 50 %** |
| trans (rayitas / cuña) | S | S | **sí, 50 %** |
| cis (los dos en cuña) | R | S | **no** (es la forma *meso*) |

<div class="aviso" markdown="1">

Las letras R/S están **comprobadas con RDKit**. La diapositiva escribe "diol trans + En(antiómero)", pero no pone las letras R/S.

</div>
