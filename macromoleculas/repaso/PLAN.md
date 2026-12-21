# Plan de repaso de Estructura de Macromoléculas: solo lo que entra

Criterio: lo que ha caído en los exámenes (`examenes/INDICE_EXAMENES.md`) y lo que el profesor pregunta siempre (fundamento + ejes + interpretación + consistencia con otra técnica + experimento alternativo). Lo que nunca ha salido y no sirve para leer una gráfica va en «Saltar».

⭐⭐⭐ = sale casi seguro · ⭐⭐ = sale a menudo · ⭐ = pregunta suelta o base para entender otras.

## 🗺️ Temas de técnicas (Antonio, 2/3 del examen)

| Tema | Prioridad | Lo que entra | Saltar | Ejercicios de examen |
|---|---|---|---|---|
| 1. Proteínas | ⭐ | Clases α, β, α/β, α+β y CATH; motivos (β-α-β, horquilla, greca, HTH); hélice α (3,6 res/vuelta, i→i+4); Ramachandran; IDPs | pKa, hidropatía, propensiones de Chou-Fasman, diedro α, fibrosas en detalle | Ene26-1.1 (describir 2HAU), 2024 (dibujar aa y β-α-β) |
| 2. Control de calidad | ⭐⭐ | SEC frente a SDS-PAGE (oligómero), ESI-MS y deconvolución, DLS (Rh, PDI, agregados), SEC-MALS | Huella peptídica, AUC en detalle | PFTMK (SEC 24,7 kDa / SDS 12,4 kDa → dímero), Ene25-2.2 (MS del aducto covalente), Dic19-2 (DLS > 1 µm) |
| 3. Espectroscopía | ⭐⭐⭐ | Fluorescencia de Trp (λmax y apagamiento), FRET y smFRET, CD (α, β, ovillo), desnaturalización seguida por CD/fluorescencia | XAS (XANES/EXAFS), FTIR-2D, BiFC en detalle | Ene26-1.2, Ene26-2.5, Dic19-2, protimosina, colágeno (VIOQUE_3) |
| 4. SAXS | ⭐⭐ | I(q) y q bajo → tamaño; Guinier (Rg, I(0) ∝ masa); Kratky (plegada/desordenada); P(r) y Dmax | Modelado ab initio en detalle | Ene25-1.1 |
| 5. Crio-EM | ⭐ | Fundamento, tinción negativa frente a crio, partícula aislada, resolución | CTF, tomografía, cristales 2D | Ninguno todavía |
| 6. Rayos X | ⭐⭐ | Bragg, problema de la fase (MR, MAD), mapa 2Fo−Fc, resolución, R / Rfree / Rmerge, factor B, residuos no visibles | Red recíproca, Ewald, Patterson, XFEL | Ene25-2.3, Dic19-3.1, 2024 (tabla), factores B (VIOQUE_3) |
| 7. RMN | ⭐⭐⭐ | HSQC (un pico por NH), dispersión = plegada, CSP, **intercambio rápido/intermedio/lento**, ensanchamiento y desaparición de señales, NOE | Zeeman y Larmor en detalle, J y RDCs, PREs | Ene26-2.1, Ene25-1.3, Dic19-1, PFTMK, PriB |
| 8. Dinámica | ⭐⭐⭐ | Relajación R1/R2 y NOE heteronuclear (ps–ns), S²; dinámica molecular: RMSD, RMSF, Rg; validar MD con relajación | Campos de fuerza y minimización en detalle, PCA | Dic19-1, Dic19-3, PFTMK, PriB, PTR1 |
| 9. Plegamiento | ⭐⭐ | Dos estados, Tm y ΔG, curvas de desnaturalización, DSC, discrepancias entre técnicas (agregación, intermediarios), Chevron, orden de contacto | Análisis Φ e intercambio H/D en detalle | Dic19-2, ejercicio 7 de VIOQUE_3, 2024 (DSC, orden de contacto) |
| 10. Interacciones | ⭐⭐⭐ | ITC (n, KD, ΔH, ΔS; calor de dilución), SPR (kon, koff, KD), STD, CSP, polarización de fluorescencia, fuerza iónica | Difusión/encuentro en detalle, SAR by NMR, barrido de alaninas, docking en detalle | Ene26-2.3, Ene25-2.1/2.4/2.5, PFTMK, protimosina, SLR1 |

## 🧬 Ácidos nucleicos (Agustín, 1/3)

6 preguntas cortas. Todo en `examenes/acidos_nucleicos/PREGUNTAS_ACIDOS_NUCLEICOS.md`. Lo que entra: Tm e hipercromicidad, formas A/B/Z, Lk/Tw/Wr y σ, 2'-OH, covariación, DMS/SHAPE/RNasas/in-line, HTH y dedos de zinc, EMSA/huella/ChIP, y algo del Tema 15 (RRM, KH, dsRBD), que no ha salido nunca.

## 📄 Papers de los que salen los ejercicios de examen

Primera búsqueda rápida; cuando lleguemos a cada tema haré una búsqueda a fondo de sus papers. Casi todos son de **Biochemistry, PLoS ONE, Chem Commun, Nature Commun, FEBS Lett**: artículos con 3–5 técnicas biofísicas sobre una misma proteína.

| Ejercicio | Paper (probable) | Seguridad |
|---|---|---|
| Ene25-1 (RSL*/RSLex* + Q7) | Grupo de P. Crowley (Galway): Guagnini et al., *Angew Chem* 2018 (Q7 y dimetil-lisina, K34) y *Chem Commun* 2020 (variante con sitios añadidos que se ensambla en disolución, RMN + SAXS) | Alta |
| Ene25-2 (CDK2, NU6300) | Anscombe et al., *Cell Chem Biol* 2015, DOI 10.1016/j.chembiol.2015.07.018 (viene en el enunciado) | Segura |
| Ene26-2 (CERT PH + nanodiscos) | Grupo de C. Kojima: estrategia híbrida RMN-ITC con PI4P en nanodiscos (2021) | Alta |
| Ene26-1 (apotransferrina + surfactantes) | Grupo de S. Mukherjee | No lo he encontrado |
| PFTMK | Chen, Fucci, Sinha y Rule, *Biochemistry* 2020, DOI 10.1021/acs.biochem.9b00898 (dGMP se une a medio sitio, ITC, RMN, dinámica) | Alta |
| Protimosina α + H1 | Grupo de B. Schuler (Zúrich): Borgia et al., *Nature* 2018, y trabajos posteriores sobre fuerza iónica | Alta |
| PriB + DnaT(63–87) | Abe et al., *FEBS Lett* 2021 (grupo de Ueda): modelo del complejo por docking, MD y RMN | Alta |
| ARID + DNA | Familia ARID (ARID1A/BAF250); no he dado con el paper exacto | Baja |

Los tres papers que mandaste (Irvine 2014, Coombs 2020, Religa 2005) son del mismo tipo. El profesor también usa trabajos de su propio grupo en Sevilla (Díaz-Moreno y Díaz-Quintana: citocromo c con SET/TAF-Iβ, por RMN, ITC, SAXS y MD), que salen en las diapositivas.

## 🔁 Cómo vamos a trabajar

- **Despacio, un tema cada vez, empezando por el Tema 1.** Javier no tiene base, así que se explica desde cero.
- Cada tema se divide en bloques. Se explica **un bloque** y se espera a que Javier diga que lo tiene. Cada tema tiene su archivo (`T01_proteinas.md`, …) con la lista de bloques y su estado.
- Al acabar los bloques de un tema:
  1. **investigación a fondo de ese tema**: qué ha caído y papers del estilo de los del profesor;
  2. **ejercicios**: primero los de examen y luego otros inventados con figuras de papers reales;
  3. Javier responde y se le corrige con nota sobre 10 y una «Respuesta de 10».
