"""Montaje SDS-PAGE: ① gel real, ② qué hace el SDS, ③ dentro del gel. Uso: python3 figs_sds_comp.py carpeta salida.jpg"""
import sys, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
D = sys.argv[1] + '/'; plt.rcParams.update({'font.family': 'DejaVu Sans'})
fig = plt.figure(figsize=(16, 9.6))
def img(rect, f, t):
    ax = fig.add_axes(rect); ax.imshow(Image.open(D + f)); ax.axis('off'); ax.set_title(t, fontsize=13, fontweight='bold', loc='left')
img([0.0, 0.02, 0.38, 0.92], 'd_gel.png', '① El gel al terminar (teñido con Coomassie)')
img([0.40, 0.55, 0.6, 0.39], 'd_sds.png', '② Antes de cargar: el SDS despliega y carga la proteína')
img([0.40, 0.02, 0.6, 0.47], 'd_mesh.png', '③ Dentro del gel, muy ampliado: la malla tamiza por longitud')
fig.savefig(sys.argv[2] + '.png', dpi=110, facecolor='white')
im = Image.open(sys.argv[2] + '.png').convert('RGB'); im.thumbnail((1600, 1600)); im.save(sys.argv[2], quality=88)
