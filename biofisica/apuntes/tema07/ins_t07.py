"""Mete las figuras 3D (figs_t07.py) en tema07_apuntes.html. Se puede volver a ejecutar.
Uso: python3 ins_t07.py   (después: fracciones.py + maquetar.py)"""
import re, os
import figs_t07 as F

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tema07_apuntes.html')
s = open(H).read()

# --- estructura general de un canal: diapositiva + explicación + dibujo 3D (sustituye al esquema plano)
NUEVO = ('<!--3d:estr--><figure><img src="img/diap06c.png" style="max-width:88mm"></figure>'
 '<p><b>Cómo leer el esquema.</b> Es un canal voltaje-dependiente cortado de arriba abajo, con la bicapa lipídica a los dos lados (fuera a la izquierda, dentro a la derecha). En el centro está el <b>poro</b>, un hueco lleno de agua que atraviesa la proteína. En su entrada exterior están las cargas negativas del <b>filtro de selectividad</b>, que atraen a los cationes y rechazan a los aniones. Los dos cilindros con cargas positivas son el <b>sensor de voltaje</b>: al cambiar el potencial de membrana, esas cargas se desplazan (las flechas dobles) y arrastran a las <b>compuertas</b>, que abren o cierran el poro por un cambio conformacional. Abajo, la <b>proteína de anclaje</b> une el canal al citoesqueleto. La escala indica que todo el canal mide unos pocos nanómetros.</p>'
 '<figure>' + F.fig_estructura_canal() + '<figcaption>El mismo canal en 3D, cortado por la mitad para ver el poro por dentro. Hélices S5 y S6 (doradas) alrededor del poro, hélice S4 con sus cargas positivas a los lados (azules) y, arriba, el filtro con sus cargas negativas, al que llega un Na⁺ todavía hidratado.</figcaption></figure>'
 '<div class="caja"><div class="tit">Esto no lo dijo en clase</div><p>Las cadenas con cargas negativas que salen por fuera, a la izquierda del esquema, son azúcares (glicosilación del canal). La explicación de las hélices S4, S5 y S6 se ve con detalle en el punto 3 del tema.</p></div><!--/3d:estr-->')
s = re.sub(r'<!--3d:estr-->.*?<!--/3d:estr-->', '', s, flags=re.S)
i = s.find('<h3>Estructura general de un canal</h3>')
a = s.find('<figure>', i); b = s.find('</figure>', a) + len('</figure>')
s = s[:a] + NUEVO + s[b:]
open(H, 'w').write(s)
print('ok')
