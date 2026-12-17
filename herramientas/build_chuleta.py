"""Chuleta de 10 minutos del 2.º parcial (Temas 7-11): qué ves en el enunciado → qué haces.
Fuente: herramientas/chuleta/chuleta.md · Salida: repasos/Chuleta_10_minutos.pdf
Uso: python herramientas/build_chuleta.py
"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import repaso_comun as RC
RC.construir(os.path.join(H, 'chuleta', 'chuleta.md'), '', {}, 'chu',
             os.path.join(os.path.dirname(H), 'repasos', 'Chuleta_10_minutos.pdf'), 'Chuleta de 10 minutos')
