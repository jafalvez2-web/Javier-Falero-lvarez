# Casos típicos del Tema 2: SEC, SDS-PAGE, espectrometría de masas y DLS.
# Cada curva/banda lleva su nombre en su color; bajo cada proteína 3D, el mismo nombre en el mismo color.
import sys, numpy as np
from casos_lib import *
from matplotlib.patches import FancyBboxPatch
S, I = sys.argv[1], sys.argv[2]
CR = crops([[f'{S}/t2k/k_mono.png', f'{S}/t2k/k_dim.png', f'{S}/kc/s_frag.png', f'{S}/t2k/k_unf.png'], [f'{S}/t2k/k_ba.png', f'{S}/t2k/k_bs.png', f'{S}/t2k/k_cx.png'],
            [f'{S}/kc/s_ins.png', f'{S}/kc/s_insA.png'], [f'{S}/t2k/k_agg.png'],
            [f'{S}/t2ms/m_kras.png', f'{S}/t2ms/m_kras_cov.png', f'{S}/t2ms/m_kras_nc.png'], [f'{S}/t2ms/m_cyt_wt.png', f'{S}/t2ms/m_cyt_mut.png', f'{S}/t2ms/m_cyt_dim.png']])
MO, DI, AG, UN, BA, BS, CX = '#1a237e', '#c62828', '#6d4c41', '#ef6c00', '#1e88e5', '#2e9d5b', '#444444'
# ---------- SEC ----------
x = np.linspace(7, 21, 600); g = lambda c, h=1, w=0.35: h*np.exp(-((x - c)/w)**2/2)
PAT = [(9.6, '158'), (11.4, '44'), (13.0, '29'), (14.4, '13,7')]
def sec(curves, labels, ref=True, note_txt='gris: donde sale el monómero'):
    def d(ax):
        if ref: ax.axvline(14.4, color='#9e9e9e', ls='--', lw=1, zorder=1)
        for yy, col, ls in curves: ax.plot(x, yy, color=col, lw=2, ls=ls)
        for p in labels: lab(ax, *p)
        for xp, t in PAT: ax.annotate('', (xp, 1.5), (xp, 1.72), arrowprops=dict(arrowstyle='-|>', color='#888', lw=0.8)); ax.text(xp, 1.76, t, ha='center', fontsize=7, color='#777')
        ax.text(7.9, 1.76, 'V₀', ha='center', fontsize=7, color='#777'); ax.text(20.3, 1.76, 'Vt', ha='center', fontsize=7, color='#777')
        ax.text(21, 2.02, 'patrones (kDa)', ha='right', fontsize=6.5, color='#999')
        ax.set_xlim(7, 21); ax.set_ylim(0, 1.95); ax.set_xticks([8, 12, 16, 20]); clean(ax, 'volumen de elución (mL)')
    return d
secc = [
 dict(title='1 · Solo monómero', draw=sec([(g(14.4), MO, '-')], [(14.4, 1, MO, 'monómero')], ref=False), ims=[('k_mono', MO, 'monómero')], cap='un pico, junto al patrón\nde su masa'),
 dict(title='2 · Dímero', draw=sec([(g(12.6), DI, '-')], [(12.6, 1, DI, 'dímero')]), ims=[('k_dim', DI, 'dímero')], cap='sale antes que el monómero\n(línea gris): es más grande'),
 dict(title='3 · Monómero y dímero', draw=sec([(g(12.6, .5), DI, '-'), (g(14.4), MO, '-')], [(12.6, .5, DI, 'dímero'), (14.4, 1, MO, 'monómero')], note_txt=None),
      ims=[('k_dim', DI, 'dímero'), ('k_mono', MO, 'monómero')], cap='dos picos separados:\ndos especies'),
 dict(title='4 · Agregado', draw=sec([(g(8.0, .45, .25), AG, '-'), (g(14.4), MO, '-')], [(8.0, .45, AG, 'agregado'), (14.4, 1, MO, 'monómero')], note_txt=None),
      ims=[('k_agg', AG, 'agregado\n(a menor escala)'), ('k_mono', MO, 'monómero')], cap='pico en V₀: el agregado es tan grande\nque no entra en ningún poro'),
 dict(title='5 · A y B se unen', draw=sec([(g(14.9, .6), BA, '-'), (g(16.5, .6), BS, '-'), (g(12.8, 1), CX, '-')],
      [(14.9, .6, BA, 'A sola', 0, 22), (16.5, .6, BS, 'B sola', 0, 6), (12.8, 1, CX, 'mezcla A + B', -6, 2, 'right')], ref=False),
      ims=[('k_ba', BA, 'A sola'), ('k_bs', BS, 'B sola'), ('k_cx', CX, 'mezcla:\ncomplejo A·B')], cap='la mezcla sale antes que cada\nuna: forman un complejo'),
 dict(title='6 · A y B no se unen', draw=sec([(g(14.9, .6), BA, '-'), (g(16.5, .6), BS, '-'), (g(14.9, .6) + g(16.5, .6), CX, (0, (2, 2)))],
      [(14.9, .6, BA, 'A sola', 0, 22), (16.5, .6, BS, 'B sola', 0, 6), (9.9, 0.42, CX, 'a trazos: mezcla A + B,\njusto encima de A y B', 0, 4, 'center', False)], ref=False),
      ims=[('k_ba', BA, 'A sola'), ('k_bs', BS, 'B sola')], cap='la mezcla (a trazos) da los dos\npicos de siempre: no se unen'),
 dict(title='7 · Desordenada o alargada', draw=sec([(g(12.3), UN, '-')], [(12.3, 1, UN, 'desordenada')]), ims=[('k_unf', UN, 'desordenada')], cap='misma masa que el monómero, pero\nsale antes (línea gris): ocupa más'),
]
figure(secc[:2], CR, f'{I}/c2_sec_casos1.jpg'); figure(secc[2:4], CR, f'{I}/c2_sec_casos2.jpg'); figure(secc[4:6], CR, f'{I}/c2_sec_casos3.jpg'); figure(secc[6:], CR, f'{I}/c2_sec_casos4.jpg')
# ---------- SDS-PAGE ----------
LAD = [2.5, 5, 10, 15, 25, 35]
def gel(bands_nr, bands_r):
    def d(ax):
        ax.set_yscale('log'); ax.set_ylim(40, 2); ax.set_xlim(0, 4.3); ax.yaxis.set_minor_locator(matplotlib.ticker.NullLocator()); ax.yaxis.set_major_locator(matplotlib.ticker.NullLocator())
        for m in LAD: ax.add_patch(FancyBboxPatch((0.25, m*0.96), 0.5, m*0.08, boxstyle='round,pad=0', fc='#9e9e9e', ec='none')); ax.text(-0.05, m, str(m).replace('.', ','), ha='right', va='center', fontsize=7.5, color='#555')
        for xl, bands in ((1.4, bands_nr), (2.6, bands_r)):
            for m, col, name in bands:
                ax.add_patch(FancyBboxPatch((xl - 0.35, m*0.955), 0.7, m*0.09, boxstyle='round,pad=0', fc=col, ec='none'))
                if name: ax.text(xl + 0.42, m, name, ha='left', va='center', fontsize=7.5, color=col, fontweight='bold')
        ax.set_xticks([0.5, 1.4, 2.6]); ax.set_xticklabels(['M', 'sin\nreductor', 'con\nreductor'], fontsize=7.5)
        for s in ax.spines.values(): s.set_visible(False)
        ax.tick_params(length=0); ax.text(-0.05, 1.6, 'kDa', ha='right', fontsize=7.5, color='#555')
    return d
IN, IB, IA = '#8e24aa', '#7b1fa2', '#d81b60'
sds = [
 dict(title='1 · Monómero', draw=gel([(12, MO, None)], [(12, MO, 'monómero')]), ims=[('k_mono', MO, 'monómero')], cap='la misma banda con y sin\nreductor: una cadena'),
 dict(title='2 · Dímero sin puentes S–S', draw=gel([(12, DI, None)], [(12, DI, 'una cadena')]), ims=[('k_dim', DI, 'dímero')], cap='el SDS separa las dos cadenas:\nsale la banda de una sola'),
 dict(title='3 · Cadenas unidas por S–S', draw=gel([(5.8, IN, 'A+B')], [(3.4, IB, 'cadena B'), (2.4, IA, 'cadena A')]),
      ims=[('s_ins', IN, 'A+B unidas\n(sin reductor)'), ('s_insA', IB, 'separadas\n(con reductor)')], cap='sin reductor, las dos juntas;\ncon reductor, cada cadena'),
 dict(title='4 · Proteína degradada', draw=gel([(12, MO, None), (6.8, '#5c6bc0', None), (5.3, '#9fa8da', None)], [(12, MO, 'entera'), (6.8, '#5c6bc0', 'trozos'), (5.3, '#9fa8da', None)]),
      ims=[('k_mono', MO, 'entera'), ('s_frag', '#5c6bc0', 'trozos')], cap='bandas más pequeñas que la\ncadena: trozos de la proteína'),
]
figure(sds[:2], CR, f'{I}/c2_sds_casos1.jpg'); figure(sds[2:], CR, f'{I}/c2_sds_casos2.jpg')
# ---------- MS (espectros deconvolucionados: masa en el eje X) ----------
fmt = lambda m: f'{m:,.0f}'.replace(',', ' ')
def ms(peaks, lo, hi, ref=None, ref_txt=None):
    def d(ax):
        xx = np.linspace(lo, hi, 2000)
        if ref: ax.axvline(ref, color='#9e9e9e', ls='--', lw=1)
        for p in peaks: ax.plot(xx, p[1]*np.exp(-((xx - p[0])/((hi - lo)/250))**2/2), color=p[2], lw=1.8)
        ax.set_ylim(0, 1.75); ax.set_xlim(lo, hi); clean(ax, 'masa (Da)'); ax.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(3))
        ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, p: fmt(v)))
        for p in peaks:
            m, h, col, name = p[:4]; dx = p[4] if len(p) > 4 else 0
            lab(ax, m, h, col, f'{name}\n{fmt(m)}', dx=dx, dy=6)
    return d
K, KC, KN, CW, CM, CD = '#222222', '#c62828', '#1e5aa8', '#222222', '#c62828', '#2e7d32'
msc = [
 dict(title='1 · La proteína esperada', draw=ms([(19292, 1, K, 'KRAS')], 18900, 20200), ims=[('m_kras', K, 'KRAS')], cap='un pico en la masa calculada\ncon la secuencia'),
 dict(title='2 · Un aminoácido cambiado', draw=ms([(12235, 1, CW, 'silvestre', -22), (12277, .8, CM, 'mutante', 22)], 12100, 12420), ims=[('m_cyt_wt', CW, 'silvestre'), ('m_cyt_mut', CM, 'mutante')],
      cap='el mutante se desplaza lo que\ncambia la masa (aquí, +42 Da)'),
 dict(title='3 · Ligando covalente', draw=ms([(19853, 1, KC, 'KRAS + ligando')], 18900, 20200, 19292, 'gris: KRAS sola'), ims=[('m_kras_cov', KC, 'KRAS + ligando')], cap='un pico = proteína + ligando (+561 Da);\nlínea gris: KRAS sola (19 292)'),
 dict(title='4 · Ligando no covalente', draw=ms([(19292, 1, KN, 'solo KRAS')], 18900, 20200), ims=[('m_kras_nc', KN, 'el ligando\nse suelta')], cap='en condiciones desnaturalizantes\nse suelta: solo sale la proteína'),
 dict(title='5 · Unión parcial', draw=ms([(19292, .6, K, 'sin ligando'), (19853, 1, KC, 'con ligando')], 18900, 20200), ims=[('m_kras', K, 'sin ligando'), ('m_kras_cov', KC, 'con ligando')],
      cap='dos picos: una parte sin\nligando y otra con él'),
 dict(title='6 · Dímero covalente', draw=ms([(12235, 1, CW, 'monómero'), (24470, .4, CD, 'dímero')], 11000, 26000), ims=[('m_cyt_wt', CW, 'monómero'), ('m_cyt_dim', CD, 'dímero')],
      cap='un pico al doble de la masa:\ndos cadenas unidas'),
]
figure(msc[:2], CR, f'{I}/c2_ms_casos1.jpg'); figure(msc[2:4], CR, f'{I}/c2_ms_casos2.jpg'); figure(msc[4:], CR, f'{I}/c2_ms_casos3.jpg')
# ---------- DLS (distribución en intensidad) ----------
def dls(peaks, ref=True):
    def d(ax):
        xx = np.logspace(0, 4, 800)
        if ref: ax.axvline(4.0, color='#9e9e9e', ls='--', lw=1); note(ax, 'gris: tamaño del monómero', 'tr')
        for c, h, w, col, name in peaks: ax.plot(xx, h*np.exp(-(np.log10(xx/c)/w)**2/2), color=col, lw=1.8)
        ax.set_xscale('log'); ax.set_xlim(1, 1e4); ax.set_ylim(0, 1.45); clean(ax, 'diámetro (nm)')
        ax.set_xticks([1, 10, 100, 1000, 10000]); ax.set_xticklabels(['1', '10', '100', '1000', '10⁴'])
        for c, h, w, col, name in peaks: lab(ax, c, h, col, name, dx=(10 if ref and c < 10 else 0), dy=5, ha=('left' if ref and c < 10 else 'center'))
    return d
dlc = [
 dict(title='1 · Monómero, monodispersa', draw=dls([(4, 1, .07, MO, 'monómero')], ref=False), ims=[('k_mono', MO, 'monómero')], cap='un pico estrecho de pocos nm;\nPDI bajo (< 0,1)'),
 dict(title='2 · Dímero u oligómero', draw=dls([(5.6, 1, .07, DI, 'dímero')]), ims=[('k_dim', DI, 'dímero')], cap='un pico algo mayor que el\ndel monómero'),
 dict(title='3 · Con unos pocos agregados', draw=dls([(4, .45, .07, MO, 'monómero'), (300, 1, .12, AG, 'agregados')], ref=False), ims=[('k_mono', MO, 'monómero'), ('k_agg', AG, 'agregados')],
      cap='pico de cientos de nm: en intensidad\ndomina aunque sean muy pocos'),
 dict(title='4 · Desplegada', draw=dls([(9, 1, .11, UN, 'desplegada')]), ims=[('k_unf', UN, 'desplegada')], cap='la cadena abierta ocupa más:\npico mayor y más ancho'),
 dict(title='5 · Polidispersa', draw=dls([(12, 1, .45, '#555555', 'mezcla de tamaños')], ref=False), ims=[('k_mono', MO, 'monómero'), ('k_dim', DI, 'dímero'), ('k_agg', AG, 'agregados')],
      cap='un pico muy ancho: hay de todo\n(las tres a la vez); PDI alto (> 0,3)'),
]
figure(dlc[:2], CR, f'{I}/c2_dls_casos1.jpg'); figure(dlc[2:4], CR, f'{I}/c2_dls_casos2.jpg'); figure(dlc[4:], CR, f'{I}/c2_dls_casos3.jpg')
