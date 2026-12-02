"""Genera videos/inmuno_t14_15/guion.json: Inmunología, Temas 14-15 (fuente: inmunologia/apuntes/INMUNO T14-15.pdf,
perfil de la Prof. Gema en inmunologia/conocimiento/INMUNO_TODO_en_uno.md y hoja de preguntas de examen)."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))

def B(texto, **k): d = {"texto": texto}; d.update(k); return d
def seccion(n, titulo, sub, texto): return {"tipo": "seccion", "numero": str(n), "titulo": titulo, "subtitulo": sub, "beats": [B(texto)]}
def lista(titulo, items, beats): return {"tipo": "lista", "titulo": titulo, "items": items, "beats": beats}
def tabla(titulo, cols, filas, beats): return {"tipo": "tabla", "titulo": titulo, "columnas": cols, "filas": filas, "beats": beats, "compacta": len(filas) > 4}
def comp(titulo, izq, der, beats): return {"tipo": "comparacion", "titulo": titulo, "izq": izq, "der": der, "beats": beats}
def cel(id, x, y, texto, color="azul", forma="linfocito", r=34, **k): d = {"id": id, "tipo": "celula", "forma": forma, "x": x, "y": y, "r": r, "color": color, "texto": texto}; d.update(k); return d
def ov(id, x, y, texto, color="gris", w=None, h=34, **k):
    d = {"id": id, "tipo": "ovalo", "x": x, "y": y, "w": w or max(60, 11 * len(texto) + 20), "h": h, "color": color, "texto": texto, "tam": 14}; d.update(k); return d
def nota(id, x, y, texto, color="gris", **k): d = {"id": id, "tipo": "nota", "x": x, "y": y, "texto": texto, "color": color}; d.update(k); return d
def palo(id, x, y, texto, color="verde", **k): d = {"id": id, "tipo": "palo", "x": x, "y": y, "texto": texto, "color": color}; d.update(k); return d
def cit(id, x, y, nombre, color="naranja", **k): d = {"id": id, "tipo": "citocina", "x": x, "y": y, "s": .5, "nombre": nombre, "color": color}; d.update(k); return d

E = []
E.append({"tipo": "portada", "etiqueta": "Inmunología · Temas 14 y 15",
          "titulo": "Adhesión, migración y linfocitos T efectores",
          "subtitulo": "Llegar al sitio, cruzar, contactar… y convertirse en efector",
          "beats": [B("Vamos con los temas 14 y 15 juntos, porque son un mismo viaje: cómo llega un linfocito al sitio adecuado, y cómo se convierte allí en un linfocito T efector."),
                    B("Os marco lo que la profesora Gema dijo en su correo que hay que saber, y lo que ha caído en examen.", muestra="sub")]})

# ============================ TEMA 14 ============================
E.append(seccion(14, "Moléculas de adhesión y sus ligandos", "Moverse es parte de la función inmunitaria",
                 "Tema 14. Idea de partida: un linfocito no sirve de nada si no está en el sitio adecuado."))
E.append({"tipo": "pasos", "titulo": "Tres fases encadenadas",
          "pasos": [{"titulo": "Vigilancia", "texto": "Los linfocitos **vírgenes** recirculan por los órganos linfoides secundarios buscando su antígeno."},
                    {"titulo": "Encuentro", "texto": "En el ganglio se juntan **antígeno, células dendríticas y linfocitos**."},
                    {"titulo": "Función efectora", "texto": "Al activarse **cambian su homing** y migran a los **tejidos** infectados."}],
          "pie": "Vigilancia → reconocimiento → activación → **cambio de homing** → migración al lugar efector.",
          "beats": [B("El tráfico de leucocitos tiene tres fases. Primero, la vigilancia: los linfocitos vírgenes, que todavía no han visto su antígeno, recirculan continuamente por los ganglios, el bazo y el tejido linfoide de las mucosas.", muestra=0),
                    B("Esto es imprescindible, porque los clones que reconocen un antígeno concreto son muy escasos. Segundo, el encuentro: en el ganglio se concentran el antígeno, las células dendríticas y los linfocitos.", muestra=1),
                    B("Y tercero, la función efectora: una vez activados, cambian su patrón de homing, es decir, las direcciones a las que saben ir, y migran a los tejidos donde está la infección.", muestra=2),
                    B("La secuencia completa: vigilancia, reconocimiento, activación, cambio de homing y migración al lugar efector.", muestra="pie")]})

# ---- el ganglio ----
E.append({"tipo": "mecanismo", "titulo": "El ganglio: entrar, colocarse y salir", "membrana": None, "camara": {"x": 600, "y": 300, "z": 1},
          "actores": [
              {"id": "g", "tipo": "anillo", "x": 600, "y": 310, "d": 540, "color": "gris", "grosor": 4, "texto": "Ganglio linfático", "fijo": True},
              {"id": "zt", "tipo": "anillo", "x": 500, "y": 360, "d": 230, "color": "azul", "relleno": True, "texto": "Zona T (paracorteza): CCL19 y CCL21", "fijo": True},
              {"id": "fb", "tipo": "anillo", "x": 760, "y": 200, "d": 150, "color": "verde", "relleno": True, "texto": "Folículo B: CXCL13", "fijo": True},
              ov("hev", 330, 520, "HEV (vénula de endotelio alto)", "rojo", h=36, fijo=True),
              nota("af", 120, 230, "Linfático aferente", "morado"), nota("ef", 1030, 530, "Linfático eferente (S1P alta)", "azul"),
              cel("t1", 250, 600, "T virgen (CCR7)", "azul", o=0),
              cel("b1", 400, 600, "B virgen (CXCR5)", "verde", o=0),
              cel("dc", 60, 240, "Dendrítica (CCR7)", "morado", forma="dendritica", r=24),
              cel("t2", 560, 330, "T que no encuentra su antígeno", "azul", r=28, o=0),
              ov("cd69", 470, 300, "CD69: sin S1PR1, se queda", "rojo", o=0),
          ],
          "beats": [
              B("Veamos el ganglio. Los linfocitos vírgenes entran desde la sangre por unos vasos especiales, las vénulas de endotelio alto, o HEV, cuyas células tienen las moléculas necesarias para dejarlos pasar.",
                mueve={"t1": {"o": 1, "y": 520, "dur": 1.6}, "b1": {"o": 1, "y": 520, "dur": 1.6, "retraso": .4}}, camara={"x": 400, "y": 420, "z": 1.4}),
              B("Esto es importante de examen. Dentro, cada uno sigue su olor. El T virgen expresa el receptor CCR7, que responde a CCL19 y CCL21, y se coloca en la zona T, la paracorteza.", rotulo="CCR7 → zona T",
                mueve={"t1": {"x": 470, "y": 380, "dur": 2.4, "retraso": .6}}, camara={"x": 520, "y": 360, "z": 1.3}),
              B("La célula dendrítica madura, que llega desde los tejidos por el linfático aferente con el antígeno, también expresa CCR7. Así que va a la misma zona, y ahí se encuentran.", mueve={"dc": {"x": 540, "y": 380, "dur": 3}},
                efecto=[{"en": "dc", "radio": 70, "retraso": 3, "color": "#6a3fa0"}], camara={"x": 450, "y": 330, "z": 1.2}),
              B("El linfocito B, en cambio, expresa CXCR5, que responde a CXCL13, y se coloca en los folículos.", rotulo="CXCR5 → folículo", mueve={"b1": {"x": 760, "y": 210, "dur": 2.6}}, camara={"x": 650, "y": 300, "z": 1.1}),
              B("¿Y cómo salen? Siguiendo la S1P, que es baja dentro del ganglio y alta en la linfa, con su receptor S1PR1. Si no encuentra su antígeno, vuelve a expresar S1PR1 y sale por el linfático eferente.", rotulo="S1P / S1PR1",
                mueve={"t2": {"o": 1, "dur": .5}, "t2@": {}}, camara={"x": 760, "y": 420, "z": 1.2}),
              B("Fijaos, se va.", mueve={"t2": {"x": 960, "y": 500, "dur": 2.2}}),
              B("Pero si reconoce su antígeno, aumenta CD69, que hace desaparecer el S1PR1 de su membrana. Como ya no ve la S1P, se queda retenido en el ganglio mientras se activa. Al terminar recupera el S1PR1 y sale como célula efectora.",
                mueve={"cd69": {"o": 1}}, efecto=[{"en": "t1", "radio": 60, "color": "#c8443a"}], camara={"x": 600, "y": 310, "z": 1.0})]})
del E[-1]["beats"][4]["mueve"]["t2@"]

# ---- extravasación del virgen en la HEV ----
E.append({"tipo": "mecanismo", "titulo": "IMPORTANTE: cómo entra un linfocito virgen en el ganglio", "fondo": "vaso", "membrana": 330, "fuera": "Sangre (HEV)", "dentro": "Ganglio", "camara": {"x": 600, "y": 300, "z": 1.05},
          "actores": [
              palo("pnad1", 300, 310, "PNAd", "rojo", largo=26), palo("pnad2", 420, 310, "PNAd", "rojo", largo=26),
              ov("ccl", 600, 300, "CCL21", "azul", w=64, h=24, o=0),
              palo("icam", 790, 310, "ICAM-1", "morado", largo=30),
              cel("t", -120, 170, "T virgen", "azul", r=48),
              palo("cd62", 0, 0, "CD62L", "verde", en="t", dx=0, dy=48, abajo=True, largo=16),
              palo("lfa", 0, 0, "LFA-1", "naranja", en="t", dx=30, dy=40, abajo=True, largo=16, o=0),
              nota("ccr7", 0, 0, "CCR7", "azul", en="t", dx=-60, dy=-40, o=0),
              cel("lad", -120, 120, "Leucocito LAD I", "rojo", r=40, o=0),
              nota("ladn", 860, 70, "LAD I: falla la integrina → rueda y se suelta", "rojo", o=0),
          ],
          "beats": [
              B("Esto es justo un ejemplo de pregunta que puso la profesora: cómo llega un linfocito virgen a un ganglio, con las moléculas de cada etapa. Son cuatro pasos, y cada uno prepara el siguiente."),
              B("Uno, rodamiento. La L-selectina, CD62L, del linfocito virgen se une a las PNAd, las adresinas de las HEV. Son uniones débiles y rápidas, como un velcro: frenan al linfocito, pero no lo paran, y rueda.", rotulo="1 · Rodar: CD62L–PNAd",
                mueve={"t": {"x": 420, "y": 255, "rot": 330, "dur": 3.4}}, camara={"x": 380, "y": 270, "z": 1.5}),
              B("Dos, activación. Mientras rueda, su receptor CCR7 detecta las quimiocinas CCL19 y CCL21 pegadas al endotelio.", rotulo="2 · Activar: CCR7–CCL21",
                mueve={"ccl": {"o": 1}, "ccr7": {"o": 1}, "t": {"x": 600, "rot": 560, "dur": 2.4, "retraso": .5}}, efecto=[{"en": "ccl", "retraso": 2.9, "color": "#2f6fb0"}], camara={"x": 600, "y": 270, "z": 1.5}),
              B("Esa señal pone sus integrinas en alta afinidad. Tres, adhesión firme: LFA-1 se agarra con fuerza a ICAM-1, y el linfocito se detiene.", rotulo="3 · Adherirse: LFA-1–ICAM-1",
                mueve={"lfa": {"o": 1}, "t": {"x": 760, "rot": 650, "dur": 2, "retraso": .8}}, efecto=[{"en": "icam", "dy": -40, "radio": 60, "color": "#6a3fa0", "retraso": 2.8}], camara={"x": 760, "y": 270, "z": 1.6}),
              B("Y cuatro, diapédesis: atraviesa la pared entre dos células endoteliales y entra en el ganglio, guiado por las quimiocinas hasta la zona T.", rotulo="4 · Diapédesis",
                mueve={"t": {"x": 840, "y": 460, "s": .85, "dur": 2.4, "retraso": .3}, "cd62": {"o": 0}, "lfa": {"o": 0}, "ccr7": {"o": 0}}, camara={"x": 760, "y": 360, "z": 1.3}),
              B("Y la otra pregunta de la profesora: ¿qué falla si un leucocito rueda pero no se adhiere firmemente? Que falla la activación de las integrinas: o falta la señal de la quimiocina, o fallan las propias integrinas. Es lo que pasa en la deficiencia de adhesión leucocitaria tipo uno: rueda, se suelta y sigue por la sangre.", rotulo="Rueda pero no se adhiere",
                mueve={"lad": {"o": 1, "x": 1300, "y": 250, "rot": 900, "dur": 6, "retraso": 2}, "ladn": {"o": 1, "retraso": 5}}, camara={"x": 600, "y": 260, "z": 1.0})]})

# ---- de dentro afuera ----
E.append({"tipo": "mecanismo", "titulo": "IMPORTANTE: la quimiocina «abre» la integrina desde dentro", "membrana": 330, "fuera": "Endotelio", "dentro": "Leucocito", "camara": {"x": 600, "y": 290, "z": 1.35},
          "actores": [
              {"id": "ccr7", "tipo": "gpcr", "x": 380, "y": 330, "color": "azul", "nombre": "Receptor de quimiocina (CCR7)", "lado_etq": "izq"},
              ov("q", 380, 120, "Quimiocina", "azul", w=110),
              palo("i1", 720, 330, "LFA-1", "naranja", rot=70, largo=55),
              palo("i2", 860, 330, "LFA-1", "naranja", rot=-70, largo=55),
              palo("ic1", 720, 140, "ICAM-1", "morado", abajo=True, largo=40, fijo=True),
              palo("ic2", 790, 140, "ICAM-1", "morado", abajo=True, largo=40, fijo=True),
              ov("sen", 420, 410, "señal interna", "morado", w=120, o=0),
              nota("baja", 790, 470, "Integrina cerrada = baja afinidad", "gris"),
              nota("alta", 790, 470, "Abierta = ALTA afinidad · agrupadas = más avidez", "naranja", o=0),
          ],
          "beats": [
              B("Otra cosa que la profesora quiere que sepáis: cómo consiguen las quimiocinas aumentar la adhesión de las integrinas. Las integrinas son las manos del leucocito, y en reposo están cerradas: baja afinidad, casi no se unen a nada."),
              B("La quimiocina no toca la integrina. Se une a su receptor, que es un receptor acoplado a proteína G…", mueve={"q": {"y": 270, "dur": 1.8}}, efecto=[{"en": "ccr7", "radio": 70, "retraso": 1.8}]),
              B("…y este activa una señal dentro de la célula, que llega a las colas de las integrinas por dentro de la membrana.", mueve={"sen": {"o": 1, "x": 760, "y": 400, "dur": 2.4}}, camara={"x": 620, "y": 330, "z": 1.3}),
              B("Esa señal hace que la integrina cambie de forma, se abra y pase a alta afinidad. Y además las integrinas se agrupan, lo que aumenta todavía más la fuerza total de la unión: la avidez.", rotulo="Dentro → afuera",
                mueve={"i1": {"rot": 0, "x": 730, "dur": 1.4}, "i2": {"rot": 0, "x": 790, "dur": 1.4, "retraso": .3}, "sen": {"o": 0}, "baja": {"o": 0}, "alta": {"o": 1, "retraso": 1}}, efecto=[{"en": "ic1", "dy": 50, "radio": 50, "retraso": 1.4, "color": "#e0761a"}]),
              B("Como la señal empieza dentro de la célula y acaba cambiando una molécula de fuera, se llama señalización de dentro afuera. En resumen: la quimiocina activa, y la integrina ejecuta el anclaje. Y el mismo mecanismo funciona cuando el TCR reconoce su antígeno: activa LFA-1 desde dentro y estabiliza el contacto.", camara={"x": 600, "y": 300, "z": 1.0})]})

E.append(tabla("IMPORTANTE: las parejas que hay que saber", ["Pareja", "Dónde", "Para qué"], [
    ["**CD62L** (L-selectina) – **PNAd**", "Linfocito virgen – **HEV**", "**Rodamiento** para entrar al ganglio"],
    ["P- y **E-selectina**", "Endotelio activado (TNF, IL-1)", "Rodamiento en el **tejido inflamado**"],
    ["**LFA-1 – ICAM-1**", "Todos los leucocitos", "**Adhesión firme**; estabiliza T–APC"],
    ["**VLA-4 – VCAM-1**", "Linfocitos **activados y efectores**", "Entrar en tejidos **inflamados**"],
    ["**CCR7 – CCL19 / CCL21**", "T virgen y DC madura", "Entrar y colocarse en la **zona T**"],
    ["α4β7 – MAdCAM-1", "Endotelio de **mucosas**", "Entrar en el **intestino**"]],
    [B("Repasemos las parejas que la profesora pidió conocer, con dónde y para qué actúan. La L-selectina, CD62L, con PNAd de las HEV: el rodamiento del virgen para entrar en el ganglio.", muestra=0),
     B("La P y la E-selectina aparecen en el endotelio activado por TNF e IL-1: rodamiento en el tejido inflamado. Las selectinas reconocen azúcares, el sialil-Lewis X, y si falla su fabricación, en la LAD tipo dos, los leucocitos ni siquiera ruedan.", muestra=1),
     B("LFA-1 con ICAM-1: está en todos los leucocitos, da la adhesión firme, y además estabiliza el contacto entre el linfocito T y la célula presentadora.", muestra=2),
     B("VLA-4 con VCAM-1: la usan sobre todo los linfocitos activados y efectores para detenerse y entrar en los tejidos inflamados.", muestra=3),
     B("CCR7 con CCL19 y CCL21: entrar en el ganglio y colocarse en la zona T.", muestra=4),
     B("Y alfa cuatro beta siete con MAdCAM-1, del endotelio de las mucosas, para entrar en el intestino. Ojo: no hace falta saberse todas las integrinas ni sus subunidades.", muestra=5)]))

E.append(comp("IMPORTANTE: por qué el virgen y el efector migran distinto",
              {"titulo": "Linfocito T virgen", "items": ["**CD62L** → rueda sobre **PNAd** de las HEV", "**CCR7** → CCL19/CCL21", "**LFA-1 – ICAM-1** → entra", "Recircula por los **ganglios** buscando su antígeno"]},
              {"titulo": "Linfocito T efector", "items": ["**Pierde CD62L y CCR7**: ya no entra al ganglio", "Rueda sobre **E- y P-selectina**", "Quimiocinas inflamatorias (p. ej. **CXCR3**)", "**VLA-4 – VCAM-1** y LFA-1 – ICAM-1 → va al **tejido**"]},
              [B("Cada linfocito lleva una combinación de llaves: una selectina, un receptor de quimiocina y una integrina. Es su código de homing. El virgen lleva el código para entrar en el ganglio: CD62L, CCR7 y LFA-1.", muestra="izq"),
               B("Al activarse cambia de llaves: pierde la L-selectina y CCR7, así que ya no puede entrar en el ganglio, y gana moléculas para ir a los tejidos inflamados: rueda sobre la E y la P-selectina, sigue quimiocinas inflamatorias como las de CXCR3, y se adhiere con VLA-4 a VCAM-1. Por eso el virgen recircula buscando su antígeno, y el efector va a donde está la infección.", muestra="der")]))

E.append(lista("Homing por tejidos, neutrófilo y linfocito B", [
    "Activado en el **intestino**: **α4β7** (→ MAdCAM-1) y **CCR9** (→ CCL25), inducidos por el **ácido retinoico** de las DC",
    "Activado en la **piel**: **CLA**, que se une a la **E-selectina** cutánea",
    "**Neutrófilo**: P/E-selectina → **CXCL8** → LFA-1 y Mac-1 con ICAM-1 → foco",
    "**B virgen**: entra con CCR7 y va al **folículo** con CXCR5; plasmáticas IgA → mucosas (α4β7, CCR9)"],
    [B("Además, el código del efector depende de dónde se activó. Los activados en los ganglios del intestino adquieren alfa cuatro beta siete y CCR9, inducidos por el ácido retinoico que fabrican las dendríticas intestinales.", muestra=0),
     B("Los activados en los ganglios de la piel adquieren CLA, que se une a la E-selectina de la piel. Tejido diferente, código diferente.", muestra=1),
     B("El neutrófilo usa un código inflamatorio: rueda con la P y la E-selectina, la CXCL8 activa sus integrinas, LFA-1 y Mac-1, que se unen a ICAM-1, y sigue la quimiocina hasta el foco.", muestra=2),
     B("Y el B virgen entra en el ganglio con CCR7 y se coloca en el folículo con CXCR5. Las células plasmáticas productoras de IgA van a las mucosas usando alfa cuatro beta siete y CCR9, como los T intestinales.", muestra=3)]))

# ---- sinapsis ----
def mol(id, x, y, txt, color): return ov(id, x, y, txt, color, w=max(56, 10 * len(txt) + 16), h=26)
E.append({"tipo": "mecanismo", "titulo": "La sinapsis inmunológica, vista desde arriba", "membrana": None, "camara": {"x": 600, "y": 310, "z": 1.1},
          "actores": [
              {"id": "d", "tipo": "anillo", "x": 600, "y": 320, "d": 500, "color": "gris", "texto": "dSMAC: esqueleto que explora", "o": 0},
              {"id": "p", "tipo": "anillo", "x": 600, "y": 320, "d": 340, "color": "azul", "grosor": 4, "texto": "pSMAC: LFA-1–ICAM-1 (adhesión)", "o": 0},
              {"id": "c", "tipo": "anillo", "x": 600, "y": 320, "d": 170, "color": "naranja", "grosor": 4, "relleno": True, "texto": "cSMAC: señales 1 y 2", "o": 0},
              mol("t1", 200, 120, "TCR–MHC", "naranja"), mol("t2", 1000, 520, "TCR–MHC", "naranja"), mol("c28", 980, 120, "CD28–B7", "morado"),
              mol("l1", 180, 520, "LFA-1–ICAM-1", "azul"), mol("l2", 1030, 300, "LFA-1–ICAM-1", "azul"), mol("l3", 600, 600, "LFA-1–ICAM-1", "azul"),
          ],
          "beats": [
              B("Cuando el linfocito T encuentra a la célula que le presenta el antígeno, no basta con tocarse: tienen que reconocerse, sujetarse y darse una segunda señal de permiso. Y las moléculas se reorganizan en anillos, como una diana."),
              B("En el centro, el cSMAC concentra el TCR con el péptido unido al MHC, y CD28 con B7: es decir, la señal uno y la señal dos.", rotulo="Centro: señal",
                mueve={"c": {"o": 1}, "t1": {"x": 580, "y": 300, "dur": 2.2}, "t2": {"x": 625, "y": 340, "dur": 2.4}, "c28": {"x": 600, "y": 325, "dur": 2.6, "retraso": .2}}),
              B("Alrededor, el pSMAC forma un anillo de LFA-1 con ICAM-1, que sujeta el contacto.", rotulo="Anillo: adhesión",
                mueve={"p": {"o": 1}, "l1": {"x": 470, "y": 400, "dur": 2.2}, "l2": {"x": 760, "y": 290, "dur": 2.2}, "l3": {"x": 600, "y": 480, "dur": 2.2}}),
              B("Y fuera, el dSMAC, una zona rica en esqueleto que se remodela para explorar y mantener el contacto.", mueve={"d": {"o": 1}}),
              B("La sinapsis sirve para tres cosas: activar, porque concentra la señal y basta con pocos complejos péptido-MHC; polarizar, porque la célula orienta sus orgánulos y suelta las citocinas, o los gránulos citotóxicos, justo hacia la diana; y regular y terminar, porque es dinámica y se deshace cuando ya no hace falta.")]})

# ============================ TEMA 15 ============================
E.append(seccion(15, "Generación de linfocitos T efectores", "Reconocer, expandirse y especializarse",
                 "Tema 15: cómo un linfocito T virgen se convierte en efector."))
E.append(lista("El linfocito T virgen: un vigilante dormido", [
    "Sale del timo con un **TCR funcional**, pero aún **no ha visto su antígeno**",
    "En **reposo**: cromatina condensada, poco citoplasma, casi no fabrica proteínas",
    "Para sobrevivir **años** depende de la **IL-7**",
    "Primero **tantea** con adhesión de baja afinidad (LFA-1–ICAM-1, CD2–CD58)"],
    [B("El linfocito T virgen sale del timo con un TCR funcional, pero todavía no ha encontrado su antígeno. Convertirse en Th1, Th2 o citotóxico es una decisión que se toma después, al reconocerlo.", muestra=0),
     B("Está diseñado para sobrevivir y buscar, no para actuar: en reposo, con la cromatina condensada y muy poca síntesis de proteínas. Por eso una de las primeras señales de activación es que crece.", muestra=1),
     B("Para sobrevivir durante años depende de la IL-7. Esto lo mencionó la profesora en su correo.", muestra=2),
     B("Y como tiene que tocar muchas células presentadoras antes de encontrar la correcta, primero tantea con moléculas de adhesión de baja afinidad. Si el TCR reconoce su péptido, activa LFA-1 desde dentro y alarga el contacto.", muestra=3)]))

# ---- tres señales, anergia, IL-2 y CD25 ----
E.append({"tipo": "mecanismo", "titulo": "IMPORTANTE: señal 1, señal 2 y la IL-2", "membrana": 330, "fuera": "Célula dendrítica", "dentro": "Linfocito T virgen",
          "nucleo": {"x": 600, "y": 620, "w": 700, "h": 230}, "camara": {"x": 600, "y": 300, "z": 1.15},
          "actores": [
              palo("mhc", 470, 120, "MHC + péptido", "verde", abajo=True, largo=70),
              palo("b7", 700, 120, "B7 (CD80/CD86)", "naranja", abajo=True, largo=70, o=0),
              palo("tcr", 470, 330, "TCR", "azul", largo=50),
              palo("cd28", 700, 330, "CD28", "morado", largo=50),
              nota("aner", 600, 420, "Solo señal 1 → ANERGIA (tolerancia)", "rojo", o=0),
              ov("nfat", 430, 420, "NFAT", "azul", o=0), ov("ap1", 560, 420, "AP-1", "verde", o=0), ov("nfkb", 700, 420, "NF-κB", "naranja", o=0),
              {"id": "adn", "tipo": "adn", "x": 600, "y": 560, "w": 330, "fijo": True, "nombre": "Gen de la IL-2"},
              {"id": "arn", "tipo": "arn", "x": 780, "y": 520, "w": 120, "crece": 0, "texto": "ARNm de IL-2", "fijo": True},
              cit("il2", 840, 470, "IL-2", o=0),
              palo("cd25", 960, 330, "CD25 (cadena α)", "rosa", largo=40, o=0),
              nota("exp", 960, 470, "IL-2 + CD25 alto → STAT5 → expansión clonal", "verde", o=0),
          ],
          "beats": [
              B("Esto ha caído y la profesora lo pide explícitamente: qué pasa si un linfocito reconoce su antígeno sin coestimulación. Empecemos por la señal uno: el TCR reconoce el péptido unido al MHC. Define la especificidad.", rotulo="Señal 1",
                mueve={"mhc": {"y": 175, "dur": 1.8}}, efecto=[{"en": "tcr", "dy": -50, "radio": 50, "retraso": 1.8, "color": "#2f6fb0"}], camara={"x": 520, "y": 260, "z": 1.5}),
              B("Si llega solo esta señal, el linfocito reconoce un péptido sin autorización y puede entrar en anergia: sigue vivo, pero queda incapaz de responder a ese antígeno. Es un mecanismo de tolerancia periférica, porque lo propio se presenta normalmente sin B7.",
                mueve={"aner": {"o": 1, "retraso": 1.5}}, camara={"x": 600, "y": 300, "z": 1.2}),
              B("La coestimulación la da CD28 al unirse a B7, que las presentadoras solo expresan cuando han detectado microbios. Es el permiso: este antígeno es peligroso, adelante. Y ojo: la señal dos sola no hace nada, porque no hay nada reconocido.", rotulo="Señal 2",
                mueve={"aner": {"o": 0}, "b7": {"o": 1, "y": 175, "dur": 1.8, "retraso": .5}}, efecto=[{"en": "cd28", "dy": -50, "radio": 50, "retraso": 2.3, "color": "#6a3fa0"}], camara={"x": 620, "y": 260, "z": 1.5}),
              B("Con las señales uno y dos se activan tres factores de transcripción: NFAT, AP-1 y NF-kappa-B. Ninguno basta por sí solo: los tres tienen que unirse a la vez al promotor del gen de la IL-2.", camara={"x": 600, "y": 450, "z": 1.3},
                mueve={"nfat": {"o": 1, "x": 520, "y": 540, "dur": 2, "retraso": .6}, "ap1": {"o": 1, "x": 600, "y": 530, "dur": 2, "retraso": .9}, "nfkb": {"o": 1, "x": 680, "y": 540, "dur": 2, "retraso": 1.2}}),
              B("CD28 además hace que el ARN mensajero de la IL-2 dure más, así que se fabrica más IL-2 durante más tiempo: la señal dos amplifica la señal uno.", mueve={"arn": {"crece": 1, "dur": 2}}),
              B("Y a la vez el linfocito aumenta CD25, la cadena alfa del receptor de la IL-2, y completa su receptor de alta afinidad. Por eso responde a concentraciones muy bajas de IL-2, la suya propia y la de los vecinos.", rotulo="IL-2 y CD25",
                mueve={"il2": {"o": 1, "x": 930, "y": 240, "dur": 2.2, "retraso": .5}, "cd25": {"o": 1, "retraso": .3}}, camara={"x": 820, "y": 330, "z": 1.3}),
              B("La señal va por JAK-STAT, con STAT5: supervivencia y proliferación. Es la expansión clonal, y como solo ocurre en el linfocito que reconoció el antígeno, se amplifica justo ese clon.", mueve={"exp": {"o": 1}}, efecto=[{"en": "cd25", "dy": -40, "radio": 60, "color": "#b8407e"}],
                camara={"x": 600, "y": 300, "z": 1.0})]})

E.append(lista("Licencia y frenos", [
    "**CD40L – CD40**: el T activado «licencia» a la APC, que expresa **más B7** y citocinas",
    "**ICOS** favorece los **Tfh**; CD27 y 4-1BB, supervivencia y memoria",
    "**CTLA-4**: compite con CD28 por **B7** (más afín): frena **al principio**, en el ganglio",
    "**PD-1**: reduce la señal del TCR y CD28 en la **fase efectora** y en infecciones persistentes"],
    [B("Hay más parejas que refuerzan la respuesta. La más importante, CD40 ligando con CD40: el T activado licencia a la célula presentadora, que expresa todavía más B7 y fabrica citocinas, y así lo estimula aún mejor.", muestra=0),
     B("ICOS con su ligando favorece la diferenciación a Tfh, y otras como CD27 o 4-1BB, la supervivencia y la memoria.", muestra=1),
     B("Y el propio programa instala sus frenos. CTLA-4 aparece tras la activación, y los Treg lo tienen siempre. Compite con CD28 por B7, al que se une con mucha más fuerza, y quita la coestimulación, sobre todo al principio, en el ganglio.", muestra=2),
     B("PD-1 aparece en los linfocitos activados y, al unirse a sus ligandos en los tejidos, reduce las señales del TCR y de CD28: actúa sobre todo en la fase efectora y en las infecciones persistentes.", muestra=3)]))

E.append(tabla("IMPORTANTE: los CD4 efectores (precisión máxima)", ["Población", "La induce", "Factor de transcripción", "Fabrica", "Función"], [
    ["**Th1**", "**IL-12** (+ IFN-γ)", "**T-bet**", "**IFN-γ**", "Activa al **macrófago**: microbios intracelulares"],
    ["**Th2**", "**IL-4**", "**GATA-3**", "IL-4, IL-5, IL-13", "**Helmintos**, IgE, eosinófilos; alergia"],
    ["**Th17**", "**IL-6 + TGF-β** (IL-23 mantiene)", "**RORγt**", "IL-17, IL-22", "Bacterias y hongos **extracelulares**"],
    ["**Tfh**", "ICOS + **IL-6, IL-21**", "**Bcl-6**", "IL-21 + CD40L", "Ayuda al **B** en el centro germinal"],
    ["**Treg**", "**TGF-β + IL-2**", "**FoxP3**", "IL-10, TGF-β", "**Frenar** la respuesta"]],
    [B("Aquí la profesora pide precisión: para cada población, qué la induce, su factor de transcripción, qué citocinas fabrica y para qué sirve. Y ha caído como pregunta de emparejamiento. Las citocinas de la dendrítica, la señal tres, deciden el destino."),
     B("Th1: lo induce la IL-12, con ayuda del interferón gamma. Factor de transcripción, T-bet. Fabrica interferón gamma, que activa al macrófago frente a microbios intracelulares.", muestra=0),
     B("Th2: lo induce la IL-4. Factor, GATA-3. Fabrica IL-4, IL-5 e IL-13: defensa frente a helmintos con IgE, eosinófilos y moco. Y si se dirige contra algo inofensivo, alergia.", muestra=1),
     B("Th17: IL-6 junto con TGF-beta, y la IL-23 lo mantiene. Factor, RORgamma-t. Fabrica IL-17 e IL-22: bacterias y hongos extracelulares en los epitelios. Su exceso, psoriasis.", muestra=2),
     B("Tfh: ICOS, IL-6 e IL-21. Factor, Bcl-6, que le cambia el código: más CXCR5 y menos CCR7, para ir al folículo. Ahí ayuda al B con CD40 ligando e IL-21.", muestra=3),
     B("Y Treg: TGF-beta con IL-2. Factor, FoxP3. Frenan la respuesta. Fijaos en el TGF-beta: con IL-2 da Treg, pero con IL-6 da Th17. El contexto decide.", muestra=4)]))

# ---- Th1 y macrófago ----
E.append({"tipo": "mecanismo", "titulo": "IMPORTANTE: el Th1 despierta al macrófago", "membrana": None, "camara": {"x": 600, "y": 300, "z": 1},
          "actores": [
              cel("dc", 180, 170, "Célula dendrítica", "morado", forma="dendritica", r=40),
              cel("t", 560, 170, "T CD4", "azul", r=55),
              ov("tbet", 560, 170, "T-bet", "azul", w=80, o=0),
              cit("i12a", 230, 160, "IL-12", "naranja", o=0), cit("i12b", 230, 190, "IL-12", "naranja", o=0),
              cel("mac", 900, 420, "Macrófago", "naranja", forma="macrofago", r=95),
              ov("mic", 890, 420, "Micobacteria", "verde", w=110, h=30),
              cit("g1", 600, 200, "IFN-γ", "morado", o=0), cit("g2", 600, 160, "IFN-γ", "morado", o=0),
              ov("cd40", 760, 330, "CD40L–CD40", "rojo", o=0),
              nota("m1", 900, 570, "ROS + NO, fagolisosoma: mata al microbio", "rojo", o=0),
          ],
          "beats": [
              B("Veamos el Th1 en acción, que ha caído varias veces. Hay microbios capaces de sobrevivir dentro de los macrófagos, como algunas micobacterias, Listeria o Leishmania. El macrófago, solo, no puede con ellos.", efecto=[{"en": "mic", "radio": 50}]),
              B("La célula dendrítica que los detecta fabrica IL-12.", mueve={"i12a": {"o": 1, "x": 500, "y": 150, "dur": 2}, "i12b": {"o": 1, "x": 500, "y": 200, "dur": 2.2, "retraso": .2}}),
              B("En el linfocito T, la IL-12 activa STAT4, y el interferón gamma, STAT1. Los dos inducen T-bet, que establece el programa Th1.", rotulo="IL-12 → T-bet",
                mueve={"i12a": {"o": 0}, "i12b": {"o": 0}, "tbet": {"o": 1, "retraso": .8}}, efecto=[{"en": "t", "radio": 70, "retraso": 1, "color": "#2f6fb0"}], camara={"x": 450, "y": 200, "z": 1.5}),
              B("El Th1 fabrica interferón gamma, su principal citocina efectora, que va hacia el macrófago…", camara={"x": 700, "y": 300, "z": 1.1},
                mueve={"t": {"x": 680, "y": 260, "dur": 2}, "tbet": {"x": 680, "y": 260, "dur": 2}, "g1": {"o": 1, "x": 820, "y": 360, "dur": 2.4, "retraso": 1.4}, "g2": {"o": 1, "x": 860, "y": 340, "dur": 2.4, "retraso": 1.7}}),
              B("…y refuerza la activación por contacto, con CD40 ligando sobre el CD40 del macrófago, y con TNF.", mueve={"cd40": {"o": 1}}, efecto=[{"en": "cd40", "retraso": .3, "color": "#c8443a"}]),
              B("Resultado: la activación clásica del macrófago. Produce más especies reactivas de oxígeno y óxido nítrico, fusiona mejor sus fagosomas con los lisosomas y presenta mejor el antígeno. Por fin destruye el microbio.", rotulo="Activación clásica",
                mueve={"mac": {"agita": 1}, "mic": {"o": 0, "s": .3, "dur": 2, "retraso": 2}, "m1": {"o": 1, "retraso": 1}}, efecto=[{"en": "mic", "radio": 70, "retraso": 2, "color": "#c8443a"}]),
              B("La secuencia completa: patógeno intracelular, IL-12, STAT4 y STAT1, T-bet, interferón gamma y CD40 ligando, activación clásica del macrófago.", mueve={"mac": {"agita": 0}}, camara={"x": 600, "y": 300, "z": 1})]})

E.append(comp("Th2, Treg y cómo se estabiliza cada programa",
              {"titulo": "Th2 (ha caído)", "items": ["IL-4 → **STAT6** → **GATA-3**", "**IL-4**: el B fabrica **IgE**, que arma al mastocito", "**IL-5**: activa **eosinófilos**", "**IL-13**: moco, peristaltismo, macrófago alternativo (repara)"]},
              {"titulo": "Treg y autorrefuerzo", "items": ["**FoxP3**, CD25 alto; tímicos o periféricos", "Frenan con **CTLA-4**, **IL-10/TGF-β** y **consumiendo IL-2**", "Sin FoxP3: **IPEX** (autoinmunidad grave)", "Cada programa se **refuerza** e **inhibe** a los demás: IFN-γ/T-bet ⟂ Th2; IL-4/GATA-3 ⟂ Th1"]},
              [B("El Th2, que también ha caído. La IL-4 activa STAT6, que induce GATA-3. Fabrica IL-4, que hace que el B produzca IgE, que arma a los mastocitos; IL-5, que activa a los eosinófilos; e IL-13, que aumenta el moco y el peristaltismo y activa a los macrófagos por la vía alternativa, que reparan. Y como la IL-4 refuerza el programa, se mantiene a sí mismo.", muestra="izq"),
               B("Los Treg expresan mucho CD25 y FoxP3. Frenan de tres formas: con CTLA-4, que quita B7 a las presentadoras; con IL-10 y TGF-beta; y consumiendo IL-2. Su fallo por mutaciones de FoxP3 produce el síndrome IPEX. Y en general, cada programa se refuerza a sí mismo e inhibe a los demás: el interferón gamma y T-bet inhiben el Th2, y la IL-4 y GATA-3 inhiben el Th1.", muestra="der")]))

# ---- CTL ----
E.append({"tipo": "mecanismo", "titulo": "IMPORTANTE: cómo mata el CTL", "membrana": None, "camara": {"x": 600, "y": 310, "z": 1},
          "actores": [
              cel("ctl", 300, 320, "CTL (T CD8)", "azul", r=120),
              cel("d1", 880, 320, "Célula infectada", "rojo", forma="generica", r=110),
              ov("mhc", 0, 0, "TCR + CD8 – MHC-I", "verde", en="ctl", dx=0, dy=-150, o=0),
              nota("mtoc", 0, 0, "MTOC", "morado", en="ctl", dx=-50, dy=40, o=0),
              ov("gr1", 0, 0, "gránulo", "rojo", en="ctl", dx=-60, dy=-40, w=74, h=26), ov("gr2", 0, 0, "gránulo", "rojo", en="ctl", dx=-40, dy=70, w=74, h=26),
              ov("gr3", 0, 0, "gránulo", "rojo", en="ctl", dx=-75, dy=15, w=74, h=26),
              ov("perf", 700, 300, "perforina (poro)", "naranja", o=0, w=140),
              ov("grz", 700, 340, "granzima B", "rojo", o=0, w=110),
              ov("c3", 900, 300, "caspasa-3", "rojo", o=0, w=100),
              ov("mito", 900, 380, "mitocondria → citocromo c → caspasa-9", "morado", o=0, w=300, tam=12),
              nota("apo", 880, 160, "APOPTOSIS", "rojo", o=0),
              cel("d2", 1300, 320, "Otra célula infectada", "rojo", forma="generica", r=110),
              {"id": "fasl", "tipo": "trimero", "x": 0, "y": 0, "en": "ctl", "dx": 125, "dy": 0, "nombre": "FasL", "texto": "FasL", "color": "morado", "o": 0},
              ov("fas", 760, 320, "Fas", "azul", o=0, w=60),
              ov("fadd", 820, 360, "FADD → caspasa-8", "rojo", o=0, w=160),
          ],
          "beats": [
              B("Ahora el CTL, el linfocito T citotóxico, otra pregunta que ha caído y que la profesora pide: cómo funcionan la perforina y las granzimas, y en qué se diferencian de Fas y Fas ligando. Primero, el TCR, con el correceptor CD8, reconoce el péptido en el MHC de clase uno de la célula diana.",
                mueve={"ctl": {"x": 560, "dur": 2.4}, "mhc": {"o": 1, "retraso": 2}}, camara={"x": 700, "y": 310, "z": 1.2}),
              B("Se forma la sinapsis y el CTL se polariza: el centro organizador de los microtúbulos se desplaza hacia el contacto, y los gránulos viajan por los microtúbulos y se concentran allí.", rotulo="Polarización",
                mueve={"mtoc": {"o": 1, "dx": 70}, "gr1": {"dx": 90, "dy": -30, "dur": 2}, "gr2": {"dx": 95, "dy": 30, "dur": 2.2}, "gr3": {"dx": 85, "dy": 0, "dur": 2.4}}, camara={"x": 720, "y": 320, "z": 1.6}),
              B("Degranulación: los gránulos sueltan su contenido justo sobre la diana. La perforina forma poros en su membrana…", rotulo="Degranulación",
                mueve={"gr1": {"o": 0}, "gr2": {"o": 0}, "gr3": {"o": 0}, "perf": {"o": 1, "x": 760, "dur": 1.2}}, efecto=[{"en": "perf", "retraso": 1.2, "color": "#e0761a"}]),
              B("…y por ellos entran las granzimas al citoplasma, que activan la apoptosis por dos rutas. La directa: la granzima B activa la caspasa-3.", mueve={"grz": {"o": 1, "x": 830, "y": 340, "dur": 1.6}, "c3": {"o": 1, "agita": 1, "retraso": 1.6}}),
              B("Y la mitocondrial: la granzima B corta BID, la mitocondria libera citocromo c, se forma el apoptosoma y se activa la caspasa-9, que activa la caspasa-3. Las dos rutas convergen.", mueve={"mito": {"o": 1}}),
              B("La célula diana muere por apoptosis, y el CTL se separa: puede matar a varias dianas, una tras otra.", rotulo="Apoptosis",
                mueve={"apo": {"o": 1}, "d1": {"o": 0, "s": .6, "dur": 2.5, "retraso": 1}, "perf": {"o": 0, "retraso": 1}, "grz": {"o": 0, "retraso": 1}, "c3": {"o": 0, "retraso": 1}, "mito": {"o": 0, "retraso": 1}, "apo@": {}}, camara={"x": 700, "y": 310, "z": 1.1}),
              B("Y el segundo mecanismo, sin gránulos: el Fas ligando de su membrana se une a Fas de la diana. Fas recluta FADD, que atrae a la caspasa-8, y se activan las caspasas efectoras.", rotulo="Fas – FasL",
                mueve={"apo": {"o": 0}, "d2": {"x": 880, "dur": 2.4}, "mhc": {"o": 0}, "mtoc": {"o": 0}, "fasl": {"o": 1, "retraso": 2}, "fas": {"o": 1, "retraso": 2.4}, "fadd": {"o": 1, "retraso": 3}}, efecto=[{"en": "fas", "retraso": 2.6, "color": "#2f6fb0"}]),
              B("La diferencia, que es lo que os pueden preguntar: con perforina y granzimas, el CTL introduce enzimas que activan la apoptosis desde dentro. Con Fas y Fas ligando no se introduce nada: la señal de muerte empieza en un receptor de la superficie de la diana, por FADD y caspasa-8. Es la vía extrínseca.", camara={"x": 600, "y": 310, "z": 1})]})
del E[-1]["beats"][5]["mueve"]["apo@"]

E.append(comp("Perforina y granzimas frente a Fas–FasL",
              {"titulo": "Perforina + granzimas", "items": ["Necesita **gránulos** y sinapsis polarizada", "La **perforina** abre poros", "Las **granzimas** entran y activan la apoptosis **desde dentro**", "Ruta directa (**caspasa-3**) o mitocondrial (**caspasa-9**)"]},
              {"titulo": "Fas – FasL", "items": ["**Sin gránulos**: molécula de membrana", "**FasL** del CTL se une a **Fas** de la diana", "La señal empieza **fuera**: **FADD → caspasa-8**", "**Vía extrínseca**; también retira linfocitos sobrantes"]},
              [B("Quedaos con esta comparación tal cual.", muestra="izq"), B("Y además, los CTL fabrican citocinas: interferón gamma, que activa a los macrófagos, y TNF y linfotoxina.", muestra="der")]))

E.append(comp("IMPORTANTE: el agotamiento de los CD8",
              {"titulo": "Infección aguda", "items": ["El antígeno **desaparece**", "Los efectores se **contraen**", "Quedan células de **memoria**"]},
              {"titulo": "Infección crónica o tumor", "items": ["El antígeno **persiste**: estimulación repetida", "Receptores inhibidores: **PD-1**, TIM-3, LAG-3", "Pierde: **proliferar**, fabricar **IFN-γ** y **matar**", "No elimina la infección: se **cronifica**; quizá limita el daño"]},
              [B("Y el agotamiento, que está en los dos exámenes oficiales. Si la infección se resuelve, el antígeno desaparece, la población efectora se contrae y quedan células de memoria.", muestra="izq"),
               B("Pero si el antígeno persiste, como en algunas infecciones víricas crónicas o en los tumores, la estimulación repetida lleva al agotamiento: el linfocito expresa receptores inhibidores como PD-1, TIM-3 y LAG-3, y pierde progresivamente su capacidad de proliferar, de fabricar citocinas como el interferón gamma, y de matar. No pierde necesariamente toda su función, pero no consigue eliminar la infección. Y quizá sirva para limitar el daño a los tejidos.", muestra="der")]))

E.append(tabla("Memoria y otros linfocitos T", ["Tipo", "Moléculas", "Dónde y cómo"], [
    ["Memoria **central** (TCM)", "Conserva **CCR7 y CD62L**", "Recircula por **ganglios**; prolifera mucho"],
    ["Memoria **efectora** (TEM)", "**Sin** CCR7 ni CD62L", "Patrulla **tejidos**; respuesta rápida"],
    ["**Residente** (TRM)", "**CD69**", "Fija en un tejido; responde **ya**"],
    ["T **γδ**, **iNKT** (CD1d, lípidos), **MAIT** (MR1)", "TCR especiales", "Respuestas **rápidas**, entre innata y adaptativa"]],
    [B("Tras la contracción quedan los linfocitos de memoria. Sobreviven gracias a la IL-7, y la IL-15 sobre todo los CD8, y responden más rápido porque sus genes efectores están más accesibles y dependen menos de la coestimulación. Los de memoria central conservan CCR7 y CD62L y recirculan por los ganglios.", muestra=0),
     B("Los de memoria efectora los han perdido y patrullan los tejidos.", muestra=1),
     B("Y los residentes se quedan fijos en un tejido, expresan CD69 y responden de inmediato.", muestra=2),
     B("Además están los T gamma-delta, los iNKT, que reconocen lípidos presentados por CD1d, y los MAIT, que reconocen metabolitos microbianos en MR1. Responden muy rápido, a medio camino entre la inmunidad innata y la adaptativa.", muestra=3)]))

E.append({"tipo": "frase", "texto": "**Llegar** (homing), **cruzar** (selectina → quimiocina → integrina), **contactar** (sinapsis)… y **reconocer, expandirse y especializarse**.",
          "beats": [B("Y cerramos. El tema 14 es el viaje: llegar al sitio adecuado con el código de homing, cruzar la pared con selectinas, quimiocinas e integrinas, y contactar de forma estable en la sinapsis."),
                    B("Y el 15 es lo que pasa después: el linfocito reconoce con TCR y CD28, se expande con la IL-2 y CD25, y se especializa con la señal tres en Th1, Th2, Th17, Tfh o Treg, o en CTL que mata por perforina y granzimas o por Fas. Los frenos regulan, y queda memoria. Mucho ánimo.")]})

g = {"nombre": "inmuno_t14_15", "marca": "Inmunología · Temas 14-15",
     "voz": {"motor": "edge", "voz": "es-ES-AlvaroNeural", "velocidad": "+5%"}, "escenas": E}
json.dump(g, open(os.path.join(AQUI, "guion.json"), "w"), ensure_ascii=False, indent=1)
pal = sum(len(b["texto"].split()) for e in E for b in e["beats"])
print(f"{len(E)} escenas, {sum(len(e['beats']) for e in E)} frases, {pal} palabras ≈ {pal / 170:.0f} min")
