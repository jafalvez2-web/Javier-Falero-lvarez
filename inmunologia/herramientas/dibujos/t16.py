"""Dibujos del Tema 16 (Generación de linfocitos B efectores).
Uso: python3 inmunologia/herramientas/dibujos/t16.py  → inmunologia/herramientas/fuentes/fig_T16/*.png
"""
import sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import *  # noqa

OUT = Path(__file__).resolve().parents[1] / "fuentes" / "fig_T16"


def b_cel(ax, x, y, r=3.2, bcr=True, n_bcr=5, color=AC, rot=None, relleno=B_CEL, borde=B_BORDE):
    celula(ax, x, y, r, relleno, borde, rotulo=rot)
    if bcr:
        for i in range(n_bcr):
            t = math.radians(40 + i * (100 / max(n_bcr - 1, 1)))
            anticuerpo(ax, x + r * math.cos(t), y + r * math.sin(t), s=0.42, ang=math.degrees(t), color=color, lw=1.2)


def plasmatica(ax, x, y, r=3.4, secreta=True):
    ax.add_patch(Ellipse((x, y), r * 2.3, r * 1.8, fc=PLASM, ec=PLASM_BORDE, lw=1.3, zorder=3))
    ax.add_patch(Circle((x - r * 0.55, y), r * 0.5, fc=PLASM_BORDE, alpha=0.3, ec="none", zorder=3.1))
    for k in range(4):  # retículo endoplásmico
        ax.add_patch(Ellipse((x + r * 0.35, y - r * 0.45 + k * 0.3 * r), r * 1.0, r * 0.18, fc="none",
                             ec=PLASM_BORDE, lw=0.7, zorder=3.2))
    if secreta:
        for i, (dx, dy, a) in enumerate([(1.5, 1.2, 30), (2.1, -0.1, 0), (1.6, -1.3, -30)]):
            anticuerpo(ax, x + r * dx, y + r * dy * 0.8, s=0.42, ang=a, color=AC, lw=1.1)


# ───────────────────────────── 1. Visión general
def vision_general():
    fig, ax = lienzo(112, 52)
    leyenda(ax, 4, 49.5, [("cel", B_CEL, B_BORDE, "linfocito B"), ("ag", AG, None, "antígeno"),
                          ("cel", PLASM, PLASM_BORDE, "célula plasmática"), ("cel", MEM, MEM_BORDE, "B memoria"),
                          ("ac", AC, None, "BCR / anticuerpo")])
    # 1 reconocer
    b_cel(ax, 12, 24, rot="B\nvirgen")
    antigeno(ax, 16.5, 30.5, r=1.1)
    nota(ax, 2, 13.5, 1, "RECONOCER\nel BCR (IgM+IgD) ve el\nantígeno nativo: se\nselecciona ese clon", ancho=22, apunta=(14.5, 21))
    flecha(ax, (17, 24), (27, 24))
    # 2 expandir
    for (dx, dy) in [(0, 5), (6, 6), (3, 0), (9, 1), (0, -5), (6, -5)]:
        b_cel(ax, 31 + dx, 24 + dy, r=2.4, n_bcr=3)
    nota(ax, 27, 13.5, 2, "EXPANDIR\nprolifera: muchas copias\ndel clon específico", ancho=21, apunta=(34, 19))
    # bifurcación
    flecha(ax, (43, 28), (55, 38), curva=-0.1)
    flecha(ax, (43, 20), (55, 11), curva=0.1)
    # 3A ruta rápida
    caja(ax, 56, 33, 23, 12, fc="#fdeee6", ec=NARANJA, lw=1.0)
    texto(ax, 67.5, 43.5, "3A · RUTA RÁPIDA (extrafolicular)", fs=6.3, bold=True, color=NARANJA)
    plasmatica(ax, 63, 37.5, r=2.6)
    texto(ax, 73, 37.5, "plasmática de\nvida corta\n→ IgM pronto", fs=6)
    remate(ax, 67.5, 31, "rápida, pero de baja afinidad", NARANJA, fs=6.3)
    # 3B centro germinal
    caja(ax, 56, 2.5, 23, 18, fc="#eef3fb", ec=AZUL, lw=1.0)
    texto(ax, 67.5, 19, "3B · CENTRO GERMINAL", fs=6.3, bold=True, color=AZUL)
    ax.add_patch(Wedge((67.5, 10.5), 6.2, 90, 270, fc=FONDO_ZONA_OSC, ec="none", zorder=3))
    ax.add_patch(Wedge((67.5, 10.5), 6.2, -90, 90, fc="white", ec="none", zorder=3))
    ax.add_patch(Circle((67.5, 10.5), 6.2, fc="none", ec=AZUL, lw=0.9, zorder=3.2))
    for (dx, dy) in [(-3.5, 2.5), (-3.8, -2.2), (-1.2, 0)]:
        celula(ax, 67.5 + dx, 10.5 + dy, 1.3, B_CEL, B_BORDE)
    chispa(ax, 64.9, 10.6, r=0.7)
    for (dx, dy) in [(2.5, 2.8), (3.5, -1.8)]:
        celula(ax, 67.5 + dx, 10.5 + dy, 1.3, B_CEL, B_BORDE)
    flecha(ax, (66, 15.5), (70, 15.5), curva=-0.5, lw=0.9)
    flecha(ax, (70, 5.5), (66, 5.5), curva=-0.5, lw=0.9)
    texto(ax, 67.5, 3.6, "mutar  ⇄  seleccionar", fs=5.6, color=AZUL)
    nota(ax, 82, 30, None, "AID muta (SHM), se seleccionan\nlos mejores y cambia el isotipo", fs=5.9)
    # salidas
    flecha(ax, (79, 10), (88, 13))
    flecha(ax, (79, 8), (88, 4.5))
    plasmatica(ax, 94, 13, r=2.6)
    texto(ax, 106, 13, "plasmática\nlarga vida\nIgG/IgA/IgE", fs=5.9)
    celula(ax, 93, 4.3, 2.6, MEM, MEM_BORDE, rotulo="M", fs=7)
    texto(ax, 105, 4.3, "B memoria\n→ 2.ª respuesta\nrápida", fs=5.9)
    remate(ax, 97, 22.5, "lenta, pero alta afinidad y memoria", AZUL, fs=6.1)
    return guardar(fig, OUT / "01_vision_general.png")


# ───────────────────────────── 2. Cómo llega el antígeno al B (ganglio)
def antigeno_ganglio():
    fig, ax = lienzo(112, 58)
    leyenda(ax, 4, 55.5, [("ag", AG, None, "antígeno pequeño"), ("ag", "#a8241a", None, "partícula grande"),
                          ("cel", MACRO, MACRO_BORDE, "macrófago del seno"), ("cel", FDC, FDC_BORDE, "FDC"),
                          ("cel", B_CEL, B_BORDE, "linfocito B")])
    # cápsula y seno subcapsular (arco)
    ax.add_patch(Wedge((56, -8), 58, 20, 160, width=6, fc="#e6f0f6", ec="#7aa6bf", lw=1.2, zorder=1))
    ax.add_patch(Wedge((56, -8), 52, 20, 160, fc="#fbfaf6", ec="none", zorder=0.5))
    texto(ax, 18, 40.5, "seno subcapsular", fs=6.3, color="#3e6f8a", it=True)
    # linfa aferente
    flecha(ax, (6, 50), (14, 44), color="#3e6f8a", lw=1.6)
    texto(ax, 5, 51.5, "linfa aferente", fs=6, color="#3e6f8a", ha="left")
    for (x, y) in [(20, 45), (26, 46.5), (31, 47.5), (38, 48.5)]:
        antigeno(ax, x, y, r=0.7)
    for (x, y) in [(44, 49.2), (60, 49.6)]:
        antigeno(ax, x, y, r=1.4, color="#a8241a", forma="circulo")
    # folículo
    ax.add_patch(Ellipse((56, 22), 40, 26, fc="#eef3fb", ec=B_BORDE, lw=1.0, ls="--", zorder=1))
    texto(ax, 56, 9.5, "folículo (zona B)", fs=6.3, color=B_BORDE, it=True)
    # conducto
    ax.add_patch(FancyBboxPatch((36.5, 27), 1.2, 15, boxstyle="round,pad=0.1", fc="#d9e7ef", ec="#7aa6bf", lw=0.8, zorder=2))
    for yy in [39, 35, 31]:
        antigeno(ax, 37.1, yy, r=0.55)
    # macrófago del seno con partícula
    celula(ax, 60, 41.5, 3.2, MACRO, MACRO_BORDE)
    antigeno(ax, 61.5, 44, r=1.2, color="#a8241a", forma="circulo")
    # FDC con antígeno nativo en dendritas
    ax.add_patch(Circle((62, 22), 2.2, fc=FDC, ec=FDC_BORDE, lw=1.2, zorder=3))
    for t in range(0, 360, 45):
        a = math.radians(t)
        ax.plot([62 + 2.2 * math.cos(a), 62 + 6 * math.cos(a)], [22 + 2.2 * math.sin(a), 22 + 6 * math.sin(a)], color=FDC_BORDE, lw=1.4, zorder=2.9)
        antigeno(ax, 62 + 6.2 * math.cos(a), 22 + 6.2 * math.sin(a), r=0.6, color="#a8241a", forma="circulo")
    # B que toca antígeno
    b_cel(ax, 44, 22, r=3.0, n_bcr=4)
    antigeno(ax, 45.5, 26.8, r=0.7)
    b_cel(ax, 72, 17, r=3.0, n_bcr=4)
    # notas
    nota(ax, 2, 36, 1, "PEQUEÑOS (< ~70 kDa)\npasan del seno al folículo\npor conductos o difundiendo", ancho=27, apunta=(37.1, 33))
    nota(ax, 82, 49, 2, "GRANDES (bacterias,\ninmunocomplejos): los retiene\nel macrófago del seno y casi\nno los degrada", ancho=27, apunta=(62, 43))
    nota(ax, 82, 33, 3, "los entrega a la FDC, que\nlos guarda INTACTOS en el\nfolículo mucho tiempo", ancho=27, apunta=(67, 25))
    nota(ax, 2, 22, 4, "el BCR los reconoce en su\nforma NATIVA (3D): no hace\nfalta procesarlos", ancho=27, apunta=(44.5, 25.5))
    pie(ax, 56, 3, "Antígeno de los tejidos → linfa → ganglio.  Antígeno de la sangre → bazo (zona marginal).")
    return guardar(fig, OUT / "02_antigeno_ganglio.png")


# ───────────────────────────── 3. BCR + correceptor + TLR, y lo que cambia al activarse
def activacion_b():
    fig, ax = lienzo(112, 50)
    membrana_h(ax, 4, 66, 22)
    texto(ax, 5, 26, "fuera", fs=6, color=GRIS_OSC, ha="left", it=True)
    texto(ax, 5, 17.5, "dentro del B", fs=6, color=GRIS_OSC, ha="left", it=True)
    # antígeno multivalente con C3d
    ax.add_patch(FancyBboxPatch((14, 29.2), 30, 3.2, boxstyle="round,pad=0.3", fc=AG_CLARO, ec=AG, lw=1, zorder=5))
    texto(ax, 29, 30.8, "antígeno (con epítopos repetidos)", fs=5.8, color="#8a2416")
    # BCR x2
    for x in (18, 28):
        ax.plot([x - 0.9, x - 0.9], [13, 23], color=AC, lw=1.6, zorder=6)
        ax.plot([x + 0.9, x + 0.9], [13, 23], color=AC, lw=1.6, zorder=6)
        anticuerpo(ax, x, 23, s=1.2, ang=90, color=AC, lw=1.8)
        for xx in (x - 0.9, x + 0.9):
            ax.add_patch(Rectangle((xx - 0.45, 13.3), 0.9, 1.4, fc=AMARILLO, ec="#b68a10", lw=0.5, zorder=7))
    texto(ax, 23, 10.8, "Igα / Igβ  (ITAM)", fs=5.8, color=AC)
    # C3d + CR2-CD19-CD81
    ax.add_patch(Circle((40, 27.6), 1.3, fc="#9ccf8f", ec=VERDE, lw=0.8, zorder=7))
    texto(ax, 40, 27.6, "C3d", fs=4.8, bold=True, color="#1d5a31")
    ax.plot([40, 40], [23, 26.3], color=VERDE, lw=2.2, zorder=6)
    texto(ax, 41.5, 24.6, "CR2 (CD21)", fs=5.6, color=VERDE, ha="left")
    ax.add_patch(Rectangle((43, 14), 1.8, 9, fc="#b9e0c0", ec=VERDE, lw=0.8, zorder=6))
    texto(ax, 44, 11.8, "CD19", fs=5.6, color=VERDE)
    ax.add_patch(Rectangle((46.5, 19), 1.5, 4.5, fc="#e3f2e6", ec=VERDE, lw=0.7, zorder=6))
    texto(ax, 49.6, 25, "CD81", fs=5.2, color=VERDE, ha="left")
    # TLR
    ax.add_patch(FancyBboxPatch((57, 22), 2.4, 8, boxstyle="round,pad=0.3", fc="#f3dcf0", ec=MORADO, lw=0.9, zorder=6))
    ax.plot([58.2, 58.2], [14, 22], color=MORADO, lw=2, zorder=6)
    antigeno(ax, 58.2, 32.5, r=1.1, color=MORADO, forma="rombo")
    texto(ax, 61.5, 33, "PAMP", fs=5.6, color=MORADO, ha="left")
    texto(ax, 61.2, 26, "TLR", fs=6, bold=True, color=MORADO, ha="left")
    # señal
    flecha(ax, (23, 10), (34, 4), color=AC)
    flecha(ax, (44, 10.5), (36, 4.5), color=VERDE)
    flecha(ax, (58, 13), (38, 3.5), color=MORADO, curva=-0.15)
    caja(ax, 28, 0.5, 14, 3.2, "SEÑAL ↑↑", fc="#fff6d8", ec="#b68a10", fs=6.3, bold=True)
    nota(ax, 2, 49.5, 1, "el BCR da la ESPECIFICIDAD:\nsi el antígeno entrecruza varios\nBCR, Igα/Igβ mandan la señal", ancho=29, apunta=(18, 27.5), color=AC)
    nota(ax, 33, 49.5, 2, "si el antígeno lleva C3d, CR2 se\nune a la vez: CD19 AMPLIFICA\n→ baja el umbral de activación", ancho=30, apunta=(40, 29), color=VERDE)
    nota(ax, 65, 49.5, 3, "un TLR añade el \"contexto\nmicrobiano\" en paralelo", ancho=24, apunta=(58.3, 33.8), color=MORADO)
    # panel derecho: qué cambia
    caja(ax, 72, 2, 38, 37, fc="#f7f9fc", ec="#c5ccd8", lw=0.9)
    texto(ax, 91, 36.5, "AL ACTIVARSE, EL B SE PREPARA", fs=6.6, bold=True, color=B_BORDE)
    celula(ax, 91, 20, 5, B_CEL, B_BORDE, rotulo="B\nactivado", fs=6.3)
    items = [("SOBREVIVIR", "↑ Bcl-2 (antiapoptótica)", 77.5, 30.5),
             ("PRESENTAR", "↑ MHC-II y B7 (CD80/86)", 104.5, 30.5),
             ("ESCUCHAR", "↑ receptores de citocinas", 77.5, 9.5),
             ("MOVERSE", "↑ CCR7 → hacia la zona T", 104.5, 9.5)]
    for t, s, x, y in items:
        texto(ax, x, y + 1.6, t, fs=6, bold=True, color=B_BORDE)
        texto(ax, x, y - 1.2, s, fs=5.4)
        flecha(ax, (91 + (x - 91) * 0.32, 20 + (y - 20) * 0.38), (91 + (x - 91) * 0.55, 20 + (y - 20) * 0.62), color=B_BORDE, lw=0.9)
    return guardar(fig, OUT / "03_activacion_b.png")


# ───────────────────────────── 4. TI-1 frente a TI-2
def ti1_ti2():
    fig, ax = lienzo(112, 50)
    paneles = [(4, "TI-1 · BCR + TLR", "ej.: LPS (pared de bacterias)", MORADO),
               (41, "TI-1 a dosis ALTA", "la señal TLR domina", NARANJA),
               (78, "TI-2 · muchos BCR a la vez", "ej.: polisacárido de la cápsula", AZUL)]
    for x0, t, sub, c in paneles:
        caja(ax, x0, 7, 31, 39, fc="#fafbfd", ec=c, lw=1.0)
        titulo_panel(ax, x0 + 15.5, 43.8, t, color=c, fs=6.8)
        texto(ax, x0 + 15.5, 41.2, sub, fs=5.6, color=GRIS_OSC, it=True)
    # panel 1: un B con BCR que reconoce + TLR4
    celula(ax, 19.5, 22, 7, B_CEL, B_BORDE, rotulo="B\nespecífico", fs=6)
    anticuerpo(ax, 15, 27.5, s=0.9, ang=120, color=AC)
    ax.add_patch(FancyBboxPatch((23.3, 28.1), 1.6, 4, boxstyle="round,pad=0.2", fc="#f3dcf0", ec=MORADO, lw=0.8, zorder=6))
    ax.add_patch(FancyBboxPatch((10, 31.6), 16, 2.2, boxstyle="round,pad=0.3", fc=AG_CLARO, ec=AG, lw=0.8, zorder=5))
    texto(ax, 18, 32.7, "LPS", fs=5.8, bold=True, color="#8a2416")
    texto(ax, 28, 29.5, "TLR4", fs=5.6, color=MORADO, ha="left")
    remate(ax, 19.5, 10.5, "BCR + TLR: se activa\nsolo el clon específico", MORADO, fs=6.1)
    # panel 2: muchos B distintos activados (policlonal)
    cols = [B_BORDE, VERDE, NARANJA, MORADO, ROJO, "#2d8c86"]
    pos = [(48, 30), (56, 32), (64, 30), (50, 21), (58, 22), (66, 21)]
    for (x, y), c in zip(pos, cols):
        celula(ax, x, y, 3, "white", c)
        ax.add_patch(FancyBboxPatch((x + 2.1, y + 1.8), 1, 2, boxstyle="round,pad=0.1", fc="#f3dcf0", ec=MORADO, lw=0.6, zorder=6))
        chispa(ax, x - 1.6, y + 2.4, r=0.8)
    for xx in range(45, 70, 3):
        antigeno(ax, xx, 37.2, r=0.55, color=AG)
    remate(ax, 56.5, 10.5, "activación POLICLONAL\n(mitógeno): muchos B a la vez", NARANJA, fs=6.1)
    # panel 3: polisacárido repetido entrecruzando BCR
    celula(ax, 93.5, 19, 7, B_CEL, B_BORDE, rotulo="B", fs=7)
    ys = 32.5
    ax.plot([82, 105], [ys, ys], color=AG, lw=2.2, zorder=5)
    for i, xx in enumerate(range(84, 104, 4)):
        antigeno(ax, xx, ys, r=0.75, color=AG, forma="rombo")
        anticuerpo(ax, xx, 25.6 + (0.6 if xx in (88, 96) else 0), s=0.9, ang=90, color=AC)
    texto(ax, 93.5, 35.3, "el mismo epítopo muchas veces", fs=5.4, color="#8a2416", it=True)
    remate(ax, 93.5, 10.5, "entrecruzamiento masivo del\nBCR → IgM sin ayuda T", AZUL, fs=6.1)
    pie(ax, 56, 3, "Las dos dan una respuesta rápida, casi solo IgM, con poca maduración de la afinidad y poca memoria.")
    return guardar(fig, OUT / "04_ti1_ti2.png")


# ───────────────────────────── 5. Vacuna conjugada
def vacuna_conjugada():
    fig, ax = lienzo(112, 44)
    # conjugado
    def conjugado(x, y, s=1.0):
        ax.plot([x - 4 * s, x + 1 * s], [y, y], color=AG, lw=2.2 * s, zorder=6)
        for k in range(4):
            antigeno(ax, x - 3.5 * s + k * 1.4 * s, y, r=0.55 * s, color=AG, forma="rombo")
        ax.add_patch(Ellipse((x + 2.8 * s, y), 3.6 * s, 2.6 * s, fc="#9ccf8f", ec=VERDE, lw=0.9, zorder=6))
    leyenda(ax, 4, 41.5, [("ag", AG, None, "polisacárido (lo que queremos)"), ("caja", "#9ccf8f", VERDE, "proteína transportadora"),
                          ("cel", B_CEL, B_BORDE, "linfocito B"), ("cel", T_CEL, T_BORDE, "T helper")])
    celula(ax, 38, 18, 10, B_CEL, B_BORDE)
    texto(ax, 34, 13, "B", fs=10, bold=True, color=B_BORDE)
    conjugado(30, 31, 1.0)
    anticuerpo(ax, 29, 26.8, s=0.8, ang=95, color=AC)
    # endosoma
    ax.add_patch(Circle((40, 20), 3, fc="#fdeee6", ec=NARANJA, lw=0.8, zorder=4))
    ax.add_patch(Ellipse((40.6, 20.3), 2.0, 1.4, fc="#9ccf8f", ec=VERDE, lw=0.6, zorder=5))
    flecha(ax, (31, 27), (38, 22.5), color=GRIS_OSC, lw=0.9, curva=0.2)
    # MHC II con péptido proteico
    ax.plot([46.5, 48.5], [15, 15], color=TINTA, lw=0)
    ax.add_patch(Polygon([(47, 11), (48.2, 11), (48.4, 14), (47.8, 14.6), (46.8, 14.6)], fc="#cfd5df", ec=GRIS_OSC, lw=0.8, zorder=6))
    ax.add_patch(Polygon([(49.0, 11), (50.2, 11), (50.4, 14.6), (49.4, 14.6), (48.8, 14)], fc="#cfd5df", ec=GRIS_OSC, lw=0.8, zorder=6))
    ax.add_patch(Rectangle((47.6, 14.4), 2.0, 0.8, fc=VERDE, ec="none", zorder=7))
    texto(ax, 45.8, 12.5, "MHC-II", fs=5.6, color=GRIS_OSC, ha="right")
    # T helper
    celula(ax, 59.5, 16, 7, T_CEL, T_BORDE)
    texto(ax, 61, 16, "T\nhelper", fs=7, bold=True, color=T_BORDE)
    ax.add_patch(Rectangle((50.4, 14.6), 2.4, 1.2, fc=T_BORDE, ec="none", zorder=7))
    texto(ax, 52.5, 18.2, "TCR", fs=5.4, color=T_BORDE)
    flecha(ax, (54, 9.8), (48.5, 8.6), color=ROJO, lw=1.3)
    texto(ax, 55, 6.6, "CD40L + citocinas", fs=5.8, bold=True, color=ROJO, ha="left")
    nota(ax, 2, 30, 1, "el BCR reconoce el\nPOLISACÁRIDO del\nconjugado", ancho=20, apunta=(27, 30.5))
    nota(ax, 2, 18, 2, "el B se traga el conjugado\nentero y trocea la\nPROTEÍNA", ancho=22, apunta=(38, 20))
    nota(ax, 72, 36, 3, "presenta un péptido de la\nproteína en MHC-II al T helper", ancho=27, apunta=(49, 15.2))
    nota(ax, 72, 25, 4, "el T le da CD40L y citocinas:\nayuda que un polisacárido\nsolo nunca conseguiría", ancho=27, apunta=(56, 7.5))
    caja(ax, 76, 4, 32, 9, fc="#e8f5ec", ec=VERDE, lw=1)
    texto(ax, 92, 8.5, "RESULTADO: respuesta T-dependiente\nfrente al polisacárido → anticuerpos\nde más calidad y MEMORIA", fs=5.9, color="#1d5a31")
    return guardar(fig, OUT / "05_vacuna_conjugada.png")


# ───────────────────────────── 6. Encuentro T-B y bifurcación
def encuentro_tb():
    fig, ax = lienzo(112, 56)
    # folículo y zona T
    ax.add_patch(Ellipse((28, 30), 40, 34, fc="#eef3fb", ec=B_BORDE, lw=1, ls="--", zorder=1))
    ax.add_patch(Ellipse((70, 30), 40, 34, fc="#eef8f0", ec=T_BORDE, lw=1, ls="--", zorder=1))
    texto(ax, 18, 45, "FOLÍCULO (zona B)\nquimiocina CXCL13", fs=6.2, bold=True, color=B_BORDE)
    texto(ax, 82, 45, "ZONA T\nquimiocinas CCL19 / CCL21", fs=6.2, bold=True, color=T_BORDE)
    ax.plot([49, 49], [14, 46], color=GRIS_OSC, lw=1, ls=":", zorder=1.5)
    texto(ax, 49, 12, "frontera T–B", fs=6, color=GRIS_OSC, it=True)
    # B: del centro al borde
    b_cel(ax, 22, 28, r=3, n_bcr=4)
    antigeno(ax, 23.5, 33, r=0.7)
    flecha(ax, (26, 28), (40, 30), color=B_BORDE, lw=1.4)
    b_cel(ax, 44.5, 30, r=3, n_bcr=4)
    texto(ax, 31, 25, "CCR7 ↑\nCXCR5 ↓", fs=5.8, color=B_BORDE, bold=True)
    # T: del centro al borde
    celula(ax, 77, 28, 3, T_CEL, T_BORDE, rotulo="T", fs=7)
    flecha(ax, (73.5, 28), (58.5, 30), color=T_BORDE, lw=1.4)
    celula(ax, 54.5, 30, 3, T_CEL, T_BORDE, rotulo="T", fs=7)
    texto(ax, 67, 25, "CXCR5 ↑\nCCR7 ↓", fs=5.8, color=T_BORDE, bold=True)
    # interacción
    ax.plot([47.5, 51.5], [31, 31], color=ROJO, lw=2, zorder=9)
    ax.plot([47.5, 51.5], [29, 29], color=TINTA, lw=1.5, zorder=9)
    texto(ax, 49.5, 34.8, "CD40L→CD40\n+ citocinas", fs=5.4, color=ROJO, bold=True)
    texto(ax, 49.5, 25.6, "TCR ⟷ péptido:MHC-II", fs=5, color=TINTA)
    nota(ax, 2, 55, 1, "el B activado presenta péptido:MHC-II\ny sube CCR7: sale hacia la zona T", ancho=36, apunta=(31, 29), color=B_BORDE)
    nota(ax, 74, 55, 2, "el T CD4 activado sube CXCR5\n(programa TFH): va hacia el folículo", ancho=36, apunta=(66, 29.3), color=T_BORDE)
    nota(ax, 38, 55, 3, "dos clones raros se encuentran\nen la frontera: COOPERACIÓN", ancho=33, apunta=(49.5, 32))
    # bifurcación
    flecha(ax, (47, 15.5), (30, 8), color=NARANJA, lw=1.4, curva=-0.1)
    flecha(ax, (52, 15.5), (69, 8), color=AZUL, lw=1.4, curva=0.1)
    caja(ax, 4, 0.8, 37, 7, fc="#fdeee6", ec=NARANJA)
    texto(ax, 22.5, 4.3, "FOCO EXTRAFOLICULAR: plasmablastos de vida\ncorta → anticuerpo temprano (sobre todo IgM)", fs=5.8, color="#7d3c0a")
    caja(ax, 58, 0.8, 37, 7, fc="#eef3fb", ec=AZUL)
    texto(ax, 76.5, 4.3, "VUELTA AL FOLÍCULO → CENTRO GERMINAL\n(~4-7 días): isotipo + afinidad + memoria", fs=5.8, color="#1f4a8a")
    return guardar(fig, OUT / "06_encuentro_tb.png")


# ───────────────────────────── 7. Centro germinal
def centro_germinal():
    fig, ax = lienzo(112, 62)
    cx, cy, R = 50, 30, 23
    ax.add_patch(Wedge((cx, cy), R, 90, 270, fc=FONDO_ZONA_OSC, ec="none", zorder=1))
    ax.add_patch(Wedge((cx, cy), R, -90, 90, fc=FONDO_ZONA_CLARA, ec="none", zorder=1))
    ax.add_patch(Circle((cx, cy), R, fc="none", ec=AZUL, lw=1.2, zorder=1.2))
    texto(ax, cx - 12, cy + R + 2, "ZONA OSCURA · GENERAR", fs=7, bold=True, color="#2a3f6b")
    texto(ax, cx + 12, cy + R + 2, "ZONA CLARA · SELECCIONAR", fs=7, bold=True, color=AZUL)
    # zona oscura: centroblastos dividiéndose, con mutaciones (chispas AID)
    for (dx, dy) in [(-15, 10), (-9, 14), (-17, 1), (-11, 4), (-15, -8), (-8, -6), (-11, -15)]:
        celula(ax, cx + dx, cy + dy, 2.4, B_CEL, B_BORDE, nucleo_r=0.6)
    for (dx, dy) in [(-11, 4), (-8, -6), (-9, 14)]:
        chispa(ax, cx + dx + 1.6, cy + dy + 1.6, r=0.8)
    # par en división
    ax.add_patch(Ellipse((cx - 4, cy + 9), 4.4, 2.6, fc=B_CEL, ec=B_BORDE, lw=1, zorder=3))
    ax.plot([cx - 4, cx - 4], [cy + 7.8, cy + 10.2], color=B_BORDE, lw=0.8, zorder=3.5)
    texto(ax, cx - 4, cy + 12, "÷", fs=8, bold=True, color=B_BORDE)
    # zona clara: FDC con antígeno, centrocitos, TFH
    fx, fy = cx + 11, cy + 4
    ax.add_patch(Circle((fx, fy), 2, fc=FDC, ec=FDC_BORDE, lw=1.1, zorder=3))
    for t in range(0, 360, 40):
        a = math.radians(t)
        ax.plot([fx + 2 * math.cos(a), fx + 5.5 * math.cos(a)], [fy + 2 * math.sin(a), fy + 5.5 * math.sin(a)], color=FDC_BORDE, lw=1.2, zorder=2.9)
        antigeno(ax, fx + 5.7 * math.cos(a), fy + 5.7 * math.sin(a), r=0.55)
    texto(ax, fx, fy, "FDC", fs=5, bold=True, color=FDC_BORDE)
    # centrocito bueno (BCR encaja) y malo
    b_cel(ax, cx + 4, cy + 13, r=2.6, n_bcr=4)
    b_cel(ax, cx + 19, cy + 13, r=2.6, n_bcr=3, color="#9fb3d6")
    cruz(ax, cx + 19, cy + 13, r=1.6)
    texto(ax, cx + 19, cy + 17.8, "apoptosis", fs=5.4, color=ROJO, bold=True)
    celula(ax, cx + 13, cy - 9, 3, T_CEL, T_BORDE, rotulo="TFH", fs=5.6)
    b_cel(ax, cx + 5, cy - 8, r=2.6, n_bcr=4)
    ax.plot([cx + 7.4, cx + 10.2], [cy - 8.3, cy - 8.6], color=ROJO, lw=1.8, zorder=9)
    texto(ax, cx + 9, cy - 14.5, "CD40L + IL-21", fs=5.4, color=ROJO, bold=True)
    # ciclo
    flecha(ax, (cx - 3, cy + 18), (cx + 3, cy + 18), color=TINTA, lw=1.5, curva=-0.35)
    texto(ax, cx, cy + 20.5, "CXCR4↓ CXCR5↑", fs=5.2, color=TINTA)
    flecha(ax, (cx + 3, cy - 18), (cx - 3, cy - 18), color=TINTA, lw=1.5, curva=-0.35)
    texto(ax, cx, cy - 20.8, "vuelven a mutar", fs=5.2, color=TINTA)
    # salidas
    flecha(ax, (cx + R, cy - 4), (cx + R + 8, cy - 1), color=PLASM_BORDE, lw=1.4)
    plasmatica(ax, cx + R + 13, cy - 1, r=2.7)
    texto(ax, cx + R + 13, cy - 7, "plasmática\nde larga vida", fs=5.8, color=PLASM_BORDE, bold=True)
    flecha(ax, (cx + R - 2, cy - 12), (cx + R + 8, cy - 15), color=MEM_BORDE, lw=1.4)
    celula(ax, cx + R + 12, cy - 16, 2.7, MEM, MEM_BORDE, rotulo="M", fs=7)
    texto(ax, cx + R + 12, cy - 21.5, "B memoria", fs=5.8, color=MEM_BORDE, bold=True)
    # notas
    nota(ax, 1, 60, 1, "CENTROBLASTOS: proliferan\nmuchísimo (CXCR4 los retiene\naquí, atraídos por CXCL12)", ancho=27, apunta=(cx - 15, cy + 10))
    nota(ax, 1, 21, 2, "AID muta las regiones V\n(SHM): cada hija tiene un\nBCR algo distinto", ancho=25, apunta=(cx - 9.4, cy + 5.6))
    nota(ax, 84, 60, 3, "CENTROCITOS: recuperan el\nBCR y compiten por el\nantígeno de las FDC", ancho=27, apunta=(cx + 6, cy + 15))
    nota(ax, 84, 44, 4, "el que capta mucho antígeno\nlo presenta al TFH y recibe\nayuda; el que no, muere", ancho=27, apunta=(cx + 15.5, cy - 8))
    return guardar(fig, OUT / "07_centro_germinal.png")


# ───────────────────────────── 8. SHM y maduración de afinidad
def maduracion_afinidad():
    fig, ax = lienzo(112, 60)
    # izquierda: AID en ADN
    caja(ax, 2, 31, 50, 27, fc="#fafbfd", ec="#c5ccd8")
    titulo_panel(ax, 27, 55.8, "HIPERMUTACIÓN SOMÁTICA (SHM): GENERA VARIANTES", color=B_BORDE, fs=6.5)
    # gen reordenado
    segs = [("V", 6, 22, "#9cc0ef"), ("D", 22, 26, "#c7b2ea"), ("J", 26, 30, "#f0c38f"), ("Cμ", 33, 47, "#d3d7df")]
    for s, a, b, c in segs:
        ax.add_patch(Rectangle((a, 44), b - a, 3.4, fc=c, ec=GRIS_OSC, lw=0.7, zorder=4))
        texto(ax, (a + b) / 2, 45.7, s, fs=6.3, bold=True)
    for xx in (9, 13, 17.5, 23.5, 27.5):
        chispa(ax, xx, 49.2, r=0.75, color=AMARILLO)
    texto(ax, 18, 52.4, "mutaciones puntuales (sobre todo en las CDR)", fs=5.6, color="#8a6a08")
    texto(ax, 40, 50, "la región C no cambia", fs=5.4, color=GRIS_OSC, it=True)
    # pasos C→U
    xs = [7, 20, 34]
    labels = [("C", "G"), ("U", "G"), ("T / otra", "A")]
    for i, (x, (a, b)) in enumerate(zip(xs, labels)):
        caja(ax, x - 1, 34, 10, 6.5, fc="white", ec=GRIS_OSC, fs=6)
        texto(ax, x + 4, 38.8, a, fs=7, bold=True, color=ROJO if i else TINTA)
        texto(ax, x + 4, 35.6, b, fs=7, bold=True)
        if i < 2:
            flecha(ax, (x + 9.5, 37.2), (xs[i + 1] - 1.5, 37.2), color=TINTA, lw=1)
    texto(ax, 16.4, 41.8, "AID", fs=6, bold=True, color=ROJO)
    texto(ax, 30.5, 41.8, "reparación\npropensa a error", fs=5.2, color=TINTA)
    texto(ax, 48.5, 37.2, "→ BCR\nnuevo", fs=5.8, bold=True, color=B_BORDE)
    # derecha: competencia (dos B)
    caja(ax, 56, 31, 54, 27, fc="#fafbfd", ec="#c5ccd8")
    titulo_panel(ax, 83, 55.8, "ZONA CLARA: LA AFINIDAD SE CONVIERTE EN SUPERVIVENCIA", color=AZUL, fs=6.5)
    for row, (y, ok) in enumerate([(47, True), (37, False)]):
        b_cel(ax, 63, y, r=3, n_bcr=4, color=AC if ok else "#9fb3d6")
        n = 5 if ok else 1
        for k in range(n):
            antigeno(ax, 61 + k * 1.1, y + 4.6, r=0.55)
        flecha(ax, (67, y), (73, y), lw=1)
        texto(ax, 79, y + 1.3, "mucho\npéptido:MHC-II" if ok else "poco\npéptido:MHC-II", fs=5.4)
        flecha(ax, (85, y), (90, y), lw=1)
        celula(ax, 93, y, 2.3, T_CEL, T_BORDE, rotulo="TFH", fs=4.6)
        flecha(ax, (96, y), (100, y), lw=1)
        if ok:
            texto(ax, 105, y, "sobrevive\ny prolifera", fs=5.8, bold=True, color=VERDE)
        else:
            texto(ax, 105, y, "sin ayuda\n→ apoptosis", fs=5.8, bold=True, color=ROJO)
    texto(ax, 63, 42.6, "BCR que encaja bien", fs=5.3, color=AC)
    texto(ax, 63, 32.6, "BCR peor", fs=5.3, color="#6a7fa6")
    # abajo: gráfica de afinidad por rondas
    ax.add_patch(Rectangle((10, 6), 64, 20, fc="white", ec="none", zorder=1))
    ax.plot([12, 12, 72], [24, 7, 7], color=TINTA, lw=1, zorder=5)
    texto(ax, 42, 4.5, "afinidad del BCR  →", fs=5.8)
    texto(ax, 7.5, 15.5, "nº de\nclones", fs=5.4)
    import numpy as np
    xsx = np.linspace(14, 70, 300)
    for k, (mu, c, lab) in enumerate([(24, "#9fb3d6", "1.ª"), (40, "#5f86c6", "3.ª"), (58, AC, "6.ª")]):
        ysx = 7 + 15 * np.exp(-((xsx - mu) / 6.5) ** 2)
        ax.plot(xsx, ysx, color=c, lw=1.6, zorder=6)
        texto(ax, mu, 23.6, lab + " ronda", fs=5.4, color=c, bold=True)
    nota(ax, 78, 25, None, "Cada ronda (mutar en la zona oscura\n→ competir en la clara) desplaza la\npoblación hacia MÁS afinidad:\neso es la MADURACIÓN DE LA AFINIDAD.\n\nAID solo crea variantes; la afinidad\nla da la selección.", ancho=32, fs=5.9)
    return guardar(fig, OUT / "08_maduracion_afinidad.png")


# ───────────────────────────── 9. Cambio de isotipo
def cambio_isotipo():
    fig, ax = lienzo(112, 62)
    genes = [("VDJ", 4, 13, "#9cc0ef"), ("Sμ", 14, 17, "#ffffff"), ("Cμ", 17, 22, "#d6c6f0"), ("Cδ", 23, 27, "#e3dbf3"),
             ("Sγ", 29, 32, "#ffffff"), ("Cγ", 32, 37, "#bfe3c5"), ("Sε", 39, 42, "#ffffff"), ("Cε", 42, 47, "#f8c9b9"),
             ("Sα", 49, 52, "#ffffff"), ("Cα", 52, 57, "#f6e3a6")]

    def locus(y, quitar=None, x0=0):
        ax.plot([2 + x0, 60 + x0], [y + 1.6, y + 1.6], color=GRIS_OSC, lw=1, zorder=2)
        for s, a, b, c in genes:
            if quitar and quitar[0] <= a < quitar[1]:
                continue
            esS = s.startswith("S")
            ax.add_patch(Rectangle((a + x0, y + (0.6 if esS else 0)), b - a, 3.2 - (1.2 if esS else 0),
                                   fc=c, ec=GRIS_OSC, lw=0.7, zorder=3, hatch="////" if esS else None))
            texto(ax, (a + b) / 2 + x0, y + 1.6, s, fs=5.6, bold=not esS)

    # fila 1
    texto(ax, 2, 59, "1", fs=0.1)
    num(ax, 3, 58.5, 1)
    texto(ax, 6, 58.5, "Locus de la cadena pesada de un B que hace IgM. Cada gen C lleva delante una región S (switch, rayada).", fs=6, ha="left")
    locus(51)
    nota(ax, 64, 56, None, "El TFH (CD40L) y la citocina del\nambiente abren UNA región S:\nse transcribe → lazo de ADN suelto", ancho=34, fs=5.8, apunta=(40.5, 53.5))
    # fila 2: AID corta Sμ y Sε
    num(ax, 3, 45.5, 2)
    texto(ax, 6, 45.5, "AID ataca las dos regiones S → roturas de doble cadena en Sμ y en Sε (aquí, cambio a IgE).", fs=6, ha="left")
    locus(38)
    for xx in (15.5, 40.5):
        ax.plot([xx - 0.6, xx + 0.6], [37, 43], color=ROJO, lw=2, zorder=9)
        chispa(ax, xx, 44, r=0.8)
    # fila 3: bucle y escisión
    num(ax, 3, 32.5, 3)
    texto(ax, 6, 32.5, "Sμ y Sε se juntan y se unen (NHEJ): el ADN de en medio sale como un círculo y se pierde.", fs=6, ha="left")
    ax.plot([2, 15.5], [22.6, 22.6], color=GRIS_OSC, lw=1, zorder=2)
    for s, a, b, c in genes[:2]:
        ax.add_patch(Rectangle((a, 21 + (0.6 if s.startswith("S") else 0)), min(b, 15.5) - a, 3.2 - (1.2 if s.startswith("S") else 0), fc=c, ec=GRIS_OSC, lw=0.7, zorder=3, hatch="////" if s.startswith("S") else None))
        texto(ax, (a + min(b, 15.5)) / 2, 22.6, s, fs=5.6, bold=not s.startswith("S"))
    ax.plot([16.5, 60], [22.6, 22.6], color=GRIS_OSC, lw=1, zorder=2)
    for s, a, b, c in genes[6:]:
        ax.add_patch(Rectangle((a - 23.5, 21 + (0.6 if s.startswith("S") else 0)), b - a, 3.2 - (1.2 if s.startswith("S") else 0), fc=c, ec=GRIS_OSC, lw=0.7, zorder=3, hatch="////" if s.startswith("S") else None))
        texto(ax, (a + b) / 2 - 23.5, 22.6, s, fs=5.6, bold=not s.startswith("S"))
    # círculo con lo que se pierde
    ax.add_patch(Circle((46, 25.5), 5.3, fc="none", ec=GRIS_OSC, lw=1.1, ls="--", zorder=2))
    for k, (s, c) in enumerate([("Cμ", "#d6c6f0"), ("Cδ", "#e3dbf3"), ("Cγ", "#bfe3c5")]):
        t = math.radians(120 - k * 60)
        caja(ax, 46 + 4.1 * math.cos(t) - 1.7, 25.5 + 4.1 * math.sin(t) - 1.0, 3.4, 2.0, s, fc=c, ec=GRIS_OSC, fs=5)
    texto(ax, 46, 25.5, "se\npierde", fs=5.4, color=GRIS_OSC, it=True)
    flecha(ax, (36, 25), (40.2, 25.2), color=GRIS_OSC, lw=0.9)
    # fila 4: resultado
    num(ax, 3, 15, 4)
    texto(ax, 6, 15, "Resultado: el MISMO VDJ queda pegado a Cε.", fs=6, ha="left", bold=True)
    ax.plot([2, 32], [8.6, 8.6], color=GRIS_OSC, lw=1, zorder=2)
    for s, a, b, c in [("VDJ", 4, 13, "#9cc0ef"), ("Sμ/Sε", 14, 19, "#ffffff"), ("Cε", 19, 24, "#f8c9b9"), ("Sα", 26, 29, "#ffffff"), ("Cα", 29, 34, "#f6e3a6")]:
        ax.add_patch(Rectangle((a, 7 + (0.6 if s.startswith("S") else 0)), b - a, 3.2 - (1.2 if s.startswith("S") else 0), fc=c, ec=GRIS_OSC, lw=0.7, zorder=3, hatch="////" if s.startswith("S") else None))
        texto(ax, (a + b) / 2, 8.6, s, fs=5.4, bold=not s.startswith("S"))
    flecha(ax, (36, 8.6), (44, 8.6))
    # anticuerpos antes/después
    anticuerpo(ax, 50, 4.5, s=1.4, ang=90, color=AC, brazo_color=AC)
    ax.plot([50, 50], [4.5, 7.5], color="#d6c6f0", lw=3.2, zorder=5.5)
    texto(ax, 50, 1.7, "antes: IgM", fs=5.6, color=PLASM_BORDE)
    anticuerpo(ax, 60, 4.5, s=1.4, ang=90, color=AC, brazo_color=AC)
    ax.plot([60, 60], [4.5, 7.5], color="#e8826a", lw=3.2, zorder=5.5)
    texto(ax, 60, 1.7, "después: IgE", fs=5.6, color=ROJO)
    nota(ax, 70, 30, None, "MISMO VDJ → MISMA especificidad\n(reconoce el mismo antígeno)\n\nNUEVA región C → NUEVA función\n(otros receptores Fc, complemento,\ndónde va el anticuerpo)\n\nEs IRREVERSIBLE: lo que sale en\nel círculo ya no se puede usar.", ancho=38, fs=6)
    caja(ax, 70, 1.5, 38, 9, fc="#fff1f1", ec=ROJO, lw=0.9)
    texto(ax, 89, 6, "Sin CD40L (o sin CD40) no hay cambio:\nSÍNDROME DE HIPER-IgM\n(mucha IgM, casi nada de IgG, IgA, IgE)", fs=5.8, color="#8a1f12")
    return guardar(fig, OUT / "09_cambio_isotipo.png")


# ───────────────────────────── 10. Diferenciación plasmática y forma secretada
def plasmatica_y_secrecion():
    fig, ax = lienzo(112, 62)
    # cascada arriba
    titulo_panel(ax, 56, 60, "DE B DE CENTRO GERMINAL A FÁBRICA DE ANTICUERPOS", color=PLASM_BORDE, fs=7)
    b_cel(ax, 10, 46, r=4.2, n_bcr=5, rot="B del\nCG")
    texto(ax, 10, 38.5, "BCL-6 · PAX5\n(proliferar, mutar,\nseguir siendo B)", fs=5.5, color=B_BORDE)
    pasos = [("IRF4 ↑", 30), ("BLIMP-1 ↑", 47), ("XBP1 ↑", 64)]
    flecha(ax, (15, 46), (25, 46), lw=1.3)
    for i, (s, x) in enumerate(pasos):
        caja(ax, x - 5, 43.3, 10, 5.4, s, fc="#f4ecfb", ec=PLASM_BORDE, fs=6.3, bold=True, color=PLASM_BORDE)
        if i < 2:
            flecha(ax, (x + 5.3, 46), (pasos[i + 1][1] - 5.3, 46), lw=1.3)
    flecha(ax, (69.5, 46), (80, 46), lw=1.3)
    plasmatica(ax, 89, 46, r=4.6)
    texto(ax, 89, 37.5, "célula plasmática:\nmucho RE y Golgi", fs=5.8, color=PLASM_BORDE, bold=True)
    ax.plot([47, 47], [43, 39.5], color=ROJO, lw=1)
    ax.plot([45.5, 48.5], [39.5, 39.5], color=ROJO, lw=1.5)
    texto(ax, 47, 37.2, "reprime BCL-6 y PAX5:\napaga proliferar, mutar\ny cambiar de isotipo", fs=5.3, color=ROJO)
    texto(ax, 64, 39.3, "construye la maquinaria\nde secreción", fs=5.3, color=PLASM_BORDE)
    nota(ax, 79, 35, None, "CXCR4 ↑ → se va a la médula ósea y vive años", fs=5.3)
    # abajo: membrana vs secretada
    ax.plot([2, 110], [31, 31], color="#d3d7df", lw=0.8)
    titulo_panel(ax, 56, 29, "MISMA Ig: DE RECEPTOR DE MEMBRANA A ANTICUERPO SECRETADO (se decide en el ARN)", color=AC, fs=6.6)
    exones = [("VDJ", 4, 13, "#9cc0ef"), ("Cμ1", 14, 18, "#d6c6f0"), ("Cμ2", 18.5, 22.5, "#d6c6f0"),
              ("Cμ3", 23, 27, "#d6c6f0"), ("Cμ4", 27.5, 31.5, "#d6c6f0"), ("S", 32, 33.5, "#fbe5a5"),
              ("M1", 37, 40, "#f4b6a6"), ("M2", 40.5, 43.5, "#f4b6a6")]
    ax.plot([3, 46], [22.6, 22.6], color=GRIS_OSC, lw=1)
    for s, a, b, c in exones:
        ax.add_patch(Rectangle((a, 21), b - a, 3.2, fc=c, ec=GRIS_OSC, lw=0.7, zorder=3))
        texto(ax, (a + b) / 2, 22.6, s, fs=5.2, bold=True)
    texto(ax, 34, 26, "poli-A\nproximal", fs=5, color=PLASM_BORDE)
    ax.plot([34.5, 34.5], [24.3, 25], color=PLASM_BORDE, lw=1)
    texto(ax, 45, 26, "poli-A\ndistal", fs=5, color=B_BORDE)
    ax.plot([44.6, 44.6], [24.3, 25], color=B_BORDE, lw=1)
    texto(ax, 24, 18.6, "pre-ARNm (el ADN es el mismo)", fs=5.4, color=GRIS_OSC, it=True)
    # dos salidas
    flecha(ax, (46, 22), (56, 15), color=B_BORDE, lw=1.2)
    flecha(ax, (46, 21), (56, 5.5), color=PLASM_BORDE, lw=1.2)
    membrana_h(ax, 58, 76, 14.5)
    anticuerpo(ax, 67, 14.5, s=1.3, ang=90, color=AC)
    ax.plot([67, 67], [14.5, 11.6], color="#f08a74", lw=2.5, zorder=6)
    texto(ax, 79, 16, "B en reposo: incluye M1/M2\n→ cola hidrofóbica\n→ BCR anclado", fs=5.6, ha="left", color=B_BORDE)
    anticuerpo(ax, 67, 4, s=1.3, ang=90, color=AC)
    for dx, dy in [(-6, 2), (5, 3.5)]:
        anticuerpo(ax, 67 + dx, 4 + dy, s=0.7, ang=90, color=AC, lw=1.1)
    texto(ax, 79, 5, "plasmática: corta antes de M1/M2\n→ cola hidrófila\n→ anticuerpo SECRETADO", fs=5.6, ha="left", color=PLASM_BORDE)
    caja(ax, 3, 2, 40, 9, fc="#fff6d8", ec="#b68a10")
    texto(ax, 23, 6.5, "NO es cambio de isotipo: no cambian el VDJ,\nla especificidad ni la clase; solo el final\nde la cadena pesada y su destino.", fs=5.6, color="#6b5206")
    return guardar(fig, OUT / "10_plasmatica_secrecion.png")


# ───────────────────────────── 11. Respuesta primaria y secundaria
def memoria():
    import numpy as np
    fig, ax = lienzo(112, 52)
    x0, y0, W, H = 12, 8, 70, 38
    ax.plot([x0, x0, x0 + W], [y0 + H, y0, y0], color=TINTA, lw=1.1, zorder=5)
    texto(ax, x0 - 6, y0 + H / 2, "anticuerpo\nen sangre\n(escala log)", fs=5.6)
    texto(ax, x0 + W / 2, y0 - 4, "tiempo (días)  →", fs=6)
    t = np.linspace(0, 1, 400)

    def curva(t0, alto, ancho, sube):
        tt = np.clip((t - t0) / sube, 0, None)
        y = alto * (1 - np.exp(-tt * 3)) * np.exp(-np.clip(t - t0 - sube, 0, None) / ancho)
        return y

    X = x0 + t * W
    igm1 = curva(0.08, 9, 0.12, 0.1)
    igg1 = curva(0.12, 7, 0.18, 0.12)
    igm2 = curva(0.58, 9, 0.1, 0.06)
    igg2 = curva(0.57, 30, 0.6, 0.06)
    ax.plot(X, y0 + igm1, color=PLASM_BORDE, lw=1.6, zorder=6)
    ax.plot(X, y0 + igg1, color=AZUL, lw=1.6, zorder=6)
    ax.plot(X, y0 + igm2, color=PLASM_BORDE, lw=1.6, zorder=6)
    ax.plot(X, y0 + igg2, color=AZUL, lw=2.0, zorder=6)
    for tx, s in [(0.0, "1.ª dosis\n(antígeno)"), (0.55, "2.ª exposición\n(mismo antígeno)")]:
        xx = x0 + tx * W
        ax.annotate("", xy=(xx + 0.5, y0 + 0.5), xytext=(xx + 0.5, y0 + 7), arrowprops=dict(arrowstyle="-|>", color=AG, lw=1.3))
        texto(ax, xx + 2, y0 + 10, s, fs=5.6, color=AG, ha="left")
    leyenda(ax, x0 + 2, y0 + H + 2.5, [("linea", PLASM_BORDE, None, "IgM"), ("linea", AZUL, None, "IgG (cambiada de clase)")])
    texto(ax, x0 + 0.17 * W, y0 + 14, "RESPUESTA\nPRIMARIA", fs=6, bold=True, color=GRIS_OSC)
    texto(ax, x0 + 0.78 * W, y0 + H - 2, "RESPUESTA SECUNDARIA", fs=6, bold=True, color=AZUL)
    nota(ax, 85, 46, 1, "MENOS LATENCIA: los B\nmemoria ya existen y se\nreactivan enseguida", ancho=25, apunta=(x0 + 0.6 * W, y0 + 6))
    nota(ax, 85, 35, 2, "MÁS CANTIDAD: parte de\nun clon ya expandido", ancho=25, apunta=(x0 + 0.66 * W, y0 + 30))
    nota(ax, 85, 26, 3, "MÁS AFINIDAD: ya pasaron\nel centro germinal", ancho=25)
    nota(ax, 85, 17.5, 4, "MÁS IgG (y otros isotipos);\naunque también hay memoria IgM", ancho=25, apunta=(x0 + 0.8 * W, y0 + 24))
    nota(ax, 85, 7.5, None, "Memoria humoral = plasmáticas de\nlarga vida (anticuerpo basal) +\nB memoria (respuesta rápida)", ancho=25, fs=5.6)
    return guardar(fig, OUT / "11_memoria.png")


# ───────────────────────────── 12. Funciones efectoras
def funciones_efectoras():
    fig, ax = lienzo(112, 84)
    paneles = [(2, 44, "1 · NEUTRALIZACIÓN", "bloquear: basta el Fab", AZUL),
               (39, 44, "2 · OPSONIZACIÓN", "marcar para el fagocito (FcγR)", NARANJA),
               (76, 44, "3 · ADCC", "la NK mata a la célula marcada", NK_BORDE),
               (2, 3, "4 · COMPLEMENTO", "IgM / IgG activan la vía clásica", VERDE),
               (39, 3, "5 · IgE Y MASTOCITO", "armar primero, disparar después", MASTO_BORDE)]
    for x0, y0, t, s, c in paneles:
        caja(ax, x0, y0, 34, 37, fc="#fbfcfe", ec=c, lw=1.1)
        titulo_panel(ax, x0 + 17, y0 + 35, t, color=c, fs=7)
        texto(ax, x0 + 17, y0 + 32.4, s, fs=5.6, color=GRIS_OSC, it=True)
    # 1 neutralización: virus con Ac sin poder unirse a receptor de la célula
    membrana_h(ax, 4, 34, 50)
    texto(ax, 19, 47, "célula del epitelio", fs=5.4, color=GRIS_OSC, it=True)
    for xx in (11, 27):
        ax.add_patch(Rectangle((xx - 0.6, 50.8), 1.2, 3.2, fc="#c7cdd8", ec=GRIS_OSC, lw=0.6, zorder=4))
    for (vx, vy, okk) in [(12, 63, True), (26, 59, False)]:
        ax.add_patch(Circle((vx, vy), 2.6, fc="#f6c9c0", ec=AG, lw=1, zorder=5))
        for t in range(0, 360, 45):
            a = math.radians(t)
            ax.plot([vx + 2.6 * math.cos(a), vx + 3.4 * math.cos(a)], [vy + 2.6 * math.sin(a), vy + 3.4 * math.sin(a)], color=AG, lw=1, zorder=4.9)
        if okk:
            for a in (200, 270, 330):
                aa = math.radians(a)
                anticuerpo(ax, vx + 5.6 * math.cos(aa), vy + 5.6 * math.sin(aa), s=0.6, ang=a + 180, color=AC, lw=1.2)
    flecha(ax, (12, 56), (12, 54.5), color=ROJO, lw=1)
    cruz(ax, 12, 55.6, r=0.9, lw=1.6)
    flecha(ax, (25.5, 55.8), (26.5, 54.2), color=AG, lw=1)
    texto(ax, 12, 70, "con anticuerpo:\nno puede entrar", fs=5.4, color=AZUL, bold=True)
    texto(ax, 28, 66, "sin anticuerpo:\nentra", fs=5.4, color=AG)
    remate(ax, 19, 46.2 - 0.1, "", AZUL)
    # 2 opsonización
    cxo, cyo = 47, 56
    ax.add_patch(Ellipse((cxo + 12, cyo - 1), 18, 14, fc=MACRO, ec=MACRO_BORDE, lw=1.2, zorder=3))
    texto(ax, cxo + 15, cyo - 5, "macrófago", fs=5.6, bold=True, color=MACRO_BORDE)
    ax.add_patch(Ellipse((cxo + 1, cyo + 4), 6, 3.6, fc="#f6c9c0", ec=AG, lw=1, zorder=5))
    texto(ax, cxo + 1, cyo + 4, "bacteria", fs=4.6, color="#8a2416")
    for a in (-10, 20, 50, 160, 200):
        aa = math.radians(a)
        anticuerpo(ax, cxo + 1 + 3 * math.cos(aa) + 2.4 * math.cos(aa), cyo + 4 + 1.8 * math.sin(aa) + 2.4 * math.sin(aa), s=0.55, ang=a + 180, color=AC, lw=1.1)
    for yy in (cyo + 3, cyo + 6):
        ax.add_patch(Rectangle((cxo + 6.6, yy - 0.4), 1.6, 0.8, fc=NARANJA, ec="none", zorder=6))
    texto(ax, cxo + 10, cyo + 9, "FcγR", fs=5.4, color=NARANJA, bold=True)
    nota(ax, 40, 75, None, "Fab sujeta la bacteria; el Fc queda\nfuera → el fagocito lo agarra\ncon FcγR y se la come", ancho=32, fs=5.5)
    texto(ax, 56, 47, "(con C3b además, aún mejor)", fs=5.3, color=GRIS_OSC, it=True)
    # 3 ADCC
    celula(ax, 85, 58, 6, "#fde3dc", AG, nucleo=True)
    texto(ax, 83, 62.5, "célula\ninfectada /\ntumoral", fs=4.8, color="#8a2416")
    for a in (-30, 0, 30):
        aa = math.radians(a)
        anticuerpo(ax, 85 + 6 * math.cos(aa) + 2.6 * math.cos(aa), 58 + 6 * math.sin(aa) + 2.6 * math.sin(aa), s=0.6, ang=a + 180, color=AC, lw=1.2)
    celula(ax, 103, 58, 5, NK, NK_BORDE, rotulo="NK", fs=7)
    for a in (-30, 0, 30):
        aa = math.radians(a)
        ax.add_patch(Rectangle((103 - 5 * math.cos(aa) - 0.9, 58 + 5 * math.sin(aa) - 0.4), 1.8, 0.8, fc=NK_BORDE, ec="none", zorder=6))
    texto(ax, 101, 66, "CD16 (FcγRIII)", fs=5.3, color=NK_BORDE, bold=True)
    for k in range(4):
        ax.add_patch(Circle((97.5 - k * 0.2, 54 + k * 1.3), 0.5, fc=ROJO, ec="none", zorder=7))
    nota(ax, 77, 50.5, None, "varias IgG juntas agrupan CD16 → la NK\nsuelta perforina + granzimas → apoptosis", ancho=32, fs=5.4)
    # 4 complemento
    membrana_h(ax, 4, 34, 13)
    texto(ax, 19, 10, "membrana de la bacteria", fs=5.4, color=GRIS_OSC, it=True)
    for xx in (12, 16):
        anticuerpo(ax, xx, 18.6, s=0.75, ang=-90, color=AC, lw=1.3)
    ax.add_patch(Circle((14, 20.6), 1.8, fc="#bfe3c5", ec=VERDE, lw=1, zorder=7))
    texto(ax, 14, 20.6, "C1q", fs=4.8, bold=True, color="#1d5a31")
    flecha(ax, (16.5, 21.5), (22, 26.5), color=VERDE, lw=1)
    texto(ax, 27, 29, "C3b → opsoniza\nC3a, C5a → inflaman", fs=5.3, color=VERDE)
    ax.add_patch(Rectangle((25, 11), 4, 4.5, fc="#bfe3c5", ec=VERDE, lw=1, zorder=6))
    ax.add_patch(Rectangle((26.3, 11), 1.4, 4.5, fc="white", ec="none", zorder=6.5))
    texto(ax, 27, 18.5, "MAC (poro)\n→ lisis", fs=5.3, color=VERDE, bold=True)
    # 5 IgE-mastocito
    mx, my = 56, 15
    ax.add_patch(Ellipse((mx, my), 22, 15, fc=MASTO, ec=MASTO_BORDE, lw=1.2, zorder=3))
    for (gx, gy) in [(-6, -3), (-3, -5), (1, -4), (4, -2), (-5, 1), (6, -5)]:
        ax.add_patch(Circle((mx + gx, my + gy), 0.9, fc=MASTO_BORDE, alpha=0.55, ec="none", zorder=4))
    texto(ax, mx - 1, my + 1.5, "mastocito", fs=5.6, bold=True, color=MASTO_BORDE)
    for dx in (-3, 3):
        anticuerpo(ax, mx + dx, my + 7.3, s=0.8, ang=90, color="#d15b47", lw=1.3)
    antigeno(ax, mx, my + 12.8, r=1.6, color=AMARILLO)
    texto(ax, mx + 7.5, my + 13, "alérgeno /\nantígeno", fs=5, color="#8a6a08")
    texto(ax, mx - 9, my + 9.5, "IgE en\nFcεRI", fs=5.2, color="#d15b47", bold=True)
    for (gx, gy) in [(10, 2), (12, -1), (11.5, -4.5)]:
        ax.add_patch(Circle((mx + gx, my + gy), 0.7, fc=MASTO_BORDE, alpha=0.55, ec="none", zorder=4))
    texto(ax, mx + 13, my - 7.5, "histamina\n→ vasos ↑", fs=5.2, color=MASTO_BORDE, bold=True)
    # panel 6: resumen
    caja(ax, 76, 3, 34, 37, fc="#f7f9fc", ec="#c5ccd8", lw=1)
    titulo_panel(ax, 93, 38, "LA CLAVE", color=TINTA, fs=7)
    anticuerpo(ax, 93, 22, s=2.4, ang=90, color=AC, lw=2.4)
    texto(ax, 93, 34.5, "Fab: RECONOCE", fs=6.2, bold=True, color=AC)
    texto(ax, 93, 18.5, "Fc: RECLUTA", fs=6.2, bold=True, color=ROJO)
    ax.plot([93, 93], [22, 26.5], color=ROJO, lw=3, zorder=7)
    texto(ax, 93, 10, "mismo antígeno, distinta\nsalida según el isotipo (Fc)\ny las células que haya", fs=5.6)
    return guardar(fig, OUT / "12_funciones_efectoras.png")


TODOS = [vision_general, antigeno_ganglio, activacion_b, ti1_ti2, vacuna_conjugada, encuentro_tb,
         centro_germinal, maduracion_afinidad, cambio_isotipo, plasmatica_y_secrecion, memoria, funciones_efectoras]

if __name__ == "__main__":
    pedidos = sys.argv[1:]
    for f in TODOS:
        if not pedidos or f.__name__ in pedidos:
            print(f())
