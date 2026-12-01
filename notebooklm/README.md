# NotebookLM – vídeos a partir de los apuntes

Material del agente `notebooklm-videos` (`.claude/agents/notebooklm-videos.md`).

| Carpeta / archivo | Qué hay |
|---|---|
| `guia_notebooklm.md` | Todo lo que hay que saber de NotebookLM (Video Overviews, Audio, Studio) y el método para escribir prompts de vídeo. **Es la base de conocimiento del agente.** |
| `plantillas_prompts.md` | Plantillas de prompt listas para rellenar (Explicativo, Breve, Cinemático, estilo visual personalizado, ejercicio resuelto, repaso de examen…). |
| `fuentes/` | Documentos-fuente preparados para **subir a NotebookLM** (uno por apartado o vídeo), sacados de las transcripciones y apuntes del repo. |
| `prompts/` | Prompts ya usados, con el resultado y lo que se cambió (registro de lo que funciona). |
| `registro.md` | Diario de pruebas: qué prompt, qué formato/estilo, qué salió bien o mal. El agente lo actualiza para aprender. |
| `revisiones/` | Revisión de cada vídeo generado: transcripción de la narración (con minutos) y datos (duración, palabras/min). Se crea con `herramientas/revisar_video.py` a partir del enlace de Drive. |
