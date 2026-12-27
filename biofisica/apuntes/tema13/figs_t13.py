"""Figuras 3D del Tema 13 (integración neuronal). Las inserta ins_t13.py en tema13_apuntes.html."""
import sys, math, random
sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/herramientas')
sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema11')
from dibujos3d import *
from figs_t11 import SVG, llamada, sb, canal_vd, canalito, bicapa_recta, AZ, MOR, NAR, VER, ROJ, GRI

EXC, INH = '#c0392b', '#1d6fa5'

# ------------------------------------------------------------------ piezas
def boton(cx, cy, r, tipo, ang=-90, largo=40, activo=False):
    """Botón sináptico (terminal presináptico) con su axón entrando por el ángulo dado."""
    a = math.radians(ang)
    x2, y2 = cx + largo * math.cos(a), cy + largo * math.sin(a)
    col = EXC if tipo == 'E' else INH
    s = tubo(f'M{f(x2)},{f(y2)} L{f(cx)},{f(cy)}', r * 0.55, 'dend')
    s += f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="url(#s_{"Na" if tipo == "E" else "Cl"})" stroke="{col}" stroke-width="{1.8 if activo else .8}"/>'
    if activo:
        s += f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r+5)}" fill="none" stroke="{col}" stroke-width="1.4" stroke-dasharray="3,2"/>'
    s += rotulo(cx, cy + r * 0.38, tipo, r * 1.05, 'middle', '#fff', 700)
    return s

def neurona(ox, oy, k=1.0):
    """Neurona esquemática con volumen. Devuelve (svg, puntos) con los sitios de sinapsis."""
    P = lambda x, y: (ox + x * k, oy + y * k)
    def d(pts):
        return 'M' + ' L'.join(f'{f(P(x, y)[0])},{f(P(x, y)[1])}' for x, y in pts)
    def c(pts):
        (a, b), rest = pts[0], pts[1:]
        return f'M{f(P(a,b)[0])},{f(P(a,b)[1])} C' + ' '.join(f'{f(P(x,y)[0])},{f(P(x,y)[1])}' for x, y in rest)
    s = []
    ramas = [[(0, 0), (-30, -20), (-60, -40), (-95, -70)], [(0, 0), (-35, 5), (-70, 8), (-110, 0)],
             [(0, 0), (-25, 25), (-55, 50), (-85, 78)], [(0, 0), (5, -30), (0, -60), (-10, -95)]]
    for r in ramas:
        s.append(tubo(c(r), 9 * k, 'dend'))
    # cono y axón
    a1, a2 = P(30, -10), P(30, 10)
    b1, b2 = P(60, -3), P(60, 3)
    s.append(f'<path d="M{f(a1[0])},{f(a1[1])} L{f(b1[0])},{f(b1[1])} L{f(b2[0])},{f(b2[1])} L{f(a2[0])},{f(a2[1])} Z" fill="url(#v_dend)" stroke="#8a4a3a" stroke-width=".8"/>')
    x0, y0 = P(58, 0)
    s.append(cilindro_h(x0, y0, 150 * k, 3 * k, 'dend', tapa=False))
    s.append(soma(ox, oy, 32 * k))
    sitios = {'distal': P(-95, -70), 'medio': P(-70, 8), 'abajo': P(-55, 50), 'arriba': P(0, -60),
              'soma': P(-14, -30), 'cono': P(48, 0)}
    return ''.join(s), sitios

def ppse(t, t0, amp, tau1=1.2, tau2=5.0):
    if t < t0:
        return 0.0
    x = t - t0
    pk = (tau1 * tau2 / (tau2 - tau1)) * math.log(tau2 / tau1)
    norm = math.exp(-pk / tau2) - math.exp(-pk / tau1)
    return amp * (math.exp(-x / tau2) - math.exp(-x / tau1)) / norm

def traza(x, y, w, h, eventos, umbral=15, disparo=False, titulo='Voltaje en el cono axónico', tmax=40, partes=False):
    """eventos = [(t0, amp, color)]. Dibuja reposo, umbral y la suma (y las partes si partes=True)."""
    V = lambda v: y + h - 12 - (v + 4) * (h - 30) / 34
    X = lambda t: x + 8 + (w - 16) * t / tmax
    s = [f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="6" fill="#fbf8f3" stroke="#d9c7ad" stroke-width=".7"/>',
         rotulo(x + w / 2, y + 14, titulo, 10, 'middle', '#333', 700),
         linea(x + 8, V(0), x + w - 8, V(0), '#aaa', .7, '3,2'),
         linea(x + 8, V(umbral), x + w - 8, V(umbral), '#c0392b', .9, '5,3'),
         rotulo(x + w - 10, V(umbral) - 4, 'umbral', 9, 'end', '#c0392b', 700),
         rotulo(x + w - 10, V(0) + 11, 'reposo', 9, 'end', '#888')]
    if partes and len(eventos) > 1:
        for (t0, a, col) in eventos:
            pts = ' '.join(f'{f(X(t/4))},{f(V(ppse(t/4, t0, a)))}' for t in range(0, tmax * 4 + 1))
            s.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="1.1" stroke-dasharray="3,2"/>')
    pts, cruz = [], None
    for t in range(0, tmax * 4 + 1):
        tt = t / 4
        v = sum(ppse(tt, t0, a) for t0, a, _ in eventos)
        if disparo and v >= umbral and cruz is None:
            cruz = tt
        if cruz is not None:
            break
        pts.append(f'{f(X(tt))},{f(V(v))}')
    s.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#222" stroke-width="1.8"/>')
    if cruz is not None:
        xc = X(cruz)
        s.append(f'<path d="M{f(xc)},{f(V(umbral))} L{f(xc+4)},{f(y+20)} L{f(xc+10)},{f(V(-3))} Q{f(xc+16)},{f(V(-4))} {f(xc+30)},{f(V(0))} L{f(x+w-8)},{f(V(0))}" fill="none" stroke="#222" stroke-width="1.8"/>')
        s.append(rotulo(xc + 16, y + 30, '¡PA!', 11, 'start', '#c0392b', 700))
    for (t0, a, col) in eventos:
        s.append(f'<path d="M{f(X(t0))},{f(y+h-4)} l-4,-7 h8 Z" fill="{col}"/>')
    return ''.join(s)

# ------------------------------------------------------------------ F1. sinapsis excitadora e inhibidora
def una_sinapsis(x0, tipo):
    s = []
    exc = tipo == 'E'
    col = EXC if exc else INH
    cx = x0 + 150
    # terminal presináptico
    s.append(f'<path d="M{cx-120},150 C{cx-130},60 {cx-60},20 {cx},20 C{cx+60},20 {cx+130},60 {cx+120},150 Z" fill="url(#soma)" stroke="#8a4a3a" stroke-width="1"/>')
    s.append(tubo(f'M{cx},20 L{cx},-10', 26, 'dend'))
    rnd = random.Random(3 if exc else 4)
    for _ in range(9):
        vx, vy = cx + rnd.uniform(-85, 85), rnd.uniform(55, 120)
        if exc:
            s.append(vesicula(vx, vy, 11))
        else:
            s.append(f'<g transform="translate({f(vx)},{f(vy)}) scale(1,.55)">{vesicula(0, 0, 12)}</g>')
    # vesícula fusionándose y neurotransmisor en la hendidura
    s.append(f'<path d="M{cx-14},150 Q{cx},128 {cx+14},150" fill="#fdf6e8" stroke="#3f67a8" stroke-width="1.2"/>')
    nt = '#e2483c' if exc else '#2e8b57'
    for i in range(8):
        s.append(f'<circle cx="{f(cx-30+i*8.5)}" cy="{f(160+(i%3)*4)}" r="2.6" fill="{nt}"/>')
    # densidades
    if exc:
        s.append(f'<rect x="{cx-70}" y="214" width="140" height="10" rx="4" fill="#5b3a2a" opacity=".55"/>')
        s.append(f'<rect x="{cx-70}" y="146" width="140" height="4" rx="2" fill="#5b3a2a" opacity=".45"/>')
    else:
        s.append(f'<rect x="{cx-70}" y="218" width="140" height="5" rx="2" fill="#5b3a2a" opacity=".45"/>')
        s.append(f'<rect x="{cx-70}" y="146" width="140" height="4" rx="2" fill="#5b3a2a" opacity=".45"/>')
    # membrana postsináptica con el receptor-canal
    e = Escena(x0 + 10, 250, k=.5, kz=.4)
    e.membrana(260, 20, h=24, r=4.8, huecos=[(140, 4, 30)], semilla=7 if exc else 8)
    px, py = e.P(140, 4, 0)
    e.add(140, -30, 0, canal_cortado(px, py, alto=76, ancho=46, color='protNa' if exc else 'protCl', ion_tipo='Na' if exc else 'Cl', n_iones=2))
    s.append(e.svg())
    for i in range(2):
        s.append(f'<circle cx="{f(px-10+i*20)}" cy="{f(py-40)}" r="3" fill="{nt}" stroke="#fff" stroke-width=".6"/>')
    s.append(flecha([(px + 32, py - 34), (px + 32, py + 40)], 2.8, col))
    s.append(ion(px + 48, py - 30, 5.5, 'Na' if exc else 'Cl'))
    # mini traza
    s.append(f'<rect x="{x0+20}" y="350" width="260" height="70" rx="6" fill="#fbf8f3" stroke="#d9c7ad" stroke-width=".7"/>')
    yb = 390
    pts = ' '.join(f'{f(x0+30+t*2.4)},{f(yb-(1 if exc else -1)*ppse(t/1.0,10,26,1.5,12))}' for t in range(0, 100))
    s.append(linea(x0 + 30, yb, x0 + 270, yb, '#aaa', .7, '3,2'))
    s.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2"/>')
    s.append(rotulo(x0 + 150, 364 if exc else 414, 'PPSE: despolariza' if exc else 'PPSI: hiperpolariza', 11, 'middle', col, 700))
    return ''.join(s)

def fig_sinapsis_3d():
    b = [una_sinapsis(0, 'E'), una_sinapsis(330, 'I')]
    b.append(rotulo(150, 448, 'Sinapsis excitadora (Gray tipo I)', 12.5, 'middle', EXC, 700))
    b.append(rotulo(480, 448, 'Sinapsis inhibidora (Gray tipo II)', 12.5, 'middle', INH, 700))
    txt = [('Glutamato · vesículas redondas', 'Densidad postsináptica gruesa (asimétrica)', 'Receptor-canal que deja entrar Na⁺'),
           ('GABA o glicina · vesículas aplanadas', 'Densidades finas e iguales (simétrica)', 'Receptor-canal que deja entrar Cl⁻')]
    for i, t3 in enumerate(txt):
        for k, t in enumerate(t3):
            b.append(rotulo(150 + i * 330, 466 + k * 15, t, 10.5, 'middle', '#444'))
    b.append(rotulo(8, 8, 'TERMINAL PRESINÁPTICO', 9.5, 'start', '#8a4a3a', 700).replace('y="8"', 'y="-2"'))
    b.append(rotulo(8, 178, 'hendidura', 9.5, 'start', '#777', 700))
    b.append(rotulo(8, 330, 'NEURONA POSTSINÁPTICA', 9.5, 'start', '#8a4a3a', 700))
    return SVG(640, 512, ''.join(b)).replace('viewBox="0 0 640 512"', 'viewBox="0 -14 640 526"')

# ------------------------------------------------------------------ F2. sumaciones en viñetas
def vineta_suma(x0, y0, W, tit, botones, eventos, disparo, txt, umbral=15, partes=False):
    s = [f'<rect x="{f(x0)}" y="{f(y0)}" width="{W}" height="300" rx="8" fill="#fff" stroke="#e2d6c4"/>',
         rotulo(x0 + W / 2, y0 + 20, tit, 11.5, 'middle', '#222', 700)]
    nsvg, sit = neurona(x0 + 120, y0 + 120, 0.82)
    s.append(nsvg)
    for (sitio, tipo, ang) in botones:
        bx, by = sit[sitio]
        s.append(boton(bx + 9 * math.cos(math.radians(ang)), by + 9 * math.sin(math.radians(ang)), 8, tipo, ang, 26, True))
    cx, cy = sit['cono']
    s.append(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="8" fill="none" stroke="#b5650d" stroke-width="1.6"/>')
    s.append(traza(x0 + 10, y0 + 196, W - 20, 70, eventos, umbral, disparo, 'Voltaje en el cono axónico', partes=partes))
    for k, t in enumerate(txt):
        s.append(rotulo(x0 + W / 2, y0 + 282 + k * 13, t, 10, 'middle', '#444'))
    return ''.join(s)

def fig_sumacion_temporal():
    W = 300
    b = [vineta_suma(4, 4, W, '1. Un solo PPSE', [('medio', 'E', 200)], [(5, 8, EXC)], False,
                     ['No llega al umbral: se apaga']),
         vineta_suma(4 + W + 10, 4, W, '2. Sumación temporal', [('medio', 'E', 200)], [(5, 8, EXC), (9, 8, EXC), (13, 8, EXC)], True,
                     ['La MISMA sinapsis, muy seguida: se suman'], partes=True)]
    return SVG(2 * W + 18, 324, ''.join(b))

def fig_sumacion_espacial():
    W = 300
    b = [vineta_suma(4, 4, W, '3. Sumación espacial', [('medio', 'E', 200), ('arriba', 'E', 270), ('abajo', 'E', 150)],
                     [(5, 6.5, EXC), (5.6, 6.5, '#e67e22'), (6.2, 6.5, '#d35400')], True,
                     ['Sinapsis DISTINTAS a la vez: se suman'], partes=True),
         vineta_suma(4 + W + 10, 4, W, '4. Excitación + inhibición', [('medio', 'E', 200), ('arriba', 'E', 270), ('soma', 'I', 250)],
                     [(5, 8, EXC), (5.5, 8, '#e67e22'), (6, -8, INH)], False,
                     ['El PPSI resta: la suma no llega al umbral'], partes=True)]
    return SVG(2 * W + 18, 324, ''.join(b))

# ------------------------------------------------------------------ F3. localización de la sinapsis
def fig_localizacion_3d():
    W = 300
    b = [vineta_suma(4, 4, W, 'Sinapsis cerca del soma', [('soma', 'E', 250)], [(5, 12, EXC)], False,
                     ['Llega al cono casi entero']),
         vineta_suma(4 + W + 10, 4, W, 'La misma, en una dendrita lejana', [('distal', 'E', 225)], [(5, 4, EXC)], False,
                     ['Pierde amplitud por el camino (λ)'])]
    return SVG(2 * W + 18, 324, ''.join(b))

# ------------------------------------------------------------------ F4. la neurona como integradora (compartimentos)
def fig_compartimentos_3d():
    b = []
    nsvg, sit = neurona(230, 170, 1.5)
    # zonas coloreadas
    b.append(f'<ellipse cx="135" cy="150" rx="140" ry="135" fill="#2d6f9c" opacity=".07"/>')
    b.append(nsvg)
    cx, cy = sit['cono']
    b.append(f'<ellipse cx="{f(cx+8)}" cy="{f(cy)}" rx="30" ry="24" fill="#b5650d" opacity=".18"/>')
    # terminal
    b.append(f'<circle cx="565" cy="170" r="12" fill="url(#s_Na)" stroke="{VER}" stroke-width="1.2"/>')
    b.append(f'<circle cx="585" cy="160" r="9" fill="url(#s_Na)" stroke="{VER}" stroke-width="1.2"/>')
    b.append(f'<circle cx="582" cy="184" r="9" fill="url(#s_Na)" stroke="{VER}" stroke-width="1.2"/>')
    rnd = random.Random(5)
    for nombre, ang in (('distal', 200), ('medio', 190), ('abajo', 140), ('arriba', 260), ('soma', 240)):
        bx, by = sit[nombre]
        b.append(boton(bx + 12 * math.cos(math.radians(ang)), by + 12 * math.sin(math.radians(ang)), 8, 'E' if nombre != 'soma' else 'I', ang, 22))
    b.append(rotulo(20, 320, '1. Somatodendrítico: RECIBE', 11.5, 'start', '#2d6f9c', 700))
    b.append(rotulo(20, 335, 'receptores-canal (canales activados por ligando):', 10.5, 'start', '#444'))
    b.append(rotulo(20, 349, 'PPSE y PPSI que se propagan con decremento', 10.5, 'start', '#444'))
    b.append(rotulo(330, 320, '2. Cono axónico: INTEGRA y DECIDE', 11.5, 'start', NAR, 700))
    b.append(rotulo(330, 335, 'muchos canales de Na⁺ voltaje-dependientes:', 10.5, 'start', '#444'))
    b.append(rotulo(330, 349, 'si la suma pasa el umbral, nace el PA', 10.5, 'start', '#444'))
    b.append(rotulo(330, 375, '3. Axón: CONDUCE (todo o nada)', 11.5, 'start', '#8a4a3a', 700))
    b.append(rotulo(330, 400, '4. Terminal: TRANSMITE', 11.5, 'start', VER, 700))
    b.append(rotulo(330, 415, 'canales de Ca²⁺ voltaje-dependientes → liberación', 10.5, 'start', '#444'))
    b.append(llamada(cx + 8, cy - 16, 400, 60, ['zona de disparo'], color=NAR))
    b.append(flecha([(380, 210), (540, 210)], 2.6, ROJ))
    return SVG(620, 425, ''.join(b))

if __name__ == '__main__':
    import os
    out = '/tmp/claude-0/s/784312452997/scratchpad/t13'
    os.makedirs(out, exist_ok=True)
    figs = [fig_sinapsis_3d(), fig_sumacion_temporal(), fig_sumacion_espacial(), fig_localizacion_3d(), fig_compartimentos_3d()]
    open(out + '/prueba.html', 'w').write('<html><body style="width:900px">' + '<hr>'.join(figs) + '</body></html>')
