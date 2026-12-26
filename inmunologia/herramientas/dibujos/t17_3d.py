"""Dibujos 3D (realistas, sin leyendas) del Tema 17 · Sistema inmune asociado a mucosas.
Uso: python3 t17_3d.py [nombre_funcion ...]
Estructuras reales del PDB (carpeta pdb/): 6UE7 IgA secretora (Fc α1 ×4 + cadena J + componente
secretor) · 1HYR NKG2D–MICA · 1I8L CTLA-4–B7-1 · 3V4V integrina α4β7 · 1BQS MAdCAM-1 · 3FXI TLR4-LPS."""
import os
import sys

import numpy as np
from matplotlib.patches import Polygon, Ellipse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import lienzo, guardar, nota, titulo_panel, TINTA, GRIS_OSC, AZUL, MORADO, ROJO, VERDE, NARANJA  # noqa
from realista import Escena, hex2rgb, rot_x, rot_y, rot_z, poner  # noqa
from escenas import (COL, rotulo, nombre, Lienzo, Mundo, preparar, poner_igg, linfocito, plasmatica,  # noqa
                     con_granulos, virus, bacteria, macrofago, flecha3d, apoptotica, epitelio, caliciforme,
                     paneth, celula_m, penacho, dendritica, iga_dimero, igm)

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.join(RAIZ, "inmunologia", "herramientas", "fuentes", "fig_T17")
os.makedirs(OUT, exist_ok=True)

AZ_OSC, VERDE_OSC, ROJO_OSC, MOR_OSC = "#2a4f91", "#256b3d", "#8e2f1f", "#5b3a85"
NAR_OSC, TEAL_OSC, ROSA_OSC = "#a0561a", "#1f6b62", "#a8326a"
LUZ_BG, LP_BG = "#edf4fb", "#fbefe9"


def guardar_fig(fig, nombre_png):
    guardar(fig, os.path.join(OUT, nombre_png))


def fondo_mucosa(ax, P, pts, W, H, moco=70, capas=False):
    """Pinta detrás del dibujo la luz (azul claro), la lámina propia (rosa) y el moco sobre el epitelio."""
    pts = np.asarray(pts, float)
    luz = [P(0, 0), P(W, 0)] + [P(*q) for q in pts[::-1]]
    luz = [P(W, 0), P(0, 0), P(0, pts[0, 1])] + [P(*q) for q in pts] + [P(W, pts[-1, 1])]
    ax.add_patch(Polygon(luz, closed=True, fc=LUZ_BG, ec="none", zorder=0.2))
    lp = [P(0, H), P(W, H), P(W, pts[-1, 1])] + [P(*q) for q in pts[::-1]] + [P(0, pts[0, 1])]
    ax.add_patch(Polygon(lp, closed=True, fc=LP_BG, ec="none", zorder=0.2))
    if moco:
        arriba = [P(q[0], q[1] - moco) for q in pts]
        ax.add_patch(Polygon(arriba + [P(*q) for q in pts[::-1]], closed=True, fc="#b9d3ee", ec="#8fb3dc",
                             lw=0.6, alpha=0.55, zorder=3))
        if capas:
            medio = [P(q[0], q[1] - moco * 0.45) for q in pts]
            ax.plot([m[0] for m in medio], [m[1] for m in medio], color="#7aa2d0", lw=0.7, ls="--", zorder=3.1)


def tipo_celula(cada=7, desde=3, M=None, paneth_y=None, tuft=None):
    """Devuelve la función 'especiales' para epitelio(): caliciformes cada n células, células M en un
    tramo de x, Paneth por debajo de cierta y, y una célula en penacho."""
    def f(i, apex):
        if paneth_y is not None and apex[1] > paneth_y:
            return paneth
        if M is not None and M[0] < apex[0] < M[1]:
            return celula_m if (i % 2 == 0) else None
        if tuft is not None and abs(apex[0] - tuft) < 22 and apex[1] < 420:
            return penacho
        if i >= desde and (i - desde) % cada == 0:
            return caliciforme
        return None
    return f


def comensales(e, rng, n, x0, x1, y0, y1, z=40):
    for k in range(n):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        col = COL["comensal"] if k % 3 else COL["bacteria"]
        L = rng.uniform(30, 44)
        e.celula((x, y, z + rng.uniform(-20, 20)), 11, col, aplastar=(L / 11 if k % 2 else 1, 1 if k % 2 else L / 11),
                 semilla=k, bultos=0.03)


# ================================================================== 01 la mucosa por compartimentos
def mucosa():
    W, H = 1900, 1180
    e = Escena(W, H)
    rng = np.random.default_rng(1)
    pts = [(0, 400), (215, 400), (245, 415), (262, 460), (270, 560), (276, 760), (300, 840), (345, 860),
           (390, 840), (414, 760), (420, 560), (428, 460), (445, 415), (475, 400),
           (1040, 400), (1150, 370), (1270, 335), (1370, 325), (1470, 335), (1590, 370), (1700, 400), (1900, 400)]

    def alto(apex, n):
        if abs(n[0]) > 0.35:  # pared de la cripta: más cortas arriba para no chocar con la superficie
            return 150 * np.clip((apex[1] - 400) / 260, 0.22, 0.85)
        return 160
    cel = epitelio(e, pts, alto, 44, semilla=2,
                   especiales=tipo_celula(cada=6, desde=2, M=(1260, 1470), paneth_y=760, tuft=1000))
    # IEL entre los enterocitos
    for x in (590, 820, 1010, 1720):
        linfocito(e, (x, 520, 40), 19, COL["T"], semilla=int(x), vellos=False)
    # placa de Peyer: folículo B (centro) con T alrededor y DC en la cúpula
    cx, cy = 1370, 700
    for k in range(260):
        a = rng.uniform(0, 2 * np.pi); r = np.sqrt(rng.uniform(0, 1))
        x, y = cx + np.cos(a) * r * 250, cy + np.sin(a) * r * 175
        col = COL["B"] if r < 0.72 else COL["T"]
        e.celula((x, y, rng.uniform(-60, 40)), 19, col * rng.uniform(0.94, 1.04), semilla=k, bultos=0.05)
    dendritica(e, (1370, 555, 90), 26, semilla=4, largo=70)
    # lámina propia
    puntas_mac = dendritica(e, (700, 770, 30), 38, color=COL["macro"], n=5, semilla=5, largo=90,
                            direccion=(-10, -400))
    dendritica(e, (930, 780, 40), 30, semilla=6, largo=95)
    plasmatica(e, (1010, 960, 0), 52, semilla=7)
    for k, (x, y, a) in enumerate([(1100, 880, 30), (1120, 1010, -20)]):
        iga_dimero(e, (x, y, 40), 0.3, ang=a)
    linfocito(e, (830, 960, 0), 32, COL["T"], semilla=8)
    linfocito(e, (560, 960, 0), 30, COL["B"], semilla=9)
    con_granulos(e, (650, 1080, 0), 40, COL["masto"], hex2rgb("#a8326a"), n=18, semilla=10,
                 nucleo=(10, -10, 14, hex2rgb("#8c3c64")))
    # vaso linfático con una DC que se va al ganglio
    vx = np.linspace(80, 330, 40)
    e.esferas(np.stack([vx, 1050 + 12 * np.sin(vx / 40), np.full(40, -40.0)], 1), 34, hex2rgb("#d8e8e4"),
              obj=e.nuevo_obj(), brillo=0.1)
    dendritica(e, (230, 1050, 10), 18, semilla=11, largo=45)
    # luz: bacterias comensales y IgA secretora en el moco
    comensales(e, rng, 26, 40, 1880, 40, 240)
    for x in (560, 900, 1700):
        iga_dimero(e, (x, 360, 70), 0.22, ang=90, sc=True)
    img = e.render()

    fig, ax = lienzo(100, 64)
    ext = poner(ax, img, 50, 32, 100)
    P = Lienzo(ext, W, H)
    fondo_mucosa(ax, P, pts, W, H, moco=78)
    rotulo(ax, "LUZ INTESTINAL", P(120, 70), color=AZ_OSC, fs=7.5)
    rotulo(ax, "LÁMINA PROPIA", P(1700, 1120), color="#9b4a3a", fs=7.5)
    rotulo(ax, "bacterias comensales\n(microbiota)", P(760, 70), P(800, 160), color="#4d7a24")
    rotulo(ax, "capa de moco (MUC2)", P(880, 250), P(860, 365), color=AZ_OSC)
    rotulo(ax, "IgA secretora\nen el moco", P(1790, 250), P(1700, 355), color=TEAL_OSC)
    rotulo(ax, "enterocito\n(microvellosidades,\nuniones estrechas)", P(640, 250), P(655, 450), color="#9b4a3a")
    esp = tipo_celula(cada=6, desde=2, M=(1260, 1470), paneth_y=760, tuft=1000)
    g = [c for i, c in enumerate(cel) if 480 < c[0][0] < 1080 and esp(i, c[0]) is caliciforme][0]
    rotulo(ax, "célula caliciforme\n(fabrica el moco)", P(380, 240), P(*(g[0] + [0, 50])), color=AZ_OSC)
    rotulo(ax, "célula de Paneth\n(defensinas)", P(560, 880), P(350, 845), color=ROJO_OSC)
    rotulo(ax, "cripta", P(120, 760), P(330, 700), color=GRIS_OSC)
    rotulo(ax, "célula M", P(1360, 150), P(1340, 300), color=NAR_OSC)
    rotulo(ax, "IEL (linfocito\nintraepitelial)", P(1080, 640), P(1010, 560), color=VERDE_OSC)
    rotulo(ax, "célula en penacho\n(tuft)", P(1120, 190), P(1000, 430), color=ROSA_OSC)
    rotulo(ax, "PLACA DE PEYER\nfolículo de linfocitos B", P(1720, 650), P(1530, 700), color=AZ_OSC, fs=6.8)
    rotulo(ax, "DC de la cúpula", P(1640, 520), P(1400, 555), color=NAR_OSC)
    rotulo(ax, "macrófago CX3CR1⁺:\nasoma una prolongación\na la luz", P(560, 690), P(690, 760), color=NAR_OSC)
    rotulo(ax, "DC CD103⁺\n(migratoria)", P(930, 680), P(930, 760), color=NAR_OSC)
    rotulo(ax, "célula plasmática\nque secreta IgA", P(1060, 1120), P(1010, 990), color=MOR_OSC)
    rotulo(ax, "T", P(830, 960), color=VERDE_OSC, fs=6.5)
    rotulo(ax, "B", P(560, 960), color=AZ_OSC, fs=6.5)
    rotulo(ax, "mastocito", P(760, 1110), P(670, 1085), color=ROSA_OSC)
    rotulo(ax, "vaso linfático →\nganglio mesentérico", P(200, 1150), P(230, 1075), color=TEAL_OSC)
    guardar_fig(fig, "01_mucosa.png")


def chispas(ax, xy, color="#e74c3c", n=7, r=1.6):
    """Estallido (señal de alarma) dibujado encima."""
    import numpy as _np
    for k in range(n):
        a = 2 * _np.pi * k / n
        ax.plot([xy[0] + _np.cos(a) * r * 0.45, xy[0] + _np.cos(a) * r], [xy[1] + _np.sin(a) * r * 0.45, xy[1] + _np.sin(a) * r],
                color=color, lw=1.6, zorder=35, solid_capstyle="round")


def tlr_mini():
    xyz, cad, _ = preparar("3FXI", ["A", "C"], solo_ca=True, abajo=lambda d, mm: (d["cadena"][mm] == "A") & (d["residuo"][mm] > 560))
    return xyz


def gotas(e, rng, centro, n, radio, color, r=5, z=60):
    for _ in range(n):
        q = np.r_[np.asarray(centro, float)[:2] + rng.normal(0, radio, 2), z]
        e.esferas(np.array([q]), r, color, brillo=0.45)


# ================================================================== 02 barrera y localización del PAMP
def barrera():
    W, H = 1900, 980
    e = Escena(W, H)
    rng = np.random.default_rng(2)
    yA = 420
    pts1 = [(0, yA), (900, yA)]
    pts2 = [(1000, yA), (1900, yA)]
    epitelio(e, pts1, 190, 50, semilla=1, especiales=tipo_celula(cada=6, desde=2))
    # derecha: epitelio con una célula dañada por donde entra la bacteria
    esp2 = tipo_celula(cada=6, desde=4)
    epitelio(e, pts2, 190, 50, semilla=3, especiales=lambda i, a: (lambda *x: None) if 7 <= i <= 8 else esp2(i, a))
    apoptotica(e, (1395, yA + 120, 30), 40, semilla=5)
    # defensinas (puntitos rojos) en el moco interno y IgA en el externo
    for x0, x1 in ((20, 880), (1020, 1880)):
        for _ in range(55):
            e.esferas(np.array([[rng.uniform(x0, x1), yA - rng.uniform(8, 60), 70]]), 4.2, COL["gran_paneth"], brillo=0.4)
    for x, y, a in [(150, 260, 20), (430, 250, -30), (700, 270, 60), (1130, 255, 10), (1700, 265, -40)]:
        iga_dimero(e, (x, y, 80), 0.22, ang=a, sc=True)
    comensales(e, rng, 14, 30, 880, 70, 240)
    comensales(e, rng, 10, 1030, 1880, 70, 220)
    # bacterias que han cruzado (derecha)
    for k, (x, y) in enumerate([(1400, 690), (1460, 740), (1350, 760)]):
        e.celula((x, y, 60), 11, COL["bacteria"], aplastar=(3.2, 1) if k % 2 else (1, 3.2), semilla=40 + k)
    # TLR basolaterales (estructura real del TLR4) en la base de varias células
    t = tlr_mini()
    for x in (180, 330, 560, 760, 1180, 1330, 1480, 1700):
        q = t @ rot_z(180).T * 0.33
        q[:, 1] *= -1
        q += np.array([x, yA + 190 + 18, 60]) - [0, q[:, 1].min(), 0]
        e.esferas(q, 1.9 * 0.33 * 2.2, np.tile(hex2rgb("#9b59b6"), (len(q), 1)), obj=e.nuevo_obj(), brillo=0.3)
    # macrófago tranquilo (izq.) y DC que se activa (dcha.)
    macrofago(e, (480, 800, 0), 70, semilla=6, pliegues=7)
    dendritica(e, (1560, 820, 20), 40, semilla=7, largo=120)
    con_granulos(e, (1250, 860, 0), 46, hex2rgb("#d8d0e8"), hex2rgb("#9b7fc4"), n=16, semilla=8,
                 nucleo=(8, -8, 18, hex2rgb("#7a63a8")))
    linfocito(e, (1780, 860, 0), 46, COL["th17"], semilla=9)
    img = e.render()

    fig, ax = lienzo(100, 60)
    ext = poner(ax, img, 50, 29, 100)
    P = Lienzo(ext, W, H)
    fondo_mucosa(ax, P, [(0, yA), (W, yA)], W, H, moco=150, capas=True)
    ax.plot(*zip(P(950, 0), P(950, H)), color="#9aa3b2", lw=0.9, ls=":", zorder=4)
    titulo_panel(ax, *P(450, -20), "PRESENCIA: las bacterias se quedan en la luz", VERDE_OSC, fs=7.5)
    titulo_panel(ax, *P(1450, -20), "INVASIÓN: la bacteria cruza el epitelio", ROJO_OSC, fs=7.5)
    rotulo(ax, "moco externo (laxo):\naquí viven bacterias", P(560, 120), P(560, 300), color=AZ_OSC)
    rotulo(ax, "moco interno (denso):\ncasi estéril", P(250, 330), P(230, 395), color=AZ_OSC, fs=5.8)
    rotulo(ax, "defensinas", P(800, 330), P(780, 385), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "IgA secretora:\natrapa bacterias", P(700, 170), P(700, 260), color=TEAL_OSC, fs=5.8)
    rotulo(ax, "TLR en la cara BASOLATERAL:\nno ven la luz", P(250, 720), P(330, 625), color="#7d3c98")
    rotulo(ax, "macrófago de la mucosa:\nIL-10 ↑, TLR4 ↓ →\nfagocita sin inflamar", P(700, 860), P(530, 800), color=NAR_OSC)
    rotulo(ax, "célula dañada", P(1240, 560), P(1380, 520), color=GRIS_OSC, fs=5.8)
    rotulo(ax, "bacteria en la lámina\npropia: PAMP basolateral", P(1080, 680), P(1350, 740), color=ROJO_OSC)
    chispas(ax, P(1480, 640))
    rotulo(ax, "DC activada → ganglio", P(1640, 690), P(1580, 800), color=NAR_OSC, fs=5.8)
    rotulo(ax, "neutrófilo", P(1250, 950), P(1250, 900), color="#6b4fa0", fs=5.8)
    rotulo(ax, "Th17: IL-17 / IL-22\n→ neutrófilos y barrera", P(1770, 950), P(1780, 900), color=AZ_OSC, fs=5.8)
    guardar_fig(fig, "02_barrera.png")


# ================================================================== 03 captar el antígeno
def captar():
    W, H = 1900, 1060
    e = Escena(W, H)
    rng = np.random.default_rng(3)
    pts = [(0, 330), (980, 330), (1100, 300), (1220, 268), (1320, 260), (1420, 268), (1540, 300), (1660, 330), (1900, 330)]
    epitelio(e, pts, 170, 48, semilla=4, especiales=tipo_celula(cada=6, desde=2, M=(1180, 1440)))
    cx, cy = 1310, 650
    for k in range(200):
        a = rng.uniform(0, 2 * np.pi); r = np.sqrt(rng.uniform(0, 1))
        x, y = cx + np.cos(a) * r * 260, cy + 40 + np.sin(a) * r * 190
        col = COL["B"] if r < 0.7 else COL["T"]
        e.celula((x, y, rng.uniform(-60, 0)), 19, col * rng.uniform(0.94, 1.04), semilla=k, bultos=0.05)
    dendritica(e, (1300, 470, 100), 30, semilla=5, largo=80)
    # bacteria atravesando la célula M (vesículas)
    for k, (x, y) in enumerate([(1305, 190), (1310, 260), (1305, 330), (1300, 400)]):
        e.celula((x, y, 120), 16 if k else 11, hex2rgb("#f3eee2") if k else COL["bacteria"], aplastar=(1, 2.6) if k == 0 else (1, 1),
                 semilla=k, bultos=0.02)
        if k:
            e.esferas(np.array([[x, y, 136]]), 6, COL["bacteria"], brillo=0.3)
    # macrófago CX3CR1 con prolongación a la luz
    dendritica(e, (420, 640, 40), 42, color=COL["macro"], n=5, semilla=6, largo=90, direccion=(0, -380))
    e.celula((420, 220, 80), 11, COL["bacteria"], aplastar=(3, 1), semilla=7)
    dendritica(e, (640, 700, 50), 34, semilla=8, largo=100)
    # vaso linfático y ganglio mesentérico
    xs = np.linspace(560, 160, 50)
    e.esferas(np.stack([xs, 860 + (560 - xs) * 0.12, np.full(50, -40.0)], 1), 30, hex2rgb("#d8e8e4"), obj=e.nuevo_obj(), brillo=0.1)
    dendritica(e, (360, 885, 10), 20, semilla=9, largo=50)
    comensales(e, rng, 16, 40, 1880, 40, 180)
    img = e.render()

    fig, ax = lienzo(100, 56)
    ext = poner(ax, img, 50, 28, 100)
    P = Lienzo(ext, W, H)
    fondo_mucosa(ax, P, pts, W, H, moco=60)
    rotulo(ax, "célula M: lleva el microbio\nentero de la luz a la cúpula\n(transcitosis)", P(1700, 140), P(1310, 240), color=NAR_OSC)
    rotulo(ax, "DC de la cúpula: presenta\nal T y ayuda al B (→ IgA)", P(1700, 470), P(1320, 470), color=NAR_OSC)
    rotulo(ax, "PLACA DE PEYER\n(folículo B y zona T)", P(1700, 760), P(1500, 700), color=AZ_OSC)
    rotulo(ax, "macrófago CX3CR1⁺ (residente):\nmete una prolongación entre\nlos enterocitos y coge antígeno", P(250, 480), P(420, 450), color=NAR_OSC)
    rotulo(ax, "le pasa el antígeno a la DC CD103⁺", P(800, 560), P(640, 680), color=NAR_OSC)
    rotulo(ax, "la DC CD103⁺ viaja por la linfa (CCR7)\nal GANGLIO MESENTÉRICO", P(380, 1000), P(360, 885), color=TEAL_OSC)
    flecha3d(ax, P(500, 650), P(600, 690), NARANJA, lw=1.6)
    flecha3d(ax, P(600, 780), P(420, 870), TEAL_OSC, lw=1.8)
    guardar_fig(fig, "03_captar.png")


# ================================================================== 04 tres programas adaptativos
def programas():
    W, H = 1900, 1020
    e = Escena(W, H)
    rng = np.random.default_rng(4)
    dendritica(e, (230, 500, 0), 70, semilla=1, largo=170)
    linfocito(e, (400, 500, 20), 66, hex2rgb("#cfe8d2"), semilla=2)
    comensales(e, rng, 6, 60, 380, 70, 200)
    gotas(e, rng, (330, 260), 14, 40, hex2rgb("#e6a23c"), r=6)
    filas = [(170, COL["treg"], "treg"), (420, COL["th17"], "th17"), (680, COL["T"], "tfh"), (900, hex2rgb("#bfbfbf"), "th12")]
    for y, col, _ in filas[:3]:
        linfocito(e, (1000, y, 0), 60, col, semilla=int(y))
    linfocito(e, (960, 900, 0), 40, hex2rgb("#f0b07a"), semilla=31)
    linfocito(e, (1060, 900, 0), 40, hex2rgb("#e8d57a"), semilla=32)
    # efectos
    gotas(e, rng, (1350, 170), 24, 45, hex2rgb("#e47c8a"), r=6)
    con_granulos(e, (1350, 400, 0), 52, hex2rgb("#d8d0e8"), hex2rgb("#9b7fc4"), n=16, semilla=5, nucleo=(8, -8, 20, hex2rgb("#7a63a8")))
    gotas(e, rng, (1500, 430), 16, 35, hex2rgb("#3d7cc9"), r=5)
    linfocito(e, (1210, 680, 0), 48, COL["B"], semilla=6)
    plasmatica(e, (1420, 680, 0), 62, semilla=7)
    for k, (x, y, a) in enumerate([(1600, 620, 20), (1640, 740, -30), (1760, 670, 70)]):
        iga_dimero(e, (x, y, 40), 0.33, ang=a)
    img = e.render()

    fig, ax = lienzo(100, 56)
    ax.add_patch(Ellipse((15, 28), 28, 34, fc="#eef3ea", ec="#9cbf8f", lw=1, ls="--", zorder=0.3))
    ext = poner(ax, img, 50, 28, 100)
    P = Lienzo(ext, W, H)
    nombre(ax, "PLACA DE PEYER /\nGANGLIO MESENTÉRICO", P(300, 860), color=VERDE_OSC, fs=6.5)
    rotulo(ax, "DC CD103⁺", P(200, 380), P(220, 470), color=NAR_OSC)
    rotulo(ax, "T CD4 virgen", P(420, 640), P(410, 560), color=VERDE_OSC)
    rotulo(ax, "microbiota: ácidos grasos de\ncadena corta → favorecen Treg", P(220, 60), P(320, 250), color="#4d7a24", fs=5.8)
    reglas = [(170, "TGF-β + ácido retinoico (+ IL-2)", ROSA_OSC, "Treg (FOXP3⁺)"),
              (420, "TGF-β + IL-6 (+ IL-1β, IL-23)", AZ_OSC, "Th17"),
              (680, "CD40L + TGF-β + ácido retinoico + IL-21", VERDE_OSC, "Tfh → B → IgA")]
    for y, txt, col, nom in reglas:
        flecha3d(ax, P(480, 500), P(930, y), col, lw=2.0, curva=0.0)
        nombre(ax, txt, P(700, (500 + y) / 2 - 28), color=col, fs=5.8)
        nombre(ax, nom, P(1000, y + 85), color=col, fs=6.6)
    flecha3d(ax, P(480, 520), P(920, 880), GRIS_OSC, lw=1.2)
    nombre(ax, "Th1 (IL-12 → IFN-γ) y Th2 (IL-4 → IL-4/5/13)", P(1010, 975), color=GRIS_OSC, fs=5.6, bold=False)
    rotulo(ax, "IL-10 y TGF-β:\nTOLERANCIA (frena la\ninflamación)", P(1640, 150), P(1400, 170), color=ROSA_OSC)
    rotulo(ax, "IL-17 / IL-22: atraen neutrófilos\ny hacen que el epitelio fabrique\ndefensinas y moco: DEFENSA", P(1700, 400), P(1520, 430), color=AZ_OSC)
    rotulo(ax, "plasmática IgA⁺ → IgA a la luz:\nEXCLUSIÓN (neutraliza sin inflamar)", P(1500, 860), P(1420, 740), color=MOR_OSC)
    rotulo(ax, "neutrófilo", P(1350, 500), P(1350, 450), color="#6b4fa0", fs=5.6)
    guardar_fig(fig, "04_programas.png")


# ================================================================== 05 el código postal (homing)
def homing():
    W, H = 1900, 1000
    e = Escena(W, H)
    rng = np.random.default_rng(5)
    dendritica(e, (190, 300, 0), 62, semilla=1, largo=150)
    linfocito(e, (360, 300, 20), 58, hex2rgb("#cfe8d2"), semilla=2)
    gotas(e, rng, (270, 210), 12, 30, hex2rgb("#e6a23c"), r=6, z=80)

    def t_marcado(c, R, semilla):
        linfocito(e, c, R, COL["T"], semilla=semilla, vellos=False)
        v = rng.normal(size=(60, 3)); v /= np.linalg.norm(v, axis=1)[:, None]; v = v[v[:, 2] > -0.1]
        for k, u in enumerate(v):
            col = hex2rgb("#8e44ad") if k % 2 else hex2rgb("#e67e22")
            base = np.asarray(c, float) + u * R
            e.esferas(np.array([base + u * R * 0.12, base + u * R * 0.24]), R * 0.07, col, brillo=0.3)
    t_marcado((620, 300, 0), 60, 3)
    # vaso sanguíneo: pared endotelial abajo, T rodando y saliendo
    for x in np.arange(760, 1900, 70):
        e.celula((x, 640, -20), 40, COL["endotelio"], aplastar=(0.95, 0.35), semilla=int(x), bultos=0.04)
    for k, x in enumerate((860, 1040, 1220)):
        t_marcado((x, 560 + 20 * k, 30), 46, 10 + k)
    t_marcado((1420, 690, 10), 40, 20)
    # lámina propia y epitelio intestinal
    epitelio(e, [(1900, 985), (1400, 985)], 105, 40, semilla=6, vellos=False)
    plasmatica(e, (1560, 790, 0), 46, semilla=7)
    linfocito(e, (1730, 800, 0), 40, COL["T"], semilla=8)
    linfocito(e, (1680, 930, 50), 17, COL["T"], semilla=9, vellos=False)
    img = e.render()
    # recuadro molecular: α4β7 (T) ↔ MAdCAM-1 (endotelio)
    W2, H2 = 900, 760
    m = Mundo(W2, H2, 1.55, (W2 * 0.5, H2 * 0.86), incl=10)
    a47, ca47, _ = preparar("3V4V", ["A", "B"], solo_ca=False)
    mad, cmad, _ = preparar("1BQS", ["A"], solo_ca=False)
    mad[:, 1] -= mad[:, 1].min() - 60
    yT = mad[:, 1].max() + (a47[:, 1].max() - a47[:, 1].min()) + 70
    m.membrana(-240, 240, -55, 55, y=0, semilla=1, cabeza=hex2rgb("#f2c1bb"), cola=hex2rgb("#fbe6e3"))
    m.membrana(-240, 240, -55, 55, y=yT, semilla=2, cabeza=hex2rgb("#cfe5c4"), cola=hex2rgb("#eef6ea"))
    m.molecula(mad, cmad, {"A": hex2rgb("#c0392b")}, (0, 0, 0))
    m.cadena_bolas((0, 20, 0), (0, 58, 0), 3.2, hex2rgb("#c0392b"))
    a47[:, 1] -= a47[:, 1].min() - (mad[:, 1].max() - 4)
    m.molecula(a47, ca47, {"A": hex2rgb("#8e44ad"), "B": hex2rgb("#c39bd3")}, (0, 0, 0), R=rot_y(20))
    for dx in (-25, 25):
        m.cadena_bolas((dx, a47[:, 1].max() - 10, 0), (dx, yT - 22, 0), 3.0, hex2rgb("#8e44ad"))
    img2 = m.render()

    fig, ax = lienzo(100, 60)
    ax.add_patch(Ellipse((14, 42), 34, 22, fc="#eef3ea", ec="#9cbf8f", lw=1, ls="--", zorder=0.3))
    ext = poner(ax, img, 50, 30, 100)
    P = Lienzo(ext, W, H)
    ax.add_patch(Polygon([P(740, 470), P(1900, 470), P(1900, 610), P(740, 610)], closed=True, fc="#fbe3e1", ec="none", zorder=0.25))
    ax.add_patch(Polygon([P(1380, 700), P(1900, 700), P(1900, 880), P(1380, 880)], closed=True, fc=LP_BG, ec="none", zorder=0.25))
    ax.add_patch(Polygon([P(1380, 990), P(1900, 990), P(1900, 1000), P(1380, 1000)], closed=True, fc=LUZ_BG, ec="none", zorder=0.25))
    nombre(ax, "1 · IMPRINTING (placa de Peyer / ganglio mesentérico)", P(330, 100), color=VERDE_OSC, fs=6.6)
    rotulo(ax, "DC intestinal: vitamina A\n→ ÁCIDO RETINOICO", P(150, 450), P(190, 360), color=NAR_OSC, fs=5.9)
    rotulo(ax, "T activado", P(370, 440), P(370, 360), color=VERDE_OSC, fs=5.9)
    flecha3d(ax, P(440, 300), P(540, 300), VERDE_OSC, lw=1.8)
    rotulo(ax, "ahora lleva α4β7 (morado)\ny CCR9 (naranja):\nsu “código postal”", P(640, 450), P(640, 360), color=MOR_OSC, fs=5.9)
    nombre(ax, "2 · HOMING: sale de la sangre en el intestino", P(1300, 430), color=ROJO_OSC, fs=6.6)
    rotulo(ax, "vaso sanguíneo\nde la mucosa", P(800, 700), P(850, 650), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "α4β7 ↔ MAdCAM-1: adhesión firme\nCCR9 ↔ CCL25: le dice “sal aquí”\n(intestino delgado)", P(1100, 760), P(1100, 640), color=ROJO_OSC, fs=5.9)
    flecha3d(ax, P(700, 360), P(830, 540), GRIS_OSC, lw=1.4)
    flecha3d(ax, P(1260, 610), P(1400, 680), GRIS_OSC, lw=1.4)
    nombre(ax, "3 · DESTINO", P(1650, 720), color="#9b4a3a", fs=6.6)
    rotulo(ax, "lámina propia: CD4 efectores\ny plasmáticas IgA", P(1220, 860), P(1520, 800), color=MOR_OSC, fs=5.6)
    rotulo(ax, "IEL en el epitelio\n(CD103 ↔ E-cadherina)", P(1220, 960), P(1670, 930), color=VERDE_OSC, fs=5.6)
    ext2 = poner(ax, img2, 84, 46, 26)
    S = Lienzo(ext2, W2, H2)

    def A(pw):
        q = m.a_px(np.asarray(pw, float))[0]
        return S(q[0], q[1])
    rotulo(ax, "integrina α4β7\n(del linfocito T)", A((-230, yT - 60, 0)), A((-20, yT - 70, 0)), color=MOR_OSC, fs=5.8)
    rotulo(ax, "MAdCAM-1\n(del endotelio)", A((-230, 60, 0)), A((0, 60, 0)), color=ROJO_OSC, fs=5.8)
    guardar_fig(fig, "05_homing.png")


# ================================================================== 06 IEL
def iel():
    W, H = 1900, 980
    e = Escena(W, H)
    rng = np.random.default_rng(6)
    for x0, infect in ((60, True), (1010, False)):
        pts = [(x0, 260), (x0 + 820, 260)]

        def esp(i, apex, infect=infect):
            if i == 4:
                def cel(esc, apex, n, alto, ancho, z):
                    from escenas import _columna
                    _columna(esc, apex, n, alto, ancho, COL["infectada"] if infect else hex2rgb("#f5c58a"), esc.nuevo_obj(), z=z)
                return cel
            return None
        epitelio(e, pts, 330, 92, semilla=x0, especiales=esp)
        cx = x0 + 4 * 92 + 46
        if infect:
            for k in range(5):
                virus(e, (cx + rng.uniform(-25, 25), 330 + 50 * k, 70), 11, semilla=k, espiculas=16)
            for y in (420, 500, 560):  # MHC-I con péptido en la membrana lateral
                e.esferas(np.array([[cx + 48, y, 60], [cx + 58, y, 60]]), 6, COL["mhc"], brillo=0.3)
            con_granulos(e, (cx + 115, 520, 40), 44, COL["T"], hex2rgb("#c0392b"), n=14, semilla=7,
                         nucleo=(-6, 8, 16, hex2rgb("#2e7d4f")), corte="arriba-izquierda")
            for k in range(7):
                e.esferas(np.array([[cx + 75 - 6 * k, 500 + rng.normal(0, 12), 70]]), 5, hex2rgb("#c0392b"), brillo=0.4)
        else:
            for k in range(8):  # MIC-A/B en la superficie
                y = 300 + 38 * k
                e.esferas(np.array([[cx + 46, y, 70], [cx + 56, y, 70], [cx + 64, y + 4, 70]]), 5.5, hex2rgb("#e6b800"), brillo=0.35)
            for k in range(9):  # gliadina en la luz
                b = np.array([x0 + rng.uniform(100, 700), rng.uniform(80, 200), 60])
                e.esferas(np.array([b + [6 * j, 4 * np.sin(j), 0] for j in range(6)]), 5, hex2rgb("#8e44ad"), brillo=0.3)
            con_granulos(e, (cx + 115, 520, 40), 44, hex2rgb("#a7dcc0"), hex2rgb("#c0392b"), n=14, semilla=8,
                         nucleo=(-6, 8, 16, hex2rgb("#2e7d4f")), corte="arriba-izquierda")
            gotas(e, rng, (cx + 140, 650), 14, 30, hex2rgb("#3d7cc9"), r=5)
    img = e.render()
    # recuadro: NKG2D (IEL) ↔ MIC-A (célula estresada), estructura real 1HYR
    W2, H2 = 760, 620
    m = Mundo(W2, H2, 1.45, (W2 * 0.5, H2 * 0.85), incl=10)
    mic, cmic, _ = preparar("1HYR", ["A", "B", "C"], solo_ca=False, abajo=lambda d, mm: d["cadena"][mm] == "C")
    mic[:, 1] -= mic[:, 1].min() - 40
    yT = mic[:, 1].max() + 50
    m.membrana(-200, 200, -50, 50, y=0, semilla=3, cabeza=hex2rgb("#f5c58a"), cola=hex2rgb("#fbe9cf"))
    m.membrana(-200, 200, -50, 50, y=yT, semilla=4, cabeza=hex2rgb("#a7dcc0"), cola=hex2rgb("#e6f5ec"))
    m.molecula(mic, cmic, {"C": hex2rgb("#e6b800"), "A": hex2rgb("#1f8a70"), "B": hex2rgb("#5cc5a5")}, (0, 0, 0))
    img2 = m.render()

    fig, ax = lienzo(100, 56)
    ext = poner(ax, img, 50, 26, 100)
    P = Lienzo(ext, W, H)
    fondo_mucosa(ax, P, [(0, 260), (W, 260)], W, H, moco=0)
    ax.plot(*zip(P(950, 0), P(950, H)), color="#9aa3b2", lw=0.9, ls=":", zorder=4)
    titulo_panel(ax, *P(470, -40), "1 · INFECCIÓN: IEL convencional (TCRαβ + CD8αβ)", ROJO_OSC, fs=7.2)
    titulo_panel(ax, *P(1420, -40), "2 · ESTRÉS: IEL de tipo innato (CD8αα, a menudo TCRγδ)", VERDE_OSC, fs=7.2)
    rotulo(ax, "célula infectada\npor un virus", P(150, 160), P(430, 330), color=ROJO_OSC)
    rotulo(ax, "péptido vírico en MHC-I", P(130, 700), P(470, 500), color="#9a7d12", fs=5.8)
    rotulo(ax, "IEL: su TCR + CD8αβ\nreconocen el péptido", P(720, 760), P(590, 560), color=VERDE_OSC)
    rotulo(ax, "perforina y granzimas\n(± Fas) → apoptosis", P(760, 170), P(520, 500), color="#c0392b", fs=5.8)
    rotulo(ax, "gliadina (gluten)\nu otro daño", P(1150, 110), P(1300, 150), color=MOR_OSC, fs=5.8)
    rotulo(ax, "célula estresada:\nexpone MIC-A/B", P(1150, 760), P(1430, 500), color="#9a7d12")
    rotulo(ax, "IEL: NKG2D ve MIC-A/B\n(sin necesitar el TCR)", P(1720, 170), P(1530, 470), color=VERDE_OSC)
    rotulo(ax, "IL-15 lo potencia", P(1800, 700), P(1610, 660), color=AZ_OSC, fs=5.8)
    ext2 = poner(ax, img2, 64, 7, 20)
    S = Lienzo(ext2, W2, H2)

    def A(pw):
        q = m.a_px(np.asarray(pw, float))[0]
        return S(q[0], q[1])
    rotulo(ax, "NKG2D (estructura real)", A((-260, yT - 30, 0)), A((-20, yT - 40, 0)), color=VERDE_OSC, fs=5.6)
    rotulo(ax, "MIC-A", A((-240, 40, 0)), A((-20, 50, 0)), color="#9a7d12", fs=5.6)
    guardar_fig(fig, "06_iel.png")


# ================================================================== 07 IgA y pIgR
def iga_pigr():
    W, H = 1900, 1150
    e = Escena(W, H)
    rng = np.random.default_rng(7)
    yA, alto = 330, 560
    def esp(i, apex):
        if i == 3:
            def cel(esc, apex, n, al, ancho, z):
                from escenas import _columna
                _columna(esc, apex, n, al, ancho, hex2rgb("#fbe7d8"), esc.nuevo_obj(), z=z - 40)
            return cel
        return caliciforme if i == 6 else None
    cel = epitelio(e, [(0, yA), (1250, yA)], alto, 150, semilla=1, especiales=esp)
    cx = cel[3][0][0]
    e.celula((cx - 20, yA + 420, 60), 38, hex2rgb("#c9a27e"), semilla=3, bultos=0.05)  # núcleo
    # pIgR en la cara basal, vesículas subiendo y salida apical
    for k, x in enumerate(np.linspace(cx - 60, cx + 60, 4)):
        e.esferas(np.array([[x, yA + alto + 8 * j - 10, 70] for j in range(4)]), 6, COL["sc"], brillo=0.3)
    iga_dimero(e, (cx + 10, yA + alto + 60, 90), 0.3, ang=90)
    for y in (yA + 420, yA + 270, yA + 130):
        e.celula((cx + 25, y, 70), 44, hex2rgb("#f6f0e6"), semilla=int(y), bultos=0.02)
        iga_dimero(e, (cx + 25, y, 112), 0.24, ang=90, sc=True)
    iga_dimero(e, (cx + 10, yA - 70, 90), 0.3, ang=90, sc=True)
    plasmatica(e, (260, 1020, 0), 80, semilla=4)
    for k, (x, y, a) in enumerate([(420, 960, 30), (520, 1060, -10), (640, 990, 60)]):
        iga_dimero(e, (x, y, 40), 0.3, ang=a)
    # en la luz: SIgA sobre bacterias, toxina y moco
    for k, (x, y) in enumerate([(820, 120), (1000, 170)]):
        e.celula((x, y, 50), 14, COL["comensal"], aplastar=(3, 1), semilla=k)
        iga_dimero(e, (x + 10, y - 50, 80), 0.24, ang=0, sc=True)
    for k in range(5):
        e.esferas(np.array([[180 + 18 * k, 150 + 6 * np.sin(k), 60]]), 7, hex2rgb("#c0392b"), brillo=0.4)
    iga_dimero(e, (230, 230, 80), 0.24, ang=70, sc=True)
    img = e.render()
    # recuadro: núcleo real de la IgA secretora (6UE7)
    W2, H2 = 700, 620
    s7 = Escena(W2, H2)
    d = preparar("6UE7", ["A", "B", "C", "D", "F", "G"], solo_ca=False)
    xyz, cad, _ = d
    q = xyz @ rot_x(-20).T * 2.4
    q[:, 1] *= -1
    q += [W2 / 2, H2 / 2, 0]
    col = {"A": COL["iga"], "B": COL["iga"] * 0.85, "F": hex2rgb("#3aa597"), "G": hex2rgb("#2a7d73"), "C": COL["sc"], "D": COL["jota"]}
    s7.esferas(q, 1.9 * 2.4, np.array([col[c] for c in cad]), obj=s7.nuevo_obj(), brillo=0.3)
    img2 = s7.render()

    fig, ax = lienzo(100, 41)
    ext = poner(ax, img, 32, 20.5, 64)
    P = Lienzo(ext, W, H)
    fondo_mucosa(ax, P, [(0, yA), (1250, yA)], 1250, H, moco=110)
    rotulo(ax, "célula plasmática de la\nlámina propia: IgA dimérica", P(330, 800), P(260, 990), color=MOR_OSC)
    rotulo(ax, "1 · IgA dimérica + cadena J\nse une al pIgR (cara basal)", P(820, 1080), P(cx + 10, yA + alto + 40), color=TEAL_OSC)
    rotulo(ax, "2 · TRANSCITOSIS: sube en\nvesículas sin ir al lisosoma", P(820, 640), P(cx + 60, yA + 270), color=TEAL_OSC)
    rotulo(ax, "3 · se corta el pIgR: el trozo\nque se queda pegado es el\nCOMPONENTE SECRETOR → IgA secretora", P(1000, 280), P(cx + 40, yA - 60), color=VERDE_OSC)
    rotulo(ax, "IgA secretora sobre bacterias:\nimpide que se peguen", P(1040, 40), P(990, 120), color=TEAL_OSC, fs=5.8)
    rotulo(ax, "neutraliza toxinas", P(140, 60), P(220, 150), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "moco: la retiene", P(560, 250), P(560, 300), color=AZ_OSC, fs=5.8)
    ext2 = poner(ax, img2, 83, 25, 30)
    S = Lienzo(ext2, W2, H2)
    titulo_panel(ax, 83, 39.5, "IgA secretora real (núcleo)", TEAL_OSC, fs=7)
    cen = {}
    for k, v in (("sc", ["C"]), ("j", ["D"]), ("fc", ["A", "B", "F", "G"])):
        qq = q[np.isin(cad, v)]
        med = np.median(qq[:, :2], axis=0)
        cerca = qq[np.linalg.norm(qq[:, :2] - med, axis=1) < 18]
        cen[k] = cerca[np.argmax(cerca[:, 2])] if len(cerca) else qq[np.argmin(np.linalg.norm(qq[:, :2] - med, axis=1))]
    rotulo(ax, "componente secretor\n(trozo del pIgR)", S(130, 520), S(*cen["sc"][:2]), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "cadena J", S(420, 60), S(*cen["j"][:2]), color="#9a7d12", fs=5.8)
    rotulo(ax, "4 Fc de IgA\n(2 unidades)", S(600, 580), S(*cen["fc"][:2]), color=TEAL_OSC, fs=5.8)
    nota(ax, 68.5, 8.5, None, "IgM pentamérica + cadena J → también usa el pIgR.\nIgG → NO usa el pIgR (usa el FcRn).\nLa IL-17 y la inflamación aumentan el pIgR.", fs=5.8)
    guardar_fig(fig, "07_iga_pigr.png")


# ================================================================== 08 cambio de isotipo a IgA
def cambio_iga():
    W, H = 1900, 760
    e = Escena(W, H)
    rng = np.random.default_rng(8)
    linfocito(e, (170, 400, 0), 80, COL["T"], semilla=1)
    linfocito(e, (370, 400, 0), 80, COL["B"], semilla=2)
    gotas(e, rng, (270, 230), 18, 50, hex2rgb("#e6a23c"), r=6)
    plasmatica(e, (690, 400, 0), 90, semilla=3)
    for k, (x, y, a) in enumerate([(830, 290, 20), (860, 500, -30)]):
        iga_dimero(e, (x, y, 40), 0.33, ang=a)
    # vía T-independiente
    dendritica(e, (1120, 300, 0), 50, semilla=4, largo=120)
    comensales(e, rng, 5, 1060, 1300, 520, 680)
    linfocito(e, (1330, 400, 0), 80, COL["B"], semilla=5)
    gotas(e, rng, (1230, 360), 16, 30, hex2rgb("#d35454"), r=6)
    plasmatica(e, (1650, 400, 0), 90, semilla=6)
    for k, (x, y, a) in enumerate([(1800, 290, 20), (1820, 500, -30)]):
        iga_dimero(e, (x, y, 40), 0.33, ang=a)
    img = e.render()
    fig, ax = lienzo(100, 44)
    ext = poner(ax, img, 50, 21, 100)
    P = Lienzo(ext, W, H)
    ax.plot(*zip(P(960, 20), P(960, 740)), color="#9aa3b2", lw=0.9, ls=":", zorder=4)
    titulo_panel(ax, *P(470, 30), "CON LINFOCITO T (placa de Peyer, ganglio mesentérico)", VERDE_OSC, fs=7.2)
    titulo_panel(ax, *P(1430, 30), "SIN LINFOCITO T (lámina propia)", ROJO_OSC, fs=7.2)
    rotulo(ax, "Tfh: CD40L", P(150, 560), P(170, 470), color=VERDE_OSC)
    rotulo(ax, "B: CD40", P(390, 560), P(370, 470), color=AZ_OSC)
    rotulo(ax, "TGF-β, IL-10, ácido\nretinoico, IL-21", P(300, 110), P(270, 220), color=NAR_OSC, fs=5.8)
    rotulo(ax, "plasmablasto IgA⁺:\nALTA AFINIDAD\n(centro germinal)", P(690, 640), P(690, 480), color=MOR_OSC)
    rotulo(ax, "DC y epitelio: BAFF / APRIL\n(+ TGF-β, ácido retinoico)", P(1100, 110), P(1130, 260), color=NAR_OSC, fs=5.8)
    rotulo(ax, "señales microbianas (TLR)", P(1150, 720), P(1180, 620), color="#4d7a24", fs=5.8)
    rotulo(ax, "B: TACI recibe\nBAFF / APRIL", P(1340, 560), P(1330, 470), color=AZ_OSC)
    rotulo(ax, "plasmablasto IgA⁺:\nMENOR AFINIDAD,\nfrente a la microbiota", P(1650, 640), P(1650, 480), color=MOR_OSC)
    flecha3d(ax, P(460, 400), P(590, 400), MORADO, lw=2)
    flecha3d(ax, P(1420, 400), P(1550, 400), MORADO, lw=2)
    guardar_fig(fig, "08_cambio_iga.png")


# ================================================================== 09 tolerancia oral
def tolerancia_oral():
    W, H = 1900, 1120
    e = Escena(W, H)
    rng = np.random.default_rng(9)
    yA = 280
    epitelio(e, [(0, yA), (1900, yA)], 160, 46, semilla=1, especiales=tipo_celula(cada=7, desde=3))
    # antígenos de la comida en la luz
    for k in range(26):
        col = [hex2rgb("#e74c3c"), hex2rgb("#f39c12"), hex2rgb("#e84393")][k % 3]
        e.celula((rng.uniform(40, 1860), rng.uniform(50, 200), 60), 10, col, semilla=k, bultos=0.2)
    comensales(e, rng, 8, 40, 1860, 40, 200)
    dendritica(e, (330, 560, 40), 44, color=COL["macro"], n=5, semilla=2, largo=90, direccion=(0, -330))
    dendritica(e, (560, 600, 40), 40, semilla=3, largo=110)
    # ganglio mesentérico abajo
    dendritica(e, (420, 920, 0), 46, semilla=4, largo=110)
    linfocito(e, (580, 920, 20), 50, hex2rgb("#cfe8d2"), semilla=5)
    gotas(e, rng, (500, 820), 14, 30, hex2rgb("#e6a23c"), r=6, z=80)
    for k, (x, y) in enumerate([(860, 880), (940, 960), (1000, 860), (1080, 950)]):
        linfocito(e, (x, y, 0), 44, COL["treg"], semilla=10 + k)
    linfocito(e, (720, 1040, 0), 34, hex2rgb("#b8bcc4"), semilla=20)
    apoptotica(e, (820, 1060, 0), 34, semilla=21)
    # Treg de vuelta en la lámina propia
    for k, (x, y) in enumerate([(1350, 560), (1500, 620), (1650, 550), (1760, 650)]):
        linfocito(e, (x, y, 0), 40, COL["treg"], semilla=30 + k)
    gotas(e, rng, (1560, 520), 20, 60, hex2rgb("#e47c8a"), r=5)
    macrofago(e, (1150, 620, 0), 50, semilla=6, pliegues=6)
    img = e.render()

    fig, ax = lienzo(100, 62)
    ax.add_patch(Ellipse((40, 9.5), 74, 17, fc="#eef3ea", ec="#9cbf8f", lw=1, ls="--", zorder=0.3))
    ext = poner(ax, img, 50, 31, 100)
    P = Lienzo(ext, W, H)
    fondo_mucosa(ax, P, [(0, yA), (W, yA)], W, 720, moco=60)
    rotulo(ax, "antígenos de la comida\n(y de la microbiota)", P(900, 60), P(860, 140), color=ROJO_OSC)
    rotulo(ax, "barrera intacta + poca señal de peligro", P(1450, 240), color=GRIS_OSC, fs=5.8)
    rotulo(ax, "macrófago CX3CR1⁺\ncoge el antígeno", P(130, 420), P(320, 520), color=NAR_OSC, fs=5.9)
    rotulo(ax, "DC CD103⁺ (migratoria)\npoco coestimuladora", P(760, 520), P(580, 600), color=NAR_OSC, fs=5.9)
    flecha3d(ax, P(560, 670), P(450, 850), NAR_OSC, lw=1.8)
    nombre(ax, "GANGLIO MESENTÉRICO", P(250, 1080), color=VERDE_OSC, fs=6.6)
    rotulo(ax, "TGF-β + ácido retinoico", P(380, 760), P(490, 820), color=NAR_OSC, fs=5.8)
    rotulo(ax, "T CD4 virgen", P(620, 1080), P(590, 960), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "pTreg FOXP3⁺ específicas\ndel antígeno de la comida", P(1300, 980), P(1080, 930), color=ROSA_OSC)
    rotulo(ax, "anergia y deleción", P(770, 1110), P(780, 1060), color=GRIS_OSC, fs=5.6)
    flecha3d(ax, P(1150, 860), P(1380, 640), ROSA_OSC, lw=2)
    nombre(ax, "vuelven (α4β7 + CCR9)", P(1330, 790), color=ROSA_OSC, fs=5.9)
    rotulo(ax, "IL-10 y TGF-β: frenan la\nrespuesta a la comida", P(1650, 830), P(1580, 560), color=ROSA_OSC)
    rotulo(ax, "macrófago: IL-10", P(1150, 760), P(1150, 670), color=NAR_OSC, fs=5.6)
    guardar_fig(fig, "09_tolerancia_oral.png")


# ================================================================== 10 cómo suprimen las Treg
def treg():
    W, H = 1900, 1100
    e = Escena(W, H)
    rng = np.random.default_rng(10)
    T = (900, 560, 0)
    linfocito(e, T, 120, COL["treg"], semilla=1)
    v = rng.normal(size=(80, 3)); v /= np.linalg.norm(v, axis=1)[:, None]; v = v[v[:, 2] > 0]
    for u in v[:30]:  # CD25 (receptor de IL-2) en la superficie
        b = np.asarray(T, float) + u * 124
        e.esferas(np.array([b, b + u * 10]), 6, hex2rgb("#e6b800"), brillo=0.35)
    # 1 citocinas sobre un T efector
    linfocito(e, (380, 220, 0), 70, COL["T"], semilla=2)
    gotas(e, rng, (600, 330), 26, 70, hex2rgb("#e47c8a"), r=6)
    # 2 citólisis
    apoptotica(e, (1450, 220, 0), 80, semilla=3)
    for k in range(8):
        e.esferas(np.array([[1060 + 45 * k, 420 - 22 * k + rng.normal(0, 8), 60]]), 7, hex2rgb("#c0392b"), brillo=0.4)
    # 3 competición por la IL-2 y adenosina
    for k, (x, y) in enumerate([(1450, 820), (1600, 900), (1500, 980)]):
        linfocito(e, (x, y, 0), 50, COL["T"] * 0.88, semilla=10 + k)
    for k in range(18):
        q = np.array([1160 + 160 * rng.uniform(), 640 + 220 * rng.uniform(), 90])
        e.esferas(np.array([q]), 6, hex2rgb("#f1c40f"), brillo=0.45)
    gotas(e, rng, (1300, 980), 12, 30, hex2rgb("#5d6d7e"), r=5)
    # 4-5 sobre la DC
    dendritica(e, (330, 700, 0), 90, semilla=4, largo=200)
    img = e.render()
    # recuadro: CTLA-4 (Treg) ↔ B7-1 (DC), estructura real 1I8L
    W2, H2 = 760, 640
    m = Mundo(W2, H2, 1.25, (W2 * 0.5, H2 * 0.86), incl=10)
    c4, cc4, _ = preparar("1I8L", ["A", "B", "C", "D"], solo_ca=False, abajo=lambda d, mm: np.isin(d["cadena"][mm], ["A", "B"]))
    c4[:, 1] -= c4[:, 1].min() - 40
    yT = c4[:, 1].max() + 40
    m.membrana(-260, 260, -50, 50, y=0, semilla=5, cabeza=hex2rgb("#f6cfa6"), cola=hex2rgb("#fdeedd"))
    m.membrana(-260, 260, -50, 50, y=yT, semilla=6, cabeza=hex2rgb("#f3c3ca"), cola=hex2rgb("#fbe8eb"))
    m.molecula(c4, cc4, {"A": hex2rgb("#f2a65a"), "B": hex2rgb("#d9822b"), "C": hex2rgb("#c0392b"), "D": hex2rgb("#e57373")}, (0, 0, 0))
    img2 = m.render()

    fig, ax = lienzo(100, 66)
    ext = poner(ax, img, 50, 35, 100)
    P = Lienzo(ext, W, H)
    nombre(ax, "Treg\n(CD4⁺ FOXP3⁺)", P(900, 560), color="#7a1f2e", fs=7.5)
    nota(ax, 2, 65.5, 1, "CITOCINAS FRENO: IL-10, TGF-β (e IL-35):\nfrenan macrófagos, DC y la diferenciación\nde Th1/Th17", fs=5.9)
    rotulo(ax, "T efector", P(380, 320), P(380, 260), color=VERDE_OSC, fs=5.8)
    nota(ax, 66, 65.5, 2, "CITÓLISIS: granzimas y perforina\nmatan al T efector", fs=5.9)
    nota(ax, 71, 43, 3, "ROBA LA IL-2 (CD25 en amarillo) y fabrica\nADENOSINA: los T efectores se quedan\nsin combustible y no proliferan", fs=5.9)
    rotulo(ax, "IL-2", P(1240, 650), P(1230, 700), color="#9a7d12", fs=5.8)
    rotulo(ax, "T efectores sin IL-2", P(1780, 1080), P(1600, 960), color=VERDE_OSC, fs=5.8)
    nota(ax, 2, 13.5, 4, "CTLA-4 de la Treg quita B7 (CD80/86) a la DC\ny la vuelve tolerogénica (consume triptófano)", fs=5.9)
    nota(ax, 2, 6, 5, "LAG-3: impide que la DC madure", fs=5.9)
    rotulo(ax, "DC", P(330, 700), color=NAR_OSC, fs=6.5)
    flecha3d(ax, P(780, 640), P(470, 680), ROSA_OSC, lw=1.8)
    ext2 = poner(ax, img2, 46, 12, 21)
    S = Lienzo(ext2, W2, H2)

    def A(pw):
        q = m.a_px(np.asarray(pw, float))[0]
        return S(q[0], q[1])
    rotulo(ax, "CTLA-4 (Treg)", A((260, yT - 20, 0)), A((30, yT - 40, 0)), color="#a0322a", fs=5.6)
    rotulo(ax, "B7-1 (DC)", A((260, 30, 0)), A((40, 40, 0)), color=NAR_OSC, fs=5.6)
    nota(ax, 59, 8, None, "Sin Treg funcionales\n(mutación de FOXP3):\nSÍNDROME IPEX", fs=5.8, fondo="#fdeeee", borde="#d77")
    guardar_fig(fig, "10_treg.png")


TODOS = [mucosa, barrera, captar, programas, homing, iel, iga_pigr, cambio_iga, tolerancia_oral, treg]

if __name__ == "__main__":
    pedidos = sys.argv[1:]
    for f in TODOS:
        if not pedidos or f.__name__ in pedidos:
            f()
            print("ok", f.__name__)
