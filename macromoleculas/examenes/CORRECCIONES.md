# Errores detectados en el material de compañeros

Lo he comprobado mirando las figuras de los enunciados y comparándolas con las diapositivas del profesor. **❌ = error claro**; **⚠️ = dudoso o incompleto**. Donde indico la respuesta correcta, va razonada con las diapositivas (T = tema, p. = página del PDF).

## `EXAMENES_ESTRUCTURA_companeros.pdf`

### Enero 2025
- ❌ **1.2 (SAXS).** Dice que, al unirse Q7, RSL* «se vuelve más compacta porque dispersa más» y que RSL* responde más que RSLex*. En la figura es al revés: el **gran aumento de I(q) a q bajo está en RSLex*** (de ~8,4 a ~9,8). Una subida a q bajo significa **partículas mayores** (I(0) ∝ masa): Q7 hace que RSLex* forme ensamblajes u oligómeros. RSL* apenas cambia. Además, que suba la intensidad no significa «más compacta» (T4 p. 10).
- ❌ **1.3–1.4.** El texto de «chat» habla de «cuatro metioninas» y de «¹H-¹³C HMQC». Es inventado: el eje es **¹⁵N**, así que es un **¹H-¹⁵N HSQC**, y las señales etiquetadas son **K34*** (la lisina dimetilada, sitio de Q7) y **K79*** (la lisina nueva del mutante N79K). Se etiquetan esas dos porque son las de los **sitios de unión** que interesan. Con Q7, las señales **se desplazan de forma gradual**, que es intercambio rápido (T7 p. 18). Al añadir CAPS, que secuestra el Q7, **vuelven hacia la posición libre**, lo que demuestra que el cambio se debía a la unión de Q7.
- ❌ **1.5.** Dice que los datos «se reflejan en las curvas de desnaturalización»: en este ejercicio no hay ninguna curva de desnaturalización.
- ⚠️ **2.2 (SPR).** Dice que «la meseta indica alta afinidad». Lo que hay que mirar es la **fase de disociación**: NU6310 vuelve a la línea base (unión reversible) y NU6300 **no se disocia** (koff ≈ 0), lo que es coherente con la unión covalente que vio la espectrometría de masas. La meseta solo indica equilibrio o saturación.
- ⚠️ **2.4 (STD).** La idea es correcta (el covalente no da señal STD porque no se intercambia con el medio), pero pone «NU6200» donde debería poner **NU6300**.

### Diciembre 2019
- ⚠️ **1 (ARID).** La respuesta propone «intercambio con deuterio». Para comprobar que los extremos son flexibles, lo directo es **NOE heteronuclear {¹H}-¹⁵N y relajación R1/R2** (T8 p. 6–8), o CD/SAXS.

  Lectura correcta:
  - Panel A: muchas señales amontonadas entre 7,8 y 8,5 ppm, que son los **extremos desordenados**. Con DNA, varias señales **se desplazan o se ensanchan y desaparecen** (complejo más grande e intercambio intermedio).
  - Panel B: en la construcción recortada 1000–1119 **desaparecen sobre todo las señales del centro**, que eran las de los extremos desordenados. Las dispersas se quedan en su sitio, así que el núcleo plegado es el mismo.

  Alternativa a la valoración por RMN y al EMSA: **ITC** (Kd, n, ΔH, ΔS en disolución) o polarización/anisotropía de fluorescencia.
- ❌ **2 (fluorescencia, DSC y DLS).** Concluye que «las Tm correctas son las del DSC». **Ninguna Tm es fiable.**
  - La fluorescencia **no muestra una transición sigmoide**: baja de forma casi lineal con la temperatura (extinción térmica), con ondulaciones, y no tiene líneas base plegada y desplegada. Por eso K = (Y_F − Y)/(Y − Y_UF) y la Tm = 347 K que sale de ella no tienen sentido.
  - El DSC no muestra un pico de desnaturalización limpio: la línea base cae mucho y los «Tm» de 9 °C, 50 °C y 64 °C son irregularidades pequeñas.
  - El **DLS da partículas de más de 1 µm: la proteína está agregada**. Es lógico, porque es un dominio aislado de una proteína de membrana al que le han quitado las hélices transmembrana y la cola.

  Desnaturalización irreversible y agregación: no se cumple el modelo de dos estados en equilibrio (T9 p. 5–8).
- ⚠️ **2 (fundamento de la fluorescencia).** Dice que el Trp «absorbe fluorescencia cuando la proteína se desnaturaliza». Es incorrecto: el Trp **emite** fluorescencia (se excita a 280–295 nm y emite a 330–350 nm), y lo que cambia al desplegarse es la **intensidad y el λmax** según lo polar que sea su entorno (T3 diap. 14–16).
- ⚠️ **3.1.** El razonamiento es incompleto. El silvestre (2,5 Å, **R = 0,27**, alto: al terminar el refinado debería ser < 0,2–0,25; T6 p. 29) da una trayectoria que **se despliega o se desestabiliza** (RMSD de 8 Å, Rg +3 Å). El modelo basado en C45S (1,5 Å, R = 0,22) es estable (RMSD 2,1 Å a los 3 ns y Rg constante). **Hay que usar el modelo basado en C45S.**
- ❌ **3.3.** Elige «relajación paramagnética con lantánido». Para validar una **dinámica molecular** se usan los **datos de relajación R1 (espín-red), R2 (espín-espín) y NOE heteronuclear**. Miden movimientos internos en escala de ps-ns, con el parámetro de orden S², que se puede calcular directamente de la trayectoria (T8 p. 6–8). El STD mide unión de ligandos y la PRE con lantánidos da sobre todo restricciones de distancia y orientación (estructura), no la dinámica rápida. **La respuesta correcta es el segundo artículo.**

### Enero 2026
- ⚠️ **1.1.** La respuesta dice «2 dominios». La transferrina es un **monómero** con **dos lóbulos (N y C)** unidos por un linker, y **cada lóbulo tiene 2 subdominios** (N1, N2, C1, C2): son **4 dominios**, de clase **α/β**. La hendidura de unión del Fe queda entre los dos subdominios de cada lóbulo y está **vacía en la forma apo**. Hay que relacionarlo con los **Trp marcados** (W8, W128, W264, W344, W358, W441, W460, W550), que son las sondas de la fluorescencia del apartado 1.2.
- ❌ **1.2 (CD).** Las reglas de la respuesta no son correctas: «pico a −200 y luego sube hasta elipticidad positiva = desordenada» y «pico entre 205–215 nm y sube sin alcanzar 0 = hélice». Según la diapositiva (T3 diap. 25):
  - **hélice α**: mínimos a **208–209 y 222 nm** y máximo a 190 nm;
  - **lámina β**: mínimo a 217 nm;
  - **desordenado**: mínimo intenso a ~200 nm.

  El espectro de apo-hTF tiene mínimos a ~208 y ~220 nm (α/β). Con CTAB, el mínimo de 208 nm se hace más negativo: es un **cambio pequeño de estructura secundaria** (algo más de hélice), no un despliegue.
- ❌ **1.2 (fluorescencia).** Vuelve a decir que el Trp «absorbe luz UV cuando se despliega»; ver arriba. Con TTAB **aumenta la intensidad** de emisión: el entorno de los Trp cambia por la unión del surfactante. Hay que **mirar el λmax** para saber si se exponen al agua (desplazamiento al rojo) o quedan en un entorno apolar.
- ❌ **2.4.** Dice que con DMPC + PI4P «se afectan más residuos». En la figura es al revés: con PI4P, **pocos residuos y agrupados en un sitio** (W33, N35, H38, W40, D82), que es la unión **específica**. Con solo DMPC, **muchas señales desaparecen repartidas por toda la superficie**, que es la unión **inespecífica**. (El 2.2 de la misma respuesta sí lo dice bien.)
- ⚠️ **2.5.** Falta el dato clave: **W33 y W40 están en el sitio de unión a PI4P** (están marcados en la figura), así que la fluorescencia de Trp debería cambiar mucho con PI4P.

### Otros exámenes
- ❌ **PFTMK, apartado 2.** Dice que «dTMP posee mayor Km, por lo que posee mayor afinidad». Es al revés: **a menor Km, mayor afinidad aparente**, y dTMP tiene Km = 22 µM, menor que los 30 µM de dGMP. También dice que «el HSQC muestra mayor expresión de los enlaces C-H del dGMP» y que hay «conversión a TDP en la muestra», y no tiene base. Lo correcto es que el espectro es un **¹H-¹³C HMQC de los metilos de Ile de la enzima**: I11 e I198 se desplazan distinto con cada sustrato, así que los modos de unión son distintos.
- ⚠️ **PFTMK, apartado 1.** La figura de arriba **no es una ITC de afinidad**: el eje Y es **velocidad (µM/min)**. Es **ITC en modo cinético**: el flujo de calor es proporcional a la velocidad de la reacción. La curva sigmoide de v frente a [S] indica **cooperatividad**, coherente con un **dímero** (24,7 kDa por SEC frente a 12,4 kDa por SDS-PAGE).
- ❌ **Protimosina α.** Dice que «la protimosina posee estructura de hélice α» y que «llega un momento en que solo se ve el fluoróforo de H1». La protimosina α es **intrínsecamente desordenada**. El smFRET mide la **eficiencia de transferencia** entre dos fluoróforos (donador y aceptor) **de la misma molécula**: al unirse H1, la eficiencia FRET aumenta, lo que significa que la cadena **se compacta**. Lo que sí está bien es que la Kd aumenta con la fuerza iónica, así que la interacción es **electrostática**.
- ❌ **PriB/DnaT.**
  - (ii) Dice que «la región C-terminal contiene el sitio». Los CSP están en **residuos de PriB** (picos alrededor de 45 y de 61–65), no en el péptido.
  - (iii) Dice que el residuo 57 es flexible «por la unión». El RMSF muestra **extremos flexibles** (residuos 57–62 y 85–87) y una **zona central rígida (66–77)**, que es la que forma el contacto con PriB.
  - (iv) Experimentos de validación: **ITC o CSP con mutantes** del tramo 66–77, o **NOE heteronuclear y relajación** del péptido marcado con ¹⁵N en el complejo.

## `GRAFICAS_ANALIZADAS_companeros.pdf` (Elena Barroso)
- ⚠️ **SAXS, figura 5 (examen de enero).** Dice que «la unión ocurre en ambos casos». Hay que matizarlo con lo de arriba: el cambio grande es en RSLex*.
- ⚠️ **Guinier.** Dice «curvatura negativa = polidisperso». Lo habitual es: subida a q bajo = agregación; caída o curvatura hacia abajo = repulsión entre partículas (T4 p. 10: «diluida, repulsión»).
- ✅ Las explicaciones de HSQC, CSP, R1/R2/NOE, COSY e intercambio H/D son correctas en general.

## `GRAFICOS_EMM_companeros.pdf`
- ⚠️ **Tema 9, figura 2.** Dice que «al desplegarse el Trp se expone al agua y la fluorescencia disminuye». Puede subir o bajar según la proteína (T3 diap. 16, el rendimiento cuántico depende del entorno). Lo que casi siempre pasa es el **desplazamiento al rojo del λmax**.
- ⚠️ **NOE heteronuclear.** Dice «escala nanométrica o picométrica». Es una **escala de tiempo**: **ps-ns**, no nm.
- ✅ La explicación del intercambio rápido en la valoración citocromo c / c1 está bien (T7 p. 18–19).

## `TECNICAS_PRINCIPALES_EMM_companeros.pdf`
- ✅ Es el resumen más fiable de los que hay. Ya señala varias de las erratas de arriba (NU6200, la «compactación» en SAXS, la elección del lantánido).
- ⚠️ **Rayos X.** Dice que la R-free < 0,25 es buena. Según las diapositivas, al terminar el refinado **R < 0,2**, y **R > 0,55 indica un error grave** (T6 p. 29).

## `acidos_nucleicos/VIOQUE_1.pdf` (enunciados de 2025)
- ❌ **1.ª conv., pregunta 5.** Pone «dimetil sulfuro». El reactivo es **dimetil sulfato** (DMS), que metila N1 de A y N3 de C no apareadas (T13 p. 27–28).

## `acidos_nucleicos/VIOQUE_2.pdf` (1.ª convocatoria 2024, recordada)
- ❌ **Relajación.** Dice que T1 se hace más rápida (más corta) cuanto mayor es el tiempo de correlación. En macromoléculas, que giran despacio, es al revés: **al subir τc, T1 se alarga y T2 se acorta** (R2 crece). Por eso las proteínas grandes dan señales anchas.
- ❌ **Motivo β-α-β.** La respuesta habla de «beta hélice» y mezcla conceptos. Es **hebra β – hélice α – hebra β**, con las dos hebras **paralelas** en la misma lámina, unidas por puentes de H entre ellas; la conexión casi siempre es **dextrógira**.
- ✅ Orden de contacto (menor CO → plegamiento más rápido), 2'-OH del ARN y difracción de fibra están bien.

## `acidos_nucleicos/VIOQUE_3.pdf` (recopilación de ejercicios con respuestas)
- ❌ **ARID.** Dice que la ausencia de NOE heteronuclear significa que los extremos están «alejados entre sí». El NOE heteronuclear no mide distancias: mide **flexibilidad en ps–ns**. Valores bajos o negativos = extremos **flexibles/desordenados** (T8).
- ⚠️ **PFTMK.** Usa «mayor ΔH, menos afín», que no se sostiene: la afinidad la da **ΔG (Kd)**, no ΔH. Y pone «determinar cualitativamente» donde la ITC da datos **cuantitativos** (Kd, n, ΔH). Lo de la estequiometría y el desdoblamiento de la señal de I198 con dGMP sí lo lee bien.
- ⚠️ **Metaloproteína.** Elige bien el modelo C45S y la validación por relajación + NOE heteronuclear, pero lo justifica con el «acoplamiento entre protones cercanos», que es otra cosa (NOESY). La relajación vale porque mide la **dinámica en ps–ns**, que es lo que da la simulación (RMSF, S²).
- ⚠️ **Protimosina (smFRET).** Explica la eficiencia FRET como «fluorescencia más intensa». Lo que se mide es la **eficiencia de transferencia E** (cociente aceptor/(dador + aceptor)): E alta = dador y aceptor **más cerca** = cadena más compacta.
- ❌ **Ejercicio 13 (ITC de SLR1).** Dice que la reacción «pasa de exotérmica a endotérmica al saturarse». Al saturarse **ya no hay unión**: los picos que quedan son solo el **calor de dilución**, que se resta como línea base.
- ⚠️ **Ejercicio 14 (colágeno, DSC).** «Mayor entalpía = mayor estabilidad» no es correcto: la estabilidad se mide con **ΔG o con la Tm**; una ΔH mayor puede compensarse con una ΔS mayor.
- ✅ Agregación en fluorescencia, núcleo rígido 67–77 de PriB y CD a 225 nm del colágeno están bien.
