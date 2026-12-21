SEC = 8
TIT = "TEMAS 9 Y 10 · MHC Y PRESENTACIÓN DEL ANTÍGENO"
DEV = r"""
H2: 8.1 Defina y describa el mecanismo de la presentación cruzada (cross-presentation)
X: Ha caído en: E19 (pregunta corta), DES, PT1 y PT2 dos veces (5 veces). Es la más repetida del bloque.
N: En los apuntes: apartados 9.1, 10 y 11.
N: Respuesta sacada de tus apuntes (300-350 palabras, lo que da para 1,5 puntos).
P: La regla general de la presentación es que **dónde está el antígeno decide la vía**. Las proteínas del **citosol**, como las de un virus que se replica dentro de la célula, se degradan en el proteasoma y se presentan en **MHC de clase I** a los **T CD8**; los antígenos captados del **exterior** se degradan en vesículas y se presentan en **MHC de clase II** a los **T CD4**.
P: Esto plantea un problema. Para activar a un **T CD8 virgen** hace falta una **célula dendrítica**, que es la única APC con suficientes moléculas **coestimuladoras**. Pero si un virus no infecta a las dendríticas, sino solo, por ejemplo, a las células del hígado, la dendrítica solo lo vería **desde fuera**, lo captaría por fagocitosis y lo presentaría en MHC II a los CD4. Nunca activaría a los CD8, que son justo los que hacen falta para matar a las células infectadas.
P: La **presentación cruzada** soluciona este problema: la célula dendrítica **ingiere células infectadas por virus o células tumorales** y presenta sus antígenos en **MHC de clase I a los T CD8 vírgenes**. Se llama cruzada porque una célula presenta antígenos de **otra célula**, y porque el antígeno, siendo **extracelular**, se cruza a la **vía de clase I**. Es la excepción a la regla.
P: El mecanismo tiene seis pasos. **(1) Captación:** la dendrítica fagocita células infectadas, células tumorales, sus restos o antígenos víricos. **(2) Retrotranslocación:** en vez de degradarse en los lisosomas, las proteínas del fagosoma salen al **citosol**. **(3) Degradación** en el **proteasoma**, como cualquier proteína citosólica. **(4) Transporte por TAP** al retículo y **carga en el MHC I** recién sintetizado, en el complejo de carga con tapasina y calreticulina. **(5) Presentación** del complejo péptido-MHC I en la superficie, junto con las **moléculas coestimuladoras**, a un T CD8 virgen específico. **(6)** El T CD8 se activa, **prolifera** y se convierte en **CTL**, que irá a matar a las células infectadas.
P: La misma dendrítica puede presentar también péptidos de ese antígeno en **MHC II a los T CD4** colaboradores, que a menudo hacen falta para una respuesta CD8 completa.
P: Esquema: **antígeno extracelular → fagosoma → citosol (retrotranslocación) → proteasoma → TAP → RE → MHC I → T CD8 virgen → CTL**.

H2: 8.2 Procesamiento y presentación de antígenos a los linfocitos T CD8
X: Ha caído en: F21 (pregunta corta), PT1 y PT2 (3 veces).
N: En los apuntes: apartados 10.1 a 10.6.
N: Respuesta sacada de tus apuntes (300-350 palabras, lo que da para 1,5 puntos).
P: El **MHC de clase I** está en **casi todas las células nucleadas**, así que cualquier célula puede enseñar a los **T CD8** lo que tiene dentro. Los péptidos proceden de **proteínas del citosol**: proteínas propias, proteínas de **virus** o bacterias que se replican dentro, proteínas **tumorales** y, en la presentación cruzada, antígenos fagocitados que pasan al citosol.
P: **Paso 1, el proteasoma.** Las proteínas se marcan con **ubiquitina** y se degradan en el **proteasoma**, un barril de 28 subunidades en cuatro anillos de siete (α-β-β-α): los anillos **β** cortan y los **α** hacen de puerta, con dos casquetes reguladores. El **IFN-γ** lo convierte en **inmunoproteasoma**: induce las subunidades **LMP2 y LMP7** y el activador **PA28**, que abre los extremos y produce péptidos de la longitud justa.
P: **Paso 2, el transporte por TAP.** El MHC I se fabrica en el **retículo endoplásmico**, así que los péptidos tienen que entrar en él. Lo hace **TAP**, un heterodímero **TAP1-TAP2** de la membrana del RE que **gasta ATP** y prefiere péptidos con extremo carboxilo **hidrofóbico o básico**, que son los que mejor se unen al MHC I.
P: **Paso 3, la carga en el RE.** La **cadena α** se pliega con la chaperona **calnexina** y se une a la **β2-microglobulina**. El MHC I vacío entra en el **complejo de carga de péptidos**: **TAP, tapasina, calreticulina y ERp57**. La **tapasina** lo sujeta junto a TAP y, si el péptido es largo, la aminopeptidasa **ERAP** lo recorta a **8-10 aminoácidos**. Cuando un péptido encaja, el MHC I se **estabiliza**, se suelta y sale del RE.
P: **Paso 4, la presentación.** El complejo viaja por el **Golgi** en vesículas hasta la membrana, donde lo reconoce el **TCR** del T CD8, con el **CD8** unido al dominio **α3**. Si el péptido es vírico o tumoral, el CTL **mata** a la célula. Los **IFN** aumentan la transcripción del MHC I, la β2-microglobulina, LMP2 y LMP7, la tapasina y TAP.
P: Algunos virus escapan con **inmunoevasinas**: **ICP47** del herpes simple y **US6** del citomegalovirus inhiben **TAP**, y **E19** del adenovirus retiene el MHC I en el RE.
P: Esquema: **proteína citosólica → ubiquitina → proteasoma → TAP → RE (tapasina, calreticulina, ERAP) → MHC I → Golgi → superficie → T CD8**.

H2: 8.3 Procesamiento del antígeno por la APC y presentación al linfocito T CD4
X: Ha caído en: DES, PT1 y PT2 (3 veces).
N: En los apuntes: apartados 12 y 13.3.
N: Respuesta sacada de tus apuntes (300-350 palabras, lo que da para 1,5 puntos).
P: El **MHC de clase II** solo se expresa de forma constitutiva en las **APC profesionales**: células dendríticas, macrófagos, linfocitos B y epitelio tímico; en otras células lo induce el **IFN-γ** a través de **CIITA**. Presenta a los **T CD4** péptidos de antígenos que están **en vesículas**: microbios que viven en vesículas, como las micobacterias, microbios **fagocitados** por un macrófago y proteínas que un linfocito B ha captado con su **BCR**.
P: **Paso 1, la degradación.** El antígeno entra por **endocitosis o fagocitosis**. En los endosomas tempranos, de pH neutro, las proteasas están inactivas, pero al **acidificarse** las vesículas se activan las **catepsinas**, que cortan el antígeno en péptidos. El linfocito B lo capta con su BCR de forma muy eficaz y presenta mucho péptido aunque haya poco antígeno.
P: **Paso 2, la síntesis del MHC II y la cadena invariante.** Las cadenas **α y β** del MHC II se ensamblan en el **RE** con la calnexina. Como el RE está lleno de péptidos que no le tocan, se unen a la **cadena invariante (Ii)**, que tiene dos funciones: **tapa la hendidura** para que no se ocupe antes de tiempo y **dirige** la molécula desde el RE y el Golgi hacia los **endosomas**.
P: **Paso 3, CLIP y HLA-DM.** En la vesícula ácida, las **catepsinas L y S** digieren la cadena invariante y solo queda un fragmento metido en el surco, el **CLIP**, que sigue impidiendo la entrada de péptidos. Entonces **HLA-DM**, una molécula parecida al MHC II que no presenta, cataliza la **liberación de CLIP** y deja sitio a un **péptido antigénico** de alta afinidad. **HLA-DO** inhibe a HLA-DM.
P: **Paso 4, la presentación.** El complejo péptido-MHC II, con péptidos de **13-18 aminoácidos** en un surco abierto, va a la membrana y lo reconoce el **TCR** del T CD4, con el **CD4** unido al dominio **β2**. El T CD4 activado coopera: activa al **macrófago** para que destruya lo que ha fagocitado o al **linfocito B** para que secrete anticuerpos.
P: A diferencia de la vía de clase I, aquí **no hay proteasoma ni TAP** y el surco lo protege la cadena invariante. Si falta CIITA aparece el **síndrome del linfocito desnudo**.
P: Esquema: **antígeno → endosoma ácido (catepsinas) → péptidos + MHC II-Ii → CLIP → HLA-DM → péptido-MHC II → T CD4**.

H2: 8.4 Estructura y función de las moléculas MHC
X: Ha caído en: PT2.
N: En los apuntes: apartados 1.3, 3, 4, 5 y 8.5.
N: Respuesta sacada de tus apuntes (300-350 palabras, lo que da para 1,5 puntos).
P: El **MHC** es un grupo de genes que codifica proteínas de membrana cuya **función** es **presentar péptidos a los linfocitos T**. Los T reconocen el péptido junto con una molécula MHC **propia**, lo que se llama **restricción por MHC**, establecida en la selección tímica. En el humano se llama **HLA** y está en el **brazo corto del cromosoma 6**, con tres regiones: **clase II** (DP, DQ, DR), **clase III** (complemento C4, C2 y factor B, y TNF) y **clase I** (B, C, A). Dentro del MHC están también **TAP, LMP, tapasina y HLA-DM**, que sirven para cargar los péptidos.
P: El **MHC de clase I** (HLA-A, B y C) es un heterodímero de una **cadena α** de unos 44 kD que atraviesa la membrana y la **β2-microglobulina**, codificada fuera del MHC (cromosoma 15), que no la atraviesa. Los dominios **α1 y α2** forman el **surco**: dos hélices α sobre un suelo de lámina β. Los dominios **α3** y la β2-microglobulina tienen plegamiento de Ig. El surco está **cerrado** y aloja péptidos de **8-10 aminoácidos**, sujetos por sus **extremos**. Está en casi todas las **células nucleadas** y presenta péptidos citosólicos a los **T CD8**.
P: El **MHC de clase II** (HLA-DR, DP y DQ) está formado por dos cadenas, **α y β**, que **atraviesan las dos la membrana**. Los dominios **α1 y β1** forman el surco, que, como viene de cadenas distintas, queda **abierto** por ambos extremos y aloja péptidos de **13-18 aminoácidos**, sujetos a lo largo del surco. Los dominios **α2 y β2** son de tipo Ig. Está en las **APC profesionales** y presenta péptidos de vesículas a los **T CD4**.
P: En los dos casos, el péptido se une mediante **residuos de anclaje** que encajan en huecos del surco, y cada alelo presenta péptidos distintos. Los **agretopos** miran al MHC y los **epitopos**, al TCR.
P: La **diversidad del MHC** se debe a cinco cosas: un **polimorfismo** muy amplio, concentrado en los dominios del surco; una elevada **poligenia**; la **expresión codominante** de los alelos de los dos progenitores; la **heterocigosis** frecuente; y, en la clase II, la combinación de cadenas α y β de distintos genes. Así es más difícil que un patógeno escape a todos los alelos.
"""

EX = [
("m", "Moléculas de las vías de presentación", [
 ("Subunidades inducidas por IFN-γ que forman el inmunoproteasoma", "LMP2 y LMP7"),
 ("Activador que abre los extremos del barril", "PA28"),
 ("Heterodímero del RE que gasta ATP", "TAP1-TAP2"),
 ("Sujeta el MHC I vacío junto al transportador", "Tapasina"),
 ("Recorta en el RE los péptidos demasiado largos", "ERAP"),
 ("Trímero que tapa el surco y dirige la molécula al endosoma", "Cadena invariante"),
 ("Fragmento que queda en el surco tras las catepsinas", "CLIP"),
 ("Molécula parecida al MHC II que no presenta y libera CLIP", "HLA-DM"),
 ("Inhibidor del intercambio de CLIP", "HLA-DO"),
 ("Transactivador cuya falta da el síndrome del linfocito desnudo", "CIITA"),
 ("Inmunoevasina del adenovirus que retiene el MHC I en el RE", "E19"),
], ["ICP47", "β2-microglobulina", "Calnexina", "Catepsina S"]),
("r", "¿Clase I, clase II o las dos?", ["MHC de clase I", "MHC de clase II", "Las dos"], [
 ("Surco formado por dominios de la misma cadena y cerrado", 0),
 ("Las dos cadenas atraviesan la membrana", 1),
 ("Presenta péptidos de 13-18 aminoácidos que sobresalen", 1),
 ("Se expresa en las plaquetas, pero no en los eritrocitos", 0),
 ("El péptido se sujeta por sus extremos N y C", 0),
 ("Está codificada en el cromosoma 6", 2),
 ("El correceptor se une al dominio β2", 1),
 ("Se carga en el RE en el complejo con calreticulina", 0),
 ("Su expresión aumenta con el IFN-γ", 2),
 ("Una de sus cadenas está codificada en el cromosoma 15", 0),
 ("Es muy polimórfica, salvo el gen DRA", 1),
 ("Interviene en la presentación cruzada", 2),
]),
("m", "Conceptos del MHC", [
 ("Aminoácidos del péptido que miran al surco", "Agretopo"),
 ("Combinación de alelos que viene en un solo cromosoma", "Haplotipo"),
 ("Varios genes de clase I y II con funciones parecidas", "Poligenia"),
 ("Se expresan a la vez los alelos del padre y de la madre", "Codominancia"),
 ("Clase I no clásica que reconoce el CD94/NKG2A", "HLA-E"),
 ("Ligandos de clase IC del NKG2D", "MIC-A y MIC-B"),
 ("Respuesta intensa frente al MHC de otra persona", "Alorreactividad"),
 ("Toxina que une por fuera el MHC II y la Vβ", "Superantígeno"),
 ("APC que capta con una Ig y presenta antígenos solubles", "Linfocito B"),
 ("Descubrieron la restricción por MHC propio", "Zinkernagel y Doherty"),
], ["Epitopo", "Genotipo", "HLA-F", "Medawar"]),
]

TEST = [
("El MHC humano está en:", ["El brazo corto del cromosoma 6", "El cromosoma 15", "El cromosoma 17", "El cromosoma 14", "El cromosoma X"], 0, "El H-2 del ratón está en el 17 y la β2-microglobulina humana en el 15."),
("El orden de las regiones del HLA en el cromosoma 6 es:", ["Clase II, clase III, clase I", "Clase I, clase II, clase III", "Clase III, clase I, clase II", "Clase I, clase III, clase II", "No tienen un orden fijo"], 0, "DP, DQ, DR → clase III → B, C, A."),
("La región de clase III codifica:", ["Factores del complemento y TNF", "HLA-A, B y C", "HLA-DR", "TAP y tapasina", "La β2-microglobulina"], 0, "C4A, C4B, C2, factor B, TNF y linfotoxina."),
("El epitopo T se caracteriza por ser:", ["Un péptido lineal, interno y anfipático", "Conformacional e hidrofílico", "Un polisacárido", "Accesible en la superficie de la proteína", "Soluble y sin MHC"], 0, "El epitopo B es accesible, hidrofílico y a menudo conformacional."),
("Los péptidos del MHC de clase I tienen:", ["8-10 aminoácidos", "13-18 aminoácidos", "Más de 25", "2-4", "Exactamente 20"], 0, "El surco está cerrado en los extremos."),
("TAP prefiere péptidos con extremo carboxilo:", ["Hidrofóbico o básico", "Ácido", "Glicosilado", "Fosforilado", "Con prolina"], 0, "Son los que mejor se unen al MHC I."),
("El IFN-γ induce en el proteasoma:", ["LMP2 y LMP7 y el activador PA28", "La cadena invariante", "HLA-DO", "La catepsina L", "La β2-microglobulina únicamente"], 0, "Forma el inmunoproteasoma."),
("ICP47 y US6:", ["Inhiben TAP", "Retienen el MHC I en el RE", "Liberan CLIP", "Inducen CIITA", "Activan a las NK"], 0, "E19 del adenovirus retiene el MHC I compitiendo con la tapasina."),
("En la presentación cruzada el antígeno pasa del fagosoma al citosol por:", ["Retrotranslocación", "Transcitosis", "Exocitosis", "Autofagia de MHC II", "Splicing alternativo"], 0, "Después va al proteasoma, a TAP y al MHC I."),
("La única APC que activa bien a los T vírgenes es:", ["La célula dendrítica", "El macrófago", "El linfocito B", "La célula epitelial", "El neutrófilo"], 0, "Tiene coestimuladores de forma constitutiva."),
("HLA-DM:", ["Cataliza la liberación de CLIP", "Corta la cadena invariante", "Transporta péptidos al RE", "Presenta lípidos", "Inhibe a HLA-DO"], 0, "HLA-DO es el que inhibe a HLA-DM."),
("El síndrome del linfocito desnudo se debe a la falta de:", ["CIITA", "TAP", "AIRE", "Btk", "RAG"], 0, "Sin MHC II no se activan los T CD4."),
("El polimorfismo del MHC se concentra en:", ["Los dominios que forman el surco", "La región transmembrana", "La β2-microglobulina", "La cola citoplasmática", "Los dominios de tipo Ig"], 0, "Los alelos se diferencian en qué péptidos pueden unir."),
]
