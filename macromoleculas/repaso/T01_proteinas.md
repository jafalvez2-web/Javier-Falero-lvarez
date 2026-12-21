# Tema 1. Proteínas: estructura

Repaso despacio, **un bloque cada vez**. Solo lo que entra.

📄 **Apuntes completos en PDF:** `macromoleculas/apuntes/Tema01_Proteinas_estructura.pdf` (72 páginas: teoría con dibujos y renders 3D de proteínas reales (hélice con sus puentes de H, láminas paralela y antiparalela, giro β, lazos, mano EF, HTH con DNA, greca, jelly roll paso a paso, fibroína, IDPs), chuleta para identificar estructuras, ejercicios de examen copiados tal cual y resueltos enteros —solo los apartados de este tema—, y propuestos con solución). Fuente: `herramientas/fuentes_md/emm/T01_proteinas.md`.

## 🗺️ Bloques del tema

| Bloque | Contenido | Diapositivas (página del PDF) | Estado |
|---|---|---|---|
| 1 | Qué cae del Tema 1 + **reconocer los 20 aminoácidos en 3D** | p. 3–7 | ✅ explicado |
| 2 | Enlace peptídico, ángulos φ y ψ, **Ramachandran** | p. 10–13 | pendiente |
| 3 | Estructura secundaria: hélice α, 3₁₀, π, PPII, láminas β, giros | p. 14–24 | pendiente |
| 4 | **Motivos**: HTH, horquilla β, β-α-β, greca, **jelly roll**; diagramas topológicos | p. 25–31 | pendiente |
| 5 | Clasificación (Chothia-Levitt, CATH, SCOP) y **proteínas α**: haces, superhélices, globinas | p. 32–34 | pendiente |
| 6 | **Proteínas α/β**: barril TIM, lámina abierta, herradura | p. 35–36 | pendiente |
| 7 | **Proteínas β**: barriles, propulsores (*up-down*), grecas, hélice β; **α+β**; proteínas pequeñas | p. 37–40 | pendiente |
| 8 | Fibrosas (queratina, fibroína, colágeno), membrana (haces α y barriles β) e IDPs | p. 20, 41–45 | pendiente |
| 9 | **Ejercicios**: identificar aminoácidos y plegamientos en imágenes 3D reales | — | pendiente |

## 🎯 Qué cae del Tema 1

- **Identificar aminoácidos en un modelo 3D.** Las diapositivas traen dos tests de este tipo (p. 6 y 7).
- **Identificar un plegamiento en una imagen 3D** (barril TIM, *jelly roll*, greca, propulsor…), como dice Javier.
- **Describir una estructura del PDB**: si es oligómero, cuántos dominios tiene y de qué clase es (Enero 2026, 1.1).
- **Dibujar** aminoácidos y un motivo β-α-β (1.ª convocatoria de 2024).

**No hace falta memorizar:** masas, volúmenes, porcentajes, valores de pKa (salvo el de la His), escalas de hidropatía ni la tabla de propensiones de Chou-Fasman.

---

## Bloque 1. Reconocer los 20 aminoácidos en 3D

### 1. 🧱 Cómo es un aminoácido

Todos tienen un **carbono α (Cα)** con cuatro cosas unidas: un **grupo amino (NH₂)**, un **grupo carboxilo (COOH)**, un **H** y una **cadena lateral (R)**. Lo único que cambia de uno a otro es la R. En las proteínas siempre son **L-aminoácidos** (T1 p. 3).

En la proteína, los aminoácidos se unen formando una cadena que se repite: **N – Cα – C(=O) – N – Cα – C(=O)…**. Esa parte se llama **esqueleto** (o cadena principal). Para identificar un aminoácido en 3D, **ignora el esqueleto y mira lo que cuelga del Cα**.

**Colores** de los modelos 3D (los mismos en todas las diapositivas):
- **gris**: carbono;
- **rojo**: oxígeno;
- **azul**: nitrógeno;
- **amarillo**: azufre;
- **blanco**: hidrógeno (muchas veces no se dibuja).

### 2. 🔍 Los 20, por grupos, y cómo se reconocen

**No polares** (T1 p. 3): solo C e H en la cadena lateral (y un S la Met).

| Aminoácido | Cómo se reconoce |
|---|---|
| **Gly (G)** | **No tiene cadena lateral** (solo un H). Es el más pequeño. |
| **Ala (A)** | Un solo carbono (CH₃) colgando. |
| **Val (V)** | Una **«Y»**: el primer carbono (Cβ) se divide en dos metilos. |
| **Leu (L)** | Un carbono más y después la «Y»: la ramificación está **en el segundo carbono (Cγ)**. |
| **Ile (I)** | Ramificada **en el primer carbono (Cβ)**, con un brazo corto (CH₃) y otro largo (CH₂–CH₃). |
| **Met (M)** | Cadena lineal con un **S amarillo en medio**, no al final: –CH₂–CH₂–**S**–CH₃. |

**Aromáticos** (T1 p. 4): tienen anillos.

| Aminoácido | Cómo se reconoce |
|---|---|
| **Phe (F)** | Anillo de 6 carbonos **sin nada en la punta**. |
| **Tyr (Y)** | El mismo anillo con un **OH rojo en la punta**. |
| **Trp (W)** | **Dos anillos fusionados** (6 + 5), con un **N azul en el anillo de 5** (indol). Es el más grande. |

**Polares neutros** (T1 p. 5):

| Aminoácido | Cómo se reconoce |
|---|---|
| **Ser (S)** | CH₂ y un **OH rojo**. Pequeño. |
| **Thr (T)** | Como la Val, pero **una punta de la «Y» es un OH rojo** en vez de un metilo. |
| **Cys (C)** | Como la Ser, pero con un **S amarillo al final** (SH). |
| **Pro (P)** | **Anillo de 5 que vuelve a cerrarse sobre el N del esqueleto.** Es el único que hace esto. |
| **Asn (N)** | Corto: termina en **C=O + NH₂** (un rojo y un azul en la punta). |
| **Gln (Q)** | Como la Asn, con **un CH₂ más**. |

**Ácidos** (T1 p. 5): tienen carga negativa a pH 7.

| Aminoácido | Cómo se reconoce |
|---|---|
| **Asp (D)** | Corto: termina en **dos O rojos** (COO⁻). |
| **Glu (E)** | Como el Asp, con **un CH₂ más**. |

**Básicos** (T1 p. 6): tienen carga positiva a pH 7 (la His solo a veces).

| Aminoácido | Cómo se reconoce |
|---|---|
| **His (H)** | **Anillo de 5 con dos N azules** (imidazol). |
| **Lys (K)** | Cadena **larga y recta** (4 CH₂) con **un N azul al final**. |
| **Arg (R)** | Cadena larga que termina en **un C con tres N azules** (guanidinio): parece una «Y» azul. |

### 3. ⚠️ Parejas que se confunden

- **Asn y Asp** (o **Gln y Glu**): se diferencian en que la punta tiene un N azul o un O rojo. ⚠️ En una estructura de rayos X real, el N y el O casi no se distinguen por la densidad electrónica. Esto no viene en las diapositivas, pero en una imagen con colores sí se ve.
- **Val y Thr**: la Thr tiene un OH en lugar de un metilo.
- **Ser y Cys**: la Cys tiene un S amarillo en lugar de un O rojo.
- **Phe y Tyr**: la Tyr tiene un OH en la punta.
- **Leu e Ile**: la Leu se ramifica en el segundo carbono y la Ile en el primero.
- **Lys y Arg**: la Lys acaba en un solo N y la Arg en tres.

### 4. 💡 Lo que sale en otros temas

- **Trp y Tyr fluorescen** (T1 p. 4). Es la base de la **fluorescencia intrínseca** del Tema 3, que cayó en Enero 2026 (apotransferrina). El Trp es el que más fluoresce.
- **His**: su pKa es **≈ 6,5**, cerca del pH fisiológico, así que puede estar cargada o no, y **une metales** (Cu, Zn, Fe; T1 p. 7). Sale en los dedos de zinc del Tema 14.
- **Cys**: forma **puentes disulfuro** (Cys–S–S–Cys) y también une metales (dedos de zinc C4 y Zn₂Cys₆).
- **Pro**: rompe las hélices y es la única que forma enlaces peptídicos **cis** con cierta frecuencia (T1 p. 11).
- **Gly**: es la más flexible porque no tiene cadena lateral.

### 5. ✏️ Mini-ejercicio

Abre el PDF del Tema 1 en la **página 6** (diapositiva 12, «TEST 1: Identifique secuencia de aminoácidos»). Intenta leer los 8 aminoácidos en orden.

Pista: el anillo de 5 con dos N azules de arriba a la derecha es una His.
