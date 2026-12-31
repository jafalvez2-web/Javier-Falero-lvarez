"""Figuras del Tema 17 (mecanismos generales de la secreción celular). Las usa gen_tema17.py."""
import sys, math, random
B = '/home/user/Javier-Falero-lvarez/biofisica'
for p in ('herramientas', 'apuntes/tema10', 'apuntes/tema11', 'apuntes/tema13', 'apuntes/tema14', 'apuntes/tema15', 'apuntes/tema16'):
    sys.path.insert(0, f'{B}/{p}')
from figs_t16 import *
from figs_t16 import SVG, caja_txt, terminal, cil_v, mito, denso, transp, post_base, hueco, puntos, caja_r
from figs_t14 import fosfato
from figs_t11 import bicapa_arco

CILINDROS.setdefault('syb', ['#7a1d1d', '#d0504a', '#ffd6d2', '#d9625b', '#7a1d1d'])    # sinaptobrevina (rojo)
CILINDROS.setdefault('stx', ['#5a4a05', '#d4b13a', '#fff3c4', '#dcbc4d', '#5a4a05'])    # sintaxina (amarillo)
CILINDROS.setdefault('sn25', ['#1d5a2a', '#4fae62', '#d7f5dc', '#5cba6f', '#1d5a2a'])   # SNAP-25 (verde)
CILINDROS.setdefault('stg', ['#1d3f6e', '#4f86c6', '#dbeafc', '#5c93d0', '#1d3f6e'])    # sinaptotagmina (azul)
ROJ2, AMA, VERD, AZU = '#b03a32', '#8a6e0c', '#2f7d3e', '#2b5a9c'


def membrana_curva(pts, col_ext='#c0392b', col_int='#2b6cb0', w=5):
    """Bicapa esquemática: dos hojas de color (exterior e interior) que siguen un trazado."""
    d = 'M' + ' L'.join(f'{f(x)},{f(y)}' for x, y in pts)
    return (f'<path d="{d}" fill="none" stroke="#f3dfa0" stroke-width="{w*2.6}" stroke-linejoin="round" stroke-linecap="round"/>')


# ====================================================================== 1. secreción constitutiva y regulada
def fig_tipos_secrecion():
    b = []
    # célula: membrana a la derecha
    b.append(f'<path d="M10,10 L560,10 Q600,140 560,290 L10,290 Z" fill="url(#g_cel)" stroke="#c99780" stroke-width="1.2"/>')
    b.append(f'<path d="M560,10 Q600,140 560,290" fill="none" stroke="#b07a62" stroke-width="7" opacity=".45"/>')
    b.append(sub(640, 150, 'EXTERIOR', '#777', 10, 700))
    # aparato de Golgi
    for k in range(5):
        y = 70 + k * 28
        b.append(f'<path d="M{70+k*3},{y} Q{150},{y-16+k*2} {230-k*3},{y}" fill="none" stroke="#8a5bc0" stroke-width="7" stroke-linecap="round" opacity="{.9-k*.08}"/>')
    b.append(sub(150, 222, 'aparato de Golgi', '#6b45a8', 10, 700))
    # constitutiva (arriba)
    for x, y in ((270, 70), (340, 54), (420, 46), (490, 40)):
        b.append(vesicula(x, y, 10, lleno=False))
    b.append(flecha([(250, 72), (535, 34)], 2, '#555'))
    b.append(f'<path d="M560,30 q14,2 22,12" fill="none" stroke="#2f6f5c" stroke-width="2"/>')
    b.append(sub(380, 24, 'SECRECIÓN CONSTITUTIVA: continua, sin señal', VERD, 10.5, 700))
    b.append(sub(380, 96, 'renueva lípidos y proteínas de la membrana plasmática', '#444', 9.2))
    # regulada (abajo)
    for x, y in ((300, 200), (328, 220), (300, 240), (334, 250), (360, 234)):
        b.append(vesicula(x, y, 12))
    b.append(flechita(236, 170, 282, 202, '#555', 1.4))
    b.append(sub(330, 280, 'vesículas almacenadas, esperando', '#444', 9.2))
    b.append(blob(450, 150, 28, 14, 'pka', 'señal', 8.5) + flechita(450, 166, 452, 210, ROSA, 1.4))
    b.append(sub(450, 128, '(p. ej., entra Ca²⁺)', ROSA, 8.8, 700))
    b.append(vesicula(540, 232, 12) + flecha([(370, 232), (522, 232)], 2.2, '#555'))
    b.append(puntos(584, 640, 210, 262, 12, 'O', 3, 3))
    b.append(sub(410, 196, 'SECRECIÓN REGULADA', ROSA, 10.5, 700))
    b.append(sub(640, 276, 'hormona o', '#c0392b', 9, 700) + sub(640, 288, 'neurotransmisor', '#c0392b', 9, 700))
    return SVG(700, 298, ''.join(b))


# ====================================================================== 2. vesículas claras y densas
def fig_claras_densas():
    b = []
    cx, top, w, h = 250, 6, 420, 220
    yb = top + h
    b.append(terminal(cx, top, w, h))
    for x in (150, 180, 210, 240, 270, 300, 330):
        b.append(vesicula(x, yb - 18, 9))
    for x in (175, 225, 275, 325):
        b.append(vesicula(x, yb - 40, 9))
    for x, y in ((140, 120), (220, 96), (300, 116), (360, 150), (120, 168)):
        b.append(denso(x, y, 17))
    b.append(post_base(20, 480, yb + 34, 30))
    b.append(f'<rect x="150" y="{yb+2}" width="190" height="6" fill="#c0392b" opacity=".35"/>' + sub(245, yb + 22, 'zona activa', '#c0392b', 9, 700))
    b.append(llamada(330, yb - 18, 500, 160, ['vesículas CLARAS (50–60 nm)', 'acetilcolina, aminoácidos', '(glutámico, aspártico), GABA, glicina',
                                              'se fabrican en el botón; se funden', 'en la zona activa: sinapsis rápida'], 'start', AZ, 9.3))
    b.append(llamada(362, 140, 500, 40, ['vesículas DENSAS (100–150 nm)', 'aminas (noradrenalina, dopamina,', 'serotonina) y péptidos; se fabrican en',
                                         'el soma; se funden en cualquier', 'sitio (difuso): sinapsis lenta'], 'start', VIOL, 9.3))
    return SVG(700, yb + 70, ''.join(b))


# ====================================================================== 3. qué hay dentro de una vesícula
def fig_vesicula_dentro():
    b = []
    cx, cy, R = 260, 160, 112
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#fdf6e8"/>')
    b.append(bicapa_arco(cx, cy, R, 0, 360, 3.2, 8))
    # matriz de proteoglicanos con cargas negativas
    rnd = random.Random(2)
    for k in range(5):
        x0, y0 = cx - 40 + k * 18, cy - 40 + (k % 2) * 30
        pts = [(x0 + i * 8, y0 + 18 * math.sin(i * .9 + k)) for i in range(9)]
        b.append(poli(pts, '#8a6e0c', 2.2))
        for (x, y) in pts[1::2]:
            b.append(rotulo(x, y - 4, '−', 9, 'middle', '#1d4a8c', 700))
    for _ in range(10):
        b.append(esfera(rnd.uniform(cx - 50, cx + 60), rnd.uniform(cy - 40, cy + 50), 3.4, 'O'))
    for _ in range(4):
        b.append(ion(rnd.uniform(cx - 40, cx + 50), rnd.uniform(cy - 30, cy + 40), 3.6, 'Ca'))
    for _ in range(4):
        b.append(rotulo(rnd.uniform(cx - 70, cx + 70), rnd.uniform(cy - 70, cy + 70), 'H⁺', 9, 'middle', '#c0392b', 700))
    # proteínas de la membrana vesicular
    def prot(ang, col, nombre, flecha_dentro, lab_x, lab_y, anchor, extra=None):
        a = math.radians(ang)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        s = f'<g transform="rotate({ang+90} {f(x)} {f(y)})">' + canalito(x, y, 18, 30, col, True) + '</g>'
        s += llamada(x, y, lab_x, lab_y, nombre, anchor, CILINDROS[col][0], 9.2)
        return s
    b.append(prot(-150, 'protG', ['bomba de protones', '(V-ATPasa): mete H⁺', 'gastando ATP → pH ácido'], True, 10, 20, 'start'))
    b.append(prot(-40, 'protK', ['transportador de', 'neurotransmisor: lo mete', 'a cambio de sacar H⁺'], True, 470, 40, 'start'))
    b.append(prot(30, 'protNa', ['transportador de ATP'], True, 470, 190, 'start'))
    b.append(prot(140, 'protCl', ['transportador de Ca²⁺', '(mete Ca²⁺, saca H⁺)'], True, 10, 262, 'start'))
    b.append(llamada(cx + 10, cy - 8, 470, 120, ['matriz de proteoglicanos (−):', 'retiene el neurotransmisor (+)', 'y el Ca²⁺, y se pliega'], 'start', '#8a6e0c', 9.2))
    b.append(sub(cx, cy + 92, 'pH ácido', '#c0392b', 9.5, 700))
    return SVG(700, 300, ''.join(b))


# ====================================================================== 4. fusión lipídica
def fig_fusion_lipidica():
    b = []
    W = 170
    titulos = ['1. Reposo', '2. Aposición', '3. Hemifusión', '4. Fusión: poro de fusión']
    for i, t in enumerate(titulos):
        x0 = 4 + i * (W + 4)
        cx = x0 + W / 2
        b.append(sub(cx, 16, t, '#222', 10.5, 700))
        yv = 80 + i * 8           # centro de la vesícula
        R = 42
        ym = 150                  # membrana plasmática (cara de arriba)
        ext, inn = '#c0392b', '#2b6cb0'
        if i < 2:
            gap = 30 if i == 0 else 7
            yv = ym - R - 10 - gap
            b.append(f'<circle cx="{cx}" cy="{yv}" r="{R}" fill="#fdf6e8" stroke="{inn}" stroke-width="5"/>')
            b.append(f'<circle cx="{cx}" cy="{yv}" r="{R+6}" fill="none" stroke="{ext}" stroke-width="5"/>')
            b.append(f'<line x1="{x0+6}" y1="{ym}" x2="{x0+W-6}" y2="{ym}" stroke="{ext}" stroke-width="5"/>')
            b.append(f'<line x1="{x0+6}" y1="{ym+7}" x2="{x0+W-6}" y2="{ym+7}" stroke="{inn}" stroke-width="5"/>')
        elif i == 2:
            yv = ym - R - 4
            b.append(f'<circle cx="{cx}" cy="{yv}" r="{R}" fill="#fdf6e8" stroke="{inn}" stroke-width="5"/>')
            # la hoja externa de la vesícula se une con la de la membrana
            b.append(f'<path d="M{x0+6},{ym} L{cx-24},{ym} Q{cx-34},{yv+30} {cx-R-6},{yv} A{R+6},{R+6} 0 1 1 {cx+R+6},{yv} Q{cx+34},{yv+30} {cx+24},{ym} L{x0+W-6},{ym}" fill="none" stroke="{ext}" stroke-width="5"/>')
            b.append(f'<line x1="{x0+6}" y1="{ym+7}" x2="{x0+W-6}" y2="{ym+7}" stroke="{inn}" stroke-width="5"/>')
            b.append(f'<path d="M{cx-14},{ym-2} Q{cx},{ym+4} {cx+14},{ym-2}" fill="none" stroke="{inn}" stroke-width="5"/>')
        else:
            yv = ym - R + 4
            b.append(f'<path d="M{x0+6},{ym} L{cx-22},{ym} Q{cx-30},{yv+30} {cx-R-6},{yv} A{R+6},{R+6} 0 1 1 {cx+R+6},{yv} Q{cx+30},{yv+30} {cx+22},{ym} L{x0+W-6},{ym}" fill="#fdf6e8" stroke="{ext}" stroke-width="5"/>')
            b.append(f'<path d="M{x0+6},{ym+7} L{cx-14},{ym+7} Q{cx-24},{yv+28} {cx-R},{yv} A{R},{R} 0 1 1 {cx+R},{yv} Q{cx+24},{yv+28} {cx+14},{ym+7} L{x0+W-6},{ym+7}" fill="none" stroke="{inn}" stroke-width="5"/>')
            b.append(puntos(cx - 20, cx + 20, ym + 14, ym + 40, 8, 'O', 3, 4))
        if i < 3:
            b.append(puntos(cx - 22, cx + 22, yv - 20, yv + 20, 7, 'O', 3, 1 + i))
        b.append(sub(cx, ym + 62, 'exterior', '#777', 8.5))
        b.append(sub(cx, 40, 'citosol', '#777', 8.5) if i == 0 else '')
    b.append(f'<line x1="250" y1="236" x2="268" y2="236" stroke="#c0392b" stroke-width="5"/>' + sub(274, 240, 'hoja externa (mira al exterior)', '#c0392b', 9.5, 700, 'start'))
    b.append(f'<line x1="470" y1="236" x2="488" y2="236" stroke="#2b6cb0" stroke-width="5"/>' + sub(494, 240, 'hoja interna (mira al citosol)', '#2b6cb0', 9.5, 700, 'start'))
    b.append(sub(120, 240, 'Las dos membranas:', '#222', 9.5, 700))
    return SVG(700, 250, ''.join(b))


# ====================================================================== 5. grupos de vesículas y sinapsina
def fig_sinapsina():
    b = []
    cx, top, w, h = 300, 6, 540, 240
    yb = top + h
    b.append(terminal(cx, top, w, h))
    # filamentos de actina
    for k in range(3):
        y0 = 80 + k * 34
        b.append(f'<path d="M{60+k*10},{y0+30} C{170},{y0-10} {260},{y0+20} {420-k*10},{y0-6}" fill="none" stroke="#7a5a2e" stroke-width="3" stroke-dasharray="1,3" stroke-linecap="round"/>')
    b.append(sub(110, 70, 'filamentos de actina', '#7a5a2e', 9, 700))
    # vesículas de reserva sujetas por sinapsina
    for x, y in ((170, 96), (240, 112), (310, 98), (200, 140), (280, 146), (350, 128)):
        b.append(f'<line x1="{x}" y1="{y}" x2="{x+4}" y2="{y-14}" stroke="#c07a2a" stroke-width="3"/>' + esfera(x + 4, y - 15, 3.4, 'Na'))
        b.append(vesicula(x, y, 11))
    b.append(sub(250, 174, 'conjunto de RESERVA: sujetas a la actina por la sinapsina', '#7a5a2e', 9.5, 700))
    # zona activa: vesículas ancladas
    for x in (200, 250, 300, 350, 400):
        b.append(vesicula(x, yb - 16, 11))
    b.append(sub(300, yb - 36, 'ANCLADAS a la membrana (listas para fundirse)', AZ, 9.5, 700))
    b.append(canal_ca(160, yb - 2) + canal_ca(440, yb - 2))
    # la cascada del Ca2+
    x0 = 470
    b.append(ion(470, 236, 4.5, 'Ca') + flechita(470, 228, 478, 200, '#1d6d8c', 1.2))
    pasos = [('Ca²⁺ + calmodulina', 'cam'), ('activa la CaMKII', 'pkc'), ('fosforila la sinapsina', 'pka')]
    for i, (t, g) in enumerate(pasos):
        b.append(blob(560, 190 - i * 44, 72, 15, g, t, 8.5, tc='#222'))
        if i < 2:
            b.append(flechita(560, 174 - i * 44, 560, 164 - i * 44, '#555', 1.3))
    b.append(fosfato(612, 74, 6) + flechita(500, 96 - 0, 372, 112, ROSA, 1.4, '4,3'))
    b.append(sub(560, 50, 'la sinapsina fosforilada suelta', ROSA, 9, 700) + sub(560, 62, 'la actina: la vesícula avanza', ROSA, 9, 700))
    b.append(post_base(20, 600, yb + 30, 24))
    return SVG(700, yb + 56, ''.join(b))


# ---------------------------------------------------------------------- piezas del atraque
def snare_vesicula(cx, cy, R):
    return f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{R}" fill="#fdf6e8"/>' + bicapa_arco(cx, cy, R, 0, 360, 2.6, 6.5)


def helice_v(x, y1, y2, col, w=7):
    return helice(x, y1, x, y2, w, col)


# ====================================================================== 6. sistema de atraque (la maquinaria)
def fig_atraque():
    b = []
    ym = 230
    b.append(mem(10, 690, ym, 3.4, 9))
    cx, cy, R = 300, 104, 80
    b.append(snare_vesicula(cx, cy, R))
    b.append(puntos(cx - 40, cx + 40, cy - 40, cy + 30, 14, 'O', 3.2, 2))
    # sinaptobrevina (v-SNARE) desde la vesícula
    b.append(f'<path d="M{cx-14},{cy+R-2} C{cx-20},{cy+R+20} {cx-6},{ym-50} {cx-4},{ym-26}" fill="none" stroke="#b03a32" stroke-width="6" stroke-linecap="round"/>')
    # sintaxina (t-SNARE) desde la membrana
    b.append(f'<path d="M{cx+10},{ym-2} C{cx+12},{ym-26} {cx+2},{ym-44} {cx+4},{ym-62}" fill="none" stroke="#c99a1a" stroke-width="6" stroke-linecap="round"/>')
    b.append(f'<path d="M{cx+10},{ym-62} q22,-10 30,4 q6,14 -14,14" fill="none" stroke="#c99a1a" stroke-width="5" stroke-linecap="round"/>')
    # SNAP-25 (dos hélices)
    b.append(f'<path d="M{cx-26},{ym-6} C{cx-20},{ym-30} {cx+6},{ym-34} {cx-4},{ym-56}" fill="none" stroke="#2f9a4e" stroke-width="5" stroke-linecap="round"/>')
    b.append(f'<path d="M{cx-30},{ym-6} C{cx-30},{ym-24} {cx+14},{ym-26} {cx+12},{ym-50}" fill="none" stroke="#2f9a4e" stroke-width="5" stroke-linecap="round"/>')
    # sinaptotagmina (sensor de Ca2+) con sus dominios C2A y C2B
    sx = cx + 62
    b.append(f'<path d="M{sx-8},{cy+50} C{sx},{cy+70} {sx+10},{cy+80} {sx+18},{cy+92}" fill="none" stroke="#2b5a9c" stroke-width="4"/>')
    b.append(blob(sx + 26, cy + 98, 15, 11, 'plc', 'C2A', 7.5) + blob(sx + 36, cy + 122, 15, 11, 'plc', 'C2B', 7.5))
    # complexina
    b.append(f'<path d="M{cx-34},{ym-40} q24,-6 52,-4" fill="none" stroke="#7a3d9c" stroke-width="3.5" stroke-linecap="round"/>')
    # Munc18
    b.append(blob(cx + 58, ym - 32, 16, 13, 'tn', 'M18', 7.5))
    # Rab3 y RIM
    b.append(blob(cx - 92, cy + 36, 13, 9, 'horm', 'Rab3', 6.5, tc='#4a3400') + blob(cx - 118, ym - 32, 18, 12, 'pka', 'RIM', 7.5))
    b.append(f'<path d="M{cx-86},{cy+44} L{cx-112},{ym-42}" stroke="#94365c" stroke-width="2"/>')
    # canal de calcio cercano
    b.append(hueco(cx + 120, ym, 26) + canal_ca(cx + 120, ym) + ion(cx + 120, ym + 32, 4.2, 'Ca') + flecha([(cx + 120, ym + 24), (cx + 120, ym - 30)], 2, '#1d6d8c'))
    # rótulos
    b.append(llamada(cx - 18, cy + R + 18, 170, 150, ['sinaptobrevina (VAMP):', 'v-SNARE de la vesícula'], 'end', '#b03a32', 9.5))
    b.append(llamada(cx + 8, ym - 30, 520, 116, ['sintaxina: t-SNARE', 'de la membrana'], 'start', '#8a6e0c', 9.5))
    b.append(llamada(cx - 28, ym - 14, 170, 188, ['SNAP-25: t-SNARE', '(aporta dos hélices)'], 'end', '#2f7d3e', 9.5))
    b.append(llamada(sx + 44, cy + 98, 520, 60, ['sinaptotagmina: sensor', 'de Ca²⁺ (dominios C2A y C2B)'], 'start', '#2b5a9c', 9.5))
    b.append(llamada(cx + 72, ym - 32, 520, 170, ['Munc18 y complexina:', 'ajustan y frenan el complejo'], 'start', '#6b45a8', 9.5))
    b.append(llamada(cx + 128, ym + 10, 520, 262, ['canal de Ca²⁺ voltaje-dependiente, al lado'], 'start', '#1d6d8c', 9.5))
    b.append(llamada(cx - 118, ym - 32, 170, 70, ['Rab3 y RIM: llevan la', 'vesícula a la zona activa'], 'end', '#94365c', 9.5))
    b.append(sub(330, 22, 'VESÍCULA', AZ, 10, 700) + sub(20, ym + 30, 'membrana del terminal (abajo, la hendidura)', '#777', 9, 700, 'start'))
    return SVG(700, 270, ''.join(b))


# ====================================================================== 7. el ciclo SNARE en cuatro pasos
def fig_ciclo_snare():
    b = []
    W = 170
    pasos = ['1. Atraque', '2. Complejo SNARE', '3. Entra Ca²⁺: poro', '4. NSF lo desmonta']
    txt = [['la v-SNARE se acerca', 'a las t-SNARE'], ['las hélices se enrollan', 'y acercan las membranas'],
           ['la sinaptotagmina une', 'Ca²⁺ y se abre el poro'], ['α-SNAP + NSF (ATP)', 'separan las SNARE']]
    for i, t in enumerate(pasos):
        x0 = 4 + i * (W + 4)
        cx = x0 + W / 2
        ym = 150
        b.append(sub(cx, 16, t, '#222', 10.5, 700))
        if i < 3:
            R = 40
            cy = ym - R - (26 if i == 0 else 12)
            b.append(mem(x0 + 4, x0 + W - 4, ym, 2.6, 7))
            if i == 2:
                b.append(f'<rect x="{cx-9}" y="{ym-10}" width="18" height="20" fill="#fdf6e8"/>')
                b.append(f'<path d="M{cx-9},{cy+R-2} L{cx-9},{ym+10} M{cx+9},{cy+R-2} L{cx+9},{ym+10}" stroke="#c9a23e" stroke-width="4"/>')
                b.append(puntos(cx - 18, cx + 18, ym + 14, ym + 40, 7, 'O', 2.8, 5))
            b.append(snare_vesicula(cx, cy, R))
            b.append(puntos(cx - 20, cx + 20, cy - 18, cy + 18, 6, 'O', 2.8, 1 + i))
            # SNARE
            if i == 0:
                b.append(f'<path d="M{cx-20},{cy+R-4} q-6,16 -4,24" fill="none" stroke="#b03a32" stroke-width="4.5" stroke-linecap="round"/>')
                b.append(f'<path d="M{cx+18},{ym-3} q2,-14 -2,-22" fill="none" stroke="#c99a1a" stroke-width="4.5" stroke-linecap="round"/>')
                b.append(f'<path d="M{cx+28},{ym-3} q-2,-14 4,-18" fill="none" stroke="#2f9a4e" stroke-width="4" stroke-linecap="round"/>')
            else:
                for k, col in enumerate(('#b03a32', '#c99a1a', '#2f9a4e', '#2f9a4e')):
                    xx = cx - 24 + k * 3
                    b.append(f'<path d="M{xx},{cy+R-8} C{xx+8},{cy+R+2} {xx-6},{ym-16} {xx+2},{ym-2}" fill="none" stroke="{col}" stroke-width="3.4"/>')
                    xx = cx + 18 + k * 3
                    b.append(f'<path d="M{xx},{cy+R-8} C{xx-8},{cy+R+2} {xx+6},{ym-16} {xx-2},{ym-2}" fill="none" stroke="{col}" stroke-width="3.4"/>')
            if i == 2:
                b.append(ion(cx + 46, ym - 30, 3.8, 'Ca') + ion(cx + 54, ym - 46, 3.8, 'Ca'))
                b.append(blob(cx + 38, cy + 8, 10, 8, 'plc', '', sombra_=False))
        else:
            # la vesícula ya es parte de la membrana: el complejo SNARE queda en «cis»
            b.append(f'<path d="M{x0+4},{ym} L{cx-34},{ym} Q{cx-34},{ym-40} {cx},{ym-42} Q{cx+34},{ym-40} {cx+34},{ym} L{x0+W-4},{ym}" fill="none" stroke="#f0d58a" stroke-width="16"/>')
            b.append(mem(x0 + 4, cx - 34, ym, 2.6, 7) + mem(cx + 34, x0 + W - 4, ym, 2.6, 7))
            for k, col in enumerate(('#b03a32', '#c99a1a', '#2f9a4e', '#2f9a4e')):
                b.append(f'<path d="M{cx-46+k*3},{ym-4} q4,-20 -2,-36" fill="none" stroke="{col}" stroke-width="3.4"/>')
            b.append(blob(cx - 34, ym - 66, 30, 16, 'pka', 'NSF', 9) + blob(cx + 10, ym - 64, 18, 11, 'horm', 'α-SNAP', 6.5, tc='#4a3400'))
            b.append(pill(cx + 50, ym - 80, 'ATP', '#c0392b', 8))
            b.append(f'<path d="M{cx+18},{ym-4} q4,-16 14,-24" fill="none" stroke="#b03a32" stroke-width="3.4"/>' + f'<path d="M{cx+40},{ym-4} q-2,-16 6,-24" fill="none" stroke="#c99a1a" stroke-width="3.4"/>')
        for k, tt in enumerate(txt[i]):
            b.append(sub(cx, 190 + k * 13, tt, '#444', 9.2))
        if i < 3:
            b.append(flecha([(x0 + W - 6, 100), (x0 + W + 8, 100)], 2.2, '#888'))
    return SVG(700, 216, ''.join(b))


# ====================================================================== 8. las toxinas que cortan las SNARE
def fig_toxinas():
    b = []
    y0 = 60
    b.append(f'<rect x="0" y="{y0-34}" width="700" height="40" fill="#eef4ff"/>' + sub(20, y0 - 14, 'membrana de la vesícula', AZ, 9, 700, 'start'))
    b.append(f'<rect x="0" y="{y0+104}" width="700" height="40" fill="#f6efe0"/>' + sub(20, y0 + 132, 'membrana plasmática', '#8a6e0c', 9, 700, 'start'))
    def hel(y, col, x1=140, x2=600):
        return helice(x1, y, x2, y, 9, col)
    b.append(helice(130, y0 - 12, 160, y0 + 18, 9, 'syb') + hel(y0 + 22, 'syb', 160, 600))
    b.append(hel(y0 + 40, 'stx', 180, 610) + helice(610, y0 + 40, 640, y0 + 118, 9, 'stx'))
    b.append(hel(y0 + 58, 'sn25', 170, 590) + hel(y0 + 76, 'sn25', 190, 600))
    b.append(f'<path d="M590,{y0+58} q30,10 0,18" fill="none" stroke="#2f9a4e" stroke-width="3"/>')
    b.append(sub(660, y0 + 26, 'sinaptobrevina', '#b03a32', 9.5, 700, 'end') if False else '')
    b.append(sub(80, y0 + 26, 'sinaptobrevina', '#b03a32', 9.5, 700, 'end'))
    b.append(sub(160, y0 + 44, 'sintaxina', '#8a6e0c', 9.5, 700, 'end'))
    b.append(sub(150, y0 + 70, 'SNAP-25', '#2f7d3e', 9.5, 700, 'end'))
    def tijera(x, y, txt, col, arriba=True, L=22):
        yy = y - L if arriba else y + L
        return (f'<path d="M{x},{y} L{x},{yy}" stroke="{col}" stroke-width="1.6" stroke-dasharray="3,2"/>'
                + f'<path d="M{x-7},{y-6} L{x+7},{y+6} M{x+7},{y-6} L{x-7},{y+6}" stroke="{col}" stroke-width="2.6"/>'
                + rotulo(x, yy - 4 if arriba else yy + 11, txt, 8.8, 'middle', col, 700))
    b.append(tijera(330, y0 + 22, 'tetánica y botulínicas B, D, F, G', '#c0392b'))
    b.append(tijera(480, y0 + 40, 'botulínica C', '#c0392b', False, 54))
    b.append(tijera(590, y0 + 76, 'botulínicas A y E', '#c0392b', False, 18))
    b.append(caja_txt(350, y0 + 170, ['Las toxinas tetánica y botulínicas son proteasas que cortan una de las SNARE:',
                                      'sin complejo SNARE no hay fusión ni liberación de neurotransmisor'], 9.5))
    return SVG(700, 254, ''.join(b))


# ====================================================================== 9. reciclaje de vesículas
def fig_reciclaje():
    b = []
    ym = 230
    b.append(f'<rect x="10" y="{ym}" width="680" height="30" fill="#e6e6e6"/>' + mem(10, 690, ym, 3, 8))
    b.append(sub(40, ym + 26, 'hendidura', '#777', 8.5, 700, 'start'))
    # anclaje, preparación, fusión, endocitosis
    xs = [110, 230, 350, 500]
    for i, x in enumerate(xs[:3]):
        b.append(vesicula(x, ym - 22, 15))
    b.append(sub(110, ym - 50, 'anclaje', '#333', 9.5, 700) + sub(230, ym - 50, 'preparación', '#333', 9.5, 700) + pill(230, ym - 64, 'ATP', '#c0392b', 7.5))
    b.append(sub(350, ym - 50, 'fusión', '#333', 9.5, 700) + ion(386, ym - 40, 3.8, 'Ca') + ion(394, ym - 26, 3.8, 'Ca'))
    b.append(puntos(330, 370, ym + 4, ym + 26, 8, 'O', 3, 1))
    # endocitosis con clatrina
    x = 520
    b.append(f'<path d="M{x-30},{ym} Q{x-30},{ym-40} {x},{ym-42} Q{x+30},{ym-40} {x+30},{ym}" fill="#fdf6e8" stroke="#c9a23e" stroke-width="5"/>')
    for k in range(9):
        a = math.radians(200 + k * 17.5)
        b.append(f'<path d="M{f(x+40*math.cos(a))},{f(ym-14+40*math.sin(a))} l6,-6 l6,6" fill="none" stroke="#555" stroke-width="1.6"/>')
    b.append(sub(x, ym - 70, 'endocitosis con clatrina', '#333', 9.5, 700))
    # endosoma y recarga
    b.append(f'<path d="M560,60 q40,-30 80,0 q20,30 -10,50 q-40,20 -70,0 q-20,-24 0,-50 Z" fill="url(#g_tn)" stroke="#6b45a8"/>' + sub(600, 88, 'endosoma', '#fff', 9, 700))
    b.append(flechita(520, ym - 80, 570, 116, '#555', 1.5))
    b.append(vesicula(430, 70, 14, lleno=False) + flechita(556, 74, 448, 70, '#555', 1.5))
    b.append(sub(430, 44, 'recarga: entra H⁺ y', '#333', 9, 700) + sub(430, 56, 'el neurotransmisor', '#333', 9, 700))
    for (x, y) in ((260, 70), (300, 96), (220, 100), (330, 60)):
        b.append(vesicula(x, y, 14))
    b.append(flechita(412, 74, 346, 76, '#555', 1.5) + sub(276, 132, 'conjunto de reserva', '#333', 9.5, 700))
    b.append(flechita(220, 120, 130, ym - 46, '#555', 1.5))
    for k in range(2):
        b.append(flechita(xs[k] + 20, ym - 24, xs[k + 1] - 20, ym - 24, '#555', 1.3))
    b.append(flechita(372, ym - 14, 486, ym - 14, '#555', 1.3))
    b.append(sub(150, 30, 'Golgi: vesículas nuevas (sobre todo las densas)', '#6b45a8', 9, 700))
    return SVG(700, 266, ''.join(b))


# ====================================================================== 10. medir la capacidad de la membrana
def fig_capacidad():
    b = []
    # célula con pipeta en configuración de célula entera
    cx, cy = 150, 150
    b.append(celula(cx, cy, 90, 72, nucleo=False))
    b.append(f'<path d="M{cx-150},{cy-10} L{cx-88},{cy-4} L{cx-88},{cy+4} L{cx-150},{cy+10} Z" fill="url(#g_hsp)" stroke="#71767e"/>')
    for k, (x, y) in enumerate(((150, 90), (200, 120), (190, 180), (120, 200), (100, 120))):
        b.append(vesicula(x, y, 9))
    # una vesícula fundiéndose: la membrana crece
    b.append(f'<path d="M{cx+84},{cy-30} q16,0 18,16 q-2,16 -18,16" fill="#fdf6e8" stroke="#b07a62" stroke-width="2"/>')
    b.append(llamada(cx + 98, cy - 16, 270, 40, ['cada vesícula que se funde añade', 'su membrana: la superficie (S)', 'crece, y con ella la capacidad (C)'], 'start', '#333', 9.2))
    b.append(sub(30, cy - 24, 'pipeta', '#555', 9, 700))
    # registro de la capacidad en escalones
    X0, Y0 = 300, 140
    pts = []
    x, y = X0, Y0 + 110
    for k in range(9):
        pts += [(x, y), (x + 34, y)]
        x += 34
        if k in (1, 2, 4, 5, 7):
            pts.append((x, y))
            y -= 18
    pts.append((x + 30, y))
    b.append(poli(pts, '#1d4a8c', 2.2))
    b.append(linea(X0, Y0 + 124, X0 + 360, Y0 + 124, '#222', 1) + sub(X0 + 180, Y0 + 140, 'tiempo', '#333', 9))
    b.append(sub(X0 + 360, Y0 + 2, 'capacidad de la membrana', '#1d4a8c', 9.5, 700, 'end'))
    b.append(sub(X0 + 210, Y0 + 70, 'cada escalón = una vesícula', '#1d4a8c', 9.2, 400, 'start'))
    return SVG(700, 290, ''.join(b))


# ====================================================================== 11. amperometría y voltametría
def fig_amperometria():
    b = []
    cx, cy = 120, 140
    b.append(celula(cx, cy, 86, 70, nucleo=False, g='cel'))
    for (x, y) in ((100, 110), (130, 160), (90, 170), (150, 110)):
        b.append(denso(x, y, 11))
    # fibra de carbono pegada a la célula
    b.append(f'<path d="M210,{cy-8} L330,{cy-24} L330,{cy+8} L210,{cy+8} Z" fill="#333"/>' + f'<path d="M206,{cy-6} L214,{cy-6} L214,{cy+6} L206,{cy+6} Z" fill="#111"/>')
    b.append(sub(270, cy + 26, 'electrodo de fibra de carbono', '#222', 9, 700))
    b.append(puntos(196, 206, cy - 14, cy + 14, 6, 'K', 2.8, 3))
    b.append(sub(270, cy - 50, 'la catecolamina se oxida en la punta', '#c0392b', 9, 700) + sub(270, cy - 38, 'y cede electrones: corriente', '#c0392b', 9, 700))
    # traza amperométrica
    X0, Y0, W = 360, 40, 320
    b.append(sub(X0 + W / 2, Y0 - 16, 'Amperometría (voltaje fijo)', '#222', 10.5, 700))
    pts = []
    rnd = random.Random(4)
    picos = [40, 95, 160, 230, 280]
    for i in range(0, W):
        v = sum(70 * math.exp(-((i - p) / 3.2) ** 2) for p in picos) + rnd.uniform(-1.2, 1.2)
        pts.append((X0 + i, Y0 + 90 - v * (0.6 + (i % 3) * .1)))
    b.append(poli(pts, '#c0392b', 1.6))
    b.append(sub(X0 + W / 2, Y0 + 108, 'cada espiga = una vesícula liberando (nº de moléculas)', '#444', 9))
    # voltametría
    Y1 = 180
    b.append(sub(X0 + W / 2, Y1, 'Voltametría (rampa de voltaje)', '#222', 10.5, 700))
    b.append(poli([(X0, Y1 + 90), (X0 + 110, Y1 + 20), (X0 + 220, Y1 + 90)], '#555', 1.6))
    b.append(sub(X0 + 50, Y1 + 104, 'voltaje aplicado', '#555', 8.5))
    pts = []
    for i in range(0, 100):
        t = i / 99
        pts.append((X0 + 230 + t * 90, Y1 + 60 - 34 * math.exp(-((t - .35) / .08) ** 2) + 26 * math.exp(-((t - .75) / .08) ** 2)))
    b.append(poli(pts, '#1d4a8c', 1.8))
    b.append(sub(X0 + 262, Y1 + 18, 'oxidación', '#1d4a8c', 8.5, 700) + sub(X0 + 300, Y1 + 104, 'reducción', '#1d4a8c', 8.5, 700))
    return SVG(700, 292, ''.join(b))


# ====================================================================== 12. el poro de fusión
def fig_poro():
    b = []
    W = 150
    for i, (t, ancho) in enumerate([('1. Poro cerrado', 0), ('2. Poro abierto', 7), ('3. Fusión completa', 0)]):
        x0 = 6 + i * (W + 10)
        cx = x0 + W / 2
        ym = 126
        b.append(sub(cx, 16, t, '#222', 10.5, 700))
        b.append(f'<rect x="{x0}" y="{ym}" width="{W}" height="40" fill="#eaf4fb"/>')
        if i < 2:
            b.append(mem(x0, cx - 12, ym, 2.6, 6.5) + mem(cx + 12, x0 + W, ym, 2.6, 6.5))
            b.append(f'<circle cx="{cx}" cy="{ym-44}" r="38" fill="#fdf6e8" stroke="#c9a23e" stroke-width="5"/>')
            b.append(f'<path d="M{cx-12},{ym-8} Q{cx-6},{ym-4} {cx-ancho},{ym+8} M{cx+12},{ym-8} Q{cx+6},{ym-4} {cx+ancho},{ym+8}" fill="none" stroke="#c9a23e" stroke-width="5"/>')
            b.append(puntos(cx - 22, cx + 22, ym - 68, ym - 24, 10, 'K', 2.8, i + 2))
            if i == 1:
                b.append(f'<rect x="{cx-3}" y="{ym-12}" width="6" height="22" fill="#fdf6e8"/>' + puntos(cx - 10, cx + 10, ym + 8, ym + 30, 4, 'K', 2.8, 9))
        else:
            b.append(f'<path d="M{x0},{ym} L{cx-40},{ym} Q{cx-36},{ym-28} {cx},{ym-30} Q{cx+36},{ym-28} {cx+40},{ym} L{x0+W},{ym}" fill="none" stroke="#f0d58a" stroke-width="15"/>')
            b.append(mem(x0, cx - 40, ym, 2.6, 6.5) + mem(cx + 40, x0 + W, ym, 2.6, 6.5))
            b.append(puntos(cx - 50, cx + 50, ym + 6, ym + 38, 18, 'K', 2.8, 11))
    # traza de amperometría: «pie» y espiga
    X0, Y0, W2 = 500, 30, 190
    pts = []
    for i in range(W2):
        v = 0
        if 40 <= i < 120:
            v = 6 + 2 * math.sin(i)
        v += 90 * math.exp(-((i - 128) / 5) ** 2)
        pts.append((X0 + i, Y0 + 120 - v))
    b.append(poli(pts, '#c0392b', 1.8))
    b.append(sub(X0 + 70, Y0 + 132, '«pie»: sale poco', '#c0392b', 9, 700))
    b.append(sub(X0 + 70, Y0 + 144, 'por el poro estrecho', '#c0392b', 9))
    b.append(sub(X0 + 150, Y0 + 14, 'fusión completa:', '#c0392b', 9, 700) + sub(X0 + 150, Y0 + 26, 'sale todo de golpe', '#c0392b', 9))
    b.append(sub(X0 + 95, Y0 - 12, 'liberación de serotonina', '#222', 9.5, 700))
    return SVG(700, 196, ''.join(b))


# ====================================================================== 13. fusión completa y fusión reversible
def fig_reversible():
    b = []
    X0 = 30
    # amperometría
    b.append(sub(200, 16, 'Fusión completa', '#222', 10.5, 700) + sub(530, 16, 'Fusión reversible («besa y escapa»)', '#222', 10.5, 700))
    def traza(x0, y0, picos_pie, espiga):
        pts = []
        for i in range(260):
            v = 0
            for a, bb in picos_pie:
                if a <= i < bb:
                    v = 7 + 2 * math.sin(i * 1.3)
            if espiga:
                v += 80 * math.exp(-((i - 200) / 5) ** 2)
            pts.append((x0 + i, y0 - v))
        return poli(pts, '#c0392b', 1.7)
    b.append(traza(70, 120, [(80, 196)], True))
    b.append(traza(400, 120, [(60, 90), (140, 170), (210, 230)], False))
    def cap(x0, y0, subidas):
        pts, y, x = [], y0, x0
        for i in range(260):
            on = any(a <= i < bb for a, bb in subidas)
            pts.append((x0 + i, y0 - (14 if on else 0)))
        return poli(pts, '#1d4a8c', 1.7)
    b.append(cap(70, 190, [(80, 260)]))
    b.append(cap(400, 190, [(60, 90), (140, 170), (210, 230)]))
    b.append(sub(10, 100, 'liberación', '#c0392b', 9, 700, 'start') + sub(10, 182, 'superficie', '#1d4a8c', 9, 700, 'start'))
    b.append(sub(200, 214, 'el poro se abre, crece y la vesícula', '#444', 9.2) + sub(200, 227, 'se aplana en la membrana: sale todo', '#444', 9.2))
    b.append(sub(530, 214, 'el poro se abre y se vuelve a cerrar varias', '#444', 9.2) + sub(530, 227, 'veces: la misma vesícula se reutiliza', '#444', 9.2))
    return SVG(700, 236, ''.join(b))


# ===== Gráficas redibujadas de las diapositivas 16-22 =====
from graficas import Graf
import math as _m
from dibujos3d import linea as _ln, rotulo as _rt

def _escala(x, y, lv, tv, lh=None, th=None):
    s = _ln(x, y, x, y - lv, '#333', 1.3) + _rt(x + 4, y - lv / 2 + 3, tv, 8.5, 'start', '#333')
    if lh:
        s += _ln(x, y + 8, x + lh, y + 8, '#333', 1.3) + _rt(x + lh / 2, y + 20, th, 8.5, 'middle', '#333')
    return s

def _tit(x, y, t, col='#222', size=10.5):
    return _rt(x, y, t, size, 'middle', col, 700)

def fig_cap_corrientes():
    """Diapositiva 16: corriente capacitativa e iónica con despolarización pequeña y grande."""
    b = []
    b.append(_tit(150, 14, 'Despolarización pequeña (de −60 a −50 mV)'))
    g = Graf(40, 26, 220, 34, 0, 10, -62, -48)
    g.curva(lambda t: -60 if t < 1 or t > 9 else -50, n=400, color='#222', w=1.6)
    b.append(g.svg() + _rt(14, 46, 'V', 9, 'end', '#333') + _rt(34, 58, '−60', 8, 'end', '#666') + _rt(34, 32, '−50', 8, 'end', '#666'))
    h = Graf(40, 72, 220, 70, 0, 10, -1.2, 1.4)
    h.guia(y=0, x=10, color='#999', dash='3 3')
    def im(t):
        v = 0
        if t >= 1: v += 1.2 * _m.exp(-(t - 1) / 0.12) + (0.18 if t < 9 else 0)
        if t >= 9: v -= 1.0 * _m.exp(-(t - 9) / 0.12)
        return v
    h.curva(im, n=800, color='#6a3d9a', w=1.6)
    b.append(h.svg())
    b.append(_rt(34, 84, 'sale', 8, 'end', '#666') + _rt(34, 136, 'entra', 8, 'end', '#666') + _rt(34, 112, 'I', 9, 'end', '#333'))
    b.append(_rt(70, 80, 'I_c', 9, 'start', '#c0392b', 700) + _rt(150, 98, 'I_i (pequeña)', 9, 'middle', '#1d4a8c') + _rt(250, 140, 'I_c', 9, 'end', '#c0392b', 700))
    # fórmula
    b.append(_rt(470, 40, 'I_m = I_i + I_c', 13, 'middle', '#222', 700))
    b.append(_rt(470, 62, 'corriente iónica + corriente capacitativa', 9, 'middle', '#555'))
    b.append(_rt(470, 96, 'I_c = C_m · (dV ÷ dt): solo existe', 9.5, 'middle', '#c0392b'))
    b.append(_rt(470, 110, 'mientras el voltaje está cambiando', 9.5, 'middle', '#c0392b'))
    # grande
    b.append(_tit(345, 172, 'Despolarización grande (de −60 a 0 mV)'))
    G = Graf(40, 186, 270, 30, 0, 10, -62, 2)
    G.curva(lambda t: -60 if t < 1 else 0, n=400, color='#222', w=1.6)
    b.append(G.svg() + _rt(34, 196, 'V', 9, 'end', '#333'))
    H = Graf(40, 228, 270, 110, 0, 10, -1.6, 1.6)
    H.guia(y=0, x=10, color='#999', dash='3 3')
    def tot(t):
        if t < 1: return 0
        u = t - 1
        ina = -1.5 * (1 - _m.exp(-u / 0.35)) ** 3 * _m.exp(-u / 1.0)
        ik = 1.5 * (1 - _m.exp(-u / 1.6)) ** 4
        ic = 1.5 * _m.exp(-u / 0.08)
        return ina + ik + ic
    H.curva(tot, n=900, color='#6a3d9a', w=1.6)
    b.append(H.svg() + _rt(34, 240, 'sale', 8, 'end', '#666') + _rt(34, 334, 'entra', 8, 'end', '#666'))
    b.append(_rt(60, 236, 'I_c', 9, 'start', '#c0392b', 700) + _rt(110, 336, 'entra Na⁺', 9, 'start', '#1d4a8c') + _rt(300, 244, 'sale K⁺', 9, 'end', '#1d4a8c'))
    J = Graf(380, 228, 270, 110, 0, 10, -1.6, 1.6)
    J.guia(y=0, x=10, color='#999', dash='3 3')
    J.curva(lambda t: 0 if t < 1 else 1.5 * (1 - _m.exp(-(t - 1) / 1.6)) ** 4, n=600, color='#24774f', w=1.8)
    J.curva(lambda t: 0 if t < 1 else -1.5 * (1 - _m.exp(-(t - 1) / 0.35)) ** 3 * _m.exp(-(t - 1) / 1.0), n=600, color='#c0392b', w=1.8)
    b.append(J.svg())
    b.append(_rt(640, 244, 'I_K (medida con TTX)', 9, 'end', '#24774f', 700) + _rt(640, 330, 'I_Na (medida con TEA)', 9, 'end', '#c0392b', 700))
    b.append(_rt(345, 360, 'Eje horizontal: tiempo (escala de unos ms). Arriba de cada caso, el voltaje impuesto; debajo, la corriente.', 9, 'middle', '#444'))
    return SVG(690, 370, ''.join(b).replace('I_c', 'I꜀').replace('I_i', 'Iᵢ').replace('I_m', 'Iₘ').replace('C_m', 'Cₘ').replace('I_K', 'I(K⁺)').replace('I_Na', 'I(Na⁺)'))

def fig_montajes():
    """Diapositiva 17: los dos montajes de fijación de voltaje."""
    b = []
    for k, (tit, amp) in enumerate([('Medición de corrientes transmembrana (pipeta de patch clamp)', False), ('Medición de corrientes de amperometría (electrodo de carbono)', True)]):
        y = 30 + k * 120
        b.append(_rt(345, y - 12, tit, 10, 'middle', '#222', 700))
        b.append(f'<ellipse cx="110" cy="{y+45}" rx="70" ry="45" fill="#cfe8ec" stroke="#2a6f7a" stroke-width="1.4"/>')
        if not amp:
            b.append(f'<path d="M178,{y+38} L260,{y+28} L260,{y+62} L178,{y+52} Z" fill="#eef3f8" stroke="#555"/>')
            x0 = 260
        else:
            b.append(f'<circle cx="182" cy="{y+45}" r="8" fill="#fff" stroke="#2a6f7a" stroke-width="1.4"/>')
            b.append(f'<rect x="200" y="{y+39}" width="70" height="12" fill="#222"/>')
            for i in range(5):
                b.append(f'<circle cx="{190+i*3}" cy="{y+35-i*3}" r="1.3" fill="#c0392b"/>')
            x0 = 270
        b.append(_ln(x0, y + 45, 330, y + 45, '#333', 1.3))
        b.append(f'<path d="M330,{y+25} L330,{y+65} L380,{y+45} Z" fill="#fff" stroke="#333" stroke-width="1.3"/>' + _rt(347, y + 49, 'FBA', 9, 'middle', '#333', 700))
        b.append(_ln(380, y + 45, 430, y + 45, '#333', 1.3) + f'<circle cx="445" cy="{y+45}" r="14" fill="#fff" stroke="#333" stroke-width="1.3"/>' + _rt(445, y + 49, 'I', 11, 'middle', '#333', 700))
        b.append(f'<path d="M330,{y+45} L320,{y+45} L320,{y+12} L400,{y+12} L400,{y+45}" fill="none" stroke="#333" stroke-width="1"/>')
        txt = ('mide la corriente que cruza la membrana' if not amp else 'mide la corriente de las moléculas que se oxidan en la punta')
        b.append(_rt(475, y + 49, txt, 9, 'start', '#444'))
    return SVG(690, 262, ''.join(b))

def fig_cap_secrecion():
    """Diapositiva 18 B y C: capacidad y liberación medidas a la vez."""
    b = []
    b.append(_tit(170, 14, 'B. Toda la célula (escala de segundos)'))
    g = Graf(30, 30, 250, 70, 0, 60, -0.1, 1.1)
    g.curva(lambda t: 1 / (1 + _m.exp(-(t - 28) / 4)), color='#1d4a8c', w=1.8)
    b.append(g.svg() + _rt(30, 26, 'capacidad de la membrana celular', 9, 'start', '#1d4a8c', 700) + _escala(292, 80, 30, '10 pF'))
    h = Graf(30, 120, 250, 80, 0, 60, -0.05, 1.1)
    random.seed(3)
    h.curva(lambda t: max(0, _m.exp(-((t - 30) / 7) ** 2) + 0.07 * (random.random() - 0.5)) if t > 12 else 0.01 * random.random(), n=400, color='#c0392b', w=1.2)
    b.append(h.svg() + _rt(30, 128, 'liberación de serotonina', 9, 'start', '#c0392b', 700) + _escala(292, 165, 30, '10 µM', 40, '20 s'))
    b.append(_tit(520, 14, 'C. Detalle: vesícula a vesícula'))
    G = Graf(380, 30, 260, 80, 0, 10, -0.1, 4.3)
    G.curva(lambda t: sum(1 for s in (2.2, 4.8, 7.0, 8.8) if t > s), n=800, color='#1d4a8c', w=1.8)
    b.append(G.svg() + _rt(380, 26, 'capacidad', 9, 'start', '#1d4a8c', 700) + _escala(652, 95, 22, '100 fF'))
    H = Graf(380, 130, 260, 60, 0, 10, -0.1, 1.1)
    H.curva(lambda t: sum((0.9 * _m.exp(-(t - s) / 0.25) if t > s else 0) for s in (2.25, 4.85, 7.05, 8.85)), n=900, color='#c0392b', w=1.4)
    b.append(H.svg() + _rt(380, 128, 'corriente de amperometría', 9, 'start', '#c0392b', 700) + _escala(652, 185, 22, '100 pA', 20, '2 s'))
    for s in (2.2, 4.8, 7.0, 8.8):
        b.append(_ln(G.X(s), 30, G.X(s), 190, '#bbb', 0.8, '2 3'))
    return SVG(690, 220, ''.join(b))

def fig_poro_diapo():
    """Diapositivas 19 y 20: el poro de fusión."""
    b = []
    # tres estados
    for k, t in enumerate(['1. Poro cerrado', '2. Poro abierto', '3. Fusión completa']):
        x = 60 + k * 110
        b.append(_rt(x, 14, t, 9.5, 'middle', '#222', 700))
        b.append(_ln(x - 45, 80, x + 45, 80, '#a88a63', 4))
        if k < 2:
            b.append(f'<circle cx="{x}" cy="46" r="22" fill="#fdf6e8" stroke="#a88a63" stroke-width="3"/>')
            b.append(f'<rect x="{x-4}" y="66" width="8" height="18" fill="{"#7fb3c8" if k==0 else "#fff"}" stroke="#4a7d93"/>')
            for i in range(7):
                b.append(f'<circle cx="{x-10+(i%4)*7}" cy="{38+(i//4)*10}" r="2.3" fill="#3b3b8f"/>')
            if k == 1:
                for i in range(3):
                    b.append(f'<circle cx="{x-3+i*3}" cy="{90+i*5}" r="2.3" fill="#3b3b8f"/>')
        else:
            b.append(f'<path d="M{x-45},80 Q{x-30},80 {x-25},55 Q{x},20 {x+25},55 Q{x+30},80 {x+45},80" fill="#fdf6e8" stroke="#a88a63" stroke-width="3"/>')
            b.append(f'<rect x="{x-24}" y="78" width="48" height="6" fill="#fff"/>')
            for i in range(10):
                b.append(f'<circle cx="{x-18+(i%5)*9}" cy="{88+(i//5)*9}" r="2.3" fill="#3b3b8f"/>')
    # traza serotonina
    g = Graf(380, 20, 280, 80, 0, 10, -0.05, 1.1)
    g.curva(lambda t: 0 if t < 3 else (0.12 + 0.02 * _m.sin(t * 9) if t < 6.3 else 0.12 + 0.95 * _m.exp(-((t - 6.8) / 0.25) ** 2)), n=900, color='#222', w=1.6)
    b.append(g.svg() + _rt(380, 16, 'liberación de serotonina (amperometría)', 9, 'start', '#222', 700))
    b.append(_rt(g.X(4.6), g.Y(0.12) + 16, '«pie» (foot)', 9, 'middle', '#a87b14', 700) + _rt(g.X(6.8) + 8, g.Y(1.0), 'fusión completa', 9, 'start', '#c0392b', 700))
    # diapositiva 20 B
    b.append(_tit(170, 136, 'Medida del poro con la impedancia'))
    C = Graf(40, 150, 240, 30, 0, 10, -0.1, 1.1)
    C.curva(lambda t: 0 if t < 2 else 1 - _m.exp(-(t - 2) / 0.15), n=400, color='#1d4a8c', w=1.8)
    b.append(C.svg() + _rt(34, 168, 'Cₘ', 9, 'end', '#1d4a8c', 700) + _escala(292, 180, 20, '0,1 pF'))
    I = Graf(40, 192, 240, 30, 0, 10, -0.1, 1.1)
    I.curva(lambda t: 0 if t < 2 else _m.exp(-(t - 2) / 0.8) * (1 - _m.exp(-(t - 2) / 0.1)), n=400, color='#c0392b', w=1.8)
    b.append(I.svg() + _rt(34, 212, 'I', 9, 'end', '#c0392b', 700) + _escala(292, 222, 20, '10 pA', 48, '2 ms'))
    P = Graf(400, 150, 240, 100, -3, 12, 0, 8)
    P.ejes('ms', '')
    P.ticks_x([0, 5, 10])
    random.seed(5)
    P.curva(lambda t: (0.15 * random.random()) if t < 0 else (1.2 + 0.35 * t + 0.6 * (random.random() - 0.5)) if t < 2.3 else None, n=300, color='#6a3d9a', w=1.2)
    P.puntos([(2.3 + i * 0.45, 2.0 + i * 0.27) for i in range(20)], '#555', 1.4)
    b.append(P.svg())
    b.append(_rt(P.X(-2.8), P.Y(1.5), 'salto inicial', 8.5, 'start', '#6a3d9a') + _rt(P.X(-2.8), P.Y(0.8), '(≈ 500 pS)', 8.5, 'start', '#6a3d9a'))
    b.append(_rt(P.X(12), P.Y(7.9), 'diámetro del poro (nm), puntos', 8.5, 'end', '#555') + _rt(P.X(4), P.Y(5.6), 'conductancia del poro', 8.5, 'middle', '#6a3d9a'))
    for v in (0, 2, 4, 6, 8):
        b.append(_rt(P.X(12) + 6, P.Y(v) + 3, str(v), 8, 'start', '#555'))
    return SVG(690, 285, ''.join(b))

def fig_flicker():
    """Diapositiva 21: fusión con parpadeo y parpadeo aislado."""
    b = []
    for k, (tit, completa) in enumerate([('Fusión con parpadeo (termina en fusión completa)', True), ('Parpadeo aislado (fusión reversible)', False)]):
        x0 = 30 + k * 340
        b.append(_tit(x0 + 140, 14, tit))
        g = Graf(x0, 30, 280, 70, 0, 10, -0.05, 1.1)
        if completa:
            f = lambda t: 0 if t < 3 else (0.13 + 0.03 * _m.sin(t * 10) if t < 6.5 else 0.13 + 0.9 * _m.exp(-((t - 7) / 0.22) ** 2))
        else:
            f = lambda t: (0.14 + 0.04 * _m.sin(t * 9)) if 3 < t < 7.5 else 0
        g.curva(f, n=900, color='#c0392b', w=1.6)
        b.append(g.svg() + _rt(x0, 28, 'liberación de serotonina', 9, 'start', '#c0392b', 700))
        h = Graf(x0, 120, 280, 40, 0, 10, -0.1, 1.1)
        def s(t, c=completa):
            if c:
                if t > 6.5: return 1
                return 1 if (3 < t < 6.5 and int((t - 3) * 2.3) % 2 == 0) else 0
            return 1 if (3 < t < 7.5 and int((t - 3) * 2.3) % 2 == 0) else 0
        h.curva(s, n=1200, color='#1d4a8c', w=1.6)
        b.append(h.svg() + _rt(x0, 118, 'superficie de la célula (capacidad)', 9, 'start', '#1d4a8c', 700))
        b.append(_rt(x0 + 140, 182, 'el poro se abre y se cierra varias veces' + (' y al final se dilata' if completa else ' y no llega a dilatarse'), 9, 'middle', '#444'))
    return SVG(690, 192, ''.join(b))

def fig_beso_escape():
    """Diapositiva 22: fusión y colapso frente a beso y escape."""
    b = []
    estados = ['«Ensamblada»', '«Programada»', '«Montada»', 'Armada', '¡Fuego!', 'Beso… ¡escape!']
    for i, t in enumerate(estados):
        x = 70 + i * 105
        b.append(_ln(x - 50, 120, x + 50, 120, '#a88a63', 4))
        cy = 100 if i < 4 else 108
        b.append(f'<circle cx="{x}" cy="{cy}" r="15" fill="#dbe7f7" stroke="#2b5c9e" stroke-width="2"/>')
        if i >= 3:
            b.append(f'<rect x="{x-14}" y="{116}" width="8" height="10" fill="#7fb36b"/><rect x="{x+6}" y="{116}" width="8" height="10" fill="#7fb36b"/>')
        if i == 4:
            b.append(_rt(x + 22, 140, 'Ca²⁺', 9, 'start', '#c0392b', 700) + f'<circle cx="{x}" cy="{124}" r="3" fill="#c0392b"/>')
        b.append(_rt(x, 74, t, 9.5, 'middle', '#222', 700))
        if i < 5:
            b.append(f'<path d="M{x+20},{100} L{x+82},{100}" stroke="#555" stroke-width="1.2" marker-end="url(#fl17)"/>')
    b.append('<defs><marker id="fl17" markerUnits="userSpaceOnUse" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9 Z" fill="#555"/></marker></defs>')
    b.append('<rect x="320" y="40" width="370" height="100" rx="6" fill="none" stroke="#7fa7c9" stroke-dasharray="4 3"/>' + _rt(505, 34, 'conjunto «fácilmente liberable»', 9.5, 'middle', '#2b5c9e', 700))
    b.append(_rt(210, 34, 'maduración: adquieren la capacidad de fundirse', 9.5, 'middle', '#555'))
    b.append(f'<path d="M490,150 Q490,190 300,190 Q70,190 60,140" fill="none" stroke="#9b59b6" stroke-width="3" marker-end="url(#fl17)"/>' + _rt(280, 205, 'fusión y colapso: la vesícula se aplana y se recupera por endocitosis (vesículas recubiertas)', 9, 'middle', '#9b59b6', 700))
    b.append(f'<path d="M600,130 Q610,175 500,178 Q390,178 385,124" fill="none" stroke="#2e8b57" stroke-width="3" marker-end="url(#fl17)"/>' + _rt(520, 225, 'fusión por «beso y escape»: el poro se cierra y la vesícula', 9, 'middle', '#2e8b57', 700) + _rt(520, 238, 'vuelve sin colapsar, lista para otra vez', 9, 'middle', '#2e8b57', 700))
    return SVG(700, 248, ''.join(b))
