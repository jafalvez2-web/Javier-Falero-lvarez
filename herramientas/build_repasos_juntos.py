"""Junta todos los repasos del último día en un solo PDF, con portada, índice y marcadores.
Salida: repasos/Repasos_todos_los_temas.pdf
Uso: python herramientas/build_repasos_juntos.py   (antes, genera cada repaso con su build)
"""
import os, pymupdf
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORDEN = [  # en orden de temas
    ('Tema 7 · Reacciones químicas', 'tema7/apuntes/Repaso_Tema7.pdf'),
    ('Tema 8 · Disoluciones', 'tema8/apuntes/Repaso_Tema8.pdf'),
    ('Tema 9 · Equilibrio químico', 'tema9/apuntes/Repaso_Tema9.pdf'),
    ('Tema 10 · Ácido-base', 'tema10/apuntes/Repaso_acido_base.pdf'),
    ('Tema 11 · Solubilidad', 'tema11/apuntes/Repaso_Tema11.pdf'),
]
OUT = os.path.join(R, 'repasos', 'Repasos_todos_los_temas.pdf')


def main():
    docs = [(t, pymupdf.open(os.path.join(R, p))) for t, p in ORDEN]
    W, H = docs[0][1][0].rect.width, docs[0][1][0].rect.height
    out = pymupdf.open()
    pg = out.new_page(width=W, height=H)
    ini, n = [], 2
    for t, d in docs:
        ini.append(n); n += d.page_count
    filas = ''.join(f'<tr><td><b>{t}</b></td><td style="text-align:right">página {p}</td></tr>' for (t, _), p in zip(docs, ini))
    html = f'''<div style="font-family:sans-serif;color:#222">
<h1 style="color:#6a1b9a;font-size:30px;margin:0 0 6px">Repasos del 2.º parcial</h1>
<p style="font-size:14px;margin:0 0 18px">Química General · todos los repasos del último día en un solo documento</p>
<p style="font-size:13px">Están en <b>orden de temas</b>: 7, 8, 9, 10 y 11.</p>
<p style="font-size:13px">Cada repaso trae: el <b>esquema</b> de los tipos con un ejemplo con números en cada caja, cómo <b>reconocer</b> el tipo en el enunciado, las <b>trampas</b>, un <b>ejercicio de cada tipo</b> resuelto paso a paso y un <b>resumen de una página</b> al final.</p>
<table style="font-size:15px;width:100%;margin-top:14px;border-collapse:collapse">{filas}</table>
<p style="font-size:12px;color:#555;margin-top:18px">Usa los marcadores del lector de PDF para saltar a cada tema. Los números de abajo de cada página son los del repaso de ese tema.</p>
</div>'''
    pg.insert_htmlbox(pymupdf.Rect(60, 70, W - 60, H - 60), html)
    toc = [[1, 'Portada e índice', 1]]
    for (t, d), p in zip(docs, ini):
        out.insert_pdf(d)
        toc.append([1, t, p])
    out.set_toc(toc)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    out.save(OUT, garbage=3, deflate=True)
    print(OUT, out.page_count, 'páginas', ini)


if __name__ == '__main__':
    main()
