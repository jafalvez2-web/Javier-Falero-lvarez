"""Dibujos 3D (realistas, sin leyendas) del Tema 20 · Respuesta inmunitaria III: inmunidad frente a infecciones.
Uso: python3 t20_3d.py [nombre_funcion ...]
Estructuras reales del PDB (carpeta pdb/): 1IGT IgG · 6UE7 IgA secretora."""
import os
import sys

import numpy as np
from matplotlib.patches import Polygon, FancyBboxPatch, Rectangle

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import lienzo, guardar, nota, titulo_panel, TINTA, GRIS_OSC, AZUL, ROJO, VERDE, NARANJA  # noqa
from realista import Escena, hex2rgb, rot_x, rot_y, rot_z, poner  # noqa
from escenas import (COL, rotulo, nombre, Lienzo, preparar, poner_igg, linfocito, plasmatica,  # noqa
                     con_granulos, virus, bacteria, macrofago, flecha3d, apoptotica, dendritica, epitelio,
                     caliciforme, iga_dimero)
from t18_3d import gotas, cadena, poro_mac, receptor, membrana_curva, fondos, neutrofilo, opsonizada  # noqa
from t19_3d import receptores_sup, virion, proteasoma, ribosoma  # noqa

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.join(RAIZ, "inmunologia", "herramientas", "fuentes", "fig_T20")
os.makedirs(OUT, exist_ok=True)

AZ_OSC, VERDE_OSC, ROJO_OSC, MOR_OSC = "#2a4f91", "#256b3d", "#8e2f1f", "#5b3a85"
NAR_OSC, TEAL_OSC, ROSA_OSC, OCRE = "#a0561a", "#1f6b62", "#a8326a", "#9a7d12"
TEJ_BG, LUZ_BG, VASO_BG = "#fbefe9", "#edf4fb", "#fbe3e1"

CD8 = hex2rgb("#5fb3a6")
INFECT = COL["infectada"]
C3B = hex2rgb("#6ab04c")
MTB = hex2rgb("#c0392b")
LISO = hex2rgb("#7d5ba6")
TOX = hex2rgb("#8e44ad")
EOS, EOS_G = hex2rgb("#f5c6a5"), hex2rgb("#e67e22")
HONGO = hex2rgb("#efe1a8")
IFN = hex2rgb("#5dade2")


def guardar_fig(fig, nombre_png):
    guardar(fig, os.path.join(OUT, nombre_png))


def fagosoma(e, c, r, contenido=None, color=None, semilla=0):
    e.celula(c, r, hex2rgb("#f6efe0") if color is None else color, semilla=semilla, bultos=0.02)
    if contenido:
        contenido(np.asarray(c, float) + [0, 0, r * 0.5])


def hifa(e, pts, r, color=None):
    """Hifa de hongo: tubo segmentado (cadena de esferas) con tabiques."""
    color = HONGO if color is None else color
    pts = np.asarray(pts, float)
    out = [pts[0]]
    for a, b in zip(pts[:-1], pts[1:]):
        n = max(2, int(np.linalg.norm(b - a) / (r * 0.35)))
        out += list(np.linspace(a, b, n)[1:])
    out = np.array(out)
    e.esferas(out, r, color, obj=e.nuevo_obj(), brillo=0.25)
    for k in range(4, len(out), 18):
        e.esferas(np.array([out[k] + [0, 0, r * 0.7]]), r * 0.35, color * 0.85, brillo=0.2)


def gusano(e, f, x0, x1, r, color=None):
    color = hex2rgb("#e8c4a8") if color is None else color
    xs = np.arange(x0, x1, r * 0.3)
    pts = np.stack([xs, [f(x) for x in xs], np.full(len(xs), 40.0)], 1)
    rad = r * np.clip(np.minimum((xs - x0) / (r * 4), (x1 - xs) / (r * 4)), 0.35, 1)
    e.esferas(pts, rad, color, obj=e.nuevo_obj(), brillo=0.2)
    for k in range(0, len(xs), 7):
        e.esferas(np.array([pts[k] + [0, -rad[k] * 0.1, rad[k] * 0.85]]), rad[k] * 0.25, color * 0.88, brillo=0.15)


# ================================================================== 01 el nicho decide el efector
def nicho():
    fig, ax = lienzo(100, 39)
    rng = np.random.default_rng(1)
    # 1 extracelular
    e = Escena(640, 640)
    for k, (x, y) in enumerate([(200, 220), (320, 300), (230, 400)]):
        opsonizada(e, (x, y, 40), 50, 22, rng, c3b=10, semilla=k, vertical=bool(k % 2))
        for a in (0.6, 2.5):
            poner_igg(e, (x + 70 * np.cos(a), y - 45 * np.sin(a), 90), 0.3, ang=np.degrees(a) - 90)
    poro_mac(e, (330, 280, 110))
    neutrofilo(e, (480, 470, 0), 120, semilla=2)
    img1 = e.render()
    # 2 citosol: célula infectada con MHC-I + CTL
    e = Escena(640, 640)
    e.celula((230, 350, 0), 180, INFECT, semilla=3)
    for k in range(5):
        virus(e, (230 + rng.uniform(-100, 100), 350 + rng.uniform(-100, 100), 170), 14, semilla=k, espiculas=16)
    receptores_sup(e, (230, 350, 0), 180, 4, hex2rgb("#e7c64a"), hex2rgb("#c0392b"), desde=-30, hasta=30, largo=22, rcab=9)
    linfocito(e, (520, 330, 0), 105, CD8, semilla=4)
    img2 = e.render()
    # 3 vesícula: macrófago con bacterias en fagosomas + Th1
    e = Escena(640, 640)
    e.celula((250, 360, 0), 210, COL["macro"], corte="arriba-derecha", citoplasma=hex2rgb("#fbeee0"), semilla=5,
             nucleo=(-40, 40, 70, hex2rgb("#8e5f3c")))
    for (dx, dy) in ((70, -110), (140, -60)):
        e.celula((250 + dx, 360 + dy, 120), 40, hex2rgb("#f6efe0"), semilla=dx, bultos=0.02)
        bacteria(e, (250 + dx, 360 + dy, 170), 22, 9, semilla=dx, color=MTB)
    linfocito(e, (530, 220, 0), 95, COL["T"], semilla=6)
    gotas(e, rng, (450, 330), 10, 35, hex2rgb("#2ecc71"), r=8, z=150)
    img3 = e.render()
    for img, x, tit, sub, col in ((img1, 17, "EXTRACELULAR", "anticuerpos, complemento\ny fagocitos", AZ_OSC),
                                  (img2, 50, "INTRACELULAR · CITOSOL", "péptido en MHC-I →\nCTL CD8⁺ mata la célula", TEAL_OSC),
                                  (img3, 83, "INTRACELULAR · VESÍCULA", "Th1 + IFN-γ activan\nal macrófago", VERDE_OSC)):
        ext = poner(ax, img, x, 20, 30)
        titulo_panel(ax, x, 36.5, tit, col, fs=7)
        nombre(ax, sub, (x, 3.2), color=GRIS_OSC, fs=6)
        P = Lienzo(ext, 640, 640)
        if x == 17:
            rotulo(ax, "IgG", P(80, 120), P(255, 195), color=AZ_OSC, fs=5.6)
            rotulo(ax, "C3b", P(90, 470), P(205, 425), color=VERDE_OSC, fs=5.6)
            rotulo(ax, "MAC", P(420, 150), P(330, 275), color=AZ_OSC, fs=5.6)
            rotulo(ax, "neutrófilo", P(560, 610), P(500, 520), color=MOR_OSC, fs=5.6)
        if x == 50:
            rotulo(ax, "virus", P(140, 120), P(220, 280), color=ROJO_OSC, fs=5.6)
            rotulo(ax, "MHC-I", P(390, 560), P(420, 370), color=OCRE, fs=5.6)
            rotulo(ax, "CTL", P(580, 160), P(540, 260), color=TEAL_OSC, fs=5.6)
        if x == 83:
            rotulo(ax, "bacteria en el fagosoma", P(160, 90), P(320, 250), color=ROJO_OSC, fs=5.6)
            rotulo(ax, "Th1", P(610, 100), P(560, 160), color=VERDE_OSC, fs=5.6)
            rotulo(ax, "IFN-γ", P(560, 450), P(450, 340), color=VERDE_OSC, fs=5.6)
            rotulo(ax, "macrófago", P(120, 600), P(200, 480), color=NAR_OSC, fs=5.6)
    guardar_fig(fig, "01_nicho.png")


# ================================================================== 02 bacterias extracelulares: daño y defensa
def extracelulares():
    W, H = 1900, 1100
    e = Escena(W, H)
    rng = np.random.default_rng(2)
    yE = 280
    epitelio(e, [(0, yE), (1900, yE)], 130, 48, semilla=1,
             especiales=lambda i, a: caliciforme if i % 9 == 4 else None)
    # bacterias con LPS, exotoxinas
    for k in range(12):
        bacteria(e, (rng.uniform(60, 1850), rng.uniform(60, 200), 60), 26, 11, semilla=k, vertical=bool(k % 2))
    for k, (x, y) in enumerate([(520, 520), (600, 600), (460, 640)]):
        bacteria(e, (x, y, 60), 34, 14, semilla=20 + k, vertical=bool(k % 2))
    for k in range(18):  # exotoxina difundiendo
        q = np.array([700 + rng.normal(0, 70), 720 + rng.normal(0, 60), 80])
        e.celula(tuple(q), 9, TOX, semilla=k, bultos=0.15)
    # macrófago activado por LPS → citocinas
    macrofago(e, (260, 760, 0), 95, semilla=3, pliegues=8)
    gotas(e, rng, (260, 600), 12, 50, hex2rgb("#e67e22"), r=8, z=120)
    # absceso: neutrófilos rodeando bacterias
    for k, a in enumerate(np.linspace(0, 2 * np.pi, 6, endpoint=False)):
        neutrofilo(e, (540 + 150 * np.cos(a), 590 + 120 * np.sin(a), -10), 55, semilla=30 + k,
                   corte="arriba-derecha" if k % 2 else "arriba-izquierda")
    # defensa adaptativa a la derecha: IgG neutralizando toxinas, opsonizada, Th17 → neutrófilos, IL-22 epitelio
    for k in range(4):
        q = np.array([1080 + 70 * k, 520 + 30 * (k % 2), 40])
        e.celula(tuple(q), 10, TOX, semilla=40 + k, bultos=0.15)
        poner_igg(e, tuple(q + [0, 60, 40]), 0.32, ang=0)
    opsonizada(e, (1180, 800, 40), 60, 25, rng, c3b=14, semilla=50)
    for a in (0.3, 2.0, 3.6):
        poner_igg(e, (1180 + 90 * np.cos(a), 800 - 55 * np.sin(a), 100), 0.3, ang=np.degrees(a) - 90)
    plasmatica(e, (1000, 920, 0), 80, semilla=51)
    linfocito(e, (1620, 640, 0), 85, hex2rgb("#7fb2e5"), semilla=52)
    gotas(e, rng, (1620, 470), 10, 40, hex2rgb("#2471a3"), r=8, z=120)
    neutrofilo(e, (1790, 870, 0), 60, semilla=53)
    linfocito(e, (1450, 930, 0), 70, COL["T"], semilla=54)
    img = e.render()

    fig, ax = lienzo(100, 60)
    ext = poner(ax, img, 50, 29, 100)
    P = Lienzo(ext, W, H)
    ax.add_patch(Polygon([P(0, 0), P(W, 0), P(W, yE), P(0, yE)], closed=True, fc=LUZ_BG, ec="none", zorder=0.2))
    ax.add_patch(Polygon([P(0, yE), P(W, yE), P(W, H), P(0, H)], closed=True, fc=TEJ_BG, ec="none", zorder=0.2))
    ax.plot([P(900, 340)[0]] * 2, [P(900, 340)[1], P(900, 1080)[1]], color="#b9c3d1", lw=1, ls="--", zorder=1)
    titulo_panel(ax, *P(450, 1080), "CÓMO DAÑAN", ROJO_OSC, fs=7.2)
    titulo_panel(ax, *P(1400, 1080), "CÓMO SE DEFIENDE LA ADAPTATIVA", AZ_OSC, fs=7.2)
    rotulo(ax, "bacterias extracelulares\n(con LPS en la pared)", P(300, 60), P(240, 140), color=NAR_OSC, fs=5.9)
    rotulo(ax, "absceso: neutrófilos con ROS y\nenzimas que también dañan el tejido", P(560, 400), P(540, 520),
           color=MOR_OSC, fs=5.8)
    rotulo(ax, "EXOTOXINAS\n(diftérica, tetánica)", P(820, 880), P(720, 740), color=MOR_OSC, fs=5.9)
    rotulo(ax, "LPS → macrófago → TNF, IL-1, IL-6:\nsi se generaliza, SEPSIS", P(250, 1000), P(260, 820),
           color=NAR_OSC, fs=5.8)
    rotulo(ax, "anticuerpos que\nNEUTRALIZAN la toxina", P(1180, 400), P(1150, 560), color=AZ_OSC, fs=5.9)
    rotulo(ax, "OPSONIZACIÓN (IgG + C3b)", P(1250, 700), P(1220, 790), color=VERDE_OSC, fs=5.9)
    rotulo(ax, "plasmática (ayuda Tfh)", P(1000, 1040), P(1000, 960), color=MOR_OSC, fs=5.9)
    rotulo(ax, "Th17 → IL-17: recluta neutrófilos;\nIL-22: refuerza el epitelio", P(1600, 380), P(1620, 560),
           color=AZ_OSC, fs=5.8)
    rotulo(ax, "neutrófilo", P(1840, 1000), P(1800, 930), color=MOR_OSC, fs=5.9)
    rotulo(ax, "Th1 → IFN-γ:\nmacrófago más microbicida", P(1450, 1040), P(1450, 990), color=VERDE_OSC, fs=5.6)
    guardar_fig(fig, "02_extracelulares.png")


# ================================================================== 03 Neisseria: varias capas de evasión
def neisseria():
    W, H = 1800, 900
    e = Escena(W, H)
    rng = np.random.default_rng(3)
    C = np.array([800, 470, 0])
    # diplococo
    for dx in (-110, 110):
        e.celula((C[0] + dx, C[1], 0), 150, hex2rgb("#e3b77a"), aplastar=(0.85, 1.0), semilla=int(dx + 200), bultos=0.03)
    # ácido siálico (bolitas violeta) sobre la superficie
    for _ in range(140):
        a = rng.uniform(0, 2 * np.pi)
        dx = -110 if np.cos(a) < 0 else 110
        q = np.array([C[0] + dx + np.cos(a) * 128, C[1] + np.sin(a) * 150, rng.uniform(20, 120)])
        e.esferas(np.array([q]), 6, hex2rgb("#a569bd"), brillo=0.4)
    # pili de colores distintos
    cols = [hex2rgb("#2e86c1"), hex2rgb("#27ae60"), hex2rgb("#f39c12"), hex2rgb("#c0392b")]
    for k, a in enumerate(np.radians([100, 130, 160, 200, 60, 30, 340, 300])):
        dx = -110 if np.cos(a) < 0 else 110
        b = np.array([C[0] + dx + np.cos(a) * 125, C[1] - np.sin(a) * 145, 60])
        u = np.array([np.cos(a), -np.sin(a), 0])
        pts = [b + u * t * 260 + np.array([0, 25 * np.sin(t * 6), 0]) for t in np.linspace(0, 1, 40)]
        e.esferas(np.array(pts), 7, cols[k % 4], obj=e.nuevo_obj(), brillo=0.3)
    # factor H unido (cadena de cuentas)
    for k, a in enumerate(np.radians([240, 280])):
        b = np.array([C[0] + 110 + np.cos(a) * 140, C[1] - np.sin(a) * 150, 100])
        cadena(e, [b, b + [40, 60, 20], b + [10, 110, 30]], 11, hex2rgb("#16a085"))
    # blebs (vesículas) con anticuerpos que se van con ellas
    for k, (x, y) in enumerate([(320, 260), (250, 520), (380, 720), (1350, 230)]):
        e.celula((x, y, 20), 45, hex2rgb("#e3b77a"), semilla=40 + k, bultos=0.03)
        for a in (0.5, 2.4):
            poner_igg(e, (x + 75 * np.cos(a), y - 75 * np.sin(a), 70), 0.28, ang=np.degrees(a) - 90)
    # IgA1 cortada por la proteasa
    iga_dimero(e, (1420, 700, 30), 0.3, ang=15)
    for k in range(6):
        e.esferas(np.array([[1280 + 18 * k, 640 + 10 * np.sin(k), 90]]), 10, hex2rgb("#7f8c8d"), brillo=0.35)
    img = e.render()

    fig, ax = lienzo(100, 50)
    ext = poner(ax, img, 50, 25, 100)
    P = Lienzo(ext, W, H)
    rotulo(ax, "Neisseria gonorrhoeae (diplococo)", P(800, 860), P(800, 600), color=NAR_OSC, it=True)
    rotulo(ax, "1 · PILI VARIABLES: la recombinación de\nla pilina cambia el antígeno", P(1050, 70), P(980, 200),
           color=AZ_OSC, fs=5.9)
    rotulo(ax, "2 · SIALILACIÓN: se disfraza de\n«propio» y activa menos complemento", P(1300, 430), P(1035, 420),
           color=MOR_OSC, fs=5.9)
    rotulo(ax, "recluta FACTOR H (freno\nde la vía alternativa)", P(1150, 820), P(970, 680), color=TEAL_OSC, fs=5.9)
    rotulo(ax, "3 · BLEBS: vesículas señuelo que\nse llevan los anticuerpos", P(260, 70), P(320, 230), color=NAR_OSC,
           fs=5.9)
    rotulo(ax, "4 · IgA1 PROTEASA: corta la\nbisagra de la IgA", P(1620, 560), P(1400, 650), color=TEAL_OSC, fs=5.9)
    guardar_fig(fig, "03_neisseria.png")


# ================================================================== 04 bacterias intracelulares: M. tuberculosis y Listeria
def intracelulares():
    W, H = 1900, 1000
    e = Escena(W, H)
    rng = np.random.default_rng(4)
    f = lambda x: 170 + 18 * np.sin(x / 220)
    membrana_curva(e, f, 0, W, z=40)
    # izquierda: fagosoma con M. tuberculosis sin fusionar con lisosomas
    e.celula((450, 520, -20), 150, hex2rgb("#f6efe0"), semilla=1, bultos=0.02)
    for k, (dx, dy) in enumerate([(-40, -30), (40, 20), (-20, 60), (50, -60)]):
        bacteria(e, (450 + dx, 520 + dy, 110), 40, 14, semilla=k, color=MTB, vertical=bool(k % 2))
    for k, (x, y) in enumerate([(220, 340), (180, 700), (700, 760)]):  # lisosomas que no se fusionan
        e.celula((x, y, 0), 45, LISO, semilla=10 + k, bultos=0.04)
    for k in range(10):  # ROS neutralizadas
        e.esferas(np.array([[620 + rng.normal(0, 30), 430 + rng.normal(0, 40), 90]]), 7, hex2rgb("#f1c40f"), brillo=0.5)
    e.celula((300, 900, -60), 130, hex2rgb("#c9a27e"), semilla=20, bultos=0.03)  # núcleo del macrófago
    # derecha: Listeria escapando del fagosoma y pasando a la célula vecina
    e.celula((1150, 520, -20), 110, hex2rgb("#f6efe0"), semilla=2, bultos=0.02, corte="arriba-derecha",
             citoplasma=hex2rgb("#fdf6ea"))
    bacteria(e, (1200, 470, 130), 34, 13, semilla=30, color=hex2rgb("#2e86c1"))
    for k, (x, y) in enumerate([(1400, 560), (1530, 470)]):
        bacteria(e, (x, y, 80), 36, 14, semilla=31 + k, color=hex2rgb("#2e86c1"))
        cola = [(x - 40 - 14 * j, y + 6 * np.sin(j), 70) for j in range(9)]
        e.esferas(np.array(cola), 8, hex2rgb("#e74c3c"), obj=e.nuevo_obj(), brillo=0.3)
    # protrusión hacia la célula vecina (derecha, otra membrana vertical)
    g = lambda y: 1700 + 40 * np.sin(y / 150)
    ys = np.arange(200, 1000, 9)
    for sgn in (-1, 1):
        e.esferas(np.stack([[g(y) + sgn * 14 for y in ys], ys, np.full(len(ys), 40.0)], 1), 5.4, hex2rgb("#e9c98a"),
                  obj=e.nuevo_obj(), brillo=0.3)
    e.celula((1700, 470, 40), 55, hex2rgb("#fde3d0"), aplastar=(1.6, 0.55), semilla=33, bultos=0.02)
    bacteria(e, (1730, 470, 110), 30, 12, semilla=34, color=hex2rgb("#2e86c1"))
    # Th1 fuera, activando con IFN-γ + CD40L; MHC-II
    linfocito(e, (900, 80, -60), 75, COL["T"], semilla=40)
    gotas(e, rng, (980, 150), 8, 30, hex2rgb("#2ecc71"), r=7, z=60)
    # CTL fuera reconociendo MHC-I (Listeria en citosol)
    linfocito(e, (1450, 70, -60), 70, CD8, semilla=41)
    for x, col in ((860, hex2rgb("#d4ac0d")), (1450, COL["mhc"])):
        cadena(e, [(x, f(x) - 12, 80), (x, f(x) - 50, 80)], 7, col)
        e.esferas(np.array([[x, f(x) - 58, 90]]), 9, hex2rgb("#c0392b"), brillo=0.4)
    img = e.render()

    fig, ax = lienzo(100, 56)
    ext = poner(ax, img, 50, 28, 100)
    P = Lienzo(ext, W, H)
    fondos(ax, P, f, W, H, fuera=LUZ_BG, dentro="#fbeee0")
    nombre(ax, "MACRÓFAGO (citoplasma)", P(1000, 960), color=NAR_OSC, fs=6.5)
    rotulo(ax, "M. tuberculosis en un fagosoma\nque NO madura ni se acidifica", P(520, 270), P(480, 470), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "lisosomas que no\nllegan a fusionarse", P(110, 520), P(200, 690), color=MOR_OSC, fs=5.8)
    rotulo(ax, "SodA y KatG neutralizan\nlas ROS", P(780, 330), P(630, 430), color=OCRE, fs=5.8)
    rotulo(ax, "núcleo", P(130, 950), P(250, 880), color=NAR_OSC, fs=5.8)
    rotulo(ax, "Listeria: la listeriolisina O\nrompe el fagosoma", P(1100, 320), P(1190, 450), color=AZ_OSC, fs=5.8)
    rotulo(ax, "en el citosol: cola de actina", P(1400, 760), P(1340, 570), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "pasa directamente a la célula\nvecina: evita los anticuerpos", P(1690, 760), P(1720, 500),
           color=AZ_OSC, fs=5.8)
    rotulo(ax, "Th1: IFN-γ + CD40L\nactivan al macrófago", P(620, 50), P(870, 80), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "CTL: ve los péptidos de\nListeria en el MHC-I", P(1720, 60), P(1500, 80), color=TEAL_OSC, fs=5.8)
    guardar_fig(fig, "04_intracelulares.png")


# ================================================================== 05 hongos
def hongos():
    W, H = 1900, 1000
    e = Escena(W, H)
    rng = np.random.default_rng(5)
    yE = 330
    epitelio(e, [(0, yE), (1100, yE)], 130, 48, semilla=2)
    # Candida: levaduras + hifa que invade
    for k in range(9):
        e.celula((rng.uniform(60, 1000), rng.uniform(90, 250), 60), 20, HONGO, semilla=k, bultos=0.03)
    hifa(e, [(560, 120, 60), (600, 250, 60), (640, 420, 60), (700, 560, 60)], 16)
    # DC con Dectin-1 debajo
    dendritica(e, (520, 650, 30), 50, semilla=3, largo=140)
    gotas(e, rng, (380, 560), 10, 40, hex2rgb("#e67e22"), r=8, z=100)
    linfocito(e, (230, 760, 0), 75, hex2rgb("#7fb2e5"), semilla=4)
    gotas(e, rng, (180, 590), 8, 30, hex2rgb("#2471a3"), r=7, z=120)
    neutrofilo(e, (820, 620, 0), 60, semilla=5)
    neutrofilo(e, (900, 760, 0), 55, semilla=6, corte="arriba-izquierda")
    # derecha: Histoplasma dentro de macrófago + Th1
    e.celula((1450, 560, 0), 230, COL["macro"], corte="arriba-derecha", citoplasma=hex2rgb("#fbeee0"), semilla=7,
             nucleo=(-60, 60, 80, hex2rgb("#8e5f3c")))
    for (dx, dy) in ((80, -120), (150, -50), (60, -40)):
        e.celula((1450 + dx, 560 + dy, 140), 35, hex2rgb("#f6efe0"), semilla=dx, bultos=0.02)
        e.celula((1450 + dx, 560 + dy, 175), 16, HONGO, semilla=dx + 1, bultos=0.04)
    linfocito(e, (1780, 330, 0), 80, COL["T"], semilla=8)
    gotas(e, rng, (1680, 430), 9, 30, hex2rgb("#2ecc71"), r=7, z=140)
    img = e.render()

    fig, ax = lienzo(100, 54)
    ext = poner(ax, img, 50, 27, 100)
    P = Lienzo(ext, W, H)
    ax.add_patch(Polygon([P(0, 0), P(1100, 0), P(1100, yE), P(0, yE)], closed=True, fc=LUZ_BG, ec="none", zorder=0.2))
    ax.add_patch(Polygon([P(0, yE), P(1100, yE), P(1100, H), P(0, H)], closed=True, fc=TEJ_BG, ec="none", zorder=0.2))
    titulo_panel(ax, *P(550, 30), "MUCOSA: Candida → Th17", AZ_OSC, fs=7)
    titulo_panel(ax, *P(1400, 40), "INTRAFAGOCÍTICO: Histoplasma → Th1", VERDE_OSC, fs=7)
    rotulo(ax, "levaduras de Candida", P(200, 60), P(240, 160), color=OCRE, fs=5.8)
    rotulo(ax, "hifa que invade", P(860, 420), P(650, 430), color=OCRE, fs=5.8)
    rotulo(ax, "DC: Dectin-1 (β-glucanos),\nDectin-2 (α-mananos) y TLR", P(560, 870), P(520, 700), color=NAR_OSC, fs=5.8)
    rotulo(ax, "IL-1β, IL-6, IL-23", P(360, 440), P(380, 550), color=NAR_OSC, fs=5.8)
    rotulo(ax, "Th17 (y ILC3): IL-17 recluta\nneutrófilos; IL-22 refuerza el epitelio", P(250, 960), P(230, 830),
           color=AZ_OSC, fs=5.8)
    rotulo(ax, "neutrófilos: fagocitosis, ROS", P(980, 920), P(910, 800), color=MOR_OSC, fs=5.8)
    rotulo(ax, "Histoplasma vivo dentro\ndel macrófago", P(1250, 260), P(1520, 440), color=OCRE, fs=5.8)
    rotulo(ax, "Th1 → IFN-γ (tras IL-12):\nactiva al macrófago", P(1600, 190), P(1730, 290), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "macrófago", P(1250, 880), P(1350, 740), color=NAR_OSC, fs=5.8)
    guardar_fig(fig, "05_hongos.png")


def mhc1(e, base, hacia=-1, pep=True, color=None, largo=48):
    color = COL["mhc"] if color is None else color
    b = np.array(base, float)
    cadena(e, [b, b + [0, hacia * largo, 0]], 7, color)
    e.esferas(np.array([b + [0, hacia * (largo + 6), 0]]), 12, color * 1.05, brillo=0.35)
    if pep:
        e.esferas(np.array([b + [0, hacia * (largo + 10), 10]]), 7, hex2rgb("#c0392b"), brillo=0.4)


# ================================================================== 06 helmintos y protozoos
def helmintos():
    W, H = 1900, 1050
    e = Escena(W, H)
    rng = np.random.default_rng(6)
    yE = 380
    epitelio(e, [(0, yE), (1900, yE)], 150, 48, semilla=3,
             especiales=lambda i, a: caliciforme if i % 4 == 1 else None)
    for k in range(70):  # moco abundante
        e.esferas(np.array([[rng.uniform(0, 1900), yE - rng.uniform(5, 90), 60]]), rng.uniform(8, 16),
                  hex2rgb("#bcd3ee"), brillo=0.2)
    gusano(e, lambda x: 170 + 60 * np.sin(x / 180), 150, 1750, 55)
    # eosinófilos desgranulando sobre el gusano (cruzan por el epitelio dañado)
    for k, x in enumerate((700, 1050)):
        con_granulos(e, (x, 300, 80), 55, EOS, EOS_G, n=30, semilla=10 + k, nucleo=(10, -10, 18, hex2rgb("#8e44ad")))
        for j in range(10):
            e.esferas(np.array([[x + rng.normal(0, 40), 230 + rng.normal(0, 20), 120]]), 6, EOS_G, brillo=0.45)
    # lámina propia: ILC2, Th2, B → IgE, mastocito con IgE
    linfocito(e, (240, 720, 0), 70, hex2rgb("#a3d9b1"), semilla=20)
    linfocito(e, (560, 760, 0), 80, COL["T"], semilla=21)
    gotas(e, rng, (420, 640), 10, 50, hex2rgb("#f1c40f"), r=8, z=120)
    linfocito(e, (870, 860, 0), 70, COL["B"], semilla=22)
    plasmatica(e, (1120, 880, 0), 75, semilla=23)
    con_granulos(e, (1480, 760, 0), 105, COL["masto"], hex2rgb("#a8326a"), n=40, semilla=24,
                 nucleo=(20, -20, 34, hex2rgb("#7a2f55")))
    for a in np.radians(np.linspace(120, 240, 6)):
        q = np.array([1480 + 118 * np.cos(a), 760 - 118 * np.sin(a), 60])
        poner_igg(e, tuple(q + [np.cos(a) * 30, -np.sin(a) * 30, 0]), 0.3, ang=-np.degrees(a) - 90,
                  colfc=hex2rgb("#16a085"))
    con_granulos(e, (1760, 870, 0), 60, EOS, EOS_G, n=24, semilla=25, nucleo=(8, -8, 16, hex2rgb("#8e44ad")))
    img = e.render()

    fig, ax = lienzo(100, 58)
    ext = poner(ax, img, 50, 29, 100)
    P = Lienzo(ext, W, H)
    ax.add_patch(Polygon([P(0, 0), P(W, 0), P(W, yE), P(0, yE)], closed=True, fc=LUZ_BG, ec="none", zorder=0.2))
    ax.add_patch(Polygon([P(0, yE), P(W, yE), P(W, H), P(0, H)], closed=True, fc=TEJ_BG, ec="none", zorder=0.2))
    nombre(ax, "LUZ INTESTINAL", P(150, 40), color=AZ_OSC, fs=6.4)
    rotulo(ax, "helminto (demasiado grande\npara fagocitarlo)", P(1450, 50), P(1350, 170), color=NAR_OSC, fs=5.9)
    rotulo(ax, "eosinófilos: sus gránulos\ndañan al gusano (IL-5)", P(880, 50), P(720, 260), color=NAR_OSC, fs=5.9)
    rotulo(ax, "IL-13: más moco y más\ncélulas caliciformes → EXPULSIÓN", P(330, 470), P(260, 320), color=AZ_OSC, fs=5.8)
    rotulo(ax, "ILC2 (activadas por IL-25)", P(200, 870), P(230, 790), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "Th2: IL-4, IL-5, IL-13", P(560, 970), P(560, 840), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "B → cambio a IgE (IL-4)", P(870, 1000), P(870, 930), color=AZ_OSC, fs=5.8)
    rotulo(ax, "plasmática de IgE", P(1150, 1010), P(1130, 950), color=MOR_OSC, fs=5.8)
    rotulo(ax, "mastocito con IgE en FcεRI:\nel antígeno las entrecruza → mediadores", P(1500, 1000), P(1500, 870),
           color=ROSA_OSC, fs=5.8)
    rotulo(ax, "eosinófilo", P(1800, 700), P(1770, 810), color=NAR_OSC, fs=5.8)
    guardar_fig(fig, "06_helmintos.png")


# ================================================================== 07 defensa antiviral
def virus_defensa():
    W, H = 1900, 1000
    e = Escena(W, H)
    rng = np.random.default_rng(7)
    yE = 300
    epitelio(e, [(0, yE), (800, yE)], 130, 48, semilla=4)
    for k, (x, y) in enumerate([(180, 140), (420, 110), (640, 170)]):
        pv = virion(e, (x, y, 40), 36, COL["virus"], hex2rgb("#b2443a"), n=26, semilla=k)
        iga_dimero(e, (x + 70, y - 40, 90), 0.22, ang=30 + 40 * k)
    # célula infectada productora de IFN-I y vecinas en estado antiviral
    e.celula((330, 700, 0), 150, INFECT, semilla=5)
    for k in range(6):
        virion(e, (330 + rng.uniform(-80, 80), 700 + rng.uniform(-80, 80), 150), 14, COL["virus"], hex2rgb("#b2443a"),
               n=14, semilla=10 + k)
    gotas(e, rng, (560, 700), 18, 60, IFN, r=8, z=120)
    for k, (x, y) in enumerate([(760, 560), (780, 860)]):
        e.celula((x, y, 0), 100, hex2rgb("#bcd7ea"), semilla=20 + k)
    # NK y CTL atacando células infectadas
    e.celula((1250, 520, 0), 130, INFECT, semilla=30)
    con_granulos(e, (1450, 380, 0), 90, COL["nk"], hex2rgb("#c0392b"), n=22, semilla=31,
                 nucleo=(15, -15, 30, hex2rgb("#2a7f78")))
    e.celula((1600, 760, 0), 130, INFECT, semilla=32)
    for a in np.radians((120, 150, 180)):
        mhc1(e, (1600 + 128 * np.cos(a), 760 - 128 * np.sin(a), 90), hacia=-1, largo=20)
    linfocito(e, (1360, 820, 0), 95, CD8, semilla=33)
    # ADCC: IgG sobre la célula infectada
    for a in np.radians((200, 230, 260)):
        poner_igg(e, (1250 + 160 * np.cos(a), 520 - 160 * np.sin(a), 60), 0.3, ang=-np.degrees(a) - 90)
    img = e.render()

    fig, ax = lienzo(100, 54)
    ext = poner(ax, img, 50, 27, 100)
    P = Lienzo(ext, W, H)
    ax.add_patch(Polygon([P(0, 0), P(800, 0), P(800, yE), P(0, yE)], closed=True, fc=LUZ_BG, ec="none", zorder=0.2))
    ax.add_patch(Polygon([P(0, yE), P(800, yE), P(800, H), P(0, H)], closed=True, fc=TEJ_BG, ec="none", zorder=0.2))
    titulo_panel(ax, *P(1450, 120), "ELIMINAR LAS CÉLULAS YA INFECTADAS", TEAL_OSC, fs=7)
    rotulo(ax, "IgA secretora: impide la adhesión\ny NEUTRALIZA el virus", P(400, 30), P(480, 80), color=TEAL_OSC, fs=5.8)
    rotulo(ax, "célula infectada", P(130, 940), P(260, 800), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "IFN-α/β", P(560, 860), P(560, 720), color="#2471a3", fs=5.8)
    rotulo(ax, "vecinas en ESTADO ANTIVIRAL", P(900, 990), P(790, 920), color="#2471a3", fs=5.8)
    rotulo(ax, "NK: mata células con\nmenos MHC-I y más estrés", P(1700, 260), P(1500, 360), color=TEAL_OSC, fs=5.8)
    rotulo(ax, "ADCC: la NK reconoce la IgG\nunida a la célula infectada", P(1000, 330), P(1110, 450), color=AZ_OSC, fs=5.8)
    rotulo(ax, "CTL: péptido vírico en MHC-I\n→ perforina y granzimas", P(1200, 990), P(1360, 900), color=TEAL_OSC, fs=5.8)
    rotulo(ax, "MHC-I con\npéptido vírico", P(1820, 600), P(1480, 760), color=OCRE, fs=5.8)
    guardar_fig(fig, "07_virus_defensa.png")


# ================================================================== 08 virus ADN contra la vía del MHC-I
def mhc_evasion():
    W, H = 1900, 1050
    e = Escena(W, H)
    rng = np.random.default_rng(8)
    f = lambda x: 190 + 15 * np.sin(x / 260)
    membrana_curva(e, f, 0, W, z=40)
    # proteína vírica → proteasoma → péptidos
    cadena(e, [(120, 700, 60), (200, 640, 60), (260, 720, 60), (330, 650, 60)], 7, hex2rgb("#c0392b"))
    proteasoma(e, (450, 680, 60), r=40)
    for k in range(5):
        e.esferas(np.array([[540 + 30 * k, 640 - 8 * k, 90]]), 7, hex2rgb("#c0392b"), brillo=0.4)
    # RE: elipsoide aplastado con TAP y complejo de carga
    e.celula((1150, 720, -80), 330, hex2rgb("#e8d5f0"), aplastar=(1.3, 0.55), semilla=3, bultos=0.03)
    for dx in (-10, 18):  # TAP
        cadena(e, [(760 + dx, 640, 300), (760 + dx, 720, 300)], 13, hex2rgb("#2e86c1"))
    cadena(e, [(1000, 700, 300), (1060, 760, 300)], 14, hex2rgb("#16a085"))  # tapasina
    mhc1(e, (1110, 760, 300), hacia=-1, pep=False, largo=40)
    mhc1(e, (1350, 760, 300), hacia=-1, pep=True, largo=40)
    # degradación por ERAD
    proteasoma(e, (1600, 920, 60), r=34)
    cadena(e, [(1450, 820, 120), (1540, 880, 120)], 7, COL["mhc"] * 0.8)
    # vesícula hacia la superficie y MHC-I (pocas) en membrana
    e.celula((1500, 400, 40), 45, hex2rgb("#e8d5f0"), semilla=5, bultos=0.03)
    mhc1(e, (1700, f(1700) + 10, 90), hacia=-1, largo=38)
    linfocito(e, (1250, 60, -60), 80, CD8, semilla=6)
    e.celula((300, 990, -80), 140, hex2rgb("#c9b3d9"), semilla=7, bultos=0.03)
    img = e.render()

    fig, ax = lienzo(100, 58)
    ext = poner(ax, img, 50, 29, 100)
    P = Lienzo(ext, W, H)
    fondos(ax, P, f, W, H, fuera=LUZ_BG, dentro="#fdf5ea")

    def cruz(x, y):
        X, Y = P(x, y)
        ax.plot([X - 1.1, X + 1.1], [Y - 1.1, Y + 1.1], color="#c0392b", lw=2.4, zorder=30)
        ax.plot([X - 1.1, X + 1.1], [Y + 1.1, Y - 1.1], color="#c0392b", lw=2.4, zorder=30)
    for x, y in ((780, 600), (1090, 640), (1500, 860)):
        cruz(x, y)
    rotulo(ax, "proteína vírica", P(150, 560), P(200, 660), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "proteasoma → péptidos", P(430, 860), P(450, 740), color=OCRE, fs=5.8)
    rotulo(ax, "núcleo", P(520, 1000), P(400, 970), color=MOR_OSC, fs=5.8)
    rotulo(ax, "RETÍCULO ENDOPLÁSMICO", P(1150, 1000), P(1150, 880), color=MOR_OSC, fs=5.8)
    rotulo(ax, "1 · BLOQUEAR TAP: ICP47 (VHS) y US6 (CMV):\nel péptido no entra al RE", P(640, 380), P(770, 620),
           color=AZ_OSC, fs=5.8)
    rotulo(ax, "2 · RETENER: E3-19K (adenovirus) retiene el MHC-I\nen el RE y compite con la tapasina (también US3)",
           P(1050, 470), P(1070, 700), color=TEAL_OSC, fs=5.8)
    rotulo(ax, "3 · DESTRUIR: US2/US11 (CMV) sacan el\nMHC-I del RE hacia el proteasoma", P(1700, 640), P(1590, 900),
           color=ROJO_OSC, fs=5.8)
    rotulo(ax, "MHC-I cargado (el que se salva)", P(1650, 500), P(1360, 700), color=OCRE, fs=5.8)
    rotulo(ax, "pocas MHC-I en superficie", P(1640, 330), P(1700, 140), color=OCRE, fs=5.8)
    rotulo(ax, "el CTL no ve a la célula infectada", P(900, 50), P(1180, 70), color=TEAL_OSC, fs=5.8)
    guardar_fig(fig, "08_mhc_evasion.png")


# ================================================================== 09 la paradoja de las NK
def nk_paradoja():
    fig, ax = lienzo(100, 44)
    paneles = []
    for k in range(3):
        e = Escena(640, 700)
        c = (320, 470, 0)
        e.celula(c, 170, hex2rgb("#f3d9c8") if k == 0 else INFECT, semilla=k)
        if k > 0:
            for j in range(4):
                virion(e, (320 + 60 * np.cos(j * 1.6), 470 + 60 * np.sin(j * 1.6), 160), 14, COL["virus"],
                       hex2rgb("#b2443a"), n=14, semilla=10 + j)
        for a in np.radians((60, 90, 120)):
            b = (320 + 168 * np.cos(a), 470 - 168 * np.sin(a), 80)
            if k == 0:
                mhc1(e, b, hacia=-1, largo=30)
            if k == 2:
                mhc1(e, b, hacia=-1, largo=30, color=hex2rgb("#a569bd") if a < np.radians(80) else hex2rgb("#5dade2"))
        con_granulos(e, (320, 140, -40), 110, COL["nk"], hex2rgb("#c0392b"), n=24, semilla=20 + k,
                     nucleo=(15, -15, 36, hex2rgb("#2a7f78")))
        if k == 1:
            for j in range(4):
                poro_mac(e, (270 + 30 * j, 310, 120), r=10, n=10)
            apoptotica(e, (520, 620, 40), 60, semilla=30)
        paneles.append(e.render())
    datos = [("CÉLULA SANA", "MHC-I propio → la NK recibe\nseñal inhibitoria y NO mata", GRIS_OSC),
             ("VIRUS QUE QUITA EL MHC-I", "escapa del CTL, pero «missing-self»:\nla NK se activa y la MATA", ROJO_OSC),
             ("HCMV: DOBLE ESCAPE", "UL18 (señuelo de MHC-I) y HLA-E con\nel péptido de UL40 → NK frenada", TEAL_OSC)]
    for k, (img, (tit, sub, col)) in enumerate(zip(paneles, datos)):
        x = 17 + 33 * k
        ext = poner(ax, img, x, 21, 27)
        titulo_panel(ax, x, 41.5, tit, col, fs=7)
        nombre(ax, sub, (x, 2.5), color=GRIS_OSC, fs=5.9)
        P = Lienzo(ext, 640, 700)
        rotulo(ax, "NK", P(520, 80), P(400, 140), color=TEAL_OSC, fs=5.8)
        if k == 0:
            rotulo(ax, "MHC-I clásico", P(560, 330), P(400, 300), color=OCRE, fs=5.8)
        if k == 1:
            rotulo(ax, "perforina", P(600, 300), P(360, 310), color=AZ_OSC, fs=5.8)
        if k == 2:
            rotulo(ax, "UL18", P(600, 280), P(410, 310), color=MOR_OSC, fs=5.8)
            rotulo(ax, "HLA-E + UL40 →\nCD94/NKG2A", P(90, 300), P(240, 300), color="#2471a3", fs=5.8)
    guardar_fig(fig, "09_nk_paradoja.png")


# ================================================================== 10 gripe: deriva y cambio antigénico
def gripe():
    W, H = 2000, 760
    e = Escena(W, H)
    rng = np.random.default_rng(10)
    HA, MUT = hex2rgb("#2e86c1"), hex2rgb("#e67e22")
    # DERIVA: tres viriones con más mutaciones puntuales en HA
    for k, x in enumerate((120, 330, 540)):
        cc = np.array([x, 330, 0])
        e.celula(tuple(cc), 70, hex2rgb("#e6c7b6"), semilla=k, bultos=0.04)
        v = rng.normal(size=(40, 3)); v /= np.linalg.norm(v, axis=1)[:, None]; v = v[v[:, 2] > -0.3]
        for j, u in enumerate(v):
            col = MUT if rng.random() < 0.18 * k else HA
            e.esferas(np.array([cc + u * 70 * (1 + 0.1 * t) for t in np.linspace(0, 1, 3)]), 4, hex2rgb("#c8b0a0"),
                      obj=e.nuevo_obj())
            e.esferas(np.array([cc + u * 70 * 1.25]), 9, col, brillo=0.35)
        if k < 2:
            for j, a in enumerate((0.6, 2.4, 4.0)[: 3 - k]):
                poner_igg(e, (x + 120 * np.cos(a), 330 - 120 * np.sin(a), 60), 0.26, ang=np.degrees(a) - 90)
    # CAMBIO: virus humano + virus aviar → célula → virus nuevo
    segcol_h = [hex2rgb("#2e86c1")] * 8
    segcol_a = [hex2rgb("#c0392b")] * 8
    def segmentos(c, cols):
        for j, col in enumerate(cols):
            x0 = c[0] - 50 + 14 * j
            e.esferas(np.array([[x0, c[1] - 30 + 5 * t, c[2]] for t in range(13)]), 6, col, obj=e.nuevo_obj(),
                      brillo=0.3)
    for (x, y), cols, nombre_v in (((1000, 160), segcol_h, "h"), ((1000, 560), segcol_a, "a")):
        e.celula((x, y, -40), 90, hex2rgb("#efe3da"), semilla=int(x + y), corte="arriba-derecha",
                 citoplasma=hex2rgb("#fbf5f0"))
        segmentos((x + 40, y - 20, 60), cols)
    e.celula((1400, 360, -60), 190, hex2rgb("#f3d9c8"), semilla=4)
    mezcla = [segcol_h[0], segcol_a[0], segcol_h[0], segcol_h[0], segcol_a[0], segcol_h[0], segcol_a[0], segcol_h[0]]
    e.celula((1820, 360, -40), 110, hex2rgb("#efe3da"), semilla=6, corte="arriba-derecha", citoplasma=hex2rgb("#fbf5f0"))
    segmentos((1870, 330, 70), mezcla)
    img = e.render()

    fig, ax = lienzo(100, 42)
    ext = poner(ax, img, 50, 20, 100)
    P = Lienzo(ext, W, H)
    ax.plot([P(720, 60)[0]] * 2, [P(720, 60)[1], P(720, 720)[1]], color="#b9c3d1", lw=1, ls="--")
    titulo_panel(ax, *P(330, 40), "DERIVA (drift): cambiar poco", AZ_OSC, fs=7)
    titulo_panel(ax, *P(1400, 40), "CAMBIO (shift): cambiar mucho (solo gripe A)", ROJO_OSC, fs=7)
    for x, s in ((120, "año 1"), (330, "año 2"), (540, "año 3")):
        nombre(ax, s, P(x, 470), color=GRIS_OSC, fs=5.8)
    rotulo(ax, "mutaciones puntuales en HA/NA:\ncada vez se unen menos anticuerpos", P(330, 640), P(540, 420), color=NAR_OSC,
           fs=5.8)
    rotulo(ax, "virus humano\n(8 segmentos de ARN)", P(840, 330), P(1030, 160), color=AZ_OSC, fs=5.8)
    rotulo(ax, "virus aviar o porcino", P(860, 720), P(1000, 600), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "célula coinfectada:\nREASORTAMIENTO", P(1400, 640), P(1400, 470), color=GRIS_OSC, fs=5.8)
    rotulo(ax, "virus nuevo con otra HA:\nla memoria previa no lo reconoce", P(1800, 600), P(1840, 420),
           color=MOR_OSC, fs=5.8)
    flecha3d(ax, P(1110, 200), P(1260, 300), GRIS_OSC, lw=1.8)
    flecha3d(ax, P(1110, 520), P(1260, 420), GRIS_OSC, lw=1.8)
    flecha3d(ax, P(1600, 360), P(1700, 360), GRIS_OSC, lw=1.8)
    guardar_fig(fig, "10_gripe.png")


if __name__ == "__main__":
    nombres = sys.argv[1:] or ["nicho", "extracelulares", "neisseria", "intracelulares", "hongos", "helmintos",
                               "virus_defensa", "mhc_evasion", "nk_paradoja", "gripe"]
    for n in nombres:
        globals()[n]()
        print("ok", n)
