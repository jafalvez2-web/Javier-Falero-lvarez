"""Repaso de ácido-base (Tema 10). Ahora se monta como los demás repasos:
los ejercicios se copian tal cual de los Planteamientos del Tema 10 con [[INCLUIR P10-…]].
Uso: python herramientas/build_repaso_t10.py   (= python herramientas/build_repaso.py 10)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv = [sys.argv[0], '10']
import build_repaso
build_repaso.main()
