# Proyecto: entrenador de musculación (agente)

Agente: `.claude/agents/entrenador-musculacion.md`. Base de conocimiento investigada (noviembre 2026) y herramientas aquí.

```
deporte/
├── conocimiento/
│   ├── 01_nutricion.md               calorías, TMB/TDEE, macros, ajustes semanales
│   ├── 02_entrenamiento.md           volumen, RIR, cargas, frecuencia, progresión
│   ├── 03_ejercicios.md              catálogo por músculo + sustitutos + casa
│   ├── 04_programas.md               plantillas (2–6 días, casa, 10 min sin material)
│   ├── 05_suplementos_recuperacion.md
│   ├── 06_seguridad.md               cribado, alarmas, límites, derivaciones
│   └── fuentes.md                    estudios y posicionamientos
├── herramientas/calculadora.py       plan | tdee-adaptativo | 1rm | volumen
└── clientes/                         perfiles y registros (plantillas incluidas)
```

## Uso rápido
```bash
python3 deporte/herramientas/calculadora.py plan --sexo h --edad 19 --peso 60 --altura 167 --actividad ligero --objetivo volumen
python3 deporte/herramientas/calculadora.py tdee-adaptativo --kcal 2700 --peso-inicial 60 --peso-final 60.3 --dias 14
python3 deporte/herramientas/calculadora.py 1rm --peso 80 --reps 6
python3 deporte/herramientas/calculadora.py volumen mi_rutina.csv
```

## Ideas para seguir con el proyecto
1. **Base de datos de alimentos** (BEDCA o Open Food Facts) para generar menús que cuadren con las macros.
2. **Registro de entrenos** en CSV → gráficas de progreso (1RM estimado, volumen semanal, peso medio).
3. **App web/Telegram** que llame a la API de Claude con este agente como prompt de sistema y la calculadora como herramienta.
4. **Check-in semanal automático** (tarea programada que pide datos y aplica las reglas de ajuste).
5. Tests de la calculadora y validación de entradas.
