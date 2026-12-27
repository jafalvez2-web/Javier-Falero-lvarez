"""Dibujos 3D (realistas, sin leyendas) del Tema 22 · Regulación de la respuesta inmunitaria (II): células y sistemas.
Uso: python3 t22_3d.py [nombre_funcion ...]"""
import os
import sys

import numpy as np
from matplotlib.patches import Polygon, Circle, Ellipse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import lienzo, guardar, titulo_panel, GRIS_OSC  # noqa
from realista import Escena, hex2rgb, poner  # noqa
from escenas import (COL, rotulo, nombre, Lienzo, linfocito, plasmatica, con_granulos, macrofago,  # noqa
                     flecha3d, apoptotica, dendritica, poner_igg)
from t18_3d import gotas, cadena, membrana_curva, fondos  # noqa

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.join(RAIZ, "inmunologia", "herramientas", "fuentes", "fig_T22")
os.makedirs(OUT, exist_ok=True)

AZ_OSC, VERDE_OSC, ROJO_OSC, MOR_OSC = "#2a4f91", "#256b3d", "#8e2f1f", "#5b3a85"
NAR_OSC, TEAL_OSC, ROSA_OSC, OCRE = "#a0561a", "#1f6b62", "#a8326a", "#9a7d12"
LUZ_BG, DENTRO_BG = "#edf4fb", "#fdf5ea"

TREG = COL["treg"]
TEFF = COL["T"]
B7 = hex2rgb("#e67e22")
IL2 = hex2rgb("#f1c40f")
IL10 = hex2rgb("#5dade2")
TGFB = hex2rgb("#7dcea0")
GRANZ = hex2rgb("#c0392b")
ADENO = hex2rgb("#a569bd")
MTEC = hex2rgb("#e9c6a8")
TIMO = hex2rgb("#e7a0a8")
GRASA = hex2rgb("#f6dc8b")
CASP = hex2rgb("#8e44ad")
MITO = hex2rgb("#e59866")
CITC = hex2rgb("#c0392b")
INKT = hex2rgb("#7fb3d5")
CORT = hex2rgb("#f5b041")


def guardar_fig(fig, nombre_png):
    guardar(fig, os.path.join(OUT, nombre_png))


def bola(e, c, r, color, brillo=0.35):
    e.esferas(np.array([c], float), r, color, brillo=brillo)


def puente(e, a, b, ca, cb, r=6, cab=12):
    """Par receptor–ligando entre dos células: cadena de a hacia el medio (color ca) y de b al medio (cb)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    m = (a + b) / 2
    d = (b - a) / np.linalg.norm(b - a)
    cadena(e, [a, m - d * cab], r, ca)
    bola(e, m - d * cab * 0.6, cab, ca)
    cadena(e, [b, m + d * cab], r, cb)
    bola(e, m + d * cab * 0.6, cab, cb)


def lobulos(e, c, rx, ry, color, n=160, semilla=0, grasa=0.0, r=(16, 26)):
    """Órgano lobulado (timo): nube de esferas dentro de un elipsoide; grasa = fracción de glóbulos amarillos."""
    rng = np.random.default_rng(semilla)
    pts, cols, rads = [], [], []
    while len(pts) < n:
        u = rng.uniform(-1, 1, 3)
        if np.sum(u ** 2) > 1:
            continue
        pts.append(np.asarray(c, float) + u * [rx, ry, min(rx, ry) * 0.6])
        g = rng.random() < grasa
        cols.append(GRASA if g else color * rng.uniform(0.9, 1.05))
        rads.append(rng.uniform(*r) * (1.3 if g else 1))
    for p, col, rr in zip(pts, cols, rads):
        bola(e, p, rr, np.clip(col, 0, 1), brillo=0.3)


# ================================================================== 01 tolerancia central y periférica
def tolerancia():
    W, H = 2000, 820
    e = Escena(W, H)
    # TIMO: mTEC con AIRE presentando a timocitos
    e.celula((430, 450, -40), 170, MTEC, aplastar=(1.25, 0.9), corte="arriba-derecha",
             nucleo=(20, -15, 70, hex2rgb("#c39bd3")), citoplasma=hex2rgb("#f6e3d3"), semilla=1, bultos=0.06)
    linfocito(e, (200, 230, 0), 62, TEFF, semilla=2)
    apoptotica(e, (700, 250, 0), 80, semilla=3)
    linfocito(e, (720, 640, 0), 66, TREG, semilla=4)
    linfocito(e, (170, 660, 0), 55, hex2rgb("#b9c3bf"), semilla=5)
    # PERIFERIA: anergia, supresión, deleción
    dendritica(e, (1120, 520, 0), 85, semilla=6, n=6)
    linfocito(e, (1270, 360, 0), 70, hex2rgb("#a9b8ad"), semilla=7)
    linfocito(e, (1520, 330, 0), 70, TREG, semilla=8)
    linfocito(e, (1640, 520, 0), 70, TEFF, semilla=9)
    gotas(e, np.random.default_rng(1), (1580, 430), 10, 30, IL10, r=7, z=120)
    apoptotica(e, (1850, 330, 0), 85, semilla=10)
    img = e.render()

    fig, ax = lienzo(100, 41)
    ext = poner(ax, img, 50, 20.5, 100)
    P = Lienzo(ext, W, H)
    ax.plot([P(950, 40)[0]] * 2, [P(950, 40)[1], P(950, 790)[1]], color="#b9c3d1", lw=1, ls="--")
    titulo_panel(ax, *P(450, 40), "CENTRAL (timo y médula ósea)", AZ_OSC, fs=7)
    titulo_panel(ax, *P(1480, 40), "PERIFÉRICA (linfocitos maduros)", ROJO_OSC, fs=7)
    rotulo(ax, "célula epitelial medular (mTEC)", P(420, 760), P(380, 590), color=NAR_OSC, fs=5.8)
    rotulo(ax, "AIRE: expresa antígenos\nde otros tejidos", P(450, 120), P(450, 430), color=MOR_OSC, fs=5.8)
    rotulo(ax, "reconoce lo propio con fuerza:\nSELECCIÓN NEGATIVA (apoptosis)", P(790, 110), P(710, 230), color=GRIS_OSC,
           fs=5.8)
    rotulo(ax, "afinidad adecuada: sobrevive\n(SELECCIÓN POSITIVA)", P(140, 110), P(200, 180), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "tTreg FOXP3⁺", P(830, 770), P(740, 690), color=ROSA_OSC, fs=5.8)
    rotulo(ax, "sin señal: muerte\npor negligencia", P(150, 790), P(170, 710), color=GRIS_OSC, fs=5.8)
    rotulo(ax, "ANERGIA: antígeno sin\ncoestimulación", P(1150, 160), P(1250, 310), color=GRIS_OSC, fs=5.8)
    rotulo(ax, "DC sin B7", P(1100, 690), P(1120, 600), color=NAR_OSC, fs=5.8)
    rotulo(ax, "SUPRESIÓN por Treg", P(1520, 160), P(1520, 270), color=ROSA_OSC, fs=5.8)
    rotulo(ax, "T efector frenado", P(1660, 690), P(1650, 590), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "DELECIÓN (apoptosis)", P(1850, 160), P(1850, 260), color=GRIS_OSC, fs=5.8)
    guardar_fig(fig, "01_tolerancia.png")


# ================================================================== 02 mecanismos de supresión de las Treg
def treg_mecanismos():
    W, H = 2000, 1000
    e = Escena(W, H)
    rng = np.random.default_rng(2)
    c = np.array([1000, 500, 0])
    R = 125
    linfocito(e, tuple(c), R, TREG, semilla=1)
    for a in np.radians(np.linspace(-60, 60, 9)):   # CD25 (amarillo) en la cara derecha
        bola(e, c + [(R + 6) * np.cos(a), -(R + 6) * np.sin(a), 70], 9, IL2 * 0.85)
    # 1 citocinas inhibidoras
    gotas(e, rng, (720, 210), 12, 45, IL10, r=8, z=120)
    gotas(e, rng, (820, 160), 10, 35, TGFB, r=8, z=120)
    macrofago(e, (520, 150, 0), 85, semilla=3)
    # 2 citólisis
    linfocito(e, (1450, 170, 0), 80, TEFF, semilla=4)
    for t in np.linspace(0, 1, 7):
        bola(e, c + (np.array([1450, 170, 0]) - c) * (0.25 + 0.5 * t) + [0, 0, 120], 7, GRANZ, brillo=0.45)
    # 3 IL-2 y adenosina
    gotas(e, rng, (1400, 560), 14, 50, IL2, r=7, z=120)
    for k, (x, y) in enumerate([(1700, 470), (1820, 640), (1640, 720)]):
        linfocito(e, (x, y, 0), 62, TEFF * 0.9 + 0.05, semilla=10 + k)
    gotas(e, rng, (1450, 800), 8, 40, ADENO, r=7, z=120)
    # 4 CTLA-4 frente a la DC y 5 LAG-3
    dendritica(e, (430, 640, 0), 130, semilla=5, n=7)
    puente(e, c + [-R + 4, 30, 40], (560, 600, 40), hex2rgb("#8e44ad"), B7)
    puente(e, c + [-R + 10, 90, 40], (565, 690, 40), hex2rgb("#16a085"), COL["mhc"])
    for k in range(4):
        bola(e, (820 - 40 * k, 760 + 30 * k, 80), 8, B7 * 0.6 + 0.3)
    linfocito(e, (300, 900, 0), 58, TEFF, semilla=6)
    img = e.render()

    fig, ax = lienzo(100, 50)
    ext = poner(ax, img, 50, 25, 100)
    P = Lienzo(ext, W, H)
    nombre(ax, "Treg\nCD4⁺ CD25⁺ FOXP3⁺", P(1000, 500), color="#7b1f3a", fs=7)
    rotulo(ax, "1 · CITOCINAS: IL-10, TGF-β (e IL-35)\nfrenan macrófagos, DC y efectores", P(760, 40), P(760, 190),
           color="#2471a3", fs=5.8)
    rotulo(ax, "macrófago", P(330, 70), P(470, 120), color=NAR_OSC, fs=5.8)
    rotulo(ax, "2 · CITÓLISIS: granzimas\ny perforina", P(1700, 90), P(1290, 260), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "T efector", P(1620, 230), P(1520, 200), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "CD25: la Treg capta la IL-2", P(1280, 330), P(1125, 420), color=OCRE, fs=5.8)
    rotulo(ax, "3 · DISRUPCIÓN METABÓLICA: sin IL-2\nlos efectores no proliferan", P(1720, 900), P(1740, 690),
           color=VERDE_OSC, fs=5.8)
    rotulo(ax, "IL-2", P(1300, 680), P(1400, 580), color=OCRE, fs=5.8)
    rotulo(ax, "CD39/CD73 → adenosina\n(receptor A2A del efector)", P(1250, 940), P(1440, 800), color=MOR_OSC,
           fs=5.8)
    rotulo(ax, "4 · CTLA-4 quita CD80/CD86\na la DC e induce IDO", P(700, 420), P(750, 545), color=MOR_OSC, fs=5.8)
    rotulo(ax, "5 · LAG-3 se une al MHC-II:\nla DC no madura", P(800, 950), P(770, 600), color=TEAL_OSC, fs=5.8)
    rotulo(ax, "DC tolerogénica", P(150, 470), P(360, 590), color=NAR_OSC, fs=5.8)
    rotulo(ax, "IDO: consume triptófano\n(quinurenina) → ↓ proliferación", P(210, 780), P(260, 880), color=GRIS_OSC,
           fs=5.8)
    guardar_fig(fig, "02_treg_mecanismos.png")


# ================================================================== 03 Tfh y Tfr en el centro germinal
def tfh_tfr():
    W, H = 1900, 860
    e = Escena(W, H)
    rng = np.random.default_rng(3)
    B = np.array([900, 540, 0])
    linfocito(e, tuple(B), 120, COL["B"], semilla=1)
    TFH = np.array([560, 330, 0])
    linfocito(e, tuple(TFH), 95, TEFF, semilla=2)
    puente(e, TFH + [70, 60, 40], B + [-95, -70, 40], COL["cd40l"], COL["cd40"])
    gotas(e, rng, (720, 520), 10, 30, hex2rgb("#58d68d"), r=7, z=130)
    TFR = np.array([1260, 300, 0])
    linfocito(e, tuple(TFR), 95, TREG, semilla=3)
    puente(e, TFR + [-80, 50, 40], B + [85, -85, 40], hex2rgb("#8e44ad"), B7)
    linfocito(e, (330, 680, 0), 75, hex2rgb("#5fb3a6"), semilla=4)
    plasmatica(e, (1450, 690, 0), 90, semilla=5)
    for k, a in enumerate((20, 60, 100)):
        poner_igg(e, (1620 + 60 * k, 520 - 30 * (k % 2), 80), 0.32, ang=a)
    img = e.render()

    fig, ax = lienzo(100, 45)
    ext = poner(ax, img, 50, 22.5, 100)
    P = Lienzo(ext, W, H)
    X, Y = P(950, 470)
    x2, _ = P(1750, 470)
    _, y2 = P(950, 60)
    ax.add_patch(Ellipse((X, Y), (x2 - X) * 2, (y2 - Y) * 2, fc="#eef3fb", ec="#b9c8e3", lw=1, ls="--", zorder=0.2))
    nombre(ax, "CENTRO GERMINAL", P(950, 60), color=AZ_OSC, fs=6.4)
    rotulo(ax, "Tfh: ayuda al B", P(330, 170), P(500, 260), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "CD40L–CD40", P(560, 560), P(700, 450), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "IL-21", P(640, 650), P(720, 540), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "linfocito B: selección, expansión\ny maduración de afinidad", P(880, 790), P(890, 650), color=AZ_OSC,
           fs=5.8)
    rotulo(ax, "Tfr: FOXP3, CXCR5 y Bcl-6", P(1500, 140), P(1320, 230), color=ROSA_OSC, fs=5.8)
    rotulo(ax, "CTLA-4: limita la ayuda\ny la respuesta B", P(1260, 470), P(1110, 410), color=MOR_OSC, fs=5.8)
    rotulo(ax, "CD8⁺ reguladores restringidos\npor Qa-1 (ratón; en estudio)", P(300, 840), P(330, 750), color=TEAL_OSC,
           fs=5.8)
    rotulo(ax, "anticuerpos protectores", P(1720, 380), P(1680, 490), color=NAR_OSC, fs=5.8)
    rotulo(ax, "plasmática", P(1620, 820), P(1500, 760), color=MOR_OSC, fs=5.8)
    guardar_fig(fig, "03_tfh_tfr.png")


# ================================================================== 04 iNKT
def inkt():
    W, H = 1900, 860
    e = Escena(W, H)
    rng = np.random.default_rng(4)
    dendritica(e, (420, 470, 0), 140, semilla=1, n=7)
    N = np.array([950, 430, 0])
    linfocito(e, tuple(N), 115, INKT, semilla=2)
    # CD1d + lípido ↔ TCR invariante
    a, b = np.array([555, 420, 60]), N + [-112, -10, 60]
    m = (a + b) / 2
    cadena(e, [a, m - [14, 0, 0]], 7, COL["mhc"])
    bola(e, m - [10, 0, 0], 15, COL["mhc"])
    cadena(e, [m - [10, 14, 10], m - [10, 34, 10]], 3.2, hex2rgb("#c0392b"))
    cadena(e, [m - [16, 14, 10], m - [22, 34, 10]], 3.2, hex2rgb("#c0392b"))
    cadena(e, [b, m + [14, 0, 0]], 7, COL["tcr"])
    bola(e, m + [10, 0, 0], 15, COL["tcr"])
    puente(e, (540, 540, 60), N + [-100, 70, 60], COL["cd40"], COL["cd40l"])
    # salidas
    con_granulos(e, (1500, 200, 0), 85, COL["nk"], hex2rgb("#c0392b"), n=20, semilla=3,
                 nucleo=(12, -12, 28, hex2rgb("#2a7f78")))
    gotas(e, rng, (1230, 300), 10, 40, IL10, r=7, z=130)
    linfocito(e, (1520, 650, 0), 85, COL["B"], semilla=4)
    gotas(e, rng, (1240, 560), 8, 35, hex2rgb("#f39c12"), r=7, z=130)
    linfocito(e, (1220, 790, 0), 62, TEFF, semilla=5)
    linfocito(e, (1780, 430, 0), 62, TREG, semilla=6)
    gotas(e, rng, (600, 250), 7, 30, hex2rgb("#58d68d"), r=7, z=130)
    img = e.render()

    fig, ax = lienzo(100, 45)
    ext = poner(ax, img, 50, 22.5, 100)
    P = Lienzo(ext, W, H)
    rotulo(ax, "DC", P(200, 240), P(330, 380), color=NAR_OSC, fs=5.8)
    rotulo(ax, "CD1d presenta un LÍPIDO", P(470, 120), P(*(m[:2] - [12, 30])), color=OCRE, fs=5.8)
    rotulo(ax, "TCR INVARIANTE (Vα14/Vα24)", P(900, 130), P(*(m[:2] + [12, -10])), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "CD40L–CD40: la DC madura\ny produce más IL-12", P(500, 780), P(690, 510), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "IL-12", P(700, 190), P(610, 240), color=VERDE_OSC, fs=5.8)
    nombre(ax, "iNKT (NKT tipo I)\nfenotipo híbrido T + NK", P(950, 430), color="#1b4f72", fs=6.4)
    rotulo(ax, "IFN-γ rápido", P(1100, 180), P(1220, 290), color="#2471a3", fs=5.8)
    rotulo(ax, "NK: más activación y citotoxicidad", P(1600, 60), P(1520, 130), color=TEAL_OSC, fs=5.8)
    rotulo(ax, "IL-4 y CD40L", P(1300, 470), P(1250, 550), color=NAR_OSC, fs=5.8)
    rotulo(ax, "B: más anticuerpos", P(1700, 800), P(1560, 710), color=AZ_OSC, fs=5.8)
    rotulo(ax, "T convencionales", P(1000, 830), P(1170, 800), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "las Treg limitan a las iNKT", P(1700, 300), P(1780, 370), color=ROSA_OSC, fs=5.8)
    guardar_fig(fig, "04_inkt.png")


# ================================================================== 05 apoptosis de linfocitos
def apoptosis():
    W, H = 2000, 1000
    e = Escena(W, H)
    rng = np.random.default_rng(5)
    yM = 230
    f = lambda x: yM + 10 * np.sin(x / 200)
    membrana_curva(e, f, 0, 1450, z=40)
    # extrínseca: FasL (T activado) – Fas trimérico – FADD – caspasa 8
    e.celula((330, -60, -80), 190, TEFF, semilla=1, bultos=0.05)
    for dx in (-26, 0, 26):
        x = 330 + dx
        cadena(e, [(x, f(x) - 70, 60), (x, f(x) + 60, 60)], 7, hex2rgb("#2e86c1"))
        bola(e, (x, f(x) - 95, 70), 13, hex2rgb("#d35454"))
        bola(e, (x, f(x) + 85, 80), 15, hex2rgb("#5dade2"))
        bola(e, (x, f(x) + 120, 85), 16, CASP * 0.8 + 0.2)
    bola(e, (520, 470, 90), 24, CASP)
    # intrínseca: mitocondria con BAX/BAK, citocromo c y apoptosoma
    e.celula((1050, 470, -20), 150, MITO, aplastar=(1.9, 0.8), semilla=2, bultos=0.04)
    for x in (930, 1050, 1170):
        for a in np.linspace(0, 2 * np.pi, 8, endpoint=False):
            bola(e, (x + 12 * np.cos(a), 370 + 5 * np.sin(a), 140), 5, hex2rgb("#7d3c98"))
    for k in range(14):
        bola(e, (1000 + rng.normal(0, 120), 300 - rng.uniform(0, 60), 160), 6, CITC, brillo=0.5)
    bola(e, (820, 300, 140), 10, hex2rgb("#2ecc71"))
    ac = np.array([1300, 690, 100])
    for a in np.linspace(0, 2 * np.pi, 7, endpoint=False):
        cadena(e, [ac, ac + [60 * np.cos(a), 60 * np.sin(a), 0]], 6, hex2rgb("#85c1e9"))
        bola(e, ac + [64 * np.cos(a), 64 * np.sin(a), 0], 15, hex2rgb("#3498db"))
    bola(e, ac + [0, 0, 20], 22, CASP)
    # convergencia: caspasas 3/7 y núcleo que se fragmenta
    for k, x in enumerate((780, 840, 900)):
        bola(e, (x, 820 + 15 * (k % 2), 100), 22, hex2rgb("#6c3483"))
    for k in range(6):
        bola(e, (380 + rng.normal(0, 50), 820 + rng.normal(0, 40), 40), rng.uniform(25, 40), hex2rgb("#a587c4"))
    # eferocitosis
    macrofago(e, (1760, 560, 0), 170, semilla=3)
    apoptotica(e, (1730, 300, 60), 90, semilla=4)
    for a in np.radians(np.linspace(0, 360, 12, endpoint=False)):
        bola(e, (1730 + 52 * np.cos(a), 300 + 40 * np.sin(a), 120), 6, hex2rgb("#e74c3c"))
    img = e.render()

    fig, ax = lienzo(100, 50)
    ext = poner(ax, img, 50, 25, 100)
    P = Lienzo(ext, W, H)
    fondos(ax, P, f, W, H, x1=1450, fuera=LUZ_BG, dentro=DENTRO_BG)
    ax.plot([P(1500, 30)[0]] * 2, [P(1500, 30)[1], P(1500, 970)[1]], color="#b9c3d1", lw=1, ls="--")
    titulo_panel(ax, *P(1760, 40), "EFEROCITOSIS", TEAL_OSC, fs=7)
    rotulo(ax, "T activado con FasL", P(640, 60), P(470, 90), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "EXTRÍNSECA: Fas (CD95)", P(160, 340), P(300, 260), color=AZ_OSC, fs=5.8)
    rotulo(ax, "FADD", P(130, 420), P(300, f(300) + 85), color="#2471a3", fs=5.8)
    rotulo(ax, "procaspasa-8 (DISC)", P(150, 520), P(300, f(300) + 120), color=MOR_OSC, fs=5.8)
    rotulo(ax, "caspasa-8", P(560, 600), P(525, 495), color=MOR_OSC, fs=5.8)
    rotulo(ax, "INTRÍNSECA: BIM (sin señales\nde supervivencia)", P(650, 220), P(815, 295), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "BAX/BAK abren poros", P(1300, 300), P(1175, 365), color=MOR_OSC, fs=5.8)
    rotulo(ax, "citocromo c", P(1250, 170), P(1080, 280), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "mitocondria", P(1180, 590), P(1120, 520), color=NAR_OSC, fs=5.8)
    rotulo(ax, "apoptosoma: citocromo c +\nApaf-1 → caspasa-9", P(1300, 880), P(1300, 760), color="#2471a3", fs=5.8)
    rotulo(ax, "caspasas 3/7 EJECUTORAS", P(1000, 930), P(860, 840), color=MOR_OSC, fs=5.8)
    rotulo(ax, "núcleo fragmentado", P(260, 960), P(370, 870), color=MOR_OSC, fs=5.8)
    rotulo(ax, "fosfatidilserina expuesta:\n«cómeme»", P(1760, 130), P(1690, 270), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "macrófago: retira el cuerpo\napoptótico sin inflamación", P(1760, 900), P(1760, 700), color=NAR_OSC,
           fs=5.8)
    guardar_fig(fig, "05_apoptosis.png")


# ================================================================== 06 eje HPA y glucocorticoides
def hpa():
    W, H = 2000, 980
    e = Escena(W, H)
    rng = np.random.default_rng(6)
    e.celula((380, 190, -40), 170, hex2rgb("#e8b4b8"), aplastar=(1.35, 0.85), semilla=1, bultos=0.16,
             escala_ruido=12)
    bola(e, (470, 360, 40), 28, hex2rgb("#d98880"))
    cadena(e, [(450, 300, 30), (470, 340, 40)], 8, hex2rgb("#d98880"))
    e.celula((760, 700, -20), 85, hex2rgb("#a93226"), aplastar=(0.75, 1.25), semilla=2, bultos=0.04)
    e.celula((790, 590, 20), 50, hex2rgb("#f4d03f"), aplastar=(1.3, 0.6), semilla=3, bultos=0.08)
    macrofago(e, (250, 760, 0), 110, semilla=4)
    gotas(e, rng, (260, 540), 12, 45, hex2rgb("#e74c3c"), r=8, z=120)
    gotas(e, rng, (560, 760), 10, 40, CORT, r=8, z=120)
    # célula diana cortada con GR
    e.celula((1450, 540, -60), 360, hex2rgb("#f3d9c8"), corte="arriba-derecha",
             nucleo=(90, -60, 150, hex2rgb("#b39ddb")), citoplasma=hex2rgb("#fbeee6"), semilla=5)
    for k in range(10):
        bola(e, (1180 + rng.uniform(0, 120), 260 + rng.uniform(0, 80), 330), 8, CORT, brillo=0.5)
    for (x, y) in ((1640, 330), (1690, 420)):
        bola(e, (x, y, 360), 17, hex2rgb("#2e86c1"))
        bola(e, (x + 22, y - 10, 375), 8, CORT, brillo=0.5)
    for (x, y) in ((1560, 470), (1585, 480)):
        bola(e, (x, y, 380), 16, hex2rgb("#2e86c1"))
    bola(e, (1470, 470, 360), 16, hex2rgb("#27ae60"))
    bola(e, (1495, 455, 370), 14, hex2rgb("#58d68d"))
    img = e.render()

    fig, ax = lienzo(100, 49)
    ext = poner(ax, img, 50, 24.5, 100)
    P = Lienzo(ext, W, H)
    ax.plot([P(1000, 30)[0]] * 2, [P(1000, 30)[1], P(1000, 950)[1]], color="#b9c3d1", lw=1, ls="--")
    titulo_panel(ax, *P(500, 30), "EL CIRCUITO DE IDA Y VUELTA", AZ_OSC, fs=7)
    titulo_panel(ax, *P(1500, 30), "EL CORTISOL EN LA CÉLULA", NAR_OSC, fs=7)
    flecha3d(ax, P(250, 620), P(290, 400), "#c0392b", lw=1.6)
    flecha3d(ax, P(520, 380), P(700, 560), GRIS_OSC, lw=1.6)
    flecha3d(ax, P(670, 760), P(380, 780), "#d68910", lw=1.6)
    rotulo(ax, "IL-1, IL-6 y TNF informan al cerebro\n(PGE₂ → fiebre; cambios de conducta)", P(600, 520), P(290, 520),
           color=ROJO_OSC, fs=5.8)
    rotulo(ax, "cerebro (hipotálamo): CRH y AVP", P(720, 140), P(500, 250), color=ROSA_OSC, fs=5.8)
    rotulo(ax, "hipófisis: ACTH", P(720, 330), P(500, 360), color=ROSA_OSC, fs=5.8)
    rotulo(ax, "corteza suprarrenal: CORTISOL", P(830, 440), P(800, 580), color=OCRE, fs=5.8)
    rotulo(ax, "el cortisol frena la inflamación\n(y regula el propio eje)", P(560, 900), P(560, 790), color=NAR_OSC,
           fs=5.8)
    rotulo(ax, "macrófago", P(120, 920), P(220, 850), color=NAR_OSC, fs=5.8)
    rotulo(ax, "cortisol entra (liposoluble)", P(1150, 130), P(1220, 290), color=OCRE, fs=5.8)
    rotulo(ax, "GR (receptor de glucocorticoides)", P(1830, 200), P(1660, 330), color="#2471a3", fs=5.8)
    rotulo(ax, "en el núcleo: inhibe NF-κB y AP-1\ne induce genes antiinflamatorios", P(1820, 640), P(1590, 480),
           color=MOR_OSC, fs=5.8)
    rotulo(ax, "NF-κB bloqueado", P(1300, 640), P(1480, 470), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "↓ citocinas, quimiocinas, prostaglandinas\ny leucotrienos; ↓ APC, linfocitos y reclutamiento",
           P(1450, 940), P(1450, 850), color=GRIS_OSC, fs=5.8)
    guardar_fig(fig, "06_hpa.png")


# ================================================================== 07 inmunosenescencia
def senescencia():
    W, H = 2000, 900
    e = Escena(W, H)
    rng = np.random.default_rng(7)
    paleta = [hex2rgb(h) for h in ("#93cf9f", "#7fb2e5", "#f5b7b1", "#f7dc6f", "#bb8fce", "#76d7c4", "#f0b27a",
                                   "#aed6f1", "#d5f5e3", "#fadbd8")]
    # JOVEN
    lobulos(e, (260, 330, 0), 120, 180, TIMO, n=170, semilla=1)
    lobulos(e, (480, 330, 0), 110, 170, TIMO, n=150, semilla=2)
    for k in range(14):
        x, y = 160 + (k % 7) * 95, 650 + (k // 7) * 130 + rng.normal(0, 10)
        linfocito(e, (x, y, 0), 40, paleta[k % 10], semilla=10 + k, vellos=False)
    # MAYOR
    lobulos(e, (1250, 360, 0), 95, 130, TIMO, n=110, semilla=3, grasa=0.7)
    lobulos(e, (1420, 360, 0), 85, 120, TIMO, n=90, semilla=4, grasa=0.7)
    for k in range(14):
        x, y = 1100 + (k % 7) * 95, 650 + (k // 7) * 130 + rng.normal(0, 10)
        linfocito(e, (x, y, 0), 40, paleta[0] if k % 7 < 5 else paleta[(k % 3) + 3], semilla=30 + k, vellos=False)
    e.celula((1810, 330, 0), 110, hex2rgb("#d7bde2"), semilla=5, bultos=0.12)
    gotas(e, rng, (1810, 490), 18, 50, hex2rgb("#e74c3c"), r=7, z=120)
    img = e.render()

    fig, ax = lienzo(100, 45)
    ext = poner(ax, img, 50, 22.5, 100)
    P = Lienzo(ext, W, H)
    ax.plot([P(950, 30)[0]] * 2, [P(950, 30)[1], P(950, 880)[1]], color="#b9c3d1", lw=1, ls="--")
    titulo_panel(ax, *P(450, 30), "JOVEN", AZ_OSC, fs=7)
    titulo_panel(ax, *P(1450, 30), "MAYOR: INMUNOSENESCENCIA", ROJO_OSC, fs=7)
    rotulo(ax, "timo activo: muchos\nT vírgenes nuevos", P(750, 160), P(560, 260), color=ROSA_OSC, fs=5.8)
    rotulo(ax, "repertorio T DIVERSO\n(muchos TCR distintos)", P(450, 860), P(450, 790), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "INVOLUCIÓN TÍMICA: el tejido\nse sustituye por grasa", P(1100, 160), P(1220, 270), color=OCRE, fs=5.8)
    rotulo(ax, "pocos T vírgenes y clones de\nmemoria expandidos → menos\ndiversidad", P(1400, 860), P(1390, 790),
           color=VERDE_OSC, fs=5.8)
    rotulo(ax, "célula senescente", P(1830, 140), P(1810, 230), color=MOR_OSC, fs=5.8)
    rotulo(ax, "SASP y DAMP: INFLAMMAGING\n(inflamación de bajo grado)", P(1830, 600), P(1810, 520), color=ROJO_OSC,
           fs=5.8)
    guardar_fig(fig, "07_senescencia.png")


if __name__ == "__main__":
    todos = ["tolerancia", "treg_mecanismos", "tfh_tfr", "inkt", "apoptosis", "hpa", "senescencia"]
    for n in (sys.argv[1:] or todos):
        globals()[n]()
        print("ok", n)
