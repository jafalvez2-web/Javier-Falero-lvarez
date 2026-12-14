"""Química General · Tema 10 · Tipo B: tampones hechos (P10-10 a P10-22), todos resueltos uno a uno.
Fuente: tema10/Tema10_Planteamientos.pdf (= herramientas/fuentes_md/tema10_planteamientos/30_problemas_B.md). Todos los números salen de ahí."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
def B(t, **k): d = {"texto": t}; d.update(k); return d
def ov(id, x, y, t, c="naranja", **k):
    d = {"id": id, "tipo": "ovalo", "x": x, "y": y, "w": min(250, max(60, 10 * len(t) + 22)), "h": 34, "color": c, "texto": t, "tam": 13}; d.update(k); return d
def ion(id, x, y, t, c="gris", **k): d = {"id": id, "tipo": "ion", "x": x, "y": y, "texto": t, "color": c}; d.update(k); return d
def nota(id, x, y, t, c="gris", **k): d = {"id": id, "tipo": "nota", "x": x, "y": y, "texto": t, "color": c}; d.update(k); return d
def pz(titulo, lineas, beats, **k): d = {"tipo": "pizarra", "titulo": titulo, "lineas": lineas, "beats": beats}; d.update(k); return d
def R(t): return {"t": t, "tipo": "res"}
def P(t): return {"t": t, "tipo": "peq"}

E = []
E.append({"tipo": "portada", "etiqueta": "Química General · Tema 10 · Tipo B", "titulo": "Tampones hechos",
          "subtitulo": "Un ácido débil y su base conjugada en el mismo vaso · P10-10 a P10-22",
          "beats": [B("Vamos con el tipo B de tu documento: los tampones hechos. En el vaso hay un ácido débil y su base conjugada a la vez."),
                    B("Primero entendemos qué es un tampón en el laboratorio, y después resolvemos los trece problemas de examen, uno a uno.", muestra="sub")]})

# ================= TEORÍA =================
tam = []
for k, (x, y) in enumerate([(520, 400), (640, 450), (560, 500)]):
    tam += [ov(f"ha{k}", x, y, "CH₃COOH", "naranja", w=92, h=28, tam=11)]
for k, (x, y) in enumerate([(680, 390), (520, 460), (660, 510)]):
    tam += [ov(f"a{k}", x, y, "CH₃COO⁻", "verde", w=92, h=28, tam=11)]
E.append({"tipo": "mecanismo", "tema": "Tema 10 · Tipo B", "titulo": "Qué es un tampón: un portero en cada puerta", "apartado": "Paso 0 · Qué es un tampón, con palabras normales",
    "membrana": None, "camara": {"x": 600, "y": 320, "z": 1.05},
    "actores": [{"id": "v", "tipo": "vaso", "x": 600, "y": 430, "w": 300, "h": 260, "nivel": .75, "liquido": "#fff0d9", "nombre": "Acético + acetato", "fijo": True, "lado_etq": "abajo"},
                {"id": "ph", "tipo": "phmetro", "x": 330, "y": 150, "ph": 4.74, "nombre": "pH-metro", "fijo": True, "cable": 130, "sondaX": 200, "lado_etq": "izq"}] + tam + [
                ion("h3o", 600, 120, "H₃O⁺", o=0), ion("oh", 600, 120, "OH⁻", o=0),
                ov("nuevoHA", 680, 390, "CH₃COOH", "naranja", w=92, h=28, tam=11, o=0), ov("nuevoA", 560, 500, "CH₃COO⁻", "verde", w=92, h=28, tam=11, o=0),
                nota("n1", 950, 330, "A⁻ + H₃O⁺ → HA", "rojo", o=0, tam=24), nota("n2", 950, 400, "HA + OH⁻ → A⁻ + H₂O", "azul", o=0, tam=24)],
    "beats": [B("Un tampón es una disolución que aguanta su pH: le echas un poco de ácido o de base, y casi no cambia. La sangre es un tampón: por eso no te pasa nada si comes algo ácido."),
              B("¿Cómo se consigue? Teniendo en el vaso a la vez un ácido débil, como el acético, que puede dar H más, y su base conjugada, el acetato, que puede cogerlo. Es como tener un portero en cada puerta.", efecto=[{"en": "ha1", "radio": 40}, {"en": "a0", "radio": 40, "retraso": .6}]),
              B("Si entra ácido, el acetato se lo come y se convierte en acético.", mueve={"h3o": {"o": 1, "x": 680, "y": 390, "dur": 1.8}, "a0": {"o": 0, "retraso": 1.8}, "nuevoHA": {"o": 1, "retraso": 1.8}, "h3o@": {}, "n1": {"o": 1, "retraso": 1.8}, "ph": {"ph": 4.70, "dur": 1.5, "retraso": 1.8}},
                camara={"x": 640, "y": 400, "z": 1.5}),
              B("Si entra base, el acético se la come y se convierte en acetato.", mueve={"h3o": {"o": 0}, "oh": {"o": 1, "x": 560, "y": 500, "dur": 1.8}, "ha2": {"o": 0, "retraso": 1.8}, "nuevoA": {"o": 1, "retraso": 1.8}, "n2": {"o": 1, "retraso": 1.8}, "ph": {"ph": 4.74, "dur": 1.5, "retraso": 1.8}},
                camara={"x": 600, "y": 430, "z": 1.5}),
              B("Lo que echas desaparece, y el pH casi no se mueve. Y ojo: el acético y el acetato no reaccionan entre sí. Son del mismo equipo, uno con la pelota y otro sin ella, así que conviven: lo que echo es lo que hay.", mueve={"oh": {"o": 0}}, camara={"x": 600, "y": 320, "z": 1.05})]})
del E[-1]["beats"][2]["mueve"]["h3o@"]

E.append(pz("Henderson-Hasselbalch: el pH lo da el cociente", [
    {"t": "Ka = [A⁻]·[H₃O⁺] / [HA]  →  despejo y hago −log"},
    R("pH = pKa + log ( base / ácido )"),
    {"t": "mitad y mitad → pH = pKa · doble de base → pKa + 0,30 · diez veces → pKa + 1"},
    {"t": "Truco: mismo vaso, mismo volumen → uso los mmol", "nota": "mmol = M · mL"},
    {"t": "P10-15: 24,4 mmol acetato / 9,0 mmol acético = 2,71 → pH = 4,76 + log 2,71 = 5,19"}],
    [B("¿Y cómo se calcula el pH? Con la Ka de siempre: despejo el H tres O más y le hago menos logaritmo.", muestra=0, apartado="Paso 2 · El pH lo da el cociente: Henderson-Hasselbalch"),
     B("Sale la ecuación de Henderson-Hasselbalch: el pH es el pKa más el logaritmo de base entre ácido. No es nada nuevo: es la Ka escrita con logaritmos.", muestra=1),
     B("Si hay mitad y mitad, el pH es el pKa. Si hay el doble de base, el pKa más cero coma treinta. Y si hay diez veces más, el pKa más uno, que es el límite del tampón.", muestra=2),
     B("Y el truco: como el ácido y la base están en el mismo vaso, con el mismo volumen, en el cociente el volumen se va. Así que puedo poner directamente milimoles, que son molaridad por mililitros.", muestra=3),
     B("Por ejemplo, en el problema diez quince: veinticuatro coma cuatro milimoles de acetato entre nueve de acético da dos coma setenta y uno, y el pH, cinco coma diecinueve. Sin calcular ninguna concentración.", muestra=4)]))

E.append({"tipo": "tabla", "titulo": "¿Qué pKa uso? El del par que tengo en el vaso", "apartado": "Paso 3 · ¿Qué pKa uso? El del par que tengo en el vaso",
          "columnas": ["En el vaso hay", "pKa que uso"],
          "filas": [["Ácido débil HA + A⁻ (acético/acetato)", "**su pKa**"], ["Base débil B + BH⁺ (NH₃/NH₄⁺, aminas)", "**14 − pKb** (la base va arriba)"],
                    ["H₃PO₄ + H₂PO₄⁻", "**pKa1** = 2,15"], ["H₂PO₄⁻ + HPO₄²⁻", "**pKa2** = 7,20"], ["HPO₄²⁻ + PO₄³⁻", "**pKa3** = 12,38"]],
          "beats": [B("Muy importante: el pKa que uso es el del par que tengo en el vaso. Con un ácido débil y su sal, su pKa.", muestra=0),
                    B("Con una base débil y su sal, como amoníaco y cloruro de amonio, uso catorce menos el pKb. Y la base va arriba del logaritmo.", muestra=1),
                    B("Y con un ácido de varios H, como el fosfórico, miro qué dos especies tengo. Fosfórico y dihidrogenofosfato: pKa uno.", muestra=2),
                    B("Dihidrogenofosfato e hidrogenofosfato: pKa dos.", muestra=3),
                    B("E hidrogenofosfato y fosfato: pKa tres.", muestra=4)]})

E.append(pz("Al revés: quiero un pH, ¿qué cociente necesito?", [
    R("base / ácido = 10^{pH − pKa}"),
    {"t": "pH 7,00 con H₂PO₄⁻/HPO₄²⁻ (pKa 7,20): 10^{−0,20} = 0,63"},
    {"t": "Volúmenes: c₂·V₂ / (c₁·V₁) = 10^{pH − pKa}  y  V₁ + V₂ = V"},
    P("Las especies raras: meto el H₃O⁺ en la Ka de al lado · Intervalo: pKa ± 1 · Capacidad: cuánto aguanta")],
    [B("Y muchas veces el problema va al revés: me dan el pH y me piden cuánto mezclar. Despejo: el cociente base entre ácido es diez elevado a pH menos pKa.", muestra=0, apartado="Paso 4 · Al revés: quiero un pH, ¿qué cociente necesito?"),
     B("Por ejemplo, para pH siete con fosfato de pKa siete coma veinte: diez a la menos cero coma veinte, cero coma sesenta y tres.", muestra=1),
     B("Y si piden volúmenes, son dos ecuaciones: la del cociente y la de que los volúmenes suman el total.", muestra=2),
     B("Y tres ideas más que salen en los problemas: las especies raras se sacan metiendo el H tres O más en la Ka de al lado; el tampón funciona entre el pKa menos uno y el pKa más uno; y la capacidad es cuánto aguanta.", muestra=3, apartado="Paso 6 · Por qué el pH casi no se mueve, y hasta cuándo")]))

E.append({"tipo": "pasos", "titulo": "La receta del Tipo B", "apartado": "La historia, momento a momento",
          "pasos": [{"titulo": "Lo que echo", "texto": "Cada disolución a **mmol** (M · mL). ¿Cuál es el ácido? La que tiene **un H más**."},
                    {"titulo": "Lo que reacciona", "texto": "**Nada**: son el mismo par. Solo si añaden HCl o NaOH, ese **sí** reacciona entero."},
                    {"titulo": "Lo que queda", "texto": "Un tampón → **pH = pKa + log(n_base/n_ácido)** con el pKa **del par**."}],
          "beats": [B("Y la receta del tipo B. Lo que echo: cada disolución a milimoles, y miro cuál es el ácido, que es la que tiene un H más.", muestra=0),
                    B("Lo que reacciona: nada, porque son el mismo par. Solo si después echan ácido clorhídrico o sosa, ese sí reacciona entero.", muestra=1),
                    B("Y lo que queda es un tampón: Henderson-Hasselbalch con el pKa del par. Y ahora, a por los problemas.", muestra=2)]})

# ================= PROBLEMAS =================
def lab(pid, titulo, A, Bb, mez, extra=None, beats_txt=None, solo=False):
    """Laboratorio genérico: vaso A y vaso B (con su pH), se vierten en el vaso de la mezcla (pH-metro); opcional: bureta con HCl/NaOH."""
    act = [{"id": "vm", "tipo": "vaso", "x": 600, "y": 450, "w": 270, "h": 240, "nivel": 0.05 if not solo else .7, "liquido": "#fff0d9", "liquido2": mez.get("color2", "#fff0d9"),
            "nombre": mez["nombre"], "fijo": True, "lado_etq": "abajo"},
           {"id": "ph", "tipo": "phmetro", "x": 380, "y": 165, "ph": mez.get("ph0", 7.0), "nombre": "pH-metro", "fijo": True, "cable": 140, "sondaX": 170, "lado_etq": "izq"},
           ov("ma", 600, 470, mez["acido"], "naranja", o=0, tam=12), ov("mb", 600, 530, mez["base"], "verde", o=0, tam=12)]
    if not solo:
        act += [{"id": "va", "tipo": "vaso", "x": 170, "y": 360, "w": 170, "h": 190, "nivel": .7, "liquido": "#ffe4c7", "nombre": A["nombre"], "lado_etq": "abajo"},
                {"id": "vb", "tipo": "vaso", "x": 1030, "y": 360, "w": 170, "h": 190, "nivel": .7, "liquido": "#dff3e4", "nombre": Bb["nombre"], "lado_etq": "abajo"},
                nota("pa", 170, 230, A.get("ph", ""), "rojo", o=0, tam=24), nota("pb", 1030, 230, Bb.get("ph", ""), "azul", o=0, tam=24)]
    if extra:
        act += [{"id": "bu", "tipo": "bureta", "x": 820, "y": 160, "h": 240, "nivel": .9, "gota": 0, "caida": 210, "nombre": extra["nombre"], "fijo": True, "liquido": extra.get("color", "#cfe2ff"), "o": 0, "lado_etq": "der"},
                nota("ex", 960, 650, extra.get("nota", ""), "morado", o=0)]
    bt = beats_txt
    beats = []
    if not solo:
        beats += [B(bt[0], efecto=[{"en": "va", "radio": 60}], mueve={"pa": {"o": 1, "retraso": 1.5}}, camara={"x": 300, "y": 330, "z": 1.4}),
                  B(bt[1], efecto=[{"en": "vb", "radio": 60}], mueve={"pb": {"o": 1, "retraso": 1.5}}, camara={"x": 900, "y": 330, "z": 1.4}),
                  B(bt[2], mueve={"va": {"x": 430, "y": 270, "rot": 65, "dur": 1.2}, "vb": {"x": 770, "y": 270, "rot": -65, "dur": 1.2},
                                  "vm": {"nivel": .72, "dur": 2.4, "retraso": 1}, "ma": {"o": 1, "retraso": 2}, "mb": {"o": 1, "retraso": 2.3}, "ph": {"ph": mez["ph"], "dur": 2.5, "retraso": 2}},
                    camara={"x": 600, "y": 330, "z": 1.05})]
        beats.append(B(bt[3], mueve={"va": {"x": 170, "y": 360, "rot": 0, "o": .35}, "vb": {"x": 1030, "y": 360, "rot": 0, "o": .35}}))
    else:
        beats += [B(bt[0], mueve={"ma": {"o": 1, "retraso": .5}, "mb": {"o": 1, "retraso": .8}, "ph": {"ph": mez["ph"], "dur": 2.5, "retraso": 1}})]
    if extra:
        beats.append(B(bt[4 if not solo else 1], mueve={"bu": {"o": 1, "gota": 1, "dur": .5}, "ph": {"ph": extra["ph"], "dur": 4, "retraso": 1}, "bu@": {}, "vm": {"tinte": 1, "dur": 3}, "ex": {"o": 1, "retraso": 3}},
                       camara={"x": 700, "y": 350, "z": 1.25}))
        beats[-1]["mueve"].pop("bu@")
        beats.append(B(bt[5 if not solo else 2], mueve={"bu": {"gota": 0, "nivel": .6}}, camara={"x": 600, "y": 320, "z": 1}))
    return {"tipo": "mecanismo", "titulo": titulo, "apartado": pid, "membrana": None, "camara": {"x": 600, "y": 320, "z": 1}, "actores": act, "beats": beats}

# ---- P10-10 ----
E.append(lab("P10-10 · NaHCO₃ + Na₂CO₃", "P10-10: bicarbonato, carbonato y su mezcla",
    {"nombre": "150,0 mL NaHCO₃ 0,250 M", "ph": "pH 8,34"}, {"nombre": "100,0 mL Na₂CO₃ 0,300 M", "ph": "pH 11,90"},
    {"nombre": "Mezcla (250 mL)", "acido": "37,5 mmol HCO₃⁻", "base": "30,0 mmol CO₃²⁻", "ph": 10.23},
    beats_txt=["Empezamos. Problema diez diez, de octubre de dos mil veinticuatro. Primer vaso: ciento cincuenta mililitros de bicarbonato sódico cero coma doscientos cincuenta molar. El bicarbonato solo es un anfótero: su pH es la media de los dos pKa, seis coma treinta y cinco y diez coma treinta y tres: ocho coma treinta y cuatro.",
               "Segundo vaso: cien mililitros de carbonato sódico cero coma trescientos. El carbonato solo es una base: su Kb sale de la Ka dos, y como cien Kb no es mucho menor que la concentración, va con segundo grado. pOH dos coma diez, pH once coma noventa.",
               "Y ahora los mezclo. Bicarbonato y carbonato son vecinos del mismo par, el del segundo H: no reaccionan, conviven. Es un tampón.",
               "En milimoles: treinta y siete coma cinco de bicarbonato, que es el ácido, y treinta de carbonato, la base. Con el pKa dos."]))
E.append(pz("P10-10: las cuentas", [
    {"t": "NaHCO₃ (anfótero): pH = (6,35 + 10,33)/2 = 8,34"},
    {"t": "Na₂CO₃: Kb = Kw/Ka2 = 2,14·10⁻⁴ → 2.º grado → [OH⁻] = 7,90·10⁻³ → pH 11,90"},
    {"t": "mmol: 150,0 · 0,250 = 37,5 HCO₃⁻ · 100,0 · 0,300 = 30,0 CO₃²⁻"},
    R("pH mezcla = 10,33 + log(30,0 / 37,5) = 10,23"),
    P("HCO₃⁻ solo = anfótero · CO₃²⁻ solo = base (Kw/Ka2) · juntos = tampón con pKa2")],
    [B("Las cuentas. El bicarbonato, por la fórmula del anfótero: ocho coma treinta y cuatro.", muestra=0),
     B("El carbonato: Kb de diez a la menos tres coma sesenta y siete, segundo grado, y once coma noventa.", muestra=1),
     B("La mezcla: treinta y siete coma cinco y treinta milimoles.", muestra=2),
     B("Henderson-Hasselbalch con el pKa dos: diez coma veintitrés. Un poco menos que el pKa, porque hay algo más de ácido que de base.", muestra=3),
     B("Lo que tienes que llevarte: antes de usar un pKa, pregúntate qué par tienes en el vaso.", muestra=4)]))

# ---- P10-11 ----
E.append(lab("P10-11 · El mismo tampón fosfato por dos caminos", "P10-11: fosfato por dos caminos",
    {"nombre": "100 mL NaH₂PO₄ 0,550 M", "ph": "55 mmol"}, {"nombre": "200 mL Na₂HPO₄ 0,350 M", "ph": "70 mmol"},
    {"nombre": "Camino 1: hasta 500 mL", "acido": "55 mmol H₂PO₄⁻", "base": "70 mmol HPO₄²⁻", "ph": 7.30},
    beats_txt=["Problema diez once, de prácticas. Camino uno: cien mililitros de dihidrogenofosfato cero coma quinientos cincuenta: cincuenta y cinco milimoles.",
               "Y doscientos mililitros de hidrogenofosfato cero coma trescientos cincuenta: setenta milimoles. Es el par del segundo H, con pKa siete coma veinte.",
               "Los mezclo y llevo a quinientos mililitros. Tampón: siete coma veinte más el logaritmo de setenta entre cincuenta y cinco: siete coma treinta. Y la concentración de tampón: ciento veinticinco milimoles en quinientos, cero coma doscientos cincuenta molar.",
               "Camino dos: el mismo tampón, pero partiendo solo de la botella B y añadiendo ácido clorhídrico, que convierte hidrogenofosfato en dihidrogenofosfato, del todo."]))
E.append(pz("P10-11: las cuentas", [
    {"t": "Camino 1: pH = 7,20 + log(70/55) = 7,30 · (55 + 70)/500 = 0,250 M"},
    {"t": "Camino 2: 125 mmol de fosfato de B → 125 / 0,350 = 357 mL de B"},
    {"t": "HPO₄²⁻/H₂PO₄⁻ = 10^{0,10} = 1,259 → H₂PO₄⁻ = 125/2,259 = 55,3 mmol"},
    R("HCl = 55,3 mmol / 2,0 M = 27,7 mL  (hasta 500 mL)"),
    {"t": "Π₁: (195 Na⁺ + 55 + 70) mmol/500 mL = 0,640 M → 15,7 atm"},
    {"t": "Π₂: (250 Na⁺ + 55,3 Cl⁻ + 55,3 + 69,7)/500 = 0,861 M → 21,0 atm"},
    R("NO tienen la misma Π: el camino 2 deja NaCl de más")],
    [B("Camino uno, ya lo tenemos: pH siete coma treinta y cero coma doscientos cincuenta molar.", muestra=0),
     B("Camino dos: necesito los mismos ciento veinticinco milimoles de fosfato, todos de la botella B: ciento veinticinco entre cero coma trescientos cincuenta, trescientos cincuenta y siete mililitros.", muestra=1),
     B("¿Cuánto dihidrogenofosfato tengo que fabricar? El cociente es diez a la cero coma diez, uno coma doscientos cincuenta y nueve. Repartiendo los ciento veinticinco milimoles en dos coma doscientas cincuenta y nueve partes, una parte, cincuenta y cinco coma tres milimoles.", muestra=2),
     B("Y cada milimol de ácido clorhídrico fabrica uno: cincuenta y cinco coma tres entre dos molar, veintisiete coma siete mililitros.", muestra=3),
     B("Y la trampa: la presión osmótica. Camino uno: sumo todas las especies, incluidos los sodios, que el hidrogenofosfato aporta dos: cero coma seiscientos cuarenta molar, quince coma siete atmósferas.", muestra=4),
     B("Camino dos: más sodio, y además el cloruro que deja el ácido clorhídrico: cero coma ochocientos sesenta y uno molar, veintiuna atmósferas.", muestra=5),
     B("Así que no: mismo pH y misma concentración de tampón no es la misma disolución. El camino con ácido clorhídrico deja cloruro sódico de más.", muestra=6)]))

# ---- P10-12 ----
E.append(lab("P10-12 · Trietilamina y cloruro de trietilamonio", "P10-12: una base débil y su sal",
    {"nombre": "Trietilamina 0,230 M", "ph": "pH 12,06"}, {"nombre": "(CH₃CH₂)₃NH⁺Cl⁻ 0,360 M", "ph": "pH 5,61"},
    {"nombre": "500 mL de pH 10,00", "acido": "142,9 mmol (CH₃CH₂)₃NH⁺", "base": "23,7 mmol (CH₃CH₂)₃N", "ph": 10.00},
    beats_txt=["Problema diez doce, de dos mil veintitrés. Ahora el par es una base débil y su sal. La trietilamina sola es una base débil, con pKb tres coma veintidós. Como su Kb es bastante grande, va con segundo grado: pH doce coma cero seis.",
               "El cloruro de trietilamonio solo es un ácido débil, muy débil: su Ka es Kw entre Kb. Con el atajo, pH cinco coma sesenta y uno.",
               "Juntos, tampón. Y como es una base, el pKa del par es catorce menos tres coma veintidós: diez coma setenta y ocho. Quiero pH diez, por debajo del pKa, así que necesito más ácido que base.",
               "La pregunta es qué volúmenes mezclar para quinientos mililitros de pH diez."]))
E.append(pz("P10-12: las cuentas", [
    {"t": "(CH₃CH₂)₃N: Kb = 6,03·10⁻⁴ → 2.º grado → [OH⁻] = 0,0115 → pH 12,06"},
    {"t": "(CH₃CH₂)₃NH⁺: Ka = 1,66·10⁻¹¹ → x = √(Ka·0,360) = 2,44·10⁻⁶ → pH 5,61"},
    {"t": "pKa del par = 14 − 3,22 = 10,78 · base/ácido = 10^{10,00 − 10,78} = 0,166"},
    {"t": "0,230·V₁ = 0,166 · 0,360·V₂ → V₁ = 0,260·V₂ · V₁ + V₂ = 500"},
    R("V₂ = 500/1,260 = 397 mL de sal · V₁ = 103 mL de trietilamina"),
    P("Base débil: el pKa del tampón es 14 − pKb, y la base va ARRIBA del log")],
    [B("La trietilamina: segundo grado, pH doce coma cero seis.", muestra=0),
     B("Su sal: atajo, cinco coma sesenta y uno.", muestra=1),
     B("Para el tampón: pKa diez coma setenta y ocho, y el cociente base entre ácido, diez a la menos cero coma setenta y ocho: cero coma ciento sesenta y seis.", muestra=2),
     B("Dos ecuaciones: la del cociente, que me dice que V uno es cero coma doscientos sesenta veces V dos; y la de que suman quinientos.", muestra=3),
     B("Uno coma doscientos sesenta V dos igual a quinientos: trescientos noventa y siete mililitros de la sal, y ciento tres de trietilamina.", muestra=4),
     B("Lo que tienes que llevarte: con una base débil, el pKa es catorce menos el pKb.", muestra=5)]))

# ---- P10-13 ----
E.append(lab("P10-13 · Ácido succínico, hidrogenosuccinato y su mezcla", "P10-13: un diprótico y su anfótero",
    {"nombre": "300 mL H₂C₄H₄O₄ 0,500 M", "ph": "pH 2,3"}, {"nombre": "500 mL NaHC₄H₄O₄ 0,300 M", "ph": "pH 4,9"},
    {"nombre": "Mezcla (800 mL)", "acido": "150 mmol H₂C₄H₄O₄", "base": "150 mmol HC₄H₄O₄⁻", "ph": 4.2},
    beats_txt=["Problema diez trece, de diciembre de dos mil dieciocho. El ácido succínico es diprótico, pero el pH lo da solo la primera Ka: con el atajo, pH dos coma tres.",
               "El hidrogenosuccinato es el de en medio: anfótero. pH, la media de los pKa, cuatro coma dos y cinco coma seis: cuatro coma nueve.",
               "Los mezclo: el succínico y el hidrogenosuccinato son el par del primer H. Tampón con el pKa uno.",
               "Y fijaos: trescientos por cero coma cinco son ciento cincuenta milimoles, y quinientos por cero coma tres, también ciento cincuenta. Mitad y mitad."]))
E.append(pz("P10-13: las cuentas", [
    {"t": "H₂C₄H₄O₄: Ka1 = 6,3·10⁻⁵ → x = √(6,3·10⁻⁵ · 0,500) = 5,6·10⁻³ → pH 2,3"},
    {"t": "HC₄H₄O₄⁻ (anfótero): pH = (4,2 + 5,6)/2 = 4,9"},
    R("Mezcla: pH = 4,2 + log(150/150) = 4,2"),
    P("H₂A + HA⁻ → pKa1 · HA⁻ + A²⁻ → pKa2 · mitad y mitad → pH = pKa")],
    [B("El ácido: atajo con la Ka uno, dos coma tres.", muestra=0), B("El anfótero: cuatro coma nueve.", muestra=1),
     B("Y la mezcla, mitad y mitad: el logaritmo de uno es cero, así que el pH es justo el pKa uno: cuatro coma dos.", muestra=2),
     B("Para llevarte: si tengo el ácido y el de en medio, pKa uno; si tengo el de en medio y el último, pKa dos.", muestra=3)]))

# ---- P10-14 ----
E.append(lab("P10-14 · Qué volúmenes para pH 7", "P10-14: fosfatos para un litro de pH 7",
    {"nombre": "KH₂PO₄ 0,250 M (ácido)", "ph": "V₁ = ?"}, {"nombre": "K₂HPO₄ 0,320 M (base)", "ph": "V₂ = ?"},
    {"nombre": "1,000 L de pH 7,00", "acido": "0,1675 mol H₂PO₄⁻", "base": "0,1056 mol HPO₄²⁻", "ph": 7.00},
    beats_txt=["Problema diez catorce, de febrero de dos mil dieciocho. Tengo dihidrogenofosfato potásico cero coma doscientos cincuenta, que es el ácido…",
               "…e hidrogenofosfato cero coma trescientos veinte, la base. El par del segundo H, pKa siete coma veinte.",
               "Quiero un litro de pH siete. Como siete está un poco por debajo del pKa, necesito más ácido que base.",
               "Dos incógnitas, los dos volúmenes, y dos ecuaciones."]))
E.append(pz("P10-14: las cuentas", [
    {"t": "base/ácido = 10^{7,00 − 7,20} = 0,630"},
    {"t": "0,320·V₂ = 0,630 · 0,250·V₁ → V₂ = 0,492·V₁"},
    {"t": "V₁ + 0,492·V₁ = 1,000 → V₁ = 1,000 / 1,492"},
    R("V₁ = 0,670 L de KH₂PO₄ · V₂ = 0,330 L de K₂HPO₄"),
    P("Comprobación: 7,20 + log(0,1056/0,1675) = 7,00 ✓ · pH < pKa → más ácido")],
    [B("El cociente: diez a la menos cero coma veinte, cero coma seiscientos treinta.", muestra=0),
     B("La primera ecuación: los moles de base entre los de ácido igual a eso. Despejando, V dos es cero coma cuatrocientos noventa y dos veces V uno.", muestra=1),
     B("La segunda: suman un litro.", muestra=2),
     B("Cero coma seiscientos setenta litros del ácido y cero coma trescientos treinta de la base.", muestra=3),
     B("Y comprueba siempre: con esos moles sale siete. Y tiene sentido: pH por debajo del pKa, más ácido que base.", muestra=4)]))

# ---- P10-15 ----
E.append(lab("P10-15 · Acético, acetato al 5 % y HCl para pH 5", "P10-15: acético, acetato y un poco de HCl",
    {"nombre": "60,0 mL acético 0,150 M", "ph": "pH 2,79"}, {"nombre": "40,0 mL acetato al 5,00 %", "ph": "pH 9,27"},
    {"nombre": "Mezcla (100 mL)", "acido": "9,0 mmol CH₃COOH", "base": "24,4 mmol CH₃COO⁻", "ph": 5.19, "color2": "#ffe0e0"},
    extra={"nombre": "HCl 1,000 M", "ph": 5.00, "color": "#ffc9c9", "nota": "CH₃COO⁻ + H₃O⁺ → CH₃COOH"},
    beats_txt=["Problema diez quince. Sesenta mililitros de ácido acético cero coma ciento cincuenta: ácido débil, con el atajo, pH dos coma setenta y nueve.",
               "Y acetato sódico al cinco por ciento. Al cinco por ciento significa cinco gramos en cien mililitros: cincuenta gramos por litro, entre su masa molar, cero coma seiscientos diez molar. Es una base débil: pH nueve coma veintisiete.",
               "Mezclo sesenta del primero y cuarenta del segundo: nueve milimoles de acético y veinticuatro coma cuatro de acetato. Henderson-Hasselbalch: cinco coma diecinueve.",
               "Y ahora la segunda parte: ¿cuántos mililitros de ácido clorhídrico uno molar hay que añadir para llegar a pH cinco?",
               "El ácido clorhídrico es fuerte: reacciona del todo con el acetato y lo convierte en acético. Así que el acetato baja y el acético sube, y el pH baja de cinco coma diecinueve a cinco.",
               "Si echo y milimoles, quedan veinticuatro coma cuatro menos y de acetato y nueve más y de acético. Vamos a la pizarra."]))
E.append(pz("P10-15: las cuentas", [
    {"t": "Acético: Ka = 1,74·10⁻⁵ → x = √(Ka·0,150) → pH 2,79 · Acetato: Kb = Kw/Ka → pH 9,27"},
    {"t": "Mezcla: 9,0 mmol ácido + 24,4 mmol base → pH = 4,76 + log(24,4/9,0) = 5,19"},
    {"t": "+ y mmol HCl:  5,00 = 4,76 + log[(24,4 − y)/(9,0 + y)]"},
    {"t": "(24,4 − y)/(9,0 + y) = 10^{0,24} = 1,738 → 24,4 − y = 15,64 + 1,738·y → 8,76 = 2,738·y"},
    R("y = 3,20 mmol → 3,20 mL de HCl 1,000 M"),
    P("El HCl que echas a un tampón fabrica ácido débil: resta de la base y suma al ácido")],
    [B("Los dos pH por separado son de tipo A: dos coma setenta y nueve y nueve coma veintisiete.", muestra=0),
     B("La mezcla: cinco coma diecinueve.", muestra=1),
     B("Con el ácido clorhídrico: Henderson-Hasselbalch con lo que queda, igualado a cinco.", muestra=2),
     B("Quito el logaritmo: el cociente es diez a la cero coma veinticuatro, uno coma setecientos treinta y ocho. Paso el denominador multiplicando, junto las y…", muestra=3),
     B("…y sale tres coma veinte milimoles. Como el ácido clorhídrico es uno molar, tres coma veinte mililitros.", muestra=4),
     B("Para llevarte: el ácido fuerte que echas a un tampón fabrica ácido débil.", muestra=5)]))
E.append({"tipo": "comparacion", "titulo": "La pregunta que más cae: «¿Cómo funciona un tampón?»", "apartado": "Pregunta de teoría · ¿Cómo funciona un tampón?",
          "izq": {"titulo": "Respuesta modelo", "items": ["Contiene **a la vez** un **ácido débil (HA)** y su **base conjugada (A⁻)**", "Si añado ácido: **A⁻ + H₃O⁺ → HA + H₂O**", "Si añado base: **HA + OH⁻ → A⁻ + H₂O**", "Solo cambia **un poco** el cociente → **pH = pKa + log([A⁻]/[HA])**"]},
          "der": {"titulo": "Con los números del P10-15", "items": ["Tampón: 9,0 mmol CH₃COOH + 24,4 mmol CH₃COO⁻ → pH 5,19", "Le echo **3,20 mmol de HCl** → pH **5,00**", "Solo baja **0,19**: el acetato se ha comido el H₃O⁺", "En agua pura, esos 3,20 mmol en 100 mL darían pH ≈ **1,5**"]},
          "beats": [B("Y justo aquí va la pregunta de teoría que más cae, seis veces: cómo funciona un tampón. Respuesta modelo: tiene a la vez un ácido débil y su base conjugada. Si añado ácido, la base se lo come; si añado base, el ácido se la come. Solo cambia un poco el cociente, y por Henderson-Hasselbalch el pH casi no se mueve. Pon las dos reacciones y la ecuación, que es lo que puntúa.", muestra="izq"),
                    B("Y si quieres rematar, con números: al tampón del diez quince le echamos tres coma veinte milimoles de ácido clorhídrico, y solo baja de cinco coma diecinueve a cinco.", muestra="der")]})

# ---- P10-16 ----
E.append(lab("P10-16 · Fórmico + formiato, Π y NaOH para pH 4", "P10-16: fórmico, formiato y un poco de NaOH",
    {"nombre": "30 mL HCOOH 0,052 M", "ph": "1,56 mmol"}, {"nombre": "30 mL HCOONa 0,060 M", "ph": "1,80 mmol"},
    {"nombre": "Mezcla (60 mL)", "acido": "1,56 mmol HCOOH", "base": "1,80 mmol HCOO⁻", "ph": 3.80, "color2": "#dde9ff"},
    extra={"nombre": "NaOH 0,10 M", "ph": 4.00, "nota": "HCOOH + OH⁻ → HCOO⁻ + H₂O"},
    beats_txt=["Problema diez dieciséis, del segundo parcial de dos mil dieciséis. Treinta mililitros de ácido fórmico cero coma cero cincuenta y dos: uno coma cincuenta y seis milimoles.",
               "Treinta mililitros de formiato sódico cero coma cero sesenta: uno coma ochenta milimoles.",
               "Mezcla: tampón con pKa tres coma setenta y cuatro. pH: tres coma ochenta.",
               "Me piden también la presión osmótica y cuánta sosa hace falta para pH cuatro.",
               "Ahora el pH tiene que subir, así que echo sosa: se come fórmico y fabrica formiato. El ácido baja a uno coma cincuenta y seis menos y, y la base sube a uno coma ochenta más y.",
               "Vamos con las cuentas."]))
E.append(pz("P10-16: las cuentas", [
    R("a) pH = 3,74 + log(1,80/1,56) = 3,80"),
    {"t": "b) HCOOH 1,56 + HCOO⁻ 1,80 + Na⁺ 1,80 = 5,16 mmol / 60 mL = 0,0860 M"},
    R("Π = 0,0860 · 0,08206 · 298,15 = 2,1 atm"),
    {"t": "c) (1,80 + y)/(1,56 − y) = 10^{0,26} = 1,820 → 2,820·y = 1,039 → y = 0,368 mmol"},
    R("0,368 / 0,10 = 3,7 mL de NaOH 0,10 M"),
    P("NaOH a un tampón: resta del ácido y suma a la base · Π: ácido + base + catión de la sal")],
    [B("a: tres coma ochenta.", muestra=0),
     B("b, la presión osmótica: sumo todo lo disuelto. Fórmico, que casi no se rompe; formiato; y el sodio de la sal: cinco coma dieciséis milimoles en sesenta mililitros.", muestra=1),
     B("Por R y por T: dos coma una atmósferas.", muestra=2),
     B("c: el cociente para pH cuatro es diez a la cero coma veintiséis, uno coma ochocientos veinte. Despejando, y es cero coma trescientos sesenta y ocho milimoles.", muestra=3),
     B("Con sosa cero coma uno molar: tres coma siete mililitros.", muestra=4),
     B("Para llevarte: la sosa resta del ácido y suma a la base.", muestra=5)]))

# ---- P10-17 ----
E.append(lab("P10-17 · Fosfato: pH, todas las especies y Π", "P10-17: tampón fosfato y todas sus especies",
    {"nombre": "25,0 mL KH₂PO₄ 0,320 M", "ph": "8,00 mmol"}, {"nombre": "35,0 mL K₂HPO₄ 0,291 M", "ph": "10,19 mmol"},
    {"nombre": "Mezcla (60,0 mL)", "acido": "0,133 M H₂PO₄⁻", "base": "0,170 M HPO₄²⁻", "ph": 7.31},
    beats_txt=["Problema diez diecisiete, de febrero de dos mil catorce. Veinticinco mililitros de dihidrogenofosfato cero coma trescientos veinte: ocho milimoles.",
               "Treinta y cinco de hidrogenofosfato cero coma doscientos noventa y uno: diez coma diecinueve milimoles.",
               "Tampón del segundo H: siete coma treinta y uno.",
               "Y ahora me piden todas las especies del vaso, también las raras, y la presión osmótica a treinta y siete grados."]))
E.append(pz("P10-17: las cuentas", [
    {"t": "[H₂PO₄⁻] = 8,00/60,0 = 0,133 M · [HPO₄²⁻] = 10,19/60,0 = 0,170 M"},
    {"t": "pH = 7,21 + log(0,170/0,133) = 7,31 → [H₃O⁺] = 10^{−7,31} = 4,9·10⁻⁸ M"},
    {"t": "[H₃PO₄] = [H₂PO₄⁻]·[H₃O⁺]/Ka1 = 8,7·10⁻⁷ M · [PO₄³⁻] = Ka3·[HPO₄²⁻]/[H₃O⁺] = 1,46·10⁻⁶ M"},
    {"t": "[OH⁻] = 10⁻¹⁴/4,9·10⁻⁸ = 2,0·10⁻⁷ · [K⁺] = (8,00 + 2·10,19)/60,0 = 0,473 M"},
    R("Π = (0,473 + 0,133 + 0,170) · 0,08206 · 310,15 = 19,7 atm"),
    P("Especies raras: el H₃O⁺ en la Ka de al lado · el K₂HPO₄ aporta DOS K⁺")],
    [B("Las concentraciones: cero coma ciento treinta y tres y cero coma ciento setenta.", muestra=0),
     B("El pH, con el pKa dos de su Ka, siete coma veintiuno: siete coma treinta y uno. Y de ahí el H tres O más.", muestra=1),
     B("Las especies raras: el fosfórico sale de la Ka uno, y el fosfato, de la Ka tres. Metiendo en cada una el H tres O más que ya sé. Salen cantidades pequeñísimas.", muestra=2),
     B("El OH menos, de Kw. Y el potasio: ojo, que el hidrogenofosfato potásico da dos potasios: cero coma cuatrocientos setenta y tres molar.", muestra=3),
     B("Presión osmótica, sumando lo que importa, a trescientos diez kelvin: diecinueve coma siete atmósferas.", muestra=4),
     B("Para llevarte: las especies raras se sacan con la Ka de al lado.", muestra=5)]))

# ---- P10-18 ----
E.append(lab("P10-18 · Fórmico y formiato: ¿HCl o NaOH para pH 4?", "P10-18: ¿subir o bajar?",
    {"nombre": "30 mL HCOOH 0,052 M", "ph": "pH 2,52"}, {"nombre": "20 mL HCOONa 0,060 M", "ph": "pH 8,26"},
    {"nombre": "Mezcla (50 mL)", "acido": "1,56 mmol HCOOH", "base": "1,20 mmol HCOO⁻", "ph": 3.63, "color2": "#dde9ff"},
    extra={"nombre": "NaOH 0,10 M", "ph": 4.00, "nota": "hay que SUBIR → NaOH"},
    beats_txt=["Problema diez dieciocho, de enero de dos mil catorce. El fórmico cero coma cero cincuenta y dos solo: aquí el atajo daría más de un cinco por ciento roto, así que segundo grado: dos coma cincuenta y dos.",
               "El formiato solo: base débil, con el atajo, ocho coma veintiséis.",
               "Mezclo treinta y veinte mililitros: uno coma cincuenta y seis de fórmico y uno coma veinte de formiato. Más ácido que base: tres coma sesenta y tres.",
               "Y me preguntan: ¿ácido clorhídrico o sosa para llegar a pH cuatro? Primero, ¿subir o bajar? Estoy en tres coma sesenta y tres y quiero cuatro: subir.",
               "Así que sosa, que se come fórmico y fabrica formiato.",
               "A la pizarra."]))
E.append(pz("P10-18: las cuentas", [
    {"t": "HCOOH: Ka = 1,82·10⁻⁴ → 2.º grado → pH 2,52 · HCOO⁻: Kb = 5,5·10⁻¹¹ → pH 8,26"},
    {"t": "Mezcla: pH = 3,74 + log(1,20/1,56) = 3,63 → hay que SUBIR → NaOH"},
    {"t": "(1,20 + y)/(1,56 − y) = 1,820 → 2,820·y = 1,639 → y = 0,581 mmol"},
    R("0,581 / 0,10 = 5,8 mL de NaOH 0,10 M"),
    P("Compara el pH que tienes con el que quieres ANTES de elegir HCl o NaOH")],
    [B("Fórmico y formiato solos: dos coma cincuenta y dos y ocho coma veintiséis.", muestra=0),
     B("La mezcla, tres coma sesenta y tres: hay que subir, sosa.", muestra=1),
     B("El cociente para pH cuatro, otra vez uno coma ochocientos veinte. Ahora y sale cero coma quinientos ochenta y uno milimoles.", muestra=2),
     B("Cinco coma ocho mililitros de sosa.", muestra=3),
     B("Para llevarte: compara siempre el pH que tienes con el que quieres antes de elegir.", muestra=4)]))

# ---- P10-19 ----
E.append(lab("P10-19 · H₃PO₄ y KH₂PO₄: cada uno, la mezcla y su Π", "P10-19: fosfórico y dihidrogenofosfato",
    {"nombre": "250 mL H₃PO₄ 0,326 M", "ph": "pH 1,34"}, {"nombre": "250 mL KH₂PO₄ 0,441 M", "ph": "pH 4,67"},
    {"nombre": "Mezcla (500 mL)", "acido": "0,163 M H₃PO₄", "base": "0,220 M H₂PO₄⁻", "ph": 2.25},
    beats_txt=["Problema diez diecinueve. Primero las concentraciones. El fosfórico viene de un líquido con densidad y riqueza: cinco mililitros por uno coma ochenta y ocho gramos por mililitro, por el ochenta y cinco por ciento, entre su masa molar, en doscientos cincuenta mililitros: cero coma trescientos veintiséis molar. Solo, con la Ka uno y segundo grado: pH uno coma treinta y cuatro.",
               "El dihidrogenofosfato potásico: quince gramos en doscientos cincuenta mililitros, cero coma cuatrocientos cuarenta y uno molar. Es el de en medio: anfótero, media del pKa uno y el pKa dos: cuatro coma sesenta y siete.",
               "Mezclo los dos: fosfórico y dihidrogenofosfato, el par del primer H, pKa uno. Al juntar volúmenes iguales, cada concentración se divide entre dos.",
               "Y también me piden la presión osmótica de la mezcla."]))
E.append(pz("P10-19: las cuentas", [
    {"t": "[KH₂PO₄] = (15,00/136,09)/0,250 = 0,441 M · [H₃PO₄] = (5,00·1,88·0,85/97,99)/0,250 = 0,326 M"},
    {"t": "H₃PO₄: 2.º grado con Ka1 → x = 0,0458 → pH 1,34 · KH₂PO₄: (2,12 + 7,21)/2 = 4,67"},
    R("Mezcla: pH = 2,12 + log(0,220/0,163) = 2,25"),
    R("Π = (K⁺ 0,220 + H₂PO₄⁻ 0,220 + H₃PO₄ 0,163) · R · 298,15 = 14,8 atm"),
    P("V·densidad·riqueza = gramos puros · H₃PO₄ + H₂PO₄⁻ → pKa1")],
    [B("Las concentraciones, con densidad y riqueza: volumen por densidad por riqueza da los gramos puros.", muestra=0),
     B("Cada una sola: uno coma treinta y cuatro y cuatro coma sesenta y siete.", muestra=1),
     B("La mezcla, con pKa uno: dos coma veinticinco.", muestra=2),
     B("Y la presión osmótica, sumando potasio, dihidrogenofosfato y fosfórico: catorce coma ocho atmósferas.", muestra=3),
     B("Para llevarte: fosfórico más dihidrogenofosfato, pKa uno.", muestra=4)]))

# ---- P10-20 ----
E.append(lab("P10-20 · Tampón NaH₂PO₄/Na₂HPO₄: pH y todas las especies", "P10-20: un tampón ya hecho",
    None, None, {"nombre": "NaH₂PO₄ 0,10 M + Na₂HPO₄ 0,15 M", "acido": "0,10 M H₂PO₄⁻", "base": "0,15 M HPO₄²⁻", "ph": 7.38},
    beats_txt=["Problema diez veinte, de febrero de dos mil doce. Aquí el tampón ya está hecho: dihidrogenofosfato cero coma diez e hidrogenofosfato cero coma quince. Par del segundo H: pH siete coma cuatro. Y me piden todas las especies."], solo=True))
E.append(pz("P10-20: las cuentas", [
    R("pH = 7,21 + log(0,15/0,10) = 7,38 ≈ 7,4 → [H₃O⁺] = 4,0·10⁻⁸ M"),
    {"t": "[H₃PO₄] = 0,10 · 4,0·10⁻⁸ / 7,5·10⁻³ = 5,3·10⁻⁷ M"},
    {"t": "[PO₄³⁻] = 4,2·10⁻¹³ · 0,15 / 4,0·10⁻⁸ = 1,6·10⁻⁶ M"},
    {"t": "[Na⁺] = 0,10 + 2·0,15 = 0,40 M · [OH⁻] = 2,5·10⁻⁷ M"},
    P("Siempre igual: el par da el pH; el H₃O⁺ en las otras Ka da las especies raras")],
    [B("El pH: siete coma treinta y ocho, que el profesor redondea a siete coma cuatro.", muestra=0),
     B("El fosfórico, despejando de la Ka uno: cinco coma tres por diez a la menos siete.", muestra=1),
     B("El fosfato, de la Ka tres: uno coma seis por diez a la menos seis.", muestra=2),
     B("El sodio: cero coma diez más dos veces cero coma quince, cero coma cuarenta. Y el OH menos, de Kw.", muestra=3),
     B("Siempre el mismo esquema.", muestra=4)]))

# ---- P10-21 ----
E.append(lab("P10-21 · Tampón Na₂HPO₄/Na₃PO₄", "P10-21: el par del tercer H",
    None, None, {"nombre": "Na₂HPO₄ 0,15 M + Na₃PO₄ 0,10 M", "acido": "0,15 M HPO₄²⁻", "base": "0,10 M PO₄³⁻", "ph": 12.20, "color2": "#dde9ff"},
    beats_txt=["Problema diez veintiuno, de junio de dos mil once. Hidrogenofosfato cero coma quince y fosfato cero coma diez: el par del tercer H, con pKa tres, doce coma treinta y ocho. Un pH muy básico: doce coma veinte."], solo=True))
E.append(pz("P10-21: las cuentas", [
    R("pH = 12,38 + log(0,10/0,15) = 12,20 → [H₃O⁺] = 6,3·10⁻¹³ M"),
    {"t": "[H₂PO₄⁻] = [HPO₄²⁻]·[H₃O⁺]/Ka2 = 0,15 · 6,3·10⁻¹³ / 6,2·10⁻⁸ = 1,5·10⁻⁶ M"},
    {"t": "[H₃PO₄] = [H₂PO₄⁻]·[H₃O⁺]/Ka1 = 1,3·10⁻¹⁶ M"},
    P("Hacia atrás, de una en una: primero Ka2, luego Ka1")],
    [B("pH doce coma veinte.", muestra=0),
     B("Y me piden ir hacia atrás. El dihidrogenofosfato, de la Ka dos: uno coma cinco por diez a la menos seis.", muestra=1),
     B("Y el fosfórico, de la Ka uno con el que acabo de sacar: uno coma tres por diez a la menos dieciséis. Prácticamente nada.", muestra=2),
     B("Para llevarte: hacia atrás, una Ka cada vez.", muestra=3)]))

# ---- P10-22 ----
E.append(lab("P10-22 · Elegir el par para pH 5 y cuánta NaOH aguanta", "P10-22: elegir el tampón y ver cuánto aguanta",
    {"nombre": "Acético 0,150 M", "ph": "pKa 4,74 ✓"}, {"nombre": "Acetato sódico 0,150 M", "ph": "V = ?"},
    {"nombre": "500 mL de pH 5,00", "acido": "26,6 mmol CH₃COOH", "base": "48,4 mmol CH₃COO⁻", "ph": 5.00, "color2": "#dde9ff"},
    extra={"nombre": "NaOH", "ph": 5.74, "nota": "deja de regular: base/ácido = 10"},
    beats_txt=["Último problema, el diez veintidós, de enero de dos mil once. Quiero quinientos mililitros de pH cinco y tengo varios ácidos para elegir. Se elige el par con el pKa más cerca del pH: el acético, cuatro coma setenta y cuatro.",
               "Todas las disoluciones son cero coma ciento cincuenta molar, así que el cociente de milimoles es el de volúmenes.",
               "Mezclo en la proporción de pH cinco: ciento setenta y siete mililitros de acético y trescientos veintitrés de acetato.",
               "Y la segunda pregunta: ¿cuánta sosa aguanta hasta que deja de ser eficaz?",
               "La sosa se come acético y fabrica acetato. El tampón deja de funcionar cuando la base es diez veces el ácido: pH igual a pKa más uno, cinco coma setenta y cuatro.",
               "A la pizarra."]))
E.append(pz("P10-22: las cuentas", [
    {"t": "a) V₂/V₁ = 10^{5,00 − 4,74} = 1,82 → 2,82·V₁ = 500"},
    R("V₁ = 177 mL de acético · V₂ = 323 mL de acetato"),
    {"t": "b) 26,6 mmol ácido + 48,4 base · (48,4 + y)/(26,6 − y) = 10 → 11·y = 217,6"},
    R("y = 19,8 mmol · 40,00 mg/mmol = 792 mg de NaOH"),
    P("Intervalo: pKa ± 1 (dónde) · Capacidad: cuánto aguanta (19,8 mmol)")],
    [B("a: el cociente es uno coma ochenta y dos, y con los volúmenes sumando quinientos: ciento setenta y siete y trescientos veintitrés.", muestra=0),
     B("Eso es veintiséis coma seis milimoles de acético y cuarenta y ocho coma cuatro de acetato.", muestra=1),
     B("b: con y milimoles de sosa, el cociente llega a diez. Despejando: once y igual a doscientos diecisiete coma seis.", muestra=2),
     B("Diecinueve coma ocho milimoles, por cuarenta miligramos el milimol: setecientos noventa y dos miligramos de sosa.", muestra=3, apartado="Pregunta de teoría · Intervalo y capacidad reguladora"),
     B("Y esta es justo la pregunta de teoría del intervalo y la capacidad: el intervalo dice dónde regula, entre el pKa menos uno y el pKa más uno; la capacidad, cuánto aguanta. Y con esto hemos terminado los trece problemas del tipo B.", muestra=4)]))

g = {"nombre": "quimica_t10_tipoB", "marca": "Química General · Tema 10 · Tipo B", "tema": "Tema 10 · Tipo B",
     "voz": {"motor": "edge", "voz": "es-ES-AlvaroNeural", "velocidad": "+5%"}, "escenas": E}
json.dump(g, open(os.path.join(AQUI, "tipoB.json"), "w"), ensure_ascii=False, indent=1)
print(len(E), "escenas,", sum(len(b["texto"].split()) for e in E for b in e["beats"]), "palabras")
