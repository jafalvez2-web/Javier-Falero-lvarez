"""Figuras 3D del Tema 8 (energética del transporte). Las mete ins_t08.py."""
import sys, math, random
sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/herramientas')
sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema11')
sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema14')
sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema07')
from dibujos3d import *
from figs_t11 import llamada, bicapa_arco, AZ, MOR, NAR, VER, ROJ, GRI
from figs_t14 import SVG, blob, pill, lig, mem, celula, COL
from figs_t07b import canal_simple

TIT = '#222'

def tit(x, y, t, col=TIT, size=11.5):
    return rotulo(x, y, t, size, 'middle', col, 700)

def sub(x, y, t, col='#555', size=9.5, peso=400):
    return rotulo(x, y, t, size, 'middle', col, peso)

# ------------------------------------------------------------------ piezas
def hp(x, y, r=5):
    return esfera(x, y, r, 'pos', txt='H', tsize=r * 1.15)

def glu(x, y, r=7.5):
    pts = ' '.join(f'{f(x + r * math.cos(math.radians(30 + 60 * k)))},{f(y + r * .8 * math.sin(math.radians(30 + 60 * k)))}' for k in range(6))
    return (sombra(x + 1, y + r * .9, r * .8, r * .2) +
            f'<polygon points="{pts}" fill="url(#g_gam)" stroke="#4d7a1c" stroke-width="1"/>' +
            f'<circle cx="{f(x+r*.55)}" cy="{f(y-r*.4)}" r="{f(r*.22)}" fill="url(#s_O)"/>')

def hco3(x, y, r=6):
    return esfera(x, y, r, 'an', txt='HCO₃', tsize=r * .62)

def ionl(x, y, tipo, r=6):
    if tipo == 'H':
        return hp(x, y, r * .85)
    if tipo == 'glu':
        return glu(x, y, r * 1.2)
    if tipo == 'HCO3':
        return hco3(x, y, r * 1.1)
    return ion(x, y, r, tipo)

def haz(cx, cy, alto, ancho, col, abierta=None):
    """Dominio de membrana de un transportador: 6 hélices en dos mitades.
    abierta: 'fuera' (V hacia arriba), 'dentro' (V hacia abajo) o None (cerrado)."""
    top, bot = cy - alto / 2, cy + alto / 2
    c = CILINDROS[col]
    s = (f'<rect x="{f(cx-ancho*.36)}" y="{f(top+4)}" width="{f(ancho*.72)}" height="{f(alto-8)}" rx="8" fill="{c[1]}"/>'
         f'<rect x="{f(cx-ancho*.36)}" y="{f(top+4)}" width="{f(ancho*.72)}" height="{f(alto-8)}" rx="8" fill="#000" opacity=".35"/>')
    ab = ancho * .2
    if abierta == 'fuera':
        s += f'<path d="M{f(cx-ab)},{f(top)} L{f(cx+ab)},{f(top)} L{f(cx)},{f(cy+alto*.05)} Z" fill="url(#agua)"/>'
    elif abierta == 'dentro':
        s += f'<path d="M{f(cx-ab)},{f(bot)} L{f(cx+ab)},{f(bot)} L{f(cx)},{f(cy-alto*.05)} Z" fill="url(#agua)"/>'
    for sg in (-1, 1):
        for j in range(3):
            d = ancho * (0.1 + 0.11 * j)
            xt = cx + sg * (d + (ab if abierta == 'fuera' else 0) * (1 - j * .25))
            xb = cx + sg * (d + (ab if abierta == 'dentro' else 0) * (1 - j * .25))
            s += helice(xt, top + j * 3, xb, bot - j * 3, ancho * .14, col)
    return s

def cabeza(cx, y, esc=1.0, arriba=False, fosfo=False, atp=False, adp=False):
    """Dominios citosólicos de una bomba de tipo P: A (actuador), P (fosforilación) y N (nucleótido)."""
    k = -1 if arriba else 1
    s = ''
    s += tubo(f'M{f(cx-8*esc)},{f(y)} L{f(cx-10*esc)},{f(y+k*12*esc)}', 7 * esc, 'protNa')
    s += tubo(f'M{f(cx+8*esc)},{f(y)} L{f(cx+10*esc)},{f(y+k*12*esc)}', 7 * esc, 'protNa')
    s += blob(cx - 22 * esc, y + k * 26 * esc, 17 * esc, 14 * esc, 'pka', 'A', 10 * esc, sombra_=False)
    s += blob(cx + 4 * esc, y + k * 30 * esc, 17 * esc, 15 * esc, 'pkc', 'P', 10 * esc, sombra_=False)
    s += blob(cx + 26 * esc, y + k * 50 * esc, 18 * esc, 15 * esc, 'plc', 'N', 10 * esc, sombra_=False)
    if fosfo:
        s += esfera(cx + 4 * esc, y + k * 15 * esc, 6 * esc, 'Na', txt='P', tsize=7 * esc)
    if atp:
        s += pill(cx + 30 * esc, y + k * 72 * esc, 'ATP', '#c0392b', 8 * esc)
    if adp:
        s += pill(cx + 46 * esc, y + k * 74 * esc, 'ADP', '#a07a50', 8 * esc)
    return s

def bomba(cx, cy, alto, ancho, col='protNa', abierta='dentro', arriba=False, fosfo=False, atp=False, adp=False, esc=1.0):
    bot = cy - alto / 2 if arriba else cy + alto / 2
    return haz(cx, cy, alto, ancho, col, abierta) + cabeza(cx, bot, esc, arriba, fosfo, atp, adp)

def membrana(x0, y0, W, prots, alto=110, semilla=3, cargas=None, cab='cab'):
    """Membrana en perspectiva con varias proteínas. prots: [(x, ancho, fn(px,py) o None)]. Devuelve (svg, [(px,py)])."""
    e = Escena(x0, y0, k=.5, kz=.4)
    e.membrana(W, 26, h=alto * .33, r=6, huecos=[(x, 6, w * .62) for x, w, _ in prots], semilla=semilla, cargas=cargas, cab=cab, cab_inf=cab)
    pos = []
    for x, w, fn in prots:
        px, py = e.P(x, 6, 0)
        pos.append((px, py))
        if fn:
            e.add(x, -30, 0, fn(px, py))
    return e.svg(), pos

def fl(x1, y1, x2, y2, col, w=3):
    return flecha([(x1, y1), (x2, y2)], w, col)

def barra3d(x, ybase, w, h, col, txt='', d=9, tc='#fff'):
    c = CILINDROS[col]
    s = f'<rect x="{f(x)}" y="{f(ybase-h)}" width="{f(w)}" height="{f(h)}" fill="url(#c_{col})" stroke="{c[0]}" stroke-width=".6"/>'
    s += f'<polygon points="{f(x)},{f(ybase-h)} {f(x+w)},{f(ybase-h)} {f(x+w+d)},{f(ybase-h-d*.7)} {f(x+d)},{f(ybase-h-d*.7)}" fill="{c[2]}" stroke="{c[0]}" stroke-width=".6"/>'
    s += f'<polygon points="{f(x+w)},{f(ybase-h)} {f(x+w+d)},{f(ybase-h-d*.7)} {f(x+w+d)},{f(ybase-d*.7)} {f(x+w)},{f(ybase)}" fill="{c[0]}" opacity=".85"/>'
    if txt:
        s += rotulo(x + w / 2, ybase - h / 2 + 4, txt, 10, 'middle', tc, 700)
    return s

def nube(x0, y0, w, h, tipo, n, semilla, r=5):
    rnd = random.Random(semilla)
    return ''.join(ionl(x0 + rnd.uniform(0, w), y0 + rnd.uniform(0, h), tipo, r) for _ in range(n))

# ====================================================================== F1. dos contribuciones
def fig_dos_partes():
    b = []
    b.append(tit(110, 18, 'Parte QUÍMICA', NAR) + sub(110, 32, 'diferencia de concentración'))
    sv, (p,) = membrana(10, 150, 190, [(95, 1, None)], 100, 3)
    b.append(sv)
    b.append(nube(20, 50, 180, 50, 'Na', 16, 1))
    b.append(nube(25, 205, 170, 30, 'Na', 3, 2))
    b.append(fl(110, 70, 110, 225, NAR, 3.4))
    b.append(sub(110, 262, 'RT ln ([C]₂ / [C]₁)', NAR, 10.5, 700))
    b.append(tit(330, 18, 'Parte ELÉCTRICA', AZ) + sub(330, 32, 'el ion tiene carga'))
    sv, _ = membrana(230, 150, 190, [(95, 1, None)], 100, 5, cargas=(9, 9))
    b.append(sv)
    b.append(ion(330, 62, 7, 'Na'))
    b.append(fl(345, 70, 345, 225, AZ, 3.4))
    b.append(sub(330, 262, 'zF (V₂ − V₁)', AZ, 10.5, 700))
    b.append(tit(560, 18, 'Se SUMAN') + sub(560, 32, 'son independientes'))
    b.append(barra3d(520, 235, 60, 90, 'protNa', 'química', 12))
    b.append(barra3d(520, 145, 60, 55, 'protG', 'eléctrica', 12))
    b.append(linea(592, 82, 620, 82, '#333', 1) + sub(626, 86, 'ΔG total', '#222', 10, 700).replace('middle', 'start'))
    b.append(sub(560, 262, 'si no tiene carga: solo química'))
    return SVG(660, 275, ''.join(b))

# ====================================================================== F2. regla de los signos
def fig_signos():
    b = []
    casos = [('Entra un +', 'Na', 'in', '(+1)(−60) < 0', True), ('Sale un +', 'Na', 'out', '(+1)(+60) > 0', False),
             ('Entra un −', 'Cl', 'in', '(−1)(−60) > 0', False), ('Sale un −', 'Cl', 'out', '(−1)(+60) < 0', True)]
    for k, (t, it, sen, cuenta, esp) in enumerate(casos):
        x0, y0 = (k % 2) * 330, (k // 2) * 205
        b.append(tit(x0 + 165, y0 + 16, t, ROJ if it == 'Na' else VER))
        sv, _ = membrana(x0 + 8, y0 + 105, 190, [(95, 1, None)], 84, 10 + k, cargas=(8, 8))
        b.append(sv)
        b.append(sub(x0 + 14, y0 + 40, 'fuera 0 mV', '#777', 9, 700).replace('middle', 'start'))
        b.append(sub(x0 + 14, y0 + 175, 'dentro −60 mV', '#777', 9, 700).replace('middle', 'start'))
        y1, y2 = (y0 + 45, y0 + 160) if sen == 'in' else (y0 + 160, y0 + 45)
        b.append(ion(x0 + 112, y1 - (6 if sen == 'in' else -6), 7, it))
        b.append(fl(x0 + 128, y1, x0 + 128, y2, ROJ if it == 'Na' else VER, 3))
        dv = '−60 − 0 = −60' if sen == 'in' else '0 − (−60) = +60'
        b.append(rotulo(x0 + 232, y0 + 70, 'V₂ − V₁', 10, 'start', '#333', 700))
        b.append(rotulo(x0 + 232, y0 + 86, dv, 10, 'start', '#333'))
        b.append(rotulo(x0 + 232, y0 + 108, 'z · ΔV', 10, 'start', '#333', 700))
        b.append(rotulo(x0 + 232, y0 + 124, cuenta, 10, 'start', '#333'))
        b.append(rotulo(x0 + 232, y0 + 150, 'espontáneo: aporta' if esp else 'cuesta: hay que ponerla', 10, 'start', VER if esp else ROJ, 700))
    return SVG(660, 400, ''.join(b))

# ====================================================================== F3. eritrocito
def eritrocito(cx, cy, rx, ry):
    s = sombra(cx + 8, cy + ry + 10, rx * .9, ry * .25)
    s += (f'<radialGradient id="g_eri" cx=".45" cy=".4" r=".7"><stop offset="0" stop-color="#ff9a8a"/><stop offset=".6" stop-color="#d93a2b"/><stop offset="1" stop-color="#7a1010"/></radialGradient>'
          f'<radialGradient id="g_eri2" cx=".5" cy=".5" r=".6"><stop offset="0" stop-color="#a81e14"/><stop offset="1" stop-color="#e8564a"/></radialGradient>')
    s += f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="url(#g_eri)" stroke="#6a0d0d" stroke-width="1.2"/>'
    s += f'<ellipse cx="{f(cx+4)}" cy="{f(cy+3)}" rx="{f(rx*.5)}" ry="{f(ry*.45)}" fill="url(#g_eri2)" opacity=".85"/>'
    s += f'<ellipse cx="{f(cx-rx*.35)}" cy="{f(cy-ry*.55)}" rx="{f(rx*.3)}" ry="{f(ry*.12)}" fill="#fff" opacity=".25"/>'
    return s

def fig_eritrocito():
    b = [tit(190, 18, 'Sacar Na⁺ de un glóbulo rojo')]
    b.append(eritrocito(190, 150, 150, 80))
    b.append(nube(30, 30, 330, 30, 'Na', 12, 4, 6) + nube(20, 245, 340, 25, 'Na', 9, 5, 6))
    b.append(ion(170, 150, 6, 'Na') + ion(215, 165, 6, 'Na'))
    for k in range(5):
        a = math.radians(200 + k * 30)
        b.append(esfera(190 + 120 * math.cos(a), 150 + 58 * math.sin(a), 4.5, 'neg', signo='−'))
    b.append(sub(190, 135, '[Na⁺]ᵢ = 10 mM', '#fff', 10.5, 700))
    b.append(sub(190, 195, 'interior −10 mV (ΔV = 0,01 V)', '#fff', 9.5, 700))
    b.append(fl(258, 118, 318, 58, NAR, 3.4))
    b.append(sub(340, 48, '[Na⁺]ₑ = 140 mM', NAR, 10.5, 700))
    # barras
    b.append(tit(530, 18, 'Lo que cuesta (kJ/mol)'))
    b.append(barra3d(470, 250, 70, 175, 'protNa', '+6,80', 12))
    b.append(barra3d(470, 75, 70, 22, 'protG', '+0,97', 12))
    b.append(rotulo(555, 60, 'eléctrica', 10, 'start', AZ, 700) + rotulo(555, 73, '1 · 96 500 · 0,01', 9, 'start', '#555'))
    b.append(rotulo(555, 160, 'química', 10, 'start', NAR, 700) + rotulo(555, 173, '2577 · ln 14', 9, 'start', '#555'))
    b.append(sub(510, 275, 'ΔG = +7,76 kJ/mol', ROJ, 11.5, 700))
    return SVG(660, 285, ''.join(b))

# ====================================================================== F5. primario y secundario
def fig_primario_secundario():
    b = [rotulo(140, 18, '1 · PRIMARIO: la bomba gasta ATP', 11.5, 'middle', NAR, 700),
         rotulo(480, 18, '2 · SECUNDARIO: gasta el gradiente de Na⁺', 11.5, 'middle', VER, 700)]
    sv, pos = membrana(10, 130, 620, [(120, 80, lambda x, y: bomba(x, y, 110, 80, 'protK2', 'dentro', atp=True, adp=True)),
                                      (390, 70, lambda x, y: haz(x, y, 110, 70, 'protK', 'fuera')),
                                      (530, 70, lambda x, y: haz(x, y, 110, 70, 'protCl', 'dentro'))], 110, 7)
    b.append(sv)
    (x1, y1), (x2, y2), (x3, y3) = pos
    b.append(ion(x1 - 6, y1 + 30, 6, 'Na') + fl(x1 - 52, y1 + 50, x1 - 52, y1 - 75, NAR, 3))
    b.append(sub(x1 - 52, y1 - 82, '3 Na⁺', NAR, 10, 700))
    b.append(nube(x1 + 100, y1 - 100, 120, 30, 'Na', 9, 8))
    b.append(sub(x1 + 160, y1 - 108, 'mucho Na⁺ fuera', NAR, 9.5, 700))
    b.append(fl(x1 + 150, y1 - 50, x1 + 150, y1 + 60, '#c9a23e', 6))
    b.append(sub(x1 + 150, y1 + 78, 'gradiente de Na⁺', '#9a6a08', 9.5, 700))
    b.append(ion(x2 - 10, y2 - 85, 6, 'Na') + glu(x2 + 14, y2 - 85) + fl(x2 - 44, y2 - 70, x2 - 44, y2 + 60, MOR, 3))
    b.append(sub(x2, y2 + 112, 'simporte: mismo sentido', MOR, 10, 700))
    b.append(ion(x3 - 10, y3 - 85, 6, 'Na') + fl(x3 - 44, y3 - 70, x3 - 44, y3 + 60, VER, 3))
    b.append(ion(x3 + 12, y3 + 85, 6, 'Ca') + fl(x3 + 50, y3 + 60, x3 + 50, y3 - 70, VER, 3))
    b.append(sub(x3, y3 + 112, 'antiporte: sentidos contrarios', VER, 10, 700))
    b.append(sub(330, 288, 'el Na⁺ baja a favor de su gradiente y «arrastra» a la otra molécula en contra', '#333', 10, 700))
    return SVG(660, 300, ''.join(b))

# ====================================================================== F6. bomba, cotransportador, intercambiador
def fig_tres_tipos():
    b = []
    datos = [('BOMBA', 'bomba Na⁺/K⁺ ATPasa', NAR), ('COTRANSPORTADOR', 'cotransportador SGLT1', MOR), ('INTERCAMBIADOR', 'intercambiador Na⁺/Ca²⁺ (NCX)', VER)]
    for j, (t, n, col) in enumerate(datos):
        x0 = j * 220
        b.append(tit(x0 + 110, 16, t, col) + sub(x0 + 110, 31, n, '#555', 9.5, 700))
        if j == 0:
            fn = lambda x, y: bomba(x, y, 110, 78, 'protK2', 'dentro', atp=True, adp=True, esc=.85)
        elif j == 1:
            fn = lambda x, y: haz(x, y, 110, 72, 'protK', 'fuera')
        else:
            fn = lambda x, y: haz(x, y, 110, 72, 'protCl', 'dentro')
        sv, ((px, py),) = membrana(x0 + 10, 165, 180, [(85, 76, fn)], 110, 20 + j)
        b.append(sv)
        if j == 0:
            b.append(ion(px - 52, py + 70, 6, 'Na') + fl(px - 52, py + 55, px - 52, py - 75, NAR, 3) + sub(px - 52, py - 82, '3 Na⁺', NAR, 10, 700))
            b.append(ion(px + 56, py - 80, 6, 'K') + fl(px + 56, py - 68, px + 56, py + 40, MOR, 3) + sub(px + 72, py + 52, '2 K⁺', MOR, 10, 700))
            pie = ['rompe ATP: activo PRIMARIO', 'la energía sale del ATP', '(es lo que CREA el gradiente de Na⁺)']
        elif j == 1:
            b.append(ion(px - 14, py - 85, 6, 'Na') + ion(px - 2, py - 92, 6, 'Na') + glu(px + 18, py - 86))
            b.append(fl(px - 50, py - 70, px - 50, py + 60, MOR, 3) + sub(px + 52, py - 70, '2 Na⁺ +', MOR, 10, 700) + sub(px + 52, py - 57, 'glucosa', MOR, 10, 700))
            pie = ['no rompe ATP · MISMO sentido', 'la energía sale de la bajada del Na⁺', '(GASTA el gradiente de Na⁺)']
        else:
            b.append(ion(px - 10, py - 85, 6, 'Na') + fl(px - 50, py - 70, px - 50, py + 60, VER, 3) + sub(px + 46, py - 92, '3 Na⁺ entran', NAR, 10, 700))
            b.append(ion(px + 10, py + 88, 6, 'Ca') + fl(px + 54, py + 60, px + 54, py - 70, VER, 3) + sub(px + 10, py + 106, '1 Ca²⁺ sale', '#1b6f87', 10, 700))
            pie = ['no rompe ATP · sentidos CONTRARIOS', 'la energía sale de la bajada del Na⁺', '(GASTA el gradiente de Na⁺)']
        for i, t2 in enumerate(pie):
            b.append(sub(x0 + 110, 318 + i * 14, t2, col if i == 0 else '#555', 9.5, 700 if i == 0 else 400))
    return SVG(660, 362, ''.join(b))

# ====================================================================== F7. dónde está cada ATPasa
def mini_bomba(x, y, ang, col, esc=.55):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(ang)}) scale({esc})">' + haz(0, 0, 60, 46, col, None) + '</g>'

def organulo(cx, cy, r, fill, cab='cab'):
    return (f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="{fill}"/>' + bicapa_arco(cx, cy, r, 0, 360, 2.6, 6, cab=cab))

def fig_celula_atpasas():
    b = []
    cx, cy, rx, ry = 330, 185, 290, 150
    b.append(sombra(cx + 10, cy + ry + 6, rx * .9, 14))
    b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#g_cel)" stroke="#9cbbe6" stroke-width="9"/>')
    b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="#3f67a8" stroke-width="1.2" stroke-dasharray="2,3"/>')
    # retículo
    b.append('<path d="M120,250 C110,200 170,180 200,210 C230,240 260,190 300,210 C340,230 330,290 280,285 C240,282 230,260 200,270 C160,285 128,290 120,250 Z" fill="url(#g_re)" stroke="#c98a8a" stroke-width="6" opacity=".95"/>')
    b.append(sub(220, 252, 'retículo', '#8a3b3b', 10.5, 700))
    b.append(organulo(470, 230, 38, '#e9f3ff'))
    b.append(sub(470, 234, 'vesícula', '#28568f', 10, 700))
    b.append(organulo(510, 120, 30, '#ffe9e0', 'cab2'))
    b.append(sub(510, 124, 'lisosoma', '#94365c', 9.5, 700))
    # bombas
    b.append(mini_bomba(cx - 120, cy - ry + 12, 0, 'protK2'))
    b.append(llamada(cx - 120, cy - ry - 4, cx - 124, 18, 'bomba Na⁺/K⁺ ATPasa (todas las células)', 'end', NAR, 10))
    b.append(mini_bomba(cx + 90, cy - ry + 10, 0, 'protCl'))
    b.append(llamada(cx + 90, cy - ry - 4, cx + 150, 18, 'PMCA: saca Ca²⁺ de la célula', 'start', VER, 10))
    b.append(mini_bomba(205, 196, 0, 'protCl', .45))
    b.append(llamada(205, 186, 150, 140, ['SERCA: mete Ca²⁺', 'en el retículo'], 'end', VER, 10))
    b.append(mini_bomba(470, 192, 0, 'protG', .45) + mini_bomba(510, 90, 0, 'protG', .4))
    b.append(llamada(498, 200, 560, 260, ['ATPasa de H⁺ vesicular', '(vesículas y lisosomas)'], 'start', AZ, 10))
    b.append(mini_bomba(cx + rx - 8, cy + 20, 90, 'protK'))
    b.append(llamada(cx + rx - 4, cy + 28, cx + rx - 30, cy + ry + 28, 'ATPasa K⁺/H⁺ (solo en el estómago)', 'end', MOR, 10))
    return SVG(660, 375, ''.join(b))

# ====================================================================== F8. fugas y bomba
def fig_fugas():
    b = []
    sv, pos = membrana(10, 145, 620, [(110, 72, lambda x, y: canal_simple(x, y, 110, 72, 'protK', True, 'K', 3)),
                                      (300, 72, lambda x, y: canal_simple(x, y, 110, 72, 'protNa', True, 'Na', 3)),
                                      (500, 80, lambda x, y: bomba(x, y, 110, 80, 'protK2', 'dentro', atp=True, adp=True))], 110, 9)
    b.append(sv)
    (a, ay), (c, cy), (d, dy) = pos
    b.append(fl(a + 52, ay + 55, a + 52, ay - 70, MOR, 3) + tit(a, 20, 'canal de K⁺: sale K⁺', MOR, 11))
    b.append(fl(c - 52, cy - 70, c - 52, cy + 55, NAR, 3) + tit(c, 20, 'canal de Na⁺: entra Na⁺', NAR, 11))
    b.append(tit(d, 20, 'la bomba lo devuelve todo', '#6b4a05', 11))
    b.append(ion(d - 58, dy + 66, 6, 'Na') + fl(d - 58, dy + 52, d - 58, dy - 75, NAR, 3) + sub(d - 58, dy - 82, '3 Na⁺ fuera', NAR, 9.5, 700))
    b.append(ion(d + 62, dy - 84, 6, 'K') + fl(d + 62, dy - 70, d + 62, dy + 40, MOR, 3) + sub(d + 78, dy + 52, '2 K⁺ dentro', MOR, 9.5, 700))
    b.append(sub(330, 285, 'En reposo ni el K⁺ ni el Na⁺ están en equilibrio: las fugas no paran nunca y la bomba tiene que funcionar siempre', '#333', 10, 700))
    return SVG(660, 298, ''.join(b))

# ====================================================================== F9. estructura de la Na/K ATPasa
def azucar(x, y, n=6, semilla=1):
    rnd = random.Random(semilla)
    s, pts = '', [(x, y)]
    for k in range(n):
        px, py = pts[rnd.randrange(len(pts))]
        nx, ny = px + rnd.uniform(-10, 10), py - rnd.uniform(6, 11)
        s += linea(px, py, nx, ny, '#4d7a1c', 1.4)
        pts.append((nx, ny))
    for px, py in pts[1:]:
        s += glu(px, py, 4.5)
    return s

def fig_estructura_nak():
    b = []
    def alfa(x, y):
        s = ''
        xs = [x - 70 + 15.5 * i for i in range(10)]
        for i, xx in enumerate(xs):
            s += helice(xx, y - 52, xx + (3 if i % 2 else -3), y + 52, 13, 'protNa')
        s += tubo(f'M{f(x-15)},{f(y+52)} C{f(x-15)},{f(y+80)} {f(x+10)},{f(y+80)} {f(x+10)},{f(y+52)}', 7, 'protNa')
        s += cabeza(x - 6, y + 56, 1.35, fosfo=False, atp=True)
        return s
    def beta(x, y):
        s = helice(x, y - 52, x, y + 52, 14, 'protCl')
        s += f'<ellipse cx="{f(x)}" cy="{f(y-72)}" rx="26" ry="20" fill="url(#g_gam)" stroke="#4d7a1c"/>'
        s += azucar(x - 10, y - 88, 6, 3) + azucar(x + 12, y - 86, 5, 7)
        return s
    sv, ((ax, ay), (bx, by)) = membrana(90, 150, 470, [(160, 175, alfa), (330, 40, beta)], 110, 12)
    b.append(sv)
    b.append(tit(ax, 20, 'subunidad α: 10 segmentos, hace el trabajo', '#6b4a05'))
    b.append(rotulo(bx - 34, 62, 'subunidad β', 11.5, 'end', VER, 700))
    b.append(ion(ax - 30, ay - 75, 6, 'K') + ion(ax - 14, ay - 80, 6, 'K'))
    b.append(llamada(ax - 22, ay - 76, 80, 56, ['sitios de K⁺', '(cara externa)'], 'end', MOR, 10))
    for k in range(3):
        b.append(ion(ax - 40 + k * 14, ay + 4, 5.5, 'Na'))
    b.append(llamada(ax - 40, ay + 4, 80, 236, ['sitios de Na⁺', '(dentro de la', 'membrana)'], 'end', NAR, 10))
    b.append(llamada(ax + 34, ay + 124, 470, 290, ['sitio del ATP: dominio N', '(gran bucle intracelular)'], 'start', '#28568f', 10))
    b.append(llamada(ax + 10, ay + 96, 470, 236, ['aspartato que se fosforila:', 'dominio P'], 'start', '#8a6416', 10))
    b.append(llamada(bx + 24, by - 76, 470, 30, ['1 segmento, muy glicosilada:', 'acompaña a α a la membrana'], 'start', VER, 10))
    b.append(rotulo(92, 92, 'FUERA', 9.5, 'start', GRI, 700) + rotulo(92, 200, 'DENTRO', 9.5, 'start', GRI, 700))
    return SVG(660, 320, ''.join(b))

# ====================================================================== F10. electrogénica
def fig_electrogenica():
    b = [tit(165, 18, 'Bomba Na⁺/K⁺ ATPasa: ELECTROGÉNICA', ROJ), tit(495, 18, 'Intercambiador Cl⁻/HCO₃⁻: NO', VER)]
    sv, ((p, py),) = membrana(10, 140, 280, [(130, 80, lambda x, y: bomba(x, y, 110, 80, 'protK2', 'dentro', atp=True, esc=.85))], 110, 14)
    b.append(sv)
    for k in range(3):
        b.append(ion(p - 70 + k * 15, py - 80, 6, 'Na'))
    b.append(fl(p - 55, py + 55, p - 55, py - 70, NAR, 3))
    for k in range(2):
        b.append(ion(p + 60 + k * 15, py + 82, 6, 'K'))
    b.append(fl(p + 62, py - 60, p + 62, py + 60, MOR, 3))
    b.append(sub(165, 268, 'salen 3 +, entran 2 + → sale 1 + neta', '#333', 10, 700))
    b.append(sub(165, 283, 'el interior queda un poco más negativo', '#555', 9.5))
    sv, ((q, qy),) = membrana(345, 140, 280, [(130, 72, lambda x, y: haz(x, y, 110, 72, 'protCl', 'dentro'))], 110, 15)
    b.append(sv)
    b.append(ion(q - 20, qy - 84, 6, 'Cl') + fl(q - 52, qy - 70, q - 52, qy + 60, VER, 3))
    b.append(hco3(q + 22, qy + 86) + fl(q + 56, qy + 60, q + 56, qy - 70, '#9a4520', 3))
    b.append(sub(495, 268, 'entra 1 −, sale 1 − → carga neta 0', '#333', 10, 700))
    b.append(sub(495, 283, 'no cambia el potencial', '#555', 9.5))
    return SVG(660, 295, ''.join(b))

# ====================================================================== F11. ciclo E1/E2
def fig_ciclo():
    b = []
    pasos = [('① E1: abierta al citosol', 'se unen 3 Na⁺ desde dentro'), ('② se fosforila el aspartato', 'el ATP (con Mg²⁺) se rompe'),
             ('③ E2-P: abierta hacia fuera', 'suelta 3 Na⁺ fuera y une 2 K⁺'), ('④ pierde el fosfato: vuelve a E1', 'suelta los 2 K⁺ dentro')]
    sitios = [(0, 0), (330, 0), (330, 265), (0, 265)]
    for k, ((t, s2), (x0, y0)) in enumerate(zip(pasos, sitios)):
        b.append(tit(x0 + 160, y0 + 16, t, '#6b4a05', 11) + sub(x0 + 160, y0 + 30, s2))
        ab = 'dentro' if k in (0, 3) else ('fuera' if k == 2 else None)
        fn = lambda x, y, ab=ab, k=k: bomba(x, y, 100, 76, 'protK2', ab, fosfo=k in (1, 2), atp=k == 0, adp=k == 1, esc=.8)
        sv, ((px, py),) = membrana(x0 + 30, y0 + 125, 240, [(115, 76, fn)], 100, 30 + k)
        b.append(sv)
        if k == 0:
            for i in range(3):
                b.append(ion(px - 8 + i * 8, py + 10 - i * 6, 5, 'Na'))
        if k == 1:
            for i in range(3):
                b.append(ion(px - 8 + i * 8, py - 2 - i * 5, 5, 'Na'))
        if k == 2:
            for i in range(3):
                b.append(ion(px - 60 + i * 13, py - 74, 5.5, 'Na'))
            b.append(fl(px - 30, py - 40, px - 50, py - 64, NAR, 2.4))
            b.append(ion(px - 4, py - 8, 5.5, 'K') + ion(px + 8, py, 5.5, 'K'))
        if k == 3:
            b.append(ion(px - 4, py + 2, 5.5, 'K'))
            b.append(ion(px + 70, py + 72, 5.5, 'K') + ion(px + 84, py + 80, 5.5, 'K'))
            b.append(esfera(px + 64, py + 46, 5, 'Na', txt='P', tsize=6) + sub(px + 64, py + 33, 'Pᵢ', '#8a6416', 9, 700))
    b.append(flecha([(300, 140), (345, 140)], 3.5, '#888'))
    b.append(flecha([(495, 238), (495, 270)], 3.5, '#888'))
    b.append(flecha([(345, 400), (300, 400)], 3.5, '#888'))
    b.append(flecha([(160, 270), (160, 238)], 3.5, '#888'))
    return SVG(660, 520, ''.join(b))

# ====================================================================== F14. digital
def fig_digital():
    b = []
    sv, pos = membrana(10, 110, 620, [(140, 80, lambda x, y: bomba(x, y, 100, 80, 'protK2', None, esc=.8)),
                                      (400, 72, lambda x, y: haz(x, y, 100, 72, 'protCl', 'dentro'))], 100, 40)
    b.append(sv)
    (p, py), (q, qy) = pos
    b.append(lig(p - 4, py - 66, 8))
    b.append(rotulo(p + 12, py - 70, 'digital / ouabaína', 10, 'start', ROJ, 700))
    b.append(rotulo(p - 10, py + 10, '✕', 30, 'middle', ROJ, 700))
    b.append(tit(p, 18, '① bomba Na⁺/K⁺ ATPasa bloqueada', ROJ, 10.5))
    b.append(nube(p + 40, py + 70, 120, 40, 'Na', 9, 41))
    b.append(sub(p + 100, py + 128, '② se acumula Na⁺ dentro', NAR, 10, 700))
    b.append(ion(q - 14, qy - 78, 6, 'Na') + fl(q - 48, qy - 66, q - 48, qy + 30, VER, 2))
    b.append(ion(q + 14, qy + 78, 6, 'Ca') + fl(q + 50, qy + 40, q + 50, qy - 50, VER, 2))
    b.append(tit(q, 18, '③ intercambiador Na⁺/Ca²⁺ (NCX): pierde fuerza', VER, 10.5))
    b.append(nube(q + 70, qy + 66, 140, 46, 'Ca', 12, 42))
    b.append(sub(q + 140, qy + 128, '④ sube el Ca²⁺ dentro', '#1b6f87', 10, 700))
    # retículo y miofilamentos
    b.append(f'<rect x="60" y="270" width="300" height="34" rx="17" fill="url(#g_re)" stroke="#c98a8a" stroke-width="5"/>')
    b.append(sub(210, 291, 'retículo sarcoplásmico: carga más Ca²⁺', '#8a3b3b', 10, 700))
    for k in range(4):
        b.append(cilindro_h(400, 262 + k * 13, 220, 4.2, 'dend', tapa=False))
    b.append(sub(510, 330, '⑤ el corazón se contrae con más fuerza', ROJ, 10.5, 700))
    b.append(rotulo(22, 60, 'FUERA', 9.5, 'start', GRI, 700) + rotulo(22, 165, 'CÉLULA CARDÍACA', 9.5, 'start', GRI, 700))
    return SVG(660, 340, ''.join(b))

# ====================================================================== F16. SERCA y PMCA
def fig_serca_pmca():
    b = [tit(165, 16, 'SERCA (retículo)', VER), tit(495, 16, 'PMCA (membrana plasmática)', VER)]
    sv, ((p, py),) = membrana(10, 140, 280, [(130, 76, lambda x, y: bomba(x, y, 100, 76, 'protCl', 'fuera', arriba=True, atp=True, esc=.8))], 100, 50, cab='cab2')
    b.append(sv)
    b.append(f'<rect x="10" y="{f(py+52)}" width="300" height="40" fill="#fbe3ea" opacity=".7"/>')
    b.append(sub(70, py + 78, 'lumen del retículo', '#94365c', 9.5, 700))
    b.append(rotulo(14, 40, 'citosol', 9.5, 'start', GRI, 700))
    b.append(ion(p - 70, py - 70, 6, 'Ca') + ion(p - 56, py - 76, 6, 'Ca') + fl(p - 60, py - 58, p - 60, py + 60, '#1b6f87', 3))
    b.append(hp(p + 70, py + 74) + hp(p + 82, py + 66) + fl(p + 62, py + 56, p + 62, py - 50, ROJ, 3))
    b.append(sub(165, 268, '2 Ca²⁺ al retículo · 2 H⁺ al citosol', '#333', 10, 700))
    b.append(sub(165, 283, '+4 entran, +2 salen: ELECTROGÉNICA', ROJ, 9.5, 700))
    sv, ((q, qy),) = membrana(345, 140, 280, [(130, 76, lambda x, y: bomba(x, y, 100, 76, 'protCl', 'dentro', atp=True, esc=.8))], 100, 51)
    b.append(sv)
    b.append(rotulo(350, 40, 'FUERA', 9.5, 'start', GRI, 700) + rotulo(350, 245, 'citosol', 9.5, 'start', GRI, 700))
    b.append(ion(q - 56, qy + 70, 6, 'Ca') + fl(q - 56, qy + 56, q - 56, qy - 70, '#1b6f87', 3))
    b.append(hp(q + 62, qy - 80) + hp(q + 76, qy - 74) + fl(q + 64, qy - 64, q + 64, qy + 30, ROJ, 3))
    b.append(blob(q - 92, qy + 80, 20, 14, 'cam', 'CaM', 8))
    b.append(fl(q - 72, qy + 72, q - 40, qy + 64, '#24774f', 2))
    b.append(sub(q - 92, qy + 105, 'calmodulina la activa', '#24774f', 9, 700))
    b.append(sub(495, 268, '1 Ca²⁺ fuera · 2 H⁺ dentro', '#333', 10, 700))
    b.append(sub(495, 283, '+2 sale, +2 entran: ELECTRONEUTRA', VER, 9.5, 700))
    return SVG(660, 295, ''.join(b))

# ====================================================================== F17. fosfolambano
def fig_fosfolambano():
    b = [tit(165, 16, 'Fosfolambano sin fosforilar (reposo)', ROJ, 11), tit(495, 16, 'Fosfolambano fosforilado', VER, 11)]
    for j in range(2):
        x0 = j * 335
        def fn(x, y, j=j):
            s = bomba(x, y, 100, 76, 'protCl', 'fuera' if j else None, arriba=True, atp=True, esc=.8)
            xp = x + (46 if j == 0 else 92)
            s += helice(xp, y - 48, xp, y + 48, 12, 'protK2')
            if j == 0:
                s += tubo(f'M{f(xp)},{f(y-48)} C{f(xp)},{f(y-70)} {f(x+30)},{f(y-80)} {f(x+18)},{f(y-62)}', 6, 'protK2')
            else:
                s += tubo(f'M{f(xp)},{f(y-48)} C{f(xp)},{f(y-70)} {f(xp+20)},{f(y-82)} {f(xp+28)},{f(y-66)}', 6, 'protK2')
                s += esfera(xp + 30, y - 62, 6.5, 'Na', txt='P', tsize=7)
            return s
        sv, ((p, py),) = membrana(x0 + 10, 140, 290, [(120, 110, fn)], 100, 60 + j, cab='cab2')
        b.append(sv)
        b.append(f'<rect x="{x0+10}" y="{f(py+52)}" width="310" height="34" fill="#fbe3ea" opacity=".7"/>')
        b.append(sub(x0 + 70, py + 74, 'retículo', '#94365c', 9.5, 700))
        if j == 0:
            b.append(rotulo(p - 4, py + 8, '✕', 26, 'middle', ROJ, 700))
            b.append(sub(x0 + 165, 268, 'se pega a la SERCA y la FRENA', ROJ, 10, 700))
        else:
            b.append(ion(p - 60, py - 72, 6, 'Ca') + ion(p - 46, py - 78, 6, 'Ca') + fl(p - 52, py - 60, p - 52, py + 62, '#1b6f87', 3))
            b.append(sub(x0 + 165, 268, 'se suelta: la SERCA bombea más deprisa', VER, 10, 700))
        b.append(llamada(p + (46 if j == 0 else 92), py + 30, x0 + 310, py + 75, 'fosfolambano', 'end', '#4a2d1e', 10))
    return SVG(660, 280, ''.join(b))

# ====================================================================== F18. célula parietal
def fig_parietal():
    b = []
    b.append(f'<rect x="10" y="10" width="640" height="70" fill="#fdecec"/>')
    b.append(rotulo(20, 30, 'LUZ DEL ESTÓMAGO: ácido (HCl)', 10.5, 'start', ROJ, 700))
    b.append(f'<path d="M10,150 L650,150 L650,330 Q330,345 10,330 Z" fill="url(#g_cel)"/>')
    sv, pos = membrana(10, 120, 620, [(150, 80, lambda x, y: bomba(x, y, 100, 80, 'protK2', None, atp=True, esc=.8)),
                                      (350, 66, lambda x, y: canal_simple(x, y, 100, 66, 'protK', True, 'K', 2)),
                                      (500, 66, lambda x, y: canal_simple(x, y, 100, 66, 'protCl', True, 'Cl', 2))], 100, 70)
    b.append(sv)
    (p, py), (k, ky), (c, cy) = pos
    b.append(hp(p - 58, py + 70) + fl(p - 58, py + 56, p - 58, py - 66, ROJ, 3) + sub(p - 58, py - 74, 'H⁺ fuera', ROJ, 9.5, 700))
    b.append(ion(p + 60, py - 76, 6, 'K') + fl(p + 60, py - 62, p + 60, py + 40, MOR, 3) + sub(p + 76, py + 52, 'K⁺ dentro', MOR, 9.5, 700))
    b.append(rotulo(p - 10, py + 6, '✕', 26, 'middle', ROJ, 700))
    b.append(pill(p - 110, py + 120, 'omeprazol', '#c0392b', 9) + flecha([(p - 80, py + 112), (p - 30, py + 30)], 1.6, ROJ))
    b.append(fl(k + 44, ky + 50, k + 44, ky - 60, MOR, 2.6) + sub(k, ky + 85, 'canal de K⁺: el K⁺ vuelve a salir', MOR, 9.5, 700))
    b.append(fl(c + 44, cy + 50, c + 44, cy - 60, VER, 2.6) + sub(c, cy + 85, 'canal de Cl⁻: sale Cl⁻', VER, 9.5, 700))
    b.append(hp(560, 45) + ion(580, 45, 6, 'Cl') + sub(610, 49, 'HCl', ROJ, 10, 700))
    b.append(sub(150, 322, 'ATPasa K⁺/H⁺: 1 H⁺ fuera, 1 K⁺ dentro (electroneutra)', '#4a2d1e', 10, 700))
    b.append(rotulo(640, 300, 'célula parietal (oxíntica)', 10, 'end', '#9c4a2c', 700))
    return SVG(660, 345, ''.join(b))

# ====================================================================== F19. ATPasa de H+ vesicular
def fig_vatpasa():
    b = [tit(165, 16, 'Vesícula de neurotransmisor', AZ), tit(495, 16, 'Lisosoma', '#94365c')]
    cx, cy, R = 165, 160, 85
    b.append(organulo(cx, cy, R, '#e9f3ff'))
    b.append(f'<g transform="translate({cx-R*.72} {cy-R*.72}) rotate(-45) scale(.75)">' + bomba(0, 0, 60, 60, 'protG', None, esc=.7) + '</g>')
    b.append(llamada(cx - R * .9, cy - R * .9, 30, 40, 'bomba V (ATPasa de H⁺)', 'start', AZ, 9.5))
    b.append(fl(cx - R * .95, cy - R * .5, cx - R * .5, cy - R * .2, ROJ, 2.6) + hp(cx - R * 1.08, cy - R * .62))
    b.append(sub(cx, cy - 22, '2 H⁺ dentro por ATP', ROJ, 9.5, 700))
    b.append(nube(cx - 40, cy + 5, 70, 40, 'H', 7, 80))
    b.append(f'<g transform="translate({cx+R*.75} {cy+R*.7}) rotate(-45) scale(.7)">' + haz(0, 0, 60, 50, 'protK', None) + '</g>')
    b.append(lig(cx + R * 1.15, cy + R * .45, 6) + fl(cx + R * 1.05, cy + R * .5, cx + R * .6, cy + R * .4, '#c0392b', 2.4))
    b.append(fl(cx + R * .7, cy + R * .95, cx + R * 1.0, cy + R * 1.15, ROJ, 2.4))
    b.append(sub(cx, 292, 'antiporte: entra dopamina, sale H⁺', '#333', 10, 700))
    cx2 = 495
    b.append(organulo(cx2, cy, R, '#ffe9e0', 'cab2'))
    b.append(f'<g transform="translate({cx2+R*.72} {cy-R*.72}) rotate(45) scale(.75)">' + bomba(0, 0, 60, 60, 'protG', None, esc=.7) + '</g>')
    b.append(nube(cx2 - 50, cy - 45, 90, 55, 'H', 12, 81))
    b.append(sub(cx2, cy + 45, 'pH ≈ 4,8', ROJ, 14, 700))
    b.append(sub(cx2, 280, 'las hidrolasas necesitan ese pH ácido', '#333', 10, 700))
    b.append(sub(cx2, 294, '(citosol ≈ 7,2)', '#555', 9.5))
    return SVG(660, 305, ''.join(b))

# ====================================================================== F20. epitelio
def bloque_celula(x, y, w, h, d=40):
    """Célula epitelial en perspectiva (prisma)."""
    s = f'<polygon points="{x},{y} {x+w},{y} {x+w+d},{y-d*.6} {x+d},{y-d*.6}" fill="#f9e3d6" stroke="#c99780"/>'
    s += f'<polygon points="{x+w},{y} {x+w+d},{y-d*.6} {x+w+d},{y+h-d*.6} {x+w},{y+h}" fill="#e3b8a2" stroke="#c99780"/>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#g_cel)" stroke="#c99780"/>'
    return s

def fig_epitelio():
    b = []
    b.append('<rect x="0" y="0" width="660" height="78" fill="#e6f1fb"/>' + rotulo(12, 20, 'LUZ (túbulo renal / intestino)', 10.5, 'start', AZ, 700))
    b.append('<rect x="0" y="300" width="660" height="70" fill="#fbecec"/>' + rotulo(648, 362, 'INTERSTICIO → sangre', 10.5, 'end', ROJ, 700))
    for k in range(3):
        b.append(bloque_celula(20 + k * 210, 100, 200, 200, 26))
    x0 = 230
    b.append(f'<rect x="{x0}" y="95" width="200" height="9" fill="#9cbbe6" stroke="#3f67a8" stroke-width=".6"/>')
    b.append(f'<rect x="{x0}" y="296" width="200" height="9" fill="#9cbbe6" stroke="#3f67a8" stroke-width=".6"/>')
    for xx in (x0 - 7, x0 + 193):
        b.append(f'<rect x="{xx}" y="95" width="14" height="18" rx="3" fill="#7a5a9a"/>')
    b.append(llamada(x0 + 199, 104, 520, 40, 'unión estrecha (sella el epitelio)', 'start', '#5b3a99', 9.5))
    b.append(llamada(x0 + 150, 99, 520, 64, 'membrana apical', 'start', '#28568f', 9.5))
    # SGLT apical
    b.append(f'<g transform="translate({x0+60} 100) scale(.6)">' + haz(0, 0, 60, 60, 'protK', 'fuera') + '</g>')
    b.append(ion(x0 + 46, 50, 6, 'Na') + ion(x0 + 34, 44, 6, 'Na') + glu(x0 + 70, 50) + fl(x0 + 60, 62, x0 + 60, 150, MOR, 3))
    b.append(llamada(x0 + 44, 47, 130, 46, ['① SGLT: 2 Na⁺ + glucosa', 'entran juntos'], 'end', MOR, 10))
    b.append(rotulo(x0 + 105, 175, 'la glucosa se', 10, 'middle', '#333', 700) + rotulo(x0 + 105, 189, 'acumula dentro', 10, 'middle', '#333', 700))
    # bomba basolateral (cabeza hacia el citosol, arriba)
    b.append(f'<g transform="translate({x0+60} 300) scale(.6)">' + haz(0, 0, 60, 66, 'protK2', None) + cabeza(0, -34, .8, arriba=True, atp=True) + '</g>')
    b.append(ion(x0 + 34, 252, 6, 'Na') + fl(x0 + 34, 262, x0 + 34, 345, NAR, 3) + sub(x0 + 18, 356, '3 Na⁺', NAR, 9.5, 700))
    b.append(ion(x0 + 88, 352, 6, 'K') + fl(x0 + 88, 342, x0 + 88, 262, MOR, 3) + sub(x0 + 104, 258, '2 K⁺', MOR, 9.5, 700))
    b.append(llamada(x0 + 46, 312, 150, 330, ['② bomba Na⁺/K⁺ ATPasa:', 'saca el Na⁺ que entró'], 'end', NAR, 10))
    # GLUT2
    b.append(f'<g transform="translate({x0+160} 300) scale(.6)">' + haz(0, 0, 60, 60, 'protCl', 'dentro') + '</g>')
    b.append(glu(x0 + 140, 205) + flecha([(x0 + 142, 216), (x0 + 158, 272)], 2.2, VER) + glu(x0 + 160, 352) + fl(x0 + 172, 312, x0 + 172, 350, VER, 3))
    b.append(llamada(x0 + 178, 306, 470, 250, ['③ GLUT2: la glucosa sale', 'por difusión facilitada'], 'start', VER, 10))
    b.append(llamada(x0 + 120, 304, 470, 290, 'membrana basolateral', 'start', '#28568f', 9.5))
    return SVG(660, 372, ''.join(b))

# ====================================================================== F22. intercambiadores
def fig_intercambiadores():
    b = []
    datos = [('Intercambiador Na⁺/Ca²⁺ (NCX)', 'Na', 'Ca', '3 Na⁺ dentro · 1 Ca²⁺ fuera', 'deja el Ca²⁺ ×10 000 más bajo dentro'),
             ('Intercambiador Na⁺/H⁺', 'Na', 'H', 'Na⁺ dentro · H⁺ fuera', 'regula el pH intracelular'),
             ('Intercambiador Cl⁻/HCO₃⁻', 'Cl', 'HCO3', 'Cl⁻ dentro · HCO₃⁻ fuera', 'lleva el CO₂ a los pulmones')]
    for j, (t, a, c, s1, s2) in enumerate(datos):
        x0 = j * 220
        b.append(tit(x0 + 110, 16, t, VER, 10.5))
        sv, ((px, py),) = membrana(x0 + 12, 140, 180, [(85, 72, lambda x, y: haz(x, y, 110, 72, 'protCl', 'dentro'))], 110, 90 + j)
        b.append(sv)
        b.append(ionl(px - 14, py - 84, a) + fl(px - 52, py - 70, px - 52, py + 60, VER, 3))
        b.append(ionl(px + 16, py + 86, c) + fl(px + 56, py + 60, px + 56, py - 70, VER, 3))
        b.append(sub(x0 + 110, 268, s1, '#333', 9.5, 700) + sub(x0 + 110, 282, s2, '#555', 9.5))
    return SVG(660, 292, ''.join(b))

FIGS = [fig_dos_partes, fig_signos, fig_eritrocito, fig_primario_secundario, fig_tres_tipos, fig_celula_atpasas, fig_fugas,
        fig_estructura_nak, fig_electrogenica, fig_ciclo, fig_digital, fig_serca_pmca, fig_fosfolambano, fig_parietal, fig_vatpasa,
        fig_epitelio, fig_intercambiadores]

if __name__ == '__main__':
    html = '<html><body style="width:720px;font-family:Carlito">' + ''.join(f'<div class="f">{g()}</div>' for g in FIGS) + '</body></html>'
    open('/tmp/claude-0/s/784312452997/scratchpad/t8f/nuevas.html', 'w').write(html)
    print('ok')
