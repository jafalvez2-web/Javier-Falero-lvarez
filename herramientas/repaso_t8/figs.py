"""Dibujos del Repaso del Tema 8 (disoluciones)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import repaso_comun as RC
from labspecs_t10 import AZ, RO, VE, MO, NA

FIGS = {}
OC = '#b07800'
GR = '#555'
RS = '#c2185b'


def esquema():
    return RC.esquema(1, 'EL ESQUEMA: ¿qué me da y qué me piden? → qué hago', MO, [
        (RO, 'A · De la concentración a la propiedad', ['Me dan g, %, M… y piden ΔT, ΔP o Π.', '1.º paso a la concentración de su fórmula (m, M o x).',
                                                        '2.º aplico la fórmula (× i si es una sal).'],
         ['P8-4: 20 g de NaCl en 1 kg de agua, Ke = 0,512', 'moles = 20/58,44 = 0,342 → m = 0,342 mol/kg', 'NaCl → Na⁺ + Cl⁻: i = 2',
          'ΔTe = i·Ke·m = 2·0,512·0,342 = 0,35 °C']),
        (AZ, 'B · Masa molar con una coligativa', ['Me dan ΔT o Π y los gramos; piden M.', '1.º de la coligativa saco los MOLES.',
                                                  '2.º M = gramos / moles.'],
         ['P8-6: 3,24 g de S en 40,0 g de benceno, ΔTe = 0,810, Ke = 2,53', 'm = 0,810/2,53 = 0,320 mol/kg', 'moles = 0,320·0,0400 = 0,0128 mol',
          'M = 3,24/0,0128 = 253 → 253/32 ≈ 8 → S₈']),
        (VE, 'C · Mezcla de dos solutos', ['Dos solutos y una masa total.', 'x = g de uno; (total − x) = g del otro.',
                                          'partículas de los dos = las de la coligativa.'],
         ['P8-10: 10,2 g de NaCl + sacarosa, 0,250 L, Π = 7,32 atm', 'c = Π/(R·T) = 0,301 M → 0,0753 mol de partículas', '2x/58,44 + (10,2 − x)/342,3 = 0,0753',
          'x = 1,45 g de NaCl → 14,3 %']),
        (NA, 'D · El i real (no sale entero)', ['Me dan lo medido y comparo con lo esperado.', 'i real = lo medido / lo que daría sin i.',
                                               'Sale menor que el ideal: pares iónicos.'],
         ['P8-12: Pb(NO₃)₂ 1,00 m, ΔTf = 4,892 °C, Kf = 1,86', 'Sin i: ΔTf = 1,86·1,00 = 1,86 °C', 'i = 4,892/1,86 = 2,63',
          'esperado 3 (Pb²⁺ + 2 NO₃⁻) → menor: pares iónicos']),
        (OC, 'E · Raoult con dos líquidos volátiles', ['Dos líquidos que se evaporan los dos.', 'P(A) = x(A)·P⁰(A) (líquido) · P(T) = P(A) + P(B)',
                                                      'En el vapor: y(A) = P(A) / P(T).'],
         ['P8-16: 25 g A (M 100) + 25 g B (M 110), P⁰ = 95 y 42 mmHg', 'n: 0,250 y 0,227 → x(A) = 0,524, x(B) = 0,476', 'P(A) = 0,524·95 = 49,8 · P(B) = 0,476·42 = 20,0',
          'P(T) = 69,8 ≈ 70 mmHg · y(A) = 49,8/69,8 = 0,71']),
        (RS, 'F · ¿Ideal o no? (desviaciones)', ['Comparo la P medida con la de Raoult.', 'P medida < Raoult → A–B más fuertes → ΔHsol < 0.',
                                               'P medida > Raoult → A–B más débiles → ΔHsol > 0.'],
         ['P8-20: acetona + cloroformo, P⁰ = 180 y 160 mmHg', 'x(acetona) = 0,408 → Raoult: 0,408·180 + 0,592·160 = 168', 'medida 147 < 168 → desviación NEGATIVA',
          'adhesión > cohesión · ΔHsol < 0']),
        (GR, 'G · Dos vasos en un recipiente cerrado', ['El agua pasa del diluido al concentrado (por el vapor).', 'Al final, los dos con LA MISMA concentración.',
                                                       'Moles de soluto no cambian; el agua total, tampoco.'],
         ['P8-25: sacarosa 2,50 g / 85,0 g de agua · urea 0,515 g / 92,5 g de agua', 'moles: 7,30·10⁻³ y 8,58·10⁻³ · agua total 177,5 g',
          'm final = (7,30·10⁻³ + 8,58·10⁻³)/0,1775 = 0,0895 mol/kg en los dos', 'sacarosa: 7,30·10⁻³/0,0895 = 81,6 g de agua → pasan 3,4 g a la urea']),
    ], arriba=(MO, 'ANTES DE NADA · Qué concentración va en cada fórmula', ['ΔP = x(soluto)·P⁰ (fracción molar) · ΔTe = i·Ke·m · ΔTf = i·Kf·m (molalidad: mol/kg de DISOLVENTE)',
                                                                           'Π = i·M·R·T (molaridad: mol/L de DISOLUCIÓN; R = 0,08206; T en K)',
                                                                           'i = trozos en que se rompe: azúcar, urea 1 · NaCl 2 · CaCl₂, Pb(NO₃)₂ 3 (el real, un poco menos).']))


def reconocer():
    return RC.tabla_reconocer(2, 'Cómo reconocer el TIPO en el enunciado', AZ, [
        ('da la concentración (g, %, M) y pide ΔT, ΔP o Π', 'P8-1 a P8-4', 'A · aplicar fórmula', RO),
        ('da ΔT o Π y los gramos; pide masa molar o fórmula', 'P8-5 a P8-9', 'B · M = g / mol', AZ),
        ('dos solutos y una masa total; «% de cada uno»', 'P8-10, P8-11', 'C · x y total − x', VE),
        ('pide i, o compara lo esperado con lo medido', 'P8-12, P8-13', 'D · i real', NA),
        ('dos líquidos volátiles, «vapor», «presiones de vapor»', 'P8-16 a P8-19', 'E · Raoult + Dalton', OC),
        ('P medida frente a Raoult, «ΔHsol», «fuerzas»', 'P8-20 a P8-24', 'F · desviaciones', RS),
        ('dos disoluciones en un recipiente cerrado', 'P8-25', 'G · misma concentración', GR),
    ])


FIGS['esquema'] = esquema
FIGS['reconocer'] = reconocer
