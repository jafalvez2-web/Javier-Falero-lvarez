"""Monta las preguntas de los Temas 1-10 (un módulo por tema: tN.py) y las une con las de los Temas 11-15.

Cada módulo define:
  SEC   número de sección en el documento (1..8)
  TIT   título del H1
  DEV   texto con marcas de build.py (preguntas de desarrollo ya numeradas SEC.1, SEC.2…)
  EX    emparejamientos: ("m", título, [(A, B)...], [B que sobran]) o ("r", título, [opciones], [(A, índice)...])
  TEST  lista de (enunciado, [5 opciones], índice correcto, explicación)
Uso: python3 montar.py  → escribe fuentes/Preguntas_T1-15.txt
"""
import importlib, random, re, sys
from pathlib import Path
AQUI = Path(__file__).resolve().parent
FUENTES = AQUI.parent / "fuentes"
L = "abcdefghijklmnopqrstuvwxyz"

def empar(sec, first, EX, seed):
    random.seed(seed)
    lines, sols = [], []
    for n, ex in enumerate(EX, start=first):
        num = f"{sec}.{n}"
        if ex[0] == "m":
            _, tit, pairs, extra = ex
            opts = [b for _, b in pairs] + extra
            random.shuffle(opts)
            lines += [f"H2: {num} {tit}",
                      f"N: {len(pairs)} elementos y {len(opts)} opciones: sobran {len(extra)}. Cada opción se usa una sola vez.",
                      "TABH: Columna A | Columna B"]
            for i in range(max(len(pairs), len(opts))):
                a = f"**{i+1}.** {pairs[i][0]}" if i < len(pairs) else ""
                b = f"**{L[i]})** {opts[i]}" if i < len(opts) else ""
                lines.append(f"TAB: {a} | {b}")
            s = " · ".join(f"{i+1}-{L[opts.index(b)]}" for i, (_, b) in enumerate(pairs))
            sob = ", ".join(L[opts.index(e)] for e in extra)
            sols.append(f"P: **{num} {tit}:** {s}. Sobran: {sob}.")
        else:
            _, tit, opts, items = ex
            lines += [f"H2: {num} {tit}", "N: Cada opción puede usarse una vez, varias veces o ninguna.",
                      "OPC: **Opciones:** " + " · ".join(f"**{L[i]})** {o}" for i, o in enumerate(opts)) + ".",
                      "TABH: Enunciado | Opción (escribe la letra)"]
            lines += [f"TAB: **{i+1}.** {a} | " for i, (a, _) in enumerate(items)]
            sols.append(f"P: **{num} {tit}:** " + " · ".join(f"{i+1}-{L[k]}" for i, (_, k) in enumerate(items)) + ".")
        lines.append("")
    return lines, sols

def test(TEST, seed):
    random.seed(seed)
    out = []
    for i, (q, ops, ok, why) in enumerate(TEST, 1):
        orden = list(range(5)); random.shuffle(orden)
        txt = " ".join(f"{L[j]}) {ops[k]}" + ("" if ops[k].endswith((".", "?")) else ".") for j, k in enumerate(orden))
        out.append(f"P: **{i}. {q}** {txt}")
        out.append(f"B: **Respuesta: {L[orden.index(ok)]}.** {why}")
    return out

def seccion(mod):
    m = importlib.import_module(mod)
    ndev = len(re.findall(rf"^H2: {m.SEC}\.\d+ ", m.DEV, re.M))
    out = [f"H1: {m.SEC}. {m.TIT}", f"H2: {m.SEC}.A Preguntas de desarrollo", m.DEV.strip(), "",
           f"H2: {m.SEC}.B Emparejamiento",
           "N: Ejercicios con el nivel de un examen de 2 puntos: descripciones indirectas en vez de nombres, opciones que sobran y opciones que se repiten. Las soluciones están al final del documento.", ""]
    ej, sols = empar(m.SEC, ndev + 1, m.EX, m.SEC)
    out += ej
    out += [f"H2: {m.SEC}.C Tipo test", "N: Preguntas de práctica sacadas de tus apuntes. Respuesta y explicación debajo de cada una."]
    out += test(m.TEST, 100 + m.SEC)
    out += ["PB:"]
    return out, sols

if __name__ == "__main__":
    sys.path.insert(0, str(AQUI))
    mods = sorted(p.stem for p in AQUI.glob("t*.py"))
    mods.sort(key=lambda s: importlib.import_module(s).SEC)
    cuerpo, sols = [], []
    for mod in mods:
        o, s = seccion(mod); cuerpo += o; sols += s
    # Temas 11-15: se renumeran sus secciones 1, 2, 3 → 9, 10, 11
    viejo = (FUENTES / "Preguntas_T11-15.txt").read_text(encoding="utf-8").split("\n")
    ini = next(i for i, l in enumerate(viejo) if l.startswith("H1: 1."))
    fin = viejo.index("H1: SOLUCIONES DE LOS EJERCICIOS DE EMPAREJAMIENTO")
    def ren(l):
        l = re.sub(r"^(H1: )([123])\. ", lambda m: m.group(1) + str(int(m.group(2)) + 8) + ". ", l)
        return re.sub(r"^(H2: |P: \*\*)([123])\.(?=[0-9A-C])", lambda m: m.group(1) + str(int(m.group(2)) + 8) + ".", l)
    cuerpo += [ren(l) for l in viejo[ini:fin]]
    sols += [ren(l) for l in viejo[fin + 1:] if l.strip()]
    cab = ["# Fuente de \"INMUNO Preguntas Temas 1-15.pdf\". Generado por herramientas/preguntas/montar.py: no editar a mano.",
           "T: PREGUNTAS DE INMUNOLOGÍA · TEMAS 1 A 15",
           "N: Todas las preguntas ordenadas por tema: desarrollo (respuestas de 300-350 palabras sacadas de tus apuntes), emparejamiento y tipo test. Las marcadas \"Ha caído en\" son de exámenes anteriores (E19 = enero 2019, F21 = febrero 2021, DES/PT1/PT2 = recopilaciones de preguntas); las demás son de práctica. El Tema 6 no está porque no tengo sus apuntes.",
           "H2: Índice: preguntas de desarrollo de cada tema", "TABH: Tema | Preguntas de desarrollo"]
    tema, devs, en_dev = None, [], False
    def vuelca():
        if tema: cab.append(f"TAB: **{tema}** | " + " · ".join(devs))
    for l in "\n".join(cuerpo).split("\n"):
        if l.startswith("H1: "):
            vuelca(); tema, devs, en_dev = l[4:].split(" (")[0], [], False
        elif re.match(r"H2: \d+\.A ", l): en_dev = True
        elif re.match(r"H2: \d+\.B ", l): en_dev = False
        elif en_dev and re.match(r"H2: \d+\.\d+ ", l):
            devs.append(l[4:].split(" (")[0] if len(l) > 90 else l[4:])
    vuelca()
    cab.append("PB:")
    fin_ = ["H1: SOLUCIONES DE LOS EJERCICIOS DE EMPAREJAMIENTO"] + sols
    (FUENTES / "Preguntas_T1-15.txt").write_text("\n".join(cab + cuerpo + fin_) + "\n", encoding="utf-8")
    print("ok", len(cuerpo))
