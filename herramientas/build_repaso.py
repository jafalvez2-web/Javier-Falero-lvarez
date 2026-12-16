"""Repaso de un tema (esquema de tipos + ejercicios que cubren todos los tipos + resumen).

Uso: python herramientas/build_repaso.py 9      (también 7, 8, 10, 11; el 10 sale como Repaso_acido_base.pdf)
Fuente: herramientas/repaso_tN/repaso.md + figs.py · los ejercicios se copian de los
Planteamientos del tema con [[INCLUIR P9-1]] (ver repaso_comun.py).
Salida: temaN/apuntes/Repaso_TemaN.pdf
"""
import glob, importlib.util, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import repaso_comun as RC

TITULOS = {7: 'Repaso del Tema 7 · Reacciones químicas', 8: 'Repaso del Tema 8 · Disoluciones',
           9: 'Repaso del Tema 9 · Equilibrio químico', 10: 'Repaso de ácido-base', 11: 'Repaso del Tema 11 · Solubilidad'}


def texto_tema(n):
    if n == 7:
        import build_t7_planteamientos as M
        sys.path.insert(0, os.path.join(H, 'repaso_t7'))
        import ajustes_extra          # ajustes paso a paso dentro de los ejercicios que los daban hechos
        return ajustes_extra.aplica(M.texto())
    src = os.path.join(H, 'fuentes_md', f'tema{n}_planteamientos')
    text = '\n\n'.join(open(p, encoding='utf-8').read().strip() for p in sorted(glob.glob(os.path.join(src, '*.md'))))
    if n == 9:
        import build_t9_planteamientos as M
        for k in (2, 3, 4):
            text = text.replace(f'@@SEM4_A{k}@@', M.sem4(k))
    if n == 8:
        import build_t8_planteamientos as M
        text = text.replace('@@SEM4_A1@@', M.sem4_a1())
    return text


def main():
    n = int(sys.argv[1])
    d = os.path.join(H, f'repaso_t{n}')
    spec = importlib.util.spec_from_file_location(f'figs_t{n}', os.path.join(d, 'figs.py'))
    figs = importlib.util.module_from_spec(spec); spec.loader.exec_module(figs)
    # dibujos de los planteamientos (las películas de cada problema)
    lab = importlib.import_module(f'labspecs_t{n}') if n != 7 else None
    for k, f in getattr(lab, 'D', {}).items():
        p = os.path.join(H, 'img', f't{n}_{k}.svg')
        if not os.path.exists(p):
            open(p, 'w', encoding='utf-8').write(f())
    es_ec = (lambda x: '→' in x and ('+' in x or 'agua)' in x)) if n == 9 else None
    if n == 7:
        import build_t7_planteamientos as M
        es_ec = M._es_ec
    pdf = os.path.join(os.path.dirname(H), f'tema{n}', 'apuntes', 'Repaso_acido_base.pdf' if n == 10 else f'Repaso_Tema{n}.pdf')
    RC.construir(os.path.join(d, 'repaso.md'), texto_tema(n), figs.FIGS, 'rep' if n == 10 else f'rep{n}', pdf, TITULOS[n], es_ec)


if __name__ == '__main__':
    main()
