"""RMN nuevo (inventado) al estilo de los exámenes del profesor, nivel difícil.
Compuesto: 4-(3-bromopropoxi)benzoato de etilo, C12H15BrO3, 400 MHz en CDCl3.
python rmn_nuevo.py -> organica/apuntes/espectroscopia/RMN_nuevo_dificil.pdf"""
import os, subprocess, tempfile
from math import comb
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from rmn_chuleta import mol_svg, CSS, INK, MUTE, ACC

H_ = os.path.dirname(os.path.abspath(__file__))
ESP = os.path.join(os.path.dirname(H_), 'organica', 'apuntes', 'espectroscopia')
IMG = os.path.join(ESP, 'img_ej')
OUT = os.path.join(ESP, 'RMN_nuevo_dificil.pdf')
MHZ = 400.0
RED, GREEN, BLUE = '#b0262c', '#3c9a3c', '#2f4fb0'

# (δ, nH, n vecinos, J Hz, integral "leída", inclinación hacia el compañero)
SIG = [
    (7.990, 2, 1, 8.8, 2.03, -1),   # H orto al C=O (doblete AA'BB')
    (6.905, 2, 1, 8.8, 1.98, +1),   # H orto al O
    (4.343, 2, 3, 7.1, 2.05, 0),    # COO-CH2-CH3
    (4.140, 2, 2, 5.9, 2.00, 0),    # Ar-O-CH2-
    (3.598, 2, 2, 6.4, 1.97, 0),    # -CH2-Br
    (2.325, 2, 4, 6.1, 2.06, 0),    # -CH2-CH2-CH2-
    (1.381, 3, 2, 7.1, 3.04, 0),    # -CH3
]
SOLV = [(7.26, 0.25), (0.0, 0.35)]   # CHCl3 residual y TMS


def lines():
    """Lista de (ppm, intensidad) de primer orden."""
    out = []
    for d, nh, n, J, _, lean in SIG:
        w = [comb(n, k) for k in range(n + 1)]
        tot = sum(w)
        for k in range(n + 1):
            pos = d + (k - n / 2) * J / MHZ
            f = 1.0
            if lean and n == 1:   # efecto tejado: el pico interior más alto
                inner = (k == 0) if lean < 0 else (k == 1)
                f = 1.12 if inner else 0.88
            out.append((pos, nh * w[k] / tot * f))
    return out


def trace(x, lw_hz=0.9):
    g = lw_hz / MHZ / 2
    y = np.zeros_like(x)
    for p, a in lines() + SOLV:
        y += a * g ** 2 / ((x - p) ** 2 + g ** 2)
    return y


def full():
    x = np.linspace(-0.3, 9.0, 120000)
    y = trace(x)
    fig, ax = plt.subplots(figsize=(10, 4.3), dpi=200)
    ax.plot(x, y, color=RED, lw=0.7)
    top = y.max()
    for d, nh, n, J, integ, _ in SIG:
        half = (n / 2) * J / MHZ + 0.025
        m = (x > d - half) & (x < d + half)
        c = np.cumsum(y[m][::-1]); c = c / c[-1]
        xs = x[m][::-1]
        ax.plot(xs, top * (1.08 + 0.12 * c), color=GREEN, lw=0.8)
        ax.plot([d - half, d + half], [-0.05 * top] * 2, color=GREEN, lw=0.8)
        ax.text(d, -0.085 * top, f'{integ:.2f}', color=BLUE, rotation=90, ha='center', va='top', fontsize=6.5)
    ax.set_xlim(9.0, -0.3); ax.set_ylim(-0.22 * top, 1.3 * top)
    ax.set_xticks(np.arange(0, 9.01, 0.5)); ax.tick_params(labelsize=7)
    ax.set_yticks([]); ax.set_xlabel('f1 (ppm)', fontsize=7)
    for s in ['top', 'left', 'right']: ax.spines[s].set_visible(False)
    fig.tight_layout(); fig.savefig(os.path.join(IMG, 'nuevo_full.png')); plt.close(fig)


def zoom():
    rng = [(8.03, 7.95), (6.945, 6.865), (4.40, 4.08), (3.64, 3.56), (2.38, 2.27), (1.42, 1.34)]
    fig, axs = plt.subplots(2, 3, figsize=(10, 5.2), dpi=200)
    L = lines()
    for ax, (a, b) in zip(axs.flat, rng):
        x = np.linspace(b, a, 20000); y = trace(x)
        ax.plot(x, y, color=RED, lw=0.8)
        ax.set_xlim(a, b); ax.set_ylim(0, y.max() * 1.32)
        for p, _ in L:
            if b < p < a:
                yp = trace(np.array([p]))[0]
                ax.text(p, yp + y.max() * 0.03, f'{p:.4f}', rotation=90, fontsize=5.6, ha='center', va='bottom', color=INK)
        ax.set_xticks(np.round(np.arange(np.ceil(b * 100) / 100, a + 1e-9, 0.01 if a - b < 0.12 else 0.02), 3))
        ax.tick_params(labelsize=5.5, rotation=0); ax.set_yticks([])
        ax.grid(axis='x', color='#e3e3e3', lw=0.5); ax.set_xlabel('f1 (ppm)', fontsize=6)
        for s in ['top', 'left', 'right']: ax.spines[s].set_visible(False)
        for lab in ax.get_xticklabels(): lab.set_rotation(90)
    fig.tight_layout(); fig.savefig(os.path.join(IMG, 'nuevo_zoom.png')); plt.close(fig)


img = lambda f, w=100: f'<img src="file://{os.path.join(IMG, f)}" style="width:{w}%">'

ROWS = [
    ('1,38', '3H', 't (J = 7,1)', 'CH₃ del etilo del éster', 'Tiene 2 vecinos (el CH₂). Sale alto porque está lejos del O.'),
    ('2,33', '2H', 'quint (J ≈ 6)', '–O–CH₂–<b>CH₂</b>–CH₂–Br', '4 vecinos (2 + 2) → n + 1 = 5. Es el CH₂ del medio: no toca ni O ni Br → el menos desapantallado de la cadena.'),
    ('3,60', '2H', 't (J = 6,4)', '–CH₂–<b>Br</b>', '2 vecinos. δ típico de CH₂–Br (3,4–3,6).'),
    ('4,14', '2H', 't (J = 5,9)', 'Ar–O–<b>CH₂</b>–', 'Triplete → su vecino es un CH₂, no un CH₃. Unido al O del éter aromático.'),
    ('4,34', '2H', 'c (J = 7,1)', '–COO–<b>CH₂</b>–CH₃', 'Cuadruplete → su vecino es el CH₃. Misma J que el triplete de 1,38: son pareja. Más desapantallado que el de 4,14 porque el O está unido al C=O.'),
    ('6,91', '2H', 'd (J = 8,8)', 'H orto al –OR', 'El O da electrones por resonancia (+M) → apantalla las posiciones orto/para → δ bajo.'),
    ('7,26', '—', 's pequeño', 'CHCl₃ del disolvente', 'No integra. Es el CDCl₃ sin deuterar: no es de tu molécula.'),
    ('7,99', '2H', 'd (J = 8,8)', 'H orto al –COOEt', 'El C=O retira electrones (−M) → desapantalla orto/para → δ alto.'),
]


def page():
    filas = ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td></tr>' for a, b, c, d, e in ROWS)
    return f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>{CSS}
.enun {{ border: 1.2px solid {INK}; padding: 3mm 4.5mm; margin: 0 0 3mm; }}
.enun p {{ margin: 0 0 1.5mm; }} .q li {{ margin: 0.8mm 0; }}
.mol {{ text-align: center; }} .warn {{ color: #8a5a00; }}
.cand {{ display: flex; gap: 3mm; }} .cand > div {{ flex: 1; border: 1px solid #ddd; border-radius: 5px; padding: 2mm; text-align: center; font-size: 8.6pt; }}
.ok {{ border-color: {ACC} !important; background: #f2f7f7; }}
</style></head><body>
<h1>¹H-RMN nuevo · nivel examen difícil</h1>
<div class="sub">Química Orgánica · inventado al estilo de las «Cuartas» del profesor (2.º parcial 2022 y 2023) · el espectro es simulado · solución a partir de la página 3</div>

<div class="enun">
<p><b>Cuarta (3 puntos).</b> Determine la estructura de una molécula de fórmula <b>C₁₂H₁₅BrO₃</b> cuyo espectro de ¹H-RMN,
registrado a <b>400 MHz en CDCl₃</b>, se muestra en la figura. La <b>hidrólisis ácida</b> del citado compuesto produce
<b>etanol</b> y un compuesto de fórmula <b>C₁₀H₁₁BrO₃</b>.</p>
<ol class="q" type="a">
<li>Determine razonadamente la estructura y asigne todas las señales (tabla: δ, n.º de H, multiplicidad, asignación).</li>
<li>Calcule las constantes de acoplamiento (en Hz) de las señales a 7,99 y a 4,34 ppm usando las ampliaciones. ¿Qué indica el valor de la de 7,99?</li>
<li>Hay otro isómero con exactamente las mismas multiplicidades e integrales. Dibújelo y explique cómo lo descarta.</li>
<li>Indique dos bandas significativas de su espectro de IR y dos roturas características en la espectrometría de masas.</li>
<li>¿Qué cambiaría en el ¹H-RMN del producto de hidrólisis C₁₀H₁₁BrO₃? ¿Qué ocurriría al añadir D₂O a ese producto?</li>
</ol></div>
{img('nuevo_full.png', 100)}
<p style="color:{MUTE};font-size:8.4pt;margin:0">Debajo de cada señal, la integral. Arriba, la curva de integración (verde).</p>
<div class="pb"></div>
<h2>Ampliaciones (con los picos marcados en ppm, como en el examen)</h2>
{img('nuevo_zoom.png', 100)}
<div class="box"><b>Pista si te atascas</b> (tápala si no la quieres): son 7 señales de la molécula + 1 que no es de la molécula.
Busca tres fragmentos: un etilo, una cadena de 3 CH₂ seguidos y un anillo para-disustituido. Luego decide quién lleva cada O y el Br.</div>

<div class="pb"></div>
<h1 style="font-size:17pt">Solución</h1>
<h2>a) Estructura</h2>
<p><b>1. Insaturaciones:</b> (2·12 + 2 − 15 − 1)/2 = <b>5</b> → benceno (4) + un C=O (1). Integral total ≈ 15 → 1 unidad ≈ 1 H.</p>
<p><b>2. Fragmentos:</b></p>
<ul class="plain">
<li><b>t 3H (1,38) + c 2H (4,34), misma J = 7,1 Hz</b> → <b>etilo</b>. El CH₂ a 4,34 está sobre un O → –O–CH₂CH₃.</li>
<li><b>t 2H (4,14) + quint 2H (2,33) + t 2H (3,60)</b> → <b>–CH₂–CH₂–CH₂–</b>. Los extremos son triplete (2 vecinos) y el del medio quintuplete (4 vecinos).
Un extremo lleva un <b>O</b> (4,14) y el otro el <b>Br</b> (3,60).</li>
<li><b>Dos dobletes de 2H (7,99 y 6,91)</b> → benceno <b>para-disustituido</b>. Uno muy bajo (lleva un grupo +M, el O) y otro muy alto (lleva un grupo −M, el C=O).</li>
</ul>
<p><b>3. Cuadra:</b> C₆H₄ + C=O + 3 O + etilo + propilo + Br → C₁₂H₁₅BrO₃ ✔. Solo hay un C=O y tres O → un <b>éster</b> (2 O) + un <b>éter</b> (1 O).</p>
<p><b>4. ¿Dónde va el etilo y dónde el Br?</b> Aquí está la dificultad (apartado c). <b>La hidrólisis</b> lo decide: sale <b>etanol</b> y el ácido conserva el <b>Br</b>
(C₁₀H₁₁BrO₃). Así que el etilo es el <b>alcohol del éster</b> y la cadena con Br está unida al anillo por el éter.</p>
<div class="cand">
<div class="ok">{mol_svg('CCOC(=O)c1ccc(OCCCBr)cc1', 230, 120)}<br><b>✔ 4-(3-bromopropoxi)benzoato de etilo</b></div>
</div>
<h2>Tabla de asignación</h2>
<table><thead><tr><th>δ (ppm)</th><th>H</th><th>Mult.</th><th>Asignación</th><th>Por qué</th></tr></thead><tbody>{filas}</tbody></table>

<h2>b) Constantes de acoplamiento</h2>
<p><b>J (Hz) = Δδ (ppm) × frecuencia del aparato (MHz).</b> Es lo de «pasar a Hz» del examen de 2023.</p>
<ul class="plain">
<li><b>7,99:</b> 8,0010 − 7,9790 = 0,0220 ppm × 400 = <b>8,8 Hz</b> → acoplamiento <b>orto</b> (6–9 Hz). Confirma que cada H aromático tiene un solo vecino
en orto → patrón para. (meta sería 1–3 Hz).</li>
<li><b>4,34:</b> distancia entre picos consecutivos 0,0178 ppm × 400 = <b>7,1 Hz</b>, la misma que el triplete de 1,38 → son el mismo etilo.
Fíjate en que el triplete de 4,14 tiene otra J (5,9 Hz): <b>no</b> es pareja del CH₃.</li>
</ul>

<h2>c) El isómero trampa</h2>
<div class="cand">
<div>{mol_svg('CCOc1ccc(C(=O)OCCCBr)cc1', 230, 120)}<br><b>✘ 4-etoxibenzoato de 3-bromopropilo</b></div>
</div>
<p>Tiene exactamente las mismas señales: etilo (t + c), cadena (t + quint + t), dos dobletes para. Se descarta por dos razones:</p>
<ol>
<li><b>La hidrólisis</b> (la decisiva): daría ácido 4-etoxibenzoico <b>C₉H₁₀O₃</b> (sin Br) y 3-bromopropan-1-ol, no etanol y C₁₀H₁₁BrO₃.</li>
<li><b>Los δ:</b> un O–CH₂ de <b>éster</b> (COO–CH₂) sale más alto (≈ 4,3–4,4) que un O–CH₂ de <b>éter aromático</b> (Ar–O–CH₂, ≈ 4,0–4,1).
En el espectro, el <b>cuadruplete</b> es el de 4,34 → el etilo está en el éster. En el isómero trampa sería al revés: el cuadruplete a ≈ 4,05 y el triplete a ≈ 4,4.</li>
</ol>
<p class="warn">⚠️ Otros descartes rápidos: si el Br estuviera sobre el anillo, habría 3 H aromáticos y no 4. Si el éster fuera al revés (Ar–O–CO–), el anillo no tendría un grupo −M y no saldría un doblete a 8.</p>

<h2>d) IR y masas</h2>
<ul class="plain">
<li><b>IR:</b> ≈ <b>1715 cm⁻¹</b> (C=O de éster conjugado con el anillo, algo más bajo que 1735). ≈ <b>1250 y 1100–1170 cm⁻¹</b> (C–O de éster y éter). También 1605/1510 (C=C aromático)
y ≈ 840 (para-disustituido). <b>No</b> hay banda ancha a 3400 (no hay OH).</li>
<li><b>Masas:</b> M⁺ = <b>286 y 288</b> con intensidad <b>1 : 1</b> (los dos isótopos del Br, ⁷⁹Br y ⁸¹Br). Roturas: pérdida de ·OCH₂CH₃ (45) → <b>ion acilio</b> ArC≡O⁺ a m/z <b>241/243</b>
(sigue con Br → otra vez pareja 1:1). Pérdida de ·Br (79/81) → m/z <b>207</b> (ya sin pareja).</li>
</ul>
<p class="warn">⚠️ Los números de m/z son cálculo mío. El profesor pide «dos roturas características»: la α al C=O (acilio) y la del Br son las más típicas.</p>

<h2>e) El producto de hidrólisis</h2>
<p>Es una <b>hidrólisis de éster en medio ácido = SNAc</b> (Tema 6.4): el H₂O ataca al C=O protonado y sale EtOH.
Producto: <b>ácido 4-(3-bromopropoxi)benzoico</b>.</p>
<ul class="plain">
<li><b>Desaparecen</b> el triplete de 1,38 (3H) y el cuadruplete de 4,34 (2H): se ha ido el etilo.</li>
<li><b>Aparece</b> un singulete ancho de 1H a ≈ <b>11–12 ppm</b> (COOH).</li>
<li>El resto (cadena y anillo) casi no cambia.</li>
<li><b>Con D₂O:</b> el H del COOH se intercambia por D (es ácido, está unido a O) → <b>desaparece la señal de 11–12</b>. El D no sale en ¹H-RMN.</li>
</ul>

<div class="box"><b>Lo que entrena este ejercicio:</b> distinguir dos O–CH₂ por su <b>multiplicidad</b> (¿quién es pareja de quién? → misma J) ·
usar el dato de la <b>hidrólisis</b> para colocar los grupos (igual que en 2023) · resonancia +M/−M para asignar los dobletes aromáticos (Tema 6.1) ·
J en Hz · Br en masas (1:1).</div>
</body></html>'''


if __name__ == '__main__':
    os.makedirs(IMG, exist_ok=True)
    full(); zoom()
    tmp = os.path.join(tempfile.gettempdir(), 'rmn_nuevo.html')
    open(tmp, 'w', encoding='utf-8').write(page())
    subprocess.run(['/opt/pw-browsers/chromium', '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
                    '--allow-file-access-from-files', '--print-to-pdf=' + OUT, 'file://' + tmp],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    print('ok', OUT)
