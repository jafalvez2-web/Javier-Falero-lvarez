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
