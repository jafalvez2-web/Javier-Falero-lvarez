# Los dos controles de una valoración por fluorescencia del Trp (Tema 3, 4.4), con su gráfica.
import sys, numpy as np
from casos_lib import *
S, O = sys.argv[1], sys.argv[2]
CR = crops([[f'{S}/t3a/a_bsa.png', f'{S}/t3a/a_bsa_eup.png']])
BS, EU, K, GR = '#8d6e63', '#2e9d5b', '#222222', '#9e9e9e'
L = np.linspace(0, 100, 300); fb = L/(10 + L)
def c1(ax):
    real = 1 - 0.6*fb; lig = 0.0040*L; mide = real + lig
    ax.plot(L, mide, color=BS, lw=1.8); ax.plot(L, lig, color=EU, lw=1.8); ax.plot(L, real, color=K, lw=1.8, ls='--')
    ax.set_xlim(-3, 100); ax.set_ylim(-0.2, 1.2); clean(ax, '[ligando] (µM)', 'intensidad'); ax.set_yticks([])
    lab(ax, 100, mide[-1], BS, 'lo que mides', dx=-2, dy=6, ha='right')
    lab(ax, 8, lig[24], EU, 'ligando solo (sin proteína)', dx=2, dy=-4, ha='left')
    lab(ax, 100, real[-1], K, 'restado: la bajada por unión', dx=-2, dy=5, ha='right')
def c2(ax):
    prot = 1 - 0.6*fb; OK, BAD = '#1e88e5', '#e53935'
    ax.plot(L, prot, color=BS, lw=1.8); ax.plot(L, np.ones_like(L)*0.98, color=OK, lw=1.8); ax.plot(L, 0.98*10**(-0.004*L), color=BAD, lw=1.6, ls='--')
    ax.set_xlim(-3, 100); ax.set_ylim(0, 1.2); clean(ax, '[ligando] (µM)', 'intensidad'); ax.set_yticks([])
    lab(ax, 100, 0.98, OK, 'Trp libre no baja → es unión', dx=-2, dy=4, ha='right')
    lab(ax, 45, 0.98*10**(-0.18), BAD, 'Trp libre baja → es filtro', dx=4, dy=5, ha='left')
    lab(ax, 100, prot[-1], BS, 'proteína', dx=-2, dy=-5, ha='right')
cases = [
 dict(title='Control 1 · El ligando solo', draw=c1, ims=[('a_bsa', BS, 'proteína'), ('a_bsa_eup', EU, 'proteína + ligando')],
      cap='mides el ligando sin proteína y lo restas:\nsale la bajada que se debe a la unión'),
 dict(title='Control 2 · El filtro interno', draw=c2, ims=[('a_bsa', BS, 'proteína')],
      cap='repites con Trp libre (no tiene dónde\nunirse) y miras si también baja'),
]
figure(cases, CR, f'{O}/c3_ctrl_casos1.jpg')
