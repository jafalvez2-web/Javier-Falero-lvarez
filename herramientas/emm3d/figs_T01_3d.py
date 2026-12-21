"""Dibujos 3D esquemáticos del Tema 1 (EMM).
Uso: python3 figs_T01_3d.py outdir
Genera: f3_jelly (cómo se enrolla el jelly roll), f3_greca, f3_idp, f3_fibroina, f_cath.
"""
import sys, os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from matplotlib.patches import FancyBboxPatch

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11})
COLS = ['#e8202a', '#f07c1a', '#f2c200', '#2bb04a', '#18b4c8', '#2b6fd6', '#7a3fc0', '#d21fd2']


def save(fig, name):
    fig.savefig(os.path.join(OUT, name + '.png'), dpi=170, bbox_inches='tight', facecolor='white')
    plt.close(fig)


def arrow3d(ax, p0, p1, width, normal, color, alpha=1.0, z=1):
    """Flecha plana (hebra β) de p0 a p1, en el plano que tiene la normal dada."""
    p0, p1, n = map(np.asarray, (p0, p1, normal))
    d = p1 - p0; L = np.linalg.norm(d); u = d / L
    s = np.cross(n, u); s /= np.linalg.norm(s)
    hl = min(0.28 * L, 0.6)
    b = p1 - u * hl
    w, hw = width / 2, width
    pts = [p0 + s * w, b + s * w, b + s * hw, p1, b - s * hw, b - s * w, p0 - s * w]
    pc = Poly3DCollection([pts], facecolor=color, edgecolor='k', linewidths=0.6, alpha=alpha)
    ax.add_collection3d(pc)


def tube(ax, P, color='#888888', lw=2.2, alpha=1):
    P = np.asarray(P)
    ax.plot(P[:, 0], P[:, 1], P[:, 2], color=color, lw=lw, alpha=alpha, solid_capstyle='round')


def arc(p, q, lift, n=30, out=None):
    """Lazo curvo de p a q que sube 'lift' (en z) y opcionalmente sale hacia 'out'."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    t = np.linspace(0, 1, n)[:, None]
    P = p * (1 - t) + q * t
    P[:, 2] += lift * np.sin(np.pi * t[:, 0])
    if out is not None:
        P += np.outer(np.sin(np.pi * t[:, 0]), out)
    return P


def clean(ax, lim=None, elev=22, azim=-60):
    ax.set_axis_off()
    ax.view_init(elev=elev, azim=azim)
    if lim:
        ax.set_xlim(*lim[0]); ax.set_ylim(*lim[1]); ax.set_zlim(*lim[2])
    try:
        ax.set_box_aspect([lim[0][1] - lim[0][0], lim[1][1] - lim[1][0], lim[2][1] - lim[2][0]] if lim else None)
    except Exception:
        pass


# ------------------------------------------------------------------ jelly roll
def f3_jelly():
    fig = plt.figure(figsize=(15, 5.4))
    H = 3.0  # longitud de hebra (eje z)
    up = {1: True, 2: False, 3: True, 4: False, 5: True, 6: False, 7: True, 8: False}

    def draw(ax, pos, normals, loops_out, alpha=lambda k: 1.0):
        ends = {}
        for k in range(1, 9):
            x, y = pos[k]
            a, b = (0, H) if up[k] else (H, 0)
            p0, p1 = np.array([x, y, a]), np.array([x, y, b])
            arrow3d(ax, p0, p1, 0.42, normals[k], COLS[k - 1], alpha=alpha(k))
            ends[k] = (p0, p1)
        for k in range(1, 8):
            p = ends[k][1]; q = ends[k + 1][0]
            lift = 0.55 if up[k] else -0.55
            P = arc(p, q, lift, out=loops_out(k))
            tube(ax, P, alpha=0.8)
        for k in range(1, 9):
            x, y = pos[k]
            zt = H + 0.35 if not up[k] else -0.45
            ax.text(x, y, zt, str(k), color=COLS[k - 1], fontsize=14, fontweight='bold', ha='center', va='center')
        ax.text(*(ends[1][0] + np.array([0, 0, -0.95])), 'N', fontsize=11, ha='center')
        ax.text(*(ends[8][1] + np.array([0, 0, -0.95])), 'C', fontsize=11, ha='center')

    # 1) horquilla larga plana: parejas (1,8) (2,7) (3,6) (4,5)
    ax = fig.add_subplot(131, projection='3d')
    pos = {}
    for c, (a, b) in enumerate([(1, 8), (7, 2), (3, 6), (5, 4)]):
        pos[a] = (c * 1.5, 0); pos[b] = (c * 1.5 + 0.55, 0)
    draw(ax, pos, {k: (0, 1, 0) for k in pos}, lambda k: None)
    clean(ax, [(-0.6, 5.3), (-2.5, 2.5), (-1.2, 4.0)], elev=12, azim=-90)
    ax.set_title('① Una horquilla β muy larga\n(1 se empareja con 8, 2 con 7, 3 con 6, 4 con 5)', fontsize=12)

    # 2) se enrolla sobre un cilindro: orden alrededor 1,8,3,6,5,4,7,2
    ax = fig.add_subplot(132, projection='3d')
    order = [1, 8, 3, 6, 5, 4, 7, 2]
    R = 1.6; pos = {}; nor = {}
    for i, k in enumerate(order):
        th = np.radians(90 + i * 45)
        pos[k] = (R * np.cos(th), R * np.sin(th)); nor[k] = (np.cos(th), np.sin(th), 0)
    cam = np.array([np.cos(np.radians(-70)), np.sin(np.radians(-70))])
    draw(ax, pos, nor, lambda k: None, alpha=lambda k: 1.0 if np.dot(pos[k], cam) > -0.2 else 0.35)
    th = np.linspace(0, 2 * np.pi, 80)
    for z in (0, H):
        ax.plot(0.95 * R * np.cos(th), 0.95 * R * np.sin(th), z, color='#bbbbbb', lw=0.8, ls=':')
    clean(ax, [(-2.6, 2.6), (-2.6, 2.6), (-1.2, 4.0)], elev=24, azim=-70)
    ax.set_title('② Se enrolla como un brazo de gitano\n(las parejas quedan juntas alrededor del rollo)', fontsize=12)

    # 3) se aplasta: dos láminas enfrentadas
    ax = fig.add_subplot(133, projection='3d')
    xa = {1: 0, 8: 1, 3: 2, 6: 3}; xb = {2: 0, 7: 1, 4: 2, 5: 3}
    pos = {k: (v * 0.95, 1.8) for k, v in xa.items()}
    pos.update({k: (v * 0.95, -1.8) for k, v in xb.items()})
    draw(ax, pos, {k: (0, 1, 0) for k in pos}, lambda k: None, alpha=lambda k: 0.45 if k in xa else 1.0)
    ax.text(1.4, 1.8, H + 1.35, 'lámina A (detrás): 1-8-3-6', fontsize=11, ha='center', color='#333')
    ax.text(1.4, -1.8, -1.6, 'lámina B (delante): 2-7-4-5', fontsize=11, ha='center', color='#333')
    clean(ax, [(-0.8, 3.6), (-2.6, 2.6), (-1.8, 4.6)], elev=28, azim=-35)
    ax.set_title('③ Al aplastarlo: sándwich β de dos láminas\n(las hebras vecinas NO son consecutivas)', fontsize=12)
    save(fig, 'f3_jelly')


# ------------------------------------------------------------------ greca
def f3_greca():
    fig = plt.figure(figsize=(12.5, 5))
    ax = fig.add_subplot(121, projection='3d')
    H = 3.0
    xs = {4: 0.0, 1: 1.0, 2: 2.0, 3: 3.0}
    up = {1: True, 2: False, 3: True, 4: False}
    cols = {1: '#2b6fd6', 2: '#2bb04a', 3: '#f2a900', 4: '#e8202a'}
    ends = {}
    for k in (1, 2, 3, 4):
        x = xs[k]; tw = 0.12 * (x - 1.5)  # pequeña torsión de la lámina
        a, b = (0, H) if up[k] else (H, 0)
        p0 = np.array([x, tw * (a - H / 2), a]); p1 = np.array([x, tw * (b - H / 2), b])
        arrow3d(ax, p0, p1, 0.5, (0, 1, 0), cols[k])
        ends[k] = (p0, p1)
        ax.text(x, 0, (H + 0.45) if not up[k] else -0.5, str(k), color=cols[k], fontsize=15, fontweight='bold', ha='center')
    tube(ax, arc(ends[1][1], ends[2][0], 0.5))
    tube(ax, arc(ends[2][1], ends[3][0], -0.5))
    P = arc(ends[3][1], ends[4][0], 1.3, n=60, out=np.array([0, -1.6, 0]))
    tube(ax, P, color='#555555', lw=2.6)
    ax.text(1.5, -1.9, H + 1.5, 'lazo largo: la hebra 4\nvuelve junto a la 1', fontsize=10, ha='center', color='#444')
    ax.text(*(ends[1][0] + np.array([0, 0, -0.9])), 'N', ha='center')
    ax.text(*(ends[4][1] + np.array([0, 0, -0.9])), 'C', ha='center')
    clean(ax, [(-0.6, 3.6), (-2.4, 1.2), (-1.2, 4.6)], elev=18, azim=-75)
    ax.set_title('Greca en 3D: orden en la lámina 4-1-2-3', fontsize=12)

    ax2 = fig.add_subplot(122)
    # cenefa griega (meandro) para entender el nombre
    def key(x0):
        P = np.array([[0, 0], [0, 3], [3, 3], [3, 1], [1.5, 1], [1.5, 2], [2, 2]]) + [x0, 0]
        return P
    for i in range(3):
        P = key(i * 4)
        ax2.plot(P[:, 0], P[:, 1], color='#7a4f2a', lw=5, solid_capstyle='butt')
        ax2.plot([i * 4 + 3, i * 4 + 4], [0, 0], color='#7a4f2a', lw=5)
    ax2.plot([0, 12], [-0.6, -0.6], color='#7a4f2a', lw=3)
    ax2.plot([0, 12], [3.6, 3.6], color='#7a4f2a', lw=3)
    ax2.set_xlim(-0.5, 12.5); ax2.set_ylim(-1.5, 4.5); ax2.set_aspect('equal'); ax2.axis('off')
    ax2.set_title('La cenefa de las cerámicas griegas\nque le da nombre: la línea se dobla y vuelve hacia dentro', fontsize=11)
    save(fig, 'f3_greca')


# ------------------------------------------------------------------ IDP
def smooth_walk(rng, n=60, step=0.55, persist=0.75):
    P = [np.zeros(3)]; d = rng.normal(size=3); d /= np.linalg.norm(d)
    for _ in range(n):
        r = rng.normal(size=3); r /= np.linalg.norm(r)
        d = persist * d + (1 - persist) * r * 1.6; d /= np.linalg.norm(d)
        P.append(P[-1] + step * d)
    return np.array(P)


def f3_idp():
    rng = np.random.default_rng(7)
    fig = plt.figure(figsize=(13, 5.2))
    ax = fig.add_subplot(121, projection='3d')
    cm = plt.get_cmap('viridis')
    for i in range(12):
        P = smooth_walk(rng, n=70, persist=0.86)
        tube(ax, P, color=cm(i / 11), lw=2.0, alpha=0.85)
    ax.scatter([0], [0], [0], s=60, color='k')
    ax.text(0.3, 0.3, 0.3, 'N', fontsize=12)
    clean(ax, None, elev=20, azim=-50)
    ax.set_title('IDP: un conjunto de conformaciones\n(12 «fotos» de la misma cadena; cambian continuamente)', fontsize=12)

    ax = fig.add_subplot(122, projection='3d')
    # diana (esfera) + segmento desordenado que se pliega en hélice al unirse
    u, v = np.mgrid[0:2 * np.pi:30j, 0:np.pi:20j]
    ax.plot_surface(1.6 * np.cos(u) * np.sin(v) + 0, 1.6 * np.sin(u) * np.sin(v), 1.6 * np.cos(v), color='#c9b6e8', alpha=0.55, linewidth=0)
    ax.text(0, 0, 2.0, 'diana', ha='center')
    t = np.linspace(0, 6 * np.pi, 200)
    hx = np.c_[2.0 + 0.35 * np.cos(t), 0.35 * np.sin(t), np.linspace(-1.6, 1.6, 200)]
    ax.plot(hx[:, 0], hx[:, 1], hx[:, 2], color='#e8202a', lw=3)
    P1 = smooth_walk(np.random.default_rng(3), n=25) * 0.8 + hx[0]
    P2 = smooth_walk(np.random.default_rng(11), n=25) * 0.8 + hx[-1]
    tube(ax, P1, color='#888888'); tube(ax, P2, color='#888888')
    ax.text(2.6, 0, 0, 'hélice que se forma\nal unirse', color='#e8202a', fontsize=10)
    clean(ax, None, elev=15, azim=-60)
    ax.set_title('Plegamiento acoplado a la unión:\nel tramo que toca la diana se hace hélice', fontsize=12)
    save(fig, 'f3_idp')


# ------------------------------------------------------------------ fibroína
def f3_fibroina():
    fig = plt.figure(figsize=(12, 5.6))
    ax = fig.add_subplot(111, projection='3d')
    # 3 láminas apiladas en z; en cada lámina 4 hebras (en y), zigzag a lo largo de x
    gaps = [0.0, 5.7, 5.7 + 3.5]  # Ala-Ala 5,7 Å ; Gly-Gly 3,5 Å
    for s, z0 in enumerate(gaps):
        for h in range(3):
            y = h * 4.7
            x = np.arange(0, 9) * 3.4
            zz = z0 + 0.45 * (-1) ** np.arange(9)
            ax.plot(x, [y] * 9, zz, color='#18b4c8', lw=3)
            for i, (xi, zi) in enumerate(zip(x, zz)):
                # cadena lateral alterna arriba/abajo: Gly (H, pequeño) en una cara, Ala/Ser en la otra
                face = 1 if i % 2 == 0 else -1
                if (s % 2 == 0 and face == 1) or (s % 2 == 1 and face == -1):
                    ax.scatter([xi], [y], [zi + 0.9 * face], s=110, color='#f2a900', edgecolor='k', linewidth=0.4)  # Ala
                else:
                    ax.scatter([xi], [y], [zi + 0.6 * face], s=18, color='#dddddd', edgecolor='k', linewidth=0.3)  # Gly (H)
    ax.text(30, 0, 7.45, '← caras de Gly juntas: ≈ 3,5 Å', fontsize=11, color='#444')
    ax.text(30, 0, 2.85, '← caras de Ala/Ser juntas: ≈ 5,7 Å', fontsize=11, color='#b07800')
    for z0, lab in zip(gaps, ('lámina 1', 'lámina 2', 'lámina 3')):
        ax.text(-9, 0, z0, lab, fontsize=11)
    ax.set_xlim(-9, 40); ax.set_ylim(-2, 12); ax.set_zlim(-2, 11)
    ax.set_box_aspect((49, 14, 26))
    ax.set_axis_off(); ax.view_init(elev=10, azim=-95)
    ax.set_title('Fibroína de la seda: láminas β apiladas. Gly (gris, pequeño) en una cara; Ala/Ser (amarillo) en la otra', fontsize=12)
    save(fig, 'f3_fibroina')


# ------------------------------------------------------------------ CATH
def f_cath(tim_img=None):
    fig, ax = plt.subplots(figsize=(12, 4.2))
    ax.set_xlim(0, 12); ax.set_ylim(0, 4.2); ax.axis('off')
    levels = [('C', 'Clase', 'α/β', '¿hélices, hebras\no las dos?', '#fde2e2'),
              ('A', 'Arquitectura', 'barril α/β', 'forma global\n(sin conectividad)', '#fff2c6'),
              ('T', 'Topología', 'barril TIM', 'forma + orden\nde conexión', '#dff3e3'),
              ('H', 'Homología', 'superfamilia\nde la TIM', 'parentesco\nevolutivo', '#dbe9fb')]
    for i, (L, name, ex, q, col) in enumerate(levels):
        x = 0.3 + i * 3.0
        ax.add_patch(FancyBboxPatch((x, 1.2), 2.4, 2.6, boxstyle='round,pad=0.05', fc=col, ec='#666'))
        ax.text(x + 1.2, 3.45, L, fontsize=26, fontweight='bold', ha='center', va='center', color='#555')
        ax.text(x + 1.2, 2.85, name, fontsize=13, fontweight='bold', ha='center')
        ax.text(x + 1.2, 2.2, q, fontsize=10, ha='center', va='center', color='#444')
        ax.text(x + 1.2, 1.5, 'Ej.: ' + ex, fontsize=10.5, ha='center', va='center', style='italic')
        if i < 3:
            ax.annotate('', xy=(x + 2.95, 2.5), xytext=(x + 2.5, 2.5), arrowprops=dict(arrowstyle='-|>', lw=2, color='#555'))
    ax.annotate('', xy=(11.9, 0.7), xytext=(0.3, 0.7), arrowprops=dict(arrowstyle='-|>', lw=1.5, color='#999'))
    ax.text(6.1, 0.35, 'de lo más general a lo más concreto (cada nivel tiene menos proteínas)', ha='center', color='#666')
    save(fig, 'f_cath')


if __name__ == '__main__':
    f3_jelly(); f3_greca(); f3_idp(); f3_fibroina(); f_cath()
    print('ok')
