SEC = 6
TIT = "TEMA 7 · RECEPTOR DE ANTÍGENO DEL LINFOCITO T (TCR)"
DEV = r"""
H2: 6.1 El receptor TCR: estructura y función
X: Ha caído en: PT1 y PT2 (2 veces).
N: En los apuntes: apartados 3.1, 3.2, 3.3 y 4.2.
N: Respuesta sacada de tus apuntes (300-350 palabras, lo que da para 1,5 puntos).
P: El **TCR** es el receptor de antígeno del linfocito T. Se genera en el **timo** por **recombinación V(D)J**, gracias a las enzimas **RAG1 y RAG2**, de forma que cada clon tiene un receptor único. A diferencia del BCR, no ve el antígeno libre: reconoce **péptidos presentados en moléculas MHC** de otra célula, el MHC de clase I en los T CD8 y el de clase II en los T CD4.
P: Pertenece a la **superfamilia de las inmunoglobulinas** y tiene un plegamiento parecido al **fragmento Fab** de un anticuerpo. Es un **heterodímero** de dos cadenas distintas, **α y β** en la mayoría de los linfocitos, unidas por un **puente disulfuro** junto a la membrana. Cada cadena tiene un **dominio variable (V)** N-terminal y un **dominio constante (C)**, seguidos de un segmento corto conector, un dominio **transmembrana** con residuos **cargados positivamente** y una **cola citoplasmática muy corta**. Es **monovalente**: tiene un solo sitio de unión.
P: El reconocimiento lo hacen los dominios V, que tienen tres bucles hipervariables cada uno, las **CDR1, CDR2 y CDR3**, de modo que cada TCR tiene **seis CDR**. Se forma un **complejo trimolecular** TCR-péptido-MHC: la **CDR3**, la más variable, se coloca sobre el **centro del péptido**, que es la parte única del antígeno, y las **CDR1 y CDR2**, menos variables, contactan con los extremos del péptido y con las hélices α del MHC.
P: Como su cola es tan corta, el TCR **no puede enviar la señal solo**. Por eso forma el **complejo TCR** con las proteínas **CD3 y ζ**, que son iguales en todos los linfocitos T. El **CD3** tiene tres cadenas, **γ, δ y ε**, que forman las parejas **γε y δε**; cada cadena tiene un dominio Ig, un **residuo aspártico negativo** en la transmembrana, que se une por atracción de cargas a los residuos positivos del TCR, y **un ITAM**. La cadena **ζ** forma un homodímero **ζζ** con una cola larga de **tres ITAM** por cadena. En total hay **10 ITAM**.
P: Así, el complejo reparte sus **dos funciones**: el heterodímero αβ hace el **reconocimiento** del complejo péptido-MHC, y CD3 y ζ hacen la **señalización**. Al reconocer el ligando, **Lck** fosforila los ITAM y se une **ZAP-70**, que inicia la cascada.

H2: 6.2 Las tres señales de las APC para la expansión clonal y la diferenciación del linfocito T
X: Ha caído en: PT1 y PT2 (2 veces).
N: En los apuntes: apartados 2.1, 2.2 y 2.3.
N: Respuesta sacada de tus apuntes (300-350 palabras, lo que da para 1,5 puntos).
P: El linfocito T virgen sale del timo y recircula por la sangre y la linfa hasta los **órganos linfoides secundarios**, donde busca su antígeno. La principal **célula presentadora de antígeno (APC)** es la **célula dendrítica**, que ha atrapado el antígeno en los tejidos, lo ha **procesado** en péptidos y lo ha **cargado en moléculas MHC**: el **MHC de clase II** presenta a los **T CD4** y el **MHC de clase I** a los **T CD8**. Al encontrarse las dos células se forma la **sinapsis inmunológica**, y para activarse, expandirse y diferenciarse, el linfocito T necesita **tres señales**.
P: La **señal 1** es el **reconocimiento**: el **TCR** reconoce el complejo **péptido-MHC** de la célula dendrítica, con ayuda del correceptor **CD4 o CD8**, que se une al MHC. Esta señal da la **especificidad**.
P: La **señal 2** es la **coestimulación**: la molécula **CD28** del linfocito T se une a **B7 (CD80/CD86)** de la célula dendrítica, que la expresa cuando ha detectado microbios. Confirma que el antígeno viene de una **situación de peligro**, y sin ella el linfocito no se activa bien. Además, estabiliza el ARNm de la **IL-2**, que hace **proliferar** al linfocito (**expansión clonal**).
P: La **señal 3** son las **citoquinas** del ambiente, producidas por la célula dendrítica y otras células. Se unen a sus receptores en el T y deciden en qué tipo de **célula efectora** se diferencia, porque cada citoquina activa una proteína **STAT** y un **factor de transcripción maestro**. La **IL-12** activa **STAT4 y T-bet** y da **Th1**, que producen **IFN-γ** y se encargan de la inmunidad celular frente a patógenos intracelulares. La **IL-4** activa **STAT6 y GATA-3** y da **Th2**, que producen **IL-4, IL-5 e IL-13** y se encargan de la inmunidad humoral, los parásitos y la alergia. La **IL-6, IL-21, IL-23 y TGF-β** activan **STAT3 y RORγt** y dan **Th17**, que producen **IL-17 e IL-22**, causan inflamación y actúan frente a extracelulares. La **IL-2 y el TGF-β** activan **STAT5 y FOXP3** y dan **Treg**, que producen **IL-10 y TGF-β** y mantienen la tolerancia.
P: Esquema: **DC** → señal 1 (péptido-MHC / TCR) + señal 2 (B7 / CD28) + señal 3 (citoquina / STAT) → **IL-2 y expansión clonal** → Th1, Th2, Th17 o Treg.

H2: 6.3 La sinapsis inmunológica y la señalización del TCR hasta la IL-2
X: Pregunta de práctica: no ha caído tal cual, pero completa la 6.1.
N: En los apuntes: apartados 5, 6 y 7.
N: Respuesta sacada de tus apuntes (300-350 palabras, lo que da para 1,5 puntos).
P: Cuando un linfocito T virgen encuentra una APC con su complejo péptido-MHC se forma la **sinapsis inmunológica**, una interfaz estable que no es solo adhesión, sino una **plataforma de decisión**. Tiene tres capas: el **reconocimiento** (TCR con péptido-MHC y el correceptor **CD4 o CD8**); la **adhesión** (**LFA-1 con ICAM-1** y **CD2 con CD58**); y la **coestimulación** (**CD28 con B7**). Se organiza en anillos llamados **SMAC**: el **c-SMAC** central concentra el complejo TCR, los correceptores y CD28; el **p-SMAC** periférico tiene **LFA-1-ICAM-1**, que mantiene la unión firme; y del **d-SMAC** distal se apartan las moléculas grandes como **CD45**.
P: Los **correceptores** estabilizan la unión y llevan en su cola la cinasa **Lck**. El **CD4** es un monómero de cuatro dominios Ig que se une al dominio **β2 del MHC II**, y el **CD8** es un heterodímero αβ que se une al dominio **α3 del MHC I**.
P: La señal empieza cuando la fosfatasa **CD45** quita el fosfato inhibidor de **Lck y Fyn**. Al agruparse el TCR y los correceptores en las **balsas lipídicas**, la Lck **fosforila los ITAM** de CD3 y ζ. La cinasa **ZAP-70** se une por sus dominios **SH2** a los ITAM doblemente fosforilados y la Lck la activa. ZAP-70 fosforila las adaptadoras **LAT y SLP-76**, unidas por **GADS**, que hacen de plataformas y reclutan la **PLCγ1**, activada por la cinasa **Itk**. La PLCγ1 rompe el **PIP2** en **IP3 y DAG**.
P: De ahí salen **tres vías**. En la **vía del calcio**, el IP3 libera **Ca²⁺** del retículo, se abren los canales **CRAC** y el calcio activa la **calmodulina** y la **calcineurina**, que desfosforila **NFAT** para que entre en el núcleo. En la **vía de la PKC**, el calcio y el DAG activan la **PKCθ**, que activa **NF-κB**. En la **vía de Ras**, el DAG activa **Ras-GRP** y Ras, y la cascada de **MAP cinasas** acaba activando **AP-1** (c-Fos y c-Jun).
P: Los tres factores, **NFAT, NF-κB y AP-1**, convergen en el **promotor del gen de la IL-2** y de su receptor de alta afinidad, el **CD25**. La IL-2 hace proliferar al propio linfocito: es la **expansión clonal**.

H2: 6.4 TCR αβ frente a TCR γδ, y TCR frente a BCR
X: Pregunta de práctica: no ha caído tal cual.
N: En los apuntes: apartados 3.4, 3.5, 4.1 y 4.3.
N: Respuesta sacada de tus apuntes (300-350 palabras, lo que da para 1,5 puntos).
P: Hay **dos formas de TCR** con estructura parecida, las dos heterodímeros con una región variable y una constante en cada cadena. La decisión se toma en el **timo**: un timocito **doble negativo** (CD4− CD8−) puede reordenar las cadenas **γ y δ** y convertirse directamente en un linfocito **T γδ**, o bien reordenar antes la cadena **β**, expresar el **pre-TCR**, reordenar después la **α** y hacerse **doble positivo** con TCR αβ.
P: El **TCR αβ** predomina en la **sangre y los órganos linfoides**. Lo llevan los linfocitos **T CD4 y CD8**, reconoce **péptidos en MHC de clase I o II** y es la base de la respuesta adaptativa celular. Los **linfocitos T γδ** son **no convencionales**: son menos del **5 %** de los T y abundan en **epitelios y mucosas** (el 10 % de los intraepiteliales intestinales), donde vigilan las barreras como primera línea. Dan una respuesta **rápida de tipo innato**, la mayoría son **CD4− CD8−** y reconocen ligandos diversos, también **no peptídicos** como fosfoantígenos y lípidos, a menudo **sin restricción por el MHC** clásico. Pueden ser citotóxicos, producir citoquinas y algunos llevan **NKG2D**, que reconoce **MICA/MICB**.
P: El **TCR y el BCR** siguen la misma lógica: son receptores específicos de antígeno, con regiones variables y constantes y dominios Ig, generados por recombinación V(D)J. Pero el **BCR** reconoce **antígenos nativos** de cualquier tipo (proteínas, polisacáridos, lípidos) **sin MHC**, es **bivalente**, puede **secretarse** como anticuerpo y sufre **hipermutación somática** y **cambio de isotipo**. El **TCR** reconoce **péptidos en el MHC**, es **monovalente**, no se secreta ni tiene funciones efectoras propias, no cambia de isotipo y no madura su afinidad.
P: Esto explica que los **epítopos** sean distintos. Los anticuerpos reconocen epítopos de la **superficie** de la proteína plegada. El T reconoce **péptidos lineales**, que pueden venir del **interior** de la proteína, porque la APC la procesa; los del **MHC I** tienen unos **9 aminoácidos** (hendidura cerrada) y los del **MHC II** entre **11 y 17** (surco abierto). La excepción son los **superantígenos**, toxinas de estafilococos y estreptococos que, sin procesarse, unen por fuera la región **Vβ** del TCR con el **MHC II**, activan hasta el **20 %** de los T y causan el **síndrome de shock tóxico**.
"""

EX = [
("m", "Componentes del complejo TCR y de la sinapsis", [
 ("Heterodímero que hace el reconocimiento del péptido-MHC", "Cadenas α y β del TCR"),
 ("Cadenas con un ITAM cada una y un aspártico en la transmembrana", "CD3 γ, δ y ε"),
 ("Homodímero con tres ITAM por cadena y cola larga", "Cadena ζ"),
 ("Bucle que se coloca sobre el centro del péptido", "CDR3"),
 ("Zona del TCR donde se unen los superantígenos", "HV4 de la cadena β"),
 ("Correceptor monomérico de cuatro dominios Ig que se une a β2", "CD4"),
 ("Correceptor que se une al dominio α3 del MHC I", "CD8"),
 ("Fosfatasa del d-SMAC que activa Lck y Fyn", "CD45"),
 ("Pareja de adhesión del p-SMAC", "LFA-1 con ICAM-1"),
 ("Coestimulación del c-SMAC", "CD28 con CD80/CD86"),
], ["CD2 con MHC II", "CDR1", "CD1d", "Cadena ligera suplente"]),
("r", "¿Th1, Th2, Th17 o Treg?", ["Th1", "Th2", "Th17", "Treg"], [
 ("Factor maestro T-bet", 0),
 ("Se induce con IL-2 y TGF-β; usa STAT5", 3),
 ("Usa STAT3 y RORγt", 2),
 ("Produce IL-4, IL-5 e IL-13", 1),
 ("Inducido por la IL-12 de la célula dendrítica", 0),
 ("Expresa FOXP3 y produce IL-10", 3),
 ("Produce IL-17 e IL-22 y participa en la autoinmunidad", 2),
 ("Usa STAT6 y se encarga de los parásitos y la alergia", 1),
 ("Produce IFN-γ frente a patógenos intracelulares", 0),
 ("Alrededor del 5 % sale ya del timo en su forma natural", 3),
 ("Inducido por IL-6, IL-21 e IL-23", 2),
]),
("m", "Señalización del linfocito T", [
 ("Cinasa unida a CD4 y CD8 que fosforila los ITAM", "Lck"),
 ("Cinasa de la familia Syk que se une a los ITAM con sus SH2", "ZAP-70"),
 ("Adaptadora de membrana que crea puntos de anclaje", "LAT"),
 ("Proteína que une LAT y SLP-76", "GADS"),
 ("Enzima que rompe el PIP2 en IP3 y DAG", "PLCγ1"),
 ("Canales que dejan entrar más calcio al vaciarse el retículo", "CRAC"),
 ("Fosfatasa activada por calcio-calmodulina", "Calcineurina"),
 ("Factor que entra al núcleo cuando lo desfosforilan", "NFAT"),
 ("Factor formado por c-Fos y c-Jun", "AP-1"),
 ("Cadena α del receptor de alta afinidad de la IL-2", "CD25"),
], ["PKCθ", "Itk", "CD127", "Fyn"]),
]

TEST = [
("Hacia el linaje T empuja sobre todo:", ["Notch-1", "Pax5", "EBF", "E2A", "Id2"], 0, "Notch-1 junto con GATA-3; Id2 dirige a las ILC."),
("Un linfocito T de memoria central es:", ["CCR7+ CD45RA−", "CCR7+ CD45RA+", "CCR7− CD45RA+", "CCR7− CD45RA−", "CD3−"], 0, "Los vírgenes son CCR7+ CD45RA+."),
("El TCR es monovalente porque:", ["Tiene un solo sitio de reconocimiento del antígeno", "Tiene una sola cadena", "No tiene región constante", "Se secreta", "Solo tiene una CDR"], 0, "El BCR es bivalente."),
("¿Cuántos ITAM tiene un complejo TCR funcional?", ["10", "3", "6", "4", "12"], 0, "1 por cada cadena de CD3 (4) y 3 por cada ζ (6)."),
("La unión del TCR al CD3 se debe a:", ["Atracción entre cargas positivas del TCR y aspárticos negativos del CD3", "Puentes disulfuro", "Enlaces covalentes con ζ", "La unión de Lck", "Las CDR"], 0, "Es una unión no covalente."),
("Los péptidos que se unen al MHC de clase I suelen tener:", ["9 aminoácidos", "11-17 aminoácidos", "Más de 30", "2-3 aminoácidos", "Cualquier tamaño"], 0, "La hendidura del MHC I está cerrada en los extremos."),
("Los superantígenos:", ["Unen por fuera la Vβ del TCR con el MHC II sin procesarse", "Se procesan en el proteasoma", "Activan solo un clon", "Se unen al surco del MHC I", "Son lípidos presentados por CD1d"], 0, "Activan hasta el 20 % de los T y causan shock tóxico."),
("Un linfocito T CD8 efector puede ser estimulado por una célula diana con:", ["Solo 1-3 complejos péptido-MHC", "Al menos 10.000 complejos", "100-500 complejos", "Ningún complejo", "Solo MHC II"], 0, "Un T CD4 virgen necesita unos 10-50."),
("La restricción por MHC I o II la determina sobre todo:", ["El correceptor CD4 o CD8 que expresa el linfocito", "La secuencia del TCR", "El CD3", "La cadena ζ", "La IL-2"], 0, "La secuencia del TCR no decide la clase de MHC."),
("En el c-SMAC se concentra:", ["El complejo TCR-CD3, los correceptores y CD28", "LFA-1 e ICAM-1", "CD45", "Solo moléculas grandes", "Las integrinas"], 0, "El p-SMAC tiene LFA-1-ICAM-1 y del d-SMAC se aparta CD45."),
("La PKCθ activa el factor de transcripción:", ["NF-κB", "NFAT", "AP-1", "T-bet", "FOXP3"], 0, "Calcio + DAG → PKCθ → NF-κB."),
("La coestimulación B7-CD28:", ["Estabiliza el ARNm de los genes tempranos como la IL-2", "Es la señal 1", "Da la especificidad", "Decide el tipo de linfocito efector", "Es la señal 3"], 0, "Confirma el peligro y aumenta la producción de IL-2."),
("Los linfocitos T γδ:", ["Abundan en epitelios y reconocen antígenos no peptídicos sin MHC clásico", "Son la mayoría en la sangre", "Son siempre CD4+", "Solo reconocen péptidos en MHC II", "Pasan por el estadio doble positivo"], 0, "Se deciden en el estadio doble negativo y dan una respuesta de tipo innato."),
]
