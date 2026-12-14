# Química Orgánica – Reacciones y mecanismos

Material de orgánica de Javier. Lo usa el agente `.claude/agents/profesor-organica.md`.

## Índice

| Carpeta | Contenido |
|---|---|
| `estilo/` | Fotos de los apuntes de Javier con el estilo de los mecanismos (referencia visual obligatoria) |
| `diapositivas/` | `Tema_6_parte_C_Reacciones_y_mecanismos.pdf` (48 diap.) y su texto en `Tema_6_parte_C.txt` |
| `apuntes/` | Apuntes que se van haciendo, un bloque cada vez (PDF + PNG de cada mecanismo) |

## Guía de estilo de los mecanismos (confirmada por Javier)

Ejemplos: `estilo/ejemplo1_SNAc_hidrolisis_basica_esteres.jpg` (SNAc, saponificación de ésteres y triglicérido) y `estilo/ejemplo2_hidrolisis_amidas.jpg` (hidrólisis de amidas con activación ácida).

### Colores

| Color | Qué va en ese color |
|---|---|
| 🔴 **Rojo** | **Todas las flechas curvas, siempre** (sin excepción en ningún tema). Cargas formales, siempre en un círculo: ⊕ ⊖. H⁺ del catalizador ácido (también el que se regenera al final) y su coordinación O···H⁺ (línea de puntos). Título del tipo de reacción (p. ej. **SNAc**, subrayado) y la palabra «Ejemplo». |
| 🔵 **Azul** | Reactivo atacante (NaOH, OH⁻, H₂O, Na⁺…). **Los átomos que vienen del reactivo siguen en azul en intermedios y productos** (así se ve el origen de cada átomo). Notas de condiciones en viñetas («Medio básico», «Irreversible», «Proceso denominado saponificación»). |
| ⚫ **Negro** | Sustrato (esqueleto R–C(=O)–O–R', R–CO–NH₂) y su grupo saliente. Flechas de equilibrio ⇌. Subtítulo subrayado («Hidrólisis de ésteres y amidas»). |

### Dibujo

1. Pares de electrones libres **siempre** con puntos en O, N, halógenos (:Ö:, N̈), también en intermedios y productos.
2. C=O: flecha pequeña del enlace π al O → intermedio tetraédrico con O⊖ → el par baja y reforma el C=O expulsando el grupo saliente.
3. Activación ácida: O del carbonilo ···H⊕ (puntos rojos) antes del ataque del nucleófilo.
4. Transferencias de protón: «Int. prot.» escrito bajo la flecha de equilibrio.
5. Moléculas grandes (triglicéridos): corchete con línea terminada en punto ● = «resto de la molécula».
6. Orden: **primero la ecuación global**, debajo el **mecanismo paso a paso**, y luego un **Ejemplo** concreto.
7. R, R', R₁, R₂… para cadenas genéricas.

## Formato de entrega (confirmado)

Las dos cosas:
- **Imágenes sueltas** (PNG) de cada mecanismo, dibujadas en digital imitando el estilo.
- **PDF de apuntes** por tema con los mecanismos integrados.

## Cómo se trabaja: reacción a reacción

Javier aprende **un bloque cada vez** y con cada bloque se hacen sus apuntes. Cada **reacción** del bloque sigue siempre este esquema:

1. **REACCIÓN GENERAL**: ecuación global con R, R', condiciones (medio, catalizador, reversible/irreversible).
2. **MECANISMO**: paso a paso, con el estilo de colores de arriba y el nombre de cada paso (ataque nucleófilo, Int. prot., salida del grupo saliente…).
3. **EJEMPLO RESUELTO**: una molécula concreta, con el mecanismo completo dibujado.
4. **EJERCICIOS**: **solo los de clase** (y la hoja del profesor y los exámenes cuando los mande), guardados en `organica/ejercicios/`. **No inventar ejercicios propios.** Si aún no han llegado, se deja el aviso «Pendiente».

Al terminar cada **bloque** va un **RESUMEN**: tabla con todas las variantes que se pueden dar (sustrato → reactivo/condiciones → producto, reversibilidad, notas). Ejemplo para SNAc: cloruro, anhídrido, éster, amida, ácido × H₂O, OH⁻, ROH, NH₃/aminas, SOCl₂…

### Bloques del Tema 6 (parte C)

| Bloque | Reacciones | Diapositivas |
|---|---|---|
| 1. SNAc | Mecanismo general; catálisis ácida; interconversión de derivados; hidrólisis de ésteres (básica = saponificación, ácida); hidrólisis de amidas (ácida, básica); casos biológicos (aspirina, penicilina, grasas y jabones) | 2–15 |
| 2. Adición electrófila a alquenos | Adición de HX (Markovnikov); hidratación ácida | 16–23 |
| 3. Adición nucleófila al carbonilo | Hidratación (ácida/básica); hemiacetales y acetales (azúcares); iminas | 24–36 |
| 4. SEAr | Mecanismo general (complejo σ); halogenación, nitración, sulfonación, Friedel-Crafts | 37–38 |
| 5. Oxidación y reducción | NaBH₄ y NADH; oxidación de alcoholes (Cr, PCC, NAD⁺); ΔE°'/ΔG°'; epoxidación y apertura ácida | 39–45 |

### Lo que las diapositivas no traen completo (avisar con ⚠️ si se dibuja)

Hidrólisis ácida de ésteres y de amidas (solo primer paso), mecanismo de formación de acetales, epoxidación con perácido, generación del electrófilo en cada SEAr, oxidaciones con Cr/PCC.

### Detalles de las diapositivas

- Los colores de las diapositivas vienen de varios libros (nucleófilo cian, grupo saliente verde, flechas rosas o verdes): **siempre se traducen al estilo de Javier**, nunca se copian.
- Diap. 6: el texto dice PCl₃; el esquema también da SOCl₂ y PCl₅.
- Amidas en medio ácido: el producto nitrogenado es NH₄⁺ (= NH₃ + H⁺).

## Herramientas (en `herramientas/`)

- `mec.py`: motor de dibujo de mecanismos (SVG → PNG). Reglas de colocación:
  - flecha de **ataque**: sale de un **par libre** del Nu (`('lp', átomo, dir)`) y llega **al átomo** atacado;
  - flecha del **enlace π**: sale del **centro del doble enlace** y llega **al O**;
  - flecha de **eliminación**: sale de un **par del O⁻** y llega al **centro del enlace C–O**; la del grupo saliente sale del **centro del enlace C–Z** y llega **al Z**;
  - la punta nunca encima de los puntos de los pares libres ni de las letras.
- `mecspecs_org1.py`: los mecanismos del Bloque 1 (`python mecspecs_org1.py` → `img/org1_*.svg` y PNG en `organica/apuntes/bloque1_SNAc/mecanismos/`). Revisa siempre los PNG.
- `org.py`: PDF con el estilo rojo/azul: `python org.py fuentes_md/organica/X.md ../organica/apuntes/.../X.pdf`.
- Fuentes `.md` de los apuntes: `herramientas/fuentes_md/organica/`.

## Progreso

| Reacción | Estado |
|---|---|
| 1.1 SNAc · mecanismo general | Hecho (`apuntes/bloque1_SNAc/B1_1_SNAc_mecanismo_general.pdf`); faltan los ejercicios de clase |
| Resumen del Bloque 1 (SNAc) | Hecho (`apuntes/bloque1_SNAc/B1_Resumen_SNAc.pdf`) |
| Bloque 3 · ciclación de la glucosa con R/S | Hecho en **proyección de Fischer**, como en clase (`apuntes/bloque3_carbonilo/Ciclacion_glucosa_R_S.pdf`, figura `herramientas/mecspecs_org3_fischer.py`); R/S comprobadas con `herramientas/estereo.py` (RDKit) |
| Bloque 4 · SEAr: mecanismo con ejemplo real (bromación del benceno) | Hecho (`apuntes/bloque4_SEAr/B4_SEAr_bromacion.pdf`, figura `herramientas/mecspecs_org4_sear.py`) |
| Bloque 5 · epoxidación (MCPBA) + apertura ácida → diol trans y enantiómeros | Hecho (`apuntes/bloque5_redox/B5_Epoxidacion_y_apertura.pdf`, figuras `herramientas/mecspecs_org5_epoxido.py`); R/S con RDKit |

## Temario de este curso (aviso de Javier)

- **Este año NO entran la Sustitución Nucleófila (SN1/SN2) ni la Eliminación (E1/E2)** como temas propios. Los ejercicios de exámenes o de hojas que sean solo de SN o de eliminación **se saltan** (se dice cuáles y por qué). Ojo: la S_N2 que aparece *dentro* de otro mecanismo (p. ej. la apertura del epóxido) sí se explica.
- Material que irá llegando: temas extra → `temas_extra/`, exámenes → `examenes/`, hojas de ejercicios → `ejercicios/`.
- Forma de trabajo: **los ejercicios uno a uno**. Para cada uno: enunciado, resolución con el mecanismo en el estilo de colores y, si es de examen, la «Respuesta de examen» al final.

## Temas completos del Tema 6 (`temas_extra/`, con `.txt` extraído)

| Archivo | Parte | Contenido |
|---|---|---|
| `Tema_6.1_Resonancia.pdf` (13 diap.) | anexo | estructuras resonantes, reglas (octete, cargas formales), patrones, estabilidad relativa, pares localizados/deslocalizados, efecto mesómero ±M |
| `Tema_6.2_Acido-Base.pdf` (30 diap.) | parte A | Brønsted y Lewis, flechas en ácido-base, pKa y posición del equilibrio, estabilidad de la base conjugada (electronegatividad/tamaño > resonancia > inductivo), alcoholes, fenoles, ácidos carboxílicos, aminas/amidas, efecto estérico |
| `Tema_6.3_Reacciones.pdf` (20 diap.) | parte B | diagramas de energía, ET vs intermedio, rotura homo/heterolítica, carbocationes, nucleófilos y electrófilos, tipos de reacciones |
| `Tema_6.4.pdf` (48 diap.) | parte C | **es el mismo PDF que `diapositivas/Tema_6_parte_C...`** (solo cambia la codificación del texto) |

Ejercicios que vienen en las diapositivas: 6.2 diap. 3 (errores en mecanismos), diap. 10 (protón más ácido), diap. 16 (posición del equilibrio sin pKa; protón más ácido del antifúngico), diap. 22 (equilibrio con etanol en vez de fenol), diap. 26 (protones en color); 6.3 diap. 15 (¿por qué hay un centro electrófilo?); 6.4 diap. 29 (¿en un carbohidrato?) y 32 (enzima de la sacarosa).
