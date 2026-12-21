import sys, glob, os
from PIL import Image, ImageDraw
fs = sorted(glob.glob(sys.argv[1])); n = len(fs); cols = 5; W = 320; H = 256
rows = (n + cols - 1) // cols
S = Image.new('RGB', (cols*W, rows*(H+18)), 'white'); d = ImageDraw.Draw(S)
for i, f in enumerate(fs):
    im = Image.open(f).convert('RGB'); im.thumbnail((W, H))
    x, y = (i % cols)*W, (i//cols)*(H+18)
    S.paste(im, (x, y+18)); d.text((x+4, y+2), os.path.basename(f), fill='black')
S.save(sys.argv[2])
