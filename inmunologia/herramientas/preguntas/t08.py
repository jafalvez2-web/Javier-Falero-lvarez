SEC = 7
TIT = "TEMA 8 · GENERACIÓN DE LA DIVERSIDAD DE LOS LINFOCITOS B Y T"
DEV = r"""
H2: 7.1 Recombinación V(D)J
X: Ha caído en: E19 (pregunta corta), DES, PT1 y PT2 (4-5 veces). De las más repetidas.
N: En los apuntes: apartados 1.1, 3.1, 4.1, 4.2, 4.4 y 4.5.
N: Respuesta sacada de tus apuntes (300-350 palabras, lo que da para 1,5 puntos).
P: No hay genes suficientes para codificar un receptor distinto en cada linfocito, así que el gen de la región variable está **a trozos**. Hay tres tipos de **segmentos génicos**: **V** (variable), **D** (diversidad), que solo existe en la cadena pesada de las Ig y en la β y la δ del TCR, y **J** (unión). Cada linfocito, mientras madura y antes de ver ningún antígeno, elige **al azar** un segmento de cada tipo y los empalma cortando el ADN intermedio. El cambio es **permanente** y lo hereda todo el clon. En la **cadena pesada** se une primero **D con J** (pro-B temprana) y después **V con DJ** (pro-B tardía); la **ligera** une directamente **V con J** en la pre-B pequeña.
P: Hacen falta dos elementos. Las **recombinasas RAG1/RAG2**, un heterodímero con actividad **endonucleasa** que solo se expresa en linfocitos en desarrollo; RAG1 tiene el centro catalítico y RAG2 es regulador. Y las **secuencias señal de recombinación (RSS)**, que flanquean cada segmento y tienen un **heptámero**, un **espaciador de 12 o 23 pb** y un **nonámero**. Se cumple la **regla 12/23**: solo se une una RSS de 12 con una de 23. En la pesada, V y J llevan RSS de 23 y D de 12 a ambos lados, de modo que **V no puede unirse directamente a J** y el D queda siempre en medio. Además, el locus tiene que tener la **cromatina accesible**.
P: El mecanismo tiene **cinco etapas**. **(1) Sinapsis:** RAG alinea una RSS-12 y una RSS-23 y el ADN intermedio forma un bucle. **(2) Corte:** RAG corta entre el heptámero y el segmento; los **extremos codificantes** quedan en **horquilla** y los de señal, romos. **(3)** **Ku70/Ku80** protege los extremos y recluta la **ADN-PKcs**; los extremos de señal se unen de forma precisa. **(4)** **Artemis**, activada por la ADN-PK, **abre las horquillas** en un punto al azar y genera los **nucleótidos P**, palindrómicos. **(5)** La **TdT** añade hasta 20 **nucleótidos N** sin molde, algunas nucleasas quitan otros y la **ADN ligasa IV con XRCC4** sella. La **unión codificante es imprecisa**, y esa es la gran fuente de diversidad.
P: Si los segmentos tienen la misma orientación, el ADN intermedio se pierde como un **círculo** (deleción); si es opuesta, se **invierte**.

H2: 7.2 Función de RAG-1/RAG-2 y mecanismos que generan la diversidad de los linfocitos B
X: Ha caído en: PT2 (como "función de RAG-1/RAG-2 y mecanismos de diversidad").
N: En los apuntes: apartados 4.1, 6 y 7.4.
N: Respuesta sacada de tus apuntes (300-350 palabras, lo que da para 1,5 puntos).
P: **RAG1 y RAG2** (genes activadores de la recombinación) forman un heterodímero con actividad **endonucleasa** que inicia la **recombinación V(D)J**. RAG1 tiene el centro catalítico y RAG2 es el componente regulador esencial. Reconocen las **RSS** (heptámero, espaciador de 12 o 23 pb y nonámero), alinean dos segmentos según la **regla 12/23** y cortan el ADN en el límite entre el heptámero y el segmento, dejando los extremos codificantes en **horquilla**. Solo se expresan en los **linfocitos en desarrollo**, por eso solo ellos reordenan su ADN. En el linfocito B se expresan en **dos momentos**: en la pro-B, para la cadena pesada, y de nuevo en la **pre-B pequeña**, para la ligera.
P: Los linfocitos B generan su diversidad con **tres mecanismos**. El primero es la **diversidad combinatoria**, que sale de combinar piezas al azar a dos niveles: la combinación de **segmentos V, D y J** (unas 5.000-6.000 combinaciones VDJ en la pesada y unas 300 VJ en las ligeras κ y λ) y el **emparejamiento de cadenas pesadas y ligeras**, que da alrededor de **1,5 millones** de parejas.
P: El segundo, el que **más aporta**, es la **diversidad de unión**. Las uniones V-D, D-J y V-J no son exactas, por tres causas: los **nucleótidos P**, que aparecen cuando **Artemis** abre las horquillas en un punto asimétrico; los **nucleótidos N**, que añade la **TdT** al azar y sin molde (hasta 20), y que abundan más en la pesada porque la TdT solo se expresa en la fase pro-B; y la **eliminación de nucleótidos** por nucleasas. Toda esta variabilidad se concentra en la unión, que es justo donde está la **CDR3**. Las **CDR1 y CDR2** están codificadas dentro del segmento V y solo varían según el V elegido; por eso la CDR3 es la más variable.
P: Los dos primeros ocurren en la médula y **antes del contacto con el antígeno**. El tercero, la **hipermutación somática**, ocurre **después de la activación**, en el **centro germinal**: la enzima **AID** introduce **mutaciones puntuales** en los genes V ya reordenados, y se seleccionan las que aumentan la afinidad (**maduración de la afinidad**). Los TCR no sufren hipermutación.

H2: 7.3 La proteína AID y el cambio de isotipo de las inmunoglobulinas
X: Ha caído en: PT1 y PT2 ("proteína AID y sus funciones") y PT2 ("cambio de isotipo").
N: En los apuntes: apartados 6.4, 7.1, 7.3 y 7.4.
N: Respuesta sacada de tus apuntes (300-350 palabras, lo que da para 1,5 puntos).
P: La **AID** (citidina desaminasa inducida por activación) es una enzima que solo se expresa en los **linfocitos B activados** del **centro germinal**. Actúa sobre el **ADN monocatenario** y convierte **citosinas (C) en uracilos (U)**, un "error" que no debería estar en el ADN. Después la **UNG** (uracil-ADN glicosilasa) quita el uracilo y la **APE1** corta el esqueleto en ese hueco. Según dónde actúe, tiene **dos funciones**.
P: La primera es la **hipermutación somática**: actúa sobre los **genes V reordenados** y la reparación imperfecta de los uracilos deja **mutaciones puntuales**. Las que aumentan la afinidad se seleccionan, y eso es la **maduración de la afinidad**. La segunda es el **cambio de isotipo**: actúa sobre las **regiones S** (switch) y las muchas mellas en las dos hebras dan **roturas de doble cadena**, que se reparan uniendo dos regiones S.
P: El **cambio de isotipo** consiste en sustituir la **región constante de la cadena pesada** manteniendo el **mismo VDJ**, es decir, la misma especificidad, para cambiar la **función efectora** del anticuerpo. Solo ocurre después de que el B haya sido **estimulado por el antígeno**, y lo dirigen las **citoquinas de los linfocitos T**, que deciden qué región S se transcribe. Es una **recombinación no homóloga** entre las regiones S, que están delante de cada gen C excepto del Cδ. Tiene cinco pasos: **(1)** se transcribe la región S y se forman **lazos R** de ADN monocatenario; **(2)** la **AID**, la **UNG** y la **APE1** introducen mellas en las dos hebras; **(3)** la **ADN-PK** y otras proteínas inician la reparación de la rotura de doble cadena; **(4)** se unen la región **Sμ** y la región S elegida y se **escinde el ADN intermedio** como un círculo; **(5)** el gen C elegido queda pegado al VDJ y la célula fabrica, por ejemplo, **IgE** con la misma región variable. Como el ADN intermedio se pierde, el cambio es **irreversible**.
P: No hay que confundirlo con la **coexpresión de IgM e IgD** del B maduro virgen, que no es un cambio de isotipo: se hace por **splicing alternativo** de un transcrito largo, sin recombinación. Las clases resultantes difieren en su función: la **IgM** activa mejor el complemento, la **IgG** atraviesa la placenta, la **IgE** se une a mastocitos y la **IgA** está en las mucosas.

H2: 7.4 Desarrollo del linfocito B en la médula y el receptor pre-B
X: Ha caído en: PT2 ("receptor pre-B"). El desarrollo del linfocito B cae en PT1 y PT2 (se combina con el Tema 6).
N: En los apuntes: apartados 1.2, 5.1, 5.2, 5.3 y 8.
N: Respuesta sacada de tus apuntes (300-350 palabras, lo que da para 1,5 puntos).
P: El desarrollo del linfocito B en la **médula ósea** va ligado a los reordenamientos: cada etapa se define por el gen que reordena y lo que expresa. La **pro-B temprana** une **D con J** de la cadena pesada y la **pro-B tardía** une **V con DJ**, lo que completa la región variable y permite sintetizar la **cadena pesada μ**. La **pre-B grande** expresa el **receptor pre-B**, prolifera y después pasa a **pre-B pequeña**, que vuelve a expresar RAG y reordena la **ligera** (V-J), primero la **κ** y, si falla, la **λ**. Con una ligera productiva se forma la **IgM** de superficie del **B inmaduro**, que pasa la **selección**. Después sale como B transicional y madura en el bazo como **B maduro virgen IgM+ IgD+**.
P: El **pre-BCR** está formado por la **cadena μ** unida a la **cadena ligera sustituta**, formada por **VpreB y λ5**, que son invariables, y por las moléculas señalizadoras **Igα e Igβ** (CD79a y CD79b), con **ITAM**, porque la Ig casi no tiene cola. Sus funciones son: dirigir la transición de **pro-B a pre-B**; **confirmar** que el reordenamiento de la pesada es funcional; producir la **exclusión alélica**, es decir, detener los reordenamientos de la pesada en el otro cromosoma, bajando RAG y cerrando la cromatina del locus; inducir **supervivencia y proliferación**; y, después, permitir que RAG se reexprese para reordenar la **ligera**. Al madurar, se apaga la cadena sustituta. En ratones sin λ5 no se forma y hay células con dos pesadas productivas. La señal del pre-BCR necesita la **tirosina cinasa de Bruton (Btk)**; sus mutaciones causan la **agammaglobulinemia ligada al X**, en la que los B se bloquean en la fase pre-B y no hay anticuerpos.
P: El **B inmaduro** que reconoce lo propio pasa por la **tolerancia central**: si reconoce una molécula **multivalente**, sufre **deleción clonal** o **edición del receptor**, que reordena de nuevo la ligera; si es **soluble**, queda **anérgico**; y si la afinidad es baja, queda **ignorante**. Como la unión es imprecisa, el rendimiento es bajo: menos de la mitad de las células llega a B inmaduro y la mayoría muere por apoptosis en la médula.

H2: 7.5 Mecanismos que generan la diversidad del TCR y diferencias con las inmunoglobulinas
X: Ha caído en: PT2.
N: En los apuntes: apartados 9.2, 9.3, 9.4 y 9.6.
N: Respuesta sacada de tus apuntes (300-350 palabras, lo que da para 1,5 puntos).
P: Los precursores T salen de la médula ósea, llegan al **timo** empujados por **Notch-1 y GATA-3** y allí reordenan los genes del TCR. La organización es parecida a la de las Ig: la **cadena α** tiene solo **V y J** (como la ligera), unos 70 V y 61 J, y un solo C; la **cadena β** tiene **V, D y J** (como la pesada). Siguen la **regla 12/23** con la misma maquinaria (RAG, TdT…).
P: El orden es el mismo que en el B: primero la cadena con D y después la cadena sin D. La **β** hace dos uniones, **D-J y V-DJ**, y cuando es productiva sale a la superficie con la **cadena pTα** formando el **pre-TCR**, junto con CD3 y ζ. El pre-TCR produce **exclusión alélica** de la β, **proliferación**, expresión de **CD4 y CD8**, de modo que la célula pasa a **doble positiva**, y el inicio del reordenamiento de la **α**, que hace una unión **V-J**.
P: Los **mecanismos de diversidad** son los mismos que en el B **menos la hipermutación**. La **diversidad combinatoria** sale de los segmentos V, D y J elegidos al azar y del **emparejamiento de α con β**. La **diversidad de unión** se debe a que las uniones son imprecisas: se añaden **nucleótidos P y N** en cada punto de unión, y además los segmentos **D del TCR pueden leerse en los tres marcos de lectura**, lo que da tres secuencias de aminoácidos distintas con el mismo D. Como en las Ig, la **CDR1 y la CDR2** están codificadas en el segmento V y la **CDR3** en la unión, que es la más variable.
P: Las **diferencias con las Ig** son dos. La **diversidad potencial del TCR es mayor**, sobre todo por el mayor número de **segmentos J** de la cadena α, y el repertorio antes de la selección llega a unas **10¹⁶ especificidades**. Los TCR **no sufren hipermutación somática** ni **cambio de isotipo**, así que su afinidad no madura tras reconocer el antígeno.

H2: 7.6 Maduración de los timocitos y selección tímica
X: Pregunta de práctica, pero entra en las preguntas de desarrollo de los T (y el timo cayó en E19).
N: En los apuntes: apartados 10 y 11.
N: Respuesta sacada de tus apuntes (300-350 palabras, lo que da para 1,5 puntos).
P: Los precursores llegan de la médula al **timo** sin CD3, CD4 ni CD8, y las **células epiteliales corticales** les dan **IL-7**. Pasan por tres fases. Los **doble negativos (DN)** se subdividen por CD44 y CD25 de DN1 a DN4; en **DN3** reordenan la β y forman el **pre-TCR**, o bien reordenan γ y δ y se hacen **T γδ**. Los **doble positivos (DP)**, CD4+ CD8+, reordenan la α, expresan el TCR αβ y pasan la selección, que superan **menos del 5 %**. Los **simple positivos (SP)** pierden uno de los correceptores, aumentan el TCR y salen a la periferia.
P: La **selección tímica** busca linfocitos **útiles**, que vean el MHC propio, y **seguros**, que no ataquen lo propio. La **selección positiva** ocurre en la **corteza**, entre los DP y las **células epiteliales corticales**: solo sobreviven los timocitos que reconocen **con baja afinidad** el MHC propio con péptido propio, y los que no lo reconocen mueren por falta de señal. Además decide el linaje: si el TCR reconoce **MHC II**, el timocito queda **CD4+**; si reconoce **MHC I**, queda **CD8+**. La **selección negativa** ocurre sobre todo en la **médula** y la unión corticomedular, frente a células dendríticas, macrófagos y **células epiteliales medulares**: los que reconocen lo propio con **gran avidez** mueren por apoptosis. Es la base de la **tolerancia central**. La regla es: no reconoce nada, muere; reconoce débilmente, sobrevive; reconoce con fuerza, muere o se hace Treg.
P: Para eliminar a los T que reconocen proteínas de otros tejidos, como la **insulina**, las células epiteliales medulares expresan el gen **AIRE**, que induce en ellas proteínas propias de otros órganos. Sus mutaciones causan el **APECED** (síndrome autoinmune poliglandular tipo I). Los timocitos que reconocen lo propio con **afinidad intermedia** se convierten en **Treg naturales**, que dependen de **FoxP3**, expresan mucho **CD25** y CTLA-4 y controlan a los autorreactivos que escapen.
P: Los T maduros salen del timo siguiendo el gradiente de **esfingosina-1-fosfato (S1P)**, alto en la sangre y la linfa, gracias a su receptor **S1PR1**. En la periferia actúa la **tolerancia periférica**: **anergia** (antígeno sin coestimulación), **supresión** por Treg y **deleción** por muerte inducida por activación.
"""

EX = [
("m", "Maquinaria de la recombinación y del cambio de clase", [
 ("Endonucleasa que reconoce las RSS y deja horquillas", "RAG1/RAG2"),
 ("Heterodímero que protege los extremos rotos y recluta una cinasa", "Ku70/Ku80"),
 ("Nucleasa que abre las horquillas y genera nucleótidos palindrómicos", "Artemis"),
 ("Añade nucleótidos sin molde; solo en la fase pro-B", "TdT"),
 ("Sella los extremos codificantes", "ADN ligasa IV con XRCC4"),
 ("Convierte citosinas en uracilos en el centro germinal", "AID"),
 ("Quita el uracilo del ADN", "UNG"),
 ("Corta el esqueleto en el hueco que deja el uracilo", "APE1"),
 ("Cinasa cuya mutación bloquea a los B en la fase pre-B", "Btk"),
 ("Hace que las células epiteliales medulares expresen insulina", "AIRE"),
], ["Notch-1", "FoxP3", "Lck", "Ikaros"]),
("r", "¿Linfocito B, linfocito T o los dos?", ["Solo el B", "Solo el T", "Los dos"], [
 ("Siguen la regla 12/23", 2),
 ("Hipermutación somática en el centro germinal", 0),
 ("Un segmento D puede leerse en los tres marcos de lectura", 1),
 ("Prerreceptor con una cadena sustituta invariable", 2),
 ("El prerreceptor induce la expresión de CD4 y CD8", 1),
 ("Cambio de isotipo dirigido por citoquinas", 0),
 ("Edición del receptor en la cadena ligera", 0),
 ("La CDR3 está en la unión y es la más variable", 2),
 ("Exclusión alélica tras el prerreceptor", 2),
 ("Una cuarta región hipervariable donde se unen superantígenos", 1),
 ("Coexpresión de dos isotipos por splicing alternativo", 0),
 ("Selección positiva en la corteza", 1),
]),
("m", "Etapas y procesos de la maduración", [
 ("Une D con J de la cadena pesada", "Pro-B temprana"),
 ("Expresa VpreB-λ5 con la μ y prolifera", "Pre-B grande"),
 ("Reexpresa RAG y reordena κ y, si falla, λ", "Pre-B pequeña"),
 ("IgM en superficie; aquí actúa la selección negativa", "B inmaduro"),
 ("Timocito CD44 bajo CD25+ que reordena la β", "DN3"),
 ("Timocito CD4+ CD8+ que reordena la α", "Doble positivo"),
 ("B autorreactivo frente a un antígeno soluble", "Anergia"),
 ("B que reconoce con baja afinidad sin entrecruzar sus BCR", "Ignorancia clonal"),
 ("Timocito que reconoce lo propio con afinidad intermedia", "Treg natural"),
 ("Lípido cuyo gradiente saca a los T del timo", "S1P"),
], ["B transicional", "DN1", "Edición del receptor", "IL-7"]),
]

TEST = [
("En la cadena pesada, el primer reordenamiento es:", ["D con J", "V con D", "V con J", "V con DJ", "C con J"], 0, "Pro-B temprana D-J; pro-B tardía V-DJ."),
("Una RSS está formada por:", ["Heptámero, espaciador de 12 o 23 pb y nonámero", "Nonámero, espaciador y octámero", "Solo un heptámero", "Un promotor y un potenciador", "Una región S"], 0, "Lo que importa del espaciador es su longitud."),
("La regla 12/23 impide en la cadena pesada:", ["La unión directa de V con J", "La unión de D con J", "La unión de V con DJ", "La unión de señal", "La acción de la TdT"], 0, "V y J llevan RSS de 23."),
("Los nucleótidos P se deben a:", ["La apertura asimétrica de las horquillas por Artemis", "La TdT", "La AID", "La UNG", "La ligasa IV"], 0, "Los N los añade la TdT sin molde."),
("La cadena pesada tiene más nucleótidos N que la ligera porque:", ["La TdT solo se expresa en la fase pro-B", "La ligera no tiene RSS", "RAG solo se expresa en la pro-B", "La ligera se reordena en el centro germinal", "La pesada sufre hipermutación"], 0, "La ligera se reordena en la pre-B pequeña, sin TdT."),
("La cadena ligera sustituta del pre-BCR está formada por:", ["VpreB y λ5", "Igα e Igβ", "pTα", "CD79a y λ", "κ y λ"], 0, "Igα e Igβ son las moléculas señalizadoras."),
("El mecanismo de diversidad que más aporta es:", ["La diversidad de unión", "La combinatoria de V, D y J", "El emparejamiento H-L", "La hipermutación somática", "El cambio de isotipo"], 0, "Se concentra en la CDR3."),
("La coexpresión de IgM e IgD se debe a:", ["Splicing alternativo de un transcrito largo", "Recombinación de cambio de clase", "Hipermutación", "Edición del receptor", "La AID"], 0, "No hay recombinación."),
("El cambio de isotipo es irreversible porque:", ["El ADN intermedio se escinde como un círculo", "La AID se degrada", "Las citoquinas desaparecen", "Cambia la región V", "Se pierde el promotor"], 0, "Solo puede ir hacia delante en el locus."),
("La diversidad potencial del TCR es mayor que la de las Ig sobre todo por:", ["El mayor número de segmentos J de la cadena α", "La hipermutación somática", "El cambio de isotipo", "Tener más segmentos C", "Su bivalencia"], 0, "Llega a unas 10¹⁶ especificidades antes de la selección."),
("La selección positiva:", ["Ocurre en la corteza y decide si el timocito queda CD4 o CD8", "Elimina a los que reconocen lo propio con fuerza", "Ocurre en la médula con AIRE", "Genera Treg naturales", "Afecta a los DN"], 0, "Sobreviven los que reconocen el MHC propio con baja afinidad."),
("Las mutaciones de AIRE causan:", ["APECED (síndrome poliglandular autoinmune tipo I)", "Agammaglobulinemia ligada al X", "Inmunodeficiencia combinada grave", "Síndrome de shock tóxico", "Hiper-IgM"], 0, "Fallo de la tolerancia central frente a proteínas de otros tejidos."),
("Los Treg naturales dependen del factor:", ["FoxP3", "T-bet", "GATA-3", "Pax5", "Notch-1"], 0, "Expresan mucho CD25 y dependen de la IL-2."),
]
