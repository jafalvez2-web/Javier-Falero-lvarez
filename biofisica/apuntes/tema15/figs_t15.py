"""Figuras del Tema 15 (introducción a la sinapsis). Las usa gen_tema15.py."""
import sys, math, random
B = '/home/user/Javier-Falero-lvarez/biofisica'
for p in ('herramientas', 'apuntes/tema10', 'apuntes/tema11', 'apuntes/tema13', 'apuntes/tema14'):
    sys.path.insert(0, f'{B}/{p}')
from dibujos3d import *
from figs_t11 import sb, llamada, bicapa_recta, canalito, AZ, MOR, NAR, VER, ROJ, GRI
import figs_t14
from figs_t14 import blob, pill, mem, lig, rec7, protG, alfa, betagam, flechita, celula, canal_lig, panel, COL
from figs_t13 import boton, neurona, EXC, INH
from figs_t13b import sub, poli, marco, receptor

CILINDROS.setdefault('cx', ['#7a3d12', '#d9864a', '#ffe2c8', '#e09358', '#7a3d12'])     # conexina
CILINDROS.setdefault('cx2', ['#245a52', '#4fb3a2', '#d6f5ef', '#5cbcab', '#245a52'])    # conexina de la otra célula
NUEVOS = {'hep': ('#fffaf2', '#f3d3b4', '#b98a5e'), 'glia': ('#f4fbff', '#c6e2f2', '#6f9ab4'),
          'enz': ('#f4fff0', '#9fd88a', '#3f7d2c'), 'amp': ('#fff3f3', '#f08c8c', '#9c2a2a'),
          'term': ('#fff6ef', '#f2c3ab', '#a5574a'), 'post': ('#f3fbf8', '#bfe3d6', '#4f8f7c')}
COL.update(NUEVOS)
_EXTRA2 = ''.join(figs_t14._r('g_' + k, *v) for k, v in NUEVOS.items())

def SVG(w, h, body, maxw=None):
    return figs_t14.SVG(w, h, body, maxw).replace('</defs>', _EXTRA2 + '</defs>', 1)


def caja_txt(x, y, lineas, size=9.5, color='#444', anchor='middle', primera_negrita=False):
    s = ''
    for i, t in enumerate(lineas):
        s += rotulo(x, y + i * (size + 3.5), t, size, anchor, color, 700 if (primera_negrita and i == 0) else 400)
    return s


def cil_v(x, y1, y2, w, col, op=1):
    """Cilindro vertical con volumen (una conexina vista de lado)."""
    c = CILINDROS[col]
    return (f'<rect x="{f(x-w/2)}" y="{f(y1)}" width="{f(w)}" height="{f(y2-y1)}" rx="{f(w*0.45)}" fill="url(#c_{col})" '
            f'stroke="{c[0]}" stroke-width=".7" opacity="{op}"/>')


# ====================================================================== 1. reticularismo frente a doctrina de la neurona
def fig_reticular():
    b = []
    for k, tit in enumerate(['Teoría reticular: CONTINUIDAD', 'Doctrina de la neurona (Cajal): CONTIGÜIDAD']):
        x0 = 10 + k * 340
        b.append(sub(x0 + 160, 18, tit, '#222', 11, 700))
        cs = [(x0 + 60, 110), (x0 + 170, 70), (x0 + 270, 140), (x0 + 150, 200)]
        if k == 0:
            # una sola red: los tubos van de soma a soma sin interrupción
            for (a, b_) in [(0, 1), (1, 2), (0, 3), (3, 2), (1, 3)]:
                (x1, y1), (x2, y2) = cs[a], cs[b_]
                mx, my = (x1 + x2) / 2 + 12, (y1 + y2) / 2 - 14
                b.append(tubo(f'M{x1},{y1} Q{f(mx)},{f(my)} {x2},{y2}', 6.5, 'dend'))
            for (x, y) in cs:
                b.append(soma(x, y, 17))
            b.append(caja_txt(x0 + 160, 250, ['todas las neuronas formarían una única red,',
                                                 'unida como un cable: el citoplasma pasaría', 'de una célula a otra']))
        else:
            for i, (a, b_) in enumerate([(0, 1), (1, 2), (0, 3), (3, 2)]):
                (x1, y1), (x2, y2) = cs[a], cs[b_]
                L = math.hypot(x2 - x1, y2 - y1)
                ux, uy = (x2 - x1) / L, (y2 - y1) / L
                ex, ey = x2 - ux * 30, y2 - uy * 30          # el axón se para antes de llegar
                mx, my = (x1 + ex) / 2 + 10, (y1 + ey) / 2 - 12
                b.append(tubo(f'M{x1},{y1} Q{f(mx)},{f(my)} {f(ex)},{f(ey)}', 5.5, 'dend'))
                b.append(f'<circle cx="{f(ex)}" cy="{f(ey)}" r="7" fill="url(#s_Na)" stroke="#9a6a08" stroke-width=".8"/>')
            for (x, y) in cs:
                b.append(soma(x, y, 17))
            # lupa sobre un contacto
            (x2, y2) = cs[1]
            gx, gy = x2 - 22, y2 + 14
            b.append(f'<circle cx="{f(gx)}" cy="{f(gy)}" r="15" fill="none" stroke="#555" stroke-width="1.2"/>')
            b.append(linea(gx + 11, gy + 11, x0 + 286, 210, '#555', 1))
            zx, zy = x0 + 286, 222
            b.append(f'<circle cx="{zx}" cy="{zy}" r="34" fill="#fffaf2" stroke="#555" stroke-width="1.4"/>')
            b.append(f'<path d="M{zx-30},{zy-18} Q{zx-6},{zy-14} {zx-6},{zy} Q{zx-6},{zy+14} {zx-30},{zy+18} Z" fill="url(#s_Na)" stroke="#9a6a08"/>')
            b.append(f'<path d="M{zx+30},{zy-26} Q{zx+4},{zy-20} {zx+4},{zy} Q{zx+4},{zy+20} {zx+30},{zy+26} Z" fill="url(#soma)" stroke="#8a4a3a"/>')
            b.append(sub(zx - 1, zy + 46, 'hay un hueco', '#9c2a1c', 9, 700))
            b.append(caja_txt(x0 + 120, 250, ['cada neurona es una célula independiente;',
                                                 'se acercan mucho (contigüidad) pero',
                                                 'sus citoplasmas no se continúan']))
    return SVG(690, 300, ''.join(b))


# ====================================================================== 2. la sinapsis eléctrica (unión gap) en 3D
def conexon_lado(x, y1, y2, col, w=34, abierto=True):
    """Un conexón visto de lado: 3 conexinas visibles y el poro de agua en el centro."""
    s = cil_v(x - w * 0.36, y1, y2, w * 0.34, col, .9) + cil_v(x + w * 0.36, y1, y2, w * 0.34, col, .9)
    if abierto:
        s += f'<rect x="{f(x-w*0.12)}" y="{f(y1)}" width="{f(w*0.24)}" height="{f(y2-y1)}" fill="url(#agua)"/>'
    s += cil_v(x, y1 + 1, y2 - 1, w * 0.3 if not abierto else w * 0.0001, col)
    return s


def fig_gap3d():
    b = []
    y1, y2 = 120, 196          # centro de la membrana de la célula 1 y de la célula 2
    X1, X2 = 30, 560
    b.append(f'<rect x="{X1}" y="20" width="{X2-X1}" height="{y1-12-20}" fill="#fdf1ea"/>')
    b.append(f'<rect x="{X1}" y="{y2+12}" width="{X2-X1}" height="80" fill="#eef7f4"/>')
    b.append(mem(X1, X2, y1, 3.2, 9, 'cab2'))
    b.append(mem(X1, X2, y2, 3.2, 9, 'cab'))
    b.append(rotulo(X2 - 8, 40, 'CITOPLASMA DE LA CÉLULA 1', 10, 'end', '#8a4a3a', 700))
    b.append(rotulo(X1 + 8, y2 + 70, 'CITOPLASMA DE LA CÉLULA 2', 10, 'start', '#245a52', 700))
    xs = [150, 260, 370, 480]
    for x in xs:
        b.append(f'<rect x="{x-22}" y="{y1-14}" width="44" height="{y2-y1+28}" fill="#fff"/>')
        b.append(conexon_lado(x, y1 - 16, (y1 + y2) / 2 + 1, 'cx'))
        b.append(conexon_lado(x, (y1 + y2) / 2 - 1, y2 + 16, 'cx2'))
    # moléculas que pasan
    pasa = [(150, 'K'), (260, 'Na'), (370, 'Ca')]
    for x, t in pasa:
        b.append(ion(x, (y1 + y2) / 2, 5, t))
    b.append(pill(480, (y1 + y2) / 2 - 4, 'AMPc', '#9c2a2a', 7))
    b.append(flecha([(150, 70), (150, 100)], 3, '#1b6f87'))
    b.append(flecha([(260, 250), (260, 222)], 3, '#1b6f87'))
    b.append(flecha([(370, 74), (370, 102)], 3, '#1b6f87'))
    b.append(flecha([(480, 70), (480, 100)], 3, '#9c2a2a'))
    b.append(pill(480, 60, 'ATP · AMPc · IP₃ · GMPc', '#9c2a2a', 7.5))
    b.append(caja_txt(310, 66, ['iones (señal eléctrica)', 'y también moléculas pequeñas'], 9, '#1b6f87'))
    # proteína que no cabe
    b.append(blob(70, 70, 22, 16, 'ac', 'proteína', 8))
    b.append(flechita(70, 88, 92, 104, '#9c2a2a', 1.3) + rotulo(100, 108, '✗', 14, 'middle', '#9c2a2a', 700))
    b.append(caja_txt(70, 40, ['no pasa'], 9, '#9c2a2a', 'middle', True))
    # cotas
    b.append(llamada(530, (y1 + y2) / 2, 575, (y1 + y2) / 2 - 2, ['hendidura ≈ 2 nm', '(menos que el grosor', 'de una membrana)'], 'start', '#333', 9))
    b.append(llamada(500, y1 - 4, 575, y1 - 36, ['conexón de la célula 1', '(6 conexinas)'], 'start', '#7a3d12', 9))
    b.append(llamada(500, y2 + 4, 575, y2 + 30, ['conexón de la célula 2'], 'start', '#245a52', 9))
    b.append(sub(310, 296, 'Pasa todo lo que pese menos de unos 1500 daltons; las proteínas no caben por el poro.', '#333', 10, 700))
    return SVG(700, 306, ''.join(b))


# ====================================================================== 3. conexón: abierto/cerrado y la conexina
def anillo(cx, cy, R, r, ang, col):
    s = ''
    for i in range(6):
        a = math.radians(ang + i * 60)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        s += (f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(r)}" ry="{f(r*0.62)}" transform="rotate({f(ang + i*60 + 90)} {f(x)} {f(y)})" '
              f'fill="url(#s_{"Na" if col == "a" else "cab2"})" stroke="#7a3d12" stroke-width=".9"/>')
    return s


def fig_conexon():
    b = []
    # A: visto desde arriba, abierto y cerrado
    b.append(panel(5, 0, 330, 220, 1, 'El conexón, visto desde arriba'))
    for k, (cx, tit, ang, R) in enumerate([(90, 'abierto', 0, 24), (250, 'cerrado', 24, 17)]):
        cy = 115
        b.append(f'<circle cx="{cx}" cy="{cy}" r="46" fill="#f6e7b8" stroke="#d9c28a"/>')
        if k == 0:
            b.append(f'<circle cx="{cx}" cy="{cy}" r="10" fill="url(#agua)" stroke="#6aa6c8"/>')
        b.append(anillo(cx, cy, R, 15, ang, 'a'))
        b.append(sub(cx, 180, tit, '#222', 10.5, 700))
        b.append(sub(cx, 194, 'poro de agua en el centro' if k == 0 else 'giran y tapan el poro', '#555', 9))
    b.append(flecha([(148, 115), (192, 115)], 3, '#9c2a1c'))
    b.append(sub(170, 104, 'giro', '#9c2a1c', 9, 700))
    b.append(sub(170, 214, 'como el diafragma de una cámara de fotos antigua', '#555', 9))
    # B: la conexina, de lado
    b.append(panel(345, 0, 340, 220, 2, 'Una conexina: 4 segmentos transmembrana'))
    ym = 110
    b.append(mem(360, 670, ym, 3, 10))
    xs = [430, 480, 540, 590]
    for x in xs:
        b.append(helice(x, ym - 28, x, ym + 28, 12, 'cx'))
    b.append(f'<path d="M430,{ym-28} C430,{ym-62} 480,{ym-62} 480,{ym-28}" fill="none" stroke="#b5650d" stroke-width="3"/>')
    b.append(f'<path d="M540,{ym-28} C540,{ym-62} 590,{ym-62} 590,{ym-28}" fill="none" stroke="#b5650d" stroke-width="3"/>')
    b.append(f'<path d="M480,{ym+28} C480,{ym+54} 540,{ym+54} 540,{ym+28}" fill="none" stroke="#b5650d" stroke-width="3"/>')
    b.append(f'<path d="M430,{ym+28} C428,{ym+52} 410,{ym+66} 392,{ym+70}" fill="none" stroke="#b5650d" stroke-width="3"/>')
    b.append(f'<path d="M590,{ym+28} C592,{ym+52} 612,{ym+64} 640,{ym+74}" fill="none" stroke="#b5650d" stroke-width="3"/>')
    b.append(sub(384, ym + 84, 'N', '#7a3d12', 11, 700) + sub(648, ym + 88, 'C', '#7a3d12', 11, 700))
    for (x, y) in [(612, ym + 63), (628, ym + 70)]:
        b.append(f'<circle cx="{x}" cy="{y}" r="6" fill="url(#s_Na)" stroke="#9a6a08"/>' + rotulo(x, y + 3, 'P', 7, 'middle', '#5a3a00', 700))
    b.append(sub(515, 38, 'fuera (hacia la otra célula)', '#555', 9))
    b.append(sub(470, ym + 100, 'los dos extremos, N y C, están en el citosol;', '#444', 9))
    b.append(sub(470, ym + 112, 'en el C hay sitios de fosforilación (P)', '#444', 9))
    return SVG(690, 230, ''.join(b))


# ====================================================================== 4. registro en dos células acopladas
def fig_acople():
    b = []
    # dos células unidas por la sinapsis eléctrica
    c1, c2, cy = (140, 110), (330, 110), 110
    b.append(sombra(140, 170, 95, 10) + sombra(330, 170, 95, 10))
    b.append(f'<ellipse cx="140" cy="{cy}" rx="95" ry="55" fill="url(#soma)" stroke="#8a4a3a"/>')
    b.append(f'<ellipse cx="330" cy="{cy}" rx="95" ry="55" fill="url(#soma2)" stroke="#8a7a3a"/>')
    b.append(f'<rect x="228" y="{cy-16}" width="14" height="32" fill="#fff" />')
    for k in range(4):
        y = cy - 13 + k * 8.5
        b.append(f'<rect x="226" y="{y}" width="18" height="5.5" rx="2.5" fill="url(#c_cx)" stroke="#7a3d12" stroke-width=".5"/>')
    b.append(llamada(235, cy - 18, 235, 30, ['sinapsis eléctrica'], 'middle', '#7a3d12', 9.5))
    # fugas en la célula 1
    for a in (200, 240, 300, 135, 100):
        t = math.radians(a)
        x, y = 140 + 95 * math.cos(t), cy + 55 * math.sin(t)
        b.append(flecha([(x, y), (x + 22 * math.cos(t), y + 22 * math.sin(t))], 2, '#c0392b'))
    b.append(sub(55, 186, 'corriente que se pierde', '#c0392b', 9, 700) + sub(55, 198, 'por los canales de fuga', '#c0392b', 9))
    # electrodos
    e1 = electrodo(110, 92, 80, -110, 7)[0]
    e2 = electrodo(160, 92, 80, -70, 7)[0]
    e3 = electrodo(350, 92, 80, -70, 7)[0]
    b.append(e1 + e2 + e3)
    b.append(sub(80, 14, 'inyecta I', '#1d4a8c', 9.5, 700) + sub(200, 14, 'registra V₁', '#222', 9.5, 700) + sub(390, 14, 'registra V₂', '#222', 9.5, 700))
    # trazas
    def traza(x0, y0, amp, tit, col, tau=5, retraso=0, pulso=False):
        s = marco(x0, y0, 140, 70) + sub(x0 + 70, y0 + 13, tit, '#333', 9.5, 700)
        base = y0 + 58
        pts = []
        for i in range(0, 125):
            t = i
            if pulso:
                v = amp if 20 <= t < 85 else 0
            else:
                tt = t - 20 - retraso
                if tt < 0:
                    v = 0
                elif t < 85:
                    v = amp * (1 - math.exp(-tt / tau))
                else:
                    v = amp * (1 - math.exp(-(65 - retraso) / tau)) * math.exp(-(t - 85) / tau)
            pts.append((x0 + 8 + i, base - v))
        return s + poli(pts, col, 1.8)
    b.append(traza(470, 10, 30, 'pulso de corriente (I)', '#1d4a8c', pulso=True))
    b.append(traza(470, 92, 36, 'V₁ (célula 1)', '#8a4a3a'))
    b.append(traza(470, 174, 13, 'V₂ (célula 2): más pequeño', '#8a7a3a', tau=9, retraso=2))
    b.append(sub(240, 232, 'Lo que llega a la célula 2 es menor: parte de la corriente se escapa por las fugas', '#333', 9.5, 700))
    b.append(sub(240, 246, 'de la célula 1 y el poro del conexón, tan estrecho, tiene mucha resistencia (λ pequeña).', '#333', 9.5))
    return SVG(620, 256, ''.join(b))


# ====================================================================== 5. regulación por fosforilación: fotorreceptores de pez
def fotorreceptor(x, y, h=120):
    s = sombra(x + 3, y + h + 10, 16, 4)
    s += f'<rect x="{x-12}" y="{y}" width="24" height="{h*0.55}" rx="10" fill="url(#c_protK)" stroke="#3c2266" stroke-width=".7"/>'
    for k in range(7):
        yy = y + 6 + k * h * 0.07
        s += f'<line x1="{x-10}" y1="{f(yy)}" x2="{x+10}" y2="{f(yy)}" stroke="#d9c8f6" stroke-width="1.2"/>'
    s += f'<rect x="{x-14}" y="{f(y+h*0.55)}" width="28" height="{f(h*0.45)}" rx="12" fill="url(#c_dend)" stroke="#8a4a3a" stroke-width=".7"/>'
    return s


def fig_peces():
    b = []
    for k, (tit, fosfo, txt) in enumerate([
            ('De noche', True, ['PKA activa: la conexina 36 fosforilada', 'fotorreceptores ACOPLADOS: ven con poca luz,', 'aunque con menos definición']),
            ('De día', False, ['PKA poco activa: conexina 36 sin fosfato', 'fotorreceptores casi SEPARADOS', '(unas 10 veces menos acoplamiento)'])]):
        x0 = 10 + k * 345
        b.append(sub(x0 + 160, 16, tit, '#222', 12, 700))
        xs = [x0 + 60 + i * 70 for i in range(4)]
        for i, x in enumerate(xs):
            b.append(fotorreceptor(x, 30))
            if i < 3:
                xm = x + 35
                w = 10 if fosfo else 3
                b.append(f'<rect x="{f(x+14)}" y="130" width="42" height="{w}" rx="{w/2}" fill="url(#c_cx)" stroke="#7a3d12" stroke-width=".5"/>')
                if fosfo:
                    b.append(f'<circle cx="{xm}" cy="124" r="5" fill="url(#s_Na)" stroke="#9a6a08"/>' + rotulo(xm, 126.5, 'P', 6, 'middle', '#5a3a00', 700))
        if fosfo:
            b.append(flecha([(xs[0], 160), (xs[3], 160)], 2.6, '#1b6f87'))
            b.append(sub((xs[0] + xs[3]) / 2, 176, 'la señal se reparte entre los vecinos', '#1b6f87', 9, 700))
        # cascada
        cyy = 200
        pos = [x0 + 40, x0 + 125, x0 + 212, x0 + 280]
        for j, (t, col) in enumerate([('Gs', '#6f98c4'), ('adenilil ciclasa', '#8a63cc'), ('AMPc', '#9c2a2a'), ('PKA', '#94365c')]):
            b.append(pill(pos[j], cyy, t, col if fosfo else '#aab0b8', 8))
        for (a, z) in [(x0 + 54, x0 + 82), (x0 + 168, x0 + 190), (x0 + 234, x0 + 262)]:
            b.append(flechita(a, cyy, z, cyy, '#666' if fosfo else '#bbb', 1.2))
        b.append(caja_txt(x0 + 160, 228, txt, 9.2, '#444', 'middle', True))
    return SVG(690, 268, ''.join(b))


# ====================================================================== 6. acoplamiento metabólico en el hígado
def hepatocito(cx, cy, r, n_amp, rnd):
    pts = ' '.join(f'{f(cx + r*math.cos(math.radians(30 + 60*i)))},{f(cy + r*0.8*math.sin(math.radians(30 + 60*i)))}' for i in range(6))
    s = sombra(cx + 4, cy + r * 0.85, r * 0.9, 6)
    s += f'<polygon points="{pts}" fill="url(#g_hep)" stroke="#b98a5e" stroke-width="1.2"/>'
    s += f'<circle cx="{f(cx-r*0.2)}" cy="{f(cy-r*0.15)}" r="{f(r*0.22)}" fill="url(#s_nucleo)" stroke="#6a4f93" stroke-width=".7"/>'
    for _ in range(n_amp):
        s += f'<circle cx="{f(cx + rnd.uniform(-r*0.55, r*0.6))}" cy="{f(cy + rnd.uniform(-r*0.45, r*0.5))}" r="2.6" fill="#c0392b"/>'
    return s


def fig_higado():
    b = []
    rnd = random.Random(5)
    R = 58
    xs = [90, 210, 330, 450]
    for i, x in enumerate(xs):
        b.append(hepatocito(x, 140, R, [26, 14, 7, 2][i], rnd))
        if i < 3:
            for k in range(3):
                b.append(f'<rect x="{x+R*0.88}" y="{124+k*11}" width="{210-90-2*R*0.88+4}" height="6" rx="3" fill="url(#c_cx)" stroke="#7a3d12" stroke-width=".5"/>')
            b.append(flecha([(x + 40, 140), (x + 82, 140)], 2.6, '#c0392b'))
        b.append(sub(x, 212, ['inervado', 'sin inervar', 'sin inervar', 'sin inervar'][i], '#555', 9, 700))
        b.append(sub(x, 226, 'glucogenólisis' if i < 3 else '(casi nada)', '#2b7a2a', 9))
        if i < 3:
            b.append(flechita(x, 232, x, 252, '#2b7a2a', 1.3) + rotulo(x, 264, 'glucosa a la sangre', 8.5, 'middle', '#2b7a2a', 700))
    # terminal simpático sobre el primero
    b.append(tubo('M20,20 C40,40 50,60 62,78', 5, 'dend'))
    b.append(f'<circle cx="64" cy="82" r="9" fill="url(#s_Na)" stroke="#9a6a08"/>')
    b.append(sub(24, 14, 'nervio simpático', '#8a4a3a', 9.5, 700, 'start'))
    b.append(sub(130, 72, 'adrenalina → proteína Gs → AMPc', '#9c2a2a', 9.5, 700, 'start'))
    b.append(sub(330, 30, 'El AMPc (puntos rojos) pasa por las sinapsis eléctricas a los vecinos', '#333', 10, 700))
    b.append(sub(330, 44, 'que no tienen nervio, y ellos también sueltan glucosa a la sangre', '#333', 10))
    return SVG(560, 272, ''.join(b))


# ====================================================================== 7. la sinapsis química y los pasos del retraso
def terminal(cx, top, w, h, g='term'):
    """Terminal presináptico con forma de botón (abierto por arriba hacia el axón)."""
    return (f'<path d="M{f(cx-w*0.18)},{f(top)} C{f(cx-w*0.2)},{f(top+h*0.35)} {f(cx-w*0.55)},{f(top+h*0.4)} {f(cx-w*0.55)},{f(top+h*0.8)} '
            f'Q{f(cx-w*0.55)},{f(top+h)} {f(cx)},{f(top+h)} Q{f(cx+w*0.55)},{f(top+h)} {f(cx+w*0.55)},{f(top+h*0.8)} '
            f'C{f(cx+w*0.55)},{f(top+h*0.4)} {f(cx+w*0.2)},{f(top+h*0.35)} {f(cx+w*0.18)},{f(top)} Z" fill="url(#g_{g})" stroke="#a5574a" stroke-width="1.1"/>')


def canal_ca(x, y, abierto=True):
    return canalito(x, y, 14, 22, 'protG', abierto)


def fig_quimica3d():
    b = []
    cx, top, w, h = 230, 34, 340, 180
    yb = top + h                       # membrana presináptica (abajo del botón)
    b.append(terminal(cx, top, w, h))
    b.append(sub(cx, top + 64, 'ELEMENTO PRESINÁPTICO', '#a5574a', 10, 700))
    rnd = random.Random(11)
    for _ in range(16):
        b.append(vesicula(cx + rnd.uniform(-130, 130), rnd.uniform(top + 84, yb - 40), 10))
    for x in (cx - 60, cx + 10, cx + 70):
        b.append(vesicula(x, yb - 14, 10))
    # mitocondria
    b.append(f'<ellipse cx="{cx-95}" cy="{top+95}" rx="28" ry="13" fill="url(#g_mito)" stroke="#9c4a2c"/>')
    # canales de Ca en la zona activa
    for x in (cx - 35, cx + 45):
        b.append(canal_ca(x, yb - 2))
        b.append(ion(x, yb - 22, 4, 'Ca'))
        b.append(flechita(x, yb + 22, x, yb - 14, '#1b6f87', 1.1))
    # vesícula fusionada
    b.append(f'<path d="M{cx-20},{yb+3} Q{cx-20},{yb-24} {cx},{yb-24} Q{cx+20},{yb-24} {cx+20},{yb+3}" fill="#fdf6e8" stroke="#3f67a8" stroke-width="1.1"/>')
    for i in range(10):
        b.append(f'<circle cx="{f(cx-26+i*6)}" cy="{f(yb+12+(i%3)*7)}" r="2.6" fill="#e2483c"/>')
    # postsináptica
    yp = yb + 78
    b.append(f'<path d="M30,{yp} L430,{yp} L430,{yp+70} L30,{yp+70} Z" fill="url(#g_post)" stroke="#4f8f7c"/>')
    b.append(mem(30, 430, yp, 3, 8))
    for x in (cx - 50, cx + 30, cx + 90):
        b.append(f'<rect x="{x-17}" y="{yp-11}" width="34" height="22" fill="#fff"/>')
        b.append(receptor(x, yp + 4, 'protCl', x == cx + 30, lig=(x == cx + 30)))
    b.append(sub(cx, yp + 50, 'ELEMENTO POSTSINÁPTICO (con los receptores)', '#4f8f7c', 10, 700))
    b.append(llamada(cx + 150, yb + 36, 470, yb + 28, ['hendidura sináptica: 30–50 nm'], 'start', '#333', 9.5))
    b.append(llamada(cx + 120, top + 120, 470, top + 100, ['vesículas sinápticas', 'llenas de neurotransmisor'], 'start', '#3f67a8', 9.5))
    b.append(llamada(cx + 52, yb - 6, 470, top + 150, ['canales de Ca²⁺', 'voltaje-dependientes'], 'start', '#2b4b6b', 9.5))
    # pasos
    pasos = ['1. llega el potencial de acción al terminal', '2. se abren los canales de Ca²⁺ voltaje-dependientes',
             '3. entra Ca²⁺', '4. la vesícula se fusiona con la membrana', '5. el neurotransmisor difunde por la hendidura',
             '6. se une al receptor y el canal se abre']
    for i, t in enumerate(pasos):
        b.append(rotulo(460, 276 + i * 14, t, 9.5, 'start', '#333', 700 if i == 0 else 400))
    b.append(rotulo(460, 366, 'Todo junto: ≈ 0,5 ms (retraso sináptico)', 10, 'start', '#9c2a1c', 700))
    b.append(flecha([(cx, 4), (cx, 44)], 4, '#c0392b'))
    b.append(sub(cx + 12, 16, 'potencial de acción', '#c0392b', 9, 700, 'start'))
    return SVG(700, 376, ''.join(b))


# ====================================================================== 8. localización de las sinapsis
def fig_localizacion():
    b = []
    sv, sit = neurona(330, 160, 1.25)
    b.append(sv)
    x, y = sit['medio']
    b.append(boton(x + 10, y - 12, 8, 'E', ang=-120, largo=50) + llamada(x + 4, y - 22, 180, 40, ['axodendrítica', 'axón → dendrita: muy frecuente'], 'end', EXC, 10))
    x, y = sit['soma']
    b.append(boton(x + 6, y - 10, 8, 'E', ang=-60, largo=50) + llamada(x + 14, y - 20, 470, 30, ['axosomática', 'axón → soma: muy frecuente'], 'start', EXC, 10))
    x, y = sit['cono']
    b.append(boton(x + 34, y - 9, 8, 'E', ang=-80, largo=50) + llamada(x + 40, y - 16, 540, 100, ['axoaxónica', 'axón → axón: menos frecuente'], 'start', NAR, 10))
    x, y = sit['abajo']
    b.append(tubo(f'M{x+150},{y+70} C{x+110},{y+60} {x+60},{y+40} {x+8},{y+4}', 7, 'dend'))
    b.append(f'<circle cx="{x+8}" cy="{y+4}" r="7" fill="url(#s_cab2)" stroke="#a24f66"/>')
    b.append(sub(x + 160, y + 92, 'dendrita de otra neurona', '#8a4a3a', 9))
    b.append(llamada(x + 6, y + 10, 150, 260, ['dendrodendrítica', 'dendrita → dendrita: rara'], 'end', MOR, 10))
    b.append(sub(560, 280, '(también hay dendrosomáticas, también raras)', '#555', 9))
    return SVG(690, 296, ''.join(b))


# ====================================================================== 9. síntesis y almacenamiento
def fig_sintesis():
    b = []
    # soma con núcleo, RER y Golgi
    b.append(sombra(120, 250, 100, 10))
    b.append(f'<ellipse cx="120" cy="150" rx="105" ry="95" fill="url(#g_term)" stroke="#a5574a"/>')
    b.append(f'<circle cx="85" cy="150" r="34" fill="url(#s_nucleo)" stroke="#6a4f93"/>')
    b.append(sub(85, 154, 'núcleo', '#fff', 9, 700))
    for k in range(4):
        b.append(f'<path d="M{128+k*3},{92+k*9} q20,-8 40,0 t40,0" fill="none" stroke="#b5650d" stroke-width="3" stroke-linecap="round"/>')
    b.append(sub(170, 84, 'retículo rugoso', '#b5650d', 9, 700))
    for k in range(4):
        b.append(f'<path d="M{140},{165+k*8} q22,-10 44,0" fill="none" stroke="#8a63cc" stroke-width="3.2" stroke-linecap="round"/>')
    b.append(sub(165, 210, 'aparato de Golgi', '#5b3a99', 9, 700))
    # axón con microtúbulo y vesículas grandes viajando
    b.append(f'<rect x="215" y="135" width="300" height="30" fill="url(#v_dend)" stroke="#8a4a3a" stroke-width=".8"/>')
    b.append(linea(215, 150, 515, 150, '#6b4a3a', 1.2, '6,3'))
    for x in (250, 320, 390, 460):
        b.append(f'<circle cx="{x}" cy="150" r="8" fill="url(#s_cab)" stroke="#3f67a8"/><circle cx="{x}" cy="150" r="4.5" fill="#6b3a6b"/>')
    b.append(flecha([(240, 122), (500, 122)], 3, '#5b3a99'))
    b.append(sub(370, 112, 'transporte axónico de las vesículas grandes', '#5b3a99', 9.5, 700))
    # terminal
    b.append(f'<path d="M515,135 C540,120 560,80 600,80 C660,80 680,140 680,170 C680,220 640,250 600,250 C560,250 540,190 515,165 Z" fill="url(#g_term)" stroke="#a5574a"/>')
    for (x, y) in [(590, 120), (620, 115), (650, 140), (600, 150), (630, 175), (655, 195), (600, 205)]:
        b.append(vesicula(x, y, 8))
    b.append(f'<circle cx="565" cy="185" r="8" fill="url(#s_cab)" stroke="#3f67a8"/><circle cx="565" cy="185" r="4.5" fill="#6b3a6b"/>')
    b.append(blob(560, 125, 13, 9, 'enz', 'enz', 7))
    b.append(flechita(574, 128, 586, 122, '#2b7a2a', 1.1))
    b.append(esfera(545, 100, 4, 'Na') + flechita(549, 103, 554, 116, '#9a6a08', 1))
    b.append(sub(600, 272, 'TERMINAL', '#a5574a', 9.5, 700))
    # leyendas
    b.append(caja_txt(120, 280, ['NEUROPÉPTIDOS: se fabrican en el', 'retículo rugoso del soma, pasan por el Golgi', 'y viajan en vesículas grandes hasta el terminal'], 9.3, '#5b3a99', 'middle', True))
    b.append(caja_txt(560, 290, ['AMINOÁCIDOS Y AMINAS: las enzimas', 'los fabrican en el propio terminal a partir', 'de un precursor y se meten en vesículas pequeñas'], 9.3, '#2b7a2a', 'middle', True))
    return SVG(700, 330, ''.join(b))


# ====================================================================== 10. liberación: reserva, anclaje, fusión
def fig_liberacion():
    b = []
    pasos = [('1. Reserva', 'unidas al citoesqueleto,', 'lejos de la membrana'),
             ('2. Anclada', 'pegada a la zona activa,', 'junto a los canales de Ca²⁺'),
             ('3. Entra Ca²⁺', 'llega el potencial de acción', 'y se abren los canales'),
             ('4. Fusión', 'la vesícula se abre a la', 'hendidura: exocitosis')]
    W = 168
    for i, (t, a, c) in enumerate(pasos):
        x0 = 6 + i * (W + 4)
        cx = x0 + W / 2
        b.append(sub(cx, 14, t, '#222', 11, 700))
        b.append(f'<path d="M{x0+10},24 L{x0+W-10},24 L{x0+W-10},150 L{x0+10},150 Z" fill="url(#g_term)" stroke="#e8c5b2"/>')
        b.append(mem(x0 + 10, x0 + W - 10, 156, 2.6, 7))
        for x in (cx - 50, cx + 50):
            b.append(f'<rect x="{x-8}" y="146" width="16" height="20" fill="#fff"/>' + canal_ca(x, 156, i >= 2))
            if i >= 2:
                b.append(ion(x, 140, 3.8, 'Ca') + ion(x - 10, 130, 3.4, 'Ca'))
                b.append(flechita(x, 186, x, 168, '#1b6f87', 1.2))
        # citoesqueleto
        b.append(f'<path d="M{x0+20},50 C{x0+60},62 {x0+100},40 {x0+W-20},56" fill="none" stroke="#b49a7a" stroke-width="2"/>')
        if i == 0:
            b.append(vesicula(cx - 10, 64, 13) + vesicula(cx + 30, 60, 13))
        elif i in (1, 2):
            b.append(vesicula(cx, 137, 13))
            b.append(linea(cx - 6, 150, cx - 6, 146, '#444', 1.5) + linea(cx + 6, 150, cx + 6, 146, '#444', 1.5))
        else:
            b.append(f'<path d="M{cx-18},{150} Q{cx-18},{124} {cx},{124} Q{cx+18},{124} {cx+18},{150}" fill="#fdf6e8" stroke="#3f67a8" stroke-width="1.1"/>')
            for k in range(9):
                b.append(f'<circle cx="{f(cx-22+k*5.5)}" cy="{f(172+(k%3)*6)}" r="2.4" fill="#e2483c"/>')
        if i == 2:
            b.append(flecha([(x0 + 18, 36), (x0 + 18, 100)], 3, '#c0392b') + sub(x0 + 26, 40, 'PA', '#c0392b', 9, 700, 'start'))
        b.append(sub(cx, 206, a, '#444', 9) + sub(cx, 219, c, '#444', 9))
        if i < 3:
            b.append(flecha([(x0 + W - 6, 90), (x0 + W + 8, 90)], 2.4, '#777'))
    return SVG(696, 228, ''.join(b))


# ====================================================================== 11. eliminación del neurotransmisor
def fig_eliminacion():
    b = []
    cx = 260
    b.append(terminal(cx, 0, 300, 160))
    for x in (cx - 70, cx - 20, cx + 40, cx + 80):
        b.append(vesicula(x, 110, 11))
    yb = 160
    yp = yb + 70
    b.append(f'<path d="M80,{yp} L440,{yp} L440,{yp+60} L80,{yp+60} Z" fill="url(#g_post)" stroke="#4f8f7c"/>')
    b.append(mem(80, 440, yp, 3, 8))
    for x in (cx - 40, cx + 40):
        b.append(f'<rect x="{x-17}" y="{yp-11}" width="34" height="22" fill="#fff"/>' + receptor(x, yp + 4, 'protCl', False))
    rnd = random.Random(4)
    for _ in range(14):
        b.append(f'<circle cx="{f(cx + rnd.uniform(-90, 90))}" cy="{f(yb + rnd.uniform(10, 26))}" r="2.8" fill="#e2483c"/>')
    # 1 recaptación por un transportador en el terminal
    b.append(f'<rect x="{cx+108}" y="{yb-18}" width="18" height="26" rx="5" fill="url(#c_protK)" stroke="#3c2266" transform="rotate(-25 {cx+117} {yb-5})"/>')
    b.append(flecha([(cx + 118, yb + 6), (cx + 108, yb - 30)], 2.4, '#5b3a99'))
    b.append(pill(cx + 150, yb - 40, '1', '#5b3a99', 9) + sub(cx + 164, yb - 36, 'RECAPTACIÓN: un transportador lo', '#5b3a99', 9.5, 700, 'start') + sub(cx + 164, yb - 23, 'devuelve al terminal (o a la glía)', '#5b3a99', 9.5, 400, 'start'))
    # 2 difusión hacia fuera
    b.append(flecha([(cx - 110, yb + 22), (cx - 175, yb + 22)], 2.4, '#1b6f87'))
    b.append(pill(cx - 195, yb + 6, '2', '#1b6f87', 9) + sub(cx - 195, yb + 44, 'DIFUSIÓN: se aleja', '#1b6f87', 9.5, 700) + sub(cx - 195, yb + 57, 'de la hendidura', '#1b6f87', 9.5))
    # 3 degradación enzimática
    b.append(blob(cx + 10, yb + 30, 16, 10, 'enz', 'enzima', 7))
    b.append(f'<path d="M{cx+30},{yb+30} l6,-4 M{cx+30},{yb+30} l7,3" stroke="#e2483c" stroke-width="2"/>')
    b.append(pill(cx + 150, yb + 32, '3', '#2b7a2a', 9) + sub(cx + 164, yb + 36, 'DEGRADACIÓN: una enzima lo rompe', '#2b7a2a', 9.5, 700, 'start') + sub(cx + 164, yb + 49, '(p. ej., la acetilcolinesterasa)', '#2b7a2a', 9.5, 400, 'start'))
    return SVG(690, 296, ''.join(b))


# ====================================================================== 12. cómo cambia la permeabilidad el receptor postsináptico
def fig_receptores_post():
    b = []
    tits = [('A', 'Ionotrópico', ['el receptor ES el canal:', 'se une el neurotransmisor', 'y se abre (milisegundos)']),
            ('B', 'Metabotrópico directo', ['la proteína G (su βγ)', 'abre el canal ella misma', '(p. ej., canal de K⁺ GIRK)']),
            ('C', 'Metabotrópico con 2.º mensajero', ['la proteína G activa una enzima;', 'el 2.º mensajero (AMPc → PKA)', 'fosforila el canal (más lento)'])]
    W = 228
    for i, (L, t, txt) in enumerate(tits):
        x0 = 4 + i * (W + 2)
        b.append(f'<circle cx="{x0+14}" cy="14" r="10" fill="#9b7b55"/>' + rotulo(x0 + 14, 18, L, 11, 'middle', '#fff', 700))
        b.append(rotulo(x0 + 30, 18, t, 11, 'start', '#222', 700))
        ym = 110
        b.append(mem(x0 + 6, x0 + W - 6, ym, 2.8, 7.5))
        if i == 0:
            cx = x0 + W / 2
            b.append(f'<rect x="{cx-30}" y="{ym-10}" width="60" height="20" fill="#fff"/>' + canal_lig(cx, ym, True, 2))
            b.append(ion(cx, ym - 30, 4.5, 'Na') + flecha([(cx, ym - 20), (cx, ym + 34)], 2.4, '#9a6a08'))
        else:
            rx, kx = x0 + 50, x0 + W - 46
            b.append(f'<rect x="{rx-32}" y="{ym-10}" width="64" height="20" fill="#fff"/>' + rec7(rx, ym, lig_=True, activo=True, esc=0.8))
            b.append(f'<rect x="{kx-12}" y="{ym-10}" width="24" height="20" fill="#fff"/>' + canalito(kx, ym, 20, 34, 'protK', True))
            if i == 1:
                b.append(betagam(rx + 62, ym + 30, 0.8) + alfa(rx + 14, ym + 46, 'GTP', 0.75))
                b.append(flechita(rx + 76, ym + 26, kx - 12, ym + 14, '#1f6f62', 1.4))
            else:
                b.append(alfa(rx + 10, ym + 40, 'GTP', 0.75))
                b.append(blob(rx + 70, ym + 22, 18, 11, 'ac', 'AC', 8))
                b.append(flechita(rx + 26, ym + 36, rx + 54, ym + 26, '#555', 1.2))
                b.append(pill(rx + 72, ym + 52, 'AMPc', '#9c2a2a', 7))
                b.append(blob(kx - 6, ym + 62, 16, 10, 'pka', 'PKA', 7.5))
                b.append(flechita(rx + 90, ym + 56, kx - 22, ym + 60, '#555', 1.2))
                b.append(flechita(kx - 4, ym + 52, kx, ym + 22, '#94365c', 1.2))
                b.append(f'<circle cx="{kx+12}" cy="{ym+20}" r="5" fill="url(#s_Na)" stroke="#9a6a08"/>' + rotulo(kx + 12, ym + 22.5, 'P', 6, 'middle', '#5a3a00', 700))
            b.append(ion(kx, ym + 36, 4.2, 'K') + flecha([(kx, ym + 26), (kx, ym - 30)], 2.2, '#5b3a99'))
        for k, tt in enumerate(txt):
            b.append(sub(x0 + W / 2, 196 + k * 13, tt, '#444', 9.2, 700 if k == 0 else 400))
    return SVG(696, 236, ''.join(b))


# ====================================================================== 13. bases iónicas del PPSE: flujos de Na+ y K+ frente al voltaje
def fig_flujos():
    b = []
    X0, Y0, W, H = 70, 20, 520, 250
    vx = lambda v: X0 + (v + 100) * W / 170      # de -100 a +70 mV
    iy = lambda i: Y0 + H / 2 - i * 1.6
    b.append(linea(X0, iy(0), X0 + W, iy(0), '#222', 1.1) + linea(vx(0), Y0, vx(0), Y0 + H, '#222', 1.1))
    for v in (-100, -75, -60, -50, 0, 55):
        b.append(linea(vx(v), iy(0) - 3, vx(v), iy(0) + 3, '#222', 1) + rotulo(vx(v), iy(0) + 16, f'{v}'.replace('-', '−'), 9, 'middle', '#333'))
    b.append(rotulo(X0 + W, iy(0) - 8, 'Vm (mV)', 10, 'end', '#222', 700))
    b.append(rotulo(vx(0) + 6, Y0 + 10, 'salida (corriente hacia fuera)', 9.5, 'start', '#555', 700))
    b.append(rotulo(vx(0) + 6, Y0 + H - 4, 'entrada (corriente hacia dentro)', 9.5, 'start', '#555', 700))
    EK, ENa, gk, gna = -75, 55, 0.55, 0.45
    pk = [(vx(v), iy(gk * (v - EK))) for v in (-100, 70)]
    pn = [(vx(v), iy(gna * (v - ENa))) for v in (-100, 70)]
    pt = [(vx(v), iy(gk * (v - EK) + gna * (v - ENa))) for v in (-100, 70)]
    b.append(poli(pk, '#5b3a99', 1.8, '6,3') + poli(pn, '#b5650d', 1.8, '6,3') + poli(pt, '#222', 2.6))
    b.append(rotulo(vx(-45), iy(gk * (-45 - EK)) - 10, 'flujo de K⁺', 10, 'start', '#5b3a99', 700))
    b.append(rotulo(vx(-95), iy(gna * (-95 - ENa)) + 16, 'flujo de Na⁺', 10, 'start', '#b5650d', 700))
    b.append(rotulo(vx(30) + 8, iy(gk * (30 - EK) + gna * (30 - ENa)) + 18, 'flujo neto (Na⁺ + K⁺)', 10, 'start', '#222', 700))
    erev = (gk * EK + gna * ENa) / (gk + gna)
    b.append(f'<circle cx="{f(vx(erev))}" cy="{f(iy(0))}" r="5" fill="#c0392b"/>')
    b.append(llamada(vx(erev), iy(0), vx(erev) - 20, Y0 + 30, ['potencial de reversión', f'(entre {sb("E", "K")} y {sb("E", "Na")}, ≈ {round(erev)} mV)'.replace('-', '−')], 'end', '#c0392b', 9.5))
    b.append(f'<circle cx="{f(vx(EK))}" cy="{f(iy(0))}" r="4" fill="#5b3a99"/>' + rotulo(vx(EK), iy(0) - 10, sb('E', 'K'), 9.5, 'middle', '#5b3a99', 700))
    b.append(f'<circle cx="{f(vx(ENa))}" cy="{f(iy(0))}" r="4" fill="#b5650d"/>' + rotulo(vx(ENa), iy(0) + 30, sb('E', 'Na'), 9.5, 'middle', '#b5650d', 700))
    b.append(f'<circle cx="{f(vx(-60))}" cy="{f(iy(gk*(-60-EK)+gna*(-60-ENa)))}" r="5" fill="#1d4a8c"/>')
    b.append(llamada(vx(-60), iy(gk * (-60 - EK) + gna * (-60 - ENa)), vx(-60) + 30, Y0 + H - 30, ['en reposo (−60 mV): entra más Na⁺ del', 'K⁺ que sale → corriente neta hacia dentro', '→ el PPSE despolariza'], 'start', '#1d4a8c', 9.5))
    return SVG(640, 290, ''.join(b))


# ====================================================================== 14. direccionalidad y retraso sináptico
def fig_retardo():
    b = []
    X0, W = 60, 520
    tx = lambda t: X0 + t * W / 6        # 0–6 ms
    def eje(y, tit, col):
        return linea(X0, y, X0 + W, y, '#bbb', .8, '3,2') + rotulo(X0 - 8, y + 4, tit, 10, 'end', col, 700)
    # presináptico: potencial de acción
    y1 = 110
    b.append(eje(y1, 'pre', '#a5574a'))
    pa = []
    for i in range(0, 601):
        t = i / 100
        v = 0
        if 1 <= t < 1.4:
            v = 85 * (t - 1) / 0.4
        elif 1.4 <= t < 2.3:
            v = 85 - 100 * (t - 1.4) / 0.9
        elif t >= 2.3:
            v = -15 * math.exp(-(t - 2.3) / 0.8)
        pa.append((tx(t), y1 - v))
    b.append(poli(pa, '#a5574a', 2))
    # postsináptico: PPSE que empieza 0,5 ms después del pico presináptico
    y2 = 230
    b.append(eje(y2, 'post', '#4f8f7c'))
    pp = []
    for i in range(0, 601):
        t = i / 100
        tt = t - 1.9
        v = 0 if tt < 0 else 55 * (math.exp(-tt / 1.6) - math.exp(-tt / 0.35)) / 0.55
        pp.append((tx(t), y2 - v))
    b.append(poli(pp, '#4f8f7c', 2))
    b.append(linea(tx(1.4), y1 - 90, tx(1.4), y2 + 10, '#c0392b', .9, '4,3') + linea(tx(1.9), y2 - 60, tx(1.9), y2 + 10, '#c0392b', .9, '4,3'))
    b.append(flecha([(tx(1.4), y2 + 20), (tx(1.9), y2 + 20)], 1.8, '#c0392b'))
    b.append(rotulo(tx(1.65), y2 + 38, 'retraso sináptico ≈ 0,5 ms', 10, 'middle', '#c0392b', 700))
    b.append(linea(tx(0), y2 + 52, tx(1), y2 + 52, '#222', 1.6) + rotulo(tx(0.5), y2 + 66, '1 ms', 9.5, 'middle', '#222'))
    b.append(rotulo(tx(3), 28, 'Potencial de acción en el terminal presináptico', 10, 'start', '#a5574a', 700))
    b.append(rotulo(tx(3), 168, 'PPSE en la célula postsináptica', 10, 'start', '#4f8f7c', 700))
    b.append(rotulo(tx(3.4), y2 + 52, 'Solo va de pre a post: si se estimula la', 9.5, 'start', '#444', 700))
    b.append(rotulo(tx(3.4), y2 + 65, 'postsináptica, en la pre no se registra nada', 9.5, 'start', '#444'))
    return SVG(640, 310, ''.join(b))


# ====================================================================== 15. facilitación y depresión de pulso par
def corriente(x0, y0, amp, t0, tau=7, k=1.6, n=90):
    pts = []
    for i in range(n):
        t = i - t0
        v = 0 if t < 0 else amp * (math.exp(-t / tau) - math.exp(-t / 1.5)) / 0.7
        pts.append((x0 + i * k, y0 + v))
    return pts


def fig_pulso_par():
    b = []
    for k, (tit, a2, col, txt) in enumerate([('Facilitación de pulso par', 48, '#c0392b', ['la 2.ª respuesta es MAYOR:', 'queda Ca²⁺ residual del 1.º pulso']),
                                              ('Depresión de pulso par', 18, '#1d4a8c', ['la 2.ª respuesta es MENOR:', 'se han gastado vesículas listas'])]):
        x0 = 10 + k * 215
        b.append(sub(x0 + 100, 16, tit, '#222', 11, 700))
        y0 = 50
        p1 = corriente(x0, y0, 30, 10)
        p2 = corriente(x0 + 80 * 1.6 * 0, y0, a2, 48)
        tot = [(p1[i][0], y0 + (p1[i][1] - y0) + (p2[i][1] - y0)) for i in range(len(p1))]
        b.append(poli(tot, col, 1.8))
        for j, t in enumerate((10, 48)):
            b.append(f'<path d="M{f(x0+t*1.6)},{y0-6} l-4,-8 h8 Z" fill="#555"/>' + sub(x0 + t * 1.6, y0 - 18, f'estímulo {j+1}', '#555', 8.5))
        b.append(linea(x0 + 16, y0 + 30 * 0.99, x0 + 140, y0 + 30 * 0.99, '#999', .8, '3,2'))
        b.append(sub(x0 + 100, 140, txt[0], col, 9.5, 700) + sub(x0 + 100, 153, txt[1], '#444', 9.5))
    # B: cociente frente al intervalo
    X0, Y0, W, H = 470, 30, 200, 120
    b.append(sub(X0 + W / 2, 16, 'Facilitación según el intervalo', '#222', 11, 700))
    b.append(linea(X0, Y0 + H, X0 + W, Y0 + H, '#222', 1) + linea(X0, Y0, X0, Y0 + H, '#222', 1))
    ry = lambda r: Y0 + H - (r - 0.5) * H / 1.7
    b.append(linea(X0, ry(1), X0 + W, ry(1), '#999', .8, '3,2') + rotulo(X0 - 4, ry(1) + 3, '1', 9, 'end', '#333'))
    b.append(rotulo(X0 - 4, ry(2) + 3, '2', 9, 'end', '#333'))
    pts = [(X0 + i * 2, ry(1 + 0.95 * math.exp(-(i * 1.0) / 22))) for i in range(5, 100)]
    b.append(poli(pts, '#c0392b', 2))
    for i in (8, 20, 40, 60, 80, 98):
        b.append(f'<circle cx="{X0+i*2}" cy="{f(ry(1 + 0.95*math.exp(-i/22)))}" r="3" fill="#c0392b"/>')
    b.append(sub(X0 + W / 2, Y0 + H + 16, 'intervalo entre los dos estímulos (ms)', '#333', 9))
    b.append(f'<text x="{X0-26}" y="{Y0+H/2}" font-size="9" text-anchor="middle" transform="rotate(-90 {X0-26} {Y0+H/2})" fill="#333">2.ª respuesta entre la 1.ª</text>')
    for v, l in ((0, '0'), (50, '50'), (100, '100')):
        b.append(rotulo(X0 + v * 2, Y0 + H + 4 + 26, '', 8))
    b.append(sub(X0 + W / 2, 186, 'cuanto más juntos, más facilitación;', '#444', 9.5) + sub(X0 + W / 2, 199, 'a los 100 ms ya casi no hay', '#444', 9.5))
    return SVG(690, 208, ''.join(b))


# ====================================================================== 16. potenciación postetánica y fatiga
def fig_ptp_fatiga():
    b = []
    # A: tren de alta frecuencia: facilitación y luego fatiga
    X0, Y0 = 20, 40
    b.append(sub(150, 16, 'Un tren de estímulos muy seguidos', '#222', 11, 700))
    amps = [20, 28, 34, 38, 36, 32, 27, 22, 18, 15, 13, 12]
    for i, a in enumerate(amps):
        x = X0 + 14 + i * 21
        b.append(f'<rect x="{x}" y="{f(Y0+110-a*2.4)}" width="13" height="{f(a*2.4)}" rx="2" fill="{"#c0392b" if i < 4 else "#1d4a8c"}" opacity=".85"/>')
    b.append(linea(X0, Y0 + 110, X0 + 270, Y0 + 110, '#222', 1))
    b.append(sub(80, Y0 + 128, 'sube: facilitación', '#c0392b', 9.5, 700) + sub(220, Y0 + 128, 'baja: fatiga sináptica', '#1d4a8c', 9.5, 700))
    b.append(sub(150, Y0 + 142, 'altura de cada barra = tamaño de cada PPSE', '#555', 9))
    # B: potenciación postetánica
    X0, Y0, W, H = 360, 30, 310, 120
    b.append(sub(X0 + W / 2, 16, 'Potenciación postetánica', '#222', 11, 700))
    b.append(linea(X0, Y0 + H, X0 + W, Y0 + H, '#222', 1) + linea(X0, Y0, X0, Y0 + H, '#222', 1))
    ry = lambda r: Y0 + H - (r - 60) * H / 140
    b.append(linea(X0, ry(100), X0 + W, ry(100), '#999', .8, '3,2') + rotulo(X0 - 4, ry(100) + 3, '100 %', 9, 'end', '#333'))
    pts = [(X0 + 10 + i * 8, ry(100)) for i in range(6)]
    for i in range(30):
        t = i * 0.5
        pts.append((X0 + 70 + i * 8, ry(100 + 85 * math.exp(-t / 3.2))))
    for (x, y) in pts:
        b.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="2.6" fill="#c0392b"/>')
    b.append(f'<rect x="{X0+56}" y="{Y0}" width="8" height="{H}" fill="#f5d6a0" opacity=".7"/>' + sub(X0 + 60, Y0 - 4, 'tétanos', '#9a6a08', 9, 700))
    b.append(sub(X0 + W / 2, Y0 + H + 16, 'tiempo (minutos)', '#333', 9))
    b.append(sub(X0 + W / 2 + 30, ry(170), 'respuesta mayor durante unos minutos', '#c0392b', 9.5, 700))
    b.append(sub(X0 + W / 2 + 30, ry(158), '(se va acumulando Ca²⁺ en el terminal)', '#444', 9))
    return SVG(690, 190, ''.join(b))


# ====================================================================== 17. LTP y LTD: la curva
def fig_ltp_curva():
    b = []
    X0, Y0, W, H = 70, 26, 560, 170
    b.append(linea(X0, Y0 + H, X0 + W, Y0 + H, '#222', 1) + linea(X0, Y0, X0, Y0 + H, '#222', 1))
    tx = lambda t: X0 + (t + 15) * W / 75
    ry = lambda r: Y0 + H - (r - 40) * H / 130
    for r in (50, 100, 150):
        b.append(rotulo(X0 - 5, ry(r) + 3, f'{r} %', 9, 'end', '#333'))
    b.append(linea(X0, ry(100), X0 + W, ry(100), '#999', .8, '3,2'))
    for t in (-15, 0, 15, 30, 45, 60):
        b.append(rotulo(tx(t), Y0 + H + 14, f'{t}'.replace('-', '−'), 9, 'middle', '#333'))
    b.append(sub(X0 + W / 2, Y0 + H + 30, 'tiempo (minutos)', '#333', 9.5))
    rnd = random.Random(3)
    for i in range(-14, 61):
        t = i
        if t < 0:
            a, c = 100, 100
        else:
            a = 140 + 25 * math.exp(-t / 4)
            c = 72 if t > 18 else 100
        b.append(f'<circle cx="{f(tx(t))}" cy="{f(ry(a + rnd.uniform(-3, 3)))}" r="2.5" fill="#c0392b"/>')
        if t < 0 or t > 18:
            b.append(f'<circle cx="{f(tx(t))}" cy="{f(ry(c + rnd.uniform(-3, 3)))}" r="2.5" fill="#1d4a8c"/>')
    b.append(f'<rect x="{f(tx(0)-3)}" y="{Y0}" width="6" height="{H}" fill="#f5d6a0" opacity=".8"/>')
    b.append(f'<rect x="{f(tx(3))}" y="{Y0}" width="{f(tx(18)-tx(3))}" height="{H}" fill="#d6e4f5" opacity=".6"/>')
    b.append(rotulo(tx(0) + 6, Y0 + 12, 'alta frecuencia (p. ej., 100 Hz, 1 s)', 9, 'start', '#9a6a08', 700))
    b.append(rotulo(tx(4), ry(55), 'baja frecuencia (p. ej., 1 Hz, 15 min)', 9, 'start', '#1d4a8c', 700))
    b.append(rotulo(tx(60), ry(150) - 6, 'LTP: la respuesta se queda AUMENTADA', 10, 'end', '#c0392b', 700))
    b.append(rotulo(tx(60), ry(72) + 18, 'LTD: la respuesta se queda DISMINUIDA', 10, 'end', '#1d4a8c', 700))
    b.append(f'<text x="{X0-42}" y="{Y0+H/2}" font-size="9.5" text-anchor="middle" transform="rotate(-90 {X0-42} {Y0+H/2})" fill="#222" font-weight="700">tamaño del PPSE (% del inicial)</text>')
    return SVG(660, 236, ''.join(b))


# ====================================================================== 18. LTP y LTD en la espina dendrítica
def fig_ltp_ltd3d():
    b = []
    for k, (tit, mucho) in enumerate([('LTP: estimulación de alta frecuencia', True), ('LTD: estimulación de baja frecuencia', False)]):
        x0 = 6 + k * 346
        cx = x0 + 165
        b.append(sub(cx, 14, tit, '#222', 11, 700))
        b.append(terminal(cx, 22, 200, 80))
        for x in (cx - 40, cx, cx + 40):
            b.append(vesicula(x, 82, 9))
        n = 16 if mucho else 4
        rnd = random.Random(7 + k)
        for _ in range(n):
            b.append(esfera(cx + rnd.uniform(-70, 70), 116 + rnd.uniform(0, 14), 3, 'O'))
        # espina
        b.append(f'<path d="M{cx-110},146 Q{cx},136 {cx+110},146 L{cx+90},210 Q{cx+40},236 {cx+26},270 L{cx-26},270 Q{cx-40},236 {cx-90},210 Z" fill="url(#g_post)" stroke="#4f8f7c"/>')
        for x, col, ab, mg in [(cx - 60, 'protK', True, False), (cx, 'protG', mucho, not mucho)] + ([(cx + 60, 'protK', True, False)] if mucho else []):
            b.append(receptor(x, 156, col, ab, mg=mg, lig=True))
        b.append(sub(cx - 60, 196, 'AMPA', AZ, 8.5, 700) + sub(cx, 196, 'NMDA', VER, 8.5, 700) + (sub(cx + 60, 196, 'AMPA', AZ, 8.5, 700) if mucho else ''))
        if mucho:
            for j in range(6):
                b.append(ion(cx - 18 + j * 7, 214 + (j % 2) * 6, 3.2, 'Ca'))
            b.append(blob(cx - 50, 238, 22, 12, 'pkc', 'CaMKII', 7.5))
            b.append(f'<circle cx="{cx+46}" cy="236" r="17" fill="#fdf6e8" stroke="#3f67a8" stroke-width=".9"/>' + f'<g transform="translate({cx+46},236) scale(.42) translate({-cx-46},-236)">' + receptor(cx + 46, 246, 'protK', False) + '</g>')
            b.append(flechita(cx + 62, 222, cx + 78, 180, '#1d4a8c', 1.4))
            b.append(sub(cx + 100, 226, 'se insertan', AZ, 9, 700, 'start') + sub(cx + 100, 238, 'más AMPA', AZ, 9, 700, 'start'))
            txt = ['mucho glutamato → el AMPA despolariza → sale el Mg²⁺', 'del NMDA → entra MUCHO Ca²⁺ → se activan quinasas',
                   '(CaMKII) → más receptores AMPA: sinapsis más eficaz']
        else:
            b.append(ion(cx, 214, 3.2, 'Ca'))
            b.append(blob(cx - 50, 238, 26, 12, 'tn', 'fosfatasas', 7.5))
            b.append(f'<circle cx="{cx+46}" cy="236" r="17" fill="#fdf6e8" stroke="#3f67a8" stroke-width=".9"/>' + f'<g transform="translate({cx+46},236) scale(.42) translate({-cx-46},-236)">' + receptor(cx + 46, 246, 'protK', False) + '</g>')
            b.append(flechita(cx + 70, 184, cx + 60, 220, '#1d4a8c', 1.4))
            b.append(sub(cx + 100, 226, 'se retiran', AZ, 9, 700, 'start') + sub(cx + 100, 238, 'receptores AMPA', AZ, 9, 700, 'start'))
            txt = ['poco glutamato → entra POCO Ca²⁺ → se activan', 'fosfatasas (calcineurina, PP1) → se quitan',
                   'receptores AMPA: sinapsis menos eficaz']
        for j, t in enumerate(txt):
            b.append(sub(cx, 290 + j * 13, t, '#444', 9))
    return SVG(696, 332, ''.join(b))


# ---- Pulsos pareados, redibujados de las diapositivas 22 y 23 ----
from graficas import Graf
import math as _m

def _psc(t, t0, amp, tr=1.2, td=9.0):
    """Corriente postsináptica de entrada (negativa) que empieza en t0."""
    if t < t0:
        return 0.0
    u = t - t0
    pk = (td / tr) ** (tr / (td - tr))
    norm = (_m.exp(-(tr * _m.log(td / tr) / (td - tr)) * 1 / 1) if False else 1)
    v = _m.exp(-u / td) - _m.exp(-u / tr)
    vmax = max(_m.exp(-x / td) - _m.exp(-x / tr) for x in [i * 0.1 for i in range(1, 200)])
    return -amp * v / vmax

def _par(x0, y0, w, dt, a1, a2, tmax, etiqueta, col='#1d4a8c'):
    b = []
    g = Graf(x0, y0 + 22, w, 62, 0, tmax, -1.25, 0.12)
    t1 = 6
    # línea de estímulos (arriba)
    ys = y0 + 8
    b.append(linea(x0, ys, x0 + w, ys, '#555', 1))
    for t in (t1, t1 + dt):
        x = g.X(t)
        b.append(f'<path d="M{x-2:.1f},{ys} l2,-7 l2,10 l2,-3" fill="none" stroke="#555" stroke-width="1"/>')
    # respuesta: suma de las dos corrientes
    g.curva(lambda t: _psc(t, t1 + 0.6, a1) + _psc(t, t1 + dt + 0.6, a2), n=400, color=col, w=1.8)
    b.append(g.svg())
    b.append(rotulo(x0 + w + 50, y0 + 50, etiqueta, 9, 'start', '#333'))
    return ''.join(b)

def fig_ppr_diapo():
    """Diapositiva 22: tres parejas de estímulos con intervalos distintos y la gráfica del PPR."""
    b = []
    b.append(rotulo(20, 16, 'A. Dos estímulos (arriba) y la corriente postsináptica (abajo; hacia abajo = entra)', 10, 'start', '#222', 700))
    b.append(_par(30, 26, 250, 3, 0.55, 0.62, 60, 'intervalo muy corto (≈ 3 ms): la 2.ª sale casi el doble'))
    b.append(_par(30, 120, 250, 20, 0.6, 0.66, 90, 'intervalo de 20 ms: la 2.ª, un poco mayor'))
    b.append(_par(30, 214, 250, 40, 0.75, 0.72, 90, 'intervalo de 40 ms: las dos iguales'))
    # escala
    b.append(linea(300, 70, 300, 100, '#333', 1.4) + rotulo(305, 104, '100 pA', 8.5, 'start', '#333'))
    g = Graf(80, 346, 300, 100, 0, 100, 0, 2.1)
    g.ejes('intervalo entre los dos estímulos (ms)', 'PPR = 2.ª respuesta ÷ 1.ª respuesta', flechas=True)
    g.ticks_x([0, 20, 40, 60, 80, 100]).ticks_y([0, 1, 2])
    g.guia(y=1, x=100, color='#999', dash='3 3')
    pts = [(3, 1.8), (10, 1.3), (20, 1.02), (40, 0.92), (100, 1.05)]
    g.curva(lambda x: None, color='#c0392b')
    g.raw('<polyline points="' + ' '.join(f'{g.X(x):.1f},{g.Y(y):.1f}' for x, y in pts) + '" fill="none" stroke="#c0392b" stroke-width="1.6"/>')
    g.puntos(pts, '#c0392b', 3.6)
    g.texto(30, 1.75, 'PPR > 1: facilitación', 9.5, 'start', '#c0392b', 700)
    g.texto(55, 1.12, 'PPR = 1: las dos iguales', 9.5, 'start', '#666')
    b.append(rotulo(20, 312, 'B. Cuánto mayor es la 2.ª respuesta según el intervalo', 10, 'start', '#222', 700))
    b.append(g.svg())
    return SVG(690, 478, ''.join(b))

def fig_pulsos_diapo():
    """Diapositiva 23: facilitación y depresión en pulsos pareados frente al intervalo."""
    b = []
    b.append(rotulo(170, 16, 'Facilitación en pulsos pareados', 11, 'middle', '#c0392b', 700))
    b.append(rotulo(520, 16, 'Depresión en pulsos pareados', 11, 'middle', '#1d4a8c', 700))
    # trazos de ejemplo
    b.append(_par(40, 26, 260, 45, 0.35, 0.95, 110, '', '#c0392b'))
    b.append(rotulo(170, 128, 'I₁ pequeña, I₂ mucho mayor', 9, 'middle', '#c0392b'))
    b.append(_par(390, 26, 260, 45, 1.0, 0.6, 110, '', '#1d4a8c'))
    b.append(rotulo(520, 128, 'I₁ grande, I₂ menor', 9, 'middle', '#1d4a8c'))
    # facilitación: (I2-I1)/I1 frente a Δt (ms)
    g = Graf(55, 160, 250, 120, 0, 2000, 0, 2.3)
    g.ejes('Δt entre estímulos (ms)', 'facilitación = (I₂ − I₁) ÷ I₁')
    g.ticks_x([0, 500, 1000, 1500, 2000]).ticks_y([0, 1, 2])
    g.curva(lambda x: 0.15 + 1.85 * _m.exp(-x / 170), color='#c0392b', w=2)
    g.puntos([(5, 2.1), (20, 1.75), (40, 1.65), (60, 1.5), (100, 1.3), (200, 0.78), (300, 0.6), (400, 0.3), (500, 0.24), (650, 0.1), (800, 0.22), (1000, 0.19), (1500, 0.22), (2000, 0.15)], '#c0392b', 3)
    g.texto(700, 0.45, '0 = las dos iguales', 9, 'start', '#666')
    b.append(g.svg())
    # depresión: I2/I1 frente a Δt (s)
    h = Graf(405, 160, 250, 120, 0, 10, 0.5, 1.05)
    h.ejes('Δt entre estímulos (s)', 'I₂ ÷ I₁')
    h.ticks_x([0, 5, 10]).ticks_y([0.5, 1.0], fmt=lambda v: f'{v:.1f}'.replace('.', ','))
    h.curva(lambda x: 1 - 0.38 * _m.exp(-x / 3.0), color='#1d4a8c', w=2)
    h.puntos([(0, 0.62), (0.5, 0.66), (1, 0.69), (1.5, 0.72), (2, 0.78), (2.5, 0.8), (3, 0.83), (4, 0.88), (6, 0.9), (8, 0.94), (10, 0.98)], '#1d4a8c', 3)
    h.texto(6, 0.75, '1 = las dos iguales', 9, 'start', '#666')
    b.append(h.svg())
    return SVG(690, 318, ''.join(b))


def _epp(t, t0, amp, tr=0.25, td=1.6):
    if t < t0:
        return 0.0
    u = t - t0
    vmax = max(_m.exp(-x / td) - _m.exp(-x / tr) for x in [i * 0.02 for i in range(1, 300)])
    return amp * (_m.exp(-u / td) - _m.exp(-u / tr)) / vmax

def fig_ptp_diapo():
    """Diapositiva 21: facilitación con estímulos repetidos y potenciación postetánica."""
    b = []
    b.append(rotulo(165, 16, 'Facilitación', 11, 'middle', '#c0392b', 700))
    b.append(rotulo(500, 16, 'Potenciación postetánica', 11, 'middle', '#c0392b', 700))
    g = Graf(30, 40, 270, 150, 0, 16, -0.05, 1.6)
    amps = [0.12, 0.22, 0.38, 0.55, 0.72, 0.85, 0.98]
    g.curva(lambda t: sum(_epp(t, 1.5 + 1.8 * i, a) for i, a in enumerate(amps)), n=600, color='#1d4a8c', w=1.8)
    b.append(g.svg())
    b.append(linea(26, 172, 26, 188, '#333', 1.2) + rotulo(22, 184, '1 mV', 8.5, 'end', '#333'))
    b.append(linea(30, 196, 60, 196, '#333', 1.2) + rotulo(45, 208, '3 ms', 8.5, 'middle', '#333'))
    b.append(rotulo(165, 228, 'estímulos seguidos: cada potencial', 9, 'middle', '#333'))
    b.append(rotulo(165, 240, 'sale más alto que el anterior', 9, 'middle', '#333'))
    filas = [('antes del tétanos', 0.18), ('antes del tétanos', 0.18), ('4 s después', 1.0), ('8 s después', 0.85), ('14 s después', 0.7), ('27 s después', 0.5)]
    for i, (t, a) in enumerate(filas):
        y0 = 34 + i * 36
        h = Graf(440, y0, 190, 30, 0, 12, -0.05, 1.05)
        h.curva(lambda x, a=a: _epp(x, 1.5, a, 0.3, 2.2), n=200, color='#c0392b', w=1.8)
        b.append(h.svg())
        b.append(rotulo(432, y0 + 26, t, 9, 'end', '#444'))
    b.append(linea(380, 104, 380, 248, '#666', 1) + f'<path d="M380,252 l-3.5,-7 h7 Z" fill="#666"/>')
    b.append(f'<text transform="translate(372,180) rotate(-90)" font-size="9" text-anchor="middle" fill="#666" font-family="Lato, sans-serif">tiempo después del tétanos</text>')
    b.append(linea(600, 262, 640, 262, '#333', 1.2) + rotulo(620, 274, '10 ms', 8.5, 'middle', '#333'))
    b.append(rotulo(530, 292, 'tras el tétanos, el mismo estímulo da un potencial', 9, 'middle', '#333'))
    b.append(rotulo(530, 304, 'mucho mayor, que va volviendo poco a poco a lo normal', 9, 'middle', '#333'))
    return SVG(690, 314, ''.join(b))
