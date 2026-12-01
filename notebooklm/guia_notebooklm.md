# Guía completa: NotebookLM y prompts para vídeos

Base de conocimiento del agente `notebooklm-videos`. Recopilada el **30-nov-2026** a partir del blog oficial de Google, la ayuda de NotebookLM (citada en prensa) y guías de terceros. Las fuentes están al final.

> ⚠️ **NotebookLM cambia cada pocas semanas.** Google está renombrando el producto a **«Gemini Notebook»** en algunas cuentas, y los nombres de los formatos varían según la fuente. Si Javier ve en pantalla algo distinto de lo que pone aquí, **manda lo que él ve**: se corrige esta guía y se anota en `registro.md`.

---

## 1. Qué es NotebookLM (lo mínimo)

- Es un **cuaderno de IA anclado a tus fuentes**. Subes documentos (PDF, Google Docs/Slides, texto pegado, webs, vídeos de YouTube, audio) y todo lo que genera sale **de esas fuentes**, no de internet.
- Panel izquierdo: **Fuentes**. Las casillas marcadas son las que se usan en cada generación. **Desmarcar fuentes es la forma más potente de enfocar un vídeo.**
- Panel central: **Chat** con citas a las fuentes.
- Panel derecho: **Studio**, donde se crean los productos: Resumen en audio (*Audio Overview*), **Resumen en vídeo (*Video Overview*)**, Mapa mental, Informes, Tarjetas (*flashcards*), Cuestionarios (*quiz*), Infografía y Presentación (según la cuenta).
- Se pueden crear **varios vídeos en el mismo cuaderno** (por ejemplo, uno por apartado del tema), cada uno con su prompt.

## 2. Resumen en vídeo (*Video Overview*)

Crea un vídeo **narrado con diapositivas o animaciones generadas por IA**: saca imágenes, diagramas, citas y números de tus fuentes y los pone en pantalla mientras una voz explica.

### 2.1 Cómo se crea

1. Marca solo las fuentes que quieres que entren.
2. En Studio, pulsa el **lápiz (✏️) de la tarjeta «Resumen en vídeo»** para personalizarlo (si pulsas la tarjeta directamente, genera con los ajustes por defecto).
3. Elige **formato**, **idioma**, **estilo visual** y escribe el **prompt de enfoque** (*«¿En qué debería centrarse…?»*).
4. Genera. **Puede tardar bastante (a veces más de 30 min)**; se puede cerrar la pestaña.
5. Para ver qué prompt se usó en un vídeo ya hecho: menú **⋮** junto al vídeo → **«Ver prompt personalizado»**.
6. El vídeo se reproduce, se descarga (MP4) y se comparte desde el mismo menú.

### 2.2 Formatos

| Formato | Para qué | Notas |
|---|---|---|
| **Explicativo** (*Explainer*) | Vídeo estructurado y completo para **entender a fondo** | Varios minutos. Es el bueno para estudiar un apartado. |
| **Breve** (*Brief*) | Vídeo **corto** con las ideas clave | ~1-2 min. Para repaso rápido o «píldora» antes del examen. En algunas cuentas aparece como **Corto** (*Short*). |
| **Cinemático** (*Cinematic*) | Vídeo **inmersivo con animación fluida** y narrativa (usa Gemini 3 + Nano Banana Pro + Veo 3) | Lanzado el 4-mar-2026. Al lanzarse: **solo en inglés**, solo **+18** y solo plan **Google AI Ultra**; límite diario bajo (prensa: ~20/día en Ultra). Comprobar si Javier tiene acceso. Los estilos visuales de abajo no se aplican a este formato. |

### 2.3 Estilos visuales (Explicativo y Breve)

Generados con **Nano Banana** (el modelo de imagen de Gemini):

- **Automático** (NotebookLM elige)
- **Clásico** (*Classic*): diapositivas limpias tipo presentación
- **Pizarra** (*Whiteboard*): dibujos a mano tipo pizarra blanca → **muy bueno para química** (reacciones, esquemas, pasos)
- **Acuarela** (*Watercolor*)
- **Retro** (*Retro Print*)
- **Patrimonio** (*Heritage*)
- **Papercraft** (recortes de papel)
- **Kawaii**
- **Anime**
- **Personalizado** (*Custom*): describes tú el aspecto (paleta de colores, tipo de dibujo, fondo, tipografía). Ver plantilla en `plantillas_prompts.md`.

### 2.4 Idioma

Explicativo y Breve admiten **español** (y muchos otros idiomas): se elige en el desplegable. El Cinemático, al lanzarse, solo en inglés. **Elegir «Español (España)» si aparece**, y además pedirlo en el prompt («narración en español de España») porque a veces mezcla acentos o deja términos en inglés.

### 2.5 Límites

- Hay un **número máximo de vídeos al día**, que depende del plan (gratis, Google AI Pro, Ultra). Las cifras cambian: mirar la página «Upgrade NotebookLM» de la ayuda. Por eso **cada generación cuenta**: el prompt hay que tenerlo bien antes de pulsar.
- No se puede editar un vídeo ya hecho: se cambia el prompt, las fuentes o el estilo y **se regenera**.
- Google avisa: los vídeos **pueden tener errores, fallos visuales u omisiones**. En química es típico: fórmulas mal escritas, subíndices perdidos, signos o unidades cambiados, flechas de equilibrio mal dibujadas. **Siempre se revisa contra los apuntes.**

## 3. Cómo «piensa» el generador (para escribirle bien)

1. **Primero lee las fuentes marcadas**, luego el prompt. El prompt **dirige**, pero **no añade contenido**: si algo no está en las fuentes, el vídeo no lo dirá (o se lo inventará). → Lo que quieras en el vídeo tiene que estar **escrito en una fuente**.
2. Hace un **guion** y después las **diapositivas**. Las imágenes las dibuja la IA a partir del guion: cuanto más concreto sea lo que pides que se vea, mejor.
3. Con demasiadas fuentes o temas, **resume en plano** y se queda en generalidades. **Un vídeo = una idea** (un apartado, un tipo de problema).
4. Copia el **tono** que le pidas y respeta bastante bien **la estructura numerada** que le des.
5. Las **ecuaciones en LaTeX** (`\frac{}`) las lee mal. En las fuentes conviene escribir las fórmulas **en texto plano y con palabras** además del símbolo: «M = n / V (molaridad = moles de soluto entre litros de disolución)».

## 4. El método: prompt de enfoque en 8 piezas

El prompt de enfoque es **un briefing de director**. Orden recomendado (no hace falta usar todas, pero cuantas más, más control):

1. **Público y punto de partida**: «Estudiante de 1.º de Bioquímica que ya ha visto el tema en clase pero le cuestan los ejercicios».
2. **Objetivo concreto** (un resultado medible): «Al terminar debe saber resolver un problema de reactivo limitante de principio a fin».
3. **Alcance**: qué fuentes/apartados **sí** y qué **no** («Usa solo el apartado 7.3. No hables de redox»).
4. **Estructura numerada** con lo que va en cada parte (gancho → idea → ejemplo → errores típicos → resumen).
5. **Qué debe verse en pantalla**: «En cada paso muestra la ecuación escrita completa», «dibuja la bureta y el matraz», «tabla inicial/cambio/equilibrio».
6. **Fidelidad**: «No inventes datos ni ejemplos que no estén en las fuentes. Mantén las fórmulas, unidades y cifras exactamente como están escritas. Si algo no está en las fuentes, no lo menciones».
7. **Tono e idioma**: «Español de España, cercano, como un profesor que pregunta y responde ("¿y esto por qué?", "fijaos")».
8. **Cierre**: «Termina con un resumen de 3 ideas y una pregunta tipo examen para pensar (sin resolverla / resolviéndola)».

### Reglas de oro

- **Concreto > general.** «Explica la molaridad» es malo; «Explica cómo pasar de % en masa y densidad a molaridad con el ejemplo del HCl de la fuente» es bueno.
- **Una idea por vídeo.** Mejor 4 vídeos Breves/Explicativos por apartado que uno de todo el tema.
- **Di lo que NO quieres** (historia, aplicaciones industriales, otros temas).
- **Nombra los ejemplos de la fuente** por su nombre para que los use.
- **Pide pasos numerados** en los ejercicios y que cada paso se vea en pantalla.
- **Pide la terminología de clase** (los términos que usa el profesor) y que la defina al usarla.
- **Cambia una sola cosa** entre una generación y la siguiente (público, alcance, formato o estilo) y apunta el resultado en `registro.md`.
- Javier prefiere **un solo vídeo largo y completo por tema** antes que varios cortos.
- Para comprobar si un vídeo saldrá bien **antes de gastar una generación**: pregunta en el chat del cuaderno «Haz el guion, apartado por apartado, de un vídeo que…» con el mismo prompt. Si el guion del chat es malo, el vídeo también lo será; corrige fuentes/prompt.

- ⚠️ **Corregido el 01-dic-2026 tras 4 pruebas:** el Explicativo no pasa de ~10 min y NO sigue un guion largo subido como fuente; SÍ sigue la lista de secciones del prompt. Así que la forma de controlar el contenido es **listar 6-8 secciones en el prompt** (y dividir el tema en varios vídeos si hace falta). La regla de abajo solo vale si la lista del prompt es de ejemplos, no de secciones.
- **No enumeres contenidos en el prompt** («explica X, Y y Z»): NotebookLM convierte esa lista en el índice del vídeo e ignora lo demás. Pon el temario en un PDF-guion y que el prompt diga «sigue el guion».
- **La duración la marca el prompt.** Si pides «X segundos por punto» o «ritmo ágil», lo acorta (probado: 7 min). Para un vídeo largo, pídelo explícitamente («vídeo largo, ~20 min, no resumas ni agrupes») y no pongas tiempos. Comprobar en el lápiz ✏️ si hay opción de duración (en audio existe: Más corto / Predeterminado / Más largo).
- **Capacidad real de un Explicativo** (probado): ~9 min, ~6 secciones, ~20 diapositivas, ≈12-16 puntos. Más contenido = varios vídeos.

### Errores típicos

| Síntoma | Causa | Arreglo |
|---|---|---|
| Vídeo genérico, sin ejemplos | Demasiadas fuentes o prompt vago | Desmarca fuentes; nombra el ejemplo concreto |
| Fórmulas mal en pantalla | LaTeX en la fuente / fórmulas largas | Fuente en texto plano; pedir «una ecuación por diapositiva, tal cual está en la fuente» |
| Inventa datos | Le falta información | Mete los datos en una fuente; añade la regla de fidelidad |
| Mezcla temas | Fuentes de varios temas marcadas | Un cuaderno por tema o desmarcar |
| Demasiado largo/superficial | Formato no adecuado | Breve para ideas clave; Explicativo para un solo apartado |
| Términos en inglés | Idioma no fijado | Idioma en el desplegable + pedirlo en el prompt |
| Dibujos poco claros | Estilo artístico (acuarela, anime…) | Pizarra o Clásico, o Personalizado con «fondo blanco, trazos limpios, texto grande» |

## 5. Preparar las fuentes (lo que más mejora el vídeo)

El agente prepara en `notebooklm/fuentes/` un documento por vídeo con esta forma:

1. **Título y objetivo** del vídeo.
2. **Contenido** del apartado, sacado de las transcripciones del profesor (marcando lo que dijo en clase) y de las diapositivas.
3. **Fórmulas en texto plano** y explicadas con palabras.
4. **Ejemplo resuelto** paso a paso con números (los del profesor o de exámenes).
5. **Errores típicos** que el profesor avisó.
6. **Guion sugerido** (opcional): partes del vídeo. NotebookLM lo tiene en cuenta como una fuente más.

Formato: **entregar siempre en PDF** (y además .txt). Lección del 30-nov-2026: NotebookLM no le dejó a Javier subir el `.md`. Alternativa: copiar el texto y pegarlo en «Añadir fuente → Texto copiado». Los PDF de apuntes del repo también valen, pero son largos: mejor el documento-fuente corto + el PDF desmarcado como respaldo.

## 6. Otros productos de Studio (para combinar)

- **Resumen en audio**: tipo pódcast con dos voces. Formatos: *Deep Dive* (a fondo), *Brief* (breve), *Critique* (crítica), *Debate*. También tiene prompt de enfoque y longitud. Tiene **modo interactivo** (puedes interrumpir y preguntar).
- **Mapa mental**, **Informes** (guía de estudio, resumen), **Tarjetas** y **Cuestionarios** (se puede pedir dificultad y tema), **Infografía** y **Presentación** según cuenta.
- Flujo de estudio recomendado por tema: vídeo Explicativo por apartado → vídeo Breve de repaso del tema → cuestionario → tarjetas de fórmulas.

## 7. Fuentes consultadas (30-nov-2026)

- Google Blog – [What's new in NotebookLM: Video Overviews and an upgraded Studio](https://blog.google/technology/google-labs/notebooklm-video-overviews-studio-upgrades/) (jul-2025)
- Google Blog – [Video Overviews get a major upgrade with Nano Banana](https://blog.google/technology/google-labs/video-overviews-nano-banana/) (oct-2025: Explainer/Brief, estilos)
- Google Blog – [Generate your own Cinematic Video Overviews](https://blog.google/innovation-and-ai/products/notebooklm/generate-your-own-cinematic-video-overviews-in-notebooklm/) (mar-2026)
- Ayuda de Google – [Generate Video Overviews](https://support.google.com/notebooklm/answer/16454555) y [Upgrade NotebookLM](https://support.google.com/notebooklm/answer/16213268) (no se pudieron abrir desde la nube; datos tomados de citas)
- [9to5Google – estilos](https://9to5google.com/2025/10/13/notebooklm-video-overviews-styles/), [MacRumors – Cinematic](https://www.macrumors.com/2026/03/05/notebooklm-now-creates-cinematic-video-overviews/)
- Guías de terceros: [Coursiv](https://coursiv.io/blog/notebooklm-video-overview), [Lilach Bullock](https://www.lilachbullock.com/notebooklm-video-overview/), [Readray](https://readray.ai/en/notes/notebooklm-practical-usage-guide-20260203/customize-notebooklm-video-overviews), [Yale Poorvu Center](https://poorvucenter.yale.edu/resource/notebooklm-for-audiovideo-overviews)
