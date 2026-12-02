"""v2 del vídeo T14-15: misma numeración, títulos y orden que los apuntes (inmunologia/apuntes/INMUNO T14-15.pdf).
Reutiliza las escenas de crear_guion.py y añade un cartel y un anuncio de voz en cada apartado."""
import json, os, copy, runpy
AQUI = os.path.dirname(os.path.abspath(__file__))
v1 = runpy.run_path(os.path.join(AQUI, "crear_guion.py"))
E1 = v1["E"]; B = v1["B"]; lista = v1["lista"]; tabla = v1["tabla"]; comp = v1["comp"]
S = lambda i: copy.deepcopy(E1[i])

def sec(tema, n, titulo, texto=None):
    return {"tipo": "seccion", "tema": tema, "numero": str(n), "titulo": titulo, "subtitulo": tema, "apartado": f"{n} {titulo}",
            "beats": [B(texto or f"Punto {n}: {titulo[0].lower() + titulo[1:]}.")]}
def apt(esc, mapa):  # {índice de frase: "n.n Título"}
    for j, a in mapa.items(): esc["beats"][j]["apartado"] = a
    return esc

E = []
port = S(0); port["tema"] = ""; E.append(port)
# ======================= TEMA 14 =======================
E.append(sec("Tema 14", 1, "Moverse es parte de la función inmunitaria",
             "Empezamos el Tema 14, moléculas de adhesión y sus ligandos. Punto 1: moverse es parte de la función inmunitaria."))
E[-1]["tema"] = "Tema 14"
E.append(apt(S(2), {0: "1.1 Buscar, encontrar y actuar", 1: "1.2 Los órganos linfoides: red de vigilancia y encuentro"}))

E.append(sec("Tema 14", 2, "El ganglio linfático: entrar, colocarse y salir"))
E.append(apt(S(3), {0: "2.1 El ganglio reúne células y antígeno por rutas distintas",
                    1: "2.2 Dentro del ganglio, las quimiocinas crean zonas funcionales",
                    4: "2.3 Cómo salen del ganglio: S1P y S1PR1"}))

E.append(sec("Tema 14", 3, "La extravasación: cómo sale un leucocito de la sangre"))
E.append({"tipo": "pasos", "titulo": "IMPORTANTE: una secuencia de pasos", "apartado": "3.1 Una secuencia de pasos",
          "pasos": [{"titulo": "Rodar", "texto": "Las **selectinas**: contactos débiles y rápidos que **frenan**."},
                    {"titulo": "Activar", "texto": "La **quimiocina** del endotelio da la señal: «sal aquí»."},
                    {"titulo": "Adherirse", "texto": "Las **integrinas** pasan a **alta afinidad**: se detiene."},
                    {"titulo": "Diapédesis", "texto": "Atraviesa la pared y entra en el **tejido**."}],
          "pie": "Rueda pero **no se adhiere** → falla la **activación de las integrinas** (falta la quimiocina o fallan ellas).",
          "beats": [B("La extravasación es una secuencia en la que intervienen, por orden, selectinas, quimiocinas e integrinas. Ninguna sustituye a las demás, porque cada una prepara el paso siguiente. Uno: las selectinas hacen contactos débiles y rápidos que frenan al leucocito, y rueda.", muestra=0),
                    B("Dos: mientras rueda, la quimiocina del endotelio se une a su receptor y le da la señal de que debe salir ahí.", muestra=1),
                    B("Tres: esa señal pone sus integrinas en alta afinidad, se agarran con fuerza a su ligando y el leucocito se detiene.", muestra=2),
                    B("Y cuatro, la diapédesis: atraviesa la pared y entra en el tejido.", muestra=3),
                    B("Y la pregunta de la profesora: si un leucocito rueda pero no se adhiere firmemente, el problema está en la activación de las integrinas: o falta la señal de la quimiocina, o fallan las propias integrinas. Acaba soltándose y siguiendo por la sangre.", muestra="pie")]})
E.append(lista("Las selectinas: el rodamiento", [
    "Reconocen **azúcares** (sialil-Lewis X): uniones **rápidas y reversibles** → ruedan, no se paran",
    "**L-selectina (CD62L)**: en el linfocito **virgen**; se une a **PNAd** de las **HEV** → entra al ganglio",
    "**P-selectina**: guardada en endotelio y plaquetas, sale muy rápido al activarse",
    "**E-selectina**: endotelio activado por **TNF e IL-1** → tejido inflamado",
    "**LAD II**: falla el sialil-Lewis X → los leucocitos **no ruedan**"],
    [B("Las selectinas son como un velcro débil: frenan al leucocito, pero no lo paran. Reconocen azúcares de la superficie de otras células, el sialil-Lewis X, con uniones rápidas y reversibles.", muestra=0, apartado="3.2 Las selectinas: el rodamiento"),
     B("Hay tres, y hay que saber dónde está cada una. La L-selectina, CD62L, en los leucocitos y sobre todo en los linfocitos vírgenes: se une a las PNAd de las HEV y permite su rodamiento para entrar en el ganglio.", muestra=1),
     B("La P-selectina está guardada en el endotelio y en las plaquetas, y sale a la superficie muy rápido cuando se activan.", muestra=2),
     B("Y la E-selectina aparece en el endotelio activado por TNF e IL-1: rodamiento en un tejido inflamado.", muestra=3),
     B("En la deficiencia de adhesión leucocitaria tipo dos falla la fabricación del sialil-Lewis X: las selectinas no tienen a qué unirse, los leucocitos no ruedan y no llegan a los tejidos infectados.", muestra=4)]))
E.append(lista("IMPORTANTE: las integrinas, el anclaje", [
    "Dos cadenas (α y β); **en reposo, baja afinidad**; al activarse se **abren**: alta afinidad",
    "**LFA-1 – ICAM-1**: todos los leucocitos; **adhesión firme**; estabiliza **T–APC**",
    "**VLA-4 – VCAM-1**: linfocitos **activados y efectores** → tejidos inflamados",
    "**α4β7 – MAdCAM-1**: entrar en el **intestino**",
    "**LAD I**: falla la cadena β (LFA-1): **ruedan pero no se adhieren**",
    "Superfamilia de las Ig: **ICAM-1, VCAM-1**, y **CD2–CD58** (contacto T–APC)"],
    [B("Las integrinas son las manos del leucocito: dos cadenas, alfa y beta, conectadas por dentro al esqueleto. En reposo tienen baja afinidad, y al activarse cambian de forma, se abren y pasan a alta afinidad.", muestra=0, apartado="3.3 Las integrinas: el anclaje"),
     B("Las tres parejas que hay que saber, sin memorizar todas las integrinas ni sus subunidades. LFA-1 con ICAM-1: en todos los leucocitos, da la adhesión firme en las HEV y en el endotelio activado, y además estabiliza el contacto entre el T y la presentadora.", muestra=1),
     B("VLA-4 con VCAM-1, que aparece en el endotelio activado: la usan sobre todo los linfocitos activados y efectores para entrar en los tejidos inflamados.", muestra=2),
     B("Y alfa cuatro beta siete con MAdCAM-1, del endotelio de las mucosas, para entrar en el intestino.", muestra=3),
     B("En la deficiencia de adhesión leucocitaria tipo uno falla la cadena beta de integrinas como LFA-1: los leucocitos ruedan pero no se adhieren, y los neutrófilos no llegan a los focos de infección.", muestra=4),
     B("ICAM-1 y VCAM-1 pertenecen a la superfamilia de las inmunoglobulinas, y aumentan en el endotelio activado por citocinas inflamatorias. Por eso los leucocitos se detienen donde hay inflamación. Y a esta superfamilia pertenece también la pareja CD2 con CD58, que mantiene el contacto entre el T y la presentadora.", muestra=5, apartado="3.4 Las moléculas de la superfamilia de las inmunoglobulinas")]))
io = apt(S(5), {0: "3.5 Cómo activan las quimiocinas a las integrinas: la señal «de dentro afuera»"})
io["titulo"] = "IMPORTANTE: la señal «de dentro afuera»"; E.append(io)
E.append({"tipo": "pasos", "titulo": "La diapédesis", "apartado": "3.6 La diapédesis",
          "pasos": [{"titulo": "Buscar", "texto": "Se desplaza por el endotelio sujeto con **LFA-1–ICAM-1**."},
                    {"titulo": "Cruzar", "texto": "**Entre** dos células (paracelular, lo frecuente) o **a través** de una (transcelular)."},
                    {"titulo": "Seguir", "texto": "Cruza la membrana basal y sigue el **gradiente de quimiocinas** hasta el foco."}],
          "beats": [B("Tras la adhesión firme, el leucocito no atraviesa la pared en cualquier sitio: primero se desplaza buscando un punto de salida, sujeto con LFA-1 e ICAM-1.", muestra=0),
                    B("Después pasa entre dos células endoteliales, lo más frecuente, o con menos frecuencia a través de una de ellas.", muestra=1),
                    B("Y por último cruza la membrana basal y sigue el gradiente de quimiocinas hasta el foco.", muestra=2)]})

E.append(sec("Tema 14", 4, "Homing y migración selectiva"))
hev = apt(S(4), {0: "4.1 El código de homing: por qué un virgen va al ganglio y un efector al tejido"})
hev["beats"] = hev["beats"][:5]  # el fallo de adhesión ya se explicó en 3.1
E.append(hev)
E.append(S(7))
E.append(apt(S(8), {0: "4.2 El homing efector puede ser específico de cada tejido", 2: "4.3 El neutrófilo y el linfocito B"}))

E.append(sec("Tema 14", 5, "La sinapsis inmunológica"))
E.append(apt(S(9), {0: "5.1 Reconocimiento, adhesión y coestimulación", 1: "5.2 La sinapsis se organiza en anillos", 4: "5.3 Funciones de la sinapsis"}))
E.append({"tipo": "frase", "apartado": "6 Cierre: llegar, cruzar y contactar",
          "texto": "**Llegar** (código de homing), **cruzar** (selectina → quimiocina → integrina) y **contactar** (sinapsis).",
          "beats": [B("Cerramos el Tema 14. Todo se resume en el viaje de un leucocito bien orientado: llegar al sitio adecuado con su código de homing y las quimiocinas; cruzar la pared con selectinas, quimiocinas e integrinas; y contactar de forma estable con LFA-1 e ICAM-1 y CD2 y CD58, que sostienen la sinapsis.")]})

# ======================= TEMA 15 =======================
s = sec("Tema 15", 1, "Del linfocito T virgen al encuentro con el antígeno",
        "Y pasamos al Tema 15, generación de linfocitos T efectores. Punto 1: del linfocito T virgen al encuentro con el antígeno.")
s["tema"] = "Tema 15"; E.append(s)
tv = apt(S(11), {0: "1.1 El linfocito T virgen", 3: "1.2 Primero se prueban con la adhesión"})
tv["items"].append("**Priming**: primera activación, en el ganglio, sobre una **DC**: TCR–MHC (señal 1), adhesión, CD28–B7 (señal 2) y citocinas (señal 3)")
tv["beats"].append(B("El priming es la primera activación productiva del T virgen, en un órgano linfoide, sobre una célula dendrítica. En la sinapsis se juntan el reconocimiento, que es la señal uno; la adhesión; y la coestimulación, CD28 con B7, la señal dos. Y la dendrítica aporta citocinas que decidirán en qué efector se convierte: la señal tres.", muestra=4, apartado="1.3 El priming y la sinapsis"))
E.append(tv)

E.append(sec("Tema 15", 2, "Coestimulación, IL-2 y expansión clonal"))
E.append(apt(S(12), {0: "2.1 Por qué hace falta la coestimulación", 3: "2.2 Cómo se induce la IL-2", 5: "2.3 El circuito de la IL-2 y CD25"}))
E.append(apt(S(13), {0: "2.4 Otras parejas que refuerzan la respuesta", 2: "2.5 Los frenos: CTLA-4 y PD-1"}))
E.append(lista("La activación ocurre en oleadas", [
    "**Minutos**: el TCR activa factores que ya existían (**NFAT, NF-κB**)",
    "**Horas**: crece, fabrica **IL-2** y **CD25**, y aumenta **CD69** (se queda en el ganglio)",
    "**1–2 días**: aumentan **CD40L, CTLA-4 y PD-1**",
    "**Después**: pierde **CD62L y CCR7**, gana **VLA-4** → va a los tejidos"],
    [B("El linfocito no pasa de virgen a efector de golpe. En los primeros minutos, el TCR activa factores de transcripción que ya existían, como NFAT y NF-kappa-B.", muestra=0, apartado="2.6 La activación ocurre en oleadas"),
     B("En las primeras horas crece, fabrica IL-2 y CD25, y aumenta CD69, que lo retiene en el ganglio.", muestra=1),
     B("En uno o dos días aumentan CD40 ligando, CTLA-4 y PD-1.", muestra=2),
     B("Y tras proliferar cambia su código de homing: pierde CD62L y CCR7, y gana moléculas como VLA-4 para ir a los tejidos inflamados.", muestra=3)]))

E.append(sec("Tema 15", 3, "Diferenciación de los linfocitos T CD4 efectores"))
E.append(apt(S(14), {0: "3.1 El entorno de citocinas decide el destino"}))
E.append(apt(S(15), {0: "3.2 Th1: activación clásica del macrófago"}))
E.append(lista("Los demás programas CD4", [
    "**Th2**: IL-4 → STAT6 → **GATA-3** → IL-4 (IgE), IL-5 (eosinófilos), IL-13 (moco, reparación)",
    "**Th17**: IL-6 + TGF-β → STAT3 → **RORγt** → IL-17 (neutrófilos) e IL-22 (barrera)",
    "**Th9** (TGF-β + IL-4 → IL-9) y **Th22** (IL-22, sin IL-17)",
    "**Tfh**: ICOS, IL-6, IL-21 → **Bcl-6** → CXCR5 ↑, CCR7 ↓ → ayuda al B (CD40L, IL-21)",
    "**Treg**: **FoxP3**, CD25 alto; frenan con CTLA-4, IL-10/TGF-β y consumiendo IL-2 (IPEX)",
    "Cada programa **se refuerza** e **inhibe** a los demás (IFN-γ/T-bet frente a IL-4/GATA-3)"],
    [B("El Th2, que también ha caído. Aparece frente a helmintos y alérgenos. La IL-4 activa STAT6, que induce GATA-3. Fabrica IL-4, que hace que el B produzca IgE; IL-5, que activa a los eosinófilos; e IL-13, que aumenta el moco y el peristaltismo y activa a los macrófagos por la vía alternativa. Y como la IL-4 refuerza el programa, se mantiene a sí mismo.", muestra=0, apartado="3.3 Th2: defensa frente a helmintos y alergia"),
     B("El Th17, frente a bacterias y hongos extracelulares. Lo inducen la IL-6, con IL-1, y el TGF-beta, por STAT3 y RORgamma-t; la IL-23 lo mantiene. Fabrica IL-17, que recluta neutrófilos, e IL-22, que refuerza la barrera. Su exceso, psoriasis.", muestra=1, apartado="3.4 Th17: bacterias y hongos extracelulares"),
     B("Los Th9, inducidos por TGF-beta e IL-4, fabrican IL-9, en respuestas a parásitos y alergia. Y los Th22 fabrican IL-22 sin IL-17 y mantienen la barrera epitelial.", muestra=2, apartado="3.5 Th9 y Th22"),
     B("Los Tfh se inducen con ICOS, IL-6 e IL-21, por el factor Bcl-6, que aumenta CXCR5 y reduce CCR7: así van al folículo, siguiendo a CXCL13. Allí dan al B la señal de CD40 ligando e IL-21: expansión, cambio de isotipo, maduración de la afinidad, plasmáticas y memoria.", muestra=3, apartado="3.6 Tfh: ayuda a los linfocitos B en el folículo"),
     B("Los Treg expresan mucho CD25 y FoxP3. Pueden ser tímicos o periféricos, estos últimos inducidos por TGF-beta con IL-2. Frenan con CTLA-4, que quita B7; con IL-10 y TGF-beta; y consumiendo IL-2. Sin FoxP3, síndrome IPEX. Y ojo: TGF-beta con IL-2 da Treg, pero con IL-6 da Th17.", muestra=4, apartado="3.7 Treg: frenar la respuesta"),
     B("Y cada programa se refuerza a sí mismo e inhibe a los demás: el interferón gamma y T-bet inhiben el Th2, y la IL-4 y GATA-3 inhiben el Th1. Así la célula se estabiliza en su destino. Pero en el contexto equivocado causa enfermedad: Th1 y Th17 en autoinmunidad, Th2 en alergia.", muestra=5, apartado="3.8 Cada programa se refuerza a sí mismo e inhibe a los demás")]))

E.append(sec("Tema 15", 4, "Activación de los CD8 y función citotóxica"))
E.append(lista("Del CD8 virgen al CTL", [
    "1.er reconocimiento en el **ganglio**: DC con péptido en **MHC-I** + coestimulación (**priming**)",
    "Se expande con **IL-2** y adquiere la maquinaria para **matar**",
    "2.º reconocimiento en el **tejido**: mata a la diana **sin coestimulación**",
    "**Ayuda del CD4**: CD40L **licencia** a la DC (más B7) → mejor señal 2 para el CD8",
    "**Presentación cruzada**: la DC pone en su **MHC-I** proteínas captadas del exterior"],
    [B("El CD8 virgen necesita activarse antes de convertirse en CTL. El primer reconocimiento es en el ganglio, sobre una dendrítica que le presenta el péptido en el MHC de clase uno con coestimulación: el priming.", muestra=0, apartado="4.1 Del CD8 virgen al CTL"),
     B("Entonces se expande gracias a la IL-2 y adquiere la maquinaria para matar.", muestra=1),
     B("Y el segundo reconocimiento es ya en el tejido, sobre la célula diana: ahí la mata sin necesidad de coestimulación.", muestra=2),
     B("A menudo la dendrítica sola no basta y necesita la ayuda de un CD4: este le da CD40 ligando, la licencia, y la dendrítica aumenta su B7, así que el CD8 recibe una señal dos más potente.", muestra=3, apartado="4.2 La ayuda del CD4 y la presentación cruzada"),
     B("Y frente a un virus que no infecta a las dendríticas, o a un tumor, la dendrítica presenta en su MHC uno proteínas que ha captado del exterior: es la presentación cruzada.", muestra=4)]))
E.append(apt(S(17), {0: "4.3 Cómo mata el CTL: la sinapsis y los gránulos", 3: "4.4 Las dos vías por las que la granzima B causa la apoptosis", 6: "4.5 Fas–FasL: la otra vía de muerte"}))
E.append(apt(S(18), {1: "4.6 Los CTL también fabrican citocinas"}))
ag = apt(S(19), {0: "4.7 El agotamiento de los CD8"}); E.append(ag)

E.append(sec("Tema 15", 5, "Otros linfocitos T efectores"))
E.append(lista("T γδ, iNKT y MAIT", [
    "Reconocen cosas **distintas al péptido en el MHC** y responden **muy rápido**",
    "**T γδ**: TCR γδ; señales de infección o estrés; abundantes en **epitelios**",
    "**iNKT**: TCR casi invariable; **lípidos en CD1d**; puente innata–adaptativa",
    "**MAIT**: metabolitos microbianos en **MR1**; hígado y mucosas"],
    [B("Hay linfocitos T especiales que reconocen cosas distintas al péptido en el MHC y responden muy rápido, a medio camino entre la inmunidad innata y la adaptativa.", muestra=0),
     B("Los T gamma-delta, con un TCR distinto, reconocen señales de infección o de estrés sin depender del MHC clásico, y abundan en los epitelios.", muestra=1),
     B("Los iNKT tienen un TCR casi invariable que reconoce lípidos presentados por CD1d, y activan a dendríticas, NK y B.", muestra=2),
     B("Y los MAIT reconocen metabolitos de microbios presentados por MR1, y abundan en el hígado y las mucosas.", muestra=3)]))

E.append(sec("Tema 15", 6, "Linfocitos T de memoria"))
E.append(tabla("Memoria", ["Tipo", "Moléculas", "Dónde y cómo"], [
    ["Memoria **central** (TCM)", "Conserva **CCR7 y CD62L**", "Recircula por **ganglios**; prolifera mucho"],
    ["Memoria **efectora** (TEM)", "**Sin** CCR7 ni CD62L", "Patrulla **tejidos**; respuesta rápida"],
    ["**Residente** (TRM)", "**CD69**", "Fija en un tejido; responde **ya**"]],
    [B("Tras la fase efectora, la mayoría de los efectores mueren, la contracción, y una fracción persiste como memoria. Cuánta, depende de la intensidad y duración de la señal, de la coestimulación y de las citocinas.", apartado="6.1 De la expansión a la memoria"),
     B("Sobreviven gracias a proteínas antiapoptóticas y a la IL-7, y la IL-15 sobre todo los CD8. Se dividen despacio, y responden más rápido y mejor que un virgen, porque sus genes efectores están más accesibles y dependen menos de la coestimulación.", apartado="6.2 Características de la memoria"),
     B("Los de memoria central conservan CCR7 y CD62L, recirculan por los ganglios y proliferan mucho.", muestra=0, apartado="6.3 Tipos de memoria"),
     B("Los de memoria efectora los han perdido y patrullan los tejidos.", muestra=1),
     B("Y los residentes se quedan fijos en un tejido, con CD69, y responden de inmediato.", muestra=2)]))
E.append({"tipo": "frase", "apartado": "7 Cierre: de virgen a efector",
          "texto": "**Reconoce** (TCR + CD28), **se expande** (IL-2 + CD25) y **se especializa** (señal 3: Th1, Th2, Th17, Tfh, Treg o CTL).",
          "beats": [B("Y cerramos el Tema 15. El linfocito T reconoce, con el TCR y CD28 que autoriza; se expande, con la IL-2 y el aumento de CD25; y se especializa, con las citocinas de la señal tres, en los distintos CD4, o en CTL que matan por perforina y granzimas o por Fas. Los frenos regulan la respuesta, y tras la contracción queda memoria. Mucho ánimo.")]})



# ---------- RECORTE: solo lo que pide la profesora Gema (correo; perfil en INMUNO_TODO_en_uno.md) ----------
def T(tit): return next(e for e in E if e.get("titulo", "").startswith(tit))
def quitar(e): E.remove(e)

# 3.2 Selectinas: lo justo
sel = T("Las selectinas")
sel["items"] = ["Uniones **débiles y rápidas** a azúcares: el leucocito **rueda**, no se para",
                "**CD62L** (L-selectina) del linfocito **virgen** – **PNAd** de las **HEV**",
                "**E- y P-selectina**: endotelio **inflamado** (TNF, IL-1)"]
sel["beats"] = [B("Las selectinas son como un velcro débil: se unen a azúcares de otras células con uniones rápidas y reversibles, así que frenan al leucocito, pero no lo paran. Rueda.", muestra=0, apartado=sel["beats"][0]["apartado"]),
                B("La que hay que saber es la L-selectina, CD62L, del linfocito virgen, que se une a las PNAd de las HEV: así rueda para entrar en el ganglio.", muestra=1),
                B("Y en un tejido inflamado, el TNF y la IL-1 hacen que el endotelio exprese E y P-selectina, y ahí ruedan los leucocitos que van al foco.", muestra=2)]
# 3.3 Integrinas: tres ideas y LAD I; fuera α4β7 y la superfamilia de las Ig (3.4)
it = T("IMPORTANTE: las integrinas")
it["items"] = ["En reposo **cerradas** (baja afinidad); al activarse se **abren** (alta afinidad)",
               "**LFA-1 – ICAM-1**: **adhesión firme**; también estabiliza el contacto **T–APC**",
               "**VLA-4 – VCAM-1**: linfocitos **activados/efectores** → tejidos inflamados",
               "**LAD I**: falla la integrina → **ruedan pero no se adhieren**"]
it["beats"] = [B("Las integrinas son las manos del leucocito. En reposo están cerradas, con baja afinidad, y al activarse se abren y pasan a alta afinidad.", muestra=0, apartado=it["beats"][0]["apartado"]),
               B("Dos parejas, sin aprenderse todas las integrinas. LFA-1 con ICAM-1: la adhesión firme, y además sujeta el contacto entre el linfocito T y la presentadora.", muestra=1),
               B("Y VLA-4 con VCAM-1: la usan los linfocitos activados y efectores para entrar en los tejidos inflamados.", muestra=2),
               B("Si falla la integrina, como en la deficiencia de adhesión leucocitaria tipo uno, el leucocito rueda pero no se adhiere, y no llega al foco.", muestra=3)]
# 3.6 Diapédesis: una frase
dia = T("La diapédesis")
dia["pasos"] = dia["pasos"][1:]
dia["beats"] = [B("Y tras la adhesión firme, el leucocito se cuela entre las células de la pared…", muestra=0, apartado="3.6 La diapédesis"),
                B("…y sigue el gradiente de quimiocinas hasta el foco.", muestra=1)]
dia.pop("apartado", None)
# 4.2 / 4.3: sin la lista de moléculas de cada tejido
hom = T("Homing por tejidos")
hom["titulo"] = "El homing depende de dónde se activó"
hom["items"] = ["El efector **vuelve al tipo de tejido** donde encontró el antígeno (intestino, piel…)",
                "El **neutrófilo**: E/P-selectina → **CXCL8** → **LFA-1–ICAM-1** → foco"]
hom["beats"] = [B("Además, el efector tiende a volver al tipo de tejido donde encontró su antígeno: el que se activó en los ganglios del intestino vuelve al intestino, y el de la piel, a la piel. No hace falta saberse las moléculas de cada tejido.", muestra=0, apartado="4.2 El homing efector puede ser específico de cada tejido"),
                B("Y el neutrófilo sigue la misma lógica, con un código inflamatorio: rueda sobre la E y la P-selectina, la CXCL8 activa sus integrinas, LFA-1 se une a ICAM-1, y va al foco.", muestra=1, apartado="4.3 El neutrófilo y el linfocito B")]
# 5.3 Sinapsis: más corto
sin_ = T("La sinapsis inmunológica, vista")
sin_["beats"][4]["texto"] = "La sinapsis sirve para activar, porque concentra la señal; para dirigir las citocinas o los gránulos justo hacia la otra célula; y se deshace cuando ya no hace falta."

# ----- Tema 15 -----
tv = T("El linfocito T virgen")
tv["items"] = [tv["items"][0], tv["items"][2], tv["items"][3], tv["items"][4]]
b = tv["beats"]; tv["beats"] = [b[0], b[2], b[3], b[4]]
for k, bb in enumerate(tv["beats"]): bb["muestra"] = k
tv["beats"][0]["texto"] = "El linfocito T virgen sale del timo con un TCR funcional, pero todavía no ha encontrado su antígeno: está en reposo, preparado para sobrevivir y buscar."
# 2.2: sin nombres de factores de transcripción
sg = T("IMPORTANTE: señal 1, señal 2")
for a in sg["actores"]:
    if a["id"] in ("nfat", "ap1", "nfkb"): a["texto"] = "factor de transcripción"; a["w"] = 190; a["tam"] = 12
sg["beats"][3]["texto"] = "Con las señales uno y dos se activan varios factores de transcripción que entran en el núcleo y, juntos, encienden el gen de la IL-2. No hace falta saberse los intermediarios."
sg["beats"][4]["texto"] = "Y CD28 además hace que se fabrique más IL-2 y durante más tiempo: la señal dos amplifica la señal uno."
sg["beats"][6]["texto"] = "Esa IL-2 hace que el linfocito sobreviva y prolifere: es la expansión clonal. Y como solo ocurre en el linfocito que reconoció el antígeno, se amplifica justo ese clon."
for a in sg["actores"]:
    if a["id"] == "exp": a["texto"] = "IL-2 + CD25 alto → expansión clonal"
# 2.4 / 2.5: CD40L, CTLA-4 y PD-1
lf = T("Licencia y frenos")
lf["items"] = [lf["items"][0], lf["items"][2], lf["items"][3]]
b = lf["beats"]; lf["beats"] = [b[0], b[2], b[3]]
for k, bb in enumerate(lf["beats"]): bb["muestra"] = k
quitar(T("La activación ocurre en oleadas"))   # 2.6: no lo pide
# 3.1: sin IL-23 ni STAT
cd4 = T("IMPORTANTE: los CD4 efectores")
cd4["filas"][2][1] = "**IL-6 + TGF-β**"
cd4["beats"][3]["texto"] = "Th17: IL-6 junto con TGF-beta. Factor, RORgamma-t. Fabrica IL-17 e IL-22: bacterias y hongos extracelulares en los epitelios. Su exceso, psoriasis."
# 3.2: sin STAT
th1 = T("IMPORTANTE: el Th1")
th1["beats"][2]["texto"] = "En el linfocito T, la IL-12 induce el factor de transcripción T-bet, que establece el programa Th1."
th1["beats"][6]["texto"] = "La secuencia completa, que es la que pide la profesora: patógeno intracelular, IL-12, T-bet, interferón gamma y CD40 ligando, activación clásica del macrófago."
# 3.3–3.8 sin STAT y sin Th9/Th22
dp = T("Los demás programas CD4")
dp["items"] = ["**Th2**: IL-4 → **GATA-3** → IL-4 (IgE), IL-5 (**eosinófilos**), IL-13 (moco, reparación)",
               "**Th17**: IL-6 + TGF-β → **RORγt** → IL-17 (**neutrófilos**) e IL-22 (barrera)",
               "**Tfh**: IL-6, IL-21 → **Bcl-6** → va al **folículo** y ayuda al B (CD40L, IL-21)",
               "**Treg**: **FoxP3**, CD25 alto; frenan con CTLA-4, IL-10/TGF-β y consumiendo IL-2",
               "Cada programa **se refuerza** e **inhibe** a los demás"]
dp["beats"] = [B("Pasamos al Th2, que también ha caído. Aparece frente a helmintos y alérgenos. Lo induce la IL-4, a través de GATA-3. Fabrica IL-4, que hace que el B produzca IgE; IL-5, que activa a los eosinófilos; e IL-13, que aumenta el moco y repara.", muestra=0, apartado="3.3 Th2: defensa frente a helmintos y alergia"),
               B("El siguiente es el Th17: lo inducen la IL-6 y el TGF-beta, a través de RORgamma-t, y fabrica IL-17, que recluta neutrófilos, e IL-22, que refuerza la barrera. Bacterias y hongos extracelulares.", muestra=1, apartado="3.4 Th17: bacterias y hongos extracelulares"),
               B("Después, los Tfh: se inducen con IL-6 e IL-21, a través de Bcl-6, que los lleva al folículo. Allí ayudan al linfocito B con CD40 ligando e IL-21: cambio de isotipo, afinidad y células plasmáticas.", muestra=2, apartado="3.6 Tfh: ayuda a los linfocitos B en el folículo"),
               B("Y por último, los que frenan: los Treg, con FoxP3 y mucho CD25. Frenan con CTLA-4, con IL-10 y TGF-beta, y consumiendo la IL-2. Ojo: TGF-beta con IL-2 da Treg, pero con IL-6 da Th17.", muestra=3, apartado="3.7 Treg: frenar la respuesta"),
               B("Y una idea que une a todos: cada programa se refuerza a sí mismo e inhibe a los demás. El interferón gamma frena el Th2, y la IL-4 frena el Th1.", muestra=4, apartado="3.8 Cada programa se refuerza a sí mismo e inhibe a los demás")]
# 4.1–4.2 más corto
cd8 = T("Del CD8 virgen al CTL")
cd8["items"] = ["1.er reconocimiento en el **ganglio** (DC, **MHC-I**, coestimulación) → se expande con **IL-2**",
                "2.º reconocimiento en el **tejido**: mata a la diana **sin coestimulación**",
                "A veces necesita la **ayuda del CD4** (CD40L **licencia** a la DC)"]
cd8["beats"] = [B("Empezamos por cómo se activa un CD8. Primero reconoce su antígeno en el ganglio, sobre una dendrítica que se lo presenta en el MHC de clase uno con coestimulación, y se expande gracias a la IL-2.", muestra=0, apartado="4.1 Del CD8 virgen al CTL"),
                B("Después, ya como CTL, lo reconoce en el tejido, sobre la célula diana, y la mata sin necesitar coestimulación.", muestra=1),
                B("Eso sí, muchas veces necesita ayuda: un CD4 da CD40 ligando a la dendrítica, la licencia, y así esta coestimula mejor al CD8.", muestra=2, apartado="4.2 La ayuda del CD4 y la presentación cruzada")]
# 4.3–4.5 CTL: sin ruta mitocondrial
ctl = T("IMPORTANTE: cómo mata el CTL")
ctl["actores"] = [a for a in ctl["actores"] if a["id"] != "mito"]
ctl["beats"][3]["texto"] = "Por esos poros entran las granzimas, y una vez dentro activan las caspasas, que desmontan la célula. Lo hacen directamente o a través de la mitocondria, pero no hace falta saberse las proteínas intermedias."
del ctl["beats"][4]
for b_ in ctl["beats"]:
    if "mueve" in b_: b_["mueve"].pop("mito", None)
# 4.7 sin TIM-3 ni LAG-3
ag = T("IMPORTANTE: el agotamiento")
ag["der"]["items"][1] = "Receptores inhibidores como **PD-1**"
ag["beats"][1]["texto"] = ag["beats"][1]["texto"].replace("como PD-1, TIM-3 y LAG-3", "como PD-1")
# 5: basta con la idea
otros = T("T γδ, iNKT y MAIT"); quitar(otros)
sec5 = next(e for e in E if e["tipo"] == "seccion" and e.get("titulo") == "Otros linfocitos T efectores")
sec5["beats"][0]["texto"] = "Antes de terminar, una idea rápida: hay linfocitos T especiales, los gamma-delta, los iNKT y los MAIT, que reconocen cosas distintas al péptido en el MHC y responden muy rápido. Con saber eso, basta."
sec5["_fijo"] = True
# 6: memoria más corta
mem = T("Memoria")
mem["beats"] = [B("Cuando la infección se acaba, la mayoría de los efectores mueren, y una parte queda como memoria: sobreviven gracias a la IL-7 y responden más rápido que un virgen.", apartado="6.1 De la expansión a la memoria"),
                B("Los de memoria central conservan CCR7 y CD62L y recirculan por los ganglios.", muestra=0, apartado="6.3 Tipos de memoria"),
                B("Los de memoria efectora los han perdido y patrullan los tejidos.", muestra=1),
                B("Y los residentes se quedan fijos en un tejido, con CD69.", muestra=2)]

# ---------- Transiciones habladas, como en una exposición (sin «punto 3 punto 2») ----------
SECC = {
 ("Tema 14", "1"): "Empezamos con el Tema 14, las moléculas de adhesión. Y lo primero es entender por qué moverse forma parte de la propia función inmunitaria.",
 ("Tema 14", "2"): "Vale. ¿Y dónde se produce ese encuentro entre el linfocito y su antígeno? En el ganglio linfático. Vamos a ver cómo se entra, cómo se coloca cada célula y cómo se sale.",
 ("Tema 14", "3"): "Ahora que sabemos a dónde van, la gran pregunta es cómo consiguen salir de la sangre. Esto es la extravasación, y es de lo más importante del tema.",
 ("Tema 14", "4"): "Con todo esto ya podemos entender algo clave: por qué cada linfocito va a un sitio distinto. Es lo que llamamos homing.",
 ("Tema 14", "5"): "Muy bien, el linfocito ya ha llegado a su sitio. Toca ver qué pasa cuando por fin contacta con la célula que le enseña el antígeno: la sinapsis inmunológica.",
 ("Tema 15", "1"): "Y con esto pasamos al Tema 15: cómo ese linfocito T se convierte en un linfocito efector. Empezamos por el principio, el linfocito virgen y su encuentro con el antígeno.",
 ("Tema 15", "2"): "Ahora viene lo que más se pregunta de este tema: la coestimulación, la IL-2 y la expansión clonal.",
 ("Tema 15", "3"): "Una vez expandido, el linfocito CD4 tiene que decidir en qué se convierte. Vamos con la diferenciación.",
 ("Tema 15", "4"): "Hasta aquí los CD4. Ahora pasamos a los CD8 y a su función citotóxica.",
 ("Tema 15", "5"): "Antes de terminar, un repaso rápido a unos linfocitos T un poco especiales.",
 ("Tema 15", "6"): "Y lo último: ¿qué queda cuando la infección se acaba? La memoria.",
}
PREF = {
 "1.2": "Y aquí entran en juego los órganos linfoides, que son la red de vigilancia y de encuentro.",
 "2.1": "Primero, cómo llegan.",
 "2.2": "Una vez dentro, cada célula tiene que colocarse en su zona, y para eso están las quimiocinas.",
 "2.3": "Y nos queda la última parte: cómo salen del ganglio.",
 "3.1": "Vamos primero con la idea general, porque es una secuencia de pasos.",
 "3.2": "Y ahora vamos a ver a cada protagonista por orden. Empezamos por las que frenan al leucocito: las selectinas.",
 "3.3": "Si las selectinas frenan, las integrinas son las que lo paran del todo.",
 "3.4": "Y un detalle sobre sus ligandos.",
 "3.5": "Ahora bien, ¿cómo pasa una integrina de cerrada a abierta?",
 "3.6": "Y para terminar la extravasación, nos falta el último paso: la diapédesis.",
 "4.1": "Empecemos por el caso más típico, el del linfocito virgen.",
 "4.2": "Pero es que, además, el efector no va a cualquier tejido.",
 "4.3": "Y el neutrófilo también tiene su código.",
 "5.2": "Y lo curioso es cómo se ordenan todas esas moléculas.",
 "5.3": "¿Y para qué sirve todo este montaje?",
 "1.2@15": "Pero antes de reconocer nada, el linfocito va probando.",
 "1.3": "Y cuando por fin encuentra su antígeno, se produce el priming.",
 "2.2@15": "Vale, ¿y qué pasa dentro del linfocito cuando recibe las dos señales?",
 "2.3@15": "Y aquí viene el truco para que se multiplique justo ese clon.",
 "2.4": "Además de CD28, hay otras parejas que ayudan.",
 "2.5": "Pero cuidado, porque toda activación necesita sus frenos.",
 "2.6": "Y todo esto no ocurre de golpe, sino por oleadas.",
 "3.2@15": "Y ahora vamos a verlos uno a uno, empezando por el más preguntado: el Th1.",
 "3.5@15": "Hay además dos programas menos clásicos.",
 "4.3@15": "Vale, ya convertido en CTL, ¿cómo mata?",
 "4.1@15": "Empezamos por cómo se activa un CD8.",
 "4.5": "Pero el CTL tiene otra forma de matar.",
 "6.2": "¿Y qué tienen de especial?",
 "6.3": "Y no todos son iguales: hay tres tipos.",
}
tema = ""
for e in E:
    tema = e.get("tema", tema)
    if e["tipo"] == "seccion" and (tema, e["numero"]) in SECC and not e.get("_fijo"):
        e["beats"][0]["texto"] = SECC[(tema, e["numero"])]
        continue
    for j, b in enumerate(e["beats"]):
        a = b.get("apartado") or (e.get("apartado") if j == 0 else None)
        if not a: continue
        num = a.split(" ")[0]
        T15_GEN = {"1.3", "2.4", "2.5", "2.6", "3.7", "3.8", "4.4", "4.5", "6.2", "6.3"}
        p_ = PREF.get(num) if tema == "Tema 14" else (PREF.get(f"{num}@15") or (PREF.get(num) if num in T15_GEN else None))
        if p_ and not b["texto"].startswith(p_):
            b["texto"] = p_ + " " + b["texto"]
# arreglos de enlace
for e in E:
    for b in e["beats"]:
        b["texto"] = b["texto"].replace("Y aquí la granzima tiene dos caminos. …y por ellos entran las granzimas al citoplasma, que activan la apoptosis por dos rutas.",
                                        "Por esos poros entran las granzimas al citoplasma, y aquí la granzima tiene dos caminos para activar la apoptosis.")
        b["texto"] = b["texto"].replace("Ahora bien, ¿cómo pasa una integrina de cerrada a abierta? Otra cosa que la profesora quiere que sepáis: cómo consiguen las quimiocinas aumentar la adhesión de las integrinas.",
                                        "Ahora bien, ¿cómo pasa una integrina de cerrada a abierta? Esto la profesora lo pide expresamente.")
        b["texto"] = b["texto"].replace("Y el agotamiento, que está en los dos exámenes oficiales.", "Y terminamos los CD8 con algo que está en los dos exámenes oficiales: el agotamiento.")
        b["texto"] = b["texto"].replace("Además de CD28, hay otras parejas que ayudan. Hay más parejas que refuerzan la respuesta. La más importante", "Además de CD28, hay otras parejas que refuerzan la respuesta. La más importante")
        b["texto"] = b["texto"].replace("Pero antes de reconocer nada, el linfocito va probando. Y como tiene que tocar", "Pero antes de reconocer nada, el linfocito va probando: como tiene que tocar")
        for a_, b_ in [
            ("Esto la profesora lo pide expresamente. Las integrinas son las manos del leucocito, y en reposo están cerradas: baja afinidad, casi no se unen a nada.", "Esto la profesora lo pide expresamente. Recordad: en reposo están cerradas y casi no se unen a nada."),
            ("la diapédesis. Y tras la adhesión firme", "la diapédesis. Tras la adhesión firme"),
            ("Pero es que, además, el efector no va a cualquier tejido. Además, el efector tiende a volver", "Pero es que, además, el efector no va a cualquier tejido: tiende a volver"),
            ("Y el neutrófilo también tiene su código. Y el neutrófilo sigue la misma lógica, con un código inflamatorio:", "Y el neutrófilo también tiene su código, uno inflamatorio:"),
            ("Pasamos al Th2. El Th2, que también ha caído. Aparece", "Pasamos al Th2, que también ha caído. Aparece"),
            ("El siguiente es el Th17. El Th17, frente a bacterias", "El siguiente es el Th17, frente a bacterias"),
            ("Y una idea que une a todos estos programas. Y cada programa", "Y una idea que une a todos estos programas: cada uno"),
            ("Pero cuidado, porque toda activación necesita sus frenos. Y el propio programa instala sus frenos.", "Pero cuidado, porque toda activación necesita sus frenos, y el propio programa los instala."),
            ("Y todo esto no ocurre de golpe, sino por oleadas. El linfocito no pasa de virgen a efector de golpe. En los", "Y todo esto no ocurre de golpe, sino por oleadas. En los"),
            ("Vale, ya convertido en CTL, ¿cómo mata? Ahora el CTL, el linfocito T citotóxico, otra pregunta que ha caído", "Vale, ya convertido en CTL, ¿cómo mata? Es otra pregunta que ha caído"),
            ("Primero, cómo llegan. Veamos el ganglio. Los linfocitos", "Primero, cómo llegan. Los linfocitos"),
            ("Y nos queda la última parte: cómo salen del ganglio. ¿Y cómo salen? Siguiendo", "Y nos queda la última parte: cómo salen del ganglio. Siguiendo"),
            ("Pero es que, además, el efector no va a cualquier tejido. Además, el código del efector", "Pero es que, además, el efector no va a cualquier tejido: su código"),
            ("Y ahora vamos a verlos uno a uno, empezando por el más preguntado: el Th1. Veamos el Th1 en acción, que ha caído varias veces.", "Y ahora vamos a verlos uno a uno, empezando por el más preguntado, que ha caído varias veces: el Th1."),
            ("Empecemos por el caso más típico, el del linfocito virgen. Esto es justo un ejemplo de pregunta", "Empecemos por el caso más típico, el del linfocito virgen, que es justo un ejemplo de pregunta"),
            ("Vamos primero con la idea general, porque es una secuencia de pasos. La extravasación es una secuencia en la que", "Vamos primero con la idea general. La extravasación es una secuencia en la que"),
        ]:
            b["texto"] = b["texto"].replace(a_, b_)


g = {"nombre": "inmuno_t14_15", "marca": "Inmunología · Temas 14-15",
     "voz": {"motor": "edge", "voz": "es-ES-AlvaroNeural", "velocidad": "+5%"}, "escenas": E}
json.dump(g, open(os.path.join(AQUI, "guion.json"), "w"), ensure_ascii=False, indent=1)
pal = sum(len(b["texto"].split()) for e in E for b in e["beats"])
n_apt = sum(1 for e in E for j, b in enumerate(e["beats"]) if b.get("apartado") or (j == 0 and e.get("apartado")))
print(f"{len(E)} escenas, {sum(len(e['beats']) for e in E)} frases, {pal} palabras, {n_apt} apartados")
