# SEC de SLR1 (examen): curvas calcadas de la foto (digitiza_slr1.py) y, en las filas con marcas a lápiz, puntos leídos a mano.
import json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.interpolate import PchipInterpolator
D = json.load(open('emm3d/slr1_sec_datos.json')); mL = lambda x: 0.025058990421785273 * np.asarray(x, float) - 2.145361246585475
MAN = {2: [(468,331),(500,331),(520,330),(527,327),(532,315),(536,295),(540,278),(545,272),(550,275),(555,285),(560,295),(565,303),(572,312),(580,318),(590,320),(600,318),(608,314),(615,312),(622,313),(630,316),(640,320),(650,323),(670,326),(700,330),(750,333),(800,334),(865,335)],
       4: [(468,522),(500,522),(530,521),(545,519),(550,515),(555,512),(558,505),(562,485),(565,468),(570,458),(575,455),(580,458),(585,465),(590,474),(595,482),(600,488),(605,491),(615,492),(625,494),(632,498),(640,504),(650,508),(670,511),(700,514),(725,518),(750,519),(800,519),(865,520)],
       6: [(468,718),(500,717),(550,716),(600,713),(610,709),(615,703),(620,690),(624,675),(628,662),(633,656),(638,654),(645,655),(650,660),(655,666),(660,673),(665,679),(670,685),(680,692),(690,697),(700,700),(720,704),(750,707),(800,709),(865,710)],
       8: [(468,912),(500,911),(550,910),(585,908),(592,903),(597,890),(600,875),(604,855),(608,843),(612,838),(616,841),(620,850),(625,866),(630,880),(635,892),(640,898),(650,903),(680,904),(720,903),(750,901),(800,901),(865,900)]}
MAN.update({0: [(470,153),(500,153),(540,153),(560,151),(575,148),(585,142),(592,134),(598,122),(603,108),(607,97),(612,93),(617,95),(622,103),(628,115),(635,128),(645,137),(655,142),(670,146),(690,150),(710,152),(740,155),(760,156),(800,156),(840,156)],
    1: [(470,240),(500,240),(525,239),(532,236),(537,225),(540,210),(543,195),(547,185),(551,183),(555,186),(560,197),(565,209),(570,220),(578,228),(590,234),(610,238),(650,239),(700,239),(750,240),(800,241),(855,241)],
    3: [(470,424),(500,424),(560,424),(568,420),(572,410),(576,385),(580,365),(584,358),(588,360),(593,372),(598,383),(605,392),(612,399),(620,405),(630,410),(640,415),(660,418),(675,420),(690,416),(700,413),(710,415),(725,420),(750,420),(800,421),(860,423)],
    5: [(470,617),(500,617),(600,616),(605,614),(610,608),(613,598),(617,580),(621,565),(626,557),(632,557),(637,560),(642,568),(647,578),(652,588),(658,595),(665,599),(680,600),(700,601),(720,605),(740,606),(760,607),(800,610),(865,611)],
    7: [(470,813),(500,812),(550,810),(600,807),(615,804),(625,800),(632,790),(637,780),(642,768),(646,755),(650,745),(654,742),(658,744),(662,752),(667,765),(672,776),(678,783),(690,790),(705,796),(720,799),(750,801),(800,802),(865,802)]})
labs = ['Trx-GID1', 'Trx-SLR1(M1-H327)', 'Trx-GID1/GA$_3$/Trx-SLR1(M1-H327)', 'Trx-SLR1(M1-A172)', 'Trx-GID1/GA$_3$/Trx-SLR1(M1-A172)',
        'Trx-SLR1(M1-E104)', 'Trx-GID1/GA$_3$/Trx-SLR1(M1-E104)', 'Trx-SLR1(M28-A112)', 'Trx-GID1/GA$_3$/Trx-SLR1(M28-A112)']
def curva(i):
    P = np.array(MAN[i], float); xs = np.arange(P[0, 0], P[-1, 0], 0.5); ys = PchipInterpolator(P[:, 0], P[:, 1])(xs)
    b = np.polyfit([P[0, 0], P[-1, 0]], [P[0, 1], P[-1, 1]], 1)                       # endereza la foto (línea base horizontal)
    return xs, P[0, 1] - (np.polyval(b, xs) - ys)
if __name__ == '__main__':
    fig, ax = plt.subplots(figsize=(7.6, 8.4)); Cs = []
    for i in range(9):
        xs, ys = curva(i); Cs.append((xs, ys)); ax.plot(mL(xs), -ys, color='k', lw=1.5, solid_capstyle='round')
        ax.text(mL(455), -ys[0] + 2, labs[i], ha='right', va='bottom', fontsize=10.5)
    for m, v in [(134, 11.55), (67, 13.01), (43, 14.14), (25, 15.98)]:
        ax.annotate('', (v, -88), (v, -60), arrowprops=dict(arrowstyle='-|>', lw=1.4, color='k'))
        ax.text(v, -55, str(m), ha='center', va='bottom', fontsize=10)
    ax.plot([14.27, 14.27], [-560, -910], ':', color='#777777', lw=1)
    ax.set_xlim(mL(455), 20.2); ax.set_ylim(-935, -35); ax.set_yticks([])
    ax.set_xticks([10, 12.5, 15, 17.5, 20]); ax.set_xticklabels(['10.0', '12.5', '15.0', '17.5', '20.0'], fontsize=10)
    ax.set_xlabel('Elution volume (ml)', fontsize=11)
    for s in ['top', 'right', 'left']: ax.spines[s].set_visible(False)
    ax.spines['bottom'].set_bounds(10, 20)
    fig.canvas.draw(); bb = fig.get_tightbbox(fig.canvas.get_renderer())
    def px(v, i):                                   # posición en píxeles del jpg de la curva i en el volumen v
        xs, ys = Cs[i]; y = -np.interp(v, mL(xs), ys); X, Y = ax.transData.transform((v, y))
        return [round((X / fig.dpi - (bb.x0 - 0.1)) * 200, 1), round(((bb.y1 + 0.1) - Y / fig.dpi) * 200, 1)]
    PX = {'gid1': px(13.19, 0), 'm28': px(14.24, 7), 'mixm': px(13.19, 8), 'mixe': px(13.84, 6), 'bumph': px(13.27, 2), 'bumpa': px(13.4, 4),
          'linea_x': px(13.19, 0)[0], 'linea_y1': px(13.19, 8)[1] + 60}
    json.dump(PX, open('emm3d/slr1_sec_px.json', 'w'))
    fig.savefig('img/emm02/ex_slr1_sec.png', dpi=200, bbox_inches='tight', facecolor='white')
    from PIL import Image; Image.open('img/emm02/ex_slr1_sec.png').convert('RGB').save('img/emm02/ex_slr1_sec.jpg', quality=93)
    import os; os.remove('img/emm02/ex_slr1_sec.png')
    json.dump({'mL': [list(map(float, mL(c[0]))) for c in Cs], 'y': [list(map(float, -c[1])) for c in Cs]}, open('emm3d/slr1_sec_curvas.json', 'w'))
