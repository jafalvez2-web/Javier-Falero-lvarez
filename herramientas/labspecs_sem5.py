"""Dibujos del Seminario 5 (Temas 10 y 11), grupo A."""
import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'redox_tipos'))
from lab2 import *
from comun import chip, elec

D = {}
FW = 720


def fig(h, c):
    return svg(FW, h, c)


def nota(x, y, lineas, size=11.5, color='#222'):
    return ''.join(texto(x, y + i * (size + 4), l, size, 'bold' if i == 0 else 'normal', '#7209b9' if i == 0 else color, 'start') for i, l in enumerate(lineas))


def barra(x0, y, w, segs, alto=46):
    """segs = [(fracción, color, texto1, texto2)]"""
    o, x = [], x0
    for f, c, t1, t2 in segs:
        ww = w * f
        o.append(f"<rect x='{x}' y='{y}' width='{ww}' height='{alto}' fill='{c}' stroke='#444'/>")
        o.append(texto(x + ww / 2, y + 20, t1, 12, 'bold', '#222'))
        o.append(texto(x + ww / 2, y + 37, t2, 11.5, 'normal', '#222'))
        x += ww
    return ''.join(o)


def flecha_h(x1, y1, x2, y2, color='#7209b9', txt=None):
    o = f"<path d='M{x1} {y1} L{x2} {y2}' stroke='{color}' stroke-width='2.2' marker-end='url(#pta)'/>"
    if txt:
        o += texto((x1 + x2) / 2, (y1 + y2) / 2 - 7, txt, 10.5, 'bold', color)
    return o


# ------------------------------------------------------------- A1 formiato de amonio
def a1():
    o = []
    o.append(numero(16, 24, 1, 'La sal en agua: dos iones débiles'))
    o.append(vaso(110, 240, 140, 130, '#eef3fb', .7, [('NH₄⁺', 'r'), ('HCOO⁻', 'r'), ('NH₄⁺', 'r'), ('HCOO⁻', 'r')]))
    o.append(nota(40, 268, ['HCOONH₄ 0,050 M', '→ NH₄⁺ + HCOO⁻', '(2 partículas por fórmula)']))
    # zoom
    o.append(f"<rect x='240' y='50' width='465' height='205' rx='14' fill='#fbfdff' stroke='#9aa3ab' stroke-width='2' stroke-dasharray='7 4'/>")
    o.append(texto(258, 72, 'ZOOM · cada ion hace su pequeña reacción con el agua', 12, 'bold', '#7d868e', 'start'))
    o.append(chip(320, 112, 'NH₄⁺', 'ox', 14))
    o.append(flecha_h(355, 112, 430, 112, '#c0392b', 'da H⁺'))
    o.append(chip(480, 112, 'NH₃ + H₃O⁺', 'gris', 13))
    o.append(texto(640, 104, 'ácido débil', 11.5, 'bold', '#c0392b'))
    o.append(texto(640, 120, 'pKa = 14 − 4,75 = 9,25', 11, 'normal', '#333'))
    o.append(chip(320, 182, 'HCOO⁻', 'red', 14))
    o.append(flecha_h(362, 182, 430, 182, '#2f6fb3', 'coge H⁺'))
    o.append(chip(480, 182, 'HCOOH + OH⁻', 'gris', 13))
    o.append(texto(640, 174, 'base débil', 11.5, 'bold', '#2f6fb3'))
    o.append(texto(640, 190, 'pKa(HCOOH) = 3,75', 11, 'normal', '#333'))
    o.append(texto(472, 236, 'uno sube el pH y otro lo baja: se compensan → pH = (3,75 + 9,25)/2 = 6,5', 11.5, 'bold', '#7209b9'))
    # parte b
    o.append(numero(16, 330, 2, 'b) Añado HCl: el HCOO⁻ se convierte en HCOOH'))
    o.append(pipeta(110, 352, 430, 'acido'))
    o.append(texto(135, 380, 'HCl 0,150 M', 11, 'bold', '#7209b9', 'start'))
    o.append(vaso(110, 560, 140, 120, '#eef3fb', .7, [('HCOOH', 'p'), ('HCOO⁻', 'r'), ('NH₄⁺', 'e')]))
    o.append(nota(40, 588, ['HCOO⁻ + H⁺ → HCOOH', 'queda una mezcla HCOOH / HCOO⁻', '= tampón de pH ≈ pKa = 3,75']))
    o.append(texto(470, 360, '100 mL × 0,050 M = 5,00 mmol de HCOO⁻ al principio', 12.5, 'bold', '#7209b9'))
    o.append(barra(250, 380, 440, [(1.80 / 5, '#c8b6ef', 'HCOOH', '1,80 mmol'), (3.20 / 5, '#9cc3ee', 'HCOO⁻ que queda', '3,20 mmol')]))
    o.append(texto(470, 452, 'cada H⁺ del HCl convierte 1 HCOO⁻ en 1 HCOOH', 12, 'normal', '#333'))
    o.append(texto(470, 476, 'pH 4,0 = 3,75 + log (HCOO⁻ / HCOOH)  →  HCOO⁻ / HCOOH = 1,78', 12.5, 'bold', '#222'))
    o.append(caja(250, 500, 440, 70, ['¿Por qué HCl y no NaOH?', 'pH 4 está cerca del pKa del HCOOH (3,75): necesito HCOOH', 'con NaOH saldría NH₃/NH₄⁺, un tampón de pH ≈ 9,25'], '#0a5d0a', '#f2fbf2'))
    return fig(640, ''.join(o))


D['A1'] = a1


# ------------------------------------------------------------- A2 curva del malónico
def a2():
    o = []
    gx0, gy0, gw, gh = 80, 330, 400, 270
    o.append(numero(16, 24, 1, 'La curva de valoración (pH frente a mL de NaOH)'))
    o.append(f"<line x1='{gx0}' y1='{gy0}' x2='{gx0+gw}' y2='{gy0}' stroke='#444' stroke-width='1.5' marker-end='url(#pta)'/>")
    o.append(f"<line x1='{gx0}' y1='{gy0}' x2='{gx0}' y2='{gy0-gh}' stroke='#444' stroke-width='1.5' marker-end='url(#pta)'/>")
    o.append(texto(gx0 + gw, gy0 + 32, 'mL de NaOH', 11, 'bold', '#444', 'end'))
    o.append(texto(gx0 + 6, gy0 - gh - 6, 'pH', 11, 'bold', '#444', 'start'))
    X = lambda v: gx0 + v / 60 * gw
    Y = lambda p: gy0 - p / 13 * gh
    for p in (2, 4, 6, 8, 10, 12):
        o.append(f"<line x1='{gx0-4}' y1='{Y(p)}' x2='{gx0}' y2='{Y(p)}' stroke='#444'/>" + texto(gx0 - 8, Y(p) + 4, str(p), 10, 'normal', '#444', 'end'))
    for v in (0, 12.5, 25, 37.5, 50):
        o.append(f"<line x1='{X(v)}' y1='{gy0}' x2='{X(v)}' y2='{gy0+4}' stroke='#444'/>" + texto(X(v), gy0 + 16, str(v).replace('.', ','), 10, 'normal', '#444'))
    Ka1, Ka2 = 10 ** -2.83, 10 ** -5.69

    def ph(v):
        n0, nb, V = 25.0, v, 100 + v
        if v < 0.5:
            return 1.72
        if nb < n0 - 0.4:
            return 2.83 + math.log10(nb / (n0 - nb))
        if nb < n0 + 0.4:
            return 4.26
        if nb < 2 * n0 - 0.4:
            return 5.69 + math.log10((nb - n0) / (2 * n0 - nb))
        if nb < 2 * n0 + 0.3:
            return 9.46
        return 14 + math.log10((nb - 2 * n0) / V)
    pts = []
    v = 0.0
    while v <= 58:
        pts.append(f"{X(v):.1f},{Y(min(max(ph(v), 1.72), 12.9)):.1f}")
        v += 0.25
    o.append(f"<polyline points='{' '.join(pts)}' fill='none' stroke='#7209b9' stroke-width='2.5'/>")
    P = [(0, 1.72, '1'), (12.5, 2.83, '2'), (25, 4.26, '3'), (37.5, 5.69, '4'), (50, 9.46, '5')]
    for v, p, n in P:
        o.append(f"<circle cx='{X(v)}' cy='{Y(p)}' r='7' fill='#d35400'/>" + texto(X(v), Y(p) + 4, n, 9.5, 'bold', 'white'))
    # especies
    o.append(numero(500, 24, 2, '¿Qué hay en cada punto?'))
    filas = [('1', '0 mL', 'solo H₂A', 'pH con Ka1'), ('2', '12,5 mL', 'mitad H₂A, mitad HA⁻', 'pH = pKa1'),
             ('3', '25,0 mL', 'todo HA⁻ (anfótero)', 'pH = (pKa1+pKa2)/2'), ('4', '37,5 mL', 'mitad HA⁻, mitad A²⁻', 'pH = pKa2'),
             ('5', '50,0 mL', 'todo A²⁻ (base)', 'pH con Kb = Kw/Ka2')]
    for i, (n, v, esp, f) in enumerate(filas):
        y = 70 + i * 54
        o.append(f"<circle cx='512' cy='{y}' r='10' fill='#d35400'/>" + texto(512, y + 4, n, 11, 'bold', 'white'))
        o.append(texto(530, y - 4, f'{v} · {esp}', 11.5, 'bold', '#222', 'start'))
        o.append(texto(530, y + 13, f, 11, 'normal', '#7209b9', 'start'))
    o.append(caja(30, 370, 660, 74, ['H₂A = ácido malónico (2 H⁺): 100 mL × 0,250 M = 25,0 mmol',
                                     'Cada 25,0 mL de NaOH 1,00 M (25,0 mmol) le quitan UN H⁺ a todo el ácido',
                                     'equivalencias a 25,0 y 50,0 mL · semiequivalencias a la mitad: 12,5 y 37,5 mL']))
    return fig(460, ''.join(o))


D['A2'] = a2


# ------------------------------------------------------------- A3 tampón fosfato
def a3():
    o = []
    o.append(numero(16, 24, 1, 'Mido el KH₂PO₄'))
    o.append(vaso(100, 230, 110, 140, '#eef3fb', .72, [('H₂PO₄⁻', 'r'), ('K⁺', 'e'), ('H₂PO₄⁻', 'r')]))
    o.append(nota(40, 258, ['KH₂PO₄ 1,5 M', '¿cuántos mL?']))
    o.append(numero(200, 24, 2, 'Peso el K₃PO₄'))
    o.append(balanza(280, 200, '¿ g ?', 'K₃PO₄ sólido'))
    o.append(nota(225, 258, ['aporta PO₄³⁻', '(base fuerte del trío)']))
    o.append(flecha(340, 150, 400, 150, 'mezclo y|enraso'))
    o.append(numero(400, 24, 3, 'Reaccionan y enraso a 500 mL'))
    o.append(aforado(500, 240, 170, '#eef3fb'))
    o.append(nota(545, 110, ['PO₄³⁻ + H₂PO₄⁻', '→ 2 HPO₄²⁻', 'queda H₂PO₄⁻ / HPO₄²⁻', '= tampón de pKa2 = 7,21']))
    o.append(texto(FW / 2, 320, 'Todo el fosfato junto: 0,90 M × 0,500 L = 0,450 mol', 13, 'bold', '#7209b9'))
    o.append(barra(60, 336, 600, [(0.2784 / .45, '#9cc3ee', 'H₂PO₄⁻ (ácido)', '0,278 mol'), (0.1716 / .45, '#c8b6ef', 'HPO₄²⁻ (base)', '0,172 mol')]))
    o.append(texto(FW / 2, 406, 'pH 7,00 = 7,21 + log (HPO₄²⁻ / H₂PO₄⁻)  →  HPO₄²⁻ / H₂PO₄⁻ = 0,617', 12.5, 'bold', '#222'))
    o.append(caja(60, 420, 600, 70, ['Cada PO₄³⁻ del K₃PO₄ se come un H₂PO₄⁻ y salen 2 HPO₄²⁻',
                                     'por eso: mol de K₃PO₄ = HPO₄²⁻ / 2 · y el KH₂PO₄ es el resto del fosfato']))
    return fig(504, ''.join(o))


D['A3'] = a3


# ------------------------------------------------------------- A4 precipitación fraccionada
def a4():
    o = []
    o.append(numero(16, 24, 1, 'Ag⁺ y Ba²⁺ juntos; añado CrO₄²⁻ gota a gota'))
    o.append(bureta(110, 50, 150, ['K₂CrO₄'], None, y_base=271, liquido='#f7e27a'))
    o.append(erlenmeyer(110, 270, 120, 100, '#eef3fb', .5, [('Ag⁺', 'r'), ('Ba²⁺', 'r'), ('Ag⁺', 'r')]))
    o.append(nota(40, 290, ['0,05 M de cada uno']))
    # eje log
    x0, x1, y = 250, 700, 140
    o.append(texto(475, 60, 'Cuánto CrO₄²⁻ hace falta para que precipite cada uno', 13, 'bold', '#7209b9'))
    o.append(f"<line x1='{x0}' y1='{y}' x2='{x1}' y2='{y}' stroke='#444' stroke-width='2' marker-end='url(#pta)'/>")
    L = lambda c: x0 + (math.log10(c) + 11) / 3.2 * (x1 - x0 - 20)
    for e in (-11, -10, -9, -8):
        o.append(f"<line x1='{L(10**e)}' y1='{y-5}' x2='{L(10**e)}' y2='{y+5}' stroke='#444'/>" + texto(L(10 ** e), y + 20, f'10^{e}'.replace('^', '').replace('-', '⁻').replace('10⁻11', '10⁻¹¹').replace('10⁻10', '10⁻¹⁰').replace('10⁻9', '10⁻⁹').replace('10⁻8', '10⁻⁸'), 10, 'normal', '#444'))
    o.append(texto(x1, y + 38, '[CrO₄²⁻] (M) →', 10.5, 'bold', '#444', 'end'))
    for c, col, t, t2, dy, anc, dx in ((4.4e-10, '#c0392b', 'Ag₂CrO₄ (rojo)', '4,4·10⁻¹⁰ M: precipita 1.º', 0, 'end', -6), (2.4e-9, '#b38f00', 'BaCrO₄ (amarillo)', '2,4·10⁻⁹ M: precipita 2.º', 0, 'start', 6)):
        o.append(f"<line x1='{L(c)}' y1='{y-50}' x2='{L(c)}' y2='{y+5}' stroke='{col}' stroke-width='3'/>")
        o.append(texto(L(c) + dx, y - 38, t, 11.5, 'bold', col, anc))
        o.append(texto(L(c) + dx, y - 23, t2, 10.5, 'normal', col, anc))
    # cuánto Ag queda
    o.append(texto(475, 210, 'Cuando empieza a precipitar el BaCrO₄, ¿cuánto Ag⁺ queda disuelto?', 12.5, 'bold', '#222'))
    o.append(barra(260, 226, 420, [(0.572, '#e9a7a7', 'Ag⁺ ya precipitado', '57 %'), (0.428, '#9cc3ee', 'Ag⁺ disuelto', '0,0214 M = 43 %')]))
    o.append(caja(30, 300, 660, 78, ['Separación cuantitativa (Tema 11, diap. 10): tiene que precipitar el 99,9 % o más',
                                     'del primero (quedar < 0,1 %) ANTES de que empiece el segundo',
                                     'aquí queda un 43 % de Ag⁺ disuelto → NO se pueden separar cuantitativamente']))
    return fig(392, ''.join(o))


D['A4'] = a4
