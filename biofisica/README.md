# Biofísica – Grado en Bioquímica (Universidad de Sevilla)

Profesor: Rafael J. Montoro. Dpto. de Fisiología Médica y Biofísica.

## Material

| Archivo | Contenido |
|---|---|
| `temas/Tema_10_propiedades_pasivas_membrana.pdf` | Tema 10: modelo eléctrico de la membrana, propiedades pasivas (circuito RC, τ, λ, sumación) |
| `temas/Tema_11_potencial_de_accion.pdf` | Tema 11: potencial de acción (fases, bases iónicas, voltage/patch clamp, separación de corrientes, curvas I/V, umbral, todo o nada, período refractario) |
| `temas/Tema_12_conduccion_potencial_accion.pdf` | Tema 12: conducción del potencial de acción (cono axónico, circuitos locales, mielina, nodos de Ranvier, tipos de fibras, potencial de acción compuesto). Sin transcripción todavía |
| `apuntes/tema10/` | Apuntes del Tema 10 en PDF (`Tema10_Propiedades_pasivas_apuntes.pdf`), **versión 3D (dic. 2026)**: membrana con fosfolípidos, canal de K⁺ por dentro, viñetas del pulso RC y de la sumación temporal/espacial, gráficas calculadas y cada gráfica explicada con su porqué. Se genera con `gen_tema10.py` + `figs_t10.py` (usan `herramientas/dibujos3d.py` y `herramientas/graficas.py`) |
| `apuntes/tema12/` | Apuntes del Tema 12 en PDF (`Tema12_Conduccion_potencial_accion_apuntes.pdf`), rehechos desde cero con las clases 04 (final), 05 y 06 (principio): simulaciones de cable Hodgkin-Huxley con y sin mielina, ejercicios resueltos. Generados desde `tema12_apuntes.html` |
| `apuntes/tema11/` | Apuntes del Tema 11 en PDF (`Tema11_Potencial_de_accion_apuntes.pdf`), rehechos desde cero: curvas simuladas con Hodgkin-Huxley, ejercicios resueltos. Generados desde `tema11_apuntes.html` |
| `transcripciones/clase03_…` | Última clase del Tema 11: repaso I/V y compuerta, umbral, respuesta regenerativa, todo o nada, período refractario, propagación sin decremento (deja pregunta pendiente para la clase siguiente) |
| `transcripciones/clase04_…` | Repaso del umbral y del pico (+30 mV, Goldman), de qué depende la amplitud del potencial de acción (respuesta a la pregunta pendiente) e inicio del Tema 12 (concepto, sentido de propagación, cono axónico) |
| `temas/Tema_13_integracion_neuronal.pdf` | Tema 13: integración neuronal (aferencias, Gray I/II, potencial de reversión, compartimentos, reflejos, coactivación α-γ, localización, plasticidad NMDA) y propiedades intrínsecas (conductancias, patrones de disparo). Sin transcripción todavía |
| `apuntes/tema13/` | Apuntes del Tema 13 en PDF con el modelo de Javier, escritos solo con las diapositivas («aún no explicado en clase») |
| `transcripciones/clase01_…` | Final del Tema 10 (repaso: RC, τ, sumación temporal, λ, sumación espacial) + inicio del Tema 11 (fases, experimento de Na⁺ externo, canales de Na⁺ y K⁺) |
| `transcripciones/clase02_…` | Tema 11: voltage clamp, patch clamp (configuraciones), eliminación de corrientes pasivas, separación de I_Na e I_K, curvas I/V, conductancias, corriente de compuerta, pregunta sobre el umbral |

## Qué cubren las transcripciones frente a las diapositivas

- **Tema 10**: sin transcripción del principio (resistencia de entrada, efecto del tamaño celular, la membrana como condensador `C = εS/d`, `C_e = 1 µF/cm²`). Sí del final (τ, λ, sumación).
- **Tema 11**: completo (clases 01–03).

## Examen y autoevaluaciones (petición de Javier)

Convocatoria oficial: 50 % tipo test (4 opciones, una correcta, cada fallo resta 1/3) y 50 % PRAC (redacción corta en espacio limitado) y/o problemas. Las preguntas **NO van en los PDF**. Se hacen en el chat, de forma interactiva y poco a poco: un apartado cada vez, primero el tipo test (Javier contesta y se corrige) y luego una pregunta de desarrollo, que Javier contesta por voz (dictado) para corregírsela. Desde el tema 10, los apuntes se hacen «desde cero», muy gráficos y con ejercicios resueltos.

**Primer parcial (Javier lo suspendió; va a la convocatoria entera).** Las 3 preguntas de desarrollo fueron: (1) dibujar el circuito equivalente de la célula (tema 2, último apartado); (2) nombrar 5 cotransportadores: son literalmente los de la diapositiva 19 del tema 5 (SGLT1, Na⁺/aminoácido, Na⁺/neurotransmisor, Na⁺/HCO₃⁻, NCC), añadidos a los apuntes del tema 5 en dic. 2026; (3) un problema. Lección: el profesor pregunta listas y esquemas que salen **tal cual en una diapositiva**, aunque en clase pasara rápido por ella. Los apuntes deben recoger todo lo que aparece en las diapositivas (cada nombre, estequiometría y esquema), no solo lo que se explicó con detalle.

## Estilo del profesor (para explicar como él)

- Pregunta mucho a la clase y pide reformular «con tus palabras» / «¿otra forma de decirlo?».
- La «otra forma» que busca casi siempre es **en términos de permeabilidad y de la ecuación de Goldman**: «aumenta la permeabilidad a X → el potencial se acerca al potencial de equilibrio de X». No le basta con «sale potasio».
- Razona las corrientes con `I = g·(V_m − E_ion)`: separa siempre lo que hace la conductancia (cuántos canales abiertos) de lo que hace la fuerza impulsora (distancia al potencial de equilibrio).
- Usa ejemplos numéricos inventados sobre la marcha (−55, −50, −45, −40 mV; λ = 0,1 vs 1 mm; pulso de 10 mV ×6).
- **Cómo quiere Javier las explicaciones**: por bloques, uno cada vez, esperando a que diga que lo tiene. Cada bloque dividido en **apartados numerados (2, 2.1, 2.2…) con título y emoticono**, y en cada apartado **un párrafo pequeño (2-4 frases)** con el tono del profesor. Ni listas de frases sueltas ni parrafadas largas.
- **Apuntes**: redactados como apuntes normales, explicando directamente (sin «fijaos», sin «la diapositiva dice», sin «el profesor dijo», sin nombres de compañeros; ver la regla de dic. 2026 más abajo), con preguntas que se responden y ejemplos con números, y que **expliquen cada gráfica/figura** (qué hay en los ejes, qué curva es cada una, en qué fijarse y qué demuestra).
- Dijo explícitamente que **en el examen hay que dibujar bien los pulsos de voltaje y las familias de corrientes** (curvas I/V, conductancias).

## Segunda parte de la asignatura (desde el tema 14): petición de Javier, dic. 2026

Javier irá pasando los temas uno a uno. Para cada tema, lo mismo que en los temas 10–13 («desde cero», con sus transcripciones, marcando lo que no dijo el profesor), y además:
- **Ninguna gráfica sin explicar**: cada gráfica de las diapositivas se explica entera (qué hay en cada eje, qué significa cada curva o tramo, por qué tiene esa forma y qué se pregunta de ella).
- **Dibujos en 3D y lo más realistas posible**: volumen, luz, sombras y perspectiva (proteínas, membranas, células, sinapsis, músculo…), no esquemas planos.
- **Todos los procesos MUY gráficos**: cada proceso contado paso a paso con una secuencia de dibujos (viñetas numeradas), no solo con texto.
- **Lo complejo, todavía más gráfico** (Javier, dic. 2026): las sumaciones y cualquier parte difícil se cuentan en viñetas paso a paso (por ejemplo, la sinapsis en 3D liberando neurotransmisor y cada PPSE montándose sobre el anterior con los números del profesor).
- **Moléculas exactas y realistas** y entender el porqué de cada gráfica, no solo qué contiene.
- Herramientas: `herramientas/dibujos3d.py` (membranas, canales, iones hidratados, neuronas, electrodos) y `herramientas/graficas.py` (gráficas calculadas, fracciones verticales en SVG). Ejemplo completo: `apuntes/tema10/gen_tema10.py`.
- Se mantienen las reglas fijas: fracciones en vertical, nombres completos (tipo + nombre concreto), apuntar a todo lo que salga en las diapositivas, y pasar el PDF por `aligerar_pdf.py`.

## Modelo de apuntes de Javier (copiar exacto)

Sacado de sus apuntes de los Temas 4–8 (PDF). Los apuntes nuevos siguen este modelo (sustituye al formato de los apuntes v1/v2 del Tema 12):

- **Título**: «TEMA N : TÍTULO» en mayúsculas, letra condensada y gruesa (tipo Oswald), negro, seguido de una línea horizontal color tostado.
- **Cada página**: línea tostada fina arriba y abajo; número de página abajo a la izquierda, debajo de la línea.
- **Secciones**: «1.TÍTULO EN MAYÚSCULAS» (número pegado al punto), negrita negra, sans (tipo Lato).
- **Subapartados**: sin número, negrita en color marrón/tostado («Las dos contribuciones al ΔG», «Ejemplo: …»).
- **Texto**: prosa clara, impersonal, interlineado amplio, términos clave en **negrita**; viñetas y listas numeradas para enumeraciones. Referencias a la clase del tipo «el profesor lo preguntó en clase».
- **Fórmulas**: bloque a todo el ancho, fondo beige claro con bordes finos arriba y abajo, fórmula centrada en serif; resultados clave en negrita.
- **Redacción de apuntes normales** (dic. 2026): explicar directamente, como un libro. Nada de «la diapositiva 3 dice…», «fijaos», «mirad», «el profesor dijo…» ni «(diapositiva N)» en los títulos; las ideas del profesor se cuentan en impersonal. Sin «(dibujo mío)» en las figuras. Portada como sus apuntes de Control de Calidad: título, «Biofísica · 2.º curso», nombre y grado, e índice con línea de puntos y número de página.
- **Los apuntes se suben a Wuolah** (dic. 2026): sin recuadro «Cómo están hechos estos apuntes», sin hablar de transcripciones ni de números de clase, sin frases personales a Javier («contestaste tú»). Al principio, un índice de contenidos. Índice minimalista (solo los títulos de los puntos, letra fina, con aire antes del primer punto). Maquetación «cuadriculada» con `herramientas/paginar.js` (lo inserta `maquetar.py`): primera página solo título e índice, cada punto empieza en página nueva y dentro de él las páginas van llenas; ningún párrafo, recuadro, fórmula ni dibujo partido entre dos páginas, títulos nunca solos al pie; si un dibujo no cabe, el hueco se rellena con el texto siguiente y el dibujo pasa arriba de la página siguiente. Todo lo hace `python3 biofisica/herramientas/maquetar.py temaNN_apuntes.html` (después de `fracciones.py`).
- **Peso de los PDF**: después de imprimir un PDF con Chrome, pasarlo siempre por `python3 biofisica/herramientas/aligerar_pdf.py entrada.pdf salida.pdf` (baja a la mitad o menos sin cambiar nada visible; Javier los sube a una IA y los de >10 MB no entran).
- **Fracciones SIEMPRE en vertical** (regla de Javier, dic. 2026: «nunca en horizontal, que si no me lío»): numerador arriba, raya y denominador abajo, también dentro del texto, de los exponentes y de los dibujos. Nada de «a/b» ni «a / b» en una fórmula. Las barras de unidades (kJ/mol, mV/ms), parejas de iones (Na⁺/K⁺) y rótulos (Ag/AgCl, VOLTS/DIV) se quedan como están. Después de generar el HTML de un tema, pasar siempre `python3 biofisica/herramientas/fracciones.py temaNN_apuntes.html` (convierte las del texto en `<span class="fr">` y mete `fracciones.js`, que apila las de los SVG al abrir/imprimir) y revisar a ojo que el numerador y el denominador cogen la expresión entera.
- **Recuadros de aclaración**: fondo beige, borde izquierdo grueso tostado, título en mayúsculas pequeñas tostadas.
- **Diapositivas**: recortadas, centradas, sin pie de foto, justo después del texto que las explica; las gráficas se explican en prosa.
- **Sin emoticonos.** El subrayado amarillo lo pone él a mano; no reproducirlo.
- Lo que no dijo el profesor se marca de forma discreta (recuadro «ESTO NO LO DIJO EN CLASE» o un paréntesis).

## Cobertura de transcripciones por tema (estado final, dic. 2026)

Diapositivas: Temas 4–22 en `temas/`. Javier tiene sus propios apuntes de los Temas 4–8 (PDF, no en el repo).

| Tema | Transcripción |
|---|---|
| 4, 5, 6 | Ninguna |
| 7 Canales iónicos | Completa (`tema07_…`) |
| 8 Energética del transporte | Solo el principio (al final de `tema07_…`) |
| 9 Agua y acuaporinas | Ninguna |
| 10 Propiedades pasivas | Solo el final (repaso en `clase01_…`) |
| 11 Potencial de acción | Completa (clases 01–04) |
| 12 Conducción | Completa (clases 04–06) |
| 13 Integración | Completa (clases 06–08) |
| 14 Comunicación celular | Casi completa (final de clase 08 + principio de clase 09) |
| 15 Sinapsis | Parcial (clase 09: eléctrica, química, neurotransmisores) |
| 16 Mediadores | Fragmento (receptores adrenérgicos, `clase10_FRAGMENTO`) |
| 17 Secreción | Fragmento (sinaptotagmina, SNARE, `clase10_FRAGMENTO`) |
| 18 Células secretoras | Ninguna |
| 19 Músculo esquelético | Dos clases (`tema19_…`) |
| 20 Músculo cardíaco | Fragmentos (anatomía, conducción, canales, acoplamiento E-C). Faltan fases del PA, mecánica, regulación autónoma, ECG |
| 21 Músculo liso | Ninguna |
| 22 Receptores sensoriales | Dos clases parciales (clasificación, adaptación, ojo, fotorreceptores) |

Lo que no tiene transcripción se escribe «como lo explicaría el profesor» y se avisa a Javier antes de hacerlo.

## Problemas resueltos (dic. 2026)
- `problemas/enunciados/`: los boletines de problemas del profesor (temas 5, 6, 8, 10, 11 y 12; 25 problemas).
- `problemas/cuaderno/`: fotos del cuaderno de Javier con sus soluciones (desordenadas).
- `problemas/gen_solucionario.py` → `solucionario_problemas.html` → `Biofisica_problemas_resueltos.pdf`: solucionario ordenado por temas (enunciado, planteamiento, resolución con fracciones verticales y resultado). Todas las cuentas están rehechas y comprobadas; datos de las tablas de las diapositivas (T5: coeficientes de difusión a 20 ºC; T6: K⁺ 5/100, Na⁺ 150/15, Ca²⁺ 2/0,0002, Cl⁻ 150/13 mM).

- **Regla fija de Javier: base eléctrica siempre desde cero.** Cada vez que un apartado de Biofísica entre en electricidad (corriente capacitativa, corriente iónica o de fuga, condensador y capacidad, patch clamp o voltage clamp, amperometría, conductancia, impedancia…), se empieza con una base desde cero aunque ya se haya explicado en otro tema y resulte repetitivo: qué es corriente y voltaje, la membrana como condensador (C proporcional a la superficie), la corriente capacitativa (solo mientras cambia el voltaje), la corriente iónica (ley de Ohm), cómo se leen las gráficas de fijación de voltaje (arriba el voltaje impuesto, abajo la corriente medida; hacia arriba sale, hacia abajo entra), y cada gráfica explicada paso a paso, de izquierda a derecha. Vale para los apuntes, el chat y los repasos. Modelo: apartado 4 del tema 17.
