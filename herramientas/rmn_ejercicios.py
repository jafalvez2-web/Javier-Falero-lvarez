"""10 ejercicios de RMN seleccionados (Serie 4 + exámenes) para practicar, con soluciones al final.
python rmn_ejercicios.py -> organica/apuntes/espectroscopia/RMN_10_ejercicios.pdf"""
import os, subprocess, tempfile
from rmn_chuleta import mol_svg, CSS, INK, MUTE, ACC

H_ = os.path.dirname(os.path.abspath(__file__))
ESP = os.path.join(os.path.dirname(H_), 'organica', 'apuntes', 'espectroscopia')
IMG = os.path.join(ESP, 'img_ej')
OUT = os.path.join(ESP, 'RMN_10_ejercicios.pdf')
img = lambda f, w=100: f'<img src="file://{os.path.join(IMG, f)}" style="width:{w}%">'

# (titulo, fuente, formula, datos, imagenes, pide, practica, solucion)
E = [
 dict(t='Un alcohol pequeño', src='Serie 4 · espectro 3', f='C₃H₈O', d='100 MHz.',
      im=[('s3_h.png', 80)], pide='Deduce la estructura y asigna las señales.',
      pr='isopropilo (d 6H + hept 1H) · OH que no acopla',
      ins='(6 + 2 − 8)/2 = <b>0</b>',
      sig=[('1,25', '6H', 'd', '(CH₃)₂CH–'), ('2,25', '1H', 's', '–OH'), ('3,85', '1H', 'hept', '–CH(OH)–')],
      smi='CC(C)O', name='propan-2-ol (isopropanol)',
      claves=['6H doblete + 1H heptuplete = isopropilo.',
              'El 1H singulete es el OH: no se acopla con nada.',
              'El CH a 3,85 está muy desapantallado → lleva el O.']),
 dict(t='Un halogenuro con triple enlace', src='Serie 4 · espectro 6', f='C₃H₃Cl', d='100 MHz. IR: banda a 2120 cm⁻¹.',
      im=[('s6_h.png', 80)], pide='Deduce la estructura y asigna las señales.',
      pr='insaturaciones = 2 · alquino terminal · IR · acoplamiento a larga distancia',
      ins='(6 + 2 − 3 − 1)/2 = <b>2</b>',
      sig=[('2,3', '1H', 't', '≡C–H'), ('4,05', '2H', 'd', '–CH₂–Cl')],
      smi='ClCC#C', name='3-cloroprop-1-ino (cloruro de propargilo)',
      claves=['2 insaturaciones en 3 C + IR a 2120 → C≡C.',
              'El ≡C–H sale a ≈ 2,3 (apantallado por el triple enlace).',
              'Se ven acoplados a través del triple enlace: el CH₂ es doblete y el ≡C–H triplete.',
              'Se descarta el aleno H₂C=C=CHCl: daría otras señales y absorbe hacia 1950 cm⁻¹.']),
 dict(t='Alcohol aromático', src='Serie 4 · espectro 13', f='C₉H₁₂O',
      d='60 MHz. IR: 3400–3300 (ancha), 2950, 1600, 1490, 1100, 900, 750, 700 cm⁻¹. La señal indicada desaparece al añadir D₂O.',
      im=[('s13_h.png', 80)], pide='Deduce la estructura y asigna las señales.',
      pr='benceno monosustituido · OH con D₂O · fragmento CH(OH)–CH₂–CH₃',
      ins='(18 + 2 − 12)/2 = <b>4</b> → benceno',
      sig=[('≈ 1,4', '3H', 't', 'CH₃–'), ('≈ 1,9', '2H', 'm', '–CH₂–'), ('2,8', '1H', 's (se borra con D₂O)', '–OH'),
           ('4,95', '1H', 't', '–CH(OH)–'), ('7,15', '5H', 's', 'C₆H₅–')],
      smi='CCC(O)c1ccccc1', name='1-fenilpropan-1-ol',
      claves=['5H a 7,2 + IR 750 y 700 → monosustituido.',
              'Desaparece con D₂O + IR ancha a 3400 → OH.',
              '1H triplete a 4,95: un CH que ve a un CH₂ y lleva el OH y el fenilo.']),
 dict(t='Aromático con dos O', src='Serie 4 · espectro 11', f='C₈H₈O₂',
      d='100 MHz. IR: 3030, 2820, 2700, 1715, 1610, 1580 cm⁻¹.',
      im=[('s11_h.png', 80)], pide='Deduce la estructura. Justifica dónde va el CH₃.',
      pr='para-disustituido · aldehído (RMN + IR) · usar el δ del CH₃ para decidir',
      ins='(16 + 2 − 8)/2 = <b>5</b> → benceno + C=O',
      sig=[('3,6', '3H', 's', '–O–CH₃'), ('7,05', '2H', 'd', 'H orto al OCH₃'), ('7,75', '2H', 'd', 'H orto al CHO'),
           ('9,9', '1H', 's', '–CHO')],
      smi='COc1ccc(C=O)cc1', name='p-metoxibenzaldehído',
      claves=['Dos dobletes de 2H → para.',
              '1H s a 9,9 + IR 2820 y 2700 → aldehído.',
              'Clave: un CH₃ sobre el anillo saldría a ≈ 2,3; a 3,6 tiene que estar unido a O. Se descarta CH₃–C₆H₄–COOH.']),
 dict(t='Ácido aromático', src='Serie 4 · espectro 22', f='C₈H₈O₂',
      d='IR: 3400–3200 (muy ancha), 3030, 1720, 1610, 1580 cm⁻¹.',
      im=[('s22_h.png', 80)], pide='Deduce la estructura y compárala con la del ejercicio 4 (misma fórmula).',
      pr='ácido carboxílico (δ 11) · CH₃ sobre el anillo · isómeros con la misma fórmula',
      ins='(16 + 2 − 8)/2 = <b>5</b>',
      sig=[('2,25', '3H', 's', 'CH₃ sobre el anillo'), ('7,25', '2H', 'd', 'H orto al CH₃'), ('8,0', '2H', 'd', 'H orto al COOH'),
           ('11', '1H', 's', '–COOH')],
      smi='Cc1ccc(C(=O)O)cc1', name='ácido p-toluico (4-metilbenzoico)',
      claves=['1H s a 11 + IR muy ancha + 1720 → COOH.',
              'Ahora el CH₃ sale a 2,25 → está sobre el anillo (comparado con el 3,6 del ejercicio 4).',
              'El doblete a 8,0 está junto al COOH, que atrae electrones.']),
 dict(t='Éster con nitrilo', src='Serie 4 · espectro 18', f='C₆H₉NO₂',
      d='IR: 2960, 2870, 2250, 1735, 1190 cm⁻¹.',
      im=[('s18.png', 65)], pide='Deduce la estructura y asigna las señales.',
      pr='el C≡N cuenta 2 insaturaciones · éster etílico · CH₃–CH&lt;',
      ins='(12 + 2 + 1 − 9)/2 = <b>3</b>',
      sig=[('≈ 1,3', '3H', 't', 'CH₃–CH₂–O'), ('≈ 1,6', '3H', 'd', 'CH₃–CH&lt;'), ('≈ 3,1–3,5', '1H', 'c', '–CH(CN)–'),
           ('≈ 4,3', '2H', 'c', '–O–CH₂–')],
      smi='CCOC(=O)C(C)C#N', name='2-cianopropanoato de etilo',
      claves=['IR 2250 → C≡N (cuenta 2). IR 1735 + 1190 → éster. Total: 3 insaturaciones ✓.',
              '3H t + 2H c con el CH₂ a ≈ 4,3 → O–CH₂–CH₃ (éster etílico).',
              '3H d + 1H c → CH₃–CH&lt;. El CH lleva el CN y el COOEt.',
              'Los δ son lecturas aproximadas del espectro.']),
 dict(t='Dos isómeros con la misma fórmula', src='Serie 4 · espectros 23 y 24', f='C₈H₁₂O₄ (los dos)',
      d='IR (los dos): 1720, 1610, 1580 cm⁻¹. Arriba, el espectro A (23); abajo, el B (24).',
      im=[('s23_h.png', 62), ('s24_h.png', 62)], pide='Deduce las dos estructuras. ¿Qué los diferencia?',
      pr='simetría (6H t + 4H c) · H vinílicos equivalentes → singulete · cis vs trans',
      ins='(16 + 2 − 12)/2 = <b>3</b> → 2 C=O + 1 C=C',
      sig=[('1,25–1,3', '6H', 't', '2 × CH₃'), ('4,1–4,2', '4H', 'c', '2 × O–CH₂'),
           ('6,85 (A) / 6,2 (B)', '2H', 's', '–CH=CH–')],
      smi='CCOC(=O)/C=C/C(=O)OCC', name='A = fumarato de dietilo (E) · B = maleato de dietilo (Z)',
      claves=['6H t + 4H c → dos etilos iguales → molécula simétrica.',
              'El CH₂ a 4,1 está sobre O → dos ésteres etílicos.',
              '2H singulete: los dos H vinílicos son equivalentes y no se acoplan entre sí.',
              'Diferencia: los vinílicos del trans (fumarato) salen a 6,85; los del cis (maleato), a 6,2.']),
 dict(t='Examen 2.º parcial, enero 2022 · Quinta', src='examen 11/01/2022', f='C₉H₁₁NO₂',
      d='300 MHz, CDCl₃. La señal a δ 7,71 ppm (2H) desaparece <b>muy lentamente</b> al deuterar. Se da también el IR.',
      im=[('e22_rmn.png', 70), ('e22_ir.png', 62)], pide='Deduce la estructura del compuesto.',
      pr='benceno orto · amida primaria (D₂O lento + IR) · etoxi sobre el anillo',
      ins='(18 + 2 + 1 − 11)/2 = <b>5</b> → benceno + C=O',
      sig=[('1,45', '3H', 't', '–OCH₂CH₃'), ('4,2', '2H', 'c', '–OCH₂CH₃'), ('7,02', '1H', 'd', 'H-3 (orto al O)'),
           ('7,14', '1H', 't', 'H-5'), ('7,45', '1H', 't', 'H-4'), ('7,71', '2H', 's ancho', '–CONH₂'),
           ('7,85', '1H', 'd', 'H-6 (orto al C=O)')],
      smi='CCOc1ccccc1C(N)=O', name='2-etoxibenzamida',
      claves=['Etilo con el CH₂ a 4,2 → va sobre O.',
              '2H que se borra lento con D₂O → NH₂ de amida. IR: dos N–H (3390, 3180) + C=O a 1655.',
              '4 H aromáticos de 1H, dos «d» y dos «t», ninguno estrecho → orto. IR ≈ 750.',
              'Se descarta el 2-aminobenzoato de etilo: el NH₂ de anilina se borra rápido y saldría hacia 5,7.']),
 dict(t='Examen final, enero 2021 · Sexta', src='examen 25/01/2021', f='C₉H₈O₃',
      d='Ampliación del ¹H-RMN a 400 MHz (CDCl₃) <b>después de tratar con D₂O</b> de uno de los seis isómeros dibujados.',
      im=[('e21_iso_c.png', 85), ('e21_rmn_h.png', 80)],
      pide='a) ¿Qué efecto tiene el D₂O? b) ¿Qué isómero es? Asigna las señales.',
      pr='meta (triplete + señal estrecha) · J trans · efecto del D₂O',
      ins='(18 + 2 − 8)/2 = <b>6</b>',
      sig=[('6,43', '1H', 'd, J ≈ 16 Hz', 'H-α (=CH–COOH)'), ('6,88', '1H', 'd ancho', 'H-4 (orto al OH)'),
           ('7,05', '1H', 'estrecha (J ≈ 2)', 'H-2 (entre los dos grupos)'), ('7,15', '1H', 'd', 'H-6'),
           ('7,26', '1H', 't', 'H-5'), ('7,61', '1H', 'd, J ≈ 16 Hz', 'H-β (Ar–CH=)')],
      smi='OC(=O)/C=C/c1cccc(O)c1', name='ácido (E)-3-hidroxicinámico (isómero 3)',
      claves=['a) El D₂O borra los H del COOH y del OH. Quedan solo los 6 H unidos a C.',
              '6 señales de 1H distintas → no es para (fuera 5 y 6).',
              'J = 0,0385 ppm × 400 MHz ≈ 15,5 Hz → trans (fuera 2, 4 y 6).',
              'Un solo triplete + una señal estrecha → meta (isómero 3, no el 1).']),
 dict(t='Examen 2.º parcial, diciembre 2023 · Cuarta', src='examen 20/12/2023', f='C₁₃H₁₇O₂Cl',
      d='500 MHz. La <b>hidrólisis</b> del compuesto da C₁₃H₁₈O₃. Abajo, la ampliación de 3,00–1,95 ppm y la señal de 1H a 3,96 ppm.',
      im=[('e23_full_h.png', 70), ('e23_amp_c.png', 70), ('e23_sept.png', 55)],
      pide='Determina la estructura.',
      pr='para · isopropilo sobre O (δ del CH) · cadena t + quint + t · cloruro de ácido (dato de la hidrólisis)',
      ins='(26 + 2 − 17 − 1)/2 = <b>5</b> → benceno + C=O',
      sig=[('1,43', '6H', 'd', 'O–CH(CH₃)₂'), ('2,02', '2H', 'quint', '–CH₂–CH₂–CH₂–'), ('2,59', '2H', 't', 'Ar–CH₂–'),
           ('2,92', '2H', 't', '–CH₂–COCl'), ('3,96', '1H', 'sept', 'O–CH(CH₃)₂'), ('6,88', '2H', 'd', 'H orto al O'),
           ('7,14', '2H', 'd', 'H orto a la cadena')],
      smi='CC(C)Oc1ccc(CCCC(=O)Cl)cc1', name='cloruro de 4-(4-isopropoxifenil)butanoílo',
      claves=['La hidrólisis cambia Cl por OH sin perder carbonos → es un <b>cloruro de ácido</b>, no un éster.',
              '6H d + 1H sept con el CH a 3,96 → isopropilo unido a O (éter).',
              'Dos dobletes de 2H, uno a 6,88 → para, con el O sobre el anillo.',
              't + quint + t → –CH₂CH₂CH₂–. El de 2,92 está junto al COCl y el de 2,59 junto al anillo.',
              'Trampa: el 6H es doblete, no singulete. Mira la ampliación.']),
]

COV = ['simetría', 'isopropilo', 'etilo', 'CH₃ aislado', 'OH / D₂O', 'alquino / nitrilo', 'mono', 'para', 'orto',
       'meta', 'CHO / COOH', 'éster / amida / COCl', 'vinílicos, J', 'IR']
MAT = {1: [1, 4], 2: [5, 13], 3: [2, 4, 6, 13], 4: [3, 7, 10, 13], 5: [3, 7, 10, 13], 6: [2, 5, 11, 13],
       7: [0, 2, 11, 12, 13], 8: [2, 8, 11, 4, 13], 9: [4, 9, 10, 12], 10: [1, 7, 11]}


def coverage():
    h = '<th>Ej.</th>' + ''.join(f'<th class="v"><span>{c}</span></th>' for c in COV)
    rows = ''
    for i in range(1, 11):
        rows += f'<tr><td><b>{i}</b></td>' + ''.join(
            f'<td class="c">{"●" if k in MAT[i] else ""}</td>' for k in range(len(COV))) + '</tr>'
    return f'<table class="cov"><thead><tr>{h}</tr></thead><tbody>{rows}</tbody></table>'


def enunciado(i, e):
    ims = ''.join(f'<div class="im">{img(f, w)}</div>' for f, w in e['im'])
    return f'''<div class="ex"><div class="exh"><span class="n">{i}</span><span class="tt">{e["t"]}</span>
<span class="src2">{e["src"]}</span></div>
<p><b>Fórmula: {e["f"]}</b> · {e["d"]}</p>{ims}
<p class="pide">{e["pide"]}</p><p class="pr">Practica: {e["pr"]}</p></div>'''


def solucion(i, e):
    rows = ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in e['sig'])
    cl = ''.join(f'<li>{c}</li>' for c in e['claves'])
    return f'''<div class="sol"><div class="exh"><span class="n">{i}</span><span class="tt">{e["name"]}</span></div>
<div class="solb"><div class="solt"><p>Insaturaciones: {e["ins"]}</p>
<table><thead><tr><th>δ (ppm)</th><th>H</th><th>Mult.</th><th>Asignación</th></tr></thead><tbody>{rows}</tbody></table>
<ul class="notes">{cl}</ul></div><div class="mol">{mol_svg(e["smi"], 190, 140)}</div></div></div>'''


CSS2 = CSS + f'''
.ex, .sol {{ border: 1px solid #d8d8d8; border-radius: 6px; padding: 3mm 4mm; margin: 0 0 4mm; break-inside: avoid; }}
.exh {{ display: flex; align-items: baseline; gap: 2.5mm; margin-bottom: 2mm; }}
.n {{ display: inline-block; min-width: 6.5mm; height: 6.5mm; line-height: 6.5mm; text-align: center; border-radius: 50%;
     background: {ACC}; color: white; font-weight: 700; font-size: 9.5pt; }}
.tt {{ font-weight: 700; font-size: 11pt; }} .src2 {{ margin-left: auto; color: {MUTE}; font-size: 8.5pt; }}
.im {{ text-align: center; margin: 1.5mm 0; }}
.pide {{ font-weight: 650; margin: 2mm 0 0.5mm; }} .pr {{ color: {MUTE}; font-size: 8.6pt; margin: 0; }}
.solb {{ display: flex; gap: 4mm; align-items: flex-start; }} .solt {{ flex: 1; }} .solt p {{ margin: 0 0 1.5mm; }}
.cov {{ font-size: 8.4pt; }} .cov th.v {{ height: 30mm; vertical-align: bottom; padding: 0 1mm 1.5mm; }}
.cov th.v span {{ writing-mode: vertical-rl; transform: rotate(180deg); font-weight: 600; }}
.cov td.c {{ text-align: center; color: {ACC}; }}
'''

html = f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>{CSS2}</style></head><body>
<h1>¹H-RMN · 10 ejercicios para cubrirlo todo</h1>
<div class="sub">Química Orgánica · seleccionados de la Serie 4 y de los exámenes · ordenados de fácil a difícil · soluciones al final</div>
<div class="box"><b>Cómo usarlo:</b> haz cada ejercicio sin mirar la solución. Sigue siempre el método: insaturaciones →
valor de 1 H → fragmentos fáciles → zona aromática → singuletes sueltos → δ para saber a qué va unido cada grupo →
montar y contar. Los ejercicios 8, 9 y 10 son de examen. Encima de cada señal tienes el n.º de H, como en el examen.</div>
<h2>Qué cubre cada ejercicio</h2>
{coverage()}
<div class="pb"></div><h2>Enunciados</h2>
{''.join(enunciado(i + 1, e) for i, e in enumerate(E))}
<div class="pb"></div><h2>Soluciones</h2>
{''.join(solucion(i + 1, e) for i, e in enumerate(E))}
</body></html>'''

if __name__ == '__main__':
    tmp = os.path.join(tempfile.gettempdir(), 'rmn_ejercicios.html')
    open(tmp, 'w', encoding='utf-8').write(html)
    subprocess.run(['/opt/pw-browsers/chromium', '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
                    '--allow-file-access-from-files', '--print-to-pdf=' + OUT, 'file://' + tmp],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    print('ok', OUT)
