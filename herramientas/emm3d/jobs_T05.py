# Escenas 3D del Tema 5. uso: python jobs_T05.py OUTDIR PDBDIR  -> jobs_T05.json (render: node t5.js jobs_T05.json OUTDIR)
import sys, json, numpy as np
OUT, PDB = sys.argv[1], sys.argv[2]
V = np.load(f'{OUT}/groel_views.npy')
def T(R): return [R[0,0],R[0,1],R[0,2],0,R[1,0],R[1,1],R[1,2],0,R[2,0],R[2,1],R[2,2],0]
jobs = []
for R_ in [2, 4, 8, 15]:
    iso = float(open(f'{OUT}/lyz_{R_}A.iso').read())
    ms = [{'pdb': f'{OUT}/lyz_frag.pdb', 'mode': 'stick', 'cs': 'yellowCarbon'}] if R_ <= 4 else [{'pdb': f'{OUT}/lyz_frag.pdb'}]
    jobs.append({'name': f'x5_res_{R_}', 'w': 520, 'h': 520, 'models': ms,
                 'vols': [{'file': f'{OUT}/lyz_{R_}A.cube', 'iso': iso, 'color': '#2a62c9', 'op': 0.85, 'wire': True}],
                 'rot': [['y', 20]], 'zoom': 1.2})
jobs.append({'name': 'x5_hielo', 'w': 900, 'h': 620, 'models': [],
             'vols': [{'file': f'{OUT}/hielo.cube', 'iso': float(open(f'{OUT}/hielo.iso').read()), 'color': '#e0a020', 'op': 1}],
             'boxes': [{'c': [360, 360, 132], 'd': [720, 720, 264], 'col': '#8fd0ff', 'op': 0.35}],
             'arrows': [{'a': [80, 80, 650], 'b': [80, 80, 300], 'r': 9, 'c': '#1f5fbf'}],
             'labels': [{'t': 'haz de electrones', 'p': [80, 80, 680], 'c': '#1f5fbf', 's': 20}, {'t': 'capa de hielo vítreo (~30–100 nm)', 'p': [420, 60, 30], 'c': '#1f6fa0', 's': 18}],
             'rot': [['x', -62], ['z', 18]], 'zoom': 1.0})
for nm, R in [('x5_groel_top', V[0]), ('x5_groel_side', V[1])]:
    jobs.append({'name': nm, 'w': 520, 'h': 520, 'models': [{'pdb': f'{PDB}/groel.pdb', 'mode': 'chain', 'T': T(R),
                 'colors': ['#e8202a', '#18b4c8', '#f2a900', '#7a3fc0', '#2bb04a', '#ff7fbf']}], 'zoom': 1.1})
json.dump(jobs, open('jobs_T05.json', 'w'))
print(len(jobs))
