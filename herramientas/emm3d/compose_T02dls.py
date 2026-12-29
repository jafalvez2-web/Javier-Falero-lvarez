# Compone las gráficas del DLS (Tema 2) con el dibujo 3D de lo que es cada pico o cada curva debajo, en los mismos colores.
# uso: python compose_T02dls.py RAWDIR(x2_*.png de t6.js sin etiquetas) IMGDIR(herramientas/img/emm02)
import sys, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image, ImageChops
R, I = sys.argv[1], sys.argv[2]
BL, RD, GR = '#1f3b73', '#c62828', '#555555'
plt.rcParams['font.family'] = 'DejaVu Sans'
def crop(n, pad=12):
    im = Image.open(n).convert('RGB'); bb = ImageChops.difference(im, Image.new('RGB', im.size, 'white')).getbbox()
    return im.crop((max(bb[0]-pad, 0), max(bb[1]-pad, 0), min(bb[2]+pad, im.width), min(bb[3]+pad, im.height)))
def show(ax, n): ax.imshow(np.asarray(crop(n))); ax.axis('off')
def axs_(ax):
    for s in ['top', 'right']: ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=9)
def save(fig, n): fig.savefig(f'{I}/{n}.jpg', dpi=150, bbox_inches='tight', facecolor='white', pil_kwargs={'quality': 90}); plt.close(fig); print('ok', n)
def ln(r, m, s, a=1): return a*np.exp(-(np.log(r/m))**2/(2*s**2))
r = np.logspace(np.log10(0.3), np.log10(2000), 900)

# ---- 1. la gráfica real nativa/desplegada + qué es cada pico ----
fig = plt.figure(figsize=(9.5, 7.2))
a = fig.add_axes([0.12, 0.47, 0.76, 0.52]); a.imshow(np.asarray(crop(f'{I}/s_pdi_nat_desp.png', 4))); a.axis('off')
b = fig.add_axes([0.0, 0.1, 1.0, 0.36]); show(b, f'{R}/x2_natdesp.png')
fig.text(0.02, 0.33, 'nativa\n(pico azul)', color=BL, fontsize=11, fontweight='bold', va='center')
fig.text(0.02, 0.2, 'desplegada\n(pico rojo)', color=RD, fontsize=11, fontweight='bold', va='center')
fig.text(0.5, 0.06, 'Azul: todas las moléculas tienen la misma forma compacta → todas miden lo mismo (~3,5 nm) → pico estrecho, PDI 0,17.', color=BL, fontsize=10, ha='center')
fig.text(0.5, 0.02, 'Rojo: cada cadena está estirada a su manera → más grandes (~5 nm) y de tamaños variados → pico ancho y a la derecha, PDI 0,29.', color=RD, fontsize=10, ha='center')
save(fig, 'c2_pdi_natdesp')

# ---- 2. una sola muestra: parte desplegada (un pico) frente a agregados (dos picos) ----
fig = plt.figure(figsize=(11, 6.4))
nat, des, agg = ln(r, 3.5, 0.17, 0.255), ln(r, 5.0, 0.33, 0.105), ln(r, 300, 0.35, 0.09)
mix = 0.5*nat + 0.5*des
for k, (tit, y, extra, d, cap) in enumerate([
    ('Una muestra con la mitad desplegada', mix, None, 'x2_mezcla', 'UN solo pico, algo a la derecha y más ancho\n(3,5 y 5 nm están demasiado cerca para separarlos).\nPDI intermedio.'),
    ('Una muestra con agregados', 0.85*nat, 0.6*agg, 'x2_agreg', 'DOS picos: las proteínas (izquierda) y\nlos agregados, a cientos de nm (derecha).\nComprueba en número/volumen cuántos son.')]):
    a = fig.add_axes([0.06 + 0.5*k, 0.58, 0.40, 0.36]); a.plot(r, y, color=BL if k else '#6a3d9a', lw=2.2)
    if extra is not None: a.plot(r, extra, color=RD, lw=2.2)
    else: a.plot(r, 0.5*nat, '--', color=BL, lw=1.1); a.plot(r, 0.5*des, '--', color=RD, lw=1.1)
    a.set_xscale('log'); a.set_xlim(0.3, 2000); a.set_ylim(0, 0.3); axs_(a); a.set_xlabel('R$_H$ (nm, log)', fontsize=9); a.set_ylabel('intensidad relativa', fontsize=9)
    a.set_title(tit, fontsize=11, color='#8c7252', fontweight='bold')
    b = fig.add_axes([0.02 + 0.5*k, 0.12, 0.46, 0.36]); show(b, f'{R}/{d}.png')
    fig.text(0.25 + 0.5*k, 0.02, cap, ha='center', fontsize=9.5, color=GR)
fig.text(0.27, 0.86, 'morado: lo que se mide\n= suma de nativas (azul)\ny desplegadas (rojo)', fontsize=9, color='#6a3d9a', ha='left')
save(fig, 'c2_una_muestra')

# ---- 3. artefactos: curva + qué hay en la cubeta ----
tau = np.logspace(-1, 6, 400); ideal = 0.85*np.exp(-tau/40); g = np.random.default_rng(4)
cases = [('Muestra buena', ideal, 'x2_buena', BL, 'solo proteínas parecidas:\ncae una vez y la base queda en 0'),
         ('Polvo', ideal + 0.03 + 0.04*g.normal(size=400)*(tau > 300), 'x2_polvo', RD, 'motas enormes que cruzan el haz:\nlínea base irregular, PDI alto'),
         ('Burbuja', np.where(tau < 1e4, 0.85*np.exp(-tau/40)*0.6 + 0.3*np.exp(-tau/2e3), 0.0), 'x2_burbuja', RD, 'una «partícula» gigante que se mueve raro:\nescalón y mal ajuste'),
         ('Agregados', 0.75*np.exp(-tau/40) + 0.15*np.exp(-tau/3e4) + 0.04, 'x2_agreg', RD, 'proteínas pegadas, grandes y lentas:\nhombro a τ largos, la base no llega a 0')]
fig = plt.figure(figsize=(12, 5.6))
for k, (t, y, d, c, cap) in enumerate(cases):
    a = fig.add_axes([0.04 + 0.245*k, 0.6, 0.2, 0.32]); a.plot(tau, ideal, '--', color=BL, lw=1.4)
    if k: a.plot(tau, y, color=RD, lw=1.6)
    else: a.plot(tau, ideal, color=BL, lw=1.8)
    a.set_xscale('log'); a.set_ylim(-0.05, 1); axs_(a); a.set_xlabel('τ (log)', fontsize=9); a.set_title(t, fontsize=11, color=c, fontweight='bold')
    if k == 0: a.set_ylabel('g$_2$ − 1', fontsize=9)
    b = fig.add_axes([0.02 + 0.245*k, 0.13, 0.225, 0.34]); show(b, f'{R}/{d}.png')
    fig.text(0.13 + 0.245*k, 0.04, cap, ha='center', fontsize=9, color=c)
fig.text(0.5, 0.975, 'discontinua azul = curva de una muestra buena, para comparar', ha='center', fontsize=9, color=BL)
save(fig, 'c2_dls_artef')

# ---- 4. autocorrelación: pequeñas frente a grandes ----
fig = plt.figure(figsize=(9, 6.2))
a = fig.add_axes([0.1, 0.45, 0.85, 0.5]); tt = np.logspace(-1, 6, 500)
a.plot(tt, 0.8*np.exp(-2*tt/30), color=BL, lw=2.2); a.plot(tt, 0.8*np.exp(-2*tt/3000), color=RD, lw=2.2)
a.set_xscale('log'); a.set_ylim(-0.05, 1); axs_(a); a.set_xlabel('τ (µs, escala log)'); a.set_ylabel('g$_2$(τ) − 1')
a.annotate('amplitud (altura al principio)', (0.15, 0.8), (0.3, 0.95), fontsize=9, arrowprops=dict(arrowstyle='->', color=GR))
a.annotate('línea base plana en 0', (3e5, 0.0), (3e4, 0.25), fontsize=9, arrowprops=dict(arrowstyle='->', color=GR))
a.text(1.2, 0.3, 'cae antes', color=BL, fontsize=10); a.text(3e3, 0.62, 'cae después', color=RD, fontsize=10)
b = fig.add_axes([0.15, 0.08, 0.7, 0.3]); show(b, f'{R}/x2_pg.png')
fig.text(0.5, 0.02, 'Azul: partículas pequeñas, se mueven deprisa → la señal cambia rápido → la curva cae antes.   Rojo: grandes, lentas → cae después.', ha='center', fontsize=9, color=GR)
save(fig, 'c2_dls_corr')

# ---- 5. número / volumen / intensidad con los dos tamaños en dos colores ----
fig = plt.figure(figsize=(11, 6.4)); d = np.logspace(0, 3, 600)
for k, (lab, w5, w50) in enumerate([('NÚMERO', 1, 1), ('VOLUMEN (∝ d³)', 1, 1000), ('INTENSIDAD (∝ d⁶)', 1, 1e6)]):
    a = fig.add_axes([0.06 + 0.32*k, 0.55, 0.27, 0.36]); tot = w5 + w50
    y5 = w5/tot*np.exp(-0.5*((np.log10(d) - np.log10(5))/0.05)**2); y50 = w50/tot*np.exp(-0.5*((np.log10(d) - np.log10(50))/0.05)**2)
    a.fill_between(d, y5, color=BL, alpha=0.8); a.fill_between(d, y50, color=RD, alpha=0.8); a.set_xscale('log'); a.set_ylim(0, 1.25); axs_(a)
    a.text(5, w5/tot + 0.05, f'{w5/tot*100:.4g} %', ha='center', fontsize=9.5, color=BL); a.text(50, w50/tot + 0.05, f'{w50/tot*100:.4g} %', ha='center', fontsize=9.5, color=RD)
    a.set_title(lab, fontsize=11, color='#8c7252', fontweight='bold'); a.set_xlabel('diámetro (nm)', fontsize=9)
    if k == 0: a.set_ylabel('% relativo', fontsize=9)
b = fig.add_axes([0.2, 0.08, 0.6, 0.36]); show(b, f'{R}/x2_nvi.png')
fig.text(0.5, 0.02, 'La muestra: 10 partículas de 5 nm (azul) y 10 de 50 nm (rojo). En número son 50/50; en intensidad, las rojas lo son casi todo.', ha='center', fontsize=9.5, color=GR)
save(fig, 'c2_dls_nvi')

# ---- 6. cumulantes frente a distribución + qué muestra hay en cada caso ----
fig = plt.figure(figsize=(10, 6.6))
a = fig.add_axes([0, 0.42, 1, 0.58]); a.imshow(np.asarray(crop(f'{I}/f_cumulantes.jpg', 4))); a.axis('off')
for k, (d, cap, c) in enumerate([('x2_buena', 'solo monómeros, todos iguales → un pico:\nel ajuste por cumulantes basta', BL), ('x2_agreg', 'monómeros (azul) + agregados (rojo) → dos picos:\nhace falta la distribución', RD)]):
    b = fig.add_axes([0.06 + 0.5*k, 0.1, 0.38, 0.3]); show(b, f'{R}/{d}.png'); fig.text(0.25 + 0.5*k, 0.02, cap, ha='center', fontsize=9.5, color=c)
save(fig, 'c2_cumulantes')
