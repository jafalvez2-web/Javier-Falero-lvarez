"""Dibujos 3D (realistas, sin leyendas) del Tema 18 · Respuesta inmunitaria innata e inflamación.
Uso: python3 t18_3d.py [nombre_funcion ...]
Estructuras reales del PDB (carpeta pdb/): 3FXI TLR4-MD-2-LPS · 1B09 proteína C reactiva (pentámero) ·
1CX2 ciclooxigenasa-2 · 1TNF TNF-α (trímero) · 1IGT IgG."""
import os
import sys

import numpy as np
from matplotlib.patches import Polygon, Ellipse, FancyBboxPatch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import lienzo, guardar, nota, titulo_panel, TINTA, GRIS_OSC, AZUL, MORADO, ROJO, VERDE, NARANJA  # noqa
from realista import Escena, hex2rgb, rot_x, rot_y, rot_z, poner  # noqa
from escenas import (COL, rotulo, nombre, Lienzo, Mundo, preparar, poner_igg, linfocito, plasmatica,  # noqa
                     con_granulos, virus, bacteria, macrofago, flecha3d, apoptotica, epitelio, caliciforme,
                     dendritica)

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.join(RAIZ, "inmunologia", "herramientas", "fuentes", "fig_T18")
os.makedirs(OUT, exist_ok=True)

AZ_OSC, VERDE_OSC, ROJO_OSC, MOR_OSC = "#2a4f91", "#256b3d", "#8e2f1f", "#5b3a85"
NAR_OSC, TEAL_OSC, ROSA_OSC, OCRE = "#a0561a", "#1f6b62", "#a8326a", "#9a7d12"
TEJ_BG, LUZ_BG, VASO_BG = "#fbefe9", "#edf4fb", "#fbe3e1"

NEUTRO, NEU_NUC = hex2rgb("#e9dfee"), hex2rgb("#7b5aa6")
HEMATIE = hex2rgb("#d9483b")
C3B, MAC_COL, C5A = hex2rgb("#6ab04c"), hex2rgb("#2e86c1"), hex2rgb("#e67e22")
HONGO = hex2rgb("#e8d9a0")


def guardar_fig(fig, nombre_png):
    guardar(fig, os.path.join(OUT, nombre_png))


def gotas(e, rng, centro, n, radio, color, r=5, z=60):
    for _ in range(n):
        q = np.r_[np.asarray(centro, float)[:2] + rng.normal(0, radio, 2), z]
        e.esferas(np.array([q]), r, color, brillo=0.45)


def cadena(e, pts, r, color, brillo=0.25):
    pts = np.asarray(pts, float)
    out = [pts[0]]
    for a, b in zip(pts[:-1], pts[1:]):
        n = max(2, int(np.linalg.norm(b - a) / (r * 0.6)))
        out += list(np.linspace(a, b, n)[1:])
    e.esferas(np.array(out), r, color, obj=e.nuevo_obj(), brillo=brillo)


def neutrofilo(e, c, R, semilla=0, corte="arriba-derecha"):
    """Neutrófilo cortado: núcleo multilobulado y gránulos."""
    rng = np.random.default_rng(semilla)
    e.celula(c, R, NEUTRO, corte=corte, citoplasma=hex2rgb("#f6f0f8"), semilla=semilla, bultos=0.06)
    sx = 1 if "derecha" in corte else -1
    sy = -1 if "arriba" in corte else 1
    for dx, dy in ((0.25, 0.25), (0.55, 0.3), (0.4, 0.6)):
        e.celula((c[0] + sx * dx * R, c[1] + sy * dy * R, c[2] + 2), R * 0.2, NEU_NUC, semilla=semilla + 3, bultos=0.08)
    for _ in range(18):
        dx, dy = rng.uniform(0.1, 0.85, 2)
        if np.hypot(dx, dy) < 0.85:
            e.esferas(np.array([[c[0] + sx * dx * R, c[1] + sy * dy * R, c[2] + 4]]), R * 0.045, hex2rgb("#c9a2d8"),
                      brillo=0.4)


def opsonizada(e, c, L, R, rng, c3b=24, semilla=0, vertical=False):
    bacteria(e, c, L, R, semilla=semilla, vertical=vertical)
    for _ in range(c3b):
        a = rng.uniform(0, 2 * np.pi)
        rx, ry = (L, R) if not vertical else (R, L)
        q = np.array([c[0] + np.cos(a) * rx * 1.02, c[1] + np.sin(a) * ry * 1.02, c[2] + rng.uniform(0, R * 0.6)])
        e.esferas(np.array([q]), 5.5, C3B, brillo=0.4)


def poro_mac(e, c, r=9, n=10, color=None):
    color = MAC_COL if color is None else color
    a = np.linspace(0, 2 * np.pi, n, endpoint=False)
    e.esferas(np.stack([c[0] + r * np.cos(a), c[1] + r * np.sin(a) * 0.55, np.full(n, c[2])], 1), 3.6, color, brillo=0.4)


def tlr4_mini(esc, base, escala=0.3, hacia=-1):
    """TLR4-MD-2 real (3FXI) clavado en una membrana; hacia=-1 apunta hacia arriba (fuera)."""
    xyz, cad, _ = preparar("3FXI", ["A", "C"], solo_ca=True,
                           abajo=lambda d, mm: (d["cadena"][mm] == "A") & (d["residuo"][mm] > 560))
    q = xyz * escala
    if hacia == -1:
        q[:, 1] *= -1
        q += np.array(base, float) - [0, q[:, 1].max(), 0]
    else:
        q += np.array(base, float) - [0, q[:, 1].min(), 0]
    cols = np.array([hex2rgb("#8e44ad") if c == "A" else hex2rgb("#c39bd3") for c in cad])
    esc.esferas(q, 1.9 * escala * 2.3, cols, obj=esc.nuevo_obj(), brillo=0.3)
    return q


def receptor(esc, base, largo, color, cabeza=None, hacia=-1, r=5.5, rcab=10):
    """Receptor genérico de superficie: tallo de bolas + cabeza."""
    b = np.array(base, float)
    pts = [b + [0, hacia * largo * t, 0] for t in np.linspace(0, 1, 8)]
    esc.esferas(np.array(pts), r, color, obj=esc.nuevo_obj(), brillo=0.3)
    if cabeza is not None:
        esc.esferas(np.array([b + [0, hacia * (largo + rcab * 0.6), 0]]), rcab, cabeza, brillo=0.35)
    return b + [0, hacia * (largo + rcab), 0]


def membrana_curva(e, f, x0, x1, z=40.0, cabeza=None, cola=None, paso=9.0):
    """Bicapa lipídica vista de canto a lo largo de y = f(x): cabezas arriba y abajo, colas en medio."""
    cabeza = hex2rgb("#e9c98a") if cabeza is None else cabeza
    cola = hex2rgb("#f6ead2") if cola is None else cola
    xs = np.arange(x0, x1, paso)
    ys = np.array([f(x) for x in xs])
    dy = np.gradient(ys, xs)
    nrm = np.stack([-dy, np.ones_like(dy)], 1)
    nrm /= np.linalg.norm(nrm, axis=1)[:, None]
    base = np.stack([xs, ys], 1)
    cab, col = [], []
    for sgn in (-1, 1):
        cab.append(base + sgn * 14 * nrm)
        for d in (4.5, 9.0):
            col.append(base + sgn * d * nrm)
    cab, col = np.concatenate(cab), np.concatenate(col)
    e.esferas(np.c_[col, np.full(len(col), z - 4)], 2.6, cola, obj=e.nuevo_obj(), brillo=0.1)
    e.esferas(np.c_[cab, np.full(len(cab), z)], 5.4, cabeza, obj=e.nuevo_obj(), brillo=0.3)


def fondos(ax, P, f, W, H, x0=0, x1=None, fuera=LUZ_BG, dentro="#fdf5ea"):
    x1 = W if x1 is None else x1
    xs = np.linspace(x0, x1, 60)
    curva = [P(x, f(x)) for x in xs]
    ax.add_patch(Polygon([P(x0, 0), P(x1, 0)] + curva[::-1], closed=True, fc=fuera, ec="none", zorder=0.2))
    ax.add_patch(Polygon(curva + [P(x1, H), P(x0, H)], closed=True, fc=dentro, ec="none", zorder=0.2))


# ================================================================== 01 tres líneas de defensa
def lineas():
    W, H = 1900, 1160
    e = Escena(W, H)
    rng = np.random.default_rng(1)
    yA = 300
    epitelio(e, [(0, yA), (1250, yA)], 150, 46, semilla=1,
             especiales=lambda i, a: caliciforme if i % 7 == 3 else ((lambda *x: None) if 16 <= i <= 17 else None))
    apoptotica(e, (16.5 * 46 + 23, yA + 70, 40), 34, semilla=2)
    for k in range(60):
        e.esferas(np.array([[rng.uniform(10, 1240), yA - rng.uniform(6, 50), 70]]), 4, COL["gran_paneth"], brillo=0.4)
    for k in range(12):
        x, y = rng.uniform(40, 1200), rng.uniform(70, 220)
        bacteria(e, (x, y, 60), 26, 10, semilla=k, vertical=bool(k % 2))
    for k in range(4):
        virus(e, (rng.uniform(100, 1150), rng.uniform(80, 200), 70), 13, semilla=k, espiculas=22)
    # bacterias que entran por la herida
    pts_b = [(800, 520), (870, 580), (760, 610), (930, 650), (690, 700)]
    for k, (x, y) in enumerate(pts_b):
        opsonizada(e, (x, y, 60), 24, 10, rng, c3b=8, semilla=20 + k, vertical=bool(k % 2))
    poro_mac(e, (870, 568, 80))
    macrofago(e, (560, 620, 0), 74, semilla=3, pliegues=8)
    bacteria(e, (620, 560, 90), 22, 9, semilla=31)
    neutrofilo(e, (1010, 560, 0), 56, semilla=4)
    con_granulos(e, (300, 700, 0), 58, COL["masto"], hex2rgb("#a8326a"), n=40, semilla=5,
                 nucleo=(10, -10, 20, hex2rgb("#7a2f55")))
    dendritica(e, (380, 470, 30), 40, semilla=6, largo=120)
    con_granulos(e, (920, 820, 0), 52, COL["nk"], hex2rgb("#c0392b"), n=16, semilla=7,
                 nucleo=(-8, 8, 18, hex2rgb("#1f6b62")), corte="arriba-izquierda")
    # vaso linfático hacia el ganglio
    xs = np.linspace(560, 160, 50)
    e.esferas(np.stack([xs, 960 + (560 - xs) * 0.18, np.full(50, -40.0)], 1), 30, hex2rgb("#d8e8e4"),
              obj=e.nuevo_obj(), brillo=0.1)
    dendritica(e, (330, 1000, 10), 20, semilla=8, largo=50)
    # tercera línea (ganglio): T, B, plasmática, anticuerpos
    linfocito(e, (1480, 560, 0), 70, COL["T"], semilla=9)
    linfocito(e, (1680, 560, 0), 70, COL["B"], semilla=10)
    plasmatica(e, (1590, 820, 0), 80, semilla=11)
    for k, (x, y, a) in enumerate([(1760, 760, 20), (1790, 900, -30), (1450, 870, 60)]):
        poner_igg(e, (x, y, 40), 0.36, ang=a)
    linfocito(e, (1780, 1050, 0), 46, COL["memoria"], semilla=12)
    img = e.render()

    fig, ax = lienzo(100, 67)
    ext = poner(ax, img, 50, 33.5, 100)
    P = Lienzo(ext, W, H)
    ax.add_patch(Polygon([P(0, 0), P(1250, 0), P(1250, yA), P(0, yA)], closed=True, fc=LUZ_BG, ec="none", zorder=0.2))
    ax.add_patch(Polygon([P(0, yA), P(1250, yA), P(1250, H), P(0, H)], closed=True, fc=TEJ_BG, ec="none", zorder=0.2))
    ax.add_patch(FancyBboxPatch(P(1320, H - 30), *(np.subtract(P(1890, 380), P(1320, H - 30))),
                                boxstyle="round,pad=0.4", fc="#eef3ea", ec="#9cbf8f", ls="--", lw=1, zorder=0.25))
    titulo_panel(ax, *P(620, -40), "1.ª LÍNEA: EVITAR LA ENTRADA", AZ_OSC, fs=7.2)
    titulo_panel(ax, *P(620, H + 40), "2.ª LÍNEA: DETECTAR Y CONTENER (innata, en el tejido)", ROJO_OSC, fs=7.2)
    titulo_panel(ax, *P(1600, 350), "3.ª LÍNEA: ESPECIALIZAR\nY RECORDAR (adaptativa)", VERDE_OSC, fs=7.2)
    rotulo(ax, "epitelio y uniones estrechas", P(180, 380), P(120, 330), color=GRIS_OSC, fs=5.8)
    rotulo(ax, "moco", P(1000, 120), P(1050, 260), color=AZ_OSC, fs=5.8)
    rotulo(ax, "péptidos\nantimicrobianos", P(1180, 130), P(1180, 270), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "herida: el\nmicrobio entra", P(560, 380), P(780, 390), color=GRIS_OSC, fs=5.8)
    rotulo(ax, "macrófago: fagocita\ny da la alarma", P(560, 800), P(560, 680), color=NAR_OSC)
    rotulo(ax, "neutrófilo", P(1150, 470), P(1040, 530), color=MOR_OSC)
    rotulo(ax, "complemento (C3b)\nsobre la bacteria", P(1130, 690), P(935, 655), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "poro de lisis (MAC)", P(1000, 420), P(875, 562), color=AZ_OSC, fs=5.8)
    rotulo(ax, "mastocito:\nhistamina", P(140, 600), P(270, 680), color=ROSA_OSC)
    rotulo(ax, "célula NK", P(1100, 900), P(950, 840), color=TEAL_OSC)
    rotulo(ax, "célula dendrítica", P(150, 460), P(350, 470), color=NAR_OSC)
    rotulo(ax, "lleva el antígeno al ganglio", P(320, 1120), P(330, 1000), color=TEAL_OSC, fs=5.8)
    flecha3d(ax, P(1150, 1010), P(1380, 900), VERDE_OSC, lw=2)
    rotulo(ax, "linfocito T", P(1450, 450), P(1470, 500), color=VERDE_OSC)
    rotulo(ax, "linfocito B", P(1720, 450), P(1690, 500), color=AZ_OSC)
    rotulo(ax, "plasmática y\nanticuerpos", P(1460, 1000), P(1560, 850), color=MOR_OSC, fs=5.8)
    rotulo(ax, "memoria", P(1650, 1100), P(1750, 1060), color=OCRE, fs=5.8)
    guardar_fig(fig, "01_lineas.png")


# ================================================================== 02 fagocitosis
def fagocitosis():
    W, H = 1900, 1150
    e = Escena(W, H)
    rng = np.random.default_rng(2)
    C, R = (950, 640, 0), 440
    e.celula(C, R, COL["macro"], corte="abajo-derecha", citoplasma=hex2rgb("#fbeee2"), semilla=2, bultos=0.07,
             nucleo=(300, 120, 80, hex2rgb("#b07a4a")))
    # receptores directos (lectinas tipo C / scavenger) arriba a la izquierda con un hongo
    ang = np.radians(np.linspace(200, 250, 7))
    for k, a in enumerate(ang):
        b = np.array([C[0] + np.cos(a) * R, C[1] + np.sin(a) * R, 120])
        u = np.array([np.cos(a), np.sin(a), 0])
        col = hex2rgb("#2e86c1") if k % 2 else hex2rgb("#16a085")
        e.esferas(np.array([b + u * t for t in np.linspace(0, 40, 7)]), 6, col, obj=e.nuevo_obj(), brillo=0.3)
        e.esferas(np.array([b + u * 48]), 10, col * 1.1, brillo=0.35)
    hc = np.array([C[0] + np.cos(np.radians(225)) * (R + 120), C[1] + np.sin(np.radians(225)) * (R + 120), 80])
    e.celula(tuple(hc), 70, HONGO, semilla=3, bultos=0.08)
    e.celula(tuple(hc + [-80, -40, -20]), 42, HONGO * 0.97, semilla=4, bultos=0.08)
    # receptores de opsoninas arriba a la derecha: FcγR + IgG, CR3 + C3b
    for k, a in enumerate(np.radians(np.linspace(290, 335, 6))):
        b = np.array([C[0] + np.cos(a) * R, C[1] + np.sin(a) * R, 120])
        u = np.array([np.cos(a), np.sin(a), 0])
        col = hex2rgb("#d35454") if k % 2 == 0 else hex2rgb("#7d9a2a")
        e.esferas(np.array([b + u * t for t in np.linspace(0, 36, 6)]), 6, col, obj=e.nuevo_obj(), brillo=0.3)
    bc = np.array([C[0] + np.cos(np.radians(312)) * (R + 150), C[1] + np.sin(np.radians(312)) * (R + 150), 80])
    opsonizada(e, tuple(bc), 95, 40, rng, c3b=30, semilla=5)
    for k, (dx, dy, a) in enumerate([(-60, 60, 150), (30, 70, 210), (100, 30, 250)]):
        poner_igg(e, (bc[0] + dx, bc[1] + dy, 120), 0.3, ang=a)
    # pseudópodos envolviendo una bacteria (arriba)
    top = np.array([C[0] - 20, C[1] - R, 100])
    bacteria(e, tuple(top + [0, -40, 30]), 60, 24, semilla=6)
    for s in (-1, 1):
        pts = [top + [s * (90 - 60 * t), -20 - 110 * np.sin(np.pi * t * 0.55), 40] for t in np.linspace(0, 1, 22)]
        e.esferas(np.array(pts), np.linspace(40, 18, 22), COL["macro"], obj=e.nuevo_obj(), brillo=0.12)
    # dentro (plano de corte abajo-derecha): fagosoma, lisosomas, fagolisosoma
    z0 = 4

    def vesicula(x, y, r, col, cont=None, nrojos=0):
        e.celula((x, y, z0), r, col, semilla=int(x), bultos=0.02)
        if cont is not None:
            bacteria(e, (x, y, z0 + r * 0.5), r * 0.55, r * 0.25, color=cont, semilla=int(y))
        for _ in range(nrojos):
            q = np.array([x + rng.normal(0, r * 0.35), y + rng.normal(0, r * 0.35), z0 + r * 0.9])
            e.esferas(np.array([q]), 4.5, hex2rgb("#e74c3c") if rng.random() < 0.6 else hex2rgb("#f1c40f"), brillo=0.5)
    vesicula(1040, 720, 58, hex2rgb("#f4ecdf"), cont=COL["bacteria"])
    for x, y in [(1010, 830), (1080, 860), (1150, 830)]:
        e.celula((x, y, z0), 20, hex2rgb("#a569bd"), semilla=int(x + y), bultos=0.03)
    vesicula(1120, 970, 72, hex2rgb("#e3cde9"), cont=COL["bacteria"] * 0.7, nrojos=16)
    img = e.render()

    fig, ax = lienzo(100, 61)
    ext = poner(ax, img, 50, 30.5, 100)
    P = Lienzo(ext, W, H)
    rotulo(ax, "1 · RECONOCER (directo): lectinas tipo C\n(receptor de manosa, Dectin-1)\ny receptores scavenger", P(260, 140), P(640, 330), color=AZ_OSC)
    rotulo(ax, "hongo (β-glucanos,\nmanosas)", P(160, 470), P(hc[0] - 60, hc[1] + 20), color=OCRE, fs=5.8)
    rotulo(ax, "1 · RECONOCER (opsonizado):\nFcγR ve la IgG y CR1/CR3\nven el C3b", P(1700, 110), P(1290, 300), color=ROJO_OSC)
    rotulo(ax, "bacteria opsonizada\n(IgG + C3b)", P(1760, 430), P(bc[0] + 60, bc[1] + 30), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "2 · ENGULLIR: la membrana\nrodea al microbio", P(930, 40), P(1000, 150), color=NAR_OSC)
    rotulo(ax, "3 · AISLAR: fagosoma", P(560, 760), P(1010, 720), color=NAR_OSC)
    rotulo(ax, "lisosomas", P(1560, 640), P(1150, 830), color=MOR_OSC, fs=5.8)
    rotulo(ax, "4 · DESTRUIR: fagolisosoma con ROS\n(oxidasa del fagocito), NO (iNOS),\nproteasas y péptidos antimicrobianos",
           P(1640, 1080), P(1150, 990), color=ROJO_OSC)
    rotulo(ax, "núcleo", P(1560, 820), P(1270, 760), color=GRIS_OSC, fs=5.6)
    rotulo(ax, "macrófago", P(350, 900), P(620, 800), color=NAR_OSC, fs=6.6)
    guardar_fig(fig, "02_fagocitosis.png")


# ================================================================== 03 PRR según el compartimento
def prr():
    W, H = 1900, 1150
    e = Escena(W, H)
    rng = np.random.default_rng(3)
    f = lambda x: 330 + 30 * np.sin(x / 600.0)
    membrana_curva(e, f, 0, W)
    for x in (430, 530):  # TLR4 real
        tlr4_mini(e, (x, f(x) - 12, 60), 0.6, hacia=-1)
    bacteria(e, (480, 90, 60), 90, 34, semilla=4)
    for x in (760, 800):  # TLR1/TLR2
        receptor(e, (x, f(x) - 14, 70), 60, hex2rgb("#16a085"), hex2rgb("#48c9b0"))
    receptor(e, (1300, f(1300) - 14, 70), 70, hex2rgb("#2e86c1"), hex2rgb("#5dade2"))  # TLR5
    bacteria(e, (1520, 120, 60), 80, 30, semilla=5, color=hex2rgb("#c9a26b"))
    fl = [(1440 - 5 * t, 135 + 3.2 * t + 12 * np.sin(t / 4), 70) for t in range(0, 30)]
    cadena(e, fl, 3.6, hex2rgb("#7f6a3a"))
    # endosoma
    EC = (1180, 690, 0)
    e.celula(EC, 150, hex2rgb("#e3eaf6"), semilla=6, bultos=0.02)
    for k, a in enumerate(np.radians([200, 235, 270, 305, 340])):
        b = np.array([EC[0] + np.cos(a) * 110, EC[1] + np.sin(a) * 110, 120])
        u = -np.array([np.cos(a), np.sin(a), 0])
        e.esferas(np.array([b + u * t for t in np.linspace(0, 40, 7)]), 5, hex2rgb("#8e44ad"), obj=e.nuevo_obj(), brillo=0.3)
    xs = np.linspace(1100, 1270, 44)
    cadena(e, np.stack([xs, 740 + 14 * np.sin(xs / 12), np.full(44, 150)], 1), 3.6, hex2rgb("#c0392b"))
    virus(e, (1240, 650, 150), 24, semilla=7, espiculas=16)
    # citosol
    cadena(e, [(560, 640, 40), (600, 655, 40), (640, 640, 40), (680, 660, 40)], 4.5, hex2rgb("#b9770e"))
    e.celula((600, 720, 20), 30, hex2rgb("#e67e22"), semilla=8, bultos=0.1)
    e.celula((650, 740, 20), 26, hex2rgb("#e67e22"), semilla=9, bultos=0.1)
    cadena(e, [(1440, 960, 40), (1480, 945, 40), (1520, 968, 40), (1560, 950, 40)], 4, hex2rgb("#c0392b"))
    e.celula((1500, 900, 20), 30, hex2rgb("#16a085"), semilla=10, bultos=0.1)
    cadena(e, [(1690, 690, 40), (1730, 670, 40), (1770, 700, 40), (1810, 680, 40)], 4.5, hex2rgb("#6c3483"))
    e.celula((1740, 760, 20), 30, hex2rgb("#2980b9"), semilla=11, bultos=0.1)
    e.celula((1740, 860, 20), 24, hex2rgb("#1a5276"), semilla=12, bultos=0.1)
    # núcleo cortado con NF-κB e IRF dentro
    NC = (800, 1010, 0)
    e.celula(NC, 140, hex2rgb("#b79bd6"), corte="arriba-derecha", citoplasma=hex2rgb("#e3d5f0"), semilla=13, bultos=0.06)
    for k, (x, y) in enumerate([(840, 930), (880, 960), (900, 920), (930, 980)]):
        e.esferas(np.array([[x, y, 10], [x + 10, y + 4, 10]]), 9, hex2rgb("#e74c3c") if k < 2 else hex2rgb("#3498db"),
                  brillo=0.5)
    for k, (x, y) in enumerate([(700, 820), (980, 820)]):
        e.esferas(np.array([[x, y, 60], [x + 10, y + 4, 60]]), 9, hex2rgb("#e74c3c") if k == 0 else hex2rgb("#3498db"),
                  brillo=0.5)
    img = e.render()

    fig, ax = lienzo(100, 61)
    ext = poner(ax, img, 50, 30.5, 100)
    P = Lienzo(ext, W, H)
    fondos(ax, P, f, W, H)
    nombre(ax, "FUERA DE LA CÉLULA", P(950, 40), color=AZ_OSC, fs=6.6)
    nombre(ax, "CITOSOL", P(150, 1100), color=NAR_OSC, fs=6.6)
    rotulo(ax, "TLR4 (estructura real):\nLPS de las gramnegativas", P(170, 200), P(430, 270), color=MOR_OSC)
    rotulo(ax, "TLR1/2 y TLR2/6:\nlipopéptidos", P(800, 150), P(780, 250), color=TEAL_OSC, fs=5.8)
    rotulo(ax, "TLR5: flagelina", P(1700, 260), P(1310, 230), color=AZ_OSC)
    rotulo(ax, "membrana plasmática", P(150, 420), P(200, 340), color=OCRE, fs=5.8)
    rotulo(ax, "ENDOSOMA: TLR3 (ARN doble),\nTLR7/8 (ARN simple), TLR9 (ADN CpG)", P(1150, 470), P(1180, 560), color=MOR_OSC)
    rotulo(ax, "NOD1 / NOD2:\npeptidoglucano", P(330, 680), P(600, 720), color=NAR_OSC)
    rotulo(ax, "RIG-I / MDA5:\nARN vírico", P(1420, 1090), P(1500, 900), color=TEAL_OSC, fs=5.8)
    rotulo(ax, "cGAS → STING:\nADN en el citosol", P(1760, 1000), P(1740, 860), color=AZ_OSC, fs=5.8)
    rotulo(ax, "NF-κB (rojo) → programa inflamatorio", P(330, 900), P(705, 822), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "IRF3 / IRF7 (azul) → interferón tipo I", P(1240, 990), P(985, 822), color=AZ_OSC, fs=5.8)
    rotulo(ax, "núcleo", P(560, 1100), P(720, 1060), color=MOR_OSC, fs=5.8)
    guardar_fig(fig, "03_prr.png")


# ================================================================== 04 NLR e inflamasoma
def inflamasoma():
    W, H = 1900, 1150
    e = Escena(W, H)
    rng = np.random.default_rng(4)
    f = lambda x: 320 + 25 * np.sin(x / 500.0)
    membrana_curva(e, f, 0, W)
    tlr4_mini(e, (330, f(330) - 12, 60), 0.55, hacia=-1)
    bacteria(e, (330, 80, 60), 80, 30, semilla=5)
    # señal 2 fuera: ATP y cristales
    for k in range(8):
        x, y = 900 + rng.normal(0, 60), 160 + rng.normal(0, 40)
        cadena(e, [(x, y, 80), (x + 9, y + 6, 80), (x + 18, y, 80)], 5.5, hex2rgb("#f1c40f"))
    for k in range(5):
        x, y = 1120 + rng.normal(0, 40), 150 + rng.normal(0, 40)
        cadena(e, [(x, y, 60), (x + 60, y - 30, 60)], 7, hex2rgb("#d5dbdb"))
    receptor(e, (800, f(800) - 14, 70), 55, hex2rgb("#d4ac0d"), hex2rgb("#f4d03f"))  # P2X7
    for k in range(12):  # K+ saliendo
        e.esferas(np.array([[860 + rng.normal(0, 40), 230 + rng.normal(0, 60), 80]]), 6, hex2rgb("#8e44ad"), brillo=0.4)
    # poros de gasdermina en la membrana y salida de IL-1β
    for x in (1440, 1560, 1680):
        poro_mac(e, (x, f(x), 90), r=16, n=14, color=hex2rgb("#7f8c8d"))
    for k in range(26):
        e.esferas(np.array([[1560 + rng.normal(0, 140), 160 + rng.normal(0, 60), 60]]), 7,
                  hex2rgb("#e67e22") if k % 2 else hex2rgb("#d35400"), brillo=0.45)
    # núcleo con pro-IL-1β
    NC = (360, 880, 0)
    e.celula(NC, 140, hex2rgb("#b07a4a"), corte="arriba-derecha", citoplasma=hex2rgb("#e3c9b0"), semilla=6, bultos=0.06)
    for k in range(4):
        e.esferas(np.array([[400 + 25 * k, 820 - 10 * k, 10]]), 9, hex2rgb("#e74c3c"), brillo=0.5)
    for k in range(12):
        e.esferas(np.array([[560 + 30 * k, 840 - 14 * k + rng.normal(0, 14), 60]]), 8, hex2rgb("#f5b041"), brillo=0.4)
    # inflamasoma
    IC = np.array([1150, 640, 0])
    a = np.linspace(0, 2 * np.pi, 10, endpoint=False)
    e.esferas(np.stack([IC[0] + 58 * np.cos(a), IC[1] + 58 * np.sin(a) * 0.62, np.full(10, 60.0)], 1), 24,
              hex2rgb("#2471a3"), obj=e.nuevo_obj(), brillo=0.35)
    asc = [IC + [8 * np.sin(k), 40 + 18 * k, 50] for k in range(11)]
    e.esferas(np.array(asc), 13, hex2rgb("#16a085"), obj=e.nuevo_obj(), brillo=0.35)
    for k in range(5):
        e.esferas(np.array([IC + [-48 + 24 * k, 255, 60]]), 15, hex2rgb("#c0392b"), brillo=0.4)
    for k in range(10):  # IL-1β madura yendo hacia los poros
        e.esferas(np.array([[1280 + 30 * k, 600 - 32 * k + rng.normal(0, 12), 60]]), 7.5, hex2rgb("#d35400"), brillo=0.45)
    # NOD1/2 → RIPK2
    e.celula((720, 520, 20), 32, hex2rgb("#e59866"), semilla=7, bultos=0.1)
    e.celula((775, 548, 20), 26, hex2rgb("#a04000"), semilla=8, bultos=0.1)
    # piroptosis (célula hinchada que revienta) abajo a la derecha
    e.celula((1650, 930, 0), 150, hex2rgb("#e7c3a3"), semilla=9, bultos=0.03)
    for k in range(6):
        aa = rng.uniform(0, 2 * np.pi)
        poro_mac(e, (1650 + 120 * np.cos(aa), 930 + 120 * np.sin(aa), 130), r=10, n=12, color=hex2rgb("#7f8c8d"))
    for k in range(20):
        aa = rng.uniform(0, 2 * np.pi); r = rng.uniform(165, 230)
        e.esferas(np.array([[1650 + r * np.cos(aa), 930 + r * np.sin(aa), 60]]), 6, hex2rgb("#d35400"), brillo=0.45)
    img = e.render()

    fig, ax = lienzo(100, 61)
    ext = poner(ax, img, 50, 30.5, 100)
    P = Lienzo(ext, W, H)
    fondos(ax, P, f, W, H)
    nombre(ax, "CITOSOL DEL MACRÓFAGO", P(1000, 1110), color=NAR_OSC, fs=6.6)
    rotulo(ax, "SEÑAL 1 (primado):\nTLR → NF-κB", P(120, 200), P(330, 260), color=MOR_OSC)
    rotulo(ax, "el núcleo fabrica pro-IL-1β\ny NLRP3 (aún inactivos)", P(330, 1090), P(620, 830), color=NAR_OSC)
    rotulo(ax, "SEÑAL 2 (activación): ATP extracelular,\ncristales, toxinas, ROS", P(1000, 40), P(920, 160), color=OCRE)
    rotulo(ax, "salida de K⁺", P(620, 200), P(850, 230), color=MOR_OSC, fs=5.8)
    rotulo(ax, "INFLAMASOMA: NLRP3 (anillo azul)\n+ ASC (cadena verde) + caspasa-1 (rojo)", P(1150, 470), P(1150, 640), color=AZ_OSC)
    rotulo(ax, "IL-1β e IL-18 maduras salen\npor poros de gasdermina D", P(1700, 50), P(1560, 300), color=ROJO_OSC)
    rotulo(ax, "NOD1/NOD2 → RIPK2 → NF-κB\n(no forman inflamasoma)", P(620, 420), P(740, 530), color=NAR_OSC, fs=5.8)
    rotulo(ax, "PIROPTOSIS: la célula se hincha\ny revienta (muerte inflamatoria)", P(1650, 720), P(1650, 860), color=GRIS_OSC, fs=5.8)
    guardar_fig(fig, "04_inflamasoma.png")


# ================================================================== 05 complemento y anafilotoxinas
def anafilotoxinas():
    W, H = 1900, 1100
    e = Escena(W, H)
    rng = np.random.default_rng(5)
    # vaso arriba (sección longitudinal): endotelio abajo
    for x in np.arange(0, 1900, 80):
        e.celula((x, 250, -20), 44, COL["endotelio"], aplastar=(1.0, 0.33), semilla=int(x), bultos=0.04)
    for k, x in enumerate(np.arange(60, 1900, 170)):
        e.celula((x + rng.normal(0, 20), 120 + rng.normal(0, 30), -60), 36, HEMATIE, aplastar=(1, 0.45), semilla=k,
                 bultos=0.02)
    neutrofilo(e, (980, 170, 30), 52, semilla=6)
    neutrofilo(e, (1180, 330, 30), 46, semilla=7, corte="arriba-izquierda")
    # bacteria grande con C3b y MAC
    BC = (950, 760, 30)
    opsonizada(e, BC, 170, 70, rng, c3b=70, semilla=8)
    for k in range(9):
        a = rng.uniform(0, 2 * np.pi)
        poro_mac(e, (BC[0] + np.cos(a) * 140, BC[1] + np.sin(a) * 55, 120), r=10)
    # C3a / C5a saliendo hacia el vaso y el mastocito
    for k in range(40):
        t = rng.uniform(0, 1)
        q = np.array([BC[0] + rng.normal(0, 260), BC[1] - 120 - t * 300 + rng.normal(0, 30), 100])
        e.esferas(np.array([q]), 6, C5A if rng.random() < 0.6 else hex2rgb("#f5b041"), brillo=0.45)
    con_granulos(e, (380, 720, 0), 100, COL["masto"], hex2rgb("#a8326a"), n=40, semilla=9,
                 nucleo=(20, -20, 34, hex2rgb("#7a2f55")))
    for k in range(18):  # gránulos liberados (degranulación)
        e.esferas(np.array([[540 + rng.normal(0, 50), 640 + rng.normal(0, 70), 60]]), 7, hex2rgb("#a8326a"), brillo=0.4)
    macrofago(e, (1530, 800, 0), 90, semilla=10, pliegues=8)
    bacteria(e, (1430, 720, 110), 30, 12, semilla=11)
    img = e.render()

    fig, ax = lienzo(100, 58)
    ext = poner(ax, img, 50, 29, 100)
    P = Lienzo(ext, W, H)
    ax.add_patch(Polygon([P(0, 0), P(W, 0), P(W, 270), P(0, 270)], closed=True, fc=VASO_BG, ec="none", zorder=0.2))
    ax.add_patch(Polygon([P(0, 270), P(W, 270), P(W, H), P(0, H)], closed=True, fc=TEJ_BG, ec="none", zorder=0.2))
    nombre(ax, "VASO SANGUÍNEO", P(200, 60), color=ROJO_OSC, fs=6.6)
    rotulo(ax, "bacteria cubierta de C3b:\nOPSONIZACIÓN", P(950, 1040), P(950, 830), color=VERDE_OSC)
    rotulo(ax, "C5b-9 (MAC):\nLISIS", P(1280, 1000), P(1080, 790), color=AZ_OSC)
    rotulo(ax, "C3a y C5a (anafilotoxinas):\nINFLAMACIÓN", P(1480, 470), P(1150, 520), color=NAR_OSC)
    rotulo(ax, "↑ permeabilidad: entran plasma,\nanticuerpos y complemento", P(500, 330), P(620, 255), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "C5a atrae y activa\nneutrófilos (C5aR1)", P(1500, 120), P(1010, 170), color=MOR_OSC)
    rotulo(ax, "neutrófilo saliendo\nhacia el foco", P(1460, 300), P(1210, 340), color=MOR_OSC, fs=5.8)
    rotulo(ax, "mastocito activado por C3a/C5a:\nlibera histamina y TNF", P(250, 950), P(380, 800), color=ROSA_OSC)
    rotulo(ax, "macrófago: más CR1/CR3 y\nmás actividad microbicida", P(1700, 1000), P(1560, 870), color=NAR_OSC)
    guardar_fig(fig, "05_anafilotoxinas.png")


# ================================================================== 06 inflamación aguda
def inflamacion():
    W, H = 1900, 1180
    e = Escena(W, H)
    rng = np.random.default_rng(6)
    yE = 380
    # vaso dilatado arriba
    for x in np.arange(0, 1900, 80):
        gap = 1040 < x < 1140
        if not gap:
            e.celula((x, yE, -20), 44, COL["endotelio"], aplastar=(1.0, 0.33), semilla=int(x), bultos=0.04)
    for k, x in enumerate(np.arange(40, 1900, 120)):
        e.celula((x + rng.normal(0, 20), 160 + rng.normal(0, 70), -60), 38, HEMATIE, aplastar=(1, 0.45), semilla=k,
                 bultos=0.02)
    # rodamiento → adhesión → salida
    neutrofilo(e, (420, 300, 30), 55, semilla=7)
    neutrofilo(e, (720, 325, 30), 55, semilla=8)
    e.celula((1090, 380, 30), 50, NEUTRO, aplastar=(0.55, 1.3), semilla=9, bultos=0.05)
    neutrofilo(e, (1180, 540, 30), 55, semilla=10)
    for x in (380, 410, 450, 690, 720, 750):  # selectinas / integrinas
        e.esferas(np.array([[x, yE - 18 - 4 * j, 70] for j in range(5)]), 4.5, hex2rgb("#e67e22"), brillo=0.35)
    # plasma que sale (edema) y fibrina
    for k in range(70):
        e.esferas(np.array([[rng.uniform(1300, 1850), rng.uniform(420, 700), 40]]), 5, hex2rgb("#f4d03f"), brillo=0.45)
    for k in range(14):
        x, y = rng.uniform(1350, 1800), rng.uniform(800, 1100)
        a = rng.uniform(0, np.pi)
        cadena(e, [(x, y, 60), (x + 120 * np.cos(a), y + 120 * np.sin(a) * 0.6, 60)], 3.5, hex2rgb("#c8a24a"))
    for k in range(6):
        e.celula((rng.uniform(1400, 1750), rng.uniform(850, 1050), 70), 12, hex2rgb("#d2b4de"), aplastar=(1, 0.5),
                 semilla=30 + k, bultos=0.05)
    # macrófago centinela + mastocito + bacterias
    macrofago(e, (560, 820, 0), 95, semilla=11, pliegues=8)
    for k in range(30):
        e.esferas(np.array([[700 + rng.normal(0, 70), 700 + rng.normal(0, 70), 60]]), 6,
                  [hex2rgb("#e74c3c"), hex2rgb("#3498db"), hex2rgb("#2ecc71")][k % 3], brillo=0.45)
    con_granulos(e, (220, 900, 0), 80, COL["masto"], hex2rgb("#a8326a"), n=34, semilla=12,
                 nucleo=(14, -14, 26, hex2rgb("#7a2f55")))
    for k in range(10):
        bacteria(e, (900 + rng.normal(0, 120), 950 + rng.normal(0, 80), 60), 24, 10, semilla=40 + k,
                 vertical=bool(k % 2))
    neutrofilo(e, (1050, 860, 20), 52, semilla=13)
    img = e.render()

    fig, ax = lienzo(100, 62)
    ext = poner(ax, img, 50, 31, 100)
    P = Lienzo(ext, W, H)
    ax.add_patch(Polygon([P(0, 0), P(W, 0), P(W, yE), P(0, yE)], closed=True, fc=VASO_BG, ec="none", zorder=0.2))
    ax.add_patch(Polygon([P(0, yE), P(W, yE), P(W, H), P(0, H)], closed=True, fc=TEJ_BG, ec="none", zorder=0.2))
    nombre(ax, "VÉNULA DILATADA (más flujo: CALOR y RUBOR)", P(950, 40), color=ROJO_OSC, fs=6.8)
    rotulo(ax, "1 · rodamiento\n(selectinas)", P(300, 470), P(410, 360), color=NAR_OSC, fs=5.8)
    rotulo(ax, "2 · adhesión firme\n(integrinas)", P(700, 470), P(720, 365), color=NAR_OSC, fs=5.8)
    rotulo(ax, "3 · extravasación", P(940, 520), P(1080, 420), color=MOR_OSC, fs=5.8)
    rotulo(ax, "neutrófilo en el foco", P(1250, 760), P(1080, 860), color=MOR_OSC, fs=5.8)
    rotulo(ax, "plasma que sale del vaso:\nEDEMA (TUMOR)", P(1600, 760), P(1550, 600), color=OCRE)
    rotulo(ax, "fibrina y plaquetas: limitan\nla diseminación", P(1620, 1150), P(1580, 980), color=NAR_OSC)
    rotulo(ax, "macrófago centinela: TNF,\nIL-1, IL-6 y quimiocinas", P(520, 1100), P(560, 900), color=NAR_OSC)
    rotulo(ax, "mastocito: histamina\n(vasodilatación y permeabilidad)", P(240, 640), P(220, 820), color=ROSA_OSC, fs=5.8)
    rotulo(ax, "bacterias", P(900, 1120), P(900, 1000), color=GRIS_OSC, fs=5.8)
    rotulo(ax, "prostaglandinas y bradicinina\nsobre los nervios: DOLOR", P(1180, 1120), P(990, 960), color=ROJO_OSC, fs=5.8)
    guardar_fig(fig, "06_inflamacion.png")


# ================================================================== 07 NETosis
def netosis():
    W, H = 1900, 760
    e = Escena(W, H)
    rng = np.random.default_rng(7)
    neutrofilo(e, (240, 380, 0), 140, semilla=1)
    # neutrófilo activado: núcleo hinchado
    e.celula((750, 380, 0), 150, NEUTRO, corte="arriba-derecha", citoplasma=hex2rgb("#f6f0f8"), semilla=2,
             nucleo=(30, -30, 95, hex2rgb("#a88bc9")))
    for k in range(40):
        a, r = rng.uniform(0, 2 * np.pi), rng.uniform(10, 85)
        x, y = 780 + r * np.cos(a), 350 + r * np.sin(a)
        if x > 750 and y < 380:
            e.esferas(np.array([[x, y, 120]]), 4, hex2rgb("#5b3a85"), brillo=0.3)
    # NET: hebras de ADN con histonas y proteínas de los gránulos
    e.celula((1350, 400, -40), 90, hex2rgb("#cfc4d8"), semilla=3, bultos=0.12)
    for k in range(16):
        a = rng.uniform(-np.pi, np.pi)
        p = np.array([1350, 400, 40.0]); d = np.array([np.cos(a), np.sin(a), 0])
        pts = []
        for j in range(60):
            d = d + rng.normal(0, 0.12, 3) * [1, 1, 0]; d /= np.linalg.norm(d)
            p = p + d * 8
            pts.append(p.copy())
        pts = np.array(pts)
        e.esferas(pts, 2.6, hex2rgb("#8e7cc3"), obj=e.nuevo_obj(), brillo=0.25)
        for j in range(8, 60, 9):
            e.esferas(np.array([pts[j]]), 6, hex2rgb("#5b3a85") if j % 2 else hex2rgb("#c0392b"), brillo=0.45)
    for k in range(8):
        a = rng.uniform(0, 2 * np.pi); r = rng.uniform(160, 300)
        bacteria(e, (1350 + r * np.cos(a), 400 + r * np.sin(a) * 0.8, 60), 26, 11, semilla=20 + k, vertical=bool(k % 2))
    e.celula((1700, 220, 50), 36, HONGO, semilla=30, bultos=0.08)
    img = e.render()
    fig, ax = lienzo(100, 40)
    ext = poner(ax, img, 50, 20, 100)
    P = Lienzo(ext, W, H)
    rotulo(ax, "neutrófilo en reposo:\nnúcleo multilobulado", P(240, 700), P(240, 520), color=MOR_OSC)
    rotulo(ax, "1 · ACTIVAR: vías oxidativas\ny granulares", P(240, 90), P(300, 260), color=NAR_OSC, fs=5.8)
    rotulo(ax, "2 · DESCONDENSAR: PAD4, MPO y\nelastasa deshacen la cromatina", P(760, 700), P(800, 360), color=MOR_OSC)
    rotulo(ax, "3 · EXPULSAR: la red de ADN\n(NET) atrapa microbios", P(1350, 720), P(1400, 560), color=MOR_OSC)
    rotulo(ax, "histonas (morado) y proteínas\nantimicrobianas (rojo)", P(1000, 80), P(1270, 330), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "bacterias atrapadas", P(1760, 600), P(1600, 480), color=NAR_OSC, fs=5.8)
    rotulo(ax, "hongo", P(1820, 90), P(1720, 200), color=OCRE, fs=5.8)
    flecha3d(ax, P(410, 380), P(570, 380), MORADO, lw=1.8)
    flecha3d(ax, P(930, 380), P(1110, 380), MORADO, lw=1.8)
    guardar_fig(fig, "07_netosis.png")


# ================================================================== 08 mediadores lipídicos
def lipidicos():
    W2, H2 = 1300, 560
    m = Mundo(W2, H2, 1.0, (W2 * 0.5, H2 * 0.78), incl=14)
    cox, ccox, _ = preparar("1CX2", ["A", "B"], solo_ca=False,
                            abajo=lambda d, mm: np.isin(d["cadena"][mm], ["A", "B"]) & (d["residuo"][mm] < 120))
    cox[:, 1] -= cox[:, 1].min() - 18
    m.membrana(-600, 600, -120, 120, y=0, semilla=1)
    m.molecula(cox, ccox, {"A": hex2rgb("#c0392b"), "B": hex2rgb("#e57373")}, (-260, 0, 0), R=rot_y(15))
    # fosfolipasa A2 (globular, a la derecha)
    rng = np.random.default_rng(8)
    pla = np.array([[260, 40, 0]]) + rng.normal(0, 14, (160, 3))
    m.esferas(pla, 7, hex2rgb("#2e86c1"))
    # ácido araquidónico saliendo de la membrana (cadena en zigzag)
    aa = np.array([[60 + 10 * k, 20 + 40 * (k / 20) + 6 * (k % 2), 30] for k in range(20)])
    m.esferas(aa, 5, hex2rgb("#f1c40f"))
    img2 = m.render()

    fig, ax = lienzo(100, 50)
    ext2 = poner(ax, img2, 50, 38, 80)
    S = Lienzo(ext2, W2, H2)

    def A(pw):
        q = m.a_px(np.asarray(pw, float))[0]
        return S(q[0], q[1])
    rotulo(ax, "fosfolípidos de la membrana", A((-560, -10, 120)), A((-500, 0, 100)), color=OCRE, fs=6)
    rotulo(ax, "fosfolipasa A₂: libera\nácido araquidónico y lyso-PAF", A((470, 140, 0)), A((280, 60, 0)), color=AZ_OSC)
    rotulo(ax, "ácido araquidónico", A((140, 140, 0)), A((180, 60, 30)), color=OCRE)
    rotulo(ax, "ciclooxigenasa (COX-2,\nestructura real)", A((-520, 170, 0)), A((-300, 100, 0)), color=ROJO_OSC)
    # ramas: cinco productos con su efecto
    def caja(x, y, txt, efecto, col, fc):
        ax.add_patch(FancyBboxPatch((x - 8.6, y - 6), 17.2, 12, boxstyle="round,pad=0.5", fc=fc, ec=col, lw=1, zorder=5))
        nombre(ax, txt, (x, y + 3.2), color=col, fs=6.0, halo="none")
        nombre(ax, efecto, (x, y - 2.2), color=TINTA, fs=5.2, bold=False, halo="none")
    Y = 8
    caja(10, Y, "Tromboxano A₂\n(vía COX)", "vasoconstricción\nagrega plaquetas", ROJO_OSC, "#fdecea")
    caja(30, Y, "Prostaglandinas\n(vía COX)", "vasodilatación\n↑ permeabilidad\nfiebre y dolor (PGE₂)", ROJO_OSC, "#fdecea")
    caja(50, Y, "Leucotrieno B₄\n(vía 5-LOX)", "atrae y activa\nneutrófilos", VERDE_OSC, "#eaf6ec")
    caja(70, Y, "Leucotrienos\nC₄, D₄, E₄ (5-LOX)", "contraen el bronquio\n↑ permeabilidad", VERDE_OSC, "#eaf6ec")
    caja(90, Y, "PAF\n(desde lyso-PAF)", "agrega plaquetas\natrae leucocitos\n↑ permeabilidad", MOR_OSC, "#f3ecf8")
    o_cox, o_aa, o_pla = A((-260, -40, 120)), A((150, -40, 120)), A((300, -40, 120))
    for x, o, col in ((10, o_cox, ROJO_OSC), (30, o_cox, ROJO_OSC), (50, o_aa, VERDE_OSC), (70, o_aa, VERDE_OSC),
                      (90, o_pla, MOR_OSC)):
        flecha3d(ax, (o[0], o[1] - 1.5), (x, Y + 7), col, lw=1.5)
    guardar_fig(fig, "08_lipidicos.png")


# ================================================================== 09 respuesta sistémica y fase aguda
def sistemica():
    W, H = 1900, 1150
    e = Escena(W, H)
    rng = np.random.default_rng(9)
    macrofago(e, (300, 560, 0), 120, semilla=1, pliegues=9)
    for k in range(40):
        e.esferas(np.array([[480 + rng.normal(0, 80), 560 + rng.normal(0, 120), 60]]), 7,
                  [hex2rgb("#e74c3c"), hex2rgb("#3498db"), hex2rgb("#2ecc71")][k % 3], brillo=0.45)
    # cerebro (neurona del hipotálamo)
    NC = (1050, 190, 0)
    e.celula(NC, 70, hex2rgb("#d7bde2"), semilla=2, bultos=0.06)
    for k in range(7):
        a = 2 * np.pi * k / 7
        pts = [np.array(NC) + [np.cos(a) * (70 + 15 * t), np.sin(a) * (70 + 15 * t) * 0.8, 0] + rng.normal(0, 3, 3)
               for t in range(12)]
        e.esferas(np.array(pts), np.linspace(14, 4, 12), hex2rgb("#d7bde2"), obj=e.nuevo_obj(), brillo=0.15)
    # hígado: hepatocitos
    for k, (x, y) in enumerate([(1000, 560), (1110, 520), (1080, 640), (960, 670)]):
        e.celula((x, y, 0), 62, hex2rgb("#c98b6b"), semilla=10 + k, bultos=0.06, aplastar=(1.05, 0.9))
    # PCR real (pentámero) sobre una bacteria
    crp, ccrp, _ = preparar("1B09", ["A", "B", "C", "D", "E"], solo_ca=True)
    for k, (x, y, sc) in enumerate([(1390, 470, 0.9), (1480, 600, 0.9), (1620, 520, 1.25)]):
        q = crp @ rot_x(60 if k < 2 else 15).T * sc
        q[:, 1] *= -1
        q += [x, y, 90]
        e.esferas(q, 1.9 * sc * 2.3, np.tile(hex2rgb("#f39c12"), (len(q), 1)), obj=e.nuevo_obj(), brillo=0.35)
    bacteria(e, (1620, 640, 30), 110, 40, semilla=20)
    for k in range(10):
        cadena(e, [(1250 + rng.normal(0, 50), 720 + rng.normal(0, 30), 50), (1300 + rng.normal(0, 50), 760, 50)], 4,
               hex2rgb("#c8a24a"))
    # médula ósea → neutrófilos
    for k in range(14):
        e.celula((1000 + rng.normal(0, 70), 960 + rng.normal(0, 50), rng.uniform(-40, 0)), 30,
                 [hex2rgb("#e8c0c0"), hex2rgb("#d4c3e8"), hex2rgb("#f2d7a8")][k % 3], semilla=40 + k, bultos=0.06)
    for k, x in enumerate((1350, 1500, 1650)):
        neutrofilo(e, (x, 990 + 20 * (k % 2), 0), 44, semilla=60 + k)
    img = e.render()
    # TNF real (trímero)
    s2 = Escena(500, 500)
    tnf, ctnf, _ = preparar("1TNF", ["A", "B", "C"], solo_ca=False)
    q = tnf @ rot_x(-70).T * 4.2
    q[:, 1] *= -1
    q += [250, 250, 0]
    colt = {"A": hex2rgb("#c0392b"), "B": hex2rgb("#e57373"), "C": hex2rgb("#922b21")}
    s2.esferas(q, 1.9 * 4.2, np.array([colt[c] for c in ctnf]), obj=s2.nuevo_obj(), brillo=0.3)
    img2 = s2.render()

    fig, ax = lienzo(100, 61)
    ext = poner(ax, img, 50, 30.5, 100)
    P = Lienzo(ext, W, H)
    rotulo(ax, "macrófago del foco", P(300, 760), P(300, 680), color=NAR_OSC)
    rotulo(ax, "TNF-α, IL-1β e IL-6\na la sangre", P(520, 330), P(500, 460), color=ROJO_OSC)
    for tgt in ((960, 230), (930, 590), (950, 930)):
        flecha3d(ax, P(600, 560), P(*tgt), ROJO_OSC, lw=1.8)
    rotulo(ax, "CEREBRO (hipotálamo): PGE₂\nsube el termostato → FIEBRE", P(1500, 140), P(1110, 190), color=MOR_OSC)
    rotulo(ax, "HÍGADO: los hepatocitos fabrican\nproteínas de FASE AGUDA (sobre todo IL-6)", P(800, 390), P(1000, 520), color=NAR_OSC)
    rotulo(ax, "proteína C reactiva (PCR, pentámero\nreal) se une a la bacteria: opsoniza\ny activa el complemento (C1q)", P(1640, 300), P(1560, 500), color=OCRE)
    rotulo(ax, "fibrinógeno (↑ VSG)", P(1200, 830), P(1270, 750), color=NAR_OSC, fs=5.8)
    rotulo(ax, "también MBL, SAP,\nficolinas y SAA", P(1800, 780), P(1700, 660), color=OCRE, fs=5.8)
    rotulo(ax, "MÉDULA ÓSEA → LEUCOCITOSIS\n(salen más neutrófilos)", P(800, 1110), P(980, 980), color=MOR_OSC)
    ext2 = poner(ax, img2, 10, 50, 13)
    S = Lienzo(ext2, 500, 500)
    rotulo(ax, "TNF-α (trímero real)", S(250, -40), S(250, 150), color=ROJO_OSC, fs=5.8)
    guardar_fig(fig, "09_sistemica.png")


# ================================================================== 10 exceso de TNF: choque séptico y resistencia a la insulina
def exceso_tnf():
    W, H = 1900, 980
    e = Escena(W, H)
    rng = np.random.default_rng(10)
    # izquierda: vaso con fuga y microtrombos
    for x in np.arange(0, 900, 70):
        y = 250 if (x // 70) % 4 else 270
        e.celula((x, 250, -20), 40, COL["endotelio"], aplastar=(0.9, 0.33), semilla=int(x), bultos=0.04)
        e.celula((x, 720, -20), 40, COL["endotelio"], aplastar=(0.9, 0.33), semilla=int(x) + 1, bultos=0.04)
    for k in range(9):
        e.celula((rng.uniform(40, 860), rng.uniform(320, 660), -40), 32, HEMATIE, aplastar=(1, 0.45), semilla=k, bultos=0.02)
    TC = (450, 490, 20)
    for k in range(40):
        a = rng.uniform(0, np.pi)
        cadena(e, [(TC[0] + rng.normal(0, 60), TC[1] + rng.normal(0, 50), 60),
                   (TC[0] + rng.normal(0, 60) + 80 * np.cos(a), TC[1] + rng.normal(0, 50) + 50 * np.sin(a), 60)], 2.6,
               hex2rgb("#c8a24a"))
    for k in range(12):
        e.celula((TC[0] + rng.normal(0, 50), TC[1] + rng.normal(0, 40), 70), 11, hex2rgb("#d2b4de"), aplastar=(1, 0.5),
                 semilla=30 + k, bultos=0.05)
    for k in range(40):
        e.esferas(np.array([[rng.uniform(20, 880), rng.uniform(780, 940), 30]]), 5, hex2rgb("#f4d03f"), brillo=0.45)
        e.esferas(np.array([[rng.uniform(20, 880), rng.uniform(60, 190), 30]]), 5, hex2rgb("#f4d03f"), brillo=0.45)
    # derecha: célula (músculo, tejido adiposo) con la vía de la insulina
    f = lambda x: 300 + 20 * np.sin(x / 300.0)
    membrana_curva(e, f, 1000, W)
    for dx in (-16, 16):  # receptor de insulina
        receptor(e, (1200 + dx, f(1200) - 14, 70), 60, hex2rgb("#2e86c1"))
        receptor(e, (1200 + dx, f(1200) + 14, 70), 40, hex2rgb("#2e86c1"), hacia=1)
    e.esferas(np.array([[1200, f(1200) - 92, 80]]), 13, hex2rgb("#f1c40f"), brillo=0.5)
    receptor(e, (1720, f(1720) - 14, 70), 55, hex2rgb("#922b21"), hex2rgb("#c0392b"))
    receptor(e, (1720, f(1720) + 14, 70), 30, hex2rgb("#922b21"), hacia=1)
    tnf, ctnf, _ = preparar("1TNF", ["A", "B", "C"], solo_ca=True)
    q = tnf @ rot_x(-70).T * 0.9
    q[:, 1] *= -1
    q += [1720, f(1720) - 105, 90]
    e.esferas(q, 4, np.tile(hex2rgb("#c0392b"), (len(q), 1)), obj=e.nuevo_obj(), brillo=0.35)
    for (x, y, r, col) in [(1240, 470, 30, hex2rgb("#5dade2")), (1300, 600, 30, hex2rgb("#48c9b0")),
                           (1380, 720, 30, hex2rgb("#52be80")), (1650, 480, 30, hex2rgb("#e67e22"))]:
        e.celula((x, y, 20), r, col, semilla=int(x), bultos=0.08)
    e.esferas(np.array([[1268, 455, 52]]), 8, hex2rgb("#c0392b"), brillo=0.5)  # P en serina
    e.celula((1530, 760, 0), 50, hex2rgb("#e8f1f8"), semilla=77, bultos=0.02)
    for k in range(5):
        e.esferas(np.array([[1500 + 14 * k, 760, 52]]), 6, hex2rgb("#8e44ad"), brillo=0.4)
    for k in range(4):
        e.esferas(np.array([[1460 + 10 * k, f(1470) + 6 * ((k % 2) * 2 - 1), 80]]), 6, hex2rgb("#8e44ad"), brillo=0.4)
    for k in range(10):
        e.esferas(np.array([[1430 + rng.normal(0, 40), 170 + rng.normal(0, 40), 60]]), 5, hex2rgb("#f5b7b1"), brillo=0.45)
    img = e.render()

    fig, ax = lienzo(100, 58)
    ext = poner(ax, img, 50, 29, 100)
    P = Lienzo(ext, W, H)
    ax.add_patch(Polygon([P(0, 260), P(900, 260), P(900, 710), P(0, 710)], closed=True, fc=VASO_BG, ec="none", zorder=0.2))
    ax.add_patch(Polygon([P(0, 0), P(900, 0), P(900, 240), P(0, 240)], closed=True, fc=TEJ_BG, ec="none", zorder=0.2))
    ax.add_patch(Polygon([P(0, 730), P(900, 730), P(900, H), P(0, H)], closed=True, fc=TEJ_BG, ec="none", zorder=0.2))
    ax.plot(*zip(P(950, 0), P(950, H)), color="#9aa3b2", lw=0.9, ls=":", zorder=4)
    titulo_panel(ax, *P(450, -40), "MUCHO TNF EN SANGRE → CHOQUE SÉPTICO", ROJO_OSC, fs=7.2)
    titulo_panel(ax, *P(1420, -40), "TNF → RESISTENCIA A LA INSULINA", MOR_OSC, fs=7.2)
    rotulo(ax, "vasodilatación y fuga de plasma\n→ HIPOTENSIÓN", P(220, 140), P(300, 245), color=OCRE, fs=5.8)
    rotulo(ax, "microtrombos (fibrina y plaquetas):\nCOAGULACIÓN INTRAVASCULAR (CID)", P(450, 860), P(450, 560), color=NAR_OSC, fs=5.8)
    nota(ax, 1, 4.5, None, "Además: menos contracción del corazón y\ndel músculo liso vascular, caquexia\n→ hipoperfusión y fallo multiorgánico", fs=5.6)
    xs = np.linspace(1000, W, 40)
    ax.add_patch(Polygon([P(1000, 0), P(W, 0)] + [P(x, f(x)) for x in xs[::-1]], closed=True, fc=TEJ_BG, ec="none", zorder=0.2))
    ax.add_patch(Polygon([P(x, f(x)) for x in xs] + [P(W, H), P(1000, H)], closed=True, fc="#fdf5ea", ec="none", zorder=0.2))
    rotulo(ax, "insulina + su receptor", P(1120, 80), P(1200, f(1200) - 92), color=AZ_OSC, fs=5.8)
    rotulo(ax, "TNF + su receptor", P(1760, 50), P(1720, f(1720) - 110), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "glucosa", P(1480, 60), P(1440, 160), color=ROSA_OSC, fs=5.6)
    rotulo(ax, "IRS-1", P(1080, 470), P(1210, 470), color=AZ_OSC, fs=5.8)
    rotulo(ax, "PI3K", P(1110, 610), P(1270, 600), color=TEAL_OSC, fs=5.8)
    rotulo(ax, "Akt", P(1180, 740), P(1350, 720), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "vesícula con GLUT4\nque va a la membrana", P(1560, 900), P(1530, 800), color=MOR_OSC, fs=5.8)
    rotulo(ax, "GLUT4 en la membrana:\nentra glucosa", P(1360, 380), P(1470, f(1470)), color=MOR_OSC, fs=5.6)
    rotulo(ax, "JNK fosforila IRS-1 en serina (rojo)\n→ frena PI3K/Akt: la célula\nresponde peor a la insulina", P(1700, 640), P(1650, 500), color=ROJO_OSC, fs=5.8)
    flecha3d(ax, P(1720, f(1720) + 50), P(1665, 445), ROJO_OSC, lw=1.4)
    flecha3d(ax, P(1615, 480), P(1285, 470), ROJO_OSC, lw=1.4)
    flecha3d(ax, P(1250, 505), P(1290, 565), AZ_OSC, lw=1.2)
    flecha3d(ax, P(1320, 632), P(1365, 690), AZ_OSC, lw=1.2)
    flecha3d(ax, P(1410, 735), P(1475, 755), AZ_OSC, lw=1.2)
    guardar_fig(fig, "10_exceso_tnf.png")


TODOS = [lineas, fagocitosis, prr, inflamasoma, anafilotoxinas, inflamacion, netosis, lipidicos, sistemica, exceso_tnf]

if __name__ == "__main__":
    pedidos = sys.argv[1:]
    for f in TODOS:
        if not pedidos or f.__name__ in pedidos:
            f()
            print("ok", f.__name__)
