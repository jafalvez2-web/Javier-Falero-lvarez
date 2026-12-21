"""Renders 3D con ETIQUETAS sobre cada motivo o estructura (lo pidió Javier: «que se vea bien señalizado»).
Uso: python3 jobs_etiquetas.py > jobs_etiq.json ; python3 prep.py jobs_etiq.json o.json ; node render.js o.json out/
Las rutas de los PDB son las de la carpeta de trabajo (pdb/XXXX.pdb).
"""
import json

RED, BLUE, GREY, YEL, PUR, GRN = '#ffd6d6', '#d4f1f6', '#eeeeee', '#ffe9a8', '#e6dcf7', '#d8f3dc'


def L(resi, text, bg=GREY, atom='CA', chain=None, off=None, size=19, sel=None):
    s = sel or {'resi': resi, 'atom': atom}
    if chain and not sel:
        s['chain'] = chain
    d = {'sel': s, 'text': text, 'bg': bg, 'size': size}
    if off:
        d['off'] = {'x': off[0], 'y': off[1]}
    return d


def J(name, pdb, labels, **kw):
    j = {'name': name, 'pdb': 'pdb/' + pdb + '.pdb', 'chains': kw.pop('chains', ['A']), 'orient': kw.pop('orient', 'pca'), 'labels': labels}
    j.update(kw)
    j['callout'] = True
    return j


jobs = [
    # ---------------- Tema 1
    J('t_mb', '1A6M', [L(10, 'hélice A', RED), L(28, 'B', RED), L(39, 'C', RED), L(54, 'D', RED), L(68, 'E', RED), L(90, 'F', RED),
                       L(108, 'G', RED), L(136, 'H', RED), L(None, 'hemo', YEL, sel={'resn': 'HEM', 'atom': 'FE'}, off=(0, -30))], hetero=True),
    J('t_b562', '256B', [L(11, 'hélice 1', RED), L(31, 'hélice 2', RED), L(68, 'hélice 3', RED), L(95, 'hélice 4', RED),
                         L(None, 'hemo', YEL, sel={'resn': 'HEM', 'atom': 'FE'}, off=(0, -30))], orient='helix_side', hetero=True),
    J('t_cc', '2ZTA', [L(8, 'hélice 1', RED, chain='A', off=(-60, 0)), L(8, 'hélice 2', BLUE, chain='B', off=(60, 0)),
                       L(None, 'Leu en a y d (cremallera)', YEL, sel={'chain': 'A', 'resn': 'LEU', 'atom': 'CD1'}, off=(0, -40))],
      chains=['A', 'B'], orient='helix_side', mode='chain', sticks={'resn': 'LEU'}),
    J('t_br', '1C3W', [L(20, '1', RED), L(50, '2', RED), L(90, '3', RED), L(116, '4', RED), L(142, '5', RED), L(178, '6', RED), L(213, '7', RED),
                       L(None, 'retinal', YEL, sel={'resn': 'RET', 'atom': 'C15'}, off=(0, 30))], orient='helix_side', sticks={'resn': 'RET'}),
    J('t_tim_top', '7TIM', [L(38, '8 hebras β (dentro)', BLUE), L(145, '8 hélices α (fuera)', RED, off=(0, -20))], orient='barrel'),
    J('t_tim_side', '7TIM', [L(38, 'barril de hebras β', BLUE), L(145, 'hélice α', RED), L(112, 'hélice α', RED)], orient='barrel_side'),
    J('t_tim_rb', '7TIM', [L(2, 'N', GREY), L(246, 'C', GREY), L(8, 'β1', GREY), L(24, 'α1', GREY), L(39, 'β2', GREY)], orient='barrel', mode='rainbow'),
    J('t_ldh', '1PZG', [L(49, 'lámina paralela', BLUE), L(36, 'hélice', RED), L(120, 'hélice', RED),
                        L(24, 'β1', BLUE, off=(0, 25))], res=[20, 165], orient='sheet'),
    J('t_lrr', '1A4Y', [L(174, 'hebras β (cara cóncava)', BLUE), L(160, 'hélices α (cara convexa)', RED, off=(0, -20))]),
    J('t_gfp', '1EMA', [L(120, 'barril β (11 hebras)', BLUE), L(None, 'cromóforo', YEL, sel={'resn': 'CRO', 'atom': 'CA1'}, off=(0, 0))],
      orient='barrel_side', sticks={'resn': 'CRO'}),
    J('t_gfp_top', '1EMA', [L(None, 'hélice central + cromóforo', YEL, sel={'resn': 'CRO', 'atom': 'CA1'}), L(165, 'hebra β', BLUE)],
      orient='barrel', sticks={'resn': 'CRO'}),
    J('t_neu', '1EUR', [L(100, 'pala 1', BLUE), L(147, 'pala 2', BLUE), L(225, 'pala 3', BLUE), L(285, 'pala 4', BLUE), L(348, 'pala 5', BLUE),
                        L(392, 'pala 6', BLUE)], orient='propeller'),
    J('t_neu_rb', '1EUR', [L(100, 'pala 1', GREY), L(147, 'pala 2', GREY), L(225, 'pala 3', GREY), L(285, 'pala 4', GREY), L(348, 'pala 5', GREY),
                           L(392, 'pala 6', GREY)], orient='propeller', mode='rainbow'),
    J('t_cry', '1ELP', [L(36, 'dominio N (2 grecas)', BLUE), L(125, 'dominio C (2 grecas)', BLUE)]),
    J('t_tnf', '1TNF', [L(60, 'lámina A', BLUE), L(92, 'lámina B', BLUE)], orient='sheet'),
    J('t_tnf_rb', '1TNF', [L(60, 'lámina A', GREY), L(92, 'lámina B', GREY), L(12, 'N', GREY), L(157, 'C', GREY)], orient='sheet', mode='rainbow'),
    J('t_pel', '1AIR', [L(205, 'hebras β paralelas', BLUE), L(141, 'una vuelta', GREY, off=(0, 30))], orient='pca_v'),
    J('t_lyz', '1LYZ', [L(30, 'dominio α', RED), L(52, 'dominio β', BLUE)]),
    J('t_crn', '1CRN', [L(None, 'disulfuros', YEL, sel={'resi': 3, 'atom': 'SG'}, off=(0, -30)), L(10, 'hélice', RED), L(2, 'hebra', BLUE, off=(0, 30))],
      sticks={'resn': 'CYS'}),
    J('t_col', '1BKV_a', [L(15, 'cadena 1', RED, chain='A', off=(-60, 0)), L(40, 'cadena 2', BLUE, chain='B'), L(80, 'cadena 3', YEL, chain='C')],
      chains=['A', 'B', 'C'], orient='pca_v', mode='chain'),
    J('t_porin', '2OMF', [L(300, 'barril β (16 hebras)', BLUE), L(108, 'lazo L3 (en el poro)', RED), L(18, 'hebra β', BLUE)], orient='barrel_side'),
    J('t_2hau_dom', '2HAU', [L(40, 'N1', '#f2c27a', size=22), L(170, 'N2', '#e07a7a', size=22), L(330, 'conector', GREY), L(380, 'C1', '#a98be0', size=22),
                             L(500, 'C2', '#2bb0a8', size=22)], mode='domains',
      domains=[[1, 93, '#f2c27a'], [94, 246, '#e07a7a'], [247, 315, '#f2c27a'], [316, 338, '#888888'], [339, 425, '#a98be0'], [426, 572, '#2bb0a8'], [573, 679, '#a98be0']],
      sticks={'resn': 'TRP'}),
    J('m_hairpin', '1UBQ', [L(4, 'hebra 1', BLUE, off=(-40, 0)), L(14, 'hebra 2', BLUE, off=(40, 0)), L(9, 'giro', GREY, off=(0, -25))], res=[1, 17], orient='sheet'),
    J('m_bab', '1FLV', [L(6, 'β1', BLUE, size=22), L(33, 'β2', BLUE, size=22), L(20, 'α (conector)', RED, size=20)], res=[1, 40], orient='sheet'),
    # renders nuevos del Tema 1 que llevan señalización
    J('r_ef', '1CLL', [L(None, 'mano EF 1', GRN, sel={'resi': 149, 'resn': 'CA'}, off=(0, -30)), L(None, 'mano EF 2', GRN, sel={'resi': 150, 'resn': 'CA'}, off=(0, 30)),
                       L(None, 'mano EF 3', GRN, sel={'resi': 151, 'resn': 'CA'}, off=(0, -30)), L(None, 'mano EF 4', GRN, sel={'resi': 152, 'resn': 'CA'}, off=(0, 30)),
                       L(77, 'hélice central (conector)', RED, off=(0, 30)), L(30, 'lóbulo N', GREY, off=(0, -60)), L(120, 'lóbulo C', GREY, off=(0, -60))],
      ions=['CA'], setx=[{'sel': {'resn': 'CA'}, 'style': {'sphere': {'scale': 1.0, 'color': '#2bb04a'}}}]),
    J('r_hth', '1LMB', [L(48, 'hélice de reconocimiento', RED, chain='3', off=(0, 40)), L(36, 'hélice 2', YEL, chain='3', off=(0, -30)),
                        L(None, 'DNA', BLUE, sel={'chain': '1', 'resi': 10, 'atom': 'P'}, off=(0, -30))],
      chains=['1', '2', '3'], mode='domains', domains=[[1, 92, '#cccccc'], [33, 39, '#f2a900'], [44, 52, '#e8202a']], rot=[['y', 180], ['x', -60]],
      setx=[{'sel': {'chain': ['1', '2']}, 'style': {'cartoon': {'color': '#9cc3ea'}, 'stick': {'radius': 0.12, 'color': '#9cc3ea'}}}]),
    J('r_loop', '1HRC', [L(46, 'lazo Ω (40–57)', PUR), L(78, 'lazo Ω (70–85)', '#f6d2f6'), L(None, 'hemo', YEL, sel={'resn': 'HEC', 'atom': 'FE'}, off=(0, 0)),
                         L(95, 'hélice', RED)], mode='domains',
      domains=[[1, 104, '#bbbbbb'], [2, 14, '#e8202a'], [49, 55, '#e8202a'], [60, 70, '#e8202a'], [87, 102, '#e8202a'], [70, 85, '#d21fd2'], [40, 57, '#7a3fc0']], hetero=True),
    # ---------------- Tema 2
    J('r2_hb', '4HHB', [L(70, 'α1', RED, chain='A', size=22), L(70, 'β1', BLUE, chain='B', size=22), L(70, 'α2', YEL, chain='C', size=22), L(70, 'β2', PUR, chain='D', size=22),
                        L(None, 'hemo', GREY, sel={'chain': 'A', 'resn': 'HEM', 'atom': 'FE'}, off=(0, 25))], chains=['A', 'B', 'C', 'D'], mode='chain', hetero=True),
    # ---------------- Tema 3
    J('t3_cytc', '1HRC', [L(None, 'Trp59', PUR, sel={'resi': 59, 'atom': 'CZ2'}, off=(0, 30)), L(None, 'hemo', YEL, sel={'resn': 'HEC', 'atom': 'FE'}, off=(0, -30))],
      hetero=True, sticks={'resn': 'TRP'}),
    J('t3_gfp', '1EMA_f', [L(None, 'cromóforo', YEL, sel={'resn': 'CRO', 'atom': 'CA1'}), L(120, 'barril β', BLUE)], orient='barrel_side',
      spheres={'resn': 'CRO'}),
    J('r3_aromat', '2LZT', [L(None, 'Trp', PUR, sel={'resi': 62, 'atom': 'CZ2'}), L(None, 'Trp', PUR, sel={'resi': 108, 'atom': 'CZ2'}),
                            L(None, 'Tyr', GRN, sel={'resi': 53, 'atom': 'OH'}), L(None, 'Phe', '#fde2c8', sel={'resi': 34, 'atom': 'CZ'})], mode='domains',
      domains=[[1, 129, '#d4d4d4']], extra=[{'sel': {'resn': 'TRP'}, 'style': {'stick': {'radius': 0.3, 'color': '#7a3fc0'}}},
                                          {'sel': {'resn': 'TYR'}, 'style': {'stick': {'radius': 0.3, 'color': '#2bb04a'}}},
                                          {'sel': {'resn': 'PHE'}, 'style': {'stick': {'radius': 0.3, 'color': '#f07c1a'}}}]),
]

if __name__ == '__main__':
    print(json.dumps(jobs, ensure_ascii=False, indent=1))
