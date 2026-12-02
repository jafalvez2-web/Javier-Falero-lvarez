"""v2 del vídeo T13: orden y apartados de los apuntes (INMUNO T13), transiciones habladas y SOLO lo que pide la
profesora Gema en su correo (perfil en inmunologia/conocimiento/INMUNO_TODO_en_uno.md, sección perfil-profesora-gema)."""
import json, os, copy, runpy
AQUI = os.path.dirname(os.path.abspath(__file__))
v1 = runpy.run_path(os.path.join(AQUI, "crear_guion.py"))
E1 = v1["E"]; B = v1["B"]; lista = v1["lista"]; tabla = v1["tabla"]
S = lambda i: copy.deepcopy(E1[i])
def sec(n, titulo, texto): return {"tipo": "seccion", "tema": "Tema 13", "numero": str(n), "titulo": titulo, "subtitulo": "Tema 13", "apartado": f"{n} {titulo}", "beats": [B(texto)]}
def apt(e, mapa):
    for j, a in mapa.items(): e["beats"][j]["apartado"] = a
    return e
def comp(titulo, izq, der, beats): return {"tipo": "comparacion", "titulo": titulo, "izq": izq, "der": der, "beats": beats}

E = [S(0)]
# ---------------- 1 ----------------
E.append(sec(1, "La comunicación en el sistema inmunitario", "Vamos con el Tema 13. Y lo primero es entender por qué las células del sistema inmunitario necesitan hablarse."))
E.append(apt(S(2), {0: "1.1 Recibir información, reconocer el peligro y comunicar la respuesta", 3: "1.2 Por qué necesita comunicarse el sistema inmunitario"}))
r = apt(S(3), {0: "1.3 Una red de comunicación"}); r["beats"][0]["texto"] = "Y esa comunicación forma una red. " + r["beats"][0]["texto"]; E.append(r)
al = apt(S(4), {0: "1.4 Un ejemplo de la red en acción: «¡Alerta, infección!»"}); al["beats"][0]["texto"] = "Veámoslo con un ejemplo. " + al["beats"][0]["texto"].replace("Veamos la red funcionando. ", ""); E.append(al)

# ---------------- 2 ----------------
E.append(sec(2, "Las citocinas: definición, propiedades y funciones", "Ahora que sabemos para qué sirven, vamos a ver qué son exactamente las citocinas y cómo se comportan."))
E.append(apt(S(5), {0: "2.1 Definición y características"}))
m = apt(S(6), {0: "2.2 Modos de acción: la distancia decide"}); m["beats"][0]["texto"] = "Y según a qué distancia actúan, hablamos de distintos modos. " + m["beats"][0]["texto"].replace("Según la distancia, hay cuatro modos de acción. ", ""); E.append(m)
pr = apt(S(7), {0: "2.3 Propiedades de las citocinas: la red decide el resultado"})
pr["beats"][0]["texto"] = "Pero una citocina no tiene un efecto fijo, y esto lo pide la profesora: por qué dos células que reciben la misma citocina pueden responder distinto. Lo explican cinco propiedades."
E.append(pr)
pu = apt(S(8), {0: "2.4 Las «puertas» que controlan la respuesta"}); pu["beats"][0]["texto"] = "Y como son señales tan potentes, hay que controlarlas. " + pu["beats"][0]["texto"].replace("Como son señales muy potentes, se controlan en varias etapas. ", ""); E.append(pu)
fu = S(9); fu["items"] = fu["items"][:2]; fu["beats"] = fu["beats"][:2]; fu["titulo"] = "Funciones"
fu["beats"][0]["apartado"] = "2.5 Funciones: activación, fase efectora y regulación"
fu["beats"][0]["texto"] = "Resumiendo sus funciones: acompañan toda la respuesta, desde la activación, pasando por la fase efectora, hasta la regulación."
fu["beats"][1]["texto"] = "Y por eso muchas son dianas de fármacos, o fármacos en sí, como los interferones."
E.append(fu)

# ---------------- 3 ----------------
E.append(sec(3, "Nomenclatura y clasificación", "¿Y cómo se clasifican? Los nombres son históricos y el número de una interleucina no dice nada de su función. Lo útil es fijarse en su receptor."))
cl = apt(S(10), {0: "3.3 Clasificación por la familia del receptor"})
cl["columnas"] = ["Familia del receptor", "Vía de señal"]
cl["filas"] = [[f[0], f[2]] for f in cl["filas"]]
cl["beats"][0]["texto"] = "La clasificación más útil es por la familia del receptor, porque su forma decide qué vía se enciende dentro. Y la profesora pide sobre todo saber distinguir JAK-STAT de los mecanismos de la IL-1, del TNF y de las quimiocinas."
for b in cl["beats"][1:]:
    for q in [" tienen el motivo WSXWS y", ", no tienen WSXWS, pero también", " tiene dominios ricos en cisteína y", " tiene un dominio SEFIR y", " tiene un dominio TIR y"]:
        b["texto"] = b["texto"].replace(q, "")
cl["beats"][2]["texto"] = "Los tipo dos, de los interferones y la IL-10, también usan JAK-STAT."
E.append(cl)

# ---------------- 4 ----------------
E.append(sec(4, "Hematopoyetinas: citocinas de clase I", "Empezamos por la primera gran familia, la que usa JAK-STAT: las hematopoyetinas o citocinas de clase uno."))
c1 = apt(S(12), {0: "4.1 Generalidades"})
c1["items"] = ["Funciones muy variadas: **expandir linfocitos**, **fabricar células de la sangre**…", "Por dentro, el receptor **no tiene actividad quinasa**", "Por eso lleva enganchada una enzima que fosforila por él: la **JAK**"]
c1["beats"] = [B("Las citocinas de clase uno tienen funciones muy variadas, desde expandir linfocitos hasta fabricar células de la sangre, pero comparten forma de actuar.", muestra=0, apartado="4.1 Generalidades"),
               B("Su receptor tiene una limitación: por dentro no tiene actividad quinasa, no puede poner fosfatos.", muestra=1, apartado="4.2 El receptor de clase I"),
               B("Así que lleva enganchada una enzima que lo hace por él: la JAK.", muestra=2)]
E.append(c1)
jk = apt(S(13), {0: "4.3 La vía JAK–STAT"})
jk["beats"][0]["texto"] = "Y esto nos lleva a la vía JAK-STAT, que la profesora pide conocer como secuencia, desde la unión al receptor hasta los genes. Esto es la membrana, y la atraviesan dos cadenas del receptor, cada una con su JAK."
E.append(jk)
gc = {"tipo": "lista", "titulo": "Cadenas compartidas: la γ común", "apartado": "4.4 Cadenas compartidas",
      "items": ["Una cadena **reconoce** la citocina; otra, **compartida**, transmite la señal", "La **γ común** la comparten **IL-2, IL-4, IL-7, IL-9, IL-15 e IL-21**", "Explica la **redundancia**… y que un defecto afecte a **varias citocinas a la vez**"],
      "beats": [B("Un detalle que luego será importante: muchos receptores tienen una cadena que reconoce la citocina y otra, compartida, que transmite la señal.", muestra=0),
                B("La más importante es la cadena gamma común, que comparten la IL-2, 4, 7, 9, 15 y 21.", muestra=1),
                B("Esto explica la redundancia, y también que un defecto en esa cadena afecte a varias citocinas a la vez.", muestra=2)]}
E.append(gc)
i2 = apt(S(15), {0: "4.5 La IL-2 y su receptor: el ensamblaje regula la sensibilidad"})
i2["beats"][0]["texto"] = "Y vamos con la que más cae, la IL-2. La profesora pide entender por qué un linfocito que aumenta CD25 responde a menos IL-2. Su receptor puede tener tres cadenas: alfa, que es CD25, beta y gamma común."
E.append(i2)
xs = apt(S(16), {0: "4.6 La cadena γc y la inmunodeficiencia X-SCID"})
xs["beats"][0]["texto"] = "¿Y qué pasa si falla la cadena gamma común? Como forma parte del receptor de seis citocinas, ninguna puede dar su señal."
xs["beats"][1]["texto"] = "Sin IL-7, que la profesora destaca porque mantiene vivos a los linfocitos T vírgenes, no hay linfocitos T; sin IL-15 no hay NK; y los B no funcionan bien sin ayuda. Es la X-SCID, ligada al cromosoma X."
E.append(xs)
i6 = apt(S(17), {0: "4.7 IL-6: señalización clásica y trans-señalización"})
i6["actores"] = [a for a in i6["actores"] if a["id"] not in ("sg", "toci")]
i6["beats"] = i6["beats"][:5]
i6["beats"][0]["texto"] = "Otra de esta familia es la IL-6, una de las tres grandes de la inflamación, junto al TNF y la IL-1. Su receptor tiene dos piezas: la que transmite la señal está en casi todas las células…"
E.append(i6)
th = apt(S(18), {0: "4.8 IL-12: el puente entre la inmunidad innata y el programa tipo 1"})
th["actores"] = [a for a in th["actores"] if a["id"] != "st4"]
th["beats"][2]["texto"] = "Y la IL-12 hace que el T CD4 se diferencie en Th1."
th["beats"][2]["mueve"].pop("st4", None); th["beats"][2]["rotulo"] = "IL-12 → Th1"
th["beats"][0]["texto"] = "Y llegamos a la IL-12, que ha caído muchas veces. La fabrican los macrófagos y las células dendríticas cuando reconocen microbios, sobre todo intracelulares."
E.append(th)
E.append({"tipo": "lista", "titulo": "Citocinas que fabrican células", "apartado": "4.9 Citocinas hematopoyéticas",
          "items": ["**IL-7**: progenitores linfoides y **supervivencia de los T vírgenes**", "**IL-5**: respuesta de los **eosinófilos**", "**G-CSF**: neutrófilos · **M-CSF**: monocitos y macrófagos"],
          "beats": [B("Para terminar esta familia, las citocinas que controlan cuántas células se fabrican. La profesora destaca dos: la IL-7, que mantiene vivos a los linfocitos T vírgenes…", muestra=0),
                    B("…y la IL-5, que dirige la respuesta de los eosinófilos.", muestra=1),
                    B("Y además, el G-CSF dirige la producción de neutrófilos, y el M-CSF la de monocitos y macrófagos.", muestra=2)]})

# ---------------- 5 ----------------
E.append(sec(5, "Interferones y familia de la IL-10: citocinas de clase II", "Pasamos a la otra gran familia que también usa JAK-STAT: los interferones y la IL-10."))
t5 = apt(S(21), {0: "5.1 Generalidades"}); t5["beats"][0]["texto"] = "Usan JAK-STAT, pero con otros receptores. Hay cuatro protagonistas."; E.append(t5)
ifn = apt(S(22), {0: "5.4 IFN tipo I: el estado antiviral"})
for a in ifn["actores"]:
    if a["id"] == "isgf": a["texto"] = "señal JAK-STAT"
    if a["id"] in ("pkr", "oas", "mx"): a["texto"] = "proteína antiviral"; a["w"] = 150; a["tam"] = 12
b = ifn["beats"]
b[2]["texto"] = "En ellas, el interferón se une a su receptor y, por JAK-STAT, enciende los genes antivirales."
b[3]["texto"] = "Sus proteínas bloquean al virus en varios puntos: impiden que se fabriquen proteínas víricas…"
b[4]["texto"] = "…rompen el ARN del virus…"
b[5]["texto"] = "…e impiden que se ensamblen virus nuevos. No hace falta saberse sus nombres."
b[8]["texto"] = "Además, el interferón tipo uno aumenta el MHC de clase uno, para que los CD8 vean mejor las células infectadas."
b[0]["texto"] = "Empezamos por el interferón tipo uno. Cuando un virus infecta una célula, esta lo detecta y fabrica interferón alfa y beta."
E.append(ifn)
E.append(comp("IMPORTANTE: IFN tipo I frente a IFN-γ",
              {"titulo": "IFN tipo I (α/β)", "items": ["Lo fabrican células **infectadas** y sobre todo **pDC**", "Casi **todas las células** responden", "Instala el **estado antiviral**", "Aumenta el **MHC-I**"]},
              {"titulo": "IFN-γ (tipo II)", "items": ["Lo fabrican **NK, Th1 y CD8**", "**Activa al macrófago** (M1): NO, ROS, mata lo fagocitado", "Aumenta el **MHC I y II**", "Refuerza **Th1** e inhibe Th2; IgG opsonizantes"]},
              [B("Y aquí viene una diferencia que pide la profesora: interferón tipo uno frente a interferón gamma. El tipo uno lo fabrican las células infectadas y las dendríticas plasmacitoides, responde casi cualquier célula, y su función es el estado antiviral.", muestra="izq", apartado="5.5 IFN tipo II: el IFN-γ activa al macrófago"),
               B("El interferón gamma, en cambio, lo fabrican NK, Th1 y CD8, y su función principal es activar al macrófago para que mate lo que ha fagocitado. Además aumenta el MHC de clase uno y dos y refuerza la respuesta Th1.", muestra="der")]))
ll = apt(S(23), {0: "5.6 IFN tipo III: el IFN-λ en las barreras", 1: "5.7 IL-10: el freno activo de la inflamación"})
ll["der"]["items"] = ["La fabrican **Treg, macrófagos y DC**", "Las presentadoras fabrican menos **IL-12, TNF, IL-1, IL-6** y menos **MHC-II**", "Menos Th1, menos IFN-γ, **menos daño**", "Limita la inflamación **sin apagar del todo** la respuesta"]
ll["beats"][0]["texto"] = "Un apunte rápido sobre el interferón lambda: hace lo mismo que el tipo uno, pero solo en los epitelios, así que protege las mucosas sin inflamar todo el cuerpo."
ll["beats"][1]["texto"] = "Y la IL-10, que la profesora pide conocer en la regulación: es el freno activo. Hace que las presentadoras fabriquen menos IL-12, TNF, IL-1 e IL-6 y expresen menos MHC dos. Así se activan menos Th1, hay menos interferón gamma y menos daño, sin apagar del todo la respuesta."
E.append(ll)

# ---------------- 6 ----------------
E.append(sec(6, "Superfamilia del TNF", "Dejamos JAK-STAT. Vamos con familias que señalizan de otra forma, empezando por la del TNF."))
tn = apt(S(26), {0: "6.1 Generalidades"})
tn["items"] = ["Ligandos de **tres piezas** (trímeros), de membrana o solubles", "Por dentro reclutan **adaptadores** (no JAK-STAT)", "Hacia genes de **inflamación y supervivencia**… o hacia la **muerte**"]
tn["beats"] = [B("Son mensajes de tres piezas, trímeros, que pueden estar en la membrana o sueltos.", muestra=0, apartado="6.1 Generalidades"),
               B("No usan JAK-STAT: por dentro, sus receptores reclutan unas proteínas adaptadoras.", muestra=1),
               B("Y según cuáles se monten, la señal va hacia genes de inflamación y supervivencia, o hacia la muerte de la célula.", muestra=2)]
E.append(tn)
pj = apt(S(27), {0: "6.2 Ligandos de membrana y solubles, y sus receptores"})
pj["filas"] = [r_ for r_ in pj["filas"] if not r_[0].startswith("Linfotoxina")]
pj["beats"] = [b_ for b_ in pj["beats"] if "linfotoxina" not in b_["texto"]]
for k, b_ in enumerate(pj["beats"]): b_["muestra"] = k
pj["beats"][0]["apartado"] = "6.2 Ligandos de membrana y solubles, y sus receptores"
pj["beats"][0]["texto"] = "Cada pareja tiene su función. " + pj["beats"][0]["texto"].replace("Cada pareja tiene su función. ", "")
E.append(pj)
tr = apt(S(28), {0: "6.3 Los receptores TNF: TNFR1 y TNFR2", 3: "6.4 TNFR1 y la decisión entre supervivencia y muerte"})
for a in tr["actores"]:
    if a["id"] in ("tradd", "ripk", "traf", "ciap"): a["texto"] = "adaptador"; a["w"] = 100
    if a["id"] == "fadd": a["texto"] = "adaptador de muerte"; a["w"] = 170
tr["beats"][3]["texto"] = "Normalmente, el dominio de muerte del TNFR1 recluta unos adaptadores que forman el complejo uno."
tr["beats"][4]["texto"] = "Y el complejo uno enciende genes de inflamación y supervivencia. Es lo habitual."
tr["beats"][5]["texto"] = "Pero si ese complejo no logra mantener la señal, se forma otro, el complejo dos, que activa la caspasa-8."
tr["beats"][6]["texto"] = "Y la célula muere. Por eso el mismo receptor puede llevar a sobrevivir o a morir."
E.append(tr)
E.append(apt(S(29), {0: "6.5 TNF: la dosis separa la inflamación protectora del daño sistémico"}))
fa = apt(S(30), {0: "6.6 Fas–FasL: apoptosis extrínseca de los linfocitos activados"}); E.append(fa)
cd = apt(S(31), {0: "6.7 CD40L y BAFF/APRIL: el lado cooperativo y trófico de la familia TNF"})
cd["pasos"] = [{"titulo": "Madurando", "texto": "**BAFF**: le permite **sobrevivir**."},
               {"titulo": "Con el Tfh", "texto": "**CD40L** sobre **CD40**: proliferación, centro germinal, **cambio de isotipo**, afinidad."},
               {"titulo": "Célula plasmática", "texto": "**APRIL** la mantiene viva en la médula."}]
cd["beats"] = [B("Pero no todo en esta familia es inflamar o matar. Algunas acompañan al linfocito B: mientras madura, el BAFF le permite sobrevivir.", muestra=0),
               B("Cuando le presenta su antígeno a un T colaborador folicular, este le da CD40 ligando sobre CD40, y eso provoca proliferación, centro germinal, cambio de isotipo y maduración de la afinidad. Ha caído en examen.", muestra=1),
               B("Y cuando se convierte en célula plasmática, APRIL la mantiene viva.", muestra=2)]
cd["beats"][0]["apartado"] = "6.7 CD40L y BAFF/APRIL: el lado cooperativo y trófico de la familia TNF"
cd.pop("pie", None); E.append(cd)

# ---------------- 7 ----------------
E.append(sec(7, "Familia de la IL-17", "Pasamos a la IL-17, que hace que el propio tejido organice la defensa."))
i17 = apt(S(32), {0: "7.1 Generalidades", 2: "7.3 La señalización de IL-17A"})
for a in i17["actores"]:
    if a["id"] == "sefir": a["texto"] = "Su receptor no va por JAK-STAT → genes inflamatorios"
i17["beats"][2]["texto"] = "Se unen a su receptor, que no va por JAK-STAT, y encienden genes inflamatorios en el tejido."
E.append(i17)
E.append({"tipo": "lista", "titulo": "IL-17 en clínica y la IL-25", "items": ["Si no se apaga: **psoriasis** y artritis; se bloquea con anticuerpos", "**IL-25**: del epitelio → respuesta **tipo 2** (helmintos, moco, alergia)"],
          "beats": [B("Por eso, cuando no se apaga, mantiene enfermedades como la psoriasis, y en clínica se bloquea con anticuerpos.", muestra=0, apartado="7.4 Bloquear la IL-17 en clínica"),
                    B("Y la excepción de la familia, la IL-25: la fabrica el epitelio y, en vez de atraer neutrófilos, orienta la respuesta hacia el tipo dos: helmintos, moco y alergia.", muestra=1, apartado="7.5 IL-25 (IL-17E): misma familia, respuesta tipo 2")]})

# ---------------- 8 ----------------
E.append(sec(8, "Familia de la IL-1", "Y la última familia de citocinas: la de la IL-1, las alarmas del sistema."))
E.append(apt(S(34), {0: "8.1 Generalidades y miembros", 1: "8.2 Quién es quién en la familia IL-1"}))
nl = apt(S(35), {0: "8.4 El inflamasoma", 1: "8.5 NLRP3: dos señales antes de liberar IL-1β"})
nl["beats"] = nl["beats"][:8]
nl["beats"][0]["texto"] = "Y aquí hay un mecanismo muy importante. Como la IL-1 beta se fabrica inactiva, hace falta algo que la corte: el inflamasoma, que se monta dentro de la célula cuando detecta peligro. Y necesita dos señales."
E.append(nl)
ir = apt(S(36), {0: "8.6 Cómo traduce el receptor de IL-1 la señal hasta el núcleo", 6: "8.7 Regulación de la IL-1: antagonistas y receptores señuelo"})
ir["actores"] = [a for a in ir["actores"] if a["id"] not in ("ir4", "ir1", "traf", "ub", "tak", "ap")]
bb = ir["beats"]
bb[1]["texto"] = "Por dentro, los dominios TIR de ambos atraen al adaptador MyD88…"
bb[2] = B("…que pone en marcha una cascada hasta NF-kappa-B. No hace falta saberse los intermediarios.", mueve={"nf": {"o": 1, "x": 800, "y": 560, "dur": 2.4, "retraso": .4}}, camara={"x": 700, "y": 450, "z": 1.3})
bb[3] = B("NF-kappa-B entra en el núcleo y enciende los genes inflamatorios.", efecto=[{"en": "nf", "radio": 60}])
bb[4] = B("Y lo importante para distinguirlo: como usa el mismo dominio TIR y MyD88 que los TLR, la IL-1 y un componente bacteriano como el LPS acaban encendiendo programas muy parecidos. Nada que ver con JAK-STAT.", camara={"x": 600, "y": 300, "z": 1.0})
ir["beats"] = bb[:5] + bb[6:8]
ir["beats"][5]["apartado"] = "8.7 Regulación de la IL-1: antagonistas y receptores señuelo"
ir["beats"][5]["texto"] = "Y sus frenos. La IL-1Ra ocupa el receptor sin activarlo, y la profesora la destaca como antagonista."
ir["beats"][6]["texto"] = "Y el receptor señuelo atrapa la IL-1 pero no transmite nada."
for b_ in ir["beats"]:
    if "mueve" in b_:
        for k in ("ir4", "ir1", "traf", "ub", "tak", "ap"): b_["mueve"].pop(k, None)
E.append(ir)

# ---------------- 9 ----------------
E.append(sec(9, "Quimiocinas y sus receptores", "Y pasamos a las quimiocinas, que son las que mueven a las células."))
E.append(apt(S(38), {0: "9.1 Generalidades"}))
qp = apt(S(39), {0: "9.2 Familias estructurales y nomenclatura", 1: "9.3 Los receptores forman una red, no parejas exclusivas"})
qp["filas"] = [qp["filas"][0], qp["filas"][1], qp["filas"][2], qp["filas"][3], qp["filas"][4]]
qp["beats"] = qp["beats"][:5]
qp["beats"][1]["texto"] = "Una quimiocina puede unirse a varios receptores, y lo que decide a quién atrae es qué receptores tiene cada leucocito. La que pide la profesora: la CXCL8, la antigua IL-8, atrae neutrófilos por CXCR1 y 2."
E.append(qp)
gp = apt(S(40), {0: "9.4 Los receptores de quimiocinas: GPCR de siete hélices"})
for a in gp["actores"]:
    if a["id"] in ("e1", "e2", "e3"): a["texto"] = "enzima"; a["w"] = 80
gp["beats"][3]["texto"] = "Y la proteína G activa varias enzimas dentro de la célula."
gp["beats"][5]["texto"] = "Y fijaos que es otro mecanismo distinto: ni JAK-STAT, ni adaptadores, sino proteína G."
E.append(gp)

# ---------------- 10 ----------------
E.append(sec(10, "Clasificación funcional: la red de citocinas en acción", "Ya tenemos todas las piezas. Ahora vamos a juntarlas y ver la red funcionando."))
E.append(apt(S(42), {0: "10.1 Inmunidad innata: contener el foco y activar efectores"}))
ad = apt(S(43), {0: "10.2 Inmunidad adaptativa: expandir clones y asignar funciones", 4: "10.3 Hematopoyesis"})
ad["beats"][4]["texto"] = "Y con TGF-beta e IL-2, Treg. Mientras, la médula fabrica más células siguiendo a las citocinas."
E.append(ad)
ex = apt(S(41), {0: "10.4 Quimiotaxis: la extravasación del leucocito"})
ex["beats"][0]["texto"] = "Y el último paso de la red: cómo llega el neutrófilo al foco. Cada paso prepara el siguiente. El TNF y la IL-1 han activado el endotelio, que expresa selectinas."
E.append(ex)

# ---------------- 11 ----------------
E.append(sec(11, "Casos para pensar y cierre", "Y para terminar, un caso para aplicar todo esto."))
E.append(apt(S(44), {0: "11.1 Durante la gripe, las citocinas explican parte del malestar"}))
fin = apt(S(45), {0: "11.3 Cierre: una conversación inmunitaria bajo control"}); E.append(fin)


# ---------- más recorte (pedido de Javier: «todo lo que no sea necesario, quítalo») ----------
def T(tit): return next(e for e in E if e.get("titulo", "").startswith(tit))
x = T("IL-6: clásica")
x["beats"] = [x["beats"][0], x["beats"][2], x["beats"][4]]
x["beats"][0]["texto"] = "Otra de esta familia es la IL-6, una de las tres grandes de la inflamación junto al TNF y la IL-1. Su receptor tiene una pieza que capta la IL-6, solo en pocas células como los hepatocitos, y otra que transmite la señal, en casi todas."
x["beats"][1]["texto"] = "Por la vía clásica, solo responden esas pocas células: el hígado fabrica proteínas de fase aguda."
x["beats"][2]["texto"] = "Pero la pieza que capta puede ir suelta por la sangre, y entonces la IL-6 puede activar a cualquier célula: es la trans-señalización, mucho más inflamatoria."
x["beats"][2]["mueve"] = {"sr": {"o": 1, "x": 885, "y": 150, "dur": 1.8}, "i6b": {"x": 920, "y": 110, "dur": 1.8}, "s3b": {"o": 1, "retraso": 2}}
x["beats"][2]["camara"] = {"x": 800, "y": 260, "z": 1.3}
x["beats"][2].pop("rotulo", None); x["beats"][2]["rotulo"] = "Trans-señalización"
q = T("Familias y parejas")
q["titulo"] = "Una red, no parejas exclusivas"
q["filas"] = [q["filas"][1], q["filas"][3], q["filas"][4]]
q["beats"] = [B("Se clasifican por la posición de sus cisteínas, en familias como CC y CXC, y se nombran con L de ligando y R de receptor. Una quimiocina puede unirse a varios receptores, y lo que decide a quién atrae es qué receptores tiene cada leucocito.", apartado="9.2 Familias estructurales y nomenclatura"),
              B("La que pide la profesora: la CXCL8, la antigua IL-8, atrae neutrófilos por CXCR1 y 2.", muestra=0, apartado="9.3 Los receptores forman una red, no parejas exclusivas"),
              B("Y dos que organizan los ganglios, que veréis en el tema siguiente: CCR7 lleva a los T y a las dendríticas a la zona T…", muestra=1),
              B("…y CXCR5 lleva a los B a los folículos.", muestra=2)]
i = T("La IL-17")
i["beats"] = i["beats"][:4] + [i["beats"][6]]
i["beats"][3]["texto"] = "El tejido fabrica quimiocinas que atraen neutrófilos, más neutrófilos desde la médula y péptidos antimicrobianos: es esencial frente a bacterias y hongos extracelulares, como Candida."
i["beats"][3]["mueve"]["gcsf"] = {"o": 1, "retraso": 2}; i["beats"][3]["mueve"]["pep"] = {"o": 1, "retraso": 2.5}
n = T("El inflamasoma")
n["beats"][3]["texto"] = "La segunda llave es un daño real dentro de la célula, como la salida de potasio."
n["beats"][5]["texto"] = "La caspasa-1 corta la pro-IL-1 beta, que queda madura."
f = T("IMPORTANTE: Fas")
f["beats"] = f["beats"][1:]
f["beats"][0]["texto"] = "Esto ha caído. Cuando la infección se acaba sobran linfocitos activados, y se retiran con Fas y Fas ligando. El Fas ligando, de tres piezas, junta tres Fas en la otra célula."
f["beats"][2]["texto"] = "FADD atrae a la caspasa-8, que se activa…"
f["beats"][3]["texto"] = "…y el conjunto, que se llama DISC, pone en marcha la muerte."
f["beats"][4]["texto"] = "Las caspasas efectoras desmontan la célula: apoptosis."
f["beats"][5]["texto"] = "Por eso, si falla Fas o Fas ligando, se acumulan linfocitos: síndromes linfoproliferativos."
for a in f["actores"]:
    if a["id"] in ("pc1", "pc2"): a["texto"] = "caspasa-8"; a["w"] = 100
e_ = T("La extravasación del neutrófilo")
e_["beats"] = [e_["beats"][0], e_["beats"][1], e_["beats"][2], e_["beats"][3], e_["beats"][5]]
e_["beats"][0]["texto"] = "Y el último paso de la red: cómo llega el neutrófilo al foco. Lo veréis a fondo en el Tema 14, así que solo la idea. El TNF y la IL-1 han activado el endotelio, que expresa selectinas."
e_["beats"][1]["texto"] = "El neutrófilo se pega débilmente y rueda."
e_["beats"][2]["texto"] = "Detecta la CXCL8…"
e_["beats"][3]["texto"] = "…sus integrinas se agarran con fuerza y se detiene."
e_["beats"][4]["texto"] = "Y cruza la pared hasta el foco."
e_["beats"][4]["mueve"] = {"lfa": {"o": 0}, "neu": {"x": 960, "y": 470, "s": 1, "dur": 3}}
l1 = T("Familia IL-1")
l1["beats"][0]["texto"] = "La familia de la IL-1 son las alarmas que avisan de daño o infección. Su receptor usa por dentro el mismo dominio que los TLR."

# un solo nombre por grupo de receptores iguales (si no, se montan)
RNOM = {"f1": "Fas", "f2": "", "f3": "", "r1": "TNFR1", "r2": "", "r3": "", "c1": "Cadena del receptor", "c2": ""}
for e in E:
    if e["tipo"] != "mecanismo": continue
    for a in e.get("actores", []):
        if a["tipo"] == "cadena" and a["id"] in RNOM and not a.get("etiqueta"): a["nombre"] = RNOM[a["id"]]
        if a["id"] == "c2" and a["tipo"] == "nota" and "Complejo II" in a.get("texto", ""): a["texto"] = "Complejo II: muerte (caspasa-8)"

# nombres visibles para todas las partículas (pedido de Javier)
NOMBRES = {"tnf": "TNF", "il1": "IL-1", "il1b": "IL-18"}
for e in E:
    for a in e.get("actores", []):
        if a["tipo"] == "citocina" and a["id"] in NOMBRES and not a.get("texto"): a["nombre"] = NOMBRES[a["id"]]
        if a["tipo"] == "ovalo" and a["id"] in ("cx", "cx2") and not a.get("texto"): a["texto"] = "CXCL8"; a["w"] = 70; a["tam"] = 12
        if a["tipo"] == "citocina" and a["id"] in ("il1",) and a.get("texto") == "IL-1β": a.pop("nombre", None)

g = {"nombre": "inmuno_t13_v2", "marca": "Inmunología · Tema 13", "tema": "Tema 13",
     "voz": {"motor": "edge", "voz": "es-ES-AlvaroNeural", "velocidad": "+5%"}, "escenas": E}
json.dump(g, open(os.path.join(AQUI, "guion.json"), "w"), ensure_ascii=False, indent=1)
pal = sum(len(b["texto"].split()) for e in E for b in e["beats"])
print(f"{len(E)} escenas, {sum(len(e['beats']) for e in E)} frases, {pal} palabras")
