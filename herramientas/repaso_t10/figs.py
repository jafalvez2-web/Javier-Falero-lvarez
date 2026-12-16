"""Dibujos del Repaso de ácido-base (Tema 10): el esquema de qué fórmula usar."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import labspecs_t10 as L
from labspecs_t10 import t, fig, FW, AZ, RO, VE, MO, NA, flechita

FIGS = {}
GR = '#555'


def _caja(x, y, w, h, col, titulo, lineas, fondo='white', fs=10.5):
    o = [f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='8' fill='{fondo}' stroke='{col}' stroke-width='2'/>",
         t(x + 10, y + 19, titulo, 12, 'bold', col, 'start')]
    for i, l in enumerate(lineas):
        o.append(t(x + 10, y + 37 + i * 15, l, fs, 'normal', '#222', 'start'))
    return ''.join(o)


def esquema():
    o = [L._cab(1, 'EL ESQUEMA: ¿qué hay en el vaso? → esa es la fórmula', MO)]
    # paso 1
    o.append(_caja(20, 48, 680, 76, RO, 'PASO 1 · ¿He echado un FUERTE (HCl, NaOH, KOH, H₂SO₄) a un DÉBIL?',
                   ['SÍ → reaccionan hasta el final (→). Haz PRIMERO la tabla de mmol (antes / reacciona / queda).',
                    '        Lo que te importa es la fila «queda»: con eso vas al PASO 2.',
                    'NO (lo he disuelto solo, o he mezclado dos cosas que no reaccionan) → ve directo al PASO 2.'], '#fff5f5'))
    o.append(flechita(360, 126, 360, 146, MO, 3))
    o.append(t(360, 162, 'PASO 2 · Mira QUÉ queda en el vaso y elige la caja:', 12.5, 'bold', MO))
    cajas = [
        (RO, '① Ácido FUERTE solo (o sobra)', ['HCl, HNO₃, H₂SO₄…', 'pH = −log[H₃O⁺]', '[H₃O⁺] = c (o mmol que sobran / V)'],
         ['Enunciado: «HCl 0,010 M»', 'HCl → H₃O⁺ + Cl⁻ (Cl⁻ espectador, lo tacho)', 'Lista: H₃O⁺ 0,010 M', 'pH = −log 0,010 = 2,00']),
        (AZ, '② Base FUERTE sola (o sobra)', ['NaOH, KOH…', 'pOH = −log[OH⁻] → pH = 14 − pOH', '[OH⁻] = c (o mmol que sobran / V)'],
         ['Enunciado: «NaOH 0,050 M»', 'NaOH → Na⁺ + OH⁻ (Na⁺ espectador)', 'Lista: OH⁻ 0,050 M', 'pOH = −log 0,050 = 1,30 → pH = 12,70']),
        (NA, '③ Ácido DÉBIL solo', ['HA, CH₃COOH, NH₄⁺, H₃PO₄ (solo Ka1)…', 'tabla con x: x = √(Ka·c) = [H₃O⁺]', 'pH = −log x'],
         ['Enunciado: «NH₄Cl 0,500 M» (pKb NH₃ = 4,74)', 'NH₄Cl → NH₄⁺ + Cl⁻ (Cl⁻ espectador)', 'Lista: solo NH₄⁺ (ácido débil). Ka = 10⁻⁹·²⁶ = 5,5·10⁻¹⁰',
          'x = √(5,5·10⁻¹⁰ · 0,500) = 1,66·10⁻⁵ → pH = 4,78']),
        (VE, '④ Base DÉBIL sola', ['NH₃, A⁻, CH₃COO⁻, CO₃²⁻, aminas…', 'Kb = Kw/Ka de su pareja; x = √(Kb·c) = [OH⁻]', 'pOH = −log x → pH = 14 − pOH'],
         ['Enunciado: «NaNO₂ 0,050 M» (pKa HNO₂ = 3,35)', 'NaNO₂ → Na⁺ + NO₂⁻ (Na⁺ espectador)', 'Lista: solo NO₂⁻. Kb = 10⁻¹⁴/4,5·10⁻⁴ = 2,22·10⁻¹¹',
          'x = √(2,22·10⁻¹¹ · 0,050) = 1,05·10⁻⁶ → pOH 5,98 → pH 8,02']),
        (MO, '⑤ ANFÓTERO solo (el del medio)', ['HCO₃⁻, H₂PO₄⁻, HPO₄²⁻, HA⁻…', 'pH = (pKa de su izquierda + pKa de su derecha)/2', 'no hace falta la concentración'],
         ['Enunciado: «KHCO₃ 0,250 M» (pKa1 6,36; pKa2 10,33)', 'KHCO₃ → K⁺ + HCO₃⁻ (K⁺ espectador)', 'Lista: solo HCO₃⁻ (H₂CO₃ — HCO₃⁻ — CO₃²⁻)',
          'pH = (6,36 + 10,33)/2 = 8,35']),
        ('#b07800', '⑥ Ácido + SU base a la vez = TAMPÓN', ['HA y A⁻ · NH₄⁺ y NH₃ · H₂PO₄⁻ y HPO₄²⁻…', 'pH = pKa + log(base / ácido)', 'vale con mmol (no hace falta el volumen)'],
         ['«25,0 mL KH₂PO₄ 0,320 M + 35,0 mL K₂HPO₄ 0,291 M»', 'mmol: 25,0·0,320 = 8,00 · 35,0·0,291 = 10,19', 'Lista: 8,00 H₂PO₄⁻ + 10,19 HPO₄²⁻ (vecinos, pKa2 7,21)',
          'pH = 7,21 + log(10,19/8,00) = 7,31']),
    ]
    HB = 172
    for i, (col, tit, ls, ej) in enumerate(cajas):
        x = 20 + (i % 2) * 345
        y = 176 + (i // 2) * (HB + 10)
        o.append(_caja(x, y, 335, HB, col, tit, ls))
        o.append(f"<rect x='{x+6}' y='{y+80}' width='323' height='{HB-86}' rx='6' fill='#fffbe6' stroke='{col}' stroke-dasharray='4 3'/>")
        o.append(t(x + 12, y + 96, 'EJEMPLO', 10.5, 'bold', col, 'start'))
        for j, l in enumerate(ej):
            o.append(t(x + 12, y + 112 + j * 14.5, l, 9.6, 'bold' if j == len(ej) - 1 else 'normal', '#222', 'start'))
    y = 176 + 3 * (HB + 10)
    H7 = 158
    o.append(_caja(20, y, 680, H7, GR, '⑦ Un fuerte que SOBRA + un débil → manda el FUERTE (cajas ① o ②)',
                   ['El débil también aporta algo, pero es una miseria al lado del fuerte: ni lo cuentes.',
                    'Ojo: aquí SÍ necesitas el volumen TOTAL (lo del vaso + lo que has echado).'], '#f7f7f7'))
    o.append(f"<rect x='26' y='{y+66}' width='668' height='{H7-72}' rx='6' fill='#fffbe6' stroke='{GR}' stroke-dasharray='4 3'/>")
    o.append(t(32, y + 82, 'EJEMPLO', 10.5, 'bold', GR, 'start'))
    ej7 = ['Enunciado: «100 mL de HNO₂ 0,10 M + 105 mL de NaOH 0,10 M»  →  echo 10 mmol HNO₂ y 10,5 mmol OH⁻',
           'Hay fuerte + débil → tabla: HNO₂ + OH⁻ → NO₂⁻ + H₂O · antes 10 / 10,5 / 0 · queda 0 / 0,5 / 10',
           'Lista: 10 NO₂⁻ + 0,5 OH⁻ (sobra el fuerte) → manda el OH⁻, con el volumen TOTAL 100 + 105 = 205 mL',
           '[OH⁻] = 0,5/205 = 2,44·10⁻³ M → pOH = 2,61 → pH = 11,39']
    for j, l in enumerate(ej7):
        o.append(t(32, y + 98 + j * 15, l, 10, 'bold' if j == 3 else 'normal', '#222', 'start'))
    return fig(y + H7 + 10, ''.join(o))


def _mol(cx, cy, txt, col, r=30):
    return f"<ellipse cx='{cx}' cy='{cy}' rx='{r+14}' ry='22' fill='white' stroke='{col}' stroke-width='2.5'/>" + t(cx, cy + 5, txt, 13, 'bold', col)


def fila():
    o = [L._cab(2, 'La FILA: dónde está tu especie te dice qué es y qué pKa usar', VE)]
    xs = (95, 285, 475, 630)
    nom = ('H₃PO₄', 'H₂PO₄⁻', 'HPO₄²⁻', 'PO₄³⁻')
    cols = (RO, MO, MO, AZ)
    y = 120
    for i in range(3):
        o.append(flechita(xs[i] + 46, y, xs[i + 1] - 48, y, '#999', 2.2))
        o.append(t((xs[i] + xs[i + 1]) / 2, y - 12, f'pKa{i+1} = {("2,15", "7,20", "12,38")[i]}', 11, 'bold', '#444'))
        o.append(t((xs[i] + xs[i + 1]) / 2, y + 22, 'pierde 1 H →', 9.5, 'normal', '#777'))
    for x, n, c in zip(xs, nom, cols):
        o.append(_mol(x, y, n, c))
    o.append(t(FW / 2, 64, 'Ejemplo: el ácido fosfórico (3 H). Cada flecha = pierde un H. Entre cada dos, su pKa.', 11, 'normal', '#222'))
    lab = (('EXTREMO izquierdo', 'solo puede DAR H', '→ ácido débil (Ka1)', RO),
           ('EN MEDIO', 'puede dar Y coger', '→ anfótero: (2,15 + 7,20)/2', MO),
           ('EN MEDIO', 'puede dar Y coger', '→ anfótero: (7,20 + 12,38)/2', MO),
           ('EXTREMO derecho', 'solo puede COGER H', '→ base débil|(Kb = Kw/Ka3)', AZ))
    for x, (a, b, c, col) in zip(xs, lab):
        o.append(t(x, y + 46, a, 10.5, 'bold', col) + t(x, y + 61, b, 9.5, 'normal', '#333') + ''.join(t(x, y + 76 + 13 * k, cc, 9.5, 'bold', '#222') for k, cc in enumerate(c.split('|'))))
    # parejas = tampón
    yb = 250
    for i in range(3):
        a, b = xs[i], xs[i + 1]
        o.append(f"<path d='M{a} {yb} L{a} {yb+14} L{b} {yb+14} L{b} {yb}' fill='none' stroke='#b07800' stroke-width='2'/>")
        o.append(t((a + b) / 2, yb + 32, f'juntos = TAMPÓN con pKa{i+1}', 10.5, 'bold', '#b07800'))
    o.append(L.caja(30, 300, FW - 60, 62, ['La regla: dos VECINOS juntos = tampón (el pKa que hay ENTRE ellos).',
                                            'Uno solo en un EXTREMO = ácido o base débil. Uno solo EN MEDIO = anfótero (media de sus dos pKa).'], '#b07800', '#fff8e6'))
    return fig(372, ''.join(o))


def reconocer():
    o = [L._cab(3, 'Cómo reconocerlo en el ENUNCIADO', AZ)]
    filas = [('«sal de sodio / potasio» de un ácido débil', 'acetato sódico, formiato potásico, Na₂CO₃', '④ base débil', VE),
             ('«cloruro de amonio» o de X-amonio', 'NH₄Cl, cloruro de trimetilamonio', '③ ácido débil', NA),
             ('«hidrógeno» / «bi-» / «dihidrógeno»', 'NaHCO₃, KH₂PO₄, Na₂HPO₄, NaHSO₃', '⑤ anfótero', MO),
             ('dos cosas de la MISMA pareja juntas', 'NH₃ + NH₄Cl · CH₃COOH + CH₃COONa', '⑥ tampón', '#b07800'),
             ('«añado / echo HCl o NaOH»', 'lo que sea + un fuerte', 'tabla de mmol 1.º', RO),
             ('«valoro» / «curva de valoración»', 'puntos: inicio, mitad, equivalencia, me paso', 'tabla en cada punto', AZ)]
    y = 52
    o.append(t(30, y + 8, 'Si lees…', 11, 'bold', GR, 'start') + t(330, y + 8, 'por ejemplo', 11, 'bold', GR, 'start') + t(560, y + 8, 'es…', 11, 'bold', GR, 'start'))
    y += 20
    for a, b, c, col in filas:
        o.append(f"<rect x='20' y='{y}' width='680' height='34' rx='6' fill='#fafafa' stroke='#ddd'/>")
        o.append(t(30, y + 22, a, 10.5, 'bold', '#222', 'start') + t(330, y + 22, b, 10, 'normal', '#444', 'start') + t(560, y + 22, c, 10.5, 'bold', col, 'start'))
        y += 40
    return fig(y + 6, ''.join(o))


FIGS['esquema'] = esquema
FIGS['fila'] = fila
FIGS['reconocer'] = reconocer
