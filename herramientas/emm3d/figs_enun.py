"""Figuras de los enunciados reescritos (preguntas de examen de las que no hay figura): datos inventados
con la forma que tendría el resultado real. Uso: python figs_enun.py IMGDIR (escribe en IMGDIR/emm0X/)."""
import os, sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
IMG = sys.argv[1] if len(sys.argv) > 1 else 'out_enun'
plt.rcParams['font.family'] = 'DejaVu Sans'
rng = np.random.default_rng(7)
BLU, RED, BLK, ORA, PUR = '#2c4fa3', '#c0392b', '#111111', '#e39b3a', '#7a3fc0'


def clean(ax):
    for s in ['top', 'right']: ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=9)


def save(fig, sub, n):
    os.makedirs(f'{IMG}/{sub}', exist_ok=True)
    p = f'{IMG}/{sub}/{n}.png'
    fig.savefig(p, dpi=170, bbox_inches='tight', facecolor='white'); plt.close(fig)
    Image.open(p).convert('RGB').save(p[:-4] + '.jpg', quality=92); os.remove(p)


def sig(T, Tm, w):
    return 1 / (1 + np.exp(-(T - Tm) / w))


def tm_distintas():
    T = np.arange(20, 91, 2.5)
    fu_f, fu_c = sig(T, 48, 3.2), sig(T, 66, 3.0)
    F = (100 - 0.25 * (T - 20)) * (1 - fu_f) + (42 - 0.12 * (T - 20)) * fu_f + rng.normal(0, 1.2, T.size)
    th = -17.5 * (1 - fu_c) + (-3.2) * fu_c + 0.01 * (T - 20) + rng.normal(0, 0.25, T.size)
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 3.4))
    a.plot(T, F, 'o', color=BLU, ms=5); a.set_xlabel('temperatura (°C)'); a.set_ylabel('intensidad de fluorescencia\na 340 nm (u. a.)')
    a.set_title('A · Fluorescencia (excitación a 295 nm)', fontsize=10, loc='left')
    b.plot(T, th, 's', color=RED, ms=5); b.set_xlabel('temperatura (°C)'); b.set_ylabel('[θ]$_{222}$ (×10³ deg cm² dmol⁻¹)')
    b.set_title('B · Dicroísmo circular a 222 nm', fontsize=10, loc='left')
    for ax in (a, b): clean(ax); ax.set_xlim(17, 93)
    fig.tight_layout(w_pad=3); save(fig, 'emm03', 'ex_tm_distintas')


def col_cd():
    T = np.linspace(20, 70, 26)
    def cur(Tm, w):
        hi = 7.6 - 0.025 * (T - 20); lo = 3.6 - 0.022 * (T - 20); f = sig(T, Tm, w)
        return hi * (1 - f) + lo * f + rng.normal(0, 0.06, T.size)
    fig, ax = plt.subplots(figsize=(5.2, 3.6))
    ax.plot(T, cur(34, 2.2), 'o-', color=BLK, ms=4, lw=1.2, label='CMP-1: (PPG)₁₀')
    ax.plot(T, cur(55, 2.4), 's-', color=RED, ms=4, lw=1.2, label='CMP-2: (GPO)₁₀')
    ax.set_xlabel('temperatura (°C)'); ax.set_ylabel('[θ]$_{225}$ (×10³ deg cm² dmol⁻¹)')
    ax.set_ylim(0, 8.6); ax.legend(frameon=False, fontsize=9, loc='lower left'); clean(ax)
    fig.tight_layout(); save(fig, 'emm03', 'ex_col_cd_enun')


def q7_cd():
    lam = np.linspace(195, 260, 140)
    def esp(k):
        base = -9.5 * np.exp(-0.5 * ((lam - 217) / 9) ** 2) + 14 * np.exp(-0.5 * ((lam - 196) / 5) ** 2) + 1.2 * np.exp(-0.5 * ((lam - 232) / 6) ** 2)
        return k * base
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 3.5), gridspec_kw={'width_ratios': [1.35, 1]})
    cols = ['#111111', '#2c4fa3', '#18a0b8', '#e39b3a', '#c0392b']
    eqs = [0, 1, 2, 5, 20]; ks = [1, 0.995, 1.0, 0.99, 0.80]
    for e, k, c in zip(eqs, ks, cols):
        a.plot(lam, esp(k) + rng.normal(0, 0.08, lam.size), color=c, lw=1.4, label=f'{e} eq Q7')
    a.axhline(0, color='#999', lw=0.6); a.set_xlabel('λ (nm)'); a.set_ylabel('[θ] (×10³ deg cm² dmol⁻¹)')
    a.set_title('A · CD en el UV lejano de RSL-Me₂', fontsize=10, loc='left'); a.legend(frameon=False, fontsize=8.5, loc='upper right')
    x = np.array([0, 1, 2, 5, 10, 20]); y = np.array([0.010, 0.011, 0.012, 0.015, 0.060, 0.21]) + rng.normal(0, 0.003, 6)
    b.plot(x, y, 'o-', color=PUR, ms=5, lw=1.2); b.set_xlabel('equivalentes de Q7 por monómero'); b.set_ylabel('absorbancia a 350 nm')
    b.set_title('B · Turbidez de las mismas muestras', fontsize=10, loc='left')
    for ax in (a, b): clean(ax)
    fig.tight_layout(w_pad=3); save(fig, 'emm03', 'ex_q7_cd')


if __name__ == '__main__':
    tm_distintas(); col_cd(); q7_cd()


def tem_groel():
    from scipy.ndimage import gaussian_filter, rotate
    N = 900; img = np.full((N, N), 0.25)
    yy, xx = np.mgrid[-40:41, -40:41]
    r = np.hypot(xx, yy); th = np.arctan2(yy, xx)
    top = ((r < 30) & (r > 9)).astype(float) * (0.75 + 0.25 * np.cos(7 * th)) ** 2
    side = np.zeros((81, 81))
    for k, y0 in enumerate([-26, -10, 6, 22]):
        side[40 + y0:40 + y0 + 11, 12:69] = 1.0 if k in (1, 2) else 0.8
    rs = np.random.default_rng(3); placed = []
    while len(placed) < 34:
        x, y = rs.integers(60, N - 60, 2)
        if all(np.hypot(x - a, y - b) > 85 for a, b in placed):
            placed.append((x, y))
            p = top if rs.random() < 0.45 else rotate(side, rs.uniform(0, 180), reshape=False, order=1)
            img[y - 40:y + 41, x - 40:x + 41] += 0.55 * p
    img = gaussian_filter(img, 2.2) + rs.normal(0, 0.07, img.shape); img = gaussian_filter(img, 0.8)
    fig, ax = plt.subplots(figsize=(4.6, 4.6)); ax.imshow(img, cmap='gray', vmin=0.05, vmax=0.95)
    ax.plot([N - 270, N - 70], [N - 50, N - 50], color='white', lw=4); ax.text(N - 170, N - 70, '50 nm', color='white', ha='center', fontsize=10)
    ax.set_axis_off(); fig.tight_layout(pad=0); save(fig, 'emm05', 'ex5_tem')


if __name__ == '__main__' and 'tem' in sys.argv:
    tem_groel()


def colageno():
    """Pregunta de los péptidos de colágeno: (a) CD frente a T y (c) factores B del PDB; y B por residuo (Tema 6)."""
    fig, (a, b) = plt.subplots(1, 2, figsize=(11.5, 4.0), gridspec_kw={'width_ratios': [1, 1.4]})
    T = np.arange(20, 71, 2.0)
    for tm, col, mk, nm in [(34, '#1f78b4', 'o', '(PPG)₁₀'), (55, '#c0392b', 's', '(GPO)₁₀')]:
        hi = 7.6 - 0.025 * (T - 20); lo = 3.6 - 0.022 * (T - 20); f = sig(T, tm, 2.3)
        a.plot(T, hi * (1 - f) + lo * f + rng.normal(0, 0.06, T.size), mk + '-', color=col, ms=4, lw=1.2, label=nm)
    a.set_xlabel('temperatura (°C)'); a.set_ylabel('[θ]$_{225}$ (×10³ deg cm² dmol⁻¹)'); a.set_ylim(0, 8.6)
    a.set_title('(a)', fontsize=11, loc='left'); a.legend(frameon=False, fontsize=10, loc='lower left')
    rs = np.random.default_rng(5); n1, n2 = 12, 14
    b.bar(range(n1), rs.uniform(27, 46, n1), color='#1f78b4'); b.bar(range(n1 + 1, n1 + 1 + n2), rs.uniform(14, 30, n2), color='#c0392b')
    b.set_xticks([n1 / 2 - 0.5, n1 + 1 + n2 / 2 - 0.5]); b.set_xticklabels(['estructuras con repeticiones PPG', 'estructuras con repeticiones GPO'])
    b.set_ylabel('factor B medio (Å²)'); b.set_title('(c)', fontsize=11, loc='left')
    for ax in (a, b): clean(ax)
    fig.tight_layout(w_pad=3); save(fig, 'emm01', 'ex_colageno')
    # factor B por residuo de dos estructuras (Tema 6)
    fig, ax = plt.subplots(figsize=(7.2, 3.3)); x = np.arange(1, 31)
    end = np.exp(-((x - 1) / 3.2) ** 2) + np.exp(-((x - 30) / 3.2) ** 2)
    for base, amp, col, mk, nm in [(24, 38, '#1f78b4', 'o', '(PPG)₁₀, 1,3 Å'), (15, 22, '#c0392b', 's', '(GPO)₁₀, 1,3 Å')]:
        y = base + amp * end + np.where(x % 3 == 0, -2.5, 1.5) + rs.normal(0, 1.2, x.size)
        ax.plot(x, y, mk + '-', color=col, ms=4, lw=1.2, label=nm)
    ax.set_xlabel('número de residuo'); ax.set_ylabel('factor B del Cα (Å²)'); ax.set_xticks([1, 5, 10, 15, 20, 25, 30])
    ax.legend(frameon=False, fontsize=9.5, loc='upper center'); clean(ax)
    fig.tight_layout(); save(fig, 'emm01', 'ex_col_b')


if __name__ == '__main__' and 'col' in sys.argv:
    colageno()


def fibra_adn():
    """Patrón de fibra de ADN-B sin rótulos (enunciado del Tema 6); reutiliza el cálculo de figs_T06.py."""
    import re as _re
    from scipy.ndimage import rotate as imrot
    from scipy.special import jv
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs_T06.py')).read()
    code = _re.search(r'def fiber_dna\(.*?return I\*\*0\.3, Rmax\n', src, _re.S).group(0)
    ns = {'np': np, 'imrot': imrot, 'jv': jv}; exec(code, ns)
    Fd, Rm = ns['fiber_dna']()
    fig, ax = plt.subplots(figsize=(4.2, 4.2))
    ax.imshow(Fd, cmap='Greys', origin='lower', extent=[-Rm, Rm, -Rm, Rm], vmin=0, vmax=np.percentile(Fd, 99.5))
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_visible(True)
    ax.text(0.97, 0.03, 'eje de la fibra ↑', transform=ax.transAxes, ha='right', fontsize=9, color='#333')
    fig.tight_layout(); save(fig, 'emm06', 'ex6_fibra_adn')


if __name__ == '__main__' and 'fibra' in sys.argv:
    fibra_adn()


def ptr1():
    """Docking + dinámica de la PTR1 de Leishmania con productos naturales (datos simulados con la forma del examen)."""
    rs = np.random.default_rng(12)
    L = [('anonaína', '#111111'), ('biopterina', '#d62728'), ('chimanina D', '#1f4fd1'), ('corinanteína', '#2ca02c'),
         ('grifolina', '#e3b505'), ('licochalcona A', '#8c564b'), ('piperogalina', '#e377c2'), ('xilopina', '#6a1b9a'),
         ('TAQ (referencia)', '#7f7f7f')]
    apo = ('proteína apo', '#17becf')
    t = np.linspace(0, 200, 800)

    def walk(n, s, k=0.05):
        x = np.zeros(n)
        for i in range(1, n): x[i] = x[i - 1] * (1 - k) + rs.normal(0, s)
        return x
    lig = {'anonaína': 0.9, 'corinanteína': 1.2, 'grifolina': 1.35, 'licochalcona A': 0.75, 'piperogalina': 1.05, 'xilopina': 0.38, 'TAQ (referencia)': 0.6}
    fig, ax = plt.subplots(2, 2, figsize=(11.5, 7.6)); a, b, c, d = ax.ravel()
    for nm, col in L:
        if nm == 'biopterina':
            y = np.clip(0.8 + np.where((t > 12) & (t < 80) | (t > 110) & (t < 190), 3.2, 0.6) + walk(t.size, 0.35, 0.15) * 1.6, 0.3, 6.4)
        elif nm == 'chimanina D':
            y = np.where(t < 25, 0.8 + 3 * (t / 25), 2.25) + walk(t.size, 0.05, 0.2)
        else:
            y = lig[nm] * (1 - np.exp(-t / 8)) + 0.1 + walk(t.size, 0.025 + 0.02 * lig[nm], 0.2)
        a.plot(t, np.abs(y), color=col, lw=0.8, label=nm)
    a.set_title('A · RMSD de los ligandos (tras superponer la cadena principal)', fontsize=10, loc='left'); a.set_ylabel('RMSD (nm)'); a.set_xlabel('tiempo (ns)'); a.set_ylim(0, 6.8)
    for nm, col in L + [apo]:
        base = 0.47 + 0.06 * (t / 200) + rs.uniform(-0.03, 0.03)
        b.plot(t, base + walk(t.size, 0.006, 0.08) + rs.normal(0, 0.012, t.size), color=col, lw=0.6, label=nm)
    b.set_title('B · RMSD de la cadena principal de la proteína', fontsize=10, loc='left'); b.set_ylabel('RMSD (nm)'); b.set_xlabel('tiempo (ns)'); b.set_ylim(0.3, 0.72)
    r = np.arange(1, 289)
    prof = 0.12 + 0.25 * np.exp(-((r - 130) / 7) ** 2) + 0.5 * np.exp(-((r - 240) / 6) ** 2) + 0.15 * np.exp(-((r - 70) / 4) ** 2) + 0.9 * np.exp(-((r - 288) / 3) ** 2) + 0.3 * np.exp(-((r - 1) / 3) ** 2)
    for nm, col in L + [apo]:
        c.plot(r, prof * rs.uniform(0.85, 1.15) + np.abs(rs.normal(0, 0.03, r.size)), color=col, lw=0.6)
    c.set_title('C · RMSF por residuo', fontsize=10, loc='left'); c.set_ylabel('RMSF (nm)'); c.set_xlabel('residuo'); c.set_ylim(0, 1.3)
    for nm, col in L + [apo]:
        d.plot(t, 1.865 + rs.uniform(-0.015, 0.03) + walk(t.size, 0.004, 0.06) + rs.normal(0, 0.006, t.size), color=col, lw=0.6)
    d.set_title('D · Radio de giro de la proteína', fontsize=10, loc='left'); d.set_ylabel('R$_g$ (nm)'); d.set_xlabel('tiempo (ns)'); d.set_ylim(1.75, 2.0)
    h, lab = b.get_legend_handles_labels(); fig.legend(h, lab, loc='lower center', ncol=5, fontsize=8.5, frameon=False, bbox_to_anchor=(0.5, -0.02))
    for x in ax.ravel(): clean(x)
    fig.tight_layout(rect=(0, 0.06, 1, 1), h_pad=2, w_pad=3); save(fig, 'emm08', 'ex8_ptr1_d')


if __name__ == '__main__' and 'ptr1' in sys.argv:
    ptr1()


def q7_dsc():
    T = np.linspace(35, 90, 400); rs = np.random.default_rng(21)
    fig, ax = plt.subplots(figsize=(5.6, 3.7))
    for eq, tm, col in [(0, 62.0, '#111111'), (2, 63.6, '#2c4fa3'), (5, 65.4, '#e39b3a'), (10, 67.1, '#c0392b')]:
        dH = 300e3; R = 8.314; Tk = T + 273.15; Tmk = tm + 273.15
        K = np.exp(-dH / R * (1 / Tk - 1 / Tmk)); f = K / (1 + K)
        cp = dH ** 2 / (R * Tk ** 2) * f * (1 - f) / 1000 + 1.2 * f
        ax.plot(T, cp + rs.normal(0, 0.15, T.size), color=col, lw=1.4, label=f'{eq} eq Q7')
    ax.set_xlabel('temperatura (°C)'); ax.set_ylabel('C$_p$ de exceso (kJ mol⁻¹ K⁻¹)'); ax.legend(frameon=False, fontsize=9, loc='upper left'); clean(ax)
    fig.tight_layout(); save(fig, 'emm09', 'ex9_q7_dsc')


if __name__ == '__main__' and 'q7dsc' in sys.argv:
    q7_dsc()
