"""Dibujos 3D (realistas, sin leyendas) para las preguntas de desarrollo de los Temas 1-13 que no tenían dibujo.
Uso: python3 des_3d.py [nombre_funcion ...]   → fuentes/fig_DES/*.png"""
import os
import sys

import numpy as np
from matplotlib.patches import Ellipse, Polygon

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import lienzo, guardar, titulo_panel, GRIS_OSC  # noqa
from realista import Escena, hex2rgb, poner  # noqa
from escenas import (COL, rotulo, nombre, Lienzo, linfocito, plasmatica, con_granulos, macrofago,  # noqa
                     flecha3d, apoptotica, dendritica, poner_igg, virus, bacteria, adn, igm, iga_dimero)
from t18_3d import gotas, cadena, membrana_curva, fondos, neutrofilo, receptor  # noqa
from t19_3d import proteasoma, ribosoma, receptores_sup  # noqa
from t20_3d import mhc1  # noqa
from t21_3d import transmembrana, igg_en  # noqa

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.join(RAIZ, "inmunologia", "herramientas", "fuentes", "fig_DES")
os.makedirs(OUT, exist_ok=True)

AZ_OSC, VERDE_OSC, ROJO_OSC, MOR_OSC = "#2a4f91", "#256b3d", "#8e2f1f", "#5b3a85"
NAR_OSC, TEAL_OSC, ROSA_OSC, OCRE = "#a0561a", "#1f6b62", "#a8326a", "#9a7d12"
LUZ_BG, DENTRO_BG = "#edf4fb", "#fdf5ea"

PDC = hex2rgb("#c9b3e6")
IFN = hex2rgb("#f1c40f")
GRIS = hex2rgb("#b9c3bf")
HSC = hex2rgb("#d5d8dc")
EOS = hex2rgb("#f5b7a5")
BASO = hex2rgb("#b7a6d9")
TIMOC = hex2rgb("#6f9f7c")
TIMOC2 = hex2rgb("#a9d3b2")
CTEC = hex2rgb("#e8b9a0")
MTEC = hex2rgb("#e9c6a8")
CAPS = hex2rgb("#e3b7b7")
SANGRE = hex2rgb("#c0392b")
ERITRO = hex2rgb("#d9534f")
HUESO = hex2rgb("#efe0bf")
GRASA = hex2rgb("#fbefc4")
NEUTRO = hex2rgb("#e8dff0")


def guardar_fig(fig, nombre_png):
    guardar(fig, os.path.join(OUT, nombre_png))


def bola(e, c, r, color, brillo=0.35):
    e.esferas(np.array([c], float), r, color, brillo=brillo)


def nube(e, rng, c, rx, ry, n, r, color, var=0.08, hueco=None, brillo=0.25):
    """n esferas al azar dentro de una elipse (hueco = (rx, ry) de una elipse interior que se deja vacía)."""
    pts = []
    while len(pts) < n:
        u = rng.uniform(-1, 1, 2)
        if u @ u > 1:
            continue
        if hueco is not None and (u[0] * rx / hueco[0]) ** 2 + (u[1] * ry / hueco[1]) ** 2 < 1:
            continue
        pts.append([c[0] + u[0] * rx, c[1] + u[1] * ry, c[2] + rng.uniform(0, 20)])
    pts = np.array(pts)
    cols = np.clip(np.asarray(color)[None] * rng.uniform(1 - var, 1 + var, (n, 1)), 0, 1)
    rr = r * rng.uniform(0.8, 1.15, n) if np.isscalar(r) else rng.uniform(*r, n)
    e.esferas(pts, rr, cols, obj=e.nuevo_obj(), brillo=brillo)
    return pts


def anillo(e, c, rx, ry, r, color, n=220, z=0):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    e.esferas(np.stack([c[0] + rx * np.cos(t), c[1] + ry * np.sin(t), np.full(n, c[2] + z)], 1), r, color,
              obj=e.nuevo_obj(), brillo=0.25)


def tubo(e, pts, r, color, brillo=0.25):
    cadena(e, pts, r, color, brillo=brillo)


def figura(img, W, H, ancho=100):
    alto = ancho * H / W
    fig, ax = lienzo(ancho, alto)
    ext = poner(ax, img, ancho / 2, alto / 2, ancho)
    return fig, ax, Lienzo(ext, W, H)


# ================================================================== T2 · célula dendrítica plasmacitoide
def pdc():
    W, H = 1800, 760
    e = Escena(W, H)
    rng = np.random.default_rng(1)
    for c in ((130, 170), (260, 120), (170, 330), (330, 600), (110, 560)):
        virus(e, (c[0], c[1], 0), 26, semilla=int(c[0]))
    e.celula((560, 400, 0), 190, PDC, corte="arriba-derecha", nucleo=(-40, 40, 70, hex2rgb("#6f4b9e")),
             citoplasma=hex2rgb("#f3e9fb"), aplastar=(1.15, 1.0), semilla=3)
    for k in range(9):  # retículo
        r = 70 + 11 * k
        t = np.linspace(0.15, 1.35, 40)
        e.esferas(np.stack([560 + r * np.cos(t) * 1.1, 400 - r * np.sin(t), np.full(40, 12)], 1), 3.2,
                  hex2rgb("#9a6cc0"), obj=e.nuevo_obj(), brillo=0.2)
    e.celula((660, 300, 30), 46, hex2rgb("#f9e79f"), semilla=5, bultos=0.03)  # endosoma
    for q in ((645, 290), (670, 310), (660, 285), (685, 298)):
        bola(e, (q[0], q[1], 80), 7, hex2rgb("#c0392b"))
    gotas(e, rng, (980, 300), 70, 120, IFN, r=8, z=120)
    gotas(e, rng, (1180, 420), 40, 110, IFN, r=7, z=120)
    for i, c in enumerate(((1450, 220), (1640, 330), (1480, 560))):
        e.celula((c[0], c[1], 0), 105, hex2rgb("#f0d5c0"), corte=None, semilla=10 + i, bultos=0.05)
    con_granulos(e, (1170, 640, 0), 80, COL["nk"], hex2rgb("#c0392b"), n=18, semilla=7,
                 nucleo=(15, -15, 30, hex2rgb("#1f6b62")))
    img = e.render()
    fig, ax, P = figura(img, W, H)
    rotulo(ax, "virus", P(220, 40), P(250, 100), color=ROJO_OSC, fs=6)
    rotulo(ax, "pDC: forma de célula plasmática\n(mucho retículo), poca en sangre", P(420, 720), P(470, 560), color=MOR_OSC, fs=6)
    rotulo(ax, "endosoma con ácido nucleico vírico:\nTLR7 (ARN) y TLR9 (ADN) → IRF7", P(820, 80), P(668, 280), color=OCRE, fs=6)
    rotulo(ax, "IFN-α/β en cantidades enormes", P(1050, 130), P(990, 280), color=OCRE, fs=6)
    rotulo(ax, "células vecinas: estado antiviral\n(frenan la replicación del virus)", P(1560, 60), P(1500, 160), color=NAR_OSC, fs=6)
    rotulo(ax, "NK activada", P(1000, 720), P(1110, 660), color=TEAL_OSC, fs=6)
    guardar_fig(fig, "pdc.png")


# ================================================================== T2 · línea mieloide y células dendríticas
def mieloide():
    W, H = 2000, 860
    e = Escena(W, H)
    linfocito(e, (110, 430, 0), 55, HSC, semilla=1, vellos=False)
    e.celula((330, 430, 0), 62, hex2rgb("#d6c7b8"), semilla=2)
    neutrofilo(e, (640, 140, 0), 62, semilla=3)
    con_granulos(e, (860, 140, 0), 62, EOS, hex2rgb("#e74c3c"), n=26, semilla=4, nucleo=(10, -10, 22, hex2rgb("#6c3483")))
    con_granulos(e, (1080, 140, 0), 62, BASO, hex2rgb("#4a235a"), n=26, semilla=5, nucleo=(10, -10, 22, hex2rgb("#6c3483")))
    con_granulos(e, (1300, 140, 0), 70, COL["masto"], hex2rgb("#8e44ad"), n=32, semilla=6, nucleo=(8, -8, 22, hex2rgb("#6c3483")))
    e.celula((640, 440, 0), 62, hex2rgb("#e7d3c0"), corte="arriba-derecha", nucleo=(15, -15, 30, hex2rgb("#7d5a44")),
             semilla=7)
    macrofago(e, (930, 440, 0), 80, semilla=8)
    dendritica(e, (1240, 450, 0), 55, semilla=9, n=7, largo=150)
    dendritica(e, (700, 720, 0), 50, semilla=10, n=7, largo=140, color=hex2rgb("#f5b041"))
    dendritica(e, (1000, 720, 0), 50, semilla=11, n=7, largo=140, color=hex2rgb("#eb984e"))
    e.celula((1300, 730, 0), 62, PDC, corte="arriba-derecha", nucleo=(-10, 10, 26, hex2rgb("#6f4b9e")),
             citoplasma=hex2rgb("#f3e9fb"), semilla=12)
    img = e.render()
    fig, ax, P = figura(img, W, H)
    for a, b in (((165, 430), (265, 430)), ((390, 400), (575, 170)), ((395, 430), (575, 440)), ((390, 465), (640, 690)),
                 ((705, 440), (845, 440)), ((705, 470), (1175, 470))):
        flecha3d(ax, P(*a), P(*b), "#7f8c8d", lw=1.6)
    rotulo(ax, "célula madre\nhematopoyética", P(110, 560), P(110, 480), color=GRIS_OSC, fs=5.8)
    rotulo(ax, "progenitor\nmieloide común", P(330, 560), P(330, 490), color=NAR_OSC, fs=5.8)
    rotulo(ax, "neutrófilo", P(640, 260), P(640, 200), color=MOR_OSC, fs=5.8)
    rotulo(ax, "eosinófilo", P(860, 260), P(860, 200), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "basófilo", P(1080, 260), P(1080, 200), color=MOR_OSC, fs=5.8)
    rotulo(ax, "mastocito (madura\nen los tejidos)", P(1460, 140), P(1370, 140), color=ROSA_OSC, fs=5.8, ha="left")
    rotulo(ax, "monocito\n(sangre)", P(640, 560), P(640, 500), color=NAR_OSC, fs=5.8)
    rotulo(ax, "macrófago\n(tejido)", P(930, 560), P(930, 520), color=NAR_OSC, fs=5.8)
    rotulo(ax, "DC derivada de monocito\n(en la inflamación)", P(1500, 450), P(1300, 450), color=NAR_OSC, fs=5.8, ha="left")
    rotulo(ax, "cDC1: presentación\ncruzada a T CD8", P(700, 830), P(700, 770), color=OCRE, fs=5.8)
    rotulo(ax, "cDC2: presentan\na T CD4", P(1000, 830), P(1000, 770), color=NAR_OSC, fs=5.8)
    rotulo(ax, "pDC: IFN tipo I", P(1500, 730), P(1365, 730), color=MOR_OSC, fs=5.8, ha="left")
    guardar_fig(fig, "mieloide.png")


# ================================================================== T2 · del linfocito en reposo al efector y la memoria
def linfocitos():
    W, H = 2000, 720
    e = Escena(W, H)
    e.celula((170, 380, 0), 60, COL["T"], corte="arriba-derecha", nucleo=(4, -4, 48, hex2rgb("#2e6b44")), semilla=1)
    for q in ((330, 300), (345, 330), (318, 318)):
        bola(e, (q[0], q[1], 30), 10, COL["ag"])
    e.celula((600, 380, 0), 125, COL["T"], corte="arriba-derecha", nucleo=(10, -10, 60, hex2rgb("#5a9b6c")),
             citoplasma=hex2rgb("#e4f4e8"), semilla=2)
    rng = np.random.default_rng(3)
    for k in range(8):
        a = 2 * np.pi * k / 8
        linfocito(e, (960 + 120 * np.cos(a), 380 + 120 * np.sin(a), rng.uniform(0, 40)), 44, COL["T"], semilla=10 + k)
    con_granulos(e, (1390, 190, 0), 82, COL["T"], hex2rgb("#c0392b"), n=24, semilla=4, nucleo=(15, -15, 30, hex2rgb("#2e6b44")))
    plasmatica(e, (1400, 440, 0), 82, semilla=5)
    linfocito(e, (1400, 640, 0), 52, COL["memoria"], semilla=6)
    apoptotica(e, (1760, 300, 0), 70, semilla=7)
    img = e.render()
    fig, ax, P = figura(img, W, H)
    for a, b in (((240, 380), (460, 380)), ((740, 380), (820, 380)), ((1100, 330), (1290, 210)), ((1100, 380), (1290, 430)),
                 ((1100, 430), (1330, 620)), ((1490, 230), (1680, 290))):
        flecha3d(ax, P(*a), P(*b), "#7f8c8d", lw=1.6)
    rotulo(ax, "linfocito virgen en reposo (G0):\nnúcleo grande, poco citoplasma", P(170, 560), P(170, 440), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "antígeno", P(330, 230), P(330, 300), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "linfoblasto: crece,\nfabrica ARN y proteínas", P(600, 620), P(600, 505), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "expansión clonal:\nmiles de copias del clon", P(960, 620), P(960, 505), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "efector T (citocinas o gránulos)", P(1500, 60), P(1420, 120), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "célula plasmática: anticuerpos", P(1640, 470), P(1480, 450), color=MOR_OSC, fs=5.8, ha="left")
    rotulo(ax, "memoria: vive años y responde\nantes y con más fuerza", P(1660, 650), P(1450, 645), color=OCRE, fs=5.8, ha="left")
    rotulo(ax, "al acabar: la mayoría\nmuere por apoptosis", P(1780, 150), P(1760, 240), color=GRIS_OSC, fs=5.8)
    guardar_fig(fig, "linfocitos.png")


# ================================================================== T3 · el timo
def timo():
    W, H = 2000, 1000
    e = Escena(W, H)
    rng = np.random.default_rng(2)
    c = (1000, 520, 0)
    anillo(e, c, 820, 420, 14, CAPS, n=420)
    tubo(e, [(1000, 100, 10), (1000, 230, 10)], 12, CAPS)
    nube(e, rng, c, 790, 395, 2600, 11, TIMOC, hueco=(420, 200))
    nube(e, rng, c, 400, 190, 260, 10, TIMOC2)
    for p in ((450, 380), (620, 720), (1450, 330), (1560, 660), (320, 560)):
        dendritica(e, (p[0], p[1], 40), 26, color=CTEC, n=6, largo=70, semilla=p[0])
    e.celula((880, 500, 50), 70, MTEC, corte="arriba-derecha", nucleo=(10, -10, 26, hex2rgb("#c39bd3")), semilla=3)
    dendritica(e, (1150, 560, 50), 34, n=7, largo=90, semilla=4)
    for k, r in enumerate((52, 40, 28, 16)):  # corpúsculo de Hassall
        e.celula((1060, 430, 60 + 6 * k), r, hex2rgb("#f5e1c8") * (1 - 0.06 * k), semilla=20 + k, bultos=0.03)
    tubo(e, [(560, 760, 30), (700, 690, 30), (820, 700, 30)], 16, SANGRE)
    linfocito(e, (520, 780, 60), 26, HSC, semilla=5, vellos=False)
    linfocito(e, (1290, 690, 60), 24, COL["T"], semilla=6)
    tubo(e, [(1300, 720, 30), (1420, 780, 30), (1520, 800, 30)], 16, hex2rgb("#7f8fa6"))
    img = e.render()
    fig, ax, P = figura(img, W, H)
    rotulo(ax, "cápsula", P(260, 120), P(380, 190), color=ROSA_OSC, fs=6)
    rotulo(ax, "trabécula: separa los lobulillos", P(1300, 40), P(1000, 170), color=ROSA_OSC, fs=6)
    rotulo(ax, "CORTEZA: timocitos muy apretados\n(doble negativos y doble positivos)", P(500, 230), P(560, 300), color=VERDE_OSC, fs=6)
    rotulo(ax, "célula epitelial cortical:\nSELECCIÓN POSITIVA", P(1700, 180), P(1460, 320), color=NAR_OSC, fs=6)
    rotulo(ax, "MÉDULA: menos células", P(760, 610), P(800, 560), color=VERDE_OSC, fs=6)
    rotulo(ax, "célula epitelial medular (AIRE):\nSELECCIÓN NEGATIVA", P(700, 420), P(860, 470), color=NAR_OSC, fs=6, ha="right")
    rotulo(ax, "corpúsculo de Hassall", P(1220, 360), P(1080, 410), color=OCRE, fs=6, ha="left")
    rotulo(ax, "célula dendrítica", P(1300, 540), P(1180, 560), color=NAR_OSC, fs=6, ha="left")
    rotulo(ax, "vaso en la unión corticomedular:\nentran los precursores de la médula ósea", P(420, 920), P(560, 770), color=ROJO_OSC, fs=6)
    rotulo(ax, "salen los T maduros\nsimple positivos (CD4 o CD8)", P(1650, 900), P(1450, 785), color=AZ_OSC, fs=6)
    guardar_fig(fig, "timo.png")


# ================================================================== T3 · el bazo
def bazo():
    W, H = 2000, 960
    e = Escena(W, H)
    rng = np.random.default_rng(4)
    # pulpa roja: eritrocitos y sinusoides
    pts = rng.uniform([0, 0], [W, H], (2600, 2))
    lejos = ((pts[:, 0] - 1000) / 560) ** 2 + ((pts[:, 1] - 470) / 330) ** 2 > 1
    pts = pts[lejos]
    e.esferas(np.c_[pts, rng.uniform(0, 15, len(pts))], rng.uniform(7, 10, len(pts)),
              np.clip(ERITRO[None] * rng.uniform(0.85, 1.05, (len(pts), 1)), 0, 1), obj=e.nuevo_obj(), brillo=0.4)
    tubo(e, [(80, 850, 40), (300, 780, 40), (420, 900, 40)], 26, hex2rgb("#b85c5c"))
    tubo(e, [(1650, 120, 40), (1800, 260, 40), (1960, 220, 40)], 26, hex2rgb("#b85c5c"))
    for k in range(5):
        macrofago(e, (rng.uniform(150, 450), rng.uniform(100, 600), 50), 34, semilla=30 + k)
    # zona marginal
    nube(e, rng, (1000, 470, 20), 560, 330, 520, 10, hex2rgb("#c7d7ef"), hueco=(470, 260))
    for a in np.linspace(0, 2 * np.pi, 9, endpoint=False):
        macrofago(e, (1000 + 515 * np.cos(a), 470 + 295 * np.sin(a), 60), 30, semilla=int(a * 10) + 50)
    # PALS (T) alrededor de la arteriola y folículo B
    nube(e, rng, (820, 520, 30), 300, 210, 620, 10, COL["T"])
    nube(e, rng, (1250, 400, 30), 210, 200, 520, 10, COL["B"])
    nube(e, rng, (1250, 400, 60), 95, 95, 90, 12, hex2rgb("#dce8f8"))
    tubo(e, [(260, 560, 80), (560, 540, 80), (820, 520, 80), (1000, 500, 80)], 20, SANGRE)
    img = e.render()
    fig, ax, P = figura(img, W, H)
    rotulo(ax, "PULPA ROJA: filtra la sangre y retira\nhematíes viejos (macrófagos)", P(240, 60), P(300, 250), color=ROJO_OSC, fs=6)
    rotulo(ax, "sinusoide venoso", P(420, 930), P(330, 800), color=ROJO_OSC, fs=6)
    rotulo(ax, "arteriola central", P(380, 470), P(470, 548), color=ROJO_OSC, fs=6)
    rotulo(ax, "vaina periarteriolar (PALS):\nlinfocitos T", P(700, 860), P(760, 680), color=VERDE_OSC, fs=6)
    rotulo(ax, "folículo: linfocitos B", P(1500, 160), P(1350, 260), color=AZ_OSC, fs=6)
    rotulo(ax, "centro germinal", P(1560, 420), P(1320, 410), color=AZ_OSC, fs=6, ha="left")
    rotulo(ax, "ZONA MARGINAL: macrófagos y B de zona marginal\n(antígenos de la sangre, respuesta rápida)", P(1250, 900), P(1180, 780), color=MOR_OSC, fs=6)
    rotulo(ax, "PULPA BLANCA", P(1000, 470), None, color=GRIS_OSC, fs=6.5)
    guardar_fig(fig, "bazo.png")


# ================================================================== T3 · el ganglio linfático
def ganglio():
    W, H = 2000, 1000
    e = Escena(W, H)
    rng = np.random.default_rng(5)
    c = (1000, 520, 0)
    anillo(e, c, 840, 420, 13, CAPS, n=420)
    anillo(e, c, 805, 390, 6, hex2rgb("#dce9f5"), n=320, z=4)
    # folículos B en la corteza
    for k, a in enumerate(np.radians([200, 235, 270, 305, 340])):
        p = (1000 + 640 * np.cos(a), 520 + 300 * np.sin(a), 20)
        nube(e, rng, p, 120, 85, 190, 10, COL["B"])
        if k == 2:
            nube(e, rng, (p[0], p[1], 50), 55, 40, 40, 12, hex2rgb("#dce8f8"))
    # paracorteza T
    nube(e, rng, (1000, 500, 20), 560, 200, 1300, 10, COL["T"], hueco=(240, 90))
    for p in ((760, 470), (1240, 460), (1000, 600)):
        dendritica(e, (p[0], p[1], 50), 28, n=7, largo=80, semilla=p[0])
    tubo(e, [(640, 560, 60), (760, 520, 60), (880, 560, 60)], 18, hex2rgb("#e9a6a0"))
    # médula con cordones y plasmáticas
    nube(e, rng, (1000, 820, 20), 300, 80, 160, 11, COL["plasma"])
    for p in ((260, 140), (520, 60), (1480, 60), (1740, 140)):
        tubo(e, [(p[0], p[1] - 60, 30), (p[0] + (1000 - p[0]) * 0.08, p[1] + 50, 30)], 14, hex2rgb("#a9cce3"))
    tubo(e, [(1000, 900, 30), (1000, 1000, 30)], 18, hex2rgb("#a9cce3"))
    tubo(e, [(960, 1000, 30), (930, 880, 30)], 13, SANGRE)
    tubo(e, [(1045, 1000, 30), (1070, 880, 30)], 13, hex2rgb("#5d6d7e"))
    img = e.render()
    fig, ax, P = figura(img, W, H)
    rotulo(ax, "linfáticos aferentes: entran la linfa,\nlos antígenos y las DC", P(420, 30), P(510, 70), color=AZ_OSC, fs=6)
    rotulo(ax, "cápsula y seno subcapsular", P(1720, 330), P(1780, 400), color=ROSA_OSC, fs=6)
    rotulo(ax, "CORTEZA: folículos B", P(160, 330), P(380, 420), color=AZ_OSC, fs=6)
    rotulo(ax, "centro germinal (folículo secundario)", P(1000, 120), P(1000, 215), color=AZ_OSC, fs=6)
    rotulo(ax, "PARACORTEZA: linfocitos T\ny células dendríticas", P(1580, 560), P(1380, 520), color=VERDE_OSC, fs=6, ha="left")
    rotulo(ax, "vénula de endotelio alto (HEV):\nentran los linfocitos vírgenes", P(380, 690), P(660, 555), color=ROJO_OSC, fs=6)
    rotulo(ax, "MÉDULA: cordones con\ncélulas plasmáticas", P(1450, 840), P(1250, 820), color=MOR_OSC, fs=6, ha="left")
    rotulo(ax, "hilio: linfático eferente,\narteria y vena", P(600, 950), P(990, 960), color=GRIS_OSC, fs=6)
    guardar_fig(fig, "ganglio.png")


# ================================================================== T3 · la médula ósea
def medula():
    W, H = 2000, 900
    e = Escena(W, H)
    rng = np.random.default_rng(6)
    xs = np.arange(0, W, 14.0)
    ys = 110 + 25 * np.sin(xs / 140)
    for k in range(6):
        e.esferas(np.stack([xs, ys - 18 * k, np.full(len(xs), 10.0)], 1), 16, HUESO * (1 - 0.03 * k), obj=e.nuevo_obj(), brillo=0.15)
    for x in range(80, W, 120):
        e.celula((x, 140 + 25 * np.sin(x / 140), 30), 22, hex2rgb("#d4ac6e"), aplastar=(1.6, 0.7), semilla=x, bultos=0.04)
    tubo(e, [(0, 700, 40), (600, 680, 40), (1200, 720, 40), (2000, 690, 40)], 60, hex2rgb("#f2b8b0"))
    for x in np.arange(30, 2000, 90):
        bola(e, (x, 705 + rng.normal(0, 10), 105), 9, ERITRO)
    for p in ((420, 400), (900, 330), (1400, 420), (1750, 330)):
        dendritica(e, (p[0], p[1], 30), 30, color=hex2rgb("#e6d5c3"), n=8, largo=120, semilla=p[0])
    for p in ((680, 470), (1180, 480), (1650, 560), (260, 520)):
        e.celula((p[0], p[1], 0), 70, GRASA, semilla=p[0], bultos=0.02, brillo=0.3)
    linfocito(e, (300, 230, 60), 34, HSC, semilla=1, vellos=False)
    e.celula((1420, 560, 60), 85, hex2rgb("#d7bde2"), corte="arriba-derecha",
             nucleo=(20, -20, 50, hex2rgb("#8e44ad")), semilla=2, bultos=0.08)
    for k in range(40):
        p = (rng.uniform(100, 1900), rng.uniform(250, 600), 50)
        col = [COL["B"], hex2rgb("#e7d3c0"), NEUTRO, EOS, hex2rgb("#d6c7b8")][k % 5]
        bola(e, p, rng.uniform(14, 20), col, brillo=0.3)
    linfocito(e, (960, 470, 70), 28, COL["B"], semilla=3)
    gotas(e, rng, (950, 400), 12, 40, IFN, r=6, z=140)
    linfocito(e, (1300, 650, 110), 28, NEUTRO, semilla=4, vellos=False)
    img = e.render()
    fig, ax, P = figura(img, W, H)
    rotulo(ax, "hueso trabecular", P(1250, 30), P(1250, 90), color=NAR_OSC, fs=6)
    rotulo(ax, "osteoblastos: nicho endóstico", P(700, 30), P(520, 135), color=NAR_OSC, fs=6)
    rotulo(ax, "célula madre hematopoyética\n(CD34⁺, c-Kit)", P(140, 340), P(290, 255), color=GRIS_OSC, fs=6)
    rotulo(ax, "estroma reticular: CXCL12, SCF e IL-7", P(560, 270), P(880, 330), color=NAR_OSC, fs=6)
    rotulo(ax, "precursor B con IL-7", P(820, 560), P(940, 490), color=AZ_OSC, fs=6)
    rotulo(ax, "adipocito", P(260, 640), P(260, 580), color=OCRE, fs=6)
    rotulo(ax, "megacariocito: plaquetas", P(1430, 410), P(1450, 500), color=MOR_OSC, fs=6)
    rotulo(ax, "precursores de todas\nlas líneas", P(1880, 260), P(1780, 400), color=GRIS_OSC, fs=6)
    rotulo(ax, "sinusoide: las células maduras salen a la sangre", P(800, 860), P(1290, 670), color=ROJO_OSC, fs=6)
    guardar_fig(fig, "medula.png")


# ================================================================== T4 · macrófagos M1 y M2
def macrofagos():
    W, H = 2000, 820
    e = Escena(W, H)
    rng = np.random.default_rng(7)
    linfocito(e, (180, 260, 0), 60, COL["T"], semilla=1)
    gotas(e, rng, (300, 330), 18, 40, hex2rgb("#e74c3c"), r=6, z=80)
    for p in ((180, 560), (260, 640)):
        bacteria(e, (p[0], p[1], 0), 34, 14, semilla=p[0])
    macrofago(e, (540, 420, 0), 130, semilla=2, color=hex2rgb("#e3a68b"))
    gotas(e, rng, (760, 260), 40, 55, hex2rgb("#f5b041"), r=6, z=120)
    gotas(e, rng, (780, 560), 30, 40, hex2rgb("#85c1e9"), r=5, z=120)
    linfocito(e, (1820, 260, 0), 60, hex2rgb("#7fb2e5"), semilla=3)
    gotas(e, rng, (1700, 330), 18, 40, hex2rgb("#58d68d"), r=6, z=80)
    macrofago(e, (1460, 420, 0), 130, semilla=4, color=hex2rgb("#d7c7a5"))
    gotas(e, rng, (1230, 280), 30, 50, hex2rgb("#7dcea0"), r=6, z=120)
    for k in range(10):
        y = 600 + 16 * k
        tubo(e, [(1180, y, 20), (1320, y + 20, 20)], 4, hex2rgb("#d5b895"))
    img = e.render()
    fig, ax, P = figura(img, W, H)
    titulo_panel(ax, *P(540, 40), "VÍA CLÁSICA · M1 (matar)", ROJO_OSC, fs=7)
    titulo_panel(ax, *P(1460, 40), "VÍA ALTERNATIVA · M2 (reparar)", VERDE_OSC, fs=7)
    ax.plot([P(1000, 60)[0]] * 2, [P(1000, 60)[1], P(1000, 800)[1]], color="#b9c3d1", lw=1, ls="--")
    rotulo(ax, "Th1: IFN-γ", P(150, 140), P(180, 205), color=VERDE_OSC, fs=6)
    rotulo(ax, "ligandos de TLR (LPS)", P(140, 740), P(200, 600), color=NAR_OSC, fs=6)
    rotulo(ax, "M1: iNOS → NO, ROS;\nmata microbios y daña tejido", P(560, 740), P(560, 560), color=ROJO_OSC, fs=6)
    rotulo(ax, "TNF, IL-1, IL-6, IL-12:\ninflamación y más Th1", P(880, 150), P(780, 240), color=NAR_OSC, fs=6)
    rotulo(ax, "más MHC II y B7", P(880, 600), P(790, 560), color=AZ_OSC, fs=6)
    rotulo(ax, "Th2: IL-4 e IL-13", P(1840, 140), P(1820, 205), color=AZ_OSC, fs=6)
    rotulo(ax, "M2: arginasa →\npoliaminas y prolina", P(1500, 740), P(1470, 560), color=VERDE_OSC, fs=6)
    rotulo(ax, "IL-10 y TGF-β:\nantiinflamatorias", P(1130, 150), P(1220, 260), color=VERDE_OSC, fs=6)
    rotulo(ax, "colágeno: reparación\ny fibrosis", P(1110, 780), P(1240, 700), color=NAR_OSC, fs=6)
    guardar_fig(fig, "macrofagos.png")


# ================================================================== T5 · células linfoides innatas
def ilc():
    W, H = 2000, 760
    e = Escena(W, H)
    rng = np.random.default_rng(8)
    linfocito(e, (130, 400, 0), 55, HSC, semilla=1, vellos=False)
    cols = [COL["nk"], hex2rgb("#9fd8a8"), hex2rgb("#f5cba7"), hex2rgb("#a9cce3")]
    xs = [600, 1000, 1400, 1800]
    for i, (x, c) in enumerate(zip(xs, cols)):
        if i == 0:
            con_granulos(e, (x, 380, 0), 85, c, hex2rgb("#c0392b"), n=22, semilla=2, nucleo=(15, -15, 30, hex2rgb("#1f6b62")))
        else:
            linfocito(e, (x, 380, 0), 85, c, semilla=3 + i)
    gotas(e, rng, (600, 560), 14, 30, hex2rgb("#e74c3c"), r=6, z=80)
    gotas(e, rng, (1000, 560), 14, 30, hex2rgb("#e74c3c"), r=6, z=80)
    gotas(e, rng, (1400, 560), 18, 30, hex2rgb("#58d68d"), r=6, z=80)
    gotas(e, rng, (1800, 560), 18, 30, hex2rgb("#5dade2"), r=6, z=80)
    img = e.render()
    fig, ax, P = figura(img, W, H)
    rotulo(ax, "progenitor linfoide\ncomún (sin receptor\nreordenado)", P(130, 560), P(130, 455), color=GRIS_OSC, fs=5.8)
    nombre(ax, "NK (citotóxica)", P(600, 250), color=TEAL_OSC, fs=6.3)
    nombre(ax, "ILC1 · T-bet", P(1000, 250), color=VERDE_OSC, fs=6.3)
    nombre(ax, "ILC2 · GATA-3", P(1400, 250), color=NAR_OSC, fs=6.3)
    nombre(ax, "ILC3 · RORγt", P(1800, 250), color=AZ_OSC, fs=6.3)
    rotulo(ax, "activa: IL-12, IL-15, IL-18\nmata con perforina; IFN-γ", P(600, 680), P(600, 580), color=TEAL_OSC, fs=5.8)
    rotulo(ax, "activa: IL-12\nIFN-γ (como un Th1)", P(1000, 680), P(1000, 580), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "activa: IL-25, IL-33, TSLP\nIL-5 e IL-13 (como un Th2)", P(1400, 680), P(1400, 580), color=NAR_OSC, fs=5.8)
    rotulo(ax, "activa: IL-1β, IL-23\nIL-17 e IL-22 (como un Th17)", P(1800, 680), P(1800, 580), color=AZ_OSC, fs=5.8)
    rotulo(ax, "no reconocen antígeno: responden a citocinas del tejido en horas", P(1200, 80), None, color=GRIS_OSC, fs=6.3)
    guardar_fig(fig, "ilc.png")


# ================================================================== T5 · subpoblaciones de NK
def nk_subpob():
    W, H = 2000, 760
    e = Escena(W, H)
    rng = np.random.default_rng(9)
    linfocito(e, (380, 380, 0), 95, hex2rgb("#a8ddd6"), semilla=1)
    receptores_sup(e, (380, 380, 0), 95, 16, hex2rgb("#2471a3"), hex2rgb("#5dade2"), largo=26, rcab=11)
    gotas(e, rng, (620, 300), 40, 60, hex2rgb("#e74c3c"), r=6, z=110)
    con_granulos(e, (1350, 380, 0), 95, COL["nk"], hex2rgb("#c0392b"), n=40, semilla=2, nucleo=(15, -15, 34, hex2rgb("#1f6b62")))
    receptores_sup(e, (1350, 380, 0), 95, 6, hex2rgb("#2471a3"), hex2rgb("#5dade2"), desde=90, hasta=270, largo=20, rcab=8)
    receptores_sup(e, (1350, 380, 0), 95, 6, hex2rgb("#7d3c98"), hex2rgb("#bb8fce"), desde=270, hasta=450, largo=26, rcab=10)
    e.celula((1760, 400, 0), 105, COL["infectada"], semilla=3)
    for q in ((1660, 340), (1675, 380), (1650, 420)):
        bola(e, (q[0], q[1], 100), 8, hex2rgb("#c0392b"))
    img = e.render()
    fig, ax, P = figura(img, W, H)
    titulo_panel(ax, *P(420, 40), "CD56 BRILLANTE (≈10 %)", AZ_OSC, fs=7)
    titulo_panel(ax, *P(1450, 40), "CD56 TENUE (≈90 %)", TEAL_OSC, fs=7)
    ax.plot([P(900, 60)[0]] * 2, [P(900, 60)[1], P(900, 740)[1]], color="#b9c3d1", lw=1, ls="--")
    rotulo(ax, "mucho CD56; casi sin CD16", P(200, 620), P(300, 450), color=AZ_OSC, fs=6)
    rotulo(ax, "en ganglios y tejidos;\npoco citotóxica", P(420, 700), P(420, 480), color=GRIS_OSC, fs=6)
    rotulo(ax, "REGULADORA: fabrica mucho\nIFN-γ y TNF", P(700, 160), P(640, 270), color=ROJO_OSC, fs=6)
    rotulo(ax, "poco CD56", P(1100, 600), P(1265, 470), color=AZ_OSC, fs=6)
    rotulo(ax, "mucho CD16 (FcγRIII): ADCC", P(1200, 150), P(1300, 290), color=MOR_OSC, fs=6)
    rotulo(ax, "muchos gránulos:\nperforina y granzimas", P(1350, 700), P(1380, 420), color=ROJO_OSC, fs=6)
    rotulo(ax, "en sangre; CITOTÓXICA:\nmata a la célula diana", P(1760, 640), P(1760, 510), color=NAR_OSC, fs=6)
    guardar_fig(fig, "nk_subpob.png")


# ------------------------------------------------------------------ piezas de membrana
IGa = hex2rgb("#5dade2")
IGb = hex2rgb("#2e86c1")
ITAM = COL["itam"]
QUIN = hex2rgb("#e67e22")
TCRa = hex2rgb("#3d9a5b")
TCRb = hex2rgb("#82c99a")
CD3 = hex2rgb("#a569bd")
ZETA = hex2rgb("#7d3c98")
MHCc = COL["mhc"]
PEP = hex2rgb("#c0392b")


def plano(e, y, x0=0, x1=2000, z=40.0):
    membrana_curva(e, lambda x: y, x0, x1, z=z)


def columna(e, x, y, n, color, hacia=-1, r=17, z=60, sep=1.7, colores=None):
    """Dominios de tipo Ig apilados desde la membrana (y) hacia fuera; devuelve la posición del último."""
    p = None
    for k in range(n):
        p = (x, y + hacia * (22 + sep * r * k), z)
        bola(e, p, r, (colores[k] if colores is not None else color) * (1.0 if k % 2 else 0.92))
    return p


def cola(e, x, y, largo, color, itams=0, hacia=1, z=60):
    """Tramo transmembrana + cola citoplasmática (hacia=1: hacia abajo) con ITAM amarillos."""
    cadena(e, [(x, y - 16, z), (x, y + hacia * largo, z)], 5, color)
    for k in range(itams):
        bola(e, (x, y + hacia * (40 + (largo - 50) * (k + 0.5) / max(itams, 1)), z + 4), 8.5, ITAM, brillo=0.45)


def bcr(e, x, y, escala=1.45, fab=None, colfc=None):
    """BCR: inmunoglobulina de membrana (1IGT) + Igα/Igβ con ITAM. Devuelve las puntas de los Fab."""
    puntas = igg_en(e, (x, y - 30, 60), escala, ang=0, fab=fab, colfc=colfc)
    cadena(e, [(x, y - 32, 60), (x, y + 12, 60)], 5, COL["bcr_h"])
    for dx, c in ((-52, IGa), (52, IGb)):
        columna(e, x + dx, y, 1, c, r=16)
        cola(e, x + dx, y, 120, c, itams=1)
    return puntas


# ================================================================== T6 · el receptor BCR
def bcr_fig():
    W, H = 2000, 1000
    e = Escena(W, H)
    Y = 640
    plano(e, Y)
    # bacteria con epítopos repetidos y C3d
    bacteria(e, (760, 375, 0), 560, 70)
    for x in np.arange(300, 1260, 64):
        bola(e, (x, 448, 40), 11, COL["ag"])
    bola(e, (1290, 425, 40), 15, hex2rgb("#58d68d"))
    pts = []
    for x in (560, 900):
        pts += bcr(e, x, Y)
    # correceptor CD21–CD19–CD81
    for k, t in enumerate(np.linspace(0, 1, 14)):
        bola(e, (1290, Y - 30 - t * (Y - 450), 60), 12, hex2rgb("#48c9b0") * (1 if k % 2 else 0.9))
    columna(e, 1370, Y, 2, hex2rgb("#f5b041"), r=15)
    cola(e, 1370, Y, 230, hex2rgb("#f5b041"), itams=0)
    for q in ((1370, Y + 120), (1370, Y + 180)):
        bola(e, (q[0], q[1], 70), 8, hex2rgb("#c0392b"))
    for dx in (-10, 10):
        cadena(e, [(1440 + dx, Y - 16, 60), (1440 + dx, Y + 16, 60)], 6, hex2rgb("#bdc3c7"))
    bola(e, (1440, Y - 30, 60), 16, hex2rgb("#bdc3c7"))
    # cinasas
    bola(e, (520, Y + 170, 70), 22, QUIN)
    bola(e, (640, Y + 200, 70), 28, hex2rgb("#e74c3c"))
    bola(e, (780, Y + 250, 70), 22, hex2rgb("#8e44ad"))
    bola(e, (900, Y + 280, 70), 26, hex2rgb("#3498db"))
    bola(e, (1040, Y + 280, 70), 24, hex2rgb("#1abc9c"))
    img = e.render()
    fig, ax, P = figura(img, W, H)
    rotulo(ax, "microbio con epítopos repetidos", P(200, 200), P(330, 345), color=NAR_OSC, fs=6)
    rotulo(ax, "C3d del complemento", P(1520, 300), P(1300, 420), color=VERDE_OSC, fs=6)
    rotulo(ax, "IgM de membrana: RECONOCE\n(cola de solo 3 aminoácidos)", P(250, 420), P(480, 450), color=AZ_OSC, fs=6)
    rotulo(ax, "el antígeno agrupa varios BCR", P(730, 150), P(730, 310), color=ROJO_OSC, fs=6)
    rotulo(ax, "Igα/Igβ (CD79a/b): SEÑALIZAN", P(250, 560), P(508, 618), color=AZ_OSC, fs=6)
    rotulo(ax, "ITAM", P(400, 770), P(503, 735), color=OCRE, fs=6)
    rotulo(ax, "CD21 (receptor de C3d)", P(1560, 380), P(1300, 420), color=TEAL_OSC, fs=6, ha="left")
    rotulo(ax, "CD19", P(1560, 560), P(1385, 590), color=NAR_OSC, fs=6, ha="left")
    rotulo(ax, "CD81", P(1560, 640), P(1460, 620), color=GRIS_OSC, fs=6, ha="left")
    rotulo(ax, "correceptor: baja mucho el umbral", P(1720, 730), P(1380, 780), color=TEAL_OSC, fs=6)
    rotulo(ax, "Lyn", P(440, 880), P(515, 820), color=NAR_OSC, fs=6)
    rotulo(ax, "Syk", P(600, 950), P(640, 870), color=ROJO_OSC, fs=6)
    rotulo(ax, "BLNK", P(790, 960), P(780, 905), color=MOR_OSC, fs=6)
    rotulo(ax, "PLCγ2 y Btk → NFAT,\nNF-κB y AP-1", P(1180, 960), P(1000, 925), color=AZ_OSC, fs=6)
    rotulo(ax, "FUERA", P(80, 590), None, color=GRIS_OSC, fs=6)
    rotulo(ax, "CITOPLASMA", P(100, 700), None, color=GRIS_OSC, fs=6)
    guardar_fig(fig, "bcr.png")


# ================================================================== T6 · inmunogenicidad: hapteno y portador
def hapteno():
    W, H = 2000, 820
    e = Escena(W, H)
    rng = np.random.default_rng(11)
    HAP = hex2rgb("#f1c40f")
    for _ in range(14):
        bola(e, (rng.uniform(150, 650), rng.uniform(120, 330), 40), 9, HAP)
    linfocito(e, (400, 560, 0), 95, hex2rgb("#c9d3df"), semilla=1)
    e.celula((1240, 240, 0), 120, hex2rgb("#a3c4bc"), semilla=2, bultos=0.12)
    for a in np.linspace(0, 2 * np.pi, 9, endpoint=False):
        bola(e, (1240 + 128 * np.cos(a), 240 + 118 * np.sin(a), 60), 11, HAP)
    linfocito(e, (1060, 590, 0), 90, COL["B"], semilla=3)
    linfocito(e, (1420, 600, 0), 90, COL["T"], semilla=4)
    plasmatica(e, (1760, 420, 0), 80, semilla=5)
    for p, a in (((1850, 220), 30), ((1880, 640), -20), ((1700, 690), 200)):
        poner_igg(e, (p[0], p[1], 60), 0.55, ang=a)
    img = e.render()
    fig, ax, P = figura(img, W, H)
    titulo_panel(ax, *P(400, 40), "HAPTENO SOLO: antigénico, NO inmunógeno", GRIS_OSC, fs=7)
    titulo_panel(ax, *P(1420, 40), "HAPTENO + PROTEÍNA PORTADORA: inmunógeno", VERDE_OSC, fs=7)
    ax.plot([P(820, 60)[0]] * 2, [P(820, 60)[1], P(820, 800)[1]], color="#b9c3d1", lw=1, ls="--")
    rotulo(ax, "molécula pequeña", P(640, 400), P(560, 300), color=OCRE, fs=6)
    rotulo(ax, "el linfocito no se activa:\nsin respuesta", P(400, 740), P(400, 660), color=GRIS_OSC, fs=6)
    rotulo(ax, "proteína portadora (grande,\ncompleja, extraña)", P(980, 120), P(1130, 200), color=TEAL_OSC, fs=6)
    rotulo(ax, "hapteno unido de forma covalente", P(1600, 130), P(1365, 230), color=OCRE, fs=6)
    rotulo(ax, "B: reconoce el hapteno", P(900, 760), P(1030, 670), color=AZ_OSC, fs=6)
    rotulo(ax, "T CD4: ve péptidos\nde la portadora y ayuda", P(1420, 770), P(1420, 690), color=VERDE_OSC, fs=6)
    rotulo(ax, "anticuerpos\nanti-hapteno", P(1760, 560), P(1760, 500), color=MOR_OSC, fs=6)
    guardar_fig(fig, "hapteno.png")


# ================================================================== T6 · afinidad y avidez
def avidez():
    W, H = 2000, 800
    e = Escena(W, H)
    # 1) un Fab con un epítopo: afinidad
    e.celula((330, 230, 0), 70, hex2rgb("#e59866"), semilla=1, bultos=0.12)
    puntas = igg_en(e, (330, 300, 60), 1.3, ang=180, ancla=0)
    # 2) IgG con los dos brazos en una superficie repetitiva
    Y = 230
    bacteria(e, (1000, 190, 0), 260, 70)
    for x in np.arange(770, 1240, 60):
        bola(e, (x, 258, 40), 11, COL["ag"])
    igg_en(e, (1000, 425, 60), 1.3, ang=0)
    # 3) IgM pentamérica sobre una bacteria
    bacteria(e, (1650, 190, 0), 300, 70)
    for x in np.arange(1380, 1930, 55):
        bola(e, (x, 258, 40), 11, COL["ag"])
    igm(e, (1650, 400, 50), 0.95, giro=0)
    img = e.render()
    fig, ax, P = figura(img, W, H)
    titulo_panel(ax, *P(330, 760), "AFINIDAD: un parátopo con un epítopo", NAR_OSC, fs=6.5)
    titulo_panel(ax, *P(1000, 760), "AVIDEZ de una IgG: 2 sitios", AZ_OSC, fs=6.5)
    titulo_panel(ax, *P(1650, 760), "IgM: 10 sitios · baja afinidad, ALTA avidez", MOR_OSC, fs=6.5)
    rotulo(ax, "antígeno", P(160, 120), P(280, 190), color=NAR_OSC, fs=6)
    rotulo(ax, "parátopo (CDR) –\nepítopo", P(560, 300), P(370, 290), color=ROJO_OSC, fs=6, ha="left")
    rotulo(ax, "uniones no covalentes\ny reversibles", P(330, 640), None, color=GRIS_OSC, fs=6)
    rotulo(ax, "epítopos repetidos", P(1000, 40), P(1100, 255), color=ROJO_OSC, fs=6)
    rotulo(ax, "si un brazo se suelta,\nel otro lo sujeta", P(1250, 470), P(1070, 330), color=AZ_OSC, fs=6, ha="left")
    rotulo(ax, "IgM pentamérica", P(1900, 600), P(1770, 520), color=MOR_OSC, fs=6)
    guardar_fig(fig, "avidez.png")


# ================================================================== T6 · isotipo, alotipo e idiotipo
def isotipos():
    W, H = 2000, 820
    e = Escena(W, H)
    igm(e, (260, 400, 0), 0.85, giro=0)
    igg_en(e, (680, 560, 60), 1.6, ang=0)
    iga_dimero(e, (1080, 400, 0), 0.95, ang=90)
    igg_en(e, (1480, 560, 60), 1.6, ang=0, fab=hex2rgb("#7f8fa6"), colfc=hex2rgb("#e74c3c"))
    igg_en(e, (1820, 560, 60), 1.6, ang=0, fab=hex2rgb("#7fb3d5"), colfc=hex2rgb("#f5b041"))
    img = e.render()
    fig, ax, P = figura(img, W, H)
    for x, t, d, c in ((260, "IgM (μ)", "pentámero: primera,\nactiva el complemento", MOR_OSC),
                       (680, "IgG (γ)", "la más abundante; placenta\n(FcRn), dura > 3 semanas", AZ_OSC),
                       (1080, "IgA (α)", "dímero con cadena J:\nmucosas", TEAL_OSC),
                       (1480, "IgE (ε)", "mastocitos y basófilos:\nalergia y parásitos", ROJO_OSC),
                       (1820, "IgD (δ)", "BCR del B virgen\n(con la IgM)", OCRE)):
        nombre(ax, t, P(x, 640), color=c, fs=7)
        rotulo(ax, d, P(x, 720), None, color=GRIS_OSC, fs=5.6)
    rotulo(ax, "REGIÓN VARIABLE: idiotipo\n(propio de cada clon)", P(470, 130), P(580, 330), color=AZ_OSC, fs=6)
    rotulo(ax, "REGIÓN CONSTANTE de la pesada:\nisotipo (la especie) y alotipo (cada persona)", P(940, 90), P(690, 480), color=NAR_OSC, fs=6)
    guardar_fig(fig, "isotipos.png")


# ================================================================== T7 · el complejo TCR
def tcr():
    W, H = 2000, 1000
    e = Escena(W, H)
    Ya, Yt = 330, 520
    plano(e, Ya)
    plano(e, Yt)
    # MHC II con péptido colgando de la APC
    columna(e, 720, Ya, 2, MHCc, hacia=1, r=20)
    columna(e, 770, Ya, 2, MHCc * 0.9, hacia=1, r=20)
    cadena(e, [(700, Ya + 92, 80), (790, Ya + 92, 80)], 7, PEP)
    # TCR αβ
    columna(e, 725, Yt, 2, TCRa, r=22, sep=1.8)
    columna(e, 770, Yt, 2, TCRb, r=22, sep=1.8)
    for x in (725, 770):
        cadena(e, [(x, Yt - 16, 60), (x, Yt + 40, 60)], 5, TCRa if x == 725 else TCRb)
    # CD3 εγ y εδ
    for x, c in ((610, CD3), (650, CD3 * 0.85), (860, CD3), (900, CD3 * 0.85)):
        columna(e, x, Yt, 1, c, r=15)
        cola(e, x, Yt, 120, c, itams=1)
    # ζζ
    for x in (735, 760):
        cola(e, x, Yt, 260, ZETA, itams=3)
    # CD4 con Lck
    columna(e, 1060, Yt, 4, hex2rgb("#f0b27a"), r=17)
    cola(e, 1060, Yt, 100, hex2rgb("#f0b27a"))
    bola(e, (1060, Yt + 120, 70), 22, QUIN)
    bola(e, (860, Yt + 300, 70), 28, hex2rgb("#e74c3c"))
    img = e.render()
    fig, ax, P = figura(img, W, H)
    rotulo(ax, "célula presentadora", P(160, 270), None, color=NAR_OSC, fs=6.3)
    rotulo(ax, "linfocito T", P(140, 600), None, color=VERDE_OSC, fs=6.3)
    rotulo(ax, "MHC II", P(1000, 380), P(792, 390), color=OCRE, fs=6)
    rotulo(ax, "péptido", P(1000, 440), P(792, 422), color=ROJO_OSC, fs=6)
    rotulo(ax, "TCR α y β: RECONOCEN\n(dominios V con 6 CDR)", P(400, 380), P(712, 458), color=VERDE_OSC, fs=6)
    rotulo(ax, "dominios C", P(400, 470), P(712, 498), color=VERDE_OSC, fs=6)
    rotulo(ax, "CD3 (γε y δε): un ITAM cada cadena", P(330, 640), P(605, 560), color=MOR_OSC, fs=6)
    rotulo(ax, "ζζ: tres ITAM cada una", P(470, 800), P(733, 720), color=MOR_OSC, fs=6)
    rotulo(ax, "ITAM (10 en total)", P(1000, 680), P(905, 610), color=OCRE, fs=6)
    rotulo(ax, "CD4 (se une al MHC II)", P(1300, 400), P(1075, 420), color=NAR_OSC, fs=6, ha="left")
    rotulo(ax, "Lck fosforila los ITAM", P(1300, 640), P(1082, 640), color=NAR_OSC, fs=6, ha="left")
    rotulo(ax, "ZAP-70 → cascada", P(1100, 820), P(890, 820), color=ROJO_OSC, fs=6, ha="left")
    guardar_fig(fig, "tcr.png")


# ================================================================== T7 · sinapsis inmunológica
def sinapsis():
    W, H = 2000, 900
    e = Escena(W, H)
    rng = np.random.default_rng(12)
    dendritica(e, (330, 450, 0), 150, n=8, largo=260, semilla=1)
    linfocito(e, (640, 450, 0), 150, COL["T"], semilla=2)
    c = (1450, 450, 0)
    for R, n, col in ((300, 420, hex2rgb("#bdc3c7")), (220, 300, hex2rgb("#5dade2")), (120, 170, TCRa)):
        nube(e, rng, c, R, R * 0.92, n, 13, col, hueco=None if R == 120 else (R - 85, (R - 85) * 0.92))
    nube(e, rng, c, 115, 105, 40, 13, hex2rgb("#f5b041"))
    img = e.render()
    fig, ax, P = figura(img, W, H)
    rotulo(ax, "célula dendrítica", P(250, 120), P(300, 330), color=NAR_OSC, fs=6)
    rotulo(ax, "linfocito T", P(700, 120), P(680, 320), color=VERDE_OSC, fs=6)
    rotulo(ax, "zona de contacto\n(vista de frente →)", P(500, 800), P(500, 450), color=GRIS_OSC, fs=6)
    rotulo(ax, "c-SMAC (centro): TCR–péptido-MHC,\nCD4/CD8 y CD28–B7", P(1450, 60), P(1450, 400), color=VERDE_OSC, fs=6)
    rotulo(ax, "p-SMAC: adhesión\nLFA-1–ICAM-1", P(1860, 200), P(1620, 330), color=AZ_OSC, fs=6)
    rotulo(ax, "d-SMAC: fuera las moléculas grandes,\ncomo la fosfatasa CD45", P(1800, 830), P(1640, 700), color=GRIS_OSC, fs=6)
    rotulo(ax, "señal: Lck → ZAP-70 → LAT y SLP-76 → PLCγ1 →\nNFAT, NF-κB y AP-1 → IL-2 y CD25", P(1050, 860), None, color=ROJO_OSC, fs=6)
    guardar_fig(fig, "sinapsis.png")


# ================================================================== T7 · TCR αβ, TCR γδ y BCR
def receptores():
    W, H = 2000, 900
    e = Escena(W, H)
    Y = 620
    for x0, x1 in ((40, 640), (700, 1300), (1360, 1960)):
        plano(e, Y, x0, x1)
    # αβ con péptido-MHC en APC (arriba)
    plano(e, 440, 40, 640)
    columna(e, 315, 440, 2, MHCc, hacia=1, r=19)
    columna(e, 360, 440, 2, MHCc * 0.9, hacia=1, r=19)
    cadena(e, [(298, 525, 80), (380, 525, 80)], 7, PEP)
    columna(e, 315, Y, 2, TCRa, r=21, sep=1.8)
    columna(e, 360, Y, 2, TCRb, r=21, sep=1.8)
    # γδ con fosfoantígeno sobre butirofilina
    plano(e, 440, 700, 1300)
    columna(e, 1000, 440, 2, hex2rgb("#d7bde2"), hacia=1, r=19)
    bola(e, (1000, 530, 80), 10, hex2rgb("#f1c40f"))
    columna(e, 975, Y, 2, hex2rgb("#48c9b0"), r=21, sep=1.8)
    columna(e, 1020, Y, 2, hex2rgb("#a3e4d7"), r=21, sep=1.8)
    # BCR con antígeno nativo
    e.celula((1660, 385, 40), 60, hex2rgb("#e59866"), semilla=3, bultos=0.12)
    puntas = bcr(e, 1660, Y, escala=1.3)
    img = e.render()
    fig, ax, P = figura(img, W, H)
    for x, t, c in ((340, "TCR αβ", VERDE_OSC), (1000, "TCR γδ", TEAL_OSC), (1660, "BCR", AZ_OSC)):
        nombre(ax, t, P(x, 690), color=c, fs=7.5)
    rotulo(ax, "péptido en MHC: hay que procesar\nel antígeno · monovalente", P(340, 790), None, color=GRIS_OSC, fs=5.8)
    rotulo(ax, "fosfoantígenos y lípidos, a menudo\nsin MHC · epitelios · rápido", P(1000, 790), None, color=GRIS_OSC, fs=5.8)
    rotulo(ax, "antígeno nativo, sin MHC · bivalente ·\nse secreta, hipermuta y cambia de isotipo", P(1660, 790), None, color=GRIS_OSC, fs=5.8)
    rotulo(ax, "MHC con péptido", P(560, 380), P(385, 525), color=OCRE, fs=6)
    rotulo(ax, "butirofilina con\nfosfoantígeno", P(1230, 380), P(1013, 530), color=OCRE, fs=6)
    rotulo(ax, "proteína plegada\n(epítopo de superficie)", P(1880, 230), P(1710, 370), color=NAR_OSC, fs=6)
    guardar_fig(fig, "receptores.png")


# ================================================================== T8 · recombinación V(D)J
SEG_V, SEG_D, SEG_J, SEG_C = hex2rgb("#3498db"), hex2rgb("#e67e22"), hex2rgb("#27ae60"), hex2rgb("#8e44ad")
RSS12, RSS23 = hex2rgb("#f1c40f"), hex2rgb("#e74c3c")


def vdj():
    W, H = 2000, 1000
    e = Escena(W, H)
    # 1) línea germinal
    segs = [(80, 180, SEG_V), (220, 320, SEG_V), (360, 460, SEG_V), (640, 700, SEG_D), (740, 800, SEG_D),
            (980, 1040, SEG_J), (1080, 1140, SEG_J), (1500, 1760, SEG_C)]
    rss = [(180, 200, RSS23), (320, 340, RSS23), (460, 480, RSS23), (620, 640, RSS12), (700, 720, RSS12),
           (720, 740, RSS12), (800, 820, RSS12), (960, 980, RSS23), (1060, 1080, RSS23)]
    adn(e, 40, 1900, 150, radio=26, segmentos=segs + rss, paso_hel=200, grosor=0.7)
    # 2) bucle con RAG
    t = np.linspace(0, 2 * np.pi, 220)
    lazo = np.stack([780 + 150 * np.cos(t), 450 + 90 * np.sin(t), np.full(len(t), 20)], 1)
    cols = np.array([SEG_D if (np.cos(tt) > 0.85) else hex2rgb("#b9c1cf") for tt in t])
    e.esferas(lazo, 8, cols, obj=e.nuevo_obj(), brillo=0.25)
    cadena(e, [(200, 450, 20), (620, 450, 20)], 8, hex2rgb("#b9c1cf"))
    cadena(e, [(380, 450, 22), (470, 450, 22)], 9, SEG_V)
    cadena(e, [(940, 450, 20), (1400, 450, 20)], 8, hex2rgb("#b9c1cf"))
    cadena(e, [(1000, 450, 22), (1080, 450, 22)], 9, SEG_J)
    for x, c in ((610, hex2rgb("#a569bd")), (650, hex2rgb("#d2b4de"))):
        e.celula((x, 450, 60), 38, c, semilla=x, bultos=0.08)
    for x, c in ((920, hex2rgb("#a569bd")), (960, hex2rgb("#d2b4de"))):
        e.celula((x, 450, 60), 38, c, semilla=x, bultos=0.08)
    # 3) gen reordenado + círculo eliminado
    adn(e, 40, 1500, 780, radio=26, segmentos=[(80, 180, SEG_V), (190, 230, hex2rgb("#f5b7b1")), (230, 290, SEG_D),
                                                (290, 320, hex2rgb("#f5b7b1")), (320, 380, SEG_J), (800, 1060, SEG_C)],
        paso_hel=200, grosor=0.7)
    t = np.linspace(0, 2 * np.pi, 160)
    e.esferas(np.stack([1750 + 110 * np.cos(t), 760 + 110 * np.sin(t), np.full(len(t), 20)], 1), 8,
              np.array([RSS12 if abs(np.sin(tt)) < 0.12 else hex2rgb("#b9c1cf") for tt in t]), obj=e.nuevo_obj())
    img = e.render()
    fig, ax, P = figura(img, W, H)
    flecha3d(ax, P(1000, 230), P(1000, 340), "#7f8c8d", lw=1.4)
    flecha3d(ax, P(1000, 560), P(1000, 680), "#7f8c8d", lw=1.4)
    rotulo(ax, "segmentos V", P(270, 50), P(270, 135), color=AZ_OSC, fs=6)
    rotulo(ax, "D", P(720, 50), P(720, 135), color=NAR_OSC, fs=6)
    rotulo(ax, "J", P(1060, 50), P(1060, 135), color=VERDE_OSC, fs=6)
    rotulo(ax, "región constante (C)", P(1630, 50), P(1630, 135), color=MOR_OSC, fs=6)
    rotulo(ax, "RSS de 12 pb y de 23 pb (regla 12/23):\nheptámero – espaciador – nonámero", P(1380, 250), P(965, 165), color=OCRE, fs=6)
    rotulo(ax, "RAG1/RAG2 juntan dos RSS y cortan:\nhorquillas en los extremos", P(300, 330), P(625, 420), color=MOR_OSC, fs=6)
    rotulo(ax, "el ADN intermedio forma un bucle", P(780, 600), P(780, 540), color=GRIS_OSC, fs=6)
    rotulo(ax, "Ku70/Ku80 y ADN-PK; Artemis abre las horquillas\n(nucleótidos P); TdT añade nucleótidos N", P(1450, 450), P(990, 450), color=ROJO_OSC, fs=6, ha="left")
    rotulo(ax, "gen V(D)J reordenado: unión imprecisa (CDR3);\nligasa IV y XRCC4 sellan", P(380, 950), P(260, 805), color=AZ_OSC, fs=6)
    rotulo(ax, "ADN intermedio eliminado\ncomo un círculo", P(1750, 940), P(1750, 875), color=GRIS_OSC, fs=6)
    guardar_fig(fig, "vdj.png")


# ================================================================== T8 · diversidad combinatoria del BCR
def diversidad():
    W, H = 2000, 820
    e = Escena(W, H)
    rng = np.random.default_rng(13)
    for k in range(6):
        cadena(e, [(80 + 70 * k, 160, 20), (130 + 70 * k, 160, 20)], 11, SEG_V * rng.uniform(0.8, 1.1))
    for k in range(4):
        cadena(e, [(520 + 50 * k, 160, 20), (550 + 50 * k, 160, 20)], 11, SEG_D * rng.uniform(0.85, 1.1))
    for k in range(4):
        cadena(e, [(760 + 50 * k, 160, 20), (790 + 50 * k, 160, 20)], 11, SEG_J * rng.uniform(0.85, 1.1))
    for k in range(5):
        cadena(e, [(80 + 70 * k, 440, 20), (130 + 70 * k, 440, 20)], 11, hex2rgb("#85c1e9") * rng.uniform(0.85, 1.1))
    for k in range(4):
        cadena(e, [(520 + 50 * k, 440, 20), (550 + 50 * k, 440, 20)], 11, hex2rgb("#82e0aa") * rng.uniform(0.85, 1.1))
    for k, c in enumerate((hex2rgb("#bb8fce"), hex2rgb("#f1948a"), hex2rgb("#f7dc6f"))):
        cadena(e, [(1030 + 26 * k, 300, 40), (1030 + 26 * k, 300, 40)], 11, c)
    puntas = igg_en(e, (1560, 640, 60), 2.0, ang=0)
    for p in puntas:
        bola(e, (p[0], p[1], p[2] + 40), 16, hex2rgb("#e74c3c"))
    img = e.render()
    fig, ax, P = figura(img, W, H)
    flecha3d(ax, P(960, 200), P(1300, 330), "#7f8c8d", lw=1.4)
    flecha3d(ax, P(800, 440), P(1300, 400), "#7f8c8d", lw=1.4)
    rotulo(ax, "cadena pesada: un V × un D × un J\n(miles de combinaciones)", P(450, 60), P(450, 150), color=AZ_OSC, fs=6)
    rotulo(ax, "cadena ligera κ o λ: un V × un J", P(450, 540), P(450, 455), color=TEAL_OSC, fs=6)
    rotulo(ax, "1) DIVERSIDAD COMBINATORIA", P(450, 640), None, color=GRIS_OSC, fs=6.5)
    rotulo(ax, "2) DIVERSIDAD DE UNIÓN:\nnucleótidos P y N (TdT)", P(1060, 120), P(1055, 290), color=ROJO_OSC, fs=6)
    rotulo(ax, "3) EMPAREJAMIENTO de una pesada\ncon una ligera", P(1220, 700), P(1460, 560), color=AZ_OSC, fs=6)
    rotulo(ax, "CDR3: la zona más variable\n(une el antígeno)", P(1850, 150), P(1715, 425), color=ROJO_OSC, fs=6)
    rotulo(ax, "4) después del antígeno: hipermutación\nsomática (AID) en el centro germinal", P(1800, 760), None, color=MOR_OSC, fs=6)
    guardar_fig(fig, "diversidad.png")


# ================================================================== T8 · desarrollo del linfocito B en la médula
def desarrollo_b():
    W, H = 2000, 760
    e = Escena(W, H)
    xs = [140, 440, 760, 1080, 1400, 1760]
    linfocito(e, (xs[0], 380, 0), 60, HSC, semilla=1, vellos=False)
    linfocito(e, (xs[1], 380, 0), 70, hex2rgb("#c7d7ef"), semilla=2)
    linfocito(e, (xs[2], 380, 0), 95, COL["B"], semilla=3)
    linfocito(e, (xs[3], 380, 0), 70, COL["B"], semilla=4)
    linfocito(e, (xs[4], 380, 0), 75, COL["B"], semilla=5)
    linfocito(e, (xs[5], 380, 0), 80, COL["B"], semilla=6)
    # receptores en la parte de arriba
    for x, R, tipo in ((xs[2], 95, "pre"), (xs[4], 75, "igm"), (xs[5], 80, "igm"), (xs[5], 80, "igd")):
        ang = 0 if tipo != "igd" else 35
        a = np.radians(ang)
        base = (x + np.sin(a) * R * 0.98, 380 - np.cos(a) * R * 0.98, 60)
        fab = hex2rgb("#bdc3c7") if tipo == "pre" else None
        colL = hex2rgb("#f7dc6f") if tipo == "pre" else None
        colfc = hex2rgb("#8e5bb5") if tipo != "igd" else hex2rgb("#f5b041")
        igg_en(e, base, 0.8, ang=ang, fab=None if tipo != "pre" else COL["bcr_h"], colL=colL, colfc=colfc)
    img = e.render()
    fig, ax, P = figura(img, W, H)
    for a, b in zip(xs[:-1], xs[1:]):
        flecha3d(ax, P(a + 75, 470), P(b - 75, 470), "#7f8c8d", lw=1.3)
    for x, t, d, c in ((xs[0], "célula madre", "(CLP: E2A, EBF, Pax5)", GRIS_OSC),
                       (xs[1], "pro-B", "pesada: D–J y luego V–DJ", AZ_OSC),
                       (xs[2], "pre-B grande", "pre-BCR: μ + ligera sustituta\n(VpreB y λ5) → exclusión alélica\ny proliferación (Btk)", AZ_OSC),
                       (xs[3], "pre-B pequeña", "ligera: V–J (primero κ,\nsi falla λ)", AZ_OSC),
                       (xs[4], "B inmadura", "IgM: selección negativa\n(deleción, edición o anergia)", MOR_OSC),
                       (xs[5], "B madura virgen", "IgM + IgD con la misma\nespecificidad: sale al bazo", OCRE)):
        nombre(ax, t, P(x, 540), color=c, fs=6.5)
        rotulo(ax, d, P(x, 630), None, color=GRIS_OSC, fs=5.6)
    rotulo(ax, "ligera sustituta", P(560, 130), P(735, 235), color=OCRE, fs=6)
    rotulo(ax, "IgD", P(1900, 180), P(1840, 250), color=OCRE, fs=6)
    rotulo(ax, "MÉDULA ÓSEA · estroma: CXCL12, SCF e IL-7", P(1000, 40), None, color=NAR_OSC, fs=6.5)
    guardar_fig(fig, "desarrollo_b.png")


# ================================================================== piezas de la presentación de antígeno
RE_COL = hex2rgb("#f5cba7")
GOLGI = hex2rgb("#f9e79f")
ENDO = hex2rgb("#d6eaf8")
CD8C = hex2rgb("#5dade2")


def mhc_pared(e, x, y, clase=1, hacia=-1, pep=True, z=60):
    """MHC clavado en una membrana horizontal (hacia=-1: hacia arriba)."""
    c1 = MHCc
    c2 = hex2rgb("#d4ac0d") if clase == 2 else hex2rgb("#f9e79f")
    columna(e, x, y, 2, c1, hacia=hacia, r=17, z=z)
    columna(e, x + 36, y, 1 if clase == 1 else 2, c2, hacia=hacia, r=15 if clase == 1 else 17, z=z)
    if pep:
        cadena(e, [(x - 8, y + hacia * 70, z + 25), (x + 40, y + hacia * 70, z + 25)], 6, PEP)


def ruta(e, pts, r, color):
    cadena(e, pts, r, color, brillo=0.3)


def celula_grande(e, c, R, color, semilla=0):
    """Célula cortada por la mitad (vista del interior)."""
    e.celula(c, R, color, corte=None, semilla=semilla, bultos=0.03, aplastar=(1.0, 0.75))


# ================================================================== T9-10 · vía del MHC de clase I
def via_mhc1():
    W, H = 2000, 900
    e = Escena(W, H)
    rng = np.random.default_rng(14)
    virus(e, (230, 330, 0), 46, semilla=2)
    cadena(e, [(300, 400, 40), (380, 440, 40), (450, 420, 40), (520, 460, 40)], 7, hex2rgb("#e74c3c"))
    for q in ((530, 440), (548, 448), (545, 470)):
        bola(e, (q[0], q[1], 70), 7, hex2rgb("#58d68d"))
    proteasoma(e, (650, 430, 60), r=30)
    gotas(e, rng, (770, 430), 8, 18, PEP, r=6, z=90)
    e.celula((1150, 560, -200), 230, RE_COL, aplastar=(1.6, 0.55), semilla=3, bultos=0.05)
    for dx in (-10, 12):
        cadena(e, [(900 + dx, 450, 90), (900 + dx, 520, 90)], 8, hex2rgb("#8e44ad"))
    mhc_pared(e, 1100, 470, clase=1, hacia=1, pep=False, z=120)
    bola(e, (1170, 480, 130), 14, hex2rgb("#85c1e9"))
    bola(e, (1210, 490, 130), 12, hex2rgb("#a9cce3"))
    mhc_pared(e, 1320, 470, clase=1, hacia=1, z=120)
    for k in range(3):
        e.celula((1500 + 40 * k, 330 - 25 * k, 30), 60 - 8 * k, GOLGI, aplastar=(1.5, 0.35), semilla=10 + k, bultos=0.02)
    cadena(e, [(0, 120, 60), (2000, 120, 60)], 3, hex2rgb("#e9c98a"))
    plano(e, 120)
    mhc_pared(e, 1650, 120, clase=1, hacia=-1)
    columna(e, 1650, 120 - 175, 1, hex2rgb("#5dade2"), hacia=1, r=1)
    img = e.render()
    fig, ax, P = figura(img, W, H)
    rotulo(ax, "virus que se replica en el citosol", P(200, 600), P(225, 380), color=ROJO_OSC, fs=6)
    rotulo(ax, "proteína marcada con ubiquitina", P(380, 210), P(500, 445), color=VERDE_OSC, fs=6)
    rotulo(ax, "PROTEASOMA (inmunoproteasoma\ncon IFN-γ: LMP2, LMP7)", P(560, 700), P(650, 480), color=OCRE, fs=6)
    rotulo(ax, "péptidos", P(800, 300), P(770, 420), color=ROJO_OSC, fs=6)
    rotulo(ax, "TAP1-TAP2 (gasta ATP)", P(800, 800), P(905, 515), color=MOR_OSC, fs=6)
    rotulo(ax, "RETÍCULO ENDOPLÁSMICO", P(1150, 820), P(1150, 700), color=NAR_OSC, fs=6)
    rotulo(ax, "MHC I vacío en el complejo de carga:\ntapasina, calreticulina, ERp57; ERAP recorta", P(1150, 330), P(1180, 480), color=AZ_OSC, fs=6)
    rotulo(ax, "MHC I + péptido (8-10 aa)", P(1420, 700), P(1340, 545), color=OCRE, fs=6)
    rotulo(ax, "Golgi", P(1720, 420), P(1580, 300), color=OCRE, fs=6)
    rotulo(ax, "membrana: lo ve el T CD8 (CTL)", P(1250, 40), P(1650, 50), color=AZ_OSC, fs=6)
    guardar_fig(fig, "via_mhc1.png")


# ================================================================== T9-10 · vía del MHC de clase II
def via_mhc2():
    W, H = 2000, 900
    e = Escena(W, H)
    rng = np.random.default_rng(15)
    plano(e, 120)
    for x in (180, 300):
        bacteria(e, (x, 60, 0), 40, 18, semilla=x)
    e.celula((320, 330, 20), 80, ENDO, semilla=2, bultos=0.03)
    bacteria(e, (320, 330, 110), 34, 16, semilla=3)
    e.celula((620, 380, 20), 85, hex2rgb("#aed6f1"), semilla=4, bultos=0.03)
    gotas(e, rng, (620, 380), 10, 30, PEP, r=6, z=120)
    e.celula((1150, 640, -190), 220, RE_COL, aplastar=(1.6, 0.5), semilla=5, bultos=0.05)
    mhc_pared(e, 1100, 610, clase=2, hacia=1, pep=False, z=120)
    cadena(e, [(1090, 680, 160), (1160, 680, 160)], 9, hex2rgb("#bdc3c7"))
    e.celula((980, 380, 20), 95, hex2rgb("#a9cce3"), semilla=6, bultos=0.03)
    mhc_pared(e, 950, 330, clase=2, hacia=1, pep=False, z=130)
    cadena(e, [(940, 400, 175), (990, 400, 175)], 7, hex2rgb("#bdc3c7"))
    bola(e, (1040, 430, 170), 15, hex2rgb("#bb8fce"))
    mhc_pared(e, 1350, 120, clase=2, hacia=-1)
    img = e.render()
    fig, ax, P = figura(img, W, H)
    rotulo(ax, "bacteria fagocitada\n(o antígeno captado)", P(120, 470), P(300, 340), color=NAR_OSC, fs=6)
    rotulo(ax, "endosoma que se acidifica:\ncatepsinas → péptidos", P(640, 560), P(640, 450), color=AZ_OSC, fs=6)
    rotulo(ax, "MHC II + cadena invariante (Ii)\nen el RE", P(1300, 840), P(1150, 690), color=NAR_OSC, fs=6)
    rotulo(ax, "queda el CLIP en el surco", P(700, 240), P(965, 400), color=GRIS_OSC, fs=6)
    rotulo(ax, "HLA-DM cambia CLIP\npor el péptido", P(1250, 400), P(1050, 430), color=MOR_OSC, fs=6, ha="left")
    rotulo(ax, "MHC II + péptido (13-18 aa)\nen la membrana: T CD4", P(1650, 260), P(1370, 60), color=OCRE, fs=6)
    rotulo(ax, "APC: DC, macrófago o linfocito B", P(1650, 760), None, color=GRIS_OSC, fs=6.3)
    guardar_fig(fig, "via_mhc2.png")


# ================================================================== T9-10 · presentación cruzada
def cruzada():
    W, H = 2000, 820
    e = Escena(W, H)
    rng = np.random.default_rng(16)
    apoptotica(e, (170, 300, 0), 110, semilla=1)
    for p in ((120, 210), (230, 380), (190, 260)):
        virus(e, (p[0], p[1], 120), 16, semilla=p[0])
    dendritica(e, (760, 420, 0), 190, n=8, largo=330, semilla=2)
    e.celula((660, 360, 220), 60, ENDO, semilla=3, bultos=0.03)
    proteasoma(e, (790, 420, 230), r=26)
    e.celula((880, 500, 220), 55, RE_COL, semilla=4, bultos=0.03)
    con_granulos(e, (1450, 420, 0), 120, COL["T"], hex2rgb("#c0392b"), n=8, semilla=5, nucleo=(15, -15, 40, hex2rgb("#2e6b44")))
    receptores_sup(e, (1450, 420, 0), 120, 5, CD8C, TCRa, desde=150, hasta=210, largo=30, rcab=12)
    linfocito(e, (1820, 220, 0), 60, COL["T"], semilla=6)
    linfocito(e, (1850, 440, 0), 60, COL["T"], semilla=7)
    linfocito(e, (1820, 650, 0), 60, COL["T"], semilla=8)
    img = e.render()
    fig, ax, P = figura(img, W, H)
    flecha3d(ax, P(300, 320), P(560, 360), "#7f8c8d", lw=1.4)
    flecha3d(ax, P(1580, 400), P(1740, 260), "#7f8c8d", lw=1.2)
    flecha3d(ax, P(1580, 430), P(1770, 440), "#7f8c8d", lw=1.2)
    flecha3d(ax, P(1580, 460), P(1740, 620), "#7f8c8d", lw=1.2)
    rotulo(ax, "célula infectada o tumoral\n(o sus restos)", P(170, 520), P(170, 400), color=GRIS_OSC, fs=6)
    rotulo(ax, "1 · la cDC1 la fagocita", P(420, 160), P(560, 340), color=NAR_OSC, fs=6)
    rotulo(ax, "2 · el antígeno sale del\nfagosoma al CITOSOL", P(560, 720), P(660, 400), color=AZ_OSC, fs=6)
    rotulo(ax, "3 · proteasoma", P(830, 160), P(790, 380), color=OCRE, fs=6)
    rotulo(ax, "4 · TAP y carga en el MHC I", P(1000, 700), P(890, 540), color=NAR_OSC, fs=6)
    rotulo(ax, "5 · MHC I + coestimulación\na un T CD8 VIRGEN", P(1160, 120), P(1335, 400), color=AZ_OSC, fs=6)
    rotulo(ax, "6 · prolifera y se hace CTL", P(1700, 780), P(1800, 700), color=VERDE_OSC, fs=6)
    guardar_fig(fig, "cruzada.png")


# ================================================================== T9-10 · estructura del MHC
def mhc_estructura():
    W, H = 2000, 820
    e = Escena(W, H)
    Y = 640
    plano(e, Y, 60, 940)
    plano(e, Y, 1060, 1940)
    # clase I: α1, α2 arriba; α3 y β2m abajo
    bola(e, (470, Y - 40, 60), 30, MHCc * 0.9)
    bola(e, (540, Y - 40, 60), 28, hex2rgb("#f9e79f"))
    cadena(e, [(470, Y - 16, 60), (470, Y + 40, 60)], 6, MHCc)
    for dx, c in ((-40, MHCc), (40, MHCc * 1.05)):
        bola(e, (480 + dx, Y - 110, 60), 34, c)
    cadena(e, [(430, Y - 150, 110), (540, Y - 150, 110)], 7, PEP)
    # clase II: α y β atraviesan
    for x, c in ((1440, MHCc), (1530, hex2rgb("#d4ac0d"))):
        bola(e, (x, Y - 40, 60), 28, c * 0.9)
        bola(e, (x, Y - 110, 60), 34, c)
        cadena(e, [(x, Y - 16, 60), (x, Y + 40, 60)], 6, c)
    cadena(e, [(1380, Y - 150, 110), (1600, Y - 150, 110)], 7, PEP)
    img = e.render()
    fig, ax, P = figura(img, W, H)
    titulo_panel(ax, *P(500, 40), "MHC DE CLASE I (HLA-A, B, C)", AZ_OSC, fs=7)
    titulo_panel(ax, *P(1500, 40), "MHC DE CLASE II (HLA-DR, DP, DQ)", NAR_OSC, fs=7)
    ax.plot([P(1000, 60)[0]] * 2, [P(1000, 60)[1], P(1000, 800)[1]], color="#b9c3d1", lw=1, ls="--")
    rotulo(ax, "α1 y α2 forman el surco CERRADO", P(220, 260), P(440, 500), color=OCRE, fs=6)
    rotulo(ax, "péptido de 8-10 aa\n(sujeto por los extremos)", P(760, 230), P(530, 490), color=ROJO_OSC, fs=6)
    rotulo(ax, "α3 (se une el CD8)", P(220, 700), P(460, 600), color=OCRE, fs=6)
    rotulo(ax, "β2-microglobulina\n(no atraviesa la membrana)", P(800, 720), P(555, 605), color=OCRE, fs=6)
    rotulo(ax, "casi todas las células nucleadas → T CD8", P(500, 120), None, color=GRIS_OSC, fs=6)
    rotulo(ax, "α1 y β1 forman el surco ABIERTO", P(1220, 260), P(1450, 500), color=OCRE, fs=6)
    rotulo(ax, "péptido de 13-18 aa\n(sobresale por los extremos)", P(1800, 240), P(1590, 490), color=ROJO_OSC, fs=6)
    rotulo(ax, "α2 y β2 (al β2 se une el CD4)", P(1500, 720), P(1530, 600), color=OCRE, fs=6)
    rotulo(ax, "las dos cadenas atraviesan\nla membrana", P(1830, 640), P(1545, 670), color=NAR_OSC, fs=6)
    rotulo(ax, "células presentadoras profesionales → T CD4", P(1500, 120), None, color=GRIS_OSC, fs=6)
    guardar_fig(fig, "mhc_estructura.png")


# ================================================================== T11-12 · inicio de las tres vías del complemento
def complemento_vias():
    W, H = 2000, 860
    e = Escena(W, H)
    Y = 620
    plano(e, Y)
    C1Q = hex2rgb("#d35400")
    C3B = hex2rgb("#27ae60")
    MBL = hex2rgb("#8e44ad")
    # clásica: dos IgG sobre la membrana + C1q
    for x in (240, 400):
        igg_en(e, (x, Y - 210, 60), 1.0, ang=180)
    for k, a in enumerate(np.linspace(-60, 60, 6)):
        ar = np.radians(a)
        cadena(e, [(320, Y - 320, 90), (320 + 120 * np.sin(ar), Y - 230 + 30 * abs(np.sin(ar)), 90)], 6, C1Q)
        bola(e, (320 + 125 * np.sin(ar), Y - 222 + 30 * abs(np.sin(ar)), 90), 16, C1Q * 1.1)
    bola(e, (320, Y - 340, 90), 22, hex2rgb("#a04000"))
    # lectinas: MBL sobre manosas
    for x in np.arange(880, 1140, 40):
        bola(e, (x, Y - 22, 70), 10, hex2rgb("#f4d03f"))
    for a in np.linspace(-50, 50, 4):
        ar = np.radians(a)
        cadena(e, [(1010, Y - 230, 90), (1010 + 110 * np.sin(ar), Y - 40, 90)], 6, MBL)
        bola(e, (1010 + 112 * np.sin(ar), Y - 36, 90), 14, MBL * 1.1)
    bola(e, (1010, Y - 250, 90), 20, hex2rgb("#5b2c6f"))
    # alternativa: C3b pegado + Bb
    bola(e, (1650, Y - 34, 70), 26, C3B)
    bola(e, (1690, Y - 80, 70), 20, hex2rgb("#e74c3c"))
    gotas(e, np.random.default_rng(3), (1650, Y - 220), 10, 50, C3B * 0.8, r=8, z=90)
    img = e.render()
    fig, ax, P = figura(img, W, H)
    titulo_panel(ax, *P(320, 40), "VÍA CLÁSICA", AZ_OSC, fs=7)
    titulo_panel(ax, *P(1010, 40), "VÍA DE LAS LECTINAS", MOR_OSC, fs=7)
    titulo_panel(ax, *P(1650, 40), "VÍA ALTERNATIVA", VERDE_OSC, fs=7)
    rotulo(ax, "C1q (con C1r y C1s) se une\na dos IgG o a una IgM", P(320, 130), P(320, 270), color=NAR_OSC, fs=6)
    rotulo(ax, "IgG unidas al microbio", P(120, 470), P(210, 430), color=AZ_OSC, fs=6)
    rotulo(ax, "C1s corta C4 y C2 → C4b2a", P(320, 760), None, color=GRIS_OSC, fs=6)
    rotulo(ax, "MBL o ficolinas (con MASP)", P(1010, 140), P(1010, 360), color=MOR_OSC, fs=6)
    rotulo(ax, "manosa del microbio", P(1200, 520), P(1120, 595), color=OCRE, fs=6, ha="left")
    rotulo(ax, "MASP-2 corta C4 y C2 → C4b2a", P(1010, 760), None, color=GRIS_OSC, fs=6)
    rotulo(ax, "C3 se hidroliza solo en la sangre", P(1650, 170), P(1650, 360), color=VERDE_OSC, fs=6)
    rotulo(ax, "C3b se pega a la superficie", P(1420, 470), P(1630, 580), color=VERDE_OSC, fs=6)
    rotulo(ax, "factor B → Bb (factor D)", P(1880, 470), P(1700, 535), color=ROJO_OSC, fs=6)
    rotulo(ax, "C3bBb (properdina la estabiliza): amplifica", P(1650, 760), None, color=GRIS_OSC, fs=6)
    rotulo(ax, "membrana del microbio", P(1000, 830), None, color=NAR_OSC, fs=6)
    guardar_fig(fig, "complemento_vias.png")


# ================================================================== T13 · citocinas del macrófago
def citocinas_macro():
    W, H = 2000, 900
    e = Escena(W, H)
    rng = np.random.default_rng(17)
    for p in ((140, 300), (220, 380)):
        bacteria(e, (p[0], p[1], 0), 36, 15, semilla=p[0])
    macrofago(e, (560, 450, 0), 150, semilla=1)
    cols = {"TNF": hex2rgb("#e74c3c"), "IL1": hex2rgb("#e67e22"), "IL6": hex2rgb("#f1c40f"),
            "IL12": hex2rgb("#27ae60"), "CXCL8": hex2rgb("#3498db"), "IL10": hex2rgb("#9b59b6")}
    gotas(e, rng, (850, 170), 22, 45, cols["TNF"], r=7, z=120)
    gotas(e, rng, (900, 330), 18, 40, cols["IL1"], r=7, z=120)
    gotas(e, rng, (920, 500), 18, 40, cols["IL6"], r=7, z=120)
    gotas(e, rng, (880, 680), 18, 40, cols["IL12"], r=7, z=120)
    gotas(e, rng, (650, 790), 16, 40, cols["CXCL8"], r=7, z=120)
    gotas(e, rng, (330, 700), 14, 40, cols["IL10"], r=7, z=120)
    cadena(e, [(1150, 130, 0), (1500, 110, 0), (1900, 140, 0)], 24, hex2rgb("#e9a6a0"))
    e.celula((1300, 470, 0), 90, hex2rgb("#a04000"), aplastar=(1.0, 0.85), semilla=2, bultos=0.08)
    con_granulos(e, (1280, 700, 0), 70, COL["nk"], hex2rgb("#c0392b"), n=16, semilla=3, nucleo=(10, -10, 26, hex2rgb("#1f6b62")))
    neutrofilo(e, (900, 830, 0), 45, semilla=4)
    img = e.render()
    fig, ax, P = figura(img, W, H)
    rotulo(ax, "bacterias (PAMP → TLR)", P(150, 170), P(160, 290), color=NAR_OSC, fs=6)
    rotulo(ax, "macrófago activado", P(560, 230), P(560, 320), color=NAR_OSC, fs=6)
    rotulo(ax, "TNF: activa el endotelio; en exceso, shock séptico", P(1500, 40), P(870, 160), color=ROJO_OSC, fs=6)
    rotulo(ax, "endotelio", P(1700, 220), P(1700, 140), color=ROJO_OSC, fs=6)
    rotulo(ax, "IL-1β (necesita caspasa-1): FIEBRE", P(1380, 300), P(930, 330), color=NAR_OSC, fs=6, ha="left")
    rotulo(ax, "hígado: IL-6 → proteínas de fase aguda (PCR)", P(1430, 470), P(1390, 470), color=OCRE, fs=6, ha="left")
    rotulo(ax, "IL-12 → NK y Th1 fabrican IFN-γ", P(1400, 640), P(1340, 680), color=VERDE_OSC, fs=6, ha="left")
    rotulo(ax, "CXCL8 (quimiocina): atrae neutrófilos", P(1000, 870), P(940, 820), color=AZ_OSC, fs=6, ha="left")
    rotulo(ax, "IL-10: frena la inflamación", P(160, 820), P(320, 710), color=MOR_OSC, fs=6)
    guardar_fig(fig, "citocinas_macro.png")


# ================================================================== T13 · vía JAK–STAT
def jak_stat():
    W, H = 2000, 900
    e = Escena(W, H)
    Y = 260
    plano(e, Y)
    JAK = hex2rgb("#e67e22")
    STAT = hex2rgb("#3498db")
    CIT = hex2rgb("#e74c3c")
    # receptor en reposo (izquierda)
    for x in (260, 380):
        columna(e, x, Y, 2, hex2rgb("#82c99a"), r=18)
        cadena(e, [(x, Y - 16, 60), (x, Y + 110, 60)], 6, hex2rgb("#82c99a"))
        bola(e, (x + (-26 if x == 260 else 26), Y + 80, 70), 24, JAK)
    bola(e, (320, Y + 300, 60), 22, STAT)
    # receptor activado (centro)
    bola(e, (850, Y - 100, 80), 28, CIT)
    for x in (820, 880):
        columna(e, x, Y, 2, hex2rgb("#82c99a"), r=18)
        cadena(e, [(x, Y - 16, 60), (x, Y + 110, 60)], 6, hex2rgb("#82c99a"))
        bola(e, (x + (-30 if x == 820 else 30), Y + 80, 70), 24, JAK)
        bola(e, (x + (-10 if x == 820 else 10), Y + 135, 90), 9, ITAM)
    bola(e, (760, Y + 150, 80), 22, STAT)
    bola(e, (940, Y + 150, 80), 22, STAT)
    # dímero de STAT entrando al núcleo
    e.celula((1550, 700, -150), 300, hex2rgb("#d2b4de"), aplastar=(1.3, 0.6), semilla=3, bultos=0.04)
    bola(e, (1180, 470, 80), 22, STAT)
    bola(e, (1220, 470, 80), 22, STAT)
    bola(e, (1480, 640, 120), 22, STAT)
    bola(e, (1520, 640, 120), 22, STAT)
    adn(e, 1380, 1760, 720, z=120, radio=18, paso_hel=140, grosor=0.6, segmentos=[(1580, 1680, hex2rgb("#e74c3c"))])
    bola(e, (1240, 330, 80), 24, hex2rgb("#7f8c8d"))
    img = e.render()
    fig, ax, P = figura(img, W, H)
    flecha3d(ax, P(990, 420), P(1150, 460), "#7f8c8d", lw=1.3)
    flecha3d(ax, P(1260, 500), P(1450, 620), "#7f8c8d", lw=1.3)
    rotulo(ax, "receptor de clase I o II: dos cadenas\nsin actividad cinasa propia", P(320, 60), P(320, 210), color=VERDE_OSC, fs=6)
    rotulo(ax, "JAK unida a cada cadena", P(150, 520), P(234, 340), color=NAR_OSC, fs=6)
    rotulo(ax, "STAT inactivo en el citoplasma", P(320, 640), P(320, 580), color=AZ_OSC, fs=6)
    rotulo(ax, "1 · la citocina junta las cadenas", P(850, 40), P(850, 140), color=ROJO_OSC, fs=6)
    rotulo(ax, "2 · las JAK se fosforilan entre sí\ny fosforilan la cola del receptor", P(560, 470), P(790, 345), color=NAR_OSC, fs=6)
    rotulo(ax, "3 · los STAT se anclan, se fosforilan,\nse sueltan y se emparejan", P(960, 620), P(1200, 490), color=AZ_OSC, fs=6)
    rotulo(ax, "4 · en el NÚCLEO encienden los genes de respuesta", P(1550, 860), P(1630, 725), color=MOR_OSC, fs=6)
    rotulo(ax, "FRENO: SOCS apaga a las JAK", P(1450, 420), P(1255, 340), color=GRIS_OSC, fs=6, ha="left")
    guardar_fig(fig, "jak_stat.png")


# ================================================================== T13 · propiedades de las citocinas
def propiedades():
    W, H = 2000, 900
    e = Escena(W, H)
    rng = np.random.default_rng(18)
    IL4 = hex2rgb("#27ae60")
    IL13 = hex2rgb("#16a085")
    IFG = hex2rgb("#e74c3c")
    # pleiotropía: un Th2 con IL-4 actuando sobre B y macrófago
    linfocito(e, (230, 230, 0), 70, hex2rgb("#7fb2e5"), semilla=1)
    gotas(e, rng, (380, 230), 18, 40, IL4, r=7, z=100)
    linfocito(e, (600, 120, 0), 60, COL["B"], semilla=2)
    macrofago(e, (600, 340, 0), 60, semilla=3)
    # redundancia: IL-4 e IL-13 sobre un B
    linfocito(e, (1200, 140, 0), 60, hex2rgb("#7fb2e5"), semilla=4)
    linfocito(e, (1200, 330, 0), 60, hex2rgb("#7fb2e5"), semilla=5)
    gotas(e, rng, (1340, 150), 12, 30, IL4, r=7, z=100)
    gotas(e, rng, (1340, 320), 12, 30, IL13, r=7, z=100)
    linfocito(e, (1600, 230, 0), 70, COL["B"], semilla=6)
    # sinergia / antagonismo
    linfocito(e, (230, 650, 0), 65, COL["T"], semilla=7)
    gotas(e, rng, (380, 640), 14, 35, IFG, r=7, z=100)
    linfocito(e, (560, 660, 0), 65, hex2rgb("#7fb2e5"), semilla=8)
    # autocrina / paracrina / endocrina
    linfocito(e, (1150, 650, 0), 60, COL["T"], semilla=9)
    gotas(e, rng, (1150, 560), 10, 25, hex2rgb("#f1c40f"), r=6, z=100)
    linfocito(e, (1350, 650, 0), 55, COL["T"], semilla=10)
    cadena(e, [(1480, 760, 0), (1900, 760, 0)], 22, hex2rgb("#e9a6a0"))
    gotas(e, rng, (1650, 760), 10, 40, hex2rgb("#e67e22"), r=6, z=100)
    e.celula((1820, 560, 0), 75, hex2rgb("#a04000"), aplastar=(1.0, 0.85), semilla=11, bultos=0.08)
    img = e.render()
    fig, ax, P = figura(img, W, H)
    ax.plot([P(1000, 40)[0]] * 2, [P(1000, 40)[1], P(1000, 860)[1]], color="#b9c3d1", lw=1, ls="--")
    ax.plot([P(40, 470)[0], P(1960, 470)[0]], [P(0, 470)[1]] * 2, color="#b9c3d1", lw=1, ls="--")
    titulo_panel(ax, *P(420, 30), "PLEIOTROPÍA: una citocina, muchos efectos", VERDE_OSC, fs=6.5)
    rotulo(ax, "IL-4", P(380, 330), P(380, 260), color=VERDE_OSC, fs=6)
    rotulo(ax, "B: cambio a IgE", P(780, 110), P(665, 120), color=AZ_OSC, fs=6, ha="left")
    rotulo(ax, "macrófago: activación M2", P(700, 420), P(640, 380), color=NAR_OSC, fs=6, ha="left")
    titulo_panel(ax, *P(1450, 30), "REDUNDANCIA: varias citocinas, el mismo efecto", AZ_OSC, fs=6.5)
    rotulo(ax, "IL-4", P(1380, 70), P(1345, 140), color=VERDE_OSC, fs=6)
    rotulo(ax, "IL-13", P(1380, 420), P(1345, 330), color=TEAL_OSC, fs=6)
    rotulo(ax, "B: cambio a IgE", P(1780, 340), P(1650, 280), color=AZ_OSC, fs=6)
    titulo_panel(ax, *P(420, 500), "ANTAGONISMO (y SINERGIA)", ROJO_OSC, fs=6.5)
    rotulo(ax, "Th1: IFN-γ", P(230, 800), P(230, 720), color=VERDE_OSC, fs=6)
    rotulo(ax, "frena al Th2 (y la IL-4 al Th1)", P(620, 800), P(570, 730), color=ROJO_OSC, fs=6)
    titulo_panel(ax, *P(1450, 500), "AUTOCRINA · PARACRINA · ENDOCRINA", MOR_OSC, fs=6.5)
    rotulo(ax, "autocrina:\nIL-2 sobre sí mismo", P(1080, 800), P(1140, 710), color=OCRE, fs=6)
    rotulo(ax, "paracrina: célula vecina", P(1330, 560), P(1350, 600), color=VERDE_OSC, fs=6)
    rotulo(ax, "endocrina: por la sangre\n(IL-6 al hígado)", P(1720, 860), P(1650, 770), color=NAR_OSC, fs=6)
    guardar_fig(fig, "propiedades.png")


# ================================================================== T13 · receptor de la IL-2 y X-SCID
def il2r():
    W, H = 2000, 860
    e = Escena(W, H)
    Y = 520
    plano(e, Y)
    IL2 = hex2rgb("#f1c40f")
    A, B, G = hex2rgb("#e74c3c"), hex2rgb("#3498db"), hex2rgb("#27ae60")
    # baja afinidad (βγ) en T en reposo
    for x, c in ((300, B), (360, G)):
        columna(e, x, Y, 2, c, r=17)
        cola(e, x, Y, 100, c)
    bola(e, (330, Y - 160, 80), 20, IL2)
    # alta afinidad (αβγ) tras activarse
    columna(e, 860, Y, 3, A, r=15)
    cola(e, 860, Y, 40, A)
    for x, c in ((920, B), (980, G)):
        columna(e, x, Y, 2, c, r=17)
        cola(e, x, Y, 100, c)
    bola(e, (920, Y - 105, 90), 22, IL2)
    bola(e, (900, Y + 140, 70), 20, hex2rgb("#e67e22"))
    bola(e, (1000, Y + 140, 70), 20, hex2rgb("#e67e22"))
    # X-SCID: γc defectuosa
    for x, c in ((1500, B), (1560, hex2rgb("#7f8c8d"))):
        columna(e, x, Y, 2 if c is B else 1, c, r=17)
        cola(e, x, Y, 100 if c is B else 30, c)
    bola(e, (1530, Y - 220, 80), 20, IL2)
    img = e.render()
    fig, ax, P = figura(img, W, H)
    titulo_panel(ax, *P(330, 40), "AFINIDAD INTERMEDIA (βγ)", AZ_OSC, fs=7)
    titulo_panel(ax, *P(920, 40), "ALTA AFINIDAD (αβγ)", ROJO_OSC, fs=7)
    titulo_panel(ax, *P(1550, 40), "X-SCID: falla la cadena γc", GRIS_OSC, fs=7)
    rotulo(ax, "IL-2", P(200, 300), P(315, 360), color=OCRE, fs=6)
    rotulo(ax, "β (CD122)", P(150, 470), P(285, 470), color=AZ_OSC, fs=6)
    rotulo(ax, "γc (CD132)", P(500, 470), P(375, 470), color=VERDE_OSC, fs=6)
    rotulo(ax, "T en reposo y NK", P(330, 760), None, color=GRIS_OSC, fs=6)
    rotulo(ax, "α (CD25): solo al activarse\n(NFAT, NF-κB y AP-1); captura la IL-2", P(650, 250), P(855, 460), color=ROJO_OSC, fs=6)
    rotulo(ax, "JAK1 y JAK3 → STAT5:\nproliferación clonal", P(1180, 690), P(1012, 660), color=NAR_OSC, fs=6, ha="left")
    rotulo(ax, "también las Treg (mucho CD25)", P(920, 760), None, color=GRIS_OSC, fs=6)
    rotulo(ax, "γc mutada (cromosoma X)", P(1780, 400), P(1575, 480), color=GRIS_OSC, fs=6)
    rotulo(ax, "sin señal de IL-2, IL-4, IL-7, IL-9,\nIL-15 ni IL-21: no hay T ni NK", P(1550, 700), None, color=ROJO_OSC, fs=6)
    guardar_fig(fig, "il2r.png")


if __name__ == "__main__":
    nombres = sys.argv[1:] or [n for n, f in list(globals().items())
                               if callable(f) and getattr(f, "__module__", "") == "__main__" and f.__code__.co_argcount == 0
                               and n not in ("main",)]
    for n in nombres:
        print("·", n, flush=True)
        globals()[n]()
