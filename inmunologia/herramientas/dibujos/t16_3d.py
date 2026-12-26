"""Dibujos 3D (realistas) del Tema 16. Uso: python3 t16_3d.py [nombre_funcion ...]
Las moléculas son estructuras reales del PDB (carpeta pdb/): 7XQ8 BCR IgM con Igα/Igβ, 1GHQ C3d-CR2,
7JIC CD19-CD81, 3FXI TLR4-MD2-LPS, 1IGT IgG completa."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import (lienzo, guardar, texto, nota, leyenda, flecha, remate, titulo_panel,  # noqa: E402
                   TINTA, GRIS_OSC, ROJO, VERDE, AZUL, MORADO, NARANJA)
from realista import (Escena, pdb, orientar, hex2rgb, rot_x, rot_y, rot_z, poner, Textura,  # noqa: E402
                      ruido)

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.join(RAIZ, "inmunologia", "herramientas", "fuentes", "fig_T16")
os.makedirs(OUT, exist_ok=True)

# Colores fijos (los mismos en todo el tema)
C_BCR_H = hex2rgb("#3f6fc4")
C_BCR_L = hex2rgb("#9dbcf0")
C_IGA = hex2rgb("#f2b134")
C_IGB = hex2rgb("#e0842a")
C_CR2 = hex2rgb("#3d9a5b")
C_C3D = hex2rgb("#a8dd8f")
C_CD19 = hex2rgb("#1f7a6e")
C_CD81 = hex2rgb("#7cc7bd")
C_TLR = hex2rgb("#9b59b6")
C_MD2 = hex2rgb("#d6a8e6")
C_LPS = hex2rgb("#c0392b")
C_AG = hex2rgb("#c8553d")
C_CAB = hex2rgb("#f0d29a")
C_COLA = hex2rgb("#f7ead0")
C_B = hex2rgb("#a9c8f2")
C_T = hex2rgb("#93cf9f")
C_PLASMA = hex2rgb("#c4aee3")
C_FDC = hex2rgb("#f2b98a")
C_MACRO = hex2rgb("#e3b48f")


# ------------------------------------------------------------------ escena molecular (Å)
class Mundo:
    """Escena en Ångström con la membrana en y = 0 (y hacia arriba). Proyecta a píxeles con una
    pequeña inclinación para que se vea la cara de arriba de la membrana."""

    def __init__(self, ancho_px, alto_px, escala, origen_px, incl=16):
        self.esc = Escena(ancho_px, alto_px)
        self.s = escala
        self.o = np.array(origen_px, float)
        self.V = rot_x(incl)

    def a_px(self, p):
        p = np.atleast_2d(p) @ self.V.T
        out = np.empty_like(p)
        out[:, 0] = self.o[0] + p[:, 0] * self.s
        out[:, 1] = self.o[1] - p[:, 1] * self.s
        out[:, 2] = p[:, 2] * self.s
        return out

    def esferas(self, p, r, rgb, **kw):
        self.esc.esferas(self.a_px(p), np.asarray(r) * self.s, rgb, **kw)

    def molecula(self, xyz, cad, colores, pos, R=np.eye(3), radio=1.9):
        p = xyz @ np.asarray(R).T + np.asarray(pos, float)
        rgb = np.array([colores.get(c, (0.7, 0.7, 0.7)) for c in cad])
        self.esferas(p, radio, rgb, obj=self.esc.nuevo_obj())
        return p

    def membrana(self, x0, x1, z0, z1, paso=8.0, semilla=0, frente=True):
        rng = np.random.default_rng(semilla)
        xs = np.arange(x0, x1, paso)
        zs = np.arange(z0, z1, paso)
        X, Z = np.meshgrid(xs, zs)
        for y in (19.0, -19.0):
            P = np.stack([X.ravel() + rng.normal(0, 1, X.size), y + rng.normal(0, 1.0, X.size),
                          Z.ravel() + rng.normal(0, 1, X.size)], 1)
            self.esferas(P, 4.4, C_CAB, brillo=0.15)
        if frente:  # colas visibles en el corte frontal
            for x in xs:
                for side in (1, -1):
                    for k in range(2):
                        xx = x + (k - 0.5) * 3.2
                        ys = np.linspace(14, 2, 6) * side
                        P = np.stack([xx + rng.normal(0, 0.6, 6), ys, np.full(6, z1 - 2.5)], 1)
                        self.esferas(P, 1.6, C_COLA, brillo=0.05)

    def cadena_bolas(self, a, b, r, rgb, paso=None):
        a, b = np.asarray(a, float), np.asarray(b, float)
        n = max(2, int(np.linalg.norm(b - a) / (paso or r * 1.1)))
        P = np.linspace(a, b, n)
        self.esferas(P, r, rgb, obj=self.esc.nuevo_obj())

    def render(self, **kw):
        return self.esc.render(**kw)


def preparar(codigo, cadenas, abajo=None, R=np.eye(3)):
    d = pdb(codigo)
    m = np.isin(d["cadena"], cadenas)
    xyz, cad = d["xyz"][m], d["cadena"][m]
    ab = None if abajo is None else abajo(d, m)
    p = orientar(xyz, ab) @ np.asarray(R).T
    return p, cad


# ------------------------------------------------------------------ 03 activación del B
def activacion_b():
    W, H = 1700, 1150
    m = Mundo(W, H, 2.05, (W * 0.47, H * 0.70), incl=14)
    m.membrana(-400, 420, -70, 70)
    # BCR (dos copias, entrecruzadas por el antígeno)
    bcr, cbcr = preparar("7XQ8", ["C", "v", "L", "R", "A", "B"],
                         abajo=lambda d, mm: np.isin(d["cadena"][mm], ["A", "B"]) & (d["residuo"][mm] > 150))
    bcr[:, 1] -= bcr[:, 1].min() + 30
    colb = {"C": C_BCR_H, "v": C_BCR_H, "L": C_BCR_L, "R": C_BCR_L, "A": C_IGA, "B": C_IGB}
    pos_bcr = [(-290, 0, -10), (-130, 0, 10)]
    for k, pos in enumerate(pos_bcr):
        m.molecula(bcr, cbcr, colb, pos, R=rot_y(25 + 60 * k))
        # colas citoplásmicas de Igα/Igβ con ITAM
        for dx, c in ((-10, C_IGA), (12, C_IGB)):
            x = pos[0] + dx
            m.cadena_bolas((x, -30, pos[2] + 20), (x + 4, -95, pos[2] + 20), 3.2, c)
            m.esferas(np.array([[x + 3, -80, pos[2] + 24], [x + 4, -94, pos[2] + 24]]), 4.5,
                      hex2rgb("#f4d03f"))
    ytop = bcr[:, 1].max()
    # puntas de los Fab de cada BCR tras girarlos: el microbio se apoya en la más alta
    puntas = []
    for k, pos in enumerate(pos_bcr):
        pp = bcr @ rot_y(25 + 60 * k).T + np.asarray(pos)
        puntas.append(pp[np.argmax(pp[:, 1])])
    ysup = max(pt[1] for pt in puntas) + 4
    # CR2 con C3d (estructura real arriba; tallo de dominios SCR hasta la membrana)
    cr2, ccr2 = preparar("1GHQ", ["A", "B"], abajo=lambda d, mm: d["cadena"][mm] == "B")
    cr2[:, 1] -= cr2[:, 1].min()
    base = np.array([20.0, 0, 15])
    ysc = ysup - cr2[:, 1].max() - 2
    m.molecula(cr2, ccr2, {"A": C_C3D, "B": C_CR2}, base + [0, ysc, 0])
    nsc = int((ysc - 8) / 18)
    for k in range(nsc):  # dominios SCR del tallo
        y0 = ysc - 4 - k * 18
        m.esferas(np.array([[base[0] + 5 * np.sin(k), y0 - 9, base[2]]]), 8.6, C_CR2)
    # superficie del microbio: su membrana externa (bicapa naranja) con cadenas de azúcar
    # repetidas colgando (los epítopos que enganchan los BCR)
    rng = np.random.default_rng(3)
    xs = np.arange(-400, 420, 8.0)
    zs = np.arange(-70, 70, 8.0)
    X, Z = np.meshgrid(xs, zs)
    for yy, col in ((ysup + 30, hex2rgb("#e9a07f")), (ysup + 66, hex2rgb("#d98466"))):
        P = np.stack([X.ravel() + rng.normal(0, 1, X.size), yy + rng.normal(0, 1, X.size),
                      Z.ravel() + rng.normal(0, 1, X.size)], 1)
        m.esferas(P, 4.4, col, brillo=0.15)
    for x in np.arange(-396, 420, 16.0):
        for z in np.arange(-66, 70, 16.0):
            n = rng.integers(2, 5)
            P = np.array([[x + rng.normal(0, 2), ysup + 24 - 6.5 * k, z + rng.normal(0, 2)] for k in range(n)])
            m.esferas(P, 3.4, hex2rgb("#b5452f"), brillo=0.1)
    # epítopos repetidos (rojo oscuro) donde tocan los BCR
    for pt in puntas:
        m.esferas(np.array([[pt[0] + dx, ysup + 3, pt[2] + dz] for dx, dz in ((-6, 0), (6, 4), (0, -6))]), 5,
                  hex2rgb("#8e2f1f"))
    # CD19-CD81
    cd, ccd = preparar("7JIC", ["A", "B"], abajo=lambda d, mm: d["cadena"][mm] == "B")
    cd[:, 1] -= cd[:, 1].min() + 28
    m.molecula(cd, ccd, {"A": C_CD19, "B": C_CD81}, (85, 0, -5), R=rot_y(-30))
    m.cadena_bolas((95, -25, 20), (100, -100, 20), 3.2, C_CD19)
    m.esferas(np.array([[100, -85, 24], [101, -99, 24]]), 4.5, hex2rgb("#f4d03f"))
    # TLR4-MD2 con LPS
    tl, ctl = preparar("3FXI", ["A", "C", "E"], abajo=lambda d, mm: (d["cadena"][mm] == "A") & (d["residuo"][mm] > 500))
    tl[:, 1] -= tl[:, 1].min()
    m.molecula(tl, ctl, {"A": C_TLR, "C": C_MD2, "E": C_LPS}, (300, 45, 0), R=rot_y(70))
    m.cadena_bolas((300, 45, 0), (300, -20, 0), 3.0, C_TLR)
    m.esferas(np.array([[300, -32, 4]]), 14, C_TLR)  # dominio TIR dentro
    img = m.render()

    fig, ax = lienzo(100, 74)
    ext = poner(ax, img, 50, 34, 100)

    def A(pw):  # punto del mundo (Å) -> coordenadas del eje
        q = m.a_px(np.asarray(pw, float))[0]
        return (ext[0] + q[0] / W * (ext[1] - ext[0]), ext[3] - q[1] / H * (ext[3] - ext[2]))

    leyenda(ax, 2, 71.5, [("rect", "#3f6fc4", "#2a4f91", "BCR (IgM)"), ("rect", "#f2b134", "#b9821c", "Igα / Igβ"),
                          ("rect", "#3d9a5b", "#256b3d", "CR2 (CD21)"), ("rect", "#a8dd8f", "#5f9a4a", "C3d"),
                          ("rect", "#1f7a6e", "#145249", "CD19 / CD81"), ("rect", "#9b59b6", "#6c3483", "TLR4 + LPS"),
                          ("rect", "#d9907a", "#8e2f1f", "microbio")], fs=5.8)
    texto(ax, 99, 69.5, "arriba, la pared del microbio:\nel mismo azúcar repetido muchas veces", fs=6.2, ha="right", color="#8e2f1f", it=True, bold=True)
    texto(ax, 98.5, 26.5, "fuera", fs=6, color=GRIS_OSC, ha="right", it=True)
    texto(ax, 98.5, 8.5, "dentro del B", fs=6, color=GRIS_OSC, ha="right", it=True)
    nota(ax, 1.5, 64.5, 1, "dos BCR ENTRECRUZADOS por el mismo\nmicrobio: dan la ESPECIFICIDAD", fs=6, apunta=A(puntas[0] + np.array([0, -25, 0])))
    nota(ax, 1.5, 5.5, 2, "Igα/Igβ llevan los ITAM (amarillo):\nmandan la señal al interior", fs=6, apunta=A((pos_bcr[0][0] + 14, -70, pos_bcr[0][2] + 20)))
    nota(ax, 55, 41, 3, "C3d pegado al microbio une CR2;\nCD19 AMPLIFICA → baja el umbral", fs=6, apunta=A((40, ysup - 30, 15)))
    nota(ax, 60, 9, 4, "el TLR4 ve el LPS: añade el\n\"contexto microbiano\" en paralelo", fs=6, apunta=A((tl @ rot_y(70).T).mean(0) + np.array([300, 45, 0])))
    texto(ax, 75, 2, "estructuras reales del PDB: 7XQ8 (BCR), 1GHQ (C3d-CR2), 7JIC (CD19-CD81), 3FXI (TLR4)", fs=5.2,
          color=GRIS_OSC, it=True)
    guardar(fig, os.path.join(OUT, "03_activacion_b.png"))


# ------------------------------------------------------------------ utilidades de células
def fdc(esc, centro, R=60, n=11, largo=300, semilla=4, antigeno=True):
    """Célula dendrítica folicular: cuerpo + prolongaciones largas y ramificadas con antígeno."""
    rng = np.random.default_rng(semilla)
    cx, cy, cz = centro
    esc.celula(centro, R, C_FDC, semilla=semilla)
    puntas = []
    for k in range(n):
        ang = 2 * np.pi * k / n + rng.normal(0, 0.15)
        el = rng.normal(0, 0.45)
        d = np.array([np.cos(ang) * np.cos(el), np.sin(ang) * np.cos(el), np.sin(el)])
        L = largo * rng.uniform(0.7, 1.05)
        pts = []
        p = np.array(centro, float)
        for t in np.linspace(0, 1, 160):
            d = d + rng.normal(0, 0.025, 3)
            d /= np.linalg.norm(d)
            p = p + d * L / 160
            pts.append(p.copy())
        pts = np.array(pts)
        r = np.linspace(17, 6, len(pts))
        esc.esferas(pts, r, C_FDC, obj=esc.nuevo_obj(), brillo=0.1)
        puntas.append(pts[-1])
        if antigeno:  # inmunocomplejos (antígeno rojo) a lo largo de la prolongación
            for j in range(50, 160, 22):
                q = pts[j] + rng.normal(0, 5, 3)
                esc.esferas(np.array([q]), 7.5, C_AG, brillo=0.3)
    return np.array(puntas)


def b_microvellosidades(esc, centro, R, color, n=420, semilla=0, largo=0.09):
    """Microvellosidades: pequeñas protuberancias por la superficie (aspecto de linfocito real)."""
    rng = np.random.default_rng(semilla)
    v = rng.normal(size=(n, 3))
    v /= np.linalg.norm(v, axis=1)[:, None]
    v = v[v[:, 2] > -0.2]
    for u in v:
        pts = np.array([np.asarray(centro) + u * R * (1.0 + largo * t) for t in np.linspace(0, 1, 3)])
        esc.esferas(pts, R * 0.035, color * 1.04, obj=esc.nuevo_obj(), brillo=0.1)


def linfocito(esc, centro, R, color, semilla=0, vellos=True):
    esc.celula(centro, R, color, semilla=semilla)
    if vellos:
        b_microvellosidades(esc, centro, R, color, semilla=semilla)


def apoptotica(esc, centro, R, semilla=0):
    """Célula en apoptosis: encogida y rota en cuerpos apoptóticos."""
    rng = np.random.default_rng(semilla)
    col = hex2rgb("#8f8aa8")
    esc.celula(centro, R * 0.55, col, semilla=semilla, bultos=0.12)
    for _ in range(7):
        u = rng.normal(size=3); u /= np.linalg.norm(u)
        esc.celula(tuple(np.asarray(centro) + u * R * rng.uniform(0.6, 0.95)), R * rng.uniform(0.18, 0.3),
                   col * rng.uniform(0.85, 1.05), semilla=semilla + 1, bultos=0.1)


def plasmatica3d(esc, centro, R, semilla=0):
    def er(X, Y):
        r = np.hypot((X + R * 0.25) / 1.15, Y - R * 0.05)
        return (np.abs(np.sin(r / (R * 0.045))) < 0.22) & (r > R * 0.42)
    esc.celula(centro, R, C_PLASMA, corte="arriba-derecha", nucleo=(R * 0.05, -R * 0.05, R * 0.34, hex2rgb("#6f4b9e")),
               citoplasma=hex2rgb("#f3e9fb"), aplastar=(1.2, 0.95), textura_corte=Textura(er, hex2rgb("#9a6cc0")),
               semilla=semilla)


# ------------------------------------------------------------------ 07 centro germinal
def centro_germinal():
    W, H = 1800, 1000
    esc = Escena(W, H)
    rng = np.random.default_rng(2)
    # ZONA OSCURA: centroblastos grandes, varios dividiéndose
    cb = [(150, 300), (330, 230), (250, 470), (440, 420), (140, 650), (330, 690), (520, 610), (470, 820), (200, 860)]
    for k, (x, y) in enumerate(cb):
        z = rng.uniform(-30, 30)
        if k in (1, 5):  # en división: dos células hijas aún unidas
            linfocito(esc, (x - 42, y, z), 62, C_B, semilla=k, vellos=False)
            linfocito(esc, (x + 42, y + 8, z), 62, C_B * 0.96, semilla=k + 20, vellos=False)
        else:
            linfocito(esc, (x, y, z), 74, C_B * rng.uniform(0.93, 1.03), semilla=k, vellos=False)
    # ZONA CLARA: FDC en el centro, centrocitos alrededor, TFH, uno en apoptosis
    puntas = fdc(esc, (1080, 500, -80), R=58, n=12, largo=330, semilla=6)
    cc = [(900, 260), (1230, 250), (1290, 560), (880, 720), (1120, 820)]
    for k, (x, y) in enumerate(cc):
        linfocito(esc, (x, y, 40), 56, C_B * 1.03, semilla=40 + k)
    linfocito(esc, (1340, 380, 60), 54, C_T, semilla=60)        # TFH ayudando al centrocito de (1290, 560)? no: al de arriba
    linfocito(esc, (1395, 640, 60), 52, C_T, semilla=61)        # TFH con el centrocito (1290, 560)
    apoptotica(esc, (760, 520, 30), 60, semilla=8)
    # SALIDA: plasmática y memoria
    plasmatica3d(esc, (1630, 300, 0), 95, semilla=3)
    linfocito(esc, (1650, 700, 0), 62, hex2rgb("#f4d27a"), semilla=70)
    img = esc.render()

    from matplotlib.patches import FancyBboxPatch, Ellipse
    fig, ax = lienzo(100, 66)
    # fondos de las dos zonas (degradado suave)
    ax.add_patch(Ellipse((18, 30), 38, 56, fc="#c9d3e6", ec="none", alpha=0.75, zorder=0.5))
    ax.add_patch(Ellipse((61, 30), 46, 58, fc="#eef2f8", ec="#c9d3e6", lw=1, zorder=0.4))
    ext = poner(ax, img, 50, 30, 100)

    def P(x, y):
        return (ext[0] + x / W * (ext[1] - ext[0]), ext[3] - y / H * (ext[3] - ext[2]))

    titulo_panel(ax, 18, 62.5, "ZONA OSCURA · proliferar y mutar", AZUL)
    titulo_panel(ax, 61, 62.5, "ZONA CLARA · competir y ser seleccionado", "#5d7fb3")
    titulo_panel(ax, 91, 62.5, "SALEN", MORADO)
    leyenda(ax, 2, 3, [("cel", "#9ebde9", "#3f6fc4", "linfocito B"), ("cel", "#f2b98a", "#c2773e", "FDC"),
                       ("cel", "#c8553d", "#8e2f1f", "antígeno (inmunocomplejo)"), ("cel", "#93cf9f", "#3d9a5b", "TFH"),
                       ("cel", "#c4aee3", "#7a55a8", "plasmática"), ("cel", "#f4d27a", "#c29a2a", "B memoria")], fs=5.8)
    from comun import chispa
    for (x, y) in [(150, 300), (250, 470), (440, 420), (140, 650), (520, 610)]:
        chispa(ax, *P(x + 30, y - 30), r=1.0)
    nota(ax, 1, 58, 1, "CENTROBLASTOS: se dividen sin parar\n(CXCR4 los retiene aquí)", fs=5.9, apunta=P(330, 230))
    nota(ax, 1, 12, 2, "la AID (chispas) mete mutaciones en\nlos genes V: cada hija, un BCR distinto", fs=5.9, apunta=P(470, 790))
    nota(ax, 45, 57, 3, "con CXCR5 pasan a la zona clara: los\nCENTROCITOS cogen antígeno de la FDC", fs=5.9, apunta=P(900, 300))
    nota(ax, 66, 13, 4, "el TFH da CD40L + IL-21 al que mejor\npresenta: sobrevive y prolifera", fs=5.9, apunta=P(1380, 620))
    nota(ax, 31, 24, 5, "el que coge poco\nantígeno no recibe\nayuda: APOPTOSIS", fs=5.9, apunta=P(770, 580))
    flecha(ax, P(560, 250), P(820, 210), color=AZUL, lw=1.8, curva=-0.25)
    flecha(ax, P(820, 880), P(580, 900), color="#5d7fb3", lw=1.8, curva=-0.25)
    texto(ax, *P(690, 150), "sube CXCR5", fs=5.6, color=AZUL, it=True)
    texto(ax, *P(700, 960), "vuelven a mutar (otra ronda)", fs=5.6, color="#5d7fb3", it=True)
    flecha(ax, P(1420, 330), P(1520, 300), color=MORADO, lw=1.6)
    flecha(ax, P(1450, 680), P(1570, 700), color="#b8902a", lw=1.6)
    texto(ax, *P(1640, 440), "plasmática\nde larga vida", fs=5.8, color=MORADO, bold=True)
    texto(ax, *P(1650, 810), "B memoria", fs=5.8, color="#9a7a1f", bold=True)
    guardar(fig, os.path.join(OUT, "07_centro_germinal.png"))


if __name__ == "__main__":
    todos = [activacion_b, centro_germinal]
    pedir = sys.argv[1:]
    for f in todos:
        if not pedir or f.__name__ in pedir:
            f()
            print("ok", f.__name__)
