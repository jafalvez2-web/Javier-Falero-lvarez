# Registro de pruebas con NotebookLM

Cada vez que Javier genere un vídeo y cuente qué tal salió, se apunta aquí. Es lo que permite que el agente **aprenda** qué funciona con sus apuntes.

| Fecha | Tema / apartado | Formato · estilo | Prompt (archivo) | Qué salió bien | Qué salió mal | Cambio para la próxima |
|---|---|---|---|---|---|---|
| 30-nov-2026 | Inmuno T13 (todo el tema) | Explicativo · Pizarra | `prompts/inmuno_tema13.md` v1, opción A | 9 min 15 s. Esquemas claros y correctos: JAK-STAT, Fas/DISC, inflamasoma canónico/no canónico, IL-1R (MyD88→IRAK→TRAF6→TAK1→NF-κB/AP-1), extravasación (rodar→CXCL8/CXCR1/2→LFA-1/ICAM-1→diapédesis CD31), frenos, cierre «habla, escucha, viaja, se frena» | Estructura = las 6 vías que nombraba el prompt, no los 51 puntos del guion. Faltan: receptor IL-2 y afinidades, X-SCID, IL-6 trans-señalización, IL-12, IFN I/II/III, IL-10 en detalle, TNF según dosis, CD40L/BAFF, IL-17/IL-25, quimiocinas (familias, receptores), clasificación funcional, casos. TNFR1 solo con iconos (calavera/escudo), sin complejo I/II. Pocas diapositivas (~20) que duran 30-60 s. «Caspasa-4/5/11» (la 11 es de ratón). Figura del IL-1R ilegible en un recuadro negro | 4 vídeos, un PDF de guion por vídeo; el prompt ya no nombra vías |

## Lecciones aprendidas

- **NUNCA poner límites de tiempo ni «ritmo ágil» en el prompt.** v3 pedía «16 puntos, ~30 s por punto, ritmo ágil, nada de introducción» → el vídeo bajó a 7 min (16×30 s = 8 min: NotebookLM obedeció). Javier quiere vídeos largos y completos (le da igual que duren 20 min). Pedir lo contrario: «vídeo largo, cada punto con su diapositiva, sin resumir ni agrupar».

- **Ritmo de la narración (medido): ~1500 palabras en 9 min (~165 palabras/min).** Un guion de 16 puntos deja ~90 palabras de narración por punto.
- La narración del v1 confirma que siguió el índice del prompt al pie de la letra («nuestro mapa mental: fundamentos, JAK-STAT, TNFR1 y Fas, inflamasoma, IL-1R, extravasación y frenos»). Gastó ~1 min en introducción retórica (mito, gran pregunta) y cerró con una pregunta inventada sobre autoinmunidad.
- Errores de la narración v1: «NF kappa beta» (es kappa B); «caspasas 4, 5 u 11» (la 11 es de ratón); «IL-10 y TGF-β suprimen la respuesta de golpe» (los apuntes: la IL-10 limita sin apagar del todo); se olvida la familia IL-17R al listar receptores.

- **Javier prefiere pocos vídeos** (no tiene tiempo para 4 por tema). Por defecto: 1 vídeo por tema con un guion de ~16 puntos agrupados (una diapositiva y ~30 s por punto); dividir solo si lo pide.

- **Si el prompt nombra una lista de cosas, NotebookLM la usa como índice** del vídeo y se salta el resto de las fuentes. No enumerar contenidos en el prompt: que remita al guion.
- **Un Explicativo dura ~9 min y da para ~6 secciones y ~20 diapositivas.** Para un tema entero de ~50 puntos hacen falta ~4 vídeos (≈12-16 puntos por vídeo).
- Las figuras del libro (Abbas) las mete tal cual, en inglés; las vías las redibuja en pizarra con pasos y quedan bien.


## Pendiente de probar
- 01-dic-2026 · v3 (16 puntos, «30 s por punto») → 7 min, más corto que v1. Ahora v4: guion completo de 51 puntos + prompt que pide vídeo largo (~20 min) sin agrupar. Esperando resultado.
- 30-nov-2026 · Lección: NotebookLM no deja subir `.md` → entregar las fuentes en **PDF** (o pegar como «Texto copiado»).
