# Compone gráfica + dibujo 3D del Tema 10 (gráfica arriba o a la izquierda, 3D debajo o al lado).
# uso: python compose_T10.py OUTDIR IMGDIR   (OUTDIR con las f10_*.png y las x10_*.png)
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
save(c('f10_difusion'), 'c10_difusion')
save(vs(c('f10_paisaje'), c('x10_encuentro'), 0.95), 'c10_paisaje')
save(vs(c('f10_kd'), c('x10_bb'), 0.6), 'c10_kd')
save(c('f10_aparatos'), 'c10_aparatos')
save(c('f10_itc'), 'c10_itc')
save(c('f10_itc_c'), 'c10_itc_c')
save(vs(c('f10_firmas'), c('x10_pr'), 0.6), 'c10_firmas')
save(c('f10_desplaz'), 'c10_desplaz')
save(vs(c('f10_spr'), c('x10_strep'), 0.5), 'c10_spr')
save(c('f10_il7'), 'c10_il7')
save(vs(c('f10_ionica'), c('x10_pcf'), 0.85), 'c10_ionica')
save(vs(c('f10_alascan'), c('x10_hot'), 0.8), 'c10_alascan')
save(c('f10_regimenes'), 'c10_regimenes')
save(vs(c('f10_csp'), c('x10_csp'), 0.75), 'c10_csp')
save(hs([c('f10_std'), c('x10_std')], 900), 'c10_std')
save(c('f10_fp'), 'c10_fp')
save(vs(c('f10_docking'), c('x10_haddock'), 0.85), 'c10_docking')
