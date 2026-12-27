# Compone las gráficas del Tema 4 con su 3D al lado. uso: python compose_T04b.py OUT3D IMGDIR
import sys, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image, ImageChops
O, I = sys.argv[1], sys.argv[2]
def crop(fn, pad=14):
    im = Image.open(fn).convert('RGB'); bb = ImageChops.difference(im, Image.new('RGB', im.size, 'white')).getbbox()
    return im.crop((max(bb[0]-pad, 0), max(bb[1]-pad, 0), min(bb[2]+pad, im.width), min(bb[3]+pad, im.height)))
def panel(name, graph, cells, ncol=1, gw=None, title3d=None):
    """gráfica a la izquierda; a la derecha, una rejilla de escenas 3D (cada una con su título)."""
    g = crop(graph); nrow = (len(cells)+ncol-1)//ncol
    H = 4.4; gw = gw or H*g.width/g.height
    cw = H/nrow*1.05 if nrow > 1 else H*(0.62 if ncol > 1 else 1.0)
    f = plt.figure(figsize=(gw + cw*ncol + 0.3, H))
    W = gw + cw*ncol + 0.3
    a = f.add_axes([0, 0, gw/W, 1]); a.imshow(g); a.axis('off')
    for k, (fn, t) in enumerate(cells):
        r, c = divmod(k, ncol)
        b = f.add_axes([(gw+0.3+c*cw)/W, 1-(r+1)/nrow + (0.12 if nrow == 1 and ncol > 1 else 0), cw/W, 1/nrow*0.86 - (0.24 if nrow == 1 and ncol > 1 else 0)]); b.imshow(crop(f'{O}/{fn}.png')); b.axis('off')
        b.set_title(t, fontsize=9.5, color='#5a4630', fontweight='bold')
    f.savefig(f'{I}/{name}.jpg', dpi=200, bbox_inches='tight', pil_kwargs={'quality': 92}); plt.close(f); print('ok', name)
J = lambda n: f'{I}/{n}.jpg'
panel('c4_montaje', J('f4_montaje'), [('x4b_montaje', 'El mismo montaje en 3D')], gw=6.4)
panel('c4_resta', J('f4_resta'), [('x4b_tampon', 'solo tampón'), ('x4b_muestra', 'tampón + proteína')], ncol=2)
panel('c4_formas', J('f4_formas'), [('x4b_lyz', 'lisozima (roja)'), ('x4b_cam', 'calmodulina (azul)'), ('x4b_rsl', 'trímero RSL (verde)'), ('x4b_coil', 'desplegada (naranja)')], ncol=2)
panel('c4_I0', J('f4_I0'), [('x4b_rsl_a', '1 subunidad (azul claro)'), ('x4b_rsl', 'trímero: 3× masa → 3× I(0)')], ncol=1)
panel('c4_guinier', J('f4_guinier'), [('x4b_lyz', 'muestra buena:\nmoléculas sueltas'), ('x4b_agreg', 'con agregados: unas\npocas partículas enormes')], ncol=2)
panel('c4_kratky', J('f4_kratky'), [('x4b_lyz', 'plegada y compacta:\ncampana'), ('x4b_cam', 'dos dominios:\ndos jorobas'), ('x4b_coil', 'desplegada:\nmeseta que no baja')], ncol=3)
panel('c4_pr', J('f4_pr'), [('x4b_lyz', 'lisozima: Dmax 44 Å'), ('x4b_cam', 'calmodulina: Dmax 64 Å'), ('x4b_rsl', 'trímero de RSL'), ('x4b_coil', 'desplegada: cola larga')], ncol=2)
panel('c4_ene25', J('f4_ene25_idea'), [('x4b_rsl', 'RSL* + Q7:\nsigue siendo un trímero'), ('x4b_lamina', 'RSLex* + Q7:\nel Q7 une trímeros')], ncol=2)
panel('c4_ajuste', J('f4_ajuste'), [], ncol=1) if False else None
