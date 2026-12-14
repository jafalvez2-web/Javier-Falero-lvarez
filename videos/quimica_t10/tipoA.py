"""Química General · Tema 10 · Tipo A: el pH de UNA disolución. Fuente: documento de planteamientos del Tema 10
(herramientas/fuentes_md/tema10_planteamientos/20_problemas_A.md, rama del profesor de Química). Todos los números salen de ahí."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
def B(t, **k): d = {"texto": t}; d.update(k); return d
def mol(id, x, y, t, c="naranja", **k):
    d = {"id": id, "tipo": "ovalo", "x": x, "y": y, "w": max(56, 12 * len(t) + 18), "h": 34, "color": c, "texto": t, "tam": 14}; d.update(k); return d
def ion(id, x, y, t, c="gris", **k): d = {"id": id, "tipo": "ion", "x": x, "y": y, "texto": t, "color": c}; d.update(k); return d
def H(id, x, y, **k): d = {"id": id, "tipo": "proton", "x": x, "y": y}; d.update(k); return d
def nota(id, x, y, t, c="gris", **k): d = {"id": id, "tipo": "nota", "x": x, "y": y, "texto": t, "color": c}; d.update(k); return d
def vaso(id, x, y, nombre, **k): d = {"id": id, "tipo": "vaso", "x": x, "y": y, "w": 240, "h": 280, "nivel": .7, "nombre": nombre, "fijo": True, "lado_etq": "abajo"}; d.update(k); return d
def phm(id, x, y, ph, **k): d = {"id": id, "tipo": "phmetro", "x": x, "y": y, "ph": ph, "nombre": "pH-metro", "fijo": True, "cable": 60, "sondaX": 110, "lado_etq": "izq"}; d.update(k); return d
def apar(e, a): e["apartado"] = a; return e

E = []
E.append({"tipo": "portada", "etiqueta": "Química General · Tema 10 · Tipo A", "titulo": "El pH de una disolución",
          "subtitulo": "Lo que hay en el vaso decide la cuenta",
          "beats": [B("Vamos con el tema de ácido-base, y empezamos por el tipo A de tu documento: calcular el pH cuando en el vaso hay una sola sustancia."),
                    B("Y lo vamos a hacer como en el laboratorio, mirando qué hay dentro del vaso en cada momento.", muestra="sub")]})

# ---- Paso 0: la pelota ----
E.append(apar({"tipo": "mecanismo", "titulo": "Ácido y base: pasarse una pelota", "membrana": None, "camara": {"x": 600, "y": 300, "z": 1.15},
    "actores": [
        mol("ha", 300, 200, "HA (ácido)", "naranja"), H("p1", 0, 0, en="ha", dx=62, dy=0),
        mol("w1", 620, 200, "H₂O", "azul"), mol("h3o", 620, 200, "H₃O⁺", "rojo", o=0), mol("a", 300, 200, "A⁻", "naranja", o=0),
        nota("t1", 450, 120, "El ÁCIDO da su H⁺ → aparece H₃O⁺: la disolución se vuelve ácida", "rojo", o=0),
        mol("nh3", 300, 420, "NH₃ (base)", "verde"), mol("w2", 620, 420, "H₂O", "azul"), H("p2", 0, 0, en="w2", dx=44, dy=0),
        mol("oh", 620, 420, "OH⁻", "azul", o=0), mol("nh4", 300, 420, "NH₄⁺", "verde", o=0),
        nota("t2", 450, 520, "La BASE coge un H⁺ del agua → queda OH⁻: se vuelve básica", "azul", o=0),
        nota("t3", 950, 300, "H₃O⁺ + OH⁻ → 2 H₂O", "morado", o=0, tam=26)],
    "beats": [
        B("Lo primero, la idea más importante del tema: imagina que el H más, el protón, es una pelota que las moléculas se pasan."),
        B("Un ácido es el que da la pelota. Al echar un ácido en agua, le pasa su H más al agua, y el agua se convierte en H tres O más. Ese H tres O más es lo que hace ácida una disolución, como el limón o el vinagre.",
          mueve={"p1": {"en": "w1", "dx": -44, "dy": 0, "dur": 1.8, "retraso": 1}, "w1": {"o": 0, "retraso": 2.6}, "h3o": {"o": 1, "retraso": 2.6}, "ha": {"o": 0, "retraso": 2.6}, "a": {"o": 1, "retraso": 2.6}, "t1": {"o": 1, "retraso": 3}},
          camara={"x": 450, "y": 200, "z": 1.6}),
        B("Y lo que queda, A menos, es el ácido sin su pelota: podría volver a cogerla, así que es una base. Se llama su base conjugada.", efecto=[{"en": "a", "radio": 60}]),
        B("Una base es la que coge la pelota. El amoníaco no tiene ningún OH menos dentro: se lo fabrica quitándole un H más al agua. Al agua le falta un H y queda OH menos, que es lo que hace básica una disolución, como la lejía.",
          mueve={"p2": {"en": "nh3", "dx": 70, "dy": 0, "dur": 1.8, "retraso": 1.5}, "w2": {"o": 0, "retraso": 3.3}, "oh": {"o": 1, "retraso": 3.3}, "nh3": {"o": 0, "retraso": 3.3}, "nh4": {"o": 1, "retraso": 3.3}, "t2": {"o": 1, "retraso": 3.6}},
          camara={"x": 450, "y": 420, "z": 1.6}),
        B("Y si un H tres O más y un OH menos se encuentran, se anulan y forman agua.", mueve={"t3": {"o": 1}}, camara={"x": 600, "y": 300, "z": 1.0})]},
    "Paso 0 · Lo mínimo para entender ácidos y bases"))
E[-1]["tema"] = "Tema 10 · Tipo A"

E.append({"tipo": "pizarra", "titulo": "El pH: contar ceros",
          "lineas": [{"t": "pH = −log [H₃O⁺]"},
                     {"t": "[H₃O⁺] = 0,001 M = 10⁻³  →  pH = 3", "nota": "los ceros"},
                     {"t": "pH < 7 ácido · pH = 7 neutro · pH > 7 básico"},
                     {"t": "Kw = [H₃O⁺]·[OH⁻] = 10⁻¹⁴  →  pH + pOH = 14", "tipo": "peq"},
                     {"t": "más pH = MENOS ácido · cada unidad = 10 veces", "tipo": "res"}],
          "beats": [B("¿Y cómo se mide lo ácido que es algo? Con el pH, que es simplemente contar ceros.", muestra=0),
                    B("Si hay cero coma cero cero uno molar de H tres O más, que es diez elevado a menos tres, el pH es tres.", muestra=1),
                    B("Por debajo de siete, ácido; siete, neutro; por encima, básico.", muestra=2),
                    B("Y en cualquier disolución, el H tres O más por el OH menos da diez elevado a menos catorce. Por eso, si sé uno sé el otro, y pH más pOH da catorce.", muestra=3),
                    B("Ojo, que es al revés de lo que parece: más pH es menos ácido, y cada unidad son diez veces más o menos H tres O más.", muestra=4)]})

# ---- Paso 1: fuerte o débil, en el laboratorio ----
def moleculas(prefijo, x0, n, txt, roto, h3=True):
    act = []
    for k in range(n):
        x, y = x0 - 55 + (k % 2) * 110, 340 + (k // 2) * 80
        act += [mol(f"{prefijo}m{k}", x, y, txt, "naranja", w=86 if len(txt) > 4 else 64, h=28, tam=12)]
        if k < roto:
            act += [ion(f"{prefijo}i{k}", x - 22, y, "H₃O⁺", o=0, r=22, tam=11), ion(f"{prefijo}a{k}", x + 24, y + 4, "Cl⁻" if txt == "HCl" else "AcO⁻", "verde", o=0, r=19, tam=10)]
    return act
izq = moleculas("f", 330, 4, "HCl", 4); der = moleculas("d", 870, 4, "CH₃COOH", 1)
E.append(apar({"tipo": "mecanismo", "titulo": "Fuerte o débil: ¿se rompe todo o un poco?", "membrana": None, "camara": {"x": 600, "y": 300, "z": 1}, "sinPartes": True,
    "actores": [vaso("v1", 330, 380, "HCl 0,10 M (fuerte)", liquido="#fde2e2"), vaso("v2", 870, 380, "Ácido acético 0,10 M (débil)", liquido="#fde2e2"),
                phm("ph1", 180, 120, 7.0), phm("ph2", 720, 120, 7.0)] + izq + der + [
                nota("r1", 330, 560, "se rompen TODAS (→)", "rojo", o=0), nota("r2", 870, 560, "se rompe 1 de cada 75 (⇌)", "azul", o=0)],
    "beats": [
        B("Ahora la gran diferencia. Tengo dos vasos con la misma concentración, cero coma uno molar: uno de ácido clorhídrico y otro de ácido acético."),
        B("El clorhídrico es un ácido fuerte: en cuanto toca el agua, se rompen todas sus moléculas y ninguna vuelve. Es una puerta de solo ida.",
          mueve={**{f"fm{k}": {"o": 0, "retraso": .3 * k} for k in range(4)}, **{f"fi{k}": {"o": 1, "retraso": .3 * k} for k in range(4)}, **{f"fa{k}": {"o": 1, "retraso": .3 * k} for k in range(4)}, "ph1": {"ph": 1.0, "dur": 2.5}, "r1": {"o": 1, "retraso": 2}},
          camara={"x": 330, "y": 330, "z": 1.5}),
        B("Así que el H tres O más es lo que he echado: cero coma uno, diez a la menos uno, pH uno."),
        B("El acético es débil: la puerta va en los dos sentidos, pero casi todas vuelven. Solo se rompe una de cada setenta y cinco. Es un equilibrio, y el pH sale bastante menos ácido: dos coma ochenta y siete.",
          mueve={"dm0": {"o": 0, "retraso": 1}, "di0": {"o": 1, "retraso": 1}, "da0": {"o": 1, "retraso": 1}, "ph2": {"ph": 2.87, "dur": 2.5, "retraso": .5}, "r2": {"o": 1, "retraso": 2}, **{f"dm{k}": {"agita": .6} for k in range(1, 4)}},
          camara={"x": 870, "y": 330, "z": 1.5}),
        B("Y cuánto se rompe lo mide su constante, la Ka. Ka pequeña, se rompe poco. Y como son números feos, se usa el pKa: cuanto más pequeño el pKa, más fuerte el ácido.", camara={"x": 600, "y": 300, "z": 1})]},
    "Paso 1 · Fuerte o débil: ¿se rompe todo o un poco?"))

# ---- Paso 2: ácido débil, la película y el atajo ----
E.append(apar({"tipo": "tabla", "titulo": "La película de un ácido débil", "columnas": ["", "HA", "A⁻", "H₃O⁺"],
    "filas": [["Lo que echo", "c", "0", "0"], ["Se rompe", "−x", "+x", "+x"], ["**Equilibrio**", "**c − x**", "**x**", "**x**"]],
    "beats": [B("Ahora, ¿cómo se calcula el pH de un ácido débil? Con una película de tres fotogramas. Primero, lo que echo: c de ácido, y nada roto.", muestra=0),
              B("Después se rompe un poquito, x: el ácido baja en x, y salen x de A menos y x de H tres O más.", muestra=1),
              B("Y en el equilibrio quedan c menos x de ácido, x y x. Eso se mete en la Ka.", muestra=2)]},
    "Paso 2 · Un ácido débil: la película"))
E.append({"tipo": "pizarra", "titulo": "El atajo, con el acético 0,10 M",
          "lineas": [{"t": "Ka = x² / (c − x)"},
                     {"t": "¿c > 100·Ka?  0,10 > 100·1,8·10⁻⁵ = 0,0018 → SÍ", "nota": "entonces x es pequeñísimo"},
                     {"t": "x = √(Ka·c) = √(1,8·10⁻⁵ · 0,10) = 1,34·10⁻³ M"},
                     {"t": "pH = −log(1,34·10⁻³) = 2,87", "tipo": "res"},
                     {"t": "α = x / c = 1,3 % (< 5 %: el atajo era bueno)", "tipo": "peq"},
                     {"t": "Si NO vale el atajo → x² + Ka·x − Ka·c = 0 (segundo grado)", "tipo": "peq"}],
          "beats": [B("La Ka es x al cuadrado entre c menos x.", muestra=0),
                    B("Y aquí el truco. Como se rompe tan poco, si c es más de cien veces la Ka, puedo despreciar la x de abajo. Con el acético, cero coma uno es mucho más que cero coma cero cero uno ocho: vale.", muestra=1),
                    B("Así que x es la raíz de Ka por c: uno coma treinta y cuatro por diez a la menos tres.", muestra=2),
                    B("Y el pH, menos el logaritmo: dos coma ochenta y siete.", muestra=3),
                    B("Al final lo compruebo: lo roto entre lo echado es un uno coma tres por ciento, menos del cinco: el atajo era bueno.", muestra=4),
                    B("Si el atajo no vale, como en el problema diez uno con el bromoacético, hay que hacer la ecuación de segundo grado, que es siempre la misma.", muestra=5)]})

# ---- Paso 3: base débil ----
E.append(apar({"tipo": "pizarra", "titulo": "Una base débil: igual, pero con OH⁻",
    "lineas": [{"t": "NH₃ + H₂O ⇌ NH₄⁺ + OH⁻    (Kb)"},
               {"t": "x = √(Kb·c) = √(1,8·10⁻⁵ · 0,10) = 1,34·10⁻³ M de OH⁻"},
               {"t": "pOH = 2,87  →  pH = 14 − 2,87 = 11,13", "tipo": "res"}],
    "beats": [B("Con una base débil, como el amoníaco, es exactamente lo mismo, pero lo que sale es OH menos, y su constante se llama Kb.", muestra=0),
              B("Con amoníaco cero coma uno molar, la x sale igual, pero ahora es el OH menos.", muestra=1),
              B("Así que lo que saco es el pOH, dos coma ochenta y siete, y el pH es catorce menos eso: once coma trece. Básico, como tiene que ser.", muestra=2)]},
    "Paso 3 · Una base débil: lo mismo, pero con OH⁻"))

# ---- Paso 4: una sal, en el laboratorio ----
E.append(apar({"tipo": "mecanismo", "titulo": "Una sal: ¿qué ion hace algo?", "membrana": None, "camara": {"x": 600, "y": 320, "z": 1.1}, "sinPartes": True,
    "actores": [vaso("v", 560, 380, "Formiato potásico 0,250 M", liquido="#e6f0ff", liquido2="#cfe2ff"), phm("ph", 400, 110, 7.0),
                mol("sal", 560, 300, "HCOOK", "morado"),
                ion("k1", 470, 330, "K⁺", "gris", o=0), ion("k2", 500, 440, "K⁺", "gris", o=0),
                ion("f1", 640, 340, "HCOO⁻", "verde", o=0), mol("w", 660, 450, "H₂O", "azul", w=60, h=28), H("p", 0, 0, en="w", dx=34, dy=0),
                ion("oh", 660, 450, "OH⁻", o=0), ion("hf", 640, 340, "HCOOH", "verde", o=0),
                nota("esp", 300, 530, "K⁺ viene de un fuerte (KOH): espectador", "gris", o=0),
                nota("bas", 870, 250, "HCOO⁻ viene de un débil: es una BASE", "verde", o=0)],
    "beats": [
        B("Y si lo que echo es una sal, por ejemplo formiato potásico, que es el problema diez nueve. Al echarla en agua, se separa en sus iones: potasio y formiato.",
          mueve={"sal": {"o": 0, "dur": .8}, "k1": {"o": 1, "retraso": .4}, "k2": {"o": 1, "retraso": .5}, "f1": {"o": 1, "retraso": .6}}),
        B("Ahora pregunto a cada ion de dónde viene. El potasio viene de la potasa, una base fuerte: no hace nada, es un espectador.", mueve={"esp": {"o": 1}, "k1": {"agita": .3}, "k2": {"agita": .3}}, camara={"x": 480, "y": 400, "z": 1.5}),
        B("Pero el formiato viene del ácido fórmico, que es débil, así que puede volver a coger el H más que soltó: es una base. Y se lo quita al agua, que queda como OH menos.",
          mueve={"bas": {"o": 1}, "p": {"en": "f1", "dx": 44, "dy": 0, "dur": 1.8, "retraso": 1.5}, "w": {"o": 0, "retraso": 3.3}, "oh": {"o": 1, "retraso": 3.3}, "f1": {"o": 0, "retraso": 3.3}, "hf": {"o": 1, "retraso": 3.3}, "v": {"tinte": 1, "dur": 2, "retraso": 3}},
          camara={"x": 650, "y": 380, "z": 1.5}),
        B("Por eso el pH sale algo básico: ocho coma cincuenta y siete.", mueve={"ph": {"ph": 8.57, "dur": 2.5}}, camara={"x": 560, "y": 300, "z": 1.1})]},
    "Paso 4 · Una sal: ¿qué ion hace algo?"))
E.append({"tipo": "pizarra", "titulo": "Las cuentas de la sal (P10-9)",
          "lineas": [{"t": "pKb = 14 − pKa = 14 − 3,74 = 10,26  →  Kb = 5,5·10⁻¹¹", "nota": "la K del ion sale de su pareja"},
                     {"t": "x = √(Kb·c) = √(5,5·10⁻¹¹ · 0,250) = 3,7·10⁻⁶ M de OH⁻"},
                     {"t": "pOH = 5,43  →  pH = 14 − 5,43 = 8,57", "tipo": "res"}],
          "beats": [B("Las cuentas: me dan el pKa del fórmico, pero el formiato es una base, así que necesito su pKb, que es catorce menos el pKa: diez coma veintiséis.", muestra=0),
                    B("Y como es una base débil, lo de siempre: la raíz de Kb por c, y sale el OH menos.", muestra=1),
                    B("pOH cinco coma cuarenta y tres, y pH ocho coma cincuenta y siete.", muestra=2)]})
E.append({"tipo": "tabla", "titulo": "La regla de las sales", "columnas": ["La sal viene de…", "Ejemplo", "pH"],
          "filas": [["ácido fuerte + base fuerte", "NaCl", "**7**"], ["ácido débil + base fuerte", "HCOOK, CH₃COONa", "**> 7**"], ["ácido fuerte + base débil", "NH₄Cl", "**< 7**"]],
          "beats": [B("Y la regla general: si la sal viene de dos fuertes, nadie hace nada y el pH es siete.", muestra=0),
                    B("Si viene de un ácido débil, su anión coge H más y el pH sube por encima de siete.", muestra=1),
                    B("Y si viene de una base débil, como el cloruro de amonio, su catión suelta H más y el pH baja de siete.", muestra=2)]})

# ---- Paso 5 ----
E.append(apar({"tipo": "lista", "titulo": "Varios H: polipróticos y anfóteros",
    "items": ["**Poliprótico** (varios H): el pH lo da **solo la 1.ª Ka**", "**Anfótero** (HCO₃⁻, HC₂O₄⁻…): puede **dar** y **coger** un H⁺", "pH del anfótero = **(pKa1 + pKa2) / 2**", "NaHCO₃: (6,36 + 10,33) / 2 = **8,35**"],
    "beats": [B("Último caso. Hay ácidos con varios H, como el oxálico. Cada H tiene su Ka, cada una mucho más pequeña que la anterior, así que el pH lo da solo la primera.", muestra=0),
              B("Y la especie que está en medio, la que ha perdido un H y todavía tiene otro, puede dar y coger: es un anfótero.", muestra=1),
              B("Su pH queda justo a mitad de camino entre los dos pKa.", muestra=2),
              B("Por ejemplo, el bicarbonato: seis coma treinta y seis más diez coma treinta y tres, entre dos: ocho coma treinta y cinco.", muestra=3)]},
    "Paso 5 · Varios H: polipróticos y anfóteros"))

# ---- Problema de examen en el laboratorio: P10-2 ----
oxa = []
for k in range(3):
    x, y = 500 + 90 * k, 420 + (k % 2) * 40
    oxa += [mol(f"o{k}", x, y, "H₂C₂O₄", "naranja", w=96, h=30, tam=12), H(f"pa{k}", 0, 0, en=f"o{k}", dx=-56, dy=0, r=12), H(f"pb{k}", 0, 0, en=f"o{k}", dx=56, dy=0, r=12),
            mol(f"q{k}", x, y, "HC₂O₄⁻", "naranja", w=96, h=30, tam=12, o=0),
            ion(f"oh{k}", 590, 150, "OH⁻", o=0, r=18, tam=11), ion(f"na{k}", 470 + 100 * k, 520, "Na⁺", "gris", o=0, r=17, tam=11)]
E.append(apar({"tipo": "mecanismo", "titulo": "Examen (P10-2): oxálico + NaOH en el laboratorio", "membrana": None, "camara": {"x": 600, "y": 320, "z": 1.0}, "sinPartes": True,
    "actores": [vaso("v", 590, 430, "100,0 mL de ácido oxálico 0,500 M", liquido="#fde2e2", liquido2="#fff3d6", nivel=.45, w=300),
                {"id": "bu", "tipo": "bureta", "x": 590, "y": 120, "h": 260, "nivel": .9, "gota": 0, "caida": 130, "nombre": "NaOH 0,500 M", "fijo": True, "liquido": "#cfe2ff", "lado_etq": "der"},
                phm("ph", 230, 140, 0.85, cable=120, sondaX=250)] + oxa + [
                nota("mm", 960, 380, "50,0 mmol H₂C₂O₄ + 50,0 mmol OH⁻", "morado", o=0),
                nota("res", 960, 440, "Queda: 50,0 mmol HC₂O₄⁻ (anfótero) + Na⁺", "verde", o=0)],
    "beats": [
        B("Y ahora un problema de examen, el diez dos, del segundo parcial de dos mil veinte. Tenemos cien mililitros de ácido oxálico cero coma quinientos molar. El oxálico tiene dos H que puede soltar: es diprótico.", efecto=[{"en": "o1", "radio": 60}]),
        B("Y le añadimos cien mililitros de sosa, NaOH, también cero coma quinientos. Lo primero, siempre, pasar a milimoles: cien por cero coma cinco, cincuenta milimoles de cada uno.", mueve={"mm": {"o": 1}, "bu": {"gota": 1}}),
        B("La sosa es fuerte: se rompe entera en sodio, que no hace nada, y OH menos. Y el OH menos le arranca un H al oxálico, hasta el final. ¿Cuál? El primero, el que sale más fácil.",
          mueve={**{f"oh{k}": {"o": 1, "x": 455 + 90 * k, "y": 410 + (k % 2) * 40, "dur": 1.6, "retraso": .8 * k} for k in range(3)},
                 **{f"pa{k}": {"o": 0, "retraso": 1.6 + .8 * k} for k in range(3)}, **{f"oh{k}@": {} for k in range(0)},
                 **{f"na{k}": {"o": 1, "retraso": .8 * k} for k in range(3)}, "bu": {"nivel": .45, "dur": 4}, "v": {"nivel": .8, "dur": 4}, "ph": {"ph": 2.76, "dur": 4, "retraso": 1}},
          camara={"x": 590, "y": 400, "z": 1.4}),
        B("Cincuenta de OH menos con cincuenta de oxálico, uno a uno: se gastan los dos. Y queda una cosa: cincuenta milimoles de HC dos O cuatro menos, el oxálico con un solo H.",
          mueve={**{f"oh{k}": {"o": 0} for k in range(3)}, **{f"o{k}": {"o": 0, "retraso": .3} for k in range(3)}, **{f"q{k}": {"o": 1, "retraso": .3} for k in range(3)}, "res": {"o": 1, "retraso": 1}, "bu": {"gota": 0}}),
        B("¿Y qué es eso? Está en medio: ha perdido un H y todavía tiene otro. Es un anfótero. Así que su pH es la media de los dos pKa: uno coma veinticinco más cuatro coma veintisiete, entre dos: dos coma setenta y seis.", camara={"x": 600, "y": 320, "z": 1.0},
          efecto=[{"en": f"q{k}", "radio": 50, "retraso": .3 * k, "color": "#e0761a"} for k in range(3)])]},
    "P10-2 · Oxálico + NaOH en la misma cantidad"))
for k in range(3): E[-1]["beats"][2]["mueve"].pop(f"oh{k}@", None)
E.append({"tipo": "pizarra", "titulo": "P10-2: las cuentas",
          "lineas": [{"t": "mmol = M · mL :  H₂C₂O₄ = 100,0 · 0,500 = 50,0 · OH⁻ = 50,0"},
                     {"t": "H₂C₂O₄ + OH⁻ → HC₂O₄⁻ + H₂O   (el fuerte reacciona del todo)"},
                     {"t": "Antes 50,0 | 50,0 | 0  →  Después 0 | 0 | 50,0 mmol"},
                     {"t": "Queda solo HC₂O₄⁻: ANFÓTERO", "tipo": "peq"},
                     {"t": "pH = (pKa1 + pKa2)/2 = (1,25 + 4,27)/2 = 2,76", "tipo": "res"}],
          "beats": [B("Y así quedan las cuentas en el examen. Primero, milimoles: concentración por mililitros.", muestra=0),
                    B("Segundo, la reacción del fuerte, que va hasta el final.", muestra=1),
                    B("Tercero, la tabla de antes y después: no queda ni oxálico ni sosa, solo cincuenta milimoles de HC dos O cuatro menos.", muestra=2),
                    B("Y mirando lo que queda, decido la fórmula: es un anfótero.", muestra=3),
                    B("pH dos coma setenta y seis. Y la presión osmótica que también piden, sumando todo lo disuelto, sale doce coma tres atmósferas: la tienes paso a paso en tu documento.", muestra=4)]})

# ---- Receta ----
E.append(apar({"tipo": "pasos", "titulo": "La receta del Tipo A", "pasos": [
    {"titulo": "¿Qué echo?", "texto": "Paso a **mmol** o a **M**. Si hay un **fuerte** con otra cosa, primero **reacciona del todo**."},
    {"titulo": "¿Qué queda?", "texto": "**Fuerte** → [H₃O⁺] = c. **Débil** → tabla con Ka o Kb. **Sal** → ¿qué ion hace algo? **Anfótero** → media de pKa."},
    {"titulo": "Cuentas", "texto": "Atajo **x = √(K·c)** si c > 100·K; si no, segundo grado."},
    {"titulo": "pH", "texto": "−log. Si es base: **pOH** y **14 − pOH**. ¿Tiene sentido?"}],
    "pie": "Todo el tipo A es **una pregunta**: **¿qué hay en el vaso?**",
    "beats": [B("Y la receta para cualquier problema de este tipo. Primero, ¿qué echo? Lo paso a milimoles, y si hay un fuerte con otra cosa, primero los hago reaccionar del todo.", muestra=0),
              B("Segundo, la decisión del problema: ¿qué queda en el vaso? Un fuerte, un débil, una sal o un anfótero. Según eso, una fórmula u otra.", muestra=1),
              B("Tercero, las cuentas, con el atajo si se puede.", muestra=2),
              B("Y cuarto, el pH. Y comprueba que tiene sentido: un ácido, por debajo de siete; una base, por encima.", muestra=3),
              B("Todo el tipo A se resume en una pregunta: ¿qué hay en el vaso?", muestra="pie")]},
    "La historia, momento a momento"))

g = {"nombre": "quimica_t10_tipoA", "marca": "Química General · Tema 10 · Tipo A", "tema": "Tema 10 · Tipo A",
     "voz": {"motor": "edge", "voz": "es-ES-AlvaroNeural", "velocidad": "+5%"}, "escenas": E}
os.makedirs(AQUI, exist_ok=True)
json.dump(g, open(os.path.join(AQUI, "tipoA.json"), "w"), ensure_ascii=False, indent=1)
print(len(E), "escenas,", sum(len(b["texto"].split()) for e in E for b in e["beats"]), "palabras")
