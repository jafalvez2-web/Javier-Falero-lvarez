# Casos típicos del Tema 3: fluorescencia del Trp, CD en el UV lejano y FRET de molécula única.
# Cada curva lleva su nombre en su color; bajo cada proteína 3D, el mismo nombre en el mismo color.
import sys, numpy as np
from casos_lib import *
S, O = sys.argv[1], sys.argv[2]
CR = crops([[f'{S}/t3a/a_gb1.png', f'{S}/t3a/a_gb1_des.png'], [f'{S}/t3a/a_bsa.png', f'{S}/t3a/a_bsa_eup.png'], [f'{S}/t3a/a_urea0.png', f'{S}/t3a/a_urea4.png', f'{S}/t3a/a_urea8.png'],
            [f'{S}/kc/c_alfa.png', f'{S}/kc/c_beta.png', f'{S}/kc/c_coil.png'], [f'{S}/t3p/p2_free.png', f'{S}/t3p/p2_rs.png']])
CR['a_gb1_gray'] = gray(CR['a_gb1'])
NA, DE, BS, BM, EU, MID, AL, BE, CO, RN, RC = '#3557b7', '#1e9fb0', '#8d6e63', '#a1887f', '#2e9d5b', '#2a7bb4', '#1565c0', '#2e9d5b', '#ef6c00', '#7e57c2', '#c62828'
g = lambda x, c, w: np.exp(-((x - c)/w)**2/2)
x = np.linspace(300, 450, 400)
def ax_em(ax): ax.set_xlim(300, 450); ax.set_ylim(0, 1.4); clean(ax, 'λ de emisión (nm)', 'intensidad'); ax.set_yticks([])
def f1(ax):
    ax.plot(x, g(x, 332, 22), color=NA, lw=1.8); ax_em(ax); lab(ax, 332, 1, NA, 'plegada · 332 nm', dy=6)
def f2(ax):
    ax.plot(x, g(x, 332, 22), color='#9e9e9e', ls='--', lw=1.2); ax.plot(x, .62*g(x, 352, 26), color=DE, lw=1.8); ax_em(ax)
    lab(ax, 352, .62, DE, 'desplegada · 352 nm', dx=8, dy=6, ha='left'); lab(ax, 332, 1, '#9e9e9e', 'plegada', dy=6)
def f3(ax):
    for h, col in [(1, BS), (.7, BM), (.42, EU)]: ax.plot(x, h*g(x, 340, 24), color=col, lw=1.8)
    ax_em(ax); lab(ax, 340, 1, BS, 'sin ligando', dy=6)
    for h, col, t, xx, dy in [(.7, BM, 'poco ligando', 362, 22), (.42, EU, 'mucho ligando', 380, 6)]:
        lab(ax, xx, h*g(xx, 340, 24), col, t, dx=26, dy=dy, ha='left')
def f4(ax):
    u = np.linspace(0, 8, 200); ax.plot(u, 332 + 20/(1 + np.exp(-(u - 4)/0.5)), color='#555', lw=1.8)
    ax.set_xlim(-0.3, 8.3); ax.set_ylim(328, 362); clean(ax, '[urea] (M)', 'λmax (nm)')
    lab(ax, 0, 332, NA, 'plegada', dx=4, dy=6, ha='left'); lab(ax, 4, 342, MID, 'mitad y mitad (Cm)', dx=-6, dy=4, ha='right'); lab(ax, 8, 352, DE, 'desplegada', dx=-4, dy=6, ha='right')
flu = [
 dict(title='1 · Plegada: Trp enterrado', draw=f1, ims=[('a_gb1', NA, 'plegada')], cap='máximo hacia 330 nm\ny mucha intensidad'),
 dict(title='2 · Desplegada: Trp al agua', draw=f2, ims=[('a_gb1_gray', '#9e9e9e', 'plegada'), ('a_gb1_des', DE, 'desplegada')], cap='el máximo se va al rojo (≈ 350 nm)\ny suele bajar la intensidad'),
 dict(title='3 · Un ligando apaga el Trp', draw=f3, ims=[('a_bsa', BS, 'sin ligando'), ('a_bsa_eup', EU, 'con ligando\n(verde)')], cap='baja la intensidad sin moverse el\nmáximo (si los controles lo confirman)'),
 dict(title='4 · Curva de desplegamiento', draw=f4, ims=[('a_urea0', NA, 'plegada\n(0 M)'), ('a_urea4', MID, 'mitad y mitad\n(4 M)'), ('a_urea8', DE, 'desplegada\n(8 M)')], cap='λmax frente a [urea]: una sigmoide;\nel punto medio es la Cm'),
]
figure(flu[:2], CR, f'{O}/c3_flu_casos1.jpg'); figure(flu[2:], CR, f'{O}/c3_flu_casos2.jpg')
# ---------- CD ----------
xc = np.linspace(190, 250, 300)
def cdax(ax): ax.axhline(0, color='#bdbdbd', lw=0.8); ax.set_xlim(190, 250); ax.set_ylim(-3.2, 4.4); clean(ax, 'λ (nm)', '[θ]'); ax.set_yticks([0])
def c1(ax):
    ax.plot(xc, 3.0*g(xc, 192, 4) - 1.6*g(xc, 208, 4.5) - 1.5*g(xc, 222, 6), color=AL, lw=1.8); cdax(ax)
    lab(ax, 208, -1.95, AL, '208', dy=-5); lab(ax, 222, -1.75, AL, '222', dy=-5); ax.text(235, 2.6, 'hélice α', color=AL, fontsize=8.5, fontweight='bold', ha='center')
def c2(ax):
    ax.plot(xc, 1.6*g(xc, 196, 4) - 1.0*g(xc, 217, 7), color=BE, lw=1.8); cdax(ax)
    lab(ax, 217, -1.0, BE, '217', dy=-5); ax.text(235, 2.6, 'lámina β', color=BE, fontsize=8.5, fontweight='bold', ha='center')
def c3(ax):
    ax.plot(xc, -2.2*g(xc, 198, 5) + 0.15*g(xc, 218, 6), color=CO, lw=1.8); cdax(ax)
    lab(ax, 198, -2.2, CO, '198', dx=-6, dy=-2, ha='right'); ax.text(235, 2.6, 'desordenada', color=CO, fontsize=8.5, fontweight='bold', ha='center')
def c4(ax):
    T = np.linspace(20, 90, 200); ax.plot(T, -30 + 25/(1 + np.exp(-(T - 60)/4)), color='#555', lw=1.8)
    ax.set_xlim(17, 93); ax.set_ylim(-36, 4); clean(ax, 'T (°C)', '[θ] a 222 nm'); ax.set_yticks([0])
    ax.axvline(60, color='#bdbdbd', ls=':', lw=1); ax.text(61, -33, 'Tm', fontsize=8, color='#555')
    lab(ax, 22, -30, AL, 'hélice (plegada)', dx=2, dy=6, ha='left'); lab(ax, 88, -5, CO, 'desplegada', dx=-2, dy=6, ha='right')
cdc = [
 dict(title='1 · Hélice α', draw=c1, ims=[('c_alfa', AL, 'hélice α\n(mioglobina)')], cap='dos mínimos, a 208 y 222 nm'),
 dict(title='2 · Lámina β', draw=c2, ims=[('c_beta', BE, 'lámina β\n(tenascina)')], cap='un mínimo hacia 217 nm'),
 dict(title='3 · Desordenada', draw=c3, ims=[('c_coil', CO, 'desordenada')], cap='un mínimo hacia 198 nm y\ncasi nada a 222 nm'),
 dict(title='4 · Desplegamiento térmico', draw=c4, ims=[('c_alfa', AL, 'hélice (plegada)'), ('c_coil', CO, 'desplegada')], cap='[θ] a 222 nm frente a T: sigmoide;\nel punto medio es la Tm'),
]
figure(cdc[:2], CR, f'{O}/c3_cd_casos1.jpg'); figure(cdc[2:], CR, f'{O}/c3_cd_casos2.jpg')
# ---------- FRET de molécula única ----------
e = np.linspace(-0.1, 1.1, 300)
def hist(peaks):
    def d(ax):
        edges = np.linspace(-0.1, 1.1, 41); c = (edges[:-1] + edges[1:])/2
        ax.bar(c, sum(h*g(c, m, .08) for m, h, col, t in peaks), width=edges[1] - edges[0], color='#eeeeee', edgecolor='#cfcfcf', lw=0.4)
        for m, h, col, t in peaks: ax.plot(e, h*g(e, m, .08), color=col, lw=1.8)
        ax.set_xlim(-0.1, 1.1); ax.set_ylim(0, 1.4); clean(ax, 'eficiencia de transferencia, E', 'nº de moléculas'); ax.set_yticks([])
        for m, h, col, t in peaks: lab(ax, m, h, col, t, dy=5)
    return d
def fb(ax):
    L = np.logspace(-2, 2, 200); ax.plot(L, L/(1 + L), color='#555', lw=1.8); ax.set_xscale('log')
    ax.plot([1e-2, 1, 1], [0.5, 0.5, 0], color='#9e9e9e', ls='--', lw=1); ax.text(1.25, 0.06, 'K$_D$', fontsize=8.5, color='#555')
    ax.set_xlim(1e-2, 1e2); ax.set_ylim(0, 1.15); clean(ax, '[proteína que se une] (escala log)', 'fracción unida'); ax.set_xticks([]); ax.set_yticks([0, .5, 1]); ax.set_yticklabels(['0', '0,5', '1'])
    lab(ax, 0.02, 0.02, RN, 'casi todo libre', dx=6, dy=13, ha='left'); lab(ax, 60, 0.98, RC, 'casi todo unido', dx=-2, dy=4, ha='right')
frc = [
 dict(title='1 · Extremos lejos', draw=hist([(0.3, 1, RN, 'libre')]), ims=[('p2_free', RN, 'libre\n(extendido)')], cap='E baja: el donador (amarillo) y el\naceptor (rojo) están lejos'),
 dict(title='2 · Extremos cerca', draw=hist([(0.8, 1, RC, 'unido')]), ims=[('p2_rs', RC, 'unido\n(compacto)')], cap='E alta: la cadena se ha compactado\nal unirse a la proteína (turquesa)'),
 dict(title='3 · Dos poblaciones', draw=hist([(0.3, .55, RN, 'libre'), (0.8, .8, RC, 'unido')]), ims=[('p2_free', RN, 'libre'), ('p2_rs', RC, 'unido')], cap='dos picos: libre y unido;\nel área de cada uno = su fracción'),
 dict(title='4 · Valoración', draw=fb, ims=[('p2_free', RN, 'libre'), ('p2_rs', RC, 'unido')], cap='fracción unida frente a lo que se añade;\nen 0,5 está la K$_D$'),
]
figure(frc[:2], CR, f'{O}/c3_fret_casos1.jpg'); figure(frc[2:], CR, f'{O}/c3_fret_casos2.jpg')
