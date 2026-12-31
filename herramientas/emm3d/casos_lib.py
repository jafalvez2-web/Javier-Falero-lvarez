# Figuras de «casos típicos»: dos casos por fila; arriba la gráfica, debajo la proteína en 3D.
# Regla: sin numeritos. Cada curva lleva su NOMBRE en su color, y bajo cada proteína va el MISMO nombre en el MISMO color.
from comp import *
def lab(ax, x, y, col, text, dx=0, dy=9, ha='center', dot=True):
    """nombre de una curva/pico/banda: punto en (x, y) y el texto desplazado (dx, dy) puntos"""
    if dot: ax.plot(x, y, 'o', ms=4.5, color=col, zorder=6, clip_on=False)
    va = 'bottom' if dy >= 0 else 'top'
    ax.annotate(text, (x, y), xytext=(dx, dy), textcoords='offset points', ha=ha, va=va, fontsize=8, color=col, fontweight='bold', zorder=7,
                annotation_clip=False, arrowprops=dict(arrowstyle='-', color=col, lw=0.7, shrinkA=0, shrinkB=2) if (abs(dx) > 12 or abs(dy) > 14) else None)
def note(ax, text, loc='tr'):
    """nota gris para la línea/curva de referencia"""
    x, ha = (0.99, 'right') if loc[1] == 'r' else (0.01, 'left'); y, va = (0.99, 'top') if loc[0] == 't' else (0.03, 'bottom')
    ax.text(x, y, text, transform=ax.transAxes, ha=ha, va=va, fontsize=7.5, color='#777')
def clean(ax, xlabel, ylabel=None, logx=False):
    ax.spines[['top', 'right']].set_visible(False); ax.tick_params(labelsize=8)
    ax.set_xlabel(xlabel, fontsize=8.5, labelpad=1)
    if ylabel: ax.set_ylabel(ylabel, fontsize=8.5, labelpad=2)
    else: ax.set_yticks([]); ax.spines['left'].set_visible(False)
    if logx: ax.set_xscale('log')
def figure(cases, CR, fn, ncol=2, RH=3.5):
    """cases: dicts con title, draw(ax) [dibuja y pone los nombres con lab()], ims [(clave, color, nombre)], cap"""
    nrow = (len(cases) + ncol - 1)//ncol; W, Hh = 1/ncol, 1/nrow
    fig = plt.figure(figsize=(3.3*ncol, RH*nrow))
    for q, c in enumerate(cases):
        r, k = divmod(q, ncol); x0 = k*W; yb = 1 - (r + 1)*Hh
        if len(cases) % ncol and r == nrow - 1: x0 += W*(ncol - len(cases) % ncol)/2
        if k and not (len(cases) % ncol and r == nrow - 1):
            fig.add_artist(matplotlib.lines.Line2D([x0, x0], [yb + Hh*0.05, yb + Hh*0.95], color='#d0d0d0', lw=0.8))
        ax = fig.add_axes([x0 + 0.13*W, yb + Hh*0.55, W*0.80, Hh*0.29])
        c['draw'](ax)
        ax.set_title(c['title'], fontsize=10, fontweight='bold', loc='left', pad=12, x=-0.1)
        ims = c['ims']; n = len(ims)
        for j, (a, col, name) in enumerate(ims):
            w = W*0.86/max(n, 2.6); cx = x0 + W*0.5 + (j - (n - 1)/2)*w
            a2 = fig.add_axes([cx - w/2, yb + Hh*0.20, w, Hh*0.24]); a2.imshow(CR[a]); a2.axis('off')
            a2.text(0.5, -0.03, name, transform=a2.transAxes, ha='center', va='top', fontsize=8, color=col, fontweight='bold', linespacing=1.0)
        fig.text(x0 + W*0.5, yb + Hh*0.10, c['cap'], ha='center', va='top', fontsize=8.5)
    save(fig, fn)
def crops(groups):
    """groups: lista de listas de rutas que deben ir a la misma escala → dict nombre → imagen recortada"""
    out = {}
    for g in groups:
        for p, im in zip(g, union_crop(g)): out[p.split('/')[-1][:-4]] = im
    return out
def gray(im):
    """versión en gris de una proteína (para la referencia, que va en gris en las gráficas)"""
    a = np.asarray(im).astype(float); L = a[..., :3].mean(-1, keepdims=True); g = 255 - (255 - L)*0.55
    return np.repeat(g, 3, -1).astype(np.uint8)
