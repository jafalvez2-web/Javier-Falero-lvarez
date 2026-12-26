"""Motor de dibujo "realista" (3D) para los apuntes de Inmunología.

Idea: cada figura es una ESCENA 3D hecha de esferas (átomos de proteínas reales del PDB, cabezas de
lípidos, partículas) y de células (esferas grandes con textura y, si se quiere, un corte que deja ver
el núcleo). Se renderiza con z-buffer, luz (difusa + especular + ambiente), niebla de profundidad y
contornos oscuros donde cambia el objeto (estilo ilustración científica tipo Goodsell). El resultado
es una imagen RGBA que luego se coloca en matplotlib, donde se añaden las notas numeradas estilo EMM.

Uso básico:
    esc = Escena(ancho_px, alto_px)
    esc.celula((x, y, z), R, color)                       # en píxeles de la imagen
    esc.esferas(xyz, r, rgb, obj=...)                      # arrays en píxeles
    esc.molecula(pdb("7XQ8"), centro, escala, colores, rot)
    img = esc.render()                                     # np.uint8 (H, W, 4)
"""
import gzip
import os

import numpy as np
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
LUZ = np.array([-0.45, 0.55, 0.70])
LUZ = LUZ / np.linalg.norm(LUZ)


def hex2rgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)])


# ---------------------------------------------------------------- PDB
_cache = {}


def pdb(codigo, solo_ca=False):
    """Lee pdb/<codigo>.cif.gz. Devuelve dict con xyz (N,3), cadena (N,), residuo (N,), ca (bool)."""
    clave = (codigo, solo_ca)
    if clave in _cache:
        return _cache[clave]
    cols, filas = [], []
    with gzip.open(os.path.join(AQUI, "pdb", codigo + ".cif.gz"), "rt") as f:
        for l in f:
            if l.startswith("_atom_site."):
                cols.append(l.strip().split(".")[1])
            elif l.startswith("ATOM") or (l.startswith("HETATM") and " HOH " not in l):
                filas.append(l.split())
    i = {c: k for k, c in enumerate(cols)}
    xyz, cad, res, el, nom, modelo = [], [], [], [], [], []
    for f in filas:
        if f[i["type_symbol"]] == "H":
            continue
        if "pdbx_PDB_model_num" in i and f[i["pdbx_PDB_model_num"]] != "1":
            continue
        if solo_ca and f[i["label_atom_id"]] != "CA":
            continue
        xyz.append([float(f[i["Cartn_x"]]), float(f[i["Cartn_y"]]), float(f[i["Cartn_z"]])])
        cad.append(f[i["auth_asym_id"]])
        r = f[i["auth_seq_id"]]
        res.append(int(r) if r.lstrip("-").isdigit() else 0)
        el.append(f[i["type_symbol"]])
        nom.append(f[i["label_comp_id"]])
    d = dict(xyz=np.array(xyz), cadena=np.array(cad), residuo=np.array(res),
             elemento=np.array(el), resname=np.array(nom))
    _cache[clave] = d
    return d


def rot_x(a):
    a = np.radians(a); c, s = np.cos(a), np.sin(a)
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])


def rot_y(a):
    a = np.radians(a); c, s = np.cos(a), np.sin(a)
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])


def rot_z(a):
    a = np.radians(a); c, s = np.cos(a), np.sin(a)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def orientar(xyz, abajo_mask=None):
    """Gira las coordenadas para que el eje largo de la molécula quede vertical (eje y).
    Si se da abajo_mask, esos átomos quedan abajo (p. ej., la parte transmembrana)."""
    c = xyz - xyz.mean(0)
    _, _, vt = np.linalg.svd(c, full_matrices=False)
    R = np.array([vt[1], vt[0], vt[2]])  # eje largo -> y
    if np.linalg.det(R) < 0:
        R[2] *= -1
    p = c @ R.T
    if abajo_mask is not None and p[abajo_mask, 1].mean() > 0:
        p = p @ rot_z(180).T
    return p


# ---------------------------------------------------------------- ruido suave
def ruido(h, w, escala=24, semilla=0):
    rng = np.random.default_rng(semilla)
    peq = rng.random((max(2, h // escala), max(2, w // escala)))
    im = Image.fromarray((peq * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
    return np.asarray(im, float) / 255 - 0.5


# ---------------------------------------------------------------- escena
class Escena:
    def __init__(self, ancho, alto, ss=2, fondo=None):
        self.ss = ss
        self.W, self.H = ancho * ss, alto * ss
        self.Z = np.full((self.H, self.W), -1e9)
        self.N = np.zeros((3, self.H, self.W))
        self.C = np.ones((3, self.H, self.W))
        self.OBJ = np.zeros((self.H, self.W), np.int32)
        self.BRILLO = np.zeros((self.H, self.W))
        self.fondo = fondo
        self._obj = 0
        self._sprites = {}

    def nuevo_obj(self):
        self._obj += 1
        return self._obj

    # --- primitivas
    def _sprite(self, rpx):
        rpx = max(1, int(round(rpx)))
        if rpx not in self._sprites:
            yy, xx = np.mgrid[-rpx:rpx + 1, -rpx:rpx + 1]
            d2 = (xx ** 2 + yy ** 2) / rpx ** 2
            m = d2 <= 1
            nz = np.sqrt(np.clip(1 - d2, 0, 1))
            self._sprites[rpx] = (m, xx / rpx, -yy / rpx, nz, rpx)
        return self._sprites[rpx]

    def esferas(self, xyz, r, rgb, obj=None, brillo=0.35):
        """xyz en píxeles de la imagen final (x a la derecha, y hacia ABAJO, z hacia el observador)."""
        xyz = np.asarray(xyz, float) * [self.ss, self.ss, self.ss]
        r = np.broadcast_to(np.asarray(r, float) * self.ss, (len(xyz),))
        rgb = np.broadcast_to(np.asarray(rgb, float), (len(xyz), 3))
        if obj is None:
            obj = self.nuevo_obj()
        obj = np.broadcast_to(np.asarray(obj), (len(xyz),))
        for (x, y, z), rr, cc, oo in zip(xyz, r, rgb, obj):
            m, nx, ny, nz, R = self._sprite(rr)
            xi, yi = int(round(x)), int(round(y))
            x0, x1, y0, y1 = xi - R, xi + R + 1, yi - R, yi + R + 1
            sx0, sy0 = max(0, -x0), max(0, -y0)
            sx1 = (2 * R + 1) - max(0, x1 - self.W)
            sy1 = (2 * R + 1) - max(0, y1 - self.H)
            if sx1 <= sx0 or sy1 <= sy0:
                continue
            X0, Y0 = x0 + sx0, y0 + sy0
            X1, Y1 = X0 + (sx1 - sx0), Y0 + (sy1 - sy0)
            mm = m[sy0:sy1, sx0:sx1]
            zz = z + nz[sy0:sy1, sx0:sx1] * R
            Zs = self.Z[Y0:Y1, X0:X1]
            upd = mm & (zz > Zs)
            if not upd.any():
                continue
            Zs[upd] = zz[upd]
            for k, comp in enumerate((nx, ny, nz)):
                self.N[k, Y0:Y1, X0:X1][upd] = comp[sy0:sy1, sx0:sx1][upd]
                self.C[k, Y0:Y1, X0:X1][upd] = cc[k]
            self.OBJ[Y0:Y1, X0:X1][upd] = oo
            self.BRILLO[Y0:Y1, X0:X1][upd] = brillo

    def celula(self, centro, R, rgb, bultos=0.05, escala_ruido=None, semilla=1, corte=None,
               nucleo=None, citoplasma=None, aplastar=(1.0, 1.0), textura_corte=None, brillo=0.12):
        """Célula = esfera (o elipsoide) con superficie rugosa.
        corte: None o 'arriba-derecha'/'abajo-derecha'/... -> se quita ese cuadrante delantero y se
        ve el plano de corte (color citoplasma) con el núcleo (nucleo=(dx, dy, r, color)).
        textura_corte: función (X, Y) -> mascara para pintar el RE, etc. en el plano de corte."""
        if escala_ruido is None:
            escala_ruido = max(4, R / 5)
        cx, cy, cz = [v * self.ss for v in centro]
        R = R * self.ss
        ax_, ay_ = aplastar
        obj = self.nuevo_obj()
        x0, x1 = int(max(0, cx - R * ax_ - 2)), int(min(self.W, cx + R * ax_ + 3))
        y0, y1 = int(max(0, cy - R * ay_ - 2)), int(min(self.H, cy + R * ay_ + 3))
        if x1 <= x0 or y1 <= y0:
            return obj
        yy, xx = np.mgrid[y0:y1, x0:x1]
        u, v = (xx - cx) / (R * ax_), (yy - cy) / (R * ay_)
        d2 = u ** 2 + v ** 2
        h, w = yy.shape
        nse = ruido(h, w, max(3, int(escala_ruido * self.ss)), semilla)
        nse2 = ruido(h, w, max(2, int(escala_ruido * self.ss / 4)), semilla + 7)
        nse3 = ruido(h, w, max(2, int(escala_ruido * self.ss / 9)), semilla + 11)
        bump = (nse + 0.45 * nse2 + 0.35 * nse3) * bultos
        inside = d2 <= 1
        hz = np.sqrt(np.clip(1 - d2, 0, 1)) + bump * np.sqrt(np.clip(1 - d2, 0, 1))
        gy, gx = np.gradient(hz * R)
        nrm = np.stack([-gx, gy, np.ones_like(gx)])
        nrm /= np.linalg.norm(nrm, axis=0)
        z = cz + hz * R
        col = np.broadcast_to(np.asarray(rgb)[:, None, None], (3, h, w)).copy()
        col *= (1 + 1.2 * bump)[None]
        if corte:
            sx = 1 if "derecha" in corte else -1
            sy = -1 if "arriba" in corte else 1
            cut = inside & (np.sign(xx - cx) == sx) & (np.sign(yy - cy) == sy)
            z = np.where(cut, cz, z)
            nrm[:, cut] = np.array([0.15 * sx, -0.15 * sy, 1.0])[:, None] / 1.022
            cit = np.asarray(citoplasma if citoplasma is not None else np.clip(np.asarray(rgb) * 1.15, 0, 1))
            for k in range(3):
                col[k][cut] = cit[k] * (1 + 0.25 * nse[cut])
            if textura_corte is not None:
                mk = textura_corte((xx - cx) / self.ss, (yy - cy) / self.ss) & cut
                if mk.any():
                    tc = np.asarray(textura_corte.color)
                    for k in range(3):
                        col[k][mk] = tc[k]
        upd = inside & (z > self.Z[y0:y1, x0:x1])
        self.Z[y0:y1, x0:x1][upd] = z[upd]
        for k in range(3):
            self.N[k, y0:y1, x0:x1][upd] = nrm[k][upd]
            self.C[k, y0:y1, x0:x1][upd] = col[k][upd]
        self.OBJ[y0:y1, x0:x1][upd] = obj
        self.BRILLO[y0:y1, x0:x1][upd] = brillo
        if corte and nucleo is not None:
            dx, dy, rn, cn = nucleo
            self.celula((centro[0] + dx, centro[1] + dy, centro[2]), rn, cn, bultos=0.08,
                        semilla=semilla + 3, brillo=0.1)
        return obj

    def molecula(self, d, centro, escala, colores, R=np.eye(3), radio=1.9, mask=None, obj=None,
                 brillo=0.3, colorear=None):
        """Coloca una molécula del PDB. centro en píxeles; escala = píxeles por Ångström.
        colores: dict cadena -> rgb. R: rotación aplicada a las coordenadas ya orientadas."""
        xyz = d["xyz"] if "xyz_or" not in d else d["xyz_or"]
        sel = np.ones(len(xyz), bool) if mask is None else mask
        p = xyz[sel] @ np.asarray(R).T
        p = p * escala
        p[:, 1] *= -1  # y de la imagen hacia abajo
        p += np.asarray(centro, float)
        cad = d["cadena"][sel]
        if colorear is not None:
            rgb = colorear(d, sel)
        else:
            rgb = np.array([colores.get(c, (0.7, 0.7, 0.7)) for c in cad])
        self.esferas(p, radio * escala, rgb, obj=obj if obj is not None else self.nuevo_obj(), brillo=brillo)
        return p

    # --- render
    def render(self, ambiente=0.5, difusa=0.55, niebla=0.18, contorno=0.55, sombra_suelo=True):
        Z, N, C = self.Z, self.N, self.C
        lleno = Z > -1e8
        L = LUZ[:, None, None]
        dif = np.clip((N * L).sum(0), 0, 1)
        Hh = LUZ + np.array([0, 0, 1.0]); Hh /= np.linalg.norm(Hh)
        spec = np.clip((N * Hh[:, None, None]).sum(0), 0, 1) ** 28 * self.BRILLO
        # oclusión ambiental barata: comparar con el z medio del vecindario
        zf = np.where(lleno, Z, np.nan)
        zmin = np.nanmin(zf) if lleno.any() else 0
        zn = np.where(lleno, Z, zmin)
        occ = np.zeros_like(zn)
        for r in (3, 7, 13):
            r = r * self.ss
            s = 0
            for dx, dy in ((r, 0), (-r, 0), (0, r), (0, -r), (r, r), (-r, -r), (r, -r), (-r, r)):
                sh = np.roll(np.roll(zn, dy, 0), dx, 1)
                s += np.clip((sh - zn) / (r * 2.0), 0, 1)
            occ += s / 8
        occ = np.clip(occ / 3 * 1.6, 0, 0.6)
        luz = ambiente * (1 - occ) + difusa * dif
        borde = np.clip(1 - N[2], 0, 1) ** 2.5 * 0.35   # luz de borde (da sensación de volumen)
        img = C * luz[None] + spec[None] + borde[None] * (0.6 + 0.4 * C)
        # niebla según profundidad
        if lleno.any():
            zmax = Z[lleno].max()
            prof = np.clip((zmax - Z) / max(1.0, (zmax - zmin)), 0, 1)
            img = img * (1 - niebla * prof) + niebla * prof * 0.97
        # contornos: cambio de objeto o salto de profundidad
        cont = np.zeros(Z.shape, bool)
        for ax in (0, 1):
            for s in (1, -1):
                o2 = np.roll(self.OBJ, s, ax)
                z2 = np.roll(Z, s, ax)
                cont |= ((o2 != self.OBJ) & (z2 > Z)) | ((z2 - Z) > 6 * self.ss)
        cont &= lleno
        img = np.where(cont[None], img * (1 - contorno), img)
        img = np.clip(img, 0, 1)
        alfa = lleno.astype(float)
        rgba = np.concatenate([img, alfa[None]], 0).transpose(1, 2, 0)
        im = Image.fromarray((rgba * 255).astype(np.uint8), "RGBA")
        if self.ss > 1:
            im = im.resize((self.W // self.ss, self.H // self.ss), Image.LANCZOS)
        out = np.asarray(im)
        if sombra_suelo:
            out = _con_sombra(out)
        return out


def _con_sombra(rgba, dx=6, dy=9, blur=7, fuerza=0.22):
    """Sombra suave desplazada bajo los objetos (da sensación de volumen sobre el papel)."""
    from PIL import ImageFilter
    a = Image.fromarray(rgba[..., 3])
    sh = Image.new("L", a.size, 0)
    sh.paste(a, (dx, dy))
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    sh = np.asarray(sh, float) / 255 * fuerza
    base = np.zeros_like(rgba, dtype=float)
    base[..., :3] = 0.15
    base[..., 3] = sh
    fg = rgba.astype(float) / 255
    a_fg = fg[..., 3:4]
    out_a = a_fg + base[..., 3:4] * (1 - a_fg)
    out_rgb = (fg[..., :3] * a_fg + base[..., :3] * base[..., 3:4] * (1 - a_fg)) / np.maximum(out_a, 1e-6)
    return (np.concatenate([out_rgb, out_a], -1) * 255).astype(np.uint8)


def poner(ax, img, x, y, ancho, z=2, origen="centro"):
    """Coloca una imagen RGBA en el eje (coordenadas del eje). ancho en unidades del eje; el alto
    se calcula para no deformar (los ejes deben tener aspect='equal')."""
    h, w = img.shape[:2]
    alto = ancho * h / w
    if origen == "centro":
        ext = (x - ancho / 2, x + ancho / 2, y - alto / 2, y + alto / 2)
    else:
        ext = (x, x + ancho, y, y + alto)
    ax.imshow(img, extent=ext, zorder=z, interpolation="lanczos")
    return ext


class Textura:
    """Textura para el plano de corte de una célula (p. ej., cisternas del RE)."""
    def __init__(self, f, color):
        self.f, self.color = f, color

    def __call__(self, X, Y):
        return self.f(X, Y)
