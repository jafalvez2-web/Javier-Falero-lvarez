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
    for k, cell in enumerate(cells):
        fn, t = cell[:2]; col = cell[2] if len(cell) > 2 else '#5a4630'
        r, c = divmod(k, ncol)
        b = f.add_axes([(gw+0.3+c*cw)/W, 1-(r+1)/nrow + (0.12 if nrow == 1 and ncol > 1 else 0), cw/W, 1/nrow*0.86 - (0.24 if nrow == 1 and ncol > 1 else 0)]); b.imshow(crop(f'{O}/{fn}.png')); b.axis('off')
        b.set_title(t, fontsize=10, color=col, fontweight='bold')
    f.savefig(f'{I}/{name}.jpg', dpi=200, bbox_inches='tight', pil_kwargs={'quality': 92}); plt.close(f); print('ok', name)
J = lambda n: f'{I}/{n}.jpg'
RED, BLU, GRN, ORA, TUR, K = '#e8202a', '#1f3fd1', '#1a8a3a', '#e08a10', '#18b4c8', '#222222'
panel('c4_montaje', J('f4_montaje'), [('x4b_montaje', 'El mismo montaje en 3D')], gw=6.4)
panel('c4_resta', J('f4_resta'), [('x4b_tampon', 'solo tampón\n(curva roja)', RED), ('x4b_muestra', 'tampón (curva roja) + proteína\n(azul) = curva negra', K)], ncol=2)
panel('c4_formas', J('f4_formas'), [('x4b_lyz', 'lisozima (roja)', RED), ('x4b_cam', 'calmodulina (azul)', BLU), ('x4b_rsl', 'trímero RSL (verde)', GRN), ('x4b_coil', 'desplegada (naranja)', ORA)], ncol=2)
panel('c4_I0', J('f4_I0'), [('x4b_rsl_a', '1 subunidad (turquesa)', TUR), ('x4b_rsl', 'trímero (verde): 3× masa → 3× I(0)', GRN)], ncol=1)
panel('c4_guinier', J('f4_guinier'), [('x4b_lyz_k', 'muestra buena (negra):\nmoléculas sueltas', K), ('x4b_agreg', 'con agregados (roja):\nunas pocas partículas enormes', RED), ('x4b_repul', 'repulsión (azul): muy\nconcentrada, se reparten', BLU)], ncol=3)
panel('c4_kratky', J('f4_kratky'), [('x4b_lyz', 'plegada (roja):\ncampana', RED), ('x4b_cam', 'dos dominios (azul):\ndos jorobas', BLU), ('x4b_coil', 'desplegada (naranja):\nmeseta que no baja', ORA)], ncol=3)
panel('c4_pr', J('f4_pr'), [('x4b_lyz', 'lisozima (roja): Dmax 44 Å', RED), ('x4b_cam', 'calmodulina (azul): Dmax 64 Å', BLU), ('x4b_rsl', 'trímero de RSL (verde)', GRN), ('x4b_coil', 'desplegada (naranja): cola larga', ORA)], ncol=2)
panel('c4_ene25', J('f4_ene25_idea'), [('x4b_rsl_y', 'RSL* + Q7 (verde claro):\nsigue siendo un trímero', '#7f9f20'), ('x4b_lamina', 'RSLex* + Q7 (verde oscuro):\nel Q7 une trímeros', '#2e9a2e')], ncol=2)
