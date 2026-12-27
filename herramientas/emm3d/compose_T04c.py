# Compone los dibujos nuevos del Tema 4. uso: python compose_T04c.py OUT3D IMGDIR
import sys, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image, ImageChops
O, I = sys.argv[1], sys.argv[2]
def crop(fn, pad=14):
    im = Image.open(fn).convert('RGB'); bb = ImageChops.difference(im, Image.new('RGB', im.size, 'white')).getbbox()
    return im.crop((max(bb[0]-pad, 0), max(bb[1]-pad, 0), min(bb[2]+pad, im.width), min(bb[3]+pad, im.height)))
def row(name, cells, H=3.3, arrows=False, graph=None, gw=None):
    """cells: (png3d | callable(ax), título, color). graph: imagen a la izquierda."""
    ims = [crop(f'{O}/{c[0]}.png') if isinstance(c[0], str) else None for c in cells]
    ws = [H*0.95*(im.width/im.height if im else 1.25) for im in ims]
    ws = [min(max(w, H*0.75), H*1.7) for w in ws]
    g = crop(graph) if graph else None
    gw = gw or (H*1.12*g.width/g.height if g else 0)
    gap = 0.45 if arrows else 0.15
    W = gw + sum(ws) + gap*(len(cells)) + 0.1
    f = plt.figure(figsize=(W, H*1.12))
    x = 0
    if g is not None:
        a = f.add_axes([0, 0, gw/W, 1]); a.imshow(g); a.axis('off'); x = gw + gap
    for k, (c, im, w) in enumerate(zip(cells, ims, ws)):
        a = f.add_axes([x/W, 0, w/W, 0.84])
        if im is not None: a.imshow(im); a.axis('off')
        else: c[0](a)
        a.set_title(c[1], fontsize=10, color=c[2] if len(c) > 2 else '#5a4630', fontweight='bold')
        if arrows and k < len(cells)-1:
            f.text((x + w + gap/2)/W, 0.42, '→', fontsize=26, ha='center', va='center', color='#8c7252')
        x += w + gap
    f.savefig(f'{I}/{name}.jpg', dpi=200, bbox_inches='tight', pil_kwargs={'quality': 92}); plt.close(f); print('ok', name)
RED, BLU, GRN, ORA, K = '#e8202a', '#1f3fd1', '#1a8a3a', '#e08a10', '#222222'
row('c4_idea', [('x4c_atomos', 'Cristal (Tema 6): moléculas\nordenadas → se ven los átomos', K), ('x4c_disol', 'Disolución (SAXS): moléculas\ngirando al azar en el agua', RED), ('x4c_silueta', 'Se promedian todas las orientaciones:\nsolo queda la silueta (≈ 1–2 nm)', RED)], arrows=True)
row('c4_rg', [('x4c_rg_ri', 'Rg² = media de los r²\n(distancias de cada átomo al centro)', K), ('x4c_rg_pleg', 'Plegada (129 residuos):\nRg ≈ 14 Å', RED), ('x4c_rg_unf', 'Desplegada (los mismos 129):\nRg ≈ 34 Å', ORA)])
row('c4_q', [('x4c_q', 'En 3D: Q une las puntas de ki y kf; |Q| = 4π·sen θ/λ', K)], graph=f'{I}/d13.jpg')
row('c4_regiones', [('x4c_qbajo', 'q bajo (rosa): solo\nel tamaño global (Rg)', '#d0303a'), ('x4c_qmedio', 'zona media (azul):\nla forma', '#2a5bd0'), ('x4c_qalto', 'q alto (verde): detalles\ninternos (casi ruido)', '#2e8a2e')], graph=f'{I}/f4_regiones.jpg')
def barras(a):
    v = [0.334, 0.42, 0.55]; c = ['#7ec8f0', RED, BLU]
    a.bar(['agua', 'proteína', 'ADN/ARN'], v, color=c, width=0.6)
    for i, x in enumerate(v): a.text(i, x + 0.01, f'{x:.2f}', ha='center', fontsize=9)
    a.set_ylim(0.25, 0.6); a.set_ylabel('densidad electrónica (e⁻/Å³)', fontsize=9); a.spines[['top', 'right']].set_visible(False); a.tick_params(labelsize=9)
    a.annotate('', xy=(1, 0.42), xytext=(1, 0.334), arrowprops=dict(arrowstyle='<->', color='k')); a.text(1.08, 0.37, 'contraste', fontsize=8.5)
row('c4_contraste', [(barras, 'Lo que cuenta: la diferencia con el agua', K), ('x4c_prot_agua', 'Proteína (roja) en agua:\npoco contraste', RED), ('x4c_adn', 'ADN (azul): más electrones\n(fosfatos) → más contraste', BLU)])
row('c4_calidad', [('x4c_mono', 'Monodispersa: todas iguales\n→ la curva es la de UNA molécula', GRN), ('x4c_mezcla', 'Mezcla de monómeros, dímeros\ny trímeros → curva promedio', ORA), ('x4c_agreg', 'Con un agregado: domina la señal\n(I ∝ masa²) → curva inservible', RED)])
