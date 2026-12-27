"""Recopilatorio de las preguntas de desarrollo de los Temas 1-22, sin repetidas.

Si una pregunta sale en dos temas, se queda solo en el tema posterior (QUITAR lista las del tema anterior).
Fuentes: fuentes/Preguntas_T1-15.txt (temas 1-15) y fuentes/T16..T22_preguntas.txt.
Uso: python3 desarrollo.py  → escribe fuentes/Desarrollo_T1-22.txt
"""
import re
from pathlib import Path

FUENTES = Path(__file__).resolve().parent.parent / "fuentes"

# (sección del documento T1-15, número) → tema posterior donde se queda
# Las del tema anterior se quedan solo con el título y una nota que dice dónde está resuelta.
QUITAR = {
    "1.1": ("T19", "1.1"),    # Propiedades esenciales de la respuesta adaptativa
    "3.5": ("T17", "1.1"),    # GALT
    "4.2": ("T18", "1.1"),    # PRR y PAMP
    "5.2": ("T22", "1.1"),    # Vías de la apoptosis
    "6.2": ("11", "11.5"),    # Las tres señales de las APC (Temas 14 y 15)
    "9.5": ("T21", "1.1"),    # Inhibidores del complemento
    "10.2": ("T16", "1.3"),   # CD40L en la activación del B
    "10.5": ("T18", "2.3"),   # Inflamasoma
    "11.7": ("T22", "1.1"),   # Vías de la apoptosis
}
QUITAR_POST = {("T17", "2.2"): ("T22", "2.1"),
               ("T06", "1.5"): ("7", "7.4"),     # Desarrollo del B → Tema 8
               ("T06", "1.6"): ("T16", "1.1")}   # TD y TI → Tema 16   # Tolerancia oral y Treg → Treg del Tema 22

TITULOS = {
    "T16": "TEMA 16 · GENERACIÓN DE LINFOCITOS B EFECTORES",
    "T17": "TEMA 17 · SISTEMA INMUNE ASOCIADO A MUCOSAS",
    "T18": "TEMA 18 · RESPUESTA INNATA Y RESPUESTA INFLAMATORIA",
    "T19": "TEMA 19 · INMUNIDAD ADAPTATIVA, MEMORIA Y VACUNAS",
    "T20": "TEMA 20 · INMUNIDAD FRENTE A LAS INFECCIONES",
    "T21": "TEMA 21 · REGULACIÓN POR MOLÉCULAS",
    "T22": "TEMA 22 · REGULACIÓN POR CÉLULAS Y SISTEMAS",
}


# Dibujo 3D de cada pregunta resuelta que no lo tenía (fuentes/fig_*).
_D = "inmunologia/herramientas/fuentes/"
DIBUJOS = {
    ("T1-15", "1.2"): "fig_T18/01_lineas", ("T1-15", "1.3"): "fig_T16/01_vision_general",
    ("T1-15", "2.1"): "fig_DES/pdc", ("T1-15", "2.2"): "fig_DES/mieloide", ("T1-15", "2.3"): "fig_DES/linfocitos",
    ("T1-15", "3.1"): "fig_DES/timo", ("T1-15", "3.2"): "fig_DES/bazo", ("T1-15", "3.3"): "fig_DES/ganglio",
    ("T1-15", "3.4"): "fig_DES/medula",
    ("T1-15", "4.1"): "fig_DES/macrofagos", ("T1-15", "4.3"): "fig_T18/03_prr", ("T1-15", "4.4"): "fig_T18/02_fagocitosis",
    ("T1-15", "5.1"): "fig_DES/ilc", ("T1-15", "5.3"): "fig_T20/09_nk_paradoja", ("T1-15", "5.4"): "fig_DES/nk_subpob",
    ("T06", "1.1"): "fig_DES/bcr", ("T06", "1.2"): "fig_DES/hapteno", ("T06", "1.3"): "fig_DES/avidez",
    ("T06", "1.4"): "fig_DES/isotipos",
    ("T1-15", "6.1"): "fig_DES/tcr", ("T1-15", "6.3"): "fig_DES/sinapsis", ("T1-15", "6.4"): "fig_DES/receptores",
    ("T1-15", "7.1"): "fig_DES/vdj", ("T1-15", "7.2"): "fig_DES/diversidad", ("T1-15", "7.3"): "fig_T16/09_cambio_isotipo",
    ("T1-15", "7.4"): "fig_DES/desarrollo_b", ("T1-15", "7.5"): "fig_DES/vdj", ("T1-15", "7.6"): "fig_T22/01_tolerancia",
    ("T1-15", "8.1"): "fig_DES/cruzada", ("T1-15", "8.2"): "fig_DES/via_mhc1", ("T1-15", "8.3"): "fig_DES/via_mhc2",
    ("T1-15", "8.4"): "fig_DES/mhc_estructura",
    ("T1-15", "9.1"): "fig_T21/04_terminal", ("T1-15", "9.2"): "fig_DES/complemento_vias",
    ("T1-15", "9.3"): "fig_DES/complemento_vias", ("T1-15", "9.4"): "fig_DES/complemento_vias",
    ("T1-15", "10.1"): "fig_DES/citocinas_macro", ("T1-15", "10.3"): "fig_DES/jak_stat",
    ("T1-15", "10.4"): "fig_DES/propiedades", ("T1-15", "10.6"): "fig_T18/06_inflamacion", ("T1-15", "10.7"): "fig_DES/il2r",
    ("T1-15", "11.1"): "fig_T20/04_intracelulares", ("T1-15", "11.2"): "fig_T19/01_viaje",
    ("T1-15", "11.3"): "fig_T19/03_citotoxicidad", ("T1-15", "11.4"): "fig_T19/04_agotamiento",
    ("T1-15", "11.5"): "fig_T19/02_senales", ("T1-15", "11.6"): "fig_T20/06_helmintos", ("T1-15", "11.8"): "fig_T17/05_homing",
}


ANCHO = {("T1-15", "11.8"): 10, ("T1-15", "6.1"): 13}
SIN_ESQUEMA = {("T1-15", "10.7"), ("T1-15", "9.4")}   # el dibujo 3D ya enseña lo mismo y el esquema dejaba una página casi vacía


def con_dibujo(clave, cuerpo):
    if clave in SIN_ESQUEMA:
        k = next(i for i, c in enumerate(cuerpo) if c.startswith("N: Esquema para dibujar"))
        cuerpo = cuerpo[:k] + cuerpo[k + 2:]
    if clave not in DIBUJOS:
        return cuerpo
    img = f"IMG: {_D}{DIBUJOS[clave]}.png | | {ANCHO.get(clave, 15)}"
    k = next((i for i, c in enumerate(cuerpo) if c.startswith("N: Esquema para dibujar")), len(cuerpo))
    return cuerpo[:k] + [img] + cuerpo[k:]


def cortas():
    """Versiones cortas de las preguntas de los temas 1-15 (fuentes/Cortas_T1-15.txt)."""
    d, k = {}, None
    for l in (FUENTES / "Cortas_T1-15.txt").read_text(encoding="utf-8").split("\n"):
        if l.startswith("H2: "):
            k = l[4:].strip(); d[k] = []
        elif k and l.startswith("P: "):
            d[k].append(l)
    return d


def acortar(cuerpo, nuevas):
    k = next(i for i, c in enumerate(cuerpo) if c.startswith("P:"))
    resto = [c for c in cuerpo if not c.startswith("P:")]
    resto = [("N: Respuesta corta (unas 170 palabras)."
              if c.startswith("N: Respuesta sacada") else c) for c in resto]
    return resto[:k] + nuevas + resto[k:]


def limpiar(l):
    l = l.replace("tus apuntes", "los apuntes").replace("⚠️ ", "").replace("⚠️", "")
    return l


def bloques(lineas):
    """Parte una lista de líneas en preguntas: [(numero, titulo, [lineas del cuerpo])]."""
    out, cur = [], None
    for l in lineas:
        m = re.match(r"^H2: (\d+\.\d+) (.*)", l)
        if m:
            cur = [m.group(1), m.group(2), []]
            out.append(cur)
        elif l.startswith("H1:"):
            cur = None
        elif cur is not None and l.strip():
            cur[2].append(limpiar(l))
    return out


def temas_1_15():
    L = (FUENTES / "Preguntas_T1-15.txt").read_text(encoding="utf-8").split("\n")
    temas = []
    i = 0
    while i < len(L):
        m = re.match(r"^H1: (\d+)\. (.*)", L[i])
        if m and "SOLUCIONES" not in L[i]:
            sec, tit = m.group(1), re.sub(r"\s*\((?:profesor|Prof)[^)]*\)", "", m.group(2))
            a = L.index(f"H2: {sec}.A Preguntas de desarrollo", i)
            b = L.index(f"H2: {sec}.B Emparejamiento", a)
            qs = []
            for q in bloques(L[a + 1:b]):
                q.append(("T1-15", q[0]))
                if q[0] in QUITAR:
                    q.append(QUITAR[q[0]])
                qs.append(q)
            temas.append((tit, qs))
            i = b
        i += 1
    return temas


def tema_suelto(t, fichero, titulo):
    L = (FUENTES / fichero).read_text(encoding="utf-8").split("\n")
    fin = next((k for k, l in enumerate(L) if l.startswith("H1:") and "EMPAREJAMIENTO" in l), len(L))
    qs = []
    for q in bloques(L[:fin]):
        q.append((t, q[0]))
        if (t, q[0]) in QUITAR_POST:
            q.append(QUITAR_POST[(t, q[0])])
        elif not any(x.startswith("X:") for x in q[2]):
            q[2].insert(0, "X: Pregunta probable (de práctica).")
        qs.append(q)
    return (titulo, qs)


def temas_16_22():
    return [tema_suelto(t, f"{t}_preguntas.txt", TITULOS[t]) for t in TITULOS]


def _viejo_16_22():
    temas = []
    for t in TITULOS:
        L = (FUENTES / f"{t}_preguntas.txt").read_text(encoding="utf-8").split("\n")
        fin = next(k for k, l in enumerate(L) if l.startswith("H1:") and "EMPAREJAMIENTO" in l)
        qs = []
        for q in bloques(L[:fin]):
            q.append((t, q[0]))
            if (t, q[0]) in QUITAR_POST:
                q.append(QUITAR_POST[(t, q[0])])
            elif not any(x.startswith("X:") for x in q[2]):
                q[2].insert(0, "X: Pregunta probable (de práctica).")
            qs.append(q)
        temas.append((TITULOS[t], qs))
    return temas


def main():
    t115 = temas_1_15()
    t6 = tema_suelto("T06", "T06_desarrollo.txt", "TEMA 6 · RECEPTOR BCR, ANTICUERPOS Y ANTÍGENOS")
    temas = t115[:5] + [t6] + t115[5:] + temas_16_22()
    out = ["CFG: sin_saltos, indice_h1",
           "# Generado por herramientas/preguntas/desarrollo.py: no editar a mano.",
           "T: PREGUNTAS DE DESARROLLO · TEMAS 1 A 22",
           "N: Las preguntas repetidas se resuelven solo en el tema posterior."]
    # número que tendrá cada pregunta en el documento
    numero, tema_de = {}, {}
    for k, (tit, qs) in enumerate(temas, 1):
        for j, q in enumerate(qs, 1):
            src, n = q[3]
            numero[(src, n)] = f"{k}.{j}"
            tema_de[(src, n)] = tit.split(" · ")[0].capitalize().replace("Temas", "Temas").replace(" y ", " y ")
            if src == "T1-15":
                numero[(n.split(".")[0], n)] = f"{k}.{j}"
                tema_de[(n.split(".")[0], n)] = tema_de[(src, n)]
    total, cor = 0, cortas()
    for k, (tit, qs) in enumerate(temas, 1):
        out += ["", f"H1: {k}. {tit}"]
        for j, q in enumerate(qs, 1):
            titulo, cuerpo = q[1], q[2]
            out.append(f"H2: {k}.{j} {titulo}")
            if len(q) > 4:
                dest = q[4]
                xs = [c for c in cuerpo if c.startswith("X:")]
                out += xs
                art = "los" if tema_de[dest].startswith("Temas") else "el"
                out.append(f"N: Esta pregunta se repite en {art} {tema_de[dest]} (pregunta {numero[dest]}): "
                           "está resuelta allí, en su versión más completa.")
                continue
            if f"{k}.{j}" in cor:
                cuerpo = acortar(cuerpo, cor.pop(f"{k}.{j}"))
            elif k <= 12:
                raise SystemExit(f"falta la versión corta de {k}.{j}")
            out += con_dibujo(q[3], cuerpo)
            total += 1
    assert not cor, f"versiones cortas sin pregunta: {list(cor)}"
    (FUENTES / "Desarrollo_T1-22.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(total, "preguntas resueltas")
    for k, (tit, qs) in enumerate(temas, 1):
        print(k, tit, "·", len(qs))


if __name__ == "__main__":
    main()
