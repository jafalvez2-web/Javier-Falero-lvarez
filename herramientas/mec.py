"""Dibujos de mecanismos de orgánica con el estilo de Javier (SVG).

Colores:  'k' negro = sustrato y grupo saliente, flechas de equilibrio
          'b' azul  = reactivo atacante y los átomos que aporta
          'r' rojo  = flechas curvas, cargas, H+ catalítico
Uso:
    s = Scene()
    s.atom('C', 100, 100, 'C')
    s.atom('O', 100, 60, 'O', lp='nw ne')
    s.bond('C', 'O', 2)
    s.arrow(('b', 'C', 'O'), 'O', bend=-1)        # del enlace pi al O
    s.arrow(('lp', 'Nu', 'w'), 'C', bend=0.5)      # del par libre al C
    svg = s.svg()
Fuentes de flecha: atom_id | ('lp', atom, dir) | ('b', a1, a2) | ('pt', x, y)
"""
import math, os, subprocess

COL = {'k': '#111111', 'b': '#1d4ed8', 'r': '#d7191c', 'g': '#777777'}
FS = 21          # tamaño de letra de los átomos
CW = 12.6        # ancho aproximado de una letra
FONT = "'Liberation Sans', Arial, Helvetica, sans-serif"
DIRS = {'n': -90, 's': 90, 'e': 0, 'w': 180, 'ne': -45, 'nw': -135, 'se': 45, 'sw': 135,
        'nne': -67, 'nnw': -113, 'ene': -22, 'wnw': -158, 'ese': 22, 'wsw': 158, 'sse': 67, 'ssw': 113}


def _ang(d):
    return math.radians(DIRS[d] if isinstance(d, str) else d)


def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


class Scene:
    def __init__(self):
        self.atoms = {}
        self.items = []          # (zorder, svg)
        self.pts = []            # para el bbox

    # ---------- elementos ----------
    def atom(self, aid, x, y, label, col='k', lp='', charge=None, cpos='ne', align='c', lpcol=None, sub=None):
        """label: texto. align: 'c' centrado en x; 'l' la 1.a letra en x (el texto sigue a la derecha);
        'r' la última letra en x (el texto va a la izquierda). lp: direcciones de los pares libres.
        charge: '+' o '-' (círculo rojo) en cpos."""
        self.atoms[aid] = dict(x=x, y=y, label=label, col=col, align=align, r=0 if label == '' else 12)
        if label == '':
            self.pts.append((x, y))
        n = len(label)
        if label:
            if align == 'c':
                tx, anc = x, 'middle'
            elif align == 'l':
                tx, anc = x - CW / 2, 'start'
            else:
                tx, anc = x + CW / 2, 'end'
            self.items.append((2, f'<text x="{tx:.1f}" y="{y + FS * 0.36:.1f}" font-size="{FS}" fill="{COL[col]}" '
                                  f'text-anchor="{anc}" font-family="{FONT}">{esc(label)}</text>'))
            w = CW * n
            x0 = tx if anc == 'start' else (tx - w if anc == 'end' else tx - w / 2)
            self.pts += [(x0 - 4, y - 14), (x0 + w + 4, y + 14)]
        for d in lp.split():
            self.lone_pair(aid, d, lpcol or col)
        if charge:
            self.charge(aid, charge, cpos)
        return self

    def lone_pair(self, aid, d, col='k', r=14.5):
        a = self.atoms[aid]; t = _ang(d)
        if d in ('n', 's'):
            r = 15.5
        if a['align'] == 'c' and len(a['label']) > 1:      # etiquetas anchas (Cl, Br): pares más separados en horizontal
            r += (len(a['label']) - 1) * CW * 0.25 * abs(math.cos(t))
        cx, cy = a['x'] + r * math.cos(t), a['y'] + r * math.sin(t)
        px, py = -math.sin(t), math.cos(t)
        for s in (-1, 1):
            self.items.append((3, f'<circle cx="{cx + s * 3.6 * px:.1f}" cy="{cy + s * 3.6 * py:.1f}" r="1.9" fill="{COL[col]}"/>'))
        self.pts.append((cx, cy))

    def charge(self, aid, sign, pos='ne', r=20, col='r'):
        a = self.atoms[aid]; t = _ang(pos)
        cx, cy = a['x'] + r * math.cos(t), a['y'] + r * math.sin(t)
        self.circ_charge(cx, cy, sign, col)

    def circ_charge(self, cx, cy, sign, col='r'):
        c = COL[col]
        s = f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="7" fill="white" stroke="{c}" stroke-width="1.4"/>'
        s += f'<line x1="{cx - 4:.1f}" y1="{cy:.1f}" x2="{cx + 4:.1f}" y2="{cy:.1f}" stroke="{c}" stroke-width="1.5"/>'
        if sign == '+':
            s += f'<line x1="{cx:.1f}" y1="{cy - 4:.1f}" x2="{cx:.1f}" y2="{cy + 4:.1f}" stroke="{c}" stroke-width="1.5"/>'
        self.items.append((4, s))
        self.pts += [(cx - 8, cy - 8), (cx + 8, cy + 8)]

    def _clip(self, aid, ox, oy):
        """punto en el borde del átomo aid en dirección a (ox, oy)"""
        a = self.atoms[aid]
        dx, dy = ox - a['x'], oy - a['y']; L = math.hypot(dx, dy) or 1
        if a['r'] == 0:
            return a['x'], a['y']
        # caja de una letra: 8 px en x, 12 px en y
        hw = 9.5 + ((len(a['label']) - 1) * CW * 0.3 if a['align'] == 'c' else 0)
        k = min(hw / abs(dx / L) if dx else 1e9, 13 / abs(dy / L) if dy else 1e9)
        return a['x'] + dx / L * k, a['y'] + dy / L * k

    def bond(self, a1, a2, order=1, col='k', dashed=False, side=0, style=None):
        """style: 'wedge' (cuña: hacia delante) o 'hash' (rayitas: hacia detrás); estrecha en a1, ancha en a2"""
        A, B = self.atoms[a1], self.atoms[a2]
        x1, y1 = self._clip(a1, B['x'], B['y'])
        x2, y2 = self._clip(a2, A['x'], A['y'])
        L = math.hypot(x2 - x1, y2 - y1) or 1
        px, py = -(y2 - y1) / L, (x2 - x1) / L
        c = COL[col]
        if style == 'wedge':
            w = 4.2
            self.items.append((1, f'<path d="M{x1:.1f},{y1:.1f} L{x2 + w * px:.1f},{y2 + w * py:.1f} L{x2 - w * px:.1f},{y2 - w * py:.1f} Z" fill="{c}"/>'))
            return self
        if style == 'hash':
            n = 7
            for i in range(1, n + 1):
                f = i / n; w = 4.4 * f
                cx, cy = x1 + (x2 - x1) * f, y1 + (y2 - y1) * f
                self.items.append((1, f'<line x1="{cx + w * px:.1f}" y1="{cy + w * py:.1f}" x2="{cx - w * px:.1f}" y2="{cy - w * py:.1f}" stroke="{c}" stroke-width="1.5"/>'))
            return self
        offs = {1: [0], 2: [-2.8, 2.8], 3: [-4.5, 0, 4.5]}[order]
        dash = ' stroke-dasharray="2.5,3"' if dashed else ''
        for o in offs:
            self.items.append((1, f'<line x1="{x1 + o * px:.1f}" y1="{y1 + o * py:.1f}" x2="{x2 + o * px:.1f}" y2="{y2 + o * py:.1f}" '
                                  f'stroke="{COL[col]}" stroke-width="1.7" stroke-linecap="round"{dash}/>'))
        return self

    def text(self, x, y, t, col='k', size=FS, anchor='middle', italic=False, bold=False, z=2):
        st = (' font-style="italic"' if italic else '') + (' font-weight="bold"' if bold else '')
        self.items.append((z, f'<text x="{x:.1f}" y="{y + size * 0.36:.1f}" font-size="{size}" fill="{COL.get(col, col)}" '
                              f'text-anchor="{anchor}" font-family="{FONT}"{st}>{esc(t)}</text>'))
        w = len(t) * size * 0.55
        x0 = x - w / 2 if anchor == 'middle' else (x if anchor == 'start' else x - w)
        self.pts += [(x0, y - size * 0.6), (x0 + w, y + size * 0.6)]

    def plus(self, x, y, col='k'):
        self.text(x, y, '+', col)

    # ---------- flechas rectas ----------
    def eq(self, x1, x2, y, top='', bottom='', col='k'):
        """equilibrio: dos semiflechas"""
        c = COL[col]
        s = f'<line x1="{x1}" y1="{y - 3}" x2="{x2}" y2="{y - 3}" stroke="{c}" stroke-width="1.6"/>'
        s += f'<line x1="{x2}" y1="{y - 3}" x2="{x2 - 9}" y2="{y - 9}" stroke="{c}" stroke-width="1.6" stroke-linecap="round"/>'
        s += f'<line x1="{x1}" y1="{y + 3}" x2="{x2}" y2="{y + 3}" stroke="{c}" stroke-width="1.6"/>'
        s += f'<line x1="{x1}" y1="{y + 3}" x2="{x1 + 9}" y2="{y + 9}" stroke="{c}" stroke-width="1.6" stroke-linecap="round"/>'
        self.items.append((1, s)); self.pts += [(x1, y - 10), (x2, y + 10)]
        self._labels(x1, x2, y, top, bottom)

    def fwd(self, x1, x2, y, top='', bottom='', col='k', cross=False):
        c = COL[col]
        s = f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{c}" stroke-width="1.6"/>'
        s += f'<path d="M{x2 - 10},{y - 5} L{x2},{y} L{x2 - 10},{y + 5}" fill="none" stroke="{c}" stroke-width="1.6" stroke-linejoin="round"/>'
        if cross:
            m = (x1 + x2) / 2; r = COL['r']
            s += f'<line x1="{m - 9}" y1="{y - 9}" x2="{m + 9}" y2="{y + 9}" stroke="{r}" stroke-width="2.4"/>'
            s += f'<line x1="{m - 9}" y1="{y + 9}" x2="{m + 9}" y2="{y - 9}" stroke="{r}" stroke-width="2.4"/>'
        self.items.append((1, s)); self.pts += [(x1, y - 10), (x2, y + 10)]
        self._labels(x1, x2, y, top, bottom)

    def _labels(self, x1, x2, y, top, bottom):
        m = (x1 + x2) / 2
        if top:
            self.text(m, y - 17, top, 'k', 14)
        if bottom:
            self.text(m, y + 19, bottom, 'k', 14, italic=True)

    def bracket(self, x1, y1, x2, y2, col='k'):
        c = COL[col]
        self.items.append((1, f'<path d="M{x1 + 8},{y1} L{x1},{y1} L{x1},{y2} L{x1 + 8},{y2}" fill="none" stroke="{c}" stroke-width="1.5"/>'
                              f'<path d="M{x2 - 8},{y1} L{x2},{y1} L{x2},{y2} L{x2 - 8},{y2}" fill="none" stroke="{c}" stroke-width="1.5"/>'))
        self.pts += [(x1, y1), (x2, y2)]

    # ---------- flechas curvas (siempre rojas) ----------
    def _src(self, s, toward):
        if isinstance(s, str):
            a = self.atoms[s]; return self._clip(s, *toward)
        if s[0] == 'lp':
            a = self.atoms[s[1]]; t = _ang(s[2]); r = s[3] if len(s) > 3 else 19
            return a['x'] + r * math.cos(t), a['y'] + r * math.sin(t)
        if s[0] == 'b':
            A, B = self.atoms[s[1]], self.atoms[s[2]]
            f = s[3] if len(s) > 3 else 0.5
            mx, my = A['x'] + (B['x'] - A['x']) * f, A['y'] + (B['y'] - A['y']) * f
            return mx, my
        if s[0] == 'pt':
            return s[1], s[2]
        raise ValueError(s)

    def _ref(self, s):
        if isinstance(s, str):
            return self.atoms[s]['x'], self.atoms[s]['y']
        return self._src(s, (0, 0))

    def arrow(self, src, dst, bend=0.5, col='r', gap=4, off=None):
        """bend: >0 curva hacia la izquierda del sentido de avance (en pantalla: hacia arriba si va de izq. a dcha.)."""
        p0 = self._src(src, self._ref(dst))
        p3 = self._src(dst, self._ref(src)) if not isinstance(dst, str) else self._clip(dst, *p0)
        if isinstance(dst, str):
            # que la punta no toque la letra
            a = self.atoms[dst]; dx, dy = p3[0] - a['x'], p3[1] - a['y']; L = math.hypot(dx, dy) or 1
            p3 = (p3[0] + dx / L * gap, p3[1] + dy / L * gap)
        if off:
            p0 = (p0[0] + off[0], p0[1] + off[1])
        dx, dy = p3[0] - p0[0], p3[1] - p0[1]; L = math.hypot(dx, dy) or 1
        nx, ny = dy / L, -dx / L
        h = bend * max(L, 34)
        c1 = (p0[0] + dx * 0.2 + nx * h, p0[1] + dy * 0.2 + ny * h)
        c2 = (p3[0] - dx * 0.2 + nx * h, p3[1] - dy * 0.2 + ny * h)
        c = COL[col]
        # punta: tangente final c2 -> p3
        tx, ty = p3[0] - c2[0], p3[1] - c2[1]; tl = math.hypot(tx, ty) or 1; tx, ty = tx / tl, ty / tl
        hl, hw = 9, 4.2
        b = (p3[0] - tx * hl, p3[1] - ty * hl)
        h1 = (b[0] - ty * hw, b[1] + tx * hw); h2 = (b[0] + ty * hw, b[1] - tx * hw)
        e = (p3[0] - tx * 5, p3[1] - ty * 5)
        self.items.append((5, f'<path d="M{p0[0]:.1f},{p0[1]:.1f} C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {e[0]:.1f},{e[1]:.1f}" '
                              f'fill="none" stroke="{c}" stroke-width="1.7" stroke-linecap="round"/>'
                              f'<path d="M{p3[0]:.1f},{p3[1]:.1f} L{h1[0]:.1f},{h1[1]:.1f} L{h2[0]:.1f},{h2[1]:.1f} Z" fill="{c}"/>'))
        # bbox aproximado de la curva
        for t in (0.25, 0.5, 0.75):
            u = 1 - t
            self.pts.append((u ** 3 * p0[0] + 3 * u * u * t * c1[0] + 3 * u * t * t * c2[0] + t ** 3 * p3[0],
                             u ** 3 * p0[1] + 3 * u * u * t * c1[1] + 3 * u * t * t * c2[1] + t ** 3 * p3[1]))

    # ---------- anillos ----------
    def ring(self, p, cx, cy, R=38, a0=180, col='k', double=(1, 3, 5)):
        """benceno: vértices p0..p5 (sin letra) en a0 + 60k grados; dobles enlaces dibujados por dentro"""
        for k in range(6):
            t = math.radians(a0 + 60 * k)
            self.atom(p + str(k), cx + R * math.cos(t), cy + R * math.sin(t), '', col=col)
        for k in range(6):
            self.bond(p + str(k), p + str((k + 1) % 6), col=col)
        for k in double:
            A, B = self.atoms[p + str(k)], self.atoms[p + str((k + 1) % 6)]
            f, sh = 0.76, 0.16
            ax, ay = cx + (A['x'] - cx) * f, cy + (A['y'] - cy) * f
            bx, by = cx + (B['x'] - cx) * f, cy + (B['y'] - cy) * f
            ax, ay, bx, by = ax + (bx - ax) * sh, ay + (by - ay) * sh, bx - (bx - ax) * sh, by - (by - ay) * sh
            self.items.append((1, f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{COL[col]}" stroke-width="1.7" stroke-linecap="round"/>'))

    # ---------- salida ----------
    def svg(self, pad=12, width=None):
        xs = [p[0] for p in self.pts]; ys = [p[1] for p in self.pts]
        x0, y0, x1, y1 = min(xs) - pad, min(ys) - pad, max(xs) + pad, max(ys) + pad
        w, h = x1 - x0, y1 - y0
        body = '\n'.join(s for _, s in sorted(self.items, key=lambda t: t[0]))
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.0f} {y0:.0f} {w:.0f} {h:.0f}" '
                f'width="{w:.0f}" height="{h:.0f}"><rect x="{x0:.0f}" y="{y0:.0f}" width="{w:.0f}" height="{h:.0f}" fill="white"/>\n{body}\n</svg>')


# ---------- fragmentos que se repiten ----------
def acyl(s, p, x, y, Z='Z', zcol='k', rlabel='R', Ocol='k', zlp='', zalign='l', ztag='Z', otag='O', ctag='C', rtag='R'):
    """R–C(=O)–Z en horizontal, con el C en (x, y). Devuelve nada; ids con prefijo p."""
    s.atom(p + rtag, x - 50, y, rlabel, align='r')
    s.atom(p + ctag, x, y, 'C')
    s.atom(p + otag, x, y - 52, 'O', col=Ocol, lp='w e')
    s.atom(p + ztag, x + 50, y, Z, col=zcol, lp=zlp, align=zalign)
    s.bond(p + rtag, p + ctag); s.bond(p + ctag, p + otag, 2); s.bond(p + ctag, p + ztag, 1)


def png(svg_path, png_path, scale=2):
    """SVG -> PNG con Chromium headless (nube: /opt/pw-browsers/chromium)."""
    import re, tempfile
    svg = open(svg_path, encoding='utf-8').read()
    w, h = (int(float(v)) for v in re.search(r'width="([\d.]+)" height="([\d.]+)"', svg).groups())
    html = os.path.join(tempfile.gettempdir(), 'mec_png.html')
    open(html, 'w', encoding='utf-8').write(f'<html><body style="margin:0;background:white">{svg}</body></html>')
    chrome = next((c for c in [os.environ.get('CHROME', ''), '/opt/pw-browsers/chromium',
                               r'C:/Program Files/Google/Chrome/Application/chrome.exe'] if c and os.path.exists(c)), 'chromium')
    subprocess.run([chrome, '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars',
                    f'--force-device-scale-factor={scale}', f'--window-size={w},{h}',
                    f'--screenshot={os.path.abspath(png_path)}', 'file://' + html],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
