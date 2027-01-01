"""Guion del vídeo completo del Tema 4 (SAXS), explicado como en clase.
python3 tema4.py  →  tema4.json
Marcas de voz: «|» pausa larga · **…** idea clave (más despacio) · las preguntas llevan su pausa.
"""
import json

FIG = "../../videos/saxs_t4/fig/"


def B(t, **k):
    d = {"texto": t}; d.update(k); return d


def tres(escenario, titulo, apartado, beats, **k):
    d = {"tipo": "tres", "escenario": escenario, "titulo": titulo, "apartado": apartado, "beats": beats}; d.update(k); return d


def board(titulo, pares, apartado=None):
    lineas, beats = [], []
    for ln, txt in pares:
        if ln is None: beats.append(B(txt)); continue
        lineas.append(ln if isinstance(ln, dict) else {"t": ln}); beats.append(B(txt, muestra=len(lineas) - 1))
    d = {"tipo": "pizarra", "titulo": titulo, "lineas": lineas, "beats": beats}
    if apartado: d["apartado"] = apartado
    return d


def RES(t): return {"t": t, "tipo": "res"}
def PEQ(t): return {"t": t, "tipo": "peq"}
def PASO(t): return {"t": t, "tipo": "paso"}


def fig(titulo, apartado, imagen, pares, ancho=760):
    """pares: (texto, foco|None, nota|None). foco = ([x,y,w,h], marca|None) en fracción de la imagen."""
    beats, focos, notas = [], [], []
    for j, (txt, foco, nota) in enumerate(pares):
        beats.append(B(txt))
        if foco: focos.append({"beat": j, "r": foco[0], "marca": foco[1] if len(foco) > 1 else None})
        if nota: notas.append({"beat": j, "html": nota[0], "color": nota[1] if len(nota) > 1 else "#ffb347"})
    return tres("figura", titulo, apartado, beats, imagen=FIG + imagen, focos=focos, notas=notas, ancho=ancho)


def seccion(num, titulo, sub, texto):
    return {"tipo": "seccion", "numero": num, "titulo": titulo, "subtitulo": sub, "beats": [B(texto)]}


TODO = [0, 0, 1, 1]
E = []

# ============================ PORTADA ============================
E.append({"tipo": "portada", "etiqueta": "Estructura de Macromoléculas · Tema 4", "titulo": "Morfología externa: SAXS",
          "subtitulo": "Tamaño, masa y forma de una proteína en disolución · teoría, gráficas y ejercicios",
          "beats": [B("Vamos con el tema cuatro: el SAXS. | Y te lo voy a explicar como si estuviéramos en clase, despacito, con las moléculas reales delante."),
                    B("Primero entenderemos qué mide la técnica y por qué. Luego aprenderemos a leer cada gráfica. | Y al final haremos juntos el examen de enero de 2025 y los siete ejercicios de papers.", muestra="sub")]})

# ============================ 1. PARA QUÉ SIRVE ============================
E.append(seccion("1", "Para qué sirve el SAXS", "La idea de todo el tema · ha caído en examen",
                 "Empezamos por lo más importante: ¿para qué sirve esto? | Porque si entiendes la idea, el resto del tema se ordena solo."))

E.append(tres("galeria", "Cada proteína tiene su forma (todas a la misma escala)", "1.1 La idea de todo el tema", [
    B("Mira estas proteínas. Son estructuras reales del PDB, y están todas dibujadas a la misma escala."),
    B("La lisozima es una bolita pequeña y compacta."),
    B("La hemoglobina es un tetrámero, cuatro cadenas, más grande pero también compacta."),
    B("La calmodulina tiene casi la misma masa que la lisozima, pero fíjate: tiene forma de pesa, dos bolas unidas por una hélice larga."),
    B("El colágeno es un bastón: tres cadenas enrolladas, largo y delgado. Aquí solo ves un trocito."),
    B("¿Y por qué nos importa la forma? | Porque **la forma está ligada a la función.** Así que necesitamos técnicas que nos digan qué tamaño y qué forma tiene una macromolécula. | Y eso es justo lo que hace el SAXS."),
], mols=[{"mol": "1LYZ", "nombre": "Lisozima", "aparece": 1}, {"mol": "2HHB", "nombre": "Hemoglobina", "aparece": 2},
         {"mol": "1CLL", "nombre": "Calmodulina", "aparece": 3}, {"mol": "1CAG", "nombre": "Colágeno (trozo)", "aparece": 4, "grosor": 1.2}]))

E.append(tres("cristal", "¿Por qué el SAXS solo ve la silueta?", "1.1 La idea de todo el tema", [
    B("La idea del SAXS es muy sencilla. | Iluminas con rayos X una disolución de la proteína, sin cristalizarla, y miras cómo se desvía la luz a ángulos muy pequeños."),
    B("Pero aquí hay una diferencia clave con la cristalografía, que verás en el tema seis. | En un cristal, todas las moléculas están ordenadas y en la misma orientación. Por eso, en un cristal se pueden ver los átomos."),
    B("En disolución, en cambio, hay millones de moléculas, y cada una está girando al azar. | ¿Qué pasa entonces con la señal?"),
    B("Pues que la señal de cada orientación se suma con todas las demás. Es como hacer una foto con exposición larga de algo que no para de girar."),
    B("Y lo que queda es una silueta borrosa, de uno o dos nanómetros de resolución. | **El SAXS no ve los átomos: ve la forma global de la molécula.** Esa es la idea de todo el tema."),
], azar=2, suma=3, silueta=4))

E.append({"tipo": "comparacion", "titulo": "Dónde encaja el SAXS", "apartado": "1.2 Dónde encaja frente a otras técnicas",
          "izq": {"titulo": "Lo que te da", "items": ["Forma y arquitectura de la molécula", "Dimensiones: **RG, Dmax**, volumen, masa", "Si está plegada o desordenada, y su flexibilidad", "Calidad de la muestra: agregados", "Sin límite de tamaño (al contrario que la RMN)"]},
          "der": {"titulo": "Ventajas e inconvenientes", "items": ["✔ En disolución, casi fisiológica", "✔ Cambias tampón, ligando, temperatura… o mides en el tiempo", "✘ Baja resolución (> 1 nm)", "✘ Muestras **muy puras y monodispersas**", "Alta resolución si se combina con modelos (rayos X, RMN, AlphaFold)"]},
          "beats": [B("¿Y dónde encaja frente a otras técnicas? | Cubre el hueco entre la microscopía, que ve cosas grandes con poca resolución, y la cristalografía o la RMN, que ven átomos pero tienen sus límites: hay que cristalizar, o la proteína tiene que ser pequeña."),
                    B("A la izquierda, lo que te da: la forma, las dimensiones, como el radio de giro o la distancia máxima, la masa, si la proteína está plegada o desordenada, y la calidad de la muestra. Y no tiene límite de tamaño.", muestra="izq"),
                    B("A la derecha, lo bueno y lo malo. Lo bueno: la proteína está en disolución, y puedes cambiarle el tampón, añadir un ligando o calentarla. | Lo malo: es de baja resolución, y la muestra tiene que ser muy pura. **Cualquier agregado se come la señal.** Ya verás por qué.", muestra="der")]})

# ============================ 2. MEDIR TAMAÑO ============================
E.append(seccion("2", "Medir tamaño: radio de giro y Dmax", "Los dos números del SAXS · ha caído en examen",
                 "Antes de la física, vamos a entender los dos números que más vas a usar: el radio de giro y la distancia máxima."))

E.append(tres("radio_giro", "El radio de giro, sobre la lisozima real", "2.1 El radio de giro (RG)", [
    B("Empecemos con una pregunta muy sencilla. | ¿Qué tamaño tiene una proteína? | Con una pelota es fácil: mides su radio y ya está. Pero una proteína no es una pelota. Tiene entrantes y salientes. ¿Qué radio le das?"),
    B("La solución es esta. Coges el centro de la molécula. Cada bolita es un carbono alfa: azul si está cerca del centro, rojo si está lejos. | Y las líneas blancas son las distancias de cada átomo al centro. Las llamamos r sub i."),
    B("Ahora elevas cada distancia al cuadrado, haces la media, y sacas la raíz. | Eso es el radio de giro. Dicho fácil: **lo lejos que están, de media, los átomos del centro.** | ¿Y por qué al cuadrado? Para que pesen más los átomos alejados, que son los que dicen si la molécula es grande o alargada."),
    B("La esfera amarilla tiene ese radio. Para la lisozima plegada, unos catorce ångströms. Una proteína globular de quince kilodalton anda por ahí."),
    B("Y ahora mira lo que pasa si la lisozima se despliega. | La cadena se abre, la masa se aleja del centro… y el radio de giro se dispara: de catorce a unos treinta y cinco ångströms."),
    B("Así que quédate con dos ideas. Cuanto más grande es la molécula, mayor es su radio de giro. | Y **a igual masa, una molécula alargada o desplegada tiene un radio de giro mayor**, porque tiene átomos más lejos del centro. Así se ve por SAXS que una proteína se ha desnaturalizado."),
], pdb="1LYZ", graficas=False, pasos={"despliega": 4, "dmax": None}))

E.append(tres("galeria", "Misma masa, tamaño muy distinto", "2.2 La distancia máxima (Dmax)", [
    B("El segundo número es la Dmax, la distancia máxima. | Es la mayor distancia entre dos átomos de la molécula: la longitud de punta a punta. La ves como una línea azul."),
    B("Compara la lisozima, ciento veintinueve residuos, con la calmodulina, ciento cuarenta y cuatro. Casi la misma masa."),
    B("Pero la calmodulina, con su forma de pesa, tiene un radio de giro y una Dmax mucho mayores. | **El SAXS no solo pesa la proteína: dice cómo está repartida esa masa.**"),
    B("Y comparando los dos números sacas la forma. En una esfera maciza, la Dmax es unas dos coma seis veces el radio de giro. | Si el cociente anda entre dos coma seis y tres, es globular. Si es mucho mayor, es alargada, tiene varios dominios o está desordenada."),
    B("Y un truco de examen: si el radio de giro cambia al añadir algo, un ligando, un ion o un desnaturalizante, **la proteína ha cambiado de tamaño o de forma.**"),
], mols=[{"mol": "1LYZ", "nombre": "Lisozima", "rgEn": 0, "dmaxEn": 0, "aparece": 0}, {"mol": "1CLL", "nombre": "Calmodulina", "aparece": 1, "rgEn": 2, "dmaxEn": 2}],
    info=[{"beat": 3, "html": "Esfera: Dmax ≈ 2,6·RG · Globular: Dmax/RG ≈ 2,6–3 · Mucho mayor → alargada o desordenada"}]))

# ============================ 3. FÍSICA ============================
E.append(seccion("3", "Un poco de física: la dispersión y q", "Sin miedo: solo lo que necesitas · ha caído en examen",
                 "Ahora, un poquito de física. Tranquilo, que solo vamos a ver lo justo para poder leer las gráficas."))

E.append(tres("saxs_montaje", "Qué se mide: hacia dónde se desvían los rayos X", "3.1 Qué se mide", [
    B("Cuando los rayos X atraviesan la disolución, ¿qué les pasa? | Casi todos pasan rectos, sin tocar nada."),
    B("Aquí tienes el haz, que viene de un sincrotrón, y el capilar con la proteína."),
    B("Unos pocos rayos chocan con los electrones de la proteína y salen desviados un ángulo pequeño, que llamamos dos theta. | Y **sin perder energía**, es decir, con la misma longitud de onda. Eso es dispersión elástica. El SAXS es dispersión elástica."),
    B("Lo que mide el SAXS es cuánta intensidad sale a cada ángulo. | ¿Y por qué sirve? Piensa en una linterna: un objeto grande desvía la luz poco, muy cerca del centro; uno pequeño la desvía más, hacia fuera. | **El tamaño de la molécula se lee en cómo cae la intensidad al alejarse del centro.**"),
    B("Cada anillo del detector corresponde a un ángulo, y por tanto a un valor de q. Ahora vemos qué es q."),
    B("Se promedia cada anillo y sale la curva: intensidad frente a q."),
    B("Y quédate con el mapa de la curva: a q bajo se ve el tamaño; en la zona media, la forma; y a q alto, los detalles, que casi no se ven porque hay muy poca señal."),
]))

E.append(board("El eje x de todas las gráficas: q", [
    ("q = {{4π · sen θ||λ}}     (Å⁻¹ o nm⁻¹; 1 Å⁻¹ = 10 nm⁻¹)", "En vez del ángulo, en SAXS se usa siempre q, que mezcla el ángulo y la longitud de onda: cuatro pi por el seno de theta, entre lambda. | ¿Por qué no el ángulo sin más? Porque así, experimentos hechos con distinta longitud de onda caen en la misma escala y se pueden comparar."),
    (PEQ("q también se llama S o s (transferencia de momento) · ¡mira las unidades!"), "Ojo con la notación. En muchos papers no la llaman q, sino S o s. Es lo mismo. | Y mira siempre las unidades: ångström a la menos uno o nanómetro a la menos uno. Un radio de giro sacado con q en nanómetros sale en nanómetros."),
    ("Lo más importante:  d ≈ {{2π||q}}    → q pequeño = distancias grandes", "Y ahora lo más importante del apartado. | **q funciona al revés que las distancias.** Una zona de la curva con un valor de q informa de distancias de unos dos pi entre q."),
    ("q = 0,05 Å⁻¹  →  d ≈ {{2π||0,05}} = 125 Å   (la proteína entera)", "Hagamos la cuenta. q igual a cero coma cero cinco: dos pi entre cero coma cero cinco, unos ciento veinticinco ångströms. Eso es el tamaño de una proteína entera."),
    ("q = 0,5 Å⁻¹  →  d ≈ {{2π||0,5}} ≈ 12 Å   (detalles internos)", "Y q igual a cero coma cinco: unos doce ångströms. Eso ya son detalles internos, como una hélice."),
    (RES("Para ver proteínas (decenas de Å) hacen falta ángulos MUY pequeños → «bajo ángulo»"), "Por eso, para ver proteínas, que miden decenas de ångströms, hacen falta ángulos muy pequeños. | De ahí viene el nombre: dispersión de rayos X a bajo ángulo."),
], "3.2 y 3.3 El vector q"))

E.append({"tipo": "comparacion", "titulo": "Quién dispersa: los electrones (el contraste)", "apartado": "3.4 Quién dispersa: los electrones",
          "izq": {"titulo": "Los rayos X los dispersan los electrones", "items": ["Más electrones (mayor **Z**) → más dispersión", "Depende de la composición, el tamaño, la forma, la flexibilidad y λ", "La intensidad cae de forma monótona al subir q"]},
          "der": {"titulo": "Lo que cuenta es el contraste", "items": ["El agua también tiene electrones", "Se ve la **diferencia** de densidad electrónica proteína − agua", "Proteína: un poco más densa que el agua", "ADN y ARN: mucho más (fosfatos, P con Z = 15) → se ven muy bien (P3)"]},
          "beats": [B("¿Y quién desvía los rayos X? | Los electrones. Cuantos más electrones tiene un átomo, más dispersa.", muestra="izq"),
                    B("Pero hay un detalle importante: el agua también tiene electrones. | Así que **la proteína solo se ve por la diferencia entre su densidad electrónica y la del agua.** Eso es el contraste.", muestra="der"),
                    B("La proteína tiene algo más de electrones por volumen que el agua. Los ácidos nucleicos, muchos más, por sus fosfatos. | Por eso el ADN y el ARN se ven muy bien por SAXS. Te lo preguntarán en el ejercicio tres.")]})

# ============================ 4. EL EXPERIMENTO ============================
E.append(seccion("4", "El experimento", "Cómo se mide y qué hay que controlar · ha caído en examen",
                 "Vamos ahora al experimento: cómo se mide de verdad, y qué hay que controlar para fiarse de la curva."))

E.append(tres("saxs_montaje", "Cómo se mide un SAXS", "4.1 Cómo se mide", [
    B("El montaje, paso a paso."),
    B("Un haz de rayos X monocromático, de longitud de onda de un ångström, normalmente de un sincrotrón, atraviesa un capilar con la proteína en disolución."),
    B("Casi todo el haz pasa recto y se para en una pieza que se llama beam stop. Si no, quemaría el detector. | Una pequeña parte se dispersa a ángulos pequeños."),
    B("Esos rayos llegan a un detector en dos dimensiones, y forman anillos concéntricos."),
    B("¿Por qué anillos, y no puntos como en un cristal? | Porque las moléculas giran al azar, así que la dispersión es igual en todas las direcciones alrededor del haz. **Cada anillo es un ángulo, es decir, un valor de q.**"),
    B("Se promedia cada anillo, y queda el perfil de SAXS: I de q. Como la intensidad cae miles de veces, el eje y va en escala logarítmica."),
    B("Esto es exactamente lo que preguntaron en enero de 2025: qué técnica es, y qué hay en cada eje. | Abscisa, q, cuatro pi seno de theta entre lambda. Ordenada, la intensidad dispersada, en logaritmo."),
]))

E.append(tres("galeria", "Restar el tampón", "4.2 Restar el tampón", [
    B("Ahora, un problema. | El agua y las sales del tampón también dispersan los rayos X. ¿Cómo separo la señal de la proteína?"),
    B("Primero mido la muestra: proteína más tampón. Es la curva negra."),
    B("Luego mido el tampón solo, en el mismo capilar. La roja. | Fíjate: las dos son casi iguales. La proteína es solo una pequeña parte de los electrones del capilar."),
    B("Y resto. Lo que queda, la azul, es la curva de la proteína. | Pero mira qué pasa a q alto: como la proteína apenas dispersa ahí, **la diferencia entre dos curvas casi iguales es casi todo ruido.**"),
    B("Por eso **el tampón tiene que ser idéntico**: lo ideal es el de la última diálisis o el de la columna. Cualquier diferencia se queda como un error en la curva."),
], mols=[{"mol": "1LYZ", "nombre": "Proteína (en su tampón)", "curvas": [1, 2, 3]}],
    grafica={"modo": "resta", "titulo": "Muestra − tampón = proteína", "aparece": 1}))

E.append(board("La ecuación que une la curva con la estructura", [
    ("I(q) = 4π ∫₀^{Dmax} P(r) · {{sen(q·r)||q·r}} dr", "Esta ecuación sale en tus apuntes. No hay que saber usarla, solo entender lo que dice."),
    ("P(r) = cuántas parejas de átomos hay a cada distancia r", "P de r es cuántas parejas de átomos hay a cada distancia dentro de la molécula. Lo veremos en el apartado ocho."),
    (RES("La curva I(q) es la suma de TODAS las distancias de dentro de la molécula"), "Así que la idea es: **la curva I de q es la suma de todas las distancias que hay dentro de la molécula**, pesadas por cuántas veces aparece cada una. | Por eso la curva lleva dentro el tamaño y la forma."),
], "4.2 La ecuación"))

E.append(tres("galeria", "La calidad de la muestra es clave", "4.3 La calidad de la muestra", [
    B("Y ahora entenderás por qué la muestra tiene que ser tan pura. | La intensidad que dispersa una partícula crece con el cuadrado de su masa."),
    B("Aquí tienes lisozima suelta, y a la derecha un agregado: cuarenta lisozimas pegadas."),
    B("Mira la curva. Con solo un uno por ciento de agregados, la intensidad a q bajo se dispara. | **Un agregado pesa tanto que domina toda la curva a q bajo.** Y el radio de giro y la masa que saques serán falsos."),
    B("Por eso, la muestra tiene que ser monodispersa, una sola especie. Se comprueba antes con exclusión molecular y DLS, del tema dos."),
    B("Y muchos sincrotrones hacen SEC-SAXS: la muestra pasa por una columna justo antes del haz, se mide una curva cada pocos segundos, y **solo se usan las del centro del pico, donde el radio de giro es constante.** Lo verás en los ejercicios cuatro y siete."),
], mols=[{"mol": "1LYZ", "nombre": "Lisozima suelta", "curva": 2, "etqCurva": "solo lisozima", "posEt": .7},
         {"mol": "1LYZ", "nombre": "Agregado (40 lisozimas)", "tipo": "agregado", "n": 40, "aparece": 1, "color": "#ff7a6b", "curva": 2, "etqCurva": "con 1 % de agregados", "colorCurva": "#c8453a", "posEt": .08,
          "mezcla_de": True}],
    grafica={"modo": "iqabs", "titulo": "I(q)/c: lisozima con y sin agregados", "aparece": 2, "qmax": .2}))

# ============================ 5. LA CURVA I(q) ============================
E.append(seccion("5", "La curva I(q): tamaño, masa y forma", "Cómo se lee el perfil · ha caído en examen",
                 "Ya sabemos de dónde sale la curva. Ahora, lo que de verdad te van a pedir: cómo leerla."))

E.append(tres("galeria", "Cada forma deja su huella en la curva", "5.1 La forma de la curva", [
    B("Estas curvas no están dibujadas a mano: están calculadas a partir de las estructuras del PDB que tienes a la izquierda. Y normalizadas, para ver solo la forma."),
    B("La lisozima, compacta, cae y hace una pequeña oscilación, un mínimo."),
    B("El trímero de la lectina RSL, también compacto y muy simétrico, cae antes, porque es más grande, y tiene oscilaciones más marcadas."),
    B("La calmodulina, alargada, cae antes todavía, y sin mínimo claro."),
    B("Y la cadena desplegada cae poco a poco, suave, sin ninguna oscilación."),
    B("Así que tres reglas para leer cualquier I de q. | Uno: **lo rápido que cae al principio dice el tamaño**: cuanto antes cae, más grande. | Dos: **las oscilaciones son de moléculas compactas**, plegadas y rígidas. Una cadena desordenada cae suave. | Y tres, el principio de la curva, I de cero, que lo vemos ahora."),
], mols=[{"mol": "1LYZ", "nombre": "Lisozima", "curva": 1, "etqCurva": "lisozima"}, {"mol": "2BT9", "nombre": "Trímero RSL", "curva": 2, "aparece": 2, "etqCurva": "trímero"},
         {"mol": "1CLL", "nombre": "Calmodulina", "curva": 3, "aparece": 3, "etqCurva": "calmodulina"}, {"mol": "1LYZ", "tipo": "desplegada", "nombre": "Desplegada", "curva": 4, "aparece": 4, "etqCurva": "desplegada", "color": "#b9b6c8", "colorCurva": "#6b4fbb"}],
    grafica={"modo": "iq", "titulo": "I(q) normalizada (log)", "aparece": 0, "qmax": .4}))

E.append(tres("galeria", "I(0): la masa y el estado de oligomerización", "5.2 I(0): la masa", [
    B("El principio de la curva, la intensidad extrapolada a q igual a cero, se llama I de cero. | Y es proporcional a la concentración de partículas por el cuadrado de su masa."),
    B("Si la concentración la pones en miligramos por mililitro, queda algo muy fácil: **I de cero entre c es proporcional a la masa.**"),
    B("Mira: una subunidad de la lectina RSL, y el trímero completo, a la misma concentración en miligramos por mililitro."),
    B("El trímero tiene una I de cero tres veces mayor. Pesa el triple. | Además cae antes, porque es más grande, y tiene oscilaciones más marcadas, porque es muy compacto y simétrico."),
    B("¿Para qué sirve esto? Para saber el **estado de oligomerización**. Si tu proteína pasa de monómero a trímero, I de cero entre c se multiplica por tres. | Para la masa absoluta hay que calibrar con agua o con una proteína patrón, como la BSA o la lisozima."),
    B("Y en enero de 2025 lo preguntaron así: con mucho cucurbiturilo, la curva de una lectina sube mucho a q bajo. **Subir a q bajo es partículas más grandes y más pesadas.** Lo resolvemos al final."),
], mols=[{"mol": "2BT9", "cadenas": [0], "nombre": "1 subunidad", "curva": 2, "etqCurva": "subunidad", "color": "#2fa69a", "colorCurva": "#2f8f5b"},
         {"mol": "2BT9", "nombre": "Trímero", "curva": 3, "aparece": 2, "etqCurva": "trímero ×3", "colorCurva": "#e0761a"}],
    grafica={"modo": "iqabs", "titulo": "I(q)/c a la misma concentración (mg/mL)", "aparece": 2, "qmax": .4}))

# ============================ 6. GUINIER ============================
E.append(seccion("6", "La gráfica de Guinier: RG, I(0) y agregados", "El primer control de calidad · ha caído en examen",
                 "Vamos con la primera gráfica que se hace siempre: la de Guinier. De ella salen el radio de giro y la masa."))

E.append(board("La aproximación de Guinier", [
    ("A q muy pequeño:   I(q) = I(0) · e^{− q²·RG² / 3}", "A q muy pequeño, cualquier partícula, tenga la forma que tenga, cumple una ley sencilla: la intensidad cae como una exponencial, que lleva dentro el radio de giro."),
    ("Logaritmo neperiano a los dos lados:   ln I(q) = ln I(0) − {{RG²||3}} · q²", "Una exponencial es difícil de leer a ojo. | Así que tomamos logaritmos a los dos lados, y queda esto."),
    ("y  =  b  +  m · x      con  y = ln I,  x = q²", "¿Lo ves? Es la ecuación de una recta. | Si represento logaritmo de I frente a q al cuadrado, me sale una recta: esa es la gráfica de Guinier."),
    (RES("pendiente = − RG²/3   →   RG = √(−3 · pendiente)"), "De la pendiente sale el radio de giro: **la pendiente es menos radio de giro al cuadrado entre tres.** Despejando: radio de giro igual a la raíz de menos tres por la pendiente."),
    (RES("corte con el eje (q = 0) = ln I(0)   →   la masa"), "Y del corte con el eje, el logaritmo de I de cero, que da la masa."),
    (PEQ("Solo vale a q pequeño:  q · RG < 1,3"), "Pero ojo: **solo vale a q pequeño, donde q por radio de giro es menor que uno coma tres.** Fuera de ahí, el radio de giro que sale no es fiable. Esto cae en el ejercicio seis."),
], "6.1 La aproximación de Guinier"))

E.append(tres("galeria", "Gráfica de Guinier de la lisozima real", "6.1 La aproximación de Guinier", [
    B("Vamos a hacerlo con la lisozima real. Calculo su curva y la represento como logaritmo de I frente a q al cuadrado."),
    B("Fíjate: una recta casi perfecta. Es lo que da una buena muestra."),
    B("Saco dos puntos de la recta. En q al cuadrado cero coma cero cero cero cuatro, el logaritmo vale menos cero coma cero tres. En cero coma cero cero seis cuatro, vale menos cero coma cuarenta y cinco."),
    B("La línea verde marca el límite: q por radio de giro igual a uno coma tres. Nuestros puntos están dentro, así que podemos fiarnos."),
], mols=[{"mol": "1LYZ", "nombre": "Lisozima", "curva": 0}],
    grafica={"modo": "guinier", "titulo": "Guinier: ln I frente a q²", "aparece": 0, "qmax": .095,
             "marcas": [{"beat": 2, "punto": [0.0004, -0.028], "texto": "(0,0004; −0,03)", "color": "#c8453a"}, {"beat": 2, "punto": [0.0064, -0.449], "texto": "(0,0064; −0,45)", "color": "#c8453a", "ancla": "end", "tx": 0.0062, "ty": -0.42},
                        {"beat": 3, "x": 0.009, "texto": "q·RG = 1,3", "color": "#2f8f5b", "ty": 0.15, "ancla": "end", "tx": 0.0088}]}))

E.append(board("Sacar el RG de la pendiente (paso a paso)", [
    ("pendiente = {{Δ ln I||Δ q²}} = {{−0,449 − (−0,028)||0,0064 − 0,0004}} = {{−0,421||0,0060}}", "Ahora la cuenta. La pendiente es lo que sube el logaritmo entre lo que avanza q al cuadrado. Menos cero coma cuarenta y cinco menos menos cero coma cero tres, entre cero coma cero cero seis cuatro menos cero coma cero cero cero cuatro."),
    ("pendiente = −70 Å²", "Sale una pendiente de menos setenta ångströms al cuadrado."),
    ("RG = √(−3 · pendiente) = √(−3 · (−70)) = √210", "Radio de giro: raíz de menos tres por menos setenta. Raíz de doscientos diez."),
    (RES("RG ≈ 14,5 Å"), "Unos catorce coma cinco ångströms. | Justo el tamaño de la lisozima que vimos antes. **Así se saca el radio de giro en el examen.**"),
    ("Comprobación: q_máx · RG = 0,08 · 14,5 = 1,16 < 1,3 ✓", "Y siempre la comprobación: el último q que he usado, cero coma cero ocho, por catorce coma cinco, da uno coma dieciséis. Menor que uno coma tres. Bien."),
], "6.1 La cuenta"))

E.append(tres("galeria", "Lo que dice la forma de la gráfica de Guinier", "6.2 Lo que dice la forma", [
    B("Y ahora lo más útil: **la gráfica de Guinier es el primer control de calidad de un SAXS.** Porque su forma te dice el estado de la muestra."),
    B("Si es una recta en toda la zona, la muestra es monodispersa, está bien, y te puedes fiar del radio de giro."),
    B("Si se curva hacia arriba a q bajo, es decir, sube a la izquierda, hay agregados. Pesan tanto que dominan la señal a q bajo, y el radio de giro sale falso, demasiado grande."),
    B("Y si se curva hacia abajo a q bajo, es repulsión entre moléculas: la muestra está demasiado concentrada o con poca sal, y las moléculas se mantienen separadas. | Hay que diluir o añadir sal. Y el radio de giro sale falso, demasiado pequeño."),
    B("Resumen: **recta, bien; hacia arriba, agregados; hacia abajo, repulsión.** | En enero de 2025, la curva verde de la lectina subía mucho a q bajo, como una albúmina agregada. Pero no era basura: era un ensamblaje controlado por el cucurbiturilo."),
], mols=[{"mol": "1LYZ", "nombre": "Sueltas", "curva": 1, "etqCurva": "recta: bien", "colorCurva": "#2b2b3a"},
         {"mol": "1LYZ", "tipo": "agregado", "n": 40, "nombre": "Agregados", "aparece": 2, "color": "#ff7a6b", "curva": 2, "etqCurva": "agregados ↑", "colorCurva": "#c8453a", "mezcla_de": True},
         {"mol": "1LYZ", "nombre": "Repulsión", "tipo": "repulsion", "aparece": 3, "color": "#4fb0ff", "curva": 3, "etqCurva": "repulsión ↓", "colorCurva": "#2f6fb8"}],
    grafica={"modo": "guinier", "titulo": "Guinier: tres muestras de lisozima", "aparece": 0, "qmax": .095}))

# ============================ 7. KRATKY ============================
E.append(seccion("7", "La gráfica de Kratky: ¿plegada o desordenada?", "La que mejor responde a «¿está plegada?» · no ha caído",
                 "Siguiente gráfica: la de Kratky. Todavía no ha caído en examen, pero es la que mejor responde a la pregunta de si una proteína está plegada. Y sale en todos los papers."))

E.append(tres("galeria", "Kratky: q²·I frente a q", "7.1 Qué se representa", [
    B("En la gráfica de Kratky se representa q al cuadrado por I, frente a q. | ¿Para qué multiplicar por q al cuadrado? Para amplificar la zona media de la curva, que es donde está la forma."),
    B("Una proteína plegada y globular, como la lisozima, sube, hace una campana, y vuelve a bajar hacia cero. | ¿Por qué baja? Porque una partícula compacta tiene una superficie definida, y su intensidad cae muy deprisa."),
    B("La calmodulina, con dos dominios unidos por una hélice, tiene dos jorobas."),
    B("Y la cadena desplegada sube… y se queda en una meseta. No vuelve a bajar. Una cadena flexible cae mucho más despacio."),
    B("Así que la regla es: **campana que baja, plegada. Meseta que no baja, desordenada.** | Y ojo, que es fácil confundirse: la que sube sin parar es la desplegada, no la compacta."),
], mols=[{"mol": "1LYZ", "nombre": "Lisozima", "curva": 1, "etqCurva": "campana"}, {"mol": "1CLL", "nombre": "Calmodulina", "curva": 2, "aparece": 2, "etqCurva": "dos jorobas", "posEt": .5},
         {"mol": "1LYZ", "tipo": "desplegada", "nombre": "Desplegada", "curva": 3, "aparece": 3, "etqCurva": "meseta", "color": "#b9b6c8", "colorCurva": "#6b4fbb", "posEt": .8}],
    grafica={"modo": "kratky", "titulo": "Kratky: q²·I(q)", "aparece": 0, "qmax": .4, "ymax": .0068}))

E.append(tres("galeria", "El Kratky adimensional: una referencia fija", "7.2 El Kratky adimensional", [
    B("Para comparar proteínas de tamaños distintos, se normaliza: se representa q por radio de giro, al cuadrado, por I entre I de cero, frente a q por radio de giro. Es el Kratky adimensional."),
    B("Su gran ventaja es que tiene una referencia fija. | **Una proteína globular y compacta tiene el máximo en raíz de tres, uno coma setenta y tres, con una altura de uno coma uno.** Aquí lo tienes marcado."),
    B("Si el máximo está ahí y la curva cae hacia cero, globular. | Si el máximo se va a la derecha y más alto, alargada o con varios dominios."),
    B("Y si no hay máximo, meseta o subida, desordenada. | Esta gráfica sale en los ejercicios uno, dos, tres y siete, así que quédate con ese punto: **raíz de tres, uno coma uno.**"),
    B("De paso, tus apuntes mencionan el volumen de Porod: a q alto, una partícula compacta cae como q a la menos cuatro, y con eso se estima la masa sin saber la concentración. Solo tienes que saber que existe."),
], mols=[{"mol": "1LYZ", "nombre": "Lisozima", "curva": 0, "etqCurva": "globular"}, {"mol": "1CLL", "nombre": "Calmodulina", "curva": 2, "aparece": 2, "etqCurva": "alargada", "posEt": .45},
         {"mol": "1LYZ", "tipo": "desplegada", "nombre": "Desplegada", "curva": 3, "aparece": 3, "etqCurva": "desordenada", "color": "#b9b6c8", "colorCurva": "#6b4fbb", "posEt": .85}],
    grafica={"modo": "kadim", "titulo": "Kratky adimensional", "aparece": 0, "xmax": 8,
             "marcas": [{"beat": 1, "punto": [1.732, 1.104], "texto": "(√3 ; 1,1) globular", "color": "#c8453a"}, {"beat": 1, "x": 1.732, "color": "#c8453a"}]}))

# ============================ 8. P(r) ============================
E.append(seccion("8", "La función de distribución de distancias P(r)", "Dmax y la forma · no ha caído",
                 "La última gráfica: P de r. Es la más intuitiva de todas, ya verás."))

E.append(tres("galeria", "Qué es P(r): un histograma de distancias", "8.1 Qué es P(r)", [
    B("Imagina que mides todas las distancias entre todas las parejas de átomos de la molécula. | Cada línea blanca es una pareja."),
    B("Y con todas esas distancias haces un histograma: en el eje x la distancia, y en el eje y cuántas parejas hay a esa distancia. | Eso es P de r."),
    B("En la práctica no se miden átomos: se calcula a partir de la curva I de q, con una transformada de Fourier inversa. Lo hace un programa, el GNOM."),
    B("¿Qué se lee en ella? | Primero, **la Dmax es donde P de r vuelve a cero**: no hay ninguna pareja más alejada. | Y el radio de giro también sale de P de r, y **tiene que coincidir con el de Guinier.** Si no coinciden, algo va mal: agregados o mala resta del tampón."),
], mols=[{"mol": "1LYZ", "nombre": "Lisozima", "curva": 1, "dmaxEn": 3}],
    grafica={"modo": "pr", "titulo": "P(r) de la lisozima", "aparece": 1, "rmax": 60, "pares": 0, "trazo": 4,
             "marcas": [{"beat": 3, "x": 44, "texto": "Dmax ≈ 44 Å", "color": "#2f6fb8", "ancla": "end", "ty": 1.05}]}))

E.append(tres("galeria", "La forma de P(r) dice la forma de la molécula", "8.2 Cómo se lee la forma de P(r)", [
    B("Y lo mejor: la forma de P de r te dice la forma de la molécula."),
    B("La lisozima, globular, da una campana casi simétrica."),
    B("La calmodulina, dos jorobas: las distancias dentro de cada dominio y las distancias entre los dos dominios. Y una Dmax mucho mayor."),
    B("La cadena desplegada, un pico a r pequeño y una cola larguísima."),
    B("Resumen: **campana simétrica, globular. Pico a r pequeño y cola larga, alargada o desordenada. Dos jorobas, varios dominios.** | Y un detalle: en un bastón, el pico está a r pequeño, que es el grosor, y la cola llega hasta la Dmax, que es la longitud."),
], mols=[{"mol": "1LYZ", "nombre": "Lisozima", "curva": 1, "etqCurva": "campana", "posEt": .12}, {"mol": "1CLL", "nombre": "Calmodulina", "curva": 2, "aparece": 2, "etqCurva": "dos jorobas", "posEt": .3},
         {"mol": "1LYZ", "tipo": "desplegada", "nombre": "Desplegada", "curva": 3, "aparece": 3, "etqCurva": "cola larga", "color": "#b9b6c8", "colorCurva": "#6b4fbb", "posEt": .5}],
    grafica={"modo": "pr", "titulo": "P(r) normalizada", "aparece": 0, "rmax": 120}))

# ============================ 9. MODELAR ============================
E.append(seccion("9", "Modelar la molécula a partir de la curva", "Ajuste a estructuras y modelos ab initio · no ha caído",
                 "Y ya lo último de teoría: cómo pasar de la curva a una imagen de la molécula. Hay dos caminos."))

E.append(tres("galeria", "¿Cuadra la estructura con la disolución? El χ²", "9.1 Ajuste de coordenadas", [
    B("Primer camino. Si tengo una estructura atómica, de rayos X, de RMN o de AlphaFold, un programa, el CRYSOL, calcula la curva que daría esa estructura, y la compara con la experimental."),
    B("El ejemplo de tus apuntes: la proteína de unión a maltosa, la MBP. Cerrada, con maltosa, y abierta, sin ella. | El radio de giro solo cambia un ångström, pero vamos a ver que la curva lo detecta."),
    B("La calidad del ajuste se mide con el chi cuadrado. **Chi cuadrado cerca de uno: la estructura reproduce los datos**, la molécula en disolución es como la estructura."),
    B("**Chi cuadrado mucho mayor que uno: no cuadra.** La molécula en disolución tiene otra conformación, otro estado de oligomerización o partes flexibles."),
    B("Además se miran los residuos, la diferencia entre el dato y el modelo. Tienen que repartirse al azar alrededor de cero. Si forman ondas, el modelo falla. | En enero de 2025, la curva celeste era justo esto: el perfil calculado a partir del trímero del cristal."),
], mols=[{"mol": "1ANF", "nombre": "MBP cerrada (con maltosa)", "curva": 2, "etqCurva": "modelo cerrado: χ² ≈ 1", "colorCurva": "#2f8f5b"},
         {"mol": "1OMP", "nombre": "MBP abierta", "curva": 3, "aparece": 1, "etqCurva": "modelo abierto: χ² ≫ 1", "colorCurva": "#c8453a", "ref": True, "posEt": .6}],
    grafica={"modo": "iq", "titulo": "Datos de la MBP con maltosa y dos modelos", "aparece": 2, "qmax": .3}))

E.append(tres("ab_initio", "Modelado ab initio: la envoltura de bolitas", "9.3 Modelado ab initio", [
    B("Segundo camino: si no hay estructura, se construye un modelo desde cero, ab initio. | Los programas como DAMMIF, DAMMIN o GASBOR empiezan con un volumen lleno de bolitas."),
    B("Y las van quitando y poniendo al azar, muchas veces, hasta que la curva calculada de las bolitas reproduce la experimental. El chi cuadrado va bajando."),
    B("Se repite muchas veces y se promedian los modelos. | El resultado es una envoltura: la silueta de la molécula a baja resolución, de diez a veinte ångströms."),
    B("Si luego tienes la estructura atómica, puedes ver si encaja dentro. Aquí encaja la MBP."),
    B("Pero cuidado: **un modelo ab initio es solo una forma posible.** Varias formas distintas pueden dar la misma curva. | Y si la proteína es flexible, una sola forma no tiene sentido: se usan conjuntos de muchas conformaciones, el método EOM."),
], mol="1ANF", lleno=0, converge=1, estructura=3))

E.append({"tipo": "lista", "titulo": "Complejos y cambios de conformación", "apartado": "9.2 Modelos de complejos",
          "items": ["Se colocan las estructuras de dos proteínas en distintas posiciones y se busca la que mejor reproduce la curva del **complejo**",
                    "Reloj circadiano de cianobacterias: **KaiC** (anillo hexamérico) + **KaiA** encajadas en la envoltura (χ² = 1,0)",
                    "DNA-PKcs al fosforilarse: la envoltura cambia y la cavidad de la quinasa se mueve"],
          "beats": [B("Con el ajuste de coordenadas también se construyen complejos: colocas las dos proteínas en distintas posiciones, y te quedas con la que mejor reproduce la curva del complejo.", muestra=0),
                    B("Es lo que se hizo con el reloj circadiano de las cianobacterias: la KaiC, un anillo de seis, y la KaiA encajan en la envoltura del SAXS, y se ve dónde se une la KaiA.", muestra=1),
                    B("Y también se ven cambios de conformación, como el de la DNA-PKcs al fosforilarse: la envoltura cambia y la cavidad de la quinasa se mueve.", muestra=2)]})

# ============================ 10. RESUMEN ============================
E.append(seccion("10", "Resumen: cómo leer una figura de SAXS", "Base para el examen",
                 "Vamos a recoger todo en una receta para el examen."))

E.append({"tipo": "tabla", "titulo": "Lo que te da cada gráfica", "apartado": "10.1 Lo que te da cada gráfica",
          "columnas": ["Gráfica", "Ejes", "Qué te dice"],
          "filas": [["Perfil I(q)", "I (log) frente a q", "Tamaño (lo rápido que cae), **masa** (I(0)), **forma** (oscilaciones), agregados (sube a q bajo)"],
                    ["Guinier", "ln I frente a q²", "**RG** (pendiente = −RG²/3) e I(0); recta = bien · arriba = agregados · abajo = repulsión"],
                    ["Kratky", "q²·I frente a q", "**Plegada** (campana que baja) o **desordenada** (meseta)"],
                    ["P(r)", "P(r) frente a r", "**Dmax** (vuelve a cero) · simétrica = globular · cola = alargada · jorobas = dominios"],
                    ["Ajuste a modelo", "I exp. y calculada", "¿Cuadra la estructura con la disolución? **χ² ≈ 1 sí, χ² ≫ 1 no**"]],
          "beats": [B("Cada gráfica responde a una pregunta. El perfil I de q: tamaño, masa, forma, y si hay agregados.", muestra=0),
                    B("Guinier: el radio de giro y la calidad de la muestra.", muestra=1), B("Kratky: si está plegada.", muestra=2),
                    B("P de r: la Dmax y la forma.", muestra=3), B("Y el ajuste a un modelo: si la estructura es la de la disolución.", muestra=4)]})

E.append({"tipo": "pasos", "titulo": "La receta para el examen", "apartado": "10.2 La receta para el examen",
          "pasos": [{"titulo": "Qué técnica", "texto": "SAXS: dispersión **elástica** de rayos X por una disolución, a ángulos pequeños. Se resta el tampón."},
                    {"titulo": "Los ejes", "texto": "x: q = 4π·sen θ/λ (q pequeño = distancias grandes) · y: I(q), en log"},
                    {"titulo": "Qué información da", "texto": "RG, Dmax, masa (I(0)), forma, plegamiento, agregados, χ². Baja resolución (> 1 nm)"},
                    {"titulo": "Interpretar", "texto": "¿Sube a q bajo? → más grande. ¿Pierde oscilaciones / meseta? → se despliega. ¿Cuadra con el modelo?"},
                    {"titulo": "Consistencia", "texto": "RG y oligómero con SEC, SEC-MALS y DLS (T2); plegamiento con CD (T3) y RMN (T7)"}],
          "beats": [B("Paso uno: qué técnica es. SAXS, dispersión elástica de rayos X a ángulos pequeños, restando el tampón.", muestra=0),
                    B("Paso dos: los ejes. q, cuatro pi seno de theta entre lambda, y la intensidad en logaritmo.", muestra=1),
                    B("Paso tres: qué información da. Y di siempre que es de baja resolución.", muestra=2),
                    B("Paso cuatro, interpretar. **Compara siempre a q bajo, para el tamaño y la masa, y en la zona media, para la forma.**", muestra=3),
                    B("Y paso cinco: que cuadre con las otras técnicas. | Un apunte: el DLS también mide tamaño, pero el radio hidrodinámico. Para una esfera compacta, el radio de giro entre el hidrodinámico es cero coma setenta y siete.", muestra=4)]})

E.append({"tipo": "tabla", "titulo": "Qué verás según cómo esté la proteína", "apartado": "10.3 Qué verás según cómo esté la proteína",
          "columnas": ["Caso", "I(q) y Guinier", "Kratky", "P(r)"],
          "filas": [["1 · Globular y compacta", "Oscilación · Guinier recto", "Campana que baja", "Campana simétrica"],
                    ["2 · Oligómero (trímero)", "**I(0)/c × 3** · cae antes (RG mayor)", "Campana", "Dmax mayor"],
                    ["3 · Con agregados", "**Sube a q bajo** · Guinier curvado ↑ · RG falso", "Casi igual", "—"],
                    ["4 · Desplegada", "Misma I(0), sin oscilaciones, RG mucho mayor", "**Meseta**", "Pico a r pequeño, cola larguísima"],
                    ["5 · Alargada, dos dominios", "RG mayor que una globular de su masa", "Dos máximos", "**Dos jorobas**, Dmax grande"]],
          "beats": [B("Y así se ve cada caso en las cuatro gráficas a la vez. Globular: oscilación, Guinier recto, campana, y P de r simétrica.", muestra=0),
                    B("Oligómero: I de cero entre c multiplicada, y todo más grande.", muestra=1),
                    B("Con agregados: sube a q bajo y el Guinier se curva hacia arriba. El resto casi no cambia.", muestra=2),
                    B("Desplegada: misma masa, pero sin oscilaciones, radio de giro enorme, meseta en el Kratky y cola larga en la P de r.", muestra=3),
                    B("Y alargada con dos dominios: dos máximos en el Kratky y dos jorobas en la P de r.", muestra=4)]})

E.append({"tipo": "comparacion", "titulo": "Cómo te lo preguntan y los dos controles", "apartado": "10.4 Controles",
          "izq": {"titulo": "Cómo te lo pueden preguntar", "items": ["«Explique la técnica y los ejes» → receta 1–3", "«¿Qué le pasa con el ligando?» → ¿sube a q bajo? ¿pierde oscilaciones?", "«¿Está la muestra bien?» → Guinier", "«¿Está plegada?» → Kratky · «¿Qué forma?» → P(r)", "«¿Monómero u oligómero?» → I(0)/c y SEC-MALS"]},
          "der": {"titulo": "Los dos controles", "items": ["**1 · Restar el tampón** (el mismo exacto): se nota sobre todo a q alto", "**2 · Mirar el Guinier** antes de dar ningún número: recta = bien; hacia arriba = agregados; hacia abajo = repulsión"]},
          "beats": [B("Y así te lo pueden preguntar. Cada pregunta tiene su gráfica: la muestra, Guinier; plegada, Kratky; la forma, P de r; y el oligómero, I de cero entre c.", muestra="izq"),
                    B("Y si te piden controles, bastan dos: **restar el tampón**, exactamente el mismo, y **mirar el Guinier** antes de dar ningún número.", muestra="der")]})

# ============================ 11. EX-1 ENERO 2025 ============================
E.append(seccion("11", "Examen de enero de 2025 resuelto", "La lectina RSL y el cucurbiturilo Q7",
                 "Y ahora, a practicar. Empezamos con la pregunta de SAXS que cayó en enero de 2025. Lo hacemos como lo harías tú en el examen."))

E.append(fig("EX-1 · El enunciado y la figura", "EX-1 · Enero 2025", "p027-029.png", [
    ("Te cuento el contexto. Los cucurbiturilos son anillos sintéticos que reconocen lisinas dimetiladas. El grupo de Crowley dimetiló la lisina treinta y cuatro de la lectina RSL, un trímero: esa forma se llama RSL asterisco.", None, ("<b>RSL*</b>: trímero con la Lys34 dimetilada → se une a Q7",)),
    ("Después hicieron un mutante, RSLex asterisco, con una lisina más, la setenta y nueve, que también se dimetila. | Así que cada subunidad tiene dos sitios para el Q7.", None, ("<b>RSLex*</b>: mutante N79K/T82Y → <b>dos</b> lisinas dimetiladas por subunidad", "#4fb0ff")),
    ("Y esta es la figura. Negro, sin Q7. Amarillo y verde, con cantidades crecientes de Q7. Y celeste, la curva calculada a partir de la estructura del trímero.", ([0, 0, 1, .78],), ("Negro: sin Q7 · Amarillo y verde: + Q7 · Celeste: modelo del trímero",)),
    ("Las preguntas: uno punto uno, qué técnica es, qué hay en cada eje y qué información da. | Y uno punto dos, cuál es la diferencia entre RSL asterisco y RSLex asterisco.", None, ("<b>1.1</b> Técnica, ejes e información (1 p) · <b>1.2</b> Diferencia RSL* / RSLex* (0,5 p)", "#8fd18f")),
]))

E.append(fig("EX-1 · 1.1 Cómo se lee la figura", "EX-1 · 1.1 La técnica y los ejes", "p027-029.png", [
    ("Primero, los ejes. El eje x es q, en ångström a la menos uno, de cero coma cero tres a cero coma cinco. Eso ya te dice que es un SAXS.", ([0, .55, 1, .25], [.05, .62, .9, .12]), ("Eje x: <b>q (Å⁻¹)</b>, de 0,03 a 0,5 → transferencia de momento",)),
    ("El eje y es la intensidad, en escala logarítmica. El enunciado no lo dice, pero de cinco a diez, probablemente es logaritmo neperiano de I, en unidades arbitrarias.", ([0, 0, .5, .78], [0, .02, .08, .62]), ("Eje y: <b>I(q)</b> en escala log (probablemente ln I)",)),
    ("Ahora la forma. La curva cae suave hasta un mínimo hacia cero coma dos, y luego tiene un máximo secundario entre cero coma veinticinco y cero coma tres. | ¿Y eso qué significa? Que **es una partícula compacta y simétrica**: el trímero en propulsor beta.", ([0, 0, .5, .7], [.13, .3, .25, .35]), ("Mínimo a q ≈ 0,2 y máximo hacia 0,25–0,3 → partícula <b>compacta y simétrica</b>", "#8fd18f")),
    ("Y la celeste, el modelo, se superpone a los datos negros en las dos proteínas. | **Sin Q7, RSL asterisco y RSLex asterisco son el trímero del cristal.** Es el ajuste a coordenadas del apartado nueve.", ([0, 0, 1, .7],), ("Celeste = negro → <b>en disolución son el trímero del cristal</b>", "#4fb0ff")),
]))

E.append(board("EX-1 · 1.1 Respuesta de 10", [
    ("Técnica: **SAXS**, dispersión de rayos X a bajo ángulo", "Vamos a escribir la respuesta de diez. La técnica: SAXS, dispersión de rayos X a bajo ángulo."),
    ("Haz monocromático → disolución → los electrones dispersan de forma **elástica** (cambia la dirección, no la energía) → detector 2D → anillos → se resta el tampón", "Un haz monocromático atraviesa la disolución, los electrones lo dispersan de forma elástica, cambia la dirección pero no la energía, se recoge en un detector en dos dimensiones, se promedia en anillos y se resta el tampón."),
    ("Abscisa: q = {{4π · sen θ||λ}} (Å⁻¹): q pequeño → distancias grandes (tamaño global)", "La abscisa: q, cuatro pi seno de theta entre lambda. A q pequeño, distancias grandes, el tamaño global; a q grande, detalles pequeños."),
    ("Ordenada: I(q), intensidad dispersada, en escala logarítmica", "La ordenada: la intensidad dispersada a cada q, en escala logarítmica."),
    ("Información: baja resolución (> 1 nm): RG (Guinier), Dmax (P(r)), masa (I(0)/c ∝ M), forma y flexibilidad (Kratky, P(r)), agregados y χ² frente a una estructura", "Y la información. Técnica de baja resolución, en disolución. Da el radio de giro por Guinier, la Dmax por P de r, la masa y el oligómero por I de cero, la forma y la flexibilidad por Kratky y P de r, los agregados, y, comparando con una estructura, si la del cristal es la misma que en disolución."),
    (RES("Aquí: celeste sobre negro → sin Q7, las dos son el trímero del cristal"), "Y cierras con la figura: la celeste se superpone a la negra en las dos proteínas, así que, sin Q7, las dos son el trímero del cristal."),
], "EX-1 · 1.1 Respuesta de 10"))

E.append(fig("EX-1 · 1.2 ¿Qué cambia con el Q7?", "EX-1 · 1.2 Interpretación", "p027-029.png", [
    ("Vamos con la uno punto dos. Primero RSL asterisco, a la izquierda. Con Q7, la amarilla y la verde se superponen casi del todo con la negra por debajo de q cero coma dos. Y el mínimo de cero coma dos sigue en su sitio.", ([0, 0, .5, .7], [.07, .02, .43, .62]), ("<b>RSL*</b>: con Q7 la curva casi no cambia a q bajo y medio; el mínimo sigue",)),
    ("Ahora RSLex asterisco, a la derecha. La amarilla, con poco Q7, igual que la negra. | Pero la verde, con más Q7, sube muchísimo a q bajo: de ocho coma cinco a casi diez. Y el mínimo de cero coma dos desaparece.", ([.48, 0, .52, .7], [.5, .02, .12, .35]), ("<b>RSLex*</b> + mucho Q7: la verde <b>sube mucho a q bajo</b> y pierde el mínimo", "#ff8a7a")),
    ("¿Qué significa subir a q bajo? | **Más intensidad a ángulos pequeños: partículas más grandes y más pesadas.** Aumentan I de cero y el radio de giro. Es como la albúmina agregada del apartado seis, pero aquí depende de cuánto Q7 añades.", None, ("Subir a q bajo = <b>partículas más grandes y pesadas</b> (↑ I(0), ↑ RG)", "#8fd18f")),
    ("Y un detalle fino: la verde también está algo más alta a q alto, en las dos proteínas. Eso no es forma: a q alto casi todo es fondo, y el exceso de Q7 libre sube el fondo si no se resta bien.", ([0, .2, 1, .5],), ("A q alto: fondo (Q7 libre mal restado), no es información de forma",)),
]))

E.append(tres("galeria", "EX-1 · Lo que pasa, con curvas calculadas", "EX-1 · 1.2 Interpretación", [
    B("Para entenderlo, tus apuntes lo calculan con las estructuras. A la izquierda, un trímero suelto de RSL."),
    B("A la derecha, una lámina de nueve trímeros unidos, como los que el Q7 cose en RSLex asterisco. Pesa nueve veces más."),
    B("Si el Q7 se une pero la proteína sigue siendo un trímero, la curva no cambia. Es RSL asterisco."),
    B("Pero si una parte de los trímeros se ensambla en partículas grandes, la curva sube a q bajo, y el resto queda casi igual. Es RSLex asterisco con mucho Q7. | **Justo lo que se ve en la figura del examen.**"),
], mols=[{"mol": "2BT9", "nombre": "Trímero de RSL", "curva": 2, "etqCurva": "trímero (RSL* + Q7)", "colorCurva": "#2b2b3a"},
         {"mol": "2BT9", "tipo": "lamina", "n": 9, "nombre": "Lámina de 9 trímeros", "aparece": 1, "color": "#6fdc8c", "curva": 3, "etqCurva": "+ 10 % de láminas (RSLex* + Q7)", "colorCurva": "#2f8f5b", "mezcla_de": True, "f": .10}],
    grafica={"modo": "iqabs", "titulo": "I(q)/c calculada", "aparece": 2, "qmax": .4}))

E.append(board("EX-1 · 1.2 Respuesta de 10", [
    ("**RSL***: con Q7 el perfil apenas cambia: se superpone al libre y al modelo del trímero a q bajo y medio", "La respuesta de diez. RSL asterisco: al añadir Q7, el perfil apenas cambia. Se superpone al de la proteína libre y al modelo del trímero."),
    ("→ el Q7 se une a la K34* pero NO cambia tamaño ni forma: sigue siendo un trímero (un solo sitio por subunidad: no puede unir trímeros)", "El Q7 se une a la lisina treinta y cuatro dimetilada, pero no cambia ni el tamaño ni la forma. Con un solo sitio por subunidad, no puede unir trímeros entre sí en disolución."),
    ("**RSLex***: con poco Q7 igual; con más Q7 la intensidad sube mucho a q bajo → ↑ I(0) y ↑ RG → partículas mucho mayores", "RSLex asterisco: con poco Q7 tampoco cambia, pero con más, la intensidad sube mucho a q bajo. Aumentan I de cero y el radio de giro: se forman partículas mucho mayores que el trímero."),
    ("La mutación N79K añade una 2.ª lisina dimetilable (K79*) → el Q7 hace de **puente entre trímeros** → ensamblajes dependientes de [Q7]", "¿Por qué? La mutación añade una segunda lisina dimetilable, así que cada subunidad tiene dos sitios, y el Q7 puede hacer de puente entre trímeros. Se ensamblan en disolución, según la cantidad de Q7."),
    (RES("RSL* une Q7 sin oligomerizar · RSLex* forma ensamblajes de orden superior con Q7"), "**Diferencia: RSL asterisco une Q7 sin oligomerizar; RSLex asterisco forma ensamblajes de orden superior.**"),
    (PEQ("Para confirmarlo: SEC-MALS (masa), DLS (tamaño), Guinier y P(r) (RG, Dmax, nº de trímeros)"), "Y para rematar, propón cómo confirmarlo: la masa por SEC-MALS, el tamaño por DLS, o el radio de giro y la Dmax con Guinier y P de r."),
], "EX-1 · 1.2 Respuesta de 10"))

# ============================ 12. EJERCICIOS PROPUESTOS ============================
E.append(seccion("12", "Ejercicios propuestos: papers reales", "P1 a P7, con su «respuesta de 10»",
                 "Y ahora los siete ejercicios de papers reales. Son como las preguntas de examen, pero con otras proteínas. | Vamos uno a uno, leyendo cada figura juntos."))

# ---- P1 ----
E.append(fig("P1 · VSG LiTat 1.3: ¿monómero, dímero o trímero?", "P1 · VSG LiTat 1.3", "p032-032.png", [
    ("Ejercicio uno. La VSG es la proteína que cubre al tripanosoma de la enfermedad del sueño. AlphaFold dice que podría ser dímero o trímero. | ¿Qué es en disolución? En el gel, una banda de unos cincuenta kilodalton.", None, ("VSG LiTat 1.3: monómero ≈ 50 kDa (gel). ¿Dímero o trímero?",)),
    ("Uno punto uno: la exclusión molecular, figura A. El pico grande sale a unos doscientos ochenta kilodalton, y el pequeño a unos cien. | ¿Qué es eso? Con cincuenta por subunidad, doscientos ochenta serían cinco o seis subunidades. No cuadra con nada sencillo.", ([0, 0, .5, .47], [.1, .04, .2, .38]), ("1.1 AGF: pico a ≈ 280 kDa y otro a ≈ 100 kDa → ¿5–6 subunidades?",)),
    ("¿Y por qué no fiarse? Porque la columna da una masa aparente: compara con proteínas globulares. **Una proteína alargada, flexible o glicosilada sale antes, y parece más pesada.**", None, ("La columna da masa <b>aparente</b>: alargada o glicosilada → parece más pesada", "#ff8a7a")),
    ("Uno punto dos, el SEC-MALS, figura B. Mide la masa absoluta, sin depender de la forma. Da entre ciento veinticuatro y ciento cuarenta y seis. | Con cuarenta y cinco o cincuenta por subunidad: **un trímero.** Y la columna sobrestimaba casi al doble: la proteína no es globular.", ([.48, 0, .52, .47], [.62, .02, .32, .2]), ("1.2 SEC-MALS: 124–146 kDa → <b>trímero</b> (3 × 45 ≈ 135)", "#8fd18f")),
    ("Uno punto tres, figura C: el SAXS. Intensidad en escala absoluta y logarítmica, frente a q. Tiene un mínimo hacia cero coma trece: estructura definida. | Y el recuadro es el Guinier: una recta larga. **Muestra monodispersa, sin agregados ni repulsión.** De la pendiente, el radio de giro; del corte, I de cero, que cuadra con el trímero.", ([0, .5, .53, .5], [.24, .53, .2, .25]), ("1.3 SAXS · recuadro = Guinier recto → monodispersa; RG de la pendiente",)),
    ("Uno punto cuatro, figura D, el Kratky normalizado. La BSA, gris, es la referencia globular: campana en uno coma siete que vuelve a cero. La Tau, marrón, es la referencia desordenada: sube sin parar. | La VSG, negra, está en medio: varios máximos, y no vuelve a cero. **Varios dominios, y algo flexible.**", ([.5, .5, .25, .5],), ("1.4 Kratky: BSA = globular · Tau = IDP · VSG = varios máximos, no vuelve a 0", "#4fb0ff")),
    ("Y la P de r, figura E: dos máximos, un hombro, y una cola larga hasta una Dmax de ciento sesenta y cinco. **Alargada y con varios dominios.** Por eso la columna la veía tan pesada.", ([.74, .5, .26, .5],), ("P(r): dos máximos + cola hasta Dmax ≈ 165 Å → <b>alargada</b>",)),
    ("Uno punto cinco: el trímero rígido de AlphaFold da chi cuadrado ciento sesenta y ocho. Pésimo. Pero un conjunto de conformaciones con el dominio C-terminal suelto ajusta muy bien. | ¿Qué significa? **Que ese dominio se mueve**, y un modelo rígido no reproduce el promedio de la disolución.", None, ("1.5 χ² = 168 con un modelo rígido; bien con un conjunto → <b>dominio C-terminal flexible</b>", "#8fd18f")),
], ancho=800))

# ---- P2 ----
E.append(fig("P2 · Dominio RTX: plegar una proteína desordenada con calcio", "P2 · Dominio RTX y cationes", "p034-033.png", [
    ("Ejercicio dos. Las toxinas RTX tienen dominios que dentro de la bacteria, sin calcio, están desordenados. Fuera, con calcio, se pliegan en un rollo beta que une un ion en cada vuelta.", None, ("RTX: desordenado sin Ca²⁺ → rollo β con Ca²⁺",)),
    ("Dos punto uno. En la figura C: q en nanómetros a la menos uno, en escala logarítmica, e intensidad en logaritmo. Las curvas están desplazadas para verlas. | El radio de giro se saca con Guinier, en la zona de q bajo, con q por radio de giro menor que uno coma tres.", ([0, 0, .55, 1],), ("2.1 Ejes: q (nm⁻¹, log) e I(q) (log) · RG por Guinier, q·RG < 1,3",)),
    ("Dos punto dos, figura D. Sin cationes, en Tris, el radio de giro es tres coma ocho nanómetros: desordenado. Con magnesio, igual: **el magnesio no lo pliega.**", ([.55, 0, .45, 1], [.56, .78, .42, .2]), ("Tris: RG 3,8 nm (desordenado) · Mg²⁺: igual → no pliega",)),
    ("Con calcio, ya a un milimolar, baja a dos nanómetros: **se compacta, se pliega.** | Con estroncio hace falta más: a uno se queda en tres coma uno, y a diez llega a dos coma uno. Y con bario, incluso a diez, solo baja a dos coma siete: plegado parcial.", ([.55, 0, .45, .72],), ("Ca²⁺: 2,0 nm (plegado) · Sr²⁺: 3,1 → 2,1 · Ba²⁺: 2,7 (parcial)", "#8fd18f")),
    ("Orden de eficacia: calcio, más que estroncio, más que bario, y mucho más que magnesio. | Y en la figura C se ve lo mismo: con calcio y estroncio diez milimolar aparecen oscilaciones, estructura ordenada.", None, ("Ca²⁺ > Sr²⁺ > Ba²⁺ ≫ Mg²⁺", "#4fb0ff")),
]))

E.append(fig("P2 · Kratky adimensional y P(r)", "P2 · Dominio RTX y cationes", "p034-034.png", [
    ("Dos punto tres. El Kratky adimensional. Sin cationes, en gris, la curva sube y se queda en meseta: desordenado. Con magnesio, igual.", ([0, .08, .21, .92],), ("2.3 Kratky: gris y Mg²⁺ → meseta (desordenado)",)),
    ("Con calcio y estroncio diez, campana con el máximo hacia dos y altura uno coma dos, que baja: **plegado y compacto, cerca de la referencia globular, raíz de tres y uno coma uno.** | Con bario y estroncio uno, intermedio.", ([.2, .08, .56, .92],), ("Ca²⁺ y Sr²⁺ 10 mM → campana que baja (plegado) · Ba²⁺, Sr²⁺ 1 mM → intermedio", "#8fd18f")),
    ("Y la P de r. Sin cationes y con magnesio, ancha y con cola hasta quince o dieciséis nanómetros. Con calcio y estroncio, estrecha y casi simétrica, Dmax de nueve o diez: compacta. **Las tres gráficas dicen lo mismo.**", ([.68, 0, .32, 1],), ("P(r): ancha con cola (desordenado) → estrecha y simétrica con Ca²⁺", "#4fb0ff")),
    ("Dos punto cuatro: ¿por qué el calcio? Por el tamaño. Los sitios están hechos para el calcio, ciento catorce picómetros. El estroncio es algo mayor y cabe peor. El bario, demasiado grande. Y el magnesio, demasiado pequeño y muy hidratado. **Selectividad por tamaño, con un óptimo en el calcio.**", None, ("2.4 Tamaño del ion: Mg²⁺ 86 · <b>Ca²⁺ 114</b> · Sr²⁺ 132 · Ba²⁺ 149 pm",)),
    ("Y dos punto cinco: para confirmar que es lámina beta, dicroísmo circular del tema tres. Sin cationes, mínimo a doscientos; con calcio, mínimo a doscientos dieciocho.", None, ("2.5 CD UV lejano: 200 nm (ovillo) → 218 nm (lámina β) con Ca²⁺", "#8fd18f")),
], ancho=800))

# ---- P3 ----
E.append(tres("galeria", "P3 · El G-cuádruplex 2GKU, en 3D", "P3 · G-cuádruplex", [
    B("Ejercicio tres. Los telómeros tienen repeticiones ricas en guanina. Con potasio, cuatro guaninas forman un cuarteto, y varios cuartetos se apilan: un G-cuádruplex. Este es el 2GKU real, veinticuatro nucleótidos."),
    B("Tres punto uno: ¿por qué se ve tan bien por SAXS algo tan pequeño? | Por el contraste. Los ácidos nucleicos tienen muchos fosfatos, con fósforo, zeta quince. **Son mucho más densos en electrones que las proteínas**, así que dan mucha señal."),
    B("Fíjate en sus curvas calculadas. Plegado, compacto, con su campana que baja. Y la hebra desplegada, con la meseta. | Es justo lo que vas a ver en la figura del paper."),
], mols=[{"mol": "2GKU", "nombre": "G4 plegado (K⁺)", "curva": 2, "etqCurva": "plegado", "grosor": 1.5},
         {"mol": "2GKU", "tipo": "desplegada", "conf": 40, "giro": 1.0, "sem": 3, "nombre": "Hebra desplegada (pH 11,5)", "curva": 2, "etqCurva": "desplegado", "color": "#4fb0ff", "colorCurva": "#2f6fb8", "posEt": .8, "grosor": 1.5}],
    grafica={"modo": "kadim", "titulo": "Kratky adimensional calculado", "aparece": 2, "xmax": 8,
             "marcas": [{"beat": 2, "punto": [1.732, 1.104], "texto": "(√3 ; 1,1)", "color": "#c8453a"}]}))

E.append(fig("P3 · Las tres gráficas del G4", "P3 · G-cuádruplex", "p035-035.png", [
    ("Tres punto dos. Figura A, el perfil. Con potasio, negro, y con litio, rojo, la curva es plana al principio y cae a partir de cero coma uno: partícula pequeña y compacta. | A pH once coma cinco, azul, cae antes y más despacio: más grande y desordenada.", ([0, 0, .36, 1],), ("3.2 (A) K⁺ y Li⁺: compacta · pH 11,5: más grande y desordenada",)),
    ("Figura B, el Kratky adimensional. Con potasio y litio, campana con el máximo justo en la referencia globular, raíz de tres y uno coma uno. A pH once coma cinco, meseta: desplegado.", ([.33, 0, .34, 1],), ("(B) K⁺, Li⁺: campana en (√3; 1,1) · pH 11,5: meseta", "#4fb0ff")),
    ("Figura C, la P de r. Con potasio, campana estrecha, Dmax unos cuarenta. Con litio, casi igual, algo mayor. A pH once coma cinco, ancha y con cola hasta ochenta y tres. | **Con potasio, G4 plegado. Con litio, compacto pero no un G4 estable. A pH once coma cinco, desplegado.**", ([.64, 0, .36, 1],), ("(C) K⁺: Dmax ≈ 40 · Li⁺ ≈ 45 · pH 11,5: cola hasta 83 Å", "#8fd18f")),
    ("Tres punto tres. A pH once coma cinco, la Dmax, ochenta y tres, es mayor que una hebra rígida en forma B, setenta y cinco. | ¿Cómo puede ser? Porque la hebra está extendida y es flexible: **basta con que algunas conformaciones estén muy estiradas para que la Dmax sea grande.** Se describe con un conjunto, EOM.", None, ("3.3 Dmax 83 Å > 75 Å (forma B) → hebra extendida y flexible (EOM)",)),
    ("Tres punto cuatro. Si pasan de pH once coma cinco a siete con potasio, el radio de giro baja de veinticuatro a doce coma seis. | En Guinier, la recta se va aplanando, pero I de cero no cambia, porque la masa es la misma. Y la P de r se va estrechando hacia una campana.", None, ("3.4 Guinier: pendiente menos negativa, I(0) igual · P(r): se estrecha", "#4fb0ff")),
    ("Y tres punto cinco: el dicroísmo circular en el UV cercano. El híbrido uno da un máximo hacia doscientos noventa, un hombro a doscientos sesenta y cinco y un mínimo a doscientos cuarenta.", None, ("3.5 CD UV cercano: máx. 290, hombro 265, mín. 240 nm", "#8fd18f")),
], ancho=820))

# ---- P4 ----
E.append(fig("P4 · Transtiretina: SEC-SAXS y ajuste a estructuras", "P4 · Transtiretina y fármacos", "p037-036.png", [
    ("Ejercicio cuatro. La transtiretina es un tetrámero que transporta la hormona tiroidea. Si se disocia, los monómeros forman fibras amiloides. Dos fármacos, tafamidis y tolcapona, la estabilizan.", None, ("TTR: tetrámero (4 × 14 kDa) · si se disocia → amiloide",)),
    ("Cuatro punto uno. SEC-SAXS: la muestra sale de una columna y se mide una curva cada poco. Así **se mide cada especie pura, sin agregados**, y eliges la zona buena del pico.", ([0, 0, 1, .47],), ("4.1 SEC-SAXS: cada especie pura, sin agregados",)),
    ("Mira los puntos rojos: el radio de giro es constante, veinticuatro coma tres, en todo el pico. **Una sola especie.** Si hubiera mezcla, bajaría del principio al final. | Y los cuadrados negros, el número de subunidades con I de cero y la concentración: cuatro. **Tetrámero.**", ([.25, 0, .5, .47], [.36, .15, .17, .16]), ("RG constante (24,3 Å) → una sola especie · N ≈ 4 → <b>tetrámero</b>", "#8fd18f")),
    ("Cuatro punto dos. Figuras b y c: los datos frente a cinco estructuras cristalinas, con su chi cuadrado. La mejor, uno te te a, seis coma uno; la peor, once coma seis.", ([0, .47, .5, .53],), ("4.2 CRYSOL: 1TTA χ² = 6,1 (mejor) … 3I9P 11,6 (peor)",)),
    ("¿Por qué solo se distinguen a q alto? | Porque **las cinco son el mismo tetrámero**, con el mismo tamaño y la misma forma, así que coinciden a q bajo. Solo cambian detalles pequeños, lazos y cadenas laterales, que son distancias cortas: q alto.", ([.5, .47, .5, .53],), ("Mismo tamaño y forma → iguales a q bajo; solo difieren detalles → q alto", "#4fb0ff")),
], ancho=800))

E.append(tres("galeria", "P4 · El tetrámero de transtiretina real", "P4 · Transtiretina y fármacos", [
    B("Este es el tetrámero real de la transtiretina, la estructura uno te te a, la que mejor ajustaba. Cuatro subunidades."),
    B("Su radio de giro, calculado con los carbonos alfa, sale unos veintitrés ångströms, muy cerca de los veinticuatro coma tres del SAXS. | Y si se disocia en monómeros, el radio de giro bajaría y la I de cero caería a la cuarta parte."),
], mols=[{"mol": "1TTA", "nombre": "TTR (tetrámero, 1TTA)", "rgEn": 1}]))

E.append(fig("P4 · Los fármacos en urea 8 M", "P4 · Transtiretina y fármacos", "p038-037.png", [
    ("Cuatro punto tres. Incuban la transtiretina con un solo fármaco por tetrámero, en urea ocho molar, y la pasan por SEC-SAXS.", None, ("4.3 Un fármaco por tetrámero (1:1), urea 8 M",)),
    ("Con tafamidis, figura a: en la zona gris el radio de giro se mantiene constante, unos treinta. **Sigue siendo un tetrámero**, algo expandido. Al final sube, pero ahí hay poca señal.", ([0, 0, 1, .36],), ("Tafamidis: RG ≈ 30 Å constante → sigue siendo tetrámero", "#8fd18f")),
    ("Con tolcapona, figura b: el pico es más ancho, y el radio de giro está siempre por encima de cuarenta y siete, subiendo hasta sesenta. **Se ha agregado.** | Así que, con un fármaco por tetrámero, el tafamidis protege mucho mejor.", ([0, .33, 1, .36],), ("Tolcapona: RG > 47 Å y subiendo → <b>agregada</b>", "#ff8a7a")),
    ("Y en la figura c, la flecha a q bajo: los datos suben por encima del modelo. **Hay una pequeña fracción de agregados** incluso en el pico.", ([0, .64, 1, .36],), ("Flecha a q bajo: datos > modelo → algo de agregados",)),
    ("Cuatro punto cuatro: ¿estabilizan igual? Depende. Con dos fármacos por tetrámero, los dos conservan el tetrámero. Con uno solo, solo el tafamidis. **No es consistente decir que estabilizan igual en todas las condiciones.** | Y cuatro punto cinco: la RMN, o la fluorescencia o el CD frente a la urea.", None, ("4.4 2:1 → igual · 1:1 → solo tafamidis · 4.5 RMN, SEC-MALS…", "#4fb0ff")),
], ancho=640))

# ---- P5 ----
E.append(fig("P5 · Un transportador ABC en movimiento", "P5 · Transportador ABC", "p039-038.png", [
    ("Ejercicio cinco. Un transportador ABC usa ATP para cambiar de forma: abierto hacia dentro, ocluido, y abierto hacia fuera. Lo mezclan con ATP delante del haz y miden el cambio de radio de giro en el tiempo.", None, ("IF (47,9 Å) → Occ (44,0 Å) → OF (45,4 Å)",)),
    ("Cinco punto uno. Cada radio de giro sale de un Guinier de cada curva. | ¿Y por qué un sincrotrón? Porque hay que medir cada curva en milisegundos, y solo un sincrotrón da bastantes fotones en tan poco tiempo.", None, ("5.1 RG de Guinier en cada curva · sincrotrón: curvas en ms",)),
    ("Cinco punto dos. Al añadir ATP, el radio de giro baja rápido, unos tres ångströms, en la zona rosa. Luego sube un poco y se queda en menos dos, la zona amarilla.", ([0, 0, 1, 1], [.12, .12, .16, .72]), ("Baja a ΔRG ≈ −3 Å (rosa) y se queda en −2 Å (amarillo)",)),
    ("Compara con lo teórico: de abierto hacia dentro a ocluido, menos tres coma nueve. De ocluido a abierto hacia fuera, más uno coma cuatro. En total, menos dos coma cinco. | **El mínimo es el estado ocluido, y la meseta, el abierto hacia fuera.** Se ve el ciclo en tiempo real.", ([0, 0, 1, 1], [.3, .12, .65, .72]), ("Mínimo = ocluido · meseta = abierto hacia fuera", "#8fd18f")),
    ("Cinco punto tres: ¿es fiable un cambio tan pequeño? Sí, es sistemático y mayor que el error. | Y para descartar agregación o disociación, **mira I de cero**: si se mantiene constante, la masa no cambia, y es un cambio de forma.", None, ("5.3 Control: <b>I(0) constante</b> → misma masa → cambio de conformación", "#4fb0ff")),
    ("Y cinco punto cuatro: el modelo abierto, cuarenta y siete coma nueve, es el que cuadra, porque da menos tres coma nueve. El del cristal, más cerrado, solo daría menos cero coma dos. **En disolución está más abierto que en el cristal.**", None, ("5.4 Cuadra el IF abierto (47,9 Å): en disolución, más abierto que en el cristal", "#8fd18f")),
], ancho=700))

# ---- P6 ----
E.append(fig("P6 · CD2AP: SEC-MALS", "P6 · CD2AP y la mutación K301M", "p040-039.png", [
    ("Ejercicio seis. La CD2AP es una proteína del riñón con zonas desordenadas, y la mutación K301M da síndrome nefrótico. El monómero, setenta y tres kilodalton.", None, ("CD2AP: monómero 73 kDa · K301M → síndrome nefrótico",)),
    ("Seis punto uno. En la normal, figura B, la masa no es constante a lo largo del pico: baja de seiscientos cincuenta a doscientos. **Es una mezcla de oligómeros**, de unas tres a nueve subunidades. No es una sola especie.", ([.5, 0, .5, .5],), ("6.1 WT: masa de 650 → 200 kDa en el pico → <b>mezcla de oligómeros</b>", "#ff8a7a")),
    ("En el mutante, figura B prima, la masa es casi constante, ciento cincuenta o doscientos: dímeros o trímeros, más homogéneos. **La mutación reduce la oligomerización.**", ([.5, .5, .5, .5],), ("K301M: ≈ 150–200 kDa constante → dímeros/trímeros", "#8fd18f")),
]))

E.append(fig("P6 · CD2AP: el Guinier mal hecho", "P6 · CD2AP y la mutación K301M", "p041-040.png", [
    ("Seis punto dos: calcular el radio de giro de la normal con la figura dos B. Saco dos puntos de la recta: en q al cuadrado cero coma cero doce, el logaritmo vale diez coma treinta y siete; en cero coma cero veintiocho, nueve coma setenta y seis.", ([.34, 0, .33, .5],), ("Recta: (0,012; 10,37) y (0,028; 9,76)",)),
], ancho=800))

E.append(board("P6 · 6.2 El RG y el límite de Guinier", [
    ("pendiente = {{9,76 − 10,37||0,028 − 0,012}} = {{−0,61||0,016}} ≈ −38 nm²", "La pendiente: nueve coma setenta y seis menos diez coma treinta y siete, entre cero coma cero veintiocho menos cero coma cero doce. Menos cero coma sesenta y uno entre cero coma cero dieciséis: unos menos treinta y ocho nanómetros al cuadrado."),
    ("RG = √(−3 · pendiente) = √(3 · 38) = √114 ≈ 10,7 nm", "Radio de giro: raíz de tres por treinta y ocho, raíz de ciento catorce, diez coma siete nanómetros. El valor de los autores."),
    ("¿Se respeta q·RG ≤ 1,3?   q_máx = √0,028 = 0,167 nm⁻¹", "Pero ahora la comprobación. El último punto está en q al cuadrado cero coma cero veintiocho: q es la raíz, cero coma ciento sesenta y siete."),
    ("q_máx · RG = 0,167 · 10,7 = 1,79  ≫  1,3  ✗", "Por diez coma siete: uno coma setenta y nueve. **Muy por encima de uno coma tres.**"),
    ("Primer punto: √0,012 = 0,11 → 0,11 · 10,7 = 1,17 (justo)", "Ni siquiera el primer punto está del todo dentro: uno coma diecisiete."),
    (RES("No se ha respetado el límite de Guinier → el RG no es fiable (mutante: q·RG ≈ 2)"), "**Así que no han respetado el límite de Guinier que ellos mismos dicen usar.** Y el radio de giro que sale no es fiable. En el mutante, peor: q por radio de giro, casi dos."),
], "P6 · 6.2 Cálculo del RG"))

E.append(fig("P6 · P(r), consistencia y errores", "P6 · CD2AP y la mutación K301M", "p041-040.png", [
    ("Seis punto tres, la P de r. En los dos casos es asimétrica: un máximo hacia diez, un hombro hacia veinte, y una cola hasta treinta y cinco. **Alargada o con dominios separados y flexibles.** No globular.", ([.66, 0, .34, 1],), ("6.3 P(r) asimétrica, cola hasta Dmax ≈ 35 → alargada y flexible",)),
    ("Seis punto cuatro. Para una globular de cuatrocientos kilodalton se esperaría un radio de giro de unos cinco nanómetros. Diez coma siete es el doble. | ¿Por qué? Puede ser muy extendida y flexible; es una mezcla, y **las especies grandes pesan más en el SAXS**, porque dispersan con el cuadrado de la masa; puede haber agregados; y el Guinier está mal hecho.", None, ("6.4 RG 10,7 nm vs ~5 esperado: extendida · mezcla (I ∝ M²) · agregados · Guinier fuera de zona", "#ff8a7a")),
    ("Y seis punto cinco, los errores del paper. Guinier fuera de su zona. La P de r sin unidades. Los perfiles en escalas distintas, que no se pueden comparar. Una masa media de algo que cambia tres veces en el pico. Y SAXS sin columna en una muestra heterogénea.", ([0, 0, 1, 1],), ("6.5 Errores: Guinier fuera de zona · P(r) sin unidades · escalas distintas · «media» sin sentido · sin SEC", "#4fb0ff")),
], ancho=800))

# ---- P7 ----
E.append(fig("P7 · Nucleoproteína del virus Yezo", "P7 · Virus Yezo", "p042-041.png", [
    ("Último ejercicio. El dominio uno de la nucleoproteína del virus Yezo, catorce coma tres kilodalton, por SEC-SAXS.", None, ("N-D1 del virus Yezo: 14,3 kDa · SEC-SAXS",)),
    ("Siete punto uno. La figura b es el cromatograma del SEC-SAXS: la intensidad de cada fotograma, en azul, y el radio de giro, en naranja. | Se usan los fotogramas del centro del pico porque ahí **hay más señal y el radio de giro es constante: una sola especie.**", ([0, 0, .52, .5], [.15, .05, .22, .35]), ("7.1 Centro del pico: más señal y RG constante → una especie",)),
    ("Siete punto dos. Radio de giro diecinueve, Dmax sesenta y cinco, masa trece coma ocho. Monómero, sí: cuadra con los catorce coma tres.", None, ("7.2 Masa SAXS 13,8 ≈ 14,3 kDa → <b>monómero</b> ✓", "#8fd18f")),
    ("Pero, ¿globular? Mira el Kratky adimensional, figura d: el máximo está hacia dos coma tres y altura uno coma cuatro, **a la derecha y por encima de la referencia globular**, y no vuelve a cero. Alargada y algo flexible.", ([0, .5, .52, .5],), ("Kratky: máximo (2,3; 1,4), no vuelve a 0 → <b>alargada</b>, algo flexible", "#ff8a7a")),
    ("Y la P de r, figura e: asimétrica, con cola hasta sesenta y cinco. Dmax entre radio de giro, tres coma cuatro, más que una esfera. | **Compacta pero alargada.** Los autores exageran al llamarla globular.", ([.5, .5, .5, .5],), ("P(r) con cola · Dmax/RG = 3,4 → alargada, no «globular»",)),
]))

E.append(fig("P7 · CRYSOL frente a DAMMIN y GASBOR", "P7 · Virus Yezo", "p043-042.png", [
    ("Siete punto tres. **El CRYSOL calcula la curva de una estructura que ya tienes**, aquí el modelo de AlphaFold, y la compara con los datos. | **El DAMMIN y el GASBOR son ab initio**: no usan ninguna estructura, llenan un volumen con bolitas y las mueven hasta reproducir la curva.", ([0, 0, 1, .5],), ("7.3 CRYSOL: curva de una estructura conocida · DAMMIN/GASBOR: ab initio",)),
    ("Los chi cuadrado: uno coma siete el CRYSOL y uno coma tres el GASBOR. Los dos cerca de uno: AlphaFold reproduce bien la proteína, y el ab initio, hecho para ajustar los datos, algo mejor.", ([.2, .25, .6, .25],), ("χ²: CRYSOL 1,7 · GASBOR 1,3 → los dos ≈ 1", "#8fd18f")),
    ("Siete punto cuatro. La envoltura mide sesenta y ocho por treinta y uno: alargada. Su longitud cuadra con la Dmax de sesenta y cinco, y el modelo de AlphaFold encaja dentro. **Todo coherente, y contradice que sea globular.**", ([0, .5, .5, .5],), ("7.4 Envoltura 68 × 31 Å ≈ Dmax 65 Å → coherente y alargada", "#4fb0ff")),
    ("Y siete punto cinco, un fallo de la figura: la línea azul de los datos no tiene nombre en la leyenda, la escala desperdicia espacio, y se usa s para q sin decirlo.", ([0, 0, 1, .5],), ("7.5 Datos sin nombre en la leyenda · escala mal elegida · s = q sin avisar",)),
], ancho=640))

# ============================ CIERRE ============================
E.append({"tipo": "frase", "texto": "**El SAXS ve la silueta:** tamaño (RG, Dmax), masa (I(0)), forma (Kratky, P(r)) y calidad (Guinier).",
          "beats": [B("Y con esto terminamos el tema. | Si te quedas con una sola idea, que sea esta: **el SAXS ve la silueta de la molécula en disolución.** | El tamaño, con el radio de giro y la Dmax. La masa, con I de cero. La forma, con el Kratky y la P de r. | Y antes de dar ningún número, mira el Guinier.")]})

G = {"nombre": "tema4_saxs", "tema": "Tema 4 · SAXS", "marca": "Estructura de Macromoléculas · T4 · SAXS", "estilo": "animado",
     "voz": {"motor": "profe", "voz": "es-ES-AlvaroNeural", "velocidad": "-2%"}, "hilos": 4, "escenas": E}
json.dump(G, open(__file__.replace(".py", ".json"), "w"), ensure_ascii=False, indent=1)
print(len(E), "escenas,", sum(len(b["texto"].split()) for e in E for b in e["beats"]), "palabras")
