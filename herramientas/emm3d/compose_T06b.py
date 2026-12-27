# Compone los dibujos nuevos del Tema 6 (calidad de datos, Rfree, ocupación, residuos invisibles). uso: python compose_T06b.py OUT3D IMGDIR
import sys, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image, ImageChops
O, I = sys.argv[1], sys.argv[2]
def crop(fn, pad=14):
    im = Image.open(fn).convert('RGB'); bb = ImageChops.difference(im, Image.new('RGB', im.size, 'white')).getbbox()
    return im.crop((max(bb[0]-pad, 0), max(bb[1]-pad, 0), min(bb[2]+pad, im.width), min(bb[3]+pad, im.height)))
def row(name, cells, H=3.3, arrows=False, graph=None, gw=None):
    """cells: (png3d | callable(ax), título, color). graph: imagen a la izquierda."""
    ims = [crop(f'{O}/{c[0]}.png' if not c[0].startswith('f6') else f'{O}/{c[0]}.jpg') if isinstance(c[0], str) else None for c in cells]
    ws = [H*0.95*(im.width/im.height if im else 1.25) for im in ims]
    ws = [min(max(w, H*0.75), H*1.7) for w in ws]
    g = crop(graph) if graph else None
    gw = gw or (H*1.12*g.width/g.height if g else 0)
    gap = 0.45 if arrows else 0.15
    W = gw + sum(ws) + gap*(len(cells)) + 0.1
    f = plt.figure(figsize=(W, H*1.12))
    x = 0
    if g is not None:
        a = f.add_axes([0, 0, gw/W, 1]); a.imshow(g); a.axis('off'); x = gw + gap
    for k, (c, im, w) in enumerate(zip(cells, ims, ws)):
        a = f.add_axes([x/W, 0, w/W, 0.84])
        if im is not None: a.imshow(im); a.axis('off')
        else: c[0](a)
        a.set_title(c[1], fontsize=10, color=c[2] if len(c) > 2 else '#5a4630', fontweight='bold')
        if arrows and k < len(cells)-1:
            f.text((x + w + gap/2)/W, 0.42, '→', fontsize=26, ha='center', va='center', color='#8c7252')
        x += w + gap
    f.savefig(f'{I}/{name}.jpg', dpi=200, bbox_inches='tight', pil_kwargs={'quality': 92}); plt.close(f); print('ok', name)
import shutil
RED, BLU, ORA, K = '#e8202a', '#1f5fbf', '#d07000', '#222222'
shutil.copy(f'{O}/f6_datos.jpg', f'{I}/f6_datos.jpg')
row('c6_rfree', [('f6_rfree_set', 'Las reflexiones medidas, repartidas', K)], graph=f'{I}/f6_rfree.jpg')
row('c6_ocup', [('x6_ocup', 'Ocupación: Glu129 de la FABP4 (7FWS)\nen dos conformaciones, A (azul) y B (naranja)', K)], H=3.0)
row('c6_invis', [('x6_invis_cristal', 'En el cristal: la cola (roja) está\nen una posición distinta en cada celdilla', RED), ('x6_invis_modelo', 'En el modelo: esos residuos\nno tienen densidad y no se ponen', BLU)], arrows=True)
