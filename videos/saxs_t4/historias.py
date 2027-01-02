"""Serie «historia» del Tema 4 (SAXS): genera historia_NN_*.json. Vídeos 1 y 2 tienen escena propia (historia_foton.json, historia_02_radio_giro.json)."""
import json, os
AQ = os.path.dirname(os.path.abspath(__file__))
VOZ = {"motor": "clon", "muestra": "audio/voz_muestra.wav", "velocidad_clon": 1.0}
MUS = {"archivo": "audio/musica_referencia.wav", "corte": [80.6, 82.2], "fin": 104.6, "bucle": 40, "pulso": 0.4185, "silencio": 1.8, "volumen": 1.7}

def F(t, **k): d = {"t": t}; d.update(k); return d
def tres(cfg, frases): frases[0]["tres"] = cfg; return frases
def piz(titulo, lineas, frases): frases[0]["pizarra"] = {"titulo": titulo, "lineas": [dict(t=l[0], en=l[1], c=(l[2] if len(l) > 2 else "")) for l in lineas]}; return frases
def video(n, nombre, titulo, sub, bloques, final):
    fr = [x for b in bloques for x in b] + [F(final, plano="final")]
    g = {"nombre": f"saxs_historia_{n:02d}", "marca": f"SAXS · Tema 4 · {n}", "voz": VOZ, "escena": "vacia",
         "titulo": {"g": titulo, "s": sub, "tam": 150 if len(titulo) < 10 else 120}, "frases": fr, "musica": MUS}
    json.dump(g, open(os.path.join(AQ, f"historia_{n:02d}_{nombre}.json"), "w"), ensure_ascii=False, indent=1)
CLIMA = dict(clima=True, pausa=.7)

# ---------------- 3 · EL EXPERIMENTO ----------------
video(3, "experimento", "EL EXPERIMENTO", "Sincrotrón, q, contraste y restar el tampón", [
  tres({"escenario": "saxs_montaje"}, [
    F("Tienes una proteína pura, en un tubito. Y la llevas a un *sincrotrón*."),
    F("Un haz de rayos X de un ångström atraviesa el *capilar*."),
    F("Casi todo pasa recto y choca con el *beam stop*. Si no, quemaría el detector."),
    F("Una pequeña parte se desvía a ángulos pequeños. Y forma *anillos* en el detector."),
    F("¿Por qué anillos? Porque las moléculas giran al *azar*. Cada anillo es un valor de *q*."),
    F("Se promedia cada anillo. Y sale el perfil: *I de q*. En logaritmo, porque cae miles de veces."),
    F("Esto cayó en enero de dos mil veinticinco. Eje x: *q*. Eje y: la *intensidad*, en logaritmo.")]),
  piz("EL EJE X: q", [("q = 4π · sen θ / λ", 0), ("También se llama S o s · mira las unidades: Å⁻¹ o nm⁻¹", 1, "peq"),
      ("d ≈ 2π / q  →  q pequeño = distancias GRANDES", 2, "res"), ("q = 0,05 Å⁻¹  →  d ≈ 125 Å: la proteína entera", 3), ("q = 0,5 Å⁻¹  →  d ≈ 12 Å: detalles internos", 4)], [
    F("El eje x no es el ángulo. Es *q*. Cuatro pi por el seno de theta, entre lambda."),
    F("En algunos papers lo llaman *S*. Es lo mismo. Pero mira siempre las *unidades*."),
    F("Y lo más importante: q funciona *al revés* que las distancias."),
    F("q igual a cero coma cero cinco: unos ciento veinticinco ångströms. La proteína *entera*."),
    F("q igual a cero coma cinco: doce ångströms. Ya son *detalles*."),
    F("Por eso, para ver proteínas, hacen falta ángulos muy pequeños. *Bajo ángulo*.")]),
  piz("QUIÉN DISPERSA: LOS ELECTRONES", [("Más electrones (mayor Z)  →  más dispersión", 0), ("El agua también tiene electrones", 1),
      ("Se ve la DIFERENCIA proteína − agua: el contraste", 2, "res"), ("ADN y ARN: fosfatos (P, Z = 15)  →  se ven muy bien", 3)], [
    F("¿Quién desvía los rayos X? Los *electrones*. Cuantos más, más dispersión."),
    F("Pero el agua también tiene electrones."),
    F("Así que solo ves la *diferencia* entre la proteína y el agua. Eso es el *contraste*."),
    F("El ADN y el ARN, con sus fosfatos, tienen muchos más. Por eso se ven *muy bien*.")]),
  tres({"escenario": "galeria", "mols": [{"mol": "1LYZ", "nombre": "Proteína (en su tampón)", "curvas": [1, 2, 3]}], "grafica": {"modo": "resta", "titulo": "Muestra − tampón = proteína", "aparece": 1}}, [
    F("Pero fíjate en una cosa. El tampón también *dispersa*.", **CLIMA),
    F("Primero mides la muestra. Proteína más tampón. La curva *negra*."),
    F("Luego, el tampón solo. La *roja*. Casi iguales."),
    F("Y restas. Lo que queda, la *azul*, es tu proteína."),
    F("Pero a q alto restas dos curvas casi iguales. Queda casi todo *ruido*."),
    F("Por eso el tampón tiene que ser *idéntico*. El de la última diálisis.")]),
], "Eso es un experimento de *SAXS*.")

# ---------------- 4 · AGREGADOS ----------------
video(4, "agregados", "AGREGADOS", "La curva lleva dentro todas las distancias", [
  piz("LA CURVA LLEVA DENTRO TODAS LAS DISTANCIAS", [("I(q) = 4π ∫ P(r) · sen(q·r) / (q·r) dr", 0), ("P(r): cuántas parejas de átomos hay a cada distancia r", 1),
      ("I(q) = la suma de TODAS las distancias de la molécula", 2, "res")], [
    F("Esta ecuación sale en tus apuntes. No hay que usarla. Solo *entenderla*."),
    F("P de r es cuántas parejas de átomos hay a cada *distancia*."),
    F("Así que la curva es la suma de *todas las distancias* de dentro de la molécula."),
    F("Por eso lleva dentro el tamaño. Y la *forma*.")]),
  tres({"escenario": "galeria", "mols": [{"mol": "1LYZ", "nombre": "Lisozima suelta", "curva": 2, "etqCurva": "solo lisozima", "posEt": .7},
        {"mol": "1LYZ", "nombre": "Agregado (40 lisozimas)", "tipo": "agregado", "n": 40, "aparece": 1, "color": "#ff7a6b", "curva": 2, "etqCurva": "con 1 % de agregados", "colorCurva": "#c8453a", "posEt": .08, "mezcla_de": True}],
        "grafica": {"modo": "iqabs", "titulo": "I(q)/c: lisozima con y sin agregados", "aparece": 2, "qmax": .2}}, [
    F("Ahora, el peor enemigo del SAXS. Los *agregados*."),
    F("A la izquierda, lisozima suelta. A la derecha, cuarenta lisozimas *pegadas*."),
    F("La intensidad crece con el cuadrado de la masa. Con un *uno por ciento* de agregados… la curva se dispara a q bajo."),
    F("Y el radio de giro y la masa que saques serán *falsos*.")]),
  piz("CÓMO EVITARLO", [("Muestra monodispersa: UNA sola especie", 0), ("Se comprueba antes con SEC y DLS (tema 2)", 1),
      ("SEC-SAXS: columna justo antes del haz, una curva cada pocos segundos", 2), ("Solo se usan las del CENTRO del pico, donde RG es constante", 3, "res")], [
    F("Pero fíjate en una cosa. La muestra tiene que ser *monodispersa*. Una sola especie.", **CLIMA),
    F("Se comprueba antes. Con exclusión molecular y *DLS*."),
    F("Y muchos sincrotrones hacen *SEC-SAXS*. La muestra pasa por una columna justo antes del haz."),
    F("Y solo te quedas con el centro del pico. Donde el radio de giro es *constante*."),
    F("Lo verás en los ejercicios *cuatro y siete*.")]),
], "Un agregado se come la *señal*.")

# ---------------- 5 · LA CURVA I(q) ----------------
video(5, "curva", "LA CURVA I(q)", "Tamaño, masa y forma en una sola curva", [
  tres({"escenario": "galeria", "mols": [{"mol": "1LYZ", "nombre": "Lisozima", "curva": 1, "etqCurva": "lisozima"}, {"mol": "2BT9", "nombre": "Trímero RSL", "curva": 2, "aparece": 2, "etqCurva": "trímero"},
        {"mol": "1CLL", "nombre": "Calmodulina", "curva": 3, "aparece": 3, "etqCurva": "calmodulina"}, {"mol": "1LYZ", "tipo": "desplegada", "nombre": "Desplegada", "curva": 4, "aparece": 4, "etqCurva": "desplegada", "color": "#b9b6c8", "colorCurva": "#6b4fbb"}],
        "grafica": {"modo": "iq", "titulo": "I(q) normalizada (log)", "aparece": 0, "qmax": .4}}, [
    F("Estas curvas no están dibujadas a mano. Salen de estructuras *reales*."),
    F("La lisozima. Cae y hace un pequeño *mínimo*."),
    F("El trímero RSL. Más grande. Cae *antes*. Y oscila más."),
    F("La calmodulina, alargada. Cae antes todavía. *Sin mínimo* claro."),
    F("Y la cadena desplegada. Cae *suave*. Sin oscilaciones."),
    F("Primera regla: cuanto antes cae, más *grande*."),
    F("Segunda: las oscilaciones son de moléculas *compactas*.")]),
  tres({"escenario": "galeria", "mols": [{"mol": "2BT9", "cadenas": [0], "nombre": "1 subunidad", "curva": 2, "etqCurva": "subunidad", "color": "#2fa69a", "colorCurva": "#2f8f5b"},
        {"mol": "2BT9", "nombre": "Trímero", "curva": 3, "aparece": 2, "etqCurva": "trímero ×3", "colorCurva": "#e0761a"}],
        "grafica": {"modo": "iqabs", "titulo": "I(q)/c a la misma concentración (mg/mL)", "aparece": 2, "qmax": .4}}, [
    F("Ahora mira el principio de la curva. *I de cero*."),
    F("Si la concentración va en miligramos por mililitro, *I de cero entre c* es proporcional a la masa."),
    F("Una subunidad de la lectina. Y el trímero. A la misma concentración."),
    F("El trímero tiene una I de cero tres veces mayor. Pesa el *triple*.")]),
  piz("I(0)/c → LA MASA", [("I(0)/c ∝ masa   (c en mg/mL)", 1), ("monómero → trímero:  I(0)/c × 3", 1, "res"),
      ("Masa absoluta: calibrar con agua o una proteína patrón (BSA, lisozima)", 2, "peq"), ("Sube a q bajo = partículas más GRANDES y PESADAS", 3, "res")], [
    F("Pero fíjate en una cosa.", **CLIMA),
    F("Así sabes el estado de *oligomerización*. De monómero a trímero, I de cero entre c se multiplica por *tres*."),
    F("Para la masa exacta, se calibra con agua o con una proteína *patrón*."),
    F("Y en enero de dos mil veinticinco, la curva de una lectina subía mucho a q bajo. Partículas más *grandes*.")]),
], "Eso es la curva *I de q*.")

# ---------------- 6 · GUINIER ----------------
video(6, "guinier", "GUINIER", "Radio de giro, I(0) y el primer control de calidad", [
  piz("LA APROXIMACIÓN DE GUINIER", [("q pequeño:   I(q) = I(0) · e^(−q²·RG²/3)", 0), ("ln I(q) = ln I(0) − (RG²/3) · q²", 1), ("y = b + m·x     (y = ln I,  x = q²)", 2),
      ("pendiente = −RG²/3   →   RG = √(−3 · pendiente)", 3, "res"), ("corte (q = 0) = ln I(0)   →   la masa", 4, "res"), ("Solo vale si  q · RG < 1,3", 5, "peq")], [
    F("A q muy pequeño, cualquier partícula cumple una ley: la intensidad cae como una *exponencial*."),
    F("Tomas logaritmos a los dos lados."),
    F("Y mira: es una *recta*. Logaritmo de I frente a q al cuadrado."),
    F("De la *pendiente* sale el radio de giro."),
    F("Y del corte con el eje, *I de cero*. La masa."),
    F("Pero solo vale a q pequeño. q por radio de giro, menor que *uno coma tres*.")]),
  tres({"escenario": "galeria", "mols": [{"mol": "1LYZ", "nombre": "Lisozima", "curva": 0}],
        "grafica": {"modo": "guinier", "titulo": "Guinier: ln I frente a q²", "aparece": 0, "qmax": .095,
          "marcas": [{"beat": 2, "punto": [0.0004, -0.028], "texto": "(0,0004; −0,03)", "color": "#c8453a"}, {"beat": 2, "punto": [0.0064, -0.449], "texto": "(0,0064; −0,45)", "color": "#c8453a", "ancla": "end", "tx": 0.0062, "ty": -0.42},
                     {"beat": 3, "x": 0.009, "texto": "q·RG = 1,3", "color": "#2f8f5b", "ty": 0.15, "ancla": "end", "tx": 0.0088}]}}, [
    F("Vamos con la lisozima *real*."),
    F("Una recta casi *perfecta*. Así es una buena muestra."),
    F("Dos puntos. Cero coma cero cero cero cuatro, menos cero coma cero tres. Y cero coma cero cero seis cuatro, menos cero coma cuarenta y cinco."),
    F("La línea verde es el límite. Estamos *dentro*.")]),
  piz("EL RG, PASO A PASO", [("pendiente = (−0,449 − (−0,028)) / (0,0064 − 0,0004)", 0), ("pendiente = −0,421 / 0,0060 = −70 Å²", 1), ("RG = √(−3 · (−70)) = √210", 2),
      ("RG ≈ 14,5 Å", 3, "res"), ("Comprobación:  0,08 · 14,5 = 1,16 < 1,3  ✓", 4)], [
    F("La pendiente: lo que baja el logaritmo, entre lo que avanza q al cuadrado."),
    F("Sale menos *setenta* ångströms al cuadrado."),
    F("Radio de giro: raíz de menos tres por menos setenta. Raíz de *doscientos diez*."),
    F("*Catorce coma cinco* ångströms. La lisozima."),
    F("Y siempre la comprobación. Uno coma dieciséis. Menor que uno coma tres. *Bien*.")]),
  tres({"escenario": "galeria", "mols": [{"mol": "1LYZ", "nombre": "Sueltas", "curva": 1, "etqCurva": "recta: bien", "colorCurva": "#2b2b3a"},
        {"mol": "1LYZ", "tipo": "agregado", "n": 40, "nombre": "Agregados", "aparece": 2, "color": "#ff7a6b", "curva": 2, "etqCurva": "agregados ↑", "colorCurva": "#c8453a", "mezcla_de": True},
        {"mol": "1LYZ", "nombre": "Repulsión", "tipo": "repulsion", "aparece": 3, "color": "#4fb0ff", "curva": 3, "etqCurva": "repulsión ↓", "colorCurva": "#2f6fb8"}],
        "grafica": {"modo": "guinier", "titulo": "Guinier: tres muestras de lisozima", "aparece": 0, "qmax": .095}}, [
    F("Pero fíjate en una cosa. La forma de esta gráfica es tu primer *control de calidad*.", **CLIMA),
    F("Recta: muestra *monodispersa*. Te puedes fiar."),
    F("Se curva hacia arriba a q bajo: *agregados*. El radio de giro sale demasiado grande."),
    F("Se curva hacia abajo: *repulsión*. Demasiado concentrada. Hay que diluir o añadir sal."),
    F("Recta, bien. Arriba, agregados. Abajo, *repulsión*.")]),
], "Eso es la gráfica de *Guinier*.")

# ---------------- 7 · KRATKY ----------------
video(7, "kratky", "KRATKY", "¿Plegada o desordenada?", [
  tres({"escenario": "galeria", "mols": [{"mol": "1LYZ", "nombre": "Lisozima", "curva": 1, "etqCurva": "campana"}, {"mol": "1CLL", "nombre": "Calmodulina", "curva": 2, "aparece": 2, "etqCurva": "dos jorobas", "posEt": .5},
        {"mol": "1LYZ", "tipo": "desplegada", "nombre": "Desplegada", "curva": 3, "aparece": 3, "etqCurva": "meseta", "color": "#b9b6c8", "colorCurva": "#6b4fbb", "posEt": .8}],
        "grafica": {"modo": "kratky", "titulo": "Kratky: q²·I(q)", "aparece": 0, "qmax": .4, "ymax": .0068}}, [
    F("¿Está tu proteína *plegada*? La gráfica de Kratky te lo dice. q al cuadrado por I, frente a q."),
    F("La lisozima, plegada: sube, hace una *campana*, y vuelve a bajar."),
    F("La calmodulina, con dos dominios: *dos jorobas*."),
    F("La cadena desplegada sube… y se queda en una *meseta*."),
    F("Campana que baja: plegada. Meseta: *desordenada*.")]),
  tres({"escenario": "galeria", "mols": [{"mol": "1LYZ", "nombre": "Lisozima", "curva": 0, "etqCurva": "globular"}, {"mol": "1CLL", "nombre": "Calmodulina", "curva": 2, "aparece": 2, "etqCurva": "alargada", "posEt": .45},
        {"mol": "1LYZ", "tipo": "desplegada", "nombre": "Desplegada", "curva": 3, "aparece": 3, "etqCurva": "desordenada", "color": "#b9b6c8", "colorCurva": "#6b4fbb", "posEt": .85}],
        "grafica": {"modo": "kadim", "titulo": "Kratky adimensional", "aparece": 0, "xmax": 8,
          "marcas": [{"beat": 1, "punto": [1.732, 1.104], "texto": "(√3 ; 1,1) globular", "color": "#c8453a"}, {"beat": 1, "x": 1.732, "color": "#c8453a"}]}}, [
    F("Pero fíjate en una cosa. Si lo normalizas, tienes el Kratky *adimensional*.", **CLIMA),
    F("Y una referencia fija: una globular tiene el máximo en *raíz de tres*, con altura *uno coma uno*."),
    F("Máximo a la derecha y más alto: *alargada*, o con varios dominios."),
    F("Sin máximo: *desordenada*."),
    F("Sale en los ejercicios uno, dos, tres y siete. Raíz de tres, *uno coma uno*.")]),
], "Eso es la gráfica de *Kratky*.")

# ---------------- 8 · P(r) ----------------
video(8, "pr", "P(r)", "Un histograma de distancias", [
  tres({"escenario": "galeria", "mols": [{"mol": "1LYZ", "nombre": "Lisozima", "curva": 1, "dmaxEn": 3}],
        "grafica": {"modo": "pr", "titulo": "P(r) de la lisozima", "aparece": 1, "rmax": 60, "pares": 0, "trazo": 4,
          "marcas": [{"beat": 3, "x": 44, "texto": "Dmax ≈ 44 Å", "color": "#2f6fb8", "ancla": "end", "ty": 1.05}]}}, [
    F("Ahora mide todas las distancias entre todas las parejas de *átomos*."),
    F("Y haz un *histograma*. La distancia, y cuántas parejas hay. Eso es *P de r*."),
    F("En la práctica sale de la curva, con una transformada de Fourier. Lo hace el programa *GNOM*."),
    F("Donde P de r vuelve a cero, está la *Dmax*."),
    F("Y el radio de giro de P de r tiene que coincidir con el de *Guinier*.")]),
  tres({"escenario": "galeria", "mols": [{"mol": "1LYZ", "nombre": "Lisozima", "curva": 1, "etqCurva": "campana", "posEt": .12}, {"mol": "1CLL", "nombre": "Calmodulina", "curva": 2, "aparece": 2, "etqCurva": "dos jorobas", "posEt": .3},
        {"mol": "1LYZ", "tipo": "desplegada", "nombre": "Desplegada", "curva": 3, "aparece": 3, "etqCurva": "cola larga", "color": "#b9b6c8", "colorCurva": "#6b4fbb", "posEt": .5}],
        "grafica": {"modo": "pr", "titulo": "P(r) normalizada", "aparece": 0, "rmax": 120}}, [
    F("Pero fíjate en una cosa. La forma de P de r es la forma de la *molécula*.", **CLIMA),
    F("Globular: una *campana* simétrica."),
    F("Dos dominios: *dos jorobas*."),
    F("Desplegada: un pico pequeño y una *cola* larguísima."),
    F("En un bastón, el pico es el *grosor*. Y la cola llega a la *longitud*.")]),
], "Eso es *P de r*.")

# ---------------- 9 · MODELAR ----------------
video(9, "modelar", "MODELAR", "De la curva a una imagen de la molécula", [
  tres({"escenario": "galeria", "mols": [{"mol": "1ANF", "nombre": "MBP cerrada (con maltosa)", "curva": 2, "etqCurva": "modelo cerrado: χ² ≈ 1", "colorCurva": "#2f8f5b"},
        {"mol": "1OMP", "nombre": "MBP abierta", "curva": 3, "aparece": 1, "etqCurva": "modelo abierto: χ² ≫ 1", "colorCurva": "#c8453a", "ref": True, "posEt": .6}],
        "grafica": {"modo": "iq", "titulo": "Datos de la MBP con maltosa y dos modelos", "aparece": 2, "qmax": .3}}, [
    F("¿Tienes una estructura atómica? El programa *CRYSOL* calcula su curva y la compara con la tuya."),
    F("La proteína de unión a maltosa. Cerrada, con maltosa. Y *abierta*, sin ella."),
    F("Chi cuadrado cerca de *uno*: la estructura cuadra."),
    F("Chi cuadrado mucho mayor: *no cuadra*. En disolución es otra cosa."),
    F("Y los residuos tienen que repartirse al *azar* alrededor de cero.")]),
  tres({"escenario": "ab_initio", "mol": "1ANF", "lleno": 0, "converge": 1, "estructura": 3}, [
    F("¿Y sin estructura? Se empieza con un volumen lleno de *bolitas*."),
    F("Se quitan y se ponen al azar, hasta que la curva *cuadra*. El chi cuadrado baja."),
    F("Se promedian muchos modelos. Sale una *envoltura*. La silueta."),
    F("Y si luego tienes la estructura, miras si *encaja* dentro.")]),
  piz("CUIDADO", [("Un modelo ab initio es solo UNA forma posible", 1, "res"), ("Varias formas pueden dar la misma curva", 1),
      ("Proteína flexible  →  conjuntos de conformaciones (EOM)", 2), ("Complejos: KaiC + KaiA encajadas en la envoltura (χ² = 1,0)", 3)], [
    F("Pero fíjate en una cosa.", **CLIMA),
    F("Un modelo ab initio es solo una forma *posible*. Varias formas dan la misma curva."),
    F("Y si la proteína es flexible, se usan *conjuntos* de conformaciones. El método *EOM*."),
    F("Así se montan hasta *complejos*. Como el reloj circadiano de las cianobacterias.")]),
], "Así se *modela* con SAXS.")

# ---------------- 10 · LA RECETA ----------------
video(10, "receta", "LA RECETA", "Cómo responder un SAXS en el examen", [
  piz("LA RECETA PARA EL EXAMEN", [("1 · Técnica: dispersión ELÁSTICA de rayos X a bajo ángulo. Se resta el tampón", 0), ("2 · Ejes:  x = q = 4π·sen θ/λ   ·   y = I(q), en log", 1),
      ("3 · Información: RG, Dmax, masa, forma, plegamiento, agregados", 2), ("4 · Interpretar: ¿sube a q bajo? → más grande · ¿meseta? → desplegada", 3), ("5 · Consistencia: SEC-MALS, DLS, CD, RMN", 4)], [
    F("Te preguntan un SAXS en el examen. Primero: la *técnica*. Dispersión elástica, a bajo ángulo."),
    F("Segundo: los *ejes*. q abajo. La intensidad arriba, en logaritmo."),
    F("Tercero: qué te da. Radio de giro, Dmax, *masa* y forma."),
    F("Cuarto: *interpretar*. ¿Sube a q bajo? Más grande. ¿Pierde oscilaciones? Se despliega."),
    F("Quinto: compara con otras técnicas. *SEC-MALS*, DLS, dicroísmo.")]),
  piz("QUÉ GRÁFICA PARA QUÉ", [("¿La muestra está bien?  →  Guinier", 1), ("¿Está plegada?  →  Kratky", 2), ("¿Qué forma tiene?  →  P(r)", 3), ("¿Monómero u oligómero?  →  I(0)/c", 4),
      ("Control 1: restar el tampón EXACTO · Control 2: mirar el Guinier", 5, "res")], [
    F("Pero fíjate en una cosa.", **CLIMA),
    F("¿Está la muestra bien? *Guinier*."),
    F("¿Está plegada? *Kratky*."),
    F("¿Qué forma tiene? *P de r*."),
    F("¿Monómero u oligómero? *I de cero entre c*."),
    F("Y dos controles, siempre. Restar el tampón *exacto*. Y mirar el *Guinier*.")]),
], "Ya sabes *SAXS*.")

# =====================================================================================
#   EJERCICIOS (figuras reales con zooms y notas)
# =====================================================================================
FIG = "../../videos/saxs_t4/fig/"
def fig(imagen, items, ancho=760):
    """items: (lista de frases, foco|None, nota|None). foco = ([x,y,w,h], marca|None)."""
    fr, focos, notas = [], [], []
    for frs, foco, nota in items:
        j = len(fr); fr += [x if isinstance(x, dict) else F(x) for x in frs]
        if foco: focos.append({"beat": j, "r": foco[0], "marca": foco[1] if len(foco) > 1 else None})
        if nota: notas.append({"beat": j, "html": nota[0], "color": nota[1] if len(nota) > 1 else "#ffb347"})
    return tres({"escenario": "figura", "imagen": FIG + imagen, "focos": focos, "notas": notas, "ancho": ancho}, fr)
V, AZ, RO = "#8fd18f", "#4fb0ff", "#ff8a7a"

# ---------------- 11 · EX-1 ENERO 2025 ----------------
video(11, "ex1", "EX-1", "Enero 2025: la lectina RSL y el Q7", [
  fig("p027-029.png", [
    (["Examen de enero de dos mil veinticinco. Tienes una lectina, la *RSL*. Un trímero.",
      "Le dimetilan la lisina treinta y cuatro. Esa forma se llama *RSL asterisco*. Y se une a un anillo sintético, el *Q7*."], None, ("<b>RSL*</b>: trímero con la Lys34 dimetilada → se une a Q7",)),
    (["Luego hacen un mutante, *RSLex asterisco*. Con una lisina más, la setenta y nueve.", "Ahora cada subunidad tiene *dos* sitios para el Q7."], None, ("<b>RSLex*</b>: mutante N79K/T82Y → <b>dos</b> lisinas dimetiladas por subunidad", AZ)),
    (["La figura. Negro, sin Q7. Amarillo y verde, con cada vez más *Q7*.", "Y celeste, la curva calculada del *trímero* del cristal."], ([0, 0, 1, .78],), ("Negro: sin Q7 · Amarillo y verde: + Q7 · Celeste: modelo del trímero",)),
    (["Te preguntan dos cosas. Qué técnica es, sus ejes y qué información da.", "Y la diferencia entre *RSL asterisco* y *RSLex asterisco*."], None, ("<b>1.1</b> Técnica, ejes e información (1 p) · <b>1.2</b> Diferencia RSL* / RSLex* (0,5 p)", V))]),
  fig("p027-029.png", [
    (["Mira los ejes. Abajo, *q*, en ångström a la menos uno. De cero coma cero tres a cero coma cinco.", "Eso ya te dice que es un *SAXS*."], ([0, .55, 1, .25], [.05, .62, .9, .12]), ("Eje x: <b>q (Å⁻¹)</b>, de 0,03 a 0,5 → transferencia de momento",)),
    (["Arriba, la intensidad. En escala *logarítmica*. Probablemente logaritmo neperiano de I."], ([0, 0, .5, .78], [0, .02, .08, .62]), ("Eje y: <b>I(q)</b> en escala log (probablemente ln I)",)),
    (["Ahora la forma. Cae suave, hace un *mínimo* hacia cero coma dos. Y luego un máximo pequeño.", "Eso es una partícula *compacta* y simétrica. El trímero."], ([0, 0, .5, .7], [.13, .3, .25, .35]), ("Mínimo a q ≈ 0,2 y máximo hacia 0,25–0,3 → partícula <b>compacta y simétrica</b>", V)),
    (["Y la celeste cae *encima* de la negra. En las dos proteínas.", "Sin Q7, las dos son el *trímero* del cristal."], ([0, 0, 1, .7],), ("Celeste = negro → <b>en disolución son el trímero del cristal</b>", AZ))]),
  piz("1.1 · LA RESPUESTA DE 10", [("Técnica: SAXS, dispersión de rayos X a bajo ángulo", 0), ("Haz → disolución → dispersión ELÁSTICA por los electrones → detector 2D → anillos → se resta el tampón", 1, "peq"),
      ("x: q = 4π·sen θ/λ (Å⁻¹) · y: I(q), en log", 2), ("Información: RG, Dmax, masa (I(0)/c), forma, flexibilidad, agregados, χ²", 3), ("Aquí: celeste sobre negro → sin Q7, las dos son el trímero", 4, "res")], [
    F("La respuesta de diez. Técnica: *SAXS*. Dispersión de rayos X a bajo ángulo."),
    F("Los electrones desvían el haz de forma *elástica*. Cambia la dirección, no la energía. Detector, anillos, y se resta el tampón."),
    F("Abscisa: *q*. Cuatro pi seno de theta, entre lambda. Ordenada: la intensidad, en logaritmo."),
    F("Información: radio de giro, Dmax, *masa*, forma, flexibilidad y agregados."),
    F("Y cierras con la figura. Sin Q7, las dos son el *trímero*.")]),
  fig("p027-029.png", [
    (["Ahora la uno punto dos. RSL asterisco, a la izquierda.", "Con Q7, la amarilla y la verde caen *encima* de la negra. Y el mínimo sigue en su sitio."], ([0, 0, .5, .7], [.07, .02, .43, .62]), ("<b>RSL*</b>: con Q7 la curva casi no cambia a q bajo y medio; el mínimo sigue",)),
    (["RSLex asterisco, a la derecha. Con poco Q7, igual.", F("Pero fíjate en una cosa.", **CLIMA), "La verde, con mucho Q7, *sube muchísimo* a q bajo. Y el mínimo *desaparece*."], ([.48, 0, .52, .7], [.5, .02, .12, .35]), ("<b>RSLex*</b> + mucho Q7: la verde <b>sube mucho a q bajo</b> y pierde el mínimo", RO)),
    (["Subir a q bajo es partículas más *grandes* y más pesadas. Sube I de cero. Sube el radio de giro."], None, ("Subir a q bajo = <b>partículas más grandes y pesadas</b> (↑ I(0), ↑ RG)", V)),
    (["Y a q alto, la verde está algo más alta. Eso no es forma. Es *fondo*: Q7 libre mal restado."], ([0, .2, 1, .5],), ("A q alto: fondo (Q7 libre mal restado), no es información de forma",))]),
  tres({"escenario": "galeria", "mols": [{"mol": "2BT9", "nombre": "Trímero de RSL", "curva": 2, "etqCurva": "trímero (RSL* + Q7)", "colorCurva": "#2b2b3a"},
        {"mol": "2BT9", "tipo": "lamina", "n": 9, "nombre": "Lámina de 9 trímeros", "aparece": 1, "color": "#6fdc8c", "curva": 3, "etqCurva": "+ 10 % de láminas (RSLex* + Q7)", "colorCurva": "#2f8f5b", "mezcla_de": True, "f": .10}],
        "grafica": {"modo": "iqabs", "titulo": "I(q)/c calculada", "aparece": 2, "qmax": .4}}, [
    F("Compruébalo con estructuras reales. A la izquierda, un trímero *suelto*."),
    F("A la derecha, nueve trímeros cosidos por el Q7. Una *lámina*."),
    F("Si el Q7 se une pero sigue siendo trímero, la curva *no cambia*. RSL asterisco."),
    F("Si una parte se ensambla, la curva sube a q bajo. Justo lo del *examen*.")]),
  piz("1.2 · LA RESPUESTA DE 10", [("RSL*: con Q7 el perfil apenas cambia → une Q7 pero sigue siendo trímero (un sitio: no puede unir trímeros)", 0),
      ("RSLex*: con mucho Q7 sube a q bajo → ↑ I(0), ↑ RG → partículas mucho mayores", 1), ("N79K añade una 2.ª lisina → el Q7 hace de PUENTE entre trímeros", 2),
      ("RSL* une Q7 sin oligomerizar · RSLex* forma ensamblajes con Q7", 3, "res"), ("Confirmar: SEC-MALS (masa), DLS (tamaño), Guinier y P(r)", 4, "peq")], [
    F("La respuesta. RSL asterisco: une Q7, pero sigue siendo un *trímero*. Con un solo sitio, no puede unir trímeros."),
    F("RSLex asterisco: con mucho Q7, la curva sube a q bajo. Partículas mucho *mayores*."),
    F("¿Por qué? La segunda lisina. El Q7 hace de *puente* entre trímeros."),
    F("RSL asterisco une Q7 sin oligomerizar. RSLex asterisco forma *ensamblajes*."),
    F("Y para rematar: confírmalo con *SEC-MALS*, DLS, Guinier y P de r.")]),
], "Enero de dos mil veinticinco, *resuelto*.")

# ---------------- 12 · P1 VSG ----------------
video(12, "p1_vsg", "P1 · VSG", "¿Monómero, dímero o trímero?", [
  fig("p032-032.png", [
    (["Ejercicio uno. La *VSG* cubre al parásito de la enfermedad del sueño.", "En el gel, una banda de unos *cincuenta* kilodalton. ¿Qué es en disolución?"], None, ("VSG LiTat 1.3: monómero ≈ 50 kDa (gel). ¿Dímero o trímero?",)),
    (["Figura A, la exclusión molecular. Un pico a unos *doscientos ochenta* kilodalton.", "Serían cinco o seis subunidades. No cuadra con *nada*."], ([0, 0, .5, .47], [.1, .04, .2, .38]), ("1.1 AGF: pico a ≈ 280 kDa y otro a ≈ 100 kDa → ¿5–6 subunidades?",)),
    (["¿Por qué? La columna da una masa *aparente*. Una proteína alargada o glicosilada sale antes. Y parece más *pesada*."], None, ("La columna da masa <b>aparente</b>: alargada o glicosilada → parece más pesada", RO)),
    (["Figura B, el *SEC-MALS*. Masa absoluta. Entre ciento veinticuatro y ciento cuarenta y seis.", "Con unos cuarenta y cinco por subunidad: un *trímero*."], ([.48, 0, .52, .47], [.62, .02, .32, .2]), ("1.2 SEC-MALS: 124–146 kDa → <b>trímero</b> (3 × 45 ≈ 135)", V)),
    (["Figura C, el SAXS. Un mínimo hacia cero coma trece: estructura *definida*.", "Y el recuadro, el Guinier: una recta larga. Muestra *monodispersa*."], ([0, .5, .53, .5], [.24, .53, .2, .25]), ("1.3 SAXS · recuadro = Guinier recto → monodispersa; RG de la pendiente",)),
    ([F("Pero fíjate en una cosa.", **CLIMA), "Figura D, el Kratky. La BSA, gris, es la globular. La Tau, marrón, la *desordenada*.", "La VSG está en medio. Varios máximos, y no vuelve a cero. Varios dominios, algo *flexible*."], ([.5, .5, .25, .5],), ("1.4 Kratky: BSA = globular · Tau = IDP · VSG = varios máximos, no vuelve a 0", AZ)),
    (["Figura E, la P de r. Dos máximos y una cola hasta *ciento sesenta y cinco*. Alargada.", "Por eso la columna la veía tan *pesada*."], ([.74, .5, .26, .5],), ("P(r): dos máximos + cola hasta Dmax ≈ 165 Å → <b>alargada</b>",)),
    (["El trímero rígido de AlphaFold da chi cuadrado *ciento sesenta y ocho*. Pésimo.", "Con el dominio C-terminal suelto, ajusta muy bien. Ese dominio se *mueve*."], None, ("1.5 χ² = 168 con un modelo rígido; bien con un conjunto → <b>dominio C-terminal flexible</b>", V))], ancho=800),
], "Un trímero *alargado* y flexible.")

# ---------------- 13 · P2 RTX ----------------
video(13, "p2_rtx", "P2 · RTX", "Plegar una proteína desordenada con calcio", [
  fig("p034-033.png", [
    (["Ejercicio dos. Los dominios *RTX*. Dentro de la bacteria, sin calcio, están desordenados.", "Fuera, con calcio, se pliegan en un *rollo beta*."], None, ("RTX: desordenado sin Ca²⁺ → rollo β con Ca²⁺",)),
    (["Figura C. q en nanómetros a la menos uno, en logaritmo. Intensidad en logaritmo.", "El radio de giro sale de *Guinier*. Con q por radio de giro menor que uno coma tres."], ([0, 0, .55, 1],), ("2.1 Ejes: q (nm⁻¹, log) e I(q) (log) · RG por Guinier, q·RG < 1,3",)),
    (["Figura D. Sin cationes, radio de giro *tres coma ocho* nanómetros. Desordenado.", "Con magnesio, igual. El magnesio *no* lo pliega."], ([.55, 0, .45, 1], [.56, .78, .42, .2]), ("Tris: RG 3,8 nm (desordenado) · Mg²⁺: igual → no pliega",)),
    (["Con calcio, a un milimolar, baja a *dos* nanómetros. Se pliega.", "Con estroncio hace falta más. Y con bario solo baja a dos coma siete. Plegado *parcial*."], ([.55, 0, .45, .72],), ("Ca²⁺: 2,0 nm (plegado) · Sr²⁺: 3,1 → 2,1 · Ba²⁺: 2,7 (parcial)", V)),
    (["Orden: calcio, estroncio, bario… y muy lejos, *magnesio*."], None, ("Ca²⁺ > Sr²⁺ > Ba²⁺ ≫ Mg²⁺", AZ))]),
  fig("p034-034.png", [
    (["El Kratky adimensional. Sin cationes, y con magnesio: *meseta*. Desordenado."], ([0, .08, .21, .92],), ("2.3 Kratky: gris y Mg²⁺ → meseta (desordenado)",)),
    (["Con calcio y estroncio diez: *campana* que baja. Cerca de raíz de tres y uno coma uno. Plegado."], ([.2, .08, .56, .92],), ("Ca²⁺ y Sr²⁺ 10 mM → campana que baja (plegado) · Ba²⁺, Sr²⁺ 1 mM → intermedio", V)),
    (["La P de r. Sin cationes, ancha y con cola. Con calcio, *estrecha* y simétrica.", "Las tres gráficas dicen *lo mismo*."], ([.68, 0, .32, 1],), ("P(r): ancha con cola (desordenado) → estrecha y simétrica con Ca²⁺", AZ)),
    ([F("Pero fíjate en una cosa.", **CLIMA), "¿Por qué el calcio? Por el *tamaño*. Ciento catorce picómetros.", "El estroncio cabe peor. El bario es demasiado grande. El magnesio, demasiado *pequeño*."], None, ("2.4 Tamaño del ion: Mg²⁺ 86 · <b>Ca²⁺ 114</b> · Sr²⁺ 132 · Ba²⁺ 149 pm",)),
    (["Y para confirmar la lámina beta: *dicroísmo circular*. De doscientos a doscientos dieciocho nanómetros con calcio."], None, ("2.5 CD UV lejano: 200 nm (ovillo) → 218 nm (lámina β) con Ca²⁺", V))], ancho=800),
], "El calcio *pliega* el RTX.")

# ---------------- 14 · P3 G-CUÁDRUPLEX ----------------
video(14, "p3_g4", "P3 · G4", "Un G-cuádruplex por SAXS", [
  tres({"escenario": "galeria", "mols": [{"mol": "2GKU", "nombre": "G4 plegado (K⁺)", "curva": 2, "etqCurva": "plegado", "grosor": 1.5},
        {"mol": "2GKU", "tipo": "desplegada", "conf": 40, "giro": 1.0, "sem": 3, "nombre": "Hebra desplegada (pH 11,5)", "curva": 2, "etqCurva": "desplegado", "color": "#4fb0ff", "colorCurva": "#2f6fb8", "posEt": .8, "grosor": 1.5}],
        "grafica": {"modo": "kadim", "titulo": "Kratky adimensional calculado", "aparece": 2, "xmax": 8, "marcas": [{"beat": 2, "punto": [1.732, 1.104], "texto": "(√3 ; 1,1)", "color": "#c8453a"}]}}, [
    F("Ejercicio tres. Los telómeros. Con potasio, cuatro guaninas forman un cuarteto. Y se apilan: un *G-cuádruplex*."),
    F("¿Por qué se ve tan bien algo tan pequeño? Por el *contraste*. Los fosfatos tienen muchos electrones."),
    F("Sus curvas calculadas. Plegado: *campana*. Desplegado: *meseta*.")]),
  fig("p035-035.png", [
    (["Figura A. Con potasio y con litio, plana al principio y cae tarde: *compacta*.", "A pH once coma cinco, cae antes y más despacio: más grande y *desordenada*."], ([0, 0, .36, 1],), ("3.2 (A) K⁺ y Li⁺: compacta · pH 11,5: más grande y desordenada",)),
    (["Figura B, el Kratky. Con potasio y litio, el máximo justo en *raíz de tres, uno coma uno*. A pH once coma cinco, meseta."], ([.33, 0, .34, 1],), ("(B) K⁺, Li⁺: campana en (√3; 1,1) · pH 11,5: meseta", AZ)),
    (["Figura C, la P de r. Con potasio, Dmax unos *cuarenta*. A pH once coma cinco, cola hasta *ochenta y tres*.", "Potasio: G4 plegado. Litio: compacto, pero no estable. pH once coma cinco: *desplegado*."], ([.64, 0, .36, 1],), ("(C) K⁺: Dmax ≈ 40 · Li⁺ ≈ 45 · pH 11,5: cola hasta 83 Å", V)),
    ([F("Pero fíjate en una cosa.", **CLIMA), "Ochenta y tres es más que una hebra rígida en forma B: setenta y cinco.", "Basta con que algunas conformaciones estén muy *estiradas*. Se describe con un conjunto, *EOM*."], None, ("3.3 Dmax 83 Å > 75 Å (forma B) → hebra extendida y flexible (EOM)",)),
    (["De pH once coma cinco a siete, el radio de giro baja de veinticuatro a *doce coma seis*.", "En Guinier, la recta se aplana. Pero *I de cero* no cambia: misma masa."], None, ("3.4 Guinier: pendiente menos negativa, I(0) igual · P(r): se estrecha", AZ)),
    (["Y el dicroísmo en el UV cercano: máximo a doscientos noventa, hombro a doscientos sesenta y cinco, *mínimo* a doscientos cuarenta."], None, ("3.5 CD UV cercano: máx. 290, hombro 265, mín. 240 nm", V))], ancho=820),
], "Un G4 visto por *SAXS*.")

# ---------------- 15 · P4 TRANSTIRETINA ----------------
video(15, "p4_ttr", "P4 · TTR", "Transtiretina, SEC-SAXS y fármacos", [
  fig("p037-036.png", [
    (["Ejercicio cuatro. La *transtiretina*. Un tetrámero. Si se disocia, forma amiloide.", "Dos fármacos la estabilizan: *tafamidis* y *tolcapona*."], None, ("TTR: tetrámero (4 × 14 kDa) · si se disocia → amiloide",)),
    (["Se mide por *SEC-SAXS*. Cada especie pura, sin agregados."], ([0, 0, 1, .47],), ("4.1 SEC-SAXS: cada especie pura, sin agregados",)),
    (["Puntos rojos: radio de giro constante, *veinticuatro coma tres*. Una sola especie.", "Cuadrados negros: número de subunidades. *Cuatro*. Tetrámero."], ([.25, 0, .5, .47], [.36, .15, .17, .16]), ("RG constante (24,3 Å) → una sola especie · N ≈ 4 → <b>tetrámero</b>", V)),
    (["Figuras b y c: cinco estructuras del cristal. La mejor, chi cuadrado *seis coma uno*. La peor, once coma seis."], ([0, .47, .5, .53],), ("4.2 CRYSOL: 1TTA χ² = 6,1 (mejor) … 3I9P 11,6 (peor)",)),
    (["¿Por qué solo difieren a q alto? Porque son el *mismo* tetrámero.", "Solo cambian detalles pequeños. Distancias cortas: *q alto*."], ([.5, .47, .5, .53],), ("Mismo tamaño y forma → iguales a q bajo; solo difieren detalles → q alto", AZ))], ancho=800),
  tres({"escenario": "galeria", "mols": [{"mol": "1TTA", "nombre": "TTR (tetrámero, 1TTA)", "rgEn": 1}]}, [
    F("El tetrámero real. La estructura *uno te te a*."),
    F("Su radio de giro, unos *veintitrés* ångströms. Casi lo del SAXS. Disociado, I de cero caería a la *cuarta* parte.")]),
  fig("p038-037.png", [
    (["Ahora, un fármaco por tetrámero. En urea *ocho molar*."], None, ("4.3 Un fármaco por tetrámero (1:1), urea 8 M",)),
    (["Con tafamidis: radio de giro constante, unos *treinta*. Sigue siendo tetrámero."], ([0, 0, 1, .36],), ("Tafamidis: RG ≈ 30 Å constante → sigue siendo tetrámero", V)),
    ([F("Pero fíjate en una cosa.", **CLIMA), "Con tolcapona, el radio de giro pasa de *cuarenta y siete*, y sube. Se ha *agregado*."], ([0, .33, 1, .36],), ("Tolcapona: RG > 47 Å y subiendo → <b>agregada</b>", RO)),
    (["Y la flecha a q bajo: los datos suben sobre el modelo. Algo de *agregados*."], ([0, .64, 1, .36],), ("Flecha a q bajo: datos > modelo → algo de agregados",)),
    (["¿Estabilizan igual? Con dos por tetrámero, sí. Con uno, solo el *tafamidis*.", "No es consistente decir que son *iguales*."], None, ("4.4 2:1 → igual · 1:1 → solo tafamidis · 4.5 RMN, SEC-MALS…", AZ))], ancho=640),
], "El tafamidis *protege* mejor.")

# ---------------- 16 · P5 TRANSPORTADOR ABC ----------------
video(16, "p5_abc", "P5 · ABC", "Un transportador en movimiento", [
  fig("p039-038.png", [
    (["Ejercicio cinco. Un transportador *ABC*. Con ATP cambia de forma.", "Abierto hacia dentro. *Ocluido*. Abierto hacia fuera."], None, ("IF (47,9 Å) → Occ (44,0 Å) → OF (45,4 Å)",)),
    (["Cada radio de giro sale de un *Guinier*. Y hace falta un sincrotrón: curvas en *milisegundos*."], None, ("5.1 RG de Guinier en cada curva · sincrotrón: curvas en ms",)),
    (["Añades ATP. El radio de giro baja rápido, unos *tres* ångströms.", "Luego sube un poco. Y se queda en menos *dos*."], ([0, 0, 1, 1], [.12, .12, .16, .72]), ("Baja a ΔRG ≈ −3 Å (rosa) y se queda en −2 Å (amarillo)",)),
    (["Lo teórico: a ocluido, menos tres coma nueve. A abierto hacia fuera, más uno coma cuatro.", "El mínimo es el *ocluido*. La meseta, el abierto hacia *fuera*."], ([0, 0, 1, 1], [.3, .12, .65, .72]), ("Mínimo = ocluido · meseta = abierto hacia fuera", V)),
    ([F("Pero fíjate en una cosa.", **CLIMA), "¿Agregación o cambio de forma? Mira *I de cero*. Si no cambia, la masa es la misma."], None, ("5.3 Control: <b>I(0) constante</b> → misma masa → cambio de conformación", AZ)),
    (["Y cuadra el modelo *abierto*, cuarenta y siete coma nueve. En disolución, más abierto que en el *cristal*."], None, ("5.4 Cuadra el IF abierto (47,9 Å): en disolución, más abierto que en el cristal", V))], ancho=700),
], "El ciclo, en *tiempo real*.")

# ---------------- 17 · P6 CD2AP ----------------
video(17, "p6_cd2ap", "P6 · CD2AP", "Un Guinier mal hecho", [
  fig("p040-039.png", [
    (["Ejercicio seis. La *CD2AP*, del riñón. Monómero de setenta y tres kilodalton. La mutación K301M da síndrome nefrótico."], None, ("CD2AP: monómero 73 kDa · K301M → síndrome nefrótico",)),
    (["En la normal, la masa baja a lo largo del pico. De *seiscientos cincuenta* a doscientos.", "Es una *mezcla* de oligómeros."], ([.5, 0, .5, .5],), ("6.1 WT: masa de 650 → 200 kDa en el pico → <b>mezcla de oligómeros</b>", RO)),
    (["En el mutante, casi constante. Dímeros o *trímeros*. La mutación reduce la oligomerización."], ([.5, .5, .5, .5],), ("K301M: ≈ 150–200 kDa constante → dímeros/trímeros", V))]),
  fig("p041-040.png", [
    (["Calcula el radio de giro. Dos puntos de la recta.", "Cero coma cero doce, diez coma treinta y siete. Y cero coma cero veintiocho, *nueve coma setenta y seis*."], ([.34, 0, .33, .5],), ("Recta: (0,012; 10,37) y (0,028; 9,76)",))], ancho=800),
  piz("6.2 · EL RG Y EL LÍMITE DE GUINIER", [("pendiente = (9,76 − 10,37) / (0,028 − 0,012) = −0,61 / 0,016 ≈ −38 nm²", 0), ("RG = √(3 · 38) = √114 ≈ 10,7 nm", 1),
      ("q_máx = √0,028 = 0,167 nm⁻¹", 3), ("q_máx · RG = 0,167 · 10,7 = 1,79  ≫  1,3  ✗", 4), ("No respeta el límite de Guinier → el RG NO es fiable", 5, "res")], [
    F("Pendiente: menos cero coma sesenta y uno entre cero coma cero dieciséis. Unos menos *treinta y ocho*."),
    F("Radio de giro: raíz de ciento catorce. *Diez coma siete* nanómetros."),
    F("Pero fíjate en una cosa.", **CLIMA),
    F("El último punto: q es la raíz de cero coma cero veintiocho. *Cero coma ciento sesenta y siete*."),
    F("Por diez coma siete: *uno coma setenta y nueve*. Muy por encima de uno coma tres."),
    F("No han respetado el límite de Guinier. Ese radio de giro *no es fiable*.")]),
  fig("p041-040.png", [
    (["La P de r: asimétrica, con cola hasta *treinta y cinco*. Alargada y flexible."], ([.66, 0, .34, 1],), ("6.3 P(r) asimétrica, cola hasta Dmax ≈ 35 → alargada y flexible",)),
    (["Diez coma siete es el *doble* de lo esperado para una globular.", "Extendida. Mezcla, donde las grandes pesan más. Agregados. Y el Guinier *mal hecho*."], None, ("6.4 RG 10,7 nm vs ~5 esperado: extendida · mezcla (I ∝ M²) · agregados · Guinier fuera de zona", RO)),
    (["Los errores del paper. Guinier fuera de zona. P de r sin unidades. Escalas distintas. Y sin *columna*."], ([0, 0, 1, 1],), ("6.5 Errores: Guinier fuera de zona · P(r) sin unidades · escalas distintas · «media» sin sentido · sin SEC", AZ))], ancho=800),
], "Mira siempre el *límite* de Guinier.")

# ---------------- 18 · P7 VIRUS YEZO ----------------
video(18, "p7_yezo", "P7 · YEZO", "¿Globular? Los datos dicen que no", [
  fig("p042-041.png", [
    (["Último ejercicio. El dominio uno de la nucleoproteína del virus *Yezo*. Catorce coma tres kilodalton."], None, ("N-D1 del virus Yezo: 14,3 kDa · SEC-SAXS",)),
    (["El cromatograma del SEC-SAXS. Se usa el *centro* del pico: más señal, y radio de giro constante."], ([0, 0, .52, .5], [.15, .05, .22, .35]), ("7.1 Centro del pico: más señal y RG constante → una especie",)),
    (["Radio de giro diecinueve. Dmax sesenta y cinco. Masa *trece coma ocho*. Monómero."], None, ("7.2 Masa SAXS 13,8 ≈ 14,3 kDa → <b>monómero</b> ✓", V)),
    ([F("Pero fíjate en una cosa.", **CLIMA), "El Kratky: máximo en dos coma tres y uno coma cuatro. A la *derecha* y por encima de la globular.", "Y no vuelve a cero. *Alargada*, algo flexible."], ([0, .5, .52, .5],), ("Kratky: máximo (2,3; 1,4), no vuelve a 0 → <b>alargada</b>, algo flexible", RO)),
    (["La P de r, con cola. Dmax entre radio de giro: *tres coma cuatro*. Los autores exageran al llamarla globular."], ([.5, .5, .5, .5],), ("P(r) con cola · Dmax/RG = 3,4 → alargada, no «globular»",))]),
  fig("p043-042.png", [
    (["*CRYSOL* calcula la curva de una estructura que ya tienes. *DAMMIN* y *GASBOR* son ab initio: bolitas."], ([0, 0, 1, .5],), ("7.3 CRYSOL: curva de una estructura conocida · DAMMIN/GASBOR: ab initio",)),
    (["Chi cuadrado: uno coma siete y uno coma tres. Los dos, cerca de *uno*."], ([.2, .25, .6, .25],), ("χ²: CRYSOL 1,7 · GASBOR 1,3 → los dos ≈ 1", V)),
    (["La envoltura: sesenta y ocho por treinta y uno. Cuadra con la Dmax. Todo *coherente*. Y alargada."], ([0, .5, .5, .5],), ("7.4 Envoltura 68 × 31 Å ≈ Dmax 65 Å → coherente y alargada", AZ)),
    (["Y un fallo de la figura: los datos sin nombre en la leyenda, y *s* en vez de q sin avisar."], ([0, 0, 1, .5],), ("7.5 Datos sin nombre en la leyenda · escala mal elegida · s = q sin avisar",))], ancho=640),
], "Tema cuatro, *terminado*.")
