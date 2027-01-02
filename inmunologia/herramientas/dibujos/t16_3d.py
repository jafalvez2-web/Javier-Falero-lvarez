"""Dibujos 3D (realistas, sin leyendas) del Tema 16. Uso: python3 t16_3d.py [nombre_funcion ...]
Estructuras reales del PDB (carpeta pdb/): 7XQ8 BCR IgM con Igα/Igβ · 1GHQ C3d-CR2 · 7JIC CD19-CD81 ·
3FXI TLR4-MD2-LPS · 1IGT IgG · 1FYT TCR-MHC-II-péptido · 3QD6 CD40L-CD40 · 1F6A IgE-FcεRI · 6H03 MAC."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import lienzo, guardar, nota, titulo_panel, remate, chispa, TINTA, GRIS_OSC, AZUL, MORADO, ROJO, VERDE, NARANJA  # noqa
from realista import Escena, pdb, hex2rgb, rot_x, rot_y, rot_z, poner, Textura  # noqa
from escenas import (COL, rotulo, nombre, Lienzo, Mundo, preparar, igg, poner_igg, igm, linfocito,  # noqa
                     apoptotica, plasmatica, fdc, con_granulos, virus, bacteria, macrofago, adn, anillo_adn,
                     flecha3d, microvellosidades)

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.join(RAIZ, "inmunologia", "herramientas", "fuentes", "fig_T16")
os.makedirs(OUT, exist_ok=True)

C_IGA, C_IGB = hex2rgb("#f2b134"), hex2rgb("#e0842a")
C_CR2, C_C3D = hex2rgb("#3d9a5b"), hex2rgb("#a8dd8f")
C_CD19, C_CD81 = hex2rgb("#1f7a6e"), hex2rgb("#7cc7bd")
C_TLR, C_MD2, C_LPS = hex2rgb("#9b59b6"), hex2rgb("#d6a8e6"), hex2rgb("#c0392b")
COLB = {"C": COL["bcr_h"], "v": COL["bcr_h"], "L": COL["bcr_l"], "R": COL["bcr_l"], "A": C_IGA, "B": C_IGB}
AZ_OSC = "#2a4f91"
VERDE_OSC = "#256b3d"
ROJO_OSC = "#8e2f1f"
MOR_OSC = "#5b3a85"


def guardar_fig(fig, nombre_png):
    guardar(fig, os.path.join(OUT, nombre_png))


def _bcr():
    return preparar("7XQ8", ["C", "v", "L", "R", "A", "B"],
                    abajo=lambda d, mm: np.isin(d["cadena"][mm], ["A", "B"]) & (d["residuo"][mm] > 150))


# ================================================================== 01 visión general
def vision_general():
    W, H = 1900, 950
    e = Escena(W, H)
    rng = np.random.default_rng(1)
    linfocito(e, (190, 470, 0), 85, COL["B"], semilla=1)
    virus(e, (330, 300, 30), 34, semilla=2)
    clon = [(600, 380), (700, 430), (610, 520), (720, 560), (520, 460), (800, 490), (680, 330)]
    for k, (x, y) in enumerate(clon):
        linfocito(e, (x, y, rng.uniform(-20, 20)), 52, COL["B"] * rng.uniform(0.96, 1.02), semilla=10 + k)
    plasmatica(e, (1160, 210, 0), 92, semilla=3)
    for k, (x, y) in enumerate([(1350, 120), (1390, 270), (1330, 360)]):
        igm(e, (x, y, 30), 0.42, giro=20 * k)
    fdc(e, (1110, 690, -60), R=34, n=9, largo=150, semilla=5)
    for k, (x, y) in enumerate([(1010, 610), (1210, 620), (1040, 790), (1200, 780), (1110, 560)]):
        linfocito(e, (x, y, 20), 36, COL["B"], semilla=30 + k)
    plasmatica(e, (1620, 600, 0), 78, semilla=4)
    for k, (x, y) in enumerate([(1780, 520), (1790, 660)]):
        poner_igg(e, (x, y, 30), 0.55, ang=-30 + 50 * k)
    linfocito(e, (1610, 830, 0), 58, COL["memoria"], semilla=40)
    img = e.render()

    fig, ax = lienzo(100, 54)
    ext = poner(ax, img, 50, 26, 100)
    P = Lienzo(ext, W, H)
    flecha3d(ax, P(300, 470), P(450, 455), TINTA)
    flecha3d(ax, P(860, 380), P(1040, 240), NARANJA, curva=-0.15)
    flecha3d(ax, P(860, 560), P(960, 660), AZUL, curva=0.15)
    flecha3d(ax, P(1300, 690), P(1520, 620), AZUL)
    flecha3d(ax, P(1300, 740), P(1530, 820), AZUL)
    rotulo(ax, "linfocito B virgen\n(BCR IgM + IgD)", P(190, 640), P(190, 560), color=AZ_OSC)
    rotulo(ax, "antígeno", P(330, 200), P(330, 262), color=ROJO_OSC)
    rotulo(ax, "expansión clonal: muchas copias\ndel mismo clon", P(660, 690), P(680, 600), color=AZ_OSC)
    rotulo(ax, "plasmática de vida corta", P(1160, 60), P(1160, 125), color=MOR_OSC)
    rotulo(ax, "IgM (pentámero)", P(1600, 300), P(1440, 280), color=MOR_OSC)
    rotulo(ax, "centro germinal", P(1110, 900), P(1110, 840), color=AZ_OSC)
    rotulo(ax, "plasmática\nde larga vida", P(1620, 440), P(1620, 520), color=MOR_OSC)
    rotulo(ax, "IgG", P(1870, 590), P(1810, 590), color=AZ_OSC)
    rotulo(ax, "B memoria", P(1780, 880), P(1665, 850), color="#9a7a1f")
    titulo_panel(ax, *P(640, 150), "RUTA RÁPIDA (extrafolicular)", NARANJA)
    remate(ax, *P(1260, 450), "rápida, pero de baja afinidad", NARANJA, fs=6.3)
    titulo_panel(ax, *P(800, 905), "RUTA REFINADA", AZUL)
    remate(ax, *P(1500, 945), "lenta, pero alta afinidad, cambio de isotipo y memoria", AZUL, fs=6.3)
    nota(ax, 1, 9, 1, "RECONOCER: el BCR ve el antígeno\nnativo y selecciona ese clon", fs=5.9)
    nota(ax, 22, 6, 2, "EXPANDIR: prolifera", fs=5.9)
    guardar_fig(fig, "01_vision_general.png")


# ================================================================== 02 antígeno en el ganglio
def antigeno_ganglio():
    W, H = 1800, 1050
    e = Escena(W, H)
    rng = np.random.default_rng(3)
    for x, y in [(240, 150), (330, 110), (420, 170), (520, 120), (300, 210)]:
        e.esferas(np.array([[x, y, 20]]), 11, COL["ag"], brillo=0.35)
    tubo = np.array([[470 + 6 * np.sin(t / 40), t, -10] for t in np.arange(250, 700, 3)])
    e.esferas(tubo, 22, hex2rgb("#d9dfe8"), brillo=0.05)
    for y in (330, 450, 570):
        e.esferas(np.array([[470 + 6 * np.sin(y / 40), y, 22]]), 11, COL["ag"], brillo=0.35)
    bacteria(e, (1160, 120, 0), 70, 28, semilla=1)
    bacteria(e, (1340, 170, 0), 62, 26, semilla=2)
    macrofago(e, (1000, 300, 0), 82, semilla=4)
    for a in np.linspace(-2.6, -0.5, 6):
        c = np.array([1000 + np.cos(a) * 125, 300 + np.sin(a) * 110, 50])
        e.esferas(c + rng.normal(0, 6, (5, 3)), 9, COL["ag"], brillo=0.3)
    fdc(e, (1000, 760, -60), R=48, n=10, largo=250, semilla=6)
    linfocito(e, (650, 780, 30), 62, COL["B"], semilla=7)
    linfocito(e, (1400, 820, 30), 58, COL["B"], semilla=8)
    e.esferas(np.array([[700, 715, 80]]), 11, COL["ag"], brillo=0.35)
    img = e.render()

    from matplotlib.patches import Ellipse, Wedge
    fig, ax = lienzo(100, 60)
    ax.add_patch(Wedge((50, -62), 120, 52, 128, width=14, fc="#e3eef6", ec="#9fbdd3", lw=1, zorder=0.3))
    ax.add_patch(Ellipse((52, 15), 70, 32, fc="#edf2fb", ec="#7d9bd0", lw=1, ls="--", zorder=0.3))
    ext = poner(ax, img, 50, 30, 100)
    P = Lienzo(ext, W, H)
    nombre(ax, "seno subcapsular", P(150, 300), color="#3f6f8f", it=True)
    nombre(ax, "FOLÍCULO (zona B)", P(1550, 650), color="#3d6fb6")
    rotulo(ax, "linfa aferente", P(110, 60), P(220, 140), color="#3f6f8f")
    rotulo(ax, "antígeno pequeño", P(620, 70), P(520, 115), color=ROJO_OSC)
    rotulo(ax, "conducto", P(330, 470), P(455, 470), color=GRIS_OSC)
    rotulo(ax, "bacteria /\ninmunocomplejo", P(1550, 90), P(1380, 160), color="#8a5a20")
    rotulo(ax, "macrófago\ndel seno", P(780, 250), P(905, 290), color="#8a5a20")
    rotulo(ax, "FDC (guarda el\nantígeno intacto)", P(1270, 560), P(1050, 720), color="#b0642a")
    rotulo(ax, "linfocito B", P(560, 920), P(620, 840), color=AZ_OSC)
    nota(ax, 1, 26, 1, "PEQUEÑOS (< ~70 kDa): pasan\nal folículo por los conductos", fs=5.9)
    nota(ax, 70, 46, 2, "GRANDES: los retiene el\nmacrófago y casi no los degrada", fs=5.9)
    nota(ax, 70, 9, 3, "el BCR los reconoce en su forma\nNATIVA (3D), sin procesar", fs=5.9, apunta=P(1350, 790))
    guardar_fig(fig, "02_antigeno_ganglio.png")


# ================================================================== 03 activación del B
def activacion_b():
    W, H = 1700, 1150
    m = Mundo(W, H, 2.05, (W * 0.47, H * 0.70), incl=14)
    m.membrana(-400, 420, -70, 70)
    bcr, cbcr, _ = _bcr()
    bcr[:, 1] -= bcr[:, 1].min() + 30
    pos_bcr = [(-290, 0, -10), (-130, 0, 10)]
    for k, pos in enumerate(pos_bcr):
        m.molecula(bcr, cbcr, COLB, pos, R=rot_y(25 + 60 * k))
        for dx, c in ((-10, C_IGA), (12, C_IGB)):
            x = pos[0] + dx
            m.cadena_bolas((x, -30, pos[2] + 20), (x + 4, -95, pos[2] + 20), 3.2, c)
            m.esferas(np.array([[x + 3, -80, pos[2] + 24], [x + 4, -94, pos[2] + 24]]), 4.5, COL["itam"])
    puntas = []
    for k, pos in enumerate(pos_bcr):
        pp = bcr @ rot_y(25 + 60 * k).T + np.asarray(pos)
        puntas.append(pp[np.argmax(pp[:, 1])])
    ysup = max(pt[1] for pt in puntas) + 4
    cr2, ccr2, _ = preparar("1GHQ", ["A", "B"], abajo=lambda d, mm: d["cadena"][mm] == "B")
    cr2[:, 1] -= cr2[:, 1].min()
    base = np.array([20.0, 0, 15])
    ysc = ysup - cr2[:, 1].max() - 2
    m.molecula(cr2, ccr2, {"A": C_C3D, "B": C_CR2}, base + [0, ysc, 0])
    for k in range(int((ysc - 8) / 18)):
        m.esferas(np.array([[base[0] + 5 * np.sin(k), ysc - 13 - k * 18, base[2]]]), 8.6, C_CR2)
    rng = np.random.default_rng(3)
    xs, zs = np.arange(-400, 420, 8.0), np.arange(-70, 70, 8.0)
    X, Z = np.meshgrid(xs, zs)
    for yy, col in ((ysup + 30, hex2rgb("#e9a07f")), (ysup + 66, hex2rgb("#d98466"))):
        Pm = np.stack([X.ravel() + rng.normal(0, 1, X.size), yy + rng.normal(0, 1, X.size),
                       Z.ravel() + rng.normal(0, 1, X.size)], 1)
        m.esferas(Pm, 4.4, col, brillo=0.15)
    for x in np.arange(-396, 420, 16.0):
        for z in np.arange(-66, 70, 16.0):
            n = rng.integers(2, 5)
            Pm = np.array([[x + rng.normal(0, 2), ysup + 24 - 6.5 * k, z + rng.normal(0, 2)] for k in range(n)])
            m.esferas(Pm, 3.4, hex2rgb("#b5452f"), brillo=0.1)
    cd, ccd, _ = preparar("7JIC", ["A", "B"], abajo=lambda d, mm: d["cadena"][mm] == "B")
    cd[:, 1] -= cd[:, 1].min() + 28
    m.molecula(cd, ccd, {"A": C_CD19, "B": C_CD81}, (85, 0, -5), R=rot_y(-30))
    m.cadena_bolas((95, -25, 20), (100, -100, 20), 3.2, C_CD19)
    m.esferas(np.array([[100, -85, 24], [101, -99, 24]]), 4.5, COL["itam"])
    tl, ctl, _ = preparar("3FXI", ["A", "C", "E"], abajo=lambda d, mm: (d["cadena"][mm] == "A") & (d["residuo"][mm] > 500))
    tl[:, 1] -= tl[:, 1].min()
    m.molecula(tl, ctl, {"A": C_TLR, "C": C_MD2, "E": C_LPS}, (300, 45, 0), R=rot_y(70))
    m.cadena_bolas((300, 45, 0), (300, -20, 0), 3.0, C_TLR)
    m.esferas(np.array([[300, -32, 4]]), 14, C_TLR)
    img = m.render()

    fig, ax = lienzo(100, 60)
    ext = poner(ax, img, 50, 34, 100)
    P = Lienzo(ext, W, H)

    def A(pw):
        q = m.a_px(np.asarray(pw, float))[0]
        return P(q[0], q[1])
    tlc = (tl @ rot_y(70).T).mean(0) + np.array([300, 45, 0])
    nombre(ax, "pared del microbio: el mismo azúcar repetido muchas veces (epítopos)", A((0, ysup + 50, 70)),
           color="white", fs=6.4, halo="#6e2416")
    nombre(ax, "membrana del linfocito B", A((250, 0, 75)), color="#7a5a1c", fs=6.0)
    rotulo(ax, "BCR (IgM)", A((-30, 170, 0)), A((-120, 150, 10)), color=AZ_OSC)
    rotulo(ax, "Igα / Igβ", A((-40, -70, 0)), A((-103, 15, 25)), color="#a8650f")
    rotulo(ax, "ITAM", A((-200, -95, 20)), A((-123, -92, 30)), color="#a8650f")
    rotulo(ax, "C3d", A((-30, ysup - 25, 15)), A((5, ysup - 25, 15)), color=VERDE_OSC)
    rotulo(ax, "CR2 (CD21)", A((-40, ysc - 70, 15)), A((12, ysc - 70, 15)), color=VERDE_OSC)
    rotulo(ax, "CD19 / CD81", A((150, 70, -5)), A((92, 40, -5)), color="#145249")
    rotulo(ax, "TLR4", A((390, 140, 0)), tuple(A(tlc + [-15, 10, 0])), color="#6c3483")
    rotulo(ax, "LPS", A((400, 70, 0)), tuple(A(tlc + [20, -5, 30])), color=ROJO_OSC)
    nota(ax, 1, 59.5, 1, "dos BCR ENTRECRUZADOS por el mismo microbio: dan la ESPECIFICIDAD", fs=6)
    nota(ax, 1, 6, 2, "Igα/Igβ (ITAM) mandan la señal al interior", fs=6)
    nota(ax, 37, 6, 3, "C3d + CR2: CD19 AMPLIFICA → baja el umbral", fs=6)
    nota(ax, 72, 6, 4, "TLR4: \"contexto microbiano\"", fs=6)
    guardar_fig(fig, "03_activacion_b.png")


# ================================================================== 04 TI-1 y TI-2
def ti1_ti2():
    fig, ax = lienzo(100, 50)
    W1, H1 = 700, 760
    m = Mundo(W1, H1, 1.45, (W1 * 0.5, H1 * 0.76), incl=14)
    m.membrana(-240, 240, -55, 55)
    bcr, cbcr, _ = _bcr()
    bcr[:, 1] -= bcr[:, 1].min() + 30
    m.molecula(bcr, cbcr, COLB, (-95, 0, 0), R=rot_y(40))
    tl, ctl, _ = preparar("3FXI", ["A", "C", "E"], abajo=lambda d, mm: (d["cadena"][mm] == "A") & (d["residuo"][mm] > 500))
    tl[:, 1] -= tl[:, 1].min()
    m.molecula(tl, ctl, {"A": C_TLR, "C": C_MD2, "E": C_LPS}, (120, 45, 0), R=rot_y(70))
    m.cadena_bolas((120, 45, 0), (120, -20, 0), 3.0, C_TLR)
    pb = bcr @ rot_y(40).T + [-95, 0, 0]
    tip = pb[np.argmax(pb[:, 1])]
    lps = np.array([[tip[0] + 12 * np.sin(k), tip[1] + 6 + 7 * k, tip[2]] for k in range(8)])
    m.esferas(lps, 4.2, C_LPS)
    img1 = m.render()
    ext1 = poner(ax, img1, 16.5, 25, 31)
    P1 = Lienzo(ext1, W1, H1)

    def A1(pw):
        q = m.a_px(np.asarray(pw, float))[0]
        return P1(q[0], q[1])
    rotulo(ax, "BCR", A1((-215, 120, 0)), A1((-130, 120, 0)), color=AZ_OSC)
    rotulo(ax, "TLR4", A1((215, 170, 0)), A1((135, 110, 0)), color="#6c3483")
    rotulo(ax, "LPS", A1((tip[0] + 90, tip[1] + 50, 0)), A1(lps[5]), color=ROJO_OSC)
    W2, H2 = 700, 760
    e = Escena(W2, H2)
    cols = ["#a9c8f2", "#9fd7c8", "#f2c69b", "#c9b3e8", "#f3a9a0", "#b8d98f"]
    pos = [(190, 210), (480, 200), (330, 380), (170, 550), (480, 550), (330, 680)]
    for k, ((x, y), c) in enumerate(zip(pos, cols)):
        linfocito(e, (x, y, 0), 84, hex2rgb(c), semilla=50 + k)
        for j in range(6):
            a = j * 1.05 + k
            e.esferas(np.array([[x + np.cos(a) * 62, y + np.sin(a) * 62, 85]]), 10, C_LPS, brillo=0.4)
    img2 = e.render()
    ext2 = poner(ax, img2, 50, 25, 28)
    P2 = Lienzo(ext2, W2, H2)
    rotulo(ax, "linfocitos B con BCR distintos", P2(330, 60), P2(330, 300), color=AZ_OSC)
    rotulo(ax, "LPS", P2(640, 400), P2(540, 520), color=ROJO_OSC)
    W3, H3 = 760, 760
    m3 = Mundo(W3, H3, 0.95, (W3 * 0.5, H3 * 0.78), incl=14)
    m3.membrana(-380, 380, -60, 60)
    tops = []
    for k, x in enumerate([-280, -140, 0, 140, 280]):
        Rr = rot_y(20 + 50 * k)
        m3.molecula(bcr, cbcr, COLB, (x, 0, 0), R=Rr)
        pp = bcr @ Rr.T + [x, 0, 0]
        tops.append(pp[np.argmax(pp[:, 1])])
    yp = max(t[1] for t in tops) + 8
    m3.esferas(np.array([[x, yp + 6 * np.sin(x / 25), 0] for x in np.arange(-360, 360, 5)]), 5.5, hex2rgb("#b5452f"))
    for t in tops:
        m3.esferas(np.array([[t[0], yp, 0]]), 11, hex2rgb("#e8553f"))
    img3 = m3.render()
    ext3 = poner(ax, img3, 83.5, 25, 31)
    P3 = Lienzo(ext3, W3, H3)

    def A3(pw):
        q = m3.a_px(np.asarray(pw, float))[0]
        return P3(q[0], q[1])
    rotulo(ax, "polisacárido de la cápsula:\nel mismo epítopo muchas veces", A3((0, yp + 110, 0)), A3((-70, yp + 8, 0)), color=ROJO_OSC)
    rotulo(ax, "muchos BCR a la vez", A3((260, -120, 0)), A3((260, 40, 0)), color=AZ_OSC)
    for x, t, c in ((16.5, "TI-1 · BCR + TLR (ej.: LPS)", MORADO), (50, "TI-1 a dosis ALTA", NARANJA),
                    (83.5, "TI-2 · muchos BCR a la vez", AZUL)):
        titulo_panel(ax, x, 48.5, t, c)
    remate(ax, 16.5, 7, "se activa solo el clon específico", MORADO, fs=6.2)
    remate(ax, 50, 7, "activación POLICLONAL (mitógeno)", NARANJA, fs=6.2)
    remate(ax, 83.5, 7, "entrecruzamiento masivo → IgM sin T", AZUL, fs=6.2)
    nombre(ax, "Las dos dan una respuesta rápida, casi solo IgM, con poca maduración y poca memoria.", (50, 2.5),
           color=GRIS_OSC, fs=6.0, bold=False, it=True)
    guardar_fig(fig, "04_ti1_ti2.png")


# ================================================================== sinapsis B-T (moléculas reales)
def _cd40():
    d = pdb("3QD6")
    m_ = np.isin(d["cadena"], list("ABCRS"))
    X, c, r = d["xyz"][m_], d["cadena"][m_], d["residuo"][m_]
    cent = np.array([X[c == k].mean(0) for k in "ABC"])
    o = cent.mean(0)
    _, _, vt = np.linalg.svd(cent - o)
    y = vt[2]
    x = np.cross(y, [0, 0, 1.0]); x /= np.linalg.norm(x)
    z = np.cross(x, y)
    Pq = (X - o) @ np.array([x, y, z]).T
    cola = (c == "R") & (r > r[c == "R"].max() - 12)
    if Pq[cola, 1].mean() > 0:
        Pq = Pq @ rot_z(180).T
    return Pq, c


def sinapsis(W=900, H=820, escala=1.9):
    """Dos membranas (B abajo, T arriba) con MHC-II·péptido·TCR (1FYT) y CD40·CD40L (3QD6)."""
    m = Mundo(W, H, escala, (W * 0.5, H * 0.80), incl=10)
    tm, ctm, _ = preparar("1FYT", ["A", "B", "C", "D", "E"], abajo=lambda d, mm: np.isin(d["cadena"][mm], ["A", "B"]))
    tm[:, 1] -= tm[:, 1].min() - 30
    ytop = tm[:, 1].max() + 28
    yT = ytop + 22
    m.membrana(-230, 230, -55, 55, y=0, semilla=1)
    m.membrana(-230, 230, -55, 55, y=yT, semilla=2, cabeza=hex2rgb("#cfe5c4"), cola=hex2rgb("#eef6ea"))
    colt = {"A": COL["mhc"], "B": COL["mhc"] * 0.9, "C": hex2rgb("#c0392b"), "D": COL["tcr"], "E": COL["tcr"] * 0.85}
    m.molecula(tm, ctm, colt, (-100, 0, 0), R=rot_y(30))
    for dx in (-112, -88):
        m.cadena_bolas((dx, 30, 0), (dx, 10, 0), 3.0, COL["mhc"])
        m.cadena_bolas((dx, ytop - 2, 0), (dx, yT - 12, 0), 3.0, COL["tcr"])
    q, cq = _cd40()
    q[:, 1] -= q[:, 1].min() - 26
    colq = {"A": COL["cd40l"], "B": COL["cd40l"] * 0.9, "C": COL["cd40l"] * 1.08, "R": COL["cd40"], "S": COL["cd40"] * 0.9}
    m.molecula(q, cq, colq, (110, 0, 0), R=rot_y(15))
    m.cadena_bolas((110, q[:, 1].max() - 6, 0), (110, yT - 12, 0), 3.4, COL["cd40l"])
    img = m.render()
    pos = dict(mhc=(-100, 45, 20), pep=(-100, 75, 25), tcr=(-100, ytop - 25, 20), cd40=(130, 40, 20),
               cd40l=(110, q[:, 1].max() - 15, 20), memB=(0, 0, 60), memT=(0, yT, 60))
    return img, m, pos


# ================================================================== 05 vacuna conjugada
def vacuna_conjugada():
    W, H = 1250, 900
    e = Escena(W, H)
    e.celula((420, 520, 0), 250, COL["B"], corte="arriba-derecha", nucleo=(70, -70, 115, hex2rgb("#5b80c4")),
             citoplasma=hex2rgb("#e3edfb"), semilla=3)
    microvellosidades(e, (420, 520, 0), 250, COL["B"], semilla=3, corte="arriba-derecha")
    # endosoma con trozos de la proteína dentro del corte
    e.celula((560, 400, 20), 55, hex2rgb("#f6efe0"), semilla=9, bultos=0.03)
    for k in range(5):
        e.esferas(np.array([[540 + 12 * k, 390 + 8 * np.sin(k), 80]]), 9, hex2rgb("#7cc47f"), brillo=0.3)
    # conjugados (polisacárido rojo + proteína verde) en la superficie y en el medio
    rng = np.random.default_rng(4)
    for ang in (200, 228, 256):
        a = np.radians(ang)
        u = np.array([np.cos(a), np.sin(a)])
        base = np.array([420, 520]) + u * 262
        pts = np.array([[*(base + u * 9 * k), 150] for k in range(7)])
        e.esferas(pts, 8, hex2rgb("#b5452f"), brillo=0.3)
        e.celula((*(base + u * 82), 150), 20, hex2rgb("#7cc47f"), semilla=ang, bultos=0.06)
    linfocito(e, (1010, 560, -20), 190, COL["T"], semilla=12)
    img = e.render()
    simg, m, pos = sinapsis()

    fig, ax = lienzo(100, 50)
    ext = poner(ax, img, 30, 25, 60)
    P = Lienzo(ext, W, H)
    ext2 = poner(ax, simg, 81, 24, 37)
    S = Lienzo(ext2, simg.shape[1], simg.shape[0])

    def A(pw):
        q = m.a_px(np.asarray(pw, float))[0]
        return S(q[0], q[1])
    from matplotlib.patches import Rectangle
    ax.add_patch(Rectangle((ext2[0], ext2[2] + 1), ext2[1] - ext2[0], ext2[3] - ext2[2] - 2, fc="none",
                           ec="#9aa3b2", lw=0.8, ls="--", zorder=1))
    ax.plot([P(745, 470)[0], ext2[0]], [P(745, 470)[1], ext2[3] - 1], color="#9aa3b2", lw=0.8, ls="--", zorder=1)
    ax.plot([P(745, 600)[0], ext2[0]], [P(745, 600)[1], ext2[2] + 1], color="#9aa3b2", lw=0.8, ls="--", zorder=1)
    nombre(ax, "ZOOM: lo que pasa en el contacto", (81, 47.5), color=GRIS_OSC, fs=6.4)
    rotulo(ax, "vacuna conjugada:\npolisacárido (rojo) + proteína (verde)", P(330, 60), P(210, 245), color=ROJO_OSC)
    rotulo(ax, "linfocito B\n(su BCR ve el POLISACÁRIDO)", P(640, 860), P(560, 720), color=AZ_OSC)
    rotulo(ax, "endosoma: trocea\nla PROTEÍNA", P(760, 210), P(590, 370), color="#3d7a3f")
    rotulo(ax, "T helper", P(1080, 300), P(1040, 390), color=VERDE_OSC)
    rotulo(ax, "membrana del T", A((-170, pos["memT"][1] + 40, 0)), A((-170, pos["memT"][1], 50)), color=VERDE_OSC, fs=5.8)
    rotulo(ax, "membrana del B", A((-170, -45, 0)), A((-170, 0, 50)), color="#7a5a1c", fs=5.8)
    rotulo(ax, "MHC-II", A((-215, 60, 0)), A(pos["mhc"]), color="#9a7d12", fs=5.9)
    rotulo(ax, "péptido de\nla proteína", A((-10, 95, 0)), A(pos["pep"]), color=ROJO_OSC, fs=5.9)
    rotulo(ax, "TCR", A((-215, 140, 0)), A(pos["tcr"]), color=VERDE_OSC, fs=5.9)
    rotulo(ax, "CD40L", A((215, 140, 0)), A(pos["cd40l"]), color="#a33a3a", fs=5.9)
    rotulo(ax, "CD40", A((215, 30, 0)), A(pos["cd40"]), color="#3f5f91", fs=5.9)
    nota(ax, 1, 5.5, 1, "el B se traga el conjugado entero\ny presenta un trozo de la PROTEÍNA", fs=5.8)
    nota(ax, 64, 6, 2, "el T le da CD40L + citocinas: respuesta\nT-dependiente frente al polisacárido", fs=5.8)
    guardar_fig(fig, "05_vacuna_conjugada.png")


# ================================================================== 06 encuentro T-B
def encuentro_tb():
    W, H = 1900, 1000
    e = Escena(W, H)
    rng = np.random.default_rng(6)
    for k, (x, y) in enumerate([(220, 260), (380, 420), (200, 560), (420, 650), (300, 200)]):
        linfocito(e, (x, y, rng.uniform(-30, 0)), 58, COL["B"], semilla=k)
    for k, (x, y) in enumerate([(1660, 260), (1520, 420), (1700, 560), (1480, 650), (1600, 200)]):
        linfocito(e, (x, y, rng.uniform(-30, 0)), 54, COL["T"], semilla=20 + k)
    linfocito(e, (620, 430, 0), 60, COL["B"], semilla=40)
    e.esferas(np.array([[585, 380, 70]]), 12, COL["ag"], brillo=0.35)
    linfocito(e, (1280, 430, 0), 56, COL["T"], semilla=41)
    linfocito(e, (905, 440, 0), 62, COL["B"], semilla=42)
    linfocito(e, (1010, 440, 10), 58, COL["T"], semilla=43)
    for k in range(3):
        plasmatica(e, (420 + 120 * k, 880 - 25 * (k % 2), 0), 46, semilla=60 + k)
    fdc(e, (1450, 860, -40), R=28, n=8, largo=120, semilla=7)
    for k, (x, y) in enumerate([(1370, 820), (1530, 830), (1400, 920), (1510, 920)]):
        linfocito(e, (x, y, 10), 30, COL["B"], semilla=70 + k)
    img = e.render()

    from matplotlib.patches import Ellipse
    fig, ax = lienzo(100, 58)
    ax.add_patch(Ellipse((22, 40), 44, 34, fc="#e6eefb", ec="#7d9bd0", lw=1, ls="--", zorder=0.3))
    ax.add_patch(Ellipse((78, 40), 44, 34, fc="#e9f5ea", ec="#6fb07c", lw=1, ls="--", zorder=0.3))
    ext = poner(ax, img, 50, 32.3, 100)
    P = Lienzo(ext, W, H)
    ax.plot([50, 50], [25, 56], color="#9aa3b2", lw=0.9, ls=":", zorder=1)
    nombre(ax, "FOLÍCULO (zona B)\nquimiocina CXCL13", P(330, 80), color="#3d6fb6", fs=6.6)
    nombre(ax, "ZONA T\nquimiocinas CCL19 / CCL21", P(1580, 80), color="#3f9156", fs=6.6)
    nombre(ax, "frontera T-B", P(955, 120), color=GRIS_OSC, it=True)
    flecha3d(ax, P(690, 430), P(820, 440), AZUL)
    flecha3d(ax, P(1210, 430), P(1090, 440), VERDE)
    rotulo(ax, "B activado\nCCR7 ↑  CXCR5 ↓", P(620, 600), P(620, 495), color=AZ_OSC)
    rotulo(ax, "T activado (TFH)\nCXCR5 ↑  CCR7 ↓", P(1280, 600), P(1280, 490), color=VERDE_OSC)
    rotulo(ax, "cooperación: péptido·MHC-II → TCR\nCD40L → CD40 + citocinas", P(955, 260), P(958, 400), color=ROJO_OSC)
    flecha3d(ax, P(880, 520), P(640, 800), NARANJA, curva=-0.15)
    flecha3d(ax, P(1030, 520), P(1330, 800), AZUL, curva=0.15)
    rotulo(ax, "FOCO EXTRAFOLICULAR: plasmablastos\n→ anticuerpo temprano (sobre todo IgM)", P(540, 1060), P(540, 920), color="#a0561a")
    rotulo(ax, "vuelven al folículo: CENTRO GERMINAL\n(4-7 días): isotipo + afinidad + memoria", P(1460, 1060), P(1450, 960), color=AZ_OSC)
    guardar_fig(fig, "06_encuentro_tb.png")


# ================================================================== 07 centro germinal
def centro_germinal():
    W, H = 1800, 1000
    e = Escena(W, H)
    rng = np.random.default_rng(2)
    cb = [(150, 300), (330, 230), (250, 470), (440, 420), (140, 650), (330, 690), (520, 610), (470, 820), (200, 860)]
    for k, (x, y) in enumerate(cb):
        z = rng.uniform(-30, 30)
        if k in (1, 5):
            linfocito(e, (x - 42, y, z), 62, COL["B"], semilla=k, vellos=False)
            linfocito(e, (x + 42, y + 8, z), 62, COL["B"] * 0.96, semilla=k + 20, vellos=False)
        else:
            linfocito(e, (x, y, z), 74, COL["B"] * rng.uniform(0.93, 1.03), semilla=k, vellos=False)
    fdc(e, (1080, 500, -80), R=58, n=12, largo=330, semilla=6)
    for k, (x, y) in enumerate([(900, 260), (1230, 250), (1290, 560), (880, 720), (1120, 820)]):
        linfocito(e, (x, y, 40), 56, COL["B"] * 1.03, semilla=40 + k)
    linfocito(e, (1340, 380, 60), 54, COL["T"], semilla=60)
    linfocito(e, (1395, 640, 60), 52, COL["T"], semilla=61)
    apoptotica(e, (760, 520, 30), 60, semilla=8)
    plasmatica(e, (1630, 300, 0), 95, semilla=3)
    linfocito(e, (1650, 700, 0), 62, COL["memoria"], semilla=70)
    img = e.render()

    from matplotlib.patches import Ellipse
    fig, ax = lienzo(100, 62)
    ax.add_patch(Ellipse((18, 30), 38, 56, fc="#c9d3e6", ec="none", alpha=0.75, zorder=0.5))
    ax.add_patch(Ellipse((61, 30), 46, 58, fc="#eef2f8", ec="#c9d3e6", lw=1, zorder=0.4))
    ext = poner(ax, img, 50, 30, 100)
    P = Lienzo(ext, W, H)
    titulo_panel(ax, 18, 60.5, "ZONA OSCURA · proliferar y mutar", AZUL)
    titulo_panel(ax, 61, 60.5, "ZONA CLARA · competir y ser seleccionado", "#5d7fb3")
    for (x, y) in [(150, 300), (250, 470), (440, 420), (140, 650), (520, 610)]:
        chispa(ax, *P(x + 30, y - 30), r=1.0)
    rotulo(ax, "centroblasto\ndividiéndose", P(330, 110), P(330, 190), color=AZ_OSC)
    rotulo(ax, "AID: mutaciones\nen los genes V", P(610, 120), P(480, 390), color="#a8650f")
    rotulo(ax, "centrocito", P(760, 160), P(870, 230), color=AZ_OSC)
    rotulo(ax, "FDC con antígeno\n(inmunocomplejos)", P(1130, 130), P(1095, 300), color="#b0642a")
    rotulo(ax, "TFH: CD40L + IL-21", P(1460, 470), P(1395, 600), color=VERDE_OSC)
    rotulo(ax, "apoptosis: cogió poco\nantígeno, sin ayuda", P(700, 700), P(760, 570), color="#5d5a75")
    rotulo(ax, "plasmática\nde larga vida", P(1630, 470), P(1630, 390), color=MOR_OSC)
    rotulo(ax, "B memoria", P(1650, 840), P(1650, 765), color="#9a7a1f")
    flecha3d(ax, P(560, 250), P(820, 210), AZUL, curva=-0.25)
    flecha3d(ax, P(820, 900), P(580, 930), "#5d7fb3", curva=-0.25)
    nombre(ax, "sube CXCR5", P(690, 150), color=AZUL, it=True, bold=False, fs=5.8)
    nombre(ax, "vuelven a la zona oscura (otra ronda)", P(700, 985), color="#5d7fb3", it=True, bold=False, fs=5.8)
    flecha3d(ax, P(1420, 330), P(1520, 300), MORADO)
    flecha3d(ax, P(1450, 680), P(1570, 700), "#b8902a")
    guardar_fig(fig, "07_centro_germinal.png")


# ================================================================== 08 maduración de la afinidad
def maduracion_afinidad():
    import matplotlib.pyplot as plt  # noqa
    W1, H1 = 1100, 520
    e = Escena(W1, H1)
    segs = [(60, 520, hex2rgb("#6f9be0")), (520, 640, hex2rgb("#b99be0")), (640, 760, hex2rgb("#f0b27a")),
            (820, 1060, hex2rgb("#b9c1cf"))]
    adn(e, 40, 1070, 300, radio=55, segmentos=segs, paso_hel=300)
    e.celula((330, 200, 70), 70, hex2rgb("#e88aa6"), semilla=3, bultos=0.08)  # AID sobre el gen V
    for x in (150, 260, 400, 470, 590):
        th = 2 * np.pi * x / 300
        e.esferas(np.array([[x, 300 + 55 * np.cos(th), 55 * np.sin(th) + 12]]), 15, hex2rgb("#f4d03f"), brillo=0.6)
    img1 = e.render()
    W2, H2 = 900, 620
    e2 = Escena(W2, H2)
    tubo = np.array([[x, 330 + 15 * np.sin(x / 90), -30] for x in np.arange(0, 900, 3)])
    e2.esferas(tubo, 26, COL["fdc"], brillo=0.1)
    for x in np.arange(30, 900, 60):
        e2.esferas(np.array([[x, 330 + 15 * np.sin(x / 90) - 24, 10]]), 10, COL["ag"], brillo=0.35)
    linfocito(e2, (300, 180, 0), 85, COL["B"], semilla=1)
    for k in range(9):
        a = -2.5 + 0.35 * k
        e2.esferas(np.array([[300 + np.cos(a) * 70, 180 + np.sin(a) * 60 + 40, 80]]), 10, COL["ag"], brillo=0.35)
    linfocito(e2, (470, 110, -20), 66, COL["T"], semilla=2)
    linfocito(e2, (600, 480, 0), 85, COL["B"] * 0.95, semilla=3)
    e2.esferas(np.array([[560, 420, 85]]), 10, COL["ag"], brillo=0.35)
    apoptotica(e2, (800, 520, 0), 55, semilla=4)
    img2 = e2.render()

    fig, ax = lienzo(100, 62)
    ext1 = poner(ax, img1, 27, 47, 52)
    P1 = Lienzo(ext1, W1, H1)
    ext2 = poner(ax, img2, 77, 45, 44)
    P2 = Lienzo(ext2, W2, H2)
    titulo_panel(ax, 27, 60.5, "HIPERMUTACIÓN SOMÁTICA: crea variantes", AZUL)
    titulo_panel(ax, 77, 60.5, "ZONA CLARA: la afinidad se convierte en supervivencia", AZUL)
    for x0, x1, t in ((60, 520, "V"), (520, 640, "D"), (640, 760, "J"), (820, 1060, "C (no cambia)")):
        nombre(ax, t, P1((x0 + x1) / 2, 410), color=TINTA, fs=6.6)
    rotulo(ax, "AID", P1(180, 110), P1(300, 180), color="#b0406a")
    rotulo(ax, "mutaciones puntuales (C → U → error al reparar),\nsobre todo en las zonas que tocan el antígeno", P1(560, 500),
           P1(470, 330), color="#a8650f", fs=5.9)
    rotulo(ax, "BCR que encaja bien:\ncoge MUCHO antígeno", P2(110, 80), P2(240, 150), color=AZ_OSC, fs=5.9)
    rotulo(ax, "TFH: le ayuda → sobrevive\ny prolifera", P2(700, 60), P2(520, 100), color=VERDE_OSC, fs=5.9)
    rotulo(ax, "prolongación de la FDC\ncon antígeno", P2(120, 430), P2(150, 345), color="#b0642a", fs=5.9)
    rotulo(ax, "BCR peor: coge poco", P2(420, 590), P2(560, 520), color=AZ_OSC, fs=5.9)
    rotulo(ax, "sin ayuda → apoptosis", P2(800, 400), P2(800, 480), color="#5d5a75", fs=5.9)
    # gráfica por rondas
    axg = fig.add_axes([0.08, 0.06, 0.55, 0.3])
    x = np.linspace(0, 10, 400)
    for mu, c, t in ((2.4, "#a9bde0", "1.ª ronda"), (5, "#5d86c8", "3.ª ronda"), (7.6, "#2a5bb5", "6.ª ronda")):
        y = np.exp(-(x - mu) ** 2 / 1.3)
        axg.fill_between(x, y, color=c, alpha=0.35)
        axg.plot(x, y, color=c, lw=2)
        axg.text(mu, 1.06, t, ha="center", fontsize=6.5, color=c, fontweight="bold")
    axg.set_xlabel("afinidad del BCR  →", fontsize=6.5)
    axg.set_ylabel("nº de clones", fontsize=6.5)
    axg.set_xticks([]); axg.set_yticks([]); axg.set_ylim(0, 1.2)
    for sp in ("top", "right"):
        axg.spines[sp].set_visible(False)
    nota(ax, 67, 22, None, "Cada ronda (mutar en la zona oscura → competir\nen la clara) desplaza la población hacia MÁS\n"
         "afinidad: MADURACIÓN DE LA AFINIDAD.\n\nAID solo crea variantes; la afinidad la da la\nselección.", fs=6)
    guardar_fig(fig, "08_maduracion_afinidad.png")


# ================================================================== 09 cambio de isotipo
C_VDJ = hex2rgb("#6f9be0")
C_S = hex2rgb("#8c95a6")
C_MU, C_DE = hex2rgb("#b99be0"), hex2rgb("#ddd0f2")
C_GA, C_EP, C_AL = hex2rgb("#7cc47f"), hex2rgb("#e9826b"), hex2rgb("#f0c75e")


def cambio_isotipo():
    W, H = 1900, 1260
    e = Escena(W, H)
    loc = [(40, 260, C_VDJ, "VDJ"), (300, 380, C_S, "Sμ"), (380, 520, C_MU, "Cμ"), (540, 660, C_DE, "Cδ"),
           (700, 780, C_S, "Sγ"), (780, 920, C_GA, "Cγ"), (960, 1040, C_S, "Sε"), (1040, 1180, C_EP, "Cε"),
           (1220, 1300, C_S, "Sα"), (1300, 1440, C_AL, "Cα")]
    segs = [(a, b, c) for a, b, c, _ in loc]
    y1, y2, y3, y4 = 150, 470, 800, 1120
    adn(e, 20, 1460, y1, radio=42, segmentos=segs, paso_hel=240, grosor=0.85)
    adn(e, 20, 1460, y2, radio=42, segmentos=segs, paso_hel=240, grosor=0.85)
    for x in (340, 1000):  # AID atacando las regiones S
        e.celula((x, y2 + 88, 60), 40, hex2rgb("#e88aa6"), semilla=x, bultos=0.08)
    # paso 3: Sμ unido a Sε; el ADN de en medio sale como un círculo
    segs3 = [(40, 260, C_VDJ), (300, 360, C_S), (360, 420, C_S), (420, 560, C_EP), (600, 680, C_S), (680, 820, C_AL)]
    adn(e, 20, 840, y3, radio=42, segmentos=segs3, paso_hel=240, grosor=0.85)
    anillo_adn(e, (1250, y3, 0), 170, [(0.2, C_MU), (0.2, C_DE), (0.12, C_S), (0.2, C_GA), (0.12, C_S), (0.16, C_S)],
               radio=24, n_vueltas=7)
    adn(e, 20, 840, y4, radio=42, segmentos=segs3, paso_hel=240, grosor=0.85)
    igm(e, (1270, y4 - 10, 0), 0.62)
    poner_igg(e, (1660, y4 - 10, 0), 0.95, fab=COL["bcr_h"], colfc=C_EP)
    img = e.render()

    fig, ax = lienzo(100, 72)
    ext = poner(ax, img, 50, 37, 100)
    P = Lienzo(ext, W, H)
    for x0, x1, c, t in loc:
        nombre(ax, t, P((x0 + x1) / 2, y1 + 72), color=TINTA, fs=6.2)
    for x0, x1, t in ((40, 260, "VDJ"), (300, 420, "Sμ/Sε"), (420, 560, "Cε"), (600, 680, "Sα"), (680, 820, "Cα")):
        nombre(ax, t, P((x0 + x1) / 2, y4 + 72), color=TINTA, fs=6.2)
    for k, (yy, t) in enumerate(((y1, "Locus de la cadena pesada de un B que hace IgM. Delante de cada gen C hay una región S (gris)."),
                                 (y2, "La señal del TFH (CD40L) y la citocina abren la región S elegida; la AID la ataca → roturas en Sμ y en Sε."),
                                 (y3, "Sμ y Sε se unen (NHEJ): el ADN de en medio sale como un círculo y se pierde → IRREVERSIBLE."),
                                 (y4, "Resultado: el MISMO VDJ (misma especificidad) pegado a Cε → IgE (nueva función)."))):
        nota(ax, 1, P(0, yy - 95)[1] + 0.8, k + 1, t, fs=6.0)
    rotulo(ax, "AID", P(470, y2 + 150), P(370, y2 + 100), color="#b0406a")
    for x in (340, 1000):
        ax.plot(*zip(P(x - 20, y2 - 50), P(x + 20, y2 + 50)), color=ROJO, lw=2.4, zorder=30)
    rotulo(ax, "ADN que se pierde\n(Cμ, Cδ, Cγ…)", P(1620, y3 - 120), P(1400, y3 - 60), color=MOR_OSC)
    rotulo(ax, "antes: IgM", P(1270, y4 + 150), P(1270, y4 + 80), color=MOR_OSC)
    rotulo(ax, "después: IgE\n(misma punta, otro tronco)", P(1660, y4 + 150), P(1660, y4 + 60), color="#b5452f")
    nota(ax, 80, 27, None, "Sin CD40L (o sin CD40) no hay\ncambio: SÍNDROME DE HIPER-IgM\n(mucha IgM, casi nada de\nIgG, IgA, IgE)",
         fs=6, fondo="#fdeeee", borde="#d77")
    guardar_fig(fig, "09_cambio_isotipo.png")


# ================================================================== 10 plasmática y secreción
def plasmatica_y_secrecion():
    W, H = 1900, 560
    e = Escena(W, H)
    linfocito(e, (180, 290, 0), 95, COL["B"], semilla=1)
    plasmatica(e, (1500, 280, 0), 175, semilla=2)
    rng = np.random.default_rng(3)
    for k, (x, y) in enumerate([(1760, 120), (1800, 300), (1750, 460), (1840, 200)]):
        poner_igg(e, (x, y, 60), 0.5, ang=rng.uniform(-60, 60))
    img = e.render()
    W2, H2 = 1300, 640
    m = Mundo(W2, H2, 1.5, (W2 * 0.27, H2 * 0.74), incl=12)
    m.membrana(-200, 200, -55, 55)
    bcr, cbcr, _ = _bcr()
    bcr[:, 1] -= bcr[:, 1].min() + 30
    m.molecula(bcr, cbcr, COLB, (0, 0, 0), R=rot_y(40))
    p, fc, lig = igg(False)
    from escenas import igg_colores
    m.molecula(p @ rot_z(15).T, None, None, (520, 140, 0), rgb=igg_colores(fc, lig))
    img2 = m.render()

    fig, ax = lienzo(100, 66)
    ext = poner(ax, img, 50, 52, 100)
    P = Lienzo(ext, W, H)
    xs = [480, 760, 1040]
    labs = [("IRF4 ↑", "(al bajar BCL-6 y PAX5)"), ("BLIMP-1 ↑", "reprime BCL-6 y PAX5:\napaga proliferar, mutar\ny cambiar de isotipo"),
            ("XBP1 ↑", "agranda el retículo\ny el Golgi")]
    flecha3d(ax, P(300, 290), P(1300, 290), MORADO, lw=2.6)
    for x, (t, sub) in zip(xs, labs):
        nombre(ax, t, P(x, 250), color=MOR_OSC, fs=7.2)
        nombre(ax, sub, P(x, 360), color=GRIS_OSC, fs=5.8, bold=False)
    rotulo(ax, "B del centro germinal\n(BCL-6 y PAX5: proliferar,\nmutar, seguir siendo B)", P(180, 500), P(180, 380), color=AZ_OSC, fs=5.9)
    rotulo(ax, "célula plasmática: núcleo a un lado\ny mucho retículo (fábrica de anticuerpos)", P(1450, 40), P(1540, 170), color=MOR_OSC, fs=5.9)
    rotulo(ax, "anticuerpo\nsecretado", P(1700, 530), P(1750, 460), color=AZ_OSC, fs=5.9)
    nombre(ax, "CXCR4 ↑ → se va a la médula ósea y vive años", P(1250, 540), color=MOR_OSC, fs=6, bold=False, it=True)
    ext2 = poner(ax, img2, 36, 16, 66)
    S = Lienzo(ext2, W2, H2)

    def A(pw):
        q = m.a_px(np.asarray(pw, float))[0]
        return S(q[0], q[1])
    titulo_panel(ax, 50, 36, "MISMA Ig: receptor de membrana o anticuerpo secretado (se decide en el ARN)", AZUL)
    rotulo(ax, "BCR anclado\n(B en reposo)", A((-170, 160, 0)), A((-40, 140, 0)), color=AZ_OSC, fs=6)
    rotulo(ax, "cola hidrofóbica (exones M1/M2)\natraviesa la membrana", A((260, -60, 0)), A((15, -10, 30)), color="#a8650f", fs=5.8)
    rotulo(ax, "anticuerpo SECRETADO\n(plasmática): cola hidrófila", A((560, 330, 0)), A((520, 220, 0)), color=AZ_OSC, fs=6)
    nota(ax, 72, 30, None, "poli(A) DISTAL + M1/M2 → BCR\npoli(A) PROXIMAL (antes de M1/M2)\n→ anticuerpo secretado\n\nNO es cambio de isotipo: no\ncambian ni el VDJ ni la clase.",
         fs=6)
    guardar_fig(fig, "10_plasmatica_secrecion.png")


# ================================================================== 11 memoria
def memoria():
    import matplotlib.pyplot as plt  # noqa
    e = Escena(420, 420)
    linfocito(e, (210, 210, 0), 120, COL["memoria"], semilla=4)
    img_m = e.render()
    e = Escena(460, 420)
    plasmatica(e, (230, 210, 0), 130, semilla=5)
    img_p = e.render()
    fig, ax = lienzo(100, 50)
    axg = fig.add_axes([0.08, 0.13, 0.6, 0.78])
    t = np.linspace(0, 60, 600)

    def curva(t0, alto, sube, baja):
        y = np.where(t > t0, alto * (1 - np.exp(-(t - t0) / sube)) * np.exp(-np.clip(t - t0 - 3 * sube, 0, None) / baja), 0)
        return y
    igm1 = curva(5, 1.0, 1.5, 4)
    igg1 = curva(7, 0.8, 2.5, 8)
    igm2 = curva(33, 1.2, 1.0, 3)
    igg2 = curva(32.5, 7.0, 1.0, 14)
    axg.fill_between(t, igg1 + igg2, color="#c8d8f2", alpha=0.6)
    axg.plot(t, igm1 + igm2, color="#8e5bb5", lw=2.2, label="IgM")
    axg.plot(t, igg1 + igg2, color="#2f6bc4", lw=2.6, label="IgG (cambiada de clase)")
    for x0, s, ha in ((3, "1.ª dosis", "left"), (30, "2.ª exposición\n(mismo antígeno)", "right")):
        axg.annotate("", (x0, 0.05), (x0, 1.8), arrowprops=dict(arrowstyle="-|>", color=ROJO, lw=1.6))
        axg.text(x0 + (0.5 if ha == "left" else -0.5), 1.9, s, color=ROJO, fontsize=6.5, ha=ha)
    axg.text(9, 2.3, "RESPUESTA\nPRIMARIA", fontsize=7, color=GRIS_OSC, fontweight="bold", ha="center")
    axg.text(44, 7.2, "RESPUESTA SECUNDARIA", fontsize=7, color="#2f6bc4", fontweight="bold", ha="center")
    axg.set_xlabel("tiempo (días)  →", fontsize=7)
    axg.set_ylabel("anticuerpo en sangre", fontsize=7)
    axg.set_xticks([]); axg.set_yticks([])
    for sp in ("top", "right"):
        axg.spines[sp].set_visible(False)
    axg.legend(frameon=False, fontsize=6.5, loc="upper left")
    poner(ax, img_m, 80, 38, 13)
    poner(ax, img_p, 93, 38, 13)
    nombre(ax, "B memoria", (80, 30.5), color="#9a7a1f", fs=6.3)
    nombre(ax, "plasmática de\nlarga vida", (93, 30), color=MOR_OSC, fs=6.3)
    nota(ax, 70, 26, 1, "MENOS LATENCIA: los B memoria ya\nexisten y se reactivan enseguida", fs=5.9)
    nota(ax, 70, 19.5, 2, "MÁS CANTIDAD: parten de un clon\nya expandido", fs=5.9)
    nota(ax, 70, 13, 3, "MÁS AFINIDAD: ya pasaron el\ncentro germinal", fs=5.9)
    nota(ax, 70, 6.5, 4, "MÁS IgG (y otros isotipos); también\nhay memoria IgM", fs=5.9)
    guardar_fig(fig, "11_memoria.png")


# ================================================================== 12 funciones efectoras
def funciones_efectoras():
    from matplotlib.patches import FancyBboxPatch
    fig, ax = lienzo(100, 70)
    paneles = []
    # 1 neutralización: virus cubierto de IgG que no puede unirse al epitelio
    e = Escena(640, 620)
    e.celula((320, 1180, -200), 760, COL["epitelio"], semilla=1, bultos=0.02)
    for x in (120, 260, 400, 540):
        ys = 1180 - np.sqrt(760 ** 2 - (x - 320) ** 2)
        pts = np.array([[x, ys + 10 - 13 * k, 0] for k in range(5)])
        e.esferas(pts, 9, hex2rgb("#a9b3c2"))
    vp = virus(e, (300, 190, 0), 70, semilla=2, espiculas=50)
    for k, q in enumerate(vp[::3][:9]):
        d = (q - np.array([300, 190, 0])); d /= np.linalg.norm(d)
        ang = np.degrees(np.arctan2(d[0], d[1]))
        poner_igg(e, tuple(q + d * 52), 0.42, ang=ang + 180)
    img = e.render(); paneles.append((img, "1 · NEUTRALIZACIÓN", "bloquear: basta el Fab", AZUL))
    # 2 opsonización: macrófago tragando una bacteria cubierta de IgG
    e = Escena(640, 620)
    macrofago(e, (380, 400, -40), 170, semilla=3, pliegues=8)
    ang = np.radians(np.linspace(-40, 150, 140))
    pseudo = np.stack([200 + np.cos(ang) * 150, 190 - np.sin(ang) * 115, np.full(len(ang), 20.0)], 1)
    e.esferas(pseudo, np.linspace(40, 14, len(ang)), COL["macro"], obj=e.nuevo_obj(), brillo=0.1)
    bacteria(e, (200, 190, 80), 85, 45, semilla=4)
    for k in range(8):
        a = np.radians(200 + k * 30)
        poner_igg(e, (200 + np.cos(a) * 118, 190 - np.sin(a) * 75, 120), 0.38, ang=90 - np.degrees(a) + 180)
    img = e.render(); paneles.append((img, "2 · OPSONIZACIÓN", "marcar para el fagocito (FcγR)", NARANJA))
    # 3 ADCC
    e = Escena(640, 620)
    e.celula((190, 330, 0), 165, COL["infectada"], semilla=5)
    for k in range(7):
        a = np.radians(-60 + k * 20)
        q = np.array([190 + np.cos(a) * 205, 330 - np.sin(a) * 205, 40])
        poner_igg(e, tuple(q), 0.4, ang=-np.degrees(a) - 90)
    con_granulos(e, (500, 330, 0), 125, COL["nk"], hex2rgb("#c0392b"), n=30, semilla=6, corte="arriba-derecha",
                 nucleo=(40, -30, 45, hex2rgb("#2a7f78")))
    img = e.render(); paneles.append((img, "3 · ADCC", "la NK mata a la célula marcada", hex2rgb("#2d8c86")))
    # 4 complemento: IgG en la membrana del microbio, C1q y el poro (MAC real 6H03)
    m = Mundo(640, 620, 1.05, (320, 430), incl=14)
    m.membrana(-300, 300, -60, 60, cabeza=hex2rgb("#e9a07f"), cola=hex2rgb("#f6dccd"))
    p, fc, lig = igg(True)
    from escenas import igg_colores
    for x in (-190, -90):
        m.molecula(p @ rot_z(180).T, None, None, (x, 95, 0), radio=3.6, rgb=igg_colores(fc, lig))
    c1q = np.array([-140, 200, 0])
    for k in range(6):
        a = np.radians(-150 + k * 60)
        tip = c1q + [np.cos(a) * 60, -40 + 25 * np.sin(a), np.sin(a) * 40]
        m.cadena_bolas(c1q + [0, 50, 0], tip, 4, hex2rgb("#5fa86f"))
        m.esferas(np.array([tip]), 13, hex2rgb("#8fd19e"))
    mac, cmac, _ = preparar("6H03", list("ABCDEFGHIJKLMNOPQRSTUVWX"), solo_ca=True,
                            abajo=lambda d, mm: np.isin(d["cadena"][mm], list("GHIJKL")))
    mac = mac @ rot_x(90).T
    mac[:, 1] -= mac[:, 1].mean() - 20
    m.molecula(mac, cmac, {}, (150, 0, 0), radio=3.8, rgb=np.tile(hex2rgb("#7b6fc4"), (len(mac), 1)))
    img = m.render(); paneles.append((img, "4 · COMPLEMENTO", "IgM / IgG activan la vía clásica", VERDE))
    # 5 IgE y mastocito
    e = Escena(640, 620)
    con_granulos(e, (320, 420, 0), 190, COL["masto"], hex2rgb("#a8326a"), n=60, semilla=7, corte="abajo-derecha",
                 nucleo=(50, 50, 60, hex2rgb("#8c3c64")))
    for k, a in enumerate((120, 95, 70, 45)):
        ar = np.radians(a)
        q = (320 + np.cos(ar) * 235, 420 - np.sin(ar) * 235, 60)
        poner_igg(e, q, 0.45, ang=90 - a, fab=COL["bcr_h"], colfc=C_EP)
    e.celula((300, 120, 90), 26, hex2rgb("#f4d03f"), semilla=8, bultos=0.15)
    for k in range(9):
        a = np.radians(200 + k * 17)
        e.esferas(np.array([[560 + np.cos(a) * 60, 520 - np.sin(a) * 90, 40]]), 10, hex2rgb("#d986ad"), brillo=0.4)
    img = e.render(); paneles.append((img, "5 · IgE Y MASTOCITO", "armar primero, disparar después", hex2rgb("#c0507d")))
    # 6 clave: IgG grande con Fab y Fc
    e = Escena(640, 620)
    poner_igg(e, (320, 300, 0), 2.1, ca=False)
    img = e.render(); paneles.append((img, "LA CLAVE", "Fab reconoce · Fc recluta", TINTA))

    pos = [(17, 52), (50, 52), (83, 52), (17, 18), (50, 18), (83, 18)]
    exts = []
    for (img, t, sub, c), (x, y) in zip(paneles, pos):
        cc = c if isinstance(c, str) else "#%02x%02x%02x" % tuple(int(v * 255) for v in c)
        ax.add_patch(FancyBboxPatch((x - 15.6, y - 16), 31.2, 33, boxstyle="round,pad=0.2,rounding_size=1.2",
                                    fc="#fbfcfe", ec=cc, lw=1.1, zorder=0.4))
        titulo_panel(ax, x, y + 15.2, t, cc, fs=7)
        nombre(ax, sub, (x, y + 12.8), color=GRIS_OSC, fs=5.8, bold=False, it=True)
        exts.append(poner(ax, img, x, y - 2.5, 26))
    L = [Lienzo(ex, 640, 620) for ex in exts]
    rotulo(ax, "virus", L[0](120, 80), L[0](250, 150), color=ROJO_OSC, fs=6)
    rotulo(ax, "IgG tapando\nsus espículas", L[0](540, 120), L[0](400, 170), color=AZ_OSC, fs=6)
    rotulo(ax, "receptor del epitelio:\nel virus ya no entra", L[0](470, 560), L[0](400, 440), color=GRIS_OSC, fs=5.8)
    rotulo(ax, "bacteria cubierta de IgG", L[1](180, 40), L[1](200, 140), color="#8a5a20", fs=6)
    rotulo(ax, "macrófago: agarra los\nFc con sus FcγR", L[1](470, 590), L[1](420, 480), color="#8a5a20", fs=6)
    rotulo(ax, "célula infectada\no tumoral", L[2](150, 560), L[2](180, 440), color="#a0402f", fs=6)
    rotulo(ax, "NK (CD16 ve los Fc):\nperforina + granzimas", L[2](490, 560), L[2](520, 330), color="#1f6b65", fs=6)
    rotulo(ax, "C1q", L[3](100, 80), L[3](180, 160), color=VERDE_OSC, fs=6)
    rotulo(ax, "IgG", L[3](60, 300), L[3](120, 320), color=AZ_OSC, fs=6)
    rotulo(ax, "MAC: poro\n→ lisis", L[3](520, 120), L[3](480, 300), color=MOR_OSC, fs=6)
    rotulo(ax, "membrana del microbio", L[3](330, 590), L[3](330, 470), color="#a0402f", fs=5.8)
    rotulo(ax, "alérgeno", L[4](120, 80), L[4](280, 115), color="#9a7d12", fs=6)
    rotulo(ax, "IgE en FcεRI", L[4](560, 90), L[4](470, 200), color="#b5452f", fs=6)
    rotulo(ax, "mastocito", L[4](110, 580), L[4](200, 500), color="#a8326a", fs=6)
    rotulo(ax, "histamina", L[4](600, 590), L[4](560, 520), color="#a8326a", fs=6)
    rotulo(ax, "Fab: RECONOCE\n(se une al antígeno)", L[5](120, 70), L[5](180, 170), color=AZ_OSC, fs=6)
    rotulo(ax, "Fc: RECLUTA\n(según el isotipo)", L[5](520, 560), L[5](330, 440), color="#c0661a", fs=6)
    guardar_fig(fig, "12_funciones_efectoras.png")


TODOS = [vision_general, antigeno_ganglio, activacion_b, ti1_ti2, vacuna_conjugada, encuentro_tb, centro_germinal,
         maduracion_afinidad, cambio_isotipo, plasmatica_y_secrecion, memoria, funciones_efectoras]

if __name__ == "__main__":
    pedir = sys.argv[1:]
    for f in TODOS:
        if not pedir or f.__name__ in pedir:
            f()
            print("ok", f.__name__)
