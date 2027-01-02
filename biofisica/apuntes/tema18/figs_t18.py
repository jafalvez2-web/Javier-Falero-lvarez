"""Figuras del Tema 18 (electrofisiología de las células secretoras). Las usa gen_tema18.py."""
import sys, math, random
B = '/home/user/Javier-Falero-lvarez/biofisica'
for p in ('herramientas', 'apuntes/tema10', 'apuntes/tema11', 'apuntes/tema13', 'apuntes/tema14', 'apuntes/tema15', 'apuntes/tema16', 'apuntes/tema17'):
    sys.path.insert(0, f'{B}/{p}')
from figs_t17 import *
from figs_t16 import SVG, caja_txt, mito, denso, puntos
from figs_t15 import conexon_lado, canal_ca
from figs_t14 import lig, fosfato, rec7, protG, mem, blob, pill, flechita, celula
from figs_t11 import canalito, llamada

ROJ, AZ2, VIO, VER2, NAR2 = '#b03a32', '#2b5a9c', '#6b45a8', '#2f7d3e', '#b5651d'


def ejes(x0, y0, w, h, ylab='', xlab='', col='#333'):
    return (f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0+h}" stroke="{col}" stroke-width="1.1"/>'
            + f'<line x1="{x0}" y1="{y0+h}" x2="{x0+w}" y2="{y0+h}" stroke="{col}" stroke-width="1.1"/>'
            + (sub(x0 + 4, y0 - 4, ylab, col, 9, 700, 'start') if ylab else '')
            + (sub(x0 + w, y0 + h + 14, xlab, col, 9, 400, 'end') if xlab else ''))


def rafagas(x0, x1, ybase, yplat, ypico, periodo, frac_act, dens=7, semilla=1, continuo=False):
    """Ondas cuadradas lentas (meseta) con potenciales de acción encima. Devuelve lista de puntos."""
    pts = []
    x = x0
    rnd = random.Random(semilla)
    while x < x1:
        act = periodo * frac_act if not continuo else x1 - x
        inact = periodo - act if not continuo else 0
        # subida a la meseta
        pts.append((x, ybase))
        pts.append((x + 3, yplat))
        xa = x + 3
        while xa < x + act - dens and xa < x1:
            pts += [(xa + dens * .35, ypico + rnd.uniform(-2, 2)), (xa + dens * .6, yplat + 4), (xa + dens, yplat)]
            xa += dens
        xe = min(x + act, x1)
        pts.append((xe, yplat))
        if continuo:
            break
        # repolarización y fase silente (sube despacio)
        pts.append((xe + 3, ybase + 6))
        xs = min(xe + inact, x1)
        pts.append((xe + inact * .35, ybase + 2))
        pts.append((xs, ybase - 4))
        x = xs
    return [(px, py) for px, py in pts if px <= x1]


# ====================================================================== 1. no excitables: Ca2+ de los depósitos
def fig_no_excitable():
    b = []
    ym = 70
    b.append(f'<rect x="0" y="0" width="700" height="{ym}" fill="#eaf4fb"/>' + sub(14, 18, 'LÍQUIDO EXTRACELULAR', '#4a6e8c', 9, 700, 'start'))
    b.append(f'<rect x="0" y="{ym}" width="700" height="240" fill="#fdf3ec"/>' + sub(14, 300, 'CITOSOL', '#a0644a', 9, 700, 'start'))
    b.append(mem(0, 700, ym, 3.2, 8))
    b.append(rec7(90, ym, True, True, 'protG', .9))
    b.append(sub(90, 34, 'primer mensajero', ROJ, 9, 700))
    b.append(protG(170, ym + 26, 'GTP', 'a', .9) + flechita(116, ym + 22, 152, ym + 28, '#555', 1.4))
    b.append(sub(170, ym + 72, 'proteína Gq', AZ2, 9, 700))
    b.append(blob(270, ym + 22, 30, 15, 'plc', 'PLC', 9) + flechita(188, ym + 28, 238, ym + 24, '#555', 1.4))
    b.append(sub(270, ym + 52, 'fosfolipasa C', '#28568f', 9, 700))
    b.append(sub(350, ym + 18, 'PIP₂ → DAG + IP₃', '#444', 9.5, 700, 'start'))
    b.append(blob(400, ym + 46, 15, 10, 'pkc', 'DAG', 7.5) + sub(440, ym + 50, '→ proteína quinasa C', '#8a6416', 9, 700, 'start'))
    # IP3 viaja al RE
    b.append(lig(330, ym + 96, 7, 'horm') + rotulo(346, ym + 100, 'IP₃ (segundo mensajero)', 9, 'start', '#9a6a08', 700))
    b.append(flechita(330, ym + 104, 300, ym + 150, '#9a6a08', 1.5))
    # retículo endoplásmico
    b.append(f'<path d="M60,{ym+150} q60,-30 140,0 q80,26 160,0 q40,-14 60,10 q-10,40 -70,40 q-90,10 -150,-10 q-70,-14 -130,10 q-30,-20 -10,-50 Z" fill="url(#g_re)" stroke="#c89562" stroke-width="1.5"/>')
    b.append(sub(150, ym + 190, 'retículo endoplásmico (depósito de Ca²⁺)', '#8a5a2e', 9, 700))
    for (x, y) in ((110, ym + 168), (150, ym + 160), (200, ym + 170), (240, ym + 172), (350, ym + 168)):
        b.append(ion(x, y, 4, 'Ca'))
    b.append(canalito(300, ym + 150, 16, 26, 'protNa', True) + sub(290, ym + 132, 'receptor de IP₃', '#9a6a08', 8.5, 700, 'end'))
    for k in range(4):
        b.append(ion(330 + k * 28, ym + 132 + k * 3, 4, 'Ca'))
    b.append(flecha([(320, ym + 138), (440, ym + 146)], 2, '#1d6d8c'))
    b.append(sub(420, ym + 168, 'sube el Ca²⁺ en el citosol', '#1d6d8c', 9.5, 700, 'start'))
    # vesículas que se funden
    for (x, y) in ((560, ym + 120), (600, ym + 90), (640, ym + 130)):
        b.append(vesicula(x, y, 14))
    b.append(f'<path d="M600,{ym} q-18,22 0,30 q18,-8 0,-30" fill="#fdf6e8" stroke="#c9a23e" stroke-width="3"/>' + puntos(586, 616, 20, ym - 8, 6, 'O', 3, 2))
    b.append(sub(600, ym + 166, 'secreción', ROJ, 10, 700))
    b.append(flechita(470, ym + 146, 548, ym + 126, '#555', 1.4))
    return SVG(700, 312, ''.join(b))


# ====================================================================== 2. el islote de Langerhans
def fig_islote():
    b = []
    cx, cy = 190, 150
    rnd = random.Random(7)
    b.append(f'<ellipse cx="{cx}" cy="{cy+6}" rx="160" ry="128" fill="#000" opacity=".08"/>')
    b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="158" ry="126" fill="#fbe9dc" stroke="#c99780" stroke-width="1.5"/>')
    tipos = []
    for i in range(70):
        a = rnd.uniform(0, 2 * math.pi)
        r = math.sqrt(rnd.uniform(0, 1))
        x, y = cx + 140 * r * math.cos(a), cy + 108 * r * math.sin(a)
        if any((x - px) ** 2 + (y - py) ** 2 < 24 ** 2 for px, py, _ in tipos):
            continue
        t = 'b' if r < .72 else rnd.choice('aabd')
        tipos.append((x, y, t))
    g = {'b': 'cam', 'a': 'pka', 'd': 'tn'}
    for x, y, t in tipos:
        b.append(blob(x, y, 12, 11, g[t], 'β' if t == 'b' else ('α' if t == 'a' else 'δ'), 9))
    # capilar
    b.append(f'<path d="M{cx-150},{cy+60} q100,-40 300,-10" fill="none" stroke="url(#g_vaso)" stroke-width="10" stroke-linecap="round" opacity=".85"/>')
    leyenda = [('cam', 'células β: insulina (las más abundantes, en el centro)'),
               ('pka', 'células α: glucagón (en la periferia)'),
               ('tn', 'células δ: somatostatina')]
    for i, (gg, t) in enumerate(leyenda):
        b.append(blob(390, 70 + i * 34, 11, 10, gg, '', 8) + sub(408, 74 + i * 34, t, '#333', 9.5, 400, 'start'))
    b.append(f'<line x1="380" y1="176" x2="404" y2="176" stroke="#c03028" stroke-width="7" stroke-linecap="round"/>' + sub(412, 180, 'capilar: la insulina pasa a la sangre', '#333', 9.5, 400, 'start'))
    b.append(sub(390, 226, 'Las células β están unidas entre sí por', AZ2, 9.5, 700, 'start'))
    b.append(sub(390, 240, 'sinapsis eléctricas (uniones gap): el islote', AZ2, 9.5, 700, 'start'))
    b.append(sub(390, 254, 'responde como un todo', AZ2, 9.5, 700, 'start'))
    b.append(sub(cx, 296, 'islote de Langerhans (páncreas endocrino)', '#333', 10, 700))
    return SVG(700, 304, ''.join(b))


# ====================================================================== 3. Vm frente a la glucosa (2D)
def fig_vm_glucosa():
    b = []
    X0, W = 60, 620
    def fila(y0, segs, titulo):
        s = ejes(X0, y0, W, 80, 'mV')
        s += sub(X0 - 6, y0 + 14, '−20', '#444', 8.5, 400, 'end') + sub(X0 - 6, y0 + 74, '−60', '#444', 8.5, 400, 'end')
        pts = []
        for (a, bb, tipo, per, fr) in segs:
            if tipo == 'reposo':
                pts += [(a, y0 + 72), (bb, y0 + 72)]
            else:
                pts += rafagas(a, bb, y0 + 66, y0 + 44, y0 + 14, per, fr, 6, int(a), tipo == 'continuo')
        s += poli(pts, '#1d4a8c', 1.2)
        return s
    y1 = 24
    b.append(fila(y1, [(X0, X0 + 120, 'reposo', 0, 0), (X0 + 120, X0 + 420, 'raf', 40, .45), (X0 + 420, X0 + W, 'raf', 40, .8)], ''))
    for x, t in ((X0 + 4, '5,6 mM'), (X0 + 120, '11,1 mM'), (X0 + 420, '16,7 mM')):
        b.append(f'<line x1="{x}" y1="{y1-8}" x2="{x}" y2="{y1+2}" stroke="#c0392b" stroke-width="1.5"/>' + sub(x + 4, y1 - 10, 'glucosa ' + t, '#c0392b', 8.8, 700, 'start'))
    y2 = 150
    b.append(fila(y2, [(X0, X0 + 200, 'raf', 30, .9), (X0 + 200, X0 + W, 'continuo', 0, 0)], ''))
    for x, t in ((X0 + 4, '22,2 mM'), (X0 + 200, '27,6 mM')):
        b.append(f'<line x1="{x}" y1="{y2-8}" x2="{x}" y2="{y2+2}" stroke="#c0392b" stroke-width="1.5"/>' + sub(x + 4, y2 - 10, 'glucosa ' + t, '#c0392b', 8.8, 700, 'start'))
    b.append(sub(X0 + 70, y1 + 96, 'bajo el umbral:', '#444', 8.8, 700) + sub(X0 + 70, y1 + 108, 'sin disparo', '#444', 8.8))
    b.append(sub(X0 + 270, y1 + 102, 'ondas lentas con ráfagas encima', '#444', 8.8, 700))
    b.append(sub(X0 + 520, y1 + 102, 'fase activa más larga', '#444', 8.8, 700))
    b.append(sub(X0 + 410, y2 + 102, 'por encima de unos 20 mM: disparo continuo', '#444', 8.8, 700))
    b.append(sub(X0 + W, y2 + 118, 'tiempo (minutos)', '#444', 8.8, 400, 'end'))
    return SVG(700, 276, ''.join(b))


# ====================================================================== 4. el canal de K+ regulado por ATP (3D + registro)
def fig_katp():
    b = []
    ym = 120
    b.append(f'<rect x="0" y="0" width="330" height="{ym}" fill="#eaf4fb"/>' + f'<rect x="0" y="{ym}" width="330" height="140" fill="#fdf3ec"/>')
    b.append(mem(0, 330, ym, 3, 8))
    def canal(cx, abierto):
        s = cil_v(cx - 24, ym - 30, ym + 30, 14, 'protK') + cil_v(cx + 24, ym - 30, ym + 30, 14, 'protK')
        s += cil_v(cx - 48, ym - 26, ym + 26, 12, 'protG', .95) + cil_v(cx + 48, ym - 26, ym + 26, 12, 'protG', .95)
        if abierto:
            s += ion(cx, ym - 10, 5, 'K') + ion(cx, ym - 44, 5, 'K') + flecha([(cx, ym + 40), (cx, ym - 58)], 2.4, '#4b2a86')
        else:
            s += f'<rect x="{cx-11}" y="{ym+22}" width="22" height="10" rx="3" fill="#4b2a86"/>' + ion(cx, ym + 52, 5, 'K')
            for dx in (-34, 34):
                s += lig(cx + dx, ym + 46, 7, 'horm') + rotulo(cx + dx, ym + 49, 'ATP', 6, 'middle', '#5a3e00', 700)
        return s
    b.append(canal(85, True) + canal(245, False))
    b.append(sub(85, 18, 'ATP bajo: ABIERTO', VER2, 10, 700) + sub(85, 32, 'sale K⁺ → hiperpolariza', VER2, 9))
    b.append(sub(245, 18, 'ATP alto: CERRADO', ROJ, 10, 700) + sub(245, 32, 'no sale K⁺ → despolariza', ROJ, 9))
    b.append(sub(165, 248, 'Kir6.2 (poro, morado) + SUR1 (regulador, azul)', '#444', 9))
    # registro inside-out
    X0, Y0, W = 360, 40, 320
    b.append(sub(X0 + W / 2, 16, 'Registro de un parche «inside-out»', '#222', 10, 700))
    rnd = random.Random(3)
    pts = []
    for i in range(W):
        x = X0 + i
        if i < 170:
            abierto = rnd.random() < .55
        else:
            abierto = rnd.random() < .03
        pts.append((x, Y0 + 40 + (26 if abierto else 0) + rnd.uniform(-1.5, 1.5)))
    b.append(poli(pts, '#4b2a86', 1))
    b.append(f'<line x1="{X0+170}" y1="{Y0+4}" x2="{X0+W}" y2="{Y0+4}" stroke="#9a6a08" stroke-width="3"/>' + sub(X0 + 245, Y0 - 2, 'se añade ATP 3 mM por dentro', '#9a6a08', 9, 700))
    b.append(sub(X0 + 85, Y0 + 92, 'el canal se abre y', '#444', 9) + sub(X0 + 85, Y0 + 104, 'se cierra (aperturas hacia abajo)', '#444', 9))
    b.append(sub(X0 + 250, Y0 + 92, 'con ATP queda', '#444', 9) + sub(X0 + 250, Y0 + 104, 'casi siempre cerrado', '#444', 9))
    # registro célula entera con glucosa
    Y1 = 170
    b.append(sub(X0 + W / 2, Y1 - 6, 'Aperturas según la glucosa', '#222', 10, 700))
    for k, (gl, p) in enumerate((('0 mM', .5), ('2 mM', .12), ('5 mM', .03))):
        y = Y1 + 10 + k * 26
        rnd = random.Random(10 + k)
        pts = [(X0 + 50 + i * 2, y + (12 if rnd.random() < p else 0)) for i in range(135)]
        b.append(poli(pts, '#4b2a86', 1) + sub(X0 + 44, y + 8, 'glucosa ' + gl, '#c0392b', 8.5, 700, 'end'))
    return SVG(700, 262, ''.join(b))


# ====================================================================== 5. la célula beta: glucosa baja y alta
def fig_celula_beta(alta):
    b = []
    cx, cy, rx, ry = 170, 150, 140, 112
    b.append(f'<rect x="0" y="0" width="340" height="300" fill="#eaf4fb" rx="6"/>')
    b.append(celula(cx, cy, rx, ry, nucleo=False))
    tit = 'GLUCOSA ALTA: se libera insulina' if alta else 'GLUCOSA BAJA: no se libera insulina'
    b.append(sub(cx, 18, tit, ROJ if alta else '#1d4a8c', 10.5, 700))
    # GLUT2 + glucosa
    b.append(f'<g transform="rotate(-60 {cx-118} {cy-58})">' + canalito(cx - 118, cy - 58, 14, 24, 'protCl', True) + '</g>')
    b.append(sub(cx - 150, cy - 92, 'GLUT2', VER2, 8.5, 700))
    if alta:
        for (x, y) in ((cx - 160, cy - 80), (cx - 150, cy - 64), (cx - 96, cy - 44)):
            b.append(blob(x, y, 7, 6, 'horm', '', sombra_=False))
        b.append(flechita(cx - 92, cy - 38, cx - 66, cy - 10, '#555', 1.3))
    b.append(mito(cx - 40, cy + 4, 34, 16, 'mitocondria: metaboliza la glucosa'))
    b.append(sub(cx - 40, cy - 30, 'metabolismo alto' if alta else 'metabolismo bajo', '#444', 9, 700))
    b.append(sub(cx - 40, cy + 48, 'ATP alto, MgADP bajo' if alta else 'ATP bajo, MgADP alto', ROJ if alta else '#1d4a8c', 9.5, 700))
    # canal KATP (abajo izquierda)
    kx, ky = cx - 74, cy + ry - 14
    b.append(f'<g transform="rotate(30 {kx} {ky})">' + canalito(kx, ky, 16, 26, 'protK', not alta) + '</g>')
    b.append(sub(kx - 22, ky + 30, 'canal K-ATP', '#4b2a86', 8.5, 700))
    b.append(sub(kx - 22, ky + 42, 'cerrado' if alta else 'abierto: sale K⁺', '#4b2a86', 8.5))
    if not alta:
        b.append(ion(kx - 16, ky + 18, 4.5, 'K') + flechita(kx - 4, ky, kx - 14, ky + 14, '#4b2a86', 1.3))
    else:
        b.append(flechita(cx - 50, cy + 54, kx + 4, ky - 14, ROJ, 1.4, '3,2') + sub(cx - 74, cy + 76, '−', ROJ, 14, 700))
    # canal de Ca2+ tipo L (abajo derecha)
    lx, ly = cx + 86, cy + ry - 20
    b.append(f'<g transform="rotate(-35 {lx} {ly})">' + canalito(lx, ly, 16, 26, 'protG', alta) + '</g>')
    b.append(sub(lx + 20, ly + 34, 'canal de Ca²⁺ tipo L', AZ2, 8.5, 700))
    b.append(sub(lx + 20, ly + 46, 'abierto: entra Ca²⁺' if alta else 'cerrado', AZ2, 8.5))
    if alta:
        b.append(ion(lx + 16, ly + 14, 4.5, 'Ca') + flechita(lx + 8, ly + 6, lx - 8, ly - 12, '#1d6d8c', 1.3))
        for (x, y) in ((cx + 40, cy + 30), (cx + 60, cy + 54), (cx + 20, cy + 60)):
            b.append(ion(x, y, 3.6, 'Ca'))
    # gránulos de insulina
    gran = ((cx + 60, cy - 50), (cx + 90, cy - 20), (cx + 40, cy - 80), (cx + 100, cy - 66))
    for (x, y) in gran:
        b.append(denso(x, y, 12))
    if alta:
        b.append(f'<path d="M{cx+130},{cy-56} q18,-6 18,12 q-6,14 -20,4" fill="#fdf6e8" stroke="#c99780" stroke-width="2"/>' + puntos(cx + 140, cx + 160, cy - 64, cy - 30, 5, 'Na', 3, 4))
        b.append(sub(cx + 128, cy - 94, 'insulina', ROJ, 9.5, 700))
    # potencial de membrana
    b.append(sub(cx + 10, cy + 74, 'membrana despolarizada' if alta else 'membrana a −70 mV (hiperpolarizada)', ROJ if alta else '#1d4a8c', 9.5, 700))
    return SVG(340, 300, ''.join(b))


def fig_beta_dos():
    a = fig_celula_beta(False)
    b = fig_celula_beta(True)
    import re
    inner = lambda s: re.sub(r'^<svg[^>]*>|</svg>$', '', s.strip())
    return SVG(700, 300, f'<g>{inner(a)}</g><g transform="translate(360 0)">{inner(b)}</g>')


# ====================================================================== 6. canales tipo L y nifedipino
def fig_nifedipino():
    b = []
    X0, W = 70, 600
    for k, (tit, bloq) in enumerate((('control', False), ('con nifedipino (dihidropiridina)', True))):
        y0 = 26 + k * 118
        b.append(ejes(X0, y0, W, 80, 'mV'))
        b.append(sub(X0 - 6, y0 + 74, '−60', '#444', 8.5, 400, 'end'))
        b.append(f'<line x1="{X0}" y1="{y0+72}" x2="{X0+W}" y2="{y0+72}" stroke="#999" stroke-dasharray="3,3"/>')
        if not bloq:
            pts = [(X0, y0 + 70), (X0 + 120, y0 + 66), (X0 + 180, y0 + 50)]
            pts += rafagas(X0 + 180, X0 + W, y0 + 60, y0 + 42, y0 + 8, 34, .55, 6, 3)
        else:
            pts = [(X0, y0 + 70)] + [(X0 + i * 6, y0 + 70 - 22 * (1 - math.exp(-i / 40))) for i in range(1, 101)]
        b.append(poli(pts, '#1d4a8c', 1.3))
        b.append(sub(X0 + W / 2, y0 + 2, tit, ROJ if bloq else '#222', 10, 700))
    b.append(sub(X0 + 300, 254, 'sin canales de Ca²⁺ tipo L la célula se despolariza, pero no dispara potenciales de acción', '#444', 9.2))
    return SVG(700, 262, ''.join(b))


# ====================================================================== 7. acoplamiento eléctrico entre células beta
def fig_acoplamiento():
    b = []
    # dos células beta unidas por conexones
    for cxx, g in ((80, 'cam'), (220, 'cam')):
        b.append(celula(cxx, 130, 70, 60, nucleo=True))
    b.append(f'<rect x="146" y="90" width="8" height="80" fill="#fdf3ec"/>')
    for y in (104, 126, 148):
        b.append(conexon_lado(150, y - 6, y + 6, 'cx', 14))
    b.append(sub(150, 210, 'uniones gap (conexinas)', '#7a3d12', 9, 700))
    b.append(f'<path d="M60,30 L74,96" stroke="#71767e" stroke-width="3"/>' + f'<path d="M240,30 L226,96" stroke="#71767e" stroke-width="3"/>')
    b.append(sub(50, 24, 'célula 1', '#222', 9, 700) + sub(250, 24, 'célula 2', '#222', 9, 700))
    X0, W = 320, 360
    for k, nombre in enumerate(('célula 1', 'célula 2')):
        y0 = 24 + k * 100
        b.append(ejes(X0, y0, W, 72, 'mV'))
        pts = rafagas(X0, X0 + W, y0 + 64, y0 + 40, y0 + 6, 120, .5, 6, 5 + k)
        b.append(poli(pts, '#1d4a8c', 1.2) + sub(X0 + W, y0 + 4, nombre, '#222', 9, 700, 'end'))
    for x in (X0 + 3, X0 + 123, X0 + 243):
        b.append(f'<line x1="{x}" y1="18" x2="{x}" y2="200" stroke="#c0392b" stroke-dasharray="3,3" stroke-width="1"/>')
    b.append(sub(X0 + W / 2, 220, 'las ráfagas empiezan y acaban a la vez en las dos células', '#444', 9.2))
    return SVG(700, 230, ''.join(b))


# ====================================================================== 8. qué conductancia actúa en cada fase
def fig_conductancias():
    b = []
    X0, Y0, W, Hh = 70, 40, 600, 150
    b.append(ejes(X0, Y0, W, Hh, 'Vm'))
    yb, yp, yk = Y0 + 130, Y0 + 80, Y0 + 14
    pts = [(X0, yb + 6), (X0 + 60, yb - 4), (X0 + 100, yb - 20)]
    pts += rafagas(X0 + 100, X0 + 440, yb - 10, yp, yk, 400, .85, 26, 2)[:-1]
    pts += [(X0 + 440, yp), (X0 + 450, yb + 4), (X0 + 520, yb + 2), (X0 + W, yb - 12)]
    b.append(poli(pts, '#1d4a8c', 1.8))
    def etq(x, y, n, txt, col, anchor='middle', dy=0):
        s = f'<circle cx="{x}" cy="{y}" r="9" fill="{col}"/>' + rotulo(x, y + 3.5, str(n), 9, 'middle', '#fff', 700)
        return s
    b.append(etq(X0 + 60, yb - 22, 1, '', '#4b2a86'))
    b.append(etq(X0 + 115, yk - 6, 2, '', AZ2))
    b.append(etq(X0 + 150, yp + 20, 3, '', '#8a6416'))
    b.append(etq(X0 + 445, yp + 4, 4, '', ROJ))
    b.append(etq(X0 + 530, yb + 18, 5, '', '#4b2a86'))
    ley = ['1. Sube la glucosa → sube el ATP → se cierran los canales K-ATP → despolarización lenta',
           '2. A unos −40 mV se abren los canales de Ca²⁺ tipo L: subida de cada potencial de acción',
           '3. Los canales de K⁺ voltaje-dependientes (rectificador tardío) repolarizan cada potencial',
           '4. El Ca²⁺ se acumula dentro y abre los canales de K⁺ activados por Ca²⁺: se acaba la ráfaga',
           '5. Fase silente: el Ca²⁺ baja, se cierran los canales de K⁺ activados por Ca²⁺ y vuelve a subir']
    for i, t in enumerate(ley):
        b.append(sub(X0, Y0 + Hh + 30 + i * 15, t, '#333', 9.3, 400, 'start'))
    b.append(sub(X0 + 270, Y0 - 12, 'una ráfaga', '#222', 10, 700))
    return SVG(700, 290, ''.join(b))


# ====================================================================== 9. Ca2+ intracelular y ráfagas
def fig_calcio():
    b = []
    X0, W = 70, 600
    y1 = 30
    b.append(ejes(X0, y1, W, 70, '[Ca²⁺] dentro'))
    pts = []
    x = X0
    per = 80
    i = 0
    while x < X0 + W - 1:
        fr = .45 if x < X0 + 260 else .7
        act = per * fr
        pts += [(x, y1 + 60), (x + 4, y1 + 22), (x + act, y1 + 24), (x + act + 6, y1 + 58), (x + per, y1 + 60)]
        x += per
    pts = [(px, py) for px, py in pts if px <= X0 + W]
    b.append(poli(pts, '#1b6f87', 1.8))
    y2 = 140
    b.append(ejes(X0, y2, W, 70, 'mV'))
    pts = rafagas(X0, X0 + 260, y2 + 62, y2 + 40, y2 + 8, per, .45, 6, 3) + rafagas(X0 + 260 + 20, X0 + W, y2 + 62, y2 + 40, y2 + 8, per, .7, 6, 4)
    b.append(poli(pts, '#1d4a8c', 1.1))
    b.append(f'<line x1="{X0+260}" y1="{y1-14}" x2="{X0+260}" y2="{y2+76}" stroke="#c0392b" stroke-dasharray="4,3"/>')
    b.append(sub(X0 + 130, y1 - 8, 'glucosa 11 mM', '#c0392b', 9.2, 700) + sub(X0 + 430, y1 - 8, 'glucosa más alta: mesetas más largas', '#c0392b', 9.2, 700))
    b.append(sub(X0 + W / 2, y2 + 98, 'el Ca²⁺ sube en forma de onda cuadrada, a la vez que cada ráfaga de potenciales de acción', '#444', 9.2))
    return SVG(700, 248, ''.join(b))


# ====================================================================== figuras redibujadas de las diapositivas
def _barra(x, y, largo, txt, vertical=False, col='#333'):
    if vertical:
        return f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+largo}" stroke="{col}" stroke-width="1.4"/>' + sub(x - 4, y + largo / 2 + 3, txt, col, 8.5, 400, 'end')
    return f'<line x1="{x}" y1="{y}" x2="{x+largo}" y2="{y}" stroke="{col}" stroke-width="1.4"/>' + sub(x + largo / 2, y + 12, txt, col, 8.5, 400)


def _num(x, y, n, col='#6b45a8'):
    return f'<circle cx="{x}" cy="{y}" r="8" fill="{col}"/>' + rotulo(x, y + 3.2, str(n), 8.5, 'middle', '#fff', 700)


def fig_celula_me():
    """Diapositiva 4: célula beta al microscopio electrónico."""
    b = []
    rnd = random.Random(4)
    usados = []
    cont = [(120, 40), (250, 20), (330, 90), (350, 170), (300, 250), (170, 270), (70, 220), (40, 130)]
    d = 'M' + ' L'.join(f'{x},{y}' for x, y in cont) + ' Z'
    b.append(f'<path d="{d}" fill="#e9e6e0" stroke="#777" stroke-width="2" stroke-linejoin="round"/>')
    b.append('<ellipse cx="160" cy="160" rx="82" ry="74" fill="#cfcac2" stroke="#666" stroke-width="1.6"/>')
    for i in range(260):
        x, y = rnd.uniform(50, 340), rnd.uniform(30, 260)
        if ((x - 160) / 90) ** 2 + ((y - 160) / 82) ** 2 < 1:
            continue
        inside = all(True for _ in [0])
        # descarta puntos fuera del contorno aproximado
        if x + y < 170 or x - y > 250 or y - x > 160 or x + y > 560:
            continue
        if any((x-px)**2+(y-py)**2 < 15**2 for px,py in usados):
            continue
        usados.append((x,y))
        r = rnd.uniform(4.5, 7)
        b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#f7f5f0" stroke="#888" stroke-width=".8"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{r*.55:.1f}" fill="#333"/>')
    b.append(sub(160, 164, 'núcleo', '#444', 10, 700))
    b.append(f'<line x1="300" y1="70" x2="420" y2="70" stroke="#555"/>' + sub(426, 74, 'gránulos de secreción (insulina),', '#333', 9.5, 700, 'start') + sub(426, 88, 'de núcleo denso', '#333', 9.5, 400, 'start'))
    b.append(sub(426, 180, 'célula β pancreática de los', '#333', 9.5, 700, 'start') + sub(426, 194, 'islotes de Langerhans', '#333', 9.5, 700, 'start'))
    b.append(sub(426, 214, 'secreta insulina en respuesta a', '#333', 9.5, 400, 'start') + sub(426, 228, 'la concentración de glucosa en sangre', '#333', 9.5, 400, 'start'))
    return SVG(700, 280, ''.join(b))


def fig_vm_glucosa_num(numeros=True):
    """Diapositivas 5 y 10: potencial de membrana con la glucosa (con la secuencia numerada si numeros)."""
    b = []
    X0, W = 60, 620
    def fila(y0, segs):
        s = ejes(X0, y0, W, 80, 'mV')
        s += sub(X0 - 6, y0 + 14, '−20', '#444', 8.5, 400, 'end') + sub(X0 - 6, y0 + 74, '−60', '#444', 8.5, 400, 'end')
        pts = []
        for (a, bb, tipo, per, fr) in segs:
            if tipo == 'reposo':
                pts += [(a, y0 + 72), (bb - 14, y0 + 70), (bb, y0 + 66)]
            else:
                pts += rafagas(a, bb, y0 + 66, y0 + 44, y0 + 14, per, fr, 6, int(a), tipo == 'continuo')
        return s + poli(pts, '#1d4a8c', 1.2)
    y1, y2 = 38, 164
    b.append(fila(y1, [(X0, X0 + 120, 'reposo', 0, 0), (X0 + 120, X0 + 420, 'raf', 40, .45), (X0 + 420, X0 + W, 'raf', 40, .8)]))
    b.append(fila(y2, [(X0, X0 + 200, 'raf', 30, .9), (X0 + 200, X0 + W, 'continuo', 0, 0)]))
    for x, t, y in ((X0 + 4, '5,6', y1), (X0 + 120, '11,1', y1), (X0 + 420, '16,7', y1), (X0 + 200, '22,2', y2), (X0 + 420, '27,6', y2)):
        b.append(f'<line x1="{x}" y1="{y-8}" x2="{x}" y2="{y+2}" stroke="#c0392b" stroke-width="1.5"/>' + sub(x + 4, y - 10, t + ' mM', '#c0392b', 8.8, 700, 'start'))
    b.append(sub(X0 + 4, y1 - 22, 'glucosa (mM)', '#c0392b', 9, 700, 'start'))
    if numeros:
        b.append(_num(X0 + 106, y1 + 52, 1) + _num(X0 + 128, y1 + 4, 2) + _num(X0 + 152, y1 + 84, 3) + _num(X0 + 300, y2 + 30, 4))
    b.append(_barra(X0 + 4, y2 + 100, 50, '1 min'))
    return SVG(700, 284, ''.join(b))


def fig_katp_diapo():
    """Diapositivas 6 y 7: registros del canal de K+ regulado por ATP."""
    b = []
    def traza(x0, y0, w, prob, amp, semilla, n=None):
        rnd = random.Random(semilla)
        pts = []
        for i in range(int(w)):
            p = prob(i)
            pts.append((x0 + i, y0 + (amp * rnd.uniform(.5, 1) if rnd.random() < p else 0) + rnd.uniform(-.8, .8)))
        return poli(pts, '#222', .9)
    # D: parche aislado, se añade ATP
    X0, W = 30, 290
    b.append(sub(X0, 20, 'D', '#222', 11, 700, 'start') + sub(X0 + 120, 20, 'parche aislado', '#222', 9.5, 400))
    b.append(f'<line x1="{X0+170}" y1="34" x2="{X0+W}" y2="34" stroke="#9a6a08" stroke-width="1.6"/>' + sub(X0 + 232, 29, '3 mM ATP', '#9a6a08', 9, 700))
    b.append(traza(X0, 46, W, lambda i: .5 if i < 170 else .0, 24, 1))
    b.append(_barra(X0 - 6, 52, 14, '5 pA', True) + _barra(X0, 90, 20, '2 s'))
    # E: ATP al principio, se quita
    b.append(sub(X0, 130, 'E', '#222', 11, 700, 'start'))
    b.append(f'<line x1="{X0+4}" y1="140" x2="{X0+110}" y2="140" stroke="#9a6a08" stroke-width="1.6"/>' + sub(X0 + 56, 135, '3 mM ATP', '#9a6a08', 9, 700))
    b.append(traza(X0, 152, W, lambda i: .0 if i < 120 else .55, 26, 2))
    b.append(_barra(X0 - 6, 158, 14, '5 pA', True) + _barra(X0, 198, 20, '2 s'))
    # A, B, C: según la glucosa (célula intacta)
    X1, W1 = 380, 290
    for k, (let, gl, p) in enumerate((('A', '0 mM de glucosa', .55), ('B', '2 mM de glucosa', .08), ('C', '5 mM de glucosa', .025))):
        y = 30 + k * 62
        b.append(sub(X1, y, let, '#222', 11, 700, 'start') + sub(X1 + 16, y, gl, '#222', 9.5, 400, 'start'))
        b.append(traza(X1, y + 12, W1, lambda i, p=p: p, 18, 10 + k))
    b.append(sub(X1 + W1 + 8, 46, 'c', '#222', 10, 700, 'start') + sub(X1 + W1 + 8, 64, 'a', '#222', 10, 700, 'start'))
    b.append(_barra(X1 - 8, 42, 14, '', True) + sub(X1 - 12, 52, '4 pA', '#333', 8.5, 400, 'end'))
    b.append(sub(350, 232, 'Corriente a través del canal (cada salto hacia abajo es una apertura) frente al tiempo.', '#444', 9.2))
    return SVG(700, 242, ''.join(b))


def fig_islote_dos():
    """Diapositiva 9: dos células beta del mismo islote registradas a la vez."""
    b = []
    rnd = random.Random(9)
    cx, cy = 110, 150
    b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="80" ry="62" fill="#f6f3ee" stroke="#333" stroke-width="1.6"/>')
    for i in range(90):
        a = rnd.uniform(0, 2 * math.pi); r = math.sqrt(rnd.uniform(0, 1))
        x, y = cx + 72 * r * math.cos(a), cy + 54 * r * math.sin(a)
        f = '#333' if rnd.random() < .18 else 'none'
        b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="6" fill="{f}" stroke="#555" stroke-width=".7"/>')
    b.append('<line x1="80" y1="40" x2="96" y2="104" stroke="#555" stroke-width="2"/><line x1="140" y1="40" x2="126" y2="104" stroke="#555" stroke-width="2"/>')
    b.append('<circle cx="80" cy="40" r="3" fill="none" stroke="#555"/><circle cx="140" cy="40" r="3" fill="none" stroke="#555"/>')
    b.append(sub(110, 26, '(20 µm)', '#222', 9.5, 700))
    b.append(sub(110, 230, 'islote con dos microelectrodos', '#444', 9, 400))
    X0, W = 270, 400
    for k, nombre in enumerate(('célula 1', 'célula 2')):
        y0 = 24 + k * 110
        b.append(f'<line x1="{X0-10}" y1="{y0}" x2="{X0-10}" y2="{y0+80}" stroke="#333"/>')
        b.append(sub(X0 - 14, y0 + 6, '−15 mV', '#444', 8.5, 400, 'end') + sub(X0 - 14, y0 + 80, '−35', '#444', 8.5, 400, 'end'))
        pts = [(X0, y0 + 76)]
        for s0 in (30, 165, 300):
            pts += [(X0 + s0, y0 + 74), (X0 + s0 + 2, y0 + 36)]
            rn = random.Random(s0 + k)
            xx = X0 + s0 + 2
            while xx < X0 + s0 + 56:
                pts += [(xx + 2, y0 + rn.uniform(2, 14)), (xx + 4, y0 + 36)]
                xx += 4
            pts += [(X0 + s0 + 62, y0 + 44), (X0 + s0 + 70, y0 + 76), (X0 + s0 + 135, y0 + 74)]
        pts = [(x, y) for x, y in pts if x <= X0 + W]
        b.append(poli(pts, '#1d4a8c', 1.1) + sub(X0 + W, y0 + 4, nombre, '#222', 9, 700, 'end'))
    b.append(_barra(X0 + 150, 236, 100, '30 s'))
    return SVG(700, 254, ''.join(b))


def fig_nifedipino_diapo():
    """Diapositiva 8: control y nifedipina, 0-5 min."""
    b = []
    X0, W = 70, 600
    for k, (tit, bloq) in enumerate((('control', False), ('nifedipina', True))):
        y0 = 26 + k * 110
        b.append(f'<line x1="{X0}" y1="{y0}" x2="{X0}" y2="{y0+76}" stroke="#333"/>' + sub(X0 - 4, y0 + 6, 'mV', '#444', 8.5, 400, 'end'))
        b.append(sub(X0 - 6, y0 + 74, '−60', '#444', 8.5, 400, 'end'))
        b.append(f'<line x1="{X0}" y1="{y0+72}" x2="{X0+W}" y2="{y0+72}" stroke="#999" stroke-dasharray="3,3"/>')
        if not bloq:
            pts = [(X0, y0 + 71), (X0 + 100, y0 + 70), (X0 + 160, y0 + 62), (X0 + 170, y0 + 28)]
            rn = random.Random(2)
            xx = X0 + 170
            while xx < X0 + 230:
                pts += [(xx + 2, y0 + rn.uniform(4, 10)), (xx + 4, y0 + 28)]; xx += 4
            pts += [(X0 + 232, y0 + 60)]
            pts += rafagas(X0 + 240, X0 + W, y0 + 60, y0 + 36, y0 + 6, 28, .5, 6, 3)
        else:
            pts = [(X0, y0 + 71)] + [(X0 + i * 6, y0 + 71 - 26 * (1 / (1 + math.exp(-(i - 45) / 14)))) for i in range(1, 101)]
        b.append(poli(pts, '#1d4a8c', 1.2))
        b.append(sub(X0 + W / 2, y0 + 2, tit, ROJ if bloq else '#222', 10, 700))
    ya = 236
    b.append(f'<line x1="{X0}" y1="{ya}" x2="{X0+W}" y2="{ya}" stroke="#333"/>')
    for i in range(6):
        x = X0 + i * W / 5
        b.append(f'<line x1="{x}" y1="{ya}" x2="{x}" y2="{ya-5}" stroke="#333"/>' + sub(x, ya + 13, str(i), '#444', 8.5))
    b.append(sub(X0 + W / 2, ya + 28, 'tiempo (min)', '#444', 9))
    return SVG(700, 270, ''.join(b))


def fig_calcio_diapo():
    """Diapositiva 11: Ca2+ intracelular (fluorescencia) y potencial de membrana."""
    b = []
    X0, W = 90, 580
    xg = X0 + 150
    b.append(f'<path d="M{X0},34 L{xg},34 L{xg},24 L{X0+W},24" fill="none" stroke="#333" stroke-width="1.2"/>')
    b.append(sub(X0 + 70, 30, '11 mM de glucosa', '#c0392b', 9.5, 700) + sub(xg + 200, 18, '16,7 mM de glucosa', '#c0392b', 9.5, 700))
    # episodios (inicio, duración)
    ep = [(X0 + 10, 8), (X0 + 80, 8), (X0 + 180, 10), (X0 + 215, 70)]
    x = X0 + 310
    while x < X0 + W - 20:
        ep.append((x, 30)); x += 54
    y1, y2 = 50, 150
    b.append(f'<line x1="{X0-8}" y1="{y1}" x2="{X0-8}" y2="{y1+70}" stroke="#333"/>' + sub(X0 - 12, y1 + 6, '0,8', '#444', 8.5, 400, 'end') + sub(X0 - 12, y1 + 70, '0,6', '#444', 8.5, 400, 'end'))
    b.append(sub(X0 - 40, y1 + 30, 'F₄₁₀ entre', '#333', 8.5, 700, 'end') + sub(X0 - 40, y1 + 42, 'F₄₈₀', '#333', 8.5, 700, 'end'))
    pc, pv = [(X0, y1 + 62)], [(X0, y2 + 60)]
    for (s, d) in ep:
        pc += [(s, y1 + 62), (s + 3, y1 + 22), (s + d, y1 + 26), (s + d + 10, y1 + 60)]
        pv += [(s, y2 + 60), (s + 2, y2 + 22)]
        xx = s + 2
        rn = random.Random(s)
        while xx < s + d:
            pv += [(xx + 1.5, y2 + rn.uniform(4, 12)), (xx + 3, y2 + 22)]; xx += 3
        pv += [(s + d + 3, y2 + 60)]
    pc.append((X0 + W, y1 + 60)); pv.append((X0 + W, y2 + 60))
    b.append(poli(pc, '#1b6f87', 1.6) + poli(pv, '#1d4a8c', 1))
    b.append(f'<line x1="{X0-8}" y1="{y2}" x2="{X0-8}" y2="{y2+70}" stroke="#333"/>' + sub(X0 - 12, y2 + 24, '−40', '#444', 8.5, 400, 'end') + sub(X0 - 12, y2 + 62, '−60', '#444', 8.5, 400, 'end') + sub(X0 - 40, y2 + 44, 'mV', '#333', 8.5, 700, 'end'))
    b.append(_barra(X0 + 40, y2 + 90, 80, '1 min'))
    return SVG(700, 262, ''.join(b))
