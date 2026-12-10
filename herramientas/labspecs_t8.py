"""Dibujos del Tema 8 (Disoluciones): teoría (T*) y un dibujo de laboratorio por problema (P8-*).

Mismo estilo que el Tema 7 y los seminarios (lab2.py). Uso: build_t8_planteamientos.py los escribe en img/t8_*.svg
"""
import math
from lab2 import *
from labspecs_sem4 import termometro

D = {}
FW = 720
AZ, RO, VE, MO = '#2f6fb3', '#c0392b', '#0a7a3a', '#7209b9'


def fig(h, c):
    return svg(FW, h, c)


def t(x, y, s, size=11.5, w='normal', c='#222', a='middle'):
    return texto(x, y, s, size, w, c, a)


def lineas(x, y, ls, size=11.5, a='start', c='#222', first=MO):
    return ''.join(texto(x, y + i * (size + 4), l, size, 'bold' if i == 0 else 'normal', first if i == 0 else c, a) for i, l in enumerate(ls))


def bola(x, y, c, r=6):
    return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{c}' stroke='#333' stroke-width='.6'/>"


def ejes(x0, y0, w, h, xl, yl):
    return (f"<line x1='{x0}' y1='{y0}' x2='{x0+w}' y2='{y0}' stroke='#444' stroke-width='1.5' marker-end='url(#pta)'/>"
            f"<line x1='{x0}' y1='{y0}' x2='{x0}' y2='{y0-h}' stroke='#444' stroke-width='1.5' marker-end='url(#pta)'/>"
            + t(x0 + w, y0 + 18, xl, 10.5, 'bold', '#444', 'end') + t(x0 + 6, y0 - h - 4, yl, 10.5, 'bold', '#444', 'start'))


def matraz_cerrado(x, y, liqA, liqB, vapA, vapB, etiqueta=None, lectura=None):
    """Matraz cerrado: líquido con bolas A (azul) y B (rojo); vapor encima con su proporción."""
    o = [f"<rect x='{x-70}' y='{y-150}' width='140' height='150' rx='16' fill='#fbfdff' stroke='{GLASS}' stroke-width='2'/>",
         f"<rect x='{x-68}' y='{y-62}' width='136' height='60' rx='12' fill='#e3f0fb'/>",
         f"<rect x='{x-20}' y='{y-166}' width='40' height='18' rx='3' fill='#8d6e63'/>"]
    import random
    rnd = random.Random(7)
    for i in range(liqA + liqB):
        o.append(bola(x - 58 + (i % 9) * 14.5, y - 50 + (i // 9) * 14, AZ if i < liqA else RO))
    for i in range(vapA + vapB):
        o.append(bola(x - 55 + rnd.random() * 110, y - 140 + rnd.random() * 65, AZ if i < vapA else RO, 4.5))
    if lectura:
        o.append(f"<line x1='{x+70}' y1='{y-110}' x2='{x+100}' y2='{y-110}' stroke='{GLASS}' stroke-width='3'/>")
        o.append(f"<circle cx='{x+122}' cy='{y-110}' r='22' fill='white' stroke='{GLASS}' stroke-width='2'/>")
        o.append(f"<line x1='{x+122}' y1='{y-110}' x2='{x+132}' y2='{y-124}' stroke='{RO}' stroke-width='2'/>")
        o.append(t(x + 122, y - 76, lectura, 11, 'bold', '#222'))
    if etiqueta:
        o.append(rotulo(x, y + 18, etiqueta, 10.5))
    return ''.join(o)


def tubo_u(x0, yb, izq='agua', der='disolución'):
    o = [f"<path d='M{x0} 90 V{yb} Q{x0} {yb+30} {x0+30} {yb+30} H{x0+110} Q{x0+140} {yb+30} {x0+140} {yb} V90' fill='none' stroke='{GLASS}' stroke-width='2'/>",
         f"<path d='M{x0+26} 90 V{yb} Q{x0+26} {yb+4} {x0+30} {yb+4} H{x0+110} Q{x0+114} {yb+4} {x0+114} {yb} V90' fill='none' stroke='{GLASS}' stroke-width='2'/>",
         f"<rect x='{x0+2}' y='150' width='22' height='{yb-150}' fill='#e8f4fb'/>",
         f"<rect x='{x0+116}' y='115' width='22' height='{yb-115}' fill='#cfe3f7'/>",
         f"<path d='M{x0+2} {yb} Q{x0+2} {yb+26} {x0+30} {yb+26} H{x0+110} Q{x0+138} {yb+26} {x0+138} {yb} H{x0+116} Q{x0+116} {yb+4} {x0+110} {yb+4} H{x0+30} Q{x0+24} {yb+4} {x0+24} {yb} Z' fill='#e3f0fb'/>",
         f"<line x1='{x0+70}' y1='{yb+4}' x2='{x0+70}' y2='{yb+30}' stroke='{MO}' stroke-width='3' stroke-dasharray='3 2'/>",
         t(x0 + 13, 140, izq, 9.5, 'bold', AZ), t(x0 + 127, 105, der, 9.5, 'bold', AZ),
         f"<path d='M{x0+58} {yb+44} L{x0+88} {yb+44}' stroke='{AZ}' stroke-width='2' marker-end='url(#pta)'/>",
         t(x0 + 70, yb + 60, 'el agua cruza la membrana →', 9.5, 'bold', AZ),
         f"<path d='M{x0+152} 150 V117' stroke='{RO}' stroke-width='2' marker-end='url(#pta)'/>",
         t(x0 + 160, 140, 'Π', 15, 'bold', RO, 'start')]
    return ''.join(o)


# =============================================================== TEORÍA
def T_tipos():
    o = [numero(16, 24, 1, 'Disolución = disolvente (lo que más hay) + soluto(s) (lo que se disuelve)')]
    for i, (n, ej, col) in enumerate((('gaseosa', 'aire (N₂ + O₂…)', '#f4f8fc'), ('líquida', 'agua de mar (H₂O + NaCl)', '#d8eefa'), ('sólida', 'latón (Cu + Zn)', '#e9d8a6'))):
        x = 120 + i * 240
        o.append(vaso(x, 190, 120, 120, col, .75 if i else .0, [('soluto', 'r'), ('soluto', 'r')] if i == 1 else ()))
        if i == 0:
            for k in range(10):
                o.append(bola(x - 45 + (k * 37) % 90, 90 + (k * 23) % 90, '#9aa5ae' if k % 3 else AZ, 4))
        if i == 2:
            o.append(f"<rect x='{x-58}' y='85' width='116' height='104' fill='#e9d8a6'/>")
            for k in range(12):
                o.append(bola(x - 45 + (k % 6) * 18, 110 + (k // 6) * 40, '#b87333' if k % 4 else '#c0c0c0', 6))
        o.append(rotulo(x, 214, [f'disolución {n}', ej], 11))
    return fig(250, ''.join(o))


D['T_tipos'] = T_tipos


def T_conc():
    o = [numero(16, 24, 1, 'Molaridad y molalidad: ¿entre qué divido?')]
    o.append(aforado(130, 230, 150, '#d8eefa'))
    o.append(lineas(60, 262, ['M = mol de soluto / L de DISOLUCIÓN', 'enraso el matraz: cuento el volumen de todo']))
    o.append(balanza(430, 210, '1,000 kg', 'agua (disolvente)'))
    o.append(lineas(340, 262, ['m = mol de soluto / kg de DISOLVENTE', 'peso solo el agua, antes de echar el soluto']))
    o.append(caja(40, 300, 640, 64, ['Las coligativas usan m (ΔTe, ΔTc) y M (Π)',
                                     'm no cambia con la temperatura (masa); M sí (el volumen se dilata)'], VE, '#f2fbf2'))
    return fig(376, ''.join(o))


D['T_conc'] = T_conc


def T_dHsol():
    o = [numero(16, 24, 1, 'Disolver = 3 pasos (diap. 6)')]
    pasos = [('a', 'separo las moléculas', 'del disolvente', 'ΔHa > 0 (cuesta)', AZ, AZ),
             ('b', 'separo las moléculas', 'del soluto', 'ΔHb > 0 (cuesta)', RO, RO),
             ('c', 'las mezclo:', 'soluto ↔ disolvente', 'ΔHc < 0 (libera)', AZ, RO)]
    for i, (l, a, b, h, c1, c2) in enumerate(pasos):
        x = 120 + i * 230
        o.append(f"<rect x='{x-90}' y='45' width='180' height='130' rx='12' fill='#fbfdff' stroke='#9aa3ab'/>")
        for k in range(6):
            dx = (k % 3) * (34 if i < 2 else 26) - (34 if i < 2 else 26)
            dy = (k // 3) * (40 if i < 2 else 26)
            o.append(bola(x + dx, 80 + dy, c1 if (i < 2 or k % 2) else c2, 9))
        o.append(t(x, 150, f'{l}) {a} {b}', 10.5, 'bold', '#222'))
        o.append(t(x, 166, h, 11, 'bold', RO if 'cuesta' in h else VE))
    o.append(t(FW / 2, 200, 'ΔHsol = ΔHa + ΔHb + ΔHc   ·   cohesión = A–A y B–B (a + b) · adhesión = A–B (c)', 12.5, 'bold', MO))
    casos = [('ΔHsol ≈ 0', 'cohesión ≈ adhesión', 'IDEAL|benceno–tolueno', '#eef3fb', AZ),
             ('ΔHsol < 0', 'adhesión > cohesión', 'se atraen más mezclados|acetona–CHCl₃', '#f2fbf2', VE),
             ('ΔHsol > 0', 'cohesión > adhesión', 'se disuelve por la entropía|CS₂–acetona', '#fdf2f2', RO),
             ('ΔHsol ≫ 0', 'cohesión ≫ adhesión', 'NO se disuelve|octano–agua', '#f4f4f4', '#555')]
    for i, (a, b, c, f, col) in enumerate(casos):
        x = 20 + i * 172
        o.append(f"<rect x='{x}' y='220' width='164' height='86' rx='9' fill='{f}' stroke='{col}' stroke-width='1.5'/>")
        o.append(t(x + 82, 242, a, 13, 'bold', col))
        o.append(t(x + 82, 262, b, 11, 'bold', '#222'))
        for q, cc in enumerate(c.split('|')):
            o.append(t(x + 82, 280 + q * 13, cc, 9.5, 'normal', '#333'))
    return fig(318, ''.join(o))


D['T_dHsol'] = T_dHsol


def T_ionico():
    o = [numero(16, 24, 1, 'Sal en agua: el agua rodea a cada ion (hidratación, diap. 9)')]
    for k in range(16):
        x, y = 80 + (k % 4) * 26, 70 + (k // 4) * 26
        pos = (k % 4 + k // 4) % 2 == 0
        o.append(bola(x, y, '#f5b7b1' if pos else '#aed6f1', 11))
        o.append(t(x, y + 4, '+' if pos else '−', 11, 'bold', '#333'))
    o.append(t(118, 190, 'cristal (NaCl)', 11, 'bold', '#222'))
    o.append(flecha(200, 110, 290, 110, 'agua'))
    for cx, cy, s, c in ((400, 110, '+', '#f5b7b1'), (580, 110, '−', '#aed6f1')):
        o.append(bola(cx, cy, c, 14) + t(cx, cy + 5, s, 14, 'bold', '#333'))
        for a in range(6):
            ang = a * math.pi / 3
            wx, wy = cx + 42 * math.cos(ang), cy + 42 * math.sin(ang)
            ox = 1 if s == '+' else -1
            o.append(f"<circle cx='{wx}' cy='{wy}' r='8' fill='#fdecea' stroke='{RO}'/>")
            o.append(f"<circle cx='{wx + ox*7*math.cos(ang)}' cy='{wy + ox*7*math.sin(ang)}' r='4' fill='white' stroke='#555'/>")
    o.append(t(400, 172, 'Na⁺ hidratado:', 10.5, 'bold', '#222') + t(400, 186, 'el O (δ−, rojo) mira al ion', 10, 'normal', '#222'))
    o.append(t(580, 172, 'Cl⁻ hidratado:', 10.5, 'bold', '#222') + t(580, 186, 'los H (δ+, blancos) miran al ion', 10, 'normal', '#222'))
    o.append(caja(40, 200, 640, 52, ['Para casi todas las sales ΔHsol > 0: se disuelven porque aumenta el desorden (entropía)'], MO))
    return fig(264, ''.join(o))


D['T_ionico'] = T_ionico


def T_henry():
    o = [numero(16, 24, 1, 'Ley de Henry: más presión de gas encima → más gas disuelto (diap. 12)')]

    def botella(x, abierta):
        s = [f"<path d='M{x-30} 230 V120 Q{x-30} 95 {x-12} 85 V55 H{x+12} V85 Q{x+30} 95 {x+30} 120 V230 Z' fill='#eaf6ee' stroke='{GLASS}' stroke-width='2'/>",
             f"<rect x='{x-28}' y='120' width='56' height='108' fill='#c9a66b' opacity='.55'/>"]
        if not abierta:
            s.append(f"<rect x='{x-14}' y='46' width='28' height='12' rx='2' fill='{RO}'/>")
            for k in range(9):
                s.append(bola(x - 18 + (k % 3) * 18, 92 + (k // 3) * 8, '#bbb', 3.5))
            for k in range(10):
                s.append(bola(x - 20 + (k % 4) * 13, 140 + (k // 4) * 28, '#ffffff', 3.5))
        else:
            for k in range(6):
                s.append(bola(x - 14 + (k % 3) * 14, 60 - (k // 3) * 16, '#bbb', 3.5))
            s.append(burbujas(x, 222, 6, 90))
            for k in range(3):
                s.append(bola(x - 15 + k * 15, 200, '#ffffff', 3.5))
        return ''.join(s)
    o.append(botella(110, False) + rotulo(110, 252, ['cerrada', 'mucho CO₂ encima (P alta)', '→ mucho CO₂ disuelto'], 10.5))
    o.append(flecha(160, 150, 230, 150, 'abro'))
    o.append(botella(280, True) + rotulo(280, 252, ['abierta', 'el CO₂ de encima se va', '→ sobra gas: burbujas'], 10.5))
    o.append(ejes(420, 230, 260, 170, 'P del gas', 'C disuelta'))
    o.append(f"<line x1='420' y1='230' x2='660' y2='80' stroke='{MO}' stroke-width='3'/>")
    o.append(t(560, 110, 'C = k · P', 14, 'bold', MO))
    o.append(t(550, 262, 'recta: el doble de P → el doble de gas', 11, 'bold', '#222'))
    o.append(caja(20, 300, 680, 60, ['Y con la TEMPERATURA: el gas en agua se disuelve MENOS al calentar (diap. 11)',
                                     'por eso un refresco caliente pierde el gas antes'], RO, '#fdf2f2'))
    return fig(372, ''.join(o))


D['T_henry'] = T_henry


def T_raoult():
    o = [numero(16, 24, 1, 'Presión de vapor: equilibrio líquido ⇌ vapor en un recipiente cerrado')]
    o.append(matraz_cerrado(110, 230, 9, 0, 6, 0, ['líquido puro', 'P⁰ (solo depende de T)'], None))
    o.append(matraz_cerrado(330, 230, 6, 3, 4, 2, ['mezcla de A y B', 'cada uno aporta xᵢ · Pᵢ⁰'], None))
    o.append(lineas(450, 80, ['Raoult (diap. 13):', 'P_A = x_A · P_A⁰', 'P_B = x_B · P_B⁰'], 12.5))
    o.append(lineas(450, 150, ['Dalton:', 'P_total = P_A + P_B'], 12.5))
    o.append(lineas(450, 205, ['En el vapor:', 'y_A = P_A / P_total'], 12.5))
    # gráfica ideal
    x0, y0 = 60, 470
    o.append(numero(16, 290, 2, 'Ideal: rectas · con desviaciones: curvas (diap. 14)'))
    for j, (nom, dev) in enumerate((('ideal (ΔHsol ≈ 0)', 0), ('desviación + (ΔHsol > 0)', 1), ('desviación − (ΔHsol < 0)', -1))):
        xx = x0 + j * 225
        o.append(ejes(xx, y0, 190, 150, 'x_B', 'P'))
        PA, PB = 60, 130
        pts = []
        for k in range(21):
            xb = k / 20
            pid = (1 - xb) * PA + xb * PB
            p = pid + dev * 45 * xb * (1 - xb) * 4 / 4 * 1.6
            pts.append(f"{xx + xb*180:.1f},{y0 - p:.1f}")
        o.append(f"<line x1='{xx}' y1='{y0-PA}' x2='{xx+180}' y2='{y0-PB}' stroke='#9aa5ae' stroke-dasharray='5 4' stroke-width='1.5'/>")
        o.append(f"<polyline points='{' '.join(pts)}' fill='none' stroke='{[AZ, RO, VE][j]}' stroke-width='3'/>")
        o.append(t(xx + 95, y0 + 32, nom, 11, 'bold', [AZ, RO, VE][j]))
    o.append(t(FW / 2, y0 + 56, 'gris discontinuo = lo que da Raoult · color = lo que se mide', 11, 'normal', '#444'))
    return fig(540, ''.join(o))


D['T_raoult'] = T_raoult


def T_teb():
    o = [numero(16, 24, 1, 'Hierve cuando su presión de vapor llega a la de fuera (1 atm) · diap. 15')]
    x0, y0, w, h = 70, 300, 420, 250
    o.append(ejes(x0, y0, w, h, 'T (°C)', 'P vapor (atm)'))
    X = lambda T: x0 + (T - 20) / 100 * w
    Y = lambda P: y0 - P / 2.2 * h

    def pv(T, A):
        return math.exp(A * (1 / (273 + 100) - 1 / (273 + T)) * 1)
    for nom, Teb, col in (('MeOH (A)', 65, RO), ('H₂O (B)', 100, AZ)):
        pts = []
        for T in range(20, 118):
            P = math.exp(4900 * (1 / (273 + Teb) - 1 / (273 + T)))
            if P < 2.15:
                pts.append(f"{X(T):.1f},{Y(P):.1f}")
        o.append(f"<polyline points='{' '.join(pts)}' fill='none' stroke='{col}' stroke-width='2.5'/>")
        o.append(t(X(Teb), y0 + 18, f'{Teb}', 10, 'bold', col))
    pts = []
    for T in range(20, 118):
        P = .5 * math.exp(4900 * (1 / 338 - 1 / (273 + T))) + .5 * math.exp(4900 * (1 / 373 - 1 / (273 + T)))
        if P < 2.15:
            pts.append(f"{X(T):.1f},{Y(P):.1f}")
    o.append(f"<polyline points='{' '.join(pts)}' fill='none' stroke='{MO}' stroke-width='3' stroke-dasharray='7 4'/>")
    o.append(f"<line x1='{x0}' y1='{Y(1)}' x2='{x0+w-10}' y2='{Y(1)}' stroke='#444' stroke-dasharray='3 3'/>" + t(x0 - 6, Y(1) + 4, '1 atm', 10, 'bold', '#444', 'end'))
    # find T where mix = 1
    Tm = 20
    while .5 * math.exp(4900 * (1 / 338 - 1 / (273 + Tm))) + .5 * math.exp(4900 * (1 / 373 - 1 / (273 + Tm))) < 1:
        Tm += .2
    o.append(f"<line x1='{X(Tm)}' y1='{Y(1)}' x2='{X(Tm)}' y2='{y0}' stroke='{MO}' stroke-width='2'/>")
    o.append(t(X(Tm), y0 + 32, f'Teb mezcla ≈ {Tm:.0f}', 10.5, 'bold', MO))
    o.append(lineas(510, 90, ['Cómo se lee:', '1) a cada T, P_mezcla =', '   x_A·P_A⁰ + x_B·P_B⁰ (morada)', '2) busco dónde la morada', '   corta la línea de 1 atm', '3) esa T es la de ebullición', '   (entre las de los puros)'], 11.5))
    return fig(350, ''.join(o))


D['T_teb'] = T_teb


def T_destil():
    o = [numero(16, 24, 1, 'Destilación fraccionada: diagrama T–x (diap. 16)')]
    x0, y0, w, h = 60, 290, 300, 240
    o.append(ejes(x0, y0, w + 10, h, 'x del más volátil →', 'T'))
    TA, TB = 60.0, 110.0   # A = volátil

    def P0(T, Teb):
        return math.exp(4000 * (1 / (273 + Teb) - 1 / (273 + T)))
    Y = lambda T: y0 - 20 - (T - 50) / 70 * (h - 40)
    X = lambda x: x0 + x * w
    liq, vap = [], []
    T = TA
    while T <= TB + 1e-9:
        pa, pb = P0(T, TA), P0(T, TB)
        xl = (1 - pb) / (pa - pb) if pa != pb else 1
        xl = min(max(xl, 0), 1)
        liq.append((xl, T)); vap.append((xl * pa, T))
        T += .5
    o.append("<polyline points='" + ' '.join(f"{X(x):.1f},{Y(T):.1f}" for x, T in liq) + f"' fill='none' stroke='{AZ}' stroke-width='2.5'/>")
    o.append("<polyline points='" + ' '.join(f"{X(min(x,1)):.1f},{Y(T):.1f}" for x, T in vap) + f"' fill='none' stroke='{RO}' stroke-width='2.5'/>")
    o.append(t(X(.25), Y(97) + 26, 'líquido (hierve)', 11, 'bold', AZ) + t(X(.55), Y(100) - 8, 'vapor', 11, 'bold', RO))

    def Tbub(x):
        lo, hi = TA, TB
        for _ in range(50):
            m = (lo + hi) / 2
            if x * P0(m, TA) + (1 - x) * P0(m, TB) > 1: hi = m
            else: lo = m
        return (lo + hi) / 2
    x = .12
    for k in range(4):
        T = Tbub(x)
        yv = x * P0(T, TA)
        o.append(f"<line x1='{X(x)}' y1='{Y(T)}' x2='{X(yv)}' y2='{Y(T)}' stroke='{MO}' stroke-width='2' marker-end='url(#pta)'/>")
        o.append(f"<line x1='{X(yv)}' y1='{Y(T)}' x2='{X(yv)}' y2='{Y(Tbub(yv))}' stroke='{MO}' stroke-width='2' stroke-dasharray='3 2'/>")
        o.append(f"<circle cx='{X(x)}' cy='{Y(T)}' r='3.5' fill='{MO}'/>")
        x = yv
    o.append(t(X(0), y0 + 16, 'B puro', 10, 'bold', '#444') + t(X(1), y0 + 16, 'A puro', 10, 'bold', '#444'))
    o.append(lineas(390, 70, ['Cada «escalón» = hervir + condensar:', '→ el vapor sale MÁS rico en el volátil', '↓ lo condenso y lo vuelvo a hervir',
                              'Tras varios escalones: el volátil casi puro', 'arriba de la columna; el otro se queda abajo',
                              '', 'La columna de fraccionamiento hace', 'muchos escalones seguidos.'], 11.5))
    o.append(numero(16, 330, 2, 'Azeótropo (diap. 17): las curvas se tocan → no se separa más'))
    for j, (nom, sg) in enumerate((('de ebullición mínima', -1), ('de ebullición máxima', 1))):
        xx, yb = 60 + j * 340, 560
        o.append(ejes(xx, yb, 270, 190, 'x', 'T'))
        xaz = .62
        L = lambda x: 90 + sg * 45 * (1 - ((x - xaz) / .62) ** 2) * 0 + (-sg) * 60 * (x - xaz) ** 2 + sg * 0 + 10 * x
        V = lambda x: L(x) + 140 * x * (1 - x) * (x - xaz) ** 2
        YY = lambda T: yb - 20 - (T - 60) / 70 * 160
        o.append("<polyline points='" + ' '.join(f"{xx + k/40*260:.1f},{YY(L(k/40)):.1f}" for k in range(41)) + f"' fill='none' stroke='{AZ}' stroke-width='2.5'/>")
        o.append("<polyline points='" + ' '.join(f"{xx + k/40*260:.1f},{YY(V(k/40)):.1f}" for k in range(41)) + f"' fill='none' stroke='{RO}' stroke-width='2.5'/>")
        o.append(f"<circle cx='{xx+xaz*260}' cy='{YY(L(xaz))}' r='6' fill='{MO}'/>")
        o.append(t(xx + xaz * 260, YY(L(xaz)) + (22 if sg < 0 else -12), 'azeótropo', 10.5, 'bold', MO))
        o.append(t(xx + 135, 595, f'azeótropo {nom}', 11.5, 'bold', MO))
    o.append(t(FW / 2, 620, 'ej.: etanol–agua, azeótropo al 96 % de etanol: destilando nunca pasas del 96 %', 11.5, 'bold', '#222'))
    return fig(634, ''.join(o))


D['T_destil'] = T_destil


def T_fases():
    o = [numero(16, 24, 1, 'Un soluto no volátil baja la presión de vapor → hierve más tarde y congela antes (diap. 18)')]
    x0, y0 = 70, 320
    o.append(ejes(x0, y0, 560, 270, 'T', 'P'))
    o.append(f"<path d='M{x0+20} {y0-10} Q{x0+170} {y0-60} {x0+220} {y0-120}' fill='none' stroke='#444' stroke-width='2'/>")
    o.append(f"<path d='M{x0+220} {y0-120} L{x0+200} {y0-260}' fill='none' stroke='#444' stroke-width='2'/>")
    o.append(f"<path d='M{x0+220} {y0-120} Q{x0+380} {y0-170} {x0+540} {y0-260}' fill='none' stroke='{AZ}' stroke-width='3'/>")
    o.append(f"<path d='M{x0+190} {y0-108} L{x0+170} {y0-260}' fill='none' stroke='{RO}' stroke-width='2.5' stroke-dasharray='6 3'/>")
    o.append(f"<path d='M{x0+190} {y0-108} Q{x0+390} {y0-150} {x0+545} {y0-222}' fill='none' stroke='{RO}' stroke-width='3' stroke-dasharray='6 3'/>")
    yatm = y0 - 200
    o.append(f"<line x1='{x0}' y1='{yatm}' x2='{x0+560}' y2='{yatm}' stroke='#888' stroke-dasharray='3 3'/>" + t(x0 - 6, yatm + 4, '1 atm', 10, 'bold', '#444', 'end'))
    for xx, c, s in ((x0 + 206, '#444', 'Tf⁰'), (x0 + 180, RO, 'Tf'), (x0 + 418, '#444', 'Te⁰'), (x0 + 478, RO, 'Te')):
        o.append(f"<line x1='{xx}' y1='{yatm}' x2='{xx}' y2='{y0}' stroke='{c}' stroke-width='1.2' stroke-dasharray='2 3'/>" + t(xx, y0 + 16, s, 11, 'bold', c))
    o.append(t(x0 + 100, 90, 'SÓLIDO', 13, 'bold', '#555') + t(x0 + 330, 90, 'LÍQUIDO', 13, 'bold', '#555') + t(x0 + 420, 290, 'VAPOR', 13, 'bold', '#555'))
    o.append(t(x0 + 448, y0 + 34, 'ΔTe →', 11, 'bold', RO) + t(x0 + 193, y0 + 34, '← ΔTf', 11, 'bold', RO))
    o.append(lineas(x0 + 300, 232, ['continuo: disolvente puro', 'rojo discontinuo: disolución'], 11, 'start', RO, '#444'))
    return fig(370, ''.join(o))


D['T_fases'] = T_fases


def T_osmosis():
    o = [numero(16, 24, 1, 'Ósmosis: el agua pasa de la diluida a la concentrada (diap. 22)')]
    o.append(tubo_u(40, 230, 'agua', 'disolución'))
    o.append(lineas(230, 80, ['La membrana deja pasar el agua, no el soluto.', 'El agua entra en la disolución para diluirla',
                              'y la columna de la derecha sube.', 'Π = la presión que tengo que hacer', 'para FRENAR ese paso de agua:', '', 'Π = M · R · T  (no electrolito)',
                              'Π = i · M · R · T  (electrolito)'], 12))
    o.append(numero(16, 320, 2, 'Glóbulos rojos (diap. 23)'))
    for i, (nom, r, fl, txt) in enumerate((('hipotónico (agua pura)', 36, '→ entra agua', 'se hincha y revienta (hemólisis)'),
                                           ('isotónico (NaCl 0,9 %)', 28, '⇄ igual', 'no cambia'),
                                           ('hipertónico (mucha sal)', 20, '← sale agua', 'se arruga'))):
        x = 120 + i * 240
        o.append(vaso(x, 450, 130, 100, '#e3f0fb', .82))
        o.append(f"<ellipse cx='{x}' cy='{395}' rx='{r}' ry='{r*.62}' fill='#e74c3c' stroke='#922b21' stroke-width='1.5'/>")
        o.append(t(x, 395 + 4, fl, 9.5, 'bold', 'white'))
        o.append(rotulo(x, 470, [nom, txt], 10.5))
    return fig(510, ''.join(o))


D['T_osmosis'] = T_osmosis


def T_dosvasos():
    o = [numero(16, 24, 1, 'Dos disoluciones en una campana cerrada (diap. 21)')]
    o.append(f"<path d='M60 250 V110 Q60 50 200 45 H520 Q660 50 660 110 V250' fill='#fbfdff' stroke='{GLASS}' stroke-width='2'/>")
    o.append(f"<line x1='40' y1='250' x2='680' y2='250' stroke='#555' stroke-width='3'/>")
    o.append(vaso(220, 248, 130, 110, '#e8f4fb', .6, [('soluto', 'r')]))
    o.append(vaso(500, 248, 130, 110, '#bcd8f2', .6, [('soluto', 'r'), ('soluto', 'r'), ('soluto', 'r')]))
    o.append(t(220, 270, 'diluida: P vapor ALTA', 11, 'bold', AZ) + t(500, 270, 'concentrada: P vapor BAJA', 11, 'bold', RO))
    o.append(flecha(250, 150, 470, 150, 'el agua se evapora de la diluida|y condensa en la concentrada', 40))
    o.append(caja(60, 290, 600, 56, ['Para cuando las dos tienen la MISMA concentración (misma x de soluto)',
                                     'la diluida pierde agua · la concentrada la gana'], MO))
    return fig(360, ''.join(o))


D['T_dosvasos'] = T_dosvasos


def T_electrolito():
    o = [numero(16, 24, 1, 'Electrolitos: cada fórmula da varias partículas (factor i, diap. 24)')]
    o.append(t(130, 64, 'glucosa → 1 partícula', 12, 'bold', '#222') + bola(130, 95, '#f7dc6f', 12) + t(130, 128, 'i = 1', 13, 'bold', MO))
    o.append(t(360, 64, 'NaCl → Na⁺ + Cl⁻', 12, 'bold', '#222') + bola(340, 95, '#f5b7b1', 11) + bola(380, 95, '#aed6f1', 11) + t(360, 128, 'i = 2', 13, 'bold', MO))
    o.append(t(590, 64, 'MgCl₂ → Mg²⁺ + 2 Cl⁻', 12, 'bold', '#222') + bola(560, 95, '#f5b7b1', 13) + bola(595, 95, '#aed6f1', 11) + bola(625, 95, '#aed6f1', 11) + t(590, 128, 'i = 3', 13, 'bold', MO))
    o.append(numero(16, 160, 2, 'Pero en la realidad i sale MENOR (diap. 26-28)'))
    # atmósfera iónica / par iónico
    o.append(bola(130, 240, '#f5b7b1', 14) + t(130, 245, '+', 14, 'bold', '#333'))
    for a in range(6):
        ang = a * math.pi / 3 + .3
        o.append(bola(130 + 45 * math.cos(ang), 240 + 45 * math.sin(ang), '#aed6f1', 8))
    o.append(t(130, 305, 'atmósfera iónica: lo rodean', 10.5, 'bold', '#222') + t(130, 319, 'iones de carga contraria', 10.5, 'bold', '#222'))
    o.append(bola(330, 240, '#f5b7b1', 14) + bola(358, 240, '#aed6f1', 14) + t(330, 245, '+', 14, 'bold') + t(358, 245, '−', 14, 'bold'))
    o.append(f"<ellipse cx='344' cy='240' rx='38' ry='24' fill='none' stroke='{MO}' stroke-dasharray='4 3' stroke-width='2'/>")
    o.append(t(344, 305, 'par iónico: van juntos', 10.5, 'bold', '#222') + t(344, 319, '→ cuentan como 1 partícula', 10.5, 'bold', '#222'))
    x0, y0 = 470, 320
    o.append(ejes(x0, y0, 220, 140, 'concentración', 'i'))
    o.append(f"<line x1='{x0}' y1='{y0-120}' x2='{x0+210}' y2='{y0-120}' stroke='#9aa5ae' stroke-dasharray='5 4'/>" + t(x0 + 205, y0 - 126, 'i teórico', 10, 'bold', '#777', 'end'))
    o.append(f"<path d='M{x0} {y0-120} Q{x0+60} {y0-110} {x0+200} {y0-70}' fill='none' stroke='{RO}' stroke-width='3'/>")
    o.append(t(x0 + 120, y0 - 60, 'i real: baja al concentrar', 10.5, 'bold', RO))
    o.append(caja(20, 340, 680, 76, ['Actividad: a = γ · c   (γ = coeficiente de actividad, diap. 28)',
                                     'c = concentración «en el papel» · a = la que de verdad actúa',
                                     'más concentrado o iones con más carga → más pares iónicos → γ más pequeño'], MO))
    return fig(428, ''.join(o))


D['T_electrolito'] = T_electrolito


# =============================================================== PROBLEMAS (generadores)
def colig(pesa, disolvente, medida, resultado, clave, kind='Tc', extra=None):
    """Dibujo genérico de coligativas: 1 peso el soluto · 2 lo disuelvo · 3 mido (termómetro o tubo en U)."""
    o = [numero(16, 24, 1, 'Peso el soluto'), balanza(110, 190, pesa[0], pesa[1])]
    o.append(flecha(180, 150, 230, 150))
    o.append(numero(235, 24, 2, 'Lo disuelvo'))
    o.append(vaso(320, 230, 130, 130, '#d8eefa', .7, [('soluto', 'r'), ('soluto', 'r'), ('H₂O', 'e')] if 'agua' in disolvente[0] else [('soluto', 'r'), ('soluto', 'r')]))
    o.append(rotulo(320, 250, disolvente, 10.5))
    o.append(flecha(395, 150, 440, 150))
    titulo = {'Tc': 'Mido a qué T congela', 'Te': 'Mido a qué T hierve', 'Pi': 'Mido la presión osmótica', 'P': 'Mido la presión de vapor'}[kind]
    o.append(numero(450, 24, 3, titulo))
    if kind in ('Tc', 'Te'):
        o.append(vaso(530, 230, 120, 110, '#e8f4fb', .7))
        o.append(termometro(530, 60, 190, 130, medida))
        if kind == 'Te':
            o.append(mechero(530, 262) + burbujas(510, 210, 4, 40))
        else:
            for dx in (-44, 36):
                o.append(f"<path d='M{530+dx-8} 218 l8 -12 l8 12 z' fill='#cfe9f7' stroke='#6aa9cf'/>")
    elif kind == 'Pi':
        o.append(tubo_u(470, 200, 'agua', 'disol.').replace("t(", "t("))
        o.append(t(600, 75, medida, 12, 'bold', RO))
    else:
        o.append(matraz_cerrado(560, 230, 12, 2, 6, 0, None, medida))
    o.append(rotulo(FW / 2 + 60, 300, resultado, 11))
    o.append(caja(30, 345, 660, 20 + 17 * len(clave), clave, MO))
    if extra:
        o.append(extra)
    return fig(365 + 22 + 17 * len(clave), ''.join(o))


def raoult(liq, vap, lectura, etq_liq, etq_vap, clave, A='A', B='B'):
    o = [numero(16, 24, 1, 'Mezclo los dos líquidos en un recipiente cerrado')]
    o.append(matraz_cerrado(150, 240, liq[0], liq[1], vap[0], vap[1], etq_liq, lectura))
    o.append(bola(320, 70, AZ) + t(332, 74, A, 11.5, 'bold', AZ, 'start') + bola(320, 92, RO) + t(332, 96, B, 11.5, 'bold', RO, 'start'))
    o.append(numero(400, 24, 2, '¿Qué hay en el vapor?'))
    o.append(lineas(400, 70, etq_vap, 11.5))
    o.append(caja(30, 300, 660, 20 + 17 * len(clave), clave, MO))
    return fig(320 + 22 + 17 * len(clave), ''.join(o))


SPEC = {
    'P8-1': lambda: colig(('0,86 g NaCl', 'en 100 g de disolución'), ['suero «fisiológico»', 'd = 1,005 g/mL'], 'Π ?', ['37 °C = 310,15 K', 'NaCl → Na⁺ + Cl⁻ : i = 2'],
                          ['NaCl al 0,86 % = 0,86 g de NaCl en 100 g de disolución', '100 g ÷ 1,005 g/mL = 99,5 mL → molaridad → Π = i·M·R·T'], 'Pi'),
    'P8-2': lambda: colig(('1,00 g', 'no electrolito (M = 139,30)'), ['en 150 g de agua', '25 °C'], 'ΔTf ?', ['las 4 coligativas a la vez:', 'ΔP, ΔTf, ΔTe y Π'],
                          ['no electrolito → i = 1 · todas salen del mismo número:', 'los moles de soluto (1,00/139,30)'], 'Tc'),
    'P8-3': lambda: colig(('¿ g de NaCl ?', ''), ['en 1,0 kg de agua'], '101,0 °C', ['quiero que hierva 1,0 °C más', 'NaCl: i = 2'],
                          ['al revés que lo normal: me dan ΔTe y piden la masa', 'ΔTe → molalidad (con i = 2) → mol → gramos'], 'Te'),
    'P8-4': lambda: colig(('20 g de NaCl', 'una cucharada'), ['en 1 L de agua', '(≈ 1 kg)'], '¿ 100,? °C', ['¿cuánto sube la Te?', 'NaCl: i = 2'],
                          ['molalidad de la sal → ΔTe = i·Ke·m', 'spoiler: sube unas décimas → el mito es falso'], 'Te'),
    'P8-5': lambda: colig(('0,617 g / 0,526 g', 'conocido / desconocido'), ['en 10,00 g de disolvente', 'Tf puro = 30,16 °C'], '27,81 / 26,47 °C', ['1.º con el conocido saco Kf', '2.º con Kf saco la M del desconocido'],
                          ['el disolvente no es agua: su Kf no me la dan', 'el p-diclorobenceno (M conocida) sirve para «calibrar» Kf'], 'Tc'),
    'P8-6': lambda: colig(('3,24 g de azufre', ''), ['en 40,0 g de benceno', 'Ke = 2,53'], '+0,810 °C', ['Te sube 0,810 °C', '¿S, S₂… S₈?'],
                          ['ΔTe → molalidad → mol de «moléculas» de azufre', 'masa molar ÷ 32 = átomos de S en cada molécula'], 'Te'),
    'P8-7': lambda: colig(('10,6 g', 'sustancia no volátil'), ['en 740 g de dietil éter'], '+0,284 °C', ['Te sube 0,284 °C', '¿cuánto bajará la Tf? ¿y M?'],
                          ['la molalidad es la misma para las dos propiedades:', 'm = ΔTe / Ke  →  ΔTf = Kf · m  y  M = g / mol'], 'Te'),
    'P8-8': lambda: colig(('0,750 g', '¿TlNO₃?'), ['en 50,0 g de agua', 'ρ = 1,015 g/mL'], '−0,130 °C', ['si fuera TlNO₃ (i = 2)', 'tendría que congelar a −0,25 °C'],
                          ['comparo lo esperado con lo medido', 'luego saco la M de verdad (con i = 2) y la Π'], 'Tc'),
    'P8-9': lambda: colig(('3,2 g de A', '+ combustión y NH₃'), ['en 100 mL de agua', '25 °C'], 'Π = 5,2 atm', ['Π → masa molar', 'combustión → fórmula empírica'],
                          ['Tema 7 + Tema 8: con los % saco la fórmula empírica', 'con Π saco la masa molar → fórmula molecular'], 'Pi'),
    'P8-10': lambda: colig(('10,2 g', 'NaCl + sacarosa'), ['hasta 250 mL', '23 °C'], 'Π = 7,32 atm', ['Π → partículas totales', 'NaCl cuenta doble (i = 2)'],
                           ['una x: g de NaCl · la balanza da la otra (10,2 − x)', 'partículas: 2·(mol NaCl) + mol sacarosa = total'], 'Pi'),
    'P8-12': lambda: colig(('1,00 mol/kg', 'de Pb(NO₃)₂'), ['disolución 1,00 m'], '−4,892 °C', ['esperado: i = 3', 'medido: i = ?'],
                           ['i experimental = ΔTf medido ÷ (Kf · m)', 'sale menor que 3: pares iónicos'], 'Tc'),
    'P8-13': lambda: colig(('MgSO₄ 0,1161 M', 'ρ = 1,176 g/mL'), ['disolución de MgSO₄'], '−0,225 °C', ['ΔTf → i experimental', 'con esa i → Π'],
                           ['ΔTf va con MOLALIDAD; Π con MOLARIDAD', 'paso de M a m con la densidad'], 'Tc'),
    'P8-14': lambda: colig(('HA 0,100 M', 'ácido débil'), ['en agua, 25 °C'], 'Π = 3,22 atm', ['partículas: HA + H⁺ + A⁻', '= 0,100 + x'],
                           ['Π → concentración total de partículas', 'lo que sobra de 0,100 es lo que se ha disociado (x)'], 'Pi'),
    'P8-15': lambda: colig(('BrCH₂COOH', '0,0500 M'), ['pKa = 2,902'], 'Tf ? Π ?', ['ácido débil: se disocia un poco', 'partículas = 0,0500 + x'],
                           ['1.º el equilibrio ácido (Tema 10) para sacar x', '2.º partículas totales → ΔTf y Π'], 'Tc'),
}


def p_campana():
    o = [numero(16, 24, 1, 'Dos vasos dentro de una campana cerrada')]
    o.append(f"<path d='M60 250 V110 Q60 50 200 45 H520 Q660 50 660 110 V250' fill='#fbfdff' stroke='{GLASS}' stroke-width='2'/>")
    o.append(f"<line x1='40' y1='250' x2='680' y2='250' stroke='#555' stroke-width='3'/>")
    o.append(vaso(220, 248, 130, 110, '#e8f4fb', .62, [('sacarosa', 'r')]))
    o.append(vaso(500, 248, 130, 110, '#cfe3f7', .58, [('urea', 'r')]))
    o.append(rotulo(220, 268, ['sacarosa: 2,50 g en 85,0 g de agua', '0,00730 mol → 0,0859 m: MÁS diluida'], 10.5))
    o.append(rotulo(500, 268, ['urea: 0,515 g en 92,5 g de agua', '0,00858 mol → 0,0927 m: MÁS concentrada'], 10.5))
    o.append(flecha(270, 150, 450, 150, 'pasa agua (x gramos)', 40))
    o.append(caja(40, 312, 640, 56, ['Al final: misma molalidad en los dos vasos',
                                     'mol sacarosa / (85,0 − x) = mol urea / (92,5 + x)'], MO))
    return fig(380, ''.join(o))


SPEC['P8-25'] = p_campana


def p_raoult_spec():
    S = {}
    S['P8-16'] = lambda: raoult((5, 4), (6, 2), 'P ?', ['25 g de A (M 100) + 25 g de B (M 110)', 'P_A⁰ = 95 · P_B⁰ = 42 mmHg (55 °C)'],
                                ['A es más volátil (95 > 42):', 'en el vapor hay MÁS A que en el líquido', 'y_A = x_A·P_A⁰ / P'],
                                ['gramos → moles → fracciones molares del líquido', 'Raoult + Dalton → P · luego composición del vapor'])
    S['P8-17'] = lambda: raoult((3, 6), (2, 6), '331 → 347', ['1,2 mol A + 2,3 mol B → 331 mmHg', '+1 mol de B → 347 mmHg'],
                                ['Al añadir B la presión SUBE:', 'B es el más volátil'],
                                ['dos mezclas = dos ecuaciones con dos incógnitas (P_A⁰ y P_B⁰)', 'x_A·P_A⁰ + x_B·P_B⁰ = P en cada mezcla'])
    S['P8-18'] = lambda: raoult((4, 4), (3, 5), '125 / 131', ['x_A = 0,50 → 125 mmHg', 'x_A = 0,30 → 131 mmHg'],
                                ['Menos A → más presión:', 'B es el más volátil'],
                                ['igual que el anterior: dos mezclas, dos ecuaciones', 'aquí ya me dan las fracciones molares'])
    S['P8-19'] = lambda: raoult((3, 6), (5, 3), '50,4 mmHg', ['benceno (azul) y tolueno (rojo)', 'P_benceno⁰ = 95,1 mmHg'],
                                ['en el vapor: 62,0 % de benceno', '→ P_benceno = 0,620 · 50,4'],
                                ['al revés: me dan el VAPOR y saco el LÍQUIDO', 'P_benceno (Dalton) → x_benceno (Raoult) → tolueno'], 'benceno', 'tolueno')
    S['P8-20'] = lambda: raoult((4, 5), (4, 3), '147 mmHg', ['50 mL acetona + 50 mL CHCl₃', 'P⁰: 180 y 160 mmHg'],
                                ['Raoult predice 168 mmHg', 'se mide 147: MENOS → se escapan menos'],
                                ['mL → g (densidad) → mol → x → P ideal', 'P real < P ideal → adhesión > cohesión → ΔHsol < 0'], 'acetona', 'CHCl₃')
    S['P8-21'] = lambda: raoult((3, 4), (1, 6), '0,302 atm', ['P_A⁰ = 0,102 · P_B⁰ = 0,485 atm', 'composición real: x_A = 0,6'],
                                ['B mucho más volátil:', 'el vapor casi todo B (84 %)'],
                                ['1) si fuera ideal: x_A sale de Raoult', '2) con la x real (0,6) Raoult daría 0,255 < 0,302 → desviación +'])
    for k, (xb, pr, pid, sg) in {'P8-22': (0.40, '38 mmHg', '48,2', '<'), 'P8-23': (0.60, '64 mmHg', '63,8', '≈'), 'P8-24': (0.40, '90,6 mmHg', '100,1', '<')}.items():
        nomA, nomB = ('etanol', 'acetona') if k == 'P8-24' else ('A', 'B')
        S[k] = (lambda xb=xb, pr=pr, pid=pid, sg=sg, nomA=nomA, nomB=nomB: raoult((5, 4), (3, 3), pr, [f'x de {nomB} = {str(xb).replace(".", ",")}', f'se mide {pr}'],
                                                                           [f'Raoult predice {pid} mmHg', f'medido {sg} ideal'],
                                                                           ['comparo P medida con la de Raoult:', 'menor → adhesión > cohesión (ΔHsol < 0) · mayor → al revés · igual → ideal'], nomA, nomB))
    return S


SPEC.update(p_raoult_spec())


def p_refrigerante():
    o = [numero(16, 24, 1, 'La muestra')]
    o.append(vaso(110, 240, 130, 140, '#d8eefa', .78, [('glicol', 'r'), ('metanol', 'r'), ('glicol', 'r'), ('metanol', 'r'), ('H₂O', 'e')]))
    o.append(rotulo(110, 260, ['990 g · 920 mL', '800 mL de agua'], 10.5))
    o.append(numero(250, 24, 2, 'Congela a −10,00 °C'))
    o.append(vaso(345, 240, 120, 110, '#e8f4fb', .7))
    o.append(termometro(345, 70, 200, 150, '−10,00 °C'))
    o.append(numero(470, 24, 3, 'Reparto con una x'))
    o.append(lineas(470, 70, ['ΔTc → moles TOTALES', '(glicol + metanol)', 'balanza → gramos totales', '(990 − 800 = 190 g)', 'x = g de glicol', '190 − x = g de metanol'], 11.5))
    o.append(caja(30, 300, 660, 56, ['Mismo truco que NaCl/sacarosa, pero con ΔTc en vez de Π', 'y aquí los dos son no electrolitos (i = 1)'], MO))
    return fig(370, ''.join(o))


SPEC['P8-11'] = p_refrigerante
D.update(SPEC)


# =============================================================== TEORÍA POR TIPO (explicada «para tontos»)
AG, SO = '#5dade2', '#f4d03f'   # agua (azul claro) · soluto (amarillo)


def cubeta(x, y, w, h, n_ag, n_so, seed=1, escapan=0, cols=None, r=6):
    """Recipiente visto de lado: moléculas de agua (azules) y de soluto (amarillas) en una rejilla;
    `escapan` moléculas de agua salen hacia arriba con flechas."""
    import random
    rnd = random.Random(seed)
    o = [f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='6' fill='#eef6fc' stroke='{GLASS}' stroke-width='1.8'/>"]
    cols = cols or max(1, int((w - 10) // 16))
    tipos = ['s'] * n_so + ['a'] * n_ag
    rnd.shuffle(tipos)
    # el soluto, repartido; forzamos que la fila de arriba tenga soluto si hay
    for k, tp in enumerate(tipos):
        cx = x + 12 + (k % cols) * 16
        cy = y + 12 + (k // cols) * 16
        o.append(bola(cx, cy, SO if tp == 's' else AG, r))
    for e in range(escapan):
        ex = x + 20 + e * (w - 40) / max(1, escapan - 1) if escapan > 1 else x + w / 2
        o.append(bola(ex, y - 34, AG, r) + f"<path d='M{ex} {y-4} L{ex} {y-24}' stroke='{AZ}' stroke-width='1.6' marker-end='url(#pta)'/>")
    return ''.join(o)


def TA_idea():
    o = [numero(16, 24, 1, 'Agua pura: toda la superficie es agua')]
    o.append(cubeta(40, 110, 260, 110, 64, 0, 1, 6))
    o.append(rotulo(170, 245, ['se escapan 6 moléculas', 'presión de vapor P⁰ (por ejemplo 23,8 mmHg a 25 °C)'], 11))
    o.append(numero(380, 24, 2, 'Agua + soluto que no se evapora'))
    o.append(cubeta(400, 110, 260, 110, 52, 12, 3, 4))
    o.append(rotulo(530, 245, ['solo se escapan 4', 'los amarillos ocupan sitio y no se van'], 11))
    o.append(caja(40, 285, 640, 60, ['Menos agua en la superficie → menos vapor → la PRESIÓN DE VAPOR BAJA',
                                     'De aquí salen las 4 propiedades coligativas'], MO))
    o.append(bola(60, 370, AG, 6) + t(72, 374, 'agua', 11, 'normal', '#222', 'start') + bola(140, 370, SO, 6) + t(152, 374, 'soluto (azúcar, sal…)', 11, 'normal', '#222', 'start'))
    return fig(390, ''.join(o))


def TA_cuatro():
    o = [t(FW / 2, 22, 'Ejemplo: 1 mol de glucosa (180 g) disuelto en 1 kg de agua (m = 1)', 13, 'bold', MO)]
    # 1 presión de vapor
    o.append(numero(16, 52, 1, 'Baja la presión de vapor'))
    o.append(manometro_simple(110, 150, '23,76', '#444') + manometro_simple(250, 150, '23,34', RO))
    o.append(t(110, 205, 'agua pura', 10.5, 'bold', '#444') + t(250, 205, 'con glucosa', 10.5, 'bold', RO))
    o.append(t(180, 225, 'mmHg a 25 °C (baja 0,42)', 10.5, 'normal', '#444'))
    # 2 hierve más alto
    o.append(numero(376, 52, 2, 'Hierve más alto'))
    o.append(termometro(450, 80, 190, 100, '100,00 °C') + termometro(580, 80, 190, 92, '100,51 °C'))
    o.append(t(450, 225, 'agua pura', 10.5, 'bold', '#444') + t(580, 225, '+0,512 °C', 10.5, 'bold', RO))
    # 3 congela más bajo
    o.append(numero(16, 262, 3, 'Congela más bajo'))
    o.append(termometro(90, 290, 400, 330, '0,00 °C') + termometro(220, 290, 400, 350, '−1,86 °C'))
    o.append(t(90, 435, 'agua pura', 10.5, 'bold', '#444') + t(220, 435, '−1,86 °C', 10.5, 'bold', RO))
    o.append(t(155, 455, '(por eso se echa sal en las carreteras)', 10, 'normal', '#444'))
    # 4 ósmosis
    o.append(numero(376, 262, 4, 'El agua quiere entrar (ósmosis)'))
    o.append(f"<g transform='translate(330,215) scale(.78)'>{tubo_u(80, 230, 'agua', 'disolución')}</g>")
    o.append(t(560, 455, '0,1 M a 25 °C → Π ≈ 2,4 atm', 10.5, 'bold', RO))
    return fig(470, ''.join(o))


def manometro_simple(x, y, lect, col):
    return (f"<circle cx='{x}' cy='{y}' r='34' fill='white' stroke='{GLASS}' stroke-width='2'/>"
            f"<line x1='{x}' y1='{y}' x2='{x+16}' y2='{y-22}' stroke='{col}' stroke-width='2.5'/>"
            f"<circle cx='{x}' cy='{y}' r='3' fill='#333'/>" + t(x, y + 22, lect, 11, 'bold', col))


def TA_conc():
    o = [t(FW / 2, 22, '¿Qué concentración uso? Depende de lo que «mira» cada propiedad', 13, 'bold', MO)]
    datos = [('ΔTe y ΔTf', 'MOLALIDAD  m', 'mol de soluto', 'kg de DISOLVENTE',
              ['al calentar o enfriar el volumen', 'cambia, pero los kilos no'], 'balanza'),
             ('Π', 'MOLARIDAD  M', 'mol de soluto', 'L de DISOLUCIÓN',
              ['es una presión en un volumen,', 'como un gas: P = n·R·T/V'], 'aforado'),
             ('ΔP (presión de vapor)', 'FRACCIÓN MOLAR  x', 'mol de soluto', 'mol TOTALES',
              ['cuenta cuántas moléculas', 'de cada tipo hay arriba'], 'bolas')]
    for k, (prop, nom, num, den, why, dib) in enumerate(datos):
        x = 125 + k * 235
        o.append(f"<rect x='{x-110}' y='40' width='220' height='300' rx='10' fill='#fbf8fe' stroke='{MO}' stroke-width='1.4'/>")
        o.append(t(x, 64, prop, 13, 'bold', RO))
        o.append(t(x, 86, '↓', 14, 'bold', '#444'))
        o.append(t(x, 108, nom, 12.5, 'bold', MO))
        if dib == 'balanza':
            o.append(balanza(x, 205, '1,000 kg', None, False))
        elif dib == 'aforado':
            o.append(aforado(x, 225, 100, 'agua', None))
        else:
            for i in range(12):
                o.append(bola(x - 50 + (i % 6) * 20, 160 + (i // 6) * 20, SO if i in (3, 8) else AG, 7))
            o.append(t(x, 215, 'x = 2 / 12', 12, 'bold', '#444'))
        o.append(f"<line x1='{x-70}' y1='262' x2='{x+70}' y2='262' stroke='#333' stroke-width='1.5'/>")
        o.append(t(x, 255, num, 11.5, 'bold', '#222') + t(x, 278, den, 11.5, 'bold', '#222'))
        o.append(lineas(x, 305, why, 10.5, 'middle', '#444', '#444'))
    return fig(355, ''.join(o))


def TA_i():
    o = [t(FW / 2, 22, 'La coligativa cuenta PARTÍCULAS sueltas: cada ion cuenta uno (factor i)', 13, 'bold', MO)]
    filas = [('1 glucosa', [SO], 'no se rompe', 1), ('1 NaCl', ['#f5b7b1', '#aed6f1'], 'Na⁺ + Cl⁻', 2),
             ('1 CaCl₂', ['#f5b7b1', '#aed6f1', '#aed6f1'], 'Ca²⁺ + 2 Cl⁻', 3)]
    for k, (nom, bs, rx, i) in enumerate(filas):
        y = 70 + k * 70
        o.append(t(90, y + 5, nom, 13, 'bold', '#222'))
        o.append(f"<path d='M150 {y} L210 {y}' stroke='{MO}' stroke-width='2' marker-end='url(#pta)'/>" + t(180, y - 8, 'en agua', 9.5, 'normal', MO))
        for j, c in enumerate(bs):
            o.append(bola(250 + j * 40, y, c, 13))
        o.append(t(400, y + 5, rx, 12, 'normal', '#444', 'start'))
        o.append(t(560, y + 5, f'i = {i}', 15, 'bold', MO))
        o.append(t(640, y + 5, f'×{i}', 13, 'bold', RO))
    o.append(caja(40, 270, 640, 56, ['1 m de NaCl hace lo mismo que 2 m de glucosa:',
                                     'ΔTf = i · Kf · m = 2 · 1,86 · 1 = 3,72 °C (en vez de 1,86 °C)'], MO))
    return fig(340, ''.join(o))


def TB_canicas():
    o = [numero(16, 24, 1, 'La balanza me dice los GRAMOS'), balanza(120, 160, '3,00 g', None, True)]
    o.append(t(120, 185, 'sustancia X (no sé qué es)', 10.5, 'bold', '#444'))
    o.append(flecha(200, 120, 260, 120))
    o.append(numero(262, 24, 2, 'La coligativa me dice los MOLES'))
    o.append(vaso(330, 170, 110, 110, '#d8eefa', .7, [('X', 'r'), ('X', 'r'), ('H₂O', 'e')], etiqueta=['en 100 g de agua']))
    o.append(termometro(410, 60, 150, 110, '−0,310 °C'))
    o.append(lineas(505, 70, ['m = ΔTf / Kf = 0,310 / 1,86', '   = 0,1667 mol/kg', 'mol = 0,1667 · 0,100 kg', '     = 0,01667 mol'], 11.5, 'start', '#222', RO))
    o.append(numero(16, 225, 3, 'Divido: gramos ÷ moles = lo que pesa UN mol'))
    o.append(caja(40, 245, 640, 60, ['M = 3,00 g / 0,01667 mol = 180 g/mol',
                                     '¡es la glucosa! (C₆H₁₂O₆ = 180)'], MO))
    o.append(t(FW / 2, 330, 'Como un saco de canicas: peso el saco, cuento las canicas → peso de una canica', 11.5, 'bold', '#444'))
    return fig(345, ''.join(o))


def TC_portero():
    o = [numero(16, 24, 1, 'En el vaso hay dos solutos mezclados')]
    import random
    rnd = random.Random(5)
    o.append(f"<rect x='40' y='50' width='300' height='170' rx='8' fill='#eef6fc' stroke='{GLASS}' stroke-width='1.8'/>")
    pos = [(70 + (k % 7) * 40, 80 + (k // 7) * 40) for k in range(28)]
    rnd.shuffle(pos)
    for k in range(4):   # 4 sacarosa
        o.append(bola(*pos[k], SO, 10))
    for k in range(3):   # 3 NaCl -> 6 iones separados
        x, y = pos[4 + 2 * k]
        o.append(bola(x, y, '#f5b7b1', 9) + t(x, y + 4, '+', 10, 'bold'))
        x, y = pos[5 + 2 * k]
        o.append(bola(x, y, '#aed6f1', 9) + t(x, y + 4, '−', 10, 'bold'))
    o.append(rotulo(190, 245, ['4 sacarosa + 3 NaCl', '= 4 + 3·2 = 10 partículas'], 11.5))
    o.append(numero(370, 24, 2, 'La coligativa es un portero que cuenta cabezas'))
    o.append(lineas(380, 70, ['No sabe quién es quién:', 'solo ve 10 partículas.', '',
                              'partículas = i₁·n₁ + i₂·n₂', '          = 1·4 + 2·3 = 10'], 12, 'start', '#222', RO))
    o.append(caja(370, 175, 320, 60, ['Dos incógnitas → dos pistas:', 'balanza (g) + coligativa (partículas)'], MO))
    o.append(bola(60, 290, SO, 8) + t(74, 294, 'sacarosa (i = 1)', 11, 'normal', '#222', 'start')
             + bola(210, 290, '#f5b7b1', 8) + bola(228, 290, '#aed6f1', 8) + t(242, 294, 'NaCl → Na⁺ + Cl⁻ (i = 2)', 11, 'normal', '#222', 'start'))
    return fig(310, ''.join(o))


def TD_puerta():
    o = [t(FW / 2, 22, '10 NaCl en el agua: ¿cuántas partículas «ve» la coligativa?', 13, 'bold', MO)]
    for k, (tit, pares, col) in enumerate((('En el papel (ideal)', 0, VE), ('Concentrada (real)', 3, RO))):
        x0 = 40 + k * 350
        o.append(numero(x0 - 20 + 10, 52, k + 1, tit))
        o.append(f"<rect x='{x0}' y='70' width='300' height='170' rx='8' fill='#eef6fc' stroke='{GLASS}' stroke-width='1.8'/>")
        n = 0
        for p in range(10):
            cx = x0 + 35 + (p % 5) * 58
            cy = 110 + (p // 5) * 80
            if p < pares:
                o.append(bola(cx - 9, cy, '#f5b7b1', 10) + bola(cx + 9, cy, '#aed6f1', 10))
                o.append(f"<ellipse cx='{cx}' cy='{cy}' rx='24' ry='16' fill='none' stroke='{MO}' stroke-dasharray='4 3' stroke-width='1.8'/>")
                n += 1
            else:
                o.append(bola(cx - 12, cy - 14, '#f5b7b1', 10) + bola(cx + 12, cy + 14, '#aed6f1', 10))
                n += 2
        o.append(t(x0 + 150, 265, f'{n} partículas → i = {n/10:.1f}'.replace('.', ','), 13, 'bold', col))
    o.append(caja(40, 285, 640, 76, ['Par iónico: un + y un − que van juntos → cuentan como UNO',
                                     'más concentrado o iones con más carga (Mg²⁺, SO₄²⁻) → más parejas → i más pequeño',
                                     'por eso el i medido (1,87 para NaCl 0,10 m) es menor que el ideal (2)'], MO))
    return fig(375, ''.join(o))


def TD_acido():
    o = [t(FW / 2, 22, 'Ácido débil: solo se rompen ALGUNAS moléculas (ejemplo: 10 HA, se rompe 1)', 13, 'bold', MO)]
    o.append(f"<rect x='40' y='45' width='380' height='150' rx='8' fill='#eef6fc' stroke='{GLASS}' stroke-width='1.8'/>")
    for p in range(9):
        cx, cy = 80 + (p % 5) * 70, 85 + (p // 5) * 65
        o.append(bola(cx - 8, cy, '#d5dbdb', 10) + bola(cx + 8, cy, '#f5b7b1', 7) + t(cx, cy + 24, 'HA', 9.5, 'bold', '#555'))
    o.append(bola(385, 135, '#f5b7b1', 8) + t(385, 158, 'H⁺', 10, 'bold', RO) + bola(355, 175, '#d5dbdb', 10) + t(330, 180, 'A⁻', 10, 'bold', RO))
    o.append(lineas(450, 60, ['Partículas:', '9 HA enteras', '+ 1 H⁺ + 1 A⁻', '= 11 (no 10, ni 20)', '', 'α = 1/10 = 0,10', 'i = 1 + α = 1,10'], 12.5, 'start', '#222', RO))
    o.append(caja(40, 215, 640, 56, ['Con concentraciones: c − x enteras + x + x = c + x partículas',
                                     'Cuánto se rompe (x) lo dice la Ka del ácido'], MO))
    return fig(285, ''.join(o))


def TE_patio():
    o = [t(FW / 2, 22, 'Mitad A (volátil, azul) y mitad B (poco volátil, rojo) · P⁰ de A = 100 y P⁰ de B = 40 mmHg', 12.5, 'bold', MO)]
    o.append(matraz_cerrado(150, 260, 9, 9, 5, 2, ['líquido: 50 % A · 50 % B', 'vapor: 5 A y 2 B → 71 % A'], None))
    o.append(lineas(300, 70, ['1) Raoult, cada uno en el líquido:', '   P(A) = 0,5 · 100 = 50 mmHg', '   P(B) = 0,5 · 40 = 20 mmHg'], 12, 'start', '#222', RO))
    o.append(lineas(300, 140, ['2) Dalton, la total:', '   P = 50 + 20 = 70 mmHg'], 12, 'start', '#222', RO))
    o.append(lineas(300, 195, ['3) El vapor:', '   y(A) = 50 / 70 = 0,71'], 12, 'start', '#222', RO))
    o.append(caja(40, 310, 640, 56, ['El vapor es MÁS RICO en el volátil que el líquido (71 % frente a 50 %)',
                                     'como niños inquietos y tranquilos: por la puerta salen más inquietos'], MO))
    o.append(bola(60, 390, AZ, 6) + t(72, 394, 'A (se escapa fácil)', 11, 'normal', '#222', 'start') + bola(240, 390, RO, 6) + t(252, 394, 'B (le cuesta escapar)', 11, 'normal', '#222', 'start'))
    return fig(405, ''.join(o))


def TF_fiesta():
    o = [t(FW / 2, 22, 'Misma mezcla, tres posibilidades: ¿cuánto se escapa al vapor?', 13, 'bold', MO)]
    casos = [('Ideal', 'A–B igual que A–A y B–B', 'P = Raoult (70)', 'ΔHsol ≈ 0', 5, 2, AZ),
             ('Se atraen MÁS', 'adhesión > cohesión', 'P < Raoult (60)', 'ΔHsol < 0 · se calienta', 3, 1, VE),
             ('Se atraen MENOS', 'cohesión > adhesión', 'P > Raoult (85)', 'ΔHsol > 0 · se enfría', 7, 3, RO)]
    for k, (tit, f, p, h, va, vb, col) in enumerate(casos):
        x = 125 + k * 235
        o.append(t(x, 52, tit, 13, 'bold', col))
        o.append(matraz_cerrado(x, 230, 9, 9, va, vb, None, None))
        if k:
            for j in range(4):
                xx = x - 50 + j * 30
                o.append(f"<line x1='{xx}' y1='194' x2='{xx+14}' y2='194' stroke='{col}' stroke-width='2.5'/>" if k == 1 else
                         f"<line x1='{xx}' y1='190' x2='{xx+6}' y2='198' stroke='{col}' stroke-width='1.2' stroke-dasharray='2 2'/>")
        o.append(rotulo(x, 252, [f, p, h], 11, 'middle', '#222', col))
    o.append(caja(40, 310, 640, 56, ['Como una fiesta: si la gente se cae bien mezclada, se va menos a casa (menos vapor)',
                                     'si se caen mal, se va más (más vapor)'], MO))
    return fig(380, ''.join(o))


def TG_pelicula():
    o = [t(FW / 2, 22, 'Vaso 1: 0,1 mol de azúcar en 100 g de agua (1 m) · Vaso 2: 0,1 mol en 200 g (0,5 m)', 12.5, 'bold', MO)]
    frames = [('Al principio', 100, 200, '1 m', '0,5 m', 'el 2 (diluido) tiene más P vapor'),
              ('El agua viaja', 130, 170, '0,77 m', '0,59 m', 'sale del 2, entra en el 1'),
              ('Equilibrio', 150, 150, '0,67 m', '0,67 m', 'misma concentración: para')]
    for k, (tit, a1, a2, c1, c2, nota) in enumerate(frames):
        x0 = 20 + k * 235
        o.append(numero(x0 + 10, 52, k + 1, tit))
        o.append(f"<path d='M{x0+5} 230 V100 Q{x0+5} 70 {x0+40} 68 H{x0+180} Q{x0+215} 70 {x0+215} 100 V230' fill='#fbfdff' stroke='{GLASS}' stroke-width='1.6'/>")
        o.append(f"<line x1='{x0}' y1='230' x2='{x0+220}' y2='230' stroke='#555' stroke-width='2.5'/>")
        for j, (ag, c, col) in enumerate(((a1, c1, '#9cc3e6'), (a2, c2, '#cfe3f7'))):
            xc = x0 + 60 + j * 100
            hh = ag * .55
            o.append(f"<rect x='{xc-32}' y='{228-hh}' width='64' height='{hh}' fill='{col}'/>")
            o.append(f"<path d='M{xc-34} 120 V228 H{xc+34} V120' fill='none' stroke='{GLASS}' stroke-width='1.5'/>")
            o.append(t(xc, 248, f'{ag} g', 10.5, 'bold', '#444') + t(xc, 262, c, 10.5, 'bold', RO))
        if k < 2:
            o.append(flecha(x0 + 150, 105, x0 + 70, 105, None, 18, AZ))
        o.append(t(x0 + 110, 285, nota, 10.5, 'bold', MO))
    o.append(caja(40, 305, 640, 56, ['Igualo concentraciones: 0,1 / (100 + w) = 0,1 / (200 − w) → w = 50 g',
                                     'Solo se mueve el AGUA (los azúcares se quedan en su vaso)'], MO))
    return fig(375, ''.join(o))


for _k, _f in (('TA_idea', TA_idea), ('TA_cuatro', TA_cuatro), ('TA_conc', TA_conc), ('TA_i', TA_i),
               ('TB_canicas', TB_canicas), ('TC_portero', TC_portero), ('TD_puerta', TD_puerta), ('TD_acido', TD_acido),
               ('TE_patio', TE_patio), ('TF_fiesta', TF_fiesta), ('TG_pelicula', TG_pelicula)):
    D[_k] = _f
