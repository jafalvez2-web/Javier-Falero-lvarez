# Agregación, DLS, MALS y AUC del Tema 2: debajo de cada curva o pico, lo que hay en la muestra (proteínas reales).
import sys, numpy as np
from comp import *
R, I = sys.argv[1], sys.argv[2]
BL, RD = '#1f3b73', '#c62828'
def g(x, m, s, a=1): return a*np.exp(-0.5*((x - m)/s)**2)
def ln(r, m, s, a=1): return a*np.exp(-(np.log(r/m))**2/(2*s**2))
f = lambda n: f'{R}/{n}.png'

# ---- oligómero frente a agregado (esquema) ----
fig = plt.figure(figsize=(11, 4.6)); ims = union_crop([f('s_olig'), f('s_agg_coils')])
fig.text(0.27, 0.95, 'OLIGÓMERO (estado nativo)', ha='center', fontsize=12, color='#1a8a3a', fontweight='bold')
fig.text(0.75, 0.95, 'AGREGADO (casi siempre por desnaturalización)', ha='center', fontsize=12, color=RD, fontweight='bold')
row(fig, ims, ['hemoglobina: SIEMPRE 4 cadenas (2 α + 2 β),\ncon contactos concretos → tiene función.\nTodas las partículas iguales → monodisperso',
               'cadenas desplegadas pegadas al azar\npor sus zonas hidrofóbicas: tamaño variable\n(polidisperso) y sin función'], ['#1a8a3a', RD], [0.27, 0.75], 0.88, 0.3)
save(fig, f'{I}/c2_olig_agreg.jpg')

# ---- UV con agregados ----
fig = plt.figure(figsize=(11, 6.6)); a = fig.add_axes([0.08, 0.5, 0.86, 0.44]); lam = np.linspace(240, 400, 400)
prot = g(lam, 278, 11, 1.0) + g(lam, 230, 12, 1.5); scat = 0.16*(300/lam)**4
a.plot(lam, prot, color=BL, lw=2.2); a.plot(lam, prot + scat, color=RD, lw=2.2); a.fill_between(lam, prot, prot + scat, color=RD, alpha=0.12)
a.axvspan(320, 400, color='#eeeeee', zorder=0); a.text(372, 0.42, 'zona sin absorción de la\nproteína (> 320 nm):\ndebería ser ≈ 0', ha='center', fontsize=9, color=GR)
a.annotate('la «línea base» sube hacia λ cortas:\nluz DISPERSADA por los agregados (∝ 1/λ⁴)', (330, 0.13), (355, 0.85), fontsize=9.3, color=RD, arrowprops=dict(arrowstyle='->', color=RD), ha='center')
a.text(279, 1.04, 'proteína soluble', color=BL, fontsize=10, ha='center'); a.text(300, 0.62, 'con agregados', color=RD, fontsize=10)
a.set_xlabel('λ (nm)'); a.set_ylabel('absorbancia aparente'); a.set_ylim(0, 1.25); a.set_xlim(240, 400); axes_clean(a)
ims = union_crop([f('s_buena'), f('s_agreg')])
row(fig, ims, ['curva azul: proteínas sueltas.\nSolo absorben (a 280 nm)', 'curva roja: proteínas + agregados (rojo).\nLos agregados, grandes, dispersan la luz\na todas las λ'], [BL, RD], [0.28, 0.74], 0.36, 0.4,
    sources=[(279, 1.0), (300, 0.6)], ax=a)
save(fig, f'{I}/c2_uv_agreg.jpg')

# ---- diapositiva UV del anticuerpo ----
fig, ax, yb = fig_for_image(f'{I}/d21.jpg', 9, 2.6); ims = union_crop([f('s_igg_ctrl'), f('s_igg_5'), f('s_igg_15')])
row(fig, ims, ['control: anticuerpos\n(IgG) sueltos', '5 min a 65 °C: empiezan\na pegarse', '10 min a 65 °C (o 15 ciclos de\ncongelación): más agregados'],
    ['#2e7d32', '#1f5fbf', '#d62728'], [0.17, 0.5, 0.83], yb - 0.015, 0.3, fs=8.5, sources=[(110, 563), (120, 578), (125, 593)], ax=ax)
save(fig, f'{I}/c2_d21.jpg')

# ---- DLS: qué hay en la cubeta en cada caso ----
tau = np.logspace(-1, 6, 400); ideal = 0.85*np.exp(-tau/40); gg = np.random.default_rng(4)
cases = [('Muestra buena', ideal, 's_buena', BL, 'solo proteínas sueltas,\ntodas iguales'),
         ('Polvo', ideal + 0.03 + 0.04*gg.normal(size=400)*(tau > 300), 's_polvo', RD, 'una mota de polvo (marrón),\nenorme e irregular'),
         ('Burbuja', np.where(tau < 1e4, 0.85*np.exp(-tau/40)*0.6 + 0.3*np.exp(-tau/2e3), 0.0), 's_burbuja', RD, 'una burbuja de aire:\nuna «partícula» gigante'),
         ('Agregados', 0.75*np.exp(-tau/40) + 0.15*np.exp(-tau/3e4) + 0.04, 's_agreg', RD, 'proteínas pegadas (rojo):\ngrandes y lentas')]
ims = union_crop([f(c[2]) for c in cases]); fig = plt.figure(figsize=(12, 5.6))
for k, ((t, y, d, c, cap), im) in enumerate(zip(cases, ims)):
    a = fig.add_axes([0.04 + 0.245*k, 0.6, 0.2, 0.32]); a.plot(tau, ideal, '--', color=BL, lw=1.4)
    a.plot(tau, y, color=c, lw=1.8); a.set_xscale('log'); a.set_ylim(-0.05, 1); axes_clean(a); a.set_xlabel('τ (log)', fontsize=9); a.set_title(t, fontsize=11, color=c, fontweight='bold')
    if k == 0: a.set_ylabel('g$_2$ − 1', fontsize=9)
    sub = ['cae una vez; la base\nqueda plana en 0', 'línea base con ruido,\nmal ajuste, PDI alto', 'escalón y mal ajuste,\nintensidad rara', 'hombro a τ largos;\nla base no llega a 0'][k]
    a.text(2e3, 0.55, sub, fontsize=8.3, color=c, ha='center')
    put(fig, im, 0.14 + 0.245*k, 0.47, w=0.225); fig.text(0.14 + 0.245*k, 0.11, cap, ha='center', va='top', fontsize=9, color=c, fontweight='bold')
fig.text(0.5, 0.975, 'arriba, la curva de autocorrelación (discontinua azul = muestra buena, para comparar); debajo, lo que hay en la cubeta', ha='center', fontsize=9, color=GR)
save(fig, f'{I}/c2_dls_artef.jpg')

# ---- una sola muestra: parte desplegada (un pico) o agregados (dos picos) ----
r = np.logspace(np.log10(0.3), np.log10(2000), 900); nat, des, agg = ln(r, 3.5, 0.17, 0.255), ln(r, 5.0, 0.33, 0.105), ln(r, 300, 0.35, 0.09)
fig = plt.figure(figsize=(11, 6.4)); ims = union_crop([f('s_mezcla'), f('s_agreg')])
for k, (tit, cap) in enumerate([('Una muestra con la mitad desplegada', 'nativas (azul) y desplegadas (rojo) a la vez:\nUN solo pico, algo a la derecha y más ancho\n(3,5 y 5 nm están demasiado cerca para separarlos)'),
                                ('Una muestra con agregados', 'proteínas sueltas (azul) y agregados (rojo):\nDOS picos, el de los agregados a cientos de nm.\nComprueba en número/volumen cuántos son')]):
    a = fig.add_axes([0.06 + 0.5*k, 0.6, 0.4, 0.33])
    if k == 0: a.plot(r, 0.5*nat + 0.5*des, color='#6a3d9a', lw=2.2); a.plot(r, 0.5*nat, '--', color=BL, lw=1.1); a.plot(r, 0.5*des, '--', color=RD, lw=1.1); a.text(9, 0.17, 'morado: lo que se mide\n(suma de azul y rojo)', fontsize=8.5, color='#6a3d9a')
    else: a.plot(r, 0.85*nat, color=BL, lw=2.2); a.plot(r, 0.6*agg, color=RD, lw=2.2)
    a.set_xscale('log'); a.set_xlim(0.3, 2000); a.set_ylim(0, 0.3); axes_clean(a); a.set_xlabel('R$_H$ (nm, log)', fontsize=9); a.set_ylabel('intensidad relativa', fontsize=9)
    a.set_title(tit, fontsize=11, color=BR, fontweight='bold')
    put(fig, ims[k], 0.26 + 0.5*k, 0.47, w=0.33); fig.text(0.26 + 0.5*k, 0.12, cap, ha='center', va='top', fontsize=9.3, color=GR)
save(fig, f'{I}/c2_una_muestra.jpg')

# ---- cumulantes frente a distribución ----
fig = plt.figure(figsize=(11, 6.2)); d = np.logspace(0, 4, 400); G = lambda mu, sg: np.exp(-(np.log10(d) - np.log10(mu))**2/(2*sg**2))
for k, (t, y, c) in enumerate([('Cumulantes: UN tamaño medio + PDI\n(para muestras monodispersas)', G(6, 0.08), BL), ('Distribución: VARIAS poblaciones\n(para muestras polidispersas)', None, RD)]):
    a = fig.add_axes([0.07 + 0.5*k, 0.58, 0.4, 0.34])
    if y is not None: a.plot(d, y, color=c, lw=2.4); a.fill_between(d, y, color=c, alpha=0.15); a.annotate('Z-average ≈ 6 nm\nPDI bajo', (6, 1.0), (40, 0.8), arrowprops=dict(arrowstyle='->'), fontsize=9)
    else: a.plot(d, G(6, 0.08), color=BL, lw=2.4); a.plot(d, 0.45*G(300, 0.12), color=RD, lw=2.4); a.text(6, 1.05, 'monómero', ha='center', color=BL, fontsize=9.5); a.text(300, 0.52, 'agregados', ha='center', color=RD, fontsize=9.5)
    a.set_xscale('log'); a.set_xlabel('diámetro hidrodinámico (nm)', fontsize=9); a.set_ylabel('intensidad (%)', fontsize=9); a.set_yticks([]); a.set_ylim(0, 1.25); axes_clean(a); a.set_title(t, fontsize=10.5)
ims = union_crop([f('s_buena'), f('s_agreg')])
row(fig, ims, ['solo proteínas sueltas → un pico:\nbasta con el ajuste por cumulantes', 'proteínas (azul) + agregados (rojo) → dos picos:\nhace falta la distribución'], [BL, RD], [0.27, 0.77], 0.44, 0.4)
save(fig, f'{I}/c2_cumulantes.jpg')

# ---- escala del PDI con una muestra de cada tipo ----
fig = plt.figure(figsize=(12, 3.9)); a = fig.add_axes([0.02, 0.55, 0.96, 0.43]); a.set_xlim(0, 24); a.set_ylim(0, 5.2); a.axis('off')
segs = [(0, 5, '< 0,1', 'monodispersa', '#2e7d32'), (5, 11, '0,1 – 0,3', 'casi monodispersa', '#7cb342'), (11, 17, '0,3 – 0,5', 'polidispersa', '#f9a825'), (17, 23, '0,5 – 1', 'muy polidispersa', '#ef6c00')]
for x0, x1, v, t, c in segs:
    a.add_patch(plt.Rectangle((x0, 2.4), x1 - x0, 1.3, fc=c, ec='white', lw=2)); a.text((x0 + x1)/2, 3.05, v, ha='center', va='center', color='white', fontsize=11, fontweight='bold'); a.text((x0 + x1)/2, 1.9, t, ha='center', fontsize=10, color=c, fontweight='bold')
a.text(8, 4.4, 'ajuste por CUMULANTES fiable', ha='center', fontsize=9.5, color=BR); a.text(17, 4.4, 'mejor la DISTRIBUCIÓN de tamaños', ha='center', fontsize=9.5, color=BR)
a.plot([0.2, 15.8], [4.0, 4.0], color=BR, lw=1.5); a.plot([11.2, 22.8], [3.85, 3.85], color=BR, lw=1.5)
ims = union_crop([f(n) for n in ['s_pdi_mono', 's_pdi_casi', 's_pdi_poli', 's_pdi_muy']])
row(fig, ims, ['todas las moléculas iguales', 'casi todas iguales\n(algún dímero)', 'mezcla de monómeros,\ndímeros y oligómeros', 'de todo: monómeros\ny agregados grandes'], [s[4] for s in segs], [2.5/24*0.96 + 0.02 + 0.04, 8/24*0.96 + 0.02, 14/24*0.96 + 0.02, 20/24*0.96 + 0.02], 0.57, 0.2, fs=9)
save(fig, f'{I}/c2_pdi.jpg')

# ---- diapositiva de la amplitud ----
fig, ax, yb = fig_for_image(f'{I}/d24.jpg', 9, 2.6); ims = union_crop([f(n) for n in ['s_pocas', 's_bien_cy', 's_muchas', 's_fluor']])
row(fig, ims, ['muy pocas partículas\n(muestra muy diluida):\nla señal salta', 'concentración adecuada:\nmedida buena', 'demasiadas: la luz rebota\nde una a otra (dispersión\nmúltiple) → amplitud baja', 'proteína fluorescente: emite\nluz que no está correlacionada\n→ amplitud casi nula'],
    ['#e53935', '#1e9bd7', '#43a047', '#f57c00'], [0.13, 0.38, 0.63, 0.88], yb - 0.015, 0.22, fs=8, sources=[(300, 380), (300, 440), (300, 500), (250, 645)], ax=ax)
save(fig, f'{I}/c2_d24.jpg')

# ---- diapositiva SET/TAF-1β ----
fig, ax, yb = fig_for_image(f'{I}/d29.jpg', 8, 2.4); ims = union_crop([f('s_set_wt'), f('s_set_mut')])
row(fig, ims, ['WT: solo dímeros de SET sueltos →\nlas repeticiones se superponen', 'A205C: además, una burbuja (o un\nagregado) → una curva con hombro'], ['#5e35b1', RD], [0.25, 0.73], yb - 0.015, 0.4, fs=8.5, sources=[(270, 300), (755, 440)], ax=ax)
save(fig, f'{I}/c2_d29.jpg')

# ---- autocorrelación: pequeñas frente a grandes ----
fig = plt.figure(figsize=(9, 7.0)); a = fig.add_axes([0.1, 0.55, 0.85, 0.42]); tt = np.logspace(-1, 6, 500)
a.plot(tt, 0.8*np.exp(-2*tt/30), color=BL, lw=2.2); a.plot(tt, 0.8*np.exp(-2*tt/3000), color=RD, lw=2.2)
a.set_xscale('log'); a.set_ylim(-0.05, 1); axes_clean(a); a.set_xlabel('τ (µs, escala log)'); a.set_ylabel('g$_2$(τ) − 1')
a.annotate('amplitud (altura al principio)', (0.15, 0.8), (0.3, 0.95), fontsize=9, arrowprops=dict(arrowstyle='->', color=GR))
a.annotate('línea base plana en 0', (3e5, 0.0), (3e4, 0.25), fontsize=9, arrowprops=dict(arrowstyle='->', color=GR))
a.text(1.5, 0.3, 'cae antes', color=BL, fontsize=10, fontweight='bold'); a.text(4e3, 0.62, 'cae después', color=RD, fontsize=10, fontweight='bold')
put(fig, crop(f('s_pg')), 0.5, 0.45, h=0.33)
fig.text(0.5, 0.03, 'Azul: proteínas sueltas, pequeñas → se mueven deprisa → la señal cambia rápido → la curva cae antes.\nRojo: agregados, grandes → se mueven despacio → la curva cae después.', ha='center', fontsize=9.5, color=GR)
save(fig, f'{I}/c2_dls_corr.jpg')

# ---- número / volumen / intensidad ----
fig = plt.figure(figsize=(11, 7.6)); dd = np.logspace(0, 3, 600)
for k, (lab, w5, w50) in enumerate([('NÚMERO', 1, 1), ('VOLUMEN (∝ d³)', 1, 1000), ('INTENSIDAD (∝ d⁶)', 1, 1e6)]):
    a = fig.add_axes([0.06 + 0.32*k, 0.6, 0.27, 0.32]); tot = w5 + w50
    y5 = w5/tot*np.exp(-0.5*((np.log10(dd) - np.log10(5))/0.05)**2); y50 = w50/tot*np.exp(-0.5*((np.log10(dd) - np.log10(50))/0.05)**2)
    a.fill_between(dd, y5, color=BL, alpha=0.85); a.fill_between(dd, y50, color=RD, alpha=0.85); a.set_xscale('log'); a.set_ylim(0, 1.25); axes_clean(a)
    a.text(5, w5/tot + 0.05, f'{w5/tot*100:.4g} %'.replace('.', ','), ha='center', fontsize=9.5, color=BL); a.text(50, w50/tot + 0.05, f'{w50/tot*100:.4g} %'.replace('.', ','), ha='center', fontsize=9.5, color=RD)
    a.set_title(lab, fontsize=11, color=BR, fontweight='bold'); a.set_xlabel('diámetro (nm)', fontsize=9)
    if k == 0: a.set_ylabel('% relativo', fontsize=9)
big, small = union_crop([f('s_50nm'), f('s_hb_scale')])
put(fig, big, 0.62, 0.5, w=0.2); put(fig, small, 0.3, 0.48, w=0.24)
hb = crop(f('s_hb')); put(fig, hb, 0.16, 0.4, w=0.1)
fig.text(0.16, 0.22, 'una hemoglobina\n(5 nm), ampliada', ha='center', fontsize=9, color=BL, fontweight='bold')
fig.text(0.3, 0.115, 'la misma hemoglobina a la escala\nde la partícula grande: un punto', ha='center', fontsize=9, color=BL, fontweight='bold')
fig.text(0.62, 0.115, 'una partícula de 50 nm (10 veces más ancha):\ncabrían ~1000 hemoglobinas (cada bolita roja, una)', ha='center', fontsize=9, color=RD, fontweight='bold')
fig.text(0.88, 0.35, 'diámetro × 10\nvolumen × 1000\nluz × 1 000 000', ha='center', fontsize=11, color=RD, fontweight='bold')
fig.text(0.5, 0.03, 'Muestra con 10 partículas de cada tamaño: en NÚMERO son 50/50, pero en INTENSIDAD la luz es casi toda de las grandes.', ha='center', fontsize=9.5, color=GR)
save(fig, f'{I}/c2_dls_nvi.jpg')

# ---- SEC-MALS: monómero y dímero de enolasa ----
fig = plt.figure(figsize=(11, 6.6)); a = fig.add_axes([0.08, 0.5, 0.78, 0.42]); v = np.linspace(11, 17, 600); rr = np.random.default_rng(2)
a.plot(v, g(v, 13.2, 0.25, 0.55) + g(v, 14.4, 0.3, 1.0), color=GR, lw=1.6); a2 = a.twinx()
m1 = (v > 12.8) & (v < 13.6); m2 = (v > 13.9) & (v < 14.9)
a2.plot(v[m1], 93 + rr.normal(0, 1.2, m1.sum()), '.', color='#d62728', ms=3); a2.plot(v[m2], 47 + rr.normal(0, 0.8, m2.sum()), '.', color='#1f3fd1', ms=3)
a2.set_ylim(0, 130); a2.set_ylabel('masa molar (kDa): se lee AQUÍ (puntos)', color='#b5651d', fontweight='bold')
a2.tick_params(axis='y', colors='#b5651d'); a2.spines['right'].set_color('#b5651d'); a2.spines['right'].set_linewidth(2)
for yv, c, x0 in [(93, '#d62728', 13.6), (47, '#1f3fd1', 14.9)]: a2.plot([x0, 17.3], [yv, yv], ':', color=c, lw=1.2)
a.text(14.95, 1.57, 'curva gris: CUÁNTA proteína sale (eje izquierdo)\npuntos: CUÁNTO PESA lo que sale (eje derecho, kDa)', fontsize=8.8, color=GR, va='top'); a.set_xlabel('volumen de elución (mL)'); a.set_ylabel('cantidad de proteína (RI/UV)'); a.set_yticks([]); a.set_ylim(0, 1.6)
a2.text(13.2, 101, 'dímero: 93 kDa\n(línea PLANA = todas\nlas moléculas iguales)', ha='center', fontsize=9, color='#d62728'); a2.text(15.0, 51, 'monómero: 47 kDa', ha='left', fontsize=9, color='#1f3fd1')
for s_ in ('top',): a.spines[s_].set_visible(False); a2.spines[s_].set_visible(False)
a.set_title('SEC-MALS de la enolasa: la SEC separa, el MALS da la masa ABSOLUTA de cada pico', fontsize=10.5, color=BR, fontweight='bold')
ims = union_crop([f('s_eno_dim'), f('s_eno_mono')])
row(fig, ims, ['dímero: dos cadenas\n(rojo y rosa)', 'monómero: una cadena'], ['#d62728', '#1f3fd1'], [0.33, 0.6], 0.38, 0.2, sources=[(13.2, 0.0), (14.4, 0.0)], ax=a)
save(fig, f'{I}/c2_secmals.jpg')

# ---- diapositiva de la enolasa con Mg²⁺ o EDTA ----
fig, ax, yb = fig_for_image(f'{I}/d37.jpg', 9, 2.4); ims = union_crop([f('s_eno_mg'), f('s_eno_edta')])
row(fig, ims, ['con Mg²⁺ (verde): la enolasa\nes un dímero → 91,8 kDa', 'con EDTA (quita el Mg²⁺): parte se\nseparan en monómeros → media 82,6 kDa'], ['#222222', '#555555'], [0.55, 0.83], yb - 0.015, 0.25, fs=8.5,
    sources=[(610, 444), (880, 444)], ax=ax)
save(fig, f'{I}/c2_d37.jpg')

# ---- AUC: monómero-dímero lento o rápido ----
s = np.linspace(3.5, 8.5, 600); fig = plt.figure(figsize=(10, 6.8)); a = fig.add_axes([0.08, 0.5, 0.86, 0.43])
a.plot(s, g(s, 4.85, 0.18, 0.95) + g(s, 7.7, 0.2, 0.72), color='#222222', lw=2); a.plot(s, g(s, 6.6, 0.7, 0.52), color='#d62728', lw=2)
a.text(4.85, 1.0, 'monómero', ha='center', fontsize=9.5, color='#222222'); a.text(7.7, 0.77, 'dímero', ha='center', fontsize=9.5, color='#222222')
a.text(6.6, 0.58, 'un solo pico ancho en medio', ha='center', fontsize=9.5, color='#d62728')
a.set_xlabel('coeficiente de sedimentación (S)'); a.set_ylabel('c(s)'); axes_clean(a); a.set_ylim(0, 1.2)
a.set_title('Distribución c(s) de un sistema monómero–dímero', fontsize=11, color=BR, fontweight='bold')
ims = union_crop([f('s_auc_irr'), f('s_auc_rev')])
row(fig, ims, ['negro: el monómero y el dímero NO se\ninterconvierten durante la medida → 2 picos finos', 'rojo: se unen y separan muy rápido (⇌) →\nsedimentan «juntos»: un pico ancho en medio'], ['#222222', '#d62728'], [0.28, 0.74], 0.38, 0.4, fs=9,
    sources=[(4.85, 0.0), (6.6, 0.52)], ax=a)
fig.text(0.74, 0.27, '⇌', ha='center', va='center', fontsize=30, color='#d62728')
save(fig, f'{I}/c2_auc.jpg')

# ---- el parpadeo de la luz: qué partículas dan cada señal ----
fig, ax, yb = fig_for_image(f'{I}/f_dls.jpg', 10, 2.3)
W, H = Image.open(f'{I}/f_dls.jpg').size
ims = union_crop([f('s_buena'), f('s_grandes')])
row(fig, ims, ['proteínas sueltas (pequeñas): se mueven\ndeprisa → señal azul, que cambia rápido', 'agregados (grandes): se mueven despacio\n→ señal roja, que cambia lento'], [BL, RD], [0.45, 0.78], yb - 0.015, 0.27, fs=8.8,
    sources=[(0.505*W, 0.17*H), (0.75*W, 0.93*H)], ax=ax)
save(fig, f'{I}/c2_dls_parpadeo.jpg')
