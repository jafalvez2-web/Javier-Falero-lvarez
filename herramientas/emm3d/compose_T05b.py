# Compone las gráficas del Tema 5 con su 3D al lado. uso: python compose_T05b.py OUT3D IMGDIR
import sys, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image, ImageChops
O, I = sys.argv[1], sys.argv[2]
def crop(fn, pad=14):
    im = Image.open(fn).convert('RGB'); bb = ImageChops.difference(im, Image.new('RGB', im.size, 'white')).getbbox()
    return im.crop((max(bb[0]-pad, 0), max(bb[1]-pad, 0), min(bb[2]+pad, im.width), min(bb[3]+pad, im.height)))
def panel(name, graph, cells, ncol=1, gw=None, title3d=None, shrink=0.12, cwf=0.62):
    """gráfica a la izquierda; a la derecha, una rejilla de escenas 3D (cada una con su título)."""
    g = crop(graph); nrow = (len(cells)+ncol-1)//ncol
    H = 4.4; gw = gw or H*g.width/g.height
    cw = H/nrow*1.05 if nrow > 1 else H*(cwf if ncol > 1 else 1.0)
    f = plt.figure(figsize=(gw + cw*ncol + 0.3, H))
    W = gw + cw*ncol + 0.3
    a = f.add_axes([0, 0, gw/W, 1]); a.imshow(g); a.axis('off')
    for k, (fn, t) in enumerate(cells):
        r, c = divmod(k, ncol)
        b = f.add_axes([(gw+0.3+c*cw)/W, 1-(r+1)/nrow + (shrink if nrow == 1 and ncol > 1 else 0), cw/W, 1/nrow*0.86 - (2*shrink if nrow == 1 and ncol > 1 else 0)]); b.imshow(crop(f'{O}/{fn}.png')); b.axis('off')
        b.set_title(t, fontsize=9.5, color='#5a4630', fontweight='bold')
    f.savefig(f'{I}/{name}.jpg', dpi=200, bbox_inches='tight', pil_kwargs={'quality': 92}); plt.close(f); print('ok', name)
J = lambda n: f'{I}/{n}.jpg'
panel('c5_temsem', J('d13'), [('x5b_tem', 'TEM: atraviesa la muestra'), ('x5b_sem', 'SEM: barre la superficie')], ncol=2, shrink=0, cwf=0.75)
panel('c5_tincion', J('f5_tincion'), [('x5b_tincion', 'tinción negativa: sal de\nuranilo (negra) alrededor'), ('x5b_hielo', 'crio-EM: proteína\nen hielo vítreo')], ncol=2)
panel('c5_tomo', J('d32'), [('x5b_tomo_0', ''), ('x5b_tomo_60', ''), ('x5b_tomo_120', '')], ncol=3)
panel('c5_cristal2d', J('d44'), [('x5b_cristal2d', 'cristal 2D de bacteriorrodopsina\n(trímeros en el plano de la membrana)')], gw=None)
