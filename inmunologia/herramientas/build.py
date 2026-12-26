"""Monta los apuntes de Inmunología con la plantilla de Javier (INMUNO T1.docx) y los exporta a PDF.

Uso:  python3 build.py fuente.txt "salida.docx" [--pdf]

Marcas de línea en la fuente (una por línea; las líneas en blanco se ignoran):
  T:   título del tema
  H1:  apartado numerado ("1. TÍTULO"); si termina en " IMP", el IMP sale en rojo
  H2:  subapartado ("1.1 Título"); también admite " IMP" al final
  P:   párrafo
  B:   viñeta ●          B2: viñeta de segundo nivel
  X:   línea de examen en rojo ("📝 Ha caído en: …")
  OPC: lista de opciones de un emparejamiento (texto normal, se mantiene con la tabla)
  N:   nota en cursiva gris (aclaraciones tipo "completado: no está en las diapositivas")
  IMG: ruta | pie de figura | ancho_cm (opcional, por defecto 15)
  PB:  salto de página
  TAB: celda izquierda | celda derecha   (filas seguidas forman una tabla de dos columnas)
  TABH: cabecera izquierda | cabecera derecha   (antes de una tabla; si no, "Columna A | Columna B")
  CFG: opciones separadas por comas: sin_saltos (los H1 no empiezan página), indice_h1 (índice solo con H1)
Dentro del texto: **negrita**.

Maquetación "cuadriculada" (petición de Javier, 2026-12-26): índice automático con páginas al principio
(se rellena en una segunda pasada al exportar a PDF), cada H1 empieza en página nueva, los párrafos no se
parten entre páginas y cada figura va pegada a su pie, con un alto máximo para que quepa entera.
"""
import re
import subprocess
import sys
import copy
from pathlib import Path

import docx
from PIL import Image as _PILImage
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

PLANTILLA = Path(__file__).resolve().parent.parent / "plantilla" / "INMUNO T1.docx"
ROJO = RGBColor(0xE0, 0x10, 0x10)
GRIS = RGBColor(0x66, 0x66, 0x66)
ALTO_MAX_FIG_CM = 10.5


def _limpio(texto):
    t = texto.replace("**", "").strip()
    return t[:-4] if t.endswith(" IMP") else t


def entero(p):
    """El párrafo no se parte entre dos páginas."""
    p.paragraph_format.keep_together = True
    p.paragraph_format.widow_control = True
    return p


def indice(doc, entradas, paginas):
    """Índice de contenidos: H1 en negrita, H2 sangrados, con puntos guía y número de página."""
    from docx.enum.text import WD_TAB_ALIGNMENT, WD_TAB_LEADER
    p = doc.add_paragraph(style="Heading 1")
    runs(p, "ÍNDICE")
    for nivel, texto in entradas:
        q = doc.add_paragraph(style="normal")
        pf = q.paragraph_format
        pf.space_before = Pt(4 if nivel == 1 else 0)
        pf.space_after = Pt(0)
        pf.line_spacing = 1.0
        pf.left_indent = Cm(0 if nivel == 1 else 0.7)
        pf.tab_stops.add_tab_stop(Cm(16), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
        corto = texto if len(texto) <= 88 else texto[:85].rsplit(" ", 1)[0] + "…"
        runs(q, ("**" + corto + "**") if nivel == 1 else corto, size=10.5 if nivel == 1 else 10)
        r = q.add_run("\t" + str(paginas.get(texto, "")))
        r.font.size = Pt(10)
    doc.add_page_break()


def runs(par, texto, color=None, italic=False, size=None):
    for i, trozo in enumerate(re.split(r"\*\*", texto)):
        if not trozo:
            continue
        r = par.add_run(trozo)
        r.bold = bool(i % 2) or None
        if color is not None:
            r.font.color.rgb = color
        if italic:
            r.italic = True
        if size:
            r.font.size = Pt(size)


def con_imp(par, texto):
    imp = texto.rstrip().endswith(" IMP")
    if imp:
        texto = texto.rstrip()[:-4]
    runs(par, texto)
    if imp:
        r = par.add_run(" IMP")
        r.font.color.rgb = ROJO
        r.bold = True


def viñeta(doc, texto, nivel):
    p = doc.add_paragraph(style="normal")
    pPr = p._p.get_or_add_pPr()
    numPr = OxmlElement("w:numPr")
    ilvl = OxmlElement("w:ilvl"); ilvl.set(qn("w:val"), str(nivel))
    numId = OxmlElement("w:numId"); numId.set(qn("w:val"), "1")
    numPr.append(ilvl); numPr.append(numId)
    pPr.insert(0, numPr)
    sp = OxmlElement("w:spacing"); sp.set(qn("w:before"), "60"); sp.set(qn("w:after"), "0")
    pPr.append(sp)
    ind = OxmlElement("w:ind"); ind.set(qn("w:left"), str(720 + 360 * nivel)); ind.set(qn("w:hanging"), "360")
    pPr.append(ind)
    runs(p, texto)


def _borde(celda, color="9AA6C8"):
    tcPr = celda._tc.get_or_add_tcPr()
    bordes = OxmlElement("w:tcBorders")
    for lado in ("top", "left", "bottom", "right"):
        b = OxmlElement(f"w:{lado}"); b.set(qn("w:val"), "single"); b.set(qn("w:sz"), "4"); b.set(qn("w:color"), color)
        bordes.append(b)
    tcPr.append(bordes)


def _fondo(celda, color):
    tcPr = celda._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), color)
    tcPr.append(sh)


def construir(fuente, salida, paginas=None):
    doc = docx.Document(str(PLANTILLA))
    lineas_fuente = Path(fuente).read_text(encoding="utf-8").splitlines()
    cfg = set()
    for l in lineas_fuente:
        if l.startswith("CFG:"):
            cfg |= {x.strip() for x in l[4:].split(",")}
    entradas = []
    for l in lineas_fuente:
        m_, _, t_ = l.partition(":")
        if m_ in ("H1", "H2") and not l.startswith("#") and not (m_ == "H2" and "indice_h1" in cfg):
            entradas.append((1 if m_ == "H1" else 2, _limpio(t_)))
    con_indice = len(entradas) > 3
    indice_puesto = False
    primer_h1 = True
    body = doc.element.body
    for el in list(body):
        if el.tag != qn("w:sectPr"):
            body.remove(el)
    tabla = None
    cabecera = ("Columna A", "Columna B")
    for linea in lineas_fuente:
        if not linea.strip() or linea.startswith("#"):
            continue
        marca, _, texto = linea.partition(":")
        texto = texto.strip()
        if marca == "H1" and con_indice and not indice_puesto:
            if tabla is not None:
                doc.add_paragraph(style="normal"); tabla = None
            indice(doc, entradas, paginas or {})
            indice_puesto = True
            primer_h1 = True
        if marca == "CFG":
            continue
        if marca == "TABH":
            iz, _, de = texto.partition("|"); cabecera = (iz.strip(), de.strip()); continue
        if marca != "TAB":
            if tabla is not None:
                doc.add_paragraph(style="normal")
            tabla = None
        if marca == "TAB":
            izq, _, der = texto.partition("|")
            if tabla is None:
                tabla = doc.add_table(rows=0, cols=2)
                tabla.autofit = False
                fila_cab = tabla.add_row()
                trPr = fila_cab._tr.get_or_add_trPr()
                th = OxmlElement("w:tblHeader"); th.set(qn("w:val"), "true"); trPr.append(th)
                cs = OxmlElement("w:cantSplit"); cs.set(qn("w:val"), "true"); trPr.append(cs)
                cab = fila_cab.cells
                for c, t in zip(cab, cabecera):
                    c.width = Cm(8)
                    _borde(c); _fondo(c, "DFE6FB")
                    pp = c.paragraphs[0]; runs(pp, "**" + t + "**", size=10)
                cabecera = ("Columna A", "Columna B")
            fila_obj = tabla.add_row()
            cs = OxmlElement("w:cantSplit"); cs.set(qn("w:val"), "true"); fila_obj._tr.get_or_add_trPr().append(cs)
            fila = fila_obj.cells
            for c, t in zip(fila, (izq.strip(), der.strip())):
                c.width = Cm(8)
                _borde(c)
                pp = c.paragraphs[0]
                pf = pp.paragraph_format; pf.space_before = Pt(3); pf.space_after = Pt(3)
                runs(pp, t, size=10)
        elif marca == "T":
            runs(doc.add_paragraph(style="Title"), texto)
        elif marca == "H1":
            p = doc.add_paragraph(style="Heading 1")
            p.paragraph_format.keep_with_next = True
            if not primer_h1 and "sin_saltos" not in cfg:
                p.paragraph_format.page_break_before = True
            primer_h1 = False
            con_imp(p, texto)
        elif marca == "H2":
            p = doc.add_paragraph(style="Heading 2"); p.paragraph_format.keep_with_next = True
            con_imp(p, texto)
            for r in p.runs:
                if r.text != " IMP":
                    r.font.color.rgb = RGBColor(0x09, 0x09, 0xB9)
        elif marca == "P":
            runs(entero(doc.add_paragraph(style="normal")), texto)
        elif marca == "B":
            viñeta(doc, texto, 0)
        elif marca == "B2":
            viñeta(doc, texto, 1)
        elif marca == "X":
            p = entero(doc.add_paragraph(style="normal")); p.paragraph_format.keep_with_next = True
            runs(p, "📝 " + texto, color=ROJO)
        elif marca == "N":
            p = entero(doc.add_paragraph(style="normal")); p.paragraph_format.keep_with_next = True
            runs(p, texto, color=GRIS, italic=True, size=9)
        elif marca == "OPC":
            p = doc.add_paragraph(style="normal"); p.paragraph_format.keep_with_next = True
            runs(p, texto, size=10)
        elif marca == "IMG":
            partes = [s.strip() for s in texto.split("|")]
            ancho = float(partes[2]) if len(partes) > 2 and partes[2] else 15
            with _PILImage.open(partes[0]) as im_:
                rel = im_.height / im_.width
            ancho = min(ancho, ALTO_MAX_FIG_CM / rel)
            p = entero(doc.add_paragraph(style="normal"))
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(6)
            p.add_run().add_picture(partes[0], width=Cm(ancho))
            if len(partes) > 1 and partes[1]:
                p.paragraph_format.keep_with_next = True
                c = entero(doc.add_paragraph(style="normal"))
                c.alignment = WD_ALIGN_PARAGRAPH.CENTER
                runs(c, partes[1], color=GRIS, italic=True, size=9)
        elif marca == "PB":
            doc.add_page_break()
        else:
            raise SystemExit(f"Marca desconocida: {linea[:60]}")
    doc.save(salida)


def a_pdf(salida):
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir",
                    str(Path(salida).resolve().parent), salida], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return Path(salida).with_suffix(".pdf")


def paginas_de(pdf, fuente):
    """Página en la que aparece cada H1/H2 (saltando el propio índice)."""
    import pymupdf as fitz
    entradas = []
    for l in Path(fuente).read_text(encoding="utf-8").splitlines():
        m_, _, t_ = l.partition(":")
        if m_ in ("H1", "H2") and not l.startswith("#"):
            entradas.append(_limpio(t_))
    doc = fitz.open(str(pdf))
    textos = [" ".join(pg.get_text().split()) for pg in doc]
    fin_indice = -1
    for i, t in enumerate(textos):
        if "ÍNDICE" in t:
            fin_indice = i
            while fin_indice + 1 < len(textos) and "........" in textos[fin_indice + 1]:
                fin_indice += 1
            break
    out, desde = {}, fin_indice + 1
    for e in entradas:
        clave = " ".join(e.split())[:40]
        for i in range(desde, len(textos)):
            if clave in textos[i]:
                out[e] = i + 1
                desde = i
                break
    return out


if __name__ == "__main__":
    fuente, salida = sys.argv[1], sys.argv[2]
    construir(fuente, salida)
    if "--pdf" in sys.argv:
        pdf = a_pdf(salida)
        pags = paginas_de(pdf, fuente)
        if pags:
            construir(fuente, salida, pags)
            a_pdf(salida)
