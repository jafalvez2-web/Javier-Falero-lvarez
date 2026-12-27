# Compone las figuras del Tema 6: gráfica a la izquierda y, a su derecha, el 3D de lo que la produce.
# uso: python compose_T06.py OUTDIR SLIDEDIR
import sys, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image, ImageChops
O, SL = sys.argv[1], sys.argv[2]
def crop(fn, pad=16):
    im = Image.open(fn).convert('RGB'); bg = Image.new('RGB', im.size, 'white'); bb = ImageChops.difference(im, bg).getbbox()
    return im.crop((max(bb[0]-pad, 0), max(bb[1]-pad, 0), min(bb[2]+pad, im.width), min(bb[3]+pad, im.height)))
def row(name, items, h=4.2, arrows=False):
    ims = [crop(f) for f, _ in items]; ws = [im.width/im.height for im in ims]
    gap = [0.18 if arrows else 0.04]*(len(ims)-1)
    f = plt.figure(figsize=(h*(sum(ws)+sum(gap)), h+0.5))
    tot = sum(ws)+sum(gap); x = 0
    for k, (im, (fn, t)) in enumerate(zip(ims, items)):
        a = f.add_axes([x/tot, 0, ws[k]/tot, h/(h+0.5)]); a.imshow(im); a.axis('off')
        if t: a.set_title(t, fontsize=12, color='#5a4630', fontweight='bold')
        x += ws[k]
        if k < len(ims)-1:
            if arrows: f.text((x+gap[k]/2)/tot, 0.45, '➜', fontsize=30, ha='center', va='center', color='#8c7252')
            x += gap[k]
    f.savefig(f'{O}/{name}.jpg', dpi=200, bbox_inches='tight', pil_kwargs={'quality': 92}); plt.close(f); print('ok', name)
P = lambda n: f'{O}/{n}.png'; J = lambda n: f'{O}/{n}.jpg'; S = lambda n: f'{SL}/{n}.jpg'
row('c6_cristal', [(P('x6_molecula'), '1. Una molécula\n(ubiquitina)'), (P('x6_celda'), '2. Celdilla unidad: 4 copias\nrelacionadas por simetría'), (P('x6_cristal'), '3. Cristal: la celdilla se repite\nmillones de veces en 3D')], arrows=True)
row('c6_gota', [(P('x6_gota'), 'Gota colgante (difusión de vapor)'), (S('d14'), 'Lo que pasa en la gota: diagrama de fases')])
row('c6_bragg', [(P('x6_bragg3d'), 'En 3D: el haz «rebota» en planos paralelos de átomos')], h=3.4)
row('c6_difrac', [(P('x6_difrac'), 'El experimento: haz → cristal que gira → detector')], h=4.4)
row('c6_ewald', [(P('x6_ewald'), 'Esfera de Ewald en 3D'), (S('d35'), 'La misma idea en la diapositiva')])
row('c6_res', [(P(f'x6_res_{r}'), t) for r, t in [('1.0', '1,0 Å: átomos sueltos\ny el hueco del anillo'), ('1.5', '1,5 Å: aún se ve\nel agujero del anillo'), ('2.5', '2,5 Å: anillo macizo,\ncadena lateral clara'), ('3.5', '3,5 Å: «tubo» con bultos;\nla Tyr apenas se distingue')]], h=3.6)
row('c6_mapas', [(P('x6_mapas_antes'), 'A. Primer modelo: sin ligando y con la Gln192 mal'), (P('x6_mapas_despues'), 'B. Modelo corregido')], h=4.2)
row('c6_bfac', [(J('f6_bfactor'), ''), (P('x6_bput'), 'En 3D: grosor y color = factor B\n(azul rígido · rojo móvil)')], h=4.2)
row('c6_colageno', [(P('x6_colageno'), 'Triple hélice de colágeno (PDB 1K6F) coloreada por factor B: los extremos (rojo, gruesos) se mueven más')], h=2.4)
row('c6_ramach', [(J('f6_ramach'), ''), (P('x6_phipsi'), 'Qué son φ y ψ: los dos giros\nlibres de cada residuo')], h=4.4)
row('c6_mr', [(P('x6_mr'), 'Reemplazo molecular en 3D: se coloca un modelo parecido en la celdilla nueva')], h=3.6)
row('c6_fibra3d', [(P('x6_fibra_adn'), 'Fibra de ADN: hélices paralelas\nal eje, girando al azar'), (P('x6_crossb'), 'Fibra amiloide (Als5, PDB 6RHB):\nhebras β apiladas cada 4,7 Å')], h=4.4)
