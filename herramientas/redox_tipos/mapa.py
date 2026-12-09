from comun import *
from numeracion import renum

TIPOS = [
    ('Valoración directa', 'la BASE de todos',
     ['Lo que quiero medir está en el matraz;', 'lo que conozco, en la bureta.', 'Gota a gota hasta que se acaba.'],
     'P7-6.6, 6.7, 6.9, 6.10, 6.11, 6.12, 6.14, 6.16, 6.18, 6.19'),
    ('¿Cuánto hace falta?', 'sin «gasto»',
     ['Te dan la cantidad de uno y te', 'preguntan cuánto del otro hace falta', 'para que reaccione todo.'],
     'P7-6.1, 6.4, 6.8'),
    ('Camino del elemento', 'el Ca no reacciona',
     ['Lo que quiero medir no es redox:', 'lo convierto en algo que sí lo es', '(Ca²⁺ → oxalato) y valoro eso.'],
     'P7-6.2, 6.3, 6.24'),
    ('Contar electrones', 'sin reacción dada',
     ['No te dan el producto, o es raro:', 'e⁻ que da uno = e⁻ que coge el otro.', ''],
     'P7-6.5, 6.15, 6.17'),
    ('Yodometría', 'el I₂ hace de mensajero',
     ['Salen KI (o I⁻) y tiosulfato (S₂O₃²⁻).', 'Lo que mido forma I₂ y valoro el I₂.', ''],
     'P7-6.20, 6.21, 6.25'),
    ('Retrovaloración', 'añado de más',
     ['Añado un exceso conocido; reacciona', 'con la muestra y valoro lo que SOBRA.', 'Lo que reaccionó = añadido − sobra.'],
     'P7-6.22, 6.23'),
    ('Dos valoraciones', 'en cadena o de la misma muestra',
     ['Primero averiguo una concentración', 'y la uso después; o valoro la misma', 'muestra de dos formas distintas.'],
     'P7-6.13, 6.26, 6.27, 6.28'),
]
TIPOS = [(a, b, c, renum(d, cortos=True)) for a, b, c, d in TIPOS]
COLS = ['#7209b9', '#2f6fb3', '#1d9e75', '#b38f00', '#8e44ad', '#c0392b', '#d35400']

o = [titulo(0, '★', 'Redox del Tema 7: los 7 tipos')]
o.append(parrafo(W / 2, 74, ['Lee el enunciado y mira qué tarjeta', 'encaja: así sabes de qué tipo es'], 14, '#444', 'middle'))
y = 110
for i, (t, sub, lin, ej) in enumerate(TIPOS):
    h = 132
    c = COLS[i]
    o.append(f"<rect x='12' y='{y}' width='{W-24}' height='{h}' rx='12' fill='white' stroke='{c}' stroke-width='2.2'/>")
    o.append(f"<rect x='12' y='{y}' width='52' height='{h}' rx='12' fill='{c}'/>")
    o.append(f"<rect x='40' y='{y}' width='24' height='{h}' fill='{c}'/>")
    o.append(texto(38, y + h / 2 + 9, str(i + 1), 26, 'bold', 'white'))
    o.append(texto(78, y + 28, t, 17, 'bold', c, 'start'))
    o.append(texto(W - 26, y + 28, sub, 12, 'normal', '#666', 'end'))
    o.append(parrafo(78, y + 54, [l for l in lin if l], 13.5, '#222'))
    o.append(texto(78, y + h - 12, ej, 11.5, 'bold', '#555', 'start'))
    y += h + 12
cj, hh = caja2(12, y + 4, W - 24, ['En TODOS pasa lo mismo:', 'uno da e⁻ (se oxida) y otro los coge (se reduce)', 'y lo que cambia es CÓMO lo mides'])
o.append(cj)
open('mapa.svg', 'w').write(doc(y + hh + 20, ''.join(o)))
