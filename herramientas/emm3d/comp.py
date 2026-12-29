# Ayudas para componer «gráfica + molécula debajo de su pico» con matplotlib.
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import ConnectionPatch
from PIL import Image, ImageChops
plt.rcParams['font.family'] = 'DejaVu Sans'
GR, BR = '#555555', '#8c7252'
def crop(fn, pad=8, thr=12):
    im = Image.open(fn).convert('RGB'); bb = ImageChops.difference(im, Image.new('RGB', im.size, 'white')).convert('L').point(lambda v: 255 if v > thr else 0).getbbox()
    return im.crop((max(bb[0]-pad, 0), max(bb[1]-pad, 0), min(bb[2]+pad, im.width), min(bb[3]+pad, im.height)))
def axes_clean(ax):
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=9)
def fig_xy(fig, ax, x, y): return fig.transFigure.inverted().transform(ax.transData.transform((x, y)))
def put(fig, im, cx, top, w=None, h=None):
    """pone la imagen con su centro horizontal en cx y su borde superior en top (coordenadas de figura)"""
    W, H = fig.get_size_inches(); ar = im.height/im.width
    if w is None: w = h/ar*H/W
    h = w*ar*W/H; a = fig.add_axes([cx - w/2, top - h, w, h]); a.imshow(np.asarray(im)); a.axis('off'); return a, top - h
def under_peak(fig, ax, x, ypk, im, label, color, top, scale, fs=9.5, ymin_axis=None, minw=0.0, cx=None):
    """molécula bajo el pico (x, ypk): línea discontinua del pico a la molécula y etiqueta debajo"""
    cx = fig_xy(fig, ax, x, ypk)[0] if cx is None else cx; W, H = fig.get_size_inches()
    w = max(im.width*scale/W, minw); a, bot = put(fig, im, cx, top, w=w)
    y0 = fig_xy(fig, ax, x, ax.get_ylim()[0])[1] if ymin_axis is None else ymin_axis
    fig.add_artist(ConnectionPatch(fig_xy(fig, ax, x, ypk), (cx, top + 0.005), 'figure fraction', 'figure fraction', color=color, lw=1.1, ls=':', zorder=5))
    fig.text(cx, bot - 0.01, label, ha='center', va='top', fontsize=fs, color=color, fontweight='bold')
    return bot
def save(fig, fn): fig.savefig(fn, dpi=150, bbox_inches='tight', facecolor='white', pil_kwargs={'quality': 90}); plt.close(fig); print('ok', fn.split('/')[-1])
def img_axes(fig, fn, rect):
    """muestra una imagen en un eje cuyas coordenadas son los píxeles de la imagen (para colgar moléculas de sus picos)"""
    im = Image.open(fn).convert('RGB'); a = fig.add_axes(rect); a.imshow(np.asarray(im)); a.set_xlim(0, im.width); a.set_ylim(im.height, 0); a.axis('off'); return a, im
def fig_for_image(fn, width_in, extra_h_in):
    im = Image.open(fn); h_img = width_in*im.height/im.width; H = h_img + extra_h_in
    fig = plt.figure(figsize=(width_in, H)); a, _ = img_axes(fig, fn, [0, extra_h_in/H, 1, h_img/H]); return fig, a, extra_h_in/H
def union_crop(fns, pad=10, thr=12):
    """recorta varias imágenes con el MISMO recuadro (el que las contiene a todas): así conservan la misma escala"""
    bbs = []
    for f in fns:
        im = Image.open(f).convert('RGB'); bbs.append(ImageChops.difference(im, Image.new('RGB', im.size, 'white')).convert('L').point(lambda v: 255 if v > thr else 0).getbbox())
    x0 = min(b[0] for b in bbs) - pad; y0 = min(b[1] for b in bbs) - pad; x1 = max(b[2] for b in bbs) + pad; y1 = max(b[3] for b in bbs) + pad
    out = []
    for f in fns:
        im = Image.open(f).convert('RGB'); out.append(im.crop((max(x0, 0), max(y0, 0), min(x1, im.width), min(y1, im.height))))
    return out
def row(fig, ims, labels, colors, cxs, top, w, fs=9.5, sources=None, ax=None):
    """fila de dibujos (misma anchura) con su etiqueta debajo; sources = puntos (x, y) del eje ax de los que sale una línea a cada dibujo"""
    bots = []
    for i, (im, lab, c, cx) in enumerate(zip(ims, labels, colors, cxs)):
        a, bot = put(fig, im, cx, top, w=w); fig.text(cx, bot - 0.008, lab, ha='center', va='top', fontsize=fs, color=c, fontweight='bold'); bots.append(bot)
        if sources is not None and sources[i] is not None:
            fig.add_artist(ConnectionPatch(fig_xy(fig, ax, *sources[i]), (cx, top + 0.004), 'figure fraction', 'figure fraction', color=c, lw=1.1, ls=':', zorder=5))
    return min(bots)
