"""Figuras 3D del Tema 9 (transporte de agua, acuaporinas, volumen celular). Las mete ins_t09.py."""
import sys, math, random
sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/herramientas')
for t in ('tema11', 'tema14', 'tema07', 'tema08'):
    sys.path.insert(0, f'/home/user/Javier-Falero-lvarez/biofisica/apuntes/{t}')
from dibujos3d import *
from figs_t11 import llamada, bicapa_arco, AZ, MOR, NAR, VER, ROJ, GRI
from figs_t14 import SVG, blob, pill, lig, COL
from figs_t08 import tit, sub, fl, membrana, haz, barra3d, eritrocito, glu, hp

AGUA_C = '#2f78b7'
SOL = 'Cl'          # soluto: esferas verdes

def h2o(x, y, s=3.2, ang=0):
    return agua(x, y, s, ang)

# ------------------------------------------------------------------ tanque de vidrio en perspectiva
def tanque(x, y, w, h, d=34, ni=0.6, nd=0.6, sep=True, si=0, sd=0, semilla=1, rosa_d=False, rosa_i=False, rsol=4.2, aguas=0):
    """Cubeta de vidrio vista de frente y un poco desde arriba. (x,y) = esquina superior izquierda del frente.
    ni/nd = nivel del agua (fracción de h) a la izquierda/derecha; si/sd = nº de partículas de soluto."""
    rnd = random.Random(semilla)
    dx, dy = d * .7, -d * .5
    s = sombra(x + w / 2 + dx / 2, y + h + 6, w * .58, 9)
    # pared del fondo
    s += f'<polygon points="{f(x+dx)},{f(y+dy)} {f(x+w+dx)},{f(y+dy)} {f(x+w+dx)},{f(y+h+dy)} {f(x+dx)},{f(y+h+dy)}" fill="#eef5fa" stroke="#9fb6c6" stroke-width=".8"/>'
    s += f'<polygon points="{f(x)},{f(y+h)} {f(x+dx)},{f(y+h+dy)} {f(x+w+dx)},{f(y+h+dy)} {f(x+w)},{f(y+h)}" fill="#dfe9f1" stroke="#9fb6c6" stroke-width=".8"/>'
    mid = x + w / 2
    def agua_bloque(x1, x2, niv, rosa):
        yt = y + h * (1 - niv)
        g1, g2 = ('#fbe3ef', '#e7a9c6') if rosa else ('#dff1fb', '#9fd0ee')
        gid = f'gt{abs(hash((x1, yt, rosa))) % 10**7}'
        o = (f'<linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{g1}"/><stop offset="1" stop-color="{g2}"/></linearGradient>')
        o += f'<polygon points="{f(x2)},{f(yt)} {f(x2+dx)},{f(yt+dy)} {f(x2+dx)},{f(y+h+dy)} {f(x2)},{f(y+h)}" fill="{g2}" opacity=".9"/>'
        o += f'<rect x="{f(x1)}" y="{f(yt)}" width="{f(x2-x1)}" height="{f(y+h-yt)}" fill="url(#{gid})" opacity=".92"/>'
        o += f'<polygon points="{f(x1)},{f(yt)} {f(x1+dx)},{f(yt+dy)} {f(x2+dx)},{f(yt+dy)} {f(x2)},{f(yt)}" fill="{g1}" stroke="{g2}" stroke-width=".8" opacity=".95"/>'
        return o, yt
    a1, yti = agua_bloque(x, mid - (3 if sep else 0), ni, rosa_i)
    a2, ytd = agua_bloque(mid + (3 if sep else 0), x + w, nd, rosa_d)
    s += a1 + a2
    def particulas(x1, x2, yt, n, tipo):
        o = ''
        pts = sorted(((rnd.uniform(x1 + 8, x2 - 8), rnd.uniform(yt + 10, y + h - 8), rnd.uniform(0, 1)) for _ in range(n)), key=lambda p: -p[2])
        for px, py, z in pts:
            px2, py2 = px + dx * z * .6, py + dy * z * .6
            o += esfera(px2, py2, rsol * (1 - .25 * z), tipo) if tipo != 'agua' else h2o(px2, py2, 3 * (1 - .2 * z), rnd.uniform(0, 360))
        return o
    s += particulas(x, mid - 4, yti, si, SOL) + particulas(mid + 4, x + w, ytd, sd, SOL)
    if aguas:
        s += particulas(x, mid - 4, yti, aguas, 'agua') + particulas(mid + 4, x + w, ytd, aguas, 'agua')
    if sep:   # membrana semipermeable: lámina con poros
        s += f'<polygon points="{f(mid-3)},{f(y)} {f(mid-3+dx)},{f(y+dy)} {f(mid-3+dx)},{f(y+h+dy)} {f(mid-3)},{f(y+h)}" fill="#b07a4e" opacity=".55"/>'
        s += f'<rect x="{f(mid-3)}" y="{f(y)}" width="6" height="{f(h)}" fill="url(#c_protK2)"/>'
        for k in range(int(h / 9)):
            s += f'<circle cx="{f(mid)}" cy="{f(y+5+k*9)}" r="1.3" fill="#3a2210" opacity=".8"/>'
    # aristas de vidrio y brillo
    s += f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="none" stroke="#7d97aa" stroke-width="1.4"/>'
    s += f'<polyline points="{f(x)},{f(y)} {f(x+dx)},{f(y+dy)} {f(x+w+dx)},{f(y+dy)} {f(x+w)},{f(y)}" fill="none" stroke="#7d97aa" stroke-width="1.2"/>'
    s += f'<polyline points="{f(x+w+dx)},{f(y+dy)} {f(x+w+dx)},{f(y+h+dy)} {f(x+w)},{f(y+h)}" fill="none" stroke="#7d97aa" stroke-width="1.2"/>'
    s += f'<rect x="{f(x+5)}" y="{f(y+6)}" width="5" height="{f(h-14)}" rx="2.5" fill="#fff" opacity=".55"/>'
    return s, yti, ytd

# ====================================================================== F1. las dos fuerzas
def fig_dos_fuerzas():
    b = [tit(165, 18, 'Presión HIDROSTÁTICA', AZ) + sub(165, 33, 'se empuja con un émbolo')]
    sv, yi, yd = tanque(30, 80, 250, 160, ni=.8, nd=.8, semilla=2)
    b.append(sv)
    # émbolo
    b.append(f'<rect x="38" y="{f(yi-14)}" width="114" height="14" fill="url(#v_metal)" stroke="#4b4f55"/>')
    b.append(cilindro_h(88, yi - 60, 0, 0, 'metal') if False else '')
    b.append(f'<rect x="88" y="{f(yi-70)}" width="12" height="56" fill="url(#c_metal)" stroke="#4b4f55"/>')
    b.append(flecha([(94, yi - 96), (94, yi - 74)], 3.6, ROJ))
    for k in range(3):
        b.append(fl(115, yi + 30 + k * 30, 205, yi + 30 + k * 30, AGUA_C, 3))
    b.append(sub(95, 262, 'más presión', '#333', 10, 700) + sub(215, 262, 'menos presión', '#333', 10, 700))
    b.append(sub(165, 280, 'el agua va de más P a menos P', AZ, 10.5, 700))
    b.append(tit(495, 18, 'Presión OSMÓTICA', '#b03a6f') + sub(495, 33, 'diferencia de soluto'))
    sv, yi, yd = tanque(360, 80, 250, 160, ni=.8, nd=.8, sd=22, rosa_d=True, semilla=3)
    b.append(sv)
    for k in range(3):
        b.append(fl(420, yi + 30 + k * 30, 510, yi + 30 + k * 30, AGUA_C, 3))
    b.append(sub(425, 262, 'diluido', '#333', 10, 700) + sub(545, 262, 'concentrado', '#333', 10, 700))
    b.append(sub(495, 280, 'el agua va hacia más soluto', '#b03a6f', 10.5, 700))
    return SVG(660, 292, ''.join(b))

# ====================================================================== F2. tubo semipermeable
def fig_tubo():
    b = []
    sv, yi, yd = tanque(30, 150, 330, 120, ni=.75, nd=.75, sep=False, aguas=9, semilla=5)
    b.append(sv)
    # tubo de vidrio con bolsa semipermeable
    tx = 190
    b.append(f'<rect x="{tx-9}" y="20" width="18" height="{f(yi+40-20)}" fill="#f3f8fb" stroke="#7d97aa" stroke-width="1.2"/>')
    b.append(f'<rect x="{tx-7}" y="44" width="14" height="{f(yi+40-44)}" fill="#f5c6dc"/>')
    b.append(f'<rect x="{tx-6}" y="24" width="3" height="{f(yi+10)}" fill="#fff" opacity=".7"/>')
    b.append(f'<path d="M{tx-9},{f(yi+30)} C{tx-60},{f(yi+40)} {tx-62},{f(yi+105)} {tx},{f(yi+105)} C{tx+62},{f(yi+105)} {tx+60},{f(yi+40)} {tx+9},{f(yi+30)} Z" fill="#f5c6dc" stroke="#9a6a3e" stroke-width="3" stroke-dasharray="1.5,2.5"/>')
    rnd = random.Random(7)
    for k in range(14):
        b.append(esfera(tx + rnd.uniform(-38, 38), yi + rnd.uniform(48, 95), 3.6, SOL))
    for k in range(4):
        a = math.radians(200 + k * 45)
        x1, y1 = tx + 80 * math.cos(a), yi + 70 + 45 * math.sin(a)
        b.append(fl(x1 - 20 * math.cos(a) * -0 + (-20 if x1 < tx else 20), y1 + 10, x1 + (6 if x1 < tx else -6), y1 + 4, AGUA_C, 2.6))
    b.append(linea(tx + 22, 44, tx + 22, yi, '#333', 1) + flecha([(tx + 22, 60), (tx + 22, 44)], 1.4, '#333') + flecha([(tx + 22, yi - 16), (tx + 22, yi)], 1.4, '#333'))
    b.append(rotulo(tx + 28, (44 + yi) / 2, 'h', 13, 'start', '#222', 700) + rotulo(tx + 28, (44 + yi) / 2 + 16, '→ π', 11, 'start', ROJ, 700))
    pasos = ['1. entra agua (atraída por el soluto)', '2. el líquido sube por el tubo', '3. la columna crea presión hidrostática', '4. sube hasta que esa presión iguala a la osmótica']
    for i, t in enumerate(pasos):
        b.append(rotulo(395, 60 + i * 26, t, 10.5, 'start', AZ if i < 3 else ROJ, 700))
    b.append(rotulo(395, 182, 'la altura h a la que se para', 10, 'start', '#555'))
    b.append(rotulo(395, 196, 'mide la presión osmótica', 10, 'start', '#555'))
    return SVG(660, 300, ''.join(b))

# ====================================================================== F3. signos de ΔP y Δπ
def fig_signos_agua():
    b = [tit(165, 18, 'Hidrostática: −ΔP', AZ) + sub(165, 33, 'el agua va a MENOS presión'),
         tit(495, 18, 'Osmótica: +σΔπ', '#b03a6f') + sub(495, 33, 'el agua va a MÁS presión osmótica')]
    sv, yi, yd = tanque(40, 80, 240, 130, ni=.85, nd=.45, aguas=5, semilla=9)
    b.append(sv)
    b.append(sub(100, yi + 20, 'P₁ alta', '#222', 10, 700) + sub(220, yd + 20, 'P₂ baja', '#222', 10, 700))
    b.append(fl(110, 180, 210, 180, AGUA_C, 3.4))
    b.append(sub(100, 68, '1 (origen)', '#555', 9.5, 700) + sub(220, 68, '2 (destino)', '#555', 9.5, 700))
    b.append(sub(165, 238, 'ΔP = P₂ − P₁ < 0', '#222', 10.5, 700) + sub(165, 254, 'con el signo menos: −ΔP > 0 ✓', VER, 10, 700))
    b.append(sub(165, 270, 'igual que la concentración en Fick', '#555', 9.5))
    sv, yi, yd = tanque(370, 80, 240, 130, ni=.7, nd=.7, si=5, sd=20, rosa_d=True, semilla=10)
    b.append(sv)
    b.append(sub(430, 68, '1 (origen)', '#555', 9.5, 700) + sub(550, 68, '2 (destino)', '#555', 9.5, 700))
    b.append(sub(430, yi + 18, 'π₁ baja', '#222', 10, 700) + sub(550, yi + 18, 'π₂ alta', '#222', 10, 700))
    b.append(fl(440, 180, 540, 180, AGUA_C, 3.4))
    b.append(sub(495, 238, 'Δπ ya sale positivo en ese sentido', '#222', 10.5, 700) + sub(495, 254, 'no lleva signo menos ✓', VER, 10, 700))
    b.append(sub(495, 270, 'el gradiente se escribe siempre igual: destino − origen', '#555', 9.5))
    return SVG(660, 280, ''.join(b))

# ====================================================================== F4. más agua, menos π
def fig_mas_agua():
    b = []
    sv, yi, yd = tanque(40, 70, 300, 150, ni=.75, nd=.75, si=3, sd=18, rosa_d=True, aguas=0, semilla=12)
    b.append(sv)
    rnd = random.Random(13)
    for k in range(26):
        b.append(h2o(rnd.uniform(52, 180), rnd.uniform(yi + 12, 210), 3, rnd.uniform(0, 360)))
    for k in range(10):
        b.append(h2o(rnd.uniform(200, 330), rnd.uniform(yi + 12, 210), 3, rnd.uniform(0, 360)))
    b.append(fl(150, 150, 240, 150, AGUA_C, 4))
    b.append(sub(115, 245, 'lado diluido', AZ, 10.5, 700) + sub(115, 260, 'mucha agua · π baja', '#555', 9.5))
    b.append(sub(265, 245, 'lado concentrado', '#b03a6f', 10.5, 700) + sub(265, 260, 'menos agua · π alta', '#555', 9.5))
    b.append(rotulo(395, 100, 'El agua sigue bajando', 11, 'start', '#222', 700))
    b.append(rotulo(395, 116, 'su propio gradiente:', 11, 'start', '#222', 700))
    b.append(rotulo(395, 132, 'de más agua a menos agua', 11, 'start', AZ, 700))
    b.append(rotulo(395, 160, 'solo parece que «sube» porque', 10, 'start', '#555'))
    b.append(rotulo(395, 174, 'medimos π, que va al revés', 10, 'start', '#555'))
    return SVG(660, 275, ''.join(b))

# ====================================================================== F5. permeabilidad y mercuriales
def fig_pistas():
    b = [tit(170, 16, 'Pf medido (cm/s)'), sub(170, 30, 'escala logarítmica')]
    for i, (v, hgt, col, lab) in enumerate([('0,0005', 40, 'placa', 'bicapa sola'), ('0,01 (×20)', 120, 'protG', 'membrana biológica'), ('hasta ×100', 190, 'cola', 'algunas células')]):
        x = 50 + i * 95
        b.append(barra3d(x, 255, 52, hgt, col, '', 12))
        b.append(sub(x + 30, 255 - hgt - 18, v, '#222', 10, 700) + sub(x + 26, 272, lab, '#333', 9.5, 700))
    b.append(tit(495, 16, 'Las dos pistas'))
    b.append(sub(495, 38, '1 · el número no cuadra: pasa mucha más agua', AZ, 10, 700))
    b.append(sub(495, 52, 'de la que explica la difusión por la bicapa', AZ, 10, 700))
    def aqp(x, y, bloq):
        s = haz(x, y, 100, 64, 'protG', None)
        s += f'<rect x="{f(x-4)}" y="{f(y-50)}" width="8" height="100" fill="url(#agua)"/>'
        if bloq:
            s += esfera(x, y - 52, 9, 'gris', txt='Hg', tsize=8)
        else:
            for k in range(4):
                s += h2o(x, y - 36 + k * 24, 3.4, 90)
        return s
    sv, ((p, py), (q, qy)) = membrana(350, 175, 280, [(70, 64, lambda x, y: aqp(x, y, False)), (200, 64, lambda x, y: aqp(x, y, True))], 100, 14)
    b.append(sv)
    b.append(fl(p + 42, py - 50, p + 42, py + 50, AGUA_C, 3) + rotulo(p - 40, py - 66, 'el agua pasa', 9.5, 'start', AZ, 700))
    b.append(rotulo(q + 26, qy - 18, '✕', 22, 'start', ROJ, 700))
    b.append(sub(495, 258, '2 · los mercuriales (Hg) lo bloquean:', ROJ, 10, 700))
    b.append(sub(495, 272, 'si algo se puede bloquear, hay una proteína', '#333', 10, 700))
    return SVG(660, 285, ''.join(b))

# ====================================================================== F7. ovocitos
def ovocito(cx, cy, r, roto=False):
    if roto:
        s = ''
        for k in range(10):
            a = math.radians(k * 36 + 10)
            s += f'<path d="M{f(cx+r*.3*math.cos(a))},{f(cy+r*.3*math.sin(a))} L{f(cx+r*math.cos(a))},{f(cy+r*math.sin(a))}" stroke="#c08a3a" stroke-width="2.4" stroke-linecap="round"/>'
        for k in range(6):
            a = math.radians(k * 60 + 30)
            s += esfera(cx + r * .8 * math.cos(a), cy + r * .8 * math.sin(a), 4, 'Na', borde=False)
        return s
    s = sombra(cx + r * .15, cy + r * .95, r * .85, r * .22)
    s += f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="url(#soma2)" stroke="#a88a4a" stroke-width="1"/>'
    s += f'<path d="M{f(cx-r)},{f(cy)} A{f(r)},{f(r)} 0 0 1 {f(cx+r)},{f(cy)} Z" fill="#6b4a2a" opacity=".35"/>'
    s += f'<ellipse cx="{f(cx-r*.35)}" cy="{f(cy-r*.45)}" rx="{f(r*.25)}" ry="{f(r*.14)}" fill="#fff" opacity=".5"/>'
    return s

def fig_ovocitos():
    b = [tit(170, 16, 'Ovocitos en solución hipoosmótica')]
    b.append(rotulo(12, 50, 'control', 10, 'start', '#555', 700))
    b.append(rotulo(12, 140, 'con ARNm de AQP1', 10, 'start', AZ, 700))
    for k in range(4):
        b.append(ovocito(55 + k * 78, 90, 22 + k * 0.5))
        r = [22, 27, 33, 30][k]
        b.append(ovocito(55 + k * 78, 190, r, roto=(k == 3)))
        b.append(sub(55 + k * 78, 245, ['0 s', '30 s', '1 min', '¡revienta!'][k], ROJ if k == 3 else '#777', 9.5, 700))
    for k in range(3):
        b.append(flecha([(80 + k * 78, 190), (100 + k * 78, 190)], 1.6, '#aaa'))
    # gráfica
    X0, Y0, W, Hh = 400, 240, 230, 190
    b.append(tit(515, 16, 'Volumen relativo'))
    b.append(linea(X0, Y0, X0 + W, Y0, '#333', 1.2) + linea(X0, Y0, X0, Y0 - Hh, '#333', 1.2))
    b.append(f'<path d="M{X0},{Y0-20} C{X0+80},{Y0-60} {X0+150},{Y0-130} {X0+190},{Y0-175}" fill="none" stroke="{AZ}" stroke-width="2.6"/>')
    b.append(rotulo(X0 + 196, Y0 - 168, '✕', 16, 'middle', ROJ, 700) + rotulo(X0 + 150, Y0 - 170, 'AQP1', 10, 'end', AZ, 700))
    b.append(f'<path d="M{X0},{Y0-20} L{X0+W},{Y0-30}" fill="none" stroke="#666" stroke-width="2.2"/>' + rotulo(X0 + W, Y0 - 38, 'control', 10, 'end', '#555', 700))
    b.append(rotulo(X0 + W, Y0 + 14, 'tiempo', 9, 'end', '#555') + rotulo(X0 - 4, Y0 - Hh - 4, 'volumen', 9, 'start', '#555'))
    return SVG(660, 262, ''.join(b))

# ====================================================================== F8. topología de la AQP1
def fig_topologia():
    b = []
    ym = 150
    def prot(px, py):
        s = ''
        xs = [px - 190, px - 130, px - 70, px + 40, px + 100, px + 160]
        top, bot = py - 48, py + 48
        c = '#2b4b6b'
        s += f'<path d="M{xs[0]},{bot} q-20,30 -50,30" fill="none" stroke="{c}" stroke-width="2.6"/>'
        s += f'<path d="M{xs[0]},{top} C{xs[0]+10},{top-40} {xs[1]-10},{top-40} {xs[1]},{top}" fill="none" stroke="{c}" stroke-width="2.6"/>'
        # B: desde dentro, entra a media membrana
        s += f'<path d="M{xs[1]},{bot} C{xs[1]+6},{bot+30} {xs[1]+24},{py+10} {xs[1]+30},{py} C{xs[1]+36},{py+10} {xs[2]-6},{bot+30} {xs[2]},{bot}" fill="none" stroke="{ROJ}" stroke-width="3.4"/>'
        s += f'<path d="M{xs[2]},{top} C{xs[2]+30},{top-60} {xs[3]-30},{top-60} {xs[3]},{top}" fill="none" stroke="{c}" stroke-width="2.6"/>'
        s += f'<path d="M{xs[3]},{bot} C{xs[3]+10},{bot+40} {xs[4]-10},{bot+40} {xs[4]},{bot}" fill="none" stroke="{c}" stroke-width="2.6"/>'
        s += f'<path d="M{xs[4]},{top} C{xs[4]+6},{top-30} {xs[4]+24},{py-10} {xs[4]+30},{py} C{xs[4]+36},{py-10} {xs[5]-6},{top-30} {xs[5]},{top}" fill="none" stroke="{ROJ}" stroke-width="3.4"/>'
        s += f'<path d="M{xs[5]},{bot} q20,30 50,30" fill="none" stroke="{c}" stroke-width="2.6"/>'
        for i, x in enumerate(xs):
            s += helice(x, top, x, bot, 18, 'protG' if i < 3 else 'protCl')
            s += rotulo(x, py + 4, str(i + 1), 11, 'middle', '#fff', 700)
        s += pill(xs[1] + 30, py - 2, 'NPA', '#c0392b', 9) + pill(xs[4] + 30, py + 2, 'NPA', '#c0392b', 9)
        for t, x, y in [('A', (xs[0] + xs[1]) / 2, top - 36), ('B', xs[1] + 30, bot + 34), ('C', (xs[2] + xs[3]) / 2, top - 50), ('D', (xs[3] + xs[4]) / 2, bot + 40), ('E', xs[4] + 30, top - 30)]:
            s += rotulo(x, y, t, 12, 'middle', ROJ if t in 'BE' else '#2b4b6b', 700)
        s += rotulo(xs[0] - 55, bot + 34, 'N', 11, 'middle', '#2b4b6b', 700) + rotulo(xs[5] + 55, bot + 34, 'C', 11, 'middle', '#2b4b6b', 700)
        return s
    sv, ((p, py),) = membrana(10, ym, 620, [(320, 1, prot)], 100, 21)
    b.append(sv)
    b.append(sub(p - 130, 260, 'repetición 1 (S1–S3)', AZ, 10, 700) + sub(p + 100, 260, 'repetición 2 (S4–S6)', VER, 10, 700))
    b.append(sub(330, 282, 'Los lazos B (desde dentro) y E (desde fuera) se meten en la membrana y se encuentran en el centro: forman el poro', ROJ, 10, 700))
    b.append(rotulo(18, 60, 'FUERA', 9.5, 'start', GRI, 700) + rotulo(18, 225, 'DENTRO', 9.5, 'start', GRI, 700))
    return SVG(660, 292, ''.join(b))

# ====================================================================== F9. tetrámero
def monomero(cx, cy, r, h, col):
    c = CILINDROS[col]
    ry = r * .5
    s = sombra(cx + 4, cy + h + ry * .8, r, ry * .6)
    s += f'<path d="M{f(cx-r)},{f(cy)} L{f(cx-r)},{f(cy+h)} A{f(r)},{f(ry)} 0 0 0 {f(cx+r)},{f(cy+h)} L{f(cx+r)},{f(cy)} Z" fill="url(#c_{col})" stroke="{c[0]}" stroke-width=".8"/>'
    s += f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(r)}" ry="{f(ry)}" fill="{c[2]}" stroke="{c[0]}" stroke-width=".8"/>'
    s += f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(r*.28)}" ry="{f(ry*.28)}" fill="#1d2433"/>'
    s += h2o(cx, cy - 3, 3, 90)
    return s

def fig_tetramero():
    b = [tit(170, 16, 'Acuaporina: tetrámero con 4 poros', AZ)]
    cx, cy = 170, 120
    pos = [(cx - 40, cy - 22, 'protG'), (cx + 40, cy - 22, 'protCl'), (cx - 40, cy + 22, 'protK'), (cx + 40, cy + 22, 'protNa')]
    for x, y, col in sorted(pos, key=lambda p: p[1]):
        b.append(monomero(x, y, 38, 70, col))
    for x, y, col in pos:
        b.append(flecha([(x, y - 70), (x, y - 26)], 2.4, AGUA_C))
    b.append(sub(170, 262, 'cada monómero tiene SU poro: 4 canales de agua', AZ, 10, 700))
    b.append(tit(495, 16, 'Canal de K⁺: tetrámero con 1 poro', MOR))
    sys.path.insert(0, '/home/user/Javier-Falero-lvarez/biofisica/apuntes/tema07')
    from figs_t07b import anillo
    sv, _ = anillo(495, 110, 4, 0, 34, 80, ['protK2'])
    b.append(sv)
    b.append(ion(495, 108, 7, 'K') + flecha([(495, 52), (495, 96)], 2.4, MOR))
    b.append(sub(495, 262, 'las 4 subunidades forman UN poro central', MOR, 10, 700))
    return SVG(660, 275, ''.join(b))

# ====================================================================== F10. el poro: reloj de arena
def fig_poro():
    b = [tit(200, 16, 'El poro de la acuaporina, cortado: un reloj de arena')]
    cx, y0, y1 = 200, 40, 330
    # dos mitades de proteína (cortadas) con volumen
    for sg in (-1, 1):
        pts = [(cx + sg * 150, y0), (cx + sg * 40, y0), (cx + sg * 10, (y0 + y1) / 2 - 40), (cx + sg * 7, (y0 + y1) / 2), (cx + sg * 10, (y0 + y1) / 2 + 40), (cx + sg * 40, y1), (cx + sg * 150, y1)]
        d = 'M' + ' L'.join(f'{f(x)},{f(y)}' for x, y in pts) + ' Z'
        g = 'c_protG'
        b.append(f'<path d="{d}" fill="url(#{g})" stroke="#2b4b6b" stroke-width="1.2"/>')
        b.append(f'<path d="{d}" fill="#000" opacity=".08"/>')
        for k in range(3):
            yy = y0 + 30 + k * 95
            b.append(helice(cx + sg * (70 + 25 * k), yy, cx + sg * (60 + 25 * k), yy + 80, 18, 'protG', op=.75))
    # agua en el poro (vestíbulos y fila única)
    b.append(f'<path d="M{cx-40},{y0} L{cx-10},{(y0+y1)/2-40} L{cx-7},{(y0+y1)/2} L{cx-10},{(y0+y1)/2+40} L{cx-40},{y1} L{cx+40},{y1} L{cx+10},{(y0+y1)/2+40} L{cx+7},{(y0+y1)/2} L{cx+10},{(y0+y1)/2-40} L{cx+40},{y0} Z" fill="url(#agua)" opacity=".85"/>')
    rnd = random.Random(31)
    for k in range(7):
        b.append(h2o(cx + rnd.uniform(-22, 22), y0 + 10 + rnd.uniform(0, 30), 3.6, rnd.uniform(0, 360)))
        b.append(h2o(cx + rnd.uniform(-22, 22), y1 - 10 - rnd.uniform(0, 30), 3.6, rnd.uniform(0, 360)))
    for k in range(7):
        yy = (y0 + y1) / 2 - 75 + k * 25
        b.append(h2o(cx, yy, 4, 90 if k != 3 else 180))
    # residuos
    b.append(esfera(cx + 20, (y0 + y1) / 2 - 80, 8, 'pos', txt='R', tsize=8))
    b.append(llamada(cx + 26, (y0 + y1) / 2 - 80, 400, 80, ['restricción ar/R (≈ 2,8 Å):', 'el ancho de UNA molécula de agua;', 'la arginina (+) repele los cationes'], 'start', ROJ, 10))
    for sg in (-1, 1):
        b.append(esfera(cx + sg * 17, (y0 + y1) / 2, 7, 'Na', txt='N', tsize=8))
    b.append(llamada(cx + 22, (y0 + y1) / 2, 400, 180, ['las dos asparaginas (N) de los NPA:', 'el agua del centro se gira y queda', '«comprometida» con ellas'], 'start', '#8a6416', 10))
    b.append(hp(cx - 60, y0 + 14, 6) + rotulo(cx - 52, y0 + 30, '✕', 14, 'start', ROJ, 700))
    b.append(llamada(cx - 60, y0 + 14, 400, 270, ['el H⁺ no pasa: no puede saltar de agua', 'en agua porque el agua del centro no', 'acepta otro protón (se corta la cadena)'], 'start', ROJ, 10))
    b.append(rotulo(cx - 150, y0 + 14, 'fuera', 10, 'start', '#fff', 700) + rotulo(cx - 150, y1 - 8, 'dentro', 10, 'start', '#fff', 700))
    b.append(sub(cx, y1 + 22, '3 · 10⁹ moléculas de agua por segundo, en fila', AZ, 10.5, 700))
    return SVG(660, 365, ''.join(b))

# ====================================================================== F11. restricción estrecha / ancha
def glicerol(x, y, s=1.0):
    o = ''
    for k in range(3):
        o += linea(x - 10 * s + k * 10 * s, y, x - 10 * s + (k + 1) * 10 * s if k < 2 else x + 10 * s, y, '#555', 2 * s) if k < 2 else ''
    for k in range(3):
        cx_ = x - 10 * s + k * 10 * s
        o += esfera(cx_, y, 4.2 * s, 'gris') + linea(cx_, y, cx_, y - 9 * s, '#555', 1.5) + esfera(cx_, y - 10 * s, 3.4 * s, 'O')
    return o

def reloj(cx, y0, y1, estrecho, col):
    o = ''
    w = 7 if estrecho else 16
    for sg in (-1, 1):
        pts = [(cx + sg * 90, y0), (cx + sg * 30, y0), (cx + sg * w, (y0 + y1) / 2), (cx + sg * 30, y1), (cx + sg * 90, y1)]
        d = 'M' + ' L'.join(f'{f(x)},{f(y)}' for x, y in pts) + ' Z'
        o += f'<path d="{d}" fill="url(#c_{col})" stroke="{CILINDROS[col][0]}" stroke-width="1"/>'
    o += f'<path d="M{cx-30},{y0} L{cx-w},{(y0+y1)/2} L{cx-30},{y1} L{cx+30},{y1} L{cx+w},{(y0+y1)/2} L{cx+30},{y0} Z" fill="url(#agua)"/>'
    return o

def fig_restriccion():
    b = [tit(165, 16, 'Restricción estrecha'), tit(495, 16, 'Restricción ancha (acuagliceroporinas)')]
    b.append(reloj(165, 40, 230, True, 'protG'))
    for k in range(6):
        b.append(h2o(165, 55 + k * 32, 4, 90))
    b.append(sub(165, 255, 'solo agua (más lenta o más rápida)', AZ, 10, 700))
    b.append(reloj(495, 40, 230, False, 'protCl'))
    for k in range(3):
        b.append(h2o(495, 55 + k * 32, 4, 90))
    b.append(glicerol(495, 165, 1.0))
    b.append(h2o(495, 210, 4, 90))
    b.append(llamada(510, 160, 600, 140, 'glicerol', 'start', '#333', 10))
    b.append(sub(495, 255, 'agua y también glicerol', VER, 10, 700))
    return SVG(660, 268, ''.join(b))

# ====================================================================== F12. túbulo colector
def tubulo(cx, y0, y1, r, adh):
    o = ''
    o += f'<rect x="{f(cx-r)}" y="{y0}" width="{f(2*r)}" height="{f(y1-y0)}" fill="url(#c_dend)" stroke="#8a4a3a"/>'
    o += f'<rect x="{f(cx-r*.55)}" y="{y0}" width="{f(r*1.1)}" height="{f(y1-y0)}" fill="url(#agua)"/>'
    o += f'<ellipse cx="{cx}" cy="{y0}" rx="{r}" ry="{r*.35}" fill="#f6cdbd" stroke="#8a4a3a"/>' + f'<ellipse cx="{cx}" cy="{y0}" rx="{r*.55}" ry="{r*.19}" fill="#9fd0ee"/>'
    for k in range(int((y1 - y0) / 26)):
        y = y0 + 16 + k * 26
        o += linea(cx - r, y, cx - r * .55, y, '#c98a76', .8) + linea(cx + r * .55, y, cx + r, y, '#c98a76', .8)
    if adh:
        for k in range(5):
            y = y0 + 50 + k * 52
            for sg in (-1, 1):
                o += f'<rect x="{f(cx+sg*r*.55-3)}" y="{f(y-7)}" width="6" height="14" rx="2" fill="url(#c_protG)" stroke="#2b4b6b" stroke-width=".6"/>'
                o += fl(cx + sg * r * .4, y, cx + sg * (r + 34), y, AGUA_C, 2.6)
            if k < 4:
                o += f'<circle cx="{f(cx-r*.8)}" cy="{f(y+24)}" r="5" fill="#e9f3ff" stroke="#3f67a8"/>' + f'<rect x="{f(cx-r*.8-2)}" y="{f(y+20)}" width="4" height="8" fill="#6f98c4"/>'
    return o

def fig_rinon():
    b = []
    b.append('<linearGradient id="g_med" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff4e6"/><stop offset="1" stop-color="#e9a77a"/></linearGradient>')
    b.append('<rect x="60" y="40" width="590" height="300" fill="url(#g_med)" rx="6"/>')
    for k, v in enumerate([300, 600, 900, 1200]):
        b.append(rotulo(55, 60 + k * 90, str(v), 10, 'end', '#8a4a1a', 700))
    b.append(rotulo(30, 352, 'mOsm/L del intersticio', 9, 'start', '#8a4a1a', 700))
    b.append(rotulo(640, 56, 'CORTEZA', 10, 'end', '#8a4a1a', 700) + rotulo(640, 332, 'MÉDULA (profunda)', 10, 'end', '#8a4a1a', 700))
    b.append(tit(200, 22, 'SIN ADH: sobra agua', AZ) + tit(470, 22, 'CON ADH: falta agua', '#b03a6f'))
    b.append(tubulo(200, 50, 330, 28, False))
    b.append(fl(200, 70, 200, 320, AZ, 2.4))
    for y in (130, 230):
        b.append(rotulo(260, y, '✕', 20, 'middle', '#888', 700))
    b.append(sub(300, 180, 'impermeable', '#555', 9.5, 700))
    b.append(tubulo(470, 50, 330, 28, True))
    b.append(fl(470, 70, 470, 320, '#b03a6f', 2.4))
    b.append(blob(590, 100, 34, 18, 'horm', 'ADH', 10))
    b.append(sub(590, 132, 'hipotálamo', '#555', 9, 700) + sub(590, 145, 'inserta la AQP2', '#555', 9))
    b.append(llamada(498, 102, 560, 180, ['acuaporina 2 (AQP2)', 'en la membrana'], 'start', '#2b4b6b', 9.5))
    b.append(sub(200, 368, 'orina diluida: se pierde agua', AZ, 10, 700) + sub(470, 368, 'orina 1200: se pierde poquísima agua', '#b03a6f', 10, 700))
    return SVG(660, 378, ''.join(b))

# ====================================================================== F14. coeficiente de reflexión
def fig_sigma():
    b = []
    casos = [('σ = 1', 'no pasa nada de soluto: π efectiva = π real', 22, 0, 3.4), ('σ ≈ 0,5', 'pasa parte: actúa la mitad', 14, 8, 2.4), ('σ = 0', 'pasa todo: no actúa', 11, 11, 0)]
    for j, (t, s2, nd, ni, w) in enumerate(casos):
        x0 = j * 220
        b.append(tit(x0 + 110, 16, t, '#b03a6f'))
        sv, yi, yd = tanque(x0 + 20, 70, 170, 140, d=28, ni=.8, nd=.8, si=ni, sd=nd, rosa_d=True, semilla=40 + j)
        b.append(sv)
        if w:
            b.append(fl(x0 + 60, 160, x0 + 140, 160, AGUA_C, w))
        if j > 0:
            b.append(fl(x0 + 130, 120, x0 + 70, 120, VER, 2))
        b.append(sub(x0 + 110, 250, s2, '#333', 9.5, 700))
    b.append(sub(330, 270, 'flecha azul: agua · flecha verde: soluto que atraviesa la membrana', '#555', 9.5))
    return SVG(660, 280, ''.join(b))

# ====================================================================== F15. tonicidad
def eri_hinchado(cx, cy, r):
    s = sombra(cx + 6, cy + r + 6, r * .9, r * .2)
    s += f'<radialGradient id="g_eh" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#ffb3a6"/><stop offset=".6" stop-color="#d93a2b"/><stop offset="1" stop-color="#7a1010"/></radialGradient>'
    s += f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="url(#g_eh)" stroke="#6a0d0d" stroke-width="1.2"/>'
    s += f'<ellipse cx="{f(cx-r*.35)}" cy="{f(cy-r*.45)}" rx="{f(r*.3)}" ry="{f(r*.16)}" fill="#fff" opacity=".35"/>'
    return s

def eri_arrugado(cx, cy, r):
    s = sombra(cx + 6, cy + r + 6, r * .9, r * .2)
    pts = []
    for k in range(28):
        a = math.radians(k * 360 / 28)
        rr = r * (1.0 if k % 2 == 0 else .74)
        pts.append(f'{f(cx+rr*math.cos(a))},{f(cy+rr*.7*math.sin(a))}')
    s += f'<radialGradient id="g_ea" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#e892c9"/><stop offset=".6" stop-color="#a8306f"/><stop offset="1" stop-color="#5a0d3a"/></radialGradient>'
    s += f'<polygon points="{" ".join(pts)}" fill="url(#g_ea)" stroke="#5a0d3a" stroke-width="1" stroke-linejoin="round"/>'
    for k in range(14):
        a = math.radians(k * 360 / 14 + 6)
        s += f'<circle cx="{f(cx+r*.95*math.cos(a))}" cy="{f(cy+r*.66*math.sin(a))}" r="2.6" fill="#f3b3d9" opacity=".8"/>'
    return s

def fig_tonicidad():
    b = []
    datos = [('ISOTÓNICA', 'no cambia el volumen', VER), ('HIPOTÓNICA', 'entra agua: se hincha', AZ), ('HIPERTÓNICA', 'sale agua: se arruga', '#b03a6f')]
    for j, (t, s2, col) in enumerate(datos):
        cx = 110 + j * 220
        b.append(tit(cx, 18, t, col))
        if j == 0:
            b.append(eritrocito(cx, 120, 70, 38))
        elif j == 1:
            b.append(eri_hinchado(cx, 120, 55))
            for a in range(0, 360, 60):
                r_ = math.radians(a)
                b.append(fl(cx + 98 * math.cos(r_), 120 + 70 * math.sin(r_), cx + 66 * math.cos(r_), 120 + 48 * math.sin(r_), AGUA_C, 2.6))
        else:
            b.append(eri_arrugado(cx, 120, 62))
            for a in range(0, 360, 60):
                r_ = math.radians(a)
                b.append(fl(cx + 72 * math.cos(r_), 120 + 50 * math.sin(r_), cx + 100 * math.cos(r_), 120 + 72 * math.sin(r_), AGUA_C, 2.6))
        b.append(sub(cx, 222, s2, '#333', 10, 700))
    return SVG(660, 235, ''.join(b))

# ====================================================================== F17. Gibbs-Donnan
def fig_donnan():
    b = []
    for j, (t, A, B, flecha_) in enumerate([('Al principio', [('Na', 100), ('an', 100)], [('Na', 100), ('Cl', 100)], False),
                                             ('En el equilibrio', [('Na', 133), ('an', 100), ('Cl', 33)], [('Na', 67), ('Cl', 67)], True)]):
        x0 = j * 330
        b.append(tit(x0 + 160, 16, t))
        sv, yi, yd = tanque(x0 + 30, 70, 260, 160, d=30, ni=.85, nd=.85, rosa_i=True, semilla=50 + j)
        b.append(sv)
        rnd = random.Random(60 + j)
        for lado, lista, xs in (('A', A, (x0 + 42, x0 + 150)), ('B', B, (x0 + 170, x0 + 280))):
            for tipo, n in lista:
                for _ in range(round(n / 14)):
                    b.append(ion(rnd.uniform(*xs), rnd.uniform(yi + 12, 222), 4.6, tipo))
        b.append(sub(x0 + 95, 60, 'A', '#333', 11, 700) + sub(x0 + 225, 60, 'B', '#333', 11, 700))
        for i, (tipo, n) in enumerate(A):
            nm = {'Na': 'Na⁺', 'an': 'P⁻', 'Cl': 'Cl⁻'}[tipo]
            b.append(rotulo(x0 + 40, 254 + i * 14, f'{nm} {n}', 10, 'start', '#333', 700))
        for i, (tipo, n) in enumerate(B):
            nm = {'Na': 'Na⁺', 'an': 'P⁻', 'Cl': 'Cl⁻'}[tipo]
            b.append(rotulo(x0 + 200, 254 + i * 14, f'{nm} {n}', 10, 'start', '#333', 700))
        tot_a, tot_b = sum(n for _, n in A), sum(n for _, n in B)
        b.append(rotulo(x0 + 40, 302, f'total {tot_a}', 10.5, 'start', ROJ, 700) + rotulo(x0 + 200, 302, f'total {tot_b}', 10.5, 'start', ROJ, 700))
        if flecha_:
            b.append(fl(x0 + 230, 150, x0 + 120, 150, AGUA_C, 3.4) + sub(x0 + 175, 140, 'agua', AGUA_C, 10, 700))
    b.append(sub(160, 322, 'P⁻ (proteína) no puede cruzar', '#9a4520', 10, 700) + sub(490, 322, 'el agua entra en A (más partículas)', AZ, 10, 700))
    return SVG(660, 332, ''.join(b))

# ====================================================================== F18 / F19. regulación del volumen
def celula3d(cx, cy, r, txt, col='soma2'):
    s = sombra(cx + r * .12, cy + r * .95, r * .9, r * .2)
    s += f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="url(#{col})" stroke="#a88a4a" stroke-width="1.2"/>'
    s += bicapa_arco(cx, cy, r, 0, 360, 2.4, 5, cab='cab')
    s += f'<ellipse cx="{f(cx-r*.35)}" cy="{f(cy-r*.45)}" rx="{f(r*.26)}" ry="{f(r*.13)}" fill="#fff" opacity=".45"/>'
    s += sub(cx, cy + 4, txt, '#6b4a05', 11, 700)
    return s

def transp_en(cx, cy, r, ang, col, w=34):
    a = math.radians(ang)
    x, y = cx + r * math.cos(a), cy + r * math.sin(a)
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(ang+90)}) scale(.5)">' + haz(0, 0, 44, w * 1.6, col, None) + '</g>', x, y

def grafica_vol(X0, Y0, W, Hh, hipo, etiqueta):
    b = linea(X0, Y0, X0 + W, Y0, '#333', 1.2) + linea(X0, Y0, X0, Y0 - Hh, '#333', 1.2)
    base = Y0 - Hh * .45
    col = AZ if hipo else '#b03a6f'
    b += f'<rect x="{X0+40}" y="{f(Y0-Hh-2)}" width="140" height="10" fill="{"#9fc7ee" if hipo else "#efb6d0"}"/>'
    b += rotulo(X0 + 110, Y0 - Hh + 22, 'medio hipotónico' if hipo else 'medio hipertónico', 9.5, 'middle', '#333', 700)
    k = -1 if hipo else 1
    d = (f'M{X0},{f(base)} L{X0+40},{f(base)} C{X0+46},{f(base+k*60)} {X0+60},{f(base+k*62)} {X0+70},{f(base+k*56)} '
         f'C{X0+110},{f(base+k*30)} {X0+160},{f(base+k*18)} {X0+180},{f(base+k*16)} L{X0+186},{f(base-k*16)} C{X0+200},{f(base-k*14)} {X0+215},{f(base-k*2)} {X0+W},{f(base)}')
    b += linea(X0, base, X0 + W, base, '#bbb', .8, '3,3')
    b += f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2.6"/>'
    b += llamada(X0 + 120, base + k * 26, X0 + 150, base + k * 70, etiqueta, 'start', col, 11)
    b += rotulo(X0 + W, Y0 + 14, 'tiempo', 9, 'end', '#555') + rotulo(X0 + 4, Y0 - Hh - 6, 'volumen', 9, 'start', '#555')
    return b

def regul(cx, cy, r, entra, items, agua_txt):
    """items: [(ángulo, color, [líneas], (x_texto, y_texto, anchor), iones)]"""
    b = []
    for ang, col, lab, (tx, ty, anc), iones in items:
        sv, x, y = transp_en(cx, cy, r, ang, col)
        b.append(sv)
        a = math.radians(ang)
        if entra:
            b.append(fl(x + 44 * math.cos(a), y + 44 * math.sin(a), x - 22 * math.cos(a), y - 22 * math.sin(a), '#555', 2.6))
        else:
            b.append(fl(x - 22 * math.cos(a), y - 22 * math.sin(a), x + 44 * math.cos(a), y + 44 * math.sin(a), '#555', 2.6))
        for i, t in enumerate(iones):
            px, py = x + 54 * math.cos(a) + i * 12, y + 54 * math.sin(a)
            b.append(glu(px, py) if t == 'osm' else ion(px, py, 5, t))
        for i, t in enumerate(lab):
            b.append(rotulo(tx, ty + i * 13, t, 9.5, anc, '#333', 700 if i == 0 else 400))
    return ''.join(b)

def fig_drv():
    b = [tit(140, 16, 'Volumen celular'), grafica_vol(20, 250, 250, 210, True, 'DRV'), sub(140, 272, 'se hincha y vuelve', '#555', 9.5)]
    b.append(tit(470, 16, 'La célula hinchada SACA solutos', AZ))
    cx, cy, r = 450, 150, 82
    b.append(celula3d(cx, cy, r, '↓ osmolaridad'))
    b.append(regul(cx, cy, r, False, [
        (-50, 'protK', ['cotransportador K⁺/Cl⁻'], (560, 48, 'start'), ['K', 'Cl']),
        (10, 'protCl', ['canales de K⁺ y Cl⁻', '(activados por Ca²⁺)'], (560, 150, 'start'), ['K', 'Cl']),
        (105, 'protG', ['transportadores de osmolitos orgánicos', '(sorbitol, mioinositol, taurina, glutamato)'], (450, 300, 'middle'), ['osm'])], ''))
    b.append(fl(cx - 40, cy + 20, cx - 150, cy + 20, AGUA_C, 3) + sub(cx - 120, cy + 40, 'el agua sale detrás', AGUA_C, 9.5, 700))
    return SVG(660, 325, ''.join(b))

def fig_arv():
    b = [tit(140, 16, 'Volumen celular'), grafica_vol(20, 250, 250, 210, False, 'ARV'), sub(140, 272, 'se arruga y vuelve', '#555', 9.5)]
    b.append(tit(470, 16, 'La célula arrugada METE solutos', '#b03a6f'))
    cx, cy, r = 450, 160, 76
    b.append(celula3d(cx, cy, r, '↑ osmolaridad'))
    b.append(regul(cx, cy, r, True, [
        (-60, 'protCl', ['intercambiador Na⁺/H⁺'], (520, 48, 'start'), ['Na']),
        (0, 'protK', ['cotransportador', '1Na⁺/1K⁺/2Cl⁻'], (575, 135, 'start'), ['Na', 'K', 'Cl']),
        (60, 'protK2', ['después la bomba Na⁺/K⁺', 'ATPasa cambia Na⁺ por K⁺'], (540, 262, 'start'), ['K']),
        (120, 'protG', ['cotransporte de osmolitos', '(Na⁺-taurina, Na⁺-mioinositol)'], (360, 285, 'middle'), ['osm'])], ''))
    b.append(fl(cx - 160, cy, cx - 50, cy, AGUA_C, 3) + sub(cx - 120, cy - 12, 'el agua entra detrás', AGUA_C, 9.5, 700))
    return SVG(660, 325, ''.join(b))

FIGS = [fig_dos_fuerzas, fig_tubo, fig_signos_agua, fig_mas_agua, fig_pistas, fig_ovocitos, fig_topologia, fig_tetramero, fig_poro,
        fig_restriccion, fig_rinon, fig_sigma, fig_tonicidad, fig_donnan, fig_drv, fig_arv]

if __name__ == '__main__':
    html = '<html><body style="width:720px;font-family:Carlito">' + ''.join(f'<div class="f">{g()}</div>' for g in FIGS) + '</body></html>'
    open('/tmp/claude-0/s/784312452997/scratchpad/t9f/nuevas.html', 'w').write(html)
    print('ok')
