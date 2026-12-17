"""Simulacro del 2.º parcial (Temas 7-11) con el formato del profesor + soluciones enteras.
Fuentes: herramientas/simulacro/examen.md y soluciones.md
Salida: simulacro/Simulacro_2parcial.pdf y simulacro/Simulacro_2parcial_soluciones.pdf
Uso: python herramientas/build_simulacro.py
"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import repaso_comun as RC
OUT = os.path.join(os.path.dirname(H), 'simulacro')
for md, pdf, tit in [('examen.md', 'Simulacro_2parcial.pdf', 'Simulacro del 2.º parcial'),
                     ('soluciones.md', 'Simulacro_2parcial_soluciones.pdf', 'Simulacro del 2.º parcial · Soluciones')]:
    RC.construir(os.path.join(H, 'simulacro', md), '', {}, 'sim', os.path.join(OUT, pdf), tit)
