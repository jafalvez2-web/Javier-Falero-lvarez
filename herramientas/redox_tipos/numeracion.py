"""Numeración de los problemas de redox del Tema 7 según los 7 tipos (Javier, dic. 2026):
el tipo 1 lleva P7-6.1 a 6.10, el tipo 2 sigue con 6.11… Las fuentes usan la numeración antigua
(por fechas, P7-6.1 = hidracina…); aquí se traduce al montar los PDF."""
import re

ORDEN = [  # numeración antigua, ya en el orden de los tipos (dentro de cada tipo, del más reciente al más antiguo)
    ['P7-6.6', 'P7-6.7', 'P7-6.9', 'P7-6.10', 'P7-6.11', 'P7-6.12', 'P7-6.14', 'P7-6.16', 'P7-6.18', 'P7-6.19'],
    ['P7-6.1', 'P7-6.4', 'P7-6.8'],
    ['P7-6.2', 'P7-6.3', 'P7-6.24'],
    ['P7-6.5', 'P7-6.15', 'P7-6.17'],
    ['P7-6.20', 'P7-6.21', 'P7-6.25'],
    ['P7-6.22', 'P7-6.23'],
    ['P7-6.13', 'P7-6.26', 'P7-6.27', 'P7-6.28'],
]
NUEVO = {viejo: f'P7-6.{i}' for i, viejo in enumerate((c for t in ORDEN for c in t), 1)}
assert len(NUEVO) == 28 and sorted(NUEVO.values(), key=lambda s: int(s.split('.')[1])) == [f'P7-6.{i}' for i in range(1, 29)]


def renum(text, cortos=False):
    """traduce P7-6.N (y, con cortos=True, también «6.N» sueltos de las listas) a la numeración nueva, todo a la vez"""
    text = re.sub(r'P7-6\.(\d+)(?!\d)', lambda m: NUEVO.get(m.group(0), m.group(0)), text)
    if cortos:
        text = re.sub(r'(?<![\d,.\-])6\.(\d+)(?!\d)', lambda m: NUEVO.get('P7-' + m.group(0), 'P7-' + m.group(0))[3:], text)
    return text
