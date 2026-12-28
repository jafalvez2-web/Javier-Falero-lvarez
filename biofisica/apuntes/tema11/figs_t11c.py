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
