"""Figuras 3D nuevas del Tema 11 (sustituyen a esquemas planos y diapositivas). Las mete ins_t11.py."""
import sys, math, random
sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/herramientas')
from dibujos3d import *
from figs_t11 import SVG, llamada, sensor_s4, canal_vd, sb, AZ, MOR, NAR, VER, ROJ, GRI

def sub(x, y, t, color='#555', size=10, peso=400, anchor='middle'):
    return rotulo(x, y, t, size, anchor, color, peso)

def traza(pts, color, w=2.2, dash=None):
    d = 'M' + ' L'.join(f'{f(x)},{f(y)}' for x, y in pts)
    da = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round"{da}/>'

def pa_curva(x0, y0, w, h, ancho=0.18, meseta=0.0, pico=1.0):
    """Potencial de acción esquemático dentro de una caja (x0,y0 = esquina inferior izquierda)."""
    pts = []
    for i in range(121):
        u = i / 120
        if u < .15: v = 0
        elif u < .15 + ancho * .25: v = pico * (u - .15) / (ancho * .25)
        elif u < .15 + ancho * .25 + meseta: v = pico * (.95 - .25 * (u - .15 - ancho * .25) / max(meseta, 1e-6))
        else:
            t = u - .15 - ancho * .25 - meseta
            top = pico * (.7 if meseta else 1)
            v = top * math.exp(-t / (ancho * .25)) - .12 * math.exp(-t / (ancho * .9)) * (1 - math.exp(-t / (ancho * .1)))
        pts.append((x0 + u * w, y0 - h * (.25 + .7 * v)))
    return traza(pts, ROJ, 2.2)

def caja_graf(x0, y0, w, h, tit, escala):
    s = f'<rect x="{f(x0)}" y="{f(y0-h)}" width="{f(w)}" height="{f(h)}" rx="4" fill="#fbf7f0" stroke="#e2d6c4"/>'
    s += sub(x0 + w / 2, y0 - h - 6, tit, '#333', 9.5, 700) + sub(x0 + w - 4, y0 + 12, escala, '#777', 8.5, 400, 'end')
    return s

# ------------------------------------------------------------------ PA como unidad de información
def fig_pa_info():
    b = []
    # neurona 3D: dendritas, soma, axón mielinizado y terminal sobre músculo
    rnd = random.Random(4)
    for ang in (200, 230, 260, 300, 330, 160):
        a = math.radians(ang)
        x2, y2 = 110 + 60 * math.cos(a), 120 + 55 * math.sin(a)
        b.append(tubo(f'M110,120 Q{f(110+35*math.cos(a)+rnd.uniform(-8,8))},{f(120+30*math.sin(a))} {f(x2)},{f(y2)}', 5, 'dend'))
        for k in (-1, 1):
            b.append(tubo(f'M{f(x2)},{f(y2)} l{f(18*math.cos(a+k*.5))},{f(18*math.sin(a+k*.5))}', 2.6, 'dend'))
    b.append(tubo('M120,128 C170,150 200,150 250,150', 4, 'dend'))
    for k in range(5):
        b.append(cilindro_h(258 + k * 50, 150, 40, 7, 'mielina'))
    b.append(tubo('M250,150 L520,150', 3, 'dend'))
    for k in range(5):
        b.append(cilindro_h(258 + k * 50, 150, 40, 7, 'mielina'))
    b.append(tubo('M520,150 C540,150 548,170 560,182', 3, 'dend'))
    b.append(f'<ellipse cx="575" cy="196" rx="70" ry="16" fill="url(#c_dend)" stroke="#8a4a3a"/>')
    b.append(sub(575, 222, 'músculo', '#7a3a2a', 9.5, 700))
    b.append(soma(110, 120, 22))
    b.append(sub(110, 40, 'dendritas: reciben', '#555', 9.5, 700) + sub(330, 130, 'axón (mielina): conduce el PA', '#7a5a2a', 9.5, 700))
    for xx in (300, 400, 500):
        b.append(flecha([(xx - 20, 172), (xx + 10, 172)], 2, ROJ))
    # cuatro registros
    datos = [('axón gigante de calamar', '0–4 ms', .18, 0), ('nodo de Ranvier de conejo', '0–4 ms', .12, 0),
             ('músculo esquelético de rana', '0–10 ms', .2, 0), ('aurícula de cobaya', '0–400 ms', .14, .35)]
    for i, (t, e, an, me) in enumerate(datos):
        x0 = 20 + i * 165
        b.append(caja_graf(x0, 340, 145, 80, t, e))
        b.append(pa_curva(x0 + 4, 336, 137, 72, an, me))
    b.append(sub(340, 362, 'Siempre la misma idea (subir rápido por encima de 0 mV y volver), pero cada célula con su forma y su duración', '#444', 9.5, 700))
    return SVG(680, 372, ''.join(b))

# ------------------------------------------------------------------ el primer registro (1939)
def fig_hh1939():
    b = []
    # axón gigante en un baño de agua de mar, con un capilar de vidrio metido a lo largo
    b.append('<rect x="20" y="70" width="330" height="120" rx="10" fill="url(#agua)" opacity=".6"/>')
    b.append(sub(30, 86, 'agua de mar', '#2f6f9f', 9, 700, 'start'))
    b.append(cilindro_h(40, 140, 300, 24, 'dend'))
    b.append(f'<rect x="110" y="137" width="200" height="5" rx="2.5" fill="url(#c_vidrio)" stroke="#7d97aa" stroke-width=".6"/>')
    b.append(f'<path d="M110,139 C80,139 60,90 50,30" fill="none" stroke="#9fb6c6" stroke-width="5"/>')
    b.append(llamada(200, 140, 210, 222, ['electrodo de vidrio con agua de mar', 'metido a lo largo del axón (≈ 0,5 mm)'], 'middle', '#333', 9.5))
    b.append(sub(185, 30, 'Axón gigante de calamar', '#333', 11, 700))
    # registro
    X0, Y0 = 390, 210
    b.append(f'<rect x="{X0}" y="20" width="270" height="200" rx="4" fill="#1c1c1c"/>')
    for k, (v, lab) in enumerate([(40, '+40'), (0, '0'), (-70, '−70')]):
        y = 200 - (v + 70) * 1.45
        b.append(linea(X0 + 30, y, X0 + 262, y, '#555', .6, '3,3') + rotulo(X0 + 26, y + 3, lab, 9, 'end', '#ddd'))
    pts = []
    for i in range(201):
        u = i / 200; t = u * 10
        v = -45 if t < 2 else (-45 + 85 * (t - 2) / .5 if t < 2.5 else -45 + 40 * math.exp(-(t - 2.5) / 1.0) - 18 * math.exp(-(t - 2.5) / 3) * (1 - math.exp(-(t - 2.5) / .4)))
        pts.append((X0 + 34 + u * 226, 200 - (v + 70) * 1.45))
    b.append(traza(pts, '#f3f3f3', 2.2))
    b.append(traza([(X0 + 34 + k * 7.5, 214 if k % 2 else 208) for k in range(31)], '#bbb', 1))
    b.append(sub(X0 + 135, 238, 'mV · abajo, marcas de tiempo (500 Hz = una cada 2 ms)', '#555', 9))
    b.append(sub(X0 + 135, 12, 'El primer potencial de acción registrado por dentro (1939)', '#333', 10, 700))
    b.append(sub(X0 + 200, 64, 'sube por encima de 0', '#f5b041', 9, 700))
    return SVG(670, 250, ''.join(b))

# ------------------------------------------------------------------ los tres canales del tema en una membrana 3D
def fig_tres_canales():
    import importlib
    sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema07')
    from figs_t07b import canal_simple
    b = []
    e = Escena(20, 160, k=.5, kz=.4)
    xs = [90, 330, 560]
    e.membrana(640, 24, h=36, r=5.2, huecos=[(x, 6, 52) for x in xs], semilla=12)
    p = [e.P(x, 6, 0) for x in xs]
    e.add(xs[0], -30, 0, canal_simple(p[0][0], p[0][1], 110, 70, 'protCl', True, 'K', 3))
    e.add(xs[1], -30, 0, canal_vd(p[1][0], p[1][1], 110, 74, 'protNa', 'cerrado', True, None))
    e.add(xs[2], -30, 0, canal_vd(p[2][0], p[2][1], 110, 74, 'protK', 'cerrado', False, None))
    b.append(e.svg())
    b.append(flecha([(p[0][0] + 26, p[0][1] + 50), (p[0][0] + 26, p[0][1] - 60)], 3, MOR))
    tit = [('Canal de K⁺ de fuga', VER, ['siempre abierto, no depende', 'del voltaje: marca el reposo']),
           ('Canal de Na⁺ voltaje-dependiente', NAR, ['2 compuertas: activación (S4, rápida)', 'e inactivación (bola IFM, ≈ 1 ms)']),
           ('Canal de K⁺ voltaje-dependiente', MOR, ['1 compuerta (S4), se abre DESPACIO', 'y no se inactiva'])]
    for (px, py), (t, c, ls) in zip(p, tit):
        b.append(sub(px, 270, t, c, 11, 700))
        for k, l in enumerate(ls):
            b.append(sub(px, 285 + k * 13, l, '#444', 9.5))
    b.append(rotulo(24, 60, 'FUERA', 9.5, 'start', GRI, 700) + rotulo(24, 240, 'DENTRO', 9.5, 'start', GRI, 700))
    b.append(sub(p[1][0] + 70, p[1][1] + 84, 'bola de inactivación', NAR, 9, 700, 'start'))
    return SVG(700, 320, ''.join(b))

# ------------------------------------------------------------------ Goldman: el tira y afloja con volumen
def fig_goldman3d():
    b = []
    X0, X1 = 70, 610
    def x_de(v): return X0 + (v + 89) / (61 + 89) * (X1 - X0)
    def poste(x, y, col, lab, val):
        c = CILINDROS[col]
        s = sombra(x, y + 44, 16, 4)
        s += f'<rect x="{f(x-11)}" y="{f(y-40)}" width="22" height="80" fill="url(#c_{col})" stroke="{c[0]}"/>'
        s += f'<ellipse cx="{f(x)}" cy="{f(y-40)}" rx="11" ry="4" fill="{c[2]}" stroke="{c[0]}"/>'
        s += sub(x, y - 50, lab, c[0], 10, 700) + sub(x, y + 58, val, '#555', 9)
        return s
    filas = [(105, 'REPOSO', 9, 1.2, -65, 'P_K grande', 'P_Na pequeña'),
             (245, 'PICO DEL POTENCIAL DE ACCIÓN', 4, 9, 31, 'P_K igual', 'P_Na ENORME')]
    for y, t, wk, wna, vm, lk, lna in filas:
        b.append(rotulo(20, y - 70, t, 11, 'start', '#222', 700))
        xm = x_de(vm)
        b.append(tubo(f'M{X0},{y} L{f(xm)},{y}', wk, 'protK') + tubo(f'M{f(xm)},{y} L{X1},{y}', wna, 'protNa'))
        b.append(poste(X0, y, 'protK', sb('E','K'), '−89 mV') + poste(X1, y, 'protNa', sb('E','Na'), '+61 mV'))
        b.append(esfera(xm, y, 13, 'gris') + sub(xm, y - 22, f'Vm = {vm:+d} mV'.replace('+-', '−').replace('-', '−'), '#222', 10.5, 700))
        b.append(sub((X0 + xm) / 2, y + 22, lk.replace('_K', '(K⁺)'), MOR, 9.5, 700) + sub((xm + X1) / 2, y + 22, lna.replace('_Na', '(Na⁺)'), NAR, 9.5, 700))
    b.append(sub(340, 330, 'La cuerda más gruesa (más permeabilidad) tira de Vm hacia su potencial de equilibrio, pero nunca llega a ninguno de los dos', '#444', 9.5, 700))
    return SVG(680, 340, ''.join(b))

# ------------------------------------------------------------------ el S4 se mueve: corriente de compuerta
def fig_s4_3d():
    b = []
    for i, (arriba, t) in enumerate([(False, 'Reposo: S4 abajo'), (True, 'Al despolarizar: el S4 sube')]):
        x0 = 10 + i * 220
        e = Escena(x0, 140, k=.5, kz=.4)
        e.membrana(180, 22, h=34, r=4.6, huecos=[(90, 4, 30)], semilla=20 + i)
        px, py = e.P(90, 4, 0)
        e.add(90, -30, 0, sensor_s4(px, py, 90, 20, arriba))
        b.append(e.svg())
        if arriba:
            b.append(flecha([(px + 26, py + 30), (px + 26, py - 30)], 3, ROJ))
        b.append(sub(x0 + 90, 238, t, '#333', 9.5, 700))
        b.append(rotulo(x0, 50, 'FUERA', 9, 'start', GRI, 700) + rotulo(x0, 220, 'DENTRO', 9, 'start', GRI, 700))
    # gráfica
    X0, Y0 = 470, 130
    b.append(linea(X0, Y0, X0 + 190, Y0, '#333', 1) + linea(X0, 30, X0, 230, '#333', 1))
    b.append(traza([(X0, Y0), (X0 + 10, Y0), (X0 + 12, Y0 - 70)] + [(X0 + 12 + k * 3, Y0 - 70 * math.exp(-k / 8)) for k in range(55)], MOR, 2.4))
    b.append(traza([(X0, Y0), (X0 + 20, Y0)] + [(X0 + 20 + k * 3, Y0 + 90 * (1 - math.exp(-k / 6)) * math.exp(-k / 22)) for k in range(55)], ROJ, 2, '5,3'))
    b.append(sub(X0 + 70, 50, 'I de compuerta: llega ANTES', MOR, 9.5, 700, 'start'))
    b.append(sub(X0 + 70, 225, 'I de Na⁺ (no a escala)', ROJ, 9.5, 700, 'start'))
    b.append(sub(X0 + 190, Y0 + 14, 'tiempo', '#555', 9, 400, 'end'))
    return SVG(670, 250, ''.join(b))

# ------------------------------------------------------------------ respuesta autorregenerativa en 3D
def fig_retro3d():
    b = []
    pasos = [(1, 'Se despolariza la membrana', 'abre'), (2, 'Se abren canales de Na⁺ VD', 'abierto'), (3, 'Entra Na⁺ → se despolariza más', 'entra')]
    centros = [(130, 120), (520, 120), (325, 300)]
    for (n, t, est), (cx, cy) in zip(pasos, centros):
        e = Escena(cx - 110, cy, k=.5, kz=.4)
        e.membrana(200, 22, h=30, r=4.6, huecos=[(70, 4, 26), (140, 4, 26)], semilla=40 + n,
                   cargas=(6, 6) if n == 1 else None)
        for x in (70, 140):
            px, py = e.P(x, 4, 0)
            e.add(x, -30, 0, canal_vd(px, py, 70, 40, 'protNa', 'cerrado' if n == 1 else 'abierto', True, 'Na' if n == 3 else None, 2))
        b.append(e.svg())
        if n == 3:
            for x in (70, 140):
                px, py = e.P(x, 4, 0)
                b.append(flecha([(px + 16, py - 46), (px + 16, py + 40)], 2.6, NAR))
        b.append(esfera(cx - 112, cy - 70, 11, 'nucleo', txt=str(n), tsize=11) + sub(cx - 96, cy - 66, t, '#222', 10.5, 700, 'start'))
    b.append(flecha([(250, 100), (330, 70), (410, 96)], 3, '#777'))
    b.append(flecha([(560, 190), (470, 260)], 3, '#777') + flecha([(200, 260), (110, 190)], 3, '#777'))
    b.append(sub(340, 380, 'Cada vuelta abre más canales: una vez pasado el umbral, solo para cuando se han abierto todos (y luego se inactivan)', ROJ, 9.5, 700))
    return SVG(680, 390, ''.join(b))
