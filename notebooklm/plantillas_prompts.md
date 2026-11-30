# Plantillas de prompt para Resúmenes en vídeo

Rellena lo que va entre `[corchetes]`. Se pegan en el cuadro **«¿En qué debería centrarse…?»** del lápiz ✏️ de la tarjeta «Resumen en vídeo». Método detallado en `guia_notebooklm.md` §4.

---

## A. Explicativo de un apartado (la plantilla base)

**Ajustes:** Formato **Explicativo** · Idioma **Español** · Estilo **Pizarra** (o Personalizado, plantilla F) · Fuentes: solo `[documento-fuente del apartado]`.

```
Público: estudiante de 1.º de Bioquímica que ya ha visto [tema] en clase pero al que le cuestan los ejercicios.
Objetivo: que al terminar sepa [resultado concreto, p. ej. "calcular la molaridad a partir del % en masa y la densidad"].
Alcance: usa SOLO la fuente "[nombre]". Céntrate en [apartado]. No hables de [lo que sobra].
Estructura:
1. Gancho: una pregunta del tipo "[pregunta]" .
2. La idea clave explicada con palabras sencillas, definiendo [términos de clase].
3. La fórmula [fórmula] en pantalla, explicando qué es cada letra y sus unidades.
4. El ejemplo de la fuente "[ejemplo]" resuelto paso a paso: un paso por diapositiva, con la operación escrita.
5. Los errores típicos que menciona la fuente.
6. Resumen en 3 ideas.
En pantalla: escribe las fórmulas, unidades y números exactamente como aparecen en la fuente, una ecuación por diapositiva y con texto grande.
Fidelidad: no inventes datos, ejemplos ni aplicaciones que no estén en la fuente.
Tono: español de España, cercano, como un profesor en clase que pregunta y responde ("¿y esto por qué?", "fijaos").
```

## B. Breve (píldora de repaso)

**Ajustes:** Formato **Breve** · Español · Estilo Pizarra o Clásico · Fuentes: documento del tema o del apartado.

```
Repaso exprés de [apartado/tema] para la víspera del examen.
Solo las [3] ideas que más caen en examen: [idea 1], [idea 2], [idea 3].
Para cada una: la frase clave y la fórmula en pantalla, tal cual está en la fuente.
Termina con el error más típico que hay que evitar.
Español de España, ritmo ágil, sin introducciones ni historia.
```

## C. Ejercicio resuelto tipo examen

**Ajustes:** Explicativo · Español · Pizarra · Fuente: documento con el enunciado y la solución del profesor.

```
Resuelve paso a paso el problema "[nombre/año del examen]" de la fuente, como lo haría el profesor en clase.
1. Lee el enunciado y subraya en pantalla los datos y lo que piden.
2. Di qué tipo de problema es y cómo se reconoce.
3. Plantea la reacción ajustada.
4. Cada cálculo en una diapositiva: operación, resultado y unidades.
5. Comprueba si el resultado tiene sentido.
6. Resume la "receta" para cualquier problema de este tipo.
Usa exactamente los números y la solución de la fuente; no cambies ningún dato ni redondeo.
Español de España.
```

## D. Repaso de todo un tema (mapa)

**Ajustes:** Explicativo · Español · Clásico · Fuentes: los documentos de todos los apartados del tema.

```
Vídeo de repaso del Tema [N] para alguien que ya lo ha estudiado.
Primero, un mapa del tema: los [n] apartados y cómo se conectan.
Después, para cada apartado: idea clave, fórmula principal y el tipo de ejercicio que cae.
No resuelvas ejercicios completos; solo indica qué hay que hacer.
Termina con una lista de comprobación "¿sé hacer…?".
Español de España.
```

## E. Comparación (dos conceptos que se confunden)

```
Compara [concepto A] y [concepto B], que se confunden mucho.
Pon en pantalla una tabla de dos columnas: definición, fórmula, unidades, cuándo se usa, ejemplo de la fuente.
Termina con una pregunta trampa típica y su respuesta.
Español de España. Usa solo la fuente.
```

## F. Estilo visual personalizado (cuadro de estilo «Personalizado»)

Para que los vídeos se parezcan a los apuntes de Javier (verde/morado):

```
Diapositivas limpias de pizarra blanca, fondo blanco o crema claro. Títulos en verde oscuro, resaltados y fórmulas importantes en morado. Dibujos de laboratorio sencillos con trazo negro (matraces, buretas, vasos). Texto grande y legible, pocas palabras por diapositiva. Sin personajes ni decoración innecesaria.
```

## G. Cinemático (si hay acceso: solo inglés, plan Ultra)

```
Audience: first-year biochemistry student. Topic: [topic], using ONLY the source "[name]".
Tell it as a short visual story: start with [real-life hook from the source], then show at molecular level what happens in [process].
Keep every formula, number and unit exactly as written in the source. Do not invent facts.
End with the 3 key ideas on screen.
```

## H. Comprobación previa en el chat (no gasta vídeos)

Pegar en el chat del cuaderno antes de generar:

```
Antes de hacer un resumen en vídeo, escribe el guion diapositiva a diapositiva (texto que se verá en pantalla + lo que diría el narrador) de un vídeo con estas instrucciones: [pegar el prompt].
```

Si el guion falla (datos inventados, fórmulas mal, se va de tema), se corrigen las fuentes o el prompt **antes** de generar.
