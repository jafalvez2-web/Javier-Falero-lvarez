"""Cambia los esquemas planos del Tema 8 por dibujos 3D (figs_t08.py), cada uno en el sitio del texto que lo explica.
Se puede volver a ejecutar. Después: fracciones.py + maquetar.py"""
import re, os
import figs_t08 as F

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tema08_apuntes.html')
s = open(H).read()

def fig3d(svg, cap):
    return f'<figure>{svg}<figcaption>{cap}</figcaption></figure>'

def cambiar(nombre, marcador, svg, cap):
    global s
    html = fig3d(svg, cap)
    tag, fin = f'<!--3d:{nombre}-->', f'<!--/3d:{nombre}-->'
    if tag in s:
        s = re.sub(rf'<!--3d:{nombre}-->.*?<!--/3d:{nombre}-->', lambda m: tag + html + fin, s, count=1, flags=re.S)
        return
    for m in re.finditer(r'<figure>\s*<svg.*?</figure>', s, re.S):
        if marcador in m.group(0) and '<!--3d:' not in s[max(0, m.start() - 40):m.start()]:
            s = s[:m.start()] + tag + html + fin + s[m.end():]
            return
    raise SystemExit('no encuentro ' + marcador)

cambiar('dos', 'Parte QUÍMICA', F.fig_dos_partes(),
        'Las dos contribuciones al ΔG de transporte: la diferencia de concentración (parte química) y, si la molécula tiene carga, la diferencia de potencial (parte eléctrica). Una molécula sin carga, como la glucosa, solo tiene la parte química.')
cambiar('signos', 'Entra un +', F.fig_signos(),
        'La regla de los signos con una célula a −60 mV: «a donde voy menos de donde vengo», y el signo de la z hace el resto. Los cuatro casos.')
cambiar('eritro', 'Sacar Na⁺ de un eritrocito', F.fig_eritrocito(),
        'El sodio saliendo del glóbulo rojo. Las dos partes van en contra (positivas): el sodio sale hacia donde hay más sodio y, además, es una carga positiva que abandona un interior negativo.')
cambiar('prisec', '1 · PRIMARIO (bomba)', F.fig_primario_secundario(),
        'Los dos tipos de transporte activo. El secundario no toca ATP, pero vive del gradiente de Na⁺ que la bomba Na⁺/K⁺ ATPasa creó gastándolo.')
cambiar('tres', 'COTRANSPORTADOR', F.fig_tres_tipos(),
        'Un ejemplo de cada uno. La bomba Na⁺/K⁺ ATPasa crea el gradiente de Na⁺ gastando ATP; el cotransportador SGLT1 y el intercambiador Na⁺/Ca²⁺ (NCX) viven de ese gradiente.')
cambiar('celula', 'Na⁺/K⁺ (todas las células)', F.fig_celula_atpasas(),
        'Dónde está cada ATPasa del tema. La ATPasa K⁺/H⁺ solo es importante en las células parietales del estómago.')
cambiar('fugas', 'canal de Na⁺: entra Na⁺', F.fig_fugas(),
        'Por qué la bomba Na⁺/K⁺ ATPasa tiene que estar en todas las células: las fugas por los canales son continuas y hay que contrarrestarlas sin parar.')
cambiar('estr', 'sitio del ATP (gran bucle intracelular)', F.fig_estructura_nak(),
        'La ATPasa Na⁺/K⁺ en la membrana. La subunidad α hace todo el trabajo: une Na⁺ y K⁺, une el ATP en su dominio N y se fosforila en el aspartato del dominio P. La subunidad β, muy glicosilada, la acompaña.')
cambiar('electro', 'ELECTROGÉNICA', F.fig_electrogenica(),
        'Electrogénico quiere decir que mueve carga neta a través de la membrana: la bomba Na⁺/K⁺ ATPasa saca una carga positiva en cada ciclo; el intercambiador Cl⁻/HCO₃⁻ no.')
cambiar('ciclo', '① E1', F.fig_ciclo(),
        'El ciclo de dos estados (E1 y E2) de una bomba de tipo P. El fosfato (P) se pega siempre al mismo aspartato del dominio P.')
s = s.replace('<figure><img src="img/diap11.png" style="max-width:55%"></figure>', '')   # ya está el ciclo en 3D
cambiar('digital', 'digital / ouabaína', F.fig_digital(),
        'Por qué los esteroides cardiotónicos hacen que el corazón se contraiga con más fuerza: la cadena de pasos, de la bomba bloqueada a la contracción.')
cambiar('serca', 'lumen del retículo', F.fig_serca_pmca(),
        'Las dos ATPasas de calcio. Cuenta las cargas para saber si una bomba es electrogénica: la SERCA lo es y la PMCA, que lleva 2 H⁺, no.')
cambiar('pln', 'PLN sin fosforilar', F.fig_fosfolambano(),
        'El fosfolambano (PLN). Fosforilado no solo deja de inhibir: aumenta la actividad de la bomba SERCA.')
cambiar('parietal', 'LUZ DEL ESTÓMAGO', F.fig_parietal(),
        'La ATPasa K⁺/H⁺ en la célula parietal, simplificada a lo que entra en el tema. El omeprazol y los demás inhibidores de la bomba de protones la bloquean.')
cambiar('vatp', 'Vesícula de neurotransmisor', F.fig_vatpasa(),
        'La ATPasa de H⁺ vesicular: mete protones en el orgánulo y ese gradiente se aprovecha. Es de tipo V: no se fosforila y el vanadato no le afecta.')
cambiar('epit', 'INTERSTICIO', F.fig_epitelio(),
        'La glucosa atraviesa el epitelio renal o intestinal en tres pasos por dos membranas distintas. La bomba Na⁺/K⁺ ATPasa de la membrana basolateral mantiene el gradiente de sodio del que vive el cotransportador Na⁺/glucosa (SGLT) de la membrana apical.')
cambiar('inter', '3 Na⁺ dentro · 1 Ca²⁺ fuera', F.fig_intercambiadores(),
        'Los tres intercambiadores (antiportadores) del temario, ya vistos en el tema 5.')

# pies de figura vacíos «()» y narración
s = s.replace(' ()</figcaption>', '</figcaption>').replace('la cadena de seis pasos de tus apuntes', 'la cadena de seis pasos')
for a, b in [(' Aclaración mía.', ' (No lo dijo en clase.)'), (' Cuenta mía para que puedas comprobarla.)', ' No lo dijo en clase.)'),
             ('(aclaración mía)', '(no lo dijo en clase)'), (' Analogía mía.', ' (Comparación que no se dijo en clase.)'),
             (' Comprobación mía.)', ' No lo dijo en clase.)')]:
    s = s.replace(a, b)
open(H, 'w').write(s)
print('ok')
