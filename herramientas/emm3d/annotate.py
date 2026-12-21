"""Pone etiquetas tipo libro (recuadro fuera de la proteína + línea al sitio) sobre un render de render.js.
Uso: python3 annotate.py out_dir name [name ...]  -> escribe out_dir/name_lab.png
Lee out_dir/name.png y out_dir/name.json (posiciones en pantalla que guarda render.js con "callout": true).
"""
import sys, json, os
from PIL import Image, ImageDraw, ImageFont, ImageChops

FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
SCALE = 2  # deviceScaleFactor de render.js


def font(sz):
    try:
        return ImageFont.truetype(FONT, sz)
    except OSError:
        return ImageFont.load_default()


def darker(hexcol, f=0.55):
    h = hexcol.lstrip('#'); r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return (int(r * f), int(g * f), int(b * f))


def annotate(d, name):
    im = Image.open(os.path.join(d, name + '.png')).convert('RGB')
    labs = json.load(open(os.path.join(d, name + '.json')))
    bb = ImageChops.difference(im, Image.new('RGB', im.size, 'white')).getbbox()
    pad = 20
    x0, y0, x1, y1 = max(bb[0] - pad, 0), max(bb[1] - pad, 0), min(bb[2] + pad, im.width), min(bb[3] + pad, im.height)
    core = im.crop((x0, y0, x1, y1))
    W, H = core.size
    f = font(max(30, int(0.042 * max(W, H))))
    lh = f.size + 22
    pts = []
    for L in labs:
        ax = L['pos']['x'] * SCALE - x0; ay = L['pos']['y'] * SCALE - y0
        tw = f.getbbox(L['text'])[2] + 24
        pts.append(dict(L=L, ax=ax, ay=ay, tw=tw))
    left = [p for p in pts if p['ax'] < W / 2]; right = [p for p in pts if p['ax'] >= W / 2]
    mL = max([p['tw'] for p in left], default=0) + (60 if left else 20)
    mR = max([p['tw'] for p in right], default=0) + (60 if right else 20)
    Htot = max(H, lh * max(len(left), len(right)) + 40)
    canvas = Image.new('RGB', (W + mL + mR, Htot), 'white')
    oy = (Htot - H) // 2
    canvas.paste(core, (mL, oy))
    dr = ImageDraw.Draw(canvas)

    def place(col, side):
        col.sort(key=lambda p: p['ay'])
        ys = [p['ay'] + oy for p in col]
        # separa las etiquetas para que no se pisen
        for _ in range(200):
            moved = False
            for i in range(1, len(ys)):
                if ys[i] - ys[i - 1] < lh:
                    dlt = (lh - (ys[i] - ys[i - 1])) / 2 + 0.5
                    ys[i - 1] -= dlt; ys[i] += dlt; moved = True
            ys = [min(max(y, lh / 2 + 4), Htot - lh / 2 - 4) for y in ys]
            if not moved:
                break
        for p, y in zip(col, ys):
            bg = p['L'].get('bg', '#eeeeee'); ec = darker(bg)
            tw = p['tw']
            if side == 'L':
                bx0 = mL - 40 - tw; bx1 = mL - 40; lx = bx1
            else:
                bx0 = mL + W + 40; bx1 = bx0 + tw; lx = bx0
            ax, ay = p['ax'] + mL, p['ay'] + oy
            dr.line([(lx, y), (ax, ay)], fill=ec, width=4)
            dr.ellipse([ax - 9, ay - 9, ax + 9, ay + 9], fill=ec, outline='white', width=2)
            dr.rounded_rectangle([bx0, y - lh / 2 + 6, bx1, y + lh / 2 - 6], radius=10, fill=bg, outline=ec, width=3)
            dr.text(((bx0 + bx1) / 2, y), p['L']['text'], fill='black', font=f, anchor='mm')

    place(left, 'L'); place(right, 'R')
    canvas.save(os.path.join(d, name + '_lab.png'))


if __name__ == '__main__':
    for n in sys.argv[2:]:
        annotate(sys.argv[1], n)
        print('ok', n)
