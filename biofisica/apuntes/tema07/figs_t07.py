"""Figuras 3D del Tema 7 (canales iónicos). Las mete ins_t07.py en tema07_apuntes.html."""
import sys, math
sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/herramientas')
sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema11')
from dibujos3d import *
from figs_t11 import SVG, llamada, canal_vd, tira_membrana, AZ, MOR, NAR, VER, ROJ, GRI

def actina(x1, x2, y, r=5.5):
    """Filamento de actina (citoesqueleto): dos hileras de monómeros enrolladas."""
    s = []
    n = int((x2 - x1) / (r * 1.5))
    for hoja in (0, 1):
        for i in range(n):
            x = x1 + i * r * 1.5 + hoja * r * 0.75
            yy = y + (r * 0.55 if (i + hoja) % 2 else -r * 0.55)
            s.append(esfera(x, yy, r, 'an' if hoja else 'pos', borde=True))
    return ''.join(s)

def fig_estructura_canal():
    """Canal de Na+ voltaje-dependiente (cerrado) cortado por la mitad, en su membrana, anclado al citoesqueleto."""
    b = []
    b.append('<rect x="5" y="5" width="650" height="430" rx="10" fill="#fffdf9" stroke="#e2d6c4"/>')
    e, px, py = tira_membrana(30, 200, 380, 170, 112, 190, semilla=6)
    e.add(190, -30, 0, canal_vd(px, py, 170, 112, 'protNa', 'cerrado', False, 'Na', 3))
    b.append(e.svg())
    top, bot = py - 85, py + 85
    for sg in (-1, 1):
        for k in range(2):
            b.append(esfera(px + sg * 10, top + 18 + k * 10, 3.8, 'neg', signo='−'))
    b.append(ion_hidratado(px, top - 30, 5.5, 'Na', 6))
    b.append(rotulo(22, 40, 'FUERA', 10, 'start', GRI, 700) + rotulo(22, 322, 'DENTRO', 10, 'start', GRI, 700))
    ax = px + 34
    b.append(tubo(f'M{f(ax)},{f(bot+2)} C{f(ax+14)},{f(bot+36)} {f(ax-34)},{f(bot+56)} {f(ax-22)},{f(bot+92)}', 6.5, 'protK2'))
    b.append(actina(25, 640, bot + 104))
    X = 470
    b.append(llamada(px + 8, top - 26, X, 40, ['Na⁺ hidratado', '(llega con su capa de agua)'], 'start', '#9a6a08', 10.5))
    b.append(llamada(px + 10, top + 24, X, 82, ['filtro de selectividad', '(cargas − que atraen al catión;', 'aquí el ion suelta el agua)'], 'start', AZ, 10.5))
    b.append(llamada(px, py - 10, X, 140, ['poro acuoso', '(lleno de agua)'], 'start', '#1d6fa5', 10.5))
    b.append(llamada(px + 70, py + 15, X, 186, ['sensor de voltaje', '(hélice S4 con cargas +)'], 'start', ROJ, 10.5))
    b.append(llamada(px + 2, bot - 6, X, 236, ['compuerta', '(las hélices S6 se cruzan', 'y cierran el poro)'], 'start', NAR, 10.5))
    b.append(llamada(ax - 10, bot + 60, X, bot + 46, ['proteína de anclaje', '(sujeta el canal)'], 'start', '#7a4a2a', 10.5))
    b.append(rotulo(330, bot + 132, 'citoesqueleto (filamento de actina)', 10, 'middle', '#555', 700))
    yb1, yb2 = py - 57, py + 57
    xs = 20
    b.append(linea(xs, yb1, xs, yb2, '#333', 1) + linea(xs - 4, yb1, xs + 4, yb1, '#333', 1) + linea(xs - 4, yb2, xs + 4, yb2, '#333', 1))
    b.append(f'<text x="{xs-4}" y="{py}" font-size="9.5" font-weight="700" text-anchor="middle" transform="rotate(-90 {xs-4} {py})">bicapa ≈ 5 nm</text>')
    return SVG(660, 440, ''.join(b))

if __name__ == '__main__':
    open('/tmp/claude-0/s/784312452997/scratchpad/t14/t07.html', 'w').write('<html><body style="width:720px;font-family:Carlito">' + fig_estructura_canal() + '</body></html>')
