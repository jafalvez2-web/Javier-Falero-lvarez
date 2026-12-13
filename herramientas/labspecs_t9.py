"""Dibujos del Tema 9 (Equilibrio químico), momento a momento.

Teoría (T_*) y una «película» por problema (P9-*): qué hay en el recipiente en cada momento
(inicio → reacciona → equilibrio), con las moléculas contadas en proporción a los moles.
Uso: build_t9_planteamientos.py los escribe en img/t9_*.svg
"""
import math, random
from lab2 import *
from labspecs_sem4 import termometro

D = {}
FW = 720
AZ, RO, VE, MO, NA, GR, AM = '#2f6fb3', '#c0392b', '#0a7a3a', '#7209b9', '#e67e22', '#8a8f94', '#d4a400'


def fig(h, c):
    return svg(FW, h, c)


def t(x, y, s, size=11.5, w='normal', c='#222', a='middle'):
    return texto(x, y, s, size, w, c, a)


def lineas(x, y, ls, size=11.5, a='start', c='#222', first=MO):
    return ''.join(texto(x, y + i * (size + 4), l, size, 'bold' if i == 0 else 'normal', first if i == 0 else c, a) for i, l in enumerate(ls))


def bola(x, y, c, r=6):
    return f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r}' fill='{c}' stroke='#333' stroke-width='.6'/>"


def glifo(x, y, cols, r=4.6):
    """molécula: bolitas pegadas en fila (una por átomo/grupo)"""
    n = len(cols)
    x0 = x - (n - 1) * r * .85
    return ''.join(bola(x0 + i * r * 1.7, y, c, r) for i, c in enumerate(cols))


def flechita(x1, y1, x2, y2, c=MO, w=2.2):
    return f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{c}' stroke-width='{w}' marker-end='url(#pta)'/>"


def recipiente(x, y, w, h, mols, seed=1, tapa=True, fondo='#fbfdff', solido=None, celda=21):
    """Recipiente cerrado (x, y = esquina sup. izq.). mols = [(glifo, n), ...] colocadas sin solaparse."""
    o = [f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='12' fill='{fondo}' stroke='{GLASS}' stroke-width='2.2'/>"]
    if tapa:
        o.append(f"<rect x='{x+w/2-18}' y='{y-12}' width='36' height='13' rx='3' fill='#8d6e63'/>")
    hs = 0
    if solido:
        hs = 26
        o.append(f"<rect x='{x+6}' y='{y+h-hs-4}' width='{w-12}' height='{hs}' rx='5' fill='{solido[1]}' stroke='#777'/>")
        o.append(t(x + w / 2, y + h - 12, solido[0], 10.5, 'bold', '#333'))
    lmax = max([len(g) for g, n in mols if n] or [1])
    cx_ = max(celda, lmax * 8.2 + 7)
    cols, rows = int((w - 14) // cx_), int((h - 14 - hs) // celda)
    cells = [(i, j) for j in range(rows) for i in range(cols)]
    rnd = random.Random(seed)
    rnd.shuffle(cells)
    k = 0
    for g, n in mols:
        for _ in range(n):
            if k >= len(cells):
                break
            i, j = cells[k]
            k += 1
            cx = x + 7 + cx_ / 2 + i * cx_ + rnd.uniform(-2, 2)
            cy = y + 7 + celda / 2 + j * celda + rnd.uniform(-2.5, 2.5)
            o.append(glifo(cx, cy, g))
    return ''.join(o)


def leyenda_mol(x, y, items, dx=None, size=11):
    """items = [(glifo, nombre)] en fila"""
    o, cx = [], x
    for g, nom in items:
        o.append(glifo(cx + 10, y - 4, g))
        o.append(t(cx + 22 + len(g) * 4, y, nom, size, 'bold', '#222', 'start'))
        cx += dx or (40 + len(g) * 8 + 7.2 * len(nom))
    return ''.join(o)


def momento_t(x, y, n, txt, size=12):
    return (f"<circle cx='{x+11}' cy='{y}' r='11' fill='{MO}'/>" + t(x + 11, y + 4.5, str(n), 12, 'bold', 'white')
            + t(x + 28, y + 4.5, txt, size, 'bold', MO, 'start'))


def pelicula(frames, ley, h=150, w=150, top=58, seed=3, etiquetas=None, pie=None, caja_final=None):
    """frames = [(titulo, mols, [líneas de pie]), ...]; flechas entre ellos con etiquetas opcionales"""
    n = len(frames)
    gap = (FW - 20 - n * w) / max(n - 1, 1)
    o = []
    for i, (tit, mols, pies) in enumerate(frames):
        x = 10 + i * (w + gap)
        o.append(momento_t(x, top - 30, i + 1, tit, 11.5))
        o.append(recipiente(x, top, w, h, mols, seed + i))
        for q, l in enumerate(pies):
            o.append(t(x + w / 2, top + h + 18 + q * 15, l, 10.5, 'bold' if q == 0 else 'normal', MO if q == 0 else '#222'))
        if i < n - 1:
            ax = x + w + 6
            o.append(flechita(ax, top + h / 2, ax + gap - 12, top + h / 2))
            if etiquetas and etiquetas[i]:
                for q, l in enumerate(etiquetas[i].split('|')):
                    o.append(t(ax + (gap - 6) / 2, top + h / 2 - 10 - 13 * (len(etiquetas[i].split('|')) - 1 - q), l, 10, 'bold', MO))
    yb = top + h + 18 + 15 * max(len(f[2]) for f in frames) + 6
    o.append(leyenda_mol(20, yb + 8, ley))
    yb += 22
    if pie:
        o.append(t(FW / 2, yb + 6, pie, 10.5, 'normal', '#444'))
        yb += 18
    if caja_final:
        hh = 20 + 17 * len(caja_final)
        o.append(caja(40, yb, FW - 80, hh, caja_final, VE, '#f2fbf2'))
        yb += hh + 6
    return o, yb + 8


def manometro(x, y, lect, ang=-40, r=22):
    a = math.radians(ang - 90)
    return (f"<circle cx='{x}' cy='{y}' r='{r}' fill='white' stroke='{GLASS}' stroke-width='2'/>"
            f"<line x1='{x}' y1='{y}' x2='{x + (r-5)*math.cos(a):.1f}' y2='{y + (r-5)*math.sin(a):.1f}' stroke='{RO}' stroke-width='2.2'/>"
            + ''.join(t(x, y + r + 15 + 14 * q, l, 11, 'bold', '#222') for q, l in enumerate(lect.split('|'))))


def ejes(x0, y0, w, h, xl, yl):
    return (f"<line x1='{x0}' y1='{y0}' x2='{x0+w}' y2='{y0}' stroke='#444' stroke-width='1.5' marker-end='url(#pta)'/>"
            f"<line x1='{x0}' y1='{y0}' x2='{x0}' y2='{y0-h}' stroke='#444' stroke-width='1.5' marker-end='url(#pta)'/>"
            + t(x0 + w, y0 + 18, xl, 10.5, 'bold', '#444', 'end') + t(x0 + 6, y0 - h - 6, yl, 10.5, 'bold', '#444', 'start'))


def embudo(x, y, n_aq, n_org, etq_aq='agua', etq_org='disolvente orgánico', org_abajo=True, seed=5, h_aq=70, h_org=40, soluto=AM):
    """Embudo de decantación: dos capas con bolitas de soluto (x = centro, y = parte de arriba del cuerpo)"""
    hb = h_aq + h_org
    o = [f"<path d='M{x-60} {y} Q{x-64} {y+hb+30} {x-8} {y+hb+58} L{x-5} {y+hb+80} H{x+5} L{x+8} {y+hb+58} Q{x+64} {y+hb+30} {x+60} {y} Z' fill='#fbfdff' stroke='{GLASS}' stroke-width='2.2'/>",
         f"<rect x='{x-8}' y='{y-16}' width='16' height='16' fill='#8d6e63'/>",
         f"<rect x='{x-12}' y='{y+hb+64}' width='24' height='7' rx='2' fill='#555'/>"]
    capa = [(etq_org, '#fbe5c8', n_org, h_org), (etq_aq, '#dbeefa', n_aq, h_aq)] if org_abajo else [(etq_aq, '#dbeefa', n_aq, h_aq), (etq_org, '#fbe5c8', n_org, h_org)]
    capa = capa[::-1]   # de arriba abajo
    yy = y + 6
    rnd = random.Random(seed)
    for nom, col, n, hh in capa:
        o.append(f"<rect x='{x-56}' y='{yy}' width='112' height='{hh}' fill='{col}' opacity='.95'/>")
        for k in range(n):
            o.append(bola(x - 46 + rnd.random() * 92, yy + 7 + rnd.random() * (hh - 14), soluto, 4.2))
        o.append(t(x + 66, yy + hh / 2 + 4, nom, 10.5, 'bold', '#333', 'start'))
        yy += hh
    return ''.join(o)


# ======================================================================== TEORÍA
def T_dinamico():
    o = [numero(16, 24, 1, 'Equilibrio dinámico: dos procesos contrarios a la MISMA velocidad (diap. 3)')]
    x, y = 40, 70
    o.append(f"<rect x='{x}' y='{y}' width='170' height='170' rx='14' fill='#fbfdff' stroke='{GLASS}' stroke-width='2.2'/>")
    o.append(f"<rect x='{x+2}' y='{y+105}' width='166' height='63' rx='12' fill='#dbeefa'/>")
    o.append(f"<rect x='{x+67}' y='{y-12}' width='36' height='13' rx='3' fill='#8d6e63'/>")
    rnd = random.Random(2)
    for k in range(20):
        o.append(bola(x + 14 + (k % 10) * 15.5, y + 120 + (k // 10) * 22, AZ, 5.5))
    for k in range(9):
        o.append(bola(x + 15 + rnd.random() * 140, y + 15 + rnd.random() * 75, AZ, 5))
    o.append(flechita(x + 30, y + 108, x + 30, y + 70, RO))
    o.append(flechita(x + 105, y + 70, x + 105, y + 108, VE))
    o.append(t(x + 36, y + 92, 'se van', 10.5, 'bold', RO, 'start'))
    o.append(t(x + 111, y + 92, 'vuelven', 10.5, 'bold', VE, 'start'))
    o.append(rotulo(x + 85, y + 192, ['recipiente cerrado', 'tantas se van como vuelven', '→ el nivel y la presión ya no cambian'], 10.5))
    # gráfica moles-tiempo diap. 4
    x0, y0 = 330, 230
    o.append(ejes(x0, y0, 340, 160, 'tiempo', 'moles'))
    o.append(f"<path d='M{x0} {y0-150} C{x0+60} {y0-70} {x0+120} {y0-60} {x0+330} {y0-58}' fill='none' stroke='{RO}' stroke-width='2.4'/>")
    o.append(f"<path d='M{x0} {y0-75} C{x0+60} {y0-40} {x0+120} {y0-32} {x0+330} {y0-30}' fill='none' stroke='{AZ}' stroke-width='2.4'/>")
    o.append(f"<path d='M{x0} {y0} C{x0+60} {y0-40} {x0+120} {y0-48} {x0+330} {y0-50}' fill='none' stroke='{VE}' stroke-width='2.4'/>")
    o.append(f"<line x1='{x0+170}' y1='{y0}' x2='{x0+170}' y2='{y0-160}' stroke='#999' stroke-dasharray='4 3'/>")
    o.append(t(x0 + 175, y0 - 140, 'a partir de aquí: EQUILIBRIO', 10.5, 'bold', MO, 'start'))
    o.append(t(x0 + 175, y0 - 125, 'las cantidades ya no cambian', 10.5, 'normal', '#333', 'start'))
    o.append(t(x0 + 334, y0 - 62, 'H₂', 11, 'bold', RO, 'start'))
    o.append(t(x0 + 334, y0 - 46, 'CH₃OH', 11, 'bold', VE, 'start'))
    o.append(t(x0 + 334, y0 - 26, 'CO', 11, 'bold', AZ, 'start'))
    o.append(t(x0 + 170, y0 + 36, 'CO (g) + 2 H₂ (g) ⇌ CH₃OH (g)   (diap. 4)', 11.5, 'bold', '#222'))
    o.append(caja(40, 300, 640, 50, ['No se para: la reacción sigue en los dos sentidos, pero a la misma velocidad.',
                                     'Por eso las concentraciones quedan constantes (no iguales: constantes).'], VE, '#f2fbf2'))
    return fig(362, ''.join(o))


D['T_dinamico'] = T_dinamico


def T_K():
    o = [numero(16, 24, 1, 'Cómo se escribe la K: productos arriba, reactivos abajo, coeficientes de exponente')]
    o.append(t(FW / 2, 70, 'a A + b B  ⇌  g G + h H', 20, 'bold', '#222'))
    o.append(f"<rect x='170' y='92' width='380' height='92' rx='12' fill='#f6effb' stroke='{MO}' stroke-width='2'/>")
    o.append(t(250, 146, 'Kc  =', 22, 'bold', MO))
    o.append(t(420, 128, '[G]ᵍ · [H]ʰ', 21, 'bold', VE))
    o.append(f"<line x1='320' y1='138' x2='520' y2='138' stroke='#222' stroke-width='2'/>")
    o.append(t(420, 168, '[A]ᵃ · [B]ᵇ', 21, 'bold', AZ))
    o.append(t(600, 128, '← productos', 11.5, 'bold', VE, 'start'))
    o.append(t(600, 168, '← reactivos', 11.5, 'bold', AZ, 'start'))
    o.append(t(FW / 2, 210, '[ ] = concentración EN EL EQUILIBRIO (mol/L) · sin unidades (diap. 5)', 11.5, 'bold', '#333'))
    o.append(caja(30, 230, 310, 84, ['NO entran (diap. 9):', 'sólidos (s) y líquidos puros (l):', 'su «concentración» no puede cambiar.', 'Ej.: C (s) + O₂ ⇌ CO₂ → Kp = P(CO₂)/P(O₂)'], RO, '#fdf2f2'))
    o.append(caja(380, 230, 310, 84, ['Si cambio la ecuación (diap. 6):', 'doblo coeficientes → K²', 'le doy la vuelta → 1/K', 'sumo ecuaciones → multiplico las K'], AZ, '#eef3fb'))
    return fig(326, ''.join(o))


D['T_K'] = T_K


def T_Kp():
    o = [numero(16, 24, 1, 'Kp (con presiones) y Kc (con concentraciones) se pasan una a la otra (diap. 7)')]
    o.append(t(FW / 2, 72, '2 SO₂ (g) + O₂ (g) ⇌ 2 SO₃ (g)', 18, 'bold', '#222'))
    o.append(t(FW / 2 - 140, 112, 'Kp = P(SO₃)² / (P(SO₂)² · P(O₂))', 13.5, 'bold', MO))
    o.append(t(FW / 2 + 160, 112, 'P = (n/V)·R·T = [ ]·R·T', 13.5, 'bold', VE))
    o.append(f"<rect x='200' y='132' width='320' height='46' rx='10' fill='#f6effb' stroke='{MO}' stroke-width='2'/>")
    o.append(t(FW / 2 - 10, 164, 'Kp = Kc · (R·T)', 20, 'bold', MO))
    o.append(t(FW / 2 + 80, 152, 'Δn', 14, 'bold', MO, 'start'))
    o.append(t(FW / 2, 204, 'Δn = moles de GAS de productos − moles de GAS de reactivos', 12.5, 'bold', '#222'))
    for i, (a, b, c) in enumerate((('reactivos (gas)', '2 + 1 = 3', AZ), ('productos (gas)', '2', VE), ('Δn', '2 − 3 = −1', MO))):
        x = 140 + i * 220
        o.append(f"<rect x='{x-90}' y='220' width='180' height='50' rx='9' fill='white' stroke='{c}' stroke-width='1.8'/>")
        o.append(t(x, 240, a, 11, 'bold', c))
        o.append(t(x, 260, b, 14, 'bold', '#222'))
    o.append(t(FW / 2, 296, 'Aquí Kp = Kc · (RT)⁻¹ · R = 0,08206 atm·L/(mol·K) · T en kelvin · si Δn = 0, Kp = Kc', 11.5, 'normal', '#333'))
    return fig(310, ''.join(o))


D['T_Kp'] = T_Kp


def T_alfa():
    o = [numero(16, 24, 1, 'Grado de disociación α: qué fracción de lo que puse se ha roto (diap. 8)')]
    G = [AZ, AZ]
    o.append(momento_t(20, 62, 1, 'Pongo 10 moléculas'))
    o.append(recipiente(20, 80, 190, 150, [(G, 10)], 4))
    o.append(flechita(222, 155, 290, 155))
    o.append(t(256, 145, 'se rompen 3', 10.5, 'bold', MO))
    o.append(momento_t(300, 62, 2, 'Equilibrio'))
    o.append(recipiente(300, 80, 190, 150, [(G, 7), ([AZ], 6)], 6))
    o.append(rotulo(395, 252, ['quedan 7 sin romper', 'y han salido 6 átomos sueltos'], 10.5))
    o.append(f"<rect x='510' y='90' width='190' height='130' rx='10' fill='#f6effb' stroke='{MO}' stroke-width='2'/>")
    o.append(lineas(522, 116, ['α = rotas / iniciales', 'α = 3/10 = 0,30', '(30 %)', 'sin romper: 1 − α = 0,70'], 12.5))
    o.append(caja(40, 280, 640, 46, ['Con α haces la tabla: se rompe c₀·α  ·  queda c₀·(1 − α)  ·  sale lo que diga la reacción'], VE, '#f2fbf2'))
    return fig(338, ''.join(o))


D['T_alfa'] = T_alfa


def T_valorK():
    o = [numero(16, 24, 1, 'Qué dice el valor de K (diap. 9)')]
    x0, x1, y = 60, 660, 120
    o.append(f"<defs><linearGradient id='gk' x1='0' x2='1'><stop offset='0' stop-color='{AZ}'/><stop offset='1' stop-color='{VE}'/></linearGradient></defs>")
    o.append(f"<rect x='{x0}' y='{y-8}' width='{x1-x0}' height='16' rx='8' fill='url(#gk)'/>")
    for i, e in enumerate(range(-10, 11, 5)):
        x = x0 + (x1 - x0) * i / 4
        o.append(f"<line x1='{x}' y1='{y-14}' x2='{x}' y2='{y+14}' stroke='#333' stroke-width='1.5'/>")
        o.append(t(x, y + 32, {-10: '10⁻¹⁰', -5: '10⁻⁵', 0: '1', 5: '10⁵', 10: '10¹⁰'}[e], 13, 'bold', '#222'))
    o.append(lineas(x0, 196, ['K muy pequeña (≪ 1)', 'casi no se forman productos', 'en el equilibrio: casi todo reactivos'], 11.5, first=AZ))
    o.append(lineas(x1, 196, ['K muy grande (≫ 1)', 'la reacción va casi completa', 'en el equilibrio: casi todo productos'], 11.5, 'end', first=VE))
    o.append(lineas(FW / 2, 196, ['K ≈ 1', 'hay de todo en cantidades', 'parecidas'], 11.5, 'middle', first=MO))
    return fig(250, ''.join(o))


D['T_valorK'] = T_valorK


def T_QK():
    o = [numero(16, 24, 1, 'Q frente a K: ¿hacia dónde va la reacción? (diap. 10)')]
    o.append(t(FW / 2, 60, 'Q se calcula igual que K, pero con las concentraciones de AHORA (no las del equilibrio)', 11.5, 'bold', '#333'))
    casos = [('Q < K', 'faltan productos', '→ va hacia la DERECHA', '(se forman productos)', VE),
             ('Q = K', 'ya está en equilibrio', 'no cambia nada', '', MO),
             ('Q > K', 'sobran productos', '← va hacia la IZQUIERDA', '(se forman reactivos)', AZ)]
    for i, (a, b, c, d, col) in enumerate(casos):
        x = 125 + i * 235
        o.append(f"<rect x='{x-105}' y='80' width='210' height='170' rx='12' fill='white' stroke='{col}' stroke-width='2'/>")
        o.append(t(x, 110, a, 20, 'bold', col))
        # recta con Q y K
        o.append(f"<line x1='{x-80}' y1='150' x2='{x+80}' y2='150' stroke='#444' stroke-width='2'/>")
        kx = x + 20
        qx = {0: x - 50, 1: kx, 2: x + 70}[i]
        o.append(f"<line x1='{kx}' y1='140' x2='{kx}' y2='160' stroke='{MO}' stroke-width='3'/>")
        o.append(t(kx, 178, 'K', 12, 'bold', MO))
        o.append(f"<circle cx='{qx}' cy='150' r='7' fill='{col}'/>")
        o.append(t(qx, 136, 'Q', 12, 'bold', col))
        if i != 1:
            o.append(flechita(qx + (12 if i == 0 else -12), 150, kx + (-6 if i == 0 else 6), 150, col, 2.6))
        o.append(t(x, 204, b, 11.5, 'bold', '#222'))
        o.append(t(x, 222, c, 11.5, 'bold', col))
        o.append(t(x, 238, d, 10.5, 'normal', '#333'))
    o.append(t(FW / 2, 276, 'Q va «andando» hasta K: si al principio no hay productos, Q = 0 y siempre va a la derecha.', 11.5, 'bold', MO))
    return fig(292, ''.join(o))


D['T_QK'] = T_QK


def T_lech_cant():
    o = [numero(16, 24, 1, 'Le Châtelier 1 · Añado una sustancia: el equilibrio se la «come» en parte (diap. 12)')]
    S2, O2, S3 = [NA, RO, RO], [RO, RO], [NA, RO, RO, RO]
    ley = [(S2, 'SO₂'), (O2, 'O₂'), (S3, 'SO₃')]
    frames = [('Equilibrio (10 L)', [(S3, 7), (S2, 3), (O2, 2)], ['Q = K', '0,68 SO₃ · 0,32 SO₂ · 0,16 O₂']),
              ('Añado 1,00 mol SO₃', [(S3, 17), (S2, 3), (O2, 2)], ['Q > K', 'sobra producto']),
              ('Nuevo equilibrio', [(S3, 15), (S2, 5), (O2, 4)], ['Q = K otra vez (misma K)', '1,46 SO₃ · 0,54 SO₂ · 0,37 O₂'])]
    f, yb = pelicula(frames, ley, h=140, w=170, etiquetas=['+ SO₃', 'gasta parte|del SO₃ ←'], top=100,
                     caja_final=['Añado producto → va hacia reactivos · Añado reactivo → va hacia productos',
                                 'Quito algo → el equilibrio lo vuelve a fabricar. La K NO cambia.'])
    o += f
    o.append(t(FW / 2, 52, '2 SO₂ (g) + O₂ (g) ⇌ 2 SO₃ (g)  ·  cada molécula dibujada ≈ 0,1 mol', 11, 'bold', '#444'))
    return fig(yb, ''.join(o))


D['T_lech_cant'] = T_lech_cant


def T_lech_V():
    o = [numero(16, 24, 1, 'Le Châtelier 2 · Cambio el volumen: gana el lado con MENOS moles de gas (diap. 13-14)')]
    S2, O2, S3 = [NA, RO, RO], [RO, RO], [NA, RO, RO, RO]
    o.append(t(FW / 2, 52, '2 SO₂ + O₂ (3 moles de gas)  ⇌  2 SO₃ (2 moles de gas)', 12, 'bold', '#444'))
    o.append(momento_t(20, 80, 1, 'Equilibrio en 10 L'))
    o.append(recipiente(20, 98, 250, 170, [(S3, 7), (S2, 3), (O2, 2)], 11))
    o.append(rotulo(145, 290, ['0,68 SO₃ · 0,32 SO₂ · 0,16 O₂'], 10.5))
    o.append(flechita(284, 183, 360, 183))
    o.append(t(322, 170, 'aprieto', 10.5, 'bold', MO))
    o.append(t(322, 205, '10 L → 1 L', 10.5, 'bold', MO))
    o.append(momento_t(380, 80, 2, 'Nuevo equilibrio en 1 L'))
    o.append(f"<rect x='380' y='98' width='150' height='170' rx='4' fill='none' stroke='#bbb' stroke-dasharray='5 4'/>")
    o.append(recipiente(385, 160, 140, 108, [(S3, 8), (S2, 2), (O2, 1)], 12, tapa=False))
    o.append(f"<rect x='381' y='146' width='148' height='12' fill='#666'/><rect x='450' y='100' width='10' height='46' fill='#666'/>")
    o.append(rotulo(455, 290, ['0,83 SO₃ · 0,17 SO₂ · 0,09 O₂', 'más SO₃: menos moléculas de gas'], 10.5))
    o.append(caja(550, 110, 160, 130, ['¿Por qué?', 'Al apretar sube la', 'presión. El sistema', 'la baja haciendo', 'MENOS moléculas.', 'La K no cambia.'], MO, '#f6effb'))
    o.append(caja(30, 330, 660, 70, ['Disminuyo V (aumento P) → hacia el lado con MENOS moles de gas.',
                                     'Aumento V → hacia el lado con MÁS moles de gas. Si los dos lados tienen igual → no se mueve.',
                                     'Sólidos y líquidos NO cuentan: solo moles de GAS.'], VE, '#f2fbf2'))
    return fig(412, ''.join(o))


D['T_lech_V'] = T_lech_V


def T_lech_inerte():
    o = [numero(16, 24, 1, 'Le Châtelier 2 bis · Gas inerte (N₂, He): ¿a volumen fijo o en un globo? (diap. 13)')]
    A, B = [AZ, AZ], [VE]
    o.append(momento_t(20, 62, 1, 'Recipiente RÍGIDO: meto He'))
    o.append(recipiente(20, 80, 160, 130, [(A, 4), (B, 6)], 21))
    o.append(flechita(190, 145, 230, 145))
    o.append(recipiente(240, 80, 160, 130, [(A, 4), (B, 6), ([GR], 10)], 22))
    o.append(rotulo(210, 236, ['sube la P total, pero cada gas sigue', 'en el mismo volumen: sus [ ] y sus P', 'parciales NO cambian → NO se mueve'], 10.5))
    o.append(momento_t(430, 62, 2, 'GLOBO (P fija): meto N₂'))
    o.append(f"<ellipse cx='500' cy='150' rx='55' ry='60' fill='#fdf6fb' stroke='{RO}' stroke-width='2'/>")
    o.append(f"<ellipse cx='640' cy='150' rx='72' ry='78' fill='#fdf6fb' stroke='{RO}' stroke-width='2'/>")
    rnd = random.Random(9)
    for k in range(10):
        o.append(glifo(475 + rnd.random() * 50, 115 + rnd.random() * 70, A if k < 4 else B))
    for k in range(20):
        o.append(glifo(600 + rnd.random() * 80, 100 + rnd.random() * 100, A if k < 3 else (B if k < 11 else [GR])))
    o.append(flechita(558, 150, 566, 150))
    o.append(rotulo(575, 250, ['el globo se hincha: es como', 'AUMENTAR el volumen → va al lado', 'con MÁS moles de gas'], 10.5))
    o.append(leyenda_mol(20, 300, [(A, 'N₂O₄ (1 mol)'), (B, 'NO₂ (cada una)'), ([GR], 'gas inerte')]))
    return fig(316, ''.join(o))


D['T_lech_inerte'] = T_lech_inerte


def T_lech_T():
    o = [numero(16, 24, 1, 'Le Châtelier 3 · La temperatura: es lo ÚNICO que cambia la K (diap. 15)')]
    o.append(t(FW / 2, 58, 'Piensa el calor como un reactivo o un producto más', 12.5, 'bold', MO))
    for i, (tit, ec, sube, baja, col) in enumerate((
            ('ENDOtérmica (ΔH° > 0)', 'A + calor ⇌ B', 'caliento → gasta calor → hacia B → K AUMENTA', 'enfrío → hacia A → K disminuye', RO),
            ('EXOtérmica (ΔH° < 0)', 'A ⇌ B + calor', 'caliento → gasta calor → hacia A → K DISMINUYE', 'enfrío → hacia B → K aumenta', AZ))):
        y = 80 + i * 108
        o.append(f"<rect x='30' y='{y}' width='660' height='96' rx='12' fill='white' stroke='{col}' stroke-width='2'/>")
        o.append(t(50, y + 26, tit, 13, 'bold', col, 'start'))
        o.append(t(500, y + 26, ec, 15, 'bold', '#222'))
        o.append(t(50, y + 56, '🔥 ' + sube, 12, 'bold', '#222', 'start'))
        o.append(t(50, y + 80, '❄ ' + baja, 12, 'normal', '#333', 'start'))
    o.append(caja(30, 304, 660, 64, ['Cuánto cambia la K → ecuación de van\'t Hoff (diap. 15):',
                                     'ln [K(T₁)/K(T₂)] = (ΔH°/R)·(1/T₂ − 1/T₁)  ·  T en K · ΔH° en J/mol · R = 8,314'], VE, '#f2fbf2'))
    o.append(caja(30, 380, 660, 46, ['Catalizador (diap. 16): acelera los DOS sentidos igual → llega antes, pero al MISMO equilibrio.'], GR, '#f4f4f4'))
    return fig(438, ''.join(o))


D['T_lech_T'] = T_lech_T


def T_vanthoff():
    o = [numero(16, 24, 1, 'Van\'t Hoff: con la K a una T y ΔH°, saco la K a otra T (o la T para una K)')]
    x0, y0 = 70, 260
    o.append(ejes(x0, y0, 300, 210, 'T', 'K'))
    rojo = lambda u: y0 - 8 - 187 * u ** 2.6
    azul = lambda u: y0 - 18 - 172 * (1 - u) ** 2.2
    for fn, col in ((rojo, RO), (azul, AZ)):
        pts = ' '.join(f'{x0+10+270*k/40:.1f},{fn(k/40):.1f}' for k in range(41))
        o.append(f"<polyline points='{pts}' fill='none' stroke='{col}' stroke-width='2.6'/>")
    o.append(t(x0 + 250, y0 - 190, 'ΔH° > 0', 12, 'bold', RO, 'end'))
    o.append(t(x0 + 280, y0 - 30, 'ΔH° < 0', 12, 'bold', AZ, 'end'))
    for u, lab in ((.45, '(T₁, K₁)'), (.85, '(T₂, K₂)')):
        px, py = x0 + 10 + 270 * u, rojo(u)
        o.append(bola(px, py, MO, 6) + t(px - 10, py - 6, lab, 11, 'bold', MO, 'end'))
    o.append(lineas(400, 70, ['Cómo se usa (diap. 15):', '1. Dos puntos: (T₁, K₁) y (T₂, K₂).', '   Uno de los 4 números es la incógnita.',
                               '2. ln (K₁/K₂) = (ΔH°/R)·(1/T₂ − 1/T₁)', '3. T en KELVIN · ΔH° en J/mol', '   R = 8,314 J/(mol·K)',
                               '4. Las dos K, en las mismas unidades', '   (Kp en atm, o las dos en mmHg).', '',
                               'Comprueba el sentido: si ΔH° > 0,', 'la T mayor tiene la K mayor.'], 12))
    o.append(caja(30, 290, 660, 50, ['Presión de vapor = Kp de líquido ⇌ gas. Hierve cuando Kp = P exterior (1 atm = 760 mmHg).',
                                     '(Lo que los libros llaman «Clausius-Clapeyron» es esta misma ecuación aplicada a la evaporación.)'], VE, '#f2fbf2'))
    return fig(352, ''.join(o))


D['T_vanthoff'] = T_vanthoff


def T_solidos():
    o = [numero(16, 24, 1, 'Equilibrios con sólidos: solo cuenta el gas (diap. 9)')]
    o.append(t(FW / 2, 54, 'CaCO₃ (s) ⇌ CaO (s) + CO₂ (g)      Kp = P(CO₂)', 15, 'bold', '#222'))
    for i, (tit, nsol, lect) in enumerate((('poco CaCO₃', 'CaCO₃ (poco)', 'P(CO₂) = Kp'), ('mucho CaCO₃', 'CaCO₃ (mucho)', 'P(CO₂) = Kp|(¡la misma!)'))):
        x = 60 + i * 330
        o.append(recipiente(x, 80, 200, 150, [([GR, RO, RO], 8)], 30 + i, solido=(nsol, '#ece6d7' if i == 0 else '#e0d6bd')))
        o.append(manometro(x + 240, 130, lect))
    o.append(caja(30, 268, 660, 70, ['La cantidad de sólido NO importa (mientras quede algo): no entra en la K.',
                                     'Lo que mueve el equilibrio: la presión del CO₂ (volumen, quitar/añadir CO₂) y la temperatura.',
                                     'Añadir N₂ o He a volumen fijo, o añadir/quitar sólido → no se mueve.'], VE, '#f2fbf2'))
    return fig(350, ''.join(o))


D['T_solidos'] = T_solidos


def T_pasos():
    o = [numero(16, 24, 1, 'El ejemplo de la diapositiva 18-19: N₂O₄ ⇌ 2 NO₂, en 0,372 L')]
    A, B = [AZ, AZ], [VE]
    frames = [('Inicio', [(A, 24)], ['0,0240 mol N₂O₄', 'Q = 0 < K → va a la derecha']),
              ('Reaccionando', [(A, 22), (B, 4)], ['se van rompiendo', 'cada N₂O₄ → 2 NO₂']),
              ('Equilibrio', [(A, 21), (B, 6)], ['0,0240 − x  y  2x', 'x = 3,00·10⁻³ mol'])]
    f, yb = pelicula(frames, [(A, 'N₂O₄'), (B, 'NO₂')], h=140, w=170, top=100, etiquetas=['− x | + 2x', 'K = [NO₂]²/[N₂O₄]'],
                     pie='cada molécula dibujada = 0,001 mol',
                     caja_final=['Quedan 0,0240 − 0,0030 = 0,0210 mol de N₂O₄'])
    o += f
    return fig(yb, ''.join(o))


D['T_pasos'] = T_pasos


def T_reparto():
    o = [numero(16, 24, 1, 'Reparto entre dos disolventes que no se mezclan (extracción)')]
    o.append(momento_t(20, 60, 1, 'Echo el orgánico'))
    o.append(embudo(110, 90, 20, 0, 'agua + I₂', 'CS₂', h_aq=80, h_org=40))
    o.append(momento_t(260, 60, 2, 'Agito'))
    o.append(f"<path d='M300 140 q15 -20 30 0 q15 20 30 0' fill='none' stroke='{MO}' stroke-width='2.2'/>")
    o.append(t(330, 175, '↕ el I₂ pasa', 11, 'bold', MO))
    o.append(t(330, 191, 'de una capa a otra', 11, 'bold', MO))
    o.append(momento_t(440, 60, 3, 'Reposo: equilibrio'))
    o.append(embudo(520, 90, 2, 18, 'agua', 'CS₂ + I₂', h_aq=80, h_org=40))
    o.append(caja(30, 310, 660, 64, ['K = [soluto] en el orgánico / [soluto] en el agua  (cada una con SU volumen)',
                                     'El soluto se conserva: x en una capa y (total − x) en la otra → una ecuación con una x.'], VE, '#f2fbf2'))
    o.append(t(FW / 2, 296, '⚠️ No está en las diapositivas del Tema 9: es del Seminario 4 y de los exámenes.', 10.5, 'bold', RO))
    return fig(386, ''.join(o))


D['T_reparto'] = T_reparto


# ======================================================================== PROBLEMAS
F_, N_, C_ = [AZ, GR, VE], [VE, '#ffffff'], [GR, RO]


def P1():
    FA, NH, CO = [AZ, AZ, AZ], [VE], [GR, RO]
    frames = [('Inicio (2,16 L, 400 K)', [(FA, 18)], ['0,186 mol HCONH₂', '[ ]₀ = 0,0861 M']),
              ('Se rompen x', [(FA, 9), (NH, 9), (CO, 9)], ['cada HCONH₂ → 1 NH₃ + 1 CO', 'Q < K → a la derecha']),
              ('Equilibrio', [(FA, 1), (NH, 17), (CO, 17)], ['x = 0,0846 M (se rompe el 98 %)', 'partículas totales = 0,0861 + x'])]
    o, yb = pelicula(frames, [(FA, 'HCONH₂'), (NH, 'NH₃'), (CO, 'CO')], h=170, w=200, top=60,
                     etiquetas=['', 'Kc = 4,84'], pie='cada molécula dibujada ≈ 0,0048 M',
                     caja_final=['Casi el doble de moléculas → casi el doble de presión:', 'P total = (0,0861 + x)·R·T = 5,60 atm'])
    return fig(yb, ''.join(o))


def P2():
    N2, O2, NO = [AZ, AZ], [RO, RO], [AZ, RO]
    frames = [('Aire: 79 N₂ / 21 O₂', [(N2, 40), (O2, 11)], ['de cada 100 moléculas', '79 N₂ y 21 O₂']),
              ('Caliento a 2500 K', [(N2, 39), (O2, 10), (NO, 2)], ['N₂ + O₂ → 2 NO', 'se gastan x de cada uno']),
              ('Equilibrio: 1,8 % NO', [(N2, 39), (O2, 10), (NO, 2)], ['2x = 1,8 → x = 0,9', '78,1 N₂ · 20,1 O₂ · 1,8 NO'])]
    o, yb = pelicula(frames, [(N2, 'N₂'), (O2, 'O₂'), (NO, 'NO')], h=150, w=170, top=60,
                     etiquetas=['🔥', ''], pie='dibujado con la mitad de moléculas (de cada 100, pinto 50)',
                     caja_final=['2 moles de gas a cada lado (Δn = 0): el total no cambia y Kp = Kc = (x_NO)²/(x_N₂·x_O₂)'])
    return fig(yb, ''.join(o))


def P3():
    C2, H2, CO, W = [GR, RO, RO], [AZ, AZ], [GR, RO], [AZ, RO, AZ]
    frames = [('Equilibrio 1', [(C2, 13), (H2, 7), (CO, 8), (W, 6)], ['0,400 · 0,220 · 0,240 · 0,190', 'Kc = 0,518']),
              ('Añado CO₂', [(C2, 17), (H2, 7), (CO, 8), (W, 6)], ['Q < K', 'sobra reactivo']),
              ('Equilibrio 2', [(C2, 17), (H2, 6), (CO, 9), (W, 7)], ['CO₂ = 0,500 (dato)', 'H₂ = 0,220 − x = ?'])]
    o, yb = pelicula(frames, [(C2, 'CO₂'), (H2, 'H₂'), (CO, 'CO'), (W, 'H₂O')], h=170, w=200, top=60,
                     etiquetas=['+ CO₂', 'reaccionan|x →'], pie='cada molécula ≈ 0,03 M',
                     caja_final=['Misma T → misma Kc. El CO₂ añadido empuja a la derecha: gasta x de H₂ y forma x de CO y de H₂O.'])
    return fig(yb, ''.join(o))


def P4():
    CB, B2, CO = [GR, NA, NA], [NA, NA], [GR, RO]
    frames = [('Inicio (1 L)', [(CB, 15)], ['0,750 mol COBr₂']),
              ('Equilibrio 1', [(CB, 6), (B2, 9), (CO, 9)], ['α = 57,1 %', 'Kc = 0,570']),
              ('Añado Br₂', [(CB, 6), (B2, 13), (CO, 9)], ['Q > K', '← vuelve COBr₂']),
              ('Equilibrio 2', [(CB, 8), (B2, 11), (CO, 8)], ['α = 50 %', 'Br₂ = Kc = 0,570'])]
    o, yb = pelicula(frames, [(CB, 'COBr₂'), (B2, 'Br₂'), (CO, 'CO')], h=170, w=152, top=60,
                     etiquetas=['', '+ Br₂', ''], pie='cada molécula ≈ 0,05 mol',
                     caja_final=['La Kc se calcula en el equilibrio 1 y se usa en el 2 (misma T).'])
    return fig(yb, ''.join(o))


def p_vapor(t1, lect1, nvap1, t2, lect2, nvap2, cuenta, clave, t3=None, lect3=None):
    o = []
    xs = [10, 245, 480] if t3 else [60, 420]
    datos = [(t1, lect1, nvap1), (t2, lect2, nvap2)] + ([(t3, lect3, 2)] if t3 else [])
    for i, (tt, lec, nv) in enumerate(datos):
        x = xs[i]
        o.append(momento_t(x, 30, i + 1, tt, 11.5))
        o.append(f"<rect x='{x}' y='50' width='150' height='170' rx='14' fill='#fbfdff' stroke='{GLASS}' stroke-width='2.2'/>")
        o.append(f"<rect x='{x+2}' y='150' width='146' height='68' rx='12' fill='#dbeefa'/>")
        o.append(f"<rect x='{x+57}' y='38' width='36' height='13' rx='3' fill='#8d6e63'/>")
        for k in range(18):
            o.append(bola(x + 14 + (k % 9) * 15, 168 + (k // 9) * 22, AZ, 5.5))
        rnd = random.Random(i + 3)
        for k in range(nv):
            o.append(bola(x + 14 + rnd.random() * 122, 64 + rnd.random() * 74, AZ, 4.6))
        o.append(f"<line x1='{x+150}' y1='90' x2='{x+170}' y2='90' stroke='{GLASS}' stroke-width='3'/>")
        o.append(manometro(x + 192, 90, lec))
        if i < len(datos) - 1:
            o.append(flechita(x + 152, 235, xs[i + 1] - 4, 235))
    o.append(caja(30, 260, 660, 20 + 17 * len(cuenta), cuenta, VE, '#f2fbf2'))
    yb = 280 + 17 * len(cuenta) + 14
    o.append(t(FW / 2, yb + 6, clave, 11, 'bold', MO))
    return fig(yb + 22, ''.join(o))


def P5():
    return p_vapor('100 °C', 'P = 1 atm', 14, '25 °C', 'P = ?', 3,
                   ['H₂O (l) ⇌ H₂O (g) · Kp = presión de vapor', 'van\'t Hoff de 100 °C a 25 °C → P = 0,0370 atm',
                    'y luego: ¿a qué T la Kp vale 0,020 atm? → hierve a ~14 °C'],
                   'el líquido no entra en la K: la Kp ES la presión del vapor',
                   '¿T?', 'fuera:|0,020 atm')


def P6():
    return p_vapor('25 °C', '120 mmHg', 5, '¿T?', '760 mmHg', 14,
                   ['EcoSolv (l) ⇌ EcoSolv (g) · Kp = presión de vapor', 'calentar sube la Kp (evaporar es endotérmico)',
                    'hierve cuando Kp = 1 atm → van\'t Hoff me da esa T'],
                   'hervir = la presión de vapor iguala a la de fuera')


def P7():
    NH, HC = [VE], [AZ, '#9fd36b']
    o = []
    for i, (tt, n, lec) in enumerate((('427 °C', 6, '4560 mmHg|= 6 atm'), ('459 °C', 11, '8360 mmHg|= 11 atm'))):
        x = 30 + i * 360
        o.append(momento_t(x, 30, i + 1, tt))
        o.append(recipiente(x, 50, 200, 170, [(NH, n), (HC, n)], 40 + i, solido=('NH₄Cl (s)', '#eeeeee')))
        o.append(f"<line x1='{x+200}' y1='110' x2='{x+226}' y2='110' stroke='{GLASS}' stroke-width='3'/>")
        o.append(manometro(x + 250, 110, lec))
    o.append(flechita(270, 200, 380, 200))
    o.append(t(325, 190, 'caliento', 10.5, 'bold', MO))
    o.append(leyenda_mol(30, 268, [(NH, 'NH₃'), (HC, 'HCl')]))
    o.append(caja(30, 284, 660, 70, ['NH₄Cl (s) ⇌ NH₃ (g) + HCl (g) · Kp = P(NH₃)·P(HCl) (el sólido no entra)',
                                     'Salen a la vez, 1 y 1: P(NH₃) = P(HCl) = P total / 2 → Kp = (P/2)²',
                                     'Dos K a dos T → van\'t Hoff → ΔH°'], VE, '#f2fbf2'))
    return fig(366, ''.join(o))


def P8():
    CC, CO, CL = [GR, RO, VE, VE], [GR, RO], [VE, VE]
    frames = [('Inicio', [(CC, 20)], ['COCl₂ puro']),
              ('99,8 °C', [(CC, 20)], ['Kp = 6,7·10⁻⁹', 'casi nada se rompe']),
              ('395 °C, P = 1 atm', [(CC, 16), (CO, 4), (CL, 4)], ['Kp = 4,44·10⁻²', 'α = 20,6 % (4 de cada 20)'])]
    o, yb = pelicula(frames, [(CC, 'COCl₂'), (CO, 'CO'), (CL, 'Cl₂')], h=170, w=200, top=60,
                     etiquetas=['', 'caliento'],
                     caja_final=['La K se multiplica por 6,6 millones al calentar → ΔH° > 0 y grande (van\'t Hoff)',
                                 'α a P = 1 atm: Kp = α²·P/(1 − α²)'])
    return fig(yb, ''.join(o))


def P9():
    I2, I = [MO, MO], [MO]
    frames = [('Inicio: I₂ a 1 atm', [(I2, 25)], ['moléculas de I₂']),
              ('Equilibrio, α = 2 %', [(I2, 24), (I, 2)], ['de cada 50 I₂ se rompe 1', '→ 2 átomos de I'])]
    o, yb = pelicula(frames, [(I2, 'I₂'), (I, 'I')], h=140, w=220, top=60, etiquetas=['¿a qué T?'],
                     caja_final=['1) Dos K a dos T → ΔH° · 2) α = 2 % → la Kp que hace falta · 3) van\'t Hoff → la T'])
    return fig(yb, ''.join(o))


def p_extr(pasos, caja_txt, h=330):
    o = []
    n = len(pasos)
    for i, (tt, naq, norg, eaq, eorg) in enumerate(pasos):
        x = [[FW / 2], [150, 480], [95, 335, 575]][n - 1][i]
        o.append(momento_t(x - 75, 30, i + 1, tt, 11))
        o.append(embudo(x, 64, naq, norg, eaq, eorg, h_aq=78, h_org=34))
    o.append(caja(30, h - 70, 660, 20 + 17 * len(caja_txt), caja_txt, VE, '#f2fbf2'))
    return fig(h + 17 * (len(caja_txt) - 2), ''.join(o))


def P10():
    return p_extr([('100 mL agua + 2,54 mg I₂', 20, 0, 'agua (100 mL)', 'CS₂ (10 mL)'), ('Agito y reposo', 1, 19, 'agua', 'CS₂ + I₂')],
                  ['K = [I₂]CS₂ / [I₂]agua = 420 · x mg al CS₂, 2,54 − x en el agua',
                   '(x/10) / ((2,54 − x)/100) = 420 → x = 2,48 mg'])


def P11():
    return p_extr([('2,000 mg I₂ en agua', 20, 0, 'agua', 'CCl₄'), ('1.ª extracción', 2, 18, 'agua', 'CCl₄'),
                   ('2.ª (CCl₄ nuevo)', 0, 2, 'agua', 'CCl₄')],
                  ['Cada extracción deja en el agua la misma FRACCIÓN: 1/(1 + 85·5/25) = 1/18',
                   '2,000 → 0,111 mg → 0,0062 mg (se saca la capa orgánica y se pone otra limpia)'])


def P12():
    return p_extr([('100 mL agua + 0,50 g I₂', 20, 0, 'agua (100 mL)', 'orgánico (30 mL)'), ('Agito y reposo', 1, 19, 'agua', 'orgánico + I₂')],
                  ['KD = [I₂]org / [I₂]aq = 1,0·10² · x g al orgánico',
                   '(x/30) / ((0,50 − x)/100) = 100 → x = 0,48 g'])


for k, f in (('P9-1', P1), ('P9-2', P2), ('P9-3', P3), ('P9-4', P4), ('P9-5', P5), ('P9-6', P6), ('P9-7', P7),
             ('P9-8', P8), ('P9-9', P9), ('P9-10', P10), ('P9-11', P11), ('P9-12', P12)):
    D[k] = f


# ======================================================================== TEORÍA POR TIPO («desde cero»)
A2, B1 = [AZ, AZ], [VE]   # N₂O₄ (dos bolas azules) · NO₂ (una verde)


def TA_pelicula():
    o = [t(FW / 2, 20, 'N₂O₄ ⇌ 2 NO₂ en 1 L: meto 10 mol de N₂O₄ y miro qué pasa (1 molécula dibujada = 1 mol)', 12, 'bold', MO)]
    frames = [('Inicio', [(A2, 10)], []), ('Reacciona', [(A2, 8), (B1, 4)], []), ('Equilibrio', [(A2, 7), (B1, 6)], [])]
    f, yb = pelicula(frames, [(A2, 'N₂O₄'), (B1, 'NO₂')], h=130, w=170, top=70, etiquetas=['cada N₂O₄|da 2 NO₂', 'hasta que|deja de cambiar'])
    o += f
    # tabla debajo, alineada con los fotogramas
    y0 = yb + 6
    filas = [('', ['N₂O₄', 'NO₂'], '#444'), ('Inicio', ['10', '0'], '#222'), ('Cambio', ['− x', '+ 2x'], RO), ('Equilibrio', ['10 − x = 7', '2x = 6'], VE)]
    for k, (nom, vals, col) in enumerate(filas):
        y = y0 + k * 22
        o.append(f"<rect x='60' y='{y-15}' width='600' height='22' fill='{'#f6effb' if k == 0 else ('#f2fbf2' if k == 3 else 'white')}' stroke='#ddd'/>")
        o.append(t(130, y, nom, 11.5, 'bold', MO))
        o.append(t(330, y, vals[0], 12, 'bold', col) + t(530, y, vals[1], 12, 'bold', col))
    y = y0 + 4 * 22 + 8
    o.append(caja(40, y, FW - 80, 60, ['La tabla es la película escrita: inicio + cambio = equilibrio',
                                       'aquí x = 3 (se rompieron 3 N₂O₄) → la K se calcula SOLO con la última fila'], MO))
    return fig(y + 72, ''.join(o))


def TA_K():
    o = [t(FW / 2, 22, 'La K es una «foto» del final: productos arriba, reactivos abajo, cada uno elevado a su número', 12.5, 'bold', MO)]
    o.append(recipiente(30, 50, 190, 140, [(A2, 7), (B1, 6)], 6))
    o.append(leyenda_mol(40, 212, [(A2, 'N₂O₄ = 7 M'), (B1, 'NO₂ = 6 M')]))
    o.append(flechita(235, 120, 290, 120))
    o.append(lineas(300, 70, ['N₂O₄ ⇌ 2 NO₂', '', 'Kc = [NO₂]² / [N₂O₄]', '    = 6² / 7 = 5,1'], 13, 'start', '#222', RO))
    o.append(lineas(300, 160, ['el 2 de «2 NO₂» → al cuadrado', 'los sólidos y el agua líquida: NO entran'], 11.5, 'start', '#444', '#444'))
    for k, (cond, txt, col) in enumerate((('K grande (≫ 1)', 'casi todo productos: «va casi hasta el final»', VE),
                                          ('K ≈ 1', 'de todo un poco', AZ),
                                          ('K pequeña (≪ 1)', 'casi todo reactivos: «casi no reacciona»', RO))):
        y = 250 + k * 26
        o.append(t(60, y, cond, 12, 'bold', col, 'start') + t(230, y, txt, 11.5, 'normal', '#222', 'start'))
    o.append(caja(40, 335, 640, 44, ['La K solo cambia si cambia la TEMPERATURA'], MO))
    return fig(392, ''.join(o))


def TA_parciales():
    o = [t(FW / 2, 22, 'Kp usa presiones: cada gas «empuja» según cuántas moléculas suyas hay', 12.5, 'bold', MO)]
    o.append(recipiente(40, 50, 210, 150, [([AZ, AZ], 7), ([RO, RO], 3)], 2))
    o.append(manometro(285, 90, '1 atm') + t(285, 140, 'P total', 10.5, 'bold', '#444'))
    o.append(leyenda_mol(40, 222, [([AZ, AZ], 'N₂ (7 de 10)'), ([RO, RO], 'O₂ (3 de 10)')]))
    o.append(lineas(340, 70, ['fracción molar:  x(N₂) = 7/10 = 0,7', 'presión parcial:  P(N₂) = 0,7 · 1 = 0,7 atm',
                              '                         P(O₂) = 0,3 · 1 = 0,3 atm', '', 'P_i = x_i · P total   (y la suma da la total)'.replace('P_i', 'P(i)').replace('x_i', 'x(i)')], 11.5, 'start', '#222', RO))
    o.append(caja(40, 245, 640, 60, ['Kc va con concentraciones (mol/L) · Kp va con presiones (atm)',
                                     'Kp = Kc·(R·T)^Δn   (Δn = moles de gas de productos − de reactivos)'], MO))
    return fig(318, ''.join(o))


def TB_columpio():
    o = [t(FW / 2, 20, 'A ⇌ B con K = 2 (en 1 L, 1 bolita = 1 mol): echo 6 mol más de A', 12.5, 'bold', MO)]
    A, B = [AZ], [RO]
    frames = [('Equilibrio 1', [(A, 4), (B, 8)], ['4 A · 8 B', 'Q = 8/4 = 2 = K ✓']),
              ('Justo al echar A', [(A, 10), (B, 8)], ['10 A · 8 B', 'Q = 8/10 = 0,8 < K']),
              ('Equilibrio 2', [(A, 6), (B, 12)], ['6 A · 12 B', 'Q = 12/6 = 2 = K ✓'])]
    f, yb = pelicula(frames, [(A, 'A'), (B, 'B')], h=130, w=170, top=70, etiquetas=['+ 6 A', 'pasan x = 4|de A a B'])
    o += f
    o.append(caja(40, yb, FW - 80, 78, ['Le Châtelier: echo reactivo → el equilibrio lo gasta → va a la DERECHA',
                                        'La K es la MISMA antes y después (no he cambiado la temperatura)',
                                        'cuenta: (8 + x)/(10 − x) = 2 → x = 4 · el A añadido no se gasta entero (6 > 4)'], MO))
    return fig(yb + 90, ''.join(o))


def TC_vapor():
    o = [t(FW / 2, 20, 'La presión de vapor ES una K: H₂O (l) ⇌ H₂O (g) → Kp = P(vapor)', 12.5, 'bold', MO)]
    W = [AZ]
    for k, (tt, n, lect, nota) in enumerate((('25 °C', 3, '0,031 atm', 'pocas se escapan'), ('60 °C', 9, '0,20 atm', 'más se escapan'),
                                               ('100 °C', 22, '1 atm', '¡llega a la de fuera: hierve!'))):
        x = 15 + k * 235
        o.append(momento_t(x, 50, k + 1, tt))
        o.append(f"<rect x='{x}' y='70' width='170' height='170' rx='12' fill='#fbfdff' stroke='{GLASS}' stroke-width='2.2'/>")
        o.append(f"<rect x='{x+3}' y='190' width='164' height='47' rx='9' fill='#cfe3f7'/>")
        rnd = random.Random(k + 1)
        for j in range(n):
            o.append(bola(x + 15 + rnd.random() * 140, 82 + rnd.random() * 98, AZ, 4.5))
        o.append(manometro(x + 196, 100, lect))
        o.append(t(x + 85, 262, nota, 10.5, 'bold', MO))
    o.append(caja(40, 285, 640, 78, ['Al calentar se escapan más → la K (= P vapor) SUBE: evaporar es endotérmico (ΔH > 0)',
                                     'Un líquido HIERVE cuando su P vapor = P de fuera',
                                     'el líquido no entra en la K: solo el vapor'], MO))
    return fig(376, ''.join(o))


def TC_receta():
    o = [t(FW / 2, 22, 'Van\'t Hoff une DOS momentos del mismo equilibrio a dos temperaturas', 12.5, 'bold', MO)]
    for k, (tt, kk, col) in enumerate((('Temperatura 1: T₁', 'su constante: K₁', AZ), ('Temperatura 2: T₂', 'su constante: K₂', RO))):
        x = 60 + k * 400
        o.append(f"<rect x='{x}' y='50' width='200' height='80' rx='12' fill='white' stroke='{col}' stroke-width='2.5'/>")
        o.append(t(x + 100, 82, tt, 13, 'bold', col) + t(x + 100, 108, kk, 13, 'bold', col))
    o.append(f"<path d='M265 90 Q360 40 455 90' fill='none' stroke='{MO}' stroke-width='3' marker-end='url(#pta)'/>")
    o.append(t(360, 62, 'el puente: ΔH°', 13, 'bold', MO))
    o.append(t(360, 160, 'ln (K₁/K₂) = (ΔH°/R)·(1/T₂ − 1/T₁)', 15, 'bold', '#222'))
    o.append(t(360, 190, '5 números: K₁, T₁, K₂, T₂ y ΔH° → te dan 4 y sacas el que falta', 12, 'bold', RO))
    for k, (cond, txt, col) in enumerate((('ΔH° > 0 (endotérmica)', 'al calentar, K SUBE', RO), ('ΔH° < 0 (exotérmica)', 'al calentar, K BAJA', AZ))):
        y = 225 + k * 24
        o.append(t(150, y, cond, 12, 'bold', col, 'start') + t(380, y, txt, 12, 'bold', '#222', 'start'))
    o.append(caja(40, 278, 640, 44, ['T en KELVIN · ΔH° en J/mol (R = 8,314) · las dos K en las mismas unidades'], MO))
    return fig(335, ''.join(o))


def TD_extraccion():
    o = [t(FW / 2, 20, 'I₂ en agua + orgánico (mismo volumen), K_D = 4: de cada 5 moléculas, 4 al orgánico'.replace('K_D', 'K(D)'), 12.5, 'bold', MO)]
    for k, (tt, aq, org, nota) in enumerate((('Al principio', 10, 0, '10 en el agua'), ('1.ª extracción', 2, 8, '8 al orgánico, quedan 2'),
                                              ('2.ª (orgánico limpio)', 0, 2, 'de los 2: 1,6 al orgánico, quedan 0,4'))):
        x = 110 + k * 240
        o.append(momento_t(x - 95, 52, k + 1, tt))
        o.append(embudo(x, 90, aq, org, 'agua', 'orgánico', h_aq=60, h_org=50, seed=k + 3))
        o.append(t(x, 300, nota, 11, 'bold', MO))
    o.append(caja(40, 318, 640, 60, ['K(D) = [I₂] orgánico / [I₂] agua = (8/V) / (2/V) = 4',
                                     'el I₂ no desaparece: lo que pasa a una capa sale de la otra'], MO))
    return fig(390, ''.join(o))


for _k, _f in (('TA_pelicula', TA_pelicula), ('TA_K', TA_K), ('TA_parciales', TA_parciales), ('TB_columpio', TB_columpio),
               ('TC_vapor', TC_vapor), ('TC_receta', TC_receta), ('TD_extraccion', TD_extraccion)):
    D[_k] = _f


# ======================================================================== PREGUNTAS DE TEORÍA (Q9_*)
def _graf(x0, y0, w, h, titulo, curvas, kp_txt, ok):
    """curvas = [(nombre, color, p0, pf)] · acercamiento exponencial; eje P de 0 a 2,2 atm"""
    o = [t(x0 + w / 2, y0 - h - 22, titulo, 11.5, 'bold', VE if ok else RO)]
    o.append(ejes(x0, y0, w, h, 'tiempo', 'P (atm)'))
    sy = h / 2.3
    for v in (1, 2):
        o.append(f"<line x1='{x0-4}' y1='{y0-v*sy:.1f}' x2='{x0}' y2='{y0-v*sy:.1f}' stroke='#444'/>" + t(x0 - 8, y0 - v * sy + 4, str(v), 10, 'normal', '#444', 'end'))
    for nom, col, p0, pf in curvas:
        pts = []
        for i in range(41):
            s = i / 40
            p = pf + (p0 - pf) * math.exp(-6 * s)
            pts.append(f"{x0 + 4 + s * (w - 30):.1f},{y0 - p * sy:.1f}")
        o.append(f"<polyline points='{' '.join(pts)}' fill='none' stroke='{col}' stroke-width='2.6'/>")
        dy = 14 if (nom == 'SO₂' and abs(pf - 1) < .01) else -6
        o.append(t(x0 + w - 22, y0 - pf * sy + dy, f'{nom} {pf:.2f}'.replace('.', ','), 10, 'bold', col, 'start'))
    o.append(t(x0 + w / 2, y0 + 36, kp_txt, 11, 'bold', VE if ok else RO))
    return ''.join(o)


def Q9_grafico():
    o = [t(FW / 2, 20, 'T9-1.1 · 2 SO₂ + O₂ ⇌ 2 SO₃ (Kp = 4,5): la tabla del Tipo A, dibujada', 12.5, 'bold', MO)]
    o.append(_graf(60, 250, 260, 180, 'Gráfico 1: SÍ ✓', [('SO₂', AZ, 2, .84), ('O₂', RO, 1, .42), ('SO₃', VE, 0, 1.16)],
                   '1,16² / (0,84²·0,42) = 4,5 ✓', True))
    o.append(_graf(420, 250, 260, 180, 'Gráfico 3: NO ✗', [('SO₂', AZ, 2, 1), ('O₂', RO, 2, 1.5), ('SO₃', VE, 0, 1)],
                   '1² / (1²·1,5) = 0,67 ≠ 4,5 ✗', False))
    o.append(caja(40, 305, 640, 62, ['① ¿Cambian como dice la reacción? SO₂ baja 2y · O₂ baja y · SO₃ sube 2y (fila del CAMBIO)',
                                     '② ¿Se cumple la K donde se aplanan? (fila del EQUILIBRIO) · inicio 2 y 1 atm → y = 0,58'], MO))
    return fig(380, ''.join(o))


def Q9_volumen():
    """P9-4 (Kc = 0,570, 454 K): aprieto, meto He a V fijo, aflojo (o globo)"""
    CB, B2, CO = [GR, NA, NA], [NA, NA], [GR, RO]
    o = [t(FW / 2, 20, 'El equilibrio del P9-4 (COBr₂ ⇌ Br₂ + CO, Kc = 0,570): ¿qué pasa si toco el VOLUMEN?', 12.5, 'bold', MO)]
    paneles = [('Equilibrio (1 L)', 1.0, [(CB, 3), (B2, 4), (CO, 4)], ['α = 57 %', 'Br₂ 0,428 · COBr₂ 0,322']),
               ('Aprieto a 0,5 L', .62, [(CB, 4), (B2, 3), (CO, 3)], ['← α = 45 %', 'Br₂ 0,341 · COBr₂ 0,409']),
               ('Meto He (1 L, rígido)', 1.0, [(CB, 3), (B2, 4), (CO, 4), ([GR], 7)], ['NO se mueve', 'α = 57 %']),
               ('Aflojo a 2 L (o globo)', 1.35, [(CB, 2), (B2, 5), (CO, 5)], ['→ α = 69 %', 'Br₂ 0,516 · COBr₂ 0,234'])]
    x = 12
    for i, (tit, esc, mols, pies) in enumerate(paneles):
        w, h = 130 * esc ** .5 + 20, 125 * esc ** .5
        y = 232 - h
        o.append(momento_t(x, 48, i + 1, tit, 11))
        o.append(recipiente(x, y, w, h, mols, 60 + i))
        for q, l in enumerate(pies):
            o.append(t(x + w / 2, 252 + q * 15, l, 10.5, 'bold' if q == 0 else 'normal', MO if q == 0 else '#222'))
        x += w + 34 if i < 3 else 0
    o.append(leyenda_mol(20, 300, [(CB, 'COBr₂'), (B2, 'Br₂'), (CO, 'CO'), ([GR], 'He (inerte)')]) + t(560, 300, 'cada molécula ≈ 0,1 mol', 10.5, 'normal', '#444'))
    o.append(caja(30, 316, 660, 80, ['1 mol de gas a la izquierda, 2 a la derecha · Kc = n(Br₂)·n(CO) / (n(COBr₂)·V)',
                                     'Aprieto (V baja) → Q sube por encima de K → ← hacia MENOS moles de gas',
                                     'Aflojo o globo (V sube) → Q baja → → hacia MÁS moles de gas · He a V fijo: Q no cambia'], VE, '#f2fbf2'))
    return fig(408, ''.join(o))


def Q9_valvula():
    C2 = [GR, RO, RO]
    o = [t(FW / 2, 20, 'CaCO₃ (s) ⇌ CaO (s) + CO₂ (g) · Kp = P(CO₂): quitar un producto (T9-5.11 y T9-5.7 iv)', 12.5, 'bold', MO)]
    frames = [('Equilibrio', 8, 'CaCO₃ (s)', '#e8e2d0', ['P(CO₂) = Kp']),
              ('Abro unos segundos', 3, 'CaCO₃ (s)', '#e8e2d0', ['se escapa CO₂: P(CO₂) < Kp', 'Q < K → derecha']),
              ('Cierro: nuevo equilibrio', 8, 'menos CaCO₃', '#f1eee6', ['P(CO₂) = Kp otra vez', 'más CaO, menos CaCO₃'])]
    for i, (tit, n, sol, col, pies) in enumerate(frames):
        x = 20 + i * 240
        o.append(momento_t(x, 48, i + 1, tit, 11.5))
        o.append(recipiente(x, 70, 170, 150, [(C2, n)], 70 + i, solido=(sol, col)))
        for q, l in enumerate(pies):
            o.append(t(x + 85, 242 + q * 15, l, 10.5, 'bold' if q == 0 else 'normal', MO if q == 0 else '#222'))
        if i < 2:
            o.append(flechita(x + 178, 145, x + 232, 145))
    o.append(caja(30, 285, 660, 62, ['Si la dejo ABIERTA (T9-5.7 iv), el CO₂ se va siempre: nunca llega a Q = K → se descompone TODO.',
                                     'Añadir o quitar CaO o CaCO₃ (sólidos) → no se mueve: no están en la K.'], VE, '#f2fbf2'))
    return fig(360, ''.join(o))


def Q9_cobalto():
    o = [t(FW / 2, 20, 'T9-5.10 · [Co(H₂O)₆]²⁺ (rosa) + 4 Cl⁻ ⇌ CoCl₄²⁻ (azul) + 6 H₂O · ΔH° > 0', 12.5, 'bold', MO)]
    tubos = [('Al principio', '#8e2a4f', 'burdeos', 'mitad y mitad'), ('(i) Caliento', '#2f5fc0', 'AZUL', 'gasta calor →'),
             ('(ii) + NaCl', '#2f5fc0', 'AZUL', 'más Cl⁻ → lo gasta →'), ('(iii) + AgNO₃', '#e58fb4', 'ROSA', '← le roban el Cl⁻')]
    for i, (tit, col, nom, nota) in enumerate(tubos):
        x = 60 + i * 170
        o.append(t(x + 25, 50, tit, 11.5, 'bold', MO))
        o.append(f"<path d='M{x} 65 V185 A25 25 0 0 0 {x+50} 185 V65' fill='none' stroke='{GLASS}' stroke-width='2.4'/>")
        o.append(f"<path d='M{x+2} 100 V185 A23 23 0 0 0 {x+48} 185 V100 Z' fill='{col}' opacity='.9'/>")
        if i == 3:
            for k in range(7):
                o.append(bola(x + 10 + (k * 13) % 32, 198 - (k % 3) * 5, 'white', 3.4))
            o.append(t(x + 25, 245, 'precipitado blanco: AgCl', 9.5, 'normal', '#444'))
        o.append(t(x + 25, 228, nom, 12, 'bold', col))
        o.append(t(x + 25, 262, nota, 10, 'bold', '#444'))
    o.append(caja(30, 280, 660, 46, ['El COLOR te dice hacia dónde va: azul = derecha · rosa = izquierda'], MO))
    return fig(338, ''.join(o))


for _k, _f in (('Q9_grafico', Q9_grafico), ('Q9_volumen', Q9_volumen), ('Q9_valvula', Q9_valvula), ('Q9_cobalto', Q9_cobalto)):
    D[_k] = _f


# ======================================================================== CAPÍTULO 0 · DESDE CERO
def _sala(x, y, w, h, n, col, nombre, seed):
    o = [f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='10' fill='#fbfdff' stroke='{GLASS}' stroke-width='2'/>",
         t(x + w / 2, y - 8, nombre, 12, 'bold', col)]
    rnd = random.Random(seed)
    cols, rows = int((w - 12) // 13), int((h - 12) // 13)
    cells = [(i, j) for j in range(rows) for i in range(cols)]
    rnd.shuffle(cells)
    for (i, j) in cells[:n]:
        o.append(bola(x + 12 + i * 13, y + 12 + j * 13, col, 4.6))
    return ''.join(o)


def Z_particulas():
    o = [numero(16, 24, 1, 'Lo mínimo: átomos, moléculas y qué es una reacción')]
    H, Ox, N = '#dddddd', RO, AZ
    # átomos
    o.append(t(110, 62, 'ÁTOMOS: las «piezas»', 12, 'bold', MO))
    for k, (c, s) in enumerate(((H, 'H'), (Ox, 'O'), (N, 'N'))):
        o.append(bola(60 + k * 50, 92, c, 11) + t(60 + k * 50, 96, s, 10, 'bold', '#222'))
    o.append(t(110, 126, 'cada tipo, una letra', 10.5, 'normal', '#333'))
    # moléculas
    o.append(t(360, 62, 'MOLÉCULAS: piezas pegadas', 12, 'bold', MO))
    o.append(glifo(290, 92, [H, H], 8) + t(290, 120, 'H₂', 11, 'bold', '#222'))
    o.append(glifo(360, 92, [Ox, Ox], 8) + t(360, 120, 'O₂', 11, 'bold', '#222'))
    o.append(glifo(430, 92, [H, Ox, H], 8) + t(430, 120, 'H₂O', 11, 'bold', '#222'))
    o.append(t(360, 140, 'el numerito pequeño = cuántos átomos de cada', 10.5, 'normal', '#333'))
    # reacción
    o.append(t(FW / 2, 178, 'REACCIÓN: las piezas se despegan y se vuelven a pegar de otra forma', 12, 'bold', MO))
    y = 215
    o.append(glifo(80, y, [H, H], 8) + glifo(140, y, [H, H], 8) + glifo(220, y, [Ox, Ox], 8))
    o.append(t(110, y + 4, '', 10) + t(180, y + 5, '+', 16, 'bold', '#222'))
    o.append(flechita(270, y, 360, y))
    o.append(glifo(420, y, [H, Ox, H], 8) + glifo(500, y, [H, Ox, H], 8))
    o.append(t(110, y + 34, '2 H₂', 13, 'bold', '#222') + t(220, y + 34, 'O₂', 13, 'bold', '#222') + t(460, y + 34, '2 H₂O', 13, 'bold', '#222'))
    o.append(t(FW / 2, y + 62, '2 H₂ + O₂ → 2 H₂O', 15, 'bold', MO))
    o.append(caja(30, y + 80, 660, 62, ['El número GRANDE de delante (el 2 de «2 H₂») = cuántas moléculas de cada.',
                                        'Se lee: «2 moléculas de H₂ y 1 de O₂ se convierten en 2 de H₂O». No se pierde ninguna pieza.'], MO))
    return fig(y + 154, ''.join(o))


D['Z_particulas'] = Z_particulas


def Z_mol():
    o = [numero(16, 24, 1, 'Mol y concentración: contar cosas diminutas')]
    o.append(caja(30, 50, 310, 120, ['MOL = un «paquete» de moléculas', 'como una docena = 12 huevos,', '1 mol = 6,02·10²³ moléculas.', 'Se usa porque son tan pequeñas', 'que hay que contarlas a paquetes.'], AZ, '#eef3fb'))
    o.append(caja(380, 50, 310, 120, ['CONCENTRACIÓN = cuánto hay en cada litro', 'c = mol / litros  (se escribe M ó mol/L)', '[NO₂] = concentración del NO₂', 'Ej.: 2 mol en 4 L → 0,5 M', '(como cucharadas de azúcar por vaso)'], VE, '#f2fbf2'))
    for k, (n, V) in enumerate(((4, 1), (4, 2))):
        x = 130 + k * 330
        o.append(f"<rect x='{x-60}' y='200' width='{80*V}' height='90' rx='8' fill='#fbfdff' stroke='{GLASS}' stroke-width='2'/>")
        for i in range(n * 3):
            o.append(bola(x - 48 + (i % (4 * V)) * 18, 215 + (i // (4 * V)) * 20, AZ, 5))
        o.append(t(x - 60 + 40 * V, 310, f'{n} mol en {V} L → {n/V:g} M'.replace('.', ','), 12, 'bold', MO))
    o.append(t(FW / 2, 340, 'Mismas moléculas en el doble de volumen → la mitad de concentración (más separadas).', 11.5, 'bold', '#333'))
    return fig(352, ''.join(o))


D['Z_mol'] = Z_mol


def Z_gas():
    o = [numero(16, 24, 1, 'Un gas y su presión: moléculas que chocan contra las paredes')]
    x, y = 40, 60
    o.append(f"<rect x='{x}' y='{y}' width='220' height='160' rx='12' fill='#fbfdff' stroke='{GLASS}' stroke-width='2.2'/>")
    rnd = random.Random(4)
    for k in range(14):
        px, py = x + 20 + rnd.random() * 180, y + 20 + rnd.random() * 120
        c = AZ if k < 9 else RO
        o.append(bola(px, py, c, 6))
        o.append(flechita(px, py, px + rnd.choice((-1, 1)) * 18, py + rnd.choice((-1, 1)) * 14, '#888', 1.2))
    o.append(t(x + 110, y + 184, '9 azules + 5 rojas = 14 moléculas', 11, 'bold', '#333'))
    o.append(caja(300, 60, 390, 160, ['PRESIÓN = la fuerza de los choques contra las paredes', 'Más moléculas (o más calor) → más choques → más presión.',
                                      'Presión PARCIAL de un gas = lo que empuja ese gas solo.', 'Azul: 9/14 de los choques → P(azul) = 9/14 · P total',
                                      'Rojo: 5/14 → P(rojo) = 5/14 · P total', 'P total = P(azul) + P(rojo)', 'Se mide en atm (1 atm = la presión del aire)'], MO))
    return fig(262, ''.join(o))


D['Z_gas'] = Z_gas


def Z_salas():
    o = [numero(16, 24, 1, 'El equilibrio con personas: dos salas y una puerta')]
    o.append(_sala(60, 70, 190, 120, 34, AZ, 'Sala A (reactivo)', 1))
    o.append(_sala(470, 70, 190, 120, 66, RO, 'Sala B (producto)', 2))
    o.append(flechita(275, 110, 445, 110, AZ, 3))
    o.append(flechita(445, 150, 275, 150, RO, 3))
    o.append(t(360, 98, 'cada minuto pasa el 30 % de A', 11, 'bold', AZ))
    o.append(t(360, 172, 'cada minuto vuelve el 10 % de B', 11, 'bold', RO))
    o.append(t(360, 132, 'A ⇌ B', 16, 'bold', MO))
    filas = [(0, 100, 0, 30, 0), (1, 70, 30, 21, 3), (2, 52, 48, 15.6, 4.8), (3, 41.2, 58.8, 12.4, 5.9), (5, 30.8, 69.2, 9.2, 6.9), (10, 25.5, 74.5, 7.6, 7.4), ('∞', 25, 75, 7.5, 7.5)]
    y0 = 225
    heads = ['minuto', 'en A', 'en B', 'pasan A→B', 'vuelven B→A', 'B / A']
    xs = [80, 180, 270, 380, 500, 620]
    for xx, h in zip(xs, heads):
        o.append(t(xx, y0, h, 11.5, 'bold', MO))
    for i, (m, a, b, p, v) in enumerate(filas):
        yy = y0 + 22 + i * 20
        fin = m == '∞'
        col = VE if fin else '#222'
        for xx, val in zip(xs, [m, a, b, p, v, (b / a if a else '—')]):
            s = val if isinstance(val, str) else (f'{val:.2f}' if xx == 620 else f'{val:g}')
            o.append(t(xx, yy, s.replace('.', ','), 11.5, 'bold' if fin else 'normal', col))
    o.append(caja(30, y0 + 175, 660, 66, ['Al final pasan 7,5 por minuto en cada sentido: la gente se sigue moviendo, pero las salas ya no cambian.',
                                         'ESO es el equilibrio (dinámico). Y el cociente B/A se queda en 3: ESO es la K.'], VE, '#f2fbf2'))
    return fig(y0 + 252, ''.join(o))


D['Z_salas'] = Z_salas


def Z_grafica():
    o = [numero(16, 24, 1, 'Empiece como empiece, acaba en el mismo cociente B/A = 3 (la K)')]
    def serie(A, B, n=14):
        r = [(A, B)]
        for _ in range(n):
            a, b = .3 * A, .1 * B
            A, B = A - a + b, B + a - b
            r.append((A, B))
        return r
    for k, (A0, B0, tit) in enumerate(((100, 0, 'Empiezo con 100 en A y 0 en B'), (10, 90, 'Empiezo con 10 en A y 90 en B'))):
        x0, y0, w, h = 60 + k * 340, 230, 270, 160
        o.append(ejes(x0, y0, w, h, 'minutos', 'personas'))
        o.append(t(x0 + w / 2, 48, tit, 12, 'bold', '#333'))
        s = serie(A0, B0)
        for idx, col, nom in ((0, AZ, 'A'), (1, RO, 'B')):
            pts = ' '.join(f"{x0 + i * w / 14:.1f},{y0 - v[idx] / 100 * h:.1f}" for i, v in enumerate(s))
            o.append(f"<polyline points='{pts}' fill='none' stroke='{col}' stroke-width='2.6'/>")
            o.append(t(x0 + w + 4, y0 - s[-1][idx] / 100 * h + 4, f'{nom}: {s[-1][idx]:.0f}', 11, 'bold', col, 'start'))
    o.append(caja(30, 262, 660, 54, ['K = B/A = 75/25 = 3 en los dos casos: la K NO depende de cómo empiezas.', 'Depende solo de las «puertas» (en química: de la temperatura).'], MO))
    return fig(328, ''.join(o))


D['Z_grafica'] = Z_grafica


def Z_perturbo():
    o = [numero(16, 24, 1, 'Le Châtelier con personas: meto 40 más en la sala A')]
    fr = [('1 · Equilibrio', 25, 75, 'B/A = 75/25 = 3 = K'), ('2 · Justo al meter 40', 65, 75, 'B/A = 75/65 = 1,15 < 3'), ('3 · Nuevo equilibrio', 35, 105, 'B/A = 105/35 = 3 = K')]
    for k, (tit, a, b, pie) in enumerate(fr):
        x = 20 + k * 235
        o.append(t(x + 105, 46, tit, 12, 'bold', MO))
        o.append(_sala(x, 80, 100, 100, a, AZ, f'A: {a}', 10 + k))
        o.append(_sala(x + 110, 80, 100, 100, b, RO, f'B: {b}', 20 + k))
        o.append(t(x + 105, 202, pie, 11.5, 'bold', VE if k != 1 else RO))
        if k < 2:
            o.append(flechita(x + 214, 130, x + 232, 130))
    o.append(caja(30, 220, 660, 82, ['2: ahora la sala A está «abarrotada»: el 30 % de 65 son 19,5 que se van, y solo vuelven 7,5.',
                                     '→ la gente pasa hacia B hasta que el cociente vuelve a ser 3 (mismas puertas = misma K).',
                                     'De los 40 que metí, 30 han pasado a B y 10 se han quedado en A: «compensa EN PARTE».'], VE, '#f2fbf2'))
    return fig(314, ''.join(o))


D['Z_perturbo'] = Z_perturbo


def Z_reglas():
    o = [numero(16, 24, 1, 'Las tres reglas de la K, con números (N₂O₄ ⇌ 2 NO₂: 7 M de N₂O₄ y 6 M de NO₂)')]
    cajas = [('Normal', 'N₂O₄ ⇌ 2 NO₂', 'K = 6² / 7', '= 36 / 7 = 5,14', AZ),
             ('Le doy la VUELTA', '2 NO₂ ⇌ N₂O₄', "K' = 7 / 6²", '= 7 / 36 = 0,194 = 1/5,14', RO),
             ('DOBLO los números', '2 N₂O₄ ⇌ 4 NO₂', "K'' = 6⁴ / 7²", '= 1296 / 49 = 26,4 = 5,14²', VE)]
    for k, (tit, r, f, v, c) in enumerate(cajas):
        x = 20 + k * 233
        o.append(f"<rect x='{x}' y='50' width='220' height='130' rx='10' fill='white' stroke='{c}' stroke-width='2'/>")
        o.append(t(x + 110, 72, tit, 12.5, 'bold', c))
        o.append(t(x + 110, 100, r, 13, 'bold', '#222'))
        o.append(t(x + 110, 132, f, 13, 'bold', '#222'))
        o.append(t(x + 110, 158, v, 11.5, 'normal', '#222'))
    o.append(caja(30, 196, 660, 64, ['Es la MISMA mezcla (7 y 6): solo cambia cómo escribo la reacción.',
                                     'Dar la vuelta = poner la fracción del revés (arriba ↔ abajo). Doblar = cada exponente ×2 = todo al cuadrado.'], MO))
    o.append(t(FW / 2, 290, 'SUMAR dos reacciones (con las salas: A ⇌ B y luego B ⇌ C)', 12.5, 'bold', MO))
    o.append(t(130, 318, 'A ⇌ B:  K₁ = B/A', 13, 'bold', AZ) + t(330, 318, 'B ⇌ C:  K₂ = C/B', 13, 'bold', RO) + t(560, 318, 'A ⇌ C:  K = C/A = K₁·K₂', 13, 'bold', VE))
    o.append(t(FW / 2, 342, 'Ej.: B/A = 3 y C/B = 2 → C/A = 6 = 3·2. Sumar reacciones = MULTIPLICAR sus K (la B se tacha).', 11.5, 'normal', '#333'))
    return fig(356, ''.join(o))


D['Z_reglas'] = Z_reglas


def Z_log():
    o = [numero(16, 24, 1, 'Potencias de 10 y logaritmos: contar ceros')]
    vals = [('1000', '10³', '3'), ('100', '10²', '2'), ('10', '10¹', '1'), ('1', '10⁰', '0'), ('0,1', '10⁻¹', '−1'), ('0,01', '10⁻²', '−2'), ('0,001', '10⁻³', '−3')]
    o.append(t(110, 60, 'número', 12, 'bold', MO) + t(300, 60, 'escrito como potencia', 12, 'bold', MO) + t(520, 60, 'log (tecla «log»)', 12, 'bold', MO))
    for i, (a, b, c) in enumerate(vals):
        y = 86 + i * 22
        o.append(t(110, y, a, 12.5, 'normal', '#222') + t(300, y, b, 13, 'bold', AZ) + t(520, y, c, 13, 'bold', RO))
    o.append(caja(30, 250, 660, 82, ['El log de una potencia de 10 es su exponente: «cuántos ceros» (negativo si es decimal).',
                                     'Para números no redondos, la calculadora: log(0,0025) = −2,6 (entre −2 y −3).',
                                     'Al revés: 10^(−2,6) = 0,0025. El «ln» es igual, pero con el número e = 2,718 en vez de 10.'], MO))
    return fig(344, ''.join(o))


D['Z_log'] = Z_log
