# Pone las etiquetas de una escena 3D FUERA del dibujo, con una flecha a lo que señalan, para que nunca tapen nada.
# uso: python extlabels.py DIR [nombre ...]   (lee DIR/nombre.png + DIR/nombre.labels.json, que escribe t6.js con "ext": true,
#      y sobrescribe DIR/nombre.png con la versión etiquetada; el original se guarda como nombre.raw.png)
import sys, os, json, glob, shutil, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image, ImageChops
D = sys.argv[1]
names = sys.argv[2:] or [os.path.basename(f)[:-12] for f in glob.glob(f'{D}/*.labels.json')]

def spread(vals, gap, lo, hi):
    """reparte posiciones ordenadas para que estén al menos a «gap» unas de otras"""
    idx = sorted(range(len(vals)), key=lambda i: vals[i]); out = list(vals)
    for k in range(1, len(idx)):
        if out[idx[k]] - out[idx[k-1]] < gap: out[idx[k]] = out[idx[k-1]] + gap
    over = (out[idx[-1]] - hi) if idx else 0
    if over > 0:
        for i in idx: out[i] -= over
    for k in range(len(idx) - 2, -1, -1):
        if out[idx[k+1]] - out[idx[k]] < gap: out[idx[k]] = out[idx[k+1]] - gap
    under = lo - out[idx[0]] if idx else 0
    if under > 0:
        for i in idx: out[i] += under
    return out

for n in names:
    raw = f'{D}/{n}.raw.png'
    if not os.path.exists(raw): shutil.copy(f'{D}/{n}.png', raw)
    im = Image.open(raw).convert('RGB'); J = json.load(open(f'{D}/{n}.labels.json'))
    sc = J['scale']; L = J['labels']
    if not L: shutil.copy(raw, f'{D}/{n}.png'); continue
    bb = ImageChops.difference(im, Image.new('RGB', im.size, 'white')).getbbox()
    x0, y0, x1, y1 = bb; cx, cy = (x0 + x1)/2, (y0 + y1)/2
    fsc = max(1.0, (x1 - x0)/1300)                           # imágenes muy anchas: letra algo mayor para que se lea igual
    fs = [max(9, l['s']*0.5*fsc) for l in L]                    # tamaño de letra (pt), proporcional al pedido en la escena
    lh = [f*200/72*1.25*(l['t'].count('\n') + 1) for f, l in zip(fs, L)]   # alto de cada etiqueta en px (dpi 200)
    side = []
    for l in L:
        ax, ay = l['x']*sc, l['y']*sc
        dx, dy = (ax - cx)/max(1, x1 - x0), (ay - cy)/max(1, y1 - y0)
        side.append(l['side'] if l.get('side') else 'r' if dx >= 0 and abs(dx) >= abs(dy)*0.8 else 'l' if dx < 0 and abs(dx) >= abs(dy)*0.8 else ('b' if dy > 0 else 't'))
    M = 40                                                     # margen entre el dibujo y las etiquetas (px)
    wtxt = {i: max(len(s) for s in L[i]['t'].split('\n'))*fs[i]*200/72*0.64 for i in range(len(L))}
    padL = max([wtxt[i] for i in range(len(L)) if side[i] == 'l'] + [0]) + (M if 'l' in side else 0)
    padR = max([wtxt[i] for i in range(len(L)) if side[i] == 'r'] + [0]) + (M if 'r' in side else 0)
    padT = max([lh[i] for i in range(len(L)) if side[i] == 't'] + [0]) + (M if 't' in side else 0)
    padB = max([lh[i] for i in range(len(L)) if side[i] == 'b'] + [0]) + (M if 'b' in side else 0)
    for sd in 'tb':                                            # etiquetas arriba/abajo más anchas que el dibujo: se ensancha el lienzo
        ii_ = [i for i in range(len(L)) if side[i] == sd]; need = (len(ii_)*(max([wtxt[i] for i in ii_] + [0]) + 14) + 16) - (x1 - x0) - padL - padR
        if need > 0: padL += need/2 + 10; padR += need/2 + 10
    W = (x1 - x0) + padL + padR + 20; H = (y1 - y0) + padT + padB + 20
    f = plt.figure(figsize=(W/200, H/200), dpi=200); a = f.add_axes([0, 0, 1, 1]); a.axis('off')
    a.set_xlim(0, W); a.set_ylim(H, 0)
    ox, oy = padL + 10 - x0, padT + 10 - y0                    # desplazamiento de la imagen en el lienzo
    a.imshow(im.crop(bb), extent=(padL + 10, padL + 10 + x1 - x0, padT + 10 + y1 - y0, padT + 10))
    for sd in 'lrtb':
        ii = [i for i in range(len(L)) if side[i] == sd]
        if not ii: continue
        if sd in 'lr':
            ys = spread([L[i]['y']*sc + oy for i in ii], max(lh[i] for i in ii) + 8, padT, H - padB)
            for i, y in zip(ii, ys):
                x = padL + 10 - M*0.6 if sd == 'l' else padL + 10 + (x1 - x0) + M*0.6
                a.annotate(L[i]['t'], xy=(L[i]['x']*sc + ox, L[i]['y']*sc + oy), xytext=(x, y), ha='right' if sd == 'l' else 'left', va='center',
                           fontsize=fs[i], color=L[i]['c'], fontweight='bold', arrowprops=dict(arrowstyle='-|>', color=L[i]['c'], lw=1.1, shrinkA=3, shrinkB=3))
        else:
            mw = max(wtxt[i] for i in ii); xs = spread([L[i]['x']*sc + ox for i in ii], mw + 14, mw/2 + 8, W - mw/2 - 8)
            for i, x in zip(ii, xs):
                y = padT + 10 - M*0.5 if sd == 't' else padT + 10 + (y1 - y0) + M*0.5
                a.annotate(L[i]['t'], xy=(L[i]['x']*sc + ox, L[i]['y']*sc + oy), xytext=(x, y), ha='center', va='bottom' if sd == 't' else 'top',
                           fontsize=fs[i], color=L[i]['c'], fontweight='bold', arrowprops=dict(arrowstyle='-|>', color=L[i]['c'], lw=1.1, shrinkA=3, shrinkB=3))
    f.savefig(f'{D}/{n}.png', dpi=200, facecolor='white'); plt.close(f); print('ok', n, ''.join(side))
