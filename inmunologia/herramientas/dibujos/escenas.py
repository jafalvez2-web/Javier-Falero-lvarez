"""Piezas 3D reutilizables (todos los temas) sobre el motor realista.py.

Regla de Javier (2026-12-26): dibujos SIEMPRE en 3D y realistas, SIN leyendas: el nombre de cada cosa
va escrito encima o al lado con una línea fina que la señala (función rotulo)."""
import numpy as np
import matplotlib.patheffects as pe
from matplotlib.patches import Circle

from realista import Escena, pdb, orientar, hex2rgb, rot_x, rot_y, rot_z, Textura  # noqa: F401
from comun import TINTA

# ------------------------------------------------------------------ colores fijos (todos los temas)
COL = {
    "B": hex2rgb("#a9c8f2"), "T": hex2rgb("#93cf9f"), "plasma": hex2rgb("#c4aee3"),
    "memoria": hex2rgb("#f4d27a"), "fdc": hex2rgb("#f2b98a"), "macro": hex2rgb("#e7bf9c"),
    "nk": hex2rgb("#8fd3cc"), "masto": hex2rgb("#f3b6cc"), "ag": hex2rgb("#c8553d"),
    "ag_osc": hex2rgb("#8e2f1f"), "bcr_h": hex2rgb("#3f6fc4"), "bcr_l": hex2rgb("#9dbcf0"),
    "fc": hex2rgb("#e0842a"), "cabeza": hex2rgb("#f0d29a"), "cola": hex2rgb("#f7ead0"),
    "epitelio": hex2rgb("#f1cfb8"), "virus": hex2rgb("#d07a6a"), "bacteria": hex2rgb("#d9a066"),
    "mhc": hex2rgb("#e7c64a"), "tcr": hex2rgb("#3d9a5b"), "cd40": hex2rgb("#6c8ebf"),
    "cd40l": hex2rgb("#d35454"), "itam": hex2rgb("#f4d03f"), "infectada": hex2rgb("#f0b0a0"),
    "enterocito": hex2rgb("#f3d2bd"), "caliz": hex2rgb("#d9e4f2"), "mucina": hex2rgb("#bcd3ee"),
    "paneth": hex2rgb("#f0c2a8"), "gran_paneth": hex2rgb("#c0392b"), "celM": hex2rgb("#e9dcc3"),
    "dc": hex2rgb("#f2a65a"), "treg": hex2rgb("#e47c8a"), "th17": hex2rgb("#7fb2e5"),
    "iga": hex2rgb("#2f8f83"), "iga_l": hex2rgb("#8fd1c6"), "jota": hex2rgb("#f4d03f"),
    "sc": hex2rgb("#6ab04c"), "endotelio": hex2rgb("#e9a6a0"), "comensal": hex2rgb("#9cc76b"),
}


# ------------------------------------------------------------------ rótulos sin leyenda
def _halo(t, w=2.6, c="white"):
    t.set_path_effects([pe.withStroke(linewidth=w, foreground=c)])
    return t


def rotulo(ax, s, xy_txt, punta=None, color=TINTA, fs=6.3, ha="center", va="center", bold=True, it=False, z=40,
           halo="white"):
    """Nombre escrito junto al objeto; si se da 'punta', una línea fina lo señala (con un puntito)."""
    t = ax.text(xy_txt[0], xy_txt[1], s, fontsize=fs, color=color, ha=ha, va=va, zorder=z,
                fontweight="bold" if bold else "normal", style="italic" if it else "normal", linespacing=1.15)
    _halo(t, c=halo)
    if punta is not None:
        ax.plot([xy_txt[0], punta[0]], [xy_txt[1], punta[1]], color=color, lw=0.8, zorder=z - 1, alpha=0.85,
                solid_capstyle="round")
        ax.add_patch(Circle(punta, 0.38, fc=color, ec="white", lw=0.5, zorder=z - 1))
        t.set_bbox(dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.8))
    return t


def nombre(ax, s, xy, color=TINTA, fs=6.3, bold=True, it=False, z=40, ha="center", halo="white"):
    """Nombre escrito ENCIMA del objeto (con halo para que se lea)."""
    return rotulo(ax, s, xy, None, color=color, fs=fs, bold=bold, it=it, z=z, ha=ha, halo=halo)


class Lienzo:
    """Conversión entre píxeles de una imagen renderizada y coordenadas del eje."""

    def __init__(self, ext, W, H):
        self.ext, self.W, self.H = ext, W, H

    def __call__(self, x, y):
        e = self.ext
        return (e[0] + x / self.W * (e[1] - e[0]), e[3] - y / self.H * (e[3] - e[2]))


# ------------------------------------------------------------------ escena molecular (Å, membrana en y = 0)
class Mundo:
    def __init__(self, ancho_px, alto_px, escala, origen_px, incl=16):
        self.esc = Escena(ancho_px, alto_px)
        self.W, self.H = ancho_px, alto_px
        self.s = escala
        self.o = np.array(origen_px, float)
        self.V = rot_x(incl)

    def a_px(self, p):
        p = np.atleast_2d(np.asarray(p, float)) @ self.V.T
        out = np.empty_like(p)
        out[:, 0] = self.o[0] + p[:, 0] * self.s
        out[:, 1] = self.o[1] - p[:, 1] * self.s
        out[:, 2] = p[:, 2] * self.s
        return out

    def esferas(self, p, r, rgb, **kw):
        self.esc.esferas(self.a_px(p), np.asarray(r) * self.s, rgb, **kw)

    def molecula(self, xyz, cad, colores, pos, R=np.eye(3), radio=1.9, rgb=None):
        p = xyz @ np.asarray(R).T + np.asarray(pos, float)
        if rgb is None:
            rgb = np.array([colores.get(c, (0.7, 0.7, 0.7)) for c in cad])
        self.esferas(p, radio, rgb, obj=self.esc.nuevo_obj())
        return p

    def membrana(self, x0, x1, z0, z1, paso=8.0, semilla=0, frente=True, y=0.0, cabeza=None, cola=None):
        rng = np.random.default_rng(semilla)
        cabeza = COL["cabeza"] if cabeza is None else cabeza
        cola = COL["cola"] if cola is None else cola
        xs = np.arange(x0, x1, paso)
        zs = np.arange(z0, z1, paso)
        X, Z = np.meshgrid(xs, zs)
        for yy in (y + 19.0, y - 19.0):
            P = np.stack([X.ravel() + rng.normal(0, 1, X.size), yy + rng.normal(0, 1.0, X.size),
                          Z.ravel() + rng.normal(0, 1, X.size)], 1)
            self.esferas(P, 4.4, cabeza, brillo=0.15)
        if frente:
            for x in xs:
                for side in (1, -1):
                    for k in range(2):
                        xx = x + (k - 0.5) * 3.2
                        ys = y + np.linspace(14, 2, 6) * side
                        P = np.stack([xx + rng.normal(0, 0.6, 6), ys, np.full(6, z1 - 2.5)], 1)
                        self.esferas(P, 1.6, cola, brillo=0.05)

    def cadena_bolas(self, a, b, r, rgb, paso=None):
        a, b = np.asarray(a, float), np.asarray(b, float)
        n = max(2, int(np.linalg.norm(b - a) / (paso or r * 1.1)))
        self.esferas(np.linspace(a, b, n), r, rgb, obj=self.esc.nuevo_obj())

    def render(self, **kw):
        return self.esc.render(**kw)


def preparar(codigo, cadenas, abajo=None, R=np.eye(3), solo_ca=False):
    d = pdb(codigo, solo_ca=solo_ca)
    m = np.isin(d["cadena"], cadenas)
    xyz, cad = d["xyz"][m], d["cadena"][m]
    ab = None if abajo is None else abajo(d, m)
    p = orientar(xyz, ab) @ np.asarray(R).T
    return p, cad, d["residuo"][m]


# ------------------------------------------------------------------ anticuerpo IgG real (1IGT)
_igg = {}


def igg(ca=True):
    """IgG completa (PDB 1IGT) orientada como una Y: Fc hacia -y, Fab hacia +y, plano de la Y en xy.
    Devuelve (xyz Å, es_fc bool, es_ligera bool)."""
    if ca in _igg:
        return _igg[ca]
    d = pdb("1IGT", solo_ca=ca)
    m = np.isin(d["cadena"], ["A", "B", "C", "D"])
    xyz, cad, res = d["xyz"][m], d["cadena"][m], d["residuo"][m]
    pesada = np.isin(cad, ["B", "D"])
    fc = pesada & (res > 236)
    c = xyz - xyz.mean(0)
    eje = c[fc].mean(0) - c[~fc].mean(0)
    eje /= np.linalg.norm(eje)
    _, _, vt = np.linalg.svd(c - np.outer(c @ eje, eje), full_matrices=False)
    x = vt[0] - (vt[0] @ eje) * eje
    x /= np.linalg.norm(x)
    z = np.cross(x, -eje)
    R = np.array([x, -eje, z])
    p = c @ R.T
    _igg[ca] = (p, fc, ~pesada)
    return _igg[ca]


def igg_colores(fc, ligera, fab=None, colfc=None, colL=None):
    fab = COL["bcr_h"] if fab is None else fab
    colfc = COL["fc"] if colfc is None else colfc
    colL = COL["bcr_l"] if colL is None else colL
    rgb = np.tile(fab, (len(fc), 1))
    rgb[ligera] = colL
    rgb[fc] = colfc
    return rgb


def poner_igg(esc, centro_px, escala, ang=0, giro=0, fab=None, colfc=None, colL=None, ca=True, radio=None):
    """Coloca una IgG en una Escena (píxeles). ang = giro en el plano (grados, 0 = Y derecha, Fc abajo)."""
    p, fc, lig = igg(ca)
    R = rot_z(ang) @ rot_y(giro)
    q = p @ R.T * escala
    q[:, 1] *= -1
    q += np.asarray(centro_px, float)
    rgb = igg_colores(fc, lig, fab, colfc, colL)
    esc.esferas(q, (radio or (3.6 if ca else 1.9)) * escala, rgb, obj=esc.nuevo_obj())
    return q


# ------------------------------------------------------------------ células y partículas (píxeles)
def microvellosidades(esc, centro, R, color, n=None, semilla=0, largo=None, corte=None):
    """Microvellosidades finas por la superficie (tamaño casi fijo en píxeles, densidad según el área).
    corte: no las pone en el cuadrante cortado."""
    rng = np.random.default_rng(semilla)
    if n is None:
        n = int(min(1800, 0.06 * R ** 2))
    r = 1.6 + R * 0.009
    L = (largo * R) if largo else (5 + R * 0.04)
    v = rng.normal(size=(n, 3))
    v /= np.linalg.norm(v, axis=1)[:, None]
    v = v[v[:, 2] > -0.2]
    if corte:
        sx = 1 if "derecha" in corte else -1
        sy = -1 if "arriba" in corte else 1
        v = v[~((np.sign(v[:, 0]) == sx) & (np.sign(v[:, 1]) == sy) & (v[:, 2] > 0))]
    c = np.asarray(centro, float)
    P = np.concatenate([c + v * (R + L * t) for t in (0.0, 0.5, 1.0)])
    esc.esferas(P, r, np.clip(color * 1.04, 0, 1), obj=esc.nuevo_obj(), brillo=0.1)


def linfocito(esc, centro, R, color, semilla=0, vellos=True, **kw):
    esc.celula(centro, R, color, semilla=semilla, **kw)
    if vellos:
        microvellosidades(esc, centro, R, color, semilla=semilla, corte=kw.get("corte"))


def apoptotica(esc, centro, R, semilla=0):
    rng = np.random.default_rng(semilla)
    col = hex2rgb("#8f8aa8")
    esc.celula(centro, R * 0.55, col, semilla=semilla, bultos=0.12)
    for _ in range(7):
        u = rng.normal(size=3); u /= np.linalg.norm(u)
        esc.celula(tuple(np.asarray(centro) + u * R * rng.uniform(0.6, 0.95)), R * rng.uniform(0.18, 0.3),
                   col * rng.uniform(0.85, 1.05), semilla=semilla + 1, bultos=0.1)


def plasmatica(esc, centro, R, semilla=0, corte="arriba-derecha"):
    def er(X, Y):
        r = np.hypot((X + R * 0.25) / 1.15, Y - R * 0.05)
        return (np.abs(np.sin(r / (R * 0.045))) < 0.22) & (r > R * 0.42)
    esc.celula(centro, R, COL["plasma"], corte=corte, nucleo=(R * 0.05, -R * 0.05, R * 0.34, hex2rgb("#6f4b9e")),
               citoplasma=hex2rgb("#f3e9fb"), aplastar=(1.2, 0.95), textura_corte=Textura(er, hex2rgb("#9a6cc0")),
               semilla=semilla)


def fdc(esc, centro, R=60, n=11, largo=300, semilla=4, antigeno=True):
    rng = np.random.default_rng(semilla)
    esc.celula(centro, R, COL["fdc"], semilla=semilla)
    puntas = []
    for k in range(n):
        ang = 2 * np.pi * k / n + rng.normal(0, 0.15)
        el = rng.normal(0, 0.45)
        d = np.array([np.cos(ang) * np.cos(el), np.sin(ang) * np.cos(el), np.sin(el)])
        L = largo * rng.uniform(0.7, 1.05)
        pts, p = [], np.array(centro, float)
        for _ in range(160):
            d = d + rng.normal(0, 0.025, 3); d /= np.linalg.norm(d)
            p = p + d * L / 160
            pts.append(p.copy())
        pts = np.array(pts)
        esc.esferas(pts, np.linspace(17, 6, len(pts)) * R / 60, COL["fdc"], obj=esc.nuevo_obj(), brillo=0.1)
        puntas.append(pts[-1])
        if antigeno:
            for j in range(50, 160, 22):
                esc.esferas(np.array([pts[j] + rng.normal(0, 5, 3)]), 7.5 * R / 60, COL["ag"], brillo=0.3)
    return np.array(puntas)


def con_granulos(esc, centro, R, color, gran, n=40, semilla=0, nucleo=None, corte="arriba-derecha", vellos=False):
    """Célula cortada con gránulos dentro (mastocito, NK, CTL)."""
    rng = np.random.default_rng(semilla)
    esc.celula(centro, R, color, corte=corte, nucleo=nucleo, citoplasma=np.clip(color * 1.12 + 0.05, 0, 1),
               semilla=semilla)
    sx = 1 if "derecha" in corte else -1
    sy = -1 if "arriba" in corte else 1
    k = 0
    while k < n:
        dx, dy = rng.uniform(0.08, 0.9, 2) * R
        if np.hypot(dx, dy) > 0.9 * R:
            continue
        if nucleo is not None and np.hypot(sx * dx - nucleo[0], sy * dy - nucleo[1]) < nucleo[2] * 1.15:
            continue
        esc.esferas(np.array([[centro[0] + sx * dx, centro[1] + sy * dy, centro[2] + 2]]), R * rng.uniform(0.05, 0.08),
                    gran, brillo=0.4)
        k += 1
    if vellos:
        microvellosidades(esc, centro, R, color, semilla=semilla)


def virus(esc, centro, R, color=None, espiculas=60, semilla=0):
    color = COL["virus"] if color is None else color
    rng = np.random.default_rng(semilla)
    esc.celula(centro, R, color, semilla=semilla, bultos=0.04)
    v = rng.normal(size=(espiculas, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
    v = v[v[:, 2] > -0.3]
    puntas = []
    for u in v:
        c = np.asarray(centro, float)
        tallo = np.array([c + u * R * (1 + 0.1 * t) for t in np.linspace(0, 1, 4)])
        esc.esferas(tallo, R * 0.05, color * 0.85, obj=esc.nuevo_obj())
        esc.esferas(np.array([c + u * R * 1.28]), R * 0.12, hex2rgb("#b2443a"), obj=esc.nuevo_obj(), brillo=0.25)
        puntas.append(c + u * R * 1.28)
    return np.array(puntas)


def bacteria(esc, centro, L, R, color=None, semilla=0, vertical=False):
    color = COL["bacteria"] if color is None else color
    ax_ = (L / R, 1.0) if not vertical else (1.0, L / R)
    esc.celula(centro, R, color, aplastar=ax_, semilla=semilla, bultos=0.03)


def macrofago(esc, centro, R, semilla=0, pliegues=9, color=None):
    color = COL["macro"] if color is None else color
    rng = np.random.default_rng(semilla)
    esc.celula(centro, R, color, semilla=semilla, bultos=0.08)
    for k in range(pliegues):
        a = 2 * np.pi * k / pliegues + rng.normal(0, 0.2)
        u = np.array([np.cos(a), np.sin(a), rng.uniform(-0.2, 0.5)]); u /= np.linalg.norm(u)
        esc.celula(tuple(np.asarray(centro) + u * R * 0.82), R * rng.uniform(0.32, 0.45), color * rng.uniform(0.95, 1.03),
                   semilla=semilla + k + 1, bultos=0.08)


def adn(esc, x0, x1, y, z=0, radio=55, segmentos=(), base=None, paso_hel=340, curva=None, grosor=1.0):
    """Doble hélice de ADN en píxeles entre x0 y x1 a la altura y. segmentos = [(xa, xb, rgb)] colorean
    ese tramo. curva: función x -> (dy, dz) para doblarla."""
    base = hex2rgb("#b9c1cf") if base is None else base
    xs = np.arange(x0, x1, 4.0)
    th = 2 * np.pi * xs / paso_hel

    def col(x):
        for xa, xb, c in segmentos:
            if xa <= x <= xb:
                return c
        return base
    for fase in (0, np.pi * 0.8):
        P = np.stack([xs, y + radio * np.cos(th + fase), z + radio * np.sin(th + fase)], 1)
        if curva is not None:
            for i, x in enumerate(xs):
                dy, dz = curva(x); P[i, 1] += dy; P[i, 2] += dz
        rgb = np.array([col(x) for x in xs])
        esc.esferas(P, 9 * grosor, rgb, obj=esc.nuevo_obj(), brillo=0.25)
    for x in xs[::5]:
        t = 2 * np.pi * x / paso_hel
        a = np.array([x, y + radio * np.cos(t), z + radio * np.sin(t)])
        b = np.array([x, y + radio * np.cos(t + np.pi * 0.8), z + radio * np.sin(t + np.pi * 0.8)])
        if curva is not None:
            dy, dz = curva(x); a[1:] += (dy, dz); b[1:] += (dy, dz)
        P = np.linspace(a, b, 16)[2:-2]
        esc.esferas(P, 4.5 * grosor, np.clip(col(x) * 0.8 + 0.15, 0, 1), obj=esc.nuevo_obj(), brillo=0.1)


def flecha3d(ax, a, b, color, lw=2.2, curva=0.0, z=30):
    """Flecha gruesa con sombra (da relieve sobre el papel)."""
    from matplotlib.patches import FancyArrowPatch
    for dx, dy, c, w, al in ((0.25, -0.3, "#000000", lw + 1.2, 0.15), (0, 0, color, lw, 1)):
        ax.add_patch(FancyArrowPatch((a[0] + dx, a[1] + dy), (b[0] + dx, b[1] + dy),
                                     connectionstyle=f"arc3,rad={curva}", arrowstyle="-|>", mutation_scale=13,
                                     color=c, lw=w, alpha=al, zorder=z))


def igm(esc, centro_px, escala, giro=0, fab=None, colfc=None, ca=True):
    """IgM pentamérica aproximada: cinco unidades (estructura de IgG) con los Fc hacia el centro."""
    p, fc, lig = igg(ca)
    off = (p[~fc, 1].max() - p[fc, 1].min()) * 0.5 * escala * 0.95
    for k in range(5):
        a = giro + 72 * k
        ar = np.radians(a)
        c = (centro_px[0] - np.sin(ar) * off, centro_px[1] - np.cos(ar) * off, centro_px[2] if len(centro_px) > 2 else 0)
        poner_igg(esc, c, escala, ang=a, fab=fab, colfc=colfc if colfc is not None else hex2rgb("#8e5bb5"), ca=ca)


def anillo_adn(esc, centro, Rc, segmentos, radio=40, n_vueltas=6):
    """ADN circular (lo que sale al cortar en el cambio de isotipo). segmentos = [(fraccion, rgb)]."""
    t = np.linspace(0, 2 * np.pi, 600)
    acum = np.cumsum([f for f, _ in segmentos])
    for fase in (0, np.pi * 0.8):
        P, rgb = [], []
        for ti in t:
            u = np.array([np.cos(ti), np.sin(ti), 0.0])
            w = np.array([0, 0, 1.0])
            ang = n_vueltas * ti * 2 + fase
            q = np.asarray(centro, float) + u * (Rc + radio * np.cos(ang)) + w * radio * np.sin(ang)
            P.append(q)
            frac = ti / (2 * np.pi)
            idx = int(np.searchsorted(acum / acum[-1], frac))
            rgb.append(segmentos[min(idx, len(segmentos) - 1)][1])
        esc.esferas(np.array(P), 8, np.array(rgb), obj=esc.nuevo_obj(), brillo=0.25)


# ------------------------------------------------------------------ epitelio intestinal (Tema 17)
def _columna(esc, apex, n, alto, ancho, color, obj, perfil=None, z=0.0):
    """Célula cilíndrica orientada: cadena de esferas del ápice a la base (mismo objeto = superficie lisa)."""
    k = max(6, int(alto / (ancho * 0.07)))
    t = np.linspace(0, 1, k)
    r = np.full(k, ancho * 0.52) if perfil is None else perfil(t) * ancho * 0.52
    P = np.array([[apex[0] + n[0] * alto * tt, apex[1] + n[1] * alto * tt, z] for tt in t])
    # la sección redondeada en los extremos
    r = r * np.clip(np.minimum(t, 1 - t) * 9 + 0.55, 0, 1)
    esc.esferas(P, r, color, obj=obj, brillo=0.1)
    return P


def epitelio(esc, pts, alto, ancho, color=None, semilla=0, z=0.0, vellos=True, especiales=None, hacia=1):
    """Epitelio cilíndrico a lo largo de una línea apical pts (N, 2) en píxeles.
    hacia=1: la base queda a la izquierda del sentido de avance (por debajo si se avanza hacia la derecha).
    especiales: {índice: función(esc, apex, n, alto, ancho, z)} para caliciformes, Paneth, células M...
    Devuelve [(apex, normal)] de cada célula."""
    color = COL["enterocito"] if color is None else color
    especiales = especiales or {}
    rng = np.random.default_rng(semilla)
    pts = np.asarray(pts, float)
    seg = np.diff(pts, axis=0)
    L = np.r_[0, np.cumsum(np.hypot(seg[:, 0], seg[:, 1]))]
    s_cel = np.arange(ancho / 2, L[-1], ancho)
    cel = []
    for i, s_ in enumerate(s_cel):
        x = np.interp(s_, L, pts[:, 0]); y = np.interp(s_, L, pts[:, 1])
        x2 = np.interp(min(L[-1], s_ + 2), L, pts[:, 0]); y2 = np.interp(min(L[-1], s_ + 2), L, pts[:, 1])
        x1 = np.interp(max(0, s_ - 2), L, pts[:, 0]); y1 = np.interp(max(0, s_ - 2), L, pts[:, 1])
        tx, ty = x2 - x1, y2 - y1
        nn = np.hypot(tx, ty)
        tx, ty = tx / nn, ty / nn
        n = np.array([-ty, tx]) * hacia  # hacia la base
        apex = np.array([x, y])
        cel.append((apex, n))
        al = alto(apex, n) if callable(alto) else alto
        f_esp = especiales(i, apex) if callable(especiales) else especiales.get(i)
        if f_esp is not None:
            f_esp(esc, apex, n, al, ancho, z)
            continue
        c = color * rng.uniform(0.95, 1.04)
        _columna(esc, apex, n, al, ancho * 0.98, c, esc.nuevo_obj(), z=z)
        if vellos:
            tang = np.array([n[1], -n[0]])
            for j in np.linspace(-0.38, 0.38, 7):
                for zz in (-ancho * 0.25, 0, ancho * 0.25):
                    b = apex + tang * j * ancho - n * ancho * 0.05
                    P = np.array([[b[0] - n[0] * ancho * 0.07 * q, b[1] - n[1] * ancho * 0.07 * q, z + zz + ancho * 0.25]
                                  for q in range(4)])
                    esc.esferas(P, ancho * 0.045, np.clip(c * 1.06, 0, 1), brillo=0.1)
    return cel


def caliciforme(esc, apex, n, alto, ancho, z=0.0):
    """Célula caliciforme: cáliz ancho lleno de gránulos de mucina que asoman por el ápice."""
    rng = np.random.default_rng(int(apex[0]))
    perfil = lambda t: np.interp(t, [0, 0.15, 0.5, 0.75, 1], [0.9, 1.25, 1.2, 0.55, 0.5])
    _columna(esc, apex, n, alto, ancho, COL["caliz"], esc.nuevo_obj(), perfil=perfil, z=z)
    for _ in range(26):
        t = rng.uniform(0.02, 0.45); u = rng.uniform(-0.45, 0.45)
        tang = np.array([n[1], -n[0]])
        q = apex + n * alto * t + tang * u * ancho
        esc.esferas(np.array([[q[0], q[1], z + ancho * 0.45]]), ancho * rng.uniform(0.11, 0.16), COL["mucina"], brillo=0.4)
    for _ in range(10):  # moco saliendo
        q = apex - n * ancho * rng.uniform(0.05, 0.6) + np.array([n[1], -n[0]]) * rng.uniform(-0.4, 0.4) * ancho
        esc.esferas(np.array([[q[0], q[1], z + ancho * 0.3]]), ancho * rng.uniform(0.1, 0.16), COL["mucina"], brillo=0.4)


def paneth(esc, apex, n, alto, ancho, z=0.0):
    """Célula de Paneth (fondo de la cripta): gránulos rojos de defensinas en la parte apical."""
    rng = np.random.default_rng(int(apex[1]))
    perfil = lambda t: np.interp(t, [0, 0.4, 1], [1.0, 1.15, 1.05])
    _columna(esc, apex, n, alto, ancho, COL["paneth"], esc.nuevo_obj(), perfil=perfil, z=z)
    tang = np.array([n[1], -n[0]])
    for _ in range(16):
        t = rng.uniform(0.05, 0.45); u = rng.uniform(-0.38, 0.38)
        q = apex + n * alto * t + tang * u * ancho
        esc.esferas(np.array([[q[0], q[1], z + ancho * 0.5]]), ancho * rng.uniform(0.09, 0.13), COL["gran_paneth"], brillo=0.45)


def celula_m(esc, apex, n, alto, ancho, z=0.0):
    """Célula M: sin microvellosidades, con un 'bolsillo' basal donde se alojan linfocitos."""
    perfil = lambda t: np.interp(t, [0, 0.3, 0.6, 1], [1.0, 0.95, 0.55, 0.5])
    _columna(esc, apex, n, alto * 0.75, ancho * 1.1, COL["celM"], esc.nuevo_obj(), perfil=perfil, z=z)
    q = apex + n * alto * 0.78
    esc.celula((q[0], q[1], z + ancho * 0.35), ancho * 0.36, COL["B"], semilla=3)


def penacho(esc, apex, n, alto, ancho, z=0.0):
    """Célula en penacho (tuft): delgada, con un mechón de microvellosidades largas."""
    perfil = lambda t: np.interp(t, [0, 0.3, 1], [0.55, 0.8, 1.0])
    _columna(esc, apex, n, alto, ancho, hex2rgb("#e8c9e0"), esc.nuevo_obj(), perfil=perfil, z=z)
    tang = np.array([n[1], -n[0]])
    for j in np.linspace(-0.2, 0.2, 5):
        b = apex + tang * j * ancho
        P = np.array([[b[0] - n[0] * ancho * 0.08 * q, b[1] - n[1] * ancho * 0.08 * q, z + ancho * 0.3] for q in range(9)])
        esc.esferas(P, ancho * 0.05, hex2rgb("#c98bb8"), brillo=0.15)


def dendritica(esc, centro, R, color=None, n=8, largo=None, semilla=0, direccion=None):
    """Célula dendrítica: cuerpo con prolongaciones finas (direccion: vector para alargar una de ellas)."""
    color = COL["dc"] if color is None else color
    rng = np.random.default_rng(semilla)
    largo = R * 3.2 if largo is None else largo
    esc.celula(centro, R, color, semilla=semilla, bultos=0.07)
    puntas = []
    for k in range(n):
        ang = 2 * np.pi * k / n + rng.normal(0, 0.25)
        d = np.array([np.cos(ang), np.sin(ang), rng.normal(0, 0.35)])
        L = largo * rng.uniform(0.6, 1.0)
        if direccion is not None and k == 0:
            d = np.r_[np.asarray(direccion, float)[:2], 0.1]; L = np.linalg.norm(direccion)
        d /= np.linalg.norm(d)
        pts, p = [], np.array(centro, float)
        for _ in range(60):
            d = d + rng.normal(0, 0.03, 3) * (0 if (direccion is not None and k == 0) else 1); d /= np.linalg.norm(d)
            p = p + d * L / 60
            pts.append(p.copy())
        pts = np.array(pts)
        esc.esferas(pts, np.linspace(R * 0.32, R * 0.1, len(pts)), color, obj=esc.nuevo_obj(), brillo=0.1)
        puntas.append(pts[-1])
    return np.array(puntas)


def iga_dimero(esc, centro, escala, ang=0, sc=False, ca=True):
    """IgA dimérica: dos unidades en Y unidas por el Fc con la cadena J; sc=True añade el componente secretor."""
    c = np.asarray(centro, float)
    a = np.radians(ang)
    u = np.array([np.sin(a), -np.cos(a), 0])  # eje de la molécula
    d = 52 * escala
    poner_igg(esc, tuple(c + u * d), escala, ang=ang, fab=COL["iga"], colfc=hex2rgb("#1f6b62"), colL=COL["iga_l"], ca=ca)
    poner_igg(esc, tuple(c - u * d), escala, ang=ang + 180, fab=COL["iga"], colfc=hex2rgb("#1f6b62"), colL=COL["iga_l"], ca=ca)
    esc.esferas(np.array([c + [0, 0, 6]]), 9 * escala + 2, COL["jota"], brillo=0.4)
    if sc:
        t = np.linspace(0, np.pi * 1.3, 18)
        P = np.array([c + u * (np.cos(tt) * 40 * escala) + np.array([np.cos(a), np.sin(a), 0]) * (28 * escala + np.sin(tt) * 18 * escala) + [0, 0, 14]
                      for tt in t])
        esc.esferas(P, 7 * escala + 1.5, COL["sc"], brillo=0.3)
