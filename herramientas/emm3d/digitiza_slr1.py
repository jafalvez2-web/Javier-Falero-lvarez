# Calca las curvas de la SEC de SLR1 de la foto del examen (img/emm02/ex_slr1_sec.jpg, ya limpia) y guarda sus coordenadas.
import numpy as np, json
from PIL import Image
from PIL import ImageFilter
ph = Image.open('img/emm02/ex_slr1_foto.jpg').convert('RGB').resize((904, 1044), Image.LANCZOS)   # recorte de la foto del examen, a 2x
q = np.array(ph).astype(float); red = (q[..., 0] - q[..., 1] > 40) & (q[..., 0] - q[..., 2] > 30)
L = Image.fromarray(q.mean(2).astype('uint8'))
bg = np.array(L.filter(ImageFilter.MaxFilter(21)).filter(ImageFilter.GaussianBlur(25))).astype(float)
a = (np.array(L).astype(float) / np.maximum(bg, 1)); a[red] = 1; a = (a * 255).astype(int)
bl_left = [155, 242, 333, 425, 523, 617, 718, 812, 913]      # línea base de cada fila en x=500
bl_right = [None, None, None, 425, 520, 613, 710, 802, 900]  # en x=850
tilt = np.mean([(r - l) / 350 for l, r in zip(bl_left, bl_right) if r])
xs_lab = np.array([481, 588.5, 688, 779.5, 884.]); vs = np.array([10, 12.5, 15, 17.5, 20])
k, b0 = np.polyfit(xs_lab, vs, 1); mL = lambda x: k * x + b0
M0 = a < 222
def runs(col):
    r = []; y = 0
    while y < len(col):
        if col[y]:
            y0 = y
            while y < len(col) and col[y]: y += 1
            r.append((y0, y - 1))
        y += 1
    return r
MARCAS = {2: [(538, 556)], 4: [(546, 560), (568, 592)], 6: [(626, 652), (668, 696)], 8: [(601, 619)]}
PICOS = {2: [(545, 265)], 4: [(577.5, 452)], 6: [(640, 652)], 8: [(610, 842)]}
left = [153, 240, 331, 424, 522, 617, 717, 813, 913]
out = []
for i, yl in enumerate(left):
    x = 500; cur = None
    r0 = [q for q in runs(M0[:, x]) if abs((q[0] + q[1]) / 2 - yl) < 8]; cur = r0[0]
    X = [x]; T = [cur[0]]; Bt = [cur[1]]
    salto = False
    for x in range(501, 878):
        if any(x0 <= x <= x1 for x0, x1 in MARCAS.get(i, [])): salto = True; continue
        if salto:
            cand = [q for q in runs(M0[:, x]) if q[1] - q[0] < 45 and q[0] > cur[0] - 5 and q[0] < cur[1] + 60]; cand = cand[:1]; salto = False
        else:
            cand = [q for q in runs(M0[:, x]) if q[0] <= cur[1] + 2 and q[1] >= cur[0] - 2]
        if not cand: continue
        cur = min(cand, key=lambda q: abs(q[0] - cur[0]) + abs(q[1] - cur[1]))
        if cur[1] - cur[0] > 160: break
        X.append(x); T.append(cur[0]); Bt.append(cur[1])
    cur = r0[0]; XL = []; TL = []; BL = []
    for x in range(499, 461, -1):
        cand = [q for q in runs(M0[:, x]) if q[0] <= cur[1] + 2 and q[1] >= cur[0] - 2 and q[1] - q[0] < 14]
        if not cand: continue
        cur = min(cand, key=lambda q: abs(q[0] - cur[0])); XL.append(x); TL.append(cur[0]); BL.append(cur[1])
    X = XL[::-1] + X; T = TL[::-1] + T; Bt = BL[::-1] + Bt
    X = np.array(X); T = np.array(T, float)
    # línea base de la fila: recta entre los tramos planos de la izquierda y la derecha
    bl = np.polyfit([X[:15].mean(), X[-15:].mean()], [np.median(np.array(Bt[:15])) - 3, np.median(np.array(Bt[-15:])) - 3], 1)
    Bt = np.array(Bt, float)
    from scipy.interpolate import PchipInterpolator
    if i in MARCAS:                                  # donde una marca a lápiz toca la curva: se quitan esos puntos y se pone el máximo leído a mano
        ok = np.ones(len(X), bool)
        for x0, x1 in MARCAS[i]: ok &= ~((X >= x0) & (X <= x1))
        xk = list(X[ok]) + [p[0] for p in PICOS.get(i, [])]; tk = list(T[ok]) + [p[1] for p in PICOS.get(i, [])]
        o = np.argsort(xk); T = PchipInterpolator(np.array(xk, float)[o], np.array(tk, float)[o])(X)
    H = np.polyval(bl, X) - T
    out.append({'v': [round(mL(x), 3) for x in X], 'h': [round(float(h), 1) for h in H], 'x': X.tolist(), 't': T.tolist()})
marks = {str(m): round(mL(x), 2) for m, x in [(134, 546.7), (67, 604.7), (43, 650), (25, 723.3)]}
json.dump({'rows': out, 'marks': marks}, open('emm3d/slr1_sec_datos.json', 'w'))
print(marks, k, b0, tilt)
