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
           "N: Solo las preguntas de desarrollo, resueltas con los apuntes. Las repetidas se resuelven en el "
           "tema posterior; en el anterior queda el título con una nota."]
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
    total = 0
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
            out += cuerpo
            total += 1
    (FUENTES / "Desarrollo_T1-22.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(total, "preguntas resueltas")
    for k, (tit, qs) in enumerate(temas, 1):
        print(k, tit, "·", len(qs))


if __name__ == "__main__":
    main()
