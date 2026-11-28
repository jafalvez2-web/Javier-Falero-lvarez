#!/usr/bin/env python3
"""Calculadora del entrenador de musculación.

Subcomandos:
  plan              TMB, TDEE, calorías objetivo y macros.
  tdee-adaptativo   TDEE real a partir de ingesta media y cambio de peso.
  1rm               Estimación de 1RM (Epley y Brzycki).
  volumen           Series semanales por músculo a partir de un CSV de rutina.

Ejemplos:
  python3 calculadora.py plan --sexo h --edad 20 --peso 75 --altura 178 \
      --actividad moderado --objetivo volumen
  python3 calculadora.py tdee-adaptativo --kcal 2600 --peso-inicial 75.0 \
      --peso-final 75.6 --dias 14
  python3 calculadora.py 1rm --peso 80 --reps 6
  python3 calculadora.py volumen rutina.csv
"""
import argparse
import csv
import sys
from collections import defaultdict

FACTORES = {
    "sedentario": 1.2,
    "ligero": 1.375,
    "moderado": 1.55,
    "alto": 1.725,
    "muy_alto": 1.9,
}

# Ajuste sobre el TDEE por objetivo (fracción). Ver conocimiento/01_nutricion.md §2.
OBJETIVOS = {
    "volumen": 0.08,
    "volumen_agresivo": 0.15,
    "mantenimiento": 0.0,
    "recomposicion": -0.10,
    "definicion": -0.20,
}

# Proteína por defecto (g/kg) según objetivo.
PROTEINA = {
    "volumen": 1.8,
    "volumen_agresivo": 1.8,
    "mantenimiento": 1.8,
    "recomposicion": 2.2,
    "definicion": 2.2,
}

KCAL_KG = 7700  # aproximación kcal por kg de cambio de peso


def tmb_mifflin(sexo, peso, altura, edad):
    base = 10 * peso + 6.25 * altura - 5 * edad
    return base + 5 if sexo == "h" else base - 161


def tmb_katch(peso, grasa_pct):
    magra = peso * (1 - grasa_pct / 100)
    return 370 + 21.6 * magra


def cmd_plan(a):
    tmb_m = tmb_mifflin(a.sexo, a.peso, a.altura, a.edad)
    tmb = tmb_m
    print(f"TMB Mifflin-St Jeor: {tmb_m:.0f} kcal")
    if a.grasa is not None:
        tmb_k = tmb_katch(a.peso, a.grasa)
        print(f"TMB Katch-McArdle ({a.grasa}% grasa): {tmb_k:.0f} kcal")
        tmb = (tmb_m + tmb_k) / 2
        print(f"TMB usada (media de ambas): {tmb:.0f} kcal")
    tdee = tmb * FACTORES[a.actividad]
    print(f"TDEE estimado (x{FACTORES[a.actividad]}): {tdee:.0f} kcal")

    kcal = tdee * (1 + OBJETIVOS[a.objetivo])
    suelo = tmb
    if kcal < suelo:
        print(f"⚠️  El objetivo quedaba por debajo de la TMB; se sube a {suelo:.0f} kcal.")
        kcal = suelo
    print(f"\nObjetivo '{a.objetivo}' ({OBJETIVOS[a.objetivo]:+.0%}): {kcal:.0f} kcal/día")

    # Proteína: sobre peso total o sobre peso de referencia si se indica.
    peso_ref = a.peso_referencia or a.peso
    g_kg = a.proteina or PROTEINA[a.objetivo]
    prot = g_kg * peso_ref
    grasa_g = max(kcal * a.grasa_pct / 100 / 9, 0.6 * a.peso)
    carb = (kcal - prot * 4 - grasa_g * 9) / 4
    if carb < 0:
        print("⚠️  No quedan calorías para carbohidratos: revisa los datos.")
        carb = 0
    print(f"  Proteína:      {prot:5.0f} g  ({g_kg:.1f} g/kg)  {prot*4:5.0f} kcal")
    print(f"  Grasa:         {grasa_g:5.0f} g  ({grasa_g/a.peso:.1f} g/kg)  {grasa_g*9:5.0f} kcal")
    print(f"  Carbohidratos: {carb:5.0f} g  ({carb/a.peso:.1f} g/kg)  {carb*4:5.0f} kcal")
    print(f"  Fibra objetivo: ~{kcal/1000*14:.0f} g")
    print(f"  Agua orientativa: ~{a.peso*0.035:.1f} L + lo sudado")
    print("\nEs una estimación: ajusta tras 2-3 semanas con 'tdee-adaptativo'.")


def cmd_tdee(a):
    delta = a.peso_final - a.peso_inicial
    tdee = a.kcal - delta * KCAL_KG / a.dias
    por_semana = delta / a.dias * 7
    pct = por_semana / a.peso_inicial * 100
    print(f"Cambio de peso: {delta:+.2f} kg en {a.dias} días ({por_semana:+.2f} kg/sem, {pct:+.2f} %/sem)")
    print(f"TDEE real estimado: {tdee:.0f} kcal/día")


def cmd_1rm(a):
    if a.reps < 1 or a.reps >= 37:
        sys.exit("reps debe estar entre 1 y 36")
    epley = a.peso * (1 + a.reps / 30) if a.reps > 1 else a.peso
    brzycki = a.peso * 36 / (37 - a.reps)
    print(f"Epley:   {epley:.1f} kg")
    print(f"Brzycki: {brzycki:.1f} kg")
    if a.reps > 10:
        print("⚠️  Con más de 10 reps la estimación pierde fiabilidad.")
    media = (epley + brzycki) / 2
    print("\n% 1RM orientativos (media):")
    for p in (60, 70, 75, 80, 85, 90):
        print(f"  {p}%: {media * p / 100:.1f} kg")


def cmd_volumen(a):
    """CSV con columnas: ejercicio,series,dias_semana,principal,secundarios
    secundarios separados por ';' (cuentan 0,5 series)."""
    total = defaultdict(float)
    with open(a.csv, newline="", encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            s = float(fila["series"]) * float(fila.get("dias_semana") or 1)
            total[fila["principal"].strip().lower()] += s
            for m in (fila.get("secundarios") or "").split(";"):
                if m.strip():
                    total[m.strip().lower()] += s * 0.5
    print("Series duras por músculo y semana:")
    for m, s in sorted(total.items(), key=lambda x: -x[1]):
        aviso = "  (bajo)" if s < 8 else "  (alto)" if s > 22 else ""
        print(f"  {m:<20} {s:5.1f}{aviso}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    pl = sub.add_parser("plan", help="calorías y macros")
    pl.add_argument("--sexo", choices=["h", "m"], required=True)
    pl.add_argument("--edad", type=int, required=True)
    pl.add_argument("--peso", type=float, required=True, help="kg")
    pl.add_argument("--altura", type=float, required=True, help="cm")
    pl.add_argument("--grasa", type=float, help="%% de grasa corporal (opcional)")
    pl.add_argument("--actividad", choices=FACTORES, default="moderado")
    pl.add_argument("--objetivo", choices=OBJETIVOS, default="volumen")
    pl.add_argument("--proteina", type=float, help="g/kg (sobrescribe el valor por defecto)")
    pl.add_argument("--peso-referencia", type=float, help="kg para calcular proteína (p. ej. peso objetivo si hay obesidad)")
    pl.add_argument("--grasa-pct", type=float, default=25, help="%% de kcal de grasa (20-35)")
    pl.set_defaults(func=cmd_plan)

    td = sub.add_parser("tdee-adaptativo", help="TDEE real con datos de seguimiento")
    td.add_argument("--kcal", type=float, required=True, help="ingesta media diaria")
    td.add_argument("--peso-inicial", type=float, required=True, help="media semanal inicial")
    td.add_argument("--peso-final", type=float, required=True, help="media semanal final")
    td.add_argument("--dias", type=int, required=True)
    td.set_defaults(func=cmd_tdee)

    rm = sub.add_parser("1rm", help="estimar 1RM")
    rm.add_argument("--peso", type=float, required=True)
    rm.add_argument("--reps", type=int, required=True)
    rm.set_defaults(func=cmd_1rm)

    vo = sub.add_parser("volumen", help="series/músculo/semana desde CSV")
    vo.add_argument("csv")
    vo.set_defaults(func=cmd_volumen)

    a = p.parse_args()
    a.func(a)


if __name__ == "__main__":
    main()
