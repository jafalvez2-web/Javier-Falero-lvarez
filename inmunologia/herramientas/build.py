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
import os, sys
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
ALTO_MAX_FIG_CM = 10.0


def _limpio(texto):
    t = texto.replace("**", "").strip()
    return t[:-4] if t.endswith(" IMP") else t


def entero(p):
    """El párrafo nunca se parte entre dos páginas."""
    p.paragraph_format.widow_control = True
    p.paragraph_format.keep_together = True
    return p


def entera(p):
    """Este párrafo (figura, pie) no se parte entre dos páginas."""
    p.paragraph_format.keep_together = True
    return entero(p)


AZUL_IDX = RGBColor(0x09, 0x09, 0xB9)


def portada(doc):
    """Bajo el título: curso, autor y grado, como en los apuntes de EMM."""
    for t, color, tam, sp in (("2.º CURSO / PRIMER CUATRIMESTRE", RGBColor(0x33, 0x33, 0x33), 15, 2),
                              ("JAVIER FALERO ÁLVAREZ", GRIS, 10, 18),
                              ("GRADO EN BIOQUÍMICA · INMUNOLOGÍA", AZUL_IDX, 10, 0)):
        q = doc.add_paragraph(style="normal")
        q.paragraph_format.space_before = Pt(sp)
        q.paragraph_format.space_after = Pt(0)
        r = q.add_run(t); r.font.size = Pt(tam); r.font.color.rgb = color
    q = doc.add_paragraph(style="normal")
    q.paragraph_format.space_after = Pt(18)
    pPr = q._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr"); b = OxmlElement("w:bottom")
    b.set(qn("w:val"), "single"); b.set(qn("w:sz"), "12"); b.set(qn("w:color"), "9AA6C8")
    bdr.append(b); pPr.append(bdr)


def indice(doc, entradas, paginas):
    """Índice de contenidos (solo apartados principales), numerado y con su página, en la portada."""
    from docx.enum.text import WD_TAB_ALIGNMENT, WD_TAB_LEADER
    p = doc.add_paragraph(style="Heading 2")
    r = p.add_run("Índice"); r.font.color.rgb = AZUL_IDX; r.font.size = Pt(16)
    p.paragraph_format.space_after = Pt(8)
    for nivel, texto in entradas:
        q = doc.add_paragraph(style="normal")
        pf = q.paragraph_format
        pf.space_before = Pt(5)
        pf.space_after = Pt(0)
        pf.line_spacing = 1.0
        pf.tab_stops.add_tab_stop(Cm(0.9))
        pf.tab_stops.add_tab_stop(Cm(16), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
        corto = texto.split(":")[0].split(" (")[0]
        m = re.match(r"(\d+)\.\s*(.*)", corto)
        num, nombre = (m.group(1), m.group(2)) if m else ("", corto)
        nombre = nombre[:1] + nombre[1:].lower() if nombre.isupper() else nombre
        for sig in ("ADCC", "IgM", "IgG", "IgE", "IgA", "TFH", "B", "T", "CD40", "MHC"):
            nombre = re.sub(r"\b" + sig.lower() + r"\b", sig, nombre)
        r = q.add_run(num); r.bold = True; r.font.color.rgb = AZUL_IDX; r.font.size = Pt(11)
        r = q.add_run("\t" + nombre); r.font.size = Pt(11)
        r = q.add_run("\t" + str(paginas.get(texto, ""))); r.bold = True; r.font.size = Pt(11)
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


def construir(fuente, salida, paginas=None, mover=None, escala=None, saltos=None):
    saltos = saltos or set()
    mover = mover or {}
    escala = escala or {}
    n_img = -1
    pendientes = []  # [contador, linea]
    doc = docx.Document(str(PLANTILLA))
    lineas_fuente = Path(fuente).read_text(encoding="utf-8").splitlines()
    cfg = set()
    for l in lineas_fuente:
        if l.startswith("CFG:"):
            cfg |= {x.strip() for x in l[4:].split(",")}
    entradas = []
    for l in lineas_fuente:
        m_, _, t_ = l.partition(":")
        if m_ in ("H1", "H2") and not l.startswith("#") and m_ == "H1":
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
    cola = list(lineas_fuente)
    while cola or pendientes:
        if not cola:
            cola = [l for _, l in pendientes]
            pendientes = []
        linea = cola.pop(0)
        if not linea.strip() or linea.startswith("#"):
            continue
        marca, _, texto = linea.partition(":")
        texto = texto.strip()
        if marca == "IMG" and not linea.startswith("IMG!"):
            n_img += 1
            if mover.get(n_img, 0) > 0:
                pendientes.append([mover[n_img], f"IMG!{n_img}" + linea[3:]])
                continue
        k_img = n_img
        if marca.startswith("IMG!"):
            k_img = int(marca[4:])
            marca = "IMG"
        if marca == "IMG":
            factor_img = escala.get(k_img, 1.0)
        if pendientes and marca in ("H1", "H2", "PB", "T"):
            cola[:0] = [linea]
            cola[:0] = [l for _, l in pendientes]
            pendientes = []
            continue
        if marca == "H1" and con_indice and not indice_puesto:
            if tabla is not None:
                doc.add_paragraph(style="normal"); tabla = None
            indice(doc, entradas, paginas or {})
            indice_puesto = True
            primer_h1 = True
        if marca == "CFG":
            continue
        if marca == "TABH":
            cabecera = tuple(t.strip() for t in texto.split("|")); continue
        if marca != "TAB":
            if tabla is not None:
                doc.add_paragraph(style="normal")
            tabla = None
        if marca == "TAB":
            celdas = [t.strip() for t in texto.split("|")]
            if tabla is None:
                ncol = max(2, len(cabecera))
                ancho_c = Cm(16 / ncol)
                tabla = doc.add_table(rows=0, cols=ncol)
                tabla.autofit = False
                fila_cab = tabla.add_row()
                trPr = fila_cab._tr.get_or_add_trPr()
                th = OxmlElement("w:tblHeader"); th.set(qn("w:val"), "true"); trPr.append(th)
                cs = OxmlElement("w:cantSplit"); cs.set(qn("w:val"), "true"); trPr.append(cs)
                cab = fila_cab.cells
                for c, t in zip(cab, cabecera):
                    c.width = ancho_c
                    _borde(c); _fondo(c, "DFE6FB")
                    pp = c.paragraphs[0]; runs(pp, "**" + t + "**", size=10)
                cabecera = ("Columna A", "Columna B")
            fila_obj = tabla.add_row()
            cs = OxmlElement("w:cantSplit"); cs.set(qn("w:val"), "true"); fila_obj._tr.get_or_add_trPr().append(cs)
            fila = fila_obj.cells
            celdas += [""] * (len(fila) - len(celdas))
            for c, t in zip(fila, celdas):
                c.width = ancho_c
                _borde(c)
                pp = c.paragraphs[0]
                pf = pp.paragraph_format; pf.space_before = Pt(3); pf.space_after = Pt(3)
                runs(pp, t, size=10)
        elif marca == "T":
            runs(doc.add_paragraph(style="Title"), texto)
            if con_indice:
                portada(doc)
        elif marca == "H1":
            p = doc.add_paragraph(style="Heading 1")
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.space_before = Pt(26)
            if (not primer_h1 and "saltos_h1" in cfg) or _limpio(texto) in saltos:
                p.paragraph_format.page_break_before = True
            primer_h1 = False
            con_imp(p, texto)
        elif marca == "H2":
            p = doc.add_paragraph(style="Heading 2"); p.paragraph_format.keep_with_next = True
            p.paragraph_format.space_before = Pt(18)
            if _limpio(texto) in saltos:
                p.paragraph_format.page_break_before = True
            con_imp(p, texto)
            for r in p.runs:
                if r.text != " IMP":
                    r.font.color.rgb = RGBColor(0x09, 0x09, 0xB9)
        elif marca == "P":
            p = entero(doc.add_paragraph(style="normal"))
            if texto.startswith("**En sencillo"):
                p.paragraph_format.keep_with_next = True
            runs(p, texto)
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
            ancho = min(ancho, ALTO_MAX_FIG_CM / rel) * factor_img
            p = entera(doc.add_paragraph(style="normal"))
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(6)
            p.add_run().add_picture(partes[0], width=Cm(ancho))
            if len(partes) > 1 and partes[1]:
                p.paragraph_format.keep_with_next = True
                c = entera(doc.add_paragraph(style="normal"))
                c.alignment = WD_ALIGN_PARAGRAPH.CENTER
                runs(c, partes[1], color=GRIS, italic=True, size=9)
        elif marca == "PB":
            doc.add_page_break()
        else:
            raise SystemExit(f"Marca desconocida: {linea[:60]}")
        if pendientes and marca in ("P", "B", "B2"):
            for pd in pendientes:
                pd[0] -= 1
            listos = [l for c_, l in pendientes if c_ <= 0]
            pendientes = [pd for pd in pendientes if pd[0] > 0]
            cola[:0] = listos
    doc.save(salida)


def _bloques_enteros(doc):
    """Cada subapartado (desde su título H2 hasta el siguiente título) va entero en la misma página:
    todos sus párrafos quedan pegados al siguiente, salvo el último. Si un subapartado es más largo que
    una página, LibreOffice lo parte igualmente."""
    body = doc.element.body
    bloque = []

    def cerrar():
        pars = [e for e in bloque if e.tag == qn("w:p")]
        for e in pars[:-1]:
            pPr = e.get_or_add_pPr()
            if pPr.find(qn("w:keepNext")) is None:
                pPr.insert(0, OxmlElement("w:keepNext"))
        bloque.clear()

    for el in list(body):
        estilo = None
        if el.tag == qn("w:p") and el.pPr is not None and el.pPr.pStyle is not None:
            estilo = el.pPr.pStyle.val
        es_tit = estilo is not None and any(k in estilo.lower().replace(" ", "") for k in ("heading1", "heading2", "título1", "título2", "titulo1", "titulo2"))
        if es_tit and "1" in estilo:
            cerrar()
            continue  # el H1 ya lleva keep_with_next
        if es_tit:
            cerrar()
        if el.tag == qn("w:tbl"):
            cerrar()
            continue
        bloque.append(el)
    cerrar()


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
        if m_ == "H1" and not l.startswith("#"):
            entradas.append(_limpio(t_))
    doc = fitz.open(str(pdf))
    textos = [" ".join(pg.get_text().split()) for pg in doc]
    out, desde = {}, 0
    for e in entradas:
        clave = " ".join(e.split())[:40]
        for i in range(desde, len(textos)):
            t = textos[i]
            if "Índice" in t or "ÍNDICE" in t:  # salta las líneas del índice (las que llevan puntos guía)
                t = re.sub(r"[^.]*\.{6,}\s*\d*", " ", t)
            if clave in t:
                out[e] = i + 1
                desde = i
                break
    return out


def huecos(pdf):
    """Páginas que acaban con un hueco grande porque la figura siguiente no cabía.
    Devuelve los índices (orden en el PDF) de esas figuras."""
    import pymupdf
    doc = pymupdf.open(str(pdf))
    culpables, n = [], 0
    info = []
    for pg in doc:
        h = pg.rect.height
        bl = [b for b in pg.get_text("dict")["blocks"] if h * 0.07 < b["bbox"][1] < h * 0.9]
        imgs = sorted([b for b in bl if b["type"] == 1], key=lambda b: b["bbox"][1])
        info.append((h, bl, imgs, n))
        n += len(imgs)
    for i in range(len(info) - 1):
        h, bl, _, _ = info[i]
        h2, bl2, imgs2, n2 = info[i + 1]
        if not bl or not bl2:
            continue
        fondo = max(b["bbox"][3] for b in bl)
        primero = min(bl2, key=lambda b: b["bbox"][1])
        if (h * 0.88 - fondo) > h * 0.12 and primero["type"] == 1:
            culpables.append(n2)
    return culpables


def cortes(pdf, fuente, saltos, escala=None, prohibidos=()):
    escala = escala or {}
    """Busca el primer subapartado que queda partido entre dos páginas y que cabría entero en una.
    Si moverlo a la página siguiente deja como mucho un tercio de página en blanco, devuelve el título
    ante el que hay que poner el salto (el H1 si el subapartado es el primero de su apartado)."""
    import pymupdf
    tit = []
    previo = None
    imgs_de, actual, n_i = {}, None, -1
    for l in Path(fuente).read_text(encoding="utf-8").splitlines():
        m_, _, t_ = l.partition(":")
        if l.startswith("#"):
            continue
        if m_ in ("H1", "H2"):
            tit.append((m_, _limpio(t_), previo))
            previo = m_
            actual = _limpio(t_) if m_ == "H2" else None
        elif m_ == "IMG":
            n_i += 1
            if actual:
                imgs_de.setdefault(actual, []).append(n_i)
    doc = pymupdf.open(str(pdf))
    h = doc[0].rect.height
    arriba, abajo = h * 0.085, h * 0.885
    cuerpo = abajo - arriba
    pos, pg0 = [], 0
    for m_, t_, pr in tit:
        clave = " ".join(t_.split())[:28]
        hallado = None
        for i in range(pg0, len(doc)):
            for r in doc[i].search_for(clave):
                txt = " ".join(doc[i].get_text(clip=pymupdf.Rect(0, r.y0 - 2, doc[i].rect.width, r.y1 + 2)).split())
                if "...." in txt:
                    continue
                if i > pg0 or not pos or r.y0 > pos[-1][3] - 1:
                    hallado = (i, r.y0)
                    break
            if hallado:
                break
        if not hallado:
            pos.append((m_, t_, pr, pos[-1][3] if pos else 0, pos[-1][4] if pos else 0)); continue
        pos.append((m_, t_, pr, hallado[0], hallado[1]))
        pg0 = hallado[0]
    pos = [(m_, t_, pr, p_, y_) for (m_, t_, pr, p_, y_) in pos]
    # fin del documento
    ult = len(doc) - 1
    fin_y = max([b["bbox"][3] for b in doc[ult].get_text("dict")["blocks"] if b["bbox"][3] < abajo] or [arriba])
    # saltos que ya no hacen falta (el texto de antes cambió) y dejan más de un tercio en blanco
    for k, (m_, t_, pr, p_, y_) in enumerate(pos):
        if t_ in saltos and p_ > 0:
            prev = [b["bbox"][3] for b in doc[p_ - 1].get_text("dict")["blocks"] if arriba < b["bbox"][3] < abajo]
            if prev and abajo - max(prev) > cuerpo * 0.36:
                return ("quitar", t_)
    for k, (m_, t_, pr, p_, y_) in enumerate(pos):
        if m_ != "H2" or t_ in saltos:
            continue
        p2, y2 = (pos[k + 1][3], pos[k + 1][4]) if k + 1 < len(pos) else (ult, fin_y)
        if p2 <= p_ or (p2 == p_ + 1 and y2 - arriba < h * 0.03):
            continue  # entero en su página
        libre = abajo - y_          # lo que ocupa en la primera página
        sobra = y2 - arriba          # lo que se va a la siguiente
        cabe = p2 == p_ + 1 and libre + sobra <= cuerpo * 0.97
        con_h1 = k > 0 and pos[k - 1][0] == "H1" and pos[k - 1][3] == p_
        antes = pos[k - 1][1] if con_h1 else t_
        hueco = abajo - (pos[k - 1][4] if con_h1 else y_)   # lo que quedaría en blanco
        if hueco <= cuerpo * 0.35 and (cabe or p2 > p_ + 1) and antes not in prohibidos:
            return ("salto", antes)          # pasa entero a la página siguiente: hueco de menos de media página
        imgs = imgs_de.get(t_, [])
        if cabe and imgs and min(escala.get(i, 1.0) for i in imgs) > 0.9:
            return ("escala", imgs)          # encoge su dibujo para que quepa entero donde está
    return None


if __name__ == "__main__":
    fuente, salida = sys.argv[1], sys.argv[2]
    construir(fuente, salida)
    if "--pdf" in sys.argv:
        pdf = a_pdf(salida)
        pags = paginas_de(pdf, fuente)
        mover, escala, vistos = {}, {}, {}
        for _ in range(10):  # la figura que no cabe deja pasar delante el texto; si sigue sin caber, se encoge
            construir(fuente, salida, pags, mover, escala)
            pdf = a_pdf(salida)
            malos = huecos(pdf)
            if not malos:
                break
            for k in malos:
                vistos[k] = vistos.get(k, 0) + 1
                if vistos[k] <= 2:
                    mover[k] = mover.get(k, 0) + 1
                else:
                    escala[k] = max(0.82, escala.get(k, 1.0) * 0.9)
            pags = paginas_de(pdf, fuente) or pags
        saltos, prohibidos = set(), set()
        for _ in range(int(os.environ.get("BUILD_ITER_CORTES", 40))):  # ningún subapartado partido si cabe entero en una página
            r = cortes(pdf, fuente, saltos, escala, prohibidos)
            if not r:
                break
            if r[0] == "salto":
                saltos.add(r[1])
            elif r[0] == "quitar":
                saltos.discard(r[1]); prohibidos.add(r[1])
            else:
                for i in r[1]:
                    escala[i] = escala.get(i, 1.0) * 0.86
            construir(fuente, salida, pags, mover, escala, saltos)
            pdf = a_pdf(salida)
        pags2 = paginas_de(pdf, fuente)
        if pags2 != pags:
            construir(fuente, salida, pags2, mover, escala, saltos)
            a_pdf(salida)
