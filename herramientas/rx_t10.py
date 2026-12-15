"""Reacciones de cada vaso del Tema 10: franja «Reacción» debajo de cada dibujo con vaso grande.
Se deducen de lo que hay dibujado (quién pasa el H a quién, qué parejas hay, qué sal o fuerte se echa);
RX_MANO sustituye a mano las que haga falta."""
import re, html

CADENAS = [
    ['H₂CO₃', 'HCO₃⁻', 'CO₃²⁻'], ['H₃PO₄', 'H₂PO₄⁻', 'HPO₄²⁻', 'PO₄³⁻'], ['CH₃COOH', 'CH₃COO⁻'],
    ['HCOOH', 'HCOO⁻'], ['CH₃CH₂COOH', 'CH₃CH₂COO⁻'], ['BrCH₂COOH', 'BrCH₂COO⁻'], ['C₆H₅COOH', 'C₆H₅COO⁻'],
    ['HA', 'A⁻'], ['HNO₂', 'NO₂⁻'], ['NH₄⁺', 'NH₃'], ['(CH₃)₃NH⁺', '(CH₃)₃N'], ['(CH₃CH₂)₃NH⁺', '(CH₃CH₂)₃N'],
    ['(HOCH₂)₃CNH₃⁺', '(HOCH₂)₃CNH₂'], ['H₂C₂O₄', 'HC₂O₄⁻', 'C₂O₄²⁻'], ['H₂C₃H₂O₄', 'HC₃H₂O₄⁻', 'C₃H₂O₄²⁻'],
    ['H₂C₄H₄O₄', 'HC₄H₄O₄⁻', 'C₄H₄O₄²⁻'], ['H₂C₆H₈O₄', 'HC₆H₈O₄⁻', 'C₆H₈O₄²⁻'],
    ['H₃Cit', 'H₂Cit⁻', 'HCit²⁻', 'Cit³⁻'], ['H₃C₆H₅O₇', 'H₂C₆H₅O₇⁻', 'HC₆H₅O₇²⁻', 'C₆H₅O₇³⁻'],
    ['H₂SO₃', 'HSO₃⁻', 'SO₃²⁻'], ['HSO₄⁻', 'SO₄²⁻'],
]
BASE, ACIDO, POS = {}, {}, {}
for c in CADENAS:
    for i, s in enumerate(c):
        POS[s] = i
        if i + 1 < len(c):
            BASE[s] = c[i + 1]
            ACIDO[c[i + 1]] = s
DEBILES = set(POS)
FUERTES = {'HCl': 'HCl + H₂O → H₃O⁺ + Cl⁻', 'NaOH': 'NaOH → Na⁺ + OH⁻', 'KOH': 'KOH → K⁺ + OH⁻',
           'H₂SO₄': 'H₂SO₄ + H₂O → H₃O⁺ + HSO₄⁻'}
SALES = {'NaHCO₃': 'NaHCO₃ → Na⁺ + HCO₃⁻', 'Na₂CO₃': 'Na₂CO₃ → 2 Na⁺ + CO₃²⁻',
         'CH₃COONa': 'CH₃COONa → Na⁺ + CH₃COO⁻', 'HCOONa': 'HCOONa → Na⁺ + HCOO⁻',
         'KH₂PO₄': 'KH₂PO₄ → K⁺ + H₂PO₄⁻', 'K₂HPO₄': 'K₂HPO₄ → 2 K⁺ + HPO₄²⁻',
         'NaH₂PO₄': 'NaH₂PO₄ → Na⁺ + H₂PO₄⁻', 'Na₂HPO₄': 'Na₂HPO₄ → 2 Na⁺ + HPO₄²⁻',
         'NaHC₄H₄O₄': 'NaHC₄H₄O₄ → Na⁺ + HC₄H₄O₄⁻', 'NH₄Cl': 'NH₄Cl → NH₄⁺ + Cl⁻',
         'TRIS-HCl': '(HOCH₂)₃CNH₃⁺Cl⁻ → (HOCH₂)₃CNH₃⁺ + Cl⁻'}
AGUAS = ('H₂O', 'H₃O⁺', 'OH⁻')


def _tokens(svg):
    out = []
    for x in re.findall(r'>([^<>]+)</text>', svg):
        x = html.unescape(x).strip()
        if x.startswith('→ '):
            x = x[2:].strip()
        out.append(x)
    return out


def _pasa_h(tk):
    if 'H⁺' not in tk:
        return None
    i = tk.index('H⁺')
    if i < 2 or i + 2 >= len(tk):
        return None
    r1, r2, p1, p2 = tk[i - 2], tk[i - 1], tk[i + 1], tk[i + 2]
    ok = lambda s: s in DEBILES or s in AGUAS
    if not all(ok(s) for s in (r1, r2, p1, p2)):
        return None
    flecha = '→' if ('H₃O⁺' in (r1, r2) or 'OH⁻' in (r1, r2)) else '⇌'
    if r1 == r2:
        return f'2 {r1} ⇌ {p2} + {p1}' if POS.get(p2, 0) < POS.get(p1, 0) else f'2 {r1} ⇌ {p1} + {p2}'
    if r1 in AGUAS and r2 not in AGUAS:
        r1, r2, p1, p2 = r2, r1, p2, p1
    return f'{r1} + {r2} {flecha} {p1} + {p2}'


def _equilibrio(s):
    if s in BASE and s in ACIDO:
        return f'2 {s} ⇌ {ACIDO[s]} + {BASE[s]}'
    if s in BASE:
        return f'{s} + H₂O ⇌ {BASE[s]} + H₃O⁺'
    return f'{s} + H₂O ⇌ {ACIDO[s]} + OH⁻'


def reacciones(svg, valorante=None):
    tk = _tokens(svg)
    lin = []
    for f, r in FUERTES.items():
        if f in tk:
            lin.append(r)
    for f, r in SALES.items():
        if f in tk:
            lin.append(r)
    pr = _pasa_h(tk)
    deb = [s for s in dict.fromkeys(tk) if s in DEBILES]
    if valorante and deb:
        if valorante == 'OH':
            p = max(deb, key=lambda s: POS[s])
            if p in ACIDO:
                lin.append(f'{ACIDO[p]} + OH⁻ → {p} + H₂O')
        else:
            p = min(deb, key=lambda s: POS[s])
            if p in BASE:
                lin.append(f'{BASE[p]} + H₃O⁺ → {p} + H₂O')
    if pr:
        lin.append(pr)
    else:
        pares = [a for a in deb if a in BASE and BASE[a] in deb]
        if pares:
            for a in pares[:2]:
                lin.append(f'{a} + H₂O ⇌ {BASE[a]} + H₃O⁺')
        else:
            for s in deb[:2]:
                lin.append(_equilibrio(s))
    return list(dict.fromkeys(lin))
