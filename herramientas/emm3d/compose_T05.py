# Compone las escenas 3D del Tema 5 con títulos. uso: python compose_T05.py OUTDIR
import sys, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image, ImageChops
O = sys.argv[1]
def crop(fn, pad=20):
    im = Image.open(fn).convert('RGB'); bg = Image.new('RGB', im.size, 'white'); bb = ImageChops.difference(im, bg).getbbox()
    return im.crop((max(bb[0]-pad, 0), max(bb[1]-pad, 0), min(bb[2]+pad, im.width), min(bb[3]+pad, im.height)))
def sv(f, n): f.savefig(f'{O}/{n}.jpg', dpi=200, bbox_inches='tight', pil_kwargs={'quality': 92}); plt.close(f); print('ok', n)
tit = {2: '2 Å: se ven las cadenas laterales', 4: '4 Å: hélices como tubos;\nlas cadenas laterales, apenas', 8: '8 Å: hélices como cilindros lisos;\nya no se ve la cadena', 15: '15 Å: solo la forma\n(como en tinción negativa)'}
f, ax = plt.subplots(1, 4, figsize=(13, 4.0))
for a, R in zip(ax, [2, 4, 8, 15]):
    a.imshow(crop(f'{O}/x5_res_{R}.png')); a.axis('off'); a.set_title(tit[R], fontsize=11)
sv(f, 'x5_res')
f = plt.figure(figsize=(9, 6)); a = f.add_axes([0, 0, 1, 1]); a.imshow(crop(f'{O}/x5_hielo.png')); a.axis('off'); sv(f, 'x5_hielo_c')
Pj = np.load(f'{O}/groel_proj.npy')
f, ax = plt.subplots(1, 4, figsize=(13, 3.6), gridspec_kw={'width_ratios': [1, 0.8, 1, 0.8]})
for i, (fn, t3, t2) in enumerate([('x5_groel_top', 'GroEL vista desde arriba\n(eje de simetría 7 hacia el haz)', 'su proyección:\nanillo de 7 subunidades'),
                                   ('x5_groel_side', 'GroEL vista de lado', 'su proyección:\n4 bandas (2 anillos × 2 dominios)')]):
    ax[2*i].imshow(crop(f'{O}/{fn}.png')); ax[2*i].set_title(t3, fontsize=10.5)
    ax[2*i+1].imshow(Pj[i].T[24:104, 24:104], cmap='gray', origin='lower'); ax[2*i+1].set_title(t2, fontsize=10.5)
for a in ax: a.axis('off')
sv(f, 'x5_groel')
