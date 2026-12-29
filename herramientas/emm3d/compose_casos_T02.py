# Casos típicos del Tema 2: SDS-PAGE, espectrometría de masas y DLS.
import sys, numpy as np
from casos_lib import *
from matplotlib.patches import FancyBboxPatch
S, I = sys.argv[1], sys.argv[2]
CR = crops([[f'{S}/t2k/k_mono.png', f'{S}/t2k/k_dim.png', f'{S}/kc/s_frag.png'], [f'{S}/kc/s_ins.png', f'{S}/kc/s_insA.png'], [f'{S}/t2k/k_agg.png'], [f'{S}/t2k/k_unf.png'],
            [f'{S}/t2ms/m_kras.png', f'{S}/t2ms/m_kras_cov.png', f'{S}/t2ms/m_kras_nc.png'], [f'{S}/t2ms/m_cyt_wt.png', f'{S}/t2ms/m_cyt_mut.png', f'{S}/t2ms/m_cyt_dim.png']])
MO, DI, AG, UN = '#1a237e', '#c62828', '#6d4c41', '#ef6c00'
# ---------- SDS-PAGE ----------
LAD = [2.5, 5, 10, 15, 25, 35]
def gel(bands_nr, bands_r):
    def d(ax):
        ax.set_yscale('log'); ax.set_ylim(40, 2); ax.set_xlim(0, 3.2); ax.yaxis.set_minor_locator(matplotlib.ticker.NullLocator()); ax.yaxis.set_major_locator(matplotlib.ticker.NullLocator())
        for m in LAD: ax.add_patch(FancyBboxPatch((0.25, m*0.96), 0.5, m*0.08, boxstyle='round,pad=0', fc='#9e9e9e', ec='none')); ax.text(-0.05, m, str(m).replace('.', ','), ha='right', va='center', fontsize=7.5, color='#555')
        pts = []
        for x, bands in ((1.5, bands_nr), (2.6, bands_r)):
            for m, col, num in bands:
                ax.add_patch(FancyBboxPatch((x - 0.35, m*0.955), 0.7, m*0.09, boxstyle='round,pad=0', fc=col, ec='none'))
                if num: pts.append((x + 0.55, m, col, num))
        ax.set_xticks([0.5, 1.5, 2.6]); ax.set_xticklabels(['M', 'no\nreductora', 'reductora'], fontsize=7.5); ax.set_yticks([])
        for s in ax.spines.values(): s.set_visible(False)
        ax.text(-0.05, 1.6, 'kDa', ha='right', fontsize=7.5, color='#555')
        for x, m, col, num in pts: mark(ax, x, m, col, num, ms=11)
        return []
    return d
sds = [
 dict(title='1 · Monómero', draw=gel([(12, MO, 1)], [(12, MO, 0)]), ims=[('k_mono', MO)], cap='la misma banda con y sin\nreductor: una cadena'),
 dict(title='2 · Dímero sin puentes S–S', draw=gel([(12, DI, 1)], [(12, DI, 0)]), ims=[('k_dim', DI)], cap='el SDS separa las cadenas:\nsale la banda de una sola'),
 dict(title='3 · Cadenas unidas por S–S', draw=gel([(5.8, '#8e24aa', 1)], [(3.4, '#7b1fa2', 2), (2.4, '#d81b60', 0)]), ims=[('s_ins', '#8e24aa'), ('s_insA', '#7b1fa2')],
      cap='sin reductor, las dos juntas;\ncon reductor, cada cadena'),
 dict(title='4 · Proteína degradada', draw=gel([(12, MO, 1), (6.8, '#5c6bc0', 2), (5.3, '#9fa8da', 0)], [(12, MO, 0), (6.8, '#5c6bc0', 0), (5.3, '#9fa8da', 0)]), ims=[('k_mono', MO), ('s_frag', '#5c6bc0')],
      cap='bandas más pequeñas que la\ncadena: trozos de la proteína'),
]
figure(sds[:2], CR, f'{I}/c2_sds_casos1.jpg'); figure(sds[2:], CR, f'{I}/c2_sds_casos2.jpg')
# ---------- MS (espectros deconvolucionados, masa en el eje X) ----------
def ms(peaks, lo, hi, ref=None):
    def d(ax):
        x = np.linspace(lo, hi, 2000)
        if ref: ax.axvline(ref, color='#9e9e9e', ls='--', lw=1)
        for m, h, col in peaks: ax.plot(x, h*np.exp(-((x - m)/((hi - lo)/250))**2/2), color=col, lw=1.8)
        ax.set_ylim(0, 1.6); ax.set_xlim(lo, hi); clean(ax, 'masa (Da)'); ax.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(3)); ax.ticklabel_format(useOffset=False, style='plain')
        ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, p: f'{v:,.0f}'.replace(',', ' ')))
        for m, h, col in peaks: ax.text(m + (hi - lo)*0.02, h*0.75, f'{m:,.0f}'.replace(',', ' '), ha='left', fontsize=7.5, color=col)
        return [(m, h + 0.22, col) for m, h, col in peaks]
    return d
K, KC, KN, CW, CM, CD = '#222222', '#c62828', '#1e5aa8', '#222222', '#c62828', '#2e7d32'
msc = [
 dict(title='1 · La proteína esperada', draw=ms([(19292, 1, K)], 18900, 20200), ims=[('m_kras', K)], cap='un pico en la masa calculada\ncon la secuencia'),
 dict(title='2 · Un aminoácido cambiado', draw=ms([(12235, 1, CW), (12277, .8, CM)], 12100, 12420), ims=[('m_cyt_wt', CW), ('m_cyt_mut', CM)], cap='el mutante se desplaza lo que\ncambia la masa (aquí, +42 Da)'),
 dict(title='3 · Ligando covalente', draw=ms([(19853, 1, KC)], 18900, 20200, 19292), ims=[('m_kras_cov', KC)], cap='pico = proteína + ligando\n(+561 Da; gris: proteína sola)'),
 dict(title='4 · Ligando no covalente', draw=ms([(19292, 1, KN)], 18900, 20200), ims=[('m_kras_nc', KN)], cap='en condiciones desnaturalizantes\nse suelta: solo la proteína'),
 dict(title='5 · Unión parcial', draw=ms([(19292, .6, K), (19853, 1, KC)], 18900, 20200), ims=[('m_kras', K), ('m_kras_cov', KC)], cap='dos picos: una parte sin\nligando y otra con él'),
 dict(title='6 · Dímero covalente', draw=ms([(12235, 1, CW), (24470, .4, CD)], 11000, 26000), ims=[('m_cyt_wt', CW), ('m_cyt_dim', CD)], cap='un pico al doble de la masa:\ndos cadenas unidas'),
]
figure(msc[:2], CR, f'{I}/c2_ms_casos1.jpg'); figure(msc[2:4], CR, f'{I}/c2_ms_casos2.jpg'); figure(msc[4:], CR, f'{I}/c2_ms_casos3.jpg')
# ---------- DLS (distribución en intensidad) ----------
def dls(peaks, ref=4.0):
    def d(ax):
        x = np.logspace(0, 4, 800)
        if ref: ax.axvline(ref, color='#9e9e9e', ls='--', lw=1)
        for c, h, w, col in peaks: ax.plot(x, h*np.exp(-(np.log10(x/c)/w)**2/2), color=col, lw=1.8)
        ax.set_xscale('log'); ax.set_xlim(1, 1e4); ax.set_ylim(0, 1.35); clean(ax, 'diámetro (nm)')
        ax.set_xticks([1, 10, 100, 1000, 10000]); ax.set_xticklabels(['1', '10', '100', '1000', '10⁴'])
        return [(c, h + 0.18, col) for c, h, w, col in peaks]
    return d
dlc = [
 dict(title='1 · Monómero, monodispersa', draw=dls([(4, 1, .07, MO)]), ims=[('k_mono', MO)], cap='un pico estrecho de pocos nm;\nPDI bajo (< 0,1)'),
 dict(title='2 · Dímero u oligómero', draw=dls([(5.6, 1, .07, DI)]), ims=[('k_dim', DI)], cap='un pico algo mayor que el\nmonómero (línea gris)'),
 dict(title='3 · Con unos pocos agregados', draw=dls([(4, .45, .07, MO), (300, 1, .12, AG)]), ims=[('k_mono', MO), ('k_agg', AG)], cap='pico de cientos de nm: en intensidad\ndomina aunque sean muy pocos'),
 dict(title='4 · Desplegada', draw=dls([(9, 1, .11, UN)]), ims=[('k_unf', UN)], cap='la cadena abierta ocupa más:\npico mayor y más ancho'),
 dict(title='5 · Polidispersa', draw=dls([(12, 1, .45, '#555555')]), ims=[('k_mono', MO), ('k_dim', DI), ('k_agg', AG)], cap='un pico muy ancho: tamaños de\ntodo tipo; PDI alto (> 0,3)'),
]
figure(dlc[:2], CR, f'{I}/c2_dls_casos1.jpg'); figure(dlc[2:4], CR, f'{I}/c2_dls_casos2.jpg'); figure(dlc[4:], CR, f'{I}/c2_dls_casos3.jpg')
