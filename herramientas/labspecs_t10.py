"""Dibujos del Tema 10 (Equilibrio ácido-base), momento a momento.

Teoría (T_*), un dibujo grande por tipo (TA_*…TD_*) y una «película» por problema (P10-*):
qué iones hay en el vaso en cada momento, contados en proporción a los moles.
Las curvas de valoración se calculan de verdad (balance de cargas resuelto numéricamente).
Uso: build_t10_planteamientos.py los escribe en img/t10_*.svg
"""
import math, random, re
from lab2 import *

D = {}
FW = 720
AZ, RO, VE, MO, NA, GR, AM = '#2f6fb3', '#c0392b', '#0a7a3a', '#7209b9', '#e67e22', '#8a8f94', '#d4a400'
KW = 1e-14


def fig(h, c):
    return svg(FW, h, c)


def t(x, y, s, size=11.5, w='normal', c='#222', a='middle'):
    return texto(x, y, s, size, w, c, a)


def flechita(x1, y1, x2, y2, c=MO, w=2.2):
    return f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{c}' stroke-width='{w}' marker-end='url(#pta)'/>"


def momento_t(x, y, n, txt, size=11.5):
    return (f"<circle cx='{x+11}' cy='{y}' r='11' fill='{MO}'/>" + t(x + 11, y + 4.5, str(n), 12, 'bold', 'white')
            + t(x + 28, y + 4.5, txt, size, 'bold', MO, 'start'))


def _rx(t):
    """Semieje de la bolita: las fórmulas largas van con letra algo más pequeña."""
    return max(11, 3 + (3.3 if len(t) <= 7 else 2.85) * len(t))


def ion_i(x, y, t, rol):
    f, s, tc = ION.get(rol, ION['n'])
    r = _rx(t)
    fs = 9 if len(t) <= 7 else 8
    return (f"<ellipse cx='{x}' cy='{y}' rx='{r:.1f}' ry='10' fill='{f}' stroke='{s}' stroke-width='1'/>"
            f"<text x='{x}' y='{y+3.5}' text-anchor='middle' font-size='{fs}' font-weight='bold' fill='{tc}' {FONT}>{esc(t)}</text>")


def _filas(w, items, seed=1):
    """Coloca TODAS las bolitas en filas (cada una con su ancho). Devuelve [[(texto, rol, ancho)], ...]."""
    bolas = [(s, r) for s, n, r in items for _ in range(n)]
    rnd = random.Random(seed)
    rnd.shuffle(bolas)
    util = w - 14
    filas, fila, ancho = [], [], 0
    for s, r in bolas:
        bw = 2 * _rx(s) + 5
        if fila and ancho + bw > util:
            filas.append(fila); fila, ancho = [], 0
        fila.append((s, r, bw)); ancho += bw
    if fila:
        filas.append(fila)
    return filas


def alto_vaso(w, items, seed=1):
    return len(_filas(w, items, seed)) * 23 + 30


def vaso_i(x, y, w, h, items, liq='agua', seed=1):
    """Vaso (x, y = esquina sup. izq.) con TODAS las bolitas, sin solaparse. items = [(texto, n, rol)]"""
    o = [f"<path d='M{x} {y} L{x+4} {y+h-8} Q{x+5} {y+h} {x+14} {y+h} L{x+w-14} {y+h} Q{x+w-5} {y+h} {x+w-4} {y+h-8} L{x+w} {y}' fill='white' stroke='{GLASS}' stroke-width='2.2'/>",
         f"<path d='M{x+3} {y+16} L{x+5} {y+h-8} Q{x+6} {y+h-2} {x+14} {y+h-2} L{x+w-14} {y+h-2} Q{x+w-6} {y+h-2} {x+w-5} {y+h-8} L{x+w-3} {y+16} Z' fill='{LIQ.get(liq, liq)}' opacity='.85'/>"]
    filas = _filas(w, items, seed)
    if not filas:
        return ''.join(o)
    rnd = random.Random(seed + 7)
    ch = min(23, (h - 26) / len(filas))
    y0 = y + 20 + ((h - 26) - ch * len(filas)) / 2
    for j, fila in enumerate(filas):
        ancho = sum(b for _, _, b in fila)
        libre = (w - 14) - ancho
        sep = libre / (len(fila) + 1)
        cx = x + 7 + sep
        for s, r, bw in fila:
            px = cx + bw / 2 + rnd.uniform(-min(2, sep / 3), min(2, sep / 3))
            py = y0 + ch / 2 + j * ch + rnd.uniform(-1.5, 1.5)
            o.append(ion_i(round(px, 1), round(py, 1), s, r))
            cx += bw + sep
    return ''.join(o)


def peli(frames, titulo=None, w=None, h=150, etiquetas=None, caja_final=None, color_caja=VE, top=None, seed=3):
    """frames = [(título, items, [pies], liq)]; flechas con etiquetas 'línea1|línea2' entre fotogramas."""
    n = len(frames)
    w = w or {1: 300, 2: 230, 3: 180, 4: 150}[n]
    gap = (FW - 20 - n * w) / max(n - 1, 1)
    o = []
    y0 = 10
    if titulo:
        for q, l in enumerate(titulo.split('|')):
            o.append(t(FW / 2, 20 + 16 * q, l, 12, 'bold', MO if q == 0 else '#333'))
        y0 = 16 * len(titulo.split('|')) + 10
    top = top or y0 + 40
    h = max([h] + [alto_vaso(w, fr[1], seed + i) for i, fr in enumerate(frames)])
    for i, fr in enumerate(frames):
        tit, items, pies = fr[:3]
        liq = fr[3] if len(fr) > 3 else 'agua'
        x = 10 + i * (w + gap)
        o.append(momento_t(x, top - 24, i + 1, tit, 11 if len(tit) > 22 else 11.5))
        o.append(vaso_i(x, top, w, h, items, liq, seed + i))
        for q, l in enumerate(pies):
            o.append(t(x + w / 2, top + h + 18 + q * 15, l, 10.5, 'bold' if q == 0 else 'normal', MO if q == 0 else '#222'))
        if i < n - 1:
            ax = x + w + 5
            o.append(flechita(ax, top + h / 2, ax + gap - 10, top + h / 2))
            if etiquetas and etiquetas[i]:
                ls = etiquetas[i].split('|')
                # si la reacción no cabe en el hueco entre vasos, se parte por la flecha y se achica la letra
                if any(len(l) * 5.6 > gap + 20 for l in ls):
                    ls = [p for l in ls for p in (l.replace('→', '→|').split('|') if '→' in l else [l])]
                    ls = [l.strip() for l in ls if l.strip()]
                if any(len(l) * 0.64 * 8 > gap + 2 for l in ls):
                    ls = [x for l in ls for x in (l.replace(' + ', ' +|').split('|') if len(l) * 0.64 * 8 > gap + 2 else [l])]
                fs = 10
                while fs > 7 and any(len(l) * 0.64 * fs > gap + 2 for l in ls):
                    fs -= 0.5
                for q, l in enumerate(ls):
                    o.append(t(ax + (gap - 5) / 2, top + h / 2 - 10 - (fs + 3) * (len(ls) - 1 - q), l, fs, 'bold', MO))
    yb = top + h + 14 + 15 * max(len(f[2]) for f in frames)
    o.append(leyenda(40, yb + 6))
    yb += 20
    if caja_final:
        hh = 20 + 17 * len(caja_final)
        o.append(caja(30, yb, FW - 60, hh, caja_final, color_caja, '#f2fbf2' if color_caja == VE else '#f6effb'))
        yb += hh + 4
    return ''.join(o), yb + 8


def P(frames, **kw):
    c, h = peli(frames, **kw)
    return lambda: fig(h, c)


# ---------------------------------------------------------------- pH exacto (para las curvas)
def alfas(h, pKas):
    Ks = [10 ** -p for p in pKas]
    terms, prod = [], 1.0
    n = len(Ks)
    for k in range(n + 1):
        terms.append(prod * h ** (n - k))
        if k < n:
            prod *= Ks[k]
    s = sum(terms)
    return [x / s for x in terms]


def ph_exacto(cat, an, sistemas):
    """cat, an = iones fuertes (M de carga). sistemas = [(C, pKas, z0)], z0 = carga de la forma más protonada."""
    def f(lh):
        h = 10 ** lh
        q = cat + h - an - KW / h
        for C, pKas, z0 in sistemas:
            a = alfas(h, pKas)
            q += C * sum(ak * (z0 - k) for k, ak in enumerate(a))
        return q
    lo, hi = -15.0, 1.5
    for _ in range(80):
        m = (lo + hi) / 2
        if f(m) > 0:
            hi = m
        else:
            lo = m
    return -(lo + hi) / 2


def curva(x0, y0, wpx, hpx, Vmax, fn, puntos, xl='V añadido (mL)', paso=None, color=AZ, zonas=()):
    """Dibuja pH (0-14) frente a V. fn(V) -> pH. puntos = [(V, pH, 'etiqueta', dx, dy)]"""
    sx = wpx / Vmax
    sy = hpx / 14
    o = [f"<rect x='{x0}' y='{y0-hpx}' width='{wpx}' height='{hpx}' fill='#fcfcfe' stroke='#ddd'/>"]
    for z in zonas:          # (V1, V2, color, texto)
        o.append(f"<rect x='{x0+z[0]*sx:.1f}' y='{y0-hpx}' width='{(z[1]-z[0])*sx:.1f}' height='{hpx}' fill='{z[2]}' opacity='.35'/>")
        o.append(t(x0 + (z[0] + z[1]) / 2 * sx, y0 - hpx + 13, z[3], 9.5, 'bold', '#555'))
    for p in range(0, 15, 2):
        y = y0 - p * sy
        o.append(f"<line x1='{x0-4}' y1='{y:.1f}' x2='{x0}' y2='{y:.1f}' stroke='#444'/>" + t(x0 - 8, y + 4, str(p), 9.5, 'normal', '#444', 'end'))
        if p:
            o.append(f"<line x1='{x0}' y1='{y:.1f}' x2='{x0+wpx}' y2='{y:.1f}' stroke='#eee'/>")
    paso = paso or Vmax / 10
    v = 0
    while v <= Vmax + 1e-9:
        x = x0 + v * sx
        o.append(f"<line x1='{x:.1f}' y1='{y0}' x2='{x:.1f}' y2='{y0+4}' stroke='#444'/>" + t(x, y0 + 15, f'{v:g}'.replace('.', ','), 9.5, 'normal', '#444'))
        v += paso
    o.append(f"<line x1='{x0}' y1='{y0}' x2='{x0+wpx}' y2='{y0}' stroke='#444' stroke-width='1.4'/>")
    o.append(f"<line x1='{x0}' y1='{y0}' x2='{x0}' y2='{y0-hpx}' stroke='#444' stroke-width='1.4'/>")
    o.append(t(x0 + wpx / 2, y0 + 31, xl, 10.5, 'bold', '#444'))
    o.append(t(x0 - 26, y0 - hpx / 2, 'pH', 11, 'bold', '#444'))
    pts = []
    N = 400
    for i in range(N + 1):
        V = Vmax * i / N
        pts.append(f'{x0 + V*sx:.1f},{y0 - min(14, max(0, fn(V)))*sy:.1f}')
    o.append(f"<polyline points='{' '.join(pts)}' fill='none' stroke='{color}' stroke-width='2.6'/>")
    for V, pH, lab, dx, dy in puntos:
        x, y = x0 + V * sx, y0 - pH * sy
        o.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='5' fill='{RO}' stroke='white' stroke-width='1.2'/>")
        for q, l in enumerate(lab.split('|')):
            o.append(t(x + dx, y + dy + q * 13, l, 10, 'bold' if q == 0 else 'normal', RO if q == 0 else '#222', 'start' if dx >= 0 else 'end'))
    return ''.join(o)


def escala(x, y, w, marcas, titulo=None):
    """Barra de pH 0-14 con colores. marcas = [(pH, 'texto', arriba?)]"""
    o = []
    for i in range(14):
        r = int(225 - i * 5) if i < 7 else int(120 - (i - 7) * 10)
        col = ['#e74c3c', '#e95d3c', '#ec703d', '#ef833f', '#f29a42', '#f4b247', '#f6cb4d', '#a8d26b', '#7fc59a', '#5fb3b8', '#4f9fd0', '#4588d6', '#4a6fd2', '#5458c8'][i]
        o.append(f"<rect x='{x + i*w/14:.1f}' y='{y}' width='{w/14+.5:.1f}' height='22' fill='{col}'/>")
    for p in range(15):
        o.append(t(x + p * w / 14, y + 36, str(p), 10, 'bold', '#333'))
    for p, s, up in marcas:
        xx = x + p * w / 14
        if up:
            o.append(f"<line x1='{xx:.1f}' y1='{y-4}' x2='{xx:.1f}' y2='{y-14}' stroke='#333'/>")
            for q, l in enumerate(s.split('|')[::-1]):
                o.append(t(xx, y - 18 - q * 13, l, 10, 'bold' if q == len(s.split('|')) - 1 else 'normal', '#222'))
        else:
            o.append(f"<line x1='{xx:.1f}' y1='{y+42}' x2='{xx:.1f}' y2='{y+50}' stroke='#333'/>")
            for q, l in enumerate(s.split('|')):
                o.append(t(xx, y + 62 + q * 13, l, 10, 'bold' if q == 0 else 'normal', '#222'))
    return ''.join(o)


# ================================================================ TEORÍA
def T_bronsted():
    o = [numero(16, 22, 1, 'Brønsted: el ácido DA un H⁺ (un protón) y la base lo COGE (diap. 5-6)')]
    # HA + H2O
    y = 90
    o.append(ion(80, y, 'HA', 'r') + t(120, y + 5, '+', 16, 'bold') + ion(160, y, 'H₂O', 'n'))
    o.append(flechita(205, y, 285, y) + t(245, y - 12, 'pasa un H⁺', 10.5, 'bold', MO))
    o.append(ion(320, y, 'A⁻', 'p') + t(375, y + 5, '+', 16, 'bold') + ion(435, y, 'H₃O⁺', 'p'))
    o.append(f"<path d='M86 {y-14} C110 {y-55} 150 {y-55} 160 {y-14}' fill='none' stroke='{RO}' stroke-width='1.8' stroke-dasharray='4 3' marker-end='url(#pta)'/>")
    o.append(t(123, y - 48, 'H⁺', 11, 'bold', RO))
    o.append(rotulo(80, y + 30, ['ácido', 'da el H⁺'], 10.5) + rotulo(160, y + 30, ['base', 'lo coge'], 10.5))
    o.append(rotulo(315, y + 30, ['base conjugada', 'del HA'], 10.5) + rotulo(440, y + 30, ['ácido conjugado', 'del agua'], 10.5))
    # pares
    o.append(f"<path d='M80 {y+62} V{y+78} H320 V{y+62}' fill='none' stroke='{VE}' stroke-width='1.6'/>" + t(200, y + 94, 'par conjugado 1: HA / A⁻ (se diferencian en un H⁺)', 10.5, 'bold', VE))
    o.append(f"<path d='M160 {y+62} V{y+104} H435 V{y+62}' fill='none' stroke='{AZ}' stroke-width='1.6'/>" + t(298, y + 120, 'par conjugado 2: H₃O⁺ / H₂O', 10.5, 'bold', AZ))
    # base: NH3
    x0 = 480
    o.append(t(x0 + 110, 60, 'Con una base, al revés:', 11.5, 'bold', MO))
    o.append(ion(x0 + 20, 95, 'NH₃', 'r') + t(x0 + 50, 100, '+', 14, 'bold') + ion(x0 + 80, 95, 'H₂O', 'n'))
    o.append(flechita(x0 + 108, 95, x0 + 140, 95))
    o.append(ion(x0 + 170, 95, 'NH₄⁺', 'p') + t(x0 + 198, 100, '+', 14, 'bold') + ion(x0 + 222, 95, 'OH⁻', 'p'))
    o.append(rotulo(x0 + 110, 135, ['el AGUA da el H⁺ al NH₃', 'el agua hace de ácido con una base', 'y de base con un ácido: ANFÓTERA'], 10.5))
    o.append(caja(30, 238, FW - 60, 58, ['Ácido = da H⁺   ·   Base = coge H⁺   ·   siempre van por parejas',
                                         'Cuanto más fuerte es un ácido, más débil es su base conjugada (diap. 11)'], MO))
    return fig(306, ''.join(o))


D['T_bronsted'] = T_bronsted


def T_escala():
    o = [numero(16, 22, 2, 'El agua y la escala de pH (diap. 8-10)')]
    o.append(ion(80, 70, 'H₂O', 'n') + t(110, 75, '+', 14, 'bold') + ion(140, 70, 'H₂O', 'n'))
    o.append(t(186, 75, '⇌', 18, 'bold', MO))
    o.append(ion(230, 70, 'H₃O⁺', 'p') + t(262, 75, '+', 14, 'bold') + ion(292, 70, 'OH⁻', 'p'))
    o.append(t(340, 75, 'Kw = [H₃O⁺]·[OH⁻] = 1,0·10⁻¹⁴ (25 °C)', 11.5, 'bold', '#222', 'start'))
    o.append(t(340, 93, 'en agua pura: [H₃O⁺] = [OH⁻] = 10⁻⁷ M → pH = 7', 10.5, 'normal', '#333', 'start'))
    o.append(escala(60, 160, 600, [(1, 'HCl 0,1 M|[H₃O⁺] = 10⁻¹', True), (2.9, 'vinagre|≈ 2,9', True), (7, 'agua pura|10⁻⁷', True),
                                   (7.4, 'sangre|7,4', False), (11.1, 'NH₃ 0,1 M|≈ 11,1', True), (13, 'NaOH 0,1 M|[OH⁻] = 10⁻¹', True),
                                   (3.5, '← ÁCIDO|más H₃O⁺', False), (10.5, 'BÁSICO →|más OH⁻', False)]))
    o.append(caja(30, 262, FW - 60, 76, ['pH = −log [H₃O⁺]    pOH = −log [OH⁻]    pH + pOH = 14',
                                         'Cada unidad de pH es ×10 de H₃O⁺: pH 3 tiene 10 veces más H₃O⁺ que pH 4',
                                         'Ejemplo: [H₃O⁺] = 2·10⁻³ M → pH = −log(0,002) = 2,70'], MO))
    return fig(350, ''.join(o))


D['T_escala'] = T_escala


def T_fuerza():
    o = [t(FW / 2, 18, 'Fuerte o débil: ¿cuántas moléculas se rompen? (10 HA en cada vaso)', 12, 'bold', MO)]
    o.append(t(165, 52, 'ÁCIDO FUERTE (HCl): se rompen TODAS', 11, 'bold', RO))
    o.append(vaso_i(40, 62, 250, 150, [('H₃O⁺', 10, 'p'), ('Cl⁻', 10, 'e')], 'acido', 2))
    o.append(rotulo(165, 232, ['[H₃O⁺] = c (lo que puse)', 'reacción → (una sola flecha)', 'HCl, HBr, HI, HNO₃, H₂SO₄ (1.er H), HClO₄'], 10.5))
    o.append(t(545, 52, 'ÁCIDO DÉBIL (acético): se rompen POCAS', 11, 'bold', VE))
    o.append(vaso_i(420, 62, 250, 150, [('HA', 9, 'r'), ('A⁻', 1, 'p'), ('H₃O⁺', 1, 'p')], 'acido', 4))
    o.append(rotulo(545, 232, ['casi todo sigue como HA', 'equilibrio ⇌ con su Ka', 'Ka pequeña → más débil'], 10.5))
    o.append(caja(30, 290, FW - 60, 76, ['Ka = [A⁻][H₃O⁺] / [HA]      Kb = [HB⁺][OH⁻] / [B]      Ka · Kb = Kw',
                                         'Ejemplo: acético 0,10 M (Ka = 1,8·10⁻⁵) → x = √(1,8·10⁻⁶) = 1,34·10⁻³ M → pH 2,87',
                                         'solo se ha roto el 1,3 % (α = x / c)'], MO))
    return fig(378, ''.join(o))


D['T_fuerza'] = T_fuerza


def T_hidrolisis():
    o = [t(FW / 2, 18, '¿Qué pH tiene una sal? Mira de dónde viene cada ion (diap. 19-20)', 12, 'bold', MO)]
    casos = [('NaCl', 'Na⁺ y Cl⁻: vienen de fuertes', 'no hacen nada', 'NEUTRA (pH 7)', 'agua', [('Na⁺', 4, 'e'), ('Cl⁻', 4, 'e')]),
             ('CH₃COONa', 'CH₃COO⁻ viene de un ácido débil', 'coge H⁺ del agua → OH⁻', 'BÁSICA', 'base', [('Na⁺', 3, 'e'), ('CH₃COO⁻', 3, 'r'), ('OH⁻', 1, 'p')]),
             ('NH₄Cl', 'NH₄⁺ viene de una base débil', 'da H⁺ al agua → H₃O⁺', 'ÁCIDA', 'acido', [('Cl⁻', 3, 'e'), ('NH₄⁺', 3, 'r'), ('H₃O⁺', 1, 'p')]),
             ('NH₄CN', 'los dos vienen de débiles', 'gana el que tenga la K mayor', 'compara Ka y Kb', 'gris', [('NH₄⁺', 3, 'r'), ('CN⁻', 3, 'r')])]
    for i, (sal, l1, l2, res, liq, its) in enumerate(casos):
        x = 12 + i * 177
        o.append(t(x + 80, 50, sal, 12, 'bold', MO))
        o.append(vaso_i(x + 10, 60, 150, 110, its, liq, 5 + i))
        o.append(rotulo(x + 85, 192, [res, l1, l2], 10))
    o.append(caja(30, 250, FW - 60, 76, ['El ion que viene de un débil reacciona con el agua (hidrólisis)',
                                         'NH₄⁺: Ka = Kw / Kb(NH₃) = 10⁻¹⁴/1,8·10⁻⁵ = 5,6·10⁻¹⁰ (pKa + pKb = 14)',
                                         'Y se calcula igual que un ácido (o una base) débil'], MO))
    return fig(338, ''.join(o))


D['T_hidrolisis'] = T_hidrolisis


def T_lewis():
    o = [t(FW / 2, 18, 'Lewis: la base DA un par de electrones y el ácido lo ACEPTA (diap. 21-22)', 12, 'bold', MO)]
    y = 110
    # BF3
    o.append(t(120, y + 6, 'BF₃', 20, 'bold', AZ) + t(120, y + 34, 'al B le falta un par', 10.5, 'normal', '#333'))
    o.append(f"<rect x='150' y='{y-10}' width='18' height='18' rx='3' fill='none' stroke='{RO}' stroke-dasharray='3 2'/>")
    o.append(t(159, y + 20, 'hueco', 9.5, 'bold', RO))
    o.append(t(300, y + 6, ':NH₃', 20, 'bold', VE) + t(300, y + 34, 'el N tiene un par libre', 10.5, 'normal', '#333'))
    o.append(f"<path d='M276 {y-14} C240 {y-50} 190 {y-50} 165 {y-14}' fill='none' stroke='{MO}' stroke-width='2' marker-end='url(#pta)'/>")
    o.append(t(222, y - 46, 'el par', 10.5, 'bold', MO))
    o.append(flechita(360, y, 420, y))
    o.append(t(540, y + 6, 'F₃B ← NH₃', 20, 'bold', '#222') + t(540, y + 34, 'aducto (enlace covalente coordinado)', 10.5, 'normal', '#333'))
    o.append(rotulo(120, y + 62, ['ÁCIDO de Lewis', 'acepta el par'], 11) + rotulo(300, y + 62, ['BASE de Lewis', 'da el par'], 11))
    o.append(caja(30, 222, FW - 60, 94, ['Ácidos de Lewis: les faltan electrones o tienen sitio libre',
                                         'BF₃, AlCl₃, FeCl₃, cationes metálicos (Cu²⁺, Fe³⁺, Al³⁺…), H⁺',
                                         'Bases de Lewis: tienen pares solitarios: NH₃, H₂O, OH⁻, F⁻, Cl⁻, aminas',
                                         'No hace falta tener H para ser ácido: el BF₃ no tiene ningún H'], MO))
    return fig(328, ''.join(o))


D['T_lewis'] = T_lewis


def T_tampon():
    o = [t(FW / 2, 18, 'Cómo funciona un tampón: dos «esponjas», una para cada ataque (diap. 24, 28)', 12, 'bold', MO)]
    o.append(momento_t(240, 44, 1, 'Tampón: HA y A⁻ a la vez'))
    o.append(vaso_i(260, 58, 200, 120, [('HA', 5, 'r'), ('A⁻', 5, 'r'), ('Na⁺', 5, 'e')], 'verde', 2))
    o.append(flechita(255, 150, 175, 215) + t(165, 180, 'echo H₃O⁺', 10.5, 'bold', RO))
    o.append(flechita(465, 150, 545, 215) + t(560, 180, 'echo OH⁻', 10.5, 'bold', AZ))
    o.append(momento_t(10, 222, 2, 'El A⁻ se come el ácido'))
    o.append(vaso_i(30, 236, 200, 110, [('HA', 6, 'p'), ('A⁻', 4, 'r'), ('Na⁺', 5, 'e'), ('H₂O', 1, 'n')], 'verde', 3))
    o.append(t(130, 370, 'A⁻ + H₃O⁺ → HA + H₂O', 11, 'bold', '#222'))
    o.append(t(130, 386, 'pH casi igual: 5/5 → 6/4', 10.5, 'normal', '#333'))
    o.append(momento_t(470, 222, 3, 'El HA se come la base'))
    o.append(vaso_i(490, 236, 200, 110, [('HA', 4, 'r'), ('A⁻', 6, 'p'), ('Na⁺', 5, 'e'), ('H₂O', 1, 'n')], 'verde', 4))
    o.append(t(590, 370, 'HA + OH⁻ → A⁻ + H₂O', 11, 'bold', '#222'))
    o.append(t(590, 386, 'pH casi igual: 5/5 → 4/6', 10.5, 'normal', '#333'))
    o.append(caja(30, 404, FW - 60, 60, ['El H₃O⁺ o el OH⁻ que echo NO se quedan sueltos: los «come» una de las dos formas',
                                         'Solo cambia un poco el cociente [A⁻]/[HA], y el pH apenas se mueve'], VE, '#f2fbf2'))
    return fig(476, ''.join(o))


D['T_tampon'] = T_tampon


def T_intervalo():
    o = [t(FW / 2, 18, 'Henderson-Hasselbalch: el pH depende del COCIENTE base/ácido (diap. 25, 29)', 12, 'bold', MO)]
    x0, y0, w, h = 90, 250, 540, 190
    # pH = pKa + log r, r from 0.01 to 100 (log -2..2) ; pKa = 4.74 ejemplo acético
    o.append(f"<rect x='{x0 + w*1/4}' y='{y0-h}' width='{w/2}' height='{h}' fill='#d5efd9' opacity='.7'/>")
    o.append(t(x0 + w / 2, y0 - h + 14, 'zona útil: de 1/10 a 10/1 → pKa ± 1', 10.5, 'bold', VE))
    o.append(f"<line x1='{x0}' y1='{y0}' x2='{x0+w}' y2='{y0}' stroke='#444' stroke-width='1.4'/><line x1='{x0}' y1='{y0}' x2='{x0}' y2='{y0-h}' stroke='#444' stroke-width='1.4'/>")
    for k, lab in enumerate(['1/100', '1/10', '1/1', '10/1', '100/1']):
        x = x0 + k * w / 4
        o.append(f"<line x1='{x}' y1='{y0}' x2='{x}' y2='{y0+4}' stroke='#444'/>" + t(x, y0 + 16, lab, 10, 'bold', '#444'))
    o.append(t(x0 + w / 2, y0 + 34, 'cociente [A⁻] / [HA]  (base / ácido)', 10.5, 'bold', '#444'))
    for p in (2.74, 3.74, 4.74, 5.74, 6.74):
        y = y0 - (p - 2.74) / 4 * (h - 20)
        o.append(t(x0 - 8, y + 4, f'{p:.2f}'.replace('.', ','), 10, 'normal', '#444', 'end'))
    o.append(t(x0 - 50, y0 - h / 2, 'pH', 11, 'bold', '#444'))
    o.append(f"<line x1='{x0}' y1='{y0}' x2='{x0+w}' y2='{y0-(h-20)}' stroke='{AZ}' stroke-width='2.6'/>")
    xm, ym = x0 + w / 2, y0 - (h - 20) / 2
    o.append(f"<circle cx='{xm}' cy='{ym}' r='5' fill='{RO}'/>" + t(xm + 10, ym + 16, 'mitad y mitad → pH = pKa = 4,74', 10.5, 'bold', RO, 'start'))
    o.append(caja(30, 300, FW - 60, 76, ['pH = pKa + log ([base] / [ácido])      (vale igual con mmol, porque el volumen se va)',
                                         'Ejemplo acético (pKa 4,74): 10 mmol CH₃COOH + 20 mmol CH₃COO⁻ → pH = 4,74 + log 2 = 5,04',
                                         'Elige un par con pKa cerca del pH que quieres (como mucho ± 1)'], MO))
    return fig(388, ''.join(o))


D['T_intervalo'] = T_intervalo


def T_indicador():
    o = [t(FW / 2, 18, 'Un indicador es un ácido débil con color: cambia de color alrededor de su pKa (diap. 31-32)', 12, 'bold', MO)]
    o.append(ion(150, 70, 'HIn', 'n') + t(190, 75, '⇌', 18, 'bold', MO) + ion(240, 70, 'In⁻', 'p') + t(270, 75, '+ H₃O⁺', 12, 'bold', '#222', 'start'))
    o.append(t(150, 100, 'color 1 (incoloro)', 10.5, 'bold', '#555') + t(240, 100, 'color 2 (rosa)', 10.5, 'bold', '#c2185b'))
    o.append(t(560, 75, 'fenolftaleína: vira entre 8,2 y 10', 11, 'bold', '#222') + t(560, 93, '(diap. 32: 8,2 – 12, rosa intenso)', 10, 'normal', '#555'))
    o.append(escala(60, 160, 600, [(8.2, 'empieza|rosa', True), (10, 'rosa|del todo', True), (4.4, 'naranja de metilo|3,1 – 4,4', True), (7, 'pH 7', False)]))
    x = 60 + 8.2 * 600 / 14
    o.append(f"<rect x='{x}' y='156' width='{1.8*600/14}' height='30' fill='none' stroke='#c2185b' stroke-width='2.4'/>")
    o.append(caja(30, 260, FW - 60, 60, ['Se elige un indicador que cambie de color en el pH del punto de equivalencia',
                                         'Si el indicador cambia en otro pH, el «punto final» no coincide y la cuenta sale mal'], MO))
    return fig(332, ''.join(o))


D['T_indicador'] = T_indicador


def T_curvas():
    o = [t(FW / 2, 18, 'Las tres curvas de valoración (diap. 33-38): 25 mL de ácido 0,1 M con NaOH 0,1 M', 12, 'bold', MO)]
    def fuerte(V):
        return ph_exacto(0.1 * V / (25 + V), 0.1 * 25 / (25 + V), [])
    def debil(V):
        return ph_exacto(0.1 * V / (25 + V), 0, [(0.1 * 25 / (25 + V), [4.74], 0)])
    o.append(t(185, 48, 'Fuerte + fuerte (HCl)', 11, 'bold', AZ))
    o.append(curva(60, 260, 260, 190, 50, fuerte, [(25, 7, 'equivalencia|pH = 7', 8, 20)], paso=10))
    o.append(t(545, 48, 'Débil + fuerte (acético)', 11, 'bold', VE))
    o.append(curva(420, 260, 260, 190, 50, debil, [(0, debil(0), '① inicio', 8, 4), (12.5, 4.74, '② mitad: pH = pKa', 8, 18),
                                                   (25, debil(25), '③ equiv.: pH > 7', 8, 18)], paso=10, color=VE))
    o.append(caja(30, 310, FW - 60, 76, ['Fuerte-fuerte: el salto está centrado en 7 (en la equivalencia solo hay NaCl)',
                                         'Débil-fuerte: empieza más arriba, tiene un tramo plano (tampón) y la equivalencia es BÁSICA',
                                         'porque en la equivalencia solo queda la base conjugada (CH₃COO⁻), que hidroliza'], MO))
    return fig(398, ''.join(o))


D['T_curvas'] = T_curvas


# ================================================================ TIPOS
def TA_receta():
    o = [t(FW / 2, 18, '¿Qué hay en el vaso? Según eso, una fórmula u otra', 12, 'bold', MO)]
    filas = [('Ácido fuerte (HCl 0,01 M)', [('H₃O⁺', 3, 'p'), ('Cl⁻', 3, 'e')], '[H₃O⁺] = c', 'pH = 2'),
             ('Ácido débil (HA, Ka)', [('HA', 4, 'r'), ('A⁻', 1, 'p'), ('H₃O⁺', 1, 'p')], 'x² / (c − x) = Ka', 'x = [H₃O⁺]'),
             ('Base débil o sal básica (CH₃COO⁻)', [('CH₃COO⁻', 4, 'r'), ('OH⁻', 1, 'p'), ('Na⁺', 4, 'e')], 'x² / (c − x) = Kb = Kw/Ka', 'x = [OH⁻]'),
             ('Anfótero (HCO₃⁻, H₂PO₄⁻, HSO₃⁻)', [('HCO₃⁻', 4, 'r'), ('Na⁺', 4, 'e')], 'pH = (pKa1 + pKa2) / 2', 'no depende de c'),
             ('Poliprótico (H₂A)', [('H₂A', 4, 'r'), ('HA⁻', 1, 'p'), ('H₃O⁺', 1, 'p')], 'solo la 1.ª Ka da el pH', '[A²⁻] = Ka2')]
    for i, (nom, its, f1, f2) in enumerate(filas):
        y = 42 + i * 88
        o.append(t(20, y + 14, nom, 11.5, 'bold', MO, 'start'))
        o.append(vaso_i(260, y, 190, 78, its, 'agua', 9 + i))
        o.append(flechita(458, y + 40, 490, y + 40))
        o.append(t(500, y + 36, f1, 11.5, 'bold', '#222', 'start') + t(500, y + 54, f2, 10.5, 'normal', '#444', 'start'))
    return fig(42 + 5 * 88 + 6, ''.join(o))


D['TA_receta'] = TA_receta

D['TA_pelicula'] = P([('Lo que echo', [('HA', 10, 'r')], ['HA 0,10 M', 'aún no se ha roto nada']),
                      ('Se rompe un poco', [('HA', 9, 'r'), ('A⁻', 1, 'p'), ('H₃O⁺', 1, 'p')], ['cada HA que se rompe', 'da 1 A⁻ y 1 H₃O⁺']),
                      ('Equilibrio', [('HA', 9, 'r'), ('A⁻', 1, 'p'), ('H₃O⁺', 1, 'p')], ['0,10 − x · x · x', 'Ka = x² / (0,10 − x)'])],
                     titulo='Un ácido débil en agua, momento a momento (ejemplo: HA 0,10 M, Ka = 1,8·10⁻⁵)',
                     etiquetas=['HA + H₂O ⇌|A⁻ + H₃O⁺', 'hasta que|se cumple Ka'],
                     caja_final=['x = √(Ka·c) = √(1,8·10⁻⁵ · 0,10) = 1,34·10⁻³ M → pH = −log x = 2,87',
                                 'x es el 1,3 % de 0,10 → desprecio x frente a c (vale si c > 100·Ka)'])

D['TB_pelicula'] = P([('Ácido débil solo', [('HA', 5, 'r')], ['10 mmol HA']),
                      ('Su sal sola', [('A⁻', 10, 'r'), ('Na⁺', 10, 'e')], ['20 mmol NaA']),
                      ('Los junto', [('HA', 5, 'r'), ('A⁻', 10, 'r'), ('Na⁺', 10, 'e')], ['10 mmol HA + 20 mmol A⁻', 'NO reaccionan entre sí'])],
                     titulo='Mezclar un ácido débil con su base conjugada = un tampón hecho|(cada bolita = 2 mmol)',
                     etiquetas=['', 'mezclo'],
                     caja_final=['pH = pKa + log (20 / 10) = pKa + 0,30',
                                 'cuento mmol (no hace falta dividir: el volumen es el mismo para los dos)'])

D['TC_pelicula'] = P([('Ácido débil', [('HA', 10, 'r')], ['10 mmol HA']),
                      ('Echo NaOH (4 mmol)', [('HA', 10, 'r'), ('OH⁻', 4, 'x'), ('Na⁺', 4, 'e')], ['el OH⁻ ataca al HA']),
                      ('Reacciona TODO el OH⁻', [('HA', 6, 'r'), ('A⁻', 4, 'p'), ('Na⁺', 4, 'e')], ['6 mmol HA · 4 mmol A⁻', '¡ya es un tampón!'])],
                     titulo='Fabricar un tampón: ácido débil + un poco de base fuerte',
                     etiquetas=['', 'HA + OH⁻ →|A⁻ + H₂O'],
                     caja_final=['La reacción con el fuerte va hasta el final (→): se gasta el que esté en menor cantidad',
                                 'pH = pKa + log (4 / 6)   ·   si quiero un pH dado, la incógnita son los mmol de NaOH'])


def TC_mmol():
    o = [t(FW / 2, 18, 'La cuenta de mmol: antes · reacciona · después (la tabla de los problemas de tampón)', 12, 'bold', MO)]
    filas = [('', ['HA', 'OH⁻', 'A⁻'], '#444'), ('Antes', ['10', '4', '0'], '#222'), ('Reacciona', ['− 4', '− 4', '+ 4'], RO), ('Después', ['6', '0', '4'], VE)]
    for k, (nom, vals, col) in enumerate(filas):
        y = 56 + k * 24
        o.append(f"<rect x='100' y='{y-16}' width='520' height='24' fill='{'#f6effb' if k == 0 else ('#f2fbf2' if k == 3 else 'white')}' stroke='#ddd'/>")
        o.append(t(170, y, nom, 11.5, 'bold', MO))
        for j, v in enumerate(vals):
            o.append(t(320 + j * 110, y, v, 12, 'bold', col))
    o.append(caja(30, 160, FW - 60, 76, ['mmol = M × mL  (así no arrastro ceros)',
                                         'El fuerte (OH⁻ o H₃O⁺) se gasta entero si es el que menos hay',
                                         'Lo que queda en la fila «después» es lo que va a Henderson-Hasselbalch'], MO))
    return fig(248, ''.join(o))


D['TC_mmol'] = TC_mmol


def TD_pelicula():
    o = [t(FW / 2, 18, 'Valoración de 25 mL de acético 0,10 M con NaOH 0,10 M: qué hay en el matraz en cada punto', 12, 'bold', MO)]
    frames = [('Inicio', [('HA', 6, 'r')], ['V = 0', 'ácido débil solo']),
              ('Mitad', [('HA', 3, 'r'), ('A⁻', 3, 'p'), ('Na⁺', 3, 'e')], ['V = 12,5 mL', 'tampón 1:1 → pH = pKa']),
              ('Equivalencia', [('A⁻', 6, 'p'), ('Na⁺', 6, 'e')], ['V = 25 mL', 'solo la base A⁻ → pH > 7']),
              ('Exceso', [('A⁻', 6, 'p'), ('Na⁺', 8, 'e'), ('OH⁻', 2, 'x')], ['V > 25 mL', 'manda el OH⁻ que sobra'])]
    c, yb = peli(frames, top=60, h=110)
    o.append(c)
    def debil(V):
        return ph_exacto(0.1 * V / (25 + V), 0, [(0.1 * 25 / (25 + V), [4.74], 0)])
    o.append(curva(110, yb + 210, 520, 190, 40, debil, [(0, debil(0), '1', 8, 4), (12.5, 4.74, '2', -8, -6), (25, debil(25), '3', 8, 16), (35, debil(35), '4', -8, -8)], paso=5, color=VE))
    return fig(yb + 260, ''.join(o))


D['TD_pelicula'] = TD_pelicula


# ================================================================ PROBLEMAS · TIPO A
D['P10-1'] = P([('Lo que echo', [('BrCH₂COOH', 10, 'r')], ['BrCH₂COOH 0,0500 M', 'pKa 2,902: bastante «fuerte»']),
                ('Se rompe un 15 %', [('BrCH₂COOH', 9, 'r'), ('BrCH₂COO⁻', 2, 'p'), ('H₃O⁺', 2, 'p')], ['de cada 100 se rompen ~15']),
                ('Lo que cuenta el hielo', [('BrCH₂COOH', 9, 'r'), ('BrCH₂COO⁻', 2, 'p'), ('H₃O⁺', 2, 'p')], ['[HA] + [A⁻] + [H₃O⁺] = c + x', '0,0573 M (no 0,0500)'])],
               titulo='P10-1 · Ácido bromoacético: no se rompe todo, pero tampoco poco',
               etiquetas=['HA ⇌|A⁻ + H₃O⁺', 'sumo las|especies'],
               caja_final=['x = 7,31·10⁻³ M (2.º grado: no se puede despreciar, α = 14,6 %)',
                           'ΔTf = 1,86 · 0,0573 = 0,107 °C → Tf = −0,107 °C   ·   Π = 0,0573 · R · T = 1,40 atm'])

D['P10-2'] = P([('Oxálico', [('H₂C₂O₄', 8, 'r')], ['50 mmol H₂C₂O₄']),
                ('+ NaOH, 50 mmol', [('H₂C₂O₄', 8, 'r'), ('OH⁻', 8, 'x'), ('Na⁺', 8, 'e')], ['NaOH → Na⁺ + OH⁻', 'el OH⁻ quita el 1.er H⁺']),
                ('Solo queda HC₂O₄⁻', [('HC₂O₄⁻', 8, 'p'), ('Na⁺', 8, 'e')], ['50 HC₂O₄⁻ + 50 Na⁺', 'en 200 mL']),
                ('Equilibrio del anfótero', [('HC₂O₄⁻', 6, 'p'), ('H₂C₂O₄', 1, 'r'), ('C₂O₄²⁻', 1, 'p'), ('H₃O⁺', 1, 'p'), ('Na⁺', 8, 'e')], ['oxalatos: siempre 0,250 M', '+ Na⁺ 0,250 + H₃O⁺ 0,0017'])],
               titulo='P10-2 · Oxálico + NaOH en la misma cantidad: queda la sal ácida (anfótera)',
               etiquetas=['', 'H₂C₂O₄ + OH⁻ →|HC₂O₄⁻ + H₂O', 'da y coge|un poco H⁺ (⇌)'],
               caja_final=['2 HC₂O₄⁻ ⇌ H₂C₂O₄ + C₂O₄²⁻ (K = Ka2/Ka1) → tabla con x → H₃O⁺ con la Ka1 → pH = 2,76',
                           'Π: Na⁺ 0,250 + oxalatos (las 3 formas) 0,250 + H₃O⁺ 0,0017 = 0,5017 M → Π = 12,3 atm'])

def P10_2_reparto():
    o = [t(FW / 2, 18, 'P10-2 · El equilibrio del anfótero, contando: de cada 106 oxalatos del vaso…', 12, 'bold', MO)]
    cols, r, dx = 27, 7, 20
    x0 = (FW - cols * dx) / 2 + dx / 2
    tipos = [MO] * 100 + [VE] * 3 + [RO] * 3
    for k, c in enumerate(tipos):
        x, y = x0 + (k % cols) * dx, 48 + (k // cols) * dx
        o.append(f"<circle cx='{x}' cy='{y}' r='{r}' fill='{c}' fill-opacity='0.85'/>")
    yl = 48 + 4 * dx + 14
    o.append(f"<circle cx='70' cy='{yl}' r='7' fill='{MO}'/>" + t(84, yl + 4, '100 siguen como HC₂O₄⁻   (0,250 − 2x = 0,235 M)', 11, 'normal', '#222', 'start'))
    o.append(f"<circle cx='70' cy='{yl + 22}' r='7' fill='{VE}'/>" + t(84, yl + 26, '3 han soltado su H → C₂O₄²⁻   (x = 0,0073 M)', 11, 'normal', '#222', 'start'))
    o.append(f"<circle cx='70' cy='{yl + 44}' r='7' fill='{RO}'/>" + t(84, yl + 48, '3 han cogido ese H → H₂C₂O₄   (x = 0,0073 M)', 11, 'normal', '#222', 'start'))
    o.append(caja(40, yl + 64, FW - 80, 44, ['2 HC₂O₄⁻ ⇌ H₂C₂O₄ + C₂O₄²⁻: uno le pasa su H a otro',
                                           'Cambian de forma, pero siguen siendo 106 oxalatos: juntos siguen valiendo 0,250 M'], VE, '#f2fbf2'))
    return fig(yl + 120, ''.join(o))


D['P10-2_reparto'] = P10_2_reparto


D['P10-3'] = P([('Lo que echo', [('HA', 10, 'r')], ['HA 0,100 M']),
                ('Se rompe x', [('HA', 7, 'r'), ('A⁻', 3, 'p'), ('H₃O⁺', 3, 'p')], ['quedan 0,100 − x']),
                ('La Π lo cuenta', [('HA', 7, 'r'), ('A⁻', 3, 'p'), ('H₃O⁺', 3, 'p')], ['c total = 0,100 + x', '= 0,1316 M'])],
               titulo='P10-3 · De la presión osmótica a la Ka: la Π da la suma [HA] + [A⁻] + [H₃O⁺]',
               etiquetas=['HA ⇌|A⁻ + H₃O⁺', 'mido Π'],
               caja_final=['Π = c_total · R · T → c_total = 3,22 / 24,47 = 0,1316 M → x = 0,0316 M',
                           'α = 0,0316/0,100 = 32 %   ·   Ka = 0,0316² / 0,0684 = 1,5·10⁻²'])

D['P10-4'] = P([('Lo que echo', [('H₃PO₄', 10, 'r')], ['0,2000 M']),
                ('1.ª ruptura (Ka1)', [('H₃PO₄', 8, 'r'), ('H₂PO₄⁻', 2, 'p'), ('H₃O⁺', 2, 'p')], ['se rompe el 17 %']),
                ('2.ª y 3.ª: casi nada', [('H₃PO₄', 8, 'r'), ('H₂PO₄⁻', 2, 'p'), ('H₃O⁺', 2, 'p')], ['HPO₄²⁻ = Ka2', 'PO₄³⁻ ≈ 10⁻¹⁹'])],
               titulo='P10-4 · Ácido fosfórico: solo la primera Ka cuenta para el pH',
               etiquetas=['Ka1 = 7,1·10⁻³', 'Ka2, Ka3|minúsculas'],
               caja_final=['x = 0,0343 M (2.º grado) → pH = 1,46 (prof. 1,47) · α = 17 %',
                           'HPO₄²⁻ = Ka2 = 6,3·10⁻⁸ M · PO₄³⁻ = 7,8·10⁻¹⁹ M · Π (30 °C) = 0,234 · R · T = 5,82 atm'])

D['P10-5'] = P([('NaHSO₃ 0,050 M', [('HSO₃⁻', 6, 'r'), ('Na⁺', 6, 'e')], ['5 mmol HSO₃⁻ en 100 mL', 'el Na⁺ es espectador']),
                ('Anfótero: se queda en medio', [('HSO₃⁻', 6, 'r'), ('Na⁺', 6, 'e'), ('H₃O⁺', 1, 'p'), ('SO₃²⁻', 1, 'p')], ['da un poco y coge un poco', 'pH 4,54'])],
               titulo='P10-5 a) · Bisulfito sódico: un anfótero',
               etiquetas=['2 HSO₃⁻ ⇌|H₂SO₃ + SO₃²⁻'],
               caja_final=['a) pH = (1,89 + 7,20)/2 = 4,54 · [SO₃²⁻] = Ka2 · 0,050 / [H₃O⁺] = 1,1·10⁻⁴ M',
                           'El apartado b) (le echo NaOH) va al final del Tipo C: necesita el tampón.'])

D['P10-5b'] = P([('NaHSO₃ 0,050 M', [('HSO₃⁻', 6, 'r'), ('Na⁺', 6, 'e')], ['5 mmol HSO₃⁻', 'anfótero: pH 4,54']),
                ('+ 3 mmol NaOH', [('HSO₃⁻', 6, 'r'), ('Na⁺', 10, 'e'), ('OH⁻', 4, 'x')], ['el OH⁻ quita el 2.º H⁺']),
                ('Tampón HSO₃⁻/SO₃²⁻', [('HSO₃⁻', 2, 'r'), ('SO₃²⁻', 4, 'p'), ('Na⁺', 10, 'e')], ['2 mmol HSO₃⁻', '3 mmol SO₃²⁻'])],
               titulo='P10-5 b) · El bisulfito de antes y después un poco de NaOH',
               etiquetas=['30 mL de|NaOH 0,10 M', 'HSO₃⁻ + OH⁻ →|SO₃²⁻ + H₂O'],
               caja_final=['b) pH = pKa2 + log (3/2) = 7,20 + 0,18 = 7,38'])

D['P10-6'] = P([('Na₂CO₃ en agua', [('CO₃²⁻', 9, 'r'), ('Na⁺', 6, 'e')], ['0,0943 M de CO₃²⁻']),
                ('Coge H⁺ del agua', [('CO₃²⁻', 6, 'r'), ('HCO₃⁻', 3, 'p'), ('OH⁻', 3, 'p'), ('Na⁺', 6, 'e')], ['Kb1 = Kw/Ka2 = 10⁻¹·⁷', '¡base bastante fuerte!']),
                ('Equilibrio', [('CO₃²⁻', 6, 'r'), ('HCO₃⁻', 3, 'p'), ('OH⁻', 3, 'p'), ('Na⁺', 6, 'e')], ['se rompe un 37 %', 'H₂CO₃ = Kb2'])],
               titulo='P10-6 · El carbonato sódico es una base: el CO₃²⁻ coge H⁺ del agua',
               etiquetas=['CO₃²⁻ + H₂O ⇌|HCO₃⁻ + OH⁻', ''],
               caja_final=['x = [OH⁻] = 0,0345 M (2.º grado) → pOH 1,46 → pH = 12,54',
                           '[CO₃²⁻] = 0,0598 M · [HCO₃⁻] = 0,0345 M · [H₂CO₃] = Kb2 = 3,16·10⁻⁸ M'])

D['P10-7'] = P([('Lo que echo', [('H₂C₃H₂O₄', 10, 'r')], ['19,5 g en 0,250 L', '0,750 M']),
                ('1.ª ruptura', [('H₂C₃H₂O₄', 9, 'r'), ('HC₃H₂O₄⁻', 1, 'p'), ('H₃O⁺', 1, 'p')], ['Ka1 = 10⁻²·⁸']),
                ('2.ª: casi nada', [('H₂C₃H₂O₄', 9, 'r'), ('HC₃H₂O₄⁻', 1, 'p'), ('H₃O⁺', 1, 'p')], ['[C₃H₂O₄²⁻] = Ka2'])],
               titulo='P10-7 · Ácido malónico (diprótico): el pH lo da la 1.ª ruptura',
               etiquetas=['H₂C₃H₂O₄ ⇌|HC₃H₂O₄⁻ + H₃O⁺', 'HC₃H₂O₄⁻ ⇌|C₃H₂O₄²⁻ + H₃O⁺'],
               caja_final=['x = 0,0337 M → pH = 1,47 · [H₂C₃H₂O₄] = 0,716 M · [HC₃H₂O₄⁻] = 0,0337 M',
                           '[C₃H₂O₄²⁻] = Ka2 = 10⁻⁵·⁷³ = 1,86·10⁻⁶ M (porque [HC₃H₂O₄⁻] = [H₃O⁺] y se van)'])

D['P10-8'] = P([('Lo que echo', [('H₂C₆H₈O₄', 10, 'r')], ['adípico 0,10 M']),
                ('1.ª ruptura', [('H₂C₆H₈O₄', 10, 'r'), ('HC₆H₈O₄⁻', 1, 'p'), ('H₃O⁺', 1, 'p')], ['solo un 2 %']),
                ('2.ª: casi nada', [('H₂C₆H₈O₄', 10, 'r'), ('HC₆H₈O₄⁻', 1, 'p'), ('H₃O⁺', 1, 'p')], ['[C₆H₈O₄²⁻] = Ka2'])],
               titulo='P10-8 · Ácido adípico (diprótico): igual que el malónico',
               etiquetas=['Ka1', 'Ka2'],
               caja_final=['x = √(3,9·10⁻⁵ · 0,10) = 2,0·10⁻³ M → pH = 2,7',
                           '[C₆H₈O₄²⁻] = Ka2 = 3,9·10⁻⁶ M · [OH⁻] = Kw / [H₃O⁺] = 5,0·10⁻¹² M'])

D['P10-9'] = P([('Formiato K 0,250 M', [('HCOO⁻', 6, 'r'), ('K⁺', 6, 'e')], ['base débil', 'Kb = 10⁻¹⁰·²⁶']),
                ('Coge un poco de H⁺', [('HCOO⁻', 6, 'r'), ('K⁺', 6, 'e'), ('OH⁻', 1, 'p')], ['pH = 8,57']),
                ('Bicarbonato K 0,250 M', [('HCO₃⁻', 6, 'r'), ('K⁺', 6, 'e')], ['anfótero', 'pH = (6,36 + 10,33)/2 = 8,35'])],
               titulo='P10-9 · Dos sales, dos maneras de calcular el pH',
               etiquetas=['', 'otra|disolución'],
               caja_final=['Formiato: solo puede coger H⁺ → base débil: x = √(Kb·c) = 3,7·10⁻⁶ M → pH = 8,57',
                           'Bicarbonato: puede coger Y dar H⁺ → anfótero: media de los dos pKa = 8,35'])


# ================================================================ PROBLEMAS · TIPO B
D['P10-10'] = P([('Vaso 1: solo NaHCO₃ 0,250 M', [('HCO₃⁻', 6, 'r'), ('Na⁺', 6, 'e')], ['anfótero: fabrica un poquito', 'de CO₃²⁻ (0,0025 M) → pH 8,34']),
                 ('Vaso 2: solo Na₂CO₃ 0,300 M', [('CO₃²⁻', 5, 'r'), ('Na⁺', 10, 'e')], ['CO₃²⁻ echado por mí (0,300 M)', 'base: pH 11,90']),
                 ('Vaso 3: los dos juntos (250 mL)', [('HCO₃⁻', 6, 'r'), ('CO₃²⁻', 5, 'r'), ('Na⁺', 10, 'e')], ['37,5 mmol HCO₃⁻ + 30,0 mmol CO₃²⁻', 'no reaccionan: tampón'])],
                titulo='P10-10 · Bicarbonato y carbonato: cada uno por separado y juntos',
                etiquetas=['otro vaso', 'junto|1 y 2'],
                caja_final=['Vaso 3: [H₃O⁺] = Ka2 · 0,150/0,120 → pH = pKa2 + log (30,0 / 37,5) = 10,33 − 0,10 = 10,23'])


# ------------------------------------------------------------------ P10-10 en escenas de laboratorio
C_HCO3, C_CO3, C_H2CO3, C_OH, C_NA, C_H2O = NA, VE, RO, AZ, '#8a8f94', '#2f8fd0'


def _cab(n, txt, col):
    return (f"<rect x='8' y='6' width='{FW-16}' height='30' rx='8' fill='{col}'/>"
            + f"<circle cx='30' cy='21' r='11' fill='white'/>" + t(30, 25.5, str(n), 12.5, 'bold', col)
            + t(50, 26, txt, 13, 'bold', 'white', 'start'))


def _bote(x, y, formula, col):
    """Bote de reactivo sólido (x = centro, y = base)."""
    return (f"<rect x='{x-24}' y='{y-78}' width='48' height='78' rx='7' fill='#f7f4ec' stroke='{GLASS}' stroke-width='1.8'/>"
            f"<rect x='{x-14}' y='{y-92}' width='28' height='15' rx='3' fill='{col}'/>"
            f"<rect x='{x-20}' y='{y-58}' width='40' height='30' fill='white' stroke='{col}' stroke-width='1.2'/>"
            + t(x, y - 39, formula, 9.5 if len(formula) <= 7 else 7, 'bold', col) + t(x, y - 31, 'sólido', 7.5, 'normal', '#555')
            + f"<path d='M{x-18} {y-2} Q{x} {y-16} {x+18} {y-2} Z' fill='#ffffff' stroke='#c9c4b5'/>")


def _espatula(x1, y1, x2, y2):
    o = [f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='#7d868e' stroke-width='3.5' stroke-linecap='round'/>",
         f"<ellipse cx='{x2}' cy='{y2}' rx='9' ry='4' fill='#f3f1ea' stroke='#8d8a80'/>"]
    for i, (dx, dy) in enumerate(((-2, 10), (3, 18), (-1, 27), (2, 36), (-3, 44))):
        o.append(f"<circle cx='{x2+dx}' cy='{y2+dy}' r='1.8' fill='#b9b3a2'/>")
    return ''.join(o)


def _phmetro(x, y, valor, ex, ey, col):
    """Caja del pH-metro en (x, y) esquina sup. izq.; electrodo con punta en (ex, ey)."""
    return (f"<path d='M{x+45} {y+58} C{x+45} {y+95} {ex} {ey-120} {ex} {ey-78}' fill='none' stroke='#333' stroke-width='2'/>"
            f"<rect x='{x}' y='{y}' width='92' height='58' rx='7' fill='#e9ecef' stroke='{GLASS}' stroke-width='1.8'/>"
            f"<rect x='{x+8}' y='{y+8}' width='76' height='28' rx='3' fill='#14202a'/>"
            + t(x + 46, y + 28, f'pH {valor}', 15, 'bold', '#5dff8f')
            + t(x + 46, y + 50, 'pH-metro', 9.5, 'bold', '#444')
            + f"<rect x='{ex-4}' y='{ey-78}' width='8' height='66' rx='3' fill='#dfe6ec' stroke='{GLASS}' stroke-width='1.3'/>"
            + f"<circle cx='{ex}' cy='{ey-10}' r='7' fill='#dfe6ec' stroke='{GLASS}' stroke-width='1.3'/>")


def _lupa(cx, cy, r, desde, etiqueta=None):
    """Vaso grande con las especies dentro (sustituye a la antigua lupa).
    desde = (x, y) del vaso pequeño de la acción (flecha «queda así») o None."""
    bot = cy + r + 4
    o = ['<!--vasogrande-->', vaso(cx, bot, 2 * r + 36, 2 * r + 16, 'agua', .93)]
    if desde:
        fx, fy = desde
        x2 = cx - r - 26
        o.append(flechita(fx + 12, fy, x2, fy, MO, 3))
        o.append(t((fx + 12 + x2) / 2, fy - 8, 'queda así', 10.5, 'bold', MO))
    if etiqueta:
        o.append(t(cx, bot + 15, etiqueta, 10.5, 'bold', '#333'))
    return ''.join(o)


def _m(x, y, s, col, r=15):
    return _bolita(x, y, s, col, r)


def _pasa_h(x1, y1, x2, y2, col=MO):
    mx, my = (x1 + x2) / 2, min(y1, y2) - 26
    return (f"<path d='M{x1} {y1-12} Q{mx} {my} {x2} {y2-12}' fill='none' stroke='{col}' stroke-width='2.2' stroke-dasharray='4 3' marker-end='url(#pta)'/>"
            + f"<circle cx='{mx}' cy='{my+8}' r='8' fill='{col}'/>" + t(mx, my + 11.5, 'H⁺', 8.5, 'bold', 'white'))


def _txt(x, y, lineas, col=MO, size=11):
    o = []
    for i, l in enumerate(lineas):
        o.append(t(x, y + i * 15.5, l, size, 'bold' if i == 0 else 'normal', col if i == 0 else '#222', 'start'))
    return ''.join(o)


def _vertido(x, y, w, h, ang, liquido='agua'):
    """Vaso inclinado vertiendo (x, y = base del vaso antes de girar, gira sobre el borde de vertido)."""
    piv = (x + w / 2, y - h)
    return (f"<g transform='rotate({ang} {piv[0]} {piv[1]})'>" + vaso(x, y, w, h, liquido, .55) + "</g>")


def L10_1():
    o = [_cab(1, 'Vaso 1 · Echo el NaHCO₃ sólido en agua (150,0 mL)', NA)]
    o.append(_bote(60, 235, 'NaHCO₃', NA))
    o.append(_espatula(95, 120, 213, 56))
    o.append(t(300, 261, '150,0 mL · 0,250 M', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 150, 92
    o.append(_lupa(cx, cy, r, None))
    for (dx, dy) in ((-55, -45), (10, -55), (55, -10), (-40, 30), (20, 45)):
        o.append(_m(cx + dx, cy + dy, 'HCO₃⁻', C_HCO3, 19))
    for (dx, dy) in ((-62, -5), (-15, -10), (60, 38), (-8, 75), (25, 10)):
        o.append(_m(cx + dx, cy + dy, 'Na⁺', C_NA, 12))
    o.append(_txt(445, 70, ['Se separa en sus iones', 'NaHCO₃ → Na⁺ + HCO₃⁻', 'entera (→): es una sal']))
    o.append(_txt(445, 135, ['Na⁺ (gris)', 'no hace nada:', 'solo mira']))
    o.append(_txt(445, 200, ['HCO₃⁻ (naranja)', '0,250 M: es el', 'protagonista']))
    return fig(272, ''.join(o))


def L10_2():
    o = [_cab(2, 'Vaso 1 · Un instante después: los HCO₃⁻ se pasan el H entre ellos', NA)]
    o.append(_phmetro(18, 52, '8,34', 199, 156, NA))
    o.append(t(300, 266, 'el pH-metro marca 8,34', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 152, 95
    o.append(_lupa(cx, cy, r, None))
    # fondo: muchos HCO₃⁻ que siguen igual
    for (dx, dy) in ((-60, -50), (0, -62), (58, -40), (-70, 20), (68, 30), (0, 70)):
        o.append(_m(cx + dx, cy + dy, 'HCO₃⁻', C_HCO3, 16))
    # la pareja que se pasa el H
    o.append(_m(cx - 38, cy + 8, 'HCO₃⁻', C_HCO3, 19) + _m(cx + 32, cy + 8, 'HCO₃⁻', C_HCO3, 19))
    o.append(_pasa_h(cx - 38, cy + 2, cx + 32, cy + 2))
    o.append(flechita(cx - 38, cy + 30, cx - 38, cy + 42, '#555', 1.5) + flechita(cx + 32, cy + 30, cx + 32, cy + 42, '#555', 1.5))
    o.append(t(cx - 38, cy + 55, 'CO₃²⁻', 11, 'bold', C_CO3) + t(cx + 32, cy + 55, 'H₂CO₃', 11, 'bold', C_H2CO3))
    o.append(_txt(450, 62, ['Uno DA su H', '→ se queda CO₃²⁻', '(verde)'], C_CO3, 10.5))
    o.append(_txt(450, 125, ['Otro lo COGE', '→ se hace H₂CO₃', '(rojo)'], C_H2CO3, 10.5))
    o.append(_txt(450, 188, ['¿Cuántos?', 'solo 1 de cada 100', '→ 0,0025 M de cada', 'uno: un POQUITO'], MO, 10.5))
    return fig(272, ''.join(o))


def L10_3():
    o = [_cab(3, 'Vaso 2 · OTRO vaso distinto: echo el Na₂CO₃ sólido en agua (100,0 mL)', VE)]
    o.append(_bote(60, 235, 'Na₂CO₃', VE))
    o.append(_espatula(95, 120, 213, 56))
    o.append(t(300, 261, '100,0 mL · 0,300 M', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 150, 92
    o.append(_lupa(cx, cy, r, None))
    for (dx, dy) in ((-50, -45), (40, -40), (-30, 40), (45, 40)):
        o.append(_m(cx + dx, cy + dy, 'CO₃²⁻', C_CO3, 19))
    for (dx, dy) in ((-5, -70), (-72, 0), (0, 0), (72, 0), (-5, 72), (-5, -30), (8, 50), (-75, 38)):
        o.append(_m(cx + dx, cy + dy, 'Na⁺', C_NA, 12))
    o.append(_txt(445, 70, ['Se separa en sus iones', 'Na₂CO₃ → 2 Na⁺ + CO₃²⁻', 'entera (→): es una sal'], VE))
    o.append(_txt(445, 135, ['Na⁺ (gris)', 'no hace nada'], VE))
    o.append(_txt(445, 185, ['CO₃²⁻: 0,300 M', 'este lo ECHO yo:', '120 veces más que el', 'poquito del vaso 1'], VE))
    return fig(272, ''.join(o))


def L10_4():
    o = [_cab(4, 'Vaso 2 · Un instante después: el CO₃²⁻ le quita un H al agua', VE)]
    o.append(_phmetro(18, 52, '11,90', 199, 156, VE))
    o.append(t(300, 266, 'el pH-metro marca 11,90', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 152, 95
    o.append(_lupa(cx, cy, r, None))
    for (dx, dy) in ((-58, -52), (5, -64), (60, -40), (-70, 25), (66, 34), (0, 72)):
        o.append(_m(cx + dx, cy + dy, 'CO₃²⁻', C_CO3, 16))
    o.append(_m(cx - 38, cy + 8, 'H₂O', C_H2O, 17) + _m(cx + 32, cy + 8, 'CO₃²⁻', C_CO3, 19))
    o.append(_pasa_h(cx - 38, cy + 2, cx + 32, cy + 2))
    o.append(flechita(cx - 38, cy + 28, cx - 38, cy + 42, '#555', 1.5) + flechita(cx + 32, cy + 30, cx + 32, cy + 42, '#555', 1.5))
    o.append(t(cx - 38, cy + 55, 'OH⁻', 11.5, 'bold', C_OH) + t(cx + 32, cy + 55, 'HCO₃⁻', 11, 'bold', C_HCO3))
    o.append(_txt(450, 62, ['No le queda', 'ningún H: solo', 'puede COGER'], VE, 10.5))
    o.append(_txt(450, 125, ['Se lo quita al', 'agua → el agua', 'queda como OH⁻'], C_OH, 10.5))
    o.append(_txt(450, 188, ['¿Cuántos?', 'unos 3 de cada 100', '→ OH⁻ 0,0079 M', '→ muy BÁSICO'], MO, 10.5))
    return fig(272, ''.join(o))


def L10_5():
    o = [_cab(5, 'Vaso 3 · Echo el vaso 1 y el vaso 2 en un vaso grande', MO)]
    o.append(f"<g transform='rotate(50 127 104)'>" + vaso(95, 160, 64, 56, 'agua', .55) + "</g>")
    o.append(f"<g transform='rotate(-50 273 104)'>" + vaso(305, 160, 64, 56, 'agua', .55) + "</g>")
    o.append(t(62, 178, 'vaso 1', 11, 'bold', NA) + t(338, 178, 'vaso 2', 11, 'bold', VE))
    o.append(f"<path d='M129 106 Q160 125 168 175' fill='none' stroke='#9cc9ee' stroke-width='5'/>")
    o.append(f"<path d='M271 106 Q240 125 232 175' fill='none' stroke='#9cc9ee' stroke-width='5'/>")
    o.append(vaso(200, 268, 150, 95, 'agua', .62))
    o.append(t(200, 284, '150 + 100 = 250,0 mL', 10.5, 'bold', '#333'))
    cx, cy, r = 560, 152, 95
    o.append(_lupa(cx, cy, r, (270, 225)))
    o.append(_m(cx - 40, cy - 30, 'HCO₃⁻', C_HCO3, 19) + _m(cx + 34, cy - 30, 'CO₃²⁻', C_CO3, 19))
    o.append(_pasa_h(cx + 34, cy - 36, cx - 40, cy - 36))
    o.append(flechita(cx - 40, cy - 8, cx - 40, cy + 8, '#555', 1.5) + flechita(cx + 34, cy - 8, cx + 34, cy + 8, '#555', 1.5))
    o.append(_m(cx - 40, cy + 30, 'CO₃²⁻', C_CO3, 19) + _m(cx + 34, cy + 30, 'HCO₃⁻', C_HCO3, 19))
    o.append(t(cx, cy + 68, '¡sale lo mismo que entra!', 10.5, 'bold', MO))
    o.append(caja(20, 298, FW - 40, 46, ['¿Reaccionan? Si un CO₃²⁻ le quita el H a un HCO₃⁻, solo se cambian el papel: NO CAMBIA NADA',
                                          'Siguen 37,5 mmol de HCO₃⁻ (del vaso 1) y 30,0 mmol de CO₃²⁻ (del vaso 2), ahora en 250,0 mL'], MO))
    return fig(352, ''.join(o))


def L10_6():
    o = [_cab(6, 'Vaso 3 · Lo que queda: mucho HCO₃⁻ y mucho CO₃²⁻ a la vez (tampón)', MO)]
    o.append(_phmetro(18, 52, '10,23', 199, 156, MO))
    o.append(t(300, 266, 'el pH-metro marca 10,23', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 152, 95
    o.append(_lupa(cx, cy, r, None))
    for (dx, dy) in ((-55, -50), (25, -62), (-72, 15), (0, 10), (40, 60)):
        o.append(_m(cx + dx, cy + dy, 'HCO₃⁻', C_HCO3, 17))
    for (dx, dy) in ((60, -25), (-35, 55), (70, 25), (-30, -15)):
        o.append(_m(cx + dx, cy + dy, 'CO₃²⁻', C_CO3, 17))
    o.append(_txt(450, 62, ['HCO₃⁻: 37,5 mmol', '(el ácido: tiene H)'], C_HCO3, 10.5))
    o.append(_txt(450, 108, ['CO₃²⁻: 30,0 mmol', '(su pareja: sin H)'], C_CO3, 10.5))
    o.append(_txt(450, 154, ['Pareja de la Ka2', 'mitad y mitad → 10,33', 'algo más HCO₃⁻', '→ un poco menos:', '10,23'], MO, 10.5))
    return fig(272, ''.join(o))


D['P10-10_L1'] = L10_1
D['P10-10_L2'] = L10_2
D['P10-10_L3'] = L10_3
D['P10-10_L4'] = L10_4
D['P10-10_L5'] = L10_5
D['P10-10_L6'] = L10_6


def L10_comp():
    o = [t(FW / 2, 20, 'El mismo HCO₃⁻, dos vasos distintos: ¿con quién se encuentra?', 13, 'bold', MO)]
    for k, (cx, tit, col) in enumerate(((180, 'Vaso 1 (echo NaHCO₃)', NA), (540, 'Vaso 2 (echo Na₂CO₃)', VE))):
        cy, r = 150, 92
        o.append(_lupa(cx, cy, r, None))
        o.append(t(cx, 40, tit, 12, 'bold', col))
    cx, cy = 180, 150
    for (dx, dy) in ((-52, -48), (0, -62), (52, -48), (-66, 8), (66, 8), (-40, 58), (40, 58)):
        o.append(_m(cx + dx, cy + dy, 'HCO₃⁻', C_HCO3, 17))
    o.append(_m(cx, cy + 4, 'HCO₃⁻', C_HCO3, 19))
    o.append(_pasa_h(cx - 66, cy + 8, cx - 20, cy + 6))
    cx = 540
    for (dx, dy) in ((-52, -48), (0, -62), (52, -48), (-66, 8), (66, 8), (-40, 58), (40, 58)):
        o.append(_m(cx + dx, cy + dy, 'CO₃²⁻', C_CO3, 17))
    o.append(_m(cx - 6, cy + 2, 'HCO₃⁻', C_HCO3, 19) + _m(cx + 32, cy + 22, 'OH⁻', C_OH, 13))
    o.append(_txt(40, 270, ['Todo es HCO₃⁻ (0,250 M)', 'se encuentran entre ellos y se pasan el H', '→ ESO decide el pH: 8,34'], NA, 11))
    o.append(_txt(400, 270, ['Casi todo es CO₃²⁻ (0,292 M)', 'el HCO₃⁻ (0,0079 M) está casi solo, entre CO₃²⁻ y OH⁻', '→ el pH lo decide el CO₃²⁻: 11,90'], VE, 11))
    o.append(t(FW / 2, 330, '(dibujo no a escala: en el vaso 2 hay 1 HCO₃⁻ por cada 37 CO₃²⁻)', 10, 'normal', '#555'))
    return fig(342, ''.join(o))


D['P10-10_comp'] = L10_comp


# ------------------------------------------------------------------ P10-11 en escenas de laboratorio
C_H2PO4, C_HPO4, C_CL, C_H3O = MO, VE, '#1D9E75', RO


def _botella(x, y, letra, formula, col, liq='#e3f0fb'):
    """Botella de disolución de 1 L (x = centro, y = base)."""
    return (f"<rect x='{x-26}' y='{y-90}' width='52' height='90' rx='8' fill='{liq}' stroke='{GLASS}' stroke-width='1.8'/>"
            f"<rect x='{x-12}' y='{y-104}' width='24' height='15' rx='3' fill='{col}'/>"
            f"<rect x='{x-22}' y='{y-70}' width='44' height='40' fill='white' stroke='{col}' stroke-width='1.2'/>"
            + t(x, y - 54, letra, 13, 'bold', col)
            + ''.join(t(x, y - 42 + i * 9, l, 7.5, 'bold', '#333') for i, l in enumerate(formula.split('|'))))


def _llenar(cx, cy, r, items, seed=1):
    """Reparte bolitas (txt, col, radio) dentro de la lupa sin solaparse."""
    pts = []
    yy = cy - r + 24
    fila = 0
    while yy < cy + r - 20:
        xx = cx - r + 24 + (20 if fila % 2 else 0)
        while xx < cx + r - 20:
            if math.hypot(xx - cx, yy - cy) < r - 22:
                pts.append((xx, yy))
            xx += 41
        yy += 35
        fila += 1
    rnd = random.Random(seed)
    rnd.shuffle(pts)
    o = []
    for (s, c, rr), (px, py) in zip(items, pts):
        o.append(_m(px, py, s, c, rr))
    return ''.join(o)


def _vierte(x1, y1, x2, y2, txt, col):
    return (f"<path d='M{x1} {y1} Q{(x1+x2)/2} {min(y1, y2)-30} {x2} {y2}' fill='none' stroke='{col}' stroke-width='2.4' stroke-dasharray='6 4' marker-end='url(#pta)'/>"
            + t((x1 + x2) / 2, min(y1, y2) - 22, txt, 10.5, 'bold', col))


def L11_1():
    o = [_cab(1, 'Grupo 1 · Mezclo 100 mL de A con 200 mL de B y añado agua hasta 500 mL', MO)]
    o.append(_botella(40, 240, 'A', 'NaH₂PO₄|0,550 M', C_H2PO4) + _botella(110, 240, 'B', 'Na₂HPO₄|0,350 M', C_HPO4))
    o.append(_vierte(40, 140, 191, 75, '100 mL', C_H2PO4) + _vierte(110, 140, 260, 72, '200 mL', C_HPO4))
    o.append(t(300, 264, 'agua hasta 500 mL', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 150, 95
    o.append(_lupa(cx, cy, r, None))
    it = [('H₂PO₄⁻', C_H2PO4, 19)] * 2 + [('HPO₄²⁻', C_HPO4, 19)] * 3 + [('Na⁺', C_NA, 12)] * 4
    o.append(_llenar(cx, cy, r, it, 2))
    o.append(_txt(450, 62, ['55 mmol H₂PO₄⁻ (de A)', '70 mmol HPO₄²⁻ (de B)', '195 mmol Na⁺ (no hace nada)'], MO, 10.5))
    o.append(_txt(450, 120, ['No reaccionan entre sí:', 'son la pareja del 2.º H', '→ TAMPÓN, pH 7,30'], VE, 10.5))
    return fig(276, ''.join(o))


def L11_2():
    o = [_cab(2, 'Grupo 2 · Tomo 357 mL de la botella B (solo B, nada de A)', VE)]
    o.append(_botella(60, 240, 'B', 'Na₂HPO₄|0,350 M', C_HPO4))
    o.append(_vierte(60, 140, 191, 75, '357 mL', C_HPO4))
    o.append(t(300, 264, '125 mmol de HPO₄²⁻', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 150, 95
    o.append(_lupa(cx, cy, r, None))
    it = [('HPO₄²⁻', C_HPO4, 19)] * 5 + [('Na⁺', C_NA, 12)] * 8
    o.append(_llenar(cx, cy, r, it, 3))
    o.append(_txt(450, 62, ['Na₂HPO₄ → 2 Na⁺ + HPO₄²⁻', '125 mmol HPO₄²⁻', '250 mmol Na⁺'], VE, 10.5))
    o.append(_txt(450, 125, ['Solo hay UNA forma:', 'falta la pareja con H', '(H₂PO₄⁻) → aún no', 'es tampón (pH 9,79)'], MO, 10.5))
    return fig(276, ''.join(o))


def L11_3():
    o = [_cab(3, 'Grupo 2 · Le echo 27,7 mL de HCl 2,0 M: fabrica el H₂PO₄⁻ que falta', RO)]
    o.append(_botella(60, 240, 'HCl', '2,0 M', RO, '#fbe3e3'))
    o.append(_vierte(60, 140, 191, 75, '27,7 mL', RO))
    o.append(t(300, 264, '55,3 mmol de HCl', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 150, 95
    o.append(_lupa(cx, cy, r, None))
    o.append(_m(cx - 40, cy - 30, 'H₃O⁺', C_H3O, 18) + _m(cx + 34, cy - 30, 'HPO₄²⁻', C_HPO4, 19))
    o.append(_pasa_h(cx - 40, cy - 36, cx + 34, cy - 36))
    o.append(flechita(cx - 40, cy - 8, cx - 40, cy + 10, '#555', 1.5) + flechita(cx + 34, cy - 8, cx + 34, cy + 10, '#555', 1.5))
    o.append(_m(cx - 40, cy + 32, 'H₂O', C_H2O, 17) + _m(cx + 34, cy + 32, 'H₂PO₄⁻', C_H2PO4, 19))
    o.append(_m(cx - 75, cy + 20, 'Cl⁻', C_CL, 13) + _m(cx, cy + 72, 'Na⁺', C_NA, 12) + _m(cx + 75, cy + 20, 'Cl⁻', C_CL, 13))
    o.append(_txt(630, 62, ['HCl → H₃O⁺ + Cl⁻', '(fuerte: entero)'], RO, 10))
    o.append(_txt(630, 110, ['cada H₃O⁺ le da', 'su H a un HPO₄²⁻', '→ H₂PO₄⁻ (→)'], C_H2PO4, 10))
    o.append(_txt(630, 172, ['el Cl⁻ no hace', 'nada: SE QUEDA', 'en el vaso'], C_CL, 10))
    return fig(276, ''.join(o))


def L11_4():
    o = [_cab(4, 'Grupo 2 · Agua hasta 500 mL: el mismo tampón que el grupo 1… pero con NaCl de más', VE)]
    o.append(_phmetro(18, 52, '7,30', 199, 154, VE))
    o.append(t(150, 264, 'el pH-metro marca 7,30 (igual)', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 150, 95
    o.append(_lupa(cx, cy, r, None))
    it = [('H₂PO₄⁻', C_H2PO4, 19)] * 2 + [('HPO₄²⁻', C_HPO4, 19)] * 3 + [('Cl⁻', C_CL, 13)] * 2 + [('Na⁺', C_NA, 12)] * 7
    o.append(_llenar(cx, cy, r, it, 5))
    o.append(_txt(450, 62, ['55,3 mmol H₂PO₄⁻', '69,7 mmol HPO₄²⁻', '→ mismo tampón'], MO, 10.5))
    o.append(_txt(450, 130, ['PERO además:', '250 mmol Na⁺', '(antes 195)', '55,3 mmol Cl⁻', '(antes 0)'], RO, 10.5))
    return fig(276, ''.join(o))


def L11_pi():
    o = [t(FW / 2, 20, '¿Misma presión osmótica? Cuento TODO lo que hay disuelto (mmol en 500 mL)', 13, 'bold', MO)]
    esc_ = 0.6
    base = 330
    for k, (tit, partes, tot, pi) in enumerate((
            ('Grupo 1 (A + B)', [('Na⁺', 195, C_NA), ('H₂PO₄⁻', 55, C_H2PO4), ('HPO₄²⁻', 70, C_HPO4)], '320 mmol → 0,640 M', 'Π₁ = 15,7 atm'),
            ('Grupo 2 (B + HCl)', [('Na⁺', 250, C_NA), ('Cl⁻', 55.3, C_CL), ('H₂PO₄⁻', 55.3, C_H2PO4), ('HPO₄²⁻', 69.7, C_HPO4)], '430 mmol → 0,861 M', 'Π₂ = 21,1 atm'))):
        x = 150 + k * 260
        y = base
        for s, n, c in partes:
            h = n * esc_
            y -= h
            o.append(f"<rect x='{x}' y='{y:.1f}' width='120' height='{h:.1f}' fill='{c}' fill-opacity='.85' stroke='white' stroke-width='1.5'/>")
            o.append(t(x + 60, y + h / 2 + 4, f"{s}: {str(n).replace('.', ',')}", 10.5, 'bold', 'white'))
        o.append(t(x + 60, base + 18, tit, 11.5, 'bold', MO))
        o.append(t(x + 60, y - 22, tot, 11, 'bold', '#222') + t(x + 60, y - 7, pi, 12, 'bold', RO if k else VE))
    o.append(f"<line x1='120' y1='{base}' x2='560' y2='{base}' stroke='#555' stroke-width='1.5'/>")
    o.append(caja(40, base + 32, FW - 80, 46, ['La diferencia: 430 − 320 = 110 mmol = 55 Na⁺ + 55 Cl⁻ = el NaCl que se forma',
                                               'Mismo pH y mismo tampón, pero más cosas disueltas → más presión osmótica'], MO))
    return fig(base + 90, ''.join(o))


D['P10-11_L1'] = L11_1
D['P10-11_L2'] = L11_2
D['P10-11_L3'] = L11_3
D['P10-11_L4'] = L11_4
D['P10-11_pi'] = L11_pi


# ------------------------------------------------------------------ P10-12 en escenas de laboratorio
C_TEA, C_TEAH = AZ, NA
TEA, TEAH = '(CH₃CH₂)₃N', '(CH₃CH₂)₃NH⁺'


def _el(x, y, s, col, fs=10):
    """Bolita alargada para fórmulas largas."""
    rx = 6 + 3.1 * len(s) * fs / 10
    return (f"<ellipse cx='{x}' cy='{y}' rx='{rx:.1f}' ry='13' fill='white' stroke='{col}' stroke-width='2'/>"
            + t(x, y + 4, s, fs, 'bold', col))


def L12_1():
    o = [_cab(1, 'Botella 1 · Trietilamina (CH₃CH₂)₃N 0,230 M sola', AZ)]
    o.append(_phmetro(18, 52, '12,06', 199, 156, AZ))
    o.append(t(300, 266, 'el pH-metro marca 12,06', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 152, 95
    o.append(_lupa(cx, cy, r, None))
    for (dx, dy) in ((-30, -62), (36, -46), (-52, 62), (42, 62)):
        o.append(_el(cx + dx, cy + dy, TEA, C_TEA, 8.5))
    o.append(_m(cx - 52, cy + 6, 'H₂O', C_H2O, 17) + _el(cx + 30, cy + 6, TEA, C_TEA, 8.5))
    o.append(_pasa_h(cx - 52, cy, cx + 22, cy))
    o.append(t(cx - 52, cy + 38, '→ OH⁻', 11, 'bold', C_OH) + t(cx + 30, cy + 38, f'→ {TEA[:-1]}NH⁺', 10, 'bold', C_TEAH))
    o.append(_txt(450, 62, ['Es una BASE débil', '(como el NH₃):', 'le quita un H', 'al agua'], AZ, 10.5))
    o.append(_txt(450, 140, ['El agua queda', 'como OH⁻', '→ BÁSICO', '(solo 1 de cada 20)'], C_OH, 10.5))
    return fig(272, ''.join(o))


def L12_2():
    o = [_cab(2, 'Botella 2 · Cloruro de trietilamonio (CH₃CH₂)₃NH⁺Cl⁻ 0,360 M solo', NA)]
    o.append(_phmetro(18, 52, '5,61', 199, 156, NA))
    o.append(t(300, 266, 'el pH-metro marca 5,61', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 152, 95
    o.append(_lupa(cx, cy, r, None))
    for (dx, dy) in ((-30, -62), (40, -46), (-45, 64)):
        o.append(_el(cx + dx, cy + dy, TEAH, C_TEAH, 8))
    for (dx, dy) in ((-78, -20), (25, 72)):
        o.append(_m(cx + dx, cy + dy, 'Cl⁻', C_CL, 12))
    o.append(_el(cx - 20, cy + 6, TEAH, C_TEAH, 8) + _m(cx + 55, cy + 2, 'H₂O', C_H2O, 16))
    o.append(_pasa_h(cx - 10, cy, cx + 50, cy - 2))
    o.append(t(cx - 20, cy + 36, f'→ {TEA}', 10, 'bold', C_TEA) + t(cx + 58, cy + 30, '→ H₃O⁺', 10.5, 'bold', RO))
    o.append(_txt(450, 62, ['La sal se rompe:', '→ (CH₃CH₂)₃NH⁺', '+ Cl⁻ (no hace nada)'], NA, 10.5))
    o.append(_txt(450, 128, ['El (CH₃CH₂)₃NH⁺ es', 'un ÁCIDO débil: da', 'su H al agua →', 'H₃O⁺ → ÁCIDO', '(poquísimo)'], RO, 10.5))
    return fig(272, ''.join(o))


def L12_3():
    o = [_cab(3, 'Vaso 3 · Mezclo 103 mL de la botella 1 con 397 mL de la botella 2 (500 mL)', MO)]
    o.append(_botella(40, 240, '1', '(CH₃CH₂)₃N|0,230 M', C_TEA) + _botella(110, 240, '2', '(CH₃CH₂)₃NH⁺|0,360 M', C_TEAH))
    o.append(_vierte(40, 140, 191, 75, '103 mL', C_TEA) + _vierte(110, 140, 260, 72, '397 mL', C_TEAH))
    o.append(t(300, 264, '500 mL · pH 10,00', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 150, 95
    o.append(_lupa(cx, cy, r, None))
    for (dx, dy) in ((-35, -60), (35, -60), (-50, -15), (30, -15), (-45, 30), (35, 30)):
        o.append(_el(cx + dx, cy + dy, TEAH, C_TEAH, 7.5))
    o.append(_el(cx, cy + 70, TEA, C_TEA, 7.5))
    o.append(_txt(450, 62, ['23,7 mmol (CH₃CH₂)₃N', '142,9 mmol (CH₃CH₂)₃NH⁺', '→ 1 de base por cada 6', 'de ácido'], MO, 10.5))
    o.append(_txt(450, 140, ['No reaccionan:', 'son pareja → TAMPÓN', 'más ácido que base', '→ pH < pKa (10,78)'], VE, 10.5))
    return fig(276, ''.join(o))


D['P10-12_L1'] = L12_1
D['P10-12_L2'] = L12_2
D['P10-12_L3'] = L12_3


# ------------------------------------------------------------------ P10-13 en escenas de laboratorio
C_H2S, C_HS, C_S = RO, NA, VE
H2S_, HS_, S_ = 'H₂C₄H₄O₄', 'HC₄H₄O₄⁻', 'C₄H₄O₄²⁻'


def L13_1():
    o = [_cab(1, 'Vaso 1 · Ácido succínico H₂C₄H₄O₄ 0,500 M solo', RO)]
    o.append(_phmetro(18, 52, '2,3', 199, 156, RO))
    o.append(t(300, 266, 'el pH-metro marca 2,3', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 152, 95
    o.append(_lupa(cx, cy, r, None))
    for (dx, dy) in ((-35, -60), (35, -60), (-45, 62), (40, 62)):
        o.append(_el(cx + dx, cy + dy, H2S_, C_H2S, 8.5))
    o.append(_el(cx - 32, cy + 6, H2S_, C_H2S, 8.5) + _m(cx + 52, cy + 4, 'H₂O', C_H2O, 16))
    o.append(_pasa_h(cx - 25, cy, cx + 46, cy - 2))
    o.append(t(cx - 32, cy + 36, f'→ {HS_}', 10, 'bold', C_HS) + t(cx + 55, cy + 34, '→ H₃O⁺', 10.5, 'bold', RO))
    o.append(_txt(450, 62, ['Ácido débil con', 'DOS H: suelta', 'el 1.º (Ka1)'], RO, 10.5))
    o.append(_txt(450, 128, ['Solo 1 de cada 90', 'lo suelta', '(el 2.º H, aún menos:', 'no cuenta)'], MO, 10.5))
    return fig(272, ''.join(o))


def L13_2():
    o = [_cab(2, 'Vaso 2 · Hidrogenosuccinato sódico NaHC₄H₄O₄ 0,300 M solo (otro vaso)', NA)]
    o.append(_phmetro(18, 52, '4,9', 199, 156, NA))
    o.append(t(300, 266, 'el pH-metro marca 4,9', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 152, 95
    o.append(_lupa(cx, cy, r, None))
    for (dx, dy) in ((-35, -60), (35, -60), (-45, 62), (40, 62)):
        o.append(_el(cx + dx, cy + dy, HS_, C_HS, 8.5))
    o.append(_m(cx - 80, cy - 10, 'Na⁺', C_NA, 11) + _m(cx + 82, cy + 20, 'Na⁺', C_NA, 11))
    o.append(_el(cx - 30, cy + 6, HS_, C_HS, 8.5) + _el(cx + 38, cy + 6, HS_, C_HS, 8.5))
    o.append(_pasa_h(cx - 30, cy, cx + 38, cy))
    o.append(t(cx - 30, cy + 36, f'→ {S_}', 10, 'bold', C_S) + t(cx + 40, cy + 36, f'→ {H2S_}', 10, 'bold', C_H2S))
    o.append(_txt(450, 62, ['Está EN MEDIO:', 'le queda 1 H', '→ anfótero'], NA, 10.5))
    o.append(_txt(450, 125, ['Uno da su H,', 'otro lo coge:', 'se compensan →', 'pH a mitad de', '4,2 y 5,6'], MO, 10.5))
    return fig(272, ''.join(o))


def L13_3():
    o = [_cab(3, 'Vaso 3 · Mezclo 300 mL del vaso 1 con 500 mL del vaso 2', MO)]
    o.append(_botella(40, 240, '1', 'H₂C₄H₄O₄|0,500 M', C_H2S) + _botella(110, 240, '2', 'NaHC₄H₄O₄|0,300 M', C_HS))
    o.append(_vierte(40, 140, 191, 75, '300 mL', C_H2S) + _vierte(110, 140, 260, 72, '500 mL', C_HS))
    o.append(t(300, 264, '800 mL · pH 4,2', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 150, 95
    o.append(_lupa(cx, cy, r, None))
    for k, (dx, dy) in enumerate(((-35, -60), (35, -60), (-50, -15), (30, -15), (-45, 30), (35, 30))):
        o.append(_el(cx + dx, cy + dy, H2S_ if k % 2 == 0 else HS_, C_H2S if k % 2 == 0 else C_HS, 8))
    o.append(_m(cx - 10, cy + 72, 'Na⁺', C_NA, 11))
    o.append(_txt(450, 62, ['150 mmol H₂C₄H₄O₄', '150 mmol HC₄H₄O₄⁻', '→ MITAD Y MITAD'], MO, 10.5))
    o.append(_txt(450, 130, ['No reaccionan:', 'pareja del 1.er H', '→ TAMPÓN', '→ pH = pKa1 = 4,2'], VE, 10.5))
    return fig(276, ''.join(o))


D['P10-13_L1'] = L13_1
D['P10-13_L2'] = L13_2
D['P10-13_L3'] = L13_3


def L14_1():
    o = [_cab(1, 'Las dos botellas por dentro: cada sal se rompe en sus iones', MO)]
    o.append(_botella(55, 240, '1', 'KH₂PO₄|0,250 M', C_H2PO4))
    cx, cy, r = 205, 150, 82
    o.append(_lupa(cx, cy, r, None))
    it = [('H₂PO₄⁻', C_H2PO4, 19)] * 2 + [('K⁺', C_NA, 12)] * 2
    o.append(_llenar(cx, cy, r, it, 3))
    o.append(t(cx, 262, '1 K⁺ por cada H₂PO₄⁻ (el ÁCIDO)', 10.5, 'bold', C_H2PO4))
    o.append(_botella(395, 240, '2', 'K₂HPO₄|0,320 M', C_HPO4))
    cx, cy = 560, 150
    o.append(_lupa(cx, cy, r, None))
    it = [('HPO₄²⁻', C_HPO4, 19)] * 2 + [('K⁺', C_NA, 12)] * 4
    o.append(_llenar(cx, cy, r, it, 5))
    o.append(t(cx, 262, '2 K⁺ por cada HPO₄²⁻ (la BASE)', 10.5, 'bold', C_HPO4))
    return fig(276, ''.join(o))


def L14_2():
    o = [_cab(2, 'La mezcla: 0,670 L de la botella 1 + 0,330 L de la botella 2', VE)]
    o.append(_botella(40, 240, '1', 'KH₂PO₄|0,250 M', C_H2PO4) + _botella(110, 240, '2', 'K₂HPO₄|0,320 M', C_HPO4))
    o.append(_vierte(40, 140, 191, 75, '0,670 L', C_H2PO4) + _vierte(110, 140, 260, 72, '0,330 L', C_HPO4))
    o.append(_phmetro(2, 40, '7,00', 201, 220, VE))
    o.append(t(300, 264, '1,000 L en total', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 150, 95
    o.append(_lupa(cx, cy, r, None))
    it = [('H₂PO₄⁻', C_H2PO4, 19)] * 5 + [('HPO₄²⁻', C_HPO4, 19)] * 3 + [('K⁺', C_NA, 12)] * 4
    o.append(_llenar(cx, cy, r, it, 7))
    o.append(_txt(480, 62, ['0,1675 mol H₂PO₄⁻', '0,1056 mol HPO₄²⁻', '≈ 5 de ácido : 3 de base'], MO, 10.5))
    o.append(_txt(460, 238, ['No reaccionan → TAMPÓN', 'pareja del 2.º H, más ácido que base', '→ pH 7,00 (un poco menos que 7,20)'], VE, 10.5))
    return fig(290, ''.join(o))


D['P10-14_L1'] = L14_1
D['P10-14_L2'] = L14_2


C_HAC, C_AC = RO, NA


def L15_1():
    o = [_cab(1, 'Vaso 1 · Ácido acético CH₃COOH 0,150 M solo', RO)]
    o.append(_phmetro(18, 52, '2,79', 199, 156, RO))
    o.append(t(300, 266, 'el pH-metro marca 2,79', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 152, 95
    o.append(_lupa(cx, cy, r, None))
    for (dx, dy) in ((-35, -58), (35, -58), (-45, 60), (40, 60)):
        o.append(_el(cx + dx, cy + dy, 'CH₃COOH', C_HAC, 8.5))
    o.append(_el(cx - 34, cy + 6, 'CH₃COOH', C_HAC, 8.5) + _m(cx + 52, cy + 4, 'H₂O', C_H2O, 16))
    o.append(_pasa_h(cx - 25, cy, cx + 46, cy - 2))
    o.append(t(cx - 34, cy + 34, '→ CH₃COO⁻', 10, 'bold', C_AC) + t(cx + 55, cy + 34, '→ H₃O⁺', 10.5, 'bold', RO))
    o.append(_txt(450, 62, ['Ácido débil:', 'da su H al agua', '→ sale H₃O⁺'], RO, 10.5))
    o.append(_txt(450, 128, ['Pero solo', '1 de cada 93', 'lo hace (⇌)'], MO, 10.5))
    return fig(272, ''.join(o))


def L15_2():
    o = [_cab(2, 'Vaso 2 · Acetato de sodio CH₃COONa al 5,00 % solo (otro vaso)', NA)]
    o.append(_bote(45, 235, 'CH₃COONa', NA))
    o.append(_espatula(75, 125, 210, 55))
    o.append(t(300, 266, '5,00 g en 100 mL · pH 9,27', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 152, 95
    o.append(_lupa(cx, cy, r, None))
    for (dx, dy) in ((-35, -58), (35, -58), (-45, 60), (40, 60)):
        o.append(_el(cx + dx, cy + dy, 'CH₃COO⁻', C_AC, 8.5))
    o.append(_m(cx - 80, cy - 14, 'Na⁺', C_NA, 11) + _m(cx + 82, cy + 22, 'Na⁺', C_NA, 11))
    o.append(_m(cx - 34, cy + 4, 'H₂O', C_H2O, 16) + _el(cx + 42, cy + 6, 'CH₃COO⁻', C_AC, 8.5))
    o.append(_pasa_h(cx - 30, cy, cx + 38, cy))
    o.append(t(cx - 38, cy + 34, '→ OH⁻', 10.5, 'bold', C_OH) + t(cx + 44, cy + 36, '→ CH₃COOH', 10, 'bold', C_HAC))
    o.append(_txt(585, 62, ['Base débil:', 'le quita un H', 'al agua → OH⁻'], NA, 10.5))
    o.append(_txt(585, 128, ['Solo 1 de cada', '33 000 lo hace', '(Kb muy pequeña)', 'El Na⁺ no hace', 'nada'], MO, 10.5))
    return fig(272, ''.join(o))


def L15_3():
    o = [_cab(3, 'Vaso 3 · Mezclo 60,0 mL del vaso 1 con 40,0 mL del vaso 2', MO)]
    o.append(_botella(40, 240, '1', 'CH₃COOH|0,150 M', C_HAC) + _botella(110, 240, '2', 'CH₃COONa|0,610 M', C_AC))
    o.append(_vierte(40, 140, 191, 75, '60,0 mL', C_HAC) + _vierte(110, 140, 260, 72, '40,0 mL', C_AC))
    o.append(t(300, 264, '100 mL · pH 5,19', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 150, 95
    o.append(_lupa(cx, cy, r, None))
    pos = ((-30, -58), (30, -58), (-55, -16), (0, -16), (55, -16), (-55, 28), (0, 28), (55, 28))
    for k, (dx, dy) in enumerate(pos):
        acido = k in (1, 6)
        o.append(_el(cx + dx, cy + dy, 'CH₃COOH' if acido else 'CH₃COO⁻', C_HAC if acido else C_AC, 7.5))
    o.append(_m(cx - 25, cy + 68, 'Na⁺', C_NA, 11) + _m(cx + 25, cy + 68, 'Na⁺', C_NA, 11))
    o.append(_txt(450, 62, ['9,0 mmol CH₃COOH', '24,4 mmol CH₃COO⁻', '≈ 1 ácido : 2,7 base'], MO, 10.5))
    o.append(_txt(450, 130, ['No reaccionan:', 'son pareja', '→ TAMPÓN', '→ más base: pH', '5,19 > pKa 4,76'], VE, 10.5))
    return fig(276, ''.join(o))


def L15_4():
    o = [_cab(4, 'Momento 4 · Echo 3,20 mL de HCl 1,000 M al vaso 3', RO)]
    o.append(_botella(50, 240, 'HCl', 'HCl|1,000 M', C_CL))
    o.append(_vierte(50, 140, 191, 75, '3,20 mL', C_CL))
    o.append(_phmetro(88, 196, '5,00', 201, 220, RO))
    o.append(t(300, 264, 'pH 5,19 → 5,00', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 150, 95
    o.append(_lupa(cx, cy, r, None))
    o.append(_m(cx - 45, cy - 40, 'H₃O⁺', C_H3O, 16) + _el(cx + 35, cy - 40, 'CH₃COO⁻', C_AC, 8.5))
    o.append(_pasa_h(cx - 40, cy - 40, cx + 30, cy - 42))
    o.append(t(cx - 45, cy - 12, '→ H₂O', 10, 'bold', C_H2O) + t(cx + 38, cy - 12, '→ CH₃COOH', 10, 'bold', C_HAC))
    o.append(_el(cx - 40, cy + 30, 'CH₃COOH', C_HAC, 8) + _el(cx + 42, cy + 30, 'CH₃COO⁻', C_AC, 8))
    o.append(_m(cx - 5, cy + 68, 'Cl⁻', C_CL, 12) + _m(cx + 40, cy + 66, 'Na⁺', C_NA, 11))
    o.append(_txt(477, 62, ['Cada H₃O⁺ que entra', 'se lo come un CH₃COO⁻', '(→, del todo)'], RO, 10.5))
    o.append(_txt(460, 226, ['Quedan 21,2 CH₃COO⁻', 'y 12,2 CH₃COOH → sigue', 'siendo tampón, pH 5,00'], VE, 10.5))
    return fig(290, ''.join(o))


D['P10-15_L1'] = L15_1
D['P10-15_L2'] = L15_2
D['P10-15_L3'] = L15_3
D['P10-15_L4'] = L15_4


C_HCOOH, C_HCOO = RO, NA


def L16_1():
    o = [_cab(1, 'Momento 1 · Mezclo 30 mL de fórmico con 30 mL de formiato sódico', MO)]
    o.append(_botella(40, 240, '1', 'HCOOH|0,052 M', C_HCOOH) + _botella(110, 240, '2', 'HCOONa|0,060 M', C_HCOO))
    o.append(_vierte(40, 140, 191, 75, '30 mL', C_HCOOH) + _vierte(110, 140, 260, 72, '30 mL', C_HCOO))
    o.append(t(300, 264, '60 mL · pH 3,80', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 150, 95
    o.append(_lupa(cx, cy, r, None))
    pos = ((-30, -58), (30, -58), (-55, -14), (0, -14), (55, -14), (-30, 30), (30, 30))
    for k, (dx, dy) in enumerate(pos):
        acido = k in (0, 3, 5)
        o.append(_el(cx + dx, cy + dy, 'HCOOH' if acido else 'HCOO⁻', C_HCOOH if acido else C_HCOO, 8.5))
    o.append(_m(cx - 45, cy + 68, 'Na⁺', C_NA, 11) + _m(cx, cy + 70, 'Na⁺', C_NA, 11) + _m(cx + 45, cy + 66, 'Na⁺', C_NA, 11))
    o.append(_txt(450, 58, ['1,56 mmol HCOOH', '1,80 mmol HCOO⁻', '1,80 mmol Na⁺'], MO, 10.5))
    o.append(_txt(450, 118, ['No reaccionan:', 'son pareja → TAMPÓN'], VE, 10.5))
    o.append(_txt(450, 165, ['Para Π cuento TODO:', '5,16 mmol en 60 mL'], AZ, 10.5))
    return fig(276, ''.join(o))


def L16_2():
    o = [_cab(2, 'Momento 2 · Echo 3,7 mL de NaOH 0,10 M al vaso', AZ)]
    o.append(_botella(50, 240, 'NaOH', 'NaOH|0,10 M', C_OH))
    o.append(_vierte(50, 140, 191, 75, '3,7 mL', C_OH))
    o.append(_phmetro(88, 196, '4,00', 201, 220, AZ))
    o.append(t(300, 264, 'pH 3,80 → 4,00', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 150, 95
    o.append(_lupa(cx, cy, r, None))
    o.append(_el(cx - 40, cy - 40, 'HCOOH', C_HCOOH, 9) + _m(cx + 40, cy - 40, 'OH⁻', C_OH, 15))
    o.append(_pasa_h(cx - 40, cy - 40, cx + 36, cy - 42))
    o.append(t(cx - 40, cy - 12, '→ HCOO⁻', 10, 'bold', C_HCOO) + t(cx + 42, cy - 12, '→ H₂O', 10, 'bold', C_H2O))
    o.append(_el(cx - 40, cy + 30, 'HCOOH', C_HCOOH, 8.5) + _el(cx + 42, cy + 30, 'HCOO⁻', C_HCOO, 8.5))
    o.append(_m(cx, cy + 68, 'Na⁺', C_NA, 11))
    o.append(_txt(477, 62, ['Cada OH⁻ que entra', 'le quita el H a un HCOOH', '(→, del todo)'], AZ, 10.5))
    o.append(_txt(460, 226, ['Quedan 1,192 HCOOH', 'y 2,168 HCOO⁻ → sigue', 'siendo tampón, pH 4,00'], VE, 10.5))
    return fig(290, ''.join(o))


D['P10-16_L1'] = L16_1
D['P10-16_L2'] = L16_2


def L17_1():
    o = [_cab(1, 'Mezclo 25,0 mL de KH₂PO₄ 0,320 M con 35,0 mL de K₂HPO₄ 0,291 M', MO)]
    o.append(_botella(40, 240, '1', 'KH₂PO₄|0,320 M', C_H2PO4) + _botella(110, 240, '2', 'K₂HPO₄|0,291 M', C_HPO4))
    o.append(_vierte(40, 140, 191, 75, '25,0 mL', C_H2PO4) + _vierte(110, 140, 260, 72, '35,0 mL', C_HPO4))
    o.append(_phmetro(2, 40, '7,31', 201, 220, VE))
    o.append(t(300, 264, '60,0 mL a 37 °C', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 150, 95
    o.append(_lupa(cx, cy, r, None))
    it = [('H₂PO₄⁻', C_H2PO4, 19)] * 2 + [('HPO₄²⁻', C_HPO4, 19)] * 3 + [('K⁺', C_NA, 12)] * 6
    o.append(_llenar(cx, cy, r, it, 4))
    o.append(_txt(480, 62, ['8,00 mmol H₂PO₄⁻', '10,19 mmol HPO₄²⁻', '28,38 mmol K⁺'], MO, 10.5))
    o.append(_txt(460, 226, ['No reaccionan → TAMPÓN', 'pareja del 2.º H, algo más base', '→ pH 7,31 (un poco más que 7,21)'], VE, 10.5))
    return fig(290, ''.join(o))


def L17_2():
    o = [_cab(2, 'La fila del fosfato en el vaso: mucho de los del medio, casi nada de los extremos', VE)]
    datos = (('H₃PO₄', C_H2S, '8,7·10⁻⁷ M', 3), ('H₂PO₄⁻', C_H2PO4, '0,133 M', 46), ('HPO₄²⁻', C_HPO4, '0,170 M', 52), ('PO₄³⁻', AZ, '1,46·10⁻⁶ M', 3.5))
    xs = (90, 270, 450, 630)
    y = 120
    for (s, c, conc, rr), x in zip(datos, xs):
        o.append(f"<circle cx='{x}' cy='{y}' r='{rr}' fill='{c}' fill-opacity='.85'/>")
        o.append(t(x, y + 78, s, 13, 'bold', c) + t(x, y + 96, conc, 11.5, 'bold', '#222'))
    for k, (lab, x1, x2) in enumerate((('Ka1', 110, 215), ('Ka2', 330, 390), ('Ka3', 510, 610))):
        o.append(f"<line x1='{x1}' y1='{y}' x2='{x2}' y2='{y}' stroke='#666' stroke-width='1.8' marker-end='url(#pta)'/>")
        o.append(t((x1 + x2) / 2, y - 10, f'−H ({lab})', 10.5, 'bold', '#555'))
    o.append(caja(30, 232, FW - 60, 46, ['Por cada 150 000 H₂PO₄⁻ hay 1 H₃PO₄ · por cada 116 000 HPO₄²⁻ hay 1 PO₄³⁻',
                                         'Los de los extremos casi no existen, pero el examen pide cuánto hay: se sacan con su Ka'], MO))
    return fig(290, ''.join(o))


D['P10-17_L1'] = L17_1
D['P10-17_L2'] = L17_2


def L18_1():
    o = [_cab(1, 'Vaso 1 · Ácido fórmico HCOOH 0,052 M solo', RO)]
    o.append(_phmetro(18, 52, '2,51', 199, 156, RO))
    o.append(t(300, 266, 'el pH-metro marca 2,51', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 152, 95
    o.append(_lupa(cx, cy, r, None))
    for (dx, dy) in ((-35, -58), (35, -58), (-45, 60), (40, 60)):
        o.append(_el(cx + dx, cy + dy, 'HCOOH', C_HCOOH, 9))
    o.append(_el(cx - 34, cy + 6, 'HCOOH', C_HCOOH, 9) + _m(cx + 52, cy + 4, 'H₂O', C_H2O, 16))
    o.append(_pasa_h(cx - 25, cy, cx + 46, cy - 2))
    o.append(t(cx - 34, cy + 34, '→ HCOO⁻', 10, 'bold', C_HCOO) + t(cx + 55, cy + 34, '→ H₃O⁺', 10.5, 'bold', RO))
    o.append(_txt(450, 62, ['Ácido débil:', 'da su H al agua', '→ sale H₃O⁺'], RO, 10.5))
    o.append(_txt(450, 128, ['Solo 1 de cada', '17 lo hace (⇌)'], MO, 10.5))
    return fig(272, ''.join(o))


def L18_2():
    o = [_cab(2, 'Vaso 2 · Formiato sódico HCOONa 0,060 M solo (otro vaso)', NA)]
    o.append(_phmetro(18, 52, '8,26', 199, 156, NA))
    o.append(t(300, 266, 'el pH-metro marca 8,26', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 152, 95
    o.append(_lupa(cx, cy, r, None))
    for (dx, dy) in ((-35, -58), (35, -58), (-45, 60), (40, 60)):
        o.append(_el(cx + dx, cy + dy, 'HCOO⁻', C_HCOO, 9))
    o.append(_m(cx - 80, cy - 14, 'Na⁺', C_NA, 11) + _m(cx + 82, cy + 22, 'Na⁺', C_NA, 11))
    o.append(_m(cx - 34, cy + 4, 'H₂O', C_H2O, 16) + _el(cx + 40, cy + 6, 'HCOO⁻', C_HCOO, 9))
    o.append(_pasa_h(cx - 30, cy, cx + 38, cy))
    o.append(t(cx - 38, cy + 34, '→ OH⁻', 10.5, 'bold', C_OH) + t(cx + 44, cy + 36, '→ HCOOH', 10, 'bold', C_HCOOH))
    o.append(_txt(450, 62, ['Base débil:', 'le quita un H', 'al agua → OH⁻'], NA, 10.5))
    o.append(_txt(450, 128, ['Solo 1 de cada', '33 000 lo hace', 'El Na⁺ no hace', 'nada'], MO, 10.5))
    return fig(272, ''.join(o))


def L18_3():
    o = [_cab(3, 'Vaso 3 · Mezclo 30 mL del vaso 1 con 20 mL del vaso 2', MO)]
    o.append(_botella(40, 240, '1', 'HCOOH|0,052 M', C_HCOOH) + _botella(110, 240, '2', 'HCOONa|0,060 M', C_HCOO))
    o.append(_vierte(40, 140, 191, 75, '30 mL', C_HCOOH) + _vierte(110, 140, 260, 72, '20 mL', C_HCOO))
    o.append(t(300, 264, '50 mL · pH 3,63', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 150, 95
    o.append(_lupa(cx, cy, r, None))
    pos = ((-30, -58), (30, -58), (-55, -14), (0, -14), (55, -14), (-30, 30), (30, 30))
    for k, (dx, dy) in enumerate(pos):
        acido = k in (0, 2, 4, 6)
        o.append(_el(cx + dx, cy + dy, 'HCOOH' if acido else 'HCOO⁻', C_HCOOH if acido else C_HCOO, 8.5))
    o.append(_m(cx - 45, cy + 68, 'Na⁺', C_NA, 11) + _m(cx, cy + 70, 'Na⁺', C_NA, 11) + _m(cx + 45, cy + 66, 'Na⁺', C_NA, 11))
    o.append(_txt(450, 62, ['1,56 mmol HCOOH', '1,20 mmol HCOO⁻', '≈ 4 ácido : 3 base'], MO, 10.5))
    o.append(_txt(450, 130, ['No reaccionan:', 'son pareja → TAMPÓN', 'más ácido: pH 3,63', '< pKa 3,74'], VE, 10.5))
    return fig(276, ''.join(o))


def L18_4():
    o = [_cab(4, 'Momento 4 · Quiero subir a pH 4,00: echo 5,8 mL de NaOH 0,10 M', AZ)]
    o.append(_botella(50, 240, 'NaOH', 'NaOH|0,10 M', C_OH))
    o.append(_vierte(50, 140, 191, 75, '5,8 mL', C_OH))
    o.append(_phmetro(88, 196, '4,00', 201, 220, AZ))
    o.append(t(300, 264, 'pH 3,63 → 4,00', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 150, 95
    o.append(_lupa(cx, cy, r, None))
    o.append(_el(cx - 40, cy - 40, 'HCOOH', C_HCOOH, 9) + _m(cx + 40, cy - 40, 'OH⁻', C_OH, 15))
    o.append(_pasa_h(cx - 40, cy - 40, cx + 36, cy - 42))
    o.append(t(cx - 40, cy - 12, '→ HCOO⁻', 10, 'bold', C_HCOO) + t(cx + 42, cy - 12, '→ H₂O', 10, 'bold', C_H2O))
    o.append(_el(cx - 40, cy + 30, 'HCOOH', C_HCOOH, 8.5) + _el(cx + 42, cy + 30, 'HCOO⁻', C_HCOO, 8.5))
    o.append(_m(cx, cy + 68, 'Na⁺', C_NA, 11))
    o.append(_txt(477, 62, ['Cada OH⁻ que entra', 'le quita el H a un HCOOH', '(→, del todo)'], AZ, 10.5))
    o.append(_txt(460, 226, ['Quedan 0,979 HCOOH', 'y 1,781 HCOO⁻ → sigue', 'siendo tampón, pH 4,00'], VE, 10.5))
    return fig(290, ''.join(o))


D['P10-18_L1'] = L18_1
D['P10-18_L2'] = L18_2
D['P10-18_L3'] = L18_3
D['P10-18_L4'] = L18_4


C_H3PO4 = RO


def L19_1():
    o = [_cab(1, 'Disolución 1 · 5,00 mL de H₃PO₄ concentrado, con agua hasta 250 mL', RO)]
    o.append(_botella(50, 240, 'H₃PO₄', '85 %|1,88 g/mL', C_H3PO4))
    o.append(_vierte(50, 140, 191, 75, '5,00 mL', C_H3PO4))
    o.append(_phmetro(88, 196, '1,34', 201, 220, RO))
    o.append(t(300, 264, '250 mL · 0,326 M', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 150, 95
    o.append(_lupa(cx, cy, r, None))
    for (dx, dy) in ((-35, -58), (35, -58), (-45, 60), (40, 60)):
        o.append(_el(cx + dx, cy + dy, 'H₃PO₄', C_H3PO4, 9))
    o.append(_el(cx - 34, cy + 6, 'H₃PO₄', C_H3PO4, 9) + _m(cx + 52, cy + 4, 'H₂O', C_H2O, 16))
    o.append(_pasa_h(cx - 25, cy, cx + 46, cy - 2))
    o.append(t(cx - 34, cy + 34, '→ H₂PO₄⁻', 10, 'bold', C_H2PO4) + t(cx + 55, cy + 34, '→ H₃O⁺', 10.5, 'bold', RO))
    o.append(_txt(477, 62, ['Ácido débil, pero no', 'tanto: suelta el 1.er H', '1 de cada 7 (⇌)'], RO, 10.5))
    return fig(276, ''.join(o))


def L19_2():
    o = [_cab(2, 'Disolución 2 · 15,00 g de KH₂PO₄ en agua hasta 250 mL (otro vaso)', MO)]
    o.append(_bote(45, 235, 'KH₂PO₄', MO))
    o.append(_espatula(75, 125, 210, 55))
    o.append(_phmetro(88, 196, '4,67', 201, 222, MO))
    o.append(t(300, 266, '250 mL · 0,441 M', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 152, 95
    o.append(_lupa(cx, cy, r, None))
    for (dx, dy) in ((-35, -58), (35, -58), (-45, 60), (40, 60)):
        o.append(_el(cx + dx, cy + dy, 'H₂PO₄⁻', C_H2PO4, 8.5))
    o.append(_m(cx - 80, cy - 14, 'K⁺', C_NA, 11) + _m(cx + 82, cy + 22, 'K⁺', C_NA, 11))
    o.append(_el(cx - 30, cy + 6, 'H₂PO₄⁻', C_H2PO4, 8.5) + _el(cx + 38, cy + 6, 'H₂PO₄⁻', C_H2PO4, 8.5))
    o.append(_pasa_h(cx - 30, cy, cx + 38, cy))
    o.append(t(cx - 32, cy + 36, '→ HPO₄²⁻', 10, 'bold', C_HPO4) + t(cx + 42, cy + 36, '→ H₃PO₄', 10, 'bold', C_H3PO4))
    o.append(_txt(477, 62, ['Está EN MEDIO:', 'uno da su H, otro lo coge', '→ anfótero, pH a mitad', 'de 2,12 y 7,21'], MO, 10.5))
    return fig(276, ''.join(o))


def L19_3():
    o = [_cab(3, 'Mezcla · Junto las dos disoluciones enteras: 250 mL + 250 mL', VE)]
    o.append(_botella(40, 240, '1', 'H₃PO₄|0,326 M', C_H3PO4) + _botella(110, 240, '2', 'KH₂PO₄|0,441 M', C_H2PO4))
    o.append(_vierte(40, 140, 191, 75, '250 mL', C_H3PO4) + _vierte(110, 140, 260, 72, '250 mL', C_H2PO4))
    o.append(t(300, 264, '500 mL · pH 2,25', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 150, 95
    o.append(_lupa(cx, cy, r, None))
    pos = ((-30, -58), (30, -58), (-55, -14), (0, -14), (55, -14), (-30, 30), (30, 30))
    for k, (dx, dy) in enumerate(pos):
        acido = k in (0, 3, 6)
        o.append(_el(cx + dx, cy + dy, 'H₃PO₄' if acido else 'H₂PO₄⁻', C_H3PO4 if acido else C_H2PO4, 8.5))
    o.append(_m(cx - 45, cy + 68, 'K⁺', C_NA, 11) + _m(cx, cy + 70, 'K⁺', C_NA, 11) + _m(cx + 45, cy + 66, 'K⁺', C_NA, 11))
    o.append(_txt(450, 62, ['0,163 M H₃PO₄', '0,220 M H₂PO₄⁻', '0,220 M K⁺'], MO, 10.5))
    o.append(_txt(450, 130, ['No reaccionan:', 'pareja del 1.er H', '→ TAMPÓN, pKa1', '→ pH 2,25'], VE, 10.5))
    return fig(276, ''.join(o))


D['P10-19_L1'] = L19_1
D['P10-19_L2'] = L19_2
D['P10-19_L3'] = L19_3


def _esc_tampon(n, titulo, col, ph, items, txt1, txt2, seed=3):
    """Vaso con el tampón ya hecho, pH-metro y lupa."""
    o = [_cab(n, titulo, col)]
    o.append(_phmetro(18, 52, ph, 199, 156, col))
    o.append(t(300, 266, f'el pH-metro marca {ph}', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 152, 95
    o.append(_lupa(cx, cy, r, None))
    o.append(_llenar(cx, cy, r, items, seed))
    o.append(_txt(450, 62, txt1, MO, 10.5))
    o.append(_txt(450, 140, txt2, VE, 10.5))
    return fig(272, ''.join(o))


def _fila_fosfato(n, titulo, col, datos, lineas):
    """La fila H₃PO₄ → H₂PO₄⁻ → HPO₄²⁻ → PO₄³⁻ con círculos del tamaño de lo que hay. datos = [(conc_txt, radio)] x4."""
    o = [_cab(n, titulo, col)]
    nombres = (('H₃PO₄', C_H2S), ('H₂PO₄⁻', C_H2PO4), ('HPO₄²⁻', C_HPO4), ('PO₄³⁻', AZ))
    xs = (90, 270, 450, 630)
    y = 120
    for ((s, c), (conc, rr), x) in zip(nombres, datos, xs):
        o.append(f"<circle cx='{x}' cy='{y}' r='{rr}' fill='{c}' fill-opacity='.85'/>")
        o.append(t(x, y + 78, s, 13, 'bold', c) + t(x, y + 96, conc, 11.5, 'bold', '#222'))
    for lab, x1, x2 in (('Ka1', 110, 215), ('Ka2', 330, 390), ('Ka3', 510, 610)):
        o.append(f"<line x1='{x1}' y1='{y}' x2='{x2}' y2='{y}' stroke='#666' stroke-width='1.8' marker-end='url(#pta)'/>")
        o.append(t((x1 + x2) / 2, y - 10, f'−H ({lab})', 10.5, 'bold', '#555'))
    o.append(caja(30, 232, FW - 60, 46, lineas, MO))
    return fig(290, ''.join(o))


def L20_1():
    it = [('H₂PO₄⁻', C_H2PO4, 19)] * 2 + [('HPO₄²⁻', C_HPO4, 19)] * 3 + [('Na⁺', C_NA, 12)] * 6
    return _esc_tampon(1, 'El tampón NaH₂PO₄ 0,10 M / Na₂HPO₄ 0,15 M (ya hecho)', VE, '7,4', it,
                       ['0,10 M H₂PO₄⁻', '0,15 M HPO₄²⁻', '0,40 M Na⁺'], ['Pareja del 2.º H', '→ pKa2', 'más base →', 'pH > 7,21'])


def L20_2():
    return _fila_fosfato(2, 'La fila del fosfato en este vaso (pH 7,4)', VE,
                         (('5,3·10⁻⁷ M', 3), ('0,10 M', 40), ('0,15 M', 49), ('1,6·10⁻⁶ M', 3.5)),
                         ['Los del medio los echo yo; los de los extremos salen con su Ka y el H₃O⁺',
                          'H₃PO₄: despejo de la Ka1 · PO₄³⁻: despejo de la Ka3 (como en el P10-17)'])


def L21_1():
    it = [('HPO₄²⁻', C_HPO4, 19)] * 3 + [('PO₄³⁻', AZ, 19)] * 2 + [('Na⁺', C_NA, 12)] * 7
    return _esc_tampon(1, 'El tampón Na₂HPO₄ 0,15 M / Na₃PO₄ 0,10 M (ya hecho)', AZ, '12,20', it,
                       ['0,15 M HPO₄²⁻', '0,10 M PO₄³⁻', '0,60 M Na⁺'], ['Pareja del 3.er H', '→ pKa3 = 12,38', 'más ácido →', 'pH < 12,38'], 5)


def L21_2():
    return _fila_fosfato(2, 'La fila del fosfato en este vaso (pH 12,20): todo está a la derecha', AZ,
                         (('1,29·10⁻¹⁶ M', 2), ('1,53·10⁻⁶ M', 3.5), ('0,15 M', 49), ('0,10 M', 40)),
                         ['Hacia atrás, de una en una: H₂PO₄⁻ con la Ka2, y con ese valor el H₃PO₄ con la Ka1',
                          'Cada paso hacia la izquierda, muchísimo menos: a pH 12 casi nadie quiere coger un H'])


D['P10-20_L1'] = L20_1
D['P10-20_L2'] = L20_2
D['P10-21_L1'] = L21_1
D['P10-21_L2'] = L21_2


def L22_1():
    o = [_cab(1, '¿Qué pareja elijo? La que tiene el pKa más cerca de 5,00', MO)]
    X = lambda ph: 70 + ph * 78
    ya = 240
    o.append(f"<line x1='{X(0)}' y1='{ya}' x2='{X(8)}' y2='{ya}' stroke='#333' stroke-width='1.8'/>")
    for k in range(9):
        o.append(f"<line x1='{X(k)}' y1='{ya-5}' x2='{X(k)}' y2='{ya+5}' stroke='#333' stroke-width='1.5'/>" + t(X(k), ya + 20, str(k), 11, 'bold', '#333'))
    o.append(t(X(8) + 6, ya + 20, 'pH', 11, 'bold', '#333', 'start'))
    filas = (('H₃PO₄ / H₂PO₄⁻', 2.15, '2,15', C_H2S, 80), ('HCOOH / HCOO⁻', 3.74, '3,74', NA, 130), ('CH₃COOH / CH₃COO⁻', 4.74, '4,74', VE, 180))
    for nom, pk, pks, c, y in filas:
        o.append(f"<rect x='{X(pk-1)}' y='{y-9}' width='{X(pk+1)-X(pk-1)}' height='18' rx='9' fill='{c}' fill-opacity='.25' stroke='{c}' stroke-width='1.5'/>")
        o.append(f"<circle cx='{X(pk)}' cy='{y}' r='6' fill='{c}'/>")
        o.append(t(X(pk), y - 14, f'pKa {pks}', 10.5, 'bold', c))
        o.append(t(X(pk - 1) - 10, y + 4, nom, 11, 'bold', c, 'end'))
    o.append(f"<line x1='{X(5)}' y1='52' x2='{X(5)}' y2='{ya}' stroke='{RO}' stroke-width='2.5' stroke-dasharray='6 4'/>")
    o.append(t(X(5), 48, 'quiero pH 5,00', 11, 'bold', RO))
    o.append(t(X(4), 272, 'Cada franja = pKa ± 1: donde esa pareja regula. Solo la del acético llega a 5,00 (y con su pKa a solo 0,26).', 10.5, 'bold', '#333'))
    return fig(284, ''.join(o))


def L22_2():
    o = [_cab(2, 'Mezclo 177 mL de CH₃COOH 0,150 M con 323 mL de CH₃COONa 0,150 M', VE)]
    o.append(_botella(40, 240, '1', 'CH₃COOH|0,150 M', C_HAC) + _botella(110, 240, '2', 'CH₃COONa|0,150 M', C_AC))
    o.append(_vierte(40, 140, 191, 75, '177 mL', C_HAC) + _vierte(110, 140, 260, 72, '323 mL', C_AC))
    o.append(_phmetro(2, 40, '5,00', 201, 220, VE))
    o.append(t(300, 264, '500 mL en total', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 150, 95
    o.append(_lupa(cx, cy, r, None))
    pos = ((-30, -58), (30, -58), (-55, -14), (0, -14), (55, -14), (-55, 30), (0, 30), (55, 30))
    for k, (dx, dy) in enumerate(pos):
        acido = k in (0, 3, 7)
        o.append(_el(cx + dx, cy + dy, 'CH₃COOH' if acido else 'CH₃COO⁻', C_HAC if acido else C_AC, 7.5))
    o.append(_m(cx - 25, cy + 68, 'Na⁺', C_NA, 11) + _m(cx + 25, cy + 68, 'Na⁺', C_NA, 11))
    o.append(_txt(477, 62, ['26,6 mmol CH₃COOH', '48,4 mmol CH₃COO⁻', '≈ 1 ácido : 1,8 base'], MO, 10.5))
    o.append(_txt(460, 226, ['No reaccionan → TAMPÓN', 'más base que ácido', '→ pH 5,00 (un poco más que 4,74)'], VE, 10.5))
    return fig(290, ''.join(o))


def L22_3():
    o = [_cab(3, 'Echo NaOH hasta que el tampón ya no puede más (19,8 mmol = 792 mg)', AZ)]
    o.append(_bote(45, 235, 'NaOH', AZ))
    o.append(_espatula(75, 125, 210, 53))
    o.append(_phmetro(88, 196, '5,74', 201, 220, AZ))
    o.append(t(300, 264, 'pH 5,00 → 5,74 = pKa + 1', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 150, 95
    o.append(_lupa(cx, cy, r, None))
    pos = ((-30, -58), (30, -58), (-55, -14), (0, -14), (55, -14), (-55, 30), (0, 30), (55, 30))
    for k, (dx, dy) in enumerate(pos):
        acido = k == 3
        o.append(_el(cx + dx, cy + dy, 'CH₃COOH' if acido else 'CH₃COO⁻', C_HAC if acido else C_AC, 7.5))
    o.append(_m(cx - 25, cy + 68, 'Na⁺', C_NA, 11) + _m(cx + 25, cy + 68, 'Na⁺', C_NA, 11))
    o.append(_txt(477, 62, ['Quedan 6,8 CH₃COOH', 'y 68,2 CH₃COO⁻', '→ 1 ácido : 10 base'], AZ, 10.5))
    o.append(_txt(460, 226, ['Casi no queda CH₃COOH para', 'comerse más OH⁻: deja de', 'ser eficaz'], RO, 10.5))
    return fig(290, ''.join(o))


D['P10-22_L1'] = L22_1
D['P10-22_L2'] = L22_2
D['P10-22_L3'] = L22_3


# ------------------------------------------------------------------ Tipo C: escenas genéricas
def _esp(x, y, s, col, fs=9):
    """Especie: bolita si la fórmula es corta, elipse si es larga."""
    return _m(x, y, s, col, 16) if len(s) <= 4 else _el(x, y, s, col, fs)


def _esc_echo(n, titulo, col, solido, formula, etiqueta, ph, ph_txt, donor, acceptor, prod_d, prod_a,
              quedan, ion, txt1, txt2):
    """Echo un fuerte (sólido o de botella) a un vaso; en la lupa, el H⁺ pasa del dador al aceptor.
    donor/acceptor/prod_d/prod_a/quedan[i]/ion = (fórmula, color)."""
    o = [_cab(n, titulo, col)]
    cx, cy, r = 300, 150, 95
    if solido:
        o.append(_bote(45, 235, formula, col) + _espatula(75, 125, cx - r + 5, cy - r - 2))
        o.append(t(110, 92, etiqueta, 10.5, 'bold', col))
    else:
        o.append(_botella(50, 240, formula.split('|')[0], formula, col))
        o.append(_vierte(50, 140, cx - r - 14, cy - r + 20, etiqueta, col))
    o.append(_lupa(cx, cy, r, None))
    o.append(_phmetro(88, 196, ph, cx - r - 4, cy + 70, col))
    o.append(t(cx, cy + r + 19, ph_txt, 10.5, 'bold', '#333'))
    o.append(_esp(cx - 40, cy - 40, *donor) + _esp(cx + 40, cy - 40, *acceptor))
    o.append(_pasa_h(cx - 40, cy - 40, cx + 36, cy - 42))
    o.append(t(cx - 40, cy - 12, '→ ' + prod_d[0], 10, 'bold', prod_d[1]) + t(cx + 42, cy - 12, '→ ' + prod_a[0], 10, 'bold', prod_a[1]))
    o.append(_esp(cx - 42, cy + 30, *quedan[0], 8.5) + _esp(cx + 42, cy + 30, *quedan[1], 8.5))
    if ion:
        o.append(_m(cx, cy + 68, ion[0], ion[1], 11))
    o.append(_txt(470, 62, txt1, col, 10.5))
    o.append(_txt(470, 190, txt2, VE, 10.5))
    return fig(290, ''.join(o))


def _esc_vaso(n, titulo, col, ph, ph_txt, especies, txt1, txt2):
    """Vaso de partida con pH-metro y lupa; especies = lista de (fórmula, color) que se colocan en 3 filas."""
    o = [_cab(n, titulo, col)]
    o.append(_phmetro(18, 52, ph, 199, 156, col))
    o.append(t(300, 266, ph_txt, 10.5, 'bold', '#333'))
    cx, cy, r = 300, 152, 95
    o.append(_lupa(cx, cy, r, None))
    pos = ((-30, -55), (30, -55), (-55, -12), (0, -12), (55, -12), (-30, 32), (30, 32), (-25, 68), (25, 68))
    for (s, c), (dx, dy) in zip(especies, pos):
        o.append(_esp(cx + dx, cy + dy, s, c, 8) if len(s) > 4 else _m(cx + dx, cy + dy, s, c, 12))
    o.append(_txt(450, 62, txt1, col, 10.5))
    o.append(_txt(450, 140, txt2, MO, 10.5))
    return fig(272, ''.join(o))


C_K = C_NA


def L23_1():
    esp = [('H₂PO₄⁻', C_H2PO4)] * 7 + [('K⁺', C_K)] * 2
    return _esc_vaso(1, 'Momento 1 · 500 mL de KH₂PO₄ 0,800 M (antes de echar nada)', MO, '4,68', '400 mmol de H₂PO₄⁻', esp,
                     ['Solo H₂PO₄⁻:', 'anfótero', '→ pH 4,68'], ['Quiero 7,00:', 'hay que SUBIR', '→ echo una base', '(KOH)'])


def L23_2():
    return _esc_echo(2, 'Momento 2 · Echo 8,68 g de KOH sólido (154,7 mmol)', AZ, True, 'KOH', '8,68 g', '7,00', 'pH 4,68 → 7,00',
                     ('H₂PO₄⁻', C_H2PO4), ('OH⁻', C_OH), ('HPO₄²⁻', C_HPO4), ('H₂O', C_H2O),
                     (('H₂PO₄⁻', C_H2PO4), ('HPO₄²⁻', C_HPO4)), ('K⁺', C_K),
                     ['Cada OH⁻ le quita el', '2.º H a un H₂PO₄⁻', '(→, del todo)'],
                     ['Quedan 245,3 H₂PO₄⁻', 'y 154,7 HPO₄²⁻ → TAMPÓN', 'del 2.º H, pH 7,00'])


D['P10-23_L1'] = L23_1
D['P10-23_L2'] = L23_2


def _esc_debil(n, titulo, col, ph, ph_txt, esp, es_acido, prod_esp, prod_agua, iones, txt1, txt2):
    """Un ácido o base débil solo en agua: en la lupa, uno de ellos cambia un H con el agua.
    esp/prod_esp/prod_agua = (fórmula, color); iones = lista de (fórmula, color) espectadores."""
    o = [_cab(n, titulo, col)]
    o.append(_phmetro(18, 52, ph, 199, 156, col))
    o.append(t(300, 266, ph_txt, 10.5, 'bold', '#333'))
    cx, cy, r = 300, 152, 95
    o.append(_lupa(cx, cy, r, None))
    fs = 8 if len(esp[0]) > 9 else 9
    for (dx, dy) in ((-35, -58), (35, -58), (-45, 60), (40, 60)):
        o.append(_esp(cx + dx, cy + dy, esp[0], esp[1], fs))
    if es_acido:
        o.append(_esp(cx - 36, cy + 6, esp[0], esp[1], fs) + _m(cx + 52, cy + 4, 'H₂O', C_H2O, 16))
        o.append(_pasa_h(cx - 25, cy, cx + 46, cy - 2))
        o.append(t(cx - 36, cy + 34, '→ ' + prod_esp[0], 9.5, 'bold', prod_esp[1]) + t(cx + 55, cy + 34, '→ ' + prod_agua[0], 10.5, 'bold', prod_agua[1]))
    else:
        o.append(_m(cx - 44, cy + 4, 'H₂O', C_H2O, 16) + _esp(cx + 36, cy + 6, esp[0], esp[1], fs))
        o.append(_pasa_h(cx - 40, cy, cx + 30, cy))
        o.append(t(cx - 46, cy + 34, '→ ' + prod_agua[0], 10.5, 'bold', prod_agua[1]) + t(cx + 38, cy + 34, '→ ' + prod_esp[0], 9.5, 'bold', prod_esp[1]))
    for k, (s, c) in enumerate(iones[:2]):
        o.append(_m(cx - 80 + k * 162, cy - 14 + k * 36, s, c, 11))
    o.append(_txt(450, 62, txt1, col, 10.5))
    o.append(_txt(450, 140, txt2, MO, 10.5))
    return fig(272, ''.join(o))


TRIS, TRISH = '(HOCH₂)₃CNH₂', '(HOCH₂)₃CNH₃⁺'
C_TRIS, C_TRISH = AZ, NA


def L24_1():
    return _esc_debil(1, 'Momento 1 · 100 mL de (HOCH₂)₃CNH₂ 0,80 M solo', AZ, '10,98', '80 mmol de base · pH 10,98',
                      (TRIS, C_TRIS), False, (TRISH, C_TRISH), ('OH⁻', C_OH), [],
                      ['Base débil:', 'le quita un H', 'al agua → OH⁻'], ['Solo 1 de cada 830', 'Quiero pH 8,00:', 'hay que BAJAR', '→ echo HCl'])


def L24_2():
    return _esc_echo(2, 'Momento 2 · Echo 28,5 mL de HCl 1,5 M (42,8 mmol)', RO, False, 'HCl|1,5 M', '28,5 mL', '8,00', 'pH 10,98 → 8,00',
                     ('H₃O⁺', C_H3O), (TRIS, C_TRIS), ('H₂O', C_H2O), (TRISH, C_TRISH),
                     ((TRIS, C_TRIS), (TRISH, C_TRISH)), ('Cl⁻', C_CL),
                     ['Cada H₃O⁺ le da su H', 'a un (HOCH₂)₃CNH₂', '(→, del todo)'],
                     ['Quedan 37,2 de base', 'y 42,8 de ácido → TAMPÓN', 'casi mitad y mitad, pH 8,00'])


D['P10-24_L1'] = L24_1
D['P10-24_L2'] = L24_2


def L25_1():
    esp = [('HPO₄²⁻', C_HPO4)] * 7 + [('K⁺', C_K)] * 2
    return _esc_vaso(1, 'Momento 1 · 100 mL de K₂HPO₄ 0,500 M (antes del HCl)', VE, '9,79', '50 mmol de HPO₄²⁻', esp,
                     ['Solo HPO₄²⁻:', 'está en medio', '(2.º y 3.er H)', '→ anfótero'], ['pH = media de', 'pKa2 y pKa3', '= 9,79'])


def L25_2():
    return _esc_echo(2, 'Momento 2 · Echo 20,0 mL de HCl 0,90 M (18 mmol)', RO, False, 'HCl|0,90 M', '20,0 mL', '7,45', 'pH 9,79 → 7,45 · 120 mL',
                     ('H₃O⁺', C_H3O), ('HPO₄²⁻', C_HPO4), ('H₂O', C_H2O), ('H₂PO₄⁻', C_H2PO4),
                     (('HPO₄²⁻', C_HPO4), ('H₂PO₄⁻', C_H2PO4)), ('Cl⁻', C_CL),
                     ['Cada H₃O⁺ le da su H', 'a un HPO₄²⁻', '(→, del todo)'],
                     ['Quedan 32 HPO₄²⁻ y se', 'forman 18 H₂PO₄⁻ → TAMPÓN', 'del 2.º H, pH 7,45'])


D['P10-25_L1'] = L25_1
D['P10-25_L2'] = L25_2


def _esc_mido(n, titulo, col, formula, etiqueta, vaso_txt, especies, txt1, txt2):
    """Mido un volumen de una botella y lo echo a un vaso vacío; lupa con lo que hay."""
    o = [_cab(n, titulo, col)]
    o.append(_botella(50, 240, '', formula, col))
    o.append(_vierte(50, 140, 191, 75, etiqueta, col))
    o.append(t(300, 264, vaso_txt, 10.5, 'bold', '#333'))
    cx, cy, r = 300, 150, 95
    o.append(_lupa(cx, cy, r, None))
    pos = ((-40, -55), (40, -55), (-40, -10), (40, -10), (-40, 35), (40, 35), (0, 72))
    for (s, c), (dx, dy) in zip(especies, pos):
        o.append(_esp(cx + dx, cy + dy, s, c, 8) if len(s) > 4 else _m(cx + dx, cy + dy, s, c, 12))
    o.append(_txt(460, 46, txt1, col, 10.5))
    o.append(_txt(460, 106, txt2, MO, 10.5))
    return fig(276, ''.join(o))


TEA_, TEAH_ = '(CH₃CH₂)₃N', '(CH₃CH₂)₃NH⁺'


def L26_1():
    return _esc_mido(1, 'Momento 1 · Mido 125 mL de (CH₃CH₂)₃N 0,200 M (25 mmol)', C_TEA, '(CH₃CH₂)₃N|0,200 M', '125 mL',
                     'matraz de 500 mL', [(TEA_, C_TEA)] * 6,
                     ['Todo el tampón', 'sale de aquí:', '25 mmol de base'], ['Luego el HCl convierte', 'una parte en su ácido'])


def L26_2():
    return _esc_echo(2, 'Momento 2 · Echo 4,5 mL de HCl 2,0 M (9,0 mmol) y agua hasta 500 mL', RO, False, 'HCl|2,0 M', '4,5 mL', '11,0',
                     '500 mL · pH 11,0', ('H₃O⁺', C_H3O), (TEA_, C_TEA), ('H₂O', C_H2O), (TEAH_, C_TEAH),
                     ((TEA_, C_TEA), (TEAH_, C_TEAH)), ('Cl⁻', C_CL),
                     ['Cada H₃O⁺ le da su H', 'a una (CH₃CH₂)₃N', '(→, del todo)'],
                     ['Quedan 16,0 de base y', '9,0 de ácido → TAMPÓN', '25 mmol en total, pH 11,0'])


D['P10-26_L1'] = L26_1
D['P10-26_L2'] = L26_2


def L27_1():
    esp = [('HCO₃⁻', C_HCO3)] * 7 + [('Na⁺', C_NA)] * 2
    return _esc_vaso(1, 'Momento 1 · 100 mL de NaHCO₃ 0,450 M (antes de nada)', NA, '8,34', '45 mmol de HCO₃⁻', esp,
                     ['Solo HCO₃⁻:', 'anfótero', '→ pH 8,34'], ['Quiero 6,70:', 'hay que BAJAR', '→ echo HCl', '(no NaOH)'])


def L27_2():
    return _esc_echo(2, 'Momento 2 · Echo 27,8 mL de HCl 0,500 M (13,9 mmol)', RO, False, 'HCl|0,500 M', '27,8 mL', '6,70', 'pH 8,34 → 6,70',
                     ('H₃O⁺', C_H3O), ('HCO₃⁻', C_HCO3), ('H₂O', C_H2O), ('H₂CO₃', C_H2CO3),
                     (('HCO₃⁻', C_HCO3), ('H₂CO₃', C_H2CO3)), ('Cl⁻', C_CL),
                     ['Cada H₃O⁺ le da su H', 'a un HCO₃⁻', '(→, del todo)'],
                     ['Quedan 31,1 HCO₃⁻ y se', 'forman 13,9 H₂CO₃ → TAMPÓN', 'del 1.er H, pH 6,70'])


def L27_3():
    esp = [('HCO₃⁻', C_HCO3), ('Na⁺', C_NA), ('H₂CO₃', C_H2CO3), ('Cl⁻', C_CL), ('Na⁺', C_NA), ('HCO₃⁻', C_HCO3)]
    return _esc_mido(3, 'Momento 3 · Añado 176 mL de agua: el vaso llega a 304 mL', AZ, 'agua|destilada', '176 mL',
                     '304 mL · pH 6,70 (no cambia)', esp,
                     ['103,9 mmol de cosas', 'disueltas en 304 mL', '= 0,342 M'], ['= lo mismo que el', 'NaCl al 1 %: misma Π'])


D['P10-27_L1'] = L27_1
D['P10-27_L2'] = L27_2
D['P10-27_L3'] = L27_3
C_H3CIT, C_H2CIT, C_HCIT, C_CIT = RO, NA, VE, AZ


def _fila_cit(n, titulo, col, datos, lineas, marca=None):
    """La fila H₃Cit → H₂Cit⁻ → HCit²⁻ → Cit³⁻ con círculos del tamaño de lo que hay."""
    o = [_cab(n, titulo, col)]
    nombres = (('H₃Cit', C_H3CIT), ('H₂Cit⁻', C_H2CIT), ('HCit²⁻', C_HCIT), ('Cit³⁻', C_CIT))
    xs = (90, 270, 450, 630)
    y = 120
    for ((s, c), (conc, rr), x) in zip(nombres, datos, xs):
        o.append(f"<circle cx='{x}' cy='{y}' r='{rr}' fill='{c}' fill-opacity='.85'/>")
        o.append(t(x, y + 78, s, 13, 'bold', c) + t(x, y + 96, conc, 11.5, 'bold', '#222'))
    for lab, x1, x2 in (('pKa1 3,15', 120, 225), ('pKa2 4,77', 310, 405), ('pKa3 6,39', 485, 595)):
        o.append(f"<line x1='{x1}' y1='{y}' x2='{x2}' y2='{y}' stroke='#666' stroke-width='1.8' marker-end='url(#pta)'/>")
        o.append(t((x1 + x2) / 2, y - 10, lab, 10.5, 'bold', '#555'))
    if marca:
        o.append(f"<rect x='{marca[0]}' y='58' width='{marca[1]}' height='120' rx='10' fill='none' stroke='{MO}' stroke-width='2.5' stroke-dasharray='7 4'/>")
    o.append(caja(30, 232, FW - 60, 46, lineas, MO))
    return fig(290, ''.join(o))


def L28_1():
    return _fila_cit(1, 'El ácido cítrico tiene TRES H que puede soltar: ¿qué pareja queda a pH 5,00?', RO,
                     (('50 mmol', 40), ('', 0), ('', 0), ('', 0)),
                     ['Al principio todo es H₃Cit. pH 5,00 cae entre pKa2 (4,77) y pKa3 (6,39), pegado al pKa2',
                      '→ la pareja final es H₂Cit⁻ / HCit²⁻ (la del recuadro): hay que quitar el 1.er H entero y parte del 2.º'],
                     (215, 290))


def L28_2():
    esp = [('H₃Cit', C_H3CIT)] * 7
    return _esc_vaso(2, 'Momento 1 · 500,0 mL de ácido cítrico 0,100 M (antes de nada)', RO, '2,08', 'pH 2,08 (no lo piden)', esp,
                     ['50 mmol', 'de H₃Cit', '(3 H cada uno)'], ['Quiero pH 5,00:', 'hay que SUBIR', '→ echo NaOH'])


def L28_3():
    return _esc_echo(3, 'Momento 2 · Los primeros 25 mL de NaOH 2,0 M (50 mmol de OH⁻)', AZ, False, 'NaOH|2,0 M', '25 mL', '3,96', 'pH → 3,96 (aún < 5)',
                     ('H₃Cit', C_H3CIT), ('OH⁻', C_OH), ('H₂Cit⁻', C_H2CIT), ('H₂O', C_H2O),
                     (('H₂Cit⁻', C_H2CIT), ('H₂Cit⁻', C_H2CIT)), ('Na⁺', C_NA),
                     ['Cada OH⁻ le quita', 'el 1.er H a un H₃Cit', '(→, del todo)'],
                     ['Los 50 H₃Cit → 50 H₂Cit⁻', 'anfótero: (3,15 + 4,77)/2', '= 3,96 → falta subir'])


def L28_4():
    return _esc_echo(4, 'Momento 3 · 15,7 mL más de NaOH (31,5 mmol de OH⁻): total 40,7 mL', AZ, False, 'NaOH|2,0 M', '+15,7 mL', '5,00', 'pH 3,96 → 5,00',
                     ('H₂Cit⁻', C_H2CIT), ('OH⁻', C_OH), ('HCit²⁻', C_HCIT), ('H₂O', C_H2O),
                     (('H₂Cit⁻', C_H2CIT), ('HCit²⁻', C_HCIT)), ('Na⁺', C_NA),
                     ['Ahora el OH⁻ le quita', 'el 2.º H a un H₂Cit⁻', '(→, del todo)'],
                     ['Quedan 18,5 H₂Cit⁻ y hay', '31,5 HCit²⁻ → TAMPÓN', 'del 2.º H, pH 5,00'])


def L28_5():
    return _fila_cit(5, 'Momento 4 · Lo que hay en los 540,7 mL finales (para la Π)', MO,
                     (('≈ 0', 3), ('18,5 mmol', 28), ('31,5 mmol', 36), ('≈ 0', 3)),
                     ['+ 81,5 mmol de Na⁺ (de la NaOH, no hace nada). Los extremos son muy poquitos: no cuentan',
                      'Total: 81,5 + 18,5 + 31,5 = 131,5 mmol en 540,7 mL = 0,243 M → Π = c·R·T = 5,9 atm'],
                     (215, 290))


D['P10-28_L1'] = L28_1
D['P10-28_L2'] = L28_2
D['P10-28_L3'] = L28_3
D['P10-28_L4'] = L28_4
D['P10-28_L5'] = L28_5
def L29_1():
    esp = [('H₂PO₄⁻', C_H2PO4)] * 2 + [('HPO₄²⁻', C_HPO4)] * 3 + [('Na⁺', C_NA)] * 4
    return _esc_vaso(1, 'Momento 1 · Mezclo 250 mL de NaH₂PO₄ 0,120 M + 150 mL de Na₂HPO₄ 0,280 M', VE, '7,36', 'pH 7,36 · 400 mL', esp,
                     ['30 mmol H₂PO₄⁻', '42 mmol HPO₄²⁻', '114 mmol Na⁺', '→ ya es TAMPÓN'], ['Quiero 7,0:', 'hay que BAJAR', '→ echo HCl', '(no NaOH)'])


def L29_2():
    return _esc_echo(2, 'Momento 2 · Echo 2,4 mL de HCl 6 M (14,5 mmol)', RO, False, 'HCl|6 M', '2,4 mL', '7,00', 'pH 7,36 → 7,00',
                     ('H₃O⁺', C_H3O), ('HPO₄²⁻', C_HPO4), ('H₂O', C_H2O), ('H₂PO₄⁻', C_H2PO4),
                     (('H₂PO₄⁻', C_H2PO4), ('HPO₄²⁻', C_HPO4)), ('Cl⁻', C_CL),
                     ['Cada H₃O⁺ le da su H', 'a un HPO₄²⁻', '(→, del todo)'],
                     ['Quedan 27,5 HPO₄²⁻ y', 'hay 44,5 H₂PO₄⁻ → sigue', 'siendo tampón, pH 7,00'])


def L29_3():
    esp = [('H₂PO₄⁻', C_H2PO4)] * 2 + [('HPO₄²⁻', C_HPO4)] * 1 + [('Na⁺', C_NA)] * 4 + [('Cl⁻', C_CL)]
    return _esc_vaso(3, 'Momento 3 · El vaso final (402,4 mL): lo que cuenta para la Π', MO, '7,00', '402,4 mL · pH 7,00', esp,
                     ['Na⁺ 114 + Cl⁻ 14,5', '+ H₂PO₄⁻ 44,5', '+ HPO₄²⁻ 27,5', '= 200,5 mmol'], ['÷ 402,4 mL', '= 0,498 M', '→ Π = 12,2 atm'])


D['P10-29_L1'] = L29_1
D['P10-29_L2'] = L29_2
D['P10-29_L3'] = L29_3
def _fila4(n, titulo, col, nombres, pkas, datos, lineas, marca=None):
    """Fila de 4 formas (poliprótico) con sus pKa, círculos del tamaño de lo que hay y recuadro en la pareja."""
    o = [_cab(n, titulo, col)]
    xs = (90, 270, 450, 630)
    y = 120
    for ((s, c), (conc, rr), x) in zip(nombres, datos, xs):
        if rr:
            o.append(f"<circle cx='{x}' cy='{y}' r='{rr}' fill='{c}' fill-opacity='.85'/>")
        o.append(t(x, y + 78, s, 13, 'bold', c) + t(x, y + 96, conc, 11.5, 'bold', '#222'))
    for lab, x1, x2 in zip(pkas, (120, 310, 485), (225, 405, 595)):
        o.append(f"<line x1='{x1}' y1='{y}' x2='{x2}' y2='{y}' stroke='#666' stroke-width='1.8' marker-end='url(#pta)'/>")
        o.append(t((x1 + x2) / 2, y - 10, lab, 10.5, 'bold', '#555'))
    if marca:
        o.append(f"<rect x='{marca[0]}' y='58' width='{marca[1]}' height='120' rx='10' fill='none' stroke='{MO}' stroke-width='2.5' stroke-dasharray='7 4'/>")
    o.append(caja(30, 232, FW - 60, 46, lineas, MO))
    return fig(290, ''.join(o))


FOSF4 = (('H₃PO₄', C_H3PO4), ('H₂PO₄⁻', C_H2PO4), ('HPO₄²⁻', C_HPO4), ('PO₄³⁻', AZ))


def L30_1():
    return _fila4(1, 'Empiezo en HPO₄²⁻ y quiero pH 3,00: ¿qué pareja va a quedar?', RO, FOSF4,
                  ('pKa1 2,15', 'pKa2 7,20', 'pKa3 12,38'), (('', 0), ('', 0), ('75 mmol', 42), ('', 0)),
                  ['pH 3,00 cae entre pKa1 (2,15) y pKa2 (7,20), pegado al pKa1 → pareja H₃PO₄ / H₂PO₄⁻ (recuadro)',
                   'El HCl tiene que poner un H a TODOS los HPO₄²⁻ y luego un 2.º H a unos pocos: ¡DOS H, hacia la izquierda!'],
                  (35, 290))


def L30_2():
    esp = [('HPO₄²⁻', C_HPO4)] * 4 + [('Na⁺', C_NA)] * 5
    return _esc_vaso(2, 'Momento 1 · 250 mL de Na₂HPO₄ 0,300 M (antes de nada)', VE, '9,79', 'pH 9,79 (anfótero)', esp,
                     ['75 mmol HPO₄²⁻', '150 mmol Na⁺', '(pKa2 + pKa3)/2', '= 9,79'], ['Quiero 3,00:', 'hay que BAJAR', '→ echo HCl'])


def L30_3():
    return _esc_echo(3, 'Momento 2 · Los primeros 37,5 mL de HCl 2,0 M (75 mmol de H₃O⁺)', RO, False, 'HCl|2,0 M', '37,5 mL', '4,68', 'pH → 4,68 (aún > 3)',
                     ('H₃O⁺', C_H3O), ('HPO₄²⁻', C_HPO4), ('H₂O', C_H2O), ('H₂PO₄⁻', C_H2PO4),
                     (('H₂PO₄⁻', C_H2PO4), ('H₂PO₄⁻', C_H2PO4)), ('Cl⁻', C_CL),
                     ['Cada H₃O⁺ le da un H', 'a un HPO₄²⁻', '(→, del todo)'],
                     ['Los 75 HPO₄²⁻ → 75 H₂PO₄⁻', 'anfótero: (2,15 + 7,20)/2', '= 4,68 → falta bajar'])


def L30_4():
    return _esc_echo(4, 'Momento 3 · 4,6 mL más de HCl (9,3 mmol de H₃O⁺): total 42,1 mL', RO, False, 'HCl|2,0 M', '+4,6 mL', '3,00', 'pH 4,68 → 3,00',
                     ('H₃O⁺', C_H3O), ('H₂PO₄⁻', C_H2PO4), ('H₂O', C_H2O), ('H₃PO₄', C_H3PO4),
                     (('H₂PO₄⁻', C_H2PO4), ('H₃PO₄', C_H3PO4)), ('Cl⁻', C_CL),
                     ['Ahora el H₃O⁺ le da', 'el 2.º H a un H₂PO₄⁻', '(→, del todo)'],
                     ['Quedan 65,7 H₂PO₄⁻ y hay', '9,3 H₃PO₄ → TAMPÓN', 'del 1.er H, pH 3,00'])


D['P10-30_L1'] = L30_1
D['P10-30_L2'] = L30_2
D['P10-30_L3'] = L30_3
D['P10-30_L4'] = L30_4
CIT4 = (('H₃Cit', C_H3CIT), ('H₂Cit⁻', C_H2CIT), ('HCit²⁻', C_HCIT), ('Cit³⁻', C_CIT))


def L31_1():
    return _fila4(1, 'Ácido cítrico otra vez (como el P10-28): ¿qué pareja queda a pH 5,0?', RO, CIT4,
                  ('pKa1 3,13', 'pKa2 4,77', 'pKa3 6,40'), (('31,25 mmol', 36), ('', 0), ('', 0), ('', 0)),
                  ['Las Ka las paso a pKa (pKa = −log Ka). pH 5,0 cae pegado al pKa2 (4,77)',
                   '→ pareja H₂Cit⁻ / HCit²⁻: la NaOH quita el 1.er H a todos y el 2.º H a una parte'],
                  (215, 290))


def L31_2():
    return _esc_debil(2, 'Momento 1 · 250,0 mL de ácido cítrico 0,1250 M solo', RO, '2,02', '31,25 mmol · pH 2,02',
                      ('H₃Cit', C_H3CIT), True, ('H₂Cit⁻', C_H2CIT), ('H₃O⁺', C_H3O), [],
                      ['Ácido débil:', 'unos pocos le dan', 'su 1.er H al agua', '(⇌, con la Ka1)'],
                      ['x = 9,6·10⁻³ M', 'de H₃O⁺', '→ pH 2,02'])


def L31_3():
    return _esc_echo(3, 'Momento 2 · Los primeros 20,8 mL de NaOH 1,50 M (31,25 mmol de OH⁻)', AZ, False, 'NaOH|1,50 M', '20,8 mL', '3,95', 'pH → 3,95 (aún < 5)',
                     ('H₃Cit', C_H3CIT), ('OH⁻', C_OH), ('H₂Cit⁻', C_H2CIT), ('H₂O', C_H2O),
                     (('H₂Cit⁻', C_H2CIT), ('H₂Cit⁻', C_H2CIT)), ('Na⁺', C_NA),
                     ['Cada OH⁻ le quita', 'el 1.er H a un H₃Cit', '(→, del todo)'],
                     ['31,25 H₃Cit → 31,25 H₂Cit⁻', 'anfótero: (3,13 + 4,77)/2', '= 3,95 → falta subir'])


def L31_4():
    return _esc_echo(4, 'Momento 3 · 13,1 mL más de NaOH (19,7 mmol de OH⁻): total 34,0 mL', AZ, False, 'NaOH|1,50 M', '+13,1 mL', '5,00', 'pH 3,95 → 5,00',
                     ('H₂Cit⁻', C_H2CIT), ('OH⁻', C_OH), ('HCit²⁻', C_HCIT), ('H₂O', C_H2O),
                     (('H₂Cit⁻', C_H2CIT), ('HCit²⁻', C_HCIT)), ('Na⁺', C_NA),
                     ['Ahora el OH⁻ le quita', 'el 2.º H a un H₂Cit⁻', '(→, del todo)'],
                     ['Quedan 11,6 H₂Cit⁻ y hay', '19,7 HCit²⁻ → TAMPÓN', 'del 2.º H, pH 5,0'])


D['P10-31_L1'] = L31_1
D['P10-31_L2'] = L31_2
D['P10-31_L3'] = L31_3
D['P10-31_L4'] = L31_4
def L32_1():
    return _esc_debil(1, 'Momento 1 · 250,0 mL de (HOCH₂)₃CNH₂ («TRIS») 0,100 M solo', AZ, '9,47', '25,0 mmol de base · pH 9,47',
                      (TRIS, C_TRIS), False, (TRISH, C_TRISH), ('OH⁻', C_OH), [],
                      ['Base débil:', 'unos pocos cogen', 'un H del agua', '(⇌, con la Kb)'],
                      ['pH 9,47', '(no lo piden)', 'Quiero tampón:', '→ echo HCl'])


def L32_2():
    return _esc_echo(2, 'Momento 2 · Echo 1,00 mL de HCl 2,0 M (2,0 mmol de H₃O⁺)', RO, False, 'HCl|2,0 M', '1,00 mL', '7,00', 'pH 9,47 → 7,00',
                     ('H₃O⁺', C_H3O), (TRIS, C_TRIS), ('H₂O', C_H2O), (TRISH, C_TRISH),
                     ((TRIS, C_TRIS), (TRISH, C_TRISH)), ('Cl⁻', C_CL),
                     ['Cada H₃O⁺ le da su H', 'a una (HOCH₂)₃CNH₂', '(→, del todo)'],
                     ['Quedan 23,0 de base y', 'se forman 2,0 de ácido', '→ TAMPÓN, pH 7,00'])


def L32_3():
    o = [_cab(3, 'Momento 3 · Mi tampón (251 mL): ¿cuántas cosas disueltas por litro?', MO)]
    o.append(_phmetro(18, 52, '7,00', 199, 156, MO))
    o.append(t(300, 266, '251 mL · pH 7,00', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 152, 95
    o.append(_lupa(cx, cy, r, None))
    for (s, c), (dx, dy) in zip([(TRIS, C_TRIS)] * 4 + [(TRISH, C_TRISH)], ((-38, -55), (38, -55), (-38, -12), (38, -12), (0, 30))):
        o.append(_el(cx + dx, cy + dy, s, c, 8))
    o.append(_m(cx, cy + 68, 'Cl⁻', C_CL, 12))
    o.append(_txt(450, 62, ['23,0 base', '+ 2,0 ácido', '+ 2,0 Cl⁻', '= 27,0 mmol'], MO, 10.5))
    o.append(_txt(450, 150, ['÷ 251 mL', '= 0,1076 M', '(demasiado)'], RO, 10.5))
    return fig(272, ''.join(o))


def L32_4():
    esp = [('Na⁺', C_NA), ('Cl⁻', C_CL), ('Na⁺', C_NA), ('Cl⁻', C_CL)]
    return _esc_vaso(4, 'La referencia · NaCl al 0,1 %: la Π que tengo que igualar', VE, '7,00', 'NaCl 0,1 % (1 g por litro)', esp,
                     ['1 g/L ÷ 58,442', '= 0,01711 M NaCl'], ['Na⁺ + Cl⁻:', '2 · 0,01711', '= 0,0342 M'])


def L32_5():
    esp = [(TRIS, C_TRIS), (TRISH, C_TRISH), ('Cl⁻', C_CL), (TRIS, C_TRIS)]
    return _esc_mido(5, 'Momento 4 · Diluyo 3,14 veces: echo 538 mL de agua (789 mL en total)', AZ, 'agua|destilada', '538 mL',
                     '789 mL · pH 7,00 (no cambia)', esp,
                     ['27,0 mmol en 789 mL', '= 0,0342 M'], ['= lo mismo que el', 'NaCl 0,1 %: misma Π'])


D['P10-32_L1'] = L32_1
D['P10-32_L2'] = L32_2
D['P10-32_L3'] = L32_3
D['P10-32_L4'] = L32_4
D['P10-32_L5'] = L32_5
C_SO4 = '#b8860b'


def L33_1():
    esp = [('CO₃²⁻', C_CO3)] * 2 + [('HCO₃⁻', C_HCO3)] * 3 + [('Na⁺', C_NA)] * 4
    return _esc_vaso(1, 'Momento 1 · Mezclo 250,0 mL de Na₂CO₃ 0,100 M + 250,0 mL de NaHCO₃ 0,150 M', VE, '10,15', 'pH 10,15 · 500 mL', esp,
                     ['25,0 mmol CO₃²⁻', '37,5 mmol HCO₃⁻', '→ ya es TAMPÓN', '(pareja del 2.º H)'], ['Quiero 9,50:', 'hay que BAJAR', '→ echo H₂SO₄', '(no Ca(OH)₂)'])


def L33_2():
    return _esc_echo(2, 'Momento 2 · Echo 8,5 mL de H₂SO₄ 1,00 M (8,47 mmol → 16,9 mmol de H₃O⁺)', RO, False, 'H₂SO₄|1,00 M', '8,5 mL', '9,50', 'pH 10,15 → 9,50',
                     ('H₃O⁺', C_H3O), ('CO₃²⁻', C_CO3), ('H₂O', C_H2O), ('HCO₃⁻', C_HCO3),
                     (('CO₃²⁻', C_CO3), ('HCO₃⁻', C_HCO3)), ('SO₄²⁻', C_SO4),
                     ['1 H₂SO₄ suelta 2 H₃O⁺:', 'cada uno le da su H', 'a un CO₃²⁻ (→)'],
                     ['Quedan 8,1 CO₃²⁻ y hay', '54,4 HCO₃⁻ → sigue', 'siendo tampón, pH 9,50'])


D['P10-33_L1'] = L33_1
D['P10-33_L2'] = L33_2
def L34_1():
    return _esc_echo(1, 'Momento 1 · Mezclo 100,0 mL de (CH₃CH₂)₃N 0,200 M con 100,0 mL de HCl 0,160 M', RO, False, 'HCl|0,160 M', '100,0 mL', '10,11', 'pH → 10,11 · 200 mL',
                     ('H₃O⁺', C_H3O), (TEA_, C_TEA), ('H₂O', C_H2O), (TEAH_, C_TEAH),
                     ((TEA_, C_TEA), (TEAH_, C_TEAH)), ('Cl⁻', C_CL),
                     ['16 H₃O⁺ le dan su H', 'a 16 (CH₃CH₂)₃N', '(→, del todo)'],
                     ['Quedan 4 de base y', 'hay 16 de ácido', '→ TAMPÓN, pH 10,11'])


def L34_2():
    o = [_cab(2, 'Momento 2 · Lo que hay en los 200 mL: para la Π', MO)]
    o.append(_phmetro(18, 52, '10,11', 199, 156, MO))
    o.append(t(300, 266, '200 mL · pH 10,11', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 152, 95
    o.append(_lupa(cx, cy, r, None))
    for (s, c), (dx, dy) in zip([(TEA_, C_TEA)] + [(TEAH_, C_TEAH)] * 4, ((0, -62), (-38, -22), (38, -22), (-38, 18), (38, 18))):
        o.append(_el(cx + dx, cy + dy, s, c, 8))
    for k in range(4):
        o.append(_m(cx - 54 + k * 36, cy + 60, 'Cl⁻', C_CL, 11))
    o.append(_txt(450, 62, ['4 base', '+ 16 ácido', '+ 16 Cl⁻', '= 36 mmol'], MO, 10.5))
    o.append(_txt(450, 150, ['÷ 200 mL', '= 0,180 M', '→ Π = 4,40 atm'], VE, 10.5))
    return fig(272, ''.join(o))


def L34_3():
    return _esc_echo(3, 'Momento 3 · Echo 0,80 mL (800 μL) de HCl 1,0 M: 0,80 mmol de H₃O⁺', RO, False, 'HCl|1,0 M', '0,80 mL', '10,00', 'pH 10,11 → 10,00',
                     ('H₃O⁺', C_H3O), (TEA_, C_TEA), ('H₂O', C_H2O), (TEAH_, C_TEAH),
                     ((TEA_, C_TEA), (TEAH_, C_TEAH)), ('Cl⁻', C_CL),
                     ['Otro poquito de H₃O⁺', 'se come otro poquito', 'de base (→)'],
                     ['Quedan 3,20 de base y', 'hay 16,80 de ácido', '→ pH 10,00'])


D['P10-34_L1'] = L34_1
D['P10-34_L2'] = L34_2
D['P10-34_L3'] = L34_3
def L35_1():
    return _fila4(1, 'Empiezo en HPO₄²⁻ y quiero pH 7,00: ¿qué pareja va a quedar?', VE, FOSF4,
                  ('pKa1 2,15', 'pKa2 7,20', 'pKa3 12,38'), (('', 0), ('', 0), ('20,0 mmol', 38), ('', 0)),
                  ['pH 7,00 cae pegado al pKa2 (7,20) → pareja H₂PO₄⁻ / HPO₄²⁻ (recuadro): la casilla de al lado',
                   'Basta con poner UN H a una parte de los HPO₄²⁻ (no como el P10-30, donde había que pasar dos)'],
                  (215, 290))


def L35_2():
    esp = [('HPO₄²⁻', C_HPO4)] * 4 + [('Na⁺', C_NA)] * 5
    return _esc_vaso(2, 'Momento 1 · 100,0 mL de Na₂HPO₄ 0,200 M (antes de nada)', VE, '9,79', 'pH 9,79 (anfótero)', esp,
                     ['20,0 mmol HPO₄²⁻', '(pKa2 + pKa3)/2', '= 9,79'], ['Quiero 7,00:', 'hay que BAJAR', '→ echo HCl', '(no NaOH)'])


def L35_3():
    return _esc_echo(3, 'Momento 2 · Echo 12,3 mL de HCl 1 M (12,3 mmol de H₃O⁺)', RO, False, 'HCl|1 M', '12,3 mL', '7,00', 'pH 9,79 → 7,00',
                     ('H₃O⁺', C_H3O), ('HPO₄²⁻', C_HPO4), ('H₂O', C_H2O), ('H₂PO₄⁻', C_H2PO4),
                     (('HPO₄²⁻', C_HPO4), ('H₂PO₄⁻', C_H2PO4)), ('Cl⁻', C_CL),
                     ['Cada H₃O⁺ le da su H', 'a un HPO₄²⁻', '(→, del todo)'],
                     ['Quedan 7,7 HPO₄²⁻ y se', 'forman 12,3 H₂PO₄⁻', '→ TAMPÓN, pH 7,00'])


D['P10-35_L1'] = L35_1
D['P10-35_L2'] = L35_2
D['P10-35_L3'] = L35_3
C_NH3, C_NH4 = AZ, NA


def L36_1():
    esp = [('NH₃', C_NH3)] * 3 + [('NH₄⁺', C_NH4)] * 2 + [('SO₄²⁻', C_SO4)] + [('NH₃', C_NH3)] + [('NH₄⁺', C_NH4)]
    return _esc_vaso(1, 'Momento 1 · 4,05 g de (NH₄)₂SO₄ + 1,68 g de NH₃ en 0,500 L de agua', AZ, '9,47', 'pH 9,47 · 500 mL', esp,
                     ['98,6 mmol NH₃', '61,3 mmol NH₄⁺', '(2 por cada sal)', '→ ya es TAMPÓN'], ['Quiero 9,00:', 'hay que BAJAR', '→ echo HCl'])


def L36_2():
    return _esc_echo(2, 'Momento 2 · Echo 3,49 mL de HCl 12 M (41,9 mmol de H₃O⁺)', RO, False, 'HCl|12 M', '3,49 mL', '9,00', 'pH 9,47 → 9,00',
                     ('H₃O⁺', C_H3O), ('NH₃', C_NH3), ('H₂O', C_H2O), ('NH₄⁺', C_NH4),
                     (('NH₃', C_NH3), ('NH₄⁺', C_NH4)), ('Cl⁻', C_CL),
                     ['Cada H₃O⁺ le da su H', 'a un NH₃', '(→, del todo)'],
                     ['Quedan 56,7 NH₃ y hay', '103,2 NH₄⁺ → sigue', 'siendo tampón, pH 9,00'])


D['P10-36_L1'] = L36_1
D['P10-36_L2'] = L36_2
def L37_1():
    return _fila4(1, 'Empiezo en H₂PO₄⁻ y quiero pH 8,0: ¿qué pareja va a quedar?', MO, FOSF4,
                  ('pKa1 2,12', 'pKa2 7,21', 'pKa3 12,35'), (('', 0), ('125 mmol', 44), ('', 0), ('', 0)),
                  ['pH 8,0 cae entre pKa2 (7,21) y pKa3 (12,35), pegado al pKa2 → pareja H₂PO₄⁻ / HPO₄²⁻ (recuadro)',
                   'Hay que QUITAR un H a una parte de los H₂PO₄⁻ (hacia la derecha) → base: NaOH'],
                  (215, 290))


def L37_2():
    esp = [('H₂PO₄⁻', C_H2PO4)] * 5 + [('Na⁺', C_NA)] * 4
    return _esc_vaso(2, 'Momento 1 · 500,0 mL de NaH₂PO₄ 0,250 M (antes de nada)', MO, '4,67', 'pH 4,67 (anfótero)', esp,
                     ['125 mmol H₂PO₄⁻', '(pKa1 + pKa2)/2', '= 4,67'], ['Quiero 8,0:', 'hay que SUBIR', '→ echo NaOH', '(no HCl)'])


def L37_3():
    return _esc_echo(3, 'Momento 2 · Echo 108 mL de NaOH 1,00 M (108 mmol de OH⁻)', AZ, False, 'NaOH|1,00 M', '108 mL', '8,0', 'pH 4,67 → 8,0',
                     ('H₂PO₄⁻', C_H2PO4), ('OH⁻', C_OH), ('HPO₄²⁻', C_HPO4), ('H₂O', C_H2O),
                     (('HPO₄²⁻', C_HPO4), ('H₂PO₄⁻', C_H2PO4)), ('Na⁺', C_NA),
                     ['Cada OH⁻ le quita', 'un H a un H₂PO₄⁻', '(→, del todo)'],
                     ['Se forman 108 HPO₄²⁻ y', 'quedan 17 H₂PO₄⁻', '→ TAMPÓN, pH 8,0'])


D['P10-37_L1'] = L37_1
D['P10-37_L2'] = L37_2
D['P10-37_L3'] = L37_3
TMA, TMAH = '(CH₃)₃N', '(CH₃)₃NH⁺'


def L38_1():
    o = [_cab(1, 'El problema: dos botellas, DOS volúmenes que no sé, y tienen que sumar 1 L', MO)]
    o.append(_botella(70, 240, '', 'TMA|0,50 M', C_TEA))
    o.append(t(70, 262, '(CH₃)₃N 0,50 M', 10.5, 'bold', C_TEA))
    o.append(_botella(190, 240, '', 'HCl|1,0 M', RO))
    o.append(t(190, 262, 'HCl 1,0 M', 10.5, 'bold', RO))
    o.append(_vierte(80, 140, 380, 150, 'V₁ mL = ?', C_TEA))
    o.append(_vierte(195, 140, 405, 165, 'V₂ mL = ?', RO))
    o.append(vaso(410, 250, 130, 120, 'agua', .75))
    o.append(t(410, 268, 'V₁ + V₂ = 1000 mL · pH 10,5', 10.5, 'bold', '#333'))
    o.append(_txt(520, 70, ['Ecuación ①: H-H', '10,5 = 9,8 + log(base/ácido)', 'con base y ácido', 'escritos con V₁ y V₂'], MO, 10.5))
    o.append(_txt(520, 170, ['Ecuación ②:', 'V₁ + V₂ = 1000 mL', '2 ecuaciones,', '2 incógnitas ✔'], VE, 10.5))
    return fig(280, ''.join(o))


def L38_2():
    return _esc_echo(2, 'Lo que pasa al mezclarlas: el HCl (V₂ mmol) se come V₂ mmol de (CH₃)₃N', RO, False, 'HCl|1,0 M', '76,8 mL', '10,5', 'pH 10,5 · 1000 mL',
                     ('H₃O⁺', C_H3O), (TMA, C_TEA), ('H₂O', C_H2O), (TMAH, C_TEAH),
                     ((TMA, C_TEA), (TMAH, C_TEAH)), ('Cl⁻', C_CL),
                     ['Cada H₃O⁺ le da su H', 'a una (CH₃)₃N', '(→, del todo)'],
                     ['Quedan 384,8 de base y', 'hay 76,8 de ácido', '→ TAMPÓN, pH 10,5'])


def L38_3():
    o = [_cab(3, 'El litro final: lo que cuenta para la Π', MO)]
    o.append(_phmetro(18, 52, '10,5', 199, 156, MO))
    o.append(t(300, 266, '1000 mL · pH 10,5', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 152, 95
    o.append(_lupa(cx, cy, r, None))
    for (s, c), (dx, dy) in zip([(TMA, C_TEA)] * 4 + [(TMAH, C_TEAH)], ((-38, -55), (38, -55), (-38, -12), (38, -12), (0, 30))):
        o.append(_el(cx + dx, cy + dy, s, c, 8.5))
    o.append(_m(cx, cy + 68, 'Cl⁻', C_CL, 12))
    o.append(_txt(450, 62, ['384,8 base', '+ 76,8 ácido', '+ 76,8 Cl⁻', '= 538,4 mmol'], MO, 10.5))
    o.append(_txt(450, 150, ['÷ 1000 mL', '= 0,538 M', '→ Π = 13,2 atm'], VE, 10.5))
    return fig(272, ''.join(o))


D['P10-38_L1'] = L38_1
D['P10-38_L2'] = L38_2
D['P10-38_L3'] = L38_3
def L39_1():
    esp = [('CO₃²⁻', C_CO3)] * 2 + [('HCO₃⁻', C_HCO3)] * 3 + [('Na⁺', C_NA)] * 4
    return _esc_vaso(1, 'Momento 1 · 15,0 g de Na₂CO₃ + 18,0 g de NaHCO₃, con agua hasta 500,0 mL', VE, '10,15', 'pH 10,15 · 500 mL', esp,
                     ['141,5 mmol CO₃²⁻', '214,3 mmol HCO₃⁻', '→ ya es TAMPÓN', '(pareja del 2.º H)'], ['Quiero 9,50:', 'hay que BAJAR', '→ echo HCl', '(no NaOH)'])


def L39_2():
    return _esc_echo(2, 'Momento 2 · Echo 9,6 mL de HCl 10 M (95,7 mmol de H₃O⁺)', RO, False, 'HCl|10 M', '9,6 mL', '9,50', 'pH 10,15 → 9,50',
                     ('H₃O⁺', C_H3O), ('CO₃²⁻', C_CO3), ('H₂O', C_H2O), ('HCO₃⁻', C_HCO3),
                     (('CO₃²⁻', C_CO3), ('HCO₃⁻', C_HCO3)), ('Cl⁻', C_CL),
                     ['Cada H₃O⁺ le da su H', 'a un CO₃²⁻', '(→, del todo)'],
                     ['Quedan 45,8 CO₃²⁻ y', 'hay 310 HCO₃⁻ → sigue', 'siendo tampón, pH 9,50'])


D['P10-39_L1'] = L39_1
D['P10-39_L2'] = L39_2
def L40_1():
    o = [_cab(1, 'Momento 1 · Peso 78,8 g de (HOCH₂)₃CNH₃Cl y lo disuelvo en un poco de agua', NA)]
    o.append(_bote(45, 235, 'TRIS-HCl', NA))
    o.append(_espatula(75, 125, 210, 55))
    o.append(t(110, 98, '78,8 g = 500 mmol', 10.5, 'bold', NA))
    o.append(t(300, 266, 'un poco de agua', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 152, 95
    o.append(_lupa(cx, cy, r, None))
    for (dx, dy) in ((-38, -55), (38, -55), (-38, -10), (38, -10), (0, 34)):
        o.append(_el(cx + dx, cy + dy, TRISH, C_TRISH, 8))
    o.append(_m(cx - 30, cy + 70, 'Cl⁻', C_CL, 11) + _m(cx + 30, cy + 70, 'Cl⁻', C_CL, 11))
    o.append(_txt(585, 62, ['La sal se rompe:', '(HOCH₂)₃CNH₃Cl →', '(HOCH₂)₃CNH₃⁺ + Cl⁻'], NA, 10.5))
    o.append(_txt(585, 140, ['Solo tengo el ÁCIDO', 'de la pareja: 500 mmol', 'Falta la base →', 'echo NaOH'], MO, 10.5))
    return fig(272, ''.join(o))


def L40_2():
    return _esc_echo(2, 'Momento 2 · Echo 16,7 mL de NaOH 10 M (167 mmol de OH⁻)', AZ, False, 'NaOH|10 M', '16,7 mL', '7,79', 'pH → 7,79',
                     (TRISH, C_TRISH), ('OH⁻', C_OH), (TRIS, C_TRIS), ('H₂O', C_H2O),
                     ((TRISH, C_TRISH), (TRIS, C_TRIS)), ('Na⁺', C_NA),
                     ['Cada OH⁻ le quita', 'el H a un', '(HOCH₂)₃CNH₃⁺ (→)'],
                     ['Se forman 167 de base', 'y quedan 333 de ácido', '→ TAMPÓN, pH 7,79'])


def L40_3():
    esp = [(TRISH, C_TRISH), (TRIS, C_TRIS), ('Cl⁻', C_CL), (TRISH, C_TRISH)]
    return _esc_mido(3, 'Momento 3 · Añado agua hasta la marca de 1 L (enrasar)', AZ, 'agua|destilada', 'hasta 1 L',
                     '1000 mL · pH 7,79 (no cambia)', esp,
                     ['167 base + 333 ácido', '= 500 mmol en 1 L', '= 0,500 M ✔'], ['El agua no cambia', 'el cociente → el pH', 'sigue en 7,79'])


D['P10-40_L1'] = L40_1
D['P10-40_L2'] = L40_2
D['P10-40_L3'] = L40_3
def L41_1():
    o = [_cab(1, '¿Qué pareja elijo? La que tiene el pKa más cerca de 10,5', MO)]
    X = lambda ph: 40 + ph * 46
    ya = 230
    o.append(f"<line x1='{X(0)}' y1='{ya}' x2='{X(14)}' y2='{ya}' stroke='#333' stroke-width='1.8'/>")
    for k in range(15):
        o.append(f"<line x1='{X(k)}' y1='{ya-5}' x2='{X(k)}' y2='{ya+5}' stroke='#333' stroke-width='1.5'/>" + t(X(k), ya + 20, str(k), 11, 'bold', '#333'))
    o.append(t(X(14) + 6, ya + 4, 'pH', 11, 'bold', '#333', 'start'))
    filas = (('HCOOH / HCOO⁻', 3.75, '3,75', C_HCOOH, 95), ('(CH₃)₃NH⁺ / (CH₃)₃N', 9.8, '9,8', C_TEA, 160))
    for nom, pk, pks, c, y in filas:
        o.append(f"<rect x='{X(pk-1)}' y='{y-9}' width='{X(pk+1)-X(pk-1)}' height='18' rx='9' fill='{c}' fill-opacity='.25' stroke='{c}' stroke-width='1.5'/>")
        o.append(f"<circle cx='{X(pk)}' cy='{y}' r='6' fill='{c}'/>")
        o.append(t(X(pk), y - 14, f'pKa {pks}', 10.5, 'bold', c))
        o.append(t(X(pk - 1) - 10, y + 4, nom, 11, 'bold', c, 'end'))
    o.append(f"<line x1='{X(10.5)}' y1='56' x2='{X(10.5)}' y2='{ya}' stroke='{RO}' stroke-width='2.5' stroke-dasharray='6 4'/>")
    o.append(t(X(10.5), 52, 'quiero pH 10,5', 11, 'bold', RO))
    o.append(t(FW / 2, 268, 'Cada franja = pKa ± 1: donde esa pareja regula. El fórmico no llega ni de lejos; la trimetilamina, sí (a 0,7).', 10.5, 'bold', '#333'))
    return fig(282, ''.join(o))


D['P10-41_L1'] = L41_1
def L42_1():
    return _esc_debil(1, 'Momento 1 · 0,500 L de NH₄Cl 0,500 M solo (apartado a)', NA, '4,78', '250 mmol de NH₄⁺ · pH 4,78',
                      ('NH₄⁺', C_NH4), True, ('NH₃', C_NH3), ('H₃O⁺', C_H3O), [('Cl⁻', C_CL)],
                      ['Ácido débil:', 'unos poquísimos NH₄⁺', 'dan su H al agua', '(⇌, con la Ka)'],
                      ['x = 1,66·10⁻⁵ M', 'de H₃O⁺', '→ pH 4,78'])


def L42_2():
    esp = [('NH₄⁺', C_NH4), ('NH₃', C_NH3), ('NH₄⁺', C_NH4), ('Cl⁻', C_CL)]
    return _esc_mido(2, 'Camino b · Echo 13,7 mL de NH₃ 10,0 M (137 mmol): NO hay reacción', AZ, 'NH₃|10,0 M', '13,7 mL',
                     'pH 4,78 → 9,00', esp,
                     ['Echo directamente la', 'base de la pareja:', '250 NH₄⁺ + 137 NH₃'], ['Nadie le quita nada', 'a nadie: solo se', 'juntan → TAMPÓN'])


def L42_3():
    return _esc_echo(3, 'Camino c · Echo 8,9 mL de NaOH 10,0 M (88,7 mmol de OH⁻)', AZ, False, 'NaOH|10,0 M', '8,9 mL', '9,00', 'pH 4,78 → 9,00',
                     ('NH₄⁺', C_NH4), ('OH⁻', C_OH), ('NH₃', C_NH3), ('H₂O', C_H2O),
                     (('NH₄⁺', C_NH4), ('NH₃', C_NH3)), ('Na⁺', C_NA),
                     ['Cada OH⁻ le quita', 'el H a un NH₄⁺', '(→, del todo)'],
                     ['Se forman 88,7 NH₃ y', 'quedan 161,3 NH₄⁺', '→ TAMPÓN, pH 9,00'])


D['P10-42_L1'] = L42_1
D['P10-42_L2'] = L42_2
D['P10-42_L3'] = L42_3
def L43_1():
    return _esc_debil(1, 'Momento 1 · 500,0 mL de NH₃ 0,250 M solo', AZ, '11,33', '125 mmol de NH₃ · pH 11,33',
                      ('NH₃', C_NH3), False, ('NH₄⁺', C_NH4), ('OH⁻', C_OH), [],
                      ['Base débil:', 'unos pocos NH₃', 'cogen un H del agua', '(⇌, con la Kb)'],
                      ['pH 11,33', '(no lo piden)', 'Quiero 9,00:', '→ echo NH₄Cl'])


def L43_2():
    o = [_cab(2, 'Momento 2 · Peso 12 g de NH₄Cl (225 mmol) y los echo al NH₃: NO hay reacción', NA)]
    o.append(_bote(45, 235, 'NH₄Cl', NA))
    o.append(_espatula(75, 125, 210, 55))
    o.append(t(110, 98, '12 g = 225 mmol', 10.5, 'bold', NA))
    o.append(_phmetro(88, 196, '9,00', 201, 222, VE))
    o.append(t(300, 266, 'pH 11,33 → 9,00', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 152, 95
    o.append(_lupa(cx, cy, r, None))
    for (s, c), (dx, dy) in zip([('NH₃', C_NH3)] * 3 + [('NH₄⁺', C_NH4)] * 4 + [('Cl⁻', C_CL)] * 2,
                                ((-30, -58), (30, -58), (-55, -15), (0, -15), (55, -15), (-30, 28), (30, 28), (-25, 66), (25, 66))):
        o.append(_m(cx + dx, cy + dy, s, c, 12))
    o.append(_txt(467, 58, ['125 NH₃', '+ 225 NH₄⁺', '(+ 225 Cl⁻)'], NA, 10.5))
    o.append(_txt(467, 112, ['Se juntan las dos', 'formas → TAMPÓN'], VE, 10.5))
    return fig(272, ''.join(o))


def L43_3():
    return _esc_echo(3, 'Momento 3 · Echo HCl 1,000 M hasta el límite: 93 mL (93 mmol de H₃O⁺)', RO, False, 'HCl|1,000 M', '93 mL', '8,26', 'pH 9,00 → 8,26 (límite)',
                     ('H₃O⁺', C_H3O), ('NH₃', C_NH3), ('H₂O', C_H2O), ('NH₄⁺', C_NH4),
                     (('NH₄⁺', C_NH4), ('NH₄⁺', C_NH4)), ('Cl⁻', C_CL),
                     ['Cada H₃O⁺ le da su H', 'a un NH₃ (→)', 'El NH₃ se va gastando'],
                     ['Quedan 31,8 NH₃ y hay', '318 NH₄⁺: base/ácido = 0,1', '→ pH = pKa − 1: ¡se acabó!'])


D['P10-43_L1'] = L43_1
D['P10-43_L2'] = L43_2
D['P10-43_L3'] = L43_3
def L44_1():
    return _esc_debil(1, 'Momento 1 · 500,0 mL de NH₄Cl 0,250 M solo', NA, '4,93', '125 mmol de NH₄⁺ · pH 4,93',
                      ('NH₄⁺', C_NH4), True, ('NH₃', C_NH3), ('H₃O⁺', C_H3O), [('Cl⁻', C_CL)],
                      ['Ácido débil:', 'unos poquísimos NH₄⁺', 'dan su H al agua'],
                      ['pH 4,93', '(no lo piden)', 'Quiero 9,00:', '→ echo NaOH'])


def L44_2():
    return _esc_echo(2, 'Momento 2 · Echo 11,2 mL de NaOH 4,000 M (44,6 mmol de OH⁻)', AZ, False, 'NaOH|4,000 M', '11,2 mL', '9,00', 'pH 4,93 → 9,00',
                     ('NH₄⁺', C_NH4), ('OH⁻', C_OH), ('NH₃', C_NH3), ('H₂O', C_H2O),
                     (('NH₄⁺', C_NH4), ('NH₃', C_NH3)), ('Na⁺', C_NA),
                     ['Cada OH⁻ le quita', 'el H a un NH₄⁺', '(→, del todo)'],
                     ['Se forman 44,6 NH₃ y', 'quedan 80,4 NH₄⁺', '→ TAMPÓN, pH 9,00'])


def L44_3():
    esp = [('NH₃', C_NH3)] * 2 + [('NH₄⁺', C_NH4)] * 3 + [('Cl⁻', C_CL)] * 3 + [('Na⁺', C_NA)]
    return _esc_vaso(3, 'Momento 3 · El vaso final (511,2 mL): lo que cuenta para la Π', MO, '9,00', '511,2 mL · pH 9,00', esp,
                     ['NH₃ 44,6 + NH₄⁺ 80,4', '+ Cl⁻ 125 + Na⁺ 44,6', '= 294,6 mmol'], ['÷ 511,2 mL', '= 0,576 M', '→ Π = 14,1 atm'])


D['P10-44_L1'] = L44_1
D['P10-44_L2'] = L44_2
D['P10-44_L3'] = L44_3
C_BZ, C_BZH = NA, RO
BZ, BZH = 'C₆H₅COO⁻', 'C₆H₅COOH'


def L45_1():
    return _esc_debil(1, 'Momento 1 · 500 mL de benzoato de sodio al 1,00 % (5,00 g disueltos)', NA, '8,52', '34,7 mmol de C₆H₅COO⁻ · pH 8,52',
                      (BZ, C_BZ), False, (BZH, C_BZH), ('OH⁻', C_OH), [('Na⁺', C_NA)],
                      ['Base débil:', 'unos pocos C₆H₅COO⁻', 'cogen un H del agua'],
                      ['pH 8,52', '(no lo piden)', 'Quiero 4,00:', '→ echo HCl'])


def L45_2():
    return _esc_echo(2, 'Momento 2 · Echo 106 mL de HCl 0,200 M (21,3 mmol de H₃O⁺)', RO, False, 'HCl|0,200 M', '106 mL', '4,00', 'pH 8,52 → 4,00',
                     ('H₃O⁺', C_H3O), (BZ, C_BZ), ('H₂O', C_H2O), (BZH, C_BZH),
                     ((BZ, C_BZ), (BZH, C_BZH)), ('Cl⁻', C_CL),
                     ['Cada H₃O⁺ le da su H', 'a un C₆H₅COO⁻', '(→, del todo)'],
                     ['Quedan 13,4 de base y', 'se forman 21,3 de ácido', '→ TAMPÓN, pH 4,00'])


D['P10-45_L1'] = L45_1
D['P10-45_L2'] = L45_2
def L46_1():
    return _esc_debil(1, 'Momento 1 · 1,035 g de NH₄Cl disueltos en 0,500 L de agua (apartado a)', NA, '5,34', '19,35 mmol de NH₄⁺ · pH 5,34',
                      ('NH₄⁺', C_NH4), True, ('NH₃', C_NH3), ('H₃O⁺', C_H3O), [('Cl⁻', C_CL)],
                      ['Ácido débil:', 'unos poquísimos NH₄⁺', 'dan su H al agua', '(⇌, con la Ka)'],
                      ['x = 4,61·10⁻⁶ M', 'de H₃O⁺', '→ pH 5,34'])


def L46_2():
    return _esc_echo(2, 'Momento 2 · Echo 13,9 mL de NaOH 0,4951 M (6,86 mmol de OH⁻)', AZ, False, 'NaOH|0,4951 M', '13,9 mL', '9,00', 'pH 5,34 → 9,00',
                     ('NH₄⁺', C_NH4), ('OH⁻', C_OH), ('NH₃', C_NH3), ('H₂O', C_H2O),
                     (('NH₄⁺', C_NH4), ('NH₃', C_NH3)), ('Na⁺', C_NA),
                     ['Cada OH⁻ le quita', 'el H a un NH₄⁺', '(→, del todo)'],
                     ['Se forman 6,86 NH₃ y', 'quedan 12,49 NH₄⁺', '→ TAMPÓN, pH 9,00'])


D['P10-46_L1'] = L46_1
D['P10-46_L2'] = L46_2
def _vaso_acet(o, cx, cy, na):
    pos = ((-30, -58), (30, -58), (-55, -14), (0, -14), (55, -14), (-55, 30), (0, 30), (55, 30))
    for k, (dx, dy) in enumerate(pos):
        acido = k in (0, 3, 7)
        o.append(_el(cx + dx, cy + dy, 'CH₃COOH' if acido else 'CH₃COO⁻', C_HAC if acido else C_AC, 7.5))
    o.append(_m(cx - 25, cy + 68, 'Na⁺', C_NA, 11) + _m(cx + 25, cy + 68, 'Na⁺', C_NA, 11))


def L47_1():
    o = [_cab(1, 'Método a · Mezclo 35,5 mL de CH₃COOH 0,150 M con 64,5 mL de CH₃COONa 0,150 M', VE)]
    o.append(_botella(40, 240, '', 'CH₃COOH|0,150 M', C_HAC) + _botella(110, 240, '', 'CH₃COONa|0,150 M', C_AC))
    o.append(_vierte(40, 140, 191, 75, '35,5 mL', C_HAC) + _vierte(110, 140, 260, 72, '64,5 mL', C_AC))
    o.append(_phmetro(2, 40, '5,00', 201, 220, VE))
    o.append(t(300, 264, '100 mL en total', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 150, 95
    o.append(_lupa(cx, cy, r, None))
    _vaso_acet(o, cx, cy, True)
    o.append(_txt(477, 62, ['5,32 mmol CH₃COOH', '9,68 mmol CH₃COO⁻', '9,68 mmol Na⁺'], MO, 10.5))
    o.append(_txt(460, 226, ['No reaccionan: solo', 'se juntan → TAMPÓN'], VE, 10.5))
    return fig(290, ''.join(o))


def L47_2():
    o = [_cab(2, 'Método b · A 100 mL de CH₃COOH 0,150 M le echo 0,387 g de NaOH sólido', AZ)]
    o.append(_bote(45, 235, 'NaOH', AZ) + _espatula(75, 125, 210, 53))
    o.append(t(100, 98, '0,387 g = 9,68 mmol', 10.5, 'bold', AZ))
    o.append(_phmetro(88, 196, '5,00', 201, 220, AZ))
    o.append(t(300, 264, 'pH 2,78 → 5,00', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 150, 95
    o.append(_lupa(cx, cy, r, None))
    o.append(_el(cx - 40, cy - 40, 'CH₃COOH', C_HAC, 7.5) + _m(cx + 40, cy - 40, 'OH⁻', C_OH, 16))
    o.append(_pasa_h(cx - 40, cy - 40, cx + 36, cy - 42))
    o.append(t(cx - 40, cy - 12, '→ CH₃COO⁻', 10, 'bold', C_AC) + t(cx + 42, cy - 12, '→ H₂O', 10, 'bold', C_H2O))
    o.append(_el(cx - 42, cy + 30, 'CH₃COOH', C_HAC, 7.5) + _el(cx + 42, cy + 30, 'CH₃COO⁻', C_AC, 7.5))
    o.append(_m(cx, cy + 68, 'Na⁺', C_NA, 11))
    o.append(_txt(460, 62, ['Cada OH⁻ le quita', 'el H a un CH₃COOH (→)'], AZ, 10.5))
    o.append(_txt(460, 226, ['Quedan 5,32 CH₃COOH y', 'se forman 9,68 CH₃COO⁻', '→ ¡el MISMO vaso que en a!'], VE, 10.5))
    return fig(290, ''.join(o))


D['P10-47_L1'] = L47_1
D['P10-47_L2'] = L47_2
def L48_1():
    return _esc_debil(1, 'Momento 1 · 1,000 L de (HOCH₂)₃CNH₂ («Tris») 0,600 M solo (apartado a)', AZ, '9,84', '600 mmol de base · pH 9,84',
                      (TRIS, C_TRIS), False, (TRISH, C_TRISH), ('OH⁻', C_OH), [],
                      ['Base débil:', 'unos poquísimos', 'cogen un H del agua', '(⇌, con la Kb)'],
                      ['x = [OH⁻] = 6,9·10⁻⁵', 'pOH 4,16', '→ pH 9,84'])


def L48_2():
    o = [_cab(2, 'El HCl concentrado: me imagino 1 L de la botella y lo paso a molaridad', RO)]
    o.append(_botella(70, 240, '', 'HCl|37 %', RO))
    o.append(t(70, 262, '1 L = 1000 mL', 10.5, 'bold', RO))
    pasos = (('① lo que pesa', '1000 mL · 1,19 g/mL', '= 1190 g', 175),
             ('② cuánto es HCl', '1190 g · 0,37', '= 440 g de HCl', 345),
             ('③ a moles', '440 g ÷ 36,5 g/mol', '= 12,06 mol', 515))
    for tit, l1, l2, x in pasos:
        o.append(f"<rect x='{x}' y='95' width='150' height='90' rx='10' fill='#fdecea' stroke='{RO}' stroke-width='1.6'/>")
        o.append(t(x + 75, 120, tit, 11, 'bold', RO) + t(x + 75, 145, l1, 10.5, 'normal', '#222') + t(x + 75, 168, l2, 11, 'bold', '#222'))
    for x1 in (110, 325, 495):
        o.append(f"<line x1='{x1}' y1='140' x2='{x1+48}' y2='140' stroke='#666' stroke-width='2' marker-end='url(#pta)'/>")
    o.append(t(430, 230, '12,06 mol en 1 L → el HCl concentrado es 12,06 M', 12.5, 'bold', MO))
    return fig(275, ''.join(o))


def L48_3():
    return _esc_echo(3, 'Momento 2 · Echo 14,2 mL de HCl concentrado 12,06 M (171 mmol de H₃O⁺)', RO, False, 'HCl|12,06 M', '14,2 mL', '6,30', 'pH 9,84 → 6,30',
                     ('H₃O⁺', C_H3O), (TRIS, C_TRIS), ('H₂O', C_H2O), (TRISH, C_TRISH),
                     ((TRIS, C_TRIS), (TRISH, C_TRISH)), ('Cl⁻', C_CL),
                     ['Cada H₃O⁺ le da su H', 'a una (HOCH₂)₃CNH₂', '(→, del todo)'],
                     ['Quedan 429 de base y', 'se forman 171 de ácido', '→ TAMPÓN, pH 6,3'])


D['P10-48_L1'] = L48_1
D['P10-48_L2'] = L48_2
D['P10-48_L3'] = L48_3
def _cajas_conc(n, titulo, col, bot_txt, pasos, final, x0=165, w=128, paso=140):
    o = [_cab(n, titulo, col)]
    o.append(_botella(70, 240, '', bot_txt, col))
    o.append(t(70, 262, '1 L = 1000 mL', 10.5, 'bold', col))
    xs = []
    for k, (tit, l1, l2) in enumerate(pasos):
        x = x0 + k * paso
        xs.append(x)
        o.append(f"<rect x='{x}' y='95' width='{w}' height='90' rx='10' fill='#f4f4f4' stroke='{col}' stroke-width='1.6'/>")
        o.append(t(x + w / 2, 120, tit, 10.5, 'bold', col) + t(x + w / 2, 145, l1, 9.5, 'normal', '#222') + t(x + w / 2, 168, l2, 10.5, 'bold', '#222'))
    o.append(f"<line x1='105' y1='140' x2='{x0 - 4}' y2='140' stroke='#666' stroke-width='2' marker-end='url(#pta)'/>")
    for x in xs[:-1]:
        o.append(f"<line x1='{x + w + 1}' y1='140' x2='{x + paso - 3}' y2='140' stroke='#666' stroke-width='2' marker-end='url(#pta)'/>")
    o.append(t(430, 230, final, 12, 'bold', MO))
    return fig(275, ''.join(o))


def L49_1():
    return _cajas_conc(1, 'La referencia: el NaCl 0,86 % (me imagino 1 L) → cuántas especies hay', VE, 'NaCl|0,86 %',
                       (('① lo que pesa', '1000 mL · 1,005 g/mL', '= 1005 g'),
                        ('② cuánto es NaCl', '1005 g · 0,0086', '= 8,64 g'),
                        ('③ a moles', '8,64 g ÷ 58,44', '= 0,148 mol → 0,148 M'),
                        ('④ se rompe', 'NaCl → Na⁺ + Cl⁻', '0,148 + 0,148 = 0,296 M')),
                       '0,296 M de especies → en 100 mL: 29,6 mmol. ¡Eso es lo que tiene que tener mi tampón!', x0=135, w=135, paso=148)


def L49_2():
    return _cajas_conc(2, 'El NH₃ comercial: me imagino 1 L de la botella y lo paso a molaridad', AZ, 'NH₃|30 %',
                       (('① lo que pesa', '1000 mL · 0,92 g/mL', '= 920 g'),
                        ('② cuánto es NH₃', '920 g · 0,30', '= 276 g de NH₃'),
                        ('③ a moles', '276 g ÷ 17,03 g/mol', '= 16,2 mol')),
                       '16,2 mol en 1 L → el NH₃ comercial es 16,2 M', x0=175, w=150, paso=170)


def L49_3():
    o = [_cab(3, 'Preparo el tampón: 0,39 mL de NH₃ comercial + 0,62 g de NH₄Cl, y enraso a 100 mL', MO)]
    o.append(_botella(40, 240, '', 'NH₃|16,2 M', C_NH3) + _vierte(40, 140, 191, 75, '0,39 mL', C_NH3))
    o.append(_bote(120, 235, 'NH₄Cl', C_NH4) + _espatula(140, 125, 210, 53))
    o.append(t(150, 100, '0,62 g', 10.5, 'bold', C_NH4))
    o.append(_phmetro(88, 196, '9,00', 201, 220, MO))
    o.append(t(300, 264, 'enraso a 100 mL', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 150, 95
    o.append(_lupa(cx, cy, r, None))
    o.append(_el(cx - 38, cy - 55, 'NH₃', C_NH3, 9) + _el(cx + 38, cy - 55, 'NH₄⁺', C_NH4, 9))
    o.append(_el(cx - 55, cy - 10, 'NH₄⁺', C_NH4, 9) + _el(cx + 55, cy - 10, 'NH₄⁺', C_NH4, 9) + _el(cx, cy - 10, 'NH₃', C_NH3, 9))
    o.append(_m(cx - 40, cy + 40, 'Cl⁻', C_CL, 13) + _m(cx + 5, cy + 45, 'Cl⁻', C_CL, 13) + _m(cx + 48, cy + 38, 'Cl⁻', C_CL, 13))
    o.append(_txt(479, 52, ['6,38 mmol NH₃', '11,6 mmol NH₄⁺', '11,6 mmol Cl⁻'], MO, 10.5))
    o.append(_txt(467, 214, ['Total 29,6 mmol', '= lo del NaCl → misma Π', 'NH₃/NH₄⁺ = 0,55 → pH 9,00'], VE, 10.5))
    return fig(290, ''.join(o))


D['P10-49_L1'] = L49_1
D['P10-49_L2'] = L49_2
D['P10-49_L3'] = L49_3
def L50_1():
    it = [('NH₃', C_NH3, 17)] * 3 + [('NH₄⁺', C_NH4, 17)] * 3 + [('Cl⁻', C_CL, 12)] * 3
    return _esc_tampon(1, 'Momento 1 · El tampón de partida: 1 L con NH₃ 0,250 M y NH₄Cl 0,250 M', VE, '9,26', it,
                       ['250 mmol NH₃', '250 mmol NH₄⁺', '250 mmol Cl⁻'], ['Mitad y mitad', '→ pH = pKa = 9,26', 'Quiero 9,0:', '¡BAJAR! → ácido'])


def L50_2():
    return _esc_echo(2, 'Momento 2 · Echo 12,1 mL de HCl 6 M (72,7 mmol de H₃O⁺)', RO, False, 'HCl|6 M', '12,1 mL', '9,00', 'pH 9,26 → 9,00',
                     ('H₃O⁺', C_H3O), ('NH₃', C_NH3), ('H₂O', C_H2O), ('NH₄⁺', C_NH4),
                     (('NH₃', C_NH3), ('NH₄⁺', C_NH4)), ('Cl⁻', C_CL),
                     ['Cada H₃O⁺ le da su H', 'a un NH₃', '(→, del todo)'],
                     ['Quedan 177 NH₃ y', '323 NH₄⁺ → pH 9,00'])


def L50_3():
    o = [_cab(3, 'Momento 3 · Lo que hay en el vaso final (1012 mL) y su Π', MO)]
    esp = (('NH₃', C_NH3, '0,175 M', 30), ('NH₄⁺', C_NH4, '0,319 M', 40), ('Cl⁻', C_CL, '0,319 M', 40),
           ('H₃O⁺', C_H3O, '10⁻⁹ M', 4), ('OH⁻', C_OH, '10⁻⁵ M', 5))
    xs = (90, 220, 350, 480, 590)
    for (s, c, conc, rr), x in zip(esp, xs):
        o.append(f"<circle cx='{x}' cy='120' r='{rr}' fill='{c}' fill-opacity='.85'/>")
        o.append(t(x, 185, s, 13, 'bold', c) + t(x, 204, conc, 11.5, 'bold', '#222'))
    for x in (155, 285):
        o.append(t(x, 126, '+', 22, 'bold', '#555'))
    o.append(t(535, 90, 'poquísimos:', 10, 'bold', '#777') + t(535, 104, 'no cuentan', 10, 'bold', '#777'))
    o.append(caja(30, 222, FW - 60, 46, ['Π: sumo lo disuelto: 0,175 + 0,319 + 0,319 = 0,813 M',
                                         'Π = 0,813 · 0,0821 · 298,15 = 19,9 atm'], MO))
    return fig(285, ''.join(o))


D['P10-50_L1'] = L50_1
D['P10-50_L2'] = L50_2
D['P10-50_L3'] = L50_3
def L51_1():
    return _esc_debil(1, 'Momento 1 · 100 mL de NH₄Cl 0,250 M solo (apartado a)', RO, '4,93', '25 mmol de NH₄⁺ · pH 4,93',
                      ('NH₄⁺', C_NH4), True, ('NH₃', C_NH3), ('H₃O⁺', C_H3O), [('Cl⁻', C_CL)],
                      ['Ácido débil:', 'unos poquísimos NH₄⁺', 'le dan su H al agua', '(⇌, con la Ka)'],
                      ['x = [H₃O⁺] = 1,17·10⁻⁵', '→ pH 4,93'])


def L51_2():
    return _cajas_conc(2, 'El NH₃ comercial (20 %): me imagino 1 L de la botella y lo paso a molaridad', AZ, 'NH₃|20 %',
                       (('① lo que pesa', '1000 mL · 0,92 g/mL', '= 920 g'),
                        ('② cuánto es NH₃', '920 g · 0,20', '= 184 g de NH₃'),
                        ('③ a moles', '184 g ÷ 17,03 g/mol', '= 10,8 mol')),
                       '10,8 mol en 1 L → este NH₃ comercial es 10,8 M', x0=175, w=150, paso=170)


def L51_3():
    o = [_cab(3, 'Momento 2 · Echo 1,3 mL de NH₃ comercial (13,7 mmol): NO reacciona, solo se junta', VE)]
    o.append(_botella(60, 240, '', 'NH₃|10,8 M', C_NH3) + _vierte(60, 140, 191, 75, '1,3 mL', C_NH3))
    o.append(_phmetro(88, 196, '9,00', 201, 220, VE))
    o.append(t(300, 264, 'pH 4,93 → 9,00', 10.5, 'bold', '#333'))
    cx, cy, r = 300, 150, 95
    o.append(_lupa(cx, cy, r, None))
    o.append(_el(cx - 38, cy - 55, 'NH₃', C_NH3, 9) + _el(cx + 38, cy - 55, 'NH₄⁺', C_NH4, 9))
    o.append(_el(cx - 55, cy - 10, 'NH₄⁺', C_NH4, 9) + _el(cx + 55, cy - 10, 'NH₃', C_NH3, 9) + _el(cx, cy - 10, 'NH₄⁺', C_NH4, 9))
    o.append(_m(cx - 30, cy + 42, 'Cl⁻', C_CL, 13) + _m(cx + 30, cy + 42, 'Cl⁻', C_CL, 13))
    o.append(_txt(479, 52, ['25 mmol NH₄⁺ (igual)', '13,7 mmol NH₃ (nuevo)', '25 mmol Cl⁻'], MO, 10.5))
    o.append(_txt(467, 214, ['Base + su ácido', '→ TAMPÓN', '13,7/25 = 0,55 → pH 9,00'], VE, 10.5))
    return fig(290, ''.join(o))


D['P10-51_L1'] = L51_1
D['P10-51_L2'] = L51_2
D['P10-51_L3'] = L51_3
C_H2SO3, C_HSO3, C_SO3 = RO, NA, VE


def L5b_1():
    it = [('HSO₃⁻', C_HSO3, 19)] * 5 + [('Na⁺', C_NA, 12)] * 5
    return _esc_tampon(1, 'Momento 1 · 100 mL de NaHSO₃ 0,050 M (el apartado a, del Tipo A)', NA, '4,54', it,
                       ['5,0 mmol HSO₃⁻', '5,0 mmol Na⁺'], ['Anfótero solo:', 'pH = (1,89 + 7,20)/2', '= 4,54'])


def L5b_2():
    return _esc_echo(2, 'Momento 2 · Echo 30 mL de NaOH 0,10 M (3,0 mmol de OH⁻)', AZ, False, 'NaOH|0,10 M', '30 mL', '7,38', 'pH 4,54 → 7,38',
                     ('HSO₃⁻', C_HSO3), ('OH⁻', C_OH), ('SO₃²⁻', C_SO3), ('H₂O', C_H2O),
                     (('HSO₃⁻', C_HSO3), ('SO₃²⁻', C_SO3)), ('Na⁺', C_NA),
                     ['Cada OH⁻ le quita', 'el H a un HSO₃⁻', '(→, del todo)'],
                     ['Quedan 2,0 HSO₃⁻ y', 'se forman 3,0 SO₃²⁻', '→ TAMPÓN, pH 7,38'])


def L5b_3():
    o = [_cab(3, '¿Qué pKa uso? Miro la fila del sulfito y dónde está la pareja que queda', MO)]
    noms = (('H₂SO₃', C_H2SO3, '0', 0), ('HSO₃⁻', C_HSO3, '2,0 mmol', 34), ('SO₃²⁻', C_SO3, '3,0 mmol', 42))
    xs = (120, 360, 600)
    y = 120
    for (s, c, conc, rr), x in zip(noms, xs):
        if rr:
            o.append(f"<circle cx='{x}' cy='{y}' r='{rr}' fill='{c}' fill-opacity='.85'/>")
        o.append(t(x, y + 72, s, 13, 'bold', c) + t(x, y + 90, conc, 11.5, 'bold', '#222'))
    for lab, x1, x2 in (('−H · pKa1 1,89', 160, 310), ('−H · pKa2 7,20', 410, 545)):
        o.append(f"<line x1='{x1}' y1='{y}' x2='{x2}' y2='{y}' stroke='#666' stroke-width='1.8' marker-end='url(#pta)'/>")
        o.append(t((x1 + x2) / 2, y - 10, lab, 10.5, 'bold', '#555'))
    o.append(f"<rect x='300' y='60' width='360' height='160' rx='10' fill='none' stroke='{MO}' stroke-width='2.5' stroke-dasharray='7 4'/>")
    o.append(caja(30, 232, FW - 60, 46, ['Quedan HSO₃⁻ y SO₃²⁻: se diferencian en el 2.º H → pareja del recuadro → pKa2 = 7,20',
                                         'pH = 7,20 + log(3,0/2,0) = 7,20 + 0,18 = 7,38'], MO))
    return fig(290, ''.join(o))


D['P10-5b_L1'] = L5b_1
D['P10-5b_L2'] = L5b_2
D['P10-5b_L3'] = L5b_3
# ------------------------------------------------------------------ Tipo D: escenas genéricas
def _bureta(x, ytop, ybot, col, etiqueta):
    """Bureta (x = centro) llena de valorante, con llave y punta."""
    o = [f"<rect x='{x-9}' y='{ytop}' width='18' height='{ybot-ytop}' rx='3' fill='white' stroke='{GLASS}' stroke-width='1.6'/>",
         f"<rect x='{x-7}' y='{ytop+18}' width='14' height='{ybot-ytop-20}' fill='{col}' opacity='.35'/>"]
    for k in range(1, 9):
        y = ytop + k * (ybot - ytop) / 9
        o.append(f"<line x1='{x-9}' y1='{y:.1f}' x2='{x-3}' y2='{y:.1f}' stroke='#777'/>")
    o.append(f"<rect x='{x-14}' y='{ybot+2}' width='28' height='7' rx='2' fill='#555'/>")
    o.append(f"<line x1='{x}' y1='{ybot}' x2='{x}' y2='{ybot+28}' stroke='{GLASS}' stroke-width='3'/>")
    o.append(t(x + 16, ytop + 14, etiqueta, 10.5, 'bold', col, 'start'))
    return ''.join(o)


def _matraz(x, ybase, col, liq=.55):
    """Matraz Erlenmeyer (x = centro, ybase = fondo)."""
    top = ybase - 95
    pts = f'{x-12},{top} {x-12},{top+30} {x-58},{ybase} {x+58},{ybase} {x+12},{top+30} {x+12},{top}'
    yl = ybase - 65 * liq
    w = 12 + (58 - 12) * (yl - (top + 30)) / (ybase - top - 30)
    return (f"<polygon points='{x-w:.1f},{yl:.1f} {x+w:.1f},{yl:.1f} {x+58},{ybase} {x-58},{ybase}' fill='{col}' opacity='.18'/>"
            f"<polygon points='{pts}' fill='none' stroke='{GLASS}' stroke-width='2'/>")


def _montaje(n, titulo, col, bur_txt, bur_col, mat_txt, mat_col, txt1, txt2):
    """Paso 0 de una valoración: bureta encima del matraz, pH-metro dentro."""
    o = [_cab(n, titulo, col)]
    o.append(_bureta(210, 48, 160, bur_col, bur_txt))
    o.append(_matraz(210, 292, mat_col))
    o.append(_phmetro(30, 60, '…', 232, 282, col))
    o.append(t(210, 308, mat_txt, 10.5, 'bold', mat_col))
    o.append(_txt(330, 70, txt1, col, 11))
    o.append(_txt(330, 190, txt2, MO, 11))
    return fig(318, ''.join(o))


_POS9 = ((-30, -55), (30, -55), (-55, -12), (0, -12), (55, -12), (-30, 32), (30, 32), (-25, 68), (25, 68))


def _esc_punto(n, titulo, col, fn, Vmax, paso, V, lab, especies, txt1, txt2, zonas=(), dl=(8, -10)):
    """Un punto de la curva: a la izquierda, la curva con el punto marcado; a la derecha, la lupa del matraz."""
    o = [_cab(n, titulo, col)]
    o.append(curva(62, 248, 270, 190, Vmax, fn, [(V, fn(V), lab, dl[0], dl[1])], xl='V añadido (mL)', paso=paso, zonas=zonas))
    cx, cy, r = 600, 160, 92
    o.append(_lupa(cx, cy, r, None, 'lo que hay en el matraz'))
    largo = max(len(s) for s, c in especies) > 9
    pos = ((-36, -58), (36, -58), (-36, -20), (36, -20), (-36, 18), (36, 18), (0, 56)) if largo else _POS9
    for (s, c), (dx, dy) in zip(especies, pos):
        o.append(_esp(cx + dx, cy + dy, s, c, 7) if len(s) > 4 else _m(cx + dx, cy + dy, s, c, 15))
    o.append(_txt(352, 66, txt1, col, 10.5))
    o.append(_txt(352, 190, txt2, MO, 10.5))
    return fig(292, ''.join(o))


C_H2SU, C_HSU, C_SU = RO, NA, VE
SU2, SU1, SU0 = 'H₂C₄H₄O₄', 'HC₄H₄O₄⁻', 'C₄H₄O₄²⁻'
_f52 = lambda V: ph_exacto(0.4 * V / (100 + V), 0, [(12.5 / (100 + V), [4.2, 5.6], 0)])


def L52_1():
    return _montaje(1, 'Paso 0 · El montaje: NaOH en la bureta, el ácido succínico en el matraz', AZ,
                    'NaOH 0,400 M', AZ, '100,0 mL de H₂C₄H₄O₄ 0,125 M = 12,5 mmol', RO,
                    ['Abro la llave poco a poco: cae NaOH', 'en el matraz y voy apuntando el pH.', 'Con los puntos dibujo la curva.'],
                    ['El ácido succínico tiene DOS H que se van:', 'HOOC–CH₂–CH₂–COOH (los dos –COOH)',
                     'Con 31,25 mL de NaOH se va el 1.º;', 'con otros 31,25 (62,5 en total), el 2.º.'])


def L52_2():
    return _esc_punto(2, 'Punto ① · V = 0: el ácido succínico solo', RO, _f52, 80, 20, 0, '① 2,55',
                      [(SU2, C_H2SU)] * 4 + [(SU1, C_HSU), ('H₃O⁺', C_H3O)] + [(SU2, C_H2SU)] * 3,
                      ['Ácido débil solo:', 'unos poquísimos sueltan', 'su 1.er H (⇌, Ka1)'], ['x = [H₃O⁺] = 2,8·10⁻³', '→ pH 2,55'])


def L52_3():
    return _esc_punto(3, 'Punto ② · V = 15,6 mL: la mitad del 1.er H se ha ido', NA, _f52, 80, 20, 15.625, '② 4,2',
                      [(SU2, C_H2SU), (SU1, C_HSU), (SU2, C_H2SU), (SU1, C_HSU), ('Na⁺', C_NA), (SU2, C_H2SU), (SU1, C_HSU), ('H₂O', C_H2O)],
                      ['6,25 mmol de OH⁻ han', 'quitado 6,25 primeros H'], ['Quedan 6,25 H₂C₄H₄O₄', 'y 6,25 HC₄H₄O₄⁻', 'mitad y mitad → pH = pKa1'])


def L52_4():
    return _esc_punto(4, 'Punto ③ · V = 31,25 mL: 1.ª equivalencia, solo HC₄H₄O₄⁻', NA, _f52, 80, 20, 31.25, '③ 4,9',
                      [(SU1, C_HSU)] * 5 + [('Na⁺', C_NA)] * 2 + [(SU1, C_HSU)] * 2,
                      ['12,5 mmol de OH⁻ han', 'quitado TODOS los 1.os H'], ['Solo queda HC₄H₄O₄⁻:', 'anfótero', '→ (4,2 + 5,6)/2 = 4,9'])


def L52_5():
    return _esc_punto(5, 'Punto ④ · V = 46,9 mL: la mitad del 2.º H se ha ido', VE, _f52, 80, 20, 46.875, '④ 5,6',
                      [(SU1, C_HSU), (SU0, C_SU), (SU1, C_HSU), (SU0, C_SU), ('Na⁺', C_NA), (SU1, C_HSU), (SU0, C_SU), ('Na⁺', C_NA)],
                      ['6,25 mmol más de OH⁻', 'quitan 6,25 segundos H'], ['6,25 HC₄H₄O₄⁻ y', '6,25 C₄H₄O₄²⁻', 'mitad y mitad → pH = pKa2'])


def L52_6():
    return _esc_punto(6, 'Punto ⑤ · V = 62,5 mL: 2.ª equivalencia, solo C₄H₄O₄²⁻', AZ, _f52, 80, 20, 62.5, '⑤ 9,24',
                      [(SU0, C_SU)] * 4 + [('Na⁺', C_NA)] * 2 + [(SU0, C_SU), (SU1, C_HSU), ('OH⁻', C_OH)],
                      ['Se han ido los DOS H', 'de todos: 12,5 C₄H₄O₄²⁻', 'en 162,5 mL'], ['Base débil sola:', 'coge un H del agua (Kb)', '→ pH 9,24'])


D['P10-52_L1'] = L52_1
D['P10-52_L2'] = L52_2
D['P10-52_L3'] = L52_3
D['P10-52_L4'] = L52_4
D['P10-52_L5'] = L52_5
D['P10-52_L6'] = L52_6
CI3, CI2, CI1, CI0 = 'H₃C₆H₅O₇', 'H₂C₆H₅O₇⁻', 'HC₆H₅O₇²⁻', 'C₆H₅O₇³⁻'
_f53 = lambda V: ph_exacto(225 / (100 + V), 1.5 * V / (100 + V), [(75 / (100 + V), [3.13, 4.76, 6.40], 0)])


def L53_1():
    return _montaje(1, 'Paso 0 · El montaje: HCl en la bureta, el citrato potásico en el matraz', RO,
                    'HCl 1,50 M', RO, '100,0 mL de K₃C₆H₅O₇ 0,750 M = 75 mmol', AZ,
                    ['Ahora lo que cae es un ÁCIDO fuerte:', 'cada H₃O⁺ le pone un H al citrato.', 'El pH va BAJANDO.'],
                    ['El C₆H₅O₇³⁻ tiene TRES sitios para coger H:', 'con 50 mL (75 mmol) se llena el 1.º;',
                     'con 100 mL, el 2.º; con 150 mL, el 3.º.'])


def L53_2():
    return _fila4(2, 'La fila del cítrico: el HCl me lleva de DERECHA a IZQUIERDA (le va poniendo H)', MO,
                  ((CI3, C_H3CIT), (CI2, C_H2CIT), (CI1, C_HCIT), (CI0, C_CIT)),
                  ('pKa1 3,13', 'pKa2 4,76', 'pKa3 6,40'), (('', 0), ('', 0), ('', 0), ('75 mmol', 42)),
                  ['Empiezo a la derecha (C₆H₅O₇³⁻). El 1.er H que entra forma HC₆H₅O₇²⁻ → esa pareja va con pKa3',
                   'El 2.º H forma H₂C₆H₅O₇⁻ → pareja con pKa2. ¡Al revés que con un ácido y NaOH!'],
                  (395, 300)).replace('</svg>', f"<line x1='560' y1='58' x2='130' y2='58' stroke='{RO}' stroke-width='2.5'/><polygon points='118,58 132,51 132,65' fill='{RO}'/>"
                                    + t(340, 50, '+H, +H, +H: lo que hace el HCl', 11, 'bold', RO) + '</svg>')


def L53_3():
    return _esc_punto(3, 'Apartado a · V = 0: el citrato solo', AZ, _f53, 160, 40, 0, 'a) 10,14',
                      [(CI0, C_CIT)] * 4 + [('K⁺', C_NA), (CI1, C_HCIT), ('OH⁻', C_OH), ('K⁺', C_NA), (CI0, C_CIT)],
                      ['Base débil sola:', 'unos poquísimos cogen', 'un H del agua (Kb)'], ['Kb = Kw/Ka3 = 2,51·10⁻⁸', '[OH⁻] = 1,37·10⁻⁴', '→ pH 10,14'])


def L53_4():
    return _esc_punto(4, 'Apartado b · V = 40,0 mL: 60 mmol de H₃O⁺ (aún no llega a 50 mL)', NA, _f53, 160, 40, 40, 'b) 5,80 (H-H)',
                      [(CI1, C_HCIT)] * 4 + [(CI0, C_CIT), ('K⁺', C_NA), ('Cl⁻', C_CL), (CI1, C_HCIT), ('K⁺', C_NA)],
                      ['60 H₃O⁺ ponen el 1.er H', 'a 60 de los 75 citratos'], ['Quedan 15 C₆H₅O₇³⁻', 'y 60 HC₆H₅O₇²⁻ → tampón', 'pKa3 → pH 5,80'])


def L53_5():
    return _esc_punto(5, 'Apartado c · V = 68,3 mL: 102,4 mmol de H₃O⁺ → pH 5,00', VE, _f53, 160, 40, 68.3, 'c) 5,00',
                      [(CI1, C_HCIT), (CI2, C_H2CIT), (CI1, C_HCIT), (CI1, C_HCIT), (CI2, C_H2CIT), ('K⁺', C_NA), ('Cl⁻', C_CL), ('K⁺', C_NA), ('Cl⁻', C_CL)],
                      ['75 ponen el 1.er H a todos;', 'otros 27,4 ponen el 2.º H'], ['47,6 HC₆H₅O₇²⁻ y', '27,4 H₂C₆H₅O₇⁻ → tampón', 'pKa2 → pH 5,00'])


D['P10-53_L1'] = L53_1
D['P10-53_L2'] = L53_2
D['P10-53_L3'] = L53_3
D['P10-53_L4'] = L53_4
D['P10-53_L5'] = L53_5
C_HNO2, C_NO2 = NA, VE
_f54 = lambda V: ph_exacto(0.5 * V / (100 + V), 10 / (100 + V), [(0.5 * V / (100 + V), [3.14], 0)])


def L54_1():
    return _montaje(1, 'Paso 0 · El montaje AL REVÉS: la base débil en la bureta, el HCl en el matraz', VE,
                    'NaNO₂ 0,500 M', VE, '100,0 mL de HCl 0,100 M = 10 mmol de H₃O⁺', RO,
                    ['Cae NO₂⁻ (una base débil):', 'cada NO₂⁻ coge un H de un H₃O⁺', '(→, del todo, hay ácido fuerte).', 'El pH va SUBIENDO.'],
                    ['10 mmol de H₃O⁺ ÷ 0,500 M = 20 mL:', 'a los 20 mL se acaba el H₃O⁺', '(equivalencia).'])


def L54_2():
    return _esc_punto(2, 'Apartado a · 10,0 mL de NaNO₂ (5 mmol): todavía SOBRA HCl', RO, _f54, 40, 10, 10, 'a) 1,34',
                      [('H₃O⁺', C_H3O), ('HNO₂', C_HNO2), ('H₃O⁺', C_H3O), ('HNO₂', C_HNO2), ('Cl⁻', C_CL), ('H₃O⁺', C_H3O), ('HNO₂', C_HNO2), ('Na⁺', C_NA), ('Cl⁻', C_CL)],
                      ['5 NO₂⁻ se comen', '5 de los 10 H₃O⁺'], ['Sobran 5 H₃O⁺', '(ácido fuerte) en 110 mL', '→ pH 1,34'])


def L54_3():
    return _esc_punto(3, 'Apartado b · 20,0 mL (10 mmol): equivalencia, solo HNO₂', NA, _f54, 40, 10, 20, 'b) 2,13',
                      [('HNO₂', C_HNO2)] * 4 + [('Na⁺', C_NA), ('Cl⁻', C_CL), ('NO₂⁻', C_NO2), ('H₃O⁺', C_H3O), ('HNO₂', C_HNO2)],
                      ['10 NO₂⁻ se comen', 'los 10 H₃O⁺: no sobra nada'], ['Queda HNO₂ solo:', 'ácido débil en 120 mL', '→ pH 2,13'])


def L54_4():
    return _esc_punto(4, 'Apartado c · 30,0 mL (15 mmol): sobra NO₂⁻ → tampón', VE, _f54, 40, 10, 30, 'c) 2,84',
                      [('HNO₂', C_HNO2), ('NO₂⁻', C_NO2), ('HNO₂', C_HNO2), ('HNO₂', C_HNO2), ('NO₂⁻', C_NO2), ('Na⁺', C_NA), ('Cl⁻', C_CL), ('HNO₂', C_HNO2), ('Na⁺', C_NA)],
                      ['10 HNO₂ formados', 'y sobran 5 NO₂⁻'], ['Ácido + su base:', 'TAMPÓN', '→ H-H: pH 2,84'])


D['P10-54_L1'] = L54_1
D['P10-54_L2'] = L54_2
D['P10-54_L3'] = L54_3
D['P10-54_L4'] = L54_4
_f55 = lambda V: ph_exacto((21 + V) / (100 + V), 0, [(21 / (100 + V), [2.15, 7.20, 12.38], 0)])


def L55_1():
    return _montaje(1, 'Paso 0 · El montaje: NaOH en la bureta, el NaH₂PO₄ en el matraz', AZ,
                    'NaOH 1,00 M', AZ, '100,0 mL de NaH₂PO₄ 0,210 M = 21 mmol', MO,
                    ['Cada OH⁻ le quita un H', 'al fosfato (→, del todo).', 'El pH va SUBIENDO.'],
                    ['El H₂PO₄⁻ ya perdió su 1.er H:', 'le quedan DOS por quitar.',
                     '21 mmol ÷ 1,00 M = 21 mL por H', '(equivalencias a 21 y 42 mL).'])


def L55_2():
    return _fila4(2, 'La fila del fosfato: empiezo en el H₂PO₄⁻ y la NaOH me lleva a la DERECHA', MO, FOSF4,
                  ('pKa1 2,15', 'pKa2 7,20', 'pKa3 12,38'), (('', 0), ('21 mmol', 42), ('', 0), ('', 0)),
                  ['Empiezo en el 2.º: H₂PO₄⁻ (anfótero, entre pKa1 y pKa2). El 1.er OH⁻ forma HPO₄²⁻ → pareja del pKa2',
                   'Cuando ya son todos HPO₄²⁻ (21 mL), los OH⁻ siguientes forman PO₄³⁻ → pareja del pKa3'],
                  (212, 116))


def L55_3():
    return _esc_punto(3, 'Apartado a · V = 0: el H₂PO₄⁻ solo (anfótero)', MO, _f55, 60, 10, 0, 'a) 4,67',
                      [('H₂PO₄⁻', C_H2PO4)] * 5 + [('Na⁺', C_NA)] * 2 + [('H₂PO₄⁻', C_H2PO4)] * 2,
                      ['Puede dar un H y', 'puede coger uno:', 'ANFÓTERO'], ['pH = (2,15 + 7,20)/2', '= 4,67'])


def L55_4():
    return _esc_punto(4, 'Apartado b · V = 10,0 mL: 10 mmol de OH⁻', VE, _f55, 60, 10, 10, 'b) 7,16',
                      [('H₂PO₄⁻', C_H2PO4), ('HPO₄²⁻', C_HPO4), ('H₂PO₄⁻', C_H2PO4), ('HPO₄²⁻', C_HPO4), ('H₂PO₄⁻', C_H2PO4), ('Na⁺', C_NA), ('HPO₄²⁻', C_HPO4), ('Na⁺', C_NA), ('Na⁺', C_NA)],
                      ['10 OH⁻ quitan un H', 'a 10 de los 21 H₂PO₄⁻'], ['11 H₂PO₄⁻ y 10 HPO₄²⁻', '→ tampón, pKa2', '→ pH 7,16'])


def L55_5():
    return _esc_punto(5, 'Apartado c · V = 30,0 mL: 30 mmol de OH⁻ (21 + 9)', AZ, _f55, 60, 10, 30, 'c) 12,25',
                      [('HPO₄²⁻', C_HPO4), ('PO₄³⁻', AZ), ('HPO₄²⁻', C_HPO4), ('HPO₄²⁻', C_HPO4), ('PO₄³⁻', AZ), ('Na⁺', C_NA), ('Na⁺', C_NA), ('PO₄³⁻', AZ), ('Na⁺', C_NA)],
                      ['21 OH⁻: todos a HPO₄²⁻;', 'los 9 que quedan → PO₄³⁻'], ['12 HPO₄²⁻ y 9 PO₄³⁻', '→ tampón, pKa3', '→ pH 12,25'])


def L55_6():
    return _esc_punto(6, 'Apartado d · V = 50,0 mL: me paso, sobra NaOH', RO, _f55, 60, 10, 50, 'd) 12,73',
                      [('PO₄³⁻', AZ), ('OH⁻', C_OH), ('PO₄³⁻', AZ), ('PO₄³⁻', AZ), ('OH⁻', C_OH), ('Na⁺', C_NA), ('Na⁺', C_NA), ('PO₄³⁻', AZ), ('Na⁺', C_NA)],
                      ['42 OH⁻ quitan los dos H;', 'sobran 8 OH⁻'], ['Manda el fuerte:', '[OH⁻] = 8/150', '→ pH 12,73'])


D['P10-55_L1'] = L55_1
D['P10-55_L2'] = L55_2
D['P10-55_L3'] = L55_3
D['P10-55_L4'] = L55_4
D['P10-55_L5'] = L55_5
D['P10-55_L6'] = L55_6
_f56 = lambda V: ph_exacto(0.2 * V / (100 + V), 0, [(10 / (100 + V), [4.2, 5.6], 0)])


def L56_1():
    return _montaje(1, 'Paso 0 · El montaje: NaOH 0,200 M en la bureta, el succínico en el matraz', AZ,
                    'NaOH 0,200 M', AZ, '100 mL de H₂C₄H₄O₄ 0,100 M = 10 mmol', RO,
                    ['El mismo ácido que el P10-52', '(dos H: dos –COOH),', 'pero con otras cantidades.'],
                    ['10 mmol ÷ 0,200 M = 50 mL por H:', '1.ª equivalencia a 50 mL,', '2.ª a 100 mL.'])


def L56_2():
    return _esc_punto(2, 'Punto ① · V = 0: el ácido succínico solo', RO, _f56, 120, 20, 0, '① 2,6',
                      [(SU2, C_H2SU)] * 4 + [(SU1, C_HSU), ('H₃O⁺', C_H3O)] + [(SU2, C_H2SU)] * 3,
                      ['Ácido débil solo', '(⇌, con la Ka1)'], ['x = [H₃O⁺] = 2,5·10⁻³', '→ pH 2,6'])


def L56_3():
    return _esc_punto(3, 'Punto ② · V = 25 mL (5 mmol de OH⁻): la mitad del 1.er H', NA, _f56, 120, 20, 25, '② 4,2',
                      [(SU2, C_H2SU), (SU1, C_HSU), (SU2, C_H2SU), (SU1, C_HSU), ('Na⁺', C_NA), (SU2, C_H2SU), (SU1, C_HSU), ('H₂O', C_H2O)],
                      ['5 OH⁻ quitan', '5 primeros H'], ['5 H₂C₄H₄O₄ y', '5 HC₄H₄O₄⁻', '→ pH = pKa1 = 4,2'])


def L56_4():
    return _esc_punto(4, 'Punto ③ · V = 50 mL (10 mmol de OH⁻): solo HC₄H₄O₄⁻', NA, _f56, 120, 20, 50, '③ 4,9',
                      [(SU1, C_HSU)] * 5 + [('Na⁺', C_NA)] * 2 + [(SU1, C_HSU)] * 2,
                      ['10 OH⁻ quitan', 'todos los 1.os H'], ['Anfótero solo', '→ (4,2 + 5,6)/2 = 4,9'])


def L56_5():
    return _esc_punto(5, 'Punto ④ · V = 75 mL (15 mmol de OH⁻): la mitad del 2.º H', VE, _f56, 120, 20, 75, '④ 5,6',
                      [(SU1, C_HSU), (SU0, C_SU), (SU1, C_HSU), (SU0, C_SU), ('Na⁺', C_NA), (SU1, C_HSU), (SU0, C_SU), ('Na⁺', C_NA)],
                      ['10 para los 1.os H;', '5 para los 2.os'], ['5 HC₄H₄O₄⁻ y', '5 C₄H₄O₄²⁻', '→ pH = pKa2 = 5,6'])


def L56_6():
    return _esc_punto(6, 'Punto ⑤ · V = 100 mL (20 mmol de OH⁻): solo C₄H₄O₄²⁻', AZ, _f56, 120, 20, 100, '⑤ 9,15',
                      [(SU0, C_SU)] * 4 + [('Na⁺', C_NA)] * 2 + [(SU0, C_SU), (SU1, C_HSU), ('OH⁻', C_OH)],
                      ['Se han ido los dos H:', '10 C₄H₄O₄²⁻ en 200 mL'], ['Base débil sola', '(Kb = Kw/Ka2)', '→ pH 9,15'])


for _k, _f in enumerate((L56_1, L56_2, L56_3, L56_4, L56_5, L56_6), 1):
    D[f'P10-56_L{_k}'] = _f
OX2, OX1, OX0 = 'H₂C₂O₄', 'HC₂O₄⁻', 'C₂O₄²⁻'
_f57 = lambda V: ph_exacto(0.15 * V / (100 + V), 0, [(10 / (100 + V), [1.25, 4.27], 0)])


def L57_1():
    return _montaje(1, 'Paso 0 · El montaje: NaOH 0,1500 M en la bureta, el ácido oxálico en el matraz', AZ,
                    'NaOH 0,1500 M', AZ, '100,0 mL de H₂C₂O₄ 0,1000 M = 10 mmol', RO,
                    ['Ácido oxálico: HOOC–COOH', '(dos –COOH → dos H: diprótico).', 'pKa1 = 1,25: ¡el 1.er H se va', 'con muchísima facilidad!'],
                    ['10 mmol ÷ 0,1500 M = 66,7 mL por H:', '1.ª equivalencia a 66,7 mL,', '2.ª a 133,3 mL.'])


def L57_2():
    return _esc_punto(2, 'Punto ① · V = 0: el oxálico solo (¡se rompe la mitad!)', RO, _f57, 160, 40, 0, '① 1,28',
                      [(OX2, C_H2SU), (OX1, C_HSU), ('H₃O⁺', C_H3O), (OX2, C_H2SU), (OX1, C_HSU), ('H₃O⁺', C_H3O), (OX2, C_H2SU), (OX1, C_HSU), ('H₃O⁺', C_H3O)],
                      ['Ácido débil, pero', 'casi fuerte: Ka1 = 0,056'], ['Se rompe un 52 %:', 'NO se puede quitar la x', '→ 2.º grado → pH 1,28'])


def L57_3():
    return _esc_punto(3, 'Punto ② · V = 33,3 mL (5 mmol de OH⁻): la mitad del 1.er H', NA, _f57, 160, 40, 33.3, '② 1,25 (H-H)',
                      [(OX2, C_H2SU), (OX1, C_HSU), (OX2, C_H2SU), (OX1, C_HSU), ('Na⁺', C_NA), (OX1, C_HSU), (OX2, C_H2SU), (OX1, C_HSU), ('H₃O⁺', C_H3O)],
                      ['5 OH⁻ quitan 5', 'primeros H'], ['H-H: pH = pKa1 = 1,25', '⚠️ el punto rojo (exacto)', 'sale más alto: 1,72'])


def L57_4():
    return _esc_punto(4, 'Punto ③ · V = 66,7 mL (10 mmol de OH⁻): solo HC₂O₄⁻', NA, _f57, 160, 40, 66.7, '③ 2,76',
                      [(OX1, C_HSU)] * 5 + [('Na⁺', C_NA)] * 2 + [(OX1, C_HSU)] * 2,
                      ['10 OH⁻ quitan', 'todos los 1.os H'], ['Anfótero solo', '→ (1,25 + 4,27)/2', '= 2,76'])


def L57_5():
    return _esc_punto(5, 'Punto ④ · V = 100 mL (15 mmol de OH⁻): la mitad del 2.º H', VE, _f57, 160, 40, 100, '④ 4,27',
                      [(OX1, C_HSU), (OX0, C_SU), (OX1, C_HSU), (OX0, C_SU), ('Na⁺', C_NA), (OX1, C_HSU), (OX0, C_SU), ('Na⁺', C_NA)],
                      ['10 para los 1.os H;', '5 para los 2.os'], ['5 HC₂O₄⁻ y 5 C₂O₄²⁻', '→ pH = pKa2 = 4,27'])


def L57_6():
    return _esc_punto(6, 'Punto ⑤ · V = 133,3 mL (20 mmol de OH⁻): solo C₂O₄²⁻', AZ, _f57, 160, 40, 133.33, '⑤ 8,45',
                      [(OX0, C_SU)] * 4 + [('Na⁺', C_NA)] * 2 + [(OX0, C_SU), (OX1, C_HSU), ('OH⁻', C_OH)],
                      ['Se han ido los dos H:', '10 C₂O₄²⁻ en 233,3 mL'], ['Base débil sola', '(Kb = Kw/Ka2)', '→ pH 8,45'])


for _k, _f in enumerate((L57_1, L57_2, L57_3, L57_4, L57_5, L57_6), 1):
    D[f'P10-57_L{_k}'] = _f
_f58 = lambda V: ph_exacto(0, 0.2 * V / (50 + V), [(6 / (50 + V), [10.78], 1)])


def L58_1():
    return _montaje(1, 'Paso 0 · El montaje: HCl en la bureta, la trietilamina (base débil) en el matraz', RO,
                    'HCl 0,200 M', RO, '50,0 mL de (CH₃CH₂)₃N 0,120 M = 6 mmol', AZ,
                    ['Cae ácido fuerte: cada H₃O⁺', 'le pone un H a una (CH₃CH₂)₃N', '(→, del todo). El pH BAJA.'],
                    ['6 mmol ÷ 0,200 M = 30 mL:', 'equivalencia a 30 mL;', 'la mitad, a 15 mL.'])


def L58_2():
    return _esc_punto(2, 'Punto ① · V = 0: la trietilamina sola', AZ, _f58, 40, 10, 0, '① 11,91',
                      [(TEA_, C_TEA)] * 4 + [(TEAH_, C_TEAH), ('OH⁻', C_OH)] + [(TEA_, C_TEA)] * 2,
                      ['Base débil sola:', 'unas pocas cogen un H', 'del agua (⇌, Kb)'], ['[OH⁻] = 8,2·10⁻³', '(2.º grado) → pOH 2,09', '→ pH 11,91'])


def L58_3():
    return _esc_punto(3, 'Punto ② · V = 15,0 mL (3 mmol de H₃O⁺): la mitad → disolución reguladora', VE, _f58, 40, 10, 15, '② 10,78',
                      [(TEA_, C_TEA), (TEAH_, C_TEAH), (TEA_, C_TEA), (TEAH_, C_TEAH), ('Cl⁻', C_CL), (TEA_, C_TEA), (TEAH_, C_TEAH), ('Cl⁻', C_CL)],
                      ['3 H₃O⁺ ponen un H', 'a 3 de las 6 bases'], ['3 base y 3 ácido:', 'mitad y mitad', '→ pH = pKa = 10,78'])


def L58_4():
    return _esc_punto(4, 'Punto ③ · V = 30,0 mL (6 mmol de H₃O⁺): equivalencia', RO, _f58, 40, 10, 30, '③ 5,95',
                      [(TEAH_, C_TEAH)] * 4 + [('Cl⁻', C_CL), ('H₃O⁺', C_H3O), (TEAH_, C_TEAH)],
                      ['6 H₃O⁺ ponen un H', 'a TODAS las bases'], ['Solo queda el ácido', '(CH₃CH₂)₃NH⁺: ácido débil', '→ pH 5,95'])


for _k, _f in enumerate((L58_1, L58_2, L58_3, L58_4), 1):
    D[f'P10-58_L{_k}'] = _f
_f59 = lambda V: ph_exacto(2.75 / (25 + V), 0, [(0.122 * V / (25 + V), [4.74], 0)])


def L59_1():
    return _montaje(1, 'Paso 0 · El montaje AL REVÉS: el ácido acético en la bureta, la NaOH en el matraz', RO,
                    'CH₃COOH 0,1220 M', RO, '25,00 mL de NaOH 0,110 M = 2,75 mmol de OH⁻', AZ,
                    ['Cae ácido débil: cada CH₃COOH', 'le da su H a un OH⁻', '(→, del todo: el OH⁻ es fuerte).', 'El pH va BAJANDO.'],
                    ['2,75 mmol ÷ 0,1220 M = 22,54 mL:', 'a los 22,54 mL se acaba el OH⁻', '(equivalencia).'])


def L59_2():
    return _esc_punto(2, 'Apartado a · V = 22,54 mL: equivalencia, solo CH₃COO⁻', VE, _f59, 40, 10, 22.54, 'a) 8,75',
                      [('CH₃COO⁻', C_AC)] * 4 + [('Na⁺', C_NA)] * 2 + [('CH₃COO⁻', C_AC), ('CH₃COOH', C_HAC), ('OH⁻', C_OH)],
                      ['2,75 CH₃COOH se comen', 'los 2,75 OH⁻: no sobra nada'], ['Queda CH₃COO⁻ solo:', 'base débil (Kb)', '→ pH 8,75'])


def L59_3():
    return _esc_punto(3, 'Apartado b · V = 30,0 mL: me paso, sobra CH₃COOH → tampón', RO, _f59, 40, 10, 30, 'b) 5,22',
                      [('CH₃COO⁻', C_AC), ('CH₃COOH', C_HAC), ('CH₃COO⁻', C_AC), ('CH₃COO⁻', C_AC), ('Na⁺', C_NA), ('CH₃COO⁻', C_AC), ('Na⁺', C_NA), ('Na⁺', C_NA)],
                      ['3,66 CH₃COOH: 2,75 se', 'gastan, sobran 0,91'], ['2,75 CH₃COO⁻ y', '0,91 CH₃COOH → tampón', '→ pH 5,22'])


for _k, _f in enumerate((L59_1, L59_2, L59_3), 1):
    D[f'P10-59_L{_k}'] = _f
C_TMA, C_TMAH = AZ, NA
_f60 = lambda V: ph_exacto(0.45 * V / (25 + V), 12.5 / (25 + V), [(12.5 / (25 + V), [9.87], 1)])


def L60_1():
    return _montaje(1, 'Paso 0 · El montaje: NaOH en la bureta, el cloruro de trimetilamonio en el matraz', AZ,
                    'NaOH 0,450 M', AZ, '25,00 mL de (CH₃)₃NHCl 0,500 M = 12,5 mmol', NA,
                    ['(CH₃)₃NHCl → (CH₃)₃NH⁺ + Cl⁻', 'El (CH₃)₃NH⁺ es un ÁCIDO débil:', 'cada OH⁻ le quita su H (→).', 'El pH va SUBIENDO.'],
                    ['12,5 mmol ÷ 0,450 M = 27,8 mL:', 'equivalencia a 27,8 mL;', 'la mitad, a 13,9 mL.'])


def L60_2():
    return _esc_punto(2, 'Apartado a · V = 0: el (CH₃)₃NH⁺ solo', NA, _f60, 50, 10, 0, 'a) 5,09',
                      [(TMAH, C_TMAH)] * 4 + [(TMA, C_TMA), ('H₃O⁺', C_H3O), ('Cl⁻', C_CL)],
                      ['Ácido débil solo:', 'unos poquísimos dan', 'su H al agua (⇌, Ka)'], ['x = [H₃O⁺] = 8,2·10⁻⁶', '→ pH 5,09'])


def L60_3():
    return _esc_punto(3, 'Apartado b · V = 13,9 mL (6,25 mmol de OH⁻): disolución reguladora', VE, _f60, 50, 10, 13.89, 'b) 9,87',
                      [(TMAH, C_TMAH), (TMA, C_TMA), (TMAH, C_TMAH), (TMA, C_TMA), ('Cl⁻', C_CL), ('Na⁺', C_NA), (TMAH, C_TMAH)],
                      ['6,25 OH⁻ quitan el H', 'a la mitad'], ['Mitad y mitad', '→ pH = pKa = 9,87'])


def L60_4():
    return _esc_punto(4, 'Apartado c · V = 27,8 mL (12,5 mmol de OH⁻): equivalencia', AZ, _f60, 50, 10, 27.78, 'c) 11,62',
                      [(TMA, C_TMA)] * 4 + [('Cl⁻', C_CL), ('Na⁺', C_NA), ('OH⁻', C_OH)],
                      ['12,5 OH⁻ quitan el H', 'a TODOS'], ['Solo (CH₃)₃N:', 'base débil (Kb)', '→ pH 11,62'], dl=(8, 22))


def L60_5():
    return _esc_punto(5, 'Apartado d · V = 42,9 mL: sobra NaOH hasta pH 13', RO, _f60, 50, 10, 42.86, 'd) 13',
                      [(TMA, C_TMA), ('OH⁻', C_OH), (TMA, C_TMA), ('OH⁻', C_OH), ('Na⁺', C_NA), ('Cl⁻', C_CL), ('Na⁺', C_NA)],
                      ['Ya no hay nada a lo que', 'quitar H: el OH⁻ SOBRA'], ['pH 13 → [OH⁻] = 0,1 M', 'de NaOH sobrante', '→ 42,9 mL'])


for _k, _f in enumerate((L60_1, L60_2, L60_3, L60_4, L60_5), 1):
    D[f'P10-60_L{_k}'] = _f
_f61 = lambda V: ph_exacto(0.139 * V / (17 + V), 0, [(3.072 / (17 + V), [4.74], 0)])


def L61_1():
    return _montaje(1, 'Paso 0 · El montaje: NaOH en la bureta, el vinagre (diluido) con el indicador en el matraz', AZ,
                    'NaOH 0,139 M', AZ, '2,00 mL de vinagre + 15,0 mL de agua = 17,0 mL', RO,
                    ['Voy echando NaOH hasta que', 'el INDICADOR cambia de color', '(«punto final»). Apunto los mL.'],
                    ['Con los mL de NaOH saco los mmol', 'de CH₃COOH… y su concentración', 'en los 2,00 mL de vinagre.'])


def L61_2():
    return _esc_punto(2, 'Bien · Fenolftaleína: se pone rosa en el salto, a 22,10 mL', VE, _f61, 30, 5, 22.10, 'fenolftaleína: 22,10 mL',
                      [('CH₃COO⁻', C_AC)] * 4 + [('Na⁺', C_NA)] * 2 + [('CH₃COO⁻', C_AC)],
                      ['Vira en pH ≈ 8-10:', 'justo en el salto', '= la equivalencia'], ['3,072 mmol de OH⁻', '= 3,072 de CH₃COOH', '→ 1,536 M ✔'], dl=(-8, -10))


def L61_3():
    return _esc_punto(3, 'Mal · Indicador que vira a pH 12: no cambia hasta 25,13 mL', RO, _f61, 30, 5, 25.13, 'pH 12: 25,13 mL',
                      [('CH₃COO⁻', C_AC), ('OH⁻', C_OH), ('CH₃COO⁻', C_AC), ('CH₃COO⁻', C_AC), ('Na⁺', C_NA), ('OH⁻', C_OH), ('Na⁺', C_NA), ('CH₃COO⁻', C_AC)],
                      ['Me paso ≈ 3 mL:', 'sobra NaOH hasta', '[OH⁻] = 0,01 M'], ['Creo que TODO eso', 'fue para el acético', '→ 1,747 M ✘'], dl=(-8, 22))


for _k, _f in enumerate((L61_1, L61_2, L61_3), 1):
    D[f'P10-61_L{_k}'] = _f
_f62 = lambda V: ph_exacto(0, 0.475 * V / (20 + V), [(6.36 / (20 + V), [9.255], 1)])


def L62_1():
    return _montaje(1, 'Paso 0 · El montaje: HCl en la bureta, el NH₃ en el matraz', RO,
                    'HCl 0,475 M', RO, '20,00 mL de NH₃ 0,318 M = 6,36 mmol', AZ,
                    ['Cae ácido fuerte: cada H₃O⁺', 'le pone un H a un NH₃ (→).', 'El pH BAJA.'],
                    ['6,36 mmol ÷ 0,475 M = 13,39 mL:', 'ahí se acaba el NH₃', '(equivalencia).'])


def L62_2():
    return _esc_punto(2, 'Apartado a · V = 10,00 mL (4,75 mmol de H₃O⁺): antes de la equivalencia', VE, _f62, 20, 5, 10, 'a) 8,79',
                      [('NH₃', C_NH3), ('NH₄⁺', C_NH4), ('NH₄⁺', C_NH4), ('NH₄⁺', C_NH4), ('Cl⁻', C_CL), ('NH₃', C_NH3), ('NH₄⁺', C_NH4), ('Cl⁻', C_CL), ('Cl⁻', C_CL)],
                      ['4,75 H₃O⁺ ponen un H', 'a 4,75 de los 6,36 NH₃'], ['Quedan 1,61 NH₃', 'y 4,75 NH₄⁺ → tampón', '→ pH 8,79'], dl=(8, -10))


def L62_3():
    return _esc_punto(3, 'Apartado c · V = 13,39 mL (6,36 mmol de H₃O⁺): equivalencia', NA, _f62, 20, 5, 13.39, 'c) 4,99',
                      [('NH₄⁺', C_NH4)] * 4 + [('Cl⁻', C_CL)] * 2 + [('NH₄⁺', C_NH4), ('NH₃', C_NH3), ('H₃O⁺', C_H3O)],
                      ['6,36 H₃O⁺ ponen un H', 'a TODOS los NH₃'], ['Solo NH₄⁺:', 'ácido débil (Ka)', '→ pH 4,99'])


def L62_4():
    return _esc_punto(4, 'Apartado b · V = 15,00 mL (7,125 mmol de H₃O⁺): me paso', RO, _f62, 20, 5, 15, 'b) 1,66',
                      [('NH₄⁺', C_NH4), ('H₃O⁺', C_H3O), ('NH₄⁺', C_NH4), ('NH₄⁺', C_NH4), ('Cl⁻', C_CL), ('NH₄⁺', C_NH4), ('Cl⁻', C_CL), ('H₃O⁺', C_H3O), ('Cl⁻', C_CL)],
                      ['6,36 se gastan con el NH₃;', 'sobran 0,765 H₃O⁺'], ['Manda el fuerte:', '0,765/35,0 = 0,0219 M', '→ pH 1,66'])


for _k, _f in enumerate((L62_1, L62_2, L62_3, L62_4), 1):
    D[f'P10-62_L{_k}'] = _f
_f63 = lambda V: ph_exacto(0.1 * V / (100 + V), 0, [(10 / (100 + V), [3.347], 0)])


def L63_1():
    return _montaje(1, 'Paso 0 · El montaje: NaOH en la bureta, el ácido nitroso en el matraz', AZ,
                    'NaOH 0,10 M', AZ, '100 mL de HNO₂ 0,10 M = 10 mmol', NA,
                    ['Cada OH⁻ le quita el H', 'a un HNO₂ (→, del todo).', 'El pH SUBE.'],
                    ['10 mmol ÷ 0,10 M = 100 mL:', 'ahí se acaba el HNO₂', '(equivalencia).'])


def L63_2():
    return _esc_punto(2, 'Apartado a · V = 0: el HNO₂ solo', NA, _f63, 120, 20, 0, 'a) 2,19',
                      [('HNO₂', C_HNO2)] * 3 + [('NO₂⁻', C_NO2), ('H₃O⁺', C_H3O)] + [('HNO₂', C_HNO2)] * 3,
                      ['Ácido débil solo', '(⇌, con la Ka)'], ['Se rompe un 6,5 %:', '2.º grado → [H₃O⁺]', '= 6,5·10⁻³ → pH 2,19'])


def L63_3():
    return _esc_punto(3, 'Apartado b · V = 80 mL (8 mmol de OH⁻)', VE, _f63, 120, 20, 80, 'b) 3,95',
                      [('NO₂⁻', C_NO2), ('NO₂⁻', C_NO2), ('HNO₂', C_HNO2), ('NO₂⁻', C_NO2), ('NO₂⁻', C_NO2), ('Na⁺', C_NA), ('NO₂⁻', C_NO2), ('Na⁺', C_NA), ('Na⁺', C_NA)],
                      ['8 OH⁻ quitan el H', 'a 8 de los 10 HNO₂'], ['2 HNO₂ y 8 NO₂⁻', '→ tampón', '→ pH 3,95'], dl=(8, 20))


def L63_4():
    return _esc_punto(4, 'Apartado c · V = 100 mL (10 mmol de OH⁻): equivalencia', AZ, _f63, 120, 20, 100, 'c) 8,02',
                      [('NO₂⁻', C_NO2)] * 4 + [('Na⁺', C_NA)] * 2 + [('NO₂⁻', C_NO2), ('HNO₂', C_HNO2), ('OH⁻', C_OH)],
                      ['10 OH⁻ quitan el H', 'a TODOS los HNO₂'], ['Solo NO₂⁻:', 'base débil (Kb)', '→ pH 8,02'], dl=(8, 20))


def L63_5():
    return _esc_punto(5, 'Apartado d · V = 105 mL: me paso, sobra NaOH', RO, _f63, 120, 20, 105, 'd) 11,39',
                      [('NO₂⁻', C_NO2), ('OH⁻', C_OH), ('NO₂⁻', C_NO2), ('NO₂⁻', C_NO2), ('Na⁺', C_NA), ('NO₂⁻', C_NO2), ('Na⁺', C_NA), ('Na⁺', C_NA)],
                      ['10 OH⁻ se gastan;', 'sobran 0,5 mmol'], ['Manda el fuerte:', '0,5/205 = 2,44·10⁻³ M', '→ pH 11,39'], dl=(-60, -12))


for _k, _f in enumerate((L63_1, L63_2, L63_3, L63_4, L63_5), 1):
    D[f'P10-63_L{_k}'] = _f
PR, PRH = 'CH₃CH₂COO⁻', 'CH₃CH₂COOH'
C_PR, C_PRH = VE, NA
_f64 = lambda V: ph_exacto(50 / (100 + V), 0.931 * V / (100 + V), [(50 / (100 + V), [4.86], 0)])


def L64_1():
    return _montaje(1, 'Paso 0 · El montaje: HCl en la bureta, el propionato sódico en el matraz', RO,
                    'HCl 0,9310 M', RO, '100 mL de CH₃CH₂COONa 0,500 M = 50 mmol', VE,
                    ['Cada H₃O⁺ del HCl le DA su H', 'a un CH₃CH₂COO⁻ (→, del todo).', 'Ahora el pH BAJA.'],
                    ['50 mmol ÷ 0,9310 M = 53,7 mL:', 'ahí se acaba el CH₃CH₂COO⁻', '(equivalencia).'])


def L64_2():
    return _esc_punto(2, 'Apartado a · V = 0: el propionato solo', VE, _f64, 70, 10, 0, 'a) 9,28',
                      [(PR, C_PR), (PR, C_PR), (PR, C_PR), ('Na⁺', C_NA), (PRH, C_PRH), ('OH⁻', C_OH), (PR, C_PR)],
                      ['Base débil sola:', 'unos poquísimos cogen', 'un H del agua (⇌, Kb)'], ['[OH⁻] = 1,9·10⁻⁵', '→ pOH 4,72', '→ pH 9,28'], dl=(8, 10))


def L64_3():
    return _esc_punto(3, 'Apartado b · V = 25 mL (23,3 mmol de H₃O⁺)', NA, _f64, 70, 10, 25, 'b) 4,92',
                      [(PR, C_PR), (PRH, C_PRH), (PR, C_PR), (PRH, C_PRH), ('Na⁺', C_NA), ('Cl⁻', C_CL), (PRH, C_PRH)],
                      ['23,3 H₃O⁺ dan su H', 'a 23,3 de los 50'], ['26,7 base y 23,3 ácido', '→ tampón (casi 1:1)', '→ pH 4,92'], dl=(8, -12))


def L64_4():
    return _esc_punto(4, 'Apartado c · V = 53,7 mL: equivalencia', RO, _f64, 70, 10, 53.71, 'c) 2,67',
                      [(PRH, C_PRH), (PRH, C_PRH), (PRH, C_PRH), ('Cl⁻', C_CL), (PR, C_PR), ('H₃O⁺', C_H3O), ('Na⁺', C_NA)],
                      ['50 H₃O⁺ dan su H', 'a TODOS los CH₃CH₂COO⁻'], ['Solo CH₃CH₂COOH:', 'ácido débil (Ka)', '→ pH 2,67'], dl=(-62, -6))


def L64_5():
    return _esc_punto(5, 'Apartado d · V = 60 mL: me paso, sobra HCl', RO, _f64, 70, 10, 60, 'd) 1,44',
                      [(PRH, C_PRH), ('H₃O⁺', C_H3O), (PRH, C_PRH), ('Cl⁻', C_CL), (PRH, C_PRH), ('Cl⁻', C_CL), ('Na⁺', C_NA)],
                      ['50 H₃O⁺ se gastan;', 'sobran 5,86 mmol'], ['Manda el fuerte:', '5,86/160 = 0,0366 M', '→ pH 1,44'], dl=(-58, -12))


for _k, _f in enumerate((L64_1, L64_2, L64_3, L64_4, L64_5), 1):
    D[f'P10-64_L{_k}'] = _f
_f65 = lambda V: ph_exacto(0, 0.25 * V / (100 + V), [(10 / (100 + V), [5.9], 1)])


def L65_1():
    return _montaje(1, 'Paso 0 · El montaje: HCl en la bureta, el Tris en el matraz', RO,
                    'HCl 0,250 M', RO, '100 mL de (HOCH₂)₃CNH₂ 0,100 M = 10 mmol', AZ,
                    ['Cada H₃O⁺ del HCl le DA su H', 'al N del Tris (→, del todo).', 'El pH BAJA.'],
                    ['10 mmol ÷ 0,250 M = 40 mL:', 'ahí se acaba el Tris', '(equivalencia).', '20 mL = justo la mitad.'])


def L65_2():
    return _esc_punto(2, 'Apartado a · V = 0: el Tris solo', AZ, _f65, 50, 10, 0, 'a) 9,45',
                      [(TRIS, C_TRIS), (TRIS, C_TRIS), (TRIS, C_TRIS), (TRIS, C_TRIS), (TRISH, C_TRISH), ('OH⁻', C_OH), (TRIS, C_TRIS)],
                      ['Base débil sola:', 'unos poquísimos cogen', 'un H del agua (⇌, Kb)'], ['[OH⁻] = 2,8·10⁻⁵', '→ pOH 4,55', '→ pH 9,45'], dl=(8, 12))


def L65_3():
    return _esc_punto(3, 'Apartado b · V = 20 mL: justo la mitad', NA, _f65, 50, 10, 20, 'b) 5,90',
                      [(TRIS, C_TRIS), (TRISH, C_TRISH)] * 3 + [('Cl⁻', C_CL)],
                      ['5 H₃O⁺ dan su H', 'a 5 de los 10 Tris'], ['5 base y 5 ácido:', 'mitad y mitad', '→ pH = pKa = 5,90'], dl=(8, -12))


def L65_4():
    return _esc_punto(4, 'Apartado c · V = 40 mL: equivalencia', RO, _f65, 50, 10, 40, 'c) 3,52',
                      [(TRISH, C_TRISH), (TRISH, C_TRISH), (TRISH, C_TRISH), ('Cl⁻', C_CL), (TRIS, C_TRIS), ('H₃O⁺', C_H3O), ('Cl⁻', C_CL)],
                      ['10 H₃O⁺ dan su H', 'a TODOS los Tris'], ['Solo (HOCH₂)₃CNH₃⁺:', 'ácido débil (Ka)', '→ pH 3,52'], dl=(-62, -8))


for _k, _f in enumerate((L65_1, L65_2, L65_3, L65_4), 1):
    D[f'P10-65_L{_k}'] = _f
BRA, BRB = 'BrCH₂COOH', 'BrCH₂COO⁻'


def L01_1():
    return _esc_debil(1, 'Momento 1 · Echo el BrCH₂COOH al agua (0,0500 M)', RO, '2,14', '0,0500 M · pH 2,14',
                      (BRA, RO), True, (BRB, VE), ('H₃O⁺', C_H3O), [],
                      ['Ácido débil:', 'le da su H al agua', '(⇌, con la Ka)'], ['Se rompe el 14,6 %:', 'mucho para un débil', '→ 2.º grado'])


def L01_2():
    esp = [(BRA, RO)] * 3 + [('H₃O⁺', C_H3O), (BRB, VE)] + [(BRA, RO)] * 2
    return _esc_vaso(2, 'Momento 2 · El equilibrio: todo lo que hay disuelto', MO, '2,14', '0,0573 M disuelto en total', esp,
                     ['Quedan 0,0500 − x', 'de BrCH₂COOH,', 'x de BrCH₂COO⁻', 'y x de H₃O⁺'], ['Sumo las tres:', '0,0500 + x', '= 0,0573 M', '→ el hielo y la', 'membrana lo notan'])


for _k, _f in enumerate((L01_1, L01_2), 1):
    D[f'P10-1_L{_k}'] = _f


def L03_1():
    return _esc_debil(1, 'Momento 1 · Echo el HA al agua (0,100 M)', RO, '1,50', '0,100 M de HA',
                      ('HA', RO), True, ('A⁻', VE), ('H₃O⁺', C_H3O), [],
                      ['Ácido débil:', 'le da su H al agua', '(⇌): se rompe x'], ['No sé cuánto es x:', 'me lo va a decir', 'la presión osmótica'])


def L03_2():
    esp = [('HA', RO), ('A⁻', VE), ('HA', RO), ('H₃O⁺', C_H3O), ('A⁻', VE), ('HA', RO), ('H₃O⁺', C_H3O), ('HA', RO)]
    return _esc_vaso(2, 'Momento 2 · El equilibrio: la membrana nota 0,1316 M', MO, '1,50', 'Π = 3,22 atm → 0,1316 M', esp,
                     ['Quedan 0,100 − x', 'de HA, x de A⁻', 'y x de H₃O⁺'], ['Sumo las tres:', '0,100 + x = 0,1316', '→ x = 0,0316 M', '(se rompe el 32 %)'])


for _k, _f in enumerate((L03_1, L03_2), 1):
    D[f'P10-3_L{_k}'] = _f


def L04_1():
    return _esc_debil(1, 'Momento 1 · Echo el H₃PO₄ al agua (0,2000 M): la 1.ª ruptura', RO, '1,46', '0,2000 M · pH 1,46',
                      ('H₃PO₄', C_H3PO4), True, ('H₂PO₄⁻', C_H2PO4), ('H₃O⁺', C_H3O), [],
                      ['Suelta su 1.er H', '(⇌, Ka1 = 7,1·10⁻³)'], ['Se rompe el 17 %:', 'mucho → 2.º grado', 'x = 0,0343 M'])


def L04_2():
    return _fila4(2, 'Momento 2 · Lo que hay al final: casi todo es H₃PO₄ y H₂PO₄⁻', MO, FOSF4,
                  ('Ka1 = 7,1·10⁻³', 'Ka2 = 6,3·10⁻⁸', 'Ka3 = 4,2·10⁻¹³'),
                  (('0,166 M', 40), ('0,0343 M', 20), ('6,3·10⁻⁸ M', 3), ('7,7·10⁻¹⁹ M', 0)),
                  ['La 2.ª y la 3.ª ruptura casi no pasan (Ka muy pequeñas y el vaso ya está lleno de H₃O⁺):',
                   'el pH sale SOLO de la 1.ª; [HPO₄²⁻] = Ka2 y el PO₄³⁻ se despeja de la Ka3.'], marca=(30, 300))


for _k, _f in enumerate((L04_1, L04_2), 1):
    D[f'P10-4_L{_k}'] = _f


def L05a_1():
    esp = [('HSO₃⁻', C_HSO3)] * 3 + [('Na⁺', C_NA), ('HSO₃⁻', C_HSO3), ('Na⁺', C_NA)] + [('HSO₃⁻', C_HSO3)] * 2
    return _esc_vaso(1, 'Momento 1 · Disuelvo el NaHSO₃: solo HSO₃⁻ (y Na⁺)', MO, '…', '5,0 mmol de HSO₃⁻ en 100 mL', esp,
                     ['NaHSO₃ → Na⁺ + HSO₃⁻', '(sal: se parte entera)', 'El Na⁺ no hace nada'],
                     ['El HSO₃⁻ está en medio:', 'puede DAR su H (Ka2)', 'o COGER uno (Kb)', '→ anfótero'])


def L05a_2():
    esp = [('HSO₃⁻', C_HSO3), ('SO₃²⁻', C_SO3), ('HSO₃⁻', C_HSO3), ('HSO₃⁻', C_HSO3), ('H₂SO₃', C_H2SO3),
           ('HSO₃⁻', C_HSO3), ('Na⁺', C_NA), ('HSO₃⁻', C_HSO3)]
    return _esc_vaso(2, 'Momento 2 · El equilibrio: un poquito para cada lado', MO, '4,54', 'pH 4,54 · casi todo sigue HSO₃⁻', esp,
                     ['Unos dan su H → SO₃²⁻', 'otros cogen uno → H₂SO₃', '(lo mismo de cada)'],
                     ['Se compensan:', 'pH a mitad de camino', '(1,89 + 7,20)/2 = 4,54', '[SO₃²⁻] = 1,1·10⁻⁴ M'])


for _k, _f in enumerate((L05a_1, L05a_2), 1):
    D[f'P10-5a_L{_k}'] = _f


def L06_1():
    return _esc_debil(1, 'Momento 1 · Disuelvo el Na₂CO₃: el CO₃²⁻ le quita un H al agua', AZ, '12,54', '0,0943 M de CO₃²⁻',
                      ('CO₃²⁻', C_CO3), False, ('HCO₃⁻', C_HCO3), ('OH⁻', C_OH), [('Na⁺', C_NA), ('Na⁺', C_NA)],
                      ['Na₂CO₃ → 2 Na⁺ + CO₃²⁻', '(sal: se parte entera)', 'El CO₃²⁻ es una base'],
                      ['Kb1 = Kw/Ka2 = 0,0200:', '¡grande! → se rompe', 'el 37 % → 2.º grado'])


def L06_2():
    esp = [('CO₃²⁻', C_CO3), ('HCO₃⁻', C_HCO3), ('CO₃²⁻', C_CO3), ('OH⁻', C_OH), ('Na⁺', C_NA), ('CO₃²⁻', C_CO3),
           ('HCO₃⁻', C_HCO3), ('OH⁻', C_OH), ('Na⁺', C_NA)]
    return _esc_vaso(2, 'Momento 2 · El equilibrio: todas las especies', MO, '12,54', 'pH 12,54', esp,
                     ['CO₃²⁻ 0,0598 M', 'HCO₃⁻ = OH⁻ = 0,0345 M', 'Na⁺ 0,189 M'],
                     ['El HCO₃⁻ casi no coge', 'otro H: H₂CO₃ = Kb2', '= 3,16·10⁻⁸ M', 'H₃O⁺ = Kw/OH⁻'])


for _k, _f in enumerate((L06_1, L06_2), 1):
    D[f'P10-6_L{_k}'] = _f
MA2, MA1, MA0 = 'H₂C₃H₂O₄', 'HC₃H₂O₄⁻', 'C₃H₂O₄²⁻'
AD2, AD1, AD0 = 'H₂C₆H₈O₄', 'HC₆H₈O₄⁻', 'C₆H₈O₄²⁻'


def L07_1():
    return _esc_debil(1, 'Momento 1 · Echo el ácido malónico al agua (0,750 M): la 1.ª ruptura', RO, '1,47', '0,750 M · pH 1,47',
                      (MA2, RO), True, (MA1, NA), ('H₃O⁺', C_H3O), [],
                      ['Suelta su 1.er H', '(⇌, Ka1 = 1,58·10⁻³)'], ['Se rompe el 4,5 %', 'x = 0,0337 M', '→ pH 1,47'])


def L07_2():
    esp = [(MA2, RO), (MA2, RO), (MA2, RO), ('H₃O⁺', C_H3O), (MA1, NA), (MA2, RO), (MA0, VE)]
    return _esc_vaso(2, 'Momento 2 · La 2.ª ruptura casi no pasa: todas las especies', MO, '1,47', 'pH 1,47', esp,
                     ['H₂C₃H₂O₄ 0,716 M', 'HC₃H₂O₄⁻ = H₃O⁺', '= 0,0337 M'], ['C₃H₂O₄²⁻ = Ka2', '= 1,86·10⁻⁶ M', '(poquísimo)'])


def L08_1():
    return _esc_debil(1, 'Momento 1 · El ácido adípico en el agua (0,10 M): la 1.ª ruptura', RO, '2,7', '0,10 M · pH 2,7',
                      (AD2, RO), True, (AD1, NA), ('H₃O⁺', C_H3O), [],
                      ['Suelta su 1.er H', '(⇌, Ka1 = 3,9·10⁻⁵)'], ['Se rompe el 2 %:', 'quito la x', 'x = 2,0·10⁻³ M'])


def L08_2():
    esp = [(AD2, RO), (AD2, RO), (AD2, RO), ('H₃O⁺', C_H3O), (AD1, NA), (AD2, RO), ('OH⁻', C_OH), (AD0, VE)]
    return _esc_vaso(2, 'Momento 2 · Todas las especies (también el OH⁻ del agua)', MO, '2,7', 'pH 2,7', esp,
                     ['H₂C₆H₈O₄ 0,10 M', 'HC₆H₈O₄⁻ = H₃O⁺', '= 2,0·10⁻³ M'], ['C₆H₈O₄²⁻ = Ka2', '= 3,9·10⁻⁶ M', 'OH⁻ = Kw/H₃O⁺', '= 5,0·10⁻¹² M'])


for _k, _f in enumerate((L07_1, L07_2), 1):
    D[f'P10-7_L{_k}'] = _f
for _k, _f in enumerate((L08_1, L08_2), 1):
    D[f'P10-8_L{_k}'] = _f


def L09_1():
    return _esc_debil(1, 'Vaso 1 · Formiato potásico 0,250 M: el HCOO⁻ coge un H del agua', AZ, '8,57', '0,250 M de HCOO⁻ · pH 8,57',
                      ('HCOO⁻', VE), False, ('HCOOH', RO), ('OH⁻', C_OH), [('K⁺', C_NA), ('K⁺', C_NA)],
                      ['HCOOK → K⁺ + HCOO⁻', 'El HCOO⁻ solo puede', 'COGER un H → base'],
                      ['Kb = Kw/Ka = 5,5·10⁻¹¹', 'muy poquito OH⁻:', '3,7·10⁻⁶ M → pH 8,57'])


def L09_2():
    esp = [('HCO₃⁻', C_HCO3), ('CO₃²⁻', C_CO3), ('HCO₃⁻', C_HCO3), ('HCO₃⁻', C_HCO3), ('H₂CO₃', C_H2CO3),
           ('HCO₃⁻', C_HCO3), ('K⁺', C_NA), ('HCO₃⁻', C_HCO3)]
    return _esc_vaso(2, 'Vaso 2 · Bicarbonato potásico 0,250 M: el HCO₃⁻ es anfótero', NA, '8,35', '0,250 M de HCO₃⁻ · pH 8,35', esp,
                     ['KHCO₃ → K⁺ + HCO₃⁻', 'El HCO₃⁻ puede DAR', 'su H o COGER uno'],
                     ['Un poquito para', 'cada lado: se compensan', '(6,36 + 10,33)/2', '= 8,35'])


for _k, _f in enumerate((L09_1, L09_2), 1):
    D[f'P10-9_L{_k}'] = _f



D['P10-11'] = P([('Grupo 1: A + B + agua', [('H₂PO₄⁻', 4, 'r'), ('HPO₄²⁻', 5, 'r'), ('Na⁺', 10, 'e')], ['55 + 70 mmol en 500 mL', 'pH 7,30 · Π 15,7 atm']),
                 ('Grupo 2: B + HCl', [('HPO₄²⁻', 9, 'r'), ('H₃O⁺', 4, 'x'), ('Cl⁻', 4, 'e'), ('Na⁺', 9, 'e')], ['125 mmol HPO₄²⁻', '+ 55 mmol HCl']),
                 ('Mismo tampón… + NaCl', [('H₂PO₄⁻', 4, 'p'), ('HPO₄²⁻', 5, 'r'), ('Na⁺', 9, 'e'), ('Cl⁻', 4, 'e')], ['mismo pH y misma c', 'pero Π = 21,1 atm (prof. 21,0)'])],
                titulo='P10-11 · El mismo tampón por dos caminos: ¿la misma presión osmótica?',
                etiquetas=['otro|camino', 'HPO₄²⁻ + H₃O⁺ →|H₂PO₄⁻ + H₂O'],
                caja_final=['357 mL de B + 27,7 mL de HCl 2,0 M, hasta 500 mL',
                            'Π distinta: el camino 2 deja además el NaCl que se forma (más especies disueltas)'])

D['P10-12'] = P([('(CH₃CH₂)₃N 0,230 M', [('(CH₃CH₂)₃N', 8, 'r')], ['base débil', 'pH 12,06']),
                 ('(CH₃CH₂)₃NH⁺Cl⁻ 0,360 M', [('(CH₃CH₂)₃NH⁺', 8, 'r'), ('Cl⁻', 8, 'e')], ['ácido débil', 'pH 5,61']),
                 ('Mezcla 500 mL, pH 10', [('(CH₃CH₂)₃N', 2, 'r'), ('(CH₃CH₂)₃NH⁺', 10, 'r'), ('Cl⁻', 10, 'e')], ['103 mL (CH₃CH₂)₃N', '+ 397 mL (CH₃CH₂)₃NH⁺'])],
                titulo='P10-12 · Trietilamina y su sal: qué volúmenes mezclar para pH 10',
                etiquetas=['', 'mezclo'],
                caja_final=['pKa((CH₃CH₂)₃NH⁺) = 14 − 3,22 = 10,78 → a pH 10: (CH₃CH₂)₃N/(CH₃CH₂)₃NH⁺ = 10^(10 − 10,78) = 0,166',
                            '0,230·V₁ / (0,360·V₂) = 0,166 con V₁ + V₂ = 500 mL'])

D['P10-13'] = P([('Succínico 0,500 M', [('H₂C₄H₄O₄', 8, 'r')], ['ácido débil', 'pH 2,3']),
                 ('NaHC₄H₄O₄ 0,300 M', [('HC₄H₄O₄⁻', 8, 'r'), ('Na⁺', 8, 'e')], ['anfótero', 'pH 4,9']),
                 ('300 + 500 mL', [('H₂C₄H₄O₄', 6, 'r'), ('HC₄H₄O₄⁻', 6, 'r'), ('Na⁺', 6, 'e')], ['150 mmol + 150 mmol', 'mitad y mitad'])],
                titulo='P10-13 · Ácido succínico y su sal ácida',
                etiquetas=['', 'mezclo'],
                caja_final=['pH mezcla = pKa1 + log (150 / 150) = pKa1 = 4,2'])

D['P10-14'] = P([('KH₂PO₄ 0,250 M', [('H₂PO₄⁻', 6, 'r'), ('K⁺', 6, 'e')], ['¿V₁?']),
                 ('K₂HPO₄ 0,320 M', [('HPO₄²⁻', 4, 'r'), ('K⁺', 8, 'e')], ['¿V₂?']),
                 ('1,000 L a pH 7', [('H₂PO₄⁻', 6, 'r'), ('HPO₄²⁻', 4, 'r'), ('K⁺', 10, 'e')], ['HPO₄²⁻/H₂PO₄⁻ = 0,63'])],
                titulo='P10-14 · Fosfato para pH 7: el par H₂PO₄⁻/HPO₄²⁻ (pKa2 = 7,20)',
                etiquetas=['', 'mezclo'],
                caja_final=['0,320·V₂ / (0,250·V₁) = 10^(7 − 7,20) = 0,630 y V₁ + V₂ = 1,000 L',
                            'V₁ = 0,670 L de KH₂PO₄ · V₂ = 0,330 L de K₂HPO₄'])

D['P10-15'] = P([('Mezcla 60 + 40 mL', [('CH₃COOH', 4, 'r'), ('CH₃COO⁻', 10, 'r'), ('Na⁺', 10, 'e')], ['9,0 mmol CH₃COOH', '24,4 mmol CH₃COO⁻ · pH 5,19']),
                 ('Echo HCl', [('CH₃COOH', 4, 'r'), ('CH₃COO⁻', 10, 'r'), ('Na⁺', 10, 'e'), ('H₃O⁺', 2, 'x'), ('Cl⁻', 2, 'e')], ['y mmol de H₃O⁺']),
                 ('pH 5,0', [('CH₃COOH', 5, 'p'), ('CH₃COO⁻', 9, 'r'), ('Na⁺', 10, 'e'), ('Cl⁻', 2, 'e')], ['(24,4 − y) / (9,0 + y)', '= 10^0,24'])],
                titulo='P10-15 · Acético + acetato, y después un poco de HCl para bajar a pH 5',
                etiquetas=['HCl 1,000 M', 'CH₃COO⁻ + H₃O⁺ →|CH₃COOH + H₂O'],
                caja_final=['y = 3,19 mmol → 3,20 mL de HCl 1,000 M'])

D['P10-16'] = P([('30 mL fórmico 0,052 M', [('HCOOH', 5, 'r')], ['1,56 mmol']),
                 ('+ 30 mL formiato', [('HCOOH', 5, 'r'), ('HCOO⁻', 6, 'r'), ('Na⁺', 6, 'e')], ['1,80 mmol', 'pH 3,80 · Π 2,1 atm']),
                 ('+ NaOH → pH 4,00', [('HCOOH', 3, 'r'), ('HCOO⁻', 8, 'p'), ('Na⁺', 8, 'e')], ['(1,80 + y)/(1,56 − y)', '= 10^0,26'])],
                titulo='P10-16 · Tampón fórmico/formiato: pH, Π y cuánta NaOH para subir a pH 4',
                etiquetas=['mezclo', 'HCOOH + OH⁻ →|HCOO⁻ + H₂O'],
                caja_final=['y = 0,368 mmol → 3,7 mL de NaOH 0,10 M'])

D['P10-17'] = P([('25,0 mL KH₂PO₄', [('H₂PO₄⁻', 6, 'r'), ('K⁺', 6, 'e')], ['8,00 mmol']),
                 ('35,0 mL K₂HPO₄', [('HPO₄²⁻', 7, 'r'), ('K⁺', 14, 'e')], ['10,19 mmol']),
                 ('Juntos (60 mL)', [('H₂PO₄⁻', 4, 'r'), ('HPO₄²⁻', 5, 'r'), ('K⁺', 14, 'e')], ['pH 7,31', 'K⁺ 0,473 M'])],
                titulo='P10-17 · Tampón fosfato: pH, TODAS las especies y Π a 37 °C',
                etiquetas=['', 'mezclo'],
                caja_final=['pH = 7,21 + log (10,19 / 8,00) = 7,31 · las especies raras con Ka1 y Ka3',
                            'Π = (K⁺ + H₂PO₄⁻ + HPO₄²⁻) · R · T = 0,776 · 0,08206 · 310,15 = 19,7 atm'])

D['P10-18'] = P([('Fórmico 0,052 M', [('HCOOH', 8, 'r')], ['pH 2,51']),
                 ('Formiato 0,060 M', [('HCOO⁻', 8, 'r'), ('Na⁺', 8, 'e')], ['pH 8,26']),
                 ('30 + 20 mL', [('HCOOH', 8, 'r'), ('HCOO⁻', 6, 'r'), ('Na⁺', 6, 'e')], ['1,56 + 1,20 mmol', 'pH 3,63 → NaOH'])],
                titulo='P10-18 · Fórmico y formiato: cada uno, la mezcla, y cuánto añadir para pH 4',
                etiquetas=['', 'mezclo'],
                caja_final=['pH 3,63 < 4 → hay que SUBIRLO: NaOH (no HCl)',
                            '(1,20 + y)/(1,56 − y) = 10^0,26 → y = 0,581 mmol → 5,8 mL de NaOH 0,10 M'])

D['P10-19'] = P([('KH₂PO₄ (250 mL)', [('H₂PO₄⁻', 8, 'r'), ('K⁺', 8, 'e')], ['0,441 M · anfótero', 'pH 4,67']),
                 ('H₃PO₄ (250 mL)', [('H₃PO₄', 6, 'r')], ['0,326 M', 'pH 1,34']),
                 ('Mezcla (500 mL)', [('H₃PO₄', 6, 'r'), ('H₂PO₄⁻', 8, 'r'), ('K⁺', 8, 'e')], ['0,163 + 0,220 M', 'pH 2,25 · Π 14,8 atm'])],
                titulo='P10-19 · Fosfórico y dihidrogenofosfato: cada uno y la mezcla',
                etiquetas=['', 'mezclo'],
                caja_final=['El par ahora es H₃PO₄/H₂PO₄⁻ → pKa1: pH = 2,12 + log (0,220/0,163) = 2,25'])

D['P10-20'] = P([('Tampón', [('H₂PO₄⁻', 4, 'r'), ('HPO₄²⁻', 6, 'r'), ('Na⁺', 16, 'e')], ['0,10 M + 0,15 M']),
                 ('pH con Ka2', [('H₂PO₄⁻', 4, 'r'), ('HPO₄²⁻', 6, 'r'), ('Na⁺', 16, 'e')], ['pH 7,4']),
                 ('Las especies raras', [('H₃PO₄', 1, 'n'), ('PO₄³⁻', 1, 'n')], ['con Ka1 y Ka3', '≈ 10⁻⁷ y 10⁻⁶ M'])],
                titulo='P10-20 · Tampón NaH₂PO₄/Na₂HPO₄: pH y todas las especies',
                etiquetas=['H-H', 'meto el H₃O⁺|en Ka1 y Ka3'],
                caja_final=['pH = 7,21 + log (0,15/0,10) = 7,38 ≈ 7,4 · [Na⁺] = 0,10 + 2·0,15 = 0,40 M'])

D['P10-21'] = P([('Tampón', [('HPO₄²⁻', 6, 'r'), ('PO₄³⁻', 4, 'r'), ('Na⁺', 16, 'e')], ['0,15 M + 0,10 M']),
                 ('pH con Ka3', [('HPO₄²⁻', 6, 'r'), ('PO₄³⁻', 4, 'r'), ('Na⁺', 16, 'e')], ['pH 12,20']),
                 ('Hacia atrás', [('H₂PO₄⁻', 1, 'n'), ('H₃PO₄', 1, 'n')], ['con Ka2 y luego Ka1'])],
                titulo='P10-21 · Tampón Na₂HPO₄/Na₃PO₄: el par del tercer H',
                etiquetas=['H-H', 'meto el H₃O⁺|en Ka2 y Ka1'],
                caja_final=['pH = 12,38 + log (0,10/0,15) = 12,20 · [H₂PO₄⁻] = 1,5·10⁻⁶ M · [H₃PO₄] = 1,3·10⁻¹⁶ M'])

D['P10-22'] = P([('Elijo el par', [('CH₃COOH', 4, 'r'), ('CH₃COO⁻', 4, 'r')], ['pKa 4,74: el más cerca de 5']),
                 ('Mezclo para pH 5', [('CH₃COOH', 4, 'r'), ('CH₃COO⁻', 7, 'r'), ('Na⁺', 7, 'e')], ['177 mL CH₃COOH', '323 mL CH₃COONa']),
                 ('Echo NaOH hasta 10 : 1', [('CH₃COOH', 1, 'r'), ('CH₃COO⁻', 10, 'p'), ('Na⁺', 10, 'e')], ['deja de regular', 'pH = pKa + 1'])],
                titulo='P10-22 · Elegir el par para pH 5,00 y cuánto NaOH aguanta',
                etiquetas=['', 'CH₃COOH + OH⁻ →|CH₃COO⁻ + H₂O'],
                caja_final=['Deja de ser eficaz cuando base/ácido = 10 → 19,8 mmol de NaOH = 792 mg'])


# ================================================================ PROBLEMAS · TIPO C
def pc(num, titulo, f1, f2, f3, et2, caja_final, et1=''):
    D[num] = P([f1, f2, f3], titulo=f'{num} · {titulo}', etiquetas=[et1, et2], caja_final=caja_final)


pc('P10-23', 'KH₂PO₄ + KOH sólido para pH 7,00, y su Π a 37 °C',
   ('KH₂PO₄ 0,800 M', [('H₂PO₄⁻', 8, 'r'), ('K⁺', 8, 'e')], ['400 mmol en 500 mL']),
   ('Echo KOH (y mmol)', [('H₂PO₄⁻', 8, 'r'), ('K⁺', 11, 'e'), ('OH⁻', 3, 'x')], ['el OH⁻ quita el 2.º H']),
   ('Tampón pH 7,00', [('H₂PO₄⁻', 5, 'r'), ('HPO₄²⁻', 3, 'p'), ('K⁺', 11, 'e')], ['245 + 155 mmol']),
   'H₂PO₄⁻ + OH⁻ →|HPO₄²⁻ + H₂O',
   ['y/(400 − y) = 10^(7,00 − 7,20) → y = 155 mmol = 8,68 g de KOH',
    'Π = (K⁺ 555 + H₂PO₄⁻ 245 + HPO₄²⁻ 155) mmol / 500 mL · R · 310 K = 48,6 atm'], 'KOH sólido')

pc('P10-24', 'Tris ((HOCH₂)₃CNH₂) + HCl para pH 8,00',
   ('(HOCH₂)₃CNH₂ 0,80 M', [('(HOCH₂)₃CNH₂', 8, 'r')], ['80 mmol · base débil', 'pH 10,98']),
   ('Echo HCl 1,5 M', [('(HOCH₂)₃CNH₂', 8, 'r'), ('H₃O⁺', 4, 'x'), ('Cl⁻', 4, 'e')], ['y mmol de H₃O⁺']),
   ('Tampón pH 8,00', [('(HOCH₂)₃CNH₂', 4, 'r'), ('(HOCH₂)₃CNH₃⁺', 4, 'p'), ('Cl⁻', 4, 'e')], ['mitad y mitad, casi']),
   '(HOCH₂)₃CNH₂ + H₃O⁺ →|(HOCH₂)₃CNH₃⁺ + H₂O',
   ['pKa((HOCH₂)₃CNH₃⁺) = 14 − 5,94 = 8,06 → (80 − y)/y = 10^(8,00 − 8,06)',
    'y = 42,8 mmol → 28,5 mL de HCl 1,5 M'])

pc('P10-25', 'K₂HPO₄ + HCl: pH antes y después, y Π',
   ('K₂HPO₄ 0,500 M', [('HPO₄²⁻', 8, 'r'), ('K⁺', 10, 'e')], ['50 mmol · anfótero', 'pH 9,79']),
   ('+ 18 mmol HCl', [('HPO₄²⁻', 8, 'r'), ('K⁺', 10, 'e'), ('H₃O⁺', 3, 'x'), ('Cl⁻', 3, 'e')], ['20,0 mL · 0,90 M']),
   ('Tampón', [('HPO₄²⁻', 5, 'r'), ('H₂PO₄⁻', 3, 'p'), ('K⁺', 10, 'e'), ('Cl⁻', 3, 'e')], ['32 + 18 mmol', 'pH 7,45']),
   'HPO₄²⁻ + H₃O⁺ →|H₂PO₄⁻ + H₂O',
   ['pH = 7,20 + log(32/18) = 7,45',
    'Π = (K⁺ 100 + Cl⁻ 18 + HPO₄²⁻ 32 + H₂PO₄⁻ 18) mmol / 120 mL · R · T = 34 atm'])

pc('P10-26', 'Trietilamina + HCl: pH 11,0 con 0,050 M de tampón, y su Π',
   ('(CH₃CH₂)₃N 0,200 M', [('(CH₃CH₂)₃N', 8, 'r')], ['¿cuántos mL?', 'todo el tampón sale de aquí']),
   ('+ HCl 2,0 M', [('(CH₃CH₂)₃N', 8, 'r'), ('H₃O⁺', 3, 'x'), ('Cl⁻', 3, 'e')], ['¿cuántos mL?']),
   ('500 mL, pH 11,0', [('(CH₃CH₂)₃N', 5, 'r'), ('(CH₃CH₂)₃NH⁺', 3, 'p'), ('Cl⁻', 3, 'e')], ['25 mmol en total', '16 + 9 mmol']),
   '(CH₃CH₂)₃N + H₃O⁺ →|(CH₃CH₂)₃NH⁺ + H₂O',
   ['25 mmol → 125 mL de (CH₃CH₂)₃N · (CH₃CH₂)₃N/(CH₃CH₂)₃NH⁺ = 10^(11,0 − 10,75) = 1,78 → 9,0 mmol HCl = 4,5 mL',
    'Π = (16 + 9 + 9) mmol / 500 mL · R · T = 1,7 atm'])

pc('P10-27', 'NaHCO₃ a pH 6,70 y agua hasta la Π del suero (NaCl 1 %)',
   ('NaHCO₃ 0,450 M', [('HCO₃⁻', 8, 'r'), ('Na⁺', 8, 'e')], ['45 mmol · anfótero', 'pH 8,3: hay que BAJAR']),
   ('+ HCl 0,500 M', [('HCO₃⁻', 8, 'r'), ('Na⁺', 8, 'e'), ('H₃O⁺', 3, 'x'), ('Cl⁻', 3, 'e')], ['y mmol']),
   ('Tampón + agua', [('HCO₃⁻', 5, 'r'), ('H₂CO₃', 3, 'p'), ('Na⁺', 8, 'e'), ('Cl⁻', 3, 'e')], ['pH 6,70', 'Π = la del NaCl 1 %']),
   'HCO₃⁻ + H₃O⁺ →|H₂CO₃ + H₂O',
   ['(45 − y)/y = 10^(6,70 − 6,35) → y = 13,9 mmol = 27,8 mL de HCl',
    '104 mmol de especies / 0,342 M = 304 mL → agua ≈ 304 − 100 − 28 ≈ 176 mL (≈ 180)'])

pc('P10-28', 'Ácido cítrico + NaOH hasta pH 5,00, y su Π',
   ('Cítrico 0,100 M', [('H₃C₆H₅O₇', 8, 'r')], ['50 mmol', 'pKa 3,15 · 4,77 · 6,39']),
   ('+ NaOH 2,0 M', [('H₃C₆H₅O₇', 8, 'r'), ('OH⁻', 10, 'x'), ('Na⁺', 10, 'e')], ['1.º: todo a H₂C₆H₅O₇⁻', '2.º: parte a HC₆H₅O₇²⁻']),
   ('pH 5,00', [('H₂C₆H₅O₇⁻', 3, 'r'), ('HC₆H₅O₇²⁻', 5, 'p'), ('Na⁺', 10, 'e')], ['par del 2.º H (pKa2)']),
   'quita H⁺|de uno en uno',
   ['50 mmol (1.er H) + 31,5 mmol (2.º H, cociente 10^0,23) = 81,5 mmol → 40,7 mL de NaOH',
    'Π = (Na⁺ 0,151 + H₂C₆H₅O₇⁻ 0,034 + HC₆H₅O₇²⁻ 0,058) M · R · T = 5,9 atm'])

pc('P10-29', 'NaH₂PO₄ + Na₂HPO₄ llevado a pH 7,0 con HCl 6 M, y su Π',
   ('La mezcla', [('H₂PO₄⁻', 4, 'r'), ('HPO₄²⁻', 6, 'r'), ('Na⁺', 12, 'e')], ['30 + 42 mmol', 'pH 7,36: hay que BAJAR']),
   ('+ HCl 6 M', [('H₂PO₄⁻', 4, 'r'), ('HPO₄²⁻', 6, 'r'), ('Na⁺', 12, 'e'), ('H₃O⁺', 2, 'x'), ('Cl⁻', 2, 'e')], ['y mmol']),
   ('pH 7,0', [('H₂PO₄⁻', 6, 'p'), ('HPO₄²⁻', 4, 'r'), ('Na⁺', 12, 'e'), ('Cl⁻', 2, 'e')], ['44,5 + 27,5 mmol']),
   'HPO₄²⁻ + H₃O⁺ →|H₂PO₄⁻ + H₂O',
   ['(42 − y)/(30 + y) = 10^(7,0 − 7,21) → y = 14,5 mmol = 2,4 mL de HCl 6 M',
    'Π = (Na⁺ 114 + Cl⁻ 14,5 + fosfatos 72) mmol / 402,4 mL · R · T = 12,2 atm'])

pc('P10-30', 'Na₂HPO₄ + HCl hasta pH 3,00 (¡el par del 1.er H!)',
   ('Na₂HPO₄ 0,300 M', [('HPO₄²⁻', 8, 'r'), ('Na⁺', 10, 'e')], ['75 mmol · pH 9,79']),
   ('1.º: 75 mmol HCl', [('H₂PO₄⁻', 8, 'p'), ('Na⁺', 10, 'e'), ('Cl⁻', 8, 'e')], ['todo a H₂PO₄⁻', 'pH ≈ 4,7: aún no basta']),
   ('2.º: + z mmol', [('H₂PO₄⁻', 7, 'r'), ('H₃PO₄', 1, 'p'), ('Na⁺', 10, 'e'), ('Cl⁻', 9, 'e')], ['tampón pKa1', 'pH 3,00']),
   'H₂PO₄⁻ + H₃O⁺ →|H₃PO₄ + H₂O',
   ['H₂PO₄⁻/H₃PO₄ = 10^(3,00 − 2,15) = 7,08 → z = 75/8,08 = 9,3 mmol',
    'HCl total = 75 + 9,3 = 84,3 mmol → 42,1 mL de HCl 2,0 M'], 'HPO₄²⁻ + H₃O⁺ →|H₂PO₄⁻')

pc('P10-31', 'Ácido cítrico: pH inicial y NaOH para pH 5,0',
   ('Cítrico 0,1250 M', [('H₃C₆H₅O₇', 8, 'r')], ['31,25 mmol', 'pH 2,02']),
   ('+ NaOH 1,50 M', [('H₃C₆H₅O₇', 8, 'r'), ('OH⁻', 10, 'x'), ('Na⁺', 10, 'e')], ['quita H⁺ de uno en uno']),
   ('pH 5,0', [('H₂C₆H₅O₇⁻', 3, 'r'), ('HC₆H₅O₇²⁻', 5, 'p'), ('Na⁺', 10, 'e')], ['par del 2.º H']),
   '',
   ['31,25 (1.er H) + 19,7 (2.º H) = 50,9 mmol → 34,0 mL de NaOH 1,50 M',
    '⚠️ el profesor da 36,80 mL: con estos Ka no me sale (ver la resolución)'])

pc('P10-32', '(HOCH₂)₃CNH₂ + HCl y dilución hasta la Π del NaCl 0,1 %',
   ('(HOCH₂)₃CNH₂ 0,100 M', [('(HOCH₂)₃CNH₂', 10, 'r')], ['25,0 mmol en 250 mL']),
   ('+ 2,0 mmol HCl', [('(HOCH₂)₃CNH₂', 9, 'r'), ('(HOCH₂)₃CNH₃⁺', 1, 'p'), ('Cl⁻', 1, 'e')], ['23 + 2 mmol', 'pH 7,00']),
   ('Diluyo', [('(HOCH₂)₃CNH₂', 4, 'r'), ('(HOCH₂)₃CNH₃⁺', 1, 'p'), ('Cl⁻', 1, 'e')], ['×3,14', 'el pH NO cambia']),
   'agua',
   ['especies: 27 mmol / 251 mL = 0,1076 M · NaCl 0,1 %: [Na⁺] + [Cl⁻] = 0,0342 M',
    'hay que diluir 0,1076/0,0342 = 3,14 veces · pH = 5,94 + log (23/2) = 7,00'], '(HOCH₂)₃CNH₂ + H₃O⁺ →|(HOCH₂)₃CNH₃⁺')

pc('P10-33', 'Carbonato + bicarbonato llevado a pH 9,50 con H₂SO₄',
   ('Mezcla (500 mL)', [('CO₃²⁻', 4, 'r'), ('HCO₃⁻', 6, 'r'), ('Na⁺', 14, 'e')], ['25 + 37,5 mmol', 'pH 10,15: hay que BAJAR']),
   ('+ H₂SO₄', [('CO₃²⁻', 4, 'r'), ('HCO₃⁻', 6, 'r'), ('Na⁺', 14, 'e'), ('H₃O⁺', 3, 'x'), ('SO₄²⁻', 1, 'e')], ['¡cada H₂SO₄ da 2 H⁺!']),
   ('pH 9,50', [('CO₃²⁻', 1, 'r'), ('HCO₃⁻', 9, 'p'), ('Na⁺', 14, 'e'), ('SO₄²⁻', 1, 'e')], ['8,1 + 54,4 mmol']),
   'CO₃²⁻ + H₃O⁺ →|HCO₃⁻ + H₂O',
   ['(25 − y)/(37,5 + y) = 10^(9,50 − 10,33) → y = 16,9 mmol de H⁺',
    '= 8,47 mmol de H₂SO₄ → 8,5 mL de H₂SO₄ 1,00 M'])

pc('P10-34', 'Trietilamina + HCl: pH, Π, y más HCl para pH 10',
   ('(CH₃CH₂)₃N 0,200 M (100 mL)', [('(CH₃CH₂)₃N', 10, 'r')], ['20 mmol']),
   ('+ HCl 0,160 M (100 mL)', [('(CH₃CH₂)₃N', 10, 'r'), ('H₃O⁺', 8, 'x'), ('Cl⁻', 8, 'e')], ['16 mmol']),
   ('Tampón', [('(CH₃CH₂)₃N', 2, 'r'), ('(CH₃CH₂)₃NH⁺', 8, 'p'), ('Cl⁻', 8, 'e')], ['4 + 16 mmol', 'pH 10,11']),
   '(CH₃CH₂)₃N + H₃O⁺ →|(CH₃CH₂)₃NH⁺ + H₂O',
   ['pKa = 14 − 3,28 = 10,72 → pH = 10,72 + log(4/16) = 10,11 · Π = 36 mmol / 200 mL · R · T = 4,40 atm',
    'para pH 10,00: (4 − y)/(16 + y) = 10^(−0,72) → y = 0,80 mmol = 0,80 mL de HCl 1,0 M'])

pc('P10-35', 'Na₂HPO₄ hasta pH 7,00: ¿HCl o NaOH?',
   ('Na₂HPO₄ 0,200 M', [('HPO₄²⁻', 8, 'r'), ('Na⁺', 10, 'e')], ['20,0 mmol', 'pH 9,79: hay que BAJAR']),
   ('+ HCl 1 M', [('HPO₄²⁻', 8, 'r'), ('Na⁺', 10, 'e'), ('H₃O⁺', 5, 'x'), ('Cl⁻', 5, 'e')], ['y mmol']),
   ('pH 7,00', [('HPO₄²⁻', 3, 'r'), ('H₂PO₄⁻', 5, 'p'), ('Na⁺', 10, 'e'), ('Cl⁻', 5, 'e')], ['7,7 + 12,3 mmol']),
   'HPO₄²⁻ + H₃O⁺ →|H₂PO₄⁻ + H₂O',
   ['(20,0 − y)/y = 10^(7,00 − 7,20) = 0,631 → y = 12,3 mmol → 12,3 mL de HCl 1 M'])

pc('P10-36', '(NH₄)₂SO₄ + NH₃: pH, y HCl 12 M para bajar a pH 9',
   ('La disolución', [('NH₃', 8, 'r'), ('NH₄⁺', 5, 'r'), ('SO₄²⁻', 3, 'e')], ['98,6 mmol NH₃', '61,3 mmol NH₄⁺ (¡2 por sal!)']),
   ('+ HCl 12 M', [('NH₃', 8, 'r'), ('NH₄⁺', 5, 'r'), ('SO₄²⁻', 3, 'e'), ('H₃O⁺', 3, 'x')], ['y mmol']),
   ('pH 9,00', [('NH₃', 5, 'r'), ('NH₄⁺', 8, 'p'), ('SO₄²⁻', 3, 'e'), ('Cl⁻', 3, 'e')], ['56,7 + 103,2 mmol']),
   'NH₃ + H₃O⁺ →|NH₄⁺ + H₂O',
   ['a) pH = 9,26 + log (98,6/61,3) = 9,47 · b) (98,6 − y)/(61,3 + y) = 10^(−0,26)',
    'y = 41,9 mmol → 3,49 mL de HCl 12 M'])

pc('P10-37', 'NaH₂PO₄ hasta pH 8,0: ¿NaOH o HCl?',
   ('NaH₂PO₄ 0,250 M', [('H₂PO₄⁻', 8, 'r'), ('Na⁺', 8, 'e')], ['125 mmol', 'pH 4,7: hay que SUBIR']),
   ('+ NaOH 1,00 M', [('H₂PO₄⁻', 8, 'r'), ('Na⁺', 14, 'e'), ('OH⁻', 6, 'x')], ['y mmol']),
   ('pH 8,0', [('H₂PO₄⁻', 1, 'r'), ('HPO₄²⁻', 7, 'p'), ('Na⁺', 14, 'e')], ['17 + 108 mmol']),
   'H₂PO₄⁻ + OH⁻ →|HPO₄²⁻ + H₂O',
   ['y/(125 − y) = 10^(8,0 − 7,21) = 6,2 → y = 108 mmol → 108 mL de NaOH 1,00 M'])

pc('P10-38', 'Trimetilamina + HCl: volúmenes para 1 L de pH 10,5 y su Π',
   ('(CH₃)₃N 0,50 M (V₁)', [('(CH₃)₃N', 10, 'r')], ['0,50·V₁ mmol']),
   ('+ HCl 1,0 M (V₂)', [('(CH₃)₃N', 10, 'r'), ('H₃O⁺', 2, 'x'), ('Cl⁻', 2, 'e')], ['V₂ mmol']),
   ('1 L, pH 10,5', [('(CH₃)₃N', 8, 'r'), ('(CH₃)₃NH⁺', 2, 'p'), ('Cl⁻', 2, 'e')], ['385 + 77 mmol']),
   '(CH₃)₃N + H₃O⁺ →|(CH₃)₃NH⁺ + H₂O',
   ['pKa = 14 − 4,2 = 9,8 → (0,50 V₁ − V₂)/V₂ = 10^0,7 = 5,01 y V₁ + V₂ = 1000 mL',
    'V₁ = 923 mL · V₂ = 77 mL · Π = (385 + 77 + 77) mmol/L · R · T = 13,2 atm'])

pc('P10-39', 'Na₂CO₃ + NaHCO₃ llevado a pH 9,50',
   ('La mezcla (500 mL)', [('CO₃²⁻', 4, 'r'), ('HCO₃⁻', 6, 'r'), ('Na⁺', 14, 'e')], ['141,5 + 214,3 mmol', 'pH 10,15: BAJAR']),
   ('+ HCl 10 M', [('CO₃²⁻', 4, 'r'), ('HCO₃⁻', 6, 'r'), ('Na⁺', 14, 'e'), ('H₃O⁺', 3, 'x'), ('Cl⁻', 3, 'e')], ['y mmol']),
   ('pH 9,50', [('CO₃²⁻', 1, 'r'), ('HCO₃⁻', 9, 'p'), ('Na⁺', 14, 'e'), ('Cl⁻', 3, 'e')], ['45,8 + 310 mmol']),
   'CO₃²⁻ + H₃O⁺ →|HCO₃⁻ + H₂O',
   ['(141,5 − y)/(214,3 + y) = 10^(9,50 − 10,33) → y = 95,7 mmol → 9,6 mL de HCl 10 M'])

pc('P10-40', '(HOCH₂)₃CNH₃Cl + NaOH: 1 L de pH 7,79 con 0,500 M de (HOCH₂)₃CNH₂',
   ('Peso (HOCH₂)₃CNH₃Cl', [('(HOCH₂)₃CNH₃⁺', 10, 'r'), ('Cl⁻', 10, 'e')], ['500 mmol = 78,8 g']),
   ('+ NaOH 10 M', [('(HOCH₂)₃CNH₃⁺', 10, 'r'), ('Cl⁻', 10, 'e'), ('OH⁻', 3, 'x'), ('Na⁺', 3, 'e')], ['y mmol']),
   ('1 L, pH 7,79', [('(HOCH₂)₃CNH₃⁺', 7, 'r'), ('(HOCH₂)₃CNH₂', 3, 'p'), ('Cl⁻', 10, 'e'), ('Na⁺', 3, 'e')], ['333 + 167 mmol']),
   '(HOCH₂)₃CNH₃⁺ + OH⁻ →|(HOCH₂)₃CNH₂ + H₂O',
   ['pKa = 14 − 5,91 = 8,09 → y/(500 − y) = 10^(−0,30) → y = 167 mmol → 16,7 mL de NaOH 10 M'])

pc('P10-41', 'Elegir qué mezclar para pH 10,5 (y su Π)',
   ('Las opciones', [('HCOOH', 2, 'n'), ('(CH₃)₃N', 2, 'r'), ('NaOH', 1, 'n'), ('HCl', 1, 'r')], ['fórmico pKa 3,75: lejísimos', '(CH₃)₃NH⁺ pKa 9,8: ¡este!']),
   ('(CH₃)₃N + HCl', [('(CH₃)₃N', 10, 'r'), ('H₃O⁺', 2, 'x'), ('Cl⁻', 2, 'e')], ['como el P10-38']),
   ('1 L, pH 10,5', [('(CH₃)₃N', 8, 'r'), ('(CH₃)₃NH⁺', 2, 'p'), ('Cl⁻', 2, 'e')], ['923 + 77 mL']),
   '(CH₃)₃N + H₃O⁺ →|(CH₃)₃NH⁺ + H₂O',
   ['0,923 L de (CH₃)₃N 0,50 M + 0,077 L de HCl 1 M · Π = 13,2 atm'], 'elijo')

pc('P10-42', 'NH₄Cl: pH, y NH₃ o NaOH para pH 9,00',
   ('NH₄Cl 0,500 M', [('NH₄⁺', 8, 'r'), ('Cl⁻', 8, 'e')], ['250 mmol', 'pH 4,78']),
   ('b) + NH₃ 10 M', [('NH₄⁺', 8, 'r'), ('NH₃', 4, 'r'), ('Cl⁻', 8, 'e')], ['no reaccionan', '137 mmol NH₃ = 13,7 mL']),
   ('c) + NaOH 10 M', [('NH₄⁺', 5, 'r'), ('NH₃', 3, 'p'), ('Cl⁻', 8, 'e'), ('Na⁺', 3, 'e')], ['fabrica NH₃', '88,7 mmol = 8,9 mL']),
   'otro|camino',
   ['b) NH₃/NH₄⁺ = 10^(9,00 − 9,26) = 0,55 → 0,55 · 250 = 137 mmol de NH₃',
    'c) y/(250 − y) = 0,55 → y = 88,7 mmol de NaOH'])

pc('P10-43', 'NH₃ + NH₄Cl sólido para pH 9,00, y cuánto HCl aguanta',
   ('NH₃ 0,250 M', [('NH₃', 6, 'r')], ['125 mmol']),
   ('+ NH₄Cl sólido', [('NH₃', 6, 'r'), ('NH₄⁺', 10, 'r'), ('Cl⁻', 10, 'e')], ['225 mmol = 12 g', 'pH 9,00']),
   ('+ HCl hasta 1 : 10', [('NH₃', 2, 'r'), ('NH₄⁺', 14, 'p'), ('Cl⁻', 14, 'e')], ['deja de regular', 'pH = pKa − 1']),
   'NH₃ + H₃O⁺ →|NH₄⁺ + H₂O',
   ['NH₄⁺ = 125/10^(9,00 − 9,26) = 225 mmol → 12 g · (125 − y)/(225 + y) = 1/10',
    'y = 93 mmol → 93 mL de HCl 1,000 M'], 'no reaccionan')

pc('P10-44', 'NH₄Cl + NaOH hasta pH 9,00, y su Π',
   ('NH₄Cl 0,250 M', [('NH₄⁺', 8, 'r'), ('Cl⁻', 8, 'e')], ['125 mmol']),
   ('+ NaOH 4,000 M', [('NH₄⁺', 8, 'r'), ('Cl⁻', 8, 'e'), ('OH⁻', 3, 'x'), ('Na⁺', 3, 'e')], ['y mmol']),
   ('pH 9,00', [('NH₄⁺', 5, 'r'), ('NH₃', 3, 'p'), ('Cl⁻', 8, 'e'), ('Na⁺', 3, 'e')], ['80,4 + 44,6 mmol']),
   'NH₄⁺ + OH⁻ →|NH₃ + H₂O',
   ['y/(125 − y) = 10^(9,00 − 9,26) → y = 44,6 mmol → 11,2 mL de NaOH (el PDF pone «112»)',
    'Π = (Na⁺ 44,6 + Cl⁻ 125 + NH₄⁺ 80,4 + NH₃ 44,6) mmol / 511 mL · R · T = 14,1 atm'])

pc('P10-45', 'Benzoato sódico + HCl hasta pH 4,00',
   ('C₆H₅COONa 1,00 %', [('C₆H₅COO⁻', 8, 'r'), ('Na⁺', 8, 'e')], ['5,00 g = 34,7 mmol']),
   ('+ HCl 0,200 M', [('C₆H₅COO⁻', 8, 'r'), ('Na⁺', 8, 'e'), ('H₃O⁺', 5, 'x'), ('Cl⁻', 5, 'e')], ['y mmol']),
   ('pH 4,00', [('C₆H₅COO⁻', 3, 'r'), ('C₆H₅COOH', 5, 'p'), ('Na⁺', 8, 'e'), ('Cl⁻', 5, 'e')], ['13,4 + 21,3 mmol']),
   'C₆H₅COO⁻ + H₃O⁺ →|C₆H₅COOH + H₂O',
   ['(34,7 − y)/y = 10^(4,00 − 4,20) = 0,631 → y = 21,3 mmol → 106 mL de HCl 0,200 M'])

pc('P10-46', 'NH₄Cl: pH, y NaOH para pH 9,00',
   ('1,035 g NH₄Cl / 0,500 L', [('NH₄⁺', 8, 'r'), ('Cl⁻', 8, 'e')], ['19,35 mmol · 0,0387 M', 'pH 5,34']),
   ('+ NaOH 0,4951 M', [('NH₄⁺', 8, 'r'), ('Cl⁻', 8, 'e'), ('OH⁻', 3, 'x'), ('Na⁺', 3, 'e')], ['y mmol']),
   ('pH 9,00', [('NH₄⁺', 5, 'r'), ('NH₃', 3, 'p'), ('Cl⁻', 8, 'e'), ('Na⁺', 3, 'e')], ['12,5 + 6,86 mmol']),
   'NH₄⁺ + OH⁻ →|NH₃ + H₂O',
   ['y/(19,35 − y) = 10^(−0,26) → y = 6,86 mmol → 13,9 mL (el profesor da 13,7)'])

pc('P10-47', 'Acético/acetato a pH 5,00: dos métodos, misma Π',
   ('a) Mezclo CH₃COOH + CH₃COONa', [('CH₃COOH', 4, 'r'), ('CH₃COO⁻', 6, 'r'), ('Na⁺', 6, 'e')], ['35,5 + 64,5 mL']),
   ('b) CH₃COOH + NaOH sólido', [('CH₃COOH', 10, 'r'), ('OH⁻', 6, 'x'), ('Na⁺', 6, 'e')], ['0,387 g de NaOH']),
   ('Lo mismo en el vaso', [('CH₃COOH', 4, 'r'), ('CH₃COO⁻', 6, 'p'), ('Na⁺', 6, 'e')], ['5,32 + 9,68 mmol', 'Π 6,04 atm las dos']),
   'CH₃COOH + OH⁻ →|CH₃COO⁻ + H₂O',
   ['CH₃COO⁻/CH₃COOH = 10^(5,00 − 4,74) = 1,82 → de 15 mmol: 9,68 de CH₃COO⁻ y 5,32 de CH₃COOH',
    'Π = (CH₃COOH + CH₃COO⁻ + Na⁺) = 24,7 mmol / 100 mL · R · T = 6,04 atm en los dos'], 'otro|método')

pc('P10-48', '(HOCH₂)₃CNH₂ + HCl concentrado (37 %) hasta pH 6,3',
   ('(HOCH₂)₃CNH₂ 0,600 M (1 L)', [('(HOCH₂)₃CNH₂', 10, 'r')], ['600 mmol', 'pH 9,84']),
   ('+ HCl 37 %', [('(HOCH₂)₃CNH₂', 10, 'r'), ('H₃O⁺', 4, 'x'), ('Cl⁻', 4, 'e')], ['12,1 M']),
   ('pH 6,3', [('(HOCH₂)₃CNH₂', 6, 'r'), ('(HOCH₂)₃CNH₃⁺', 3, 'p'), ('Cl⁻', 3, 'e')], ['429 + 171 mmol']),
   '(HOCH₂)₃CNH₂ + H₃O⁺ →|(HOCH₂)₃CNH₃⁺ + H₂O',
   ['pKa = 14 − 8,1 = 5,9 → (600 − y)/y = 10^0,4 → y = 171 mmol',
    'HCl: 1190·0,37/36,5 = 12,06 M → 14,2 mL'])

pc('P10-49', 'NH₃ comercial + NH₄Cl: pH 9,00 y la Π del suero',
   ('La condición', [('Na⁺', 4, 'e'), ('Cl⁻', 4, 'e')], ['NaCl → Na⁺ + Cl⁻', '0,148 + 0,148 = 0,296 M']),
   ('Tampón pH 9,00', [('NH₃', 3, 'r'), ('NH₄⁺', 5, 'r'), ('Cl⁻', 5, 'e')], ['NH₃/NH₄⁺ = 0,55']),
   ('100 mL', [('NH₃', 3, 'r'), ('NH₄⁺', 5, 'r'), ('Cl⁻', 5, 'e')], ['6,4 mmol + 11,6 mmol']),
   'misma|c total',
   ['NH₃ + 2·NH₄Cl = 0,296 M con NH₃ = 0,55·NH₄⁺ → NH₃ 0,0638 M, NH₄Cl 0,116 M',
    '0,39 mL de NH₃ comercial · 0,62 g de NH₄Cl'])

pc('P10-50', 'NH₃/NH₄Cl llevado a pH 9,0: volumen, especies y Π',
   ('1 L NH₃/NH₄Cl', [('NH₃', 5, 'r'), ('NH₄⁺', 5, 'r'), ('Cl⁻', 5, 'e')], ['250 + 250 mmol', 'pH 9,26: BAJAR']),
   ('+ HCl 6 M', [('NH₃', 5, 'r'), ('NH₄⁺', 5, 'r'), ('Cl⁻', 5, 'e'), ('H₃O⁺', 2, 'x')], ['y mmol']),
   ('pH 9,0', [('NH₃', 4, 'r'), ('NH₄⁺', 6, 'p'), ('Cl⁻', 6, 'e')], ['177 + 323 mmol']),
   'NH₃ + H₃O⁺ →|NH₄⁺ + H₂O',
   ['(250 − y)/(250 + y) = 10^(−0,26) → y = 72,7 mmol → 12 mL de HCl 6 M',
    'Π = (NH₃ 0,175 + NH₄⁺ 0,319 + Cl⁻ 0,319) M · R · T = 19,9 atm'])

pc('P10-51', 'NH₄Cl: pH, y NH₃ comercial para pH 9,00',
   ('NH₄Cl 0,250 M', [('NH₄⁺', 8, 'r'), ('Cl⁻', 8, 'e')], ['100 mL = 25 mmol', 'pH 4,93']),
   ('+ NH₃ comercial', [('NH₄⁺', 8, 'r'), ('Cl⁻', 8, 'e'), ('NH₃', 4, 'r')], ['20 %, 0,92 g/mL']),
   ('pH 9,00', [('NH₄⁺', 8, 'r'), ('Cl⁻', 8, 'e'), ('NH₃', 4, 'r')], ['25 + 13,7 mmol']),
   'no|reaccionan',
   ['NH₃ = 0,55 · 25 = 13,7 mmol = 0,234 g de NH₃ → 1,17 g de comercial → 1,3 mL'])


# ================================================================ PROBLEMAS · TIPO D (curvas calculadas de verdad)
def pd(num, titulo, fn, Vmax, puntos, paso, lineas, xl='V de valorante añadido (mL)', color=AZ, zonas=()):
    """puntos = [(V, 'etiqueta|segunda línea', dx, dy)]; el pH del punto se calcula con fn."""
    def f():
        o = [t(FW / 2, 18, f'{num} · {titulo}', 12, 'bold', MO)]
        pts = [(V, fn(V), lab, dx, dy) for V, lab, dx, dy in puntos]
        o.append(curva(90, 260, 560, 220, Vmax, fn, pts, xl=xl, paso=paso, color=color, zonas=zonas))
        h = 18 + 17 * len(lineas)
        o.append(caja(30, 305, FW - 60, h, lineas, VE, '#eef8f1'))
        return fig(305 + h + 10, ''.join(o))
    D[num] = f


def _v(Va):
    return lambda V: Va + V


pd('P10-52', 'Ácido succínico 12,5 mmol valorado con NaOH 0,400 M',
   lambda V: ph_exacto(0.4 * V / (100 + V), 0, [(12.5 / (100 + V), [4.2, 5.6], 0)]), 80,
   [(0, '① inicio 2,55', 8, -12), (15.625, '② ½ 1.ª eq. 4,2', 6, 18), (31.25, '③ 1.ª eq. 4,9', 6, 18),
    (46.875, '④ ½ 2.ª eq. 5,6', -6, -10), (62.5, '⑤ 2.ª eq. 9,24', -6, -8)], 10,
   ['Cinco puntos: inicio · pKa1 · anfótero (pKa1 + pKa2)/2 · pKa2 · base A²⁻ que hidroliza',
    'V de 1.ª equivalencia = 12,5 mmol ÷ 0,400 M = 31,25 mL; la 2.ª, el doble: 62,5 mL'])

pd('P10-53', 'Citrato potásico 75 mmol valorado con HCl 1,50 M',
   lambda V: ph_exacto(225 / (100 + V), 1.5 * V / (100 + V), [(75 / (100 + V), [3.13, 4.76, 6.40], 0)]), 160,
   [(0, '① inicio 10,14', 6, -8), (40, '② 40 mL: 5,80', 6, -8), (68.3, '③ 68,3 mL: pH 5,00', 6, -8)], 20,
   ['El HCl va quitando los «C₆H₅O₇³⁻» de uno en uno: 1.ª eq. a 50 mL, 2.ª a 100 mL, 3.ª a 150 mL',
    '40 mL: H-H con pKa3 da 5,80 (el punto rojo es el pH exacto, 5,94) · pH 5,00: 50 mmol + parte del 2.º'])

pd('P10-54', 'HCl 10 mmol al que se añade nitrito sódico 0,500 M',
   lambda V: ph_exacto(0.5 * V / (100 + V), 10 / (100 + V), [(0.5 * V / (100 + V), [3.14], 0)]), 40,
   [(10, '10 mL: 1,34 (sobra HCl)', 6, 16), (20, '20 mL: 2,13 (equiv.: HNO₂)', 6, 16), (30, '30 mL: 2,84 (tampón)', 6, 16)], 5,
   ['Aquí el valorante es la BASE DÉBIL (NO₂⁻) y lo que hay en el matraz es el ácido fuerte',
    'Equivalencia a 20 mL: todo es HNO₂, un ácido débil → pH ácido'])

pd('P10-55', 'NaH₂PO₄ 21 mmol valorado con NaOH 1,00 M',
   lambda V: ph_exacto((21 + V) / (100 + V), 0, [(21 / (100 + V), [2.15, 7.20, 12.38], 0)]), 60,
   [(0, '0 mL: 4,67 (anfótero)', 6, -8), (10, '10 mL: 7,16 (H₂PO₄⁻/HPO₄²⁻)', 6, 18),
    (30, '30 mL: 12,25 (HPO₄²⁻/PO₄³⁻)', 6, 20), (50, '50 mL: 12,73', -6, 22)], 10,
   ['El H₂PO₄⁻ ya ha perdido un H: empieza en el anfótero. Equivalencias a 21 y 42 mL',
    'Arriba de pH 12 el agua «aplana» la curva: el pKa3 queda casi fuera de la escala'])

pd('P10-56', 'Ácido succínico 10 mmol valorado con NaOH 0,200 M',
   lambda V: ph_exacto(0.2 * V / (100 + V), 0, [(10 / (100 + V), [4.2, 5.6], 0)]), 120,
   [(0, '① 2,6', 8, -12), (25, '② 4,2', 6, 18), (50, '③ 4,9', 6, 18), (75, '④ 5,6', -6, -10), (100, '⑤ 9,15', -6, -8)], 20,
   ['Equivalencias a 50 y 100 mL. Los dos pKa están tan cerca (1,4) que no se ve el primer salto',
    '⚠️ en ② y ④ H-H no es exacto (pKa muy juntos), pero es lo que se pide'])

pd('P10-57', 'Ácido oxálico 10 mmol valorado con NaOH 0,150 M',
   lambda V: ph_exacto(0.15 * V / (100 + V), 0, [(10 / (100 + V), [1.25, 4.27], 0)]), 160,
   [(0, '① 1,28', 6, -8), (33.3, '② 1,25 (H-H)', 6, 18), (66.7, '③ 2,76', 6, 20), (100, '④ 4,27', -6, -10), (133.3, '⑤ 8,45', -6, -8)], 20,
   ['Equivalencias a 66,7 y 133,3 mL. La curva real (azul) en ② sale más alta que 1,25:',
    '⚠️ con pKa1 = 1,25 el oxálico está casi del todo disociado y H-H falla (exacto ≈ 1,73)'])

pd('P10-58', 'Trietilamina 6 mmol valorada con HCl 0,200 M',
   lambda V: ph_exacto(0, 0.2 * V / (50 + V), [(6 / (50 + V), [10.78], 1)]), 40,
   [(0, '① 11,91', 6, 14), (15, '② 10,78 = pKa', 6, -8), (30, '③ equiv. 5,95', 6, 16)], 5,
   ['Valoración de una BASE débil: la curva baja. En la mitad pH = pKa(BH⁺) = 14 − pKb',
    'Equivalencia: solo queda (CH₃CH₂)₃NH⁺, un ácido débil → pH ácido'])

pd('P10-59', 'NaOH 2,75 mmol al que se añade ácido acético 0,1220 M',
   lambda V: ph_exacto(2.75 / (25 + V), 0, [(0.122 * V / (25 + V), [4.74], 0)]), 40,
   [(22.54, 'equiv. 22,54 mL: 8,75', 6, -8), (30, '30 mL: 5,22 (tampón)', 6, 16)], 5,
   ['Valoración «al revés»: en el matraz está la base fuerte y se añade el ácido débil',
    'La equivalencia sigue siendo básica (solo acetato); después, tampón con el acético que sobra'])

pd('P10-60', 'Cloruro de trimetilamonio 12,5 mmol valorado con NaOH 0,450 M',
   lambda V: ph_exacto(0.45 * V / (25 + V), 12.5 / (25 + V), [(12.5 / (25 + V), [9.87], 1)]), 50,
   [(0, '① 5,09', 6, 14), (13.9, '② 9,87', 6, 18), (27.8, '③ 11,62', -6, -10), (42.9, '④ pH 13', -6, 18)], 5,
   ['El (CH₃)₃NH⁺ es un ácido débil: misma curva que el acético, con pKa = 14 − 4,13 = 9,87',
    'Equivalencia a 27,8 mL: solo (CH₃)₃N, base débil'])

pd('P10-61', 'Vinagre (3,07 mmol de acético) valorado con NaOH 0,139 M',
   lambda V: ph_exacto(0.139 * V / (17 + V), 0, [(3.072 / (17 + V), [4.74], 0)]), 30,
   [(22.10, 'fenolftaleína: 22,10 mL', -6, -8), (25.13, 'indicador de pH 12: 25,13 mL', -6, 22)], 5,
   ['Con un indicador que vira a pH 12 te pasas ≈ 3 mL de NaOH y «ves» más ácido del que hay',
    'c = 1,536 M (bien) frente a 1,747 M (mal): diferencia ≈ 0,2 M'])

pd('P10-62', 'NH₃ 6,36 mmol valorado con HCl 0,475 M',
   lambda V: ph_exacto(0, 0.475 * V / (20 + V), [(6.36 / (20 + V), [9.255], 1)]), 20,
   [(10, '10 mL: 8,79', 6, -8), (13.39, 'equiv. 13,39 mL: 4,99', 6, -8), (15, '15 mL: 1,66', 6, 18)], 2,
   ['Base débil con ácido fuerte: equivalencia ácida (solo NH₄⁺)',
    'Pasada la equivalencia manda el HCl que sobra'])

pd('P10-63', 'HNO₂ 10 mmol valorado con NaOH 0,10 M',
   lambda V: ph_exacto(0.1 * V / (100 + V), 0, [(10 / (100 + V), [3.35], 0)]), 120,
   [(0, '① 2,19', 6, -8), (80, '② 80 mL: 3,95', -6, -8), (100, '③ equiv. 8,02', -6, -4), (105, '④ 105 mL: 11,39', 6, 18)], 20,
   ['Inicio (ácido débil) · tampón · equivalencia básica (NO₂⁻) · exceso de NaOH'])

pd('P10-64', 'Propionato sódico 50 mmol valorado con HCl 0,9310 M',
   lambda V: ph_exacto(50 / (100 + V), 0.931 * V / (100 + V), [(50 / (100 + V), [4.86], 0)]), 70,
   [(0, '① 9,28', 6, -8), (25, '② 25 mL: 4,92', 6, -8), (53.7, '③ equiv. 53,7 mL: 2,67', 6, -8), (60, '④ 60 mL: 1,44', 6, 14)], 10,
   ['Base débil (propionato) con ácido fuerte: la curva baja y la equivalencia es ácida'])

pd('P10-65', '(HOCH₂)₃CNH₂ 10 mmol valorado con HCl 0,250 M',
   lambda V: ph_exacto(0, 0.25 * V / (100 + V), [(10 / (100 + V), [5.9], 1)]), 50,
   [(0, '① 9,45', 6, -8), (20, '② 20 mL: 5,90 = pKa', 6, -8), (40, '③ equiv. 40 mL: 3,52', 6, -8)], 5,
   ['⚠️ Aquí el (HOCH₂)₃CNH₂ tiene pKb = 8,1 (pKa 5,9): la equivalencia cae en pH 3,5'])


# ================================================================ PREGUNTAS DE TEORÍA, APLICADAS A LOS PROBLEMAS
def doble(filas):
    """filas = [kwargs de peli]; las apila una debajo de otra."""
    def f():
        o, y = [], 0
        for kw in filas:
            c, h = peli(**kw)
            o.append(f"<g transform='translate(0,{y})'>{c}</g>")
            y += h + 6
        return fig(y, ''.join(o))
    return f


D['Q_fuerte'] = P([('En el papel', [('H₃O⁺', 7, 'x'), ('Cl⁻', 7, 'e')], ['HCl 1,0 M: [H₃O⁺] = 1,0 M', 'pH = −log 1,0 = 0']),
                   ('Lo que mide el pH-metro', [('H₃O⁺', 7, 'x'), ('Cl⁻', 7, 'e')], ['cada H₃O⁺ frenado por sus Cl⁻', 'actividad 0,8 → pH 0,10'])],
                  titulo='T10-2.1 · ¿Por qué el pH de un ácido fuerte concentrado no es −log c?',
                  etiquetas=['meto el|pH-metro'],
                  caja_final=['Concentrado: los iones se estorban (atmósfera iónica, Tema 8) → actividad < concentración',
                              'pH medido = −log(actividad): sale MAYOR que el calculado'], color_caja=MO)

D['Q_hso3'] = doble([
    dict(frames=[('NaHSO₃ solo (P10-5 a)', [('HSO₃⁻', 8, 'r'), ('Na⁺', 8, 'e')], ['5,0 mmol HSO₃⁻', 'pH 4,54']),
                 ('+ 0,5 mmol de HCl', [('HSO₃⁻', 7, 'r'), ('H₂SO₃', 1, 'p'), ('Na⁺', 8, 'e'), ('Cl⁻', 1, 'e')], ['4,5 HSO₃⁻ + 0,5 H₂SO₃', 'pH ≈ 2,8: ¡baja 1,7!'])],
         titulo='T10-6.12 · El NaHSO₃ solo: sí neutraliza, pero regula MAL', etiquetas=['HSO₃⁻ + H₃O⁺ →|H₂SO₃']),
    dict(frames=[('Tras la NaOH (P10-5 b)', [('HSO₃⁻', 4, 'r'), ('SO₃²⁻', 6, 'r'), ('Na⁺', 10, 'e')], ['2,0 HSO₃⁻ + 3,0 SO₃²⁻', 'pH 7,38']),
                 ('+ 0,5 mmol de HCl', [('HSO₃⁻', 5, 'p'), ('SO₃²⁻', 5, 'r'), ('Na⁺', 10, 'e'), ('Cl⁻', 1, 'e')], ['2,5 + 2,5', 'pH 7,20: baja 0,18'])],
         titulo='Con las dos formas del par a la vez: ahora SÍ es un buen tampón', etiquetas=['SO₃²⁻ + H₃O⁺ →|HSO₃⁻'],
         caja_final=['Solo, el HSO₃⁻ no tiene «la otra forma» al lado: la primera gota cambia muchísimo el cociente',
                     'y además pH 4,54 está a casi 3 unidades de los dos pKa (1,89 y 7,20): fuera de pKa ± 1']),
])

D['Q_hco3'] = doble([
    dict(frames=[('NaHCO₃ solo (P10-10)', [('HCO₃⁻', 8, 'r'), ('Na⁺', 8, 'e')], ['37,5 mmol', 'pH 8,34']),
                 ('+ 1 mmol de HCl', [('HCO₃⁻', 8, 'r'), ('H₂CO₃', 1, 'p'), ('Na⁺', 8, 'e'), ('Cl⁻', 1, 'e')], ['36,5 HCO₃⁻ + 1 H₂CO₃', 'pH 7,91: baja 0,43'])],
         titulo='T10-6.8 · El NaHCO₃ solo: algo de capacidad, pero poca', etiquetas=['HCO₃⁻ + H₃O⁺ →|H₂CO₃']),
    dict(frames=[('La mezcla del P10-10', [('HCO₃⁻', 6, 'r'), ('CO₃²⁻', 5, 'r'), ('Na⁺', 11, 'e')], ['37,5 HCO₃⁻ + 30,0 CO₃²⁻', 'pH 10,23']),
                 ('+ 1 mmol de HCl', [('HCO₃⁻', 7, 'p'), ('CO₃²⁻', 4, 'r'), ('Na⁺', 11, 'e'), ('Cl⁻', 1, 'e')], ['38,5 + 29,0', 'pH 10,21: baja 0,02'])],
         titulo='Tampón de verdad (las dos formas): veinte veces mejor', etiquetas=['CO₃²⁻ + H₃O⁺ →|HCO₃⁻'],
         caja_final=['Que su pH no dependa de la concentración solo dice DÓNDE está (8,3), no CUÁNTO aguanta',
                     '8,3 está a 2 unidades de los dos pKa (6,35 y 10,33): fuera del intervalo de regulación']),
])

D['Q_amonio'] = P([('Acetato de amonio', [('NH₄⁺', 6, 'r'), ('CH₃COO⁻', 6, 'r')], ['10 mmol de cada', 'pH 7,0']),
                   ('+ 1 mmol de HCl', [('NH₄⁺', 6, 'n'), ('CH₃COO⁻', 5, 'r'), ('CH₃COOH', 1, 'p'), ('Cl⁻', 1, 'e')], ['lo come el CH₃COO⁻', 'pH ≈ 5,7: baja 1,3']),
                   ('o + 1 mmol de NaOH', [('NH₄⁺', 5, 'r'), ('NH₃', 1, 'p'), ('CH₃COO⁻', 6, 'n'), ('Na⁺', 1, 'e')], ['lo come el NH₄⁺', 'pH ≈ 8,3: sube 1,3'])],
                  titulo='T10-4.2 · T10-6.3 · T10-6.11 · Un ácido débil y una base débil de pares distintos',
                  etiquetas=['CH₃COO⁻ + H₃O⁺ →|CH₃COOH', 'NH₄⁺ + OH⁻ →|NH₃'],
                  caja_final=['Tiene «esponja» para el ácido (CH₃COO⁻) y para la base (NH₄⁺): SÍ regula',
                              'pero pH 7 queda lejos de 4,74 y de 9,26: un acético/acetato 10 + 10 mmol solo se movería 0,09'])

D['Q_tampon'] = doble([
    dict(frames=[('100 mL de agua', [], ['pH 7,00']),
                 ('+ 1 mmol de HCl', [('H₃O⁺', 3, 'x'), ('Cl⁻', 3, 'e')], ['nadie se lo come', 'pH 2,00: baja 5']),
                 ('o + 1 mmol de NaOH', [('OH⁻', 3, 'x'), ('Na⁺', 3, 'e')], ['nadie se lo come', 'pH 12,00: sube 5'])],
         titulo='T10-6.4 · 6.5 · 6.7 · 6.10 · 6.13 · 6.14 · ¿Cómo funciona un tampón?|Primero, SIN tampón:', etiquetas=['echo', 'o echo']),
    dict(frames=[('El tampón del P10-15', [('CH₃COOH', 4, 'r'), ('CH₃COO⁻', 9, 'r'), ('Na⁺', 9, 'e')], ['9,0 CH₃COOH + 24,4 CH₃COO⁻', 'pH 5,19']),
                 ('+ 1 mmol de HCl', [('CH₃COOH', 5, 'p'), ('CH₃COO⁻', 8, 'r'), ('Na⁺', 9, 'e'), ('Cl⁻', 1, 'e')], ['10,0 + 23,4', 'pH 5,13: baja 0,06']),
                 ('o + 1 mmol de NaOH', [('CH₃COOH', 3, 'r'), ('CH₃COO⁻', 10, 'p'), ('Na⁺', 10, 'e')], ['8,0 + 25,4', 'pH 5,26: sube 0,07'])],
         titulo='Ahora CON el tampón del P10-15 (100 mL):',
         etiquetas=['CH₃COO⁻ + H₃O⁺ →|CH₃COOH + H₂O', 'CH₃COOH + OH⁻ →|CH₃COO⁻ + H₂O'],
         caja_final=['El H₃O⁺ o el OH⁻ que echo NO se quedan sueltos: se los come una de las dos formas del par',
                     'solo cambia un poco el cociente CH₃COO⁻/CH₃COOH → por Henderson-Hasselbalch el pH casi no se mueve']),
])

D['Q_capacidad'] = P([('Tampón del P10-22', [('CH₃COOH', 5, 'r'), ('CH₃COO⁻', 9, 'r'), ('Na⁺', 9, 'e')], ['26,6 CH₃COOH + 48,4 CH₃COO⁻', 'pH 5,00']),
                      ('+ 10 mmol de NaOH', [('CH₃COOH', 3, 'r'), ('CH₃COO⁻', 11, 'p'), ('Na⁺', 11, 'e')], ['16,6 + 58,4', 'pH 5,29: aún regula']),
                      ('+ 19,8 mmol en total', [('CH₃COOH', 1, 'r'), ('CH₃COO⁻', 13, 'p'), ('Na⁺', 13, 'e')], ['6,8 + 68,2 (cociente 10)', 'pH 5,74 = pKa + 1: ¡se acabó!'])],
                     titulo='T10-6.9 · Intervalo (DÓNDE regula) y capacidad (CUÁNTO aguanta)',
                     etiquetas=['CH₃COOH + OH⁻ →|CH₃COO⁻', 'sigo|echando'],
                     caja_final=['Intervalo: pKa ± 1 = 3,74 a 5,74 (cociente base/ácido entre 0,1 y 10)',
                                 'Capacidad: 19,8 mmol = 792 mg de NaOH · el mismo tampón 10 veces más diluido: mismo intervalo, solo 79 mg'])

D['Q_nh3'] = P([('NH₃ + NH₄Cl', [('NH₃', 4, 'r'), ('NH₄⁺', 7, 'r'), ('Cl⁻', 7, 'e')], ['P10-43: mezclo el par', 'no reacciona nada']),
                ('NH₄Cl + un poco de NaOH', [('NH₄⁺', 7, 'r'), ('NH₃', 4, 'p'), ('Cl⁻', 11, 'e'), ('Na⁺', 4, 'e')], ['P10-42 c', 'NH₄⁺ + OH⁻ → NH₃']),
                ('NH₃ + un poco de HCl', [('NH₃', 4, 'r'), ('NH₄⁺', 7, 'p'), ('Cl⁻', 7, 'e')], ['P10-36', 'NH₃ + H₃O⁺ → NH₄⁺'])],
               titulo='T10-6.6 · Tres maneras de preparar el tampón NH₃/NH₄⁺ (¡ya las has hecho las tres!)',
               etiquetas=['o bien', 'o bien'],
               caja_final=['Las tres acaban igual: NH₃ y NH₄⁺ a la vez = tampón (diap. 27)',
                           'Intervalo con el pKa del NH₄⁺: 14 − 4,74 = 9,26 → de 8,26 a 10,26 (¡no 4,74 ± 1!)'])

D['Q_acnaoh'] = P([('CH₃COOH solo', [('CH₃COOH', 8, 'r')], ['15 mmol (P10-47)', 'pH 2,78']),
                   ('+ 9,68 mmol de NaOH', [('CH₃COOH', 3, 'r'), ('CH₃COO⁻', 5, 'p'), ('Na⁺', 5, 'e')], ['MENOS NaOH que ácido', '5,32 + 9,68 → tampón, pH 5,00']),
                   ('+ 15 mmol o más', [('CH₃COO⁻', 8, 'p'), ('Na⁺', 8, 'e')], ['IGUAL o MÁS NaOH', 'solo CH₃COO⁻ → NO es tampón'])],
                  titulo='T10-6.1 · T10-6.2 · Ácido débil + base fuerte: ¿tampón? Depende de CUÁNTA base',
                  etiquetas=['CH₃COOH + OH⁻ →|CH₃COO⁻ + H₂O', 'si echo|de más'],
                  caja_final=['Tampón solo si la base fuerte es MENOS que el ácido (lo ideal, la mitad: pH = pKa, máxima capacidad)',
                              'Con un ácido de pKa 5: mitad y mitad → pH 5, y regula de 4 a 6'])


# ======================================================================== PASO 0 · DESDE CERO
def _bolita(x, y, txt, col, r=15):
    return f"<circle cx='{x}' cy='{y}' r='{r}' fill='white' stroke='{col}' stroke-width='2'/>" + t(x, y + 4, txt, 10.5, 'bold', col)


def Z10_iones():
    o = [numero(16, 22, 1, 'Iones: átomos o moléculas con carga (les sobra o les falta un electrón)')]
    o.append(caja(30, 44, 660, 46, ['Un átomo tiene cargas + (protones, en el centro) y cargas − (electrones, alrededor), las mismas.',
                                     'Si pierde un electrón queda con carga + (CATIÓN); si gana uno, con carga − (ANIÓN).'], MO))
    o.append(t(130, 122, 'La sal en agua', 12.5, 'bold', MO))
    o.append(t(130, 140, 'NaCl → Na⁺ + Cl⁻', 13, 'bold', '#222'))
    for k in range(3):
        o.append(_bolita(70 + k * 42, 175, 'Na⁺', AZ, 16) + _bolita(91 + k * 42, 215, 'Cl⁻', VE, 16))
    o.append(t(130, 250, 'el agua las separa: iones sueltos', 10.5, 'normal', '#333'))
    o.append(t(360, 122, 'H⁺ = un protón suelto', 12.5, 'bold', MO))
    o.append(_bolita(320, 175, 'H', '#777', 15))
    o.append(flechita(340, 175, 380, 175))
    o.append(_bolita(405, 175, 'H⁺', RO, 15))
    o.append(t(360, 215, 'un H que ha perdido', 10.5, 'normal', '#333'))
    o.append(t(360, 230, 'su único electrón', 10.5, 'normal', '#333'))
    o.append(t(590, 122, 'En agua, el H⁺ va pegado', 12.5, 'bold', MO))
    o.append(t(590, 140, 'H⁺ + H₂O → H₃O⁺', 13, 'bold', '#222'))
    o.append(_bolita(545, 180, 'H₃O⁺', RO, 20) + _bolita(640, 180, 'OH⁻', AZ, 20))
    o.append(t(545, 218, 'ion hidronio', 10.5, 'bold', RO) + t(640, 218, 'ion hidróxido', 10.5, 'bold', AZ))
    o.append(t(590, 240, '«H⁺» y «H₃O⁺» se usan', 10.5, 'normal', '#333'))
    o.append(t(590, 254, 'como si fueran lo mismo', 10.5, 'normal', '#333'))
    o.append(caja(30, 272, 660, 46, ['H₃O⁺ = lo que hace ÁCIDA una disolución (el limón, el vinagre).',
                                     'OH⁻ = lo que hace BÁSICA una disolución (la lejía, el jabón). Juntos se anulan: H₃O⁺ + OH⁻ → 2 H₂O.'], VE, '#f2fbf2'))
    return fig(330, ''.join(o))


D['Z10_iones'] = Z10_iones


def Z10_pasamanos():
    o = [numero(16, 22, 1, 'Ácido = el que DA un H⁺ · Base = la que lo COGE (como pasarse una pelota)')]
    filas = [('ÁCIDO en agua', 'HA', 'H₂O', 'A⁻', 'H₃O⁺', 'el ácido le da su H⁺ al agua → aparece H₃O⁺ → ácida', RO),
             ('BASE en agua', 'NH₃', 'H₂O', 'NH₄⁺', 'OH⁻', 'la base le quita un H⁺ al agua → queda OH⁻ → básica', AZ)]
    for k, (tit, a, b, c, d, pie, col) in enumerate(filas):
        y = 95 + k * 130
        o.append(t(80, y + 4, tit, 12.5, 'bold', col))
        o.append(_bolita(200, y, a, '#555', 20) + t(235, y + 5, '+', 16, 'bold', '#222') + _bolita(270, y, b, '#555', 20))
        o.append(flechita(305, y, 400, y, col, 2.6))
        o.append(_bolita(440, y, c, '#555', 20) + t(475, y + 5, '+', 16, 'bold', '#222') + _bolita(510, y, d, col, 22))
        ox, ex = (200, 270) if k == 0 else (270, 200)
        o.append(f"<path d='M{ox} {y-22} Q{(ox+ex)/2} {y-50} {ex} {y-24}' fill='none' stroke='{col}' stroke-width='2' stroke-dasharray='4 3' marker-end='url(#pta)'/>")
        o.append(t((ox + ex) / 2, y - 48, 'H⁺', 11, 'bold', col))
        o.append(t(360, y + 44, pie, 11.5, 'bold', '#333'))
    o.append(caja(30, 336, 660, 64, ['A⁻ = lo que queda del ácido sin su H⁺ («base conjugada»: podría volver a cogerlo).',
                                     'NH₄⁺ = la base con el H⁺ que ha cogido («ácido conjugado»: podría volver a soltarlo).',
                                     'Conjugado = «su pareja»: se diferencian solo en UN H⁺.'], MO))
    return fig(412, ''.join(o))


D['Z10_pasamanos'] = Z10_pasamanos


def Z10_ph():
    o = [numero(16, 22, 1, 'El pH: cuenta los «ceros» de la concentración de H₃O⁺')]
    filas = [('0,1', '10⁻¹', '1', 'ácido muy fuerte'), ('0,01', '10⁻²', '2', 'limón'), ('0,001', '10⁻³', '3', 'vinagre'),
             ('0,0000001', '10⁻⁷', '7', 'agua pura (neutra)'), ('0,00000000001', '10⁻¹¹', '11', 'amoníaco de limpiar'), ('0,0000000000001', '10⁻¹³', '13', 'lejía')]
    for xx, h in zip((150, 330, 440, 580), ('[H₃O⁺] (M)', 'potencia', 'pH', 'ejemplo')):
        o.append(t(xx, 54, h, 12, 'bold', MO))
    for i, (a, b, c, d) in enumerate(filas):
        y = 78 + i * 22
        col = RO if int(c) < 7 else (VE if c == '7' else AZ)
        o.append(t(150, y, a, 12, 'normal', '#222') + t(330, y, b, 12.5, 'bold', '#222') + t(440, y, c, 13, 'bold', col) + t(580, y, d, 11.5, 'normal', '#333'))
    x0, y0, w = 60, 240, 600
    for i in range(140):
        p = i / 10
        r = int(230 - 120 * p / 14); g = int(80 + 100 * (1 - abs(p - 7) / 7)); b = int(60 + 150 * p / 14)
        o.append(f"<rect x='{x0 + p / 14 * w:.1f}' y='{y0}' width='{w/140+.6:.1f}' height='18' fill='rgb({r},{g},{b})'/>")
    for p in range(0, 15):
        o.append(t(x0 + p / 14 * w, y0 + 34, str(p), 10.5, 'bold' if p == 7 else 'normal', '#333'))
    o.append(t(x0 + 3 / 14 * w, y0 - 8, '← ÁCIDO (pH < 7): mucho H₃O⁺', 11, 'bold', RO))
    o.append(t(x0 + 11 / 14 * w, y0 - 8, 'BÁSICO (pH > 7): poco H₃O⁺ →', 11, 'bold', AZ))
    o.append(caja(30, 290, 660, 80, ['pH = −log[H₃O⁺]: el «menos» es para que salga positivo (10⁻³ → pH 3).',
                                     'OJO: más pH = MENOS ácido. Cada unidad de pH = 10 veces menos H₃O⁺.',
                                     'Con números no redondos, la calculadora: [H₃O⁺] = 2,0·10⁻⁵ M → pH = −log(2,0·10⁻⁵) = 4,70.',
                                     'Al revés: pH 4,70 → [H₃O⁺] = 10^(−4,70) = 2,0·10⁻⁵ M.'], MO))
    return fig(382, ''.join(o))


D['Z10_ph'] = Z10_ph


def Z10_salas():
    o = [numero(16, 22, 1, 'Fuerte o débil: las salas del Tema 9 (100 moléculas de ácido en el vaso)')]
    for k, (tit, sin, rotas, ida, vuelta, pie, col) in enumerate((
            ('ÁCIDO FUERTE (HCl)', 0, 100, 'pasan TODAS', 'no vuelve ninguna', 'se rompe el 100 %: [H₃O⁺] = c', RO),
            ('ÁCIDO DÉBIL (acético)', 99, 1, 'pasan pocas', 'casi todas vuelven', 'se rompe ~1 %: hay que usar la Ka', AZ))):
        y = 60 + k * 175
        o.append(t(360, y, tit, 13, 'bold', col))
        for j, (n, nombre, c2) in enumerate(((sin, 'sin romper (HA)', '#888'), (rotas, 'rotas (A⁻ + H₃O⁺)', col))):
            x = 60 + j * 430
            o.append(f"<rect x='{x}' y='{y+14}' width='170' height='96' rx='10' fill='#fbfdff' stroke='{GLASS}' stroke-width='2'/>")
            o.append(t(x + 85, y + 128, f'{nombre}: {n}', 11.5, 'bold', c2))
            rnd = random.Random(k * 7 + j)
            cells = [(i, jj) for jj in range(7) for i in range(12)]
            rnd.shuffle(cells)
            for (i, jj) in cells[:min(n, 84)]:
                o.append(f"<circle cx='{x+12+i*13.3:.1f}' cy='{y+26+jj*12.5:.1f}' r='4.3' fill='{c2}'/>")
        o.append(flechita(245, y + 48, 475, y + 48, col, 3))
        o.append(t(360, y + 40, ida, 11, 'bold', col))
        if k == 1:
            o.append(flechita(475, y + 80, 245, y + 80, '#555', 2.2))
        o.append(t(360, y + 96 if k else y + 80, vuelta, 11, 'bold', '#555'))
        o.append(t(360, y + 128 if False else y + 145, pie, 11.5, 'bold', MO))
    o.append(caja(30, 400, 660, 46, ['Fuerte: flecha de solo ida (→), no hay equilibrio. Débil: ida y vuelta (⇌), un equilibrio del Tema 9',
                                     'con su K, que aquí se llama Ka (de «ácido»). Ka pequeña = se rompe poco.'], VE, '#f2fbf2'))
    return fig(458, ''.join(o))


D['Z10_salas'] = Z10_salas


# ---- Reacción de cada vaso (franja amarilla debajo del dibujo) ----
import rx_t10 as _RX

_VALORANTE = {'P10-52': 'OH', 'P10-55': 'OH', 'P10-56': 'OH', 'P10-57': 'OH', 'P10-59': 'OH', 'P10-60': 'OH',
              'P10-61': 'OH', 'P10-63': 'OH', 'P10-53': 'H3O', 'P10-54': 'H3O', 'P10-58': 'H3O', 'P10-62': 'H3O',
              'P10-64': 'H3O', 'P10-65': 'H3O'}
RX_MANO = {
    'P10-53_L3': ['C₆H₅O₇³⁻ + H₂O ⇌ HC₆H₅O₇²⁻ + OH⁻'],
    'P10-52_L3': ['H₂C₄H₄O₄ + OH⁻ → HC₄H₄O₄⁻ + H₂O'],
    'P10-52_L4': ['2 HC₄H₄O₄⁻ ⇌ H₂C₄H₄O₄ + C₄H₄O₄²⁻'],
    'P10-52_L5': ['HC₄H₄O₄⁻ + OH⁻ → C₄H₄O₄²⁻ + H₂O'],
    'P10-52_L6': ['C₄H₄O₄²⁻ + H₂O ⇌ HC₄H₄O₄⁻ + OH⁻'],
    'P10-53_L4': ['C₆H₅O₇³⁻ + H₃O⁺ → HC₆H₅O₇²⁻ + H₂O'],
    'P10-53_L5': ['HC₆H₅O₇²⁻ + H₃O⁺ → H₂C₆H₅O₇⁻ + H₂O'],
    'P10-54_L2': ['NO₂⁻ + H₃O⁺ → HNO₂ + H₂O   (y aún sobra H₃O⁺ del HCl)'],
    'P10-54_L3': ['HNO₂ + H₂O ⇌ NO₂⁻ + H₃O⁺'],
    'P10-54_L4': ['HNO₂ + H₂O ⇌ NO₂⁻ + H₃O⁺   (ya no queda H₃O⁺: HNO₂ y NO₂⁻ juntos = tampón)'],
    'P10-55_L4': ['H₂PO₄⁻ + OH⁻ → HPO₄²⁻ + H₂O'],
    'P10-55_L5': ['HPO₄²⁻ + OH⁻ → PO₄³⁻ + H₂O'],
    'P10-55_L6': ['NaOH → Na⁺ + OH⁻   (sobra: ya no queda HPO₄²⁻)'],
    'P10-56_L3': ['H₂C₄H₄O₄ + OH⁻ → HC₄H₄O₄⁻ + H₂O'],
    'P10-56_L4': ['2 HC₄H₄O₄⁻ ⇌ H₂C₄H₄O₄ + C₄H₄O₄²⁻'],
    'P10-56_L5': ['HC₄H₄O₄⁻ + OH⁻ → C₄H₄O₄²⁻ + H₂O'],
    'P10-56_L6': ['C₄H₄O₄²⁻ + H₂O ⇌ HC₄H₄O₄⁻ + OH⁻'],
    'P10-57_L3': ['H₂C₂O₄ + OH⁻ → HC₂O₄⁻ + H₂O'],
    'P10-57_L4': ['2 HC₂O₄⁻ ⇌ H₂C₂O₄ + C₂O₄²⁻'],
    'P10-57_L5': ['HC₂O₄⁻ + OH⁻ → C₂O₄²⁻ + H₂O'],
    'P10-57_L6': ['C₂O₄²⁻ + H₂O ⇌ HC₂O₄⁻ + OH⁻'],
    'P10-58_L3': ['(CH₃CH₂)₃N + H₃O⁺ → (CH₃CH₂)₃NH⁺ + H₂O'],
    'P10-58_L4': ['(CH₃CH₂)₃NH⁺ + H₂O ⇌ (CH₃CH₂)₃N + H₃O⁺'],
    'P10-59_L2': ['CH₃COO⁻ + H₂O ⇌ CH₃COOH + OH⁻'],
    'P10-59_L3': ['CH₃COOH + H₂O ⇌ CH₃COO⁻ + H₃O⁺   (ya no queda OH⁻: CH₃COOH y CH₃COO⁻ = tampón)'],
    'P10-60_L3': ['(CH₃)₃NH⁺ + OH⁻ → (CH₃)₃N + H₂O'],
    'P10-60_L4': ['(CH₃)₃N + H₂O ⇌ (CH₃)₃NH⁺ + OH⁻'],
    'P10-60_L5': ['NaOH → Na⁺ + OH⁻   (sobra: ya no queda (CH₃)₃NH⁺)'],
    'P10-61_L2': ['CH₃COO⁻ + H₂O ⇌ CH₃COOH + OH⁻'],
    'P10-61_L3': ['NaOH → Na⁺ + OH⁻   (sobra: ya no queda CH₃COOH)'],
    'P10-62_L2': ['NH₃ + H₃O⁺ → NH₄⁺ + H₂O'],
    'P10-62_L3': ['NH₄⁺ + H₂O ⇌ NH₃ + H₃O⁺'],
    'P10-62_L4': ['HCl + H₂O → H₃O⁺ + Cl⁻   (sobra: ya no queda NH₃)'],
    'P10-63_L3': ['HNO₂ + OH⁻ → NO₂⁻ + H₂O'],
    'P10-63_L4': ['NO₂⁻ + H₂O ⇌ HNO₂ + OH⁻'],
    'P10-63_L5': ['NaOH → Na⁺ + OH⁻   (sobra: ya no queda HNO₂)'],
    'P10-64_L3': ['CH₃CH₂COO⁻ + H₃O⁺ → CH₃CH₂COOH + H₂O'],
    'P10-64_L4': ['CH₃CH₂COOH + H₂O ⇌ CH₃CH₂COO⁻ + H₃O⁺'],
    'P10-64_L5': ['HCl + H₂O → H₃O⁺ + Cl⁻   (sobra: ya no queda CH₃CH₂COO⁻)'],
    'P10-65_L3': ['(HOCH₂)₃CNH₂ + H₃O⁺ → (HOCH₂)₃CNH₃⁺ + H₂O'],
    'P10-65_L4': ['(HOCH₂)₃CNH₃⁺ + H₂O ⇌ (HOCH₂)₃CNH₂ + H₃O⁺'],
    'P10-10_L5': ['NaHCO₃ → Na⁺ + HCO₃⁻  y  Na₂CO₃ → 2 Na⁺ + CO₃²⁻  (al juntarlos NO reaccionan entre sí)',
                  'HCO₃⁻ + H₂O ⇌ CO₃²⁻ + H₃O⁺   (la pareja HCO₃⁻ / CO₃²⁻ = tampón)'],
    'P10-10_comp': ['Vaso 1:  2 HCO₃⁻ ⇌ H₂CO₃ + CO₃²⁻',
                    'Vaso 2:  CO₃²⁻ + H₂O ⇌ HCO₃⁻ + OH⁻',
                    'Vaso 3:  HCO₃⁻ + H₂O ⇌ CO₃²⁻ + H₃O⁺   (tampón)'],
    'P10-18_L2': ['HCOONa → Na⁺ + HCOO⁻', 'HCOO⁻ + H₂O ⇌ HCOOH + OH⁻'],
    'P10-22_L3': ['NaOH → Na⁺ + OH⁻', 'CH₃COOH + OH⁻ → CH₃COO⁻ + H₂O   (hasta que se acaba el CH₃COOH)'],
    'P10-32_L4': ['NaCl → Na⁺ + Cl⁻   (ni el Na⁺ ni el Cl⁻ reaccionan con el agua)'],
    'P10-42_L2': ['NH₃ + NH₄⁺: no reaccionan entre sí (se pasarían el H y quedaría igual)',
                  'NH₄⁺ + H₂O ⇌ NH₃ + H₃O⁺   (la pareja NH₄⁺ / NH₃ = tampón)'],
    'P10-58_L2': ['(CH₃CH₂)₃N + H₂O ⇌ (CH₃CH₂)₃NH⁺ + OH⁻'],
    'P10-64_L2': ['CH₃CH₂COO⁻ + H₂O ⇌ CH₃CH₂COOH + OH⁻'],
    'P10-65_L2': ['(HOCH₂)₃CNH₂ + H₂O ⇌ (HOCH₂)₃CNH₃⁺ + OH⁻'],
    'P10-5a_L2': ['2 HSO₃⁻ ⇌ H₂SO₃ + SO₃²⁻'],
    'P10-6_L2': ['CO₃²⁻ + H₂O ⇌ HCO₃⁻ + OH⁻', 'HCO₃⁻ + H₂O ⇌ H₂CO₃ + OH⁻   (esta casi no pasa)'],
    'P10-9_L2': ['2 HCO₃⁻ ⇌ H₂CO₃ + CO₃²⁻'],
}


def _con_reaccion(svg, lineas):
    if not lineas:
        return svg
    m = re.search(r"viewBox='0 0 (\d+) (\d+)'", svg)
    w, h = int(m.group(1)), int(m.group(2))
    alto = 8 + 26 * len(lineas)
    o = []
    for i, l in enumerate(lineas):
        y = h + 4 + i * 26
        o.append(f"<rect x='16' y='{y}' width='{w-32}' height='22' rx='4' fill='#fff3d6'/>"
                 f"<rect x='16' y='{y}' width='5' height='22' fill='#e8a33a'/>"
                 + t(30, y + 15.5, 'Reacción', 11, 'bold', '#9a5b00', 'start')
                 + t(98, y + 15.5, l, 12.5, 'bold', '#222', 'start'))
    H = h + alto
    svg = svg.replace(f"viewBox='0 0 {w} {h}' width='{w}' height='{h}'", f"viewBox='0 0 {w} {H}' width='{w}' height='{H}'", 1)
    svg = svg.replace(f"<rect width='{w}' height='{h}' fill='white'/>", f"<rect width='{w}' height='{H}' fill='white'/>", 1)
    return svg.replace('</svg>', ''.join(o) + '</svg>')


def _envolver(k, f):
    def g():
        s = f()
        if '<!--vasogrande-->' not in s:
            return s
        if k in RX_MANO:
            lin = RX_MANO[k]
        else:
            val = _VALORANTE.get(k.split('_')[0]) if 'lo que hay en el matraz' in s else None
            if val and re.search(r'V = 0[ :·]', s):
                val = None
            lin = _RX.reacciones(s, val)
        return _con_reaccion(s, lin)
    return g


for _k in list(D):
    if callable(D[_k]):
        D[_k] = _envolver(_k, D[_k])
