"""Figuras 3D nuevas del Tema 12 (sustituyen esquemas planos). Las mete ins_t12.py."""
import sys, math, random
sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/herramientas')
sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema11')
from dibujos3d import *
from figs_t11 import SVG, llamada, sb, AZ, MOR, NAR, VER, ROJ, GRI

def sub(x, y, t, color='#555', size=10, peso=400, anchor='middle'):
    return rotulo(x, y, t, size, anchor, color, peso)

# ------------------------------------------------------------------ el nodo de Ranvier, cortado a lo largo
def fig_nodo3d():
    b = []
    y, ra = 150, 22           # eje del axón y radio del axón
    xn1, xn2 = 330, 370       # nodo
    # mitad trasera de la mielina (en sombra) y axón
    b.append(sombra(350, y + 110, 330, 10))
    for lado, (x1, x2) in enumerate(((30, xn1), (xn2, 670))):
        # vaina: medio cilindro de fondo
        b.append(f'<rect x="{x1}" y="{y-95}" width="{x2-x1}" height="190" fill="url(#v_mielina)" opacity=".55"/>')
    b.append(cilindro_h(30, y, 640, ra, 'dend', tapa=True))
    # láminas cortadas por delante (bandas de membrana compacta que acaban en bucles junto al nodo)
    for sg in (-1, 1):
        for k in range(7):
            r = ra + 8 + k * 9.5
            yy = y + sg * r
            for (x1, x2, bucle) in ((30, xn1 - 4 - k * 3, 'der'), (xn2 + 4 + k * 3, 670, 'izq')):
                b.append(f'<path d="M{x1},{f(yy)} L{f(x2)},{f(yy)}" stroke="#e9dcb8" stroke-width="7" stroke-linecap="round"/>'
                         f'<path d="M{x1},{f(yy-1.5)} L{f(x2)},{f(yy-1.5)}" stroke="#fff8e6" stroke-width="2" stroke-linecap="round" opacity=".8"/>'
                         f'<path d="M{x1},{f(yy+3.2)} L{f(x2)},{f(yy+3.2)}" stroke="#b9a678" stroke-width="1"/>')
                # bucle paranodal (cada lámina termina pegada al axón)
                xb = x2
                b.append(f'<circle cx="{f(xb)}" cy="{f(yy)}" r="4.2" fill="#f0e4c4" stroke="#b9a678" stroke-width=".8"/>')
    # canales de Na+ en el nodo (rojos) y de K+ bajo la mielina, a los lados (azules)
    rnd = random.Random(3)
    for k in range(9):
        x = xn1 + 4 + (k % 3) * 14 + rnd.uniform(-1, 1)
        for sg in (-1, 1):
            yy = y + sg * (ra - 4 - (k // 3) * 2.5)
            b.append(esfera(x, yy, 3.6, 'pos'))
    for xk in (xn1 - 60, xn1 - 40, xn2 + 40, xn2 + 60):
        for sg in (-1, 1):
            b.append(esfera(xk, y + sg * (ra - 3), 3.6, 'neg'))
    # rótulos
    b.append(llamada(xn1 + 18, y - ra + 2, 420, 22, ['Nodo de Ranvier (1–2 µm):', 'axón al descubierto, lleno de canales de Na⁺ VD'], color=ROJ, size=10))
    b.append(llamada(xn1 - 50, y + ra - 3, 150, 286, ['Canales de K⁺ VD: debajo de la mielina,', 'a los lados del nodo (no en el nodo)'], color=AZ, size=10))
    b.append(llamada(140, y - 70, 70, 22, ['Internodo (1–2 mm): muchas vueltas', 'de membrana de la célula glial'], color='#8a6d3b', size=10))
    b.append(llamada(xn2 + 6, y + 60, 520, 286, ['Cada lámina acaba pegada al axón', 'junto al nodo (bucles paranodales)'], color='#8a6d3b', size=10))
    b.append(sub(350, 325, 'El nodo, unas 1000 veces más corto que el internodo (el dibujo no está a escala)', '#444', 9.5, 700))
    return SVG(700, 335, ''.join(b))

# ------------------------------------------------------------------ capacidad: placas juntas o separadas
def fig_capacidad3d():
    b = []
    def placa(x, y, w, d, col, signo):
        s = (f'<path d="M{x},{y} l{w},0 l{d*0.6},{-d*0.4} l{-w},0 Z" fill="{col}" stroke="#333" stroke-width=".6"/>'
             f'<path d="M{x},{y} l{w},0 l0,5 l{-w},0 Z" fill="{col}" opacity=".7"/>')
        for k in range(5):
            s += esfera(x + 16 + k * (w - 20) / 4 + d * 0.2, y - d * 0.2, 4.6, 'pos' if signo == '+' else 'neg', signo=signo)
        return s
    paneles = [(20, 'Membrana desnuda', 22, 'd pequeña → C grande', 'ΔV pequeño', 6),
               (360, 'Con mielina', 120, 'd grande → C pequeña', 'las mismas cargas: ΔV grande', 0)]
    for x0, tit, d, t1, t2, extra in paneles:
        b.append(sub(x0 + 150, 22, tit, '#222', 12, 700))
        ytop = 70
        b.append(placa(x0 + 60, ytop + 20, 180, 40, '#f2b6a8', '+'))
        if d > 30:
            for k in range(6):
                yy = ytop + 34 + k * 17
                b.append(f'<path d="M{x0+60},{yy} l180,0 l24,-16 l-180,0 Z" fill="#efe2bd" stroke="#b9a678" stroke-width=".6"/>')
        b.append(placa(x0 + 60, ytop + 40 + d, 180, 40, '#a9c4e6', '−'))
        yb = ytop + 40 + d
        b.append(f'<path d="M{x0+40},{ytop+20} L{x0+40},{yb}" stroke="#555" stroke-width="1.2"/>'
                 + sub(x0 + 30, (ytop + 20 + yb) / 2 + 4, 'd', '#222', 12, 700))
        b.append(sub(x0 + 150, 250, t1, '#333', 10.5, 700) + sub(x0 + 150, 266, t2, ROJ, 10, 700))
    b.append(sub(340, 292, 'La carga que entra por los canales de Na⁺ VD es la misma; con la capacidad pequeña, el voltaje cambia mucho más', '#444', 9.5, 700))
    return SVG(680, 300, ''.join(b))

# ------------------------------------------------------------------ por qué surgió la mielina: el espacio
def fig_espacio3d():
    b = []
    # axón gigante de calamar, como cilindro grueso visto en perspectiva
    b.append(sombra(170, 262, 120, 10))
    b.append(cilindro_h(40, 150, 200, 100, 'dend', tapa=True))
    b.append(sub(150, 24, 'Axón gigante de calamar', '#222', 11.5, 700))
    b.append(sub(150, 284, '≈ 800 µm de diámetro, ≈ 20 m/s', '#555', 10))
    # haz de fibras mielínicas finas en la misma sección
    rnd = random.Random(5)
    cx0, cy0 = 470, 150
    pos = []
    for i in range(-4, 5):
        for j in range(-4, 5):
            x, y = cx0 + i * 21 + (j % 2) * 10, cy0 + j * 19
            if math.hypot(x - cx0, y - cy0) < 92:
                pos.append((x, y))
    b.append(f'<circle cx="{cx0}" cy="{cy0}" r="100" fill="#f6efe2" stroke="#c9b48a" stroke-dasharray="4,3"/>')
    for x, y in sorted(pos, key=lambda p: p[1]):
        b.append(cilindro_h(x - 3, y, 16, 8.5, 'mielina', tapa=False))
        b.append(f'<ellipse cx="{f(x+13)}" cy="{f(y)}" rx="3.2" ry="8.5" fill="#efe2bd" stroke="#b9a678" stroke-width=".6"/>'
                 f'<ellipse cx="{f(x+13)}" cy="{f(y)}" rx="1.4" ry="3.6" fill="url(#v_dend)"/>')
    b.append(sub(470, 24, 'Fibras mielínicas finas en el mismo espacio', '#222', 11.5, 700))
    b.append(sub(470, 284, f'{len(pos)} fibras de ≈ 4 µm (dibujadas mucho más grandes), ≈ 20 m/s cada una', '#555', 10))
    b.append(sub(330, 304, 'Para escapar con un músculo basta un axón enorme; para manejar 50 músculos, el nervio sería gigantesco', '#444', 9.5, 700))
    return SVG(660, 312, ''.join(b))
