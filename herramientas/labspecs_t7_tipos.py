"""Dibujos de «La teoría que necesitas para este tipo (explicada desde cero)» del Tema 7.

Mismo estilo que el resto (lab2.py). build_t7_planteamientos.py los escribe en img/t7_T*.svg
"""
from lab2 import *

D = {}
FW = 720
AZ, RO, VE, MO, NA = '#2f6fb3', '#c0392b', '#0a7a3a', '#7209b9', '#d35400'


def fig(h, c):
    return svg(FW, h, c)


def t(x, y, s, size=11.5, w='normal', c='#222', a='middle'):
    return texto(x, y, s, size, w, c, a)


def lineas(x, y, ls, size=11.5, a='start', c='#222', first=MO):
    return ''.join(texto(x, y + i * (size + 4), l, size, 'bold' if i == 0 else 'normal', first if i == 0 else c, a) for i, l in enumerate(ls))


def bola(x, y, c, r=7, txt=None, tc='#222'):
    o = f"<circle cx='{x}' cy='{y}' r='{r}' fill='{c}' stroke='#333' stroke-width='.7'/>"
    if txt:
        o += t(x, y + 3.5, txt, 8.5 if len(txt) > 2 else 9.5, 'bold', tc)
    return o


def marco(x, y, w, h, col=MO):
    return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='9' fill='#fbf8fe' stroke='{col}' stroke-width='1.3'/>"


def flechita(x1, y1, x2, y2, col=MO):
    return f"<path d='M{x1} {y1} L{x2} {y2}' stroke='{col}' stroke-width='2' marker-end='url(#pta)'/>"


def matraz_bolas(x, y, bolas, liq='agua', w=120, h=125):
    """erlenmeyer (x centro, y base) con bolas [(texto, color)] en el líquido."""
    o = [erlenmeyer(x, y, w, h, liq, .55)]
    cols = 4
    for k, (tx, c) in enumerate(bolas):
        fx = (k % cols) - (min(cols, len(bolas)) - 1) / 2 if len(bolas) - (k // cols) * cols >= cols else (k % cols) - (len(bolas) - (k // cols) * cols - 1) / 2
        o.append(bola(x + fx * 19, y - 16 - (k // cols) * 19, c, 8, tx))
    return ''.join(o)


H_C, OH_C, W_C = '#f6c453', '#8fc1ee', '#d9e7f2'


# ---------------------------------------------------------------- apartado 1 · Tipo A
def T1A_carriles():
    o = [t(FW / 2, 22, '¿Puedo sumar las reacciones? Depende de si van en fila o en paralelo', 13, 'bold', MO)]
    # consecutivas
    o.append(marco(15, 38, 335, 205, VE))
    o.append(t(182, 60, 'CONSECUTIVAS (en fila)', 12.5, 'bold', VE))
    for k, (s, c) in enumerate((('A', '#f5b7b1'), ('B', '#f9e79f'), ('C', '#aed6f1'))):
        o.append(bola(60 + k * 115, 110, c, 20, s))
        if k < 2:
            o.append(flechita(84 + k * 115, 110, 150 + k * 115, 110, VE))
    o.append(t(182, 150, 'lo que sale de una entra en la siguiente', 11, 'normal', '#333'))
    o.append(t(182, 172, 'B se forma y se gasta: es un INTERMEDIO', 11, 'normal', '#333'))
    o.append(t(182, 205, 'SÍ se suman: A → C (reacción neta)', 12, 'bold', VE))
    o.append(t(182, 228, '(el producto del paso 1 es el reactivo del paso 2)', 10, 'normal', '#555'))
    # simultáneas
    o.append(marco(370, 38, 335, 205, RO))
    o.append(t(537, 60, 'SIMULTÁNEAS (en paralelo)', 12.5, 'bold', RO))
    o.append(bola(410, 95, '#f5b7b1', 17, 'CH₄') + flechita(432, 95, 560, 95, RO) + t(625, 99, 'CO₂ + H₂O', 11, 'bold', '#333'))
    o.append(bola(410, 140, '#f9e79f', 17, 'C₂H₆') + flechita(432, 140, 560, 140, RO) + t(625, 144, 'CO₂ + H₂O', 11, 'bold', '#333'))
    o.append(t(497, 88, '+ O₂', 10, 'normal', RO) + t(497, 133, '+ O₂', 10, 'normal', RO))
    o.append(t(537, 178, 'cada una va por su carril, a su ritmo', 11, 'normal', '#333'))
    o.append(t(537, 205, 'NO se suman: cada una con su reacción', 12, 'bold', RO))
    o.append(t(537, 228, '(sumarlas obliga a 1 CH₄ por cada C₂H₆)', 10, 'normal', '#555'))
    o.append(caja(15, 258, 690, 56, ['Ejemplo de clase: 99 CH₄ y 1 C₂H₆',
                                     'Si las sumas, al gastarse el único C₂H₆ «se pararía» el metano y quedarían 98 CH₄ sin quemar. Falso.'], MO))
    return fig(328, ''.join(o))


def T1A_mezcla():
    o = [numero(16, 24, 1, 'Tengo 10,0 g de una mezcla de Fe y Al: no sé cuánto hay de cada uno')]
    o.append(vaso(110, 190, 130, 120, 'acido', .62, [], gas='H₂'))
    o.append(f"<rect x='75' y='165' width='22' height='16' rx='3' fill='#8d8a80' stroke='#444'/>" + t(86, 177, 'Fe', 9, 'bold', 'white'))
    o.append(f"<rect x='118' y='162' width='26' height='19' rx='3' fill='#d5d8dc' stroke='#444'/>" + t(131, 176, 'Al', 9, 'bold', '#333'))
    o.append(t(110, 212, 'mezcla + HCl', 11, 'bold', '#444'))
    o.append(numero(212, 58, 2, 'Cada metal reacciona POR SU CUENTA (su propia reacción)'))
    o.append(f"<rect x='230' y='72' width='470' height='26' rx='4' fill='#fff6dc'/>" + t(240, 90, 'Fe + 2 HCl → FeCl₂ + H₂', 12, 'bold', '#222', 'start') + t(560, 90, '1 Fe da 1 H₂', 12, 'bold', RO, 'start'))
    o.append(f"<rect x='230' y='104' width='470' height='26' rx='4' fill='#fff6dc'/>" + t(240, 122, '2 Al + 6 HCl → 2 AlCl₃ + 3 H₂', 12, 'bold', '#222', 'start') + t(560, 122, '1 Al da 1,5 H₂', 12, 'bold', RO, 'start'))
    o.append(numero(212, 155, 3, 'Lo que tienen EN COMÚN es el H₂: lo mido todo junto'))
    o.append(t(240, 182, 'H₂ total = H₂ del Fe + H₂ del Al', 12.5, 'bold', VE, 'start'))
    o.append(numero(16, 240, 4, 'Llamo x a los gramos de Fe → los de Al son lo que falta: 10,0 − x'))
    o.append(caja(30, 258, 660, 70, ['mol de H₂ medidos  =  x / 55,85  +  1,5 · (10,0 − x) / 26,98',
                                     'una ecuación, una incógnita: despejo x y tengo los gramos de Fe (y de Al)'], MO))
    return fig(342, ''.join(o))


# ---------------------------------------------------------------- apartado 1 · Tipo B
def T1B_bocadillos():
    o = [t(FW / 2, 22, 'Reactivo limitante: el que se acaba primero manda', 13, 'bold', MO)]
    o.append(t(150, 52, 'Receta: 2 panes + 1 loncha → 1 bocadillo', 12, 'bold', '#333'))
    for i in range(10):
        o.append(f"<rect x='{30+(i%5)*44}' y='{68+(i//5)*26}' width='36' height='18' rx='8' fill='#e9c48b' stroke='#8a5a1e'/>")
    for i in range(3):
        o.append(f"<rect x='{60+i*58}' y='130' width='44' height='12' rx='3' fill='#f7dc6f' stroke='#b7950b'/>")
    o.append(t(150, 165, 'tengo 10 panes y 3 lonchas', 11.5, 'bold', '#444'))
    o.append(flechita(285, 110, 365, 110))
    for i in range(3):
        x = 390 + i * 70
        o.append(f"<rect x='{x}' y='86' width='50' height='14' rx='6' fill='#e9c48b' stroke='#8a5a1e'/>"
                 f"<rect x='{x+3}' y='100' width='44' height='9' rx='2' fill='#f7dc6f' stroke='#b7950b'/>"
                 f"<rect x='{x}' y='109' width='50' height='14' rx='6' fill='#e9c48b' stroke='#8a5a1e'/>")
    o.append(t(490, 145, '3 bocadillos (no 5)', 12, 'bold', VE))
    for i in range(4):
        o.append(f"<rect x='{620+(i%2)*44}' y='{80+(i//2)*26}' width='36' height='18' rx='8' fill='#e9c48b' stroke='#8a5a1e' opacity='.55'/>")
    o.append(t(662, 145, 'sobran 4 panes', 11, 'bold', '#888'))
    o.append(caja(20, 185, 680, 62, ['Las LONCHAS son el limitante: se acaban y la «reacción» se para',
                                     'el producto se calcula SIEMPRE desde el limitante; el otro está en EXCESO (sobra)'], MO))
    return fig(260, ''.join(o))


def T1B_cadena():
    o = [t(FW / 2, 22, 'Rendimiento en cadena: en cada paso se pierde una parte', 13, 'bold', MO)]
    xs = [70, 290, 510]
    vals = ['100 mol', '90 mol', '72 mol']
    noms = ['reactivo', 'intermedio', 'producto']
    for x, v, n in zip(xs, vals, noms):
        o.append(f"<rect x='{x-55}' y='50' width='110' height='56' rx='8' fill='#fff' stroke='{VE}' stroke-width='1.6'/>")
        o.append(t(x, 74, v, 15, 'bold', '#222') + t(x, 96, n, 10.5, 'normal', '#555'))
    o.append(flechita(127, 70, 232, 70, VE) + t(180, 62, 'paso 1: 90 %', 11, 'bold', VE))
    o.append(flechita(347, 70, 452, 70, VE) + t(400, 62, 'paso 2: 80 %', 11, 'bold', VE))
    o.append(t(180, 92, '× 0,90', 12, 'bold', VE) + t(400, 92, '× 0,80', 12, 'bold', VE))
    o.append(t(645, 74, 'hacia delante:', 11, 'bold', VE) + t(645, 92, 'MULTIPLICO', 11, 'bold', VE))
    # al revés
    o.append(f"<path d='M452 140 L347 140' stroke='{RO}' stroke-width='2' marker-end='url(#pta)'/>" + t(400, 132, '÷ 0,80', 12, 'bold', RO))
    o.append(f"<path d='M232 140 L127 140' stroke='{RO}' stroke-width='2' marker-end='url(#pta)'/>" + t(180, 132, '÷ 0,90', 12, 'bold', RO))
    o.append(t(510, 145, 'quiero 72 mol', 11.5, 'bold', RO) + t(290, 160, 'necesito 90', 11, 'normal', RO) + t(70, 160, 'necesito 100', 11, 'normal', RO))
    o.append(t(645, 136, 'hacia atrás:', 11, 'bold', RO) + t(645, 154, 'DIVIDO', 11, 'bold', RO))
    o.append(caja(20, 180, 680, 62, ['Rendimiento total = 0,90 · 0,80 = 0,72 → solo el 72 % llega al final',
                                     'Truco: si busco reactivo tiene que salir MÁS; si busco producto, MENOS'], MO))
    return fig(256, ''.join(o))


# ---------------------------------------------------------------- apartado 3 · Tipo A
def _frame_val(x, nH, nOH, nW, rosa=False, gota=True):
    b = [('H⁺', H_C)] * nH + [('OH⁻', OH_C)] * nOH + [('H₂O', W_C)] * nW
    o = [matraz_bolas(x, 230, b, 'rosa' if rosa else 'agua')]
    o.append(bureta(x, 40, 92, None, None, False, 'base'))
    return ''.join(o)


def T3A_valoracion():
    o = [t(FW / 2, 20, 'Una valoración, momento a momento (ácido en el matraz, NaOH en la bureta)', 13, 'bold', MO)]
    xs = [115, 355, 595]
    o.append(_frame_val(xs[0], 6, 0, 0))
    o.append(_frame_val(xs[1], 3, 0, 3))
    o.append(_frame_val(xs[2], 0, 1, 6, rosa=True))
    tit = [('① Al principio', ['6 H⁺ que no sé contar', '+ 2 gotas de fenolftaleína', '(incolora en ácido)']),
           ('② Voy echando NaOH', ['cada OH⁻ se come un H⁺', 'H⁺ + OH⁻ → H₂O', 'quedan 3 H⁺: sigue incoloro']),
           ('③ Punto final', ['ya no quedan H⁺: el siguiente', 'OH⁻ sobra → se pone ROSA', 'cierro y leo: gasté 6 OH⁻'])]
    for x, (a, ls) in zip(xs, tit):
        o.append(t(x, 262, a, 12.5, 'bold', MO))
        o.append(lineas(x, 282, ls, 10.5, 'middle', '#333', '#333'))
    o.append(caja(20, 335, 680, 56, ['En el punto final: OH⁻ que han caído = H⁺ que había',
                                     'mL × M de la bureta = mol de NaOH → (reacción) → mol de lo que había en el matraz'], MO))
    return fig(405, ''.join(o))


def T3A_alicuota():
    o = [t(FW / 2, 22, 'La alícuota: misma CONCENTRACIÓN, distintos MOLES', 13, 'bold', MO)]
    o.append(aforado(150, 230, 170, 'acido', None))
    o.append(t(150, 258, 'matraz de 250,0 mL', 12, 'bold', '#333') + t(150, 276, '0,100 M → 0,0250 mol', 11.5, 'normal', '#333'))
    o.append(flecha(215, 150, 330, 150, 'cojo 25,00 mL|con la pipeta'))
    o.append(pipeta(360, 90, 205, 'acido'))
    o.append(erlenmeyer(470, 230, 110, 110, 'acido', .4))
    o.append(t(470, 258, 'alícuota de 25,00 mL', 12, 'bold', '#333') + t(470, 276, '0,100 M → 0,00250 mol', 11.5, 'normal', '#333'))
    o.append(lineas(560, 110, ['La concentración es', 'INTENSIVA: igual en', 'el trozo que en el todo.', 'Los moles NO: son 10', 'veces menos.'], 11, 'start', '#333', RO))
    o.append(caja(20, 298, 680, 56, ['Valoro la alícuota → mol en la alícuota × (V total / V alícuota) = mol en TODO',
                                     'aquí: 0,00250 mol × 250,0/25,00 = 0,0250 mol   (olvidarlo da un resultado 10 veces menor)'], MO))
    return fig(368, ''.join(o))


def T3A_cuantos():
    o = [t(FW / 2, 22, '¿Cuántos H⁺ da cada ácido y cuántos se come cada base?', 13, 'bold', MO)]
    ac = [('HCl', 1), ('HNO₃', 1), ('H₂SO₄', 2), ('H₂C₂O₄ (oxálico)', 2)]
    ba = [('NaOH', 1, 'OH⁻'), ('KOH, LiOH', 1, 'OH⁻'), ('Ba(OH)₂, Ca(OH)₂, Mg(OH)₂', 2, 'OH⁻'), ('CO₃²⁻ (carbonatos)', 2, 'H⁺ que se come')]
    o.append(t(180, 52, 'ÁCIDOS (dan H⁺)', 12.5, 'bold', NA) + t(540, 52, 'BASES (se comen H⁺)', 12.5, 'bold', AZ))
    for k, (n, h) in enumerate(ac):
        y = 82 + k * 34
        o.append(t(30, y + 4, n, 12, 'bold', '#222', 'start'))
        for j in range(h):
            o.append(bola(220 + j * 26, y, H_C, 10, 'H⁺'))
        o.append(t(300, y + 4, f'× {h}', 12, 'bold', NA))
    for k, (n, h, q) in enumerate(ba):
        y = 82 + k * 34
        o.append(t(372, y + 4, n, 11.5, 'bold', '#222', 'start'))
        for j in range(h):
            o.append(bola(590 + j * 26, y, OH_C if 'OH' in q else H_C, 10, 'OH⁻' if 'OH' in q else 'H⁺'))
        o.append(t(675, y + 4, f'× {h}', 12, 'bold', AZ))
    o.append(caja(20, 222, 680, 56, ['Ejemplo: H₂SO₄ + 2 NaOH → Na₂SO₄ + 2 H₂O',
                                     '0,0100 mol de H₂SO₄ necesitan 0,0200 mol de NaOH (¡el doble!)'], MO))
    return fig(292, ''.join(o))


# ---------------------------------------------------------------- apartado 3 · Tipo B
def T3B_retro():
    o = [t(FW / 2, 20, 'Retrovaloración: echo de MÁS y cuento lo que SOBRA', 13, 'bold', MO)]
    xs = [95, 275, 455, 625]
    o.append(matraz_bolas(xs[0], 215, [('H⁺', H_C)] * 10, 'acido'))
    o.append(matraz_bolas(xs[1], 215, [('H⁺', H_C)] * 4, 'acido'))
    o.append(f"<path d='M{xs[1]-25} 172 L{xs[1]+25} 172' stroke='none'/>" + burbujas(xs[1] + 4, 128, 4, 34, 'CO₂'))
    o.append(matraz_bolas(xs[2], 215, [('H⁺', H_C)] * 4, 'acido'))
    o.append(bureta(xs[2], 30, 82, None, None, False, 'base'))
    o.append(matraz_bolas(xs[3], 215, [('H₂O', W_C)] * 4, 'rosa'))
    tit = [('① Añado HCl', ['10 H⁺ (los SÉ:', 'M × V del HCl)']),
           ('② Echo el CaCO₃', ['se come 6 H⁺ (no lo', 'veo, burbujea CO₂)']),
           ('③ Valoro con NaOH', ['solo «ve» los H⁺', 'que SOBRAN']),
           ('④ Punto final', ['gasté 4 OH⁻', '→ sobraban 4 H⁺'])]
    for x, (a, ls) in zip(xs, tit):
        o.append(t(x, 248, a, 12, 'bold', MO))
        o.append(lineas(x, 267, ls, 10.5, 'middle', '#333', '#333'))
    for a, b in ((xs[0], xs[1]), (xs[1], xs[2]), (xs[2], xs[3])):
        o.append(flechita(a + 52, 160, b - 52, 160))
    o.append(caja(20, 300, 680, 70, ['H⁺ que reaccionaron con la muestra = añadidos − sobrantes = 10 − 4 = 6',
                                     'CaCO₃ + 2 HCl → CaCl₂ + H₂O + CO₂   →   6 H⁺ / 2 = 3 CaCO₃',
                                     'lo que valoro NO es lo que busco: es lo que SOBRÓ'], MO))
    return fig(385, ''.join(o))


# ---------------------------------------------------------------- apartado 4 · Tipo A
def T4A_camino():
    o = [t(FW / 2, 20, 'Gravimetría: sigo al magnesio desde el agua hasta la balanza', 13, 'bold', MO)]
    o.append(vaso(80, 200, 110, 110, 'agua', .65, [('Mg²⁺', 'r'), ('Mg²⁺', 'r'), ('Cl⁻', 'e')]))
    o.append(t(80, 222, '① agua mineral', 11.5, 'bold', MO) + t(80, 238, 'Mg²⁺ disuelto', 10.5, 'normal', '#444'))
    o.append(flechita(140, 150, 195, 150))
    o.append(vaso(255, 200, 110, 110, 'agua', .65, [], solido='MgNH₄PO₄'))
    o.append(t(255, 236, '② precipita', 11.5, 'bold', MO) + t(255, 252, '(sólido blanco)', 10.5, 'normal', '#444'))
    o.append(flechita(315, 150, 370, 150))
    o.append(crisol(430, 205, 'MgNH₄PO₄'))
    o.append(t(430, 228, '③ filtro y calcino', 11.5, 'bold', MO) + t(430, 244, '(se va NH₃ y H₂O)', 10.5, 'normal', '#444'))
    o.append(flechita(490, 150, 545, 150))
    o.append(balanza(620, 200, '0,1234 g', 'Mg₂P₂O₇', True))
    o.append(t(620, 222, '④ peso', 11.5, 'bold', MO) + t(620, 238, 'sólido de fórmula conocida', 10.5, 'normal', '#444'))
    o.append(caja(20, 268, 680, 72, ['No hace falta ajustar cada paso: los Mg no se pierden por el camino',
                                     '1 Mg₂P₂O₇ lleva 2 Mg  →  mol Mg = 2 × (0,1234 g / 222,55 g/mol) = 1,109·10⁻³ mol',
                                     '× 24,31 g/mol = 0,02696 g de Mg en la muestra → % o ppm'], MO))
    return fig(355, ''.join(o))


def T4A_dos():
    o = [t(FW / 2, 22, '¿Dos incógnitas? Necesito dos datos', 13, 'bold', MO)]
    cajas = [(20, VE, 'Mezcla NaCl + CaCl₂ (2,000 g)',
              [('dato 1: la masa total', 1), ('x + y = 2,000 g', 0), ('dato 2: el AgCl que precipita', 1),
               ('1 NaCl → 1 AgCl ;  1 CaCl₂ → 2 AgCl', 0), ('mol AgCl = x/58,44 + 2·y/110,98', 0)]),
             (370, AZ, 'Hidrato FeClₙ · m H₂O',
              [('dato 1: lo que pierde al calentar', 1), ('es agua → sale m', 0), ('dato 2: el AgCl (o una valoración)', 1),
               ('son los mol de Cl → sale n', 0), ('(el Fe, de la masa que queda)', 0)])]
    for x, col, tit, ls in cajas:
        o.append(marco(x, 40, 330, 185, col))
        o.append(t(x + 165, 64, tit, 13, 'bold', col))
        for i, (l, neg) in enumerate(ls):
            o.append(t(x + (15 if neg else 30), 96 + i * 26, l, 12.5, 'bold' if neg else 'normal', col if neg else '#222', 'start'))
    o.append(caja(20, 240, 680, 50, ['Cada dato es una ecuación. Dos ecuaciones → dos incógnitas.',
                                     'Lo que sí o sí te ayuda: escribir cuántos átomos lleva cada fórmula'], MO))
    return fig(305, ''.join(o))


# ---------------------------------------------------------------- apartado 6 · redox
def R_monedas():
    o = [t(FW / 2, 22, 'Los electrones son monedas: los que da uno los coge el otro', 13, 'bold', MO)]
    for i in range(5):
        x = 50 + i * 62
        o.append(bola(x, 80, '#a3e4d7', 20, 'Fe²⁺'))
        o.append(f"<circle cx='{x}' cy='132' r='9' fill='#f7dc6f' stroke='#b7950b'/>" + t(x, 136, 'e⁻', 9, 'bold', '#7d6608'))
        o.append(f"<path d='M{x} 145 Q{x+ (430-x)*.4} 190 420 {150}' fill='none' stroke='#b7950b' stroke-width='1.3' stroke-dasharray='3 3'/>")
    o.append(t(175, 46, '5 Fe²⁺: cada uno da 1 e⁻ (pasa a Fe³⁺)', 11.5, 'bold', VE))
    o.append(bola(470, 130, '#d7bde2', 30, 'MnO₄⁻'))
    o.append(t(470, 82, '1 MnO₄⁻ coge 5 e⁻', 11.5, 'bold', MO) + t(470, 98, '(Mn: +7 → +2)', 11, 'normal', MO))
    o.append(lineas(540, 120, ['5 e⁻ dados = 5 e⁻ cogidos', 'MnO₄⁻ : Fe²⁺ = 1 : 5'], 12, 'start', '#222', RO))
    o.append(caja(20, 205, 680, 70, ['Regla de oro: mol de reductor × e⁻ que da = mol de oxidante × e⁻ que coge',
                                     'Ejemplo: 20,0 mL de KMnO₄ 0,0200 M = 4,00·10⁻⁴ mol → coge 2,00·10⁻³ mol e⁻',
                                     '→ había 2,00·10⁻³ mol de Fe²⁺ (5 veces más que de permanganato)'], MO))
    return fig(290, ''.join(o))


def R_escalera():
    o = [t(FW / 2, 22, 'Cuántos electrones coge o da cada uno: mira cuánto sube o baja su número', 13, 'bold', MO)]
    filas = [('Mn en MnO₄⁻', '+7', 'Mn²⁺', '+2', 'baja 5 → coge 5 e⁻', RO),
             ('Cr en Cr₂O₇²⁻', '+6', 'Cr³⁺', '+3', 'baja 3 × 2 Cr → coge 6 e⁻', RO),
             ('Fe²⁺', '+2', 'Fe³⁺', '+3', 'sube 1 → da 1 e⁻', VE),
             ('C en H₂C₂O₄', '+3', 'CO₂', '+4', 'sube 1 × 2 C → da 2 e⁻', VE),
             ('I en I⁻', '−1', 'I₂', '0', 'sube 1 por I → 2 I⁻ dan 2 e⁻', VE)]
    for k, (a, ea, b, eb, txt, c) in enumerate(filas):
        y = 60 + k * 36
        o.append(t(20, y + 4, a, 12, 'bold', '#222', 'start'))
        o.append(t(175, y + 4, ea, 13, 'bold', c))
        o.append(flechita(195, y, 255, y, c))
        o.append(t(290, y + 4, b, 12, 'bold', '#222') + t(340, y + 4, eb, 13, 'bold', c))
        o.append(t(380, y + 4, txt, 12, 'bold', c, 'start'))
    o.append(caja(20, 245, 680, 50, ['Baja el número = GANA e⁻ = se REDUCE = es el OXIDANTE',
                                     'Sube el número = PIERDE e⁻ = se OXIDA = es el REDUCTOR'], MO))
    return fig(308, ''.join(o))


def R_mensajero():
    o = [t(FW / 2, 22, 'Yodometría: el yodo hace de mensajero (empieza y acaba como I⁻)', 13, 'bold', MO)]
    o.append(bola(70, 95, '#f5b7b1', 26, 'X'))
    o.append(t(70, 135, 'lo que quiero medir', 10.5, 'bold', '#444') + t(70, 150, '(oxidante: Cu²⁺, IO₃⁻…)', 10, 'normal', '#444'))
    o.append(flechita(105, 95, 220, 95) + t(162, 85, 'coge e⁻ del I⁻', 10.5, 'bold', MO))
    o.append(bola(265, 95, '#c39bd3', 26, 'I₂'))
    o.append(t(265, 135, 'se forma I₂', 10.5, 'bold', '#444') + t(265, 150, '(KI en exceso)', 10, 'normal', '#444'))
    o.append(flechita(300, 95, 430, 95) + t(365, 85, 'lo valoro con S₂O₃²⁻', 10.5, 'bold', MO))
    o.append(bola(475, 95, '#d6eaf8', 26, '2 I⁻'))
    o.append(t(475, 135, 'vuelve a I⁻', 10.5, 'bold', '#444'))
    o.append(lineas(545, 70, ['El yodo no gana ni', 'pierde nada al final:', 'solo LLEVA los e⁻', 'de un sitio a otro.'], 11, 'start', '#333', RO))
    o.append(caja(20, 175, 680, 70, ['Cadena: lo que mido → I₂ → tiosulfato (2 S₂O₃²⁻ por cada I₂)',
                                     'Ejemplo (Cu): 2 Cu²⁺ → 1 I₂ → 2 S₂O₃²⁻   ⇒   1 Cu²⁺ = 1 S₂O₃²⁻',
                                     'mol de tiosulfato gastado = mol de Cu²⁺'], MO))
    return fig(258, ''.join(o))


for _f in (T1A_carriles, T1A_mezcla, T1B_bocadillos, T1B_cadena, T3A_valoracion, T3A_alicuota, T3A_cuantos,
           T3B_retro, T4A_camino, T4A_dos, R_monedas, R_escalera, R_mensajero):
    D[_f.__name__] = _f
