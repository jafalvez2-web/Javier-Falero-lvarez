"""Solubilidad en 5 ejercicios (Tema 11): teoría desde cero de cada tipo + un ejercicio entero de cada tipo.
Fuente: herramientas/solub5/solub5.md. La teoría se copia de fuentes_md/tema11_planteamientos con
@@SECCION archivo|desde|hasta@@ y los ejercicios con [[INCLUIR P11-…]].
Salida: tema11/apuntes/Solubilidad_5_ejercicios.pdf
Uso: python herramientas/build_solub5.py
"""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import repaso_comun as RC, build_repaso, labspecs_t11, importlib.util

SRC = os.path.join(H, 'fuentes_md', 'tema11_planteamientos')


def seccion(m):
    f, desde, hasta = m.group(1).split('|')
    t = open(os.path.join(SRC, f), encoding='utf-8').read()
    i = t.index(desde)
    j = t.index(hasta, i + len(desde))
    return t[i:j].strip()


def main():
    md = open(os.path.join(H, 'solub5', 'solub5.md'), encoding='utf-8').read()
    md = re.sub(r'@@SECCION (.+?)@@', seccion, md)
    tmp = os.path.join(H, 'solub5', '_montado.md')
    open(tmp, 'w', encoding='utf-8').write(md)
    for k, f in labspecs_t11.D.items():
        p = os.path.join(H, 'img', f't11_{k}.svg')
        if not os.path.exists(p):
            open(p, 'w', encoding='utf-8').write(f())
    spec = importlib.util.spec_from_file_location('figs_t11', os.path.join(H, 'repaso_t11', 'figs.py'))
    figs = importlib.util.module_from_spec(spec); spec.loader.exec_module(figs)
    pdf = os.path.join(os.path.dirname(H), 'tema11', 'apuntes', 'Solubilidad_5_ejercicios.pdf')
    RC.construir(tmp, build_repaso.texto_tema(11), figs.FIGS, 'rep11', pdf, 'Solubilidad en 5 ejercicios')


if __name__ == '__main__':
    main()
