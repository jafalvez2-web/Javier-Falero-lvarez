# Compone gráfica + dibujo 3D del Tema 7 (gráfica a la izquierda o arriba, 3D al lado o debajo).
# uso: python compose_T07.py OUTDIR IMGDIR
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
save(hs([c('f7_zeeman'), c('f7_espines3d')], 900), 'c7_zeeman')
save(hs([c('f7_fid'), c('f7_pulso3d')], 900), 'c7_pulso')
save(vs(c('f7_relax'), c('f7_t1t2_3d'), 0.95), 'c7_relax')
save(vs(c('f7_tauc'), c('x7_tamano'), 0.75), 'c7_tauc')
save(hs([c('f7_1d'), c('x7_grupos')], 900), 'c7_1d')
save(vs(c('f7_hsqc'), hs([c('x7_nh_pleg'), c('x7_nh_desp')], 900), 0.9), 'c7_hsqc')
save(hs([c('f7_inter'), vs(c('x7_libre'), c('x7_unida'), 1.0)], 1300), 'c7_inter')
save(c('f7_valor'), 'c7_valor')
save(vs(c('f7_csp'), c('x7_csp_sup'), 0.45), 'c7_csp')
save(vs(c('f7_pre'), c('x7_pre'), 0.62), 'c7_pre')
save(hs([c('f7_karplus'), c('x7_phi')], 900), 'c7_karplus')
save(hs([c('f7_noe'), c('x7_noe')], 900), 'c7_noe')
save(vs(c('f7_ssnoe'), hs([c('x7_ss_h'), c('x7_ss_b')], 800), 0.95), 'c7_ssnoe')
save(vs(c('f7_conjunto'), c('x7_conjunto'), 0.9), 'c7_conjunto')
