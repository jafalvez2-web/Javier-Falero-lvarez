"""Figuras nuevas del Tema 13 (sustituyen a las diapositivas). Las mete ins_t13.py."""
import sys, math, random
sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/herramientas')
sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema11')
sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema10')
from dibujos3d import *
from figs_t11 import SVG, llamada, sb, AZ, MOR, NAR, VER, ROJ, GRI
from figs_t10 import _rama, _pintar
from figs_t13 import boton, EXC, INH

def sub(x, y, t, color='#555', size=10, peso=400, anchor='middle'):
    return rotulo(x, y, t, size, anchor, color, peso)

def poli(pts, color='#222', w=1.8, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<polyline points="{" ".join(f"{f(x)},{f(y)}" for x, y in pts)}" fill="none" stroke="{color}" '
            f'stroke-width="{w}" stroke-linejoin="round"{d}/>')

def marco(x, y, w, h, tit=None):
    s = f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="5" fill="#fbf8f3" stroke="#e2d6c4"/>'
    if tit:
        s += sub(x + w / 2, y + 14, tit, '#333', 10, 700)
    return s

def piramidal(x, y, sem, esc=1.0, color='dend'):
    rnd = random.Random(sem)
    r = [(5, f'M{f(x)},{f(y)} C{f(x+3)},{f(y-40*esc)} {f(x-4)},{f(y-80*esc)} {f(x)},{f(y-110*esc)}', 4 * esc)]
    for yy, s_ in ((y - 30 * esc, 1), (y - 55 * esc, -1), (y - 80 * esc, 1)):
        r += _rama(x, yy, -90 + s_ * 55, 16 * esc, 2 * esc, 1, rnd, 22)
    for k in range(4):
        r += _rama(x, y - 110 * esc, -90 + (k - 1.5) * 30, 14 * esc, 2 * esc, 2, rnd, 24)
    for ang in (160, 120, 60, 20):
        r += _rama(x, y + 4, ang, 20 * esc, 2.8 * esc, 1, rnd, 24)
    s = _pintar(r, color)
    s += tubo(f'M{f(x)},{f(y+8)} C{f(x+3)},{f(y+40*esc)} {f(x-3)},{f(y+60*esc)} {f(x+2)},{f(y+80*esc)}', 1.8 * esc, color)
    s += soma(x, y, 8 * esc)
    return s

# ------------------------------------------------------------------ 1. la corteza de Cajal, en un bloque
def fig_cajal():
    b = []
    # bloque de corteza en perspectiva
    x0, y0, W, H, D = 40, 60, 560, 220, 60
    b.append(f'<path d="M{x0},{y0} l{D},{-D*0.5} l{W},0 l{-D},{D*0.5} Z" fill="#f3e7d6" stroke="#c9b48a"/>')
    b.append(f'<path d="M{x0+W},{y0} l{D},{-D*0.5} l0,{H} l{-D},{D*0.5} Z" fill="#e8d7bd" stroke="#c9b48a"/>')
    b.append(f'<rect x="{x0}" y="{y0}" width="{W}" height="{H}" fill="#fbf4ea" stroke="#c9b48a"/>')
    for k, (t, yy) in enumerate((('I', 72), ('II–III', 120), ('IV', 170), ('V', 215), ('VI', 262))):
        b.append(sub(x0 - 8, yy + y0 - 60, t, '#9a8460', 9, 700, 'end'))
        if k:
            b.append(linea(x0, yy + y0 - 78, x0 + W, yy + y0 - 78, '#eadcc4', .8, '4,3'))
    rnd = random.Random(2)
    for i in range(11):
        x = x0 + 30 + i * 50 + rnd.uniform(-10, 10)
        y = y0 + rnd.choice((95, 140, 185))
        b.append(piramidal(x, y, 10 + i, esc=rnd.uniform(.7, 1.0)))
    b.append(sub(x0 + W / 2, 26, 'Un trozo de corteza cerebral: miles de neuronas, cada una con su forma y sus conexiones', '#333', 10.5, 700))
    b.append(sub(x0 + W / 2, y0 + H + 22, 'Capas I a VI de la corteza; las neuronas piramidales, con su dendrita apical hacia arriba, están por todas partes', '#555', 9.5))
    return SVG(680, 312, ''.join(b))

# ------------------------------------------------------------------ 2. PPSE, PPSI y los dos juntos
def _pa_trace(X, V, t0=8, dur=40, cola=-62, sube=-55, umbral=True):
    pts = []
    for i in range(201):
        t = i * dur / 200
        if t < t0: v = -65
        elif t < t0 + 1.6: v = -65 + 10 * (t - t0) / 1.6
        else: v = None
        if v is None: break
        pts.append((X(t), V(v)))
    tc = t0 + 1.6
    pts += [(X(tc + .4), V(40)), (X(tc + 1.2), V(-70)), (X(tc + 3), V(-67))]
    for i in range(1, 30):
        t = tc + 3 + i
        pts.append((X(t), V(-65 - 2 * math.exp(-i / 6))))
    return pts

def _psp(X, V, amp, t0=8, dur=40, tau=5):
    pts = []
    for i in range(161):
        t = i * dur / 160
        x = max(0, t - t0)
        v = -65 + (amp * (math.exp(-x / tau) - math.exp(-x / 1.2)) / 0.6 if t > t0 else 0)
        pts.append((X(t), V(v)))
    return pts

def fig_ppse_ppsi():
    b = []
    # montaje 3D: interneurona inhibitoria -> motoneurona, cada una con dos electrodos
    b.append(soma(130, 90, 16))
    b.append(tubo('M146,92 C190,100 230,100 268,96', 3.2, 'dend'))
    b.append(boton(275, 96, 7, 'I', ang=180, largo=4))
    for ang in (200, 240, 140):
        a = math.radians(ang)
        b.append(tubo(f'M130,90 l{f(40*math.cos(a))},{f(40*math.sin(a))}', 3.5, 'dend'))
    b.append(soma(300, 100, 22))
    for ang in (-60, -110, 30, 140):
        a = math.radians(ang)
        b.append(tubo(f'M300,100 l{f(48*math.cos(a))},{f(48*math.sin(a))}', 4, 'dend'))
    b.append(tubo('M322,104 L420,110', 3, 'dend'))
    for (x, y, ang, t) in ((124, 84, -115, 'inyecta'), (138, 92, -65, 'registra'), (296, 92, -115, 'inyecta'), (310, 98, -65, 'registra')):
        b.append(electrodo(x, y, 60, ang, 6)[0])
        b.append(sub(x + 60 * math.cos(math.radians(ang)), y + 60 * math.sin(math.radians(ang)) - 6, t, '#555', 8.5))
    b.append(sub(120, 140, 'interneurona inhibitoria', INH, 9.5, 700) + sub(330, 160, 'motoneurona', '#8a4a3a', 9.5, 700))
    b.append(sub(560, 60, 'En la motoneurona:', '#333', 10, 700, 'middle'))
    b.append(sub(560, 76, 'reposo −65 mV · umbral −55 mV', '#555', 9.5))
    b.append(sub(560, 92, 'E de la sinapsis excitadora: 0 mV', '#555', 9.5))
    # tres gráficas
    tit = ['1. PPSE solo', '2. PPSI solo', '3. PPSE + PPSI']
    for k in range(3):
        x, y, w, h = 20 + k * 220, 180, 205, 160
        b.append(marco(x, y, w, h, tit[k]))
        V = lambda v, y=y, h=h: y + 30 + (40 - v) * (h - 44) / 115
        X = lambda t, x=x, w=w: x + 34 + t * (w - 44) / 40
        for v, lab, col in ((0, '0', '#aaa'), (-55, '−55 umbral', ROJ), (-65, '−65', '#aaa')):
            b.append(linea(x + 34, V(v), x + w - 10, V(v), col, .7, '4,3') + sub(x + 31, V(v) + 3, lab.split()[0], col, 8, 400, 'end'))
        if k == 0:
            b.append(poli(_pa_trace(X, V), '#222', 1.8))
            b.append(poli(_psp(X, V, 13)[40:], '#999', 1, '3,2'))
            b.append(sub(X(16), V(40) + 4, 'potencial de acción', ROJ, 8.5, 700, 'start'))
        elif k == 1:
            b.append(poli(_psp(X, V, -5), INH, 1.8))
            b.append(sub(X(22), V(-72) + 10, 'baja a ≈ −70: se aleja del umbral', INH, 8.5, 700))
        else:
            b.append(poli(_psp(X, V, 4), '#222', 1.8))
            b.append(sub(X(22), V(-50) - 4, 'no llega al umbral', '#222', 8.5, 700))
        b.append(f'<path d="M{f(X(8))},{f(y+h-6)} l-4,8 l8,0 Z" fill="{INH if k == 1 else EXC}"/>')
    return SVG(680, 350, ''.join(b))

# ------------------------------------------------------------------ 3. potencial de reversión (excitadora e inhibidora)
def fig_reversion(tipo='exc'):
    if tipo == 'exc':
        niveles = [55, 20, 0, -20, -65, -70, -80]
        E = 0
        etiquetas = {55: '+55 (E Na)', 0: '0 = E rev', -65: '−65 reposo', -80: '−80 (E K)'}
        tit = 'Sinapsis excitadora (canal catiónico: Na⁺ y K⁺)'
    else:
        niveles = [-40, -65, -70, -80, -100]
        E = -70
        etiquetas = {-40: '−40', -65: '−65 reposo', -70: '−70 = E Cl', -100: '−100'}
        tit = 'Sinapsis inhibidora (receptor GABA-A o de glicina: Cl⁻)'
    b = [sub(340, 18, tit, '#222', 11.5, 700)]
    b.append(sub(250, 38, 'potencial postsináptico', '#555', 9.5, 700) + sub(420, 38, 'corriente postsináptica', '#555', 9.5, 700))
    b.append(sub(590, 38, 'iones', '#555', 9.5, 700))
    dy = 36
    for i, v in enumerate(niveles):
        y = 64 + i * dy
        b.append(sub(130, y + 4, etiquetas.get(v, f'{v:+d}'.replace('-', '−')), ROJ if v == E else '#333', 9.5, 700 if v in etiquetas else 400, 'end'))
        d = v - E          # >0: por encima del potencial de reversión
        amp = -max(-1, min(1, d / 60)) * 12
        if tipo == 'inh':
            amp = -max(-1, min(1, d / 30)) * 12
        psp = [(180 + t * 1.4, y - amp * (math.exp(-t / 14) - math.exp(-t / 3)) / 0.6) for t in range(0, 100, 2)]
        cur = [(350 + t * 1.4, y - (-amp) * 0.9 * (math.exp(-t / 10) - math.exp(-t / 1.5)) / 0.75) for t in range(0, 100, 2)]
        b.append(linea(175, y, 320, y, '#ddd', .6) + linea(345, y, 490, y, '#ddd', .6))
        b.append(poli(psp, '#222', 1.6) + poli(cur, AZ, 1.6))
        if tipo == 'exc':
            na = max(0, (55 - v) / 135) * 22
            k = max(0, (v + 80) / 135) * 22
            if na > 1: b.append(flecha([(570, y - na / 2), (570, y + na / 2)], 2.6, NAR))
            if k > 1: b.append(flecha([(605, y + k / 2), (605, y - k / 2)], 2.6, MOR))
        else:
            cl = (v + 70) / 30 * 14
            if abs(cl) > 1:
                b.append(flecha([(588, y - cl / 2), (588, y + cl / 2)], 2.6, VER))
    if tipo == 'exc':
        b.append(sub(570, 64 + len(niveles) * dy, 'Na⁺ entra', NAR, 9, 700) + sub(612, 64 + len(niveles) * dy + 12, 'K⁺ sale', MOR, 9, 700))
    else:
        b.append(sub(588, 64 + len(niveles) * dy, 'Cl⁻ (abajo = entra)', VER, 9, 700))
    yf = 64 + len(niveles) * dy + 26
    b.append(sub(340, yf, 'Por debajo del potencial de reversión la sinapsis despolariza (corriente hacia dentro, hacia abajo); por encima, hiperpolariza', '#444', 9.2, 700))
    return SVG(680, yf + 8, ''.join(b))

# ------------------------------------------------------------------ 4. el reflejo rotuliano en 3D
def musculo(x1, y1, x2, y2, w, col, lab, lx, ly, anchor='start'):
    s = tubo(f'M{f(x1)},{f(y1)} Q{f((x1+x2)/2+w*0.2)},{f((y1+y2)/2)} {f(x2)},{f(y2)}', w, col)
    return s + sub(lx, ly, lab, '#7a2a1a' if col == 'musculo' else '#333', 9.5, 700, anchor)

def medula(cx, cy, r=60):
    s = sombra(cx + 6, cy + r * 0.95, r * 0.9, r * 0.15)
    s += f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*0.78}" fill="#f6ead8" stroke="#b9a678" stroke-width="1.2"/>'
    s += (f'<path d="M{cx},{cy-r*0.15} C{cx-r*0.2},{cy-r*0.7} {cx-r*0.55},{cy-r*0.7} {cx-r*0.5},{cy-r*0.25} '
          f'C{cx-r*0.35},{cy} {cx-r*0.7},{cy+r*0.45} {cx-r*0.35},{cy+r*0.55} C{cx-r*0.15},{cy+r*0.55} {cx-r*0.1},{cy+r*0.2} {cx},{cy+r*0.15} '
          f'C{cx+r*0.1},{cy+r*0.2} {cx+r*0.15},{cy+r*0.55} {cx+r*0.35},{cy+r*0.55} C{cx+r*0.7},{cy+r*0.45} {cx+r*0.35},{cy} {cx+r*0.5},{cy-r*0.25} '
          f'C{cx+r*0.55},{cy-r*0.7} {cx+r*0.2},{cy-r*0.7} {cx},{cy-r*0.15} Z" fill="#d9c3c9" stroke="#a98993" stroke-width=".8"/>')
    return s

def fig_reflejo3d():
    b = []
    CILINDROS.setdefault('musculo', ['#6e2418', '#c8574a', '#f6b3a6', '#cf6355', '#6e2418'])
    # pierna: fémur/muslo con cuádriceps arriba e isquiotibiales abajo; tibia hacia abajo
    b.append(musculo(60, 170, 300, 160, 38, 'musculo', 'Cuádriceps (extensor)', 90, 128))
    b.append(musculo(60, 215, 290, 212, 30, 'musculo', 'Isquiotibiales (flexor)', 90, 258))
    b.append(tubo('M300,175 C320,190 322,230 312,290', 22, 'dend'))
    b.append(sub(330, 290, 'pierna', '#7a4a3a', 9, 700, 'start'))
    b.append(f'<path d="M300,190 l18,-8" stroke="#555" stroke-width="2"/>')
    b.append(llamada(318, 196, 360, 250, ['golpe en el tendón', '→ se estira el cuádriceps'], color='#333', size=9.5))
    # huso
    b.append(f'<ellipse cx="180" cy="162" rx="26" ry="6" fill="#f7e6a6" stroke="#a08a3a"/>')
    b.append(llamada(180, 162, 200, 96, ['huso muscular (sensor)'], color='#806a1a', size=9.5))
    # médula
    mx, my = 560, 160
    b.append(medula(mx, my, 70))
    b.append(sub(mx, 70, 'Médula espinal (integrador)', '#333', 10.5, 700))
    # neurona sensorial Ia (entra por detrás/arriba)
    b.append(tubo(f'M180,162 C260,110 400,80 {mx-30},{my-30}', 3.2, 'mielina'))
    b.append(soma(470, 92, 9))
    # motoneurona extensor
    b.append(soma(mx + 30, my + 30, 10))
    b.append(tubo(f'M{mx+30},{my+30} C{mx-40},{my+60} 420,{my+40} 300,165', 3, 'mielina'))
    # interneurona y motoneurona flexor
    b.append(soma(mx - 10, my + 8, 7, borde=INH))
    b.append(tubo(f'M{mx-30},{my-30} L{mx+24},{my+24}', 2.2, 'dend') + tubo(f'M{mx-30},{my-30} L{mx-12},{my+4}', 2, 'dend'))
    b.append(soma(mx - 40, my + 34, 10))
    b.append(tubo(f'M{mx-10},{my+8} L{mx-34},{my+30}', 1.8, 'dend'))
    b.append(tubo(f'M{mx-40},{my+34} C{mx-90},{my+80} 420,{my+90} 290,212', 3, 'mielina'))
    b.append(esfera(mx + 22, my + 22, 4, 'pos', signo='+') + esfera(mx - 30, my + 28, 4, 'neg', signo='−'))
    # leyendas
    for k, (t, c) in enumerate((('1. El huso detecta el estiramiento y la fibra Ia manda PA a la médula', '#806a1a'),
                                ('2. Excita directamente a la motoneurona del extensor → el cuádriceps se contrae', EXC),
                                ('3. Excita a una interneurona inhibitoria → inhibe a la motoneurona del flexor', INH),
                                ('   → los isquiotibiales se relajan (inervación recíproca)', INH))):
        b.append(sub(30, 318 + k * 15, t, c, 9.5, 700, 'start'))
    return SVG(680, 380, ''.join(b))

# ------------------------------------------------------------------ 5. coactivación alfa-gamma
def fig_alfagamma3d():
    CILINDROS.setdefault('musculo', ['#6e2418', '#c8574a', '#f6b3a6', '#cf6355', '#6e2418'])
    b = []
    casos = [('A. Carga esperada', 0, 10, 'la fibra Ia descarga a ritmo normal', '#333'),
             ('B. Más carga de la esperada', 1, 22, 'el centro del huso se estira: Ia descarga MÁS → más fuerza (alfa)', EXC),
             ('C. Menos carga de la esperada', -1, 0, 'el huso queda flojo: Ia en silencio → menos excitación de la alfa', INH)]
    for i, (tit, est, nsp, txt, col) in enumerate(casos):
        y = 30 + i * 112
        b.append(sub(20, y, tit, '#222', 11, 700, 'start'))
        L = 300 + est * 30
        b.append(tubo(f'M40,{y+45} L{40+L},{y+45}', 34, 'musculo'))
        # huso dentro (dibujado delante, semitransparente)
        hx = 40 + L * 0.3
        hw = L * 0.4
        ctr = 8 + est * 8
        b.append(f'<path d="M{f(hx)},{y+45} Q{f(hx+hw*0.25)},{y+38} {f(hx+hw/2-ctr)},{y+40} L{f(hx+hw/2+ctr)},{y+40} Q{f(hx+hw*0.75)},{y+38} {f(hx+hw)},{y+45} '
                 f'Q{f(hx+hw*0.75)},{y+52} {f(hx+hw/2+ctr)},{y+50} L{f(hx+hw/2-ctr)},{y+50} Q{f(hx+hw*0.25)},{y+52} {f(hx)},{y+45} Z" fill="#f7e6a6" stroke="#a08a3a"/>')
        for k in range(4 if est >= 0 else 2):
            xx = hx + hw / 2 - ctr + k * (2 * ctr) / 3 if est >= 0 else hx + hw / 2 - ctr + k * 2 * ctr
            b.append(f'<path d="M{f(xx)},{y+41} q2,4 0,8" fill="none" stroke="#806a1a" stroke-width="1.2"/>')
        # peso
        b.append(f'<line x1="{40+L}" y1="{y+45}" x2="{40+L+30}" y2="{y+45}" stroke="#555" stroke-width="2"/>')
        pw = 14 + (est + 1) * 9
        b.append(f'<rect x="{40+L+30}" y="{y+45-pw/2}" width="{pw}" height="{pw}" rx="2" fill="url(#c_metal)" stroke="#555"/>')
        # fibra Ia y su registro
        b.append(tubo(f'M{f(hx+hw/2)},{y+40} C{f(hx+hw/2)},{y+15} 430,{y+12} 470,{y+12}', 2, 'mielina'))
        b.append(sub(480, y + 16, 'Ia:', '#555', 9.5, 700, 'start'))
        b.append(linea(500, y + 16, 660, y + 16, '#999', .8))
        for k in range(nsp):
            xx = 504 + k * 150 / max(nsp, 1)
            b.append(linea(xx, y + 16, xx, y + 2, '#222', 1.2))
        if nsp == 0:
            b.append(sub(580, y + 12, 'silencio', INH, 9, 700))
        b.append(sub(380, y + 90, txt, col, 9.5, 700))
    b.append(sub(340, 368, 'La orden de la corteza va a la vez a la motoneurona alfa (fibras de fuerza) y a la gamma (extremos del huso)', '#444', 9.5, 700))
    return SVG(680, 378, ''.join(b))

# ------------------------------------------------------------------ 6. una neurona cubierta de terminales
def fig_cubierta():
    b = []
    rnd = random.Random(7)
    cx, cy = 300, 160
    ramas = []
    for ang in (-150, -110, -70, -30, 30, 150, 200):
        ramas += _rama(cx, cy, ang, 60, 8, 2, rnd, 24, dens=2, decae=.65)
    b.append(_pintar(ramas))
    b.append(tubo(f'M{cx+30},{cy+10} L{cx+130},{cy+60}', 4, 'dend'))
    b.append(cilindro_h(cx + 128, cy + 60, 160, 7, 'mielina'))
    b.append(soma(cx, cy, 40))
    pts = []
    for k in range(80):
        a = rnd.uniform(0, 2 * math.pi); rr = rnd.uniform(0, 1) ** .5 * 40
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a), 'E' if rnd.random() < .7 else 'I'))
    for p, d, w in ramas:
        nums = [float(v) for v in d.replace('M', ' ').replace('Q', ' ').replace(',', ' ').split()]
        for t in (.5, 1):
            x = nums[0] + (nums[4] - nums[0]) * t; y = nums[1] + (nums[5] - nums[1]) * t
            pts.append((x, y, 'E' if rnd.random() < .8 else 'I'))
    for x, y, t in pts:
        b.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="4.2" fill="url(#s_{"Na" if t == "E" else "Cl"})" stroke="{EXC if t == "E" else INH}" stroke-width=".6"/>')
    b.append(llamada(cx + 140, cy + 60, 470, 260, ['segmento inicial y axón con mielina'], color='#7a5a2a', size=9.5))
    b.append(sub(560, 60, 'Cada bolita es un terminal', '#333', 10, 700) + sub(560, 76, 'de otra neurona:', '#333', 10, 700))
    b.append(sub(560, 94, 'naranjas = excitadores', NAR, 9.5, 700) + sub(560, 110, 'verdes = inhibidores', VER, 9.5, 700))
    b.append(sub(560, 134, 'En la realidad son miles', '#555', 9.5))
    return SVG(680, 290, ''.join(b))

# ------------------------------------------------------------------ 7. importancia de la localización (inhibitorias A y B)
def fig_localizacion_inh():
    b = []
    x = 260
    b.append(tubo(f'M{x},235 C{x+4},180 {x-4},110 {x},30', 6, 'dend'))
    for yy, s_ in ((200, 1), (160, -1), (110, 1), (70, -1)):
        b.append(tubo(f'M{x},{yy} l{s_*40},-30', 3, 'dend'))
    b.append(tubo(f'M{x},262 L{x},330', 3, 'dend'))
    b.append(soma(x, 248, 18))
    b.append(boton(x + 8, 70, 7, 'I', ang=-10, largo=40) + sub(x + 70, 60, 'Célula A: axodendrítica', INH, 9.5, 700, 'start'))
    b.append(boton(x + 18, 252, 7, 'I', ang=0, largo=40) + sub(x + 70, 256, 'Célula B: axosomática', INH, 9.5, 700, 'start'))
    b.append(electrodo(x - 6, 80, 70, -150, 6)[0] + sub(x - 76, 40, 'V2 (dendrita)', '#333', 9.5, 700))
    b.append(electrodo(x - 14, 244, 70, -160, 6)[0] + sub(x - 86, 214, 'V1 (soma)', '#333', 9.5, 700))
    b.append(sub(x + 10, 340, 'zona gatillo', ROJ, 9, 700, 'start'))
    def mini(x0, y0, amp, tit):
        s = marco(x0, y0, 110, 54) + sub(x0 + 55, y0 + 12, tit, '#555', 8.5, 700)
        s += poli([(x0 + 8 + t, y0 + 26 + amp * (math.exp(-t / 22) - math.exp(-t / 4)) / 0.7) for t in range(0, 96, 3)], INH, 1.6)
        return s
    b.append(sub(560, 20, 'Activa la A', '#333', 10, 700) + mini(445, 30, 14, 'V2') + mini(565, 30, 2.5, 'V1'))
    b.append(sub(560, 150, 'Activa la B', '#333', 10, 700) + mini(445, 160, 3, 'V2') + mini(565, 160, 14, 'V1'))
    b.append(sub(560, 245, 'Cada PPSI es grande donde nace', '#444', 9.5, 700) + sub(560, 260, 'y llega pequeño lejos (λ):', '#444', 9.5, 700))
    b.append(sub(560, 275, 'la B, junto al soma y la zona', '#444', 9.5, 700) + sub(560, 290, 'gatillo, inhibe mucho más', '#444', 9.5, 700))
    return SVG(680, 350, ''.join(b))

# ------------------------------------------------------------------ 8. plasticidad: NMDA y AMPA
def receptor(cx, ym, col, abierto, mg=False, lig=False):
    c = CILINDROS[col]
    s = ''
    for sg in (-1, 1):
        x = cx + sg * 9
        s += (f'<path d="M{f(x-8)},{f(ym-34)} Q{f(x)},{f(ym-42)} {f(x+8)},{f(ym-34)} L{f(x+7)},{f(ym+12)} Q{f(x)},{f(ym+17)} {f(x-7)},{f(ym+12)} Z" '
              f'fill="url(#c_{col})" stroke="{c[0]}" stroke-width=".8"/>')
    s += f'<rect x="{f(cx-(3 if abierto else .8))}" y="{f(ym-32)}" width="{6 if abierto else 1.6}" height="44" fill="url(#agua)"/>'
    if lig:
        for sg in (-1, 1):
            s += esfera(cx + sg * 15, ym - 30, 3.6, 'O')
    if mg:
        s += esfera(cx, ym - 4, 5.5, 'gris', txt='Mg', tsize=5)
    return s

def fig_nmda3d():
    b = []
    pasos = [('1. Reposo', 'membrana polarizada; el Mg²⁺ tapa el NMDA', False, False, False, False),
             ('2. Llega glutamato', 'se abre el AMPA: entra Na⁺ y despolariza', True, True, False, False),
             ('3. Despolarización', 'sale el Mg²⁺: el NMDA deja entrar Ca²⁺', True, False, True, False),
             ('4. Sinapsis potenciada', 'el Ca²⁺ hace insertar más receptores AMPA', True, False, True, True)]
    W = 166
    for i, (tit, txt, glu, ampa_na, ca, extra) in enumerate(pasos):
        x0 = 6 + i * (W + 4)
        b.append(sub(x0 + W / 2, 16, tit, '#222', 10.5, 700))
        # terminal presináptico
        b.append(f'<path d="M{x0+30},28 L{x0+30},70 Q{x0+W/2},96 {x0+W-30},70 L{x0+W-30},28 Z" fill="url(#soma)" stroke="#8a4a3a"/>')
        for k in range(3):
            b.append(vesicula(x0 + 55 + k * 26, 58, 7))
        if glu:
            for k in range(7):
                b.append(esfera(x0 + 45 + k * 12, 100 + (k % 2) * 6, 3, 'O'))
        e = Escena(x0 + 6, 160, k=.5, kz=.4)
        xa, xn = 50, 105
        e.membrana(W - 20, 20, h=22, r=4.2, huecos=[(xa, 4, 20), (xn, 4, 20)] + ([(20, 4, 16)] if extra else []), semilla=60 + i)
        pa, pn = e.P(xa, 4, 0), e.P(xn, 4, 0)
        e.add(xa, -30, 0, receptor(pa[0], pa[1], 'protK', glu, lig=glu))
        e.add(xn, -30, 0, receptor(pn[0], pn[1], 'protG', glu and ca, mg=not ca, lig=glu))
        if extra:
            px = e.P(20, 4, 0)
            e.add(20, -30, 0, receptor(px[0], px[1], 'protK', True, lig=True))
        b.append(e.svg())
        if ampa_na or ca:
            b.append(ion(pa[0], pa[1] + 26, 4.2, 'Na'))
        if ca:
            b.append(ion(pn[0], pn[1] + 26, 4.6, 'Ca'))
        if i == 2:
            b.append(esfera(pn[0] + 4, pn[1] + 40, 5.5, 'gris', txt='Mg', tsize=5))
        b.append(sub(pa[0], 222, 'AMPA', AZ, 9, 700) + sub(pn[0], 222, 'NMDA', VER, 9, 700))
        words = txt.split(': ') if ': ' in txt else txt.split('; ')
        for k, t in enumerate(words):
            b.append(sub(x0 + W / 2, 244 + k * 13, t, '#444', 9))
        if i < 3:
            b.append(flecha([(x0 + W - 4, 150), (x0 + W + 8, 150)], 2.4, '#777'))
    return SVG(690, 276, ''.join(b))

# ------------------------------------------------------------------ 9. diversidad de corrientes
def fig_corrientes():
    b = []
    def caja(x, y, nombre, forma, hacia='in', color=NAR):
        s = sub(x, y + 4, nombre, color, 10, 700, 'start')
        pts = []
        for i in range(81):
            t = i / 80
            if forma == 'Nat': v = (math.exp(-t / .05) - math.exp(-t / .006)) * 1.1
            elif forma == 'Nap': v = .5 * (1 - math.exp(-t / .03))
            elif forma == 'L': v = .7 * (1 - math.exp(-t / .03)) * math.exp(-t / 1.6)
            elif forma == 'T': v = .8 * (math.exp(-t / .12) - math.exp(-t / .02))
            elif forma == 'N': v = .7 * (math.exp(-t / .35) - math.exp(-t / .025))
            elif forma == 'h': v = .7 * (1 - math.exp(-t / .3))
            elif forma == 'K': v = .8 * (1 - math.exp(-t / .1)) ** 2
            elif forma == 'C': v = .7 * (1 - math.exp(-t / .2)) * (.6 + .4 * math.exp(-t / .5))
            elif forma == 'A': v = .8 * (math.exp(-t / .2) - math.exp(-t / .02))
            elif forma == 'M': v = .6 * (1 - math.exp(-t / .5))
            sg = 1 if hacia == 'in' else -1
            pts.append((x + 46 + t * 150, y + sg * v * 18))
        s += linea(x + 46, y, x + 200, y, '#ccc', .6)
        s += poli(pts, color, 1.7)
        return s
    b.append(sub(170, 18, 'Hacia dentro (despolarizan)', NAR, 11, 700) + sub(510, 18, 'Hacia fuera (de K⁺: frenan)', MOR, 11, 700))
    izq = [('INat', 'Nat'), ('INap', 'Nap'), ('IL', 'L'), ('IT', 'T'), ('IN', 'N'), ('Ih', 'h')]
    der = [('IK', 'K'), ('IC', 'C'), ('IA', 'A'), ('IM', 'M')]
    for k, (n, fo) in enumerate(izq):
        b.append(caja(40, 50 + k * 40, n, fo, 'in', NAR if fo != 'h' else ROJ))
    for k, (n, fo) in enumerate(der):
        b.append(caja(380, 50 + k * 40, n, fo, 'out', MOR))
    b.append(sub(170, 296, 'pulso de −100 a −10 mV (Ih: al revés, de −10 a −100)', '#555', 9))
    b.append(sub(510, 230, 'IC necesita que antes entre Ca²⁺', '#555', 9))
    return SVG(680, 306, ''.join(b))

# ------------------------------------------------------------------ 10. patrones de disparo
def tren(x0, y0, w, h, tiempos, t_on, t_off, tmax, base=-65, meseta=None, col='#222'):
    """Registro de voltaje con potenciales de acción en 'tiempos'. Devuelve svg (incluye el escalón del estímulo)."""
    V = lambda v: y0 + h - (v + 80) * h / 125
    X = lambda t: x0 + t * w / tmax
    pts = [(X(0), V(base))]
    dep = base + 6
    ts = sorted(tiempos)
    t = 0
    for tt in ts:
        b_ = meseta(tt) if meseta else dep
        pts += [(X(tt), V(b_)), (X(tt + tmax * .002), V(40)), (X(tt + tmax * .005), V(b_ - 12)), (X(tt + tmax * .012), V(b_ - 4))]
    pts += [(X(t_off), V(meseta(t_off) if meseta else dep)), (X(t_off + tmax * .02), V(base)), (X(tmax), V(base))]
    if not ts:
        pts = [(X(0), V(base)), (X(t_on), V(base)), (X(t_on + 2), V(dep)), (X(t_off), V(dep)), (X(t_off + 2), V(base)), (X(tmax), V(base))]
    else:
        pts.insert(1, (X(t_on), V(base)))
    s = poli(pts, col, 1.1)
    s += poli([(X(0), y0 + h + 10), (X(t_on), y0 + h + 10), (X(t_on), y0 + h + 4), (X(t_off), y0 + h + 4), (X(t_off), y0 + h + 10), (X(tmax), y0 + h + 10)], AZ, 1.2)
    return s

def fig_patrones():
    b = []
    paneles = [
        ('A. Piramidal de corteza', 'disparo regular', [20 + k * 14 for k in range(12)], 15, 185, 200, -65),
        ('B. Otra célula de corteza', 'ráfaga (burst) al principio', [18, 21, 24, 28], 15, 185, 200, -65),
        ('C. Purkinje del cerebelo', 'muy rápido, se corta y vuelve', [16 + k * 3 for k in range(14)] + [110 + k * 3 for k in range(14)], 15, 185, 200, -60),
        ('D. Tálamo, desde −75 mV', 'ráfaga (burst mode)', [22, 25, 28, 32, 37], 15, 185, 200, -75),
        ('E. Tálamo, desde −65 mV', 'sueltos y regulares (transfer mode)', [25 + k * 22 for k in range(8)], 15, 185, 200, -65),
        ('F. Habénula medial', 'regular, ≈ 1 por segundo (escala de s)', [20 + k * 30 for k in range(6)], 0, 200, 200, -60)]
    for i, (tit, txt, ts, on, off, tm, base) in enumerate(paneles):
        x, y = 10 + (i % 3) * 225, 12 + (i // 3) * 150
        b.append(marco(x, y, 215, 140, tit))
        mes = None
        if 'ráfaga' in txt:
            mes = lambda t, ts=ts, base=base: base + (25 if t < ts[-1] + 6 else 6)
        b.append(tren(x + 10, y + 26, 195, 80, ts, on, off, tm, base, mes))
        b.append(sub(x + 107, y + 134, txt, '#444', 9, 700))
    return SVG(690, 314, ''.join(b))

def fig_tonico_fasico():
    b = []
    paneles = [('Tónico sin adaptación', [10 + k * 6 for k in range(30)], 'frecuencia constante mientras dura el estímulo'),
               ('Tónico con adaptación', [10 + k * 6 + k * k * .35 for k in range(16)], 'sigue disparando, pero cada vez más espaciado'),
               ('Fásico (ráfagas)', [12, 14.5, 17, 20] + [70, 72.5, 75, 78] + [130, 132.5, 135, 138], 'ráfaga, silencio, ráfaga… aunque el estímulo siga')]
    for i, (tit, ts, txt) in enumerate(paneles):
        x, y = 10, 10 + i * 96
        b.append(marco(x, y, 660, 88))
        b.append(sub(x + 10, y + 18, tit, '#222', 10.5, 700, 'start') + sub(x + 10, y + 34, txt, '#555', 9, 400, 'start'))
        mes = (lambda t: -45 if (t % 60) < 12 else -59) if i == 2 else None
        b.append(tren(x + 220, y + 6, 430, 64, [t for t in ts if t < 190], 8, 192, 200, -65, mes))
    return SVG(680, 300, ''.join(b))
