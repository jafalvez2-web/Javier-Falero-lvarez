"""Redibujo cualitativo de las figuras del ejercicio 14 de VIOQUE_3 (péptidos colagenomiméticos).
La foto está muy borrosa: solo se copia la forma de las curvas y los rótulos legibles (PPG, GPO).
Uso: python3 emm3d/fig_colageno_ex.py img"""
import sys, io, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
OUT = sys.argv[1].rstrip('/') + '/'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11})
fig, (a, b) = plt.subplots(1, 2, figsize=(12.5, 4.3), gridspec_kw={'width_ratios': [1, 1.5]}); plt.subplots_adjust(wspace=0.3)
T = np.linspace(15, 70, 200)
for tm, col, nm in [(36, '#1f78b4', 'péptido (PPG)ₙ'), (54, '#c0392b', 'péptido (GPO)ₙ')]:
    a.plot(T, 3.2 / (1 + np.exp((T - tm) / 2.2)) + 0.2, color=col, lw=2.4, label=nm)
    a.annotate('Tm', (tm, 1.8), (tm + 4, 2.6), arrowprops=dict(arrowstyle='->', color=col), color=col, fontsize=11)
a.set_xlabel('temperatura (°C)'); a.set_ylabel('[θ]₂₂₅ (unid. arb.)'); a.set_title('(a) CD a 225 nm frente a T', fontsize=11.5)
a.legend(frameon=False, fontsize=10, loc='lower left'); a.set_yticks([])
rng = np.random.default_rng(3); n1, n2 = 14, 16
b.bar(range(n1), rng.uniform(0.6, 1.6, n1), color='#1f4e9c'); b.bar(range(n1 + 1, n1 + 1 + n2), rng.uniform(0.3, 1.3, n2), color='#1f4e9c')
b.axhline(0, color='k', lw=0.8); b.set_xticks([]); b.set_yticks([]); b.set_ylabel('valor por estructura (unid. arb.)')
b.text(n1 / 2 - 0.5, -0.17, 'repeticiones PPG', ha='center', color='#1f78b4', fontsize=11, fontweight='bold')
b.text(n1 + 1 + n2 / 2 - 0.5, -0.17, 'repeticiones GPO', ha='center', color='#c0392b', fontsize=11, fontweight='bold')
b.set_ylim(-0.25, 1.8); b.set_title('(c) estructuras de colágeno del PDB (una barra por estructura)', fontsize=11.5)
for ax in (a, b):
    for s in ['top', 'right']: ax.spines[s].set_visible(False)
buf = io.BytesIO(); fig.savefig(buf, format='png', dpi=120, facecolor='white', bbox_inches='tight', pad_inches=0.12)
im = Image.open(buf).convert('RGB'); im.thumbnail((1600, 1600)); im.save(OUT + 'emm01/ex_colageno.jpg', quality=88)
