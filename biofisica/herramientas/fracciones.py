"""Convierte fracciones escritas con barra (a / b) en fracciones verticales HTML.
Uso: fix(html) -> (html_nuevo, lista_de_cambios). Solo toca el texto del <body>, fuera de <svg>, <style>, <script> y de las etiquetas."""
import re

CSS = ('<style>.fr{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;margin:0 .12em;line-height:1.12}'
       '.fr>span{display:block;padding:0 .18em;white-space:nowrap}.fr>span:first-child{border-bottom:1.1px solid currentColor;padding-bottom:.05em}'
       '.fr>span:last-child{padding-top:.08em}sup .fr,sub .fr{font-size:88%;line-height:1.05}</style>\n')

OKTAGS = {'sub', 'sup', 'i', 'em'}
PAIRS = {')': '(', ']': '['}
OPEN = {'(': ')', '[': ']'}
STOP = set(' \t\n\u00a0=«»,;:+<|') | {'\u2009'}

# Barras que NO son fracciones (unidades, parejas de iones, palabras alternativas, rótulos)
SKIP_RE = [
    r'[⁺⁻]$',                       # Na⁺/K⁺, Cl⁻/HCO₃⁻
]
SKIP_PAIRS = {
    ('m', 's'), ('km', 'h'), ('J', 'mol'), ('kJ', 'mol'), ('µF', 'cm²'), ('mV', 'ms'), ('N', 'C'), ('V', 'm'), ('C', 'V'), ('F', 'm'),
    ('pF', 'm'), ('V', 'A'), ('mol', 'L'), ('g', 'mol'), ('kcal', 'mol'), ('cal', 'mol'), ('mmol', 'L'), ('V', 'div'),
    ('ms', 'div'), ('VOLTS', 'DIV'), ('TIME', 'DIV'), ('A', 'D'), ('I', 'V'), ('P', '4'), ('AC', 'GND'), ('dentro', 'fuera'),
    ('plata', 'cloruro'), ('simporte', 'antiporte'), ('glicerol', 'esfingosina'), ('fosfato', 'azúcar'), ('micela', 'bicapa'),
    ('bicapa', 'vesícula'), ('autoinmunes', 'tóxicas'), ('ext.', 'int'), ('α2', 'δ'), ('mV', 'z'), ('1', '3'), ('N·m²', 'C²'),
    ('Ag', 'AgCl'), ('GND', 'DC'), ('entra', 'qué'), ('fuera', '2'), ('efectiva', 'π'), ('ar', 'R'), ('m', 's?'), ('μF', 'cm²?'),
    ('J', 'C'), ('cm', '(s·atm)'), ('5', '140'), ('110', '10'), ('145', '15'), ('−80', '−90'), ('micela/bicapa', 'vesícula'), ('Ca²⁺', '2'),
    ('mol', 'm³'), ('m³', 's'), ('cm', 's'), ('mS', 'cm²'), ('µA', 'cm²'), ('Ω·cm', ''), ('m', 's²'),
}

def _tag_at_end(s, j):
    """s[j] == '>' : devuelve (inicio, nombre) de la etiqueta que acaba en j."""
    i = s.rfind('<', 0, j)
    m = re.match(r'</?([a-zA-Z0-9]+)', s[i:j + 1])
    return i, (m.group(1).lower() if m else '')

def left_operand(s, k):
    j = k - 1
    while j >= 0 and s[j] in ' \u00a0\u2009': j -= 1
    end = j + 1
    depth = 0
    while j >= 0:
        c = s[j]
        if c == '>':
            i, name = _tag_at_end(s, j)
            if name in OKTAGS:
                if s[i + 1] == '/': depth += 1; j = i - 1; continue
                if depth > 0: depth -= 1; j = i - 1; continue
            break
        if c in PAIRS:
            op = PAIRS[c]; depth = 0; jj = j
            while jj >= 0:
                if s[jj] == '>':
                    i, _ = _tag_at_end(s, jj); jj = i - 1; continue
                if s[jj] == c and c != '|': depth += 1
                elif s[jj] == op:
                    if c == '|' and jj != j: break
                    if c != '|':
                        depth -= 1
                        if depth == 0: break
                jj -= 1
            if jj < 0: break
            j = jj - 1; continue
        if c in ',.\u2009' and j > 0 and s[j - 1].isdigit() and s[j + 1:j + 2].isdigit(): j -= 1; continue
        if c in STOP or c in '([': break
        j -= 1
    return j + 1, end

def right_operand(s, k):
    j = k + 1
    while j < len(s) and s[j] in ' \u00a0\u2009': j += 1
    start = j
    depth = 0
    while j < len(s):
        c = s[j]
        if c == '<':
            e = s.find('>', j); m = re.match(r'</?([a-zA-Z0-9]+)', s[j:e + 1])
            if m and m.group(1).lower() in OKTAGS:
                if s[j + 1] != '/': depth += 1; j = e + 1; continue
                if depth > 0: depth -= 1; j = e + 1; continue
            break
        if c in ',' and s[j - 1:j].isdigit() and s[j + 1:j + 2].isdigit(): j += 1; continue
        if c in OPEN:
            cl = OPEN.get(c, '|'); depth = 0; jj = j
            while jj < len(s):
                if s[jj] == '<':
                    jj = s.find('>', jj) + 1; continue
                if s[jj] == c and c != '|': depth += 1
                elif s[jj] == cl:
                    if c == '|' and jj != j: break
                    if c != '|':
                        depth -= 1
                        if depth == 0: break
                jj += 1
            if jj >= len(s): break
            j = jj + 1; continue
        if c in STOP or c in ')].' and not (c == '.' and j + 1 < len(s) and s[j + 1].isdigit()): break
        if c == '/': break
        j += 1
    # no dejar puntuación final
    while j > start and s[j - 1] in '.,;:': j -= 1
    return start, j

def plain(x):
    return re.sub(r'<[^>]+>', '', x)

def strip_parens(x):
    p = plain(x).strip()
    if p.startswith('(') and p.endswith(')'):
        # comprobar que el paréntesis exterior envuelve todo
        d = 0
        for i, c in enumerate(p):
            d += (c == '(') - (c == ')')
            if d == 0 and i < len(p) - 1: return x
        a = x.find('('); b = x.rfind(')')
        return x[:a] + x[a + 1:b] + x[b + 1:]
    return x

def fix(html, skip_extra=()):
    html = re.sub(r'\(([^()<>]{1,30})\)<sup>1/2</sup>', r'√(\1)', html)
    html = re.sub(r'(\d{1,3}) (\d{3}) / ', '\\1\u2009\\2 / ', html)
    html = html.replace('π efectiva / π real', '<span class="fr"><span>π efectiva</span><span>π real</span></span>')
    head_end = html.find('<body')
    if head_end < 0: head_end = html.find('<h1>')
    out = []; changes = []
    # zonas protegidas
    prot = [(m.start(), m.end()) for m in re.finditer(r'<(svg|style|script|title)\b.*?</\1>', html, re.S)]
    def protected(i):
        return i < head_end or any(a <= i < b for a, b in prot)
    s = html; pos = 0; res = ''
    k = 0
    i = 0
    while True:
        k = s.find('/', i)
        if k < 0: break
        # dentro de etiqueta?
        lt = s.rfind('<', 0, k); gt = s.rfind('>', 0, k)
        if lt > gt or protected(k) or s[k - 1:k + 1] == '</' or s[k:k + 2] == '/>':
            i = k + 1; continue
        a, a2 = left_operand(s, k); b1, b = right_operand(s, k)
        L = s[a:a2]; R = s[b1:b]
        pl, pr = plain(L).strip(), plain(R).strip()
        bad = (not pl or not pr or pl.startswith('http') or any(re.search(r, pl) for r in SKIP_RE)
               or (pl.split('·')[-1].split(' ')[-1], pr) in SKIP_PAIRS or (pl, pr) in SKIP_PAIRS or (pl + '/' + pr) in skip_extra
               or pl in ('J', 'kJ', 'cal', 'kcal', 'mol', 'C', 'S', 'mS', 'nS', 'pS', 'µS', 'Ω', 'V', 'A') and pr.startswith('(') and re.fullmatch(r'\([A-Za-zµΩ²³·]+\)', pr)
               or pr in ('s', 'ms', 'mol', 'cm²', 'L', 'min', 'h', 'div', 'DIV', 'cm', 'm²', 'C²', 's²', 'atm', 'K', 'V', 'm', 'mV', 'kg')
               and not re.search(r'[ΔdT]', pl[:2]))
        if bad:
            i = k + 1; continue
        new = f'<span class="fr"><span>{strip_parens(L)}</span><span>{strip_parens(R)}</span></span>'
        changes.append(pl + ' / ' + pr)
        s = s[:a] + new + s[b:]
        prot = [(m.start(), m.end()) for m in re.finditer(r'<(svg|style|script|title)\b.*?</\1>', s, re.S)]
        i = a + len(new)
    if changes and '.fr{display' not in s:
        s = s.replace('</head>', CSS + '</head>', 1) if '</head>' in s else CSS + s
    return s, changes

# ---------------------------------------------------------------------------
# Aplicación a un HTML de apuntes: texto + dibujos SVG (vía fracciones.js)
import os
JS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fracciones.js')
PRE = [  # retoques de rótulos SVG para que el denominador quede bien cogido
    ('>V / V máx<', '>V / V<tspan baseline-shift="sub" font-size="75%">máx</tspan><'),
    ('π real / π teórica', 'π<tspan baseline-shift="sub" font-size="75%">real</tspan> / π<tspan baseline-shift="sub" font-size="75%">teórica</tspan>'),
    ('k T / (6 π r η)', 'k·T / (6 π r η)'),
    ('su r_m y su c_m, y entre parches está r_a', 'su r<sub>m</sub> y su c<sub>m</sub>, y entre parches está r<sub>a</sub>'),
    ('I_c = C_m', 'I<sub>c</sub> = C<sub>m</sub>'),
    ('r_m/r_a', 'r<sub>m</sub>/r<sub>a</sub>'),
]

def aplicar(path):
    s = open(path, encoding='utf-8').read()
    for a, b in PRE: s = s.replace(a, b)
    s, cambios = fix(s)
    js = open(JS_PATH, encoding='utf-8').read()
    s = re.sub(r'<script data-fracciones>.*?</script>\n?', '', s, flags=re.S)
    tag = '<script data-fracciones>' + js + '</script>\n'
    s = s.replace('</body>', tag + '</body>') if '</body>' in s else s + tag
    s = re.sub(r'<style>\.fr\{display.*?</style>\n?', '', s, flags=re.S)
    s = s.replace('</head>', CSS + '</head>', 1) if '</head>' in s else CSS + s
    open(path, 'w', encoding='utf-8').write(s)
    return cambios

if __name__ == '__main__':
    import sys
    for p in sys.argv[1:]:
        c = aplicar(p)
        print(p, len(c), 'fracciones de texto')
