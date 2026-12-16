"""Dibujos del Repaso del Tema 11 (solubilidad)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import repaso_comun as RC
from labspecs_t10 import AZ, RO, VE, MO, NA

FIGS = {}
OC = '#b07800'
GR = '#555'


def esquema():
    return RC.esquema(1, 'EL ESQUEMA: ¿qué me piden? → qué hago', MO, [
        (RO, 'A1 · Solubilidad s a partir de la Kps', ['Parto la sal en iones: cada ion = s (o 2s, 3s…).', 'MX: Kps = s² · MX₂: Kps = 4s³ · MX₃: 27s⁴',
                                                         's en mol/L → × masa molar → g/L.'],
         ['P11-5: 1,000 g de PbCrO₄, Kps = 2,8·10⁻¹³', 'PbCrO₄ ⇌ Pb²⁺ + CrO₄²⁻ → Kps = s² → s = 5,3·10⁻⁷ M', 'moles = 1,000/323,19 = 3,09·10⁻³ mol',
          'V = 3,09·10⁻³ / 5,3·10⁻⁷ ≈ 5800 L de agua']),
        (AZ, 'A2 · ¿Precipita? / «empieza a precipitar»', ['Q = igual que la Kps, con lo que hay AHORA.', 'Q < Kps no precipita · Q > Kps precipita.',
                                                            '«Empieza a precipitar» = justo Q = Kps.'],
         ['P11-1: [CrO₄²⁻] = 1·10⁻⁴ M en 1,00 L, Kps(BaCrO₄) = 1,6·10⁻¹⁰', 'Empieza cuando [Ba²⁺]·[CrO₄²⁻] = Kps', '[Ba²⁺] = 1,6·10⁻¹⁰ / 1·10⁻⁴ = 1,6·10⁻⁶ M',
          '× 1,00 L × 208,23 g/mol = 0,33 mg de BaCl₂']),
        (VE, 'A3 · Mezclo dos y precipita', ['1.º mmol de cada ion; precipita como un LIMITANTE.', '2.º el ion que SOBRA (mmol / V total).',
                                            '3.º el otro sale de la Kps con el que sobra.'],
         ['P11-4: 2,50 mmol CrO₄²⁻ + 2,50 mmol Ag⁺ en 35,0 mL', '2 Ag⁺ + CrO₄²⁻ → Ag₂CrO₄: se gasta todo el Ag⁺, 1,25 mmol de sólido',
          'sobra 1,25 mmol CrO₄²⁻ / 35,0 mL = 0,0357 M', '[Ag⁺] = √(1,1·10⁻¹²/0,0357) = 5,5·10⁻⁶ M']),
        (NA, 'B · Precipitación fraccionada', ['Dos iones con el MISMO reactivo.', '1.º ¿a qué concentración de reactivo empieza cada uno?',
                                              '2.º cuando empieza el 2.º, ¿queda < 0,1 % del 1.º? → se separan.'],
         ['P11-8: CrO₄²⁻ y SO₄²⁻ 0,010 M, echo Pb²⁺', 'PbCrO₄ empieza con Pb²⁺ = 2,8·10⁻¹³/0,010 = 2,8·10⁻¹¹ M', 'PbSO₄ empieza con Pb²⁺ = 1,6·10⁻⁸/0,010 = 1,6·10⁻⁶ M',
          'queda CrO₄²⁻ = 2,8·10⁻¹³/1,6·10⁻⁶ → 0,0018 % → SÍ']),
        (OC, 'C · Hidróxidos y pH', ['M(OH)ₙ: Kps = [Mⁿ⁺]·[OH⁻]ⁿ.', '[OH⁻] = ⁿ√(Kps / [Mⁿ⁺]) → pOH → pH.',
                                    'Ese pH se fija con un TAMPÓN (Tema 10).'],
         ['P11-18: Cd²⁺ y Mg²⁺ 0,0100 M, Kps(Mg(OH)₂) = 7,1·10⁻¹²', 'Mg empieza: [OH⁻] = √(7,1·10⁻¹²/0,0100) = 2,7·10⁻⁵', 'pOH = 4,57 → pH = 9,43 (por debajo, solo cae el Cd)',
          'queda Cd = 4,5·10⁻¹⁵/(2,7·10⁻⁵)² → 0,063 % → se separan']),
        (GR, 'D · El anión es una BASE (CO₃²⁻, PO₄³⁻)', ['El pH decide cuánto anión queda libre.', '[CO₃²⁻] = Ka2·[HCO₃⁻]/[H₃O⁺]',
                                                        'Con ese anión libre → Q o Kps como en A.'],
         ['P11-20: NaHCO₃ 0,100 M + Cd²⁺, Kps(CdCO₃) = 5,2·10⁻⁸', 'anfótero: pH = (6,36 + 10,33)/2 = 8,35', '[CO₃²⁻] = 4,7·10⁻¹¹·0,100/4,5·10⁻⁹ = 1,0·10⁻³ M',
          '[Cd²⁺] máx = 5,2·10⁻⁸/1,0·10⁻³ = 5,0·10⁻⁵ M → 9,3 mg']),
    ], arriba=(MO, 'ANTES DE NADA · La Kps', ['Sal poco soluble (s) ⇌ sus iones disueltos. Kps = producto de los iones, cada uno elevado a su coeficiente.',
                                             'El sólido NO entra. La Kps solo se cumple si está SATURADA (queda sólido en el fondo).',
                                             'Ion común (un ion que ya estaba) → se disuelve MENOS · Efecto salino (iones que no son suyos) → un poco MÁS.']))


def reconocer():
    return RC.tabla_reconocer(2, 'Cómo reconocer el TIPO en el enunciado', AZ, [
        ('«solubilidad», «g/L», «cuánta agua para disolver»', 'P11-5, P11-6', 'A1 · s ↔ Kps', RO),
        ('«empieza a precipitar», «primer cristal», «¿precipita?»', 'P11-1, P11-15 b', 'A2 · Q y Kps', AZ),
        ('mezclo dos disoluciones y «qué concentraciones quedan», «g de precipitado»', 'P11-2, P11-3, P11-4', 'A3 · limitante + Kps', VE),
        ('dos iones y UN reactivo, «¿se pueden separar?»', 'P11-8 a P11-10', 'B · fraccionada', NA),
        ('hidróxido M(OH)ₙ, «pH», NH₃/NH₄Cl, tampón', 'P11-11 a P11-19', 'C · hidróxidos y pH', OC),
        ('carbonato o fosfato + un ácido o un anfótero', 'P11-20, P11-21', 'D · anión básico', GR),
    ])


FIGS['esquema'] = esquema
FIGS['reconocer'] = reconocer
