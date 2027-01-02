# Estructura de Macromoléculas (EMM)

Profesor: **Antonio J. Díaz Quintana**. Diapositivas del curso (cada PDF lleva 2 diapositivas por página).

## Formato del examen (lo que ha contado Javier)

| Bloque | Puntos | Qué piden |
|---|---|---|
| **Técnicas** | **7** | Una **gráfica sacada de un paper** → 1) **qué técnica es y su fundamento**, 2) **interpretar qué está pasando** |
| **Ácidos nucleicos** | **3** | Parte de **Agustín Vioque**: **6 preguntas cortas** de «justifica la respuesta» (Tm, Lk, formas A/B, hidrólisis del ARN, covariación, DMS/RNasas, dedos de zinc, HTH). Banco en `examenes/acidos_nucleicos/PREGUNTAS_ACIDOS_NUCLEICOS.md` |

⚠️ Javier avisa de que **los documentos de ejercicios resueltos pueden tener errores**: hay que contrastarlos con las diapositivas y con la teoría, no copiarlos.

## Material

| Archivo | Tema | Técnicas que salen |
|---|---|---|
| `temas/EMM-01-Proteins.pdf` | 1. Proteínas: estructura | (base) aminoácidos, enlace peptídico, Ramachandran, hélices/láminas/giros, motivos, CATH/SCOP, fibrosas, membrana, IDPs |
| `temas/EMM-02-QC.pdf` | 2. Control de calidad de las muestras | SEC, SDS-PAGE, **espectrometría de masas** (MALDI-TOF, ESI, deconvolución, huella peptídica), UV-Vis y agregación, **DLS**, AUC, **SEC-MALS** |
| `temas/EMM-03-SY.pptx` | 3. Técnicas espectroscópicas | Lambert-Beer, UV-Vis, **fluorescencia** (Trp, sondas, BiFC, **FRET**), **dicroísmo circular**, **IR (amida I)**, FTIR-2D, **XAS (XANES/EXAFS)** |
| `temas/EMM-04-SAXS-light.pdf` | 4. Morfología externa: **SAXS** | I(Q), Rg, Dmax, **Guinier**, **Kratky**, P(r), modelado de complejos |
| `temas/EMM-05-TEM-light.pdf` | 5. **Microscopía electrónica** | TEM vs SEM, tinción negativa, **crio-EM**, contraste de fase/desenfoque, CTF, tomografía, partícula aislada y reconstrucción 3D, cristales 2D |
| `temas/EMM-06-XRD.pdf` | 6. **Difracción de rayos X** | cristalización (diagrama de fases, gota colgante/sentada, LCP), Bragg, red recíproca/Ewald, factor de estructura, **problema de la fase** (MIR, MAD, MR), mapas 2Fo−Fc / Fo−Fc, resolución, **Rmerge, R, Rfree, factor B**, Patterson, tabla de estadísticas, SFX/XFEL |
| `temas/EMM-07-RMN.pdf` | 7. **RMN** | Zeeman, Larmor, relajación T1/T2 y anchura de línea, desplazamiento químico, **dispersión de señales y plegamiento**, **HSQC**, paramagnetismo, **intercambio químico** (lento/coalescencia/rápido), J y RDCs, **NOE/NOESY**, determinación de estructuras, IDPs/PREs |
| `temas/EMM-08-Dinamica.pdf` | 8. Dinámica en macromoléculas | factor B, **relajación RMN** (τc, T1, T2, NOE heteronuclear, **S²**), intercambio intermedio (Rex), campos de fuerza, minimización, **dinámica molecular** (RMSD, **RMSF**, Rg, PCA) |
| `temas/EMM-09-PlegamientoI.pdf` | 9. Estabilidad y plegamiento | Anfinsen, **desnaturalización química (fluorescencia/CD)**, modelo de dos estados (ΔG, valor m), **DSC** (Tm, ΔH, ΔCp), curva de estabilidad, **cinética (stopped-flow), diagrama de Chevron**, βT, orden de contacto, **análisis Φ**, **intercambio H/D** (EX1/EX2, competición, pulso de marca), paisaje energético |
| `temas/EMM-10-Interacciones.pdf` | 10. Interacciones biomoleculares | difusión/encuentro, KD, kon/koff, vida media, **ITC**, **SPR**, efecto de la fuerza iónica, interfaces, **RMN de interacción** (CSP, transferencia de saturación, **STD**, SAR by NMR, paramagnéticos), **polarización de fluorescencia**, barrido de alaninas, **docking** (BiGGER, HADDOCK) |
| `temas/EMM-12.pdf` | 12. Estructura del DNA | nucleótidos (tautómeros, fruncido C2'/C3'-endo, enlace N-glicosídico, fosfodiéster), Chargaff, surcos, **formas A/B/Z** (p. 30–33), interacciones que estabilizan la doble hélice, **desnaturalización e hipercromicidad, Tm vs %GC** (p. 36–38), parámetros locales (alabeo, deslizamiento, balanceo, torsión), H-DNA/triples hélices, **G-cuádruplex**, curvatura, **superenrollamiento: Lk = Tw + Wr, σ = ΔLk/Lk₀, Lk₀ = N/10,5** (p. 70–85, con ejemplo resuelto en p. 84–85) |
| `temas/EMM-13.pdf` | 13. Estructura del RNA | hélice A vs B, estructuras secundarias (horquilla, lazos, protuberancia, cruces), par G·U, **predicción de estructura secundaria** (termodinámica/Mfold, **covariación** p. 21–25, **sondas químicas y enzimáticas**: DMS, **SHAPE/SHAPE-MaP**, RNasas, Pb²⁺, **in-line probing** p. 26–41), pares no canónicos (caras WC/Hoogsteen/azúcar), GNRA, giro U, k-turn, cuartetos de G, **interacciones terciarias** (seudonudo, A-menor, cremallera de ribosa, receptor de tetralazo), tRNA, intrones autocatalíticos y Mg²⁺, ensamblajes conformacionales y trampas cinéticas, plegamiento cotranscripcional, atenuación, **ribointerruptores** (p. 90–93) |
| `temas/EMM-14.pdf` | 14. Proteínas de unión a DNA | interacciones específicas e inespecíficas, histonas, lectura del surco mayor/menor (Gln/Asn–A, Arg–G), **motivos**: hélice-giro-hélice (Cro, represor 434, lac, trp), homeodominio, POU, HLH, cremallera de leucina, **dedos de zinc** (C2H2, C4 del receptor de glucocorticoide, Zn2Cys6 de GAL4), **TBP** (curva el DNA 110°), deslizamiento/salto/transferencia, **especificidad del represor lac (tabla de Ka, p. 69)**, **técnicas: retardo en gel (EMSA), huella con DNasa I, ChIP** (p. 71–75) |
| `temas/EMM-15.pdf` | 15. Proteínas de unión a RNA | tabla de dominios (RRM, KH, dsRBD, ZnF, S1, PAZ, PIWI, TRAP, Pumilio, SAM), modularidad, motivos ricos en Arg (Tat-TAR, Rev-RRE), **RRM** (U1A), KH, dsRBD, dedos de zinc, S1, PAZ/PIWI (Argonauta, Dicer), TRAP, PUF, PPR, **Sm/Hfq**, **PAR-CLIP** (p. 46), predicción por *machine learning* |
| `temas/texto/*.txt` | — | Texto extraído de cada tema con marcas `=== Página N ===` (el .pptx va por diapositivas). Sirve para **buscar con grep**; las **gráficas solo se ven abriendo el PDF** (Read con `pages`) |

Los temas **12–15 son el bloque de ácidos nucleicos (3 puntos)**. Tienen poco texto y casi todo son figuras: para explicar algo hay que abrir la página del PDF.

No existe Tema 11: la numeración salta del 10 al 12 (confirmado por Javier).

## Apuntes en PDF (un documento por tema)

Sistema que pidió Javier: **un PDF por tema** con la teoría explicada desde cero, con ejemplos y gráficos (diapositivas del profesor e imágenes 3D de proteínas reales del PDB), después **los ejercicios de examen resueltos** y al final **ejercicios propuestos con sus soluciones**.

- `apuntes/Tema01_Proteinas_estructura.pdf`: Tema 1 (79 páginas).
- `apuntes/Tema02_Control_calidad.pdf`: Tema 2 (35 páginas).
- `apuntes/Tema03_Espectroscopia.pdf`: Tema 3, técnicas espectroscópicas.
- `apuntes/Tema04_SAXS.pdf`: Tema 4, SAXS (46 páginas). Gráficas de teoría calculadas con la fórmula de Debye sobre estructuras del PDB (`herramientas/emm3d/figs_T04.py`) y escenas 3D (`jobs_T04.py` + `t4.js`); examen Ene25-1.1/1.2 resuelto; 7 propuestos con figuras CC BY.
- `apuntes/Tema05_Microscopia_electronica.pdf`: Tema 5, microscopía electrónica y crio-EM (43 páginas). Simulaciones propias (λ del electrón, tinción negativa frente a crio, CTF, desenfoque, promediado, clases 2D y FSC, en `herramientas/emm3d/figs_T05.py`) y mapas 3D a varias resoluciones (`jobs_T05.py` + `t5.js`); pregunta de memoria TEM/SEM resuelta; 5 propuestos (4 con figuras CC BY).
- `apuntes/Tema06_Rayos_X.pdf`: Tema 6, difracción de rayos X (40 páginas). Cada gráfica lleva al lado el 3D de lo que la produce, con las etiquetas fuera del dibujo (`emm3d/extlabels.py`). Junto a cada título va una marca pequeña de color: roja «ha caído en examen», azul «base para el examen» o gris «no ha caído / solo leer». Las figuras salen de `herramientas/emm3d/figs_T06.py`, `jobs_T06.py` + `t6.js` y `compose_T06.py`. Trae 7 ejercicios de examen y 5 propuestos, 4 de ellos con figuras CC BY.
- `apuntes/Tema07_RMN.pdf`: Tema 7, resonancia magnética nuclear (40 páginas), con el mismo formato que el Tema 6. Las figuras salen de `herramientas/emm3d/figs_T07.py`, `jobs_T07.py` y `compose_T07.py`, calculadas sobre los PDB 1D3Z, 1PLC y 4HHB. Trae 7 ejercicios de examen resueltos (Ene26-2, Ene25-1.3/1.4, Dic19-1, PFTMK HMQC, PriB, relajación e intercambio de 2024) y 4 propuestos con papers CC BY (Sis1, CaBP2, lisozima I59T y titina I82), con partes de buscar errores.
- `apuntes/Tema08_Dinamica.pdf`: Tema 8, dinámica en macromoléculas, con el mismo formato. Las gráficas de RMSD, R<sub>g</sub>, RMSF, S², PCA y DSSP salen de dos simulaciones reales de la ubiquitina (300 K y 450 K) hechas con OpenMM (`herramientas/emm3d/md_T08.py`) y analizadas con `ana_T08.py`; el resto, de `figs_T08.py`, `jobs_T08.py` y `compose_T08.py`. Trae 4 ejercicios de examen resueltos (Dic19-3 completo, PfTMK 3–4, PriB iii–iv y PTR1 a–b) y 4 propuestos con papers CC BY (lipasa pancreática G233E, ABL1 con fitoquímicos, PsrSp con relajación de RMN y α-sinucleína T72M), con partes de buscar errores.
- `apuntes/Tema09_Plegamiento.pdf`: Tema 9, estabilidad y plegamiento, con el mismo formato (teoría con gráficas + 3D de CI2, ribonucleasa A, mioglobina, λ-represor, Fn3 y colágeno; scripts `herramientas/emm3d/figs_T09.py`, `jobs_T09.py` y `compose_T09.py`). Trae 5 ejercicios de examen resueltos (Dic19-2 desde el plegamiento, VIOQUE_3 ej. 7, colágeno d, orden de contacto y DSC de 2024, DSC de los cucurbiturilos) y 4 propuestos con papers CC BY (OTUB1: DSC y urea; cadena ligera FOR005: CD, DSC y reversibilidad; dominio MATH de SPOP: Chevron; dominio N2 de G3P: análisis Φ), con partes de buscar errores.
- `apuntes/Tema10_Interacciones.pdf`: Tema 10, interacciones entre biomoléculas (difusión, K<sub>D</sub>/k<sub>on</sub>/k<sub>off</sub>, ITC con valor c, dilución, firmas y desplazamiento, SPR, electrostática, interfaces y hot spots, regímenes de intercambio, CSP, STD, polarización de fluorescencia, docking y HADDOCK), con gráficas calculadas + 3D de barnasa–barstar, plastocianina–citocromo f, proteasa del VIH con amprenavir, p38 con SB203580 y estreptavidina–biotina (scripts `herramientas/emm3d/figs_T10.py`, `jobs_T10.py` y `compose_T10.py`). Trae 6 ejercicios de examen resueltos (Enero 2026 2.3–2.4 ITC de CERT, PfTMK 1–2, SLR1 iii–iv, Enero 2025-2 SPR/STD, PTR1 c, preguntas cortas de cucurbiturilos, protimosina α y ARID) y 4 propuestos con papers CC BY (PevD1–NRP: SPR e ITC; dhPPase: estequiometría por ITC; hemaglutinina: SPR y tiempo de residencia; TDP-43 con EGCG: STD, trNOE, CSP y HADDOCK), con partes de buscar errores.
- `apuntes/Tema12-15_Acidos_nucleicos.pdf`: Temas 12–15 en un solo PDF (fuente `herramientas/fuentes_md/emm/T12_acidos_nucleicos.md`): nucleótidos, doble hélice (Chargaff, pares, surcos, interacciones, formas A/B/Z, T<sub>m</sub> e hipercromicidad, difracción de fibra), superenrollamiento (Lk = Tw + Wr, σ, topoisómeros), ARN (hidrólisis por el 2′-OH, estructura secundaria y terciaria, ARNt, ribointerruptores, termodinámica, covariación, DMS/SHAPE y ribonucleasas), proteínas de unión a ADN (HTH, homeodominios, dedos de zinc, bZIP, bHLH, TBP, especificidad del represor lac, EMSA, huella, ChIP) y a ARN (RRM, KH, dsRBD, PAZ/PIWI, PAR-CLIP). Figuras y 3D con `herramientas/emm3d/jobs_NA.py`, `render_na.js`, `figs_NA.py` y `figs_NA2.py`. Cubre todo el contenido de las diapositivas (comprobado una a una). Trae las 12 preguntas de examen de 2024–2025 resueltas con razonamiento, figura y fallos que restan, y 13 propuestas con soluciones.
- Se monta con `python herramientas/build_emm.py herramientas/fuentes_md/emm/TNN_….md macromoleculas/apuntes/TemaNN_….pdf` (con el estilo de los apuntes de Javier: `apuntes/estilo_javier/TEMA_2_Javier.pdf`). Imágenes en `herramientas/img/emmNN/` (JPEG); las 3D se generan con `herramientas/emm3d/`.

## Exámenes y material de compañeros

- `examenes/INDICE_EXAMENES.md`: **todas las preguntas de examen** (Ene 2026, Ene 2025, Dic 2019 y 3 sin fecha), el formato real del examen y el **recuento por técnica**. Prioridades: RMN > dinámica molecular > ITC > fluorescencia y CD.
- `examenes/CORRECCIONES.md`: **errores detectados** en las respuestas y apuntes de compañeros, con la respuesta correcta.
- `examenes/`: enunciados oficiales (Dic 2019, Ene 2026) y `EXAMENES_ESTRUCTURA_companeros.pdf` (enunciados y respuestas de compañeros, con errores).
- `papers/`: papers del profesor del tipo de los que saca las figuras (Irvine 2014, Coombs 2020, Religa 2005).
- `otros/`: apuntes de compañeros (`GRAFICAS_ANALIZADAS`, `GRAFICOS_EMM`, `TECNICAS_PRINCIPALES`).
- `examenes/acidos_nucleicos/`: `VIOQUE_1–5.pdf` (preguntas de ácidos nucleicos de 2025, convocatoria de 2024 recordada, recopilación de ejercicios con respuestas y más copias de exámenes) y **`PREGUNTAS_ACIDOS_NUCLEICOS.md`**: banco de preguntas con la clave de cada respuesta y la página de la diapositiva.
- `texto_material/*.txt`: texto de todo lo anterior, con marcas de página (VIOQUE_1, 4 y 5 son de Wuolah y solo sale la marca de agua: hay que mirarlos como imagen).

## Mapa rápido de gráficas (dónde mirar en las diapositivas)

Páginas aproximadas del PDF (no de la diapositiva).

| Si en la gráfica ves… | Técnica | Dónde está |
|---|---|---|
| Elución vs volumen; bandas en gel | SEC / SDS-PAGE | T2 p. 3–4 |
| m/z con serie de picos de carga | ESI-MS (deconvolución) | T2 p. 6–8, 18 |
| Autocorrelación g(τ) o % intensidad vs RH (nm), PDI | DLS | T2 p. 11–14 |
| Masa molar a lo largo de un pico de SEC | SEC-MALS | T2 p. 19 |
| Absorción y emisión, desplazamiento de Stokes; FRET/BiFC | Fluorescencia | T3 diap. 14–19 |
| Δε o θ vs λ (190–250 nm) | Dicroísmo circular | T3 diap. 21–25, 33 |
| Banda amida I (1600–1700 cm⁻¹) | IR | T3 diap. 27–29, 31 |
| μ(E) con umbral, transformada de Fourier vs R | XANES/EXAFS | T3 diap. 34–47 |
| log I vs Q; Guinier (ln I vs Q²); Kratky (I·Q² vs Q); P(r) | SAXS | T4 p. 8–12 |
| Micrografías, clases 2D, mapa 3D, serie de desenfoque | Crio-EM/TEM | T5 p. 2–24 |
| Diagrama de fases de cristalización; patrón de difracción; mapa de densidad; tabla de estadísticas | XRD | T6 p. 6, 22–33 |
| Espectro 1D ¹H (dispersión de amidas y metilos); HSQC ¹H-¹⁵N | RMN y plegamiento | T7 p. 11–15 |
| Señales que se desplazan, ensanchan o se desdoblan en una valoración | Intercambio químico / CSP | T7 p. 18–19; T10 p. 13–16 |
| R1, R2, NOE {¹H}-¹⁵N, S² vs nº de residuo | Dinámica por RMN | T8 p. 6–11 |
| RMSD vs tiempo; RMSF vs residuo; Rg vs tiempo | Dinámica molecular | T8 p. 19–23 |
| Señal (fluorescencia/CD) vs [urea]/[GdmCl] o vs T | Desnaturalización en equilibrio | T9 p. 5–6 |
| Cp vs T | DSC | T9 p. 7–8 |
| ΔG vs T (curva de estabilidad) | Termodinámica del plegamiento | T9 p. 8 |
| log k vs [desnaturalizante] en forma de V | Chevron | T9 p. 20 |
| Φ por residuo | Análisis Φ | T9 p. 22–23 |
| Factor de protección o % ¹H vs tiempo | Intercambio H/D | T9 p. 24–27 |
| Picos de calor por inyección + isoterma ΔH vs razón molar | ITC | T10 p. 5–7 |
| Sensorgrama (RU vs tiempo, asociación y disociación) | SPR | T10 p. 7–9 |
| ln k vs fuerza iónica, mutantes de carga | Electrostática de la interacción | T10 p. 11 |
| Espectro de diferencia (on − off resonance) | STD-RMN | T10 p. 29–31 |
| Anisotropía o polarización vs [ligando] | Polarización de fluorescencia | T10 p. 27 |

## Posibles errores o ambigüedades detectados en las diapositivas

Hay que contrastarlos antes de usarlos en el examen.

1. **T3, IR, «Ovillo 1675 cm⁻¹»**: en la bibliografía habitual el ovillo aleatorio sale en ~1640–1648 cm⁻¹, y lo que está en ~1670–1680 cm⁻¹ son los giros. Puede que la diapositiva lo simplifique o que sea un error.
2. **T7, espín nuclear, «núcleos con número impar de protones y neutrones»**: la regla correcta es que hay espín ≠ 0 si es impar el número de protones **o** el de neutrones. Por ejemplo, ¹H tiene 1 protón y 0 neutrones, y ¹³C tiene 6 protones y 7 neutrones. Si los dos son impares (²H, ¹⁴N), el espín es entero (1).
3. **T9, «Para la mayoría de las proteínas de PM < 100 kDa es de dos estados»**: el resto del tema habla de **< 100 aminoácidos** (Chevron, CI2). Lo más probable es que deba poner «< 100 residuos».
4. **T10, SPR (interleucina 7-heparina, «afinidad alta»)**: con kon = 61 000 M⁻¹s⁻¹ y koff = 0,012 s⁻¹ sale **KD = koff/kon ≈ 200 nM**, no 440 nM como pone (comprobado en la imagen, p. 9). El caso de «afinidad baja» sí cuadra: 0,011/177 ≈ 62 µM. Puede que el paper diera la KD de un ajuste en equilibrio y no de koff/kon, pero en el examen calcúlala como koff/kon.
5. **Factor B**: en T6 pone B = 26,3·⟨u²⟩ y en T8 pone B = 8π²⟨u²⟩ ≈ 79·⟨u²⟩. Las dos son correctas según cómo se defina u²: 8π²/3 ≈ 26,3 si ⟨u²⟩ es el desplazamiento cuadrático total y 8π² si es la componente en una dirección. Conviene saber de dónde sale cada una.
6. **T2, DLS, «PDI = Mw/Mn»**: esa es la definición de polímeros. El PDI que da el ajuste de cumulantes en DLS es otro parámetro (σ²/Γ̄²), aunque se interpreta igual: < 0,1 monodispersa, > 0,3 polidispersa.
