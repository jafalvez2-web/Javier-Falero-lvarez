# Utilidades para montar escenas 3D (t6.js) con varias copias de proteínas reales: colocarlas, girarlas,
# hacer agregados, cadenas desplegadas, motas de polvo y burbujas. Todas las escenas salen con el mismo estilo:
# cartoon de un color por especie y etiquetas fuera del dibujo con flecha (extlabels.py).
import numpy as np

class Scene:
    def __init__(self, outdir, seed=1):
        self.O = outdir; self.rng = np.random.default_rng(seed); self.jobs = []; self.n = 0

    # ---------- lectura ----------
    @staticmethod
    def xyz(l): return np.array([float(l[30:38]), float(l[38:46]), float(l[46:54])])
    def atoms(self, fn, chains=None, models=1, het=False):
        """líneas ATOM de los primeros «models» modelos (None = todos), renombrando la cadena por modelo"""
        out, m, letters = [], 0, 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'
        for l in open(fn):
            if l.startswith('MODEL'): m = int(l.split()[1]) - 1
            if l.startswith('ENDMDL') and models is not None and m + 1 >= models: break
            if l.startswith('ATOM') or (het and l.startswith('HETATM') and l[17:20] != 'HOH'):
                if chains is None or l[21] in chains:
                    ch = letters[(m*4 + 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'.find(l[21]) % 4) % len(letters)] if m else l[21]
                    out.append(l[:21] + ch + l[22:])
        return out
    def center(self, L): X = np.array([self.xyz(l) for l in L]); return X.mean(0)
    def radius(self, L): X = np.array([self.xyz(l) for l in L]); c = X.mean(0); return np.sqrt(((X - c)**2).sum(1).mean())

    # ---------- transformaciones ----------
    def rot(self):
        q = self.rng.normal(size=4); q /= np.linalg.norm(q); a, b, c, d = q
        return np.array([[a*a+b*b-c*c-d*d, 2*(b*c-a*d), 2*(b*d+a*c)], [2*(b*c+a*d), a*a-b*b+c*c-d*d, 2*(c*d-a*b)], [2*(b*d-a*c), 2*(c*d+a*b), a*a-b*b-c*c+d*d]])
    def place(self, L, pos, R=None, c0=None):
        c0 = self.center(L) if c0 is None else c0; R = np.eye(3) if R is None else R; pos = np.asarray(pos, float)
        return [l[:30] + '%8.3f%8.3f%8.3f' % tuple(R @ (self.xyz(l) - c0) + pos) + l[54:] for l in L]
    def write(self, L, tag='m'):
        self.n += 1; fn = f'{self.O}/{tag}_{self.n}.pdb'; open(fn, 'w').write(''.join(L) + 'END\n'); return fn
    def capdb(self, pts):
        self.n += 1; fn = f'{self.O}/cap_{self.n}.pdb'
        open(fn, 'w').write(''.join('ATOM  %5d  CA  GLY A%4d    %8.3f%8.3f%8.3f  1.00  0.00           C\n' % (i + 1, i % 9999 + 1, *p) for i, p in enumerate(pts)) + 'END\n'); return fn

    # ---------- objetos ----------
    def copies(self, L, positions, color, random_rot=True, op=1.0, mode='color'):
        """una copia de la proteína en cada posición; devuelve los modelos y los centros"""
        mods = []
        for p in positions:
            mods.append({'pdb': self.write(self.place(L, p, self.rot() if random_rot else None)), 'mode': mode, 'color': color, 'op': op})
        return mods
    def scatter(self, n, box, avoid=(), mind=30.0):
        """n puntos al azar dentro de la caja box=(xmin,ymin,zmin,xmax,ymax,zmax), separados al menos mind"""
        lo, hi = np.array(box[:3]), np.array(box[3:]); pts = []
        for _ in range(n*400):
            p = self.rng.uniform(lo, hi)
            if all(np.linalg.norm(p - q) > mind for q in pts) and all(np.linalg.norm(p - np.asarray(a[0])) > a[1] for a in avoid): pts.append(p)
            if len(pts) == n: break
        return pts
    def aggregate(self, L, n, center, color, step=None):
        """agregado: n copias de la proteína pegadas unas a otras (crecimiento al azar desde la primera)"""
        r = self.radius(L)*1.05 if step is None else step; pts = [np.asarray(center, float)]
        while len(pts) < n:
            b = pts[self.rng.integers(len(pts))]; v = self.rng.normal(size=3); v /= np.linalg.norm(v); q = b + 2*r*v
            if all(np.linalg.norm(q - p) > 1.7*r for p in pts) and np.linalg.norm(q - pts[0]) < r*(1.2 + 1.4*len(pts)**(1/3)): pts.append(q)
        return self.copies(L, pts, color), pts
    def coil(self, n, start=(0, 0, 0), target_rg=None, tries=120, step=3.8):
        """cadena desplegada (Cα al azar, autoevitante); con target_rg se elige la de radio de giro más parecido"""
        def one():
            pts = [np.array(start, float)]; d = self.rng.normal(size=3); d /= np.linalg.norm(d)
            while len(pts) < n:
                for _ in range(200):
                    v = d + self.rng.normal(scale=0.9, size=3); v /= np.linalg.norm(v)
                    if np.dot(v, d) < -0.1: continue
                    q = pts[-1] + step*v
                    if all(np.linalg.norm(q - p) > 4.2 for p in pts[:-2]): break
                pts.append(q); d = v
            return np.array(pts)
        if target_rg is None: c = one()
        else:
            best = None
            for _ in range(tries):
                c = one(); e = abs(np.sqrt(((c - c.mean(0))**2).sum(1).mean()) - target_rg)
                if best is None or e < best[0]: best = (e, c)
            c = best[1]
        return c - c.mean(0) + np.asarray(start, float)
    @staticmethod
    def tube(pts, col, r=0.7): return [{'a': list(map(float, pts[i])), 'b': list(map(float, pts[i + 1])), 'r': r, 'c': col} for i in range(len(pts) - 1)]
    def dust(self, center, size=40, color='#6d5a4a'):
        """mota de polvo: un grumo irregular de esferas (no es una proteína: mineral, fibra…)"""
        c = np.asarray(center, float); out = []
        for _ in range(60):
            v = self.rng.normal(size=3)*np.array([1.0, 0.7, 0.8]); out.append(list(c + v*size*0.35) + [self.rng.uniform(0.18, 0.32)*size, color])
        return out
    def sds_chain(self, n, color, start=(0, 0, 0), rg=None):
        """cadena desplegada cubierta de SDS: cola apolar (amarilla) pegada a la cadena y cabeza con carga negativa (azul) hacia fuera"""
        c = self.coil(n, start, rg); cyl = self.tube(c, color, 0.9); sph = []
        for i in range(1, n - 1, 2):
            t = c[i + 1] - c[i - 1]; v = np.cross(t, self.rng.normal(size=3)); v /= np.linalg.norm(v)
            a, b = c[i] + 2.0*v, c[i] + 13*v; cyl.append({'a': list(a), 'b': list(b), 'r': 0.45, 'c': '#d4b000'}); sph.append(list(b + 1.2*v) + [1.4, '#1f5fbf'])
        return c, cyl, sph
    def bubble(self, center, r, color='#9ecae1', op=0.35): return [list(map(float, center)) + [r, color, op]]

    # ---------- escena ----------
    @staticmethod
    def L(t, p, c='#222222', s=40, side=None):
        d = {'t': t, 'p': list(map(float, p)), 'a': list(map(float, p)), 'c': c, 's': s}
        if side: d['side'] = side
        return d
    def job(self, name, models, pts, labels=(), spheres=(), cyl=(), w=900, h=600, zoom=1.0, rot=None):
        j = {'name': name, 'w': w, 'h': h, 'models': [{'pdb': self.capdb(pts), 'mode': 'none'}] + list(models), 'spheres': list(spheres), 'cyl': list(cyl),
             'labels': list(labels), 'zoom': zoom, 'ext': True}
        if rot: j['rot'] = rot
        self.jobs.append(j); return j

def smiles_atoms(smi, seed=3, keepH=False, resn='LIG'):
    """molécula pequeña desde SMILES → líneas HETATM centradas en el origen (RDKit)"""
    from rdkit import Chem; from rdkit.Chem import AllChem
    m = Chem.AddHs(Chem.MolFromSmiles(smi)); AllChem.EmbedMolecule(m, randomSeed=seed); AllChem.MMFFOptimizeMolecule(m)
    if not keepH: m = Chem.RemoveHs(m)
    X = m.GetConformer().GetPositions(); X -= X.mean(0); out = []
    for i, a in enumerate(m.GetAtoms()):
        el = a.GetSymbol(); nm = (el + str(i + 1))[:4]
        out.append('HETATM%5d %-4s %3s L   1    %8.3f%8.3f%8.3f  1.00  0.00          %2s\n' % (i + 1, nm, resn, *X[i], el))
    return out
