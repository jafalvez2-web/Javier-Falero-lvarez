"""Resto de figuras 3D del Tema 7 (canales iónicos)."""
import sys, math, random
sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/herramientas')
sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema11')
sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema14')
from dibujos3d import *
from figs_t11 import llamada, canal_vd, tira_membrana, sensor_s4, AZ, MOR, NAR, VER, ROJ, GRI
from figs_t14 import SVG, blob, pill, lig, rec7, protG, alfa, betagam, flechita, mem

def marco(x0, y0, w, h, tit=None, n=None):
    s = f'<rect x="{f(x0)}" y="{f(y0)}" width="{f(w)}" height="{f(h)}" rx="9" fill="#fffdf9" stroke="#e2d6c4"/>'
    if n is not None:
        s += f'<circle cx="{f(x0+16)}" cy="{f(y0+16)}" r="10" fill="#9b7b55"/>' + rotulo(x0 + 16, y0 + 20, str(n), 11, 'middle', '#fff', 700)
    if tit:
        s += rotulo(x0 + (32 if n is not None else w / 2), y0 + 21, tit, 11.5, 'start' if n is not None else 'middle', '#222', 700)
    return s

def escena(x0, y0, W, xc, ancho, alto, dibujo, semilla=3):
    """Trozo de membrana 3D con una proteína en xc. dibujo(px, py) devuelve el svg de la proteína."""
    e, px, py = tira_membrana(x0, y0, W, alto, ancho, xc, semilla=semilla)
    e.add(xc, -30, 0, dibujo(px, py))
    return e.svg(), px, py

# ------------------------------------------------------------------ proteínas genéricas
def mitad(x, top, bot, w, color, curva=0):
    """Media pared de un canal: dos hélices juntas."""
    return helice(x - w * .28, top, x - w * .28 + curva, bot, w * .55, color) + helice(x + w * .28, top + 4, x + w * .28 + curva, bot - 2, w * .55, color)

def canal_simple(cx, cy, alto, ancho, color='protK', abierto=True, ion_tipo=None, n=3, dominio_ext=False):
    top, bot = cy - alto / 2, cy + alto / 2
    c = CILINDROS[color]
    s = []
    gap = ancho * (0.13 if abierto else 0.02)
    s.append(f'<rect x="{f(cx-ancho*.3)}" y="{f(top+3)}" width="{f(ancho*.6)}" height="{f(alto-6)}" rx="6" fill="{c[1]}"/>'
             f'<rect x="{f(cx-ancho*.3)}" y="{f(top+3)}" width="{f(ancho*.6)}" height="{f(alto-6)}" rx="6" fill="#000" opacity=".3"/>')
    s.append(f'<rect x="{f(cx-gap)}" y="{f(top)}" width="{f(2*gap)}" height="{f(alto)}" fill="url(#agua)"/>')
    for sg in (-1, 1):
        s.append(mitad(cx + sg * (gap + ancho * .2), top, bot, ancho * .36, color))
    if dominio_ext:
        for sg in (-1, 1):
            s.append(f'<path d="M{f(cx+sg*gap)},{f(top+4)} Q{f(cx+sg*ancho*.55)},{f(top-alto*.45)} {f(cx+sg*ancho*.42)},{f(top+6)}" fill="url(#c_{color})" stroke="{c[0]}" stroke-width=".8"/>')
    if abierto and ion_tipo:
        for i in range(n):
            s.append(ion(cx, top + alto * (0.15 + 0.7 * i / max(1, n - 1)), ancho * 0.08, ion_tipo))
    return ''.join(s)

def transportador(cx, cy, alto, ancho, estado, ion_tipo='K'):
    """Transportador de acceso alterno: abierto hacia fuera ('fuera') o hacia dentro ('dentro')."""
    top, bot = cy - alto / 2, cy + alto / 2
    s = []
    k = 1 if estado == 'fuera' else -1
    for sg in (-1, 1):
        for j in range(3):
            xt = cx + sg * (ancho * (0.12 + 0.12 * j) + (ancho * .3 if k == 1 else 0))
            xb = cx + sg * (ancho * (0.12 + 0.12 * j) + (ancho * .3 if k == -1 else 0))
            s.append(helice(xt, top + j * 3, xb, bot - j * 3, ancho * .13, 'protCl'))
    s.append(ion(cx, cy + (-alto * .12 if k == 1 else alto * .12), ancho * .09, ion_tipo))
    return ''.join(s)

def cilindro_v(cx, cy, r, h, color, txt=None, ts=10, ry=None):
    """Subunidad vista desde arriba en perspectiva: cilindro vertical."""
    c = CILINDROS[color]
    ry = ry or r * .45
    s = sombra(cx + r * .2, cy + h + ry * .6, r * 1.05, ry * .7)
    s += f'<path d="M{f(cx-r)},{f(cy)} L{f(cx-r)},{f(cy+h)} A{f(r)},{f(ry)} 0 0 0 {f(cx+r)},{f(cy+h)} L{f(cx+r)},{f(cy)} Z" fill="url(#c_{color})" stroke="{c[0]}" stroke-width=".8"/>'
    s += f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(r)}" ry="{f(ry)}" fill="{c[2]}" stroke="{c[0]}" stroke-width=".8"/>'
    if txt:
        s += rotulo(cx, cy + ts * .36, txt, ts, 'middle', c[0], 700)
    return s

def anillo(cx, cy, n, R, r, h, colores, textos=None, poro=True):
    """n subunidades en anillo alrededor del poro, vistas desde arriba en perspectiva. (cx,cy) = centro de las tapas."""
    R = max(R, r / math.sin(math.pi / n) * 1.04)
    pos = []
    for i in range(n):
        a = math.radians(90 + 360 * i / n)
        pos.append((cx + R * math.cos(a), cy + R * .45 * math.sin(a), i))
    s = ''
    pr = max(R - r * 1.02, r * .3)
    pore = (f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(pr)}" ry="{f(pr*.45)}" fill="#1d2433"/>'
            f'<ellipse cx="{f(cx)}" cy="{f(cy+pr*.1)}" rx="{f(pr*.7)}" ry="{f(pr*.3)}" fill="url(#agua)" opacity=".45"/>')
    detras = [p for p in pos if p[1] <= cy]
    delante = [p for p in pos if p[1] > cy]
    for x, y, i in sorted(detras, key=lambda p: p[1]):
        s += cilindro_v(x, y, r, h, colores[i % len(colores)], textos[i] if textos else None)
    if poro:
        s += pore
    for x, y, i in sorted(delante, key=lambda p: p[1]):
        s += cilindro_v(x, y, r, h, colores[i % len(colores)], textos[i] if textos else None)
    return s, pos

# ====================================================================== 1. canal frente a transportador
def fig_canal_transportador():
    b = [marco(5, 5, 300, 300, 'Canal iónico: poro abierto'), marco(315, 5, 340, 300, 'Transportador: cambia de forma')]
    sv, px, py = escena(15, 165, 250, 130, 80, 130, lambda x, y: canal_vd(x, y, 130, 80, 'protK', 'abierto', False, 'K', 4), 2)
    b.append(sv)
    b.append(flecha([(px + 78, py + 60), (px + 78, py - 70)], 3.4, MOR))
    b.append(rotulo(155, 262, 'los iones pasan seguidos, en fila', 10.5, 'middle', '#333', 700))
    b.append(rotulo(155, 280, '10⁶ – 10⁸ iones por segundo', 11, 'middle', MOR, 700))
    for k, est in enumerate(['fuera', 'dentro']):
        x0 = 322 + k * 165
        sv, px, py = escena(x0, 165, 130, 62, 66, 110, lambda x, y, est=est: transportador(x, y, 110, 66, est), 5 + k)
        b.append(sv)
        b.append(rotulo(x0 + 75, 52, ['1. abierto hacia fuera', '2. abierto hacia dentro'][k], 10, 'middle', '#333', 700))
    b.append(flecha([(478, 160), (492, 160)], 3, '#777'))
    b.append(rotulo(485, 262, 'en cada ciclo se une el ion y la proteína gira', 10.5, 'middle', '#333', 700))
    b.append(rotulo(485, 280, '10³ – 10⁴ iones por segundo', 11, 'middle', VER, 700))
    return SVG(660, 310, ''.join(b))

# ====================================================================== 2. hidratación y filtro
def filtro_corte(cx, cy, ion_tipo, r_ion, bien=True):
    """Filtro de selectividad cortado: oxígenos carbonilo (rojos) a ambos lados del ion."""
    s = ''
    for sg in (-1, 1):
        s += helice(cx + sg * 30, cy - 50, cx + sg * 22, cy + 50, 16, 'protK')
        for k in range(4):
            y = cy - 33 + k * 22
            xo = cx + sg * (15 if bien else 15)
            s += linea(cx + sg * 22, y, xo, y, '#7d55c0', 2) + esfera(xo, y, 5, 'O')
    s += ion(cx, cy - 11 + (0 if bien else 0), r_ion, ion_tipo)
    return s

def fig_hidratacion():
    b = []
    b.append(marco(5, 5, 650, 330))
    b.append(rotulo(110, 30, 'En el agua', 12, 'middle', '#222', 700) + rotulo(330, 30, 'Al entrar en el filtro', 12, 'middle', '#222', 700) + rotulo(550, 30, 'Resultado', 12, 'middle', '#222', 700))
    for fila, (it, r, dist, s_, txt, bien) in enumerate([('K', 9, 20, 5.5, 'K⁺: ion más grande, capa de agua menor', True),
                                                         ('Na', 6.5, 15, 5.0, 'Na⁺: más pequeño, capa de agua MAYOR', False)]):
        y = 100 + fila * 150
        b.append(ion_hidratado(110, y, r, it, n=6, dist=dist, s=s_))
        if it == 'Na':
            b.append(ion_hidratado(110, y, r, it, n=6, dist=dist, s=s_))
            for k in range(8):
                a = k * math.pi / 4 + .2
                b.append(agua(110 + 33 * math.cos(a), y + 27 * math.sin(a), 4.0, math.degrees(a) + 90))
        b.append(rotulo(110, y + 50, txt, 9.5, 'middle', '#333', 700))
        b.append(flecha([(175, y), (255, y)], 3, '#777'))
        b.append(rotulo(215, y - 12, 'suelta el agua', 9, 'middle', '#777'))
        b.append(filtro_corte(330, y + 8, it, r, bien))
        if bien:
            for sg in (-1, 1):
                for k in range(4):
                    yy = y + 8 - 33 + k * 22
                    if abs(yy - (y - 3)) < 30:
                        b.append(linea(330 + sg * 10, yy, 330 + sg * 3, y - 3, ROJ, .8, '2,2'))
            b.append(rotulo(550, y - 8, '✓ pasa', 16, 'middle', VER, 700))
            b.append(rotulo(550, y + 14, 'los oxígenos del filtro lo', 9.5, 'middle', '#333'))
            b.append(rotulo(550, y + 27, 'rodean como lo hacía el agua', 9.5, 'middle', '#333'))
        else:
            b.append(rotulo(550, y - 8, '✕ no pasa', 16, 'middle', ROJ, 700))
            b.append(rotulo(550, y + 14, 'queda lejos de los oxígenos:', 9.5, 'middle', '#333'))
            b.append(rotulo(550, y + 27, 'no le compensa soltar el agua', 9.5, 'middle', '#333'))
        b.append(flecha([(405, y), (470, y)], 3, '#777'))
    return SVG(660, 340, ''.join(b))

# ====================================================================== 3. tres criterios
def fig_tres_criterios():
    b = [marco(5, 5, 650, 300)]
    sv, px, py = escena(150, 170, 300, 150, 92, 150, lambda x, y: canal_vd(x, y, 150, 92, 'protNa', 'abierto', False, 'Na', 3), 4)
    b.append(sv)
    b.append(llamada(px, py - 50, 520, 60, ['1. Según el ion permeable', 'deja pasar Na⁺: canal de sodio'], 'start', NAR, 10.5))
    b.append(llamada(px + 58, py, 520, 150, ['2. Funcional: qué lo abre', 'el voltaje (sensor S4)'], 'start', ROJ, 10.5))
    b.append(llamada(px - 40, py + 40, 14, 120, ['3. Genético-', 'estructural:', 'superfamilia', 'con S4'], 'start', AZ, 10.5))
    b.append(rotulo(330, 292, 'Un mismo canal, clasificado de las tres maneras a la vez', 11, 'middle', '#333', 700))
    return SVG(660, 310, ''.join(b))

# ====================================================================== 4. clasificación funcional
def canal_mec(cx, cy, alto, ancho, abierto):
    s = canal_simple(cx, cy, alto, ancho, 'protCl', abierto, 'pos' if abierto else None, 3)
    return s

def fig_funcional():
    b = []
    cols = [('Voltaje', ROJ), ('Ligando', '#c0392b'), ('Estiramiento', VER)]
    for j, (tit, col) in enumerate(cols):
        x0 = 5 + j * 218
        b.append(marco(x0, 5, 210, 470))
        b.append(rotulo(x0 + 105, 26, tit, 13, 'middle', col, 700))
        for i, ab in enumerate([False, True]):
            y = 140 + i * 200
            b.append(rotulo(x0 + 12, y - 88, 'cerrado' if not ab else 'abierto', 10, 'start', '#777', 700))
            if j == 0:
                sv, px, py = escena(x0 + 10, y, 170, 85, 80, 120, lambda x, yy, ab=ab: canal_vd(x, yy, 120, 80, 'protNa', 'abierto' if ab else 'cerrado', False, 'Na', 3), 3 + i)
                b.append(sv)
                b.append(rotulo(x0 + 105, y + 92, 'el S4 sube al despolarizar' if ab else 'interior negativo: S4 abajo', 9.5, 'middle', '#333'))
            elif j == 1:
                sv, px, py = escena(x0 + 10, y, 170, 85, 70, 110, lambda x, yy, ab=ab: canal_simple(x, yy, 110, 70, 'protNa', ab, 'Na' if ab else None, 3, True), 6 + i)
                b.append(sv)
                if ab:
                    b.append(lig(px - 30, py - 62, 6) + lig(px + 30, py - 62, 6))
                else:
                    b.append(lig(px + 60, py - 80, 6))
                b.append(rotulo(x0 + 105, y + 92, 'se une el ligando: se abre' if ab else 'sin ligando', 9.5, 'middle', '#333'))
            else:
                sv, px, py = escena(x0 + 10, y, 170, 85, 66, 110, lambda x, yy, ab=ab: canal_mec(x, yy, 110, 66, ab), 8 + i)
                b.append(sv)
                if ab:
                    b.append(flecha([(px - 40, py - 70), (px - 80, py - 70)], 3, VER) + flecha([(px + 40, py - 70), (px + 80, py - 70)], 3, VER))
                b.append(rotulo(x0 + 105, y + 92, 'la membrana se estira: se abre' if ab else 'membrana relajada', 9.5, 'middle', '#333'))
        b.append(flecha([(x0 + 105, 245), (x0 + 105, 262)], 3, '#999'))
    return SVG(660, 480, ''.join(b))

# ====================================================================== 5. ejemplos regulados por ligando
def fig_ligandos():
    b = []
    datos = [('Receptor de glutamato', 'ligando por FUERA', 'protNa'), ('Canal de K⁺ activado por Ca²⁺', 'Ca²⁺ por DENTRO', 'protK'), ('Canal activado por AMPc/GMPc', 'nucleótido por DENTRO', 'protCl')]
    for j, (tit, sub, col) in enumerate(datos):
        x0 = 5 + j * 218
        b.append(marco(x0, 5, 210, 330))
        b.append(rotulo(x0 + 105, 25, tit, 11, 'middle', '#222', 700) + rotulo(x0 + 105, 39, sub, 9.5, 'middle', '#777'))
        sv, px, py = escena(x0 + 10, 170, 170, 85, 70, 120, lambda x, yy, col=col, j=j: canal_simple(x, yy, 120, 70, col, True, None, 3, j == 0), 10 + j)
        b.append(sv)
        if j == 0:
            b.append(lig(px - 30, py - 68, 6) + lig(px + 30, py - 68, 6))
            b.append(ion(px, py - 30, 5.5, 'Na') + ion(px, py + 30, 5.5, 'K'))
            b.append(flecha([(px - 62, py - 70), (px - 62, py + 60)], 2.6, NAR) + flecha([(px + 62, py + 60), (px + 62, py - 70)], 2.6, MOR))
            b.append(rotulo(x0 + 105, 300, 'entra Na⁺ y sale K⁺: despolariza', 9.5, 'middle', '#333', 700))
        elif j == 1:
            b.append(tubo(f'M{f(px+20)},{f(py+62)} q30,25 10,45', 6, 'protK'))
            for k in range(2):
                b.append(ion(px + 36 + k * 12, py + 100 + k * 6, 5, 'Ca'))
            b.append(ion(px, py, 5.5, 'K') + flecha([(px + 48, py + 50), (px + 48, py - 70)], 2.6, MOR))
            b.append(rotulo(x0 + 105, 300, 'sale K⁺: repolariza (freno)', 9.5, 'middle', '#333', 700))
        else:
            b.append(tubo(f'M{f(px+20)},{f(py+62)} q30,25 10,45', 6, 'protCl'))
            b.append(pill(px + 40, py + 108, 'AMPc', '#c0392b', 8.5))
            b.append(ion(px, py - 20, 5.5, 'Na') + flecha([(px - 48, py - 70), (px - 48, py + 60)], 2.6, NAR))
            b.append(rotulo(x0 + 105, 300, 'entra Na⁺: despolariza', 9.5, 'middle', '#333', 700))
            b.append(rotulo(x0 + 105, 314, '(visión y olfato)', 9, 'middle', '#777'))
    return SVG(660, 340, ''.join(b))

# ====================================================================== 6. oligómeros
def fig_oligomeros():
    b = []
    datos = [(3, 'TRÍMERO', 'canal epitelial de Na⁺', ['protCl']), (4, 'TETRÁMERO', 'canales de voltaje de K⁺, Ca²⁺, Na⁺', ['protK2']),
             (5, 'PENTÁMERO', 'receptor nicotínico', ['protNa', 'protK', 'protNa', 'protG', 'protCl']), (6, 'HEXÁMERO', 'hemiconexón (6 conexinas)', ['protG'])]
    for j, (n, tit, sub, cols) in enumerate(datos):
        x0 = 5 + j * 164
        b.append(marco(x0, 5, 158, 220))
        b.append(rotulo(x0 + 79, 26, tit, 11.5, 'middle', '#222', 700))
        b.append(anillo(x0 + 79, 92, n, 0, 19 if n < 6 else 16, 50, cols)[0])
        b.append(rotulo(x0 + 79, 196, sub, 9, 'middle', '#555'))
        b.append(rotulo(x0 + 79, 210, f'{n} subunidades alrededor del poro', 8.5, 'middle', '#777'))
    return SVG(660, 230, ''.join(b))

# ====================================================================== 7. dominios y segmentos
def seis_segmentos(x0, ym, paso=24, alto=70, w=11, esc=1.0, etiquetas=True, lazo_p=True):
    s = ''
    xs = [x0 + i * paso for i in range(6)]
    top, bot = ym - alto / 2, ym + alto / 2
    c = '#6b4a05'
    for i in range(5):
        if i % 2 == 0:
            s += f'<path d="M{f(xs[i])},{f(bot)} Q{f((xs[i]+xs[i+1])/2)},{f(bot+16)} {f(xs[i+1])},{f(bot)}" fill="none" stroke="{c}" stroke-width="2.2"/>'
        elif i == 3 or not lazo_p:
            s += f'<path d="M{f(xs[i])},{f(top)} Q{f((xs[i]+xs[i+1])/2)},{f(top-16)} {f(xs[i+1])},{f(top)}" fill="none" stroke="{c}" stroke-width="2.2"/>'
        else:
            s += f'<path d="M{f(xs[i])},{f(top)} Q{f((xs[i]+xs[i+1])/2)},{f(top-16)} {f(xs[i+1])},{f(top)}" fill="none" stroke="{c}" stroke-width="2.2"/>'
    if lazo_p:  # bucle P entre S5 y S6: entra en la membrana sin cruzarla
        s += f'<path d="M{f(xs[4])},{f(top)} C{f(xs[4]+4)},{f(top-14)} {f(xs[4]+6)},{f(ym+2)} {f((xs[4]+xs[5])/2)},{f(ym-2)} C{f(xs[5]-6)},{f(ym+2)} {f(xs[5]-4)},{f(top-14)} {f(xs[5])},{f(top)}" fill="none" stroke="{ROJ}" stroke-width="3.2"/>'
    s += f'<path d="M{f(xs[0])},{f(bot)} q-10,14 -22,12" fill="none" stroke="{c}" stroke-width="2.2"/>' + f'<path d="M{f(xs[5])},{f(bot)} q10,14 22,12" fill="none" stroke="{c}" stroke-width="2.2"/>'
    for i, x in enumerate(xs):
        if i == 3:
            s += sensor_s4(x, ym, alto, w, False, 'protG')
        else:
            s += helice(x, top, x, bot, w, 'protNa' if i < 4 else 'protK2')
        if etiquetas:
            s += rotulo(x, bot + 30, f'S{i+1}', 9.5, 'middle', '#333', 700)
    return s

def fig_dominios():
    b = [marco(5, 5, 400, 250, 'Una subunidad: 6 segmentos en α-hélice'), marco(415, 5, 240, 250, 'Vista desde arriba')]
    ym = 125
    b.append(mem(20, 390, ym, 3, 30, 'cab'))
    b.append(seis_segmentos(95, ym, 42, 70, 13))
    b.append(rotulo(60, 70, 'fuera', 9.5, 'middle', '#777', 700) + rotulo(30, 200, 'dentro', 9.5, 'middle', '#777', 700))
    b.append(llamada(221, ym - 20, 250, 48, 'S4: sensor de voltaje (cargas +)', 'start', ROJ, 10))
    b.append(llamada(328, ym - 2, 360, 70, ['bucle P:', 'filtro'], 'start', ROJ, 10))
    b.append(rotulo(48, 182, 'NH₂', 9, 'middle', '#555', 700) + rotulo(342, 182, 'COOH', 9, 'middle', '#555', 700))
    b.append(rotulo(205, 240, 'S5, el bucle P y S6 forman la pared del poro', 10, 'middle', '#333'))
    # tetrámero visto desde arriba: 4 bloques de 6 cilindros
    cx, cy = 535, 125
    bloques = []
    for k in range(4):
        a = math.radians(45 + 90 * k)
        bx, by = cx + 52 * math.cos(a), cy + 30 * math.sin(a)
        bloques.append((by, bx, k))
    poro_hecho = False
    for by, bx, k in sorted(bloques):
        if by > cy and not poro_hecho:
            b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="14" ry="7" fill="#1d2433"/>')
            for kk in range(4):
                a = math.radians(45 + 90 * kk)
                b.append(esfera(cx + 15 * math.cos(a), cy + 8 * math.sin(a), 3.6, 'O'))
            poro_hecho = True
        for i in range(6):
            a = math.radians(60 * i)
            b.append(cilindro_v(bx + 13 * math.cos(a), by + 7 * math.sin(a) - 8, 6.5, 18, 'protK2' if i else 'protG'))
        b.append(rotulo(bx + (bx - cx) * .55, by + (by - cy) * .9 + 4, ['I', 'II', 'III', 'IV'][k], 11, 'middle', '#6b4a05', 700))
    b.append(rotulo(535, 205, 'cuatro bloques alrededor del poro;', 9.5, 'middle', '#333'))
    b.append(rotulo(535, 218, 'los 4 bucles P (rojo) forman el filtro', 9.5, 'middle', '#333'))
    b.append(rotulo(535, 238, 'K⁺: 4 subunidades sueltas', 9.5, 'middle', MOR, 700))
    b.append(rotulo(535, 250, 'Na⁺ y Ca²⁺: 1 cadena con 4 dominios', 9.5, 'middle', AZ, 700))
    return SVG(660, 260, ''.join(b))

# ====================================================================== 8. otros canales de la familia
def fig_otros_vd():
    b = []
    datos = ['K⁺ activado por Ca²⁺', 'Catiónico por nucleótidos', 'K⁺ rectificador de entrada']
    for j, tit in enumerate(datos):
        x0 = 5 + j * 218
        b.append(marco(x0, 5, 210, 240, tit))
        ym = 110
        b.append(mem(x0 + 8, x0 + 202, ym, 2.6, 26))
        if j < 2:
            b.append(seis_segmentos(x0 + 38, ym, 26, 56, 9.5))
            cx = x0 + 38 + 5 * 26 + 22
            b.append(f'<path d="M{f(cx-22)},{ym+40} q14,30 6,52" fill="none" stroke="#6b4a05" stroke-width="2.2"/>')
            if j == 0:
                b.append(ion(cx - 10, ym + 98, 6, 'Ca') + rotulo(x0 + 105, 228, 'sitio de Ca²⁺ en el COOH (dentro)', 9.5, 'middle', '#333'))
            else:
                b.append(pill(cx - 12, ym + 98, 'AMPc', '#c0392b', 8) + rotulo(x0 + 105, 228, 'sitio del nucleótido en el COOH', 9.5, 'middle', '#333'))
        else:
            xs = [x0 + 78, x0 + 132]
            top, bot = ym - 28, ym + 28
            b.append(f'<path d="M{xs[0]},{top} C{xs[0]+8},{top-14} {xs[0]+16},{ym} {(xs[0]+xs[1])/2},{ym-4} C{xs[1]-16},{ym} {xs[1]-8},{top-14} {xs[1]},{top}" fill="none" stroke="{ROJ}" stroke-width="3.2"/>')
            for i, x in enumerate(xs):
                b.append(helice(x, top, x, bot, 11, 'protK2') + rotulo(x, bot + 30, f'M{i+1}', 9.5, 'middle', '#333', 700))
            b.append(esfera(x0 + 105, ym + 62, 7, 'Na', txt='Mg', tsize=7))
            b.append(rotulo(x0 + 105, 214, 'solo 2 segmentos + bucle P, SIN S4', 9.5, 'middle', '#333', 700))
            b.append(rotulo(x0 + 105, 228, 'sitio de bloqueo por Mg²⁺ y poliaminas', 9.5, 'middle', '#333'))
    return SVG(660, 250, ''.join(b))

def fig_rectificador():
    b = []
    for j, (tit, sub) in enumerate([('K⁺ ENTRA', 'pasa sin problema'), ('K⁺ intenta SALIR (despolarizado)', 'Mg²⁺ y poliaminas tapan el poro')]):
        x0 = 5 + j * 330
        b.append(marco(x0, 5, 320, 290))
        b.append(rotulo(x0 + 160, 26, tit, 12, 'middle', MOR, 700) + rotulo(x0 + 160, 41, sub, 10, 'middle', '#555'))
        sv, px, py = escena(x0 + 20, 165, 250, 125, 80, 130, lambda x, y: canal_simple(x, y, 130, 80, 'protK', True, 'K' if j == 0 else None, 3), 20 + j)
        b.append(sv)
        if j == 0:
            b.append(flecha([(px + 52, py - 70), (px + 52, py + 60)], 3.2, MOR))
        else:
            b.append(esfera(px, py + 52, 8, 'Na', txt='Mg', tsize=7.5))
            b.append(f'<path d="M{f(px-4)},{f(py+64)} q-10,12 0,22 q10,10 -2,22" fill="none" stroke="#2b7a2a" stroke-width="5" stroke-linecap="round"/>')
            b.append(rotulo(px - 22, py + 104, 'poliamina', 9, 'end', VER, 700))
            b.append(ion(px, py - 10, 6, 'K') + rotulo(px + 18, py - 6, '✕', 16, 'start', ROJ, 700))
            b.append(flecha([(px - 52, py + 120), (px - 52, py + 72)], 2.6, '#999'))
            b.append(rotulo(px - 58, py + 118, 'empujados', 9, 'end', '#777') + rotulo(px - 58, py + 130, 'hacia el poro', 9, 'end', '#777'))
        b.append(rotulo(x0 + 14, 70, 'FUERA', 9.5, 'start', GRI, 700) + rotulo(x0 + 14, 262, 'DENTRO', 9.5, 'start', GRI, 700))
    return SVG(660, 300, ''.join(b))

# ====================================================================== 9. filtros DEKA y EEEE
def fig_filtros_na_ca():
    b = []
    datos = [('Canal de Na⁺: anillo DEKA', ['D', 'E', 'K', 'A'], ['neg', 'neg', 'pos', 'gris'], 'Na', ['la K (+) repele a los iones', 'de doble carga: prefiere Na⁺']),
             ('Canal de Ca²⁺: anillo EEEE', ['E', 'E', 'E', 'E'], ['neg'] * 4, 'Ca', ['cuatro cargas − atraen con', 'fuerza al Ca²⁺: lo prefiere'])]
    for j, (tit, res, tipos, it, txt) in enumerate(datos):
        x0 = 5 + j * 330
        b.append(marco(x0, 5, 320, 280, tit))
        cx, cy = x0 + 160, 140
        items = []
        for k in range(4):
            a = math.radians(-90 + 90 * k)
            items.append((cy + 30 * math.sin(a), cx + 62 * math.cos(a), k))
        col = 'protNa' if j == 0 else 'protG'
        for yy, xx, k in sorted(items):
            b.append(cilindro_v(xx, yy - 30, 34, 70, col))
        b.append(f'<ellipse cx="{cx}" cy="{cy-30}" rx="30" ry="14" fill="#1d2433"/>')
        for yy, xx, k in sorted(items):
            b.append(rotulo(cx + (xx - cx) * 1.85, cy - 30 + (yy - cy) * 2.3 + 4, ['I', 'II', 'III', 'IV'][k], 12, 'middle', '#6b4a05', 700))
            b.append(esfera(cx + (xx - cx) * .42, cy - 30 + (yy - cy) * .42, 8.5, tipos[k], txt=res[k], tsize=9))
        b.append(ion(cx, cy - 30, 7, it))
        b.append(rotulo(cx, 245, txt[0], 10, 'middle', '#333', 700) + rotulo(cx, 259, txt[1], 10, 'middle', '#333', 700))
    return SVG(660, 290, ''.join(b))

# ====================================================================== 10. el S4 como hélice con cargas
def s4_helice(cx, top, bot, w, arriba):
    s = helice(cx, top, cx, bot, w, 'protG', op=.9)
    n = 15
    seq = 'RVLRVFRIFKLSRHS'
    for i in range(n):
        th = math.radians(100 * i)
        y = top + 8 + (bot - top - 16) * i / (n - 1)
        x = cx + w * .62 * math.sin(th)
        cargado = seq[i] in 'RK'
        if math.cos(th) < 0 and not cargado:
            continue
        if cargado:
            s += esfera(x, y, 5.2, 'pos', signo='+')
        else:
            s += esfera(x, y, 3, 'gris', borde=False)
    return s

def fig_s4():
    b = []
    for j, (arr, tit, sub) in enumerate([(False, 'Reposo (interior negativo)', 'las cargas + del S4 quedan abajo'), (True, 'Despolarizado', 'el S4 sube y gira: abre la compuerta')]):
        x0 = 5 + j * 330
        b.append(marco(x0, 5, 320, 300, tit))
        ym = 155
        b.append(mem(x0 + 10, x0 + 310, ym, 3.2, 52))
        dy = -26 if arr else 20
        b.append(s4_helice(x0 + 160, ym - 70 + dy, ym + 70 + dy, 30, arr))
        for k in range(6):   # reposo: + fuera y − dentro; despolarizado: al revés
            b.append(esfera(x0 + 40 + k * 48, ym - 66, 5, 'pos' if not arr else 'neg', signo='+' if not arr else '−'))
            b.append(esfera(x0 + 40 + k * 48, ym + 66, 5, 'neg' if not arr else 'pos', signo='−' if not arr else '+'))
        b.append(rotulo(x0 + 160, 290, sub, 10, 'middle', '#333', 700))
        if arr:
            b.append(flecha([(x0 + 215, ym + 40), (x0 + 215, ym - 40)], 3.2, ROJ))
    b.append(rotulo(330, 320, 'Secuencia del S4 (Shaker B): A I L R V I R L V R V F R I F K L S R H S · una carga + (R o K) cada tres posiciones', 10, 'middle', '#333', 700))
    return SVG(660, 330, ''.join(b))

# ====================================================================== 11. bola y cadena (K+)
def fig_bola_cadena():
    b = []
    tit = ['Cerrado', 'Abierto: sale K⁺', 'Inactivado: la bola tapa']
    for j in range(3):
        x0 = 5 + j * 218
        b.append(marco(x0, 5, 210, 340, tit[j], j + 1))
        sv, px, py = escena(x0 + 10, 160, 170, 85, 80, 120, lambda x, y, j=j: canal_vd(x, y, 120, 80, 'protK', 'cerrado' if j == 0 else 'abierto', False, 'K', 3 if j == 1 else 0), 30 + j)
        b.append(sv)
        bot = py + 60
        if j < 2:
            for sg, dx in ((-1, -40), (1, 40)):
                b.append(f'<path d="M{f(px+sg*22)},{f(bot)} C{f(px+sg*30)},{f(bot+30)} {f(px+dx)},{f(bot+40)} {f(px+dx)},{f(bot+62)}" fill="none" stroke="#3c2266" stroke-width="2.4"/>')
                b.append(esfera(px + dx, bot + 68, 8, 'K', borde=True))
        else:
            b.append(f'<path d="M{f(px-22)},{f(bot)} C{f(px-30)},{f(bot+30)} {f(px-40)},{f(bot+40)} {f(px-40)},{f(bot+62)}" fill="none" stroke="#3c2266" stroke-width="2.4"/>')
            b.append(esfera(px - 40, bot + 68, 8, 'K', borde=True))
            b.append(f'<path d="M{f(px+22)},{f(bot)} C{f(px+30)},{f(bot+26)} {f(px+8)},{f(bot+20)} {f(px+2)},{f(bot-2)}" fill="none" stroke="#3c2266" stroke-width="2.4"/>')
            b.append(esfera(px, bot - 8, 8, 'K', borde=True))
        if j == 1:
            b.append(flecha([(px + 50, py + 50), (px + 50, py - 70)], 3, MOR))
        b.append(rotulo(x0 + 105, 330, ['bolas (extremo NH₂) colgando', 'el canal se abre al despolarizar', 'una bola entra en el poro'][j], 9.5, 'middle', '#333'))
    return SVG(660, 350, ''.join(b))

# ====================================================================== 12. ionotrópico frente a metabotrópico
def fig_iono_metabo():
    b = [marco(5, 5, 300, 300, 'IONOTRÓPICO: el receptor ES el canal'), marco(315, 5, 340, 300, 'METABOTRÓPICO: receptor y canal separados')]
    ym = 140
    b.append(mem(15, 295, ym) + mem(325, 645, ym))
    b.append(canal_simple(155, ym, 100, 70, 'protNa', True, 'Na', 3, True))
    b.append(lig(125, ym - 56, 6) + lig(185, ym - 56, 6))
    b.append(flecha([(215, ym - 50), (215, ym + 50)], 3, NAR))
    b.append(rotulo(155, 250, 'el ligando abre el poro directamente', 10, 'middle', '#333', 700))
    b.append(rotulo(155, 266, 'acción directa y rápida (ms)', 10, 'middle', NAR, 700))
    b.append(rec7(380, ym, True, True))
    b.append(alfa(440, ym + 58, 'GTP'))
    b.append(betagam(520, ym + 50))
    b.append(canal_simple(585, ym, 90, 60, 'protK', True, 'K', 2))
    b.append(flechita(468, ym + 60, 505, ym + 58, '#1f6f62', 1.4, '4,3') + flechita(538, ym + 44, 560, ym + 30, '#1f6f62', 1.4, '4,3'))
    b.append(rotulo(485, 250, 'receptor → proteína G → (2.º mensajeros) → canal', 10, 'middle', '#333', 700))
    b.append(rotulo(485, 266, 'acción indirecta: más lenta y amplificada', 10, 'middle', MOR, 700))
    return SVG(660, 310, ''.join(b))

# ====================================================================== 13. receptor nicotínico
def fig_nicotinico():
    b = [marco(5, 5, 320, 300, 'El pentámero (α₂βγδ) desde arriba'), marco(335, 5, 320, 300, 'Una subunidad: 4 segmentos (M1–M4)')]
    sv, pos = anillo(165, 105, 5, 0, 30, 110, ['protNa', 'protK', 'protG', 'protNa', 'protCl'], ['α', 'γ', 'α', 'β', 'δ'])
    b.append(sv)
    for x, y, i in pos:   # la acetilcolina se une en las dos subunidades α
        if i in (0, 2):
            b.append(lig(x + 14, y - 2, 7))
    b.append(rotulo(165, 282, 'las 2 acetilcolinas se unen a las 2 subunidades α', 10, 'middle', '#333', 700))
    ym = 160
    b.append(mem(345, 645, ym, 3, 32))
    xs = [420, 470, 520, 570]
    top, bot = ym - 38, ym + 38
    b.append(f'<path d="M{xs[0]},{top} C{xs[0]-20},{top-80} {xs[0]-60},{top-60} {xs[0]-70},{top-50}" fill="none" stroke="#6b4a05" stroke-width="2.4"/>')
    b.append(rotulo(xs[0] - 72, top - 56, 'NH₂', 9.5, 'end', '#555', 700))
    b.append(f'<path d="M{xs[0]},{bot} Q{(xs[0]+xs[1])/2},{bot+16} {xs[1]},{bot}" fill="none" stroke="#6b4a05" stroke-width="2.2"/>')
    b.append(f'<path d="M{xs[1]},{top} Q{(xs[1]+xs[2])/2},{top-16} {xs[2]},{top}" fill="none" stroke="#6b4a05" stroke-width="2.2"/>')
    b.append(f'<path d="M{xs[2]},{bot} C{xs[2]+10},{bot+60} {xs[3]-10},{bot+60} {xs[3]},{bot}" fill="none" stroke="#6b4a05" stroke-width="2.2"/>')
    b.append(f'<path d="M{xs[3]},{top} q10,-16 30,-18" fill="none" stroke="#6b4a05" stroke-width="2.2"/>' + rotulo(xs[3] + 34, top - 18, 'COOH', 9.5, 'start', '#555', 700))
    for i, x in enumerate(xs):
        b.append(helice(x, top, x, bot, 14, 'protCl' if i == 1 else 'protNa'))
        b.append(rotulo(x, bot + 24 if i != 2 else bot + 76, f'M{i+1}', 10, 'middle', '#333', 700))
    b.append(llamada(470, ym, 420, 262, ['M2 forra el poro', '(sus anillos de carga', 'seleccionan cationes)'], 'end', VER, 10))
    b.append(rotulo(355, 92, 'fuera', 9.5, 'start', '#777', 700) + rotulo(355, 240, 'dentro', 9.5, 'start', '#777', 700))
    return SVG(660, 310, ''.join(b))

def fig_compuerta_m2():
    b = []
    for j, (tit, sub) in enumerate([('CERRADO: los M2 juntos', 'residuos voluminosos (leucinas) taponan el centro'), ('ABIERTO: los M2 giran', 'se separan y el poro se ensancha: entra Na⁺')]):
        x0 = 5 + j * 330
        b.append(marco(x0, 5, 320, 290, tit))
        sv, px, py = escena(x0 + 20, 165, 250, 125, 90, 130, lambda x, y, j=j: canal_simple(x, y, 130, 90, 'protCl', j == 1, 'Na' if j else None, 3, True), 40 + j)
        b.append(sv)
        if j == 0:
            for sg in (-1, 1):
                b.append(esfera(px + sg * 6, py, 8, 'Na', txt='L', tsize=8))
        else:
            b.append(lig(px - 38, py - 82, 6) + lig(px + 38, py - 82, 6))
        b.append(rotulo(x0 + 160, 278, sub, 9.5, 'middle', '#333', 700))
    return SVG(660, 300, ''.join(b))

FIGS = [fig_canal_transportador, fig_hidratacion, fig_tres_criterios, fig_funcional, fig_ligandos, fig_oligomeros, fig_dominios,
        fig_otros_vd, fig_rectificador, fig_filtros_na_ca, fig_s4, fig_bola_cadena, fig_iono_metabo, fig_nicotinico, fig_compuerta_m2]

if __name__ == '__main__':
    html = '<html><body style="width:720px;font-family:Carlito">' + ''.join(f'<div class="f">{g()}</div>' for g in FIGS) + '</body></html>'
    open('/tmp/claude-0/s/784312452997/scratchpad/t7f/nuevas.html', 'w').write(html)
    print('ok')
