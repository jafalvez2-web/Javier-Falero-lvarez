"""Dibujos 3D (realistas, sin leyendas) del Tema 19 · Respuesta inmunitaria adaptativa, memoria y vacunas.
Uso: python3 t19_3d.py [nombre_funcion ...]
Estructuras reales del PDB (carpeta pdb/): 1IGT IgG · 1FYT MHC-II·péptido·TCR · 3QD6 CD40·CD40L."""
import os
import sys

import numpy as np
from matplotlib.patches import Polygon, FancyBboxPatch, Rectangle

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import lienzo, guardar, nota, titulo_panel, TINTA, GRIS_OSC, AZUL, ROJO, VERDE, NARANJA  # noqa
from realista import Escena, hex2rgb, rot_x, rot_y, rot_z, poner  # noqa
from escenas import (COL, rotulo, nombre, Lienzo, Mundo, preparar, poner_igg, linfocito, plasmatica,  # noqa
                     con_granulos, virus, bacteria, macrofago, flecha3d, apoptotica, dendritica, anillo_adn)
from t18_3d import gotas, cadena, poro_mac, receptor, membrana_curva, fondos  # noqa

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.join(RAIZ, "inmunologia", "herramientas", "fuentes", "fig_T19")
os.makedirs(OUT, exist_ok=True)

AZ_OSC, VERDE_OSC, ROJO_OSC, MOR_OSC = "#2a4f91", "#256b3d", "#8e2f1f", "#5b3a85"
NAR_OSC, TEAL_OSC, ROSA_OSC, OCRE = "#a0561a", "#1f6b62", "#a8326a", "#9a7d12"
TEJ_BG, LUZ_BG, VASO_BG, GANG_BG = "#fbefe9", "#edf4fb", "#fbe3e1", "#eef3ea"

CD8 = hex2rgb("#5fb3a6")
INFECT = COL["infectada"]
AGOT = hex2rgb("#a9b8a6")
GRAN = hex2rgb("#c0392b")
PD1, TIM3, LAG3, PDL1 = hex2rgb("#e74c3c"), hex2rgb("#8e44ad"), hex2rgb("#f39c12"), hex2rgb("#c0392b")
LNP, ARN = hex2rgb("#f1d9a8"), hex2rgb("#c0392b")
ALUM = hex2rgb("#d5d8dc")
ESPIGA = hex2rgb("#b2443a")


def guardar_fig(fig, nombre_png):
    guardar(fig, os.path.join(OUT, nombre_png))


def receptores_sup(e, c, R, n, color, cab, desde=0, hasta=360, largo=None, rcab=None, z=None):
    """Receptores repartidos por el contorno de una célula (vista frontal)."""
    largo = R * 0.16 if largo is None else largo
    rcab = R * 0.07 if rcab is None else rcab
    for a in np.radians(np.linspace(desde, hasta, n, endpoint=(hasta - desde) % 360 != 0)):
        u = np.array([np.cos(a), -np.sin(a), 0.0])
        base = np.array(c, float) + u * R * 0.96
        base[2] = c[2] + R * 0.25 if z is None else z
        pts = np.array([base + u * largo * t for t in np.linspace(0, 1, 6)])
        e.esferas(pts, rcab * 0.45, color, obj=e.nuevo_obj(), brillo=0.3)
        e.esferas(np.array([base + u * (largo + rcab * 0.5)]), rcab, cab, brillo=0.35)


def lnp(e, c, R, semilla=0, corte=True):
    """Nanopartícula lipídica cortada con el ARNm enrollado dentro."""
    rng = np.random.default_rng(semilla)
    e.celula(c, R, LNP, corte="arriba-derecha" if corte else None, citoplasma=hex2rgb("#fbf1dc"), semilla=semilla,
             bultos=0.03)
    if corte:
        t = np.linspace(0, 5 * np.pi, 160)
        pts = np.stack([c[0] + R * (0.15 + 0.55 * t / t[-1]) * np.cos(t) * 0.55 + R * 0.38,
                        c[1] - R * (0.15 + 0.55 * t / t[-1]) * np.abs(np.sin(t)) * 0.55 - R * 0.3,
                        np.full(len(t), c[2] + R * 0.3)], 1)
        e.esferas(pts, R * 0.05, ARN, obj=e.nuevo_obj(), brillo=0.3)
    else:
        for _ in range(int(R)):
            u = rng.normal(size=3); u /= np.linalg.norm(u)
            if u[2] > 0:
                e.esferas(np.array([np.asarray(c) + u * R]), R * 0.05, hex2rgb("#e6b96a"), brillo=0.4)


def jeringa(ax, x, y, largo=14, alto=3.2, color="#9ec9e8", ang=0, contenido="#c0392b"):
    """Jeringa 2D sombreada (solo para indicar la vía de administración)."""
    import matplotlib.transforms as mt
    tr = mt.Affine2D().rotate_deg_around(x, y, ang) + ax.transData
    ax.add_patch(FancyBboxPatch((x - largo / 2, y - alto / 2), largo, alto, boxstyle="round,pad=0.15", fc=color,
                                ec="#5d7f99", lw=0.9, transform=tr, zorder=5, alpha=0.9))
    ax.add_patch(Rectangle((x - largo / 2 + 0.6, y - alto / 2 + 0.5), largo * 0.55, alto - 1, fc=contenido, ec="none",
                           transform=tr, zorder=6, alpha=0.75))
    ax.add_patch(Rectangle((x + largo / 2, y - 0.25), largo * 0.35, 0.5, fc="#b0b7bf", ec="#7f8891", lw=0.5,
                           transform=tr, zorder=5))
    ax.add_patch(Rectangle((x - largo / 2 - largo * 0.28, y - 0.35), largo * 0.3, 0.7, fc="#d0d5da", ec="#7f8891",
                           lw=0.5, transform=tr, zorder=5))
    ax.add_patch(Rectangle((x - largo / 2 - largo * 0.32, y - alto * 0.55), 0.7, alto * 1.1, fc="#d0d5da",
                           ec="#7f8891", lw=0.5, transform=tr, zorder=5))


# ================================================================== 01 del tejido al ganglio y vuelta
def viaje():
    W, H = 1900, 1000
    e = Escena(W, H)
    rng = np.random.default_rng(1)
    # TEJIDO (izquierda): células infectadas y virus
    for k, (x, y) in enumerate([(150, 760), (300, 820), (210, 900), (420, 900)]):
        e.celula((x, y, -30), 70, INFECT, semilla=k, bultos=0.05)
    for k in range(10):
        virus(e, (rng.uniform(80, 520), rng.uniform(600, 720), 60), 13, semilla=k, espiculas=20)
    dendritica(e, (420, 640, 40), 46, semilla=2, largo=130)
    # vaso linfático aferente (arriba-izquierda → ganglio)
    t = np.linspace(0, 1, 70)
    xs, ys = 470 + t * 420, 520 - np.sin(t * np.pi) * 260 + t * 0
    e.esferas(np.stack([xs, ys, np.full(70, -60.0)], 1), 38, hex2rgb("#d8e8e4"), obj=e.nuevo_obj(), brillo=0.1)
    dendritica(e, (680, 300, 0), 26, semilla=3, largo=60)
    # GANGLIO (centro): DC + T virgen y expansión clonal
    e.celula((1060, 420, -330), 330, hex2rgb("#e3efdd"), semilla=4, bultos=0.02, aplastar=(1.1, 0.95))
    dendritica(e, (960, 430, 140), 54, semilla=5, largo=140)
    linfocito(e, (1090, 360, 80), 50, COL["T"], semilla=6)
    for k, (x, y) in enumerate([(1180, 500), (1230, 420), (1260, 520), (1150, 580), (1300, 460), (1210, 600)]):
        linfocito(e, (x, y, 70), 34, CD8, semilla=10 + k)
    # vaso sanguíneo de salida (derecha) y vuelta al tejido infectado (abajo derecha)
    t = np.linspace(0, 1, 80)
    xs, ys = 1380 + t * 380, 520 + t * 260
    e.esferas(np.stack([xs, ys, np.full(80, -60.0)], 1), 34, hex2rgb("#f3cfcb"), obj=e.nuevo_obj(), brillo=0.1)
    linfocito(e, (1560, 640, 20), 30, CD8, semilla=21)
    e.celula((1700, 880, -20), 80, INFECT, semilla=22)
    apoptotica(e, (1530, 900, 0), 60, semilla=23)
    linfocito(e, (1800, 780, 40), 46, CD8, semilla=24)
    img = e.render()

    fig, ax = lienzo(100, 56)
    ext = poner(ax, img, 50, 27, 100)
    P = Lienzo(ext, W, H)
    ax.add_patch(Polygon([P(0, 560), P(620, 560), P(620, H), P(0, H)], closed=True, fc=TEJ_BG, ec="none", zorder=0.2))
    ax.add_patch(Polygon([P(1450, 760), P(W, 760), P(W, H), P(1450, H)], closed=True, fc=TEJ_BG, ec="none",
                         zorder=0.2))
    titulo_panel(ax, *P(300, 520), "1 · TEJIDO: CAPTURAR", ROJO_OSC, fs=7)
    titulo_panel(ax, *P(1060, 40), "2 · GANGLIO: ACTIVAR Y EXPANDIR", VERDE_OSC, fs=7)
    titulo_panel(ax, *P(1640, 1040), "3 · TEJIDO: EJECUTAR", ROJO_OSC, fs=7)
    rotulo(ax, "células infectadas", P(110, 990), P(170, 820), color=ROJO_OSC, fs=5.9)
    rotulo(ax, "virus", P(620, 700), P(500, 670), color=ROJO_OSC, fs=5.9)
    rotulo(ax, "célula dendrítica:\ncoge el antígeno", P(470, 790), P(430, 660), color=NAR_OSC)
    rotulo(ax, "vaso linfático aferente:\nla DC viaja al ganglio", P(560, 210), P(690, 290), color=TEAL_OSC, fs=5.9)
    rotulo(ax, "DC madura: péptido–MHC\n+ CD80/86 + citocinas", P(820, 640), P(950, 460), color=NAR_OSC, fs=5.9)
    rotulo(ax, "T virgen que reconoce\nese péptido", P(1100, 190), P(1090, 330), color=VERDE_OSC, fs=5.9)
    rotulo(ax, "expansión clonal:\nT efectores", P(1400, 330), P(1280, 450), color=TEAL_OSC)
    rotulo(ax, "salen por la sangre\nal foco inflamado", P(1760, 560), P(1600, 660), color=ROJO_OSC, fs=5.9)
    rotulo(ax, "CTL", P(1880, 700), P(1810, 760), color=TEAL_OSC)
    rotulo(ax, "diana en apoptosis", P(1340, 900), P(1500, 920), color=GRIS_OSC, fs=5.9)
    guardar_fig(fig, "01_viaje.png")


# ================================================================== 02 tres señales y ayuda CD4 → CD8
def senales():
    W, H = 1500, 1100
    e = Escena(W, H)
    rng = np.random.default_rng(2)
    DC = (560, 600, 0)
    dendritica(e, DC, 150, semilla=3, n=7, largo=330)
    # CD4 arriba-derecha y CD8 abajo-derecha en contacto con la DC
    T4, T8 = (900, 330, 20), (920, 860, 20)
    linfocito(e, T4, 150, COL["T"], semilla=4)
    linfocito(e, T8, 150, CD8, semilla=5)
    # moléculas en la sinapsis DC–CD4
    for k, (dx, dy, col, cab) in enumerate([(-170, 60, COL["mhc"], hex2rgb("#c0392b")),
                                            (-140, 130, COL["cd40"], COL["cd40"]),
                                            (-110, 185, hex2rgb("#7f8c8d"), hex2rgb("#2c3e50"))]):
        b = np.array([T4[0] + dx, T4[1] + dy, 160])
        e.esferas(np.array([b + [-28 * t, 14 * t, 0] for t in np.linspace(0, 1, 5)]), 7, col, obj=e.nuevo_obj())
        e.esferas(np.array([b + [-34, 17, 0]]), 13, cab, brillo=0.35)
    for k, (dx, dy, col) in enumerate([(-130, 45, COL["tcr"]), (-100, 120, COL["cd40l"]), (-70, 175, hex2rgb("#16a085"))]):
        b = np.array([T4[0] + dx, T4[1] + dy, 170])
        e.esferas(np.array([b + [-22 * t, 11 * t, 0] for t in np.linspace(0, 1, 5)]), 7, col, obj=e.nuevo_obj())
    # sinapsis DC–CD8
    for k, (dx, dy, col, cab) in enumerate([(-175, -40, COL["mhc"], hex2rgb("#c0392b")),
                                            (-150, -110, hex2rgb("#7f8c8d"), hex2rgb("#2c3e50"))]):
        b = np.array([T8[0] + dx, T8[1] + dy, 160])
        e.esferas(np.array([b + [-28 * t, -12 * t, 0] for t in np.linspace(0, 1, 5)]), 7, col, obj=e.nuevo_obj())
        e.esferas(np.array([b + [-34, -15, 0]]), 13, cab, brillo=0.35)
    for k, (dx, dy, col) in enumerate([(-135, -30, COL["tcr"]), (-110, -100, hex2rgb("#16a085"))]):
        b = np.array([T8[0] + dx, T8[1] + dy, 170])
        e.esferas(np.array([b + [-22 * t, -10 * t, 0] for t in np.linspace(0, 1, 5)]), 7, col, obj=e.nuevo_obj())
    # IL-2 del CD4 al CD8
    for k in range(16):
        t = rng.uniform(0, 1)
        q = np.array([1080 + rng.normal(0, 25), 470 + t * 260, 150])
        e.esferas(np.array([q]), 9, hex2rgb("#f1c40f"), brillo=0.5)
    # citocinas de la DC (señal 3)
    gotas(e, rng, (420, 390), 10, 50, hex2rgb("#e67e22"), r=8, z=150)
    img = e.render()

    fig, ax = lienzo(100, 56)
    ext = poner(ax, img, 38, 28, 74)
    P = Lienzo(ext, W, H)
    rotulo(ax, "célula dendrítica (APC)", P(260, 980), P(450, 720), color=NAR_OSC)
    rotulo(ax, "T CD4⁺ virgen", P(1100, 120), P(960, 220), color=VERDE_OSC)
    rotulo(ax, "T CD8⁺ virgen", P(1140, 1070), P(980, 980), color=TEAL_OSC)
    rotulo(ax, "SEÑAL 1: TCR + péptido–MHC", P(620, 90), P(710, 390), color="#9a7d12", fs=5.9)
    rotulo(ax, "SEÑAL 2: CD28 + B7 (CD80/86)", P(1230, 320), P(790, 512), color=GRIS_OSC, fs=5.9)
    rotulo(ax, "SEÑAL 3: citocinas\n(orientan el programa)", P(200, 300), P(410, 390), color=NAR_OSC, fs=5.9)
    rotulo(ax, "CD40L–CD40: el CD4\n«licencia» a la DC", P(1260, 470), P(780, 455), color=ROJO_OSC, fs=5.9)
    rotulo(ax, "IL-2 del CD4\nal CD8", P(1300, 650), P(1090, 610), color=OCRE, fs=5.9)
    rotulo(ax, "MHC-I + péptido", P(500, 1060), P(745, 838), color="#9a7d12", fs=5.9)
    # recuadro con la sinapsis molecular real (t16)
    from t16_3d import sinapsis
    simg, m, pos = sinapsis()
    ext2 = poner(ax, simg, 86, 28, 27)
    S = Lienzo(ext2, simg.shape[1], simg.shape[0])

    def A(pw):
        q = m.a_px(np.asarray(pw, float))[0]
        return S(q[0], q[1])
    ax.add_patch(Rectangle((ext2[0], ext2[2] + 1), ext2[1] - ext2[0], ext2[3] - ext2[2] - 2, fc="none",
                           ec="#9aa3b2", lw=0.8, ls="--", zorder=1))
    nombre(ax, "ZOOM: estructuras reales", (86, ext2[3] + 1.2), color=GRIS_OSC, fs=6.2)
    rotulo(ax, "MHC-II", A((-215, 60, 0)), A(pos["mhc"]), color="#9a7d12", fs=5.8)
    rotulo(ax, "péptido", A((-215, 105, 0)), A(pos["pep"]), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "TCR", A((-215, pos["tcr"][1], 0)), A(pos["tcr"]), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "CD40", A((215, 30, 0)), A(pos["cd40"]), color=AZ_OSC, fs=5.8)
    rotulo(ax, "CD40L", A((215, pos["cd40l"][1] + 20, 0)), A(pos["cd40l"]), color=ROJO_OSC, fs=5.8)
    nombre(ax, "membrana del CD4", A((0, pos["memT"][1] + 30, 0)), color=VERDE_OSC, fs=5.6)
    nombre(ax, "membrana de la APC", A((0, -32, 0)), color="#7a5a1c", fs=5.6)
    guardar_fig(fig, "02_senales.png")


# ================================================================== 03 citotoxicidad: gránulos y Fas–FasL
def citotoxicidad():
    W, H = 1700, 1000
    e = Escena(W, H)
    rng = np.random.default_rng(3)
    # CTL a la izquierda (cortado para ver gránulos polarizados hacia la diana)
    C = (520, 500, 0)
    e.celula(C, 300, CD8, corte="arriba-derecha", citoplasma=hex2rgb("#e3f3ef"), semilla=4,
             nucleo=(-40, 60, 110, hex2rgb("#2f7f74")))
    for _ in range(26):
        dx, dy = rng.uniform(90, 280), rng.uniform(-260, -20)
        if np.hypot(dx, dy) < 280:
            e.esferas(np.array([[C[0] + dx, C[1] + dy, 120]]), 13, GRAN, brillo=0.45)
    # diana a la derecha
    D = (1260, 520, 0)
    e.celula(D, 300, INFECT, semilla=5, bultos=0.05)
    for k in range(6):
        virus(e, (D[0] + rng.uniform(-150, 150), D[1] + rng.uniform(-200, 200), 280), 14, semilla=30 + k, espiculas=18)
    # hendidura sináptica: perforina en la membrana de la diana + granzimas entrando
    for k, y in enumerate(np.linspace(300, 560, 4)):
        poro_mac(e, (968, y, 240), r=12, n=11, color=hex2rgb("#2e86c1"))
    for k in range(18):
        e.esferas(np.array([[880 + rng.uniform(0, 130), rng.uniform(300, 580), 260]]), 6.5, hex2rgb("#e67e22"),
                  brillo=0.45)
    # Fas–FasL abajo
    for y in (720, 790):
        b = np.array([818, y, 200])
        e.esferas(np.array([b + [36 * t, 0, 0] for t in np.linspace(0, 1, 5)]), 7, hex2rgb("#d35454"), obj=e.nuevo_obj())
        e.esferas(np.array([b + [48, 0, 0]]), 13, hex2rgb("#d35454"), brillo=0.35)
        b2 = np.array([975, y, 200])
        e.esferas(np.array([b2 - [36 * t, 0, 0] for t in np.linspace(0, 1, 5)]), 7, hex2rgb("#6c8ebf"), obj=e.nuevo_obj())
        e.esferas(np.array([b2 - [48, 0, 0]]), 13, hex2rgb("#6c8ebf"), brillo=0.35)
    # diana pequeña ya apoptótica (resultado)
    apoptotica(e, (1560, 880, 40), 90, semilla=7)
    img = e.render()

    fig, ax = lienzo(100, 60)
    ext = poner(ax, img, 50, 30, 100)
    P = Lienzo(ext, W, H)
    rotulo(ax, "linfocito T CD8⁺ citotóxico (CTL)", P(330, 930), P(400, 760), color=TEAL_OSC)
    rotulo(ax, "gránulos polarizados\nhacia la diana", P(640, 90), P(680, 300), color=ROJO_OSC)
    rotulo(ax, "célula infectada (diana)", P(1360, 120), P(1300, 260), color=ROJO_OSC)
    rotulo(ax, "PERFORINA: abre poros\nen la membrana", P(990, 70), P(968, 300), color=AZ_OSC, fs=5.9)
    rotulo(ax, "GRANZIMAS: entran al citosol\ny activan la apoptosis", P(1200, 940), P(940, 520), color=NAR_OSC, fs=5.9)
    rotulo(ax, "FasL (CTL)", P(620, 890), P(850, 790), color=ROJO_OSC, fs=5.9)
    rotulo(ax, "Fas / CD95 (diana) →\nFADD → caspasas", P(1100, 860), P(940, 790), color=AZ_OSC, fs=5.9)
    rotulo(ax, "resultado: apoptosis", P(1580, 720), P(1560, 820), color=GRIS_OSC, fs=5.9)
    nombre(ax, "sinapsis", P(900, 640), color=GRIS_OSC, fs=5.6)
    guardar_fig(fig, "03_citotoxicidad.png")


# ================================================================== 04 memoria o agotamiento CD8
def agotamiento():
    W, H = 1800, 900
    e = Escena(W, H)
    rng = np.random.default_rng(4)
    # efector central izquierda
    linfocito(e, (200, 450, 0), 110, CD8, semilla=1)
    # arriba: el antígeno se elimina → memoria
    for k, (x, y) in enumerate([(700, 200), (820, 150), (790, 270)]):
        linfocito(e, (x, y, 0), 60, COL["memoria"], semilla=10 + k)
    for k, (x, y) in enumerate([(620, 330), (560, 260)]):
        apoptotica(e, (x, y, 0), 40, semilla=20 + k)
    # abajo: antígeno persistente → agotado con receptores inhibidores
    A = (1000, 690, 0)
    e.celula(A, 130, AGOT, semilla=5, bultos=0.04)
    receptores_sup(e, A, 130, 6, hex2rgb("#c97a70"), PD1, desde=-60, hasta=60, largo=28, rcab=10)
    receptores_sup(e, A, 130, 5, hex2rgb("#a58bbd"), TIM3, desde=90, hasta=160, largo=26, rcab=10)
    receptores_sup(e, A, 130, 5, hex2rgb("#e5b26a"), LAG3, desde=200, hasta=280, largo=26, rcab=10)
    # célula infectada crónicamente con PD-L1
    I = (1450, 690, 0)
    e.celula(I, 150, INFECT, semilla=6)
    receptores_sup(e, I, 150, 7, hex2rgb("#e3a89a"), PDL1, desde=130, hasta=230, largo=26, rcab=10)
    for k in range(5):
        virus(e, (I[0] + rng.uniform(-60, 110), I[1] + rng.uniform(-110, 110), 200), 14, semilla=40 + k, espiculas=18)
    img = e.render()

    fig, ax = lienzo(100, 52)
    ext = poner(ax, img, 50, 26, 100)
    P = Lienzo(ext, W, H)
    flecha3d(ax, P(330, 380), P(520, 230), "#9a7d12", lw=2)
    flecha3d(ax, P(330, 520), P(830, 690), GRIS_OSC, lw=2)
    rotulo(ax, "CD8 efector", P(200, 640), P(200, 560), color=TEAL_OSC)
    titulo_panel(ax, *P(1260, 110), "ANTÍGENO ELIMINADO", "#9a7d12", fs=7)
    rotulo(ax, "contracción: la mayoría\nmuere por apoptosis", P(450, 110), P(560, 250), color=GRIS_OSC, fs=5.9)
    rotulo(ax, "quedan células de memoria\nque responden de nuevo", P(1180, 230), P(860, 200), color=OCRE, fs=5.9)
    titulo_panel(ax, *P(1240, 440), "ANTÍGENO PERSISTENTE", ROJO_OSC, fs=7)
    rotulo(ax, "CD8 agotado: menos proliferación,\ncitocinas y citotoxicidad", P(800, 880), P(960, 800), color=GRIS_OSC,
           fs=5.9)
    rotulo(ax, "PD-1", P(1230, 530), P(1150, 610), color=ROJO_OSC, fs=5.9)
    rotulo(ax, "TIM-3", P(870, 500), P(940, 560), color=MOR_OSC, fs=5.9)
    rotulo(ax, "LAG-3", P(780, 720), P(860, 700), color=NAR_OSC, fs=5.9)
    rotulo(ax, "PD-L1", P(1330, 470), P(1300, 600), color=ROJO_OSC, fs=5.9)
    rotulo(ax, "infección crónica", P(1600, 880), P(1500, 820), color=ROJO_OSC, fs=5.9)
    guardar_fig(fig, "04_agotamiento.png")


# ================================================================== 05 memoria específica: X conocido + Y nuevo
def memoria_xy():
    e = Escena(420, 420)
    linfocito(e, (210, 210, 0), 120, COL["memoria"], semilla=4)
    img_m = e.render()
    e = Escena(420, 420)
    linfocito(e, (210, 210, 0), 120, COL["B"], semilla=6)
    img_b = e.render()
    e = Escena(460, 420)
    plasmatica(e, (230, 210, 0), 130, semilla=5)
    img_p = e.render()
    fig, ax = lienzo(100, 50)
    axg = fig.add_axes([0.07, 0.12, 0.62, 0.8])
    t = np.linspace(0, 70, 700)

    def curva(t0, alto, sube, baja):
        return np.where(t > t0, alto * (1 - np.exp(-(t - t0) / sube)) * np.exp(-np.clip(t - t0 - 3 * sube, 0, None) / baja), 0)
    x1 = curva(6, 1.0, 2.5, 7)
    x2 = curva(37, 7.0, 1.0, 14)
    y1 = curva(42, 1.0, 2.5, 7)
    axg.fill_between(t, x1 + x2, color="#c8d8f2", alpha=0.6)
    axg.plot(t, x1 + x2, color="#2f6bc4", lw=2.6)
    axg.fill_between(t, y1, color="#f6d0c6", alpha=0.7)
    axg.plot(t, y1, color="#c0392b", lw=2.4)
    axg.annotate("", (3, 0.05), (3, 2.0), arrowprops=dict(arrowstyle="-|>", color="#2f6bc4", lw=1.6))
    axg.text(3.6, 2.1, "1.er contacto\ncon X", color="#2f6bc4", fontsize=6.5, ha="left", fontweight="bold")
    axg.annotate("", (34, 0.05), (34, 2.0), arrowprops=dict(arrowstyle="-|>", color=GRIS_OSC, lw=1.6))
    axg.text(33.4, 2.1, "X otra vez\n+ Y nuevo", color=GRIS_OSC, fontsize=6.5, ha="right", fontweight="bold")
    axg.text(11, 1.35, "primaria anti-X", fontsize=6.6, color="#2f6bc4", fontweight="bold", ha="center")
    axg.text(55, 5.6, "SECUNDARIA anti-X:\nantes, más alta y más afín", fontsize=6.8, color="#2f6bc4",
             fontweight="bold", ha="center")
    axg.annotate("PRIMARIA anti-Y: no hereda\nla memoria de X", (46, 0.8), (22, 3.4), fontsize=6.6, color="#c0392b",
                 fontweight="bold", ha="center", arrowprops=dict(arrowstyle="-|>", color="#c0392b", lw=1.2))
    axg.set_xlabel("tiempo (días)  →", fontsize=7)
    axg.set_ylabel("anticuerpo en sangre", fontsize=7)
    axg.set_xticks([]); axg.set_yticks([])
    for sp in ("top", "right"):
        axg.spines[sp].set_visible(False)
    poner(ax, img_m, 79, 38, 12)
    poner(ax, img_p, 92, 38, 12)
    poner(ax, img_b, 85.5, 16, 11)
    nombre(ax, "B memoria anti-X:\nse reactiva rápido", (79, 30), color=OCRE, fs=6)
    nombre(ax, "nuevas\nplasmáticas", (92, 30.5), color=MOR_OSC, fs=6)
    nombre(ax, "B virgen anti-Y: empieza de cero\n(respuesta primaria)", (85.5, 8.5), color=AZ_OSC, fs=6)
    guardar_fig(fig, "05_memoria_xy.png")


# ================================================================== 06 activa / pasiva × natural / artificial
def inmunizacion():
    fig, ax = lienzo(100, 66)
    # células y moléculas reutilizadas en los 4 paneles
    def panel_activa(infeccion):
        e = Escena(900, 520)
        rng = np.random.default_rng(1 if infeccion else 2)
        if infeccion:
            for k in range(5):
                virus(e, (100 + 40 * k, 120 + 50 * (k % 2), 40), 20, semilla=k, espiculas=24)
        else:
            for k in range(7):  # vacuna: virus inactivados/partículas + adyuvante
                q = (90 + 35 * k, 120 + 40 * (k % 2), 40)
                e.celula(q, 16, hex2rgb("#c9a49a"), semilla=k, bultos=0.08)
            gotas(e, rng, (180, 260), 12, 40, ALUM, r=9, z=40)
        dendritica(e, (330, 330, 0), 46, semilla=3, largo=110)
        linfocito(e, (530, 220, 0), 60, COL["B"], semilla=4)
        linfocito(e, (520, 410, 0), 52, COL["T"], semilla=5)
        plasmatica(e, (720, 170, 0), 70, semilla=6)
        linfocito(e, (740, 390, 0), 56, COL["memoria"], semilla=7)
        for k, (x, y, a) in enumerate([(840, 90, 20), (850, 250, -30)]):
            poner_igg(e, (x, y, 40), 0.3, ang=a)
        return e.render()

    def panel_pasiva(materna):
        e = Escena(900, 520)
        if materna:
            e.celula((200, 280, -100), 210, hex2rgb("#f4c7b8"), semilla=1, bultos=0.03)  # placenta/epitelio materno
            for k, (x, y, a) in enumerate([(150, 200, 10), (240, 260, -20), (170, 340, 40)]):
                poner_igg(e, (x, y, 140), 0.32, ang=a)
            for k, (x, y, a) in enumerate([(520, 160, 70), (600, 280, 100), (520, 380, 80)]):
                poner_igg(e, (x, y, 40), 0.32, ang=a)
            e.celula((780, 300, -60), 110, hex2rgb("#f7d7c4"), semilla=2, bultos=0.03)
        else:
            for k in range(6):  # toxinas/veneno neutralizados por anticuerpos administrados
                q = np.array([420 + 80 * (k % 3), 160 + 160 * (k // 3), 30])
                e.celula(tuple(q), 22, hex2rgb("#7d3c98"), semilla=k, bultos=0.15)
                poner_igg(e, tuple(q + [0, -70, 40]), 0.3, ang=180)
            for k, (x, y, a) in enumerate([(140, 150, 30), (220, 300, -40), (130, 380, 15), (760, 420, 60)]):
                poner_igg(e, (x, y, 40), 0.3, ang=a)
        return e.render()

    cel = [(panel_activa(True), 25.5, 46, "ACTIVA NATURAL", "infección → mis linfocitos\nfabrican anticuerpos y memoria"),
           (panel_activa(False), 74.5, 46, "ACTIVA ARTIFICIAL", "VACUNA → mis linfocitos\nfabrican anticuerpos y memoria"),
           (panel_pasiva(True), 25.5, 14, "PASIVA NATURAL", "IgG materna por la placenta\n(e IgA del calostro): sin memoria"),
           (panel_pasiva(False), 74.5, 14, "PASIVA ARTIFICIAL", "suero o inmunoglobulina →\nneutraliza YA, dura semanas")]
    for img, x, y, tit, sub in cel:
        ext = poner(ax, img, x, y + 1.5, 44)
        ax.add_patch(FancyBboxPatch((x - 23.5, y - 13.2), 47, 30, boxstyle="round,pad=0.4", fc="#f7f9fc" if "ACTIVA" in tit
                                    else "#fdf6f2", ec="#b9c3d1", lw=0.9, zorder=0.3))
        titulo_panel(ax, x, y + 15.2, tit, AZ_OSC if "ACTIVA" in tit else ROJO_OSC, fs=7.2)
        nombre(ax, sub, (x, y - 10.6), color=GRIS_OSC, fs=5.9)
        P = Lienzo(ext, 900, 520)
        if tit == "ACTIVA NATURAL":
            rotulo(ax, "virus", P(80, 40), P(130, 120), color=ROJO_OSC, fs=5.6)
        if tit == "ACTIVA ARTIFICIAL":
            rotulo(ax, "antígeno vacunal", P(150, 40), P(170, 120), color=ROJO_OSC, fs=5.6)
            rotulo(ax, "adyuvante", P(60, 330), P(160, 270), color=GRIS_OSC, fs=5.6)
        if "ACTIVA" in tit:
            rotulo(ax, "DC", P(280, 470), P(330, 360), color=NAR_OSC, fs=5.6)
            rotulo(ax, "B", P(600, 280), P(560, 240), color=AZ_OSC, fs=5.6)
            rotulo(ax, "T", P(600, 470), P(550, 430), color=VERDE_OSC, fs=5.6)
            rotulo(ax, "plasmática", P(860, 170), P(760, 170), color=MOR_OSC, fs=5.6)
            rotulo(ax, "memoria", P(860, 460), P(770, 410), color=OCRE, fs=5.6)
        if tit == "PASIVA NATURAL":
            rotulo(ax, "madre", P(130, 480), P(160, 400), color=ROJO_OSC, fs=5.6)
            rotulo(ax, "IgG que cruza (FcRn)", P(560, 60), P(560, 150), color=AZ_OSC, fs=5.6)
            rotulo(ax, "feto", P(830, 470), P(790, 400), color=ROJO_OSC, fs=5.6)
        if tit == "PASIVA ARTIFICIAL":
            rotulo(ax, "toxina o veneno\nneutralizado", P(800, 260), P(600, 320), color=MOR_OSC, fs=5.6)
            rotulo(ax, "anticuerpos\nadministrados", P(170, 60), P(150, 140), color=AZ_OSC, fs=5.6)
    jeringa(ax, 60, 61.2, largo=7, alto=1.8, contenido="#c9a49a", ang=0)
    jeringa(ax, 60, 29.2, largo=7, alto=1.8, contenido="#2f6bc4", ang=0)
    guardar_fig(fig, "06_inmunizacion.png")


def virion(e, c, R, cuerpo, espiga, n=40, semilla=0, glicanos=False, faltan=0.0):
    """Virus envuelto con espículas de color elegido (para variantes)."""
    rng = np.random.default_rng(semilla)
    e.celula(c, R, cuerpo, semilla=semilla, bultos=0.04)
    v = rng.normal(size=(n, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
    v = v[v[:, 2] > -0.3]
    puntas = []
    for u in v:
        if rng.random() < faltan:
            continue
        cc = np.asarray(c, float)
        e.esferas(np.array([cc + u * R * (1 + 0.12 * t) for t in np.linspace(0, 1, 4)]), R * 0.05, cuerpo * 0.85,
                  obj=e.nuevo_obj())
        e.esferas(np.array([cc + u * R * 1.3]), R * 0.13, espiga, obj=e.nuevo_obj(), brillo=0.3)
        if glicanos:
            for k in range(3):
                w = rng.normal(size=3); w -= w.dot(u) * u; w /= np.linalg.norm(w)
                e.esferas(np.array([cc + u * R * 1.32 + w * R * 0.13]), R * 0.05, hex2rgb("#f4f6f7"), brillo=0.5)
        puntas.append(cc + u * R * 1.3)
    return np.array(puntas)


def adenovirus(e, c, R, semilla=0):
    """Vector adenovírico: cápside icosaédrica (bolitas) con fibras y botón en los vértices."""
    p = (1 + 5 ** 0.5) / 2
    V = np.array([[-1, p, 0], [1, p, 0], [-1, -p, 0], [1, -p, 0], [0, -1, p], [0, 1, p], [0, -1, -p], [0, 1, -p],
                  [p, 0, -1], [p, 0, 1], [-p, 0, -1], [-p, 0, 1]], float)
    V /= np.linalg.norm(V, axis=1)[:, None]
    V = V @ rot_y(20).T @ rot_x(15).T
    cc = np.asarray(c, float)
    # caras: bolitas sobre la esfera proyectada a icosaedro (aprox.)
    rng = np.random.default_rng(semilla)
    pts = rng.normal(size=(900, 3)); pts /= np.linalg.norm(pts, axis=1)[:, None]
    pts = pts[pts[:, 2] > -0.2]
    d = np.max(pts @ V.T, axis=1)
    pts = pts / d[:, None] * 0.93
    e.esferas(cc + pts * R, R * 0.085, hex2rgb("#9bb7d4"), obj=e.nuevo_obj(), brillo=0.35)
    for v in V:
        if v[2] < -0.3:
            continue
        e.esferas(np.array([cc + v * R * (1 + 0.4 * t) for t in np.linspace(0, 1, 8)]), R * 0.035,
                  hex2rgb("#5d7f99"), obj=e.nuevo_obj())
        e.esferas(np.array([cc + v * R * 1.45]), R * 0.11, hex2rgb("#e67e22"), brillo=0.35)


def vlp(e, c, R, color, semilla=0):
    """Partícula similar a virus (VLP) de proteína recombinante: esfera de capsómeros."""
    n = 220
    i = np.arange(n) + 0.5
    phi = np.arccos(1 - 2 * i / n); th = np.pi * (1 + 5 ** 0.5) * i
    u = np.stack([np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)], 1)
    u = u[u[:, 2] > -0.2]
    e.esferas(np.asarray(c, float) + u * R, R * 0.14, color, obj=e.nuevo_obj(), brillo=0.35)


# ================================================================== 07 plataformas vacunales
def plataformas():
    W, H = 2000, 640
    e = Escena(W, H)
    rng = np.random.default_rng(7)
    Y = 330
    virion(e, (130, Y, 0), 80, COL["virus"], ESPIGA, n=60, semilla=1)                       # atenuado
    virion(e, (360, Y, 0), 80, hex2rgb("#b9a9a5"), hex2rgb("#7f6f6a"), n=60, semilla=2, faltan=0.35)  # inactivado
    bacteria(e, (580, Y, 0), 95, 40, semilla=3, color=hex2rgb("#c9b38f"))                    # bacteria muerta/atenuada
    # toxoide: proteína (toxina) plegada
    for k in range(14):
        q = np.array([800, Y, 0]) + rng.normal(0, 28, 3) * [1.3, 1, 0.6]
        e.esferas(np.array([q]), 24, hex2rgb("#8e6fb5"), obj=1000, brillo=0.3)
    # conjugado: polisacárido rojo unido a proteína verde
    pts = np.array([[960 + 14 * k, Y - 60 + 9 * np.sin(k / 1.5) * 3, 20] for k in range(9)])
    e.esferas(pts, 11, hex2rgb("#b5452f"), obj=e.nuevo_obj(), brillo=0.3)
    e.celula((1110, Y + 10, 0), 50, hex2rgb("#7cc47f"), semilla=5, bultos=0.08)
    vlp(e, (1290, Y, 0), 72, hex2rgb("#e5b84a"), semilla=6)                                   # subunidad / VLP
    adenovirus(e, (1500, Y, 0), 68, semilla=7)                                                # vector
    anillo_adn(e, (1700, Y, 0), 62, [(0.25, hex2rgb("#c0392b")), (0.75, hex2rgb("#5d6d7e"))], radio=9, n_vueltas=10)
    lnp(e, (1890, Y, 0), 80, semilla=8)
    img = e.render()

    fig, ax = lienzo(100, 34)
    ext = poner(ax, img, 50, 16.5, 100)
    P = Lienzo(ext, W, H)
    for x0, x1, tit, col, bg in ((20, 680, "1 · MICROORGANISMO COMPLETO", ROJO_OSC, "#fbf1ee"),
                                 (700, 1390, "2 · COMPONENTE SELECCIONADO", MOR_OSC, "#f5f0fa"),
                                 (1410, 1990, "3 · INSTRUCCIÓN GENÉTICA", AZ_OSC, "#eef4fb")):
        ax.add_patch(FancyBboxPatch(P(x0, 600), *(np.subtract(P(x1, 70), P(x0, 600))), boxstyle="round,pad=0.3",
                                    fc=bg, ec="none", zorder=0.25))
        titulo_panel(ax, *P((x0 + x1) / 2, 40), tit, col, fs=6.8)
    for x, s, col in ((130, "vivo atenuado\n(sarampión, rubéola,\nparotiditis, polio oral)", ROJO_OSC),
                      (360, "inactivado o muerto\n(polio inyectable,\nrabia, gripe)", GRIS_OSC),
                      (580, "bacteria muerta\no atenuada\n(BCG, cólera)", NAR_OSC),
                      (800, "toxoide\n(tétanos, difteria)", MOR_OSC),
                      (1040, "conjugada: polisacárido\n+ proteína (Hib,\nneumococo)", ROJO_OSC),
                      (1290, "subunidad\nrecombinante\n(hepatitis B, VPH)", OCRE),
                      (1500, "vector vírico no\nreplicante (COVID-19,\nébola)", AZ_OSC),
                      (1700, "ADN\n(plásmido)", GRIS_OSC),
                      (1890, "ARNm en\nnanopartícula\nlipídica (COVID-19)", ROJO_OSC)):
        nombre(ax, s, P(x, 540), color=col, fs=5.5)
    guardar_fig(fig, "07_plataformas.png")


# ================================================================== 08 adyuvantes
def adyuvante():
    W, H = 1900, 900
    e = Escena(W, H)
    rng = np.random.default_rng(8)
    # lugar de inyección (músculo/dermis) a la izquierda
    for k in range(26):
        q = np.array([rng.uniform(80, 560), rng.uniform(260, 760), 30])
        e.celula(tuple(q), rng.uniform(18, 26), ALUM, semilla=k, bultos=0.18)
        for j in range(4):  # antígeno adsorbido
            u = rng.normal(size=3); u /= np.linalg.norm(u)
            e.esferas(np.array([q + u * 22 + [0, 0, 10]]), 7, hex2rgb("#c0392b"), brillo=0.4)
    for k in range(10):  # gotitas de emulsión (MF59/AS03)
        e.celula((rng.uniform(100, 540), rng.uniform(300, 760), 60), rng.uniform(12, 20), hex2rgb("#f9e79f"), semilla=50 + k,
                 bultos=0.01)
    dendritica(e, (650, 520, 40), 60, semilla=2, largo=170)
    macrofago(e, (380, 820, 0), 55, semilla=3, pliegues=7)
    gotas(e, rng, (560, 330), 14, 50, hex2rgb("#e67e22"), r=8, z=120)
    # linfático y ganglio
    t = np.linspace(0, 1, 60)
    e.esferas(np.stack([780 + t * 420, 500 - np.sin(t * np.pi) * 160, np.full(60, -60.0)], 1), 36, hex2rgb("#d8e8e4"),
              obj=e.nuevo_obj(), brillo=0.1)
    dendritica(e, (1000, 360, 0), 28, semilla=4, largo=70)
    e.celula((1530, 470, -320), 320, hex2rgb("#e3efdd"), semilla=5, bultos=0.02)
    dendritica(e, (1400, 470, 150), 46, semilla=6, largo=110)
    for k, (x, y) in enumerate([(1560, 360), (1620, 450), (1570, 560), (1690, 360), (1700, 560)]):
        linfocito(e, (x, y, 160), 40, COL["T"] if k % 2 else COL["B"], semilla=10 + k)
    plasmatica(e, (1650, 680, 140), 50, semilla=20)
    linfocito(e, (1780, 470, 140), 40, COL["memoria"], semilla=21)
    img = e.render()

    fig, ax = lienzo(100, 50)
    ext = poner(ax, img, 50, 25, 100)
    P = Lienzo(ext, W, H)
    ax.add_patch(Polygon([P(0, 200), P(760, 200), P(760, H), P(0, H)], closed=True, fc=TEJ_BG, ec="none", zorder=0.2))
    titulo_panel(ax, *P(380, 150), "1 · ACTIVAR LA INNATA (lugar de inyección)", ROJO_OSC, fs=6.8)
    titulo_panel(ax, *P(1000, 120), "2 · MOVILIZAR LAS APC", TEAL_OSC, fs=6.8)
    titulo_panel(ax, *P(1560, 90), "3 · AMPLIFICAR T Y B (ganglio)", VERDE_OSC, fs=6.8)
    rotulo(ax, "sal de aluminio (alumbre)\ncon el antígeno pegado", P(170, 225), P(118, 310), color=GRIS_OSC, fs=5.9)
    rotulo(ax, "emulsión aceite en agua\ncon escualeno (MF59, AS03)", P(560, 870), P(430, 700), color=OCRE, fs=5.9)
    rotulo(ax, "DC activada: señales\n«tipo PAMP» → CD80/86", P(820, 760), P(680, 560), color=NAR_OSC, fs=5.9)
    rotulo(ax, "citocinas y quimiocinas\nlocales: reclutan más células", P(560, 225), P(600, 330), color=NAR_OSC, fs=5.9)
    rotulo(ax, "macrófago", P(170, 860), P(340, 850), color=NAR_OSC, fs=5.9)
    rotulo(ax, "la DC viaja por el\nlinfático al ganglio", P(1050, 560), P(1000, 400), color=TEAL_OSC, fs=5.9)
    rotulo(ax, "más T y B activados", P(1800, 250), P(1690, 340), color=VERDE_OSC, fs=5.9)
    rotulo(ax, "plasmáticas y memoria", P(1720, 870), P(1650, 700), color=MOR_OSC, fs=5.9)
    guardar_fig(fig, "08_adyuvante.png")


def ribosoma(e, c, r=22):
    e.celula((c[0], c[1] - r * 0.55, c[2]), r * 0.75, hex2rgb("#7f8c8d"), semilla=int(c[0]), bultos=0.12)
    e.celula((c[0], c[1] + r * 0.35, c[2] + 3), r, hex2rgb("#95a5a6"), semilla=int(c[0]) + 1, bultos=0.12)


def proteasoma(e, c, r=26, n=4):
    for k in range(n):
        a = np.linspace(0, 2 * np.pi, 12, endpoint=False)
        y = c[1] + (k - (n - 1) / 2) * r * 0.55
        e.esferas(np.stack([c[0] + r * np.cos(a), np.full(12, y), c[2] + r * np.sin(a)], 1), r * 0.3,
                  hex2rgb("#7d6608") if k in (0, n - 1) else hex2rgb("#b7950b"), obj=e.nuevo_obj(), brillo=0.3)


# ================================================================== 09 vacuna de ARNm
def arnm():
    W, H = 1900, 1250
    e = Escena(W, H)
    rng = np.random.default_rng(9)
    # construcción del ARNm arriba: cap 5' · UTR · ORF · UTR · poly(A)
    seg = [(200, 260, hex2rgb("#2c3e50")), (260, 420, hex2rgb("#f39c12")), (420, 1260, ARN),
           (1260, 1420, hex2rgb("#f39c12")), (1420, 1720, hex2rgb("#2980b9"))]
    for x0, x1, col in seg:
        xs = np.arange(x0, x1, 7)
        e.esferas(np.stack([xs, 90 + 10 * np.sin(xs / 40), np.full(len(xs), 40)], 1), 9, col, obj=e.nuevo_obj(), brillo=0.3)
    e.esferas(np.array([[200, 90, 50]]), 20, hex2rgb("#2c3e50"), brillo=0.35)
    for x in np.arange(500, 1250, 55):  # nucleósidos modificados (marcas)
        e.esferas(np.array([[x, 72 + 10 * np.sin(x / 40), 60]]), 6, hex2rgb("#f4f6f7"), brillo=0.5)
    f = lambda x: 470 + 30 * np.sin(x / 260)
    membrana_curva(e, f, 0, W, z=40)
    # fuera: LNP llegando, linfocito B y CD8
    lnp(e, (220, 300, 60), 70, semilla=1)
    linfocito(e, (1000, 290, 0), 95, COL["B"], semilla=2)
    linfocito(e, (1620, 300, 0), 100, CD8, semilla=3)
    linfocito(e, (560, 300, 0), 85, COL["T"], semilla=4)
    # proteína (espícula) expuesta / liberada → BCR del B
    for k, x in enumerate((900, 1080)):
        cadena(e, [(x, f(x) - 14, 80), (x, f(x) - 60, 80)], 6, hex2rgb("#c0392b"))
        e.esferas(np.array([[x, f(x) - 72, 90]]), 18, ESPIGA, brillo=0.35)
    # MHC-I con péptido bajo el CD8 y MHC-II bajo el CD4
    for x, col in ((1600, COL["mhc"]), (1660, COL["mhc"]), (540, hex2rgb("#d4ac0d")), (590, hex2rgb("#d4ac0d"))):
        cadena(e, [(x, f(x) - 10, 90), (x, f(x) - 55, 90)], 7, col)
        e.esferas(np.array([[x, f(x) - 62, 100]]), 9, hex2rgb("#c0392b"), brillo=0.4)
    # dentro: endosoma con LNP y TLR7/8, ARNm al citosol, ribosomas, proteína, proteasoma
    e.celula((330, 760, -40), 140, hex2rgb("#f6efe0"), semilla=5, bultos=0.02)
    lnp(e, (330, 760, 80), 55, semilla=6, corte=False)
    for a in np.radians((200, 230, 260, 290)):
        b = np.array([330 + 132 * np.cos(a), 760 - 132 * np.sin(a), 120])
        u = np.array([-np.cos(a), np.sin(a), 0])
        cadena(e, [b, b + u * 34], 5, hex2rgb("#8e44ad"))
        e.esferas(np.array([b + u * 40]), 10, hex2rgb("#c39bd3"), brillo=0.35)
    t = np.linspace(0, 1, 160)
    xs, ys = 470 + t * 600, 760 - np.sin(t * np.pi * 2) * 70
    e.esferas(np.stack([xs, ys, np.full(160, 70)], 1), 6, ARN, obj=e.nuevo_obj(), brillo=0.3)
    for k, tt in enumerate((0.25, 0.45, 0.65, 0.85)):
        i = int(tt * 159)
        ribosoma(e, (xs[i], ys[i], 90))
        cadena(e, [(xs[i], ys[i] + 26, 95), (xs[i] + 10, ys[i] + 26 + 18 * (k + 1), 95)], 5, hex2rgb("#e67e22"))
    proteasoma(e, (1300, 820, 60), r=42)
    for k in range(6):
        e.esferas(np.array([[1380 + 22 * k, 820 - 50 * k, 90]]), 7, hex2rgb("#c0392b"), brillo=0.4)
    e.celula((950, 1080, -60), 140, hex2rgb("#c9b3d9"), semilla=7, bultos=0.03)
    gotas(e, rng, (550, 990), 10, 50, hex2rgb("#5dade2"), r=8, z=80)
    img = e.render()

    fig, ax = lienzo(100, 66)
    ext = poner(ax, img, 50, 33, 100)
    P = Lienzo(ext, W, H)
    fondos(ax, P, f, W, H, fuera=LUZ_BG, dentro="#fdf5ea")
    ax.add_patch(Polygon([P(0, 0), P(W, 0), P(W, 160), P(0, 160)], closed=True, fc="white", ec="none", zorder=0.21))
    nombre(ax, "cap 5′", P(200, 140), color="#2c3e50", fs=5.8)
    nombre(ax, "5′ UTR", P(340, 140), color=NAR_OSC, fs=5.8)
    nombre(ax, "ORF: codifica el antígeno (p. ej. la espícula)", P(840, 140), color=ROJO_OSC, fs=5.8)
    nombre(ax, "3′ UTR", P(1340, 140), color=NAR_OSC, fs=5.8)
    nombre(ax, "cola poly(A)", P(1570, 140), color=AZ_OSC, fs=5.8)
    rotulo(ax, "nucleósidos modificados:\nmenos TLR7/8", P(1000, 22), P(940, 66), color=GRIS_OSC, fs=5.6)
    rotulo(ax, "nanopartícula lipídica (LNP):\nprotege y entra por endocitosis", P(240, 190), P(230, 270), color=OCRE, fs=5.8)
    rotulo(ax, "endosoma", P(130, 920), P(240, 860), color=GRIS_OSC, fs=5.8)
    rotulo(ax, "TLR7/8 → IFN tipo I\n(INMUNIDAD INNATA)", P(150, 600), P(240, 700), color=MOR_OSC, fs=5.8)
    rotulo(ax, "el ARNm sale\nal citoplasma", P(560, 620), P(520, 720), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "ribosomas: traducen\nel antígeno", P(860, 590), P(745, 725), color=GRIS_OSC, fs=5.8)
    rotulo(ax, "proteasoma → péptidos", P(1420, 990), P(1310, 880), color=OCRE, fs=5.8)
    rotulo(ax, "núcleo", P(1180, 1180), P(1040, 1110), color=MOR_OSC, fs=5.8)
    rotulo(ax, "IFN-I", P(620, 1100), P(560, 1000), color="#2471a3", fs=5.8)
    rotulo(ax, "péptido en MHC-I", P(1760, 620), P(1665, 410), color="#9a7d12", fs=5.8)
    rotulo(ax, "CD8⁺: CTL con perforina y\ngranzimas (RESPUESTA CELULAR)", P(1620, 175), P(1620, 230), color=TEAL_OSC, fs=5.8)
    rotulo(ax, "antígeno en la superficie\no secretado", P(1290, 560), P(1080, 400), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "linfocito B: anticuerpos\n(RESPUESTA HUMORAL)", P(1000, 175), P(1000, 220), color=AZ_OSC, fs=5.8)
    rotulo(ax, "CD4⁺ por MHC-II:\nayuda al B y al CD8", P(560, 175), P(560, 230), color=VERDE_OSC, fs=5.8)
    guardar_fig(fig, "09_arnm.png")


# ================================================================== 10 inmunidad de rebaño
def rebano():
    fig, ax = lienzo(100, 40)
    SUS, INF, INM = hex2rgb("#e8d7b9"), hex2rgb("#d9483b"), hex2rgb("#4f86c6")
    rng0 = np.random.default_rng(10)
    gx, gy = np.meshgrid(np.arange(7), np.arange(6))
    base = np.c_[gx.ravel() * 80 + 60, gy.ravel() * 80 + 60].astype(float)
    base += rng0.normal(0, 12, base.shape)
    n = len(base)
    for ip, (frac, tit, sub) in enumerate(((0.0, "NADIE INMUNE", "el contagio llega a casi todos"),
                                           (0.4, "POCOS INMUNES", "las cadenas siguen, más despacio"),
                                           (0.8, "MUCHOS INMUNES (> umbral)", "las cadenas se cortan: protege\na los no vacunados"))):
        rng = np.random.default_rng(20 + ip)
        estado = np.zeros(n, int)
        idx = rng.permutation(np.arange(1, n))
        estado[idx[:int(frac * n)]] = 2
        estado[17] = 1
        aristas, frente = [], [17]
        while frente:
            nuevo = []
            for a in frente:
                for b in np.argsort(np.linalg.norm(base - base[a], axis=1))[1:4]:
                    if np.linalg.norm(base[b] - base[a]) < 125:
                        if estado[b] == 0:
                            estado[b] = 1; aristas.append((a, b, True)); nuevo.append(b)
                        elif estado[b] == 2:
                            aristas.append((a, b, False))
            frente = nuevo
        e = Escena(620, 540)
        for k, (x, y) in enumerate(base):
            col = (SUS, INF, INM)[estado[k]]
            e.celula((x, y, 0), 26, col, semilla=k, bultos=0.03)
        img = e.render()
        x0 = 17 + ip * 33
        ext = poner(ax, img, x0, 19, 29)
        P = Lienzo(ext, 620, 540)
        for a, b, ok in aristas:
            pa, pb = np.array(P(*base[a])), np.array(P(*base[b]))
            d = pb - pa; L = np.linalg.norm(d); u = d / L
            if ok:
                ax.annotate("", pb - u * 1.3, pa + u * 1.3, arrowprops=dict(arrowstyle="-|>", color="#c0392b", lw=1.0,
                                                                        mutation_scale=7), zorder=5)
            else:
                m = pa + d * 0.5
                ax.plot([pa[0] + u[0] * 1.3, m[0]], [pa[1] + u[1] * 1.3, m[1]], color="#c0392b", lw=0.9, ls=":", zorder=5)
                ax.plot([m[0] - 0.5, m[0] + 0.5], [m[1] - 0.5, m[1] + 0.5], color="#2a4f91", lw=1.4, zorder=6)
                ax.plot([m[0] - 0.5, m[0] + 0.5], [m[1] + 0.5, m[1] - 0.5], color="#2a4f91", lw=1.4, zorder=6)
        titulo_panel(ax, x0, 36.5, tit, (ROJO_OSC, NAR_OSC, AZ_OSC)[ip], fs=7)
        nombre(ax, sub, (x0, 3), color=GRIS_OSC, fs=5.9)
        if ip == 0:
            rotulo(ax, "primer caso", P(*base[17]) + np.array([0, 2.2]), P(*base[17]), color=ROJO_OSC, fs=5.8)
        if ip == 1:
            for est, txt, col, dx in ((0, "susceptible", NAR_OSC, -9), (1, "infectado", ROJO_OSC, 0), (2, "inmune", AZ_OSC, 9)):
                k = [i for i in range(n) if estado[i] == est and base[i][1] < 140][0] if est != 1 else \
                    [i for i in range(n) if estado[i] == 1][0]
                rotulo(ax, txt, (x0 + dx, 32.5), P(*base[k]), color=col, fs=5.8)
    guardar_fig(fig, "10_rebano.png")


# ================================================================== 11 escape antigénico (VIH) y fallo vacunal
def escape():
    W, H = 1900, 760
    e = Escena(W, H)
    VAR = [hex2rgb("#3d7ac7"), hex2rgb("#27ae60"), hex2rgb("#e67e22"), hex2rgb("#8e44ad")]
    cuerpos = [hex2rgb("#e6c7b6")] * 4
    puntas = []
    for k, (x, y) in enumerate([(260, 380), (720, 380), (1180, 380), (1640, 380)]):
        puntas.append((np.array([x, y, 0]), virion(e, (x, y, 0), 120, cuerpos[k], VAR[k], n=46, semilla=k,
                                                   glicanos=k >= 2)))
    # anticuerpos de la vacuna (dirigidos frente a la variante azul) unidos solo a esa
    c, pv = puntas[0]
    for q in pv[::4][:8]:
        d = q - c; d /= np.linalg.norm(d)
        poner_igg(e, tuple(q + d * 50), 0.36, ang=np.degrees(np.arctan2(d[0], d[1])) + 180)
    for k, (x, y, a) in enumerate([(560, 130, 30), (900, 650, -20), (1010, 140, 60), (1430, 660, 10), (1790, 160, -40)]):
        poner_igg(e, (x, y, 60), 0.36, ang=a)
    img = e.render()
    fig, ax = lienzo(100, 44)
    ext = poner(ax, img, 50, 22, 100)
    P = Lienzo(ext, W, H)
    titulo_panel(ax, *P(260, 50), "VARIANTE DE LA VACUNA", AZ_OSC, fs=6.8)
    titulo_panel(ax, *P(1180, 50), "OTRAS VARIANTES (subtipos A, B, C… y recombinantes)", ROJO_OSC, fs=6.8)
    rotulo(ax, "anticuerpos de la vacuna\nunidos a Env: NEUTRALIZADA", P(260, 720), P(300, 540), color=AZ_OSC, fs=5.9)
    rotulo(ax, "Env mutada: el anticuerpo\nya no la reconoce", P(720, 720), P(760, 560), color=VERDE_OSC, fs=5.9)
    rotulo(ax, "glicanos que tapan\nlos epítopos", P(1180, 720), P(1210, 540), color=GRIS_OSC, fs=5.9)
    rotulo(ax, "anticuerpos libres\nque no protegen", P(1640, 720), P(1430, 660), color=NAR_OSC, fs=5.9)
    guardar_fig(fig, "11_escape.png")


if __name__ == "__main__":
    nombres = sys.argv[1:] or ["viaje", "senales", "citotoxicidad", "agotamiento", "memoria_xy", "inmunizacion",
                               "plataformas", "adyuvante", "arnm", "rebano", "escape"]
    for n in nombres:
        globals()[n]()
        print("ok", n)
