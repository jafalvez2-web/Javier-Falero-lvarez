"""Figuras 3D del Tema 14 (comunicación celular). Las usa gen_tema14.py."""
import sys, math
sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/herramientas')
sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema11')
from dibujos3d import *
from figs_t11 import sb, llamada, bicapa_recta, AZ, MOR, NAR, VER, ROJ, GRI

def _r(id_, a, b, c):
    return (f'<radialGradient id="{id_}" cx=".42" cy=".38" r=".65" fx=".32" fy=".26">'
            f'<stop offset="0" stop-color="{a}"/><stop offset=".55" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></radialGradient>')

COL = {  # gradiente: (claro, medio, oscuro)
    'alfa': ('#fff1de', '#f0a24a', '#9a5410'), 'beta': ('#e6fbf7', '#5cc2b0', '#1f6f62'),
    'gam': ('#f3ffe6', '#9ad15a', '#4d7a1c'), 'ac': ('#f6efff', '#b39ae0', '#55388f'),
    'pka': ('#fff0f5', '#e38fb0', '#94365c'), 'plc': ('#eef7ff', '#7fb0e6', '#28568f'),
    'pkc': ('#fff7e6', '#e9c06a', '#8a6416'), 'hsp': ('#ffffff', '#c9ccd2', '#71767e'),
    'rh': ('#fffbe6', '#f0d36a', '#93741a'), 'dna': ('#eef6ff', '#8fb7e8', '#2a5596'),
    'lig': ('#ffe3e0', '#e2483c', '#8a1610'), 'horm': ('#fff6dc', '#f2bf45', '#9a6a08'),
    'cel': ('#fffaf5', '#f6dccd', '#c99780'), 'mito': ('#fff0e6', '#f0a789', '#9c4a2c'),
    'tn': ('#f4ecff', '#c3a6ef', '#6b45a8'), 'cam': ('#e9fff5', '#74d3a6', '#24774f'),
}
EXTRA = ''.join(_r('g_' + k, *v) for k, v in COL.items()) + \
    '<linearGradient id="g_re" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff3e3"/><stop offset="1" stop-color="#f1c99a"/></linearGradient>' + \
    '<linearGradient id="g_vaso" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a1010"/><stop offset=".3" stop-color="#d9473a"/><stop offset=".5" stop-color="#f6a294"/><stop offset=".7" stop-color="#d9473a"/><stop offset="1" stop-color="#7a1010"/></linearGradient>'

def SVG(w, h, body, maxw=None):
    st = f' style="max-width:{maxw}mm"' if maxw else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"{st}>{defs(EXTRA)}'
            f'<marker id="pk" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 Z" fill="#444"/></marker>'
            f'{body}</svg>')

def blob(cx, cy, rx, ry, g, txt='', ts=None, rot=0, sombra_=True, tc='#fff'):
    d = COL[g][2]
    s = sombra(cx + rx * .15, cy + ry * .95, rx * .9, ry * .25) if sombra_ else ''
    tr = f' transform="rotate({rot} {f(cx)} {f(cy)})"' if rot else ''
    s += f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="url(#g_{g})" stroke="{d}" stroke-width=".9"{tr}/>'
    if txt:
        ts = ts or min(rx, ry) * 0.95
        s += rotulo(cx, cy + ts * 0.36, txt, f(ts), 'middle', tc, 700)
    return s

def pill(x, y, t, col='#c0392b', ts=8.5):
    w = len(t) * ts * 0.62 + 8
    return (f'<rect x="{f(x-w/2)}" y="{f(y-ts*0.8)}" width="{f(w)}" height="{f(ts*1.6)}" rx="{f(ts*0.8)}" fill="{col}" stroke="#fff" stroke-width=".8"/>'
            + rotulo(x, y + ts * 0.36, t, ts, 'middle', '#fff', 700))

def fosfato(x, y, r=6):
    return esfera(x, y, r, 'Na', txt='P', tsize=r * 1.2)

def panel(x, y, w, h, n, tit):
    s = ""   # sin recuadro
    s += f'<circle cx="{x+16}" cy="{y+16}" r="10" fill="#9b7b55"/>' + rotulo(x + 16, y + 20, str(n), 11, 'middle', '#fff', 700)
    s += rotulo(x + 32, y + 20, tit, 11.5, 'start', '#222', 700)
    return s

def mem(x1, x2, y, r=3.0, h=7.5, cab='cab'):
    return (f'<rect x="{f(x1)}" y="{f(y-h)}" width="{f(x2-x1)}" height="{f(2*h)}" fill="#f6e7b8"/>' + bicapa_recta(x1, x2, y, r, h, cab))

def lig(x, y, r=6, tipo='lig'):
    """Primer mensajero: rombo con volumen."""
    c = COL[tipo]
    return (f'<path d="M{f(x)},{f(y-r*1.2)} L{f(x+r)},{f(y)} L{f(x)},{f(y+r*1.2)} L{f(x-r)},{f(y)} Z" fill="url(#g_{tipo})" stroke="{c[2]}" stroke-width=".8"/>')

def rec7(cx, y, lig_=False, activo=False, col='protG', esc=1.0):
    """Receptor de siete segmentos transmembrana (asociado a proteína G)."""
    s = []
    xs = [cx + (i - 3) * 8.5 * esc for i in range(7)]
    top, bot = y - 15 * esc, y + 15 * esc
    c = CILINDROS[col][0]
    # bucles extracelulares (entre 1-2,3-4,5-6) e intracelulares (2-3,4-5,6-7)
    for i in range(6):
        if i % 2 == 0:
            s.append(f'<path d="M{f(xs[i])},{f(top)} Q{f((xs[i]+xs[i+1])/2)},{f(top-9*esc)} {f(xs[i+1])},{f(top)}" fill="none" stroke="{c}" stroke-width="{f(2.4*esc)}"/>')
        else:
            dy = 14 if (activo and i == 5) else 9
            s.append(f'<path d="M{f(xs[i])},{f(bot)} Q{f((xs[i]+xs[i+1])/2)},{f(bot+dy*esc)} {f(xs[i+1])},{f(bot)}" fill="none" stroke="{c}" stroke-width="{f(2.4*esc)}"/>')
    s.append(f'<path d="M{f(xs[0])},{f(top)} q-6,-10 -14,-12" fill="none" stroke="{c}" stroke-width="{f(2.4*esc)}"/>')  # N-terminal
    s.append(f'<path d="M{f(xs[6])},{f(bot)} q4,10 12,12" fill="none" stroke="{c}" stroke-width="{f(2.4*esc)}"/>')  # C-terminal
    for i, x in enumerate(xs):
        dx = (3.5 if i >= 5 else 0) * esc if activo else 0
        s.append(helice(x, top, x + dx, bot, 7.2 * esc, col))
    if lig_:
        s.append(lig(cx, top + 6 * esc, 6.5 * esc))
    return ''.join(s)

def protG(cx, y, nuc='GDP', partes='abg', esc=1.0):
    """Proteína G heterotrimérica pegada a la cara interna (y = cara interna de la membrana)."""
    s = ''
    if 'b' in partes:
        s += blob(cx + 25 * esc, y + 17 * esc, 15 * esc, 12 * esc, 'beta', 'β')
        s += blob(cx + 37 * esc, y + 4 * esc, 6.5 * esc, 8 * esc, 'gam', 'γ', sombra_=False)
    if 'a' in partes:
        s += f'<path d="M{f(cx-10*esc)},{f(y+6*esc)} q-3,-6 -2,-10" stroke="#9a5410" stroke-width="1.6" fill="none"/>'
        s += blob(cx, y + 17 * esc, 20 * esc, 15 * esc, 'alfa', 'α')
        if nuc:
            s += pill(cx, y + 33 * esc, nuc, '#7b828c' if nuc == 'GDP' else '#c0392b', 8 * esc)
    return s

def alfa(cx, cy, nuc='GTP', esc=1.0, txt='α'):
    s = blob(cx, cy, 20 * esc, 15 * esc, 'alfa', txt)
    if nuc:
        s += pill(cx, cy + 16 * esc, nuc, '#7b828c' if nuc == 'GDP' else '#c0392b', 8 * esc)
    return s

def betagam(cx, cy, esc=1.0):
    return blob(cx, cy + 6 * esc, 15 * esc, 12 * esc, 'beta', 'β') + blob(cx + 12 * esc, cy - 8 * esc, 6.5 * esc, 8 * esc, 'gam', 'γ', sombra_=False)

def flechita(x1, y1, x2, y2, col='#444', w=1.4, dash=None, curva=0):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    if curva:
        mx, my = (x1 + x2) / 2 - curva * (y2 - y1) / 100, (y1 + y2) / 2 + curva * (x2 - x1) / 100
        return f'<path d="M{f(x1)},{f(y1)} Q{f(mx)},{f(my)} {f(x2)},{f(y2)}" fill="none" stroke="{col}" stroke-width="{w}"{d} marker-end="url(#pk)"/>'
    return f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{col}" stroke-width="{w}"{d} marker-end="url(#pk)"/>'

def celula(cx, cy, rx, ry, nucleo=True, g='cel'):
    s = sombra(cx + rx * .1, cy + ry * 1.0, rx * .85, ry * .14)
    s += f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="url(#g_{g})" stroke="#b07a62" stroke-width="1.2"/>'
    if nucleo:
        s += f'<ellipse cx="{f(cx+rx*.08)}" cy="{f(cy+ry*.06)}" rx="{f(rx*.32)}" ry="{f(ry*.3)}" fill="url(#s_nucleo)" opacity=".8"/>'
    return s

# ====================================================================== F1. tipos de comunicación
def fig_tipos():
    b = []
    W = 660
    # fila 1: contacto, autocrina, paracrina
    b.append(panel(5, 5, 210, 175, 1, 'Dependiente de contacto'))
    b.append(celula(70, 105, 48, 42) + celula(160, 105, 48, 42))
    for k in range(3):
        y = 85 + k * 18
        b.append(f'<rect x="{110}" y="{f(y-3)}" width="10" height="6" rx="3" fill="url(#g_ac)" stroke="#55388f" stroke-width=".6"/>')
        b.append(lig(122, y, 4.5))
    b.append(rotulo(110, 168, 'molécula de una membrana + receptor de la otra', 9.5, 'middle', '#555'))
    b.append(panel(225, 5, 210, 175, 2, 'Autocrina'))
    b.append(celula(330, 108, 62, 50))
    for (x, y) in [(300, 60), (360, 56), (385, 80)]:
        b.append(lig(x, y, 4.5))
    b.append(flechita(318, 76, 302, 64, '#c0392b', 1.2, curva=30) + flechita(370, 70, 383, 72, '#c0392b', 1.2))
    b.append(rotulo(330, 168, 'actúa sobre la misma célula que la libera', 9.5, 'middle', '#555'))
    b.append(panel(445, 5, 210, 175, 3, 'Paracrina'))
    b.append(celula(500, 105, 40, 36) + celula(605, 80, 34, 30, g='mito') + celula(605, 140, 34, 26, g='mito'))
    for (x, y) in [(550, 92), (565, 104), (556, 120), (575, 95)]:
        b.append(lig(x, y, 4))
    b.append(flechita(540, 100, 570, 88, '#c0392b', 1.2) + flechita(540, 112, 570, 130, '#c0392b', 1.2))
    b.append(rotulo(550, 168, 'actúa sobre células vecinas (difusión)', 9.5, 'middle', '#555'))
    # fila 2: endocrina y sináptica
    b.append(panel(5, 190, 320, 200, 4, 'Endocrina (a distancia)'))
    b.append(celula(60, 270, 36, 34) + rotulo(60, 322, 'célula endocrina', 9.5, 'middle', '#555'))
    b.append(f'<path d="M100,250 C150,248 170,248 300,250 L300,290 C170,292 150,292 100,290 Z" fill="url(#g_vaso)" stroke="#7a1010"/>')
    for k in range(7):
        b.append(lig(118 + k * 26, 264 + (k % 2) * 12, 4.2))
    b.append(rotulo(200, 306, 'sangre', 10, 'middle', '#7a1010', 700))
    b.append(celula(280, 350, 34, 26) + flechita(270, 292, 274, 322, '#c0392b', 1.3))
    b.append(rotulo(200, 352, 'célula diana lejana', 9.5, 'end', '#555'))
    b.append(rotulo(165, 380, 'hormonas · nM–pM · lenta (minutos u horas)', 9.5, 'middle', '#555', 700))
    b.append(panel(335, 190, 320, 200, 5, 'Nerviosa (sináptica)'))
    b.append(soma(385, 285, 26))
    b.append(tubo('M408,280 C450,270 500,282 560,282', 7, 'dend'))
    b.append(f'<circle cx="572" cy="282" r="14" fill="url(#s_Na)" stroke="#9a6a08"/>')
    b.append(f'<path d="M592,250 Q598,282 592,314" fill="none" stroke="#b07a62" stroke-width="10"/>')
    b.append(f'<path d="M600,240 Q610,282 600,324 L650,324 L650,240 Z" fill="url(#g_mito)" stroke="#9c4a2c"/>')
    for k in range(3):
        b.append(lig(586, 272 + k * 10, 2.8))
    b.append(rotulo(625, 340, 'neurona, músculo', 9, 'middle', '#555'))
    b.append(rotulo(625, 351, 'o glándula', 9, 'middle', '#555'))
    b.append(llamada(496, 282, 470, 240, 'potencial de acción', 'end', '#c0392b', 9.5))
    b.append(rotulo(495, 380, 'neurotransmisor · µM · rápida (ms)', 9.5, 'middle', '#555', 700))
    return SVG(W, 395, ''.join(b))

# ====================================================================== F2. hidrofílicas frente a lipofílicas
def fig_hidro_lipo():
    b = []
    b.append(f'<path d="M20,70 Q330,40 640,70 L640,330 L20,330 Z" fill="#fff6ef"/>')
    b.append(mem(20, 640, 70, 3, 7))
    b.append(rotulo(30, 30, 'EXTERIOR', 10, 'start', '#777', 700) + rotulo(30, 105, 'CITOSOL', 10, 'start', '#777', 700))
    # izquierda: hidrofílica
    b.append(rotulo(170, 18, 'Molécula hidrofílica', 12, 'middle', AZ, 700))
    b.append(rotulo(170, 32, '(péptidos, aminas, neurotransmisores)', 9.5, 'middle', '#555'))
    b.append(f'<g>{rec7(170, 70, lig_=True)}</g>')
    b.append(protG(160, 92, 'GTP'))
    b.append(flechita(170, 140, 170, 170) + rotulo(170, 186, 'segundos mensajeros', 10, 'middle', '#333', 700))
    b.append(rotulo(170, 200, '(AMPc, IP₃, Ca²⁺…)', 9.5, 'middle', '#555'))
    b.append(flechita(170, 208, 170, 230) + rotulo(170, 246, 'fosforila proteínas que ya existen', 10, 'middle', '#333'))
    b.append(pill(170, 268, 'ms – minutos', AZ, 10))
    # al lado, una que choca con la bicapa
    b.append(lig(80, 40, 6, 'lig') + f'<path d="M84,50 L96,58" stroke="#999" stroke-width="1.2"/>' + rotulo(70, 22, 'no cruza', 9, 'middle', '#999', 700))
    # derecha: lipofílica
    b.append(rotulo(480, 18, 'Molécula lipofílica', 12, 'middle', NAR, 700))
    b.append(rotulo(480, 32, '(esteroides, hormonas tiroideas)', 9.5, 'middle', '#555'))
    # esteroide cruzando
    def esteroide(x, y, k=1):
        s = ''
        for dx, dy in [(0, 0), (10, -6), (20, 0), (30, -6)]:
            xx, yy = x + dx * k, y + dy * k
            pts = ' '.join(f'{f(xx + 6*k*math.cos(math.radians(a)))},{f(yy + 6*k*math.sin(math.radians(a)))}' for a in range(30, 390, 60))
            s += f'<polygon points="{pts}" fill="url(#g_horm)" stroke="#9a6a08" stroke-width=".8"/>'
        return s
    b.append(esteroide(400, 38))
    b.append(flechita(420, 50, 440, 92, '#9a6a08', 1.3))
    b.append(esteroide(440, 108, .8))
    b.append(blob(500, 140, 26, 15, 'rh', 'R', tc='#5a4400') + rotulo(540, 128, 'receptor citoplasmático', 9, 'start', '#555'))
    # núcleo
    b.append(f'<ellipse cx="520" cy="250" rx="100" ry="60" fill="url(#nucleo_int)" stroke="#6a4f93" stroke-width="1.4"/>')
    b.append(rotulo(600, 210, 'núcleo', 10, 'start', '#6a4f93', 700))
    b.append(flechita(500, 158, 500, 205, '#6a4f93', 1.4))
    # ADN doble hélice
    p1 = 'M440,250 ' + ' '.join(f'L{440+i*4},{f(250+7*math.sin(i*0.6))}' for i in range(1, 40))
    p2 = 'M440,250 ' + ' '.join(f'L{440+i*4},{f(250-7*math.sin(i*0.6))}' for i in range(1, 40))
    b.append(f'<path d="{p1}" fill="none" stroke="#2a5596" stroke-width="2.2"/><path d="{p2}" fill="none" stroke="#c0392b" stroke-width="2.2"/>')
    b.append(blob(470, 236, 16, 10, 'rh', 'R', tc='#5a4400', sombra_=False))
    b.append(rotulo(520, 280, 'ADN → ARNm → proteína nueva', 10, 'middle', '#333', 700))
    b.append(pill(520, 302, '≥ 2–3 horas', NAR, 10))
    return SVG(660, 335, ''.join(b))

# ====================================================================== F3. afinidad (gráfica)
def fig_afinidad():
    X0, Y0, W, H = 70, 30, 260, 190
    lx = lambda c: X0 + W * (math.log10(c) + 12) / 9   # 1e-12 .. 1e-3 M
    vy = lambda v: Y0 + H * (1 - v)
    b = [linea(X0, Y0 + H, X0 + W, Y0 + H, '#222', 1.2), linea(X0, Y0, X0, Y0 + H, '#222', 1.2)]
    for e in range(-12, -2, 1):
        b.append(linea(lx(10**e), Y0 + H, lx(10**e), Y0 + H + 4, '#222'))
    for e, t in [(-12, 'pM'), (-9, 'nM'), (-6, 'µM'), (-3, 'mM')]:
        b.append(rotulo(lx(10**e), Y0 + H + 17, t, 10.5, 'middle', '#222', 700))
    for v in (0, .5, 1):
        b.append(rotulo(X0 - 6, vy(v) + 4, str(v).replace('.', ','), 10, 'end'))
        b.append(linea(X0, vy(v), X0 + W, vy(v), '#e3e3e3', .6))
    for Kd, col, t in [(1e-9, NAR, 'hormona (K_d ≈ nM)'), (1e-6, AZ, 'neurotransmisor (K_d ≈ µM)')]:
        pts = ' L'.join(f'{f(lx(10**e))},{f(vy(10**e/(10**e+Kd)))}' for e in [x/20 for x in range(-240, -59)])
        b.append(f'<path d="M{pts}" fill="none" stroke="{col}" stroke-width="2.4"/>')
        b.append(f'<circle cx="{f(lx(Kd))}" cy="{f(vy(.5))}" r="3.5" fill="{col}"/>')
    b.append(rotulo(lx(1e-9) - 6, vy(.85), 'hormona', 10.5, 'end', NAR, 700) + rotulo(lx(1e-9) - 6, vy(.85) + 12, 'alta afinidad', 9, 'end', NAR))
    b.append(rotulo(lx(1e-6) + 8, vy(.22), 'neurotransmisor', 10.5, 'start', AZ, 700) + rotulo(lx(1e-6) + 8, vy(.22) + 12, 'baja afinidad', 9, 'start', AZ))
    b.append(rotulo(X0 + W / 2, Y0 + H + 34, 'concentración del mensajero (escala logarítmica)', 10, 'middle', '#222', 700))
    b.append(f'<text x="22" y="{Y0+H/2}" font-size="10" text-anchor="middle" font-weight="700" transform="rotate(-90 22 {Y0+H/2})">fracción de receptores ocupados</text>')
    # derecha: curso temporal en la sinapsis
    X1, W1 = 400, 240
    b.append(linea(X1, Y0 + H, X1 + W1, Y0 + H, '#222', 1.2) + linea(X1, Y0, X1, Y0 + H, '#222', 1.2))
    tx = lambda t: X1 + W1 * t / 10
    conc = lambda t: 0 if t < 1 else math.exp(-(t - 1) / 0.8)
    pts = ' L'.join(f'{f(tx(t/10))},{f(vy(conc(t/10)*0.95))}' for t in range(0, 101))
    b.append(f'<path d="M{pts}" fill="none" stroke="#999" stroke-width="2" stroke-dasharray="5,3"/>')
    ocu = lambda t: (conc(t) * 1000 / (conc(t) * 1000 + 1)) if conc(t) > 0 else 0   # pico ≈ 1 mM, Kd 1 µM
    ocuN = lambda t: (conc(t) * 0.95 / (conc(t) * 0.95 + 0.1))
    pts = ' L'.join(f'{f(tx(t/10))},{f(vy(ocuN(t/10)*0.95))}' for t in range(0, 101))
    b.append(f'<path d="M{pts}" fill="none" stroke="{AZ}" stroke-width="2.4"/>')
    b.append(rotulo(tx(1.7), vy(.98), 'neurotransmisor en la hendidura', 9.5, 'start', '#777'))
    b.append(rotulo(tx(3.2), vy(.42), 'receptores ocupados', 9.5, 'start', AZ, 700))
    b.append(rotulo(tx(3.2), vy(.42) + 12, 'se sueltan enseguida', 9, 'start', AZ))
    b.append(rotulo(X1 + W1 / 2, Y0 + H + 17, 'tiempo (milisegundos)', 10, 'middle', '#222', 700))
    b.append(rotulo(X1 + W1 / 2, Y0 + H + 34, 'en cuanto baja el neurotransmisor, se suelta', 10, 'middle', '#222'))
    b.append(rotulo(X0 + W / 2, 16, 'A. Afinidad', 12, 'middle', '#222', 700) + rotulo(X1 + W1 / 2, 16, 'B. Por qué la sinapsis es rápida', 12, 'middle', '#222', 700))
    return SVG(660, 262, ''.join(b))

# ====================================================================== F4. receptor ionotrópico (nicotínico)
def canal_lig(cx, ym, abierto, n_lig=2):
    s = []
    for sg in (-1, 1):
        x = cx + sg * 15
        # dominio extracelular grande + transmembrana
        s.append(f'<path d="M{f(x-11)},{f(ym-52)} Q{f(x)},{f(ym-62)} {f(x+11)},{f(ym-52)} L{f(x+9)},{f(ym+14)} Q{f(x)},{f(ym+20)} {f(x-9)},{f(ym+14)} Z" '
                 f'fill="url(#c_protNa)" stroke="#6b4a05" stroke-width=".8"/>')
        s.append(helice(cx + sg * (9 if abierto else 3), ym - 10, cx + sg * (9 if abierto else 3), ym + 13, 6.5, 'protNa'))
    s.append(f'<rect x="{f(cx-(5 if abierto else 1))}" y="{f(ym-50)}" width="{10 if abierto else 2}" height="64" fill="url(#agua)" opacity=".95"/>')
    if n_lig:
        for sg in (-1, 1):
            s.append(lig(cx + sg * 27, ym - 36, 6))
    return ''.join(s)

def fig_ionotropico():
    b = []
    for k, (ab, tit) in enumerate([(False, 'Sin ligando: cerrado'), (True, 'Con 2 acetilcolinas: abierto')]):
        x0 = 10 + k * 330
        b.append(panel(x0, 5, 310, 235, k + 1, tit))
        ym = 150
        b.append(mem(x0 + 10, x0 + 300, ym))
        cx = x0 + 155
        b.append(f'<rect x="{cx-32}" y="{ym-12}" width="64" height="24" fill="#fffdf9"/>')
        b.append(canal_lig(cx, ym, ab, 2 if ab else 0))
        if not ab:
            for (x, y) in [(x0 + 60, 60), (x0 + 250, 70)]:
                b.append(lig(x, y, 6))
            b.append(rotulo(x0 + 155, 225, 'el poro está cerrado: no pasa nada', 10, 'middle', '#555'))
        else:
            for i, y in enumerate([92, 128, 165]):
                b.append(ion(cx, y, 5, 'Na'))
            b.append(flechita(cx + 40, 80, cx + 40, 200, '#9a6a08', 1.6))
            b.append(rotulo(cx + 46, 92, 'Na⁺ entra', 10, 'start', '#9a6a08', 700))
            b.append(rotulo(cx + 46, 104, '(y algo de K⁺ sale)', 9, 'start', '#555'))
            b.append(rotulo(x0 + 155, 225, 'el receptor ES el canal: respuesta en ms', 10, 'middle', '#555', 700))
        b.append(rotulo(x0 + 22, 58, 'exterior', 9.5, 'start', '#777', 700) + rotulo(x0 + 22, 190, 'citosol', 9.5, 'start', '#777', 700))
    return SVG(660, 245, ''.join(b))

# ====================================================================== F5. ciclo de la proteína G (viñetas)
def fig_ciclo_G(cuales=(1, 2, 3, 4), columna=False):
    b = []
    pasos = [
        (1, 'Reposo: α con GDP, unida a βγ'), (2, 'El ligando activa el receptor'),
        (3, 'α-GTP y βγ se separan y actúan'), (4, 'α hidroliza el GTP y vuelve'),
    ]
    pasos = [p for p in pasos if p[0] in cuales]
    for i, (n, tit) in enumerate(pasos):
        x0, y0 = (5, 5 + i * 225) if columna else (5 + (i % 2) * 330, 5 + (i // 2) * 225)
        b.append(panel(x0, y0, 320, 215, n, tit))
        ym = y0 + 82
        b.append(mem(x0 + 10, x0 + 310, ym))
        rx = x0 + 70
        b.append(rotulo(x0 + 300, y0 + 48, 'exterior', 9, 'end', '#777', 700) + rotulo(x0 + 300, ym + 26, 'citosol', 9, 'end', '#777', 700))
        # efector (enzima o canal) a la derecha
        ex = x0 + 255
        b.append(f'<rect x="{ex-14}" y="{ym-12}" width="28" height="24" rx="6" fill="url(#c_protK)" stroke="#3c2266" stroke-width=".8"/>')
        b.append(blob(ex, ym + 26, 22, 14, 'ac', '', sombra_=False) + rotulo(ex, ym + 30, 'efector', 9, 'middle', '#fff', 700))
        if n == 1:
            b.append(rec7(rx, ym))
            b.append(protG(rx + 70, ym + 9, 'GDP'))
            b.append(lig(rx + 10, y0 + 40, 6))
            b.append(rotulo(x0 + 160, y0 + 185, 'la subunidad α tiene GDP: inactiva', 9.5, 'middle', '#333'))
            b.append(rotulo(x0 + 160, y0 + 198, 'α y γ anclan el trímero a la membrana', 9.5, 'middle', '#555'))
        elif n == 2:
            b.append(rec7(rx, ym, lig_=True, activo=True))
            b.append(protG(rx + 50, ym + 9, 'GDP'))
            b.append(pill(rx + 105, ym + 75, 'GTP', '#c0392b', 8))
            b.append(flechita(rx + 92, ym + 72, rx + 64, ym + 50, '#c0392b', 1.2))
            b.append(flechita(rx + 40, ym + 50, rx + 10, ym + 72, '#7b828c', 1.2))
            b.append(pill(rx, ym + 80, 'GDP', '#7b828c', 8))
            b.append(rotulo(x0 + 160, y0 + 185, 'el receptor activo baja la afinidad de α por el GDP', 9.5, 'middle', '#333'))
            b.append(rotulo(x0 + 160, y0 + 198, 'y la sube por el GTP: suelta GDP y coge GTP', 9.5, 'middle', '#333', 700))
        elif n == 3:
            b.append(rec7(rx, ym, lig_=True, activo=True))
            b.append(alfa(ex - 2, ym + 58, 'GTP'))
            b.append(flechita(ex - 2, ym + 42, ex, ym + 42, '#c0392b', 1.2))
            b.append(f'<circle cx="{ex}" cy="{ym+28}" r="26" fill="none" stroke="#c0392b" stroke-width="1.3" stroke-dasharray="4,3"/>')
            b.append(betagam(rx + 105, ym + 30))
            b.append(llamada(rx + 120, ym + 48, rx + 95, ym + 92, 'βγ libre', 'end', '#1f6f62', 9.5))
            b.append(rotulo(x0 + 160, y0 + 185, 'α-GTP activa (o inhibe) a su efector;', 9.5, 'middle', '#333', 700))
            b.append(rotulo(x0 + 160, y0 + 198, 'βγ a veces también actúa (canal GIRK)', 9.5, 'middle', '#333'))
        else:
            b.append(rec7(rx, ym))
            b.append(protG(rx + 70, ym + 9, 'GDP'))
            b.append(esfera(rx + 120, ym + 72, 6, 'Na', txt='Pi', tsize=6.5))
            b.append(flechita(rx + 85, ym + 55, rx + 112, ym + 68, '#9a6a08', 1.2))
            b.append(rotulo(x0 + 160, y0 + 185, 'actividad GTPasa propia: GTP → GDP + Pi', 9.5, 'middle', '#333', 700))
            b.append(rotulo(x0 + 160, y0 + 198, 'α-GDP se vuelve a unir a βγ y espera otro ligando', 9.5, 'middle', '#333'))
    if columna:
        return SVG(330, 5 + 225 * len(pasos), ''.join(b))
    return SVG(660, 5 + 225 * ((len(pasos) + 1) // 2), ''.join(b))

# ====================================================================== F6. GIRK por βγ (corazón)
def fig_girk():
    b = []
    ym = 100
    b.append(f'<rect x="0" y="0" width="420" height="250" fill="#fffdf9"/>')
    b.append(mem(10, 410, ym))
    b.append(rotulo(20, 40, 'exterior', 9.5, 'start', '#777', 700) + rotulo(20, ym + 30, 'citosol (célula del nodo sinusal)', 9.5, 'start', '#777', 700))
    b.append(rec7(90, ym, lig_=True, activo=True))
    b.append(rotulo(90, 52, 'acetilcolina', 9.5, 'middle', ROJ, 700))
    b.append(rotulo(90, ym + 72, 'receptor muscarínico M2', 9.5, 'middle', '#333', 700))
    b.append(alfa(170, ym + 60, 'GTP', txt='αi'))
    # canal GIRK
    cx = 300
    b.append(f'<rect x="{cx-30}" y="{ym-12}" width="60" height="24" fill="#fffdf9"/>')
    for sg in (-1, 1):
        b.append(helice(cx + sg * 18, ym - 22, cx + sg * 18, ym + 22, 10, 'protK'))
        b.append(helice(cx + sg * 8, ym - 18, cx + sg * 10, ym + 20, 8, 'protK'))
    b.append(f'<rect x="{cx-4}" y="{ym-22}" width="8" height="44" fill="url(#agua)"/>')
    b.append(betagam(cx - 2, ym + 44))
    b.append(flechita(205, ym + 34, cx - 22, ym + 44, '#1f6f62', 1.4, '4,3'))
    for y in (ym + 10, ym - 8, ym - 36):
        b.append(ion(cx, y, 5, 'K'))
    b.append(flechita(cx + 40, ym + 30, cx + 40, ym - 55, MOR, 1.6) + rotulo(cx + 46, ym - 40, 'K⁺ sale', 10, 'start', MOR, 700))
    b.append(rotulo(cx, ym + 92, 'canal de K⁺ GIRK', 9.5, 'middle', '#333', 700))
    b.append(rotulo(cx, ym + 104, '(lo abre el dímero βγ)', 9, 'middle', '#555'))
    # gráfica de Vm
    X0, Y0 = 450, 40
    b.append(linea(X0, Y0 + 170, X0 + 190, Y0 + 170, '#222', 1.2) + linea(X0, Y0, X0, Y0 + 170, '#222', 1.2))
    vy = lambda v: Y0 + 170 * (20 - v) / 110
    b.append(linea(X0, vy(-60), X0 + 190, vy(-60), '#bbb', .7, '3,3') + rotulo(X0 - 4, vy(-60) + 4, '−60', 9, 'end'))
    b.append(rotulo(X0 - 4, vy(-80) + 4, '−80', 9, 'end') + rotulo(X0 - 4, vy(0) + 4, '0', 9, 'end'))
    tx = lambda t: X0 + 190 * t / 10
    v = lambda t: -60 if t < 3 else -60 - 18 * (1 - math.exp(-(t - 3) / 1.0))
    pts = ' L'.join(f'{f(tx(t/10))},{f(vy(v(t/10)))}' for t in range(0, 101))
    b.append(f'<path d="M{pts}" fill="none" stroke="{MOR}" stroke-width="2.4"/>')
    b.append(flechita(tx(3), Y0 + 8, tx(3), vy(-56), ROJ, 1.2) + rotulo(tx(3), Y0 + 4, 'ACh', 9.5, 'middle', ROJ, 700))
    b.append(rotulo(tx(6.5), vy(-84) + 14, 'hiperpolarización', 10, 'middle', MOR, 700))
    b.append(rotulo(X0 + 95, Y0 + 186, 'tiempo', 10, 'middle', '#222', 700))
    b.append(f'<text x="{X0-28}" y="{Y0+85}" font-size="10" text-anchor="middle" font-weight="700" transform="rotate(-90 {X0-28} {Y0+85})">V_m (mV)</text>')
    b.append(rotulo(X0 + 95, Y0 - 16, 'Voltaje de la célula', 11, 'middle', '#222', 700))
    return SVG(660, 250, ''.join(b))

# ====================================================================== F7. adenilil ciclasa, Gs/Gi, AMPc, PKA
def adenilil(cx, ym, activa=True):
    s = ''
    for sg in (-1, 1):
        for k in range(3):
            x = cx + sg * (10 + k * 7)
            s += helice(x, ym - 13, x, ym + 13, 6, 'protK')
    s += blob(cx - 13, ym + 30, 17, 13, 'ac', 'C1', 10, sombra_=False) + blob(cx + 13, ym + 30, 17, 13, 'ac', 'C2', 10)
    return s

def pka(cx, cy, libre=False):
    if not libre:
        s = blob(cx - 14, cy - 12, 15, 11, 'pka', 'R', 10) + blob(cx + 14, cy - 12, 15, 11, 'pka', 'R', 10)
        s += blob(cx - 14, cy + 12, 15, 11, 'ac', 'C', 10) + blob(cx + 14, cy + 12, 15, 11, 'ac', 'C', 10)
        return s
    s = blob(cx - 14, cy, 15, 11, 'pka', 'R', 10) + blob(cx + 14, cy, 15, 11, 'pka', 'R', 10)
    for dx in (-30, -15, 15, 30):
        s += esfera(cx + dx * .6, cy - 14, 4, 'O', borde=False)
    return s

def fig_adenilil():
    b = []
    ym = 85
    b.append(mem(10, 650, ym))
    b.append(rotulo(20, 38, 'exterior', 9.5, 'start', '#777', 700) + rotulo(20, ym + 28, 'citosol', 9.5, 'start', '#777', 700))
    b.append(rec7(80, ym, True, True) + rotulo(80, 45, 'adrenalina (β)', 9.5, 'middle', ROJ, 700) + rotulo(80, 30, 'receptor estimulador', 9, 'middle', '#555'))
    b.append(alfa(170, ym + 58, 'GTP', txt='αs'))
    b.append(rec7(560, ym, True, True, col='protCl') + rotulo(560, 45, 'p. ej. α₂, M2', 9.5, 'middle', ROJ, 700) + rotulo(560, 30, 'receptor inhibidor', 9, 'middle', '#555'))
    b.append(alfa(470, ym + 58, 'GTP', txt='αi'))
    cx = 320
    b.append(f'<rect x="{cx-34}" y="{ym-12}" width="68" height="24" fill="#f6e7b8"/>')
    b.append(adenilil(cx, ym))
    b.append(rotulo(cx, 40, 'adenilil ciclasa', 11, 'middle', '#55388f', 700))
    b.append(flechita(192, ym + 52, cx - 30, ym + 34, VER, 2) + rotulo(240, ym + 62, '+ activa', 10, 'middle', VER, 700))
    b.append(flechita(448, ym + 52, cx + 30, ym + 34, ROJ, 2) + rotulo(400, ym + 62, '− inhibe', 10, 'middle', ROJ, 700))
    b.append(pill(cx - 40, ym + 78, 'ATP', '#7b828c', 9) + flechita(cx - 22, ym + 78, cx + 22, ym + 78, '#333', 1.4) + pill(cx + 45, ym + 78, 'AMPc', '#c0392b', 9))
    b.append(rotulo(cx, ym + 96, '+ PPi', 9, 'middle', '#555'))
    # PKA
    b.append(pka(180, 270) + rotulo(180, 305, 'PKA inactiva (R₂C₂)', 9.5, 'middle', '#333', 700))
    b.append(flechita(cx + 40, ym + 90, 250, 258, '#c0392b', 1.4, '4,3'))
    b.append(rotulo(255, 230, '4 AMPc se unen a R', 9, 'middle', '#c0392b'))
    b.append(flechita(212, 270, 300, 270, '#333', 1.6))
    b.append(pka(340, 262, libre=True))
    b.append(blob(410, 256, 15, 11, 'ac', 'C', 10) + blob(440, 282, 15, 11, 'ac', 'C', 10))
    b.append(rotulo(425, 310, 'subunidades catalíticas libres', 9.5, 'middle', '#333', 700))
    b.append(blob(560, 262, 30, 18, 'hsp', 'proteína', 9, tc='#333') + fosfato(588, 248, 7))
    b.append(flechita(458, 270, 526, 262, '#333', 1.4))
    b.append(rotulo(560, 300, 'fosforila Ser/Thr', 9.5, 'middle', '#333', 700))
    b.append(rotulo(560, 312, 'el efecto depende de la célula', 9, 'middle', '#555'))
    return SVG(660, 320, ''.join(b))

# ====================================================================== F8. la molécula de PIP2 y el corte de la PLC
def fig_pip2():
    b = []
    # membrana: zona de colas a la izquierda; inositol sale al citosol (derecha = abajo)
    b.append(f'<rect x="10" y="20" width="230" height="180" fill="#f6e7b8" opacity=".55"/>')
    b.append(rotulo(125, 214, 'dentro de la membrana', 10, 'middle', '#9a7420', 700))
    b.append(rotulo(470, 214, 'cara citosólica (agua)', 10, 'middle', '#2a5596', 700))
    # dos ácidos grasos en zigzag
    for k, y0 in enumerate((80, 140)):
        pts = [(230 - i * 13, y0 + (6 if i % 2 else -6)) for i in range(16)]
        if k == 1:  # doble enlace cis (ácido araquidónico)
            pts = pts[:8] + [(pts[7][0] - 8, pts[7][1] + 12)] + [(x - 8, y + 12) for x, y in pts[9:]]
        d = 'M' + ' L'.join(f'{f(x)},{f(y)}' for x, y in pts)
        b.append(f'<path d="{d}" fill="none" stroke="#5a4a2a" stroke-width="2.4" stroke-linejoin="round"/>')
        for x, y in pts:
            b.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="2.2" fill="#333"/>')
        b.append(esfera(244, y0, 5.5, 'O') + rotulo(244, y0 - 10, 'O', 8.5, 'middle', '#8a1610', 700))
    b.append(rotulo(90, 42, 'dos ácidos grasos', 10, 'middle', '#5a4a2a', 700))
    # glicerol
    for i, y in enumerate((80, 110, 140)):
        b.append(f'<circle cx="262" cy="{y}" r="5" fill="#333"/>')
    b.append(linea(262, 80, 262, 140, '#333', 2.4) + linea(249, 80, 262, 80, '#333', 2) + linea(249, 140, 262, 140, '#333', 2))
    b.append(rotulo(262, 62, 'glicerol', 10, 'middle', '#333', 700))
    # fosfato del enlace fosfodiéster
    b.append(linea(262, 110, 300, 110, '#333', 2.2) + fosfato(312, 110, 9) + linea(321, 110, 360, 110, '#333', 2.2))
    # tijeras / corte PLC
    b.append(f'<line x1="292" y1="80" x2="292" y2="142" stroke="#c0392b" stroke-width="2" stroke-dasharray="5,3"/>')
    b.append(rotulo(292, 160, 'corta la', 10, 'middle', '#c0392b', 700) + rotulo(292, 172, 'fosfolipasa C', 10, 'middle', '#c0392b', 700))
    # anillo de inositol (hexágono en silla simplificada)
    cx, cy, R = 410, 110, 36
    pts = [(cx + R * math.cos(math.radians(a)), cy + R * 0.75 * math.sin(math.radians(a))) for a in range(180, 540, 60)]
    b.append('<polygon points="' + ' '.join(f'{f(x)},{f(y)}' for x, y in pts) + '" fill="#e8f1fb" stroke="#2a5596" stroke-width="2.4"/>')
    b.append(rotulo(cx, cy + 4, 'inositol', 10, 'middle', '#2a5596', 700))
    # posiciones: 1 (unido al fosfato), 4 y 5 con fosfato, el resto OH
    nums = ['1', '2', '3', '4', '5', '6']
    for i, (x, y) in enumerate(pts):
        b.append(rotulo(x + (cx - x) * .2, y + (cy - y) * .2 + 4, nums[i], 8.5, 'middle', '#2a5596', 700))
    for i, (x, y) in enumerate(pts):
        ux, uy = (x - cx), (y - cy)
        n = math.hypot(ux, uy)
        ex, ey = x + ux / n * 24, y + uy / n * 24
        if i == 0:
            continue
        b.append(linea(x, y, ex, ey, '#333', 1.8))
        if i in (3, 4):
            b.append(fosfato(ex + ux / n * 6, ey + uy / n * 6, 9))
        else:
            b.append(esfera(ex, ey, 5, 'O') + esfera(ex + ux / n * 7, ey + uy / n * 7, 3, 'H'))
    b.append(rotulo(cx + 92, cy - 50, 'PIP₂: fosfatidilinositol', 10, 'start', '#222', 700))
    b.append(rotulo(cx + 92, cy - 38, '4,5-bisfosfato', 10, 'start', '#222', 700))
    # productos
    b.append(rotulo(150, 245, 'DAG (diacilglicerol)', 11, 'middle', NAR, 700))
    b.append(rotulo(150, 259, 'glicerol + 2 ácidos grasos: se queda en la membrana', 9.5, 'middle', '#555'))
    b.append(rotulo(450, 245, 'IP₃ (inositol 1,4,5-trisfosfato)', 11, 'middle', AZ, 700))
    b.append(rotulo(450, 259, 'el fosfato del enlace se va con el inositol: soluble', 9.5, 'middle', '#555'))
    return SVG(660, 268, ''.join(b))

# ====================================================================== F9. vía Gq – PLC – IP3 – DAG – PKC
def fig_plc():
    b = []
    ym = 75
    b.append(mem(10, 650, ym))
    b.append(rotulo(20, 30, 'exterior', 9.5, 'start', '#777', 700) + rotulo(20, ym + 28, 'citosol', 9.5, 'start', '#777', 700))
    b.append(rec7(80, ym, True, True) + rotulo(80, 38, 'receptor (p. ej. α₁, M1, M3)', 9, 'middle', ROJ, 700))
    b.append(alfa(160, ym + 52, 'GTP', txt='αq') + rotulo(160, ym + 88, '1', 12, 'middle', '#9b7b55', 700))
    # PLC
    b.append(blob(255, ym + 25, 30, 17, 'plc', 'PLC', 11))
    b.append(flechita(180, ym + 46, 225, ym + 32, VER, 2) + rotulo(255, ym + 58, '2', 12, 'middle', '#9b7b55', 700))
    # PIP2 en la membrana y productos
    b.append(rotulo(330, ym - 18, 'PIP₂', 10.5, 'middle', '#2a5596', 700))
    b.append(f'<polygon points="322,{ym+6} 330,{ym+1} 338,{ym+6} 338,{ym+14} 330,{ym+19} 322,{ym+14}" fill="#e8f1fb" stroke="#2a5596" stroke-width="1.4"/>')
    b.append(fosfato(343, ym + 22, 4) + fosfato(325, ym + 23, 4))
    b.append(flechita(285, ym + 20, 316, ym + 12, '#333', 1.2))
    # DAG queda en la membrana
    b.append(f'<rect x="395" y="{ym-6}" width="30" height="12" rx="6" fill="url(#g_pkc)" stroke="#8a6416"/>' + rotulo(410, ym - 12, 'DAG', 10, 'middle', NAR, 700))
    b.append(flechita(345, ym + 4, 392, ym, NAR, 1.3) + rotulo(370, ym - 22, '3', 12, 'middle', '#9b7b55', 700))
    # IP3 difunde
    def ip3(x, y):
        return (f'<polygon points="{x-8},{y} {x-4},{y-6} {x+4},{y-6} {x+8},{y} {x+4},{y+6} {x-4},{y+6}" fill="#e8f1fb" stroke="#2a5596" stroke-width="1.3"/>'
                + fosfato(x - 9, y + 7, 3.5) + fosfato(x + 9, y + 7, 3.5) + fosfato(x, y - 9, 3.5))
    b.append(ip3(330, ym + 70) + ip3(300, ym + 120) + rotulo(352, ym + 74, 'IP₃', 10.5, 'start', AZ, 700))
    b.append(flechita(330, ym + 30, 330, ym + 58, AZ, 1.4) + flechita(300, ym + 132, 230, ym + 172, AZ, 1.4, '4,3'))
    # retículo endoplásmico
    b.append(f'<path d="M30,{ym+190} C120,{ym+170} 220,{ym+175} 310,{ym+195} C330,{ym+235} 260,{ym+260} 160,{ym+255} C80,{ym+252} 20,{ym+232} 30,{ym+190} Z" fill="url(#g_re)" stroke="#b07a3a" stroke-width="2"/>')
    b.append(rotulo(110, ym + 238, 'retículo endoplásmico liso', 10, 'middle', '#8a5a20', 700))
    for k in range(9):
        b.append(ion(80 + (k % 5) * 30, ym + 205 + (k // 5) * 18, 4.5, 'Ca'))
    # receptor de IP3
    rx, ry = 215, ym + 178
    b.append(f'<rect x="{rx-14}" y="{ry-10}" width="28" height="22" rx="5" fill="url(#c_protCl)" stroke="#1f5a20"/>' + f'<rect x="{rx-3}" y="{ry-10}" width="6" height="22" fill="url(#agua)"/>')
    b.append(llamada(rx + 14, ry, 270, ry - 40, ['receptor de IP₃', '(canal de Ca²⁺)'], 'start', '#1f5a20', 9.5))
    b.append(rotulo(rx - 30, ry - 18, '4', 12, 'middle', '#9b7b55', 700))
    for k, (x, y) in enumerate([(rx, ry - 22), (rx + 22, ry - 42), (rx + 52, ry - 70), (rx + 140, ry - 72)]):
        b.append(ion(x, y, 4.5, 'Ca'))
    b.append(flechita(rx + 30, ry - 46, 470, ym + 60, '#1b6f87', 1.6) + rotulo(390, ym + 112, 'Ca²⁺', 11, 'middle', '#1b6f87', 700))
    # PKC
    b.append(blob(500, ym + 40, 32, 18, 'pkc', 'PKC', 11, tc='#4a3400'))
    b.append(flechita(425, ym + 8, 470, ym + 28, NAR, 1.6))
    b.append(rotulo(500, ym + 76, '5', 12, 'middle', '#9b7b55', 700))
    b.append(blob(600, ym + 110, 30, 18, 'hsp', 'proteína', 9, tc='#333') + fosfato(628, ym + 96, 7))
    b.append(flechita(525, ym + 56, 576, ym + 96, '#333', 1.4))
    b.append(rotulo(590, ym + 146, 'fosforila Ser/Thr', 9.5, 'middle', '#333', 700))
    b.append(rotulo(590, ym + 158, 'el DAG la activa', 9, 'middle', '#555') + rotulo(590, ym + 170, 'y el Ca²⁺ ayuda (coactiva)', 9, 'middle', '#555'))
    b.append(rotulo(590, ym + 210, 'además, el Ca²⁺ activa', 9, 'middle', '#1b6f87') + rotulo(590, ym + 222, 'otras dianas (calmodulina…)', 9, 'middle', '#1b6f87'))
    return SVG(660, ym + 268, ''.join(b))

# ====================================================================== F10. tirosina quinasa y guanilil ciclasa
def fig_rtk_gc():
    b = []
    for k in range(2):
        b.append(f'<rect x="{5+k*330}" y="5" width="320" height="275" rx="9" fill="#fffdf9" stroke="none" fill-opacity="0"/>')
    b.append(rotulo(165, 26, 'Receptores con actividad tirosina quinasa', 11.5, 'middle', '#222', 700))
    b.append(rotulo(495, 26, 'Receptores con actividad guanilil ciclasa', 11.5, 'middle', '#222', 700))
    ym = 120
    b.append(mem(15, 315, ym) + mem(345, 645, ym))
    # RTK: monómeros separados -> dímero fosforilado
    def rtk(x, y, fosf, lig_=False):
        s = blob(x, y - 50, 12, 20, 'ac', '', sombra_=False)
        s += helice(x, y - 12, x, y + 12, 7, 'protK')
        s += f'<rect x="{f(x-9)}" y="{f(y+14)}" width="18" height="48" rx="8" fill="url(#c_protK2)" stroke="#4a2d1e"/>'
        if fosf:
            for dy in (22, 38, 54):
                s += fosfato(x + (12 if x % 2 else -12), y + dy, 5)
        return s
    b.append(rtk(50, ym, False) + rtk(95, ym, False))
    b.append(rotulo(72, ym + 82, 'separados', 9.5, 'middle', '#555'))
    b.append(flechita(122, ym, 162, ym, '#333', 1.6) + lig(142, ym - 62, 6) + rotulo(142, ym - 74, 'ligando', 9, 'middle', ROJ, 700))
    b.append(rtk(205, ym, True) + rtk(232, ym, True))
    b.append(lig(218, ym - 72, 7))
    b.append(blob(275, ym + 70, 20, 13, 'beta', '', sombra_=False) + rotulo(275, ym + 74, 'prot.', 8.5, 'middle', '#fff', 700))
    b.append(flechita(248, ym + 60, 260, ym + 64, '#333', 1))
    b.append(rotulo(165, ym + 108, 'se juntan (dímero) y se fosforilan', 9.5, 'middle', '#333', 700))
    b.append(rotulo(165, ym + 121, 'unos a otros en residuos de TIROSINA', 9.5, 'middle', '#333', 700))
    b.append(rotulo(165, ym + 140, 'insulina y factores de crecimiento', 9.5, 'middle', '#555'))
    b.append(rotulo(165, ym + 152, '(EGF, PDGF, FGF…)', 9.5, 'middle', '#555'))
    # GC
    x = 460
    b.append(blob(x, ym - 50, 16, 22, 'gam', '', sombra_=False) + lig(x, ym - 78, 6) + rotulo(x + 30, ym - 76, 'ligando (p. ej. péptido', 9, 'start', ROJ, 700) + rotulo(x + 30, ym - 64, 'natriurético auricular)', 9, 'start', ROJ, 700))
    b.append(helice(x, ym - 12, x, ym + 12, 7, 'protCl'))
    b.append(blob(x, ym + 38, 26, 18, 'cam', 'GC', 11))
    b.append(pill(x - 55, ym + 85, 'GTP', '#7b828c', 9) + flechita(x - 36, ym + 85, x + 22, ym + 85, '#333', 1.4) + pill(x + 45, ym + 85, 'GMPc', '#c0392b', 9))
    b.append(flechita(x + 60, ym + 96, x + 85, ym + 118, '#c0392b', 1.2))
    b.append(rotulo(x + 100, ym + 130, 'abre o cierra canales', 9.5, 'middle', '#333', 700) + rotulo(x + 100, ym + 142, '(p. ej., en la fototransducción)', 9, 'middle', '#555'))
    b.append(rotulo(x - 40, ym + 130, 'activa la PKG', 9.5, 'middle', '#333', 700))
    return SVG(660, 285, ''.join(b))

# ====================================================================== F11. cascada (amplificación)
def fig_cascada():
    filas = [('1', 'adrenalina', 'se une a 1 receptor β', '#c0392b'),
             ('×10', 'proteínas Gs activas', 'el receptor activa muchas Gs mientras esté ocupado', '#f0a24a'),
             ('×10', 'adenilil ciclasas', 'cada αs-GTP activa una ciclasa', '#8a63cc'),
             ('×1000', 'AMPc', 'cada ciclasa fabrica muchos AMPc por segundo', '#c0392b'),
             ('×500', 'PKA activas', 'hacen falta 4 AMPc por cada PKA (libera 2 C)', '#e38fb0'),
             ('×10⁴', 'proteínas fosforiladas', 'cada PKA fosforila muchas proteínas', '#2a5596'),
             ('×10⁶', 'moléculas de producto', 'p. ej. glucosa liberada del glucógeno', '#2b7a2a')]
    b = []
    for i, (n, t, d, col) in enumerate(filas):
        y = 14 + i * 40
        w = 40 + i * 52
        x = 170 - w / 2
        b.append(f'<rect x="{f(x)}" y="{y}" width="{f(w)}" height="30" rx="6" fill="{col}" opacity=".85"/>')
        b.append(f'<rect x="{f(x+3)}" y="{y+3}" width="{f(w-6)}" height="8" rx="4" fill="#fff" opacity=".35"/>')
        b.append(rotulo(170, y + 20, n, 12, 'middle', '#fff', 700))
        b.append(rotulo(360, y + 14, t, 11, 'start', '#222', 700) + rotulo(360, y + 27, d, 9.5, 'start', '#555'))
        if i:
            b.append(flechita(350, y - 18, 350, y + 2, '#999', 1))
    return SVG(660, 300, ''.join(b))

# ====================================================================== F12. receptores intracelulares (viñetas)
def fig_intracelular():
    b = []
    tit = ['Cruza la membrana', 'Se une a su receptor', 'Entra en el núcleo', 'Transcripción → proteína']
    for i in range(4):
        x0 = 5 + i * 165
        b.append(panel(x0, 5, 158, 225, i + 1, tit[i]))
        b.append(f'<path d="M{x0+8},{60} L{x0+150},{60}" stroke="#c9a23e" stroke-width="9"/>')
        b.append(f'<ellipse cx="{x0+90}" cy="185" rx="62" ry="34" fill="url(#nucleo_int)" stroke="#6a4f93" stroke-width="1.2"/>')
        cx = x0 + 79
        p1 = f'M{x0+38},190 ' + ' '.join(f'L{x0+38+j*3.5},{f(190+5*math.sin(j*0.7))}' for j in range(1, 30))
        p2 = f'M{x0+38},190 ' + ' '.join(f'L{x0+38+j*3.5},{f(190-5*math.sin(j*0.7))}' for j in range(1, 30))
        b.append(f'<path d="{p1}" fill="none" stroke="#2a5596" stroke-width="1.6"/><path d="{p2}" fill="none" stroke="#c0392b" stroke-width="1.6"/>')
        hx, hy = [(cx, 42), (cx - 20, 112), (cx, 176), (cx - 12, 176)][i]
        if i == 0:
            b.append(lig(cx, 42, 6, 'horm') + flechita(cx, 52, cx, 80, '#9a6a08', 1.2))
            b.append(blob(cx + 20, 112, 22, 13, 'rh', 'R', 10, tc='#5a4400') + blob(cx + 44, 104, 10, 9, 'hsp', '', sombra_=False))
            b.append(rotulo(cx + 44, 92, 'chaperona', 8.5, 'middle', '#777'))
        elif i == 1:
            b.append(blob(cx, 112, 22, 13, 'rh', 'R', 10, tc='#5a4400') + lig(cx - 10, 100, 6, 'horm'))
            b.append(blob(cx + 50, 90, 10, 9, 'hsp', '', sombra_=False) + rotulo(cx + 50, 78, 'se suelta', 8.5, 'middle', '#777'))
        elif i == 2:
            b.append(blob(cx, 172, 20, 11, 'rh', 'R', 9, tc='#5a4400', sombra_=False) + lig(cx - 12, 162, 5, 'horm'))
            b.append(flechita(cx, 112, cx, 150, '#6a4f93', 1.3))
            b.append(rotulo(cx, 128, '', 8))
        else:
            b.append(blob(cx - 20, 178, 18, 10, 'rh', '', sombra_=False) + lig(cx - 30, 170, 4.5, 'horm'))
            b.append(f'<path d="M{cx+5},160 q15,-30 35,-55" fill="none" stroke="#c0392b" stroke-width="2" stroke-dasharray="1,2"/>')
            b.append(rotulo(cx + 30, 150, 'ARNm', 8.5, 'start', '#c0392b', 700))
            b.append(blob(cx + 50, 95, 12, 9, 'hsp', '', sombra_=False) + blob(cx + 50, 86, 8, 6, 'hsp', '', sombra_=False))
            b.append(rotulo(cx + 50, 120, 'ribosoma', 8.5, 'middle', '#777'))
            b.append(blob(cx - 20, 100, 18, 11, 'cam', 'proteína', 7.5))
            b.append(flechita(cx + 36, 92, cx + 2, 98, '#333', 1))
    b.append(rotulo(330, 246, 'Esteroides y hormonas tiroideas: el receptor es un factor de transcripción. El efecto tarda horas (hay que fabricar la proteína).', 10, 'middle', '#333'))
    return SVG(660, 255, ''.join(b))

# ====================================================================== F13. gradiente de Ca2+ (escala log)
def fig_calcio_gradiente():
    X0, Y0, H = 80, 20, 250
    vy = lambda e: Y0 + H * (-2 - e) / 6    # de 1e-2 (arriba) a 1e-8 (abajo)
    b = [linea(X0, Y0, X0, Y0 + H, '#222', 1.3)]
    for e in range(-8, -1):
        b.append(linea(X0 - 4, vy(e), X0, vy(e), '#222') + rotulo(X0 - 8, vy(e) + 4, f'10{chr(0x207B)}{"⁰¹²³⁴⁵⁶⁷⁸⁹"[-e]}', 10, 'end'))
    b.append(f'<text x="26" y="{Y0+H/2}" font-size="10.5" text-anchor="middle" font-weight="700" transform="rotate(-90 26 {Y0+H/2})">[Ca²⁺] (M, escala logarítmica)</text>')
    # columnas
    def col(x, e, txt, sub, g):
        y = vy(e)
        return (f'<rect x="{x}" y="{f(y)}" width="70" height="{f(Y0+H-y)}" fill="url(#c_{g})" stroke="#555" stroke-width=".6"/>'
                + rotulo(x + 35, y - 18, txt, 11, 'middle', '#222', 700) + rotulo(x + 35, y - 6, sub, 9.5, 'middle', '#555'))
    b.append(col(120, -2.9, 'exterior', '1–2 mM', 'protCl'))
    b.append(col(230, -3.3, 'retículo', '≈ 0,5 mM*', 'cola'))
    b.append(col(340, -7, 'citosol en reposo', '≈ 100 nM', 'protG'))
    b.append(col(450, -6, 'citosol con señal', '≈ 1 µM (pico)', 'protNa'))
    b.append(f'<path d="M200,{f(vy(-2.9))} C230,{f(vy(-2.9))} 300,{f(vy(-6.5))} 335,{f(vy(-7))}" fill="none" stroke="#c0392b" stroke-width="1.5" stroke-dasharray="5,3" marker-end="url(#pk)"/>')
    b.append(rotulo(305, vy(-4.6), '× 10 000', 13, 'middle', '#c0392b', 700))
    b.append(rotulo(560, vy(-5.2), 'una subida de 10 veces', 9.5, 'start', '#333', 700))
    b.append(rotulo(560, vy(-5.2) + 12, 'en el citosol es una', 9.5, 'start', '#333'))
    b.append(rotulo(560, vy(-5.2) + 24, 'señal enorme, y basta', 9.5, 'start', '#333'))
    b.append(rotulo(560, vy(-5.2) + 36, 'con muy pocos iones', 9.5, 'start', '#333'))
    return SVG(660, 280, ''.join(b))

# ====================================================================== F14. sistemas reguladores del Ca2+
def fig_calcio_celula():
    b = []
    cx, cy, RX, RY = 330, 230, 300, 195
    b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{RX}" ry="{RY}" fill="#fff5ec" stroke="#c9a23e" stroke-width="10"/>')
    b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{RX}" ry="{RY}" fill="none" stroke="#8a7a2a" stroke-width="1"/>')
    # retículo
    b.append(f'<path d="M380,200 C430,170 520,175 540,215 C560,255 520,300 470,300 C430,300 400,290 380,262 C360,240 360,215 380,200 Z" fill="url(#g_re)" stroke="#b07a3a" stroke-width="2"/>')
    b.append(rotulo(460, 320, 'retículo endoplásmico', 10, 'middle', '#8a5a20', 700))
    for k in range(6):
        b.append(ion(420 + (k % 3) * 35, 230 + (k // 3) * 30, 5, 'Ca'))
    # mitocondria
    b.append(f'<ellipse cx="190" cy="300" rx="58" ry="28" fill="url(#g_mito)" stroke="#9c4a2c" stroke-width="1.6"/>')
    b.append(f'<path d="M145,300 q8,-14 16,0 t16,0 t16,0 t16,0 t16,0" fill="none" stroke="#9c4a2c" stroke-width="1.2"/>')
    b.append(rotulo(190, 345, 'mitocondria', 10, 'middle', '#9c4a2c', 700))
    b.append(ion(240, 270, 4.5, 'Ca') + flechita(250, 258, 230, 278, '#1b6f87', 1.2))
    # Ca libre en el centro
    b.append(ion(300, 205, 7, 'Ca') + rotulo(300, 230, 'Ca²⁺ libre', 10, 'middle', '#1b6f87', 700))
    # proteínas que ligan Ca
    b.append(blob(240, 150, 26, 15, 'cam', 'CaM', 10) + rotulo(240, 176, 'calmodulina', 9, 'middle', '#24774f', 700))
    b.append(blob(355, 140, 26, 15, 'tn', 'TnC', 10) + rotulo(355, 166, 'troponina C', 9, 'middle', '#6b45a8', 700))
    b.append(flechita(290, 195, 255, 165, '#1b6f87', 1.1) + flechita(305, 195, 345, 158, '#1b6f87', 1.1))
    # entradas desde fuera (izquierda)
    def canalm(x, y, ang, col, lab, sub, ancla='end'):
        s = f'<g transform="rotate({ang} {x} {y})"><rect x="{x-12}" y="{y-11}" width="24" height="22" rx="5" fill="url(#c_{col})" stroke="#333" stroke-width=".7"/><rect x="{x-3}" y="{y-11}" width="6" height="22" fill="url(#agua)"/></g>'
        dx = -24 if ancla == 'end' else 26
        s += rotulo(x + dx, y - 2, lab, 9.5, ancla, '#222', 700) + rotulo(x + dx, y + 10, sub, 8.5, ancla, '#555')
        return s
    # posiciones en la elipse
    def P(a):
        t = math.radians(a)
        return cx + RX * math.cos(t), cy + RY * math.sin(t)
    for a, col, lab, sub in [(200, 'protNa', 'canal de Ca²⁺', 'voltaje-dependiente'), (180, 'protCl', 'canal de Ca²⁺', 'operado por ligando'), (160, 'protG', 'canal SOCC', 'operado por depósitos')]:
        x, y = P(a)
        b.append(canalm(x, y, a + 90, col, lab, sub, 'start'))
        b.append(flechita(x - 30 * math.cos(math.radians(a)) + 0, y - 0, x + 30, y, '#1b6f87', 1.4) if False else flechita(x - 22, y, x + 28, y, '#1b6f87', 1.4))
    b.append(rotulo(30, 120, 'ENTRADA', 10.5, 'start', VER, 700) + rotulo(30, 133, 'desde fuera', 9, 'start', VER))
    # salidas (derecha): PMCA y NCX
    for a, lab, sub, i_ in [(-20, 'bomba Ca²⁺ ATPasa (PMCA)', '1 Ca²⁺ sale ↔ H⁺ entra · ATP', 'H'), (20, 'intercambiador Na⁺/Ca²⁺ (NCX)', '3 Na⁺ entran ↔ 1 Ca²⁺ sale', 'Na')]:
        x, y = P(a)
        b.append(f'<g transform="rotate({a+90} {f(x)} {f(y)})"><rect x="{f(x-12)}" y="{f(y-11)}" width="24" height="22" rx="5" fill="url(#c_protK)" stroke="#333" stroke-width=".7"/></g>')
        b.append(flechita(x - 30, y, x + 22, y, '#1b6f87', 1.4))
        b.append(rotulo(x + 28, y + 16, lab, 9.5, 'start', '#222', 700) + rotulo(x + 28, y + 28, sub, 8.5, 'start', '#555'))
    b.append(rotulo(660, 120, 'SALIDA', 10.5, 'start', ROJ, 700) + rotulo(660, 133, 'hacia fuera', 9, 'start', ROJ))
    # SERCA, RyR, IP3R en el retículo
    b.append(f'<rect x="372" y="208" width="18" height="16" rx="4" fill="url(#c_protK)" stroke="#333" stroke-width=".7"/>')
    b.append(flechita(340, 216, 380, 216, '#1b6f87', 1.3) + rotulo(345, 250, 'bomba SERCA', 9.5, 'end', '#222', 700) + rotulo(345, 261, '(Ca²⁺ ATPasa del retículo)', 8.5, 'end', '#555') + linea(345, 246, 372, 222, '#888', .6))
    b.append(f'<rect x="440" y="168" width="20" height="18" rx="4" fill="url(#c_protNa)" stroke="#333" stroke-width=".7"/><rect x="447" y="168" width="6" height="18" fill="url(#agua)"/>')
    b.append(flechita(450, 182, 450, 140, '#1b6f87', 1.3) + rotulo(456, 128, 'receptor de rianodina (RyR)', 9.5, 'start', '#222', 700))
    b.append(f'<rect x="510" y="185" width="20" height="18" rx="4" fill="url(#c_protCl)" stroke="#333" stroke-width=".7"/><rect x="517" y="185" width="6" height="18" fill="url(#agua)"/>')
    b.append(flechita(522, 196, 560, 168, '#1b6f87', 1.3) + rotulo(540, 206, 'receptor de IP₃', 9.5, 'start', '#222', 700))
    return SVG(840, 432, ''.join(b))

# ====================================================================== F15. CICR (viñetas + curva)
def fig_cicr():
    b = []
    tit = ['Entra Ca²⁺ por el canal tipo L', 'Ca²⁺ abre el RyR: sale más Ca²⁺', 'Mucho Ca²⁺: todo se inactiva']
    for i in range(3):
        x0 = 5 + i * 220
        b.append(panel(x0, 5, 212, 200, i + 1, tit[i]))
        ym = 60
        b.append(mem(x0 + 8, x0 + 204, ym, 2.6, 6.5))
        b.append(rotulo(x0 + 200, 44, 'exterior', 8.5, 'end', '#777', 700))
        # canal tipo L
        lx = x0 + 60
        b.append(f'<rect x="{lx-12}" y="{ym-12}" width="24" height="24" rx="5" fill="url(#c_protNa)" stroke="#6b4a05"/>')
        if i < 2:
            b.append(f'<rect x="{lx-3}" y="{ym-12}" width="6" height="24" fill="url(#agua)"/>')
        else:
            b.append(f'<rect x="{lx-12}" y="{ym+10}" width="24" height="5" fill="#c0392b"/>')
        b.append(rotulo(lx, ym + 28, 'canal tipo L', 8.5, 'middle', '#555'))
        # retículo con RyR
        b.append(f'<rect x="{x0+20}" y="150" width="172" height="40" rx="18" fill="url(#g_re)" stroke="#b07a3a" stroke-width="1.6"/>')
        for k in range(5):
            b.append(ion(x0 + 45 + k * 30, 175, 4, 'Ca'))
        rx = x0 + 130
        b.append(f'<rect x="{rx-12}" y="138" width="24" height="22" rx="5" fill="url(#c_protNa)" stroke="#6b4a05"/>')
        if i == 1:
            b.append(f'<rect x="{rx-3}" y="138" width="6" height="22" fill="url(#agua)"/>')
        if i == 2:
            b.append(f'<rect x="{rx-12}" y="133" width="24" height="5" fill="#c0392b"/>')
        b.append(rotulo(rx + 16, 136, 'RyR', 9, 'start', '#222', 700))
        n = [3, 10, 16][i]
        import random
        rnd = random.Random(i + 3)
        for k in range(n):
            b.append(ion(x0 + 30 + rnd.random() * 150, 80 + rnd.random() * 45, 3.6, 'Ca'))
        if i == 0:
            b.append(flechita(lx, ym - 20, lx, ym + 18, '#1b6f87', 1.4))
        if i == 1:
            b.append(flechita(rx, 140, rx, 100, '#1b6f87', 1.6))
        if i == 2:
            b.append(rotulo(x0 + 106, 145, '', 8))
            b.append(f'<rect x="{x0+150}" y="152" width="16" height="13" rx="3" fill="url(#c_protK)" stroke="#333" stroke-width=".6"/>')
            b.append(flechita(x0 + 175, 115, x0 + 160, 150, '#1b6f87', 1.2) + rotulo(x0 + 182, 112, 'SERCA', 8.5, 'start', '#222', 700))
    # curva del transitorio de Ca2+
    X0, Y0, W, H = 70, 225, 540, 150
    b.append(linea(X0, Y0 + H, X0 + W, Y0 + H, '#222', 1.2) + linea(X0, Y0, X0, Y0 + H, '#222', 1.2))
    tx = lambda t: X0 + W * t / 10
    vy = lambda c: Y0 + H * (1 - c)
    def ca(t):
        if t < 1: return 0.06
        if t < 1.6: return 0.06 + 0.08 * (t - 1) / 0.6
        if t < 2.6: return 0.14 + 0.8 * (1 - math.exp(-(t - 1.6) / 0.35))
        return 0.06 + (0.14 + 0.8 * (1 - math.exp(-1 / 0.35)) - 0.06) * math.exp(-(t - 2.6) / 1.2)
    pts = ' L'.join(f'{f(tx(t/20))},{f(vy(ca(t/20)))}' for t in range(0, 201))
    b.append(f'<path d="M{pts}" fill="none" stroke="#1b6f87" stroke-width="2.6"/>')
    for t, n in [(1.25, '1'), (2.0, '2'), (3.2, '3'), (6.5, '4')]:
        b.append(f'<circle cx="{f(tx(t))}" cy="{f(vy(ca(t))-16)}" r="9" fill="#9b7b55"/>' + rotulo(tx(t), vy(ca(t)) - 12, n, 10.5, 'middle', '#fff', 700))
    b.append(rotulo(tx(6.5) + 14, vy(ca(6.5)) - 26, 'bombas y proteínas que captan Ca²⁺', 9.5, 'start', '#333'))
    b.append(rotulo(tx(6.5) + 14, vy(ca(6.5)) - 14, 'lo devuelven al reposo', 9.5, 'start', '#333'))
    b.append(rotulo(X0 + W / 2, Y0 + H + 16, 'tiempo', 10, 'middle', '#222', 700))
    b.append(f'<text x="{X0-14}" y="{Y0+H/2}" font-size="10" text-anchor="middle" font-weight="700" transform="rotate(-90 {X0-14} {Y0+H/2})">[Ca²⁺] citosol</text>')
    b.append(rotulo(X0 + 4, vy(.06) - 4, 'reposo', 9, 'start', '#777'))
    return SVG(660, 395, ''.join(b))

# ====================================================================== F16. dos sitios del RyR (campana)
def fig_ryr_campana():
    X0, Y0, W, H = 70, 20, 300, 180
    lx = lambda e: X0 + W * (e + 8) / 6          # 1e-8 .. 1e-2 M
    vy = lambda p: Y0 + H * (1 - p)
    b = [linea(X0, Y0 + H, X0 + W, Y0 + H, '#222', 1.2), linea(X0, Y0, X0, Y0 + H, '#222', 1.2)]
    for e, t in [(-7, '100 nM'), (-6, '1 µM'), (-5, '10 µM'), (-4, '100 µM'), (-3, '1 mM')]:
        b.append(linea(lx(e), Y0 + H, lx(e), Y0 + H + 4, '#222') + rotulo(lx(e), Y0 + H + 16, t, 9.5, 'middle'))
    act = lambda c: c / (c + 1e-6)
    inh = lambda c: 1 / (1 + c / 2e-4)
    pts = ' L'.join(f'{f(lx(e/20))},{f(vy(act(10**(e/20))*inh(10**(e/20))))}' for e in range(-160, -39))
    b.append(f'<path d="M{pts}" fill="none" stroke="#b5650d" stroke-width="2.6"/>')
    b.append(rotulo(X0 + W / 2, Y0 + H + 34, '[Ca²⁺] junto al receptor (escala logarítmica)', 10, 'middle', '#222', 700))
    b.append(f'<text x="24" y="{Y0+H/2}" font-size="10" text-anchor="middle" font-weight="700" transform="rotate(-90 24 {Y0+H/2})">probabilidad de apertura</text>')
    b.append(rotulo(lx(-6.9), vy(.62), 'sitio de ALTA', 9.5, 'end', VER, 700) + rotulo(lx(-6.9), vy(.62) + 12, 'afinidad: abre', 9.5, 'end', VER, 700))
    b.append(rotulo(lx(-3.7) + 4, vy(.62), 'sitio de BAJA', 9.5, 'start', ROJ, 700) + rotulo(lx(-3.7) + 4, vy(.62) + 12, 'afinidad: cierra', 9.5, 'start', ROJ, 700))
    # dibujito del receptor con dos sitios
    bx, by = 520, 110
    b.append(f'<rect x="{bx-40}" y="{by-50}" width="80" height="100" rx="14" fill="url(#c_protNa)" stroke="#6b4a05"/>')
    b.append(f'<rect x="{bx-6}" y="{by-50}" width="12" height="100" fill="url(#agua)"/>')
    b.append(f'<circle cx="{bx-40}" cy="{by-20}" r="9" fill="#fff" stroke="{VER}" stroke-width="2.2"/>' + ion(bx - 40, by - 20, 5, 'Ca'))
    b.append(f'<circle cx="{bx+40}" cy="{by+20}" r="9" fill="#fff" stroke="{ROJ}" stroke-width="2.2"/>')
    b.append(rotulo(bx - 52, by - 34, 'alta afinidad', 9.5, 'end', VER, 700) + rotulo(bx - 52, by - 22, '(se llena con poco Ca²⁺)', 8.5, 'end', '#555'))
    b.append(rotulo(bx + 52, by + 14, 'baja afinidad', 9.5, 'start', ROJ, 700) + rotulo(bx + 52, by + 26, '(solo con mucho Ca²⁺)', 8.5, 'start', '#555'))
    b.append(rotulo(bx, by + 72, 'receptor de rianodina', 10, 'middle', '#222', 700))
    return SVG(660, 240, ''.join(b))

if __name__ == '__main__':
    figs = [fig_tipos, fig_hidro_lipo, fig_afinidad, fig_ionotropico, fig_ciclo_G, fig_girk, fig_adenilil, fig_pip2,
            fig_plc, fig_rtk_gc, fig_cascada, fig_intracelular, fig_calcio_gradiente, fig_calcio_celula, fig_cicr, fig_ryr_campana]
    html = '<html><body style="width:180mm;font-family:Carlito">' + ''.join(f'<h4>{g.__name__}</h4>{g()}' for g in figs) + '</body></html>'
    open('/tmp/claude-0/s/784312452997/scratchpad/t14/figs.html', 'w').write(html)
    print('ok')
