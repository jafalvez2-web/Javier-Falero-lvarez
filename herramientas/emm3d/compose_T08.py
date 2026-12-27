# Compone gráfica + dibujo 3D del Tema 8 (gráfica a la izquierda o arriba, 3D al lado o debajo).
# uso: python compose_T08.py OUTDIR IMGDIR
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
save(vs(c('f8_escalas'), c('x8_mov'), 0.92), 'c8_escalas')
save(vs(c('f8_bfac'), c('x8_bfac'), 0.9), 'c8_bfac')
save(vs(c('f8_t1t2'), c('f8_t1_3d'), 0.85), 'c8_t1t2')
save(vs(hs([c('f8_s2cono'), c('x8_s2')], 800), c('f8_modelfree'), 0.92), 'c8_s2')
save(c('f8_rex'), 'c8_rex')
save(vs(c('f8_ff'), c('x8_ff'), 0.95), 'c8_ff')
save(hs([c('f8_paisaje'), c('f8_paisaje3d')], 900), 'c8_paisaje')
save(c('f8_dt'), 'c8_dt')
save(hs([c('x8_impl'), c('x8_expl')], 900), 'c8_disolv')
save(c('f8_berendsen'), 'c8_berendsen')
save(vs(c('f8_rmsd'), hs([c('x8_rmsd'), c('x8_rg')], 900, 10), 1.0), 'c8_rmsd')
save(vs(c('f8_rmsf'), c('x8_rmsf'), 0.9), 'c8_rmsf')
save(c('f8_dssp'), 'c8_dssp')
save(hs([c('f8_sb'), c('x8_sb')], 900), 'c8_sb')
save(vs(c('f8_pca'), c('x8_pca'), 0.62), 'c8_pca')
save(c('f8_dic19'), 'c8_dic19')
save(hs([c('f8_dic19_rmsf'), c('x8_metal')], 900), 'c8_dic19_rmsf')
