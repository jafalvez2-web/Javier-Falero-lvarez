SEC = 5
TIT = "TEMA 5 · INMUNIDAD INNATA: CÉLULAS NK, ILC Y NKT"
DEV = r"""
H2: 5.1 Linfocitos de la respuesta innata (ILC) y otros linfocitos innatos: origen, activación, diferenciación y moléculas efectoras
X: Ha caído en: E19 (pregunta larga), F21, DES, PT1 y PT2 (5 veces). Es la que más se repite del tema.
N: En los apuntes: apartados 1, 2, 10 y 13. En el DES la respuesta incluía de forma explícita las NK y las iNKT.
N: Respuesta sacada de tus apuntes (300-350 palabras, lo que da para 1,5 puntos).
P: Los **linfocitos innatos** son linfocitos que **no reordenan los genes del TCR ni del BCR**, así que no tienen un receptor específico de antígeno. Todos proceden del **precursor linfoide común (CLP)**, que está en el **hígado fetal** y después, en el adulto, en la **médula ósea**; su desarrollo lo dirigen **factores de transcripción**. El CLP da los linfocitos T y B y, además, el **precursor de las NK (NKP)** y el **precursor de las ILC (ILCP)**.
P: El ILCP da **tres tipos de ILC**, que se definen por las citoquinas que las activan y las que producen, y que **reflejan a los linfocitos T cooperadores**. Las ILC no son citotóxicas. Las **ILC1** se activan con **IL-12 e IL-18**, producen **IFN-γ y TNF-α**, activan a los macrófagos y equivalen a los **Th1**; actúan frente a microbios intracelulares, virus y tumores. Las **ILC2** se activan con **IL-25, IL-33 y TSLP**, producen **IL-4, IL-5, IL-9, IL-13 y anfirregulina**, que inducen moco, activación alternativa de los macrófagos y reparación tisular; equivalen a los **Th2** y actúan frente a parásitos grandes y alérgenos. Las **ILC3** se activan con **IL-1β e IL-23**, producen **IL-17, IL-22**, linfotoxina y GM-CSF, que favorecen la fagocitosis, los péptidos antimicrobianos y la supervivencia del epitelio; equivalen a los **Th17** y actúan frente a bacterias y hongos extracelulares.
P: Las **células NK** son el equivalente innato de los **linfocitos T CD8**. Son linfocitos grandes con gránulos, de fenotipo **CD56+ CD16+ CD3−**, que se activan con **IL-12, IL-15 e IL-18**. Sus moléculas efectoras son la **perforina y las granzimas**, que matan a las células infectadas, estresadas o tumorales, y el **IFN-γ**, que activa al macrófago. Su activación depende del **balance entre receptores activadores e inhibidores**, y con el **CD16** hacen **ADCC**.
P: Las **iNKT** combinan rasgos de T y de NK: son **CD3+ CD56+** y tienen un **TCR αβ invariante** (Vα24-Jα18). No reconocen péptidos sino **lípidos**, como la α-galactosilceramida, presentados por el **CD1d**. Se activan cuando la célula dendrítica les presenta lípidos en CD1d y, mediante **IFN-γ, IL-4 y CD40L**, potencian a las NK, maduran a las dendríticas y ayudan a los linfocitos B.

H2: 5.2 Vías de la apoptosis inducidas por las células citotóxicas
X: Ha caído en: PT1 y PT2 (2 veces). Sirve también para los linfocitos T CD8.
N: En los apuntes: apartado 11 (mecanismos apoptóticos) y apartado 6.
N: Respuesta sacada de tus apuntes (300-350 palabras, lo que da para 1,5 puntos).
P: La **apoptosis** es la muerte celular programada: una muerte **ordenada** en la que la célula se desmonta desde dentro y **no produce inflamación**. Las **células NK** matan a sus dianas, que son células infectadas por virus, células tumorales o células estresadas, por **dos vías** que son muy parecidas a las de los **linfocitos T CD8 citotóxicos**, y ambas terminan en apoptosis de la célula diana. Los restos que quedan pueden ser captados después por las **células dendríticas** para presentar los antígenos.
P: La primera es la **vía de los gránulos**. Cuando la NK reconoce a la diana, libera por **exocitosis** el contenido de sus gránulos citotóxicos: **perforina** y **granzimas**. La **perforina** se inserta en la membrana de la célula diana y se polimeriza formando un **poro**, igual que hace el componente **C9 del complemento** en el complejo de ataque a membrana. Por ese poro entran las **granzimas**, que son **proteasas** (enzimas que cortan proteínas). Una vez dentro, las granzimas activan la proteína **BID** y una **cascada de caspasas**, las enzimas que desmontan la célula. BID daña la **mitocondria**, lo que amplifica la señal, y la célula muere por apoptosis. Algunas granzimas también pueden matar por una vía **independiente de caspasas**.
P: La segunda es la **vía de los receptores de muerte**. La NK expresa en su membrana ligandos de muerte: el **FasL** y el **TRAIL**. El **FasL** se une al receptor **Fas** (CD95) de la célula diana, y el **TRAIL** se une a su propio receptor. Al unirse, el receptor de la diana recluta en su parte citoplasmática la proteína adaptadora **FADD**, que activa las **caspasas iniciadoras 8 y 10**. Estas activan a su vez las caspasas ejecutoras y la célula muere por apoptosis. Esta vía no necesita gránulos, solo el **contacto** entre las dos células.
P: Esquema para el examen. **Vía de los gránulos:** NK → perforina (poro) + granzimas → BID y caspasas → mitocondria → apoptosis. **Vía de los receptores de muerte:** FasL/TRAIL de la NK → Fas/receptor de TRAIL de la diana → FADD → caspasas 8 y 10 → apoptosis.

H2: 5.3 Receptores de las células NK y regulación de su actividad
X: Pregunta de práctica: no ha caído tal cual, pero es la base del tema y de la pregunta 5.1.
N: En los apuntes: apartados 4, 7, 9 y 10.
N: Respuesta sacada de tus apuntes (300-350 palabras, lo que da para 1,5 puntos).
P: La actividad de la NK depende del **balance entre señales activadoras e inhibidoras**. Sus receptores se dividen en dos grupos según reconozcan o no el **MHC de clase I**.
P: Los receptores que **no reconocen el MHC** son todos **activadores**: los **NCR** (NKp30, NKp44 y NKp46), que reconocen moléculas tumorales como el **B7-H6** y proteínas víricas, y el **CD16** (FcγRIIIA), que reconoce la IgG unida a una célula y media la **ADCC**. Pertenecen a la superfamilia de las inmunoglobulinas y casi no señalizan solos, por lo que se asocian a adaptadoras como la **DAP12** o la cadena **ζ**.
P: Los receptores que **reconocen el HLA de clase I** pertenecen a dos familias. Los **KIR** son de la superfamilia de las inmunoglobulinas: el **2D o 3D** indica el número de dominios Ig, la **L** (cola larga) indica que tienen un **ITIM** y son inhibidores, y la **S** (cola corta) indica que tienen una carga positiva en la transmembrana que les permite unirse a la **DAP12**, con **ITAM**, y son activadores. Los receptores de **tipo lectina** forman parejas **CD94/NKG2**: el **CD94/NKG2A** es inhibidor y el **CD94/NKG2C** es activador, y los dos reconocen el **HLA-E**. El **NKG2D** es activador, se asocia a la **DAP10** y reconoce **MIC-A y MIC-B**, proteínas parecidas al MHC I que aparecen en células infectadas, estresadas o tumorales.
P: La señal la deciden las **inmunotirosinas**: los **ITAM** reclutan **tirosina quinasas** que activan; los **ITIM** reclutan **fosfatasas** que quitan los fosfatos e inhiben. La **señal inhibidora es dominante**. Así hay cuatro situaciones: en la **tolerancia**, la célula sana tiene su HLA I y la NK no se activa; en el **propio inducido**, la célula conserva el HLA I pero tiene tantos ligandos de estrés que la NK la mata; en el **propio ausente**, la célula, por ejemplo tumoral o infectada, ha perdido el HLA I para escapar de los T CD8 y, si tiene algún ligando activador, la NK la mata; y en el **propio ausente sin muerte**, la célula no tiene HLA I ni ligandos activadores y no muere. La NK necesita que **falte el freno y haya una señal activadora**.

H2: 5.4 Subpoblaciones de células NK y diferencias con los linfocitos T
X: Pregunta de práctica: no ha caído tal cual.
N: En los apuntes: apartados 5, 6 y 12.
N: Respuesta sacada de tus apuntes (300-350 palabras, lo que da para 1,5 puntos).
P: Las NK son **CD16+ CD56+** y no expresan **CD3** ni **CD19**, que son los marcadores de los linfocitos T y B. Al activarse expresan **CD69 y CD25**. Son diversas, y hay **dos subpoblaciones principales** según la cantidad de **CD56 y CD16**.
P: Las **CD56bright** predominan en los **tejidos linfoides secundarios**, como los ganglios. Tienen poco o nada de CD16, no tienen KIR y tienen mucho **CD94/NKG2A**. Producen muchas **citoquinas inmunomoduladoras**, como el IFN-γ, y tienen **poca actividad citotóxica**. Las **CD56dim** predominan en la **sangre periférica**. Tienen mucho **CD16 y KIR**, mucha perforina y una **gran actividad citotóxica**, tanto natural como por ADCC, y producen pocas citoquinas. Son dos etapas de la **maduración**: las NK maduran de CD56bright a CD56dim, ganando KIR, CD16 y perforina, y las más maduras expresan **CD57**. Al madurar pierden capacidad de proliferar y ganan capacidad de matar.
P: Hay además **NK residentes en tejidos** (hígado, útero, riñón, intestino) con marcadores de residencia como **CD49a y CD103**. Las **dNK** de la decidua tienen función **reguladora y proangiogénica**: remodelan los vasos del útero, permiten la implantación de la placenta y favorecen la **tolerancia materno-fetal**. En infecciones aparecen las **NK adaptativas NKG2C+** en el citomegalovirus y las **NK CD56 negativas** en el VIH-1.
P: Frente a los **linfocitos T**, las NK son **citolíticas** y los T CD8 **citotóxicos**. La NK actúa de forma **inmediata** y el T de forma **retardada**, porque necesita expandirse (unos 4-5 días). La NK es **inespecífica y no clonal**; el T es **específico y clonal**. La NK no tiene memoria clásica, solo respuestas **memory-like** inducidas por IL-12, IL-15 e IL-18, LPS o CD16, y además inespecíficas; el T sí tiene memoria. Frente a lo propio, el **MHC I propio inhibe** a la NK, mientras que el T se activa con antígenos presentados en el MHC propio. Por eso la NK lisa células **sin MHC I** y el T lisa células que presentan antígeno.
"""

EX = [
("m", "¿Qué receptor de la NK es?", [
 ("Inmunoglobulina de dos dominios con cola larga e ITIM", "KIR2DL"),
 ("Inmunoglobulina con carga positiva en la transmembrana que se une a DAP12", "KIR2DS"),
 ("Heterodímero tipo lectina inhibidor que reconoce HLA-E", "CD94/NKG2A"),
 ("Heterodímero tipo lectina activador que reconoce HLA-E; expandido en el citomegalovirus", "CD94/NKG2C"),
 ("Lectina activadora asociada a DAP10 que ve MIC-A y MIC-B", "NKG2D"),
 ("Receptor de citotoxicidad natural que reconoce B7-H6", "NKp30"),
 ("FcγRIIIA, mediador de la ADCC", "CD16"),
 ("Receptor activador de la familia Ig, también llamado CD226", "DNAM-1"),
 ("Receptor inhibidor principal de la NK que no es KIR ni de tipo lectina", "PD-1"),
], ["CD1d", "CD64", "CD57"]),
("r", "¿ILC1, ILC2, ILC3 o NK?", ["ILC1", "ILC2", "ILC3", "NK"], [
 ("Se activa con IL-25, IL-33 y TSLP", 1),
 ("Produce IL-22 y es la equivalente innata de los Th17", 2),
 ("Equivalente innata de los T CD8; tiene perforina", 3),
 ("Produce IFN-γ y TNF-α, no es citotóxica y equivale a los Th1", 0),
 ("Produce anfirregulina y favorece la reparación tisular", 1),
 ("Se activa con IL-1β e IL-23", 2),
 ("Actúa frente a bacterias y hongos extracelulares", 2),
 ("Actúa frente a parásitos grandes y alérgenos", 1),
 ("Procede del NKP y no del ILCP", 3),
 ("Hace ADCC con el CD16", 3),
 ("Produce IL-5 e induce moco", 1),
]),
("m", "Moléculas y situaciones de las células citotóxicas innatas", [
 ("Forma un poro en la membrana de la diana, como el C9", "Perforina"),
 ("Proteasas que entran por el poro y activan BID", "Granzimas"),
 ("Adaptadora reclutada por Fas que activa las caspasas 8 y 10", "FADD"),
 ("Molécula no clásica que presenta α-galactosilceramida", "CD1d"),
 ("La célula tumoral pierde el HLA I y la NK la mata", "Propio ausente (missing-self)"),
 ("La célula conserva el HLA I, pero sobreexpresa ligandos de estrés y muere", "Propio inducido (induced-self)"),
 ("Marcador de las NK más maduras", "CD57"),
 ("Subpoblación de NK que predomina en los ganglios y produce citoquinas", "CD56bright"),
 ("NK de la decidua, proangiogénicas", "dNK"),
 ("Fosfatasas reclutadas por los ITIM", "PTP"),
], ["CD56dim", "Caspasa 1", "DAP10", "ZAP-70"]),
]

TEST = [
("Las ILC se diferencian de los linfocitos T en que:", ["No reordenan los genes del TCR ni del BCR", "No proceden del CLP", "No producen citoquinas", "Son siempre citotóxicas", "Expresan CD3"], 0, "No tienen receptor específico y no son citotóxicas."),
("El fenotipo típico de la NK es:", ["CD56+ CD16+ CD3−", "CD3+ CD56+", "CD19+ CD16+", "CD3+ CD4+", "CD56− CD16−"], 0, "CD3+ CD56+ sería una NKT."),
("Las ILC2 se activan con:", ["IL-25, IL-33 y TSLP", "IL-12 e IL-18", "IL-1β e IL-23", "IFN-γ", "IL-10 y TGF-β"], 0, "Producen IL-4, IL-5, IL-9, IL-13 y anfirregulina."),
("En la infección vírica, las NK alcanzan su pico hacia:", ["Los días 3-4", "El día 1", "El día 6", "El día 10", "El día 15"], 0, "Interferones de tipo I hacia el día 2, NK hacia el 3-4, T CD8 desde el 6 y anticuerpos hacia el 10."),
("El CD94/NKG2A:", ["Es inhibidor y reconoce HLA-E", "Es activador y reconoce MIC-A", "Se asocia a DAP12", "Media la ADCC", "Reconoce lípidos en CD1d"], 0, "El CD94/NKG2C también reconoce HLA-E, pero es activador."),
("Un KIR3DS:", ["Tiene tres dominios Ig, cola corta y es activador", "Tiene tres dominios Ig y un ITIM", "Es un receptor tipo lectina", "Reconoce HLA-E", "Se asocia a DAP10"], 0, "La carga positiva transmembrana le permite unirse a DAP12, con ITAM."),
("El NKG2D reconoce:", ["MIC-A y MIC-B", "HLA-E", "IgG", "B7-H6", "Lípidos en CD1d"], 0, "Se asocia a DAP10; es el principal inductor de lisis."),
("Una célula que ha perdido el HLA I pero no tiene ningún ligando activador:", ["No es lisada por la NK", "Es lisada por propio ausente", "Es lisada por propio inducido", "Es lisada por ADCC", "Activa a los T CD8"], 0, "La NK necesita que falte el freno y haya una señal activadora."),
("Las NK CD56dim:", ["Predominan en la sangre y son muy citotóxicas", "Predominan en los ganglios y producen muchas citoquinas", "No expresan CD16", "No tienen KIR", "Son las menos maduras"], 0, "Las CD56bright predominan en los ganglios y producen citoquinas."),
("El único FcγR inhibidor es:", ["FcγRIIB (CD32)", "FcγRI (CD64)", "FcγRIIIA (CD16)", "FcεRI", "FcαRI"], 0, "Tiene ITIM; está en monocitos, macrófagos y linfocitos B."),
("En la vía de los gránulos, la proteína que daña la mitocondria activada por las granzimas es:", ["BID", "FADD", "TRAIL", "Fas", "DAP12"], 0, "Después se activa la cascada de caspasas."),
("Las iNKT reconocen:", ["Glicolípidos presentados por CD1d", "Péptidos presentados por MHC I", "Péptidos presentados por MHC II", "PAMP con TLR", "IgG con CD16"], 0, "Tienen un TCR αβ invariante (Vα24-Jα18)."),
("En la colaboración NK-macrófago:", ["El macrófago produce IL-12 y la NK produce IFN-γ", "La NK produce IL-12 y el macrófago IFN-γ", "Los dos producen IL-10", "La NK fagocita los microbios", "El macrófago produce perforina"], 0, "El IFN-γ activa al macrófago para que mate a los microbios fagocitados."),
("Las NK memory-like:", ["Pueden inducirse con IL-12, IL-15 e IL-18 y su memoria es inespecífica", "Tienen receptores generados al azar", "Son específicas de un péptido", "Son CD3+", "Solo aparecen en la decidua"], 0, "La memoria de los T y B es específica de un péptido."),
]
