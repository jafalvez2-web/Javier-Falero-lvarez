"""Dibujos del Tema 11 (Solubilidad), momento a momento.

Teoría (T_*), dibujos de las preguntas de teoría (Q_*) y una «película» por problema (P11-*):
qué iones hay en el vaso en cada momento y cuánto sólido hay en el fondo.
Uso: build_t11_planteamientos.py los escribe en img/t11_*.svg
"""
import math, random
from lab2 import *
from labspecs_t10 import fig, t, flechita, momento_t, FW, AZ, RO, VE, MO, NA, GR, AM

D = {}
BLANCO, AMAR, GRIS, MARRON = '#f4f4f4', '#f3d34a', '#cfd4d8', '#b5652b'


def _rx(t):
    return max(11, 3 + (3.3 if len(t) <= 7 else 2.85) * len(t))


def ion_i(x, y, t, rol):
    f, s, tc = ION.get(rol, ION['n'])
    fs = 9 if len(t) <= 7 else 8
    return (f"<ellipse cx='{x}' cy='{y}' rx='{_rx(t):.1f}' ry='10' fill='{f}' stroke='{s}' stroke-width='1'/>"
            f"<text x='{x}' y='{y+3.5}' text-anchor='middle' font-size='{fs}' font-weight='bold' fill='{tc}' {FONT}>{esc(t)}</text>")


def _filas(w, items, seed=1):
    """Coloca TODAS las bolitas en filas, cada una con su ancho."""
    bolas = [(s, r) for s, n, r in items for _ in range(n)]
    random.Random(seed).shuffle(bolas)
    filas, fila, ancho = [], [], 0
    for s, r in bolas:
        bw = 2 * _rx(s) + 5
        if fila and ancho + bw > w - 14:
            filas.append(fila); fila, ancho = [], 0
        fila.append((s, r, bw)); ancho += bw
    if fila:
        filas.append(fila)
    return filas


def vaso_p(x, y, w, h, items, pp=None, liq='agua', seed=1):
    """Vaso con iones y, si pp = (texto, color, alto), un sólido en el fondo."""
    hp = pp[2] if pp and len(pp) > 2 else (24 if pp else 0)
    o = [f"<path d='M{x} {y} L{x+4} {y+h-8} Q{x+5} {y+h} {x+14} {y+h} L{x+w-14} {y+h} Q{x+w-5} {y+h} {x+w-4} {y+h-8} L{x+w} {y}' fill='white' stroke='{GLASS}' stroke-width='2.2'/>",
         f"<path d='M{x+3} {y+16} L{x+5} {y+h-8} Q{x+6} {y+h-2} {x+14} {y+h-2} L{x+w-14} {y+h-2} Q{x+w-6} {y+h-2} {x+w-5} {y+h-8} L{x+w-3} {y+16} Z' fill='{LIQ.get(liq, liq)}' opacity='.85'/>"]
    if pp:
        yb = y + h - 3
        o.append(f"<path d='M{x+9} {yb} Q{x+w*.25} {yb-hp*1.1} {x+w/2} {yb-hp} Q{x+w*.75} {yb-hp*1.1} {x+w-9} {yb} Z' fill='{pp[1]}' stroke='#777' stroke-width='1'/>")
        o.append(t(x + w / 2, yb - hp / 2 + 3, pp[0], 9.5, 'bold', '#333'))
    filas = _filas(w, items, seed)
    if filas:
        rnd = random.Random(seed + 7)
        ch = min(23, (h - 26 - hp) / len(filas))
        y0 = y + 20 + ((h - 26 - hp) - ch * len(filas)) / 2
        for j, fila in enumerate(filas):
            ancho = sum(bw for _, _, bw in fila)
            sep = ((w - 14) - ancho) / (len(fila) + 1)
            cx = x + 7 + sep
            for s_, r, bw in fila:
                px = cx + bw / 2 + rnd.uniform(-min(2, sep / 3), min(2, sep / 3))
                py = y0 + ch / 2 + j * ch + rnd.uniform(-1.5, 1.5)
                o.append(ion_i(round(px, 1), round(py, 1), s_, r))
                cx += bw + sep
    return ''.join(o)


def peli(frames, titulo=None, w=None, h=150, etiquetas=None, caja_final=None, color_caja=VE, seed=3, ley=True):
    """frames = [(título, items, [pies], pp)]; pp = (texto, color[, alto]) o None."""
    n = len(frames)
    w = w or {1: 300, 2: 230, 3: 180, 4: 150}[n]
    gap = (FW - 20 - n * w) / max(n - 1, 1)
    o, y0 = [], 10
    if titulo:
        for q, l in enumerate(titulo.split('|')):
            o.append(t(FW / 2, 20 + 16 * q, l, 12, 'bold', MO if q == 0 else '#333'))
        y0 = 16 * len(titulo.split('|')) + 10
    top = y0 + 40
    def _hp(fr):
        pp = fr[3] if len(fr) > 3 else None
        return pp[2] if pp and len(pp) > 2 else (24 if pp else 0)
    h = max([h] + [len(_filas(w, fr[1], seed + i)) * 23 + 30 + _hp(fr) for i, fr in enumerate(frames)])
    for i, fr in enumerate(frames):
        tit, items, pies = fr[:3]
        pp = fr[3] if len(fr) > 3 else None
        x = 10 + i * (w + gap)
        o.append(momento_t(x, top - 24, i + 1, tit, 11 if len(tit) > 22 else 11.5))
        o.append(vaso_p(x, top, w, h, items, pp, seed=seed + i))
        for q, l in enumerate(pies):
            o.append(t(x + w / 2, top + h + 18 + q * 15, l, 10.5, 'bold' if q == 0 else 'normal', MO if q == 0 else '#222'))
        if i < n - 1:
            ax = x + w + 5
            o.append(flechita(ax, top + h / 2, ax + gap - 10, top + h / 2))
            if etiquetas and etiquetas[i]:
                ls = etiquetas[i].split('|')
                if any(len(l) * 0.64 * 8 > gap + 2 for l in ls):
                    ls = [p.strip() for l in ls for p in (l.replace('→', '→|').split('|') if '→' in l else [l]) if p.strip()]
                if any(len(l) * 0.64 * 8 > gap + 2 for l in ls):
                    ls = [x for l in ls for x in (l.replace(' + ', ' +|').split('|') if len(l) * 0.64 * 8 > gap + 2 else [l])]
                fs = 10
                while fs > 7 and any(len(l) * 0.64 * fs > gap + 2 for l in ls):
                    fs -= 0.5
                for q, l in enumerate(ls):
                    o.append(t(ax + (gap - 5) / 2, top + h / 2 - 10 - (fs + 3) * (len(ls) - 1 - q), l, fs, 'bold', MO))
    yb = top + h + 14 + 15 * max(len(f[2]) for f in frames)
    if ley:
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


def escala_log(x, y, w, lo, hi, marcas, titulo, eje, zonas=()):
    """Eje logarítmico horizontal de 10^lo a 10^hi. marcas = [(valor, 'texto|texto', color, arriba)]; zonas = [(v1, v2, color, texto)]"""
    def X(v):
        return x + (math.log10(v) - lo) / (hi - lo) * w
    o = [t(x + w / 2, y - 62, titulo, 12, 'bold', MO)]
    for v1, v2, col, txt in zonas:
        o.append(f"<rect x='{X(v1):.1f}' y='{y-14}' width='{X(v2)-X(v1):.1f}' height='28' fill='{col}' opacity='.35'/>")
        o.append(t((X(v1) + X(v2)) / 2, y - 20, txt, 9.5, 'bold', '#333'))
    o.append(f"<line x1='{x}' y1='{y}' x2='{x+w}' y2='{y}' stroke='#444' stroke-width='1.6' marker-end='url(#pta)'/>")
    paso = max(1, math.ceil((hi - lo) / 16))
    for e in range(int(math.ceil(lo)), int(hi) + 1):
        if (e - hi) % paso:
            continue
        xx = X(10 ** e)
        o.append(f"<line x1='{xx:.1f}' y1='{y-4}' x2='{xx:.1f}' y2='{y+4}' stroke='#444'/>")
        o.append(texto(xx, y + 30, '10' + ''.join('⁻¹²³⁴⁵⁶⁷⁸⁹⁰'['-1234567890'.index(c)] for c in str(e)), 9, 'normal', '#555'))
    o.append(t(x + w, y + 46, eje, 10.5, 'bold', '#444', 'end'))
    for v, txt, col, arriba in marcas:
        xx = X(v)
        o.append(f"<circle cx='{xx:.1f}' cy='{y}' r='5' fill='{col}' stroke='#333'/>")
        ls = txt.split('|')
        for q, l in enumerate(ls):
            yy = (y - 20 - 13 * (len(ls) - 1 - q)) if arriba else (y + 58 + 13 * q)
            o.append(t(xx, yy, l, 10, 'bold' if q == 0 else 'normal', col if q == 0 else '#333'))
    return ''.join(o)


def escala_ph(x, y, w, marcas, titulo, zonas=()):
    def X(p):
        return x + p / 14 * w
    o = [t(x + w / 2, y - 66, titulo, 12, 'bold', MO)]
    for i in range(140):
        p = i / 10
        r = int(230 - 120 * p / 14); g = int(80 + 100 * (1 - abs(p - 7) / 7)); b = int(60 + 150 * p / 14)
        o.append(f"<rect x='{X(p):.1f}' y='{y-8}' width='{w/140+.6:.1f}' height='16' fill='rgb({r},{g},{b})' opacity='.55'/>")
    for z in zonas:
        o.append(f"<rect x='{X(z[0]):.1f}' y='{y-14}' width='{X(z[1])-X(z[0]):.1f}' height='28' fill='{z[2]}' opacity='.45'/>")
        o.append(t((X(z[0]) + X(z[1])) / 2, y + 40, z[3], 10, 'bold', '#333'))
    for p in range(0, 15, 2):
        o.append(t(X(p), y + 24, str(p), 9.5, 'normal', '#444'))
    for p, txt, col, arriba in marcas:
        o.append(f"<line x1='{X(p):.1f}' y1='{y-14}' x2='{X(p):.1f}' y2='{y+14}' stroke='{col}' stroke-width='2.4'/>")
        ls = txt.split('|')
        for q, l in enumerate(ls):
            yy = (y - 22 - (18 if arriba == 2 else 0) - 13 * (len(ls) - 1 - q)) if arriba else (y + 58 + 13 * q)
            o.append(t(X(p), yy, l, 10, 'bold' if q == 0 else 'normal', col if q == 0 else '#333'))
    return ''.join(o)


# ======================================================================== TEORÍA
D['T_kps'] = P([('Echo CaSO₄ sólido', [], ['solo el sólido'], ('CaSO₄ (s)', BLANCO, 34)),
                ('Se van soltando iones', [('Ca²⁺', 3, 'p'), ('SO₄²⁻', 3, 'p')], ['salen iones del cristal'], ('CaSO₄ (s)', BLANCO, 28)),
                ('Saturada (equilibrio)', [('Ca²⁺', 6, 'p'), ('SO₄²⁻', 6, 'p')], ['salen tantos como vuelven', 'Kps = [Ca²⁺]·[SO₄²⁻]'], ('CaSO₄ (s)', BLANCO, 22))],
               titulo='CaSO₄ (s) ⇌ Ca²⁺ (ac) + SO₄²⁻ (ac) · Kps = 9,1·10⁻⁶ a 25 °C (diap. 3-4)', etiquetas=['agito', 'espero'],
               caja_final=['El sólido NO entra en la Kps (es un sólido puro, como en el Tema 9).',
                           'Kps solo vale si queda sólido en el fondo: la disolución está SATURADA.'])


def T_s():
    o = [t(FW / 2, 20, 'De Kps a solubilidad s: depende de la fórmula (diap. 5-6)', 12.5, 'bold', MO)]
    for k, (tit, its, cuenta, res) in enumerate((('AgCl (s) ⇌ Ag⁺ + Cl⁻', [('Ag⁺', 4, 'p'), ('Cl⁻', 4, 'p')], 'Kps = s · s = s²', 's = √Kps = 1,3·10⁻⁵ M'),
                                                  ('Ag₂CrO₄ (s) ⇌ 2 Ag⁺ + CrO₄²⁻', [('Ag⁺', 8, 'p'), ('CrO₄²⁻', 4, 'p')], 'Kps = (2s)² · s = 4s³', 's = ∛(Kps/4) = 6,5·10⁻⁵ M'))):
        x = 40 + k * 350
        o.append(t(x + 140, 52, tit, 12, 'bold', '#333'))
        o.append(vaso_p(x + 40, 66, 200, 150, its, (tit.split(' ')[0], BLANCO if k == 0 else AMAR), seed=4 + k))
        o.append(t(x + 140, 240, 'se disuelven s mol/L de sólido →', 10.5, 'normal', '#333'))
        o.append(t(x + 140, 256, ('s de Ag⁺ y s de Cl⁻' if k == 0 else '2s de Ag⁺ y s de CrO₄²⁻'), 10.5, 'bold', MO))
        o.append(t(x + 140, 276, cuenta, 12, 'bold', '#222'))
        o.append(t(x + 140, 296, res, 12, 'bold', VE))
    o.append(caja(30, 312, 660, 62, ['Kps(AgCl) = 1,8·10⁻¹⁰ es MAYOR que Kps(Ag₂CrO₄) = 1,1·10⁻¹², ¡pero el Ag₂CrO₄ es MÁS soluble!',
                                     'Comparar Kps solo vale con la MISMA fórmula (MX con MX). Si no, calcula s.'], RO, '#fdf2f2'))
    return fig(386, ''.join(o))


D['T_s'] = T_s

D['T_comun'] = P([('Ag₂CrO₄ en agua', [('Ag⁺', 6, 'p'), ('CrO₄²⁻', 3, 'p')], ['s = 6,5·10⁻⁵ M'], ('Ag₂CrO₄', AMAR, 20)),
                  ('Echo K₂CrO₄', [('Ag⁺', 6, 'r'), ('CrO₄²⁻', 9, 'r'), ('K⁺', 6, 'e')], ['Q > Kps', '← vuelve a precipitar'], ('Ag₂CrO₄', AMAR, 20)),
                  ('Nuevo equilibrio', [('Ag⁺', 1, 'p'), ('CrO₄²⁻', 7, 'x'), ('K⁺', 6, 'e')], ['casi no queda Ag⁺:', 's mucho más pequeña'], ('Ag₂CrO₄', AMAR, 34))],
                 titulo='Efecto del ion común: un ion que YA está en el equilibrio baja la solubilidad (diap. 7)', etiquetas=['+ CrO₄²⁻', ''],
                 caja_final=['Le Châtelier (Tema 9): echo un producto (CrO₄²⁻) → el equilibrio va a la izquierda → más sólido.'])


def T_salino():
    o = [t(FW / 2, 20, 'Ion común frente a efecto salino (diap. 8): solubilidad del Ag₂CrO₄', 12.5, 'bold', MO)]
    x0, y0, w, h = 90, 250, 330, 190
    o.append(f"<line x1='{x0}' y1='{y0}' x2='{x0+w}' y2='{y0}' stroke='#444' stroke-width='1.5' marker-end='url(#pta)'/>")
    o.append(f"<line x1='{x0}' y1='{y0}' x2='{x0}' y2='{y0-h}' stroke='#444' stroke-width='1.5' marker-end='url(#pta)'/>")
    o.append(t(x0 + w, y0 + 18, 'concentración de la sal añadida', 10.5, 'bold', '#444', 'end'))
    o.append(t(x0 + 6, y0 - h - 6, 'solubilidad del Ag₂CrO₄', 10.5, 'bold', '#444', 'start'))
    s0 = y0 - 95
    up = ' '.join(f"{x0+i*w/40:.1f},{s0-60*(1-math.exp(-i/9)):.1f}" for i in range(41))
    dn = ' '.join(f"{x0+i*w/40:.1f},{s0+85*(1-math.exp(-i/4)):.1f}" for i in range(41))
    o.append(f"<polyline points='{up}' fill='none' stroke='{VE}' stroke-width='3'/>")
    o.append(f"<polyline points='{dn}' fill='none' stroke='{RO}' stroke-width='3'/>")
    o.append(t(x0 + w - 10, s0 - 66, 'KNO₃: efecto salino (sube)', 11, 'bold', VE, 'end'))
    o.append(t(x0 + w - 10, s0 + 74, 'K₂CrO₄: ion común (baja mucho)', 11, 'bold', RO, 'end'))
    o.append(caja(450, 50, 250, 200, ['¿Por qué sube con KNO₃?', 'Muchos iones alrededor →', 'cada Ag⁺ y CrO₄²⁻ va «frenado»', '(atmósfera iónica, Tema 8):', 'su actividad a = γ·[ ] baja.', 'Kps = a(Ag⁺)²·a(CrO₄²⁻)', '→ para cumplirla hacen falta', 'MÁS iones disueltos: s sube.'], MO))
    o.append(caja(30, 275, 660, 44, ['El ion común es MUCHO más fuerte que el salino. En los problemas: γ = 1 y Kps = [ ]·[ ].'], VE, '#f2fbf2'))
    return fig(332, ''.join(o))


D['T_salino'] = T_salino

D['T_Q'] = P([('Q < Kps', [('Ag⁺', 2, 'p'), ('I⁻', 2, 'p')], ['NO saturada', 'no precipita (cabe más)']),
              ('Q = Kps', [('Ag⁺', 4, 'p'), ('I⁻', 4, 'p')], ['SATURADA', 'justo en el límite'], ('AgI', AMAR, 10)),
              ('Q > Kps', [('Ag⁺', 3, 'r'), ('I⁻', 3, 'r')], ['SOBRESATURADA', 'precipita lo que sobra'], ('AgI', AMAR, 34))],
             titulo='El producto iónico Q dice si precipita (diap. 10-11): Q = [Ag⁺]·[I⁻] con lo que hay AHORA',
             caja_final=['Ejemplo de la diapositiva 11: [Ag⁺] = 0,010 M e [I⁻] = 0,015 M → Q = 1,5·10⁻⁴ ≫ Kps = 8,5·10⁻¹⁷ → precipita AgI.',
                         'Precipitación COMPLETA (cuantitativa): queda en disolución menos del 0,1 % del ion (diap. 10).'])


def T_fracc():
    o = [escala_log(60, 120, 600, -12, -5, [(2.8e-11, 'empieza PbCrO₄', AMAR.replace('f3d34a', 'b08d00'), True),
                                            (1.6e-6, 'empieza PbSO₄', AZ, True), (2.8e-8, '99,9 % del CrO₄²⁻|ya precipitado', VE, False)],
                     'Precipitación fraccionada (diap. 10): echo Pb²⁺ poco a poco a CrO₄²⁻ y SO₄²⁻ (0,010 M cada uno)', '[Pb²⁺] añadido (M) →',
                     zonas=[(2.8e-8, 1.6e-6, '#bfe6c8', 'ventana: separo')])]
    o.append(caja(30, 210, 660, 62, ['Precipita PRIMERO el que necesita MENOS reactivo (aquí, menos Pb²⁺).',
                                     'Se separan si el primero está ya completo (99,9 %) ANTES de que empiece el segundo.'], MO))
    return fig(284, ''.join(o))


D['T_fracc'] = T_fracc

D['T_ph'] = P([('Mg(OH)₂ en agua', [('Mg²⁺', 1, 'p'), ('OH⁻', 2, 'p')], ['casi no se disuelve', 'Kps = 1,8·10⁻¹¹'], ('Mg(OH)₂', BLANCO, 34)),
               ('Echo ácido (H₃O⁺)', [('Mg²⁺', 1, 'p'), ('OH⁻', 2, 'r'), ('H₃O⁺', 5, 'r'), ('Cl⁻', 5, 'e')], ['el H₃O⁺ se come el OH⁻', '→ agua'], ('Mg(OH)₂', BLANCO, 34)),
               ('Se disuelve todo', [('Mg²⁺', 4, 'p'), ('Cl⁻', 5, 'e'), ('H₃O⁺', 1, 'x')], ['al quitar OH⁻ el equilibrio', 'va a la derecha →'])],
              titulo='Solubilidad y pH (diap. 12): si el anión es OH⁻ (o una base), el ácido lo disuelve',
              etiquetas=['+ HCl', ''],
              caja_final=['Mg(OH)₂ + 2 H₃O⁺ → Mg²⁺ + 4 H₂O · K = Kps/Kw² = 1,8·10¹⁷: enorme → en ácido es MUY soluble.',
                          'Hidróxidos: precipitan al SUBIR el pH (más OH⁻) y se disuelven al BAJARLO.'])


def T_hidrox():
    o = [escala_ph(40, 110, 640, [(2.68, 'Fe(OH)₃', RO, True), (7.83, 'Cd(OH)₂', NA, True), (8.13, 'Zn(OH)₂', AZ, False), (9.43, 'Mg(OH)₂', VE, True)],
                   'pH al que EMPIEZA a precipitar cada hidróxido (iones 0,010 M) · de los problemas')]
    o.append(caja(30, 200, 660, 62, ['Cada hidróxido necesita su [OH⁻]: [OH⁻] = (Kps/[Mⁿ⁺])^(1/n) → pOH → pH = 14 − pOH.',
                                     'Ajustando el pH (con un tampón) precipito uno y dejo el otro disuelto: así se separan.'], MO))
    return fig(274, ''.join(o))


D['T_hidrox'] = T_hidrox


# ======================================================================== PROBLEMAS
# ---------------- Tipo A
D['P11-1'] = P([('K₂CrO₄ 1·10⁻⁴ M (1 L)', [('CrO₄²⁻', 4, 'r'), ('K⁺', 8, 'e')], ['0,10 mmol de CrO₄²⁻']),
                ('Echo BaCl₂ gota a gota', [('CrO₄²⁻', 4, 'r'), ('K⁺', 8, 'e'), ('Ba²⁺', 1, 'r'), ('Cl⁻', 2, 'e')], ['Q < Kps', 'todavía no precipita']),
                ('Justo Q = Kps', [('CrO₄²⁻', 4, 'r'), ('K⁺', 8, 'e'), ('Ba²⁺', 2, 'r'), ('Cl⁻', 4, 'e')], ['[Ba²⁺] = 1,6·10⁻⁶ M', 'aparece el primer cristal'], ('BaCrO₄', AMAR, 8))],
               titulo='P11-1 · ¿Cuánto Ba²⁺ hace falta para que EMPIECE a precipitar BaCrO₄?', etiquetas=['+ Ba²⁺', '+ Ba²⁺'],
               caja_final=['«Empieza a precipitar» = Q = Kps justo · el CrO₄²⁻ casi no se ha gastado: sigue siendo 1·10⁻⁴ M.'])


def _mezcla(num, tit, nAg, nCr, V, sobra, fin, pp_alto, caja_txt):
    ag, cr = max(1, round(nAg * 10)), max(1, round(nCr * 10))
    return P([('Mezclo', [('Ag⁺', ag, 'r'), ('CrO₄²⁻', cr, 'r'), ('K⁺', 2 * cr, 'e'), ('NO₃⁻', ag, 'e')], [f'{nAg:.1f} mmol Ag⁺ · {nCr:.1f} mmol CrO₄²⁻'.replace('.', ','), 'Q ≫ Kps: precipita']),
              ('Reacciona «todo»', [('K⁺', 2 * cr, 'e'), ('NO₃⁻', ag, 'e')] + sobra, ['2 Ag⁺ + CrO₄²⁻ → Ag₂CrO₄', 'se acaba el que falta'], ('Ag₂CrO₄', AMAR, pp_alto)),
              ('Equilibrio', [('K⁺', 2 * cr, 'e'), ('NO₃⁻', ag, 'e')] + sobra, fin, ('Ag₂CrO₄', AMAR, pp_alto))],
             titulo=f'{num} · {tit}', etiquetas=['precipita', 'se redisuelve|un poquito'], caja_final=caja_txt)


D['P11-2'] = _mezcla('P11-2', '20 mL AgNO₃ 0,0100 M + 20 mL K₂CrO₄ 0,0100 M + 60 mL de agua', .2, .2, 100, [('CrO₄²⁻', 1, 'x')],
                     ['sobra CrO₄²⁻ 0,00100 M', '[Ag⁺] = √(Kps/0,00100)'], 14,
                     ['Primero: reacción «completa» (como un reactivo limitante). Después: el que sobra fija al otro con la Kps.'])
D['P11-3'] = _mezcla('P11-3', '40 mL AgNO₃ 0,0100 M + 10 mL K₂CrO₄ 0,0100 M', .4, .1, 50, [('Ag⁺', 2, 'x')],
                     ['sobra Ag⁺ 0,0040 M', '[CrO₄²⁻] = Kps/0,0040²'], 10,
                     ['Ahora el que sobra es el Ag⁺: él fija el CrO₄²⁻ con la Kps.'])
D['P11-4'] = _mezcla('P11-4', '25 mL K₂CrO₄ 0,100 M + 10 mL AgNO₃ 0,250 M', 2.5, 2.5, 35, [('CrO₄²⁻', 4, 'x')],
                     ['sobra CrO₄²⁻ 0,0357 M', '0,415 g de Ag₂CrO₄'], 30,
                     ['Mismos mmol (2,5 y 2,5), pero la reacción es 2:1 → el Ag⁺ se acaba primero y sobra la mitad del CrO₄²⁻.'])

D['P11-5'] = P([('1,000 g en 1 L de agua', [('Pb²⁺', 1, 'p'), ('CrO₄²⁻', 1, 'p')], ['se disuelven 5,3·10⁻⁷ mol', '¡casi todo sigue sólido!'], ('PbCrO₄', AMAR, 30)),
                ('¿Cuánta agua hace falta?', [('Pb²⁺', 4, 'p'), ('CrO₄²⁻', 4, 'p')], ['1 L disuelve s mol', '3,09·10⁻³ mol / s = 5800 L'], ('PbCrO₄', AMAR, 6))],
               titulo='P11-5 · Disolver 1,000 g de PbCrO₄ en agua (Kps = 2,8·10⁻¹³)', etiquetas=['más y más agua'],
               caja_final=['s = √Kps = 5,3·10⁻⁷ M: cada litro de agua disuelve solo 5,3·10⁻⁷ mol → hacen falta ≈ 5800 L.'])

D['P11-6'] = P([('Agua con 200 ppm de PbI₂', [('Pb²⁺', 2, 'p'), ('I⁻', 4, 'p')], ['4,34·10⁻⁴ M', 'no saturada (Q < Kps)']),
                ('Evaporo agua', [('Pb²⁺', 3, 'p'), ('I⁻', 6, 'p')], ['los iones se concentran', 'Q va subiendo']),
                ('Justo saturada', [('Pb²⁺', 4, 'p'), ('I⁻', 8, 'p')], ['c = s = 1,21·10⁻³ M', 'he evaporado el 64 %'], ('PbI₂', AMAR, 8))],
               titulo='P11-6 · ¿Cuánta agua hay que evaporar para que empiece a precipitar el PbI₂?', etiquetas=['calor', 'calor'],
               caja_final=['Los moles de PbI₂ no cambian: lo que baja es el volumen. Precipita cuando c llega a s = ∛(Kps/4).'])

D['P11-7'] = P([('Ca + H₂SO₄ (exceso)', [('H₃O⁺', 6, 'r'), ('SO₄²⁻', 3, 'r')], ['25,0 mmol H₂SO₄', '+ 1,25 g de Ca impuro'], ('Ca', GRIS, 14)),
                ('Reacciona el Ca', [('H₃O⁺', 2, 'x'), ('SO₄²⁻', 3, 'x')], ['Ca + H₂SO₄ → CaSO₄ + H₂', 'sobran 8,35 mmol H₂SO₄'], ('CaSO₄', BLANCO, 24)),
                ('Equilibrio de solubilidad', [('H₃O⁺', 2, 'x'), ('SO₄²⁻', 3, 'x'), ('Ca²⁺', 1, 'p')], ['[SO₄²⁻] = 0,0835 M (ion común)', '[Ca²⁺] = Kps/0,0835'], ('CaSO₄', BLANCO, 24))],
               titulo='P11-7 · El sulfato que sobra del ácido es un ION COMÚN para el CaSO₄', etiquetas=['reacciona', ''],
               caja_final=['En agua pura, [Ca²⁺] = √Kps = 6,1·10⁻³ M; con el SO₄²⁻ del ácido baja a 4,4·10⁻⁴ M (14 veces menos).'])

# ---------------- Tipo B
D['P11-8'] = P([('CrO₄²⁻ y SO₄²⁻ (0,010 M)', [('CrO₄²⁻', 4, 'r'), ('SO₄²⁻', 4, 'r'), ('K⁺', 8, 'e')], ['echo Pb²⁺ poco a poco']),
                ('Precipita PbCrO₄', [('CrO₄²⁻', 1, 'r'), ('SO₄²⁻', 4, 'r'), ('K⁺', 8, 'e'), ('NO₃⁻', 3, 'e')], ['necesita solo', '[Pb²⁺] = 2,8·10⁻¹¹ M'], ('PbCrO₄', AMAR, 22)),
                ('Empieza PbSO₄', [('SO₄²⁻', 4, 'r'), ('K⁺', 8, 'e'), ('NO₃⁻', 4, 'e')], ['[Pb²⁺] = 1,6·10⁻⁶ M', 'queda 0,0018 % de CrO₄²⁻'], ('PbCrO₄', AMAR, 28))],
               titulo='P11-8 · Precipitación fraccionada de CrO₄²⁻ y SO₄²⁻ con Pb²⁺', etiquetas=['+ Pb²⁺', '+ más Pb²⁺'],
               caja_final=['Cuando empieza el 2.º, del 1.º queda 0,0018 % < 0,1 % → separación eficaz.'])


def P9():
    o = [escala_log(60, 110, 600, -16, -2, [(8.3e-15, 'Ag⁺ empieza', RO, True), (1.1e-11, 'Cu⁺ empieza|(Ag⁺ queda 0,075 %)', AZ, True),
                                            (8.4e-4, 'Pb²⁺ empieza|(Cu⁺ queda 1·10⁻⁶ %)', VE, True), (8.3e-12, '99,9 % Ag⁺', RO, False), (1.1e-8, '99,9 % Cu⁺', AZ, False)],
                     'P11-9 · Cu⁺, Pb²⁺ y Ag⁺ (0,010 M cada uno) + I⁻ poco a poco', '[I⁻] (M) →')]
    o.append(caja(30, 220, 660, 46, ['Orden: AgI → CuI → PbI₂. Cada uno está completo (< 0,1 %) antes de que empiece el siguiente: SÍ se separan.'], VE, '#f2fbf2'))
    return fig(278, ''.join(o))


D['P11-9'] = P9


def P10():
    o = [escala_log(60, 110, 600, -13, -8, [(2.8e-12, 'PbCrO₄ empieza', AMAR.replace('f3d34a', 'b08d00'), True), (1.1e-10, 'Ag₂CrO₄ empieza', RO, True),
                                            (2.8e-10, '99,9 % del Pb²⁺', VE, False)],
                     'P11-10 · Ag⁺ y Pb²⁺ (0,100 M cada uno) + CrO₄²⁻ poco a poco', '[CrO₄²⁻] (M) →')]
    o.append(caja(30, 220, 660, 46, ['Cuando empieza el Ag₂CrO₄ todavía queda el 2,5 % del Pb²⁺ (> 0,1 %): NO se separan.'], RO, '#fdf2f2'))
    return fig(278, ''.join(o))


D['P11-10'] = P10

# ---------------- Tipo C
D['P11-11'] = P([('FeCl₂ 1,0·10⁻⁴ M', [('Fe²⁺', 2, 'r'), ('Cl⁻', 4, 'e')], ['100 mL']),
                 ('Echo la base B', [('Fe²⁺', 2, 'r'), ('Cl⁻', 4, 'e'), ('B', 3, 'n'), ('BH⁺', 1, 'p'), ('OH⁻', 1, 'r')], ['B + H₂O ⇌ BH⁺ + OH⁻', 'sale algo de OH⁻']),
                 ('Justo Q = Kps', [('Fe²⁺', 2, 'r'), ('Cl⁻', 4, 'e'), ('B', 3, 'n'), ('BH⁺', 2, 'p'), ('OH⁻', 2, 'r')], ['[OH⁻] = 1,26·10⁻⁵ M', 'aparece Fe(OH)₂'], ('Fe(OH)₂', '#c9d9b8', 8))],
                titulo='P11-11 · ¿Cuánta base débil para que EMPIECE a precipitar Fe(OH)₂?', etiquetas=['+ B', '+ B'],
                caja_final=['Kps → [OH⁻] que hace falta → con Kb, cuánta B da ese OH⁻ → microlitros.'])

D['P11-12'] = P([('Al³⁺ 0,075 M + CH₃COOH 1,00 M', [('Al³⁺', 3, 'r'), ('CH₃COOH', 5, 'n'), ('H₃O⁺', 1, 'p')], ['pH ≈ 2,4: no precipita']),
                 ('Echo CH₃COONa', [('Al³⁺', 3, 'r'), ('CH₃COOH', 5, 'n'), ('CH₃COO⁻', 2, 'p'), ('Na⁺', 2, 'e')], ['tampón CH₃COOH/CH₃COO⁻', 'el pH sube']),
                 ('Justo pH = 3,41', [('Al³⁺', 3, 'r'), ('CH₃COOH', 5, 'n'), ('CH₃COO⁻', 3, 'p'), ('Na⁺', 3, 'e')], ['[CH₃COO⁻] = 0,047 M', 'empieza Al(OH)₃'], ('Al(OH)₃', BLANCO, 8))],
                titulo='P11-12 · ¿Cuánto acetato puedo echar antes de que precipite Al(OH)₃?', etiquetas=['+ CH₃COO⁻', '+ CH₃COO⁻'],
                caja_final=['Kps → [OH⁻] máximo → pH máximo (3,41) → Henderson-Hasselbalch → [CH₃COO⁻] máximo → 0,96 g.'])


def _cdmg(num, caja_txt):
    def f():
        o = [escala_ph(40, 110, 640, [(7.83, 'Cd(OH)₂ empieza', NA, 2), (9.33, 'Cd 99,9 %', VE, False), (9.43, 'Mg(OH)₂ empieza', AZ, True)],
                       f'{num} · Cd²⁺ y Mg²⁺ (0,0100 M): ¿a qué pH precipito uno sin el otro?', zonas=[(9.33, 9.43, '#2e7d32', '')])]
        o.append(caja(30, 200, 660, 20 + 17 * len(caja_txt), caja_txt, MO))
        return fig(222 + 17 * len(caja_txt), ''.join(o))
    return f


D['P11-13'] = _cdmg('P11-13', ['Subo el pH justo hasta antes de que empiece el Mg(OH)₂: pH 9,43. Ahí del Cd²⁺ queda solo un 0,063 %.',
                                'Ese pH lo fijo con un tampón NH₃/NH₄⁺ (pKa 9,26): 597 mL de NH₃ + 403 mL de NH₄Cl.'])
D['P11-18'] = _cdmg('P11-18', ['Subo el pH justo hasta antes de que empiece el Mg(OH)₂: pH 9,4. Ahí del Cd²⁺ queda solo un 0,06 %.'])

D['P11-14'] = P([('Tampón CH₃COOH 0,100 / CH₃COO⁻ 0,500', [('CH₃COOH', 2, 'n'), ('CH₃COO⁻', 6, 'p'), ('Na⁺', 6, 'e')], ['pH = 5,44', '[OH⁻] = 2,7·10⁻⁹ M']),
                 ('Echo Mn(OH)₂', [('CH₃COOH', 2, 'n'), ('CH₃COO⁻', 6, 'p'), ('Na⁺', 6, 'e')], ['¿cuánto se disuelve?'], ('Mn(OH)₂', '#e8d9c8', 22)),
                 ('Se disuelve todo', [('CH₃COOH', 2, 'n'), ('CH₃COO⁻', 6, 'p'), ('Na⁺', 6, 'e'), ('Mn²⁺', 3, 'p')], ['s = Kps/[OH⁻]² = 2,5·10⁴ M', '¡no hay límite real!'])],
                titulo='P11-14 · Mn(OH)₂ en un tampón ácido', etiquetas=['+ Mn(OH)₂', ''],
                caja_final=['Con tan poco OH⁻, el Mn(OH)₂ «podría» disolverse 2,5·10⁴ M: en la práctica, se disuelve todo.'])


def P15():
    o = [escala_ph(40, 110, 640, [(7.43, 'pH máximo 7,4', RO, True)], 'P11-15 · Cu²⁺ (0,40 ppm de CuSO₄) en la piscina: ¿hasta qué pH no precipita Cu(OH)₂?',
                   zonas=[(0, 7.43, '#bfe6c8', 'no precipita'), (7.43, 14, '#f7c7c7', 'precipita Cu(OH)₂')])]
    o.append(caja(30, 200, 660, 62, ['[Cu²⁺] = 2,5·10⁻⁶ M → [OH⁻] máx = √(Kps/[Cu²⁺]) = 2,7·10⁻⁷ M → pH 7,4.',
                                     'Con 1 mL de NaOH 0,01 M en 5 L: [OH⁻] = 2·10⁻⁶ M → Q = 1·10⁻¹⁷ > Kps → precipita.'], MO))
    return fig(274, ''.join(o))


D['P11-15'] = P15

D['P11-16'] = P([('MgCl₂ 0,010 + NH₃ 0,05', [('Mg²⁺', 2, 'r'), ('Cl⁻', 4, 'e'), ('NH₃', 5, 'n'), ('OH⁻', 2, 'r')], ['[OH⁻] = 9,5·10⁻⁴ M', '¡precipitaría Mg(OH)₂!']),
                 ('Echo HCl', [('Mg²⁺', 2, 'r'), ('Cl⁻', 6, 'e'), ('NH₃', 3, 'n'), ('NH₄⁺', 2, 'p')], ['NH₃ + H₃O⁺ → NH₄⁺', 'tampón NH₃/NH₄⁺']),
                 ('[OH⁻] = 4,2·10⁻⁵ M', [('Mg²⁺', 2, 'r'), ('Cl⁻', 6, 'e'), ('NH₃', 3, 'n'), ('NH₄⁺', 2, 'p')], ['justo Q = Kps', '15 mmol de HCl → 1,25 mL'])],
                titulo='P11-16 · ¿Cuánto HCl para que el NH₃ no precipite el Mg(OH)₂?', etiquetas=['+ HCl', ''],
                caja_final=['El HCl convierte parte del NH₃ en NH₄⁺: el tampón baja el [OH⁻] hasta el máximo que permite la Kps.'])

D['P11-17'] = P([('MgCl₂ + NH₃ (500 mL)', [('Mg²⁺', 2, 'r'), ('Cl⁻', 4, 'e'), ('NH₃', 5, 'n'), ('OH⁻', 2, 'r')], ['Mg²⁺ 0,030 M · NH₃ 0,105 M', 'precipitaría Mg(OH)₂']),
                 ('Echo (NH₄)₂SO₄', [('Mg²⁺', 2, 'r'), ('Cl⁻', 4, 'e'), ('NH₃', 5, 'n'), ('NH₄⁺', 4, 'p'), ('SO₄²⁻', 2, 'e')], ['tampón NH₃/NH₄⁺', 'el [OH⁻] baja']),
                 ('[OH⁻] = 2,45·10⁻⁵ M', [('Mg²⁺', 2, 'r'), ('Cl⁻', 4, 'e'), ('NH₃', 5, 'n'), ('NH₄⁺', 4, 'p'), ('SO₄²⁻', 2, 'e')], ['justo Q = Kps', '[NH₄⁺] = 0,078 M'])],
                titulo='P11-17 · ¿Cuánto (NH₄)₂SO₄ para que no precipite el Mg(OH)₂?', etiquetas=['+ NH₄⁺', ''],
                caja_final=['Ojo: cada (NH₄)₂SO₄ da DOS NH₄⁺ → moles de sal = moles de NH₄⁺ / 2.'])


def P19():
    o = [escala_ph(40, 110, 640, [(2.68, 'Fe(OH)₃ empieza', RO, True), (3.68, 'Fe 99,9 %', VE, False), (8.13, 'Zn(OH)₂ empieza', AZ, True)],
                   'P11-19 · Fe³⁺ y Zn²⁺ (0,010 M): el intervalo de pH para separarlos', zonas=[(3.68, 8.13, '#bfe6c8', 'separo: Fe(OH)₃ sólido, Zn²⁺ disuelto')])]
    o.append(caja(30, 200, 660, 62, ['El profesor da «entre 2,68 y 8,13» (desde que EMPIEZA el Fe hasta que empieza el Zn).',
                                     '⚠️ Para que el Fe³⁺ esté COMPLETO (99,9 %) hace falta pH ≥ 3,68: el intervalo útil es 3,68-8,13.'], MO))
    return fig(274, ''.join(o))


D['P11-19'] = P19

# ---------------- Tipo D
D['P11-20'] = P([('NaHCO₃ 0,100 M', [('HCO₃⁻', 8, 'n'), ('Na⁺', 8, 'e'), ('CO₃²⁻', 1, 'r')], ['anfótero: pH 8,35', '[CO₃²⁻] = 1,0·10⁻³ M']),
                 ('Echo CdCl₂', [('HCO₃⁻', 8, 'n'), ('Na⁺', 8, 'e'), ('CO₃²⁻', 1, 'r'), ('Cd²⁺', 1, 'r'), ('Cl⁻', 2, 'e')], ['Q = [Cd²⁺]·[CO₃²⁻]']),
                 ('Justo Q = Kps', [('HCO₃⁻', 8, 'n'), ('Na⁺', 8, 'e'), ('CO₃²⁻', 1, 'r'), ('Cd²⁺', 1, 'r'), ('Cl⁻', 2, 'e')], ['[Cd²⁺] = 5,0·10⁻⁵ M', '≈ 9,3 mg de CdCl₂'], ('CdCO₃', BLANCO, 8))],
                titulo='P11-20 · ¿Cuánto Cd²⁺ cabe en NaHCO₃ antes de que precipite CdCO₃?', etiquetas=['+ Cd²⁺', '+ Cd²⁺'],
                caja_final=['El CO₃²⁻ libre NO es 0,100 M: solo una pequeña parte del HCO₃⁻ está como CO₃²⁻ (lo dice el pH y la Ka2).'])

D['P11-21'] = P([('H₃PO₄ 0,200 M', [('H₃PO₄', 7, 'n'), ('H₂PO₄⁻', 2, 'p'), ('H₃O⁺', 2, 'p')], ['pH 1,47', '[PO₄³⁻] = 7,7·10⁻¹⁹ M']),
                 ('Echo 0,5 mL de CaCl₂', [('H₃PO₄', 7, 'n'), ('H₂PO₄⁻', 2, 'p'), ('H₃O⁺', 2, 'p'), ('Ca²⁺', 1, 'r'), ('Cl⁻', 2, 'e')], ['[Ca²⁺] = 4,0·10⁻⁴ M']),
                 ('¿Precipita?', [('H₃PO₄', 7, 'n'), ('H₂PO₄⁻', 2, 'p'), ('H₃O⁺', 2, 'p'), ('Ca²⁺', 1, 'r'), ('Cl⁻', 2, 'e')], ['Q = 3,7·10⁻⁴⁷ ≪ Kps', 'NO precipita'])],
                titulo='P11-21 · Ca₃(PO₄)₂ en ácido fosfórico: casi no hay PO₄³⁻', etiquetas=['+ Ca²⁺', ''],
                caja_final=['En medio muy ácido el fosfato está casi todo como H₃PO₄: el PO₄³⁻ libre es tan poco que no llega a precipitar.'])


# ======================================================================== PREGUNTAS DE TEORÍA
def Q_menos():
    o = [escala_log(60, 110, 600, -37, -2, [(8.9e-37, 'PtS', RO, True), (1.05e-18, 'Fe₂S₃', NA, True), (8.3e-17, 'Cu₂S', AZ, False), (2.6e-8, 'MnS', VE, True)],
                    'T11-1.1 (2011) · s de cada uno (no su Kps): el MENOS soluble es el PtS', 's (mol/L) →')]
    o.append(escala_log(60, 290, 600, -8, -2, [(1.7e-7, 'MnS', RO, True), (7.1e-7, 'Ca₃(PO₄)₂', NA, False), (1.29e-4, 'Ag₂CO₃', AZ, True), (1.9e-3, 'PbF₂', VE, True)],
                        'T11-1.2 (feb. 2011) · el de Kps más pequeña (Ca₃(PO₄)₂) NO es el menos soluble: es el MnS', 's (mol/L) →'))
    o.append(caja(30, 395, 660, 46, ['MX: s = √Kps · MX₂ y M₂X: s = ∛(Kps/4) · M₃X₂ y M₂X₃: s = ⁵√(Kps/108)'], MO))
    return fig(452, ''.join(o))


D['Q_menos'] = Q_menos

D['Q_salino'] = P([('AgCl saturada', [('Ag⁺', 3, 'p'), ('Cl⁻', 3, 'p')], ['Q = Kps'], ('AgCl', BLANCO, 18)),
                   ('+ NaCl (ion común)', [('Ag⁺', 2, 'p'), ('Cl⁻', 8, 'x'), ('Na⁺', 5, 'e')], ['Q > Kps → precipita', 'más sólido'], ('AgCl', BLANCO, 30)),
                   ('+ NaNO₃ (salino)', [('Ag⁺', 4, 'p'), ('Cl⁻', 4, 'p'), ('Na⁺', 4, 'e'), ('NO₃⁻', 4, 'e')], ['γ baja → actividades bajan', 'se disuelve algo más'], ('AgCl', BLANCO, 10))],
                  titulo='La pregunta del AgCl: ion común frente a efecto salino', etiquetas=['', ''], caja_final=['El Cl⁻ está en la Kps (ion común); el Na⁺ y el NO₃⁻ no, pero «frenan» a los iones (salino).'])


def Q_feoh3():
    o = [t(FW / 2, 20, '«La solubilidad del Fe(OH)₃ aumenta con el pH»: FALSO', 12.5, 'bold', MO)]
    x0, y0, w, h = 90, 250, 420, 200
    o.append(f"<line x1='{x0}' y1='{y0}' x2='{x0+w}' y2='{y0}' stroke='#444' stroke-width='1.5' marker-end='url(#pta)'/>")
    o.append(f"<line x1='{x0}' y1='{y0}' x2='{x0}' y2='{y0-h}' stroke='#444' stroke-width='1.5' marker-end='url(#pta)'/>")
    o.append(t(x0 + w, y0 + 18, 'pH', 11, 'bold', '#444', 'end'))
    o.append(t(x0 + 6, y0 - h - 6, 'log s (mol/L)', 10.5, 'bold', '#444', 'start'))
    pts = []
    for i in range(41):
        pH = 2 + i * 0.15
        ls = math.log10(1.1e-36) - 3 * (pH - 14)
        pts.append(f"{x0 + (pH-2)/7*w:.1f},{y0 - (ls+20)/20*h:.1f}")
    o.append(f"<polyline points='{' '.join(pts)}' fill='none' stroke='{RO}' stroke-width='3' />")
    for pH in (3, 5, 7):
        xx = x0 + (pH - 2) / 7 * w
        o.append(t(xx, y0 + 16, str(pH), 10, 'normal', '#444'))
    o.append(caja(540, 60, 160, 150, ['s = Kps / [OH⁻]³', 'pH 3: 1,1·10⁻³ M', 'pH 5: 1,1·10⁻⁹ M', 'pH 7: 1,1·10⁻¹⁵ M', '', 'cada unidad de pH', '→ s ÷ 1000'], MO))
    o.append(caja(30, 275, 660, 44, ['Más pH = más OH⁻ = ion común del Fe(OH)₃ → la solubilidad BAJA (en ácido se disuelve).'], RO, '#fdf2f2'))
    return fig(330, ''.join(o))


D['Q_feoh3'] = Q_feoh3


# ======================================================================== DESDE CERO (Paso 0)
def _bol(x, y, txt, col, r=14):
    return f"<circle cx='{x}' cy='{y}' r='{r}' fill='white' stroke='{col}' stroke-width='2'/>" + t(x, y + 4, txt, 9.5, 'bold', col)


def Z11_disolver():
    o = [numero(16, 22, 1, 'Disolver una sal: el agua va soltando los iones del cristal')]
    # cristal
    o.append(t(120, 58, 'Un cristal de sal (NaCl)', 12, 'bold', MO))
    for i in range(5):
        for j in range(4):
            na = (i + j) % 2 == 0
            o.append(_bol(50 + i * 34, 85 + j * 34, 'Na⁺' if na else 'Cl⁻', AZ if na else VE, 13))
    o.append(t(120, 232, 'iones + y − pegados en filas', 10.5, 'normal', '#333'))
    o.append(t(120, 247, '(se atraen: + con −)', 10.5, 'normal', '#333'))
    o.append(flechita(225, 140, 285, 140))
    o.append(t(255, 128, 'lo echo', 10, 'bold', MO))
    o.append(t(255, 158, 'en agua', 10, 'bold', MO))
    # NaCl disuelto
    o.append(t(380, 58, 'NaCl: se suelta TODO', 12, 'bold', VE))
    o.append(vaso_p(300, 70, 160, 140, [('Na⁺', 6, 'p'), ('Cl⁻', 6, 'p')], seed=11))
    o.append(t(380, 232, 'caben 360 g en 1 L', 10.5, 'bold', '#222'))
    o.append(t(380, 247, 'MUY SOLUBLE', 10.5, 'bold', VE))
    # AgCl
    o.append(t(590, 58, 'AgCl: casi NADA', 12, 'bold', RO))
    o.append(vaso_p(510, 70, 160, 140, [('Ag⁺', 1, 'p'), ('Cl⁻', 1, 'p')], ('AgCl (s)', BLANCO, 30), seed=12))
    o.append(t(590, 232, 'caben 0,002 g en 1 L', 10.5, 'bold', '#222'))
    o.append(t(590, 247, 'POCO SOLUBLE («insoluble»)', 10.5, 'bold', RO))
    o.append(caja(30, 266, 660, 46, ['DISOLVER = los iones se despegan del cristal y se van nadando por el agua (ya no los ves).',
                                     'En este tema solo hay sales POCO solubles: casi todo se queda en el fondo como sólido.'], MO))
    return fig(324, ''.join(o))


D['Z11_disolver'] = Z11_disolver

D['Z11_saturada'] = P([('1 cucharadita', [('Ag⁺', 2, 'p'), ('Cl⁻', 2, 'p')], ['se disuelve toda', 'NO saturada: cabe más']),
                       ('2 cucharaditas', [('Ag⁺', 4, 'p'), ('Cl⁻', 4, 'p')], ['se disuelve toda', 'justo lleno: SATURADA']),
                       ('3 cucharaditas', [('Ag⁺', 4, 'p'), ('Cl⁻', 4, 'p')], ['la 3.ª se queda abajo', 'SATURADA + sólido'], ('AgCl (s)', BLANCO, 24))],
                      titulo='Echo sal poco a poco en el mismo vaso de agua (⚠️ números de juguete)', etiquetas=['echo más', 'echo más'], ley=False,
                      caja_final=['SATURADA = ya no cabe más: lo que eche de más se queda en el fondo como sólido.',
                                  'Fíjate: en 2 y en 3 hay los MISMOS iones disueltos. El sólido del fondo no cambia lo que hay nadando.'])


def Z11_salas():
    o = [numero(16, 22, 1, 'Las salas del Tema 9 con una sal: el fondo y el agua')]
    o.append(t(150, 58, 'SALA A: el sólido del fondo', 12, 'bold', '#777'))
    o.append(f"<path d='M50 160 Q150 90 250 160 Z' fill='{BLANCO}' stroke='#777' stroke-width='1.5'/>")
    o.append(t(150, 148, 'AgCl (s)', 11, 'bold', '#444'))
    o.append(t(570, 58, 'SALA B: los iones nadando', 12, 'bold', MO))
    o.append(f"<rect x='470' y='72' width='200' height='100' rx='10' fill='#eef6fd' stroke='{GLASS}' stroke-width='2'/>")
    rnd = random.Random(5)
    for k in range(5):
        o.append(_bol(500 + k * 36, 98 + rnd.uniform(-4, 4), 'Ag⁺', AZ, 13) + _bol(518 + k * 36, 142 + rnd.uniform(-4, 4), 'Cl⁻', VE, 13))
    o.append(flechita(265, 105, 455, 105, RO, 3))
    o.append(t(360, 94, 'salen iones del cristal', 11, 'bold', RO))
    o.append(t(360, 122, 'siempre al mismo ritmo', 10, 'normal', '#333'))
    o.append(flechita(455, 150, 265, 150, AZ, 3))
    o.append(t(360, 142, 'vuelven a pegarse', 11, 'bold', AZ))
    o.append(t(360, 170, 'más cuantos más iones nadan', 10, 'normal', '#333'))
    o.append(caja(30, 196, 660, 80, ['Al principio no hay iones nadando: salen muchos y no vuelve ninguno. Cada vez hay más nadando',
                                     'y vuelven más… hasta que SALEN TANTOS COMO VUELVEN: equilibrio = disolución saturada.',
                                     'Lo que decide el equilibrio es cuántos iones hay nadando, NO cuánto sólido hay en el fondo:',
                                     'por eso la K solo lleva los iones →  Kps = [Ag⁺]·[Cl⁻]'], VE, '#f2fbf2'))
    return fig(288, ''.join(o))


D['Z11_salas'] = Z11_salas

D['Z11_precipitar'] = P([('AgNO₃ en agua', [('Ag⁺', 4, 'r'), ('NO₃⁻', 4, 'e')], ['transparente', '(muy soluble)']),
                         ('NaCl en agua', [('Na⁺', 4, 'e'), ('Cl⁻', 4, 'r')], ['transparente', '(muy soluble)']),
                         ('Las mezclo', [('Na⁺', 4, 'e'), ('NO₃⁻', 4, 'e'), ('Ag⁺', 1, 'p'), ('Cl⁻', 1, 'p')], ['¡sale un polvo blanco!', 'Ag⁺ + Cl⁻ → AgCl (s)'], ('AgCl (s)', BLANCO, 30))],
                        titulo='PRECIPITAR: lo contrario de disolver', etiquetas=['junto con', 'agito'],
                        caja_final=['Ag⁺ y Cl⁻ se encuentran, se pegan y forman AgCl sólido, que cae al fondo: es el PRECIPITADO.',
                                    'Na⁺ y NO₃⁻ no hacen nada (espectadores, como en el Tema 10): siguen nadando.'])


def Z11_suma():
    o = [numero(16, 22, 1, 'Por qué K = Kps / Kw² : dos reacciones seguidas (regla de sumar, Tema 9)')]
    filas = (('Reacción 1: el sólido se disuelve', 'Mg(OH)₂ (s) ⇌ Mg²⁺ + 2 OH⁻', 'K₁ = Kps = 1,8·10⁻¹¹', 'muy pequeña: casi no se disuelve', '#777'),
             ('Reacción 2: el ácido se come los OH⁻', '2 OH⁻ + 2 H₃O⁺ ⇌ 4 H₂O', 'K₂ = 1/Kw² = 10²⁸', 'enorme: va hasta el final', RO),
             ('Suma (los 2 OH⁻ se tachan)', 'Mg(OH)₂ (s) + 2 H₃O⁺ ⇌ Mg²⁺ + 4 H₂O', 'K = K₁·K₂ = 1,8·10¹⁷', '¡enorme: se disuelve todo!', VE))
    for k, (tit, rea, kk, pie, col) in enumerate(filas):
        y = 56 + k * 82
        o.append(f"<rect x='30' y='{y}' width='660' height='68' rx='9' fill='white' stroke='{col}' stroke-width='2'/>")
        o.append(t(40, y + 20, tit, 11.5, 'bold', col, 'start'))
        o.append(t(40, y + 46, rea, 13, 'bold', '#222', 'start'))
        o.append(t(670, y + 30, kk, 12.5, 'bold', col, 'end'))
        o.append(t(670, y + 52, pie, 10.5, 'normal', '#333', 'end'))
    o.append(caja(30, 304, 660, 80, ['¿De dónde sale 1/Kw²? El agua hace  2 H₂O ⇌ H₃O⁺ + OH⁻  con K = Kw = 10⁻¹⁴.',
                                     'La reacción 2 es esa AL REVÉS (→ 1/Kw) y DOS VECES (→ elevar al cuadrado): (1/Kw)² = 1/10⁻²⁸ = 10²⁸.',
                                     'Sumar reacciones = multiplicar sus K:  1,8·10⁻¹¹ · 10²⁸ = 1,8·10¹⁷.'], MO))
    return fig(396, ''.join(o))


D['Z11_suma'] = Z11_suma
