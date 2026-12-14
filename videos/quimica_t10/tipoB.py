"""Química General · Tema 10 · Tipo B: tampones hechos (P10-10 a P10-22), todos resueltos uno a uno CON TODAS LAS OPERACIONES.
Fuente: tema10/Tema10_Planteamientos.pdf (= herramientas/fuentes_md/tema10_planteamientos/30_problemas_B.md).
Cada problema: laboratorio → pizarras con la reacción, la tabla, la K, cada despeje y el resultado, igual que en el documento."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun_tipoB import *

F = lambda a, b: "{{" + a + "||" + b + "}}"   # fracción
E = []
E.append({"tipo": "portada", "etiqueta": "Química General · Tema 10 · Tipo B", "titulo": "Tampones hechos",
          "subtitulo": "Un ácido débil y su base conjugada en el mismo vaso · P10-10 a P10-22, con todas las operaciones",
          "beats": [B("Vamos con el tipo B de tu documento: los tampones hechos. En el vaso hay un ácido débil y su base conjugada a la vez."),
                    B("Primero la teoría, en el laboratorio y en la pizarra. Y después los trece problemas, uno a uno, con cada reacción, cada tabla y cada operación, igual que en tus apuntes.", muestra="sub")]})

# ================= TEORÍA =================
tam = []
for k, (x, y) in enumerate([(520, 400), (640, 450), (560, 500)]):
    tam += [ov(f"ha{k}", x, y, "CH₃COOH", "naranja", w=92, h=28, tam=11)]
for k, (x, y) in enumerate([(680, 390), (520, 460), (660, 510)]):
    tam += [ov(f"a{k}", x, y, "CH₃COO⁻", "verde", w=92, h=28, tam=11)]
E.append({"tipo": "mecanismo", "tema": "Tema 10 · Tipo B", "titulo": "Qué es un tampón: un portero en cada puerta", "apartado": "Paso 0 · Qué es un tampón, con palabras normales",
    "membrana": None, "camara": {"x": 600, "y": 320, "z": 1.05},
    "actores": [{"id": "v", "tipo": "vaso", "x": 600, "y": 430, "w": 300, "h": 260, "nivel": .75, "liquido": "#fff0d9", "nombre": "Acético + acetato", "fijo": True, "lado_etq": "abajo"},
                {"id": "ph", "tipo": "phmetro", "x": 330, "y": 170, "ph": 4.74, "nombre": "pH-metro", "fijo": True, "cable": 120, "sondaX": 200, "lado_etq": "izq"}] + tam + [
                ion("h3o", 600, 120, "H₃O⁺", o=0), ion("oh", 600, 120, "OH⁻", o=0),
                ov("nuevoHA", 680, 390, "CH₃COOH", "naranja", w=92, h=28, tam=11, o=0), ov("nuevoA", 560, 500, "CH₃COO⁻", "verde", w=92, h=28, tam=11, o=0),
                nota("n1", 960, 330, "A⁻ + H₃O⁺ → HA + H₂O", "rojo", o=0, tam=24), nota("n2", 960, 400, "HA + OH⁻ → A⁻ + H₂O", "azul", o=0, tam=24)],
    "beats": [B("Un tampón, o disolución reguladora, es una disolución que aguanta su pH: le echas un poco de ácido o de base, y casi no cambia. La sangre es un tampón: siempre a siete coma cuatro."),
              B("¿Cómo se consigue? Teniendo en el vaso a la vez un ácido débil, H A, como el acético, que puede dar H más, y su base conjugada, A menos, el acetato, que puede cogerlo. Es como tener un portero en cada puerta.", efecto=[{"en": "ha1", "radio": 40}, {"en": "a0", "radio": 40, "retraso": .6}]),
              B("Si entra ácido, H tres O más, el acetato se lo come: A menos más H tres O más da H A más agua.", mueve={"h3o": {"o": 1, "x": 680, "y": 390, "dur": 1.8}, "a0": {"o": 0, "retraso": 1.8}, "nuevoHA": {"o": 1, "retraso": 1.8}, "n1": {"o": 1, "retraso": 1.8}, "ph": {"ph": 4.70, "dur": 1.5, "retraso": 1.8}},
                camara={"x": 640, "y": 400, "z": 1.5}),
              B("Si entra base, OH menos, el acético se la come: H A más OH menos da A menos más agua.", mueve={"h3o": {"o": 0}, "oh": {"o": 1, "x": 560, "y": 500, "dur": 1.8}, "ha2": {"o": 0, "retraso": 1.8}, "nuevoA": {"o": 1, "retraso": 1.8}, "n2": {"o": 1, "retraso": 1.8}, "ph": {"ph": 4.74, "dur": 1.5, "retraso": 1.8}},
                camara={"x": 600, "y": 430, "z": 1.5}),
              B("Lo que echas desaparece, y el pH casi no se mueve.", mueve={"oh": {"o": 0}}, camara={"x": 600, "y": 320, "z": 1.05})]})

E.append(board("De dónde sale la fórmula: la Ka, despejada", [
    ("Ka = " + F("[A⁻]·[H₃O⁺]", "[HA]"), "¿Y de dónde sale la fórmula del pH de un tampón? De la Ka, despejando. No hay nada nuevo. Primero, la Ka del ácido: A menos por H tres O más, entre H A."),
    ("[H₃O⁺] = Ka · " + F("[HA]", "[A⁻]"), "Despejo el H tres O más: Ka por H A entre A menos."),
    (PEQ("Reglas del log: log(2·3) = log 2 + log 3 · log(1/2) = −log(2/1)"), "Ahora le hago menos logaritmo a los dos lados. Hacen falta dos reglas: el logaritmo de una multiplicación es la suma de los logaritmos; y darle la vuelta a un cociente le cambia el signo al logaritmo."),
    ("−log[H₃O⁺] = −log Ka − log " + F("[HA]", "[A⁻]"), "Con la primera, parto el lado derecho en dos trozos: menos logaritmo de Ka, menos logaritmo de H A entre A menos."),
    (RES("pH = pKa + log " + F("[base]", "[ácido]")), "El primero es el pH; el segundo, el pKa; y con la segunda regla, el último trozo se da la vuelta y cambia de signo. Así sale Henderson-Hasselbalch: pH igual a pKa más logaritmo de base entre ácido. Es la Ka, escrita con logaritmos."),
    ("Ka = 1,8·10⁻⁵, [HA] = 0,10, [A⁻] = 0,20 → [H₃O⁺] = 1,8·10⁻⁵ · " + F("0,10", "0,20") + " = 9,0·10⁻⁶ → pH = 5,05", "Compruébalo con números. Acético con Ka uno coma ocho por diez a la menos cinco, cero coma diez de ácido y cero coma veinte de acetato. Con la Ka despejada: nueve por diez a la menos seis, pH cinco coma cero cinco."),
    ("Con la fórmula: 4,745 + log " + F("0,20", "0,10") + " = 4,745 + 0,301 = 5,05 ✓", "Con la fórmula: cuatro coma siete cuatro cinco más el logaritmo de dos, cero coma trescientos uno: cinco coma cero cinco. Lo mismo.")]))

E.append(board("Al mezclarlos NO pasa nada: lo que echo es lo que hay", [
    ("HA ⇌ H⁺ + A⁻ : si ya hay mucho A⁻, Le Châtelier → casi no se rompe", "Paso uno: el acético y el acetato no reaccionan entre sí. Son del mismo equipo: el acetato es justo lo que queda cuando el acético suelta su H más. Y además se frenan: si ya hay mucho A menos en el vaso, por Le Châtelier, el H A casi no se rompe. Es el efecto del ion común."),
    ("Acético 0,10 M solo: x = √(1,8·10⁻⁵ · 0,10) = 1,34·10⁻³ → α = 1,3 %", "Con números. El acético cero coma diez solo: x es la raíz de Ka por c, uno coma treinta y cuatro por diez a la menos tres. Se rompe un uno coma tres por ciento."),
    ("+ acetato 0,10 M: Ka = x · " + F("0,10", "0,10") + " → x = 1,8·10⁻⁵ → α = 0,018 %", "Ahora con cero coma diez de acetato. En la Ka, el A menos ya no es x, es el cero coma diez que he echado. Así que Ka es igual a x: uno coma ocho por diez a la menos cinco. Se rompe un cero coma cero uno ocho por ciento: setenta veces menos."),
    (RES("En el tampón: [HA] y [A⁻] = lo que echo"), "Por eso, en un tampón, lo que echo es lo que hay.")], apartado="Paso 1 · Al mezclar un ácido débil con su base conjugada NO pasa nada"))

E.append(board("El pH lo da el cociente, y puedo usar mmol", [
    ("mitad y mitad → log 1 = 0 → pH = pKa", "Paso dos. Si hay mitad y mitad, el logaritmo de uno es cero, y el pH es el pKa."),
    ("doble de base → pKa + log 2 = pKa + 0,30 · diez veces → pKa + 1", "Doble de base: pKa más cero coma treinta. Diez veces más base: pKa más uno, el límite del tampón."),
    ("pH = pKa + log " + F("n base", "n ácido") + "     (mmol = M · mL)", "Y el truco: las dos especies están en el mismo vaso, con el mismo volumen. Al dividir, el volumen se va, así que puedo poner milimoles, que son molaridad por mililitros."),
    ("60 mL · 0,150 = 9,0 mmol ácido · 40 mL · 0,610 = 24,4 mmol base", "Ejemplo del diez quince: sesenta mililitros de acético cero coma ciento cincuenta, nueve milimoles; cuarenta de acetato cero coma seiscientos diez, veinticuatro coma cuatro."),
    (F("0,244", "0,090") + " = 2,71   =   " + F("24,4", "9,0") + " = 2,71", "Con concentraciones, dividiendo entre cien mililitros: cero coma doscientos cuarenta y cuatro entre cero coma cero noventa, dos coma setenta y uno. Con milimoles: veinticuatro coma cuatro entre nueve, el mismo dos coma setenta y uno."),
    (RES("pH = 4,76 + log 2,71 = 4,76 + 0,43 = 5,19"), "pH: cuatro coma setenta y seis más cero coma cuarenta y tres, cinco coma diecinueve.")], apartado="Paso 2 · El pH lo da el cociente: Henderson-Hasselbalch"))

E.append({"tipo": "tabla", "titulo": "¿Qué pKa uso? El del par que tengo en el vaso", "apartado": "Paso 3 · ¿Qué pKa uso? El del par que tengo en el vaso",
          "columnas": ["En el vaso hay", "pKa que uso"],
          "filas": [["Ácido débil HA + A⁻ (acético/acetato)", "**su pKa**"], ["Base débil B + BH⁺ (NH₃/NH₄⁺, aminas)", "**14 − pKb** (NH₃: 14 − 4,74 = 9,26); la base va arriba"],
                    ["H₃PO₄ + H₂PO₄⁻ (1.er H)", "**pKa1** = 2,15"], ["H₂PO₄⁻ + HPO₄²⁻ (2.º H)", "**pKa2** = 7,20"], ["HPO₄²⁻ + PO₄³⁻ (3.er H)", "**pKa3** = 12,38"]],
          "beats": [B("Paso tres: el pKa que uso es el del par que tengo en el vaso. Con un ácido débil y su sal, su pKa.", muestra=0),
                    B("Con una base débil y su sal, como amoníaco y cloruro de amonio, uso el pKa del ácido conjugado: catorce menos el pKb. Para el amoníaco, catorce menos cuatro coma setenta y cuatro, nueve coma veintiséis. Y la base va arriba del logaritmo.", muestra=1),
                    B("Y con el fosfórico, miro qué dos especies tengo. Fosfórico y dihidrogenofosfato: pKa uno.", muestra=2),
                    B("Dihidrogenofosfato e hidrogenofosfato: pKa dos. Por ejemplo, cero coma diez y cero coma quince molar: siete coma veintiuno más el logaritmo de uno coma cinco, siete coma treinta y ocho.", muestra=3),
                    B("E hidrogenofosfato y fosfato: pKa tres.", muestra=4)]})

E.append(board("Al revés: quiero un pH, ¿qué cociente necesito?", [
    ("pH = pKa + log (cociente) → pH − pKa = log (cociente)", "Paso cuatro. Muchas veces me dan el pH y me piden cuánto mezclar. Parto de Henderson-Hasselbalch y paso el pKa restando."),
    (RES(F("n base", "n ácido") + " = 10^{pH − pKa}"), "Y quito el logaritmo con la tecla diez elevado a x: el cociente es diez elevado a pH menos pKa."),
    ("pH 7,00 con H₂PO₄⁻/HPO₄²⁻ (pKa 7,20): 10^{−0,20} = 0,63", "Ejemplo: pH siete con el fosfato de pKa siete coma veinte. Diez a la menos cero coma veinte: cero coma sesenta y tres. Por cada milimol de dihidrogenofosfato, cero coma sesenta y tres de hidrogenofosfato."),
    (PASO("Volúmenes: dos ecuaciones (1 = ácido, 2 = base)"), "Y si piden volúmenes, son dos incógnitas y dos ecuaciones."),
    (F("c₂·V₂", "c₁·V₁") + " = 10^{pH − pKa}   y   V₁ + V₂ = V", "La del pH: los milimoles de base entre los de ácido, igual a ese número. Y la del volumen total."),
    ("V₂ = m·V₁  →  V₁ + m·V₁ = (1 + m)·V₁ = V  →  V₁ = " + F("V", "1 + m"), "Se resuelve así: de la primera saco V dos igual a un número, m, por V uno. Lo meto en la segunda, saco factor común, y V uno es V entre uno más m. Y V dos, lo que falta. Y al final se comprueba metiendo los milimoles en Henderson-Hasselbalch.")],
    apartado="Paso 4 · Al revés: quiero un pH, ¿qué cociente necesito?"))

E.append(board("Las especies «raras», la Π y hasta cuándo aguanta", [
    ("Ka1 = " + F("[H₂PO₄⁻]·[H₃O⁺]", "[H₃PO₄]") + " → [H₃PO₄] = " + F("[H₂PO₄⁻]·[H₃O⁺]", "Ka1"), "Paso cinco. Si me piden todas las especies, el H tres O más del tampón, que ya sé por el pH, lo meto en las otras Ka. Por ejemplo, el fosfórico sale de la Ka uno: lo paso arriba y la Ka uno baja."),
    ("= " + F("0,10 · 4,0·10⁻⁸", "7,5·10⁻³") + " = 5,3·10⁻⁷ M", "Con pH siete coma cuatro: cero coma diez por cuatro por diez a la menos ocho, entre siete coma cinco por diez a la menos tres. Cinco coma tres por diez a la menos siete: casi nada."),
    ("NaH₂PO₄ → Na⁺ + H₂PO₄⁻ · Na₂HPO₄ → 2 Na⁺ + HPO₄²⁻", "Los cationes salen de cómo se rompen las sales. Ojo, que el hidrogenofosfato disódico da dos sodios."),
    ("Π = c_total · R · T     (R = 0,08206 atm·L/(mol·K))", "Y la presión osmótica: sumo todas las especies disueltas, también los sodios y los cloruros, y multiplico por R y por T."),
    (RES("Intervalo: pKa − 1 < pH < pKa + 1  (cociente entre 0,1 y 10)"), "Paso seis: el tampón funciona mientras el cociente está entre cero coma uno y diez: entre pKa menos uno y pKa más uno. Para elegir el par, el pKa más cerca del pH que quiero."),
    ("Capacidad = cuánto ácido o base aguanta (más concentrado y mitad y mitad → más)", "Y la capacidad es cuánto aguanta: más concentrado y más mitad y mitad, más capacidad.")],
    apartado="Paso 5 · Las especies «raras» de un tampón"))

E.append({"tipo": "pasos", "titulo": "La historia, momento a momento", "apartado": "La historia, momento a momento",
          "pasos": [{"titulo": "Lo que echo", "texto": "Cada disolución a **mmol** (M · mL). ¿Cuál es el ácido? La que tiene **un H más**."},
                    {"titulo": "Lo que reacciona", "texto": "**Nada**: son el mismo par. Solo si añaden HCl o NaOH, ese **sí** reacciona entero."},
                    {"titulo": "Lo que queda", "texto": "Un tampón → **pH = pKa + log(n_base/n_ácido)** con el pKa **del par**."}],
          "beats": [B("Y la historia de todos estos problemas. Lo que echo: cada disolución a milimoles, y miro cuál es el ácido, la que tiene un H más.", muestra=0),
                    B("Lo que reacciona: nada, porque son el mismo par. Solo si después echan ácido clorhídrico o sosa, ese sí reacciona entero.", muestra=1),
                    B("Y lo que queda es un tampón. Y si piden el pH de cada disolución por separado, eso es tipo A: ácido débil, base débil o anfótero. Vamos a por los problemas.", muestra=2)]})

# ======================= P10-10 =======================
E.append(lab("P10-10 · NaHCO₃ + Na₂CO₃", "P10-10: bicarbonato, carbonato y su mezcla",
    {"nombre": "150,0 mL NaHCO₃ 0,250 M", "ph": "pH 8,34"}, {"nombre": "100,0 mL Na₂CO₃ 0,300 M", "ph": "pH 11,90"},
    {"nombre": "Mezcla (250 mL)", "acido": "37,5 mmol HCO₃⁻", "base": "30,0 mmol CO₃²⁻", "ph": 10.23},
    beats_txt=["Problema diez diez, de octubre de dos mil veinticuatro. Primer vaso: ciento cincuenta mililitros de bicarbonato sódico cero coma doscientos cincuenta molar. El bicarbonato puede dar o coger un H: es anfótero.",
               "Segundo vaso: cien mililitros de carbonato sódico cero coma trescientos. El carbonato coge H del agua: es una base.",
               "Los mezclo. Bicarbonato y carbonato son el par del segundo H del carbónico: no reaccionan, conviven. Tampón con pKa dos, diez coma treinta y tres.",
               "Datos: pKa uno seis coma treinta y cinco, pKa dos diez coma treinta y tres. Me piden el pH de cada uno y el de la mezcla. Vamos a la pizarra, paso a paso."]))
E.append(board("P10-10 ① El bicarbonato solo (anfótero): las reacciones", [
    ("Ka1 = 10^{−6,35} = 4,47·10⁻⁷ · Ka2 = 10^{−10,33} = 4,68·10⁻¹¹", "Primero el bicarbonato solo. Paso los pKa a Ka: diez elevado a menos el pKa. Ka uno, cuatro coma cuarenta y siete por diez a la menos siete; Ka dos, cuatro coma sesenta y ocho por diez a la menos once."),
    ("HCO₃⁻ + H₂O ⇌ CO₃²⁻ + H₃O⁺        Ka2", "Como hace el profesor, escribo lo que hace el bicarbonato con el agua. Unos dan su H al agua: carbonato y H tres O más, con la Ka dos."),
    ("HCO₃⁻ + H₂O ⇌ H₂CO₃ + OH⁻        Kb = Kw/Ka1", "Otros le quitan un H al agua: ácido carbónico y OH menos, con una Kb que es Kw entre Ka uno."),
    ("H₃O⁺ + OH⁻ ⇌ 2 H₂O        1/Kw", "Y el H tres O más y el OH menos se encuentran y se hacen agua, con uno entre Kw."),
    (RX("2 HCO₃⁻ ⇌ H₂CO₃ + CO₃²⁻"), "Sumo las tres. Se tachan el agua, el H tres O más y el OH menos, y queda: dos bicarbonatos dan carbónico más carbonato."),
    (RES("K = Ka2 · " + F("Kw", "Ka1") + " · " + F("1", "Kw") + " = " + F("Ka2", "Ka1") + " = " + F("4,68·10⁻¹¹", "4,47·10⁻⁷") + " = 1,05·10⁻⁴"), "Y las K se multiplican: las Kw se van, y K es Ka dos entre Ka uno: uno coma cero cinco por diez a la menos cuatro.")]))
E.append(board("P10-10 ① El bicarbonato: tabla y x", [
    (ICE(["2 HCO₃⁻", "H₂CO₃", "CO₃²⁻"], ["0,250", "0", "0"], ["−2x", "+x", "+x"], ["0,250 − 2x", "x", "x"], "Principio (M)"), "La tabla. Al principio, cero coma doscientos cincuenta de bicarbonato y nada más. Se forman x de carbónico y x de carbonato, y por cada uno se gastan dos bicarbonatos: menos dos x."),
    ("1,05·10⁻⁴ = " + F("x²", "(0,250 − 2x)²") + "  →  √ :  0,0102 = " + F("x", "0,250 − 2x"), "Escribo la K: x al cuadrado entre cero coma doscientos cincuenta menos dos x, al cuadrado. Arriba y abajo hay cuadrados, así que hago la raíz a los dos lados: cero coma cero uno cero dos igual a x entre cero coma doscientos cincuenta menos dos x."),
    ("2,56·10⁻³ − 0,0205·x = x  →  2,56·10⁻³ = 1,020·x", "Paso el denominador multiplicando y reparto: dos coma cincuenta y seis por diez a la menos tres, menos cero coma cero dos cero cinco x, igual a x. Junto las x: uno coma cero veinte x."),
    (RES("x = 2,51·10⁻³ M"), "Divido: x, dos coma cincuenta y uno por diez a la menos tres molar."),
    ("[HCO₃⁻] = 0,250 − 2x = 0,245 M · [H₂CO₃] = [CO₃²⁻] = 2,51·10⁻³ M", "En el equilibrio: bicarbonato cero coma doscientos cuarenta y cinco, casi no se mueve; carbónico y carbonato, la x.")]))
E.append(board("P10-10 ① El bicarbonato: el pH", [
    ("Ka1 = " + F("[HCO₃⁻]·[H₃O⁺]", "[H₂CO₃]") + "  →  [H₃O⁺] = " + F("Ka1 · [H₂CO₃]", "[HCO₃⁻]"), "Ahora saco el H tres O más de la Ka uno, que ya tiene todo menos él. Paso el carbónico multiplicando y el bicarbonato dividiendo."),
    ("[H₃O⁺] = " + F("4,47·10⁻⁷ · 2,51·10⁻³", "0,245") + " = 4,57·10⁻⁹ M", "Cuatro coma cuarenta y siete por diez a la menos siete, por dos coma cincuenta y uno por diez a la menos tres, entre cero coma doscientos cuarenta y cinco: cuatro coma cincuenta y siete por diez a la menos nueve."),
    (RES("pH = −log(4,57·10⁻⁹) = 8,34"), "Y el pH, ocho coma treinta y cuatro."),
    ("Atajo de la diapositiva: pH = " + F("pKa1 + pKa2", "2") + " = " + F("6,35 + 10,33", "2") + " = 8,34 ✓", "Lo compruebo con la fórmula de la diapositiva: la media de los pKa, seis coma treinta y cinco más diez coma treinta y tres entre dos, ocho coma treinta y cuatro. La fórmula es el atajo de esta tabla: en el examen la puedes usar directamente.")]))
E.append(board("P10-10 ②③ El carbonato solo (base débil)", [
    ("Su ácido conjugado es HCO₃⁻ (Ka2): pKb = 14 − 10,33 = 3,67 → Kb = 2,14·10⁻⁴", "Ahora el carbonato. Su ácido conjugado es el bicarbonato, con Ka dos. Así que su pKb es catorce menos diez coma treinta y tres, tres coma sesenta y siete: Kb, dos coma catorce por diez a la menos cuatro."),
    (RX("CO₃²⁻ + H₂O ⇌ HCO₃⁻ + OH⁻"), "La reacción: el carbonato le quita un H al agua y queda bicarbonato y OH menos."),
    (ICE(["CO₃²⁻", "HCO₃⁻", "OH⁻"], ["0,300", "0", "0"], ["−x", "+x", "+x"], ["0,300 − x", "x", "x"]), "La tabla: cero coma trescientos al inicio, se rompen x, y salen x de bicarbonato y x de OH menos."),
    ("Kb = " + F("[HCO₃⁻]·[OH⁻]", "[CO₃²⁻]") + " = " + F("x · x", "0,300 − x"), "La Kb: x por x entre cero coma trescientos menos x."),
    ("¿Quito la x? 100·Kb = 0,0214 es solo ~14 veces menor que 0,300 → NO", "¿Puedo quitar la x de abajo? Cien Kb es cero coma cero dos uno cuatro: menor que cero coma trescientos, pero solo unas catorce veces. Para no equivocarme, no la quito."),
    ("x² = Kb·(0,300 − x)  →  x² + Kb·x − Kb·0,300 = 0", "Paso el paréntesis multiplicando, reparto, y lo paso todo a un lado: una ecuación de segundo grado.")]))
E.append(board("P10-10 ③ El carbonato: segundo grado y pH", [
    ("x = " + F("−b + √(b² − 4·a·c)", "2") + "   con a = 1, b = Kb, c = −Kb·0,300", "Con la fórmula de segundo grado: a es uno, b es la Kb, y el número suelto, menos Kb por cero coma trescientos. Me quedo con el más, porque con el menos la x saldría negativa."),
    ("x = " + F("−2,14·10⁻⁴ + √((2,14·10⁻⁴)² + 4 · 2,14·10⁻⁴ · 0,300)", "2"), "Sustituyo: menos dos coma catorce por diez a la menos cuatro, más la raíz de su cuadrado más cuatro por dos coma catorce por diez a la menos cuatro por cero coma trescientos, todo entre dos."),
    (RES("x = [OH⁻] = 7,90·10⁻³ M"), "Sale siete coma noventa por diez a la menos tres. Ojo: esta x es el OH menos."),
    (RES("pOH = 2,10  →  pH = 14 − 2,10 = 11,90"), "Así que primero el pOH, dos coma diez, y el pH, catorce menos eso: once coma noventa.")]))
E.append(board("P10-10 ④⑤ La mezcla: un tampón", [
    ("150,0 mL · 0,250 M = 37,5 mmol HCO₃⁻ (ácido)", "Ahora la mezcla. Milimoles: ciento cincuenta por cero coma doscientos cincuenta, treinta y siete coma cinco de bicarbonato. Es el ácido del par, el que tiene un H más."),
    ("100,0 mL · 0,300 M = 30,0 mmol CO₃²⁻ (base)", "Cien por cero coma trescientos: treinta milimoles de carbonato, la base."),
    ("No reaccionan: par HCO₃⁻/CO₃²⁻ → pKa2", "No reaccionan, y el par es el del segundo H: pKa dos."),
    ("pH = 10,33 + log " + F("30,0", "37,5") + " = 10,33 − 0,10", "Henderson-Hasselbalch: diez coma treinta y tres más el logaritmo de treinta entre treinta y siete coma cinco, que es menos cero coma diez."),
    (RES("pH mezcla = 10,23"), "pH de la mezcla: diez coma veintitrés. Un poco menos que el pKa, porque hay algo más de ácido que de base."),
    (PEQ("NaHCO₃ 8,34 · Na₂CO₃ 11,90 · mezcla 10,23 · Antes de usar un pKa: ¿qué par tengo?"), "Resumen: ocho coma treinta y cuatro, once coma noventa y diez coma veintitrés. Y lo que te llevas: el bicarbonato solo es anfótero, el carbonato solo es una base con Kw entre Ka dos, y juntos, un tampón con pKa dos.")]))
E.append(board("T10-6.8 · El NaHCO₃, ¿tiene capacidad reguladora?", [
    ("NaHCO₃ solo (37,5 mmol, pH 8,34) + 1 mmol HCl:", "Y aquí cae una pregunta de teoría de examen: el bicarbonato tiene pH igual a la media de los pKa, sea cual sea su concentración. ¿Tiene capacidad reguladora? Probemos con los números. Al bicarbonato solo le echo un milimol de ácido clorhídrico."),
    (RX("HCO₃⁻ + H₃O⁺ → H₂CO₃ + H₂O"), "Se lo come el bicarbonato y fabrica ácido carbónico."),
    ("quedan 36,5 HCO₃⁻ + 1 H₂CO₃ (par del 1.er H) → pH = 6,35 + log " + F("36,5", "1") + " = 7,91", "Quedan treinta y seis coma cinco de bicarbonato y uno de carbónico. Ese par es el del primer H: seis coma treinta y cinco más el logaritmo de treinta y seis coma cinco, siete coma noventa y uno. Baja cero coma cuarenta y tres."),
    ("Mezcla (37,5 HCO₃⁻ + 30,0 CO₃²⁻) + 1 mmol HCl:  CO₃²⁻ + H₃O⁺ → HCO₃⁻ + H₂O", "Ahora a la mezcla le echo lo mismo. Se lo come el carbonato y fabrica bicarbonato."),
    ("pH = 10,33 + log " + F("29,0", "38,5") + " = 10,21   (baja 0,02)", "Veintinueve de carbonato y treinta y ocho coma cinco de bicarbonato: diez coma veintiuno. Baja solo cero coma cero dos."),
    (RES("Sí, algo, pero POCA: al principio no hay H₂CO₃ ni CO₃²⁻ y 8,3 está fuera de pKa ± 1"), "Respuesta: sí, algo, pero poca. Al principio no hay ni carbónico ni carbonato, así que la primera gota cambia mucho el cociente; y ocho coma tres está a dos unidades de los dos pKa. Que el pH no dependa de la concentración solo dice dónde está, no cuánto aguanta. Ojo: esta respuesta es razonada en tus apuntes; el PDF del profesor no la trae.")],
    apartado="Pregunta de teoría · T10-6.8 · El NaHCO₃, ¿tiene capacidad reguladora?"))

# ======================= P10-11 =======================
E.append(lab("P10-11 · El mismo tampón fosfato por dos caminos", "P10-11: fosfato por dos caminos",
    {"nombre": "100 mL NaH₂PO₄ 0,550 M (A)", "ph": "55 mmol"}, {"nombre": "200 mL Na₂HPO₄ 0,350 M (B)", "ph": "70 mmol"},
    {"nombre": "Camino 1: hasta 500 mL", "acido": "55 mmol H₂PO₄⁻", "base": "70 mmol HPO₄²⁻", "ph": 7.30},
    beats_txt=["Problema diez once, de prácticas, julio de dos mil veinticuatro. Botella A: dihidrogenofosfato sódico cero coma quinientos cincuenta. Cien mililitros son cincuenta y cinco milimoles.",
               "Botella B: hidrogenofosfato disódico cero coma trescientos cincuenta. Doscientos mililitros, setenta milimoles. Es el par del segundo H, pKa dos, siete coma veinte. Y también hay ácido clorhídrico dos molar.",
               "Camino uno: mezclo A y B y llevo hasta quinientos mililitros. No reaccionan: tampón.",
               "Camino dos: llegar al mismo pH y a la misma concentración partiendo de una sola botella y ácido clorhídrico. Solo puede ser con la B: el ácido clorhídrico convierte hidrogenofosfato en dihidrogenofosfato. Con la A lo llevaría a fosfórico, que es otro par. Y luego, la trampa: ¿tienen la misma presión osmótica?"]))
E.append(board("P10-11 ①②③ Camino 1 y cuánto de B", [
    ("① pH = 7,20 + log " + F("70", "55") + " = 7,20 + 0,105 = 7,30", "Uno: pH del camino uno. Siete coma veinte más el logaritmo de setenta entre cincuenta y cinco, cero coma ciento cinco: siete coma treinta."),
    ("② " + F("55 + 70", "500") + " = 0,250 M de tampón  (0,110 M H₂PO₄⁻ y 0,140 M HPO₄²⁻)", "Dos: concentración de tampón. Ciento veinticinco milimoles entre quinientos mililitros: cero coma doscientos cincuenta molar."),
    ("Camino 2:", "Camino dos. Ahora todo el fosfato tiene que salir de la botella B."),
    (RX("HPO₄²⁻ + H₃O⁺ → H₂PO₄⁻ + H₂O   (del todo)"), "Y el ácido clorhídrico, que es fuerte, reacciona del todo: cada H tres O más convierte un hidrogenofosfato en dihidrogenofosfato. Y deja un cloruro suelto."),
    (RES("③ V_B = " + F("125 mmol", "0,350 M") + " = 357 mL"), "Tres: necesito los mismos ciento veinticinco milimoles de fosfato. Entre cero coma trescientos cincuenta: trescientos cincuenta y siete mililitros de B.")]))
E.append(board("P10-11 ④ ¿Cuánto HCl?", [
    ("HCl necesario = H₂PO₄⁻ que quiero fabricar", "Cuatro: el ácido clorhídrico. Cada milimol fabrica un milimol de dihidrogenofosfato, así que necesito tantos como dihidrogenofosfato quiera tener. ¿Cuánto? Sé el pH y el total."),
    (F("HPO₄²⁻", "H₂PO₄⁻") + " = 10^{7,30 − 7,20} = 10^{0,10} = 1,259", "El cociente: diez a la cero coma diez, uno coma doscientos cincuenta y nueve. Por cada milimol de dihidrogenofosfato, uno coma doscientos cincuenta y nueve de hidrogenofosfato."),
    ("1 + 1,259 = 2,259 «partes» = 125 mmol", "Entre los dos son dos coma doscientas cincuenta y nueve partes, y suman ciento veinticinco milimoles."),
    ("H₂PO₄⁻ = " + F("125", "2,259") + " = 55,3 mmol · HPO₄²⁻ = 125 − 55,3 = 69,7 mmol", "Una parte, el dihidrogenofosfato: ciento veinticinco entre dos coma doscientos cincuenta y nueve, cincuenta y cinco coma tres. Y el hidrogenofosfato, sesenta y nueve coma siete."),
    (RES("V_HCl = " + F("55,3 mmol", "2,0 M") + " = 27,7 mL   (y agua hasta 500 mL)"), "El ácido clorhídrico: cincuenta y cinco coma tres entre dos molar, veintisiete coma siete mililitros. Y agua hasta quinientos.")]))
E.append(board("P10-11 ⑤⑥ La trampa: la presión osmótica", [
    (RX("NaH₂PO₄ → Na⁺ + H₂PO₄⁻ · Na₂HPO₄ → 2 Na⁺ + HPO₄²⁻"), "Cinco: presión osmótica del camino uno. Las sales se rompen enteras. Ojo: el hidrogenofosfato disódico da dos sodios."),
    ("Na⁺ = 55 + 2·70 = 195 · H₂PO₄⁻ 55 · HPO₄²⁻ 70 → " + F("320 mmol", "500 mL") + " = 0,640 M", "Sodio: cincuenta y cinco más dos por setenta, ciento noventa y cinco. Más cincuenta y cinco y setenta: trescientos veinte milimoles en quinientos mililitros, cero coma seiscientos cuarenta molar."),
    (RES("Π₁ = 0,640 · 0,08206 · 298,15 = 15,7 atm"), "Por R y por T: quince coma siete atmósferas."),
    ("Na⁺ = 2·125 = 250 · Cl⁻ 55,3 · H₂PO₄⁻ 55,3 · HPO₄²⁻ 69,7 → " + F("430", "500") + " = 0,861 M", "Seis: camino dos. Todo el fosfato venía del disódico: doscientos cincuenta de sodio. Y el ácido clorhídrico dejó cincuenta y cinco coma tres de cloruro. Sumando: cuatrocientos treinta milimoles, cero coma ochocientos sesenta y uno molar."),
    (RES("Π₂ = 0,861 · 0,08206 · 298,15 = 21,0 atm"), "Veintiuna atmósferas."),
    (PEQ("NO tienen la misma Π: mismo pH y misma concentración ≠ misma disolución (el camino 2 deja NaCl de más)"), "Así que no: mismo pH y misma concentración de tampón no es la misma disolución. Por cada dihidrogenofosfato fabricado con ácido clorhídrico queda un cloruro, y el sodio sigue ahí: cloruro sódico de más.")]))

# ======================= P10-12 =======================
E.append(lab("P10-12 · Trietilamina y cloruro de trietilamonio", "P10-12: una base débil y su sal",
    {"nombre": "(CH₃CH₂)₃N 0,230 M", "ph": "pH 12,06"}, {"nombre": "(CH₃CH₂)₃NH⁺Cl⁻ 0,360 M", "ph": "pH 5,61"},
    {"nombre": "500 mL de pH 10,00", "acido": "142,9 mmol (CH₃CH₂)₃NH⁺", "base": "23,7 mmol (CH₃CH₂)₃N", "ph": 10.00},
    beats_txt=["Problema diez doce, de dos mil veintitrés. Trietilamina cero coma doscientos treinta: una base débil, como el amoníaco, con pKb tres coma veintidós.",
               "Cloruro de trietilamonio cero coma trescientos sesenta: su sal. El trietilamonio es su ácido conjugado, un ácido débil.",
               "Juntos, tampón. Y como es una base, el pKa del par es catorce menos tres coma veintidós: diez coma setenta y ocho.",
               "Me piden el pH de cada una, y qué volúmenes mezclar para quinientos mililitros de pH diez. Como diez está por debajo del pKa, necesito más ácido que base."]))
E.append(board("P10-12 ① La trietilamina sola", [
    ("Kb = 10^{−3,22} = 6,03·10⁻⁴", "Uno: la trietilamina. Kb, diez a la menos tres coma veintidós: seis coma cero tres por diez a la menos cuatro."),
    (RX("(CH₃CH₂)₃N + H₂O ⇌ (CH₃CH₂)₃NH⁺ + OH⁻"), "La reacción: la amina le quita un H al agua: trietilamonio y OH menos."),
    (ICE(["(CH₃CH₂)₃N", "(CH₃CH₂)₃NH⁺", "OH⁻"], ["0,230", "0", "0"], ["−x", "+x", "+x"], ["0,230 − x", "x", "x"]), "La tabla: cero coma doscientos treinta, menos x; salen x y x."),
    ("Kb = " + F("x · x", "0,230 − x") + "   ¿Quito la x? 100·Kb = 0,0603, no ≪ 0,230 → NO", "La Kb, x por x entre cero coma doscientos treinta menos x. ¿Quito la x? Cien Kb es cero coma cero seis cero tres: no es mucho menor que cero coma doscientos treinta. Se rompe bastante. No la quito."),
    ("x² + Kb·x − Kb·0,230 = 0 → x = " + F("−6,03·10⁻⁴ + √((6,03·10⁻⁴)² + 4 · 6,03·10⁻⁴ · 0,230)", "2"), "Paso el paréntesis multiplicando, todo a un lado, y fórmula de segundo grado: menos seis coma cero tres por diez a la menos cuatro, más la raíz de su cuadrado más cuatro por la Kb por cero coma doscientos treinta, entre dos."),
    (RES("x = [OH⁻] = 0,0115 M → pOH = 1,94 → pH = 12,06"), "Sale cero coma cero ciento quince de OH menos. pOH uno coma noventa y cuatro, y pH doce coma cero seis.")]))
E.append(board("P10-12 ② El trietilamonio solo", [
    ("Ka = 10^{−10,78} = 1,66·10⁻¹¹", "Dos: el trietilamonio. Su Ka, diez a la menos diez coma setenta y ocho: uno coma sesenta y seis por diez a la menos once."),
    (RX("(CH₃CH₂)₃NH⁺ + H₂O ⇌ (CH₃CH₂)₃N + H₃O⁺"), "Reacción: da su H al agua: trietilamina y H tres O más."),
    (ICE(["(CH₃CH₂)₃NH⁺", "(CH₃CH₂)₃N", "H₃O⁺"], ["0,360", "0", "0"], ["−x", "+x", "+x"], ["0,360 − x", "x", "x"]), "Tabla: cero coma trescientos sesenta menos x, x, x."),
    ("Ka = " + F("x · x", "0,360 − x") + "   ¿Quito la x? 0,360 ≫ 100·Ka = 1,66·10⁻⁹ → SÍ", "¿Quito la x? Sí: cero coma trescientos sesenta es muchísimo mayor que cien Ka. Se rompe tan poco que restar x no cambia nada."),
    ("x² = Ka · 0,360  →  x = √(1,66·10⁻¹¹ · 0,360) = 2,44·10⁻⁶ M", "Queda x al cuadrado igual a Ka por cero coma trescientos sesenta, y la raíz: dos coma cuarenta y cuatro por diez a la menos seis."),
    (RES("x = [H₃O⁺] → pH = −log(2,44·10⁻⁶) = 5,61"), "Esta x es el H tres O más: pH cinco coma sesenta y uno.")]))
E.append(board("P10-12 ③④ Los volúmenes para pH 10,00", [
    ("③ " + F("n (CH₃CH₂)₃N", "n (CH₃CH₂)₃NH⁺") + " = 10^{10,00 − 10,78} = 0,166", "Tres: el cociente. La base, que es la amina, arriba. Diez a la menos cero coma setenta y ocho: cero coma ciento sesenta y seis."),
    ("④ " + F("0,230·V₁", "0,360·V₂") + " = 0,166  →  0,230·V₁ = 0,166 · 0,360·V₂ = 0,0598·V₂", "Cuatro: los volúmenes, V uno de amina y V dos de la sal. La del pH: cero coma doscientos treinta V uno entre cero coma trescientos sesenta V dos, igual a cero coma ciento sesenta y seis. Paso el denominador arriba: cero coma cero cinco nueve ocho V dos."),
    ("V₁ = " + F("0,0598", "0,230") + "·V₂ = 0,260·V₂", "Divido entre cero coma doscientos treinta: V uno es cero coma doscientos sesenta V dos."),
    ("V₁ + V₂ = 500 → 0,260·V₂ + V₂ = 1,260·V₂ = 500", "La del volumen: V uno más V dos, quinientos. Uno coma doscientos sesenta V dos igual a quinientos."),
    (RES("V₂ = " + F("500", "1,260") + " = 397 mL de sal · V₁ = 500 − 397 = 103 mL de amina"), "V dos, trescientos noventa y siete mililitros de la sal; V uno, ciento tres de trietilamina."),
    ("Comprobación: 23,7 mmol y 142,9 mmol → 10,78 + log " + F("23,7", "142,9") + " = 10,00 ✓", "Comprobación: ciento tres por cero coma doscientos treinta, veintitrés coma siete; trescientos noventa y siete por cero coma trescientos sesenta, ciento cuarenta y dos coma nueve. Diez coma setenta y ocho menos cero coma setenta y ocho: diez. Lo que te llevas: con una base débil, el pKa del tampón es catorce menos el pKb, y la base va arriba.")]))

# ======================= P10-13 =======================
E.append(lab("P10-13 · Ácido succínico, hidrogenosuccinato y su mezcla", "P10-13: un diprótico y su anfótero",
    {"nombre": "300 mL H₂C₄H₄O₄ 0,500 M", "ph": "pH 2,3"}, {"nombre": "500 mL NaHC₄H₄O₄ 0,300 M", "ph": "pH 4,9"},
    {"nombre": "Mezcla (800 mL)", "acido": "150 mmol H₂C₄H₄O₄", "base": "150 mmol HC₄H₄O₄⁻", "ph": 4.2},
    beats_txt=["Problema diez trece, de diciembre de dos mil dieciocho. Ácido succínico cero coma quinientos: diprótico, con pKa uno cuatro coma dos y pKa dos cinco coma seis. Para su pH, solo la Ka uno.",
               "Hidrogenosuccinato sódico cero coma trescientos: el de en medio, anfótero.",
               "Mezclo trescientos mililitros del primero y quinientos del segundo: el par del primer H, pKa uno.",
               "Me piden los tres pH. Vamos uno a uno."]))
E.append(board("P10-13 ① El ácido succínico solo", [
    ("Ka1 = 10^{−4,2} = 6,3·10⁻⁵", "Uno: el succínico. Ka uno, seis coma tres por diez a la menos cinco."),
    (RX("H₂C₄H₄O₄ + H₂O ⇌ HC₄H₄O₄⁻ + H₃O⁺"), "Reacción: suelta su primer H al agua."),
    (ICE(["H₂C₄H₄O₄", "HC₄H₄O₄⁻", "H₃O⁺"], ["0,500", "0", "0"], ["−x", "+x", "+x"], ["0,500 − x", "x", "x"]), "Tabla: cero coma quinientos menos x, x, x."),
    ("Ka1 = " + F("x · x", "0,500 − x") + "   ¿Quito la x? 0,500 ≫ 100·Ka1 = 6,3·10⁻³ → SÍ", "¿Quito la x? Sí: cero coma quinientos es mucho mayor que cien Ka uno."),
    ("x = √(6,3·10⁻⁵ · 0,500) = 5,6·10⁻³ M", "x es la raíz de Ka uno por cero coma quinientos: cinco coma seis por diez a la menos tres."),
    (RES("pH = −log(5,6·10⁻³) = 2,25 ≈ 2,3"), "pH dos coma veinticinco, que con los decimales del enunciado es dos coma tres.")]))
E.append(board("P10-13 ② El hidrogenosuccinato (anfótero)", [
    ("Ka1 = 6,31·10⁻⁵ · Ka2 = 10^{−5,6} = 2,51·10⁻⁶", "Dos: el anfótero. Las dos Ka: seis coma treinta y uno por diez a la menos cinco, y dos coma cincuenta y uno por diez a la menos seis."),
    ("HC₄H₄O₄⁻ + H₂O ⇌ C₄H₄O₄²⁻ + H₃O⁺ (Ka2) · HC₄H₄O₄⁻ + H₂O ⇌ H₂C₄H₄O₄ + OH⁻ (Kw/Ka1) · H₃O⁺ + OH⁻ ⇌ 2 H₂O (1/Kw)", "Igual que con el bicarbonato: unos dan su H, con Ka dos; otros lo cogen, con Kw entre Ka uno; y el H tres O más y el OH menos se hacen agua."),
    (RX("2 HC₄H₄O₄⁻ ⇌ H₂C₄H₄O₄ + C₄H₄O₄²⁻"), "Sumadas: dos hidrogenosuccinatos dan succínico más succinato."),
    ("K = " + F("Ka2", "Ka1") + " = " + F("2,51·10⁻⁶", "6,31·10⁻⁵") + " = 0,0398", "K es Ka dos entre Ka uno: cero coma cero tres nueve ocho."),
    (ICE(["2 HC₄H₄O₄⁻", "H₂C₄H₄O₄", "C₄H₄O₄²⁻"], ["0,300", "0", "0"], ["−2x", "+x", "+x"], ["0,300 − 2x", "x", "x"], "Principio (M)"), "La tabla: cero coma trescientos menos dos x, x y x.")]))
E.append(board("P10-13 ② Hidrogenosuccinato: x y pH", [
    ("0,0398 = " + F("x²", "(0,300 − 2x)²") + "  →  √ :  0,200 = " + F("x", "0,300 − 2x"), "La K: x al cuadrado entre cero coma trescientos menos dos x al cuadrado. Raíz a los dos lados: cero coma doscientos igual a x entre cero coma trescientos menos dos x."),
    ("0,0599 − 0,399·x = x  →  0,0599 = 1,399·x  →  x = 0,0428 M", "Paso multiplicando: cero coma cero cinco nueve nueve menos cero coma trescientos noventa y nueve x igual a x. Junto: uno coma trescientos noventa y nueve x. x es cero coma cero cuatro dos ocho."),
    ("[HC₄H₄O₄⁻] = 0,300 − 2x = 0,214 M · [H₂C₄H₄O₄] = [C₄H₄O₄²⁻] = 0,0428 M", "Quedan cero coma doscientos catorce de hidrogenosuccinato, y cero coma cero cuatro dos ocho de cada uno de los otros. Aquí sí se mueve bastante, porque los dos pKa están muy cerca."),
    ("[H₃O⁺] = " + F("Ka1 · [H₂C₄H₄O₄]", "[HC₄H₄O₄⁻]") + " = " + F("6,31·10⁻⁵ · 0,0428", "0,214") + " = 1,26·10⁻⁵ M", "El H tres O más, de la Ka uno: seis coma treinta y uno por diez a la menos cinco por cero coma cero cuatro dos ocho, entre cero coma doscientos catorce. Uno coma veintiséis por diez a la menos cinco."),
    (RES("pH = 4,90   ✓ " + F("4,2 + 5,6", "2") + " = 4,9"), "pH cuatro coma noventa. Y con el atajo: cuatro coma dos más cinco coma seis entre dos, cuatro coma nueve.")]))
E.append(board("P10-13 ③ La mezcla", [
    ("300 mL · 0,500 = 150 mmol H₂C₄H₄O₄ (ácido)", "Tres: la mezcla. Trescientos por cero coma quinientos: ciento cincuenta milimoles de succínico, el ácido."),
    ("500 mL · 0,300 = 150 mmol HC₄H₄O₄⁻ (base)", "Quinientos por cero coma trescientos: ciento cincuenta de hidrogenosuccinato, la base."),
    (RES("pH = 4,2 + log " + F("150", "150") + " = 4,2 + 0 = 4,2"), "Mitad y mitad: el logaritmo de uno es cero, y el pH es justo el pKa uno: cuatro coma dos."),
    (PEQ("H₂A + HA⁻ → pKa1 · HA⁻ + A²⁻ → pKa2 · mitad y mitad → pH = pKa"), "Lo que te llevas: el ácido y el de en medio, pKa uno. El de en medio y el último, pKa dos. Y mitad y mitad, pH igual a pKa.")]))

# ======================= P10-14 =======================
E.append(lab("P10-14 · Qué volúmenes para pH 7", "P10-14: fosfatos para un litro de pH 7",
    {"nombre": "KH₂PO₄ 0,250 M (ácido)", "ph": "V₁ = ?"}, {"nombre": "K₂HPO₄ 0,320 M (base)", "ph": "V₂ = ?"},
    {"nombre": "1,000 L de pH 7,00", "acido": "0,1675 mol H₂PO₄⁻", "base": "0,1056 mol HPO₄²⁻", "ph": 7.00},
    beats_txt=["Problema diez catorce, de febrero de dos mil dieciocho. Dihidrogenofosfato potásico cero coma doscientos cincuenta: es el ácido.",
               "Hidrogenofosfato dipotásico cero coma trescientos veinte: la base. Par del segundo H: de las tres Ka que dan, solo me hace falta la Ka dos, pKa siete coma veinte.",
               "Quiero un litro de pH siete. Como siete está un poco por debajo del pKa, necesito más ácido que base.",
               "Dos incógnitas, los dos volúmenes, y dos ecuaciones."]))
E.append(board("P10-14 ①② El cociente y los volúmenes", [
    ("① " + F("n (HPO₄²⁻)", "n (H₂PO₄⁻)") + " = 10^{7,00 − 7,20} = 10^{−0,20} = 0,630", "Uno: el cociente, diez a la menos cero coma veinte: cero coma seiscientos treinta."),
    ("② " + F("0,320·V₂", "0,250·V₁") + " = 0,630  →  0,320·V₂ = 0,630 · 0,250·V₁ = 0,1575·V₁", "Dos: la ecuación del pH. Cero coma trescientos veinte V dos entre cero coma doscientos cincuenta V uno, igual a cero coma seiscientos treinta. Paso abajo multiplicando: cero coma ciento cincuenta y siete cinco V uno."),
    ("V₂ = " + F("0,1575", "0,320") + "·V₁ = 0,492·V₁", "Divido entre cero coma trescientos veinte: V dos es cero coma cuatrocientos noventa y dos V uno."),
    ("V₁ + 0,492·V₁ = 1,492·V₁ = 1,000 L", "La del volumen: V uno más cero coma cuatrocientos noventa y dos V uno, uno coma cuatrocientos noventa y dos V uno, igual a un litro."),
    (RES("V₁ = " + F("1,000", "1,492") + " = 0,670 L de KH₂PO₄ · V₂ = 0,330 L de K₂HPO₄"), "V uno, cero coma seiscientos setenta litros del ácido; V dos, cero coma trescientos treinta de la base."),
    ("Comprobación: 0,1675 mol y 0,1056 mol → 7,20 + log " + F("0,1056", "0,1675") + " = 7,20 − 0,20 = 7,00 ✓", "Comprobación: cero coma ciento sesenta y siete cinco moles de ácido y cero coma ciento cinco seis de base: siete coma veinte menos cero coma veinte, siete. Y tiene sentido: pH por debajo del pKa, más ácido que base.")]))

# ======================= P10-15 =======================
E.append(lab("P10-15 · Acético, acetato al 5 % y HCl para pH 5", "P10-15: acético, acetato y un poco de HCl",
    {"nombre": "60,0 mL acético 0,150 M", "ph": "pH 2,79"}, {"nombre": "40,0 mL acetato al 5,00 %", "ph": "pH 9,27"},
    {"nombre": "Mezcla (100 mL)", "acido": "9,0 mmol CH₃COOH", "base": "24,4 mmol CH₃COO⁻", "ph": 5.19, "color2": "#ffe0e0"},
    extra={"nombre": "HCl 1,000 M", "ph": 5.00, "color": "#ffc9c9", "nota": "CH₃COO⁻ + H₃O⁺ → CH₃COOH"},
    beats_txt=["Problema diez quince, de septiembre de dos mil diecisiete. Ácido acético cero coma ciento cincuenta, con pKa cuatro coma setenta y seis.",
               "Y acetato sódico al cinco por ciento: cinco gramos en cien mililitros, cincuenta gramos por litro. Entre su masa molar, ochenta y dos, cero coma seiscientos diez molar.",
               "Mezclo sesenta mililitros del primero con cuarenta del segundo: tampón.",
               "Y luego me piden cuántos mililitros de ácido clorhídrico uno molar hay que añadir para llegar a pH cinco.",
               "El ácido clorhídrico es fuerte: reacciona del todo con el acetato y lo convierte en acético. El pH baja de cinco coma diecinueve a cinco.",
               "Vamos con todas las cuentas."]))
E.append(board("P10-15 ① El acético solo", [
    ("Ka = 10^{−4,76} = 1,74·10⁻⁵", "Uno: el acético. Ka, uno coma setenta y cuatro por diez a la menos cinco."),
    (RX("CH₃COOH + H₂O ⇌ CH₃COO⁻ + H₃O⁺"), "Reacción: suelta su H al agua."),
    (ICE(["CH₃COOH", "CH₃COO⁻", "H₃O⁺"], ["0,150", "0", "0"], ["−x", "+x", "+x"], ["0,150 − x", "x", "x"]), "Tabla: cero coma ciento cincuenta menos x, x, x."),
    ("Ka = " + F("x · x", "0,150 − x") + "   0,150 ≫ 100·Ka = 1,74·10⁻³ → quito la x", "La Ka. ¿Quito la x? Sí: cero coma ciento cincuenta es mucho mayor que cien Ka."),
    (RES("x = √(1,74·10⁻⁵ · 0,150) = 1,61·10⁻³ M → pH = 2,79"), "x, la raíz de Ka por cero coma ciento cincuenta: uno coma sesenta y uno por diez a la menos tres. pH dos coma setenta y nueve.")]))
E.append(board("P10-15 ② El acetato solo", [
    ("pKb = 14 − 4,76 = 9,24 → Kb = 10^{−9,24} = 5,75·10⁻¹⁰", "Dos: el acetato. pKb, catorce menos cuatro coma setenta y seis, nueve coma veinticuatro. Kb, cinco coma setenta y cinco por diez a la menos diez."),
    (RX("CH₃COO⁻ + H₂O ⇌ CH₃COOH + OH⁻"), "Reacción: le quita un H al agua y queda OH menos."),
    (ICE(["CH₃COO⁻", "CH₃COOH", "OH⁻"], ["0,610", "0", "0"], ["−x", "+x", "+x"], ["0,610 − x", "x", "x"]), "Tabla: cero coma seiscientos diez menos x, x, x."),
    ("Kb = " + F("x · x", "0,610 − x") + "   0,610 ≫ 100·Kb → quito la x", "Se rompe poquísimo: quito la x."),
    ("x = √(5,75·10⁻¹⁰ · 0,610) = 1,87·10⁻⁵ M de OH⁻", "x, la raíz de Kb por cero coma seiscientos diez: uno coma ochenta y siete por diez a la menos cinco. Y es OH menos."),
    (RES("pOH = 4,73 → pH = 14 − 4,73 = 9,27"), "pOH cuatro coma setenta y tres, y pH nueve coma veintisiete. El profesor da nueve coma veinticuatro: es redondeo.")]))
E.append(board("P10-15 ③ La mezcla", [
    ("60,0 mL · 0,150 = 9,0 mmol CH₃COOH · 40,0 mL · 0,610 = 24,4 mmol CH₃COO⁻", "Tres: la mezcla. Sesenta por cero coma ciento cincuenta, nueve milimoles de acético. Cuarenta por cero coma seiscientos diez, veinticuatro coma cuatro de acetato."),
    (RES("pH = 4,76 + log " + F("24,4", "9,0") + " = 4,76 + 0,43 = 5,19"), "Henderson-Hasselbalch: cuatro coma setenta y seis más el logaritmo de dos coma setenta y uno, cero coma cuarenta y tres. Cinco coma diecinueve.")]))
E.append(board("P10-15 ④ El HCl para llegar a pH 5,0", [
    (RX("CH₃COO⁻ + H₃O⁺ → CH₃COOH + H₂O   (del todo)"), "Cuatro: echo y milimoles de ácido clorhídrico. Reacciona del todo con el acetato."),
    (TAB([["", "CH₃COO⁻", "H₃O⁺", "CH₃COOH"], ["Antes (mmol)", "24,4", "y", "9,0"], ["Después", "24,4 − y", "0", "9,0 + y"]]), "La tabla de antes y después: el acetato baja a veinticuatro coma cuatro menos y, el H tres O más se gasta entero, y el acético sube a nueve más y."),
    ("5,0 = 4,76 + log " + F("24,4 − y", "9,0 + y") + "  →  log " + F("24,4 − y", "9,0 + y") + " = 0,24", "Henderson-Hasselbalch con lo que queda, igualado a cinco. Paso el cuatro coma setenta y seis restando: el logaritmo vale cero coma veinticuatro."),
    (F("24,4 − y", "9,0 + y") + " = 10^{0,24} = 1,738", "Quito el logaritmo: diez a la cero coma veinticuatro, uno coma setecientos treinta y ocho."),
    ("24,4 − y = 1,738·(9,0 + y) = 15,64 + 1,738·y", "Paso el paréntesis arriba multiplicando: quince coma sesenta y cuatro más uno coma setecientos treinta y ocho y."),
    ("24,4 − 15,64 = 1,738·y + y  →  8,76 = 2,738·y", "Las y a un lado y los números al otro: ocho coma setenta y seis igual a dos coma setecientos treinta y ocho y."),
    (RES("y = " + F("8,76", "2,738") + " = 3,20 mmol → 3,20 mL de HCl 1,000 M"), "y, tres coma veinte milimoles. Como es uno molar, un milimol en cada mililitro: tres coma veinte mililitros."),
    ("Comprobación: 21,2 CH₃COO⁻ y 12,2 CH₃COOH → 4,76 + log " + F("21,2", "12,2") + " = 5,00 ✓", "Comprobación: quedan veintiuno coma dos de acetato y doce coma dos de acético: cinco. Lo que te llevas: el ácido clorhídrico que echas a un tampón fabrica ácido débil: resta de la base y suma al ácido.")]))
E.append(board("«¿Cómo funciona un tampón?» (T10-6.4, 6.5, 6.7, 6.10, 6.13, 6.14)", [
    ("Contiene a la vez un ácido débil (HA) y su base conjugada (A⁻) en cantidades parecidas", "Y aquí va la pregunta que más cae, seis veces: cómo funciona un tampón. La respuesta modelo: contiene a la vez un ácido débil y su base conjugada, en cantidades parecidas."),
    (RX("Si añado ácido:  A⁻ + H₃O⁺ → HA + H₂O"), "Si se añade un ácido, la base conjugada lo neutraliza."),
    (RX("Si añado base:  HA + OH⁻ → A⁻ + H₂O"), "Si se añade una base, el ácido débil la neutraliza."),
    (RES("Solo cambia un poco el cociente → pH = pKa + log " + F("[A⁻]", "[HA]")), "Lo añadido no queda libre: solo cambia un poco el cociente, y por Henderson-Hasselbalch el pH varía muy poco. Funciona mientras el cociente esté entre cero coma uno y diez. Pon las dos reacciones y la ecuación: es lo que puntúa."),
    (TAB([["Echo…", "En 100 mL de agua", "En el tampón del P10-15"], ["1 mmol HCl", "[H₃O⁺] = 0,01 M → pH 2,00", "10,0 HA y 23,4 A⁻ → pH 5,13"], ["1 mmol NaOH", "[OH⁻] = 0,01 M → pH 12,00", "8,0 HA y 25,4 A⁻ → pH 5,26"]]), "Y para rematar, con números. Un milimol de ácido clorhídrico en cien mililitros de agua: pH dos, baja cinco unidades. En el tampón: diez de acético y veintitrés coma cuatro de acetato, cinco coma trece, baja cero coma cero seis. Con sosa: agua a doce; tampón a cinco coma veintiséis."),
    (PEQ("6.5: añade el ejemplo acético/acetato · 6.7: primero «en qué consiste» · 6.10: hay quien neutraliza ácidos y bases + efecto del ion común"), "Matices: si te piden un ejemplo, el acético y acetato con su reacción. Si preguntan en qué consiste, empieza por eso. Y si preguntan en qué se basa la capacidad: en que hay a la vez quien neutraliza ácidos y quien neutraliza bases, y en el efecto del ion común.")],
    apartado="Pregunta de teoría · ¿Cómo funciona un tampón?"))
E.append(board("T10-6.3 / 6.11 / 4.2 · El acetato de amonio, ¿tampón?", [
    ("NH₄⁺ + H₂O ⇌ NH₃ + H₃O⁺ (Kw/Kb) · CH₃COO⁻ + H₂O ⇌ CH₃COOH + OH⁻ (Kw/Ka) · H₃O⁺ + OH⁻ ⇌ 2 H₂O (1/Kw)", "Otras tres preguntas: ¿el acetato de amonio es un tampón? Aquí hay un ácido débil y una base débil que no son pareja. El amonio da su H, el acetato coge uno, y el H tres O más y el OH menos se hacen agua."),
    (RX("NH₄⁺ + CH₃COO⁻ ⇌ NH₃ + CH₃COOH"), "Sumadas: amonio más acetato da amoníaco más acético."),
    ("K = " + F("Kw", "Ka·Kb") + " = " + F("10⁻¹⁴", "1,8·10⁻⁵ · 1,8·10⁻⁵") + " = 3,1·10⁻⁵ → " + F("x", "c − x") + " = √(3,1·10⁻⁵) = 5,6·10⁻³", "K es Kw entre Ka por Kb: tres coma uno por diez a la menos cinco. Con la tabla, K es x al cuadrado entre c menos x al cuadrado, y con la raíz, x entre c menos x vale cinco coma seis por diez a la menos tres."),
    ("[H₃O⁺] = Ka · " + F("x", "c − x") + " = 1,8·10⁻⁵ · 5,6·10⁻³ = 1,0·10⁻⁷ → pH = 7,0", "El H tres O más, de la Ka del acético: uno coma ocho por diez a la menos cinco por cinco coma seis por diez a la menos tres. Diez a la menos siete: pH siete. La c se ha ido: no depende de la concentración."),
    ("+1 mmol HCl (a 10 + 10 mmol): lo come el CH₃COO⁻ → pH ≈ 4,74 + log 9 ≈ 5,7 · +1 mmol NaOH: lo come el NH₄⁺ → ≈ 8,3", "Si echo un milimol de ácido, se lo come el acetato, pero queda nueve contra uno: cinco coma siete. Si echo sosa, la come el amonio: ocho coma tres. Se mueve uno coma tres unidades."),
    (RES("6.3 y 6.11: SÍ, pero de capacidad pequeña (pH 7 lejos de los dos pKa)"), "Respuesta: sí, tiene quien neutraliza ácidos y quien neutraliza bases, pero su capacidad es pequeña, porque pH siete está lejos de los pKa de los dos pares."),
    (PEQ("4.2 (acetato sódico + cloruro de piridinio, mismos moles): pH ≈ (4,74 + 5,25)/2 ≈ 5,0, y SÍ regula mejor: 5,0 está cerca de los dos pKa"), "Y la cuatro punto dos, acetato sódico con cloruro de piridinio en los mismos moles: pH la media de cuatro coma setenta y cuatro y cinco coma veinticinco, unos cinco. Y este sí regula mejor, porque cinco está cerca de los dos pKa. Ojo: estas respuestas están razonadas en tus apuntes con las diapositivas; el PDF no las trae.")],
    apartado="Pregunta de teoría · El acetato de amonio, ¿tampón?"))

# ======================= P10-16 =======================
E.append(lab("P10-16 · Fórmico + formiato, Π y NaOH para pH 4", "P10-16: fórmico, formiato y un poco de NaOH",
    {"nombre": "30 mL HCOOH 0,052 M", "ph": "1,56 mmol"}, {"nombre": "30 mL HCOONa 0,060 M", "ph": "1,80 mmol"},
    {"nombre": "Mezcla (60 mL)", "acido": "1,56 mmol HCOOH", "base": "1,80 mmol HCOO⁻", "ph": 3.80, "color2": "#dde9ff"},
    extra={"nombre": "NaOH 0,10 M", "ph": 4.00, "nota": "HCOOH + OH⁻ → HCOO⁻ + H₂O"},
    beats_txt=["Problema diez dieciséis, segundo parcial de dos mil dieciséis. Treinta mililitros de ácido fórmico cero coma cero cincuenta y dos, pKa tres coma setenta y cuatro: uno coma cincuenta y seis milimoles.",
               "Treinta mililitros de formiato sódico cero coma cero sesenta: uno coma ochenta milimoles.",
               "Los mezclo: tampón, en sesenta mililitros.",
               "Me piden el pH, la presión osmótica a veinticinco grados, y cuánta sosa cero coma diez molar para llegar a pH cuatro.",
               "El pH tiene que subir: la sosa se come fórmico y fabrica formiato.",
               "Vamos con las cuentas."]))
E.append(board("P10-16 ①② pH y presión osmótica", [
    (RES("① pH = 3,74 + log " + F("1,80", "1,56") + " = 3,74 + 0,062 = 3,80"), "Uno: Henderson-Hasselbalch. Tres coma setenta y cuatro más el logaritmo de uno coma ochenta entre uno coma cincuenta y seis, cero coma cero sesenta y dos. Tres coma ochenta."),
    (RX("HCOONa → Na⁺ + HCOO⁻   (del todo)"), "Dos: la presión osmótica. El formiato sódico se rompe entero: uno coma ochenta de sodio y uno coma ochenta de formiato. Y el fórmico casi no se rompe, por el ion común."),
    ("HCOOH 1,56 + HCOO⁻ 1,80 + Na⁺ 1,80 = 5,16 mmol → " + F("5,16 mmol", "60 mL") + " = 0,0860 M", "Sumo: uno coma cincuenta y seis más uno coma ochenta más uno coma ochenta, cinco coma dieciséis milimoles en sesenta mililitros: cero coma cero ochocientos sesenta molar."),
    (RES("Π = 0,0860 · 0,08206 · 298,15 = 2,10 atm"), "Por R y por doscientos noventa y ocho coma quince kelvin: dos coma una atmósferas.")]))
E.append(board("P10-16 ③ La NaOH para pH 4,00", [
    (RX("HCOOH + OH⁻ → HCOO⁻ + H₂O   (del todo)"), "Tres: y milimoles de sosa. Se come fórmico y fabrica formiato, del todo."),
    (TAB([["", "HCOOH", "OH⁻", "HCOO⁻"], ["Antes (mmol)", "1,56", "y", "1,80"], ["Después", "1,56 − y", "0", "1,80 + y"]]), "La tabla: el ácido baja a uno coma cincuenta y seis menos y; la base sube a uno coma ochenta más y."),
    ("log " + F("1,80 + y", "1,56 − y") + " = 4,00 − 3,74 = 0,26  →  " + F("1,80 + y", "1,56 − y") + " = 10^{0,26} = 1,820", "Henderson-Hasselbalch igualado a cuatro: el logaritmo vale cero coma veintiséis, y el cociente, diez a la cero coma veintiséis, uno coma ochocientos veinte."),
    ("1,80 + y = 1,820·(1,56 − y) = 2,839 − 1,820·y", "Paso el paréntesis arriba: dos coma ochocientos treinta y nueve menos uno coma ochocientos veinte y."),
    ("y + 1,820·y = 2,839 − 1,80  →  2,820·y = 1,039", "Las y a un lado: dos coma ochocientos veinte y igual a uno coma cero treinta y nueve."),
    (RES("y = 0,368 mmol → " + F("0,368", "0,10") + " = 3,7 mL de NaOH 0,10 M"), "y, cero coma trescientos sesenta y ocho milimoles. Entre cero coma diez molar: tres coma siete mililitros. Comprobación: dos coma ciento sesenta y ocho entre uno coma ciento noventa y dos, uno coma ochenta y dos: pH cuatro. La sosa resta del ácido y suma a la base.")]))

# ======================= P10-17 =======================
E.append(lab("P10-17 · Fosfato: pH, todas las especies y Π", "P10-17: tampón fosfato y todas sus especies",
    {"nombre": "25,0 mL KH₂PO₄ 0,320 M", "ph": "8,00 mmol"}, {"nombre": "35,0 mL K₂HPO₄ 0,291 M", "ph": "10,19 mmol"},
    {"nombre": "Mezcla (60,0 mL)", "acido": "0,133 M H₂PO₄⁻", "base": "0,170 M HPO₄²⁻", "ph": 7.31},
    beats_txt=["Problema diez diecisiete, de febrero de dos mil catorce. Veinticinco mililitros de dihidrogenofosfato potásico cero coma trescientos veinte: ocho milimoles.",
               "Treinta y cinco de hidrogenofosfato dipotásico cero coma doscientos noventa y uno: diez coma diecinueve milimoles.",
               "Tampón del segundo H. Me dan las tres Ka: siete coma cinco por diez a la menos tres, seis coma dos por diez a la menos ocho y cuatro coma dos por diez a la menos trece.",
               "Me piden el pH, todas las especies del vaso, y la presión osmótica a treinta y siete grados."]))
E.append(board("P10-17 ①②③ Concentraciones y pH", [
    ("① [H₂PO₄⁻] = " + F("8,00", "60,0") + " = 0,133 M · [HPO₄²⁻] = " + F("10,19", "60,0") + " = 0,170 M", "Uno: concentraciones. Ocho entre sesenta, cero coma ciento treinta y tres. Diez coma diecinueve entre sesenta, cero coma ciento setenta."),
    ("② pKa2 = −log(6,2·10⁻⁸) = 7,21", "Dos: el pKa dos de esta Ka, siete coma veintiuno."),
    (RES("pH = 7,21 + log " + F("0,170", "0,133") + " = 7,21 + 0,11 = 7,31"), "pH: siete coma veintiuno más cero coma once, siete coma treinta y uno."),
    ("③ [H₃O⁺] = 10^{−7,31} = 4,9·10⁻⁸ M", "Tres: el H tres O más, diez a la menos siete coma treinta y uno: cuatro coma nueve por diez a la menos ocho.")]))
E.append(board("P10-17 ④⑤⑥ Las especies raras", [
    ("④ Ka1 = " + F("[H₂PO₄⁻]·[H₃O⁺]", "[H₃PO₄]") + " → [H₃PO₄] = " + F("0,133 · 4,9·10⁻⁸", "7,5·10⁻³") + " = 8,7·10⁻⁷ M", "Cuatro: el fosfórico, de la Ka uno. Está abajo: lo paso arriba y la Ka uno baja. Cero coma ciento treinta y tres por cuatro coma nueve por diez a la menos ocho, entre siete coma cinco por diez a la menos tres: ocho coma siete por diez a la menos siete."),
    ("⑤ Ka3 = " + F("[PO₄³⁻]·[H₃O⁺]", "[HPO₄²⁻]") + " → [PO₄³⁻] = " + F("4,2·10⁻¹³ · 0,170", "4,9·10⁻⁸") + " = 1,46·10⁻⁶ M", "Cinco: el fosfato, de la Ka tres. Ahora el que busco está arriba: paso el H tres O más abajo y el hidrogenofosfato arriba. Uno coma cuarenta y seis por diez a la menos seis."),
    ("⑥ [OH⁻] = " + F("10⁻¹⁴", "4,9·10⁻⁸") + " = 2,0·10⁻⁷ M", "Seis: el OH menos, de Kw: dos por diez a la menos siete."),
    (RX("KH₂PO₄ → K⁺ + H₂PO₄⁻ · K₂HPO₄ → 2 K⁺ + HPO₄²⁻"), "Y el potasio, escribiendo cómo se rompen las sales: el dipotásico da dos."),
    (RES("[K⁺] = " + F("8,00 + 2 · 10,19", "60,0") + " = " + F("28,38", "60,0") + " = 0,473 M"), "Ocho más dos por diez coma diecinueve, veintiocho coma treinta y ocho, entre sesenta: cero coma cuatrocientos setenta y tres molar.")]))
E.append(board("P10-17 ⑦ La presión osmótica (37 °C)", [
    ("c = K⁺ 0,473 + H₂PO₄⁻ 0,133 + HPO₄²⁻ 0,170 = 0,776 M", "Siete: la presión osmótica. Sumo potasio, dihidrogenofosfato e hidrogenofosfato: cero coma setecientos setenta y seis. Las demás son tan pequeñas que no cambian la suma."),
    (RES("Π = 0,776 · 0,08206 · 310,15 = 19,7 atm"), "A treinta y siete grados, trescientos diez coma quince kelvin: diecinueve coma siete atmósferas."),
    (PEQ("pH 7,31 · H₃PO₄ 8,7·10⁻⁷ · H₂PO₄⁻ 0,133 · HPO₄²⁻ 0,170 · PO₄³⁻ 1,46·10⁻⁶ · K⁺ 0,473 · H₃O⁺ 4,9·10⁻⁸ · OH⁻ 2,0·10⁻⁷"), "Todas las especies, resumidas. Lo que te llevas: las raras se sacan metiendo el H tres O más en la Ka de al lado, y el dipotásico aporta dos potasios.")]))

# ======================= P10-18 =======================
E.append(lab("P10-18 · Fórmico y formiato: ¿HCl o NaOH para pH 4?", "P10-18: ¿subir o bajar?",
    {"nombre": "30 mL HCOOH 0,052 M", "ph": "pH 2,52"}, {"nombre": "20 mL HCOONa 0,060 M", "ph": "pH 8,26"},
    {"nombre": "Mezcla (50 mL)", "acido": "1,56 mmol HCOOH", "base": "1,20 mmol HCOO⁻", "ph": 3.63, "color2": "#dde9ff"},
    extra={"nombre": "NaOH 0,10 M", "ph": 4.00, "nota": "hay que SUBIR → NaOH"},
    beats_txt=["Problema diez dieciocho, segundo parcial de dos mil catorce. Ácido fórmico cero coma cero cincuenta y dos, pKa tres coma setenta y cuatro.",
               "Formiato sódico cero coma cero sesenta.",
               "Mezclo treinta y veinte mililitros: uno coma cincuenta y seis milimoles de fórmico y uno coma veinte de formiato. Más ácido que base.",
               "Y me preguntan: ¿ácido clorhídrico o sosa, cero coma diez molar, para llegar a pH cuatro? Primero hay que ver hacia dónde mover el pH.",
               "La mezcla sale tres coma sesenta y tres y quiero cuatro: subir. Sosa.",
               "A la pizarra."]))
E.append(board("P10-18 ① El fórmico solo", [
    ("Ka = 10^{−3,74} = 1,82·10⁻⁴", "Uno: el fórmico. Ka, uno coma ochenta y dos por diez a la menos cuatro."),
    (RX("HCOOH + H₂O ⇌ HCOO⁻ + H₃O⁺"), "Reacción: da su H al agua."),
    (ICE(["HCOOH", "HCOO⁻", "H₃O⁺"], ["0,052", "0", "0"], ["−x", "+x", "+x"], ["0,052 − x", "x", "x"]), "Tabla: cero coma cero cincuenta y dos menos x, x, x."),
    ("Ka = " + F("x · x", "0,052 − x") + "   100·Ka = 0,0182: con el atajo se rompería un 6 % > 5 % → NO quito la x", "¿Quito la x? No. Cien Ka es cero coma cero uno ocho dos, menor que cero coma cero cincuenta y dos pero por poco: con el atajo se rompería un seis por ciento, más del cinco que se admite."),
    ("x² + Ka·x − Ka·0,052 = 0 → x = " + F("−1,82·10⁻⁴ + √((1,82·10⁻⁴)² + 4 · 1,82·10⁻⁴ · 0,052)", "2"), "Segundo grado: menos uno coma ochenta y dos por diez a la menos cuatro, más la raíz de su cuadrado más cuatro por Ka por cero coma cero cincuenta y dos, entre dos."),
    (RES("x = [H₃O⁺] = 2,99·10⁻³ M → pH = 2,52"), "Dos coma noventa y nueve por diez a la menos tres de H tres O más: pH dos coma cincuenta y dos.")]))
E.append(board("P10-18 ② El formiato solo y ③ la mezcla", [
    ("pKb = 14 − 3,74 = 10,26 → Kb = 5,5·10⁻¹¹", "Dos: el formiato. pKb diez coma veintiséis, Kb cinco coma cinco por diez a la menos once."),
    (RX("HCOO⁻ + H₂O ⇌ HCOOH + OH⁻"), "Reacción: coge un H del agua y deja OH menos."),
    (ICE(["HCOO⁻", "HCOOH", "OH⁻"], ["0,060", "0", "0"], ["−x", "+x", "+x"], ["0,060 − x", "x", "x"]), "Tabla: cero coma cero sesenta menos x, x, x."),
    ("Kb = " + F("x · x", "0,060 − x") + " ≈ " + F("x²", "0,060") + " → x = √(5,5·10⁻¹¹ · 0,060) = 1,82·10⁻⁶ M de OH⁻", "Aquí sí quito la x: cero coma cero sesenta es muchísimo mayor que cien Kb. x, uno coma ochenta y dos por diez a la menos seis de OH menos."),
    (RES("pOH = 5,74 → pH = 8,26"), "pOH cinco coma setenta y cuatro, pH ocho coma veintiséis."),
    (RES("③ pH = 3,74 + log " + F("1,20", "1,56") + " = 3,74 − 0,11 = 3,63"), "Tres: la mezcla. Tres coma setenta y cuatro más el logaritmo de uno coma veinte entre uno coma cincuenta y seis, menos cero coma once: tres coma sesenta y tres.")]))
E.append(board("P10-18 ④⑤ ¿HCl o NaOH? Y cuánta", [
    ("④ Estoy en 3,63 y quiero 4,00 → SUBIR → NaOH", "Cuatro: estoy en tres coma sesenta y tres y quiero cuatro. Subir: base, sosa."),
    (RX("HCOOH + OH⁻ → HCOO⁻ + H₂O"), "Cinco: igual que en el diez dieciséis. El ácido baja a uno coma cincuenta y seis menos y, la base sube a uno coma veinte más y."),
    (F("1,20 + y", "1,56 − y") + " = 10^{4,00 − 3,74} = 10^{0,26} = 1,820", "El cociente para pH cuatro: uno coma ochocientos veinte."),
    ("1,20 + y = 1,820·(1,56 − y) = 2,839 − 1,820·y", "Paso arriba: dos coma ochocientos treinta y nueve menos uno coma ochocientos veinte y."),
    ("y + 1,820·y = 2,839 − 1,20  →  2,820·y = 1,639", "Las y a un lado: dos coma ochocientos veinte y igual a uno coma seiscientos treinta y nueve."),
    (RES("y = 0,581 mmol → " + F("0,581", "0,10") + " = 5,8 mL de NaOH 0,10 M"), "y, cero coma quinientos ochenta y uno milimoles: cinco coma ocho mililitros de sosa. Lo que te llevas: compara el pH que tienes con el que quieres antes de elegir.")]))

# ======================= P10-19 =======================
E.append(lab("P10-19 · H₃PO₄ y KH₂PO₄: cada uno, la mezcla y su Π", "P10-19: fosfórico y dihidrogenofosfato",
    {"nombre": "250 mL H₃PO₄ 0,326 M", "ph": "pH 1,34"}, {"nombre": "250 mL KH₂PO₄ 0,441 M", "ph": "pH 4,67"},
    {"nombre": "Mezcla (500 mL)", "acido": "0,163 M H₃PO₄", "base": "0,220 M H₂PO₄⁻", "ph": 2.25},
    beats_txt=["Problema diez diecinueve, de dos mil trece. Una disolución de fosfórico, que se prepara diluyendo cinco mililitros de un ácido de densidad uno coma ochenta y ocho y riqueza del ochenta y cinco por ciento hasta doscientos cincuenta mililitros.",
               "Y otra con quince gramos de dihidrogenofosfato potásico en doscientos cincuenta mililitros.",
               "Las mezclo: fosfórico y dihidrogenofosfato, el par del primer H, pKa uno.",
               "Me piden el pH de cada una, el de la mezcla y su presión osmótica."]))
E.append(board("P10-19 ① Las concentraciones", [
    ("KH₂PO₄: " + F("15,00 g", "136,09 g/mol") + " = 0,1102 mol → " + F("0,1102", "0,250 L") + " = 0,441 M", "Uno: las concentraciones. Quince gramos entre ciento treinta y seis coma cero nueve: cero coma once cero dos moles, en un cuarto de litro, cero coma cuatrocientos cuarenta y uno molar."),
    ("H₃PO₄: 5,00 mL · 1,88 g/mL = 9,40 g de líquido", "El fosfórico: cinco mililitros por uno coma ochenta y ocho gramos por mililitro, nueve coma cuarenta gramos de líquido. La densidad dice cuánto pesa cada mililitro."),
    ("9,40 g · 0,85 = 7,99 g de H₃PO₄ → " + F("7,99", "97,99") + " = 0,0815 mol", "De eso, solo el ochenta y cinco por ciento es ácido: siete coma noventa y nueve gramos. Entre noventa y siete coma noventa y nueve: cero coma cero ocho uno cinco moles."),
    (RES("[H₃PO₄] = " + F("0,0815", "0,250") + " = 0,326 M"), "En doscientos cincuenta mililitros: cero coma trescientos veintiséis molar.")]))
E.append(board("P10-19 ② El fosfórico solo", [
    (RX("H₃PO₄ + H₂O ⇌ H₂PO₄⁻ + H₃O⁺        Ka1 = 7,5·10⁻³"), "Dos: el fosfórico solo, con la Ka uno, siete coma cinco por diez a la menos tres."),
    (ICE(["H₃PO₄", "H₂PO₄⁻", "H₃O⁺"], ["0,326", "0", "0"], ["−x", "+x", "+x"], ["0,326 − x", "x", "x"]), "Tabla: cero coma trescientos veintiséis menos x, x, x."),
    ("Ka1 = " + F("x · x", "0,326 − x") + "   100·Ka1 = 0,75, no ≪ 0,326 → NO quito la x", "¿Quito la x? No: cien Ka uno es cero coma setenta y cinco, ni siquiera es menor. Se rompe bastante."),
    ("x² + Ka1·x − Ka1·0,326 = 0 → x = " + F("−7,5·10⁻³ + √((7,5·10⁻³)² + 4 · 7,5·10⁻³ · 0,326)", "2"), "Segundo grado: menos siete coma cinco por diez a la menos tres, más la raíz de su cuadrado más cuatro por Ka uno por cero coma trescientos veintiséis, entre dos."),
    (RES("x = [H₃O⁺] = 0,0458 M → pH = 1,34"), "Cero coma cero cuatro cinco ocho: pH uno coma treinta y cuatro.")]))
E.append(board("P10-19 ③ El KH₂PO₄ solo (anfótero)", [
    (RX("KH₂PO₄ → K⁺ + H₂PO₄⁻   (el K⁺ no hace nada)"), "Tres: el dihidrogenofosfato potásico. Se rompe en potasio, que no hace nada, y dihidrogenofosfato, que está en medio: anfótero."),
    ("Ka1 = 10^{−2,12} = 7,59·10⁻³ · Ka2 = 10^{−7,21} = 6,17·10⁻⁸", "Las Ka: siete coma cincuenta y nueve por diez a la menos tres y seis coma diecisiete por diez a la menos ocho."),
    ("H₂PO₄⁻ + H₂O ⇌ HPO₄²⁻ + H₃O⁺ (Ka2) · H₂PO₄⁻ + H₂O ⇌ H₃PO₄ + OH⁻ (Kw/Ka1) · H₃O⁺ + OH⁻ ⇌ 2 H₂O (1/Kw)", "Las tres reacciones de siempre: unos dan, otros cogen, y el H tres O más y el OH menos se hacen agua."),
    (RX("2 H₂PO₄⁻ ⇌ H₃PO₄ + HPO₄²⁻"), "Sumadas: dos dihidrogenofosfatos dan fosfórico más hidrogenofosfato."),
    ("K = " + F("Ka2", "Ka1") + " = " + F("6,17·10⁻⁸", "7,59·10⁻³") + " = 8,13·10⁻⁶", "K, Ka dos entre Ka uno: ocho coma trece por diez a la menos seis."),
    (ICE(["2 H₂PO₄⁻", "H₃PO₄", "HPO₄²⁻"], ["0,441", "0", "0"], ["−2x", "+x", "+x"], ["0,441 − 2x", "x", "x"], "Principio (M)"), "Tabla: cero coma cuatrocientos cuarenta y uno menos dos x, x y x.")]))
E.append(board("P10-19 ③ KH₂PO₄: x y pH", [
    ("8,13·10⁻⁶ = " + F("x²", "(0,441 − 2x)²") + "  →  √ :  2,85·10⁻³ = " + F("x", "0,441 − 2x"), "Raíz a los dos lados: dos coma ochenta y cinco por diez a la menos tres, igual a x entre cero coma cuatrocientos cuarenta y uno menos dos x."),
    ("1,26·10⁻³ − 5,70·10⁻³·x = x → 1,26·10⁻³ = 1,006·x → x = 1,25·10⁻³ M", "Paso multiplicando, junto las x: uno coma cero cero seis x. x, uno coma veinticinco por diez a la menos tres."),
    ("[H₂PO₄⁻] = 0,441 − 2x = 0,438 M · [H₃PO₄] = [HPO₄²⁻] = 1,25·10⁻³ M", "Quedan cero coma cuatrocientos treinta y ocho de dihidrogenofosfato: casi no se mueve."),
    ("[H₃O⁺] = " + F("Ka1 · [H₃PO₄]", "[H₂PO₄⁻]") + " = " + F("7,59·10⁻³ · 1,25·10⁻³", "0,438") + " = 2,16·10⁻⁵ M", "El H tres O más, de la Ka uno: dos coma dieciséis por diez a la menos cinco."),
    (RES("pH = 4,67   ✓ " + F("2,12 + 7,21", "2") + " = 4,67"), "pH cuatro coma sesenta y siete. Y con el atajo, la media de los pKa: lo mismo.")]))
E.append(board("P10-19 ④⑤ La mezcla y su Π", [
    ("250 + 250 = 500 mL → cada concentración ÷ 2: H₃PO₄ 0,163 M · H₂PO₄⁻ 0,220 M", "Cuatro: la mezcla. Los mismos moles en el doble de volumen: cada concentración se divide entre dos. Cero coma ciento sesenta y tres de fosfórico, cero coma doscientos veinte de dihidrogenofosfato."),
    (RES("pH = 2,12 + log " + F("0,220", "0,163") + " = 2,12 + 0,13 = 2,25"), "pKa uno, dos coma doce, más cero coma trece: dos coma veinticinco."),
    (PEQ("Ojo: 100·Ka1 = 0,75 > concentraciones → H-H en el límite (el profesor lo usa; exacto sale 2,28)"), "Un matiz de tus apuntes: aquí la Ka uno es grande, así que Henderson-Hasselbalch está en el límite. El profesor lo usa igual; con la cuenta exacta saldría dos coma veintiocho."),
    ("⑤ K⁺ 0,220 + H₂PO₄⁻ 0,220 + H₃PO₄ 0,163 = 0,604 M", "Cinco: la presión osmótica. Potasio, dihidrogenofosfato y fosfórico, que apenas se rompe: cero coma seiscientos cuatro molar."),
    (RES("Π = 0,604 · 0,08206 · 298,15 = 14,8 atm"), "Catorce coma ocho atmósferas. Lo que te llevas: volumen por densidad por riqueza dan los gramos puros; y fosfórico más dihidrogenofosfato, pKa uno.")]))

# ======================= P10-20 =======================
E.append(lab("P10-20 · Tampón NaH₂PO₄/Na₂HPO₄: pH y todas las especies", "P10-20: un tampón ya hecho",
    None, None, {"nombre": "NaH₂PO₄ 0,10 M + Na₂HPO₄ 0,15 M", "acido": "0,10 M H₂PO₄⁻", "base": "0,15 M HPO₄²⁻", "ph": 7.38},
    beats_txt=["Problema diez veinte, de febrero de dos mil doce. El tampón ya está hecho: dihidrogenofosfato cero coma diez e hidrogenofosfato cero coma quince. Par del segundo H. Me piden el pH y todas las especies: lo mismo que el diez diecisiete, con las concentraciones dadas."], solo=True))
E.append(board("P10-20 Las cuentas", [
    (RES("① pH = 7,21 + log " + F("0,15", "0,10") + " = 7,21 + 0,18 = 7,38 ≈ 7,4"), "Uno: siete coma veintiuno más el logaritmo de uno coma cinco, cero coma dieciocho: siete coma treinta y ocho, siete coma cuatro."),
    ("② [H₃O⁺] = 10^{−7,4} = 4,0·10⁻⁸ M", "Dos: el H tres O más, con siete coma cuatro como el profesor: cuatro por diez a la menos ocho."),
    ("③ [H₃PO₄] = " + F("0,10 · 4,0·10⁻⁸", "7,5·10⁻³") + " = 5,3·10⁻⁷ M", "Tres: el fosfórico, de la Ka uno: cinco coma tres por diez a la menos siete."),
    ("[PO₄³⁻] = " + F("4,2·10⁻¹³ · 0,15", "4,0·10⁻⁸") + " = 1,6·10⁻⁶ M", "El fosfato, de la Ka tres: uno coma seis por diez a la menos seis."),
    ("④ [Na⁺] = 0,10 + 2 · 0,15 = 0,40 M · [OH⁻] = " + F("10⁻¹⁴", "4,0·10⁻⁸") + " = 2,5·10⁻⁷ M", "Cuatro: el sodio, cero coma diez más dos por cero coma quince, cero coma cuarenta. Y el OH menos, dos coma cinco por diez a la menos siete."),
    (PEQ("Siempre igual: el par da el pH; el H₃O⁺ en las otras Ka da las especies raras"), "Siempre el mismo esquema.")]))

# ======================= P10-21 =======================
E.append(lab("P10-21 · Tampón Na₂HPO₄/Na₃PO₄", "P10-21: el par del tercer H",
    None, None, {"nombre": "Na₂HPO₄ 0,15 M + Na₃PO₄ 0,10 M", "acido": "0,15 M HPO₄²⁻", "base": "0,10 M PO₄³⁻", "ph": 12.20, "color2": "#dde9ff"},
    beats_txt=["Problema diez veintiuno, de junio de dos mil once. Hidrogenofosfato cero coma quince, que ahora es el ácido, y fosfato cero coma diez, la base. El par del tercer H, pKa tres: menos logaritmo de cuatro coma dos por diez a la menos trece, doce coma treinta y ocho. Me piden el pH, el dihidrogenofosfato y el fosfórico."], solo=True))
E.append(board("P10-21 Las cuentas", [
    (RES("① pH = 12,38 + log " + F("0,10", "0,15") + " = 12,38 − 0,18 = 12,20"), "Uno: doce coma treinta y ocho más el logaritmo de cero coma diez entre cero coma quince, menos cero coma dieciocho: doce coma veinte."),
    ("② [H₃O⁺] = 10^{−12,20} = 6,3·10⁻¹³ M", "Dos: el H tres O más, seis coma tres por diez a la menos trece."),
    ("③ Ka2 = " + F("[HPO₄²⁻]·[H₃O⁺]", "[H₂PO₄⁻]") + " → [H₂PO₄⁻] = " + F("0,15 · 6,3·10⁻¹³", "6,2·10⁻⁸") + " = 1,5·10⁻⁶ M", "Tres: hacia atrás, de una en una. El dihidrogenofosfato, de la Ka dos: está abajo, lo paso arriba y la Ka dos baja. Uno coma cinco por diez a la menos seis."),
    (RES("④ [H₃PO₄] = " + F("1,5·10⁻⁶ · 6,3·10⁻¹³", "7,5·10⁻³") + " = 1,3·10⁻¹⁶ M"), "Cuatro: el fosfórico, de la Ka uno, con el que acabo de sacar: uno coma tres por diez a la menos dieciséis. Prácticamente nada."),
    (PEQ("HPO₄²⁻ + PO₄³⁻ → pKa3 · hacia atrás, una Ka cada vez"), "Lo que te llevas: hidrogenofosfato y fosfato, pKa tres. Y hacia atrás, una Ka cada vez.")]))

# ======================= P10-22 =======================
E.append(lab("P10-22 · Elegir el par para pH 5 y cuánta NaOH aguanta", "P10-22: elegir el tampón y ver cuánto aguanta",
    {"nombre": "Acético 0,150 M", "ph": "pKa 4,74 ✓"}, {"nombre": "Acetato sódico 0,150 M", "ph": "V = ?"},
    {"nombre": "500 mL de pH 5,00", "acido": "26,6 mmol CH₃COOH", "base": "48,4 mmol CH₃COO⁻", "ph": 5.00, "color2": "#dde9ff"},
    extra={"nombre": "NaOH", "ph": 5.74, "nota": "deja de regular: base/ácido = 10"},
    beats_txt=["Último problema, el diez veintidós, de enero de dos mil once. Quiero quinientos mililitros de pH cinco y tengo varios ácidos y sus sales, todos cero coma ciento cincuenta molar: fórmico, tres coma setenta y cuatro; acético, cuatro coma setenta y cuatro; fosfórico, dos coma quince. Elijo el pKa más cerca de cinco: el acético.",
               "Como todos son cero coma ciento cincuenta molar, el cociente de milimoles es el de volúmenes.",
               "Mezclo en la proporción de pH cinco.",
               "Y la segunda pregunta: ¿cuántos miligramos de sosa hasta que deje de ser eficaz?",
               "La sosa se come acético y fabrica acetato. Deja de regular cuando la base es diez veces el ácido: pH igual a pKa más uno, cinco coma setenta y cuatro.",
               "A la pizarra."]))
E.append(board("P10-22 ①② El par y los volúmenes", [
    ("① pKa más cerca de 5: fórmico 3,74 · acético 4,74 ✓ · fosfórico 2,15", "Uno: el par, acético y acetato, a cero coma veintiséis de cinco."),
    ("② " + F("V₂", "V₁") + " = 10^{5,00 − 4,74} = 10^{0,26} = 1,82 → V₂ = 1,82·V₁", "Dos: los volúmenes. V uno de acético, V dos de acetato. Misma concentración, así que V dos entre V uno es diez a la cero coma veintiséis, uno coma ochenta y dos."),
    ("V₁ + 1,82·V₁ = 2,82·V₁ = 500", "La del volumen: dos coma ochenta y dos V uno igual a quinientos."),
    (RES("V₁ = " + F("500", "2,82") + " = 177 mL de CH₃COOH · V₂ = 500 − 177 = 323 mL de CH₃COONa"), "V uno, ciento setenta y siete mililitros de acético. V dos, trescientos veintitrés de acetato."),
    ("177 · 0,150 = 26,6 mmol CH₃COOH · 323 · 0,150 = 48,4 mmol CH₃COO⁻ → 4,74 + log " + F("48,4", "26,6") + " = 5,00 ✓", "En milimoles: veintiséis coma seis de acético y cuarenta y ocho coma cuatro de acetato. Comprobación: cinco.")]))
E.append(board("P10-22 ③④ ¿Cuánta NaOH aguanta?", [
    (RX("CH₃COOH + OH⁻ → CH₃COO⁻ + H₂O"), "Tres: y milimoles de sosa. Se come acético y fabrica acetato."),
    (TAB([["", "CH₃COOH", "OH⁻", "CH₃COO⁻"], ["Antes (mmol)", "26,6", "y", "48,4"], ["Después", "26,6 − y", "0", "48,4 + y"]]), "El ácido baja a veintiséis coma seis menos y, la base sube a cuarenta y ocho coma cuatro más y."),
    (F("48,4 + y", "26,6 − y") + " = 10   (deja de regular)", "Se acaba el tampón cuando el cociente llega a diez."),
    ("48,4 + y = 10·(26,6 − y) = 266 − 10·y", "Paso el paréntesis arriba: doscientos sesenta y seis menos diez y."),
    ("y + 10·y = 266 − 48,4  →  11·y = 217,6", "Las y a un lado: once y igual a doscientos diecisiete coma seis."),
    (RES("y = " + F("217,6", "11") + " = 19,8 mmol · 40,00 mg/mmol = 792 mg de NaOH"), "y, diecinueve coma ocho milimoles. Comprobación: sesenta y ocho coma dos entre seis coma ocho, diez. Y cuatro: por cuarenta miligramos el milimol, setecientos noventa y dos miligramos de sosa.")]))
E.append(board("T10-6.9 · Intervalo de regulación y capacidad reguladora", [
    ("Es lo del P10-22 b: aguanta 19,8 mmol de NaOH hasta pH 5,74 = pKa + 1", "Y la última pregunta de teoría es justo lo que acabas de calcular."),
    (RES("Intervalo: pKa − 1 < pH < pKa + 1  →  3,74 a 5,74"), "Intervalo de regulación: el rango de pH en el que el tampón neutraliza ácidos y bases manteniendo el pH casi constante. Entre pKa menos uno y pKa más uno, cociente entre cero coma uno y diez. Aquí, de tres coma setenta y cuatro a cinco coma setenta y cuatro."),
    (RES("Capacidad: CUÁNTO ácido o base neutraliza → 19,8 mmol de NaOH"), "Capacidad reguladora: la cantidad de ácido o de base que puede neutralizar sin que el pH cambie apreciablemente. Máxima con las dos formas concentradas y en cantidades parecidas. Aquí, diecinueve coma ocho milimoles."),
    (PEQ("Intervalo = DÓNDE · capacidad = CUÁNTO · 10 veces más diluido: mismo intervalo, aguanta 10 veces menos (79 mg)"), "Para no confundirlos: el intervalo dice dónde; la capacidad, cuánto. El mismo tampón diez veces más diluido tiene el mismo intervalo, pero aguanta diez veces menos. Y con esto hemos terminado los trece problemas del tipo B.")],
    apartado="Pregunta de teoría · T10-6.9 · Intervalo de regulación y capacidad reguladora"))

g = {"nombre": "quimica_t10_tipoB", "marca": "Química General · Tema 10 · Tipo B", "tema": "Tema 10 · Tipo B",
     "voz": {"motor": "edge", "voz": "es-ES-AlvaroNeural", "velocidad": "+5%"}, "escenas": E}
json.dump(g, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tipoB.json"), "w"), ensure_ascii=False, indent=1)
print(len(E), "escenas,", sum(len(b["texto"].split()) for e in E for b in e["beats"]), "palabras")
