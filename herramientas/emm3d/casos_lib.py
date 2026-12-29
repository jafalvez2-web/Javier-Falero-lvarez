# Figuras de «casos típicos»: dos casos por fila; arriba la gráfica esquemática, debajo la proteína en 3D numerada.
from comp import *
def mark(ax, x, y, col, n, ms=13):
    ax.plot(x, y, 'o', ms=ms, mfc='white', mec=col, mew=1.8, zorder=6, clip_on=False)
    ax.text(x, y, str(n), ha='center', va='center', fontsize=8.5, color=col, fontweight='bold', zorder=7, clip_on=False)
def clean(ax, xlabel, ylabel=None, logx=False):
    ax.spines[['top', 'right']].set_visible(False); ax.tick_params(labelsize=8)
    ax.set_xlabel(xlabel, fontsize=8.5, labelpad=1)
    if ylabel: ax.set_ylabel(ylabel, fontsize=8.5, labelpad=2)
    else: ax.set_yticks([]); ax.spines['left'].set_visible(False)
    if logx: ax.set_xscale('log')
def figure(cases, CR, fn, ncol=2, RH=3.4):
    """cases: dicts con title, draw(ax) -> [(x, y, color)], ims [(clave, color)], cap"""
    nrow = (len(cases) + ncol - 1)//ncol; W, Hh = 1/ncol, 1/nrow
    fig = plt.figure(figsize=(3.3*ncol, RH*nrow))
    for q, c in enumerate(cases):
        r, k = divmod(q, ncol); x0 = k*W; yb = 1 - (r + 1)*Hh
        if len(cases) % ncol and r == nrow - 1: x0 += W*(ncol - len(cases) % ncol)/2
        ax = fig.add_axes([x0 + 0.13*W, yb + Hh*0.56, W*0.80, Hh*0.30])
        pts = c['draw'](ax)
        for n, (x, y, col) in enumerate(pts): mark(ax, x, y, col, n + 1)
        ax.set_title(c['title'], fontsize=10, fontweight='bold', loc='left', pad=12, x=-0.1)
        ims = c['ims']; n = len(ims)
        for j, (a, col) in enumerate(ims):
            w = W*0.86/3; cx = x0 + W*0.5 + (j - (n - 1)/2)*w
            a2 = fig.add_axes([cx - w/2, yb + Hh*0.19, w, Hh*0.25]); a2.imshow(CR[a]); a2.axis('off')
            a2.text(0.5, -0.04, str(j + 1), transform=a2.transAxes, ha='center', va='top', fontsize=9.5, color=col, fontweight='bold')
        fig.text(x0 + W*0.5, yb + Hh*0.13, c['cap'], ha='center', va='top', fontsize=8.5)
    save(fig, fn)
def crops(groups):
    """groups: lista de listas de rutas que deben ir a la misma escala → dict nombre → imagen recortada"""
    out = {}
    for g in groups:
        for p, im in zip(g, union_crop(g)): out[p.split('/')[-1][:-4]] = im
    return out
