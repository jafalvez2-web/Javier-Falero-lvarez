"""Dibujos 3D (realistas, sin leyendas) del Tema 21 · Regulación de la respuesta inmunitaria (I): por moléculas.
Uso: python3 t21_3d.py [nombre_funcion ...]
Estructuras reales del PDB (carpeta pdb/): 1IGT IgG."""
import os
import sys

import numpy as np
from matplotlib.patches import Polygon

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import lienzo, guardar, titulo_panel, GRIS_OSC  # noqa
from realista import Escena, hex2rgb, rot_z, poner  # noqa
from escenas import (COL, rotulo, nombre, Lienzo, igg, igg_colores, linfocito, con_granulos, bacteria,  # noqa
                     macrofago, flecha3d, apoptotica, dendritica)
from t18_3d import gotas, cadena, membrana_curva, fondos  # noqa

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.join(RAIZ, "inmunologia", "herramientas", "fuentes", "fig_T21")
os.makedirs(OUT, exist_ok=True)

AZ_OSC, VERDE_OSC, ROJO_OSC, MOR_OSC = "#2a4f91", "#256b3d", "#8e2f1f", "#5b3a85"
NAR_OSC, TEAL_OSC, ROSA_OSC, OCRE = "#a0561a", "#1f6b62", "#a8326a", "#9a7d12"
LUZ_BG, DENTRO_BG, MICRO_BG = "#edf4fb", "#fdf5ea", "#f8ecd9"

C3B = hex2rgb("#6ab04c")
IC3B = hex2rgb("#b5d99c")
BB = hex2rgb("#e67e22")
C4B = hex2rgb("#58a39a")
C9 = hex2rgb("#8e6bbf")
C5B = hex2rgb("#3e7cb1")
REG = hex2rgb("#d35d8a")       # reguladores de membrana (CD46, CD55)
CD59C = hex2rgb("#c0392b")
FH = hex2rgb("#f0b429")        # factor H
FI = hex2rgb("#9b59b6")        # factor I
AG = COL["ag"]
FOSF = hex2rgb("#f1c40f")
QUIN = hex2rgb("#2e86c1")      # cinasas
FOSFATASA = hex2rgb("#c0392b")
B7 = hex2rgb("#e67e22")
CD28C = hex2rgb("#27ae60")
CTLA = hex2rgb("#8e44ad")
PD1C = hex2rgb("#c0392b")
PDL1 = hex2rgb("#f39c12")
MEMB_MICRO = hex2rgb("#d9a066")


def guardar_fig(fig, nombre_png):
    guardar(fig, os.path.join(OUT, nombre_png))


def bola(e, c, r, color, brillo=0.35):
    e.esferas(np.array([c], float), r, color, brillo=brillo)


def igg_geom(escala, ang=0):
    p, fc, lig = igg(True)
    q = p @ rot_z(ang).T * escala
    q[:, 1] *= -1
    d = q[fc].mean(0) - q.mean(0)
    d /= np.linalg.norm(d)
    q = q - q[fc][np.argmax(q[fc] @ d)]
    lat = np.array([-d[1], d[0], 0])
    nf = q[~fc]
    puntas = []
    for s in (-1, 1):
        m = (nf - nf.mean(0)) @ lat * s > 0
        puntas.append(nf[m][np.argmax(nf[m] @ -d + 0.4 * s * (nf[m] @ lat))])
    return q, fc, lig, puntas


def igg_en(e, punta, escala, ang=0, fab=None, colfc=None, colL=None, ancla="fc"):
    """IgG real (1IGT). ancla='fc': la punta del Fc va a 'punta'; ancla=0/1: la punta de ese Fab va a 'punta'.
    Devuelve las puntas de los dos Fab."""
    q, fc, lig, pt = igg_geom(escala, ang)
    off = np.asarray(punta, float) - (0 if ancla == "fc" else pt[ancla])
    e.esferas(q + off, 3.6 * escala, igg_colores(fc, lig, fab, colfc, colL), obj=e.nuevo_obj())
    return [t + off for t in pt]


def ccp(e, a, b, n, color, r=9):
    """Cadena de dominios CCP (módulos de control del complemento) como cuentas."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    for k, t in enumerate(np.linspace(0, 1, n)):
        bola(e, a + (b - a) * t, r, color * (1.0 if k % 2 else 0.9), brillo=0.3)


def transmembrana(e, x, y, largo_out, largo_in, color, r=5.5, z=60):
    cadena(e, [(x, y - largo_out, z), (x, y + largo_in, z)], r, color)


def gpi(e, x, y, color, z=60):
    """Anclaje GPI: tallo fino que solo llega a la hoja externa."""
    cadena(e, [(x, y - 14, z), (x, y - 34, z)], 2.6, hex2rgb("#7f8c8d"))
    return np.array([x, y - 34, z])


def poro(e, cx, y, r=28, alto=110, n=12, color=C9, z=60):
    """Poro del MAC: anillo de columnas de C9 atravesando la membrana."""
    for a in np.linspace(0, 2 * np.pi, n, endpoint=False):
        x, zz = cx + r * np.cos(a), z + r * np.sin(a)
        cadena(e, [(x, y - alto * 0.6, zz), (x, y + alto * 0.4, zz)], 6.5, color * (0.85 + 0.15 * np.cos(a)))


def fosfatos(ax, P, pts):
    for x, y in pts:
        X, Y = P(x, y)
        ax.text(X, Y, "P", fontsize=4.2, ha="center", va="center", color="#5a4400", fontweight="bold", zorder=40)


# ================================================================== 01 regulación pasiva y activa
def pasiva_activa():
    W, H = 1900, 760
    e = Escena(W, H)
    rng = np.random.default_rng(1)
    # PASIVA: el antígeno se acaba, los efectores mueren, quedan memoria
    for k, (x, y) in enumerate([(160, 330), (300, 520), (420, 260), (560, 470), (690, 300)]):
        apoptotica(e, (x, y, 0), 70, semilla=k)
    for k, (x, y) in enumerate([(240, 180), (780, 520)]):
        linfocito(e, (x, y, 0), 62, COL["memoria"], semilla=10 + k)
    for k in range(3):
        bola(e, (480 + 60 * k, 640, 60), 10, AG)
    # ACTIVA: Treg con IL-10/TGF-β, T efector frenado por PD-1 frente a una APC
    dendritica(e, (1330, 470, 0), 120, semilla=3, n=8)
    linfocito(e, (1560, 280, 0), 95, COL["T"], semilla=4)
    for k, x in enumerate((1450, 1480, 1510)):
        cadena(e, [(x, 360 + 10 * k, 140), (x + 15, 400 + 10 * k, 140)], 5, PD1C)
    linfocito(e, (1130, 230, 0), 95, COL["treg"], semilla=5)
    gotas(e, rng, (1250, 330), 14, 45, hex2rgb("#5dade2"), r=8, z=150)
    linfocito(e, (1720, 560, 0), 85, COL["T"], semilla=6)
    gotas(e, rng, (1660, 480), 6, 25, hex2rgb("#f1c40f"), r=7, z=150)
    img = e.render()

    fig, ax = lienzo(100, 44)
    ext = poner(ax, img, 50, 21, 100)
    P = Lienzo(ext, W, H)
    ax.plot([P(950, 30)[0]] * 2, [P(950, 30)[1], P(950, 730)[1]], color="#b9c3d1", lw=1, ls="--")
    titulo_panel(ax, *P(470, 40), "1 · PASIVA: se retira el estímulo", AZ_OSC, fs=7)
    titulo_panel(ax, *P(1430, 40), "2 · ACTIVA: frenos que actúan", ROJO_OSC, fs=7)
    rotulo(ax, "queda poco antígeno", P(330, 700), P(480, 640), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "efectores sin señales de supervivencia\n→ apoptosis (CONTRACCIÓN)", P(470, 140), P(420, 230),
           color=GRIS_OSC, fs=5.8)
    rotulo(ax, "linfocitos de memoria", P(820, 650), P(780, 580), color=OCRE, fs=5.8)
    rotulo(ax, "Treg FOXP3⁺", P(1010, 110), P(1080, 180), color=ROSA_OSC, fs=5.8)
    rotulo(ax, "IL-10 y TGF-β", P(1150, 430), P(1240, 340), color="#2471a3", fs=5.8)
    rotulo(ax, "APC", P(1200, 640), P(1290, 540), color=NAR_OSC, fs=5.8)
    rotulo(ax, "PD-1 / CTLA-4: receptores\ninhibidores del T activado", P(1760, 130), P(1500, 370), color=ROJO_OSC,
           fs=5.8)
    rotulo(ax, "el T consume IL-2 y se frena", P(1640, 715), P(1720, 640), color=VERDE_OSC, fs=5.8)
    guardar_fig(fig, "01_pasiva_activa.png")


# ================================================================== 02 dónde frena el complemento
def complemento_frenos():
    W, H = 2000, 900
    e = Escena(W, H)
    rng = np.random.default_rng(2)
    yM = 520
    f = lambda x: yM
    membrana_curva(e, f, 0, 930, z=40, cabeza=MEMB_MICRO, cola=hex2rgb("#f3e2c6"))
    membrana_curva(e, f, 1070, W, z=40)
    # MICROBIO: C3b y convertasas, poros del MAC
    for x in (90, 250, 470, 640):
        bola(e, (x, yM - 30, 70), 20, C3B)
        bola(e, (x + 26, yM - 52, 80), 14, BB)
    for x in (360, 800):
        poro(e, x, yM)
    gotas(e, rng, (520, 250), 10, 60, hex2rgb("#e74c3c"), r=6, z=80)
    # inicio: C1 (C1q en ramo) con C1-INH, en el líquido
    cq = np.array([1050, 210, 80])
    for a in np.radians(np.linspace(-60, 60, 6)):
        tip = cq + [110 * np.sin(a), -90 * np.cos(a) * 0.9, 25 * np.cos(3 * a)]
        cadena(e, [cq, tip], 4, hex2rgb("#9fb9d6"))
        bola(e, tip, 13, hex2rgb("#5f86b5"))
    bola(e, cq + [0, 26, 0], 22, hex2rgb("#3d6aa3"))
    bola(e, cq + [44, 44, 30], 20, FI * 0.9 + 0.1)
    # CÉLULA PROPIA
    x = 1180   # CD55 (DAF) por GPI con C4b2a / C3bBb deshaciéndose
    t = gpi(e, x, yM, REG)
    ccp(e, t, t + [0, -100, 0], 4, REG, r=11)
    bola(e, (x + 50, yM - 30, 70), 20, C3B)
    bola(e, (x + 95, yM - 120, 90), 14, BB)
    x = 1400   # CD46 (MCP) transmembrana + factor I cortando C3b
    transmembrana(e, x, yM, 30, 40, REG)
    ccp(e, (x, yM - 40, 60), (x, yM - 130, 60), 4, REG, r=11)
    bola(e, (x + 45, yM - 30, 70), 20, IC3B)
    bola(e, (x + 60, yM - 90, 90), 18, FI)
    x = 1620   # factor H sobre C3b
    bola(e, (x, yM - 30, 70), 20, C3B)
    pts = [np.array([x - 60 + 9 * k, yM - 60 - 120 * np.sin(k / 19 * np.pi) * 0.7, 90]) for k in range(20)]
    for k, q in enumerate(pts):
        bola(e, q, 8, FH * (1.0 if k % 2 else 0.88), brillo=0.3)
    x = 1840   # CD59 frente a C5b-8 sin poro
    t = gpi(e, x, yM, CD59C)
    bola(e, t + [0, -8, 0], 14, CD59C)
    cadena(e, [(x - 50, yM - 10, 70), (x - 45, yM - 70, 70)], 9, C5B)
    for k in range(3):
        bola(e, (x - 30 + 40 * k, yM - 170 - 20 * k, 90), 11, C9)
    img = e.render()

    fig, ax = lienzo(100, 46)
    ext = poner(ax, img, 50, 22.5, 100)
    P = Lienzo(ext, W, H)
    ax.add_patch(Polygon([P(0, 0), P(W, 0), P(W, yM), P(0, yM)], closed=True, fc=LUZ_BG, ec="none", zorder=0.2))
    ax.add_patch(Polygon([P(0, yM), P(930, yM), P(930, H), P(0, H)], closed=True, fc=MICRO_BG, ec="none", zorder=0.2))
    ax.add_patch(Polygon([P(1070, yM), P(W, yM), P(W, H), P(1070, H)], closed=True, fc=DENTRO_BG, ec="none",
                         zorder=0.2))
    titulo_panel(ax, *P(460, 40), "MICROBIO: sin frenos → amplificación y lisis", ROJO_OSC, fs=7)
    titulo_panel(ax, *P(1540, 40), "CÉLULA PROPIA: frenos en serie", VERDE_OSC, fs=7)
    rotulo(ax, "C3b + Bb = convertasa C3bBb\n(el bucle se amplifica)", P(150, 300), P(116, 470), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "MAC (C5b-9): poro de C9", P(560, 700), P(380, 600), color=MOR_OSC, fs=5.8)
    rotulo(ax, "C3a y C5a: inflamación", P(760, 150), P(560, 240), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "1 · INICIO: C1-INH inactiva\nC1r/C1s (y las MASP)", P(1050, 100), P(1090, 255), color=AZ_OSC, fs=5.8)
    rotulo(ax, "2 · CD55 (DAF): deshace\nla convertasa (Bb se va)", P(1180, 300), P(1180, 400), color=ROSA_OSC, fs=5.8)
    rotulo(ax, "3 · CD46 (MCP) + factor I:\nC3b → iC3b", P(1420, 700), P(1460, 430), color=ROSA_OSC, fs=5.8)
    rotulo(ax, "factor H (soluble):\ncompite con B y es cofactor", P(1660, 300), P(1620, 420), color=OCRE, fs=5.8)
    rotulo(ax, "4 · CD59: impide que C9\npolimerice → sin poro", P(1800, 720), P(1840, 480), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "membrana del microbio", P(240, 840), P(240, 540), color=NAR_OSC, fs=5.8)
    rotulo(ax, "membrana propia", P(1150, 840), P(1250, 540), color=NAR_OSC, fs=5.8)
    guardar_fig(fig, "02_complemento_frenos.png")


# ================================================================== 03 desmontar convertasas e inactivar C3b
def convertasa():
    W, H = 2000, 820
    e = Escena(W, H)
    yM = 560
    f = lambda x: yM
    membrana_curva(e, f, 0, 1500, z=40)
    membrana_curva(e, f, 1560, W, z=40, cabeza=MEMB_MICRO, cola=hex2rgb("#f3e2c6"))
    # paso 1: convertasa intacta
    bola(e, (230, yM - 32, 70), 24, C3B)
    bola(e, (262, yM - 66, 80), 17, BB)
    # paso 2: DAF/CR1 la deshace
    t = gpi(e, 640, yM, REG)
    ccp(e, t, t + [0, -110, 0], 4, REG, r=11)
    bola(e, (700, yM - 32, 70), 24, C3B)
    bola(e, (790, yM - 200, 90), 17, BB)
    # paso 3: cofactor + factor I → iC3b
    transmembrana(e, 1060, yM, 30, 40, REG)
    ccp(e, (1060, yM - 40, 60), (1060, yM - 140, 60), 4, REG, r=11)
    bola(e, (1115, yM - 30, 70), 24, IC3B)
    bola(e, (1135, yM - 105, 95), 21, FI)
    # paso 4: iC3b en un microbio reconocido por CR3 de un fagocito
    bola(e, (1780, yM - 30, 70), 24, IC3B)
    e.celula((1780, 60, -100), 230, COL["macro"], semilla=3, bultos=0.05)
    cadena(e, [(1780, 260, 60), (1780, yM - 70, 60)], 6, hex2rgb("#2471a3"))
    bola(e, (1780, yM - 66, 70), 12, hex2rgb("#2471a3"))
    img = e.render()

    fig, ax = lienzo(100, 41)
    ext = poner(ax, img, 50, 20.5, 100)
    P = Lienzo(ext, W, H)
    ax.add_patch(Polygon([P(0, 0), P(W, 0), P(W, yM), P(0, yM)], closed=True, fc=LUZ_BG, ec="none", zorder=0.2))
    ax.add_patch(Polygon([P(0, yM), P(1500, yM), P(1500, H), P(0, H)], closed=True, fc=DENTRO_BG, ec="none",
                         zorder=0.2))
    ax.add_patch(Polygon([P(1560, yM), P(W, yM), P(W, H), P(1560, H)], closed=True, fc=MICRO_BG, ec="none",
                         zorder=0.2))
    for x, s, col in ((230, "1 · FORMADA", VERDE_OSC), (700, "2 · DESMONTAR", ROSA_OSC),
                      (1100, "3 · ESCINDIR", MOR_OSC), (1780, "4 · OPSONIZAR", AZ_OSC)):
        nombre(ax, s, P(x, 740), color=col, fs=6.6)
    for a, b in ((380, 520), (860, 960), (1280, 1600)):
        flecha3d(ax, P(a, 700), P(b, 700), GRIS_OSC, lw=1.6)
    rotulo(ax, "C3bBb (convertasa de C3)", P(250, 380), P(240, 520), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "CD55 (DAF) o CR1 acelera\nel decaimiento", P(470, 330), P(640, 440), color=ROSA_OSC, fs=5.8)
    rotulo(ax, "Bb se suelta", P(900, 250), P(800, 350), color=NAR_OSC, fs=5.8)
    rotulo(ax, "cofactor: CD46, CR1,\nfactor H o C4BP", P(900, 470), P(1050, 470), color=ROSA_OSC, fs=5.8)
    rotulo(ax, "factor I corta C3b", P(1270, 300), P(1150, 440), color=MOR_OSC, fs=5.8)
    rotulo(ax, "iC3b: ya no forma\nconvertasas", P(1330, 470), P(1130, 535), color="#5a8f3a", fs=5.8)
    rotulo(ax, "fagocito", P(1560, 120), P(1650, 160), color=NAR_OSC, fs=5.8)
    rotulo(ax, "CR3/CR4 reconoce iC3b:\nsigue siendo OPSONINA", P(1600, 380), P(1775, 420), color=AZ_OSC, fs=5.8)
    guardar_fig(fig, "03_convertasa.png")


# ================================================================== 04 frenos de la fase terminal
def terminal():
    W, H = 1900, 820
    e = Escena(W, H)
    yM = 560
    f = lambda x: yM
    membrana_curva(e, f, 700, 1300, z=40)
    membrana_curva(e, f, 1380, W, z=40, cabeza=MEMB_MICRO, cola=hex2rgb("#f3e2c6"))
    # fase soluble: vitronectina y clusterina secuestran C5b-7
    for k, (x, y, col) in enumerate(((220, 330, hex2rgb("#16a085")), (470, 520, hex2rgb("#2980b9")))):
        cadena(e, [(x - 40, y + 20, 80), (x + 10, y - 20, 80), (x + 50, y + 10, 80)], 11, C5B)
        bola(e, (x + 55, y + 12, 90), 14, C9 * 0.7 + 0.2)
        e.esferas(np.array([[x + 15 * np.cos(a), y - 50 + 15 * np.sin(a), 110] for a in np.linspace(0, 6, 7)]), 14,
                  col, brillo=0.35)
    # membrana propia: C5b-8 + CD59, C9 sin polimerizar
    t = gpi(e, 1000, yM, CD59C)
    bola(e, t + [0, -8, 0], 15, CD59C)
    cadena(e, [(940, yM - 10, 70), (950, yM - 90, 70), (980, yM - 120, 80)], 10, C5B)
    for k in range(4):
        bola(e, (880 + 70 * k, 230 - 25 * (k % 2), 90), 12, C9)
    # microbio: poro completo
    poro(e, 1640, yM, r=34, alto=130, n=14)
    img = e.render()

    fig, ax = lienzo(100, 43)
    ext = poner(ax, img, 50, 21.5, 100)
    P = Lienzo(ext, W, H)
    ax.add_patch(Polygon([P(0, 0), P(W, 0), P(W, yM), P(0, yM)], closed=True, fc=LUZ_BG, ec="none", zorder=0.2))
    ax.add_patch(Polygon([P(0, yM), P(700, yM), P(700, H), P(0, H)], closed=True, fc=LUZ_BG, ec="none", zorder=0.2))
    ax.add_patch(Polygon([P(700, yM), P(1300, yM), P(1300, H), P(700, H)], closed=True, fc=DENTRO_BG, ec="none",
                         zorder=0.2))
    ax.add_patch(Polygon([P(1380, yM), P(W, yM), P(W, H), P(1380, H)], closed=True, fc=MICRO_BG, ec="none",
                         zorder=0.2))
    titulo_panel(ax, *P(350, 40), "EN EL PLASMA: secuestrar", AZ_OSC, fs=7)
    titulo_panel(ax, *P(1000, 40), "EN LA MEMBRANA PROPIA", VERDE_OSC, fs=7)
    titulo_panel(ax, *P(1640, 40), "EN EL MICROBIO", ROJO_OSC, fs=7)
    rotulo(ax, "vitronectina (antigua proteína S)", P(260, 160), P(230, 270), color=TEAL_OSC, fs=5.8)
    rotulo(ax, "clusterina", P(560, 700), P(480, 480), color=AZ_OSC, fs=5.8)
    rotulo(ax, "C5b-7 soluble: no llega a insertarse", P(330, 760), P(250, 350), color=AZ_OSC, fs=5.8)
    rotulo(ax, "C5b-8 en la membrana", P(780, 400), P(950, 470), color=AZ_OSC, fs=5.8)
    rotulo(ax, "CD59 (GPI) bloquea C8 → C9", P(1100, 700), P(1010, 520), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "C9 libres: no polimerizan", P(1150, 140), P(1090, 220), color=MOR_OSC, fs=5.8)
    rotulo(ax, "poro de C9 polimerizado:\nlisis osmótica", P(1640, 760), P(1640, 620), color=MOR_OSC, fs=5.8)
    guardar_fig(fig, "04_terminal.png")


# ================================================================== 05 retroalimentación por FcγRIIB
def fcgriib():
    W, H = 1900, 980
    e = Escena(W, H)
    yM = 560
    f = lambda x: yM + 12 * np.sin(x / 300)
    membrana_curva(e, f, 0, W, z=40)
    # BCR = Ig de membrana + Igα/Igβ con ITAM
    def bcr(x):
        y = f(x)
        tips = igg_en(e, (x, y - 14, 70), 1.35, fab=COL["bcr_h"], colL=COL["bcr_l"], colfc=COL["bcr_h"] * 0.85)
        for dx in (-26, 26):
            cadena(e, [(x + dx, y - 40, 50), (x + dx, y + 90, 50)], 6, hex2rgb("#7fa7de"))
        return tips
    # IZQUIERDA: antígeno libre → activación
    tipsL = bcr(360)
    for tp in tipsL:
        bola(e, tp + [0, -18, 20], 18, AG)
    for dx, dy in ((-26, 60), (-26, 80), (26, 60), (26, 80)):
        bola(e, (360 + dx, f(360) + dy, 75), 6.5, FOSF, brillo=0.5)
    bola(e, (360, f(360) + 140, 80), 30, QUIN)
    # DERECHA: inmunocomplejo co-liga BCR y FcγRIIB
    x, xr = 1130, 1480
    tipsR = bcr(x)
    cadena(e, [(xr, f(xr) - 60, 60), (xr, f(xr) + 70, 60)], 6, hex2rgb("#16a085"))
    bola(e, (xr, f(xr) - 62, 70), 14, hex2rgb("#16a085"))
    tipsI = igg_en(e, (xr, f(xr) - 72, 72), 1.35, fab=hex2rgb("#c97b2e"), colL=hex2rgb("#f0b27a"),
                   colfc=hex2rgb("#e0842a"))
    a_, b_ = tipsR[0], tipsI[1]
    zz = max(a_[2], b_[2]) + 30
    for t in np.linspace(0, 1, 5):
        q = a_ + (b_ - a_) * t
        bola(e, (q[0], q[1] - 20 - 12 * np.sin(np.pi * t), zz), 17, AG)
    bola(e, tipsR[1] + [0, -18, 20], 17, AG)
    bola(e, tipsI[0] + [0, -18, 20], 17, AG)
    bola(e, (xr, f(xr) + 60, 80), 6.5, FOSF, brillo=0.5)
    bola(e, (xr + 20, f(xr) + 120, 90), 30, FOSFATASA)
    for k in range(9):  # PIP3 en la hoja interna
        xx = 1300 + 45 * k
        bola(e, (xx, f(xx) + 22, 70), 7, hex2rgb("#9b59b6") if k % 3 else hex2rgb("#d2b4de"), brillo=0.4)
    img = e.render()

    fig, ax = lienzo(100, 52)
    ext = poner(ax, img, 50, 25.5, 100)
    P = Lienzo(ext, W, H)
    fondos(ax, P, f, W, H, fuera=LUZ_BG, dentro=DENTRO_BG)
    ax.plot([P(800, 40)[0]] * 2, [P(800, 40)[1], P(800, 940)[1]], color="#b9c3d1", lw=1, ls="--")
    titulo_panel(ax, *P(380, 40), "ANTÍGENO LIBRE → ACTIVACIÓN", VERDE_OSC, fs=7)
    titulo_panel(ax, *P(1350, 40), "ANTÍGENO + IgG (INMUNOCOMPLEJO) → FRENO", ROJO_OSC, fs=7)
    fosfatos(ax, P, [(360 + dx, f(360) + dy) for dx, dy in ((-26, 60), (-26, 80), (26, 60), (26, 80))])
    fosfatos(ax, P, [(xr, f(xr) + 60)])
    rotulo(ax, "antígeno libre", P(180, 180), P(*(tipsL[0][:2] + [0, -18])), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "BCR (Ig de membrana)", P(140, 440), P(330, 450), color=AZ_OSC, fs=5.8)
    rotulo(ax, "Igα/Igβ con ITAM fosforilados", P(160, 820), P(335, 640), color=OCRE, fs=5.8)
    rotulo(ax, "Syk → señal de activación", P(560, 860), P(390, 720), color=AZ_OSC, fs=5.8)
    rotulo(ax, "IgG ya secretada", P(1720, 200), P(1560, 360), color=NAR_OSC, fs=5.8)
    rotulo(ax, "antígeno: puente entre BCR e IgG", P(1300, 150), P(*((tipsR[0][:2] + tipsI[1][:2]) / 2 + [0, -32])),
           color=ROJO_OSC, fs=5.8)
    rotulo(ax, "el BCR reconoce el antígeno", P(920, 260), P(1080, 420), color=AZ_OSC, fs=5.8)
    rotulo(ax, "FcγRIIB (CD32B) une el Fc", P(1700, 480), P(1490, 505), color=TEAL_OSC, fs=5.8)
    rotulo(ax, "ITIM fosforilado", P(1780, 640), P(1540, 620), color=OCRE, fs=5.8)
    rotulo(ax, "SHIP-1: ↓ PIP3 → ↓ activación del B", P(1600, 860), P(1560, 690), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "PIP3 (hoja interna)", P(1150, 760), P(1345, 600), color=MOR_OSC, fs=5.8)
    guardar_fig(fig, "05_fcgriib.png")


# ================================================================== 06 redes idiotípicas
def idiotipo():
    W, H = 1500, 640
    e = Escena(W, H)
    # 1: antígeno + Ac1
    t1 = igg_en(e, (330, 610, 40), 1.6, fab=hex2rgb("#3f6fc4"), colL=hex2rgb("#9dbcf0"))
    for tp in t1:
        bola(e, tp + [0, -20, 30], 20, AG)
    # 2: Ac1 + Ac2 que reconoce su región variable (Ac2 boca abajo, su Fab toca el Fab de Ac1)
    t2 = igg_en(e, (1100, 610, 40), 1.6, fab=hex2rgb("#3f6fc4"), colL=hex2rgb("#9dbcf0"))
    tip = t2[1]
    t3 = igg_en(e, tip + [0, -6, 10], 1.4, ang=180, fab=hex2rgb("#8e44ad"), colL=hex2rgb("#d2b4de"),
                colfc=hex2rgb("#c39bd3"), ancla=0)
    bola(e, tip + [0, 4, 40], 9, hex2rgb("#f1c40f"))
    img = e.render()

    fig, ax = lienzo(100, 41)
    ext = poner(ax, img, 50, 20.5, 100)
    P = Lienzo(ext, W, H)
    ax.plot([P(720, 40)[0]] * 2, [P(720, 40)[1], P(720, 610)[1]], color="#b9c3d1", lw=1, ls="--")
    titulo_panel(ax, *P(330, 40), "1 · Ac1 reconoce el antígeno", AZ_OSC, fs=7)
    titulo_panel(ax, *P(1100, 40), "2 · Ac2 (anti-idiotipo) reconoce a Ac1", MOR_OSC, fs=7)
    rotulo(ax, "antígeno", P(150, 200), P(t1[0][0], t1[0][1] - 20), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "Ac1", P(130, 500), P(280, 480), color=AZ_OSC, fs=5.8)
    rotulo(ax, "idiotipo: determinantes de la\nregión variable de Ac1", P(1360, 450), P(tip[0], tip[1] + 4),
           color=OCRE, fs=5.8)
    rotulo(ax, "Ac2: bloquea a Ac1 o imita\nal antígeno (imagen interna)", P(1370, 150), P(t3[1][0], t3[1][1]),
           color=MOR_OSC, fs=5.8)
    rotulo(ax, "Ac1", P(880, 520), P(1030, 520), color=AZ_OSC, fs=5.8)
    guardar_fig(fig, "06_idiotipo.png")


# ================================================================== 07 CTLA-4 y PD-1
def ctla4_pd1():
    W, H = 2000, 900
    e = Escena(W, H)
    yT, yA = 260, 640
    fT = lambda x: yT
    fA = lambda x: yA
    membrana_curva(e, fT, 0, W, z=40, cabeza=hex2rgb("#cfe5c4"), cola=hex2rgb("#eef6ea"))
    membrana_curva(e, fA, 0, W, z=40)
    def par(x, colT, colA, hueco=0, largoT=170, largoA=170):
        cadena(e, [(x, yT + 10, 60), (x, yT + largoT, 60)], 7, colT)
        bola(e, (x, yT + largoT + 8, 70), 15, colT)
        cadena(e, [(x + hueco, yA - 10, 60), (x + hueco, yA - largoA, 60)], 7, colA)
        bola(e, (x + hueco, yA - largoA - 8, 70), 15, colA)
    # CD28–B7 (activación)
    par(200, CD28C, B7)
    # CTLA-4 compite y arranca B7 (transendocitosis)
    par(520, CTLA, B7)
    par(640, CTLA, B7, largoA=40)
    v = np.array([760, 120, 60])
    e.celula(tuple(v), 52, hex2rgb("#eadcf3"), semilla=2, bultos=0.02)
    bola(e, v + [-10, 0, 40], 12, B7)
    bola(e, v + [14, 10, 40], 12, B7)
    for k in range(4):
        bola(e, (430 + 60 * k, yA + 50, 70), 9, B7 * 0.6 + 0.3)
    # PD-1–PD-L1 con SHP-2
    par(1350, PD1C, PDL1)
    bola(e, (1350, yT - 70, 80), 26, FOSFATASA)
    bola(e, (1350, yT - 30, 70), 6.5, FOSF, brillo=0.5)
    # TCR–MHC al lado (señal que se apaga)
    par(1580, COL["tcr"], COL["mhc"])
    bola(e, (1580, yT - 30, 70), 6.5, hex2rgb("#bdc3c7"), brillo=0.4)
    img = e.render()

    fig, ax = lienzo(100, 45)
    ext = poner(ax, img, 50, 22, 100)
    P = Lienzo(ext, W, H)
    ax.add_patch(Polygon([P(0, 0), P(W, 0), P(W, yT), P(0, yT)], closed=True, fc="#eef7ec", ec="none", zorder=0.2))
    ax.add_patch(Polygon([P(0, yA), P(W, yA), P(W, H), P(0, H)], closed=True, fc=DENTRO_BG, ec="none", zorder=0.2))
    ax.plot([P(1000, 280)[0]] * 2, [P(1000, 280)[1], P(1000, 620)[1]], color="#b9c3d1", lw=1, ls="--")
    nombre(ax, "LINFOCITO T", P(100, 40), color=VERDE_OSC, fs=6.4)
    nombre(ax, "APC", P(80, 860), color=NAR_OSC, fs=6.4)
    fosfatos(ax, P, [(1350, yT - 30)])
    rotulo(ax, "CD28–B7: coestimulación", P(300, 470), P(210, 440), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "CTLA-4 compite con CD28\n(más afinidad por CD80/CD86)", P(520, 760), P(520, 470), color=MOR_OSC, fs=5.8)
    rotulo(ax, "transendocitosis: el T se\nlleva el B7 de la APC", P(420, 80), P(712, 115), color=MOR_OSC, fs=5.8)
    rotulo(ax, "la APC queda con menos B7", P(870, 760), P(620, 690), color=NAR_OSC, fs=5.8)
    rotulo(ax, "PD-1 – PD-L1/PD-L2", P(1200, 760), P(1350, 470), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "ITIM/ITSM → SHP-2", P(1170, 120), P(1320, 190), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "SHP-2 desfosforila: ↓ señal\ndel TCR y de CD28", P(1780, 120), P(1580, 230), color=ROJO_OSC, fs=5.8)
    rotulo(ax, "TCR – MHC·péptido", P(1820, 760), P(1590, 470), color=TEAL_OSC, fs=5.8)
    guardar_fig(fig, "07_ctla4_pd1.png")


# ================================================================== 08 ITAM e ITIM
def itam_itim():
    W, H = 1900, 900
    e = Escena(W, H)
    yM = 300
    f = lambda x: yM
    membrana_curva(e, f, 0, W, z=40)
    # receptor activador con ITAM
    x = 450
    for dx in (-22, 22):
        cadena(e, [(x + dx, yM - 170, 60), (x + dx, yM + 220, 60)], 7, hex2rgb("#5d8fd1"))
    bola(e, (x, yM - 185, 70), 30, hex2rgb("#3f6fc4"))
    bola(e, (x - 40, yM - 230, 80), 18, AG)
    for dy in (120, 190):
        for dx in (-22, 22):
            bola(e, (x + dx, yM + dy, 75), 7.5, FOSF, brillo=0.5)
    bola(e, (x - 110, yM + 90, 80), 30, hex2rgb("#5dade2"))      # Src
    e.esferas(np.array([[x + 80, yM + 140, 80], [x + 80, yM + 190, 80]]), 22, QUIN, brillo=0.35)  # SH2 x2
    bola(e, (x + 140, yM + 250, 90), 38, QUIN)
    # receptor inhibidor con ITIM
    x = 1350
    cadena(e, [(x, yM - 170, 60), (x, yM + 200, 60)], 7, hex2rgb("#16a085"))
    bola(e, (x, yM - 185, 70), 28, hex2rgb("#1abc9c"))
    bola(e, (x, yM + 150, 75), 7.5, FOSF, brillo=0.5)
    bola(e, (x - 110, yM + 90, 80), 30, hex2rgb("#5dade2"))
    bola(e, (x + 90, yM + 170, 85), 36, FOSFATASA)
    img = e.render()

    fig, ax = lienzo(100, 46)
    ext = poner(ax, img, 50, 22.5, 100)
    P = Lienzo(ext, W, H)
    fondos(ax, P, f, W, H, fuera=LUZ_BG, dentro=DENTRO_BG)
    ax.plot([P(900, 340)[0]] * 2, [P(900, 340)[1], P(900, 880)[1]], color="#b9c3d1", lw=1, ls="--")
    titulo_panel(ax, *P(450, 30), "ITAM · ACTIVACIÓN", AZ_OSC, fs=7)
    titulo_panel(ax, *P(1350, 30), "ITIM · INHIBICIÓN", ROJO_OSC, fs=7)
    fosfatos(ax, P, [(450 + dx, yM + dy) for dy in (120, 190) for dx in (-22, 22)] + [(1350, yM + 150)])
    rotulo(ax, "TCR · BCR · FcγRI · FcεRI", P(170, 110), P(420, 120), color=AZ_OSC, fs=5.8)
    rotulo(ax, "ITAM: YxxL/I – 6-8 aa – YxxL/I\n(dos tirosinas)", P(180, 720), P(428, 490), color=OCRE, fs=5.8)
    rotulo(ax, "Src (Lck, Lyn) fosforila", P(160, 330), P(330, 390), color="#2471a3", fs=5.8)
    rotulo(ax, "ZAP-70 (T) o Syk (B, FcεRI)\nse une con sus dos SH2", P(780, 400), P(550, 450), color=AZ_OSC, fs=5.8)
    rotulo(ax, "Ca²⁺→NFAT · PKC→NF-κB · RAS→AP-1", P(560, 860), P(590, 580), color=AZ_OSC, fs=5.8)
    rotulo(ax, "FcγRIIB · CD22 · KIR · PD-1", P(1640, 110), P(1380, 120), color=TEAL_OSC, fs=5.8)
    rotulo(ax, "ITIM: (I/V/L)xYxx(L/V)\n(una tirosina)", P(1100, 720), P(1350, 460), color=OCRE, fs=5.8)
    rotulo(ax, "Src también lo fosforila", P(1080, 330), P(1235, 390), color="#2471a3", fs=5.8)
    rotulo(ax, "SHP-1/2 (proteínas) o\nSHIP (lípidos: PIP3)", P(1700, 640), P(1460, 480), color=ROJO_OSC, fs=5.8)
    nombre(ax, "la célula SUMA ambas señales", P(1500, 860), color=GRIS_OSC, fs=6)
    guardar_fig(fig, "08_itam_itim.png")


if __name__ == "__main__":
    todos = ["pasiva_activa", "complemento_frenos", "convertasa", "terminal", "fcgriib", "idiotipo", "ctla4_pd1",
             "itam_itim"]
    for n in (sys.argv[1:] or todos):
        globals()[n]()
        print("ok", n)
