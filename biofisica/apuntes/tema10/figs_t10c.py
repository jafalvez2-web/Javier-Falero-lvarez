"""Figuras nuevas de la corriente capacitativa (Tema 10). Las usa gen_tema10.py."""
import sys, math, random
sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/herramientas')
from dibujos3d import *
from graficas import Graf
from figs_t10 import SVG, sb, ROJ, AZ, MOR

POS, NEG = 'pos', 'neg'


def caja(x, y, w, h, lineas, col, fondo):
    s = f'<rect x="{f(x)}" y="{f(y)}" width="{w}" height="{h}" rx="6" fill="{fondo}" stroke="{col}" stroke-width="1.2"/>'
    for i, (t, peso) in enumerate(lineas):
        s += rotulo(x + w / 2, y + 15 + i * 14, t, 9.6, 'middle', col, peso)
    return s


def pipeta_abajo(xt, yt):
    """Microelectrodo de vidrio que entra desde abajo (desde el citoplasma) con la punta en (xt, yt)."""
    return (f'<path d="M{f(xt-3)},{f(yt)} L{f(xt-12)},{f(yt+50)} L{f(xt+12)},{f(yt+50)} L{f(xt+3)},{f(yt)} Z" '
            f'fill="#e4f1f7" stroke="#6b7f8c" stroke-width="1.1" opacity=".95"/>'
            f'<path d="M{f(xt-1)},{f(yt+6)} L{f(xt-6)},{f(yt+50)}" stroke="#fff" stroke-width="2" opacity=".8"/>')


def panel(x0, estado):
    """estado: 0 reposo, 1 metiendo carga, 2 final."""
    s = []
    y_m = 112                           # centro de la membrana
    s.append(f'<rect x="{x0}" y="22" width="216" height="62" fill="#e6f2fb"/>')
    s.append(f'<rect x="{x0}" y="140" width="216" height="86" fill="#fbeee6"/>')
    s.append(rotulo(x0 + 6, 34, 'FUERA', 8.5, 'start', '#4a6e8c', 700) + rotulo(x0 + 6, 222, 'DENTRO', 8.5, 'start', '#a0644a', 700))
    e = Escena(x0 + 10, y_m + 14, k=.62, kz=.4)
    e.membrana(150, 34, h=20, r=4.4, semilla=21)
    s.append(e.svg())
    xs = [x0 + 26 + i * 23 for i in range(8)]
    # cara externa: cationes pegados a la membrana
    n_fuera = 8 if estado == 0 else (8 if estado == 1 else 5)
    for i in range(n_fuera):
        if estado == 1 and i in (2, 4, 6):
            s.append(ion(xs[i], 56, 6.2, POS) + flecha([(xs[i], 48), (xs[i], 30)], 2.2, ROJ))
        else:
            s.append(ion(xs[i] if estado != 2 else xs[[0, 1, 3, 5, 7][i]], 76, 6.2, POS))
    # cara interna: aniones pegados a la membrana
    for i in range(8):
        s.append(ion(xs[i], 150, 6.2, NEG))
    # cationes que mete el electrodo
    if estado >= 1:
        xt = x0 + 192
        s.append(pipeta_abajo(xt, 176))
        if estado == 1:
            for k, i in enumerate((2, 4, 6)):
                s.append(ion(xs[i], 176, 6.2, POS) + flecha([(xs[i], 168), (xs[i], 160)], 2.2, ROJ))
            s.append(f'<path d="M{f(xt)},{f(178)} Q{f(xt-30)},{f(200)} {f(xs[6]+10)},{f(184)}" fill="none" stroke="{ROJ}" stroke-width="1.4" stroke-dasharray="3 2"/>')
        else:
            for i in (2, 4, 6):
                s.append(ion(xs[i], 166, 6.2, POS))
    return ''.join(s)


def fig_ic_paso():
    b = []
    tit = ['1. Reposo', '2. El electrodo mete cargas +', '3. Ya no entra más carga']
    for k in range(3):
        x0 = 4 + k * 234
        b.append(rotulo(x0 + 108, 14, tit[k], 11, 'middle', '#222', 700))
        b.append(panel(x0, k))
    # cuadros de estado
    b.append(caja(14, 234, 196, 46, [('V = −70 mV (no cambia)', 700), ('I' + '<tspan font-size="7" dy="2">c</tspan><tspan dy="-2"> = 0</tspan>', 700)], '#1d4a8c', '#eef4ff'))
    b.append(caja(248, 234, 196, 46, [('V cambiando: de −70 a −60 mV', 700), ('I<tspan font-size="7" dy="2">c</tspan><tspan dy="-2"> ≠ 0 (hay corriente)</tspan>', 700)], ROJ, '#fff0ee'))
    b.append(caja(482, 234, 196, 46, [('V = −60 mV (ya no cambia)', 700), ('I<tspan font-size="7" dy="2">c</tspan><tspan dy="-2"> = 0 otra vez</tspan>', 700)], '#1d4a8c', '#eef4ff'))
    # registro debajo, alineado con las viñetas
    X0, X1 = 70, 690
    t1, t2 = 245, 470
    def vm(x):
        if x < t1: return -70
        if x < t2: return -70 + 10 * (1 - math.exp(-(x - t1) / 60)) / (1 - math.exp(-(t2 - t1) / 60))
        return -60
    g = Graf(X0, 322, X1 - X0, 60, X0, X1, -72, -58)
    g.raw(f'<rect x="{t1}" y="310" width="{t2-t1}" height="180" fill="#fff0ee"/>')
    g.curva(vm, color='#222', w=2.4, n=300)
    g.texto(X0, -60, '−60', 9, 'end', '#444', dx=-6, dy=3).texto(X0, -70, '−70', 9, 'end', '#444', dx=-6, dy=3)
    g.raw(rotulo(X0 - 40, 352, 'V (mV)', 10, 'middle', '#222', 700))
    g2 = Graf(X0, 408, X1 - X0, 60, X0, X1, -0.1, 1.1)
    def ic(x):
        if x < t1 or x >= t2: return 0
        return math.exp(-(x - t1) / 60)
    g2.raw(linea(X0, g2.Y(0), X1, g2.Y(0), '#999', .8))
    g2.curva(ic, color=AZ, w=2.4, n=400)
    g2.raw(rotulo(X0 - 40, 440, sb('I', 'c'), 12, 'middle', AZ, 700))
    g2.raw(rotulo((X1 + X0) / 2, 486, 'tiempo →', 9.5, 'middle', '#444'))
    b.append(g.svg() + g2.svg())
    b.append(ion(20, 296, 6, POS) + rotulo(32, 300, 'catión (+): Na⁺, K⁺…', 9.5, 'start', '#333') + ion(190, 296, 6, NEG) + rotulo(202, 300, 'anión (−): proteínas, Cl⁻…', 9.5, 'start', '#333'))
    b.append(rotulo(t1 + (t2 - t1) / 2, 400, 'solo hay corriente capacitativa mientras el voltaje cambia', 9.6, 'middle', ROJ, 700))
    return SVG(700, 494, ''.join(b))


# ------------------------------------------------------------------ la goma en la tubería
def tuberia(y, abomb, piston_x, flujo):
    s = []
    x0, x1, h = 20, 330, 60
    s.append(f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="{h}" fill="#cfe8f7" stroke="#6b8ea8" stroke-width="1.4"/>')
    s.append(f'<rect x="{x0}" y="{y+4}" width="{x1-x0}" height="8" fill="#fff" opacity=".45"/>')
    # pistón
    s.append(f'<rect x="{piston_x}" y="{y+2}" width="12" height="{h-4}" fill="url(#c_metal)" stroke="#555"/>')
    s.append(f'<rect x="{piston_x-50}" y="{y+h/2-4}" width="50" height="8" fill="#888"/>')
    # goma
    cx = 190
    s.append(f'<path d="M{cx},{y} Q{cx+abomb*2},{y+h/2} {cx},{y+h}" fill="none" stroke="#d9822b" stroke-width="7" stroke-linecap="round"/>')
    if flujo:
        for yy in (y + 20, y + 40):
            s.append(flecha([(80, yy), (130, yy)], 2.4, AZ) + flecha([(230, yy), (290, yy)], 2.4, AZ))
    return ''.join(s)


def fig_goma():
    b = []
    datos = [('1. Reposo: nadie empuja', 0, 40, False, 'el agua está quieta y la goma, plana'),
             ('2. Empujo el pistón', 16, 70, True, 'el agua se mueve a los dos lados de la goma'),
             ('3. Dejo de empujar', 22, 82, False, 'la goma queda estirada y el agua se para')]
    for i, (t, ab, px, fl, txt) in enumerate(datos):
        y = 22 + i * 96
        b.append(rotulo(20, y - 6, t, 10.5, 'start', '#222', 700))
        b.append(tuberia(y, ab, px, fl))
        b.append(rotulo(345, y + 34, txt, 9.6, 'start', '#444'))
    b.append(rotulo(190, 14, 'goma', 9.5, 'middle', '#b5651d', 700))
    ley = [('agua', 'cargas (iones)'), ('goma (no deja pasar el agua)', 'bicapa lipídica (no deja pasar iones)'),
           ('cuánto está estirada la goma', 'voltaje de la membrana'), ('agua moviéndose a los dos lados', 'corriente capacitativa')]
    b.append(rotulo(400, 314, 'Equivale en la membrana a…', 10, 'start', '#222', 700))
    for i, (a, m) in enumerate(ley):
        yy = 332 + i * 15
        b.append(rotulo(400, yy, a + ' →', 9.3, 'start', '#555') + rotulo(690, yy, m, 9.3, 'end', AZ, 700))
    return SVG(700, 392, ''.join(b))


# ------------------------------------------------------------------ Ic = C dV/dt con tres casos
def fig_dvdt():
    b = []
    casos = [('V no cambia', 0, sb('I','c') + ' = 0'), ('V sube despacio', 0.4, sb('I','c') + ' pequeña'), ('V sube deprisa', 1.6, sb('I','c') + ' grande')]
    for i, (t, pend, res) in enumerate(casos):
        x0 = 40 + i * 225
        b.append(rotulo(x0 + 90, 14, t, 10.5, 'middle', '#222', 700))
        g = Graf(x0, 30, 180, 70, 0, 100, -0.1, 1.2)
        g.raw(linea(x0, g.Y(0), x0 + 180, g.Y(0), '#ccc', .7))
        g.curva(lambda x, p=pend: 0.1 if x < 20 else (min(1.15, 0.1 + p * (x - 20) / 60) if x < 80 else min(1.15, 0.1 + p)), color='#222', w=2.2)
        g.raw(rotulo(x0 - 6, 70, 'V', 10, 'end', '#222', 700))
        g2 = Graf(x0, 128, 180, 70, 0, 100, -0.1, 1.2)
        g2.raw(linea(x0, g2.Y(0), x0 + 180, g2.Y(0), '#ccc', .7))
        g2.curva(lambda x, p=pend: (p * 0.6 if 20 <= x < 80 else 0) if p < 1.5 else (0.95 if 20 <= x < 20 + 60 * (1.05 / p) else 0), color=AZ, w=2.4)
        g2.raw(rotulo(x0 - 6, 168, sb('I', 'c'), 11, 'end', AZ, 700))
        b.append(g.svg() + g2.svg())
        b.append(rotulo(x0 + 90, 222, res, 10.5, 'middle', AZ, 700))
    b.append(rotulo(350, 244, 'La corriente capacitativa no depende de cuánto voltaje hay, sino de lo rápido que cambia', 9.8, 'middle', '#222', 700))
    return SVG(700, 254, ''.join(b))


# ------------------------------------------------------------------ cubos: R y C explicados con agua
def cubo(cx, base, ancho, nivel, agujeros, titulo, sub_):
    s = []
    alto = 120
    w2 = ancho / 2
    top = base - alto
    # grifo
    s.append(f'<rect x="{f(cx-46)}" y="{f(top-52)}" width="40" height="12" rx="3" fill="url(#c_metal)" stroke="#555"/>')
    s.append(f'<rect x="{f(cx-12)}" y="{f(top-52)}" width="12" height="22" rx="2" fill="url(#c_metal)" stroke="#555"/>')
    s.append(f'<rect x="{f(cx-9)}" y="{f(top-30)}" width="6" height="{f(30+alto-nivel)}" fill="#7fb8e6" opacity=".85"/>')
    # cubo (cuerpo, con algo de perspectiva)
    s.append(f'<path d="M{f(cx-w2)},{f(top)} L{f(cx-w2+8)},{f(base)} L{f(cx+w2-8)},{f(base)} L{f(cx+w2)},{f(top)} Z" fill="#eef2f5" stroke="#7b828c" stroke-width="1.4"/>')
    # agua
    yl = base - nivel
    fr = nivel / alto
    xl, xr = cx - w2 + 8 * (1 - fr), cx + w2 - 8 * (1 - fr)
    s.append(f'<path d="M{f(xl)},{f(yl)} L{f(cx-w2+8)},{f(base)} L{f(cx+w2-8)},{f(base)} L{f(xr)},{f(yl)} Z" fill="#9fd0f2" opacity=".9"/>')
    s.append(f'<ellipse cx="{f(cx)}" cy="{f(yl)}" rx="{f((xr-xl)/2)}" ry="5" fill="#c6e6fb" stroke="#6aaedc" stroke-width=".8"/>')
    s.append(f'<ellipse cx="{f(cx)}" cy="{f(top)}" rx="{f(w2)}" ry="6" fill="none" stroke="#7b828c" stroke-width="1.4"/>')
    # agujeros con chorros (solo los que están bajo el nivel)
    for k in range(agujeros):
        yy = base - 12 - (k // 2) * 22
        lado = -1 if k % 2 == 0 else 1
        xx = (cx - w2 + 6) if lado < 0 else (cx + w2 - 6)
        s.append(f'<circle cx="{f(xx)}" cy="{f(yy)}" r="3" fill="#333"/>')
        if yy > yl:
            s.append(f'<path d="M{f(xx)},{f(yy)} q{f(lado*16)},0 {f(lado*22)},18" fill="none" stroke="#5aa4d8" stroke-width="2.4" stroke-linecap="round"/>')
    # regla del nivel
    s.append(f'<line x1="{f(cx+w2+30)}" y1="{f(base)}" x2="{f(cx+w2+30)}" y2="{f(yl)}" stroke="{ROJ}" stroke-width="2"/>')
    s.append(f'<path d="M{f(cx+w2+26)},{f(yl+6)} l4,-7 l4,7 Z" fill="{ROJ}"/>')
    s.append(rotulo(cx + w2 + 36, (base + yl) / 2 + 4, 'V', 11, 'start', ROJ, 700))
    s.append(rotulo(cx, base + 22, titulo, 10.5, 'middle', '#222', 700))
    for i, t in enumerate(sub_):
        s.append(rotulo(cx, base + 37 + i * 13, t, 9.3, 'middle', '#444'))
    return ''.join(s)


def fig_cubos():
    b = []
    base = 196
    b.append(cubo(110, base, 90, 100, 2, 'Pocos canales (R alta)', ['mismo grifo: el agua apenas se', 'escapa y el nivel sube mucho']))
    b.append(cubo(350, base, 90, 40, 8, 'Muchos canales (R baja)', ['mismo grifo: el agua se escapa', 'enseguida y el nivel sube poco']))
    b.append(cubo(572, base, 136, 100, 2, 'Cubo ancho (C grande)', ['llega al mismo nivel que el', 'primero, pero tarda más']))
    b.append(rotulo(350, 22, 'grifo = corriente que entra (igual en los tres) · agujeros = canales · nivel del agua = voltaje', 9.8, 'middle', '#222', 700))
    # curvas debajo
    g = Graf(60, 290, 600, 110, 0, 100, 0, 1.15)
    g.raw(linea(60, g.Y(0), 660, g.Y(0), '#999', .9))
    g.curva(lambda t: 1 - math.exp(-t / 12), color=ROJ, w=2.6)
    g.curva(lambda t: 0.4 * (1 - math.exp(-t / 4.8)), color=AZ, w=2.6)
    g.curva(lambda t: 1 - math.exp(-t / 30), color=MOR, w=2.6, dash='6 3')
    g.texto(100, 1, 'R alta: sube más y tarda más', 9.5, 'end', ROJ, 700, dy=-8)
    g.texto(100, .4, 'R baja: sube menos y antes', 9.5, 'end', AZ, 700, dy=-8)
    g.texto(55, .72, 'C grande: mismo final, más lento', 9.5, 'start', MOR, 700, dy=16)
    g.raw(rotulo(48, 340, 'V', 11, 'end', '#222', 700) + rotulo(660, 418, 'tiempo →', 9.5, 'end', '#444'))
    b.append(g.svg())
    return SVG(700, 424, ''.join(b))


# ------------------------------------------------------------------ resistencia axial y de membrana desde cero
from figs_t10 import llamada


def fig_dos_caminos():
    """Dendrita abierta: los cationes que entran pueden seguir por dentro (axial) o escaparse por un canal (membrana)."""
    b = []
    x0, y0, L, r = 40, 150, 600, 48
    b.append(sombra(x0 + L / 2, y0 + r + 18, L / 2, 9))
    b.append(cilindro_h(x0, y0, L, r, 'dend', corte=True))
    xi = x0 + 70
    # canales en la pared de arriba, con fugas cada vez más pequeñas
    random.seed(4)
    for k, x in enumerate(range(int(xi + 60), int(x0 + L - 20), 70)):
        a = math.exp(-(x - xi) / 230)
        b.append(f'<rect x="{f(x-6)}" y="{f(y0-r-6)}" width="12" height="14" rx="3" fill="#4b2a86"/>')
        b.append(flecha([(x, y0 - r + 2), (x, y0 - r - 12 - 26 * a)], 1.2 + 4.5 * a, ROJ))
        b.append(ion(x, y0 - r - 22 - 28 * a, 5, POS))
    # cationes dentro: más densos cerca de la entrada
    for i in range(70):
        x = xi + 10 + random.expovariate(1 / 170)
        if x > x0 + L - 14: continue
        y = y0 - r + 16 + random.random() * (2 * r - 32)
        b.append(ion(x, y, 4.6, POS))
    # flecha axial que adelgaza (por tramos)
    pts = list(range(int(xi + 10), int(x0 + L - 30), 60))
    for a_, b_ in zip(pts[:-1], pts[1:]):
        w = 2 + 9 * math.exp(-(a_ - xi) / 230)
        b.append(f'<line x1="{f(a_)}" y1="{y0+r-14}" x2="{f(b_)}" y2="{y0+r-14}" stroke="#6e3220" stroke-width="{f(w)}"/>')
    b.append(flecha([(pts[-1] - 4, y0 + r - 14), (pts[-1] + 22, y0 + r - 14)], 2.2, '#6e3220'))
    el, top = electrodo(xi, y0 - r + 4, 90, -100, 10)
    b.append(el + rotulo(top[0] - 4, top[1] - 6, 'entran cargas positivas', 10, 'middle', ROJ, 700))
    b.append(rotulo(x0 + L / 2 + 40, 44, 'CAMINO 2: salir por un canal → lo frena la resistencia de membrana (rm)', 10.5, 'middle', ROJ, 700))
    b.append(rotulo(x0 + L / 2, y0 + r + 44, 'CAMINO 1: seguir por dentro, a lo largo del eje → lo frena la resistencia axial (ra)', 10.5, 'middle', '#8a4a3a', 700))
    b.append(rotulo(x0 + L / 2, y0 + r + 62, 'Cada tramo pierde algo por los canales: lo que sigue avanzando es cada vez menos, y el voltaje también', 9.6, 'middle', '#333'))
    b.append(rotulo(x0 + L - 4, y0 - r - 14, 'FUERA', 8.5, 'end', '#4a6e8c', 700))
    b.append(rotulo(x0 + L - 30, y0 + 4, 'citoplasma', 8.5, 'end', '#a0644a', 700))
    return SVG(680, 280, ''.join(b))


def corte_redondo(cx, cy, R, n, titulo, sub_):
    """Sección transversal de una dendrita: cuántos iones caben para llevar la corriente."""
    s = [f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(R+5)}" fill="#c98f75" stroke="#8a4a3a" stroke-width="1.2"/>',
         f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(R)}" fill="#fbe9e1" stroke="#8a4a3a" stroke-width=".8"/>']
    random.seed(int(R))
    k = 0
    while k < n:
        x, y = cx + (random.random() * 2 - 1) * R, cy + (random.random() * 2 - 1) * R
        if (x - cx) ** 2 + (y - cy) ** 2 < (R - 6) ** 2:
            s.append(ion(x, y, 4.2, POS)); k += 1
    s.append(rotulo(cx, cy + R + 24, titulo, 10.3, 'middle', '#222', 700))
    for i, t in enumerate(sub_):
        s.append(rotulo(cx, cy + R + 39 + i * 13, t, 9.3, 'middle', '#444'))
    return ''.join(s)


def tubo_lambda(x0, y, L, r, lam, ncan, titulo, color):
    """Dendrita con la corriente axial (cuña marrón) que se apaga según λ; ncan = canales dibujados."""
    s = [cilindro_h(x0, y, L, r, 'dend', corte=True)]
    w0 = r * 1.1
    xs = [x0 + 12 + k * 6 for k in range(int((L - 40) / 6))]
    top = [(x, y - w0 / 2 * math.exp(-(x - x0) / lam)) for x in xs]
    bot = [(x, y + w0 / 2 * math.exp(-(x - x0) / lam)) for x in reversed(xs)]
    d = 'M' + ' L'.join(f'{f(a)},{f(b)}' for a, b in top + bot) + ' Z'
    s.append(f'<path d="{d}" fill="#7a3b26" opacity=".85"/>')
    for k in range(ncan):
        x = x0 + 40 + k * (L - 80) / max(ncan - 1, 1)
        a = math.exp(-(x - x0) / lam)
        s.append(f'<rect x="{f(x-4)}" y="{f(y-r-4)}" width="8" height="9" rx="2" fill="#4b2a86"/>')
        if a > .06:
            s.append(flecha([(x, y - r), (x, y - r - 6 - 14 * a)], .8 + 2.6 * a, ROJ, cabeza=2))
    s.append(rotulo(x0, y - r - 30, titulo, 10, 'start', color, 700))
    return s


def fig_grosor():
    b = []
    b.append(corte_redondo(110, 70, 22, 10, 'Dendrita fina', ['poco sitio para los iones:', 'ra ALTA (cuesta avanzar)']))
    b.append(corte_redondo(330, 70, 50, 55, 'Dendrita gruesa', ['mucho más sitio para los iones:', 'ra BAJA (es fácil avanzar)']))
    b.append(rotulo(545, 50, 'Como una pajita frente', 10, 'middle', '#444') + rotulo(545, 64, 'a una manguera ancha:', 10, 'middle', '#444')
             + rotulo(545, 84, 'cuanta más sección,', 10, 'middle', '#8a4a3a', 700) + rotulo(545, 98, 'menos resistencia axial', 10, 'middle', '#8a4a3a', 700))
    b.append(rotulo(340, 206, 'Cuánta corriente sigue avanzando por dentro (cuña marrón) a lo largo de la dendrita', 10.5, 'middle', '#222', 700))
    filas = [(11, 'Dendrita fina, pocos canales: ra alta → se apaga pronto → λ pequeña', 110, 4, AZ),
             (22, 'Dendrita gruesa, pocos canales: ra baja → llega lejos → λ grande', 330, 4, ROJ),
             (22, 'Dendrita gruesa, muchos canales abiertos: rm baja → se escapa pronto → λ pequeña', 100, 12, MOR)]
    y = 270
    for r, t, lam, nc, col in filas:
        b += tubo_lambda(40, y, 600, r, lam, nc, t, col)
        y += 2 * r + 66
    return SVG(680, y - 20, ''.join(b))


# ------------------------------------------------------------------ sumación temporal: efecto de la frecuencia (misma τ)
def _ppse_suma(t, tiempos, amp=5.5, tau=8.0, subida=1.0):
    v = -60.0
    for t0 in tiempos:
        if t >= t0:
            u = t - t0
            v += amp * (1 - math.exp(-u / subida)) * math.exp(-u / tau)
    return v


def fig_frecuencia():
    b = []
    casos = [('Frecuencia BAJA: un potencial de acción cada 30 ms', [5, 35, 65, 95], AZ),
             ('Frecuencia ALTA: un potencial de acción cada 3 ms', [5, 8, 11, 14, 17], ROJ)]
    for i, (tit, ts, col) in enumerate(casos):
        x0 = 40 + i * 330
        b.append(rotulo(x0 + 140, 16, tit, 10, 'middle', col, 700))
        g = Graf(x0, 30, 280, 150, 0, 110, -62, -49)
        g.raw(linea(x0, g.Y(-60), x0 + 280, g.Y(-60), '#bbb', .8, '4 3'))
        g.raw(linea(x0, g.Y(-50), x0 + 280, g.Y(-50), ROJ, 1, '6 3'))
        g.texto(110, -50, 'umbral', 9, 'end', ROJ, 700, dy=-4)
        g.texto(110, -60, 'reposo', 9, 'end', '#888', 400, dy=12)
        if i == 1:
            tc = next(t / 10 for t in range(0, 1100) if _ppse_suma(t / 10, ts) >= -50)
            pts = [(g.X(t / 10), g.Y(_ppse_suma(t / 10, ts))) for t in range(0, int(tc * 10) + 1)]
            b.append('<path d="M' + ' L'.join(f'{f(x)},{f(y)}' for x, y in pts) + f'" fill="none" stroke="{col}" stroke-width="2.4"/>')
            ts = [t0 for t0 in ts if t0 <= tc]
            b.append(flecha([(g.X(tc), g.Y(-50)), (g.X(tc), 22)], 2.2, ROJ))
        else:
            g.curva(lambda t: _ppse_suma(t, ts), color=col, w=2.4)
        # rayitas de los potenciales de acción presinápticos
        for t0 in ts:
            xx = g.X(t0)
            b.append(f'<line x1="{f(xx)}" y1="196" x2="{f(xx)}" y2="214" stroke="#222" stroke-width="2"/>')
        b.append(g.svg())
        b.append(linea(x0, 214, x0 + 280, 214, '#222', .8))
        b.append(rotulo(x0 + 140, 230, 'potenciales de acción que llegan al terminal', 9, 'middle', '#444'))
        if i == 1:
            b.append(rotulo(g.X(tc) + 18, 50, '¡llega al umbral y dispara', 10, 'start', ROJ, 700) + rotulo(g.X(tc) + 18, 63, 'un potencial de acción!', 10, 'start', ROJ, 700))
    b.append(rotulo(350, 252, 'Misma célula, misma τ y el mismo PPSE cada vez: lo único que cambia es el tiempo entre un estímulo y el siguiente', 9.6, 'middle', '#222', 700))
    return SVG(700, 262, ''.join(b))
