# Casos típicos del Tema 3: fluorescencia del Trp, CD en el UV lejano y FRET.
import sys, numpy as np
from casos_lib import *
S, I = sys.argv[1], sys.argv[2]
CR = crops([[f'{S}/t3a/a_gb1.png', f'{S}/t3a/a_gb1_des.png'], [f'{S}/t3a/a_bsa.png', f'{S}/t3a/a_bsa_eup.png'], [f'{S}/t3a/a_urea0.png', f'{S}/t3a/a_urea4.png', f'{S}/t3a/a_urea8.png'],
            [f'{S}/kc/c_alfa.png', f'{S}/kc/c_beta.png', f'{S}/kc/c_coil.png'], [f'{S}/t3p/p2_free.png', f'{S}/t3p/p2_rs.png']])
NA, DE, BS, EU, AL, BE, CO, RN, RC = '#3557b7', '#1e9fb0', '#8d6e63', '#2e9d5b', '#1565c0', '#2e9d5b', '#ef6c00', '#7e57c2', '#c62828'
g = lambda x, c, w: np.exp(-((x - c)/w)**2/2)
# ---------- fluorescencia ----------
def em(curves, ref=False):
    def d(ax):
        x = np.linspace(300, 450, 400)
        if ref: ax.plot(x, g(x, 332, 22), color='#9e9e9e', ls='--', lw=1)
        for c, h, col in curves: ax.plot(x, h*np.exp(-((x - c)/(22 if c < 340 else 26))**2/2), color=col, lw=1.8)
        ax.set_xlim(300, 450); ax.set_ylim(0, 1.4); clean(ax, 'λ de emisión (nm)', 'intensidad')
        ax.set_yticks([]); return [(c, h + 0.17, col) for c, h, col in curves[:1]] + ([(curves[-1][0] + 30, curves[-1][1]*0.6, curves[-1][2])] if len(curves) > 1 else [])
    return d
def sig(ax):
    u = np.linspace(0, 8, 200); y = 332 + 20/(1 + np.exp(-(u - 4)/0.5)); ax.plot(u, y, color='#555', lw=1.8)
    ax.set_xlim(-0.3, 8.3); ax.set_ylim(328, 360); clean(ax, '[urea] (M)', 'λmax (nm)')
    return [(0, 336, NA), (4, 346, '#2a7bb4'), (8, 356, DE)]
flu = [
 dict(title='1 · Plegada: Trp enterrado', draw=em([(332, 1, NA)]), ims=[('a_gb1', NA)], cap='máximo hacia 330 nm\ny mucha intensidad'),
 dict(title='2 · Desplegada: Trp al agua', draw=em([(352, .62, DE)], ref=True), ims=[('a_gb1_des', DE)], cap='el máximo se va al rojo (≈ 350 nm)\ny suele bajar (gris: plegada)'),
 dict(title='3 · Un ligando apaga el Trp', draw=lambda ax: [p for p in (em([(340, 1, BS), (340, .7, '#a1887f'), (340, .42, EU)])(ax))], ims=[('a_bsa', BS), ('a_bsa_eup', EU)], cap='baja la intensidad sin moverse el\nmáximo: se une cerca del Trp'),
 dict(title='4 · Curva de desplegamiento', draw=sig, ims=[('a_urea0', NA), ('a_urea4', '#2a7bb4'), ('a_urea8', DE)], cap='λmax frente a [urea]: una sigmoide;\nel punto medio es la Cm'),
]
figure(flu[:2], CR, f'{I}/../emm03/c3_flu_casos1.jpg'); figure(flu[2:], CR, f'{I}/../emm03/c3_flu_casos2.jpg')
# ---------- CD ----------
def cd(kind, col):
    def d(ax):
        x = np.linspace(190, 250, 300)
        if kind == 'a': y = 3.0*g(x, 192, 4) - 1.6*g(x, 208, 4.5) - 1.5*g(x, 222, 6); m = [(192, 3.4), (208, -2.1), (222, -1.9)]
        elif kind == 'b': y = 1.6*g(x, 196, 4) - 1.0*g(x, 217, 7); m = [(196, 2.0), (217, -1.4)]
        else: y = -2.2*g(x, 198, 5) + 0.15*g(x, 218, 6); m = [(198, -2.6)]
        ax.axhline(0, color='#bdbdbd', lw=0.8); ax.plot(x, y, color=col, lw=1.8)
        for xx, yy in m: ax.text(xx + 1.5, yy*0.95, f'{xx}', fontsize=7.5, color=col, ha='left')
        ax.set_xlim(190, 250); ax.set_ylim(-3.2, 4.2); clean(ax, 'λ (nm)', '[θ]'); ax.set_yticks([0]); return [(m[0][0], m[0][1] + (0.5 if m[0][1] > 0 else -0.5), col)]
    return d
def tm(ax):
    T = np.linspace(20, 90, 200); y = -30 + 25/(1 + np.exp(-(T - 60)/4)); ax.plot(T, y, color='#555', lw=1.8)
    ax.set_xlim(17, 93); ax.set_ylim(-36, 2); clean(ax, 'T (°C)', '[θ]₂₂₂'); ax.set_yticks([0]); ax.axvline(60, color='#bdbdbd', ls=':', lw=1); ax.text(61, -20, 'Tm', fontsize=8, color='#555')
    return [(22, -27, AL), (88, -2.5, CO)]
cdc = [
 dict(title='1 · Hélice α', draw=cd('a', AL), ims=[('c_alfa', AL)], cap='dos mínimos, a 208 y 222 nm\n(mioglobina, PDB 1A6M)'),
 dict(title='2 · Lámina β', draw=cd('b', BE), ims=[('c_beta', BE)], cap='un mínimo hacia 217 nm\n(tenascina, PDB 1TEN)'),
 dict(title='3 · Desordenada', draw=cd('c', CO), ims=[('c_coil', CO)], cap='un mínimo hacia 198 nm y\ncasi nada a 222 nm'),
 dict(title='4 · Desplegamiento térmico', draw=tm, ims=[('c_alfa', AL), ('c_coil', CO)], cap='[θ]₂₂₂ frente a T: sigmoide;\nel punto medio es la Tm'),
]
figure(cdc[:2], CR, f'{I}/../emm03/c3_cd_casos1.jpg'); figure(cdc[2:], CR, f'{I}/../emm03/c3_cd_casos2.jpg')
# ---------- FRET de molécula única ----------
def hist(peaks):
    def d(ax):
        e = np.linspace(-0.1, 1.1, 300); edges = np.linspace(-0.1, 1.1, 41); c = (edges[:-1] + edges[1:])/2
        tot = sum(h*g(c, m, .08) for m, h, col in peaks)
        ax.bar(c, tot, width=edges[1] - edges[0], color='#e0e0e0', edgecolor='#bdbdbd', lw=0.4)
        for m, h, col in peaks: ax.plot(e, h*g(e, m, .08), color=col, lw=1.8)
        ax.set_xlim(-0.1, 1.1); ax.set_ylim(0, 1.35); clean(ax, 'eficiencia de transferencia, E')
        return [(m, h + 0.18, col) for m, h, col in peaks]
    return d
def fb(ax):
    L = np.logspace(-2, 2, 200); f = L/(1 + L); ax.plot(L, f, color='#555', lw=1.8); ax.set_xscale('log')
    ax.axhline(0.5, color='#bdbdbd', ls=':', lw=1); ax.axvline(1, color='#bdbdbd', ls=':', lw=1); ax.text(1.2, 0.08, 'K$_D$', fontsize=8, color='#555')
    ax.set_xlim(1e-2, 1e2); ax.set_ylim(0, 1.1); clean(ax, '[ligando] (escala log)', 'fracción unida'); ax.set_xticks([])
    return [(0.02, 0.12, RN), (50, 1.06, RC)]
frc = [
 dict(title='1 · Extremos lejos', draw=hist([(0.3, 1, RN)]), ims=[('p2_free', RN)], cap='E baja: la cadena está\nextendida'),
 dict(title='2 · Extremos cerca', draw=hist([(0.8, 1, RC)]), ims=[('p2_rs', RC)], cap='E alta: la cadena se ha\ncompactado (al unirse)'),
 dict(title='3 · Dos poblaciones', draw=hist([(0.3, .55, RN), (0.8, .8, RC)]), ims=[('p2_free', RN), ('p2_rs', RC)], cap='dos picos: libre y unida;\nel área de cada uno = su fracción'),
 dict(title='4 · Valoración', draw=fb, ims=[('p2_free', RN), ('p2_rs', RC)], cap='fracción unida frente a [ligando];\na la mitad, la K$_D$'),
]
figure(frc[:2], CR, f'{I}/../emm03/c3_fret_casos1.jpg'); figure(frc[2:], CR, f'{I}/../emm03/c3_fret_casos2.jpg')
