"""Repaso corto (~8 min) de Inmunología T11-12, el complemento. Fuente: inmunologia/apuntes/INMUNO T11-12 (resumen) y
hoja de preguntas de examen. Solo lo IMP y lo que ha caído; transiciones habladas; apartados del resumen."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
def B(t, **k): d = {"texto": t}; d.update(k); return d
def ov(id, x, y, t, c="gris", w=None, h=34, **k):
    d = {"id": id, "tipo": "ovalo", "x": x, "y": y, "w": w or max(60, 11 * len(t) + 22), "h": h, "color": c, "texto": t, "tam": 14}; d.update(k); return d
def nota(id, x, y, t, c="gris", **k): d = {"id": id, "tipo": "nota", "x": x, "y": y, "texto": t, "color": c}; d.update(k); return d

E = []
E.append({"tipo": "portada", "etiqueta": "Inmunología · Temas 11 y 12 · Repaso exprés", "titulo": "El sistema del complemento", "subtitulo": "Lo que más cae, en unos minutos",
          "beats": [B("Repaso rápido de los temas 11 y 12, el complemento, centrado en lo que ha caído en examen."),
                    B("Vamos a ir directos a las vías, al complejo de ataque a la membrana y a los frenos.", muestra="sub")]})

E.append({"tipo": "pasos", "tema": "Temas 11-12", "titulo": "Tres vías, un mismo destino", "apartado": "1.4 Tres vías de activación y tres consecuencias",
          "pasos": [{"titulo": "Clásica", "texto": "**C1q** sobre complejos **antígeno–anticuerpo**."},
                    {"titulo": "Lectinas", "texto": "**MBL** y **ficolinas** sobre **azúcares** del microbio. Sin anticuerpos."},
                    {"titulo": "Alternativa", "texto": "**C3** que se rompe solo y se pega al **microbio**. Sin anticuerpos."}],
          "pie": "Todas llegan a una **convertasa de C3** → **opsonización**, **inflamación** y **lisis** (CAM).",
          "beats": [B("El complemento son más de treinta proteínas de la sangre que se activan en cascada: cada una corta y activa a la siguiente, y la señal se amplifica. Y hay tres formas de encenderlo, que han caído. La clásica, que empieza cuando C1q se une a anticuerpos pegados al microbio.", muestra=0),
                    B("La de las lectinas, igual pero sin anticuerpos: la MBL o las ficolinas se agarran a los azúcares del microbio.", muestra=1),
                    B("Y la alternativa, en la que el C3 se rompe solo y, si cae sobre un microbio, se pega.", muestra=2),
                    B("Lo importante: las tres llegan a lo mismo, una convertasa de C3. Y de ahí salen tres consecuencias: marcar al microbio para que se lo coman, inflamar, y agujerearlo.", muestra="pie")]})

E.append({"tipo": "pasos", "titulo": "Vía clásica y vía de las lectinas", "apartado": "3.4 Los pasos de la vía clásica",
          "pasos": [{"titulo": "C1", "texto": "**C1q** se une al anticuerpo: activa **C1r**, que activa **C1s**."},
                    {"titulo": "C4 y C2", "texto": "C1s corta **C4** (C4b se pega) y **C2** → **C4b2a**."},
                    {"titulo": "Convertasa de C3", "texto": "**C4b2a** corta C3 → **C3a + C3b** (muchísimos)."},
                    {"titulo": "Convertasa de C5", "texto": "**C4b2a3b**."}],
          "pie": "**Lectinas**: MBL/ficolinas + **MASP** cortan C4 y C2 → la **misma** C4b2a. Basta **una IgM**; de **IgG**, al menos **dos**.",
          "beats": [B("Vamos ahora con los pasos de la clásica. C1q se une al anticuerpo pegado al microbio, y eso activa C1r, que activa C1s.", muestra=0),
                    B("C1s corta C4, cuyo trozo grande, C4b, se pega a la superficie, y corta C2. Juntos forman C4b2a.", muestra=1),
                    B("Y C4b2a es la convertasa de C3: corta C3 en C3a y C3b, cientos de veces.", muestra=2),
                    B("Cuando se le une un C3b, C4b2a3b, ya es la convertasa de C5.", muestra=3),
                    B("La de las lectinas es igual, pero la empiezan la MBL o las ficolinas, con sus enzimas MASP, que cortan C4 y C2 y forman la misma C4b2a. Y un detalle de examen: basta una IgM, pero de IgG hacen falta al menos dos juntas.", muestra="pie", apartado="4.3 Los pasos de la vía de las lectinas")]})

E.append({"tipo": "mecanismo", "titulo": "La vía alternativa: un bucle que se acelera", "apartado": "5.2 Los pasos de la vía alternativa",
          "membrana": 330, "fuera": "Plasma", "dentro": "Microbio", "camara": {"x": 600, "y": 280, "z": 1.3}, "sinPartes": True,
          "actores": [
              ov("c3", 330, 80, "C3", "azul"), ov("c3b", 330, 80, "C3b", "azul", o=0),
              ov("fb", 900, 80, "factor B", "verde"), ov("fd", 1050, 160, "factor D", "naranja"),
              ov("bb", 900, 80, "Bb", "verde", o=0, w=60), ov("ba", 900, 80, "Ba", "gris", o=0, w=60),
              ov("p", 1100, 60, "properdina", "morado"),
              nota("conv", 600, 410, "C3bBb = convertasa de C3", "verde", o=0),
              ov("n1", 560, 120, "C3b", "azul", o=0, w=60), ov("n2", 700, 120, "C3b", "azul", o=0, w=60), ov("n3", 780, 180, "C3b", "azul", o=0, w=60),
              nota("c5", 600, 470, "C3b₂Bb = convertasa de C5", "rojo", o=0),
          ],
          "beats": [
              B("Y la alternativa, que ha caído en el examen de febrero y en las recopilaciones. Todo empieza con algo curioso: el C3 del plasma se rompe solo, poquito a poco, todo el tiempo.", efecto=[{"en": "c3", "radio": 50}]),
              B("Si el C3b cae en el plasma, se inactiva. Pero si cae sobre un microbio, se pega con un enlace muy fuerte.", mueve={"c3": {"o": 0}, "c3b": {"o": 1, "x": 600, "y": 285, "dur": 1.8}}, efecto=[{"en": "c3b", "retraso": 1.8, "color": "#2f6fb0"}]),
              B("Se le une el factor B…", mueve={"fb": {"x": 690, "y": 285, "dur": 1.6}, "bb": {"x": 690, "y": 285, "dur": 1.6}, "ba": {"x": 690, "y": 285, "dur": 1.6}}),
              B("…y el factor D lo corta: Ba se va, y Bb se queda. C3b con Bb es la convertasa de C3 de esta vía.", rotulo="C3bBb",
                mueve={"fd": {"x": 760, "y": 230, "dur": 1.2}, "fb": {"o": 0, "retraso": 1.2}, "bb": {"o": 1, "retraso": 1.2}, "ba": {"o": 1, "x": 900, "y": 60, "dur": 1.4, "retraso": 1.3}, "conv": {"o": 1, "retraso": 1.6}},
                efecto=[{"en": "bb", "retraso": 1.2, "color": "#2e7d5b"}]),
              B("Es inestable, y la properdina, que viene de los neutrófilos, la estabiliza.", mueve={"p": {"x": 650, "y": 220, "dur": 1.6}, "fd": {"o": 0}, "ba": {"o": 0}}),
              B("Y aquí está el bucle: esta convertasa corta más C3, que da más C3b, que forma más convertasas. Por eso se acelera tanto.", rotulo="Bucle de amplificación",
                mueve={"n1": {"o": 1, "y": 285, "retraso": .4}, "n2": {"o": 1, "y": 285, "retraso": .9}, "n3": {"o": 1, "y": 285, "x": 830, "retraso": 1.4}},
                efecto=[{"en": "n1", "retraso": .4}, {"en": "n2", "retraso": .9}, {"en": "n3", "retraso": 1.4}], camara={"x": 650, "y": 280, "z": 1.1}),
              B("Con otro C3b más, se convierte en convertasa de C5. ¿Y por qué ataca al microbio y no a nosotros? Porque nuestras células tienen proteínas que la frenan, y los microbios no.", mueve={"c5": {"o": 1}}, camara={"x": 600, "y": 300, "z": 1.0})]})

E.append({"tipo": "tabla", "titulo": "Las convertasas, para no liarse", "apartado": "6.1 Las convertasas de C3 y C5", "compacta": False,
          "columnas": ["Vía", "Convertasa de C3", "Convertasa de C5"],
          "filas": [["Clásica y lectinas", "**C4b2a**", "**C4b2a3b**"], ["Alternativa", "**C3bBb**", "**C3b₂Bb**"]],
          "beats": [B("Antes del ataque final, ordenemos las convertasas, que confunden mucho."),
                    B("En la clásica y en la de las lectinas: C4b2a para C3, y C4b2a3b para C5.", muestra=0),
                    B("En la alternativa: C3bBb para C3, y C3b2Bb para C5. Todas las de C5 cortan C5 en C5a, que inflama, y C5b, que empieza el agujero.", muestra=1)]})

c9 = [ov(f"c9_{k}", 1000 + 30 * k, 90 + 20 * (k % 2), "C9", "rojo", w=44, h=26, o=0) for k in range(5)]
E.append({"tipo": "mecanismo", "titulo": "IMPORTANTE: el complejo de ataque a la membrana", "apartado": "6.2 Montaje del complejo de ataque a la membrana",
          "membrana": 330, "fuera": "Plasma", "dentro": "Bacteria", "camara": {"x": 600, "y": 300, "z": 1.35},
          "actores": [
              ov("c5b", 600, 80, "C5b", "naranja", w=70), ov("c6", 250, 150, "C6", "verde", w=60), ov("c7", 950, 150, "C7", "verde", w=60),
              ov("c8", 250, 80, "C8", "azul", w=60)] + c9 + [
              {"id": "poro", "tipo": "poro", "x": 600, "y": 330, "o": 0, "nombre": "Poro de C9 (10 nm)", "color": "rojo", "s": 1.4},
              nota("agua", 600, 470, "Entra agua → la bacteria revienta (lisis osmótica)", "azul", o=0),
              nota("perf", 600, 40, "La perforina de CTL y NK se parece a C9", "morado", o=0)],
          "beats": [
              B("Y llegamos a la pregunta que más se repite, cinco veces: el complejo de ataque a la membrana. Empieza con C5b, que sale de la convertasa de C5.", efecto=[{"en": "c5b", "radio": 50}]),
              B("C5b se une a C6 y a C7. C7 cambia de forma y el complejo se mete en la membrana de la bacteria.", rotulo="C5b-6-7",
                mueve={"c6": {"x": 560, "y": 200, "dur": 1.6}, "c7": {"x": 640, "y": 200, "dur": 1.6, "retraso": .3}, "c5b": {"y": 200, "dur": 1.2}, "c5b@": {}}),
              B("Se suma C8, que también se inserta y hace un poro pequeño.", rotulo="C5b-8",
                mueve={"c5b": {"y": 300, "dur": 1.4}, "c6": {"y": 300, "dur": 1.4}, "c7": {"y": 300, "dur": 1.4}, "c8": {"x": 600, "y": 250, "dur": 1.6}}),
              B("Y entonces llegan entre diez y dieciséis C9, que se polimerizan en un anillo: un poro de unos diez nanómetros.", rotulo="Poli-C9",
                mueve={**{f"c9_{k}": {"o": 1, "x": 520 + 40 * k, "y": 330, "dur": 1.6, "retraso": .3 * k} for k in range(5)}, "poro": {"o": 1, "retraso": 2.4}},
                camara={"x": 600, "y": 320, "z": 1.6}),
              B("Por ese agujero entra agua y la bacteria revienta: lisis osmótica. Es clave, por ejemplo, frente a Neisseria.", mueve={"agua": {"o": 1}}, efecto=[{"en": "poro", "radio": 120, "color": "#2f6fb0"}]),
              B("Fijaos que esta fase final ya no corta nada: solo ensambla piezas. Y la perforina de los CTL y de las NK es parecida a C9, por eso también hace poros.", mueve={"perf": {"o": 1}}, camara={"x": 600, "y": 280, "z": 1.0})]})
del E[-1]["beats"][1]["mueve"]["c5b@"]

E.append({"tipo": "tabla", "titulo": "IMPORTANTE: los frenos del complemento", "apartado": "7 Regulación del complemento", "compacta": False,
          "columnas": ["Freno", "Qué hace"],
          "filas": [["**C1-INH**", "Bloquea el **inicio** (C1r, C1s, MASP)"],
                    ["**DAF (CD55)**, **MCP (CD46)**, **CR1**, **factor H**, C4bp", "Deshacen o impiden las **convertasas**"],
                    ["**Factor I**", "**Degrada** C3b y C4b (con cofactores)"],
                    ["**CD59**", "Impide que **C9** forme el poro en nuestras células"]],
          "beats": [B("Y ahora los frenos, que también han caído, y que explican por qué el complemento no nos ataca a nosotros: están en nuestras células, no en los microbios. El C1-INH bloquea el inicio de la clásica y de las lectinas.", muestra=0),
                    B("DAF, MCP, CR1, el factor H y C4bp deshacen o impiden las convertasas.", muestra=1),
                    B("El factor I degrada C3b y C4b, ayudado por esos mismos cofactores.", muestra=2),
                    B("Y CD59 impide que C9 forme el poro sobre nuestras propias células. Al contrario que todos estos, la properdina es un regulador positivo.", muestra=3)]})

E.append({"tipo": "lista", "titulo": "Para qué sirve el complemento", "apartado": "8 Funciones efectoras del complemento",
          "items": ["**Opsonización**: el **C3b** recubre al microbio y el fagocito lo reconoce por **CR1**",
                    "**Inflamación**: anafilatoxinas **C5a > C3a > C4a** (C5a atrae leucocitos)",
                    "**Lisis** por el **CAM** (Neisseria)",
                    "Limpia **inmunocomplejos**: los eritrocitos (CR1) los llevan al hígado y bazo",
                    "Ayuda al **B**: **C3d** por **CR2** (CD21)"],
          "beats": [B("Y terminamos con para qué sirve, que es lo que une todo. Primero, opsonizar: el C3b recubre al microbio y el fagocito lo reconoce por su receptor CR1 y se lo come.", muestra=0),
                    B("Segundo, inflamar, con las anafilatoxinas. Ojo al orden de potencia: C5a, más que C3a, más que C4a. La C5a además atrae leucocitos.", muestra=1),
                    B("Tercero, agujerear al microbio con el complejo de ataque.", muestra=2),
                    B("Cuarto, limpiar inmunocomplejos: los eritrocitos los llevan por su CR1 al hígado y al bazo.", muestra=3),
                    B("Y quinto, ayudar al linfocito B: el C3d se une a CR2, CD21, que es su correceptor. Mucho ánimo en el test.", muestra=4)]})

g = {"nombre": "inmuno_t11_12_repaso", "marca": "Inmunología · Temas 11-12", "tema": "Temas 11-12",
     "voz": {"motor": "edge", "voz": "es-ES-AlvaroNeural", "velocidad": "+8%"}, "escenas": E}
json.dump(g, open(os.path.join(AQUI, "guion.json"), "w"), ensure_ascii=False, indent=1)
print(len(E), "escenas,", sum(len(b["texto"].split()) for e in E for b in e["beats"]), "palabras")
