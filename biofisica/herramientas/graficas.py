"""Gráficas en SVG para los apuntes (ejes, curvas calculadas de verdad, marcas y rótulos).
Las fracciones dentro de las gráficas se dibujan en vertical con frac()."""
import math
from dibujos3d import f, rotulo, linea

def frac(x, y, num, den, size=11, color='#222', anchor='middle', peso=400):
    """Fracción en vertical dentro de un SVG: (x,y) = centro de la raya."""
    w = max(len(_plano(num)), len(_plano(den))) * size * 0.52 + 4
    x0 = x - w / 2 if anchor == 'middle' else (x if anchor == 'start' else x - w)
    xc = x0 + w / 2
    return (f'<text x="{f(xc)}" y="{f(y - size*0.28)}" font-size="{size}" text-anchor="middle" fill="{color}" font-weight="{peso}">{num}</text>'
            f'<line x1="{f(x0)}" y1="{f(y)}" x2="{f(x0+w)}" y2="{f(y)}" stroke="{color}" stroke-width="1"/>'
            f'<text x="{f(xc)}" y="{f(y + size*0.95)}" font-size="{size}" text-anchor="middle" fill="{color}" font-weight="{peso}">{den}</text>')

def _plano(t):
    import re
    return re.sub(r'<[^>]+>', '', t)

class Graf:
    def __init__(self, x0, y0, w, h, xmin, xmax, ymin, ymax, fondo=None):
        self.x0, self.y0, self.w, self.h = x0, y0, w, h
        self.xmin, self.xmax, self.ymin, self.ymax = xmin, xmax, ymin, ymax
        self.s = []
        if fondo:
            self.s.append(f'<rect x="{f(x0)}" y="{f(y0)}" width="{f(w)}" height="{f(h)}" fill="{fondo}" rx="3"/>')

    def X(self, v):
        return self.x0 + (v - self.xmin) / (self.xmax - self.xmin) * self.w

    def Y(self, v):
        return self.y0 + self.h - (v - self.ymin) / (self.ymax - self.ymin) * self.h

    def ejes(self, xlab='', ylab='', x_en=None, y_en=None, flechas=True, color='#333'):
        """x_en: valor de y donde va el eje x (por defecto ymin). y_en: valor de x del eje y."""
        yx = self.Y(self.ymin if x_en is None else x_en)
        xy = self.X(self.xmin if y_en is None else y_en)
        self.s.append(linea(self.x0, yx, self.x0 + self.w + (6 if flechas else 0), yx, color, 1.2))
        self.s.append(linea(xy, self.y0 + self.h, xy, self.y0 - (6 if flechas else 0), color, 1.2))
        if flechas:
            ex, ey = self.x0 + self.w + 8, yx
            self.s.append(f'<path d="M{f(ex)},{f(ey)} l-7,-3.5 v7 Z" fill="{color}"/>')
            self.s.append(f'<path d="M{f(xy)},{f(self.y0-8)} l-3.5,7 h7 Z" fill="{color}"/>')
        if xlab:
            self.s.append(rotulo(self.x0 + self.w, yx + 26, xlab, 10.5, 'end', color))
        if ylab:
            self.s.append(rotulo(xy + 6, self.y0 - 6, ylab, 10.5, 'start', color))
        return self

    def ticks_x(self, vals, en=None, fmt=None, size=9.5, lab=True):
        yx = self.Y(self.ymin if en is None else en)
        for v in vals:
            x = self.X(v)
            self.s.append(linea(x, yx - 3, x, yx + 3, '#333', 1))
            if lab:
                self.s.append(rotulo(x, yx + 14, fmt(v) if fmt else _num(v), size, 'middle', '#444'))
        return self

    def ticks_y(self, vals, en=None, fmt=None, size=9.5):
        xy = self.X(self.xmin if en is None else en)
        for v in vals:
            y = self.Y(v)
            self.s.append(linea(xy - 3, y, xy + 3, y, '#333', 1))
            self.s.append(rotulo(xy - 6, y + 3.5, fmt(v) if fmt else _num(v), size, 'end', '#444'))
        return self

    def curva(self, fn, a=None, b=None, n=200, color='#9c2a1c', w=2.2, dash=None, op=1):
        a = self.xmin if a is None else a
        b = self.xmax if b is None else b
        pts = []
        for i in range(n + 1):
            x = a + (b - a) * i / n
            y = fn(x)
            if y is None:
                continue
            pts.append(f'{f(self.X(x))},{f(self.Y(y))}')
        d = f' stroke-dasharray="{dash}"' if dash else ''
        self.s.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round"{d} opacity="{op}"/>')
        return self

    def puntos(self, pts, color='#9c2a1c', r=3.2):
        for x, y in pts:
            self.s.append(f'<circle cx="{f(self.X(x))}" cy="{f(self.Y(y))}" r="{r}" fill="{color}"/>')
        return self

    def guia(self, x=None, y=None, color='#888', dash='4 3', hasta_x=None, hasta_y=None):
        if x is not None:
            yy = self.Y(y) if y is not None else self.y0
            self.s.append(linea(self.X(x), self.Y(self.ymin if hasta_y is None else hasta_y), self.X(x), yy, color, 1, dash))
        if y is not None:
            xx = self.X(x) if x is not None else self.x0 + self.w
            self.s.append(linea(self.X(self.xmin if hasta_x is None else hasta_x), self.Y(y), xx, self.Y(y), color, 1, dash))
        return self

    def texto(self, x, y, t, size=10, anchor='middle', color='#222', peso=400, dx=0, dy=0, italic=False):
        self.s.append(rotulo(self.X(x) + dx, self.Y(y) + dy, t, size, anchor, color, peso, italic))
        return self

    def raw(self, s):
        self.s.append(s)
        return self

    def svg(self):
        return ''.join(self.s)

def _num(v):
    if abs(v - round(v)) < 1e-9:
        v = int(round(v))
        return str(v).replace('-', '−')
    return (f'{v:g}').replace('.', ',').replace('-', '−')
