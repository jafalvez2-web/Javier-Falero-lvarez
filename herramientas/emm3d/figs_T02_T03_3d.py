"""Dibujos extra (3D y esquemas) de los Temas 2 y 3 (EMM).
Uso: python3 figs_T02_T03_3d.py renders_dir outdir
renders_dir: PNG recortados de render.js (r2_cytc, r2_hb, r3_alfa) y t_gfp.jpg de img/emm01.
Genera: T2 -> f_tres_preguntas, f_huella, f_cumulantes ; T3 -> f3_quiral, f_cd_estructuras, f3_nanodisco, f3_cucurbit, f_maleimida.
"""
import sys, os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from PIL import Image

RD = sys.argv[1]; OUT = sys.argv[2]
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11})
HERE = os.path.dirname(os.path.abspath(__file__))


def save(fig, name):
    fig.savefig(os.path.join(OUT, name + '.png'), dpi=170, bbox_inches='tight', facecolor='white')
    plt.close(fig)


def img(name):
    for p in (os.path.join(RD, name + '.png'), os.path.join(HERE, '..', 'img', 'emm01', name + '.jpg')):
        if os.path.exists(p):
            return np.asarray(Image.open(p).convert('RGB'))
    raise FileNotFoundError(name)


# =============================== TEMA 2 ===============================
def f_tres_preguntas():
    fig, axs = plt.subplots(1, 3, figsize=(14, 5.2), gridspec_kw={'width_ratios': [1, 1.1, 1.3]})
    cyt = Image.open(os.path.join(RD, 'r2_y48.png')).convert('RGB')
    from PIL import ImageChops
    cyt = cyt.crop(ImageChops.difference(cyt, Image.new('RGB', cyt.size, 'white')).getbbox())
    axs[0].imshow(cyt); axs[0].set_title('① ¿Es exactamente mi proteína?\nIDENTIDAD (mutante, modificaciones)\n→ espectrometría de masas', fontsize=11.5)
    axs[1].imshow(img('r2_hb')); axs[1].set_title('② ¿Va sola o en grupos de n?\nOLIGOMERIZACIÓN (aquí, un tetrámero)\n→ SEC + SDS-PAGE, SEC-MALS', fontsize=11.5)
    # agregado: muchas copias del monómero, giradas y amontonadas sin orden
    mono = Image.open(os.path.join(RD, 'r2_cytc.png')).convert('RGBA')
    px = np.asarray(mono).copy(); white = (px[:, :, :3] > 245).all(2); px[white, 3] = 0
    mono = Image.fromarray(px)
    canvas = Image.new('RGBA', (1500, 1300), (255, 255, 255, 255))
    rng = np.random.default_rng(4)
    for (cx, cy, n, rad) in ((420, 330, 3, 70), (1080, 420, 7, 140), (700, 930, 14, 230)):
        for k in range(n):
            s_ = rng.uniform(0.22, 0.3)
            m = mono.resize((int(mono.width * s_), int(mono.height * s_))).rotate(rng.uniform(0, 360), expand=True)
            r = rad * np.sqrt(rng.uniform(0, 1)); t = rng.uniform(0, 2 * np.pi)
            canvas.alpha_composite(m, (max(int(cx + r * np.cos(t) - m.width / 2), 0), max(int(cy + r * np.sin(t) - m.height / 2), 0)))
    axs[2].imshow(canvas.convert('RGB')); axs[2].set_title('③ ¿Se pega en grumos sin orden?\nAGREGACIÓN (tamaños distintos, sin función)\n→ UV-Vis, DLS, SEC-MALS', fontsize=11.5)
    for a in axs:
        a.axis('off'); a.set_anchor('N')
    save(fig, 'f_tres_preguntas')


def f_huella():
    fig = plt.figure(figsize=(13, 6))
    ax = fig.add_axes([0, 0.45, 1, 0.55]); ax.set_xlim(0, 26); ax.set_ylim(0, 4); ax.axis('off')
    seq = 'MGKAELRSTPWAEKPGLRDYKFNAR'
    cuts = []
    for i, c in enumerate(seq):
        col = '#2b6fd6' if c in 'KR' else ('#f2a900' if c == 'P' else '#e9e9e9')
        ax.add_patch(Circle((0.8 + i, 2.6), 0.42, fc=col, ec='#555'))
        ax.text(0.8 + i, 2.6, c, ha='center', va='center', fontsize=11, fontweight='bold', color='white' if c in 'KR' else 'black')
        if c in 'KR' and i + 1 < len(seq):
            if seq[i + 1] == 'P':
                ax.text(1.3 + i, 3.45, '✗', color='#c00', ha='center', fontsize=16)
            else:
                ax.plot([1.3 + i, 1.3 + i], [1.9, 3.3], color='#c00', lw=2, ls='--'); cuts.append(i + 1)
                ax.text(1.3 + i, 3.55, '✂', color='#c00', ha='center', fontsize=15)
    ax.text(0.2, 1.3, 'La tripsina corta DESPUÉS de K y R (azul)… salvo si la siguiente es Pro (amarillo): K-P no se corta (✗).', fontsize=11.5)
    ax.text(0.2, 0.6, 'Cada proteína da su propio juego de péptidos → sus masas son su «huella dactilar».', fontsize=11.5)
    # espectro de péptidos
    ax2 = fig.add_axes([0.08, 0.06, 0.84, 0.34])
    aa = {'M': 131.2, 'G': 75.1, 'K': 146.2, 'A': 89.1, 'E': 147.1, 'L': 131.2, 'R': 174.2, 'S': 105.1, 'T': 119.1, 'P': 115.1,
          'W': 204.2, 'D': 133.1, 'Y': 181.2, 'F': 165.2, 'N': 132.1}
    b = [0] + cuts + [len(seq)]
    peps = [seq[b[i]:b[i + 1]] for i in range(len(b) - 1)]
    rng = np.random.default_rng(2)
    for p in peps:
        m = sum(aa[c] for c in p) - 18.02 * (len(p) - 1) + 1.007
        h = rng.uniform(0.5, 1)
        ax2.vlines(m, 0, h, color='#2b6fd6', lw=2.5)
        ax2.text(m, h + 0.05, p, ha='center', fontsize=10, rotation=0)
    ax2.set_xlabel('m/z de los péptidos ([M+H]⁺, MALDI)'); ax2.set_ylabel('intensidad'); ax2.set_ylim(0, 1.3); ax2.set_yticks([])
    for s in ('top', 'right'):
        ax2.spines[s].set_visible(False)
    save(fig, 'f_huella')


def f_cumulantes():
    fig, axs = plt.subplots(1, 2, figsize=(12, 4))
    d = np.logspace(0, 4, 400)
    g = lambda mu, sg: np.exp(-(np.log10(d) - np.log10(mu)) ** 2 / (2 * sg ** 2))
    axs[0].plot(d, g(6, 0.08), color='#2b6fd6', lw=2.5); axs[0].fill_between(d, g(6, 0.08), color='#2b6fd6', alpha=0.15)
    axs[0].set_title('Cumulantes: UN tamaño medio + PDI\n(para muestras monodispersas)')
    axs[0].annotate('Z-average ≈ 6 nm\nPDI bajo', (6, 1.0), (40, 0.8), arrowprops=dict(arrowstyle='->'))
    y = g(6, 0.08) + 0.45 * g(300, 0.12)
    axs[1].plot(d, y, color='#e8202a', lw=2.5); axs[1].fill_between(d, y, color='#e8202a', alpha=0.15)
    axs[1].set_title('Distribución: VARIAS poblaciones\n(para muestras polidispersas)')
    axs[1].text(6, 1.05, 'monómero', ha='center'); axs[1].text(300, 0.52, 'agregados', ha='center')
    for a in axs:
        a.set_xscale('log'); a.set_xlabel('diámetro hidrodinámico (nm)'); a.set_ylabel('intensidad (%)'); a.set_yticks([]); a.set_ylim(0, 1.25)
        for s in ('top', 'right'):
            a.spines[s].set_visible(False)
    save(fig, 'f_cumulantes')


# =============================== TEMA 3 ===============================
def ball(ax, p, r, col):
    u, v = np.mgrid[0:2 * np.pi:24j, 0:np.pi:14j]
    ax.plot_surface(p[0] + r * np.cos(u) * np.sin(v), p[1] + r * np.sin(u) * np.sin(v), p[2] + r * np.cos(v), color=col, linewidth=0, shade=True)


def f3_quiral():
    fig = plt.figure(figsize=(11, 6))
    ax = fig.add_axes([0, 0, 1, 0.92], projection='3d')
    th = np.radians(109.5)
    dirs = np.array([[0, 0, 1], [np.sin(th), 0, np.cos(th)], [np.sin(th) * np.cos(2.094), np.sin(th) * np.sin(2.094), np.cos(th)],
                     [np.sin(th) * np.cos(4.189), np.sin(th) * np.sin(4.189), np.cos(th)]])
    groups = [('H', '#eeeeee', 0.3), ('COO⁻', '#e8202a', 0.48), ('NH₃⁺', '#2b6fd6', 0.48), ('CH₃', '#555555', 0.48)]
    ax.computed_zorder = False
    TX = []
    for cx, mirror, lab in ((-3.0, 1, 'L-alanina (la de las proteínas)'), (3.0, -1, 'D-alanina (su imagen en el espejo)')):
        c = np.array([cx, 0, 0]); ball(ax, c, 0.3, '#333333')
        for dvec, (name, col, r) in zip(dirs, groups):
            dv = dvec.copy(); dv[0] *= mirror
            p = c + 1.25 * dv
            ax.plot(*zip(c, p), color='#777', lw=4)
            ball(ax, p, r, col)
            TX.append((p, c, name))
        ax.text(cx, 0, -2.4, lab, ha='center', fontsize=12, fontweight='bold')
    X, Z = np.meshgrid([0, 0], [-1.6, 1.8]); Y = np.array([[-1.4, 1.4], [-1.4, 1.4]])
    ax.add_collection3d(Poly3DCollection([[(0, -1.4, -1.6), (0, 1.4, -1.6), (0, 1.4, 1.8), (0, -1.4, 1.8)]], facecolor='#bfe3f0', alpha=0.35, edgecolor='#88aabb'))
    ax.text(0, 0, 2.15, 'espejo', ha='center', color='#557')
    ax.set_axis_off(); ax.view_init(elev=18, azim=-80)
    ax.set_xlim(-4.6, 4.6); ax.set_ylim(-2, 2); ax.set_zlim(-2.6, 2.4)
    try:
        ax.set_box_aspect((9.2, 4, 5), zoom=1.12)
    except Exception:
        pass
    fig.suptitle('Un Cα (bola negra del centro) con 4 grupos distintos es quiral: L y D no se pueden superponer, como tus dos manos', fontsize=12)
    # etiquetas en 2D, empujadas hacia fuera desde el Cα en la proyección: nunca encima de una bola
    from mpl_toolkits.mplot3d import proj3d
    fig.canvas.draw(); M = ax.get_proj()
    for p, c, name in TX:
        x1, y1, _ = proj3d.proj_transform(*p, M); x0, y0, _ = proj3d.proj_transform(*c, M)
        d1 = ax.transData.transform((x1, y1)); d0 = ax.transData.transform((x0, y0)); v = d1 - d0; v = v / (np.hypot(*v) + 1e-9)
        ax.annotate(name, (x1, y1), xytext=(v[0] * 34, v[1] * 30), textcoords='offset points', ha='center', va='center', fontsize=12, fontweight='bold', zorder=50)
    save(fig, 'f3_quiral')


def f_cd_estructuras():
    fig = plt.figure(figsize=(14, 7.2))
    lam = np.linspace(190, 250, 300)
    gs = lambda c, w, a: a * np.exp(-(lam - c) ** 2 / (2 * w ** 2))
    alfa = gs(191, 5, 70) - gs(208, 5, 33) - gs(222, 8, 32)
    beta = gs(196, 5, 30) - gs(217, 7, 18)
    coil = -gs(199, 6, 40) + gs(218, 6, 3)
    specs = [('Hélice α (mioglobina)', 'r3_alfa', alfa, '#e8202a', '208 y 222'),
             ('Lámina β (GFP)', 't_gfp', beta, '#18b4c8', '217'),
             ('Desordenada (IDP)', None, coil, '#333333', '200')]
    for i, (t, im, y, col, mins) in enumerate(specs):
        a1 = fig.add_axes([0.02 + i * 0.33, 0.47, 0.29, 0.45])
        if im:
            a1.imshow(img(im))
        else:
            rng = np.random.default_rng(5)
            for k in range(8):
                P = np.cumsum(rng.normal(size=(70, 2)) * [1, 1], 0)
                P = np.cumsum(np.vstack([[0, 0], 0.6 * np.diff(P, axis=0) + 0.4 * np.roll(np.diff(P, axis=0), 1, 0)]), 0)
                a1.plot(P[:, 0], P[:, 1], lw=1.8, color=plt.get_cmap('viridis')(k / 7))
            a1.set_aspect('equal')
        a1.axis('off'); a1.set_title(t, fontsize=12.5, color=col, fontweight='bold')
        a2 = fig.add_axes([0.04 + i * 0.33, 0.07, 0.26, 0.33])
        a2.plot(lam, y, color=col, lw=2.5); a2.axhline(0, color='#999', lw=0.8)
        a2.set_xlabel('λ (nm)   ·   mínimo(s): ' + mins + ' nm'); a2.set_ylim(-45, 75); a2.set_yticks([0])
        a2.set_ylabel('[θ]')
        for s in ('top', 'right'):
            a2.spines[s].set_visible(False)
    save(fig, 'f_cd_estructuras')


def f3_nanodisco():
    fig = plt.figure(figsize=(13, 5.6))
    for i, (con, tit) in enumerate(((False, 'Nanodisco de DMPC: unión inespecífica, débil'), (True, 'Nanodisco DMPC + PI4P: unión específica, fuerte'))):
        ax = fig.add_subplot(1, 2, i + 1, projection='3d')
        R = 4.0; rng = np.random.default_rng(1)
        pts = []
        for r in np.arange(0.4, R, 0.55):
            n = int(2 * np.pi * r / 0.55)
            for k in range(n):
                t = 2 * np.pi * k / n + rng.uniform(0, 0.2)
                pts.append((r * np.cos(t), r * np.sin(t)))
        pts = np.array(pts)
        pi4p = rng.random(len(pts)) < (0.12 if con else 0)
        for z, sgn in ((0.9, 1), (-0.9, -1)):
            c = np.where(pi4p & (sgn > 0), '#f2a900', '#9ecae1')
            ax.scatter(pts[:, 0], pts[:, 1], z, s=55, c=c, edgecolor='#555', linewidth=0.3, depthshade=False)
            for x, y in pts[::3]:
                ax.plot([x, x], [y, y], [z - 0.15 * sgn, z - 0.75 * sgn], color='#bbbbbb', lw=0.8)
        t = np.linspace(0, 2 * np.pi, 120)
        for z in (-0.6, 0.6):
            ax.plot((R + 0.35) * np.cos(t), (R + 0.35) * np.sin(t), z, color='#7a3fc0', lw=6, alpha=0.9)
        ax.text(R + 1.5, -0.6, 1.9, 'MSP\n(cinturón, con Trp)', color='#7a3fc0', fontsize=9.5, zorder=30)
        # dominio PH
        cz = 3.0 if con else 4.4
        ball(ax, np.array([0.6, 0, cz]), 1.25, '#e8a0a0')
        ax.scatter([0.6], [-1.05], [cz - 0.6], s=160, marker='*', color='#7a3fc0', depthshade=False)
        ax.text(0.6, -1.4, cz + 1.7, 'dominio PH (★ = Trp)', ha='center', fontsize=10)
        if con:
            ax.text(-5.6, -3, 1.0, 'PI4P\n(amarillo)', color='#b07800', fontsize=10, ha='right', zorder=30)
        ax.set_axis_off(); ax.view_init(elev=18, azim=-60)
        ax.set_xlim(-5, 7); ax.set_ylim(-5, 5); ax.set_zlim(-2.5, 6)
        try:
            ax.set_box_aspect((12, 10, 8.5))
        except Exception:
            pass
        ax.set_title(tit, fontsize=12)
    save(fig, 'f3_nanodisco')


def f3_cucurbit():
    fig = plt.figure(figsize=(10, 7))
    ax = fig.add_subplot(111, projection='3d')
    u, v = np.mgrid[0:2 * np.pi:40j, 0:np.pi:30j]
    ax.plot_surface(3.2 * np.cos(u) * np.sin(v), 3.2 * np.sin(u) * np.sin(v), 2.4 * np.cos(v) - 0.5, color='#d9d9d9', alpha=0.55, linewidth=0)
    ax.text(0, -3.6, -2.8, 'proteína', ha='center')
    sites = [(-1.8, -1.2), (1.6, -1.6), (0.2, 1.9)]
    th = np.linspace(0, 2 * np.pi, 60); phi = np.linspace(0, 2 * np.pi, 20)
    for i, (x, y) in enumerate(sites):
        z0 = np.sqrt(max(0, 1 - (x / 3.2) ** 2 - (y / 3.2) ** 2)) * 2.4 - 0.5
        top = np.array([x, y, z0 + 1.6])
        ax.plot([x, x], [y, y], [z0, top[2]], color='#2b6fd6', lw=5)
        ax.scatter(*top, s=110, color='#2b6fd6', depthshade=False)
        ax.scatter([x - 0.35, x + 0.35], [y, y], [top[2] + 0.35] * 2, s=50, color='#555', depthshade=False)
        if i < 2:  # macrociclo (anillo) enhebrado en la lisina dimetilada
            T, P = np.meshgrid(th, phi)
            Rr, rr = 0.75, 0.28
            X = x + (Rr + rr * np.cos(P)) * np.cos(T); Y = y + (Rr + rr * np.cos(P)) * np.sin(T); Z = top[2] - 0.1 + rr * np.sin(P)
            ax.plot_surface(X, Y, Z, color='#f2a900', linewidth=0, alpha=0.95)
    ax.text(-3.6, -1.2, 3.6, 'cucurbiturilo (anillo)\nsobre una Lys dimetilada', ha='center', fontsize=10.5, color='#b07800')
    ax.text(1.8, 2.4, 3.9, 'Lys dimetilada libre', ha='left', fontsize=10.5, color='#2b6fd6')
    ax.set_axis_off(); ax.view_init(elev=22, azim=-60)
    ax.set_xlim(-3.4, 3.4); ax.set_ylim(-3.4, 3.4); ax.set_zlim(-3, 3.8)
    try:
        ax.set_box_aspect((6.8, 6.8, 6.8))
    except Exception:
        pass
    ax.set_title('Los cucurbiturilos se unen a Lys dimetiladas de la SUPERFICIE:\nel esqueleto no cambia → el CD del UV lejano no debería cambiar', fontsize=12)
    save(fig, 'f3_cucurbit')


def f_maleimida():
    fig, ax = plt.subplots(figsize=(12, 3.4)); ax.set_xlim(0, 12); ax.set_ylim(0, 3.4); ax.axis('off')
    ax.add_patch(FancyBboxPatch((0.2, 0.8), 2.6, 1.8, boxstyle='round,pad=0.1', fc='#d9d9d9', ec='#777'))
    ax.text(1.5, 2.2, 'proteína', ha='center'); ax.text(1.5, 1.3, '(mutante con\nUNA sola Cys)', ha='center', fontsize=9.5)
    ax.plot([2.8, 3.4], [1.7, 1.7], color='k', lw=2); ax.text(3.7, 1.7, '–SH', fontsize=14, va='center', color='#b07800', fontweight='bold')
    ax.text(5.0, 1.7, '+', fontsize=20, va='center')
    ax.add_patch(FancyBboxPatch((5.6, 1.2), 1.4, 1.0, boxstyle='round,pad=0.05', fc='#c9e9c9', ec='#2b8a2b'))
    ax.text(6.3, 1.7, 'maleimida', ha='center', va='center', fontsize=10)
    ax.plot([7.0, 7.4], [1.7, 1.7], color='k', lw=2)
    ax.add_patch(Circle((7.9, 1.7), 0.45, fc='#7cf07c', ec='#2b8a2b')); ax.text(7.9, 1.7, '✦', ha='center', va='center', fontsize=16, color='#1a6b1a')
    ax.text(7.9, 0.95, 'fluoresceína', ha='center', fontsize=9.5)
    ax.annotate('', xy=(9.2, 1.7), xytext=(8.5, 1.7), arrowprops=dict(arrowstyle='-|>', lw=2))
    ax.add_patch(FancyBboxPatch((9.3, 0.8), 1.4, 1.8, boxstyle='round,pad=0.1', fc='#d9d9d9', ec='#777'))
    ax.plot([10.7, 11.0], [1.7, 1.7], color='k', lw=2); ax.text(11.0, 1.7, '–S–', va='center', fontsize=11)
    ax.add_patch(Circle((11.65, 1.7), 0.3, fc='#7cf07c', ec='#2b8a2b'))
    ax.text(10.2, 2.95, 'sonda pegada (enlace covalente)\nJUSTO donde estaba la Cys', ha='center', fontsize=10)
    save(fig, 'f_maleimida')


if __name__ == '__main__':
    f_tres_preguntas(); f_huella(); f_cumulantes()
    f3_quiral(); f_cd_estructuras(); f3_nanodisco(); f3_cucurbit(); f_maleimida()
    print('ok')
