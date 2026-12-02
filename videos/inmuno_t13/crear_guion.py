"""Genera videos/inmuno_t13/guion.json: Inmunología, Tema 13 completo (fuente: INMUNO_T13.pdf, apuntes de Javier)."""
import json, os, copy
AQUI = os.path.dirname(os.path.abspath(__file__))
prueba = json.load(open(os.path.join(AQUI, "..", "prueba_jakstat", "guion.json")))
def de_prueba(pred):
    return copy.deepcopy(next(e for e in prueba["escenas"] if pred(e)))

AP = {"o": 1, "s": 1, "dur": 0.5}
def fos(id, en, dx, dy): return {"id": id, "tipo": "fosfato", "en": en, "dx": dx, "dy": dy, "o": 0, "s": 0.3}
def B(texto, **k): d = {"texto": texto}; d.update(k); return d
def seccion(n, titulo, sub, texto): return {"tipo": "seccion", "numero": str(n), "titulo": titulo, "subtitulo": sub, "beats": [B(texto)]}
def lista(titulo, items, beats): return {"tipo": "lista", "titulo": titulo, "items": items, "beats": beats}
def tabla(titulo, cols, filas, beats): return {"tipo": "tabla", "titulo": titulo, "columnas": cols, "filas": filas, "beats": beats}

E = []
# ============================ PORTADA ============================
E.append({"tipo": "portada", "etiqueta": "Inmunología · Tema 13",
          "titulo": "Citocinas, quimiocinas y sus receptores",
          "subtitulo": "Cómo se hablan las células del sistema inmunitario",
          "beats": [B("Vamos con el Tema 13 entero: las citocinas, las quimiocinas y sus receptores."),
                    B("Es decir, cómo producen, reciben, integran y apagan señales las células inmunitarias para coordinarse.", muestra="sub")]})

# ============================ BLOQUE 1 ============================
E.append(seccion(1, "La comunicación en el sistema inmunitario", "Detectar, comunicar y coordinar",
                 "Empezamos por la idea de fondo: las células del sistema inmunitario son un equipo que necesita hablarse."))
E.append({"tipo": "pasos", "titulo": "Detectar, comunicar, coordinar",
          "pasos": [{"titulo": "Detectar", "texto": "Los **PRR** (como los TLR) reconocen **PAMP** de microbios y **DAMP** de células dañadas."},
                    {"titulo": "Comunicar", "texto": "Se liberan citocinas como **TNF, IL-1 e IL-6**, que llegan incluso al hígado y al hipotálamo."},
                    {"titulo": "Coordinar", "texto": "Cada célula que recibe el mensaje hace algo **distinto**."}],
          "pie": "El **contexto define el resultado**. Citocina **no** es sinónimo de inflamación.",
          "beats": [B("La respuesta sigue una secuencia. Primero, detectar: los receptores de reconocimiento de patrones, los PRR, como los TLR, reconocen los PAMP, que son moléculas típicas de los microbios, y los DAMP, que sueltan nuestras propias células cuando se dañan.", muestra=0),
                    B("Segundo, comunicar: se liberan citocinas como el TNF, la IL-1 y la IL-6, que pueden llegar incluso al hígado, que fabrica proteínas de fase aguda, y al hipotálamo, que produce fiebre.", muestra=1),
                    B("Y tercero, coordinar: cada célula que recibe el mensaje hace algo distinto.", muestra=2),
                    B("De ahí la idea clave de todo el tema: el contexto define el resultado. Y por eso citocina no es sinónimo de inflamación: hay citocinas activadoras, reguladoras e inhibitorias, y las quimiocinas se encargan de la migración.", muestra="pie")]})
E.append({"tipo": "diagrama", "titulo": "Una red de comunicación",
          "nodos": [{"id": "th", "texto": "Linfocito Th", "sub": "centro de la red", "x": .5, "y": .45, "color": "morado", "forma": "ovalo", "w": 250, "h": 120},
                    {"id": "inn", "texto": "Inmunidad innata", "sub": "macrófagos, DC, NK: señales rápidas", "x": .16, "y": .2, "color": "naranja", "w": 300, "h": 100},
                    {"id": "ada", "texto": "Inmunidad adaptativa", "sub": "expande y especializa", "x": .84, "y": .2, "color": "azul", "w": 300, "h": 100},
                    {"id": "tej", "texto": "Tejido", "sub": "epitelio, endotelio, fibroblastos", "x": .5, "y": .88, "color": "verde", "w": 330, "h": 100}],
          "flechas": [{"de": "inn", "a": "th", "color": "naranja"}, {"de": "th", "a": "ada", "color": "morado"},
                      {"de": "th", "a": "tej", "color": "morado"}, {"de": "tej", "a": "inn", "color": "verde", "curva": -.25}],
          "beats": [B("Las citocinas las fabrican tres grupos que se hablan entre sí. La inmunidad innata, con macrófagos, células dendríticas y NK, da señales rápidas.", muestra="inn"),
                    B("La adaptativa, sobre todo los linfocitos T colaboradores, expande y especializa la respuesta.", muestra="ada"),
                    B("Y el propio tejido, epitelio, endotelio y fibroblastos, crea el microambiente inflamatorio.", muestra="tej"),
                    B("En el centro está el linfocito Th: con distintas citocinas da instrucciones a casi todas las demás células.", muestra=["th", "inn>th", "th>ada", "th>tej", "tej>inn"], pulso="th")]})

# ---- ¡Alerta, infección! (con células) ----
E.append({"tipo": "mecanismo", "titulo": "¡Alerta, infección! La red en acción", "fondo": "vaso", "membrana": 250, "fuera": "Vaso sanguíneo", "dentro": "Tejido infectado",
          "camara": {"x": 600, "y": 330, "z": 1.0},
          "actores": [
              {"id": "mac", "tipo": "celula", "forma": "macrofago", "x": 300, "y": 450, "r": 62, "color": "naranja", "texto": "Macrófago"},
              {"id": "bac1", "tipo": "ovalo", "x": 150, "y": 520, "w": 46, "h": 22, "color": "verde"},
              {"id": "bac2", "tipo": "ovalo", "x": 190, "y": 560, "w": 46, "h": 22, "color": "verde", "rot": 30},
              {"id": "tnf", "tipo": "citocina", "x": 330, "y": 430, "s": .5, "o": 0, "texto": ""},
              {"id": "il1", "tipo": "citocina", "x": 330, "y": 430, "s": .5, "o": 0, "texto": "", "color": "rojo"},
              {"id": "cx", "tipo": "ovalo", "x": 330, "y": 430, "w": 40, "h": 24, "color": "azul", "o": 0, "texto": ""},
              {"id": "cx2", "tipo": "ovalo", "x": 330, "y": 430, "w": 40, "h": 24, "color": "azul", "o": 0},
              {"id": "n1", "tipo": "celula", "forma": "neutrofilo", "x": -80, "y": 120, "r": 42, "color": "azul", "texto": "Neutrófilo"},
              {"id": "dc", "tipo": "celula", "forma": "dendritica", "x": 520, "y": 470, "r": 34, "color": "morado", "texto": "Dendrítica"},
              {"id": "gang", "tipo": "nota", "x": 1010, "y": 330, "texto": "Ganglio linfático", "color": "morado", "o": 0},
              {"id": "th", "tipo": "celula", "forma": "linfocito", "x": 1000, "y": 450, "r": 40, "color": "azul", "texto": "Th", "o": 0},
              {"id": "th2", "tipo": "celula", "forma": "linfocito", "x": 1000, "y": 450, "r": 34, "color": "azul", "o": 0},
              {"id": "th3", "tipo": "celula", "forma": "linfocito", "x": 1000, "y": 450, "r": 34, "color": "azul", "o": 0},
              {"id": "treg", "tipo": "celula", "forma": "linfocito", "x": 1140, "y": 560, "r": 36, "color": "morado", "texto": "Treg", "o": 0},
          ],
          "beats": [
              B("Veamos la red funcionando. En una herida infectada, el macrófago reconoce las bacterias.", efecto=[{"en": "mac", "radio": 70}], mueve={"mac": {"agita": .4}}),
              B("Y libera TNF, IL-1 y CXCL8.", mueve={"tnf": {"o": 1, "x": 420, "y": 270, "dur": 2}, "il1": {"o": 1, "x": 520, "y": 280, "dur": 2.2, "retraso": .3},
                                                    "cx": {"o": 1, "x": 360, "y": 260, "dur": 2, "retraso": .6}, "cx2": {"o": 1, "x": 600, "y": 262, "dur": 2.2, "retraso": .8}}),
              B("El TNF y la IL-1 activan el endotelio de los vasos cercanos, que expresa moléculas de adhesión, y la CXCL8 marca el camino.", efecto=[{"en": "tnf", "radio": 80, "retraso": .3}, {"en": "il1", "radio": 80, "retraso": .6}]),
              B("Así, los neutrófilos de la sangre se pegan, salen del vaso, lo que llamamos extravasación, y llegan al foco.",
                mueve={"n1": {"x": 380, "y": 205, "dur": 2.6}}, rotulo="Extravasación"),
              B("Mientras tanto, una célula dendrítica lleva el antígeno al ganglio.", mueve={"n1": {"x": 150, "y": 420, "dur": 2.2}, "dc": {"x": 880, "y": 450, "dur": 3.2, "retraso": .4}, "gang": {"o": 1, "retraso": .4}},
                camara={"x": 820, "y": 400, "z": 1.3, "retraso": .6}),
              B("Allí el Th se activa y fabrica IL-2, que lo hace multiplicarse.", mueve={"th": {"o": 1, "dur": .5}, "th2": {"o": 1, "x": 1080, "y": 400, "retraso": 1.6}, "th3": {"o": 1, "x": 1080, "y": 500, "retraso": 2.0}},
                efecto=[{"en": "th", "radio": 60, "retraso": .8}], rotulo="IL-2: proliferación"),
              B("Y para que esto no crezca sin control, los Treg captan la IL-2 y, con la IL-10, frenan la respuesta.", mueve={"treg": {"o": 1, "x": 1120, "y": 560}}, efecto=[{"en": "treg", "radio": 60, "retraso": .8, "color": "#6a3fa0"}], rotulo="Freno: Treg + IL-10"),
              B("Todo se basa en una regla: solo responde la célula que tiene el receptor adecuado.", camara={"x": 600, "y": 300, "z": 1.0})]})

E.append(lista("Las citocinas: qué son", [
    "Proteínas o glicoproteínas **solubles**, de bajo peso molecular (**menos de 30 kDa**)",
    "**Secreción breve y autolimitada**: solo al activarse la célula",
    "Actúan a **concentraciones bajas**: sus receptores tienen mucha afinidad",
    "Acción **local o sistémica**; solo responde quien tiene **el receptor**",
    "Provocan un **cambio funcional**: la célula cambia los genes que expresa"],
    [B("Definición. Las citocinas, del griego cito, célula, y kinein, moverse, son proteínas o glicoproteínas reguladoras solubles, de bajo peso molecular: menos de 30 kilodalton.", muestra=0),
     B("La célula solo las fabrica cuando se activa, y deja de hacerlo al acabar el estímulo: secreción breve y autolimitada.", muestra=1),
     B("Como sus receptores tienen mucha afinidad, actúan a concentraciones bajas.", muestra=2),
     B("La mayoría actúa cerca, aunque algunas pasan a la sangre. Y solo responde quien tiene el receptor específico, cuya cantidad además está regulada.", muestra=3),
     B("Al unirse provocan un cambio funcional, porque la célula cambia los genes que expresa.", muestra=4)]))

# ---- modos de acción (células y mensajes) ----
E.append({"tipo": "mecanismo", "titulo": "Modos de acción: la distancia decide", "membrana": None, "camara": {"x": 600, "y": 300, "z": 1},
          "actores": [
              {"id": "a", "tipo": "celula", "x": 200, "y": 210, "r": 55, "color": "naranja", "texto": "Autocrina"},
              {"id": "ma", "tipo": "citocina", "x": 245, "y": 175, "s": .45, "o": 0, "texto": ""},
              {"id": "p1", "tipo": "celula", "x": 470, "y": 200, "r": 50, "color": "verde", "texto": "Paracrina"},
              {"id": "p2", "tipo": "celula", "x": 620, "y": 200, "r": 46, "color": "verde"},
              {"id": "mp", "tipo": "citocina", "x": 510, "y": 200, "s": .45, "o": 0, "texto": ""},
              {"id": "e1", "tipo": "celula", "x": 880, "y": 160, "r": 46, "color": "rojo", "texto": "Endocrina"},
              {"id": "vaso", "tipo": "ovalo", "x": 1000, "y": 300, "w": 420, "h": 40, "color": "rojo", "rot": 0, "texto": "sangre", "fijo": True},
              {"id": "e2", "tipo": "celula", "x": 1110, "y": 470, "r": 40, "color": "rojo", "texto": "lejos"},
              {"id": "me", "tipo": "citocina", "x": 900, "y": 210, "s": .45, "o": 0, "texto": ""},
              {"id": "c1", "tipo": "celula", "x": 320, "y": 470, "r": 55, "color": "azul", "texto": "Por contacto"},
              {"id": "c2", "tipo": "celula", "x": 470, "y": 470, "r": 55, "color": "morado"},
              {"id": "nota", "tipo": "nota", "x": 760, "y": 540, "texto": "Solo hay efecto donde hay un receptor funcional", "o": 0},
          ],
          "beats": [
              B("Según la distancia, hay cuatro modos de acción. Autocrina: la citocina actúa sobre la propia célula que la fabrica, como la IL-2 en el linfocito T.", camara={"x": 260, "y": 220, "z": 1.8},
                mueve={"ma": {"o": 1, "x": 290, "y": 120, "dur": 1.2, "retraso": 1.5}}),
              B("Fijaos: sale y vuelve a su propia célula.", mueve={"ma": {"x": 225, "y": 170, "dur": 1.4}}, efecto=[{"en": "a", "radio": 60, "retraso": 1.2}]),
              B("Paracrina, sobre las células vecinas, que es lo más habitual.", camara={"x": 540, "y": 220, "z": 1.8}, mueve={"mp": {"o": 1, "x": 580, "y": 195, "dur": 1.6, "retraso": .8}},
                efecto=[{"en": "p2", "radio": 60, "retraso": 2.3}]),
              B("Endocrina: por la sangre, sobre células lejanas, como el TNF o la IL-6 en la fiebre.", camara={"x": 960, "y": 320, "z": 1.5},
                mueve={"me": {"o": 1, "x": 960, "y": 300, "dur": 1.5, "retraso": .5}}),
              B("Viaja por la sangre hasta su diana.", mueve={"me": {"x": 1100, "y": 415, "dur": 1.8}}, efecto=[{"en": "e2", "radio": 60, "retraso": 1.6}]),
              B("Y por contacto: la molécula se queda en la membrana, como CD40 ligando con CD40, o Fas ligando con Fas.", camara={"x": 400, "y": 450, "z": 1.7},
                mueve={"c1": {"x": 345, "dur": 1.6}, "c2": {"x": 445, "dur": 1.6}}, efecto=[{"en": "c2", "dx": -50, "radio": 40, "retraso": 1.6}]),
              B("En todos los casos solo hay efecto donde hay un receptor funcional. Y una citocina local puede volverse sistémica si su concentración sube mucho o se mantiene.", camara={"x": 600, "y": 300, "z": 1}, mueve={"nota": {"o": 1}})]})

E.append(tabla("Cinco propiedades: la red decide", ["Propiedad", "Qué significa", "Ejemplo"], [
    ["Pleiotropismo", "Una citocina, **efectos distintos** en células distintas", "IL-4 sobre B, timocitos y mastocitos"],
    ["Redundancia", "Varias citocinas, **el mismo efecto**", "IL-2, IL-4 e IL-5 hacen proliferar al B"],
    ["Sinergia", "Juntas hacen **más que la suma**", "IL-4 + IL-5: cambio a IgE"],
    ["Antagonismo", "Una **bloquea** a otra", "IFN-γ impide el cambio a IgE de la IL-4"],
    ["Cascada", "Una **induce** la siguiente", "IFN-γ → macrófago → IL-12 → más Th"]],
    [B("Cinco propiedades explican que una citocina no tenga un efecto fijo. Esto cae seguro, así que vamos una a una."),
     B("Pleiotropismo: una misma citocina tiene efectos distintos en células distintas. La IL-4 actúa sobre linfocitos B, timocitos y mastocitos.", muestra=0),
     B("Redundancia: varias citocinas producen el mismo efecto. La IL-2, la IL-4 y la IL-5 hacen proliferar al linfocito B. Por eso a veces una cubre la falta de otra.", muestra=1),
     B("Sinergia: dos juntas hacen más que la suma. La IL-4 y la IL-5 inducen el cambio a IgE.", muestra=2),
     B("Antagonismo: una bloquea a otra. El interferón gamma impide el cambio a IgE que induce la IL-4.", muestra=3),
     B("Y cascada: una induce la siguiente. El interferón gamma activa al macrófago, que fabrica IL-12, que estimula a más Th. Por eso la red no es una cadena lineal.", muestra=4)]))

E.append(lista("Las «puertas» que controlan la respuesta", [
    "**Expresión del receptor**: muchas células solo lo expresan al activarse",
    "**Concentración y gradiente**: poca cantidad, efecto local; mucha, sistémico",
    "**Vida media corta**: se degradan rápido y el efecto se apaga solo",
    "**Frenos**: IL-1Ra, receptores señuelo, IL-10, TGF-β y **SOCS** intracelulares"],
    [B("Como son señales muy potentes, se controlan en varias etapas. Primera puerta: la expresión del receptor. Muchas células solo lo expresan al activarse.", muestra=0),
     B("Segunda: la concentración y el gradiente. Poca cantidad da efecto local; mucha, sistémico.", muestra=1),
     B("Tercera: la vida media corta. Se degradan rápido, así que el efecto se apaga solo.", muestra=2),
     B("Y cuarta, los antagonistas y frenos: el IL-1Ra, que ocupa el receptor sin activarlo; los receptores señuelo, que atrapan la citocina sin dar señal; las citocinas reguladoras IL-10 y TGF-beta; y los frenos intracelulares SOCS.", muestra=3)]))

E.append(lista("Funciones, fármacos y nombres", [
    "Acompañan toda la respuesta: **activación**, **fase efectora** y **regulación**",
    "Son **dianas de fármacos** (anti-TNF, anti-IL-6R, anti-IL-17, anti-IL-1) o **fármacos** (interferones)",
    "Los nombres son **históricos**: el número de una interleucina **no** dice su función",
    "Clasificación funcional: inflamatorias, antivirales, de linfocitos, reguladoras, hematopoyéticas y quimiocinas"],
    [B("Las citocinas acompañan toda la respuesta: la activación, con TNF, IL-1 e IL-12 del macrófago e IL-2 en el ganglio; la fase efectora, con el interferón gamma activando al macrófago; y la regulación, con IL-10 y TGF-beta.", muestra=0),
     B("Además son dianas de fármacos, como los anti-TNF, anti-receptor de IL-6, anti-IL-17 o anti-IL-1, o son fármacos en sí, como los interferones.", muestra=1),
     B("Ojo con los nombres: son históricos. Unos vienen de la célula que las fabricaba, otros del primer efecto observado, como el TNF, que necrosaba tumores. Y las interleucinas están numeradas por orden de descubrimiento, así que el número no dice nada de su función.", muestra=2),
     B("Por función se agrupan en inflamatorias, antivirales, de regulación de linfocitos, de regulación y reparación, hematopoyéticas y quimiocinas, aunque una misma citocina puede estar en varios grupos.", muestra=3)]))

E.append(tabla("La clasificación más útil: la «cerradura»", ["Familia del receptor", "Qué la identifica", "Vía de señal"], [
    ["Tipo I (hematopoyetinas)", "Motivo **WSXWS**", "**JAK–STAT**"],
    ["Tipo II (interferones, IL-10)", "**Sin** WSXWS", "**JAK–STAT**"],
    ["Superfamilia TNFR", "Dominios ricos en **cisteína**", "Adaptadores **TRAF, TRADD**"],
    ["Familia IL-17R", "Dominio **SEFIR**", "**ACT1** y TRAF6"],
    ["Familia IL-1R", "Dominio **TIR**", "**MyD88** e IRAK"],
    ["Quimiocinas", "**GPCR** de siete hélices", "**Proteína G**"]],
    [B("La clasificación más útil es por la familia del receptor, porque su estructura determina la vía de señalización dentro de la célula. Es como fijarse en la cerradura."),
     B("Los receptores tipo I, de las hematopoyetinas, tienen el motivo WSXWS y usan JAK-STAT.", muestra=0),
     B("Los tipo II, de los interferones y la IL-10, no tienen WSXWS, pero también usan JAK-STAT.", muestra=1),
     B("La superfamilia del receptor de TNF tiene dominios ricos en cisteína y usa adaptadores como TRAF y TRADD.", muestra=2),
     B("La familia del receptor de IL-17 tiene un dominio SEFIR y usa ACT1 y TRAF6.", muestra=3),
     B("La del receptor de IL-1 tiene un dominio TIR y usa MyD88 e IRAK.", muestra=4),
     B("Y los receptores de quimiocinas son receptores acoplados a proteína G, de siete hélices.", muestra=5)]))

# ============================ BLOQUE 2 ============================
E.append(seccion(2, "Citocinas de clase I y de clase II", "Hematopoyetinas, interferones e IL-10: la vía JAK-STAT",
                 "Segundo bloque: las dos grandes familias que señalizan por JAK-STAT."))
E.append(de_prueba(lambda e: e["tipo"] == "lista"))  # clase I: lo que comparten
E.append(de_prueba(lambda e: e["tipo"] == "mecanismo" and "JAK-STAT" in e["titulo"]))
E.append(tabla("Cadenas compartidas", ["Cadena", "La comparten", "Para qué"], [
    ["**γc** (gamma común)", "IL-2, IL-4, IL-7, IL-9, IL-15, IL-21", "Con **JAK3**: crecimiento y supervivencia de linfocitos"],
    ["**βc** (beta común)", "IL-3, IL-5, GM-CSF", "Progenitores mieloides y **eosinófilos**"],
    ["**gp130**", "Familia de la **IL-6**", "Señaliza por **STAT3**"]],
    [B("Muchos receptores tienen una cadena específica, que reconoce la citocina, y una cadena compartida con otros, que transmite la señal."),
     B("La cadena gamma común la comparten la IL-2, 4, 7, 9, 15 y 21. Va con JAK3, y se encarga del crecimiento y la supervivencia de los linfocitos.", muestra=0),
     B("La cadena beta común, la IL-3, la IL-5 y el GM-CSF: progenitores mieloides y eosinófilos.", muestra=1),
     B("Y la gp130, toda la familia de la IL-6, que señaliza por STAT3. Compartir cadena no significa responder igual, pero explica la redundancia, y que un defecto en la cadena común afecte a varias citocinas a la vez.", muestra=2)]))
il2 = de_prueba(lambda e: e["tipo"] == "mecanismo" and "IL-2" in e["titulo"])
il2["titulo"] = "IMPORTANTE: el receptor de la IL-2"
E.append(il2)
E.append(de_prueba(lambda e: e["tipo"] == "comparacion"))  # X-SCID

# ---- IL-6 clásica vs trans ----
E.append({"tipo": "mecanismo", "titulo": "IL-6: clásica y trans-señalización", "membrana": 260, "dentro": "Interior de las células", "camara": {"x": 600, "y": 300, "z": 1},
          "actores": [
              {"id": "hep", "tipo": "nota", "x": 300, "y": 560, "texto": "Hepatocito", "color": "verde"},
              {"id": "otra", "tipo": "nota", "x": 900, "y": 560, "texto": "Cualquier otra célula", "color": "azul"},
              {"id": "sep", "tipo": "ovalo", "x": 600, "y": 420, "w": 6, "h": 340, "color": "gris", "fijo": True},
              {"id": "r6", "tipo": "cadena", "x": 260, "y": 260, "color": "verde", "tirosinas": False, "cola": False, "etiqueta": "IL-6R", "ey": 60},
              {"id": "g1", "tipo": "cadena", "x": 340, "y": 260, "color": "turquesa", "etiqueta": "gp130", "ey": 165},
              {"id": "g2", "tipo": "cadena", "x": 900, "y": 260, "color": "turquesa", "etiqueta": "gp130", "ey": 165},
              {"id": "i6a", "tipo": "citocina", "x": 300, "y": -80, "texto": "IL-6"},
              {"id": "i6b", "tipo": "citocina", "x": 700, "y": -80, "texto": "IL-6"},
              {"id": "sr", "tipo": "ovalo", "x": 760, "y": 60, "w": 70, "h": 40, "color": "verde", "texto": "sIL-6R", "tam": 13, "o": 0},
              {"id": "s3a", "tipo": "stat", "x": 300, "y": 470, "texto": "STAT3", "o": 0},
              {"id": "s3b", "tipo": "stat", "x": 900, "y": 470, "texto": "STAT3", "o": 0},
              {"id": "sg", "tipo": "ovalo", "x": 1080, "y": 90, "w": 150, "h": 44, "color": "gris", "texto": "sgp130 (señuelo)", "tam": 14, "o": 0},
              {"id": "toci", "tipo": "nota", "x": 600, "y": 40, "texto": "Tocilizumab bloquea las dos", "color": "rojo", "o": 0},
          ],
          "beats": [
              B("Ahora la IL-6, que tiene un truco. Su receptor tiene dos piezas repartidas de forma muy distinta: la gp130, que transmite la señal por JAK1 y STAT3, está en casi todas las células.", efecto=[{"en": "g1", "radio": 50}, {"en": "g2", "radio": 50}]),
              B("Pero el IL-6R, que es la pieza que capta la IL-6, solo está en la membrana de los hepatocitos y algunos leucocitos.", efecto=[{"en": "r6", "radio": 50, "color": "#2e7d5b"}]),
              B("En la señalización clásica, la IL-6 usa ese IL-6R de membrana, así que solo responden esas pocas células, con efectos antiinflamatorios y regenerativos: el hígado fabrica proteínas de fase aguda.", rotulo="Clásica",
                camara={"x": 300, "y": 280, "z": 1.6}, mueve={"i6a": {"y": 130, "dur": 1.8, "retraso": .5}, "s3a": {"o": 1, "retraso": 2.5}}, efecto=[{"en": "s3a", "retraso": 3}]),
              B("Pero el IL-6R puede soltarse y circular libre. Entonces la IL-6 se une a él…", rotulo="Trans-señalización",
                camara={"x": 820, "y": 260, "z": 1.5}, mueve={"sr": {"o": 1}, "i6b": {"x": 760, "y": 20, "dur": 1.6, "retraso": .8}}),
              B("…y el complejo activa la gp130 de cualquier célula, aunque no tenga IL-6R. Es la trans-señalización: amplía mucho el alcance y es proinflamatoria.",
                mueve={"sr": {"x": 885, "y": 150, "dur": 1.8}, "i6b": {"x": 920, "y": 110, "dur": 1.8}, "s3b": {"o": 1, "retraso": 2}}, efecto=[{"en": "s3b", "retraso": 2.4, "color": "#c8443a"}]),
              B("Su freno natural es la sgp130, una gp130 soluble que atrapa el complejo sin poder transmitir nada: un señuelo.", mueve={"sg": {"o": 1}}, camara={"x": 950, "y": 200, "z": 1.4}),
              B("Y el tocilizumab bloquea el IL-6R de membrana y el soluble, y con ello las dos vías.", camara={"x": 600, "y": 300, "z": 1}, mueve={"toci": {"o": 1}})]})

# ---- IL-12 / IFN-γ / macrófago (bucle) ----
E.append({"tipo": "mecanismo", "titulo": "IMPORTANTE: IL-12, Th1 e IFN-γ", "membrana": None, "camara": {"x": 600, "y": 300, "z": 1},
          "actores": [
              {"id": "mac", "tipo": "celula", "forma": "macrofago", "x": 260, "y": 300, "r": 85, "color": "naranja", "texto": "Macrófago / DC"},
              {"id": "mic", "tipo": "ovalo", "x": 250, "y": 300, "w": 40, "h": 20, "color": "verde"},
              {"id": "t4", "tipo": "celula", "forma": "linfocito", "x": 900, "y": 200, "r": 60, "color": "azul", "texto": "T CD4"},
              {"id": "th1", "tipo": "celula", "forma": "linfocito", "x": 900, "y": 200, "r": 60, "color": "morado", "texto": "Th1", "o": 0},
              {"id": "nk", "tipo": "celula", "forma": "linfocito", "x": 920, "y": 450, "r": 50, "color": "verde", "texto": "NK"},
              {"id": "i12a", "tipo": "citocina", "x": 330, "y": 270, "s": .55, "o": 0, "texto": "IL-12"},
              {"id": "i12b", "tipo": "citocina", "x": 330, "y": 320, "s": .55, "o": 0, "texto": "IL-12"},
              {"id": "st4", "tipo": "nota", "x": 900, "y": 95, "texto": "TYK2 + JAK2 → STAT4", "color": "azul", "o": 0},
              {"id": "g1", "tipo": "citocina", "x": 880, "y": 220, "s": .55, "o": 0, "color": "morado", "texto": "IFN-γ"},
              {"id": "g2", "tipo": "citocina", "x": 900, "y": 450, "s": .55, "o": 0, "color": "morado", "texto": "IFN-γ"},
              {"id": "m1", "tipo": "nota", "x": 260, "y": 470, "texto": "Macrófago M1: NO y ROS, mata lo fagocitado", "color": "rojo", "o": 0},
          ],
          "beats": [
              B("Esto ha caído muchas veces. La IL-12 la fabrican los macrófagos y las células dendríticas cuando reconocen microbios, sobre todo intracelulares.", efecto=[{"en": "mac", "radio": 80}], mueve={"mac": {"agita": .3}}),
              B("Su receptor está en los T CD4 recién activados y en las NK.", mueve={"i12a": {"o": 1, "x": 830, "y": 210, "dur": 2.4, "retraso": .3}, "i12b": {"o": 1, "x": 850, "y": 430, "dur": 2.6, "retraso": .6}}),
              B("Al unirse, se activan TYK2 y JAK2, que fosforilan STAT4. Y STAT4 pone en marcha el programa tipo 1: el T CD4 se diferencia en Th1.",
                mueve={"st4": {"o": 1}, "i12a": {"o": 0, "retraso": .5}, "i12b": {"o": 0, "retraso": .5}, "t4": {"o": 0, "dur": 1.2, "retraso": 2.2}, "th1": {"o": 1, "dur": 1.2, "retraso": 2.2}},
                efecto=[{"en": "th1", "radio": 80, "retraso": 2.8, "color": "#6a3fa0"}], rotulo="STAT4 → Th1"),
              B("Tanto los Th1 como las NK fabrican interferón gamma…", mueve={"g1": {"o": 1, "x": 370, "y": 260, "dur": 2.4, "retraso": .4}, "g2": {"o": 1, "x": 360, "y": 350, "dur": 2.6, "retraso": .6}}),
              B("…que activa al macrófago. Por eso la IL-12 es un puente: la produce la inmunidad innata e instruye a la adaptativa.", efecto=[{"en": "mac", "radio": 90, "color": "#6a3fa0"}], mueve={"mac": {"agita": 1}, "g1": {"o": 0, "retraso": .6}, "g2": {"o": 0, "retraso": .6}}),
              B("Y además forma un bucle: el macrófago activado fabrica más IL-12.", mueve={"i12a": {"o": 1, "x": 330, "y": 270, "dur": .1}, "i12b": {"o": 1, "x": 330, "y": 320, "dur": .1}}, rotulo="Bucle positivo"),
              B("El interferón gamma provoca la activación clásica del macrófago, M1: más óxido nítrico y especies reactivas de oxígeno, y ya es capaz de matar los patógenos intracelulares que ha fagocitado.",
                mueve={"m1": {"o": 1}, "mic": {"o": 0, "s": .2, "dur": 2, "retraso": 2.5}}, efecto=[{"en": "mic", "retraso": 2.5, "color": "#c8443a"}])]})

E.append(lista("El IFN-γ hace mucho más", [
    "Lo fabrican **NK, ILC1, Th1 y CD8**; va por IFNGR1/2, JAK1/JAK2 y **STAT1**",
    "Activa al macrófago (**M1**) y aumenta el **MHC de clase I y II**",
    "Refuerza la respuesta **Th1** (vía T-bet) e **inhibe la Th2**",
    "En el B favorece el cambio a **IgG opsonizantes**; apoya a **CTL y NK**"],
    [B("Resumamos el interferón gamma. Lo fabrican NK, ILC1, Th1 y CD8, y actúa por su receptor IFNGR, con JAK1, JAK2 y STAT1.", muestra=0),
     B("Activa al macrófago y además aumenta el MHC de clase uno y dos, con lo que las células presentan mejor los antígenos.", muestra=1),
     B("Refuerza la respuesta Th1, a través de STAT1 induce T-bet, e inhibe la Th2.", muestra=2),
     B("En los linfocitos B favorece el cambio a IgG opsonizantes, y apoya la citotoxicidad de CTL y NK.", muestra=3)]))

E.append(lista("Citocinas hematopoyéticas: el suministro de células", [
    "Células madre y progenitores: **SCF**, **IL-3** y **GM-CSF**",
    "Progenitores linfoides: **IL-7** (usa la γc)",
    "**G-CSF** → neutrófilos · **M-CSF** → monocitos y macrófagos",
    "**Eritropoyetina** (del riñón) → glóbulos rojos"],
    [B("Las citocinas también controlan cuántas células se fabrican. Sobre las células madre y los progenitores actúan el SCF, del estroma de la médula, la IL-3 y el GM-CSF.", muestra=0),
     B("Sobre los progenitores linfoides, la IL-7, que usa la cadena gamma común.", muestra=1),
     B("Y ya en cada línea, el G-CSF dirige la producción de neutrófilos, y el M-CSF la de monocitos y macrófagos.", muestra=2),
     B("La eritropoyetina, que fabrica el riñón, la de glóbulos rojos.", muestra=3)]))

E.append(tabla("Clase II: interferones y familia de la IL-10", ["Citocina", "La fabrican", "Para qué"], [
    ["IFN-α/β (**tipo I**)", "Células infectadas, macrófagos y sobre todo **pDC**", "Estado **antiviral**"],
    ["IFN-γ (**tipo II**)", "NK, ILC1, Th1, CD8", "Activa a los **fagocitos**"],
    ["IFN-λ (**tipo III**)", "DC y células epiteliales", "Protege las **mucosas**"],
    ["**IL-10**", "Treg, macrófagos, DC, B", "**Limita** la inflamación"]],
    [B("Las citocinas de clase II usan también JAK-STAT, pero con otro receptor: un heterodímero sin motivo WSXWS, en el que cada cadena lleva su quinasa."),
     B("El interferón alfa y beta, tipo uno, instala un estado antiviral. Lo fabrican las células infectadas, los macrófagos y sobre todo las células dendríticas plasmacitoides.", muestra=0),
     B("El interferón gamma, tipo dos, activa a los fagocitos.", muestra=1),
     B("El interferón lambda, tipo tres, protege las mucosas.", muestra=2),
     B("Y la IL-10 limita la inflamación.", muestra=3)]))

# ---- IFN tipo I: estado antiviral ----
E.append({"tipo": "mecanismo", "titulo": "IFN tipo I: el estado antiviral", "membrana": None, "camara": {"x": 600, "y": 300, "z": 1},
          "actores": [
              {"id": "inf", "tipo": "celula", "x": 230, "y": 300, "r": 110, "color": "rojo", "texto": "Célula infectada"},
              {"id": "v1", "tipo": "virus", "x": 210, "y": 270, "s": .8},
              {"id": "vec", "tipo": "celula", "x": 800, "y": 300, "r": 150, "color": "verde", "texto": "Célula vecina sana"},
              {"id": "ifn1", "tipo": "citocina", "x": 290, "y": 260, "s": .5, "o": 0, "texto": "IFN"},
              {"id": "ifn2", "tipo": "citocina", "x": 290, "y": 330, "s": .5, "o": 0, "texto": "IFN"},
              {"id": "isgf", "tipo": "ovalo", "x": 700, "y": 230, "w": 110, "h": 40, "color": "azul", "texto": "ISGF3", "o": 0},
              {"id": "pkr", "tipo": "ovalo", "x": 760, "y": 360, "w": 80, "h": 38, "color": "morado", "texto": "PKR", "o": 0},
              {"id": "oas", "tipo": "ovalo", "x": 860, "y": 390, "w": 80, "h": 38, "color": "naranja", "texto": "OAS", "o": 0},
              {"id": "mx", "tipo": "ovalo", "x": 900, "y": 230, "w": 80, "h": 38, "color": "turquesa", "texto": "Mx", "o": 0},
              {"id": "v2", "tipo": "virus", "x": 420, "y": 120, "s": .8, "o": 0},
              {"id": "nota", "tipo": "nota", "x": 800, "y": 520, "texto": "Además: ↑ MHC-I", "o": 0, "color": "azul"},
          ],
          "beats": [
              B("Veamos el interferón tipo uno. Cuando un virus infecta una célula, esta detecta el genoma viral y fabrica interferón alfa y beta.", mueve={"v1": {"agita": .5}}, efecto=[{"en": "inf", "radio": 80, "retraso": 1}]),
              B("Que actúa sobre ella misma y, sobre todo, sobre las células vecinas aún sanas.", mueve={"ifn1": {"o": 1, "x": 640, "y": 250, "dur": 2.4}, "ifn2": {"o": 1, "x": 640, "y": 340, "dur": 2.6, "retraso": .3}}),
              B("En ellas, el interferón se une a su receptor IFNAR y, por JAK-STAT, se forma ISGF3: STAT1, STAT2 e IRF9. Entra al núcleo y activa los genes estimulados por interferón.",
                mueve={"isgf": {"o": 1, "x": 770, "y": 290, "dur": 1.6, "retraso": 1}, "ifn1": {"o": 0}, "ifn2": {"o": 0}}, camara={"x": 800, "y": 300, "z": 1.5}),
              B("Sus proteínas bloquean el virus en varios puntos. La PKR fosforila eIF2 alfa, una pieza necesaria para fabricar proteínas, e impide que se fabriquen proteínas víricas.", mueve={"pkr": {"o": 1}}, efecto=[{"en": "pkr", "retraso": .3}]),
              B("La OAS activa la ARNasa L, que rompe el ARN vírico.", mueve={"oas": {"o": 1}}, efecto=[{"en": "oas", "retraso": .3}]),
              B("Y las GTPasas Mx impiden que se ensamblen virus nuevos.", mueve={"mx": {"o": 1}}, efecto=[{"en": "mx", "retraso": .3}]),
              B("Así, cuando el virus llega a la célula vecina, ya no le deja multiplicarse.", camara={"x": 600, "y": 300, "z": 1},
                mueve={"v2": {"o": 1, "x": 650, "y": 200, "dur": 2}, "isgf": {"o": 0}}, efecto=[{"en": "v2", "retraso": 2, "color": "#2e7d5b", "radio": 70}]),
              B("Fijaos, rebota.", mueve={"v2": {"x": 520, "y": 60, "o": 0, "dur": 1.6}}),
              B("Además, el interferón tipo uno aumenta el MHC de clase uno, para que los CD8 vean mejor las células infectadas. Y se usa como fármaco en algunas hepatitis víricas.", mueve={"nota": {"o": 1}})]})

E.append(comp := {"tipo": "comparacion", "titulo": "IFN-λ y la IL-10, el freno activo",
                  "izq": {"titulo": "IFN-λ (tipo III)", "items": ["Por dentro, como el tipo I: forma **ISGF3**", "Pero su receptor solo está en los **epitelios**", "Protección antiviral en las **mucosas** sin inflamar todo el cuerpo"]},
                  "der": {"titulo": "IL-10", "items": ["IL-10R1/R2 → JAK1/TYK2 → **STAT3** → **SOCS3**", "Las presentadoras fabrican menos **IL-12, TNF, IL-1, IL-6** y menos **MHC-II**", "Menos Th1, menos IFN-γ, **menos daño**", "Limita la inflamación **sin apagar del todo** la respuesta"]},
                  "beats": [B("Dos más de la clase dos. El interferón lambda funciona por dentro como el tipo uno, formando ISGF3, pero su receptor solo está en los epitelios. Así concentra la protección antiviral en las mucosas, la puerta de entrada de muchos virus, sin la inflamación de todo el cuerpo.", muestra="izq"),
                            B("Y la IL-10, el freno activo. Va por STAT3, que enciende un programa regulador con SOCS3. Las células presentadoras fabrican menos IL-12, TNF, IL-1 e IL-6, y expresan menos MHC dos y coestimulación. Como son ellas las que activan a los T, se forman menos Th1, hay menos interferón gamma y menos daño. Limita la inflamación sin apagar del todo la respuesta.", muestra="der")]})

E.append(tabla("Para memorizar: qué JAK y qué STAT", ["Citocina", "JAK", "STAT", "Resultado"], [
    ["IFN tipo I", "JAK1 / TYK2", "**STAT1 + STAT2**", "Antiviral"],
    ["IFN-γ", "JAK1 / JAK2", "**STAT1**", "Macrófago, Th1"],
    ["IL-2 e IL-7", "JAK1 / JAK3", "**STAT5**", "Proliferación y supervivencia"],
    ["IL-4", "JAK1 / JAK3", "**STAT6**", "Programa tipo 2"],
    ["IL-12", "TYK2 / JAK2", "**STAT4**", "Th1"],
    ["IL-6 e IL-10", "JAK1 (+JAK2 / TYK2)", "**STAT3**", "Fase aguda / regulación"]],
    [B("Las mismas JAK y STAT se reutilizan en muchos receptores, y la combinación es lo que da a cada citocina su efecto. Esta tabla conviene sabérsela."),
     B("Interferón tipo uno: JAK1 y TYK2, con STAT1 y STAT2: antiviral.", muestra=0),
     B("Interferón gamma: JAK1 y JAK2, con STAT1: macrófago y Th1.", muestra=1),
     B("IL-2 e IL-7: JAK1 y JAK3, con STAT5: proliferación y supervivencia.", muestra=2),
     B("IL-4: también JAK1 y JAK3, pero con STAT6: programa tipo dos.", muestra=3),
     B("IL-12: TYK2 y JAK2, con STAT4: Th1.", muestra=4),
     B("Y la IL-6 y la IL-10 van por STAT3.", muestra=5),
     B("Para que la señal no se quede encendida: los STAT activados encienden los genes de las SOCS, que inhiben a la JAK y al receptor, así que la señal fabrica su propio freno. Y además las fosfatasas quitan fosfatos y las PIAS impiden que los STAT se unan al ADN.")]))

# ============================ BLOQUE 3 ============================
E.append(seccion(3, "Familias TNF, IL-17 e IL-1", "Inflamar, sobrevivir o morir",
                 "Tercer bloque: las familias que no usan JAK-STAT. Mensajes que inflaman, que ayudan a sobrevivir o que mandan morir."))
E.append(lista("La superfamilia del TNF", [
    "Ligandos **triméricos**: de membrana y solubles",
    "Receptores con dominios ricos en **cisteína**",
    "Por dentro reclutan **adaptadores**: TRADD, TRAF, FADD",
    "Hacia **NF-κB y MAPK** (inflamación, supervivencia) o hacia la **caspasa-8** (muerte)"],
    [B("La familia del TNF está formada por ligandos triméricos, de tres piezas, que conectan inflamación, supervivencia, cooperación y muerte. Muchos están en la membrana y pueden liberarse en forma soluble.", muestra=0),
     B("Sus receptores tienen por fuera dominios ricos en cisteína…", muestra=1),
     B("…y por dentro reclutan adaptadores, TRADD, TRAF y FADD.", muestra=2),
     B("Y según cuáles se monten, la señal va hacia NF-kappa-B y MAPK, que son genes de inflamación y supervivencia, o hacia la caspasa-8, que es la muerte.", muestra=3)]))
E.append(tabla("Parejas ligando-receptor de la familia TNF", ["Ligando", "Receptor", "Función"], [
    ["TNF-α (macrófagos activados)", "TNFR1 y TNFR2", "Potente **proinflamatorio**"],
    ["Linfotoxina α / β", "—", "Inflamación / **organiza tejidos linfoides**"],
    ["**FasL**", "**Fas**", "Induce **apoptosis**"],
    ["**CD40L** (T CD4 activados)", "**CD40**", "Cooperación **T–B**"],
    ["**BAFF** y **APRIL**", "BAFF-R, TACI, BCMA", "Supervivencia del **B** y de la **célula plasmática**"]],
    [B("Cada pareja tiene su función. El TNF alfa, de los macrófagos activados, es un potente proinflamatorio, con dos receptores, TNFR1 y TNFR2.", muestra=0),
     B("La linfotoxina alfa participa en la inflamación, y la beta organiza los tejidos linfoides.", muestra=1),
     B("El Fas ligando induce la apoptosis a través de Fas.", muestra=2),
     B("El CD40 ligando, de los T CD4 activados, organiza la cooperación entre T y B a través de CD40.", muestra=3),
     B("Y BAFF y APRIL mantienen la supervivencia de los linfocitos B y de las células plasmáticas.", muestra=4)]))

TNFR = lambda id, x: {"id": id, "tipo": "cadena", "x": x, "y": 200, "color": "rojo", "dominios": 3, "tirosinas": False, "caja": {"texto": "DD", "color": "rojo"}}
E.append({"tipo": "mecanismo", "titulo": "TNFR1: ¿sobrevivir o morir?", "membrana": 200, "nucleo": {"x": 1030, "y": 620, "w": 420, "h": 250},
          "camara": {"x": 600, "y": 260, "z": 1.3},
          "actores": [
              {"id": "tnf", "tipo": "trimero", "x": 600, "y": -100, "texto": "TNF", "color": "naranja"},
              TNFR("r1", 470), TNFR("r2", 600), TNFR("r3", 730),
              {"id": "tradd", "tipo": "ovalo", "x": 600, "y": 400, "w": 100, "h": 38, "color": "morado", "texto": "TRADD", "o": 0},
              {"id": "ripk", "tipo": "ovalo", "x": 480, "y": 440, "w": 90, "h": 36, "color": "azul", "texto": "RIPK1", "o": 0},
              {"id": "traf", "tipo": "ovalo", "x": 720, "y": 440, "w": 90, "h": 36, "color": "verde", "texto": "TRAF2", "o": 0},
              {"id": "ciap", "tipo": "ovalo", "x": 600, "y": 470, "w": 80, "h": 34, "color": "turquesa", "texto": "cIAP", "o": 0},
              {"id": "nfkb", "tipo": "ovalo", "x": 700, "y": 470, "w": 100, "h": 38, "color": "naranja", "texto": "NF-κB", "o": 0},
              {"id": "c1", "tipo": "nota", "x": 600, "y": 530, "texto": "Complejo I: inflamación y supervivencia", "color": "verde", "o": 0},
              {"id": "fadd", "tipo": "ovalo", "x": 300, "y": 470, "w": 90, "h": 36, "color": "rojo", "texto": "FADD", "o": 0},
              {"id": "c8", "tipo": "ovalo", "x": 300, "y": 520, "w": 130, "h": 38, "color": "rojo", "texto": "Caspasa-8", "o": 0},
              {"id": "c2", "tipo": "nota", "x": 240, "y": 580, "texto": "Complejo II: apoptosis (o necroptosis)", "color": "rojo", "o": 0},
          ],
          "beats": [
              B("Los dos receptores del TNF se diferencian en su cola de dentro. El TNFR1 está en casi todas las células y tiene un dominio de muerte, una región que puede reclutar la maquinaria de muerte celular.", efecto=[{"en": "r2", "dy": 147, "radio": 40}]),
              B("El TNFR2 está en menos células y no lo tiene, así que da sobre todo señales de supervivencia."),
              B("El TNF, al ser un trímero, junta tres receptores.", mueve={"tnf": {"y": 30, "dur": 1.8}, "r1": {"x": 540, "dur": 1.6, "retraso": 1.2}, "r3": {"x": 660, "dur": 1.6, "retraso": 1.2}}),
              B("El dominio de muerte recluta a TRADD, que atrae a RIPK1, TRAF2 y cIAP. Este conjunto, unido a la membrana, es el complejo uno.", camara={"x": 600, "y": 380, "z": 1.5},
                mueve={"tradd": {"o": 1, "y": 380}, "ripk": {"o": 1, "x": 520, "y": 420, "retraso": .8}, "traf": {"o": 1, "x": 680, "y": 420, "retraso": 1.1}, "ciap": {"o": 1, "y": 450, "retraso": 1.4}}, rotulo="Complejo I"),
              B("El complejo uno activa NF-kappa-B y MAPK, y enciende genes de inflamación y supervivencia, entre ellos proteínas que protegen a la célula de morir. Es lo habitual.",
                mueve={"nfkb": {"o": 1, "x": 930, "y": 520, "dur": 2.4, "retraso": .6}, "c1": {"o": 1, "retraso": 2.5}}, camara={"x": 760, "y": 420, "z": 1.3}),
              B("Pero si el complejo uno no logra mantener la señal, TRADD y RIPK1 pasan al citosol y reclutan FADD y procaspasa-8: es el complejo dos.", rotulo="Complejo II",
                camara={"x": 420, "y": 440, "z": 1.5}, mueve={"tradd": {"x": 390, "y": 430, "dur": 1.6}, "ripk": {"x": 300, "y": 420, "dur": 1.6}, "fadd": {"o": 1, "retraso": 1.4}, "c8": {"o": 1, "retraso": 1.8}}),
              B("La caspasa-8 se activa y la célula muere por apoptosis. O, si la caspasa-8 está bloqueada, por necroptosis, una muerte más inflamatoria. Por eso el mismo receptor puede llevar a sobrevivir o a morir.",
                mueve={"c8": {"agita": 1}, "c2": {"o": 1, "retraso": 1}}, efecto=[{"en": "c8", "radio": 90, "color": "#c8443a", "retraso": .5}])]})
E.append(tabla("TNF: la dosis lo cambia todo", ["Cantidad", "Dónde actúa", "Efecto"], [
    ["Baja", "Local, en el tejido", "Activa endotelio y leucocitos: **contiene el foco**"],
    ["Moderada", "Pasa a la sangre", "**Fiebre**, proteínas de **fase aguda**, más leucocitos"],
    ["Masiva", "Todo el cuerpo", "**Shock séptico**: menos bombeo, CID, hipotensión, hipoglucemia"],
    ["Alta durante meses", "Crónico", "**Caquexia**"]],
    [B("El efecto del TNF depende de cuánto hay. A concentración baja se queda en el tejido, activa el endotelio y los leucocitos, y ayuda a contener el foco.", muestra=0),
     B("En cantidad moderada pasa a la sangre y produce efectos útiles: fiebre, proteínas de fase aguda y más leucocitos desde la médula.", muestra=1),
     B("Pero si la producción es masiva, como en una infección generalizada, el mismo programa daña todo el cuerpo: el corazón bombea menos, se forman pequeños coágulos, que es la coagulación intravascular diseminada, los vasos se dilatan y pierden líquido, y baja la glucosa. Es el shock séptico.", muestra=2),
     B("Y si el TNF se mantiene alto durante meses, consume las reservas y produce caquexia. En estos efectos sistémicos, el TNF coopera con la IL-1 y la IL-6.", muestra=3)]))

FAS = lambda id, x: {"id": id, "tipo": "cadena", "x": x, "y": 290, "color": "azul", "dominios": 3, "tirosinas": False, "caja": {"texto": "DD", "color": "rojo"}}
E.append({"tipo": "mecanismo", "titulo": "IMPORTANTE: Fas–FasL, apoptosis extrínseca", "membrana": 290, "fuera": "Contacto entre células", "dentro": "Linfocito que sobra",
          "camara": {"x": 600, "y": 340, "z": 1.2},
          "actores": [
              {"id": "ctl", "tipo": "nota", "x": 600, "y": 25, "texto": "Linfocito T activado / CTL", "color": "morado"},
              {"id": "fasl", "tipo": "trimero", "x": 600, "y": 80, "texto": "FasL", "color": "morado"},
              FAS("f1", 430), FAS("f2", 600), FAS("f3", 770),
              {"id": "fadd1", "tipo": "ovalo", "x": 500, "y": 560, "w": 80, "h": 32, "color": "rojo", "texto": "FADD", "o": 0},
              {"id": "fadd2", "tipo": "ovalo", "x": 700, "y": 560, "w": 80, "h": 32, "color": "rojo", "texto": "FADD", "o": 0},
              {"id": "pc1", "tipo": "ovalo", "x": 420, "y": 590, "w": 120, "h": 32, "color": "naranja", "texto": "procaspasa-8", "tam": 13, "o": 0},
              {"id": "pc2", "tipo": "ovalo", "x": 780, "y": 590, "w": 120, "h": 32, "color": "naranja", "texto": "procaspasa-8", "tam": 13, "o": 0},
              {"id": "disc", "tipo": "nota", "x": 600, "y": 568, "texto": "DISC", "color": "rojo", "o": 0, "tam": 26},
              {"id": "c3", "tipo": "ovalo", "x": 980, "y": 520, "w": 120, "h": 36, "color": "rojo", "texto": "Caspasa-3", "o": 0},
          ],
          "beats": [
              B("Otro clásico de examen. Imaginad que la infección se ha acabado y sobran linfocitos activados. ¿Cómo se retiran? Con Fas y Fas ligando: unos les dicen a otros «muérete», y mueren de forma ordenada."),
              B("El Fas ligando es un trímero de la membrana de los T activados y de los CTL. Se une a Fas en otra célula y, al ser trímero, junta tres Fas.",
                mueve={"fasl": {"y": 160, "dur": 1.6, "retraso": 1.5}, "f1": {"x": 535, "dur": 1.6, "retraso": 2.6}, "f3": {"x": 665, "dur": 1.6, "retraso": 2.6}}),
              B("Al quedar juntas, sus colas acercan sus dominios de muerte, que reclutan al adaptador FADD.", camara={"x": 600, "y": 430, "z": 1.6},
                mueve={"fadd1": {"o": 1, "x": 555, "y": 480}, "fadd2": {"o": 1, "x": 645, "y": 480, "retraso": .3}}),
              B("FADD tiene además un dominio efector de muerte que atrae a la procaspasa-8.", mueve={"pc1": {"o": 1, "x": 545, "y": 522, "retraso": .4}, "pc2": {"o": 1, "x": 655, "y": 522, "retraso": .7}}),
              B("El conjunto de Fas, FADD y procaspasa-8 es el DISC, el complejo de señalización inductor de muerte. Dentro de él, las procaspasas-8 quedan tan juntas que se activan entre ellas.",
                mueve={"disc": {"o": 1}, "pc1": {"agita": 1, "x": 560}, "pc2": {"agita": 1, "x": 640}}, efecto=[{"en": "disc", "radio": 70, "color": "#c8443a", "retraso": 1}], rotulo="DISC"),
              B("La caspasa-8 activa a las caspasas efectoras, como la caspasa-3, que desmontan la célula: apoptosis.", camara={"x": 760, "y": 460, "z": 1.4},
                mueve={"c3": {"o": 1, "agita": 1, "retraso": .6}}, efecto=[{"en": "c3", "radio": 90, "color": "#c8443a", "retraso": 1}]),
              B("Su función es la contracción de la respuesta. Por eso las mutaciones en Fas o Fas ligando producen síndromes linfoproliferativos: se acumulan linfocitos.", camara={"x": 600, "y": 340, "z": 1.1})]})

E.append({"tipo": "pasos", "titulo": "IMPORTANTE: CD40L, BAFF y APRIL en la vida del B",
          "pasos": [{"titulo": "Madurando", "texto": "**BAFF** por **BAFF-R**: le permite sobrevivir."},
                    {"titulo": "Con el Tfh", "texto": "**CD40L** sobre **CD40**: proliferación, centro germinal, **cambio de isotipo** y maduración de la afinidad."},
                    {"titulo": "Activado", "texto": "**BAFF y APRIL** por **TACI**."},
                    {"titulo": "Célula plasmática", "texto": "En la médula, **APRIL** por **BCMA** la mantiene viva."}],
          "pie": "No todos los miembros de la familia TNF inflaman o matan.",
          "beats": [B("Pero no todos los miembros de la familia inflaman o matan: algunos acompañan al linfocito B durante su vida. Mientras termina de madurar, el B recibe BAFF a través de BAFF-R, que le permite sobrevivir.", muestra=0),
                    B("Cuando reconoce su antígeno y se lo presenta a un T colaborador folicular, este le da la señal de CD40 ligando sobre CD40. Esa señal provoca la proliferación, la formación del centro germinal, el cambio de isotipo, de IgM a IgG, IgA o IgE, y la maduración de la afinidad. Esto ha caído en examen.", muestra=1),
                    B("Después, ya activado, recibe BAFF y APRIL por TACI.", muestra=2),
                    B("Y cuando se convierte en célula plasmática en la médula ósea, es APRIL, por BCMA, lo que la mantiene viva.", muestra=3),
                    B("Así que la familia TNF tiene también un lado cooperativo y trófico.", muestra="pie")]})

# ---- IL-17 ----
E.append({"tipo": "mecanismo", "titulo": "La IL-17: el tejido organiza la defensa", "membrana": None, "camara": {"x": 600, "y": 300, "z": 1},
          "actores": [
              {"id": "th17", "tipo": "celula", "forma": "linfocito", "x": 160, "y": 200, "r": 55, "color": "naranja", "texto": "Th17"},
              {"id": "ep1", "tipo": "celula", "forma": "epitelial", "x": 560, "y": 380, "r": 70, "color": "rosa", "texto": "Epitelio"},
              {"id": "ep2", "tipo": "celula", "forma": "epitelial", "x": 710, "y": 380, "r": 70, "color": "rosa", "texto": "Queratinocito"},
              {"id": "ep3", "tipo": "celula", "forma": "epitelial", "x": 860, "y": 380, "r": 70, "color": "rosa", "texto": "Fibroblasto"},
              {"id": "a1", "tipo": "citocina", "x": 200, "y": 200, "s": .5, "o": 0, "texto": "IL-17"},
              {"id": "a2", "tipo": "citocina", "x": 200, "y": 230, "s": .5, "o": 0, "texto": "IL-17"},
              {"id": "sefir", "tipo": "nota", "x": 710, "y": 230, "texto": "IL-17RA/RC → ACT1 → TRAF6 → NF-κB", "color": "naranja", "o": 0},
              {"id": "q1", "tipo": "ovalo", "x": 700, "y": 330, "w": 40, "h": 24, "color": "azul", "o": 0},
              {"id": "q2", "tipo": "ovalo", "x": 720, "y": 330, "w": 40, "h": 24, "color": "azul", "o": 0},
              {"id": "gcsf", "tipo": "nota", "x": 1060, "y": 270, "texto": "G-CSF → más neutrófilos", "color": "azul", "o": 0, "tam": 17},
              {"id": "pep", "tipo": "nota", "x": 710, "y": 500, "texto": "Péptidos antimicrobianos", "color": "verde", "o": 0},
              {"id": "n1", "tipo": "celula", "forma": "neutrofilo", "x": 1300, "y": 120, "r": 38, "color": "azul", "texto": "Neutrófilo"},
              {"id": "cand", "tipo": "ovalo", "x": 420, "y": 520, "w": 70, "h": 40, "color": "verde", "texto": "Candida", "tam": 12},
          ],
          "beats": [
              B("La familia de la IL-17, de la A a la F, son dímeros inflamatorios que hacen que el propio tejido organice la defensa de barrera. Las principales, IL-17A e IL-17F, las fabrican los Th17, y también T gamma-delta e ILC3, frente a bacterias y hongos."),
              B("Los Th17 viajan al tejido, donde fibroblastos, queratinocitos y células epiteliales tienen el receptor.", mueve={"a1": {"o": 1, "x": 560, "y": 300, "dur": 2.4}, "a2": {"o": 1, "x": 710, "y": 300, "dur": 2.6, "retraso": .3}}),
              B("La IL-17A se une a su receptor, que tiene un dominio SEFIR. Ese dominio recluta a ACT1, y ACT1 a TRAF6, que activa NF-kappa-B y MAPK. Ojo: no va por JAK-STAT.", mueve={"sefir": {"o": 1}, "a1": {"o": 0, "retraso": 1}, "a2": {"o": 0, "retraso": 1}},
                efecto=[{"en": "ep1", "radio": 60}, {"en": "ep2", "radio": 60, "retraso": .3}, {"en": "ep3", "radio": 60, "retraso": .6}]),
              B("Como consecuencia, las células del tejido fabrican quimiocinas que atraen neutrófilos…", mueve={"q1": {"o": 1, "x": 950, "y": 160, "dur": 2.2}, "q2": {"o": 1, "x": 1050, "y": 130, "dur": 2.4, "retraso": .3}, "n1": {"x": 480, "y": 470, "dur": 3.5, "retraso": 1.2}}),
              B("…G-CSF, que hace que la médula produzca más neutrófilos, y péptidos antimicrobianos.", mueve={"gcsf": {"o": 1}, "pep": {"o": 1, "retraso": 1.5}}),
              B("De ahí su doble cara: es esencial frente a Candida o Staphylococcus aureus en las mucosas…", mueve={"cand": {"o": 0, "s": .3, "dur": 1.6, "retraso": .8}}, efecto=[{"en": "cand", "radio": 60, "retraso": .8}]),
              B("…pero si se mantiene activa produce psoriasis o artritis.", rotulo="Psoriasis, artritis")]})
E.append(lista("IL-17 en clínica, y la IL-25", [
    "El eje **Th17–IL-17** mantiene psoriasis, artritis psoriásica y espondiloartritis",
    "**Secukinumab** neutraliza la IL-17A · **brodalumab** bloquea IL-17RA",
    "El precio: más infecciones por **Candida** (ampliación)",
    "**IL-25 (IL-17E)**: del epitelio, por IL-17RA/RB → **ILC2** → IL-5 e IL-13: helmintos, moco, **alergia**"],
    [B("Como el eje Th17 e IL-17 mantiene enfermedades como la psoriasis, la artritis psoriásica y la espondiloartritis, se bloquea con anticuerpos.", muestra=0),
     B("El secukinumab neutraliza la IL-17A, y el brodalumab bloquea su receptor IL-17RA.", muestra=1),
     B("Funcionan, pero el precio es perder parte de la defensa de las mucosas, con más infecciones por Candida. Esto es una ampliación de los apuntes.", muestra=2),
     B("Y la excepción de la familia: la IL-25, o IL-17E. La fabrica el epitelio y, en vez de atraer neutrófilos, activa a las ILC2, que fabrican IL-5 e IL-13: defensa frente a helmintos y producción de moco, y si se descontrola, alergia.", muestra=3)]))

E.append(tabla("Familia IL-1: quién es quién", ["Miembro", "Cómo es", "Qué hace"], [
    ["**IL-1α**", "Ya fabricada y activa dentro de la célula", "Se libera al morir la célula: **alarmina de daño**"],
    ["**IL-1β**", "Solo al activarse; la corta la **caspasa-1**", "Responsable de la **fiebre**"],
    ["**IL-18**", "También la corta la **caspasa-1**", "Con la IL-12, induce **IFN-γ**"],
    ["**IL-33**", "Guardada en el **núcleo** del epitelio", "Se libera al morir: respuesta **tipo 2**"],
    ["**IL-1Ra**", "Antagonista", "Ocupa el receptor **sin activarlo**"]],
    [B("La familia de la IL-1 son las alarmas que avisan de daño o infección. Sus receptores tienen por dentro un dominio TIR, el mismo que los TLR, y señalizan por MyD88, IRAK y TRAF6."),
     B("La IL-1 alfa ya está fabricada y activa dentro de las células, así que se libera en cuanto una célula muere: es una alarmina de daño.", muestra=0),
     B("La IL-1 beta solo se fabrica cuando la célula se activa, y además necesita que la corte la caspasa-1. Es la responsable de la fiebre.", muestra=1),
     B("La IL-18 también necesita la caspasa-1, y colabora con la IL-12 para que se fabrique interferón gamma.", muestra=2),
     B("La IL-33 está guardada en el núcleo de las células epiteliales, se libera cuando mueren y favorece la respuesta tipo dos.", muestra=3),
     B("Y la IL-1Ra ocupa el receptor de la IL-1 sin activarlo: es el freno.", muestra=4)]))

# ---- inflamasoma NLRP3 ----
E.append({"tipo": "mecanismo", "titulo": "El inflamasoma NLRP3: dos llaves", "membrana": 170, "dentro": "Macrófago", "nucleo": {"x": 1030, "y": 600, "w": 380, "h": 240},
          "camara": {"x": 600, "y": 300, "z": 1.1},
          "actores": [
              {"id": "tlr", "tipo": "cadena", "x": 220, "y": 170, "color": "verde", "dominios": 2, "tirosinas": False, "caja": {"texto": "TIR", "color": "verde"}, "etiqueta": "TLR", "ey": -150},
              {"id": "lps", "tipo": "ovalo", "x": 120, "y": -40, "w": 50, "h": 26, "color": "gris", "texto": "LPS", "tam": 12},
              {"id": "nfkb", "tipo": "ovalo", "x": 260, "y": 380, "w": 100, "h": 36, "color": "naranja", "texto": "NF-κB", "o": 0},
              {"id": "pro", "tipo": "ovalo", "x": 900, "y": 480, "w": 110, "h": 34, "color": "rojo", "texto": "pro-IL-1β", "o": 0, "tam": 14},
              {"id": "nlrp", "tipo": "ovalo", "x": 900, "y": 430, "w": 90, "h": 34, "color": "morado", "texto": "NLRP3", "o": 0},
              {"id": "k", "tipo": "nota", "x": 560, "y": 240, "texto": "K⁺", "color": "azul", "o": 0, "tam": 26},
              {"id": "asc", "tipo": "ovalo", "x": 660, "y": 470, "w": 70, "h": 30, "color": "azul", "texto": "ASC", "o": 0},
              {"id": "cas", "tipo": "ovalo", "x": 760, "y": 470, "w": 110, "h": 32, "color": "turquesa", "texto": "procaspasa-1", "o": 0, "tam": 13},
              {"id": "gd", "tipo": "ovalo", "x": 520, "y": 470, "w": 110, "h": 32, "color": "rojo", "texto": "gasdermina D", "o": 0, "tam": 13},
              {"id": "poro", "tipo": "poro", "x": 860, "y": 170, "o": 0, "texto": "poro"},
              {"id": "il1", "tipo": "citocina", "x": 800, "y": 380, "s": .5, "o": 0, "texto": "IL-1β", "color": "rojo"},
              {"id": "il1b", "tipo": "citocina", "x": 820, "y": 400, "s": .5, "o": 0, "texto": "", "color": "rojo"},
              {"id": "pir", "tipo": "nota", "x": 600, "y": 40, "texto": "Entra agua, la célula se hincha y revienta: piroptosis", "color": "rojo", "o": 0},
          ],
          "beats": [
              B("Como la IL-1 beta y la IL-18 se fabrican inactivas, hace falta algo que las corte: el inflamasoma, un complejo que se monta en el citosol cuando la célula detecta peligro. Y el NLRP3 necesita dos señales antes de liberar IL-1 beta."),
              B("La primera, el primado, llega por receptores como los TLR o el de la IL-1. Aquí, el LPS bacteriano sobre un TLR.", rotulo="Señal 1: primado",
                camara={"x": 300, "y": 220, "z": 1.6}, mueve={"lps": {"x": 220, "y": 30, "dur": 1.8, "retraso": .8}}),
              B("Se activa NF-kappa-B, y NF-kappa-B hace que la célula fabrique pro-IL-1 beta y NLRP3. Queda preparada, pero sin liberar nada.", camara={"x": 600, "y": 380, "z": 1.1},
                mueve={"nfkb": {"o": 1, "x": 950, "y": 560, "dur": 2.2}, "pro": {"o": 1, "x": 760, "y": 420, "dur": 1.6, "retraso": 2.4}, "nlrp": {"o": 1, "x": 600, "y": 400, "dur": 1.6, "retraso": 2.6}}),
              B("La segunda llave es un daño real en la célula: la salida de potasio, por ATP extracelular o toxinas que hacen poros; la rotura de lisosomas por cristales de urato o colesterol; o las especies reactivas de oxígeno mitocondriales.", rotulo="Señal 2: daño",
                mueve={"k": {"o": 1, "y": 80, "dur": 2.4, "retraso": .8}}),
              B("Ese daño libera a NLRP3, que se agrupa con el adaptador ASC y con la procaspasa-1.", camara={"x": 640, "y": 400, "z": 1.6},
                mueve={"k": {"o": 0}, "asc": {"o": 1, "x": 650, "y": 410}, "cas": {"o": 1, "x": 740, "y": 410, "retraso": .5}, "nlrp": {"x": 575}}, efecto=[{"en": "asc", "radio": 70, "retraso": 1.4, "color": "#2f6fb0"}]),
              B("La caspasa-1 activa corta la pro-IL-1 beta y la pro-IL-18, que quedan maduras.", mueve={"cas": {"agita": 1}, "pro": {"o": 0, "dur": .8, "retraso": .8}, "il1": {"o": 1, "x": 790, "y": 370, "retraso": 1}, "il1b": {"o": 1, "x": 830, "y": 390, "retraso": 1.1}},
                efecto=[{"en": "pro", "retraso": .8, "color": "#c8443a"}]),
              B("Y corta también la gasdermina D, cuyo fragmento forma poros en la membrana.", mueve={"gd": {"o": 1, "x": 860, "y": 240, "dur": 1.8, "retraso": .6}, "poro": {"o": 1, "retraso": 2.2}},
                camara={"x": 820, "y": 260, "z": 1.5}),
              B("Por esos poros salen la IL-1 beta y la IL-18, y entra agua: la célula se hincha y revienta. Es la piroptosis.", mueve={"gd": {"o": 0}, "il1": {"x": 860, "y": 40, "dur": 1.6, "retraso": .3}, "il1b": {"x": 900, "y": -30, "dur": 1.8, "retraso": .6}, "pir": {"o": 1, "retraso": 2}},
                camara={"x": 600, "y": 300, "z": 1.0, "retraso": 1.5}, rotulo="Piroptosis"),
              B("Además existe una vía no canónica, sin sensor: el LPS que llega al citosol activa directamente las caspasas 4 y 5, que cortan la gasdermina D. Separar la fabricación de los precursores de su activación es una medida de seguridad: la célula no libera IL-1 beta ante una falsa alarma, pero puede responder muy rápido ante un daño real.")]})

# ---- receptor de IL-1 ----
E.append({"tipo": "mecanismo", "titulo": "Del receptor de la IL-1 al núcleo", "membrana": 170, "nucleo": {"x": 900, "y": 640, "w": 640, "h": 260},
          "camara": {"x": 600, "y": 300, "z": 1.1},
          "actores": [
              {"id": "il1", "tipo": "citocina", "x": 520, "y": -90, "texto": "IL-1", "color": "rojo"},
              {"id": "r1", "tipo": "cadena", "x": 470, "y": 170, "color": "rojo", "dominios": 3, "tirosinas": False, "caja": {"texto": "TIR", "color": "verde"}, "etiqueta": "IL-1R1", "ey": -190},
              {"id": "acp", "tipo": "cadena", "x": 640, "y": 170, "color": "naranja", "dominios": 3, "tirosinas": False, "caja": {"texto": "TIR", "color": "verde"}, "etiqueta": "IL-1RAcP", "ey": -190, "o": 0},
              {"id": "myd", "tipo": "ovalo", "x": 540, "y": 420, "w": 100, "h": 36, "color": "azul", "texto": "MyD88", "o": 0},
              {"id": "ir4", "tipo": "ovalo", "x": 440, "y": 470, "w": 90, "h": 34, "color": "morado", "texto": "IRAK4", "o": 0},
              {"id": "ir1", "tipo": "ovalo", "x": 640, "y": 470, "w": 100, "h": 34, "color": "morado", "texto": "IRAK1/2", "o": 0},
              {"id": "traf", "tipo": "ovalo", "x": 760, "y": 410, "w": 90, "h": 34, "color": "verde", "texto": "TRAF6", "o": 0},
              {"id": "ub", "tipo": "nota", "x": 860, "y": 380, "texto": "~Ub~Ub~", "color": "verde", "o": 0},
              {"id": "tak", "tipo": "ovalo", "x": 860, "y": 450, "w": 110, "h": 36, "color": "naranja", "texto": "TAK1–TAB", "o": 0, "tam": 14},
              {"id": "nf", "tipo": "ovalo", "x": 860, "y": 450, "w": 90, "h": 32, "color": "naranja", "texto": "NF-κB", "o": 0},
              {"id": "ap", "tipo": "ovalo", "x": 860, "y": 450, "w": 80, "h": 32, "color": "azul", "texto": "AP-1", "o": 0},
              {"id": "ra", "tipo": "citocina", "x": 200, "y": -90, "texto": "IL-1Ra", "color": "gris"},
              {"id": "r1b", "tipo": "cadena", "x": 200, "y": 170, "color": "rojo", "dominios": 3, "tirosinas": False, "caja": {"texto": "TIR", "color": "verde"}, "o": 0},
              {"id": "r2", "tipo": "cadena", "x": 1080, "y": 170, "color": "gris", "dominios": 3, "cola": False, "etiqueta": "IL-1RII señuelo", "ey": -190, "o": 0},
              {"id": "il1c", "tipo": "citocina", "x": 1180, "y": -90, "texto": "IL-1", "color": "rojo"},
          ],
          "beats": [
              B("Veamos cómo traduce el receptor de la IL-1 la señal hasta el núcleo. Cuando la IL-1 se une al IL-1R1, se incorpora la proteína accesoria, la IL-1RAcP.", mueve={"il1": {"x": 555, "y": 10, "dur": 1.8}, "acp": {"o": 1, "x": 600, "dur": 1.4, "retraso": 1.6}}),
              B("Quedan juntos sus dos dominios TIR, que atraen al adaptador MyD88.", camara={"x": 560, "y": 360, "z": 1.6}, mueve={"myd": {"o": 1, "y": 370}}),
              B("MyD88 recluta a IRAK4, que activa a IRAK1 y 2.", mueve={"ir4": {"o": 1, "x": 470, "y": 430}, "ir1": {"o": 1, "x": 640, "y": 430, "retraso": 1.2, "agita": .6}}, efecto=[{"en": "ir1", "retraso": 1.6}]),
              B("Estas pasan la señal a TRAF6, que se marca con ubiquitina y sirve de plataforma para el complejo TAK1-TAB.", camara={"x": 760, "y": 400, "z": 1.5},
                mueve={"traf": {"o": 1, "x": 740, "y": 400}, "ub": {"o": 1, "x": 760, "y": 365, "retraso": 1}, "tak": {"o": 1, "x": 860, "y": 440, "retraso": 2}}),
              B("TAK1 abre dos ramas: activa IKK, que libera a NF-kappa-B, y activa las MAPK, que activan AP-1. Ambos entran en el núcleo y encienden los genes inflamatorios.", camara={"x": 840, "y": 470, "z": 1.3},
                mueve={"nf": {"o": 1, "x": 790, "y": 560, "dur": 2, "retraso": .8}, "ap": {"o": 1, "x": 960, "y": 565, "dur": 2, "retraso": 1.2}}, rotulo="NF-κB y AP-1"),
              B("Por eso, como su receptor usa el mismo dominio TIR y MyD88 que los TLR, una citocina como la IL-1 y un componente bacteriano como el LPS acaban encendiendo programas inflamatorios muy parecidos.", camara={"x": 600, "y": 300, "z": 1.0}),
              B("Y los frenos. La IL-1Ra ocupa el receptor sin atraer la proteína accesoria, así que lo bloquea sin activarlo.", rotulo="Frenos", camara={"x": 300, "y": 220, "z": 1.5},
                mueve={"r1b": {"o": 1}, "ra": {"y": 10, "dur": 1.8, "retraso": .8}}, efecto=[{"en": "ra", "retraso": 2.6, "color": "#6b6f78"}]),
              B("El IL-1RII es un receptor señuelo: atrapa la IL-1 pero no tiene dominio TIR, así que no transmite nada. Y sus formas solubles la atrapan antes de que llegue a las células.", camara={"x": 1000, "y": 220, "z": 1.5},
                mueve={"r2": {"o": 1}, "il1c": {"x": 1090, "y": 10, "dur": 1.8, "retraso": .8}}),
              B("En clínica se aprovecha: en la artritis reumatoide se usa la anakinra, que es una IL-1Ra fabricada como fármaco, y el canakinumab, un anticuerpo que neutraliza la IL-1 beta.", camara={"x": 600, "y": 300, "z": 1.0})]})

# ============================ BLOQUE 4 ============================
E.append(seccion(4, "Quimiocinas y la red en acción", "El «olor» que siguen los leucocitos",
                 "Último bloque: las quimiocinas, y la red de citocinas funcionando en una infección."))
E.append(lista("Quimiocinas: posicionar células", [
    "Citocinas **quimioatrayentes** pequeñas (**8–12 kDa**, más de 50), ricas en cisteínas",
    "Convierten un **gradiente** en dirección: **quimiocinesis** y **quimiotaxis**",
    "**Inflamatorias**: se fabrican en la infección para traer leucocitos al foco",
    "**Homeostáticas**: siempre, para organizar ganglios, médula y tejidos"],
    [B("Las quimiocinas son el olor que siguen los leucocitos: cuanto más cerca del origen, más concentración, y el leucocito camina hacia allí. Son citocinas quimioatrayentes pequeñas, de 8 a 12 kilodalton, más de 50, y ricas en cisteínas.", muestra=0),
     B("Su función es posicionar células, y lo hacen convirtiendo un gradiente en dirección: aumentan la motilidad, la quimiocinesis, y la orientan hacia donde hay más concentración, la quimiotaxis.", muestra=1),
     B("Las inflamatorias se fabrican durante una infección para traer leucocitos al foco.", muestra=2),
     B("Y las homeostáticas se fabrican siempre, para organizar ganglios, médula y tejidos.", muestra=3)]))
E.append(tabla("Familias y parejas: una red, no parejas exclusivas", ["Quimiocina", "Receptor", "Atrae o coloca a…"], [
    ["Familias: **CC**, **CXC**, **CX3C** (fractalcina, de membrana) y **XC**", "L = ligando, R = receptor", "Según la posición de las 2 primeras cisteínas"],
    ["**CXCL8** (antigua IL-8)", "**CXCR1/2**", "**Neutrófilos**"],
    ["**CCL2**", "**CCR2**", "**Monocitos**"],
    ["**CCL19 / CCL21**", "**CCR7**", "T y DC a la **zona T del ganglio**"],
    ["**CXCL13**", "**CXCR5**", "B a los **folículos**"],
    ["**CXCL12**", "**CXCR4**", "Células en la **médula**"]],
    [B("Se clasifican por la posición de sus dos primeras cisteínas: juntas en las CC, separadas por un aminoácido en las CXC, por tres en la CX3C, que es la fractalcina, anclada a la membrana, y con una cisteína menos en las XC. Al nombre se le añade L para el ligando y R para el receptor.", muestra=0),
     B("Una quimiocina puede unirse a varios receptores, y un receptor a varias quimiocinas. Lo que decide a quién atrae cada una es qué receptores tiene cada leucocito. La CXCL8, la antigua IL-8, atrae neutrófilos por CXCR1 y 2.", muestra=1),
     B("La CCL2 atrae monocitos por CCR2.", muestra=2),
     B("En la homeostasis, la CCL19 y la CCL21 llevan a los T y a las células dendríticas a la zona T del ganglio, a través de CCR7.", muestra=3),
     B("La CXCL13 lleva a los B a los folículos, a través de CXCR5.", muestra=4),
     B("Y la CXCL12 coloca células en la médula, por CXCR4.", muestra=5)]))
E.append({"tipo": "mecanismo", "titulo": "El receptor de quimiocinas: siete hélices", "membrana": 220, "dentro": "Leucocito", "camara": {"x": 600, "y": 300, "z": 1.4},
          "actores": [
              {"id": "q", "tipo": "ovalo", "x": 600, "y": -60, "w": 60, "h": 34, "color": "azul", "texto": "CXCL8", "tam": 12},
              {"id": "g", "tipo": "gpcr", "x": 600, "y": 220, "color": "azul", "texto": ""},
              {"id": "gi", "tipo": "ovalo", "x": 600, "y": 330, "w": 80, "h": 36, "color": "morado", "texto": "Gi", "o": 0},
              {"id": "e1", "tipo": "ovalo", "x": 480, "y": 410, "w": 70, "h": 32, "color": "naranja", "texto": "PI3K", "o": 0, "tam": 13},
              {"id": "e2", "tipo": "ovalo", "x": 600, "y": 430, "w": 60, "h": 32, "color": "naranja", "texto": "PLC", "o": 0, "tam": 13},
              {"id": "e3", "tipo": "ovalo", "x": 730, "y": 410, "w": 100, "h": 32, "color": "naranja", "texto": "GTPasas", "o": 0, "tam": 13},
              {"id": "int", "tipo": "palo", "x": 860, "y": 205, "color": "verde", "texto": "integrina", "o": 0},
              {"id": "pol", "tipo": "nota", "x": 600, "y": 520, "texto": "La célula se polariza y activa sus integrinas", "color": "verde", "o": 0},
          ],
          "beats": [
              B("Los receptores de quimiocinas atraviesan la membrana siete veces: son receptores acoplados a proteína G."),
              B("Cuando la quimiocina se une, el receptor cambia de forma, con participación del motivo DRY…", mueve={"q": {"y": 150, "dur": 1.8}}, efecto=[{"en": "g", "radio": 70, "retraso": 1.8}]),
              B("…y deja que se una por dentro una proteína G de tipo Gi, que se activa.", mueve={"gi": {"o": 1, "y": 300}}, efecto=[{"en": "gi", "retraso": .8}]),
              B("Y activa a su vez enzimas como la PI3K, la PLC y pequeñas GTPasas.", mueve={"e1": {"o": 1}, "e2": {"o": 1, "retraso": .4}, "e3": {"o": 1, "retraso": .8}}),
              B("Estas enzimas hacen que la célula se polarice, que forme un frente y una cola, y que sus integrinas se activen para agarrarse. Así el leucocito migra hacia el origen de la quimiocina.", mueve={"int": {"o": 1, "agita": .5}, "pol": {"o": 1, "retraso": 1}}, camara={"x": 700, "y": 300, "z": 1.3}),
              B("Y un detalle: existen receptores atípicos, los ACKR, que unen quimiocinas sin activar la proteína G. Las retiran o las transportan, y así controlan el gradiente y limitan la inflamación.")]})

# ---- extravasación ----
E.append({"tipo": "mecanismo", "titulo": "La extravasación del neutrófilo", "fondo": "vaso", "membrana": 300, "fuera": "Sangre", "dentro": "Tejido", "camara": {"x": 600, "y": 300, "z": 1.05},
          "actores": [
              {"id": "s1", "tipo": "palo", "x": 360, "y": 280, "color": "rojo", "texto": "selectina", "largo": 30, "o": 0},
              {"id": "s2", "tipo": "palo", "x": 480, "y": 280, "color": "rojo", "largo": 30, "o": 0},
              {"id": "q1", "tipo": "ovalo", "x": 640, "y": 272, "w": 34, "h": 18, "color": "azul", "o": 0},
              {"id": "q2", "tipo": "ovalo", "x": 700, "y": 272, "w": 34, "h": 18, "color": "azul", "o": 0},
              {"id": "icam", "tipo": "palo", "x": 800, "y": 280, "color": "morado", "texto": "ICAM-1", "largo": 34, "o": 0},
              {"id": "neu", "tipo": "celula", "forma": "neutrofilo", "x": -100, "y": 150, "r": 52, "color": "azul", "texto": "Neutrófilo"},
              {"id": "lfa", "tipo": "palo", "en": "neu", "dx": 0, "dy": 50, "abajo": True, "largo": 18, "color": "verde", "texto": "LFA-1", "o": 0},
              {"id": "cd31", "tipo": "nota", "x": 900, "y": 360, "texto": "CD31", "color": "morado", "o": 0},
              {"id": "bac", "tipo": "ovalo", "x": 1050, "y": 540, "w": 60, "h": 28, "color": "verde", "texto": "bacterias", "tam": 12},
              {"id": "foco", "tipo": "nota", "x": 1050, "y": 490, "texto": "Foco", "color": "rojo"},
          ],
          "beats": [
              B("Y ahora, paso a paso, cómo sale el neutrófilo del vaso. Cada paso prepara el siguiente. El TNF y la IL-1 del foco han activado el endotelio cercano, que ahora expresa selectinas.", mueve={"s1": {"o": 1}, "s2": {"o": 1, "retraso": .3}}),
              B("Los neutrófilos que pasan rápido por la sangre se pegan débilmente a ellas, frenan y empiezan a rodar.", rotulo="1 · Rodar",
                mueve={"neu": {"x": 420, "y": 222, "rot": 300, "dur": 3.2}}, camara={"x": 450, "y": 260, "z": 1.5}),
              B("Mientras ruedan, se encuentran con la CXCL8 pegada a la superficie del endotelio, y la detectan con CXCR1 y 2.", rotulo="2 · Detectar",
                mueve={"q1": {"o": 1}, "q2": {"o": 1, "retraso": .3}, "neu": {"x": 650, "rot": 600, "dur": 2.8, "retraso": .6}}, efecto=[{"en": "q1", "retraso": 3, "color": "#2f6fb0"}], camara={"x": 650, "y": 260, "z": 1.5}),
              B("Esa señal, a través de la proteína G, activa sus integrinas, en especial LFA-1, que se agarra con fuerza a ICAM-1. El neutrófilo deja de rodar y queda firmemente adherido.", rotulo="3 · Adherirse",
                mueve={"icam": {"o": 1}, "lfa": {"o": 1, "retraso": .6}, "neu": {"x": 800, "rot": 700, "dur": 2, "retraso": 1}}, efecto=[{"en": "icam", "dy": -40, "radio": 60, "retraso": 3, "color": "#6a3fa0"}], camara={"x": 760, "y": 260, "z": 1.6}),
              B("Después se cuela entre dos células endoteliales, con ayuda de CD31. Es la diapédesis.", rotulo="4 · Diapédesis",
                mueve={"lfa": {"o": 0}, "neu": {"x": 840, "y": 300, "s": .8, "dur": 1.6, "retraso": .5}, "cd31": {"o": 1, "retraso": .5}}, camara={"x": 840, "y": 330, "z": 1.5}),
              B("Ya en el tejido, sigue el gradiente de CXCL8 hasta el foco.", mueve={"neu": {"x": 960, "y": 470, "s": 1, "dur": 2.6}}, camara={"x": 800, "y": 380, "z": 1.2}),
              B("Fijaos en las dos condiciones: solo acuden los leucocitos con el receptor adecuado, y solo donde el endotelio está activado. Y cuando se acumulan con bacterias y restos de tejido, forman el pus.", mueve={"bac": {"o": 0, "dur": 2, "retraso": 1.5}}, camara={"x": 600, "y": 300, "z": 1.0})]})

E.append(tabla("IMPORTANTE: la red en acción", ["Fase", "Citocinas", "Qué consiguen"], [
    ["Innata: **inflamar**", "TNF, IL-1, IL-6", "Endotelio activado, fiebre, fase aguda"],
    ["Innata: **bloquear virus**", "IFN tipo I", "Estado antiviral"],
    ["Innata: **activar efectores**", "IL-12, IL-18, IL-15", "NK fabrican IFN-γ → activa al macrófago"],
    ["Innata: **reclutar**", "CXCL8, CCL2", "Neutrófilos, monocitos"],
    ["Innata: **limitar**", "IL-10", "Evita que la inflamación se perpetúe"]],
    [B("Repasemos las principales citocinas de los macrófagos y las células dendríticas en las primeras horas, que es una pregunta que ha caído. Tienen cuatro salidas. Inflamar, con TNF, IL-1 e IL-6, que activan el endotelio y producen fiebre y fase aguda.", muestra=0),
     B("Bloquear virus, con el interferón tipo uno.", muestra=1),
     B("Activar a otras células efectoras con la IL-12, la IL-18 y la IL-15, que hacen que las NK fabriquen interferón gamma, que a su vez activa al macrófago.", muestra=2),
     B("Y reclutar con quimiocinas, como la CXCL8 para los neutrófilos o la CCL2 para los monocitos.", muestra=3),
     B("Mientras, la IL-10 limita la intensidad y evita que la inflamación se perpetúe.", muestra=4)]))
E.append(tabla("Adaptativa: expandir y asignar funciones", ["Citocinas presentes", "El T CD4 se hace…", "Y luego…"], [
    ["**IL-12**", "**Th1**", "IFN-γ activa macrófagos"],
    ["**IL-4**", "**Th2**", "IL-4, IL-5, IL-13: helmintos; ayuda al B"],
    ["**TGF-β + IL-6**", "**Th17**", "IL-17 atrae neutrófilos"],
    ["**TGF-β + IL-2**", "**Treg**", "Regulan la respuesta"]],
    [B("Cuando los linfocitos reconocen el antígeno, la IL-2 produce la expansión clonal: el linfocito hace muchas copias de sí mismo. Y las citocinas presentes polarizan al T CD4: es la tercera señal."),
     B("Con IL-12 se hace Th1, y su interferón gamma activa macrófagos.", muestra=0),
     B("Con IL-4, Th2: la IL-4, la IL-5 y la IL-13 dirigen la defensa frente a helmintos. Y los Th ayudan a los B con IL-4, IL-5, IL-13 y CD40 ligando.", muestra=1),
     B("Con TGF-beta e IL-6, Th17, cuya IL-17 atrae neutrófilos.", muestra=2),
     B("Y con TGF-beta e IL-2, Treg. Además, durante la infección la médula fabrica más células siguiendo a las citocinas: G-CSF para neutrófilos, IL-5 para eosinófilos, M-CSF para monocitos e IL-7 para los linfocitos.", muestra=3)]))
E.append({"tipo": "pasos", "titulo": "Caso: durante la gripe, las citocinas explican el malestar",
          "pasos": [{"titulo": "Foco", "texto": "Células innatas activadas por el virus fabrican **IL-1, TNF e IL-6**, que pasan a la sangre."},
                    {"titulo": "Hipotálamo", "texto": "Suben el «termostato» vía **prostaglandina E2**: **fiebre**."},
                    {"titulo": "Cerebro", "texto": "**Cansancio, sueño** y falta de apetito."},
                    {"titulo": "Hígado", "texto": "Sobre todo la IL-6: **proteína C reactiva**."}],
          "pie": "Útiles si son **moderados**, dañinos si se **exceden**.",
          "beats": [B("Un caso para pensar. En una gripe, las células innatas activadas por el virus fabrican IL-1, TNF e IL-6, que pasan a la sangre.", muestra=0),
                    B("En el hipotálamo suben el termostato, a través de la prostaglandina E2, y aparece la fiebre.", muestra=1),
                    B("En el resto del cerebro producen cansancio, sueño y falta de apetito.", muestra=2),
                    B("Y en el hígado, sobre todo la IL-6, hacen que se fabrique proteína C reactiva.", muestra=3),
                    B("Son citocinas del foco con efectos en todo el cuerpo: útiles si son moderados y dañinos si se exceden.", muestra="pie")]})
E.append({"tipo": "frase", "texto": "La célula **habla**, solo **escucha** quien tiene el receptor, la señal **viaja** y la conversación **se frena**.",
          "beats": [B("Y cerramos con la idea de todo el tema. Es una conversación: la célula activada habla fabricando citocinas; solo escucha la que tiene un receptor funcional, por el que la señal viaja por JAK-STAT, NF-kappa-B, ACT1 o proteína G; y la conversación se regula con IL-10, SOCS, antagonistas y señuelos."),
                    B("Cuánto dura depende de la concentración, del contexto y de los frenos. Mucho ánimo con el estudio.")]})

g = {"nombre": "inmuno_t13_citocinas", "marca": "Inmunología · Tema 13", "voz": prueba["voz"], "escenas": E}
json.dump(g, open(os.path.join(AQUI, "guion.json"), "w"), ensure_ascii=False, indent=1)
pal = sum(len(b["texto"].split()) for e in E for b in e["beats"])
print(f"{len(E)} escenas, {sum(len(e['beats']) for e in E)} frases, {pal} palabras ≈ {pal / 160:.0f} min")
