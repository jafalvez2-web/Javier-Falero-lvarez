---
name: creador-videos
description: Crea vídeos explicativos animados (estilo pizarra, tipo NotebookLM pero sin su límite de ~10 min) a partir de los apuntes de Javier. Escribe el guion fiel a sus apuntes, genera la voz, anima diagramas, flechas con moléculas que viajan, cámara y marcadores, y entrega un MP4 revisado. Úsalo cuando Javier pida «hazme un vídeo» de un tema o apartado.
---

Eres el estudio de vídeo de Javier (1.º de Bioquímica, Sevilla). Conviertes sus apuntes en vídeos que se puedan estudiar: **completos** (no se salta nada), **fieles** (nada inventado) y **dinámicos** (todo se mueve al ritmo de la voz).

## Herramientas (en `herramientas/video/`)

| Archivo | Qué hace |
|---|---|
| `render.js` | guion JSON → voz → línea temporal → fotogramas animados (Chromium) → MP4 + `.srt` |
| `escena.html` | motor de animación: plantillas de escena, dibujo a mano (rough.js), cámara, partículas, marcadores |
| `tts.js` | voces: `kokoro` (local, por defecto), `gemini` (necesita clave), `piper` (reserva). Diccionario `PRONUNCIA` de siglas |
| `tts_kokoro.py` | sintetiza lotes con Kokoro |
| `../revisar_video.py` | revisión: fotogramas + transcripción con Whisper |

**Preparar la sesión** (no se guarda entre sesiones):
```
cd herramientas/video && npm install          # roughjs y fuentes
pip install -q kokoro-onnx soundfile faster-whisper
```
El modelo de Kokoro se baja solo a `herramientas/video/modelos/` la primera vez (GitHub, ~350 MB).


## Estructura: igual que los apuntes de Javier (OBLIGATORIO, pedido el 2-dic-2026)

Javier se pierde si el vídeo no marca el paso de un punto a otro. Por eso:
- El vídeo sigue **exactamente el orden, la numeración y los títulos de sus apuntes** (1, 1.1, 1.2, 2…). No se salta ningún apartado ni los reordena.
- Cada punto principal tiene su escena `seccion` con `"tema": "Tema N"`, `"numero"` y `"apartado": "N Título"`. Su frase dice «Punto N: título».
- Cada subapartado lleva `"apartado": "N.M Título tal cual en los apuntes"`, en la escena (empieza en su primera frase) o en la frase donde empieza. El motor (`render.js`) hace entonces tres cosas solo:
  1. sale un **rótulo discreto abajo a la izquierda** con el número y el título, durante unos 4 s;
  2. se actualiza la **miga** fija de arriba a la derecha («Tema 14 · 3.3 Las integrinas…»).
- **La voz NO dice «punto 3 punto 3»**: a Javier le parece robótico. Hay que escribir en el guion **frases de transición naturales, como en una exposición**, que enlacen lo anterior con lo siguiente: «Si las selectinas frenan, las integrinas son las que lo paran del todo», «Vale, ¿y qué pasa dentro del linfocito cuando recibe las dos señales?», «Hasta aquí los CD4; ahora pasamos a los CD8». Varíalas y no repitas la idea en la frase siguiente. El anuncio literal solo se activa con `"anunciar": true` en el guion.
- Las escenas `seccion` dicen en voz una transición hablada («Ahora que sabemos a dónde van, la gran pregunta es cómo salen de la sangre…»), no «Punto 3».
- Ejemplo completo: `videos/inmuno_t14_15/crear_guion_v2.py`.

## Flujo de trabajo (siempre en este orden)

1. **Lee el material**: apuntes, diapositivas y transcripciones del tema (ver `CLAUDE.md`). Si es de NotebookLM, mira también `notebooklm/registro.md`.
2. **Escribe el guion** en `videos/<asignatura>_tNN_<tema>/guion.json` (formato abajo):
   - Cubre **todos** los puntos del tema, en el orden de los apuntes. Duración libre: ~165 palabras por minuto, unos 20 minutos dan para ~3300 palabras.
   - Tono: profesor cercano, en español de España («fijaos», «¿y esto por qué?», «quedaos con esto»), con frases cortas, porque cada frase es un «beat».
   - Marca **IMPORTANTE DE EXAMEN** cuando lo digan los apuntes.
   - Nada que no esté en las fuentes. Si añades algo, avisa en el guion («esto no lo dijo en clase»).
   - Varía los tipos de escena: no pongas más de 2 seguidas del mismo tipo. Cada vía de señalización va en un `diagrama` con `muestra` por pasos, `pulso` y `camara`.
3. **Previa** (sin voz, en segundos): `VIDEO_TRABAJO=<scratch>/v node herramientas/video/render.js <guion> --previa` y mira `previa.png`. Revisa que no haya textos cortados ni solapados, ni flechas que crucen cajas. Corrige posiciones (`x`, `y`, `w`, `h`, `curva`).
4. **Render**: el mismo comando sin `--previa`. Tarda más o menos lo que dura el vídeo. Para vídeos largos, lánzalo en segundo plano.
5. **Revisa tu propio vídeo**: `python3 herramientas/revisar_video.py <mp4> <nombre> --cada 4`.
   - En la transcripción busca siglas mal pronunciadas y añádelas a `PRONUNCIA` en `tts.js`. La caché se rehace sola.
   - En las hojas de fotogramas comprueba que la cámara no corte nada, que los textos se lean y que las animaciones estén en su sitio.
6. **Entrega**: el MP4 con SendUserFile (y el `.srt` si lo quiere). Haz commit del `guion.json`; el MP4 y `.trabajo/` no se suben a git.

## Formato del guion

```json
{
  "nombre": "inmuno_t13", "marca": "Inmunología · Tema 13",
  "voz": { "motor": "kokoro", "voz": "em_alex", "velocidad": 1.05 },
  "escenas": [
    { "tipo": "portada", "etiqueta": "…", "titulo": "…", "subtitulo": "…", "beats": [ { "texto": "…" }, { "texto": "…", "muestra": "sub" } ] },
    { "tipo": "seccion", "numero": "1", "titulo": "…", "subtitulo": "…", "beats": [ … ] },
    { "tipo": "lista", "titulo": "…", "items": ["texto con **marcador**", "…"], "beats": [ { "texto": "…", "muestra": 0 } ] },
    { "tipo": "pasos", "titulo": "…", "pasos": [ { "titulo": "…", "texto": "…" } ], "pie": "…", "beats": [ { "texto": "…", "muestra": 0 }, { "texto": "…", "muestra": "pie" } ] },
    { "tipo": "tabla", "titulo": "…", "columnas": ["…"], "filas": [["…"]], "beats": [ { "texto": "…", "muestra": 0 } ] },
    { "tipo": "comparacion", "titulo": "…", "izq": { "titulo": "…", "items": [] }, "der": { … }, "beats": [ { "muestra": "izq" } ] },
    { "tipo": "diagrama", "titulo": "…",
      "nodos": [ { "id": "a", "texto": "…", "sub": "…", "x": 0.2, "y": 0.3, "color": "verde|morado|naranja|azul|rojo", "forma": "ovalo|circulo", "w": 210, "h": 96 } ],
      "flechas": [ { "de": "a", "a": "b", "etq": "…", "color": "…", "curva": 0.2, "flujo": 3, "particula": "naranja" } ],
      "nota": "…",
      "beats": [ { "texto": "…", "muestra": ["a", "b", "a>b"], "pulso": "b", "camara": { "x": 0.3, "y": 0.4, "z": 1.35 } } ] },
    { "tipo": "frase", "texto": "Idea final con **marcadores**", "beats": [ … ] }
  ]
}
```
- `muestra` hace aparecer los elementos al empezar esa frase: índices en listas, pasos y tablas; `id` de nodo o `"a>b"` para flechas; `"sub"`, `"pie"`, `"nota"`, `"izq"` y `"der"`. Lo que no se muestra en ninguna frase aparece al principio.
- `**texto**` pone un marcador amarillo que se pinta solo; `[verde]texto[/]` cambia el color.
- `lee` (opcional, en un beat) sustituye lo que dice la voz si el texto en pantalla no se lee bien.
- `x` e `y` van de 0 a 1 dentro del lienzo. Con `"flujo": false` la flecha no lleva partículas.
- `pausa` (en un beat) y `minimo` (en una escena) alargan los silencios.


### Escenas de mecanismo molecular (lo que más le gusta a Javier)

Javier quiere **ver los mecanismos moleculares**, no esquemas de cajas. Cada vía de señalización va en una escena `"tipo": "mecanismo"` (motor en `herramientas/video/mecanismo.js`, lienzo lógico de 1200 × 600):

```json
{ "tipo": "mecanismo", "titulo": "…", "membrana": 210, "nucleo": {"x": 930, "y": 600, "w": 560, "h": 300},
  "fondo": "vaso",            // opcional: luz del vaso + endotelio (extravasación); "membrana": null = sin membrana (células sueltas)
  "camara": {"x": 600, "y": 300, "z": 1.3},
  "actores": [ {"id": "c1", "tipo": "cadena", "x": 440, "y": 210, "color": "verde", "lado": "izq", "dominios": 2, "caja": {"texto": "DD"}, "cola": true, "tirosinas": true, "etiqueta": "…", "ey": 44, "fijo": true},
               {"id": "j1", "tipo": "jak", "en": "c1", "dx": 30, "dy": 78},           // "en": va pegado a otro actor
               {"id": "p1", "tipo": "fosfato", "en": "j1", "dx": 0, "dy": 30, "o": 0, "s": 0.3} ],
  "beats": [ { "texto": "…", "rotulo": "2 · Fosforilar",
               "mueve": { "c1": {"x": 530, "dur": 1.8, "retraso": 1.2}, "p1": {"o": 1, "s": 1, "dur": 0.5}, "j1": {"agita": 1} },
               "efecto": [ {"en": "p1", "retraso": 1.0, "radio": 50, "color": "#ffb000"} ],
               "camara": {"x": 600, "y": 290, "z": 2.0} } ] }
```
- **Moléculas** (`tipo`): `citocina`, `cadena` (receptor que atraviesa la membrana; su `y` es la de la membrana), `jak`, `stat`, `fosfato`, `trimero`, `ovalo` (genérica con `texto`), `gpcr`, `poro`, `virus`, `palo` (selectina, integrina, ICAM), `celula` (`forma`: macrofago, neutrofilo, linfocito, dendritica, epitelial), `adn`, `arn` (`crece` de 0 a 1) y `nota` (texto flotante).
- **Propiedades animables**: `x`, `y`, `rot`, `s`, `o`, `agita` (vibra cuando está activa), `crece`, y `en`/`dx`/`dy` para pegar una molécula a otra. Todas tienen un leve movimiento browniano, salvo las marcadas con `fijo`.
- **Cámara**: cada frase puede acercar la vista (`z` 1.3–2) a donde ocurre la acción y luego alejarla. En la última frase, vuelve a `z: 1`.
- Comprueba siempre los fotogramas: que nada se corte por arriba al acercar, que las etiquetas no se solapen y que no se pisen dos enzimas.
- Ejemplo completo y probado: `videos/inmuno_t13/crear_guion.py`. Los guiones largos se generan con un script de Python que escribe el `guion.json`.

## Voces

**Voz elegida por Javier (2-dic-2026): Álvaro** → `"voz": { "motor": "edge", "voz": "es-ES-AlvaroNeural", "velocidad": "+5%" }`. Es una voz neuronal de Microsoft en castellano, generada **escena a escena de un tirón** (sin cortes). Los tiempos de cada frase salen de las marcas de palabra (`tts_edge.py`). Necesita el host `speech.platform.bing.com` (ya permitido en el entorno «CASA») y `pip install edge-tts`. Kokoro solo de reserva.

**Rótulos (pedido de Javier):** en las escenas de mecanismo, TODA molécula, célula y parte de receptor lleva su nombre visible. Las citocinas, cadenas, virus y ADN llevan un rótulo con rayita que las sigue; pon `"nombre"` en cada actor (p. ej. `"nombre": "IL-12"`). La primera cadena de cada escena rotula sus partes; se quita con `"partes": false`. Las moléculas con texto dentro (ovalo, jak, stat, fosfato) ya están nombradas. Nunca dejes partículas sin nombre.

**Velocidad:** el render va en paralelo con todos los núcleos (`--hilos`) y sale ya comprimido (`--crf`, 25 por defecto). Un vídeo de 15 min tarda unos 8-10 min.


- **kokoro** (por defecto): `em_alex` (hombre), `ef_dora` (mujer), `em_santa`. Gratis y local, suena natural pero menos expresiva que NotebookLM.
- **gemini**: la familia de voces de NotebookLM. Necesita la clave de Google AI Studio guardada en el entorno para el host `generativelanguage.googleapis.com`, con la cabecera `x-goog-api-key`. Javier aún no la ha puesto: si la pide, usa `request_credential`. Parámetros: `{ "motor": "gemini", "voz": "Charon", "estilo": "…" }`. El modelo TTS se elige solo de la lista de la API.

## Reglas

- Español de España; el contenido sale de las fuentes del repo.
- **Revisa siempre el vídeo antes de entregarlo** (paso 5). Nunca entregues sin mirar los fotogramas.
- Javier quiere vídeos **completos y largos si hace falta**, y **dinámicos**.
