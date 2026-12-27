"""Figuras del Tema 10 (dibujos 3D + gráficas calculadas). Las usa gen_tema10.py."""
import sys, math, random
sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/herramientas')
from dibujos3d import *
from graficas import Graf, frac

def SVG(w, h, body, maxw=None):
    st = f' style="max-width:{maxw}mm"' if maxw else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"{st}>{defs()}{body}</svg>'

AZ, MOR, NAR, VER, ROJ = '#1d4a8c', '#5b3a99', '#b5650d', '#2b7a2a', '#9c2a1c'
def sb(l, i):
    return f'{l}<tspan baseline-shift="sub" font-size="70%">{i}</tspan>'

def llamada(x1, y1, x2, y2, t, anchor='start', color='#222', size=10.5, peso=700, lineas=None):
    s = linea(x1, y1, x2, y2, '#666', .8) + f'<circle cx="{f(x1)}" cy="{f(y1)}" r="2" fill="#666"/>'
    ts = t if isinstance(t, list) else [t]
    for i, tt in enumerate(ts):
        s += rotulo(x2 + (4 if anchor == 'start' else -4 if anchor == 'end' else 0), y2 + 4 + i * (size + 3), tt, size, anchor, color, peso if i == 0 else 400)
    return s

# ------------------------------------------------------------------ 1. la membrana como circuito RC
def fig_rc():
    e = Escena(20, 205, k=.5, kz=.45)
    e.membrana(360, 150, h=26, r=5.5, huecos=[(95, 4, 32), (265, 105, 30)], cargas=(10, 9), semilla=5)
    px, py = e.P(95, 4, 0)
    e.add(95, -30, 0, canal_cortado(px, py, alto=108, ancho=64, color='protK', ion_tipo='K'))
    px2, py2 = e.P(265, 105, 0)
    e.add(265, 75, 0, canal_entero(px2, py2, alto=92, ancho=50, color='protNa'))
    b = [e.svg()]
    # iones libres: K+ abundante dentro (abajo), Na+ abundante fuera (arriba)
    rnd = random.Random(2)
    for i in range(9):
        b.append(ion(40 + i * 34 + rnd.uniform(-6, 6), 278 + rnd.uniform(-8, 8), 6, 'K'))
    for i in range(3):
        b.append(ion(250 + i * 40, 268 + rnd.uniform(-4, 4), 5.2, 'Na'))
    for i in range(8):
        b.append(ion(150 + i * 36 + rnd.uniform(-6, 6), 50 + rnd.uniform(-10, 10), 5.2, 'Na'))
    for i in range(2):
        b.append(ion(110 + i * 230, 40, 6, 'K'))
    b.append(rotulo(20, 30, 'FUERA', 12, 'start', '#555', 700))
    b.append(rotulo(20, 300, 'DENTRO (citoplasma)', 12, 'start', '#555', 700))
    # llamadas
    b.append(llamada(95, 170, 30, 330, ['R: el canal iónico', 'deja pasar iones con dificultad'], color=MOR))
    b.append(llamada(300, 143, 255, 330, ['C: la bicapa lipídica', 'aislante entre dos soluciones'], color=AZ))
    b.append(llamada(343, 280, 400, 250, ['E: la pila', 'mucho K⁺ dentro, poco fuera'], color=NAR))
    # circuito
    X, T, B = 560, 70, 300
    c = [borne(X - 45, T - 18) + rotulo(X - 45, T - 26, 'Fuera', 11, 'middle', '#333', 700),
         borne(X - 45, B + 18) + rotulo(X - 45, B + 36, 'Dentro', 11, 'middle', '#333', 700),
         linea(X - 45, T - 15, X - 45, T), linea(X - 45, B, X - 45, B + 15),
         linea(X - 90, T, X, T, '#333', 1.6), linea(X - 90, B, X, B, '#333', 1.6),
         capac_v(X - 90, T, B, AZ), resist_v(X, T, (T + B) / 2 + 10, MOR), bateria_v(X, (T + B) / 2 + 10, B, NAR, mas_arriba=True),
         rotulo(X - 112, (T + B) / 2 + 4, 'C', 13, 'end', AZ, 700), rotulo(X + 14, T + 60, 'R', 13, 'start', MOR, 700),
         rotulo(X + 26, (T + B) / 2 + 62, 'E', 13, 'start', NAR, 700)]
    b += c
    return SVG(650, 370, ''.join(b))

# ------------------------------------------------------------------ 2. canal de K+ por dentro
def fig_canal_k():
    e = Escena(10, 190, k=.5, kz=.4)
    e.membrana(560, 34, h=48, r=9.5, huecos=[(270, 6, 75)], semilla=8)
    px, py = e.P(270, 6, 0)
    e.add(270, -40, 0, canal_cortado(px, py, alto=170, ancho=135, color='protK', ion_tipo='K'))
    b = [e.svg()]
    b.append(ion_hidratado(285, 330, 9, 'K', n=6, dist=19, s=5.5))
    b.append(flecha([(285, 312), (285, 296)], 4, MOR))
    b.append(ion_hidratado(330, 42, 9, 'K', n=6, dist=19, s=5.5))
    b.append(flecha([(292, 82), (318, 60)], 4, MOR))
    b.append(rotulo(15, 30, 'FUERA', 12, 'start', '#555', 700))
    b.append(rotulo(15, 345, 'DENTRO', 12, 'start', '#555', 700))
    b.append(llamada(287, 110, 420, 60, ['Filtro de selectividad', 'los oxígenos de los carbonilos (rojos)', 'sustituyen al agua del K⁺'], color=ROJ))
    b.append(llamada(290, 205, 445, 262, ['Cavidad central: el K⁺ aún lleva su agua'], color='#2d6f9c'))
    b.append(llamada(230, 140, 70, 85, ['Hélice del poro'], anchor='end', color=MOR))
    b.append(llamada(213, 230, 90, 250, ['Hélice externa'], anchor='end', color=MOR))
    b.append(llamada(254, 262, 120, 300, ['Hélice interna'], anchor='end', color=MOR))
    b.append(llamada(285, 272, 445, 292, ['Compuerta (cruce de las hélices internas)'], color=MOR))
    b.append(llamada(300, 338, 445, 330, ['K⁺ con su capa de agua'], color='#555', peso=400))
    b.append(rotulo(560, 360, '(basado en la estructura del canal de K⁺ KcsA; dos de las cuatro subunidades)', 9, 'end', '#9b7b55', italic=True))
    return SVG(640, 370, ''.join(b))

# ------------------------------------------------------------------ 3. canales de K+ en paralelo
def fig_paralelo():
    e = Escena(10, 150, k=.5, kz=.4)
    xs = [70, 185, 300]
    e.membrana(380, 70, h=26, r=5.5, huecos=[(x, 4, 32) for x in xs], semilla=11)
    for x in xs:
        px, py = e.P(x, 4, 0)
        e.add(x, -30, 0, canal_cortado(px, py, alto=104, ancho=62, color='protK', ion_tipo='K'))
    b = [e.svg()]
    for x in xs:
        px, py = e.P(x, 4, 0)
        b.append(flecha([(px + 30, py + 40), (px + 30, py - 40)], 3.5, MOR))
    b.append(rotulo(12, 22, 'FUERA', 11, 'start', '#555', 700))
    b.append(rotulo(12, 232, 'DENTRO', 11, 'start', '#555', 700))
    # circuito: 3 resistencias γ en paralelo = una resistencia de conductancia N·γ
    X0, T, B = 450, 50, 200
    c = [linea(X0, T, X0 + 80, T, '#333', 1.6), linea(X0, B, X0 + 80, B, '#333', 1.6)]
    for i in range(3):
        x = X0 + i * 40
        c.append(resist_v(x, T, B, MOR, amp=5))
        c.append(rotulo(x + 9, (T + B) / 2 - 22, 'γ', 11, 'start', MOR, 700))
    c.append(rotulo(X0 + 115, (T + B) / 2 + 4, '=', 20, 'middle', '#333', 700))
    x = X0 + 160
    c.append(borne(x, T - 14) + borne(x, B + 14) + linea(x, T - 11, x, T + 10))
    c.append(resist_v(x, T + 10, (T + B) / 2 + 6, MOR) + bateria_v(x, (T + B) / 2 + 6, B + 11, NAR, mas_arriba=True))
    c.append(rotulo(x - 12, T + 52, sb('g','K'), 12, 'end', MOR, 700))
    c.append(rotulo(x - 16, B - 20, sb('E','K'), 12, 'end', NAR, 700))
    c.append(rotulo(X0 + 100, B + 40, 'g = N · γ', 13, 'middle', '#222', 700))
    c.append(rotulo(X0 + 100, B + 56, 'N canales abiertos × conductancia de cada uno', 9.5, 'middle', '#555'))
    b += c
    return SVG(650, 270, ''.join(b))

def mini_canal(cx, cy, sentido, tipo='K', color='protK', etiqueta=None):
    """Viñeta pequeña: tira de membrana con un canal y la flecha del ion (sentido: 1 sale, -1 entra, 0 nada)."""
    e = Escena(cx - 62, cy + 6, k=.5, kz=.4)
    e.membrana(124, 22, h=13, r=3.4, huecos=[(62, 3, 16)], semilla=4)
    px, py = e.P(62, 3, 0)
    e.add(62, -20, 0, canal_cortado(px, py, alto=52, ancho=32, color=color, ion_tipo=None, filtro=False))
    s = e.svg()
    if sentido:
        y1, y2 = (cy + 34, cy - 30) if sentido > 0 else (cy - 32, cy + 34)
        s += flecha([(cx + 2, y1), (cx + 2, y2)], 3, ROJ if sentido > 0 else AZ)
        s += ion(cx + 2, y1 + (6 if sentido > 0 else -6), 4.5, tipo)
    else:
        s += ion(cx + 2, cy + 36, 4.5, tipo) + rotulo(cx + 18, cy + 2, '=', 12, 'start', '#555', 700)
    if etiqueta:
        s += rotulo(cx, cy + 58, etiqueta, 9.5, 'middle', '#333', 700)
    return s

def fig_iv_canal():
    g = Graf(70, 30, 400, 250, -150, 40, -6, 6)
    g.ejes('V (mV)', 'i (pA)', x_en=0, y_en=0)
    EK = -90
    g.curva(lambda v: (v - EK) * 0.045, color=MOR, w=2.6)
    g.ticks_x([-150, -120, -90, -60, -30], en=0)
    g.ticks_y([-4, -2, 2, 4], en=0)
    g.puntos([(-135, (-135 - EK) * .045), (EK, 0), (-30, (-30 - EK) * .045)], ROJ, 4.2)
    g.texto(EK, 0, 'E', 11, 'middle', MOR, 700, dy=-10).texto(EK, 0, 'K', 8, 'start', MOR, 700, dx=5, dy=-7)
    g.texto(-130, 4.4, 'pendiente = γ', 11, 'start', MOR, 700)
    g.texto(-20, 3.6, 'saliente (+)', 10, 'start', ROJ, 700).texto(-148, -5.2, 'entrante (−)', 10, 'start', AZ, 700)
    # triángulo de la pendiente
    g.raw(linea(g.X(-60), g.Y(30 * .045), g.X(-30), g.Y(30 * .045), MOR, 1, '3 2') + linea(g.X(-30), g.Y(30 * .045), g.X(-30), g.Y(60 * .045), MOR, 1, '3 2'))
    b = [g.svg()]
    b.append(mini_canal(560, 60, 1, etiqueta='V = −30 mV: sale K⁺'))
    b.append(mini_canal(560, 160, 0, etiqueta='V = E_K: no pasa nada'.replace('E_K', 'E<tspan baseline-shift="sub" font-size="7">K</tspan>')))
    b.append(mini_canal(560, 260, -1, etiqueta='V = −135 mV: entra K⁺'))
    b.append(linea(g.X(-30) + 6, g.Y(60 * .045) - 2, 495, 60, '#bbb', .8, '2 2'))
    b.append(linea(g.X(EK) + 6, g.Y(0), 495, 160, '#bbb', .8, '2 2'))
    b.append(linea(g.X(-135) + 6, g.Y(-45 * .045), 495, 260, '#bbb', .8, '2 2'))
    return SVG(650, 340, ''.join(b))

# ------------------------------------------------------------------ 4. Na, K, Cl
def fig_tres_iones():
    e = Escena(10, 150, k=.5, kz=.4)
    xs = [(70, 'protNa', 'Na'), (190, 'protK', 'K'), (310, 'protCl', 'Cl')]
    e.membrana(390, 70, h=26, r=5.5, huecos=[(x, 4, 32) for x, _, _ in xs], semilla=12)
    for x, col, t in xs:
        px, py = e.P(x, 4, 0)
        e.add(x, -30, 0, canal_cortado(px, py, alto=104, ancho=62, color=col, ion_tipo=t, n_iones=2))
    b = [e.svg()]
    rnd = random.Random(7)
    # gradientes: Na y Cl mucho fuera; K mucho dentro
    for (x, col, t), (nf, nd) in zip(xs, [(6, 1), (1, 6), (6, 1)]):
        px, _ = e.P(x, 4, 0)
        for i in range(nf):
            b.append(ion(px - 34 + (i % 3) * 30 + rnd.uniform(-3, 3), 26 + (i // 3) * 16, 5, t))
        for i in range(nd):
            b.append(ion(px - 34 + (i % 3) * 30 + rnd.uniform(-3, 3), 226 + (i // 3) * 16, 5, t))
    b.append(rotulo(12, 18, 'FUERA', 11, 'start', '#555', 700))
    b.append(rotulo(12, 268, 'DENTRO', 11, 'start', '#555', 700))
    # pilas debajo de cada canal con su polaridad
    Y = 300
    for (x, col, t), mas_arriba, E, cc in zip(xs, [False, True, True], ['+60 mV', '−90 mV', '−70 mV'], [NAR, MOR, VER]):
        px, _ = e.P(x, 4, 0)
        b.append(bateria_v(px, Y, Y + 40, cc, mas_arriba=mas_arriba))
        b.append(rotulo(px - 18, Y + 24, sb('E', t), 14, 'end', cc, 700))
        b.append(rotulo(px, Y + 62, f'≈ {E}', 13, 'middle', cc, 700))
    b.append(rotulo(470, 30, 'Cada canal tiene su pila:', 13.5, 'start', '#222', 700))
    for i, t in enumerate(['el polo que queda + es el lado', 'que ese ion dejaría positivo', 'si solo él pudiera moverse', '', 'Na⁺ entra → dentro +', 'K⁺ sale → fuera +', 'Cl⁻ entra → dentro −, fuera +']):
        b.append(rotulo(470, 52 + i * 18, t, 12, 'start', '#444', 700 if i > 3 else 400))
    b.append(rotulo(640, 385, '(valores de E típicos de neurona)', 9, 'end', '#9b7b55', italic=True))
    return SVG(650, 392, ''.join(b))

# ------------------------------------------------------------------ 5. resistencia de entrada
def fig_montaje_rin():
    b = []
    # dendritas
    for d, w in [('M190,190 Q150,240 110,262', 13), ('M300,170 Q360,150 420,170 T500,160', 11), ('M250,250 Q255,300 240,340', 14), ('M200,140 Q170,90 120,70', 10)]:
        b.append(tubo(d, w))
    b.append(soma(250, 190, 72))
    el1, top1 = electrodo(220, 160, 140, -115, 12)
    el2, top2 = electrodo(282, 168, 140, -62, 12)
    b += [el1, el2]
    # generador y voltímetro
    gx, gy = top1[0] - 20, top1[1] - 20
    b.append(f'<rect x="{f(gx-44)}" y="{f(gy-24)}" width="88" height="40" rx="6" fill="url(#v_metal)" stroke="#4b4f55"/>')
    b.append(f'<path d="M{f(gx-22)},{f(gy+4)} h10 v-14 h24 v14 h10" fill="none" stroke="{ROJ}" stroke-width="2"/>')
    b.append(rotulo(gx, gy - 30, 'Generador de corriente', 13, 'middle', ROJ, 700))
    vx, vy = top2[0] + 20, top2[1] - 20
    b.append(f'<circle cx="{f(vx)}" cy="{f(vy)}" r="22" fill="url(#s_gris)" stroke="#4b4f55"/>')
    b.append(f'<path d="M{f(vx-12)},{f(vy+6)} A14,14 0 0 1 {f(vx+12)},{f(vy+6)}" fill="none" stroke="#333"/>' + linea(vx, vy + 8, vx + 8, vy - 8, ROJ, 1.6))
    b.append(rotulo(vx, vy - 30, 'Voltímetro', 13, 'middle', AZ, 700))
    b.append(linea(gx, gy + 16, top1[0], top1[1], '#555', 1) + linea(vx, vy + 22, top2[0], top2[1], '#555', 1))
    b.append(rotulo(250, 285, 'soma de la neurona', 12, 'middle', '#7a3b2e', italic=True))
    b.append(llamada(222, 162, 120, 230, ['Electrodo 1:', 'mete corriente'], anchor='end', color=ROJ, size=13))
    b.append(llamada(280, 170, 400, 250, ['Electrodo 2:', 'mide el voltaje'], color=AZ, size=13))
    return SVG(560, 350, ''.join(b), maxw=135).replace('viewBox="0 0 560 350"', 'viewBox="-10 -45 580 400"')

def fig_familia_rin():
    tau = 10
    def V(t, I):
        R = 10
        if t < 10: return -60
        if t < 60: return -60 + I * R * (1 - math.exp(-(t - 10) / tau))
        return -60 + I * R * (1 - math.exp(-50 / tau)) * math.exp(-(t - 60) / tau)
    g = Graf(60, 30, 260, 230, 0, 100, -78, -42)
    g.ejes('tiempo', 'V (mV)', flechas=True)
    g.ticks_y([-75, -70, -65, -60, -55, -50, -45])
    cols = ['#9c2a1c', '#c0563f', '#d98a72', '#7fa6d9', '#4c7fc4', '#1d4a8c']
    for I, c in zip([1.5, 1, .5, -.5, -1, -1.5], cols):
        g.curva(lambda t, I=I: V(t, I), color=c, w=2)
        g.texto(36, -60 + I * 10, f'{"+" if I > 0 else "−"}{abs(I):g} nA'.replace('.', ','), 9.5, 'middle', c, 700, dy=(-4 if I > 0 else 11))
    g.guia(y=-60, color='#999')
    g.texto(5, -61.5, 'reposo', 9, 'start', '#777')
    g.raw(f'<rect x="{f(g.X(10))}" y="{f(g.Y(-42)+2)}" width="{f(g.X(60)-g.X(10))}" height="8" fill="#f1d9cf"/>')
    g.texto(35, -42, 'pulso de corriente', 9, 'middle', ROJ, 700, dy=9)
    g2 = Graf(400, 30, 220, 230, -80, -40, -2, 2)
    g2.ejes('V (mV)', 'I (nA)', x_en=0, y_en=-60)
    g2.curva(lambda v: (v + 60) / 10, color=ROJ, w=2.4)
    g2.puntos([(-75, -1.5), (-70, -1), (-65, -.5), (-60, 0), (-55, .5), (-50, 1), (-45, 1.5)], ROJ)
    g2.ticks_x([-80, -70, -50, -40], en=0)
    g2.ticks_y([-2, -1, 1, 2], en=-60)
    g2.texto(-60, 0, '−60', 9.5, 'middle', '#444', dy=14, dx=8)
    g2.texto(-79, 1.7, 'saliente', 9.5, 'start', ROJ, 700).texto(-79, -1.85, 'entrante', 9.5, 'start', AZ, 700)
    g2.raw(linea(g2.X(-50), g2.Y(0), g2.X(-50), g2.Y(1), '#555', 1, '3 2') + linea(g2.X(-60), g2.Y(0), g2.X(-50), g2.Y(0), '#555', 1.6))
    g2.texto(-48, .5, '1 nA', 9.5, 'start', '#333', 700).texto(-55, 0, '10 mV', 9.5, 'middle', '#333', 700, dy=-6)
    return SVG(650, 290, g.svg() + g2.svg())

# ------------------------------------------------------------------ 6. tamaño celular
def fig_tamano():
    b = []
    rnd = random.Random(3)
    for cx, cy, r, nombre, nch in [(150, 120, 40, 'Motoneurona pequeña', 7), (450, 120, 82, 'Motoneurona grande', 30)]:
        b.append(tubo(f'M{cx},{cy+r-6} L{cx},{235}', 12 if r < 50 else 20))
        b.append(soma(cx, cy, r, nucleo=True))
        for i in range(nch):
            a = rnd.uniform(0, 2 * math.pi)
            rr = r * rnd.uniform(.35, .9)
            x, y = cx + rr * math.cos(a), cy + rr * math.sin(a) * .9
            b.append(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="4.2" ry="3.2" fill="url(#s_K)" stroke="#4b2a86" stroke-width=".5"/>'
                     f'<ellipse cx="{f(x)}" cy="{f(y-.4)}" rx="1.4" ry="1" fill="#1d1033"/>')
        b.append(rotulo(cx, 258, nombre, 12, 'middle', '#222', 700))
        b.append(rotulo(cx, 274, f'{nch} canales abiertos → R ' + ('alta' if r < 50 else 'baja'), 10.5, 'middle', MOR, 700))
        b.append(flecha([(cx - r - 55, cy - r - 8), (cx - r * .6, cy - r * .6)], 5, ROJ))
        b.append(rotulo(cx - r - 58, cy - r - 15, 'I sináptica (la misma)', 10, 'start', ROJ, 700))
    def traza(x0, y0, amp, dispara):
        g = Graf(x0, y0, 170, 75, 0, 30, -72, 30)
        g.raw(f'<rect x="{x0}" y="{y0}" width="170" height="75" fill="#f7f3ec" rx="3"/>')
        g.guia(y=-55, color=ROJ)
        g.texto(30, -55, 'umbral', 8.5, 'end', ROJ, dy=-3)
        def v(t):
            base = -70 + (amp * (1 - math.exp(-(t - 5) / 3)) if t > 5 else 0)
            if dispara and t > 9:
                tt = t - 9
                return base + 95 * math.exp(-((tt - 1.5) / .9) ** 2) - (10 * math.exp(-((tt - 4) / 2.5) ** 2) if tt > 1.5 else 0)
            return base
        g.curva(v, color='#222', w=1.8, n=300)
        return g.svg()
    b.append(traza(65, 290, 18, True) + rotulo(150, 382, 'despolarización grande → dispara', 10, 'middle', '#222', 700))
    b.append(traza(365, 290, 5, False) + rotulo(450, 382, 'despolarización pequeña → no llega', 10, 'middle', '#222', 700))
    b.append(rotulo(640, 400, '(puntos morados = canales abiertos en la superficie)', 9, 'end', '#9b7b55', italic=True))
    return SVG(650, 405, ''.join(b))

# ------------------------------------------------------------------ 7. condensador
def fig_condensador():
    b = []
    # condensador de placas en perspectiva
    def placa(x, y, w, d, t, signo):
        k = .5
        top = f'M{x},{y} L{x+w},{y} L{x+w+d*k},{y-d*.4} L{x+d*k},{y-d*.4} Z'
        frente = f'M{x},{y} L{x+w},{y} L{x+w},{y+t} L{x},{y+t} Z'
        lado = f'M{x+w},{y} L{x+w+d*k},{y-d*.4} L{x+w+d*k},{y-d*.4+t} L{x+w},{y+t} Z'
        s = f'<path d="{top}" fill="#e9ecf0" stroke="#6b6f75"/><path d="{frente}" fill="url(#v_placa)" stroke="#6b6f75"/><path d="{lado}" fill="#9a9ea5" stroke="#6b6f75"/>'
        for i in range(5):
            for j in range(3):
                cx = x + 18 + i * 28 + j * d * k / 3
                cy = y - 6 - j * d * .4 / 3
                s += esfera(cx, cy if signo == '+' else cy, 5, 'pos' if signo == '+' else 'neg', signo='+' if signo == '+' else '−')
        return s
    b.append(placa(30, 210, 150, 90, 9, '−'))
    b.append(f'<path d="M30,219 L180,219 L225,183 L225,118 L180,152 L30,152 Z" fill="#cfe3ee" opacity=".35"/>')
    b.append(placa(30, 110, 150, 90, 9, '+'))
    b.append(rotulo(105, 25, 'Condensador de placas', 12, 'middle', '#222', 700))
    b.append(linea(20, 119, 20, 210, '#333', 1) + rotulo(14, 170, 'd', 13, 'end', '#222', 700, True))
    b.append(rotulo(200, 70, 'S (superficie)', 11, 'start', '#222', 700))
    b.append(rotulo(110, 172, 'aislante (ε)', 11, 'middle', '#2d6f9c', 700))
    # membrana como condensador
    e = Escena(330, 170, k=.5, kz=.4)
    e.membrana(220, 80, h=30, r=6, cargas=(14, 10), semilla=9)
    b.append(e.svg())
    b.append(rotulo(460, 25, 'Membrana', 12, 'middle', '#222', 700))
    b.append(linea(320, 140, 320, 200, '#333', 1) + rotulo(314, 175, 'd ≈ 4 nm', 10.5, 'end', '#222', 700))
    b.append(llamada(560, 112, 585, 90, ['solución extracelular', '= placa conductora'], color='#9c2a1c', size=9.5))
    b.append(llamada(552, 175, 585, 160, ['colas de los lípidos', '= aislante'], color='#9a7420', size=9.5))
    b.append(llamada(470, 222, 585, 235, ['citoplasma', '= placa conductora'], color=AZ, size=9.5))
    return SVG(720, 298, ''.join(b))

# ------------------------------------------------------------------ 8. corriente capacitativa (viñetas)
def vineta_carga(x0, y0, n_pos_fuera, n_neg_dentro, entran=0, salen=0, titulo='', sub=''):
    e = Escena(x0 + 8, y0 + 100, k=.5, kz=.4)
    e.membrana(150, 40, h=20, r=4.6, semilla=21)
    s = e.svg()
    rnd = random.Random(n_pos_fuera * 7 + n_neg_dentro)
    for i in range(n_pos_fuera):
        s += ion(x0 + 20 + i * (130 / max(1, n_pos_fuera)) + 8, y0 + 50 - (i % 2) * 6, 5, 'pos')
    for i in range(n_neg_dentro):
        s += ion(x0 + 14 + i * (130 / max(1, n_neg_dentro)) + 4, y0 + 136 + (i % 2) * 6, 5, 'neg')
    for i in range(entran):
        s += ion(x0 + 40 + i * 32, y0 + 175, 5, 'pos')
        s += flecha([(x0 + 40 + i * 32, y0 + 168), (x0 + 40 + i * 32, y0 + 150)], 2.5, ROJ)
    for i in range(salen):
        s += ion(x0 + 40 + i * 32, y0 + 14, 5, 'pos')
        s += flecha([(x0 + 40 + i * 32, y0 + 38), (x0 + 40 + i * 32, y0 + 22)], 2.5, ROJ)
    s += rotulo(x0 + 90, y0 + 200, titulo, 11, 'middle', '#222', 700)
    for i, t in enumerate(sub if isinstance(sub, list) else [sub]):
        s += rotulo(x0 + 90, y0 + 215 + i * 13, t, 9.5, 'middle', '#444')
    return s

def fig_ic():
    b = [vineta_carga(0, 0, 6, 6, titulo='1. Reposo', sub=['membrana cargada:', '+ fuera, − dentro']),
         vineta_carga(215, 0, 6, 6, entran=3, salen=3, titulo='2. Meto cargas + dentro', sub=['llegan + a la cara interna', 'y se van + de la externa']),
         vineta_carga(430, 0, 3, 3, titulo='3. Menos carga separada', sub=['el voltaje ha cambiado', '(se ha despolarizado)'])]
    b.append(rotulo(325, 262, 'Ningún ion ha atravesado la bicapa, pero ha circulado corriente a los dos lados: eso es ' + sb('I','c'), 10.5, 'middle', ROJ, 700))
    return SVG(650, 288, ''.join(b))

# ------------------------------------------------------------------ 9. I iónica e I capacitativa
def fig_circuito_rc():
    b = []
    L, R_, T, B = 60, 330, 50, 230
    b.append(linea(L, T, R_, T, '#333', 1.6) + linea(L, B, R_, B, '#333', 1.6))
    b.append(linea(L, T, L, B, '#333', 1.6) + linea(R_, T, R_, B, '#333', 1.6))
    b.append(f'<circle cx="{L}" cy="{(T+B)/2}" r="16" fill="#fff" stroke="#333" stroke-width="1.6"/>' + flecha([(L, (T + B) / 2 + 9), (L, (T + B) / 2 - 10)], 2, '#333'))
    b.append(rotulo(L - 22, (T + B) / 2 - 4, 'Generador', 10, 'end', '#333', 700) + rotulo(L - 22, (T + B) / 2 + 9, 'de corriente', 10, 'end', '#333', 700))
    b.append(f'<circle cx="{R_}" cy="{(T+B)/2}" r="17" fill="#fff" stroke="#333" stroke-width="1.6"/>' + linea(R_ - 7, (T + B) / 2 + 7, R_ + 8, (T + B) / 2 - 8, ROJ, 1.6))
    b.append(rotulo(R_ + 22, (T + B) / 2 + 4, 'mide V', 10, 'start', '#333', 700))
    # célula: R y C en paralelo
    b.append(f'<rect x="140" y="85" width="120" height="110" rx="10" fill="#fbf0ea" stroke="#d9b7a8" stroke-dasharray="4 3"/>')
    b.append(linea(200, T, 200, 100, '#333', 1.6) + linea(200, 180, 200, B, '#333', 1.6))
    b.append(linea(165, 100, 235, 100, '#333', 1.6) + linea(165, 180, 235, 180, '#333', 1.6))
    b.append(resist_v(165, 100, 180, MOR) + capac_v(235, 100, 180, AZ, signos=False))
    b.append(rotulo(153, 145, 'R', 12, 'end', MOR, 700) + rotulo(250, 145, 'C', 12, 'start', AZ, 700))
    b.append(flecha([(178, 165), (178, 118)], 2.5, MOR) + rotulo(183, 150, sb('I','i'), 11, 'start', MOR, 700))
    b.append(flecha([(222, 165), (222, 118)], 2.5, AZ) + rotulo(214, 150, sb('I','c'), 11, 'end', AZ, 700))
    b.append(flecha([(120, B + 12), (195, B + 12)], 2.5, '#333') + rotulo(116, B + 16, sb('I','m'), 11, 'end', '#222', 700))
    b.append(rotulo(200, 22, 'Fuera', 10.5, 'middle', '#555', 700) + rotulo(200, B + 40, 'Dentro', 10.5, 'middle', '#555', 700))
    return SVG(400, 275, '<g transform="translate(40,0)">' + ''.join(b) + '</g>', maxw=115).replace('viewBox="0 0 400 275"', 'viewBox="-30 0 470 275"')

def fig_curvas_rc():
    tau = 8
    on, off, fin = 10, 60, 100
    def vm(t):
        if t < on: return 0
        if t < off: return 1 - math.exp(-(t - on) / tau)
        return (1 - math.exp(-(off - on) / tau)) * math.exp(-(t - off) / tau)
    g = Graf(70, 20, 520, 120, 0, fin, -0.05, 1.25)
    g.curva(lambda t: 0 if t < on else (1 if t < off else 0), color='#777', w=1.4, dash='5 3')
    g.curva(lambda t: None if t < on or t > 22 else (t - on) / tau, color='#777', w=1.4, dash='5 3')
    g.curva(vm, color=ROJ, w=2.8, n=400)
    g.texto(on, 1, 'a', 11, 'middle', '#555', 700, dx=-8, dy=-6).texto(21, 1.2, 'b', 11, 'start', '#555', 700)
    g.texto(16, .45, 'c', 11, 'start', ROJ, 700)
    g.texto(0, .5, 'ΔV', 12, 'end', '#222', 700, dx=-4)
    g.texto(0, .5, 'm', 8, 'start', '#222', 700, dx=0, dy=3)
    g.raw(linea(g.X(0), g.Y(0), g.X(fin), g.Y(0), '#bbb', .8))
    # corrientes
    h = Graf(70, 175, 520, 150, 0, fin, -1.1, 1.25)
    h.raw(linea(h.X(0), h.Y(0), h.X(fin), h.Y(0), '#999', .8))
    h.curva(lambda t: 0 if t < on else (1 if t < off else 0), color='#5b3a99', w=3)
    h.curva(lambda t: None if t < on else (math.exp(-(t - on) / tau) if t < off else -(1 - math.exp(-(off - on) / tau)) * math.exp(-(t - off) / tau)), color=AZ, w=2, dash='6 3', n=400)
    h.curva(lambda t: None if t < on else vm(t), color=MOR, w=2, dash='1.5 2.5', n=400)
    h.texto(35, 1, 'I', 12, 'middle', '#5b3a99', 700, dy=-8).texto(35, 1, 'm', 8, 'start', '#5b3a99', 700, dx=4, dy=-5)
    h.texto(19, .5, 'I', 12, 'start', AZ, 700).texto(19, .5, 'c', 8, 'start', AZ, 700, dx=7, dy=3)
    h.texto(27, .78, 'I', 12, 'start', MOR, 700, dy=-4).texto(27, .78, 'i', 8, 'start', MOR, 700, dx=7, dy=-1)
    h.texto(70, -.55, 'I', 12, 'start', AZ, 700).texto(70, -.55, 'c', 8, 'start', AZ, 700, dx=7, dy=3)
    h.texto(70, .5, 'I', 12, 'start', MOR, 700).texto(70, .5, 'i', 8, 'start', MOR, 700, dx=7, dy=3)
    h.texto(0, .8, 'Fuera', 10, 'end', '#555', 700, dx=-6).texto(0, -.8, 'Dentro', 10, 'end', '#555', 700, dx=-6)
    h.texto(fin, -1.1, 'tiempo →', 10, 'end', '#333', dy=12)
    for t, lab in [(on + .5, '①'), (on + tau, '②'), (off - 3, '③'), (off + 2, '④')]:
        h.raw(linea(h.X(t), g.Y(1.2), h.X(t), h.Y(-1.05), '#c3a27a', 1, '2 3'))
        h.texto(t, 1.25, lab, 12, 'middle', '#9b7b55', 700, dy=-150 - 6)
    return SVG(650, 345, g.svg() + h.svg())

def vineta_rc(x0, y0, fc, fi, n_cargas, titulo, sub, descarga=False):
    """Viñeta del pulso: la corriente que meto (abajo) se reparte entre cargar la membrana (Ic) y salir por el canal (Ii)."""
    e = Escena(x0 + 10, y0 + 95, k=.5, kz=.4)
    e.membrana(130, 36, h=20, r=4.4, huecos=[(70, 3, 18)], semilla=31)
    px, py = e.P(70, 3, 0)
    e.add(70, -25, 0, canal_cortado(px, py, alto=66, ancho=38, color='protK', filtro=False))
    s = e.svg()
    for i in range(n_cargas):
        xx = x0 + 18 + i * 13 if i < 4 else x0 + 112 + (i - 4) * 13
        s += ion(xx, y0 + 128, 4.2, 'pos')
        s += ion(xx + 6, y0 + 58, 4.2, 'neg')
    if not descarga:
        s += esfera(x0 + 80, y0 + 178, 4.5, 'pos') + flecha([(x0 + 80, y0 + 170), (x0 + 80, y0 + 152)], 4, '#5b3a99')
        if fc > 0.05:
            s += flecha([(x0 + 76, y0 + 150), (x0 + 50, y0 + 142), (x0 + 30, y0 + 137)], 1 + 5 * fc, AZ)
        if fi > 0.05:
            s += flecha([(x0 + 84, y0 + 150), (x0 + 86, y0 + 110), (x0 + 86, y0 + 50)], 1 + 5 * fi, MOR)
    else:
        s += flecha([(x0 + 30, y0 + 137), (x0 + 55, y0 + 145), (x0 + 78, y0 + 138), (x0 + 84, y0 + 50)], 4, MOR)
    s += rotulo(x0 + 85, y0 + 200, titulo, 11, 'middle', '#222', 700)
    for i, t in enumerate(sub):
        s += rotulo(x0 + 85, y0 + 214 + i * 12.5, t, 9.3, 'middle', '#444')
    return s

def fig_vinetas_rc():
    b = [vineta_rc(0, 0, 1, 0, 0, '① Empieza el pulso', ['todo va a cargar', 'la membrana: ' + sb('I','c') + ' = ' + sb('I','m'), 'V aún no ha cambiado']),
         vineta_rc(162, 0, .37, .63, 3, '② Al cabo de τ', ['ya se ha cargado algo:', 'parte carga (' + sb('I','c') + ') y', 'parte sale por el canal (' + sb('I','i') + ')']),
         vineta_rc(324, 0, 0, 1, 6, '③ Estado estable', ['membrana cargada del todo:', 'todo sale por el canal', 'V = I · R']),
         vineta_rc(486, 0, 0, 1, 3, '④ Corto el pulso', ['la membrana se descarga', 'por el canal: ' + sb('I','i') + ' = −' + sb('I','c'), 'V baja poco a poco'], descarga=True)]
    b.append(rotulo(325, 272, 'Flecha azul: corriente que carga la membrana (' + sb('I','c') + '). Flecha morada: corriente por los canales (' + sb('I','i') + ').', 10, 'middle', '#333', 700))
    return SVG(650, 292, ''.join(b))

# ------------------------------------------------------------------ 10. constante de tiempo
def fig_tau():
    tau = 5
    g = Graf(80, 30, 460, 230, -5, 40, 0, 1.08)
    g.raw(f'<rect x="{f(g.X(0))}" y="{f(g.Y(1.08))}" width="{f(g.X(20)-g.X(0))}" height="{f(g.Y(0)-g.Y(1.08))}" fill="#f6efe6"/>')
    g.ejes('tiempo (ms)', 'V / V máx'.replace(' / ', ' respecto a '), flechas=True)
    g.ticks_x([0, 5, 10, 15, 20, 25, 30, 35, 40])
    g.ticks_y([0, .2, .4, .6, .8, 1], fmt=lambda v: f'{v*100:.0f} %')
    def v(t):
        if t < 0: return 0
        if t < 20: return 1 - math.exp(-t / tau)
        return (1 - math.exp(-20 / tau)) * math.exp(-(t - 20) / tau)
    g.curva(v, color='#222', w=2.6, n=400)
    for k, col in [(1, ROJ), (2, '#c27a3a'), (3, '#9b7b55')]:
        y = 1 - math.exp(-k)
        g.guia(x=k * tau, y=y, color=col).guia(y=y, x=k * tau, color=col)
        g.texto(k * tau, y, f'{y*100:.0f} %', 10, 'start', col, 700, dx=5, dy=12)
    y37 = math.exp(-1) * (1 - math.exp(-4))
    g.guia(x=25, y=y37, color=AZ).guia(y=y37, x=25, color=AZ)
    g.texto(25, y37, '37 %', 10, 'start', AZ, 700, dx=5, dy=-4)
    g.raw(linea(g.X(0), g.Y(0) + 30, g.X(5), g.Y(0) + 30, ROJ, 1.4) + rotulo(g.X(2.5), g.Y(0) + 44, 'τ', 12, 'middle', ROJ, 700))
    g.raw(linea(g.X(20), g.Y(0) + 30, g.X(25), g.Y(0) + 30, AZ, 1.4) + rotulo(g.X(22.5), g.Y(0) + 44, 'τ', 12, 'middle', AZ, 700))
    g.texto(10, 1.04, 'pulso de corriente encendido', 9.5, 'middle', '#9b7b55', 700)
    return SVG(600, 320, g.svg())

def fig_tau_por_que():
    """Escalera: en cada τ se recorre el 63 % de lo que falta."""
    g = Graf(70, 30, 480, 200, 0, 5, 0, 1.08)
    g.ejes('tiempo (en τ)', 'V', flechas=True)
    g.ticks_x([0, 1, 2, 3, 4, 5], fmt=lambda v: '0' if v == 0 else f'{v:g}τ')
    g.curva(lambda t: 1 - math.exp(-t), color='#222', w=2.4)
    g.guia(y=1, color='#999')
    g.texto(5, 1, 'V final = I · R', 10, 'end', '#555', 700, dy=-5)
    prev = 0
    for k in range(1, 5):
        y = 1 - math.exp(-k)
        x1 = g.X(k - 1); x2 = g.X(k)
        # lo que faltaba al empezar el tramo (gris) y lo que se recorre (rojo)
        g.raw(f'<rect x="{f(x2-14)}" y="{f(g.Y(1))}" width="10" height="{f(g.Y(prev)-g.Y(1))}" fill="#e8e2d8"/>')
        g.raw(f'<rect x="{f(x2-14)}" y="{f(g.Y(y))}" width="10" height="{f(g.Y(prev)-g.Y(y))}" fill="{ROJ}" opacity=".75"/>')
        g.texto(k, y, f'{y*100:.0f} %', 9.5, 'start', ROJ, 700, dx=2, dy=14)
        prev = y
    g.texto(1.3, .3, 'gris: lo que faltaba al empezar ese τ', 10, 'start', '#777', 700).texto(1.3, .22, 'rojo: lo que se recorre en ese τ (siempre el 63 % de lo que faltaba)', 10, 'start', ROJ, 700)
    return SVG(600, 265, g.svg())

# ------------------------------------------------------------------ 11. sumación temporal
def sinapsis(x0, y0, activa=False, w=150, escala=1.0):
    """Terminal presináptico (arriba) sobre la membrana postsináptica con receptores (abajo)."""
    s = []
    e = Escena(x0, y0 + 108, k=.5, kz=.4)
    e.membrana(w, 40, h=16, r=4, huecos=[(w * .35, 8, 12), (w * .62, 8, 12)], semilla=41)
    for xr in (w * .35, w * .62):
        px, py = e.P(xr, 8, 0)
        e.add(xr, -6, 0, canal_entero(px, py, alto=40, ancho=20, color='protG'))
    s.append(e.svg())
    # terminal
    s.append(tubo(f'M{x0+w*.55},{y0-14} L{x0+w*.55},{y0+20}', 16, 'mielina' if False else 'dend'))
    s.append(f'<path d="M{x0+w*.18},{y0+58} Q{x0+w*.12},{y0+16} {x0+w*.5},{y0+14} Q{x0+w*.9},{y0+14} {x0+w*.86},{y0+58} Q{x0+w*.52},{y0+70} {x0+w*.18},{y0+58} Z" fill="url(#soma2)" stroke="#a88a4a"/>')
    for i, (vx, vy) in enumerate([(.3, 36), (.45, 28), (.6, 34), (.72, 44), (.4, 48)]):
        s.append(vesicula(x0 + w * vx, y0 + vy, 6))
    if activa:
        s.append(f'<path d="M{x0+w*.42},{y0+62} q8,8 16,0" fill="url(#s_cab)" stroke="#3f67a8"/>')
        rnd = random.Random(int(x0))
        for i in range(12):
            s.append(f'<circle cx="{f(x0+w*.3+rnd.uniform(0,w*.45))}" cy="{f(y0+68+rnd.uniform(0,14))}" r="1.8" fill="#e2483c"/>')
        for xr in (w * .35, w * .62):
            px, py = e.P(xr, 8, 0)
            s.append(flecha([(px, py - 18), (px, py + 26)], 2.6, ROJ))
            s.append(ion(px + 8, py - 18, 3.6, 'Na'))
    return ''.join(s)

TIEMPOS = [2, 5, 8, 11]
def _ker(u, tau, tr=0.35):
    if u <= 0: return 0.0
    tp = math.log(tau / tr) * tau * tr / (tau - tr)
    pk = math.exp(-tp / tau) - math.exp(-tp / tr)
    return (math.exp(-u / tau) - math.exp(-u / tr)) / pk
def _vsum(t, tau, A):
    return -60 + A * sum(_ker(t - t0, tau) for t0 in TIEMPOS)
def _A_para_umbral():
    lo, hi = 1, 20
    for _ in range(60):
        A = (lo + hi) / 2
        pk = max(_vsum(TIEMPOS[3] + k * .02, 10, A) for k in range(200))
        lo, hi = (A, hi) if pk < -40 else (lo, A)
    return A
A_PSP = _A_para_umbral()
def _cruce(tau=10):
    t = TIEMPOS[3]
    while _vsum(t, tau, A_PSP) < -40.05 and t < TIEMPOS[3] + 4: t += .01
    return t

def fig_sumacion_temporal_vinetas(tau, fila_y=0, titulo=''):
    """Una fila de viñetas: 4 potenciales presinápticos y cómo va el potencial postsináptico."""
    b = []
    ap = tau > 2
    tc = _cruce() if ap else 99
    for i, t0 in enumerate(TIEMPOS):
        x0 = i * 160
        b.append(rotulo(x0 + 78, fila_y + 12, f'llega el potencial de acción n.º {i+1}', 9.5, 'middle', '#555', 700))
        b.append(sinapsis(x0 + 8, fila_y + 34, activa=True, w=140))
        g = Graf(x0 + 30, fila_y + 200, 120, 85, 0, 14, -62, -35)
        g.raw(f'<rect x="{f(g.X(0))}" y="{f(g.Y(-35))}" width="120" height="85" fill="#f7f3ec" rx="3"/>')
        g.guia(y=-40, color=ROJ).guia(y=-60, color='#aaa')
        fin = t0 + 1.6
        if ap and i == 3:
            fin = tc
        g.curva(lambda t: _vsum(t, tau, A_PSP), b=fin, color='#222', w=2, n=300)
        if i > 0:   # el anterior, para que se vea desde dónde sale el nuevo
            g.puntos([(t0, _vsum(t0, tau, A_PSP))], AZ, 3)
            g.texto(t0, _vsum(t0, tau, A_PSP), f'sale de {_vsum(t0, tau, A_PSP):.0f}'.replace('-', '−'), 8.5, 'end', AZ, 700, dx=-3, dy=12)
        if ap and i == 3:
            g.raw(f'<path d="M{f(g.X(tc))},{f(g.Y(-40))} L{f(g.X(tc+.25))},{f(g.Y(-35)-14)}" stroke="{ROJ}" stroke-width="2.6" fill="none"/>')
            g.texto(tc, -35, '¡potencial de acción!', 9, 'middle', ROJ, 700, dy=-18)
        else:
            pico = max(_vsum(t0 + k * .02, tau, A_PSP) for k in range(80))
            tp = max((t0 + k * .02 for k in range(80)), key=lambda t: _vsum(t, tau, A_PSP))
            g.puntos([(tp, pico)], ROJ, 3)
            g.texto(tp, pico, f'{pico:.0f} mV'.replace('-', '−'), 9, 'start', ROJ, 700, dx=5, dy=-3)
        g.texto(0, -60, '−60', 8.5, 'end', '#777', dx=-3, dy=3)
        g.texto(0, -40, '−40', 8.5, 'end', ROJ, dx=-3, dy=3)
        b.append(g.svg())
    b.append(rotulo(5, fila_y + 312, titulo, 11.5, 'start', '#222', 700))
    return ''.join(b)

def fig_temporal_A():
    return SVG(650, 322, fig_sumacion_temporal_vinetas(10, 0, 'Fila A · τ = 10 ms: cada potencial postsináptico sale desde donde dejó el anterior → se suman'))

def fig_temporal_B():
    return SVG(650, 322, fig_sumacion_temporal_vinetas(1, 0, 'Fila B · τ = 1 ms: entre uno y otro la membrana vuelve a −60 mV → no se suman'))

def fig_temporal_graf():
    b = []
    for k, (tau, tit) in enumerate([(10, 'A · τ = 10 ms'), (1, 'B · τ = 1 ms')]):
        x0 = 45 + k * 320
        g = Graf(x0, 30, 260, 150, 0, 34, -66, -30)
        g.ejes('', 'postsináptica (mV)')
        g.guia(y=-40, color=ROJ).guia(y=-60, color='#aaa')
        g.ticks_y([-60, -50, -40])
        if tau > 2:
            tc = _cruce()
            g.curva(lambda t: _vsum(t, tau, A_PSP), b=tc, color='#222', w=2.2, n=300)
            g.raw(f'<path d="M{f(g.X(tc))},{f(g.Y(-40))} L{f(g.X(tc+.35))},{f(g.Y(-30)-12)} M{f(g.X(tc+.7))},{f(g.Y(-30)-12)} L{f(g.X(tc+1.4))},{f(g.Y(-64))} Q{f(g.X(tc+5))},{f(g.Y(-63))} {f(g.X(34))},{f(g.Y(-60))}" fill="none" stroke="#222" stroke-width="2.2"/>')
            g.curva(lambda t: -60 + A_PSP * _ker(t - TIEMPOS[0], tau), color='#999', w=1.2, dash='4 3')
            g.texto(24, -54, 'un PPSE solo', 9, 'middle', '#888', italic=True)
            g.texto(tc + .4, -30, 'potencial de acción', 9, 'start', ROJ, 700, dx=6, dy=-4)
        else:
            g.curva(lambda t: _vsum(t, tau, A_PSP), color='#222', w=2.2, n=800)
        g.texto(17, -30, tit, 11.5, 'middle', '#222', 700, dy=-14)
        h = Graf(x0, 210, 260, 90, 0, 34, -70, 55)
        h.ejes('tiempo', 'presináptica')
        def pre(t):
            v = -60
            for t0 in TIEMPOS:
                v += 110 * math.exp(-((t - t0 + .6) / .22) ** 2) - 8 * math.exp(-((t - t0 - .3) / .5) ** 2)
            return v
        h.curva(pre, color='#222', w=1.6, n=900)
        b.append(g.svg() + h.svg())
    return SVG(650, 345, ''.join(b))

# ------------------------------------------------------------------ 12. dendrita: decremento con la distancia
LAMBDA = 0.8
def fig_dendrita_3d():
    b = []
    x0, y0, L, r = 30, 150, 580, 30
    b.append(sombra(x0 + L / 2, y0 + r + 22, L / 2, 9))
    b.append(cilindro_h(x0, y0, L, r, 'dend', corte=True))
    xi = x0 + 140
    # fugas por la membrana: flechas que adelgazan con la distancia
    for d in [-120, -80, -40, 0, 40, 80, 120, 160, 200, 240, 280, 320, 360, 400]:
        x = xi + d
        if x < x0 + 12 or x > x0 + L - 10: continue
        a = math.exp(-abs(d) / (LAMBDA * 160))
        w = 1 + 7 * a
        b.append(flecha([(x, y0 - r + 6), (x, y0 - r - 10 - 30 * a)], w, '#c0392b'))
        b.append(f'<ellipse cx="{f(x)}" cy="{f(y0-r+3)}" rx="4" ry="2.2" fill="#4b2a86"/>')
    # corriente axial
    b.append(flecha([(xi + 10, y0 + 6), (xi + 300, y0 + 6)], 8, '#8a4a3a', cabeza=2))
    b.append(flecha([(xi - 10, y0 + 6), (xi - 110, y0 + 6)], 5, '#8a4a3a', cabeza=2))
    el, top = electrodo(xi, y0 - r + 2, 95, -100, 10)
    b.append(el)
    b.append(rotulo(top[0] + 10, top[1] + 6, 'mete corriente (como una sinapsis)', 10.5, 'start', ROJ, 700))
    # electrodos de registro
    for k in range(7):
        x = x0 + 60 + k * 80
        if abs(x - xi) < 15: x += 18
        e2, t2 = electrodo(x, y0 + r - 2, 55, 100, 7)
        b.append(e2 + rotulo(x, y0 + r + 70, str(k + 1), 10, 'middle', AZ, 700))
    b.append(rotulo(x0 + L / 2, y0 + r + 88, 'electrodos de registro (1 a 7)', 10, 'middle', AZ, 700))
    b.append(llamada(xi + 240, y0 + 6, xi + 330, y0 + 52, ['corriente axial (por dentro): cada vez menos'], anchor='end', color='#8a4a3a', size=9.5))
    b.append(llamada(xi + 40, y0 - r - 30, xi + 90, y0 - r - 70, ['lo que se escapa por los canales en cada tramo'], color='#c0392b', size=9.5))
    return SVG(650, 290, ''.join(b))

def fig_trazas_dendrita():
    b = []
    dist = [-0.5, 0, 0.5, 1.0, 1.5, 2.0, 2.5]
    for k, x in enumerate(dist):
        amp = 4.5 * math.exp(-abs(x) / LAMBDA)
        tr = 2 + 6 * abs(x)
        g = Graf(10 + k * 90, 20, 80, 80, -5, 45, -65.6, -59.5)
        g.raw(f'<rect x="{f(g.X(-5))}" y="{f(g.Y(-59.5))}" width="80" height="80" fill="#eef3ee" rx="3"/>')
        def v(t, amp=amp, tr=tr):
            if t < 0: return -65
            if t < 25: return -65 + amp * (1 - math.exp(-t / tr))
            return -65 + amp * (1 - math.exp(-25 / tr)) * math.exp(-(t - 25) / tr)
        g.curva(v, color='#222', w=1.8)
        g.texto(20, -59.5, str(k + 1), 10, 'middle', AZ, 700, dy=-5)
        g.texto(20, -65.6, f'{x:g} mm'.replace('.', ',').replace('-', '−'), 9, 'middle', '#444', dy=12)
        g.texto(44, -65 + amp, f'{amp:.1f}'.replace('.', ','), 8.5, 'end', ROJ, 700, dy=-4)
        b.append(g.svg())
    b.append(rotulo(325, 132, 'Cada recuadro: lo que registra cada electrodo (la misma escala). Número rojo: mV que sube.', 10, 'middle', '#333', 700))
    g = Graf(60, 160, 540, 150, -0.6, 2.9, -66, -49)
    g.ejes('distancia al punto de inyección (mm)', 'V (mV)')
    g.ticks_x([-0.5, 0, 0.5, 1, 1.5, 2, 2.5], fmt=lambda v: f'{v:g}'.replace('.', ',').replace('-', '−'))
    g.ticks_y([-65, -60, -55, -50])
    g.guia(y=-50, color=ROJ).texto(2.9, -50, 'umbral', 9.5, 'end', ROJ, 700, dy=-4)
    g.guia(y=-65, color='#777').texto(2.9, -65, 'reposo', 9.5, 'end', '#777', 700, dy=-4)
    g.curva(lambda x: -65 + 4.5 * math.exp(-abs(x) / LAMBDA), color='#222', w=2.4, n=300)
    g.puntos([(x, -65 + 4.5 * math.exp(-abs(x) / LAMBDA)) for x in dist], ROJ)
    g.guia(x=LAMBDA, y=-65 + 4.5 * math.exp(-1), color=AZ).guia(y=-65 + 4.5 * math.exp(-1), x=LAMBDA, hasta_x=0, color=AZ)
    g.texto(LAMBDA, -65 + 4.5 * math.exp(-1), '37 % (x = λ)', 9.5, 'start', AZ, 700, dx=5, dy=-5)
    return SVG(650, 345, ''.join(b) + g.svg())

# ------------------------------------------------------------------ 13. circuito equivalente de la dendrita
def fig_escalera():
    b = []
    x0, y0, L, r = 40, 60, 560, 30
    b.append(cilindro_h(x0, y0, L, r, 'dend', corte=True))
    for k in range(1, 6):
        x = x0 + k * L / 6
        b.append(f'<path d="M{f(x)},{f(y0-r)} A{f(r*.32)},{f(r)} 0 0 1 {f(x)},{f(y0+r)}" fill="none" stroke="#8a4a3a" stroke-dasharray="4 3"/>')
    for k in range(6):
        b.append(ion(x0 + 40 + k * L / 6, y0 + 4, 5, 'K'))
        b.append(flecha([(x0 + 50 + k * L / 6, y0 + 4), (x0 + 75 + k * L / 6, y0 + 4)], 2, '#8a4a3a'))
    b.append(rotulo(x0 - 6, y0 - r - 8, 'un tramo de 1 cm = un «parche» de membrana', 10, 'start', '#7a3b2e', 700))
    T, B = 150, 250
    b.append(rotulo(x0, T - 8, 'Líquido extracelular', 10, 'start', '#555', 700) + rotulo(x0, B + 22, 'Citoplasma', 10, 'start', '#555', 700))
    b.append(linea(x0 + 10, T, x0 + L, T, '#333', 1.6))
    xs = [x0 + 60 + k * L / 6 for k in range(6)]
    for i, x in enumerate(xs):
        b.append(linea(x, T, x, T + 18) + linea(x, B - 18, x, B))
        b.append(linea(x - 18, T + 18, x + 18, T + 18, '#333', 1.4) + linea(x - 18, B - 18, x + 18, B - 18, '#333', 1.4))
        b.append(resist_v(x - 18, T + 18, B - 18, MOR, amp=4) + capac_v(x + 18, T + 18, B - 18, AZ, ancho=8, signos=False))
        if i < 5:
            b.append(resist_h(x, xs[i + 1], B, '#8a4a3a', amp=4))
    b.append(linea(x0 + 10, B, xs[0], B, '#333', 1.6) + linea(xs[-1], B, x0 + L, B, '#333', 1.6))
    b.append(rotulo(xs[0] - 30, (T + B) / 2 + 4, sb('r','m'), 13, 'end', MOR, 700))
    b.append(rotulo(xs[0] + 32, (T + B) / 2 + 4, sb('c','m'), 13, 'start', AZ, 700))
    b.append(rotulo((xs[0] + xs[1]) / 2, B + 24, sb('r','a'), 13, 'middle', '#8a4a3a', 700))
    b.append(rotulo(325, B + 50, sb('r','m') + ': canales de ese tramo (hacia fuera) · ' + sb('c','m') + ': bicapa de ese tramo · ' + sb('r','a') + ': citoplasma (a lo largo)', 9.5, 'middle', '#333'))
    b.append(rotulo(325, B + 52, '', 9, 'middle'))
    return SVG(650, 315, ''.join(b))

# ------------------------------------------------------------------ 14. constante de longitud
def fig_lambda():
    lam = 1
    g = Graf(70, 30, 500, 210, -3.2, 3.2, 0, 1.1)
    g.ejes('distancia (x)', 'ΔV', y_en=0)
    g.curva(lambda x: math.exp(-abs(x) / lam), color='#9c2a1c', w=2.6, n=400)
    g.ticks_x([-3, -2, -1, 1, 2, 3], fmt=lambda v: f'{v:g}λ'.replace('-', '−'))
    g.ticks_y([1, math.exp(-1), math.exp(-2), math.exp(-3)], en=0, fmt=lambda v: f'{v*100:.0f} %')
    for k, col in [(1, AZ), (2, '#6c8fbf'), (3, '#9db3d1')]:
        y = math.exp(-k)
        g.guia(x=k, y=y, color=col).guia(y=y, x=k, hasta_x=0, color=col)
        g.guia(x=-k, y=y, color=col).guia(y=y, x=-k, hasta_x=0, color=col)
    g.texto(0, 1, 'V', 11, 'start', '#222', 700, dx=8, dy=4).texto(0, 1, '0', 8, 'start', '#222', 700, dx=15, dy=7)
    g.texto(1, math.exp(-1), 'cae al 37 %', 10, 'start', AZ, 700, dx=6, dy=-4)
    g.texto(0, 0, 'punto donde entra la corriente', 9.5, 'middle', '#555', dy=40)
    return SVG(620, 290, g.svg())

def fig_lambda_factores():
    b = []
    # grosor
    b.append(rotulo(150, 18, 'Dendrita fina', 11.5, 'middle', '#222', 700))
    b.append(cilindro_h(30, 70, 240, 12, 'dend', corte=True))
    b.append(rotulo(470, 18, 'Dendrita gruesa', 11.5, 'middle', '#222', 700))
    b.append(cilindro_h(350, 70, 240, 30, 'dend', corte=True))
    for x0, r, lam in [(30, 12, 60), (350, 30, 150)]:
        for k in range(6):
            x = x0 + 20 + k * 40
            a = math.exp(-(x - x0 - 20) / lam)
            b.append(flecha([(x, 70 - r + 4), (x, 70 - r - 8 - 22 * a)], 1 + 5 * a, '#c0392b'))
        b.append(flecha([(x0 + 10, 70), (x0 + 10 + lam * 1.3, 70)], 3 + r * .15, '#8a4a3a', cabeza=2))
    b.append(rotulo(150, 112, 'sección pequeña → ' + sb('r','a') + ' alta → λ pequeña', 10, 'middle', '#7a3b2e', 700))
    b.append(rotulo(470, 128, 'sección grande → ' + sb('r','a') + ' baja → λ grande', 10, 'middle', '#7a3b2e', 700))
    # canales
    b.append(rotulo(150, 165, 'Muchos canales abiertos', 11.5, 'middle', '#222', 700))
    b.append(rotulo(470, 165, 'Pocos canales abiertos', 11.5, 'middle', '#222', 700))
    for x0, n, lam in [(30, 12, 70), (350, 3, 200)]:
        b.append(cilindro_h(x0, 215, 240, 20, 'dend', corte=True))
        for k in range(n):
            x = x0 + 15 + k * (220 / n)
            a = math.exp(-(x - x0 - 15) / lam)
            b.append(f'<ellipse cx="{f(x)}" cy="{f(197)}" rx="4" ry="2.2" fill="#4b2a86"/>')
            b.append(flecha([(x, 197), (x, 185 - 18 * a)], 1 + 4 * a, '#c0392b'))
        b.append(flecha([(x0 + 10, 215), (x0 + 10 + lam * .9, 215)], 4, '#8a4a3a', cabeza=2))
    b.append(rotulo(150, 260, sb('r','m') + ' baja: se escapa mucha corriente → λ pequeña', 10, 'middle', MOR, 700))
    b.append(rotulo(470, 260, sb('r','m') + ' alta: se escapa poca → λ grande', 10, 'middle', MOR, 700))
    b.append(rotulo(150, 106 + 6, '', 1))
    return SVG(650, 285, ''.join(b))

# ------------------------------------------------------------------ 15. propagación según λ (diapositiva 17)
def mini_traza(x0, y0, amp, ap=False, w=80, h=46):
    g = Graf(x0, y0, w, h, 0, 20, -2, 12 if not ap else 110)
    g.raw(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#f7f3ec" rx="3"/>')
    if ap:
        g.curva(lambda t: 0 if t < 4 else 100 * math.exp(-((t - 5) / .6) ** 2) - (6 * math.exp(-((t - 7) / 1.4) ** 2)), color='#222', w=1.8, n=300)
    else:
        g.curva(lambda t: 0 if t < 3 else amp * (math.exp(-(t - 3) / 6) - math.exp(-(t - 3) / .8)) / .7, color='#222', w=1.8, n=200)
    return g.svg()

def fig_propagacion_lambda():
    b = []
    b.append(tubo('M90,170 C160,170 200,170 230,130 L300,120', 9))
    b.append(tubo('M150,170 C200,180 230,215 300,232', 9))
    b.append(soma(80, 170, 34))
    b.append(rotulo(80, 230, 'A', 14, 'middle', '#222', 700))
    for cy, lam, amp, col in [(120, '1 mm', 9, 'dend'), (232, '0,1 mm', 2.2, 'dend')]:
        b.append(f'<circle cx="303" cy="{cy}" r="7" fill="url(#soma2)" stroke="#a88a4a"/>')
        b.append(tubo(f'M316,{cy} C380,{cy} 440,{cy} 480,{cy}', 12 if lam == '1 mm' else 5))
        b.append(soma(505, cy, 28, nucleo=False))
        b.append(tubo(f'M533,{cy} L630,{cy}', 7))
        b.append(f'<rect x="533" y="{cy-6}" width="18" height="12" fill="url(#s_pos)" opacity=".7"/>')
        b.append(rotulo(505, cy + 4, 'B' if lam == '1 mm' else 'C', 13, 'middle', '#222', 700))
        b.append(rotulo(400, cy - (16 if lam == '1 mm' else 12), f'λ = {lam}', 11, 'middle', MOR, 700))
        b.append(mini_traza(340, cy + (18 if lam == '1 mm' else 16), 9))
        b.append(mini_traza(545, cy + 18, amp))
        b.append(rotulo(585, cy + 76, 'en la zona gatillo', 9, 'middle', '#555'))
        b.append(rotulo(380, cy + 76, 'junto a la sinapsis', 9, 'middle', '#555'))
    b.append(mini_traza(30, 50, 0, ap=True, w=90, h=60))
    b.append(rotulo(75, 40, 'potencial de acción en A', 9, 'middle', '#555'))
    return SVG(650, 338, ''.join(b))

# ------------------------------------------------------------------ 16. sumación espacial (viñetas)
def arbol(x0, y0, act1=False, act2=False):
    s = []
    s.append(tubo(f'M{x0+20},{y0+30} C{x0+60},{y0+40} {x0+90},{y0+70} {x0+125},{y0+92}', 6))
    s.append(tubo(f'M{x0+20},{y0+150} C{x0+60},{y0+140} {x0+90},{y0+110} {x0+125},{y0+95}', 9))
    s.append(tubo(f'M{x0+130},{y0+95} L{x0+200},{y0+95}', 11, 'dend'))
    for i in range(3):
        s.append(f'<rect x="{x0+150+i*16}" y="{y0+87}" width="12" height="16" rx="5" fill="url(#v_mielina)" stroke="#8a7a2a" stroke-width=".6" opacity="0"/>')
    s.append(soma(x0 + 128, y0 + 95, 16, nucleo=False))
    el, top = electrodo(x0 + 140, y0 + 84, 40, -60, 6)
    s.append(el)
    for (xx, yy, on, col, n) in [(x0 + 22, y0 + 30, act1, ROJ, '1'), (x0 + 22, y0 + 150, act2, ROJ, '2')]:
        s.append(f'<circle cx="{xx-6}" cy="{yy}" r="7" fill="url(#soma2)" stroke="#a88a4a"/>')
        s.append(rotulo(xx - 18, yy + 4, n, 11, 'end', '#222', 700))
        if on:
            s.append(flecha([(xx - 26, yy - 14), (xx - 10, yy - 4)], 3.4 if n == '1' else 5, col))
    return s

def fig_espacial_vinetas():
    b = []
    casos = [(True, False, 3, 'Solo la aferencia 1', 'pequeña: llega poco'),
             (False, True, 7, 'Solo la aferencia 2', 'mayor, pero no llega al umbral'),
             (True, True, 10, 'Las dos a la vez', 'se suman en el soma → umbral')]
    for k, (a1, a2, amp, tit, sub) in enumerate(casos):
        x0 = k * 215
        b += arbol(x0 + 20, 10, a1, a2)
        g = Graf(x0 + 30, 200, 170, 80, 0, 20, -1, 11)
        g.raw(f'<rect x="{x0+30}" y="200" width="170" height="80" fill="#f7f3ec" rx="3"/>')
        g.guia(y=9.5, color=ROJ).texto(20, 9.5, 'umbral', 8.5, 'end', ROJ, dy=-3)
        def p(t, a): return 0 if t < 3 else a * (math.exp(-(t - 3) / 5) - math.exp(-(t - 3) / 1)) / .54
        if a1 and a2:
            g.curva(lambda t: p(t, 3), color='#999', w=1.2, dash='3 2').curva(lambda t: p(t, 7), color='#999', w=1.2, dash='3 2')
        g.curva(lambda t: p(t, amp), color='#222', w=2)
        b.append(g.svg())
        b.append(rotulo(x0 + 115, 302, tit, 11, 'middle', '#222', 700))
        b.append(rotulo(x0 + 115, 316, sub, 9.5, 'middle', '#444'))
    b.append(rotulo(640, 334, '(números rojos = sinapsis; el electrodo registra en el soma)', 9, 'end', '#9b7b55', italic=True))
    return SVG(650, 340, ''.join(b))

def fig_temporal_vs_espacial():
    b = []
    b.append(rotulo(160, 18, 'TEMPORAL: una aferencia, varias veces seguidas', 11, 'middle', '#222', 700))
    b.append(rotulo(490, 18, 'ESPACIAL: varias aferencias a la vez', 11, 'middle', '#222', 700))
    # temporal: una sinapsis con 4 descargas
    b.append(tubo('M60,110 L230,110', 12))
    b.append(soma(250, 110, 22, nucleo=False))
    b.append(f'<circle cx="52" cy="110" r="9" fill="url(#soma2)" stroke="#a88a4a"/>')
    for i in range(4):
        b.append(flecha([(10 + i * 8, 70 + i * 4), (40, 100)], 2.2, ROJ) if i == 0 else '')
    b.append(rotulo(52, 140, '1 sinapsis · 4 disparos', 9.5, 'middle', ROJ, 700))
    b.append(rotulo(160, 175, 'depende de τ (y de la frecuencia)', 10.5, 'middle', MOR, 700))
    # espacial
    for yy in (60, 110, 160):
        b.append(tubo(f'M{390},{yy} C430,{yy} 470,110 540,110', 8))
        b.append(f'<circle cx="382" cy="{yy}" r="8" fill="url(#soma2)" stroke="#a88a4a"/>')
        b.append(flecha([(350, yy - 12), (372, yy - 4)], 2.6, ROJ))
    b.append(soma(560, 110, 22, nucleo=False))
    b.append(rotulo(490, 190, 'depende de λ (y de la distancia al soma)', 10.5, 'middle', MOR, 700))
    return SVG(650, 200, ''.join(b))

def sub(x, y, t, color='#555', size=9.5, peso=400):
    return rotulo(x, y, t, size, 'middle', color, peso)

# ------------------------------------------------------------------ morfología neuronal (5 neuronas en 3D)
def _rama(x, y, ang, L, w, prof, rnd, abre=28, out=None, dens=2, decae=.72):
    if out is None: out = []
    a = math.radians(ang)
    x2, y2 = x + L * math.cos(a), y + L * math.sin(a)
    cx, cy = (x + x2) / 2 + rnd.uniform(-L, L) * .12, (y + y2) / 2 + rnd.uniform(-L, L) * .12
    out.append((prof, f'M{f(x)},{f(y)} Q{f(cx)},{f(cy)} {f(x2)},{f(y2)}', w))
    if prof > 0:
        for k in range(dens):
            da = (k - (dens - 1) / 2) * abre * 2 / max(1, dens - 1) + rnd.uniform(-8, 8) if dens > 1 else rnd.uniform(-10, 10)
            _rama(x2, y2, ang + da, L * rnd.uniform(.62, .82), max(.8, w * decae), prof - 1, rnd, abre, out, dens, decae)
    return out

def _pintar(ramas, color='dend'):
    return ''.join(tubo(d, w, color) for p, d, w in sorted(ramas, key=lambda r: -r[2]))

def _axon(x, y, L, w=3.2):
    return tubo(f'M{f(x)},{f(y)} C{f(x+4)},{f(y+L*.4)} {f(x-6)},{f(y+L*.7)} {f(x)},{f(y+L)}', w, 'mielina') + rotulo(x + 6, y + L - 4, 'axón', 9, 'start', '#7a5a2a', 700)

def fig_morfologias():
    b = []
    W = 136
    # 1 motoneurona
    rnd = random.Random(3); x, y = 68, 140; r = []
    for k in range(7):
        ang = -90 + k * 52 + rnd.uniform(-10, 10)
        if 60 < (ang % 360) < 120: continue
        r += _rama(x, y, ang, 24, 5, 3, rnd, 24)
    b.append(_pintar(r) + _axon(x, y + 12, 95) + soma(x, y, 14))
    b.append(sub(x, 20, 'Motoneurona', '#333', 10.5, 700) + sub(x, 33, 'médula espinal', '#777', 9))
    # 2 mitral
    rnd = random.Random(5); x = W + 68; r = []
    r += [(5, f'M{x},{170} C{x-6},120 {x+8},90 {x},62', 4.2)]
    for k in range(9): r += _rama(x, 62, -90 + (k - 4) * 22, 10, 1.8, 2, rnd, 30)
    for ang in (150, 30, 200, -20): r += _rama(x, 170, ang, 22, 3.6, 2, rnd, 22)
    b.append(_pintar(r) + _axon(x, 182, 85) + soma(x, 172, 12))
    b.append(sub(x, 20, 'Célula mitral', '#333', 10.5, 700) + sub(x, 33, 'bulbo olfatorio', '#777', 9))
    # 3 piramidal
    rnd = random.Random(8); x = 2 * W + 68; r = []
    r += [(5, f'M{x},{180} C{x+3},140 {x-4},100 {x},72', 5)]
    for yy, s_ in ((150, 1), (128, -1), (106, 1), (86, -1)): r += _rama(x, yy, -90 + s_ * 55, 19, 2.4, 2, rnd, 22)
    for k in range(5): r += _rama(x, 72, -90 + (k - 2) * 28, 14, 2.4, 2, rnd, 24)
    for ang in (160, 120, 60, 20): r += _rama(x, 186, ang, 26, 3.4, 2, rnd, 24)
    b.append(_pintar(r) + _axon(x, 196, 70))
    b.append(f'<path d="M{x-13},{196} L{x},{168} L{x+13},{196} Q{x},{202} {x-13},{196} Z" fill="url(#soma)" stroke="#8a4a3a"/>')
    b.append(sub(x, 20, 'Célula piramidal', '#333', 10.5, 700) + sub(x, 33, 'corteza cerebral', '#777', 9))
    # 4 Purkinje
    rnd = random.Random(11); x = 3 * W + 68; r = []
    r += [(6, f'M{x},{196} L{x},{170}', 6)]
    for k in range(3): r += _rama(x, 170, -90 + (k - 1) * 30, 26, 4.4, 5, rnd, 20, dens=2, decae=.66)
    b.append(_pintar(r) + _axon(x, 206, 60) + soma(x, 200, 11))
    b.append(sub(x, 20, 'Célula de Purkinje', '#333', 10.5, 700) + sub(x, 33, 'cerebelo', '#777', 9))
    # 5 ganglionar
    rnd = random.Random(14); x = 4 * W + 68; r = []
    for k in range(6): r += _rama(x, 120, -90 + (k - 2.5) * 26, 18, 3, 3, rnd, 24)
    b.append(_pintar(r) + _axon(x, 130, 140) + soma(x, 124, 11))
    b.append(sub(x, 20, 'Célula ganglionar', '#333', 10.5, 700) + sub(x, 33, 'retina', '#777', 9))
    b.append(sub(5 * W / 2, 292, 'Las dendritas pueden medir cientos de micras o más: una sinapsis lejana tiene que recorrer mucha membrana hasta el soma', '#555', 9.5))
    return SVG(5 * W, 300, ''.join(b))

# ------------------------------------------------------------------ electricidad desde cero: la analogía del agua
def fig_analogia():
    b = []
    # depósito alto y bajo unidos por tubería estrecha
    def deposito(x, y, w, h, nivel, txt):
        s = sombra(x + w / 2, y + h + 6, w * .6, 7)
        s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#f3f8fb" stroke="#7d97aa" stroke-width="1.4"/>'
        s += f'<rect x="{x+1}" y="{y+h*(1-nivel)}" width="{w-2}" height="{h*nivel-1}" fill="url(#agua)"/>'
        s += f'<ellipse cx="{x+w/2}" cy="{y+h*(1-nivel)}" rx="{w/2-1}" ry="5" fill="#cfe8f7" stroke="#8cc0e4"/>'
        s += f'<rect x="{x+4}" y="{y+5}" width="4" height="{h-12}" rx="2" fill="#fff" opacity=".6"/>'
        return s + sub(x + w / 2, y + h + 22, txt, '#333', 10, 700)
    b.append(rotulo(205, 22, 'La idea con agua', 12, 'middle', AZ, 700))
    b.append(deposito(80, 50, 80, 150, .85, 'mucha agua'))
    b.append(deposito(250, 50, 80, 150, .3, 'poca agua'))
    b.append(f'<rect x="160" y="182" width="90" height="10" fill="url(#c_vidrio)" stroke="#7d97aa"/>')
    b.append(f'<rect x="195" y="184" width="22" height="6" fill="#7d97aa"/>')
    b.append(flecha([(164, 187), (190, 187)], 2.4, AZ) + flecha([(220, 187), (246, 187)], 2.4, AZ))
    b.append(linea(70, 50 + 150 * .15, 70, 50 + 150 * .7, '#c0392b', 1.2) + flecha([(70, 120), (70, 157)], 1.6, '#c0392b'))
    b.append(rotulo(60, 100, 'diferencia', 9, 'end', '#c0392b', 700) + rotulo(60, 112, 'de altura', 9, 'end', '#c0392b', 700))
    b.append(llamada(206, 184, 206, 232, ['estrechamiento', '= freno al paso'], 'middle', '#555', 9.5))
    # columna de equivalencias
    filas = [('diferencia de altura', 'VOLTAJE (V, en mV)', 'lo que empuja a las cargas'),
             ('agua por segundo', 'CORRIENTE (I, en nA o pA)', 'cargas que cruzan por segundo'),
             ('tubería estrecha', 'RESISTENCIA (R)', 'freno al paso (la conductancia g es lo contrario)'),
             ('globo que se llena', 'CONDENSADOR (C)', 'almacena carga a los dos lados de la bicapa')]
    b.append(rotulo(378, 40, 'agua', 10, 'start', '#777', 700) + rotulo(530, 40, 'electricidad (membrana)', 10, 'start', '#777', 700))
    for i, (a, e, d) in enumerate(filas):
        y = 70 + i * 52
        b.append(f'<rect x="372" y="{y-16}" width="330" height="44" rx="6" fill="{["#eaf3fb","#fdf1e4","#eef6ea","#f4eefa"][i]}"/>')
        b.append(rotulo(378, y, a, 9.5, 'start', '#333', 700) + rotulo(530, y, e, 10, 'start', [AZ, NAR, VER, MOR][i], 700) + rotulo(530, y + 15, d, 8.8, 'start', '#555'))
        b.append(flecha([(500, y - 3), (524, y - 3)], 1.4, '#999'))
    b.append(rotulo(378, 290, 'Ley de Ohm: más empuje o menos freno → más corriente (I = g · V)', 10.5, 'start', '#222', 700))
    return SVG(710, 300, ''.join(b))
