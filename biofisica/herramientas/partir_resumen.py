"""Parte la lista larga de «Lo que hay que llevar sabido» en tres listas, para que el
paginador pueda seguirla en la misma página en vez de dejar un hueco. Uso: partir_resumen.py X.html"""
import re, sys
h = sys.argv[1]
s = open(h).read()
i = s.find('LO QUE HAY QUE LLEVAR')
a = s.find('<ul', i); z = s.find('</ul>', a)
if i < 0 or a < 0:
    sys.exit(0)
if s.find('</ul>', z + 5) > 0 and s.find('<ul', z) > 0 and s.find('<ul', z) - z < 12:
    sys.exit(0)  # ya partida
ul = s[a:z]; tag = ul[:ul.find('>') + 1]
lis = re.findall(r'<li>.*?</li>', ul, flags=re.S)
if len(lis) < 6:
    sys.exit(0)
k = (len(lis) + 2) // 3
s = s[:a] + '</ul>\n'.join(tag + ''.join(lis[j:j + k]) for j in range(0, len(lis), k)) + s[z:]
open(h, 'w').write(s)
