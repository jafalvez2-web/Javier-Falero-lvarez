"""Genera solucionario_problemas.html (problemas de Biofísica resueltos, temas 5, 6, 8, 10, 11 y 12).
Uso: python3 gen_solucionario.py  (llama después a fracciones.py y maquetar.py)."""
import os, math

AQUI = os.path.dirname(os.path.abspath(__file__))
CSS = open(os.path.join(AQUI, '..', 'apuntes', 'tema10', 'estilo_t10.css')).read()

def FR(a, b):
    return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'

def E(x):
    return f'<sup>{x}</sup>'

def enun(t):
    return f'<div class="prob"><div class="tit">Enunciado</div>{t}</div>'

def res(t):
    return f'<div class="cero"><div class="tit">Resultado</div>{t}</div>'

def caja(tit, t):
    return f'<div class="caja"><div class="tit">{tit}</div>{t}</div>'

def formula(t):
    return f'<div class="formula">{t}</div>'

def tabla(cab, filas):
    h = '<table><tr>' + ''.join(f'<th>{c}</th>' for c in cab) + '</tr>'
    for f in filas:
        h += '<tr>' + ''.join(f'<td>{c}</td>' for c in f) + '</tr>'
    return h + '</table>'

def svg(w, h, body):
    return (f'<figure><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Carlito, sans-serif">'
            f'<defs><marker id="pk" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
            f'<path d="M0,0 L10,5 L0,10 Z" fill="context-stroke"/></marker></defs>{body}</svg></figure>')

RT_F37 = '26,73 mV'

# ------------------------------------------------------------------ figuras
def fig_gradientes():
    """Gradientes químico y eléctrico del Na+ y del K+ a −70 mV y a 0 mV (longitud proporcional a los mV)."""
    ENa, EK = 61.5, -80.1
    k = 1.05
    b = []
    for col, (vm, tit) in enumerate([(-70, 'Vm = −70 mV'), (0, 'Vm = 0 mV')]):
        x0 = 20 + col * 330
        b.append(f'<rect x="{x0}" y="10" width="310" height="300" rx="10" fill="#fff" stroke="#e2d6c4"/>')
        b.append(f'<text x="{x0+155}" y="34" font-size="15" font-weight="700" text-anchor="middle">{tit}</text>')
        # membrana vertical
        mx = x0 + 155
        b.append(f'<rect x="{mx-8}" y="50" width="16" height="240" fill="#e9d9a8" stroke="#c9a23e"/>')
        b.append(f'<text x="{x0+40}" y="62" font-size="11" fill="#777" font-weight="700">FUERA</text>')
        b.append(f'<text x="{x0+228}" y="62" font-size="11" fill="#777" font-weight="700">DENTRO</text>')
        for fila, (ion, Eion, colr) in enumerate([('Na⁺', ENa, '#b5650d'), ('K⁺', EK, '#5b3a99')]):
            yb = 100 + fila * 110
            b.append(f'<text x="{x0+14}" y="{yb+28}" font-size="16" font-weight="700" fill="{colr}">{ion}</text>')
            # químico: hacia donde empuja el gradiente de concentración (entrar si E>0 para catión)
            quim = Eion          # en mV equivalentes; >0 = hacia dentro
            elec = -vm           # >0 = hacia dentro (interior negativo atrae cationes)
            for k2, (val, nombre, dash) in enumerate([(quim, 'químico', ''), (elec, 'eléctrico', '6,4')]):
                y = yb + k2 * 26
                if abs(val) < 0.5:
                    b.append(f'<text x="{mx}" y="{y+4}" font-size="11" text-anchor="middle" fill="#999">eléctrico: 0 (no hay)</text>')
                    continue
                L = abs(val) * k
                if val > 0:   # hacia dentro: de izquierda a derecha
                    xa, xb = mx - L / 2, mx + L / 2
                else:
                    xa, xb = mx + L / 2, mx - L / 2
                b.append(f'<line x1="{xa:.1f}" y1="{y}" x2="{xb:.1f}" y2="{y}" stroke="{colr}" stroke-width="5" stroke-dasharray="{dash}" marker-end="url(#pk)"/>')
                b.append(f'<text x="{x0+300}" y="{y+4}" font-size="10" text-anchor="end" fill="#555">{nombre} {abs(val):.0f}</text>')
            neto = quim + elec
            sentido = 'entra' if neto > 0 else 'sale'
            b.append(f'<text x="{mx}" y="{yb+62}" font-size="11.5" text-anchor="middle" font-weight="700" fill="{colr}">neto: {sentido} ({abs(neto):.0f} mV)</text>')
    b.append('<text x="345" y="330" font-size="11" text-anchor="middle" fill="#9b7b55" font-style="italic">Flecha continua: gradiente químico. Discontinua: gradiente eléctrico. Longitud proporcional a los mV.</text>')
    return svg(690, 340, ''.join(b))

def fig_ek():
    pts = [(5, -89.1), (15, -59.7), (30, -41.2), (100, -9.0), (140, 0.0)]
    X0, Y0, W, H = 70, 30, 520, 250
    lx = lambda c: X0 + W * (math.log10(c) - math.log10(3)) / (math.log10(200) - math.log10(3))
    vy = lambda v: Y0 + H * (10 - v) / 110
    b = [f'<line x1="{X0}" y1="{Y0+H}" x2="{X0+W}" y2="{Y0+H}" stroke="#222" stroke-width="1.3"/>',
         f'<line x1="{X0}" y1="{Y0+H}" x2="{X0}" y2="{Y0}" stroke="#222" stroke-width="1.3"/>',
         f'<line x1="{X0}" y1="{vy(0):.1f}" x2="{X0+W}" y2="{vy(0):.1f}" stroke="#bbb" stroke-dasharray="4,3"/>']
    for v in (0, -20, -40, -60, -80, -100):
        b.append(f'<text x="{X0-8}" y="{vy(v)+4:.1f}" font-size="11" text-anchor="end">{v}</text>')
        b.append(f'<line x1="{X0-4}" y1="{vy(v):.1f}" x2="{X0}" y2="{vy(v):.1f}" stroke="#222"/>')
    for c in (5, 10, 20, 50, 100, 140):
        b.append(f'<text x="{lx(c):.1f}" y="{Y0+H+18}" font-size="11" text-anchor="middle">{c}</text>')
        b.append(f'<line x1="{lx(c):.1f}" y1="{Y0+H}" x2="{lx(c):.1f}" y2="{Y0+H+4}" stroke="#222"/>')
    b.append(f'<line x1="{lx(3.2):.1f}" y1="{vy(26.73*math.log(3.2/140)):.1f}" x2="{lx(190):.1f}" y2="{vy(26.73*math.log(190/140)):.1f}" stroke="#5b3a99" stroke-width="2"/>')
    for c, v in pts:
        b.append(f'<circle cx="{lx(c):.1f}" cy="{vy(v):.1f}" r="5" fill="#5b3a99" stroke="#fff" stroke-width="1.2"/>')
        b.append(f'<text x="{lx(c)+8:.1f}" y="{vy(v)+16:.1f}" font-size="11" fill="#5b3a99" font-weight="700">{str(v).replace(".", ",")} mV</text>')
    b.append(f'<text x="{X0+W/2}" y="{Y0+H+38}" font-size="12" text-anchor="middle" font-weight="700">[K⁺] exterior (mM, escala logarítmica)</text>')
    b.append(f'<text x="18" y="{Y0+H/2}" font-size="12" text-anchor="middle" font-weight="700" transform="rotate(-90 18 {Y0+H/2})">E_K (mV)</text>')
    b.append(f'<text x="{lx(40):.1f}" y="{vy(-75):.1f}" font-size="11.5" fill="#5b3a99">pendiente: 61,5 mV por cada década</text>')
    return svg(620, 330, ''.join(b))

# ------------------------------------------------------------------ contenido
H = []
A = H.append
A(f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Biofísica · Problemas resueltos</title><style>{CSS}</style></head><body>
<h1>PROBLEMAS RESUELTOS DE BIOFÍSICA</h1><hr class="regla">''')

# ================================================================== TEMA 5
A('<h2>1.TEMA 5 · INTERCAMBIO DE MOLÉCULAS A TRAVÉS DE LA MEMBRANA</h2>')

A('<h3>Problema 1 · Tiempo de difusión de agua, glucosa y hemoglobina</h3>')
A(enun('Calcular los tiempos que tardarían en difundir 10 µm y 1 cm una molécula de agua, glucosa o hemoglobina disueltas en un medio acuoso, a temperatura ambiente (20 ºC). Utilice los valores del coeficiente de difusión indicados en la tabla correspondiente del Tema. Comente los resultados en relación a la eficacia de la difusión en función de la distancia.'))
A(f'''<p><b>Datos (tabla del tema, a 20 ºC):</b> D(agua) = 2,2·10{E('−5')} cm²·s{E('−1')}; D(glucosa) = 0,6·10{E('−5')} cm²·s{E('−1')}; D(hemoglobina) = 0,07·10{E('−5')} cm²·s{E('−1')}.</p>
<p><b>Planteamiento.</b> Las moléculas están disueltas en agua y se mueven en las tres dimensiones, así que se usa la relación de Einstein en 3D. Se despeja el tiempo y se pone todo en centímetros (10 µm = 10{E('−3')} cm).</p>''')
A(formula(f'x² = 6 · D · t &nbsp;&nbsp;→&nbsp;&nbsp; t = {FR("x²", "6 · D")}'))
A(f'''<p>Por ejemplo, el agua a 10 µm: t = {FR(f"(10{E('−3')} cm)²", f"6 · 2,2·10{E('−5')} cm²·s{E('−1')}")} = {FR(f"10{E('−6')}", f"1,32·10{E('−4')}")} s = 7,6·10{E('−3')} s. El resto se calcula igual:</p>''')
A(tabla(['Molécula', 'D (cm²·s⁻¹)', 't para 10 µm', 't para 1 cm'],
        [['Agua', '2,2·10⁻⁵', '7,6 ms', '7,6·10³ s ≈ 2,1 horas'],
         ['Glucosa', '0,6·10⁻⁵', '28 ms', '2,8·10⁴ s ≈ 7,7 horas'],
         ['Hemoglobina', '0,07·10⁻⁵', '2,4 s', '2,4·10⁶ s ≈ 28 días']]))
A(res('''Agua: 7,6 ms y 2,1 h. Glucosa: 28 ms y 7,7 h. Hemoglobina: 2,4 s y 28 días.<br><b>Comentario:</b> el tiempo crece con el <b>cuadrado</b> de la distancia (doble de distancia, cuatro veces más tiempo). Distancia × 1000 (de 10 µm a 1 cm) significa tiempo × 10⁶. La difusión es eficacísima a escala celular (milisegundos) e inútil a escala de órganos (horas o días): por eso hacen falta sistemas de transporte como la circulación. Además, las moléculas grandes (D pequeño) difunden mucho más despacio.'''))

A('<h3>Problema 2 · Tiempo para atravesar una bicapa lipídica</h3>')
A(enun('Calcule el tiempo que tardaría en difundir a través de una bicapa lipídica de 1000 micras cuadradas 1 mol de colesterol, agua, glucosa o Na⁺ asumiendo que existe en los cuatro casos una diferencia de concentración entre ambos lados de la bicapa lipídica de 4 moles/litro y que los coeficientes de permeabilidad (en cm/s) en la bicapa lipídica son: Colesterol: 0,1; Agua: 0,005; Glucosa: 10⁻⁷; Na⁺: 10⁻¹².'))
A(f'''<p><b>Planteamiento.</b> Se usa la ley de Fick escrita con el coeficiente de permeabilidad P, que ya incluye el coeficiente de partición y el grosor de la membrana. Sale el flujo J (moles por segundo), y el tiempo para que pase 1 mol es 1 mol dividido entre J. Ojo con las unidades: todo en centímetros.</p>''')
A(formula(f'J = P · A · ΔC &nbsp;&nbsp;&nbsp;&nbsp; t = {FR("1 mol", "J")}'))
A(f'''<p><b>Paso de unidades.</b> A = 1000 µm² = 1000 · 10{E('−8')} cm² = 10{E('−5')} cm². ΔC = 4 mol·L{E('−1')} = 4 mol por cada 1000 cm³ = 4·10{E('−3')} mol·cm{E('−3')}.</p>
<p>Así, J = P · 10{E('−5')} · 4·10{E('−3')} = P · 4·10{E('−8')} (en mol·s{E('−1')} si P va en cm·s{E('−1')}). Para el colesterol: J = 0,1 · 4·10{E('−8')} = 4·10{E('−9')} mol·s{E('−1')}, y t = {FR("1", f"4·10{E('−9')}")} = 2,5·10{E('8')} s.</p>''')
A(tabla(['Molécula', 'P (cm·s⁻¹)', 'J (mol·s⁻¹)', 't para 1 mol'],
        [['Colesterol', '0,1', '4·10⁻⁹', '2,5·10⁸ s ≈ 8 años'],
         ['Agua', '0,005', '2·10⁻¹⁰', '5·10⁹ s ≈ 160 años'],
         ['Glucosa', '10⁻⁷', '4·10⁻¹⁵', '2,5·10¹⁴ s ≈ 8 millones de años'],
         ['Na⁺', '10⁻¹²', '4·10⁻²⁰', '2,5·10¹⁹ s ≈ 8·10¹¹ años']]))
A(res('''Colesterol ≈ 8 años; agua ≈ 160 años; glucosa ≈ 8 millones de años; Na⁺ ≈ 8·10¹¹ años (más que la edad del universo).<br><b>Comentario:</b> las moléculas liposolubles (colesterol) atraviesan bien la bicapa; las polares grandes (glucosa) y, sobre todo, los iones (Na⁺) prácticamente no pasan. Por eso la célula necesita proteínas de transporte: canales iónicos, transportadores como el transportador de glucosa GLUT y acuaporinas para el agua. (Se supone que ΔC se mantiene constante todo el tiempo.)'''))

A('<h3>Problema 3 · Difusión lateral de un lípido en la membrana</h3>')
A(enun('Si un lípido se desplaza 6 μm en un segundo en el plano de la membrana, calcular la distancia media recorrida (x) en a) 1 μs, b) 1 ms, c) 1 s, d) 1 h.'))
A(f'''<p><b>Planteamiento.</b> El lípido se mueve en el plano de la membrana, que tiene dos dimensiones, así que se usa la relación de Einstein en 2D. Primero se saca D con el dato de 6 µm en 1 s y después se calcula x para cada tiempo.</p>''')
A(formula(f'x² = 4 · D · t &nbsp;&nbsp;→&nbsp;&nbsp; D = {FR("x²", "4 · t")} = {FR("(6 µm)²", "4 · 1 s")} = 9 µm²·s{E("−1")} = 9·10{E("−8")} cm²·s{E("−1")}'))
A(tabla(['Tiempo', 'x = √(4·D·t) = 6 µm · √t', 'Distancia media'],
        [['a) 1 µs = 10⁻⁶ s', '6 µm · √10⁻⁶ = 6 µm · 10⁻³', '6·10⁻³ µm = 6 nm'],
         ['b) 1 ms = 10⁻³ s', '6 µm · √10⁻³ = 6 µm · 0,0316', '0,19 µm = 190 nm'],
         ['c) 1 s', '6 µm · 1', '6 µm'],
         ['d) 1 h = 3600 s', '6 µm · 60', '360 µm']]))
A(res('a) 6 nm; b) 0,19 µm; c) 6 µm; d) 360 µm. La distancia crece con la <b>raíz</b> del tiempo.'))

A('<h3>Problema 4 · Flujo neto a través de poros</h3>')
A(enun('En dos compartimentos (A y B), separados por una membrana permeable a un soluto (S) se añaden a la vez diferentes concentraciones de S (10 y 100 mM, respectivamente). Calcular el flujo neto inicial si la membrana posee 1000 poros cilíndricos de 10 nm de diámetro y 20 nm de longitud, asumiendo que no se producen cambios de volumen entre los dos compartimentos. Dato: Ds = 0,6·10⁻⁵ cm²/s.'))
A(f'''<p><b>Planteamiento.</b> Ley de Fick: el soluto difunde por el agua de los poros (sin coeficiente de partición). A es la suma de las secciones de los poros y Δx su longitud.</p>''')
A(formula(f'J = D<sub>s</sub> · A · {FR("ΔC", "Δx")}'))
A(f'''<p><b>Datos en cm.</b> ΔC = 100 − 10 = 90 mM = 9·10{E('−5')} mol·cm{E('−3')}. Radio del poro: 5 nm = 5·10{E('−7')} cm, así que A = 1000 · π · (5·10{E('−7')} cm)² = 7,85·10{E('−10')} cm². Δx = 20 nm = 2·10{E('−6')} cm.</p>''')
A(formula(f'J = 0,6·10{E("−5")} · 7,85·10{E("−10")} · {FR(f"9·10{E('−5')}", f"2·10{E('−6')}")} = 2,12·10{E("−13")} mol·s{E("−1")}'))
A(res('J = 2,1·10⁻¹³ mol·s⁻¹ (unos 1,3·10¹¹ moléculas por segundo), de B (100 mM) hacia A (10 mM), a favor de gradiente. Es el flujo <b>inicial</b>: según se igualen las concentraciones, ΔC y el flujo irán bajando.'))

# ================================================================== TEMA 6
A('<h2>2.TEMA 6 · COMPOSICIÓN IÓNICA Y POTENCIAL DE MEMBRANA</h2>')
A(f'''<p>La tabla del tema que se usa en estos problemas es la de las concentraciones aproximadas a cada lado de la membrana neuronal:</p>''')
A(tabla(['Ion', 'Exterior', 'Interior'],
        [['K⁺', '5 mM', '100 mM'], ['Na⁺', '150 mM', '15 mM'], ['Ca²⁺', '2 mM', '0,0002 mM'], ['Cl⁻', '150 mM', '13 mM']]))
A(f'''<p>A 37 ºC, {FR("RT", "F")} = {RT_F37}; a 20 ºC, {FR("RT", "F")} = 25,26 mV.</p>''')

A('<h3>Problema 1 · Potenciales de equilibrio con la ecuación de Nernst</h3>')
A(enun('Calcular el E<sub>K</sub>, E<sub>Na</sub>, E<sub>Ca</sub> y E<sub>Cl</sub> para las concentraciones extra- e intracelulares, indicadas en la tabla del tema 6, utilizando la ecuación de Nernst y considerando una temperatura de 37 ºC.'))
A(formula(f'E<sub>ion</sub> = {FR("RT", "zF")} · ln {FR("[ion]<sub>e</sub>", "[ion]<sub>i</sub>")} = {FR("26,73 mV", "z")} · ln {FR("[ion]<sub>e</sub>", "[ion]<sub>i</sub>")}'))
A(f'''<p><b>K⁺</b> (z = +1): E<sub>K</sub> = 26,73 · ln {FR("5", "100")} = 26,73 · (−3,00) = −80,1 mV.<br>
<b>Na⁺</b> (z = +1): E<sub>Na</sub> = 26,73 · ln {FR("150", "15")} = 26,73 · 2,30 = +61,5 mV.<br>
<b>Ca²⁺</b> (z = +2): E<sub>Ca</sub> = {FR("26,73", "2")} · ln {FR("2", "0,0002")} = 13,37 · 9,21 = +123 mV.<br>
<b>Cl⁻</b> (z = −1): E<sub>Cl</sub> = {FR("26,73", "−1")} · ln {FR("150", "13")} = −26,73 · 2,45 = −65,4 mV.</p>''')
A(res('E<sub>K</sub> = −80 mV; E<sub>Na</sub> = +62 mV; E<sub>Ca</sub> = +123 mV; E<sub>Cl</sub> = −65 mV. Ojo con el signo de z en el Cl⁻: al ser un anión, el cociente queda «al revés» y el potencial sale negativo aunque haya más Cl⁻ fuera.'))

A('<h3>Problema 2 · Gradientes eléctrico y químico del Na⁺ y del K⁺</h3>')
A(enun('Dibuje el sentido y la magnitud relativa de los gradientes eléctricos y químicos para los iones de Na⁺ y K⁺ en una célula con potencial de membrana de a) −70 mV y b) 0 mV. Asuma las concentraciones fisiológicas de estos iones a ambos lados de la membrana.'))
A(f'''<p><b>Planteamiento.</b> El gradiente <b>químico</b> se puede expresar en milivoltios con el potencial de equilibrio: empuja al ion hacia donde hay menos concentración con una «fuerza» equivalente a E<sub>ion</sub>. El Na⁺ (más concentrado fuera) tiende a entrar con el equivalente de 61,5 mV, y el K⁺ (más concentrado dentro) tiende a salir con el equivalente de 80 mV. El gradiente <b>eléctrico</b> vale lo que el potencial de membrana: con el interior negativo, atrae los cationes hacia dentro. El resultado neto es la fuerza impulsora, V<sub>m</sub> − E<sub>ion</sub>.</p>''')
A(fig_gradientes())
A(f'''<p><b>a) A −70 mV.</b> Na⁺: los dos gradientes empujan hacia dentro; fuerza impulsora V<sub>m</sub> − E<sub>Na</sub> = −70 − 61,5 = −131,5 mV (negativa en un catión significa que entra). K⁺: el químico empuja hacia fuera (80 mV) y el eléctrico hacia dentro (70 mV); gana el químico por poco, V<sub>m</sub> − E<sub>K</sub> = −70 − (−80) = +10 mV, y sale.</p>
<p><b>b) A 0 mV.</b> No hay gradiente eléctrico: solo queda el químico. El Na⁺ entra con fuerza impulsora −61,5 mV y el K⁺ sale con +80 mV.</p>''')
A(res('A −70 mV: Na⁺ con los dos gradientes hacia dentro (gran fuerza neta de entrada, 131,5 mV); K⁺ con el químico hacia fuera y el eléctrico hacia dentro, casi equilibrados (sale con 10 mV). A 0 mV: solo gradientes químicos (Na⁺ entra con 61,5 mV, K⁺ sale con 80 mV).'))

A('<h3>Problema 3 · Potencial de una membrana permeable solo al K⁺</h3>')
A(enun('Si la membrana de una célula es solamente permeable al ion K⁺ y la concentración intracelular de este ion es de 140 mM, calcule el potencial de membrana cuando la concentración extracelular de potasio es: a) 5 mM; b) 15 mM; c) 30 mM; d) 100 mM; e) 140 mM. Considere una temperatura a 37 ºC. Represente gráficamente los resultados y comente cómo cambia el potencial de equilibrio de un ión con respecto a su gradiente de concentración.'))
A(f'''<p><b>Planteamiento.</b> Si la membrana solo deja pasar K⁺, el potencial de membrana es el potencial de equilibrio del K⁺ (Nernst).</p>''')
A(formula(f'V<sub>m</sub> = E<sub>K</sub> = 26,73 mV · ln {FR("[K⁺]<sub>e</sub>", "140 mM")}'))
A(tabla(['[K⁺] exterior', 'Cociente', 'V<sub>m</sub>'],
        [['a) 5 mM', '5 : 140', '−89,1 mV'], ['b) 15 mM', '15 : 140', '−59,7 mV'], ['c) 30 mM', '30 : 140', '−41,2 mV'],
         ['d) 100 mM', '100 : 140', '−9,0 mV'], ['e) 140 mM', '1', '0 mV']]))
A(fig_ek())
A(res('−89,1; −59,7; −41,2; −9,0 y 0 mV.<br><b>Comentario:</b> el potencial de equilibrio depende del <b>logaritmo</b> del cociente de concentraciones: cada vez que [K⁺]<sub>e</sub> se multiplica por 10, E<sub>K</sub> sube 61,5 mV (a 37 ºC). Por eso en escala logarítmica sale una recta. Cuanto menor es el gradiente, menor es el potencial, y si las concentraciones son iguales (140 = 140) no hay gradiente y el potencial es 0. Subir el K⁺ de fuera despolariza la célula.'))

A('<h3>Problema 4 · Potencial de membrana con la ecuación de Goldman</h3>')
A(enun('Dados los valores relativos de permeabilidades P<sub>K</sub> : P<sub>Na</sub> : P<sub>Cl</sub> = 1,0 : 0,12 : 0,44 correspondientes a una membrana en reposo, a. Calcular el potencial de membrana que predice la ecuación de Goldman. Tome las concentraciones dadas en la tabla del tema 6. b. ¿Cuál sería el potencial de membrana si las permeabilidades relativas fuesen P<sub>K</sub> : P<sub>Na</sub> : P<sub>Cl</sub> = 1,0 : 12 : 1,44? Considere una temperatura de 20 ºC.'))
A(f'''<p><b>Planteamiento.</b> En la ecuación de Goldman, los cationes van con su concentración exterior arriba, y el Cl⁻, por ser anión, va al revés (la interior arriba). A 20 ºC, {FR("RT", "F")} = 25,26 mV.</p>''')
A(formula(f'V<sub>m</sub> = {FR("RT", "F")} · ln {FR("P<sub>K</sub>[K⁺]<sub>e</sub> + P<sub>Na</sub>[Na⁺]<sub>e</sub> + P<sub>Cl</sub>[Cl⁻]<sub>i</sub>", "P<sub>K</sub>[K⁺]<sub>i</sub> + P<sub>Na</sub>[Na⁺]<sub>i</sub> + P<sub>Cl</sub>[Cl⁻]<sub>e</sub>")}'))
A(f'''<p><b>a) Reposo (1 : 0,12 : 0,44).</b></p>''')
A(formula(f'V<sub>m</sub> = 25,26 · ln {FR("1·5 + 0,12·150 + 0,44·13", "1·100 + 0,12·15 + 0,44·150")} = 25,26 · ln {FR("28,72", "167,8")} = 25,26 · (−1,765) = −44,6 mV'))
A(f'''<p><b>b) Permeabilidades 1 : 12 : 1,44.</b></p>''')
A(formula(f'V<sub>m</sub> = 25,26 · ln {FR("1·5 + 12·150 + 1,44·13", "1·100 + 12·15 + 1,44·150")} = 25,26 · ln {FR("1823,7", "496")} = 25,26 · 1,302 = +32,9 mV'))
A(res('a) −44,6 mV. b) +32,9 mV.<br><b>Comentario:</b> el potencial de membrana se va hacia el potencial de equilibrio del ion más permeable. En reposo domina el K⁺ y el potencial es negativo; si la permeabilidad al Na⁺ aumenta 100 veces (lo que pasa en el pico del potencial de acción), el potencial se hace positivo y se acerca a E<sub>Na</sub>.'))

# ================================================================== TEMA 8
A('<h2>3.TEMA 8 · ENERGÉTICA DEL TRANSPORTE</h2>')
A(f'''<p>Todos los problemas comparan dos energías libres. La que libera la hidrólisis del ATP (o el gradiente de otro ion) tiene que ser mayor, en valor absoluto, que la que cuesta mover el ion en contra de su gradiente.</p>''')
A(formula(f'ΔG<sub>ATP</sub> = ΔG°′ + RT · ln {FR("[ADP][P<sub>i</sub>]", "[ATP]")}'))
A(formula(f'ΔG<sub>transporte</sub> = RT · ln {FR("[ion]<sub>destino</sub>", "[ion]<sub>origen</sub>")} + zF · (V<sub>destino</sub> − V<sub>origen</sub>)'))
A(f'''<p>El potencial de fuera se toma como 0, y el de dentro es el potencial de membrana. A 37 ºC (310 K), RT = 8,314 · 310 = 2577 J·mol{E('−1')}.</p>''')

A('<h3>Problema 1 · ¿Cuántos Na⁺ puede bombear una ATPasa por cada ATP?</h3>')
A(enun('En una célula las concentraciones de ATP, ADP y Pi son 2,25, 0,25 y 1,65 mM, respectivamente. Calcule el cambio de energía libre real de la hidrólisis de 1 mol de ATP en estas condiciones. Las concentraciones intra y extracelulares de Na⁺ son 10 y 100 mM, respectivamente, y su potencial de membrana es de −80 mV. ¿Cuántos iones de Na⁺ podría transportar una hipotética ATPasa por cada molécula de ATP hidrolizada? (R = 8,314 J/K·mol; T = 37 ºC; F = 96500 C/mol; ΔG°′ de hidrólisis del ATP = −31 kJ/mol.)'))
A(f'''<p><b>1. Energía real de la hidrólisis del ATP.</b></p>''')
A(formula(f'ΔG<sub>ATP</sub> = −31000 + 2577 · ln {FR("0,25·10⁻³ · 1,65·10⁻³", "2,25·10⁻³")} = −31000 + 2577 · (−8,60) = −53,2 kJ·mol{E("−1")}'))
A(f'''<p><b>2. Energía para sacar 1 mol de Na⁺</b> (de dentro, 10 mM y −80 mV, a fuera, 100 mM y 0 mV):</p>''')
A(formula(f'ΔG<sub>Na</sub> = 2577 · ln {FR("100", "10")} + 1 · 96500 · (0 − (−0,080)) = 5934 + 7720 = +13,65 kJ·mol{E("−1")}'))
A(f'''<p><b>3. Cociente.</b> {FR("53,2", "13,65")} = 3,9. Con un ATP hay energía para sacar 3,9 Na⁺, pero los iones van enteros: como máximo, 3.</p>''')
A(res('ΔG<sub>ATP</sub> = −53,2 kJ/mol; sacar un mol de Na⁺ cuesta 13,65 kJ/mol; la ATPasa podría sacar como máximo <b>3 Na⁺ por ATP</b> (justo la estequiometría de la bomba Na⁺/K⁺ ATPasa en cuanto al Na⁺).'))

A('<h3>Problema 2 · Bomba Ca²⁺ ATPasa (PMCA) frente al intercambiador Na⁺/Ca²⁺ (NCX)</h3>')
A(enun('En una célula las concentraciones citoplasmáticas de ATP, ADP y Pi son 2,00; 1,50 y 2,20 mM, respectivamente. La concentración de Na⁺ intracelular es de 5 mM y la extracelular de 145 mM. Las concentraciones de Ca²⁺ intra y extracelular son 100 nM y 2 mM, respectivamente. El potencial de membrana es de −60 mV. ¿Qué sistema de expulsión de Ca²⁺ al exterior es más eficiente en esta célula: una ATPasa de Ca²⁺ en la membrana plasmática (estequiometría 1 ATP : 1 Ca²⁺) o un intercambiador 3Na⁺ : 1Ca²⁺? ¿Cuál sería el porcentaje de eficiencia en cada caso? (R = 8,314 J/K·mol; T = 37 ºC; F = 96500 C/mol; ΔG°′ = −31 kJ/mol.)'))
A(f'''<p><b>1. Energía que da el ATP.</b></p>''')
A(formula(f'ΔG<sub>ATP</sub> = −31000 + 2577 · ln {FR("1,50·10⁻³ · 2,20·10⁻³", "2,00·10⁻³")} = −31000 + 2577 · (−6,41) = −47,5 kJ·mol{E("−1")}'))
A(f'''<p><b>2. Energía para sacar 1 mol de Ca²⁺</b> (z = 2; de dentro, 10{E('−7')} M y −60 mV, a fuera, 2·10{E('−3')} M y 0 mV):</p>''')
A(formula(f'ΔG<sub>Ca</sub> = 2577 · ln {FR("2·10⁻³", "10⁻⁷")} + 2 · 96500 · 0,060 = 25524 + 11580 = +37,1 kJ·mol{E("−1")}'))
A(f'''<p><b>3. Bomba Ca²⁺ ATPasa de la membrana plasmática (PMCA).</b> Usa un ATP por cada Ca²⁺. Eficiencia = {FR("energía usada", "energía disponible")} = {FR("37,1", "47,5")} = 0,781 → <b>78,1 %</b>. El resto se disipa como calor.</p>
<p><b>4. Intercambiador Na⁺/Ca²⁺ (NCX).</b> La energía la da la entrada de 3 Na⁺ a favor de su gradiente (de fuera, 145 mM y 0 mV, a dentro, 5 mM y −60 mV):</p>''')
A(formula(f'ΔG<sub>Na</sub> = 2577 · ln {FR("5", "145")} + 1 · 96500 · (−0,060 − 0) = −8678 − 5790 = −14,47 kJ·mol{E("−1")}'))
A(f'''<p>Con 3 Na⁺: 3 · (−14,47) = −43,4 kJ. El balance del ciclo es +37,1 − 43,4 = −6,3 kJ: negativo, así que el intercambio es espontáneo. Eficiencia = {FR("37,1", "43,4")} = 0,855 → <b>85,5 %</b>.</p>''')
A(res('La bomba Ca²⁺ ATPasa (PMCA) aprovecha el 78,1 % de la energía del ATP; el intercambiador Na⁺/Ca²⁺ (NCX) aprovecha el 85,5 % de la energía del gradiente de Na⁺. En esta célula es <b>más eficiente el intercambiador Na⁺/Ca²⁺ (NCX)</b>.<br>Ojo: la eficiencia es la energía que se usa (la del transporte del Ca²⁺) dividida entre la que se dispone (la del ATP o la de los 3 Na⁺), nunca al revés.'))

A('<h3>Problema 3 · ¿Cuántos H⁺ expulsa una ATPasa hacia un pH de 1?</h3>')
A(enun('Considere una célula con un potencial de membrana de −50 mV. El pH intracelular es de 7,2 y una ATPasa expulsa H⁺ a un medio extracelular con un pH = 1. ¿Cuántos H⁺ serán expulsados por cada molécula de ATP hidrolizada? Las concentraciones citoplasmáticas de ATP, ADP y Pi son 2,00; 1,50 y 2,20 mM, respectivamente. (R = 8,314 J/K·mol; T = 37 ºC; F = 96500 C/mol; ΔG°′ = −31 kJ/mol.)'))
A(f'''<p><b>1. Energía del ATP.</b> Las mismas concentraciones que en el problema 2: ΔG<sub>ATP</sub> = −47,5 kJ·mol{E('−1')}.</p>
<p><b>2. Energía para sacar 1 mol de H⁺.</b> [H⁺] = 10{E('−pH')}: dentro, 10{E('−7,2')} M; fuera, 10{E('−1')} M. El cociente es 10{E('6,2')} (más de un millón de veces más H⁺ fuera).</p>''')
A(formula(f'ΔG<sub>H</sub> = 2577 · ln {FR("10⁻¹", "10⁻⁷·²")} + 1 · 96500 · (0 − (−0,050)) = 2577 · 14,28 + 4825 = +41,6 kJ·mol{E("−1")}'))
A(f'''<p><b>3. Cociente.</b> {FR("47,5", "41,6")} = 1,14.</p>''')
A(res('Solo hay energía para expulsar <b>1 H⁺ por cada ATP</b> (1,14 no llega a 2). Contra un gradiente tan enorme (pH 1 fuera), cada H⁺ cuesta casi toda la energía de un ATP; es el caso de la bomba H⁺/K⁺ ATPasa de las células parietales del estómago.'))

A('<h3>Problema 4 · Acumulación de glucosa por el cotransportador SGLT2 y el cotransportador SGLT1</h3>')
A(enun('Una célula epitelial del túbulo contorneado proximal de una nefrona tiene una concentración intracelular de Na⁺ de 14 mM, siendo la del líquido tubular de 140 mM. Sabiendo que el potencial de membrana de la célula es de −62 mV: a. ¿Cuál podría ser la razón de concentraciones de la glucosa entre el interior celular y el líquido tubular, por la acción del transportador SGLT2? b. ¿Y por el transportador SGLT1? (R = 8,314 J/K·mol; T = 37 ºC; F = 96500 C/mol.)'))
A(f'''<p><b>Planteamiento.</b> Los cotransportadores no usan ATP: usan la energía de la entrada de Na⁺ a favor de su gradiente para meter glucosa en contra del suyo. La acumulación máxima se alcanza cuando las dos energías se igualan (equilibrio). El cotransportador SGLT2 mete 1 Na⁺ por glucosa; el cotransportador SGLT1, 2 Na⁺ por glucosa. La glucosa no tiene carga, así que solo tiene término químico.</p>
<p><b>1. Energía que libera la entrada de 1 mol de Na⁺</b> (de la luz, 140 mM y 0 mV, al interior, 14 mM y −62 mV):</p>''')
A(formula(f'ΔG<sub>Na</sub> = 2577 · ln {FR("14", "140")} + 96500 · (−0,062) = −5934 − 5983 = −11,92 kJ·mol{E("−1")}'))
A(f'''<p><b>2. Equilibrio.</b> n · ΔG<sub>Na</sub> + RT · ln {FR("[glu]<sub>i</sub>", "[glu]<sub>e</sub>")} = 0, con n Na⁺ por glucosa.</p>''')
A(formula(f'ln {FR("[glu]<sub>i</sub>", "[glu]<sub>e</sub>")} = {FR("n · 11917", "2577")} = n · 4,62'))
A(f'''<p><b>a) Cotransportador SGLT2 (n = 1):</b> ln = 4,62 → cociente = e{E('4,62')} ≈ 102.<br>
<b>b) Cotransportador SGLT1 (n = 2):</b> ln = 9,25 → cociente = e{E('9,25')} ≈ 1,04·10{E('4')}.</p>''')
A(res('a) Cotransportador SGLT2: glucosa unas <b>100 veces</b> más concentrada dentro. b) Cotransportador SGLT1: unas <b>10 000 veces</b>. Con el doble de Na⁺ por glucosa, el cociente se eleva al cuadrado (100² = 10⁴).'))

A('<h3>Problema 5 · Concentración de Ca²⁺ que consigue el intercambiador Na⁺/Ca²⁺ (NCX)</h3>')
A(enun('Una célula con una concentración extracelular de Ca²⁺ de 1,2 mM presenta en su membrana el intercambiador NCX. Si las concentraciones extracelular e intracelular de Na⁺ son 140 y 14 mM respectivamente y el potencial de membrana es de −62 mV, ¿qué concentración intracelular de Ca²⁺ puede conseguir el intercambiador?'))
A(f'''<p><b>Planteamiento.</b> El intercambiador Na⁺/Ca²⁺ (NCX) mete 3 Na⁺ por cada Ca²⁺ que saca. En el equilibrio, sacar 1 Ca²⁺ cuesta lo que dan los 3 Na⁺ al entrar (problema 4): 3 · 11,92 = 35,75 kJ.</p>''')
A(formula(f'ΔG<sub>Ca</sub> = 2577 · ln {FR("[Ca²⁺]<sub>e</sub>", "[Ca²⁺]<sub>i</sub>")} + 2 · 96500 · 0,062 = 35750 J &nbsp;→&nbsp; ln {FR("[Ca²⁺]<sub>e</sub>", "[Ca²⁺]<sub>i</sub>")} = {FR("35750 − 11966", "2577")} = 9,23'))
A(formula(f'[Ca²⁺]<sub>i</sub> = {FR("1,2·10⁻³ M", "e<sup>9,23</sup>")} = {FR("1,2·10⁻³ M", "1,02·10⁴")} = 1,2·10{E("−7")} M ≈ 120 nM'))
A(res('El intercambiador Na⁺/Ca²⁺ (NCX) puede bajar el Ca²⁺ intracelular hasta unos <b>120 nM</b>, del orden del Ca²⁺ de reposo de una célula.'))

# ================================================================== TEMA 10
A('<h2>4.TEMA 10 · PROPIEDADES PASIVAS DE LA MEMBRANA</h2>')
A(f'''<p>Lo que hay que tener a mano para este tema:</p>''')
A(formula(f'C<sub>m</sub> = C<sub>e</sub> · 4πr² &nbsp;&nbsp;&nbsp; Q = C · V &nbsp;&nbsp;&nbsp; ΔV<sub>máx</sub> = I · R<sub>m</sub> &nbsp;&nbsp;&nbsp; τ = R<sub>m</sub> · C<sub>m</sub> &nbsp;&nbsp;&nbsp; λ = √{FR("r<sub>m</sub>", "r<sub>a</sub>")}'))
A(f'''<p>C<sub>e</sub> (capacidad específica) = 1 µF·cm{E('−2')}. La capacidad total es proporcional al área (al tamaño), y la resistencia es inversamente proporcional al número de canales abiertos. Para llegar al voltaje máximo con un pulso cuadrado se tarda unos 4τ.</p>''')

A('<h3>Problema 1 · Cuántos K⁺ salen para llegar a −60 mV</h3>')
A(enun('Una célula de 10 μm de diámetro tiene un potencial de membrana inicial de 0 mV. a) ¿Cuántos iones K⁺ deben salir de la misma para que el potencial de membrana cambie a −60 mV? b) Calcular cuánto cambia la concentración de K⁺ en el interior celular. Datos: C<sub>e</sub> = 1 μF/cm², N<sub>A</sub> = 6,022·10²³, carga de un ion: 1,6·10⁻¹⁹ C.'))
A(f'''<p><b>a) 1. Capacidad de la célula.</b> r = 5 µm = 5·10{E('−4')} cm. Área = 4π · (5·10{E('−4')} cm)² = 3,14·10{E('−6')} cm². C<sub>m</sub> = 1 µF·cm{E('−2')} · 3,14·10{E('−6')} cm² = 3,14·10{E('−12')} F = 3,14 pF.</p>
<p><b>2. Carga.</b> Q = C · ΔV = 3,14·10{E('−12')} F · 0,060 V = 1,885·10{E('−13')} C.</p>
<p><b>3. Número de iones.</b></p>''')
A(formula(f'n = {FR("Q", "carga de un ion")} = {FR("1,885·10⁻¹³ C", "1,6·10⁻¹⁹ C")} = 1,18·10{E("6")} iones K⁺'))
A(f'''<p><b>b) 1. Moles.</b> {FR("1,18·10⁶", "6,022·10²³")} = 1,96·10{E('−18')} mol.</p>
<p><b>2. Volumen de la célula</b> (en dm³, para que salga en litros): r = 5·10{E('−5')} dm; V = {FR("4", "3")} π r³ = {FR("4", "3")} π · (5·10{E('−5')} dm)³ = 5,24·10{E('−13')} L.</p>''')
A(formula(f'Δ[K⁺] = {FR("1,96·10⁻¹⁸ mol", "5,24·10⁻¹³ L")} = 3,74·10{E("−6")} M = 3,74 µM'))
A(res('a) Salen 1,18·10⁶ iones K⁺. b) La concentración interna de K⁺ baja solo 3,7 µM. Comparado con los 140 mM que hay dentro, es un 0,003 %: para cambiar el potencial basta con mover poquísimos iones, y las concentraciones prácticamente no cambian.'))

A('<h3>Problema 2 · Capacidad y velocidad de cambio de voltaje según el tamaño</h3>')
A(enun('Si una célula esférica de 10 μm de diámetro tiene una capacidad eléctrica de 10 pF, a) ¿Cuál sería la capacidad de la célula si su diámetro aumentase a 20 μm? b) ¿En cuál de los dos casos cambiará más rápidamente su voltaje si tienen el mismo número de canales iónicos abiertos en sus membranas? Comente los resultados.'))
A(f'''<p><b>a)</b> La capacidad es proporcional al área, C = C<sub>e</sub> · 4πr², es decir, al cuadrado del diámetro. Si el diámetro se duplica, el área se multiplica por 2² = 4: C = 10 pF · 4 = 40 pF.</p>
<p><b>b)</b> Con el mismo número de canales abiertos, la resistencia total R<sub>m</sub> es la misma en las dos células. Entonces τ = R<sub>m</sub> · C<sub>m</sub> solo depende de la capacidad: la célula grande tiene una τ 4 veces mayor.</p>''')
A(res('a) 40 pF. b) Cambia más rápido el voltaje de la célula <b>pequeña</b> (10 µm), con una τ 4 veces menor. Con los mismos canales abiertos, la célula grande tiene que cargar un condensador cuatro veces mayor con la misma corriente, y tarda más.'))

A('<h3>Problema 3 · Cambio máximo de potencial con la ley de Ohm</h3>')
A(enun('Si por la membrana de una célula cuya resistencia es de 1 GΩ fluye una corriente iónica de 10 pA, ¿cuál es el valor máximo del cambio de potencial de membrana que se produce?'))
A(formula(f'ΔV<sub>máx</sub> = I · R<sub>m</sub> = 10·10{E("−12")} A · 10{E("9")} Ω = 10{E("−2")} V = 10 mV'))
A(res('10 mV. Es el máximo porque se alcanza cuando el condensador ya está cargado (estado estacionario) y toda la corriente pasa por la resistencia.'))

A('<h3>Problema 4 · Constante de espacio de dos dendritas de distinto grosor</h3>')
A(enun('En una neurona dos dendritas tienen la misma resistencia eléctrica de membrana, pero una es dos veces más delgada que otra (r<sub>1</sub> = r<sub>2</sub>/4). Explique en cuál de ellas una señal generada en el extremo apical llegaría con menor decremento al soma y por qué. Si suponemos, en un segundo caso, que las dos dendritas tienen la misma densidad de canales en su membrana, ¿podría saber la relación entre las constantes de longitud de cada dendrita?'))
A(f'''<p><b>Planteamiento.</b> La señal llega con menos decremento a la dendrita con mayor λ. La resistencia axial depende del radio al cuadrado, r<sub>a</sub> = {FR("ρ", "πr²")}, y la resistencia de membrana por unidad de longitud depende del radio, r<sub>m</sub> = {FR("R<sub>m</sub>", "2πr")} (R<sub>m</sub> es la resistencia específica, que depende de la densidad de canales).</p>
<p><b>Primer caso: misma resistencia de membrana (r<sub>m</sub> igual).</b> Solo cambia r<sub>a</sub>. La dendrita delgada tiene más resistencia axial: con r<sub>1</sub> = {FR("r<sub>2</sub>", "4")}, r<sub>a1</sub> = {FR("ρ", "π (r<sub>2</sub>/4)²")} = 16 · r<sub>a2</sub>. Como λ = √{FR("r<sub>m</sub>", "r<sub>a</sub>")}, λ<sub>1</sub> = {FR("λ<sub>2</sub>", "√16")} = {FR("λ<sub>2</sub>", "4")}. La señal llega con menos decremento por la dendrita <b>gruesa</b>.</p>
<p><b>Segundo caso: misma densidad de canales (R<sub>m</sub> igual).</b> Entonces r<sub>m</sub> también depende del radio, y queda λ = √{FR("R<sub>m</sub> · r", "2ρ")}, es decir, λ ∝ √r:</p>''')
A(formula(f'{FR("λ<sub>1</sub>", "λ<sub>2</sub>")} = √{FR("r<sub>1</sub>", "r<sub>2</sub>")} = √{FR("1", "4")} = {FR("1", "2")}'))
A(res('Llega con menor decremento por la dendrita <b>más gruesa</b>, porque su resistencia axial es menor y su λ mayor. Con la misma densidad de canales, λ ∝ √r: si el radio de una es la cuarta parte del de la otra, su λ es la mitad (λ<sub>1</sub> = λ<sub>2</sub>/2).<br>(Si «dos veces más delgada» se toma como la mitad de radio, el resultado sería λ<sub>1</sub> = λ<sub>2</sub>/√2 ≈ 0,71 · λ<sub>2</sub>.)'))

A('<h3>Problema 5 · Qué célula responde antes, cuál es mayor y cuál tiene más canales</h3>')
A(enun('Suponga que tenemos dos células (A y B). En la célula A la resistencia de la membrana y la capacidad tienen los siguientes valores: R<sub>m</sub> = 1·10⁹ Ω y C<sub>m</sub> = 5 pF. En la célula B, al aplicar un pulso cuadrado de corriente, registramos un cambio de potencial exponencial que tarda 1 ms en llegar a su valor máximo. Razonar: a. ¿Cuál de las dos células cambiará más rápido su potencial en respuesta a un estímulo? b. Si la R<sub>m</sub> de la célula B es de 0,5·10⁹ Ω, ¿cuál de las dos células tiene mayor tamaño, y cuál mayor número de canales iónicos abiertos en reposo? Nota: se puede asumir que para llegar al máximo se tarda aproximadamente 4τ.'))
A(f'''<p><b>a)</b> τ<sub>A</sub> = 10{E('9')} Ω · 5·10{E('−12')} F = 5·10{E('−3')} s = 5 ms. Para B: 4τ<sub>B</sub> = 1 ms → τ<sub>B</sub> = 0,25 ms. La célula B tiene una τ 20 veces menor: cambia más rápido su potencial.</p>
<p><b>b) Tamaño.</b> C<sub>B</sub> = {FR("τ<sub>B</sub>", "R<sub>B</sub>")} = {FR("0,25·10⁻³ s", "0,5·10⁹ Ω")} = 0,5 pF. C<sub>A</sub> = 5 pF. Como la capacidad es proporcional al área, la célula A tiene 10 veces más superficie: <b>A es mayor</b>.</p>
<p><b>Canales.</b> La resistencia es inversamente proporcional al número de canales abiertos. R<sub>B</sub> (0,5 GΩ) &lt; R<sub>A</sub> (1 GΩ): B tiene el doble de canales abiertos en total, y eso que es 10 veces más pequeña. Por unidad de área tiene unas 20 veces más.</p>''')
A(res('a) La célula B (τ = 0,25 ms frente a 5 ms). b) La célula A es mayor (5 pF frente a 0,5 pF, 10 veces más área); la célula B tiene más canales abiertos en reposo (menor resistencia, el doble de canales en una célula 10 veces más pequeña).'))

A('<h3>Problema 6 · Dos células con la misma resistencia y distinta capacidad</h3>')
A(enun('A dos células (A y B) con los siguientes parámetros eléctricos: A: R<sub>m</sub> 1 GΩ, C<sub>m</sub> 10 pF; y B: R<sub>m</sub> 1 GΩ, C<sub>m</sub> 30 pF, se les inyecta un pulso de corriente de 10 pA. a. ¿En qué célula se alcanzará el potencial máximo más rápidamente? b. ¿Cuál es el valor de la constante de tiempo en cada una? c. ¿Cuál será el valor del potencial de membrana máximo que se alcance si ambas tienen un potencial de reposo de −90 mV?'))
A(f'''<p><b>b)</b> τ<sub>A</sub> = 10{E('9')} Ω · 10·10{E('−12')} F = 10{E('−2')} s = 10 ms. τ<sub>B</sub> = 10{E('9')} Ω · 30·10{E('−12')} F = 3·10{E('−2')} s = 30 ms.</p>
<p><b>a)</b> El máximo se alcanza en unos 4τ: 40 ms en A y 120 ms en B. Llega antes la célula A.</p>
<p><b>c)</b> El cambio máximo solo depende de la corriente y de la resistencia, que son iguales en las dos: ΔV<sub>máx</sub> = I · R<sub>m</sub> = 10·10{E('−12')} A · 10{E('9')} Ω = 10 mV.</p>''')
A(formula('V<sub>máx</sub> = V<sub>reposo</sub> + ΔV<sub>máx</sub> = −90 mV + 10 mV = −80 mV'))
A(res('a) La célula A. b) τ<sub>A</sub> = 10 ms; τ<sub>B</sub> = 30 ms. c) Las dos llegan a −80 mV: la célula A llega antes, pero las dos alcanzan el mismo valor porque tienen la misma resistencia de membrana. La capacidad cambia la velocidad, no el valor final.'))

A('<h3>Problema 7 · Constante de espacio de dos dendritas</h3>')
A(enun('En una dendrita A, el cambio de potencial que se registra tras la inyección de un pulso cuadrado de corriente decae al 37 % del valor máximo a una distancia de 0,5 mm. Si una segunda dendrita B tiene una resistencia axial (r<sub>a</sub>) de 8 kΩ/cm y una resistencia de membrana (r<sub>m</sub>) de 2 kΩ·cm, calcular: a. La constante de espacio para cada dendrita indicando cuál de las dos dendritas conduce mejor. b. Si la resistencia de fuga y la resistividad del medio son iguales para ambas fibras, indicar cuál de las dos dendritas tendrá una sección mayor.'))
A(f'''<p><b>a)</b> λ es, por definición, la distancia a la que el voltaje cae al 37 % de su valor: λ<sub>A</sub> = 0,5 mm = 0,05 cm.</p>''')
A(formula(f'λ<sub>B</sub> = √{FR("r<sub>m</sub>", "r<sub>a</sub>")} = √{FR("2 kΩ·cm", "8 kΩ·cm⁻¹")} = √{FR("1", "4")} cm = 0,5 cm = 5 mm'))
A(f'''<p>La dendrita B tiene una λ 10 veces mayor: conduce mejor.</p>
<p><b>b)</b> Con la misma resistencia específica de membrana y la misma resistividad, λ ∝ √r (problema 4). Así, {FR("r<sub>B</sub>", "r<sub>A</sub>")} = ({FR("λ<sub>B</sub>", "λ<sub>A</sub>")})² = 10² = 100.</p>''')
A(res('a) λ<sub>A</sub> = 0,5 mm y λ<sub>B</sub> = 5 mm: conduce mejor la dendrita B. b) La dendrita B tiene mayor sección: su radio es 100 veces el de A.'))

A('<h3>Problema 8 · Constantes de tiempo y número de canales</h3>')
A(enun('Una célula esférica A tiene una R<sub>m</sub> de 4,5 kΩ y un valor de capacidad de 20 nF. Otra célula esférica B tarda 0,1 ms en llegar al voltaje máximo tras la aplicación de un pulso cuadrado de corriente. Con estos datos, calcular: a. La constante de tiempo para cada una de las células, indicando la célula que alcanzará antes el valor de voltaje máximo. b. Si las dos células tienen el mismo tamaño, comentar las diferencias que presentan respecto al número de canales.'))
A(f'''<p><b>a)</b> τ<sub>A</sub> = 4,5·10{E('3')} Ω · 20·10{E('−9')} F = 9·10{E('−5')} s = 90 µs. Para B: 4τ<sub>B</sub> = 0,1 ms → τ<sub>B</sub> = 0,025 ms = 25 µs. La célula B llega antes al máximo.</p>
<p><b>b)</b> Si tienen el mismo tamaño, tienen la misma capacidad (20 nF). Entonces R<sub>B</sub> = {FR("τ<sub>B</sub>", "C")} = {FR("25·10⁻⁶ s", "20·10⁻⁹ F")} = 1,25 kΩ, frente a los 4,5 kΩ de A. Como la resistencia es inversamente proporcional al número de canales abiertos, B tiene unas {FR("4,5", "1,25")} = 3,6 veces más canales abiertos.</p>''')
A(res('a) τ<sub>A</sub> = 90 µs y τ<sub>B</sub> = 25 µs: la célula B alcanza antes el voltaje máximo. b) Con el mismo tamaño, la célula B tiene menor resistencia de membrana y, por tanto, más canales abiertos (unas 3,6 veces más).'))

A('<h3>Problema 9 · Conductancia específica, resistencia específica y τ</h3>')
A(enun('Supongamos una célula con un diámetro de 10 μm cuya membrana contiene canales selectivos para K⁺ con una conductancia unitaria de 20 pS. Si en promedio 0,5 canales están abiertos por micrómetro cuadrado, calcular: a. La conductancia específica; b. La resistencia específica; c. La constante de tiempo de la membrana.'))
A(f'''<p><b>a)</b> g<sub>m</sub> = densidad de canales abiertos × conductancia de un canal = 0,5 canales·µm{E('−2')} · 20 pS = 10 pS·µm{E('−2')}. Pasado a cm² (1 cm² = 10{E('8')} µm²): g<sub>m</sub> = 10·10{E('−12')} S · 10{E('8')} cm{E('−2')} = 10{E('−3')} S·cm{E('−2')} = 1 mS·cm{E('−2')}.</p>
<p><b>b)</b> R<sub>m</sub> = {FR("1", "g<sub>m</sub>")} = {FR("1", "10⁻³ S·cm⁻²")} = 10{E('3')} Ω·cm² = 1 kΩ·cm².</p>
<p><b>c)</b> Con valores específicos, el área se cancela y τ no depende del tamaño:</p>''')
A(formula(f'τ = R<sub>m</sub> · C<sub>e</sub> = 10{E("3")} Ω·cm² · 10{E("−6")} F·cm{E("−2")} = 10{E("−3")} s = 1 ms'))
A(f'''<p>Comprobación con valores totales: área = 4π · (5·10{E('−4')} cm)² = 3,14·10{E('−6')} cm²; C = 3,14 pF; R = {FR("10³ Ω·cm²", "3,14·10⁻⁶ cm²")} = 3,2·10{E('8')} Ω; τ = 3,2·10{E('8')} · 3,14·10{E('−12')} = 1 ms.</p>''')
A(res('a) g<sub>m</sub> = 10⁻³ S·cm⁻² (1 mS·cm⁻²). b) R<sub>m</sub> = 10³ Ω·cm² (1 kΩ·cm²). c) τ = 1 ms.'))

# ================================================================== TEMA 11
A('<h2>5.TEMA 11 · POTENCIAL DE ACCIÓN</h2>')
A('<h3>Problema 1 · Cuántos Na⁺ entran en un potencial de acción y cuánto ATP cuesta</h3>')
A(enun('En una neurona de 15 pF de capacidad eléctrica cuyo umbral para generar un potencial de acción está a −45 mV y alcanza un potencial máximo de +60 mV, indique: a. ¿Cuántos iones de sodio pasan del exterior al interior celular durante cada potencial de acción? b. Si la neurona genera cada hora 50 000 potenciales de acción, ¿cuántos moles de ATP harán falta para restituir los gradientes iónicos? Utilice la estequiometría normal de la bomba de Na/K. (N<sub>A</sub> = 6,022·10²³; carga elemental: 1,6·10⁻¹⁹ C.)'))
A(f'''<p><b>a) Planteamiento.</b> En la despolarización (del umbral al pico), la carga que carga el condensador de la membrana la aportan los Na⁺ que entran.</p>
<p><b>1. Cambio de voltaje.</b> ΔV = +60 − (−45) = 105 mV = 0,105 V.</p>
<p><b>2. Carga.</b> Q = C · ΔV = 15·10{E('−12')} F · 0,105 V = 1,575·10{E('−12')} C.</p>''')
A(formula(f'n = {FR("1,575·10⁻¹² C", "1,6·10⁻¹⁹ C")} = 9,84·10{E("6")} iones Na⁺ por potencial de acción'))
A(f'''<p><b>b) 1. Na⁺ que entran en una hora.</b> 9,84·10{E('6')} · 50 000 = 4,92·10{E('11')} Na⁺.</p>
<p><b>2. ATP.</b> La bomba Na⁺/K⁺ ATPasa saca 3 Na⁺ (y mete 2 K⁺) por cada ATP: {FR("4,92·10¹¹", "3")} = 1,64·10{E('11')} moléculas de ATP.</p>''')
A(formula(f'moles de ATP = {FR("1,64·10¹¹", "6,022·10²³")} = 2,72·10{E("−13")} mol de ATP por hora'))
A(res('a) Entran unos 9,8·10⁶ Na⁺ por potencial de acción. b) Hacen falta 2,7·10⁻¹³ moles de ATP por hora.<br>Es un cálculo mínimo: supone que solo entra el Na⁺ justo para cargar la membrana. En realidad entra algo más, porque a la vez sale K⁺.'))

# ================================================================== TEMA 12
A('<h2>6.TEMA 12 · CONDUCCIÓN DEL POTENCIAL DE ACCIÓN</h2>')
A('<h3>Problema 1 · Velocidad, diámetro y constante de espacio</h3>')
A(enun('Dos axones con membranas con las mismas propiedades conducen el potencial de acción con velocidades de A = 50 m/s y B = 80 m/s. Si su mielinización es similar, a. ¿Cuál de ellos tiene mayor diámetro? b. ¿Cuál de ellos tiene una constante de espacio más pequeña?'))
A(f'''<p><b>a)</b> En axones con las mismas propiedades de membrana y una mielinización parecida, la velocidad de conducción aumenta con el diámetro (en las fibras mielínicas, de forma casi proporcional). Un diámetro mayor reduce la resistencia axial, r<sub>a</sub> = {FR("ρ", "πr²")}: la corriente local avanza más fácilmente y despolariza antes el nodo de Ranvier siguiente. El axón B, más rápido, es el de <b>mayor diámetro</b>.</p>
<p><b>b)</b> λ = √{FR("r<sub>m</sub>", "r<sub>a</sub>")} y, con las mismas propiedades de membrana, λ ∝ √r. El axón A, más delgado, tiene mayor resistencia axial y la <b>constante de espacio más pequeña</b>: la corriente se disipa en menos distancia.</p>''')
A(res('a) El axón B (80 m/s) tiene mayor diámetro. b) El axón A (50 m/s) tiene la constante de espacio más pequeña.'))

A('<h3>Problema 2 · Tiempo de un nodo a otro frente a la duración del potencial de acción</h3>')
A(enun('Considere una fibra mielínica que conduce a 100 m/s y cuya distancia internodal es de 1,5 mm (valores propios de una fibra motora de 18 μm de diámetro). a. Teóricamente, ¿cuánto tiempo tardaría un potencial de acción en propagarse de un nodo a otro contiguo? b. Compare el valor obtenido anteriormente con el tiempo que tarda en producirse un potencial de acción. ¿Qué conclusión sacaría de este análisis?'))
A(formula(f'a) &nbsp; t = {FR("distancia", "velocidad")} = {FR("1,5·10⁻³ m", "100 m·s⁻¹")} = 1,5·10{E("−5")} s = 15 µs'))
A(f'''<p><b>b)</b> Un potencial de acción dura 1–2 ms, unas 100 veces más que lo que tarda la señal en ir de un nodo al siguiente (15 µs). Dicho de otra forma: mientras un nodo está todavía en su potencial de acción, la señal ya ha recorrido 1 ms · 100 m·s{E('−1')} = 10 cm, es decir, unos 65 internodos.</p>''')
A(res('''a) 15 µs. b) El paso por el internodo es casi instantáneo comparado con el potencial de acción (15 µs frente a 1–2 ms). Conclusiones: (1) lo que limita la velocidad no es el viaje por el internodo, sino el <b>retraso en cada nodo</b>, el tiempo que tardan en abrirse los canales de Na⁺ voltaje-dependientes y en llegar al umbral; (2) en cada momento el potencial de acción no ocupa un solo nodo: hay <b>muchos nodos despolarizados a la vez</b> a lo largo del axón.'''))

A('</body></html>')
html = ''.join(H)
out = os.path.join(AQUI, 'solucionario_problemas.html')
open(out, 'w').write(html)
os.system(f'python3 {AQUI}/../herramientas/fracciones.py {out} > /dev/null')
os.system(f'python3 {AQUI}/../herramientas/maquetar.py {out} > /dev/null')
os.system(f'python3 {AQUI}/../herramientas/maquetar.py {out} > /dev/null')  # 2.ª pasada: índice con números de página
print('ok', len(html))
