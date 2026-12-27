"""Figuras 3D del Tema 12 (conducción del potencial de acción). Las inserta ins_t12.py en tema12_apuntes.html."""
import sys, math, random
sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/herramientas')
sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema11')
from dibujos3d import *
from figs_t11 import SVG, llamada, sb, canal_vd, canalito, bicapa_recta, AZ, MOR, NAR, VER, ROJ, GRI

def puntos_na(x1, x2, y, r, n, semilla=1, color='#e0892a'):
    """Canales de Na+ como puntitos sobre la superficie de un cilindro horizontal (cara visible)."""
    rnd = random.Random(semilla)
    s = []
    for _ in range(n):
        x = rnd.uniform(x1, x2)
        yy = y + rnd.uniform(-0.85, 0.85) * r
        s.append(f'<ellipse cx="{f(x)}" cy="{f(yy)}" rx="2.1" ry="1.6" fill="{color}" stroke="#8a4b0e" stroke-width=".5"/>')
    return ''.join(s)

def segmento_mielina(x, y, L, R, r_axon, capas=6, nucleo=True, tapa=False):
    """Internodo: vaina de mielina (cilindro) con las láminas visibles en la cara cortada de la derecha."""
    s = [cilindro_h(x, y, L, R, 'mielina', tapa=tapa)]
    cx = x + L
    for k in range(capas):
        rr = r_axon + (R - r_axon) * (k + 0.5) / capas
        s.append(f'<ellipse cx="{f(cx)}" cy="{f(y)}" rx="{f(rr*0.32)}" ry="{f(rr)}" fill="none" stroke="#c9b48a" stroke-width=".8"/>')
    s.append(f'<ellipse cx="{f(cx)}" cy="{f(y)}" rx="{f(r_axon*0.32)}" ry="{f(r_axon)}" fill="url(#v_dend)" stroke="#8a4a3a" stroke-width=".8"/>')
    if nucleo:
        s.append(f'<ellipse cx="{f(x+L*0.45)}" cy="{f(y-R*0.55)}" rx="{f(L*0.12)}" ry="{f(R*0.22)}" fill="url(#s_nucleo)" opacity=".85"/>')
    return ''.join(s)

GAP = 30
def fibra_mielinica(x0, y, nodos_x, L_int, R, r_ax, semilla=3, na=True, nucleo=True):
    """Axón con internodos de mielina; nodos_x = posiciones (x) del inicio de cada nodo. Devuelve svg."""
    s = [cilindro_h(x0, y, nodos_x[-1] + 30 - x0, r_ax, 'dend', tapa=True)]
    gap = GAP
    xs = [x0] + [n + gap for n in nodos_x]
    for i in range(len(xs) - 1):
        a, z = xs[i], nodos_x[i]
        s.append(segmento_mielina(a, y, z - a, R, r_ax, nucleo=nucleo, tapa=(i == 0)))
    if na:
        for i, n in enumerate(nodos_x):
            s.append(puntos_na(n + R * 0.32 + 2, n + gap - 2, y, r_ax, 8, semilla + i))
    return ''.join(s)

# ------------------------------------------------------------------ F1. la neurona y el cono axónico
def fig_cono_3d():
    b = []
    # dendritas
    for d, w in (('M150,140 C120,110 90,90 40,70', 12), ('M140,160 C100,165 70,175 25,165', 11),
                 ('M150,185 C120,215 95,240 50,265', 12), ('M175,125 C170,90 160,60 140,25', 10),
                 ('M90,94 C80,70 70,55 60,35', 6), ('M85,235 C60,230 40,225 20,230', 6)):
        b.append(tubo(d, w))
    # cono axónico (tronco de cono) y axón
    b.append('<path d="M205,140 C230,148 250,160 268,164 L268,176 C250,180 230,192 205,200 Z" fill="url(#v_dend)" stroke="#8a4a3a" stroke-width="1"/>')
    b.append(cilindro_h(266, 170, 420, 7, 'dend', tapa=False))
    b.append(soma(170, 170, 46))
    # canales de Na+ VD: pocos en el soma, muchísimos en el cono
    rnd = random.Random(4)
    for _ in range(9):
        a = rnd.uniform(0, 2 * math.pi); rr = rnd.uniform(10, 42)
        b.append(f'<ellipse cx="{f(170+rr*math.cos(a))}" cy="{f(170+rr*math.sin(a))}" rx="2.3" ry="1.8" fill="#e0892a" stroke="#8a4b0e" stroke-width=".5"/>')
    for _ in range(55):
        x = rnd.uniform(212, 268)
        hw = 30 - (x - 205) * 0.38
        y = 170 + rnd.uniform(-hw, hw) * 0.8
        b.append(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="2.1" ry="1.6" fill="#e0892a" stroke="#8a4b0e" stroke-width=".5"/>')
    b.append(puntos_na(275, 680, 170, 6, 40, 9))
    b.append(llamada(170, 150, 200, 30, ['Soma: pocos canales de Na⁺', 'voltaje-dependientes'], color='#8a4a3a'))
    b.append(llamada(245, 168, 300, 82, ['Cono axónico (segmento inicial):', 'muchísimos canales de Na⁺ VD,', 'aquí nace el potencial de acción'], color=NAR))
    b.append(llamada(520, 172, 520, 220, ['Axón: conduce el potencial de acción'], color='#555', peso=700))
    b.append(flecha([(560, 140), (660, 140)], 3.2, ROJ))
    b.append(rotulo(610, 130, 'hacia el terminal', 10.5, 'middle', ROJ, 700))
    b.append(rotulo(22, 300, 'Puntos naranjas: canales de Na⁺ voltaje-dependientes', 10, 'start', '#9b7b55', italic=True))
    # ampliación: la misma proporción de canales abiertos a −50 mV
    for i, (tit, xs, nab, col) in enumerate([('Soma a −50 mV', [40, 140], 1, '#8a4a3a'),
                                              ('Cono a −50 mV', [20, 55, 90, 125, 160], 3, NAR)]):
        x0 = 30 + i * 340
        e = Escena(x0, 400, k=.5, kz=.4)
        e.membrana(200, 18, h=20, r=4.2, huecos=[(x, 4, 18) for x in xs], semilla=12 + i)
        for j, x in enumerate(xs):
            px, py = e.P(x, 4, 0)
            e.add(x, -30, 0, canal_vd(px, py, 58, 28, 'protNa', 'abierto' if j < nab else 'cerrado', True, None))
        b.append(e.svg())
        for j, x in enumerate(xs[:nab]):
            px, py = e.P(x, 4, 0)
            b.append(flecha([(px, py - 44), (px, py + 36)], 2.4, NAR))
        b.append(rotulo(x0 + 100, 345, tit, 12, 'middle', col, 700))
        b.append(rotulo(x0 + 100, 470, f'{len(xs)} canales · se abren {nab}', 10.5, 'middle', '#333', 700))
    b.append(rotulo(350, 494, 'La proporción que se abre depende solo del voltaje: con más canales, más se abren y antes se llega al umbral.', 10.5, 'middle', '#444'))
    b.append(linea(10, 320, 690, 320, '#e2d6c4', 1))
    return SVG(700, 504, ''.join(b))

# ------------------------------------------------------------------ F2. circuitos locales, en tres tiempos
def tramo_axon(x0, y0, W, activo, refractario, etiqueta):
    """Axón amielínico cortado a lo largo: membrana de arriba y de abajo, citoplasma en medio."""
    s = []
    alto = 70
    yt, yb = y0, y0 + alto
    s.append(f'<rect x="{f(x0)}" y="{f(yt)}" width="{f(W)}" height="{alto}" fill="url(#soma)" opacity=".45"/>')
    s.append(bicapa_recta(x0, x0 + W, yt, r=3, h=7))
    s.append(bicapa_recta(x0, x0 + W, yb, r=3, h=7))
    a, z = activo
    ra, rz = refractario
    s.append(f'<rect x="{f(x0+ra)}" y="{f(yt-22)}" width="{f(rz-ra)}" height="{alto+44}" fill="#9c2a1c" opacity=".07"/>')
    s.append(f'<rect x="{f(x0+a)}" y="{f(yt-22)}" width="{f(z-a)}" height="{alto+44}" fill="#b5650d" opacity=".14"/>')
    # canales en la zona activa
    for xx in (a + 18, z - 18):
        for yy in (yt, yb):
            s.append(canalito(x0 + xx, yy, 12, 20))
    # signos
    for k in range(int(W // 22)):
        xx = x0 + 11 + k * 22
        dentro = '+' if a <= xx - x0 <= z else '−'
        fuera = '−' if a <= xx - x0 <= z else '+'
        cd = ROJ if dentro == '+' else AZ
        cf = ROJ if fuera == '+' else AZ
        s.append(rotulo(xx, yt - 13, fuera, 11, 'middle', cf, 700) + rotulo(xx, yb + 21, fuera, 11, 'middle', cf, 700))
        s.append(rotulo(xx, yt + 20, dentro, 11, 'middle', cd, 700) + rotulo(xx, yb - 12, dentro, 11, 'middle', cd, 700))
    # Na+ entrando
    xm = x0 + (a + z) / 2
    s.append(ion(xm, yt - 30, 5, 'Na') + flecha([(xm + 10, yt - 34), (xm + 10, yt + 10)], 2.2, NAR))
    # corriente local hacia delante (lazo) y hacia atrás
    s.append(f'<path d="M{f(x0+z-8)},{f(y0+alto/2)} C{f(x0+z+40)},{f(y0+alto/2)} {f(x0+z+70)},{f(y0+alto/2)} {f(x0+z+80)},{f(yt-2)}" fill="none" stroke="#c0392b" stroke-width="2.4"/>')
    s.append(flecha([(x0 + z + 80, yt + 6), (x0 + z + 82, yt - 22)], 2.2, '#c0392b'))
    s.append(f'<path d="M{f(x0+z+82)},{f(yt-26)} C{f(x0+z+60)},{f(yt-38)} {f(x0+z+20)},{f(yt-38)} {f(x0+z-6)},{f(yt-26)}" fill="none" stroke="#c0392b" stroke-width="1.6" stroke-dasharray="4,3"/>')
    s.append(rotulo(x0 - 8, y0 + alto / 2 + 4, etiqueta, 12, 'end', '#222', 700))
    return s

def fig_circuitos_3d():
    b = []
    W, x0 = 560, 70
    tiempos = [(60, 140, (0, 60), 't₁'), (180, 260, (60, 180), 't₂'), (300, 380, (180, 300), 't₃')]
    for i, (a, z, refr, et) in enumerate(tiempos):
        b += tramo_axon(x0, 40 + i * 150, W, (a, z), refr, et)
        b.append(rotulo(x0 + (a + z) / 2, 40 + i * 150 + 108, 'PA aquí', 10, 'middle', NAR, 700))
        if refr[1] > refr[0]:
            b.append(rotulo(x0 + (refr[0] + refr[1]) / 2, 40 + i * 150 + 108, 'refractario', 10, 'middle', ROJ, 700))
        b.append(rotulo(x0 + z + 100, 40 + i * 150 + 108, 'se despolariza → umbral', 10, 'start', '#c0392b', 700))
    b.append(flecha([(x0 + 60, 478), (x0 + 460, 478)], 3, '#333'))
    b.append(rotulo(x0 + 260, 496, 'sentido de propagación', 11, 'middle', '#333', 700))
    return SVG(660, 504, ''.join(b))

# ------------------------------------------------------------------ F3. la mielina en 3D
def fig_mielina_3d():
    b = []
    y = 110
    b.append(sombra(360, y + 46, 330, 9))
    b.append(fibra_mielinica(30, y, [250, 500], 0, 34, 12, semilla=3))
    b.append(llamada(140, y - 20, 120, 24, ['Internodo: vaina de mielina (1–2 mm)', 'una célula de Schwann enrollada muchas veces'], color='#8a6d3b'))
    b.append(llamada(270, y + 4, 300, 196, ['Nodo de Ranvier (1–2 µm): axón al descubierto,', 'lleno de canales de Na⁺ voltaje-dependientes'], color=NAR))
    b.append(llamada(117, y - 19, 70, 196, ['Núcleo de la', 'célula de Schwann'], color='#5b3f86'))
    b.append(llamada(500, y + 20, 580, 196, ['Láminas de membrana', '(cara cortada)'], color='#8a6d3b'))
    # oligodendrocito con tres axones
    oy = 330
    b.append(rotulo(20, 268, 'Sistema nervioso central: un oligodendrocito mieliniza trozos de varios axones', 11.5, 'start', '#222', 700))
    for k, ay in enumerate((oy - 30, oy + 30, oy + 90)):
        b.append(cilindro_h(330, ay, 340, 7, 'dend', tapa=True))
        b.append(segmento_mielina(420, ay, 150, 17, 7, capas=4, nucleo=False))
    b.append(tubo(f'M180,{oy+30} C260,{oy-10} 330,{oy-40} 430,{oy-36}', 7, 'dend'))
    b.append(tubo(f'M180,{oy+30} C280,{oy+30} 360,{oy+30} 430,{oy+30}', 7, 'dend'))
    b.append(tubo(f'M180,{oy+30} C260,{oy+70} 330,{oy+95} 430,{oy+96}', 7, 'dend'))
    b.append(soma(160, oy + 30, 30, borde='#6b4f8a'))
    b.append(llamada(150, oy + 50, 60, oy + 104, ['Oligodendrocito'], color='#5b3f86'))
    b.append(rotulo(690, 462, 'En el sistema nervioso periférico, en cambio, cada célula', 10.5, 'end', '#555'))
    b.append(rotulo(690, 476, 'de Schwann hace un solo internodo de un solo axón', 10.5, 'end', '#555'))
    return SVG(700, 486, ''.join(b))

# ------------------------------------------------------------------ F4. conducción saltatoria en viñetas
def fila_saltatoria(y, activo, refr, txt, x0=40, nodos=(190, 380, 570), salto=True):
    s = [fibra_mielinica(x0, y, list(nodos), 0, 26, 10, semilla=5, nucleo=False)]
    for i, n in enumerate(nodos):
        cx = n + 20
        s.append(rotulo(cx, y + 48, f'nodo {i+1}', 10, 'middle', '#555', 700))
        if i == activo:
            s.append(f'<rect x="{f(n+6)}" y="{f(y-40)}" width="28" height="80" rx="4" fill="#b5650d" opacity=".2"/>')
            s.append(ion(cx, y - 46, 5, 'Na') + flecha([(cx, y - 40), (cx, y - 6)], 2.4, NAR))
            if salto and i + 1 < len(nodos):
                nx = nodos[i + 1] + 20
                s.append(f'<path d="M{f(cx+8)},{f(y)} L{f(nx-12)},{f(y)}" stroke="#c0392b" stroke-width="2.6" stroke-dasharray="6,3"/>')
                s.append(flecha([(nx - 30, y), (nx - 6, y)], 2.6, '#c0392b'))
                s.append(f'<path d="M{f(cx)},{f(y-30)} Q{f((cx+nx)/2)},{f(y-80)} {f(nx)},{f(y-30)}" fill="none" stroke="#c0392b" stroke-width="1.4" stroke-dasharray="3,3"/>')
        if i in refr:
            s.append(f'<rect x="{f(n+6)}" y="{f(y-40)}" width="28" height="80" rx="4" fill="#9c2a1c" opacity=".15"/>')
            s.append(rotulo(cx, y - 46, 'refractario', 9.5, 'middle', ROJ, 700))
    s.append(rotulo(660, y + 4, txt[0], 12, 'start', '#222', 700))
    for k, t in enumerate(txt[1:]):
        s.append(rotulo(660, y + 21 + k * 15, t, 11, 'start', '#444'))
    return ''.join(s)

def fig_saltatoria_3d():
    b = []
    b.append(fila_saltatoria(80, 0, [], ['1. PA en el nodo 1', 'Entra Na⁺. La corriente avanza', 'por dentro, bajo la mielina,', 'casi sin escaparse']))
    b.append(fila_saltatoria(230, 1, [0], ['2. El nodo 2 llega al umbral', 'Se abren sus canales de Na⁺ VD', 'y dispara un PA entero.', 'El nodo 1 queda refractario']))
    b.append(fila_saltatoria(380, 2, [1], ['3. Y así nodo a nodo', 'El PA «salta» de nodo en nodo:', 'solo se regenera donde hay', 'canales (en los nodos)'], salto=False))
    return SVG(860, 440, ''.join(b))

# ------------------------------------------------------------------ F5. desmielinización
def fig_desmielinizacion_3d():
    b = []
    for i, (sano, tit, txt) in enumerate([
            (True, 'Fibra sana', ['La corriente llega entera al nodo 2: supera el umbral y dispara un PA']),
            (False, 'Internodo desmielinizado', ['La corriente se escapa por la membrana desnuda (r_m baja y C sube):',
                                                'llega tarde o no llega al umbral (bloqueo de la conducción)'])]):
        y = 80 + i * 170
        x0 = 30
        b.append(rotulo(20, y - 50, tit, 12.5, 'start', VER if sano else ROJ, 700))
        b.append(cilindro_h(x0, y, 600, 10, 'dend', tapa=True))
        b.append(segmento_mielina(x0, y, 130, 26, 10, nucleo=False, tapa=True))
        if sano:
            b.append(segmento_mielina(x0 + 160, y, 300, 26, 10, nucleo=False))
        else:
            b.append(segmento_mielina(x0 + 160, y, 34, 26, 10, nucleo=False))
            b.append(segmento_mielina(x0 + 426, y, 34, 26, 10, nucleo=False))
        b.append(segmento_mielina(x0 + 490, y, 110, 26, 10, nucleo=False))
        for n in (x0 + 130, x0 + 460):
            b.append(puntos_na(n + 10, n + 28, y, 10, 7, int(n)))
        b.append(rotulo(x0 + 150, y + 44, 'nodo 1', 10.5, 'middle', '#555', 700))
        b.append(rotulo(x0 + 480, y + 44, 'nodo 2', 10.5, 'middle', '#555', 700))
        if sano:
            b.append(flecha([(x0 + 156, y), (x0 + 470, y)], 3.4, '#c0392b'))
        else:
            for k in range(10):
                w = 3.4 - k * 0.3
                b.append(linea(x0 + 156 + k * 30, y, x0 + 186 + k * 30, y, '#c0392b', f(w)))
            for xx in range(x0 + 220, x0 + 420, 24):
                b.append(flecha([(xx, y - 6), (xx, y - 34)], 1.5, '#c0392b', cabeza=2))
            b.append(rotulo(x0 + 310, y - 44, 'la corriente se escapa', 10.5, 'middle', '#c0392b', 700))
        for k, t in enumerate(txt):
            b.append(rotulo(x0, y + 66 + k * 15, t, 10.5, 'start', '#333'))
    return SVG(660, 350, ''.join(b))

# ------------------------------------------------------------------ F6. el diámetro
def fig_diametro_3d():
    b = []
    for i, (r, tit, txt) in enumerate([(18, 'Radio r', 'sección = 1 (unidad)'), (36, 'Radio 2r', 'sección = 4: cuatro veces más sitio')]):
        y = 80 + i * 130
        b.append(sombra(260, y + r + 12, 200, 6))
        b.append(cilindro_h(60, y, 380, r, 'dend', tapa=True, corte=True))
        rnd = random.Random(i)
        n = 4 if i == 0 else 16
        for _ in range(n):
            xx = rnd.uniform(100, 400); yy = y + rnd.uniform(-0.7, 0.7) * r
            b.append(ion(xx, yy, 4.5, 'pos'))
        b.append(flecha([(150, y - r - 14), (380, y - r - 14)], 2.4 if i == 0 else 4, '#c0392b'))
        b.append(rotulo(470, y - 6, tit, 12, 'start', '#222', 700))
        b.append(rotulo(470, y + 10, txt, 10.5, 'start', '#444'))
    b.append(rotulo(470, 300, 'doble de radio → 4 veces más sección', 11, 'start', '#c0392b', 700))
    b.append(rotulo(470, 316, '→ 4 veces menos resistencia axial → λ mayor', 11, 'start', '#c0392b', 700))
    b.append(rotulo(470, 332, '→ más velocidad', 11, 'start', '#c0392b', 700))
    return SVG(760, 344, ''.join(b))

if __name__ == '__main__':
    import os
    out = '/tmp/claude-0/s/784312452997/scratchpad/t12'
    os.makedirs(out, exist_ok=True)
    figs = [fig_cono_3d(), fig_circuitos_3d(), fig_mielina_3d(), fig_saltatoria_3d(), fig_desmielinizacion_3d(), fig_diametro_3d()]
    open(out + '/prueba.html', 'w').write('<html><body style="width:1000px">' + '<hr>'.join(figs) + '</body></html>')
