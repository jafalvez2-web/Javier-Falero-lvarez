# Moléculas sueltas del Tema 2, todas a la MISMA escala (caja invisible fija de ±B Å), para colocarlas debajo de su pico.
# uso: python jobs_T02m.py OUTDIR PDBDIR → OUTDIR/jobs_T02m.json ; node t6.js OUTDIR/jobs_T02m.json OUTDIR
import sys, json, numpy as np
from lib3d import Scene
O, P = sys.argv[1], sys.argv[2]; S = Scene(O, 3)
def box(B): return [np.array([sx*B, sy*B, 0]) for sx in (-1, 1) for sy in (-1, 1)]
def one(name, L, color, B=110, R=None, extra=(), spheres=(), cyl=(), mode='color'):
    m = {'pdb': S.write(S.place(L, (0, 0, 0), R)), 'mode': mode, 'color': color}
    if mode == 'chain': m['colors'] = color
    S.job(name, [m] + list(extra), box(B), spheres=spheres, cyl=cyl, w=600, h=600)
A = lambda f, ch=None, mod=1: S.atoms(f'{P}/{f}', ch, mod)
fer, ald, con, ova, ca, rna = A('1FHA.pdb1', None, None), A('1ALD.pdb1', None, None), A('1OVT.pdb1', 'A'), A('1OVA.pdb1', 'A'), A('1CA2.pdb1', 'A'), A('7RSA.pdb', 'A')
for k, c in {'fer': '#6a1b9a', 'ald': '#c62828', 'con': '#ef6c00', 'ova': '#2e7d32', 'ca': '#1565c0', 'rna': '#00838f'}.items():
    one(f'm_{k}_cal', {'fer': fer, 'ald': ald, 'con': con, 'ova': ova, 'ca': ca, 'rna': rna}[k], c)
# para la SEC general (rojo = grande, naranja = mediana, verde/amarillo = pequeña)
one('m_fer_red', fer, '#d62728'); one('m_ova_or', ova, '#e08a00'); one('m_rna_gr', rna, '#2ca02c'); one('m_rna_ye', rna, '#d4a000'); one('m_ald_red', ald, '#d62728')
# agregado de ovoalbúmina (V0) y azida (Vt)
mods, pts = S.aggregate(ova, 14, (0, 0, 0), '#d62728')
S.job('m_agg_red', mods, box(110), w=600, h=600)
S.job('m_azida', [], box(110), spheres=[[x, 0, 0, 1.6, '#2ca02c'] for x in (-1.2, 0, 1.2)], w=600, h=600)
# globular frente a alargada (misma masa, ~30 kDa) con su esfera hidrodinámica
tro = [l for l in A('1C1G.pdb', 'A') if int(l[22:26]) <= 284]; X = np.array([S.xyz(l) for l in tro]); c0 = X.mean(0); _, _, V = np.linalg.svd(X - c0)
one('m_ca_blue', ca, '#1f5fbf', B=230, spheres=[[0, 0, 0, 24, '#1f5fbf', 0.15]])
one('m_tro_red', tro, '#d62728', B=230, R=V, spheres=[[0, 0, 0, 215, '#d62728', 0.16]])
one('m_rna_tq', rna, '#1a9a6a'); one('m_agg_dred', ova, '#a01818')
S.jobs.pop(); mods, pts = S.aggregate(ova, 14, (0, 0, 0), '#a01818'); S.job('m_agg_dred', mods, box(110), w=600, h=600)
one('m_ova_dor', ova, '#d2691e')
S.job('m_azida_ye', [], box(110), spheres=[[x, 0, 0, 1.6, '#c9b400'] for x in (-1.2, 0, 1.2)], w=600, h=600)
# homodímero (SEC) y una cadena desplegada con SDS (SDS-PAGE); el dímero real es la Cu,Zn-SOD (2SOD, cadenas O e Y)
sod = A('2SOD.pdb', 'OY'); one('m_dimer_or', sod, ['#e08a00', '#b85c00'], B=80, mode='chain')
c, cyl, sph = S.sds_chain(151, '#e08a00', rg=42); S.job('m_sds_chain', [], box(80), spheres=sph, cyl=cyl, w=600, h=600)
json.dump(S.jobs, open(f'{O}/jobs_T02m.json', 'w'), default=float); print(len(S.jobs))
