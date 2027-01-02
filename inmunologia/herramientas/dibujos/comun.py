"""Piezas comunes para los dibujos de Inmunología al estilo de los apuntes de EMM.

Escena real dibujada (células, receptores, anticuerpos…), pasos numerados con cajitas
de texto corto unidas por una línea, paneles lado a lado con un remate en color y
leyenda arriba. Coordenadas en "unidades de dibujo" (lienzo de w x h).
"""
from pathlib import Path
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import (Circle, Ellipse, FancyBboxPatch, FancyArrowPatch, Polygon,
                                Rectangle, Wedge, PathPatch)
from matplotlib.path import Path as MPath

plt.rcParams["font.family"] = ["DejaVu Sans"]
plt.rcParams["mathtext.default"] = "regular"

# Paleta fija (un color por cosa en todo el tema)
B_CEL = "#cfe0fa"      # linfocito B
B_BORDE = "#3d6fb6"
T_CEL = "#d9f0dc"      # linfocito T / TFH
T_BORDE = "#3f9156"
PLASM = "#ead9f5"      # célula plasmática
PLASM_BORDE = "#8150a8"
MEM = "#fff0c2"        # B memoria
MEM_BORDE = "#c49a1d"
AG = "#e0452f"         # antígeno
AG_CLARO = "#f6b8ac"
AC = "#2f5fb3"         # anticuerpo / BCR
FDC = "#f7d6b8"
FDC_BORDE = "#c97c3a"
MACRO = "#f3dcc5"
MACRO_BORDE = "#a8693b"
NK = "#d4f1ef"
NK_BORDE = "#2d8c86"
MASTO = "#fbe0ea"
MASTO_BORDE = "#c0507d"
GRIS = "#eef0f4"
GRIS_OSC = "#7a8394"
TINTA = "#262d3a"
ROJO = "#d23c2a"
VERDE = "#2e8b4e"
NARANJA = "#e07b1a"
MORADO = "#7d4bb0"
AZUL = "#2f6fc0"
AMARILLO = "#f2c230"
FONDO_ZONA_OSC = "#c9d3e6"
FONDO_ZONA_CLARA = "#eef3fb"


def lienzo(w, h, escala=0.1):
    fig, ax = plt.subplots(figsize=(w * escala, h * escala), dpi=200)
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.subplots_adjust(0, 0, 1, 1)
    return fig, ax


def guardar(fig, ruta):
    ruta = Path(ruta)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(ruta, dpi=200, facecolor="white")
    plt.close(fig)
    return ruta


def texto(ax, x, y, s, fs=7, color=TINTA, bold=False, ha="center", va="center", it=False, z=20):
    ax.text(x, y, s, fontsize=fs, color=color, ha=ha, va=va, zorder=z,
            fontweight="bold" if bold else "normal", fontstyle="italic" if it else "normal",
            linespacing=1.15)


def celula(ax, x, y, r, relleno, borde, nucleo=True, rotulo=None, fs=7, z=3, nucleo_color=None, nucleo_r=0.55):
    ax.add_patch(Circle((x, y), r, fc=relleno, ec=borde, lw=1.3, zorder=z))
    if nucleo:
        ax.add_patch(Circle((x, y), r * nucleo_r, fc=nucleo_color or borde, ec="none", alpha=0.28, zorder=z + 0.1))
    if rotulo:
        texto(ax, x, y, rotulo, fs=fs, bold=True, color=borde, z=z + 1)


def anticuerpo(ax, x, y, s=1.0, ang=90, color=AC, lw=1.6, z=6, brazo_color=None):
    """Y con el tronco (Fc) en (x, y) y los brazos (Fab) hacia 'ang' (grados)."""
    a = math.radians(ang)
    tx, ty = x + math.cos(a) * 2.2 * s, y + math.sin(a) * 2.2 * s
    ax.plot([x, tx], [y, ty], color=color, lw=lw, solid_capstyle="round", zorder=z)
    for d in (-35, 35):
        b = math.radians(ang + d)
        ax.plot([tx, tx + math.cos(b) * 1.9 * s], [ty, ty + math.sin(b) * 1.9 * s],
                color=brazo_color or color, lw=lw, solid_capstyle="round", zorder=z)
    return (tx + math.cos(math.radians(ang)) * 1.6 * s, ty + math.sin(math.radians(ang)) * 1.6 * s)


def antigeno(ax, x, y, r=0.9, color=AG, forma="estrella", z=7):
    if forma == "estrella":
        pts = []
        for i in range(10):
            rr = r if i % 2 == 0 else r * 0.45
            t = math.pi / 2 + i * math.pi / 5
            pts.append((x + rr * math.cos(t), y + rr * math.sin(t)))
        ax.add_patch(Polygon(pts, closed=True, fc=color, ec="#8a2416", lw=0.6, zorder=z))
    elif forma == "rombo":
        ax.add_patch(Polygon([(x, y + r), (x + r, y), (x, y - r), (x - r, y)], fc=color, ec="#8a2416", lw=0.6, zorder=z))
    else:
        ax.add_patch(Circle((x, y), r, fc=color, ec="#8a2416", lw=0.6, zorder=z))


def flecha(ax, a, b, color=TINTA, lw=1.3, curva=0.0, estilo="-|>", ms=9, z=8, ls="-"):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle=estilo, mutation_scale=ms, color=color, lw=lw,
                                 connectionstyle=f"arc3,rad={curva}", zorder=z, linestyle=ls,
                                 shrinkA=0, shrinkB=0))


def num(ax, x, y, n, color=TINTA, r=1.25, fs=7, z=30):
    ax.add_patch(Circle((x, y), r, fc=color, ec="white", lw=0.8, zorder=z))
    texto(ax, x, y, str(n), fs=fs, color="white", bold=True, z=z + 1)


def nota(ax, x, y, n, s, ancho=None, fs=6.3, apunta=None, color=TINTA, ha="left", fondo="white", borde="#9aa3b2"):
    """Cajita con número ① y texto corto; 'apunta' = (x, y) del dibujo al que va la línea.
    (x, y) es la esquina superior izquierda de la caja (o la derecha si ha='right')."""
    lineas = s.split("\n")
    alto = len(lineas) * fs * 1.25 / 7.2 + 1.3
    ancho_txt = max(len(l) for l in lineas) * fs * 0.56 / 7.2
    ancho = max(ancho or 0, ancho_txt + (4.2 if n is not None else 1.8)) if ancho is None else max(ancho, ancho_txt + (4.2 if n is not None else 1.8))
    x0 = x if ha == "left" else x - ancho
    box = FancyBboxPatch((x0, y - alto), ancho, alto, boxstyle="round,pad=0.25,rounding_size=0.8",
                         fc=fondo, ec=borde, lw=0.8, zorder=25)
    ax.add_patch(box)
    if apunta:
        cx = min(max(apunta[0], x0), x0 + ancho)
        cy = min(max(apunta[1], y - alto), y)
        ax.plot([cx, apunta[0]], [cy, apunta[1]], color="#6f7888", lw=0.7, zorder=24)
        ax.add_patch(Circle(apunta, 0.35, fc="#6f7888", ec="none", zorder=24))
    if n is not None:
        num(ax, x0 + 1.6, y - min(1.5, alto / 2), n, color=color, r=1.05, fs=6.2)
        tx = x0 + 3.2
    else:
        tx = x0 + 0.9
    ax.text(tx, y - 0.65, s, fontsize=fs, color=TINTA, ha="left", va="top", zorder=26, linespacing=1.25)


def caja(ax, x, y, w, h, s="", fc=GRIS, ec=GRIS_OSC, fs=7, bold=False, color=TINTA, r=1.0, lw=1.0, z=0.6, ls="-"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.2,rounding_size={r}",
                                fc=fc, ec=ec, lw=lw, zorder=z, linestyle=ls))
    if s:
        texto(ax, x + w / 2, y + h / 2, s, fs=fs, bold=bold, color=color, z=z + 1)


def titulo_panel(ax, x, y, s, color=TINTA, fs=7.5):
    texto(ax, x, y, s, fs=fs, bold=True, color=color)


def remate(ax, x, y, s, color, fs=7):
    texto(ax, x, y, s, fs=fs, bold=True, color=color)


def leyenda(ax, x, y, items, fs=6.2, paso=None):
    """items = [(tipo, color, borde, texto)] con tipo 'cel', 'caja', 'ag', 'ac', 'linea'."""
    cx = x
    for tipo, c, b, s in items:
        if tipo == "cel":
            ax.add_patch(Circle((cx + 0.8, y), 0.8, fc=c, ec=b, lw=1, zorder=20))
        elif tipo == "ag":
            antigeno(ax, cx + 0.8, y, r=0.8, color=c, z=20)
        elif tipo == "ac":
            anticuerpo(ax, cx + 0.8, y - 1.0, s=0.45, color=c, z=20, lw=1.3)
        elif tipo == "linea":
            ax.plot([cx, cx + 1.8], [y, y], color=c, lw=2, zorder=20)
        else:
            ax.add_patch(Rectangle((cx, y - 0.7), 1.6, 1.4, fc=c, ec=b, lw=0.8, zorder=20))
        ax.text(cx + 2.3, y, s, fontsize=fs, va="center", ha="left", color=TINTA, zorder=20)
        cx += paso if paso else 2.8 + len(s) * fs * 0.093


def membrana_h(ax, x0, x1, y, grosor=1.6, color="#f2d9a6", borde="#b98d3c", z=2):
    ax.add_patch(Rectangle((x0, y - grosor / 2), x1 - x0, grosor, fc=color, ec="none", zorder=z))
    ax.plot([x0, x1], [y + grosor / 2] * 2, color=borde, lw=0.9, zorder=z + 0.1)
    ax.plot([x0, x1], [y - grosor / 2] * 2, color=borde, lw=0.9, zorder=z + 0.1)


def chispa(ax, x, y, r=1.0, color=AMARILLO, z=12):
    pts = []
    for i in range(16):
        rr = r if i % 2 == 0 else r * 0.45
        t = i * math.pi / 8
        pts.append((x + rr * math.cos(t), y + rr * math.sin(t)))
    ax.add_patch(Polygon(pts, closed=True, fc=color, ec="#b68a10", lw=0.5, zorder=z))


def cruz(ax, x, y, r=1.0, color=ROJO, lw=2, z=15):
    ax.plot([x - r, x + r], [y - r, y + r], color=color, lw=lw, zorder=z)
    ax.plot([x - r, x + r], [y + r, y - r], color=color, lw=lw, zorder=z)


def pie(ax, x, y, s, fs=6, color=GRIS_OSC):
    texto(ax, x, y, s, fs=fs, color=color, it=True)
