# 01 · Nutrición para ganar músculo (y perder grasa sin perderlo)

Etiquetas de evidencia que usa el agente:
- **[Fuerte]** meta-análisis o posicionamientos (ISSN, ACSM) consistentes.
- **[Moderada]** pocos estudios buenos o resultados algo dispares.
- **[Práctica]** heurística de entrenadores, razonable pero no probada con precisión.

---

## 1. Gasto energético: de dónde salen las calorías

**TDEE (gasto total diario) = TMB + NEAT + ejercicio + efecto térmico de los alimentos (~10 %).**

### 1.1 Tasa metabólica basal (TMB)

| Fórmula | Cálculo | Cuándo usarla |
|---|---|---|
| **Mifflin–St Jeor** (por defecto) | Hombre: 10·peso(kg) + 6,25·altura(cm) − 5·edad + 5 · Mujer: … − 161 | La más precisa en población general (no obesa y obesa) **[Fuerte]** |
| **Katch–McArdle** | 370 + 21,6 · masa magra (kg) | Si se conoce el % de grasa con cierta fiabilidad (DEXA, pliegues bien hechos). Útil en gente muy musculada **[Moderada]** |
| Harris–Benedict (revisada) | Solo como comparación | Suele sobreestimar |

En deportistas, todas las ecuaciones tienen bastante error individual (±10 % o más); las derivadas de deportistas rinden algo mejor **[Fuerte]**. Conclusión práctica: **la fórmula es solo el punto de partida; el ajuste real lo da la báscula**.

### 1.2 Factor de actividad (multiplica la TMB)

| Nivel | Factor |
|---|---|
| Sedentario (trabajo sentado, sin ejercicio) | 1,2 |
| Ligero (1–3 entrenos/semana o ~5–7 k pasos) | 1,375 |
| Moderado (3–5 entrenos/semana, ~8–10 k pasos) | 1,55 |
| Alto (6–7 entrenos/semana o trabajo físico) | 1,725 |
| Muy alto (doble sesión, trabajo muy físico) | 1,9 |

[Práctica] La gente tiende a sobreestimar su actividad: ante la duda, elegir el nivel inferior.

### 1.3 TDEE adaptativo (el método que de verdad funciona)

Tras 2–3 semanas registrando lo que se come y el peso diario (en ayunas, tras orinar):

```
TDEE real ≈ ingesta media diaria − (Δ peso medio semanal (kg) × 7700) / 7
```

- Usar **medias semanales** de peso, nunca pesadas sueltas (el agua y el glucógeno mueven ±1–2 kg).
- 7700 kcal/kg es una aproximación (el tejido ganado/perdido no es grasa pura) **[Práctica]**.
- Implementado en `deporte/herramientas/calculadora.py tdee-adaptativo`.

---

## 2. Objetivo calórico según la meta

### 2.1 Volumen (ganar músculo)

- No hace falta un superávit enorme: superávits grandes aumentan sobre todo la **grasa**, no el músculo ni la fuerza (ensayo en entrenados con 5 % vs 15 % de superávit, 2023) **[Moderada]**.
- Que un superávit sea "obligatorio" para hipertrofia sigue en debate; sí está claro que ayuda, sobre todo en gente ya entrenada **[Moderada]**.
- **Recomendación por defecto: +5–10 % sobre TDEE (≈ +200–350 kcal)** **[Práctica]**.

Ritmo objetivo de subida de peso **[Práctica]** (adaptado de Helms/Aragon/Iraki):

| Nivel | Subida de peso/mes |
|---|---|
| Principiante (< 1 año bien entrenado) | 1–1,5 % del peso corporal |
| Intermedio (1–3 años) | 0,5–1 % |
| Avanzado (> 3 años) | 0,25–0,5 % |

Si sube más rápido → quitar 100–200 kcal. Si no sube en 2 semanas → añadir 100–200 kcal.

### 2.2 Definición (perder grasa conservando músculo)

- Un déficit de ~500 kcal/día **impide en gran medida ganar masa magra**, aunque la fuerza sí sigue mejorando (meta-análisis 2022, Murphy & Koehler) **[Fuerte]**.
- Ritmo recomendado: **0,5–1 % del peso corporal por semana**; cuanto más delgado, más lento **[Moderada]**.
- Mantener (o casi) el volumen e intensidad de entrenamiento; es la señal que protege el músculo **[Fuerte]**.
- Proteína alta (ver abajo).
- Pausas de dieta (1–2 semanas en mantenimiento cada 6–12 semanas) pueden ayudar a la adherencia **[Moderada]**.

### 2.3 Recomposición (ganar músculo y perder grasa a la vez)

Realista en: principiantes, personas que vuelven tras un parón, personas con sobrepeso, o con ayuda farmacológica. Calorías en mantenimiento o déficit ligero (−10 %), proteína alta, entrenamiento con sobrecarga progresiva **[Moderada]**.

---

## 3. Macronutrientes

### 3.1 Proteína (lo más importante después de las calorías)

| Situación | Recomendación |
|---|---|
| Mínimo útil con entrenamiento de fuerza | **1,6 g/kg/día**: por encima, el beneficio medio se aplana (Morton 2018, 49 estudios); IC hasta ~2,2 g/kg **[Fuerte]** |
| Objetivo práctico por defecto | **1,6–2,2 g/kg/día** **[Fuerte]** |
| Déficit calórico / persona muy delgada | **2,0–2,4 g/kg** (o 2,3–3,1 g/kg de masa magra) **[Moderada]** |
| Sobrepeso/obesidad | Calcular con el peso objetivo o la masa magra, no con el peso total **[Práctica]** |
| Mayores de ~60 años | Tender al rango alto; responden peor a dosis pequeñas **[Moderada]** |

Más proteína (hasta ~3 g/kg) es segura en personas sanas **[Moderada]**; con **enfermedad renal**, no se toca sin médico.

**Reparto en el día**
- ~**0,4 g/kg por comida en ≥ 4 comidas** es una forma sencilla de llegar al objetivo **[Moderada]**.
- El viejo "solo se aprovechan 20–30 g por comida" está desmentido: con 100 g tras entrenar la síntesis proteica fue mayor y duró más (≥ 12 h) que con 25 g (Trommelen 2023). Matiz: un estudio, proteína lenta, hombres jóvenes **[Moderada]**. Conclusión práctica: **lo que manda es el total diario**; el reparto es un ajuste fino.
- Fuentes de alta calidad (≈ 2–3 g de leucina por toma): carne, pescado, huevo, lácteos, whey; las vegetales funcionan igual si se come algo más o se combinan (legumbre + cereal, soja) **[Moderada]**.
- Caseína/requesón/yogur antes de dormir (30–40 g): opción útil, efecto pequeño **[Moderada]**.

### 3.2 Grasa
- **20–35 % de las calorías**, sin bajar de ~0,5–0,6 g/kg de forma prolongada (hormonas, vitaminas liposolubles) **[Práctica]**.
- Prioridad: aceite de oliva, frutos secos, pescado azul, huevo.

### 3.3 Carbohidratos
- El resto de las calorías. En fuerza/hipertrofia: **3–6 g/kg/día** como rango típico **[Moderada]**.
- Sirven para rendir en sesiones de volumen alto (glucógeno). Dietas bajas en carbohidratos no dan más músculo; pueden bajar el rendimiento **[Moderada]**.
- Fibra: **~14 g por cada 1000 kcal** (≈ 25–40 g/día).

### 3.4 Agua y sal
- Referencia EFSA: ~2,5 L/día hombres, ~2,0 L/día mujeres (de toda fuente), más lo que se suda.
- Orina clara/amarillo pálido como guía **[Práctica]**.
- Si se suda mucho, no restringir la sal.

---

## 4. Calcular macros: ejemplo

Hombre, 20 años, 75 kg, 178 cm, entrena 4 días/semana, volumen ligero.

1. TMB (Mifflin) = 10·75 + 6,25·178 − 5·20 + 5 = **1767,5 kcal**
2. TDEE = 1767,5 × 1,55 ≈ **2740 kcal**
3. Volumen +8 % → **≈ 2960 kcal**
4. Proteína 2,0 g/kg → 150 g → 600 kcal
5. Grasa 25 % → 740 kcal → 82 g
6. Carbohidratos = (2960 − 600 − 740) / 4 ≈ **405 g** (5,4 g/kg ✔)

`python3 deporte/herramientas/calculadora.py plan --sexo h --edad 20 --peso 75 --altura 178 --actividad moderado --objetivo volumen`

---

## 5. Momento de las comidas (importa poco, pero algo)

- Comer proteína + carbohidratos en las ~2–4 h antes y después de entrenar. La "ventana anabólica de 30 min" no existe como tal si se ha comido antes **[Fuerte]**.
- Entrenar en ayunas no aporta ventaja para el músculo y puede bajar el rendimiento **[Moderada]**.
- Comidas y horarios: los que la persona pueda mantener. **Adherencia > perfección** **[Fuerte]**.

---

## 6. Micronutrientes a vigilar
- **Vitamina D**: suplementar solo si hay déficit (analítica) o poca exposición al sol.
- **Hierro**: mujeres con menstruación abundante, veganos, deportistas de resistencia.
- **B12**: obligatoria en dieta vegana.
- **Calcio**: si hay pocos lácteos.
- **Omega-3**: si no se come pescado azul ≥ 2 veces/semana.

---

## 7. Seguimiento semanal (check-in)

Cada semana el agente pide:
1. Peso medio de la semana (de 4–7 pesadas).
2. Calorías/proteína medias (o adherencia del 1 al 10 si no cuenta).
3. Medidas cada 2–4 semanas: cintura (a la altura del ombligo), brazo, muslo, pecho.
4. Fotos cada 4 semanas (misma luz, hora y postura).
5. Rendimiento: ¿suben cargas/reps en los ejercicios principales?
6. Sueño, estrés, hambre, energía (1–10).

Reglas de ajuste **[Práctica]**:

| Situación tras 2 semanas | Ajuste |
|---|---|
| Volumen y el peso no sube | +100–200 kcal (sobre todo carbohidratos) |
| Volumen y el peso sube más rápido de lo objetivo, cintura crece mucho | −100–200 kcal |
| Definición y pierde < 0,5 %/semana | −100–200 kcal o +2000 pasos/día |
| Definición y pierde > 1 %/semana o la fuerza cae claramente | +100–200 kcal |
| Hambre/fatiga altas mucho tiempo | Valorar pausa de dieta |
