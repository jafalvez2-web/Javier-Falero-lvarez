"""Dibujos de «Valoraciones desde cero» (ácido malónico del Seminario 5 con NaOH 1,00 M)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import labspecs_t10 as L
from labspecs_t10 import t, fig, FW, AZ, RO, VE, MO, NA, GR, flechita, caja, curva, ph_exacto

C2, C1, C0, CNA, COH, CH3O = RO, NA, VE, '#8a8f94', AZ, MO
H2A, HA, A = 'H₂A', 'HA⁻', 'A²⁻'
FIGS = {}


def fn(V):
    return ph_exacto(1.0 * V / (100 + V), 0, [(25 / (100 + V), [2.83, 5.69], 0)])


def montaje():
    o = [L._cab(1, 'Lo que haces en el laboratorio: una valoración', AZ)]
    o.append(L._bureta(210, 48, 160, AZ, 'NaOH 1,00 M'))
    o.append(L._matraz(210, 292, RO))
    o.append(L._phmetro(30, 60, '…', 232, 282, AZ))
    o.append(t(210, 308, '100,0 mL de ácido malónico 0,250 M', 10.5, 'bold', RO))
    o.append(L._txt(330, 64, ['1. En el matraz, el ÁCIDO (lo que quiero estudiar).',
                              '2. En la bureta (el tubo largo), la BASE FUERTE: NaOH.',
                              '3. Abro la llave: cae NaOH poco a poco.',
                              '4. Después de cada chorrito miro el pH-metro', '    y lo apunto.'], AZ, 11))
    o.append(L._txt(330, 190, ['La curva de valoración es solo eso:',
                               'el pH (arriba-abajo) frente a los mL de NaOH',
                               'que llevo echados (izquierda-derecha).',
                               'Te piden el pH en unos puntos concretos.'], MO, 11))
    return fig(318, ''.join(o))


def _molecula(cx, cy, nombre, nh, col):
    o = [f"<circle cx='{cx}' cy='{cy}' r='30' fill='white' stroke='{col}' stroke-width='3'/>", t(cx, cy + 5, nombre, 15, 'bold', col)]
    for k in range(nh):
        hx = cx - 22 + 44 * k if nh == 2 else cx + 22
        o.append(f"<circle cx='{hx}' cy='{cy-30}' r='11' fill='#fff3d6' stroke='#c58b00' stroke-width='2'/>" + t(hx, cy - 26, 'H', 11, 'bold', '#9a5b00'))
    return ''.join(o)


def pelota():
    o = [L._cab(2, 'Lo ÚNICO que hace el NaOH: el OH⁻ le quita un H al ácido', MO)]
    o.append(t(FW / 2, 62, 'Ácido malónico = HOOC–CH₂–COOH (H₂C₃H₂O₄). Tiene DOS H que puede soltar. Lo abrevio H₂A, como en el seminario.', 11, 'normal', '#222'))
    xs = (110, 360, 610)
    o.append(_molecula(xs[0], 150, H2A, 2, C2) + t(xs[0], 205, 'H₂A: tiene sus 2 H', 11.5, 'bold', C2) + t(xs[0], 221, '(el ácido tal cual)', 10, 'normal', '#444'))
    o.append(_molecula(xs[1], 150, HA, 1, C1) + t(xs[1], 205, 'HA⁻: le queda 1 H', 11.5, 'bold', C1) + t(xs[1], 221, '(ha perdido el 1.º)', 10, 'normal', '#444'))
    o.append(_molecula(xs[2], 150, A, 0, C0) + t(xs[2], 205, 'A²⁻: ya no le queda ninguno', 11.5, 'bold', C0) + t(xs[2], 221, '(ha perdido los 2)', 10, 'normal', '#444'))
    for a, b in ((xs[0], xs[1]), (xs[1], xs[2])):
        o.append(flechita(a + 45, 150, b - 45, 150, COH, 3))
        m = (a + b) / 2
        o.append(f"<circle cx='{m}' cy='118' r='15' fill='white' stroke='{COH}' stroke-width='2'/>" + t(m, 122, 'OH⁻', 10, 'bold', COH))
        o.append(t(m, 176, '+ OH⁻ → se lleva un H', 10, 'bold', COH) + t(m, 190, '(y se hace H₂O)', 9.5, 'normal', '#444'))
    o.append(caja(30, 240, FW - 60, 74, ['Cada OH⁻ que cae se lleva UN H. Siempre el más fácil primero:',
                                         '1.º los H de los H₂A (→ HA⁻). Solo cuando ya no queda H₂A, los H de los HA⁻ (→ A²⁻).',
                                         'Flecha → (hasta el final): el OH⁻ es FUERTE y no devuelve nunca el H.'], MO))
    return fig(324, ''.join(o))


def mapa():
    o = [L._cab(3, 'El mapa: con 25 mmol de ácido, cada 25 mL de NaOH se va un H de todos', VE)]
    x0, x1, y = 70, 670, 250
    sx = (x1 - x0) / 60
    for a, b, col, txt in ((0, 25, '#fde3c8', 'se van los 1.os H (H₂A → HA⁻)'), (25, 50, '#d5efd9', 'se van los 2.os H (HA⁻ → A²⁻)'), (50, 60, '#d8e8fb', 'sobra OH⁻')):
        o.append(f"<rect x='{x0+a*sx:.1f}' y='{y}' width='{(b-a)*sx:.1f}' height='26' fill='{col}' stroke='#999'/>")
        o.append(t(x0 + (a + b) / 2 * sx, y + 17, txt, 10 if b - a > 15 else 9, 'bold', '#333'))
    pts = ((0, '①', 'inicio', 'nada', [(H2A, 4, 'r')]),
           (12.5, '②', 'mitad 1.º H', '12,5 mL', [(H2A, 2, 'r'), (HA, 2, 'p')]),
           (25, '③', '1.ª equivalencia', '25 mL', [(HA, 4, 'p')]),
           (37.5, '④', 'mitad 2.º H', '37,5 mL', [(HA, 2, 'p'), (A, 2, 'e')]),
           (50, '⑤', '2.ª equivalencia', '50 mL', [(A, 4, 'e')]),
           (60, '⑥', 'me paso', '60 mL', [(A, 3, 'e'), ('OH⁻', 1, 'x')]))
    for V, n, nom, ml, items in pts:
        x = x0 + V * sx
        o.append(L.vaso_i(x - 40, 120, 80, 84, items, 'agua', 3))
        o.append(f"<line x1='{x:.1f}' y1='208' x2='{x:.1f}' y2='{y+34}' stroke='#555' stroke-dasharray='3 3'/>")
        o.append(t(x, 112, f'{n} {nom}', 10, 'bold', MO))
        o.append(t(x, y + 48, ml, 10.5, 'bold', '#222'))
    o.append(t(FW / 2, 66, '100,0 mL × 0,250 M = 25,0 mmol de H₂A  ·  NaOH 1,00 M: 1 mL = 1 mmol de OH⁻', 12, 'bold', '#222'))
    o.append(t(FW / 2, 84, '→ 25 mL quitan el 1.er H a los 25 mmol; otros 25 mL (50 en total), el 2.º', 11.5, 'normal', '#222'))
    o.append(t(x0 + 30 * sx, y + 70, 'mL de NaOH echados  (en los vasitos: 4 bolitas = 25 mmol; el Na⁺ no lo dibujo)', 10.5, 'bold', '#555'))
    for i, (s_, rol, txt) in enumerate(((H2A, 'r', 'tiene sus 2 H'), (HA, 'p', 'le queda 1 H'), (A, 'e', 'no le queda ninguno'), ('OH⁻', 'x', 'OH⁻ que sobra'))):
        o.append(L.ion_i(110 + i * 150, y + 90, s_, rol) + t(128 + i * 150, y + 94, txt, 10, 'normal', '#333', 'start'))
    return fig(y + 104, ''.join(o))


def curva_entera():
    o = [L._cab(4, 'La curva entera con sus 6 puntos (calculada de verdad)', AZ)]
    pts = [(0, fn(0), '① 1,72', 8, 4), (12.5, fn(12.5), '② 2,83', 6, 18), (25, fn(25), '③ 4,26', 8, 14),
           (37.5, fn(37.5), '④ 5,69', -8, -8), (50, fn(50), '⑤ 9,46', 8, 16), (60, fn(60), '⑥ 12,80', -8, -10)]
    zonas = ((6, 19, '#fde3c8', 'tampón 1'), (31, 44, '#d5efd9', 'tampón 2'))
    o.append(curva(80, 340, 580, 280, 65, fn, pts, xl='mL de NaOH echados', paso=12.5, zonas=zonas))
    o.append(t(FW / 2, 390, 'Zonas planas = TAMPÓN (hay ácido y su base a la vez): el pH casi no se mueve.', 11, 'bold', VE))
    o.append(t(FW / 2, 406, 'Saltos = EQUIVALENCIA (se acaba algo): el pH sube de golpe.', 11, 'bold', RO))
    return fig(418, ''.join(o))


def punto(n, titulo, col, V, lab, especies, txt1, txt2, reac, dl=(8, -10)):
    s = L._esc_punto(n, titulo, col, fn, 65, 12.5, V, lab, especies, txt1, txt2, dl=dl)
    return L._con_reaccion(s, [reac])


FIGS['montaje'] = montaje
FIGS['pelota'] = pelota
FIGS['mapa'] = mapa
FIGS['curva'] = curva_entera
FIGS['p1'] = lambda: punto(1, 'Punto ① · 0 mL: el ácido solo', RO, 0, '① 1,72',
                           [(H2A, C2)] * 4 + [(HA, C1), ('H₃O⁺', CH3O)] + [(H2A, C2)] * 3,
                           ['Aún no he echado nada.', 'Solo hay H₂A.'], ['Unos pocos sueltan', 'su 1.er H al AGUA (⇌)', '→ pH 1,72'],
                           'H₂A + H₂O ⇌ HA⁻ + H₃O⁺')
FIGS['p2'] = lambda: punto(2, 'Punto ② · 12,5 mL: la mitad de los 1.os H se han ido', NA, 12.5, '② 2,83',
                           [(H2A, C2), (HA, C1), (H2A, C2), (HA, C1), ('Na⁺', CNA), (H2A, C2), (HA, C1), ('Na⁺', CNA)],
                           ['12,5 mmol de OH⁻', 'quitan 12,5 primeros H'], ['Quedan 12,5 H₂A', 'y 12,5 HA⁻: mitad y mitad', '= TAMPÓN → pH = pKa1', '= 2,83'],
                           'H₂A + OH⁻ → HA⁻ + H₂O   (se acaba el OH⁻)', dl=(6, 18))
FIGS['p3'] = lambda: punto(3, 'Punto ③ · 25 mL: 1.ª equivalencia, todos han perdido el 1.er H', NA, 25, '③ 4,26',
                           [(HA, C1)] * 6 + [('Na⁺', CNA)] * 3,
                           ['25 mmol de OH⁻ para', '25 mmol de H₂A: justo'], ['Solo hay HA⁻ (anfótero):', 'se pasan el H', 'entre ellos', '→ (2,83 + 5,69)/2 = 4,26'],
                           '2 HA⁻ ⇌ H₂A + A²⁻', dl=(8, 14))
FIGS['p4'] = lambda: punto(4, 'Punto ④ · 37,5 mL: la mitad de los 2.os H se han ido', VE, 37.5, '④ 5,69',
                           [(HA, C1), (A, C0), (HA, C1), (A, C0), ('Na⁺', CNA), (HA, C1), (A, C0), ('Na⁺', CNA)],
                           ['37,5 mmol de OH⁻:', '25 para los 1.os H', '+ 12,5 para los 2.os'], ['Quedan 12,5 HA⁻', 'y 12,5 A²⁻: mitad y mitad', '= TAMPÓN → pH = pKa2', '= 5,69'],
                           'HA⁻ + OH⁻ → A²⁻ + H₂O   (se acaba el OH⁻)', dl=(-8, -8))
FIGS['p5'] = lambda: punto(5, 'Punto ⑤ · 50 mL: 2.ª equivalencia, ya no le queda ningún H', AZ, 50, '⑤ 9,46',
                           [(A, C0)] * 4 + [('Na⁺', CNA)] * 2 + [(A, C0), (HA, C1), ('OH⁻', COH)],
                           ['50 mmol de OH⁻:', '25 + 25, no sobra'], ['Solo hay A²⁻', '(base débil): le quita', 'un H al AGUA (⇌)', '→ pH 9,46 (básico)'],
                           'A²⁻ + H₂O ⇌ HA⁻ + OH⁻', dl=(8, 16))
FIGS['p6'] = lambda: punto(6, 'Punto ⑥ · 60 mL: me paso, sobra NaOH', RO, 60, '⑥ 12,80',
                           [(A, C0)] * 4 + [('OH⁻', COH)] * 2 + [('Na⁺', CNA)] * 3,
                           ['60 mmol de OH⁻:', '50 se gastan', 'y SOBRAN 10'], ['Ya nadie se come el OH⁻:', 'manda el fuerte', '→ pH 12,80'],
                           'NaOH → Na⁺ + OH⁻   (sobra: ya no queda ningún H que quitar)', dl=(-8, -10))


def arbol():
    o = [L._cab(5, 'La pregunta que lo decide TODO: ¿qué queda en el vaso?', MO)]
    o.append(caja(160, 48, 400, 44, ['Mira la fila «queda» de tu tabla de mmol', '(lo que tiene 0 no está; lo que tiene número, sí)'], MO))
    filas = [('Solo el ácido (H₂A)', 'punto ① · 0 mL', 'Ácido débil con el agua:', 'tabla con x y Ka1', RO),
             ('Ácido + su base (H₂A y HA⁻, o HA⁻ y A²⁻)', 'puntos ② y ④', 'TAMPÓN: Henderson', 'pH = pKa + log(base/ácido)', NA),
             ('Solo el del medio (HA⁻)', 'punto ③ · 1.ª equivalencia', 'Anfótero:', 'pH = (pKa1 + pKa2)/2', NA),
             ('Solo la base (A²⁻)', 'punto ⑤ · 2.ª equivalencia', 'Base débil con el agua: Kb = Kw/Ka2,', 'tabla con x; c = mmol / V TOTAL', VE),
             ('Sobra OH⁻', 'punto ⑥ · me paso', 'Manda el fuerte:', '[OH⁻] = mmol que sobran / V total', AZ)]
    y = 112
    for a, b, c, d, col in filas:
        o.append(f"<line x1='360' y1='92' x2='{150}' y2='{y+22}' stroke='#ddd'/>" if False else '')
        o.append(f"<rect x='20' y='{y}' width='330' height='52' rx='7' fill='white' stroke='{col}' stroke-width='2'/>")
        o.append(t(32, y + 22, a, 11.5, 'bold', col, 'start') + t(32, y + 40, b, 10, 'normal', '#555', 'start'))
        o.append(flechita(354, y + 26, 392, y + 26, col, 2.6))
        o.append(f"<rect x='398' y='{y}' width='302' height='52' rx='7' fill='#f7f7fb' stroke='{col}' stroke-width='1.4'/>")
        o.append(t(410, y + 22, c, 11.5, 'bold', '#222', 'start') + t(410, y + 40, d, 11, 'normal', '#222', 'start'))
        y += 62
    return fig(y + 4, ''.join(o))


FIGS['arbol'] = arbol
