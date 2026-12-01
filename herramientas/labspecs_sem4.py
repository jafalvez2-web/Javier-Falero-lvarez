"""Dibujos del Seminario 4 (Temas 8 y 9), grupo A, con el estilo de lab2.py."""
import math
from lab2 import *

D = {}


def chip(x, y, t, fondo='#eef3fb', borde='#4f86c2', tc='#1d1d1d', size=10):
    w = 12 + 6.4 * len(t)
    return (f"<rect x='{x-w/2}' y='{y-11}' width='{w}' height='22' rx='11' fill='{fondo}' stroke='{borde}' stroke-width='1.3'/>"
            + texto(x, y + 4, t, size, 'bold', tc))


def termometro(x, ytop, ybot, nivel, lectura):
    o = [f"<rect x='{x-5}' y='{ytop}' width='10' height='{ybot-ytop}' rx='5' fill='white' stroke='{GLASS}' stroke-width='1.5'/>",
         f"<circle cx='{x}' cy='{ybot+6}' r='9' fill='#e74c3c' stroke='{GLASS}' stroke-width='1.5'/>",
         f"<rect x='{x-2.5}' y='{nivel}' width='5' height='{ybot-nivel+4}' fill='#e74c3c'/>"]
    for i in range(8):
        yy = ytop + 10 + i * (ybot - ytop - 20) / 7
        o.append(f"<line x1='{x+5}' y1='{yy}' x2='{x+10}' y2='{yy}' stroke='#7d868e'/>")
    o.append(f"<rect x='{x+14}' y='{nivel-11}' width='70' height='22' rx='4' fill='#1f2a33'/>")
    o.append(texto(x + 49, nivel + 4, lectura, 11, 'bold', '#7dfc9b'))
    return ''.join(o)


# ------------------------------------------------------------------ A1
def a1():
    o = []
    b = 250
    o.append(numero(18, 24, 1, 'La muestra'))
    o.append(vaso(110, b, 130, 140, '#d8eefa', .78, [('glicol', 'r'), ('metanol', 'r'), ('glicol', 'r'), ('metanol', 'r'), ('H₂O', 'e')]))
    o.append(rotulo(110, b + 20, ['990 g en total · 920 mL', '800 mL de agua (= 800 g)', '→ 190 g de solutos'], 10.3))
    o.append(flecha(185, 170, 245, 170, 'la enfrío'))
    # 2 crioscopia
    o.append(numero(250, 24, 2, 'Mido a qué T congela'))
    o.append(vaso(345, b, 130, 120, '#e8f4fb', .7, [('glicol', 'r'), ('metanol', 'r')]))
    o.append(termometro(345, 70, 200, 150, '−10,00 °C'))
    for dx in (-48, 42):
        o.append(f"<path d='M{345+dx-8} {b-12} l8 -12 l8 12 z' fill='#cfe9f7' stroke='#6aa9cf'/>")
    o.append(rotulo(345, b + 20, ['agua pura: 0 °C', 'con solutos: −10,00 °C', 'ΔTc = 10,00 °C'], 10.3))
    o.append(flecha(420, 170, 480, 170, 'ósmosis'))
    # 3 osmosis: tubo en U
    o.append(numero(485, 24, 3, 'Presión osmótica (25 °C)'))
    x0, yb = 520, b - 10
    o.append(f"<path d='M{x0} 90 V{yb} Q{x0} {yb+30} {x0+30} {yb+30} H{x0+110} Q{x0+140} {yb+30} {x0+140} {yb} V90' fill='none' stroke='{GLASS}' stroke-width='2'/>")
    o.append(f"<path d='M{x0+26} 90 V{yb} Q{x0+26} {yb+4} {x0+30} {yb+4} H{x0+110} Q{x0+114} {yb+4} {x0+114} {yb} V90' fill='none' stroke='{GLASS}' stroke-width='2'/>")
    o.append(f"<rect x='{x0+2}' y='150' width='22' height='{yb-150}' fill='#e8f4fb'/>")
    o.append(f"<rect x='{x0+116}' y='115' width='22' height='{yb-115}' fill='#d8eefa'/>")
    o.append(f"<path d='M{x0+2} {yb} Q{x0+2} {yb+26} {x0+30} {yb+26} H{x0+110} Q{x0+138} {yb+26} {x0+138} {yb} V{yb} H{x0+116} Q{x0+116} {yb+4} {x0+110} {yb+4} H{x0+30} Q{x0+24} {yb+4} {x0+24} {yb} Z' fill='#e3f0fb'/>")
    o.append(f"<line x1='{x0+70}' y1='{yb+4}' x2='{x0+70}' y2='{yb+30}' stroke='#7209b9' stroke-width='3' stroke-dasharray='3 2'/>")
    o.append(texto(x0 + 13, 140, 'agua', 9.5, 'bold', '#2f6fb3'))
    o.append(texto(x0 + 127, 105, 'muestra', 9.5, 'bold', '#2f6fb3'))
    o.append(f"<path d='M{x0+60} {yb+42} L{x0+86} {yb+42}' stroke='#2f6fb3' stroke-width='2' marker-end='url(#pta)'/>")
    o.append(texto(x0 + 70, yb + 58, 'el agua pasa por la membrana →', 9.5, 'bold', '#2f6fb3'))
    o.append(f"<path d='M{x0+150} 150 V117' stroke='#c0392b' stroke-width='2' marker-end='url(#pta)'/>")
    o.append(texto(x0 + 157, 140, 'Π', 14, 'bold', '#c0392b', 'start'))
    o.append(rotulo(590, b + 78, ['Π = presión que hay que hacer', 'para frenar ese paso de agua'], 10.3))
    o.append(caja(30, b + 112, 640, 74, ['Las propiedades coligativas solo cuentan PARTÍCULAS de soluto, no de qué tipo son',
                                       'ΔTc = Kc · m  → moles totales de soluto (glicol + metanol)',
                                       'masa de solutos = 190 g → con una x reparto entre los dos']))
    o.append(leyenda(180, b + 202))
    return svg(700, b + 216, ''.join(o))


D['A1'] = a1


# ------------------------------------------------------------------ A2
def embudo(x, ytop, capas):
    """embudo de decantación; capas = [(color, alto, etiqueta, chips)] de abajo arriba"""
    o = []
    w, h = 110, 150
    yb = ytop + h
    path = f"M{x-14} {ytop} H{x+14} L{x+w/2} {ytop+h*.55} Q{x+w/2} {yb} {x+10} {yb+8} V{yb+40} H{x-10} V{yb+8} Q{x-w/2} {yb} {x-w/2} {ytop+h*.55} Z"
    o.append(f"<clipPath id='cl{x}'><path d='{path}'/></clipPath>")
    y = yb + 8
    for col, alto, et, chips in capas:
        o.append(f"<rect x='{x-w/2}' y='{y-alto}' width='{w}' height='{alto}' fill='{col}' clip-path='url(#cl{x})'/>")
        o.append(texto(x - w / 2 - 6, y - alto / 2 + 4, et, 9.5, 'bold', '#333', 'end'))
        for i, (t, rol) in enumerate(chips):
            o.append(ion(x - 18 + 36 * i, y - alto / 2, t, rol))
        y -= alto
    o.append(f"<path d='{path}' fill='none' stroke='{GLASS}' stroke-width='2'/>")
    o.append(f"<rect x='{x-14}' y='{yb+18}' width='28' height='8' rx='2' fill='#2f6fb3'/>")
    o.append(f"<rect x='{x-9}' y='{ytop-12}' width='18' height='12' rx='2' fill='#6c757d'/>")
    return ''.join(o)


def a2():
    o = []
    o.append(numero(18, 24, 1, 'Antes: el I₂ está en el agua'))
    o.append(embudo(170, 70, [('#f1c27d', 70, 'agua 100 mL', [('I₂', 'r'), ('I₂', 'r')]), ('#ffffff', 30, '', [])]))
    o.append(rotulo(170, 300, ['2,54 mg de I₂ en 100 mL de agua', '(color marrón-amarillo)'], 10.3))
    o.append(flecha(250, 170, 330, 170, 'añado 10 mL|de CS₂ y agito'))
    o.append(numero(355, 24, 2, 'Después: reposo y se separan'))
    o.append(embudo(500, 70, [('#c39bd3', 26, 'CS₂ 10 mL', [('I₂', 'p'), ('I₂', 'p')]), ('#fdf5e6', 64, 'agua 100 mL', [('I₂', 'x')])]))
    o.append(rotulo(500, 300, ['el CS₂ (más denso) va abajo, violeta:', 'casi todo el I₂ se ha ido ahí'], 10.3))
    o.append(caja(30, 340, 640, 76, ['Coeficiente de reparto: K = [I₂] en CS₂ / [I₂] en agua = 420',
                                     'El I₂ «prefiere» el CS₂ 420 veces más (en concentración)',
                                     'Lo que se va al CS₂ + lo que queda en el agua = 2,54 mg (conservo la masa)']))
    o.append(leyenda(180, 434))
    return svg(700, 446, ''.join(o))


D['A2'] = a2


# ------------------------------------------------------------------ A3
def a3():
    o = []
    o.append(numero(18, 24, 1, 'La curva de presión de vapor'))
    gx0, gy0, gw, gh = 70, 290, 380, 230
    o.append(f"<line x1='{gx0}' y1='{gy0}' x2='{gx0+gw}' y2='{gy0}' stroke='#444' stroke-width='1.5' marker-end='url(#pta)'/>")
    o.append(f"<line x1='{gx0}' y1='{gy0}' x2='{gx0}' y2='{gy0-gh}' stroke='#444' stroke-width='1.5' marker-end='url(#pta)'/>")
    o.append(texto(gx0 + gw, gy0 + 18, 'T (°C)', 10.5, 'bold', '#444', 'end'))
    o.append(texto(gx0 - 6, gy0 - gh - 8, 'Pvap (mmHg)', 10.5, 'bold', '#444', 'start'))

    def P(T):
        return 120 * math.exp(-45000 / 8.314 * (1 / (T + 273.15) - 1 / 298.15))
    pts = []
    for i in range(56):
        T = 10 + i * 1.0
        X = gx0 + (T - 10) / 62 * gw
        Y = gy0 - P(T) / 1000 * gh
        pts.append(f"{X:.1f},{Y:.1f}")
    o.append(f"<polyline points='{' '.join(pts)}' fill='none' stroke='#7209b9' stroke-width='2.5'/>")
    X1, Y1 = gx0 + 15 / 62 * gw, gy0 - 120 / 1000 * gh
    X2, Y2 = gx0 + 48.7 / 62 * gw, gy0 - 760 / 1000 * gh
    o.append(f"<line x1='{gx0}' y1='{Y2}' x2='{gx0+gw}' y2='{Y2}' stroke='#c0392b' stroke-dasharray='6 4' stroke-width='1.5'/>")
    o.append(texto(gx0 + 4, Y2 - 6, '760 mmHg = presión atmosférica', 9.5, 'bold', '#c0392b', 'start'))
    o.append(f"<circle cx='{X1}' cy='{Y1}' r='5' fill='#2f6fb3'/>")
    o.append(texto(X1 + 8, Y1 + 16, '(25 °C, 120 mmHg): el dato', 9.5, 'bold', '#2f6fb3', 'start'))
    o.append(f"<circle cx='{X2}' cy='{Y2}' r='6' fill='#c0392b'/>")
    o.append(f"<line x1='{X2}' y1='{Y2}' x2='{X2}' y2='{gy0}' stroke='#c0392b' stroke-dasharray='3 3'/>")
    o.append(texto(X2, gy0 + 18, 'T de ebullición = ?', 10, 'bold', '#c0392b'))
    # 2 hervir
    o.append(numero(480, 24, 2, 'Hierve cuando…'))
    o.append(vaso(580, 240, 110, 95, '#eaf2fb', .62, [], None, None))
    o.append(burbujas(570, 205, 5, 50, 'vapor'))
    o.append(f"<line x1='525' y1='176' x2='635' y2='176' stroke='#7d868e' stroke-width='3'/>")
    o.append(mechero(580, 300))
    o.append(rotulo(580, 322, ['Pvap del líquido = Patm', '(760 mmHg): las burbujas', 'de vapor pueden salir'], 10.3))
    o.append(caja(30, 380, 640, 76, ['Evaporación = equilibrio: líquido ⇌ gas, con Kp = Pvap',
                                     "van't Hoff (T9, diap. 15): ln (K₁/K₂) = (ΔH°/R) · (1/T₂ − 1/T₁)",
                                     'K₁ = 120 mmHg = 0,1579 atm a 298,15 K · K₂ = 1 atm (hierve) a T₂ = ?']))
    return svg(700, 470, ''.join(o))


D['A3'] = a3


# ------------------------------------------------------------------ A4
def caja_eq(x, y, titulo, filas, nota, color='#f7f9fb'):
    o = [f"<rect x='{x}' y='{y}' width='190' height='160' rx='14' fill='{color}' stroke='#6c757d' stroke-width='3'/>",
         texto(x + 95, y - 10, titulo, 11, 'bold', '#7209b9'),
         texto(x + 182, y + 18, '1,000 L · 454 K', 9, 'normal', '#6c757d', 'end')]
    for i, (t, v, c) in enumerate(filas):
        o.append(chip(x + 55, y + 48 + i * 36, t, *c, size=10.5))
        o.append(texto(x + 112, y + 52 + i * 36, v, 11, 'bold', '#222', 'start'))
    o.append(rotulo(x + 95, y + 182, nota, 10))
    return ''.join(o)


def a4():
    R_ = ('#faeeda', '#ba7517')
    P_ = ('#efe9fb', '#7209b9')
    o = []
    o.append(caja_eq(20, 60, '① Al principio', [('COBr₂', '0,750 mol', R_), ('Br₂', '0', P_), ('CO', '0', P_)], ['solo COBr₂']))
    o.append(flecha(215, 140, 255, 140, 'se disocia|el 57,1 %'))
    o.append(caja_eq(260, 60, '② Equilibrio 1', [('COBr₂', '0,3218 mol', R_), ('Br₂', '0,4283 mol', P_), ('CO', '0,4283 mol', P_)], ['de aquí saco Kc = 0,570']))
    o.append(flecha(455, 140, 495, 140, '+ Br₂|(¿cuánto?)'))
    o.append(caja_eq(500, 60, '③ Equilibrio 2', [('COBr₂', '0,375 mol', R_), ('Br₂', '0,570 mol', P_), ('CO', '0,375 mol', P_)], ['α = 50 %: ha «vuelto atrás»']))
    o.append(caja(30, 280, 640, 92, ['COBr₂ (g) ⇌ Br₂ (g) + CO (g)     Kc = [Br₂][CO] / [COBr₂]',
                                     'Para que se disocie MENOS (57,1 % → 50 %) hay que añadir un producto:',
                                     'el equilibrio se va hacia la izquierda (Le Châtelier)',
                                     'La Kc no cambia (misma T): con α = 50 % despejo el Br₂ que tiene que haber']))
    return svg(700, 390, ''.join(o))


D['A4'] = a4
