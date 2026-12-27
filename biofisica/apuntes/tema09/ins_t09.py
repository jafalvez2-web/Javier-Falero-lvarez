"""Cambia los esquemas planos del Tema 9 por dibujos 3D (figs_t09.py), cada uno en el sitio del texto que lo explica.
Se puede volver a ejecutar. Después: fracciones.py + maquetar.py"""
import re, os
import figs_t09 as F

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tema09_apuntes.html')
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

cambiar('dos', 'Presión HIDROSTÁTICA', F.fig_dos_fuerzas(), 'Las dos fuerzas que mueven el agua. La membrana (marrón) deja pasar el agua pero no el soluto (esferas verdes).')
cambiar('tubo', 'sube hasta que la columna', F.fig_tubo(), 'El tubo semipermeable: de la altura h de la columna se mide la presión osmótica.')
cambiar('signo', '1 (origen)', F.fig_signos_agua(), 'Por qué ΔP lleva un signo menos y Δπ no: las dos presiones empujan en sentidos opuestos respecto a su propio gradiente.')
cambiar('masagua', 'lado diluido', F.fig_mas_agua(), '«Esto no rompe ninguna ley»: donde hay más agua la presión osmótica es menor, y al revés.')
cambiar('pistas', 'Pf medido', F.fig_pistas(), 'El razonamiento que lleva a las acuaporinas: un número que no cuadra y un bloqueo que lo explica.')
cambiar('ovo', 'Ovocitos en solución', F.fig_ovocitos(), 'La prueba de la función: con la acuaporina 1 el ovocito se hincha hasta reventar; el control apenas cambia.')
s = s.replace('<figure><img src="img/diap08.png" style="max-width:55%"></figure>', '')
cambiar('topo', 'repetición 1 (S1–S3)', F.fig_topologia(), 'Topología de la acuaporina 1: 6 segmentos en α-hélice, 5 lazos (A–E) y dos tripletes NPA (asparagina, prolina, alanina).')
cambiar('tetra', 'Tetrámero visto desde arriba', F.fig_tetramero(), 'En la membrana la acuaporina se asocia en tetrámeros, pero cada monómero tiene su propio poro; en el canal de K⁺ las cuatro subunidades forman un solo poro.')
cambiar('poro', 'El poro: reloj de arena', F.fig_poro(), 'Paso selectivo del agua. El poro está ajustado para que quepa una molécula de agua y nada más. Dibujo esquemático, no a escala.')
cambiar('restr', 'restricción estrecha', F.fig_restriccion(), 'Hay 13 acuaporinas (AQP0–AQP12). El filtro NPA es igual en todas; lo que cambia es la zona de restricción previa.')
cambiar('rinon', 'mOsm/L del intersticio', F.fig_rinon(), 'El túbulo colector atraviesa el gradiente de la médula (300 → 1200 mOsm/L). Sin ADH es casi impermeable; con ADH se insertan acuaporinas 2 y el agua sale hacia el intersticio.')
cambiar('sigma', 'nada pasa', F.fig_sigma(), 'El coeficiente de reflexión σ: qué fracción del soluto «rebota» en la membrana. Una flecha azul más fina quiere decir que entra menos agua.')
cambiar('tonic', 'ISOTÓNICA', F.fig_tonicidad(), 'Tonicidad: se define por lo que le pasa al volumen de la célula, es decir, por la presión osmótica efectiva.')
cambiar('donnan', 'P⁻ no puede cruzar', F.fig_donnan(), 'Equilibrio de Gibbs-Donnan, en mmol/L. El lado del anión que no puede salir acaba con más partículas y atrae agua. En la célula eso la haría hincharse; lo evita la bomba Na⁺/K⁺ ATPasa.')
cambiar('drv', 'medio hipotónico', F.fig_drv(), 'Disminución reguladora del volumen: la célula hinchada saca solutos y el agua sale detrás.')
cambiar('arv', 'medio hipertónico', F.fig_arv(), 'Aumento regulador del volumen: la célula arrugada mete solutos, aprovechando el gradiente de sodio, y el agua entra detrás.')

# pies de figura vacíos «()» y narración
s = s.replace(' ()</figcaption>', '</figcaption>').replace('la cadena de seis pasos de tus apuntes', 'la cadena de seis pasos')
for a, b in [(' Ejemplo mío.', ' (No lo dijo en clase.)'), (' Aclaración mía.', ' (No lo dijo en clase.)'), (' Cuenta mía para que puedas comprobarla.)', ' No lo dijo en clase.)'),
             ('(aclaración mía)', '(no lo dijo en clase)'), (' Analogía mía.', ' (Comparación que no se dijo en clase.)'),
             (' Comprobación mía.)', ' No lo dijo en clase.)')]:
    s = s.replace(a, b)
open(H, 'w').write(s)
print('ok')
