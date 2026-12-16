"""Dibujos del Repaso del Tema 7 (reacciones químicas: estequiometría, valoraciones, gravimetría y redox)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import repaso_comun as RC
from labspecs_t10 import AZ, RO, VE, MO, NA

FIGS = {}
OC = '#b07800'
GR = '#555'
RS = '#c2185b'


def esquema():
    return RC.esquema(1, 'EL ESQUEMA (1): estequiometría, ácido-base y gravimetría', MO, [
        (RO, '1A · Mezcla que reacciona a la vez', ['Dos cosas reaccionan y dan lo mismo (H₂, AgCl…).', 'x = g de una; (total − x) = g de la otra.',
                                                   'lo que da una + lo que da la otra = lo medido.'],
         ['P7-1.1: 2,05 g de Fe + Al con HCl → 0,105 g de H₂', 'H₂ = 0,105/2,016 = 0,05208 mol', 'x/55,85·1 + (2,05 − x)/26,98·3/2 = 0,05208',
          'x = 1,642 g de Fe → 80 % de Fe y 20 % de Al']),
        (AZ, '1B · Rendimiento', ['Estequiometría normal (al 100 %).', 'Lo REAL = lo teórico × rendimiento/100.',
                                  'Para OBTENER una cantidad real: divide entre el rendimiento.'],
         ['P7-1.3: 1 L de NaClO₂ 2,0 M, rendimiento 97 %', 'mol NaClO₂ = 2,0 → mol ClO₂ (2 : 2) = 2,0', 'real: 2,0 · 0,97 = 1,94 mol',
          '1,94 · 67,45 g/mol = 1,3·10² g de ClO₂']),
        (VE, '3A · Valoración directa', ['mol de lo que gasto = M·V (de la bureta).', 'proporción de la reacción → mol de lo que valoro.',
                                         'Ojo: H₂SO₄ y oxálico = 2 H → gastan 2 NaOH.'],
         ['P7-3.1: 25,0 mL de H₂SO₄ gastan 23,7 mL de NaOH 0,01713 M', 'mol NaOH = 0,0237 · 0,01713 = 4,06·10⁻⁴', 'H₂SO₄ + 2 NaOH → mol H₂SO₄ = 4,06·10⁻⁴/2 = 2,03·10⁻⁴',
          '[H₂SO₄] = 2,03·10⁻⁴/0,0250 = 8,12·10⁻³ M']),
        (NA, '3B · Retrovaloración (exceso)', ['Echo un reactivo DE MÁS y valoro lo que SOBRA.', 'lo que reaccionó = lo que eché − lo que sobró.',
                                               'con lo que reaccionó → mi muestra.'],
         ['P7-3.4: 1,245 g + 25,00 mmol HCl; sobra: 40,20 mL Ba(OH)₂ 0,1092 M', 'sobra HCl = 4,390 mmol Ba(OH)₂ · 2 = 8,780 mmol', 'reaccionan 25,00 − 8,78 = 16,22 mmol → CaCO₃ = 16,22/2 = 8,11',
          '8,11 mmol · 100,09 = 0,812 g → 65,20 %']),
        (OC, '4A · Gravimetría (peso el precipitado)', ['g de precipitado → mol (÷ su M).', 'mol del elemento que está DENTRO del precipitado.',
                                                       'Si son dos sales: x y total − x, como en 1A.'],
         ['P7-4.6: 0,8870 g de NaCl + CaCl₂ → 2,210 g de AgCl', 'Cl total = 2,210/143,32 = 0,01542 mol', 'x/58,44 + 2·(0,8870 − x)/110,98 = 0,01542',
          'x = 0,621 g de NaCl → 70,0 % NaCl, 30,0 % CaCl₂']),
    ], arriba=(MO, 'ANTES DE NADA · El camino de moles (vale para TODO el tema)', ['dato (g, mL·M, gas) → MOLES → proporción de la reacción AJUSTADA → moles de lo que busco → lo que piden (g, %, M).',
                                                                                  'g → mol: ÷ masa molar · disolución: mol = M · V (en L) · %: (parte / total)·100.',
                                                                                  'Alícuota: si valoro solo un trozo, multiplica por (volumen total / volumen del trozo).']))


def redox():
    return RC.esquema(2, 'EL ESQUEMA (2): redox, los 7 tipos', RS, [
        (RO, '1 · Valoración directa', ['mol del valorante = M·V (bureta).', 'reacción AJUSTADA → proporción.', '→ mol de lo valorado → g, %, M.'],
         ['P7-6.4: 28,72 mL de K₂Cr₂O₇ 0,05051 M; 0,9132 g de mineral', '⚗ Cr₂O₇²⁻ + 6 Fe²⁺ + 14 H⁺ → 2 Cr³⁺ + 6 Fe³⁺ + 7 H₂O', 'Cr₂O₇²⁻ = 1,4506 mmol; 1 Cr₂O₇²⁻ : 6 Fe²⁺', 'Fe = 8,704 mmol · 55,845 = 486,1 mg',
          '486,1/913,2 · 100 = 53,23 % de Fe']),
        (AZ, '2 · ¿Cuánto hace falta? (sin gasto)', ['Igual que el 1, pero me piden el volumen o los g', 'del otro reactivo que hace falta.', 'Después, igual que el tipo 1.'],
         ['P7-6.11: 30,0 mL de N₂H₄ 0,1622 M con KIO₃ 0,1070 M', '⚗ 4 IO₃⁻ + 5 N₂H₄ + 4 H⁺ → 2 I₂ + 5 N₂ + 12 H₂O', 'N₂H₄ = 4,866 mmol; 5 N₂H₄ : 4 IO₃⁻', 'IO₃⁻ = 4,866 · 4/5 = 3,893 mmol',
          'V = 3,893/0,1070 = 36,4 mL de KIO₃']),
        (VE, '3 · Camino del elemento', ['El elemento (Ca) no es redox: va dentro de algo', 'que sí lo es (oxalato). 1 Ca = 1 oxalato.', 'Después, igual que el tipo 1.'],
         ['P7-6.14: 24,2 mL de KMnO₄ 9,56·10⁻⁴ M; 10,0 mL de sangre', '⚗ Ca²⁺ + C₂O₄²⁻ → CaC₂O₄ (no redox: 1 Ca = 1 oxalato)', '⚗ 2 MnO₄⁻ + 5 H₂C₂O₄ + 6 H⁺ → 2 Mn²⁺ + 10 CO₂ + 8 H₂O', 'MnO₄⁻ = 2,314·10⁻⁵ mol; 2 MnO₄⁻ : 5 oxalato', 'oxalato = Ca = 5,784·10⁻⁵ mol · 40,078 = 2318 μg',
          '2318 μg / 10,0 mL = 232 μg de Ca por mL']),
        (NA, '4 · Contar electrones', ['No sé el producto: los e⁻ que da uno', '= los e⁻ que coge el otro.', 'Después, igual que el tipo 1.'],
         ['P7-6.18: 32,5 mL SO₃²⁻ 0,500 M + 1,390 g de KIO₃', '⚗ 2 IO₃⁻ + 5 SO₃²⁻ + 2 H⁺ → I₂ + 5 SO₄²⁻ + H₂O', 'SO₃²⁻ = 16,25 mmol · 2 e⁻ = 32,5 mmol de e⁻', 'KIO₃ = 1,390/214,0 = 6,495 mmol → 32,5/6,495 = 5 e⁻ cada I',
          'I: +5 − 5 = 0 → acaba como I₂']),
        (OC, '5 · Yodometría (el I₂ de mensajero)', ['Mi muestra fabrica I₂ y el I₂ lo valoro con tiosulfato.', '2 S₂O₃²⁻ : 1 I₂ → mol de I₂ → mi muestra.', 'Después, igual que el tipo 1.'],
         ['P7-6.20: 2,00 g de Cu; 76,5 mL de S₂O₃²⁻ 0,200 M', '⚗ 1.ª: 2 Cu²⁺ + 4 I⁻ → 2 CuI + I₂', '⚗ 2.ª: I₂ + 2 S₂O₃²⁻ → 2 I⁻ + S₄O₆²⁻', 'S₂O₃²⁻ = 15,3 mmol → I₂ = 15,3/2 = 7,65 mmol', '2 Cu²⁺ : 1 I₂ → Cu = 15,3 mmol · 63,55 = 972 mg',
          '972/2000 · 100 = 48,6 % de Cu']),
        (GR, '6 · Retrovaloración redox', ['Echo de más; valoro lo que sobra.', 'lo que reaccionó = lo que eché − lo que sobró.', 'Después, igual que el tipo 1.'],
         ['P7-6.24: 0,533 g MnO₂ + 1,179 g oxálico; sobra: 30,06 mL MnO₄⁻ 0,1 M', '⚗ 1.ª: MnO₂ + H₂C₂O₄ + 2 H⁺ → Mn²⁺ + 2 CO₂ + 2 H₂O', '⚗ 2.ª: 2 MnO₄⁻ + 5 H₂C₂O₄ + 6 H⁺ → 2 Mn²⁺ + 10 CO₂ + 8 H₂O', 'oxálico echado = 1,179/90,03 = 13,10 mmol',
          'sobra = 3,006 mmol MnO₄⁻ · 5/2 = 7,515 → reacciona 5,58 mmol = MnO₂', '5,58 · 86,94 = 485 mg → 91,0 % de MnO₂']),
        (MO, '7 · Dos valoraciones', ['Una valoración mide una parte (Fe²⁺) y otra el total;', 'la otra parte = total − la primera.', 'Después, igual que el tipo 1.'],
         ['P7-6.27: 25,0 mL; KMnO₄ (solo Fe²⁺): 23,0 mL 0,0200 M; K₂Cr₂O₇ (Fe total): 40,0 mL 0,0150 M', '⚗ 1.ª: MnO₄⁻ + 5 Fe²⁺ + 8 H⁺ → Mn²⁺ + 5 Fe³⁺ + 4 H₂O', '⚗ Zn + 2 Fe³⁺ → Zn²⁺ + 2 Fe²⁺ (paso todo a Fe²⁺)', '⚗ 2.ª: Cr₂O₇²⁻ + 6 Fe²⁺ + 14 H⁺ → 2 Cr³⁺ + 6 Fe³⁺ + 7 H₂O', 'Fe²⁺ = 0,460 mmol · 5 = 2,30 mmol → 0,0920 M',
          'Fe total = 0,600 mmol · 6 = 3,60 mmol', 'Fe³⁺ = 3,60 − 2,30 = 1,30 mmol → 0,0520 M']),
    ], arriba=(RS, 'ANTES DE NADA · Sin la reacción AJUSTADA no hay proporción', ['Ajusta con el ion-electrón: semirreacciones → átomos → O con H₂O → H con H⁺ → cargas con e⁻ → iguala los e⁻ y suma.',
                                                                                  'Las que más caen: MnO₄⁻ + 8 H⁺ + 5 e⁻ → Mn²⁺ + 4 H₂O · Cr₂O₇²⁻ + 14 H⁺ + 6 e⁻ → 2 Cr³⁺ + 7 H₂O',
                                                                                  'Fe²⁺ → Fe³⁺ + e⁻ · H₂C₂O₄ → 2 CO₂ + 2 H⁺ + 2 e⁻ · 2 S₂O₃²⁻ → S₄O₆²⁻ + 2 e⁻ · I₂ + 2 e⁻ → 2 I⁻']))


def reconocer():
    return RC.tabla_reconocer(3, 'Cómo reconocer el TIPO en el enunciado', AZ, [
        ('«mezcla», «aleación», dos cosas que dan lo mismo', 'P7-1.1, P7-1.2, P7-4.6', '1A / 4A · x y total − x', RO),
        ('«rendimiento del … %», varios pasos', 'P7-1.3 a P7-1.5', '1B · × rendimiento', AZ),
        ('ácido + base, bureta, «se gastan … mL», «estandarizar»', 'P7-3.1 a P7-3.3', '3A · valoración directa', VE),
        ('«en exceso» y luego «el exceso se valora con…»', 'P7-3.4 a 3.8, P7-6.23, 6.24', '3B / redox 6 · retro', NA),
        ('«precipitado», «se filtra, se seca y se pesa»', 'P7-4.1 a P7-4.7', '4A · gravimetría', OC),
        ('KMnO₄, K₂Cr₂O₇, I₂, tiosulfato, «se oxida / se reduce»', 'P7-6.1 a P7-6.28', 'redox → mira sus 7 tipos', RS),
        ('KI en exceso → I₂ → tiosulfato', 'P7-6.20 a P7-6.22', 'redox 5 · yodometría', OC),
    ], xcol=455)


FIGS['esquema'] = esquema
FIGS['redox'] = redox
FIGS['reconocer'] = reconocer
