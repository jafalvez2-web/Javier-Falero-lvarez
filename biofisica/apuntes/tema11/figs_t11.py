"""Figuras 3D del Tema 11 (potencial de acción). Las inserta ins_t11.py en tema11_apuntes.html."""
import sys, math, random
sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/herramientas')
from dibujos3d import *

def SVG(w, h, body, maxw=None):
    st = f' style="max-width:{maxw}mm"' if maxw else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"{st}>{defs()}{body}</svg>'

AZ, MOR, NAR, VER, ROJ, GRI = '#1d4a8c', '#5b3a99', '#b5650d', '#2b7a2a', '#9c2a1c', '#555'

def sb(l, i):
    return f'{l}<tspan baseline-shift="sub" font-size="70%">{i}</tspan>'

def llamada(x1, y1, x2, y2, t, anchor='start', color='#222', size=10.5, peso=700):
    s = linea(x1, y1, x2, y2, '#666', .8) + f'<circle cx="{f(x1)}" cy="{f(y1)}" r="2" fill="#666"/>'
    ts = t if isinstance(t, list) else [t]
    for i, tt in enumerate(ts):
        s += rotulo(x2 + (4 if anchor == 'start' else -4 if anchor == 'end' else 0), y2 + 4 + i * (size + 3),
                    tt, size, anchor, color, peso if i == 0 else 400)
    return s

# ------------------------------------------------------------------ canal voltaje-dependiente
def sensor_s4(x, yc, L, w, arriba, color='protG'):
    """Hélice S4 con sus cargas positivas (Arg/Lys). arriba=True: desplazada hacia fuera."""
    dy = -L * 0.16 if arriba else L * 0.16
    y1, y2 = yc - L / 2 + dy, yc + L / 2 + dy
    s = helice(x, y1, x, y2, w, color)
    for k in range(4):
        s += esfera(x, y1 + L * (0.18 + 0.21 * k), w * 0.34, 'pos', signo='+')
    return s

def canal_vd(cx, cy, alto=120, ancho=80, color='protNa', estado='cerrado', inactivacion=True,
             ion_tipo='Na', n_iones=3):
    """Canal voltaje-dependiente cortado por la mitad.
    estado: 'cerrado' (reposo), 'abierto' o 'inactivado' (abierto pero tapado por la partícula de inactivación)."""
    c = CILINDROS[color]
    top, bot = cy - alto / 2, cy + alto / 2
    abierto = estado in ('abierto', 'inactivado')
    s = []
    w = ancho * 0.17
    # pared del fondo
    s.append(f'<path d="M{f(cx-ancho*0.32)},{f(top+4)} Q{f(cx)},{f(top-3)} {f(cx+ancho*0.32)},{f(top+4)} '
             f'L{f(cx+ancho*0.3)},{f(bot-3)} Q{f(cx)},{f(bot+4)} {f(cx-ancho*0.3)},{f(bot-3)} Z" fill="{c[1]}" stroke="{c[0]}" stroke-width=".7"/>'
             f'<path d="M{f(cx-ancho*0.32)},{f(top+4)} Q{f(cx)},{f(top-3)} {f(cx+ancho*0.32)},{f(top+4)} '
             f'L{f(cx+ancho*0.3)},{f(bot-3)} Q{f(cx)},{f(bot+4)} {f(cx-ancho*0.3)},{f(bot-3)} Z" fill="#000" opacity=".3"/>')
    # agua del poro
    g = 1 if abierto else 0.12
    s.append(f'<path d="M{f(cx-ancho*0.14)},{f(top+2)} L{f(cx-ancho*0.045)},{f(top+alto*0.2)} '
             f'Q{f(cx-ancho*0.17)},{f(cy)} {f(cx-ancho*0.12*g)},{f(bot-alto*0.1)} L{f(cx-ancho*0.16*g)},{f(bot)} '
             f'L{f(cx+ancho*0.16*g)},{f(bot)} L{f(cx+ancho*0.12*g)},{f(bot-alto*0.1)} Q{f(cx+ancho*0.17)},{f(cy)} '
             f'{f(cx+ancho*0.045)},{f(top+alto*0.2)} L{f(cx+ancho*0.14)},{f(top+2)} Z" fill="url(#agua)" opacity=".95"/>')
    # sensores S4 por fuera (uno a cada lado)
    for sg in (-1, 1):
        s.append(sensor_s4(cx + sg * ancho * 0.62, cy, alto * 0.78, w * 0.95, abierto))
    # hélices del poro: S5 (fuera) y S6 (forran el poro; se cruzan abajo = compuerta de activación)
    for sg in (-1, 1):
        s.append(helice(cx + sg * ancho * 0.42, top + 5, cx + sg * ancho * 0.4, bot - 4, w, color))
        s.append(helice(cx + sg * ancho * 0.27, top + alto * 0.16, cx + sg * ancho * (0.15 if abierto else 0.035), bot, w * 0.95, color))
        # bucle P (filtro de selectividad)
        s.append(f'<path d="M{f(cx+sg*ancho*0.06)},{f(top+alto*0.2)} Q{f(cx+sg*ancho*0.08)},{f(top-2)} {f(cx+sg*ancho*0.4)},{f(top+5)}" '
                 f'fill="none" stroke="{c[0]}" stroke-width="{f(w*0.5)}" stroke-linecap="round"/>'
                 f'<path d="M{f(cx+sg*ancho*0.06)},{f(top+alto*0.2)} Q{f(cx+sg*ancho*0.08)},{f(top-2)} {f(cx+sg*ancho*0.4)},{f(top+5)}" '
                 f'fill="none" stroke="{c[2]}" stroke-opacity=".6" stroke-width="{f(w*0.18)}" stroke-linecap="round"/>')
        # unión S4–S5 (enlazador) por dentro
        s.append(f'<path d="M{f(cx+sg*ancho*0.62)},{f(bot-alto*0.06+(-alto*0.12 if abierto else alto*0.12))} '
                 f'Q{f(cx+sg*ancho*0.55)},{f(bot+6)} {f(cx+sg*ancho*0.27)},{f(bot+2)}" fill="none" stroke="{c[0]}" stroke-width="2.2"/>')
    # partícula de inactivación (lazo entre los dominios III y IV, con el motivo IFM)
    if inactivacion:
        ax, ay = cx + ancho * 0.32, bot + 3
        if estado == 'inactivado':
            bx, by = cx, bot - 2
            d = f'M{f(ax)},{f(ay)} C{f(ax+14)},{f(ay+22)} {f(bx+18)},{f(by+26)} {f(bx+4)},{f(by+8)}'
        else:
            bx, by = cx + ancho * 0.42, bot + alto * 0.3
            d = f'M{f(ax)},{f(ay)} C{f(ax+16)},{f(ay+10)} {f(bx+10)},{f(by-20)} {f(bx)},{f(by-ancho*0.08)}'
        s.append(f'<path d="{d}" fill="none" stroke="{c[0]}" stroke-width="3.4" stroke-linecap="round"/>'
                 f'<path d="{d}" fill="none" stroke="{c[2]}" stroke-width="1.2" stroke-linecap="round"/>')
        s.append(esfera(bx, by, ancho * 0.1, 'an', txt='IFM', tsize=ancho * 0.075))
    # iones
    if estado == 'abierto' and ion_tipo:
        for i in range(n_iones):
            yy = top + alto * (0.12 + 0.68 * i / max(1, n_iones - 1))
            s.append(ion(cx, yy, ancho * 0.065, ion_tipo))
    return ''.join(s)

def tira_membrana(x0, y0, W, alto_canal, ancho_canal, xc, semilla=4, h=None, r=6.0):
    """Trozo de membrana en perspectiva con un hueco para un canal en xc. Devuelve (Escena, px, py)."""
    h = h or alto_canal * 0.33
    e = Escena(x0, y0, k=.5, kz=.4)
    e.membrana(W, 26, h=h, r=r, huecos=[(xc, 6, ancho_canal * 0.62)], semilla=semilla)
    px, py = e.P(xc, 6, 0)
    return e, px, py

# ------------------------------------------------------------------ F1. los estados de los dos canales
def fig_estados_canales():
    paneles = [
        ('protNa', 'cerrado', True, 'Na', 'Canal de Na⁺ VD: cerrado', ['Reposo (−70 mV): el interior negativo', 'mantiene los S4 abajo y la', 'compuerta de activación cerrada']),
        ('protNa', 'abierto', True, 'Na', 'Canal de Na⁺ VD: abierto', ['Al despolarizar, los S4 (cargas +)', 'suben, se abre la compuerta', 'y entra Na⁺']),
        ('protNa', 'inactivado', True, 'Na', 'Canal de Na⁺ VD: inactivado', ['Al poco, la partícula IFM tapa', 'el poro por dentro: los S4 siguen', 'arriba, pero no pasa nada']),
    ]
    b = []
    W = 235
    for i, (col, est, ina, it, tit, txt) in enumerate(paneles):
        x0 = 10 + i * (W + 12)
        e, px, py = tira_membrana(x0, 150, W - 40, 120, 80, (W - 40) / 2 - 6, semilla=4 + i)
        e.add((W - 40) / 2 - 6, -30, 0, canal_vd(px, py, 120, 80, col, est, ina, it))
        b.append(e.svg())
        if est == 'abierto':
            b.append(ion(px, py - 92, 6, 'Na'))
            b.append(flecha([(px + 22, py - 80), (px + 22, py + 70)], 3.6, NAR))
        if est == 'inactivado':
            b.append(ion(px, py - 92, 6, 'Na'))
            b.append(rotulo(px + 26, py - 74, '✕', 16, 'middle', ROJ, 700))
        b.append(rotulo(x0 + W / 2 - 10, 22, tit, 12, 'middle', '#222', 700))
        for k, t in enumerate(txt):
            b.append(rotulo(x0 + W / 2 - 10, 268 + k * 14, t, 10.5, 'middle', '#444'))
        b.append(rotulo(x0 + 2, 52, 'FUERA', 9.5, 'start', GRI, 700))
        b.append(rotulo(x0 + 2, 232, 'DENTRO', 9.5, 'start', GRI, 700))
    # flechas entre paneles
    for i in range(2):
        x = 10 + (i + 1) * (W + 12) - 16
        b.append(flecha([(x - 10, 150), (x + 8, 150)], 3, '#777'))
    b.append(rotulo(375, 325, 'Vuelta al estado cerrado (desinactivación): solo cuando la membrana se repolariza, y tarda unos milisegundos.', 10.5, 'middle', ROJ, 700))
    return SVG(750, 340, ''.join(b))

def fig_canal_k_vd():
    b = []
    W = 300
    for i, (est, tit, txt) in enumerate([
            ('cerrado', 'Canal de K⁺ VD: cerrado', ['En reposo, cerrado (como el de Na⁺)']),
            ('abierto', 'Canal de K⁺ VD: abierto', ['Se abre al despolarizar, pero DESPACIO,', 'y no tiene partícula de inactivación'])]):
        x0 = 10 + i * (W + 20)
        e, px, py = tira_membrana(x0, 150, W - 60, 120, 80, (W - 60) / 2, semilla=9 + i)
        e.add((W - 60) / 2, -30, 0, canal_vd(px, py, 120, 80, 'protK', est, False, 'K'))
        b.append(e.svg())
        if est == 'abierto':
            b.append(ion(px, py + 88, 6, 'K'))
            b.append(flecha([(px + 22, py + 70), (px + 22, py - 80)], 3.6, MOR))
        b.append(rotulo(x0 + W / 2 - 20, 22, tit, 12, 'middle', '#222', 700))
        for k, t in enumerate(txt):
            b.append(rotulo(x0 + W / 2 - 20, 262 + k * 14, t, 10.5, 'middle', '#444'))
        b.append(rotulo(x0 + 2, 52, 'FUERA', 9.5, 'start', GRI, 700))
        b.append(rotulo(x0 + 2, 232, 'DENTRO', 9.5, 'start', GRI, 700))
    return SVG(640, 300, ''.join(b))

# ------------------------------------------------------------------ F2. las fases, en viñetas
def pa_v(t):
    """Forma aproximada de un potencial de acción (ms -> mV), reposo -70, pico +30, PHP -80."""
    if t < 1.0: return -70 + 15 * (t / 1.0) ** 2
    if t < 1.5: return -55 + 85 * ((t - 1.0) / 0.5) ** 1.3
    if t < 3.2: return 30 - 110 * ((t - 1.5) / 1.7) ** 1.4
    return -70 - 10 * math.exp(-(t - 3.2) / 0.5) * (1 - math.exp(-(t - 3.2) / 0.25)) * 2.2

def mini_traza(x, y, w, h, t_marca, color='#c0392b'):
    X = lambda t: x + w * t / 7
    Y = lambda v: y + h * (40 - v) / 130
    pts = ' '.join(f'{f(X(t/20))},{f(Y(pa_v(t/20)))}' for t in range(0, 141))
    s = (f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="#fbf8f3" stroke="#d9c7ad" stroke-width=".6"/>'
         + linea(x, Y(-70), x + w, Y(-70), '#bbb', .6, '3,2')
         + linea(x, Y(0), x + w, Y(0), '#ddd', .6, '1,2')
         + f'<polyline points="{pts}" fill="none" stroke="#333" stroke-width="1.4"/>'
         + f'<circle cx="{f(X(t_marca))}" cy="{f(Y(pa_v(t_marca)))}" r="3.6" fill="{color}" stroke="#fff" stroke-width="1"/>')
    return s

def fig_fases_vinetas():
    fases = [
        (0.3, 'cerrado', 'cerrado', '1. Reposo',
         ['Na⁺ VD y K⁺ VD cerrados.', 'Solo los canales de fuga:', 'Vm cerca de '+sb('E','K')]),
        (1.25, 'abierto', 'cerrado', '2. Despolarización',
         ['Se abren los Na⁺ VD (rápidos):', 'entra Na⁺ y Vm sube', 'hacia '+sb('E','Na')]),
        (1.55, 'abierto', 'abierto', '3. Pico (potencial invertido)',
         ['Muchos Na⁺ VD abiertos: Vm', 'llega a +30. Empiezan a abrirse', 'los K⁺ VD (lentos)']),
        (2.4, 'inactivado', 'abierto', '4. Repolarización',
         ['Na⁺ VD inactivados; K⁺ VD', 'abiertos: sale K⁺ y Vm', 'vuelve a bajar']),
        (3.7, 'cerrado', 'abierto', '5. Posthiperpolarización',
         ['Los K⁺ VD siguen abiertos un rato:', 'Vm se acerca más a '+sb('E','K')+' que', 'en reposo (−80 mV)']),
    ]
    b = []
    W = 196
    for i, (t, en, ek, tit, txt) in enumerate(fases):
        x0 = 6 + (i % 3) * (W + 6)
        oy = (i // 3) * 350
        b.append(f'<g transform="translate(0,{oy})">')
        b.append(f'<rect x="{f(x0)}" y="4" width="{W}" height="340" rx="8" fill="#fff" stroke="#e2d6c4"/>')
        b.append(rotulo(x0 + W / 2, 24, tit, 11.5, 'middle', '#222', 700))
        b.append(mini_traza(x0 + 18, 34, W - 36, 64, t))
        e = Escena(x0 + 4, 190, k=.5, kz=.4)
        e.membrana(W - 30, 20, h=24, r=4.6, huecos=[(48, 4, 30), (128, 4, 30)], semilla=20 + i)
        p1 = e.P(48, 4, 0); p2 = e.P(128, 4, 0)
        e.add(48, -30, 0, canal_vd(p1[0], p1[1], 74, 46, 'protNa', en, True, 'Na', 2))
        e.add(128, -30, 0, canal_vd(p2[0], p2[1], 74, 46, 'protK', ek, False, 'K', 2))
        b.append(e.svg())
        b.append(rotulo(p1[0], 260, 'Na⁺ VD', 9.5, 'middle', NAR, 700))
        b.append(rotulo(p2[0], 260, 'K⁺ VD', 9.5, 'middle', MOR, 700))
        if en == 'abierto':
            b.append(flecha([(p1[0] - 18, p1[1] - 46), (p1[0] - 18, p1[1] + 40)], 2.8, NAR))
        if ek == 'abierto':
            b.append(flecha([(p2[0] + 18, p2[1] + 40), (p2[0] + 18, p2[1] - 46)], 2.8 if t > 2 else 1.8, MOR))
        # signo de la carga a cada lado
        pos_dentro = i in (2,)
        b.append(rotulo(x0 + 10, 124, '−' if pos_dentro else '+', 14, 'start', AZ if pos_dentro else ROJ, 700))
        b.append(rotulo(x0 + 10, 244, '+' if pos_dentro else '−', 14, 'start', ROJ if pos_dentro else AZ, 700))
        for k, tt in enumerate(txt):
            b.append(rotulo(x0 + W / 2, 290 + k * 14, tt, 10.5, 'middle', '#444'))
        b.append('</g>')
    # leyenda en el hueco
    lx, ly = 6 + 2 * (W + 6) + 14, 350 + 40
    b.append(rotulo(lx, ly, 'Cómo leerlo', 12, 'start', '#222', 700))
    ley = [('Dorado: canal de Na⁺ VD', NAR), ('Morado: canal de K⁺ VD', MOR),
           ('Flecha hacia abajo: entra Na⁺', NAR), ('Flecha hacia arriba: sale K⁺', MOR),
           ('+ y − : qué cara de la', '#444'), ('membrana es positiva', '#444'),
           ('(en el pico se invierten)', '#444')]
    for k, (t, c) in enumerate(ley):
        b.append(rotulo(lx, ly + 24 + k * 17, t, 10.5, 'start', c, 700 if k < 4 else 400))
    return SVG(612, 700, ''.join(b))

# ------------------------------------------------------------------ utilidades 2,5D para el patch clamp
def bicapa_arco(cx, cy, R, a0, a1, r=3.4, h=8.5, n=None, cab='cab'):
    """Bicapa a lo largo de un arco (grados; 0 = derecha, 90 = abajo). Cabezas fuera y dentro, colas en medio."""
    L = math.radians(abs(a1 - a0)) * R
    n = n or max(4, int(L / (r * 2.1)))
    s = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        ux, uy = math.cos(a), math.sin(a)
        for sg in (1, -1):
            xh, yh = cx + (R + sg * h) * ux, cy + (R + sg * h) * uy
            xt, yt = cx + (R + sg * 1.2) * ux, cy + (R + sg * 1.2) * uy
            s.append(f'<line x1="{f(xh)}" y1="{f(yh)}" x2="{f(xt)}" y2="{f(yt)}" stroke="#c9a23e" stroke-width="2.2"/>')
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        ux, uy = math.cos(a), math.sin(a)
        for sg in (1, -1):
            s.append(esfera(cx + (R + sg * h) * ux, cy + (R + sg * h) * uy, r, cab, borde=False))
    return ''.join(s)

def bicapa_recta(x1, x2, y, r=3.4, h=8.5, cab='cab'):
    n = max(3, int((x2 - x1) / (r * 2.1)))
    s = []
    for i in range(n + 1):
        x = x1 + (x2 - x1) * i / n
        s.append(f'<line x1="{f(x)}" y1="{f(y-h)}" x2="{f(x)}" y2="{f(y+h)}" stroke="#c9a23e" stroke-width="2.2"/>')
    for i in range(n + 1):
        x = x1 + (x2 - x1) * i / n
        s.append(esfera(x, y - h, r, cab, borde=False) + esfera(x, y + h, r, cab, borde=False))
    return ''.join(s)

def canalito(x, y, w=16, hgt=26, color='protNa', abierto=True):
    c = CILINDROS[color]
    s = (f'<rect x="{f(x-w/2)}" y="{f(y-hgt/2)}" width="{f(w)}" height="{f(hgt)}" rx="4" fill="url(#c_{color})" stroke="{c[0]}" stroke-width=".7"/>')
    if abierto:
        s += f'<rect x="{f(x-w*0.13)}" y="{f(y-hgt/2)}" width="{f(w*0.26)}" height="{f(hgt)}" fill="url(#agua)"/>'
    return s

def pipeta(cx, y_punta, ancho_punta=56, alto=120, ancho_arriba=110, sol=True):
    """Pipeta de patch vista en corte: dos paredes de vidrio y la solución dentro."""
    wp = 7
    xl1, xr1 = cx - ancho_punta / 2, cx + ancho_punta / 2
    xl2, xr2 = cx - ancho_arriba / 2, cx + ancho_arriba / 2
    yt = y_punta - alto
    s = []
    if sol:
        s.append(f'<path d="M{f(xl1+wp)},{f(y_punta)} L{f(xl2+wp)},{f(yt)} L{f(xr2-wp)},{f(yt)} L{f(xr1-wp)},{f(y_punta)} Z" fill="url(#agua)" opacity=".9"/>')
    for (xa, xb, sg) in ((xl1, xl2, 1), (xr1, xr2, -1)):
        s.append(f'<path d="M{f(xa)},{f(y_punta)} L{f(xb)},{f(yt)} L{f(xb+sg*wp)},{f(yt)} L{f(xa+sg*wp)},{f(y_punta)} Z" '
                 f'fill="url(#c_vidrio)" stroke="#6b7f8c" stroke-width=".8"/>')
    s.append(f'<line x1="{f(cx)}" y1="{f(yt-18)}" x2="{f(cx)}" y2="{f(y_punta-alto*0.35)}" stroke="#8a8f96" stroke-width="2"/>')  # hilo de Ag/AgCl
    return ''.join(s)

# ------------------------------------------------------------------ F3. patch clamp: las configuraciones
def fig_patch_3d():
    b = []
    W = 186
    paneles = ['Célula adherida', 'Célula entera', 'Dentro-fuera', 'Fuera-fuera']
    descr = [['Sello de gigaohmios sobre un', 'trozo de membrana: se registra', 'el canal o los pocos canales', 'que hay debajo de la pipeta'],
             ['Succión: se rompe el parche.', 'La pipeta queda unida al', 'citoplasma: se registran las', 'corrientes de TODA la célula'],
             ['Desde «célula adherida», se tira', 'hacia arriba: el parche se', 'arranca con la cara de DENTRO', 'mirando al baño'],
             ['Desde «célula entera», se tira:', 'la membrana se cierra sobre sí', 'misma con la cara de FUERA', 'mirando al baño']]
    for i, tit in enumerate(paneles):
        x0 = 6 + i * (W + 6)
        cx = x0 + W / 2
        b.append(f'<rect x="{f(x0)}" y="4" width="{W}" height="362" rx="8" fill="#fff" stroke="#e2d6c4"/>')
        b.append(rotulo(cx, 24, f'{i+1}. {tit}', 11.5, 'middle', '#222', 700))
        if i in (0, 1):
            # célula: gran arco de membrana abajo
            R = 170
            ccx, ccy = cx, 205 + R
            a0, a1 = math.radians(228), math.radians(312)
            xa, ya = ccx + R * math.cos(a0), ccy + R * math.sin(a0)
            xb, yb = ccx + R * math.cos(a1), ccy + R * math.sin(a1)
            b.append(f'<path d="M{f(xa)},{f(ya)} A{R},{R} 0 0 1 {f(xb)},{f(yb)} L{f(xb)},285 L{f(xa)},285 Z" fill="url(#soma)" opacity=".5"/>')
            if i == 0:
                b.append(bicapa_arco(ccx, ccy, R, 230, 310))
                b.append(canalito(cx, 205, 14, 24))
            else:
                b.append(bicapa_arco(ccx, ccy, R, 230, 261))
                b.append(bicapa_arco(ccx, ccy, R, 279, 310))
            b.append(pipeta(cx, 196, 54, 150, 112))
            b.append(rotulo(cx, 250, 'citoplasma', 10, 'middle', '#8a4a3a', 700))
            if i == 1:
                b.append(flecha([(cx, 236), (cx, 160)], 2.6, '#2d6f9c'))
        else:
            b.append(pipeta(cx, 196, 54, 150, 112))
            if i == 2:
                b.append(bicapa_recta(cx - 26, cx + 26, 204))
                b.append(canalito(cx, 204, 14, 24))
                b.append(rotulo(cx, 238, 'cara de dentro', 10, 'middle', '#8a4a3a', 700))
                b.append(rotulo(cx, 251, 'hacia el baño', 10, 'middle', '#8a4a3a', 700))
            else:
                b.append(bicapa_arco(cx, 204, 24, -10, 190))
                b.append(canalito(cx, 228, 14, 24))
                b.append(rotulo(cx, 262, 'cara de fuera', 10, 'middle', '#2d6f9c', 700))
                b.append(rotulo(cx, 275, 'hacia el baño', 10, 'middle', '#2d6f9c', 700))
            b.append(flecha([(cx + 44, 150), (cx + 44, 110)], 2.4, '#777'))
        for k, t in enumerate(descr[i]):
            b.append(rotulo(cx, 300 + k * 14, t, 9.8, 'middle', '#444'))
    return SVG(780, 372, ''.join(b))

# ------------------------------------------------------------------ F4. fijación de voltaje en el axón de calamar
def fig_voltage_clamp_3d():
    b = []
    y = 150
    b.append('<rect x="20" y="70" width="560" height="160" rx="12" fill="url(#agua)" opacity=".55"/>')
    b.append(rotulo(30, 88, 'Baño (agua de mar)', 10.5, 'start', '#2d6f9c', 700))
    b.append(sombra(310, y + 52, 250, 10))
    b.append(cilindro_h(60, y, 480, 38, 'dend', tapa=True, corte=True))
    # hilos axiales
    for dy, col, t in ((-9, '#7b828c', 'hilo que mide Vm'), (9, '#b9934a', 'hilo que inyecta corriente')):
        b.append(f'<line x1="40" y1="{f(y+dy)}" x2="520" y2="{f(y+dy)}" stroke="{col}" stroke-width="3.2" stroke-linecap="round"/>'
                 f'<line x1="40" y1="{f(y+dy-1)}" x2="520" y2="{f(y+dy-1)}" stroke="#fff" stroke-width="1" opacity=".6"/>')
    b.append(llamada(300, y - 9, 330, 40, ['Hilo de plata 1: mide el voltaje dentro'], color='#555'))
    b.append(llamada(420, y + 9, 400, 268, ['Hilo de plata 2: inyecta la corriente necesaria'], color=NAR))
    b.append(llamada(70, y + 30, 40, 268, ['Axón gigante de calamar (≈ 0,5 mm)'], color='#8a4a3a'))
    # amplificador
    ax, ay = 660, 150
    b.append(f'<path d="M{ax-40},{ay-45} L{ax-40},{ay+45} L{ax+40},{ay} Z" fill="url(#c_placa)" stroke="#555" stroke-width="1.2"/>')
    b.append(rotulo(ax - 26, ay - 18, '−', 16, 'middle', '#222', 700) + rotulo(ax - 26, ay + 28, '+', 16, 'middle', '#222', 700))
    b.append(f'<path d="M520,{y-9} H570 V{ay-22} H{ax-40}" fill="none" stroke="#7b828c" stroke-width="2"/>')
    b.append(f'<path d="M{ax-40},{ay+22} H600 V250 H700" fill="none" stroke="#2b7a2a" stroke-width="2"/>')
    b.append(rotulo(705, 254, 'V de mando', 10.5, 'start', VER, 700))
    b.append(f'<path d="M{ax+40},{ay} H730 V40 H560 V{y+9} H520" fill="none" stroke="#b9934a" stroke-width="2"/>')
    b.append(rotulo(735, 70, 'I inyectada', 10.5, 'start', NAR, 700))
    b.append(rotulo(735, 84, '= − I iónica', 10.5, 'start', NAR, 700))
    b.append(rotulo(ax, ay + 70, 'Amplificador', 10.5, 'middle', '#333', 700))
    b.append(rotulo(400, 300, 'El amplificador compara Vm con el voltaje que queremos (mando) e inyecta justo la corriente que lo mantiene fijo.', 10, 'middle', '#444'))
    b.append(rotulo(400, 314, 'Esa corriente es igual y de signo contrario a la que pasa por los canales: así se MIDE la corriente iónica.', 10, 'middle', '#444'))
    return SVG(820, 324, ''.join(b))

# ------------------------------------------------------------------ F5. el umbral, en viñetas
def fig_umbral_vinetas():
    casos = [('−55 mV', 1, 'Entra menos Na⁺ del que sale K⁺', 'vuelve al reposo', AZ),
             ('−45 mV', 4, 'Entra más Na⁺ del que sale K⁺', '¡umbral! ya no hay vuelta atrás', ROJ)]
    b = []
    W = 380
    for i, (v, nab, t1, t2, col) in enumerate(casos):
        x0 = 6 + i * (W + 12)
        b.append(f'<rect x="{f(x0)}" y="4" width="{W}" height="300" rx="8" fill="#fff" stroke="#e2d6c4"/>')
        b.append(rotulo(x0 + W / 2, 26, f'Membrana despolarizada a {v}', 12, 'middle', '#222', 700))
        e = Escena(x0 + 8, 150, k=.5, kz=.4)
        xs_na = [32, 98, 164, 230]
        xs_k = [292, 332]
        e.membrana(W - 30, 22, h=22, r=4.4, huecos=[(x, 4, 22) for x in xs_na + xs_k], semilla=31 + i)
        for j, x in enumerate(xs_na):
            px, py = e.P(x, 4, 0)
            e.add(x, -30, 0, canal_vd(px, py, 66, 34, 'protNa', 'abierto' if j < nab else 'cerrado', True, None))
        for x in xs_k:
            px, py = e.P(x, 4, 0)
            e.add(x, -30, 0, canal_cortado(px, py, alto=66, ancho=34, color='protK', ion_tipo=None))
        b.append(e.svg())
        for j, x in enumerate(xs_na[:nab]):
            px, py = e.P(x, 4, 0)
            b.append(flecha([(px, py - 52), (px, py + 44)], 2.6, NAR))
        for kx, x in enumerate(xs_k):
            px, py = e.P(x, 4, 0)
            for d in ((-6, 6) if kx == 0 else (0,)):
                b.append(flecha([(px + d, py + 44), (px + d, py - 52)], 2.4, MOR))
        b.append(rotulo(x0 + 14, 230, f'Na⁺ que entra: {nab} flecha{"s" if nab > 1 else ""}', 10.5, 'start', NAR, 700))
        b.append(rotulo(x0 + 14, 246, 'K⁺ que sale (canales de fuga): 3 flechas', 10.5, 'start', MOR, 700))
        b.append(rotulo(x0 + W / 2, 272, t1, 11, 'middle', col, 700))
        b.append(rotulo(x0 + W / 2, 288, '→ ' + t2, 11, 'middle', col, 700))
    return SVG(784, 310, ''.join(b))

# ------------------------------------------------------------------ F6. período refractario, en viñetas
def fig_refractario_vinetas():
    casos = [('Refractario ABSOLUTO', 4, 0, ['Todos los Na⁺ VD inactivados:', 'ningún estímulo, por grande', 'que sea, da otro PA'], ROJ),
             ('Refractario RELATIVO', 2, 0, ['Solo la mitad se ha', 'desinactivado: hace falta', 'un estímulo MAYOR'], NAR),
             ('Recuperado', 0, 0, ['Todos cerrados y listos', 'para abrirse: el umbral', 'vuelve a ser el normal'], VER)]
    b = []
    W = 250
    for i, (tit, n_in, _, txt, col) in enumerate(casos):
        x0 = 6 + i * (W + 8)
        b.append(f'<rect x="{f(x0)}" y="4" width="{W}" height="268" rx="8" fill="#fff" stroke="#e2d6c4"/>')
        b.append(rotulo(x0 + W / 2, 26, tit, 12, 'middle', col, 700))
        e = Escena(x0 + 6, 120, k=.5, kz=.4)
        xs = [34 + 52 * j for j in range(4)]
        e.membrana(W - 30, 20, h=20, r=4.0, huecos=[(x, 4, 20) for x in xs], semilla=41 + i)
        for j, x in enumerate(xs):
            px, py = e.P(x, 4, 0)
            e.add(x, -30, 0, canal_vd(px, py, 60, 30, 'protNa', 'inactivado' if j < n_in else 'cerrado', True, None))
        b.append(e.svg())
        b.append(rotulo(x0 + W / 2, 196, f'{n_in} de 4 inactivados', 10.5, 'middle', '#333', 700))
        for k, t in enumerate(txt):
            b.append(rotulo(x0 + W / 2, 218 + k * 14, t, 10.2, 'middle', '#444'))
    b.append(flecha([(70, 290), (700, 290)], 2.6, '#777'))
    b.append(rotulo(385, 308, 'tiempo después del potencial de acción (unos milisegundos)', 10.5, 'middle', '#555', 700))
    return SVG(770, 316, ''.join(b))

# ------------------------------------------------------------------ F7. propagación a lo largo del axón
def fig_propagacion_3d():
    b = []
    y, x0, L, R = 150, 40, 640, 46
    b.append(sombra(360, y + 62, 330, 10))
    b.append(cilindro_h(x0, y, L, R, 'dend', tapa=True, corte=False))
    # zonas
    zonas = [(60, 250, 'refractaria', '#9c2a1c', 'Na⁺ VD inactivados: no puede volver hacia atrás'),
             (250, 400, 'PA aquí', '#b5650d', 'Na⁺ VD abiertos: entra Na⁺'),
             (400, 640, 'en reposo', '#2d6f9c', 'se despolariza por las corrientes locales')]
    for a, z, t, col, d in zonas:
        b.append(f'<rect x="{x0+a}" y="{y-R}" width="{z-a}" height="{2*R}" fill="{col}" opacity=".12"/>')
        b.append(rotulo(x0 + (a + z) / 2, y - R - 46, t, 11.5, 'middle', col, 700))
        b.append(rotulo(x0 + (a + z) / 2, y + R + 22, d, 9.8, 'middle', col))
    # Na+ entrando
    for xx in (290, 330, 370):
        b.append(ion(x0 + xx, y - R - 26, 6, 'Na'))
        b.append(flecha([(x0 + xx, y - R - 22), (x0 + xx, y - R + 14)], 2.6, NAR))
    # corriente local dentro hacia delante y hacia atrás
    b.append(flecha([(x0 + 340, y + 4), (x0 + 520, y + 4)], 4.2, '#c0392b'))
    b.append(flecha([(x0 + 300, y + 4), (x0 + 170, y + 4)], 3, '#c0392b', cabeza=2))
    b.append(rotulo(x0 + 430, y - 8, 'corriente local', 10.5, 'middle', '#c0392b', 700))
    b.append(rotulo(x0 + 205, y - 8, 'también llega, pero…', 10, 'middle', '#c0392b'))
    b.append(flecha([(x0 + 120, y + 112), (x0 + 600, y + 112)], 3.2, '#333'))
    b.append(rotulo(x0 + 360, y + 132, 'sentido de propagación', 11, 'middle', '#333', 700))
    return SVG(720, 300, ''.join(b))

if __name__ == '__main__':
    import os
    out = '/tmp/claude-0/s/784312452997/scratchpad/t11'
    os.makedirs(out, exist_ok=True)
    figs = [fig_fases_vinetas()]
    open(out + '/prueba.html', 'w').write('<html><body style="width:1000px">' + '<hr>'.join(figs) + '</body></html>')
