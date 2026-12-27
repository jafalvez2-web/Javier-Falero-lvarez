# Compone gráfica + dibujo 3D del Tema 9 (gráfica a la izquierda o arriba, 3D al lado o debajo).
# uso: python compose_T09.py OUTDIR IMGDIR
import sys
from PIL import Image, ImageChops
O, I = sys.argv[1], sys.argv[2]
def crop(n, pad=20):
    im = Image.open(f'{O}/{n}.png').convert('RGB'); bb = ImageChops.difference(im, Image.new('RGB', im.size, 'white')).getbbox()
    return im.crop((max(bb[0]-pad, 0), max(bb[1]-pad, 0), min(bb[2]+pad, im.width), min(bb[3]+pad, im.height)))
def hs(ims, H, gap=40):
    ims = [im.resize((int(im.width*H/im.height), H), Image.LANCZOS) for im in ims]
    W = sum(im.width for im in ims) + gap*(len(ims)-1); out = Image.new('RGB', (W, H), 'white'); x = 0
    for im in ims: out.paste(im, (x, 0)); x += im.width + gap
    return out
def vs(top, bot, frac=0.8, gap=30):
    W = top.width; b = bot.resize((int(W*frac), int(bot.height*W*frac/bot.width)), Image.LANCZOS)
    out = Image.new('RGB', (W, top.height + gap + b.height), 'white'); out.paste(top, (0, 0)); out.paste(b, ((W - b.width)//2, top.height + gap)); return out
def save(im, n): im.save(f'{I}/{n}.jpg', quality=90); print('ok', n, im.size)
c = crop
save(vs(c('f9_anfinsen'), c('x9_rnasa'), 0.8), 'c9_anfinsen')
save(vs(c('f9_estados'), c('x9_nid'), 0.95), 'c9_estados')
save(vs(c('f9_espectros'), c('x9_nd'), 0.8), 'c9_espectros')
save(vs(c('f9_dG'), c('x9_m'), 0.8), 'c9_dG')
save(vs(c('f9_termica'), c('x9_mb'), 0.75), 'c9_termica')
save(vs(c('f9_dsc'), hs([c('x9_hidr'), c('x9_agreg')], 700), 0.85), 'c9_dsc')
save(c('f9_estab'), 'c9_estab')
save(vs(c('f9_contrib'), c('x9_inter'), 0.85), 'c9_contrib')
save(c('f9_paisaje'), 'c9_paisaje')
save(hs([c('f9_mecan'), c('x9_nuc')], 800), 'c9_mecan')
save(c('f9_chevron'), 'c9_chevron')
save(c('f9_energia'), 'c9_energia')
save(vs(c('f9_phi'), c('x9_phi'), 0.55), 'c9_phi')
save(vs(c('f9_co'), hs([c('x9_co_a'), c('x9_co_b')], 700), 0.95), 'c9_co')
save(vs(c('f9_hdx'), hs([c('x9_hdx'), c('x9_apomb')], 700), 0.85), 'c9_hdx')
save(c('f9_dic19'), 'c9_dic19')
save(vs(c('f9_tmdist'), c('x9_nid'), 0.85), 'c9_tmdist')
save(c('x9_col'), 'c9_col')
