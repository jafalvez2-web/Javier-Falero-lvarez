"""Dibujos del Repaso del Tema 9 (equilibrio químico)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import repaso_comun as RC
from labspecs_t10 import AZ, RO, VE, MO, NA

FIGS = {}
OC = '#b07800'


def esquema():
    return RC.esquema(1, 'EL ESQUEMA: ¿qué me da el enunciado? → qué hago', MO, [
        (RO, 'A · Equilibrio con la TABLA', ['Me dan lo que meto + la K (o un %, o α).', 'Tabla: inicio / cambio (con x) / equilibrio.',
                                             'K solo con la fila del EQUILIBRIO → saco x.'],
         ['P9-1: 0,186 mol HCONH₂ en 2,16 L, Kc = 4,84', 'Inicio 0,0861 M → equilibrio 0,0861 − x · x · x', '4,84 = x²/(0,0861 − x) → 2.º grado → x = 0,0846',
          'c total = 0,0861 + x = 0,1707 → P = c·R·T = 5,60 atm']),
        (AZ, 'B · PERTURBO un equilibrio', ['Un equilibrio y luego añado o quito algo.', 'La K NO cambia (misma T).',
                                           'K con el 1.º equilibrio → nueva tabla → misma K.'],
         ['P9-3: CO₂ + H₂ ⇌ CO + H₂O · añado CO₂', 'K = (0,240·0,190)/(0,400·0,220) = 0,518', '0,518 = (0,240 + x)(0,190 + x) / [0,500·(0,220 − x)]',
          'x = 0,0162 → [H₂] = 0,220 − x = 0,204 M']),
        (VE, 'C · Cambia la TEMPERATURA', ['Dos temperaturas, ΔH°, presión de vapor, hervir.', "Van't Hoff: ln(K₁/K₂) = (ΔH°/R)(1/T₂ − 1/T₁)",
                                          'T en kelvin, R = 8,314, ΔH° en J/mol.'],
         ['P9-5: agua, ΔH° = 40 640 J/mol, K = 1 atm a 373,15 K', 'ln(1/K) = (40 640/8,314)(1/298,15 − 1/373,15)', 'ln(1/K) = 3,30 → K = e^(−3,30)',
          'P vapor a 25 °C = K = 0,037 atm']),
        (NA, 'D · REPARTO entre dos disolventes', ['Agua + otro líquido que no se mezcla (CS₂, CCl₄).', 'K de reparto = [soluto en orgánico] / [soluto en agua]',
                                                 'x en el orgánico, (total − x) en el agua.'],
         ['P9-10: 2,54 mg I₂ en 100 mL agua + 10,0 mL CS₂, K = 420', '420 = (x/10,0) / ((2,54 − x)/100)', 'x = 42·(2,54 − x) → 43 x = 106,7',
          'x = 2,48 mg pasan al CS₂ (el 97,7 %)']),
        (OC, 'Le Châtelier SIN números (pregunta de teoría)', ['Añado algo → se gasta. Quito → se forma.', 'Aprieto (menos V) → hacia MENOS moles de gas.',
                                                              'Gas inerte a V fijo, sólidos, líquidos → no se mueve.'],
         ['T9-5.5: 2 SO₂ + O₂ ⇌ 2 SO₃', 'Gases: 3 a la izquierda, 2 a la derecha', 'i) Reduzco el volumen → hacia la DERECHA',
          'ii) Meto N₂ (V fijo) → NO se mueve']),
        (GR := '#555', 'La temperatura (pregunta de teoría)', ['Calentar = echar calor → se gasta calor.', 'ΔH° > 0 (endo): al calentar, K SUBE → derecha.',
                                                              'ΔH° < 0 (exo): al calentar, K BAJA → izquierda.'],
         ['P9-7: NH₄Cl(s) ⇌ NH₃ + HCl, endotérmica', 'Kp = 9,00 a 427 °C y 30,25 a 459 °C', 'Sube T → sube K → se descompone más',
          'ΔH° ≈ +161 kJ/mol']),
    ], arriba=(MO, 'ANTES DE NADA · La K', ['K = productos / reactivos, cada uno elevado a su coeficiente. Sólidos (s) y líquidos (l) NO entran.',
                                           'Kc con concentraciones (mol/L) · Kp con presiones (atm) · Kp = Kc·(R·T)^Δn (Δn = moles gas productos − reactivos).',
                                           'Le doy la vuelta → 1/K · la doblo → K² · sumo reacciones → multiplico las K.']))


def reconocer():
    return RC.tabla_reconocer(2, 'Cómo reconocer el TIPO en el enunciado', AZ, [
        ('«se introducen … mol», «Kc = …», «se disocia un … %»', 'P9-1, P9-2: lo que meto + un dato del equilibrio', 'A · tabla', RO),
        ('«se añade / se retira …», «nuevo equilibrio»', 'P9-3, P9-4', 'B · misma K', AZ),
        ('dos temperaturas, «ΔH°», «presión de vapor», «hierve»', 'P9-5 a P9-9', "C · van't Hoff", VE),
        ('agua + CS₂ / CCl₄ / orgánico, «extracción»', 'P9-10 a P9-12', 'D · reparto', NA),
        ('«¿hacia dónde se desplaza si…?» (sin números)', 'T9-5.x', 'Le Châtelier', OC),
    ])


FIGS['esquema'] = esquema
FIGS['reconocer'] = reconocer
