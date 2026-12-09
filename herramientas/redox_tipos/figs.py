"""Dibujos del documento «Redox del Tema 7: los 7 tipos» (formato documento, 720 px de ancho).
Cada tipo tiene dos figuras: el laboratorio momento a momento (lab) y el zoom de los electrones (zoom)."""
from comun import chip, elec, flecha_e
from lab2 import *

FW = 720


def fig(h, cuerpo):
    s = svg(FW, h, cuerpo)
    return s.replace('</defs>', "<marker id='pte' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='7' markerHeight='7' orient='auto'><path d='M0 0 L10 5 L0 10 z' fill='#d4a400'/></marker></defs>")


def nota(x, y, lineas, size=11.5, color='#222'):
    return ''.join(texto(x, y + i * (size + 4), l, size, 'bold' if i == 0 else 'normal', '#7209b9' if i == 0 else color, 'start') for i, l in enumerate(lineas))


def zoom_marco(h, titulo):
    return (f"<rect x='8' y='8' width='{FW-16}' height='{h-16}' rx='16' fill='#fbfdff' stroke='#9aa3ab' stroke-width='2' stroke-dasharray='7 4'/>"
            + texto(28, 36, 'ZOOM · ' + titulo, 13, 'bold', '#7d868e', 'start'))


def reparto(ox_t, ox_n, red_t, n_red, red_cada, y0=60, ox_x=170, red_x=520, prod=None):
    """un oxidante a la izquierda coge ox_n e⁻ de n_red reductores a la derecha"""
    o = [chip(ox_x, y0 + 26 * n_red / 2 + 10, ox_t, 'ox', 15),
         texto(ox_x, y0 + 26 * n_red / 2 + 46, f'coge {ox_n} e⁻', 14, 'bold', '#d35400')]
    for k in range(n_red):
        fy = y0 + 10 + k * 40 - (n_red - 1) * 7
        o.append(chip(red_x, fy, red_t, 'red', 13))
        o.append(flecha_e(red_x - 38, fy, ox_x + 62, y0 + 26 * n_red / 2 + 10 + (k - n_red / 2) * 5, 0, False))
        o.append(elec(red_x - 120 + (k % 2) * 34, fy + (y0 + 26 * n_red / 2 - fy) * .3))
    o.append(texto(red_x, y0 + 10 + n_red * 40 - (n_red - 1) * 7, f'cada {red_t} da {red_cada} e⁻', 12.5, 'bold', '#2f6fb3'))
    if prod:
        o.append(texto(FW / 2, y0 + 10 + n_red * 40 - (n_red - 1) * 7 + 34, prod, 14, 'bold', '#7209b9'))
    return ''.join(o)


# ======================================================== 1 · valoración directa (P7-6.10)
def t1_lab():
    o = []
    b = 300
    o.append(numero(16, 24, 1, 'Peso y disuelvo'))
    o.append(balanza(90, 170, '0,9132 g', 'mineral'))
    o.append(flecha(150, 120, 200, 120, '+ HCl'))
    o.append(erlenmeyer(250, 200, 110, 100, '#e8f6e0', .55, [('Fe²⁺', 'r'), ('Fe²⁺', 'r'), ('Cl⁻', 'e')]))
    o.append(nota(170, 232, ['todo el Fe → Fe²⁺', 'en el matraz', '(lo que NO sé)']))
    o.append(numero(330, 24, 2, 'Valoro gota a gota'))
    o.append(bureta(430, 52, 160, ['K₂Cr₂O₇', '0,05051 M'], None, y_base=b - 40, liquido='#f6b26b'))
    o.append(erlenmeyer(430, b - 40, 110, 90, '#e8f6e0', .55, [('Fe²⁺', 'r'), ('Cr³⁺', 'p')]))
    o.append(nota(380, b - 8, ['cada gota se come Fe²⁺', '(el naranja desaparece al caer)']))
    o.append(numero(540, 24, 3, 'Punto final'))
    o.append(erlenmeyer(630, 200, 110, 100, '#cfead6', .55, [('Cr³⁺', 'p'), ('Fe³⁺', 'p')]))
    o.append(nota(560, 232, ['ya no queda Fe²⁺:', 'cambio de color', '→ cierro: 28,72 mL']))
    return fig(b + 10, ''.join(o))


def t1_zoom():
    return fig(330, zoom_marco(330, 'cae UNA gota de dicromato') +
               reparto('Cr₂O₇²⁻', 6, 'Fe²⁺', 6, 1, 70, prod='→ 2 Cr³⁺ + 6 Fe³⁺ · 1 dicromato se come 6 Fe²⁺ (relación 1 : 6)'))


# ======================================================== 2 · ¿cuánto hace falta? (P7-6.8)
def t2_lab():
    o = []
    o.append(numero(16, 24, 1, 'La aleación: 85 % Cu, 15 % Au'))
    o.append(balanza(110, 190, '100,0 g', 'Cu + Au'))
    o.append(flecha(185, 130, 245, 130, 'echo|HNO₃'))
    o.append(numero(250, 24, 2, 'El HNO₃ disuelve el Cu'))
    o.append(vaso(360, 250, 140, 140, '#cfe6fb', .62, [('Cu²⁺', 'p'), ('NO₃⁻', 'e'), ('H⁺', 'r'), ('Cu²⁺', 'p')], 'Au', 'NO₂ (marrón)'))
    o.append(nota(300, 282, ['el Cu pasa a Cu²⁺ (azul)', 'el oro NO reacciona', 'sale NO₂, un gas marrón']))
    o.append(numero(480, 24, 3, '¿Cuánto ácido como mínimo?'))
    o.append(aforado(600, 250, 150, '#fff2c4'))
    o.append(nota(530, 282, ['HNO₃ comercial', '62 % y 1,3667 g/mL', '→ ¿cuántos mL?']))
    return fig(340, ''.join(o))


def t2_zoom():
    o = [zoom_marco(330, 'por cada átomo de Cu')]
    o.append(chip(150, 150, 'Cu', 'red', 16))
    o.append(texto(150, 186, 'da 2 e⁻ → Cu²⁺', 14, 'bold', '#2f6fb3'))
    for k, (y, rol) in enumerate(((80, 'ox'), (125, 'ox'), (190, 'esp'), (235, 'esp'))):
        o.append(chip(500, y, 'HNO₃', rol, 14))
    o.append(flecha_e(185, 145, 460, 82, 20))
    o.append(flecha_e(185, 152, 460, 125, 10))
    o.append(texto(545, 98, '2 HNO₃ cogen los e⁻', 12.5, 'bold', '#d35400', 'start'))
    o.append(texto(545, 114, '→ 2 NO₂ (gas)', 12.5, 'bold', '#d35400', 'start'))
    o.append(f"<path d='M460 212 Q330 240 190 166' fill='none' stroke='#1d9e75' stroke-width='2' stroke-dasharray='4 3' marker-end='url(#pta)'/>")
    o.append(texto(545, 206, '2 HNO₃ más ponen', 12.5, 'bold', '#085041', 'start'))
    o.append(texto(545, 222, 'los 2 NO₃⁻ del', 12.5, 'bold', '#085041', 'start'))
    o.append(texto(545, 238, 'Cu(NO₃)₂', 12.5, 'bold', '#085041', 'start'))
    o.append(texto(FW / 2, 290, 'Cu + 4 HNO₃ → Cu(NO₃)₂ + 2 NO₂ + 2 H₂O · ¡4 HNO₃ por cada Cu, no 2!', 14, 'bold', '#7209b9'))
    return fig(330, ''.join(o))


# ======================================================== 3 · camino del elemento (P7-6.2)
def t3_lab():
    o = []
    b = 270
    o.append(numero(10, 24, 1, 'Sangre + oxalato'))
    o.append(vaso(80, b, 110, 120, '#f6d5d5', .62, [('Ca²⁺', 'r'), ('C₂O₄²⁻', 'r')], 'CaC₂O₄ ↓', None))
    o.append(nota(30, b + 40, ['10,0 mL de sangre', 'todo el Ca precipita']))
    o.append(flecha(140, 190, 180, 190, 'filtro'))
    o.append(numero(185, 24, 2, 'Disuelvo en H₂SO₄'))
    o.append(vaso(250, b, 110, 120, '#eef3fb', .62, [('H₂C₂O₄', 'r'), ('Ca²⁺', 'e')]))
    o.append(nota(200, b + 28, ['el oxalato queda', 'como H₂C₂O₄', '1 Ca → 1 oxalato']))
    o.append(flecha(310, 190, 350, 190, 'valoro'))
    o.append(numero(360, 24, 3, 'Valoro con KMnO₄'))
    o.append(bureta(440, 52, 150, ['KMnO₄', '9,56·10⁻⁴ M'], None, y_base=b + 1, liquido='#b05bc4'))
    o.append(erlenmeyer(440, b, 100, 90, '#f3f6fb', .5, [('H₂C₂O₄', 'r')]))
    o.append(nota(395, b + 28, ['el morado se gasta', 'y desaparece']))
    o.append(flecha(500, 190, 540, 190))
    o.append(numero(545, 24, 4, 'Punto final'))
    o.append(erlenmeyer(625, b, 100, 90, '#f6c8e8', .5, [('Mn²⁺', 'p')]))
    o.append(nota(570, b + 28, ['sin oxalato, la gota', 'ya no se gasta: ROSA', '→ cierro: 24,2 mL']))
    return fig(b + 70, ''.join(o))


def t3_zoom():
    o = [zoom_marco(400, 'el «camino» del Ca y los electrones')]
    xs = [90, 250, 410]
    for x, t, rol in zip(xs, ('Ca²⁺', 'CaC₂O₄', 'H₂C₂O₄'), ('gris', 'gris', 'red')):
        o.append(chip(x, 90, t, rol, 14))
    o.append(flecha(130, 90, 195, 90))
    o.append(flecha(300, 90, 350, 90))
    o.append(texto(250, 128, '1 Ca = 1 oxalato en todo el camino (no es redox)', 12.5, 'bold', '#555'))
    o.append(reparto('2 MnO₄⁻', 10, 'H₂C₂O₄', 5, 2, 160, 170, 520).replace("coge 10 e⁻", "cogen 10 e⁻"))
    return fig(400, ''.join(o))


# ======================================================== 4 · contar electrones (P7-6.15)
def t4_lab():
    o = []
    o.append(numero(16, 24, 1, 'Yodato en el matraz'))
    o.append(erlenmeyer(140, 250, 130, 120, '#eef3fb', .55, [('IO₃⁻', 'r'), ('IO₃⁻', 'r'), ('K⁺', 'e')]))
    o.append(nota(70, 282, ['1,390 g de KIO₃', 'en 100,0 mL']))
    o.append(flecha(220, 170, 290, 170, 'añado|sulfito'))
    o.append(numero(300, 24, 2, 'Reacciona con 32,5 mL de SO₃²⁻'))
    o.append(erlenmeyer(400, 250, 130, 120, '#f0eaf7', .55, [('SO₄²⁻', 'p'), ('I ?', 'p'), ('SO₄²⁻', 'p')]))
    o.append(nota(330, 282, ['el SO₃²⁻ pasa a SO₄²⁻', 'y el I… ¿en qué acaba?']))
    o.append(numero(520, 24, 3, 'No me lo dicen'))
    o.append(caja(530, 110, 175, 110, ['¿En qué acaba', 'el yodo?', 'Lo saco', 'CONTANDO e⁻'], '#b38f00', '#fff8dc'))
    return fig(330, ''.join(o))


def t4_zoom():
    o = [zoom_marco(330, 'la «cuenta» de electrones')]
    o.append(chip(150, 100, '0,01625 mol SO₃²⁻', 'red', 14))
    o.append(texto(150, 134, 'cada uno da 2 e⁻ (S: +4 → +6)', 12.5, 'bold', '#2f6fb3'))
    o.append(texto(150, 156, '→ dan 0,0325 mol de e⁻', 13.5, 'bold', '#2f6fb3'))
    o.append(chip(540, 100, '6,495·10⁻³ mol IO₃⁻', 'ox', 14))
    o.append(texto(540, 134, 'se los reparten', 12.5, 'bold', '#d35400'))
    o.append(flecha_e(255, 100, 445, 100, 30))
    o.append(f"<rect x='150' y='190' width='420' height='70' rx='12' fill='#fff8dc' stroke='#b38f00' stroke-width='2'/>")
    o.append(texto(360, 218, '0,0325 mol e⁻ ÷ 6,495·10⁻³ mol I = 5 e⁻ por I', 15, 'bold', '#5c4700'))
    o.append(texto(360, 244, 'el I estaba en +5 y coge 5 e⁻ → queda en 0 → I₂', 14, 'bold', '#7209b9'))
    o.append(texto(FW / 2, 296, 'e⁻ que da el reductor = e⁻ que coge el oxidante', 14, 'bold', '#7209b9'))
    return fig(330, ''.join(o))


# ======================================================== 5 · yodometría (P7-6.20)
def t5_lab():
    o = []
    b = 270
    o.append(numero(10, 24, 1, 'Disuelvo el mineral'))
    o.append(vaso(90, b, 120, 120, '#cfe6fb', .62, [('Cu²⁺', 'r'), ('Cu²⁺', 'r'), ('NO₃⁻', 'e')]))
    o.append(nota(40, b + 28, ['2,00 g + HNO₃', 'Cu → Cu²⁺ (azul)']))
    o.append(flecha(155, 190, 215, 190, 'KI|(exceso)'))
    o.append(numero(225, 24, 2, 'Añado KI'))
    o.append(vaso(290, b, 120, 120, '#e7b36a', .62, [('I₂', 'p'), ('I⁻', 'x')], 'CuI ↓', None))
    o.append(nota(240, b + 40, ['se forma I₂ (marrón)', 'y CuI (sólido blanco)']))
    o.append(flecha(355, 190, 415, 190, 'valoro|el I₂'))
    o.append(numero(430, 24, 3, 'Valoro el I₂ con tiosulfato'))
    o.append(bureta(520, 52, 150, ['S₂O₃²⁻ 0,200 M'], None, y_base=b + 1, liquido='#f5f7fa'))
    o.append(erlenmeyer(520, b, 110, 90, '#f6e2bd', .5, [('I₂', 'r'), ('I⁻', 'p')]))
    o.append(nota(470, b + 28, ['el marrón se aclara;', 'sin I₂ → paro: 76,5 mL']))
    return fig(b + 70, ''.join(o))


def t5_zoom():
    o = [zoom_marco(330, 'el relevo de electrones: el I₂ es solo el mensajero')]
    o.append(chip(110, 110, '2 I⁻', 'red', 15))
    o.append(flecha_e(140, 100, 300, 100, 30))
    o.append(chip(340, 110, '2 Cu²⁺', 'ox', 15))
    o.append(texto(220, 146, '① el I⁻ da 2 e⁻ al Cu²⁺', 13, 'bold', '#333'))
    o.append(texto(340, 146, '→ 2 CuI', 13, 'bold', '#7209b9'))
    o.append(chip(110, 220, 'I₂', 'prod', 15))
    o.append(f"<path d='M110 128 V200' stroke='#7209b9' stroke-width='2.4' marker-end='url(#pta)'/>")
    o.append(chip(400, 220, '2 S₂O₃²⁻', 'red', 15))
    o.append(flecha_e(360, 212, 140, 212, -30))
    o.append(texto(260, 262, '② el tiosulfato le devuelve 2 e⁻ al I₂ → otra vez 2 I⁻', 13, 'bold', '#333'))
    o.append(caja(500, 70, 205, 170, ['La cuenta:', '2 Cu²⁺ cogen 2 e⁻', '= 2 e⁻ que pone', 'el S₂O₃²⁻', '→ 1 Cu : 1 S₂O₃²⁻']))
    o.append(texto(FW / 2, 300, 'El yodo empieza y acaba como I⁻: solo lleva los e⁻ del tiosulfato al cobre', 13.5, 'bold', '#7209b9'))
    return fig(330, ''.join(o))


# ======================================================== 6 · retrovaloración (P7-6.23)
def t6_lab():
    o = []
    b = 270
    o.append(numero(10, 24, 1, 'Mineral + oxálico de MÁS'))
    o.append(vaso(100, b, 130, 120, '#eef3fb', .62, [('H₂C₂O₄', 'r'), ('H₂C₂O₄', 'x'), ('H⁺', 'e')], 'MnO₂', None))
    o.append(nota(40, b + 40, ['0,533 g de mineral', '+ 1,179 g de oxálico']))
    o.append(flecha(170, 190, 230, 190, 'reaccionan'))
    o.append(numero(235, 24, 2, 'Se gasta el MnO₂'))
    o.append(vaso(310, b, 130, 120, '#eef3fb', .62, [('Mn²⁺', 'p'), ('H₂C₂O₄', 'x')], None, 'CO₂'))
    o.append(nota(250, b + 28, ['no queda MnO₂;', 'sobra parte del oxálico']))
    o.append(flecha(380, 190, 440, 190, 'valoro lo|que sobra'))
    o.append(numero(450, 24, 3, 'Valoro el oxálico que sobra'))
    o.append(bureta(560, 52, 150, ['KMnO₄', '0,1000 M'], ['30,06 mL'], y_base=b + 1, liquido='#b05bc4'))
    o.append(erlenmeyer(560, b, 110, 90, '#f6c8e8', .5, [('Mn²⁺', 'p')]))
    o.append(nota(505, b + 28, ['mide SOLO el oxálico', 'que había sobrado']))
    return fig(b + 70, ''.join(o))


def t6_zoom():
    o = [zoom_marco(300, 'la barra del oxálico')]
    x0, y, w = 60, 110, 600
    tot = 0.01310
    seg = [(5.58e-3, '#9cc3ee', 'lo gastó el MnO₂ (lo que busco)', '5,58·10⁻³ mol'), (7.515e-3, '#e9a7a7', 'sobra → lo valora el KMnO₄', '7,515·10⁻³ mol')]
    x = x0
    for v, c, t, n in seg:
        wseg = w * v / tot
        o.append(f"<rect x='{x}' y='{y}' width='{wseg}' height='50' fill='{c}' stroke='#444'/>")
        o.append(texto(x + wseg / 2, y + 22, t, 12, 'bold', '#222'))
        o.append(texto(x + wseg / 2, y + 40, n, 12, 'normal', '#222'))
        x += wseg
    o.append(f"<path d='M{x0} {y-12} H{x0+w}' stroke='#7209b9' stroke-width='2' marker-end='url(#pta)' marker-start='url(#pta)'/>")
    o.append(texto(x0 + w / 2, y - 20, 'oxálico añadido: 1,179 g ÷ 90,034 = 0,01310 mol', 13.5, 'bold', '#7209b9'))
    o.append(texto(FW / 2, 210, 'lo que reaccionó = lo añadido − lo que sobra', 16, 'bold', '#7209b9'))
    o.append(texto(FW / 2, 238, '0,01310 − 0,007515 = 5,58·10⁻³ mol de oxálico = mol de MnO₂ (1 : 1)', 14, 'bold', '#222'))
    o.append(texto(FW / 2, 270, 'MnO₂ coge 2 e⁻ (Mn +4 → +2) y cada oxálico da 2 e⁻ → 1 : 1', 13, 'normal', '#444'))
    return fig(300, ''.join(o))


# ======================================================== 7 · dos valoraciones (P7-6.27)
def t7_lab():
    o = []
    b = 270
    o.append(numero(10, 24, 1, 'Fe²⁺ y Fe³⁺ juntos'))
    o.append(vaso(90, b, 120, 120, '#f1f0d8', .62, [('Fe²⁺', 'r'), ('Fe³⁺', 'x'), ('Fe²⁺', 'r'), ('Fe³⁺', 'x')]))
    o.append(nota(40, b + 28, ['25,0 mL', '¿cuánto de cada uno?']))
    o.append(flecha(155, 190, 195, 190))
    o.append(numero(205, 24, 2, 'KMnO₄: solo ve el Fe²⁺'))
    o.append(bureta(270, 52, 150, ['KMnO₄', '0,0200 M'], ['23,0 mL'], y_base=b + 1, liquido='#b05bc4'))
    o.append(erlenmeyer(270, b, 100, 90, '#f1f0d8', .5, [('Fe³⁺', 'p'), ('Fe³⁺', 'x')]))
    o.append(nota(225, b + 28, ['el Fe³⁺ ya está oxidado:', 'el KMnO₄ no lo toca']))
    o.append(flecha(330, 190, 380, 190, '+ Zn'))
    o.append(numero(385, 24, 3, 'Zn: todo a Fe²⁺'))
    o.append(nota(395, b + 28, ['el Zn reduce', 'el Fe³⁺ a Fe²⁺']))
    o.append(vaso(440, b, 100, 110, '#f1f0d8', .62, [('Fe²⁺', 'r'), ('Fe²⁺', 'r'), ('Zn²⁺', 'e')]))
    o.append(flecha(495, 190, 535, 190))
    o.append(numero(540, 24, 4, 'Dicromato: ve TODO'))
    o.append(bureta(620, 52, 150, ['K₂Cr₂O₇', '0,0150 M'], ['40,0 mL'], y_base=b + 1, liquido='#f6b26b'))
    o.append(erlenmeyer(620, b, 100, 90, '#cfead6', .5, [('Fe³⁺', 'p'), ('Cr³⁺', 'p')]))
    o.append(nota(575, b + 28, ['mide el Fe TOTAL']))
    return fig(b + 70, ''.join(o))


def t7_zoom():
    o = [zoom_marco(260, 'qué mide cada valoración')]
    x0, w = 120, 480
    o.append(f"<rect x='{x0}' y='80' width='{w*2.30/3.60}' height='44' fill='#9cc3ee' stroke='#444'/>")
    o.append(f"<rect x='{x0+w*2.30/3.60}' y='80' width='{w*1.30/3.60}' height='44' fill='#e9a7a7' stroke='#444'/>")
    o.append(texto(x0 + w * 2.30 / 3.60 / 2, 107, 'Fe²⁺ = 2,30·10⁻³ mol', 13, 'bold', '#123e6b'))
    o.append(texto(x0 + w * 2.30 / 3.60 + w * 1.30 / 3.60 / 2, 107, 'Fe³⁺ = ?', 13, 'bold', '#7a1e1e'))
    o.append(texto(x0 - 10, 107, 'KMnO₄ →', 12.5, 'bold', '#7209b9', 'end'))
    o.append(f"<path d='M{x0} 150 H{x0+w}' stroke='#d35400' stroke-width='2.4' marker-end='url(#pta)' marker-start='url(#pta)'/>")
    o.append(texto(x0 + w / 2, 172, 'dicromato → Fe total = 3,60·10⁻³ mol', 13.5, 'bold', '#d35400'))
    o.append(texto(FW / 2, 216, 'Fe³⁺ = total − Fe²⁺ = 3,60·10⁻³ − 2,30·10⁻³ = 1,30·10⁻³ mol', 15, 'bold', '#7209b9'))
    return fig(260, ''.join(o))


FIGS = {f'{t}_{k}': f for t in range(1, 8) for k, f in (('lab', globals()[f't{t}_lab']), ('zoom', globals()[f't{t}_zoom']))}


# ======================================================== ¿para qué el H₂SO₄? (glosario)
def acido():
    o = []
    o.append(texto(FW / 2, 26, '¿Para qué se valora «en presencia de H₂SO₄»?', 16, 'bold', '#7209b9'))
    # izquierda: con ácido
    o.append(numero(16, 62, 1, 'CON ácido (H₂SO₄)'))
    o.append(erlenmeyer(110, 250, 120, 110, '#f8f3fb', .55, [('H⁺', 'r'), ('H⁺', 'r'), ('SO₄²⁻', 'e'), ('H₂O₂', 'r')]))
    o.append(nota(185, 120, ['MnO₄⁻ + 8 H⁺ + 5 e⁻', '→ Mn²⁺ + 4 H₂O', 'coge 5 e⁻', 'Mn²⁺: incoloro', '→ el morado desaparece', '   y el final se ve (rosa)']))
    # derecha: sin ácido
    o.append(numero(380, 62, 2, 'SIN ácido (neutro)'))
    o.append(erlenmeyer(470, 250, 120, 110, '#f8f3fb', .55, [('H₂O₂', 'r')], 'MnO₂ ↓ (marrón)'))
    o.append(nota(545, 120, ['MnO₄⁻ + 2 H₂O + 3 e⁻', '→ MnO₂ + 4 OH⁻', 'coge solo 3 e⁻', 'sólido marrón', '→ ensucia y no se ve', '   el punto final']))
    o.append(caja(30, 300, 660, 112, ['El H₂SO₄ pone los H⁺ que pide la semirreacción del permanganato:',
                                      'así el Mn baja hasta Mn²⁺ (5 e⁻) y la relación es la que usas en las cuentas (2 : 5, 1 : 5)',
                                      'No es un dato para las cuentas: no reacciona con lo que mides y su SO₄²⁻ es espectador',
                                      'Solo aparece en la ecuación neutra (3 H₂SO₄ → K₂SO₄ + 2 MnSO₄)']))
    o.append(caja(30, 426, 660, 70, ['¿Por qué H₂SO₄ y no HCl ni HNO₃?',
                                     'el HCl tiene Cl⁻, que el permanganato oxida (gastaría de más) · el HNO₃ ya es oxidante'], '#0a5d0a', '#f2fbf2'))
    return fig(510, ''.join(o))


FIGS['acido'] = acido
