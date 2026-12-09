from comun import *
from numeracion import renum
o = [titulo(0, 1, 'Tipo 1 · Valoración directa')]
o.append(parrafo(W / 2, 72, [renum('Ejemplo: P7-6.10 · % de Fe en un mineral')], 14, '#444', 'middle'))
cj, h = caja2(14, 88, W - 28, ['El enunciado, en corto:', '0,9132 g de mineral se disuelven en HCl y el Fe', 'queda como Fe²⁺. Se valora con 28,72 mL de', 'K₂Cr₂O₇ 0,05051 M (pasa a Cr³⁺). ¿% de Fe?'], '#444', '#f4f4f4', 13.5)
o.append(cj)
y = 88 + h + 18

# Momento 1
o.append(momento(y, 1, 'Preparo lo que quiero medir'))
y += 50
o.append(balanza(110, y + 120, '0,9132 g', 'mineral'))
o.append(flecha(180, y + 70, 250, y + 70, '+ HCl'))
o.append(erlenmeyer(340, y + 140, 120, 110, '#e8f6e0', .55, [('Fe²⁺', 'r'), ('Fe²⁺', 'r'), ('Fe²⁺', 'r'), ('Cl⁻', 'e')]))
o.append(parrafo(420, y + 40, ['Todo el Fe', 'queda en el', 'matraz como', 'Fe²⁺.'], 13, '#222'))
o.append(parrafo(28, y + 178, ['Aquí está lo que quiero medir, pero NO sé cuánto hay.'], 13.5, '#7209b9'))
y += 200

# Momento 2
o.append(momento(y, 2, 'Lleno la bureta con lo que conozco'))
y += 50
o.append(bureta(130, y + 6, y + 120, None, None, soporte=False, liquido='#f6b26b'))
o.append(parrafo(170, y + 30, ['K₂Cr₂O₇ 0,05051 M (naranja)', 'Sé su concentración: es el «patrón».', 'Lo que mida en mL lo paso a moles.'], 13.5, '#222', bold_first=True))
y += 150

# Momento 3: zoom de una gota
o.append(momento(y, 3, 'Cae una gota: qué pasa dentro'))
y += 56
o.append(f"<rect x='14' y='{y}' width='{W-28}' height='300' rx='14' fill='#fbfdff' stroke='#9aa3ab' stroke-width='2' stroke-dasharray='6 4'/>")
o.append(texto(W / 2, y + 26, 'ZOOM', 12, 'bold', '#9aa3ab'))
cx, cy = 150, y + 150
o.append(chip(cx, cy, 'Cr₂O₇²⁻', 'ox', 15))
o.append(texto(cx, cy + 34, 'llega de la bureta', 12, 'normal', '#7a2e00'))
o.append(texto(cx, cy + 52, 'coge 6 e⁻', 14, 'bold', '#d35400'))
for k in range(6):
    fy = y + 52 + k * 40
    o.append(chip(440, fy, 'Fe²⁺', 'red', 13))
    o.append(flecha_e(410, fy, cx + 56, cy - 6 + (k - 2.5) * 6, 0, False))
    o.append(elec(300 + (k % 2) * 30, fy + (cy - fy) * .35))
o.append(texto(500, y + 290, 'cada Fe²⁺ da 1 e⁻', 12, 'bold', '#2f6fb3', 'end'))
y += 312
o.append(parrafo(28, y + 6, ['Resultado de esa gota:'], 13.5, '#222', bold_first=True))
o.append(chip(150, y + 36, '2 Cr³⁺ (verde)', 'prod', 13))
o.append(chip(370, y + 36, '6 Fe³⁺', 'prod', 13))
o.append(parrafo(W / 2, y + 74, ['1 dicromato «se come» 6 Fe²⁺: ESA es la relación 1 : 6'], 13.5, '#7209b9', 'middle'))
y += 94

# Momento 4: se va gastando
o.append(momento(y, 4, 'Sigo echando gotas'))
y += 50
for k, (frac, et) in enumerate(((1, 'al principio'), (.55, 'a mitad'), (.12, 'casi al final'))):
    x = 40 + k * 170
    o.append(f"<rect x='{x}' y='{y+10}' width='130' height='26' rx='6' fill='#eee' stroke='#999'/>")
    o.append(f"<rect x='{x}' y='{y+10}' width='{130*frac}' height='26' rx='6' fill='#9cc3ee'/>")
    o.append(texto(x + 65, y + 28, 'Fe²⁺', 12, 'bold', '#123e6b'))
    o.append(texto(x + 65, y + 56, et, 12, 'normal', '#444'))
o.append(parrafo(28, y + 88, ['Cada gota se come unos cuantos Fe²⁺: el Fe²⁺ del matraz baja.'], 13.5, '#222'))
y += 108

# Momento 5: punto final
o.append(momento(y, 5, 'Se acaba el Fe²⁺: punto final'))
y += 50
o.append(bureta(110, y + 4, y + 110, None, None, soporte=False, liquido='#f6b26b'))
o.append(erlenmeyer(110, y + 190, 100, 70, '#cfead6', .55, [('Cr³⁺', 'prod'), ('Fe³⁺', 'prod')]))
o.append(parrafo(190, y + 30, ['Ya no queda Fe²⁺: la siguiente', 'gota de dicromato no tiene a quién', 'quitar electrones → se nota el', 'cambio de color → CIERRO la llave', 'y leo lo gastado: 28,72 mL.'], 13.5, '#222'))
y += 216

# Qué calculo
o.append(momento(y, 6, 'Qué calculo con lo que he medido'))
y += 50
pasos = [('28,72 mL × 0,05051 M', '= 1,451·10⁻³ mol de Cr₂O₇²⁻'), ('× 6 (1 dicromato : 6 Fe²⁺)', '= 8,704·10⁻³ mol de Fe'), ('× 55,845 g/mol', '= 0,4861 g de Fe'), ('÷ 0,9132 g × 100', '= 53,23 % de Fe')]
for k, (a, b) in enumerate(pasos):
    yy = y + k * 58
    o.append(f"<rect x='28' y='{yy}' width='{W-56}' height='44' rx='10' fill='#f6effb' stroke='#7209b9'/>")
    o.append(texto(44, yy + 19, a, 13.5, 'bold', '#7209b9', 'start'))
    o.append(texto(44, yy + 37, b, 13.5, 'normal', '#222', 'start'))
    if k < 3:
        o.append(f"<path d='M{W/2} {yy+44} V{yy+58}' stroke='#7209b9' stroke-width='2.4' marker-end='url(#pta)'/>")
y += 4 * 58 + 10
cj, h = caja2(14, y, W - 28, ['Las 3 preguntas de SIEMPRE:', '¿Qué hay en el matraz? (lo que no sé)', '¿Qué hay en la bureta? (lo que sé)', '¿Cuántos e⁻ da uno y coge el otro? → la relación'])
o.append(cj)
open('tipo1.svg', 'w').write(doc(y + h + 16, ''.join(o)))
