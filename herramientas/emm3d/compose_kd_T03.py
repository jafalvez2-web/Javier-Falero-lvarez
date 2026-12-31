# Figura para explicar desde cero la curva de unión y la K_D (Tema 3, apartado 4.4).
import sys, numpy as np
from casos_lib import *
S, O = sys.argv[1], sys.argv[2]
CR = crops([[f'{S}/t3a/a_bsa.png', f'{S}/t3a/a_bsa_eup.png']])
BS, EU, GR = '#8d6e63', '#2e9d5b', '#9e9e9e'
L = np.linspace(0, 100, 400); KD = 10; fb = L/(KD + L)
def a(ax):
    ax.plot(L, 1 - 0.6*fb, color=BS, lw=1.8); ax.set_ylim(0, 1.15); ax.set_xlim(-3, 100)
    ax.axhline(0.4, color=GR, ls=':', lw=1); ax.text(99, 0.27, 'meseta: ya están todas unidas', fontsize=7.5, ha='right', color='#666')
    clean(ax, '[ligando] (µM)', 'intensidad del Trp'); ax.set_yticks([])
    lab(ax, 0, 1.0, BS, 'sin ligando', dx=6, dy=2, ha='left'); lab(ax, 90, 1 - 0.6*90/100, EU, 'todas unidas', dy=6, ha='right', dx=-2)
def b(ax):
    ax.plot(L, fb, color=EU, lw=1.8); ax.set_ylim(0, 1.1); ax.set_xlim(-3, 100)
    ax.plot([0, KD, KD], [0.5, 0.5, 0], color=GR, ls='--', lw=1); ax.text(KD + 2, 0.3, 'K$_D$ = 10 µM', fontsize=8, color='#444')
    clean(ax, '[ligando] (µM)', 'fracción unida'); ax.set_yticks([0, 0.5, 1]); ax.set_yticklabels(['0', '0,5', '1'])
    lab(ax, 0, 0, BS, 'ninguna unida', dx=6, dy=4, ha='left'); lab(ax, 90, 0.9, EU, 'casi todas unidas', dy=6, ha='right', dx=-2)
def c(ax):
    for k, col, ls, t, y in [(2, '#1b5e20', '-', 'K$_D$ = 2 µM: muy afín', 1.03), (40, '#a5d6a7', '-', 'K$_D$ = 40 µM: poco afín', 0.36)]:
        f = L/(k + L); ax.plot(L, f, color=col, lw=2, ls=ls); ax.plot([k, k], [0, 0.5], color=col, ls=':', lw=1)
        ax.text(99 if k == 2 else 99, y, t, fontsize=7.5, ha='right', color=col if k == 2 else '#5a8f5c')
    ax.axhline(0.5, color=GR, ls='--', lw=0.8); ax.set_ylim(0, 1.1); ax.set_xlim(-3, 100)
    clean(ax, '[ligando] (µM)', 'fracción unida'); ax.set_yticks([0, 0.5, 1]); ax.set_yticklabels(['0', '0,5', '1'])
cases = [
 dict(title='1 · Lo que mides', draw=a, ims=[('a_bsa', BS, 'sin ligando'), ('a_bsa_eup', EU, 'con ligando (verde)')], cap='al principio baja mucho; luego casi no:\nya no quedan proteínas libres'),
 dict(title='2 · La K$_D$', draw=b, ims=[('a_bsa', BS, 'ninguna unida'), ('a_bsa_eup', EU, 'unida')], cap='la K$_D$ es la concentración de ligando\na la que la mitad de las proteínas lo tienen'),
 dict(title='3 · Comparar dos ligandos', draw=c, ims=[], cap='menor K$_D$ = basta menos ligando\npara llegar a la mitad = más afín'),
]
figure(cases[:2], CR, f'{O}/c3_union_casos1.jpg')
cases[2]['cap'] = 'menor K$_D$ = basta menos ligando para\nllegar a la mitad = más afín (se une más fuerte)'
figure(cases[2:], CR, f'{O}/c3_union_casos2.jpg')
