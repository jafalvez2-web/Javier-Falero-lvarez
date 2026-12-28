"""Figuras de repaso desde cero del Tema 11 (estructura del canal de Na+ voltaje-dependiente)."""
import sys, math
sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/herramientas')
from dibujos3d import *
from figs_t11 import SVG, AZ, MOR, NAR, VER, ROJ


def bicapa(x0, x1, ytop, ybot):
    s = [f'<rect x="{x0}" y="{ytop}" width="{x1-x0}" height="{ybot-ytop}" fill="#f6e7c8"/>']
    for x in range(int(x0) + 4, int(x1), 9):
        s.append(f'<circle cx="{x}" cy="{ytop+4}" r="3.6" fill="#e9b36a" stroke="#b07a35" stroke-width=".5"/>')
        s.append(f'<circle cx="{x}" cy="{ybot-4}" r="3.6" fill="#e9b36a" stroke="#b07a35" stroke-width=".5"/>')
    return ''.join(s)


def fig_estructura_na():
    b = []
    ytop, ybot = 70, 150
    b.append(bicapa(20, 680, ytop, ybot))
    b.append(rotulo(690, 58, 'FUERA', 9, 'end', '#4a6e8c', 700) + rotulo(690, 232, 'DENTRO (citoplasma)', 9, 'end', '#a0644a', 700))
    cols = {1: 'protNa', 2: 'protNa', 3: 'protNa', 4: 'protK', 5: 'protNa', 6: 'protNa'}
    xs_dom = [60, 225, 390, 555]
    nombres = ['I', 'II', 'III', 'IV']
    prev = None
    for d, x0 in enumerate(xs_dom):
        xs = [x0 + k * 22 for k in range(6)]
        # lazos entre hélices
        for k in range(5):
            arriba = k % 2 == 0          # S1-S2 arriba, S2-S3 abajo...
            yl = ytop - 8 if arriba else ybot + 8
            yb = ytop - 26 if arriba else ybot + 22
            if k == 4:   # lazo P entre S5 y S6: entra hacia el poro
                b.append(f'<path d="M{xs[4]},{ytop-6} C{xs[4]+4},{ytop-34} {xs[5]-4},{ytop-34} {xs[5]},{ytop-6}" fill="none" stroke="#2b7a2a" stroke-width="3"/>')
            else:
                b.append(f'<path d="M{xs[k]},{yl} C{xs[k]},{yb} {xs[k+1]},{yb} {xs[k+1]},{yl}" fill="none" stroke="#9a7a2a" stroke-width="2.2"/>')
        for k, x in enumerate(xs):
            b.append(helice(x, ytop - 8, x, ybot + 8, 13, cols[k + 1]))
            b.append(rotulo(x, ybot + 44 if k % 2 == 0 else ybot + 44, f'S{k+1}', 8.5, 'middle', MOR if k == 3 else '#6b4a05', 700))
        # cargas + en S4
        for j in range(4):
            b.append(rotulo(xs[3], ytop + 8 + j * 18, '+', 13, 'middle', ROJ, 700))
        b.append(rotulo(x0 + 55, ybot + 60, f'dominio {nombres[d]}', 10, 'middle', '#222', 700))
        # conexión con el dominio anterior (lazo intracelular)
        if prev is not None:
            if d == 3:   # lazo III-IV con la partícula de inactivación
                mx = (prev + xs[0]) / 2
                b.append(f'<path d="M{prev},{ybot+8} C{prev},{ybot+70} {xs[0]},{ybot+70} {xs[0]},{ybot+8}" fill="none" stroke="{NAR}" stroke-width="3"/>')
                b.append(esfera(mx, ybot + 60, 10, 'Na') if False else f'<circle cx="{mx}" cy="{ybot+56}" r="10" fill="{NAR}" stroke="#7a3d00"/>')
                b.append(rotulo(mx, ybot + 60, 'IFM', 7.5, 'middle', '#fff', 700))
            else:
                b.append(f'<path d="M{prev},{ybot+8} C{prev},{ybot+50} {xs[0]},{ybot+50} {xs[0]},{ybot+8}" fill="none" stroke="#9a7a2a" stroke-width="2.2"/>')
        prev = xs[5]
    b.append(rotulo(42, ybot + 30, 'N', 11, 'middle', '#222', 700) + rotulo(xs_dom[3] + 132, ybot + 30, 'C', 11, 'middle', '#222', 700))
    b.append(f'<path d="M{xs_dom[0]},{ybot+8} Q{xs_dom[0]-10},{ybot+24} 48,{ybot+26}" fill="none" stroke="#9a7a2a" stroke-width="2.2"/>')
    b.append(f'<path d="M{xs_dom[3]+110},{ybot+8} Q{xs_dom[3]+120},{ybot+24} {xs_dom[3]+126},{ybot+26}" fill="none" stroke="#9a7a2a" stroke-width="2.2"/>')
    # leyenda
    ly = 250
    b.append(rotulo(350, 22, 'Una sola cadena de proteína que atraviesa la membrana 24 veces: 4 dominios × 6 segmentos (S1 a S6)', 10.5, 'middle', '#222', 700))
    b.append(f'<rect x="20" y="{ly}" width="14" height="10" fill="#8a63cc"/>' + rotulo(40, ly + 9, 'S4: el sensor de voltaje (cargas + que se mueven con el voltaje)', 9.5, 'start', '#333'))
    b.append(f'<rect x="20" y="{ly+18}" width="14" height="4" fill="#2b7a2a"/>' + rotulo(40, ly + 24, 'lazo P (entre S5 y S6): forra el poro y elige qué ion pasa (el filtro de selectividad)', 9.5, 'start', '#333'))
    b.append(f'<circle cx="27" cy="{ly+38}" r="6" fill="{NAR}"/>' + rotulo(40, ly + 42, 'lazo entre los dominios III y IV, con los aminoácidos IFM: la partícula que tapa el poro (inactivación)', 9.5, 'start', '#333'))
    # vista desde arriba
    cx, cy = 600, ly + 60
    return SVG(700, ly + 54, ''.join(b))


def fig_vista_arriba():
    b = []
    cx, cy, R = 170, 120, 62
    nombres = ['I', 'II', 'III', 'IV']
    for k in range(4):
        a = math.radians(-135 + k * 90)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        b.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="40" fill="url(#c_protNa)" stroke="#6b4a05" stroke-width="1.2"/>')
        b.append(rotulo(x, y - 6, f'dominio {nombres[k]}', 9.5, 'middle', '#3d2a00', 700))
        b.append(rotulo(x, y + 9, '(S1 a S6)', 8.5, 'middle', '#3d2a00'))
    b.append(f'<circle cx="{cx}" cy="{cy}" r="16" fill="#1d2433"/>')
    b.append(ion(cx, cy, 7, 'Na'))
    b.append(rotulo(cx, cy + 112, 'Visto desde fuera: los 4 dominios', 10, 'middle', '#222', 700) + rotulo(cx, cy + 126, 'rodean un poro central', 10, 'middle', '#222', 700))
    t = ['Para entenderlo, piensa en un barril:', '• el canal es un «barril» de 4 piezas (dominios),',
         '• cada pieza está hecha de 6 hélices (segmentos),',
         '• las hélices S5 y S6 de las 4 piezas forman', '  las paredes del poro,',
         '• el S4 de cada pieza es el «interruptor»', '  que nota el voltaje,',
         '• un lazo que cuelga por dentro (III-IV) es', '  el «tapón» de la inactivación.',
         'El canal de K⁺ voltaje-dependiente es igual,', 'pero con 4 proteínas separadas de 6 segmentos', 'y sin tapón (no se inactiva).']
    for i, l in enumerate(t):
        b.append(rotulo(310, 42 + i * 17, l, 10, 'start', '#222', 700 if i in (0, 9) else 400))
    return SVG(700, 260, ''.join(b))


# ------------------------------------------------------------------ dependencia del Na+ extracelular
def _regla(x, y0, y1, vmin, vmax, ena, pico, titulo, n_na, col_tit):
    Y = lambda v: y1 - (v - vmin) / (vmax - vmin) * (y1 - y0)
    s = []
    # célula con Na+ fuera
    s.append(rotulo(x + 60, y0 - 52, titulo, 10.5, 'middle', col_tit, 700))
    for k in range(n_na):
        s.append(ion(x - 4 + (k % 7) * 21, y0 - 36 + (k // 7) * 13, 5, 'Na'))
    # eje
    s.append(f'<line x1="{x}" y1="{f(Y(vmin))}" x2="{x}" y2="{f(Y(vmax))}" stroke="#333" stroke-width="1.4"/>')
    for v in range(-80, 61, 20):
        s.append(f'<line x1="{x-4}" y1="{f(Y(v))}" x2="{x}" y2="{f(Y(v))}" stroke="#333"/>')
        s.append(rotulo(x - 8, Y(v) + 3.5, f'{v:+d}'.replace('-', '−').replace('+0', '0'), 8.5, 'end', '#555'))
    # zona entre EK y ENa
    ek = -85
    s.append(f'<rect x="{x+10}" y="{f(Y(ena))}" width="22" height="{f(Y(ek)-Y(ena))}" fill="#f3e3c3" stroke="#c9a96a"/>')
    s.append(rotulo(x + 21, Y(ek) + 14, 'el voltaje solo puede estar aquí dentro', 8, 'start', '#8a6d2f') if False else '')
    # marcas
    def marca(v, t, col, dx=40):
        return (f'<line x1="{x+6}" y1="{f(Y(v))}" x2="{x+36}" y2="{f(Y(v))}" stroke="{col}" stroke-width="2.4"/>'
                + rotulo(x + dx, Y(v) + 4, t, 9.5, 'start', col, 700))
    s.append(marca(ena, f'E Na ≈ {ena:+d} mV'.replace('E Na', 'ENa'), NAR))
    s.append(marca(pico, f'pico del PA ≈ {pico:+d} mV'.replace('+0', '0'), ROJ))
    s.append(marca(-65, 'reposo (casi igual)', AZ))
    s.append(marca(ek, 'EK ≈ −85 mV (igual)', MOR))
    return ''.join(s)


def fig_na_regla():
    b = []
    y0, y1 = 80, 300
    b.append(_regla(70, y0, y1, -100, 70, 57, 30, 'Na⁺ fuera normal', 21, '#222'))
    b.append(_regla(330, y0, y1, -100, 70, 29, 0, 'Na⁺ fuera al 33 %', 7, ROJ))
    b.append(flecha([(560, 148), (560, 196)], 3, NAR) if False else '')
    # nota
    t = ['Al quitar Na⁺ de fuera:', '• ENa baja (de unos +57 a unos +29 mV),', '• el techo de la zona amarilla baja,',
         '• y el pico, que siempre queda por', '  debajo de ENa, baja con él.', '', 'EK no cambia: no has tocado el K⁺.',
         'El reposo casi no cambia: en reposo', 'la membrana deja pasar sobre todo K⁺.']
    for i, l in enumerate(t):
        b.append(rotulo(545, 110 + i * 16, l, 9.6, 'start', '#222', 700 if i == 0 else 400))
    b.append(rotulo(350, 322, 'Zona amarilla: entre EK y ENa, el único sitio donde puede quedar el voltaje (Goldman)', 9.6, 'middle', '#8a6d2f', 700))
    return SVG(720, 332, ''.join(b))


def fig_na_fuerza():
    """Por qué sube más despacio: menos fuerza impulsora para el Na+ a cada voltaje."""
    b = []
    for i, (tit, ena, n, col) in enumerate([('Na⁺ fuera normal', 57, 21, '#222'), ('Na⁺ fuera al 33 %', 29, 7, ROJ)]):
        x0 = 30 + i * 345
        b.append(rotulo(x0 + 150, 16, tit, 10.5, 'middle', col, 700))
        e = Escena(x0 + 20, 112, k=.62, kz=.4)
        e.membrana(220, 30, h=20, r=4.4, semilla=8 + i)
        b.append(f'<rect x="{x0}" y="26" width="300" height="60" fill="#e6f2fb"/>')
        b.append(e.svg())
        for k in range(n):
            b.append(ion(x0 + 20 + (k % 11) * 25, 42 + (k // 11) * 16, 5.5, 'Na'))
        # canal abierto en el centro con flecha de entrada proporcional a la fuerza
        cx = x0 + 150
        fuerza = ena - (-20)
        w = 2 + fuerza / 9
        b.append(f'<rect x="{cx-14}" y="78" width="28" height="56" rx="6" fill="url(#c_protNa)" stroke="#6b4a05"/>')
        b.append(f'<rect x="{cx-4}" y="78" width="8" height="56" fill="#1d2433"/>')
        b.append(flecha([(cx, 60), (cx, 150)], w, NAR))
        b.append(rotulo(cx + 30, 166, f'a −20 mV, fuerza impulsora: {fuerza} mV', 9.5, 'middle', NAR, 700))
        b.append(rotulo(cx + 30, 180, 'entra mucho Na⁺ por canal' if i == 0 else 'entra menos Na⁺ por canal', 9.5, 'middle', '#333'))
        b.append(rotulo(x0 + 6, 38, 'FUERA', 8, 'start', '#4a6e8c', 700) + rotulo(x0 + 6, 196, 'DENTRO', 8, 'start', '#a0644a', 700))
    b.append(rotulo(350, 214, 'Con menos Na⁺ fuera, cada canal abierto mete menos carga positiva por segundo: la membrana se carga más despacio y el PA sube más despacio', 9.4, 'middle', '#222', 700))
    return SVG(720, 222, ''.join(b))


# ------------------------------------------------------------------ quitar lo pasivo, paso a paso
from graficas import Graf

def _pasiva(t, A):
    """Corriente capacitativa (picos en los bordes) + fuga (escalón), proporcional al tamaño del pulso A (en múltiplos de 10 mV)."""
    v = 0.0
    if 10 <= t < 40:
        v += A * 0.22                                   # fuga: escalón hacia fuera
        v += A * 1.6 * math.exp(-(t - 10) / 0.35)       # pico capacitativo al empezar
    if t >= 40:
        v -= A * 1.6 * math.exp(-(t - 40) / 0.35)       # pico al acabar, al revés
    return v

def _vd(t):
    """Corrientes voltaje-dependientes del pulso grande: Na+ hacia dentro (abajo) y K+ hacia fuera (arriba)."""
    if t < 10: return 0.0
    u = t - 10
    na = -11 * (1 - math.exp(-u / 0.35)) ** 3 * math.exp(-u / 1.4) if t < 40 else 0
    k = 3.6 * (1 - math.exp(-u / 4)) ** 4 if t < 40 else 3.6 * (1 - math.exp(-30 / 4)) ** 4 * math.exp(-(t - 40) / 2.5)
    return na + k

def _panel(x0, y0, tit, fn, col, notas, pulso, W=300):
    s = [rotulo(x0, y0 - 8, tit, 10, 'start', '#222', 700)]
    gv = Graf(x0, y0 + 4, W, 24, 0, 50, 0, 1)
    gv.curva(lambda t: pulso if 10 <= t < 40 else 0, color='#555', w=1.6)
    gv.texto(-1, 0, '−70', 8, 'end', '#555')
    gv.texto(25, pulso, '−10 mV' if pulso == 1 else '−60 mV', 8.5, 'middle', '#555', 700, dy=12)
    s.append(gv.svg())
    g = Graf(x0, y0 + 36, W, 96, 0, 50, -9, 8)
    g.raw(linea(x0, g.Y(0), x0 + W, g.Y(0), '#bbb', .8))
    g.curva(fn, n=600, color=col, w=2.2)
    s.append(g.svg())
    for i, (t, c) in enumerate(notas):
        s.append(rotulo(x0, y0 + 148 + i * 13, t, 9.2, 'start', c, 700 if i == 0 else 400))
    return ''.join(s)

def fig_resta_pasiva():
    b = []
    clip = lambda v: max(-9, min(8, v))
    b.append(_panel(30, 24, '1. Pulso GRANDE (de −70 a −10 mV): lo que se registra', lambda t: clip(_pasiva(t, 6) + _vd(t)), '#222',
                    [('Todo mezclado: picos en los bordes (capacitativa),', '#222'), ('escalón (fuga), bajada (Na⁺ que entra) y subida (K⁺ que sale)', '#333')], 1))
    b.append(_panel(390, 24, '2. Pulso PEQUEÑO (de −70 a −60 mV)', lambda t: clip(_pasiva(t, 1)), AZ,
                    [('No abre canales voltaje-dependientes: solo sale', AZ), ('lo pasivo, picos y escalón pequeños', '#333')], 0.17))
    b.append(_panel(30, 234, '3. El registro 2 multiplicado por 6', lambda t: clip(_pasiva(t, 6)), AZ,
                    [('Lo pasivo es proporcional: ×6 da exactamente', AZ), ('los picos y el escalón escondidos en el registro 1', '#333')], 1))
    b.append(_panel(390, 234, '4. Registro 1 − registro 3, punto a punto', lambda t: clip(_vd(t)), ROJ,
                    [('Queda solo lo voltaje-dependiente:', ROJ), ('la bajada del Na⁺ y la subida del K⁺, limpias', '#333')], 1))
    b.append(rotulo(360, 432, 'En cada gráfica: arriba, el pulso de voltaje; abajo, la corriente (hacia abajo = entra carga positiva).', 9.3, 'middle', '#444'))
    return SVG(720, 440, ''.join(b))
