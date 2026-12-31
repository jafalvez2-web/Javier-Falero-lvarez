# Los dos controles importantes de cada técnica (Temas 2–4), cada uno con su gráfica.
# Misma regla que los casos: cada curva con su nombre en su color y el mismo nombre bajo cada proteína.
import sys, numpy as np
from casos_lib import *
from matplotlib.patches import FancyBboxPatch, Rectangle
S = sys.argv[1]; IMG = sys.argv[2]
CR = crops([[f'{S}/t2k/k_mono.png', f'{S}/t2k/k_dim.png'], [f'{S}/t2k/k_ba.png', f'{S}/t2k/k_bs.png', f'{S}/t2k/k_cx.png'], [f'{S}/kc/s_ins.png', f'{S}/kc/s_insA.png'], [f'{S}/t2k/k_agg.png'],
            [f'{S}/t2ms/m_kras.png', f'{S}/t2ms/m_kras_cov.png'], [f'{S}/kc/c_alfa.png'], [f'{S}/t3p/p2_free.png', f'{S}/t3p/p2_rs.png'],
            [f'{S}/t4/o3/x4b_lyz.png', f'{S}/t4/o3/x4b_agreg.png']])
CR['p2_free_g'] = gray(CR['p2_free'])
MO, DI, AG, BA, BS, CX, GR = '#1a237e', '#c62828', '#6d4c41', '#1e88e5', '#2e9d5b', '#444444', '#9e9e9e'
g = lambda x, c, w: np.exp(-((x - c)/w)**2/2)
def band(ax, x, m, col, w=0.7): ax.add_patch(FancyBboxPatch((x - w/2, m*0.955), w, m*0.09, boxstyle='round,pad=0', fc=col, ec='none'))
def gelax(ax, xl, xt):
    ax.set_yscale('log'); ax.set_ylim(60, 4); ax.yaxis.set_minor_locator(matplotlib.ticker.NullLocator()); ax.yaxis.set_major_locator(matplotlib.ticker.NullLocator())
    for s in ax.spines.values(): s.set_visible(False)
    ax.set_xticks(xl); ax.set_xticklabels(xt, fontsize=7.5); ax.tick_params(length=0)
# ================= SEC =================
v = np.linspace(9, 19, 500)
def sec1(ax):
    off = {'A sola': 2.2, 'B sola': 1.1, 'mezcla A + B': 0}
    ax.plot(v, off['A sola'] + .8*g(v, 14.9, .35), color=BA, lw=1.8); ax.plot(v, off['B sola'] + .8*g(v, 16.5, .35), color=BS, lw=1.8)
    ax.plot(v, .8*g(v, 12.8, .35) + .15*g(v, 16.5, .35), color=CX, lw=1.8)
    ax.text(18.9, 2.3, 'A sola', color=BA, fontsize=8, fontweight='bold', ha='right'); ax.text(18.9, 1.2, 'B sola', color=BS, fontsize=8, fontweight='bold', ha='right')
    ax.text(18.9, 0.35, 'mezcla A + B', color=CX, fontsize=8, fontweight='bold', ha='right')
    ax.set_xlim(9, 19); ax.set_ylim(-0.05, 3.2); ax.set_xticks([10, 12, 14, 16, 18]); clean(ax, 'volumen de elución (mL)')
def sec2(ax):
    fr = [12, 13, 14, 15, 16, 17]; gelax(ax, range(len(fr)), [f'{f}' for f in fr]); ax.set_xlim(-0.6, len(fr) - 0.4 + 1.3)
    for i, f in enumerate(fr):
        a = g(f, 12.8, .7); b = g(f, 12.8, .7) + 0.25*g(f, 16.5, .5)
        if a > .08: band(ax, i, 25, BA, 0.6) if True else None
        if a > .08: band(ax, i, 12, BS, 0.6)
        if f >= 16: band(ax, i, 12, BS, 0.6)
    ax.text(len(fr) - 0.3, 25, 'A', color=BA, fontsize=8.5, fontweight='bold', va='center'); ax.text(len(fr) - 0.3, 12, 'B', color=BS, fontsize=8.5, fontweight='bold', va='center')
    ax.set_xlabel('fracción de la SEC (mL)', fontsize=8.5, labelpad=1)
    ax.add_patch(Rectangle((-0.45, 7.5), 2.9, 45, fill=False, ec=CX, lw=1, ls='--')); ax.text(1.0, 5.2, 'pico de la mezcla', color=CX, fontsize=7.5, ha='center', fontweight='bold')
sec = [dict(title='Control 1 · Cada una por separado', draw=sec1, ims=[('k_ba', BA, 'A sola'), ('k_bs', BS, 'B sola'), ('k_cx', CX, 'complejo A·B')],
            cap='sin A sola y B sola no sabrías\nsi la mezcla sale antes'),
       dict(title='Control 2 · SDS-PAGE de las fracciones', draw=sec2, ims=[('k_ba', BA, 'A'), ('k_bs', BS, 'B')],
            cap='en el pico de la mezcla salen A y B\njuntas: el complejo lleva las dos')]
figure(sec, CR, f'{IMG}/emm02/c2_ctrl_sec_casos.jpg')
# ================= SDS-PAGE =================
LAD = [10, 15, 25, 35, 55]
def sds1(ax):
    gelax(ax, [0, 1.3], ['marcadores', 'muestra']); ax.set_xlim(-1.0, 3.2)
    for m in LAD: band(ax, 0, m, GR, 0.6); ax.text(-0.42, m, f'{m}', ha='right', va='center', fontsize=7.5, color='#555')
    band(ax, 1.3, 12, MO, 0.6); ax.text(1.7, 12, '≈ 12 kDa', color=MO, fontsize=8, fontweight='bold', va='center')
    ax.annotate('', (0.4, 12), (1.0, 12), arrowprops=dict(arrowstyle='-', ls=':', color='#888')); ax.text(-0.9, 4.6, 'kDa', fontsize=7.5, color='#555')
def sds2(ax):
    gelax(ax, [0, 1.2, 2.4], ['M', 'sin\nreductor', 'con\nreductor']); ax.set_xlim(-0.8, 3.9); ax.set_ylim(60, 2)
    for m in [2.5, 5, 10, 15, 25]: band(ax, 0, m, GR, 0.5)
    band(ax, 1.2, 5.8, '#8e24aa', 0.6); band(ax, 2.4, 3.4, '#7b1fa2', 0.6); band(ax, 2.4, 2.4, '#d81b60', 0.6)
    ax.text(1.55, 5.8, 'unidas', color='#8e24aa', fontsize=7.5, fontweight='bold', va='center'); ax.text(2.75, 3.4, 'cadena B', color='#7b1fa2', fontsize=7.5, fontweight='bold', va='center'); ax.text(2.75, 2.25, 'cadena A', color='#d81b60', fontsize=7.5, fontweight='bold', va='center')
sds = [dict(title='Control 1 · Los marcadores', draw=sds1, ims=[('k_mono', MO, 'la proteína')], cap='sin la escalera de masas conocidas\nno sabes cuánto pesa la banda'),
       dict(title='Control 2 · Sin y con reductor', draw=sds2, ims=[('s_ins', '#8e24aa', 'unidas por S–S'), ('s_insA', '#7b1fa2', 'separadas')], cap='si la banda cambia al reducir,\nhay puentes disulfuro')]
figure(sds, CR, f'{IMG}/emm02/c2_ctrl_sds_casos.jpg')
# ================= MS =================
xm = np.linspace(19000, 20100, 1500); pk = lambda m, h=1: h*np.exp(-((xm - m)/4.5)**2/2)
fm = lambda v, p: f'{v:,.0f}'.replace(',', ' ')
def msax(ax): ax.set_xlim(19000, 20100); ax.set_ylim(0, 1.7); clean(ax, 'masa (Da)'); ax.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(3)); ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(fm))
def ms1(ax):
    ax.plot(xm, pk(19292), color='#222', lw=1.6); ax.plot(xm, pk(19853), color=DI, lw=1.6); msax(ax)
    lab(ax, 19292, 1, '#222', 'sin tratar\n19 292', dy=6); lab(ax, 19853, 1, DI, 'tratada\n19 853', dy=6)
    ax.annotate('', (19853, 0.45), (19292, 0.45), arrowprops=dict(arrowstyle='->', color='#666')); ax.text(19572, 0.52, '+561 Da', ha='center', fontsize=8, color='#666')
def ms2(ax):
    ax.axvline(19292, color=GR, ls='--', lw=1); ax.plot(xm, pk(19292), color='#222', lw=1.6); msax(ax)
    lab(ax, 19292, 1, '#222', 'medida: 19 292', dx=6, dy=4, ha='left'); ax.text(20080, 0.9, 'línea gris: la masa\ncalculada con la secuencia', ha='right', va='top', fontsize=7.5, color='#777')
ms = [dict(title='Control 1 · La proteína sin tratar', draw=ms1, ims=[('m_kras', '#222', 'sin tratar'), ('m_kras_cov', DI, 'tratada')], cap='la diferencia con la referencia\nmedida igual dice qué se ha unido'),
      dict(title='Control 2 · La masa de la secuencia', draw=ms2, ims=[('m_kras', '#222', 'medida')], cap='si coincide con la calculada,\nes la proteína correcta y entera')]
figure(ms, CR, f'{IMG}/emm02/c2_ctrl_ms_casos.jpg')
# ================= DLS =================
xd = np.logspace(0, 4, 800); lg = lambda c, h, w: h*np.exp(-(np.log10(xd/c)/w)**2/2)
def dlsax(ax): ax.set_xscale('log'); ax.set_xlim(1, 1e4); ax.set_ylim(0, 1.45); clean(ax, 'diámetro (nm)'); ax.set_xticks([1, 10, 100, 1000, 10000]); ax.set_xticklabels(['1', '10', '100', '1000', '10⁴'])
def dl1(ax):
    ax.plot(xd, lg(4, 1, .07) + lg(4000, .7, .1), color='#a1887f', lw=1.6, ls='--'); ax.plot(xd, lg(4, 1, .07), color=MO, lw=1.8); dlsax(ax)
    lab(ax, 4000, .7, '#a1887f', 'polvo (sin filtrar)', dx=-2, dy=6, ha='right'); lab(ax, 4, 1, MO, 'filtrada: proteína', dx=4, dy=5, ha='left')
def dl2(ax):
    ax.plot(xd, lg(4, .45, .07) + lg(300, 1, .12), color=AG, lw=1.6); ax.plot(xd, lg(4, 1.2, .07) + lg(300, .004, .12), color=MO, lw=1.8, ls='--'); dlsax(ax)
    lab(ax, 300, 1, AG, 'en intensidad:\nparecen muchos', dy=5); lab(ax, 4, 1.2, MO, 'en número: casi\ntodo monómero', dx=12, dy=-22, ha='left')
dls = [dict(title='Control 1 · Filtrar la muestra', draw=dl1, ims=[('k_mono', MO, 'proteína')], cap='el polvo da picos de micras;\nal filtrar desaparecen'),
       dict(title='Control 2 · Mirar en número', draw=dl2, ims=[('k_mono', MO, 'monómero'), ('k_agg', AG, 'agregados')], cap='los agregados dispersan muchísimo:\nen número se ve que son muy pocos')]
figure(dls, CR, f'{IMG}/emm02/c2_ctrl_dls_casos.jpg')
# ================= CD =================
xc = np.linspace(190, 250, 300); hel = 3.0*g(xc, 192, 4) - 1.6*g(xc, 208, 4.5) - 1.5*g(xc, 222, 6)
def cd1(ax):
    buf = 1.2*np.ones_like(xc); ax.plot(xc, hel + buf, color='#90a4ae', lw=1.5, ls='--'); ax.plot(xc, buf, color=GR, lw=1.5); ax.plot(xc, hel, color='#1565c0', lw=1.8)
    ax.axhline(0, color='#ddd', lw=.8); ax.set_xlim(190, 250); ax.set_ylim(-3.4, 5.6); clean(ax, 'λ (nm)', 'θ'); ax.set_yticks([0])
    i = lambda w: np.argmin(abs(xc - w))
    lab(ax, 245, 1.2, GR, 'tampón solo', dx=-2, dy=5, ha='right'); lab(ax, 196, (hel + buf)[i(196)], '#90a4ae', 'muestra', dx=8, dy=3, ha='left'); lab(ax, 222, hel[i(222)], '#1565c0', 'restado: la proteína', dy=-6)
def cd2(ax):
    ax.plot(xc, hel*0.5, color='#64b5f6', lw=1.6, ls='--'); ax.plot(xc, hel, color='#1565c0', lw=1.8); ax.axhline(0, color='#ddd', lw=.8)
    ax.set_xlim(190, 250); ax.set_ylim(-3.4, 4.4); clean(ax, 'λ (nm)', 'θ (mdeg)'); ax.set_yticks([0])
    i = lambda w: np.argmin(abs(xc - w))
    lab(ax, 225, (hel*0.5)[i(225)], '#64b5f6', 'mitad de proteína', dx=4, dy=5, ha='left'); lab(ax, 208, hel[i(208)], '#1565c0', 'el doble', dy=-6)
cd = [dict(title='Control 1 · Restar el tampón', draw=cd1, ims=[('c_alfa', '#1565c0', 'proteína')], cap='el tampón también da señal;\nse mide solo y se resta'),
      dict(title='Control 2 · Saber la concentración', draw=cd2, ims=[('c_alfa', '#1565c0', 'la misma proteína')], cap='misma proteína, señal distinta: hay que\ndividir por la concentración ([θ])')]
figure(cd, CR, f'{IMG}/emm03/c3_ctrl_cd_casos.jpg')
# ================= FRET =================
e = np.linspace(-0.15, 1.1, 300)
def fr1(ax):
    edges = np.linspace(-0.15, 1.1, 43); c = (edges[:-1] + edges[1:])/2
    ax.bar(c, 0.7*g(c, 0.0, .05) + g(c, 0.8, .08), width=edges[1] - edges[0], color='#eee', edgecolor='#cfcfcf', lw=.4)
    ax.plot(e, 0.7*g(e, 0.0, .05), color=GR, lw=1.8); ax.plot(e, g(e, 0.8, .08), color='#c62828', lw=1.8)
    ax.set_xlim(-0.15, 1.1); ax.set_ylim(0, 1.4); clean(ax, 'eficiencia, E', 'nº de moléculas'); ax.set_yticks([])
    lab(ax, 0.0, 0.7, GR, 'solo donador: E = 0', dx=6, dy=6, ha='left'); lab(ax, 0.8, 1, '#c62828', 'con las dos sondas', dy=5)
def fr2(ax):
    L = np.logspace(-2, 2, 200); f = L/(1 + L); ax.plot(L, f, color='#c62828', lw=1.8); ax.plot(L, f, color='#7e57c2', lw=1.6, ls=(0, (3, 3))); ax.set_xscale('log')
    ax.set_xlim(1e-2, 1e2); ax.set_ylim(0, 1.15); clean(ax, '[proteína que se une] (escala log)', 'fracción unida'); ax.set_xticks([]); ax.set_yticks([0, .5, 1]); ax.set_yticklabels(['0', '0,5', '1'])
    lab(ax, 0.3, 0.23, '#c62828', 'marcado', dx=-6, dy=6, ha='right'); lab(ax, 3, 0.75, '#7e57c2', 'sin marcar (a trazos):\nla misma curva', dx=8, dy=-14, ha='left')
fret = [dict(title='Control 1 · Muestra con solo donador', draw=fr1, ims=[('p2_free_g', GR, 'solo donador'), ('p2_rs', '#c62828', 'las dos sondas')], cap='dice dónde cae E = 0; ese pico\nno es una población de verdad'),
        dict(title='Control 2 · Las sondas no estorban', draw=fr2, ims=[('p2_rs', '#c62828', 'marcado')], cap='la molécula marcada se une igual\nque la que no lleva sondas')]
figure(fret, CR, f'{IMG}/emm03/c3_ctrl_fret_casos.jpg')
# ================= SAXS =================
q = np.linspace(0.01, 0.45, 300); Ip = 50/(1 + (q*14.5)**2/3)**2; Ib = 2.0*np.ones_like(q)
def sx1(ax):
    ax.semilogy(q, Ip + Ib, color='#ef9a9a', lw=1.6, ls='--'); ax.semilogy(q, Ib, color=GR, lw=1.5); ax.semilogy(q, Ip, color='#d62728', lw=1.8)
    ax.set_xlim(0, 0.45); clean(ax, 'q (Å⁻¹)', 'I(q) (log)'); ax.set_yticks([]); ax.yaxis.set_minor_locator(matplotlib.ticker.NullLocator())
    i3 = np.argmin(abs(q - 0.3)); i4 = np.argmin(abs(q - 0.42))
    lab(ax, 0.03, 2.0, GR, 'tampón solo', dx=2, dy=-5, ha='left'); lab(ax, 0.3, (Ip + Ib)[i3], '#ef9a9a', 'muestra', dy=5); lab(ax, 0.3, Ip[i3], '#d62728', 'restado: la proteína', dx=-4, dy=-6, ha='right')
def sx2(ax):
    q2 = np.linspace(0, 0.0065, 100); good = 4 - 70*q2; bad = good + 1.2*np.exp(-q2/0.0008)
    ax.plot(q2, bad, color='#8b1a1a', lw=1.8); ax.plot(q2, good, color='#d62728', lw=1.8, ls='--')
    ax.set_xlim(0, 0.007); ax.set_ylim(2.9, 5.5); clean(ax, 'q² (Å⁻²)', 'ln I'); ax.set_yticks([]); ax.set_xticks([0, 0.003, 0.006]); ax.set_xticklabels(['0', '0,003', '0,006'])
    lab(ax, 0.0006, bad[9], '#8b1a1a', 'se curva: agregados', dx=8, dy=4, ha='left'); lab(ax, 0.005, good[77], '#d62728', 'recta: muestra buena', dx=-2, dy=-6, ha='right')
sx = [dict(title='Control 1 · Restar el tampón', draw=sx1, ims=[('x4b_lyz', '#d62728', 'proteína')], cap='el agua y las sales también dispersan:\nse mide el tampón solo y se resta'),
      dict(title='Control 2 · Mirar el Guinier', draw=sx2, ims=[('x4b_lyz', '#d62728', 'muestra buena'), ('x4b_agreg', '#8b1a1a', 'con agregados')], cap='si no es recta a q bajo,\nel R$_G$ y la masa no valen')]
figure(sx, CR, f'{IMG}/emm04/c4_ctrl_saxs_casos.jpg')
