"""Figuras del Tema 16 (mediadores de las sinapsis químicas). Las usa gen_tema16.py."""
import sys, math, random
B = '/home/user/Javier-Falero-lvarez/biofisica'
for p in ('herramientas', 'apuntes/tema10', 'apuntes/tema11', 'apuntes/tema13', 'apuntes/tema14', 'apuntes/tema15'):
    sys.path.insert(0, f'{B}/{p}')
from figs_t15 import *          # SVG, caja_txt, terminal, canal_ca, helpers de T11, T13, T14
from figs_t15 import SVG, caja_txt, terminal, cil_v
from figs_t14 import fosfato

VIOL, ROSA = '#6b45a8', '#94365c'


def mito(cx, cy, rx=30, ry=15, txt=None):
    s = blob(cx, cy, rx, ry, 'mito', '', sombra_=False)
    s += (f'<path d="M{f(cx-rx*.7)},{f(cy)} q{f(rx*.12)},{f(-ry*.7)} {f(rx*.24)},0 t{f(rx*.24)},0 t{f(rx*.24)},0 t{f(rx*.24)},0 t{f(rx*.24)},0" '
          f'fill="none" stroke="#9c4a2c" stroke-width="1" opacity=".8"/>')
    if txt:
        s += rotulo(cx, cy + ry + 11, txt, 8.5, 'middle', '#9c4a2c', 700)
    return s


def denso(cx, cy, r=13):
    """Vesícula grande de centro denso (neuropéptidos)."""
    return (f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="#fbf3ff" stroke="#6b45a8" stroke-width="1.1"/>'
            f'<circle cx="{f(cx+1)}" cy="{f(cy+1)}" r="{f(r*.62)}" fill="url(#g_tn)"/>')


def transp(x, y, col='protK', ang=0):
    """Transportador de membrana (recaptación)."""
    return f'<g transform="rotate({ang} {f(x)} {f(y)})">' + canalito(x, y, 15, 24, col, False) + '</g>'


def post_base(x1, x2, yp, hondo=70):
    return (f'<path d="M{x1},{yp} L{x2},{yp} L{x2},{yp+hondo} L{x1},{yp+hondo} Z" fill="url(#g_post)"/>' + mem(x1, x2, yp))


def hueco(x, yp, w=34):
    return f'<rect x="{f(x-w/2)}" y="{f(yp-9)}" width="{w}" height="18" fill="#fff"/>'


def puntos(x1, x2, y1, y2, n, tipo='O', r=3, semilla=1):
    rnd = random.Random(semilla)
    return ''.join(esfera(rnd.uniform(x1, x2), rnd.uniform(y1, y2), r, tipo) for _ in range(n))


def caja_mol(x, y, w, nombre, formula, col='#3f67a8', fondo='#eef4ff'):
    return (f'<rect x="{f(x-w/2)}" y="{f(y-19)}" width="{w}" height="38" rx="9" fill="{fondo}" stroke="{col}" stroke-width="1.1"/>'
            + rotulo(x, y - 3, nombre, 10, 'middle', col, 700) + rotulo(x, y + 11, formula, 8, 'middle', '#444'))


# ====================================================================== 1. sinapsis rápida y lenta
def fig_rapida_lenta():
    b = []
    ym = 110
    # A: ionotrópica (receptor nicotínico)
    b.append(panel(0, 0, 0, 0, 'A', 'Sinapsis rápida (ionotrópica)'))
    b.append(mem(14, 330, ym))
    cx = 150
    b.append(hueco(cx, ym, 60) + canal_lig(cx, ym, True, 2))
    for k, x in enumerate((112, 128, 172, 190)):
        b.append(ion(x, 56 + (k % 2) * 10, 4.3, 'Na'))
    b.append(flecha([(cx, 60), (cx, ym + 38)], 2.6, '#9a6a08'))
    b.append(sub(cx, 168, 'entra Na⁺: despolariza', '#9a6a08', 9.5, 700))
    b.append(llamada(cx + 24, ym - 22, 230, 52, ['receptor nicotínico:', 'el receptor ES el canal'], 'start', '#333', 9.5))
    b.append(caja_txt(170, 196, ['Respuesta en milisegundos. Así actúan: acetilcolina', '(nicotínico), glutamato (NMDA, AMPA y kainato),',
                                 'GABA (receptor GABA tipo A) y glicina'], 9.2))
    # B: metabotrópica (receptor muscarínico, como en el corazón)
    x0 = 356
    b.append(panel(x0, 0, 0, 0, 'B', 'Sinapsis lenta (metabotrópica)'))
    b.append(mem(x0 + 10, x0 + 330, ym))
    rx, kx = x0 + 70, x0 + 260
    b.append(hueco(rx, ym, 66) + rec7(rx, ym, lig_=True, activo=True, esc=.85))
    b.append(hueco(kx, ym, 26) + canalito(kx, ym, 20, 34, 'protK', True))
    b.append(alfa(rx + 4, ym + 44, 'GTP', .75) + betagam(rx + 92, ym + 34, .8))
    b.append(flechita(rx + 108, ym + 30, kx - 14, ym + 14, '#1f6f62', 1.5))
    b.append(ion(kx, ym + 32, 4.3, 'K') + flecha([(kx, ym + 22), (kx, ym - 40)], 2.4, '#5b3a99'))
    b.append(sub(kx, ym - 50, 'sale K⁺', '#5b3a99', 9.5, 700))
    b.append(sub(rx - 8, ym - 34, 'receptor muscarínico', '#333', 9.5, 700))
    b.append(sub(rx + 100, ym + 66, 'proteína G (su βγ)', '#1f6f62', 9, 700))
    b.append(caja_txt(x0 + 170, 196, ['El receptor activa un segundo mensajero que abre o cierra', 'un canal: tarda más y dura más. Así actúan: acetilcolina',
                                      '(muscarínico), catecolaminas, GABA tipo B, glutamato metabotrópico'], 9.2))
    return SVG(700, 236, ''.join(b))


# ====================================================================== 2. el curso temporal de las dos respuestas
def fig_tiempos():
    b = []
    X0, Y0, W, H = 60, 20, 560, 120
    tx = lambda t: X0 + t * W / 400
    b.append(linea(X0, Y0 + H, X0 + W, Y0 + H, '#222', 1) + linea(X0, Y0, X0, Y0 + H, '#222', 1))
    for t in (0, 100, 200, 300, 400):
        b.append(rotulo(tx(t), Y0 + H + 14, str(t), 9, 'middle', '#333'))
    b.append(sub(X0 + W / 2, Y0 + H + 30, 'tiempo (ms)', '#333', 9.5))
    def curva(t1, t2, amp, t0=20):
        pts = []
        for i in range(0, 801):
            t = i / 2; tt = t - t0
            v = 0 if tt < 0 else amp * (math.exp(-tt / t1) - math.exp(-tt / t2))
            pts.append((tx(t), Y0 + H - 4 - v))
        return pts
    b.append(poli(curva(9, 1.2, 105), '#c0392b', 2.2) + poli(curva(160, 40, 130), '#1d4a8c', 2.2))
    b.append(sub(tx(46), Y0 + 6, 'rápida (ionotrópica): pocos ms', '#c0392b', 10, 700, 'start'))
    b.append(sub(tx(250), Y0 + 52, 'lenta (metabotrópica): cientos de ms', '#1d4a8c', 10, 700, 'start'))
    b.append(f'<path d="M{f(tx(20))},{Y0+H+2} l-4,8 h8 Z" fill="#555"/>')
    b.append(f'<text x="{X0-22}" y="{Y0+H/2}" font-size="9" text-anchor="middle" transform="rotate(-90 {X0-22} {Y0+H/2})" fill="#333">potencial postsináptico</text>')
    return SVG(640, 176, ''.join(b))


# ====================================================================== 3. los neuropéptidos salen de cortar un precursor
def fig_precursor():
    b = []
    tramos = [('gris', 5, ''), ('Na', 9, 'ACTH'), ('pos', 2, ''), ('gris', 4, ''), ('Cl', 6, 'α-MSH'), ('pos', 2, ''), ('K', 8, 'β-endorfina')]
    x, y = 26, 74
    pos = []
    b.append(sub(350, 18, 'Precursor: proopiomelanocortina (POMC), una proteína grande', '#222', 10.5, 700))
    for tipo, n, nom in tramos:
        x0 = x
        for i in range(n):
            b.append(esfera(x, y + 6 * math.sin(x / 11), 7.2, tipo))
            x += 17
        pos.append((x0, x - 17, tipo, nom))
    # cortes (proteasas) en los pares de aminoácidos básicos
    for (x0, x1, tipo, nom) in pos:
        if tipo == 'pos':
            xm = (x0 + x1) / 2
            b.append(blob(xm, y - 30, 18, 10, 'pka', 'proteasa', 6.5))
            b.append(f'<path d="M{f(xm)},{y-20} L{f(xm)},{y-10}" stroke="#94365c" stroke-width="1.4"/>')
    b.append(sub(350, y + 30, 'las proteasas cortan en las parejas de aminoácidos básicos (Lys-Arg, en rojo)', '#94365c', 9.2))
    b.append(flecha([(350, y + 38), (350, y + 62)], 3, '#777'))
    # trozos resultantes
    xs = 70
    for (x0, x1, tipo, nom) in pos:
        if not nom:
            continue
        n = round((x1 - x0) / 17) + 1
        w = n * 15
        for i in range(n):
            b.append(esfera(xs + i * 15, y + 92, 6.4, tipo))
        b.append(sub(xs + w / 2 - 7, y + 116, nom, '#333', 10, 700))
        xs += w + 70
    b.append(sub(350, y + 140, 'De un solo precursor salen varios neuropéptidos distintos, ya dentro de la vesícula', '#444', 9.5))
    return SVG(700, 226, ''.join(b))


# ====================================================================== 4. colocalización: vesículas pequeñas y grandes
def fig_colocalizacion():
    b = []
    for k, (tit, alta) in enumerate([('Baja frecuencia', False), ('Alta frecuencia (ráfaga)', True)]):
        x0 = 6 + k * 348
        cx = x0 + 160
        b.append(sub(cx, 14, tit, '#222', 11, 700))
        # mini registro de potenciales de acción
        for j in range(5 if alta else 2):
            xx = x0 + 22 + j * (8 if alta else 30)
            b.append(f'<path d="M{xx},44 l2,-16 l2,16" fill="none" stroke="#c0392b" stroke-width="1.3"/>')
        b.append(linea(x0 + 14, 44, x0 + 90, 44, '#c0392b', 1.1))
        b.append(terminal(cx, 22, 250, 150))
        for x, y in ((cx - 50, 92), (cx + 52, 98), (cx + 6, 82)):
            b.append(denso(x, y, 14))
        for x in (cx - 70, cx - 40, cx - 10, cx + 20, cx + 50, cx + 80):
            b.append(vesicula(x, 152, 8))
        yb = 172
        b.append(puntos(cx - 80, cx + 90, yb + 6, yb + 30, 14, 'O', 2.8, 3 + k))
        if alta:
            b.append(puntos(cx - 70, cx + 80, yb + 8, yb + 30, 8, 'K', 3.6, 9))
            b.append(denso(cx - 20, yb - 6, 12))
        b.append(post_base(x0 + 20, x0 + 300, yb + 46, 30))
        txt = (['solo se liberan las vesículas pequeñas', '(neurotransmisor clásico)'] if not alta else
               ['se liberan también las vesículas grandes:', 'sale el neuropéptido (bolitas moradas)'])
        b.append(caja_txt(cx, yb + 98, txt, 9.5, '#444'))
    b.append(denso(150, 312, 11) + sub(168, 316, 'vesícula grande de centro denso: neuropéptido', VIOL, 9.5, 700, 'start'))
    b.append(vesicula(430, 312, 8) + sub(446, 316, 'vesícula pequeña: neurotransmisor', AZ, 9.5, 700, 'start'))
    return SVG(700, 326, ''.join(b))


# ====================================================================== 5. síntesis y degradación de la acetilcolina (reacciones)
def fig_ach_reac():
    b = []
    b.append(sub(10, 18, 'En la neurona (terminal presináptico):', '#222', 10.5, 700, 'start'))
    y = 52
    b.append(caja_mol(70, y, 120, 'acetil-CoA', 'CH₃–CO–S–CoA', '#9c4a2c', '#fff3ec'))
    b.append(sub(140, y + 4, '+', '#222', 14, 700))
    b.append(caja_mol(220, y, 136, 'colina', 'HO–CH₂–CH₂–N⁺(CH₃)₃', '#9a6a08', '#fff8e6'))
    b.append(flecha([(296, y), (382, y)], 2.6, '#3f7d2c'))
    b.append(sub(339, y - 12, 'colina', '#3f7d2c', 8.5, 700) + sub(339, y + 18, 'acetiltransferasa', '#3f7d2c', 8.5, 700) + sub(339, y + 29, '(ChAT)', '#3f7d2c', 8.5, 700))
    b.append(caja_mol(492, y, 200, 'acetilcolina (ACh)', 'CH₃–CO–O–CH₂–CH₂–N⁺(CH₃)₃', '#c0392b', '#ffeeee'))
    b.append(sub(604, y + 4, '+', '#222', 14, 700))
    b.append(caja_mol(650, y, 70, 'CoA', 'coenzima A', '#555', '#f3f3f3'))
    b.append(sub(10, 108, 'En la hendidura sináptica:', '#222', 10.5, 700, 'start'))
    y = 142
    b.append(caja_mol(120, y, 200, 'acetilcolina (ACh)', 'CH₃–CO–O–CH₂–CH₂–N⁺(CH₃)₃', '#c0392b', '#ffeeee'))
    b.append(flecha([(226, y), (336, y)], 2.6, '#3f7d2c'))
    b.append(sub(281, y - 12, 'acetilcolinesterasa', '#3f7d2c', 8.5, 700) + sub(281, y + 18, '(AChE)', '#3f7d2c', 8.5, 700))
    b.append(caja_mol(406, y, 120, 'acetato', 'CH₃–COOH', '#555', '#f3f3f3'))
    b.append(sub(476, y + 4, '+', '#222', 14, 700))
    b.append(caja_mol(556, y, 136, 'colina', 'HO–CH₂–CH₂–N⁺(CH₃)₃', '#9a6a08', '#fff8e6'))
    b.append(sub(556, y + 34, 'se recapta y se vuelve a usar', '#9a6a08', 9, 700))
    return SVG(700, 186, ''.join(b))


# ====================================================================== 6. la sinapsis colinérgica completa
def fig_colinergica():
    b = []
    cx, top, w, h = 250, 6, 360, 200
    yb = top + h
    yp = yb + 70
    b.append(terminal(cx, top, w, h))
    b.append(mito(170, 96, 34, 16, 'mitocondria'))
    b.append(sub(170, 70, 'glucosa → acetil-CoA', '#9c4a2c', 8.5, 700))
    b.append(blob(270, 110, 22, 13, 'enz', 'ChAT', 8))
    b.append(flechita(205, 98, 246, 106, '#9c4a2c', 1.3))
    for x in (230, 275, 320):
        b.append(vesicula(x, 172, 10))
    b.append(flechita(282, 122, 276, 158, '#3f7d2c', 1.3))
    # transportador de colina
    tx = 130
    b.append(f'<rect x="{tx-10}" y="{yb-46}" width="20" height="26" fill="url(#g_term)"/>' + canalito(tx, yb - 36, 15, 24, 'protNa', False))
    b.append(flechita(tx, yb - 22, tx + 10, yb - 56, '#9a6a08', 1.3) + flechita(tx + 14, yb - 66, 244, 114, '#9a6a08', 1.1, '3,2'))
    # liberación
    b.append(puntos(240, 340, yb + 8, yb + 50, 16, 'O', 3, 5))
    # acetilcolinesterasa en la hendidura
    b.append(blob(180, yb + 34, 24, 13, 'enz', 'AChE', 8))
    b.append(esfera(150, yb + 30, 3.2, 'Na') + esfera(144, yb + 20, 3.2, 'Na') + esfera(156, yb + 14, 3.2, 'gris'))
    b.append(flechita(150, yb + 12, tx + 4, yb - 6, '#9a6a08', 1.3))
    # receptores postsinápticos
    b.append(post_base(40, 460, yp, 66))
    b.append(hueco(290, yp) + receptor(290, yp + 4, 'protK', True, lig=True))
    b.append(hueco(380, yp, 66) + rec7(380, yp, lig_=True, activo=True, esc=.8))
    b.append(sub(290, yp + 46, 'nicotínico (N)', AZ, 9, 700) + sub(380, yp + 46, 'muscarínico (M)', ROSA, 9, 700))
    # rótulos
    b.append(llamada(250, 110, 480, 66, ['colina acetiltransferasa (ChAT):', 'fabrica la acetilcolina'], 'start', '#3f7d2c', 9.5))
    b.append(llamada(322, 172, 480, 140, ['vesículas con acetilcolina'], 'start', AZ, 9.5))
    b.append(llamada(200, yb + 34, 480, yb + 20, ['acetilcolinesterasa (AChE): rompe', 'la ACh en acetato + colina'], 'start', '#3f7d2c', 9.5))
    b.append(llamada(tx, yb - 36, 14, 40, ['transportador', 'de colina'], 'start', '#9a6a08', 9.5))
    b.append(sub(250, yp + 84, 'célula postsináptica (neurona, músculo o glándula)', '#2f6f5c', 9.5, 700))
    return SVG(700, yp + 92, ''.join(b))


# ====================================================================== 7. receptores nicotínico y muscarínico
def fig_nic_musc():
    b = []
    ym = 96
    for k, (tit, ag, an, col) in enumerate([('Receptor nicotínico', 'nicotina', 'curare', AZ), ('Receptor muscarínico', 'muscarina', 'atropina', ROSA)]):
        x0 = 6 + k * 348
        cx = x0 + 120
        b.append(sub(x0 + 120, 16, tit, col, 11.5, 700))
        b.append(mem(x0 + 10, x0 + 330, ym))
        if k == 0:
            b.append(hueco(cx, ym, 60) + canal_lig(cx, ym, True, 2))
            b.append(ion(cx, ym - 44, 4.3, 'Na') + flecha([(cx, ym - 36), (cx, ym + 36)], 2.2, '#9a6a08'))
        else:
            b.append(hueco(cx, ym, 66) + rec7(cx, ym, lig_=True, activo=True, esc=.85) + protG(cx + 8, ym + 9, 'GTP', 'abg', .72))
        # agonista y antagonista
        b.append(lig(x0 + 238, 30, 7, 'cam') + sub(x0 + 252, 34, f'agonista: {ag}', '#24774f', 9.5, 700, 'start'))
        b.append(sub(x0 + 252, 46, '(lo activa)', '#555', 9, 400, 'start'))
        b.append(f'<rect x="{x0+231}" y="{55}" width="14" height="14" rx="3" fill="#c0392b"/>' + sub(x0 + 252, 66, f'antagonista: {an}', '#c0392b', 9.5, 700, 'start'))
        b.append(sub(x0 + 252, 78, '(lo bloquea)', '#555', 9, 400, 'start'))
        txt = (['ionotrópico: entra Na⁺ (y otros iones pequeños)', 'músculo esquelético (placa motora) y ganglios'] if k == 0 else
               ['metabotrópico (proteína G): subtipos M1 a M5', 'M1, M3, M4, M5: ↑IP₃ y DAG · M2 (corazón): ↓AMPc, ↑K⁺'])
        b.append(caja_txt(x0 + 170, 176, txt, 9.3, '#444'))
    return SVG(700, 206, ''.join(b))


def caja_r(x, y, w, h, lineas, col='#3f67a8', fondo='#eef4ff', size=9.2, negrita_primera=True):
    s = f'<rect x="{f(x-w/2)}" y="{f(y)}" width="{w}" height="{h}" rx="8" fill="{fondo}" stroke="{col}" stroke-width="1.1"/>'
    y0 = y + h / 2 - (len(lineas) - 1) * (size + 3) / 2 + size * .35
    for i, t in enumerate(lineas):
        s += rotulo(x, y0 + i * (size + 3), t, size, 'middle', col if (i == 0 and negrita_primera) else '#333', 700 if (i == 0 and negrita_primera) else 400)
    return s


# ====================================================================== 8 y 16. ciclos del glutamato y del GABA (terminal, glía, célula postsináptica)
def fig_ciclo(gaba=False):
    b = []
    cx, top, w, h = 210, 6, 330, 196
    yb = top + h
    yp = yb + 66
    nt = 'GABA' if gaba else 'glutamato'
    colnt = '#24774f' if gaba else '#c0392b'
    tipo = 'Cl' if gaba else 'O'
    b.append(terminal(cx, top, w, h))
    b.append(sub(cx, 40, 'TERMINAL PRESINÁPTICO', '#a5574a', 9, 700))
    # metabolismo dentro del terminal
    b.append(mito(128, 132, 28, 14) + sub(140, 160, 'ciclo de Krebs', '#9c4a2c', 8.5, 700))
    b.append(sub(150, 100, 'α-cetoglutarato', '#9c4a2c', 8.5, 700))
    b.append(flechita(150, 104, 186, 112, '#9c4a2c', 1.1))
    b.append(pill(214, 116, 'glutamato', '#c0392b', 8))
    b.append(pill(300, 84, 'glutamina', '#7a5a2e', 8))
    b.append(flechita(286, 92, 244, 110, '#7a5a2e', 1.2) + sub(292, 108, 'glutaminasa', '#7a5a2e', 8, 700, 'start'))
    if gaba:
        b.append(flechita(214, 124, 214, 140, '#24774f', 1.3) + sub(220, 136, 'glutamato descarboxilasa (GAD)', '#24774f', 8, 700, 'start'))
        b.append(pill(214, 150, 'GABA', '#24774f', 8))
    for x in (184, 224, 264):
        b.append(vesicula(x, 178, 9))
    b.append(puntos(170, 290, yb + 6, yb + 40, 14, tipo, 3, 2))
    # recaptación al terminal
    tx = 66
    b.append(f'<rect x="{tx-9}" y="{yb-44}" width="18" height="26" fill="url(#g_term)"/>' + canalito(tx, yb - 34, 14, 22, 'protNa', False))
    b.append(flechita(tx + 6, yb + 2, tx, yb - 50, colnt, 1.4) + sub(tx - 4, yb + 18, 'recaptación', colnt, 8.5, 700, 'end'))
    # glía
    gx, gy = 560, 140
    b.append(celula(gx, gy, 128, 96, nucleo=False, g='glia'))
    b.append(sub(gx + 20, 64, 'CÉLULA DE GLÍA', '#4a7590', 9, 700))
    b.append(canalito(436, 180, 14, 22, 'protNa', False))
    b.append(flechita(300, yb + 20, 428, 186, colnt, 1.4, '3,2') + sub(372, yb + 28, 'recaptación por la glía', colnt, 8.5, 700))
    if gaba:
        b.append(pill(500, 182, 'GABA', '#24774f', 8))
        b.append(flechita(518, 176, 548, 156, '#24774f', 1.2) + sub(560, 176, 'GABA transaminasa', '#24774f', 7.8, 700, 'start'))
        b.append(sub(566, 148, 'semialdehído succínico', '#7a5a2e', 8, 700))
        b.append(flechita(566, 138, 566, 124, '#7a5a2e', 1.1) + sub(566, 116, 'Krebs → α-cetoglutarato', '#9c4a2c', 8, 700))
        b.append(flechita(566, 106, 566, 96, '#7a5a2e', 1.1) + pill(566, 86, 'glutamato', '#c0392b', 7.5))
        b.append(flechita(534, 86, 512, 86, '#7a5a2e', 1.2))
        b.append(sub(500, 68, 'glutamina sintetasa', '#7a5a2e', 7.8, 700))
        gl = (482, 88)
    else:
        b.append(pill(500, 176, 'glutamato', '#c0392b', 8))
        b.append(flechita(520, 166, 552, 126, '#7a5a2e', 1.3) + sub(560, 150, 'glutamina sintetasa', '#7a5a2e', 8, 700, 'start'))
        gl = (560, 112)
    b.append(pill(gl[0], gl[1] - 2, 'glutamina', '#7a5a2e', 8))
    # la glutamina vuelve al terminal
    b.append(f'<path d="M{gl[0]-28},{gl[1]-10} C{gl[0]-80},{20} {360},{30} {316},{74}" fill="none" stroke="#7a5a2e" stroke-width="1.5" stroke-dasharray="4,3" marker-end="url(#pk)"/>')
    b.append(sub(420, 26, 'la glutamina vuelve al terminal', '#7a5a2e', 8.5, 700))
    # postsináptica
    b.append(post_base(20, 410, yp, 56))
    b.append(hueco(230, yp) + receptor(230, yp + 4, 'protCl' if gaba else 'protG', True, lig=True))
    b.append(sub(230, yp + 44, f'receptor de {nt}', '#2f6f5c', 9, 700))
    return SVG(700, yp + 60, ''.join(b))


def fig_ciclo_glu():
    return fig_ciclo(False)


def fig_ciclo_gaba():
    return fig_ciclo(True)


# ====================================================================== 9. los receptores del glutamato
def fig_receptores_glu():
    b = []
    ym = 100
    b.append(mem(10, 690, ym))
    b.append(sub(200, 18, 'IONOTRÓPICOS (el receptor es un canal)', '#222', 10.5, 700))
    b.append(sub(560, 18, 'METABOTRÓPICOS (proteína G)', '#222', 10.5, 700))
    for x, col, nom, ions, mg in [(80, 'protK', 'AMPA', ['entra Na⁺', '(y sale K⁺)'], False), (200, 'protG', 'NMDA', ['entran Na⁺ y Ca²⁺', 'tapón de Mg²⁺; necesita', 'glicina como coagonista'], False),
                                  (320, 'protCl', 'kainato', ['entra Na⁺', '(y sale K⁺)'], False)]:
        b.append(hueco(x, ym) + receptor(x, ym + 4, col, True, lig=True))
        b.append(sub(x, 46, f'receptor {nom}', '#222', 9.5, 700))
        b.append(ion(x, ym + 30, 4, 'Na'))
        if nom == 'NMDA':
            b.append(ion(x + 10, ym + 36, 4.4, 'Ca') + esfera(x - 22, ym - 34, 4, 'K', txt='g', tsize=5))
        for k, t in enumerate(ions):
            b.append(sub(x, ym + 56 + k * 12, t, '#444', 8.8, 700 if k == 0 else 400))
    rx = 520
    b.append(hueco(rx, ym, 66) + rec7(rx, ym, lig_=True, activo=True, esc=.85) + protG(rx + 6, ym + 9, 'GTP', 'abg', .72))
    b.append(sub(rx, 46, 'receptor metabotrópico (mGluR)', '#222', 9.5, 700))
    b.append(blob(460, 186, 26, 14, 'plc', 'PLC', 9) + flechita(500, 150, 474, 172, '#28568f', 1.3))
    b.append(blob(610, 186, 26, 14, 'ac', 'AC', 9) + flechita(546, 150, 590, 172, '#55388f', 1.3) + sub(600, 164, '−', '#c0392b', 14, 700))
    b.append(sub(460, 214, 'grupo I: fosfolipasa C', '#28568f', 8.8, 700) + sub(460, 226, '(↑IP₃ y DAG)', '#444', 8.8))
    b.append(sub(610, 214, 'grupos II y III: inhiben', '#55388f', 8.8, 700) + sub(610, 226, 'la adenilil ciclasa (↓AMPc)', '#444', 8.8))
    b.append(sub(540, 246, '8 tipos, en 3 grupos', '#555', 9))
    return SVG(700, 256, ''.join(b))


# ====================================================================== 10. el glutamato y la muerte neuronal
def fig_excitotox():
    b = []
    ym = 90
    b.append(sub(150, 16, 'Una espina con demasiado glutamato', '#222', 10.5, 700))
    b.append(post_base(14, 290, ym, 130))
    b.append(puntos(20, 284, 26, ym - 32, 34, 'O', 3, 4))
    for x in (70, 150, 230):
        b.append(hueco(x, ym) + receptor(x, ym + 4, 'protG', True, lig=True))
    rnd = random.Random(5)
    for _ in range(22):
        b.append(ion(rnd.uniform(30, 276), rnd.uniform(ym + 30, ym + 120), 3.6, 'Ca'))
    b.append(sub(150, ym + 146, 'los receptores NMDA no paran de abrirse', '#444', 9.2) + sub(150, ym + 159, 'y la célula se llena de Ca²⁺', '#444', 9.2))
    pasos = [('1. Hipoxia (falta O₂) o isquemia', 'falta ATP', '#555', '#f3f3f3'),
             ('2. Fallan las bombas y la recaptación', 'el glutamato se acumula en la hendidura', '#7a5a2e', '#fbf3e6'),
             ('3. Receptores NMDA abiertos sin parar', 'la célula está despolarizada: no hay Mg²⁺', '#3f7d2c', '#effaea'),
             ('4. Entra muchísimo Ca²⁺', '', '#1d6d8c', '#e9f6fb'),
             ('5. El Ca²⁺ activa enzimas dañinas', 'proteasas, lipasas, endonucleasas, NO sintasa', '#94365c', '#fdeef4'),
             ('6. Muerte neuronal', 'y la neurona rota suelta más glutamato', '#c0392b', '#ffecec')]
    for i, (t1, t2, col, fon) in enumerate(pasos):
        y = 8 + i * 42
        b.append(caja_r(500, y, 300, 34, [t1] + ([t2] if t2 else []), col, fon, 9))
        if i < 5:
            b.append(flechita(500, y + 34, 500, y + 42, '#666', 1.3))
    b.append(f'<path d="M650,{8+5*42+17} C690,{8+5*42+17} 690,{8+2*42+17} 652,{8+2*42+17}" fill="none" stroke="#c0392b" stroke-width="1.5" stroke-dasharray="4,3" marker-end="url(#pk)"/>')
    b.append(sub(672, 8 + 4 * 42 - 4, 'círculo', '#c0392b', 8.5, 700) + sub(672, 8 + 4 * 42 + 8, 'vicioso', '#c0392b', 8.5, 700))
    return SVG(700, 262, ''.join(b))


# ====================================================================== 11. síntesis de las catecolaminas
def fig_catecol():
    b = []
    y = 96
    mols = [('Tirosina', 'hsp', '#444'), ('L-DOPA', 'horm', '#5a4400'), ('Dopamina', 'pkc', '#4a3400'), ('Noradrenalina', 'pka', '#fff'), ('Adrenalina', 'lig', '#fff')]
    enz = [('tirosina', 'hidroxilasa', '(paso limitante)'), ('DOPA', 'descarboxilasa', ''), ('dopamina', 'β-hidroxilasa', '(en la vesícula)'), ('PNMT', '', '')]
    cambio = ['+OH al anillo', '−CO₂', '+OH a la cadena', '+CH₃ al N']
    xs = [64, 206, 348, 490, 632]
    for i, (n, g, tc) in enumerate(mols):
        b.append(blob(xs[i], y, 58, 22, g, n, 10.5, tc=tc))
    for i in range(4):
        x1, x2 = xs[i] + 58, xs[i + 1] - 58
        b.append(flecha([(x1 + 2, y), (x2 - 2, y)], 2.6, '#555'))
        xm = (xs[i] + xs[i + 1]) / 2
        e = [t for t in enz[i] if t]
        for k, t in enumerate(e):
            b.append(sub(xm, 30 + k * 12, t, '#3f7d2c' if k < 2 else '#777', 8.8, 700 if k < 2 else 400))
        b.append(sub(xm, y + 38, cambio[i], '#94365c', 8.8, 700))
    b.append(sub(xs[0], y + 38, '(aminoácido)', '#777', 8.8))
    # dónde termina la vía
    for x, t1, t2 in [(xs[2], 'neuronas', 'dopaminérgicas'), (xs[3], 'neuronas', 'noradrenérgicas'), (xs[4], 'médula', 'suprarrenal')]:
        b.append(f'<path d="M{x},{y+48} L{x},{y+62}" stroke="#999" stroke-width="1"/>')
        b.append(sub(x, y + 76, t1, '#555', 9, 700) + sub(x, y + 88, t2, '#555', 9, 700))
    b.append(sub(350, y + 112, 'Cada neurona tiene las enzimas hasta el paso que le toca: la vía se para en su neurotransmisor', '#444', 9.2))
    b.append(sub(300, 14, 'PNMT = feniletanolamina N-metiltransferasa', '#777', 8.5, 400, 'start') if False else '')
    return SVG(700, 216, ''.join(b))


# ====================================================================== 12. la sinapsis noradrenérgica
def fig_noradrenergica():
    b = []
    cx, top, w, h = 240, 6, 360, 206
    yb = top + h
    yp = yb + 72
    b.append(terminal(cx, top, w, h))
    b.append(pill(166, 88, 'tirosina', '#555', 7.5) + flechita(194, 88, 210, 88, '#555', 1.1))
    b.append(pill(232, 88, 'DOPA', '#9a6a08', 7.5) + flechita(252, 88, 266, 88, '#555', 1.1))
    b.append(pill(298, 88, 'dopamina', '#8a6416', 7.5) + flechita(300, 98, 302, 134, '#8a6416', 1.2))
    b.append(f'<circle cx="300" cy="160" r="24" fill="#f3f8ff" stroke="#3f67a8" stroke-width="1.2"/>' + rotulo(300, 158, 'NA', 10, 'middle', ROSA, 700) + rotulo(300, 170, 'DβH · ATP', 6.8, 'middle', '#555', 700))
    for x in (230, 196):
        b.append(vesicula(x, 176, 10))
    b.append(mito(130, 140, 26, 13) + sub(130, 122, 'MAO', '#9c4a2c', 8.5, 700))
    # autorreceptor alfa 2 en el terminal, mirando a la hendidura
    ax = 158
    b.append(f'<g transform="rotate(180 {ax} {yb-12})">' + rec7(ax, yb - 12, lig_=True, activo=True, esc=.6) + '</g>')
    b.append(flechita(ax + 12, yb - 32, 186, 182, '#c0392b', 1.3) + sub(176, 202, '−', '#c0392b', 13, 700))
    # recaptación 1
    rx = 350
    b.append(canalito(rx, yb - 18, 14, 22, 'protNa', False) + flechita(rx + 4, yb + 10, rx - 6, yb - 36, ROSA, 1.4))
    b.append(flechita(rx - 10, yb - 40, 148, 146, ROSA, 1.1, '3,2'))
    # liberación
    b.append(puntos(200, 330, yb + 6, yb + 50, 16, 'K', 3.2, 7))
    # postsináptica
    b.append(post_base(30, 470, yp, 76))
    b.append(hueco(240, yp, 66) + rec7(240, yp, lig_=True, activo=True, esc=.8))
    b.append(canalito(380, yp, 14, 22, 'protNa', False) + flechita(372, yp - 30, 380, yp + 28, ROSA, 1.4))
    b.append(blob(402, yp + 52, 24, 12, 'enz', 'COMT', 8) + mito(320, yp + 46, 24, 11) + sub(320, yp + 66, 'MAO', '#9c4a2c', 8.5, 700))
    b.append(sub(240, yp + 48, 'receptor adrenérgico', '#2f6f5c', 9, 700))
    # rótulos
    b.append(llamada(324, 160, 486, 120, ['vesícula: la dopamina β-hidroxilasa (DβH)', 'convierte la dopamina en noradrenalina'], 'start', AZ, 9.2))
    b.append(llamada(ax, yb - 4, 486, 196, ['receptor α2 presináptico: frena', 'la liberación de más noradrenalina'], 'start', '#c0392b', 9.2))
    b.append(llamada(330, yb + 30, 486, yb + 30, ['se liberan NA + DβH + ATP'], 'start', ROSA, 9.2))
    b.append(llamada(rx, yb - 18, 486, 56, ['recaptación 1: vuelve al terminal', '(y la MAO de la mitocondria la degrada)'], 'start', ROSA, 9.2))
    b.append(llamada(386, yp + 8, 486, yp + 22, ['recaptación 2: a la célula', 'postsináptica (COMT y MAO)'], 'start', ROSA, 9.2))
    return SVG(700, yp + 84, ''.join(b))


# ====================================================================== 13. afinidad de los receptores adrenérgicos
def fig_afinidad_adr():
    b = []
    X0, Y0, H = 60, 26, 130
    grupos = [('α (α1 y α2)', 0.9, 0.62), ('β1', 0.78, 0.86), ('β2', 0.12, 0.95)]
    b.append(linea(X0, Y0 + H, 470, Y0 + H, '#222', 1) + linea(X0, Y0, X0, Y0 + H, '#222', 1))
    for i, (nom, na, a) in enumerate(grupos):
        x = X0 + 30 + i * 136
        for k, (v, col) in enumerate(((na, ROSA), (a, '#c0392b'))):
            hh = v * (H - 10)
            b.append(f'<rect x="{x+k*46}" y="{f(Y0+H-hh)}" width="38" height="{f(hh)}" rx="3" fill="{col}" opacity="{.95 if k else .75}"/>')
        b.append(sub(x + 42, Y0 + H + 16, nom, '#222', 10.5, 700))
    b.append(f'<rect x="300" y="6" width="12" height="12" fill="{ROSA}" opacity=".75"/>' + sub(318, 16, 'noradrenalina', ROSA, 10, 700, 'start'))
    b.append(f'<rect x="400" y="6" width="12" height="12" fill="#c0392b"/>' + sub(418, 16, 'adrenalina', '#c0392b', 10, 700, 'start'))
    b.append(f'<text x="{X0-14}" y="{Y0+H/2}" font-size="9" text-anchor="middle" transform="rotate(-90 {X0-14} {Y0+H/2})" fill="#333">afinidad (idea cualitativa)</text>')
    b.append(sub(265, Y0 + H + 36, 'α: más por la noradrenalina · β1: algo más por la adrenalina', '#444', 10))
    b.append(sub(265, Y0 + H + 50, 'β2: muchísimo más por la adrenalina', '#444', 10))
    return SVG(500, 216, ''.join(b))


# ====================================================================== 14. la sinapsis dopaminérgica y sus receptores
def fig_dopamina():
    b = []
    cx, top, w, h = 350, 6, 330, 130
    yb = top + h
    yp = yb + 64
    b.append(terminal(cx, top, w, h))
    b.append(pill(300, 70, 'tirosina → DOPA → dopamina', '#8a6416', 7.5))
    for x in (310, 350, 390):
        b.append(vesicula(x, 112, 9))
    b.append(mito(250, 104, 22, 11) + sub(250, 88, 'MAO', '#9c4a2c', 8.5, 700))
    b.append(canalito(440, yb - 14, 14, 22, 'protNa', False) + flechita(446, yb + 12, 438, yb - 30, '#8a6416', 1.4))
    b.append(sub(456, yb + 22, 'recaptación', '#8a6416', 9, 700, 'start'))
    b.append(puntos(280, 420, yb + 6, yb + 44, 14, 'Na', 3, 8))
    b.append(post_base(20, 680, yp, 120))
    # D1: Gs, sube el AMPc
    x1 = 170
    b.append(hueco(x1, yp, 66) + rec7(x1, yp, lig_=True, activo=True, esc=.8) + alfa(x1 + 10, yp + 44, 'GTP', .7))
    b.append(blob(x1 + 90, yp + 50, 24, 13, 'ac', 'AC', 9) + flechita(x1 + 30, yp + 46, x1 + 64, yp + 50, '#3f7d2c', 1.3) + sub(x1 + 50, yp + 40, '+', '#3f7d2c', 13, 700))
    b.append(pill(x1 + 90, yp + 82, '↑ AMPc', '#3f7d2c', 8.5))
    b.append(sub(x1, yp - 34, 'receptores D1 y D5', '#3f7d2c', 10, 700))
    # D2: Gi, baja el AMPc, abre K+ y cierra Ca2+
    x2 = 470
    b.append(hueco(x2, yp, 66) + rec7(x2, yp, lig_=True, activo=True, esc=.8) + alfa(x2 + 10, yp + 44, 'GTP', .7))
    b.append(blob(x2 + 90, yp + 50, 24, 13, 'ac', 'AC', 9) + flechita(x2 + 30, yp + 46, x2 + 64, yp + 50, '#c0392b', 1.3) + sub(x2 + 50, yp + 40, '−', '#c0392b', 15, 700))
    b.append(pill(x2 + 90, yp + 82, '↓ AMPc', '#c0392b', 8.5))
    b.append(sub(x2, yp - 34, 'receptores D2, D3 y D4', '#c0392b', 10, 700))
    b.append(sub(x2 - 10, yp + 106, 'además: ↑K⁺ y ↓Ca²⁺', '#444', 9, 700))
    b.append(blob(330, yp + 70, 26, 12, 'enz', 'COMT', 8) + mito(60, yp + 70, 22, 11) + sub(60, yp + 92, 'MAO', '#9c4a2c', 8.5, 700))
    b.append(sub(330, yp + 92, 'degradan la dopamina', '#3f7d2c', 8.5, 700))
    return SVG(700, yp + 124, ''.join(b))


# ====================================================================== 15. serotonina: síntesis y sinapsis
def fig_serotonina():
    b = []
    xs = 92
    for i, (n, g, tc) in enumerate([('Triptófano', 'hsp', '#444'), ('5-HTP', 'horm', '#5a4400'), ('Serotonina (5-HT)', 'pka', '#fff')]):
        b.append(blob(xs, 34 + i * 92, 72 if i == 2 else 58, 20, g, n, 10, tc=tc))
    for i, (e1, e2, c) in enumerate([('triptófano', 'hidroxilasa', '+OH al anillo'), ('5-HTP', 'descarboxilasa', '−CO₂')]):
        y = 34 + i * 92
        b.append(flecha([(xs, y + 22), (xs, y + 68)], 2.4, '#555'))
        b.append(sub(xs + 10, y + 42, e1, '#3f7d2c', 8.8, 700, 'start') + sub(xs + 10, y + 54, e2, '#3f7d2c', 8.8, 700, 'start'))
        b.append(sub(xs - 10, y + 48, c, '#94365c', 8.5, 700, 'end'))
    b.append(sub(xs, 248, '5-HTP = 5-hidroxitriptófano', '#777', 8.5))
    # sinapsis
    cx, top, w, h = 460, 6, 300, 140
    yb = top + h
    yp = yb + 62
    b.append(terminal(cx, top, w, h))
    for x in (420, 460, 500):
        b.append(vesicula(x, 120, 9))
    b.append(mito(380, 104, 22, 11) + sub(380, 88, 'MAO', '#9c4a2c', 8.5, 700))
    b.append(canalito(560, yb - 14, 14, 22, 'protNa', False) + flechita(566, yb + 12, 558, yb - 30, ROSA, 1.4) + sub(576, yb + 22, 'recaptación', ROSA, 9, 700, 'start'))
    b.append(puntos(400, 540, yb + 6, yb + 40, 14, 'K', 3, 6))
    b.append(post_base(300, 690, yp, 70))
    b.append(hueco(400, yp) + receptor(400, yp + 4, 'protCl', True, lig=True))
    b.append(hueco(520, yp, 66) + rec7(520, yp, lig_=True, activo=True, esc=.8))
    b.append(sub(400, yp + 46, '5-HT3: canal', '#2f6f5c', 9, 700) + sub(400, yp + 58, '(entra Na⁺)', '#444', 8.8))
    b.append(sub(560, yp + 46, '5-HT1, 2, 4…: proteína G', '#2f6f5c', 9, 700) + sub(560, yp + 58, '(AMPc o IP₃ y DAG)', '#444', 8.8))
    return SVG(700, yp + 76, ''.join(b))


# ====================================================================== 17. el receptor GABA tipo A
def fig_gabaa():
    b = []
    cx, ym = 310, 150
    b.append(mem(120, 540, ym, 3.4, 9))
    b.append(f'<rect x="{cx-62}" y="{ym-12}" width="124" height="24" fill="#fff"/>')
    # cinco subunidades: dos detrás, dos delante y el poro en medio
    for x in (cx - 20, cx + 20):
        b.append(cil_v(x, ym - 66, ym + 50, 30, 'protCl', .75))
    b.append(f'<rect x="{cx-7}" y="{ym-60}" width="14" height="104" fill="url(#agua)" opacity=".95"/>')
    for x in (cx - 42, cx + 42):
        b.append(cil_v(x, ym - 60, ym + 56, 34, 'protCl'))
    for x, t in ((cx - 42, 'α'), (cx + 42, 'β'), (cx - 20, 'γ'), (cx + 20, 'β')):
        b.append(rotulo(x, ym + 22, t, 11, 'middle', '#fff', 700))
    for k in range(3):
        b.append(ion(cx, ym - 52 + k * 42, 4.6, 'Cl'))
    b.append(flecha([(cx, ym - 80), (cx, ym + 80)], 2.4, '#3f7d2c'))
    b.append(sub(cx, ym + 98, 'entra Cl⁻: la célula se hiperpolariza', '#3f7d2c', 10, 700))
    # sitios de unión
    b.append(esfera(cx - 26, ym - 70, 4.4, 'O') + esfera(cx + 30, ym - 68, 4.4, 'O'))
    b.append(lig(cx - 58, ym - 44, 6, 'cam'))
    b.append(lig(cx + 60, ym - 36, 6, 'horm'))
    b.append(esfera(cx + 76, ym + 2, 4.6, 'gris'))
    b.append(fosfato(cx - 46, ym + 66, 6))
    b.append(llamada(cx - 26, ym - 72, 180, 28, ['sitios para el GABA (2)'], 'end', '#c0392b', 9.5))
    b.append(llamada(cx - 62, ym - 44, 180, 70, ['sitio para las', 'benzodiacepinas'], 'end', '#24774f', 9.5))
    b.append(llamada(cx + 64, ym - 36, 470, 40, ['sitio para los', 'barbitúricos'], 'start', '#9a6a08', 9.5))
    b.append(llamada(cx + 80, ym + 2, 470, 104, ['sitio para los esteroides', '(dentro de la membrana)'], 'start', '#555', 9.5))
    b.append(llamada(cx - 50, ym + 70, 180, 222, ['sitios de fosforilación', '(cara citosólica)'], 'end', '#9a6a08', 9.5))
    b.append(sub(615, 176, 'pentámero: cinco subunidades', '#222', 10, 700) + sub(615, 190, 'alrededor de un poro de Cl⁻', '#444', 9.5))
    b.append(sub(615, 214, 'benzodiacepinas, barbitúricos y', '#444', 9.5) + sub(615, 227, 'esteroides no lo abren solos:', '#444', 9.5) + sub(615, 240, 'refuerzan el efecto del GABA', '#444', 9.5))
    b.append(sub(100, 132, 'exterior', '#777', 9, 700) + sub(100, 178, 'citosol', '#777', 9, 700))
    return SVG(700, 270, ''.join(b))


# ====================================================================== 18. el receptor GABA tipo B
def fig_gabab():
    b = []
    ym = 112
    b.append(mem(10, 690, ym))
    r1, r2 = 120, 196
    for x, col in ((r1, 'protG'), (r2, 'protK')):
        b.append(hueco(x, ym, 64) + rec7(x, ym, esc=.78, col=col, activo=(x == r2)))
    # dominios extracelulares en «atrapamoscas»
    b.append(blob(r1, ym - 40, 22, 15, 'ac', '', sombra_=False) + esfera(r1, ym - 42, 4.4, 'Cl'))
    b.append(blob(r2, ym - 40, 22, 15, 'plc', '', sombra_=False))
    b.append(sub(r1, ym - 66, 'R1: une el GABA', '#55388f', 9, 700) + sub(r2 + 10, ym - 66, 'R2: activa la proteína G', '#28568f', 9, 700, 'start'))
    b.append(f'<path d="M{r1+30},{ym+26} q20,10 {r2-r1-40},0" fill="none" stroke="#777" stroke-width="2"/>')
    b.append(alfa(r2 + 30, ym + 52, 'GTP', .75) + sub(r2 + 30, ym + 86, 'αi', '#9a5410', 9, 700))
    b.append(betagam(r2 + 110, ym + 36, .8))
    # GIRK
    kx = 360
    b.append(hueco(kx, ym, 26) + canalito(kx, ym, 20, 34, 'protK', True))
    b.append(flechita(r2 + 126, ym + 34, kx - 12, ym + 16, '#1f6f62', 1.5))
    b.append(ion(kx, ym + 30, 4.2, 'K') + flecha([(kx, ym + 20), (kx, ym - 44)], 2.2, '#5b3a99'))
    b.append(sub(kx, ym - 54, 'canal de K⁺ GIRK: sale K⁺', '#5b3a99', 9.2, 700))
    # adenilil ciclasa
    ax = 490
    b.append(blob(ax, ym + 40, 26, 14, 'ac', 'AC', 9) + flechita(r2 + 48, ym + 56, ax - 28, ym + 44, '#c0392b', 1.4, None, -20))
    b.append(sub(ax - 26, ym + 28, '−', '#c0392b', 15, 700) + pill(ax, ym + 72, '↓ AMPc', '#c0392b', 8.5))
    # canal de Ca2+
    cx_ = 620
    b.append(hueco(cx_, ym, 26) + canalito(cx_, ym, 20, 34, 'protG', False))
    b.append(flechita(r2 + 126, ym + 44, cx_ - 14, ym + 22, '#1f6f62', 1.3, '4,3', 14))
    b.append(f'<path d="M{cx_-10},{ym-44} l20,20 M{cx_+10},{ym-44} l-20,20" stroke="#c0392b" stroke-width="2.4"/>' + ion(cx_, ym - 52, 4.6, 'Ca'))
    b.append(sub(cx_, ym - 66, 'canal de Ca²⁺: se cierra', '#1d6d8c', 9.2, 700))
    b.append(caja_txt(350, ym + 108, ['Es un dímero de dos receptores de siete segmentos (R1 y R2) unido a una proteína Gi:',
                                      'su βγ abre canales de K⁺ (hiperpolariza) y cierra canales de Ca²⁺ (en el terminal, se libera menos),',
                                      'y su α inhibe la adenilil ciclasa'], 9.2))
    return SVG(700, 268, ''.join(b))


# ====================================================================== 19. los receptores purinérgicos
def fig_purinergicos():
    b = []
    def caja(x, y, w, t, col, fondo, size=9.5):
        return f'<rect x="{f(x-w/2)}" y="{y}" width="{w}" height="28" rx="7" fill="{fondo}" stroke="{col}" stroke-width="1.2"/>' + rotulo(x, y + 18, t, size, 'middle', col, 700)
    b.append(caja(350, 6, 200, 'Receptores purinérgicos', '#9a5410', '#fff1e3', 10.5))
    b.append(poli([(350, 34), (350, 46), (170, 46), (170, 58)], '#9a5410', 1.4) + poli([(350, 46), (520, 46), (520, 58)], '#9a5410', 1.4))
    b.append(caja(170, 58, 220, 'P1: receptores de adenosina', '#55388f', '#f4efff'))
    b.append(caja(520, 58, 190, 'P2: receptores de ATP', '#28568f', '#eef5ff'))
    for i, t in enumerate(('A1', 'A2A', 'A2B', 'A3')):
        x = 80 + i * 60
        b.append(poli([(170, 86), (170, 96), (x, 96), (x, 104)], '#55388f', 1))
        b.append(caja(x, 104, 48, t, '#55388f', '#fff', 9))
    b.append(sub(170, 150, 'todos metabotrópicos', '#55388f', 9.5, 700) + sub(170, 163, 'A1: ↓AMPc · A2: ↑AMPc', '#444', 9.2))
    b.append(poli([(520, 86), (520, 96), (440, 96), (440, 104)], '#28568f', 1) + poli([(520, 96), (610, 96), (610, 104)], '#28568f', 1))
    b.append(caja(440, 104, 150, 'P2X: ionotrópicos', '#1d6d8c', '#e9f6fb'))
    b.append(caja(610, 104, 160, 'P2Y: metabotrópicos', '#24774f', '#effaea'))
    b.append(sub(440, 150, 'P2X1 a P2X7 (canales)', '#1d6d8c', 9.2, 700) + sub(440, 163, 'ligando: ATP', '#444', 9.2))
    b.append(sub(610, 150, '8 tipos: P2Y1, 2, 4, 6, 11–14 (prot. G)', '#24774f', 9.2, 700) + sub(610, 163, 'ligandos: ATP, ADP, UTP, UDP', '#444', 9.2))
    return SVG(700, 172, ''.join(b))
