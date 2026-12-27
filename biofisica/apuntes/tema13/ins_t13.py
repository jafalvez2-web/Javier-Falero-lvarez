"""Mete las figuras 3D (figs_t13.py) en tema13_apuntes.html. Se puede volver a ejecutar: reemplaza lo que metió antes.
Uso: python3 ins_t13.py   (después: fracciones.py + maquetar.py)"""
import re, os
import figs_t13 as F

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tema13_apuntes.html')
s = open(H).read()
s = re.sub(r'<!--3d:(\w+)-->.*?<!--/3d:\1-->', '', s, flags=re.S)

def fig(svg, cap=''):
    return f'<figure>{svg}' + (f'<figcaption>{cap}</figcaption>' if cap else '') + '</figure>'

def tras(titulo, ancla, nombre, html):
    """Inserta html justo después de la primera aparición de 'ancla' que sigue al título."""
    global s
    i = s.find('>' + titulo + '<')
    assert i > 0, titulo
    j = s.find(ancla, i)
    assert j > 0, ancla
    j += len(ancla)
    s = s[:j] + f'<!--3d:{nombre}-->{html}<!--/3d:{nombre}-->' + s[j:]

# ---- 1. sinapsis excitadora e inhibidora
tras('Morfología de las aferencias sinápticas', '</table>', 'sinap', fig(F.fig_sinapsis_3d(),
    'Las dos sinapsis por dentro. Arriba, el terminal presináptico con sus vesículas; en medio, la hendidura con el neurotransmisor recién liberado; abajo, la membrana postsináptica con el receptor-canal (un canal activado por ligando) y la respuesta que produce.') +
    '''<p><b>Por qué una despolariza y la otra hiperpolariza.</b> En la sinapsis excitadora, el glutamato abre un receptor-canal permeable a cationes (sobre todo Na⁺). El Na⁺ entra a favor de su gradiente, porque su potencial de equilibrio está muy por encima del reposo, y la membrana se despolariza: es el PPSE. En la sinapsis inhibidora, el GABA o la glicina abren un receptor-canal permeable a Cl⁻. El potencial de equilibrio del Cl⁻ está cerca o algo por debajo del reposo, así que la membrana se queda ahí o se hiperpolariza un poco: es el PPSI. En los dos casos, por Goldman, la membrana se va hacia el potencial de equilibrio del ion al que se ha hecho permeable.</p>''')

# ---- 2. sumaciones
tras('Suma de aferencias sinápticas', '<figure><img src="img/diap08.png"></figure>', 'suma',
    '<p><b>Las sumaciones, paso a paso.</b> En cada viñeta se ve qué sinapsis se activan (círculo discontinuo) y, debajo, el voltaje en el cono axónico, que es donde se decide si hay potencial de acción. Las líneas discontinuas de colores son cada PPSE o PPSI por separado; la línea negra es su suma.</p>' +
    fig(F.fig_sumacion_temporal(),
        'Sumación temporal. Un PPSE solo no llega al umbral. Si la MISMA sinapsis se activa otra vez antes de que el primero se haya apagado, el segundo empieza «subido» encima del primero, y el tercero encima de los dos: se llega al umbral y se dispara.') +
    '''<p>La sumación temporal depende de la <b>constante de tiempo τ</b> (tema 10). Cuanto mayor es τ, más tarda en apagarse cada PPSE y más fácil es que el siguiente le pille todavía subido.</p>''' +
    fig(F.fig_sumacion_espacial(),
        'Sumación espacial. Tres sinapsis DISTINTAS, en tres dendritas, se activan casi a la vez: sus PPSE llegan juntos al cono y se suman hasta el umbral. A la derecha, dos PPSE y un PPSI a la vez: el PPSI resta y la suma se queda por debajo del umbral.') +
    '''<p>La sumación espacial depende de la <b>constante de espacio λ</b>: cuanto mayor es λ, más amplitud conserva cada PPSE al llegar desde su dendrita hasta el cono. La neurona no «cuenta» sinapsis: suma voltajes en el cono, con los PPSE en positivo y los PPSI en negativo.</p>''')

# ---- 3. compartimentos
tras('Compartimentos neuronales de integración', '<figure class="peq"><img src="img/diap09.png"></figure>', 'comp', fig(F.fig_compartimentos_3d(),
    'Las cuatro zonas de la neurona y lo que hace cada una. Los botones E (excitadores) e I (inhibidores) son terminales de otras neuronas; el PA que nace en la zona de disparo viaja hasta los terminales.'))

# ---- 4. localización
tras('Importancia de la localización de la aferencia sináptica', 'estén sobre todo en el soma.</p>', 'loc', fig(F.fig_localizacion_3d(),
    'La misma sinapsis excitadora en dos sitios. Junto al soma, su PPSE llega al cono casi entero. En la punta de una dendrita, el PPSE se va haciendo más pequeño por el camino (se escapa corriente por la membrana, según λ) y al cono llega muy poco.'))

open(H, 'w').write(s)
print('ok')
